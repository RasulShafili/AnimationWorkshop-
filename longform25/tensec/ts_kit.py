"""Bellwater shot vocabulary.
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

P=optional('ts_people',person=standin,TOWN=['MOM','DAD','JUNE','GRANNY'])
T=optional('ts_things')
A=optional('ts_placesA')
B=optional('ts_placesB')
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

WORLD=('ffed82','ffbc48','ff9334','ff7897','ff9e50','8872b6','405baf','fff1b4')

def _whip(p):return ramp(p,.32,.68)

def kit_move(camera,shot,u):
    g=MOVES.get(shot.action)
    if not g:return camera
    p=clamp(u/shot.duration); e=smooth(p)
    x,y,z=shot.camera
    if g.locked:return dict(camera,cx=x,cy=y,z=z)
    if g.flat or g.stage.startswith(('ts_stage:', 'ts_wheel:')):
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
    z*=1+(zoom-1+.03*shot.duration)*e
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
    rect(c,0,0,1920,1080,WORLD[int(shot.line['id'][1:3])-1],.045)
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

def bridge(c,b,p):
    """Matched object across a chapter cut. p runs from -1 to +1."""
    a=smooth(1-abs(p))
    c.save();c.push_group()
    if b in (1,6):
        # Rim crosses the lens. In the kitchen its last rivet becomes the insect.
        x=960+2800*p
        for r,col in ((1710,'372d44'),(1684,'d95b39'),(1600,'382d47')):
            c.arc(x,2190,r,0,2*pi);c.set_source_rgb(*(int(col[i:i+2],16)/255 for i in (0,2,4)))
            c.set_line_width(44);c.stroke()
        for j in range(-5,6):
            theta=j*.15-1.65*p
            oval(c,x+1650*sin(theta),2190-1650*cos(theta),21,21,'ffde85',4)
        if b==1 and p>0:
            for j in (-1,1):oval(c,960+j*31,512+12*sin(46*p),32,16,'eef8ff',3,smooth(p*5))
            oval(c,960,540,25,17,'503548',3,smooth(p*5))
    elif b in (2,5):
        c.translate(960+2050*p,540-150*sin(pi*p));c.rotate(-.12+.65*p)
        if b==5:T.ticket(c,0,0,4,True)
        else:
            box(c,-420,-365,840,730,'fff4d9',35,10)
            box(c,-420,-365,840,188,'cc4542',25,7)
            label(c,'JULY',0,-229,114,'fff7da')
            for i in range(31):label(c,str(i+1),-330+i%7*110,-70+i//7*94,58,'583547')
            poly(c,[(260,365),(420,205),(260,205)],'f4c887',5)
    elif b==3:
        stroke(c,[(60+i*150,77+90*sin(pi*i/12)) for i in range(-1,14)],'3c3141',9)
        for i in range(13):
            x=60+i*150;y=112+90*sin(pi*i/12)
            glow=ramp(p,-1+i*.06,-.74+i*.06)
            box(c,x-13,y-47,26,26,'443449',4,2)
            halo(c,x,y,154,150,'ffbe63',glow)
            oval(c,x,y,26,34,'fff6ba',4,glow)
    elif b==4:
        y=350+220*smooth(p+1)
        if p<0:poly(c,[(960,y-123),(904,y),(1016,y)],'96dff2',0)
        else:
            stroke(c,[(960,-30),(960,y-58)],'382940',10)
            box(c,928,y-93,64,47,'57405a',5,3)
            halo(c,960,y,320,320,'ffbe56',.94)
        oval(c,960,y,62,69,'96dff2' if p<0 else 'fff3a4',5)
    else:
        for i in range(48):
            x=(i*713+340*p)%1920;y=(i*113-320*p)%1080
            stroke(c,[(x,y),(x+13,y-14)],'fff3ad',7)
        rect(c,0,0,1920,1080,'ffedc3',.52*a)
    c.pop_group_to_source();c.paint_with_alpha(a);c.restore()

class F:
    def __init__(f,s,g):
        f.s,f.g,f.t,f.p,f.T,f.id=s,g,s.u,min(1,s.u/s.length),s.t,s.shot.line['id']
        f.put=s.put
    def live(f,**kw):
        if getattr(f,'_live',False):return
        f._live=True
        key=f.s.stage.split(':')[0]
        if not key.startswith('ts_'):return
        mod=A if key.split('+')[0] in ('ts_street','ts_wheel','ts_tower') else B
        if hasattr(mod,'live'):
            mod.live(f.s,**{k:(v(f) if callable(v) else v) for k,v in {**f.g.live,**kw}.items()})
    def crowd(f,*args,**kw):return f.s.crowd(*args,**kw)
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
            n=cast[(i*5+seed)%len(cast)];dd=d(i) if callable(d) else d
            m=move[i%len(move)] if isinstance(move,(list,tuple)) else move
            q={k:(v(i) if callable(v) else v) for k,v in pose.items()}
            if walk:f.walk(n,x,x+dd*4000,y,walk,dd,1+.07*(i%3),name=f'{n}{i}',z=z,**q)
            else:f.on(n,(x,y),m,dd,z=z,name=f'{n}{i}',t=f.t+.41*i,**q)

def on_side(step):return B.step(step)
def follow(first,rate=STEP,up=235,lead=60):
    """camera that stays with the climbing pair: step = first + u / rate"""
    def go(u,T):
        x,y=first(u,T)[:2] if callable(first) else on_side(first+u/rate);return x+lead,y-up
    return go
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
    oval(c,x,y,18*s,18*s,skin or 'ffdbb5',max(2,s))
DARK='a8714c'

def WATCH(value='00:10',wrist=False,stop=None,**kw):
    def paint(f,c):
        blur(c,'195250','98bc7d')
        val=lambda x:x(f) if callable(x) else x
        if stop is None:T.watch(c,960,540,val(value),4,wrist)
        else:
            T.watch(c,960,760,val(stop),2.48,False)
            T.watch(c,960,304,val(value),2.48,True)
    return ins(paint,**kw)

def WHEEL(tod='night',lamps=1,rot=None,riders=False,damage=0,build=1,roll=0,**kw):
    """Bakery roof. During construction only a fraction of cabins is attached."""
    live=dict(lamps=lamps,rot=rot,riders=riders,damage=damage,roll=roll,
              stand=lambda f: not (roll(f) if callable(roll) else roll),
              cabins=lambda f:round(20*clamp(build(f) if callable(build) else build)))
    live.update(kw.pop('live',{}))
    return S('ts_wheel:'+tod+'+roofs','wide',lambda f:None,'wide',live=live,**kw)

def CLAP(lit=True,times=1,**kw):
    def paint(f,c):
        blur(c,'31646e','dda462')
        phase=f.p*times
        cycle=min(times-1,int(phase))
        u=phase-cycle
        # Subsequent cycles start at the previous rebound distance.
        if cycle:
            start=.37*.51124
            u=start+(1-start)*u
        T.clap(c,960,540,u,2.6,lit and not cycle)
    return ins(paint,**kw)

def COUNT(n,**kw):
    def paint(f,c):
        grad(c,0,0,1920,1080,'655267','c78763')
        for j in range(-4,5):
            stroke(c,[(960+240*j,0),(960+520*j,1080)],'493849',7,.5)
        for y in (124,423,868):
            stroke(c,[(0,y),(1920,y)],'493849',8,.6)
            stroke(c,[(0,y+8),(1920,y+8)],'ffd8a8',5,.55)
        T.count(c,960,710,n(f) if callable(n) else n,4.3,-.09)
    return ins(paint,**kw)

def POCKETS(out=False,almost=False,**kw):
    def paint(f,c):
        blur(c,'b27669','ffda8d')
        u=f.u(.09,.87)
        T.pockets(c,960,676,(1-u if out else u)*(.46 if almost else 1),3)
    return ins(paint,**kw)

def JAM(lunch=False,**kw):
    def paint(f,c):
        wood(c)
        T.jam(c,960,540,f.p,3.42,lunch)
    return ins(paint,**kw)

def SEAT(final=False,over=None,move='sofa',paint=None,hands='pockets',empty=False,**kw):
    def go(f):
        if paint:return paint(f)
        pose=dict(mouth=0,look=(0,-.16),motion_yaw=0)
        after=None
        if hands=='pockets':
            pose.update(reach={'l':(-.043,-.298),'r':(.043,-.298)})
            def after(c,r):
                x,y=r['hands']['l'];X,Y=r['hands']['r'];h=r['h']
                box(c,(x+X)/2-.069*h,(y+Y)/2-.04*h,.138*h,.084*h,'246dc7',.018*h,.004*h)
        elif hands=='clap':
            a=.032+.074*sin(2*pi*f.t)**2
            pose.update(reach={'l':(-a,-.417),'r':(a,-.417)})
        pose.update((over(f) if callable(over) else over) or {})
        f.sit('BEN','front',move,d=1,over=pose,after=after)
    stage='night+emptyhall' if empty else 'dusk+final' if final else 'night+full'
    return S('ts_stage:'+stage,'seat',go,'close',**kw)
