"""December locations for Midnight. Import before resolving SL keys."""
from math import sin, cos, pi
from random import Random
from functools import lru_cache
import cairo
from PIL import Image, ImageFilter
from filmkit.lib import K,M,A,SL,FX,OB,_surface
from la_core import box,rect,oval,line,poly,grad,halo,label,floor_lines,tree_round,house_row,plant
R,S=SL.R,SL.S
cam=R.Cam(480,1.85,1080)
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,red,gold,wood,mint='30263f','fff4d6','c23849','ffbf55','8b5045','438d81'
def place(name,points,chairs=None,back=820,views=None,lens=cam,tod='day',zones=None):
    def register(fn):
        key='mn_'+name
        floors=zones or [(0,back,2400,1350)]
        floors=[[lens.world(a,b) for a,b in [(x,y),(u,y),(u,v),(x,v)]] for x,y,u,v in floors]
        R.register(key,lens,{k:lens.world(*p) for k,p in points.items()},floors,
                   seats={k:(*lens.world(x,y),d,.45) for k,(x,y,d) in (chairs or {}).items()},framings=views)
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        S.stage(key,tod=tod,native=True,info=fn.__doc__ or name)(fn)
        return fn
    return register

def chair(c,x,y,col=red):
    p=cam.ppm(y)
    c.save()
    c.translate(x,y)
    c.scale(p/250,p/250)
    oval(c,0,0,100,15,ink,0,.22)
    for i in (-64,64):
        box(c,i-7,-232,14,232,wood,5)
    box(c,-78,-269,156,114,wood,22)
    box(c,-68,-259,136,92,col,19)
    box(c,-84,-112,168,28,col,10)
    c.restore()

def digits(c,x,y,h,time):
    # Seven-segment display, centred, fixed slots even for 1.
    widths=[.27 if i==':' else .74 for i in time]
    x-=sum(widths)*h/2
    for n,w in zip(time,widths):
        if n==':':
            for j in (-.22,.22):oval(c,x+w*h/2,y+j*h,h*.058,h*.058,'ff674a',0)
        else:
            for k,(a,b,u,v) in enumerate([(1,0,6,0),(6,0,6,5),(6,5,6,10),(1,10,6,10),(1,5,1,10),(1,0,1,5),(1,5,6,5)]):
                on=str(k) in ('012345','12','01643','01623','5612','05623','056234','012','0123456','012356')[int(n)]
                if on:line(c,[(x+h*a/10,y+h*(b-5)/10),(x+h*u/10,y+h*(v-5)/10)],'ff644e',h*.085)
        x+=w*h

def panel(c,time):
    box(c,633,59,1134,301,gold,30)
    box(c,645,70,1110,279,'21192f',25)
    halo(c,1200,210,620,215,'fe3930',.25)
    digits(c,1200,210,207,time)

@lru_cache(2)
def soft(time):
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,1300,430)
    c=cairo.Context(sf)
    c.translate(-550,0)
    panel(c,time)
    im=Image.frombytes('RGBA',(1300,430),bytes(sf.get_data()),'raw','BGRA')
    return _surface(im.filter(ImageFilter.GaussianBlur(11)))

def poster(c,crossed):
    box(c,244,334,395,478,cream,8)
    box(c,257,347,369,452,'532e54',6)
    for i in range(9):
        oval(c,290+i*38,377,6,6,gold,0)
    for y,txt,size,col in [(458,'MIDNIGHT',57,cream),(548,'MAGIC',81,gold),(654,'OMAR',69,cream),(740,'+ BEN',66,cream)]:
        label(c,txt,442,y,size,col)
    line(c,[(296,579),(586,579)],gold,4)
    if crossed:
        for dy in (0,13):line(c,[(363,748+dy),(563,680+dy)],'ff5340',12)

@lru_cache(2)
def guests(state):
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,2400,1350)
    a=A.Audience(A.rows(108,2292,542,1090,8,10,147,324,jitter=.08,seed=18,taper=.34),
                 71,ages=('adult','teen'),bench='9b4950')
    assert len(a.people)==80
    a.draw(cairo.Context(sf),1,state)
    return sf

