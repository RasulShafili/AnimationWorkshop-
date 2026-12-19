"""POWERS city plates. Use bus=False, tow=False, beam=False or truck=False for moving shots."""
import la_sets as S
import math
import cairo
import random
from la_sets import (W,H,INK,CREAM,box,oval,poly,rect,line,grad,halo,shadow,label,sky,
    city_skyline,tree_round,plant,wall_clock,floor_lines,stage,mk,rc,hs_at,dk,lt,asset,fin)
from la_sets_town import (exterior,ground,register,terrarium,eye,gate,Gate,
                          STEEL,WHITE,GOLD,RED,school_bus,shops)
from longform25.assetlib.vehicles import pickup
from longform25.assetlib.street import traffic_cone, lamp_post, bench

NAMES=["river","river_bridge","river_bridge:storm","river_bridge:night","city_hall",
       "construction","tv_studio","news_desk","pet_shop","festival_square:night",
       "zoo","zoo+ditch","stadium","stadium+occupied"]


def current(c,y,storm=False,t=0):
    grad(c,0,y,W,H-y,*(("58749a","21335b") if storm else ("80d6df","3287ac")))
    rng=random.Random(67)
    for j in range(165):
        x=(rng.randrange(2700)+t*(140+j%4*66))%2700-260
        v=rng.uniform(y,H)
        span=rng.randrange(34,204)
        line(c,[(x,v),(x+span*.3,v-4),(x+span*.5,v+1),(x+span,v-4)],
             WHITE if j%4 else "304e81",rng.uniform(2,7),rng.uniform(.14,.57))


@register("river",1180,372,dict(rescue=968,crowd=1860,dive=(1432,1033),shore=600),
          1050,areas=[[(0,1090),(1510,1022),(2400,1062),(2400,H),(0,H)]],dog=(1340,790))
def river(L,o):
    c=exterior(L,590)
    for x in range(0,W,157):
        tree_round(c,x,604,.79+.17*math.sin(x*.24),x)
    rect(c,0,585,W,62,"77ae62")
    current(c,629,t=o.get("t",0))
    poly(c,[(0,1070),(1510,1002),(2400,1040),(2400,H),(0,H)],"d9ba85")
    poly(c,[(0,1135),(1307,1070),(2400,1150),(2400,H),(0,H)],"9dcd68")
    for x in (38,198,423,1880,2160,2360):
        y=1072-min(x,2400-x)*.044
        oval(c,x,y,93,33,"84929a")
        oval(c,x-43,y-14,33,13,"b5c6bf")
        for j in range(8):
            a=x+j*15-60
            b=y-80-j*79%120
            line(c,[(x,y),(a,b)],"52835c",5)
            if j%2:
                oval(c,a,b,6,22,"a16039")
    rng=random.Random(89)
    for j in range(86):
        x,y=rng.randrange(W),rng.randrange(1160,1350)
        line(c,[(x-8,y-12),(x,y),(x+12,y-17)],"68a554",4)


PANES=[(-287+87*i,-281,77,101) for i in range(10)]   # bus-local passenger panes (x, y, w, h), rear → front
ROSIE_PANE=7                                           # third pane from the front (owner brief: Rosie in the 3rd window)


def bridge_bus(c,rear=1290,y=929,angle=.146,kids=False,roll=0,hazard=1.,lights=True,shade=.3):
    """Pixel coordinates at 100 px/m, rotation in radians. Returns transformed shot anchors.
    laC C0: the plate bus is EMPTY (dark cabin + seat backs); passengers are cast layers drawn by the shots
    (la_kit.bus_kids, clipped to PANES). kids=True is kept for old callers and draws nothing extra.
    hazard 0..1 = amber blinker brightness (shots blink it), lights = headlight beam + glow."""
    c.save()
    c.translate(rear,y)
    c.rotate(angle)
    if lights:                                         # headlight beam toward the river (under the body)
        g=cairo_lin(875,-100,1400,40,"fff2c4",.34)
        c.move_to(880,-112); c.line_to(1460,-190); c.line_to(1520,90); c.line_to(880,-88); c.close_path()
        c.set_source(g); c.fill()
    c.push_group()
    asset(school_bus,c,295,0,st=dict(kids=False,wheel_angle=roll,lights_on=True),s=100)
    if shade:                                          # storm grade on the bus body (no day colours at night)
        c.set_operator(cairo.OPERATOR_ATOP); rect(c,-700,-500,2000,700,"1a2448",shade)
        c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint()
    for i,(px,py,pw,ph) in enumerate(PANES):          # dark cabin: back wall, seat backs, aisle light
        c.save(); c.rectangle(px,py,pw,ph); c.clip()
        rect(c,px,py,pw,ph,"1c2235",.78)
        box(c,px+8,py+52,pw-16,ph-40,"3a4258",10,2)
        box(c,px+12,py+56,pw-24,8,"566079",4,0)
        rect(c,px,py,pw,6,"8fa2c0",.25)
        line(c,[(px+pw*.62,py),(px+pw*.62-30,py+ph)],"dafcff",3,.18)
        c.restore()
    oval(c,875,-33,13,11,STEEL)
    oval(c,875,-33,7,5,INK)
    if lights:
        c.save(); c.set_operator(cairo.OPERATOR_ADD)
        halo(c,880,-100,70,40,"fff4cf",.9)
        for hx,hy in ((-300,-150),(882,-150)):
            halo(c,hx,hy,60,52,"ffa21e",.85*hazard)
            oval(c,hx,hy,8,8,"ffd27a",0,hazard,out=False)
        halo(c,-300,-52,46,30,"ff3b2e",.6)
        c.restore()
    c.restore()
    return {key:(rear+x*math.cos(angle)-v*math.sin(angle),y+x*math.sin(angle)+v*math.cos(angle))
            for key,(x,v) in dict(bumper=(-304,-46),roof=(-280,-325),sleeve=(362,-210),
                                  eye=(875,-33),rear=(0,0)).items()}


