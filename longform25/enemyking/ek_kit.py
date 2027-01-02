"""Enemy King shot vocabulary. Manual: KIT.md.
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
    view=pose.pop('view','front')
    return K.draw(c,who,x,y,{**M.pose(move,t,d,who),**pose},t,k,view=view)

P=optional('ek_people')
T=optional('ek_things')
A=optional('ek_placesA')
B=optional('ek_placesB')
C=optional('ek_placesC')
STANDIN=not hasattr(P,'person')
if STANDIN:                                   # only while ek_people.py is missing
    for who,h,base,top in [
        ('BEN',1.28,'BEN','2879dc'),('RUFUS',2.,'X40:adult:m','b3262e'),
        ('RUFUS_YOUNG',1.55,'X40:teen:m','ffefd2'),('BERTRAM',1.78,'X9:elder:m','fff6d8'),
        ('MUM',1.66,'X32:adult:f','ede4ca'),('BO',1.45,'X4:kid:m','fff4dc'),
        ('RUBY',1.42,'X17:kid:f','ac2530'),('GIRL',1.05,'X7:kid:f','efaf27'),
        ('BAKER',1.72,'X13:adult:m','b3262e'),('TEACHER',1.65,'X12:adult:f','912a39'),
        ('ADVISER',1.85,'X43:elder:m','873141')]:
        if who not in K.CAST:K.add(who,base)
        K.CAST[who].update(top=top,body=dict(K.CAST[who]['body'],height=h))
        K.HEIGHT[who]=K.M(h)
    for who in ('RUFUS','MUM','RUFUS_YOUNG'):
        K.CAST[who].update(skin='f3c8a3',hair_col='422d28')
    K.CAST['RUFUS'].update(shoes='55352d')
    P=SimpleNamespace(person=standin,WHITE=K.crowd(30,seed=13,ages=("adult",)),RED=K.crowd(30,seed=7,ages=("adult",)))
    for ids,colours in ((P.WHITE,('fff4de','e8d6ba','efe6d0')),(P.RED,('a33034','812634','bb4038'))):
        for i,who in enumerate(ids):K.CAST[who].update(top=colours[i%3])
if not hasattr(P,'CITY'):P.CITY=getattr(P,'WHITE',[])
from contextvars import ContextVar
if not hasattr(P,'speech_rigs'):P.speech_rigs=ContextVar('speech_rigs',default=None)
_LIKE=dict(ek_home='kitchen',ek_newbridge='house_street',ek_under='house_street',ek_bridge='house_street',ek_whitetown='house_street',ek_bank='house_street')
def owner(stage):
    """places module that draws this stage, or None"""
    key=SL.parse(stage)[0] if STAGE(stage)==stage else stage.split(':')[0]
    for m in (A,B,C):
        if key in getattr(m,'sets',{}) or key in getattr(m,'views',{}):return m
def STAGE(stage):
    if not stage.startswith('ek_'):return stage
    key=stage.split(':')[0].split('+')[0]
    if any(key in getattr(m,'sets',{}) or key in getattr(m,'views',{}) for m in (A,B,C)):return stage
    for name in (_LIKE.get(key,'living_room'),'living_room'):
        try:SL.camera(name,'medium');return name
        except Exception:pass
def _view(stage,view):
    if not isinstance(view,str):return view
    try:SL.camera(stage,view);return view
    except Exception:
        if stage.startswith('ek_'):raise
        return 'medium'
MOVES={}
STEP=.36
def clamp(x):return max(0,min(1,x))
def smooth(x):
    x=clamp(x)
    return x*x*(3-2*x)

def ramp(t,a=0,b=1):return smooth((t-a)/(b-a))
def V(cx,cy,w):return cx,cy,1920/w

class S:
    def __init__(g,stage,view,paint,size='medium',pan=None,track=None,mem=False,air=False,live=None,dlg=None,flat=False,
                 push=False,whip=None,tilt=0,shake=False,parallax=None,transition=None,locked=False,still=False,spin=0):
        stage=STAGE(stage);view=_view(stage,view)
        g.locked=locked;g.still=still
        g.spin=spin
        g.push,g.whip,g.tilt,g.shake,g.parallax,g.transition=push,whip,tilt,shake,parallax,transition
        g.stage,g.view,g.paint,g.size,g.pan,g.track,g.mem,g.air,g.live,g.dlg,g.flat=stage,view,paint,size,pan,track,mem,air,live or {},dlg,flat

def sheet(f,c,paint,screen=False):
    """paint(f,c) in 1920x1080 coordinates (screen=True: fixed to the screen); the heads go back to plate coordinates, so bubbles find them."""
    old={id(r) for r in f.s.rigs.values()};cap=P.speech_rigs.get();old|={id(r) for r in (cap or {}).values()}
    c.save();a=c.get_matrix()
    if screen:c.identity_matrix()
    else:c.translate(1200,675);c.scale(1.07,1.07);c.translate(-960,-540)
    m=c.get_matrix().multiply(_inv(a));paint(f,c);c.restore()
    for r in {id(r):r for r in [*f.s.rigs.values(),*(cap or {}).values()]}.values():
        if r and id(r) not in old and 'head' in r:r['head']=(*m.transform_point(*r['head'][:2]),r['head'][2]*m.xx)
def _inv(m):
    m=cairo.Matrix(*m);m.invert();return m
def ins(paint,mem=False,pan=None,**kw):
    """Object close-up: paint(f, c) on a 1920 x 1080 sheet."""
    def go(f):f.put(3000,lambda c:sheet(f,c,paint))
    return S('living_room',(1200,675,1),go,'close',pan,mem=mem,flat=True,**kw)

def line(ns,lid,*shots,cues=()):
    from filmkit.chapters import beat
    who=WHO[lid]
    beats=[]
    for i,g in enumerate(shots,1):
        if i>1 and g is shots[i-2]:name=beats[-1][3]                    # the same shot object again: it just goes on
        else:name=f'{lid}_a{i}'
        g.auto=g.pan is None or getattr(g,'auto',False)
        if g.auto:g.pan=AUTO[(sum(map(ord,lid))+2*i)%len(AUTO)] if not g.flat else (0,0,1.04)
        def play(s,g=g):
            f=F(s,g)
            g.paint(f)
            if not g.flat:f.live(**g.live)
        ns[name]=play
        for code in getattr(g,'waive',()):ns.setdefault('WAIVE',{}).setdefault(code,set()).add(name)
        MOVES[name]=g
        if g.air:ns.setdefault('AIR',set()).add(name)
        dlg=who!='N' if g.dlg is None else g.dlg
        beats.append(beat(g.stage,g.view,name,g.size,dlg))
    n=len(beats)
    ns.setdefault('CUTS',[]).append((lid,beats,[(w,(i+1)/n) for i,w in enumerate(cues)]))

from lines import L
WHO={r[1]:r[2] for r in L}

TOP=[]     # bubbles a chapter wants above the night grade: TOP.append(lambda c: ...) in screen pixels, drawn once by shots.overlay
WORLD=('9bc9ef','edaa48','ffe58c','67768c','4c2730','5770ae','645865','ffb842')
LIGHT=('e5f6ff','ffce73','fff1ae','d7e6fa','ffb354','bddaff','dee0e9','ffce72')
LIGHT_A=(.16,.10,.20,.20,.10,.15,.20,.26)
AUTO=((0,0,1.035),(46,0,1.03),(0,0,1.015),(-46,0,1.03),(0,-16,1.035))                # default camera moves (plate px at 1920 wide)
STILL=1.5      # s a still=True shot may stand before it starts to breathe in

def _whip(p):return ramp(p,.32,.68)

_runs={}
def whole(shot,u):
    """filmkit cuts every beat after 5 s. Neighbours with the same action are ONE shot for us: time, camera and overlays run on."""
    from filmkit import core
    from dataclasses import replace
    R=core._REG if hasattr(core,'_REG') else core.registry()
    key=id(R)
    if _runs.get('key')!=key:
        _runs.clear();_runs['key']=key;L=R.shots;i=0
        for left,right in zip(L,L[1:]):
            if left.line['id'][:3]!=right.line['id'][:3]:
                _runs['edge',left.action]='out'
                _runs['edge',right.action]='in'
        while i<len(L):
            j=i
            while j+1<len(L) and L[j+1].action==L[i].action and L[i].action in MOVES:j+=1
            for s in L[i:j+1]:
                if j>i:_runs[s.id,s.start]=L[i].start,L[j].stop
            i=j+1
    run=_runs.get((shot.id,shot.start))
    if not run or shot.action not in MOVES:return shot,u
    from filmkit import film
    return replace(shot,start=run[0],stop=run[1]),u+(shot.start-run[0])/film.current().fps

def kit_move(camera,shot,u):
    shot,u=whole(shot,u)
    g=MOVES.get(shot.action)
    if not g:return camera
    p=clamp(u/shot.duration); e=smooth(p)
    x,y,z=shot.camera
    if g.locked:return dict(camera,cx=x,cy=y,z=z)
    if g.still:return dict(camera,cx=x,cy=y,z=z*(1+.014*max(0,u-STILL)**2/(max(0,u-STILL)+.6)))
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
    if hasattr(g,'exact'):
        ax,ay,az=g.exact;return dict(camera,cx=x+ax*p,cy=y+ay*p,z=z*az**p)
    dx,dy,zoom=g.pan or (0,0,1.03)
    if getattr(g,'auto',False):
        slow=min(1,shot.duration/3)/z;dx*=slow;dy*=slow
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
    shot,u=whole(shot,u)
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
    light_world(c,int(shot.line['id'][1:3]),g)
    if g.mem:
        rect(c,0,0,1920,1080,'ffcf72',.13)
        for i in range(9):
            c.rectangle(-20,-20,1960,1120);c.set_source_rgba(1,.95,.82,.17);c.set_line_width(170-17*i);c.stroke()


def lace_overlay(c,shot,u):
    shot,u=whole(shot,u)
    g=MOVES.get(shot.action)
    if not g:return
    mode=g.transition if g.transition is not None else _runs.get(('edge',shot.action))
    if mode:
        chapter=int(shot.line['id'][1:3])
        incoming=mode=='in'
        boundary=chapter-int(incoming)
        phase=(u if incoming else u-shot.duration)/min(.55,shot.duration)
        if 1<=boundary<=7 and abs(phase)<1:      # screen pixels: in camera coordinates a strip stayed uncovered
            c.save();c.identity_matrix();bridge(c,boundary,phase);c.restore()

def light_world(c,chapter,g=None):
    n=chapter-1
    rect(c,0,0,1920,1080,WORLD[n],.045)
    for r,k in ((1500,1.),(900,.8)):
        q=cairo.RadialGradient(-60,-120,10,-60,-120,r);col=LIGHT[n]
        rgb=[int(col[j:j+2],16)/255 for j in (0,2,4)]
        q.add_color_stop_rgba(0,*rgb,LIGHT_A[n]*k);q.add_color_stop_rgba(1,*rgb,0)
        c.set_source(q);c.paint()

class F:
    def __init__(f,s,g):
        f.s,f.g,f.t,f.p,f.T,f.id=s,g,s.u,min(1,s.u/s.length),s.t,s.shot.line['id']
        f.put=s.put
    def live(f,**kw):
        if getattr(f,'_live',False):return
        f._live=True
        places=owner(f.s.stage)
        if places and hasattr(places,'live'):
            places.live(f.s,**{k:(v(f) if callable(v) else v) for k,v in {**f.g.live,**kw}.items()})
    def crowd(f,*args,**kw):
        if len(args)<10:kw.setdefault('people',P.CITY)
        return f.s.crowd(*args,**kw)
    def u(f,a=0,b=1):return ramp(f.p,a,b)
    def k(f,y):return f.s.scale(y)
    def word(f,w,n=0):
        """seconds since the word (negative before it)"""
        hit=[a for a,_,x in f.s.shot.line['words'] if x.lower().strip('.,!?…\'"')==w.lower()]
        if len(hit)<=n:raise KeyError(f"{f.id}: word '{w}' is not in the line: {f.s.shot.line['text']}")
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
            rim=(':night' in f.s.stage or ':dusk' in f.s.stage) and who in ('BEN','RUFUS',"MUM","RUBY","GIRL","BO","BERTRAM")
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
    def rigs(f,rb,rr,girl='RUFUS'):
        f.s.rigs['BEN']=rb
        if rr and girl:f.s.rigs[girl]=rr
    def sit(f,who,seat,move='sofa',d=None,over=None,after=None,name=None,**kw):
        if d:kw['d']=d
        f.s.seat(who,move,seat,over={**f.face(name or who,who),**(over or {})},after=after,**kw)
    def town(f,places,move='idle',d=1,seed=0,who=None,z=None,walk=None,**pose):
        """places = [(x, y)...]. Mixed people of the town, each with an own clock."""
        cast=who or P.CITY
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
def ride(who,x0,y,cy,move='walk',speed=1,lead=0,stage='ek_bridge'):
    """camera that goes with OVER / GX"""
    k=SL.ppm(STAGE(stage),y)/K.PPM
    return chase(x0,cy,speed,1,move,lead,k,who)
def held(thing,hand='r',m=1,**kw):
    """after= hook: one small thing in a round hand"""
    def go(c,r):
        x,y=r['hands'][hand][:2];h=r['h']
        if callable(thing):thing(c,x,y,h*m,**kw)
        else:getattr(T,thing)(c,x,y,h*m/K.CAST[r['who']]['body']['height'],**kw)
        import la_hands;la_hands.grasp(c,r.get('who','BEN'),r,hand)
    return go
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

def SIDE(f,left='BEN',right='RUFUS',x=1760,y=1190,gap=1.06,L=None,R=None,table=None):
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
                  lean=.026*sin(2.1*f.t+d),face_roll=.014*sin(2.1*f.t+d))
        pose.update(f.face(who,who))
        pose.update(opts or {})
        # A straight-on speaker has free space on the outside of the pair.
        facing=-d if pose.get('face_yaw')==0 else d
        f.on(who,(xx,yy),pose.pop('move','sofa'),pose.pop('d',facing),z=y,k=k,**pose)
    top=y-.59*m
    f.put(y+1,lambda c:_table(c,x,top,m))
    if table:f.put(y+2,lambda c:table(c,x,top+.10*m,m))

def LOOKUP(f,left='BEN',right='RUFUS',x=1200,y=1190,gap=1.06,L=None,R=None):
    """Shorter at camera left by default. Both eye lines follow the actual heights."""
    m=f.k(y)*K.PPM
    for who,other,d,opts in ((left,right,1,L),(right,left,-1,R)):
        dy=(K.height(who)-K.height(other))/K.PPM
        pose=dict(face_yaw=.39*d,look=(.62*d,max(-.85,min(.85,dy*1.45/gap))))
        pose.update(opts or {})
        f.on(who,(x-d*gap*m/2,y),pose.pop('move','idle'),d,**pose)

def LOOKDOWN(f,left='RUFUS',right='BEN',**kw):
    return LOOKUP(f,left,right,**kw)

def WALK2(f,left='BEN',right='RUFUS',x=1200,y=1190,gap=1.06,L=None,R=None,d=1,speed=1,move='walk',end=None):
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
    left=left or ('RUFUS' if fn==LOOKDOWN else 'BEN')
    right=right or ('BEN' if fn==LOOKDOWN else 'RUFUS')
    m=SL.ppm(STAGE(stage),y);k=m/K.PPM
    walking=fn==WALK2
    if x is None:x=1200-490*d if walking else 1200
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
        opt.update(table=table)
        cy=y-1.13*m
        w=4.10*m
    else:
        cy=y-.78*(high+low)/2
        w=max(2.68*m,(1.19*high-.49*low)*2.15)
    kw.setdefault('pan',(0,0,.98))
    return S(stage,V(x,cy,width or max(w,(gap+1.25)*m)),lambda f:fn(f,left,right,**opt),**kw)

def phrases(lid,text,groups=None):
    """Optional word counts keep short sentences whole on a particular angle."""
    if groups:
        rest=text.split()
        for size in groups:
            yield rest[:size]
            rest=rest[size:]
        if rest:yield rest
        return
    # lead 2 Jan: a sentence of up to eight words stays whole; a longer one splits once, at a comma or near its middle
    sentence=[]
    def split(w):
        if len(w)<=8:return [w]
        good=[i+1 for i,x in enumerate(w) if x.endswith((',',';',':')) and 2<i+1<len(w)-2]
        k=min(good or [len(w)//2],key=lambda i:abs(i-len(w)/2))
        return split(w[:k])+split(w[k:])
    for word in text.split():
        sentence.append(word)
        if word.endswith(('.','!','?','…')):
            yield from split(sentence)
            sentence=[]
    if sentence:yield from split(sentence)

# Screen space centres checked against all heads across the entire line.
# Only override shots where the nearest clear slot changes mid-sentence.
BUBBLE_AT={}      # a chapter may pin one bubble: BUBBLE_AT['c07_c4']=(x,y,letter size) in screen pixels

def TALKBOX(c,shot,t,speaker,rigs):
    """One spoken phrase at a time, using filmkit's aligned word counter."""
    from filmkit import core
    import ifnlib as I
    ln=shot.line
    if t<ln['t0']:return
    n=core._aligned_visible(ln,t)[0]
    if not n:return
    for words in phrases(ln['id'],ln['text'],getattr(MOVES.get(shot.action),'bubble_groups',None)):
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
        def clear(x,y,w,h):
            return all(hypot(max(0,abs(x-a)-w/2),max(0,abs(y-b)-h/2))>=1.24*z+8
                       for a,b,z in [(px,py,r),*heads])
        pin=shot.action if shot.action in BUBBLE_AT else ln['id']      # 'c04_r3_a1' pins one angle, 'c04_r3' the whole line
        if pin in BUBBLE_AT:
            x,y,size=BUBBLE_AT[pin]
            w,h=core._bubble_box(c,text,size,660)
            if clear(x,y,w,h):return x,y,w,h,size,660
        for size in (64,58,52,46,40,36):
            for wrap in (660,430,285):
                w,h=core._bubble_box(c,text,size,wrap)
                slots=[(side,-.56),(side,0),(side,.7),(0,-1),
                       (.34,-1),(-.34,-1),(0,1),(side,-1),(-side,-1)]
                for dx,dy in slots:
                    x=max(w/2+26,min(1894-w/2,px+dx*(w/2+1.55*r)))
                    y=max(h/2+26,min(1054-h/2,py+dy*(h/2+1.5*r)))
                    if any(hypot(max(0,abs(x-a)-w/2),max(0,abs(y-b)-h/2))<1.24*z+8
                           for a,b,z in [(px,py,r),*heads]):continue
                    return x,y,w,h,size,wrap
        for size in (42,36,30,26):
            for wrap in (480,320):
                w,h=core._bubble_box(c,text,size,wrap)
                for y in range(int(h/2+28),int(1054-h/2),24):
                    for x in range(int(w/2+28),int(1894-w/2),24):
                        if clear(x,y,w,h):return x,y,w,h,size,wrap
    slot=fit()
    fade=getattr(MOVES.get(shot.action),'bubble_fade',None)
    if fade:c.push_group()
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
        if any(hypot(ax+(tip[0]-ax)*j/12-a,ay+(tip[1]-ay)*j/12-b)<1.08*z+24
               for a,b,z in heads for j in range(13)):
            tip=(ax,ay)
        # Expose the actual tip to motion QA, clip the stock downward tail.
        c.save();I.rrect(c,x-w/2-1.5,y-h/2-1.5,w+3,h+3,15.5);c.clip()
        I.bubble(c,text,n,x,y,tip,6,size,wrap)
        c.restore()
        c.move_to(ax-vx,ay-vy);c.line_to(*tip)
        c.line_to(ax+vx,ay+vy)
        c.set_source_rgb(1,1,1);c.fill_preserve()
        c.set_source_rgb(.1,.1,.12);c.set_line_width(2.5);c.stroke()
    if fade:
        c.pop_group_to_source()
        c.paint_with_alpha(fade((t-shot.start/core._fps())/shot.duration))
    c.restore()

