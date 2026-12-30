"""Red Marble shot vocabulary.
line(NS, id, S(...), S(...), cues=[...]) registers shots; S(stage, view, paint, **options); paint(f) queues with f.put / f.on / f.sit.
view: set view name, or V(cx, cy, width of the picture in plate px). All people sizes come from the floor line y."""
from math import sin,cos,pi
import cairo
from filmkit.lib import K,M,SL,OB,FX
from la_core import rect,grad,poly,line as stroke,oval,halo,box,label
from importlib import import_module
from types import SimpleNamespace

def optional(name,**fallback):
    try:return import_module(name)
    except ModuleNotFoundError as e:
        if e.name!=name:raise
        return SimpleNamespace(**fallback)

def standin(c,who,x,y,t,d,k,move,**pose):
    return M.draw(c,move,who,x,y,t,d,k,travel=False,over=pose)

P=optional('be_people',person=standin,TOWN=['MOM','DAD','JUNE','GRANNY'])
T=optional('be_things')
A=optional('be_places')
B=A
MOVES={}
STEP=.36
def clamp(x):return max(0,min(1,x))
def smooth(x):
    x=clamp(x)
    return x*x*(3-2*x)

def ramp(t,a=0,b=1):return smooth((t-a)/(b-a))
def V(cx,cy,w):return cx,cy,1920/w

class S:
    def __init__(g,stage,view,paint,size='medium',pan=(0,0,1.03),track=None,mem=False,air=False,live=None,dlg=None,flat=False,
                 push=False,whip=None,tilt=0,shake=False,parallax=None,transition=False,locked=False):
        g.locked=locked
        g.push,g.whip,g.tilt,g.shake,g.parallax,g.transition=push,whip,tilt,shake,parallax,transition
        g.stage,g.view,g.paint,g.size,g.pan,g.track,g.mem,g.air,g.live,g.dlg,g.flat=stage,view,paint,size,pan,track,mem,air,live or {},dlg,flat

def ins(paint,mem=False,pan=(0,0,1.04),**kw):
    """Object close-up: paint(f, c) on a 1920 x 1080 sheet."""
    def go(f):f.put(3000,lambda c:(c.save(),c.translate(1200,675),c.scale(1.07,1.07),c.translate(-960,-540),paint(f,c),c.restore())[0])
    return S('living_room',(1200,675,1),go,'close',pan,mem=mem,flat=True,**kw)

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
        if g.air:ns.setdefault('AIR',set()).add(name)
        dlg=who!='N' if g.dlg is None else g.dlg
        beats.append(beat(g.stage,g.view,name,g.size,dlg))
    n=len(beats)
    ns.setdefault('CUTS',[]).append((lid,beats,[(w,(i+1)/n) for i,w in enumerate(cues)]))

from lines import L
WHO={r[1]:r[2] for r in L}

WORLD=('ffd9a0','ffe6b8','ffcf80','8fa0e8','c9b0ff','ffd070','ffb070','ffe9c0')

def _whip(p):return ramp(p,.32,.68)

def kit_move(camera,shot,u):
    g=MOVES.get(shot.action)
    if not g:return camera
    p=clamp(u/shot.duration); e=smooth(p)
    x,y,z=shot.camera
    if g.locked:return dict(camera,cx=x,cy=y,z=z)
    if g.flat:
        x+=22*e/z
    if g.track:
        from filmkit import film
        # Feather the first/last few frames, preserve gait sync in between.
        edge=min(.12,shot.duration/2)
        q=min(p,1-p)*shot.duration/edge
        offset=edge*q*(1-q)**2 if q<1 else 0
        local=u+(-offset if p<.5 else offset)
        x,y=g.track(local,shot.start/film.current().fps+local)[:2]
    if g.whip:
        target=SL.camera(g.stage,g.whip) if isinstance(g.whip,str) else g.whip
        a=_whip(p)
        x,y,z=[v+(w-v)*a for v,w in zip((x,y,z),target)]
    dx,dy,zoom=g.pan
    x+=dx*e
    y+=(dy+g.tilt)*e
    z*=1+(zoom-1+min(.03*shot.duration,.12))*e
    if getattr(g,'profile',False):
        # Keep the roller and both riverbanks framed, even in long holds.
        z=shot.camera[2]*(1+.04*e)
    if g.push:
        fast=g.push=='fast' or g.push is True
        z*=1+(.38 if fast else float(g.push)-1)*ramp(p,0,.42 if fast else 1)
    if g.shake is not False:
        hit=.5 if g.shake is True else g.shake
        a=sin(pi*clamp(.5+(p-hit)*shot.duration/.38))**2
        x+=10*a*sin(58*u)/z
        y+=7*a*sin(81*u)/z
    return dict(camera,cx=x,cy=y,z=z)

