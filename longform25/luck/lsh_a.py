"""Line-locked picture beats for Luck chapters c01–c04."""
import math

import cairo

import emotion as E
from lcast import A, CAST, HEIGHT, I, K, clover, coin, draw, teddy
import camera as CM
import lsets as S
from sets_kit import box, halo, label, line, oval, poly
import storyboard as B


def beat(stage, x, y, zoom, action, size="medium", dialogue=False):
    return stage, (x,y,zoom), size, action, dialogue


def register(r):
    street = lambda x,y,z,a: beat("street",x,y,z,a,"wide")
    kitchen = lambda x,y,z,a,d=False: beat("kitchen",x,y,z,a,dialogue=d)
    arcade = lambda x,y,z,a: beat("arcade",x,y,z,a)
    night = lambda x,y,z,a,d=False: beat("bedroom_night",x,y,z,a,dialogue=d)
    yard = lambda x,y,z,a,d=False: beat("schoolyard",x,y,z,a,"wide",d)
    room = lambda x,y,z,a,d=False: beat("classroom",x,y,z,a,dialogue=d)
    field = lambda x,y,z,a: beat("soccer",x,y,z,a,"wide")
    cuts = [
        ("c01_n1", [street(1016,684,.84,"truck"),street(1670,536,1.49,"piano"),
                    street(1570,771,1.31,"bolt")], [("a piano",.38),("lightning",.73)]),
        ("c01_n2", [street(1215,755,1.04,"miss"),street(1480,889,2.48,"lick")], [("you don't",.48)]),
        ("c01_n3", [street(1490,885,2.4,"awe"),street(1465,882,2.9,"dread")], [("and by tonight",.51)]),
        ("c01_n4", [street(1505,862,2.35,"resolve"),street(1210,746,1.06,"rewind")], [("thirty days ago",.47)]),
        ("c02_n1", [kitchen(1135,865,1.65,"toast_drop"),kitchen(1023,1090,2.35,"toast_down")], [("when you drop",.41)]),
        ("c02_n2", [kitchen(1220,876,1.65,"pancake"),kitchen(1250,886,2.3,"flip")], [("heads",.49)]),
        ("c02_lily1", [kitchen(1460,886,2.1,"challenge",True)], None),
        ("c02_n3", [kitchen(1210,886,1.72,"retry"),kitchen(1402,885,2.08,"eats")], [("she eats",.68)]),
        ("c02_n4", [kitchen(1320,913,2.92,"tallies"),kitchen(1320,900,3.35,"double"),
                    kitchen(1335,900,3.48,"double_again")], [("on day two",.47),("on day three",.74)]),
        ("c02_jay1", [kitchen(1468,866,2.2,"theory",True)], None),
        ("c02_n5", [night(1110,896,1.72,"under_door"),night(1070,1081,3.25,"paper"),
                    night(1445,894,2.04,"examines")], [("a paper clover",.36),("four leaves",.72)]),
        ("c02_lily2", [beat("hall",1060,895,2.1,"extra_luck",dialogue=True)], None),
        ("c02_n6", [night(1530,899,3.2,"real_clover"),night(1420,914,2.47,"big_leaf")], [("lily's",.66)]),
        ("c03_n1", [arcade(1080,815,1.56,"arcade"),arcade(938,691,2.4,"claw"),
                    arcade(955,911,2.18,"prize")], [("a hundred",.32),("drops the prize",.71)]),
        ("c03_n2", [beat("bedroom",1210,866,1.39,"zoo"),beat("bedroom_night",1150,925,1.72,"sleep","wide")], [("mom has",.56)]),
        ("c03_mom1", [beat("bedroom_night",1160,894,1.92,"goodnight","wide",True)], None),
        ("c03_n3", [street(1460,898,1.87,"bill"),street(1510,918,2.05,"bill_two"),
                    street(1610,893,1.75,"wallet"),street(1600,891,1.7,"return")],
                   [("then another",.29),("then a whole",.49),("you give",.69)]),
        ("c03_n4", [yard(1180,806,1.21,"flock"),yard(1194,817,1.48,"hit_twice")], [("jay gets",.57)]),
        ("c03_jay1", [yard(1300,862,1.88,"personal",True)], None),
        ("c04_n1", [room(1092,870,1.65,"test"),room(1050,941,2.38,"guess"),
                    room(1070,953,3.15,"perfect")], [("you don't even",.37),("one hundred",.71)]),
        ("c04_n2", [room(1200,916,1.74,"lens_paper"),room(1155,894,2,"lens_sleeve")], [("then she",.55)]),
        ("c04_n3", [kitchen(1300,900,3.45,"odds"),kitchen(1330,904,3.6,"hundred")],
                   [("jay's notebook",.57)]),
        ("c04_n4", [street(1110,801,1.2,"green"),field(1120,895,.99,"kick"),
                    field(1450,938,1.39,"ricochet")], [("in gym",.34),("it hits",.65)]),
        ("c04_n5", [room(1195,885,1.52,"fair"),room(1130,888,1.71,"offer")], [("just one",.55)]),
        ("c04_jay1", [room(1550,884,2.18,"refuse",True)], None),
        ("c04_n6", [room(1540,895,2.19,"ribbon"),room(893,888,2.25,"reaction")], [("you don't",.61)]),
    ]
    for lid, beats, cues in cuts:
        r.cut(lid, beats, cues=cues)


