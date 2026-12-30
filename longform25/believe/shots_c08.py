"""Everybody believes in him now. He cannot even open the jar. Almost."""
from be_kit import *
G=globals()
ST='be_street:day';SG='be_street:day+gold';LK='be_lake:day';GD='be_garage:day+gold';SQ='be_square:day'
W='be_road:day'
def all_(f):
    f.town([(300+190*i,1090+30*(i%2)) for i in range(4)]+[(1480+190*i,1090+30*(i%2)) for i in range(4)],['cheer','clap','wave'],seed=0,d=lambda i:1 if i<4 else -1,emo='happy',look=lambda i:(.6 if i<4 else -.6,0));f.on('BEN',(1190,1170),d=1,emo='smile',look=(.2,0))
def notruck(f):
    m=f.k(1130)*K.PPM
    f.put(1130,lambda c:T.truck(c,1500,1130,m));f.on('BEN',(800,1150),'pull',d=1,emo='angry',look=(.7,.2),reach=T.arms(1,(.24,-.28+.004*sin(34*f.t)),(.21,-.26)),arms_front=True);f.put(1151,lambda c:T.sweat(c,f.s.rigs['BEN'],f.t))
    f.on('VIC',(1500,1200),'cheer',d=-1,emo='happy',look=(-.7,.1))
def nocake(f):
    m=f.k(1090)*K.PPM
    f.put(1090,lambda c:(T.armtable(c,1290,1090,m),poly(c,[(1200,1090-.90*m),(1380,1090-.90*m),(1360,1090-1.12*m),(1215,1090-1.12*m)],'ffd9e0',6),box(c,1205,1090-1.16*m,166,20,'fffdf6',6,5)))
    f.on('BEN',(1075,1130),'pull',d=1,emo='angry',look=(.6,.1),reach=T.arms(1,(.26,-.60+.004*sin(30*f.t)),(.23,-.58)),arms_front=True);f.on('ROSIE',(1620,1130),'arms_crossed',d=-1,emo='neutral',look=(-.7,0))
line(G,'c08_n1',S(W,V(1200,860,2000),all_,push=1.3,transition='in'),S(W,V(1240,860,1700),notruck,push=1.2),IN(W,V(1300,870,1050),nocake,1.25),cues=["you'll never","you can't even"])
def two(f,eb,eo,mb='idle',mo='idle',lb=(.7,0),lo=(-.7,0)):
    f.on('BEN',(1020,1160),mb,d=1,emo=eb,look=lb);f.on('OMAR',(1370,1160),mo,d=-1,emo=eo,look=lo)
L2='be_lake:day+gold'
line(G,'c08_b1',IN(L2,V(1190,820,1000),lambda f:two(f,'sad','neutral',lb=(.6,.3)),1.12))
line(G,'c08_o1',IN(L2,V(1230,810,940),lambda f:two(f,'smile','smile'),1.14))
def says(f):
    f.on('COLE',(1180,1170),'point',d=1,emo='smile',look=(.5,-.6));f.town([(700,1090),(900,1070),(1560,1090),(1760,1070)],['listen','nod'],seed=0,d=lambda i:1 if i<2 else -1,emo='smile',look=lambda i:(.6 if i<2 else -.6,0))
def rain(f):
    xs=[360,640,920,1500,1780,2060];cols=('e7598b','4fa08f','ffc94a','8fb04e','9a5fa0','e8663f')
    def um(i,d):
        def go(c,r):
            q=M.lead(d)[0];h=r['hands'][q];T.umbrella(c,h[0],h[1]+30,1.30*r['h'],cols[i]);T.grasp(c,P.TOWN[(i*11)%40],r,q)
        return go
    for i,x in enumerate(xs):
        d=1 if i<3 else -1;f.on(P.TOWN[(i*11)%40],(x,1130+24*(i%2)),d=d,name='U%d'%i,emo='happy',look=(.4*d,-.1),reach=T.arms(d,(.17,-.54),(-.13,-.36)),arms_front=True,after=um(i,d))
    f.on('COLE',(1210,1190),d=1,emo='smile',look=(.3,0),reach=T.arms(1,(.17,-.54),(-.13,-.36)),arms_front=True,after=lambda c,r:(T.umbrella(c,r['hands']['r'][0],r['hands']['r'][1]+30,1.30*r['h'],'8a4f6d'),T.grasp(c,'COLE',r,'r')))
    f.put(1340,lambda c:(rect(c,0,0,2400,1350,'3a5a8a',.16),[stroke(c,[((i*137+60*f.t)%2400,(i*211+900*f.t)%1400-40),((i*137+60*f.t)%2400-10,(i*211+900*f.t)%1400+16)],'cfeefa',4,.7) for i in range(110)]))
