"""Port Gladys shot vocabulary (lead, 2026-12-28).
line(NS, id, S(...), S(...), cues=[...]) registers shots; S(stage, view, paint, **options); paint(f) queues with f.put / f.on / f.carry.
view: set view name, or V(cx, cy, width of the picture in plate px). All people sizes come from the floor line y."""
from math import sin,cos,pi
import cairo
import si_town as A, si_placesB as B, si_people as P, si_things as T
from filmkit.lib import K,M,SL,OB,FX
from la_core import rect,grad,poly,line as stroke,oval,halo,box,label
MOVES,MEM,INS={},set(),set()
GROUP_B={'si_garden','si_harbour','si_home','si_museum','si_tunnel','si_fair'}
STEP=.36
smooth,clamp=P.smooth,P.clamp

def ramp(t,a=0,b=1):return smooth((t-a)/(b-a))
def V(cx,cy,w):return cx,cy,1920/w

class S:
    def __init__(g,stage,view,paint,size='medium',pan=(0,0,1.03),track=None,mem=False,air=False,live=None,dlg=None,flat=False):
        g.stage,g.view,g.paint,g.size,g.pan,g.track,g.mem,g.air,g.live,g.dlg,g.flat=stage,view,paint,size,pan,track,mem,air,live or {},dlg,flat

def ins(paint,mem=False,pan=(0,0,1.04)):
    """Object close-up: paint(f, c) on a 1920 x 1080 sheet."""
    def go(f):f.put(3000,lambda c:(c.save(),c.translate(1200,675),c.scale(1.07,1.07),c.translate(-960,-540),paint(f,c),c.restore())[0])
    return S('si_town:day',(1200,675,1),go,'close',pan,mem=mem,flat=True)

def line(ns,lid,*shots,cues=()):
    from filmkit.chapters import beat
    who=WHO[lid]
    beats=[]
    for i,g in enumerate(shots,1):
        name=f'{lid}_a{i}'
        def play(s,g=g):
            f=F(s,g)
            g.paint(f)
            if not g.flat:f.live(**g.live)
        ns[name]=play
        MOVES[name]=g
        if g.mem:MEM.add(name)
        if g.air:ns.setdefault('AIR',set()).add(name)
        dlg=who!='N' if g.dlg is None else g.dlg
        beats.append(beat(g.stage,g.view,name,g.size,dlg))
    n=len(beats)
    ns.setdefault('CUTS',[]).append((lid,beats,[(w,(i+1)/n) for i,w in enumerate(cues)]))

from lines import L
WHO={r[1]:r[2] for r in L}

def kit_move(camera,shot,u):
    g=MOVES.get(shot.action)
    if not g:return camera
    p=min(1,u/shot.duration)
    camera=dict(camera,cx=camera['cx']-60*shot.drift*u/shot.camera[2]*(1 if g.flat else .7))
    if g.track:
        x,y=g.track(u,shot.start+u)[:2];camera=dict(camera,cx=x,cy=y)
    dx,dy,z=g.pan
    return dict(camera,cx=camera['cx']+dx*p,cy=camera['cy']+dy*p,z=camera['z']*(1+(z-1)*p))

def kit_overlay(c,shot,u,t,camera):
    if shot.action in MEM:
        rect(c,0,0,1920,1080,'ffcf72',.13)
        for i in range(9):
            c.rectangle(-20,-20,1960,1120);c.set_source_rgba(1,.95,.82,.17);c.set_line_width(170-17*i);c.stroke()

