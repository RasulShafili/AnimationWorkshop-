"""Whitepan shot vocabulary.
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
    if move in ('asleep','knock','knock_with'):move='idle'
    return K.draw(c,who,x,y,{**M.pose(move,t,d,who),**pose},t,k)

P=optional('sc_people')
T=optional('sc_things')
A=optional('sc_placesA')
B=optional('sc_placesB')
C=optional('sc_placesC')
if not hasattr(P,'person'):
    P=SimpleNamespace(person=standin,TOWN=K.crowd(16,seed=13))
    for who,h,base,top in [('BEN',1.74,'BEN','2879dc'),('JUNO',1.66,'MOM','7f8f4a'),('MILO',1.22,'DAD','f0c330'),('IVY',1.10,'MOM','ef8d99'),('MAYOR',1.80,'DAD','fff9ed'),('DRIVER',1.76,'DAD','327654')]:
        if who not in K.CAST:K.add(who,base)
        K.CAST[who].update(top=top,body=dict(K.CAST[who]['body'],height=h))
        K.HEIGHT[who]=K.M(h)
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
                 push=False,whip=None,tilt=0,shake=False,parallax=None,transition=False,locked=False,still=False,spin=0):
        g.locked=locked or still
        g.spin=spin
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

TOP=[]     # bubbles a chapter wants above the night grade: TOP.append(lambda c: ...) in screen pixels, drawn once by shots.overlay
WORLD=('468f9b','ffcfdb','ffa353','c0d8e8','9079a6','68ab8d','409da3','ffbf61')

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
    if hasattr(g,"follow"):x,y=g.follow(u,shot.duration)
    if g.whip:
        target=SL.camera(g.stage,g.whip) if isinstance(g.whip,str) else g.whip
        a=_whip(p)
        x,y,z=[v+(w-v)*a for v,w in zip((x,y,z),target)]
    dx,dy,zoom=g.pan
    x+=dx*e
    y+=(dy+g.tilt)*e
    z*=1+(zoom-1+min(.03*shot.duration,.12))*e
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
    rect(c,0,0,1920,1080,WORLD[chapter-1],.035)
    if shot.line['id']=='c02_n8':
        halo(c,340,990,780,610,'ffbb60',.30)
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
        key=SL.parse(f.s.stage)[0]
        places=A if key in ('sc_street','sc_door','sc_living','sc_hole','sc_newtown') else B if key in ('sc_canteen','sc_fish','sc_class','sc_pitch','sc_bus','sc_barber','sc_bedroom','sc_kitchen') else C
        if key.startswith('sc_') and hasattr(places,'live'):
            places.live(f.s,**{k:(v(f) if callable(v) else v) for k,v in {**f.g.live,**kw}.items()})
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
        name=name or who
        k=k or f.k(y)
        def fn():
            c=f.s.c
            rim=(':night' in f.s.stage or ':dusk' in f.s.stage) and who in ('BEN','MILO','JUNO','MOM','IVY','MAYOR')
            if rim:
                c.save()
                h=K.height(who,k)
                c.rectangle(x-h,y-1.35*h,2*h,1.7*h);c.clip()
                c.push_group()
            rig=P.person(f.s.c,who,x,y,f.t if t is None else t,d,k,move,**{**f.face(name,who),**pose})
            if rim:
                actor=c.pop_group()
                for width,alpha in ((.009,.14),(.004,.48)):
                    c.save();c.translate(width*h,-width*h*.66)
                    c.set_source_rgba(1,.78,.42,alpha);c.mask(actor);c.restore()
                c.set_source(actor);c.paint();c.restore()
            yaw=rig.get('pose',{}).get('face_yaw',rig.get('yaw',0))
            rig['d']=d if not yaw else (1 if yaw>0 else -1)
            return rig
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
    def rigs(f,rb,rr,girl='JUNO'):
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

def GX(f,who,x0,y,move='walk',d=1,speed=1,k=None):
    """(x, t) of somebody who goes with his own steps: no sliding feet"""
    t=f.t*speed;k=k or f.k(y)
    return x0+(M.pose(move,t,d,who)['travel']-M.pose(move,0,d,who)['travel'])*K.height(who,k),t
def OVER(f,who,x,y,thing,z=None,rig=True,walk=None,speed=1,**kw):
    """with walk= the x is the start, the steps give the way"""
    def go(c):
        xx,t=GX(f,who,x,y,walk,kw.get('d',1),speed) if walk else (x,f.t)
        r=_overhead(c,who,xx,y,f.k(y),thing,t,walk=walk or False,**kw)
        if rig:f.s.rigs[who]=r
    f.put(y if z is None else z,go)
def ride(who,x0,y,cy,move='walk',speed=1,lead=0,stage='sc_hall'):
    """camera that goes with OVER / GX"""
    k=SL.ppm(stage,y)/K.PPM
    return chase(x0,cy,speed,1,move,lead,k,who)
def held(thing,hand='r',m=1,**kw):
    """after= hook: one small thing in a round hand"""
    def go(c,r):
        x,y=r['hands'][hand][:2];h=r['h']
        if callable(thing):thing(c,x,y,h*m,**kw)
        elif thing in THINGS and not hasattr(T,thing):THINGS[thing](c,x,y,h*m,**kw)
        else:getattr(T,thing)(c,x,y,h*m/K.CAST[r['who']]['body']['height'],**kw)
        import la_hands;la_hands.grasp(c,r.get('who','BEN'),r,hand)
    return go
def _spoon(c,x,y,h):stroke(c,[(x,y+.04*h),(x,y-.07*h)],'8d98a6',.016*h);oval(c,x,y-.09*h,.017*h,.026*h,'c3ccd6',.004*h)
def _tape(c,x,y,h):oval(c,x,y-.02*h,.032*h,.032*h,'f2ead0',.006*h);oval(c,x,y-.02*h,.012*h,.012*h,'b8895a',.004*h)
def _chalk(c,x,y,h):box(c,x-.008*h,y-.055*h,.016*h,.055*h,'fffdf6',2,.004*h)
THINGS=dict(spoon=_spoon,tape=_tape,chalk=_chalk)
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
        if lift<6:_grasp(c,who,r,ld)
        f.s.rigs[who]=r
    f.put(y if z is None else z,go)
def PUSH(f,who,x,y,d=1,t=None,**kw):
    """feet braced, both round hands on a big round thing"""
    q=f.t if t is None else t
    p=dict(emo='angry',reach=_arms(d,(.40,-.63+.006*sin(9*q)),(.38,-.53)),arms_front=True,look=(.7*d*d,-.1));p.update(kw)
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

from la_hands import grasp as _grasp

def _arms(d,a,b):
    return dict(zip(M.lead(d),[(a[0]*d,a[1]),(b[0]*d,b[1])]))

def _overhead(c,who,x,y,k,thing,t,d=1,walk=False,bob=0,**pose):
    arms=M.pose('cheer',.4,d,who)
    opts=dict(motion_yaw=.25*d,face_yaw=.3*d,reach=arms['reach'])
    opts.update(pose)
    r=P.person(c,who,x,y,t,d,k,walk or 'cheer',**opts)
    a,b=r['hands']['l'],r['hands']['r']
    thing(c,(a[0]+b[0])/2,min(a[1],b[1])-.024*r['h']+bob,k*K.PPM)
    for hand in 'lr':_grasp(c,who,r,hand)
    return r

def _chair(c,x,y,m,h):
    # Back and front edge share the sitter's measured seat height.
    oval(c,x,y,.39*m,.052*m,'362339',0,.22)
    for d in (-1,1):
        stroke(c,[(x+d*.24*m,y),(x+d*.22*m,y-h-.49*m)],'513849',.046*m)
    box(c,x-.31*m,y-h-.55*m,.62*m,.4*m,'bc6446',.07*m,.018*m)
    box(c,x-.32*m,y-h,.64*m,.07*m,'ed9955',.03*m,.018*m)

def _table(c,x,y,m):
    for d in (-1,1):
        box(c,x+d*1.46*m-.06*m,y,.12*m,.67*m,'624450',.02*m,.018*m)
    box(c,x-1.72*m,y+.14*m,3.44*m,.52*m,'97503d',.03*m,.019*m)
    box(c,x-1.74*m,y,3.48*m,.19*m,'eab373',.04*m,.018*m)
    stroke(c,[(x-1.68*m,y+.03*m),(x+1.68*m,y+.03*m)],'ffe4ac',.016*m)
    for j in range(9):
        a=x+(.36*j-1.56)*m
        stroke(c,[(a,y+(.08+.04*sin(j))*m),(a+.19*m,y+(.08+.04*sin(j))*m)],'b97552',.008*m,.56)

def SIDE(f,left='BEN',right='JUNO',x=1760,y=1190,gap=1.06,L=None,R=None,table=None):
    """Front seats. gap in metres. table(c,x,top_y,ppm) paints lunch on the top."""
    k=f.k(y);m=K.PPM*k
    for who,d,opts in ((left,1,L),(right,-1,R)):
        xx=x-d*gap*m/2
        lift=0
        yy=y-lift
        h=M.SOFA_SEAT(who)*K.height(who,k)
        def chair(c,xx=xx,h=h,lift=lift):
            _chair(c,xx,y,m,h+lift)
        f.put(y-1,chair)
        pose=dict(emo='neutral',mouth=0,face_yaw=.27*d,look=(.52*d,-.34 if lift==0 else .34),
                  face_roll=.014*sin(2.1*f.t+d))
        pose.update(f.face(who,who))
        pose.update(opts or {})
        # A straight-on speaker has free space on the outside of the pair.
        facing=-d if pose.get('face_yaw')==0 else d
        f.on(who,(xx,yy),pose.pop('move','sofa'),pose.pop('d',facing),z=y,k=k,**pose)
    top=y-.59*m
    f.put(y+1,lambda c:_table(c,x,top,m))
    if table:f.put(y+2,lambda c:table(c,x,top+.10*m,m))

def LOOKUP(f,left='BEN',right='JUNO',x=1200,y=1190,gap=1.06,L=None,R=None):
    """Shorter at camera left by default. Both eye lines follow the actual heights."""
    m=f.k(y)*K.PPM
    for who,other,d,opts in ((left,right,1,L),(right,left,-1,R)):
        dy=(K.height(who)-K.height(other))/K.PPM
        pose=dict(face_yaw=.39*d,look=(.62*d,max(-.85,min(.85,dy*1.45/gap))))
        pose.update(opts or {})
        f.on(who,(x-d*gap*m/2,y),pose.pop('move','idle'),d,**pose)

def LOOKDOWN(f,left='JUNO',right='BEN',**kw):
    return LOOKUP(f,left,right,**kw)

def WALK2(f,left='BEN',right='JUNO',x=1200,y=1190,gap=1.06,L=None,R=None,d=1,speed=1,move='walk',end=None):
    """Follow the lead stride. Invert the other gait's distance for the same ground speed."""
    k=f.k(y);m=k*K.PPM
    xx,t=GX(f,left,x,y,move,d,speed,k)
    stopped=end is not None and (xx-end)*d>=0
    if stopped:xx=end
    for who,side,opts in ((left,-1,L),(right,1,R)):
        clock=t if side<0 or stopped else TFOR(who,xx-x,K.height(who,k),d,move)
        f.on(who,(xx+side*gap*m/2,y),"idle" if stopped else move,d,k=k,t=clock,**(opts or {}))

