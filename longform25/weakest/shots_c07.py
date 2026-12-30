"""The rescue. Nobody is strong; everybody at the same moment is."""
from we_kit import *
from shots_c06 import ROW
G=globals()
SQ='we_square:day+rescue'
SUN='we_square:day+sun'
VA='we_valley:day'
IN='we_valley:day+inside'
MIC=dict(cable=False)
Y=985
DY=1035
def keep(f,n,r):f.s.rigs[n]=r;return r
def none(f):pass
def lerp(a,b,u):return a+(b-a)*u
def since(T):
    """(age of the last strike, 0..1 way to the next one)"""
    a=[t for t in TINGS if t<=T];b=[t for t in TINGS if t>T]
    if not a:return 9,.5
    return T-a[-1],((T-a[-1])/(b[0]-a[-1]) if b else min(.5,(T-a[-1])/.9))

# ---- the people who stand and look
def gapers(f,xs=((1160,955),(1290,972),(1420,958),(1560,975),(1690,960),(1830,972),(1950,958)),d=-1,**kw):
    q=dict(emo='surprise',look=(d*.7,.35),mouth=.25);q.update(kw)
    f.town(list(xs),seed=3,d=d,move='idle',**q)
def players(f):
    k=f.k(852)
    for x,w in ROW:f.put(850,lambda c,x=x,w=w:keep(f,w,T.band(c,w,x,852,f.t*.2,1,k,beat=.5,seated=True,emo='surprise')))
def inside(f,emo='scared',rock=1,shout=0,rosie={},pip={}):
    a=rock*.13*sin(2.6*f.t+.4)
    for j,(x,n) in enumerate(((494,1),(727,5),(1290,11),(1682,8),(1906,9))):
        f.on('TOWN%d'%n,(x,1032),move='cheer' if shout and j%2 else 'idle',d=1 if j<3 else -1,k=1.41,emo=emo,lean=a*(1+.1*j),mouth=.2+shout*(.4+.3*sin(9*f.t+j)),look=(.3*(1 if j<3 else -1),-.5 if shout else .3),
             )
    g=dict(d=1,emo=emo,lean=a,look=(.6,-.3 if shout else .4),face_yaw=.35,mouth=.25+shout*(.4+.3*abs(sin(8*f.t))),arms_front=True,reach={'l':(-.17,-.50),'r':(.20,-.55)})
    g.update(rosie);f.on('ROSIE','rosie',**g)
    g=dict(d=1,emo=emo,lean=a*1.2,look=(-.5,-.3),mouth=.3+shout*.4)
    g.update(pip);f.on('PIP','pip',g.pop('move','idle'),**g)

# ---- the wheel, the fall, the old cable
def floors(f,c):
    """The cabin falls past the station's painted floors; the camera falls with it."""
    grad(c,0,0,1920,1080,'8fc7d2','d8ecd6');u=f.p
    y0=lerp(0,1500,u*u*(1.55-.55*u))
    for i in range(6):oval(c,1500+260*(i%3),(300+i*330-y0*.35)%1500-150,190,46,'f4fbff',0,.75)
    box(c,-40,-40,560,1200,'f3e3c0',4,9)
    for i in range(-1,5):
        y=430+i*750-y0
        rect(c,-40,y+400,560,30,'2f7d78')
        for x in (60,290):box(c,x,y-60,170,330,'2f7d78',16,9);poly(c,[(x+20,y+120),(x+20,y-30),(x+120,y-30)],'8fd6d2',0,.8)
        if 0<=i<3:box(c,372,y-150,120,74,'fff3d6',12,7);label(c,str(3-i),432,y-94,58,'a33b33')
    for i in range(14):
        x=560+(i*197)%1340;y=(i*311-3.1*y0)%1500-200;stroke(c,[(x,y),(x,y+150+190*u)],'ffffff',7,.55)
    hx,hy=1230+7*sin(31*f.t),940+16*u-625*1.02                # the loose cable still hangs on the cabin
    T.rope(c,[(hx+(330*(i/14)**1.4)+46*sin(i*.75-7*f.t)*(i/14),hy-(hy+90)*i/14) for i in range(15)],16,True)
    A.cabin(c,1230+7*sin(31*f.t),940+16*u,1.02,0,.03*sin(9*f.t),dict(t=f.t))