def bulbs(c,y):
    for j in range(3):
        pts=[(j*800+i*40,y+120*sin(i*pi/20)) for i in range(21)]
        line(c,pts,ink,6)
        for x,v in pts[1::2]:
            halo(c,x,v,54,54,gold,.58)
            oval(c,x,v,11,14,cream,1)

def paper(c,t):
    r=Random(191)
    for i in range(155):
        x=r.randrange(2400)+52*sin(3*t+i)
        y=(r.randrange(1500)+t*r.uniform(240,430))%1500-70
        c.save()
        c.translate(x,y)
        c.rotate(i+t*3)
        rect(c,-8,-4,19,2+9*abs(cos(t*5+i)),r.choice([cream,gold,'ff9425']))
        c.restore()

@place('hall',dict(ben=(921,980),omar=(1479,980),mic=(1615,991),wing=(380,980),front=(1200,1180)),
       dict(left=(1030,970,1),right=(1370,970,-1)),views=dict(stage=(1200,675,2400),audience=(1200,675,2400),face=(1200,612,920),poster=(442,570,922)),tod='dusk',
       zones=[(0,850,2400,1210)])
def hall(L,o):
    """Town hall, December 31."""
    c=L.ctx['mid']
    morning=o['tod']=='day'
    reverse=o['variant']=='audience'
    grad(c,0,0,2400,1350,*({'day':('f3b887','ffe6bc'),'night':('211633','63234c'),'dusk':('572441','ba5046')}[o['tod']]))
    for i in range(31):
        x=i*80
        if reverse:
            box(c,x,0,79,960,wood,0,2,.25)
        else:
            grad(c,x,0,79,866,'511938' if not morning else 'aa4343','aa2849' if not morning else 'ed775f',True)
    for x in (0,2400):
        d=1 if x==0 else -1
        for j in range(7):
            poly(c,[(x,0),(x+d*(820-j*90),0),(x+d*(162-j*20),619),(x+d*(290-j*36),914),(x,914)],['861535','ba2144'][j%2])
        line(c,[(x,587),(x+d*171,620)],gold,23)
    bulbs(c,15)
    grad(c,0,865,2400,485,'a65b49','f4ae6e')
    floor_lines(c,865,1350,wood)
    if reverse:
        grad(c,0,1130,2400,220,'995243','e69965')
        if morning:
            for j in range(8):
                y=542+j*78
                box(c,424-j*46,y-65,1552+j*92,44,wood)
                for x in (480-j*46,1920+j*46):box(c,x,y-22,18,27,ink)
        return
    box(c,0,1133,2400,217,ink,0)
    for x in range(30,2400,80):oval(c,x,1160,12,12,gold,1)
    for x in (1030,1370):
        poly(c,[(x-245,0),(x+5,0),(x+374,955),(x-326,955)],cream,0,.09)
        oval(c,x,950,355,78,cream,0,.23)
        if x!=1030 or not o.get("pull"):chair(c,x,970)
    # Magician's work table
    for x in (1830,2110):box(c,x,799,18,190,wood)
    box(c,1794,766,370,45,gold)
    box(c,1788,786,382,146,'64326c')
    line(c,[(1792,914),(2166,914)],gold,9)
    for x in (1860,1978,2096):
        poly(c,[(x,807),(x+17,855),(x,898),(x-17,855)],gold)
    if o.get("box",True):box(c,1895,659,151,102,ink,13)
    if o.get("box",True):rect(c,1895,718,151,25,red)
    if o.get("box",True):oval(c,1970,758,119,12,ink)
    if morning:
        for i in range(68):rect(c,(i*379)%2400,900+i*83%223,16,8,gold)
    elif o['variant']!='face':
        for j in range(2):
            for i in range(13):
                x=i*200+j*87
                y=1290+j*90
                oval(c,x,y,105,135,['37213b','492a40','261d34'][(i+j)%3])
                box(c,x-111,y+35,222,136,'782b46',36)

