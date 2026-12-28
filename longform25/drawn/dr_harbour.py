"""Saltby. Import to register, queue live once per Scene. See PLACES_A.md."""
from math import sin, cos, pi
from random import Random
from filmkit.lib import SL, K, M, OB, FX
from la_core import rect, grad, line, oval, poly, halo
from lines import L
import dr_ink as drawings

R=SL.R
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
# End poses, propagated in actual script order (including dialogue).
CHANGES={
 'c01_n1':dict(sky='rain',rain=.55,water=0,bridge=0,whale=False,festival=False,
               moon=0,dragon=False,brow=-1,down=0),
 'c02_n8':dict(sky='dusk'),
 'c03_n1':dict(sky='day',rain=0),
 'c03_n6':dict(sky='rain',rain=.6),
 'c03_n8':dict(sky='gold',rain=0,bridge=1),
 'c03_n10':dict(sky='night'),
 'c03_n11':dict(sky='day',whale=True),
 'c04_n1':dict(sky='night',festival=True),
 'c04_n2':dict(moon=1),
 'c04_n4':dict(water=.35),
 'c04_n5':dict(water=1),
 'c05_o1':dict(sky='rain',rain=.35,water=.3,festival=False),
 'c05_n2':dict(sky='night',rain=0),
 'c05_n5':dict(sky='rain',rain=.35),
 'c06_n9':dict(sky='storm',festival=True,rain=.85,water=1),
 'c07_n1':dict(dragon=True),
 'c07_n5':dict(down=.49),
 'c07_n9':dict(down=1),
 'c07_n12':dict(brow=1),
 'c07_n14':dict(moon=0),
 'c08_n1':dict(sky='day',rain=0,festival=False,water=0,down=0),
}
STATES={}
_current={}
for _,_id,*_ in L:
    _current.update(CHANGES.get(_id,{}))
    STATES[_id]=_current.copy()
STATES['c01_n7']=STATES['c07_n1'].copy()

def state(lid,**opts):
    return dict(STATES[lid],**opts)

def register(key,cam,points,views,edge,seat,fn):
    floor=[cam.world(x,y) for x,y in [(10,edge),(2390,edge),(2390,1349),(10,1349)]]
    R.register(key,cam,{n:cam.world(*p) for n,p in points.items()},[floor],
               seats={'bench':(*cam.world(*seat),'front',.30)},framings=views)
    R.ENGINE_SETS.add(key)
    R.MODULE[key]=__file__
    SL.S.stage(key,tod='day',native=True,info=key)(fn)

def live(s,lid,**opts):
    key=SL.parse(s.stage)[0]
    if key not in ("dr_harbour","dr_pier"):return
    queue(s.put,key,s.u,state(lid,**opts))

def queue(put,key,t,q):
    put(0,lambda c:globals()[key](c,t,**q))
    if key=='dr_pier':
        if q['dragon'] and q['down']>0:
            put(1110,lambda c:lower_head(c,t,q))
        if q.get('ladder',False):
            put(1208,lambda c:steps(c,*LADDER))
    depth=max(0,(q['water']-.35)/.65)
    if depth:
        edge=990 if key=='dr_harbour' else 955
        for y in range(edge,1650,20):
            put(y+19,lambda c,y=y:surf(c,t,y,depth,key))
    surge=q.get('surge',0)
    if 0<surge<1:
        put(1700,lambda c:breaker(c,t,surge))
    if q['rain']:
        put(1800,lambda c:FX.rain(c,0,0,t,1350,2400,k=q['rain'],ground=.82,night=q['sky'] in DARK))

DARK=('night','storm','dusk')
PALETTE={
 'rain':('556888','c3dfdf','649baa','2f6678'),
 'gold':('708cbe','ffd797','f3b785','49989c'),
 'day':('389ede','fff9df','6fd4da','11759a'),
 'dusk':('403f72','fc9876','af7890','305073'),
 'night':('121333','755190','534c87','152e57'),
 'storm':('10152c','526384','475778','102640')}
ink='253149'
cream='fff4d8'
gold='ffcb62'
colors=['eb5a4f','ffb637','53b69a','bc6291','f88455','8861ab']
def disc(c,x,y,r,col,a=1):
    oval(c,x,y,r,r,col,0,a,False)

