"""Gull Rock town stages. Import once and call live(scene, **controls) before actors."""
from math import pi, sin, cos
from random import Random
from filmkit.lib import SL, M, A, K, FX, OB
import la_props as P
from la_core import (box,rect,oval,poly,line,label,grad,halo,plant,wall_frame,
                     floor_lines,sky,house_row,tree_round,hedge,hexmix,books_row)
R,S=SL.R,SL.S
ink,cream,gold,oak,mint,pine='283447','fff2cd','ffbb4e','985738','6bb5a2','226461'
cam=R.Cam(510,1.85,1080)
actions={}
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake

def stage(name,points,seats,views,zones,tod='day'):
    key='gr_'+name
    def reg(fn):
        floors=[[cam.world(x,y) for x,y in ((a,b),(d,b),(d,e),(a,e))] for a,b,d,e in zones]
        R.register(key,cam,{k:cam.world(*p) for k,p in points.items()},floors,[],
                   {k:(*cam.world(x,y),'front',.30) for k,(x,y) in seats.items()},
                   framings=dict(low=(1200,1000,1210),**views))
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        @S.stage(key,native=True,tod=tod,info=fn.__doc__ or name)
        def paint(L,o):
            if o['variant']=='high': high_plate(L.ctx['mid'],key,o['tod'])
            else: fn(L,o)
        return fn
    return reg

def live(s,**kw):
    name,tod,v=SL.parse(s.stage)[:3]
    if v=='high':
        high_live(name,s.put,kw.pop('t',s.u),tod,kw)
    elif name in actions:
        actions[name](s.put,kw.pop('t',s.u),tod,v,**{**SL.parse(s.stage)[3],**kw})

def chairs(c,*points):
    with cam.on():
        for x,y in points: P.chair(c,*cam.world(x,y),col='b7764a',leg_col=oak,wd=.53)

def clock(c,x,y,r,minutes):
    oval(c,x+5,y+9,r,r,ink,0,.24)
    oval(c,x,y,r,r,pine,5)
    oval(c,x,y,r*.9,r*.9,cream)
    def p(n,l): return x+r*l*sin(n*pi/30),y-r*l*cos(n*pi/30)
    for n in range(60): line(c,[p(n,.83),p(n,.69 if n%5==0 else .78)],ink,4 if n%5==0 else 1)
    for n,l,w in [(minutes/12,.48,8),(minutes,.68,5)]: line(c,[p(n,-.09),p(n,l)],ink,w)
    oval(c,x,y,6,6,gold,2)

def room(c,col='f4d4a3',floor=920):
    grad(c,0,0,2400,floor,col,hexmix(col,oak,.21))
    for x in range(0,2400,65): rect(c,x,0,25,floor,cream,.10)
    rect(c,0,floor-300,2400,300,pine)
    for x in range(0,2400,84): box(c,x,floor-280,81,275,mint,3,2,.54)
    box(c,-6,floor-312,2412,24,oak)
    grad(c,0,floor,2400,1350-floor,'966044','ecc28a')
    floor_lines(c,floor,1350,oak,step=148,rows=(964,1026,1110,1220),a=.65)
    box(c,-6,floor-23,2412,26,oak)

def pane(c,x,y,w,h,night=False,open_=False):
    box(c,x-19,y-19,w+38,h+38,oak,8,5)
    c.save()
    c.rectangle(x,y,w,h); c.clip()
    sky(c,x,y,w,h,'night' if night else 'day',False)
    house_row(c,y+h+53,Random(4),x0=x-34,x1=x+w,lit=.7 if night else 0)
    if night: rect(c,x,y,w,h,'12304b',.52)
    c.restore()
    if not open_:
        for f in (.13,.25,.65): line(c,[(x+w*f,y+h*.7),(x+w*(f+.21),y+h*.15)],cream,21,.24)
        rect(c,x+w/2-8,y,16,h,cream)
        rect(c,x,y+h*.32,w,14,cream)
    box(c,x-35,y+h,w+70,24,cream)

def counter(c,x,y,n):
    for i in range(n):
        a=x+i*166
        box(c,a,y,166,210,pine,3)
        box(c,a+8,y+14,150,182,mint)
        box(c,a+17,y+25,132,51,'94ccaf')
        box(c,a+54,y+40,58,10,gold)
    box(c,x-10,y-12,n*166+20,32,cream)

def pendant(c,x,y):
    line(c,[(x,0),(x,y)],ink,8)
    oval(c,x,y+69,33,36,cream)
    poly(c,[(x-30,y),(x+30,y),(x+117,y+68),(x-117,y+68)],pine,5)
    box(c,x-117,y+62,234,14,gold)

def door(c,x,y):
    box(c,x-18,y-560,342,560,oak)
    box(c,x,y-542,306,542,pine)
    pane(c,x+48,y-498,210,190,True)
    box(c,x+31,y-229,244,188,mint)
    oval(c,x+274,y-257,14,14,gold)

def bench(c,x,y,w):
    for a in (x+32,x+w-63): box(c,a,y+5,35,233,oak,4,4)
    box(c,x,y,w,48,oak,10,4)
    box(c,x-6,y-27,w+12,57,'df9354',14,5)
    for i in range(3): line(c,[(x+14,y-14+13*i),(x+w-14,y-14+13*i)],oak,2,.39)

home_seats=dict(ben=(916,1090),rosie=(1484,1090))
@stage('home',dict(center=(1210,993),door=(255,1010),lift=(1800,995),sink=(960,965),
                   left=(530,1150),right=(1810,1150),front=(1200,1300)),home_seats,
       dict(ben=(916,812,700),rosie=(1484,812,700),table=(1200,831,1240),
            clock=(1705,329,492),window=(966,532,1120),fridge=(2010,666,1080),step=(368,970,780)),
       [(0,940,2400,1020),(0,1020,680,1350),(1720,1020,2400,1350),(680,1240,1720,1350)],'night')
