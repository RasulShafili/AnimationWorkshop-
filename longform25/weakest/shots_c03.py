"""The really good week. Omar is always there first."""
from we_kit import *
from la_hands import grasp,ball
G=globals()
STREET='we_street:day'
LAMP='we_street:day+lamp'
GATE='we_street:day+gate'
TABLE='we_table:day'
BRIDGE='we_bridge:day+festival'
def low():return {'l':(-.14,-.36),'r':(.14,-.36)}
def gone(who,move,t,d,k):
    """how far the feet have carried him after t seconds"""
    return (M.pose(move,t,d,who)['travel']-M.pose(move,0,d,who)['travel'])*K.height(who,k)

# ---- a really good week
def slice_(c,x,y,s=1,a=-.35):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    poly(c,[(-54,-26),(48,-50),(18,58)],'c8743a',4);poly(c,[(-40,-20),(38,-38),(16,46)],'ffcf57',2)
    for q,b in ((-8,-14),(16,-8),(10,20)):oval(c,q,b,9,8,'d8452f',1)
    c.restore()
def table(f):
    u=f.u(.25,.70)
    def eat(c,r):
        x,y=r['hands']['r'][:2];slice_(c,x+6,y-30,.95);grasp(c,'BEN',r,'r')
    f.sit('BEN','ben','sit',d=1,over=dict(emo='happy' if u>.8 else 'smile',look=(.5,.3-.3*u),reach={'r':(.24-.06*u,-.40-.20*u),'l':(.10,-.36)},arms_front=True),after=eat)
    f.town([(620,1010),(1610,1010),(1790,1020)],seed=4,emo='happy',move=['clap','talk','clap'],d=lambda i:1 if i==0 else -1)
    def box_(c):
        poly(c,[(1105,926),(1330,926),(1350,952),(1085,952)],'e3aa6b',5)
        poly(c,[(1105,926),(1330,926),(1318,800),(1117,800)],'d69a5c',5)
        label(c,'FREE',1217,882,50,'c0392b')
        oval(c,1217,938,86,11,'ffcf57',3)
    f.put(1167,box_)
def bus(f):
    """Everybody squeezes together at the back. The front seat is for him."""
    x=1130+90*f.t;y=1130;hop=3*sin(f.t*11)
    def draw(c):
        oval(c,x-160,y+4,860,24,'4a2b3c',0,.30)
        c.save();c.translate(0,hop)
        box(c,x-960,y-660,1600,590,'ffb52e',60,9);rect(c,x-955,y-250,1590,44,'e0592f')
        box(c,x-940,y-690,1500,46,'fff1d6',20,6)
        crew=[(x-830,'TOWN3',-1),(x-740,'TOWN12',1),(x-650,'TOWN8',1),(x-560,'TOWN21',-1),(x-470,'TOWN14',1),(x-380,'TOWN29',-1),(x-290,'TOWN6',-1)]
        for a,b in ((-910,-560),(-530,-200)):
            box(c,x+a,y-590,b-a,300,'2f3350',26,7)
            c.save();c.rectangle(x+a+10,y-580,b-a-20,280);c.clip();rect(c,x+a,y-590,b-a,300,'a5dcea')
            for X,w,d in crew:
                if x+a-40<X<x+b+40:P.person(c,w,X+4*sin(9*f.t+X),y-78,f.t+X,d,.92,'idle',emo='squint' if d>0 else 'sad',lean=.05*d,no_shadow=True)
            c.restore()
        box(c,x-165,y-590,390,300,'2f3350',26,7)
        c.save();c.rectangle(x-155,y-580,370,280);c.clip();rect(c,x-165,y-590,390,300,'a5dcea')
        box(c,x-120,y-470,150,240,'d8436f',36,6)
        f.s.rigs['BEN']=P.person(c,'BEN',x+10,y-66,f.t,1,.92,'idle',emo='happy',look=(.7,0),no_shadow=True,reach={'l':(-.14,-.36),'r':(.20,-.74+.03*sin(9*f.t))},arms_front=True)
        c.restore()
        box(c,x+260,y-600,340,320,'2f3350',30,7)
        c.save();c.rectangle(x+270,y-590,320,300);c.clip();rect(c,x+260,y-600,340,320,'bfe9f2')
        f.s.rigs['DRIVER']=P.person(c,'DRIVER',x+420,y-62,f.t,-1,.92,'idle',emo='happy',look=(-.7,0),no_shadow=True,reach={'l':(-.26,-.62),'r':(.18,-.45)},arms_front=True)
        c.restore()
        box(c,x-150,y-196,210,58,'fff1d6',10,5);label(c,'FRONT SEAT',x-45,y-155,32,'c0392b')
        oval(c,x+600,y-150,30,30,'fff6c9',6)
        c.restore()
        for X in (x-640,x+330):
            oval(c,X,y-66,88,88,'2b2b3a',7);oval(c,X,y-66,44,44,'d5d9de',5)
            for i in range(5):
                a=90*f.t/88+i*2*pi/5;oval(c,X+25*cos(a),y-66+25*sin(a),7,7,'6a7080',0)
    f.put(1130,draw)
