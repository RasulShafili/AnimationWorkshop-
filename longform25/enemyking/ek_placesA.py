"""Enemy King places A: the bridge, under the bridge, the mill. Manual: PLACES_A.md.
One world for every view: X metres along the bridge (white bank -40, line 0, red bank +40), Y metres downstream, h metres above the water.
Static picture = scene(key,light,rows), cached. Everything that moves is queued by live(scene,**options) once after the paint function."""
from math import sin,cos,pi,hypot,atan2
from random import Random
from functools import lru_cache
import cairo
from filmkit.lib import K,M,A,SL,FX,OB,Scene
from la_core import box,rect,oval,poly,line,grad,halo,label,hexmix
from la_nature import asky,cumulus
R=SL.R;S=SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
sets,views,points,chairs={},{},{},{}
W,H=2400,1350
INK='2e2730'
def sat(x):return max(0,min(1,x))
def ease(x):x=sat(x);return x*x*(3-2*x)
def mix(a,b,u):return a+(b-a)*u
def fill(c,p,col,a=1):poly(c,p,col,0,a,False)
def dot(c,x,y,r,col,a=1,ry=None):oval(c,x,y,r,ry or r,col,0,a,False)
def rgb(s):return [int(s[i:i+2],16)/255 for i in (0,2,4)]
def smoothfill(c,pts,col,a=1):
    """closed soft shape through the points"""
    n=len(pts);mid=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2)
    c.new_path();c.move_to(*mid(pts[-1],pts[0]))
    for i in range(n):
        p,q=pts[i],mid(pts[i],pts[(i+1)%n]);x,y=c.get_current_point()
        c.curve_to(x+(p[0]-x)*.67,y+(p[1]-y)*.67,q[0]+(p[0]-q[0])*.67,q[1]+(p[1]-q[1])*.67,*q)
    c.close_path();c.set_source_rgba(*rgb(col),a);c.fill()

# ---------------------------------------------------------------- light of the chapters
LIGHT=dict(
 morning=dict(tod='day',wash=('e6eef2',.50),sun=(560,210,58),hills=('b9cad4','94abb5','6f8b8c'),land=('9aa67f','818f68'),water=('d6e5ea','86aab0','476f72'),
              glint='ffffff',trees=('b89a62','a98553','8c8f63'),wood=1.02,lit=0,mult='e4ecf6',mist=.55,house=.86),
 gold=dict(tod='day',wash=('ffdf9c',.25),sun=(1780,190,62),hills=('b5c3c9','a7a579','947a45'),land=('b6a94f','94903f'),water=('e9e3c0','7fae94','2f7466'),
              glint='fff3c0',trees=('e08a2e','f0b13c','c9582a'),wood=1.06,lit=0,mult=None,mist=0,house=1),
 sun=dict(tod='day',wash=('fff4d0',.06),sun=(1700,170,60),hills=('a9cbdc','86b292','6a9a52'),land=('9dbb52','7da145'),water=('d2eef0','62b0a2','23776c'),
              glint='ffffff',trees=('e79a35','8fae45','d9702e'),wood=1.1,lit=0,mult=None,mist=0,house=1.05),
 rain=dict(tod='storm',wash=('c9d3d6',.62),sun=None,hills=('a5b1b5','84928f','66756a'),land=('83885b','6c7350'),water=('b9c4c5','70858a','3e5a5c'),
              glint='e8f0f0',trees=('a3814c','8d7a48','8a5f42'),wood=.84,lit=.5,mult='d2dae2',mist=.3,rain=1,house=.84),
 night=dict(tod='night',wash=('20306a',.10),sun=(1430,175,64),hills=('3a4c86','2c3d70','203056'),land=('2c4260','22344f'),water=('7f9bd8','2e4a86','152a58'),
              glint='e8edff',trees=('2c3650','343b55','252f48'),wood=.55,lit=1,mult='b4bfe6',mist=.16,house=.46),
 storm=dict(tod='storm',wash=('b9a88c',0),sun=(1650,250,1),hills=('9a9a9c','7d7f70','5d6148'),land=('918a4c','6c6c3c'),water=('d3d2b8','5d8583','274a52'),
              glint='f3e2c0',trees=('bd7430','a5612f','86703a'),wood=.92,lit=.4,mult='f1ebe4',mist=.05,house=.9),
 honey=dict(tod='dusk',wash=('ffdc9a',.34),sun=(1690,270,66),hills=('e0b196','c08f63','94703e'),land=('b99a45','927a37'),water=('ffe2a8','c99a66','55766a'),
              glint='fff0bd',trees=('e88a2b','f2b542','cc5527'),wood=1.05,lit=.6,mult='fff0da',mist=0,house=1))
BYCHAPTER={1:'morning',2:'gold',3:'sun',4:'rain',5:'sun',6:'night',7:'storm',8:'honey'}
def tone(col,k):
    return hexmix(col,'14182e',1-k) if k<1 else hexmix(col,'fff3d0',min(.6,(k-1)*1.5))

CLOUDS=dict(sun=('b9cfe6','eef5fb','ffffff'),morning=('b7c6d2','dfe8ee','fbfdfe'),gold=('d9c3a4','fbeed2','fffaf0'),rain=('75828c','98a4ac','c6cfd2'),
 night=('1a2550','26346a','4d609c'),storm=('363d4b','525a68','e5c68c'),honey=('b9707c','f3ab86','ffe3ac'))
