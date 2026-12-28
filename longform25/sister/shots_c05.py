from si_kit import *
from shots_c04 import two,page,lamp_bg,comic,booky
G=globals()
HA='si_home:night+hall';MU='si_museum:day';HY=1180
def red(f):
    two(f,girl=dict(face_yaw=.25,look=(.7,-.3),emo='scared'))
    f.put(3000,lambda c:halo(c,1640,760,420,420,'ff5a32',.16+.12*sin(f.t*2.2)))
line(G,'c05_r1',S(HA,V(1420,850,740),red,'close',pan=(0,0,1.05)))
CL=[P.KIDS[i] for i in (0,2,3,5,6,8)]
def klass(f,turn=False):
    f.on('TEACHER',(1010,1165),'point',-1,emo='smile')
    for i,n in enumerate(CL):
        f.on(n,(260+118*i,1200+18*(i%2)),('surprised','idle','point')[i%3],1,emo=('surprise','happy','shock')[i%3],look=(.1,-1),name=n)
    f.on('ROSIE4',(1130 if not turn else 1100,1225),'idle',1,emo='neutral' if f.p<.4 or not turn else 'surprise',look=(.9,-.7) if turn else (.2,-.9),face_yaw=.5 if turn else 0)
def back(f):
    f.on('ROSIE4',(1420,1225),'idle',1,face_yaw=.6,emo='surprise',look=(.5,-1),lean=-.05,reach={'r':(.2,-.9),'l':(-.15,-.4)})
line(G,'c05_n1',S(MU,'wide',klass,'wide',mem=True,pan=(-60,20,1.08)),S(MU,V(700,980,1150),klass,mem=True,pan=(90,0,1.05)),S(MU,V(1500,800,1450),back,mem=True,pan=(60,-60,1.08)),cues=['everybody','rosie looked'])
YE=('1627','1727','1827','1927')
def plaque(f,c,big=0):
    grad(c,0,0,1920,1080,'2f5f78','5d92a4')
    x=960-1100*f.u(.0,.95)
    for i,yy in enumerate(YE):
        X=x+i*720-60;box(c,X-280,190,560,700,'e9d9b2',18,8);box(c,X-240,230,480,360,'f2a56f',10,5)
        poly(c,[(X-190,590),(X-50,370),(X+50,370),(X+190,590)],'4e6f73',4)
        for j in range(9):a=-pi/2+(j-4)*.24;stroke(c,[(X,372),(X+(120+20*sin(f.t*9+j))*cos(a),372+130*sin(a))],'ff6a32',11)
        label(c,yy,X,680,96,'51394a');label(c,'Sunday, 4 July',X,795,46,'a23b45')
def finger(f,c):
    grad(c,0,0,1920,1080,'e9d9b2','d8c190')
    for i in range(4):label(c,'Sunday, 4 July  '+YE[i],820,210+i*190,92,'51394a')
    u=f.u(0,.95);y=210+570*u;stroke(c,[(330,y+62),(330+950*((u*4)%1),y+62)],'ef76a1',12)
    arm(c,2050,y+520,1560,y+190,'ef7fb0',170);c.save();c.translate(1430,y+90);c.rotate(-.9);box(c,-40,-150,80,240,'f1c7a3',38,6);c.restore()
def sheet_(f,c):
    wood(c,'c98b52','eabf82');box(c,300,60,1320,980,'fffdf2',10,6)
    for j in range(8):stroke(c,[(340,190+j*110),(1580,190+j*110)],'bcd3e6',4)
    label(c,'1927 + 100 =',760,230,104,'6a5a8a')
    if f.p>.25:label(c,'2027',1330,230,124,'d8443f')
    n=int(11*f.u(.3,.8))
    for i in range(n):
        X=440+i*104;oval(c,X,760,16,16,'51394a',0)
        if i:stroke(c,[(X-104+52+52*cos(pi+pi*k/8),760-70*sin(pi*k/8)) for k in range(9)],'7c9cc4',8)
        if i in (0,10):label(c,'2017' if i==0 else '2027',X,840,54,'51394a')
    if f.p>.8:
        w=f.u(.8,1);stroke(c,[(1480+105*cos(a*.25),835+62*sin(a*.25)) for a in range(int(26*w)+1)] or [(0,0)],'d8443f',11) if w>.05 else None
        label(c,'SUNDAY',1400,560,70,'d8443f')
    T.crayon if 0 else None
