"""The library closes. Ninety tons come back through the water."""
from ld_kit import *
from shots_c06 import dance,band
from la_hands import grasp as grasp_
G=globals()
BN='ld_beach:night';UN='ld_under:night';DK='ld_deck:night';DH='ld_deck:night+hole'
SK=44
# ---- the drop
def none(f):pass
drop_=dict(dance=1,sag=lambda f:f.u(.18,.34),stop=lambda f:f.p>.3,crackpost=True)
DOWN=dict(dance=1,sag=1,stop=True,crackpost=True)
def bandstop(f):band(f,f.p<.35)
def knees(f):
    s=SK*f.u(.12,.38)
    HOLD(f,'FINN',1120,sink=s,emo='scared',look=(.4,-.7))
    WADE(f,'BEN',1620,-1,emo='scared',look=(-.8,-.3))
line(G,'c07_n1',S(BN,V(1290,520,1700),none,push=1.22,shake=.26,transition='in',live=drop_),
     S(DK,V(430,690,860),bandstop,shake=.35,pan=(0,0,1.10)),
     S(UN,V(1330,850,1200),knees,push=1.2,shake=.25,live=UND(sink=lambda f:SK*f.u(.12,.38),second=1,dust=1)),
     cues=['the band','mister' if False else "mr. finn's"])
def under2(f,x=1390,**kw):
    tr=2.5*sin(31*f.t)
    HOLD(f,'FINN',1120,sink=SK+tr,emo='scared',look=(.6,-.3))
    HOLD(f,'BEN',x,sink=SK+tr,emo='angry',look=(.1,-.6),blush=1,**kw)
    f.put(2300,lambda c:T.sweat(c,f.s.rigs['BEN'],f.t,4))
TW=lambda f:SK+2.5*sin(31*f.t)
def comein(f):
    HOLD(f,'FINN',1120,sink=SK,emo='scared',look=(.8,-.2));x=1620-230*f.u(0,.55)
    if f.p<.55:WADE(f,'BEN',x,-1,emo='scared',look=(-.8,-.4))
    else:HOLD(f,'BEN',1390,sink=SK,emo='angry',look=(.1,-.6),blush=1)
def nothing(f):
    under2(f)
line(G,'c07_n2',S(UN,V(1330,850,1100),comein,pan=(-40,0,1.12),live=UND(sink=SK,second=1)),S(UN,V(1262,870,830),nothing,push=1.2,live=UND(sink=TW,second=1)),cues=["you've got nothing"])
def scared(f,run=False):
    P0=[(560,1070),(800,1060),(1040,1075),(1290,1060),(1540,1072),(1790,1060)]
    f.town(P0,seed=0,emo='scared',look=(.5,.4),d=lambda i:1 if i%2 else -1)
    f.town([(680,1240),(960,1250),(1240,1240),(1520,1250),(1800,1240)],seed=5,emo='scared',look=(.4,.4),d=lambda i:-1 if i%2 else 1)
def think(f):
    under2(f)
line(G,'c07_n3',S(DK,V(1150,820,1700),scared,push=1.22,shake=.4),S(BN,V(1500,470,1500),none,pan=(330,-40,1.25),live=dict(DOWN,only=None)),
     S(UN,V(1300,860,1000),think,push=1.18,live=UND(sink=TW,second=1)),cues=['they have','but who'])
# ---- Rosie
def boss(f,x=1500,y=1180,**kw):
    def tools(c,r):
        A.big_book(c,*[r['hands']['l'][0]-12,r['hands']['l'][1]+4],.60);grasp_(c,'ROSIE',r,'l')
        THINGS['stamp'](c,*r['hands']['r'][:2],r['h']);grasp_(c,'ROSIE',r,'r')
    q=dict(emo='angry',look=(.2,-.7),reach={'l':(-.21,-.46),'r':(.22,-.50)},arms_front=True,after=tools);q.update(kw)
    f.on('ROSIE',(x,y),d=1,**q)
line(G,'c07_r1',IN(BN,V(1500,860,960),boss,1.32,live=DOWN))
def freeze(f):
    scared(f)
def stare(f):boss(f,look=(.1,-.9),mouth=0)
def sneak(f):
    f.on('TOWN5',(1500,1100),d=1,emo='sad',look=(.5,.9),lean=-.03);f.on('TOWN6',(1230,1090),d=1,emo='sad',look=(.6,.8));f.on('TOWN10',(1760,1095),d=1,emo='sad',look=(.5,.8))