def show(s,tod,v,time=None,ben_crossed=False,rain=False,reaction='watch',mic_on=True):
    if getattr(getattr(s,"shot",None),"id",None) in REVERSE_SINGLES:
        s.put(810,lambda c:hall_reverse_bg(c,tod))
        return
    if v=='audience':
        if tod!='day':
            def crowd(c):
                c.set_source_surface(guests(reaction),0,0)
                c.paint()
            s.put(1125,crowd)
    else:
        time=time or dict(day='08:12:00',dusk='23:59:50',night='00:00:00')[tod]
        def back(c):
            poster(c,ben_crossed)
            if v=='face':
                sf,x,y=soft(time)
                c.set_source_surface(sf,x+550,y+223)
                c.paint()
            else:panel(c,time)
        s.put(800,back)
        def mic(c):
            oval(c,1690,1004,58,12,ink)
            box(c,1683,626,14,380,ink)
            line(c,[(1690,636),(1639,613)],ink,27)
            oval(c,1638,613,23,22,'686073')
            oval(c,1678,630,5,5,'72ffae' if mic_on else red,0)
        s.put(1004,mic)
    if rain:s.put(1500,lambda c:paper(c,s.u))

handlers={'mn_hall':show}
def live(s,**opts):
    key,tod,v=SL.parse(s.stage)[:3]
    if key in handlers:handlers[key](s,tod,v,**opts)

def winter(c,tod,ground=790):
    night=tod!='day'
    grad(c,0,0,2400,ground,*dict(night=('162040','826a97'),day=('67c6e9','fff5db'),dusk=('625384','ffaf74'))[tod])
    oval(c,1820,218,81,81,cream,0)
    halo(c,1820,218,303,303,cream,.43)
    house_row(c,ground,Random(32),lit=.84 if night else .1)
    grad(c,0,ground-15,2400,1365-ground,'c9cbea' if night else 'bddfea','fffaff')
    for i in range(12):
        x=48+i*211
        tree_round(c,x,ground+19,.64+.19*(i%3),i,bare=True)
        oval(c,x,ground+18,111,18,'f6f8ff',0)
    r=Random(7)
    for i in range(310):oval(c,r.randrange(2400),r.randrange(ground+51),4,4,'ffffff',0,.85)

def window(c,x,y,w,h,tod):
    box(c,x-16,y-16,w+32,h+32,wood,6)
    c.save()
    c.rectangle(x,y,w,h)
    c.clip()
    c.translate(x-1200+w/2,y)
    c.scale(1,h/970)
    winter(c,tod)
    c.restore()
    rect(c,x+w/2-7,y,14,h,cream)
    box(c,x-25,y+h,w+50,22,cream,5)

def lamp(c,x,y):
    line(c,[(x,0),(x,y)],ink,9)
    halo(c,x,y+120,523,641,gold,.48)
    oval(c,x,y,36,49,cream,0)
    poly(c,[(x-105,y),(x-46,y-78),(x+46,y-78),(x+105,y)],ink)
    oval(c,x,y,103,13,'ffe287',2)

@place('stairs',dict(landing=(1960,990),bottom=(1390,1120)),dict(step=(1090,1000,1),next=(1390,1000,-1)),
       views=dict(pair=(1250,759,1120)),tod='night',zones=[(800,978,1640,1040),(1640,900,2400,1350),(0,1100,2400,1350)])
def stairs(L,o):
    """The back stairwell."""
    c=L.ctx['mid']
    grad(c,0,0,2400,1350,'25203f','90728b')
    for y in range(14,910,90):
        for x in range(-(y%180),2400,212):box(c,x,y,210,88,'a894af',3,1,.13)
    window(c,1650,226,390,433,'night')
    grad(c,0,900,2400,450,'54475f','312b49')
    lamp(c,1120,224)
    for i in range(11):
        x,y=260+49*i,232+i*107
        box(c,x,y,1100,108,'73647a',3)
        box(c,x-8,y,1116,21,'c8a9a5',4)
        rect(c,x,y+22,1100,20,ink,.29)
    for i in range(5):
        x,y=249+98*i,232+i*214
        line(c,[(x,y-206),(x,y+6)],ink,18)
    line(c,[(240,16),(676,969)],ink,38)
    line(c,[(249,14),(685,967)],wood,16)

