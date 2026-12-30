"""One itching nose, one balloon, one small boy on a roof."""
from we_kit import *
from la_hands import grasp,ball
G=globals()
BR='we_bridge:day+gold'
ROOF='we_roof:dusk'
SQ='we_square:day+festival'
HX,HY=1200,907
def low():return {'l':(-.14,-.36),'r':(.14,-.36)}
def keep(f,n,r):f.s.rigs[n]=r;return r
def team(f,x=2130,n=7,**kw):
    """the red side of the rope: hands on it, eyes shut"""
    return T.row(f.s.c,P.FIFTY[:n],HX+315*.9,HY,f.t,-1,.90,0,end=HX,blink=1,**kw)

# ---- the rope
def referee(f):
    u=f.u(.10,.45)
    f.on('TOWN9',(1200,930),k=.90,d=1,emo='happy',look=(.35,.75),face_yaw=.25,mouth=.3+.3*abs(sin(8*f.t)),reach={'r':(.24,-.60+.28*u),'l':(-.15,-.42)})
    f.on('BEN',(720,930),k=.90,emo='scared',look=(.5,.8),mouth=0,reach=low())
    f.town([(1640+i*150,925-14*(i%2)) for i in range(4)],who=P.FIFTY,d=-1,emo='confident',look=(-.7,.1),k=.9,reach=low())
def lift(f):
    """The end of the rope alone is already heavy."""
    u=f.u(.12,.72);k=1
    x,y=860,930;H=K.height('BEN',k)
    h=.075+.36*u+.006*sin(29*f.t)
    def rope_(c,r):
        a,b=[r['hands'][l][:2] for l in M.lead(1)]
        pts=[(b[0]-50,b[1]+26),b,a]
        for i in range(1,15):
            q=i/14;X=a[0]+640*q;pts.append((X,a[1]+(y-14-a[1])*min(1,q*2.1)**.7))
        T.rope(c,pts,18)
        for l in 'lr':grasp(c,'BEN',r,l)
    f.on('BEN',(x,y),k=k,emo='focused',look=(.5,.55-.5*u),face_yaw=.45,lean=.34*(1-u)-.03,root_y=.10*(1-u),motion_yaw=.7,arms_front=True,after=rope_,
         reach=T.arms(1,(.27-.05*u,-h),(.14-.03*u,-h-.012)))
    def sweatd(c):
        r=f.s.rigs.get('BEN')
        if not r:return
        X,Y,R=r['head'][:3]
        for i in range(3):
            q=(f.t*1.1+i*.33)%1;oval(c,X-(.95+.45*q)*R,Y-.5*R+.9*R*q*q,.07*R,.10*R,'a5e6fb',2,1-q)
    f.put(931,sweatd)
def eyes(f):
    def draw(c):
        r=T.row(c,P.FIFTY[:5],1100,945,f.t,-1,1.05,0,end=780,blink=1,emo='focused',spacing=214)
        for n,q in zip(P.FIFTY,r):keep(f,n,q)
    f.put(945,draw)
def heave(f):
    pass
line(G,'c04_n1',ROPE(transition='in',push=1.10),
     S(BR,V(1160,760,1500),referee,pan=(40,240,1.10)),
     S(BR,V(945,705,1080),lift,push=1.10),
     S(BR,V(1200,680,1020),eyes,pan=(130,0,1.06)),
     ROPE(push=1.16,shake=.30),cues=['the first','you pick','on the other','and pull'])

# ---- the nose
def itch(f):
    def draw(c):
        keep(f,'BEN',T.nose(c,1010,930,f.t,1,1,0,face_roll=.05*sin(17*f.t)*f.u(.3,.5),look=(.25,.75),emo='surprise',blink=.35*max(0,sin(13*f.t))*f.u(.4,.6)))
        X,Y,R=f.s.rigs['BEN']['head'][:3]
        q=f.u(0,.55);x,y=X+1.9*R-1.32*R*q+8*sin(9*f.t),Y-1.35*R+1.72*R*q
        for i in range(7):stroke(c,[(x,y),(x+17*cos(i*.55-2.9),y+17*sin(i*.55-2.9))],'fffdf2',3)
        stroke(c,[(x,y),(x+3,y+16)],'a9793f',4)
    f.put(930,draw)
