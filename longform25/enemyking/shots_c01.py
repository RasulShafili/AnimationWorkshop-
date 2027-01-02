"""The shoelace. He comes, it goes dark, he kneels. White side LEFT, red side RIGHT, always."""
from ek_kit import *
from ek_kit import _chair,_table
import ek_people as people
import la_hands

ns=globals()
AXIS='ek_bridge_redlow+match'       # behind you, towards the red town, eye at a boy's belt
BACK='ek_bridge_whitelow+match'     # the other way, towards the white town
LOW='ek_bridge_low+match'           # plank height
MID='ek_bridge+match'
W,RD=P.WHITE,P.RED
SCARED=dict(emo='scared',mouth=.5)

def flee(f,who,x,y,d,down,move='run',speed=1.15,t0=.4,**pose):
    """runs off to the side d and comes nearer: the steps give the way"""
    k=f.k(y)
    xx,t=GX(f,who,x,y,move,d,speed,k)
    t+=t0;yy=y+down*abs(xx-x)
    f.on(who,(xx,yy),move,d,t=t,emo='scared',mouth=.55+.2*sin(9*f.t),**pose)

def fog(f,x,y,r=430):
    f.put(y-2,lambda c:halo(c,x,y-330,r,r*.86,'eef3f6',.78))
def king(f,x,y0,y1,**pose):
    """straight at us. One clock: his steps and the way he comes"""
    f.on('RUFUS',(x,mix(y0,y1,f.p)),'approach',-1,t=f.t+.1,**pose)

# ------------------------------------------------------------------ n1
def coming(f):
    king(f,1300,962,1012);fog(f,1300,mix(962,1012,f.p))
    flee(f,W[21],1060,880,-1,.25,t0=1);flee(f,W[26],1560,872,1,.25,t0=.8)
    flee(f,W[3],1130,905,-1,.30);flee(f,W[8],930,960,-1,.30)
    flee(f,W[12],1500,915,1,.30);flee(f,W[17],1640,985,1,.25)
    f.on('BEN',(985,1068),'idle',1,view='back',helmet=.1,lace='open',lean=-.03*f.u(.3,.9),head_x=.004*sin(31*f.t))
def boots(f):
    king(f,1262,976,1010)          # he stays on the red side of the line
    def dust(c):
        for i in range(4):
            u=f.t*1.9-i
            if 0<u<1:
                for d in (-1,1):halo(c,1262+(-1)**i*48+d*(28+76*u),1003-10*u,48+48*u,18+15*u,'d8c29a',.55*(1-u))
    f.put(1011,dust)
    f.on('BEN',(1069,1100),'idle',1,view='back',helmet=.1,lace='open')
def upcoat(f):
    close=f.s.shot.action.endswith('4')
    king(f,1200,1062 if close else 1040,1072 if close else 1062,look=(0,.5),emo='angry')
    for i,(x,y) in enumerate([(850,985),(1000,960),(1430,965),(1590,990)]):
        f.on(RD[(4,14,19,24)[i]],(x,y),'idle',1 if x<1200 else -1,t=f.t+i,emo='focused')
def runpast(f):
    f.on('BEN',(960,1092),'idle',1,emo='scared',helmet=.14,lace='open',look=(.8,-.35),head_x=.005*sin(33*f.t))
    for i,(who,x,y) in enumerate([(4,1260,1010),(9,1490,1040),(14,1700,1000),(20,1380,1178),(25,1830,1190),(7,2010,1035),(2,2230,1010),(21,2420,1045),(10,2580,1185)]):
        flee(f,W[who],x,y,-1,0,speed=1.25+.06*(i%3),t0=.3*i)
def smallest(f):
    for i,(x,y,w) in enumerate([(935,1046,5),(1078,1030,11),(1338,1032,16),(1490,1048,22)]):
        d=1 if x<1200 else -1
        f.on(W[w],(x,y),'idle',d,t=f.t+.6*i,emo='scared',look=(.5*d,.15+.55*f.u(.45,.75)),
             lean=.05*d+.012*sin(5*f.t+i),face_roll=.10*d*f.u(.45,.75))
    f.on('BEN',(1205,1112),'idle',1,helmet=.16,lace='open',emo='scared',face_yaw=0,
         look=(.25*sin(2.2*f.t),-.15),head_x=.005*sin(30*f.t),mouth=.18)
