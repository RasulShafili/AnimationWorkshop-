"""Night. He tells the truth, and it only makes things worse."""
from we_kit import *
from shots_c02 import photo
from la_hands import grasp,ball
G=globals()
SQ='we_square:night'
ST='we_street:night+lamp'
HALL='we_home:night+hall'
SY=852
def low():return {'l':(-.14,-.36),'r':(.14,-.36)}
def keep(f,n,r):f.s.rigs[n]=r;return r
def mic(f,x=660):f.put(SY+2,lambda c:T.microphone(c,x,SY,f.k(SY),-1,stand=True,height=285))
def crowd(f,clap=False,near=False):
    """the town in front of the stage, seen from behind; the nearest stand lowest"""
    s=[(110,1262),(300,1275),(500,1260),(700,1278),(900,1262),(1100,1276),(1300,1262)]
    s+=[(20,1334),(205,1338),(400,1332),(600,1338),(800,1333),(1000,1338),(1200,1334),(1400,1338)]
    f.town(s,seed=5,view='back',move=['clap','cheer','clap'] if clap else 'idle',emo='happy' if clap else 'neutral')
def ben(f,x=560,**kw):
    q=dict(emo='sad',reach=low());q.update(kw);f.on('BEN',(x,SY),**q)

# ---- everything
def up(f):
    crowd(f);mic(f)
    f.walk('BEN',250,560,SY,speed=.8,emo='sad',look=(.5,.3))
def tells(f):
    mic(f,700)
    def ph(c,r):
        x,y=r['hands']['l'][:2];h=.15*r['h'];box(c,x-.27*h,y-.72*h,.54*h,h,'2d3048',.08*h,3);oval(c,x-.12*h,y-.58*h,.06*h,.06*h,'9adcf0',1);grasp(c,'BEN',r,'l')
    f.on('BEN',(590,SY),emo='focused',look=(.4,.1),face_yaw=.35,mouth=.18+.22*abs(sin(8.5*f.t))*(sin(2.1*f.t)>-.6),arms_front=True,after=ph,reach={'l':(-.06,-.52),'r':(.20+.03*sin(3*f.t),-.56-.05*sin(2.3*f.t))})
def crane(f,c):
    """The famous picture, and then the part that nobody had seen."""
    u=f.u(.22,.75)
    blur(c,'1b2559','44589e');c.save();c.translate(960,560);c.scale(1-.16*u,1-.16*u)
    box(c,-820,-450,1640,900,'2b2e45',70,9);c.rectangle(-755,-388,1510,776);c.clip()
    grad(c,-755,-388,1510,776,'3f98e2','c9eefd')
    for x,y,r in [(-640,250,210),(-420,320,170),(520,300,220),(700,210,190)]:oval(c,x,y,r,.8*r,'f08a2a',0)
    rect(c,-755,290,1510,120,'e0a477')
    z=1.25-.72*u
    c.translate(-250-90*u,330+30*u);c.scale(z,z);c.translate(-618,-1040)
    if u>0:
        A,B_=(2150,960),(900,60)
        stroke(c,[A,B_],'2f2b45',78);stroke(c,[A,B_],'ffc23e',60)
        stroke(c,[(900,60),(900,190)],'2f2b45',9);stroke(c,[(720,300),(900,190),(1080,300)],'2f2b45',8)
        box(c,1760,800,420,250,'ffc23e',26,9);box(c,1800,830,170,130,'8edbe8',14,6);box(c,1700,1000,560,80,'2f2b45',36,0)
        for i in range(4):oval(c,1770+i*140,1040,48,48,'50546a',7)
    T.truck(c,895,626,.70,1);T.hello(c,618,1040,f.t,tyre=(717,626));c.restore()
def itch(f):
    f.put(925,lambda c:[keep(f,n,P.person(c,n,1480+165*i,925,f.t,-1,.9,'idle',emo='surprise',mouth=.7,lean=.55*f.u(.3,1),motion_yaw=-1,_mq_air=True,reach=T.arms(-1,(.12,-.70),(-.1,-.66)))) for i,n in enumerate(P.FIFTY[:4])] and None)
    f.put(930,lambda c:keep(f,'BEN',T.nose(c,980,930,f.t,1,1,f.u(.08,.5))))
line(G,'c05_n1',S(SQ,V(860,620,1720),up,pan=(-200,110,1.32),transition='in'),
     S(SQ,V(620,735,640),tells,push=1.14),ins(crane),
     DOOR(home=True,fall=lambda f:f.u(.03,.42)**1.5,mem=True,shake=.42),
     S('we_bridge:day+gold',V(1180,720,1000),itch,mem=True,push=1.08),cues=['and you','the crane','the door','the nose'])

