"""One summer day at Mrs. Bloom's: a bus, a cat, a library card."""
from ld_kit import *
G=globals()
LANE='ld_lane:day';LANEG='ld_lane:day+gold'
FULL=dict(out=93)
def bus(f):BUS(f,step=.145)
def calm(f):BUS(f,step=.145,emo='smile',look=(-.5,.4))
def catwalk(f):
    BUS(f,step=.145,look=(-.4,.7))
    x=1060+330*f.p*1.0
    f.put(1231,lambda c:T.cat(c,980+f.t*170,1262,f.k(1262)*K.PPM,1,f.t,walk=True))
line(G,'c01_n1',S(LANE,V(1130,745,2050),bus,push=1.18,live=FULL,transition=False),
     IN(LANE,V(1530,935,740),calm,1.45,live=FULL),
     S(LANE,V(1200,1030,1080),catwalk,pan=(150,-10,1.06),live=FULL),cues=["she's","her cat"])

def notstrong(f):
    BUS(f,step=.145,wob=.008,emo='smile')
def me(f):
    BUS(f,step=.145)
    f.on('BEN',(2010,1230),d=-1,**tired(f,emo='smile',look=(-.6,-.1),reach=T.arms(-1,(.17,-.60+.02*sin(8*f.t)),(-.13,-.36))))
def lent(f,c):
    blur(c,'8fe0d6','fff3c4')
    u=f.u(0,.35)
    c.save();c.translate(960,560+500*(1-u));c.rotate(-.04+.02*sin(2*f.t));T.card(c,0,0,2.35,2,'MRS. BLOOM');c.restore()
    c.save();c.translate(0,500*(1-u));arm(c,1500,1300,1500,880,'a88ad0',150);palm(c,1500,850,5.6,skin='BLOOM');c.restore()
line(G,'c01_n2',S(LANE,V(1420,800,1250),notstrong,pan=(-120,0,1.05),live=FULL),
     S(LANE,V(1560,860,1000),me,whip=V(2000,920,800),live=FULL),
     ins(lent,push=1.16),cues=['you are',"she's only"])

def ask(f):
    BUS(f,step=.145,look=(.7,.2) if f.p<.7 else (-.3,-.5),d=-1)
    f.on('ROSIE',(1905,1230),d=-1,emo='neutral',look=(-.8,.25),face_yaw=.5,arms_front=True,
         reach=T.arms(-1,(.23,-.50),(-.12,-.36)))
line(G,'c01_r1',IN(LANE,V(1735,900,960),ask,1.35,live=FULL))

# ---- what he can do, and lend
PROM='ld_prom:day'
def ship(f):
    H=lambda c,x,y,m:OB.fishing_boat(c,x,y-.16*m,m*.60)
    OVER(f,'BEN',1500,1180,H,high=True,reach={'l':(-.21,-1.07),'r':(.21,-1.07)},emo='happy',look=(.2,-.3))
    f.on('ROSIE',(1130,1180),emo='smile',look=(.6,-.7),d=1)
    f.on('TOWN2',(1960,1190),emo='surprise',look=(-.6,-.8),d=-1)
def give(f,c):
    blur(c,'ffcf72','fff3c4');T.bigshake(c,f.t,'f2c9a4','b97a55','2879dc','ffd23f',num='1 TON')
def theirs(f):
    u=f.u(.12,.5)
    SHAKE(f,('BEN','PIA'),1050,1180,t0=-1.0,on=1-f.u(0,.12),spark=False) if u<=0 else None
    if u>0:
        f.on('BEN',(945,1180),d=1,emo='surprise' if u<.8 else 'happy',look=(.7,.35))
        OVER(f,'PIA',1330,1180,lambda c,x,y,m:T.sofa(c,x,y+.20*m,m),high=True,emo='happy',look=(-.4,-.2)) if u>.35 else f.on('PIA',(1130+200*u/.35,1180),'walk',d=1,emo='smile',t=200*u/.35/180)
line(G,'c01_n3',S(PROM,V(1500,660,1900),ship,push=1.24),
     ins(give,shake=.35),
     S(PROM,V(1190,880,1150),theirs,pan=(60,-10,1.10)),cues=['and you can',"and it's"])