def PAIR(stage,fn=SIDE,left=None,right=None,*,x=None,y=1190,gap=1.06,L=None,R=None,
         table=None,d=1,speed=1,move='walk',width=None,end=None,**kw):
    """S with a fitted view and matching track for WALK2."""
    left=left or ('JUNO' if fn==LOOKDOWN else 'BEN')
    right=right or ('BEN' if fn==LOOKDOWN else 'JUNO')
    m=SL.ppm(stage,y);k=m/K.PPM
    walking=fn==WALK2
    if x is None:x=1200-490*d if walking else (1760 if fn==SIDE and stage.startswith("sc_canteen") else 1200)
    high=max(K.height(left,k),K.height(right,k))
    low=min(K.height(left,k),K.height(right,k))
    opt=dict(x=x,y=y,gap=gap,L=L,R=R)
    if walking:
        if end is None:end=1200+d*(1200-(gap/2+.72)*m)
        opt.update(d=d,speed=speed,move=move,end=end)
        cy=y-.51*high
        w=2.26*high
        kw.setdefault('track',chase(x,cy,speed,d,move,0,k,left,end=end))
    elif fn==SIDE:
        if stage.startswith("sc_canteen"):kw["live"]={"crowd":False,**(kw.get("live") or {})}
        opt.update(table=table)
        cy=y-1.13*m
        w=4.10*m
    else:
        cy=y-.78*(high+low)/2
        w=max(2.68*m,(1.19*high-.49*low)*2.15)
    kw.setdefault('pan',(0,0,.98))
    return S(stage,V(x,cy,width or max(w,(gap+1.25)*m)),lambda f:fn(f,left,right,**opt),**kw)

