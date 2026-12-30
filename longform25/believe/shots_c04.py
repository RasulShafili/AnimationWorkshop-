"""Mrs. Cole and her string. Then the ten o'clock train."""
from be_kit import *
G=globals()
ST='be_street:day';HI='be_hill:day';HN='be_hill:night';SN='be_station:night';NOB=dict(frame=False)
RX=A.BX-238
def string_(c,a,b,sag=10):
    stroke(c,[(a[0]+(b[0]-a[0])*i/12,a[1]+(b[1]-a[1])*i/12+sag*sin(pi*i/12)) for i in range(13)],'fffdf6',5)
def cole(f):
    def s(c,r):string_(c,r['hands']['r'],(A.BX-235,560),6);T.grasp(c,'COLE',r,'r')
    f.on('COLE',(1290,800),d=1,emo='neutral',look=(.8,-.4+.25*sin(1.3*f.t)),lean=.035*sin(1.9*f.t),reach=T.arms(1,(.24,-.66),(-.10,-.40)),arms_front=True,after=s)
def gap(f,c,off=0,night=False):
    """the string between the post and the rock, two marks"""
    grad(c,0,0,1920,1080,'ffcf8a' if not night else '2a2f68','e2a062' if not night else '3f3a72')
    a,b,d=A.tone('night' if night else 'day')
    A.ball(c,1980+off,420,900,.3,'night' if night else 'day')
    box(c,150,380,90,760,'8a5636',10,9);oval(c,195,420,16,16,'33283e',0)
    X=1980+off-896;stroke(c,[(195,420)]+[(195+(X-195)*i/14,420+14*sin(pi*i/14)) for i in range(1,15)],'fffdf6',13)
    for i in range(9):x=300+i*74;stroke(c,[(x,404),(x,452 if i%4 else 474)],'d8553d' if not i%4 else '7a5a4a',7)
def measure_(f,c):
    gap(f,c,0);u=f.u(.05,.4);x=1000-90*u;arm(c,x+60,1300,x+30,560,'8a4f6d',165);palm(c,x+20,452,6.2,skin='COLE')
line(G,'c04_n1',S(HI,V(1380,560,1500),cole,push=1.28,transition='in'),ins(measure_,push=1.18),cues=["every morning"])
def moved(f):
    f.town([(560,1090),(790,1070)],seed=0,d=1,emo='smile',look=(.7,0));f.on('HANK',(1530,1080),'arms_crossed',d=-1,emo='smile',look=(-.7,.2))
    def s(c,r):
        a,b=r['hands']['l'],r['hands']['r'];string_(c,a,b,34);T.grasp(c,'COLE',r,'l');T.grasp(c,'COLE',r,'r')
    f.on('COLE',(1190,1170),d=1,emo='sad',look=(.5,-.1),reach=T.arms(1,(.26,-.50),(-.23,-.48)),arms_front=True,after=s)
line(G,'c04_c1',IN(ST,V(1190,830,1000),moved,1.2))
def laugh(f):
    f.town([(420,1100),(640,1075),(860,1095)],['laugh','laugh_at'],seed=0,d=1,emo='laugh',look=(.6,0));f.on('HANK',(1500,1080),'laugh',d=-1,emo='laugh',look=(-.6,0));f.on('BAKER',(1670,1100),'laugh_at',d=-1,emo='laugh',look=(-.6,0))
    f.on('COLE',(1220,1190),d=1,emo='sad',look=(.2,.6))
def gohome(f):
    f.walk('COLE',1180,2300,1190,'sad_walk',emo='sad',look=(.5,.6));f.on('HANK',(1470,1080),'laugh',d=-1,emo='laugh',look=(-.6,0));f.town([(420,1080),(640,1065),(860,1080)],['wave','laugh'],seed=0,d=1,emo='smile',look=(.7,0))
line(G,'c04_n2',S(ST,V(1160,860,1700),laugh,push=1.22),S(ST,V(1230,900,1400),gohome,pan=(180,10,1.12)),cues=["they say"])
def both(f):
    f.on('COLE',(1360,1170),d=-1,emo='sad',look=(-.6,.1));f.on('BEN',(1030,1170),d=1,emo='sad',look=(.7,-.05),reach=T.arms(1,(.24,-.54),(-.12,-.36)),arms_front=True,after=held('tape',M.lead(1)[0]))
line(G,'c04_n3',IN('be_street:day+gold',V(1195,880,900),both,1.35))
def climb(f):
    x=330+130*f.t
    f.walk('BEN',420,1240,900,'walk',emo='angry',look=(.7,-.5));f.walk('ROSIE',150,1240,930,'walk',speed=1.05,emo='neutral',look=(.7,-.3))