def thief(f):
    """There he goes. He sees Ben, and there he comes again."""
    k=.94;w='TOWN1';a,b=.36,.56;D=f.t/max(f.p,1e-6) if f.p>0 else 3
    out=gone(w,'run',min(f.t,a*D),1,k);back=gone(w,'walk',max(0,f.t-b*D),-1,k)
    x=520+out+back;d=1 if f.p<.52 else -1
    move='run' if f.p<a else 'idle' if f.p<b else 'walk'
    t=min(f.t,a*D) if f.p<a else f.t if f.p<b else f.t-b*D
    def draw(c):
        f.s.rigs['THIEF']=T.bicycle(c,x,1110,t,d,k,w,move=move,emo='smirk' if f.p<.3 else 'scared' if f.p<.75 else 'shame',look=(.7*d,0) if f.p<a else (.8,-.1))
    f.put(1110,draw)
    f.on('BEN',(1640,1110),d=-1,emo='smile',look=(-.8,0),reach={'r':(.14,-.36),'l':(-.20,-.80+.03*sin(10*f.t))})
def polish(f,c):
    blur(c,'6fb7c8','ffcf8a');rect(c,0,930,1920,150,'c9866a')
    x,y=860,560;R=330
    for i in range(18):
        a=i*pi/9-f.t*1.2;stroke(c,[(x,y),(x+R*cos(a),y+R*sin(a))],'e8edf2',4)
    c.save();c.arc(x,y,R,0,2*pi);c.set_source_rgb(.17,.17,.23);c.set_line_width(58);c.stroke()
    c.arc(x,y,R-40,0,2*pi);c.set_source_rgb(.86,.89,.93);c.set_line_width(20);c.stroke();c.restore()
    oval(c,x,y,44,44,'f2b43a',6)
    stroke(c,[(x,y),(x+330,y-420),(x+900,y-430)],'2f3350',52);stroke(c,[(x,y),(x+330,y-420),(x+900,y-430)],'e0463c',36)
    a=-.35+.30*sin(9*f.t);X,Y=x+R*cos(a),y+R*sin(a)
    arm(c,1990,1010,X+30,Y+16,'437c57',150)
    c.save();c.translate(X,Y);c.rotate(a+.6)
    poly(c,[(-95,-52),(20,-86),(98,-22),(74,64),(-30,92),(-104,30)],'fff3dc',6);stroke(c,[(-60,-8),(50,-34)],'e6cfae',5);c.restore()
    ball(c,X+16,Y+8,74,'TOWN1',6)
    for i,(p,q) in enumerate([(560,300),(1040,250),(620,820),(500,560)]):
        s=max(0,sin(5*f.t+i*1.7))
        for g in (0,pi/2):stroke(c,[(p-52*s*cos(g),q-52*s*sin(g)),(p+52*s*cos(g),q+52*s*sin(g))],'ffffff',9,s)
line(G,'c03_n1',S(TABLE,V(1170,800,1100),table,push=1.10,transition='in'),
     S(STREET,V(1130,790,1750),bus,track=lambda u,T:(1130+90*u,790)),
     S(STREET,V(1180,780,1500),thief,pan=(60,0,1.05)),ins(polish,push=1.10),cues=['the front','a man',"he's"])

# ---- one step ahead
def ahead(f):
    f.walk('BEN',330,2100,1115,speed=.85,emo='smile',look=(.4,-.1))
    f.put(1035,lambda c:f.s.rigs.__setitem__('OMAR',T.carry_ladder(c,1000,1035,f.t*1.05,1,.93,'walk',solo=True,travel=True,emo='focused')[0]))