line(ns,'c01_n1',
     S(AXIS,V(1190,705,1400),coming,tilt=-14,push=1.09,shake=.7,live=dict(crowd='red',mood='shout',mist=.5)),
     S(AXIS,V(1193,984,446),boots,shake=.5,pan=(0,0,1.02),live=dict(crowd='red')),
     S(LOW,V(1200,850,800),upcoat,tilt=-340,live=dict(crowd='red',mist=.5)),
     S(LOW,V(1200,362,560),upcoat,pan=(0,0,1.03),live=dict(crowd='red',mist=.5)),
     S(MID,V(1560,890,1000),runpast,whip=V(1030,880,860),live=dict(mood='worried')),
     S(LOW,V(1205,812,1180),smallest,pan=(0,-150,.77),live=dict(crowd='white',mist=.4)),
     cues=['at',"he's",'an iron','and grown',"and you're"])

# ------------------------------------------------------------------ n2
def wantrun(f):
    a=f.u(.25,.55)
    d=1 if a<.5 else -1
    o=dict(lean=-.16*a,emo='scared',mouth=.3,helmet=.16+.1*abs(sin(14*f.t))*a,lace='open')
    if a>.5:o.update(motion_yaw=-.8,face_yaw=-.62,look=(-.9,0),reach={'l':(-.20,-.50),'r':(.17,-.42)},
                     ankles={'l':(-.17,-.10),'r':(.11,-.0385)})
    f.on('BEN',(1010,1105),'idle',d,**o)
    flee(f,W[5],860,1052,-1,0,speed=1.1);flee(f,W[11],1010,1036,-1,0,speed=1.2,t0=.7)      # the two who hid behind you
    f.put(1100,lambda c:halo(c,1560-260*f.p,1120,520,60,'2a2035',.5))      # his shadow is already there
def headat(y,w,up=0,stage=LOW,x=1200,who='BEN',**kw):
    k=SL.ppm(stage,y)/K.PPM;r=rig_of(who,1000,1,1);q=K.height(who,k)/r['h']
    return V(x,y+(r['head'][1]-1000)*q-up,w)
def drop(f):
    big=ramp(f.word('too'),0,.5);s=f.word('slipped')
    h=.12+.16*big+.05*sin(11*f.t)*big
    if s>0:h=min(1,h+1.1*(s/.42)**2);h-=.13*abs(sin(13*(s-.38)))*max(0,1-(s-.38)/.5) if s>.38 else 0
    f.on('BEN',(1200,1100),'idle',1,helmet=max(0,h),lace='open',emo='scared',face_yaw=.12,
         look=(.2,-.9*big),mouth=.12+.5*ramp(s,.3,.45)*(1-ramp(s,1,1.4)),root_y=.018*max(0,1-abs(s-.42)/.14),face_roll=.05*sin(9*f.t)*big)
    f.put(1400,lambda c:bang(c,1200,640,190,s-.42,9))
def dark(f,c,go=True):
    """what you see under the rim: two strips of light"""
    rect(c,-500,-400,3000,1900,'09070f')
    q=f.u(0,.92) if go else 1
    step=abs(sin(f.p*3*pi))*(1-f.u(.85,1)) if go else 0
    knee=0 if go else ramp(f.p,.62,.92)
    for x,d in ((535,1),(1385,-1)):
        c.save();c.translate(x,600+(9*sin(f.t*6) if go else 3*sin(f.t*2)));c.rotate(.05*d)
        c.rectangle(-360,-118,720,236);c.clip();c.rotate(-.05*d);c.translate(-x,-600)
        grad(c,-200,400,2400,420,'d9c7a2','a98f68')
        for j in range(9):stroke(c,[(-100,430+j*j*7),(2100,430+j*j*7)],'6d5540',4,.7)
        z=.42+.66*q
        for i,s in enumerate((-1,1)):
            lift=(step*46 if (int(f.p*3)%2==i) else 0)*z
            X=960+s*400*z;Y=520+160*q-lift
            box(c,X-112*z,Y-760*z,224*z,800*z,'3c3746',40*z,7)
            box(c,X-142*z,Y-250*z,284*z,250*z,'6b4030',34*z,9)
            box(c,X-156*z,Y-262*z,312*z,62*z,'82513b',22*z,7)
            box(c,X-178*z,Y-62*z,356*z,92*z,'55352d',42*z,9)
            stroke(c,[(X-150*z,Y-14*z),(X+150*z,Y-14*z)],'a98a74',5)
        hem=Y-330*z+knee*330
        box(c,960-800*z,-700,1600*z,700+hem,'a3232a',30,10)
        stroke(c,[(960-790*z,hem-34*z),(960+790*z,hem-34*z)],'d8623c',10*z)
        c.restore()
    for x in (535,1385):halo(c,x,600,430,170,'f6e6bd',.07)