def smooth(k):
    k = I.clamp(k)
    return k*k*(3-2*k)


def move(cam, shot, u):
    p=u/shot.duration
    if shot.action == "truck":
        cam=CM.shake(cam,u,.62,26,.6)
    elif shot.action == "piano":
        cam["cy"] += 365*smooth(p)
    elif shot.action in {"bolt","ricochet"}:
        cam=CM.shake(cam,u,.24*shot.duration,23,.5)
    elif shot.action == "rewind":
        if p < .15:
            return CM.cam(1210,746,1.06)
        cam=CM.handheld(cam,u,16)
        cam["cx"] += 115*smooth((p-.20)/.7)
    return cam


def actor(c, shot, rigs, who, mark, pose, u, moods, scale=1, outfit=None,
          offset=0, eyes=None):
    from lcore import speaking

    x,y=S.MARKS[shot.stage][mark]
    state=E.arc(u, [(shot.duration*f, emo) for f,emo in moods])
    blink=max(state.get("blink",0), E.blink_track(shot.start/30+u, len(who)*7))
    if eyes is not None:
        blink=max(blink,eyes)
    mouth=speaking(shot, shot.start/30+u) if shot.dialogue and shot.line["who"]==who else 0
    final=A.merge(pose,state,blink=blink,mouth=mouth)
    rig=draw(c,who,x+offset,y,final,scale=scale,outfit=outfit)
    rigs[who]=rig
    return rig


def grip(c, who, rig, hand, painter, size=1):
    x,y=rig["hands"][hand]
    painter(c,x,y)
    I._mitten(c,CAST[who],x,y,HEIGHT[who]*size,0,grip=True)


def bean(d=0, **kwargs):
    return B.relaxed(d, **kwargs)


def hook(c,shot,u,p,rigs):
    a=shot.action
    world=smooth((p-.15)/.79) if a=="rewind" else 0
    if a=="rewind" and p<.15:
        u=0
    if a=="truck":
        travel=-610*(1-min(1,p/.88))**1.65
    else:
        travel=-640*world
    S.braking_truck(c,travel,u if a!="rewind" else -world*2,
                    (1-smooth((p-.54)/.4)) if a=="truck" else 0)
    K.streetlamp(c,1570,1159)
    if a in {"piano","bolt","miss","rewind"}:
        fall=smooth(p) if a=="piano" else 1-world
        px=1789-98*fall
        py=347+692*fall
        S.piano(c,px,py,.74,-.23-.40*fall)
        if a=="piano" and p<.86:
            for i in range(5):
                line(c,((px+36*i-65,py-97),(px+36*i-48,py-130)),"d8c7cd",3)
    if a in {"bolt","miss","rewind"}:
        pulse=(1-p)%1 if a=="rewind" else p
        if pulse<.72 or a=="miss":
            flicker=math.sin(44*u)*9 if a!="rewind" else 0
            points=((2115,270),(1991,367),(2027,390),(1820,460+flicker),
                    (1849,481),(1705,534),(1734,551),(1623,647))
            S.lightning(c,points,7 if a=="miss" else 10)
            S.lightning(c,(points[3],(1900,515),(1888,568)),3)
            halo(c,1623,647,93,75,"ffe4ae",.75)
            for j in range(14):
                angle=j*math.tau/14
                r=23+(46+j%4*18)*pulse
                line(c,((1623+r*math.cos(angle),647+r*math.sin(angle)),
                        (1623+(r+16)*math.cos(angle),647+(r+16)*math.sin(angle))),"ffe8af",3)
    lift=.13*smooth(math.sin(math.pi*p)*1.5) if a=="lick" else .014*math.sin(4*u)
    moods={
        "awe": [(0,"smile"),(.54,"shock")], "dread": [(0,"neutral"),(.30,"scared")],
        "resolve":[(0,"scared"),(.45,"sad")], "rewind":[(0,"sad")],
    }.get(a,[(0,"smile")])
    rig=actor(c,shot,rigs,"BEN","ben", bean(-1,look=(-.38,.26),
              reach={"l":(-.18,-.66-lift)}),u,moods)
    grip(c,"BEN",rig,"l",lambda ctx,x,y:B.ice_cream(ctx,x-3,y-27))
    if a=="rewind" and p>.23:
        for j in range(8):
            yy=310+j*109+30*math.sin(j+p*20)
            xx=(j*247+2900*(1-p))%2200
            line(c,((xx,yy),(xx+130+65*j,yy)),"e3cbd7",3)


