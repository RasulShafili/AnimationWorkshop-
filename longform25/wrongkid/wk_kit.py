"""Snowford shot vocabulary.
line(NS, id, S(...), S(...), cues=[...]) registers shots; S(stage, view, paint, **options); paint(f) queues with f.put / f.on / f.walk.
view: set view name, or V(cx, cy, width of the picture in plate px). All people sizes come from the floor line y."""
from math import sin,cos,pi
import cairo
from filmkit import film
from sets import A,B,optional
from types import SimpleNamespace
from filmkit.lib import K,M,SL,OB,FX
from la_hands import ball,grasp
from la_core import rect,grad,poly,line as stroke,oval,halo,box,label

def _person(c,who,x,y,t,d,k,move,**kw):
    return K.draw(c,who,x,y,{**M.pose(move,t,d,who),**kw},t,k)
P=optional('wk_people') or SimpleNamespace(person=_person,TOWN=K.crowd(12,seed=9))
T=optional('wk_things') or SimpleNamespace()
MOVES={}
GROUP_B={'wk_kitchen','wk_stairs','wk_living','wk_school','wk_tv'}
def clamp(t):return min(1,max(0,t))
def smooth(t):
    t=clamp(t)
    return t*t*(3-2*t)
def ramp(t,a=0,b=1):return smooth((t-a)/(b-a))
def V(cx,cy,w):return cx,cy,1920/w

class S:
    def __init__(g,stage,view,paint,size='medium',pan=(0,0,1.03),track=None,mem=False,air=False,live=None,dlg=None,flat=False,
                 push=False,whip=None,tilt=0,shake=False,parallax=None,transition=None):
        g.push,g.whip,g.tilt,g.shake,g.parallax,g.transition=push,whip,tilt,shake,parallax,transition
        if (B if stage.split(':')[0] in GROUP_B else A) is None and stage.startswith('wk_'):
            stage='living_room'
            if isinstance(view,str):view='medium'

        g.stage,g.view,g.paint,g.size=stage,view,paint,size
        g.pan,g.track,g.mem,g.air=pan,track,mem,air
        g.live,g.dlg,g.flat=live or {},dlg,flat

def ins(paint,mem=False,pan=(0,0,1.04),**kw):
    """Object close-up: paint(f, c) on a 1920 x 1080 sheet."""
    def go(f):
        def draw(c):
            c.save()
            c.translate(1200,675)
            c.scale(1.07,1.07)
            c.translate(-960,-540)
            paint(f,c)
            c.restore()
        f.put(3000,draw)
    return S('wk_street:day',(1200,675,1),go,'close',pan,mem=mem,flat=True,**kw)

def line(ns,lid,*shots,cues=()):
    from filmkit.chapters import beat
    who=WHO[lid]
    beats=[]
    for i,g in enumerate(shots,1):
        name=f'{lid}_a{i}'
        def play(s,g=g):
            f=F(s,g)
            g.paint(f)
            if not g.flat and not f.lit:f.live(**g.live)
        ns[name]=play
        MOVES[name]=g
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
    p=smooth(u/shot.duration)
    x,y,z=shot.camera
    if g.track:
        # Preserve gait speed in the middle. Catch up gently within the first/last four frames.
        edge=min(.14,shot.duration*.12)
        t=min(u,shot.duration-u)
        lag=t*(1-clamp(t/edge))**2
        q=u+(-lag if u<shot.duration/2 else lag)
        x,y=g.track(q,shot.start/film.current().fps+q)[:2]
    if g.whip:
        dest=SL.camera(g.stage,g.whip) if isinstance(g.whip,str) else g.whip
        r=ramp(u/shot.duration,.34,.66)
        x,y,z=(a+(b-a)*r for a,b in zip((x,y,z),dest))
    dx,dy,*scale=g.pan
    end=scale[0] if scale else 1.03
    if g.push:
        zoom=1+(.32 if g.push in (True,'fast') else float(g.push)-1)*ramp(u/shot.duration,.1,.62)
    else:zoom=1
    if g.shake is not False and g.shake is not None:
        start=(.4 if g.shake is True else clamp(g.shake))*shot.duration
        span=min(.36,shot.duration)
        v=clamp((u-min(start,shot.duration-span))/span)
        amp=sin(pi*v)**2/z
        x+=9*amp*sin(8*pi*v)
        y+=6*amp*sin(6*pi*v)
    return dict(camera,cx=x+dx*p,cy=y+(dy+g.tilt)*p,z=z*zoom*(1+(end-1)*p))