def home(L,o):
    """Sunday kitchen. Back-door axis, table reverses, sink reverse and garden."""
    c=L.ctx['mid']
    v=o['variant']
    night=o['tod']=='night'
    if v in ('front','garden'):
        sky(c,0,0,2400,990,o['tod'])
        house_row(c,899,Random(11),lit=.65)
        hedge(c,0,2400,951,170)
        grad(c,0,936,2400,414,'799953','c3cd76')
        poly(c,[(190,956),(600,956),(1020,1350),(-180,1350)],'cea780')
        box(c,117,-130,1840,1071,'efbc89')
        for y in range(0,922,49): line(c,[(119,y),(1955,y)],oak,3,.44)
        box(c,110,907,1856,44,oak)
        door(c,228,915)
        pane(c,728,416,562,321,night)
        pane(c,1450,389,348,353,night)
        box(c,197,908,378,61,oak)
        if v=='garden':
            c.save(); c.rectangle(730,420,559,316); c.clip()
            chairs(c,(1000,818))
            c.restore()
        plant(c,644,964,1.35)
        tree_round(c,2222,1010,2.7,5)
        if night: rect(c,0,0,2400,1350,'082a42',.68)
        rect(c,1460,400,328,332,gold,.62)
        halo(c,1610,551,405,409,gold,.44)
        return
    room(c)
    if v=='window':
        door(c,258,920)
        wall_frame(c,810,237,488,284)
        counter(c,1770,710,4)
        plant(c,1965,698,1.6)
        books_row(c,2090,698)
    elif v in ('ben','rosie'):
        a=0 if v=='ben' else 1330
        pane(c,a+150,193,670,436,night)
        counter(c,a,710,6)
        plant(c,a+635,697,1.3)
        wall_frame(c,2130-a,246,217,284)
        door(c,1750 if a==0 else 175,920)
    else:
        pane(c,632,174,692,464,night,v=='open')
        counter(c,480,710,8)
        plant(c,584,696,1.17)
        box(c,807,686,343,37,'739995')
        line(c,[(985,682),(985,592),(1060,592),(1060,627)],ink,22)
        line(c,[(985,682),(985,592),(1060,592),(1060,627)],cream,14)
        wall_frame(c,119,271,223,273)
        for i in range(3): box(c,1455+i*71,626,59,70,[oak,cream,pine][i])
    pendant(c,1200,95)
    oval(c,1200,1187,585,94,ink,0,.22)
    chairs(c,*home_seats.values())

def fridge(c,lift):
    y=932-lift
    oval(c,2103,932,201,27,ink,0,.34)
    box(c,1916,y-498,375,498,pine,32,6)
    for top,h in ((y-497,151),(y-343,335)):
        box(c,1917,top,354,h,'a9d9be',24,5)
        box(c,1936,top+31,20,89,cream)
        line(c,[(1975,top+15),(2211,top+15)],cream,6,.65)
    box(c,2086,y-300,116,121,cream,2)
    poly(c,[(2100,y-236),(2144,y-272),(2188,y-236)],oak)
    box(c,2113,y-236,63,40,gold,2)
    oval(c,2142,y-294,14,14,'ce7285')

def breakfast(c,sun,jam,toast):
    bench(c,730,964,940)
    for x in (925,1475):
        oval(c,x,953,105,18,cream)
        oval(c,x,953,77,11,'e4be88',2)
    if sun:
        c.save(); c.rectangle(732,936,936,56); c.clip()
        x=640+1260*sun
        poly(c,[(0,932),(x,932),(x-65,999),(0,999)],'fff594',0,.65)
        c.restore()
    if jam:
        oval(c,1190,960,65,10,ink,0,.3)
        from gr_things import prop
        prop(c,'jam',1190,902,2.8)
        halo(c,1164,862,115,104,'ffed7a',sun*.9)
        for a in (0,pi/2):
            dx,dy=36*sun*cos(a),36*sun*sin(a)
            line(c,[(1164-dx,862-dy),(1164+dx,862+dy)],cream,6,sun)
    if toast is not None:
        for x,w,h in ((1534,56,78),(1595,63,97)):
            y=924-h-95*toast
            box(c,x,y,w,h,'e2a651',13,4)
            box(c,x+7,y+8,w-14,h-18,cream,8,1)
        box(c,1519,859,144,96,pine,21,4)
        box(c,1532,870,115,65,mint,15)
        oval(c,1614,904,14,14,gold)

def morning(put,t,tod,v,sun=None,lamp=1,minutes=None,lift=0,toast=0,jam=True,
            step=0,gutter=0,car=True,table=True,**kw):
    sun=(1 if tod=='day' else 0) if sun is None else sun
    if v in ('front','garden'):
        def garden(c):
            if v=='garden':
                box(c,1558,464,127,164,cream,1)
                label(c,'BANK',1621,491,31,ink)
                box(c,1571,518,100,55,pine,1)
                for y in (586,597,608): line(c,[(1570,y),(1673,y)],ink,3)
            box(c,172,962+step*19,427,36,oak)
            line(c,[(1900,304),(1900,911),(1953,935)],ink,33)
            line(c,[(120,292),(1280,292+gutter*91),(1935,292)],ink,39)
            line(c,[(120,288),(1280,288+gutter*91),(1935,288)],mint,23)
            if lamp and v=='garden':
                rect(c,729,417,559,319,gold,.43*lamp)
                halo(c,1000,566,504,403,gold,.42*lamp)
        put(800,garden)
        if v=='garden':
            def siding(c):
                rect(c,730,753,558,154,"efbc89")
                for y in (784,833,882): line(c,[(730,y),(1288,y)],oak,3,.44)
                if tod=="night": rect(c,730,753,558,154,"082a42",.68)
            put(960,siding)
            put(980,lambda c:box(c,730,700,558,46,oak))
            put(982,lambda c:box(c,696,740,631,24,cream))
        if v=='front' and car:
            def auto(c):
                with cam.on(): P.car_side(c,*cam.world(1380,1110),col='dea54c')
            put(1110,auto)
        return
    def back(c):
        clock(c,1140 if v in ("ben","rosie") else 1705,329,101,minutes if minutes is not None else (410 if tod=='day' else 300+101*sun))
        if v in ('','door','open'):
            if kw.get('horse',False):
                from gr_things import prop
                prop(c,'horse',2110,897,1.52)
            fridge(c,lift)
        if tod=='night' and sun and v!='window':
            c.save(); c.push_group()
            if v in ('ben','rosie'): pane(c,150 if v=='ben' else 1480,193,670,436)
            else:
                pane(c,632,174,692,464,False,v=='open')
                line(c,[(985,682),(985,592),(1060,592),(1060,627)],ink,22)
                line(c,[(985,682),(985,592),(1060,592),(1060,627)],cream,14)
            c.pop_group_to_source(); c.paint_with_alpha(sun); c.restore()
        rect(c,0,0,2400,1350,'09283e' ,(.79-.29*lamp)*(1-sun))
        halo(c,1200,182,375,306,gold,.78*lamp*(1-sun))
        halo(c,1200,874,741,747,'ffd989',.37*lamp*(1-sun))
        if sun:
            x=-800+sun*1250
            for dx in (0,336):
                poly(c,[(x+dx,0),(x+dx+298,0),(x+dx+1280,1350),(x+dx+982,1350)],'fff69c',0,.28*sun)
            halo(c,823,405,924,773,'ffe47c',sun*.6)
    put(916,back)
    if table:
        def front(c):
            c.push_group()
            breakfast(c,sun,jam,toast)
            pattern=c.pop_group()
            c.set_source(pattern); c.paint()
            c.set_source_rgba(.04,.14,.21,(1-lamp)*.68*(1-sun)); c.mask(pattern)
            halo(c,1193,943,684,278,'fff28b',.35*sun)
        put(1160,front)
    if v=='window':
        put(1360,lambda c:counter(c,375,1275,10))
