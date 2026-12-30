"""At first it is wonderful: a sofa, a van, a goat, a cactus."""
from be_kit import *
G=globals()
ST='be_street:day';SG='be_street:day+gold';H='be_home:day';RD='be_road:day';SQ='be_square:day';GA='be_garage:day';SN='be_station:day';NOF=dict(fr=False);NOB=dict(frame=False)
def supported(c,x,y,m):
    with T.at(c,x,y,m/100):
        box(c,-84,-30,168,31,'19726e',6,5)
    T.sofa(c,x,y,m)
def sofa(f):
    OVER(f,'BEN',1240,1130,supported,emo='happy',look=(-.5,0));f.on('ROSIE',(760,1140),'arms_crossed',d=1,emo='neutral',look=(.7,-.3))
def light_(f):
    f.on('ROSIE',(800,1150),'shrug',d=1,emo='neutral',look=(.8,-.2));OVER(f,'BEN',1240,1130,supported,emo='happy',look=(-.7,0),z=1129)
CAR=UP(lambda c,x,y,m:T.car(c,x,y,m),.42)
def liftcar(f):
    ONE(f,'BEN',1240,1150,CAR,emo='happy',look=(-.4,-.2));f.on('ROSIE',(700,1170),'idle',d=1,emo='neutral',look=(.7,-.5))
def upany(f):
    f.on('ROSIE',(740,1170),'shake_head',d=1,emo='neutral',look=(.6,-.6));ONE(f,'BEN',1240,1150,CAR,emo='happy',look=(-.6,0))
line(G,'c03_n1',S(H,V(1120,760,1450),sofa,push=1.2,live=NOF,transition='in'),IN(H,V(1080,780,1170),light_,1.2,live=NOF),S(ST,V(1160,740,1700),liftcar,push=1.2),IN(ST,V(1010,850,1250),upany,1.2),cues=["she says it's","you lift the car","she says it was"])
def stuck(f):
    m=f.k(1080)*K.PPM
    def go(c):
        c.save();c.rectangle(600,300,1300,792);c.clip();T.van(c,1230,1080,m,roll=9*f.t,sink=.34,rot=.012*sin(30*f.t));c.restore()
        poly(c,[(850,1100),(920,1052),(1040,1074),(1200,1058),(1380,1070),(1560,1048),(1640,1100),(1500,1118),(980,1118)],'e2aa68',0)
        for i in range(6):
            q=(f.t*1.7+i/6)%1;oval(c,960-240*q,1060-120*q*(1-q)*2,26*(1-q)+8,20*(1-q)+6,'f3cf98',0,.8*(1-q))
    f.put(1080,go);f.on('BAKER',(1800,1130),'hands_on_head',d=-1,emo='scared',look=(-.7,0));f.on('BEN',(660,1140),d=1,emo='smile',look=(.8,0))
def crane(f):
    f.on('BAKER',(1360,1150),'shake_head',d=-1,emo='sad',look=(-.7,0));f.on('BEN',(1020,1150),d=1,emo='smile',look=(.7,-.05))
    f.put(1060,lambda c:T.van(c,1820,1080,f.k(1080)*K.PPM,sink=.3))
line(G,'c03_n2',S(RD,V(1230,870,1800),stuck,push=1.12),IN(RD,V(1190,870,1050),crane,1.2),cues=["he says"])
def nocrane(f):
    OVER(f,'BEN',620,1150,UP(lambda c,x,y,m:T.van(c,x,y,m,roll=0),.38),walk='walk',emo='happy',look=(.6,0));f.on('BAKER',(1870,1180),'surprised',d=-1,emo='shock',look=(-.7,-.6))
line(G,'c03_n3',S(RD,V(1200,760,1950),nocrane,push=1.05))
def table(f,a=0,who2='BEN',emoH='angry',emoB='smile',hx=1200,jaw=0):
    """arm wrestling: a = -1 Hank is winning .. 1 Ben has won"""
    y=1130;m=f.k(y)*K.PPM;TY=y-.89*m
    f.put(y+2,lambda c:T.armtable(c,hx,y+2,m))
    hxx,hyy=hx+a*.42*m,TY-.52*m+.36*m*abs(a)**1.5
    def arms_(c):
        for s,who in((-1,'BEN'),(1,'HANK')):
            r=f.s.rigs[who];sx=hx+s*(.72 if who=='HANK' else .62)*m;sy=y-(1.18 if who=='HANK' else 1.16)*m;ex,ey=hx+s*.34*m,TY-.05*m
            w=(.17 if who=='HANK' else .12)*m;col=K.CAST[who]['top'];stroke(c,[(sx,sy),(ex,ey),(hxx+s*.03*m,hyy)],'33283e',w+9);stroke(c,[(sx,sy),(ex,ey),(hxx+s*.03*m,hyy)],col,w)
        for who,s in(('HANK',1),('BEN',-1)):oval(c,hxx+s*.045*m,hyy,.085*m,.085*m,K.CAST[who]['skin'],5)
    f.on('BEN',(hx-.78*m,y),d=1,emo=emoB,look=(.7,-.1),reach=T.arms(1,(.10,-.50),(-.10,-.40)))
    f.on('HANK',(hx+.92*m,y),d=-1,emo=emoH,look=(-.7,.1),reach=T.arms(-1,(.10,-.50),(-.12,-.40)))
    f.put(y+3,arms_)