def _afloat(c,x,y,m,t,paint):
    # Mirror this hull alone in moving strips of broken water.
    c.save()
    c.rectangle(x-6*m,y-7*m,12*m,7*m)
    c.clip()
    c.push_group()
    paint()
    hull=c.pop_group()
    c.set_source(hull)
    c.paint()
    c.restore()
    for i in range(12):
        c.save()
        c.translate(m*.19*sin(t*3+i*2),y)
        c.scale(1,-.46)
        c.translate(0,-y)
        c.rectangle(x-6*m,y-(i+1)*m*.29,12*m,.23*m)
        c.clip()
        c.set_source(hull)
        c.paint_with_alpha(.31-.024*i)
        c.restore()
    for j in range(2):
        pts=[(x+(i-18)*m*.23,y+m*(.06*j+.07*sin(i*.94+3*t+j))) for i in range(37)]
        line(c,pts,'398599' if j==0 else 'eeffff',m*(.23-.13*j),.89)
        for i,(xx,yy) in enumerate(pts):
            if i%3==j:oval(c,xx,yy,m*.18,m*(.04+.07*abs(sin(i+t*3))),cream,0,.83,False)


def bay(c,t,sky,moon,water,bridge,whale,boat=0,fold=0,sing=.3,**kw):
    dark=sky in DARK
    a,b,u,v=PALETTE[sky]
    rng=Random(75)
    grad(c,0,0,2400,665,a,b)
    if sky in ('gold','day','dusk'):
        halo(c,580,500,660,560,'ffea95',.77)
        disc(c,580,500,96,'fffcdb')
    for j in range(12):
        x=(rng.uniform(0,3100)+t*6)%3100-350
        y=rng.uniform(20,550)
        for i in range(5):
            oval(c,x+85*i,y-28*sin(i),145,45+20*sin(i),ink if dark else 'ffffff',0,.12,False)
    if sky in ('night','storm','day'):
        halo(c,1040,213,180,180,'ffffdc',.54)
        disc(c,1040,213,60,'fffadb',1 if dark else .52)
        for dx,dy,r in [(14,-22,13),(-28,15,9),(-10,25,5)]:
            disc(c,1040+dx,213+dy,r,'d9d4cb',.55)
        if moon:
            c.save();c.translate(576,247);c.scale(1,1.05)
            drawings.draw(c,"moon",0,171*moon,38*moon,t=t,fold=fold,glow_=1)
            c.restore()
    for j in range(2):
        poly(c,[(0,680)]+[(i*100,535+58*j+45*sin(i*.73+j)+rng.randrange(40)) for i in range(25)]+[(2400,680)],
             ink if dark else '457985',0,.32,False)
    for i in range(46):
        x=i*54;y=rng.randrange(563,637)
        rect(c,x,y,55,675-y,('353653' if dark else rng.choice(['efbd91','fff1ce','c68f77'])))
        rect(c,x+7,y-19,9,22,ink)
        poly(c,[(x-3,y),(x+27,y-24),(x+57,y)],ink if dark else 'a95149')
        for dx in (10,32):
            for dy in range(y+10,647,24):
                rect(c,x+dx,dy,11,15,gold if dark and rng.random()<.67 else '405269')
    sea=668-16*water
    grad(c,0,sea,2400,1080-sea,u,v)
    for j in range(480):
        x=rng.randrange(2400);y=rng.uniform(sea,1070)
        w=(y-580)*rng.uniform(.04,.29)
        x+=9*sin(j+t)
        line(c,[(x-w,y),(x+w,y)],cream if j%4 else ink,1+w*.06,.22)
    for x in (112,596,1030,1710,2090):
        for i in range(27):
            y=sea+i*13
            w=rng.uniform(4,50)
            xx=x+20*sin(t*2+i)
            line(c,[(xx-w,y),(xx+w,y)],gold if dark else cream,5,.28)

    if bridge:
        c.save();c.rectangle(0,0,1500,sea+22);c.clip()
        drawings.draw(c,'bridge',633,689+250*(1-bridge),19,t=t,proud=bridge)
        c.restore()
        if bridge<1:
            for i,xx in enumerate((144,400,877,1150)):
                FX.splash(c,xx,sea+19,bridge*1.1,205,1.5,seed=i)
    boat+=35+32*sin(.48*t)
    for x,y,m in [(2200,757,19),(160,829,28),(1215+boat,874,35)]:
        y+=4*sin(m+t*2)-54*water
        _afloat(c,x,y,m,t,lambda:OB.fishing_boat(c,x,y,m,night=.38 if dark else 0))
    if whale:
        x,y=815+boat,846-35*water+5*sin(1.6*t)
        _afloat(c,x,y,39,t,lambda:drawings.draw(c,'whale',x,y,39,t=t,sing=sing,mood=.9 if kw.get('brow')==1 else -.6))

