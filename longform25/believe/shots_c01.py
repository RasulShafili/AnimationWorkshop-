"""A boy, a truck, and a man who should not have said that."""
from be_kit import *
G=globals()
ST='be_street:day';SQ='be_square:day';RD='be_road:day'
TR=UP(lambda c,x,y,m:T.truck(c,x,y,m))
def laughs(f):
    y=1150;m=f.k(y)*K.PPM
    lift=34*smooth((f.t-1.28)/.82)+100*smooth((f.t-2.55)/1.2)
    def pickup(c):
        oval(c,940,y,2.28*m,.07*m,'633c32',0,.27)
        T.truck(c,940,y-lift,m)
    f.put(y-1,pickup)
    h=K.height('BEN',f.k(y))
    grip=(lift+.40*m)/h-.018
    f.on('BEN',(1020,y),'crouch',d=1,emo='angry',look=(.8,.3),
         root_y=.15-.13*lift/134,reach={'l':(-.09,-grip),'r':(.18,-grip)},arms_front=True)
    f.on('VIC',(1595,1170),'laugh_at',d=-1,emo='laugh',look=(-.7,.4),
         reach=T.arms(-1,(.28,-.45),(.06,-.55)),arms_front=True)
def up(f):
    OVER(f,'BEN',1180,1150,TR,emo='smile',look=(.7,-.1),bob=4)
    f.on('VIC',(1950,1190),'surprised',d=-1,emo='surprise',look=(-.7,-.6))
line(G,'c01_n1',S(ST,V(1300,908,990),laughs,pan=(-20,-34,1.055)),S(ST,V(1190,762,920),up,whip=V(1430,745,1830)),cues=["he really"])
def noway(f):
    OVER(f,'BEN',1100,1150,TR,emo='smile',look=(.8,0),z=1150)
    f.on('VIC',(1800,1200),'talk',d=-1,emo='shock',look=(-.7,-.45))
line(G,'c01_v1',IN(ST,V(1480,830,1250),noway,1.15))
def onehand(f):
    ONE(f,'BEN',1180,1150,TR,emo='happy',look=(.6,-.2))
    f.on('VIC',(1730,1200),'surprised',d=-1,emo='shock',look=(-.7,-.6))
def toss(f):
    q=(f.t/1.15)%1;ONE(f,'BEN',1180,1170,TR,emo='happy',look=(.1,-.9),lift=max(0,4*q*(1-q)*300))
    f.on('VIC',(1860,1210),'hands_on_head',d=-1,emo='shock',look=(-.6,-.8))
line(G,'c01_n2',S(ST,V(1330,760,1600),onehand,pan=(-100,0,1.16)),S(ST,V(1330,690,1950),toss,push=1.14),cues=["everybody who"])
def wow(f):
    f.on('VIC',(1300,1190),'talk',d=-1,emo='amazed' if False else 'happy',look=(-.7,-.5))
    ONE(f,'BEN',760,1150,TR,emo='happy',look=(.8,0))
line(G,'c01_v2',IN(ST,V(1100,760,1420),wow,1.10))
def oh(f):
    w=9*sin(31*f.t)*f.u(.2,1);OVER(f,'BEN',1180,1150+0,TR,emo='scared',look=(.7,-.3),bob=26*f.u(.3,1)+w)
def fan(f):
    f.on('VIC',(1300,1190),'clap',d=-1,emo='happy',look=(-.6,-.2))
def falls(f):
    t=f.t-.30;m=f.k(1130)*K.PPM;y=1130-FALL(max(0,t),1130-1.80*m,1130)
    f.put(1130,lambda c:(T.truck(c,1180,y,m,sag=5*sin(30*t)*(0<t<1.1)),SHOCK(c,1180,1130,m,t-.42)))
    x=1180-330*smooth(f.t/.42)
    if f.t<.42:f.on('BEN',(x-120,1180),'dive',d=-1,emo='scared',t=.35+f.t)
    else:f.on('BEN',(700,1200),'sit_floor',d=1,emo='shock',look=(.8,-.2))
    f.on('VIC',(1810,1210),'surprised',d=-1,emo='surprise',look=(-.7,0))
line(G,'c01_n3',IN(ST,V(1190,850,760),oh,1.4),S(ST,V(1300,860,860),fan,push=1.15),S(ST,V(1280,820,1700),falls,shake=.5,push=1.10),cues=["one person","so now"])
def everybody(f):
    f.town([(260+230*i,1060+34*(i%2)) for i in range(9)],seed=0,d=lambda i:1 if i<4 else -1,emo='smile',move=['idle','talk','wave'])
    f.town([(x,1290) for x in(240,520,800,1660,1940,2220)],seed=5,d=lambda i:1 if i<3 else -1,emo='neutral')
    f.on('BEN',(1230,1260),d=1,emo='smile')
def tick(f):
    f.on('BEN',(1410,1060),d=-1,view='back',reach={'l':(-.20,-.86),'r':(.13,-.36)})
line(G,'c01_n4',S(ST,V(1200,900,2150),everybody,push=1.40),
     S('be_garage:day',V(1000,580,1500),tick,push=1.2,live=dict(n=lambda f:20+7*int(3*f.t))),cues=["and every"])
def marble(f):
    f.on('BEN',(1250,1180),view='back',d=1);f.on('ROSIE',(1010,1190),view='back',d=1)
def rolling(f):f.town([(1500+140*i,930+50*(i%2)) for i in range(5)],'run',seed=0,d=1,emo='scared',walk='run')
def believers(f):
    f.town([(300+200*i,1110+30*(i%2)) for i in range(4)]+[(1440+200*i,1110+30*(i%2)) for i in range(5)],'cheer',seed=0,d=lambda i:1 if i<4 else -1,emo='happy',look=lambda i:(.6 if i<4 else -.6,0))
    f.on('BEN',(1200,1210),d=1,emo='worried' if False else 'sad',look=(.3,.2))
def friend(f):
    f.on('OMAR',(1160,1200),'cheer',d=-1,emo='happy',look=(-.4,.05))
line(G,'c01_n5',S(ST,V(1300,820,1500),marble,pan=(150,-560,1.75)),
     S(RD,V(1150,610,2000),rolling,shake=.6,push=1.12,live=dict(rock=lambda f:300+430*f.t,roll=lambda f:f.t)),
     S('be_square:day+party',V(1200,820,2100),believers,push=1.22),
     IN(ST,V(1160,880,760),friend,1.7,transition='out'),cues=["on sunday","by then","and your best"])
# Looked at: a2 opens on the overhead grip and widens to Vic; n5_a1 tilts up to the rock; after 'I can't' he has the truck up (time passes).
WAIVE={'HEAD_EDGE':{'c01_n1_02','c01_n5_01'},'CUT_JUMP':{'c01_n1_02'},'BUBBLE_OVER_HEAD':{'c01_v2_01'},'CUT_GONE':{'c01_n3_01'},'TAIL_BEHIND':{'c01_v2_01'}}