# ---- the chair
def chair(f,u,**kw):
    f.put(SY,lambda c:keep(f,'BEN',T.lift_chair(c,520,SY,f.t,1,f.k(SY),u,**kw)))
def shows(f):crowd(f);chair(f,0,look=(.5,.2))
def heave(f):
    u=.72*f.u(.08,.55)+.10*sin(9*f.t)*f.u(.5,.6)
    chair(f,u,look=(.2,-.7) if f.p<.6 else (.5,.4))
def knees(f):
    u=.86*(1-f.u(.45,.85))+.05*sin(23*f.t)*(1-f.u(.45,.6))
    chair(f,u,emo='focused' if f.p<.5 else 'sad',look=(.5,.5))
line(G,'c05_n2',S(SQ,V(560,800,1050),shows,push=1.14),S(SQ,V(575,730,760),heave,push=1.12,tilt=-20),
     S(SQ,V(590,760,560),knees,pan=(0,10,1.04)),cues=['you take','it gets'])
def quiet(f):
    mic(f,720);ben(f,560,emo='sad',mouth=0,look=(.7*sin(2.4*f.t),.15),shrug=-.02)
line(G,'c05_n3',S(SQ,V(585,690,540),quiet,push=1.08))
def mayor(f):
    f.town([(860,1050),(1390,1045),(1580,1075)],seed=12,d=-1,emo='happy',look=(-.8,-.5),move=['idle','talk','idle'])
    f.on('MAYOR',(1130,1100),d=-1,emo='happy',look=(-.8,-.45),face_yaw=-.35,arms_front=True,reach={'l':(-.13-.03*sin(3*f.t),-.62),'r':(.02+.02*sin(3*f.t),-.585)})
line(G,'c05_y1',S(SQ,V(1080,830,1000),mayor,push=1.12))

# ---- alone
def applause(f):crowd(f,True);mic(f);ben(f,560,mouth=0,look=(0,.4))
def alone(f):
    ben(f,560,emo='sad',mouth=0,look=(-.1,.65),shrug=.02*f.u(.3,.8),lean=.022*sin(1.5*f.t),motion_yaw=.10*sin(.9*f.t));mic(f,720)
    def dark(c):
        u=f.u(.10,.65)
        for i in range(8):
            c.save();c.rectangle(-50,-50,2500,1450);c.arc_negative(560,690,300+70*i,2*3.14159,0);c.set_source_rgba(.03,.05,.20,.13*u);c.fill();c.restore()
    f.put(1400,dark)
line(G,'c05_n4',S(SQ,V(560,790,900),applause,pan=(60,-160,.50)),S(SQ,V(580,700,620),alone,push=1.14),cues=["you've"])

# ---- the ladder
LX=1172
def omar(f,**kw):
    f.put(1090,lambda c:keep(f,'OMAR',T.on_ladder(c,LX,1090,f.t,-1,.92,rung=4,_mq_air=True,**kw)))
def works(f):omar(f,emo='focused',look=(-.8,.2),lean=.02*sin(7*f.t))
def bolt(f):
    omar(f,emo='focused',look=(-.8,.25))
    def turn(c):
        x,y=1000,590;a=f.t*5
        box(c,x-24,y-24,48,48,'c79a3a',10,5);stroke(c,[(x-15*cos(a),y-15*sin(a)),(x+15*cos(a),y+15*sin(a))],'4a3a2a',6)
        for i in range(3):
            q=(f.t*1.5+i/3)%1;oval(c,x-16+34*(i-1),y+30+150*q*q,5,5,'ffd977',0,1-q)
    f.put(1071,turn)
    f.walk('BEN',520,820,1110,speed=.9,emo='sad',look=(.7,-.6))
line(G,'c05_n5',S(ST,V(1080,760,1500),works,tilt=-110,pan=(20,0,1.25)),S(ST,V(1000,640,1180),bolt,push=1.08),cues=["he's making"])
def halt(f):
    f.on('BEN',(800,1110),emo='sad',look=(.75,-.75),face_yaw=.45,reach={'l':(-.14,-.36),'r':(.20,-.50)})
    omar(f,emo='neutral',look=(-.65,.7),face_yaw=-.4)
line(G,'c05_b1',S(ST,V(1000,690,1420),halt,push=1.08))
def tired(f):omar(f,emo='sad',look=(-.55,.55),face_yaw=-.35,blink=.30+.1*sin(1.4*f.t))
line(G,'c05_o1',S(ST,V(1120,440,800),tired,push=1.08))

