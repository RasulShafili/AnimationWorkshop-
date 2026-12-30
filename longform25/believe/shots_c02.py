"""Why he was always weak: a jar of pickles and a very big fan."""
from be_kit import *
G=globals()
ST='be_street:day';H='be_home:day';HN='be_home:day+dusk';SN='be_station:day+gold';NOF=dict(fr=False)
BAG=lambda c,x,y,h:OB.paper_bag(c,x,y+.10*h,.62*h)
def weak(f):
    x,t=GX(f,'BEN',860,1180,'tired_walk',speed=.8)
    f.on('BEN',(x,1180),'tired_walk',d=1,emo='sad',t=t,reach=T.arms(1,(.17,-.58),(.10,-.56)),arms_front=True,look=(.6,.4),after=lambda c,r:T.lemonade(c,(r['hands']['l'][0]+r['hands']['r'][0])/2,r['hands']['r'][1]-4,.5))
    f.put(1181,lambda c:T.puff(c,x+115,1180-.86*K.height('BEN',f.k(1180)),f.k(1180)*K.PPM,f.t))
    x2,t2=GX(f,'TOWN3',1080,1080,'walk',speed=.7)
    f.on('TOWN3',(x2+80,1080),'walk',d=1,emo='smile',t=t2,after=lambda c,r:T.suitcase(c,r['hands']['r'][0],r['hands']['r'][1]+.62*150,150))
def jar(f,open_=0,red=1,emo='angry'):
    def cl(c,r):
        a,b=r['hands']['l'],r['hands']['r'];X,Y=(a[0]+b[0])/2,(a[1]+b[1])/2;T.jar(c,X+3*sin(38*f.t),Y+34,.62)
        for q in('l','r'):T.grasp(c,'BEN',r,q)
        T.sweat(c,r,f.t)
    f.on('BEN',(1060,1130),d=1,emo=emo,look=(.4,.6),blush=red,reach=T.arms(1,(.17,-.53+.006*sin(30*f.t)),(.07,-.56)),arms_front=True,after=cl)
def seasons(f,c):
    q=min(2,int(f.p*3));u=f.p*3-q
    grad(c,0,0,1920,1080,'bfe0d2','dff0e0');box(c,560,60,800,640,'fffdf6',14,12)
    a,b=(('a9c8e8','eef4fb'),('8fd0ec','e6f7d8'),('4fb8dc','fdeccb'))[q];c.save();c.rectangle(590,90,740,580);c.clip();grad(c,590,90,740,580,a,b)
    if q==2:oval(c,1160,230,70,70,'fff2ac',0)
    A.mesa(c,'day',960,620,170,600,6);grad(c,590,596,740,90,('f4f8fc','cfe0a0','f3c98a')[q],('dfe9f4','b8d080','e2a062')[q])
    for i in range(26):
        x,y=590+(i*173+90*f.t)%740,90+(i*97+(190 if q==0 else 120)*f.t)%560
        if q<2:oval(c,x,y,9,9 if q==0 else 6,('ffffff','ffb0cc')[q],0)
    c.restore();stroke(c,[(960,70),(960,690)],'fffdf6',18)
    box(c,-20,800,1960,300,'c98f5c',0,8);[stroke(c,[(0,850+60*i),(1920,860+60*i)],'a86f42',5,.5) for i in range(4)]
    T.jar(c,960,900,2.7)
    if q==0:poly(c,[(850,556),(1070,556),(1010,440),(960,400)],'d8553d',7);box(c,836,536,248,44,'fffdf6',20,6);oval(c,960,398,26,26,'fffdf6',6)
line(G,'c02_n1',S(ST,V(1080,900,1450),weak,transition='in',pan=(130,0,1.20)),IN(H,V(1090,850,780),jar,1.4),ins(seasons,push=1.22),cues=["you can't open","you've been"])
def banner(c,r):
    a,b=r['hands']['l'],r['hands']['r'];X=(a[0]+b[0])/2;Y=min(a[1],b[1])
    box(c,X-190,Y-120,380,130,'fffdf6',10,6);label(c,'GO BEN',X,Y-28,84,'3f9a55')