def phrases(lid,text):
    words=[]
    for word in text.split():
        words.append(word)
        if word.endswith(('.','!','?','…')) or (len(words)==3):
            yield words
            words=[]
    if words:yield words

# Screen space centres checked against all heads across the entire line.
# Only override shots where the nearest clear slot changes mid-sentence.
_DIALOGUE_CENTRES = {
    'c03_b1': (700,90,64),
    'c03_j1': (1620,250,64),
    'c05_b3': (1420,90,64),
    'c05_b4': (1530,90,64),
    'c07_b1': (1070,100,64),
    'c07_y2': (840,150,64),
    'c08_i1': (830,540,64),
}

def TALKBOX(c,shot,t,speaker,rigs):
    """One spoken phrase at a time, using filmkit's aligned word counter."""
    from filmkit import core
    import ifnlib as I
    ln=shot.line
    if t<ln['t0']:return
    n=core._aligned_visible(ln,t)[0]
    if not n:return
    for words in phrases(ln['id'],ln['text']):
        if n<=len(words):break
        n-=len(words)
    text=' '.join(words)
    def screen(r):
        x,y,radius=r['head']
        return (*c.user_to_device(x,y),hypot(*c.user_to_device_distance(radius,0)))
    px,py,r=screen(speaker)
    heads=[screen(v) for v in rigs.values() if v is not speaker and v and 'head' in v]
    c.save()
    c.identity_matrix()
    side=speaker.get("d") or (1 if px<960 else -1)
    # Search near the cheek first. Fit the whole phrase before revealing words.
    def fit():
        if ln['id'] in _DIALOGUE_CENTRES:
            x,y,size=_DIALOGUE_CENTRES[ln['id']]
            w,h=core._bubble_box(c,text,size,660)
            return x,y,w,h,size,660
        for size in (64,58,52,46,40,36):
            for wrap in (660,430,285):
                w,h=core._bubble_box(c,text,size,wrap)
                slots=[(side,-.56),(side,0),(side,.7),(0,-1),
                       (.34,-1),(-.34,-1),(0,1),(side,-1),(-side,-1)]
                if ln['id']=='c05_m1':slots.insert(0,(side,0))
                if ln['id'] in ('c01_i1','c03_j2','c04_j1','c08_i1'):
                    slots[:0]=[(0,-1),(.34,-1),(-.34,-1)]
                for dx,dy in slots:
                    x=max(w/2+26,min(1894-w/2,px+dx*(w/2+1.55*r)))
                    y=max(h/2+26,min(1054-h/2,py+dy*(h/2+1.5*r)))
                    if any(hypot(max(0,abs(x-a)-w/2),max(0,abs(y-b)-h/2))<1.18*z+6
                           for a,b,z in [(px,py,r),*heads]):continue
                    return x,y,w,h,size,wrap
    slot=fit()
    if slot:
        x,y,w,h,size,wrap=slot
        if abs(px-x)-w/2>abs(py-y)-h/2:
            ax=x+(w/2-4)*(1 if px>x else -1)
            ay=y+max(42-h/2,min(h/2-42,py-y))
            vx,vy=0,25
        else:
            ax=x+max(42-w/2,min(w/2-42,px-x))
            ay=y+(h/2-4)*(1 if py>y else -1)
            vx,vy=25,0
        d=hypot(px-ax,py-ay)
        q=min(1.2*r,max(0,d-1.03*r))/max(1,d)
        tip=ax+(px-ax)*q,ay+(py-ay)*q
        # Expose the actual tip to motion QA, clip the stock downward tail.
        c.save();I.rrect(c,x-w/2-1.5,y-h/2-1.5,w+3,h+3,15.5);c.clip()
        I.bubble(c,text,n,x,y,tip,6,size,wrap)
        c.restore()
        c.move_to(ax-vx,ay-vy);c.line_to(*tip)
        c.line_to(ax+vx,ay+vy)
        c.set_source_rgb(1,1,1);c.fill_preserve()
        c.set_source_rgb(.1,.1,.12);c.set_line_width(2.5);c.stroke()
    c.restore()