line(G,'c07_n1',S(VA+'+break',V(560,300,640),none,push=1.18,shake=.5,live=dict(drop=0,split=lambda f:f.u(.30,.52),turn=lambda f:3*f.t*(f.p<.3)+.9*(f.p>=.3))),
     S(VA+'+break',V(1190,430,760),none,live=dict(drop=lambda f:.27*f.p),pan=(0,70,1.05)),
     ins(floors,pan=(0,0,1.0),shake=.35),
     S(VA+'+break',V(850,700,1500),none,live=dict(drop=lambda f:.30+.70*f.p),shake=.55,push=1.08),
     S(IN,V(1210,740,1450),lambda f:inside(f),pan=(-60,20,1.10),shake=.35),
     S(VA+'+rescue',V(640,1080,620),none,live=dict(climb=0,swing=lambda f:.16*sin(2.4*f.t)),pan=(330,-300,.33)),
     cues=['the red','one floor','then the','thirty','swinging'])

# ---- the other end
def snake(f,tail,pile=0,amp=66):
    def draw(c):
        for i in range(pile):
            y=1165-i*17;T.rope(c,[(430+178*cos(a*pi/12),y+52*sin(a*pi/12)) for a in range(25)],13,True)
        x0=tail;pts=[(x,1120+amp*sin(x/112)) for x in range(int(x0),1900,22)]
        if not pts:pts=[(x0,1120)]
        pts+=[(1990,1060),(2095,900),(2203,760),(2262,775),(2290,830),(2290,1380)]
        T.rope(c,pts,14,True)
        if not pile:
            x,y=pts[0];x1,y1=pts[1];c.save();c.translate(x,y);c.rotate(__import__('math').atan2(y1-y,x1-x));box(c,-34,-17,46,34,'a7a8a0',8,5);c.restore()
    f.put(1100,draw)
off=dict(cable=False,turn=lambda f:9*f.t)
line(G,'c07_n2',S(SQ,V(620,900,1330),lambda f:(players(f),snake(f,440,max(1,7-int(6*f.p)))),live=off,pan=(90,10,1.06),shake=.25),
     S(SQ,V(1150,890,1900),lambda f:(players(f),gapers(f,look=(.6,.6)),snake(f,440,max(0,3-int(3.4*f.p)))),live=off,pan=(180,20,1.10)),
     S(SQ,V(2170,860,620),lambda f:snake(f,900),live=off,push=1.10,shake=.45),
     S(SQ,V(850,960,1300),lambda f:(gapers(f,look=(.2,.7)),snake(f,330+980*f.p)),live=off,pan=(640,0,1.10)),
     cues=["it's running",'loop','like a'])
def empty(f):
    def mark(c):
        c.set_dash([46,26]);poly(c,[(1560,1040),(2030,1040),(2090,1250),(1500,1250)],None,0) if False else None;c.set_dash([])
        stroke(c,[(1560,1040),(2030,1040),(2090,1250),(1500,1250),(1560,1040)],'ffe39a',11)
        label(c,'CRANE',1795,1175,92,'ffe39a')
        for x in (1610,1960):oval(c,x,1100,46,14,'6b4650',0,.35)
    f.put(5,mark)
line(G,'c07_n3',S(SQ,V(1800,1010,1150),empty,live=dict(cable=True,end=-20,turn=lambda f:9*f.t),push=1.14))

# ---- everybody turns round
def turn(f):
    u=f.u(.18,.55);w=lerp(1.0,-1.0,u)
    gapers(f,((1180,960),(1700,975),(1860,955)),d=-1 if u>.5 else 1)
    for n,x in (('MAYOR',1330),('TEACHER',1530)):
        f.on(n,(x,1080 if n=='MAYOR' else 1045),d=-1 if u>.5 else 1,emo='surprise' if u<.8 else 'happy',look=(.8*w,.1),face_yaw=.55*w,motion_yaw=.9*w)