def tower(f):
    f.on('BEN',(1040,1112),'idle',1,helmet=1,lace='open',emo='scared',head_x=.006*sin(36*f.t),lean=-.05*f.u(),
         mouth=.1,reach={'l':(-.14,-.40),'r':(.14,-.40)})
    a=f.u(0,.5)
    f.on('RUFUS',(1700-175*a,1122),'walk' if a<.97 else 'idle',-1,t=TFOR('RUFUS',175*a,K.height('RUFUS',f.k(1122)),-1),
         motion_yaw=-.5,face_yaw=-.42,look=(-.45,.72),emo='angry',reach={'l':(-.17,-.42),'r':(.17,-.42)})
line(ns,'c01_n2',
     S(LOW,V(1060,735,1200),wantrun,live=dict(crowd='white',mood='worried')),
     S(LOW,headat(1100,620,10),drop,push=1.10,shake=.56,live=dict(crowd='white',mist=.5)),
     ins(lambda f,c:dark(f,c),push=1.03),
     S(LOW,V(1090,775,1140),tower,pan=(170,-225,.53),live=dict(mood='frozen')),
     cues=['but','so you','and you'])

# ------------------------------------------------------------------ n3
def helmetup(f):
    a=.62*ramp(f.p,.16,.42)+.38*ramp(f.p,.55,.76);h=1-.94*a
    grip=-.735-.115*a
    f.on('BEN',(1200,1100),'idle',1,helmet=h,lace='open',emo='scared' if f.p<.8 else 'shock',face_yaw=.1+.12*f.u(.7,.95),
         look=(.45*f.u(.62,.9),.15+.7*f.u(.68,.92)),mouth=.05+.3*f.u(.78,.95),face_roll=-.07*ramp(f.p,.2,.4)*(1-ramp(f.p,.55,.7)),
         reach={'l':(-.20,grip-.01),'r':(.20,grip+.014)},motion_yaw=0,arms_front=True)
SM=dict(helmet=.06,lace=False)
def shoe(stage=LOW,tie=(.08,.9),view=None,BIG=None,SMALL=None,**kw):
    BIG={'emo':'sad',**(BIG or {})}          # from near he is not angry at all
    g=SHOE(stage=stage,tie=tie,x=1200,y=1112 if 'low' in stage else 1100,SMALL={**SM,**(SMALL or {})},BIG=BIG,**kw)
    if view:g.view=view
    return g
STARE=dict(emo='shock',mouth=.3)
still=dict(mood='frozen')
line(ns,'c01_n3',
     ins(lambda f,c:dark(f,c,False)),
     S(LOW,headat(1100,700,10),helmetup,live=dict(mood='frozen',crowd='white')),
     shoe(tie=lambda f:.03,view=V(1085,620,560),pan=(200,175,.42),SMALL=STARE,live=still),
     shoe(tie=lambda f:.04+.22*f.p,view=V(1285,668,920),pan=(0,0,1.08),SMALL=STARE,live=still),
     shoe(tie=(.0,.72),SMALL=dict(emo='surprise',mouth=.12),live=still),
     cues=['you push','and the','right','he\'s'])

# ------------------------------------------------------------------ k1, n4
def quiet(f):
    shoe(tie=lambda f:1,SMALL=dict(emo='surprise',mouth=.08),
         BIG=dict(face_roll=.52,look=(-.72,-.18),emo='sad',mouth=f.face('RUFUS','RUFUS').get('mouth',0))).paint(f)
BUBBLE_AT.update(c01_k1=(545,905,88),c01_o1=(1260,690,60),c01_b1=(770,840,74))
line(ns,'c01_k1',S(LOW,V(1350,690,780),quiet,pan=(0,0,1.0),live=dict(mood='frozen',crowd='white')))