line(G,'c07_n4',S(BN,V(1500,900,800),stare,pan=(-150,-250,.48),live=DOWN),S(DK,V(1500,800,950),sneak,push=1.18),cues=['and nobody'])
def comes(f):
    boss(f,820,1170,emo='neutral',look=(.8,0))
    for i,w in enumerate(('BAKER','TOWN6','TOWN5','TOWN10','TOWN9','TOWN12')):
        f.walk(w,1230+215*i,-400,1130+12*(i%3),'walk',speed=.62,emo='sad',look=(-.4,.7),blush=1)
def shoes(f):
    """the edge of the sea: every shoe goes under and pushes a small wave"""
    who=('BAKER','TOWN6','TOWN5','TOWN10','TOWN9','TOWN12')
    for i,w in enumerate(who):f.walk(w,1230+215*i,-400,1130+12*(i%3),'walk',speed=.62,emo='sad',look=(-.4,.7),blush=1)
    top=lambda x:1052+9*sin(.012*x+1.7*f.t)
    def sea(c):
        poly(c,[(x,top(x)) for x in range(-40,2480,40)]+[(2480,1500),(-40,1500)],'23408f',0)
        stroke(c,[(x,top(x)) for x in range(-40,2480,40)],'cfe0ff',7,.9)
        for i in range(16):
            x=(i*157+34*f.t)%2400;y=1078+(i*53)%190;stroke(c,[(x,y),(x+70+i%3*24,y)],'6f8fe0',5,.6)
    f.put(1000,sea)
    def over(c):
        c.save();c.rectangle(-50,1088,2600,500);c.clip();rect(c,-50,1088,2600,500,'2b4ea6',.62);c.restore()
        for i,w in enumerate(who):
            r=f.s.rigs.get(w)
            if not r:continue
            X=r['head'][0]
            for q in(-1,1):
                a=(f.t*1.9+.5*(q>0)+i*.31)%1;y=1096+10*(i%3)
                o=X+q*52;c.save();c.translate(o,y);c.scale(1,.26);c.arc(0,0,26+70*a,0,2*pi);c.restore();c.set_source_rgba(.86,.93,1,.75*(1-a));c.set_line_width(5);c.stroke()
                if a<.6:
                    for k_ in range(4):
                        s=(k_-1.5);oval(c,o+s*40*a,y-90*a*(1-a/.62)*(1+.3*(k_%2))-6,7,8,'dcebff',0,.9)
    f.put(1300,over)
def bakerin(f):
    HOLD(f,'FINN',1120,sink=SK,emo='scared',look=(.8,0));HOLD(f,'BEN',1390,sink=SK,emo='surprise',look=(.8,0),face_yaw=.4)
    u=f.u(0,.8);WADE(f,'BAKER',2050-250*u,-1,emo='sad',look=(-.7,.5),blush=1)
    QUEUE(f,('TOWN6','TOWN5'),2230-150*u,170,blush=1)
line(G,'c07_n5',S(BN,V(1300,850,1600),comes,push=1.2,live=dict(DOWN,dance=.6)),S(BN,V(1330,1070,760),shoes,pan=(-150,0,1.08),live=dict(DOWN,dance=.6)),
     S(UN,V(1560,850,1260),bakerin,push=1.03,live=UND(sink=SK,second=1)),cues=['into the water',"the baker's first"])
def stamp(n):
    def go(f,c):
        wood(c,'3b3f74','6a6fae')
        hit=f.t>.20;dy=-330*(1-smooth(f.t/.20)) if not hit else -260*smooth((f.t-.42)/.3)
        T.card(c,960,560,2.2,n,'',stamp=1 if hit else 0);y=540+dy
        c.save();c.translate(930,y-40);c.scale(5.2,5.2);box(c,-46,-14,92,26,'26384a',6,3);box(c,-13,-64,26,52,'c98f5c',6,4);oval(c,0,-72,27,21,'d8435a',4);c.restore()
        arm(c,1500,-300,980,y-470,'ee7fb0',150);palm(c,935,y-430,6.2,skin='ROSIE')
    return go
def first(f):
    HOLD(f,'FINN',1120,sink=SK,emo='surprise',look=(.8,0));QSHAKE(f,'BAKER',sink=SK,num=1,blush=1,ben='surprise')