def cairo_lin(x0,y0,x1,y1,col,a):
    import cairo
    r,g,b=(int(col[i:i+2],16)/255 for i in (0,2,4))
    p=cairo.LinearGradient(x0,y0,x1,y1)
    p.add_color_stop_rgba(0,r,g,b,a); p.add_color_stop_rgba(1,r,g,b,0)
    return p


def lamp_glow(c,x,y,road_y,storm=True):
    """Street lamp ON: hot core, soft halo and a cone of light to the road (night/storm plates)."""
    import cairo
    g=cairo.LinearGradient(x,y,x,road_y)
    g.add_color_stop_rgba(0,1,.93,.7,.30); g.add_color_stop_rgba(1,1,.93,.7,.0)
    c.move_to(x-18,y+8); c.line_to(x+18,y+8); c.line_to(x+150,road_y); c.line_to(x-150,road_y); c.close_path()
    c.set_source(g); c.fill()
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    halo(c,x,y+6,120,95,"ffd98f",.55)
    halo(c,x,y+6,34,24,"fff6dc",.95)
    halo(c,x,road_y-4,170,26,"ffd98f",.25)
    c.restore()


def tow_truck(c,x=344,y=929,flash=1,roll=0,hook=True,shade=.3,door=0):
    """hook=False: no hanging cable/hook (the shot animates the cable from the returned boom tip)."""
    c.save()
    c.translate(x,y)
    c.push_group()
    asset(pickup,c,0,0,-1,dict(wheel_angle=roll,lights_on=True,door_open=door),100)
    for pts in ([(80,-99),(132,-197),(279,-243)],[(216,-96),(132,-197)]):
        line(c,pts,INK,22)
        line(c,pts,"ef7d2e",14)
    line(c,[(112,-134),(274,-249)]+([(279,-160)] if hook else []),INK,5)
    for ax,ay,r in ((112,-136,32),(279,-243,16)):
        oval(c,ax,ay,r,r,STEEL)
        oval(c,ax,ay,r*.54,r*.54,"c6cad5")
    if hook:
        line(c,[(279,-161),(284,-148),(297,-149),(300,-159)],"e4ebed",7)
    box(c,-80,-191,116,10,INK)
    if shade:
        c.set_operator(cairo.OPERATOR_ATOP); rect(c,-400,-400,900,500,"1a2448",shade)
        c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint()
    for a in (-61,13):
        box(c,a-16,-211,32,20,"ff941e")
        halo(c,a,-209,80,69,"ff9d25",flash)
        oval(c,a,-202,9,6,"ffed80")
    c.save(); c.set_operator(cairo.OPERATOR_ADD)      # headlights ON (truck faces left)
    halo(c,-262,-82,60,34,"fff4cf",.8)
    c.restore()
    c.restore()
    return x+279,y-243


@register("river_bridge",929,172,dict(ben=950,dad=676,helpers=(801,985),rail=(1105,991),kneel=835),
          844,areas=[rc(0,1510,846,1000)],native=True,rear=(1290,929),winch=(623,686),
          gap=1510,tow=(344,929))
