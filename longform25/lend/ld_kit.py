"""Port Penny shot vocabulary.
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

P=optional('ld_people',person=standin,TOWN=['MOM','DAD','JUNE','GRANNY'])
T=optional('ld_things')
A=optional('ld_places')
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

WORLD=('fff0b0','ffe08a','8ff0e0','ffc27a','c9b0ff','4a5fd0','5a6be0','ffe9a8')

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
        if not key.startswith('ld_'):return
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
    """Chapter change: one summer wave runs over the picture (p -1..0 covers it, 0..1 leaves it)."""
    q=smooth(p+1) if p<0 else 1+smooth(p)
    x=-1050+q*2010*1.0
    for i,(col,off) in enumerate((('0d7f97',0),('17a5b5',-90),('45cfd0',-190),('a9f1ea',-290),('fffdf4',-350))):
        front=[(x+1010+off+85*sin(y*.011+b*2+i*.6+5*p)+45*sin(y*.027-4*p),y) for y in range(-60,1200,30)]
        back=[(x-1010-off*.8+75*sin(y*.012+i+4*p),y) for y in range(1170,-90,-30)]
        poly(c,front+back,col,0)
    for i in range(46):
        y=(i*197)%1080;xx=x+640-(i*53)%240+85*sin(y*.011+b*2+5*p);r=5+(i*7)%17
        if x-1000<xx:oval(c,xx+60*sin(i),y,r,r,'fffdf4',0,.9)

# ---------------------------------------------------------------- Port Penny actions (f = one frame)
RIDERS=(('TOWN1',-30),('TOWN5',100),('TOWN10',235),('TOWN6',355))
def BUS(f,x=1560,y=1230,z=None,wob=.006,d=-1,**pose):
    """Mrs. Bloom holds the bus with one hand"""
    k=f.k(y);a=T.tilt_for(x,y,k)
    def go(c):f.s.rigs['BLOOM']=T.hold_bus(c,x,y,k,f.t,a,riders=RIDERS,wob=wob,d=d,**{**f.face('BLOOM','BLOOM'),**pose})[0]
    f.put(y if z is None else z,go)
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
def _sandwich(c,x,y,h,bites=0):
    s=h/900
    c.save();c.translate(x,y-20*s);c.scale(s,s)
    poly(c,[(-90,10),(0,-92),(90,10)],'f3d49a',8);line_=stroke
    line_(c,[(-84,14),(-40,26),(0,14),(42,26),(86,14)],'7cc25a',16);poly(c,[(-88,24),(88,24),(78,44),(-78,44)],'f3d49a',8)
    c.restore()
def _card(c,x,y,h,n=2,name='',rot=0,k=.00036):T.card(c,x,y-.05*h,k*h,n,name,rot)
def _torch(c,x,y,h,on=1,ang=.1,d=1):
    s=h/900
    c.save();c.translate(x,y);c.scale(d,1);c.rotate(ang)
    if on:
        g=cairo.LinearGradient(60*s,0,900*s,0);g.add_color_stop_rgba(0,1,.95,.7,.55);g.add_color_stop_rgba(1,1,.95,.7,0)
        c.move_to(60*s,-14*s);c.line_to(900*s,-210*s);c.line_to(900*s,210*s);c.line_to(60*s,14*s);c.close_path();c.set_source(g);c.fill()
    box(c,-44*s,-17*s,84*s,34*s,'ff7657',7*s,5*s);box(c,36*s,-26*s,32*s,52*s,'ffc94a',7*s,5*s);c.restore()
def _stamp(c,x,y,h):A.stamper(c,x,y+.02*h,h/900)
def _biscuit(c,x,y,h):
    r=.05*h;oval(c,x,y-.03*h,r,r,'d9a058',max(2,.006*h))
    for a,b in((-.5,-.3),(.4,-.4),(0,.45),(.6,.3)):A.dot(c,x+a*r,y-.03*h+b*r,.13*r,'8e5a2c')
THINGS=dict(sandwich=_sandwich,card=_card,torch=_torch,stamp=_stamp,biscuit=_biscuit)
def LIB(tod='day',out=0,minute=600,**kw):
    return dict(out=out,minute=minute,**kw)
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
STORY=[lambda c,r:T.sofa(c,0,0,.56*r),lambda c,r:T.cow(c,-.1*r,0,.45*r),lambda c,r:T.oven(c,0,0,.52*r,0,0),lambda c,r:T.boat(c,0,0,.32*r),lambda c,r:T.piano(c,0,0,.62*r),lambda c,r:T.dog(c,0,0,.42*r)]
def leash(c,a,b,sag=30):stroke(c,[(a[0]+(b[0]-a[0])*i/12,a[1]+(b[1]-a[1])*i/12+sag*sin(pi*i/12)) for i in range(13)],'d8435a',7)
# ---- under the pier: the beam lies on the shoulders of everybody who holds it
SEA,SHO=1290,915
def UND(bx=1250,bw=780,sink=0,**kw):
    """live options: the beam (sink = how deep it presses, a number or f -> number)"""
    g=sink if callable(sink) else (lambda f:sink)
    return dict(beam_at=lambda f:(bx,SHO+g(f)),beam_w=bw,drop=lambda f:g(f),**kw)
def HOLD(f,who='FINN',x=1120,sink=0,arms_=('l','r'),hand=None,**kw):
    """stands in the sea to the chest with the beam on the shoulders; hand = where a free arm goes (dx, dy in heights)"""
    r=dict(l=(-.27,-.70),r=(.27,-.70))
    if hand:r['r']=hand
    p=dict(motion_yaw=0,face_yaw=.15,arms_front=True,reach=r,emo='sad',look=(.2,.1));p.update(kw)
    f.on(who,(x,SEA+sink),z=SEA+ (0 if who=='FINN' else 2),**p)
    f.put(SEA+36,lambda c:A.rings(c,x,f.t))
def WADE(f,who,x,d=-1,z=None,**kw):
    f.on(who,(x,SEA),d=d,z=z or SEA+1,**kw);f.put(SEA+36,lambda c:A.rings(c,x,f.t+.3))
def QSHAKE(f,who,on=1,t0=0,bx=1390,sink=0,num=None,emo='sad',ben='neutral',pic=None,**kw):
    """Ben holds the beam with his left arm and shakes hands with the right; the other one stands at the right in the sea"""
    k=f.k(SEA);HB=K.height('BEN',k);H=K.height(who,k);t=f.t-t0;q=smooth(t/.35)*on
    pump=.02*sin(2*pi*1.9*(t-.35)) if .35<t<1.4 else 0
    hand=(.27+.02*q,-.60+pump);px,py=bx+hand[0]*HB,SEA+sink+hand[1]*HB
    HOLD(f,'BEN',bx,sink,hand=hand,emo=ben,look=(.8,0),face_yaw=.45)
    x2=px+.055*HB+.25*H;a=((px+.045*HB-x2)/H,(py-SEA)/H)
    rest=(-.15,-.50);re=(rest[0]+(a[0]-rest[0])*q,rest[1]+(a[1]-rest[1])*q)
    WADE(f,who,x2,-1,z=SEA+3,emo=emo,look=(-.8,.05),face_yaw=-.4,arms_front=True,reach={'l':re,'r':(.13,-.40)},**kw)
    def fx(c):
        T.pop(c,px+.02*HB,py,k*K.PPM,t-.36,11)
        if num:
            z=smooth((t-.36)/.2)
            if z>0:
                c.save();c.translate(px+30,py-170-20*min(1,t));c.scale(z,z);label(c,str(num),0,0,150,'1a2350');label(c,str(num),-6,-7,150,'ffc94a');c.restore()
    f.put(2400,fx)
    if pic:
        z=smooth((t-.1)/.3)
        f.put(2401,lambda c:(c.save(),c.translate(x2-150,SEA-H-150),c.scale(max(.01,z),max(.01,z)),bubble_pic(c,0,0,135,pic,-1),c.restore()))
    return x2
def QUEUE(f,who,x0=1960,step_=170,**kw):
    for i,w in enumerate(who):WADE(f,w,x0+step_*i,-1,z=SEA+4+i,emo=kw.get('emo','sad'),look=(-.8,.1),blush=kw.get('blush',0))