speech=TALKBOX

from copy import copy
from math import hypot
from la_core import dk,lt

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
    cast=people or P.CITY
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
        else:f.on(who,(x,y),opts.pop("move","idle"),d,t=f.t+.34*i,**opts)
def val(x,f,i=None):
    """number, (u0,u1[,height]) ramp, or callable(f)"""
    if callable(x):return x(f)
    if isinstance(x,(tuple,list)):return ramp(f.p,x[0],x[1])*(x[2] if len(x)>2 else 1)
    return x
def mix(a,b,u):return a+(b-a)*u
def has(c_or_mod,name):return hasattr(c_or_mod,name)
_probe={}
def rig_of(who,y=1000,k=1,d=1,move='idle',**pose):
    """joints without a picture (for framings)"""
    key=(who,y,k,d,move,repr(sorted(pose.items())))
    if key not in _probe:
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,8,8)
        _probe[key]=P.person(cairo.Context(s),who,0,y,.3,d,k,move,**pose)
    return _probe[key]

# ---- soft focus -------------------------------------------------------------
def _gauss(small,r):
    """blurred copy of a small ARGB32 surface"""
    from PIL import Image,ImageFilter
    small.flush();w,h,st=small.get_width(),small.get_height(),small.get_stride()
    im=Image.frombuffer('RGBA',(w,h),bytes(small.get_data()),'raw','RGBA',st,1).filter(ImageFilter.GaussianBlur(r))
    return cairo.ImageSurface.create_for_data(bytearray(im.tobytes()),cairo.FORMAT_ARGB32,w,h,w*4)