def fan(f):f.on('OMAR',(1200,1180),'cheer',d=-1,emo='happy',look=(-.3,.1),after=lambda c,r:(banner(c,r),T.grasp(c,'OMAR',r,'l'),T.grasp(c,'OMAR',r,'r')))
def small(f):
    m=f.k(1150)*K.PPM
    f.put(1149,lambda c:A.ball(c,1290,1150-.62*m,.62*m,.02*sin(20*f.t)))
    PUSH(f,'LBEN',1290-.62*m-.40*K.height('LBEN',f.k(1152))+4,1152)
    f.put(1153,lambda c:T.sweat(c,f.s.rigs['BEN'],f.t))
    f.on('LOMAR',(790,1180),'cheer',d=1,emo='happy',look=(.7,0))
line(G,'c02_n2',S(ST,V(1200,840,1000),fan,push=1.22),S(ST,V(1080,960,1150),small,mem=True,push=1.18),cues=["he's believed"])
def shout(f):
    jar(f);f.on('OMAR',(1390,1140),'fist_pump',d=-1,emo='happy',look=(-.7,.1))
line(G,'c02_o1',S(H,V(1230,800,1180),shout,push=1.08,live=NOF))
def flop(f):
    f.on('BEN',(1060,1150),'sit_floor',d=1,emo='sad',look=(.5,-.3));f.put(1165,lambda c:T.jar(c,1270,1175,.62))
    f.on('OMAR',(1470,1140),'cheer',d=-1,emo='happy',look=(-.7,.3))
def ear(f):
    f.on('OMAR',(1270,1150),'talk',d=-1,emo='happy',look=(-.8,0),mouth=.55*abs(sin(9*f.t)))
    f.on('BEN',(1040,1160),d=1,emo='sad',look=(.2,.5),blink=.2)
    f.put(1170,lambda c:[stroke(c,[(1185-26*i-18*cos(a),790+(56+26*i)*a*.5) for a in [-.8+.2*j for j in range(9)]],'ffc94a',8,.9*((3*f.t+1-i/3)%1)) for i in range(3)])
line(G,'c02_n3',S(H,V(1260,930,1250),flop,pan=(0,10,1.16),live=NOF),IN(H,V(1150,860,860),ear,1.3,live=NOF),cues=["not with"])
def leave(f):
    x=1500+110*f.t+70*f.t*f.t
    f.on('BEN',(860,1130),'wave',d=1,emo='smile',look=(.8,-.2));f.on('ROSIE',(640,1140),'arms_crossed',d=1,emo='neutral',look=(.8,-.1))
    def w(c):
        m=A.ppm(896)*.92;X=x-3.9*m-3.5*m
        c.save();c.rectangle(X+1.25*m,896-2.35*m,.72*m,.80*m);c.clip();P.person(c,'OMAR',X+1.61*m,896-.70*m,f.t,-1,.92*A.ppm(896)/K.PPM,'wave',emo='happy',look=(-.7,.3));c.restore()
    f.put(61,w)
def roll(f):
    x=1180+330*f.u(0,.75)
    f.put(1001,lambda c:T.spoon(c,min(x,1500),1000-6*abs(sin(9*f.t))*(1-f.u(0,.8)),.46,7*f.u(0,.75)) if x<1508 else None)
line(G,'c02_n4',S(SN,V(1000,760,1700),leave,pan=(120,0,1.14),live=dict(at=lambda f:1500+110*f.t+70*f.t*f.t,roll=lambda f:f.t*2.5)),
     S(HN,V(1330,960,760),roll,pan=(130,0,1.25)),cues=["and that evening"])
def leaveit(f):
    f.on('ROSIE',(1130,1120),'arms_crossed',d=1,emo='bored' if False else 'neutral',look=(.7,.1));f.on('BEN',(1720,1120),'crouch',d=-1,emo='worried' if False else 'sad',look=(-.7,-.1))
