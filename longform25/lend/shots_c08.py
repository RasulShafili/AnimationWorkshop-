"""Ninety-nine cards and one in a pocket. A new pier. A bus."""
from ld_kit import *
from la_hands import grasp as grasp_
G=globals()
LN='ld_lib:night';LD='ld_lib:day';LANE='ld_lane:day';LG='ld_lane:day+gold';LNN='ld_lane:night';NEW='ld_beach:day+new'
NL=dict(out=0,minute=1380,stamp=False)
def count(f):
    a=.5+.5*sin(5*f.t)
    f.on('ROSIE',(860,1090),d=-1,view='back',reach={'l':(-.21,-.80-.05*a),'r':(.13,-.36)})
def hole(f,c):
    grad(c,0,0,1920,1080,'8a5636','6b4028');A.rack(c,300,170,300,250,0,frame=False)
    z=f.u(.30,.42)
    a=.5+.5*sin(6*f.t);c.set_source_rgba(1,.8,.3,.35+.5*a);c.set_line_width(16);c.rectangle(306,178,288,236);c.stroke()
    label(c,'1',450,350,150,'9b7a62')
    if z>0:c.save();c.translate(1130,640);c.scale(z,z);c.scale(2.2,2.2);box(c,-150,-125,300,190,'fff6dd',26,6);[label(c,'9',q,14,150,'d8435a') for q in(-50,50)];c.restore()
line(G,'c08_n1',S(LN,V(760,680,1300),count,push=1.24,transition='in',live=NL),ins(hole,pan=(120,60,1.10)),cues=['three times'])
def pink(f):
    f.on('ROSIE',(1130,1010),d=1,z=1020,emo='sad' if f.p>.4 else 'surprise',blush=f.u(.2,.6),look=(-.7,.5) if f.p>.4 else (-.8,-.2))
def pocket(c,y=640):
    grad(c,0,0,1920,1080,'ee7fb0','d85f95')
    for x in(520,1400):stroke(c,[(x,0),(x+30*(1 if x>960 else -1),1080)],'c44f85',7,.5)
def pocketf(c,y=640):
    poly(c,[(560,y),(1360,y),(1440,1200),(480,1200)],'f59ac3',12);stroke(c,[(588,y+34),(1332,y+34)],'c44f85',7)
def cardout(f,c):
    pocket(c);u=f.u(.05,.5)
    c.save();c.translate(960,860-400*u);c.rotate(-.05*u);T.card(c,0,0,1.75,1,'ROSIE');c.restore()
    pocketf(c);y=900-400*u;arm(c,1980,1250,1420,y,'f28dbb',130);palm(c,1385,y-6,5.2,skin='ROSIE')
def ask(f):
    f.on('ROSIE',(1130,1010),d=1,z=1020,emo='neutral',blush=.6,look=(.8,.1),lean=.025*sin(1.7*f.t),arms_front=True,reach={'r':(.24,-.56+.02*sin(2.3*f.t)),'l':(-.13,-.36)},after=held('card','r',n=1,name=''))
def carry(f):
    OVER(f,'ROSIE',1240,1190,lambda c,x,y,m:T.sleeper(c,'BEN',x,y,f.k(1190),f.t),d=-1,walk='walk',speed=.55,emo='neutral',look=(-.8,0))
line(G,'c08_n2',IN(LN,V(1140,760,720),pink,1.3,live=NL),ins(cardout,push=1.14),S(LNN,V(1000,800,1350),carry,mem=True,pan=(-140,0,1.10),live=dict(out=0,door=.0)),cues=['she takes',"she's had"])
line(G,'c08_r1',IN(LN,V(1210,760,820),ask,1.25,live=NL))
def hold_out(f):
    f.on('ROSIE',(1330,1110),d=1,emo='smile' if f.p>.6 else 'sad',blush=.6,look=(.7,-.2),arms_front=True,reach={'r':(.27,-.60),'l':(-.13,-.36)},after=held('card','r',n=1,name=''))
    f.on('BEN',(1690,1110),d=-1,emo='surprise' if f.p<.5 else 'smile',look=(-.7,.2))
def back(f,c):
    pocket(c);u=f.u(.10,.55)
    c.save();c.translate(960,470+400*u);T.card(c,0,0,1.75,1,'ROSIE');c.restore()
    pocketf(c);v=f.u(.62,.95);y=330+300*u-330*v;arm(c,1700,-260,1010,y-40,'2879dc',140);palm(c,975,y,5.6,skin='BEN')
line(G,'c08_n3',S(LN,V(1500,790,1000),hold_out,push=1.2,live=NL),ins(back,push=1.10),cues=['you put'])