def foreground(c,kind,dx,dy,scale):
    c.save()
    c.translate(960+dx,540+dy);c.scale(scale,scale);c.translate(-960,-540)
    if callable(kind):kind(c)
    elif kind=='lamp':
        box(c,104,-900,86,3000,'343047',12,7)
        rect(c,166,-900,10,3000,'91605c')
        for y in (180,212,850):box(c,84,y,126,26,'57415a',8,5)
    elif kind=='branch':
        c.translate(-135,-114)
        stroke(c,[(-500,250),(140,110),(770,-90)],'53394a',78)
        for i in range(19):
            oval(c,i*68-220,135-i*12+40*sin(i*7),96,82,('194745','23594a','357150')[i%3],0)
    elif kind=='shoulder':
        c.translate(188,0)
        oval(c,1980,1110,390,540,'592d45',9)
        oval(c,2010,370,265,388,'382b40',9)
    elif kind=='seats':
        for i in range(-3,10):
            box(c,350*i,958,335,490,'572e48',74,8)
            box(c,350*i+18,980,300,400,'913c53',60,5)
    else:raise ValueError(kind)
    c.restore()

def kit_overlay(c,shot,u,t,camera):
    g=MOVES.get(shot.action)
    if not g:return
    p=clamp(u/shot.duration)
    if g.parallax:
        import camera as cm
        start=cm.clamp_cam(kit_move(camera,shot,0))
        ratio=camera['z']/start['z']
        foreground(c,g.parallax,*[(start[k]-camera[k])*camera['z']*1.55 for k in ('cx','cy')],ratio**1.45)
    if g.whip:
        a=sin(pi*_whip(p))**2
        for i in range(32):
            x=(i*733+850*p)%2600-420;y=(i*353)%1080
            stroke(c,[(x,y),(x+240+75*(i%5),y)],'fff7db',3+i%9,.48*a)
    chapter=int(shot.line['id'][1:3])
    rect(c,0,0,1920,1080,WORLD[chapter-1],.045)
    if g.mem:
        rect(c,0,0,1920,1080,'ffcf72',.13)
        for i in range(9):
            c.rectangle(-20,-20,1960,1120);c.set_source_rgba(1,.95,.82,.17);c.set_line_width(170-17*i);c.stroke()

    if g.transition:
        chapter=int(shot.line['id'][1:3])
        incoming=g.transition=='in'
        boundary=chapter-int(incoming)
        phase=(u if incoming else u-shot.duration)/min(.55,shot.duration)
        if 1<=boundary<=7 and abs(phase)<1:bridge(c,boundary,phase)

class F:
    def __init__(f,s,g):
        f.s,f.g,f.t,f.p,f.T,f.id=s,g,s.u,min(1,s.u/s.length),s.t,s.shot.line['id']
        f.put=s.put
    def live(f,**kw):
        if getattr(f,'_live',False):return
        f._live=True
        key=f.s.stage.split(':')[0]
        if not key.startswith('be_'):return
        if hasattr(A,'live'):
            A.live(f.s,**{k:(v(f) if callable(v) else v) for k,v in {**f.g.live,**kw}.items()})
    def crowd(f,*args,**kw):
        if len(args)<10:kw.setdefault('people',P.TOWN)
        return f.s.crowd(*args,**kw)
    def u(f,a=0,b=1):return ramp(f.p,a,b)
    def k(f,y):return f.s.scale(y)
    def word(f,w,n=0):
        """seconds since the word (negative before it)"""
        hit=[a for a,_,x in f.s.shot.line['words'] if x.lower().strip('.,!?…\'"')==w.lower()]
        return f.T-hit[n]
    def face(f,name,who):
        return dict(f.s._face(name,None)({}))
    def on(f,who,at='hero',move='idle',d=1,z=None,k=None,name=None,after=None,t=None,**pose):
        if at=='hero' and 'hero' not in SL.marks(f.s.stage)['stand']:at='center'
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
        f.s.seat(who,move,seat,over={**f.face(name or who,who),**(over or {})},after=after,**kw)
    def town(f,places,move='idle',d=1,seed=0,who=None,z=None,walk=None,**pose):
        """places = [(x, y)...]. Mixed people of the town, each with an own clock."""
        cast=who or P.TOWN
        for i,(x,y) in enumerate(places):
            n=cast[(i*11+seed)%len(cast)];dd=d(i) if callable(d) else d
            m=move[i%len(move)] if isinstance(move,(list,tuple)) else move
            q={k:(v(i) if callable(v) else v) for k,v in pose.items()}
            if walk:f.walk(n,x,x+dd*4000,y,walk,dd,1+.07*(i%3),name=f'{n}{i}',z=z,**q)
            else:f.on(n,(x,y),m,dd,z=z,name=f'{n}{i}',t=f.t+.41*i,**q)