def _paint_up(c,o,k,a=1):
    c.scale(k,k);c.set_source_surface(o,0,0);c.get_source().set_filter(cairo.FILTER_BILINEAR);c.get_source().set_extend(cairo.EXTEND_PAD);c.paint_with_alpha(a)
def soften(c,r):
    """blur everything painted so far. r = radius in screen px (0..40)."""
    if r<.6:return
    t=c.get_group_target();c.save();c.identity_matrix()
    o=cairo.ImageSurface(cairo.FORMAT_ARGB32,480,270);q=cairo.Context(o);q.scale(.25,.25)
    q.set_source_surface(t,0,0);q.get_source().set_filter(cairo.FILTER_GOOD);q.get_source().set_extend(cairo.EXTEND_PAD);q.paint()
    _paint_up(c,_gauss(o,max(.3,r/5)),4,min(1,r/4));c.restore()
def soft_layer(c,paint,r):
    """paint(c) with blur r (its own layer, edges stay soft)"""
    if r<.6:paint(c);return
    o=cairo.ImageSurface(cairo.FORMAT_ARGB32,640,360);q=cairo.Context(o);q.scale(1/3,1/3);q.transform(c.get_matrix());paint(q)
    c.save();c.identity_matrix();_paint_up(c,_gauss(o,r/4),3);c.restore()