def paper_spread(c, x, y, width, height):
    half=width/2
    box(c,x-half-8,y+5,width+16,height+7,"76564d",9)
    box(c,x-half-4,y+2,width+8,height+4,"d5bb9d",6)
    for d in (-1,1):
        left=x-half if d<0 else x+3
        box(c,left,y,half-3,height,"fbebce" if d<0 else "fff1d7",5)
    for j in range(11):
        yy=y+9+j*(height-18)/10
        oval(c,x-9,yy,2.6,2.3,"88726b")
        oval(c,x+9,yy,2.6,2.3,"88726b")
        I.ell(c,x,yy-1,10,3,-.07)
        c.set_source_rgb(*I.C("62545e"))
        c.set_line_width(1.65)
        c.stroke()


def pencil_hand(c,x,y,u):
    c.save()
    c.translate(x,y)
    c.rotate(.04*math.sin(u*9))
    S.vehicle_path(c,(21,13),[(45,-15),(122,57,184,105,242,173),
                 (324,284),(275,323),(177,226),(102,146,56,61,21,13)],
                 "386a3b","2e5034",1.5)
    poly(c,((21,13),(45,-15),(53,-5),(29,24)),"53944a")
    line(c,((0,0),(61,-44)),"ac7440",6)
    line(c,((4,-3),(61,-44)),"e6b95f",4)
    line(c,((59,-43),(66,-48)),"bc7780",5)
    oval(c,33,-11,21,16,"ba876d")
    I.ell(c,26,-18,15,9,.48)
    I.fill_line(c,I.C("d3a084"),1.1,I.C("986754"))
    c.restore()


def ink(c,text,x,y,size,color):
    c.select_font_face("Nimbus Roman",cairo.FONT_SLANT_ITALIC)
    c.set_font_size(size)
    c.move_to(x-c.text_extents(text).x_advance/2,y)
    c.set_source_rgb(*I.C(color))
    c.show_text(text)