line(G,'c02_r1',S(HN,V(1330,860,1200),leaveit,push=1.16))
def rosie(f):f.on('ROSIE',(1200,1150),'arms_crossed',d=1,emo='neutral',look=(.4,0))
def ghost(f):
    f.on('ROSIE',(1010,1160),'arms_crossed',d=1,emo='neutral',look=(.7,-.1))
    def g(c):
        x,y=1400,1160+8*sin(5*f.t);H=K.height('ROSIE',f.k(1160))
        for q in(-1,1):oval(c,x+q*42,1158,40,16,'fffdf6',5)
        poly(c,[(x-150,1130),(x-120,y-.72*H),(x-70,y-.98*H),(x,y-1.05*H),(x+70,y-.98*H),(x+120,y-.72*H),(x+150,1130),(x+100,1105),(x+50,1135),(x,1105),(x-50,1135),(x-100,1105)],'f4f1fa',7)
        for q in(-46,22):oval(c,x+q,y-.78*H,17,25,'33283e',0)
        oval(c,x-12,y-.60*H,20,24,'33283e',0)
    f.put(1160,g)
def sunny(f):
    f.on('ROSIE',(1200,1180),d=1,emo='neutral',look=(.3,-.4),reach=T.arms(1,(.17,-.54),(-.13,-.36)),arms_front=True,after=lambda c,r:(T.umbrella(c,r['hands']['r'][0],r['hands']['r'][1]+30,1.35*r['h'],'e7598b'),T.grasp(c,'ROSIE',r,'r')))
    f.town([(620,1100),(1730,1100)],seed=0,d=lambda i:1-2*i,emo='happy',look=(0,-.2))
def inyou(f):
    f.on('ROSIE',(1090,1150),'shake_head',d=1,emo='neutral',look=(.8,-.15));f.on('BEN',(1440,1150),d=-1,emo='sad',look=(-.7,.1))
line(G,'c02_n5',S(HN,V(1200,850,800),rosie,push=1.18),IN('be_street:night',V(1200,900,1100),ghost,1.4),S(ST,V(1200,800,1250),sunny,push=1.2),IN(HN,V(1265,870,900),inyou,1.3,live=NOF),cues=["not in ghosts","not in the weather","and never"])
FR=lambda c,x,y,m:A.fridge(c,x,y,m)
def lift(f):
    ONE(f,'BEN',1400,1130,FR,emo='surprise',look=(.3,-.8),lift=0)
    f.on('ROSIE',(960,1140),'arms_crossed',d=1,emo='neutral',look=(.7,-.3));f.put(1003,lambda c:T.spoon(c,1500,1010,.46))
def milk(f):ONE(f,'BEN',1400,1130,lambda c,x,y,m:FRO(c,x,y,m),emo='shock',look=(.2,-.9))
def sorry(f):
    b=.16*abs(sin(2.2*f.t));f.on('BEN',(1220,1090),d=1,emo='sad',look=(.8,.1),lean=.10+b,reach=T.arms(1,(.12,-.50),(.06,-.50)),arms_front=True)
line(G,'c02_n6',S(HN,V(1230,690,1450),lift,push=1.15,live=NOF),S(HN,V(1420,560,900),milk,pan=(0,60,1.15),live=NOF),IN(HN,V(1350,830,950),sorry,1.35),cues=["with the milk","you're so"])
def empty(f):
    f.on('ROSIE',(1010,1140),'shrug',d=1,emo='neutral',look=(.7,-.3));ONE(f,'BEN',1430,1130,FR,emo='surprise',look=(-.7,0))
line(G,'c02_r2',S(HN,V(1220,690,1350),empty,push=1.15,live=NOF))
def lighter(f):
    q=(f.t/.95)%1;L=330*f.u(0,.35)*4*q*(1-q)
    ONE(f,'BEN',1400,1130,FR,emo='happy',look=(.1,-.95),lift=max(0,L));f.on('ROSIE',(960,1140),'arms_crossed',d=1,emo='neutral',look=(.6,-.6))
line(G,'c02_n7',S(HN,V(1290,640,1450),lighter,push=1.16,live=NOF,transition='out'))
# Omar sits in the moving train (no floor, no steps) and leaves the picture with it.
# Omar waves from the train window and leaves the picture with the train.
WAIVE={'HEAD_EDGE':{'c02_n4_01'},'FEET_OFF_FLOOR':{'c02_n4_01'},'SLIDE_NO_STEPS':{'c02_n4_01'},'EDGE_CUT':{'c02_n4_01'},'CUT_JUMP':{'c02_n3_02'}}