# ---- four weeks of evenings
def passes(f,c):
    blur(c,'141d4e','3c4f97')
    u=f.u(.08,.55);v=f.u(.60,.95)
    for i in range(3):oval(c,300+650*i,240+90*(i%2),110,110,'ffd977',0,.12)
    x=1330-330*u;y=560+70*v
    ax=640+80*u
    arm(c,-120,1120,ax,660+70*v,'2776da',175)
    arm(c,2060,1000,x+190+330*v,y+60-40*v,'3f9a55',190)
    T.screwdriver(c,x-60,y+6,4.6,1,-.12)
    palm(c,ax+(x-250-ax)*u*.0+120*u+80,650+70*v,6.6)
    palm(c,x+170+330*v,y+50-40*v,6.6,skin='a8714c')
def ground(f,**kw):
    f.put(1090,lambda c:T.ladder(c,1330,1090,.92))
    f.on('OMAR',(1130,1110),d=-1,emo='sad',look=(-.5,.45),face_yaw=-.3,blink=.42+.10*sin(1.1*f.t),shrug=.02,tool=False,reach=low(),**kw)
    def tool(c,r):T.screwdriver(c,*r['hands']['r'][:2],.95,1);grasp(c,'BEN',r,'r')
    f.on('BEN',(840,1110),emo='sad',look=(.7,.1) if f.id=='c05_n6' else (.6,-.1),mouth=0,face_yaw=.4,arms_front=True,after=tool,reach={'l':(-.14,-.36),'r':(.20,-.47)})
line(G,'c05_n6',ins(passes,push=1.06),S(ST,V(1050,770,780),ground,push=1.10),S(ST,V(765,765,540),ground,push=1.08),cues=["it's four","you didn't"])
def home(f):
    def tool(c,r):T.screwdriver(c,*r['hands']['r'][:2],.95,1);grasp(c,'BEN',r,'r')
    f.on('BEN',(820,1110),emo='sad',look=(.8,0),mouth=0,face_yaw=.5,arms_front=True,after=tool,reach={'l':(-.14,-.36),'r':(.20,-.47)})
    f.put(1035,lambda c:keep(f,'OMAR',T.carry_ladder(c,1240,1035,f.t,1,.92,'walk',solo=True,travel=True,emo='sad',look=(.5,.5))[0]))
line(G,'c05_n7',S(ST,V(1230,760,1500),home,pan=(60,-20,1.05)))
def empty(f):
    def tool(c,r):T.screwdriver(c,*r['hands']['r'][:2],.95,1);grasp(c,'BEN',r,'r')
    f.on('BEN',(820,1110),emo='sad',look=(.3+.5*sin(1.4*f.t),.1),mouth=0,arms_front=True,after=tool,reach={'l':(-.14,-.36),'r':(.20,-.47)})
def far(f):
    empty(f)
    f.put(975,lambda c:keep(f,'OMAR',T.carry_ladder(c,1560,975,f.t,1,.62,'walk',solo=True,travel=True,emo='sad')[0]))
def bench(f,turn=0):
    def tool(c,r):T.screwdriver(c,*r['hands']['r'][:2],.90,1);grasp(c,'BEN',r,'r')
    f.sit('BEN','bench_l','sit',d=1,over=dict(emo='sad',scarf=True,look=(.8,.1),face_yaw=.5,lean=.05,arms_front=True,reach={'r':(.18,-.36),'l':(-.02,-.33)}),after=tool)
    f.sit('ROSIE','bench_r','sit',d=1,over=dict(emo='angry' if turn<.5 else 'sad',look=(-.5+1.3*turn,.1),face_yaw=-.4+1.2*turn,reach={'l':(.05,-.36),'r':(.16,-.36)},arms_front=True))
line(G,'c05_n8',S(ST,V(960,770,1200),empty,pan=(30,0,1.06)),S(ST,V(1230,780,1350),far,pan=(110,0,1.05)),
     S(HALL,V(560,790,1000),bench,push=1.08),S(HALL,V(640,790,640),lambda f:bench(f,f.u(.05,.40)),push=1.12,transition='out'),
     cues=['but one','and the other','and she'])

# Looked at both: the picture on the phone has no floor zone, the big men throw their arms up when he sneezes.
WAIVE={'ON_PROP':{'c05_n1_03'},'ELBOW':{'c05_n1_05'}}
# After the full check, looked at in large pictures: heads touch the edge for 1-3 frames of a whip, a run or a shake; short bubble tails;
# everybody pulls or falls together, so arms and places change at the cut; 14 frames of one far helper twice in a moving crowd.
for _r,_s in {'TAIL_BEHIND': ['c05_b1_01']}.items():WAIVE[_r]=set(WAIVE.get(_r,()))|set(_s)