def stare(f):
    s=[(840,985),(1010,1005),(1180,985),(1360,1005),(1540,985),(760,1105),(935,1130),(1290,1130),(1480,1105),(1650,1130)]
    f.town(s,seed=8,d=lambda i:1 if i%2 else -1,move='idle',emo='smile',look=(0,.05),face_yaw=0,motion_yaw=0)
    f.on('MAYOR',(1110,1150),emo='smile',look=(0,.05),face_yaw=0,motion_yaw=0)
line(G,'c07_n4',S(SQ,V(1420,790,1050),turn,pan=(-70,0,1.05)),S(SQ,V(1150,800,1500),stare,push=1.5),
     S(IN,V(1210,730,1350),lambda f:inside(f,'surprise',.6,1),push=1.12,shake=.2),cues=['and everybody','and from'])

# ---- like a duster
def dragged(f,x,**pose):
    """x hips; the cable runs on to the roller, a clean stripe stays behind him"""
    def stripe(c):
        a=x-900 if x>1000 else 60
        poly(c,[(a,DY-20),(x-60,DY-20),(x-60,DY+24),(a,DY+24)],'f6cfa4',0,.55)
    f.put(6,stripe)
    def draw(c):
        r=keep(f,'BEN',T.drag(c,x,DY,f.t,1,1,**pose))
        y=sorted(r['hands'].values())[1][1]
        T.rope(c,[(x+655,y),(2205,760),(2262,775),(2290,830),(2290,1380)],13,True)
        for i in range(7):
            q=(f.t*1.7+i/7)%1
            oval(c,x-60-480*q+30*sin(i*4),DY+8-70*sin(pi*q)-6*(i%3),20,9,('d93824','ffbe32','ed7025')[i%3],2,1-q*.6)
    f.put(DY,draw)
def runs(f):
    gapers(f,look=(-.3,.4));snake(f,980+190*f.p)
    f.walk('BEN',430,1500,1060,'run',emo='scared',look=(.8,.3))
SPEED=330
line(G,'c07_n5',S(SQ,V(560,800,1050),runs,live=off,track=chase(430,800,lead=130)),
     ins(lambda f,c:(blur(c,'5b7488','d9b98a'),T.cable_grip(c,850+60*f.u(.45,1),540,1,f.u(.05,.35))),shake=.3),
     S(SQ,V(420,850,1150),lambda f:(gapers(f,look=(-.1,.6)),dragged(f,250+SPEED*f.t)),live=off,track=lambda u,T:(250+SPEED*u+190,850),shake=.3),
     cues=['you grab','and it'])
def smug(f):
    f.on('MAYOR',(1420,1010),d=-1,emo='happy',look=(-.6,.6),face_yaw=-.3,arms_front=True,reach={'l':(-.15,-.60),'r':(.10,-.56)})
    gapers(f,((1200,960),(1610,965),(1760,975)),emo='happy',look=(-.5,.6),mouth=.1)
line(G,'c07_y1',S(SQ,V(1370,760,900),smug,live=dict(cable=False),push=1.10))
HX=880
line(G,'c07_b1',S(SQ,V(HX+270,890,860),lambda f:dragged(f,HX+26*f.t,**dict(f.face('BEN','BEN'),emo='scared')),live=off,pan=(60,-8,1.10),shake=.35))
def cries(f,x0=HX+90,**kw):
    q=dict(emo='cry',mouth=.10,look=(.2,-.3));q.update(kw);dragged(f,x0+9*f.t,**q)
def nothing(f):
    m=.55*f.u(.10,.28)*(1-f.u(.55,.78))
    f.on('MAYOR',(1420,1010),d=-1,emo='surprise' if f.p<.7 else 'sad',look=(-.6,.55),face_yaw=-.3,mouth=m,reach={'l':(-.15,-.40),'r':(.15,-.38)})
    gapers(f,((1200,960),(1610,965),(1760,975)),emo='sad',look=(-.5,.6),mouth=0)
line(G,'c07_n6',S(SQ,V(HX+290,900,640),cries,live=dict(cable=False),pan=(20,-6,1.14)),S(SQ,V(1400,720,800),nothing,live=dict(cable=False),push=1.12),cues=['the mayor'])
line(G,'c07_b2',S(SQ,V(HX+350,915,680),lambda f:cries(f,HX+140,**dict(f.face('BEN','BEN'),emo='cry',look=(-.1,-.5))),live=dict(cable=False),pan=(25,-2,1.10)))