def tiny(f):f.on('BEN',(1330,792),view='back',d=1);f.on('ROSIE',(1190,800),view='back',d=1)
def yawn(f):f.on('ROSIE',(1130,850),'yawn' if f.p<.55 else 'arms_crossed',d=1,emo='sleepy' if False else 'neutral',look=(.7,-.2));PUSH(f,'BEN',RX,792);f.put(793,lambda c:T.sweat(c,f.s.rigs['BEN'],f.t))
def night(f):
    f.on('ROSIE',(1130,850),'arms_crossed',d=1,emo='neutral',look=(.7,-.2))
    PUSH(f,'BEN',RX,792);f.put(793,lambda c:(T.sweat(c,f.s.rigs['BEN'],f.t),A.dust(c,RX-40,796,90,f.t,5)))
def one(f,c):
    u=f.u(.35,.6);gap(f,c,46*u,True)
    if .35<f.p<.8:bang(c,1100,420,70,(f.p-.35)*1.0,8,'ffc94a')
line(G,'c04_n4',S(HN,V(1000,720,1600),climb,pan=(160,-60,1.12)),S(HN,V(1500,450,1050),tiny,pan=(-110,120,.62),live=dict(tape=True)),S(HN,V(1260,640,760),yawn,push=1.16),
     S(HN,V(1420,590,900),night,shake=.25,push=1.25,live=dict(shake=.35)),ins(one,push=1.12),cues=["it's five hundred","you take rosie","you push all","and it moves"])
def think(f):
    f.on('BEN',(1230,1150),'think',d=1,emo='sad',look=(.3,-.4));f.on('ROSIE',(900,1150),d=1,emo='neutral',look=(.7,-.1))
def tr(f):return 2900-0*f.t if False else -200+2100*(1-(1-min(1,f.p*1.15))**2)
def comes(f):
    f.on('BEN',(1790,1160),d=-1,emo='surprise',look=(-.7,-.2));f.on('ROSIE',(1500,1160),d=-1,emo='neutral',look=(-.7,-.2))
line(G,'c04_n5',IN(SN,V(1090,870,900),think,1.4),S(SN,V(1150,760,1900),comes,pan=(60,0,1.18),live=dict(at=tr,roll=lambda f:tr(f)/75)),cues=["and while"])
TRN=dict(at=2050,cars=3)
def omar(f):
    f.on('OMAR',(1010,1160),'fist_pump' if f.p>.45 else 'talk',d=1,emo='happy',look=(.7,.05))
    CS(f,1370,-1,emo='shock')
def CS(f,x,d,emo='smile',foot=0,y=1160,look=None):
    """Ben with Omar's big suitcase in one round hand"""
    def s(c,r):
        q='r' if M.lead(d)[0]=='l' else 'l'
        h=r['hands'][q];T.suitcase(c,h[0],h[1]+.42*f.k(y)*K.PPM,.68*f.k(y)*K.PPM);T.grasp(c,'BEN',r,q)
    f.on('BEN',(x,y),d=d,emo=emo,look=look or (.7*d,0),after=s)
line(G,'c04_o1',IN(SN,V(1190,800,1150),omar,1.08,live=TRN))
def before(f):
    f.on('OMAR',(960,1160),'clap',d=1,emo='happy',look=(.7,0));CS(f,1330,-1,emo='shock')
def ouch(f):
    m=f.k(1160)*K.PPM;t=f.t-.12
    f.on('BEN',(1330,1160),'hands_on_head' if t>.35 else 'surprised',d=-1,emo='pain' if False else ('scared' if t>.3 else 'shock'),look=(-.1,.8))
    f.put(1170,lambda c:(T.suitcase(c,1310,1172-FALL(max(0,t),1172-.45*m,1172-.03*m),m*.72),bang(c,1310,1150,110,t-.2,10,'ffc94a')))
    f.on('OMAR',(940,1160),'cheer' if t<.9 else 'surprised',d=1,emo='happy' if t<.9 else 'surprise',look=(.7,.4))
line(G,'c04_n6',IN(SN,V(1150,890,1000),before,1.25,live=TRN),S(SN,V(1150,870,1150),ouch,shake=.3,pan=(20,10,1.06),live=TRN,transition='out'),cues=["now it's"])
# Night walk, then beside the rock; then the station: each cut is later in the night.
# Mrs. Cole pulls the string tight between her hands: elbows out, looked at large.
WAIVE={'ELBOW':{'c04_c1_01'},'CUT_JUMP':{'c04_n4_02','c04_n5_02'},'CUT_GONE':{'c04_o1_01'}}