def room(c,sky,floor,y=881):
    grad(c,0,0,2400,y,*sky)
    grad(c,0,y,2400,1350-y,*floor)
    floor_lines(c,y,1350,wood)
    box(c,0,y-36,2400,36,wood,0)
    box(c,0,0,2400,59,cream,0)

@place('kitchen',dict(ben=(972,993),omar=(1430,993),garden=(1990,925),mom=(590,1010),front=(1320,1210)),
       dict(l=(954,990,1),r=(1386,990,-1)),views=dict(table=(1170,733,1320),garden=(1975,655,844)),
       zones=[(0,917,2400,1017),(0,1016,640,1350),(1680,1016,2400,1350),(0,1141,2400,1350)])
def kitchen(L,o):
    """Cranberry and pistachio kitchen."""
    c=L.ctx['mid']
    tod=o['tod']
    room(c,('ffe2a4','fff5de') if tod=='day' else ('a05762','ffbb7e'),('b37051','eba86e'))
    for x in range(0,1640,71):
        for y in range(430,725,71):box(c,x,y,69,69,'f5cb87',4,1)
    window(c,803,164,656,450,tod)
    for x in (0,275,550):
        box(c,x,119,258,309,mint)
        box(c,x+18,137,222,266,'7eb697')
        oval(c,x+198,362,11,11,gold)
    for x in range(0,1620,270):
        box(c,x,705,269,187,mint)
        box(c,x+14,719,238,154,'77b899')
        box(c,x+89,743,91,13,wood)
    box(c,0,671,1645,42,cream)
    for x,h,col in ((136,116,red),(256,84,wood),(373,98,gold)):
        box(c,x-49,668-h,98,h,col,13)
        box(c,x-53,661-h,106,17,cream)
        oval(c,x,680-h/2,26,18,cream,0)
    plant(c,1555,673,.82)
    box(c,1720,223,519,659,wood)
    box(c,1740,240,479,639,red)
    window(c,1792,293,379,363,tod)
    box(c,1792,728,377,115,'a62d44')
    oval(c,1782,697,24,24,gold)
    lamp(c,716,207)
    for x in (954,1386):chair(c,x,990,mint)
    c=L.front(1130)
    for x in (769,1550):box(c,x,872,45,258,wood)
    box(c,687,810,976,96,'bc6944',44)
    box(c,687,775,976,104,'ffce8d',50)
    for x in (960,1390):
        oval(c,x,832,109,24,cream,3)
        oval(c,x,828,77,14,'f3ce93',2)
    box(c,1146,749,66,75,'ad3342',9)
    box(c,1143,744,72,16,cream)
    label(c,'JAM',1179,804,22,cream)

def door(day=1,inside=False,closed=False):
    if day not in range(1,32):raise ValueError(day)
    return 'mn_porch:day+'+('in' if inside else 'out')+str(day)+('+withclosed' if closed else '')

def doorstep(c,x,y,item):
    oval(c,x,y,85,13,ink,0,.18)
    if item=='cake':
        oval(c,x,y-4,88,16,cream)
        box(c,x-71,y-70,142,66,'b0684b')
        rect(c,x-71,y-42,142,11,cream)
        oval(c,x,y-70,71,17,cream)
        for i in (-38,0,38):oval(c,x+i,y-79,12,13,red)
    elif item=='umbrella':
        line(c,[(x,y),(x,y-232),(x+26,y-232),(x+26,y-213)],ink,12)
        poly(c,[(x,y-9),(x-36,y-179),(x,y-199),(x+36,y-179)],mint)
        line(c,[(x,y-9),(x,y-199)],cream,3)
    else:
        oval(c,x,y-17,68,21,red)
        oval(c,x,y-35,64,22,'e4454d')
        for i in range(6):line(c,[(x+18+i*7,y-30),(x+36+i*7,y+6)],gold,5)

porchcam=R.Cam(-680,5.9,1090)
@place('porch',dict(visitor=(1200,964),bell=(1430,956),host=(1080,949),window=(1200,398),path=(1780,1190),inside=(721,1170)),
       lens=porchcam,views=dict(door=(1200,750,1210),up=(1200,213,738)),
       zones=[(0,975,2400,1350),(920,890,1480,978),(1100,380,1300,550)])