def bridge(L,o):
    broken=o.get("broken",L.tod in ("storm","night") or o.get("variant")=="broken")
    c=exterior(L,625)
    current(c,620,broken,o.get("t",0))
    end=1510 if broken else W
    for x in (88,781,1375,2185):
        box(c,x,793,104,430,"586785")
        box(c,x-23,1190,150,42,"7485a2")
        oval(c,x+52,1235,118,8,"b6ebf9",1,.5)
    box(c,-5,777,2410,66,"71819c")
    for x in range(0,2401,105):
        box(c,x,670,11,108,STEEL)
    for y in (656,714):
        box(c,-5,y,2410,16,"b6c0ce")
    for x in (82,835,2260):
        asset(lamp_post,c,x,781,s=89)
    # The carriageway continues behind the bus. Its near edge has been torn away.
    poly(c,[(0,779),(2400,779),(2400,836),(end+88,836),(end,1000),(0,1000)],"67728b")
    for x in range(0,end-160,226):
        rect(c,x,870,144,7,CREAM)
    box(c,-5,999,end+5,98,"838fa5")
    rect(c,0,1018,end,15,STEEL)
    rail=L.ctx["near"]
    for x in range(0,end-28,95):
        box(rail,x,938,13,61,STEEL)
    for y in (937,976):
        line(rail,[(0,y),(end-98,y),(end,y+(38 if broken else 0))],"8193b4" if broken else "cdd7e5",12)
    if broken:
        for j in range(5):
            line(c,[(end,1013+j*17),(end+42+j*13,1000+j*26)],STEEL,5)
        rect(c,0,0,W,H,"142348",.36 if L.tod=="storm" else .54)
        for x in (290,850,1265):
            oval(c,x,972,126,6,"9fbfd6",1,.48)
        for x in (82,835,2260):                       # laC C0: street lamps ON (glow + cone)
            lamp_glow(c,x+141,341,860)

def rain(c,t):
    """Distant rain in screen coordinates. The foreground uses KT.rain_screen."""
    import random
    rng = random.Random(91)
    for j in range(315):
        speed = rng.uniform(850, 1230)
        y = (rng.uniform(0,1160) + t*speed)%1160 - 55
        x = rng.uniform(-400,1940) + y*.32
        length = speed*.026
        line(c,[(x,y),(x+length*.32,y+length)],"cce4fa",1.6,.22)


@register("city_hall",1100,385,dict(ben=1070,lion=690,steps=1500,door=(1200,960)),
          960,[("plinth",370,970,960,1010)],paw=(430,790))
def hall(L,o):
    c=exterior(L)
    box(c,181,280,2038,651,"dec9b3")
    poly(c,[(80,282),(1200,37),(2320,282)],"fff1cf")
    wall_clock(c,1200,178,72)
    box(c,102,271,2196,89,"edd8b2")
    label(c,"CITY HALL",1200,333,58,STEEL)
    for x in (280,588,898,1385,1693,2001):
        box(c,x,384,117,500,CREAM)
        for dx in range(16,110,22):
            rect(c,x+dx,396,7,485,"ebd9bc")
        for y in (358,864):
            box(c,x-20,y,157,37,"f6e9d2")
    box(c,1050,478,300,425,INK)
    gate(c,Gate(1050,1350,900,478,"both",eye_y=350))
    ground(c,920)
    for j in range(3):
        box(c,172-j*60,900+j*21,2056+j*120,22,"e6d6c2")
    for x in (60,2254):
        tree_round(c,x,976,1.85,x)
    c.save(); c.translate(-860,0)                      # laC C0: lion beside the steps (no longer blocks the door)
    shadow(c,1530,1012,415)
    box(c,1230,972,600,38,"878e9c")
    box(c,1250,810,560,162,"b2b7c2")
    box(c,1225,800,610,35,"dedfde")
    box(c,1380,855,295,88,"997345")
    label(c,"MAPLE CITY",1526,910,34,CREAM)
    stone="b2b9ca"
    line(c,[(1703,676),(1768,706),(1792,765),(1754,785),(1671,783)],"898da0",26)
    oval(c,1661,784,32,13,STEEL)
    oval(c,1556,673,195,99,stone)
    oval(c,1663,705,90,80,stone)
    for x in (1347,1419,1621):
        line(c,[(x+74,692),(x+45,763),(x,774)],stone,52)
        oval(c,x-31,777,61,22,"c8cdd6")
        for a in (-64,-42):
            line(c,[(x+a,781),(x+a,792)],"787e92",4)
    for j in range(14):
        a=j*math.tau/14
        oval(c,1427+98*math.cos(a),554+114*math.sin(a),52,53,"929bae")
    for x in (1347,1501):
        oval(c,x,463,30,31,stone)
    oval(c,1424,554,99,109,"ccd1d8")
    for x in (1387,1461):
        oval(c,x,541,10,13,STEEL)
        oval(c,x,536,3,4,WHITE)
        oval(c,1424+(x-1424)*.6,597,33,28,"e4e5e3")
    poly(c,[(1404,571),(1444,571),(1424,589)],STEEL)
    c.restore()