speech=TALKBOX

from copy import copy
from math import hypot
from la_core import dk,lt

def salt(c,x,y,r,u,n=56):
    if not 0<=u<1:return
    a=(1-u)**.85
    c.save()
    for radius,width,opacity in ((r,9,.10),(r,2.4,.68),(r*.949,1.45,.47)):
        c.new_path();c.arc(x,y,radius,0,2*pi)
        c.set_source_rgba(1,1,.96,a*opacity)
        c.set_line_width(width);c.stroke()
    for i in range(n):
        theta=i*2.39996
        q=r*(.977+.046*sin(i*47)+.023*cos(i*3))
        s=(.55+(i*13%11)*.21)*(1-.45*u)
        x1=x+q*cos(theta);y1=y+q*sin(theta)+7*u*u
        oval(c,x1,y1,s,s,'fffef2',0,a*(.63+.32*cos(i+u*19)),False)
        if i%19==0:
            halo(c,x1,y1,8,8,'ffefbc',.62*a)
    c.restore()

def bridge(c,b,p):
    u=(1+p)/2
    rect(c,0,0,1920,1080,'fffdf3',.42*(1-abs(p))**3)
    salt(c,960,540,12+1350*u,u**3,370)

def _beats(f,cues):
    cues=cues.split() if isinstance(cues,str) else cues
    if len(cues)!=3:raise ValueError('Three knock cues required')
    beats=[]
    for i,word in enumerate(cues):
        try:dt=f.word(word,cues[:i].count(word))
        except IndexError:dt=f.t-f.s.length*(.22+.27*i)
        beats.append(dt)
    return beats