def hank(f):
    table(f,-.12*sin(7*f.t),emoH='smile');f.town([(560,1070),(740,1060),(1700,1060),(1880,1075)],seed=0,d=lambda i:1 if i<2 else -1,emo='smile',move=['idle','clap'])
def beat(f):
    a=smooth((f.t-.15)/.25);table(f,a,emoH='shock',emoB='happy');f.put(1134,lambda c:bang(c,1200+.42*260,1130-.95*260,90,f.t-.40))
def again(f):
    f.on('HANK',(1360,1150),'clap',d=-1,emo='happy',look=(-.7,.2));f.on('BEN',(1020,1150),d=1,emo='scared' if f.p>.45 else 'smile',look=(.7,-.4))
def flight_camera(t,_):
    u=clamp((t-.62)/1.6)
    return 1500-900*smooth(u),852-495*4*u*(1-u)*smooth(u*4)+64*smooth(u)

def fly(f):
    y=1130;k=f.k(y);m=k*K.PPM;mid=1500
    bx=mid-.73*m;hx=mid+.84*m
    snap=smooth((f.t-.46)/.24)
    u=clamp((f.t-.70)/1.52)
    f.put(1100,lambda c:T.fence(c,425,990,1100,m*.9))
    f.put(1131,lambda c:T.armtable(c,mid,y,m))
    def grip(who,x,side):
        h=K.height(who,k)
        tx=mid+m*(.04*side-.23*snap)
        ty=y-m*(1.31-.39*snap)
        return T.arms(-side,((x-tx)*side/h,(ty-y)/h),(-.14,-.41))
    f.on('HANK',(hx,y),d=-1,emo='angry' if u==0 else 'happy',
         reach=grip('HANK',hx,1),elbows={M.lead(-1)[0]:(-.25,-.46)},arms_front=True,look=(-.7,-.6*u))
    if u==0:
        f.on('BEN',(bx,y),d=1,emo='scared',look=(.7,.2),
             reach=grip('BEN',bx,-1),elbows={M.lead(1)[0]:(.23,-.48)},arms_front=True)
    elif u<1:
        def spin(c):
            c.save()
            c.translate(bx+(510-bx)*u,y-.84*m-4*u*(1-u)*480-70*u)
            c.rotate(-2*pi*u)
            pose=M._mix(M.pose('hover',0,1,'BEN'),M.pose('sit_floor',f.t,1,'BEN'),smooth((u-.80)/.20),'BEN')
            pose.update(emo='shock',no_shadow=True)
            K.draw(c,'BEN',0,.84*m,pose,f.t,k)
            c.restore()
        f.put(1132 if u<.5 else 1050,spin)
    else:
        f.on('BEN',(510,1060),'sit_floor',d=1,emo='shock',look=(.6,-.1),z=1060)
        f.put(1061,lambda c:SHOCK(c,510,1060,m*.7,f.t-2.22))
    f.put(1133,lambda c:bang(c,mid-.23*m,y-.92*m,85,f.t-.70))