def RACK(stage,view,near,far=None,focus=(.35,.6),blur=17,**kw):
    """Rack focus. near(f,c) = thing in front, in 1920x1080 screen px; far(f) = people and room as in S.
    focus = 0 the room is sharp, 1 the near thing is sharp: (u0,u1), (u0,u1,u2,u3) = there and back, or callable(f)."""
    def sharp(f):
        if callable(focus):return clamp(focus(f))
        a=ramp(f.p,focus[0],focus[1])
        return a*(1-ramp(f.p,focus[2],focus[3])) if len(focus)>3 else a
    def paint(f):
        if far:far(f)
        q=sharp(f)
        f.put(2900,lambda c:soften(c,blur*q))
        def front(c):
            c.save();c.identity_matrix()
            soft_layer(c,lambda x:near(f,x),blur*(1-q));c.restore()
        f.put(3000,front)
    return S(stage,view,paint,**kw)
def CROSS(now,then,view,paint_now,paint_then,order='NON',pan=(0,0,1.06),**kw):
    """Cross-cut of one picture in two times: the same camera goes on through all cuts. N = now, O = old (brown-gold).
    *CROSS(...) gives len(order) shots: line(globals(), lid, *CROSS(...), cues=[len-1 cues])."""
    out=[];n=len(order);dx,dy,z=pan
    for i,o in enumerate(order):
        old=o.upper()=='O';stage=STAGE(then if old else now)
        X,Y,Z=SL.camera(stage,_view(stage,view)) if isinstance(view,str) else view
        a,b=i/n,(i+1)/n;za,zb=1+(z-1)*a,1+(z-1)*b
        g=S(stage,(X+dx*a,Y+dy*a,Z*za),paint_then if old else paint_now,mem=old,**kw)
        g.exact=(dx/n,dy/n,zb/za);out.append(g)
    return out