@register("construction",1100,316,dict(block=1230,crowd=1800,crane=604),954,
          [("crane",232,450,954,1012),("logs",1852,2296,954,1057)],beam=(1250,539))
def construction(L,o):
    c=exterior(L,892)
    grad(c,0,880,W,470,"ebca95","c09573")
    for j in range(5):
        box(c,1700+j*150,319-j*35,39,596+j*35,"8a8c9a")
    for j in range(4):
        box(c,1660,340+j*159,740,32,"aaaeb5")
    for x in range(0,W,98):
        box(c,x,716,96,224,"708fa4",3)
        rect(c,x+6,722,11,210,"96b4c0")
    for x in (250,413):
        box(c,x,120,23,881,GOLD)
    for j in range(6):
        for d in (0,1):
            line(c,[(265+150*d,143+j*143),(415-150*d,286+j*143)],"ee9328",14)
    for y in (76,171):
        box(c,22,y,1990,19,GOLD)
    for j in range(21):
        line(c,[(34+j*93,92+81*(j%2)),(127+j*93,173-81*(j%2))],GOLD,13)
    box(c,425,193,190,171,GOLD)
    box(c,440,207,158,108,STEEL)
    box(c,1180,180,140,54,INK)
    line(c,[(1250,213),(1250,365)],INK,8)
    oval(c,1250,373,25,25,GOLD)
    if o.get("beam",True):
        line(c,[(962,503),(1250,380),(1538,503)],INK,6)
        box(c,765,498,970,92,"7588a2")
        for y in (493,581):
            box(c,751,y,998,17,"a3b3c6",3)
        for x in range(784,1740,55):
            oval(c,x,541,6,6,STEEL)
    box(c,206,986,279,35,"858590")
    for i in range(3):
        box(c,1852,928+i*43,444,43,"876450")
        for j in range(6):
            oval(c,1876+67*j,948+i*43,19,19,"c79a65")
    for x in (111,528,2077,2240):
        asset(traffic_cone,c,x,1090 if x>1800 else 1030,s=161)


def chair(c,x,g,seat,col):
    shadow(c,x,g,173)
    box(c,x-16,seat,32,g-seat,STEEL)
    oval(c,x,g-6,107,10,STEEL)
    box(c,x-125,seat-204,250,224,dk(col),42)
    box(c,x-114,seat-194,228,176,col,39)
    for dx in (-49,49):
        oval(c,x+dx,seat-114,6,6,dk(col))
    box(c,x-127,seat,254,48,col,21)
    for dx in (-141,107):
        box(c,x+dx,seat-62,34,114,dk(col,.13),17)


def studio(L,news):
    c=L.ctx["mid"]
    grad(c,0,0,W,960,"21214c","6959a4" if not news else "226cac")
    for x in range(32,W,171):
        box(c,x,0,24,955,"7abce6" if news else "bf8bd6")
    ground(c,960,"6371a3","292e58")
    oval(c,1200,1120,980,144,"b399d3" if not news else "417fa8")
    box(c,0,76,W,49,INK)
    for x in (201,513,1860,2180):
        box(c,x-60,118,120,95,INK)
        oval(c,x,211,65,20,CREAM)
        poly(c,[(x-60,210),(x+60,210),(x+210,965),(x-210,965)],WHITE,0,.09,out=False)
        halo(c,x,224,196,138,WHITE,.63)
    for x in (183,2217):
        plant(c,x,1020,1.96,x,"dcb888")
    box(c,590,159,1220,710,INK,28)
    grad(c,608,181,1184,666,"2e3176","b56795" if not news else "39b6cc")
    city_skyline(c,608,1660,847,random.Random(13),"night",132,378,("4c467d","38386c"),.54)


@register("tv_studio",1100,447,dict(guest=(827,1160),host=(1573,1160),entry=407),960,
          [("chair",x-141,x+141,1020,1100) for x in (827,1573)],
          dict(guest=(827,980),host=(1573,980)),clock=(2011,443))
