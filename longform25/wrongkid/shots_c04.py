"""The interview, the label and the thirty-first step."""
from wk_kit import *
G=globals()
NEW_TIME={'c04_n5_01'}  # Thursday after Tuesday's teasing.
WAIVE={
    # Only transient edge crossings during a whip between two clean holds.
    'HEAD_EDGE':{'c04_n1_03','c04_n8_02'},
    # The inverted image follows the viewing angle across the glazed floor.
    # The tile inserts reset their origin. Ben's feet use true gait travel.
    'SLIDE_NO_STEPS':{'c04_n7_02','c04_n7_03','c04_n8_01'},
    'CUT_JUMP':{'c04_n7_03'},
}
TV='wk_tv:day+blue'
def studio(f):
    answer=f.id=='c04_n2'
    flex=f.s.shot.action.endswith('n1_a2')
    u=f.u(.18,.64)
    f.on('ROSIE','sister',cape=True,emo='surprise' if answer else 'happy',
         motion_yaw=0 if flex else .45,face_yaw=0 if flex else .38,
         lean=.15*u if answer else 0,mouth=u if answer else .25,
         reach={'l':(-.24,-.61-.20*u),'r':(.24,-.61-.20*u)} if flex else {},
         elbows={'l':(-.31,-.59),'r':(.31,-.59)} if flex else {})
    f.on('BEN','brother',emo='sad',after=T.held)
    f.on('HOST','mic',d=-1,after=lambda c,r:T.held(c,r,'mic','l',-1),
         reach={'l':(-.19-.115*u,-.57),'r':(.22,-.56 if f.id=='c04_h1' else -.4)},arms_front=True)
def tv(view,**kw):
    return S(TV,view,studio,live=dict(car=False,screen='title'),**kw)
line(G,'c04_n1',tv('stage',tilt=75),tv(V(1160,610,1650)),
     tv(V(1090,798,1110),whip=V(1510,815,843)),cues=['the strongest','the man'])
line(G,'c04_h1',tv(V(1550,780,875),push=1.09))

def mixer(f,c):
    grad(c,0,0,1920,1080,'131331','554372')
    box(c,210,45,1500,685,'232642',36,12)
    c.save();c.rectangle(238,70,1444,630);c.clip()
    grad(c,238,70,1444,630,'2a237a','cc4491')
    for x in range(300,1700,190):halo(c,x,175,65,65,'ffbb73',.7)
    P.person(c,'ROSIE',767,1280,f.t,k=2.65,cape=True,emo='surprise',mouth=.72)
    P.person(c,'BEN',1450,1280,f.t,-1,2.55,emo='sad')
    c.restore()
    box(c,290,181,180,78,'ca2847',12,3);label(c,'LIVE',380,239,57,'ffffff')
    for i in range(13):
        x=308+108*i
        rect(c,x,765,18,250,'17162a')
        y=960-163*f.u(.1,.61) if i==8 else 875+58*sin(i*32)
        box(c,x-36,y,90,42,'ff6241' if i==8 else 'c9d2ec',8,5)
        for j in range(8):
            rect(c,x+29,1000-j*32,12,24,'7ef9c8' if j<6 else 'ffb04a',1 if j<7*f.u()*abs(sin(i+18*f.p)) else .18)
line(G,'c04_n2',tv(V(1080,818,740)),ins(mixer,pan=(0,20,1.04)),cues=['but'])

def replay(f):
    f.sit('BEN','sofa_l',wear=dict(view='back'))
def screen(who):
    def draw(f,c):
        # A separate camera feed for each lower third. Freeze on the TV cut.
        ben=who=='BEN'
        grad(c,0,0,1920,1080,'2a2f9a','c23a9a')
        for i in range(10):
            poly(c,[(960,-160),(247*i-260,1080),(247*i-96,1080)],'ffffff',0,.08,False)
        box(c,184,143,234,92,'df303b',13,5)
        label(c,'LIVE',301,211,64,'ffffff')
        B.fig(c,who,960,1230,1060 if ben else 996,d=-1 if ben else 1,
              emo='sad' if ben else 'smile',cape=False if ben else 'd9302c')
        w=390 if ben else 493
        box(c,960-w/2,815,w,153,'fffaf0',14,7)
        rect(c,970-w/2,824,23,135,'e0303a')
        label(c,'BAG' if ben else 'ROSIE',972,931,110,'2b2550')
    return draw
