"""The best friend is the biggest problem. So he sends him away."""
from be_kit import *
G=globals()
ST='be_street:day';SG='be_street:day+gold';HN='be_hill:night';SQ='be_square:day';NOB=dict(frame=False)
RX=A.BX-238
def bread(c,x,y,h):oval(c,x,y-.05*h,.17*h,.07*h,'d99a4a',.008*h);[stroke(c,[(x+(q-.02)*h,y-.10*h),(x+(q+.02)*h,y-.02*h)],'a86a2c',.010*h) for q in(-.08,0,.08)]
def wet(f):
    f.on('HANK',(1590,1080),'laugh_at',d=-1,emo='laugh',look=(-.7,.1));f.on('BAKER',(1800,1100),'laugh',d=-1,emo='laugh',look=(-.7,0))
    def cl(c,r):
        a,b=r['hands']['l'],r['hands']['r'];bread(c,(a[0]+b[0])/2,(a[1]+b[1])/2+20,r['h']);T.grasp(c,'BEN',r,'l');T.grasp(c,'BEN',r,'r');T.sweat(c,r,f.t)
    f.on('BEN',(1230,1170),d=1,emo='angry',look=(.4,.6),lean=.10,reach=T.arms(1,(.20,-.36+.006*sin(26*f.t)),(.10,-.36)),arms_front=True,after=cl)
    f.on('OMAR',(860,1170),'cheer',d=1,emo='happy',look=(.7,.1))
def always(f):
    x,t=GX(f,'BEN',900,1180);f.on('BEN',(x,1180),'walk',d=1,emo='sad',look=(.3,.4),t=t)
    x2,t2=GX(f,'OMAR',900,1160);f.on('OMAR',(x2-250,1160),'walk',d=1,emo='happy',look=(.7,.1),t=t2+.3)
line(G,'c05_n1',S(ST,V(1310,840,1700),wet,push=1.22,transition='in'),S(ST,V(1000,880,1100),always,track=ride('BEN',900,1180,880,'walk',1,-60)),cues=["and omar's always"])
LEM=lambda d:held('glass',M.lead(d)[0])
def finder(f,x,y=1180,d=-1,z=None):
    f.on('OMAR',(x,y),d=d,emo='happy',look=(.7*d,.15),reach=T.arms(d,(.24,-.56),(-.12,-.36)),arms_front=True,after=LEM(d),z=z)
def hide(f):
    f.on('BEN',(790,1110),d=1,emo='scared',look=(.8,-.05),lean=.10)
    f.put(1125,lambda c:(box(c,180,170,560,960,'f7dfb4',4,7),box(c,160,150,600,44,'fff3da',6,6),[oval(c,240+70*i,226,10,10,'7a4a34',4) for i in range(7)],box(c,250,300,400,90,'d8553d',12,6),label(c,'BAKERY',450,364,66,'fffdf6'),box(c,270,520,300,300,'fffdf6',8,7),grad(c,286,536,268,268,'8fd6e0','e4f7f0')))
    f.walk('OMAR',1650,1180,1160,'walk',emo='happy',look=(-.7,0),speed=1.1)
def corner(c):pass
def inbarrel(f):
    m=f.k(1150)*K.PPM;u=.5+.5*sin(2.1*f.t-1)
    def go(c):
        c.save();c.rectangle(700,300,900,1150-1.02*m-300);c.clip();P.person(c,'BEN',1130,1150+.52*m-.26*m*u,f.t,1,f.k(1150),emo='scared',look=(.8,-.1),no_shadow=True);c.restore()
        T.barrel(c,1130,1150,m)
    f.put(1150,go);x=1600-160*f.t
    f.walk('OMAR',1720,1420,1190,'walk',emo='happy',look=(-.7,.1))
def undergoat(f):
    m=f.k(1140)*K.PPM
    f.put(1140,lambda c:(T.prone(c,'BEN',960,1150,f.k(1150),f.t,1,hands=(lambda H:((960+1.13*H,1150-.19*H),(960+1.10*H,1150-.13*H)))(K.height('BEN',f.k(1150))),sleeve='2879dc',emo='scared'),T.goat(c,1190,1162,m*1.35,-1,f.t)))
    f.walk('OMAR',1850,1580,1190,'walk',emo='happy',look=(-.7,.2))
def finds(f):
    f.on('BEN',(1010,1170),'surprised',d=1,emo='shock',look=(.7,0));finder(f,1340,1170)
def lemon(f,c):
    blur(c,'ffd98a','fff3c8');u=f.u(0,.35);y=260*(1-u);T.lemonade(c,960,880+y,3.6);arm(c,1900,1230+y,1130,800+y,'3f9a55',165);palm(c,1070,760+y,6,skin='OMAR')

line(G,'c05_n2',S(ST,V(980,880,1150),hide,push=1.2),S(ST,V(1270,900,1150),inbarrel,push=1.15),S(SQ,V(1330,960,1300),undergoat,push=1.15,live=NOB),IN(ST,V(1170,880,950),finds,1.35),ins(lemon,push=1.10),
     cues=["in a barrel","under the goat","he finds","and he always"])