def OTS(stage,back,face,view=None,*,side=1,x=1200,y=1120,gap=1.3,BACK=None,FACE=None,behind=None,blur=5,**kw):
    """Over the shoulder of `back` (dark and soft in front, side 1 = right edge) at the face of `face`, who fills about half of the picture height."""
    real=STAGE(stage);k=SL.ppm(real,y)/K.PPM;rf=rig_of(face,1000,1,side);q=K.height(face,k)/rf['h']
    hx,hy,R=x+rf['head'][0]*q,y+(rf['head'][1]-1000)*q,rf['head'][2]*q
    w=R*2/.46*1920/1080;rb=rig_of(back,1000,1,-side)
    def paint(f):
        if behind:behind(f)
        p=dict(motion_yaw=.28*side,face_yaw=.34*side,look=(.45*side,max(-.8,min(.8,(K.height(face)-K.height(back))/K.PPM*1.3))));p.update(FACE or {})
        f.on(face,(x,y),p.pop('move','idle'),side,**p)
        def front(f,c):
            H=1000/(rb['head'][2]/rb['h'])*.34
            bx=1920*(.5+.47*side);by=640-(K.height(back)-K.height(face))/K.PPM*420
            qb=H/rb['h'];o=dict(no_shadow=True);o.update(BACK or {});mv=o.pop('move','idle')
            def body(x):f.s.rigs[back]=P.person(x,back,bx,by-(rb['head'][1]-1000)*qb,f.t,-side,H/K.height(back),mv,view='back',**o)
            soft_layer(c,body,blur)
        f.put(2900,lambda c:sheet(f,c,front,True))
    kw.setdefault('pan',(18*side,0,1.03))
    g=S(stage,view or V(hx+side*.10*w,hy+.10*R,w),paint,**kw)
    return g