def rise(f):
    a=f.u(.06,.86);d=-1
    lg=K.CAST['RUFUS']['body']['leg_len_ratio']
    k=f.k(1112);h=K.height('RUFUS',k)
    f.on('RUFUS',(1200+.486*h,1112),'idle',d,z=1113,root_y=(lg-.158)*(1-a),lean=.73*d*(1-a)**1.3,face_roll=-.2*d*(1-a),
         motion_yaw=mix(.88,.5,a)*d,face_yaw=.5*d,look=(.45*d,.75),emo='sad',arms_front=a<.5,
         reach={'l':(mix(.44,.21,a)*d,mix(-.10,-.42,a)),'r':(mix(.36,-.17,a)*d,mix(-.12,-.42,a))},
         ankles={'l':(mix(-.22,.05,a)*d,-.0385),'r':(mix(.14,-.07,a)*d,-.0385)},
         **(dict(knees={'l':(mix(-.025,.055,a)*d,mix(-.043,-.20,a)),'r':(mix(.19,-.06,a)*d,-.205)}) if a<.95 else {}))
    f.on('BEN',(1120,1112),'idle',1,helmet=.06,lace='clover',emo='surprise',mouth=.12,face_yaw=.35,
         look=(.55,mix(.1,-.95,a)),face_roll=-.16*a)
def leaves(f):
    y=mix(985,850,f.p)
    fog(f,1290,y)
    f.on('RUFUS',(1290,y),'approach',1,view='back',t=f.t)
    f.on('BEN',(985,1068),'idle',1,view='back',helmet=.06,lace='clover',face_roll=.05*f.u())
line(ns,'c01_n4',
     S(LOW,V(1290,800,980),rise,tilt=-250,live=dict(mood='frozen',crowd='white')),
     S(AXIS,V(1190,742,1180),leaves,pan=(0,-10,1.10),live=dict(crowd='red',mood='frozen',mist=.45)),
     cues=['and he'])

# ------------------------------------------------------------------ n5
FREEZE=[(W[2],380,1016),(W[6],580,1040),(W[13],770,1012),(W[19],980,1040),(RD[2],1390,1038),(RD[7],1580,1012),(RD[12],1780,1040),(RD[18],1980,1016)]
def frozen(f):
    for i,(who,x,y) in enumerate(FREEZE):
        d=1 if x<1200 else -1
        f.on(who,(x,y),'frozen' if i%3!=1 else 'idle',d,t=.2*i,emo='shock',mouth=.9-.3*(i%2),look=(.6*d,-.1+.3*(i%2)),face_yaw=.35*d)
    x=560+900*f.p
    f.put(1168,lambda c:T.sausage(c,x,1046-8*abs(sin(7*f.p)),560,1,(x-560)/62))
def riverview(f):
    def duck(c):
        x,y=980+190*f.p,842+2*sin(4*f.t)
        for i in range(3):stroke(c,[(x-40-34*i,y+9+3*i),(x-8-20*i,y+5+2*i)],'dcebea',3,.6-.15*i)
        oval(c,x,y,24,11,'fbf6e8',2.4);poly(c,[(x-20,y-3),(x-35,y-13),(x-16,y-9)],'fbf6e8',2.4)
        stroke(c,[(x+15,y-4),(x+19,y-16)],'fbf6e8',9);oval(c,x+20,y-19,8,7.5,'fbf6e8',2.2)
        poly(c,[(x+27,y-20),(x+39,y-16),(x+27,y-14)],'f0a03a',1.8);oval(c,x+22,y-20,1.5,1.7,'2a2035',0)
        rect(c,x-30,y+8,60,7,'6f9fb0',.75)
    f.put(900,duck)
def never(f):
    f.on('BERTRAM',**A.KING)
    y=A.KING['at'][1];a=f.u(.2,.55)
    f.on(W[3],(1042,y+44),'idle',-1,k=A.KING['k']*1.03,helmet=False,lean=-.62*a,motion_yaw=-.7,face_yaw=-.5,look=(-.3,.9),
         reach={'l':(-.30,-.43+.10*a),'r':(-.19,-.42+.10*a)},arms_front=True,emo='focused')