line(G,'c03_n4',IN(SQ,V(1210,830,1080),hank,1.4,live=NOB),S(SQ,V(1230,840,1150),beat,shake=.4,push=1.1,live=NOB),S(SQ,V(1190,820,1080),again,push=1.12,live=NOB),S(SQ,V(1500,852,1300),fly,air=True,track=flight_camera,live=NOB),cues=["you beat him","he wants","so this time"])
def learn(f):f.on('BEN',(1200,1130),'sit_floor',d=1,emo='sad' if f.p<.5 else 'surprise',look=(.3,-.6 if f.p>.5 else .3))
def rule(f,c):
    grad(c,0,0,1920,1080,'365a52','2a4640');box(c,0,0,1920,34,'8a5636',0,0)
    u=f.u(.05,.35);v=f.u(.45,.75)
    def man(x,y,s,up,col):
        oval(c,x,y-190*s,52*s,52*s,'365a52',0);w=9
        c.new_path();c.arc(x,y-190*s,52*s,0,6.29);c.set_source_rgb(.95,.96,.9);c.set_line_width(w);c.stroke()
        stroke(c,[(x,y-138*s),(x,y-40*s)],'f2f4e6',w);stroke(c,[(x-44*s,y+50*s),(x,y-40*s),(x+44*s,y+50*s)],'f2f4e6',w)
        stroke(c,[(x-70*s,y-(240 if up else 50)*s),(x,y-116*s),(x+70*s,y-(240 if up else 50)*s)],'f2f4e6',w)
    if u>0:
        label(c,'NO WAY',420,330,120,'ffb04a',a=u) if False else label(c,'NO WAY',420,330,120,'ffb04a');man(420,820,1.25,True,0);box(c,300,470,240,46,'365a52',8,9) if False else None;box(c,290,440,260,66,'e8663f',10,8)
        stroke(c,[(720,600),(720+380*u,600)],'f2f4e6',12);poly(c,[(720+380*u,560),(720+380*u+60,600),(720+380*u,640)],'f2f4e6',0)
    if v>0:label(c,'WOW',1480,330,120,'7fd6c2');man(1480,820,1.25,False,0);box(c,1350,884,260,66,'e8663f',10,8)
line(G,'c03_n5',S(SQ,V(1200,960,1000),learn,push=1.2,live=NOB),ins(rule,pan=(0,0,1.0)),cues=["everybody works"])
def everywhere(f):
    OVER(f,'BEN',1010,1170,T.piano,walk='walk',emo='happy',look=(-.4,0))
    x,t=GX(f,'BEN',1010,1170);f.on('ROSIE',(x-430,1190),'walk',d=1,emo='neutral',look=(.7,-.4),t=f.t)
def pay(f):
    f.put(1080,lambda c:T.icevan(c,1650,1080,f.k(1080)*K.PPM,-1))
    f.on('BEN',(1300,1160),d=-1,emo='smile',look=(-.7,.2),reach=T.arms(-1,(.30,-.56),(-.12,-.36)),arms_front=True,after=held('cone','r' if M.lead(-1)[0]=='r' else 'l'))
    f.on('ROSIE',(960,1170),d=1,emo='smile',look=(.8,0))
def scoops(f,c):
    blur(c,'8fdcd0','fff0c8');n=1+min(4,int(f.p*5.2));T.icecream(c,960,950,3.4,n);arm(c,960,1380,960,1100,'ee7fb0',150);palm(c,960,980,5.6,skin='ROSIE')
    q=(f.p*5.2)%1
    if f.p*5.2<5:bang(c,960,950-3.4*(68+34*(n-1)),100,q*.6,10,'fffdf6')
line(G,'c03_n9',S(ST,V(1000,800,1600),everywhere,track=ride('BEN',1010,1170,800,'walk',1,-110)),S(ST,V(1310,900,1300),pay,push=1.22),ins(scoops,pan=(0,-30,1.08)),cues=["you pay her","one scoop"])
def writes(f):
    f.on('BEN',(980,1070),view='back',d=1,reach={'r':(.17,-.93+.012*sin(9*f.t)),'l':(-.13,-.36)});f.on('ROSIE',(1500,1110),'arms_crossed',d=-1,emo='neutral',look=(-.6,-.3))
line(G,'c03_n6',S(GA,V(900,630,1950),writes,push=1.18),S(GA,V(720,470,1150),lambda f:None,pan=(-170,-140,1.6),live=dict(n=lambda f:int(4*f.p+.6))),cues=["one line"])
def goatwell(f):
    ONE(f,'BEN',900,1150,lambda c,x,y,m:T.well(c,x,y,m),emo='happy',look=(.8,.1))
    m=f.k(1140)*K.PPM
    def hole(c):                                              # the goat climbs out of the hole the well left
        oval(c,1330,1150,.98*m,.22*m,'b8a89a',6);oval(c,1330,1150,.80*m,.16*m,'4a2a22',4)
        c.save();c.new_path();c.rectangle(1330-.8*m,1150-3*m,1.6*m,3*m);c.new_sub_path();c.save();c.translate(1330,1150);c.scale(.79*m,.155*m);c.arc(0,0,1,0,2*pi);c.restore();c.clip()
        T.goat(c,1330,1150+(.30+.03*sin(3*f.t))*m,m,-1,f.t);c.restore()
    f.put(1141,hole)
def trainpush(f):
    m=A.ppm(896)*.92;x=1830+60*f.t
    PUSH(f,'BEN',x-3.9*m-3.5*m-.40*K.height('BEN',f.k(905)),905,emo='smile',t=TFOR('BEN',60*f.t,K.height('BEN',f.k(905)))*1.0);f.town([(1560,1160),(1780,1170)],'clap',seed=0,d=-1,emo='happy',look=(-.6,-.2))
