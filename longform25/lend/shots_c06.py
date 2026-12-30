"""Saturday night. Somebody hums under the pier."""
from ld_kit import *
G=globals()
BN='ld_beach:night';UN='ld_under:night';UDAY='ld_under:day';DK='ld_deck:night'
def go(f,x0=700):
    f.walk('BEN',x0,3000,1170,'tired_walk',emo='angry',look=(.8,0),after=held('torch','r',ang=.05),reach={'r':(.20,-.48)},arms_front=True)
def sock(f,c):
    blur(c,'2b3f8c','6f8ee6','fff3c8');stroke(c,[(0,170),(960,215),(1920,170)],'fff6dd',10)
    T.sock(c,930,215,1.75,f.t)
    box(c,890,180,24,90,'ffc94a',6,5);box(c,990,180,24,90,'ffc94a',6,5)
line(G,'c06_n1',S(BN,V(1000,880,1500),go,pan=(230,0,1.12),transition='in',live=dict(dance=1)),
     S(BN,V(1330,900,800),lambda f:go(f,1180),pan=(190,-20,1.06),live=dict(dance=1)),ins(sock,push=1.2),cues=["you're tired",'and you'])
def dance(f):
    f.town([(640,1050),(900,1060),(1160,1045),(1420,1060),(1680,1050),(1940,1060)],seed=0,move=['dance','cheer','clap'],emo='happy',d=lambda i:1 if i%2 else -1)
    f.town([(500,1240),(820,1250),(1140,1240),(1460,1250),(1780,1240),(2080,1250)],seed=5,move=['dance','clap','dance'],emo='happy',d=lambda i:-1 if i%2 else 1)
def band(f,play=True):
    for i,(w,x) in enumerate((('DRUM',250),('TRUMPET1',430),('TRUMPET2',610))):
        b=abs(sin(pi*1.9*f.t+i*.4)) if play else 0
        if w=='DRUM':
            f.on(w,(x,822),d=1,z=822,emo='happy' if play else 'surprise',root_y=-.02*b,reach={'l':(-.17,-.42-.07*b),'r':(.17,-.48+.07*b)},arms_front=True)
            f.put(823,lambda c,x=x:(box(c,x-52,738,104,82,'fff6dd',12,5),[stroke(c,[(x-48+24*j,744),(x-36+24*j,814)],'d8435a',6) for j in range(4)]))
        else:
            def horn(c,r):
                X,Y=r['hands']['r'][:2];h=r['h'];stroke(c,[(X-.10*h,Y-.03*h),(X+.13*h,Y-.03*h)],'ffc94a',.035*h);poly(c,[(X+.12*h,Y-.05*h),(X+.22*h,Y-.10*h),(X+.22*h,Y+.04*h),(X+.12*h,Y-.01*h)],'ffc94a',3)
                grasp_(c,w,r,'r')
            f.on(w,(x,822),d=1,z=822,emo='neutral' if play else 'surprise',face_yaw=.6,root_y=-.015*b,reach={'r':(.20,-.70 if play else -.46),'l':(-.13,-.40)},arms_front=True,after=horn)
from la_hands import grasp as grasp_
line(G,'c06_n2',S(BN,V(1290,480,1600),lambda f:None,pan=(-60,-60,1.30),live=dict(dance=1)),
     S(DK,V(430,690,900),band,push=1.18),S(DK,V(1230,830,1800),dance,pan=(120,0,1.22)),cues=['and a band',"and everybody's"])
def ear(f):
    f.on('BEN',(1250,1170),d=1,emo='surprise' if f.p>.55 else 'sad',look=(-.3,-.8) if f.p<.4 else (.9,-.1),reach={'r':(.17,-.68) if f.p>.5 else (.13,-.36),'l':(-.17,-.40)},arms_front=True,after=held('torch','l',d=-1,ang=.45))
def hum(f):
    def g(c):
        for i in range(5):
            q=(f.t*.45+i/5)%1;T.note(c,1215+60*sin(3*q+i)+90*q,690-330*q*.6,13+8*q,(1-q)*min(1,q*5))
    f.put(70,g)
line(G,'c06_n3',S(BN,V(1290,870,960),ear,push=1.10,live=dict(dance=1)),S(BN,V(1240,640,1300),hum,push=1.75,live=dict(dance=1)),cues=["somebody's"])

def enter(f):
    u=f.t*130
    WADE(f,'BEN',2060-u,move='idle',emo='scared' if False else 'surprise',look=(-.8,-.1),after=held('torch','l',d=-1,ang=.03),reach={'l':(-.20,-.64)},arms_front=True)
def seen(f,beamlight=True,**kw):
    HOLD(f,'FINN',1120,emo='sad',look=(.3,.4),blink=.3,root_y=.004*sin(2*f.t),**kw)
def torchlight(f,x=1650):
    WADE(f,'BEN',x,emo='surprise',look=(-.8,-.1),after=held('torch','l',d=-1,ang=.03),reach={'l':(-.20,-.66)},arms_front=True)