WORLD=('ffb453','ffdeb2','59f2e7','9981dd','d54b61','f3a438','7ecaff','fff3cd')
def kit_overlay(c,shot,u,t,camera):
    g=MOVES.get(shot.action)
    if not g:return
    p=u/shot.duration
    if g.parallax:
        x,y,z=shot.camera
        c.save()
        c.translate(960,540)
        c.scale((camera['z']/z)**1.45,(camera['z']/z)**1.45)
        c.translate(-960+(x-camera['cx'])*z*1.45,-540+(y-camera['cy'])*z*1.45)
        foreground(c,g.parallax)
        c.restore()
    rect(c,0,0,1920,1080,WORLD[int(shot.line['id'][1:3])-1],.043)
    if g.whip and .34<p<.66:
        r=(p-.34)/.32
        dest=SL.camera(g.stage,g.whip) if isinstance(g.whip,str) else g.whip
        from math import atan2
        c.save();c.translate(960,540);c.rotate(atan2(dest[1]-shot.camera[1],dest[0]-shot.camera[0]))
        for i in range(44):
            x=(i*359-1850*r)%3400-1700;y=(i*233)%2300-1150
            stroke(c,[(x,y),(x+170+i%7*64,y)],'fffcf3',3+i%8,.52*sin(pi*r)**2)
        c.restore()
    if g.mem:
        rect(c,0,0,1920,1080,'ffcf72',.13)
        for i in range(9):
            c.rectangle(-20,-20,1960,1120);c.set_source_rgba(1,.95,.82,.17);c.set_line_width(170-17*i);c.stroke()

    if g.transition:
        side,draw=(g.transition,_wipe) if isinstance(g.transition,str) else g.transition
        if side not in ('in','out'):raise ValueError("transition side must be in or out")
        remaining=max(0,shot.duration-u-1/film.current().fps) if side=='out' else u
        amount=smooth(1-remaining/min(.25,shot.duration/2))
        if amount:
            c.save()
            draw(c,amount)
            c.restore()

class F:
    def __init__(f,s,g):
        f.s,f.g,f.t,f.p,f.T,f.id=s,g,s.u,min(1,s.u/s.length),s.t,s.shot.line['id']
        f.put=s.put
        f.lit=False
    def live(f,**kw):
        f.lit=True
        module=B if f.s.stage.split(':')[0] in GROUP_B else A
        if module and f.s.stage.startswith('wk_'):
            module.live(f.s,**{k:(v(f) if callable(v) else v) for k,v in kw.items()})
    def u(f,a=0,b=1):return ramp(f.p,a,b)
    def k(f,y):return f.s.scale(y)
    def word(f,w,n=0):
        """seconds since the word (negative before it)"""
        hit=[a for a,_,x in f.s.shot.line['words'] if x.lower().strip('.,!?…\'"')==w.lower()]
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
        f.s.seat(who,move,seat,over={**f.face(name or who,who),**(over or {})},after=after,**kw)
    def town(f,places,move='idle',d=1,seed=0,who=None,z=None,walk=None,**pose):
        """places = [(x, y)...]. Mixed people of the town, each with an own clock."""
        cast=who or P.TOWN
        for i,(x,y) in enumerate(places):
            n=cast[(i*(1 if len(cast)%5==0 else 5)+seed)%len(cast)];dd=d(i) if callable(d) else d
            m=move[i%len(move)] if isinstance(move,(list,tuple)) else move
            q={k:(v(i) if callable(v) else v) for k,v in pose.items()}
            if walk:f.walk(n,x,x+dd*4000,y,walk,dd,1+.07*(i%3),name=f'{n}{i}',z=z,**q)
            else:f.on(n,(x,y),m,dd,z=z,name=f'{n}{i}',t=f.t+.41*i,**q)

    crowd=town

def follow(path,up=0,lead=0):
    def go(u,T):
        x,y=path(u,T)[:2]
        return x+lead,y-up
    return go

def chase(x0,cy,speed=1,d=1,move='run',lead=0,who='BEN',k=1,t0=0,end=None):
    def go(u,T):
        x=x0+(M.pose(move,max(0,u-t0)*speed,d,who)['travel']-M.pose(move,0,d,who)['travel'])*K.height(who,k)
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
    ball(c,x,y,16*s,skin or 'BEN')
DARK='a8714c'

