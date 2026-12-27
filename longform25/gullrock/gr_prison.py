"""Gull Rock prison. Import before resolving SL keys. Call live once per scene."""
from math import sin,cos,pi
from random import Random
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,line,poly,grad,halo,label,floor_lines
R,S=SL.R,SL.S
ink,iron,light,cream,gold,wood='202f40','445867','a9c0bc','fff4d6','ffba52','90543c'
actions={}
cam=R.Cam(410,2.05,1080)
def stage(name,variants=(),seats=None,zone=(80,942,2320,1330),points=None,views=None,lens=cam):
    def add(fn):
        key='gr_'+name
        x,y,r,b=zone
        pts=dict(center=(1200,1110),left=(870,1080),right=(1530,1080))
        pts.update(points or {})
        seats3={k:(*lens.world(a,f),d,(f-top)/lens.pz(lens.yz(f))) for k,(a,f,top,d) in (seats or {}).items()}
        R.register(key,lens,{k:lens.world(*v) for k,v in pts.items()},
             [[lens.world(*v) for v in ((x,y),(r,y),(r,b),(x,b))]],seats=seats3,
             variants=variants,framings=dict(medium=(1200,733,1540),close=(1200,630,850),high=(1200,475,1680),**(views or {})))
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        S.stage(key,native=True,info=fn.__doc__)(fn)
        return fn
    return add
def live(s,**kw):
    name,tod,v,flags=SL.parse(s.stage)[:4]
    if name in actions: actions[name](s.put,s.u,tod,v,**{**flags,**kw})
def clip(c,x,y,w,h):
    c.save()
    c.rectangle(x,y,w,h)
    c.clip()
def dark(tod): return tod in ('night','storm')
def masonry(c,x,y,w,h,tod,size=100):
    clip(c,x,y,w,h)
    grad(c,x,y,w,h,*({'night':('25364d','607586'),'storm':('142b40','476272'),
         'sunrise':('506681','c0a497')}.get(tod,('707d87','d1c2a7'))))
    rng=Random(23)
    for j in range(int(h/size)+1):
        for i in range(-1,int(w/size/2)+1):
            a=x+size*(2*i+j%2)
            b=y+j*size
            box(c,a,b,size*2-2,size-2,rng.choice([cream,iron,ink,light]),7,3,.14)
            line(c,[(a+8,b+5),(a+size*1.8,b+5)],cream,3,.24)
            if rng.random()<.23: line(c,[(a+23,b+3),(a+33,b+16),(a+27,b+26)],ink,3,.33)
    c.restore()
def floor(c,tod,y=910,wet=False):
    grad(c,0,y,2400,1350-y,* (('405464','1d3346') if dark(tod) else ('827d77','cabda3')))
    floor_lines(c,y,1350,ink,step=250,a=.4,rows=(y+48,y+124,y+240,y+390))
    if wet:
        for i in range(52):
            oval(c,i*397%2400,y+20+i*73%(1330-y),27+i%9*13,4+i%6,light,0,.23)