def tower(c,t,sky,dragon,brow,beam=None,tight=0,**kw):
    x,y,m=1710,707,15.7
    dark=sky in DARK
    poly(c,[(1430,726),(1520,687),(1835,687),(1950,726)],'726773')
    rect(c,1440,724,960,36,'474359')
    for i in range(13):
        rect(c,1440+i*80,708,75,23,'988477')
    if dragon and 0<kw.get('rise',1)<.42:
        FX.splash(c,1635,705,kw['rise']*3,164,1.26,seed=12)
    for layer in ('back','front'):
        if dragon:
            drawings.draw(c,"dragon",x,y,m/2,h=31.5,down=kw.get('down',0),r=3.2,turns=3,t=t,brow=brow,tight=tight,
                          rise=kw.get('rise',1),layer=layer,hold_lamp=sky=='day',wet=1 if brow>0 and dark else 0,open_=0 if brow>0 else .35)
        if layer=='back':
            OB.lighthouse(c,x,y,m,h=31.5,r=3.2,t=t,lit=1 if dark else .2)
            if dark:
                FX.light_beam(c,x,163,t,2000,ang=beam,night=1)
                halo(c,x,163,128,128,'ffdd82',.65)

            # Guardrail and catwalk on the lantern room.
            for xx in range(1654,1767,14):
                line(c,[(xx,245),(xx,223)],ink,2)
            line(c,[(1654,223),(1766,223)],ink,3)
    if dragon and dark:
        FX.light_beam(c,x,163,t,550,ang=1.3+.54*sin(2*t),spread=.19,k=.57,night=1)

def breaker(c,t,u):
    # Travelling foam edge across the quay. Drive u with shot progress.
    y=990+460*u
    amp=sin(pi*u)
    pts=[(x,y-amp*(95+43*sin(x*.012+t*4)+15*cos(x*.041-t*8))) for x in range(0,2410,10)]
    poly(c,pts+[(2400,y+70),(0,y+70)],'3ca9ca',0,.71*amp,False)
    for h,w,a in [(48,40,.34),(16,28,.6),(0,12,.98)]:
        line(c,[(x,yy+h) for x,yy in pts],'d6fbff',w,amp*a)
    for i,(x,yy) in enumerate(pts[::3]):
        disc(c,x,yy-62*amp*abs(sin(i*71+t*6)),3+i%8,'f3ffff',amp)

def bench(c,x,y,m):
    for d in (-.62,.62):
        rect(c,x+d*m-8,y-.78*m,16,.78*m,ink)
    for h in (.77,.56,.33):
        rect(c,x-.78*m,y-h*m,1.56*m,.14*m,'914837')
        rect(c,x-.78*m,y-h*m,1.56*m,5,'f4b272')

def deck(c,t,edge,dark):
    grad(c,0,edge,2400,1350-edge,'54445a' if dark else 'a87459','282c44' if dark else '68473e')
    rng=Random(3)
    for i in range(-20,21):
        line(c,[(1200+i*92,edge),(1200+i*185,1350)],ink,5,.8)
    for i in range(185):
        x=rng.randrange(2400);y=rng.randrange(edge,1351)
        line(c,[(x,y),(x+(x-1200)*.035,y+27)],cream,2,.13)
    for x in (205,775,1540,2130):
        oval(c,x,edge+162,207,26,'89d8ed',0,.18,False)
        for i in range(6):
            line(c,[(x-85+i*23,edge+153+i*4),(x+75+i*15,edge+153+i*4)],cream,3,.25)