class F:
    def __init__(f,s,g):
        f.s,f.g,f.t,f.p,f.T,f.id=s,g,s.u,min(1,s.u/s.length),s.t,s.shot.line['id']
        f.put=s.put
    def live(f,**kw):
        if f.s.stage.startswith('si_town') and not f.id.startswith('c07'):kw.setdefault('bus_x',5200)
        (B if f.s.stage.split(':')[0] in GROUP_B else A).live(f.s,**{k:(v(f) if callable(v) else v) for k,v in kw.items()})
    def u(f,a=0,b=1):return ramp(f.p,a,b)
    def k(f,y):return f.s.scale(y)
    def word(f,w,n=0):
        """seconds since the word (negative before it)"""
        hit=[a for a,_,x in f.s.shot.line['words'] if x.lower().strip('.,!?…\'"')==w]
        return f.T-hit[n]
    def face(f,name,who):
        return dict(f.s._face(name,None)({}))
    def on(f,who,at='hero',move='idle',d=1,z=None,k=None,name=None,after=None,t=None,**pose):
        x,y=f.s.xy(at) if isinstance(at,str) else at
        name=name or ('BEN' if who=='LBEN' else 'ROSIE' if who.startswith('ROSIE') else who)
        k=k or f.k(y)
        fn=lambda:P.person(f.s.c,who,x,y,f.t if t is None else t,d,k,move,**{**f.face(name,who),**pose})
        f.s.q.at(y if z is None else z,f.s._keep(name,fn,None,after,k*K.PPM))
    def walk(f,who,x0,x1,y,move='walk',d=None,speed=1,t0=0,stop='idle',z=None,k=None,after=None,name=None,**pose):
        """Feet follow the gait. Stops at x1 when it gets there."""
        k=k or f.k(y);d=d or (1 if x1>x0 else -1);H=K.height(who,k)
        t=max(0,f.t-t0)*speed
        go=lambda q:(M.pose(move,q,d,who)['travel']-M.pose(move,0,d,who)['travel'])*H
        x=x0+go(t)
        if (x1-x)*d<=0:
            f.on(who,(x1,y),stop,d,z,k,name,after,**pose)
        else:f.on(who,(x,y),move,d,z,k,name,after,t=t,**pose)
    def rigs(f,rb,rr,girl='ROSIE'):
        f.s.rigs['BEN']=rb
        if rr and girl:f.s.rigs[girl]=rr
    def sit(f,who,seat,move='sofa',d=None,over=None,after=None,name=None,**kw):
        if d:kw['d']=d
        q=f.s.rigs
        f.s.seat(who,move,seat,over={**f.face(name or who,who),**(over or {})},after=after,**kw)
    def climb(f,step,age=17,ben=None,girl=None,z=1300,after=None):
        def go(c):
            rb,rr=P.stairs(c,step,1,f.k(1046),age,555,1046,78,-29,ben={**f.face('BEN','BEN'),**(ben or {})},girl={**f.face('ROSIE','ROSIE'),**(girl or {})})
            f.rigs(rb,rr)
            if after:after(c,rb,rr)
        f.put(z,go)
    def carry(f,x,y,age=17,d=1,move='idle',rider=None,ben=None,girl=None,t=None,z=None,k=None,after=None,travel=False,speed=1):
        k=k or f.k(y);t=(f.t if t is None else t)*speed
        if travel:
            b,s,_=P.ages(age)
            x+=(M.pose(move,t,d,b)['travel']-M.pose(move,0,d,b)['travel'])*K.height(b,k*s)
        def go(c):
            rb,rr=P.piggyback(c,x,y,t,d,k,age,rider,move,ben={**f.face('BEN','BEN'),**(ben or {})},girl={**(f.face('ROSIE','ROSIE') if not rider else {}),**(girl or {})})
            f.rigs(rb,rr if not isinstance(rr,list) else None,'ROSIE' if not rider else rider)
            if after:after(c,rb,rr)
        f.put(y if z is None else z,go)
        return x
    def jump(f,u,x,end,y,age=17,rider=None,z=1200,k=None,**kw):
        def go(c):
            r=P.lava(c,u,x,end,y,k or f.k(y),age,rider,**kw);rb,rr=r[0],r[1]
            f.rigs(rb,rr if isinstance(rr,dict) and 'head' in rr else None)
        f.put(z,go)
    def load(f,x,y,kind,d=1,after=None,speed=1,**kw):
        k=f.k(y);t=f.t*speed
        X=x+(M.pose('run',t,d,'BEN')['travel']-M.pose('run',0,d,'BEN')['travel'])*K.height('BEN',k)
        def go(c):
            rb,rr=P.load(c,X,y,t,d,k,kind);f.s.rigs['BEN']=rb
            if after:after(c,rb,rr)
        f.put(y,go);return X
    def town(f,places,move='idle',d=1,seed=0,who=None,z=None,walk=None,**pose):
        """places = [(x, y)...]. Mixed people of the town, each with an own clock."""
        cast=who or P.TOWN
        for i,(x,y) in enumerate(places):
            n=cast[(i*5+seed)%len(cast)];dd=d(i) if callable(d) else d
            m=move[i%len(move)] if isinstance(move,(list,tuple)) else move
            q={k:(v(i) if callable(v) else v) for k,v in pose.items()}
            if walk:f.walk(n,x,x+dd*4000,y,walk,dd,1+.07*(i%3),name=f'{n}{i}',z=z,**q)
            else:f.on(n,(x,y),m,dd,z=z,name=f'{n}{i}',t=f.t+.41*i,**q)