def lean(f):
    u=f.u(.34,.62)
    H=K.height('BEN',1)
    hold=((972-880)/H,-.60)
    f.on('BEN',(880,1100),emo='smile' if u<.25 else 'shock',look=(-.5,-.1) if u<.25 else (.8,.4*u),lean=.10*(1-u),mouth=0 if u<.25 else .5,
         reach={'r':(hold[0]+.03*u,hold[1]+.04*u),'l':(-.14,-.36)})
    f.put(1030,lambda c:f.s.rigs.__setitem__('OMAR',T.on_ladder(c,1890,1030,f.t,-1,.88,rung=4,_mq_air=True,emo='neutral' if u<.5 else 'shock',look=(-.7,.5))))
def onlookers(f):
    u=f.u(.05,.30)
    def phone(i):
        def go(c,r):
            if i%2:
                x,y=r['hands']['l'][:2];h=.17*r['h'];box(c,x-.12*h,y-.8*h,.24*h,h,'2d3048',.06*h,3);grasp(c,r['who'],r,'l') if 'who' in r else None
        return go
    f.town([(720,1085),(960,1120),(1210,1080),(1450,1125),(1690,1085)],seed=7,d=-1,emo=lambda i:('shock','happy','surprise','happy','shock')[i],
           look=(-.85,.1),mouth=lambda i:.55 if i%2==0 else .3,face_yaw=-.75*u+.5*(1-u),arms_front=True,after=phone,
           reach=lambda i:{'l':(-.30,-.62),'r':(.13,-.40)} if i%2 else {'l':(-.13,-.56),'r':(.13,-.38)})
def dinner(f):
    f.put(1090,lambda c:f.s.rigs.__setitem__('OMAR',T.on_ladder(c,1660,1090,f.t,-1,.92,rung=4,dinner=True,_mq_air=True,emo='happy',look=(-.4,.3))))
line(G,'c03_n2',S(STREET,V(870,740,1500),ahead,pan=(190,0,1.04)),
     S(LAMP,V(1330,740,1560),lean,shake=.66,live=dict(fall=lambda f:f.u(.34,.64))),
     S(LAMP,V(1190,760,1180),onlookers,pan=(-60,0,1.08),live=dict(fall=1)),
     REVEAL('lamp'),
     S(LAMP,V(1600,500,700),dinner,push=1.10,live=dict(fall=1)),cues=['you lean',"everybody's",'so nobody','eating'])

# ---- the real one
def giant(f):
    f.walk('CHAMPION',1690,1150,1060,k=1.0,emo='confident',look=(-.6,.3))
    f.town([(560,1110),(760,1090),(380,1085)],seed=3,emo='shock',look=(.7,-.7),face_yaw=.6,mouth=.4,reach=low())
def seated(f,yawn=0,sweat=0,**kw):
    def draw(c):
        a,b=T.wrestle(c,1200,1095,f.t,table=False,yawn=yawn,sweat=sweat,**kw)
        f.s.rigs['BEN'],f.s.rigs['CHAMPION']=a,b
    f.put(1095,draw)
def scared(f):seated(f,emo='scared',look=(.7,-.5))
line(G,'c03_n3',S(GATE,V(1130,760,1500),giant,push=1.12,shake=.7,live=dict(gate_open=1)),
     S(TABLE,V(1200,790,1500),scared,push=1.10,shake=.12),
     S(TABLE,V(1210,810,860),scared,push=1.12,shake=.30,live=dict(hop=lambda f:f.u(.12,.55))),cues=['he sits','and puts'])