actions['gr_home']=morning

def layout(key,points,seats,zones,views=None):
    floors=[[cam.world(x,y) for x,y in ((a,b),(d,b),(d,e),(a,e))] for a,b,d,e in zones]
    R.register(key,cam,{k:cam.world(*p) for k,p in points.items()},floors,[],
               {k:(*cam.world(x,y),'front',.30) for k,(x,y) in seats.items()},
               framings=views or R.FRAMES[key.split('+')[0]])

for v in ('garden','front'):
    layout('gr_home+'+v,dict(center=(372,1060),left=(516,1168),right=(2110,1168),step=(385,1002)),
           dict(mom=(1000,818)) if v=='garden' else {},[(0,986,2400,1350)])

street=[(0,980,2400,1350)]
pair=dict(center=(1200,1110),left=(435,1180),right=(1950,1180))
@stage('tram',dict(pair,push=(1410,1050),bag=(1610,1130)),{},
       dict(nose=(1280,746,1280),hole=(1650,685,1380),judge=(1720,687,940)),street)
def tram(L,o):
    """Castle Hill viaduct, breach, banking hall and judge."""
    c=L.ctx['mid']; v=o['variant']
    if v=='aisle':
        aisle(c)
        return
    if v=='court':
        room(c,'cf9564')
        for x in range(70,2400,353):
            box(c,x,0,67,918,oak)
            box(c,x+8,0,15,900,gold,0,0,.44)
        wall_frame(c,553,173,492,295)
        oval(c,1720,329,158,158,oak,6)
        oval(c,1720,329,136,136,gold,5)
        line(c,[(1720,244),(1720,418)],ink,13)
        line(c,[(1620,282),(1820,282)],ink,10)
        for x in (1648,1792):
            line(c,[(x-48,369),(x,282),(x+48,369)],ink,5)
            poly(c,[(x-51,369),(x+51,369),(x,401)],pine)
        chairs(c,(1720,982))
        plant(c,253,924,2)
        return
    if v=='inside':
        room(c,'e8cea3')
        for x in (87,1790,2090):
            box(c,x,199,244,716,oak)
            for j in range(5):
                for i in range(2):
                    a,b=x+i*115+9,217+134*j
                    box(c,a,b,110,128,'677476')
                    oval(c,a+55,b+64,14,14,gold)
        pendant(c,1584,81)
        return
    sky(c,0,0,2400,960,'day')
    house_row(c,812,Random(3),hmin=294,hmax=470)
    for i in range(5):
        tree_round(c,60+i*303,840,1.53,i,cols=('b86639','e69e43','a44e39'))
    grad(c,0,901,2400,449,'826862','d3ab80')
    poly(c,[(0,691),(1460,901),(1490,986),(0,774)],'ceac87')
    for y in (845,910):
        line(c,[(0,y),(1520,y+200),(2400,y+200)],ink,19)
        line(c,[(0,y-6),(1520,y+194),(2400,y+194)],cream,5)
    line(c,[(0,92),(1480,289)],ink,7)
    box(c,1400,-25,1050,985,'ddb181',3,5)
    for y in range(300,960,72): line(c,[(1400,y),(2400,y)],oak,3,.5)
    pane(c,1577,445,539,423)
    for x in (1420,2190):
        box(c,x,270,131,682,cream)
        for a in range(x+16,x+130,29): box(c,a,308,12,578,'deb886',4,0)
        for y in (260,888): box(c,x-25,y,184,71,cream)
    box(c,1364,63,1081,205,pine,7,7)
    label(c,'BANK',1875,181,121,cream)
    rng=Random(7)
    for i in range(58):
        x,y=rng.randrange(2400),rng.randrange(1080,1350)
        oval(c,x,y,13,4,rng.choice([oak,gold]),1)

layout('gr_tram+court',dict(pair,center=(960,1110),right=(2140,1200)),dict(judge=(1720,982)),
       [(0,968,1190,1350),(1190,1130,2400,1350)])