def talk(L,o):
    studio(L,False)
    c=L.ctx["mid"]
    wall_clock(c,2011,443,98)
    box(c,896,242,608,134,"bb2853")
    label(c,"APPLAUSE",1200,334,78,WHITE)
    for j in range(19):
        for y in (255,363):
            oval(c,918+31*j,y,6,6,"ffe7a9")
    for x in (827,1573):
        chair(c,x,1100,980,"cf576a")
    box(c,1184,949,32,154,INK)
    oval(c,1200,1101,89,11,INK)
    oval(c,1200,945,164,23,"dbb288")
    for x in (1118,1282):
        oval(c,x+18,920,14,14,CREAM)
        oval(c,x+18,920,9,9,STEEL)
        box(c,x-21,894,42,51,CREAM)
        oval(c,x,895,20,5,"7b4936")


@register("news_desk",1080,494,dict(anchor=859,reporter=1750),960,
          [("desk",391,2009,1101,1190)],dict(anchor=(859,948)),screen=(1070,227,688,387))
def news(L,o):
    studio(L,True)
    c=L.ctx["mid"]
    box(c,1058,215,712,411,STEEL)
    grad(c,1070,227,688,387,"5086c2","294774")
    oval(c,1414,414,160,160,"5296bc")
    for j in range(6):
        line(c,[(1120,300+j*45),(1708,300+j*45)],"97c8de",3,.6)
    label(c,"CITY NEWS",1414,438,66,WHITE)
    chair(c,859,1080,948,STEEL)
    n=L.ctx["near"]
    box(n,427,903,1546,287,INK)
    box(n,451,934,1498,206,"30739e")
    box(n,381,864,1638,62,"d2d9e6")
    for x in (481,1502):
        for j in range(4):
            box(n,x,969+40*j,401,8,"75cbe6")
    box(n,1001,960,398,147,"cf3348")
    label(n,"LIVE",1200,1066,90,WHITE)


@register("pet_shop",1070,430,dict(glass=1070,ben=1390,door=1870),969,
          chameleon=(1217,692))
def pets(L,o):
    c=L.ctx["mid"]
    grad(c,0,0,W,979,"f7d7a4","efb98a")
    ground(c,969)
    box(c,283,329,1292,639,"308884")
    grad(c,310,352,1238,564,"80b5c6","d5f0ed")
    box(c,282,235,1806,157,"256967")
    label(c,"MAPLE PETS",1185,338,90,CREAM)
    for x in (419,677,1693,1950):
        oval(c,x,327,36,25,CREAM)
        for dx in (-30,0,30):
            oval(c,x+dx,281+abs(dx)*.4,12,17,CREAM)
    box(c,323,883,1210,33,"955d44")
    for x in (417,643,838):
        plant(c,x,882,1.22,x)
    terrarium(c,951,585,1.75,True,o.get("visibility",1))
    box(c,1670,446,402,524,INK)
    gate(c,Gate(1670,2072,969,446,"both",eye_y=350))
    for x in (1811,1931):
        box(c,x,675,18,114,GOLD)
    for x in (137,2260):
        plant(c,x,1020,1.51,x)


@register("festival_square",1120,392,dict(ben=1190,crowd_l=681,crowd_r=1712),936,
          [("stall",x,x+410,936,989) for x in (22,495,1495,1968)],
          native=True,firework=(1200,260))
def festival(L,o):
    c=exterior(L,934)
    ground(c,934,"76678f","383660")
    rng=random.Random(14)
    fountain(c,1200,985)
    for i,x in enumerate((22,495,1495,1968)):
        col=(RED,"3eaaa6",GOLD,"ac559b")[i]
        for a in (x+18,x+392):
            box(c,a-10,606,20,384,"80514d")
        box(c,x+18,640,374,192,dk(col,.62),2,2)        # stall back wall (no city seen through it)
        halo(c,x+205,748,190,96,"ffcf86",.42)           # laC C0: warm light INSIDE each stall (no smoky band)
        box(c,x,831,410,159,dk(col,.25))
        for j in range(8):
            box(c,x+j*51,570,52,91,col if j%2 else CREAM)
        goods(c,i,x,rng)
    for a in (62,2338):
        box(c,a-12,169,24,826,INK)
    def rope(x):
        return 190+295*math.sin(math.pi*(x-62)/2276)
    def rope2(x):
        return 120+170*math.sin(math.pi*(x-62)/2276)
    pts=[(x,rope2(x)) for x in range(62,2341,12)]
    line(c,pts,"2a2540",3)
    for j in range(40):                                  # bunting
        x=90+j*56; y=rope2(x)
        poly(c,[(x-20,y),(x+20,y+2),(x,y+40)],(RED,GOLD,"3eaaa6","ac559b","f2f2f2")[j%5],1.5)
    line(c,[(x,rope(x)) for x in range(62,2341,12)],INK,6)
    for j in range(17):
        x=126+j*134
        y=rope(x)
        line(c,[(x,y),(x,y+100)],GOLD,4)
        halo(c,x,y+50,62,66,"ff9d39",.5)                # small individual halos
        oval(c,x,y+53,37,43,RED if j%2 else GOLD)
        oval(c,x,y+53,20,42,"ffd687")
        for dy in (10,94):
            box(c,x-15,y+dy,30,9,INK)
        if j%3==0:
            halo(c,x,1080+j%4*55,40,70,"ffcb75",.14)