def nxt(who,n,ben='smile',sink=SK,pic=None,t0=0,**kw):
    def go(f):
        s=sink(f) if callable(sink) else sink
        HOLD(f,'FINN',1120,sink=s,emo='smile' if n>2 else 'surprise',look=(.8,0));QSHAKE(f,who,sink=s,num=n if not pic else None,pic=pic,ben=ben,t0=t0,**kw)
    return go
U1=UND(sink=SK,second=1)
line(G,'c07_n6',S(UN,V(1398,830,970),first,push=1.06,live=U1),ins(stamp(17),shake=.3),S(UN,V(1390,830,950),nxt('TOWN6',2,t0=-.1),push=1.08,live=U1),
     ins(stamp(42),shake=.3),S(UN,V(1390,830,930),nxt('TOWN5',3,t0=-.1),push=1.06,live=U1),cues=['stamp','the next','stamp#2' if False else 'two','three'])
def medal(c,r):
    for d in(-1,1):poly(c,[(d*.1*r,-.75*r),(d*.42*r,-1.05*r),(d*.62*r,-.95*r),(d*.22*r,-.45*r)],'d8435a',4)
    oval(c,0,-.2*r,.42*r,.42*r,'ffc94a',6);T.star(c,0,-.2*r,.30*r,1,0,'fffdf6')
def lifted(c,r):
    H=1.15*r;k=H/K.height('BEN',1)
    P.person(c,'TOWN30',0,.10*r,0,1,k*.85,'cheer',.4 and emo_) if False else None
    P.person(c,'TOWN14',-.02*r,.16*r,.4,1,k*.72,'cheer',emo='happy',no_shadow=True);P.person(c,'TOWN15',.0*r,-.62*r,1,1,k*.62,'dance',emo='happy',no_shadow=True)
U2=UND(sink=SK*.8,second=1)
def waiting(f):
    HOLD(f,'FINN',1120,sink=SK*.8,emo='smile',look=(.8,0));QSHAKE(f,'TOWN12',sink=SK*.8,t0=-.6,emo='smile',ben='smile')
    QUEUE(f,('TOWN9','TOWN7','TOWN14','TOWN2'),1930,185,emo='smile')
line(G,'c07_n7',S(UN,V(1600,800,1380),waiting,push=1.04,live=U2),
     S(UN,V(1420,745,1120),nxt('TOWN9',9,pic=lambda c,r:T.sofa(c,0,0,.56*r),sink=SK*.8,emo='smile'),push=1.14,live=U2),
     S(UN,V(1420,745,1120),nxt('TOWN7',9,pic=medal,sink=SK*.8,emo='smile'),push=1.14,live=U2),
     S(UN,V(1420,745,1120),nxt('TOWN14',9,pic=lifted,sink=SK*.8,emo='happy'),push=1.10,live=U2),cues=['i moved','i won','i danced'])
def many(who,n,s0,s1,ben):
    g=lambda f:s0+(s1-s0)*f.u(.1,.7)
    def go(f):nxt(who,n,ben,g)(f)
    return go,UND(sink=g,second=1)
a_,la=many('TOWN2',20,36,24,'neutral');b_,lb=many('TOWN17',40,22,6,'smile');c_,lc=many('TOWN20',60,4,-22,'smile')
line(G,'c07_n8',S(UN,V(1400,830,1000),a_,push=1.08,live=la),S(UN,V(1400,820,950),b_,push=1.06,live=lb),S(UN,V(1400,810,920),c_,push=1.05,live=lc),
     S(BN,V(1290,500,1400),none,push=.80,live=dict(sag=lambda f:1-.95*f.u(.1,.8),crackpost=True,lights=True)),cues=['forty','sixty','and slowly'])

# ---- let go, Mr. Finn
UP=-24
def gentle(f):
    HOLD(f,'FINN',1120,sink=0,emo='sad',look=(.8,-.1),face_yaw=.35);HOLD(f,'BEN',1390,sink=UP+14,emo='smile',look=(-.8,.05),face_yaw=-.45)
UB=UND(sink=UP+14,second=1)
line(G,'c07_b1',IN(UN,V(1300,850,850),gentle,1.28,live=UB))
def forgot(f):
    HOLD(f,'FINN',1120,sink=0,emo='surprise',look=(-.5,-.5) if f.p<.5 else (.5,-.5));HOLD(f,'BEN',1390,sink=UP+14,emo='smile',look=(-.8,.05),face_yaw=-.4)