# ---- the new pier
def beamer(c,x,y,m):OB_=None;box(c,x-1.5*m,y-.24*m,3*m,.24*m,'ffcf88',6,5);[stroke(c,[(x-1.3*m+.6*m*i,y-.12*m),(x-1.0*m+.6*m*i,y-.12*m)],'c88a48',4) for i in range(5)]
def build(f):
    OVER(f,'TOWN5',760,1150,beamer,walk='walk',emo='happy',look=(.7,0))
    OVER(f,'BAKER',1560,1160,beamer,walk='walk',emo='happy',look=(.7,0))
    OVER(f,'TOWN9',1160,1270,lambda c,x,y,m:beamer(c,x,y,m),walk='walk',emo='smile',look=(.7,0))
def chair(c,x,y,m):
    for a,b in(((-.45,0),(.35,-.62)),((.45,0),(-.45,-1.05))):stroke(c,[(x+a[0]*m,y+a[1]*m),(x+b[0]*m,y+b[1]*m)],'c98f5c',.07*m)
    poly(c,[(x-.45*m,y-1.03*m),(x-.32*m,y-1.03*m),(x-.02*m,y-.42*m),(x+.36*m,y-.62*m),(x+.36*m,y-.50*m),(x-.04*m,y-.26*m)],'5cc9bf',5)
def boss(f):
    f.put(1168,lambda c:chair(c,1010,1168,f.k(1168)*K.PPM*1.0))
    q=.5+.5*sin(5.5*f.t)
    f.on('FINN',(1330,1180),d=1,emo='happy',look=(.8,-.4),arms_front=True,mouth=.3+.4*abs(sin(7*f.t)),reach={'r':(.31,-.54-.05*q),'l':(-.13,-.36)})
    f.on('BEN',(1640,1190),d=-1,emo='smile',look=(-.7,0))
line(G,'c08_n4',S(NEW,V(1250,760,1850),build,push=1.18,live=dict(lights=False)),S(NEW,V(1330,860,1200),boss,push=1.10,live=dict(lights=False)),cues=['mister finn'])
def board(c,x,y,k,small=1,big=1):
    c.save();c.translate(x,y);c.scale(k,k)
    for d in(-1,1):box(c,d*300-18,-10,36,420,'c98f5c',8,6)
    box(c,-400,-190,800,330,'fff6dd',20,10);box(c,-376,-166,752,282,'fff6dd',14,5)
    c.save();c.rectangle(-370,-160,740*big,150);c.clip();label(c,"FINN'S PIER",0,-42,118,'2f6fc2');c.restore()
    if small>0:
        c.save();c.rectangle(-360,0,720*small,110);c.clip();label(c,'SORRY WE SAID YOU TOOK THE BANK',0,66,37,'d8435a');c.restore()
    c.restore()
def paint(f):
    u=f.u(.0,.95)
    f.put(1150,lambda c:board(c,1450,900,.62,0,u))
    def br(c,r):
        x,y=r['hands']['l'][:2];h=r['h'];stroke(c,[(x+.03*h,y+.02*h),(x-.09*h,y-.05*h)],'c98f5c',.022*h);box(c,x-.125*h,y-.085*h,.05*h,.05*h,'2f6fc2',4,3);grasp_(c,'BAKER',r,'l')
    f.on('BAKER',(1430+440*u,1180),d=-1,emo='smile',look=(-.8,-.1),arms_front=True,after=br,reach={'l':(-.27,-.68+.03*sin(4*f.t)),'r':(.13,-.36)})
def letters(f,c):
    blur(c,'8fe0d6','fff3c4');u=f.u(.02,.75);board(c,960,620,2.05,u)
    if u<1:
        x=960+2.05*(-360+720*u);y=620+2.05*58;stroke(c,[(x+20,y),(x+150,y+130)],'c98f5c',26);poly(c,[(x-14,y-16),(x+22,y-24),(x+46,y+22),(x+14,y+38)],'d8435a',5);palm(c,x+165,y+145,5,skin='BAKER');arm(c,x+500,1300,x+215,y+200,'fff8ec',120);palm(c,x+165,y+145,5,skin='BAKER')
def reads(f):
    f.put(1150,lambda c:board(c,1560,900,.62,1))
    f.on('FINN',(1150,1180),d=1,emo='sad' if f.p<.35 else 'happy',look=(.8,-.1),blush=.5)
line(G,'c08_n5',S(NEW,V(1530,740,1080),paint,push=1.08),ins(letters,pan=(0,60,1.10)),S(NEW,V(1330,850,1150),reads,push=1.2),cues=['and under',"sorry we"])
# ---- the rule
def rule(c,x,y,k,new=1):
    c.save();c.translate(x,y);c.scale(k,k)
    box(c,-330,-250,660,500,'fff6dd',20,9);label(c,'BACK BY SIX',0,-140,84,'d8435a')
    stroke(c,[(-240,-96),(240,-96)],'2fa7a0',8)
    if new>0:
        for i,q in enumerate(('AND IF SOMEBODY','IS LATE, GO AND','LOOK FOR THEM.')):
            z=smooth(new*3-i)
            if z>0:c.save();c.translate(0,-10+92*i);c.scale(z,z);label(c,q,0,0,66,'26384a');c.restore()
    c.restore()