def chase(x0,cy,speed=1,d=1,move='run',lead=0,k=1,who='BEN',end=None,t0=0):
    """Match f.walk with the same scale, start, direction and stop."""
    def go(u,T):
        t=max(0,u-t0)*speed
        x=x0+(M.pose(move,t,d,who)['travel']-M.pose(move,0,d,who)['travel'])*K.height(who,k)
        if end is not None and (x-end)*d>0:x=end
        return x+lead,cy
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
    oval(c,x,y,18*s,18*s,K.CAST[skin]['skin'] if skin in K.CAST else skin or 'f2c9a4',max(2,s))
DARK='a8714c'

import json
from pathlib import Path


def bridge(c,b,p):
    """Chapter change: a tumbleweed rolls through and pulls a cloud of red sand over the picture."""
    from random import Random
    q=smooth(p+1) if p<0 else 1+smooth(p)
    x=-1100+q*2060
    for i,(col,off) in enumerate((('a8482c',0),('cf6a3c',-80),('ee9a5a',-170),('ffcf94',-260),('fff1d8',-330))):
        front=[(x+1010+off+70*abs(sin(y*.0135+b+i*.7+2*p))+26*sin(y*.041),y) for y in range(-60,1200,24)]
        back=[(x-1010-off*.8-70*abs(sin(y*.0135+i+2*p)),y) for y in range(1170,-90,-24)]
        poly(c,front+back,col,0)
    a=x/170;X,Y=x+1130,880-150*abs(sin(3.1*q*pi*1.0))
    c.save();c.translate(X,Y);c.rotate(a)
    r=Random(3)
    for i in range(26):
        u=r.random()*6.3;v=u+1.6+r.random()*1.8;R1=150+24*r.random()
        c.new_path();c.move_to(R1*cos(u),R1*sin(u));c.curve_to(60*cos(u+1),60*sin(u+1),70*cos(v-1),70*sin(v-1),R1*cos(v),R1*sin(v));A.S;c.set_source_rgb(*[(int('7a4a28'[k:k+2],16)+18*(i%3))/255 for k in(0,2,4)]);c.set_line_width(9);c.stroke()
    c.restore()

# ---------------------------------------------------------------- Red Marble actions (f = one frame)
def SHAKE(f,who,x,y,t0=0,names=True,z=None,**kw):
    def go(c):
        r=T.shake(c,who,x,y,f.t-t0,f.k(y),**kw)
        if names:
            for w in who:f.s.rigs[w if w in('BEN','ROSIE','OMAR','FINN') else w]=r[w]
    f.put(y if z is None else z,go)
def GX(f,who,x0,y,move='walk',d=1,speed=1,k=None):
    """(x, t) of somebody who goes with his own steps: no sliding feet"""
    t=f.t*speed;k=k or f.k(y)
    return x0+(M.pose(move,t,d,who)['travel']-M.pose(move,0,d,who)['travel'])*K.height(who,k),t
def OVER(f,who,x,y,thing,z=None,rig=True,walk=None,speed=1,**kw):
    """with walk= the x is the start, the steps give the way"""
    def go(c):
        xx,t=GX(f,who,x,y,walk,kw.get('d',1),speed) if walk else (x,f.t)
        r=T.overhead(c,who,xx,y,f.k(y),thing,t,walk=walk or False,**kw)
        if rig:f.s.rigs[who]=r
    f.put(y if z is None else z,go)
def ride(who,x0,y,cy,move='walk',speed=1,lead=0):
    """camera that goes with OVER / GX"""
    k=A.ppm(y)/K.PPM
    return chase(x0,cy,speed,1,move,lead,k,who)
def tired(f,**kw):
    """Ben after he has lent a lot: round back, low shoulders"""
    q=dict(emo='sad',lean=.05+.008*sin(2.4*f.t),shrug=-.03,blink=.28);q.update(kw);return q