def fair(c,t,crowd=1,**kw):
    for x in [0,310,1900,2210]:
        rect(c,x,815,280,202,ink)
        rect(c,x,938,280,79,'a04549')
        for i in range(8):
            rect(c,x+i*35,774,35,76,cream if i%2 else 'cd3847')
            disc(c,x+i*35+17,850,17,cream if i%2 else 'cd3847')
            disc(c,x+i*35+17,923,12,colors[i%6])
    rect(c,322,870,250,70,ink)
    rect(c,322,937,250,11,gold)
    drawings.draw(c,'cat',461,937,126,t=t,view='wave')
    for i in range(4):
        rect(c,340+i*3,927-i*8,45,7,cream if i%2 else gold)
    for x in (1480,1800):
        rect(c,x,843,54,72,ink)
        disc(c,x+27,882,20,'485276')
        disc(c,x+27,882,10,ink)
    rect(c,1460,914,410,88,'873651')
    for x in (1470,1860):
        rect(c,x,778,10,142,ink)
        disc(c,x,779,15,gold)
    for j in (0,1800):
        pts=[(j+i*40,691+95*sin(pi*i/15)) for i in range(16)]
        line(c,pts,ink,5)
        for i,(x,y) in enumerate(pts):
            if i in (0,15):rect(c,x-4,y,9,1014-y,ink)
            disc(c,x,y+10,10,gold)
            halo(c,x,y+10,45,45,'ffab38',.7+.18*sin(i+t*4))
    rng=Random(501)
    for row in range(3):
        for i in range(int(40*crowd)):
            x=(i*97+row*43)%2600-75;y=1004+row*26+rng.randrange(-12,14)
            if 275<x<1430 or 1490<x<1820:continue
            c.save()
            c.translate(x,y)
            size=rng.uniform(.81,1.13)
            c.scale(size,size)
            c.translate(-x,-y)
            col=rng.choice(colors)
            skin=rng.choice(['edb58c','ae6850','ffcfaa','ce875e'])
            hair=rng.choice([ink,'512f38','b65e36','e8ba6b','d9c9c3','321e28'])
            style=(i+row*3)%7
            child=style==3 or (row==2 and 1920<x<2010)
            for d in (-12,12):rect(c,x+d-7,y-49,15,49,ink)
            oval(c,x,y-84,31,40,col)
            rect(c,x-27,y-92,54,52,col)
            for d in (-1,1):
                line(c,[(x+d*21,y-101),(x+d*33,y-62)],col,15)
                disc(c,x+d*33,y-60,7,skin)
            X=x+3*sin(t*2+i)
            Y=y-128
            if child:
                coat=colors[(i+2)%6]
                oval(c,X,Y-23,20,30,coat)
                for d in (-1,1):
                    line(c,[(X+d*12,Y-16),(X+d*27,Y+5),(X+d*25,Y+31)],ink,12)
                    disc(c,X+d*25,Y+31,7,cream)
                    line(c,[(X+d*13,Y-34),(X+d*25,Y-11)],coat,10)
                disc(c,X,Y-60,19,skin)
                disc(c,X,Y-65,19,"513039")
                for d in (-1,1):disc(c,X+d*15,Y-78,9,"513039")
            disc(c,X,Y,26,skin)
            disc(c,X,Y-5,26,hair)
            if style in (0,4):
                d=-1 if x>1400 else 1
                oval(c,X+d*13,Y+3,14,19,skin,0,1,False)
                disc(c,X+d*26,Y+6,4,skin)
                disc(c,X+d*19,Y+1,3,ink)
                line(c,[(X+d*15,Y-6),(X+d*22,Y-7)],ink,2)
                disc(c,X+d*4,Y+5,6,skin)
            elif style==1:
                for j in range(9):disc(c,X+23*cos(j*.7),Y-6+21*sin(j*.7),11,hair)
            elif style==2:
                disc(c,X,Y-25,18,hair)
                oval(c,X,Y+12,27,25,hair,0,1,False)
            elif style in (5,6):
                hat=colors[(i+row+3)%6]
                oval(c,X,Y-17,27,19,hat,0,1,False)
                oval(c,X,Y-8,37 if style==5 else 29,6,hat,0,1,False)
                if style==6:disc(c,X,Y-36,7,cream)
            if i%2 and not child:
                h=y-165+6*sin(i+t)
                line(c,[(x+32,y-74),(x+32,h-47)],ink,5)
                for k in range(3):
                    xx=x-56+k*59
                    poly(c,[(xx,h),(x+32,h-54),(xx+60,h)],colors[(i+row+k%2)%6])
                    oval(c,xx+30,h,30,9,colors[(i+row+k%2)%6])
            c.restore()

def surf(c,t,y,depth,key):
    # Bands painted over feet in floor order, following the local projection.
    def top(v):return v-SL.ppm(key,v)*.39*depth
    a,b=top(y),top(y+20)
    rect(c,0,a,2400,b-a+1,'28759b',.69*depth)
    rng=Random(y)
    for i in range(17):
        x=rng.randrange(2400)+14*sin(i+t*2)
        yy=a+rng.random()*(b-a)
        line(c,[(x,yy),(x+rng.randrange(15,122),yy)],'bceeff',3,.4*depth)

def dr_harbour(c,t,**q):
    bay(c,t,**q)
    tower(c,t,**q)
    deck(c,t,988,q['sky'] in DARK)
    if q['festival']:fair(c,t,**q)
    bench(c,2180,1120,192)
def harbour_plate(L,o):
    dr_harbour(L.ctx['mid'],0,**state('c03_n1'))