KNOCK_AT=(.20,.55,.90)     # seconds after the last spoken word: the three knocks stand alone in the silence
def after_line(f):
    """Three even knocks after the narrator has finished (same numbers as audio_cfg.KNOCK_AT)."""
    end=f.s.shot.line['words'][-1][1]
    return [f.T-end-d for d in KNOCK_AT]

def KNOCK(number,hero=None,cues=('knock','three','times'),*,color=None,inset=0,**kw):
    """One shared contact plane. All three times are relative to aligned words."""
    def paint(f,c):
        awake=f.id.startswith('c07')
        last=f.id.startswith('c08')
        colors=getattr(A,'COLORS',('ce393b',))
        door=color or ('e8ae26' if last else colors[(int(number)-1)%len(colors)] if str(number).isdigit() else 'ce393b')
        beats=after_line(f) if tuple(cues)==('knock','three','times') else _beats(f,cues)
        strike=max(smooth(1-max(0,-dt-.018,dt-.067)/.106) for dt in beats)
        kick=sum(2.6*cos(81*dt)*(1-dt/.16)**2 for dt in beats if 0<=dt<.16)
        c.save()
        c.translate(-132-24*f.p,-75+12*f.p)
        c.scale(1.085,1.085)
        c.transform(cairo.Matrix(1,0,-.044,1,35,0))
        # The silence after the final word belongs to the waiting child.
        settle=smooth((beats[-1]-.22)/max(.1,f.s.length-(f.t-beats[-1])-.4))
        lift=ramp(beats[0],-1.45,-.55)*(1-.78*settle)
        blur(c,'1d314d','649292','ffdf96',16)
        halo(c,310,385,620,850,'ffce7d',.45)
        c.save();c.translate(kick,0)
        grad(c,1060,0,220,1080,'314358','779094',True)
        rect(c,1208,0,40,1080,'ffe5a0')
        grad(c,1248,0,690,1080,lt(door,.13),dk(door,.38))
        for y in (-65,670):
            box(c,1340,y,690,620,dk(door,.33),22,9)
            box(c,1360,y+16,670,576,lt(door,.16),16,0)
            box(c,1390,y+43,640,530,door,14,6)
        rect(c,1248,0,14,1080,'fff0be',.8)
        if hasattr(T,'number_plate'):T.number_plate(c,1550,315,1580,number)
        else:
            box(c,1430,205,340,200,'ffd786',20,6)
            label(c,str(number),1600,352,130)
        c.restore()
        halo(c,1260,655,400,810,'ffbf60',.37)
        opts=dict(pj=True,hoodie=awake,asleep=not awake,emo='focused' if awake else 'neutral')
        opts.update(hero or {})
        H=1950
        contact=1296+inset+kick
        c.push_group()
        opts.update(face_yaw=.88,motion_yaw=.95,arms_front=True,
                    reach={'r':(.33-.0862*(1-strike),-.49-.18*lift),'l':(-.12,-.36)})
        r=P.person(c,'BEN',1296+inset-H*(.33+.03174)+kick*strike,2100,f.t,1,H/K.height('BEN'),'idle',**opts)
        f.s.rigs['BEN']=r
        hx,hy=r['hands']['r'][:2]
        actor=c.pop_group()
        for offset,alpha in [(17,.18),(8,.62)]:
            c.save();c.translate(offset,-offset*.35)
            c.set_source_rgba(1,.82,.44,alpha);c.mask(actor);c.restore()
        c.set_source(actor);c.paint()
        for dt in beats:
            if 0<=dt<.31:
                u=dt/.31
                halo(c,contact,hy,76,76,'fff6ac',.85*(1-u)**3)
                salt(c,contact,hy,3+175*u,u)
                if inset:
                    c.arc(contact,hy,3+175*u,0,2*pi)
                    c.set_source_rgba(1,1,1,(1-u)**.8)
                    c.set_line_width(6)
                    c.stroke()
        c.restore()
    kw.setdefault('pan',(0,0,.98))
    return ins(paint,**kw)