line(G,'c05_n2',ins(plaque,mem=True,pan=(0,0,1)),ins(finger,mem=True),ins(sheet_,mem=True),cues=['always','and the next'])
def pat(f,who,x,stage_k=1):
    d=-1
    b=.5+.5*sin(f.t*7)
    f.on('ROSIE4',(x-190,1215),'idle',1,emo='sad' if f.p>.5 else 'focused',look=(.8,-.7),reach={'r':(.24,-.8) if f.p<.45 else (.12,-.35)})
    H=f.k(1200);hx=-190
    h=K.height(who,f.k(1200))
    f.on(who,(x,1200),'idle',d,emo='laugh' if b>.5 else 'happy',lean=-.2,look=(-.6,.8),reach={'l':(-190/h,-(K.height('ROSIE4',f.k(1215))*(1.02+.05*b)-15)/h),'r':(.12,-.4)})
line(G,'c05_n3',S(MU,V(1480,970,900),lambda f:pat(f,'TEACHER',1570),mem=True),S('si_town:day',V(1190,1000,900),lambda f:pat(f,'MAYOR',1280),mem=True),S('si_town:dusk',V(1430,1000,900),lambda f:pat_draw(f),mem=True),cues=['she told the','she told a'])
def pat_draw(f):
    pat(f,'POLICEMAN',1520)
    f.put(1230,lambda c:drawing(c,1390,1090,110))
def drawing(c,x,y,w,fold=0):
    c.save();c.translate(x,y);c.rotate(-.08);c.scale(1-fold,1);box(c,-w/2,-w*.4,w,w*.8,'fffdf2',4,3)
    poly(c,[(-w*.34,w*.24),(-w*.07,-w*.18),(w*.07,-w*.18),(w*.34,w*.24)],'98674b',3)
    for j in (-1,0,1):stroke(c,[(j*w*.05,-w*.18),(j*w*.14,-w*.33)],'ff6a32',5)
    c.restore()
RO='si_home:dusk+rosie';RY=1130
def small(f,bk,rk,after=None,**kw):
    f.on('LBEN',(1010,RY),kw.get('bm','idle'),-1,**bk)
    f.on('ROSIE4',(700,RY+10),'idle',1,after=after,**rk)
def enter(f):
    f.on('LBEN',(1010,RY),'idle' if f.p<.55 else 'crouch',-1,emo='smile',look=(-.7,.2))
    f.walk('ROSIE4',330,700,RY+10,emo='sad',after=lambda c,r:drawing(c,r['hands']['r'][0]+10,r['hands']['r'][1],100))
line(G,'c05_n4',S(RO,V(820,900,1200),enter,mem=True,pan=(40,0,1.05)),S(RO,V(860,930,780),lambda f:small(f,dict(emo='smile',look=(-.8,.3),reach={'l':(-.3,-.44)},bm='idle'),dict(emo='sad',look=(.8,-.2),reach={'r':(.24,-.5)}),lambda c,r:drawing(c,r['hands']['r'][0]+34,r['hands']['r'][1],120)),mem=True),cues=['to the only'])
line(G,'c05_n4b',S(RO,V(740,960,520),lambda f:small(f,dict(emo='smile',look=(-.8,.3)),dict(emo='scared',look=(.9,-.4),mouth=.4 if .25<f.p<.6 else 0,reach={'r':(.16,-.5)}),lambda c,r:drawing(c,r['hands']['r'][0]+20,r['hands']['r'][1],100)),'close',mem=True,pan=(0,0,1.06)),
 S(RO,V(830,930,800),lambda f:small(f,dict(emo='smile',look=(-.8,.3)),dict(emo='sad',look=(.2,.9),reach={'r':(.16-.3*f.u(.3,.8),-.46),'l':(-.16,-.42)}),lambda c,r:drawing(c,r['hands']['r'][0]+20-30*f.u(.3,.8),r['hands']['r'][1],100,.8*f.u(.1,.6))),mem=True),cues=['but if'])