line(G,'c04_n3',S('wk_living:night+tv','over',replay,live=dict(tv='title'),push=1.2),
     ins(screen('ROSIE')),ins(screen('BEN'),push=1.12,pan=(0,26,1)),cues=['under her','under your'])

def chorus(f):
    for i,x in enumerate((620,855,1500,1720)):
        d=1 if i<2 else -1
        f.on(P.TOWN[[3,8,13,7][i]],(x,1080+45*(i%2)),d=d,emo='happy',
             mouth=.12+.8*f.u(.58,.8),look=(d,.1),lean=d*.08*f.u())
    f.on('BEN',(1170,1160),emo='sad',look=(-.7,.45),after=T.held,
         reach={'l':(-.168-.09*f.u(.38,.8),-.405)})
off=dict(machine=False,lunch=False)
line(G,'c04_n4',S('wk_school:day',V(1170,860,1500),chorus,live=off,push=1.14,parallax='shoulder'))

# Rosie faces left toward Ben. The machine lands to her right, clear of the aisle.
RX,Y=1390,1100
BX=1020
def lunch(i,d):
    def draw(c,r):
        hand='r' if d>0 else 'l'
        x,y=r['hands'][hand]
        if i==1:
            box(c,x-18,y-26,36,45,'fff7e5',4,3)
            rect(c,x-17,y-19,34,12,'e87747')
            stroke(c,[(x+9,y-26),(x+6,y-38),(x-3,y-40)],'454265',4)
        else:
            c.save();c.translate(x,y);c.rotate(-.55*d)
            stroke(c,[(0,14),(0,-28)],'60647c',6)
            for a in (-6,0,6):stroke(c,[(0,-25),(a,-30),(a,-42)],'60647c',3)
            c.restore()
        grasp(c,r['who'],r,hand)
    return draw

def scene(f):
    key=f.s.shot.action
    lift=key=='c04_n5_a1'
    put=f.id=='c04_n7'
    crash=f.id=='c04_n8'
    later=f.id=='c04_n9'
    laugh=key=='c04_n6_a2'
    k=f.k(Y);h=K.height('ROSIE',k)
    drop=.31+.69*f.u(.46,.67) if crash else 0
    for i,seat in enumerate(('bench_l','bench_l2','bench_r','bench_r2')):
        d=1 if i<2 else -1
        snort=laugh and i==1
        phase=f.t if f.id=='c04_n5' else f.u(.04,.47)*.56 if snort else 0
        f.sit(P.TOWN[[3,8,5,7][i]],seat,'table',d=d,t=phase+i*.14+.082*f.p,
              after=lunch(i,d),over=dict(emo='happy' if snort and f.p>.34 else 'surprise',
                                         mouth=f.u(.3,.5) if snort else .08))
    def sister(c):
        if lift:
            # Press to full extension with both wrists against the underside.
            u=f.u(.22,.66)
            r=P.person(c,'ROSIE',RX,Y,f.t,1,k,'idle',
                       cape=True,emo='focused',motion_yaw=0,arms_front=True,
                       reach={'l':(-.207,-.975-.054*u),'r':(.207,-.975-.054*u)})
            T.machine(c,RX,min(y for x,y in r['hands'].values())-.028*h,h*.61)
        elif key.endswith('n9_a3'):
            # Let the shoulders strain and sag. Both palms stay against the same panel.
            x=RX+.133*h
            strain=sin(pi*f.u(.06,.76))**2
            pose=M.pose('kneel',f.t,1,'ROSIE')
            pose.update(cape=True,lean=.38-.16*strain,motion_yaw=1.24,arms_front=True,
                        look=(.8,.3),emo='focused' if f.p<.65 else 'sad')
            pose=T.A.touch(pose,'ROSIE',x,Y,k,l=(x+.245*h,Y-.196*h),r=(x+.245*h,Y-.26*h))
            T.machine(c,RX+.68*h,Y,.61*h)
            pose.setdefault('_vel',(1.1,.3))                    # the cape falls over her back, not only behind her shoes
            r=P.person(c,'ROSIE',x,Y,f.t,1,k,'kneel',**pose)
        elif later:
            r=P.person(c,'ROSIE',RX,Y,f.t,-1,k,cape=True,emo='sad',motion_yaw=0,face_yaw=0,look=(0,.98),lean=.13,face_roll=.15,
                       arms_front=True,reach={'l':(-.145,-.55-.08*f.u()),'r':(.145,-.54-.08*f.u())})
            T.machine(c,RX+.68*h,Y,.61*h)
        else:
            r=T.overhead(c,RX,Y,f.t,k=k,drop=drop,look=(-.9,.12),face_yaw=-.45,
                         emo='surprise' if crash or put else 'smile' if f.id=='c04_n5' else 'neutral',
                         **{a:v for a,v in f.face('ROSIE','ROSIE').items() if a=='mouth'})
        f.s.rigs['ROSIE']=r
    f.put(Y,sister)
    if not (crash or later):
        if put:
            def down(c):
                u=f.u(.04,.81)
                r=P.person(c,'BEN',BX,Y,f.t,k=k,move='crouch',emo='sad',look=(.7,.5),arms_front=True,
                           reach={'r':(.25,-.36+.22*u)})
                x,y=r['hands']['r']
                T.lunchbox(c,x,min(Y,y+.165*r['h']),.24*r['h'])
                grasp(c,'BEN',r,'r')
            f.put(Y,down)
        else:
            f.on('BEN',(BX,Y),after=lambda c,r:T.held(c,r,hand='r'),reach={'r':(.207,-.39)},
                 emo='angry' if f.id=='c04_b1' else 'sad',look=(-.9,.05) if laugh else (.9,.08))
    else:f.put(Y,lambda c:T.lunchbox(c,BX+105,Y,h*.26))
    def money(c):
        u=f.u(.02,.83) if key=='c04_n5_a2' else int(not lift)
        x=RX+.66*h-u*414;y=Y-5-34*sin(pi*f.u(.66,.87)) if crash else Y-5
        oval(c,x,y,13,13,'ffbf39',3)
        stroke(c,[(x+j*8*cos(x/13),y+j*8*sin(x/13)) for j in (-1,1)],'a36720',3)
    f.put(Y+2,money)