def foreground(c,kind):
    if callable(kind):return kind(c)
    if kind=='lamp':
        rect(c,132,-50,66,1260,'24324b')
        rect(c,145,-50,11,1260,'51627a')
        for y in (262,911):box(c,105,y,120,35,'344763',10)
        poly(c,[(39,-40),(291,-40),(254,216),(76,216)],'25344b',5)
        poly(c,[(72,-30),(258,-30),(227,188),(103,188)],'ffdc88',0)
        poly(c,[(14,-40),(165,-163),(316,-40)],'22304a',6)
        oval(c,165,-161,23,23,'e9aa45',5)
        halo(c,155,85,246,233,'ffd07a',.46)
    elif kind=='branch':
        for i in range(10):
            x=105*i-165;y=385-44*i
            stroke(c,[(x-175,y+46),(x+120,y-60)],'203343',32)
            for j in range(6):
                a=x+j*22;b=y-j*9
                poly(c,[(a-130,b+120),(a,b-20),(a+65,b-61)],'1f4848',0)
            stroke(c,[(x-35,y-4),(x+115,y-67)],'dfedf6',20)
    elif kind=='shoulder':
        oval(c,-105,470,312,423,'382538',0)
        oval(c,-105,1120,466,341,'952c44',6)
        oval(c,-105,847,368,116,'c24050',5)
    elif kind=='seats':
        for i in range(-3,10):
            x=i*308
            box(c,x,954,294,380,'532b43',56,8)
            box(c,x+10,967,274,357,'a33348',47,0)
            box(c,x+46,980,202,14,'ce5b63',7,0)
    else:raise ValueError(kind)

def _wipe(c,amount):
    # A knitted hem crosses the cut. Both halves meet on solid cloth.
    x=-200+amount*2560
    poly(c,[(x-2500,-80),(x,-80),(x-186,1160),(x-2500,1160)],'c52438',0)
    for j in (24,108):
        stroke(c,[(x-j,-80),(x-j-186,1160)],'971e35',15)
    for i in range(33):
        y=i*35;a=x-78-.15*y
        stroke(c,[(a-16,y),(a,y+14),(a+16,y)],'f9756a',8)

def ANVIL(paint=None,behind=None,clear=None,**kw):
    if paint:
        return S('wk_kitchen:day+'+('clear' if clear else 'birthday'),V(1200,850,680),paint,'close',**kw)
    def draw(f,c):
        end=f.id.startswith('c08') if clear is None else clear
        def family(c):
            if behind:return behind(f,c)
            t=f.p*1300/(K.height('BEN',2.94)*M.pose('walk',1,1,'BEN')['travel']) if end else f.t
            x=960+1300*f.p if end else 960
            P.person(c,'BEN',x,1420,t,1,2.94,'walk' if end else 'idle',
                     emo='happy' if not end else 'neutral',motion_yaw=1.1 if end else 0,look=(0,.6),
                     **(dict(reach={'r':(.17,-.55),'l':(-.12+.09*sin(9*t),-.37)}) if end else {}))
        if hasattr(B,'anvil_sheet'):
            B.anvil_sheet(c,f.t,behind=family,tod='clear' if end else 'day')
            if not end:
                x=1780-256*f.u(0,.7)
                B.cake(c,x,892,370,f.t)
                arm(c,2080,815,x+213,876,'ee9b55',94)
                ball(c,x+213,876,52,'DAD')
        else:wood(c)
    return ins(draw,**kw)

def STAIRS(paint=None,**kw):
    kw.setdefault('pan',(1150,-410,1.08))
    return S('wk_stairs',V(700,684,940),paint or (lambda f:None),'wide',**kw)