def tramcar(c,x,y,angle=0):
    c.save(); c.translate(x,y); c.rotate(angle)
    line(c,[(-686,-584),(-858,-694),(-727,-776)],ink,14)
    box(c,-1872,-603,1869,534,pine,44,8)
    box(c,-1880,-620,1880,52,oak,22,6)
    box(c,-1872,-561,1869,307,'ffd486',27,6)
    for a in range(-1810,-80,230):
        box(c,a,-528,198,236,ink,13)
        box(c,a+8,-519,182,218,'668889',12)
        line(c,[(a+16,-357),(a+141,-507)],cream,21,.22)
        box(c,a+20,-356,96,54,oak)
    for a in (-1590,-1350,-501,-249):
        oval(c,a,-74,77,77,ink)
        oval(c,a,-74,47,47,'798683')
        oval(c,a,-74,22,22,oak)
        for i in range(5):
            phase=i*2*pi/5+x/77
            oval(c,a+34*cos(phase),-74+34*sin(phase),5,5,ink,0)
    box(c,-1852,-152,1878,65,ink)
    rect(c,-1870,-239,1865,12,gold)
    oval(c,-58,-191,39,39,cream,5)
    label(c,'CASTLE HILL',-690,-191,52,cream)
    box(c,-244,-594,214,61,pine)
    label(c,'7',-135,-563,47,cream)
    c.restore()

def moneybag(c,x,y):
    oval(c,x,y,112,16,ink,0,.25)
    oval(c,x,y-80,88,86,'cea169',5)
    poly(c,[(x,y-143),(x-56,y-208),(x+58,y-203)],'cea169')
    box(c,x-32,y-164,64,17,oak)
    label(c,'$',x,y-79,87,pine)

def collision(put,t,tod,v,push=None,dust=0,bag=None,car=True,**kw):
    if v=='aisle':
        def rail(c):
            for a in (0,1670):
                for x in (a+70,a+585): box(c,x,975,74,375,ink)
                box(c,a,917,730,107,oak,24,6)
                box(c,a,859,730,94,'be7141',32,7)
        put(1340,rail)
        return
    if v=='repaired': return
    if v=='court':
        def dais(c):
            box(c,1200,871,1230,230,oak)
            for x in (1240,1610,1980): box(c,x,910,344,154,'bc7a4e',8,6)
            box(c,1177,848,1250,55,'81432f')
            box(c,1630,935,182,65,gold)
            label(c,'JUDGE',1721,965,39,ink)
        put(1100,dais)
        return
    inside=v=='inside'
    p=(1 if v in ('hole','inside') else 0) if push is None else push
    def draw(c):
        rng=Random(45)
        cx=717 if inside else 1739
        if p>.39:
            r=min(1,(p-.39)*3)
            pts=[(cx+477*r*cos(i*pi/17)*rng.uniform(.78,1.18),
                  665+351*r*sin(i*pi/17)*rng.uniform(.84,1.15)) for i in range(34)]
            poly(c,pts,'7a513b',14)
            c.save(); c.move_to(*pts[0])
            for pt in pts[1:]: c.line_to(*pt)
            c.close_path(); c.clip()
            if inside:
                sky(c,0,220,1500,800,'day')
                house_row(c,949,rng,hmin=300,hmax=427)
            else:
                grad(c,1100,200,1300,900,ink,'604346')
                for a in (1600,1850,2100): box(c,a,451,169,507,'605456')
            c.restore()
            for x,y in pts[::5]:
                line(c,[(x,y),(x+32,y-37),(x+14,y-63),(x+55,y-98)],ink,5)
        if car:
            c.save()
            if inside:
                polyline=[(338,1050),(270,942),(197,775),(237,632),(290,490),(371,230),(2400,0),(2400,1350)]
            else:
                polyline=[(0,0),(1792,0),(1769,472),(1834,641),(1740,762),(1815,949),(1799,1350),(0,1350)]
            c.move_to(*polyline[0])
            for pt in polyline[1:]: c.line_to(*pt)
            c.close_path(); c.clip()
            if inside: tramcar(c,856+568*p,1012)
            else:
                x=972+p*980
                tramcar(c,x,842+.132*x,max(.09,.132*(1-p*.3)))
            c.restore()
        if p>.39:
            for i in range(33):
                x,y=cx+rng.randrange(-474,490),rng.randrange(968,1058)
                poly(c,[(x-27,y),(x-12,y-rng.randrange(9,56)),(x+32,y-5)],rng.choice([oak,'e3b881','be8763']))
    put(1041,draw)
    if dust:
        def cloud(c):
            rng=Random(7)
            for i in range(44):
                f=(t*.68+rng.random())%1
                halo(c,(1040 if inside else 1590)+rng.uniform(-498,479),1010-575*f,161+f*126,96+f*131,cream,dust*(1-f)*min(1,12*f)*.71)
        put(1115,cloud)
    if (bag if bag is not None else inside): put(1132,lambda c:moneybag(c,1680,1140))
actions['gr_tram']=collision

@stage('night',pair,{},dict(cat=(1200,538,1360),pillow=(880,857,772),
       keys=(1190,759,1342),clock=(1210,331,704)),street,'night')