# ---- the price
def rackpan(f):pass
def lunch(f):
    lift=.5+.5*sin(1.5*f.t-1.2)
    f.on('BEN',(1560,1040),d=-1,after=held('sandwich','l'),**tired(f,look=(-.4,.5),reach={'l':(-.16,-.46-.05*lift),'r':(.12,-.36)}))
    f.put(1041,lambda c:T.puff(c,1500,1040-.80*K.height('BEN',f.k(1040)),f.k(1040)*K.PPM,f.t))
    def wipe(c):
        r=f.s.rigs.get('BEN')
        if r:T.sweat(c,r,f.t)
    f.put(1042,wipe)
line(G,'c01_n4',S('ld_lib:day',V(820,560,1300),lambda f:None,pan=(-300,-20,1.25),live=dict(out=lambda f:int(30+63*f.p),minute=760)),
     S('ld_lib:day',V(545,470,760),lambda f:None,pan=(-60,-100,1.0),push=1.30,live=dict(out=93,minute=760)),
     IN(LANE,V(1560,805,640),lunch,1.5,live=FULL),cues=['what you','so today'])

# ---- six o'clock, and Friday
def home(f):
    f.on('ROSIE',(1130,1010),d=1,emo='smile',look=(.7,.1),z=1020)
    SHAKE(f,('BEN','BAKER'),1640,1120,t0=.0,emos=('happy','happy'))
    f.on('BLOOM',(1960,1110),d=-1,emo='happy',look=(-.7,0),z=1111)
    f.on('PIA',(2130,1125),d=-1,emo='happy',look=(-.7,-.2))
def holes(f):
    f.on('ROSIE',(770,1110),view='back',d=-1)
NIGHT='ld_beach:night'
def hunt(f):
    f.walk('BEN',560,1500,1170,'sneak' if 'sneak' in M.MOVES else 'walk',emo='angry',look=(.8,-.1),after=held('torch','r'),reach={'r':(.20,-.50)},arms_front=True)
def shape(f):
    """somebody dark stands in the water under the pier"""
    def go(c):
        x,y=1210,700
        glow=cairo.RadialGradient(x,y-77,0,x,y-77,110)
        glow.add_color_stop_rgba(0,.55,.81,1,.85)
        glow.add_color_stop_rgba(1,.36,.62,1,0)
        c.save();c.set_source(glow);c.paint();c.restore()
        for i in range(21):
            dx=9*sin(i*7+2*f.t)
            A.oval(c,x+dx,y-138+8*i,44+16*cos(i*4+f.t),1.6,"bceaff",0,.23)
        for d in(-1,1):stroke(c,[(x+d*17,y-46),(x+d*36,y-62),(x+d*30,y-88)],'080d2c',15)
        box(c,x-24,y-58,48,62,'080d2c',16,0);oval(c,x,y-76,21,22,'080d2c',0);box(c,x-26,y-98,46,14,'080d2c',6,0)
        A.oval(c,x,y+4,46,8,'9fc0ff',0,.5)
    f.put(60,go)
line(G,'c01_n5',S('ld_lib:day+gold',V(1560,720,1560),home,push=1.08,live=dict(out=12,minute=1080)),
     S('ld_lib:day+dusk',V(700,600,1300),holes,pan=(0,40,1.35),live=dict(out=10,minute=1090)),
     S(NIGHT,V(1050,820,1500),hunt,pan=(260,-60,1.10),live=dict(dance=0,lights=False)),
     S(NIGHT,V(1230,670,810),shape,pan=(-20,-18,1.42),live=dict(lights=False),transition='out'),
     cues=['until','and you','and catch'])
# Looked at: the rider sits in the bus (no floor under him); the whip comes from Ben's side; Rosie's bubble tail is short.
WAIVE={'FEET_OFF_FLOOR':{'c01_n1_01','c01_n1_02','c01_n1_03','c01_n2_01','c01_n2_02','c01_r1_01'},'HEAD_EDGE':{'c01_n2_02'},'TAIL_BEHIND':{'c01_r1_01'}}