def fountain(c,x,g):
    """round stone fountain in the square (lit jets)."""
    oval(c,x,g,240,44,"6f6a86",3)
    oval(c,x,g-26,236,40,"8b86a3",3)
    oval(c,x,g-30,214,30,"4b6fa8",2)
    for j in range(14):
        oval(c,x-180+j*27,g-30+((j*7)%5-2)*3,10,2,"cfe6ff",0,.7,out=False)
    box(c,x-24,g-150,48,124,"8b86a3",4)
    oval(c,x,g-150,70,16,"8b86a3",3)
    for d in (-1,1):
        for sp in (.8,1.):
            line(c,[(x+d*120*sp*k,g-160-120*k+150*k*k*1.55) for k in [i/12 for i in range(13)]],"cfe6ff",4,.65)
    line(c,[(x,g-160),(x,g-250)],"cfe6ff",7,.8)
    for d in (-1,1):
        oval(c,x+d*130,g-34,14,5,"e8f4ff",0,.7,out=False)
    halo(c,x,g-180,140,110,"9cc8ff",.25)


def goods(c,i,x,rng):
    """varied stall goods: 0 balloons, 1 cotton candy, 2 toys (bears + cars), 3 pinwheels."""
    if i==0:
        for j in range(9):
            bx,by=x+50+j*38,700+((j*37)%60)
            line(c,[(x+205,826),(bx,by+30)],"e8e2f0",1.5)
            oval(c,bx,by,22,27,("e2574c","f2c14e","3f7fbf","7fa86a","e85aa0")[j%5],2)
            oval(c,bx-7,by-9,5,7,WHITE,0,.6,out=False)
    elif i==1:
        for j in range(7):
            cx=x+45+j*52
            line(c,[(cx,826),(cx,790)],"f4efe6",4)
            for dx,dy,r in ((-10,0,18),(8,-4,20),(0,-16,17)):
                oval(c,cx+dx,775+dy,r,r*.9,("f7a8cf","b9e1ff")[j%2],1.5)
    elif i==2:
        for j in range(4):
            bx=x+60+j*95
            oval(c,bx,800,26,28,"b07a4c",2); oval(c,bx,768,20,19,"b07a4c",2)
            for d in (-1,1):
                oval(c,bx+d*15,754,7,7,"8a5a35",1.5)
            oval(c,bx-6,766,2.5,2.5,INK,0,out=False); oval(c,bx+6,766,2.5,2.5,INK,0,out=False)
        for j in range(3):
            box(c,x+100+j*100,810,50,18,("e2574c","3f7fbf","7fa86a")[j],5,1.5)
    else:
        for j in range(6):
            px=x+50+j*62
            line(c,[(px,826),(px,750)],"e8e2f0",3)
            for k in range(4):
                c.save(); c.translate(px,750); c.rotate(k*math.pi/2+.3)
                poly(c,[(0,0),(22,-6),(14,10)],(RED,GOLD,"3eaaa6","f2f2f2")[k],1)
                c.restore()