def taken(f):
    u=f.u(.05,.45);y=-60*u
    HOLD(f,'BEN',1390,sink=UP+14-26*u,emo='smile',look=(-.7,.1),face_yaw=-.3)
    r=lambda s:(s*(.27-.10*u),-.70+.26*u)
    f.on('FINN',(1120,SEA),z=SEA+1,emo='sad' if f.p<.6 else 'smile',motion_yaw=0,face_yaw=.2,arms_front=True,look=(.7,-.2),reach=dict(l=r(-1),r=r(1)),blink=.3)
    f.put(SEA+36,lambda c:A.rings(c,1120,f.t))
line(G,'c07_n9',IN(UN,V(1210,850,840),forgot,1.2,live=UB),S(UN,V(1270,830,1050),taken,push=1.15,live=UND(sink=lambda f:UP+14-26*f.u(.05,.45)-34*f.u(.05,.45)*0,second=1)),cues=['you take'])

# ---- Pia
def dogp(f,x,y,**kw):f.put(y-1,lambda c:T.dog(c,x,y,f.k(y)*K.PPM*.9,-1,f.t,**kw))
def alone(f,shout=.6):
    f.on('PIA',(1800,1060),d=-1,emo='scared',look=(-.8,.2),mouth=shout*abs(sin(6*f.t)))
    dogp(f,2060,1055,wag=0)
def scream(f):
    alone(f,1)
def gap_(f):
    alone(f)
    f.town([(560,1050),(760,1065),(950,1050)],seed=9,emo='scared',look=(.8,0),d=1)
line(G,'c07_n10',S(DH,V(1820,900,800),scream,push=1.22),S(DH,V(1350,860,1700),gap_,pan=(80,0,1.18)),cues=['and between'])
def stuck(f,all_=True):
    HOLD(f,'BEN',1390,sink=UP,emo='scared',look=(-.3,-.8))
    for i,(w,x) in enumerate((('FINN',1090),('BAKER',1700),('TOWN6',1880),('TOWN5',2060),('TOWN10',900),('TOWN9',2240),('TOWN12',710))[:None if all_ else 2]):
        WADE(f,w,x,1 if x<1390 else -1,z=SEA+3+i,emo='scared',look=(.3 if x<1390 else -.3,-.8))
line(G,'c07_n11',IN(UN,V(1395,850,900),lambda f:stuck(f,False),1.2,live=UND(sink=UP,second=1)),S(UN,V(1440,840,1200),stuck,push=.76,live=UND(sink=UP,second=1)),cues=['all the'])
def run(f):f.walk('OMAR',250,4000,1080,'sprint' if 'sprint' in M.MOVES else 'run',emo='angry',look=(.8,0))
def pole(c):
    box(c,900,1030,420,26,'c3ccf2',8,5);oval(c,905,1043,26,26,'ffc94a',5)
def leap(f):
    u=clamp((f.t-.15)/.95);x=760+620*u;y=1080-230*4*u*(1-u)*.8
    f.put(1070,lambda c:(pole(c),A.halo(c,x,1084,90,14,'0f1440',.4)))
    f.on('OMAR',(x,y),'jump' if 0<u<1 and False else 'run',d=1,z=1081,k=f.k(1080),emo='angry',look=(.8,.1),t=.16+.0*f.t if 0<u<1 else f.t*0+.16,no_shadow=True)
OMX=470
def flat(f,**kw):
    y=1060
    def go(c):f.s.rigs['OMAR']=T.prone(c,'OMAR',640,y,f.k(y),f.t,1,**{**f.face('OMAR','OMAR'),**kw})
    f.put(y,go);f.put(y-2,lambda c:A.halo(c,860,y+6,270,16,'0f1440',.45))
def reachout(f):
    flat(f,emo='scared');alone(f,0)
def alonerun(f):f.on('OMAR',(1500,1170),d=1,emo='angry' if f.p>.45 else 'scared',look=(.3,-.8) if f.p<.45 else (.8,-.2),lean=.05*f.u(.45,.7))
line(G,'c07_n12',IN(BN,V(1500,870,820),alonerun,1.3,live=dict(sag=.05,crackpost=True,lights=True)),
     S(DK,V(420,850,1150),run,track=ride('OMAR',250,1080,850,'sprint' if 'sprint' in M.MOVES else 'run',1,150),live=dict(bandstand=False)),
     S(DK,V(1060,820,1250),leap,air=True,pan=(150,0,1.08),live=dict(bandstand=False)),
     S(DH,V(960,960,900),reachout,pan=(190,-30,.78),live=dict(bandstand=False)),cues=["he's running",'he jumps','he lies'])