def held(thing,hand='r',m=1,**kw):
    """after= hook: one small thing in a round hand"""
    def go(c,r):
        x,y=r['hands'][hand][:2];h=r['h']
        THINGS[thing](c,x,y,h,**kw)
        import la_hands;la_hands.grasp(c,r.get('who','BEN'),r,hand)
    return go
def _jar(c,x,y,h):T.jar(c,x,y+.04*h,.00062*h*1.6)
def _glass(c,x,y,h):T.lemonade(c,x,y+.075*h,.0015*h)
def _spoon(c,x,y,h):stroke(c,[(x,y+.04*h),(x,y-.07*h)],'8d98a6',.016*h);oval(c,x,y-.09*h,.017*h,.026*h,'c3ccd6',.004*h)
def _cone(c,x,y,h):T.icecream(c,x,y,.0019*h)
def _tape(c,x,y,h):oval(c,x,y-.02*h,.032*h,.032*h,'f2ead0',.006*h);oval(c,x,y-.02*h,.012*h,.012*h,'b8895a',.004*h)
def _chalk(c,x,y,h):box(c,x-.008*h,y-.055*h,.016*h,.055*h,'fffdf6',2,.004*h)
def _case(c,x,y,h):T.suitcase(c,x,y+.30*h,.30*h)
THINGS=dict(jar=_jar,glass=_glass,spoon=_spoon,cone=_cone,tape=_tape,chalk=_chalk,case=_case)
def IN(stage,v,paint,k=1.3,**kw):
    """starts wider and drives in to the framing v"""
    return S(stage,(v[0],v[1],v[2]/k),paint,push=k,**kw)
def bubble_pic(c,x,y,r,thing,d=1,tail=True):
    """a small story in a round cloud"""
    if tail:
        for q,yy,s in((.74,.98,.15),(.90,1.22,.09)):oval(c,x-d*r*q,y+r*yy,r*s,r*s,'fffdf6',4)
    for a,b,s in((-.55,.1,.62),(.55,.1,.62),(0,-.25,.8),(0,.3,.78)):oval(c,x+a*r,y+b*r,s*r,s*r*.86,'fffdf6',5)
    for a,b,s in((-.55,.1,.60),(.55,.1,.60),(0,-.25,.78),(0,.3,.76)):oval(c,x+a*r,y+b*r,s*r,s*r*.84,'fffdf6',0)
    c.save();c.translate(x,y+.42*r);thing(c,r);c.restore()
def leash(c,a,b,sag=30):stroke(c,[(a[0]+(b[0]-a[0])*i/12,a[1]+(b[1]-a[1])*i/12+sag*sin(pi*i/12)) for i in range(13)],'d8435a',7)

def ONE(f,who,x,y,thing,z=None,d=1,lift=0,**kw):
    """the thing stands on one raised round hand; lift = px it is above the hand (thrown up)"""
    def go(c):
        kk=f.k(y);H=K.height(who,kk);a=M.pose('cheer',.4,d,who);ld=M.lead(d)[0]
        dip=.05*(1-min(1,lift/60))
        rc=dict(a['reach']);other='l' if ld=='r' else 'r';rc[other]=(-.13*d,-.36);rc[ld]=(.15*d,-1.05+dip)
        p=dict(motion_yaw=.25*d,face_yaw=.3*d,emo='smile');p.update(kw)
        r=P.person(c,who,x,y,.4,d,kk,'cheer',reach=rc,**{q:v for q,v in p.items() if q!='reach'})
        hx,hy=r['hands'][ld][:2];top=min(hy-.03*H,r['head'][1]-r['head'][2]*1.10)
        thing(c,hx,top-lift,kk*K.PPM)
        if lift<6:T.grasp(c,who,r,ld)
        f.s.rigs[who]=r
    f.put(y if z is None else z,go)
def PUSH(f,who,x,y,d=1,t=None,**kw):
    """feet braced, both round hands on a big round thing"""
    q=f.t if t is None else t
    p=dict(emo='angry',reach=T.arms(d,(.40,-.63+.006*sin(9*q)),(.38,-.53)),arms_front=True,look=(.7*d*d,-.1));p.update(kw)
    f.on(who,(x,y),'push',d=d,**p)
def TFOR(who,px,H,d=1,move='walk'):
    """gait time at which the steps have covered px: feet do not slide when a thing sets the speed"""
    lo,hi=0,60;q=abs(px)/H
    g=lambda t:abs(M.pose(move,t,d,who)['travel']-M.pose(move,0,d,who)['travel'])
    for _ in range(26):
        mid=(lo+hi)/2
        if g(mid)<q:lo=mid
        else:hi=mid
    return lo