def hall(x,y,w,**kw):
    return S('wk_school',V(x,y,w),scene,live=off,**kw)
line(G,'c04_n5',hall(1230,664,2020,tilt=-72),hall(1320,1060,785,pan=(-119,0,1.05)),
     hall(1210,770,1010,pan=(-48,0,1.07)),cues=['because',"she's hungry"])
line(G,'c04_r1',hall(1200,765,1230))
line(G,'c04_n6',hall(1205,797,1030),hall(991,817,1320,pan=(-130,0,1.05)),cues=['and then'])
line(G,'c04_b1',hall(1140,747,937,push=1.07))

def steps(numbers,fall=False):
    g=STEPS(numbers)
    base,track=g.paint,g.track
    if numbers in (30,31):
        # Traverse just one tile in the last two closeups. Camera, sole,
        # label placement and reflection all use that same walk phase.
        from filmkit import core
        span=560/(1580*M.pose('walk',1,1,'BEN')['travel'])
        def clock(p):
            return span*ramp(p,0,.72 if fall else .92)
        def path(t,T):
            name='c04_n8_a1' if fall else 'c04_n7_a3'
            length=next(s.duration for s in core.registry().shots if s.action==name)
            return track(clock(t/length),T)
        g.track=path
    def paint(f):
        if numbers in (30,31):
            proxy=SimpleNamespace(t=clock(f.p),s=SimpleNamespace(length=span),put=f.put,
                                  on=lambda *a,**kw:f.on(*a,t=clock(f.p),**kw))
            base(proxy)
        else:base(f)
        def reflection(c):
            c.save();c.rectangle(0,1100,2400,59);c.clip()
            c.translate(g.track(f.t,f.T)[0]-43,1101);c.scale(.046,-.046)
            c.push_group()
            T.overhead(c,0,0,f.t,k=1,drop=f.u(.72,1)*.31 if fall else 0)
            c.pop_group_to_source();c.paint_with_alpha(.49);c.restore()
        f.put(2,reflection)
    g.paint=paint
    return g
line(G,'c04_n7',hall(1210,890,1170,tilt=48),steps((10,20)),steps(30),cues=['and you walk','thirty'])
line(G,'c04_n8',steps(31,True),hall(592,846,1040,whip=V(1420,670,1790),shake=.67),cues=['and behind'])
line(G,'c04_n9',hall(1580,923,1300),hall(1390,786,691,tilt=16),
     hall(1515,912,927,pan=(32,0,1.085)),cues=['but','she tries'])