def SPIN(shot,angle=90):
    g=copy(shot)
    g.spin=angle*pi/180
    g.locked=False
    return g

def spin_world(c,shot,u,t,rigs,play):
    # Record the full overscan in camera space before rolling the image.
    g=MOVES.get(shot.action)
    if not g or not g.spin:
        first=len(TOP)
        who=shot.line['who']
        captured={}
        if who:
            token=P.speech_rigs.set(captured)
            try:play(c,shot,u,t,rigs)
            finally:P.speech_rigs.reset(token)
        else:
            return play(c,shot,u,t,rigs)
        # Some chapters queue their own speech overlay, including a speaker
        # behind the sofa who never enters the scene's registered rigs.
        for other,rig in captured.items():
            if other!=who:rigs.setdefault(other,rig)
        speaker=rigs.get(who+'_speech') or rigs.get(who) or captured.get(who)
        if speaker and len(TOP)>first:
            matrix=c.get_matrix()
            def dialogue(ctx):
                ctx.set_matrix(matrix)
                TALKBOX(ctx,shot,t,speaker,{**captured,**rigs})
            TOP[-1]=dialogue
        return
    from filmkit.core import background
    sheet=cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA,None)
    world=cairo.Context(sheet)
    world.set_matrix(c.get_matrix())
    world.set_source_surface(background(shot.stage,shot.size,shot.camera[2]))
    world.get_source().set_extend(cairo.EXTEND_PAD)
    world.paint()
    play(world,shot,u,t,rigs)
    x,y=c.device_to_user(960,540)
    a=g.spin*ramp(u/shot.duration,.12,.9)
    c.translate(x,y)
    c.rotate(a)
    c.translate(-x,-y)
    c.save()
    inverse=world.get_matrix()
    inverse.invert()
    c.transform(inverse)
    c.set_source_surface(sheet)
    c.paint()
    c.restore()

def MATCH(a,b):
    """Centre each camera on its circle. Equalise projected radii via V."""
    pair=copy(a),copy(b)
    for g in pair:g.locked=True
    return pair

def REPLAY(shot,view=None,*,paint=None,side=1,**kw):
    """Return to an earlier setup from a closer observer's sightline."""
    if isinstance(shot,str):shot=MOVES[shot]
    g=copy(shot)
    x,y,z=SL.camera(g.stage,g.view) if isinstance(g.view,str) else g.view
    g.view=view or (x+side*55/z,y-48/z,z*1.05)
    if paint is not None:g.paint=paint
    elif not g.flat:
        # Reverse the actors around the original eye line. Keep signs readable.
        def reverse(f):
            on=f.on
            def other(who,at='hero',move='idle',d=1,*args,**opts):
                xx,yy=f.s.xy(at) if isinstance(at,str) else at
                for key in ('face_yaw','motion_yaw','lean','face_roll'):
                    if key in opts:opts[key]=-opts[key]
                if 'look' in opts:
                    dx,dy=opts['look'];opts['look']=(-dx,dy)
                if 'reach' in opts:
                    opts['reach']={('l' if h=='r' else 'r'):(-a,b) for h,(a,b) in opts['reach'].items()}
                return on(who,(2*x-xx,yy),move,-d,*args,**opts)
            f.on=other
            shot.paint(f)
        g.paint=reverse
    g.mem=True
    g.track=g.whip=None
    if hasattr(g,'follow'):del g.follow
    g.transition=False
    g.parallax='shoulder' if side<0 else 'branch'
    for key,value in kw.items():setattr(g,key,value)
    return g