def hang_rule(f):
    f.put(60,lambda c:rule(c,1520,600,.50))
    f.on('ROSIE',(1210,1010),d=1,z=1020,emo='happy' if f.p>.5 else 'smile',look=(.8,-.2))
def rule_in(f,c):blur(c,'8fe0d6','fff3c4');rule(c,960,540,1.75,f.u(.0,.8))
line(G,'c08_n6',S(LD,V(1330,720,1150),hang_rule,push=1.15,live=dict(out=40,minute=600)),ins(rule_in,push=1.08),cues=["and if"])
# ---- fourteen
def fourteen(f):
    f.put(1190,lambda c:T.push_up(c,'OMAR',1240,1190,f.k(1190),f.t,rate=.62))
    f.put(1100,lambda c:A.gull(c,1650,1110,1.1,-1,f.t))
    def num(c):
        z=smooth((f.word('fourteen')+.05)/.2)
        if z>0:c.save();c.translate(1450,830);c.scale(z,z);label(c,'14',0,0,150,'26384a');label(c,'14',-7,-8,150,'ffc94a');c.restore()
    f.put(2500,num)
def nocard(f):
    f.on('ROSIE',(910,1180),d=1,emo='smile',look=(.8,0),arms_front=True,reach={'r':(.26,-.56),'l':(-.13,-.36)},after=held('card','r',n=2,name=''))
    f.on('OMAR',(1240,1190),d=-1,emo='happy',look=(-.7,.1),face_roll=.05*sin(9*f.t),blush=.5,reach={'l':(-.26,-.66),'r':(.26,-.66)})
line(G,'c08_n7',S(NEW,V(1300,930,1200),fourteen,push=1.16,live=dict(lights=False)),S(NEW,V(1070,850,1050),nocard,push=1.18,live=dict(lights=False)),cues=['he still'])
# ---- the bus again
FULL=dict(out=60)
def wall(c):
    for x in range(1392,1660,68):box(c,x,868,64,74,('fff3da','ffe9c4')[x//68%2],7,4)
    box(c,1380,846,286,28,white if False else 'fffdf6',7,5)
def scene(f,**kw):
    f.put(900,wall);f.put(901,lambda c:T.cat(c,1520,848,f.k(1010)*K.PPM*.9,-1,f.t));BUS(f,1660,**kw)
def cat(f):
    f.put(900,wall);f.put(901,lambda c:T.cat(c,1520,848,f.k(1010)*K.PPM*.9,-1,f.t))
def likes(f):scene(f,emo='happy',look=(-.3,.2),wob=.012)
line(G,'c08_n8',S(LG,V(1300,745,2050),lambda f:scene(f,emo='smile'),push=1.10,live=FULL),S(LG,V(1525,800,560),cat,push=1.25,live=FULL),
     S(LG,V(1660,920,900),likes,push=1.28,live=FULL),cues=["the cat's",'she just'])
def six(f):
    scene(f,emo='surprise' if f.p>.5 else 'happy',look=(.7,.2))
    f.on('ROSIE',(2010,1230),d=-1,emo='smile',look=(-.8,.1),arms_front=True,reach={'l':(-.20,-.52),'r':(.13,-.36)},after=held('stamp','l'))
line(G,'c08_r2',IN(LG,V(1820,900,980),six,1.25,live=FULL))
def you(f):
    f.on('ROSIE',(1010,1190),d=1,emo='smile',look=(.7,-.1));f.on('OMAR',(1650,1190),d=-1,emo='smile',look=(-.7,-.1))
    f.on('BEN',(1330,1200),d=1,emo='smile',motion_yaw=.15,face_yaw=0,look=(0,0),arms_front=True,reach={'r':(.17+.03*f.u(.2,.5),-.40-.16*f.u(.2,.5)),'l':(-.14,-.36)})
def offer(f,c):
    blur(c,'ffcf72','fff3c4');u=f.u(0,.4);p=8*sin(2.4*f.t);y=900-340*u+p
    arm(c,420,1500,690,y+430,'2879dc',170)
    c.save();c.translate(960,y);c.rotate(-.05+.02*sin(2*f.t));T.card(c,0,0,2.3,100,'YOU?');c.restore();palm(c,715,y+385,7,skin='BEN')
line(G,'c08_n9',S(NEW,V(1330,810,1500),you,push=1.35),ins(offer,push=1.18),cues=['who would'])
# Looked at: the rider sits in the bus; Ben sleeps on her hands; the baker goes sideways along the sign, his feet are below the
# picture; Omar shows his muscles (elbows up on purpose); Rosie comes after his push-ups.
WAIVE={'FEET_OFF_FLOOR':{'c08_n2_03','c08_n8_01','c08_n8_03','c08_r2_01'},'SLIDE_NO_STEPS':{'c08_n2_03','c08_n5_01'},'ELBOW':{'c08_n7_02'},
 'CUT_GONE':{'c08_n7_02'},'CUT_JUMP':{'c08_n7_02'},'TAIL_BEHIND':{'c08_r2_01'}}