def FALL(t,y0,y1,g=2600,bounce=.18):
    """height of something that is dropped: px above the end, with one small bounce"""
    h=y1-y0;tt=(2*h/g)**.5
    if t<tt:return h-.5*g*t*t
    v=g*tt*bounce;q=t-tt;return max(0,v*q-.5*g*q*q)
def SHOCK(c,x,y,m,t,col='f0c08a'):
    """dust ring of something heavy that lands (t since the landing)"""
    if not 0<t<1.1:return
    q=t/1.1
    for i in range(12):
        a=pi*i/11;oval(c,x+cos(a)*m*(.6+2.2*q**.5),y-sin(a)*.35*m*q,.34*m*(.5+q),.22*m*(.5+q),col,0,.75*(1-q))
def bang(c,x,y,r,t,n=10,col='fff0b0'):
    if not 0<t<.45:return
    q=t/.45
    for i in range(n):a=2*pi*i/n+.2;stroke(c,[(x+r*(.5+q)*cos(a),y+r*(.5+q)*sin(a)),(x+r*(.8+1.3*q)*cos(a),y+r*(.8+1.3*q)*sin(a))],col,12*(1-q)+2)
# ---------------------------------------------------------------- the rolling rock (road: ground 866, r 430)
RR=430
def planks(c,x,y,m,t,cols=('8a5636','e8b48a','fff3da'),n=22,seed=2):
    """a thing that was rolled over: pieces fly to the right and fall"""
    from random import Random
    if t<0:return
    r=Random(seed)
    for i in range(n):
        vx,vy=r.uniform(150,900),r.uniform(-900,-250);X=x+r.uniform(-120,120)+vx*t;Y=y-r.uniform(40,330)+vy*t+1100*t*t;Y=min(Y,y+18*(i%4));a=r.uniform(0,6)+(6*t if Y<y else 0)
        c.save();c.translate(X,Y);c.rotate(a);box(c,-r.uniform(30,70),-9,r.uniform(70,140),18,cols[i%len(cols)],3,4);c.restore()
def ROLLX(f,x0,v):return x0+v*f.t
def rock_live(x0,v):return dict(rock=lambda f:x0+v*f.t,roll=lambda f:(x0+v*f.t)/RR)
def SMASH(f,x,x0,v,draw,m=150,**kw):
    """draw(c) stands at x until the rock (centre x0 + v t) touches it"""
    th=(x-RR*.80-x0)/v;t=f.t-th
    if t<0:f.put(860,draw)
    else:f.put(868,lambda c:planks(c,x,868,m,t,**kw))
def BRACE(f,x=None,y=872,rock=None,**kw):
    """Ben (looks left) with both hands up on the rock at rest or being pushed; x comes from the rock"""
    H=K.height('BEN',f.k(y));h=.57*H;off=(RR*RR-(RR-h-6)**2)**.5
    x=rock+off+.40*H if rock is not None else x
    PUSH(f,'BEN',x,y,d=-1,**{**dict(look=(-.6,-.3)),**kw});return x

def UP(draw,h=.40):
    """a car or truck on raised hands: the floor of the car lies on the hands, the wheels hang beside"""
    return lambda c,x,y,m:draw(c,x,y+h*m,m)
def FRO(c,x,y,m):
    """fridge with its door open, the milk inside"""
    poly(c,[(x-.42*m,y-1.15*m),(x-.80*m,y-1.24*m),(x-.80*m,y-.06*m),(x-.42*m,y-.04*m)],'e3e8e2',6);box(c,x-.76*m,y-.92*m,.05*m,.36*m,'9fb0b4',5,4)
    A.fridge(c,x,y,m);box(c,x-.36*m,y-1.12*m,.72*m,1.0*m,'fff6cf',12,5)
    for q in(.42,.78):stroke(c,[(x-.35*m,y-q*m),(x+.35*m,y-q*m)],'b9c9cc',7)
    box(c,x-.16*m,y-1.02*m,.05*m,.07*m,'4a90d9',3,3);box(c,x-.24*m,y-.96*m,.21*m,.17*m+.01*m,'fffdf6',6,5);label(c,'MILK',x-.135*m,y-.84*m,.075*m,'4a90d9')
    oval(c,x+.14*m,y-.86*m,.10*m,.08*m,'f3cf72',4);box(c,x-.28*m,y-.70*m,.24*m,.27*m,'e8663f',6,4);oval(c,x+.12*m,y-.52*m,.09*m,.09*m,'8fb04e',4)