def coin_log(c,a,p,u):
    K.gradient(c,830,600,1050,595,"bf8e70","d5a17d")
    for j in range(13):
        y=650+j*45
        line(c,((830,y),(1880,y-55)),"c89775",2)
    c.save()
    c.translate(1308,801)
    c.rotate(-.07)
    paper_spread(c,0,0,405,190)
    ink(c,"Jay's coin log",-101,28,22,"4e4e62")
    ink(c,"Heads each day",100,29,17,"4e4e62")
    for j in range(5):
        line(c,((-183,46+j*28),(-20,46+j*28)),"e3cbae",1)
    days=1 if a=="tallies" else 2 if a=="double" else 3
    for j in range(days):
        y=66+j*28
        ink(c,f"Day {j+1}",-150,y,15,"59516b")
        count=12*2**j
        step=min(17,76/((count+4)//5))
        for group in range((count+4)//5):
            left=-123+group*step
            strokes=min(5,count-group*5)
            for i in range(min(4,strokes)):
                x=left+i*step*.18
                line(c,((x,y+1),(x+1,y-10)),"68765e",1.1)
            if strokes==5:
                line(c,((left-1,y-1),(left+step*.89,y-8)),"68765e",1.1)
        ink(c,str(12*2**j),-40,y,16,"59516b")
    line(c,((47,48),(47,149),(176,149)),"8e7776",1.7)
    points=((65,126),(107,102),(153,53))
    if days>1:
        line(c,points[:days],"5a7b61",3.2)
    for j,(x,y) in enumerate(points[:days]):
        oval(c,x,y,4,4,"5a7b61")
        ink(c,str(j+1),x,165,12,"625367")
        ink(c,str(12*2**j),x+16,y+1,12,"625367")
    if a in {"odds","hundred"}:
        ink(c,"10 heads: 1 in 1,024",-98,151,17,"59516b")
        if a=="hundred":
            ink(c,"Today: 100 heads?",-103,175,18,"87595c")
        tip=(-20,154 if a=="odds" else 176)
    else:
        tip=(-35,70+(days-1)*28)
    pencil_hand(c,tip[0]+18*(p-.5),tip[1]+2*math.sin(9*u),u)
    c.restore()
    oval(c,1544,980,26,24,"d6b286")
    oval(c,1544,975,24,22,"e9cf99")
    oval(c,1544,975,18,16,"886650")


def kitchen(c,shot,u,p,rigs):
    a=shot.action
    if a in {"tallies","double","double_again","odds","hundred"}:
        coin_log(c,a,p,u)
        return
    if a=="toast_down":
        S.kitchen_table(c)
        x=1030+22*math.exp(-7*p)*math.sin(p*24)
        c.save()
        c.translate(x,1079)
        c.rotate(.09)
        box(c,-34,-14,68,23,"b68055",9)
        box(c,-29,-12,58,15,"dcb782",7)
        for dx,dy in ((9,13),(-31,9),(22,14)):
            oval(c,dx,dy,2,1.7,"9e755b")
        box(c,-17,5,32,5,"e9bd5a",2)
        c.restore()
        return
    if a=="theory":
        jay=actor(c,shot,rigs,"JAY","jay",bean(-1,look=(-.6,.39),
            reach={"l":(-.22,-.47),"r":(.13,-.56+.018*math.sin(14*u))}),
            u,[(0,"neutral"),(.58,"smile")])
        S.kitchen_table(c)
        c.save()
        c.translate(1330,930)
        c.scale(.55,.15)
        paper_spread(c,0,0,320,112)
        c.restore()
        rx,ry=jay["hands"]["r"]
        line(c,((rx,ry),(rx-19,ry+25)),"c19b57",4)
        return
    if a not in {"challenge","eats"}:
        reach={"r":(.27,-.59-.024*math.sin(8*u))}
        if a=="toast_drop":
            reach={"l":(-.29,-.47)}
        ben=actor(c,shot,rigs,"BEN","ben",bean(1,look=(.55,.22),reach=reach),u,
                  [(0,"neutral"),(.48,"shock" if a=="toast_drop" else "smile")])
    if a in {"pancake","challenge","retry","eats"}:
        eating=.18*smooth(math.sin(math.pi*p)*1.5)
        pose=(A.hands_on_hips(-1) if a=="challenge" else
              bean(-1,look=(-.68,.24),reach={"l":(-.25,-.52-eating)}))
        lily=actor(c,shot,rigs,"LILY","lily",pose,u,[(0,"angry" if a=="challenge" else "neutral"),
                                                     (.65,"smile")])
    S.kitchen_table(c)
    if a!="eats":
        S.stack_pancakes(c,1334,S.KITCHEN_TOP-3)
    else:
        grip(c,"LILY",lily,"l",lambda ctx,x,y:S.stack_pancakes(ctx,x-10,y+1))
    K.cup(c,1002,922,"c58a79",.72)
    if a=="toast_drop":
        k=smooth((p-.22)/.65)
        x,y=ben["hands"]["l"]
        c.save()
        c.translate(x+(1030-x)*k,y+(1078-y)*k)
        c.rotate(math.pi*k)
        S.toast(c,0,0,.73)
        c.restore()
    if a in {"pancake","flip","retry"}:
        x,y=ben["hands"]["r"]
        cycle=(p*(10 if a=="retry" else 2))%1
        air=max(0,math.sin(math.pi*cycle))
        c.save()
        c.translate(x+3,y-4-133*air)
        c.scale(max(.16,abs(math.cos(cycle*math.tau*2))),1)
        coin(c,0,0,21,heads=True)
        c.restore()


def bed_scene(c,shot,u,p,rigs):
    a=shot.action
    if a=="zoo":
        actor(c,shot,rigs,"BEN","ben",A.cheer(u*.4,0),u,[(0,"happy")])
        return
    if a in {"sleep","goodnight"}:
        # Same layering as in_bed: pillow, lying rig, shoulder-high quilt.
        from lcore import speaking
        x,y=S.MARKS[shot.stage]["pillow"]
        box(c,860,942,161,55,"d9c9c7",20)
        oval(c,957,964,73,29,"eee0d4")
        c.save()
        c.move_to(857,834)
        c.line_to(1010,834)
        c.line_to(1010,931)
        c.line_to(1438,945)
        c.line_to(1438,985)
        c.line_to(857,985)
        c.close_path()
        c.clip()
        c.translate(x,y)
        tilt=-math.pi/2+.14
        c.rotate(tilt)
        height=HEIGHT["MOM"]*.87
        face=E.arc(u,[(0,"smile"),(shot.duration*.72,"happy")])
        pose=A.merge(bean(0),face,blink=1,
                     mouth=speaking(shot,shot.start/30+u) if a=="goodnight" else 0)
        rig=I.draw_char(c,CAST["MOM"],0,.85*height,height,pose,u)
        hx,hy,r=rig["head"]
        rigs["MOM"]={"head":(x+hx*math.cos(tilt)-hy*math.sin(tilt),
                              y+hx*math.sin(tilt)+hy*math.cos(tilt),r)}
        c.restore()
        for xx,yy,size,col in ((1069,968,.83,"bc8a6b"),(1155,969,.88,"d2aa7c"),
                                (1243,971,.91,"aa745c")):
            teddy(c,xx,yy,size,col)
        c.move_to(1003,923)
        c.curve_to(1043,948,1059,938,1096,941)
        c.curve_to(1194,939,1309,931,1453,959)
        c.curve_to(1476,961,1483,970,1481,985)
        c.line_to(1481,1029)
        c.curve_to(1418,1048,1180,1043,1005,1033)
        c.curve_to(987,1032,987,1002,993,976)
        c.close_path()
        I.fill_line(c,I.C("9a7185"),2,I.C("795a73"))
        line(c,((1003,927),(1019,940),(1047,948),(1123,947),(1240,946),
                (1384,951),(1469,969)),"d6acb8",5)
        for j in range(8):
            xx=1015+j*56
            line(c,((xx,958),(xx-9,1002),(xx+1,1034)),"b68b9e",2)
        return
    if a in {"paper","under_door"}:
        S.bedroom_threshold(c)
        x=1035
        y=1082+49*smooth(p/.73) if a=="under_door" else 1131
        c.save()
        c.translate(x,y)
        c.scale(1,.33+.14*smooth(p))
        c.rectangle(-76,(1091-y)/(.33+.14*smooth(p)),152,170)
        c.clip()
        clover(c,0,0,1.05)
        c.restore()
        return
    if a=="extra_luck":
        actor(c,shot,rigs,"LILY","door",A.talk(u,1),u,[(0,"smile")],scale=.9)
        return
    if a=="real_clover":
        # Top-down insert across the nightstand and its open field guide.
        box(c,1120,648,813,565,"846253",23)
        box(c,1132,650,788,548,"ac805e",18)
        halo(c,1670,804,510,363,"ffd294",.63)
        for j in range(5):
            line(c,((1141,693+j*99),(1912,663+j*99)),"b48769",2)
        c.save()
        c.translate(1534,809)
        c.rotate(-.068)
        paper_spread(c,0,0,387,180)
        label(c,"PLANTS OF THE WORLD",-101,28,13.2,"62564e")
        label(c,"White clover",88,29,19,"4e644e")
        label(c,"Four leaves",91,75,17,"655363")
        label(c,"About 1 in 5,000",94,103,19,"655363")
        for j in range(11):
            xx=-164+(j%4)*42+(j//4)*4
            yy=65+(j//4)*37+(j%2)*8
            line(c,((xx-5,yy+18),(xx,yy)),"718253",1.5)
            for dx,dy in ((-7,-2),(7,-2),(0,-8))+(((0,6),) if j==6 else ()):
                oval(c,xx+dx,yy+dy,6,4,"77935b")
            if j==6:
                I.ell(c,xx,yy,19,17,-.2)
                c.set_source_rgb(*I.C("b46865"))
                c.set_line_width(2)
                c.stroke()
        c.restore()
        return
    rig=actor(c,shot,rigs,"BEN","ben",bean(-1,look=(-.54,.48),
               reach={"l":(-.17,-.54-.023*math.sin(3*u))}),u,
              [(0,"neutral"),(.49,"smile")])
    grip(c,"BEN",rig,"l",lambda ctx,x,y:clover(ctx,x-15,y-15,.74))


def claw_machine(c,shot,u,p,rigs):
    a=shot.action
    if a=="arcade":
        actor(c,shot,rigs,"BEN","ben",bean(-1,reach={"l":(-.3,-206/HEIGHT["BEN"])}),
              u,[(0,"neutral"),(.48,"happy")])
        for x,s in ((909,.85),(984,1.03),(1134,.84),(1206,.98)):
            teddy(c,x,K.FLOOR,s)
        return
    x=941
    if a=="claw":
        lower=smooth(p/.40)
        rise=smooth((p-.45)/.55)
        y=K.FLOOR-419+105*lower-80*rise
        c.rectangle(890,K.FLOOR-508,107,161)
        c.set_source_rgb(*I.C("b7c7c1"))
        c.fill()
        line(c,((824,K.FLOOR-508),(1049,K.FLOOR-508)),"77737f",6)
        box(c,x-14,K.FLOOR-515,28,15,"6c6879",4)
        line(c,((x,K.FLOOR-503),(x,y)),"646579",6)
        teddy(c,x,K.FLOOR-226 if p<.40 else y+88,.80)
        spread=24 if p<.37 else 16
        for d in (-1,1):
            line(c,((x,y),(x+d*17,y+12),(x+d*spread,y+29)),"6c6879",5)
        oval(c,x,y,6,6,"c7a8a6")
    else:
        box(c,890,K.FLOOR-117,116,69,"474354",6)
        y=K.FLOOR-55+55*smooth(p/.7)
        teddy(c,941,y,.95)
        for xx in (902,991):
            halo(c,xx,K.FLOOR-124,25,23,"ffedb2",.64)


def money(c,x,y,angle=0):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    box(c,-37,-17,74,34,"9ab893",3)
    box(c,-32,-13,64,25,"b9cea9",2)
    oval(c,0,0,8,10,"819d7e")
    label(c,"100",-19,5,9,"466449")
    label(c,"100",21,5,9,"466449")
    c.restore()


def wallet(c,x,y):
    box(c,x-40,y-20,80,43,"5d4144",6)
    box(c,x-35,y-17,70,33,"966e5f",5)
    line(c,((x-30,y+11),(x+31,y+11)),"c19175",2)
    oval(c,x+24,y,4,4,"d4af77")


def wind_scene(c,shot,u,p,rigs):
    a=shot.action
    dx=.31 if a!="return" else .38+.04*smooth(p/.36)
    ben=actor(c,shot,rigs,"BEN","ben",bean(1,look=(.7,.21),
              reach={"r":(dx,-.53)}),u,[(0,"neutral"),(.62,"smile")])
    hx,hy=ben["hands"]["r"]
    if a=="return":
        owner=actor(c,shot,rigs,"EXTRA","owner",A.offer(-1,height=-.414,dist=.24+.05*smooth(p/.38)),
                    u,[(0,"shock"),(.36,"happy")],outfit="a17870")
        ox,oy=owner["hands"]["l"]
        k=smooth((p-.25)/.49)
        # Bring the two grip points together at the handoff.
        wx=hx+(ox-hx)*k
        wy=hy+(oy-hy)*k
        wallet(c,wx,wy)
        if k<.03:
            I._mitten(c,CAST["BEN"],hx,hy,HEIGHT["BEN"],0,grip=True)
        return
    settle=smooth(p/.73)
    x=hx+(1-settle)*(-385 if a=="bill_two" else 420)
    y=hy-(1-settle)*(130+31*math.sin(15*u))
    if a=="wallet":
        wallet(c,x,y)
    else:
        money(c,x,y,(1-settle)*math.sin(13*u))
        if a=="bill_two":
            money(c,*ben["hands"]["l"],-.41)
    if p>.73:
        I._mitten(c,CAST["BEN"],hx,hy,HEIGHT["BEN"],0,grip=True)


def pigeon(c,x,y,phase,scale):
    c.save()
    c.translate(x,y)
    c.scale(scale,scale)
    # The two feathered wings share the shoulder; the fan extends from the rump.
    for far in (True,False):
        if not far:
            poly(c,((-16,1),(-35,-7),(-39,-3),(-34,5),(-20,9),(-10,5)),"5e586b")
            oval(c,-2,1,23,11,"8a8496")
            oval(c,14,-4,11,10,"697b79")
            oval(c,22,-9,9,9,"6d697e")
            oval(c,25,-11,2.8,2.8,"e4ac77")
            oval(c,26,-11,1.25,1.25,"292532")
            poly(c,((29,-11),(37,-8),(29,-6)),"ac8e88")
            oval(c,29,-9,2.2,1.5,"ede0d1")
        tip=-phase*18+(-22 if far else 16)
        c.move_to(10,-2)
        c.curve_to(1,tip*.65,-4,tip,-27,tip)
        c.line_to(-32,tip*.93)
        c.line_to(-27,tip*.80)
        c.line_to(-32,tip*.72)
        c.curve_to(-26,tip*.22,-14,8,-5,8)
        c.close_path()
        I.fill_line(c,I.C("747183" if far else "a39baa"),1.15,I.C("615c70"))
        for i in range(2):
            line(c,((-23+i*6,tip*(.72-i*.15)),(-14+i*6,tip*(.30-i*.07))),"686377",2)
    c.restore()


def splat(c,x,y,r,flight):
    if flight<1:
        oval(c,x+18*(1-flight),y-248*(1-flight),r*.34,r*.60,"fff8e9")
        return
    c.move_to(x-r,y+1)
    c.curve_to(x-r*.8,y-r*.76,x-r*.29,y-r*.45,x-r*.19,y-r*.34)
    c.curve_to(x+r*.18,y-r*.82,x+r*.34,y-r*.4,x+r*.29,y-r*.16)
    c.curve_to(x+r*1.03,y-r*.20,x+r*1.18,y+r*.40,x+r*.56,y+r*.35)
    c.curve_to(x+r*.32,y+r*.38,x+r*.39,y+r*.84,x+.02*r,y+r*.79)
    c.curve_to(x-r*.36,y+r*.69,x-r*.24,y+r*.32,x-r*.63,y+r*.32)
    c.close_path()
    I.fill_line(c,I.C("fff8e9"),1.3,I.C("c6bcb3"))
    oval(c,x+r*.88,y-r*.50,r*.14,r*.15,"fff8e9")
    oval(c,x-r*.79,y+r*.60,r*.13,r*.12,"fff8e9")


def schoolyard(c,shot,u,p,rigs):
    a=shot.action
    for i in range(9):
        x=487+i*148+295*p+(320 if a=="hit_twice" else 0)
        y=622+(i%3)*46-24*math.sin(.61*i+p*4)
        pigeon(c,x,y,math.sin(16*u+i),1.24+i%3*.20)
    actor(c,shot,rigs,"BEN","ben",bean(1,look=(.6,.22)),u,[(0,"smile")])
    for i,mark in enumerate(("left","right")):
        extra=actor(c,shot,rigs,"EXTRA",mark,
                    bean((-1)**i,reach={"l":(-.24,-.50),"r":(.24,-.57)}),u,
                    [(0,"scared"),(.51,"shock")],outfit=("a57261","897483")[i])
        hx,hy,r=extra["head"]
        k=0.40+i*.13
        splat(c,hx-r*.35,hy-r*.78,17,1 if a!="flock" else smooth((p-k+.20)/.20))
        if a!="flock" or p>k:
            splat(c,hx+r*.65,hy+r*1.24,13,1)
    jay=actor(c,shot,rigs,"JAY","jay",
              A.talk(u,0) if a=="personal" else bean(0,look=(.09,-.53)),
              u,[(0,"angry")] if a=="personal" else
                [(0,"neutral"),(.24,"shock"),(.65,"angry")])
    if a=="flock":
        return
    hx,hy,r=jay["head"]
    for i,(dx,dy,impact) in enumerate(((-.53,-.70,.20),(.36,-.16,.43))):
        splat(c,hx+dx*r,hy+dy*r,18 if i==0 else 13,
              1 if a=="personal" else smooth((p-impact+.18)/.18))


def worksheet(c,x,y,answers,grade=False):
    poly(c,((x-76,y-14),(x+70,y-14),(x+59,y+32),(x-88,y+32)),"f6ead3")
    label(c,"MATH QUIZ",x-30,y-1,10)
    for i in range(3):
        yy=y+9+i*8
        label(c,("7 × 8","9 × 6","8 × 4")[i],x-47,yy,7)
        line(c,((x-25,yy),(x+32,yy)),"bfab9c",.7)
        if i<answers:
            label(c,("56","54","32")[i],x+9,yy,9,"535372")
    if grade:
        label(c,"100%",x+42,y+3,12,"b34c55")


def magnifier(c,x,y,dx,dy):
    cx,cy=x+dx,y+dy
    distance = math.hypot(dx,dy)
    if distance > 29:
        offset = 29/distance
        line(c,((x,y),(cx-dx*offset,cy-dy*offset)),"685362",12)
    halo(c,cx,cy,32,32,"d3eddf",.36)
    I.ell(c,cx,cy,31,31)
    c.set_source_rgba(.83,.93,.91,.23)
    c.fill_preserve()
    c.set_source_rgb(*I.C("6e5866"))
    c.set_line_width(7)
    c.stroke()
    line(c,((cx-18,cy-18),(cx-7,cy-24),(cx+10,cy-23)),"f2f1e4",3)


def classroom(c,shot,u,p,rigs):
    a=shot.action
    if a in {"fair","offer","refuse","ribbon","reaction"}:
        if a in {"fair","offer","refuse"}:
            S.science_display(c)
        if a!="ribbon" and a!="refuse":
            pose=A.offer(1,height=-.56,dist=.32+.05*smooth(p)) if a in {"fair","offer"} else A.shrug(0)
            actor(c,shot,rigs,"BEN","fair_ben",pose,u,[(0,"smile"),(.68,"neutral")])
        if a!="reaction":
            pose=A.refuse(u,-1) if a=="refuse" else bean(-1,look=(-.6,.15))
            if a=="ribbon":
                pose=bean(0,look=(.13,.7),reach={"l":(-.09,-.55),"r":(.105,-.55)})
            jay=actor(c,shot,rigs,"JAY","jay",pose,u,[(0,"neutral"),(.47,"smile")])
            if a=="ribbon":
                def ribbon(ctx,x,y):
                    xx=x+25
                    poly(ctx,((xx-13,y),(xx-19,y+42),(xx,y+34),(xx+18,y+41),(xx+13,y)),
                         "a477a9")
                    oval(ctx,xx,y-9,25,25,"9a70aa")
                    oval(ctx,xx,y-9,21,21,"cbb6d7")
                    label(ctx,"2ND",xx,y-4,15,"654b70")
                grip(c,"JAY",jay,"l",ribbon)
        return
    if a=="lens_sleeve":
        lift=smooth((p-.20)/.43)
        ben=actor(c,shot,rigs,"BEN","sleeve_ben",
                  bean(0,look=(.65,.30),reach={"l":(-.42,-.60),"r":(.39,-.55-.10*lift)}),
                  u,[(0,"neutral"),(.73,"smile")])
        bx,by=ben["hands"]["r"]
        tx,ty=S.MARKS["classroom"]["sleeve_teacher"]
        h=HEIGHT["EXTRA"]
        teacher=actor(c,shot,rigs,"EXTRA","sleeve_teacher",
                      bean(-1,look=(-.67,.64),reach={
                          "l":((bx-17-tx)/h,(by-10-ty)/h),
                          "r":((bx+44-tx)/h,(by-57-ty)/h)}),
                      u,[(0,"neutral"),(.76,"shock")],outfit="9b7079")
        gx,gy=teacher["hands"]["l"]
        line(c,((gx-20,gy+7),(gx-6,gy-4),(gx+1,gy+6),(gx-12,gy+16)),
             "23578c",6)
        rx,ry=teacher["hands"]["r"]
        magnifier(c,rx,ry,bx-rx,by-9-ry)
        return
    if a!="perfect":
        bx,floor=S.MARKS["classroom"]["ben"]
        seat=(bx,S.QUIZ_SEAT)
        K.seat(c,*seat,floor,111,"b58376")
        seated=K.seated_pose(seat,floor,HEIGHT["BEN"],
                            bean(0,look=(.47,.48),reach={"r":(.16,-.47),"l":(-.23,-.47)}))
        ben=actor(c,shot,rigs,"BEN","ben",seated,u,[(0,"neutral"),(.46,"smile")])
    if a.startswith("lens"):
        teach=actor(c,shot,rigs,"EXTRA","teacher",
                    bean(-1,look=(-.83,.53),reach={"l":(-.36,-.47-.025*math.sin(4*u))}),
                    u,[(0,"neutral"),(.54,"shock")],outfit="9b7079",scale=1.04)
    S.quiz_desk(c)
    worksheet(c,1050,938,int(3*smooth(p)+.1) if a in {"guess","test"} else 3,
              a not in {"guess","test"})
    if a in {"test","guess"}:
        grip(c,"BEN",ben,"r",lambda ctx,x,y:line(ctx,((x+13,y-16),(x-9,y+13)),"bb9054",4))
    if a.startswith("lens"):
        x,y=teach["hands"]["l"]
        bx,by=1055,944
        target_x=bx+12*math.sin(6*u)
        target_y=by-8+7*math.cos(6*u)
        magnifier(c,x,y,target_x-x,target_y-y)


def traffic(c,shot,u,p,rigs):
    for i,(x,y,s) in enumerate(((695,1090,.66),(1158,1070,.53),(1540,1040,.40))):
        box(c,x-13*s,y-18*s,26*s,18*s,"55505e",3)
        box(c,x-5*s,y-470*s,10*s,456*s,"6a606c",3)
        box(c,x-31*s,y-510*s,62*s,143*s,"4e4650",6)
        for j in range(3):
            cy=y-(483-44*j)*s
            green=p>(.09+.17*i)
            color=("82df9b" if green else "516052") if j==2 else ("d57d78" if j==0 and not green else "695b60")
            oval(c,x,cy,16*s,16*s,color)
            if j==2 and green:
                halo(c,x,cy,48*s,41*s,"a2f3a1",.66)
    actor(c,shot,rigs,"BEN","walk", A.merge(I.walk(u*1.2,1),reach={"l":(-.22,-.37+.07*math.sin(7*u)),
                          "r":(.22,-.37-.07*math.sin(7*u))}),u,[(0,"smile")],
          offset=-320+420*p)


def ball(c,x,y,r=22):
    oval(c,x,y,r,r,"eee5d2")
    for a in range(5):
        theta=a*math.tau/5
        oval(c,x+r*.56*math.cos(theta),y+r*.56*math.sin(theta),r*.18,r*.15,"655e70")
    poly(c,tuple((x+r*.31*math.cos(i*math.tau/5),y+r*.31*math.sin(i*math.tau/5))
                 for i in range(5)),"554d61")


def soccer(c,shot,u,p,rigs):
    a=shot.action
    for i,mark in enumerate(("fan_left","fan_right")):
        actor(c,shot,rigs,"EXTRA",mark,A.cheer(u,0),u,[(0,"happy")],
              scale=.50-i*.02,outfit=("ad7561","8e758a")[i])
    keeper=actor(c,shot,rigs,"EXTRA","goalie",
                 bean(0,look=(-.6,-.15),reach={"l":(-.33,-.58),"r":(.33,-.58)}),u,
                 [(0,"neutral"),(.40,"shock")],scale=.50,outfit="ba9368")
    if a=="kick":
        contact=.36
        reach=smooth((p-.14)/(contact-.14))
        follow=smooth((p-contact)/.22)
        settle=smooth((p-.64)/.31)
        foot_x=.10+.20*reach+.12*follow-.30*settle
        foot_y=-.038-.23*follow+.23*settle
        pose=bean(1,reach={"l":(-.23,-.48),"r":(.26,-.47)},
                  ankles={"l":(-.15,-.038),"r":(foot_x,foot_y)})
        actor(c,shot,rigs,"BEN","ben",pose,u,[(0,"smile")],eyes=1)
        k=I.clamp((p-contact)/(1-contact))
        ball(c,654+641*k,1152-192*k-80*math.sin(math.pi*k),20)
        return
    hx,hy,r=keeper["head"]
    nodes=((1295,960),(1669,911),(hx+r*.94,hy+r*.02),(1606,1014))
    phase=min(3,p*3.65)
    i=min(2,int(phase))
    k=phase-i
    x=nodes[i][0]+(nodes[i+1][0]-nodes[i][0])*k
    y=nodes[i][1]+(nodes[i+1][1]-nodes[i][1])*k-22*math.sin(k*math.pi)
    ball(c,x,y,17-3*i*k)
    if phase>2.86:
        # Rear mesh bows over the ball and returns to its original tension.
        sway=13*math.sin((p-.79)*25)*(1-p)
        for j in range(-2,3):
            xx=1606+j*21
            line(c,((xx,967),(xx+j*2,998),(xx+j*2+sway,1015),
                    (xx,1047)),"e0e8cd",2)
        for j in range(-1,3):
            yy=1014+j*15
            line(c,((1556,yy-4),(1606+sway,yy+3),(1664,yy+1)),"e0e8cd",2)
    if min(abs(phase-1),abs(phase-2))<.24:
        px,py=nodes[1 if phase<1.5 else 2]
        for j in range(7):
            theta=j*math.tau/7
            line(c,((px+20*math.cos(theta),py+20*math.sin(theta)),
                    (px+41*math.cos(theta),py+41*math.sin(theta))),"fff0b6",3)


HOOK={"truck","piano","bolt","miss","lick","awe","dread","resolve","rewind"}


def play(c,shot,u,t,rigs):
    p=I.clamp(u/shot.duration)
    if shot.action in HOOK:
        hook(c,shot,u,p,rigs)
    else:
        stages={"street":traffic if shot.action=="green" else wind_scene,
                "kitchen":kitchen,"bedroom":bed_scene,"bedroom_night":bed_scene,
                "arcade":claw_machine,"hall":bed_scene,"schoolyard":schoolyard,
                "classroom":classroom,"soccer":soccer}
        stages[shot.stage](c,shot,u,p,rigs)