# ---- somebody jumps off a ladder
LX,LY=1180,965
def frozen(f):
    players(f);gapers(f,((1330,975),(1460,955),(1590,975),(1720,958),(1850,975),(1970,955)),emo='sad',look=(-.6,.6),mouth=0)
    f.on('MAYOR',(1420,1000),d=-1,emo='sad',look=(-.6,.6),mouth=0,reach={'l':(-.15,-.40),'r':(.15,-.38)})
    f.put(LY-2,lambda c:keep(f,'OMAR',T.on_ladder(c,LX,LY,f.t,-1,.85,rung=4,_mq_air=True,emo='sad',look=(-.4,.8))))
    cries(f,HX+190)
def jumps(f):
    u=f.u(.08,.52);w=f.u(.62,.95)
    f.put(LY-2,lambda c:T.ladder(c,LX,LY,.85))
    gapers(f,((1370,975),(1500,955),(1640,975)),emo='surprise',look=(-.6,-.2))
    def om(c):
        q=u*u;x=LX-50*u-110*w;y=lerp(LY-295,1010,q)-70*sin(pi*u)
        air=u<.97
        keep(f,'OMAR',P.person(c,'OMAR',x,y,f.t,-1,.95,'cheer' if air else 'idle' if w<=0 or w>=1 else 'run',emo='focused',look=(-.5,.5),no_shadow=air,_mq_air=True,tool=False,root_y=0 if air else .10*(1-w),
             **({'ankles':T.arms(-1,(.13,-.11),(-.12,-.05))} if air else {})))
    f.put(1010,om)
RX=1160
def team(f,names,x=RX,sync=True,end=2220,step_=0,knot=False,talk=None,orange=False,**pose):
    def draw(c):
        rigs=[];face=f.face(talk,talk) if talk else {}
        for i,n in reversed(list(enumerate(names))):
            p=dict(emo='focused');p.update(pose)
            if n==talk:p.update(face)
            if f.id in ('c07_n7','c07_o1','c07_n8','c07_n9','c07_n10') and not sync:p['lean']=-.13-.095*sin(5.2*f.t+2.5*i)
            if step_:p['lean']=-.15-.022*sin(2.7*f.T+.8*i)
            r=T.pull(c,n,x-203*i,Y,f.t+(0 if sync else .4*i),1,1,step_,755,False,**{'fx':{'sweat'} if i%3==0 else set(),**p});rigs.append((n,r))
        X=x+160-52*travel(f.T)*(step_!=0)
        if knot:
            T.rope(c,[(-60,755),(X,755)],14);T.rope(c,[(X,755),(end,755)],14,True)
        else:T.rope(c,[(x-203*(len(names)-1)-104-300*(f.id=='c07_n11'),755),(end,755)],14,not orange)
        for n,r in rigs:T.grips(c,r);f.s.rigs[n]=r
        if knot:poly(c,[(X-20,747),(X+22,747),(X+36,858),(X,832),(X-20,858)],'ca3034',4)
    f.put(Y,draw)
held=dict(end=2220,turn=0)
line(G,'c07_n7',S(SQ,V(1210,735,1700),frozen,live=dict(cable=False),push=1.06),S(SQ,V(1180,600,1300),jumps,live=dict(cable=False),push=1.08),
     S(SQ,V(1130,680,1150),lambda f:team(f,['BEN','OMAR'],sync=False),live=held,push=1.16,shake=.3),cues=['and then','and grabs'])
line(G,'c07_o1',S(SQ,V(1080,560,880),lambda f:team(f,['BEN','OMAR'],sync=False,talk='OMAR',look=(.6,.1)),live=held,push=1.10))

# ---- one after another
ALL=['BEN','OMAR','MAYOR','DRUM','TRUMPET1','TRUMPET2','TUBA','LUND']
def bandjoins(f):team(f,ALL[2:7],x=1420,sync=False)
def rakes(f):
    f.put(970,lambda c:T.rake(c,640,850,1,1,.25))
    team(f,['TRUMPET2','TUBA','LUND'],x=1160,sync=False)