def porch(L,o):
    """The thirty-one mornings."""
    v=o['variant'] or 'out1'
    inside=v.startswith('in')
    day=int(v[2:] if inside else v[3:])
    closed=o.get('closed',False)
    c=L.ctx['mid']
    if inside:
        winter(c,'day',780)
        for x in (0,1530):
            grad(c,x,0,870,1350,'ca775d','ffe4b6')
            for j in range(11):rect(c,x+j*82,0,7,1350,cream,.24)
        rect(c,0,0,2400,323,'d6946f')
        grad(c,0,1095,2400,255,wood,'f4ab72')
        floor_lines(c,1095,1350,cream)
        for x in (842,1514):box(c,x,290,48,818,wood)
        box(c,845,286,717,50,wood)
        plant(c,524,1136,2)
        box(c,1752,501,367,61,wood)
        for x in (1810,1938,2066):oval(c,x,534,14,14,gold)
        line(c,[(1924,538),(1905,835)],red,49)
        line(c,[(1955,540),(1997,775)],red,47)
        if not closed:
            poly(c,[(1517,331),(1966,92),(1966,1283),(1517,1094)],mint)
            poly(c,[(1570,402),(1907,250),(1907,703),(1570,720)],'2b6660')
            oval(c,1887,815,30,28,gold)
        else:
            c=L.front(1096)
            box(c,888,334,628,762,mint)
            for y in (393,782):box(c,946,y,501,249,'2b6660')
            oval(c,949,716,29,29,gold)
        if not closed:
            oval(c,1192,994,289,32+day,'ffffff',0,.35+day/60)
            doorstep(c,998,1012,'cake' if day==1 else ('umbrella' if day%2==0 else 'scarf'))
        return
    winter(c,'day',900)
    box(c,278,-10,1844,983,'da8060')
    for y in range(0,959,61):
        box(c,280,y,1840,59,'e2976e',2)
    box(c,1025,29,350,284,wood)
    grad(c,1047,51,306,250,'483151','fcad67')
    box(L.front(542),999,289,403,37,cream)
    c=L.front(545)
    for x in (451,1615):window(c,x,505,329,281,'dusk')
    box(c,979,389,442,552,cream)
    box(c,999,410,402,531,'522d42')
    if closed:
        box(c,1000,410,400,526,mint)
        for y in (455,708):box(c,1040,y,320,182,'27675c')
        oval(c,1347,676,21,21,gold)
    else:
        poly(c,[(1000,410),(1111,465),(1111,895),(1000,938)],mint)
        oval(c,1092,684,13,13,gold)
    box(c,1444,627,38,63,cream)
    oval(c,1463,657,13,13,gold)
    box(c,633,939,1134,122,wood)
    box(c,612,934,1176,31,cream)
    box(c,678,1054,1045,46,wood)
    box(c,747,1099,907,42,'ba7156')
    for x in (733,1614):
        box(c,x,372,62,582,cream)
        box(c,x-18,851,98,111,wood)
    box(c,581,332,1238,76,wood)
    box(c,562,309-day,1276,44+day,'ffffff',21)
    for x in (325,2075):
        oval(c,x,1056,540,62+day*4,'edf7ff',0)
    doorstep(c,891,953,'cake' if day==1 else ('umbrella' if day%2==0 else 'scarf'))

@place('park',dict(ben=(740,1190),omar=(1420,1190),dog=(2120,1010),path=(222,1180)),
       dict(lee=(1760,974,-1),west=(400,974,1),middle=(1080,974,1)),
       zones=[(0,864,2400,989),(0,1110,2400,1350),(2010,980,2400,1120)],
       views=dict(lee=(1880,798,1010),board=(1080,811,655)))