def night(L,o):
    """Dry night errands. Shutter, bakery, Tina, bedroom, piano or clock."""
    c=L.ctx['mid']; v=o['variant']
    if v in ('bedroom','piano','clock'):
        room(c,'b7c6af')
        pane(c,183,216,454,399,o['tod']=='night')
        wall_frame(c,1811,267,308,249)
        box(c,1660,624,590,28,oak)
        books_row(c,1680,624,16,7,85)
        plant(c,2154,622,1)
        if v=='bedroom':
            box(c,694,820,988,213,oak,21)
            box(c,672,681,53,361,oak)
            box(c,708,828,989,118,cream,36)
            box(c,1067,819,629,152,mint,26)
            for x in range(1111,1671,79): line(c,[(x,835),(x,948)],cream,9,.5)
            for i in range(31):
                a=Random(i+77)
                x,y=a.randrange(775,1660),a.randrange(135,569)
                poly(c,[(x+sin(j*pi/5)*(18 if j%2 else 8),y+cos(j*pi/5)*(18 if j%2 else 8)) for j in range(10)],gold,1)
        elif v=='clock': counter(c,770,710,5)
        else: chairs(c,(1200,1100))
        if o['tod']=='night': rect(c,0,0,2400,1350,'0b2b49',.56)
        halo(c,367,384,658,853,'a8e6fd',.32)
        return
    sky(c,0,0,2400,991,'night')
    house_row(c,924,Random(9),lit=.6)
    box(c,86,-170,2228,1131,'9f6854')
    for y in range(0,939,56):
        for x in range(87-(y//56%2)*70,2250,140):
            box(c,x,y,138,53,cream,4,2,.08)
    grad(c,0,949,2400,401,'94786c','c5b19a')
    floor_lines(c,950,1350,ink,step=373,a=.52)
    for x in (213,1932): pane(c,x,361,252,423,True)
    if v=='tina':
        c.save(); c.translate(1200,859); c.scale(1.76,1.76); c.translate(-1200,-725)
        box(c,711,157,978,622,oak)
        grad(c,740,187,920,560,'8e5441','ffcf83')
        for a in (744,1470):
            poly(c,[(a,189),(a+183,189),(a+98,469),(a+179,734),(a,734)],pine)
        box(c,668,723,1064,45,cream)
        c.restore()
    elif v=='bakery':
        door(c,1433,953)
        box(c,607,348,783,492,pine)
        grad(c,632,380,732,416,'aa693f','ffda81')
        for y in (543,744):
            for a in range(727,1340,180):
                oval(c,a,y-37,78,37,'d88838')
                for dx in (-43,0,43): line(c,[(a+dx-8,y-62),(a+dx+7,y-41)],cream,8)
            box(c,627,y,745,22,oak)
        for a in range(566,1790,96): box(c,a,274,96,117,cream if a%192<96 else pine,25)
    else:
        box(c,548,295,1305,661,ink)
        for a in (632,1661):
            box(c,a,491,126,441,pine)
            for y in range(512,922,64): box(c,a+8,y,110,48,oak)
        grad(c,781,343,851,591,'142638','677774')
    rect(c,0,0,2400,1350,'05263e',.65)
    if v!='tina':
        box(c,731,92,952,158,pine,18,7)
        label(c,'HONEY BAKERY' if v=='bakery' else 'HILL GARAGE',1200,173,79,cream)
    for a in (() if v=='tina' else (501,1899)):
        box(c,a-29,275,58,91,gold)
        halo(c,a,315,252,312,'ffcb63',.64)
    if v in ('tina','bakery'): halo(c,1140,611,821,610,'ffcf71',.48)

layout('gr_night+piano',dict(pair,center=(1200,1230)),dict(stool=(1200,1100)),[(0,975,700,1350),(1700,975,2400,1350),(700,1180,1700,1350)])
layout('gr_night+bedroom',pair,dict(bed=(1360,1030)),[(0,1055,2400,1350)])
S.MARKS['gr_night+bedroom']['seats']['bed']=(1360,867)
S.MARKS['gr_night+bedroom']['seat_h']['bed']=.58
def errands(put,t,tod,v,shutter=.67,cat=True,sleep=True,page=True,pillow=0,minutes=180,piano=0,**kw):
    def draw(c):
        if v=='tina':
            if cat:
                from gr_things import kevin
                kevin(c,1200,859,'asleep' if sleep else 'sit',6.05,t)
        elif v=='bedroom':
            if page:
                from gr_things import page as story
                c.save(); c.translate(924,810); c.scale(1,.44)
                story(c,0,0,2.65,reply=kw.get('reply',False))
                c.restore()
            c.save(); c.translate(749,830); c.rotate(-.46*pillow)
            box(c,-10,-80,257,86,'d9c7ae',37,4)
            line(c,[(17,-59),(186,-59)],cream,8)
            c.restore()
        elif v=='piano':
            c.save(); c.translate(0,-piano)
            box(c,795,463,810,497,'49313a',19,6)
            box(c,815,493,770,196,oak)
            box(c,776,446,848,38,'804937')
            for i in range(42):
                x=822+18*i
                box(c,x,718,18,62,cream,1,2)
                if i%7 in (0,1,3,4,5): rect(c,x+11,718,11,38,ink)
            box(c,797,778,806,29,oak)
            label(c,'GULL & SONS',1200,613,30,gold)
            c.restore()
        elif v=='clock': clock(c,1210,331,237,minutes)
        elif v!='bakery':
            c.save(); c.rectangle(565,302,1270,646); c.clip()
            for i in range(14):
                box(c,565,304+i*47-645*shutter,1270,48,'687c82',2)
            c.restore()
    put(955 if v=="piano" else 1035,draw)
actions['gr_night']=errands

def harbor(c,storm=False,h=534):
    sky(c,0,0,2400,h+120,'night' if storm else 'day')
    for i,col in enumerate(('91abba','678a97')):
        poly(c,[(0,h)]+[(x,h-65-69*sin(.006*x+i*2)-27*cos(x*.011)) for x in range(0,2521,90)]+[(2520,h)],col,0)
    house_row(c,h,Random(6),hmin=88,hmax=174,lit=.36 if storm else 0)
    if storm: rect(c,0,0,2400,h,'102735',.73)
    grad(c,0,h,2400,1350-h,*(['365668','102936'] if storm else ['81cccd','146374']))

def tide(c,t,storm=False,h=534):
    rng=Random(108)
    for i in range(315):
        x,y=rng.randrange(2400),rng.randrange(h,1350)
        x+=sin(2*t+i)*27
        w=(y-h+95)*.14
        line(c,[(x-w,y),(x,y+sin(3*t+i)*w*.14),(x+w*.54,y)],cream if i%3 else ink,2+w*.045,.29)
    if storm:
        from gr_storm import water
        water(c,t,'storm',1350,dict(height=67,phase=0,wind=1),horizon=h)

def shower(c,t,rain):
    rng=Random(91)
    for i in range(int(920*rain)):
        y=(rng.randrange(1500)+t*1350)%1500-100
        x=(rng.randrange(2520)-.2*y)%2520-50
        line(c,[(x,y),(x-10,y+50)],'f5ffff',2+i%3,.54)

pierpoints=dict(center=(1200,1030),left=(954,1160),right=(1446,1160),end=(970,827))
@stage('pier',pierpoints,dict(bench=(1200,912)),dict(dot=(1510,655,650),end=(1200,699,924)),
       [(900,820,1020,930),(1360,820,1500,930),(900,930,1500,990),(778,990,1622,1350)])
def pier(L,o):
    """March pier from the deck or the four bars of the cell."""
    if o['variant']=='cell':
        from gr_prison import masonry
        masonry(L.ctx['mid'],0,0,2400,1350,o['tod'],97)
    else:
        harbor(L.ctx['mid'],o['tod']=='storm' or o['variant']=='storm')
layout('gr_pier+cell',pair,{},street)
def jetty(put,t,tod,v,rain=None,dot=None,storm=False,bars=True,**kw):
    storm=storm or v=='storm' or tod=='storm'
    wet=(1 if storm else .12 if v=='rain' else 0) if rain is None else rain
    if v=='cell':
        import gr_prison as prison
        def distant(c):
            for x in range(795,1330,35):
                line(c,[(x,570),(x,603)],oak,5)
                line(c,[(x,600),(x+34,572)],ink,3)
            box(c,790,569,554,7,'bd8859',1)
            if dot if dot is not None else not storm:
                oval(c,1329,547,5,5,'e3a883',1)
                poly(c,[(1325,551),(1333,551),(1337,568),(1321,568)],'d81e32',1)
            if storm:
                from gr_storm import water
                water(c,t,'storm',629,dict(height=46,phase=1,wind=1),front=True)
            if wet: shower(c,t,wet)
        put(780,lambda c:prison.window(c,'storm' if storm or wet else tod,'window',t,
            kw.get('open',0),kw.get('lamp_on',False),False,bars,distant))
        return
    def deck(c):
        tide(c,t,storm)
        poly(c,[(890,798),(1510,798),(2100,1350),(300,1350)],oak,6)
        for i in range(11):
            y=800+26*i+3*i*i
            a=888-(y-800)*1.07
            poly(c,[(a,y),(2400-a,y),(2432-a-i*7,y+27+6*i),(a-32-i*7,y+27+6*i)],'ca9062' if i%2 else 'dea976',3)
            for x in (a+35,2365-a): oval(c,x,y+16,6,3,ink,0)
        for d in (-1,1):
            prev=None
            for j,y in enumerate((806,902,1060,1324)):
                x=1200+d*(298+(y-800)*1.07)
                w=20+j*9
                top=y-148-51*j
                box(c,x-w,top,2*w,y-top,oak)
                box(c,x-w-3,top,2*w+6,29,cream)
                if prev:
                    a,b=prev
                    line(c,[(a,b),((a+x)/2,(b+top)/2+81),(x,top+33)],ink,13)
                prev=x,top+33
        box(c,1049,845,28,94,oak)
        box(c,1323,845,28,94,oak)
        box(c,1029,830,342,33,'c28458')
        if wet: rect(c,0,0,2400,1350,'132e44',.36 if storm else .12)
    put(780,deck)
    if wet:
        def splashes(c):
            rng=Random(421)
            for i in range(int(122*wet)):
                y=rng.randrange(866,1340)
                x=1200+rng.uniform(-1,1)*(y-563)
                f=(rng.random()+t*2.3)%1
                oval(c,x,y,4+f*19,1+f*6,'d4f1ee',0,.51*(1-f))
        put(805,splashes)
    if storm:
        def breaker(c):
            from gr_storm import water
            water(c,t,'storm',1145,
                  dict(height=147,phase=1,wind=1),front=True)
        put(1290,breaker)
    if wet: put(1450,lambda c:shower(c,t,wet))
actions['gr_pier']=jetty

@stage('station',pair,{},dict(shelf=(1200,535,1520),mic=(1240,763,771),
        lens=(642,512,1150),entry=(1200,609,1650)),street)
def station(L,o):
    """Open arches and spring harbor. Lost property, radio and gallery."""
    c=L.ctx['mid']; v=o['variant']
    if v in ('lost','radio'):
        room(c,'f6dda8')
        pane(c,164,181,318,464)
        pane(c,1940,181,318,464)
        box(c,601,90,1198,159,pine,16,6)
        label(c,'LOST & FOUND' if v=='lost' else 'GULL ROCK RADIO',1200,171,87,cream)
        if v=='lost':
            box(c,586,287,1228,611,oak,12,6)
            for y in (472,673,873):
                box(c,619,y-166,1162,167,'5b4140')
                box(c,565,y,1270,29,'e9a560')
            for i in range(3):
                y=472+200*i
                for j in range(8):
                    x=703+j*141
                    a=(i*3+j)%5
                    if a==0:
                        box(c,x-42,y-130,84,128,'af7056')
                        box(c,x-26,y-145,52,17,gold)
                        rect(c,x-9,y-129,18,127,oak)
                    elif a==1:
                        oval(c,x,y-44,49,45,'805179')
                        box(c,x-65,y-28,130,25,'bb79a2')
                    elif a==2: clock(c,x,y-59,57,115+j*58)
                    elif a==3:
                        box(c,x-37,y-122,74,121,mint,13)
                        box(c,x-51,y-139,102,28,pine)
                        label(c,'?',x,y-69,61,cream)
                    else:
                        for d in (-1,1):
                            box(c,x+d*31-20,y-101,40,81,gold)
                            box(c,x+d*31-29,y-44,59,43,'e59c3c')
        else:
            for i in range(23):
                a=620+i*51
                box(c,a,308,43,491,'425866' if i%2 else '536976')
            box(c,801,387,798,150,ink)
            for j in range(25):
                h=18+77*abs(sin(j*2.11))
                box(c,823+30*j,465-h/2,17,h,mint,4,0)
        chairs(c,(1200,1050))
        plant(c,303,921,1.6)
        return
    harbor(c,False,506)
    if v=='helm':
        for x in (39,191,2063,2215): box(c,x,0,127,1010,pine)
        box(c,0,0,2400,147,pine)
        box(c,0,810,2400,185,pine)
        grad(c,0,991,2400,359,oak,'cf985d')
        floor_lines(c,991,1350,ink)
        return
    if v=='light':
        box(c,-80,-10,442,922,'416772')
        for y in range(43,879,137): box(c,-84,y,446,38,ink)
        grad(c,0,919,2400,431,'71878a','e7d4b2')
        floor_lines(c,919,1350,ink,a=.38)
        box(c,390,671,514,273,ink)
        box(c,348,652,598,67,pine)
        box(c,347,128,599,532,'99ddda',37,6,.73)
        for y in range(187,633,45): box(c,357,y,572,19,cream,9,1,.48)
        for x in (370,896): box(c,x,128,29,548,oak)
        poly(c,[(267,156),(645,-37),(1019,156)],pine,8)
        box(c,298,139,693,53,ink)
        return
    # Open passage cuts straight through the former prison.
    for x in (-160,1650):
        box(c,x,0,913,956,'768790')
        for j in range(10):
            for i in range(4):
                box(c,x+i*223,94*j,221,91,'94a4a6' if (i+j)%3 else '829398',5,2)
    box(c,-50,-48,2500,396,'7c8d92')
    box(c,511,77,1378,207,pine,13,8)
    label(c,'GULL ROCK RESCUE',1200,185,103,cream)
    for x in (695,1598):
        box(c,x,342,108,614,cream)
        for y in (375,871): box(c,x-19,y,150,82,'c7b59c')
    for x in (364,2036):
        oval(c,x,596,156,156,'e28b38',7)
        oval(c,x,596,81,81,'7b8990',5)
        for d in (-1,1):
            box(c,x-35,574+d*119,70,49,cream,4)
            box(c,x-23+d*119,562,46,68,cream,4)
    grad(c,0,951,2400,399,'a79579','faddaa')
    floor_lines(c,951,1350,oak,step=300,a=.31)
    poly(c,[(805,952),(1595,952),(1880,1350),(493,1350)],cream,0,.45)

for variant in ('lost','radio'):
    layout('gr_station+'+variant,dict(pair,center=(1200,1240)),dict(desk=(1200,1050)),
           [(0,980,584,1350),(1816,980,2400,1350),(584,1195,1816,1350)])
layout('gr_station+light',dict(pair,warden=(1210,1030)),{},street)
def rescue(put,t,tod,v,signal=1,turn=None,boats=2,wheel=0,keyring=True,**kw):
    def console(c):
        bench(c,624,930,1152)
        if v=='radio':
            box(c,719,796,289,122,ink)
            for i in range(12):
                h=12+signal*(38+34*sin(t*11+i*3))
                box(c,738+21*i,892-h,14,h,mint if i<9 else gold,2,0)
            oval(c,1352,922,68,12,ink)
            line(c,[(1352,922),(1352,790),(1352,755)],ink,17)
            box(c,1310,684,92,127,'acbebe',40,5)
            for y in range(706,796,16): box(c,1326,y,60,7,ink,3,0)
            box(c,1071,885,169,46,cream,3)
            for i in range(4): line(c,[(1088,896+7*i),(1225,896+7*i)],oak,2)
        else:
            for i in range(5): box(c,709+i*18,888-i*17,180,31,[pine,oak,gold][i%3])
            oval(c,1600,905,58,14,ink)
            oval(c,1600,875,46,37,gold)
            box(c,1585,828,30,15,oak)
            box(c,1453,843,17,63,oak)
            poly(c,[(1386,867),(1462,749),(1537,867)],pine)
            line(c,[(1396,861),(1462,760),(1528,861)],gold,3)
    if v in ('radio','lost'):
        put(1140,console)
        return
    def water(c):
        c.save()
        if v=='light': c.rectangle(946,513,1454,390)
        elif v=='helm': c.rectangle(318,513,1745,295)
        else: c.rectangle(804,513,792,432)
        c.clip()
        tide(c,t,False,515)
        for i in range(boats):
            x=(1120+(i*390+t*62)%1130) if v=='light' else 850+(i*359+t*62)%1180
            y=(580+i%3*86 if v=='light' else 606+i%3*91)+7*sin(t*3+i)
            line(c,[(x-150,y+14),(x+87,y+14)],cream,7)
            box(c,x-41,y-78,72,56,cream)
            box(c,x-29,y-69,48,21,pine)
            poly(c,[(x-93,y-33),(x+114,y-33),(x+71,y+13),(x-63,y+13)],oak)
        c.restore()
    put(801,water)
    if tod=='dusk': put(805,lambda c:rect(c,0,0,2400,1350,'f5a354',.31))
    if v=='helm':
        def bridge(c):
            import gr_things as things
            box(c,500,909,1410,319,oak,24)
            box(c,476,876,1458,86,pine)
            things.prop(c,'photo',1578,832,2.3)
            oval(c,1749,850,78,78,ink)
            oval(c,1749,850,65,65,cream)
            poly(c,[(1726,878),(1776,800),(1756,884)],pine)
            oval(c,1200,912,169,169,oak)
            oval(c,1200,912,136,136,pine)
            for i in range(8):
                a=wheel+i*pi/4
                line(c,[(1200,912),(1200+209*sin(a),912+209*cos(a))],ink,26)
                line(c,[(1200,912),(1200+209*sin(a),912+209*cos(a))],oak,18)
            oval(c,1200,912,49,49,gold)
        put(1200,bridge)
    if v=='light':
        def rail(c):
            for x in range(955,2400,183): box(c,x,633,21,300,pine)
            for y in (601,734,846): box(c,943,y,1467,26,pine)
            if keyring:
                oval(c,856,733,24,24,gold)
                oval(c,856,733,15,15,ink)
                line(c,[(856,753),(856,829),(879,829)],gold,12)
                line(c,[(856,806),(875,806)],gold,10)
        put(910,rail)
        def lamp(c):
            f=cos(t*2 if turn is None else turn)
            x=648+192*f
            halo(c,x,410,292,313,'ffeb70',.86)
            oval(c,x,410,52,173,cream,0,.73)
            box(c,-15,1201,2430,37,pine)
            for a in range(104,2400,549): box(c,a,1236,28,129,ink)
        put(1320,lamp)
actions['gr_station']=rescue

def aisle(c):
    grad(c,0,0,2400,900,pine,mint)
    pane(c,620,109,1160,587)
    box(c,728,212,935,144,pine)
    label(c,'BANK',1190,284,91,cream)
    grad(c,0,882,2400,468,'624339','d4a067')
    floor_lines(c,882,1350,ink,step=186,vx=1200,k=.36)
    for d in (-1,1):
        for j in range(3):
            x=1200+d*(512+j*247)
            y=918+67*j
            w=142+59*j
            box(c,x-w,y-358,2*w,333,oak,27)
            box(c,x-w+18,y-337,2*w-36,231,'c18248',20)
            box(c,x-w,y-96,2*w,98,ink)
            box(c,x-w,y-121,2*w,65,'e9a762',19)
            box(c,x-13,0,26,y-354,cream)
    for i in range(6):
        x=221+i*392
        line(c,[(x,0),(x,138)],ink,14)
        oval(c,x,177,55,53,gold)
        oval(c,x,177,35,34,pine)

layout('gr_tram+aisle',dict(center=(1200,1110),left=(993,1110),right=(1410,1110)),
       dict(witness=(688,918)),[(862,910,1538,1350)],
       dict(low=(1190,978,1272),glass=(1200,545,1210)))
layout('gr_station+helm',pair,{},[(0,995,2400,1160),(0,1160,466,1350),(1945,1160,2400,1350),(470,1250,1945,1350)])

# High camera, looking down from the ceiling. Reproject furniture with a
# lower horizon row and a taller eye than the default two-shot.
high_cam=R.Cam(145,3.05,1070)
for key in actions:
    k=key+'+high'
    points=dict(center=(1200,603),left=(516,1081),right=(1884,1081))
    zones=[(300,533,2100,668),(276,668,639,1350),(1761,668,2124,1350),(640,1260,1760,1350)]
    if key=='gr_pier':
        points=dict(center=(1200,705),left=(936,1150),right=(1464,1150))
        zones=[(932,618,1468,1350)]
    if key=='gr_tram':
        points=dict(center=(1200,1160),left=(660,1160),right=(1740,1160))
        zones=[(0,890,2400,1350)]
    R.register(k,high_cam,{n:high_cam.world(*p) for n,p in points.items()},
               [[high_cam.world(x,y) for x,y in ((a,b),(d,b),(d,e),(a,e))] for a,b,d,e in zones],
               framings=dict(high=(1200,760,1820),low=(1200,990,1140)))

def high_plate(c,name,tod):
    if name=='gr_pier':
        harbor(c,False,213)
        return
    if name=='gr_tram':
        sky(c,0,0,2400,340,'day')
        house_row(c,415,Random(11))
        grad(c,0,400,2400,950,'846354','efcb96')
        for y in (623,786):
            line(c,[(0,y-128),(2400,y+105)],ink,22)
            line(c,[(0,y-135),(2400,y+98)],cream,6)
        return
    room(c,'ebd7aa',429)
    for x in (32,1704): counter(c,x,229,4)
    if name=='gr_night': rect(c,0,0,2400,1350,'0a263b',.58)
    for i in range(8): line(c,[(0,473+i*113),(2400,473+i*113)],oak,3,.4)
    if name=='gr_night':
        box(c,688,592,1024,611,oak,24,6)
        box(c,712,611,977,511,cream,32,5)
        box(c,1070,602,639,548,mint,27,6)
        for x in range(1100,1690,73): line(c,[(x,622),(x,1124)],cream,11,.42)
    else:
        for x in (785,1528): box(c,x,922,68,271,oak,5)
        poly(c,[(783,574),(1617,574),(1750,1040),(650,1040)],'d99858',7)
        box(c,648,1036,1104,52,oak,8,6)
        for y in range(602,1031,63):
            a=780-(y-574)*.277
            line(c,[(a,y),(2400-a,y)],oak,4,.57)

def high_live(name,put,t,tod,opts):
    from gr_things import prop, page
    def draw(c):
        if name=='gr_tram':
            tramcar(c,1320+opts.get('push',0)*795,773,.096)
            return
        if name=='gr_pier':
            tide(c,t,h=215)
            for j in range(13):
                y=573+27*j+3*j*j
                a=845-j*37
                poly(c,[(a,y),(2400-a,y),(2437-a,y+31+6*j),(a-37,y+31+6*j)],'d19d68',4)
                if j%3==0:
                    for x in (a+18,2382-a):
                        box(c,x-23,y-105,46,142,oak)
                        oval(c,x,y-105,23,13,cream)
            return
        if name=='gr_night':
            if opts.get('page',True): page(c,955,864,3.1,reply=opts.get('reply',False))
            box(c,761,664-opts.get('pillow',0)*177,233,382,'fceacf',39,4)
            return
        if name=='gr_station':
            page(c,1200,790,4.1)
            for i in range(9):
                box(c,1439+22*i,716,20,146,ink)
                box(c,1440+22*i,787+45*sin(4*t+i),18,21,gold)
            box(c,824,647,202,227,pine)
            oval(c,923,761,74,74,ink)
            for y in range(721,818,24): line(c,[(865,y),(984,y)],mint,7)
            return
        p=opts.get('sun',1 if tod=='day' else 0)
        for x in (958,1466):
            oval(c,x,857,147,100,cream)
            oval(c,x,857,109,76,'e7bf83')
            prop(c,'toast',x,851,2.1 if x==958 else 1.65)
        rect(c,0,0,2400,1350,'102237',.45*(1-p))
        a=1662-1570*p
        for dx in (0,623):
            poly(c,[(a+dx,0),(a+dx+588,0),(a+dx+1115,1350),(a+dx+527,1350)],'fff594',0,.48*p)
        for x,y in ((1210,774),(1442,669),(901,690)):
            line(c,[(x,y),(x+90*p,y+125*p)],oak,57,.39*p)
        prop(c,'pan',1051,676,1.93)
        prop(c,'horse',1442,657,1.97)
        prop(c,'jam',1210,709,3.3)
        halo(c,1177,668,155,122,'fff983',p*.85)
    put(520,draw)

for side in ('ben','rosie'):
    R.FRAMES['gr_home+'+side]=dict(R.FRAMES['gr_home'],clock=(1140,329,492))