def release(f):
    f.put(930,lambda c:keep(f,'BEN',T.nose(c,820,930,f.t,1,1,f.u(.12,.62))))
    u=f.u(.30,.95)
    def red(c):
        x=1560+260*u*u
        for i,n in reversed(list(enumerate(P.FIFTY[:5]))):
            keep(f,n,P.person(c,n,x+165*i,925,f.t+.2*i,-1,.9,'idle',emo='surprise' if u>.25 else 'focused',blink=0 if u>.25 else 1,mouth=.8*u,lean=.62*u+.06,motion_yaw=-1.0,_mq_air=True,
                 reach=T.arms(-1,(.22-.12*u,-.56-.18*u),(.10-.3*u,-.55-.16*u))))
    f.put(925,red)
line(G,'c04_n2',S(BR,V(1035,640,560),itch,push=1.16),
     S(BR,V(860,740,1000),release,whip=V(1650,740,1250)),cues=['so you'])
def splash(f):
    f.on('BEN',(520,930),k=.9,emo='surprise',look=(.8,.4),mouth=.5,face_yaw=.5,reach={'r':(.12,-.80),'l':(-.15,-.36)},arms_front=True)
    f.put(1200,lambda c:T.falling(c,1640,1230,f.u(0,.80),.62,1,50) and None)
line(G,'c04_n3',S(BR,V(1190,800,2100),splash,push=1.04,shake=.45,live=dict(splash=lambda f:f.u(.45,1)*.9)))

# ---- forty years
def ledger(f):
    def book(c,r):
        x=(r['hands']['l'][0]+r['hands']['r'][0])/2;y=(r['hands']['l'][1]+r['hands']['r'][1])/2-26
        box(c,x-92,y-62,184,122,'8d3f3a',10,5);box(c,x-82,y-54,80,106,'fff6e0',4,3);box(c,x+2,y-54,80,106,'fff6e0',4,3)
        for i in range(5):stroke(c,[(x-72,y-38+18*i),(x-14,y-38+18*i)],'d2372f',4)
        for i in range(4):stroke(c,[(x+12,y-38+18*i),(x+70,y-38+18*i)],'d2372f',4)
        label(c,'WON',x+42,y+44,26,'2f8f7a')
        for h in 'lr':grasp(c,'TOWN16',r,h)
        X,Y,R=r['head'][:3]
        for d in (-1,1):
            for i in range(3):
                q=(f.t*.8+i/3+.17*d)%1;oval(c,X+d*(.42+.1*q)*R,Y+.18*R+1.25*R*q,.06*R,.10*R,'a5e6fb',2,1-q**3)
    f.on('TOWN16',(1080,930),k=1,emo='cry',look=(0,.5),arms_front=True,after=book,root_y=-.010*abs(sin(9*f.t)),reach={'l':(-.13,-.47),'r':(.13,-.47)})
    f.town([(800,920),(1360,925),(1560,905)],seed=2,move=['cheer','cheer','clap'],emo=lambda i:('cry','laugh','cry')[i],k=.95)
def kiss(f):
    u=.5-.5*cos(6.5*f.t)
    def r_(c,r):
        a,b=sorted([r['hands'][h][:2] for h in 'lr'])
        T.rope(c,[(a[0]-250,a[1]+190),(a[0]-60,a[1]+16),a,b,(b[0]+70,b[1]+20),(b[0]+260,b[1]+200)],20)
        for h in 'lr':grasp(c,'TOWN7',r,h)
        X,Y,R=r['head'][:3]
        for i in range(4):
            q=(f.t*.8+i/4)%1;x=X+(.9+.3*(i%2))*R*(1 if i%2 else -1);y=Y-.2*R-1.3*R*q;s=.17*R*(1-.3*q)
            for j in (-1,1):oval(c,x+j*.48*s,y,.55*s,.55*s,'ff4a67',0,1-q)
            poly(c,[(x-.98*s,y+.18*s),(x+.98*s,y+.18*s),(x,y+1.25*s)],'ff4a67',0,1-q)
    f.on('TOWN7',(1180,930),k=1,emo='happy',look=(0,.6),mouth=.12+.1*u,face_roll=.03*sin(5*f.t),arms_front=True,after=r_,reach={'l':(-.17,-.58-.04*u),'r':(.17,-.58-.04*u)},elbows={'l':(-.245,-.46),'r':(.245,-.46)})
    f.town([(820,915),(1530,915)],seed=8,move='cheer',emo='happy',k=.93)