def board(c,n,top,low,draw):
    grad(c,-500,-400,3000,1900,'a9c6dc','dbe6e6')
    oval(c,300,780,900,170,'8fae9c',0);oval(c,1700,800,1000,190,'9a7f74',0)
    rect(c,-500,800,3000,800,'7fa9a6')
    for i in range(16):stroke(c,[((i*337)%2100-100,830+i*19),((i*337)%2100+40+i*9,830+i*19)],'c9dfda',4,.6)
    for x in (430,1490):box(c,x-34,120,68,1300,'70462f',12,8)
    box(c,250,150,1420,690,'c98a50',26,12)
    for j in range(1,5):stroke(c,[(262,150+j*138),(1658,150+j*138)],'8a5735',6,.55)
    for x in (300,1620):
        for y in (196,792):oval(c,x,y,13,13,'6a4636',4)
    label(c,n,960,262,92,'7c1f22');label(c,top,960,372,78,'3a2530')
    draw(c)
    if low:label(c,low,960,800,62,'3a2530')
def rule1(f,c):
    def pic(c):
        box(c,560,668,800,44,'8a5735',8,7)
        u=f.u(.15,.6)
        T.crown(c,960,560-38*sin(pi*u),860,1,.0+.16*sin(3*pi*u)*(1-u))
        for d in (-1,1):
            X=960+d*330
            stroke(c,[(X,500),(X,640)],'b3262e',18);poly(c,[(X-34,610),(X+34,610),(X,662)],'b3262e',0)
        a=max(.001,f.u(.45,.7))
        c.save();c.translate(960,590);c.scale(a,a)
        stroke(c,[(-215,-125),(215,125)],'c9292f',34);stroke(c,[(-215,125),(215,-125)],'c9292f',34);c.restore()
    board(c,'RULE 1','A KING NEVER BENDS DOWN','',pic)
line(ns,'c01_n5',
     S(LOW,V(800,738,1300),frozen,pan=(620,0,1.0),live=dict(mood='frozen')),
     S('ek_bridge_side+match',V(1080,742,760),riverview,pan=(70,0,1.03),live=dict(mood='frozen')),
     S('ek_bridge_whiteend+match',V(950,500,450),never,tilt=-16,push=1.10,live=dict(mood='idle')),
     ins(rule1,push=1.08),
     ins(lambda f,c:T.ins_crown_rule(c,f.p,f.t),push=1.10),
     cues=['hear','because',"it's the",'if his'])

# ------------------------------------------------------------------ n6, o1, b1
def bite(f):
    for i,(who,x,y) in enumerate([(RD[1],1010,1085),(RD[9],1230,1110),(RD[15],1455,1085)]):
        d=1 if x<1230 else -1
        def hat(c,r,i=i):
            X=(r['hands']['l'][0]+r['hands']['r'][0])/2;Y=(r['hands']['l'][1]+r['hands']['r'][1])/2
            with people.at(c,X,Y+.085*r['h'],.088*r['h'],.06*sin(17*f.t+i)):people.helmet(c,0,dark=True)
            for hand in 'lr':la_hands.grasp(c,r['who'],r,hand)
        f.on(who,(x,y),'idle',d,t=f.t+i,helmet=False,emo='scared',look=(.2*d,-.2),face_yaw=.05*d,lean=.02*sin(15*f.t+i),
             reach={'l':(-.115,-.66),'r':(.115,-.66)},motion_yaw=0,arms_front=True,after=hat)
def lowcrown():
    """The crouch again, a little deeper: a ruler between the front point of his crown and the plank."""
    g=shoe(tie=lambda f:1,SMALL=dict(emo='surprise',mouth=.2,look=(.5,.9)),BIG=dict(lean=-.98,face_roll=.42,emo='sad',root_y=K.CAST['RUFUS']['body']['leg_len_ratio']-.13),live=still)
    base=g.paint
    def paint(f):
        base(f)
        def ruler(c):
            x,y,r=f.s.rigs['RUFUS']['head'];X=x-1.55*r;top=y-.35*r;low=1106
            a=f.u(.05,.34);Y=mix(low,top,a)
            box(c,X-23,Y,46,low-Y,'f8ca78',5,4)
            n=int((low-Y)/17)
            for i in range(1,n):stroke(c,[(X-20,low-17*i),(X-20+(24 if i%5 else 38),low-17*i)],'513849',3)
            if a>.95:
                for d,yy in ((1,top),(-1,low)):stroke(c,[(X-62,yy),(X+62,yy)],'fff6dc',7)
        f.put(1400,ruler)
    g.paint=paint;g.view=V(1235,768,1340);g.push=1.06
    return g