def pianos(f):OVER(f,'BEN',900,1170,T.piano,walk='jog' if False else 'walk',emo='happy',look=(.6,0),speed=1.4)
def cactus(f):
    ONE(f,'BEN',1180,1160,lambda c,x,y,m:T.bigcactus(c,x,y-.29*m,m*.95),emo='smile',look=(.4,-.4));f.town([(1650,1140),(1850,1150)],'clap',seed=5,d=-1,emo='happy',look=(-.6,-.6))
def bride(f):
    thing=CAR
    OVER(f,'BEN',480,1180,thing,walk='run',speed=.62,emo='happy',look=(.7,0))
    x,_=GX(f,'BEN',480,1180,'run',speed=.62)
    def b(c):
        kk=f.k(1180);m=kk*K.PPM;r=f.s.rigs['BEN'];Y=min(r['head'][1]-r['head'][2]*1.08,r['hands']['l'][1])-1.08*m
        r2=P.person(c,'TOWN4',x+10,Y+.10*m,f.t,1,kk,'sit_floor',emo='happy',no_shadow=True,outfit='dress',top='fffdf6',skirt='fffdf6',reach={'l':(-.26,-.80),'r':(.26,-.80+.03*sin(7*f.t))});T.crown_veil(c,r2)
    f.put(1181,b)
def tally(f):pass
line(G,'c03_n7',S(ST,V(1090,690,1950),goatwell,push=1.12),S(SN,V(1150,760,1900),trainpush,pan=(60,0,1.15),live=dict(cars=1,at=lambda f:1830+60*f.t,roll=lambda f:f.t*.8)),
     S(ST,V(1000,800,1500),pianos,track=ride('BEN',900,1170,800,'walk',1.4,60)),S(ST,V(1300,690,1900),cactus,push=1.12),
     S(ST,V(800,470,2050),bride,track=ride('BEN',480,1180,470,'run',.62,240)),
     S(GA,V(790,470,1300),tally,push=1.15,live=dict(n=lambda f:int(50+155*f.u(.05,.95)))),cues=["a train","a piano","a very","and a bride","fifty"])
def smiles(f):
    f.town([(330,1080),(560,1100),(760,1075),(1560,1090),(1780,1075),(2010,1100)],['wave','cheer','clap'],seed=0,d=lambda i:1 if i<3 else -1,emo='happy',look=lambda i:(.6 if i<3 else -.6,0))
    f.on('BEN',(1130,1180),'pull',d=1,emo='angry',look=(.5,.6),reach=T.arms(1,(.24,-.30),(.20,-.32)),arms_front=True)
    f.put(1181,lambda c:(T.suitcase(c,1290,1184,f.k(1184)*K.PPM),T.sweat(c,f.s.rigs['BEN'],f.t)))
def search(f):
    x,t=GX(f,'BEN',620,1190,'walk');f.on('BEN',(x,1190),'walk',d=1,emo='sad',look=(.5+.3*sin(3*f.t),.1),t=t)
    f.town([(420,1070),(700,1085),(980,1068),(1260,1085),(1540,1070)],['wave','clap','cheer'],seed=0,d=lambda i:1 if i<2 else -1,emo='happy',look=lambda i:(.4 if i<2 else -.4,.2))
line(G,'c03_n8',S(ST,V(820,860,1300),search,track=ride('BEN',620,1190,860,'walk',1,90)),S(ST,V(1170,870,1900),smiles,push=1.35,transition='out'),cues=["where nobody"])
# The bride rides on the roof of the carried car; he pushes the train from the track bed; every item of the list is a new place and day.
# c03_n4_04: he turns over in the air, so the arms follow the spin.
# HEAD_EDGE c03_n4_04: the camera follows Ben over the fence, Hank leaves the picture on purpose (4 frames).
WAIVE={'HEAD_EDGE':{'c03_n4_04'},'ARM_DIR':{'c03_n4_04'},'FEET_OFF_FLOOR':{'c03_n7_02','c03_n7_05'},'SLIDE_NO_STEPS':{'c03_n7_02','c03_n7_05'},'ELBOW':{'c03_n4_04'},'CUT_JUMP':{'c03_n2_02','c03_n7_05','c03_n9_02','c03_n4_04','c03_n8_02'},
 'CUT_SIDE':{'c03_n4_04','c03_n8_02'},'CUT_GONE':{'c03_n7_04','c03_n7_05','c03_n8_02'},'EDGE_CUT':{'c03_n3_01'}}