def idea(f):
    u=f.u(.35,.6)
    f.on('MAYOR',(1150,930),k=1.02,emo='neutral' if u<.4 else 'happy',mouth=0 if u<.4 else .35,look=(.6,-.6+.2*u),face_yaw=.35,arms_front=True,shrug=-.03*u,
         reach={'r':(.12+.16*u,-.60-.20*u),'l':(-.15,-.44)})
    def spark(c):
        r=f.s.rigs.get('MAYOR')
        if not r or u<.2:return
        X,Y,R=r['head'][:3]
        for i in range(7):
            a=-pi/2+(i-3)*.36;stroke(c,[(X+1.25*R*cos(a),Y+1.25*R*sin(a)),(X+(1.25+.35*u)*R*cos(a),Y+(1.25+.35*u)*R*sin(a))],'ffd24a',9,u)
    f.put(931,spark)
line(G,'c04_n4',S(BR,V(1080,705,860),ledger,push=1.10),S(BR,V(1180,700,760),kiss,pan=(20,0,1.06)),
     S(BR,V(1160,665,1000),idea,push=1.22),cues=['someone','and the mayor'])
def invoice(f):
    u=f.u(.45,.68)
    def bill(c,r):
        x,y=r['hands']['r'][:2]
        c.save();c.translate(x+58,y-16);c.rotate(.06*sin(4*f.t));c.scale(.80,.80)
        box(c,-92,-120,184,226,'fffaf0',8,5);label(c,'CRANE',0,-78,42,'37506a')
        stroke(c,[(30,32),(-42,-34)],'2f2b45',20);stroke(c,[(30,32),(-42,-34)],'ffc23e',13);box(c,4,22,56,34,'ffc23e',6,4)
        for q in (16,48):oval(c,q,62,9,9,'2f2b45',0)
        label(c,'$ $ $',0,96,38,'c0392b');c.restore();grasp(c,'MAYOR',r,'r')
    f.on('MAYOR',(1210,930),k=1.02,d=-1 if u>.5 else 1,emo='happy',look=(.4-1.1*u,.1-.1*u),face_yaw=.35-.8*u,arms_front=True,after=bill,
         reach={'r':(.25,-.46),'l':(-.15-.20*u,-.42-.14*u)})
    f.on('BEN',(860,930),k=.95,emo='scared' if u>.4 else 'surprise',look=(.8,-.05),mouth=0,shrug=-.03*u,reach=low())
line(G,'c04_y1',S(BR,V(1080,650,1180),invoice,push=1.08))

# ---- sold
def sold(f):
    def sign(c):
        u=f.u(.30,.42);s=1+.5*(1-u)
        if u<=0:return
        c.save();c.translate(1905,700);c.rotate(-.10);c.scale(s,s);box(c,-150,-62,300,124,'d2372f',16,7,u);label(c,'SOLD',0,32,96,'fff6e4');c.restore()
    f.put(60,sign)
    f.on('DRIVER',(1240,1110),d=-1,emo='sad',look=(.3,.6),reach={'l':(-.22,-.46),'r':(.14,-.36)})
    def cash(c,r):
        x,y=r['hands']['r'][:2]
        for i in range(4):box(c,x-10+5*i,y-52-6*i,96,48,'8fcf7a',5,4);oval(c,x+38+5*i,y-28-6*i,12,14,'e9f7da',2)
        grasp(c,'MAYOR',r,'r')
    f.on('MAYOR',(950,1110),emo='happy',look=(.6,.1),arms_front=True,after=cash,reach={'r':(.24,-.56),'l':(-.15,-.42)})
    f.on('TOWN10',(1530,1110),d=1,emo='happy',look=(.5,-.6),face_yaw=.4,reach={'r':(.26,-.72),'l':(-.14,-.36)})