def myshoe(f):
    f.on('BEN',(1200,1150),'idle',1,helmet=.06,lace='clover',foot_roll={'r':-.16*abs(sin(5*f.t))*(f.p>.3),'l':0})
line(ns,'c01_n6',
     lowcrown(),
     S(LOW,V(1230,660,1060),bite,push=1.08,live=dict(crowd='red',mood='worried')),
     S(LOW,V(1258,1092,300),myshoe,push=1.12,live=dict(crowd=False)),
     cues=['he nearly','for a'])

def friends(f):
    bo=f.id=='c01_o1'
    f.on('BEN',(1045,1108),'idle',1,helmet=.06,lace='clover',emo='surprise' if bo else 'smile',
         face_yaw=.42 if bo else .2,look=(.75,-.2) if bo else (.25,.95),face_roll=0 if bo else .10*f.u(0,.3))
    f.on('BO',(1400,1100),'idle',-1,face_yaw=-.45,look=(-.75,.15 if bo else .8*f.u(.5,.8)),emo='surprise')
line(ns,'c01_o1',S(LOW,V(1270,645,1060),friends,pan=(14,0,1.0),live=dict(crowd='white',mist=.4)))
line(ns,'c01_b1',S(LOW,V(1190,640,1060),friends,pan=(0,0,1.04),live=dict(crowd='white',mist=.4)))

# ------------------------------------------------------------------ n7
def almost(f):
    f.on('BEN',(1200,1100),'idle',1,helmet=.06,lace='clover',emo='scared',face_yaw=.25,look=(.85,-.1+.45*f.u(.2,.6)),mouth=.1)
    a=f.u(.06,.5)-f.u(.8,1)
    f.on('RUFUS',(1590,1101),'idle',-1,emo='sad',motion_yaw=-.5,face_yaw=-.5,look=(-.6,.6),arms_front=True,
         reach={'l':(mix(-.17,-.285,a),mix(-.42,-.40,a)+.004*sin(13*f.t)*a),'r':(.16,-.42)})
def rule2(f,c):
    def pic(c):
        u=f.u(.2,.75)
        for X,col,z in ((640,'fff0d2',1),(1280,'b3262e',ramp(u,.5,1))):
            if z<=0:continue
            c.save();c.translate(X,590);c.scale(z,z)
            poly(c,[(-70,-130),(70,-130),(150,-70),(122,20),(92,0),(104,140),(-104,140),(-92,0),(-122,20),(-150,-70)],col,9)
            stroke(c,[(0,-120),(0,136)],'51394a',5)
            for j in range(3):oval(c,-22,-60+j*66,9,9,'efaf42',3)
            c.restore()
        X=mix(800,1040,u)
        stroke(c,[(800,590),(X,590)],'7c1f22',26);poly(c,[(X,540),(X+84,590),(X,640)],'7c1f22',0)
    board(c,'RULE 2','TAGGED = NEW COAT','',pic)
def tagged(f):
    u=f.p;hit=f.u(.12,.34);red=u>.5
    x=1475
    f.on(RD[9],(x,1065),'idle',-1,t=f.t,emo='focused',motion_yaw=-.6,face_yaw=-.5,look=(-.7,-.1),
         reach={'l':(mix(-.20,-.40,hit)+.17*f.u(.66,.86),mix(-.42,-.775,hit)+.32*f.u(.66,.86)),'r':(.13,-.42)},arms_front=True)
    # The red runs down the coat from the shoulder in eight frames, the helmet hops off at the touch.
    since=f.t-.34*f.s.length;wipe=ramp(since,.04,.32);who=W[16]
    look=dict(emo='sad' if red else 'shock' if hit>.6 else 'neutral',face_yaw=.3,look=(.4,.75 if red else -.1),mouth=0 if red else .6*hit)
    def over(c,r):
        x0,y0,rad=r['head']
        if wipe>0:
            c.save();c.rectangle(x0-500,y0-500,1000,500+rad+wipe*.75*r['h']);c.clip()
            P.person(c,who,1130,1060,f.t,1,f.k(1060),'idle',helmet=False,top='b3262e',**look);c.restore()
        if since>0:
            q=since/.45
            if q<1.6:
                with T.at(c,x0-150*q,y0-.1*rad-330*q+70*q*q,rad,-1.1*q):people.helmet(c,0)
    f.on(who,(1130,1060),'idle',1,helmet=since<=0,after=over,**look)
    def hitmark(c):
        x1,y1=f.s.rigs[RD[9]]['hands']['l'][:2];bang(c,x1,y1,62,since,9)
    f.put(1400,hitmark)