def CROWD(f,places,mood='POLITE',gaze=(1200,800),*,people=None,seed=0,**pose):
    cast=people or P.TOWN
    for i,(x,y) in enumerate(places):
        who=cast[(seed+i)%len(cast)]
        state=mood(i) if callable(mood) else mood[i%len(mood)] if isinstance(mood,(tuple,list)) else mood
        opt=dict(state) if isinstance(state,dict) else dict(mood=state)
        m=opt.pop('mood','normal').lower()
        dx,dy=gaze[0]-x,gaze[1]-y+.84*K.height(who,f.k(y))
        d=1 if dx>0 else -1
        v=max(1,hypot(dx,dy))
        opts=dict(look=(.72*dx/v,.72*dy/v),face_yaw=.43*d,name=f'{who}_{i}')
        opts.update(pose);opts.update(opt)
        if m=='happy':opts.setdefault('reach',{'l':(-.21,-.57),'r':(.23,-.57)})
        if m=='run':
            f.walk(who,x,x+5000,y,'run',1,.84+.04*(i%5),**dict(opts,face_yaw=.72,emo='scared'))
        else:
            if m=='knock':
                opts.setdefault('knock',f.p)
                m='knock_with'
            f.on(who,(x,y),opts.pop('move','knock_with' if m=='knock_with' else 'idle'),
                 d,t=f.t+.34*i,mood=m,**opts)

def WALKNIGHT(stage='sc_street:night',*,x=1260,y=1130,gap=3.4,speed=.57,d=1,**kw):
    """Follow two measured strides. Scroll the street after the camera reaches its limit."""
    if not hasattr(A,'street') and stage.startswith('sc_street'):stage='house_street:night'
    m=SL.ppm(stage,y)
    k=m/K.PPM
    cy=y-.86*m
    w=(gap+2.2)*m
    x=x if d==1 else 2400-x
    go=chase(x,cy,speed,d,'walk',0,k,'BEN')
    def pos(u):
        travel=go(u,None)[0]-x
        cx=x+travel-d*gap*m/2
        cam=max(w/2,min(2400-w/2,cx))
        return cam,cy,travel,cx-cam
    def beam(c,r):
        if 'torch' not in r:return
        a,b=r['torch']
        halo(c,a,b,.36*m,.36*m,'fff9b7',.87)
        poly(c,[(a,b-.022*m),(a+2.57*m*d,y-.19*m),(a+2.26*m*d,y+.09*m),(a,b+.02*m)],'fff3ac',0,.24,False)
        oval(c,a+2.4*m*d,y,.5*m,.08*m,'fff6b7',0,.53)
    def paint(f):
        _,_,travel,scroll=pos(f.t)
        xx=x+travel-scroll
        if stage.startswith('sc_street'):f.live(scroll=scroll)
        f.on('BEN',(xx,y),'walk',d,t=f.t*speed,asleep=True,pj=True,face_yaw=.82*d,motion_yaw=1.08*d,
             reach=_arms(d,(.21+.02*sin(4*f.t),-.54),(-.155,-.36)))
        if f.id.startswith('c01'):
            f.put(y,lambda c:halo(c,xx-gap*m*d,y-.6*m,31,31,'fff4ac',1))
        else:
            f.on('MILO',(xx-gap*m*d,y),'walk',d,t=TFOR('MILO',travel,K.height('MILO',k),d),
                 emo='focused',face_yaw=.68*d,torch=True,after=beam)
        def verge(c):
            for i in range(-2,5):
                a=520*i-1.3*scroll
                box(c,a,1290,475,100,'4c4353',18,6)
                rect(c,a+10,1296,452,9,'b3a396')
        f.put(2500,verge)
    kw.setdefault('parallax','branch')
    kw.setdefault('pan',(0,0,.95))
    return S(stage,V(pos(0)[0],cy,w),paint,track=lambda u,T:pos(u),**kw)

