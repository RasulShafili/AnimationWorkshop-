"""Bodyguard shot vocabulary.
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
    return K.draw(c,who,x,y,{**M.pose(move,t,d,who),**pose},t,k)

P=optional('bg_people',person=standin,TOWN=['MOM','DAD','JUNE','GRANNY'])
T=optional('bg_things')
A=optional('bg_placesA')
B=optional('bg_placesB')
if isinstance(P,SimpleNamespace):
    for who,h,base,top in [('BEN',1.58,'BEN','2879dc'),('GRETA',1.88,'MOM','2a2833'),('TOBY',1.16,'DAD','d8433c'),('ZADIE',1.66,'MOM','e0a02e'),('BROCK',1.84,'DAD','2f7a55')]:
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

TOP=[]     # bubbles a chapter wants above the night grade: TOP.append(lambda c: ...) in screen pixels, drawn once by shots.overlay
WORLD=('92bbae','f6ab63','ff9bad','ffc351','88909b','687eba','394981','ffe4eb')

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
    rect(c,0,0,1920,1080,'8bd8b4' if chapter==2 and shot.stage.startswith('bg_hall') else WORLD[chapter-1],.085)
    if ':night' in shot.stage and shot.stage.startswith(('bg_lake','bg_mill','bg_shore')) and '+falling' not in shot.stage:
        import cairo as _c                       # lead 02:15: close shots on the ice looked like day; moonlight grade, edges darker
        c.save();c.set_operator(_c.OPERATOR_MULTIPLY)
        g2=_c.RadialGradient(960,520,330,960,560,1180)
        g2.add_color_stop_rgb(0,.90,.91,.99);g2.add_color_stop_rgb(1,.40,.47,.78)
        c.set_source(g2);c.rectangle(0,0,1920,1080);c.fill();c.restore()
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
        P.GLARE=f.id<'c05_n4' and f.id not in ('c04_n5','c03_n9')
    def live(f,**kw):
        if getattr(f,'_live',False):return
        f._live=True
        key=SL.parse(f.s.stage)[0]
        places=A if key in ('bg_cafe','bg_hall','bg_class','bg_gym','bg_boiler') else B
        if key.startswith('bg_') and hasattr(places,'live'):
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
            rig=P.person(f.s.c,who,x,y,f.t if t is None else t,d,k,move,**{**f.face(name,who),**pose})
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
    def rigs(f,rb,rr,girl='GRETA'):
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
def ride(who,x0,y,cy,move='walk',speed=1,lead=0,stage='bg_hall'):
    """camera that goes with OVER / GX"""
    k=SL.ppm(stage,y)/K.PPM
    return chase(x0,cy,speed,1,move,lead,k,who)
def held(thing,hand='r',m=1,**kw):
    """after= hook: one small thing in a round hand"""
    def go(c,r):
        x,y=r['hands'][hand][:2];h=r['h']
        if callable(thing):thing(c,x,y,h*m,**kw)
        elif thing in THINGS:THINGS[thing](c,x,y,h*m,**kw)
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

def SIDE(f,left='BEN',right='GRETA',x=1760,y=1190,gap=1.06,L=None,R=None,table=None):
    """Front seats. gap in metres. table(c,x,top_y,ppm) paints lunch on the top."""
    if f.s.stage.startswith("bg_cafe") and "tables" not in f.g.live:f.live(tables=False,target=(x,y-1.3*f.k(y)*K.PPM))
    k=f.k(y);m=K.PPM*k
    for who,d,opts in ((left,1,L),(right,-1,R)):
        xx=x-d*gap*m/2
        lift=.07*m if who=='GRETA' else 0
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

def LOOKUP(f,left='BEN',right='GRETA',x=1200,y=1190,gap=1.06,L=None,R=None):
    """Shorter at camera left by default. Both eye lines follow the actual heights."""
    m=f.k(y)*K.PPM
    for who,other,d,opts in ((left,right,1,L),(right,left,-1,R)):
        dy=(K.height(who)-K.height(other))/K.PPM
        pose=dict(face_yaw=.39*d,look=(.62*d,max(-.85,min(.85,dy*1.45/gap))))
        pose.update(opts or {})
        f.on(who,(x-d*gap*m/2,y),pose.pop('move','idle'),d,**pose)

def LOOKDOWN(f,left='GRETA',right='BEN',**kw):
    return LOOKUP(f,left,right,**kw)

def WALK2(f,left='BEN',right='GRETA',x=1200,y=1190,gap=1.06,L=None,R=None,d=1,speed=1,move='walk',end=None):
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
    left=left or ('GRETA' if fn==LOOKDOWN else 'BEN')
    right=right or ('BEN' if fn==LOOKDOWN else 'GRETA')
    m=SL.ppm(stage,y);k=m/K.PPM
    walking=fn==WALK2
    if x is None:x=1200-490*d if walking else (1760 if fn==SIDE and stage.startswith("bg_cafe") else 1200)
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
        if stage.startswith("bg_cafe"):kw["live"]={"tables":False,"target":(x,y-1.3*m),**(kw.get("live") or {})}
        opt.update(table=table)
        cy=y-1.13*m
        w=4.10*m
    else:
        cy=y-.78*(high+low)/2
        w=max(2.68*m,(1.19*high-.49*low)*2.15)
    kw.setdefault('pan',(0,0,.98))
    return S(stage,V(x,cy,width or max(w,(gap+1.25)*m)),lambda f:fn(f,left,right,**opt),**kw)

def PAPER(kind='receipt',*,draw=None,scale=1,transition=False,**opts):
    """A close view on a wooden desk. draw(c,x,y,ppm,**opts) overrides the prop."""
    if kind=="wall" and draw is None:return WALL(transition=transition,**opts)
    def paint(f,c):
        wood(c)
        name='lake_map' if kind=='map' else kind
        ppm=scale*(1400 if name=='lake_map' else 2250)
        w,h=(.884,.574) if name=='lake_map' else (.278,.354)
        c.save()
        c.translate(968,552)
        c.rotate(opts.get('rot',0))
        rect(c,-ppm*w/2,-ppm*h/2,ppm*w,ppm*h,'482738',.25)
        c.restore()
        (draw or getattr(T,name))(c,960,540,ppm,**opts)
    return ins(paint,dlg=False,pan=(0,0,1),transition=transition)

def RECEIPT(**kw):return PAPER('receipt',**kw)
def WALL(state=0,*,tiny=False,**kw):
    """Match the chalk, pipes and masonry of the actual boiler room."""
    stage='bg_boiler+'+str(state)
    kw.setdefault('pan',(0,0,.97))
    kw.setdefault('dlg',False)
    kw.setdefault('size','wide')
    return S(stage,V(1695,834,524) if tiny else 'wall',lambda f:None,**kw)
def MAP(**kw):return PAPER('map',**kw)

def bridge(c,b,p):
    """Signed chapter phase -1..0..1. Ice ferns grow inward, then dissolve."""
    a=smooth(1-abs(p))
    if not a:return
    c.save()
    c.push_group()
    for j in range(18):
        side=j%2
        if j<10:x,y=(j//2)*480,1080*side
        else:x,y=1920*side,216+(j//2-5)*216
        r=(470+105*sin(j*13+b))*a
        c.save();c.translate(x,y);c.rotate(j*2.37+.3*b)
        for i in range(6):
            c.rotate(pi/3)
            poly(c,[(0,0),(r*.46,-r*.18),(r,0),(r*.46,r*.18)],'a4e0ed',0,.83)
            stroke(c,[(0,0),(r,0)],'f4ffff',max(1,r*.027))
            for n in (.28,.49,.68,.81):
                for d in (-1,1):
                    length=min(.19,(1-n)*.75)*r
                    stroke(c,[(n*r,0),(n*r+length,d*length)],'f4ffff',max(1,r*.019))
        c.restore()
    rect(c,0,0,1920,1080,'e4faff',ramp(a,.56,1))
    c.pop_group_to_source();c.paint_with_alpha(min(1,a*3))
    c.restore()

def phrases(lid,text):
    words=[]
    for word in text.split():
        words.append(word)
        if word.endswith(('.','!','?','…')) or (lid!='c07_g3' and len(words)==3):
            yield words
            words=[]
    if words:yield words

def speech(c,shot,t,speaker,rigs):
    """One spoken phrase at a time, using filmkit's aligned word counter."""
    from filmkit import core
    import ifnlib as I
    ln=shot.line
    if t<ln['t0']:return
    n=core._aligned_visible(ln,t)[0]
    if not n:return
    for words in (phrases(ln['id'],ln['text']) if ln['who']=='GRETA' and len(ln['text'].split())>3 else [ln['text'].split()]):
        if n<=len(words):break
        n-=len(words)
    text=' '.join(words)
    def screen(r):
        x,y,radius=r['head']
        return (*c.user_to_device(x,y),abs(c.user_to_device_distance(radius,0)[0]))
    px,py,r=screen(speaker)
    heads=[screen(v) for v in rigs.values() if v is not speaker and v and 'head' in v]
    c.save()
    c.identity_matrix()
    side=speaker.get("d") or (1 if px<960 else -1)
    layout=' '.join(ln['text'].split()[:3]) if ln['id']=='c05_g1' else text
    bx,by,sd=core._bubble_clear(c,layout,px,py,r,side,False,heads,1920,1080,True)
    if ln["id"]=="c05_g1" and py-1.14*r>104:
        bx,by,sd=min(1680,max(240,px)),max(58,py-1.23*r-55),side
    if ln['id']=='c01_g2' and speaker.get('pose',{}).get('face_yaw')==0:
        # When she looks straight out, leave the space between the two faces empty.
        bw,bh=core._bubble_box(c,text)
        edge=1920-28-bw/2 if side>0 else 28+bw/2
        yy=max(28+bh/2,py-.36*r)
        if (edge-px)*side>1.17*r+bw/2 and all(
                abs(edge-x)>bw/2+1.3*rr or abs(yy-y)>bh/2+1.3*rr for x,y,rr in heads):
            bx,by,sd=edge,yy,side
    tip=(px+sd*.35*r,py-1.12*r) if sd!=side or abs(bx-px)<.9*r+110 else (px+sd*.92*r,py+.62*r)
    I.bubble(c,text,n,bx,by,tip,6,*core._bubble_size())
    c.restore()