def two(f,eb,eo,mb='idle',mo='idle',lb=(.7,-.05),lo=(-.7,.05)):
    f.on('BEN',(1020,1170),mb,d=1,emo=eb,look=lb);f.on('OMAR',(1370,1170),mo,d=-1,emo=eo,look=lo,reach=T.arms(-1,(.20,-.50),(-.12,-.36)),arms_front=True,after=LEM(-1))
line(G,'c05_b1',IN(SG,V(1190,830,1050),lambda f:two(f,'sad','surprise','plead'),1.15))
line(G,'c05_o1',IN(SG,V(1260,860,760),lambda f:two(f,'sad','sad','idle','shame',lo=(-.5,.5)),1.3))
def scared(f):f.on('BEN',(1200,1180),d=1,emo='sad',look=(.3,.6),blink=.2,shrug=-.02)
def rockup(f):f.on('BEN',(1250,1180),view='back',d=1)
line(G,'c05_n3',IN(SG,V(1200,850,800),scared,1.3),S(SG,V(1480,380,1280),rockup,pan=(50,-90,1.45)),cues=["and there's a rock"])
line(G,'c05_b2',IN(SG,V(1130,850,760),lambda f:two(f,'angry','surprise','angry_talk'),1.3))
def putdown(f):
    m=f.k(1170)*K.PPM;u=f.u(.35,.6)
    f.on('BEN',(1000,1170),d=1,emo='angry' if f.p<.5 else 'sad',look=(.7,.1))
    f.on('OMAR',(1400,1170),'kneel',d=-1,emo='sad',look=(-.4,.7),reach=T.arms(-1,(.24,-.12),(-.05,-.22)),arms_front=True)
    f.put(1180,lambda c:T.lemonade(c,1262,1186,.62))
def goes(f):
    f.on('BEN',(960,1170),d=1,emo='sad',look=(.8,0));f.walk('OMAR',1370,2400,1160,'sad_walk',view='front',emo='sad',look=(.4,.6));f.put(1180,lambda c:T.lemonade(c,1200,1186,.62))
line(G,'c05_n4',S(SG,V(1210,890,1120),putdown,push=1.12),S(SG,V(1300,860,1500),goes,pan=(-60,0,.86)),cues=["and he goes"])
def again(f):
    PUSH(f,'BEN',RX,792);f.put(793,lambda c:T.sweat(c,f.s.rigs['BEN'],f.t));f.on('ROSIE',(1120,840),'shake_head' if f.p<.4 else 'arms_crossed',d=1,emo='neutral',look=(.7,-.2))
def nothing(f):f.on('BEN',(1330,800),'stare_hands',d=-1,emo='sad',look=(-.2,.6),lean=.03*sin(1.7*f.t));f.on('ROSIE',(1130,830),d=1,emo='neutral',look=(.7,0))
line(G,'c05_n5',S(HN,V(1400,560,1300),again,push=1.35),IN(HN,V(1260,660,620),nothing,1.35),cues=["nothing"])
def look(f):f.on('BEN',(1330,860),d=-1,emo='surprise',look=(-.8,.4));f.on('ROSIE',(1150,850),d=-1,emo='neutral',look=(-.8,.3))
def alone(f):
    m=f.k(1180)*K.PPM
    f.put(1179,lambda c:halo(c,1330,1100,430,330,'ffd37a',.55));f.on('OMAR',(1160,1180),'sit_floor',d=1,emo='sad',look=(.5,-.7))
    f.put(1190,lambda c:(box(c,1400-26,1190-90,52,70,'ffe08a',10,6),box(c,1400-34,1190-104,68,18,'5a4a50',5,5),box(c,1400-34,1190-24,68,24,'5a4a50',5,5),halo(c,1400,1130,120,120,'fff0b0',.55+.1*sin(9*f.t))))
def justin(f):
    alone(f)
line(G,'c05_n6',S(HN,V(1180,700,1000),look,pan=(-90,30,1.15)),S('be_road:night',V(1300,800,1900),alone,push=1.35),IN('be_road:night',V(1230,1000,820),justin,1.2),cues=["he's sitting","just in case"])
def idiot(f):f.on('ROSIE',(1120,860),'talk',d=1,emo='neutral',look=(.8,-.05));f.on('BEN',(1350,860),d=-1,emo='sad',look=(-.2,.6))
line(G,'c05_r1',IN(HN,V(1230,650,760),idiot,1.12,transition='out'))
# Looked at: the camera leaves Ben to show the rock; other places and moments of the same week.
# n2_03: he lies on his front, the arms pass behind the head; looked at large, the face is free.
WAIVE={'FACE_COVER':{'c05_n2_03'},'HEAD_EDGE':{'c05_n3_02'},'CUT_JUMP':{'c05_n1_02'},'CUT_GONE':{'c05_n3_01'}}