def knot(f,c):
    blur(c,'7c5a62','f0c08c');u=f.u(.08,.70);q=6*sin(20*f.t)*(u>.9)
    ring=[(1080+128*cos(a*pi/14),540+92*sin(a*pi/14)) for a in range(29)]
    T.rope(c,[(1205,540),(2000,540)],44,True);T.rope(c,ring,40,True);box(c,1190,500,120,80,'a7a8a0',16,8)
    x=lerp(620,985,u)
    T.rope(c,[(-60,560),(x-150,556+q),(x,540+q)],46)
    if u>.45:T.rope(c,[(x,540),(1010,480),(960,430),(870,470),(900,545)],42)
    if u>.8:
        T.rope(c,[(880,480),(905,600)],42)
        poly(c,[(905,560),(960,565),(985,760),(930,715),(890,765)],'ca3034',6)
    arm(c,-80,1180,x-250,610+q,'3f9a55',170);palm(c,x-250,590+q,6.4,skin='a8714c')
    arm(c,980,1330,lerp(1010,880,u),lerp(850,700,u),'823ba3',160);palm(c,lerp(1010,880,u),lerp(820,670,u),6.4,skin='f3c69e')
def above(f,c):
    """Five hundred, seen from straight above."""
    rect(c,0,0,1920,1080,'e3ab84')
    off_=-1500+1500*f.u(0,1)
    c.save();c.translate(960,540);c.rotate(-.16);z=2.0-.85*f.u(0,1);c.scale(z,z);c.translate(-960,-540)
    for i in range(-14,26):
        x=(i*190+off_)
        stroke(c,[(x,-700),(x,1800)],'c98d6d',7)
        for j in range(-4,10):stroke(c,[(x+95*(j%2),j*190),(x+190,j*190)],'c98d6d',5)
    for i in range(60):
        x=(i*487)%4600-1600+off_;y=(i*331)%1500-250;oval(c,x,y,19,10,('cb5332','ffa333','ffd24a')[i%3],2)
    cols=('f3b635','437c57','cd5052','c0578a','924755','9053af','ee9158');hair=('502728','26181a','af572e','6c3723','d8994c','332221','593628');skin=('aa6946','efbd92','d08b63','985737','f3c69e')
    T.rope(c,[(-2600,540),(4200,540)],26)
    for i in range(-24,42):
        for s in (-1,1):
            x=i*92+46*(s>0)+off_+12*sin(5*f.t+i*1.3+s);y=540+s*76
            if not -500<x<2600:continue
            h=(i*2+(s>0))
            for a in (30,-22):stroke(c,[(x-10+a*.4,y),(x+a+20,540+s*8)],cols[h%7],22);oval(c,x+a+20,540+s*8,14,14,skin[h%5],3)
            oval(c,x,y,34,50,cols[h%7],5);oval(c,x-14,y+s*5,35,35,hair[h%7],5)
            oval(c,x-24,y+s*12-10,9,6,'ffffff',0,.25)
    c.restore()
line(G,'c07_n8',S(SQ,V(980,650,900),lambda f:team(f,ALL[:3],sync=False),live=held,push=1.10),S(SQ,V(1080,670,1350),bandjoins,live=held,pan=(-190,0,1.04)),
     S(SQ,V(850,650,900),rakes,live=held,push=1.10),ins(knot),ins(above,pan=(0,0,1.0)),
     S(SQ,V(1050,690,2100),lambda f:team(f,ALL,x=1420,sync=False,knot=True),live=held,push=1.12),
     cues=['then the band','then mrs','someone','and now','and they'])