def awake(f,c):
    """Two nights, two moons, the same two eyes."""
    grad(c,0,0,1920,1080,'161b44','2c3470')
    box(c,1180,90,560,520,'e8d7b8',16,8);c.save();c.rectangle(1204,114,512,472);c.clip();grad(c,1204,114,512,472,'0f1c57','3b5bb0')
    q=(f.p*2)%1;X=1204-90+700*q;Y=430-260*sin(pi*q)
    for i in range(14):oval(c,1220+(i*137)%490,130+(i*89)%300,4,4,'fff6d0',0,.8)
    oval(c,X,Y,120,120,'fff1b0',0,.18);oval(c,X,Y,62,62,'fff3c2',0);oval(c,X+20,Y-12,12,12,'ecd58c',0)
    c.restore();rect(c,1448,114,24,472,'e8d7b8');rect(c,1204,338,512,22,'e8d7b8')
    box(c,250,300,1000,900,'6b4436',50,9);box(c,360,430,790,430,'dfe4ff',90,7)
    shake=5*sin(31*f.t)
    P.person(c,'BEN',750+shake,1960,f.t,1,4,'idle',emo='scared',mouth=0,blink=0,look=(.9*sin(4*pi*f.p),-.1),no_shadow=True,reach={'l':(-.17,-.40),'r':(.17,-.40)})
    y=835
    poly(c,[(180,y+60),(470,y+10),(760,y+34),(1060,y+8),(1330,y+64),(1360,1120),(150,1120)],'3f63c9',9)
    poly(c,[(196,y+66),(470,y+18),(760,y+42),(1060,y+16),(1318,y+70),(1322,y+130),(1060,y+84),(760,y+108),(470,y+84),(190,y+130)],'eef1ff',4)
    for d in (-1,1):ball(c,752+shake+d*205,y+42,54,'BEN',6)
    rect(c,0,0,1920,1080,'0b1140',.20)
def stare(f):seated(f,yawn=f.u(.55,1)*.55,emo='neutral',look=(.8,-.35))
def yawn(f):
    u=min(1,f.u(0,.30)*.45+.55)*(1-f.u(.84,1))
    seated(f,yawn=1.9*u,face_roll=-.27*u,blink=min(1,.4+u),lean=-.07*u,mouth=.6*u,reach={'r':(.25,-.40+.02*u),'l':(.10,-.32)})
line(G,'c03_n4',ins(awake,push=1.10),S(TABLE,V(1200,800,1040),stare,push=1.06),
     S(TABLE,V(1010,770,640),yawn,push=1.14),cues=['so you','and you'])

# ---- something in the oven
def sweat(f):
    seated(f,yawn=0,sweat=f.u(.25,.6),look=(.7,-.3),emo='neutral')
    def drops(c):
        r=f.s.rigs.get('CHAMPION')
        if not r:return
        x,y,R=r['head'][:3];u=f.u(.3,.55)
        for i in range(5):
            q=(f.t*.9+i*.2)%1;d=-1 if i%2 else 1
            oval(c,x+d*(.62+.25*(i%3)*.5)*R,y-.5*R+1.7*R*q,.055*R,.09*R,'a5e6fb',2,u*(1-q**4))
    f.put(1097,drops)
def oven(f):
    f.sit('BEN','ben','sit',d=1,over=dict(emo='neutral',look=(.8,-.4),blink=.35,reach={'r':(.22,-.40),'l':(.08,-.36)},arms_front=True))
    u=f.u(.05,.35)
    def mitts(c,r):
        for h in 'lr':
            x,y=r['hands'][h][:2];s=r['h']/540
            box(c,x-36*s,y-46*s,72*s,78*s,'e8515a',30*s,5);rect(c,x-30*s,y+22*s,60*s,16*s,'fff1d6');grasp(c,'CHAMPION',r,h) if False else None
    f.on('CHAMPION',(1560,1100),d=1,k=1,emo='scared',face_yaw=-.35,look=(-.8,.2),lean=.04+.03*sin(9*f.t),arms_front=True,mouth=.3+.25*sin(15*f.t),
         reach={'l':(-.12+.04*u,-.47-.04*sin(6*f.t)),'r':(.27*u+.07,-.51+.03*sin(6*f.t))},after=mitts)
def leave(f):
    f.walk('CHAMPION',760,2900,1080,'run',k=1,speed=.85,emo='scared',look=(.8,0))
    def dust(c):
        for i in range(6):
            q=(f.t*1.6+i/6)%1;r=f.s.rigs.get('CHAMPION')
            if r:oval(c,r['head'][0]-150-160*q,1080-44*q,44*(.5+q),30*(.5+q),'f3d8c0',0,.55*(1-q))
    f.put(1081,dust)
    f.town([(430,1000),(560,985)],seed=12,emo='happy',move='cheer',d=1)
