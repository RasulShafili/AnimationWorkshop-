"""Room Nine shot vocabulary (daisy). Manual: KIT.md.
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

P=optional('dy_people')
T=optional('dy_things')
A=optional('dy_placesA')
B=optional('dy_placesB')
C=optional('dy_placesC')
STANDIN=not hasattr(P,'person')
if STANDIN:                                   # only while dy_people.py is missing
    for who,h,base,top in [('BEN',1.74,'BEN','2879dc'),('CROW',2.06,'X40:elder:m','221f28'),('CROW7',1.20,'X9:kid:m','6b4a32'),
            ('REMY',1.70,'X17:teen:m','2f9e5b'),('DOT',1.14,'X8:kid:f','e04a3a'),('PLUM',1.58,'X32:adult:f','7a3b6b'),
            ('LENA',1.66,'X17:teen:f','f0c330'),('FOREMAN',1.78,'X45:adult:m','f07f2a'),('NEWGIRL',1.60,'X21:teen:f','9a9a9a')]:
        if who not in K.CAST:K.add(who,base)
        K.CAST[who].update(top=top,body=dict(K.CAST[who]['body'],height=h))
        K.HEIGHT[who]=K.M(h)
    P=SimpleNamespace(person=standin,KIDS=K.crowd(28,seed=13),CITY=K.crowd(40,seed=7,ages=('adult','elder')))
if not hasattr(P,'CITY'):P.CITY=getattr(P,'TOWN',P.KIDS)
if not hasattr(P,'speech_rigs'):
    from contextvars import ContextVar
    P.speech_rigs=ContextVar('speech_rigs',default=None)

# ---- stages: while a place is not drawn yet a library set stands in
_LIKE=dict(dy_room9='classroom',dy_room9_old='classroom',dy_corridor='hallway',dy_tower_in='attic',dy_front='school_front',dy_air='city_street',
    dy_city='city_street',dy_road='city_street',dy_street='house_street',dy_canteen='cafeteria',dy_hill='house_street:night',dy_hall='living_room:night',
    dy_empty='living_room:night',dy_home='kitchen',dy_remy='house_street:dusk',dy_bus='city_street')
def owner(stage):
    """places module that draws this stage, or None"""
    key=SL.parse(stage)[0] if STAGE(stage)==stage else stage.split(':')[0]
    for m in (A,B,C):
        if key in getattr(m,'sets',{}) or key in getattr(m,'views',{}):return m
def STAGE(stage):
    if not stage.startswith('dy_'):return stage
    key=stage.split(':')[0].split('+')[0]
    if any(key in getattr(m,'sets',{}) or key in getattr(m,'views',{}) for m in (A,B,C)):return stage
    for name in (_LIKE.get(key,'living_room'),'living_room'):
        try:SL.camera(name,'medium');return name
        except Exception:pass
def _view(stage,view):
    if not isinstance(view,str):return view
    try:SL.camera(stage,view);return view
    except Exception:
        if stage.startswith('dy_'):raise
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
                 push=False,whip=None,tilt=0,shake=False,parallax=None,transition=False,locked=False,still=False,spin=0,bubble_at=None):
        stage=STAGE(stage);view=_view(stage,view)
        g.locked=locked;g.still=still
        g.spin=spin
        g.bubble_at=bubble_at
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
WORLD=('7fa596','4b5fa8','f3c27a','cfe4f2','8f96a3','f0a04a','ffe0a0','ffc25e')     # wash of the chapter
LIGHT=('dff5e6','ffd27a','ffe2a6','f2fbff','d9dde6','ffb45c','fff0c4','ffd98a')     # its light, from the window side (upper left)
LIGHT_A=(.16,.10,.20,.20,.10,.15,.20,.26)
AUTO=((0,0,1.035),(46,0,1.03),(0,0,.97),(-46,0,1.03),(0,-16,1.035))                # default camera moves (plate px at 1920 wide)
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

    if g.transition:
        chapter=int(shot.line['id'][1:3])
        incoming=g.transition=='in'
        boundary=chapter-int(incoming)
        phase=(u if incoming else u-shot.duration)/min(.55,shot.duration)
        if 1<=boundary<=7 and abs(phase)<1:bridge(c,boundary,phase)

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
            rim=(':night' in f.s.stage or ':dusk' in f.s.stage) and who in ('BEN','REMY','DOT','PLUM','CROW','LENA')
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
    def rigs(f,rb,rr,girl='REMY'):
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
def ride(who,x0,y,cy,move='walk',speed=1,lead=0,stage='dy_room9'):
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

def SIDE(f,left='BEN',right='REMY',x=1760,y=1190,gap=1.06,L=None,R=None,table=None):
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

def LOOKUP(f,left='BEN',right='REMY',x=1200,y=1190,gap=1.06,L=None,R=None):
    """Shorter at camera left by default. Both eye lines follow the actual heights."""
    m=f.k(y)*K.PPM
    for who,other,d,opts in ((left,right,1,L),(right,left,-1,R)):
        dy=(K.height(who)-K.height(other))/K.PPM
        pose=dict(face_yaw=.39*d,look=(.62*d,max(-.85,min(.85,dy*1.45/gap))))
        pose.update(opts or {})
        f.on(who,(x-d*gap*m/2,y),pose.pop('move','idle'),d,**pose)

def LOOKDOWN(f,left='REMY',right='BEN',**kw):
    return LOOKUP(f,left,right,**kw)

def WALK2(f,left='BEN',right='REMY',x=1200,y=1190,gap=1.06,L=None,R=None,d=1,speed=1,move='walk',end=None):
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
    left=left or ('REMY' if fn==LOOKDOWN else 'BEN')
    right=right or ('BEN' if fn==LOOKDOWN else 'REMY')
    m=SL.ppm(stage,y);k=m/K.PPM
    walking=fn==WALK2
    if x is None:x=1200-490*d if walking else (1760 if fn==SIDE and stage.startswith("dy_canteen") else 1200)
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
        if stage.startswith("dy_canteen"):pass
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
    words=[]
    for word in text.split():
        words.append(word)
        if word.endswith(('.','!','?','…')) or (len(words)==3):
            yield words
            words=[]
    if words:yield words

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
        pin=getattr(MOVES.get(shot.action),'bubble_at',None) or BUBBLE_AT.get(ln['id'])
        if pin:
            x,y,size=pin
            w,h=core._bubble_box(c,text,size,660)
            return x,y,w,h,size,660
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
        # no free slot beside the head: the place of the picture that is farthest from every face
        size,wrap=40,430
        w,h=core._bubble_box(c,text,size,wrap)
        free=lambda q:min(hypot(max(0,abs(q[0]-a)-w/2),max(0,abs(q[1]-b)-h/2))-1.2*z for a,b,z in [(px,py,r),*heads])
        x,y=max(((X,Y) for X in (w/2+30,960,1890-w/2) for Y in (h/2+30,540,1050-h/2)),key=free)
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
        else:
            if m=='knock':
                opts.setdefault('knock',f.p)
                m='knock_with'
            f.on(who,(x,y),opts.pop('move','knock_with' if m=='knock_with' else 'idle'),
                 d,t=f.t+.34*i,mood=m,**opts)


# =====================================================================  daisy: the pictures of this film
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

# ---- THE RAISED HAND ----------------------------------------------------------
HAND_H=1230        # height on the screen of a person with Ben's head; long bodies with a small head (Crow) come a little closer: the faces match
HAND_HEAD=(985,640)# the middle of the head on the screen
EAR=.55
def hand_path(who,h,d=1,wobble=0.,rig=None):
    """(reach, elbow) of the raising arm: 0 beside the body, .55 at the ear, 1 straight up beside the head. Units of body height.
    The arm is on the side of the camera and the face looks away from it: the hand never covers the face."""
    r=rig or rig_of(who,motion_yaw=.19*d,face_yaw=.62*d)
    H=r['h'];hx=r['head'][0]/H*d;hy=(r['head'][1]-1000)/H;R=r['head'][2]/H
    sx=-.40*K.CAST[who]['body']['shoulder_w'];sh=(r['collar'][1]-1000)/H+.054
    pts=[(0,(sx-.06,sh+.312)),(.20,(sx-.165,sh+.235)),(.38,(sx-.235,sh+.07)),(EAR,(hx-.90*R,hy+.16*R)),
         (.72,(hx-1.34*R,hy-.45*R)),(1,(min(hx-1.20*R-.012,sx-.02),min(hy-1.72*R,sh-.335)))]
    for (a,p),(b,q) in zip(pts,pts[1:]):
        if h<=b:
            w=smooth((h-a)/(b-a)) if EAR in (a,b) else clamp((h-a)/(b-a))
            x,y=mix(p[0],q[0],w),mix(p[1],q[1],w);break
    else:x,y=pts[-1][1]
    if wobble:x+=.012*sin(wobble);y+=.016*cos(wobble)
    dx,dy=x-sx,y-sh;L=max(.01,hypot(dx,dy));bow=max(.016,(max(0,.160**2-(L/2)**2))**.5)
    nx,ny=dy/L,-dx/L                                        # the elbow hangs: beside the body first, then below and behind the hand
    return (d*x,y),(d*((sx+x)/2+nx*bow),(sh+y)/2+ny*bow)
def _glow(c,x,y,r,a,col='fff3c8'):
    for q,k in ((1,.30),(.55,.34),(.28,.30)):halo(c,x,y,r*q,r*q,col,a*k)
def HAND(who,stage='dy_room9_row',up=(.12,.62),*,x=1250,y=1130,d=1,scratch=None,light=.75,sit=False,emo=None,look=None,z=2400,
         window=False,bg=None,front=None,back=None,still=False,**kw):
    """THE side camera of the raised hand: the head always at HAND_HEAD, the body always HAND_H px high.
    up = height 0..1 (ear .55): (u0,u1[,height]), number or callable(f). scratch = (u0,u1) he scratches instead.
    window=True: the arm comes out of the round tower window. back(f)/front(f,c) more people or things. pose words go to P.person."""
    opts={q:kw.pop(q) for q in list(kw) if q not in ('size','pan','track','mem','air','live','dlg','push','whip','tilt','shake','parallax','transition','locked')}
    move=opts.pop('move','idle')
    if who=='CROW' and 'emo' not in opts and emo is None:opts.setdefault('child',True)     # open, worried eyes: a boy of seven
    if who=='REMY' and window:opts.setdefault('tower',True);opts.setdefault('scarf',False)
    base=dict(motion_yaw=.19*d,face_yaw=(.38 if who in ('CROW','CROW7') else .62)*d,arms_front=True)     # Crow: both eyes, else worried brows read as angry
    real=STAGE(stage) if not window else 'living_room'
    k=SL.ppm(real,y)/K.PPM
    r=rig_of(who,1000,1,d,move,**{**base,**{q:v for q,v in opts.items() if not callable(v)}})
    HS=HAND_H*max(.9,min(1.45,(.15*r['h']/r['head'][2])**.65))
    H=K.height(who,k);s=H/r['h'];zoom=HS/H
    hx,hy=x+r['head'][0]*s,y+(r['head'][1]-1000)*s
    cx,cy=hx+(960-HAND_HEAD[0]*1. if d>0 else 960-(1920-HAND_HEAD[0]))/zoom,hy+(540-HAND_HEAD[1])/zoom
    other,lead=M.lead(d)                        # the arm on the camera side
    def person(f,c,xx,yy,kk):
        h=clamp(val(up,f));w=0.
        if scratch:
            on=ramp(f.p,scratch[0]-.05,scratch[0])*(1-ramp(f.p,scratch[1],scratch[1]+.05));w=on*f.t*19
        tremble=.0022*sin(23*f.t)*(h>.93)
        (ax,ay),(ex,ey)=hand_path(who,h,d,w,r)
        p=dict(base);p.update(reach={lead:(ax+tremble,ay),other:(.15*d,-.41)},elbows={lead:(ex,ey)})
        p.update(look=look or (.35*d,-.55*ramp(h,.6,1)))
        if emo:p['emo']=emo
        elif 'emo' not in opts and not opts.get('child'):p['emo']='sad' if h<.9 else 'neutral'
        p.update(f.face(who,who));p.update({q:(v(f) if callable(v) else v) for q,v in opts.items()})
        g=P.person(c,who,xx,yy,f.t,d,kk,move,**p)
        g['d']=d
        return g,h
    def lit(c,g,h,H):
        import la_hands
        a,b=g['hands'][lead][:2]
        la_hands.grasp(c,who,g,lead)
        q=light*(.35+.65*ramp(h,.2,1))
        _glow(c,a,b,.30*H,.62*q)
    def paint(f):
        if bg:bg(f)
        if back:back(f)
        def dim(c):                                     # the room steps back a little, one light falls on the hand
            c.save();c.identity_matrix()
            soften(c,5)
            n=int(f.id[1:3])-1
            rect(c,0,0,1920,1080,dk(WORLD[n],.55),.20)
            px=HAND_HEAD[0]-240 if d>0 else 1920-HAND_HEAD[0]+240
            for w,a in ((330,.07),(200,.09)):
                poly(c,[(px-1000,-60),(px-1000+w*1.3,-60),(px+w,1140),(px-w*.9,1140)],LIGHT[n],0,a*light/.75,False)
            _glow(c,px,210,520,.5*light,LIGHT[n]);c.restore()
        f.put(y-2 if z is None else z-2,dim)
        def go(c):
            g,h=person(f,c,x,y,k)
            lit(c,g,h,H);f.s.rigs[who]=g
        f.put(y if z is None else z,go)
        if front:f.put(2950,lambda c:(c.save(),c.identity_matrix(),front(f,c),c.restore())[0])
    def tower(f,c):
        """from outside: the wall of the tower, the round window, he leans out of it"""
        brick_wall(c,f.t)
        kk=HS/K.height(who);sc=HS/r['h']
        xx,yy=HAND_HEAD[0]-r['head'][0]*sc,HAND_HEAD[1]-(r['head'][1]-1000)*sc
        ox,oy,rad=HAND_HEAD[0]+70,HAND_HEAD[1]+190,350
        oval(c,ox,oy,rad+66,rad+66,'b9a98f',9);oval(c,ox,oy,rad+50,rad+50,'d9cbb0',0)
        for i in range(20):
            a=2*pi*i/20;stroke(c,[(ox+(rad+4)*cos(a),oy+(rad+4)*sin(a)),(ox+(rad+62)*cos(a),oy+(rad+62)*sin(a))],'8d7c66',5)
        oval(c,ox,oy,rad,rad,'2b2733',8)
        c.save();c.arc(ox,oy,rad-4,0,2*pi);c.clip()
        grad(c,ox-rad,oy-rad,2*rad,2*rad,'4a4452','1e1a26')
        for j in range(3):box(c,ox-260+j*190,oy-120-40*(j%2),150,520,'5a4a46',8,5)
        c.restore();oval_ring(c,ox,oy,rad,'6b5b49',10)
        # he leans out: below the middle the window cuts him, above it he is in front of the stone ring
        c.save();c.new_path();c.arc(ox,oy,rad-5,0,pi);c.line_to(ox-rad-60,oy);c.line_to(ox-rad-60,-20);c.line_to(ox+rad+60,-20);c.line_to(ox+rad+60,oy);c.close_path();c.clip()
        g,h=person(f,c,xx,yy,kk);c.restore()
        lit(c,g,h,HS)
        for i in range(26):                                      # old dust in the cold air
            q=(i*.37+f.t*.09*(1+i%3))%1
            oval(c,(i*467)%1920+30*sin(f.t+i),1080-1150*q,3+i%4,3+i%4,'fff6dc',0,.5*(1-abs(2*q-1)))
        if front:front(f,c)
        f.s.rigs[who]=g
    if window:
        g=ins(tower,pan=kw.pop('pan',(0,0,.97)),**kw);g.still=still
    else:
        kw.setdefault('pan',(0,0,.97))
        g=S(stage,(cx,cy,zoom),paint,still=still,**kw)
    return g
def oval_ring(c,x,y,r,col,w):
    c.new_path();c.arc(x,y,r,0,2*pi);c.set_source_rgb(*[int(col[j:j+2],16)/255 for j in (0,2,4)]);c.set_line_width(w);c.stroke()
def poly_clip(c,a,b,w):
    """a capsule from a to b and far beyond b as clip"""
    dx,dy=b[0]-a[0],b[1]-a[1];L=max(1,hypot(dx,dy));ux,uy=dx/L,dy/L;nx,ny=-uy*w,ux*w
    a=(a[0]-ux*w*.2,a[1]-uy*w*.2);b=(b[0]+ux*w*3,b[1]+uy*w*3)
    c.new_path();c.move_to(a[0]+nx,a[1]+ny);c.line_to(b[0]+nx,b[1]+ny);c.line_to(b[0]-nx,b[1]-ny);c.line_to(a[0]-nx,a[1]-ny);c.close_path();c.clip()
def brick_wall(c,t=0,a='a85f4a',b='8e4c3c',ox=0,oy=0,s=1.):
    grad(c,0,0,1920,1080,b,dk(b,.18))
    w,h=168*s,62*s
    for j in range(int(-1),int(1080/h)+2):
        for i in range(-1,int(1920/w)+2):
            q=(i*7+j*13+int(oy//h)*3)%9
            box(c,i*w+(j%2)*w/2+ox%w-w,j*h+oy%h-h,w-7,h-7,(a,lt(a,.08),dk(a,.10),a,lt(a,.13),b,a,dk(a,.05),lt(b,.1))[q],5,0)
    poly(c,[(0,0),(1920,0),(1920,80),(0,620)],'fff0cf',0,.13,False)

# ---- NOSE TO NOSE -----------------------------------------------------------------
def NOSE2NOSE(stage='dy_room9',big='CROW',small='BEN',*,bend=(.05,.55),x=1180,y=1120,gap=.15,d=1,BIG=None,SMALL=None,
              ear=None,back=None,hold=1.,sit=True,**kw):
    """The tall man bends down into the picture until the noses nearly touch. small on the left (d=1), big from the right.
    bend = (u0,u1) or callable 0..1. ear=(u0,u1): his eyes go to the ear for a moment."""
    real=STAGE(stage);k=SL.ppm(real,y)/K.PPM;Hs,Hb=K.height(small,k),K.height(big,k)
    rs=rig_of(small,1000,1,d);q=Hs/rs['h'];hx,hy=x+rs['head'][0]*q,y+(rs['head'][1]-1000)*q;R=rs['head'][2]*q
    low=.18*Hs if sit else 0                                   # he sits: the head is lower, the desk hides the rest
    rb=rig_of(big,1000,1,-d);qb=Hb/rb['h'];Rb=rb['head'][2]*qb
    hip=-.50*Hb
    vx,vy=rb['head'][0]*qb,(rb['head'][1]-1000)*qb-hip         # head seen from the hip
    L=hypot(vx,vy);ang=1.02
    tx,ty=hx+d*(R+Rb+gap*R),hy+low-.30*Rb                      # where his head ends
    def spin(a):return (vx*cos(a)-vy*sin(a),vx*sin(a)+vy*cos(a))
    end=spin(-d*ang);px,py=tx-end[0],ty-end[1]                 # the hip stays where it is; only the upper body comes down
    def paint(f):
        if back:back(f)
        b=val(bend,f);b=b*b*(3-2*b) if callable(bend) else b
        e=ramp(f.p,ear[0],ear[0]+.05)*(1-ramp(f.p,ear[1],ear[1]+.05)) if ear else 0
        s=dict(motion_yaw=.55*d,face_yaw=.72*d,look=(.55*d,-.95+.95*b),emo='scared',reach={'l':(-.13,-.44),'r':(.13,-.44)},
               lean=-.05*d*b,face_roll=-.05*d*b,arms_front=True)
        s.update(f.face(small,small));s.update(SMALL or {})
        f.on(small,(x,y+low),s.pop('move','idle'),d,z=y,k=k,**s)
        def go(c):
            a=-d*ang*b
            g=dict(motion_yaw=-.95*d,face_yaw=-.86*d,emo='neutral',blink=.36,look=(-.55*d-.25*d*e,.42*(1-e)-.05*e),no_shadow=True,
                   face_roll=-.80*a,reach={'l':(.16*d,-.50),'r':(.15*d,-.49)},arms_back=True)
            g.update(f.face(big,big));g.update(BIG or {})
            mv=g.pop('move','idle')
            c.save();c.translate(px,py);c.rotate(a)
            r=P.person(c,big,0,-hip,f.t,-d,k,mv,**g);c.restore()
            m=cairo.Matrix();m.translate(px,py);m.rotate(a)
            r['head']=(*m.transform_point(*r['head'][:2]),r['head'][2])
            r['hands']={n:(*m.transform_point(*v[:2]),*v[2:]) for n,v in r['hands'].items()}
            r['arms']=[(*(m.transform_point(*p) for p in arm[:3]),arm[3]) for arm in r['arms']]
            r['collar']=m.transform_point(*r['collar']);r['d']=-d
            f.s.rigs[big]=r
        f.put(y+1,go)
    w=(R+Rb)*2*2.25
    kw.setdefault('pan',(0,0,1.05))
    g=S(stage,V(hx+d*(R+.25*R),hy+low-.25*R,w),paint,**kw)
    g.waive=('SLIDE_NO_STEPS','ARM_DIR','EDGE_CUT')             # only his upper body turns about the hip, hands on his back
    return g

# ---- A WHOLE CLASS: one pose, everybody a little later than his neighbour ------------
def school_desk(c,x,y,m,top='c98f55',leg='56606b'):
    """desk front for a seated pupil; y = floor line of the desk, m = px per metre"""
    for e in (-1,1):stroke(c,[(x+e*.27*m,y-.66*m),(x+e*.30*m,y)],leg,.035*m)
    box(c,x-.33*m,y-.66*m,.66*m,.17*m,dk(top,.22),.02*m,.008*m)
    box(c,x-.37*m,y-.72*m,.74*m,.075*m,top,.02*m,.009*m)
    stroke(c,[(x-.34*m,y-.70*m),(x+.34*m,y-.70*m)],lt(top,.35),.008*m)
def delay(i,n,spread=.35):
    """own start 0..spread of person i, like wind over grass"""
    return spread*((i*7)%max(1,n))/max(1,n)*.5+spread*.5*((i*.618)%1)
_MODES=dict(forward=dict(lean=.20,emo='focused'),back=dict(lean=-.12,emo='surprise'),wall=dict(emo='scared'),left={},right={},both={},laugh=dict(emo='happy'),none={})
def class_pose(mode,u,d,t,i=0,seated=False):
    """pose words of one pupil for LEAN. left/right are the sides of the PICTURE."""
    yaw=.32*d;p=dict(face_yaw=yaw,motion_yaw=.17*d);u=clamp(u);dy=0 if seated else -.10
    arms=lambda x,y:dict(reach={'l':(-x,y+dy),'r':(x,y+dy)},elbows={'l':(-x-.045,y+dy-.055),'r':(x+.045,y+dy-.055)},arms_front=True)
    if mode=='forward':p.update(lean=.20*d*u,head_x=.02*d*u,look=(.5*d,-.15),emo='focused' if u>.3 else 'neutral',**arms(.13+.02*u,-.42))
    elif mode=='back':p.update(lean=-.14*d*u,emo='surprise' if u>.25 else 'neutral',look=(.6*d,-.1),**arms(.13+.05*u,-.42-.05*u))
    elif mode=='wall':p.update(motion_yaw=.05*d,face_yaw=.42*d,look=(.7*d,0),emo='scared',shrug=.01*u,reach={'l':(-.13-.16*u,-.42),'r':(.13+.16*u,-.42)})
    elif mode in ('left','right','both'):
        q={}
        for lab,s in (('l',-1),('r',1)):
            on=mode=='both' or (mode=='left')==(lab=='l')
            v=u if on else 0
            w=.012*sin(3*t+i)*v
            q[lab]=(s*(.13+.26*sin(pi*v)*.6+(.05 if mode=='both' else .17)*v)+w,-.40-.68*v if mode=='both' else -.40-.60*v)
        p.update(reach=q,motion_yaw=.05*d,face_yaw=.25*d,emo='focused' if i%3 else 'happy',look=(.3*d,-.6*u))
    elif mode=='laugh':p.update(emo='happy',mouth=.35+.3*abs(sin(7*t+i)),face_roll=.07*sin(5*t+i)*u,bob=-6*abs(sin(6*t+i))*u,reach={'l':(-.13,-.46),'r':(.12,-.46-.05*u)},arms_front=True)
    return p
def LEAN(f,places=None,mode='forward',u=(.15,.6),d=1,people=None,seated=None,desks=None,seed=0,spread=.35,slide=.45,skip=(),**pose):
    """places = None: class_sit of the real Room Nine (skip= passes on), or [(x, floor y)...], far to near. mode forward / back / wall / left / right / both / laugh. u = (u0,u1), number or callable(f).
    seated (default for forward, back, laugh): chair and desk come with it. back: the chair slides slide metres away from the desk."""
    if places is None or isinstance(places,str):                # the real Room Nine: everybody on his own chair
        def mood(i):
            w=delay(i,30,spread)
            q=ramp(f.p,u[0]+w*(u[1]-u[0]),u[0]+(w+1-spread)*(u[1]-u[0])) if isinstance(u,(tuple,list)) else smooth(clamp(val(u,f)*(1+w)-w))
            p=class_pose(mode,q,d(i) if callable(d) else d,f.t,i,True);p.update({a:(b(i) if callable(b) else b) for a,b in pose.items()});return p
        return A.class_sit(f,mood,skip=skip)
    cast=people or P.KIDS
    seated=mode in ('forward','back','laugh') if seated is None else seated
    desks=seated if desks is None else desks
    n=len(places)
    for i,(x,y) in enumerate(places):
        who=cast[(seed+i)%len(cast)];dd=d(i) if callable(d) else d
        w=delay(i,n,spread)
        if isinstance(u,(tuple,list)):q=ramp(f.p,u[0]+w*(u[1]-u[0]),u[0]+(w+1-spread)*(u[1]-u[0]))
        else:q=smooth(clamp(val(u,f)*(1+w)-w))
        p=class_pose(mode,q,dd,f.t,i,seated);p.update({a:(b(i) if callable(b) else b) for a,b in pose.items()})
        m=f.k(y)*K.PPM;name=f'{who}_{i}'
        if seated:
            off=-dd*slide*m*q if mode=='back' else 0
            h=M.SOFA_SEAT(who)*K.height(who,f.k(y))
            f.put(y-2,lambda c,x=x,y=y,m=m,h=h,off=off:_chair(c,x+off,y,m,h))
            f.on(who,(x+off,y),p.pop('move','sofa'),dd,z=y-1,name=name,t=f.t+.4*i,**p)
            if desks:f.put(y+1,lambda c,x=x,y=y,m=m:school_desk(c,x+dd*.12*m,y+.07*m,m))
        else:f.on(who,(x,y),p.pop('move','idle'),dd,name=name,t=f.t+.4*i,**p)
def DOMINO(f,places=None,at=(.1,.8),start=-1,end=1,people=None,seated=False,seed=0,order=None,emo=('neutral','surprise'),turn=.14,skip=(),**pose):
    """One head after another turns. start / end = where they look: -1 left, 0 at us, 1 right (numbers between work too). order = list of indexes."""
    if places is None or isinstance(places,str):
        rank={j:i for i,j in enumerate(order or range(30))}
        def mood(i):
            a=at[0]+(at[1]-at[0]-turn)*rank.get(i,i)/29;q=ramp(f.p,a,a+turn);v=mix(start,end,q+.16*sin(pi*clamp((f.p-a-turn)/.1))*(q>=1))
            return {**dict(face_yaw=.85*v,motion_yaw=.30*mix(start,end,ramp(f.p,a+.05,a+turn+.12)),look=(max(-.85,min(.85,1.1*v)),0),
                        blink=.85*sin(pi*q)**2,emo=emo[q>.5]),**pose}
        return A.class_sit(f,mood,skip=skip)
    cast=people or P.KIDS;n=len(places);rank={j:i for i,j in enumerate(order or range(n))}
    for i,(x,y) in enumerate(places):
        a=at[0]+(at[1]-at[0]-turn)*rank.get(i,i)/max(1,n-1);q=ramp(f.p,a,a+turn)
        over=q+.16*sin(pi*clamp((f.p-a-turn)/.1))*(q>=1)
        v=mix(start,end,over);who=cast[(seed+i)%len(cast)];dd=1 if mix(start,end,.5+.5*(q>.5))>=0 else -1
        body=mix(start,end,ramp(f.p,a+.05,a+turn+.12))
        p=dict(face_yaw=.80*v,motion_yaw=.34*body,look=(max(-.85,min(.85,1.1*v)),0),blink=.85*sin(pi*q)**2,emo=emo[q>.5],
               reach={'l':(-.13,-.43),'r':(.13,-.43)},arms_front=True);p.update(pose)
        if seated:
            m=f.k(y)*K.PPM;h=M.SOFA_SEAT(who)*K.height(who,f.k(y))
            f.put(y-2,lambda c,x=x,y=y,m=m,h=h:_chair(c,x,y,m,h))
            f.on(who,(x,y),'sofa',dd,z=y-1,name=f'{who}_{i}',t=f.t+.4*i,**p)
            f.put(y+1,lambda c,x=x,y=y,m=m:school_desk(c,x,y+.07*m,m))
        else:f.on(who,(x,y),'idle',dd,name=f'{who}_{i}',t=f.t+.4*i,**p)

# ---- THE IRON BALL ------------------------------------------------------------------
def chain(c,x0,y0,x1,y1,w):
    n=max(2,int(hypot(x1-x0,y1-y0)/(w*1.45)));a=atan2(y1-y0,x1-x0)
    for i in range(n+1):
        c.save();c.translate(mix(x0,x1,i/n),mix(y0,y1,i/n));c.rotate(a)
        if i%2:box(c,-w*.95,-w*.17,w*1.9,w*.34,'4b4f5c',w*.16,max(1.5,w*.08))
        else:
            c.new_path();c.save();c.scale(1,.58);c.arc(0,0,w*.95,0,2*pi);c.restore()
            c.set_source_rgb(.13,.13,.18);c.set_line_width(w*.52);c.stroke_preserve();c.set_source_rgb(.45,.48,.56);c.set_line_width(w*.32);c.stroke()
        c.restore()
def iron_ball(c,x,y,r,ang=0,ring=True):
    """wrecking ball, middle at x,y. Flat ring on top (standing place at y-1.06 r)."""
    c.save();c.translate(x,y);c.rotate(ang)
    if ring:
        box(c,-.17*r,-1.30*r,.34*r,.34*r,'50545f',.05*r,.02*r)
    g=cairo.RadialGradient(-.38*r,-.45*r,.05*r,0,0,1.03*r)
    for q,v in ((0,(.62,.65,.72)),(.25,(.40,.42,.49)),(.7,(.21,.21,.27)),(1,(.11,.10,.15))):g.add_color_stop_rgb(q,*v)
    c.new_path();c.arc(0,0,r,0,2*pi);c.set_source(g);c.fill_preserve();c.set_source_rgb(.08,.07,.11);c.set_line_width(.028*r);c.stroke()
    c.save();c.arc(0,0,.98*r,0,2*pi);c.clip()
    c.save();c.scale(1,.22);c.new_path();c.arc(0,0,r*.99,0,pi);c.restore();c.set_source_rgba(.07,.06,.1,.6);c.set_line_width(.045*r);c.stroke()
    for i in range(15):
        a=i*2.4;q=.25+.62*((i*.618)%1);px,py=q*r*cos(a),q*r*sin(a)
        stroke(c,[(px,py),(px+.13*r*cos(a*3),py+.07*r*sin(a*5))],'8f96a6' if i%3 else '9a5a3c',.016*r,.5)
    for i in range(7):oval(c,(-.84+.28*i)*r,(.19*(1-(-.84+.28*i)**2)**.5+.07)*r,.028*r,.028*r,'767c8a',.01*r)
    oval(c,-.15*r,.99*r,.8*r,.16*r,'ffcf8f',0,.20)
    c.restore()
    if ring:
        oval(c,0,-1.00*r,.50*r,.105*r,'343843',.022*r);oval(c,0,-1.025*r,.44*r,.075*r,'6d7380',.012*r)
    c.restore()
def harness(c,r,strap='f0a52c'):
    """rope harness over the chest and a line up to the chain (drawn on a rig when dy_people has no harness)"""
    (x,y),h=r['collar'],r['h'];a,b=x-.075*h,x+.075*h
    for s in (-1,1):stroke(c,[(x+s*.075*h,y+.035*h),(x-s*.055*h,y+.22*h)],'6b3d16',.024*h);stroke(c,[(x+s*.075*h,y+.035*h),(x-s*.055*h,y+.22*h)],strap,.016*h)
    stroke(c,[(a,y+.225*h),(b,y+.225*h)],'6b3d16',.030*h);stroke(c,[(a,y+.225*h),(b,y+.225*h)],strap,.021*h)
    oval(c,x,y+.128*h,.016*h,.016*h,'d7dce4',.005*h)
def helmet(c,r,col='fff6e6'):
    x,y,R=r['head'];a=r.get('pose',{}).get('face_roll',0);f=sin(r.get('pose',{}).get('face_yaw',0) or 0)
    c.save();c.translate(x,y);c.rotate(a);c.scale(R,R)
    c.new_path();c.arc(0,-.30,1.12,pi,2*pi);c.close_path();c.set_source_rgb(*[int(col[j:j+2],16)/255 for j in (0,2,4)]);c.fill_preserve()
    c.set_source_rgb(.28,.2,.2);c.set_line_width(.05);c.stroke()
    box(c,-1.22+.14*f,-.42,2.44,.20,col,.1,.05);stroke(c,[(-.28+.3*f,-1.36),(-.24+.34*f,-.5)],'d9cdb8',.07);stroke(c,[(.28+.3*f,-1.36),(.28+.34*f,-.5)],'d9cdb8',.07)
    stroke(c,[(-.86+.2*f,-.25),(-.62+.3*f,.78),(0+.35*f,.98),(.62+.3*f,.78),(.86+.2*f,-.25)],'6a4630',.07)
    c.restore()
def crowd_below(c,x,y,w,n,t,s=1.,hands=0):
    """many heads from high above, tiny: back rows first. hands 0..1 = arms up"""
    sk=('f3c69e','d9a077','a36142','f6d3b3','875137');cl=('a14756','a8784b','e8dfcb','9b5897','608554','cf7082','c05630','f0c330')
    for j in range(4):
        for i in range(n):
            a=x+w*((i+.5*(j%2)+.25*sin(i*5+j))/n-.5);b=y+j*20*s+5*s*sin(i*3+j)-1.2*s*abs(sin(3*t+i))
            col=cl[(i*3+j*5)%8]
            box(c,a-8*s,b,16*s,22*s,col,6*s,1)
            if hands>.05 and (i+j)%2==0:
                for e in (-1,1):stroke(c,[(a+e*7*s,b+6*s),(a+e*10*s,b-20*s*hands)],col,4.5*s);oval(c,a+e*10*s,b-22*s*hands,3*s,3*s,sk[(i+j)%5],0)
            oval(c,a,b-5*s,8*s,8.4*s,sk[(i*7+j)%5],1);oval(c,a,b-8.5*s,8.4*s,6*s,('3a2622','241b25','8a5a30','e0cfc0','6c3723')[(i+2*j)%5],0)
def far_crane(c,x,y,s,d=1,t=0,a=1.,bird=True):
    """a black crane of Magnus Crow, small in the distance: y = ground"""
    col='22202c'
    c.save();c.translate(x,y);c.scale(s*d,s)
    for e in (-9,9):stroke(c,[(e,0),(e,-330)],col,5,a)
    for i in range(15):stroke(c,[(-9,-22*i),(9,-22*i-22)],col,2.5,a);stroke(c,[(9,-22*i),(-9,-22*i-22)],col,2.5,a)
    stroke(c,[(-95,-340),(260,-352)],col,7,a);stroke(c,[(0,-400),(260,-352)],col,2.5,a);stroke(c,[(0,-400),(-95,-340)],col,2.5,a);stroke(c,[(0,-330),(0,-400)],col,6,a)
    for i in range(16):stroke(c,[(-80+21*i,-341),(-70+21*i,-360+.01*i)],col,2,a)
    box(c,-112,-345,42,34,col,3);box(c,8,-336,32,34,col,4);box(c,14,-330,20,15,'bcd6e4',2)
    if bird:crow_mark(c,-91,-328,9,'f4f2ea')
    hx=190+30*sin(.3*t+x);stroke(c,[(hx,-350),(hx,-235)],col,2,a);oval(c,hx,-228,7,7,col,0,a)
    c.restore()
def crow_mark(c,x,y,s,col='f4f2ea'):
    """the small crow of Magnus Crow (same shape everywhere)"""
    if hasattr(T,'crow'):T.crow(c,x,y,2.5*s,col);return
    c.save();c.translate(x,y);c.scale(s,s)
    poly(c,[(-1.5,.55),(-.75,.15),(-.55,-.35),(-.1,-.72),(.42,-.74),(.72,-.5),(1.25,-.38),(.74,-.2),(.62,.25),(.2,.62),(-.4,.62),(-1.25,.85)],col,0)
    stroke(c,[(-.05,.6),(-.05,1.05),(.2,1.05)],col,.13);stroke(c,[(.2,.58),(.22,1.02),(.47,1.02)],col,.13);c.restore()
def sky_city(c,t,high=.6,px=0.,tod='day',cranes=5,crowd=True,hands=0):
    """own backdrop of the ride. high 0..1 = how far up we are; px = drift of the camera (planes move differently)"""
    sky=dict(day=('7fb2cf','f3ead6'),evening=('5d6a98','ffc79a'))[tod];hz=mix(330,800,high)
    grad(c,0,0,1920,1080,*sky);halo(c,330,hz-330,640,640,'fff3cf',.75);oval(c,330,hz-330,62,62,'fffbe9',0)
    for i in range(7):
        a=(i*397+12*t-px*.12)%2500-300;b=hz-470+i*61
        for q in range(4):oval(c,a+q*78,b-22*sin(q*1.9+i),96,36,'fffaf0',0,.50)
    for layer,(par,col,base,hh) in enumerate((( .22,'a9b7c2',0,120),(.42,'8796a6',28,150),(.70,'66758a',66,170))):
        for i in range(-2,22):
            w=104+18*((i*5+layer)%4);x=i*116-(px*par)%116;n=(i+int(px*par//116))*7+layer*3
            h=hh*(.45+.75*((n*.618)%1));box(c,x,hz+base-h,w,h+520,col,3,0)
            if n%3==0:poly(c,[(x,hz+base-h),(x+w/2,hz+base-h-34),(x+w,hz+base-h)],dk(col,.1),0)
            for a in range(3):
                for b in range(3):box(c,x+14+a*31,hz+base-h+18+b*34,13,18,'ffe9b0' if (a+b+n)%4==0 else lt(col,.18),1,0)
        if layer<2:
            for i in range(cranes-2*layer):far_crane(c,(260+i*430+layer*190-px*par*1.05)%2150-120,hz+base+20,.62+.25*layer,1 if i%2 else -1,t,.55+.35*layer)
    g=hz+250
    grad(c,0,g,1920,1080-g+5 if g<1080 else 5,'b9ad98','8f8474')
    if crowd and g<1120:
        s=mix(1.5,.72,high)
        box(c,-10,g+34*s,1940,9*s,'e9642f',2,1)
        for i in range(44):box(c,i*46-(px*.9)%46,g+14*s,7*s,48*s,'f6efe0',2,1)
        crowd_below(c,960-px*.06,g+60*s,2100,46 if high>.5 else 30,t,s*1.05,hands)
def BALLRIDE(paint=None,*,stage=None,high=(0,1),swing=.05,at=None,size=None,hero='BEN',with_=None,drift=130,tower=None,crowd=True,hands=0,
             HERO=None,WITH=None,tod='day',live=None,front=None,wide=False,**kw):
    """He stands on the iron ball: helmet, harness, both hands on the chain. high = height over the city 0..1 (number, (u0,u1) or callable).
    swing = radians (callable allowed). at / size = ball in screen px; wide=True shows ball, crowd and city (or give at, size). with_='REMY': the friend holds on to him. tower 0..1 = the brick wall with the round
    window comes in from the right. front(f,c) paints on top. paint(f,c) replaces the backdrop."""
    at=at or ((960,800) if wide else (960,1045) if with_ else (960,1010));size=size or (150 if wide else 250 if with_ else 270)
    def go(f,c):
        h=val(high,f);px=drift*(f.p-.5)*2
        a=val(swing,f) if callable(swing) else swing*sin(1.9*f.t)
        if paint:paint(f,c)
        else:sky_city(c,f.t,.25+.75*h,px,tod,crowd=crowd,hands=val(hands,f))
        q=val(tower,f) if tower is not None else 0
        if q:tower_edge(c,1920-760*q-px*.9,f.t,490)
        X,Y=at;R=size;L=1500
        c.save();c.translate(X,Y-L);c.rotate(-a);c.translate(0,L)
        chain(c,0,-L,0,-1.24*R,.105*R)
        iron_ball(c,0,0,R)
        m=R/.75;k=m/K.PPM;foot=-.995*R
        def rider(who,x,d,opts,hat):
            H=K.height(who,k);up=(-.545-.008*sin(2*f.t),-.625)
            p=dict(motion_yaw=.17*d,face_yaw=.45*d,emo='focused',arms_front=True,no_shadow=True,lean=.02*d+.5*a,
                   reach={('r' if d>0 else 'l'):(-x/H,up[0]),('l' if d>0 else 'r'):(-x/H+.012*d,up[1])})
            if hat and not STANDIN:p.update(helmet=True,harness=True)
            p.update(f.face(who,who));p.update(opts or {})
            r=P.person(c,who,x,foot,f.t,d,k,p.pop('move','idle'),**p)
            r.setdefault('pose',p)
            if hat and STANDIN:harness(c,r);helmet(c,r)
            # a line from the chest to the chain, and round hands in front of the links
            if hat:stroke(c,[(r['collar'][0],r['collar'][1]+.128*H),(r['collar'][0]*.5+6*d,r['collar'][1]+.02*H),(0,r['collar'][1]-.16*H)],'f0d9a8',.011*H)
            for lab in 'lr':
                if abs(r['hands'][lab][0])<.06*H:_grasp(c,who,r,lab)
            mm=cairo.Matrix();mm.translate(X,Y-L);mm.rotate(-a);mm.translate(0,L)
            r['head']=(*mm.transform_point(*r['head'][:2]),r['head'][2])
            r['hands']={n:(*mm.transform_point(*v[:2]),*v[2:]) for n,v in r['hands'].items()}
            r['arms']=[(*(mm.transform_point(*e) for e in arm[:3]),arm[3]) for arm in r['arms']]
            r['collar']=mm.transform_point(*r['collar']);r['d']=d
            f.s.rigs[who]=r
        rider(hero,-.42*R,1,HERO,True)
        if with_:                                                    # one hand on the chain, the other on the shoulder of his friend
            hh=K.height(with_,k);far=.43*R/hh
            o=dict(emo='happy',face_yaw=-.40,reach={'l':(-far,-.72-.006*sin(2*f.t)),'r':(-.85*R/hh+.07,-.685)},elbows={'r':(-.13,-.585)})
            if with_=='REMY':o.update(scarf=False,tower=True)
            o.update(WITH or {});rider(with_,.43*R,-1,o,False)
        c.restore()
        for i in range(16):                                         # wind
            x=(i*733-900*f.t*(1+i%3*.3))%2300-200;y=(i*271)%1000
            stroke(c,[(x,y),(x+130+40*(i%4),y+4)],'ffffff',2+i%3,.28)
        if front:front(f,c)
    if stage and owner(stage):
        def on_stage(f):f.put(3000,lambda c:sheet(f,c,go,True))
        g=S(stage,'wide',on_stage,live=live,**kw);paint=paint or (lambda f,c:None)
    else:g=ins(go,**kw)
    g.extra=None;g.air=True;g.waive=('FEET_OFF_FLOOR','SLIDE_NO_STEPS','ON_PROP','FLOATING')     # they stand on the ball, the ball carries them
    return g
def tower_edge(c,x,t,y=490,r=170,arm=None):
    """corner of the clock tower close beside the ball, round window at height y"""
    c.save();c.rectangle(x,-10,2200,1110);c.clip();c.translate(x,0);brick_wall(c,t)
    grad(c,0,0,90,1080,'5d3027','8e4c3c',True);box(c,-8,-20,40,1120,'d9cbb0',0,4)
    for j in range(8):box(c,-12,j*150-30,74,70,'cdbd9f',4,4)
    oval(c,420,y,r+38,r+38,'d9cbb0',7);oval(c,420,y,r,r,'241f2b',7)
    if arm:arm(c,420,y,r)
    c.restore()

# ---- THE DRIVING MIRROR ---------------------------------------------------------------
def MIRROR(show='tower',zoom=(.2,1),away=(0,1),hand=1.,eyes='CROW',**kw):
    """Inside the long black car. show='tower': the clock tower gets smaller in the mirror, in the round window a tiny arm; 'eyes': his eyes;
    'both': first the eyes, then the tower. zoom = push into the mirror (u0,u1)."""
    def paint(f,c):
        z=val(zoom,f) if show!='eyes' else 0
        s=mix(1,1.95,z);c.save();c.translate(960,mix(540,540,z));c.scale(s,s);c.translate(-960,-mix(540,418,z))
        # road ahead through the windscreen
        grad(c,-400,-400,2720,1100,'b9c6cb','f0dfbf')
        for i in range(-3,14):
            h=90+60*((i*.618)%1);box(c,i*190-60,560-h,170,h+40,('97a2aa','a7afb2','8b959f')[i%3],3,0)
        poly(c,[(-500,590),(2420,590),(2900,1500),(-900,1500)],'87837f',0);poly(c,[(930,590),(990,590),(1900,1500),(20,1500)],'6b6a6e',0)
        for i in range(7):
            q=((i/7+f.t*.85)%1)**2.2;y=592+600*q;w=3+34*q;poly(c,[(960-w*.5,y),(960+w*.5,y),(960+w*.8,y+70*q+4),(960-w*.8,y+70*q+4)],'f4ead0',0)
        for e in (-1,1):
            for i in range(5):
                q=((i/5+f.t*.85)%1)**2.2;x=960+e*(60+1500*q);h=30+520*q;stroke(c,[(x,600+360*q),(x,600+360*q-h)],'4b4a52',4+18*q);oval(c,x,600+360*q-h,20+90*q,18+80*q,'75806f',0)
        # black roof, pillars, dashboard
        grad(c,-400,-400,2720,530,'17151c','26232d');poly(c,[(-500,-400),(-150,-400),(120,160),(-120,1500),(-500,1500)],'1b1922',0);poly(c,[(2420,-400),(2070,-400),(1800,160),(2040,1500),(2420,1500)],'1b1922',0)
        poly(c,[(-500,900),(300,830),(1620,830),(2420,900),(2420,1500),(-500,1500)],'1d1a23',0);stroke(c,[(-500,900),(300,830),(1620,830),(2420,900)],'56505e',7)
        box(c,905,90,110,150,'2c2933',16,5)
        x,y,w,h=440,215,1040,405
        box(c,x-26,y-26,w+52,h+52,'111016',92,6);box(c,x-26,y-26,w+52,h+52,'3a3642',92,0);box(c,x-14,y-14,w+28,h+28,'0e0d12',84,0)
        c.save();import ifnlib as I;I.rrect(c,x,y,w,h,70);c.clip()
        e=1 if show=='eyes' else 0 if show=='tower' else 1-ramp(f.p,.42,.52)
        _mirror_tower(c,f,x,y,w,h,val(away,f),hand)
        if e:
            c.save();c.rectangle(x,y+h*(1-e)*0,w,h);c.clip();c.push_group()
            grad(c,x,y,w,h,'34313c','1c1a22');box(c,x+60,y-40,w-120,h*2,'2a2732',60,4)
            H=3700;rr=rig_of(eyes,1000,1,-1);q=H/rr['h']
            p=dict(motion_yaw=0,face_yaw=-.16,emo='neutral',blink=.30,look=(-.1,-.15),no_shadow=True);p.update({a:(b(f) if callable(b) else b) for a,b in (kw_eyes or {}).items()})
            P.person(c,eyes,x+w/2-rr['head'][0]*q,y+h*.56-(rr['head'][1]-1000)*q,f.t,-1,H/K.height(eyes),'idle',**p)
            c.pop_group_to_source();c.paint_with_alpha(e);c.restore()
        for a,b in ((.10,.05),(.20,.025)):poly(c,[(x+w*a,y),(x+w*(a+b),y),(x+w*(a+b-.16),y+h),(x+w*(a-.16),y+h)],'ffffff',0,.16,False)
        c.restore()
        c.restore()
    kw_eyes=kw.pop('EYES',None)
    kw.setdefault('pan',(0,0,1.02))
    return ins(paint,**kw)
def _mirror_tower(c,f,x,y,w,h,away,hand):
    """what is behind the car: school with the clock tower, dust at its foot, the round window with one arm"""
    grad(c,x,y,w,h,'a8bcc4','f0e3c8');s=mix(1.10,.80,away);cx=x+w*.50;g=y+h*1.02
    poly(c,[(x,g-60),(x+w,g-60),(x+w,y+h+9),(x,y+h+9)],'8d8880',0)
    for i in range(9):
        b=60+50*((i*.618)%1);box(c,x-20+i*130,g-60-b,118,b,'b2b4b2',2,0)
    c.save();c.translate(cx,g-26);c.scale(s,s)
    box(c,-470,-150,410,150,'a2604c',3,3);poly(c,[(-490,-150),(-430,-196),(-90,-196),(-50,-150)],'5c4a52',3)
    for i in range(6):box(c,-448+i*64,-118,38,56,'dfe9e6',3,3)
    box(c,-66,-352,132,352,'ad6852',3,4)                          # the tower
    for j in range(17):
        for i in range(4):box(c,-62+i*32+(j%2)*12,-346+j*20,24,12,('b87560','9c5845','c08069')[(i+j*3)%3],2,0)
    poly(c,[(-80,-350),(0,-425),(80,-350)],'5c4a52',4)
    oval(c,0,-292,38,38,'f7f0dc',4);stroke(c,[(0,-292),(0,-318)],'332c38',4);stroke(c,[(0,-292),(21,-280)],'332c38',5)
    oval(c,0,-204,39,39,'d9cbb0',4);oval(c,0,-204,31,31,'26212d',3)
    # a tiny boy and one arm straight up
    col='2f9e5b'
    if hand:
        c.save();c.arc(0,-204,30,0,2*pi);c.clip();oval(c,-6,-176,20,24,col,2);oval(c,-6,-203,12,12.5,'7a4a30',2);oval(c,-6,-210,13,8,'241b20',0);c.restore()
        q=.06*sin(3*f.t);tip=(13+40*sin(q),-204-44*hand);_glow(c,tip[0],tip[1],46,.9)
        stroke(c,[(5,-184),(12,-206),tip],'1d5c36',12);stroke(c,[(5,-184),(12,-206),tip],col,9);oval(c,*tip,6.5,6.5,'7a4a30',1.5)
    c.restore()
    for i in range(20):
        q=(i*.618+f.t*.07)%1;oval(c,cx+(i-10)*38*s+10*sin(f.t+i),g-18-46*q*s,(44+20*(i%3))*s,(30+12*(i%3))*s,'e9dcc6',0,.45*(1-q*.6))

# ---- NOW / 55 YEARS AGO --------------------------------------------------------------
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

# ---- HE GROWS (c06_n8) ------------------------------------------------------------------
def _grow_cast():
    have=[n for n in ('CROWY','CROW_YOUNG','YOUNGCROW') if n in K.CAST]
    if have:return 'CROW7',have[0],'CROW'
    if 'CROW20Z' not in K.CAST:
        K.add('CROW20Z','CROW');K.CAST['CROW20Z'].update(top='5b4a44',hair_col='2a2226',body=dict(K.CAST['CROW']['body'],height=1.84));K.HEIGHT['CROW20Z']=K.M(1.84);K._spec.cache_clear()
    return 'CROW7','CROW20Z','CROW'
def GROW(at=(.34,.66),speed=1.05,hand=True,post_scale=1,**kw):
    """One walk from left to right through fifty-five years: the boy with half a pencil, the young man, the man in black.
    A street lamp passes in front of him at each change. The houses behind him turn black and white (his), the cranes rise."""
    def paint(f,c):
        boy,young,man=_grow_cast();ppm=385;ground=925;t=f.t*speed
        who=boy if f.p<at[0] else young if f.p<at[1] else man
        def dist(u):                                         # street px that have passed, with the steps of whoever walks
            total=0;last=0
            for w,end in ((boy,at[0]),(young,at[1]),(man,1.01)):
                e=min(u,end*f.s.length)
                if e>last:
                    g=lambda q:M.pose('walk',q*speed,1,w)['travel']*K.height(w,ppm/K.PPM);total+=g(e)-g(last)
                last=max(last,end*f.s.length)
                if u<=end*f.s.length:break
            return total
        D=dist(f.t);p=f.p
        brown,cold=('e9c58a','fbe9c4'),('8fa0ae','e6e2da')
        col=lambda a,b:tuple(mix(int(a[i:i+2],16),int(b[i:i+2],16),p) for i in (0,2,4))
        hx=lambda v:'%02x%02x%02x'%tuple(int(q) for q in v)
        grad(c,0,0,1920,1080,hx(col(brown[0],cold[0])),hx(col(brown[1],cold[1])))
        halo(c,1500,260,620,620,'fff4cf',.6)
        for i in range(7):                                  # cranes rise one after another
            up=ramp(p,.30+.07*i,.52+.07*i);x=(i*330+140-.18*D)%2300-180
            if up>0:far_crane(c,x,770+430*(1-up),1.15+.15*(i%3),1 if i%2 else -1,f.t,.75)
        for i in range(-1,15):box(c,i*170-(.3*D)%170-60,690-60*((i*.618+int(.3*D//170)*.3)%1),150,300,hx(col('d8ab77','9aa3ab')),3,0)
        W=470
        for i in range(-1,6):
            n=i+int(.72*D//W);x=i*W-(.72*D)%W+30
            his=ramp(f.p*4.2-.55-(x/1920)*.5,0,1)
            hh=420+60*((n*.618)%1);base=840
            old=('c98a5a','b9744e','d6a06c','a9694a')[n%4];wall=hx([mix(int(old[j:j+2],16),int('3b3842'[j:j+2],16),his) for j in (0,2,4)])
            box(c,x,base-hh,W-46,hh,wall,5,6);poly(c,[(x-20,base-hh),(x+W/2-23,base-hh-120),(x+W-26,base-hh)],dk(wall,.28),6)
            for a in range(3):
                for b in range(2):box(c,x+44+a*122,base-hh+58+b*132,76,88,'ffe3a0' if his<.5 and (a+b+n)%2 else 'cfd9dd' if his<.5 else '8c97a3',5,5)
            box(c,x+W/2-70,base-130,88,130,dk(wall,.35),5,5)
            box(c,x+W-130,base-hh-112,40,80,dk(wall,.2),3,5)
            for a in range(3):stroke(c,[(x+36+a*122,base-hh+150),(x+128+a*122,base-hh+150)],lt(wall,.22),9)
            box(c,x+W/2-84,base-14,116,16,'d6c8ae',3,4)
            if his<.5:
                for a in range(3):
                    for q in range(3):oval(c,x+54+a*122+q*28,base-hh+142,13,12,('d9574a','e8a33a','7ba05b')[(a+q+n)%3],0)
            if his>.02:                                     # his banner drops over the front, white crow on black
                c.save();c.rectangle(x+W/2-95,base-hh-10,150,(hh*.62)*his);c.clip();box(c,x+W/2-88,base-hh-4,136,hh*.60,'17151c',4,4);crow_mark(c,x+W/2-22,base-hh+hh*.30,38);c.restore()
        box(c,-10,838,1940,30,'cbbfa9',0,4);grad(c,0,866,1920,220,hx(col('b98e62','7d7a80')),hx(col('94683f','55535c')))
        for i in range(12):x=i*210-(D%210);stroke(c,[(x,868),(x-34,1080)],'5a4a44',4,.35)
        H=K.height(who,ppm/K.PPM);X=930
        opts=dict(motion_yaw=.95,face_yaw=.72)
        if who==boy:opts.update(emo='sad',look=(.5,-.1))
        elif who==young:opts.update(emo='focused')
        else:opts.update(emo='neutral',blink=.34)
        if who==young and young=='CROW20Z':opts.update(outfit=dict(top='5b4a44'),hair_col='2a2226')
        if hand:
            opts.update(reach={'r':(.17,-.52 if who==boy else -.50),'l':(-.10,-.40)},arms_front=True)
        r=P.person(c,who,X,ground+60,t,1,ppm/K.PPM,'walk',**opts)
        if hand:
            x,y=r['hands']['r'][:2];_glow(c,x,y-.03*H,120,.8);pencil_bit(c,x,y-26,ppm*4.5);_grasp(c,who,r,'r')
        for i,a in enumerate(at):                           # lamp post wipes the change
            q=(f.p-a)*f.s.length;x=X-60-q*2300
            if -260<x<2200:
                c.save();c.translate(x+60*(1-post_scale),0);c.scale(post_scale,1);halo(c,60,150,360,360,'ffd98f',.5);box(c,-60,-40,240,1200,'1f1c26',16,8);box(c,-20,-40,46,1200,'3a3644',12,0);box(c,-110,560,340,60,'2b2833',12,8);c.restore()
        f.s.rigs[who]=r
    kw.setdefault('pan',(0,0,.89))
    g=ins(paint,**kw);g.waive=('POP',);return g                # the lamp post hides the change
def pencil_bit(c,x,y,ppm,cm=3.,angle=-1.2):
    """his half in a hand; the real drawing when dy_things is there"""
    if hasattr(T,'pencil'):T.pencil(c,x,y,cm,ppm,angle,half='his',letters=False);return
    L=cm*ppm/100;c.save();c.translate(x,y);c.rotate(angle);box(c,0,-.13*L,L*.72,.26*L,'f3bd2e',1,2);poly(c,[(L*.72,-.13*L),(L,0),(L*.72,.13*L)],'e9c79a',2);c.restore()

# ---- OVER THE SHOULDER ------------------------------------------------------------------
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
    g.waive=('FEET_OFF_FLOOR','ON_PROP','FACE_COVER')        # the soft back is drawn on a small layer of its own, QA reads its size wrong
    return g

# ---- CHAPTER TRANSITION: the board sponge ---------------------------------------------------
_WIPE=[(-260,150),(2180,60),(2180,360),(-260,420),(-260,700),(2180,640),(2180,960),(-300,1010)]
def _along(u):
    seg=[hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(_WIPE,_WIPE[1:])];d=clamp(u)*sum(seg);pts=[_WIPE[0]]
    for a,b,l in zip(_WIPE,_WIPE[1:],seg):
        if d<=l:pts.append((mix(a[0],b[0],d/l),mix(a[1],b[1],d/l)));return pts
        d-=l;pts.append(b)
    return pts
def _board(c,b):
    """a wiped green board: soft chalk clouds and the ghost of old lines"""
    grad(c,0,0,1920,1080,'2f5546','213e35')
    for i in range(30):
        x,y=(i*613)%2100-90,(i*283)%1100;c.save();c.translate(x,y);c.rotate(-.06+.12*sin(i));c.scale(1,.20);halo(c,0,0,430,430,'f4f6ea',.16);c.restore()
    for i in range(26):
        y=40*i+10*sin(i*3);stroke(c,[(-20,y+30),(700,y-8+12*sin(i)),(1950,y+14*sin(i*2))],'f6f7ee',5+i%9,.10)
    for i in range(7):stroke(c,[(240+i*220,300+70*sin(i*2)+90*(i%2)),(310+i*220,250+70*sin(i*2)+90*(i%2)),(380+i*220,320+70*sin(i*2)+90*(i%2))],'fffdf2',7,.13)
def sponge(c,x,y,d,t):
    """board sponge with a round hand in a black sleeve on it"""
    for i in range(26):                                           # chalk dust falls from it
        q=(i*.618+t*1.3)%1;r=12+46*q;oval(c,x-d*(40+230*((i*.37)%1)*q)+60*sin(i*5),y+70*sin(i*3)+330*q*q,r,r*.8,'fbfaf0',0,.42*(1-q))
    stroke(c,[(x+20,y-10),(x+230,y+300),(x+420,y+1300)],'0f0e14',216);stroke(c,[(x+20,y-10),(x+230,y+300),(x+420,y+1300)],'24212c',198)
    c.save();c.translate(x,y);c.rotate(-.10*d)
    box(c,-190,-96,380,192,'5b3f2c',34,9);box(c,-190,-96,380,120,'e9c56a',34,0);box(c,-190,40,380,58,'f5f2e4',26,0)
    for i in range(13):oval(c,-160+i*27,-50+44*sin(i*4),9+4*(i%3),7+3*(i%3),'c99c42',0,.8)
    c.restore()
    import la_hands;la_hands.ball(c,x+12,y-50,92,K.CAST['CROW']['skin'])
def bridge(c,b,p):
    """p -1..0 the sponge wipes the old picture away, 0..1 the next one comes out from under the dust"""
    incoming=p>=0;u=clamp(1+p if not incoming else p);u=u*u*(3-2*u)*.25+u*.75
    pts=_along(u);tip=pts[-1];prev=pts[-2];d=1 if tip[0]>=prev[0] else -1
    def band(x):
        x.new_path();x.move_to(*pts[0])
        for q in pts[1:]:x.line_to(*q)
        x.set_line_width(420);x.set_line_cap(cairo.LINE_CAP_ROUND);x.set_line_join(cairo.LINE_JOIN_ROUND)
    c.push_group();_board(c,b)
    if incoming:
        c.set_operator(cairo.OPERATOR_DEST_OUT)
        for w,a in ((470,.35),(430,.6),(390,1)):band(c);c.set_line_width(w);c.set_source_rgba(0,0,0,a);c.stroke()
        c.set_operator(cairo.OPERATOR_OVER);c.pop_group_to_source();c.paint()
        for i in range(34):                                       # the last dust
            q=(i*.618)%1;oval(c,(i*347)%1920,(i*211)%1080+60*u,70+80*q,56+60*q,'fdfbf0',0,.20*(1-u))
    else:
        board=c.pop_group();c.push_group()
        for w,a in ((470,.4),(430,.7),(390,1)):band(c);c.set_line_width(w);c.set_source_rgba(0,0,0,a);c.stroke()
        mask=c.pop_group();c.set_source(board);c.mask(mask)
    if u<1:sponge(c,*tip,d,u*3)
from math import atan2