from math import atan2

cut=line
def beat(*args,**kw):
    from filmkit.chapters import beat as raw
    return raw(*args,**kw)

BR='ek_bridge'
def _scale(stage,y):return SL.ppm(STAGE(stage),y)/K.PPM

def SHOE(big='RUFUS',small='BEN',stage=BR,tie=(.08,.9),big_d=-1,*,x=1200,y=1100,BIG=None,SMALL=None,**kw):
    """x marks the knot. big_d is the facing of the crouching actor."""
    k=_scale(stage,y);h=K.height(big,k);s=K.height(small,k);d=big_d
    high=max(s*1.16,h*.795)
    def paint(f):
        p=clamp(val(tie,f));a=.052*s
        opts=dict(look=(.42*-d,.83),motion_yaw=-.66*d,face_yaw=-.46*d,
                  ankles=dict(zip('lr',sorted([(.069*d,-.0385),(-.189*d,-.0385)]))))
        opts.update(SMALL or {})
        f.on(small,(x+.198*d*s,y),opts.pop('move','idle'),-d,k=k,**opts)
        space=.05*h+.028*h*ramp(p,.78,.99)+.014*h*sin(6*pi*p)
        lift=.023*h*sin(3*pi*p)
        reach={l:(.486*d+i*space/h,(-a-.018*h+i*lift)/h) for l,i in zip('lr',(-1,1))}
        b=dict(root_y=K.CAST[big]['body']['leg_len_ratio']-.158,lean=.73*d,face_roll=-.24*d,
               motion_yaw=.88*d,face_yaw=.54*d,look=(.19*d,.93),emo='focused',reach=reach,arms_front=True,
               ankles={'l':(-.22*d,-.048),'r':(.14*d,-.0385)},knees={'l':(-.025*d,-.043),'r':(.19*d,-.205)},
               foot_roll={'l':d*.95,'r':0})
        b.update(BIG or {})
        f.on(big,(x-.486*d*h,y),b.pop('move','idle'),d,k=k,z=y+1,**b)
        def lace(c):
            r=f.s.rigs[big]
            for hand in 'lr':
                xx,yy=r['hands'][hand][:2]
                _cord(c,[(x,y-a),(mix(x,xx,.55),mix(y-a,yy,.55)-.022*h),(xx,yy)],.009*h)
                _grasp(c,big,r,hand)
            if hasattr(T,'knot'):T.knot(c,x,y-a,.17*s,p)
            else:_loops(c,x,y-a,.09*s,p)
        f.put(y+2,lace)
    kw.setdefault('pan',(0,0,.98))
    return S(stage,V(x-.075*d*h,y-.45*high,2.17*high),paint,**kw)

def BACKSTEP(stage=BR,small='BEN',big='RUFUS',*,x=1040,y=1100,gap=1.04,d=1,steps=3,
             feet=False,SMALL=None,BIG=None,**kw):
    k=_scale(stage,y);m=k*K.PPM;h=K.height(big,k)
    def paint(f):
        phase=f.p*steps
        for j,(who,opts) in enumerate(((small,SMALL),(big,BIG))):
            H=K.height(who,k);facing=d*(1-2*j);ankles={}
            for i,l in enumerate('lr'):
                # Each foot has its own support interval in world space.
                n=int(phase);swing=(i==n%2);u=phase-n
                at=n+(smooth(u) if swing else 0)
                at+=(-min(1,n)*(1-smooth(u)) if swing else 0)
                
                ankles[l]=(d*(at-phase)*STEP*m/H+(i-.5)*.078,-.0385-.074*sin(pi*u)*swing)
            pose=dict(ankles=ankles,motion_yaw=.88*facing,face_yaw=.63*facing,
                      look=(.62*facing,.6 if j else -.6),root_y=.01*cos(2*pi*phase),
                      la=-.25+.35*cos(pi*phase),ra=.25-.35*cos(pi*phase))
            pose.update(opts or {})
            f.on(who,(x+d*m*((j-.5)*gap+phase*STEP),y),'idle',facing,k=k,**pose)
    cy=y-(.092 if feet else .55)*h
    g=S(stage,V(x,cy,(1.13 if feet else 2.42)*h),paint,**kw)
    g.follow=lambda u,dur:(x+d*m*STEP*steps*u/dur,cy)
    return g