def rescue(f):
    """The day the red cabin was stuck: the crane pulls it home."""
    def boom(c):
        A,B_=(2600,760),(1200,215)
        stroke(c,[A,B_],'2f2b45',96);stroke(c,[A,B_],'ffc23e',76)
        for i in range(1,9):
            q=i/9;x=A[0]+(B_[0]-A[0])*q;y=A[1]+(B_[1]-A[1])*q
            stroke(c,[(x+20,y-28),(x-24,y+26)],'c98a1c',8)
        oval(c,1200,215,56,56,'2f2b45',0);oval(c,1200,215,30,30,'e8e2d0',5)
        for i in range(5):
            a=-6*f.p+i*2*pi/5;oval(c,1200+18*cos(a),215+18*sin(a),5,5,'6a7080',0)
    f.put(1200,boom)
def deal(f,c):
    blur(c,'d98a55','ffdca0');rect(c,0,820,1920,260,'9c5a3c');rect(c,0,820,1920,18,'6f3b2a')
    u=f.u(.10,.70)
    X=560+190*u
    arm(c,-120,1010,X-150,690,'ffbf25',165)
    for i in range(5):
        box(c,X-120+9*i,560-15*i,320,160,'8fcf7a',10,6);oval(c,X+40+9*i,640-15*i,38,46,'e9f7da',4)
    palm(c,X-120,680,6.0,skin='945536')
    Y=1480-300*u
    arm(c,2060,1000,Y+210,650,'5b6bb8',165)
    box(c,Y-130,430,330,300,'e8515a',24,8);box(c,Y-108,452,286,256,'fff1d6',14,4)
    label(c,'BALLOON',Y+35,520,52,'c0392b');label(c,'HOUSE SIZE',Y+35,674,34,'37506a')
    P.K.draw(c,'BEN',Y+35,650,{},0,.23,view='front') if False else None
    oval(c,Y+35,588,40,40,'f2c9a4',4);poly(c,[(Y-8,576),(Y+4,536),(Y+34,528),(Y+66,538),(Y+78,576),(Y+36,556)],'49291e',3)
    palm(c,Y+205,650,6.0,skin='efbd92')
def giant(f):
    f.town([(560,1130),(760,1160),(960,1120),(1180,1165),(1420,1125),(1660,1155)],seed=9,view='back',move=['cheer','idle','clap'],emo='happy')
def bedroom(f):
    u=f.u(.55,.70)
    f.on('TOWN4',(960,1130),emo='shock',look=(.8,-.5),face_yaw=.55,mouth=.6,reach={'l':(-.20,-.72),'r':(.20,-.72)},arms_front=True)
    f.on('TOWN11',(770,1120),emo='scared',look=(.8,-.5),face_yaw=.5,mouth=.4,reach=low())
line(G,'c04_n5',S('we_street:day+crane',V(1420,720,1600),sold,pan=(60,0,1.08),live=dict(reveal=1,tree=False,driver=False)),
     S('we_valley:day',V(1250,650,1950),rescue,mem=True,pan=(-20,-30,1.08),live=dict(height=lambda f:150*f.u(.05,.95)-90,swing=lambda f:.04*sin(2.4*f.t))),
     ins(deal,push=1.08),BALLOON(paint=giant,tilt=-70,pan=(0,0,1.10)),
     S('we_home:dusk+room',V(1330,640,1500),bedroom,push=1.10,live=dict(peek=lambda f:f.u(0,.45),curtain=lambda f:f.u(.62,.80))),
     cues=['the same crane','and with','it\'s you','it looks'])