def both(f,**kw):seen(f,**kw);torchlight(f)
line(G,'c06_n4',S(UN,V(1790,800,1150),enter,pan=(-150,0,1.08),live=UND()),S(UN,V(1560,840,1100),both,pan=(-215,0,1.10),live=UND()),cues=['and in the'])
line(G,'c06_n5',S(UN,V(1370,860,1000),lambda f:both(f),pan=(-120,-190,.56),live=UND()))
def oh(f):HOLD(f,'FINN',1120,emo='surprise',look=(.8,-.1),face_yaw=.4);torchlight(f)
line(G,'c06_f1',IN(UN,V(1375,845,900),oh,1.25,live=UND()))

# ---- how it happened (Friday, daylight)
def mend(f):
    def ham(c,r):
        x,y=r['hands']['r'][:2];T.hammer(c,x,y,f.k(SEA)*K.PPM,.5+.5*sin(6*f.t));grasp_(c,'FINN',r,'r')
    f.on('FINN',(980,SEA),d=1,emo='neutral',look=(.8,-.3),reach={'r':(.25,-.66+.06*sin(6*f.t)),'l':(-.13,-.50)},arms_front=True,after=ham)
    f.put(SEA-61,lambda c:A.beam(c,1290,790,520,'day'))
def pick(f):
    HOLD(f,'FINN',1120,sink=0,emo='neutral',look=(.1,-.6),root_y=.02*(1-f.u(0,.5)))
def stuck(f):
    HOLD(f,'FINN',1120,sink=14*abs(sin(2.6*f.t)),emo='scared',look=(.7*sin(3*f.t),-.4))
line(G,'c06_n6',IN(UDAY,V(1150,830,1050),mend,1.25,mem=True),S(UDAY,V(1160,820,1300),pick,push=1.18,mem=True,live=UND()),
     S(UDAY,V(1160,840,1000),stuck,push=1.22,mem=True,live=UND(sink=lambda f:14*abs(sin(2.6*f.t)))),cues=['he wanted','but when'])
def call(f):
    HOLD(f,'FINN',1120,emo='scared',look=(.8,-.2),face_yaw=.45,mouth=.75+.2*sin(9*f.t))
def hours(f,c):
    A.under(c,'night' if f.p>.5 else 'day','') if False else None
def standing(f):
    HOLD(f,'FINN',1120,emo='sad',look=(0,.4),blink=.45)
def two(f,c):
    grad(c,0,0,1920,1080,'2a7f9c','9fe2dd')
    box(c,-40,600,2000,560,'a87450',10,10);[stroke(c,[(0,690+120*i),(1920,700+120*i)],'7a4f38',7,.5) for i in range(3)]
    u=f.u(.30,.50);v=f.u(.62,1.0)
    T.biscuit(c,720,520,86)
    gx,gy=1900-850*u+620*v,640-420*v
    if v<=0 and u<1:T.biscuit(c,960,520,86)
    A.gull(c,gx+0,gy-20,3.6,-1 if v<=0 else 1,f.t,fly=u<1 or v>0,biscuit=u>=1) if f.p>.2 else None
line(G,'c06_n7',S(UDAY,V(1160,840,1100),call,pan=(60,-20,1.15),mem=True,live=UND(water=6)),
     S(UN,V(1130,850,900),standing,pan=(0,-60,.62),live=UND()),ins(two),cues=["he's been",'he had'])
def shame(f):
    HOLD(f,'FINN',1120,emo='sad',look=(.8,0),face_yaw=.3)
    WADE(f,'BEN',1560,emo='sad',look=(-.6,.5))
line(G,'c06_b1',IN(UN,V(1360,840,900),shame,1.22,live=UND()))
def verylate(f):
    HOLD(f,'FINN',1120,emo='smile',look=(.8,-.1),face_yaw=.35)
    WADE(f,'BEN',1560,emo='sad',look=(-.8,0))
line(G,'c06_f2',IN(UN,V(1355,840,880),verylate,1.22,live=UND()))
def low(f):
    HOLD(f,'FINN',1120,emo='sad',look=(.6,0));WADE(f,'BEN',1560,emo='sad',look=(-.2,.9),blink=.3)
def up(f):
    q=f.p>.55
    HOLD(f,'FINN',1120,emo='scared' if q else 'sad',look=(.8,-.6));WADE(f,'BEN',1560,d=1 if q else -1,emo='scared' if q else 'sad',look=(.7,-.8))
line(G,'c06_n8',IN(UN,V(1610,860,640),low,1.2,live=UND()),
     S(UN,V(1810,740,1150),up,push=1.15,shake=.62,live=UND(second=lambda f:1 if f.p>.6 else 0,dust=lambda f:1 if f.p>.6 else 0),transition='out'),cues=['and then'])
# Looked at: the band stands on its stage (above the deck); he wades, his legs are under water.
WAIVE={'BUBBLE_FLIP':{'c06_f2_01'},'FEET_OFF_FLOOR':{'c06_n2_02'},'SLIDE_NO_STEPS':{'c06_n4_01'}}