def park(L,o):
    """Chess corner."""
    c=L.ctx['mid']
    winter(c,'day',671)
    for x in range(20,2400,97):
        box(c,x,624,16,187,ink)
        oval(c,x+8,625,15,15,ink)
    for y in (654,759):box(c,0,y,2400,12,ink)
    for x in (28,729,1448,2294):
        tree_round(c,x,828,1.92,x,bare=True)
        oval(c,x,829,181,32,'ffffff',0)
    for x in (400,1080,1760):
        oval(c,x,1054,296,60,'97afcd',0,.46)
        box(c,x-85,868,170,106,'868999')
        box(c,x-117,854,234,33,'c8c4c1')
        f=L.front(1085)
        box(f,x-70,860,140,225,'9896a1')
        box(f,x-118,1041,236,44,'777883')
        box(f,x-222,785,444,127,'9d9ba6')
        box(f,x-222,764,444,112,'d7d0ca')
        for i in range(8):
            for j in range(8):
                a,b=x-156+i*39,774+j*11
                rect(f,a,b,39,11,cream if (i+j)%2 else wood)
                if j in (1,6) and i not in (3,5):
                    col=ink if j==1 else cream
                    box(f,a+12,b-14,15,23,col,4,1)
                    oval(f,a+19,b-16,10,10,col,1)

@place('bedroom',dict(ben=(1640,1060),foot=(1785,980),front=(1140,1230)),
       dict(bed=(1070,1070,1)),tod='night',views=dict(call=(784,783,1060),phone=(663,839,538)),
       zones=[(0,1100,2400,1350),(1520,920,2400,1110),(0,920,480,1110)])
def bedroom(L,o):
    """The call at 00:01."""
    c=L.ctx['mid']
    room(c,('191d40','585182') if o['tod']=='night' else ('ffc895','fff2c8'),('493e63','22253f') if o['tod']=='night' else ('cb8155','ebaa77'),902)
    window(c,1385,145,637,507,o['tod'])
    if o['tod']=='night':oval(c,1811,253,66,66,cream,0)
    halo(c,1811,253,261,277,'c5deff',.56)
    poly(c,[(1385,652),(2022,652),(1330,1350),(233,1350)],'c4daff',0,.18)
    for x in (1341,1989):
        for j in range(3):box(c,x+32*j,84,42,744,'4b3963',20)
    for x,y in ((361,267),(623,198),(873,311)):
        box(c,x,y,201,252,ink)
        box(c,x+12,y+12,177,228,'635e8c')
        oval(c,x+93,y+91,53,53,'cea0a2')
        line(c,[(x+19,y+122),(x+162,y+68)],cream,7)
    oval(c,1240,1105,791,127,'443055')
    box(c,788,604,72,468,'653954',16)
    box(c,838,908,706,170,'4a3249')
    box(c,839,852,698,132,'cecde5',39)
    box(c,851,782,221,113,'ede7fa',51)
    box(c,1068,834,492,181,'598da2',27)
    for x in range(1090,1510,69):rect(c,x,840,16,166,'aad2db',.36)
    box(c,1052,829,63,191,'9ecbcd',20)
    box(c,509,862,284,199,'694560')
    for y in (893,976):
        box(c,525,y,252,74,'86546a')
        oval(c,649,y+34,10,10,gold)
    box(c,489,838,326,48,'9d6370')
    box(c,527,763,173,88,ink)
    digits(c,615,805,49,'00:01' if o['tod']=='night' else '15:00')

def call(s,tod,v,ring=False,phone=True):
    def draw(c):
        c.save()
        c.translate(745,860)
        c.scale(.69,.69)
        c.translate(-745,-860)
        if ring:halo(c,743,815,224,243,'88fff9',.66+.24*sin(10*s.u))
        box(c,707,743,77,117,ink,12)
        box(c,713,751,65,98,'51bbaa' if ring else '433854',9)
        if ring:
            label(c,'Omar',746,789,19,cream)
            oval(c,746,826,11,11,cream)
        c.restore()
    if phone:s.put(961,draw)
handlers['mn_bedroom']=call

@place('street',dict(ben=(246,1130),omar=(550,1130),one=(1210,1100),two=(1490,1110),three=(1770,1100),four=(2040,1110)),
       back=984,views=dict(hits=(1280,625,1860)))