line(G,'c07_o1',IN(DH,V(1290,900,1480),reachout,1.12,live=dict(bandstand=False)))

# ---- the catch, seen from the side
def side(c,t):
    grad(c,0,0,1920,760,'0e1748','3d4f9e');grad(c,0,760,1920,320,'223a86','0f1f55')
    for i in range(50):A.dot(c,(i*397)%1920,(i*173)%560,2+i%3,'fff6d8',.8)
    A.ripple(c,t,790,1080,26,3,'9fc0ff',.7,0,1920)
    for x in(130,460):box(c,x,430,74,700,'54446f',8,8)
    box(c,-60,380,790,66,'7a6a9a',8,8);[stroke(c,[(60+110*i,386),(60+110*i,440)],'3a3164',6) for i in range(6)]
    for i in range(4):poly(c,[(728,384+15*i),(752+18*((i*3)%4),390+15*i),(728,398+15*i)],'9a86bc',3)
HK=880/K.height('OMAR',1)
PH,DH_=(850,672),(1120,600)
def hang(f,c,fly=None,shake_=1):
    side(c,f.t)
    pk=.60*HK;H=K.height('PIA',pk);dm=pk*K.PPM*.56
    def pia(X,Y,a=0,**kw):
        c.save();c.translate(X,Y);c.rotate(a);P.person(c,'PIA',0,0,0,1,pk,no_shadow=True,**kw);c.restore()
    def dog_(X,Y,a=0,run=False):
        c.save();c.translate(X,Y);c.rotate(a);T.dog(c,0,0,dm,-1,f.t*(1 if run else 0),walk=run,wag=None if run else .3*sin(8*f.t));c.restore()
    back=1.30*dm                                             # from the paws to the harness on the back
    if fly is None:
        sw=.05*sin(3*f.t)
        c.save();c.translate(*PH);c.rotate(sw);pia(-.20*H,.96*H,emo='scared' if shake_ else 'happy',look=(-.3,-.8),arms_front=True,reach={'r':(.20,-.93),'l':(-.17,-.45)});c.restore()
        c.save();c.translate(*DH_);c.rotate(-sw);dog_(0,back);c.restore()
    else:
        u=clamp(fly/.62);v=clamp((fly-.30)/.70)
        lp=lambda a,b,q,h:(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q-h*4*q*(1-q))
        X,Y=lp((1820,900),(PH[0]-.20*H,PH[1]+.96*H),u,240)
        pia(X,Y,emo='scared',look=(.6,-.4),reach={'r':(.20,-.93),'l':(-.20,-.93)},arms_front=True)
        X,Y=lp((2250,860),(DH_[0],DH_[1]+back),v,260);dog_(X,Y,.12*sin(pi*v),v<1)
    if fly is None:stroke(c,[(DH_[0]-60,DH_[1]+46),(DH_[0]-24,DH_[1]+6),(DH_[0]+24,DH_[1]+6),(DH_[0]+60,DH_[1]+46)],'d8435a',15)
    T.prone(c,'OMAR',140,384,HK,f.t,1,hands=(DH_,PH),shake_=shake_,emo='angry',blush=1,look=(.7,-.2))
def flying(f,c):hang(f,c,fly=clamp(f.p*1.06),shake_=0)
def hanging(f,c):hang(f,c)
def pullup(f):
    f.on('OMAR',(860,1080),d=1,emo='happy',look=(.5,.5),reach={'l':(-.24,-.44+.010*sin(40*f.t)),'r':(.24,-.44+.010*sin(37*f.t))},arms_front=True)
    f.on('PIA',(1040,1085),d=-1,emo='happy',look=(-.6,-.5));f.put(1050,lambda c:T.dog(c,560,1052,f.k(1052)*K.PPM*.9,1,f.t))
    def num(c):
        z=smooth((f.word('eleven')+.05)/.2)
        if z>0:c.save();c.translate(1070,690);c.scale(z,z);label(c,'11',0,0,150,'1a2350');label(c,'11',-7,-8,150,'ffc94a');c.restore()
    f.put(2500,num)