def CHAIN(f,people,y,t,crawl=0,pull=0,*,x=1200,d=-1,k=None,above=False,distance=None,poses=None,z=None):
    """x is the first grip, list runs from reaching person to bank. Return grip and boot centres."""
    k=k or f.k(y);m=k*K.PPM
    travel=clamp(val(crawl,f))
    x+=d*(.52*m*travel+(4*m if distance is None else distance)*val(pull,f))
    links=[]
    for i,who in enumerate(people):
        H=K.height(who,k);bounce=.008*sin(5*t-i)
        # Contract between the fixed grips, so a crawl propagates down the row.
        tuck=.051*sin(pi*travel)*sin(4*pi*travel-.67*i)
        reach=.708-tuck
        legspan=.355+tuck
        grip=x;hip=x-d*reach*H;x=hip-d*legspan*H
        links.append((grip,x))
        opts=(poses or {}).get(who,{})
        name=who if i==0 or who not in people[:i] else who+str(i)
        prev=K.height(people[i-1],k) if i else H
        if above:
            def top(c,who=who,hip=hip,H=H,name=name,opts=opts,bounce=bounce,prev=prev,reach=reach,legspan=legspan):
                c.save();c.translate(hip,y);c.rotate(d*pi/2)
                leg=K.CAST[who]['body']['leg_len_ratio']
                pose=dict(view='back',arms_back=True,motion_yaw=0,no_shadow=True,root_y=0,
                          reach={l:(s*.066*prev/H,-leg-reach) for l,s in zip('lr',(-1,1))},
                          ankles={l:(s*.066,legspan-leg) for l,s in zip('lr',(-1,1))},head_x=bounce)
                r=P.person(c,who,0,leg*H,t,d,k,'idle',**{**pose,**opts})
                def world(point):
                    a,b,*other=point
                    return (hip-d*b,y+d*a,*other)
                for key in ('head','collar','hip'):
                    if key in r:r[key]=world(r[key])
                for key in ('hands','ankles','knees'):
                    r[key]={l:world(pt) for l,pt in r[key].items()}
                r['arms']=[(world(a),world(b),world(w),front) for a,b,w,front in r['arms']]
                r.update(x=hip,floor=y,d=d)
                f.s.rigs[name]=r;c.restore()
            f.put(y if z is None else z,top)
        else:
            pose=dict(lean=d*(1.32+bounce),motion_yaw=d*1.22,face_yaw=.76*d,face_roll=-1.15*d,
                      root_y=K.CAST[who]['body']['leg_len_ratio']-.087,look=(d*.84,-.12),
                      ankles={'l':(-d*legspan,-.055),'r':(-d*legspan,-.082)},
                      knees={'l':(-d*.17,-.05),'r':(-d*.17,-.067)},foot_roll=dict(l=d*1.1,r=d*1.1),
                      reach={'l':(reach*d,-.055*prev/H),'r':(reach*d,-.082*prev/H)},
                      elbows={'l':((.37-tuck)*d,-.042),'r':((.39-tuck)*d,-.055)},emo='focused')
            f.on(who,(hip,y),'idle',d,k=k,t=t,name=name,z=z,**{**pose,**opts})
    return links

def LOWWORLD(stage='ek_whitetown',*,x=1200,y=1100,hero='BEN',people=None,move='idle',d=1,hero_pose=None,**kw):
    k=_scale(stage,y);h=K.height(hero,k)
    def paint(f):
        f.on(hero,(x,y),move,d,k=k,**(hero_pose or {}))
        adults=(people or sorted(P.WHITE,key=K.height,reverse=True))[:4]
        for i,who in enumerate(adults):
            side=1 if i%2 else -1
            clock=f.t+.57*i
            if i>=2:
                f.walk(who,x+side*(2.5+i*.31)*h,x-side*6*h,y-.16*h,d=-side,
                       k=k,z=y-1,name='far'+str(i))
                continue
            # The foreground lane goes past either shoulder of the child.
            # Feet are below the crop. A nearer walker fills more of the frame.
            q=(f.p if i else 1-f.p)
            scale=(1.76+.66*q)*k
            height=K.height(who,scale)
            xx=x+side*(.79+.43*q)*h
            yy=y-.79*h+height*(.32+.22*q)
            def bag(c,r,side=side):
                H=r['h'];a,b=r['hip'][:2]
                box(c,a-.111*H,b-.058*H,.222*H,.041*H,'634035',.01*H,.003*H)
                box(c,a-.023*H,b-.06*H,.046*H,.044*H,'ce9651',.005*H,.003*H)
                lab='l' if side>0 else 'r'
                a,b=r['hands'][lab][:2];w=H*.14
                stroke(c,[(a-w*.3,b+w*.6),(a,b),(a+w*.3,b+w*.6)],'603c33',w*.08)
                box(c,a-w*.5,b+w*.42,w,w*.81,'ad6439',w*.14,w*.04)
                box(c,a-w*.12,b+w*.6,w*.24,w*.22,'eda94b',w*.04,w*.02)
                _grasp(c,r['who'],r,lab)
            f.on(who,(xx,yy),'idle',side,k=scale,t=clock,motion_yaw=.16*side,
                 root_y=.009*cos(14*clock),la=(-.17+.23*sin(7*clock),-.18),ra=(.17-.23*sin(7*clock),.18),
                 knees={l:(sign*.073,-.21+sign*.054*sin(7*clock)) for l,sign in zip('lr',(-1,1))},
                 reach={'l' if side>0 else 'r':(-.126*side,-.45+.014*sin(clock*7))},
                 z=1800+i,name='pass'+str(i),after=bag)
    return S(stage,V(x,y-.79*h,2.03*h),paint,**kw)