def RUNAWAY(stage='sc_square:night+empty',*,x=515,y=1140,speed=1,who='BEN',hero=None,**kw):
    """The fracture follows the runner, never overtakes him."""
    if not hasattr(C,'square') and stage.startswith('sc_square'):stage='city_street:night'
    m=SL.ppm(stage,y);k=m/K.PPM
    cy=y-.86*m
    stop=2400-2*m
    limit=TFOR(who,stop-x,K.height(who,k),1,'run')
    def path(u,length):
        clock=u*min(speed,limit/length)
        return x+M.pose('run',clock,1,who)['travel']*K.height(who,k),clock
    def paint(f):
        xx,t=path(f.t,f.s.length)
        def fracture(c):
            edge=xx-.76*m
            pts=[(edge+m*(.087*sin(i*17)-.0018*(i-14)**2),y+m*(i-14)*.063) for i in range(30)]
            poly(c,[(-40,pts[0][1]),*pts,(-40,pts[-1][1])],'302b46',0)
            for i,((a,b),(h,j)) in enumerate(zip(pts,pts[1:])):
                poly(c,[(a,b),(h,j),(h-.28*m,j+.29*m),(a-.28*m,b+.29*m)],
                     ('896978','73596b','b18280','997277')[i%4],0)
                if i%5==0:
                    stroke(c,[(a,b),(a+.15*m,b-.06*m),(a+.2*m,b),(a+.38*m,b-.052*m)],'43314c',.016*m)
            stroke(c,pts,'fcead3',.027*m)
            for i in range(37):
                u=(i*.618+f.t*1.6)%1
                a=edge-m*(1.85*u+.18*sin(i*8))
                b=y+m*(.51*sin(i*13)-.98*sin(pi*u))
                r=m*(.04+.22*u)
                oval(c,a,b,r,r*.86,'fff2df',0,.69*(1-u))
                if i%4==0:poly(c,[(a,b),(a+.08*m,b-.07*m),(a+.13*m,b+.04*m)],'ffd6b8',2)
        f.put(y-1,fracture)
        opts=dict(pj=True,hoodie=True,emo='focused',face_yaw=.78)
        opts.update(hero or {})
        f.on(who,(xx,y),'run',1,t=t,**opts)
    kw.setdefault('shake',.46)
    kw.setdefault('parallax','branch')
    g=S(stage,V(x,cy,3.95*m),paint,**kw)
    g.follow=lambda u,length:(path(u,length)[0]-.1*m,cy)
    return g

def mine_circle(f,c):
    """Finish the map move with its round chamber exactly centred."""
    wood(c)
    s=2.64
    T.mine_map(c,960-224*s+590*(1-f.u(0,.8)),540-2*s,1000*s,
               walk=f.u(0,.65) if f.p<.8 else None)

def market_circle(f,c):
    """Overhead. The light ring matches the map's 127-unit radius."""
    grad(c,0,0,1920,1080,'2d374f','654461')
    gold='ffd980'
    for j in range(6):
        radius=635-75*j
        oval(c,960,540,radius,radius,('604861','72566b')[j%2],6)
        c.arc(960,540,radius,0,2*pi)
        c.set_source_rgba(1,.75,.42,.94);c.set_line_width(9);c.stroke()
    halo(c,960,540,600,590,'ffad49',.4)
    palette=('cf5256','ed9b47','54957a','a96299')
    for i in range(16):
        a=i*pi/8
        x,y=960+760*cos(a),540+702*sin(a)
        c.save();c.translate(x,y);c.rotate(a+pi/2)
        box(c,-117,-64,251,157,'322e46',12)
        for j in range(7):
            box(c,-119+j*34,-82,35,145,palette[i%4] if j%2==0 else 'ffefbc',4,2)
        stroke(c,[(-120,-9),(120,-9)],'502e46',6,.48)
        c.restore()
    for j,n in enumerate((12,24,36,48)):
        for i in range(n):
            a=2*pi*i/n+(-1)**j*f.t*.25
            r=126+112*j+7*sin(6*f.t+i)
            x,y=960+r*cos(a),540+r*sin(a)
            c.save();c.translate(x,y);c.rotate(a)
            col=palette[(i+3*j)%4]
            oval(c,0,6,33,32,'302937',0,.55)
            stroke(c,[(0,-31),(7,0),(0,31)],col,18)
            for d in (-1,1):oval(c,0,d*31,7,7,'e9b788',1)
            oval(c,5,0,23,25,col,2)
            oval(c,-4,0,20,20,('563e37','342c38','b36f44','7e5852','d3ad79')[i%5],2)
            c.restore()
    for d in (-1,1):
        xy=[(960+d*(550+130*(i/8-1)**2),i*78-85) for i in range(17)]
        stroke(c,xy,'302639',7)
        for i,(x,y) in enumerate(xy):
            halo(c,x,y,79,83,gold,.6)
            oval(c,x,y,21,22,palette[i%4],3)
            oval(c,x-4,y-4,12,12,'fff6be',0,.9)