def street(L,o):
    """Snowball ricochet."""
    import la_props as P
    c=L.ctx['mid']
    winter(c,'day',731)
    grad(c,0,763,2400,112,'7987a0','a1aabc')
    for x in range(12,2400,260):rect(c,x,813,131,8,cream)
    with cam.on():
        P.bus_shelter(c,*cam.world(1765,944),wm=3.2,roof=red,ad=(mint,'BUS'))
        P.bin_(c,*cam.world(1090,968),col=mint,hm=.87,wm=.55)
    box(c,648,478,22,484,ink)
    box(c,532,423,254,132,red,24)
    label(c,'SLOW',659,511,64,cream)
    box(c,531,413,254,24,'ffffff')

@place('phone',dict(selfie=(1200,2000)),lens=R.Cam(400,1.45,1080),zones=[(500,1830,1900,2100)])
def phone(L,o):
    """Landscape phone display."""
    c=L.ctx['mid']
    if o['variant']=='roof':
        c.set_source_surface(*_surface(bake('rooftop:dusk').convert('RGBA')))
        c.paint()
    elif o['variant']=='list':
        rect(c,0,0,2400,1350,'202138')
        label(c,'How to remember Omar',1200,192,77,cream)
        for j in range(21):
            x,y=292+625*(j//7),263+131*(j%7)
            box(c,x,y,563,106,'3b3956',19)
            oval(c,x+64,y+52,32,32,'fc695b')
            poly(c,[(x+55,y+35),(x+55,y+69),(x+80,y+52)],cream,0)
            label(c,'LIST  %02d'%(j+1),x+229,y+70,47,cream)
            label(c,'DEC %d'%(10+j),x+453,y+69,40,'ffc885')
    elif o['variant']=='whisper':
        grad(c,0,0,2400,1350,'1f203f','5c4774')
        window(c,1330,79,777,1115,'night')
        lamp(c,427,573)
    else:
        for i in range(13):
            for j in range(8):box(c,i*197,j*197,194,194,'bce8db',7,2)
        box(c,221,277,590,974,cream,111)
        box(c,259,312,513,905,'74b5bb',85)
        line(c,[(1730,582),(2260,582)],ink,35)
        box(c,1811,551,329,711,'ec907d',33)
        rect(c,1816,1100,319,42,cream)

def screen(s,tod,v,over=None,progress=None,who='BEN'):
    if v not in ('roof','list'):
        s.on(who,'idle','selfie',over=dict(motion_yaw=0,look=(0,0)) | (over or {}),
             **({} if v=='whisper' else dict(outfit='tee',wear=dict(top='fff5dc'))))
    def bezel(c):
        if v not in ('roof','list','whisper'):
            box(c,955,1012,490,548,'fff5dc',95)
            box(c,948,968,504,133,'fffbee',52)
            rect(c,969,1052,462,21,mint)
            line(c,[(1350,1130),(1321,1350)],'d6c9b0',10)
        for x in (0,2220):rect(c,x,0,180,1350,ink)
        for y in (0,1270):rect(c,0,y,2400,80,ink)
        for x in (178,2222):line(c,[(x,77),(x,1271)],'797286',7)
        oval(c,88,674,39,39,'161325')
        oval(c,79,662,12,12,'686084')
        box(c,2290,475,19,400,'928b96',9)
        if v not in ('roof','list'):
            if v=='whisper':label(c,"Don't show Omar",570,186,62,cream)
            p=min(1,max(0,s.u/12 if progress is None else progress))
            line(c,[(302,1208),(2098,1208)],cream,12)
            line(c,[(302,1208),(302+1796*p,1208)],red,14)
            oval(c,302+1796*p,1208,22,22,'ff6357')
    s.put(2200,bezel)
handlers['mn_phone']=screen

@place('watch',dict(wrist=(1200,1040)))
def watch(L,o):
    """Macro of Ben's red wristwatch."""
    c=L.ctx['mid']
    grad(c,0,0,2400,1350,'cb846a','ffdbaf')
    for i in range(3):
        line(c,[(2140+i*76,271),(2119+i*76,692),(2163+i*76,978)],'bf765a',10,.4)
    for x in (705,1395):
        box(c,x,-55,299,1490,'902234',65)
    box(c,761,-100,876,1550,red,65)
    for y in range(0,1350,71):box(c,808,y,784,34,'9f2037')
    for x in (308,1961):
        for y in (392,793):box(c,x,y,131,181,'781d36',31)
    box(c,366,164,1668,1022,'871c31',216)
    box(c,391,182,1618,963,'f24743',190)
    box(c,462,256,1476,799,ink,140)
    box(c,529,323,1342,665,'1e1524',84)
    for x in (527,1873):
        for y in (319,1009):
            oval(c,x,y,29,29,'ac9b99')
            line(c,[(x-13,y+13),(x+13,y-13)],ink,8)
    halo(c,1200,644,755,452,'ff3e37',.2)
    poly(c,[(728,329),(898,329),(599,961),(542,905)],cream,0,.05)

def readout(s,tod,v,time='00:01'):
    s.put(1200,lambda c:digits(c,1200,657,246 if len(time)>5 else 379,time))
handlers['mn_watch']=readout

@place('list',dict(display=(1200,1000)))
def lists(L,o):
    phone(L,dict(o,variant='list'))
handlers['mn_list']=lambda s,tod,v:screen(s,tod,'list')

def checkout_alias():
    key='supermarket'
    m=marks(key)
    R.register('mn_checkout',R.CAMS[key],m['world'],R.FLOORS[key],R.BLOCKS[key],
               framings=R.FRAMES[key],props=m['props'],tops=m['tops'])
    R.ENGINE_SETS.add('mn_checkout')
    R.MODULE['mn_checkout']=__file__
    S.stage('mn_checkout',tod='day',native=True,info='Checkout')(S.DRAW[key])
checkout_alias()

# Audience seen from the stage. One half-size plate per lighting cue.
REVERSE_SINGLES = frozenset("""
c05_n3_02 c05_n5_01 c05_n6_01 c07_b1_02 c07_b2_01 c07_n6_01
c07_n8_01 c07_n10_03 c07_n11_01 c07_n13_01
""".split())

@lru_cache(2)
def _reverse_plate(state):
    night=state=='night'
    rng=Random(3131)
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,1200,675)
    c=cairo.Context(sf)
    c.scale(.5,.5)
    grad(c,0,0,2400,1350,*(
        ('22172f','734269') if night else ('632944','ef9659')))
    for x in range(0,2500,180):
        rect(c,x,200,21,630,'331a30',.36)
        halo(c,x+86,548,113,252,'ffac51',.28)
    for row in range(2):
        pts=[]
        for x in range(-20,2500,61):
            y=410+117*row+58*sin(x/139+row*.92)
            pts.append((x,y))
        line(c,pts,'40233c',4)
        for x,y in pts:
            halo(c,x,y+9,48,48,'ffb331',.88)
            oval(c,x,y+9,11,14,'ffecad',0)
    for j in range(5):
        y=627+95*j+j*j*7
        r=29+j*8
        for x in range(-50+j%2*51,2540,3*r):
            a=x+rng.randrange(-14,14)
            b=y+rng.randrange(-22,19)
            shade=rng.choice(('39203d','46283e','271b36') if night else ('583046','482439','683544'))
            oval(c,a,b+r*2,1.64*r,1.43*r,shade,0)
            oval(c,a,b,r,r*1.17,shade,0)
            if rng.random()<.45:oval(c,a+r*.61,b-r*.89,r*.5,r*.51,shade,0)
            oval(c,a,b+.24*r,r*.71,r*.76,'f99763',0,.14)
            box(c,a-r*1.39,b+2*r,r*2.78,100,'491d39' if night else '82354a',19,0)
    if night:
        for _ in range(224):
            c.save()
            c.translate(rng.randrange(2400),rng.randrange(1350))
            c.rotate(rng.random()*pi)
            rect(c,-6,-13,12,26,gold)
            c.restore()
    im=Image.frombytes('RGBA',(1200,675),bytes(sf.get_data()),'raw','BGRA')
    return _surface(im.filter(ImageFilter.GaussianBlur(3.6)))[0]

def hall_reverse_bg(c,state='dusk'):
    c.save()
    c.scale(2,2)
    c.set_source_surface(_reverse_plate(state),0,0)
    c.get_source().set_extend(cairo.EXTEND_PAD)
    c.paint()
    c.restore()