line(G,'c08_n2',IN(ST,V(1180,880,1150),says,1.3),S(ST,V(1210,860,2000),rain,push=1.25),cues=["when she says"])
def wind(f):
    f.put(1200,lambda c:[stroke(c,[(x_+q,y_+10*sin(q*.02+f.t*4+i)) for q in range(0,240,24)],'fff6e0',6,.55) for i,(x_,y_) in enumerate([((i*331+420*f.t)%1700+850,200+95*i) for i in range(7)])])
    f.on('BEN',(760,900),d=1,emo='smile',look=(.8,-.3));f.on('ROSIE',(560,905),d=1,emo='neutral',look=(.8,-.3))
def shade(f):
    f.town([(900,880),(1040,900),(1190,885)],'sit_floor',seed=0,d=lambda i:(1,-1,-1)[i],emo='smile');f.on('BEN',(720,900),'sit_floor',d=1,emo='smile',look=(.6,.25*sin(1.6*f.t)),lean=.05*sin(1.8*f.t))
def goat(f):f.put(905,lambda c:T.goat(c,1230,900,A.ppm(900),1,f.t))
line(G,'c08_n3',S(LK,V(1250,600,2000),wind,push=1.2),IN(LK,V(1060,740,900),shade,1.3),IN(LK,V(1240,800,430),goat,1.4),cues=["on hot days","the goat lives"])
def tells(f):
    f.on('VIC',(1200,1150),'talk',d=-1,emo='happy',look=(-.6,0),reach={'l':(-.24,-.98),'r':(.20,-.96)});f.town([(640,1110),(840,1090),(1560,1090),(1760,1110)],['laugh','shake_head','laugh_at'],seed=2,d=lambda i:1 if i<2 else -1,emo='laugh',look=lambda i:(.6 if i<2 else -.6,0))
def pity(f):
    f.on('BEN',(1200,1170),'stare_hands',d=1,smoke=0,emo='surprise' if f.p>.5 else 'smile',look=(.2,.5))
line(G,'c08_n7',S('be_square:day+gold',V(1200,850,1650),tells,push=1.25,live=dict(frame=False,thecake=False)),IN(SG,V(1200,870,760),pity,1.3),cues=["it's a pity"])
def crate(c,x,y,m,w=.62,h=.46):box(c,x-w*m/2,y-h*m,w*m,h*m,'c98f5c',6,6);[stroke(c,[(x-w*m/2+8,y-h*m*q),(x+w*m/2-8,y-h*m*q)],'8a5636',5) for q in(.34,.67)]
def jarw(f,open_=0):
    def cl(c,r):
        a,b=r['hands']['l'],r['hands']['r'];X,Y=(a[0]+b[0])/2,(a[1]+b[1])/2;T.jar(c,X+(2.5*sin(38*f.t) if not open_ else 0),Y+34,.62,0 if not open_ else 9 if open_>1 else open_);T.grasp(c,'BEN',r,'l');T.grasp(c,'BEN',r,'r')
    return cl
def seatb(f,emo='smile',open_=0,look=(.4,.5),**kw):
    f.on('BEN',(1060,1150),'sit_floor',d=1,emo=emo,look=look,reach=T.arms(1,(.22,-.36),(.14,-.38)),arms_front=True,after=jarw(f,open_),**kw)