def cloud(c,x,y,w,h,light,seed=0):
    """Flat base at y, heaps of puffs, lit from the sun side, soft shadow below."""
    a,b,d=CLOUDS[light];r=Random(seed);P=[]
    n=max(6,int(w/52))
    for i in range(n):
        u=(i+.5)/n;q=(.17+.17*sin(pi*u))*min(w*.55,h*1.5)*r.uniform(.8,1.15);P.append((x-w/2+u*w,y-h*.62*sin(pi*u)**.8*r.uniform(.55,1.05),q))
    for i in range(n//2):P.append((x+w*r.uniform(-.28,.28),y-h*r.uniform(.2,.5),h*.3))
    side=-1 if (LIGHT[light]['sun'] or (1600,))[0]<x else 1
    c.save();c.rectangle(x-w,y-3*h,2*w,3*h);c.clip()
    def union(k=1,dx=0,dy=0):
        c.new_path()
        for px,py,q in P:c.new_sub_path();c.arc(px+dx*q,py+dy*q,q*k,0,2*pi)
    union();c.set_source_rgb(*rgb(b));c.fill()
    union();c.clip()
    if light in('storm','rain','night'):              # dark heap with one crisp lit rim towards the light
        c.rectangle(x-w,y-3*h,2*w,3*h);c.set_source_rgb(*rgb(hexmix(b,d,.72)));c.fill()
        for k,cc in((.05,hexmix(b,d,.3)),(.13,b)):
            for (px,py,q) in P:dot(c,px-side*q*k*1.2,py+q*k,q,cc)
        for (px,py,q) in P[1::3]:dot(c,px-side*q*.25,py+q*.4,q*.75,hexmix(b,a,.45))
    else:
        for (px,py,q) in P:dot(c,px+side*q*.16,py-q*.20,q*.80,d,.50)
        for (px,py,q) in P[::2]:dot(c,px+side*q*.3,py-q*.42,q*.46,d,.6)
    g=cairo.LinearGradient(0,y-h*.55,0,y);g.add_color_stop_rgba(0,*rgb(a),0);g.add_color_stop_rgba(1,*rgb(a),.95);c.rectangle(x-w,y-h,2*w,h);c.set_source(g);c.fill()
    c.restore()
def storm_light(c,x,y):
    """A gap in the clouds with long slanted light."""
    halo(c,x,y,900,240,'ffe3a6',.75);halo(c,x,y+10,420,110,'fff6d6',.7)
    for i in range(6):
        a=x-340+i*130;b=a-260+i*46;g=cairo.LinearGradient(0,40,0,y+30);g.add_color_stop_rgba(0,1,.90,.64,.0);g.add_color_stop_rgba(.5,1,.90,.64,.17);g.add_color_stop_rgba(1,1,.92,.7,.02)
        c.new_path()
        for q in((a,0),(a+46+10*i,0),(b+110,y+30),(b,y+30)):c.line_to(*q)
        c.close_path();c.set_source(g);c.fill()
def sky(c,light,yv,seed,clouds,sun):
    L=LIGHT[light]
    if light in('storm','rain'):
        t,m,b=(('333b4d','5d6678','e6c996') if light=='storm' else ('7d8c97','a8b4ba','dbe2e2'))
        g=cairo.LinearGradient(0,0,0,yv)
        for u,q in((0,t),(.6,m),(1,b)):g.add_color_stop_rgb(u,*rgb(q))
        c.rectangle(0,0,W,yv+6);c.set_source(g);c.fill()
        for i,(x,y,w,h) in enumerate([(200,yv*.35,1100,200),(1180,yv*.24,1200,170),(2150,yv*.40,1000,220)]+clouds):cloud(c,x,y,w,h,light,seed+i)
        if light=='storm':storm_light(c,1650,yv-20)
        return
    asky(c,L['tod'],yv,seed=seed,sun=sun,clouds=[],raysn=7)
    rect(c,0,0,W,yv+4,*L['wash'])
    for i,(x,y,w,h) in enumerate(clouds):cloud(c,x,y,w,h,light,seed+i)

# ---------------------------------------------------------------- camera
class View:
    """Looks downstream from X0, Y0. deck = height of the planks above the water, eye = height above the planks."""
    def __init__(v,X0=0,Y0=14,deck=3.,eye=2.6,yv=430,foc=1150,wide=0):
        v.X0,v.Y0,v.deck,v.eye,v.yv,v.foc,v.wide=X0,Y0,deck,eye,yv,foc,wide
        v.cam=R.Cam(yv,eye,foc)
    def p(v,Y):return v.foc/max(.05,Y-v.Y0)
    def __call__(v,X,h,Y):
        m=v.p(Y);return W/2+(X-v.X0)*m,v.yv+(v.deck+v.eye-h)*m
    def near(v,y=H+30,h=None):
        """Y where height h meets picture row y"""
        return v.Y0+v.foc*(v.deck+v.eye-(v.deck if h is None else h))/(y-v.yv)
VIEW=dict(
 ek_bridge=View(),
 ek_bridge_low=View(0,24.4,3,.62,800,1300),
 ek_bridge_redend=View(38.4,14,1.35,2.6,430,1150,3.6),
 ek_bridge_whiteend=View(-38.4,14,1.35,2.6,430,1150,3.6),
 ek_bridge_side=View(0,-76,2.3,11.5,400,1900),
 ek_bridge_high=View(-14,-98,2.3,46,120,1750),
 ek_bridge_last=View(0,-10,.25,3.55,452,1230),
)
def bend(Y):return 34*(max(0,Y-45)/170)**2*(1 if Y<500 else 1)
def shore(v,Y,side):
    half=41+1.5*sin(Y*.21+side)+.02*max(0,Y-40)
    if v.wide and Y<40:half+=v.wide*sat((40-Y)/12)-1.5*sin(Y*.21+side)*sat((40-Y)/12)+.35*sin(Y*1.3)
    return bend(Y)+side*half

def ridge(c,y0,amp,col,seed,base,bumps=0,cols=None):
    r=Random(seed);a=[r.uniform(0,6.3) for _ in range(4)]
    f=lambda x:y0-amp*(.55*sin(x*.0021+a[0])+.3*sin(x*.0049+a[1])+.15*sin(x*.011+a[2]))
    xs=range(-40,W+60,20)
    fill(c,[(-40,base)]+[(x,f(x)) for x in xs]+[(W+40,base)],col)
    if bumps:
        for i in range(bumps):
            x=i*(W+60)/bumps-20+r.uniform(-14,14);q=r.uniform(11,25)
            dot(c,x,f(x)+q*.35,q,hexmix(col,r.choice(cols),.34) if cols else col,1,q*.84)
    return f
def tree(c,x,y,m,L,seed,k=1):
    r=Random(seed);h=m*r.uniform(5,8);cols=L['trees'];w=L['wood']
    poly(c,[(x-.16*m,y),(x-.08*m,y-h*.5),(x+.08*m,y-h*.5),(x+.18*m,y)],tone('6b4a3a',w),1 if m>12 else 0,1,m>12)
    col=cols[seed%len(cols)]
    for dx,dy,q,kk in ((-.20,-.50,.24,.82),(.22,-.53,.24,.86),(0,-.70,.29,.93),(-.11,-.63,.25,1.),(.09,-.60,.22,1.)):
        dot(c,x+dx*h,y+dy*h,q*h,tone(col,kk),1,q*h*.93)
    for i in range(7):
        dot(c,x+r.uniform(-.27,.18)*h,y-r.uniform(.5,.89)*h,h*.05,hexmix(col,L['glint'],.33),.75,h*.034)
def house(c,x,y,w,h,kind,L,seed=0,lit=None):
    """Timber house, base line y. kind = white, red, paint (a red house with new white paint)."""
    r=Random(seed*7+3);f=L['house']
    wall={'white':('f7ead0','f2dfbd','fbf2e0')[seed%3],'red':('b94a38','a83c33','c65a40')[seed%3],'paint':'fbf8ef'}[kind]
    roof={'white':('8d6f5c','7b6a66','a07a58')[seed%3],'red':('5b3236','6b3a33','4c3038')[seed%3],'paint':'5b3236'}[kind]
    wall,roof,beam=(tone(q,f) for q in (wall,roof,'6e4634' if kind!='red' else '5a2b2a'))
    lw=max(.8,w*.018)
    rect(c,x-w/2,y-h*.60,w,h*.60,wall)
    fill(c,[(x+w*.22,y-h*.60),(x+w/2,y-h*.60),(x+w/2,y),(x+w*.22,y)],INK,.11)
    gable=seed%2
    if gable:
        fill(c,[(x-w*.5,y-h*.59),(x,y-h),(x+w*.5,y-h*.59)],wall)
        line(c,[(x-w*.60,y-h*.53),(x,y-h*1.03),(x+w*.60,y-h*.53)],roof,w*.10)
        line(c,[(x,y-h*.95),(x,y-h*.6)],beam,lw*1.4)
    else:
        poly(c,[(x-w*.60,y-h*.57),(x-w*.42,y-h),(x+w*.42,y-h),(x+w*.60,y-h*.57)],roof,lw*.6)
        for j in (1,2):line(c,[(x-w*(.60-.06*j),y-h*(.57+.14*j)),(x+w*(.60-.06*j),y-h*(.57+.14*j))],INK,lw*.5,.35)
    for a,b in (((-.5,-.6),(.5,-.6)),((-.5,-.31),(.5,-.31)),((-.5,-.6),(-.5,0)),((.5,-.6),(.5,0)),((-.16,-.6),(-.16,0)),((-.5,-.31),(-.3,0)),((.5,-.31),(.3,0))):
        line(c,[(x+a[0]*w,y+a[1]*h),(x+b[0]*w,y+b[1]*h)],beam,lw)
    lit=L['lit'] if lit is None else lit
    for i,(a,b) in enumerate(((-.33,-.5),(.02,-.5),(.33,-.5),(-.33,-.22),(.33,-.22))):
        on=lit and kind!='paint' and r.random()<.45+.5*lit
        box(c,x+a*w-w*.065,y+b*h-h*.045,w*.13,h*.125,'ffd67a' if on else tone('5c7f92' if f>.5 else '34456c',1),w*.012,lw*.7)
        if on and w>40:halo(c,x+a*w,y+b*h,w*.16,h*.16,'ffc457',.42)
    box(c,x-w*.07,y-h*.24,w*.14,h*.24,tone('7a3f33' if kind!='red' else 'ecd3a4',f),w*.02,lw*.7)
    rect(c,x+w*.2,y-h*1.05,w*.09,h*.2,tone('84564a',f))

def water_fill(c,pts,L,y0,y1):
    g=cairo.LinearGradient(0,y0,0,y1)
    for u,q in zip((0,.30,1),L['water']):g.add_color_stop_rgb(u,*rgb(q))
    c.new_path()
    for p in pts:c.line_to(*p)
    c.close_path();c.set_source(g);c.fill()
def river_edges(v,far=900):
    Ys=[];Y=max(v.near(H+40,0),v.Y0+.9)
    while Y<far:Ys.append(Y);Y=v.Y0+(Y-v.Y0)*1.10
    Ys.append(far)
    return Ys
def river_path(c,v,far=900):
    Ys=river_edges(v,far)
    pts=[v(shore(v,Y,-1),0,Y) for Y in Ys]+[v(shore(v,Y,1),0,Y) for Y in reversed(Ys)]
    c.new_path()
    for p in pts:c.line_to(*p)
    c.close_path();return pts
def valley(c,v,light,rows=5,mill_on=True):
    L=LIGHT[light];yv=v.yv
    sun=L['sun']
    sky(c,light,yv,19,[(300,yv-58,620,230),(1060,yv-95,420,150),(2080,yv-46,760,280)],sun and (sun[0],min(sun[1],yv*.55),sun[2]))
    a,b,d=L['hills']
    ridge(c,yv-92,64,a,4,yv+4)
    ridge(c,yv-50,50,b,11,yv+4,90,L['trees'])
    ridge(c,yv-17,24,d,23,yv+4,120,L['trees'])
    grad(c,0,yv-2,W,H-yv+2,hexmix(d,L['land'][0],.6),L['land'][1])
    # Both banks: slices of sloping land from far to near with houses and trees on them.
    top=max(v.near(H,1),v.Y0+4)
    for j,Y in enumerate(q for q in (330,240,178,136,104,78,57,40) if q>top+8):
        u=sat((330-Y)/290);m=v.p(Y)
        for side in (-1,1):
            e=shore(v,Y,side)
            prof=lambda q:1.0+min(16,.15*q)+.5*sin(q*.17+Y)
            col=hexmix(hexmix(d,L['land'][0],.3+.7*u),b,.45*(1-u))
            lim=2200/m
            ps=[v(e+side*q,prof(q),Y) for q in (0,3,8,15,25,40,60,90,140,220,400)]
            x0,y0=v(e,0,Y)
            fill(c,ps+[(ps[-1][0],H+40),(x0,H+40)],col)
            line(c,ps[:9],hexmix(col,L['glint'],.28),max(1,m*.12),.6)
            r=Random(j*9+side)
            q=5+j%2*4
            n=0
            while q<150 and q*m<2300:
                x,y=v(e+side*q,prof(q),Y+1)
                if -160<x<W+160:
                    if r.random()<(.64 if j<7 else .5) and q>7:
                        kind='white' if side<0 else 'red'
                        if side>0 and n>=max(0,rows)*1.2 and rows<5:kind='paint'
                        house(c,x,y+.3*m,m*6.2,m*r.uniform(7,8.8),kind,L,j*13+n+(0 if side<0 else 5));n+=1
                    else:tree(c,x,y+.3*m,m*.86,L,j*17+int(q)+(side>0)*3)
                q+=r.uniform(8.5,12)
    grass(c,v,L)
    pts=river_path(c,v)
    y0=min(p[1] for p in pts)
    # wet sand and mud along both edges
    for side in (-1,1):
        Ys=river_edges(v)
        fill(c,[v(shore(v,Y,side)+side*(1.6+.7*sin(Y)),.25,Y) for Y in Ys]+[v(shore(v,Y,side)-side*1.5,0,Y) for Y in reversed(Ys)],tone('a58a62',min(1,L['wood']+.05)))
    water_fill(c,pts,L,y0,H)
    c.save();river_path(c,v);c.clip()
    # mirror of the hills, banks and sky light
    for i in range(7):
        y=y0+6+i*i*3.1;smoothfill(c,[(-80,y-8),(W*.25,y+5*sin(i*3)),(W*.6,y-6*cos(i)),(W+80,y),(W+80,y+5+i*1.7),(-80,y+6+i*1.7)],d,.30-.036*i)
    for side in (-1,1):
        Ys=river_edges(v)
        for wd,al in ((9,.13),(5,.18),(2.4,.2)):
            fill(c,[v(shore(v,Y,side),0,Y) for Y in Ys]+[v(shore(v,Y,side)-side*(wd+1.2*sin(Y*1.7)),0,Y) for Y in reversed(Ys)],hexmix(d,'1d2e2b',.45),al)
    if sun and light!='storm':
        for i in range(44):
            u=i/43;y=y0+5+u**1.6*(H-y0);hw=(20+190*u)*(.55+.45*sin(i*12.9))
            x=sun[0]+26*sin(i*7.7)*u*3
            smoothfill(c,[(x-hw,y),(x,y-2-5*u),(x+hw,y),(x,y+2+5*u)],L['glint'],.5-.28*u)
    elif light=='storm':halo(c,1720,y0+30,820,150,'ffe9bd',.34)
    c.restore()
    for i,(X,Y,side) in enumerate([(q,Y,s) for s in (-1,1) for Y in (16,22,31,44,62) for q in (0,) if Y>top+1]):
        m=v.p(Y);x,y=v(shore(v,Y,side)+side*.3,0,Y)
        if -200<x<W+200:reeds(c,x,y,m,i,L)
def grass(c,v,L):
    """Tufts, flowers, soft light and field stripes on the near banks."""
    r=Random(70);y0=v(0,0,42)[1]
    for i in range(16):
        y=y0+(i/15)**1.5*(H-y0);x=r.uniform(0,W);halo(c,x,y,r.uniform(260,520),30+50*i/15,hexmix(L['land'][i%2],L['glint'],.45),.30)
    for i in range(520):
        u=r.random()**1.4;y=mix(y0,H,u);x=r.uniform(0,W);q=7+30*u
        cc=hexmix(L['land'][1],(L['glint'],'1d2e2b')[i%2],r.uniform(.12,.4))
        for d in(-.45,0,.45):line(c,[(x,y),(x+d*q*.7,y-q*r.uniform(.7,1))],cc,1+1.6*u,.8)
        if i%11==0:dot(c,x+q*.4,y-q,2+3*u,tone(('fff4d8','f2c04a','e88a5a')[i%3],min(1,L['wood']+.1)))
def reeds(c,x,y,m,seed,L):
    r=Random(seed+50)
    for i in range(13 if m<60 else 34):
        a=r.uniform(-1,1)*(1 if m<60 else .8);h=m*r.uniform(.5,1.5)
        line(c,[(x+a*m*.8,y+3),(x+a*m*.9+h*.05,y-h*.6),(x+a*m*1.1+h*.14*a,y-h)],tone(('8a8a42','a89a50','6e7a3c')[i%3],L['wood']),max(1,m*.035))
        if i%3==0:box(c,x+a*m*1.1+h*.14*a-m*.035,y-h-m*.11,m*.07,m*.24,tone('6b3f2a',L['wood']),m*.03,0)

# ---------------------------------------------------------------- wood
def plank_col(X,i,L,white=None):
    white=X<0 if white is None else white
    a=('dccdb0','d2bf9d','e4d7bd','cbb38e') if white else ('b0664a','a25840','bb7453','98513c')
    return tone(a[(i*7+i//3)%4],L['wood'])
def deck(c,v,light,x0=-40,x1=40,y1=30):
    """Planks run across the bridge. From above the line: whitewashed on the white half, red-brown on the red half."""
    L=LIGHT[light];near=max(v.near(H+40),v.Y0+.3);pw=.34;m0=v.p(near)
    a=max(x0,v.X0-1300/v.p(y1));b=min(x1,v.X0+1300/v.p(y1))
    n0,n1=int(a/pw)-1,int(b/pw)+1
    (ax,ay),(bx,by)=v(a,v.deck,y1),v(b,v.deck,y1)
    c.save()
    c.new_path()
    for q in ((a,y1),(b,y1),(b,near),(a,near)):c.line_to(*v(q[0],v.deck,q[1]))
    c.close_path();c.clip()
    for i in range(n0,n1+1):
        X=i*pw;r=Random(i*31+5);col=plank_col(X+.1,i,L)
        q=[v(X,v.deck,y1),v(X+pw,v.deck,y1),v(X+pw,v.deck,near),v(X,v.deck,near)]
        fill(c,q,col)
        fill(c,[v(X,v.deck,y1),v(X+.035,v.deck,y1),v(X+.035,v.deck,near),v(X,v.deck,near)],hexmix(col,INK,.66),.9)
        fill(c,[v(X+.04,v.deck,y1),v(X+.07,v.deck,y1),v(X+.07,v.deck,near),v(X+.04,v.deck,near)],hexmix(col,'fff6dc',.55),.55)
        for g in range(3):
            xx=X+r.uniform(.09,.30);ya=r.uniform(near,near+3);yb=ya+r.uniform(.6,4)
            p,w0=v(xx,v.deck,ya),v.p(ya)*.008
            line(c,[p,v(xx+r.uniform(-.02,.02),v.deck,(ya+yb)/2),v(xx,v.deck,yb)],hexmix(col,INK,.36),max(.8,w0),.5)
        Y=near+r.uniform(.4,9)                       # one worn butt joint with two nails, never in a row with the neighbour
        p,q=v(X+.03,v.deck,Y),v(X+pw,v.deck,Y);mm=v.p(Y)
        line(c,[p,q],hexmix(col,INK,.55),max(.8,mm*.013),.75)
        for s in (-1,1):
            for z in (.10,.25):x,y=v(X+z,v.deck,Y+s*.10);dot(c,x,y,max(.8,mm*.012),INK,.6,mm*.006)
        if r.random()<.34:                           # worn paint
            Y=near+r.uniform(.3,6);m=v.p(Y)*.1;x,y=v(X+.18,v.deck,Y)
            smoothfill(c,[(x-m,y),(x-m*.3,y-m*.35),(x+m,y-m*.1),(x+m*.5,y+m*.4)],hexmix(col,'9a6a48' if X<0 else 'dfae84',.55),.55)
    if a<0<b:                                        # the painted line
        w=.15
        fill(c,[v(-w,v.deck,y1),v(w,v.deck,y1),v(w,v.deck,near),v(-w,v.deck,near)],tone('fff1b8',min(1,L['wood']+.12)))
        r=Random(8)
        for i in range(13):
            Y=near+(y1-near)*r.random()**2;s=r.choice((-1,1));m=v.p(Y)
            ln=.15+.5*r.random();cc=plank_col(s*.1,1,L);fill(c,[v(s*w,v.deck,Y),v(s*(w-.022),v.deck,Y+ln*.3),v(s*(w-.016),v.deck,Y+ln*.7),v(s*w,v.deck,Y+ln)],cc,.9)
    yy=ay
    for i in range(6):rect(c,-20,yy-1,W+40,12+i*20,INK,.036)
    halo(c,(L['sun'] or (1600,0))[0],yy+90,900,260,L['glint'],.25 if light!='night' else .22)
    c.restore()
def rail_paint(c,v,light,x0=-40,x1=40,Y=30,a=1,poles=True):
    L=LIGHT[light];m=v.p(Y);h=v.deck
    lo=max(x0,v.X0-1260/m);hi=min(x1,v.X0+1260/m)
    col=lambda X:tone('fffaf0' if X<0 else 'c23a30',L['wood']*.98)
    for lo1,hi1,cc in ((lo,min(0,hi),col(-1)),(max(0,lo),hi,col(1))):
        if hi1<=lo1:continue
        for hh,t in ((.42,.07),(1.05,.12)):
            (xa,y),(xb,_)=v(lo1,h+hh,Y),v(hi1,h+hh,Y)
            box(c,xa,y-t*m/2,xb-xa,t*m,cc,2,max(.8,m*.014));rect(c,xa,y-t*m/2+1,xb-xa,max(1,t*m*.25),'ffffff',.35 if L['lit']<1 else .12)
    n=2.
    i=int(lo/n)-1
    while i*n<=hi:
        X=i*n+1;i+=1
        if not lo<=X<=hi:continue
        x,y=v(X,h,Y);cc=col(X)
        box(c,x-.075*m,y-1.16*m,.15*m,1.2*m,cc,m*.03,max(.8,m*.016))
        rect(c,x+.02*m,y-1.1*m,.05*m,1.1*m,INK,.16)
        for s in (.5,):box(c,x+s*m*.66-m*.03,y-1.02*m,.06*m,1.0*m,cc,1,max(.6,m*.01));box(c,x+1.33*m-m*.03,y-1.02*m,.06*m,1.0*m,cc,1,max(.6,m*.01))
def flag(c,x,y,m,t,red,seed=0,hp=3.1,calm=0):
    """pole foot x,y. The cloth waves from the pole outwards."""
    cc='c7372f' if red else 'fffaf0'
    line(c,[(x,y),(x,y-hp*m)],'4a3a3a',max(2,m*.085));line(c,[(x-.012*m,y),(x-.012*m,y-hp*m)],'a88a68',max(1,m*.035))
    dot(c,x,y-hp*m,m*.075,'e0b45c')
    w,hh=1.25*m,.72*m;top=y-hp*m+.06*m;n=9
    f=lambda u,k:(x+u*w*(1-.06*sin(t*3+seed)),top+k*hh*(1-.16*u)+u*hh*(.16+.5*calm)+.13*hh*u*sin(5.2*u-t*6.4+seed*1.7))
    A_=[f(i/n,0) for i in range(n+1)];B=[f(i/n,1) for i in range(n+1)]
    tip=f(.78,.5)
    poly(c,A_+[tip]+B[::-1],cc,max(1,m*.022))
    for i in range(n-1):
        q=sin(5.2*(i/n)-t*6.4+seed*1.7+1.2)
        if q>0:fill(c,[A_[i],A_[i+1],B[i+1],B[i]] if i<n-3 else [A_[i],A_[i+1],tip,B[i]],INK,.13*q)
    line(c,[f(i/n,.30) for i in range(n-1)],'ffffff' if red else 'd9a441',max(1,m*.04),.8)

# ---------------------------------------------------------------- people in the distance: cached sprites of the real cast
@lru_cache(maxsize=560)
def sprite(who,phase,d,move,ppm,view='front',emo='',raised=False):
    import ek_people as P
    k=ppm/K.PPM;h=K.height(who,k);w=int(h*1.5)+8;hh=int(h*1.42)+8
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,hh);c=cairo.Context(s)
    o=dict(view=view,no_shadow=True)
    if emo:o['emo']=emo
    if emo in ('shock','surprise'):o['mouth']=.55
    if emo in ('happy','laugh'):o['mouth']=.25+.5*(phase%2)
    if raised:
        b=.05*sin(phase*pi/2);o['reach']={'l':(-.20,-.80+b),'r':(.20,-.80-b)}
    if view=='front':o.update(face_yaw=.42*d)
    import sys
    qa=sys.modules.get('motionqa');rec=getattr(qa,'_rec',None)      # off-screen drawing: QA would note this person at the small sheet's corner
    if qa:qa._rec=None
    try:
        try:P.person(c,who,w/2,hh-h*.10,phase*.14,d,k,move,**o)
        except Exception:
            o.pop('reach',None);P.person(c,who,w/2,hh-h*.10,phase*.14,d,k,'idle',**o)
    finally:
        if qa:qa._rec=rec
    s.flush();return s,w/2,hh-h*.10
def put_sprite(c,x,y,who,t,d=1,move='idle',ppm=60,view='front',emo='',raised=False,seed=0,hop=0,still=False):
    q=int(round(ppm/6)*6) or 6;f=ppm/q
    ph=seed%8 if still else int((t*(7 if hop or raised else 3.2)+seed*1.37))%8
    s,ox,oy=sprite(who,ph,d,move,q,view,emo,raised)
    y2=y-abs(sin(t*5.3+seed))*hop*ppm
    dot(c,x,y,ppm*.24,INK,.25,ppm*.055)
    c.save();c.translate(x,y2)
    if not still:c.rotate(.018*sin(t*1.7+seed));c.scale(1,1+.008*sin(t*2.6+seed))
    c.scale(f,f);c.set_source_surface(s,-ox,-oy);c.get_source().set_filter(cairo.FILTER_BILINEAR);c.paint();c.restore()
MOODS=dict(idle=('',)*3+('smile','focused'),frozen=('shock','surprise','shock','scared'),shout=('happy','laugh','happy','shock'),
           cheer=('happy','laugh','happy'),worried=('scared','sad','shock','focused'),run=('scared','shock','happy'))
def people(side):
    import ek_people as P
    return list(P.WHITE if side=='white' else P.RED)
def crowd_rows(s,v,rows,side,t,mood='idle',h=None,look=None,skip=0,z=None):
    """rows = [(X0,X1,Y,step metres)]; one queue item per row"""
    cast=people(side);n=0
    for a,b,Y,step in rows:
        items=[];X=a;i=0
        while X<=b:
            x,y=v(X+.13*sin(n*9.1),h(X) if callable(h) else v.deck if h is None else h,Y+.2*sin(n*5.))
            if -140<x<W+140:items.append((x,y,n))
            X+=step*(.9+.24*((n*7)%5)/4);n+=1
        m=v.p(Y)
        def row(c,items=items,m=m):
            for x,y,j in items:
                who=cast[(j*7+skip)%len(cast)];d=(1 if x<(look or W/2) else -1)
                e=MOODS.get(mood,('',));e=e[j%len(e)]
                up=mood in ('cheer','shout') and j%3!=1
                put_sprite(c,x,y,who,t,d,'run' if mood=='run' else 'idle',m,'front',e,up,j,.10 if mood=='cheer' else .03 if mood=='shout' else 0,mood=='frozen')
        s.put(items and (z or max(q[1] for q in items)) or 5,row)

# ---------------------------------------------------------------- living water, weather
def ripples(c,v,light,t,n=150,speed=2.2,y1=90,x0=-40,x1=40,top=None,a=1):
    """Short lens-shaped lights that travel downstream, away from us. Seeds are fixed in the water, so nothing pops."""
    L=LIGHT[light];near=max(v.near(H+10,0),v.Y0+1);near=near if top is None else max(near,top)
    span=y1-near;r=Random(77)
    for i in range(n):
        X=r.uniform(x0,x1)+bend(near);b=r.random();w=r.uniform(.5,2.2);dark=i%3==0
        u=(b+speed*t/span)%1;u2=u**1.7;Y=near+span*u2;m=v.p(Y)
        X+=.35*sin(t*1.3+i)+bend(Y)
        if abs(X-bend(Y))>40:continue
        x,y=v(X,0,Y)
        if not(-150<x<W+150 and y<H+20):continue
        al=sat(u*9)*sat((1-u)*6)*(.5+.3*sin(t*2+i*2.1))*a
        hw=w*m*.5;th=max(.8,m*.045)
        smoothfill(c,[(x-hw,y),(x-hw*.3,y-th),(x+hw*.5,y-th*.7),(x+hw,y),(x+hw*.2,y+th*.5)],hexmix(L['water'][2],INK,.2) if dark else L['glint'],al*(.42 if dark else .72))
def glitter(c,v,light,t,y0,y1,n=70):
    L=LIGHT[light]
    if not L['sun'] or light=='storm':return
    r=Random(5);sx=L['sun'][0]
    for i in range(n):
        u=r.random()**1.3;y=mix(y0+4,y1,u);x=sx+r.gauss(0,1)*(18+125*u)+4*sin(t*2+i)
        q=max(0,sin(t*(2.1+r.random()*2)+i*4.7))**2
        w=(7+40*u)*(.4+.6*q);smoothfill(c,[(x-w,y),(x,y-1-3*u),(x+w,y),(x,y+1+3*u)],L['glint'],.85*q)
def mist(c,t,a,y0,y1,col='f1f5f6',seed=0):
    if a<=0:return
    r=Random(seed+3)
    for i in range(15):
        y=r.uniform(y0,y1);w=r.uniform(430,820);x=(r.uniform(0,W+900)+t*r.uniform(9,26))%(W+1300)-650
        halo(c,x,y,w,r.uniform(50,120),col,a*r.uniform(.28,.6))
def rain(c,t,a,splash=(760,H),n=230,part='drops'):
    if a<=0:return
    r=Random(6)
    for i in range(int(n*a) if part=='drops' else 0):
        d=r.uniform(.45,1);x=r.uniform(-50,W+260);y=(r.uniform(0,H)+t*2100*d)%(H+160)-130
        line(c,[(x-y*.10,y),(x-y*.10-9*d,y+78*d)],'eef5f7',1+1.9*d,.20+.30*d)
    for i in range(int(80*a) if part!='drops' else 0):
        u=t*2.6+Random(i).random();q=Random(i*991+int(u));u%=1
        y=q.uniform(*splash);x=q.uniform(0,W);m=.35+(y-splash[0])/(splash[1]-splash[0])
        c.save();c.translate(x,y);c.scale((4+22*u)*m,(1.5+5.5*u)*m);c.arc(0,0,1,0,2*pi);c.restore()
        c.set_source_rgba(.95,.98,1,.55*(1-u));c.set_line_width(1.8);c.stroke()
def splash(c,x,y,m,u,col='f4f8f4',seed=0):
    """Soft spray of something that falls in. m = px per metre, u = 0..1."""
    if not 0<u<1:return
    r=Random(seed)
    for i in range(3):
        q=sat(u*1.3-.14*i)
        if q:c.save();c.translate(x,y);c.scale(m*(.5+2.2*q),m*(.13+.5*q));c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgba(*rgb(col),.7*(1-q));c.set_line_width(max(1,m*.06*(1-q)+1));c.stroke()
    for i in range(46):                              # thin drops, stretched along their flight
        a=r.uniform(-1,1);hh=r.uniform(.6,2.3)*m;k=(1-.5*abs(a));f=lambda q:(x+a*m*1.6*q,y-hh*4*q*(1-q)*k)
        p,q=f(u),f(max(0,u-.045));line(c,[q,p],col,max(1.2,m*r.uniform(.012,.034)),.85*(1-u))
    for i in range(7):halo(c,x+(i-3)*.32*m,y-m*.8*sin(pi*u),m*.8,m*.9,col,.4*(1-u))
def flotsam(c,v,t,light,n=12,seed=0,near=3,far=60):
    """Broken boards drift downstream, always the same way, and turn slowly."""
    L=LIGHT[light];r=Random(seed+9)
    for i in range(n):
        b=r.random();X=r.uniform(-9,9);u=(b+t*.035)%1;Y=v.Y0+near+4+(far-near)*u**1.6;m=v.p(Y);x,y=v(X,.03,Y);ln=r.uniform(.5,1.3)
        a=.35*sin(i+t*.35);al=sat(u*8)*sat((1-u)*8);white=i%2
        c.save();c.translate(x,y+m*.03*sin(t*2+i));c.scale(1,.34);c.rotate(a+i)
        c.push_group()
        rect(c,-ln*m-4,-.02*m,2*ln*m+8,.34*m,'f4e9cf',.5)
        box(c,-ln*m,-.12*m,2*ln*m,.27*m,plank_col(-1 if white else 1,i,L),3,max(1,m*.02))
        line(c,[(-ln*m*.8,0),(ln*m*.7,.02*m)],INK,max(.7,m*.012),.5)
        c.pop_group_to_source();c.paint_with_alpha(al);c.restore()

# ---------------------------------------------------------------- steamroller, 4.2 m long, 3 m high
def steamroller(c,x,y,m,t=0,d=1,roll=0,sink=0,tilt=0,driver=True,smoke=1,light='storm',seed=0):
    """x,y = ground under the middle. roll in metres turns the drums. sink 0..1 in mud."""
    c.save()
    if sink:
        c.rectangle(x-5*m,y-9*m,10*m,9*m+.14*m);c.clip()
    c.translate(x,y+sink*1.7*m);c.rotate(tilt);c.scale(d*m/100,m/100)
    w=max(.5,min(1,LIGHT[light]['wood']+.1));q=lambda a:tone(a,w)
    def wheel(cx,r,spokes):
        dot(c,cx,-r,r+4,INK);dot(c,cx,-r,r,q('575a66'));dot(c,cx,-r,r*.80,q('7d818c'));dot(c,cx,-r,r*.68,q('3f424d'))
        for i in range(spokes):
            a=roll*100/r+i*2*pi/spokes;line(c,[(cx,-r),(cx+r*.72*cos(a),-r+r*.72*sin(a))],q('b98d4a'),r*.13)
        dot(c,cx,-r,r*.2,q('e0b45c'));c.arc(cx,-r,r*.9,-2.4,-1.2);c.set_source_rgba(1,1,1,.35);c.set_line_width(r*.07);c.stroke()
    box(c,-150,-150,250,46,q('3a5b4a'),8,5)                 # frame
    box(c,-60,-214,190,88,q('487a5c'),40,5)                 # boiler
    for xx in (-20,40,95):rect(c,xx,-212,9,84,q('e0b45c'))
    rect(c,-40,-204,150,12,'ffffff',.25)
    box(c,92,-296,34,92,q('3b3a44'),4,5);box(c,84,-306,50,20,q('e0b45c'),6,4)
    for xx in (-148,-62):box(c,xx,-306,10,170,q('6b4634'),2,3)
    if driver:
        sk=('d9a27c','8a5a3c','f0c8a4','6b4330')[seed%4]
        box(c,-130,-226,52,76,q('e8d9bb'),14,4)
        oval(c,-104,-248,29,30,q(sk),4);fill(c,[(-136,-258),(-130,-288),(-104,-298),(-78,-288),(-72,-258)],q('f4ead2'));line(c,[(-138,-257),(-70,-257)],INK,6)
        dot(c,-90,-246,4.5,INK);dot(c,-107,-246,4.5,INK);line(c,[(-102,-232),(-90,-233)],INK,3.5)
        line(c,[(-94,-204),(-62,-206)],INK,18);line(c,[(-94,-204),(-62,-206)],q('e8d9bb'),12);oval(c,-58,-208,10,10,q(sk),3)
    box(c,-176,-328,150,22,q('c6483a'),9,5)
    line(c,[(-60,-180),(-60,-214)],INK,6);oval(c,-58,-216,20,6,q('8a5a3a'),4)
    wheel(-112,66,8)
    for xx in(66,196):box(c,xx-6,-128,13,76,q('3a5b4a'),4,4)      # fork and the heavy smooth drum
    box(c,60,-140,142,22,q('3a5b4a'),6,4);box(c,96,-168,30,34,q('3a5b4a'),4,4)
    dot(c,131,-60,64,INK);dot(c,131,-60,59,q('8d9099'));dot(c,131,-60,50,q('a9acb4'));dot(c,131,-60,40,q('8d9099'))
    a=roll*100/60
    for i in range(6):b=a+i*pi/3;dot(c,131+46*cos(b),-60+46*sin(b),4.5,INK)
    line(c,[(131+38*cos(a),-60+38*sin(a)),(131-38*cos(a),-60-38*sin(a))],INK,4,.35)
    dot(c,131,-60,11,q('e0b45c'));c.arc(131,-60,55,-2.5,-1.2);c.set_source_rgba(1,1,1,.5);c.set_line_width(6);c.stroke()
    c.restore()
    if smoke:
        c.save()
        sx=x+d*1.09*m;sy=y-3.05*m+sink*1.7*m
        for i in range(8):
            u=(t*.42+i/8+seed*.13)%1;halo(c,sx-d*m*1.9*u+.14*m*sin(i*3+t),sy-m*2.3*u,m*(.35+1.1*u),m*(.33+.9*u),'5a5560' if light!='sun' else '8d8790',.72*(1-u)*smoke)
        c.restore()

# ---------------------------------------------------------------- whole bridge from the side (and from the hill)
POSTX=range(-40,41,5)
def dh(v,X):return 1.35+(v.deck-1.35)+1.1*(1-(X/40)**2)
def fallen(X,b):
    """0..1 for the post at X: the rollers come from the white side, so the posts go from left to right. X=0 stays."""
    if abs(X)>25 or X==0 or b<=0:return 0
    return ease((b-(X+25)/50*.72)/.28)
def span_fall(X,b):return max(fallen(X,b),fallen(X+5,b))if abs(X+2.5)<30 else 0
def side_bridge(c,v,light,b=0,lean=0,part='all',t=0):
    """part: back (posts, deck, far rail), front (near rail), all"""
    L=LIGHT[light];w=L['wood'];dark=tone('6b4938',w)
    def post(X,Y,f=0,ln=0):
        m=v.p(Y);x,y=v(X,-.1,Y);xt,yt=v(X,dh(v,X)-.15,Y);h=y-yt
        c.save();c.translate(x,y)
        if f:c.rectangle(-40*m,-40*m,80*m,40*m+2);c.clip();c.translate(0,f*f*h*.9);c.rotate(f*1.15)
        if ln:c.rotate(ln*.62)
        pw=.52*m
        box(c,-pw/2,-h,pw,h,tone(('8a5d42','7a5340','946647')[abs(X+Y)%3],w*(1 if Y<5 else .78)),2,max(.8,m*.05))
        rect(c,-pw*.42,-h,pw*.22,h,'ffe2b0',.28);rect(c,pw*.14,-h,pw*.3,h,INK,.2)
        rect(c,-pw/2,-h*.24,pw,h*.24,tone('44583d',w),.75)
        for q in (.5,.86):rect(c,-pw*.56,-h*q,pw*1.12,max(1.5,.09*m),tone('3c3a44',w))
        c.restore()
        if f<.5:                                     # reflection and foam ring
            for i in range(5):
                yy=y+(.25+i*.42)*m;q=.32*m*(1+.25*sin(i*2+t*2+X));rect(c,x-q+.12*m*sin(t*1.6+i*1.9+X),yy,2*q,max(1,.20*m),dark,.34-.055*i)
            oval(c,x,y,.55*m,.10*m,L['glint'],0,.45,False)
    if part in ('all','back'):
        m=v.p(0)                                     # deep shadow on the water below the deck
        for X in POSTX:
            if X<40 and not span_fall(X,b)>.5:
                fill(c,[v(X,0,0),v(X+5,0,0),v(X+5,0,27),v(X,0,27)],hexmix(L['water'][2],INK,.55),.55)
                fill(c,[v(X,0,-5),v(X+5,0,-5),v(X+5,0,0),v(X,0,0)],hexmix(L['water'][2],INK,.4),.28)
        for Y in (27,18,9):
            for X in POSTX:
                if fallen(X,b)<.95 and not(X==0 and b>.6):post(X,Y,fallen(X,b))
        for X in POSTX:                              # braces between the front posts
            if X<40 and not span_fall(X,b) and not (b>.55 and X in (-5,0)):
                for p,q in (((X,.5),(X+5,dh(v,X+5)-.5)),((X,dh(v,X)-.5),(X+5,.5))):
                    line(c,[v(p[0],p[1],.3),v(q[0],q[1],.3)],tone('5d4034',w),max(1.5,m*.15))
        for X in POSTX:
            if fallen(X,b)<1:post(X,0,fallen(X,b),lean if X==0 and b>.9 else 0)
        for X in POSTX:
            if X>=40:break
            f=span_fall(X,b)
            if f>=1:continue
            if X in (-5,0) and b>.5:f=max(f,ease((b-.5)/.3))
            if f>=1:continue
            for i in range(10):
                xa,xb=X+i*.5,X+i*.5+.5;ff=ease(f*1.35-.035*((i*7)%10)) if f else 0
                drop=ff*ff*(dh(v,X)+.5);r=.5*sin(i*5+X)*ff
                if ff>=1:continue
                q=[v(xa,dh(v,xa)-drop,30),v(xb,dh(v,xb)-drop+r,30),v(xb,dh(v,xb)-drop+r,0),v(xa,dh(v,xa)-drop,0)]
                col=plank_col(xa+.1,i+X,L)
                c.save()
                fill(c,q,col,1-.8*sat(ff*3-2));line(c,[q[0],q[3]],hexmix(col,INK,.55),max(.7,m*.03),1-sat(ff*3-2));c.restore()
                e=[q[3],q[2],(q[2][0],q[2][1]+.42*m),(q[3][0],q[3][1]+.42*m)]
                fill(c,e,tone('6f4a38',w),1-sat(ff*3-2));line(c,e[:2],hexmix(col,'fff3cf',.6),max(1,m*.05),1-sat(ff*3-2))
        if b<=.5:
            a,bb=[(-.28,30),(.28,30),(.28,0),(-.28,0)],None
            fill(c,[v(X,dh(v,0)+.03,Y) for X,Y in a],tone('fff1b8',min(1,w+.12)))
        def rails(Y):
            for X in POSTX:
                if X>=40 or span_fall(X,b)>.03 or (b>.5 and X in (-5,0)):continue
                cc=tone('fffaf0' if X<0 else 'c23a30',w);mm=v.p(Y)
                for hh in (.5,1.05):line(c,[v(X,dh(v,X)+hh,Y),v(X+5,dh(v,X+5)+hh,Y)],INK,max(1.6,mm*.17));line(c,[v(X,dh(v,X)+hh,Y),v(X+5,dh(v,X+5)+hh,Y)],cc,max(1,mm*.11))
                for i in range(3):
                    xx=X+i*1.67;line(c,[v(xx,dh(v,xx),Y),v(xx,dh(v,xx)+1.1,Y)],INK,max(1.5,mm*.15));line(c,[v(xx,dh(v,xx),Y),v(xx,dh(v,xx)+1.1,Y)],cc,max(1,mm*.09))
        side_bridge.rails=rails
        rails(30)
        if b>.5:                                     # the last piece, 2 x 2 m on one post
            x,y=v(0,-.1,0);mm=v.p(0);hh=(dh(v,0))*mm
            c.save();c.translate(x,y);c.rotate(.62*lean);last_square(c,0,-hh,mm,L);c.restore()
    if part in ('all','front'):side_bridge.rails(0)
def last_square(c,x,y,m,L):
    """Top of the 2 x 2 m piece: near edge centre (x,y). Planks still run across."""
    w=L['wood']
    for i in range(6):
        a=-1+i/3;b=a+1/3
        col=plank_col(-1 if a<-.01 else 1,i+3,L);e=.05*sin(i*7)
        poly(c,[(x+a*m*.92,y-.44*m-e*m),(x+b*m*.92,y-.44*m-e*m),(x+b*m,y+e*m),(x+a*m,y+e*m)],col,max(.8,m*.016))
        poly(c,[(x+a*m,y+e*m),(x+b*m,y+e*m),(x+b*m,y+(.13+e)*m),(x+a*m,y+(.13+e)*m)],hexmix(col,INK,.42),max(.8,m*.016))
        for q in (.1,.24):dot(c,x+(a+q)*m,y-.06*m,max(.6,m*.014),INK,.6)
        if m>60:line(c,[(x+(a+.17)*m*.95,y-.40*m),(x+(a+.15)*m,y-.03*m)],INK,m*.008,.35)
    box(c,x-.84*m,y+.12*m,1.68*m,.15*m,tone('5f4236',w),3,max(.8,m*.016))
    fill(c,[(x-.05*m,y-.44*m),(x+.05*m,y-.44*m),(x+.055*m,y),(x-.055*m,y)],tone('fff1b8',min(1,w+.1)))

# ---------------------------------------------------------------- the last piece, close: two plank tongues and one post
TIP={'l':-6.1,'r':6.1}            # metres: tips of the two tongues
def tongue_h(side,X,bendv=0):
    """height of the planks above the water. bendv 0..1 = weight at the tip."""
    d=max(0,abs(X)-abs(TIP[side]))
    return .30+.085*d+.006*d*d-bendv*.34*max(0,1-d/3.4)**1.4
def tongue_y(side,x,bendv=0,stage='ek_bridge_last',Y=1.1):
    """Picture row of the planks at column x for a lying person. Use as floor y."""
    v=VIEW[stage];X=(x-W/2)/v.p(Y);return v(X,tongue_h(side,X,bendv),Y)[1]
def tongue(c,v,side,light,b=0,t=0,hole=None):
    L=LIGHT[light];s=-1 if side=='l' else 1;r=Random(4 if s>0 else 12);w=L['wood']
    far,near=2.3,0.
    for i in range(9):                               # broken posts under it
        X=s*(8.4+i*2.6+.5*sin(i*3));x,y=v(X,-.1,.6);m=v.p(.6)
        if not -200<x<W+200:continue
        h=(tongue_h(side,X,b)+.05)*m
        box(c,x-.17*m,y-h,.34*m,h+4,tone('6b4938',w),3,2);rect(c,x-.13*m,y-h,.07*m,h,'ffe2b0',.25)
        oval(c,x,y+2,.36*m,.07*m,L['glint'],0,.5,False)
    X=TIP[side];i=0
    while abs(X)<17:
        pw=.33;e0=r.uniform(-.25,.16) if i<7 else r.uniform(-.05,.05);e1=r.uniform(-.35,.2) if i<9 else r.uniform(-.05,.05)
        X2=X+s*pw;h0,h1=tongue_h(side,X,b),tongue_h(side,X2,b);wob=.012*sin(t*2.2+i*.7)
        gap=.03 if i>6 else .065
        if not(hole and abs(X-hole)<.45):
            q=[v(X+s*gap,h0+wob,far-e1),v(X2,h1+wob,far-e1),v(X2,h1+wob,near+e0),v(X+s*gap,h0+wob,near+e0)]
            m=v.p(0);col=plank_col(s,i,L)
            if h0<.16:col=hexmix(col,'4a3a30',.34)             # wet wood
            poly(c,q,col,max(1,m*.013))
            poly(c,[q[3],q[2],(q[2][0],q[2][1]+.09*m),(q[3][0],q[3][1]+.09*m)],hexmix(col,INK,.45),max(1,m*.012))
            for z in (.16,.32,.8):
                p0=v(mix(X,X2,.5),mix(h0,h1,.5)+wob,z*far);dot(c,p0[0],p0[1],m*.013,INK,.6)
            line(c,[v(mix(X,X2,.35),h0+wob,far*.9),v(mix(X,X2,.4),h0+wob,far*.15)],INK,max(.7,m*.008),.35)
            if h0<.13:                                # water through the gaps
                x,y=q[3];sm=sin(t*3+i)
                for z in (.15,.5,.85):
                    px,py=v(X,h0+.02,z*far);smoothfill(c,[(px-.09*m,py),(px,py-.03*m),(px+.11*m,py),(px,py+.035*m)],L['glint'],.45+.3*sm)
        X=X2;i+=1
    for z,a in ((0,.35),(2.25,.15)):                # foam along the planks
        pts=[v(TIP[side]+s*q*.6,0,z-.1+.07*sin(q*2+t*2)) for q in range(20)]
        line(c,pts,L['glint'],max(1,v.p(0)*.03),a)
    X0=TIP[side];x,y=v(X0,0,0);m=v.p(0)
    for i in range(4):
        q=(t*.55+i/4)%1;oval(c,x+s*.3*m,y+.1*m,.01,.01,L['glint'],0,0,False) if 0 else None
        c.save();c.translate(x,y+.05*m);c.scale(m*(.5+1.5*q),m*(.08+.22*q));c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgba(*rgb(L['glint']),.4*(1-q));c.set_line_width(2);c.stroke()
POST_TOP=1.45                     # metres above the water
def post_frame(lean=0,fall=0,stage='ek_bridge_last'):
    """(x,y,angle) of the near edge centre of the last piece. Stand or seat Ben there: y-14."""
    v=VIEW[stage];x,y=v(0,-.1,0);h=(POST_TOP+.1)*v.p(0);a=.34*lean+1.2*fall
    return x+h*sin(a),y-h*cos(a)+fall*.5*v.p(0),a
def last_post(c,v,light,lean,fall,t,front=False):
    L=LIGHT[light];w=L['wood'];x,y=v(0,-.1,0);m=v.p(0);a=.34*lean+1.2*fall;h=(POST_TOP+.1)*m
    if fall<1:
        c.save();c.rectangle(0,0,W,y+2);c.clip();c.translate(x,y+fall*.5*m);c.rotate(a)
        pw=.56*m
        box(c,-pw/2,-h+.15*m,pw,h*1.3,tone('83583f',w),4,2.5)
        for i in range(5):line(c,[((i-2)*pw*.2,-h+.2*m),((i-2)*pw*.19+4*sin(i*3),0)],INK,2,.3)
        rect(c,-pw*.44,-h+.15*m,pw*.2,h*1.3,'ffe2b0',.26);rect(c,pw*.2,-h,pw*.29,h*1.3,INK,.2)
        smoothfill(c,[(-pw/2,0),(-pw/2,-h*.34),(-pw*.2,-h*.27),(pw*.1,-h*.37),(pw/2,-h*.25),(pw/2,0)],tone('4b6040',w),.9)
        for q in (.42,.78):box(c,-pw*.57,-h*q,pw*1.14,.12*m,tone('3c3a44',w),3,2)
        for s in (-1,1):line(c,[(s*pw*.3,-h*.52),(s*.78*m,-h+.22*m)],INK,.20*m);line(c,[(s*pw*.3,-h*.52),(s*.78*m,-h+.22*m)],tone('70493a',w),.155*m)
        q=sat(lean*1.3)
        if q:line(c,[(-pw*.4,-h*.16),(-pw*.1,-h*(.16+.06*q)),(pw*.05,-h*(.16-.03*q)),(pw*(.05+.4*q),-h*(.17+.07*q))],INK,7*q)
        last_square(c,0,-h,m,L);c.restore()
    for i in range(4):
        q=(t*.5+i/4)%1;c.save();c.translate(x,y);c.scale(m*(.34+1.1*q),m*(.07+.2*q));c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgba(*rgb(L['glint']),.55*(1-q));c.set_line_width(3);c.stroke()
    for i in range(7):                               # reflection
        yy=y+(.10+.17*i)*m;q=m*(.34+.05*sin(i*2+t*2));smoothfill(c,[(x-q,yy),(x,yy-5),(x+q,yy),(x,yy+6)],tone('5d4034',w),.38-.05*i)

# ---------------------------------------------------------------- looking along the bridge
class Axis:
    """Looks along the bridge. to='red': downstream is on the LEFT. to='white': downstream is on the RIGHT."""
    def __init__(v,to,line=15,end=55,half=10.5,eye=2.6,yv=470,foc=1150):
        v.to,v.line,v.end,v.half,v.eye,v.yv,v.foc=to,line,end,half,eye,yv,foc;v.cam=R.Cam(yv,eye,foc);v.deck=0
    def p(v,z):return v.foc/max(.05,z)
    def __call__(v,X,h,z):m=v.p(z);return W/2+X*m,v.yv+(v.eye-h)*m
VIEW['ek_bridge_red']=Axis('red');VIEW['ek_bridge_white']=Axis('white')
VIEW['ek_bridge_redlow']=Axis('red',line=3.5,eye=.78,yv=760);VIEW['ek_bridge_whitelow']=Axis('white',line=5.7,eye=.78,yv=760)      # ek1: camera at a boy's belt, the king stands against the sky
def town_slope(c,v,light,kind,rows=5):
    """Five rows of houses on the slope behind the far end. Lost rows (from the river up) wear white paint."""
    L=LIGHT[light];yv=v.yv;y0=yv+30
    for j in range(5):
        y=yv-176+j*44;m=12.5+j*2.9;r=Random(j+(7 if kind=='red' else 31))
        col=hexmix(hexmix(L['hills'][1],L['land'][0],j/4.),L['land'][1],j/9)
        f=lambda x:y-34*cos((x-W/2)/620)*(1-.1*j)+8*sin(x*.008+j)
        fill(c,[(-20,y0+60)]+[(x,f(x)) for x in range(-20,W+60,40)]+[(W+40,y0+60)],col)
        line(c,[(x,f(x)) for x in range(-20,W+60,40)],hexmix(col,L['glint'],.25),3,.6)
        x=-40+r.uniform(0,60)
        k=kind if kind=='white' or j<rows else 'paint'
        n=0
        while x<W+80:
            inner=abs(x-W/2)<860-40*j
            if inner and r.random()<.86 or r.random()<.2:house(c,x,f(x)+m*.5,m*5.6,m*r.uniform(6.6,8.2),k,L,j*19+n,lit=L['lit'] if k!='paint' else 0)
            else:tree(c,x,f(x)+m*.4,m*.9,L,j*23+n)
            x+=m*r.uniform(5.9,7.1);n+=1
def along(c,v,light,rows=5):
    L=LIGHT[light];yv=v.yv;sun=L['sun'];red=v.to=='red'
    sky(c,light,yv-130,23 if red else 29,[(380,yv-180,640,230),(1900,yv-170,760,260),(1230,yv-250,360,110)],sun and ((sun[0] if red else W-sun[0]),min(sun[1],130),sun[2]))
    rect(c,0,yv-130,W,140,L['hills'][0])
    ridge(c,yv-215,52,L['hills'][0],41 if red else 43,yv+4);ridge(c,yv-180,36,L['hills'][1],47 if red else 49,yv+4,90,L['trees'])
    town_slope(c,v,light,'red' if red else 'white',rows)
    yb=yv+(v.eye+1.2)*v.p(v.end+1)                    # water line at the far bank
    fill(c,[(0,yb-26),(W,yb-26),(W,yb+4),(0,yb+4)],tone('96805a',min(1,L['wood']+.05)))
    for i in range(26):
        x=i*97+20*sin(i*9);reeds(c,x,yb+2,15,i,L)
    water_fill(c,[(0,yb),(W,yb),(W,H),(0,H)],L,yb,H)
    for i in range(6):rect(c,0,yb+i*i*3,W,6+i*3,L['hills'][2],.30-.045*i)
    if red or kindless(v):
        for i in range(60):
            r=Random(i);x=r.uniform(0,W);y=yb+8+r.random()*260;rect(c,x,y,r.uniform(5,11),r.uniform(5,20),tone('b2493a' if red else 'f5e6c8',L['house']),.20)
def kindless(v):return v.to=='white'
def along_deck(c,v,light):
    L=LIGHT[light];near=v.foc*v.eye/(H+30-v.yv);red=v.to=='red';hw=v.half
    m=v.p(v.end);z=near;i=0;c.save()
    fill(c,[v(-hw,-.5,v.end),v(hw,-.5,v.end),v(hw,-.5,near),v(-hw,-.5,near)],tone('4c3430',L['wood']))
    while z<v.end:
        d=.34 if v.p(z)*v.eye*.34/z>2.4 else .34*3;z2=min(v.end,z+d);white=(z<v.line)==red
        col=plank_col(0,i,L,white);r=Random(i+91)
        q=[v(-hw,0,z2),v(hw,0,z2),v(hw,0,z),v(-hw,0,z)];fill(c,q,col)
        y=q[2][1];th=max(.8,v.p(z)*.018)
        rect(c,q[3][0],y-th*1.6,q[2][0]-q[3][0],th*1.6,hexmix(col,INK,.64),.85)
        rect(c,q[3][0],q[0][1]+1,q[2][0]-q[3][0],th,hexmix(col,'fff6dc',.5),.55)
        if z<22:
            for g in range(5):
                x=r.uniform(-hw,hw);zz=mix(z,z2,r.uniform(.25,.8));a,b=v(x,0,zz),v(x+r.uniform(.5,2.2),0,zz);line(c,[a,b],hexmix(col,INK,.34),max(.7,v.p(z)*.008),.5)
            for g in range(2):
                x=r.uniform(-hw,hw);a,b=v(x,0,z2),v(x,0,z);line(c,[a,b],hexmix(col,INK,.5),max(.8,v.p(z)*.012),.7)
                for s in(-.09,.09):dot(c,v(x+s,0,z)[0],(a[1]+b[1])/2,max(.7,v.p(z)*.012),INK,.6)
            if r.random()<.5:
                x=r.uniform(-hw,hw);px,py=v(x,0,(z+z2)/2);mm=v.p(z)*.13;smoothfill(c,[(px-mm*1.6,py),(px,py-mm*.3),(px+mm*1.7,py),(px,py+mm*.3)],hexmix(col,'9a6a48' if white else 'dfae84',.5),.5)
        z=z2;i+=1
    fill(c,[v(-hw,.01,v.line+.3),v(hw,.01,v.line+.3),v(hw,.01,v.line),v(-hw,.01,v.line)],tone('fff1b8',min(1,L['wood']+.12)))
    halo(c,W/2+(260 if red else -260),v.yv+130,900,190,L['glint'],.26)
    c.restore()
def along_rails(c,v,light,t,flags=True,front=False):
    L=LIGHT[light];red=v.to=='red'
    for s in (-1,1):
        zs=[2+2.2*i for i in range(25) if 2+2.2*i<=v.end]
        for a,b in zip(zs[:-1][::-1],zs[1:][::-1]):
            cc=tone('fffaf0' if (a<v.line)==red else 'c23a30',L['wood'])
            X=s*v.half;m=v.p(a);x,y=v(X,0,a)
            if abs(x-W/2)>1500:continue
            for h,th in((.46,.07),(1.05,.11)):
                p,q=v(X,h,a),v(X,h,b);poly(c,[p,q,(q[0],q[1]+th*v.p(b)),(p[0],p[1]+th*m)],cc,max(.8,m*.012))
            box(c,x-.08*m,y-1.17*m,.16*m,1.2*m,cc,m*.03,max(.8,m*.014));rect(c,x-.06*m,y-1.1*m,.04*m,1.05*m,'ffffff',.35 if L['lit']<1 else .1)
            if flags and zs.index(a)%4==2:flag(c,x,y,m,t,(a<v.line)!=red,zs.index(a)+s)
def along_gate(c,v,light,op=0,z=6.6):
    """Closed wooden gate across the white end, .34 m of air below it. op 0..1 swings both halves away."""
    L=LIGHT[light];m=v.p(z);_,y=v(0,0,z);h=2.3*m;half=5.2*m;w=L['wood'];wood=lambda q:tone(q,max(w,.5))
    for s in(-1,1):
        box(c,W/2+s*half-.17*m,y-2.75*m,.34*m,2.78*m,wood('e9dcc2'),6,4);dot(c,W/2+s*half,y-2.83*m,.2*m,wood('d6a64e'))
        x0=W/2+s*half;L1=half*cos(op*1.45);sk=-.30*half*sin(op*1.45)
        n=13
        for hh in(.50,1.3,2.05):
            a,b=(x0,y-hh*m),(x0-s*L1,y-hh*m+sk*.4);line(c,[a,b],INK,.17*m);line(c,[a,b],wood('b98d62'),.125*m)
        for i in range(n):
            u=(i+.5)/n;x=x0-s*L1*u;dy=sk*.4*u;box(c,x-.085*m*(1-.5*op),y-h+dy-.05*m*sin(pi*u),.17*m*(1-.5*op),h-.34*m,wood(('efe3ca','e2d2b2')[i%2]),5,3)
            rect(c,x-.06*m,y-h+dy,.035*m,h-.4*m,'ffffff',.22)
    for s in(-1,1):                                   # fence wings up to the rails
        for i in range(9):
            x=W/2+s*(half+(.48+i*.52)*m);box(c,x-.13*m,y-2.0*m,.26*m,1.74*m,wood('d9c8a6'),4,3)
        for hh in(.6,1.5):line(c,[(W/2+s*(half+.1*m),y-hh*m),(W/2+s*(half+5*m),y-hh*m)],wood('a67c55'),.1*m)
    if op<.15:
        box(c,W/2-.17*m,y-1.28*m,.34*m,.30*m,tone('e0b45c',max(w,.55)),6,4);c.arc(W/2,y-1.28*m,.11*m,pi,2*pi);c.set_source_rgb(*rgb('4a4450'));c.set_line_width(.05*m);c.stroke()
        dot(c,W/2,y-1.15*m,.03*m,INK);rect(c,W/2-.01*m,y-1.14*m,.02*m,.07*m,INK)

# ---------------------------------------------------------------- Bertram's stand, straight view, foot line y
def stand(c,x,y,m,light,t=0):
    L=LIGHT[light];w=L['wood'];q=lambda a:tone(a,w)
    oval(c,x,y+.05*m,2.5*m,.20*m,INK,0,.3,False)
    for s in(-1,1):
        box(c,x+s*1.85*m-.07*m,y-3.4*m,.14*m,3.4*m,q('f2e3c4'),4,3);dot(c,x+s*1.85*m,y-3.46*m,.11*m,q('e0b45c'))
    rect(c,x-1.8*m,y-3.0*m,3.6*m,2.3*m,q('8a4436'),.92)
    for i in range(9):rect(c,x-1.8*m+i*.42*m,y-3.0*m,.12*m,2.3*m,INK,.13)
    for i in range(3):box(c,x-(2.05-.0*i)*m,y-(.27*(i+1))*m,4.1*m-(i*.0)*m,.27*m,q(('b88a5c','c99a68','d8ac78')[i]),3,2.5)
    for i in range(2):box(c,x+(2.05+.32*i)*m,y-.27*(2-i)*m,.34*m,.27*(2-i)*m,q('b88a5c'),3,2.5)
    box(c,x-.62*m,y-2.35*m,1.24*m,1.1*m,q('c49a3c'),.2*m,3);box(c,x-.5*m,y-2.22*m,1.0*m,.85*m,q('efe0c0'),.14*m,2)
    box(c,x-.66*m,y-1.40*m,1.32*m,.24*m,q('efe0c0'),.1*m,3);box(c,x-.6*m,y-1.18*m,1.2*m,.37*m,q('c49a3c'),4,3)
    n=8
    for i in range(n):
        a=x-2.15*m+i*4.3*m/n;b=a+4.3*m/n;wv=.05*m*sin(t*3+i)
        poly(c,[(x+(a-x)*.3,y-4.05*m),(x+(b-x)*.3,y-4.05*m),(b,y-3.35*m),(a,y-3.35*m)],q('fffaf0' if i%2 else 'dcb964'),2)
        c.move_to(a,y-3.37*m);c.line_to(b,y-3.37*m);c.line_to(b,y-3.15*m);c.curve_to(b,y-2.93*m+wv,a,y-2.93*m+wv,a,y-3.15*m);c.close_path()
        c.set_source_rgb(*rgb(q('fffaf0' if i%2 else 'dcb964')));c.fill_preserve();c.set_source_rgb(*rgb(INK));c.set_line_width(2);c.stroke()

KING=dict(at=(890,588),k=88.5/K.PPM)     # f.on('BERTRAM',**A.KING) on the stand of ek_bridge_whiteend

# ---------------------------------------------------------------- straight from above
ABOVE=134.                        # px per metre in ek_bridge_above
def above(c,light):
    L=LIGHT[light];grad(c,0,0,W,H,L['water'][1],hexmix(L['water'][2],L['water'][1],.45))
    r=Random(3)
    for i in range(60):
        x,y=r.uniform(0,W),r.uniform(0,H);halo(c,x,y,r.uniform(90,300),r.uniform(160,420),L['water'][2] if i%2 else L['water'][0],.10)
def above_live(c,light,t,gap=(560,1840),y=760,half=150,n=90,post=0,bendv=0,k=1.):
    L=LIGHT[light];m=ABOVE*k;r=Random(8);w=L['wood']
    for i in range(15):                              # broad bands of the current, boards that drift along
        x=i*W/14;pts=[(x+34*sin(j*.9+i*2+t*.5)-26*sin(j*.5),j*150-20) for j in range(11)];line(c,pts,L['water'][0] if i%2 else hexmix(L['water'][2],INK,.25),46+22*sin(i*3),.14)
    for i in range(9 if light=='storm' else 0):
        b=r.random();x=W/2+(gap[1]-gap[0])*.5*r.uniform(-1.6,1.6);yy=H+80-((b*(H+200)+t*95)%(H+200));c.save();c.translate(x,yy);c.rotate(i+t*.25);box(c,-.55*m,-.14*m,1.1*m,.28*m,plank_col((-1)**i,i,L),4,2);line(c,[(-.45*m,0),(.4*m,.02*m)],INK,1.5,.4);c.restore()
    for i in range(n):                               # current runs up the picture = downstream
        x=r.uniform(0,W);b=r.random();yy=H+120-((b*(H+240)+t*150)%(H+240));ln=r.uniform(40,170);x+=9*sin(t+i)
        smoothfill(c,[(x,yy),(x+6,yy-ln*.4),(x+2,yy-ln),(x-5,yy-ln*.5)],L['glint'] if i%3 else hexmix(L['water'][2],INK,.2),.36)
    for s,tip in((-1,gap[0]),(1,gap[1])):
        pw=.34*m;X=tip;i=0;q=Random(5+s)
        while -60<X<W+60:
            e0,e1=(q.uniform(-.26,.3)*m if i<6 else q.uniform(-.06,.06)*m for _ in(0,1));x0=X if s>0 else X-pw
            ya,yb=y-half-e0,y+half+e1
            rect(c,x0+16,ya+20,pw-3,yb-ya,'1d2a28',.34)
            col=plank_col(s,i,L)
            if i<4:col=hexmix(col,'4a3a30',.3)
            box(c,x0+2,ya,pw-4,yb-ya,col,4,2.4);rect(c,x0+5,ya+3,pw*.13,yb-ya-6,'fff6dc',.35)
            line(c,[(x0+pw*.55,ya+10),(x0+pw*.5,y),(x0+pw*.6,yb-14)],INK,1.6,.35)
            for z in(-half*.6,half*.6):dot(c,x0+pw*.32,y+z,3.2,INK,.6);dot(c,x0+pw*.68,y+z,3.2,INK,.6)
            X+=s*pw;i+=1
        for j in range(9):                           # foam where the current meets the planks
            x=tip+s*j*.9*m;halo(c,x,y+half+10,70,18+8*sin(t*3+j),L['glint'],.5)
    for i in range(6):                               # stumps of the old posts
        x=gap[0]+(i+.5)*(gap[1]-gap[0])/6;yy=y+(-1)**i*half*1.75
        if abs(x-W/2)<70:continue
        halo(c,x,yy-60,46,90,L['glint'],.30);dot(c,x+5,yy+6,31*k,INK,.35);oval(c,x,yy,26*k,26*k,tone('7b5441',w),3)
        for q2 in(18,10,4):c.arc(x,yy,q2*k,0,2*pi);c.set_source_rgba(*rgb(INK),.4);c.set_line_width(2);c.stroke()
    if post:
        c.save();c.translate(W/2,y);last=.9*m
        for i in range(6):box(c,-last+i*last/3,-last,last/3-2,2*last,plank_col(-1 if i<3 else 1,i+2,L),3,2)
        rect(c,-6,-last,12,2*last,tone('fff1b8',w));c.restore()
def top_person(c,who,x,y,m,d=1,t=0,seed=0,arms=True):
    """A lying townsperson from straight above, head towards d. From the cast: coat, hair, skin, helmet."""
    q=K.CAST[who];h=K.height(who)/K.PPM*m;c.save();c.translate(x,y+.01*h*sin(t*3+seed));c.scale(d,1);c.rotate(.018*sin(t*2.1+seed))
    top,skin,hair,pants=q['top'],q['skin'],q['hair_col'],q.get('pants','514654');lw=max(1.2,h*.011)
    def limb(a,b,wd,col):line(c,[a,b],INK,wd+2*lw);line(c,[a,b],col,wd)
    dot(c,-.02*h,.05*h,.5*h,INK,.20,.13*h)
    for s in(-1,1):
        limb((-.16*h,s*.055*h),(-.47*h,s*.062*h),.078*h,pants);oval(c,-.50*h,s*.065*h,.055*h,.036*h,q.get('shoes','4a3530'),lw)
    if arms:
        for s in(-1,1):limb((.17*h,s*.105*h),(.52*h,s*.055*h+.006*h*sin(t*4+seed)),.062*h,top);oval(c,.56*h,s*.055*h,.036*h,.036*h,skin,lw)
    box(c,-.20*h,-.135*h,.42*h,.27*h,top,.09*h,lw);rect(c,-.16*h,-.01*h,.33*h,.02*h,INK,.18);rect(c,-.15*h,-.115*h,.3*h,.035*h,'ffffff',.25)
    oval(c,.30*h,0,.125*h,.118*h,hair,lw)
    if seed%3!=1:
        dark=who in people('red');oval(c,.295*h,0,.118*h,.114*h,'54464a' if dark else 'f4ebd6',lw);line(c,[(.18*h,0),(.41*h,0)],INK,lw,.5);dot(c,.27*h,-.045*h,.03*h,'ffffff',.5)
    else:
        for i in range(4):line(c,[(.20*h,(i-1.5)*.045*h),(.40*h,(i-1.5)*.05*h)],INK,lw*.7,.35)
    c.restore()
def top_chain(c,t,y,gap,side,m=ABOVE,n=40,skip=0,pull=0):
    """People on their bellies, one behind the other, hands at the boots in front. Returns nothing."""
    cast=people('white' if side=='l' else 'red');s=-1 if side=='l' else 1;x=gap[0] if s<0 else gap[1]
    for i in range(n):
        who=cast[(i*7+skip)%len(cast)];h=K.height(who)/K.PPM*m
        x+=s*.50*h*(1 if i else .6)+(s*.44*h if i else 0)
        if not -200<x<W+200:break
        top_person(c,who,x+pull*m*s+4*sin(t*2.6-i*.6),y+.05*m*sin(i*2.3),m,-s,t,i)

# ---------------------------------------------------------------- under the bridge
VIEW['ek_under']=View(-4,4,3.6,-2.05,640,1180)          # eye 1.55 m above the water
def under(c,light):
    v=VIEW['ek_under'];L=LIGHT[light];valley(c,v,light);night=light=='night'
    rect(c,0,0,W,H,'0d1428' if night else '1c3130',.28)
    r=Random(5)
    ceil=lambda Y:v(0,3.45,Y)[1]
    yb=ceil(30)
    grad(c,0,-10,W,yb+10,tone('3a2822',.72 if not night else .42),tone('6e4a38',.95 if not night else .5))
    X=-22
    while X<14:                                      # planks seen from below, they run away from us (across the bridge)
        a,b=v(X,3.45,30),v(X,3.45,5.2);line(c,[a,b],INK,3,.75)
        if r.random()<.6:
            b2=v(X+.05,3.45,5.2);line(c,[a,b2],L['glint'],2.2,.42 if night else .75)
        X+=.34
    for Y in(28,22,16.5,12,9,7):                     # beams along the bridge
        m=v.p(Y);y=ceil(Y);box(c,-20,y-.06*m,W+40,.34*m,tone('5b3d31',.95 if not night else .5),2,max(1,m*.02));rect(c,-20,y-.03*m,W+40,.05*m,'ffe0b0',.14)
    fill(c,[v(-30,0,30),v(24,0,30),v(24,0,5),v(-30,0,5)],hexmix(L['water'][2],'0d1b22',.55),.62)
    for i in range(20):                              # light strips from the gaps on the water
        Y=8+r.random()*18;X=-16+r.random()*24;m=v.p(Y);x,y=v(X,0,Y);smoothfill(c,[(x-m*.5,y),(x,y-.05*m),(x+m*.6,y),(x,y+.05*m)],L['glint'],.30)
    yy=v(0,0,30)[1];halo(c,1300,yy-20,1000,120,L['glint'],.34)
UPOST=[(X,Y) for Y in(26,20,14.5,10.4) for X in(-20,-15,-10,-5,0,5,10)]+[(-1.15,7.4),(-6.1,7.4)]
def upost(c,v,X,Y,light,t,crack=0,fall=0,d=1):
    L=LIGHT[light];m=v.p(Y);x,y=v(X,-.1,Y);_,yt=v(X,3.3,Y);h=y-yt;near=sat((16-Y)/10);w=(.50+.5*near)*(1 if light!='night' else .6)
    if not -200<x<W+200:return
    c.save();c.rectangle(x-12*m,-50,24*m,y+52);c.clip();c.translate(x,y+.5*h*fall*fall);c.rotate(d*fall*1.3)
    pw=.60*m
    box(c,-pw/2,-h-.1*m,pw,h*1.6,tone('7f5a41',w),3,max(1.5,m*.018))
    for i in range(6):line(c,[((i-2.5)*pw*.16,-h),((i-2.5)*pw*.155+.02*m*sin(i*4),-h*.5),((i-2.5)*pw*.16,0)],INK,max(1,m*.012),.32)
    rect(c,-pw*.46,-h,pw*.17,h*1.5,'ffd99a',.10+.18*near);rect(c,pw*.16,-h,pw*.33,h*1.5,INK,.28)
    for q in(.30,.86):box(c,-pw*.56,-h*q,pw*1.12,.15*m,tone('44434c',w+.1),3,max(1,m*.015));dot(c,0,-h*q+.07*m,.03*m,tone('96939c',w))
    top=-h*.36
    smoothfill(c,[(-pw*.5,6),(-pw*.5,top),(-pw*.22,top+.14*m),(pw*.02,top-.1*m),(pw*.3,top+.1*m),(pw*.5,top-.04*m),(pw*.5,6)],tone('51703f',w),.92)
    for i in range(7):x1=(i-3)*pw*.15;line(c,[(x1,top+.15*m),(x1+.02*m*sin(t+i),top+.34*m+.1*m*sin(i*5))],tone('6f8f4c',w),.03*m)
    if crack>0:                                      # jagged, grows upwards, open wood inside
        q0=Random(int(X*7+Y));N=26;n=max(2,int(N*crack)+1);mid=[]
        for i in range(n):                           # a split along the grain: steep runs, short jumps to the side
            u=i/(N-1);mid.append((pw*(.17*sin(u*4.1+1)+.045*((i*5)%3-1)+q0.uniform(-.03,.03)),-h*(.20+.77*u)))
        wd=lambda i:.045*m*min(1,crack+.25)*sin(pi*min(1,(i+.6)/(n-.4)))**.6+.004*m
        lf=[(a-wd(i)*(.5+.3*(i%2)),b) for i,(a,b) in enumerate(mid)];rt=[(a+wd(i)*(.5+.3*((i+1)%2)),b) for i,(a,b) in enumerate(mid)]
        line(c,[(a+.022*m,b+.01*m) for a,b in rt],'e9b87a',.026*m,.9);fill(c,lf+rt[::-1],'1b1218')
        for i,(a,b) in enumerate(mid[1:-1]):
            if i%4==1:sd=(-1)**(i//4);line(c,[(a,b),(a+sd*.09*m,b-.07*m),(a+sd*.13*m,b-.16*m)],'1b1218',.014*m)
        a,b=mid[-1]
        for i in range(9):
            u=(t*1.7+i/9)%1;c.save();c.translate(a+(i-4)*.05*m*u*3,b-.1*m*u+.9*m*u*u);c.rotate(i+u*5);rect(c,-.03*m,-.009*m,.06*m,.018*m,'e9b87a',1-u);c.restore()
    c.restore()
    for i in range(6):yy=y+(.07+.13*i)*m;q=.33*m*(1+.2*sin(i*2+t*2));smoothfill(c,[(x-q,yy),(x+.1*m*sin(t*2+i),yy-.03*m),(x+q,yy),(x,yy+.04*m)],tone('3c2c26',w),.42-.06*i)
    c.save();c.translate(x,y);c.scale(.5*m,.09*m);c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgba(*rgb(L['glint']),.5);c.set_line_width(max(1,.03*m));c.stroke()
def lantern(c,x,y,m,t,a=1):
    f=1+.05*sin(t*11)+.03*sin(t*17)
    halo(c,x,y,4.4*m*f,3.6*m*f,'ff9f3c',.34*a);halo(c,x,y,1.7*m*f,1.6*m*f,'ffd98a',.55*a)
    line(c,[(x,y-2.25*m),(x,y-.3*m)],INK,.022*m);box(c,x-.13*m,y-.2*m,.26*m,.36*m,'ffd879',.04*m,3)
    smoothfill(c,[(x-.05*m,y+.1*m),(x-.05*m,y),(x,y-.13*m*f),(x+.05*m,y),(x+.05*m,y+.1*m)],'fff8d8')
    for q in(-.15,.11):box(c,x+q*m,y-.2*m,.04*m,.38*m,'4a3a3a',2,1)
    box(c,x-.17*m,y+.15*m,.34*m,.07*m,'4a3a3a',3,2);poly(c,[(x-.18*m,y-.2*m),(x,y-.36*m),(x+.18*m,y-.2*m)],'5a4640',2)
    for i in range(6):smoothfill(c,[(x-.5*m,y+(1.6+i*.16)*m),(x,y+(1.57+i*.16)*m),(x+.5*m,y+(1.6+i*.16)*m),(x,y+(1.64+i*.16)*m)],'ffc46a',(.38-.05*i)*a)
def ledge(c,light):
    """Dry stone ledge of the white bank, at the left: people can stand here."""
    w=LIGHT[light]['wood'];r=Random(4)
    poly(c,[(-20,1130),(620,1130),(720,1182),(760,H+20),(-20,H+20)],tone('6f6f6c',min(1,w+.12)),4)
    for j in range(5):
        for i in range(8):
            x=-40+i*106+(j%2)*50;y=1188+j*48
            if x+100<700+j*12:box(c,x,y,101,44,tone(('8b8880','7b7974','96928a')[(i*3+j)%3],min(1,w+.12)),9,2.5)
    for i in range(40):oval(c,r.uniform(0,600),r.uniform(1136,1176),r.uniform(8,26),5,tone('9a968c',min(1,w+.12)),0,.6,False)
    for i in range(15):dot(c,mix(20,700,i/14),1188,17,tone('52703f',w),.9,8)

# ---------------------------------------------------------------- the mill
VIEW['ek_mill']=View(36,104,.5,2.4,470,1150)
def mill_wheel(c,x,y,r,t,w,speed=.8):
    a0=-t*speed
    for q,wd,col in((1,.15,INK),(1,.11,'7b5137'),(.72,.085,INK),(.72,.055,'8f6243')):c.arc(x,y,r*q,0,2*pi);c.set_source_rgb(*rgb(tone(col,w)));c.set_line_width(r*wd);c.stroke()
    for i in range(12):
        a=a0+i*pi/6;ca,sa=cos(a),sin(a)
        if i%2==0:line(c,[(x,y),(x+r*ca,y+r*sa)],INK,r*.085);line(c,[(x,y),(x+r*ca,y+r*sa)],tone('96694a',w),r*.055)
        px,py=x+r*1.02*ca,y+r*1.02*sa
        q=[(px-sa*r*.02-ca*r*.10,py+ca*r*.02-sa*r*.10),(px+ca*r*.14,py+sa*r*.14),(px+ca*r*.14+sa*r*.10,py+sa*r*.14-ca*r*.10),(px+sa*r*.07-ca*r*.10,py-ca*r*.07-sa*r*.10)]
        poly(c,q,tone('b17c52',w),max(1.5,r*.012))
        if sa<.5 and ca<0 or sa>.6:                 # drips
            for j in range(2):u=(t*1.5+i*.31+j*.5)%1;dot(c,px+ca*r*.1,py+sa*r*.1+r*.6*u,r*.014,'e9f4f2',.8*(1-u))
    dot(c,x,y,r*.14,INK);dot(c,x,y,r*.115,tone('5a5a64',w));dot(c,x,y,r*.05,tone('c9a04e',w))
def mill_far(c,x,y,m,light,t):
    """Small mill of the distant view, x,y = water line"""
    L=LIGHT[light];house(c,x+4.3*m,y,8*m,10.5*m,'white',L,7);rect(c,x+.3*m,y-.9*m,8*m,.9*m,tone('8b8880',L['house']))
    c.save();mill_wheel(c,x-.9*m,y-2.4*m,2.7*m,t,min(1,L['wood']));c.restore()
    for i in range(4):halo(c,x-.9*m+(i-1.5)*m,y+.1*m,1.1*m,.5*m,L['glint'],.5+.2*sin(t*5+i))
def millhouse(c,light):
    v=VIEW['ek_mill'];L=LIGHT[light];valley(c,v,light);w=min(1,L['wood']);f=L['house']
    grad(c,0,800,W,H-800,L['water'][1],L['water'][2])
    for i in range(9):rect(c,0,800+i*9,W,10,L['hills'][2],.25-.025*i)
    # House on a stone foot, right of the wheel; the dry bank in front on the right.
    q=lambda a:tone(a,f)
    rect(c,1080,760,1400,200,q('85817a'));r=Random(2)
    for j in range(5):
        for i in range(17):box(c,1068+i*88-(j%2)*42,762+j*40,85,37,q(('948f86','7f7b74','a19b90')[(i*5+j*2)%3]),8,2)
    rect(c,1100,300,1240,462,q('f4e4c4'));rect(c,2060,300,280,462,INK,.12);rect(c,1100,300,1240,70,INK,.16)
    for x in(1100,1330,1560,1790,2020,2322):box(c,x-12,300,26,462,q('704836'),2,2)
    for y in(300,520,744):box(c,1094,y,1252,24,q('704836'),2,2)
    for a,b in((1330,1560),(1790,2020)):line(c,[(a,744),(b,540)],q('704836'),20);
    poly(c,[(1020,330),(1210,40),(2240,40),(2430,330)],q('7c4a3c'),5)
    for j in range(8):
        for i in range(30):
            y=62+j*34;xx=1000+i*50+(j%2)*25;lx=1210-(y-40)*.655;rx=2240+(y-40)*.655
            if lx<xx-20 and xx+30<rx:c.arc(xx,y,24,0,pi);c.set_source_rgba(*rgb(INK),.35);c.set_line_width(3);c.stroke()
    line(c,[(1016,334),(2434,334)],q('50302c'),16)
    for x,y in((1445,420),(1905,420),(1210,630),(1675,625)):
        box(c,x-52,y-44,104,92,q('704836'),5,3);box(c,x-43,y-36,86,76,'ffd67a' if L['lit'] else q('7fa4ae'),3,2);rect(c,x-3,y-36,6,76,q('704836'));rect(c,x-43,y-2,86,5,q('704836'))
        if L['lit']:halo(c,x,y,130,110,'ffc457',.35)
    box(c,2100,545,160,216,q('7a4030'),5,4);dot(c,2236,660,8,q('e0b45c'))
    poly(c,[(1290,960),(1420,905),(2440,905),(2440,H+20),(1130,H+20)],hexmix(L['land'][0],L['land'][1],.4),0,1,False)
    smoothfill(c,[(1160,1360),(1260,1010),(1420,930),(2500,930),(2500,1060),(1560,1090),(1440,1380)],q('bd9f70'))
    for i in range(70):
        x,y=r.uniform(1240,2390),r.uniform(925,1340);line(c,[(x,y),(x+5,y-14),(x+9,y-22)],hexmix(L['land'][1],L['glint'],r.random()*.4),3,.7)
    for i in range(6):reeds(c,1250-i*17+20*sin(i*5),1010+i*62,105,i,L)
    # inlet channel from the left: boards, post and chute to the wheel
    for x in(90,330,560):box(c,x,700,34,250,q('6b4938'),3,3)
    poly(c,[(-20,742),(690,760),(690,792),(-20,776)],q('a87650'),3)
    for i in range(12):line(c,[(i*60,744+i*1.5),(i*60,775+i*1.5)],INK,2,.4)
def item(c,kind,x,y,r,flat=0,rot=0):
    """helmet or crown. flat 1 = plate."""
    c.save();c.translate(x,y);c.rotate(rot*(1-flat));q=1-flat
    if kind=='helmet':
        if flat>.5:oval(c,0,0,r*1.15,r*.34,'fffaf0',4);oval(c,0,-r*.03,r*.78,r*.19,'efe3cd',3);dot(c,-r*.45,-r*.1,r*.14,'ffffff',.9,r*.05)
        else:
            c.scale(1+.2*flat,q);c.move_to(-r,0);c.curve_to(-r,-r*1.35,r,-r*1.35,r,0);c.close_path();c.set_source_rgb(*rgb('fdf7e8'));c.fill_preserve();c.set_source_rgb(*rgb(INK));c.set_line_width(4);c.stroke()
            box(c,-r*1.12,-r*.12,r*2.24,r*.26,'e8dabb',8,4);line(c,[(0,-r),(0,-r*.1)],'cbb791',4);dot(c,-r*.4,-r*.6,r*.16,'ffffff',.9);line(c,[(-r*.8,r*.12),(-r*.5,r*.55),(r*.2,r*.6)],'8a6244',5)
    else:
        if flat>.5:oval(c,0,0,r*1.15,r*.34,'77777f',4);oval(c,0,-r*.03,r*.8,r*.2,'9a9aa3',3);[poly(c,[(r*1.08*cos(a),r*.3*sin(a)),(r*1.34*cos(a+.16),r*.4*sin(a+.16)),(r*1.08*cos(a+.32),r*.3*sin(a+.32))],'77777f',3) for a in(.4,1.2,2.,2.8)]
        else:
            c.scale(1+.2*flat,q);poly(c,[(-r,r*.35),(-r*1.05,-r*.7),(-r*.5,-r*.1),(-r*.34,-r*.85),(0,-r*.12),(r*.36,-r*.85),(r*.5,-r*.1),(r*1.05,-r*.7),(r,r*.35)],'70717b',4);rect(c,-r*.95,r*.08,r*1.9,r*.16,'94959f')
    c.restore()

# ---------------------------------------------------------------- near plane of the two far views
def mirror(c,light,a=1):
    """Broken reflection of the whole bridge in the side view."""
    v=VIEW['ek_bridge_side'];L=LIGHT[light];w=min(1,L['wood'])
    if a<=0:return
    for i in range(34):
        y=812+i*7.5;u=i/33
        for X in range(-38,39,4):
            x,_=v(X+.8*sin(i*1.9+X),0,0);q=(36-20*u)*(.6+.4*sin(i*2.3+X*.7))
            if q>6:smoothfill(c,[(x-q,y),(x,y-2.6),(x+q,y),(x,y+2.6)],plank_col(X,i,L) if i<12 else tone('6b4938',w),.34*(1-u)*a)
def foreplane(c,key,light):
    L=LIGHT[light];w=min(1,L['wood'])
    if key=='ek_bridge_side':
        v=VIEW[key]
        r=Random(2)
        for i in range(46):                          # long quiet swells towards us
            y=900+i*9.6;x=r.uniform(0,W);q=r.uniform(60,330);smoothfill(c,[(x-q,y),(x,y-4-i*.08),(x+q,y),(x,y+4+i*.08)],L['water'][1] if i%2 else hexmix(L['water'][2],INK,.25),.42)
        land=hexmix(L['land'][1],'1d2e2b',.34)
        smoothfill(c,[(-90,1130),(160,1172),(430,1262),(640,1390),(-90,1420)],land);smoothfill(c,[(2490,1090),(2260,1150),(2050,1260),(1890,1400),(2490,1420)],land)
        for i in range(16):x=20+i*36;reeds(c,x,1180+i*13,118+r.uniform(-20,30),i,L)
        for i in range(16):x=2390-i*30;reeds(c,x,1150+i*16,122+r.uniform(-20,30),i+40,L)
        boat(c,760,1268,86,L)
    if key=='ek_bridge_last':
        r=Random(12)
        for i in range(60):
            u=i/59;y=840+u*u*520;x=r.uniform(0,W);q=r.uniform(60,360)*(.5+u);smoothfill(c,[(x-q,y),(x-q*.2,y-4-7*u),(x+q*.6,y-2),(x+q,y),(x,y+4+8*u)],L['water'][0] if i%3==0 else hexmix(L['water'][2],INK,.28) if i%3==1 else L['water'][1],.30)
        for X,Y,k in((-80,1390,1.),(2390,1420,1.2)):   # broken posts right in front of us
            for j in(0,1):
                x=X+j*190*(1 if X<0 else -1);h=(330-120*j)*k
                box(c,x-62,Y-h,124,h+40,tone('4f372e',w),8,5);poly(c,[(x-62,Y-h),(x-34,Y-h-58),(x-8,Y-h-12),(x+24,Y-h-84),(x+44,Y-h-20),(x+62,Y-h)],tone('c08a5c',w),4);rect(c,x-50,Y-h+8,16,h,'ffe2b0',.22)
                for q in(-20,8,30):line(c,[(x+q,Y-h+20),(x+q+4,Y)],INK,3,.35)
    if key=='ek_bridge_high':
        r=Random(6)
        for i in range(46):                          # fields and trees on the near land
            x=r.uniform(-20,590) if i%3 else r.uniform(2260,2440);y=r.uniform(960,1180)
            if x<500-(y-960)*.5 or x>2260+(y-960)*.6:tree(c,x,y,r.uniform(11,15),L,i)
        land=hexmix(L['land'][0],L['land'][1],.6)
        smoothfill(c,[(-120,1130),(180,1158),(480,1216),(800,1330),(980,1480),(-120,1480)],hexmix(land,INK,.12));smoothfill(c,[(-120,1160),(180,1186),(460,1240),(740,1350),(900,1480),(-120,1480)],land)
        for i in range(150):
            x=r.uniform(0,820);y=1215+x*.13+r.uniform(0,120)
            for d in(-.4,0,.4):line(c,[(x,y),(x+d*16,y-22)],hexmix(land,(L['glint'],'1d2e2b')[i%2],.3),2,.8)
        tree(c,130,1240,62,L,4);tree(c,2330,1420,52,L,5)
def boat(c,x,y,m,L):
    """Empty rowing boat tied to a pole."""
    w=min(1,L['wood']);q=lambda a:tone(a,w)
    for i in range(6):smoothfill(c,[(x-2*m,y+(.12+.1*i)*m),(x,y+(.08+.1*i)*m),(x+2*m,y+(.12+.1*i)*m),(x,y+(.17+.1*i)*m)],INK,.20-.028*i)
    c.move_to(x-2.1*m,y-.62*m);c.curve_to(x-1.3*m,y+.32*m,x+1.3*m,y+.32*m,x+2.1*m,y-.72*m);c.curve_to(x+1.*m,y-.42*m,x-1*m,y-.40*m,x-2.1*m,y-.62*m);c.close_path()
    c.set_source_rgb(*rgb(q('8f5a3c')));c.fill_preserve();c.set_source_rgb(*rgb(INK));c.set_line_width(4);c.stroke()
    c.move_to(x-2.1*m,y-.62*m);c.curve_to(x-1*m,y-.40*m,x+1*m,y-.42*m,x+2.1*m,y-.72*m);c.curve_to(x+1.*m,y-.86*m,x-1*m,y-.82*m,x-2.1*m,y-.62*m);c.set_source_rgb(*rgb(q('57382b')));c.fill_preserve();c.set_source_rgb(*rgb(INK));c.stroke()
    for k in(-.7,.5):box(c,x+k*m,y-.72*m,.32*m,.2*m,q('c08a5c'),3,3)
    line(c,[(x-1.9*m,y-.45*m),(x-.9*m,y-.08*m),(x+.9*m,y-.08*m),(x+1.85*m,y-.5*m)],q('d8a878'),5,.8)
    box(c,x-2.75*m,y-1.5*m,.2*m,1.75*m,q('6b4938'),4,3);line(c,[(x-2.65*m,y-1.1*m),(x-2.4*m,y-.55*m),(x-2.05*m,y-.58*m)],q('e6d3a8'),5)

# ---------------------------------------------------------------- cached pictures
@lru_cache(maxsize=3)
def scene(key,light,rows=5):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(s);v=VIEW.get(key)
    if key=='ek_bridge_above':above(c,light)
    elif key=='ek_under':under(c,light)
    elif key=='ek_mill':millhouse(c,light)
    elif isinstance(v,Axis):along(c,v,light,rows)
    else:valley(c,v,light,rows);foreplane(c,key,light)
    s.flush();return s
@lru_cache(maxsize=3)
def overlay(key,light):
    """Wood that never moves, on a clear sheet above the water."""
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(s);v=VIEW[key]
    if key in('ek_bridge','ek_bridge_low'):deck(c,v,light)
    elif key=='ek_bridge_redend':deck(c,v,light,-40,40)
    elif key=='ek_bridge_whiteend':deck(c,v,light,-40,40)
    elif isinstance(v,Axis):along_deck(c,v,light)
    elif key in('ek_bridge_side','ek_bridge_high'):
        if key=='ek_bridge_side':mirror(c,light)
        side_bridge(c,v,light,0,0,'back')
    s.flush();return s
def blit(c,s):c.set_source_surface(s);c.paint()

def tokens(stage):
    base,*rest=stage.split('+');key,_,tod=base.partition(':')
    return key,([tod] if tod else [])+rest
def light_of(stage,lid=''):
    key,tk=tokens(stage)
    for q in tk:
        if q in LIGHT:return q
        if q=='day':return 'sun'
        if q=='dusk':return 'honey'
    return BYCHAPTER.get(int(lid[1:3]),'sun') if lid[:1]=='c' and lid[1:3].isdigit() else 'sun'

def register(key,stand_,frames,floor=None,y=1100):
    v=VIEW.get(key);cam=v.cam if v else R.Cam(-1400,(1100+1400)/ABOVE,1200)
    p=points[key]=dict(center=(1200,y),hero=(1000,y),left=(760,y),right=(1640,y));p.update(stand_)
    f=views[key]=dict(wide=(1200,675,2400),medium=(1200,800,1500),close=(1200,820,860),low=(1200,1000,1200));f.update(frames)
    chairs[key]={};floor=floor or [(0,660),(2400,660),(2400,1350),(0,1350)]
    R.register(key,cam,{k:cam.world(*q) for k,q in p.items()},[[cam.world(*q) for q in floor]],[],{},framings=f,z_main=cam.yz(y))
    R.ENGINE_SETS.add(key);R.MODULE[key]=__file__
    @S.stage(key,native=True,info='Enemy King '+key[3:])
    def draw(L,o):
        tk=[q for q in(o['tod'],o['variant']) if q];li=light_of(key+''.join('+'+q for q in reversed(tk) if q in LIGHT or q=='dusk'))
        c=L.ctx['far'];blit(c,scene(key,li))
        if key in VIEW and key not in('ek_bridge_last','ek_under','ek_mill'):blit(c,overlay(key,li))
    sets[key]=draw

register('ek_bridge',dict(line=(1200,1100),red=(1640,1100),white=(760,1100),far=(1200,760),far_red=(1700,760),far_white=(700,760),red_out=(2250,1100),white_out=(150,1100)),
    dict(line=(1200,800,1300),shoes=(1200,1050,760),red=(1700,780,1300),white=(780,720,1560),river=(1300,480,1500)))
register('ek_bridge_low',dict(line=(1200,1150),far=(1200,930)),dict(medium=(1200,820,1700),close=(1200,980,900),low=(1200,930,1300)),
    [(0,860),(2400,860),(2400,1350),(0,1350)],1150)
register('ek_bridge_redend',dict(heels=(1410,1000),front=(1000,1000),water=(1850,1180),bank=(1740,800),right=(1300,1100)),
    dict(medium=(1300,800,1500),close=(1400,790,900),water=(1760,900,1120),low=(1380,980,1050)),[(0,660),(1290,660),(1560,1350),(0,1350)],1000)
register('ek_bridge_whiteend',dict(king=(890,588),heels=(990,1000),front=(1400,1000),water=(760,1120),left=(1100,1100)),
    dict(medium=(1100,760,1500),stand=(890,520,980),close=(890,500,640),low=(1000,980,1050)),[(1110,660),(2400,660),(2400,1350),(840,1350)],1000)
for q,a in(('red','far'),('white','far')):
    register('ek_bridge_'+q,dict(line=(1200,669),far=(1200,545),mid=(1200,740),gate=(1200,923),slide=(1200,930),near=(1200,1180),hero=(1200,1180)),
        dict(medium=(1200,720,1500),close=(1200,800,860),line=(1200,610,900),town=(1200,420,1300),gate=(1200,760,1500),low=(1200,960,1150)),[(0,520),(2400,520),(2400,1350),(0,1350)])
for q in('red','white'):
    register('ek_bridge_'+q+'low',dict(line=(1200,820),far=(1200,777),mid=(1200,900),near=(1200,1150),hero=(1200,1150)),
        dict(medium=(1200,800,1500),close=(1200,760,900),low=(1200,820,1200)),[(0,790),(2400,790),(2400,1350),(0,1350)],1150)
register('ek_bridge_side',dict(line=(1200,690),center=(1200,690),hero=(1200,690),left=(900,697),right=(1500,697),white_bank=(160,700),red_bank=(2240,700)),
    dict(medium=(1200,660,1400),close=(1200,690,640),white=(620,660,1240),red=(1780,660,1240),posts=(1200,780,900),low=(1200,800,1500)),[(0,620),(2400,620),(2400,720),(0,720)],690)
register('ek_bridge_high',dict(line=(1446,805),center=(1446,805),hero=(1446,805),left=(1100,812),right=(1700,812),hill=(520,1290)),
    dict(medium=(1400,760,1700),close=(1446,800,900),town_white=(500,520,1000),town_red=(2000,520,800),low=(1200,900,1600)),[(0,640),(2400,640),(2400,1350),(0,1350)],805)
register('ek_bridge_last',dict(center=(1200,735),post=(1200,735),hero=(1200,735),red_tip=(2075,821),white_tip=(325,821),right=(2075,821),left=(325,821),water=(1200,1060)),
    dict(medium=(1200,760,1700),close=(1200,640,700),post=(1200,690,960),red=(1830,715,1140),white=(570,715,1140),low=(1200,880,1500),mill=(1420,470,900)),[(0,780),(2400,780),(2400,960),(0,960)],875)
register('ek_bridge_above',dict(center=(1200,760),hero=(1200,760),left=(560,760),right=(1840,760)),
    dict(medium=(1200,760,1500),close=(1200,760,800),red=(1850,760,1100),white=(550,760,1100)),[(0,500),(2400,500),(2400,1000),(0,1000)],760)
register('ek_under',dict(ledge=(330,1165),hero=(330,1165),left=(190,1165),center=(520,1165),right=(560,1165)),
    dict(medium=(1000,760,1700),close=(560,560,760),crack=(520,520,600),post=(640,620,1100),ledge=(420,900,1000),low=(1200,960,1700)),[(0,1135),(620,1135),(740,1350),(0,1350)],1165)
register('ek_mill',dict(hero=(1620,1150),center=(1620,1150),left=(1450,1180),right=(1950,1150),door=(2180,945)),
    dict(medium=(1150,720,1700),close=(900,790,800),wheel=(900,640,1150),out=(1180,980,760),inlet=(430,760,860),low=(1100,960,1300)),[(1400,960),(2400,960),(2400,1350),(1300,1350)],1150)

# ---------------------------------------------------------------- live layer
def live(f,t=None,**o):
    """Options per key: PLACES_A.md. Call once (the kit does it after the paint function)."""
    s=getattr(f,'s',f);key,tk=tokens(s.stage)
    if key not in sets:return
    lid=getattr(getattr(s,'shot',None),'line',{}).get('id','');lt=o.get('light') or light_of(s.stage,lid)
    t=s.u if t is None else t;t=t+o.get('clock',0);L=LIGHT[lt];v=VIEW.get(key);rows=int(o.get('rows',rows_of(lid)))
    crowd=o.get('crowd','both' if 'match' in tk else False);crowd='both' if crowd is True else crowd;mood=o.get('mood','idle')
    sides=[q for q in('white','red') if crowd in(q,'both')]
    fog=o.get('mist',L['mist']);wet=o.get('rain',L.get('rain',0));b=sat(o.get('broken',1 if 'broken' in tk or 'last' in tk else 0))
    ro=o.get('rollers');flags=o.get('flags',True)
    def put(z,fn,*a,**k):
        def go(c):c.save();fn(c,*a,**k);c.restore()
        s.put(z,go)
    put(0,lambda c:blit(c,scene(key,lt,rows)))
    down=not isinstance(v,Axis) and v is not None
    if down and key!='ek_mill':
        def water(c):
            river_path(c,v);c.clip();y0=v(0,0,700)[1]
            ripples(c,v,lt,t,o.get('ripples',170),3 if lt!='storm' else 6);glitter(c,v,lt,t,y0,H if key not in('ek_bridge',) else 640)
        put(1,water)
        if key not in('ek_under',):
            Y=150;x,y=v(bend(Y)+37,0,Y);m=v.p(Y)
            put(2,mill_far,x,y,m,lt,t)
    if isinstance(v,Axis):
        def water(c):
            L=LIGHT[lt];r=Random(12);yb=v.yv+3.8*v.p(v.end+1);sg=-1 if v.to=='red' else 1      # downstream: left when we look to the red side
            for i in range(150):
                u=r.random()**1.5;y=yb+5+u*(H-yb);w=(22+150*u)*r.uniform(.5,1.1);x=(r.uniform(0,W+400)+sg*t*(22+150*u))%(W+400)-200
                smoothfill(c,[(x-w/2,y),(x,y-1.2-4*u),(x+w/2,y),(x,y+1+3*u)],L['glint'] if i%3 else hexmix(L['water'][2],INK,.2),.46)
        put(1,water)
    if fog:put(3,mist,t,fog*.8,v.yv-50 if v else 200,(v.yv+150) if v else 500,'f1f5f6' if lt!='night' else 'a9b8e6')
    if key=='ek_bridge_side' or key=='ek_bridge_high':
        lean=sat(o.get('lean',0));dd=lambda X:dh(v,X)
        if b>0:
            if key=='ek_bridge_side':put(3.5,mirror,lt,1-b*1.7)
            put(4,lambda c:side_bridge(c,v,lt,b,lean,'back',t))
            put(5,lambda c:flotsam(c,v,t,lt,int(26*b),3,66,140))
        else:put(4,lambda c:blit(c,overlay(key,lt)))
        rails=lambda c:side_bridge(c,v,lt,b,lean,'front',t) if b else (setattr(side_bridge,'rails',None),)and frontrail(c,v,lt)
        far=29
        for q in sides:
            sg=-1 if q=='white' else 1;lim=34.5 if ro is not None and q=='white' else 28 if b>.02 or ro is not None else 2.5
            a,bb=sorted((sg*lim,sg*38.5))
            for j,Y in enumerate((27,19,11,3)):crowd_rows(s,v,[(a+.6*j,bb,Y,1.5+.15*j)],q,t,mood,dd,skip=j*11,z=560+j*6 if key=='ek_bridge_side' else None)
            a,bb=sorted((sg*44,sg*62))
            crowd_rows(s,v,[(a,bb,9,1.7),(a+1,bb,4,1.7)],q,t,mood,lambda X:1.0+.15*(abs(X)-41),skip=23,z=592)
        if ro is not None:
            u=sat(ro);sk=sat(o.get('sink',0))
            def rollers(c):
                for j in range(8):
                    Y=(22,6)[j%2];X=-37+u*25-(3-j//2)*5.6+1.4*(j%2);f=ease(max(0,(b-(X+27)/50*.72)/.5)) if X>-28.5 and b else 0;q=max(sk,f);x,y=v(X,dd(X)-q*(dd(X)+.1),Y);m=v.p(Y)
                    if X<-46:continue
                    steamroller(c,x,y,m,t,1,u*25,q*(.42+.08*(j%3)),q*.13*(-1)**(j//2),True,1,lt,j)
                    if q>.8:
                        al=(q-.8)/.2
                        for i in range(7):xx=x+(i-3)*.75*m;smoothfill(c,[(xx-.8*m,y+.10*m),(xx,y-.16*m+.05*m*sin(t*2+i)),(xx+.8*m,y+.10*m),(xx,y+.34*m)],hexmix(L['water'][2],'6b4a2e',.5),.8*al)
                        for i in range(2):k=(t*.45+i/2+j*.2)%1;c.save();c.translate(x,y+.1*m);c.scale(m*(1.7+1.4*k),m*(.2+.25*k));c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgba(*rgb(L['glint']),.5*al*(1-k));c.set_line_width(2);c.stroke()
            put(600,rollers)
        put(602 if key=='ek_bridge_side' else 818,rails)
        if flags:
            def fl(c):
                for X in(-38,-30,-22,-14,-6,6,14,22,30,38):
                    if span_fall(5*round(X/5),b) or span_fall(5*round(X/5)-5,b):continue
                    x,y=v(X,dd(X),0);flag(c,x,y,v.p(0)*1.15,t,X>0,X)
            put(604 if key=='ek_bridge_side' else 820,fl)
        if 0<b<1:
            def spray(c):
                for X in POSTX:
                    q=(b-(X+25)/50*.72)/.28
                    if abs(X)<=25 and X and 0<q<1.6:x,y=v(X,0,0);splash(c,x,y,v.p(0)*2,q/1.6,'f2e8d2' if lt=='storm' else 'f4f8f4',X)
            put(606,spray)
    elif key in('ek_bridge','ek_bridge_low','ek_bridge_redend','ek_bridge_whiteend'):
        put(4,lambda c:blit(c,overlay(key,lt)))
        if key=='ek_bridge' and b>0:put(5,middle_gone,v,lt,b,t)
        put(6,rail_paint,v,lt)
        if flags:
            def fl(c):
                for X in(-35,-29,-23,-17,-11,-7,-3,3,7,11,17,23,29,35):
                    x,y=v(X,v.deck,30)
                    if -200<x<W+200:flag(c,x,y,v.p(30),t,X>0,X)
            put(7,fl)
        for q in sides:
            sg=-1 if q=='white' else 1
            if key=='ek_bridge':R_=[(2.6,15,28.6,1.0),(2.9,13,26.8,1.05),(3.3,11,24.8,1.15)]
            elif key=='ek_bridge_low':R_=[(.8,14,29,1.),(1.1,11,28.,1.1)]
            else:R_=[(1.5,16,28.6,1.0),(1.9,13,26.8,1.1)]
            base=0 if key in('ek_bridge','ek_bridge_low') else v.X0
            if key=='ek_bridge_whiteend' and q=='red' and crowd!='red':continue
            if key.endswith('end') and (q=='white')!=(key=='ek_bridge_whiteend'):sg=-1 if key=='ek_bridge_redend' else 1;R_=[(6.4,16,28.4,1.05),(5.9,15,26.9,1.1)]
            elif key.endswith('end'):R_=[(sg*q0*-1,sg*q1*-1,Y,st) for q0,q1,Y,st in[(1.5,5.4 if key=='ek_bridge_redend' else 12,28.4,1.),(2.4,5.2 if key=='ek_bridge_redend' else 12,26.9,1.05)]];sg=1;R_=[tuple([min(a,bb),max(a,bb),Y,st]) for a,bb,Y,st in R_]
            if ro is not None and q=='white':R_=[(2.6,15,29.2,1.)]
            for j,(a,bb,Y,st) in enumerate(R_):
                a,bb=sorted((base+sg*a,base+sg*bb));crowd_rows(s,v,[(a,bb,Y,st)],q,t,o.get('mood_'+q,mood),skip=j*13+(4 if q=='red' else 0),look=W/2)
        if ro is not None and key=='ek_bridge':
            u=sat(ro)
            for j in range(8):
                Y=(27.4,25.6,23.6,21.4)[j%4];X=-11.5+u*o.get('roll_m',6)-(j//4)*5+1.0*(j%4);x,y=v(X,v.deck,Y)
                put(y-2,steamroller,x,y,v.p(Y),t,1,u*6,0,.008*sin(t*23+j),True,1,lt,j)
        if key=='ek_bridge_redend':put(8,steps,v,lt,1,t)
        if key=='ek_bridge_whiteend':
            put(8,steps,v,lt,-1,t)
            if o.get('stand',True):
                Y=27.;x,y=v(-41.9,v.deck,Y);put(y-.81*v.p(Y)-2,stand,x,y,v.p(Y),lt,t)
        w=o.get('wade')
        if w:                                         # (x,y water line,px per m): water in front of someone standing in the river
            x,y,m=w
            def wet_(c):
                sg=1 if v.X0>0 else -1;near=max(v.near(H+40),v.Y0+.3);a,b2=v(sg*40.03,v.deck,30),v(sg*40.03,v.deck,near);E=W if sg>0 else 0
                if v.wide:c.new_path();[c.line_to(*q) for q in((a[0],0),a,b2,(E,H+60),(E,0))];c.close_path();c.clip()
                wade(c,x,y,m,lt,t)
            put(o.get('wade_z',1500),wet_)
        sp=o.get('splash')
        if sp:put(sp[1]+90,splash,sp[0],sp[1],o.get('splash_m',230),sp[2],'f4f8f4')
    elif isinstance(v,Axis):
        put(4,lambda c:blit(c,overlay(key,lt)));put(5,along_rails,v,lt,t,flags)
        put(6,far_gate,v,lt,t)
        own='white' if v.to=='red' else 'red';opp='red' if v.to=='red' else 'white'
        for q in sides:
            zs=(50,45,40,34) if q==opp else (11.6,10.2)
            for j,z in enumerate(zs):
                m=v.p(z);items=[];n=j*17;X=-8.6
                while X<8.8:
                    if q==opp and abs(X)>1.2+.4*j or q==own and abs(X)>3.6:items.append((*v(X+.2*sin(n),0,z),n))
                    X+=1.25 if q==opp else 1.15;n+=1
                def row(c,items=items,m=m,q=q):
                    cast=people(q)
                    for x,y,n in items:
                        e=MOODS[mood if mood in MOODS else 'idle'];e=e[n%len(e)]
                        put_sprite(c,x,y,cast[(n*7)%len(cast)],t,1 if x<W/2 else -1,'idle',m,'back' if q==own else 'front',e if q==opp else '',mood in('cheer','shout') and n%3!=1,n,.1 if mood=='cheer' else 0,mood=='frozen')
                put(v(0,0,z)[1]-1,row)
        if v.to=='white' and o.get('stand',True):
            x,y=v(0,0,53);put(y-2,stand,x,y,v.p(53)*1.45,lt,t)
        g=o.get('gate',0 if 'gate' in tk else None)
        if g is not None:put(v(0,0,6.6)[1],along_gate,v,lt,sat(g))
    elif key=='ek_bridge_last':
        bl,br=(o.get('bend_l',o.get('bend',0)),o.get('bend_r',o.get('bend',0)));lean,fall=sat(o.get('lean',0)),sat(o.get('fall',0))
        put(5,flotsam,v,t,lt,o.get('boards',14))
        if flags:put(6,stumps,v,lt,t)
        for q in sides:                               # both towns stand on what is left of their ends, far behind
            sg=-1 if q=='white' else 1;a,bb=sorted((sg*8.6,sg*24));crowd_rows(s,v,[(a,bb,17,1.1),(a+.4,bb,13,1.15)],q,t,mood,lambda X:1.25,skip=5,z=700);put(690,bank_end,v,lt,sg)
        if 'l' in o.get('tongues','lr'):put(760,tongue,v,'l',lt,bl,t)
        if 'r' in o.get('tongues','lr'):put(760,tongue,v,'r',lt,br,t,o.get('hole'))
        if o.get('post',True):put(o.get('post_z',700),last_post,v,lt,lean,fall,t)
        if 0<fall<=1:x,y=v(1.6,0,0);put(1100,splash,x,y,190,sat(fall),'f2e8d2')
        if ro is not None:
            for j in range(3):x,y=v(-9.6-j*3.4,0,6+j*2);put(705+j,steamroller,x,y,v.p(6+j*2),t,1,0,.55+.12*j+.1*sat(ro),(.16,-.1,.08)[j],True,.5,lt,j)
    elif key=='ek_bridge_above':
        g=o.get('gap',(560,1840));y=o.get('y',760);ppm=o.get('ppm',ABOVE);half=o.get('half',150*ppm/ABOVE)
        put(1,above_live,lt,t,g,y,half,90,o.get('post',0),0,ppm/ABOVE)
        for q in('l','r'):
            ch=o.get('chain',False)
            if ch and ch in(True,'both','white' if q=='l' else 'red'):put(y-1,top_chain,t,y,g,q,ppm,60,o.get('skip',0),o.get('pull',0))
    elif key=='ek_under':
        cr=sat(o.get('crack',0))
        if b:
            def hole(c):                              # the deck above opens from the left to the right
                xr=-16+b*24;n=14;r=Random(3);A_=[v(-20,3.45,30)]+[v(xr+r.uniform(-.7,.5),3.45,mix(30,5.3,(i/n)**.45)) for i in range(n+1)]+[v(-20,3.45,5.3)]
                c.new_path()
                for q in A_:c.line_to(*q)
                c.close_path();c.clip();grad(c,0,-20,W,v(0,3.45,30)[1]+20,'6b7486' if lt=='storm' else L['hills'][0],'f0d9ac' if lt=='storm' else L['glint'])
            put(9,hole);put(9.5,lambda c:halo(c,W*(.05+.5*b),760,760,300,L['glint'],.38*b))
        for i,(X,Y) in enumerate(UPOST):
            last=i==len(UPOST)-1;fa=ease((b*1.35-(UPOST[i][0]+20)/30*.95)/.4) if b and not(X==0) else 0
            put(10+v(0,0,Y)[1]*.2,upost,v,X,Y,lt,t,cr if last else max(0,cr*1.5-.7) if i==len(UPOST)-2 else 0,fa,1)
        put(1000,ledge,lt)
        la=o.get('lantern',1 if lt=='night' else .0)
        if la:put(2360,lantern,*o.get('lantern_at',(760,560)),130,t,la)
        if b or o.get('dust'):
            put(900,lambda c:[halo(c,(i*337)%W,90+((t*(150+i*9)+i*83)%760),90,120,'c9a67c',.30*max(b,o.get('dust',0))) for i in range(22)])
    elif key=='ek_mill':mill_live(put,lt,t,o)
    if wet:put(9,rain,t,wet,(v.yv+200 if v else 200,H),230,'rings');put(2400,rain,t,wet)
    if fog>.3 and v:put(2300,mist,t+40,fog*.30,v.yv+150,v.yv+420,'f1f5f6',4)
    g=o.get('grade',1)
    if g and L['mult']:
        col=[mix(1,q,g) for q in rgb(L['mult'])]
        def mul(c):c.set_operator(cairo.OPERATOR_MULTIPLY);c.set_source_rgb(*col);c.paint();c.set_operator(cairo.OPERATOR_OVER)
        put(2350,mul)
        if lt=='night':put(2351,lambda c:halo(c,L['sun'][0],L['sun'][1]+60,900,620,'b9c8ff',.16))
def frontrail(c,v,lt):
    L=LIGHT[lt];w=L['wood'];m=v.p(0)
    for X in POSTX:
        if X>=40:break
        cc=tone('fffaf0' if X<0 else 'c23a30',w)
        for hh in(.5,1.05):
            for col,k in((INK,.17),(cc,.11)):line(c,[v(X,dh(v,X)+hh,0),v(X+5,dh(v,X+5)+hh,0)],col,max(1,m*k))
        for i in range(3):
            xx=X+i*1.67
            for col,k in((INK,.15),(cc,.09)):line(c,[v(xx,dh(v,xx),0),v(xx,dh(v,xx)+1.1,0)],col,max(1,m*k))
def rows_of(lid):
    """Red rows still red at this line."""
    if not lid:return 5
    a=lid[:3];n=int(''.join(q for q in lid[5:] if q.isdigit()) or 0)
    if a<'c03':return 5
    if a=='c03':return 5 if lid in('c03_n1','c03_n2') else 4 if lid in('c03_n3','c03_n4','c03_b1','c03_t1') else 2 if lid in ('c03_n9',) else 3
    if a=='c04':return 2 if lid not in('c04_n6',) else 1
    return 1 if a in('c05','c06','c07') else 5
def far_gate(c,v,lt,t):
    """Two carved posts with a banner at the far end, colour of that town."""
    L=LIGHT[lt];red=v.to=='red';z=v.end-.3;m=v.p(z);w=L['wood'];cc=tone('b8352c' if red else 'fbf3e0',w);_,y=v(0,0,z)
    for s in(-1,1):
        x=W/2+s*6.2*m;box(c,x-.3*m,y-5*m,.6*m,5*m,cc,3,2);dot(c,x,y-5.2*m,.42*m,tone('e0b45c',w));flag(c,x,y-5*m,m*.9,t,red,s*3)
    poly(c,[(W/2-5.9*m,y-4.7*m),(W/2+5.9*m,y-4.7*m),(W/2+5.9*m,y-3.6*m),(W/2,y-3.3*m+.1*m*sin(t*2)),(W/2-5.9*m,y-3.6*m)],cc,2)
def steps(c,v,lt,s,t):
    """Shallow water, stones and the plank steps from the end of the bridge to the bank."""
    L=LIGHT[lt];w=L['wood'];r=Random(6)
    for i in range(16):
        Y=r.uniform(17.4,27);X=s*(40.6+r.uniform(.2,3.4));m=v.p(Y);x,y=v(X,0,Y);q=m*r.uniform(.12,.34)
        smoothfill(c,[(x-q,y),(x-q*.6,y-q*.55),(x+q*.3,y-q*.62),(x+q,y),(x,y+q*.14)],tone(('8f8b80','7a7a74','a39c8c')[i%3],min(1,w+.1)));smoothfill(c,[(x-q*1.3,y+2),(x,y-3),(x+q*1.3,y+2),(x,y+6)],L['glint'],.4)
    for i in range(5 if s>0 else 0):
        a=s*(40.05+i*.62);h=v.deck-.02-.06*i;p=[v(a,h,29.6),v(a+s*.58,h,29.6),v(a+s*.58,h,27.9),v(a,h,27.9)];m=v.p(28)
        poly(c,p,plank_col(s,i,L),2);poly(c,[p[3],p[2],(p[2][0],p[2][1]+.13*m),(p[3][0],p[3][1]+.13*m)],tone('5f4236',w),2)
        if i%2:x,y=p[3];box(c,x-.05*m,y+.1*m,.12*m,1.1*m,tone('6b4938',w),2,1.5)
    (x0,y0),(x1,y1)=v(s*40,v.deck,30),v(s*40,v.deck,max(v.near(H+40),v.Y0+.3))      # raw end of the last plank with its thickness
    fill(c,[(x0,y0),(x1,y1),(x1+s*26,y1+10),(x0+s*3,y0+6)],tone('5a3d33',w));line(c,[(x0,y0),(x1,y1)],hexmix(plank_col(s,1,L),'fff6dc',.5),4,.8)
    for i in range(7):
        q=i/7;x,y=mix(x0,x1,q**1.6),mix(y0,y1,q**1.6);m=mix(70,300,q**1.6);halo(c,x+s*.5*m,y+.3*m,.8*m,.2*m,INK,.25)
def wade(c,x,y,m,lt,t):
    """Water line in front of somebody who stands in the river: covers everything below y."""
    L=LIGHT[lt]
    g=cairo.LinearGradient(0,y-4,0,y+1.0*m);q=rgb(hexmix(L['water'][1],L['water'][2],.55));g.add_color_stop_rgba(0,*q,.86);g.add_color_stop_rgba(.7,*q,.95);g.add_color_stop_rgba(1,*q,0)
    c.push_group();c.rectangle(x-1.0*m,y,2.0*m,1.5*m);c.set_source_rgb(*rgb(hexmix(L['water'][1],L['water'][2],.6)));c.fill()
    for i in range(16):
        yy=y+.07*m+i*.09*m;q=m*(.25+.2*sin(i*2.3));xx=x+.35*m*sin(i*4.1)+.05*m*sin(t*2+i);smoothfill(c,[(xx-q,yy),(xx,yy-.02*m),(xx+q,yy),(xx,yy+.02*m)],L['glint'] if i%3==0 else 'c23a30' if i%3==1 and i<9 else L['water'][1],.34)
    group=c.pop_group();fade=cairo.RadialGradient(0,0,.45,0,0,1);fade.add_color_stop_rgba(0,0,0,0,1);fade.add_color_stop_rgba(1,0,0,0,0)
    fade.set_matrix(cairo.Matrix(1/(1.0*m),0,0,1/(1.45*m),-x/(1.0*m),-y/(1.45*m)));c.set_source(group);c.mask(fade)
    for i in range(3):
        u=(t*.7+i/3)%1;c.save();c.translate(x,y+.02*m);c.scale(m*(.35+.9*u),m*(.06+.16*u));c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgba(*rgb(L['glint']),.75*(1-u));c.set_line_width(4);c.stroke()
def middle_gone(c,v,lt,b,t):
    """The deck around the line breaks away in the view from the planks."""
    w=ease(b)*4.6
    if w<=.05:return
    L=LIGHT[lt];near=max(v.near(H+40),v.Y0+.3);r=Random(3);n=18
    left=[v(-w+r.uniform(-.2,.2)*min(1,w),v.deck,mix(30,near,(i/n)**.5)) for i in range(n+1)];right=[v(w+r.uniform(-.2,.2)*min(1,w),v.deck,mix(30,near,(i/n)**.5)) for i in range(n+1)]
    c.save();c.new_path()
    for p in left+right[::-1]:c.line_to(*p)
    c.close_path();c.clip();water_fill(c,[(0,600),(W,600),(W,H),(0,H)],L,560,H);ripples(c,v,lt,t,120,6);c.restore()
    for side in(left,right):line(c,side,tone('e9b87a',L['wood']),5);line(c,[(x,y+8) for x,y in side],tone('4a3029',L['wood']),9)
def stumps(c,v,lt,t):
    L=LIGHT[lt];w=L['wood'];r=Random(21)
    for i in range(11):
        X=(-1)**i*(1.6+i*.95);Y=6+r.random()*13;m=v.p(Y);x,y=v(X,0,Y);h=r.uniform(.25,.8)*m
        box(c,x-.17*m,y-h,.34*m,h+2,tone('6b4938',w),2,2);poly(c,[(x-.17*m,y-h),(x-.1*m,y-h-.14*m),(x,y-h-.02*m),(x+.09*m,y-h-.2*m),(x+.17*m,y-h)],tone('d9a46c',w),2)
        smoothfill(c,[(x-.4*m,y),(x,y-.05*m),(x+.4*m,y),(x,y+.07*m)],L['glint'],.6)
def bank_end(c,v,lt,s):
    """The end of the bridge that still stands, behind the tongues."""
    L=LIGHT[lt];w=L['wood'];a=8.1
    for i in range(8):
        X=s*(a+.4+i*2.5);x,y=v(X,-.1,12);m=v.p(12);box(c,x-.2*m,y-1.3*m,.4*m,1.35*m,tone('6b4938',w),2,2)
    X=a;i=0;r=Random(5)
    while X<27:
        e=r.uniform(-.5,.3) if i<6 else 0;q=[v(s*X,1.25,19+e),v(s*(X+.5),1.25,19+e),v(s*(X+.5),1.25,12+e*.5),v(s*X,1.25,12+e*.5)];col=plank_col(s,i,L);m=v.p(12)
        fill(c,q,col);line(c,[q[0],q[3]],INK,1.5,.6);fill(c,[q[3],q[2],(q[2][0],q[2][1]+.2*m),(q[3][0],q[3][1]+.2*m)],tone('5f4236',w));X+=.5;i+=1
    cc=tone('fffaf0' if s<0 else 'c23a30',w)
    for hh in(.5,1.05):line(c,[v(s*(a+1.5),1.25+hh,19),v(s*27,1.25+hh,19)],cc,6)
    for i in range(9):X=s*(a+1.6+2*i);line(c,[v(X,1.25,19),v(X,2.35,19)],cc,7)
def mill_live(put,lt,t,o):
    """go 0..1: item floats in from the left, passes the wheel, comes out flat on the right."""
    L=LIGHT[lt];w=min(1,L['wood']);r=Random(4);wx,wy,wr=900,690,300;speed=o.get('speed',.8)
    def water(c):
        for i in range(130):
            u=r.random();y=805+u**1.3*(H-815);ln=(40+120*u)*r.uniform(.5,1.1);x=(r.uniform(0,W+300)+t*(70+120*u))%(W+300)-150
            if x>1230-(y-960)*.25 and y>950 or x>1000 and y<975:continue
            smoothfill(c,[(x-ln/2,y),(x,y-1.5-3*u),(x+ln/2,y),(x,y+1.5+3*u)],L['glint'] if i%3 else hexmix(L['water'][2],INK,.2),.5)
        for i in range(5):oval(c,0,0,1,1,'ffffff',0,0,False)
    put(4,water)
    def race(c):
        q=tone('a87650',L['house']);poly(c,[(560,770),(760,778),(760,812),(560,806)],q,3)
        for i in range(7):y=748+i*3;line(c,[(0,y-6),(690+i*6,y+8)],L['glint'] if i%2 else L['water'][1],5,.7)
        for i in range(16):
            u=(t*1.5+i/16)%1;dot(c,690+60*u+5*sin(i*5),762+190*u*u,10-4*u,L['glint'],.7)
        box(c,wx-30,wy-40,420,80,tone('6b4938',L['house']),6,4)
    put(5,race)
    def rear(c):
        c.translate(34,-10);mill_wheel(c,wx,wy,wr*.985,t,w*.62,speed)
    put(5.5,rear);put(6,mill_wheel,wx,wy,wr,t,w,speed)
    def foam(c):
        for i in range(13):
            u=(t*.6+i/13)%1;halo(c,wx-250+i*42,955+20*sin(i*3+t*2),100,46,L['glint'],.75);dot(c,wx-210+i*36+40*u,955-90*u*(1-u)*2,7,'ffffff',.8*(1-u))
    put(40,foam)
    def press(c):                                     # two wooden rolls behind the wheel, harmless and comic
        q=lambda a:tone(a,L['house'])
        for y,sg in((868,1),(962,-1)):
            dot(c,1160,y,48,INK);dot(c,1160,y,44,q('b98058'));a=sg*t*speed*2.4
            for i in range(4):line(c,[(1160,y),(1160+40*cos(a+i*pi/2),y+40*sin(a+i*pi/2))],q('6b4634'),7)
            dot(c,1160,y,12,q('e0b45c'))
        box(c,1146,800,28,24,q('4a4450'),4,3);box(c,1080,786,170,24,q('704836'),4,3);poly(c,[(1200,925),(1330,1000),(1330,1020),(1200,945)],q('a87650'),3)
    put(41,press)
    it=o.get('item')
    if it:
        g=sat(o.get('go',0))
        def thing(c):
            size=o.get('size',62)
            if g<.45:u=g/.45;x,y=mix(-80,690,u),mix(735,748,u)+7*sin(t*4);item(c,it,x,y,size,0,.18*sin(t*3))
            elif g<.66:u=(g-.45)/.21;a=pi+.15-u*(pi*.62);a=pi*1.02-u*pi*.60;item(c,it,wx+wr*1.0*cos(a),wy+wr*1.0*sin(a),size,0,-3*u)
            elif g<.74:u=(g-.66)/.08;item(c,it,mix(1000,1150,u),mix(955,916,u),size,u)
            else:u=ease((g-.74)/.26);x=mix(1165,1330,min(1,u*1.6))-mix(0,150,sat(u*1.6-1)/.6);y=mix(918,992,min(1,u*1.6))+150*sat(u*1.6-1)/.6;item(c,it,x,y+4*sin(t*3)*u,size*(1+.25*u),1)
        put(39 if .45<=g<.66 else 42,thing)

# ---------------------------------------------------------------- test sheets
def shot(stage,lid='',paint=None,t=.6,view=None,size=(800,450),**o):
    """One picture as PIL image. paint(scene) queues people."""
    from types import SimpleNamespace
    from PIL import Image
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(surf)
    s=Scene(c,SimpleNamespace(stage=stage,duration=2,line=dict(id=lid)),t,t,{})
    if paint:paint(s)
    live(s,**o)
    s.q.flush()
    surf.flush()
    im=Image.frombuffer('RGB',(W,H),bytes(surf.get_data()),'raw','BGRX',surf.get_stride(),1)
    cx,cy,w=view if isinstance(view,tuple) else views[tokens(stage)[0]][view or 'wide'];h=w*9/16
    cx=min(W-w/2,max(w/2,cx));cy=min(H-h/2,max(h/2,cy))
    return im.crop((int(cx-w/2),int(cy-h/2),int(cx+w/2),int(cy+h/2))).resize(size,Image.LANCZOS)
def who(s,name,x,y,d=1,move='idle',ppm=None,**kw):
    import ek_people as P
    m=ppm or (y-VIEW[tokens(s.stage)[0]].yv)/VIEW[tokens(s.stage)[0]].eye
    s.put(y,lambda c:P.person(c,name,x,y,s.u,d,m/K.PPM,move,**kw) and None)

def duo(s,y=1100,a=1000,b=1420):who(s,'BEN',a,y,1);who(s,'RUFUS',b,y,-1)
def last_people(s):
    who(s,'BEN',1200,post_frame()[1]-14,1,'sit',ppm=118)
    for n,x,mv in(('RUFUS',2130,'flat'),('RUBY',2385,'boots')):who(s,n,x,tongue_y('r',x,.5),-1,mv,ppm=112,**(dict(coat=False,crown=False) if n=='RUFUS' else {}))
    who(s,'MUM',250,tongue_y('l',250,.3),1,'flat',ppm=112)
def king(s):
    import ek_people as P
    s.put(588,lambda c:P.person(c,'BERTRAM',890,588,s.u,1,KING['k']) and None)
CASES=dict(
 bridge_main=[('ek_bridge+match','c01_n5',duo,'wide',dict(mood='frozen')),('ek_bridge+match','c02_n2',lambda s:who(s,'BEN',1100,1100),'wide',dict(mood='shout')),('ek_bridge','c03_n2',duo,'medium',{}),
  ('ek_bridge+match','c04_n5',duo,'wide',dict(mood='worried')),('ek_bridge:night','c06_n4',duo,'wide',{}),('ek_bridge+match','c07_n4',lambda s:who(s,'BEN',1200,1130,1,'sit'),'wide',dict(rollers=1,mood='shout')),
  ('ek_bridge_low+match','c01_n3',lambda s:who(s,'BEN',1150,1190),'wide',{}),('ek_bridge_low:night','c06_k2',lambda s:who(s,'BEN',1150,1190),'wide',{})],
 bridge_ends=[('ek_bridge_red+match','c01_n1',lambda s:(who(s,'BEN',1100,1230,1,view='back'),who(s,'RUFUS',1230,760,-1,'approach')),'wide',{}),('ek_bridge_red:night','c06_n4',lambda s:who(s,'RUFUS',1380,669,-1,front=True),'gate',dict(gate=0)),
  ('ek_bridge_white+match','c03_n2',lambda s:(who(s,'BEN',1130,800,1,front=True),who(s,'RUFUS',1330,1200,-1,view='back')),'wide',{}),('ek_bridge_redend+match','c03_n3',lambda s:who(s,'BEN',1100,1000),'wide',dict(wade=(1850,1050,230))),
  ('ek_bridge_redend+match','c07_n1',lambda s:who(s,'RUFUS',1410,1000,-1),'wide',dict(mood='worried')),('ek_bridge_whiteend+match','c07_t1',king,'wide',dict(mood='shout'))],
 bridge_far=[('ek_bridge_side+match','c02_n1',None,'wide',{}),('ek_bridge_side:night','c06_n7',None,'wide',{}),('ek_bridge_side+match','c07_n4',None,'medium',dict(broken=.45,rollers=.95)),('ek_bridge_side+match','c07_n6',None,'medium',dict(broken=1,rollers=.95,sink=1,lean=.3)),
  ('ek_bridge_high+match','c02_n1',None,'wide',{}),('ek_bridge_high+match','c08_n9',None,'medium',{})],
 bridge_last=[('ek_bridge_last+match','c07_n13',last_people,'wide',dict(bend_r=.5,bend_l=.3)),('ek_bridge_last+match','c07_n13',None,'medium',dict(lean=.8)),('ek_bridge_last+match','c07_n16',None,'medium',dict(lean=1,fall=.5)),('ek_bridge_last+match','c07_n8',None,'red',dict(hole=7.4)),
  ('ek_bridge_above','c07_n12',None,'wide',dict(chain='red',post=1)),('ek_bridge_above','c07_n19',None,'wide',dict(chain=True,ppm=80,gap=(1110,1290)))],
 under=[('ek_under','c02_n1',lambda s:who(s,'BO',330,1165,ppm=255),'wide',{}),('ek_under:night','c06_n7',None,'wide',dict(crack=.6)),('ek_under:night','c06_n7',None,'crack',dict(crack=1)),('ek_under','c07_n4',None,'wide',dict(crack=1,broken=.55))],
 mill=[('ek_mill','c07_n7',lambda s:who(s,'BO',1620,1150,-1),'wide',dict(item='helmet',go=.2)),('ek_mill','c07_n7',None,'wheel',dict(item='helmet',go=.58)),('ek_mill','c07_n7',None,'out',dict(item='helmet',go=.9)),('ek_mill','c08_n6',lambda s:who(s,'BEN',1620,1150,-1),'wide',dict(item='crown',go=.95))])
def sheet(name):
    from PIL import Image
    J=CASES[name];im=Image.new('RGB',(1600,450*((len(J)+1)//2)))
    for i,(k,lid,p,view,o) in enumerate(J):im.paste(shot(k,lid,p,view=view,t=.7,**o),(i%2*800,i//2*450))
    im.save(f'assets/placesA_{name}.jpg',quality=88)
if __name__=='__main__':
    import sys
    for q in sys.argv[1:] or CASES:sheet(q)