# ---- thank you
def almost(f):
    u=f.u(.2,.45)-f.u(.62,.85)
    f.on('BEN',(1200,1110),emo='sad' if f.p>.6 else 'focused',look=(.1,.2-.7*f.u(.6,.8)),mouth=.28*u,shrug=-.035*u,arms_front=True,reach={'r':(.15,-.42-.16*u),'l':(-.14,-.36)})
    f.town([(720,1040),(930,1010),(1490,1015),(1690,1045)],seed=21,move=['clap','cheer'],emo='happy',look=(0,-.6),d=lambda i:1 if i<2 else -1)
def under(f):
    f.on('BEN',(1280,1150),k=1,emo='surprise',look=(0,-1),mouth=.3,reach=low())
    f.town([(620,1140),(840,1175),(1700,1175),(1900,1140)],seed=9,move=['cheer','clap'],emo='happy',look=(0,-.7),d=lambda i:1 if i<2 else -1)
def thanks(f):
    n=sin(pi*f.u(.15,.7))
    f.on('BEN',(1200,1110),emo='smile' if f.p<.75 else 'sad',lean=.12*n,look=(0,.5*n),mouth=.3*max(0,sin(11*f.t))*(1-f.u(.5,.6)),reach=low())
    f.town([(880,1060),(1000,1010),(1420,1015),(1540,1065)],seed=21,move=['clap','cheer'],emo='happy',d=lambda i:1 if i<2 else -1)
line(G,'c04_n6',S(SQ,V(1200,820,860),almost,push=1.12),BALLOON(paint=under,push=1.10),
     S(SQ,V(1200,850,900),thanks,push=1.10),cues=['but they','so you'])
def rosie(f):
    f.on('ROSIE',(1290,1110),d=-1,emo='annoyed' if False else 'angry',look=(-.6,-.1),face_yaw=-.4,reach={'l':(-.155,-.40),'r':(.155,-.40)},elbows={'l':(-.27,-.52),'r':(.27,-.52)})
    f.on('BEN',(980,1110),emo='sad',mouth=0,look=(-.4,.5),reach=low())
line(G,'c04_r1',S(SQ,V(1160,850,820),rosie,push=1.08))