def even(f):seatb(f,'angry');f.on('OMAR',(1460,1150),'sit_floor',d=-1,emo='smile',look=(-.7,.1));f.put(1100,lambda c:crate(c,1760,1100,f.k(1100)*K.PPM))
def hope(f):seatb(f,'smile',look=(.7,0));f.on('OMAR',(1460,1150),'sit_floor',d=-1,emo='smile',look=(-.7,0))
line(G,'c08_n4',S(GD,V(1230,860,1500),even,push=1.25),IN(GD,V(1250,930,950),hope,1.2),cues=["you've still"])
line(G,'c08_o2',IN(GD,V(1260,900,1000),lambda f:(seatb(f,'angry',blush=1),f.on('OMAR',(1460,1150),'sit_floor',d=-1,emo='happy',look=(-.7,.1),reach=T.arms(-1,(.22,-.60-.05*abs(sin(8*f.t))),(-.16,-.10)))),1.3))
def pop_(f):
    t=f.t-.10
    if t<0:seatb(f,'angry')
    else:
        seatb(f,'shock',2,look=(.3,-.7))
        def lid(c):
            r=f.s.rigs['BEN'];X=1140+90*t;Y=940-900*t+900*t*t;c.save();c.translate(X,Y);c.rotate(9*t);box(c,-30,-15,60,16,'d8553d',5,5);c.restore();bang(c,1145,960,90,t,12)
        f.put(1200,lid)
    f.on('OMAR',(1460,1150),'sit_floor',d=-1,emo='happy',look=(-.7,.1),reach={'l':(-.20,-.74),'r':(.20,-.74)})
def pickle(who,d):
    def go(c,r):
        q=M.lead(d)[0];h=r['hands'][q];oval(c,h[0]+d*8,h[1]-34,15,36,'6f9a3c',5);T.grasp(c,who,r,q)
    return go
def openjar(f,x):f.put(1201,lambda c:(T.jar(c,x,1202,.66,9,3),oval(c,x+78,1200,34,11,'d8553d',5)))
def eatp(f):
    b=.06*abs(sin(4*f.t))
    f.on('BEN',(1060,1150),'sit_floor',d=1,emo='happy',look=(.7,0),reach=T.arms(1,(.20,-.38-b),(-.16,-.10)),arms_front=True,after=pickle('BEN',1));f.on('OMAR',(1460,1150),'sit_floor',d=-1,emo='happy',look=(-.7,0),reach=T.arms(-1,(.20,-.38-.06*abs(sin(4*f.t+1))),(-.16,-.10)),arms_front=True,after=pickle('OMAR',-1));openjar(f,1262)
line(G,'c08_n5',S(GD,V(1250,890,1100),pop_,shake=.25,push=1.12),IN(GD,V(1260,985,980),eatp,1.2),cues=["it took you"])
def loosened(f):
    f.on('ROSIE',(1640,1140),'arms_crossed',d=-1,emo='smile',look=(-.8,0));f.on('OMAR',(1330,1150),'sit_floor',d=1,emo='surprise',look=(.7,-.3));f.on('BEN',(960,1150),'sit_floor',d=1,emo='surprise',look=(.8,0));openjar(f,1135)
line(G,'c08_r1',IN(GD,V(1370,935,1230),loosened,1.12))
def strongest(f):OVER(f,'BEN',1200+14*sin(1.5*f.t),1170,UP(lambda c,x,y,m:T.truck(c,x,y,m)),emo='happy',look=(.4+.3*sin(1.2*f.t),-.2))
def friends(f):
    m=f.k(1130)*K.PPM
    f.on('BEN',(1010,1160),'sit_floor',d=1,emo='happy',look=(.6,0));f.on('OMAR',(1340,1160),'sit_floor',d=-1,emo='happy',look=(-.6,0));f.on('ROSIE',(700,1170),'sit_floor',d=1,emo='smile',look=(.6,0));f.put(1171,lambda c:T.jar(c,1175,1200,.7,9))
line(G,'c08_n6',S(SG,V(1200,760,1650),strongest,push=1.2),S(L2,V(1090,960,1150),friends,pan=(110,-190,.60)),cues=["or one friend"])
# Three different tries on that day; the rain is another day.
WAIVE={'CUT_JUMP':{'c08_n1_02','c08_n1_03'},'CUT_SIDE':{'c08_n2_02'},'CUT_GONE':{'c08_n1_03'}}