def crossing(f):
    f.on(W[9],(800,1070),'idle',1,helmet=False,emo='sad',face_yaw=.5,look=(.8,-.1))
    f.on(W[5],(985,1108),'idle',1,helmet=False,emo='sad',face_yaw=.5,look=(.8,-.1),reach={'r':(.24,-.70+.03*sin(6*f.t)),'l':(-.13,-.42)})
    back=f.u(.45,.66)
    f.on(RD[9],(1475,1065),'idle',-1,t=f.t,emo='focused',face_yaw=-.5+.9*f.u(.2,.5),look=(-.6+1.2*f.u(.2,.5),-.1))
    f.walk(W[16],1290,2600,1090,'walk',1,.62,helmet=False,top='b3262e',emo='sad',face_yaw=.6-1.25*back,look=(.5-1.3*back,.1))
def table(f,c):
    grad(c,-500,-400,3000,1900,'6f6f86','b79a86')
    box(c,620,90,680,430,'f3e7cf',14,14);grad(c,648,118,624,374,'93a9c4','d4cdc6')
    c.save();c.rectangle(648,118,624,374);c.clip()
    oval(c,1000,520,520,170,'6c8b82',0)
    for i in range(5):
        x=690+i*128;box(c,x,352-18*(i%2),92,130,'a8333a',4,5);poly(c,[(x-14,354-18*(i%2)),(x+46,296-18*(i%2)),(x+106,354-18*(i%2))],'5b2530',5)
        rect(c,x+30,400,28,30,'ffd877')
    c.restore();stroke(c,[(960,118),(960,492)],'f3e7cf',14)
    rect(c,-500,905,3000,600,'7b4f3d');stroke(c,[(-500,905),(2500,905)],'4d3038',8)
    # Stove with a kettle, shelf with jars: a kitchen, and one place too many.
    box(c,1420,560,420,350,'4a4150',18,8);box(c,1396,532,468,46,'655a68',12,7)
    box(c,1478,640,210,170,'2f2835',16,6);halo(c,1583,740,120,80,'ff9a3c',.55+.08*sin(7*f.t));box(c,1740,300 if False else -300,70,834,'4a4150',8,7)
    oval(c,1530,492,70,52,'a8553c',6);box(c,1510,426,40,20,'a8553c',8,5);stroke(c,[(1590,486),(1640,452)],'a8553c',17)
    for i in range(3):
        q=(f.t*.45+i/3)%1;halo(c,1652+22*sin(3*q+i),440-150*q,34+46*q,30+36*q,'f6efe6',.5*(1-q))
    box(c,1366,214,330,26,'8a5a42',5,6)
    for i,col in enumerate(('c98a50','8fae9c','b3484a','e0c27a')):box(c,1386+i*76,214-74-8*(i%2),54,74+8*(i%2),col,10,5)
    stroke(c,[(330,-400),(330,150)],'3c3040',9);poly(c,[(250,205),(292,140),(368,140),(410,205)],'e0a24a',7);halo(c,330,330,620,420,'ffd996',.34)
    m=560;y=1205
    for x in (400,1500):_chair(c,x,y,m,.40*m)
    who=W[9];k=m/K.PPM
    f.s.rigs[who]=P.person(c,who,400,y,f.t,1,k,'sofa',helmet=False,emo='sad',face_yaw=.5,look=(.85,.1),mouth=0)
    _table(c,960,y-.62*m,m)
    T.plate(c,620,y-.57*m,m);T.plate(c,1270,y-.57*m,m)
    T.helmet(c,1560,y-.74*m,m*.8,1,.05)