line(G,'c07_n13',ins(flying),ins(hanging,push=1.10,shake=.2),S(DH,V(860,840,1050),pullup,push=1.18,live=dict(bandstand=False)),cues=['and the dog','his arms'])
def ask(f,ben='smile',om='happy'):
    HOLD(f,'BEN',1390,sink=UP,emo=ben,look=(.8,0),face_yaw=.45)
    WADE(f,'OMAR',1720,-1,emo=om,look=(-.8,0),face_yaw=-.4)
line(G,'c07_b2',IN(UN,V(1530,840,850),ask,1.25,live=UND(sink=UP,second=1)))
line(G,'c07_o2',IN(UN,V(1590,850,700),lambda f:ask(f,'happy','smile'),1.3,live=UND(sink=UP,second=1)))

# ---- goodbye
SHORE=[(300,1080),(470,1105),(640,1080),(1700,1085),(1880,1110),(2060,1085)]
def shore(f,**kw):f.town(SHORE,seed=5,view='back',**kw)
def cap(f):
    u=f.u(.15,.5)
    def c_(c,r):
        x,y=r['hands']['r'][:2];h=r['h'];box(c,x-.06*h,y-.05*h,.12*h,.06*h,'c8553d',.03*h,3);stroke(c,[(x+.02*h,y+.005*h),(x+.12*h,y+.012*h)],'c8553d',.022*h);grasp_(c,'FINN',r,'r')
    f.town([(1010,1090),(1790,1090),(1960,1105)],seed=5,emo='sad',look=(-.3,-.3),d=-1)
    f.on('FINN' if u<.05 else 'FINNB',(1400,1170),name='FINN',d=-1,emo='sad',look=(-.7,-.5),arms_front=True,reach={'r':(.18,-.84+.36*u),'l':(-.13,-.36)},after=c_ if u>=.05 else None)
def lastpush(f):
    u=f.u(.35,.75);HOLD(f,'BEN',1390-30*u,sink=UP-20*u,emo='smile' if u<.3 else 'angry',look=(-.6,-.5),face_yaw=-.35)
def away(f):shore(f)
line(G,'c07_n14',S(BN,V(1200,760,1900),away,push=1.18,live=dict(sag=.05,crackpost=True,lights=True)),S(BN,V(1400,890,1050),cap,push=1.18,live=dict(sag=.05,crackpost=True,lights=True)),
     S(UN,V(1380,840,1050),lastpush,push=1.2,live=UND(sink=lambda f:UP-20*f.u(.35,.75),second=1)),cues=['mister finn','you give'])
def fallw(f):shore(f)
def last(f):
    shore(f);f.on('BEN',(1130,1120),view='back');f.on('FINNB',(1310,1115),name='FINN',view='back');f.on('ROSIE',(960,1125),view='back')
    x=1990;f.put(61,lambda c:(A.gull(c,x,700-170-(1-f.u(.1,.45))*260,.62,-1,f.t,fly=f.p<.45)))
line(G,'c07_n15',S(BN,V(1290,640,1900),fallw,push=1.12,shake=.45,live=dict(fall=lambda f:f.p*1.0+.001,sag=.05,lights=False,crackpost=True)),
     S(BN+'+gone',V(1300,760,1700),last,pan=(180,-60,1.22),transition='out'),cues=['then'])
# Looked at every one: legs are under water when people wade; the band stands on its stage; the picture in the round cloud is a
# story (no floor, the same man again); one visitor after another gives back a ton (cuts on purpose); the rescue is drawn from
# the side on its own background; FINN and FINNB are the same man with and without his cap; TOWN10 is no baker (no hat, no apron).
WAIVE={'FEET_OFF_FLOOR':{'c07_n1_02','c07_n7_04','c07_n13_01','c07_n13_02'},'SLIDE_NO_STEPS':{'c07_n2_01','c07_n5_03','c07_n13_01'},
 'ON_PROP':{'c07_n13_01'},'EDGE_CUT':{'c07_n13_02'},'DEPTH_SCALE':{'c07_n13_01','c07_n13_02'},'POP':{'c07_n14_02'},'ELBOW':{'c07_n14_02'},'CUT_JUMP':{'c07_n12_03'},'EXTRA_TWICE':{'c07_n7_04'},
 'CUT_GONE':{'c07_n7_01','c07_n7_02','c07_n7_03','c07_n7_04','c07_n8_01','c07_n8_02','c07_n8_03'},
 'LOOKALIKE':{'c07_n5_01','c07_n5_03','c07_n11_01','c07_n11_02','c07_n7_04'}}