def FACE(kind='anvil',emo='sad',beam_gap=0,**kw):
    def draw(f,c):
        who='BEN' if kind=='anvil' else 'ROSIE'
        high=kind=='beam'
        blur(c,*dict(anvil=('e5a661','fff6c8'),car=('742153','fe665e'),beam=('153550','bad9ea'))[kind])
        dy=8*sin(19*f.t)*(1-f.u(.1,.6))
        y=1630+(10 if who=='ROSIE' else 0)
        rig=P.person(c,who,960,y+dy,f.t,1,1350/K.height(who),'idle',emo=emo,
                 motion_yaw=0,face_yaw=0,look=(0,-.7 if high else .7),
                 reach={a:(d*.19,-1.06 if high else -.565) for a,d in [('l',-1),('r',1)]})
        if high:
            c.save(); c.translate(0,-beam_gap)
            grad(c,0,-20,1920,234,'355370','132942')
            rect(c,0,156,1920,20,'627e99')
            for x in range(65,1920,190):oval(c,x,96,18,18,'6d91a7',4)
            c.restore()
        elif kind=='car':
            box(c,-120,712,2180,164,'b61828',70,10)
            rect(c,0,825,1920,21,'ff5840')
            box(c,490,732,940,75,'2d2333',44,9)
            for x in range(535,1420,60):rect(c,x,743,15,52,'544e5b')
        elif hasattr(T,'anvil'):T.anvil(c,960,1335,1020,False)
        for side in ('l','r'):grasp(c,who,rig,side)
    return ins(draw,**kw)

def STEPS(number=30,run=False,**kw):
    # True world travel. Keep the same shoe size and seam spacing in both directions.
    d=-1 if run else 1
    move='run' if run else 'walk'
    start=1200-1030*d
    scale=.09
    height=1580*scale
    k=height/K.height('BEN')
    def x(t):return start+M.pose(move,t,d,'BEN')['travel']*height
    def floor(f):
        values=number if isinstance(number,(tuple,list)) else [number]
        pitch=560*scale
        marks=[round(x(f.s.length*(i+.5)/len(values))/pitch) for i in range(len(values))]
        def draw(c):
            grad(c,0,1040,2400,120,'7596ab','ecf9fa')
            for i in range(-1,50):
                a=(i-.25)*pitch
                stroke(c,[(a,1040),(a-16,1160)],'56768a',.65,.6)
                if i in marks:label(c,str(values[marks.index(i)]),a+16,1120,9.36,'526e7a')
            for y in (1075,1110):rect(c,0,y,2400,.65,'628699')
        f.put(1,draw)
        f.on('BEN',(x(f.t),1100),move,d,k=k)
    kw.setdefault('track',follow(lambda u,T:(x(u),1088)))
    return S('wk_street',V(start,1088,1920*scale),floor,'close',flat=True,**kw)

def BEHIND(**kw):
    def box_in_hand(c,r):
        x,y=r['hands']['r']
        if hasattr(T,'lunchbox'):T.lunchbox(c,x,y+69)
        grasp(c,'BEN',r,'r')
    def run(f):
        speed=1210/f.s.length
        for n,x,y in [('BEN',345,1035),('ROSIE',790,1110)]:
            k=f.k(y)*(.88 if n=='BEN' else 1)
            rate=speed/(K.height(n,k)*M.pose('run',1,1,n)['travel'])
            f.walk(n,x,2250,y,'run',speed=rate,k=k,**({'outside':True,'after':box_in_hand} if n=='BEN' else {'cape':True}))
    kw.setdefault('pan',(1210,0,1.03))
    return S('wk_street:day+pizza',V(565,862,1120),run,**kw)

def SLIDE(rescue=False,**kw):
    def glide(f):
        x=535+1250*f.u()
        if hasattr(T,'slide'):
            def draw(c):
                f.rigs(*T.slide(c,x,1110,f.t,k=f.k(1110),u=.8+.2*f.u() if rescue else 1,rescue=rescue))
            f.put(1110,draw)
        else:
            for n,dx in [('BEN',-230),('ROSIE',230)]:
                f.on(n,(x+dx,1100),'face_down',t=1+f.t)
    kw.setdefault('pan',(1250,0,1.03))
    if rescue:kw.setdefault('live',dict(state=1,throw=1,fall=lambda f:.51*f.u(),dust=.48))
    return S('wk_rink:'+('night+slide' if rescue else 'dusk+side'),V(620,969,1210),glide,**kw)

def NOTEBOOK(day=1,page='eggs',**kw):
    def draw(f,c):
        wood(c)
        if hasattr(T,'notebook'):
            T.notebook(c,960,540,700,page,f.u(0,.8) if day==1 else 1)
            if hasattr(T,'pencil'):
                x=2110-638*f.u(0,.52)
                y=448+20*sin(7*f.t)
                arm(c,2090,920,x,y,'4b9760' if f.id.startswith('c05') else '3184d2',134)
                T.pencil(c,x-44,y+32,398)
                ball(c,x,y,70,'OMAR' if f.id.startswith('c05') else 'BEN')
        else:box(c,580,60,760,960,'fff8ed')
    return ins(draw,**kw)