register('dr_harbour',R.Cam(645,2.47,1080),
         dict(left=(810,1200),right=(1210,1200),center=(1050,1200),front=(1320,1300),stage=(1650,914)),
         dict(wide=(1200,675,2400),medium=(1030,976,1300),close=(1010,918,790),
              high=(1660,395,1330),lamp=(1620,224,720),seller=(430,898,432),
              chase=(1040,787,935),bridge=(660,598,1310),moons=(763,316,1110)),
         1130,(2180,1120),harbour_plate)

LADDER=(1000,1210)
def head_pose(down=1,hx=1390,hy=865,hm=241,**kw):
    return hx,hy-1070*(1-down),hm

def grips(**opts):
    return OB.where('dragon_head',*head_pose(**opts))

def steps(c,x,y):
    m=SL.ppm('dr_pier',y)
    # A-frame in three-quarter view. Climbing rail on the left.
    for dx in (58,0):
        for foot in (0,244):
            line(c,[(x+dx+foot,y),(x+dx+40,y-1.64*m)],ink,29)
            line(c,[(x+dx+foot,y),(x+dx+40,y-1.64*m)],'e89632',19)
        line(c,[(x+dx+20,y-.81*m),(x+dx+157,y-.81*m)],ink,12)
    for i in range(1,7):
        yy=y-i*.235*m
        rect(c,x+i*6-15,yy,88,18,ink)
        rect(c,x+i*6-15,yy,88,11,'ffcd62')
    rect(c,x+9,y-1.65*m,126,28,'b4443d')

def dr_pier(c,t,**q):
    q.setdefault("boat",235)
    dark=q['sky'] in DARK
    bay(c,t,**q)
    deck(c,t,955,dark)
    # Curved masonry plinth, red lower stripe and inset oak door.
    grad(c,1780,0,620,938,'a33440','ed6750',True)
    for j in range(10):
        y=j*85
        line(c,[(1780,y),(2010,y+22),(2400,y+29)],ink,4,.24)
        xx=1820+230*(j%2)
        line(c,[(xx,y+10),(xx,y+95)],ink,4,.24)
    for y,col in [(810,'918698'),(858,'514864'),(908,'383749')]:
        poly(c,[(1740,y),(2400,y+35),(2400,y+108),(1740,y+62)],col)
    rect(c,1936,209,384,720,ink)
    grad(c,1960,236,337,682,'683933','a25e3c',True)
    for i in range(6):rect(c,1970+62*i,236,5,682,'542f2a')
    for y in (277,798):rect(c,1940,y,178,32,ink)
    disc(c,2129,442,108,ink)
    disc(c,2129,442,91,'bd8443')
    disc(c,2129,442,76,'ffdb82' if dark else '5788a1')
    for a in range(8):
        disc(c,2129+84*cos(a*pi/4),442+84*sin(a*pi/4),5,cream)
    disc(c,2248,639,27,ink);disc(c,2248,639,21,gold)
    rect(c,2088,0,82,103,ink)
    rect(c,2099,12,60,77,cream)
    halo(c,2129,52,305,304,gold,.64 if dark else .22)
    for x in range(43,1780,285):
        rect(c,x-19,714,38,252,ink)
        rect(c,x-11,720,11,224,'7c899a')
        disc(c,x,714,22,'bc8b5b')
        rect(c,x-22,945,46,21,'425068')
    for y in (733,854):
        line(c,[(0,y),(1776,y)],ink,26)
        line(c,[(0,y-4),(1776,y-4)],'b88c68',12)
    for a in range(8):
        c.save();c.translate(325,798);c.rotate(a*pi/4)
        c.arc(0,0,92,0,pi/4+.01)
        c.set_source_rgb(*((1,.38,.19) if a%2 else (1,.96,.83)))
        c.set_line_width(45);c.set_line_cap(0);c.stroke();c.restore()
    bench(c,259,1050,SL.ppm('dr_pier',1050))

def lower_head(c,t,q):
    x,y,m=head_pose(**q)
    drawings.descend(c,x,y,m,t,1,brow=q['brow'],look=q.get('look',(.82,-.82)),
                     wet=q.get('wet',1 if q['brow']>0 else 0),open_=q.get('jaw',0 if q['brow']>0 else .24))

def pier_plate(L,o):
    dr_pier(L.ctx['mid'],0,**state('c03_n1'))

register('dr_pier',R.Cam(570,1.85,1100),
         dict(left=(695,1210),right=(1920,1210),center=(1360,1210),
              rosie=(1920,1210),ladder=LADDER,brace=(1390,1210),door=(2125,1060)),
         dict(wide=(1200,675,2400),medium=(1480,820,1790),close=(1840,772,918),
              high=(1390,405,1360),brows=(1390,345,780),pair=(1340,804,2100)),
         1070,(259,1050),pier_plate)