line(G,'c05_r2',S(RO,V(860,850,1060),lambda f:small(f,dict(emo='happy',look=(-.8,.3),reach={'l':(-.42+.0*f.p,-.5)} if f.p>.55 else {'l':(-.2,-.36)}),dict(emo='smile' if f.p>.6 else 'sad',look=(.9,-.4),reach={'r':(.5,-.62)})),mem=True,pan=(20,0,1.05)))
def almost(f):two(f,ben=dict(emo='smile' if f.p<.5 else 'sad',root_y=.012*sin(f.t*5) if f.p<.5 else 0,look=(.7,0) if f.p<.55 else (.2,.9)),emo_r='smile' if f.p<.55 else 'sad')
from shots_c04 import ill
def buckle(f,c):
    page('entry',(1.25,1.4),(520,480),entry='comic')(f,c)
    u=f.u(.3,.9)
    for i in range(5):stroke(c,[(640+i*20,880-30*u*i),(760+i*30,840-70*u),(900+i*24,900-40*u*i)],'c9ae83',4+3*u,u)
line(G,'c05_n5',S(HA,V(1130,880,1080),almost,'close',pan=(-40,0,1.06)),S('si_home:day+ben',V(760,790,700),ill,'close',mem=True,pan=(0,0,1.05)),ins(buckle),cues=['she did','and then'])
def shut(f):
    f.on('BEN',(960,HY),'idle',-1 if f.p>.55 else 1,emo='angry' if f.p<.6 else 'sad',look=(.6,0) if f.p<=.55 else (-.6,.4),reach={'r':(.06,-.6),'l':(-.05,-.56)},after=lambda c,r:T.notebook(c,r['hands']['r'][0]-6,r['hands']['r'][1]+6,120))
    f.on('ROSIE',(1420,HY-20),'idle',-1,emo='sad',look=(-.7,.2))
line(G,'c05_b1',S(HA,V(1160,810,1200),shut,'close',pan=(0,0,1.06)))
ST='si_steps:storm+side'
def solo(f,who,step,**kw):
    """one person climbs the side steps"""
    n=int(step);u=step-n;H=K.height(who,f.k(1046));hub=step-.5;x,y=on_side(step)
    y0=1046-29*hub
    p=M.pose('walk',step*.545,1,who);pl,sw=('l','r') if n%2 else ('r','l')
    q=lambda j,l=0:((j-hub)*78/H,(j-hub)*-29/H-.0385-l/H)
    p.update(ankles={pl:q(n),sw:q(n-1+2*smooth(u),43*sin(pi*u))},no_shadow=True,foot_roll={},root_y=.045-.02*sin(pi*u),stance=(pl,));p.update(kw)
    p.pop('travel',None)
    f.put(1300,lambda c:f.s.rigs.__setitem__(who,P.person(c,who,x,y0,step*.545,1,f.k(1046),'walk',**p)))
def grey(f):
    solo(f,'BEN',9+f.t/.55,emo='sad',cord=False)
    solo(f,'ROSIE',4.02 if f.p<.45 else 4+(f.t-.45*f.s.length)/.7,emo='sad')
def slip(f,c):
    grad(c,0,0,1920,1080,'7c8a94','b8b3ac')
    for i in range(4):box(c,-80+i*520,860-i*210,2200,900,('c08b84','b47d79')[i%2],8,7);rect(c,-80+i*520,860-i*210,2200,34,'dcc7b8')
    u=abs(sin(f.p*pi*1.5));x=1040-160*u
    stroke(c,[(x-190,90),(x-140,560-10*u)],'51394a',150);stroke(c,[(x-190,90),(x-140,560-10*u)],'514048',134)
    box(c,x-250,532,360,112,'503839',44,7);box(c,x-262,622,390,34,'f7efe0',14,5)
def knees(f):
    solo(f,'BEN',14.0,emo='sad',face_yaw=-.7,motion_yaw=.2,look=(-.9,.5))
    n=6;x,y=on_side(n+.5)
    f.on('ROSIE',(x,1046-29*n),'nervous',1,z=1300,k=f.k(1046),emo='sad',lean=.42,look=(.2,.8),reach={'l':(.05,-.3+.012*sin(f.t*14)),'r':(.17,-.3-.012*sin(f.t*14))},no_shadow=True)
line(G,'c05_n6',S(ST,V(1120,730,1750),grey,'wide',pan=(150,-60,1.03)),S(ST,V(900,700,820),lambda f:solo(f,'ROSIE',9+f.t/.62,emo='sad',mouth=.25),track=lambda u,T:(on_side(9+u/.62)[0]+40,on_side(9+u/.62)[1]-190)),ins(slip),S(ST,V(1300,640,1350),knees,pan=(-20,0,1.05)),cues=['she walks','and you see','really'])
SA='si_town:day+party';Y=1195
def tell(f):
    f.on('BEN',(980,Y),'point',-1,emo='smile',look=(.5,-.1),face_yaw=.4,reach={'l':(-.34,-.86)})
    f.on('MAYOR',(1330,Y+8),'idle',-1,emo='surprise',look=(-.6,-.3))
    f.town([(420,1180),(1900,1190)],'dance',1,4,emo='happy')
