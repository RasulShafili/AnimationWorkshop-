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
        S.stage(key,native=True,tod=tod,info=fn.__doc__ or name)(fn)
        return fn
    return reg

def live(s,**kw):
    name,tod,v=SL.parse(s.stage)[:3]
    if name in actions:
        actions[name](s.put,s.u,tod,v,**kw)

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
        box(c,1146,855,88,103,'a33257',17,4)
        box(c,1144,843,92,21,gold)
        box(c,1150,885,80,46,cream,4,1)
        oval(c,1190,909,13,16,'c83755',1)
        line(c,[(1180,896),(1190,900),(1201,893)],pine,6)
        line(c,[(1159,873),(1159,922)],'ffffff',7,.6)
        halo(c,1164,862,115,104,'ffed7a',sun*.9)
        for a in (0,pi/2):
            dx,dy=36*sun*cos(a),36*sun*sin(a)
            line(c,[(1164-dx,862-dy),(1164+dx,862+dy)],cream,6,sun)
    if toast is not None:
        box(c,1550,834-90*toast,78,92,'e2a651',17,5)
        box(c,1559,844-90*toast,60,67,cream,11,1)
        box(c,1519,859,144,96,pine,21,4)
        box(c,1532,870,115,65,mint,15)
        oval(c,1614,904,14,14,gold)

def morning(put,t,tod,v,sun=None,lamp=1,minutes=None,lift=0,toast=0,jam=True,
            step=0,gutter=0,car=True,table=True,**kw):
    sun=(1 if tod=='day' else 0) if sun is None else sun
    if v in ('front','garden'):
        def garden(c):
            box(c,172,962+step*19,427,36,oak)
            line(c,[(1900,304),(1900,911),(1953,935)],ink,33)
            line(c,[(120,292),(1280,292+gutter*91),(1935,292)],ink,39)
            line(c,[(120,288),(1280,288+gutter*91),(1935,288)],mint,23)
            if lamp and v=='garden':
                rect(c,729,417,559,319,gold,.43*lamp)
                halo(c,1000,566,504,403,gold,.42*lamp)
        put(969,garden)
        if v=='front' and car:
            def auto(c):
                with cam.on(): P.car_side(c,*cam.world(1380,1110),col='dea54c')
            put(1110,auto)
        return
    def back(c):
        clock(c,1705,329,101,minutes if minutes is not None else (410 if tod=='day' else 300+101*sun))
        if v in ('','door','open'): fridge(c,lift)
        rect(c,0,0,2400,1350,'09283e',(.79-.29*lamp)*(1-sun))
        halo(c,1200,182,375,306,gold,.78*lamp*(1-sun))
        halo(c,1200,874,741,747,'ffd989',.37*lamp*(1-sun))
        if sun:
            x=1670-sun*1220
            for dx in (0,336):
                poly(c,[(x+dx,0),(x+dx+298,0),(x+dx+1280,1350),(x+dx+982,1350)],'fff69c',0,.28*sun)
            halo(c,823,405,924,773,'ffe47c',sun*.6)
    put(916,back)
    if table:
        def front(c):
            breakfast(c,sun,jam,toast)
            rect(c,705,671,990,581,'09283e',0) # table light handled below
            halo(c,1193,943,684,278,'fff28b',.35*sun)
        put(1160,front)
    if v=='window':
        put(1360,lambda c:counter(c,375,1275,10))
actions['gr_home']=morning
