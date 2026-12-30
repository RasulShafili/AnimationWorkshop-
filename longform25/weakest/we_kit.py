"""Little Kettle shot vocabulary.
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

P=optional('we_people',person=standin,TOWN=['MOM','DAD','JUNE','GRANNY'])
T=optional('we_things')
A=optional('we_placesA')
B=optional('we_placesB')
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

WORLD=('ffb052','ff90ac','ffcf72','ff9638','5369bb','e8f5ff','a9bfca','8fe0d6')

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
    if chapter==7 and TINGS:
        rect(c,0,0,1920,1080,'ffbf55',.095*ramp(t,TINGS[0],TINGS[0]+.6))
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
        if not key.startswith('we_'):return
        mod=A if key.split('+')[0] in ('we_square','we_valley') else B
        if hasattr(mod,'live'):
            mod.live(f.s,**{k:(v(f) if callable(v) else v) for k,v in {**f.g.live,**kw}.items()})
    def crowd(f,*args,**kw):
        if len(args)<10:kw.setdefault('people',P.TOWN)
        return f.s.crowd(*args,**kw)
    def u(f,a=0,b=1):return ramp(f.p,a,b)
    def k(f,y):return f.s.scale(y)
    def step(f):return step(f.T)
    def word(f,w,n=0):
        """seconds since the word (negative before it)"""
        if w.lower()=='ting' and f.id in BEATS:return f.T-BEATS[f.id][n]
        hit=[a for a,_,x in f.s.shot.line['words'] if x.lower().strip('.,!?…\'"')==w.lower()]
        return f.T-hit[n]
    def face(f,name,who):
        return dict(f.s._face(name,None)({}))
    def on(f,who,at='hero',move='idle',d=1,z=None,k=None,name=None,after=None,t=None,**pose):
        if at=='hero' and 'hero' not in SL.marks(f.s.stage)['stand']:at='center'
        x,y=f.s.xy(at) if isinstance(at,str) else at
        name=name or ('BEN' if who=='LBEN' else 'ROSIE' if who.startswith('ROSIE') else who)
        k=k or f.k(y)
        if who=='BEN':pose.setdefault('scarf',f.id[1:3]>='04')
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

def on_side(step):return A.steps(step)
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

import json
from pathlib import Path

def _beats():
    out=Path(__file__).parent/'out'
    try:
        words=json.loads((out/'words.json').read_text())
        lines=json.loads((out/'global.json').read_text())['lines']
    except FileNotFoundError:
        return {}
    hits={}
    for l in lines:
        lid=l['id']
        if lid not in ('c02_n6','c06_n3','c07_n12','c07_n13','c07_n14','c07_n16'):continue
        targets={'note'} if lid=='c02_n6' else {'ting','ding'}
        hits[lid]=tuple(a for a,b,w in words if l['t0']<=a<l['t1'] and w.lower().strip('.,!?') in targets)
    return hits

BEATS=_beats()
TINGS=tuple(t for lid,v in BEATS.items() if lid.startswith('c07') for t in v)
def step(t):
    """Absolute film time. First hit arrests payout. Six strokes follow."""
    return sum(clamp((t-a)/.44) for a in TINGS[1:])

def travel(t):
    """Strokes after the same in-step easing used by T.pull and A.lift."""
    v=step(t)
    return int(v)+smooth(v-int(v))

def lift(t,k=1):
    return A.lift(step(t),k)

def bridge(c,b,p):
    a=smooth(1-abs(p))
    c.save();c.push_group()
    c.translate(960+p*1600,540)
    if b==1:
        for x in (-830,-260,310):
            box(c,x,-505,540,1010,'b83241' if p<0 else '974c38',34,10)
            box(c,x+34,-458,472,886,'9bdbea',22,9)
            poly(c,[(x+58,-430),(x+448,-430),(x+58,284)],'d8fcff',0,.72)
    elif b==2:
        c.rotate(.28*p)
        box(c,-690,-405,1380,810,'c28b54',24,10)
        box(c,-690,-405,1380,705,'ffdfa4',24,10)
        for x in range(-600,601,120):
            for y in (-355,240):rect(c,x,y,60,54,'be4431')
        for r,col in [(236,'c65b31'),(207,'ffbf48')]:oval(c,0,-53,r,r,col,8)
        for i in range(8):
            oval(c,145*cos(i*pi/4),-53+145*sin(i*pi/4),34,34,'ce4130',4)
        for x in (-450,0,450):oval(c,x,350,36,20,'674438',4)
    elif b==3:
        for col,w in [('513445',96),('dfa452',80)]:stroke(c,[(-3000,0),(3000,0)],col,w)
        for i in range(-34,35):stroke(c,[(92*i,-36),(92*i+45,36)],'925731',12)
    elif b==4:
        from la_hands import ball
        for j in (-1,1):
            x=j*410+11*sin(39*p)
            arm(c,x*1.4,790,x,-40,'357eda',114)
            ball(c,x,-40,78,'BEN',7)
        box(c,-2420,33,4840,90,'a25738',12,6)
        rect(c,-2415,42,4830,18,'ffc85d')
    elif b==5:
        for x in (-630,630):box(c,x-38,-1300,76,2600,'85423a',14,7)
        for y in range(-900,901,420):box(c,-680,y-36,1360,72,'da8849',12,7)
    elif b==6:
        for j in (-1,1):
            T.rope(c,[(j*2400,-81),(j*211,-81)],68,True)
            for i in range(-4,5):
                stroke(c,[(j*218,-81+6*i),(j*114,-81+12*i),(j*(52+7*i),-81+31*i)],'ffe6bc',8)
        stroke(c,[(-222,-81),(222,-81)],'ffcb57',9)
    else:
        box(c,-2700,207,5400,160,'965544',8,8)
        for x in range(-2300,2500,240):stroke(c,[(x,214),(x+24,361)],'58354a',5)
    c.pop_group_to_source();c.paint_with_alpha(a);c.restore()

def _value(v,f):return v(f) if callable(v) else v
def _place(name,tod):
    if name in ('home','street','bridge') and 'we_'+name not in SL.S.DRAW:name='square'
    return 'we_'+name+':'+('day+festival' if tod=='gold' else tod)

def DOOR(home=False,fall=0,paint=None,tod=None,**kw):
    if home:kw.setdefault('live',dict(fall=fall))
    def go(f):
        def draw(c):
            if f.id in ('c07_n11','c07_b3'):
                f.s.rigs['BEN']=T.ting(c,1180,1010,f.t,1,.78,beat=-.5,scarf=True,mic=False,
                                       face_yaw=.8-1.2*f.u(.25,.65),look=(.8,-.6),**f.face('BEN','BEN'))
                T.microphone(c,1340,1010,.78,-1,stand=True,height=325)
                return
            f.s.rigs['BEN']=T.push(c,1478,950,f.t,1,1 if home else .93,_value(fall,f),home,f.id[1:3]>='04',
                                   draw=False,**f.face('BEN','BEN'))
        f.put(974,draw)
        if paint:paint(f)
    return S(_place('home' if home else 'square',tod or ('sunrise' if home else 'day')),
             V(1410,707,1190),go,**kw)

def TING(hold=False,**kw):
    def paint(f,c):
        from la_hands import ball
        blur(c,*({'02':('704459','ffb362'),'06':('607c98','cedde6')}.get(f.id[1:3],('445378','efb665'))))
        times=BEATS.get(f.id,())
        dt=min((f.T-a for a in times),key=abs,default=10)
        contact=.67 if hold else 1-smooth(abs(dt)/.20)
        x,y=790,106
        arm(c,195,-110,x,y,'2472d1',172)
        T.triangle(c,x,y,6)
        ball(c,x,y,101,'BEN',7)
        tx,ty=x+222,y+624
        angle=-.31-.48*(1-contact)
        bx,by=tx+510*cos(angle)+175*(1-contact),ty+510*sin(angle)
        arm(c,2070,815,bx,by,'2576da',175)
        T.beater(c,bx,by,tx,ty,6)
        ball(c,bx,by,100,'BEN',7)
        if not hold:T.ring(c,tx,ty,2.6,clamp(dt/.55))
    return ins(paint,**kw)

def REVEAL(kind='crane',paint=None,tod=None,**kw):
    home=kind=='omar'
    stage=_place('home' if home else 'street',tod or ('sunrise' if home else 'day'))
    def go(f):
        if kind=='crane':
            def hello(c):
                tyre=(712+5*sin(2*f.t),626)
                f.s.rigs['BEN']=T.hello(c,618,1040,f.t,tyre=tyre)
            f.put(1040,hello)
        else:
            f.on('BEN',(894,1050),'idle',1,k=.94,emo='surprise')
            def draw(c):
                if home:r=T.omar(c,1820,1010,f.t,-1,.96,lean=-.22)
                else:r=T.on_ladder(c,1660,1090,f.t,-1,.92,rung=4,_mq_air=True)  # feet planted on ladder rung
                f.s.rigs['OMAR']=r
                x=1780-1610*f.u(.22,.89)
                if home:
                    box(c,x-225,-50,450,1450,'834839',28,9)
                    for i in range(5):box(c,x-187+i*78,-50,28,1450,'ae6542',14,0)
                else:B.tree_round(c,x,1170,3.4,31,B.leaves)
            f.put(1170,draw)
        if paint:paint(f)
    if kind=='crane':
        stage+='+truck'
        kw.setdefault('live',dict(reveal=lambda f:f.u(.25,.85)))
    elif home:kw.setdefault('live',dict(fall=1))
    else:
        stage+='+lamp'
        kw.setdefault('live',dict(fall=1))
    kw.setdefault('whip',V(1200,664,2400))
    kw.setdefault('pan',(0,0,.91))
    return S(stage,V(896,690,1360),go,**kw)

def BALLOON(shrink=0,tod='gold',paint=None,**kw):
    kw.setdefault('live',dict(balloon=False))
    def go(f):
        def draw(c):
            stroke(c,[(772,200),(1280,817)],'583550',6)
            T.balloon(c,1280,817,.595,_value(shrink,f),f.T)
        f.put(820,draw)
        if paint:paint(f)
    return S(_place('square',tod),V(1200,572,2010),go,'wide',**kw)

def CATCH(**kw):
    def paint(f,c):
        from la_hands import ball
        wood(c,'9c5044','efa052')
        for i in range(89):
            x,y=(367*i+83*i*i)%1990,(197*i+89*i*i)%1110
            c.save();c.translate(x,y);c.rotate(i*2.1)
            oval(c,0,6,49,23,'8b4338',0,.45)
            oval(c,0,0,46,22,('d93824','ffbe32','ed7025')[i%3],3)
            stroke(c,[(-27,0),(58,0)],'983522',3);c.restore()
        for d in (-1,1):
            x,y=960+d*(279+9*sin(f.t*41)),360+8*sin(f.t*33+d)
            X=960+d*775
            arm(c,X,1240,x,y,'236ccc',126)
            stroke(c,[(X-24*d,1180),(x-24*d,y)],'4595fb',31)
            arm(c,x+74*d,y+132,x+55*d,y+99,'194da6',144)
            ball(c,x,y,97,'BEN',7)
    return ins(paint,**kw)

def ROPE(rescue=False,tod='gold',paint=None,team=('BEN',),**kw):
    profile='pan' not in kw and 'whip' not in kw
    def go(f):
        def draw(c):
            if rescue:
                v=step(f.T)
                # The profile sees the leading section only. The tail leaves
                # frame left. Keep one extra body beyond the crop for motion.
                early=f.id in ('c07_n8','c07_n9','c07_n10')
                names=['OMAR','MAYOR','TOWN4','TOWN5','TOWN9','TOWN19','TOWN25']
                if f.id in ('c07_n13','c07_n14','c07_n15','c07_n16'):names[2:5]=P.FIFTY[1:4]
                if early:names.insert(0,'BEN')
                rigs=[]
                for i,n in reversed(list(enumerate(names))):
                    pose={}
                    if early:pose['lean']=-.13-.083*sin(5*f.T+2.7*i)
                    elif f.id=='c07_n12' and TINGS:pose['lean']=-.14-.07*ramp(f.T,TINGS[0],TINGS[0]+.31)
                    elif f.id=='c07_n15':pose['lean']=-.16-.013*sin(3*f.T)
                    else:pose['lean']=-.15-.022*sin(2.7*f.T+.8*i)
                    r=T.pull(c,n,1160-203*i,985,f.T,1,1,v,755,False,**pose)
                    rigs.append((n,r))
                x=1320-52*travel(f.T)
                T.rope(c,[(-60,755),(x,755)],14)
                T.rope(c,[(x,755),(2220,755)],14,True)
                for n,r in rigs:
                    T.grips(c,r)
                    f.s.rigs[n]=r
                poly(c,[(x-20,747),(x+22,747),(x+36,858),(x,832),(x-20,858)],'ca3034',4)
            else:
                near=team if f.id!='c08_n4' or team!=('BEN',) else ('BEN','OMAR','MAYOR','TOWN4','TOWN9','TOWN19','TOWN25')
                a,b=T.tug(c,1200,907,f.t,1,.90,7,near)
                for n,r in zip(near,a):f.s.rigs[n]=r
        f.put(985,draw)
        if paint:paint(f)
    if rescue:
        kw.setdefault('live',dict(end=2220,balloon=False,turn=lambda f:travel(f.T)*52/70))
    g=S(_place('square' if rescue else 'bridge','day' if rescue and tod=='gold' else tod)+('+rescue' if rescue else ''),
             V(1200,690,2400),go,'wide',**kw)
    g.profile=profile
    return g