def elephant(c,x,g,s=1,waist=None):
    """Right facing adult. At scale 1 the shoulder is 442 px, trunk tip x+563."""
    c.save()
    c.translate(x,g)
    c.scale(s,s)
    skin,shade="a9adc3","797e9b"
    shadow(c,x=30,y=0,w=376)
    line(c,[(-204,-354),(-262,-275),(-276,-143),(-302,-107)],shade,11)
    poly(c,[(-291,-130),(-290,-89),(-325,-66),(-312,-110)],STEEL)
    for dx in (-104,204,-193,115):
        col=shade if dx in (-104,204) else skin
        box(c,dx-44,-262,89,256,col,39)
        box(c,dx-46,-62,99,60,col,21)
        for j in range(3):
            oval(c,dx-21+25*j,-11,11,10,"d3cccd",1)
        for i in range(2):
            line(c,[(dx-30,-93-11*i),(dx,-88-11*i),(dx+22,-91-11*i)],shade,3)
    c.move_to(-234,-116)
    c.curve_to(-256,-277,-276,-453,-59,-462)
    c.curve_to(97,-476,249,-446,258,-319)
    c.line_to(158,-125)
    c.curve_to(72,-162,-46,-118,-144,-184)
    c.line_to(-155,-118)
    fin(c,skin)
    oval(c,234,-337,130,134,skin)
    # Tapered trunk, gently rolled up at the end, integrated with the cheek
    if waist is None:
        c.move_to(351,-392)
        c.curve_to(379,-357,349,-161,438,-147)
        c.curve_to(497,-138,520,-196,539,-221)
        c.curve_to(550,-232,579,-212,568,-199)
        c.curve_to(551,-156,521,-80,432,-90)
        c.curve_to(340,-93,310,-190,288,-276)
        fin(c,skin)
        for j in range(4):
            line(c,[(350+j*4,-291+22*j),(366+j*3,-297+22*j)],shade,3)
        line(c,[(543,-220),(564,-207)],shade,6)
    else:
        # One continuous trunk passes behind the waist, then curls in front.
        wx,wy=waist[0]-x,waist[1]-g
        c.move_to(351,-392)
        c.curve_to(389,-338,350,wy+30,wx-72,wy-12)
        c.curve_to(wx-32,wy-31,wx+57,wy-44,wx+64,wy-4)
        c.curve_to(wx+68,wy+24,wx+45,wy+28,wx+31,wy+18)
        c.curve_to(wx+16,wy+11,wx-14,wy+14,wx-59,wy+34)
        c.curve_to(350,wy+79,310,-202,288,-276)
        fin(c,skin)
        for j in range(3):
            line(c,[(wx-98+j*10,wy+10-j*3),(wx-92+j*10,wy+21-j*3)],shade,3)
    c.move_to(279,-258)
    c.curve_to(299,-212,344,-210,373,-229)
    c.curve_to(328,-221,322,-259,306,-276)
    fin(c,CREAM)
    line(c,[(244,-277),(262,-268),(282,-269)],STEEL,5)
    eye(c,296,-360,21)
    line(c,[(274,-392),(289,-401),(308,-400)],STEEL,6)
    oval(c,264,-317,23,11,"df9b9f",1,.58)
    c.move_to(232,-401)
    c.curve_to(138,-528,-7,-458,54,-335)
    c.curve_to(95,-264,129,-187,183,-235)
    c.curve_to(204,-262,201,-337,232,-401)
    fin(c,"969cb6")
    c.move_to(195,-389)
    c.curve_to(120,-465,39,-419,92,-333)
    c.curve_to(161,-218,165,-262,195,-389)
    fin(c,"c497a8")
    c.restore()


def giraffe(c,x,g,s=1.):
    """small distant giraffe standing on ground g (facing left)."""
    c.save(); c.translate(x,g); c.scale(s,s)
    for dx in (-48,-30,30,48):
        line(c,[(dx,-170),(dx,0)],"c98d3e",9)
    oval(c,0,-185,72,38,"f0b64f",2.5)
    poly(c,[(-50,-205),(-30,-200),(-80,-390),(-98,-384)],"f0b64f",2.5)
    oval(c,-104,-400,26,15,"f0b64f",2.5)
    for dx in (-96,-86):
        line(c,[(dx,-412),(dx-2,-430)],"9a6a2e",4)
    oval(c,-112,-404,3,3,INK,0,out=False)
    rng=random.Random(3)
    for j in range(12):
        oval(c,rng.uniform(-55,55),-185+rng.uniform(-22,22),9,7,"b86f2a",0,out=False)
    for j in range(5):
        oval(c,-48-j*9,-230-j*30,6,5,"b86f2a",0,out=False)
    c.restore()


def far_enclosure(c):
    """distant giraffe paddock behind the sign (smaller = farther), low fence + a tree."""
    grad(c,1500,872,900,40,"d9c48d","cdb57c")
    giraffe(c,1580,905,.75)
    for x in range(1520,2420,60):
        box(c,x,860,10,48,"9b7a5c",2,1.5)
    line(c,[(1500,872),(2420,872)],"b78c60",7)
    line(c,[(1500,892),(2420,892)],"b78c60",7)


def bench_bin_board(c):
    """park furniture on the zoo path: a bench, a bin and a map board."""
    asset(bench,c,2040,1000,s=170)
    box(c,1600,930,52,70,"4f7a5e",6,2.5); box(c,1594,922,64,14,"3c5f48",4,2)
    line(c,[(1700,1000),(1700,880)],"7a5a44",8); line(c,[(1790,1000),(1790,880)],"7a5a44",8)
    box(c,1670,790,150,100,"3d6e57",6,2.5)
    box(c,1680,800,130,80,"e9e2c5",4,1.5)
    for j,col in enumerate(("e2574c","3f7fbf","f2c14e","7fa86a")):
        oval(c,1702+j*28,826+(j%2)*22,8,8,col,0,out=False)
    label(c,"ZOO MAP",1745,866,15,INK)