def lamp(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    box(c,-12,-91,24,87,ink)
    halo(c,0,0,245,240,gold,.63)
    box(c,-36,-51,72,106,gold,14,6)
    box(c,-24,-40,48,80,'fffaca',7,0)
    for b in (-52,51): box(c,-45,b-8,90,16,iron)
    line(c,[(-34,10),(34,10)],wood,5)
    c.restore()
def ocean(c,tod,t=0,lamp_on=True,h=620,town=True):
    sky,edge,sea,deep={'night':('09233f','398597','226273','0c273e'),
      'storm':('081b31','477482','245465','081e32'),'sunrise':('5486b1','ffb6a4','659da8','274762'),
      'dusk':('867195','ffcc78','558a99','25455b')}.get(tod,('459dd0','fff2ce','399ca8','145674'))
    grad(c,0,0,2400,h,sky,edge)
    halo(c,1530,h-183,320,315,cream,.36)
    oval(c,1530,h-183,74,74,cream,0)
    for i in range(30):
        x=i*457%2700-150
        y=(i*83)%(h-80)
        oval(c,x,y,170+i%6*58,15+i%4*11,sky if tod=='storm' else cream,0,.48 if tod=='storm' else .1)
    if town:
        poly(c,[(0,h)]+[(i*120,h-42-35*sin(i*1.52)) for i in range(21)]+[(2400,h)],iron,0)
        for i in range(59):
            x=i*42; y=h-21-i*17%51
            rect(c,x,y,39,h-y,ink)
            poly(c,[(x-3,y),(x+18,y-19),(x+42,y)],ink,0)
        if lamp_on:
            halo(c,1364,h-29,85,85,gold,.95)
            rect(c,1355,h-38,18,19,cream)
    grad(c,0,h,2400,1350-h,sea,deep)
    for i in range(215):
        x=(i*373+16*sin(i+t*2))%2520-60; y=h+9+(i*71)%(1340-h)
        line(c,[(x,y),(x+31,y-3),(x+54+i%8*8,y)],cream if i%3 else ink,2+(y-h)/110,.26)
def rain(c,t):
    for i in range(340):
        x=(i*397-t*488)%2500; y=(i*97+t*1800)%1450-50
        line(c,[(x,y),(x-13,y+48)],cream,3,.36)
def door(c,x,y,w,h,opened=0):
    box(c,x-15,y-15,w+30,h+15,ink)
    clip(c,x,y,w,h)
    grad(c,x,y,w,h,'101d2a','53626a')
    c.translate(-w*opened,0)
    box(c,x,y,w,h,iron,6,7)
    for i in (.06,.64,.9):
        b=y+h*i
        box(c,x,b,w,h*.047,'718587',4,4)
        for f in (.06,.94): oval(c,x+w*f,b+h*.023,7,7,light)
    box(c,x+w*.2,y+h*.23,w*.6,h*.17,ink)
    for j in range(4): rect(c,x+w*(.28+.14*j),y+h*.23,w*.037,h*.17,light)
    box(c,x+w*.73,y+h*.49,w*.17,h*.09,ink)
    box(c,x+w*.76,y+h*.51,w*.11,h*.03,gold)
    c.restore()
def bars(c,open=0):
    """Window local units 800 x 500. Contact at (320-160*open,250), (480+160*open,250)."""
    for x,d in ((110,0),(320,-1),(480,1),(690,0)):
        pts=[(x+160*d*open*sin(pi*i/40)**2,i*12.5) for i in range(41)]
        for dx,w,col in ((0,34,ink),(0,24,iron),(-7,5,light)):
            line(c,[(a+dx,b) for a,b in pts],col,w)
        for y in (0,478): box(c,x-25,y,50,22,iron)
windows={'':(800,118,1),'bed':(815,52,.84),'outside':(574,152,1.08),'window':(240,75,2.4),'side':(1280,118,.98)}
def window(c,tod,v,t,open,lamp_on,weather,drawbars=True):
    x,y,s=windows[v]
    c.save(); c.translate(x,y); c.scale(s,s)
    box(c,-48,-42,896,578,ink)
    box(c,-36,-30,872,556,'778993')
    clip(c,0,0,800,500)
    if v=='outside':
        masonry(c,0,0,800,500,'night')
        door(c,311,86,180,390)
        lamp(c,600,202,.64)
    else:
        c.save(); c.translate(-800,-230)
        ocean(c,tod,t,lamp_on,520)
        if weather: rain(c,t)
        c.restore()
    c.restore()
    if drawbars: bars(c,open)
    box(c,-69,502,938,40,light)
    c.restore()
def bed(c,x,y,w,flip):
    c.save(); c.translate(x,y); c.scale(flip*w/710,1)
    oval(c,350,156,371,35,ink,0,.45)
    for a in (28,680):
        box(c,a-13,-116,26,276,iron)
        oval(c,a,-116,19,19,light)
    box(c,0,30,710,44,iron)
    box(c,5,-1,698,50,cream,19)
    box(c,45,-52,214,54,'fff9ec',25)
    box(c,253,-6,433,90,'577e79',13)
    for i in (285,304,640): rect(c,i,-4,9,85,cream,.75)
    c.restore()
def case(c,x,y):
    box(c,x+84,y-21,86,39,wood)
    box(c,x,y,254,139,wood,16,5)
    for a in (43,193):
        rect(c,x+a,y,18,139,'593e36')
        box(c,x+a-5,y+47,28,28,gold)
    line(c,[(x,y+45),(x+254,y+45)],ink,4)
@stage('cell',('reverse','bed','outside','side','window'),dict(ben=(500,1050,890,1),arthur=(1900,1050,890,-1)),
       (735,945,1665,1330),dict(sill=(1200,660),door=(1200,960)),dict(low=(1200,900,1510)))
def cell(L,o):
    """Two iron beds, return window and landing."""
    c=L.ctx['mid']; v=o['variant']; tod=o['tod']
    masonry(c,0,0,2400,1350,tod,134 if v=='outside' else 97)
    if v=='outside':
        c.save()
        c.move_to(1670,0); c.line_to(2400,0); c.line_to(2400,1350); c.line_to(1950,1350); c.clip()
        ocean(c,tod,town=False); c.restore()
        poly(c,[(375,1099),(1710,1099),(1820,1215),(308,1215)],light)
        masonry(c,310,1215,1510,140,tod)
        return
    if v=='window': return
    y=1000 if v=='bed' else 908
    floor(c,tod,y)
    rect(c,0,y-220,2400,220,'234850',.64)
    for b in (y-228,y-24): rect(c,0,b,2400,16,ink)
    if v=="bed":
        for x in (0,2400): poly(c,[(x,0),(x*.8+230,0),(x*.87+150,995),(x,1120)],ink,0,.46)
    for x in (90,2220):
        box(c,x,0,66,y,iron)
        for b in (80,395,725): box(c,x-9,b,84,26,light)
    if v=='reverse':
        door(c,936,92,528,816)
        for x in (540,1850): lamp(c,x,330,1.25)
    elif v=='side':
        door(c,212,106,430,802); lamp(c,882,365)
    else:
        lamp(c,524,377); lamp(c,1864,377)
    c.save()
    if v=="reverse": c.translate(-678,0)
    for x in (1054,1327): box(c,x,784,22,179,wood)
    box(c,1010,756,380,47,wood)
    for x in (1080,1270):
        oval(c,x+46,724,22,20,cream)
        box(c,x,695,50,60,cream)
        oval(c,x+25,697,24,6,wood)
    c.restore()
    bed(c,0,890,710,1); bed(c,2400,890,710,-1)
    case(c,1728,981)
    if v=='bed': bed(c,-116,1184,1230,1)
    if not dark(tod) and v!='reverse':
        poly(c,[(810,139),(1580,143),(1010,1350),(-60,1350)],cream,0,.13)
def cell_live(put,t,tod,v,open=0,lamp_on=True,weather=None,door_open=0,bar_z=700,**kw):
    if v=='reverse': put(200,lambda c:door(c,936,92,528,816,door_open))
    else:
        put(150,lambda c:window(c,tod,v,t,open,lamp_on,tod=='storm' if weather is None else weather,False))
        def grille(c):
            x,y,s=windows[v]
            c.save(); c.translate(x,y); c.scale(s,s); bars(c,open); c.restore()
        put(bar_z,grille)
    if v=='outside' and tod=='storm' and weather!=False: put(2000,lambda c:rain(c,t))
actions['gr_cell']=cell_live