# ---- it still slips
def slip(f,c,stop=False):
    rect(c,0,0,1920,1080,'e7b089')
    for x in range(-60,2000,330):stroke(c,[(x,0),(x-60,1080)],'c98d6d',9)
    for y in (170,860):stroke(c,[(0,y),(1920,y)],'c98d6d',8)
    for i in range(9):oval(c,(i*397)%1900,120+(i*233)%900,40,18,('cb5332','ffa333','ffd24a')[i%3],3)
    stroke(c,[(1010,0),(950,1080)],'fff1c4',26)
    if stop:x=lerp(640,980,f.u(0,.22))+5*sin(34*f.t)*(1-f.u(.22,.5))
    else:x=420+1000*(f.p+.045*sin(6*pi*f.p))
    T.rope(c,[(x-1900,540),(x,540)],58);T.rope(c,[(x,540),(x+1900,540)],58,True)
    oval(c,x,540,56,62,'d58a35',8);poly(c,[(x-34,515),(x+34,515),(x+66,760),(x,700),(x-46,765)],'ca3034',7)
    if stop:
        q=f.u(.20,.75)
        for i in range(8):a=i*pi/4;stroke(c,[(x+(130+120*q)*cos(a),540+(130+120*q)*sin(a)),(x+(170+160*q)*cos(a),540+(170+160*q)*sin(a))],'fff6d6',12*(1-q)+.1)
line(G,'c07_n9',ins(slip,shake=.3),S(SQ,V(1000,650,1000),lambda f:team(f,['BEN','OMAR','MAYOR','TUBA'],sync=False),live=held,pan=(-60,0,1.06)),
     S(SQ,V(1230,650,720),lambda f:team(f,['MAYOR','DRUM','TRUMPET1','TUBA'],x=1420,sync=False),live=held,whip=V(830,650,720)),cues=['one pulls',"the drum's"])
def knows(f):
    team(f,ALL[:5],sync=False,emo='surprise' if f.p>.45 else 'sad',look=(lerp(.7,-.8,f.u(.25,.5)),.05),face_yaw=lerp(.6,-.35,f.u(.25,.5)))
line(G,'c07_n10',S(SQ,V(1140,590,760),knows,live=held,push=1.35))

# ---- something that looks really stupid
def mike(f):
    f.walk('BEN',1000,650,852,'run',emo='focused',look=(-.8,.1));f.put(853,lambda c:T.microphone(c,560,852,f.k(852),1,stand=True,height=290))
line(G,'c07_n11',S(SQ,V(1012,600,870),lambda f:team(f,ALL[:3],sync=False,emo='focused',look=(-.6,.5),face_yaw=-.2),live=held,push=1.05),
     ins(lambda f,c:(blur(c,'5b7488','d9b98a'),T.cable_grip(c,850,540,1,1-f.u(.15,.5),tail=True))),
     S(SQ,V(700,690,1000),mike,live=dict(cable=False),pan=(-90,0,1.12)),TING(hold=True),DOOR(push=1.06),cues=['you let','you take','and your','and right'])
line(G,'c07_b3',DOOR(push=1.12))
SUNNY=dict(tod='day')
line(G,'c07_n12',TING(),ROPE(rescue=True,push=1.10),ins(lambda f,c:slip(f,c,True)),cues=['five hundred','and the'])

# ---- ting. one step back
def ringer(f):
    age,b=since(f.T)
    f.put(1010,lambda c:keep(f,'BEN',T.ting(c,1180,1010,f.t,1,.78,beat=b,ring_u=min(1,age/.6),scarf=True,emo='focused',look=(.5,.5))))
    f.put(1012,lambda c:T.microphone(c,1340,1010,.78,-1,stand=True,height=325))
def boots(f):team(f,['OMAR','MAYOR','DRUM','TRUMPET1'],step_=step(f.T),knot=True)
RED=[P.FIFTY[4]]+[P.FIFTY[i] for i in (1,2,3,5,6,7,8,9)]
def big(f):team(f,['OMAR','MAYOR']+RED[:2],step_=step(f.T),emo='focused',knot=True)
def reds(f):team(f,RED,x=1560,step_=step(f.T),orange=True)
sun=dict(end=2220,balloon=False,turn=lambda f:travel(f.T)*52/70)
line(G,'c07_n13',TING(),S(SUN,V(980,945,700),boots,live=sun,pan=(-60,0,1.04)),S(SUN,V(1230,765,720),ringer,live=MIC,push=1.10),
     S(SUN,V(1010,690,1150),boots,live=sun,pan=(-60,0,1.05)),S(SUN,V(770,800,700),big,live=sun,tilt=-235),
     S(SUN,V(1130,650,1500),reds,live=sun,pan=(-260,20,.96)),ROPE(rescue=True,push=1.12),cues=['one step','ting','one more','and somebody','then forty','for the'])