def on_side(step):return 555+78*(step-.5),1046-29*(step-.5)
def follow(first,rate=STEP,up=235,lead=60):
    """camera that stays with the climbing pair: step = first + u / rate"""
    def go(u,T):
        x,y=on_side(first+u/rate);return x+lead,y-up
    return go
def chase(x0,cy,speed=1,d=1,move='run',lead=0):
    """camera that stays with f.walk / f.load of Ben on the floor line"""
    def go(u,T):return x0+lead+(M.pose(move,u*speed,d,'BEN')['travel']-M.pose(move,0,d,'BEN')['travel'])*436,cy
    return go
def wood(c,a='a4663f',b='d69a62'):
    grad(c,0,0,1920,1080,a,b)
    for j in range(8):stroke(c,[(0,140*j+20),(1920,140*j+52)],'6d3d2a',5,.35)
def blur(c,a,b,dots='fff3c8',n=9):
    grad(c,0,0,1920,1080,a,b)
    for i in range(n):oval(c,(i*431+170)%1920,(i*277+90)%1080,90+31*(i%3),90+31*(i%3),dots,0,.16)
def arm(c,x0,y0,x1,y1,col,w=150):
    """sleeve from the edge of the picture to the wrist"""
    stroke(c,[(x0,y0),(x1,y1)],'51394a',w+12);stroke(c,[(x0,y0),(x1,y1)],col,w)
def palm(c,x,y,s=6,rot=0,d=1,skin=None):
    old=T.light
    if skin:T.light=skin
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*d,s);T._palm(c);c.restore()
    T.light=old
DARK='a8714c'

def bag(c,x,y,h,i=0):
    """shopping bag hanging from (x, y)"""
    w=.72*h
    stroke(c,[(x-.2*w,y+.24*h),(x,y),(x+.2*w,y+.24*h)],'7a4b35',max(3,.03*h))
    for j,col in enumerate(('6fae4a','e8b04a','d8573f','f4e2b8')):
        X=x-.32*w+j*.21*w
        if (i+j)%3==0:stroke(c,[(X,y+.3*h),(X+.1*w,y+.02*h)],'b87333',.13*h);stroke(c,[(X,y+.3*h),(X+.1*w,y+.02*h)],'e6a95c',.1*h)
        else:oval(c,X,y+.24*h,.13*w,.13*w,col,2)
    poly(c,[(x-.46*w,y+.24*h),(x+.46*w,y+.24*h),(x+.4*w,y+h),(x-.4*w,y+h)],('f0c98c','f28d7d','8ccab2','f7e3a4')[i%4],3)
    rect(c,x-.44*w,y+.5*h,.88*w,.09*h,'fff7da',.7)
def pea_dot(c,x,y,r=9,trail=None):
    if trail:
        for j in (-1,1):stroke(c,[(x+trail[0]*.3,y+trail[1]*.3+j*r*.6),(x+trail[0],y+trail[1]+j*r*.6)],'fffbe0',4,.8)
    oval(c,x,y,r,r,'89be2f',3)
def sweat(c,x,y,r):poly(c,[(x,y-2*r),(x+r,y),(x,y+r),(x-r,y)],'a9e4f2',2)