def CARRY(stage='ek_whitetown',hero='BEN',people=None,*,x=1200,y=1140,d=1,HERO=None,**kw):
    pair=people or sorted(P.WHITE,key=K.height,reverse=True)[:2]
    k=_scale(stage,y);H=K.height(hero,k)
    seat=min(.65*K.height(who,k) for who in pair[:2])
    def paint(f):
        for i,who in enumerate(pair[:2]):
            side=2*i-1;h=K.height(who,k)
            f.on(who,(x+side*.322*H,y),'idle',d,k=k,emo='happy',name='carrier'+str(i),
                 motion_yaw=0,face_yaw=.21*side,root_y=.65-seat/h,
                 reach={('l' if side>0 else 'r'):(-side*.15*H/h,(-seat+.17*H)/h)})
        f.on(hero,(x,y-seat+M.SOFA_SEAT(hero)*H),'sofa',d,k=k,z=y+2,**dict(dict(no_shadow=True,emo='happy',
             lean=.04*sin(4*f.t),motion_yaw=0,face_yaw=.18*d,ankles={'l':(-.17,-.02),'r':(.17,-.02)},
             reach={'l':(-.164,-.76+.03*sin(6*f.t)),'r':(.164,-.76-.03*sin(6*f.t))}),**(HERO or {})))
    kw.setdefault('air',True)
    return S(stage,V(x,y-seat-.18*H,2.97*H),paint,**kw)

def DOMINO(f,x=500,y=1130,n=8,gap=190,h=410,progress=None,d=1,z=1300):
    p=f.p if progress is None else val(progress,f)
    def posts(c):
        for i in reversed(range(n)):
            a=ramp(p*(n+2)-i,0,3)
            c.save();c.translate(x+i*gap*d,y);c.rotate(d*a*1.47)
            box(c,-.09*h,-h,.18*h,h,'674535',5,5)
            for j in range(4):stroke(c,[((j-2)*.033*h,-h*.96),((j-2)*.032*h,0)],'92603c',.012*h)
            for s in (.13,.77):box(c,-.1*h,-s*h,.2*h,.06*h,'49454a',3,3)
            box(c,-gap*.49,-h,gap*.98,.08*h,'b57849',3,4);c.restore()
            oval(c,x+i*gap*d,y,.14*h,.024*h,'abccc0',0)
    f.put(z,posts)

def _petals(x,y,r,p):
    for i,angle in enumerate((3.48,-pi/2,-.34)):
        a=r*ramp(p,.22*i,.56+.22*i)
        yield [(x+a*(sin(u/2)**2*cos(angle)-.45*sin(u)*sin(u/2)*sin(angle)),
                y+a*(sin(u/2)**2*sin(angle)+.45*sin(u)*sin(u/2)*cos(angle))) for u in (j*pi/32 for j in range(65))]

def _cord(c,path,w):
    for col,weight in (('483744',1.25),('d4d8dd',1),('fffcf1',.74)):
        stroke(c,path,col,w*weight)

def _loops(c,x,y,r,p):
    for path in _petals(x,y,r,p):_cord(c,path,.102*r)
    oval(c,x,y,.108*r,.084*r,'fff8e7',.016*r)

def bridge(c,b,p):
    """p = -1..0 on the old picture, 0..1 on the new one."""
    x,y=960,665
    scale=1+15*ramp(p,.04,.96)
    r=455*scale
    tie=ramp(p,-.62,-.02)
    y+=.52*(r-455)
    if p>-.35:
        c.save()
        c.rectangle(-1,-1,1922,1082)
        for path in _petals(x,y,r,tie):
            c.move_to(*path[0])
            for pt in path[1:]:c.line_to(*pt)
            c.close_path()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.set_source_rgba(48/255,35/255,56/255,ramp(p,-.35,0));c.fill();c.restore()
    progress=ramp(p,-1,-.59)
    path=[]
    for i in range(91):
        u=progress*i/90
        path.append((x+1130*(2*u-1),y+tie*210*scale*(2*u-1)**2+43*sin(5.625*u+p*9)*(1-ramp(p,-.85,-.61))))
    _cord(c,path,36*scale)
    if tie:_loops(c,x,y,r,tie)