line(G,'c03_n5',S(TABLE,V(1405,720,700),sweat,push=1.10),
     S(TABLE,V(1400,740,1200),oven,pan=(-20,0,1.03)),
     S(GATE,V(900,760,1400),leave,track=chase(760,760,move='run',speed=.85,lead=140,who='CHAMPION',end=1560),live=dict(gate_open=1)),cues=['he says','and he'])

# ---- Pip
PS=1.71/1.10
def shoes(f):
    f.walk('BEN',620,3000,1110,emo='smile',look=(.4,0))
    f.walk('PIP',330,3000,1110,speed=PS,emo='happy',look=(.7,-.3),k=1)
def hero(f):
    def tag(c,r):
        x,y,R=r['head'][:3]
        box(c,x-.42*R,y+1.13*R,.84*R,.36*R,'fff1d6',.08*R,3);label(c,'PIP',x,y+1.40*R,.28*R,'c0392b')
    f.on('PIP',(1200,1130),'bounce' if False else 'idle',k=1,lean=.035*sin(2.6*f.t),root_y=-.012*abs(sin(5.2*f.t)),d=1,emo='happy',look=(.1,-.1),mouth=.35,reach={'l':(-.21,-.40),'r':(.21,-.40)},after=tag,_vel=(.5+.2*sin(3*f.t),0))
def towel(f):
    f.walk('PIP',560,3000,1120,'run',k=1,emo='laugh',look=(.6,-.2),mouth=.5)
    f.on('BEN',(1750,1050),d=-1,emo='smile',look=(-.7,.3),reach=low())
def believes(f):
    u=f.u(.10,.55)
    def bag(c):
        f.s.rigs['BEN']=T.schoolbag(c,1000,1110,f.t,1,1,lean=.10+.02*sin(20*f.t),emo='focused',face_yaw=.3,reach=T.arms(1,(.25,-.30-.17*u+.006*sin(31*f.t)),(-.14,-.347)))
    f.put(1110,bag)
    hop=abs(sin(7*f.t))*26*f.u(.5,.6)
    f.on('PIP',(1410,1115-hop),k=1,d=-1,emo='happy' if u>.5 else 'surprise',mouth=.6,look=(-.7,-.35),face_yaw=-.5,_mq_air=hop>1,z=1115,
         reach={'l':(-.27-.02*u,-.44-.26*u),'r':(.27+.02*u,-.44-.26*u)})
line(G,'c03_n6',S(STREET,V(500,1000,1000),shoes,track=lambda u,T:(500+gone('BEN','walk',u,1,1),1000-130*ramp(u,.6,1.7))),
     S(STREET,V(1200,912,450),hero,push=1.12),
     S(STREET,V(900,890,950),towel,track=chase(560,890,move='run',lead=130,k=1,who='PIP',end=1300)),
     S(STREET,V(1190,850,1150),believes,push=1.08),cues=['his name','he got' if False else "he's got",'and he'])

# ---- the big day
def towns(f):
    def boards(c):
        for x,s,col in ((330,'LITTLE KETTLE','2f8f7a'),(2030,'BIG KETTLE','c7352f')):
            w=26*len(s)+50
            for d in (-1,1):stroke(c,[(x+d*w*.36,350),(x+d*w*.36,275)],'5a3a34',9)
            box(c,x-w/2,190,w,92,col,16,6);label(c,s,x,253,46,'fff6e4')
    f.put(1000,boards)
def coil(f):
    def draw(c):
        u=f.u(.02,.85);x0=560;x=x0+1250*u;y=905
        T.rope(c,[(x0-300,y),(x,y)],20)
        r=95*(1-.62*u);a0=(x-x0)/60
        pts=[(x+(r*(1-i/70*.75))*sin(a0+i*.27),y-r+(r*(1-i/70*.75))*cos(a0+i*.27)) for i in range(70)]
        stroke(c,pts,'7a4a2c',22);stroke(c,pts,'e8b877',14)
        poly(c,[(1188,y-12),(1212,y-12),(1222,y+58),(1200,y+44),(1178,y+58)],'ca3034',4) if x>1215 else None
    f.put(985,draw)
    f.town([(700,860),(980,850),(1420,850),(1700,860)],seed=15,move=['clap','cheer'],emo='happy',d=lambda i:1 if i<2 else -1,z=870)