def fold(f):
    u=f.u(.3,.7)
    def ch(c):
        x=1430+170*(1-u);y=Y+6
        for a in (-60,60):stroke(c,[(x+a,y),(x+a*.8,y-95)],'7a4b35',17)
        box(c,x-84,y-112,168,30,'d8573f',9,4);box(c,x+52,y-250,26,150,'d8573f',8,4)
    f.put(Y-2,ch)
    f.on('MAYOR',(1420,Y+8),'laugh',-1,emo='laughcry',root_y=.2*u,lean=-.2,reach={'l':(-.2,-.44+.02*sin(f.t*15)),'r':(.2,-.42)})
    f.on('BAKER',(1700,Y-12),'idle',-1,emo='surprise',reach={'l':(-.3,-.36),'r':(-.1,-.36)})
    f.on('BEN',(1010,Y),'idle',1,emo='sad',look=(.7,0))
line(G,'c05_n7',S(SA,V(1160,980,1150),tell,pan=(30,0,1.05)),S(SA,V(1330,1000,1150),fold,pan=(0,20,1.06)),cues=['he laughs'])
def wring(f):
    def ch(c):
        x=1300;y=Y+6
        for a in (-60,60):stroke(c,[(x+a,y),(x+a*.8,y-95)],'7a4b35',17)
        box(c,x-84,y-112,168,30,'d8573f',9,4)
    f.put(Y-2,ch)
    def sock(c,r):
        (a,b),(p,q)=r['hands']['l'],r['hands']['r'];x,y=(a+p)/2,(b+q)/2;T.thing(c,'sock',x,y-4,90,f.t)
        for i in range(4):v=(f.t*1.4+i*.25)%1;sweat(c,x-10+i*7,y+40+150*v,8)
    f.on('MAYOR',(1300,Y+8),'idle',-1,root_y=.2,face_roll=.07*sin(f.t*7),reach={'l':(-.16,-.3+.02*sin(f.t*9)),'r':(.12,-.28-.02*sin(f.t*9))},emo='laugh',after=sock)
line(G,'c05_y1',S(SA,V(1290,930,760),wring,'close',pan=(0,0,1.05)))
NINE=[(330,1180),(520,1205),(700,1182),(870,1208),(1420,1185),(1590,1210),(1760,1184),(1930,1208),(2090,1186)]
def nine(f,lol=False):
    n=int(10*f.u(0,.7)) if lol else 0
    for i,(x,y) in enumerate(NINE):
        ha=i<n;who=(P.TOWN+['BAKER'])[(i*5+8)%18]
        if i==4:who='MAYOR'
        f.on(who,(x,y),'laugh' if ha else 'idle',1 if x<1200 else -1,emo=('laugh','laughcry','happy')[i%3] if ha else ('surprise','neutral')[i%2],name=f'N{i}',look=(.6 if x<1200 else -.6,-.2))
    f.on('BEN',(1145,1235),'point' if not lol or f.p<.5 else 'shame',1,emo='focused' if not lol else 'sad')
def shrink(f):
    f.on('BEN',(1145,1235),'shame',-1,emo='sad',root_y=.05,look=(.5,-.6))
    h=K.height('MAYOR',f.k(1210));b=.03*sin(f.t*7)
    f.on('MAYOR',(1330,1210),'idle',-1,emo='laugh',lean=-.1,reach={'l':(-185/h,-1.0-b),'r':(.12,-.4)})
def tiny(f):
    pat(f,'TEACHER',1570)
line(G,'c05_n8',S(SA,(1200,760,.9),nine,'wide',pan=(0,30,1.07)),S(SA,V(1200,970,1400),lambda f:nine(f,True),pan=(0,0,1.1)),S(SA,V(1200,930,760),shrink,'close'),S(MU,V(1480,960,960),tiny,'close',mem=True),cues=['all nine',"it's been","she's had"])

WAIVE={'FOOT_SLIDE':{'c05_n6_01','c05_n6_02'},'SHOES_ON_FRONT':{'c05_n5_02'}}  # stairs