@register("zoo",1060,258,dict(ben=1450,giant=1470,crowd=2110,lift=667),987,
          [("enclosure",0,1235,987,1048)],trunk=(1373,808),ditch=(1550,1080))
def zoo(L,o):
    c=exterior(L,776)
    grad(c,0,776,W,574,"c6da85","82b657")
    for x in range(0,W,188):
        tree_round(c,x,804,1.25+.4*math.cos(x),x)
    ground(c,985)
    if o.get("variant")=="ditch":
        grad(c,0,966,W,384,"8a91a1","686e7f")
        for x in range(0,W,336):
            rect(c,x,1251,210,11,CREAM)
        oval(c,1540,1088,508,104,"594854")
        oval(c,1540,1072,470,86,"382f42")
        if o.get("truck",True):
            c.save()
            c.translate(1430,1069)
            c.rotate(.16)
            asset(pickup,c,0,0,s=150)
            c.restore()
        poly(L.ctx["near"],[(1030,1097),(1180,1115),(1500,1128),(1850,1089),(2035,1080),
                (1900,1163),(1660,1199),(1210,1184)],"9a765e")
        for x in (810,975,2140):
            asset(traffic_cone,c,x,1152,s=170)
        return
    far_enclosure(c)                                   # laC C0: a 2nd enclosure with a giraffe behind
    c.save(); c.rectangle(-10,0,1238,H); c.clip()      # sand only inside the pen
    oval(c,591,924,701,117,"dcb782")
    c.restore()
    for x in range(50,1260,166):
        box(c,x,602,38,280,"947357")
    for y in (645,767):
        line(c,[(0,y),(1243,y)],"7e6559",22)
    if o.get("elephant",True):
        elephant(c,810,1020)
        zoo_fence(c)


def zoo_fence(c):
    for x in range(66,1260,183):
        box(c,x,886,34,161,"93684c")
    for y in (911,992):
        line(c,[(0,y),(1190,y)],"b78c60",22)
    # side fence closes the pen on the right (back corner 1243/882 → front corner 1210/1047, seen nearly edge-on)
    pts=[(1243+(1205-1243)*k,882+(1047-882)*k) for k in (0,.33,.66,1)]
    hs_=[280+(161-280)*k for k in (0,.33,.66,1)]
    for fr in (.18,.6):
        line(c,[(px,py-h_*(1-fr)) for (px,py),h_ in zip(pts,hs_)],"b78c60",18)
    for (px,py),h_ in zip(pts,hs_):
        box(c,px-15,py-h_,32,h_,"93684c")
    bench_bin_board(c)
    box(c,1840,659,34,358,"906143")
    box(c,1637,572,439,148,"387961")
    label(c,"ELEPHANTS",1857,661,56,CREAM)
    for x in (2170,2320):
        plant(c,x,1014,1.35,x)


def fan_sign(c,x,y):
    box(c,x-177,y-120,354,120,WHITE)
    box(c,x-169,y-112,338,104,"268760")
    label(c,"OMAR'S #1 FAN",x,y-47,39,WHITE)


@register("stadium",1080,644,dict(aisle=(129,1140),front=(1200,1190)),1081,
          seats={f"seat{j}":(240+j*240,909) for j in range(9)},sign=(1200,909))
def stadium(L,o):
    c=L.ctx["mid"]
    grad(c,0,0,W,H,"384467","8d95ac")
    for r in range(4):
        g=270+r*270
        box(c,-5,g-28,W+10,76,"b8bec7")
        for j in range(11):
            x=j*240
            shadow(c,x,g,112)
            box(c,x-28,g-158,56,158,STEEL)
            box(c,x-111,g-362,222,222,"b63b54" if r%2 else "e56f59",42)
            box(c,x-91,g-344,182,152,"c84856",31)
            for a in (-48,-24,0,24,48):
                box(c,x+a-4,g-267,8,46,"943d4d",3)
            box(c,x-110,g-171,220,43,"df5955",19)
            if 0<j<10:
                label(c,str(10+j),x,g-287,22,WHITE)
    ground(c,1081,"bcc3ce","83899b")
    if o.get("variant")!="occupied":
        fan_sign(c,1200,909)



S.painter_ready(__name__)