# ---- four weeks
def weeks(f,c):
    blur(c,'e8936a','ffd9a4')
    box(c,470,120,980,840,'fff8ea',26,9);box(c,470,120,980,150,'d9503f',26,9);label(c,'OCTOBER',960,226,100,'fff6e4')
    for d in (-1,1):box(c,960+d*300-14,84,28,84,'4a4a5a',13,4)
    X=lambda i:566+(i%7)*131
    Y=lambda i:392+(i//7)*142
    for i,dn in enumerate('MTWTFSS'):label(c,dn,X(i),322,42,'8a6a60')
    n=26*f.u(.04,.80)
    for i in range(28):
        x,y=X(i),Y(i)
        box(c,x-56,y-46,112,122,'fffdf6',10,3);label(c,str(i+1),x,y+34,50,'37506a')
        u=clamp(n-i)
        if u>0:
            stroke(c,[(x-38,y-26),(x-38+76*min(1,u*2),y-26+86*min(1,u*2))],'d2372f',10)
            if u>.5:stroke(c,[(x+38,y-26),(x+38-76*(u*2-1),y-26+86*(u*2-1))],'d2372f',10)
    q=f.u(.80,.95)
    if q>0:stroke(c,[(X(25)+70*cos(-1.6+6.4*q*i/40),Y(25)+16+70*sin(-1.6+6.4*q*i/40)) for i in range(41)],'2e86d8',12)
def heard(f):
    u=f.u(.35,.60)
    f.walk('BEN',1330,1220,1125,d=-1,speed=.7,emo='surprise' if u>.3 else 'neutral',look=(-.7*u-.1,-.1-.85*u),face_yaw=-.5,mouth=.3*u)
    f.on('LUND',(1960,1120),d=-1,emo='neutral',name='LUND',look=(-.5,.4)) if False else f.put(1120,lambda c:keep(f,'LUND',T.lund(c,1960,1120,f.t,-1,1)))
def pip(f,mode='stand',u=0,**kw):
    f.put(515,lambda c:keep(f,'PIP',T.pip(c,955,512,f.t,1,.744,mode,u,_vel=(-.55-.15*sin(3*f.t),0),**kw)))
def edge(f):pip(f,look=(.5,.5),reach={'l':(-.20,-.42),'r':(.20,-.42)})
def soles(f,c):
    """Down past the small shoes: the street, the rake, the pile."""
    grad(c,0,0,1920,1080,'e79a78','c97a64')
    for i in range(9):stroke(c,[(960+(i-4)*330,300),(960+(i-4)*520,1080)],'b96c58',5,.6)
    x,y=1290,800
    oval(c,x,y+16,330,196,'8f3322',0,.55);oval(c,x,y,300,176,'b8402a',0)
    for i in range(190):
        a=i*2.4+sin(i*12.9)*.9;q=(i/190)**.5*(1+.10*sin(i*7.7))
        c.save();c.translate(x+300*q*cos(a),y+172*q*sin(a)-26*(1-q));c.rotate(i*1.9+a);oval(c,0,0,27,12,('d93824','ffbe32','ed7025','f59a2e')[(i*5)%4],2);c.restore()
    stroke(c,[(560,1000),(840,640)],'5a3a34',22);stroke(c,[(560,1000),(840,640)],'e0a050',13)
    for i in range(-5,6):stroke(c,[(560,1000),(520+i*17,1050+i*9)],'38393f',7)
    box(c,-40,-40,2000,390,'b5453f',0,9)
    for i in range(12):
        c.save();c.arc(80+i*170,350,86,0,pi);c.set_source_rgb(.80,.33,.29);c.fill_preserve();c.set_source_rgb(.36,.15,.19);c.set_line_width(7);c.stroke();c.restore()
    rect(c,-40,368,2000,46,'7fa3a8');rect(c,-40,368,2000,10,'d6eef0');rect(c,-40,408,2000,8,'46686f')
    w=5*sin(3*f.t)
    for d in (-1,1):
        X=960+d*120+w
        box(c,X-50,-60,100,270,'514048',30,8);box(c,X-70,180,140,215+6*sin(4*f.t+d),'503839',60,9);box(c,X-60,372,120,24,'fff6e4',11,5)
    poly(c,[(690,-20),(760,190+20*sin(4*f.t)),(640,250+30*sin(4*f.t+1)),(520,120),(540,-20)],'e83439',7)
line(G,'c04_n7',ins(weeks,push=1.05),S(ROOF,V(1370,850,1480),heard,pan=(0,-50,1.0)),
     S(ROOF,V(1010,690,900),edge,tilt=-270,pan=(-20,0,1.16)),ins(soles,push=1.18),cues=['and on',"it's pip",'in his'])
def grin(f):pip(f,emo='happy',look=(.6,.1),mouth=.35,reach={'l':(-.20,-.42),'r':(.20,-.42)})
def frozen(f):
    f.on('BEN',(1210,1125),d=-1,emo='shock',look=(-.5,-.95),face_yaw=-.4,mouth=.5*f.u(.3,.5),reach={'l':(-.17,-.40-.12*f.u(.4,.7)),'r':(.17,-.40-.12*f.u(.4,.7))},arms_front=True)
    pip(f,look=(.6,.6))
def leap(f):
    j=f.u(.66,.95)
    if j<=0:pip(f,'spread',f.u(.05,.42),emo='happy',look=(.6,-.1))
    else:f.put(1130,lambda c:keep(f,'PIP',T.pip(c,955+150*j,512-120*sin(pi*.5*j),f.t,1,.744,'jump',.2)))
line(G,'c04_n8',S(ROOF,V(985,400,460),grin,push=1.12),S(ROOF,V(1090,810,1330),frozen,push=1.12),
     S(ROOF,V(1020,425,620),leap,pan=(60,-70,.70)),cues=["he's got",'he spreads'])

# ---- one minute
def flight(f,q):
    """Pip in the air between the edge and the leaves; q 0..1"""
    x=1105+385*q;y=392+90*q+560*q*q
    f.put(1160,lambda c:keep(f,'PIP',T.pip(c,x,y,f.t,1,.744+.256*q,'jump',q)))
def run(f):
    f.walk('BEN',70,2300,1125,'run',k=1,speed=.9,emo='scared',look=(.6,-.7),mouth=.5)
    flight(f,.02+.12*f.p)
def stumble(f):
    u=sin(pi*f.u(.25,.75))
    f.walk('BEN',1010,1215,1125,'run',k=1,speed=.30,emo='shock',look=(.7,-.6),lean=.30*u,mouth=.5)
    flight(f,.15+.13*f.p)
def through(f):
    def draw(c):
        a,b=T.through(c,1320,1125,f.t,1,1,.20+.74*f.u(0,.95))
        keep(f,'BEN',a);keep(f,'PIP',b)
    f.put(1125,draw)
def bag(f,c):
    blur(c,'e58a5a','ffd79a');rect(c,0,930,1920,150,'b56a4c')
    u=f.u(.10,.62);y=-60+940*u*u
    sp=ramp(u,.55,.95)
    def half(d):
        poly(c,[(960+d*sp*46,400),(960+d*250,385),(960+d*(275+120*sp),660),(960+d*(250+150*sp),930),(960+d*sp*170,930),(960+d*(sp*90+22),760),(960+d*(sp*110),620)],'d9a868',8)
        stroke(c,[(960+d*170,430),(960+d*(190+60*sp),880)],'b98548',6)
    if sp<=0:
        poly(c,[(710,385),(780,410),(850,384),(925,410),(1000,384),(1075,410),(1140,384),(1210,400),(1235,660),(1210,930),(710,930),(685,660)],'d9a868',8)
        stroke(c,[(790,430),(772,880)],'b98548',6);stroke(c,[(1130,430),(1150,880)],'b98548',6)
    elif sp<1:
        for d in (-1,1):half(d)
    X=960;c.save();c.translate(X,y);c.rotate(.12*sin(5*u))
    for dx,rx in ((-105,105),(105,105),(-55,115),(55,115),(0,110)):oval(c,dx,0,rx,150,'f0802a',7)
    poly(c,[(-18,-138),(-34,-214),(14,-226),(20,-138)],'5f8a3c',7);c.restore()
    if sp>=1:
        for d in (-1,1):half(d)
    for i in range(10):
        a=i*.63;q=f.u(.5,.95)
        if q>0:
            c.save();c.translate(960+420*q*cos(a),640+300*q*sin(a)+200*q*q);c.rotate(a+4*q);poly(c,[(-22,-12),(18,-16),(24,12),(-14,16)],'d9a868',4,1-q);c.restore()
line(G,'c04_n9',S(ROOF,V(980,655,1800),run,track=chase(70,655,speed=.9,move='run',lead=420,end=1250)),
     S(ROOF,V(1150,650,1780),stumble,pan=(60,20,1.06),shake=.5),
     CATCH(push='fast'),S(ROOF,V(1420,800,1100),through,pan=(20,90,1.10),live=dict(pile=False)),ins(bag,shake=.55),
     cues=["you're not",'you hold','he goes','like a'])
def land(f):
    f.on('BEN',(1220,1125),emo='shock',look=(.8,.4),mouth=.5,face_yaw=.6,reach=T.arms(1,(.28,-.50),(.20,-.44)),lean=.12)
    u=f.u(0,.16)
    def sink(c):
        c.save();c.rectangle(0,0,2400,1120);c.clip();keep(f,'PIP',T.pip(c,1490,1010+360*u,f.t,1,1,'jump',.95));c.restore()
    if u<1:f.put(1150,sink)
    f.put(1120,lambda c:keep(f,'LUND',T.lund(c,2015,1120,f.t,-1,1,emo='surprise')))
def mrs(f):
    f.put(1120,lambda c:keep(f,'LUND',T.lund(c,2015,1120,f.t,-1,1,emo='shock' if f.p<.45 else 'sad',look=(-.8,.35) if f.p<.6 else (-.1,.1),mouth=.3*(1-f.u(.3,.45)))))
line(G,'c04_n10',S(ROOF,V(1530,840,1500),land,push=1.12,shake=.18,live=dict(impact=lambda f:f.u(.10,.62))),
     S(ROOF,V(1930,900,900),mrs,push=1.12,live=dict(impact=1)),cues=['she only'])
def sitting(f,**kw):
    f.put(1150,lambda c:keep(f,'PIP',T.pip(c,1490,1150,f.t,-1,1.12,'sit',1,**kw)))
def laugh(f):
    sitting(f,look=(-.4,-.2))
    f.on('BEN',(1190,1125),emo='shock',mouth=.2,look=(.8,.3),face_yaw=.6,reach=T.arms(1,(.27,-.47),(.18,-.42)))
def again(f):
    u=f.u(.10,.40)
    sitting(f,look=(-.5,-1),reach={'l':(-.24-.02*u,-.42-.30*u),'r':(.22,-.36)})
    f.put(1120,lambda c:keep(f,'LUND',T.lund(c,2015,1120,f.t,-1,1,emo='angry',look=(-.8,.3),face_yaw=-.35+.35*sin(8*f.t))))
    f.on('BEN',(1190,1125),emo='scared',mouth=0,look=(.8,.3),face_yaw=.6,reach=low())
line(G,'c04_n11',S(ROOF,V(1370,905,1040),laugh,push=1.12,live=dict(pile=False)),
     S(ROOF,V(1500,860,1250),again,pan=(-50,-60,.88),live=dict(pile=False)),cues=['he wants'])
def shaking(f):
    q=.010*sin(43*f.t);w=.010*sin(37*f.t+1)
    f.on('BEN',(1190,1125),emo='scared',mouth=0,look=(.6,.75),face_yaw=.35,arms_front=True,reach=T.arms(1,(.25+q,-.50+w),(.13-w,-.46+q)))
def rakes(f):
    def draw(c):
        a=.42+.20*sin(5*f.t)*(1-.7*f.p);T.leaves(c,1490,1150,1);T.rake(c,1790,955,1.05,-1,a)
        T.leaves(c,1490,1150,1,True,1)
    f.put(1150,draw)
    q=.008*sin(43*f.t)
    f.on('BEN',(1190,1125),emo='sad',mouth=0,look=(.8,.55),face_yaw=.55,arms_front=True,reach=T.arms(1,(.25+q,-.48),(.13-q,-.44)))
line(G,'c04_n12',S(ROOF,V(1230,840,640),shaking,push=1.14,live=dict(pile=False)),
     S(ROOF,V(1450,900,1150),rakes,push=1.06,transition='out',live=dict(pile=False)),cues=['one minute'])

# Looked at every one: tilts from the river, the roof edge or the window down or up to a head; he falls into the picture from above and
# sinks into the leaves; the fifty lie in the river after the cut; n9_01 to 02 is one run, seen from nearer.
WAIVE={'HEAD_EDGE':{'c04_n1_02','c04_n7_03','c04_n8_03','c04_n9_04'},'CUT_LEVEL':{'c04_n3_01'},'POP':{'c04_n10_01'},'CUT_SIDE':{'c04_n9_02'}}
# After the full check, looked at in large pictures: heads touch the edge for 1-3 frames of a whip, a run or a shake; short bubble tails;
# everybody pulls or falls together, so arms and places change at the cut; 14 frames of one far helper twice in a moving crowd.
for _r,_s in {'HEAD_EDGE': ['c04_n2_02'], 'ELBOW': ['c04_n3_01', 'c04_n4_02'], 'TAIL_BEHIND': ['c04_r1_01', 'c04_y1_01'], 'EYELINE': ['c04_y1_01']}.items():WAIVE[_r]=set(WAIVE.get(_r,()))|set(_s)