line(ns,'c01_n7',
     S(LOW,V(1390,478,1450),almost,push=1.10,live=dict(crowd='white',mist=.4)),
     ins(rule2,push=1.08),
     S(LOW,V(1290,660,1260),tagged,push=1.08,live=dict(mist=.4)),
     S(LOW,V(1190,690,1400),crossing,pan=(210,0,1.0),live=dict(crowd='red',mood='idle')),
     ins(table,pan=(30,0,.90)),
     cues=["that's",'if they','and you',"nobody's"])

# ------------------------------------------------------------------ n8
def feared(f):
    f.on('BEN',(1010,872),'idle',1,helmet=.06,lace='clover',emo='surprise')
    f.on('RUFUS',(1270,mix(945,1003,f.p)),'approach',-1,t=f.t,emo='sad',look=(-.25*f.u(.4,.7),.5))
def ends(f):
    def go(c):
        a=6*sin(37*f.t)
        T.string_line(c,[(1077,760),(1212,760+a),(1348,760)],[.25,.5,.75],9)
    f.put(1300,go)
def wonder(f):
    f.on('BEN',(1200,1100),'idle',1,helmet=.08,lace='clover',emo='neutral' if f.p<.55 else 'focused',face_yaw=.34*(1-f.u(.4,.7)),
         look=(.6*(1-f.u(.4,.7)),-.1),mouth=0,face_roll=.05*f.u(.3,.8))
def hang(f,c):
    grad(c,-500,-400,3000,1900,'2f555c','5d8583')
    for i in range(60):
        x=(i*397+f.t*(260+i*5))%2600-300;y=(i*151)%1120;stroke(c,[(x,y),(x+60+i%5*26,y)],'d3d2b8' if i%3 else '274a52',4+i%4,.5)
    s=9*sin(41*f.t)*(1-.4*f.p)
    T.string_line(c,[(-200,500-30),(960,560+s),(2120,500-30)],[.12,.30,.70,.88],26)
    T.knot(c,960,560+s,620+50*f.u(),1)
    for i in range(7):
        u=(f.t*1.3+i*.37)%1;x=(960+(i-3)*95);c.save();oval(c,x,640+s+u*u*420,9,15,'e9f3f0',0,.85*(1-u));c.restore()
def laced(g,b,way):
    """The chapter lace on the SCREEN (the kit draws it in camera coordinates, a strip of the picture stays uncovered)."""
    base=g.paint;g.transition=False
    def paint(f):
        base(f);q=f.t/.55 if way=='in' else (f.t-f.s.length)/.55
        if abs(q)<1:TOP.append(lambda c:bridge(c,b,q))
    g.paint=paint
    return g

line(ns,'c01_n8',
     S(BACK,V(1170,692,1400),feared,push=1.08,live=dict(mood='frozen',crowd='white',mist=.35)),
     S(LOW,headat(1100,660,10),wonder,pan=(0,0,1.12),live=dict(crowd='white',mist=.4)),
     S('ek_bridge_side+storm+match',V(1120,690,1180),lambda f:None,push=1.10,shake=.45,live=dict(light='storm',crowd=False,broken=lambda f:.12+.85*f.p)),
     S('ek_bridge_above+storm',V(740,760,900),ends,pan=(880,0,.95),live=dict(light='storm',chain=True,gap=(1020,1380))),
     laced(ins(hang,push=1.16),1,'out'),
     cues=['by the','there','and two','hanging'])

# He walks straight at the lens: his way is depth (y and size), so there is no sideways travel to measure.
head_on={'c01_n1_a1','c01_n1_a2','c01_n1_a3','c01_n1_a4','c01_n8_a1','c01_n4_a2'}
# Heads outside the frame on purpose: the tilt climbs from the boots to the crown, both pull-outs start close on you
# and find him, the whip runs over you, he rises out of the picture, boots and shoe shots show only feet.
heads={'c01_n1_a5','c01_n1_a2','c01_n1_a3','c01_n2_a4','c01_n3_a3','c01_n4_a1','c01_n6_a3'}
NEW_TIME={'c01_n7_01'}          # not now: what he could have done at the line, Bo is not in it
WAIVE={'CUT_GONE':{'c01_n7_01'},'WALK_IN_PLACE':head_on,'HEAD_EDGE':heads|{'c01_n1_a4'},'EDGE_CUT':heads|{'c01_n3_a4','c01_k1_a1'},      # close on two faces
       'FEET_OFF_FLOOR':{'c01_n5_a3'}}                # he stands on his stand, .9 m above the planks