# ---- out of the fog
CAB=VA+'+mist'
def cab(f):return lift(f.T,.92)-A.lift(3,.92)
line(G,'c07_n14',TING(),S(VA+'+rescue',V(760,790,1300),none,live=dict(climb=lambda f:step(f.T),swing=lambda f:.05*sin(2*f.t)),pan=(-60,-200,1.15)),
     S(IN,V(1330,770,900),lambda f:inside(f,'surprise',.35,0,pip=dict(emo='happy',move='cheer'),rosie=dict(emo='happy')),push=1.10),
     S(SUN,V(1230,755,660),ringer,live=MIC,push=1.08),
     S(IN,V(985,590,760),lambda f:inside(f,'smile',.25,0,rosie=dict(emo='smile',look=(.6,.3),mouth=.2)),push=1.12),cues=['the red','you can','ting','you can'])

# ---- the old rope
DOCK='we_square:day+dock'
def tears(f,c):
    blur(c,'7c5a62','f0c08c');T.fray(c,960+4*sin(31*f.t),540,2.1,.15+.75*f.u(.05,.95))
def eyes(f):ringer(f)
def breathe(f):
    q=.5-.5*cos(2*pi*f.t/2.1)
    team(f,['OMAR','MAYOR','DRUM'],step_=step(f.T),knot=True,emo='focused',shrug=.035*q,mouth=.12*q,look=(.6,-.1))
line(G,'c07_n15',S(DOCK,V(1790,690,1700),none,live=dict(height=-A.lift(1,.96),cable=False),push=1.12),ins(tears,push=1.16),
     TING(hold=True),S(SUN,V(1215,735,470),eyes,live=MIC,push=1.10),S(SUN,V(960,665,980),breathe,live=sun,push=1.10),
     cues=['the old',"you've",'so you',"everybody's"])
line(G,'c07_r1',S(IN,V(985,600,820),lambda f:inside(f,'surprise',.2,0,rosie=dict(f.face('ROSIE','ROSIE'),emo='surprise',look=(.6,.2))),push=1.14))
line(G,'c07_n16',S(DOCK,V(1800,670,1500),none,live=dict(height=lambda f:-A.lift(1,.96)*(1-f.u(.08,.55)),cable=False),shake=.35,push=1.06,transition='out'))

# Looked at every one: the cabin floor is the set's own spot; he is dragged on his belly (no steps wanted, legs leave the close pictures);
# whip, tilts and pushes pass heads on purpose; the pullers' feet step inside T.pull with the strike.
WAIVE={'LOOKALIKE':{'c07_n7_01'},'FEET_OFF_FLOOR':{'c07_n1_05','c07_n4_03','c07_n14_03','c07_n14_05','c07_r1_01','c07_n8_06'},'SLIDE_NO_STEPS':{'c07_n5_03','c07_n13_02','c07_n13_04','c07_n13_05','c07_n13_06'},
       'EDGE_CUT':{'c07_n6_01','c07_b2_01','c07_n10_01','c07_n13_05'},'HEAD_EDGE':{'c07_n9_03','c07_n10_01','c07_n13_05','c07_n14_03'},'CUT_JUMP':{'c07_n9_03'}}
# After the full check, looked at in large pictures: heads touch the edge for 1-3 frames of a whip, a run or a shake; short bubble tails;
# everybody pulls or falls together, so arms and places change at the cut; 14 frames of one far helper twice in a moving crowd.
for _r,_s in {'HEAD_EDGE': ['c07_n8_06'], 'BUBBLE_FLIP': ['c07_b1_01', 'c07_b2_01'], 'TAIL_BEHIND': ['c07_b2_01'], 'CUT_GONE': ['c07_n13_05', 'c07_n13_06', 'c07_n7_02', 'c07_n8_03', 'c07_y1_01']}.items():WAIVE[_r]=set(WAIVE.get(_r,()))|set(_s)