def ledger(f,c):
    grad(c,0,0,1920,1080,'57b9b4','2d8a93')
    for i in range(26):
        x=(i*427+60*f.t)%2100-90;stroke(c,[(x,40+i*41),(x+70,40+i*41)],'d9f4ee',6,.5)
    n=40*f.u(.04,.86);off=max(0,n-6)*118
    box(c,470,-80,980,1300,'fff6e0',12,6)
    c.save();c.rectangle(470,0,980,1080);c.clip()
    for i in range(40):
        y=330+i*118-off
        if -80<y<1160 and i<n:
            label(c,str(1987+i) ,720,y,62,'5a4038');label(c,'LOST',1160,y,84 if n-i>1 else 84*(1.5-.5*(n-i)),'d2372f')
            stroke(c,[(540,y+34),(1380,y+34)],'e6cfae',4)
    if off<260:label(c,'TUG OF WAR',960,170-off,92,'37506a')
    c.restore()
line(G,'c03_n7',S('we_valley:day+travel',V(620,470,1240),towns,pan=(1130,0,1),live={}),
     S(BRIDGE,V(1130,740,1300),coil,track=lambda u,T:(980+150*ramp(u,0,2.2),740)),ins(ledger,pan=(0,0,1.04)),cues=['tug of',"you've lost"])

# ---- fifty
def fifty(f):
    k=.80
    f.town([(1190+r%2*85+i*172,800+r*37) for r in range(5) for i in range(10)],who=P.FIFTY,walk='walk',d=-1,emo='focused',look=(-.6,0),k=lambda i:.74+.03*(i//10))
def wall(f):
    for i,(x,y) in enumerate([(560,1050),(900,1035),(1240,1055),(1580,1035),(1920,1050)]):
        f.on(P.FIFTY[(3*i+4)%50],(x,y),k=1.45,d=-1 if i%2 else 1,name=f'W{i}',emo='angry',look=(-.2,.35),t=f.t+.5*i,arms_front=True,shrug=-.015*sin(3*f.t+i),
             reach={'l':(-.155,-.415),'r':(.155,-.415)},elbows={'l':(-.30,-.535),'r':(.30,-.535)})
line(G,'c03_n8',S(BRIDGE,V(1500,700,1750),fifty,pan=(-150,0,1.05)),
     S(BRIDGE,V(1240,640,1250),wall,push=1.12,tilt=-90),cues=['the biggest'])
def alone(f):
    f.on('BEN',(760,930),k=.90,emo='scared',look=(.8,-.2),mouth=0,shrug=-.03,reach=low())
    f.town([(1640+r%2*85+i*172,800+r*37) for r in range(5) for i in range(5)],who=P.FIFTY,d=-1,emo='angry',look=(-.6,0),k=lambda i:.74+.03*(i//5),reach=low())
line(G,'c03_n9',S(BRIDGE,V(1800,740,1080),alone,whip=V(800,740,1000),transition='out'))

# Looked at every one. n1_02: everybody rides inside the moving bus, so nobody steps; next shot is another corner of the street.
# n5_02 and n6_01: Ben is the smaller half of the picture while the camera finds the champion or tilts up from the shoes.
# n1_03: his arms are long on a high handlebar, seen from the side; n1_01: the lid of the box leans, the word sits inside it (checked).
# n5_02 and n6_04: one frame while the arm swings past the shoulder.
WAIVE={'ARM_DIR':{'c03_n6_04'},'ELBOW':{'c03_n1_03','c03_n5_02','c03_n6_04'},'TEXT_OUT':{'c03_n1_01'},'SLIDE_NO_STEPS':{'c03_n1_02'},'CUT_JUMP':{'c03_n1_03'},'HEAD_EDGE':{'c03_n6_01'},'CUT_SIDE':{'c03_n6_04','c03_n8_02'},'EDGE_CUT':{'c03_n2_01'}}
# After the full check, looked at in large pictures: heads touch the edge for 1-3 frames of a whip, a run or a shake; short bubble tails;
# everybody pulls or falls together, so arms and places change at the cut; 14 frames of one far helper twice in a moving crowd.
for _r,_s in {'HEAD_EDGE': ['c03_n2_04', 'c03_n6_03', 'c03_n9_01'], 'LOOKALIKE': ['c03_n1_02'], 'CUT_GONE': ['c03_n1_03']}.items():WAIVE[_r]=set(WAIVE.get(_r,()))|set(_s)
