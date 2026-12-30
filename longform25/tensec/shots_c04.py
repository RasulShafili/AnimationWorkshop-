"""Friday. From crowd noise to the stillness at the jetty."""
from ts_kit import *
G=globals()
fair='ts_fair:dusk'
road='ts_street:dusk+run'
lake='ts_lake:dusk'
def stall(v,paint,**kw):
    return S(fair,v,paint,live=dict(table=False),**kw)
def ida(f):
    f.walk(P.TOWN[0],937,718,1130,d=-1,emo='surprise')
    f.on('IDA',(1448,1130),d=-1,reach={'l':(-.32,-.68+.16*f.u(.21,.44))},emo='happy',arms_front=True)
def prize(f):
    def draw(c):
        box(c,930,790,922,414,'8f4662',75,6)
        for x in (878,1722):box(c,x,950,173,260,'d35c60',63,6)
        T.bear(c,1380,1140,1.7)
    f.put(1195,draw)
    f.on('BEN',(703,1270),look=(1,-.46),k=1.48)
line(G,'c04_n1',WHEEL('dusk',lamps=lambda f:f.u(),transition='in'),
     S(fair,V(1192,872,1420),ida,shake=.43),
     stall(V(954,830,1610),prize,pan=(398,0,1)),cues=['iron ida','if you beat'])
def warning(f):
    f.on('OMAR',(948,1130),'talk',look=(1,-.76+f.u()),head=.13*sin(f.p*15))
line(G,'c04_o1',WATCH('8:00',wrist=True,dlg=False),stall(V(1060,770,720),warning),cues=["there's"])
places=[(586,1080),(798,1050),(1010,1077),(1220,1054),(1420,1070),(1631,1053),(1870,1082)]
def ring(f):
    f.town(places,d=lambda i:1 if i<3 else -1,look=(0,1))
    def hands(c):
        for j in (-1,1):
            arm(c,1200+677*j,1390,1200+j*400,1184,'2875c7',64)
            palm(c,1200+j*400,1184,1.7)
    f.put(1560,hands)
def laugh(f):
    f.on('BEN',(855,1130),emo='sad' if f.p>.54 else 'neutral',look=(1,0))
    f.on(P.TOWN[2],(1555,1130),d=-1,emo='happy',reach={'l':(-.29,-.48)},arms_front=True)
    def cone(c):
        stroke(c,[(1410,936),(1410,832)],'fce0a4',10)
        for i in range(8):oval(c,1410+43*sin(i),832+43*cos(i),46,46,'ffa4ba',1)
    f.put(1150,cone)
line(G,'c04_n2',stall(V(1200,880,1580),ring),stall(V(1489,808,804),laugh,whip=V(875,798,734)),POCKETS(out=True),cues=['and somebody','so you'])
def floss(c,front=False):
    for i in range(13):
        oval(c,1470+i*45,1154-49*sin(i*.26)+(58 if front else -30),69,61,'ffb5cb' if front else 'f68fb0',2)
def crowd(f,cheer=False):
    f.town(places,move='clap' if cheer else 'idle',d=lambda i:1 if i<3 else -1,emo='happy' if cheer else 'neutral')
def match(f,won=False):
    crowd(f,won)
    u=1 if won else f.u(.48,.88)
    def draw(c):
        floss(c)
        if not u:P.wrestle(c,1180,1190,f.t,k=1.1,u=f.u(.12,.48))
        else:
            # Keep the exact table, winner and empty chair as Ida leaves it.
            P.wrestle(c,1180,1190,f.t,k=1.1,u=1,released=True,ben=dict(emo='happy'))
            x=1338+390*u;y=1190-160*sin(pi*u)+50*u
            pose=M.sit(f.t,-1,'IDA')
            if won:pose.update({k:v for k,v in M.pose('clap',f.t,-1,'IDA').items() if k in ('reach','elbows','arms_front','la','ra')})
            pose.update(emo='happy' if won else 'surprise',lean=.28*sin(pi*u),no_shadow=True)
            K.draw(c,'IDA',x,y,pose,f.t,1.1)
        floss(c,True)
    f.put(1300,draw)
line(G,'c04_n3',CLAP(),stall(V(1180,856,1420),match,pan=(330,0,1),shake=.87),cues=['three seconds'])
def pride(f):
    crowd(f,True)
    f.put(1200,lambda c:P.wrestle(c,1180,1190,f.t,k=1.1,u=1,released=True,ben=dict(emo='happy',lean=.36-.29*f.u(.05,.88),face_yaw=.12)))
line(G,'c04_n4',stall(V(1275,871,1950),lambda f:match(f,True)),stall(V(1067,862,585),pride,push=1.17),cues=['for you'])

def gait(who,move,t,k=1):
    return K.height(who,k)*(M.pose(move,t,1,who)['travel']-M.pose(move,0,1,who)['travel'])
def carry(f):
    f.put(1160,lambda c:P.bear(c,550+gait('BEN','walk',f.t*.74),1160,f.t*.74,move='walk'))
    def clock(c):
        oval(c,1630,1096,106,18,'995742',0)
        box(c,1601,557,58,534,'285453',10,6)
        box(c,1562,1051,136,48,'285453',12,6)
        box(c,1582,1034,96,19,'e6a148',6,4)
        box(c,1446,483,368,184,'285453',46,8)
        box(c,1462,499,336,152,'ffdf8c',32,5)
        label(c,'20:40',1630,612,108,'403347')
        oval(c,1630,462,25,25,'ffbf52',5)
    f.put(1096,clock)
def van(c,x,y,k,distance,sink=0):
    T.van(c,x,y,k,-1,-distance/(88*k),sink,driver=True)
def roll(f):
    def pier(c):
        for x in (1060,1160,1260,1360):
            box(c,x,566,11,53,'75403a',2,2)
        box(c,1048,568,346,20,'a66c54',3,3)
        for x in range(1050,1390,18):
            box(c,x,564,17,12,'deaa79',1,1)
        travel=82*f.u(.48,1)
        van(c,1160+travel,569,.174,travel)
    f.put(630,pier)
    f.put(1300,lambda c:P.bear(c,468+gait('BEN','walk',f.t*.48)*1.32,1250,f.t*.48,k=1.32,move='walk'))
def tyre(f):
    f.put(1110,lambda c:van(c,500+420*f.p,1110,1,420*f.p))
line(G,'c04_n5',S(fair,V(1150,883,1680),carry,live=dict(table=False,bulbs=.38)),
     S('ts_street:dusk+down',V(990,915,1680),roll,pan=(54,0,.98)),
     S(lake,V(934,990,794),tyre,pan=(328,0,1)),cues=['and at','starts to roll'])
def hatch(f):
    f.on('BELL',(1070,1120),d=-1,look=(-1,.3+f.u()),emo='neutral')
    def frame(c):
        for i in range(12):box(c,404+i*110,356,110,191,'fff3cb' if i%2 else 'e94657',22)
        for x in (390,1610):box(c,x,380,120,743,'fff0c9')
        box(c,387,919,1420,370,'fff0c9')
        box(c,439,901,1257,40,'71bcac')
        for i in range(3):box(c,607+156*i,827,151,74,['eb9989','fff2b4','81b695'][i],16)
    f.put(1200,frame)
def sauce(f,c):
    grad(c,0,0,1920,1080,'714151','ffca90')
    for i,col in enumerate(['e88291','ffebad','80c7a5']):
        x=370+566*i
        box(c,x-249,90,515,493,'ecdfcc',68,10)
        for j in range(12):oval(c,x-146+147*(j%3),189+101*(j//3),99,79,col,3)
    rect(c,0,611,1920,490,'8dbcb9')
    x=484+974*f.u()
    box(c,x-219,664,426,270,'592e39',106,7)
    box(c,x+159,740,121,118,'e74843',21,7)
    box(c,x-123,691,201,217,'ffdb8b',12)
    label(c,'CHOC',x-21,819,54)
    arm(c,-133,1170,371+581*f.u(.2,1),949,'fff4d4')
    palm(c,371+581*f.u(.2,1),949,6,skin='985739')
line(G,'c04_n6',S(lake,V(1079,723,1170),hatch),ins(sauce,pan=(116,0,1.04)),cues=["and he's looking"])

def bolt(f):
    t=max(0,f.p-.48)*f.s.length*.94
    def draw(c):
        if f.p<.48:P.bear(c,655,1095,f.t,drop=f.u(.03,.38),emo='surprise')
        else:
            T.bear(c,946,1095)
            P.person(c,'BEN',655+gait('BEN','run',t),1095,t,1,1,'run',emo='shock')
    f.put(1200,draw)
def downhill(t,absolute):
    from filmkit import core,film
    shot=core.registry().at(round((absolute-t)*film.current().fps))
    return chase(655,840,speed=.94,t0=.48*shot.duration,lead=140)(t,absolute)
def dry(f,jetty):
    def draw(c):
        x=513+1336*f.u()
        # T.clap touches over .37..49. Start subsequent strokes at rebound.
        centre=.54 if jetty else f.p-f.word('clap',1)/f.s.length
        second=f.p>centre-.16
        if second:
            u=.18916+.81084*clamp((f.p-centre+.11)/.37)
        else:
            u=clamp(f.p*7.2)
        T.clap(c,x,871+22*sin(f.p*8*pi),u,1.13,False)
    f.put(1800,draw)
def dash(j):
    return S(lake if j else road,V(513,871,1000),lambda f:dry(f,j),pan=(1336,0,1))
line(G,'c04_n7',S(road,V(795,840,1180),bolt,track=downhill,parallax='lamp'),
     dash(False),dash(True),cues=['you clap','you clap all'])

def sinking(f):
    def draw(c):
        x=909+938*f.u(0,.71)
        v=f.u(.43,.89)
        van(c,x,1095,.87,x-909,v*.41)
        for i in range(20):
            a=i*2.4
            u=f.u(.42,.88)
            r=(8+i%6)*sin(pi*u)
            if r>0:oval(c,1680+(240+290*u)*cos(a),1090-(143+242*sin(i)**2)*sin(pi*u),r,r*1.7,'b7f5fb',0,.88)
        if v:
            for i in range(3):
                oval(c,1826,1095+21*i,(485+42*i)*v,16*v,'95e3e5',0,.52-i*.12)
    f.put(1200,draw)
line(G,'c04_n8',S(lake,V(1200,713,2390),sinking,pan=(0,0,1.06)))
def drops(c,x,y,p):
    for i in range(4):
        u=(p*2+i*.25)%1
        oval(c,x+9*sin(i),y+u*177,4,8,'b3ecee',1,1-u)
def emerge(f):
    def draw(c):
        u=f.u(.04,.87)
        c.save();c.rectangle(0,0,2400,1110);c.clip()
        T.van(c,1847,1095,.87,-1,-938/(88*.87),.41+.35*u)
        # Pull against the end plank. Feet remain below the surface until
        # both knees clear the pier, then he stands up on the boards.
        x=1500-366*f.u(.43,.76)
        y=1465-216*f.u(.01,.41)-149*f.u(.41,.58)
        z=f.u(.16,.47)-f.u(.7,.96)
        h=K.height('BELL')
        dx=(1354-x)/h
        reach={'l':(min(-.108,dx),min(-.31,(1059-y)/h))}
        P.person(c,'BELL',x,y,f.t,-1,1,emo='sad',lean=-.37*z,no_shadow=True,
                 arms_front=True,motion_yaw=-.08,face_yaw=-.71,root_y=.09*z,reach=reach,elbows={'l':(-.16,-.46)})
        if f.p<.64:
            oval(c,1506,1100,153,12,'a8dce8',0,.74*(1-f.u(.4,.64)))
        c.restore()
    f.put(1140,draw)
def hat(f,speak=False):
    if speak:
        f.on('BELL',(1130,1100),'talk',-1,emo='sad',look=(-1,.25))
        def drip(c):
            u=f.u(.61,.97)
            if 0<u<1:oval(c,1039,644+200*u*u,5,9,'bcf3ff',1,1-u*u)
        f.put(1400,drip)
        return
    z=f.u(.15,.47)-f.u(.7,.92)
    def brim(c,r):
        x,y=r['hands']['r']
        T.cap(c,x-64,y-17,.7,.19+.24*z)
        P.grip(c,r,'r')
        drops(c,x-137,y-22-26*z,f.p)
    f.on('BELL',(1130,1100),d=-1,cap=False,motion_yaw=0,face_yaw=-.54,after=brim,arms_front=True,
         emo='smile',look=(-1,.25),reach={'r':(.159,-.965-.038*z)},
         elbows={'r':(.30,-.745)})
def plaque(f,c):
    grad(c,0,0,1920,1080,'335879','152948')
    y=445+774*f.u(.31,1)
    box(c,0,y-350,1920,735,'f4e7ba',14,8)
    box(c,368,y-211,1192,426,'b74249',96,12)
    label(c,'BELL’S ICE CREAM',957,y-53,84,'fff4cf')
    label(c,'40 YEARS',957,y+120,147,'ffdb7b')
    rect(c,0,0,1920,1080,'256184',.23+.54*f.u())
    for i in range(12):oval(c,(i*659)%1900,950-767*f.p+94*sin(i),17,19,'b1eeee',1,.51)
def still(f):
    f.on('BEN',(708,1100),emo='sad',motion_yaw=.08,arms_front=True,
         reach={j:(s*(.023+.117*f.u(.08,.42)),-.56) for j,s in zip('lr',(-1,1))})
    f.on('BELL',(1225,1190),d=-1,emo='sad')
line(G,'c04_n9',S(lake,V(1424,907,1270),emerge,pan=(0,0,1.06)),
     S(lake,V(1110,744,741),hat,pan=(0,0,1.06)),ins(plaque,locked=True),
     S(lake,V(870,772,913),still,pan=(45,0,1.04)),cues=["he's wet",'he had','he looks'])
line(G,'c04_y1',S(lake,V(1000,770,734),lambda f:hat(f,True),pan=(0,0,1.06)))

def pair(f,helping=False):
    x=866 if helping else 708
    y=1100
    f.on('BELL',(1130,y),d=-1,emo='sad',look=(-1,.35))
    z=f.u(.12,.77)
    f.on('BEN',(x,y),emo='sad',face_yaw=.66,look=(1,.51),arms_front=True,motion_yaw=.58 if helping else 0,
         elbows={} if helping else {'r':(.185,-.445),'l':(-.185,-.445)},
         reach={'r':(.28+.13*z,-.56),'l':(.27+.13*z,-.45)} if helping else
               {'r':(.21,-.56+.24*z),'l':(-.14,-.56+.24*z)})
    f.put(1236,lambda c:T.bear(c,208,1147,.91))
def ribbon(f,c):
    wood(c)
    z=f.u(.22,.95)
    T.bear(c,959,1387-223*z,5)
    # Prize tag folds behind the plush as the bow comes up.
    T.at(c,884,642-223*z,1,1,-.38+.47*z)
    c.scale(1,max(.002,1-z))
    box(c,-212,0,424,157,'ffde71',22,8)
    label(c,'1st PRIZE',0,108,69)
    c.restore()
    arm(c,1940,1301,1147,591-223*z,'2774c1')
    palm(c,1147,591-223*z,7)
line(G,'c04_n10',S(lake,V(785,888,1550),pair,pan=(0,0,1.06)),ins(ribbon,locked=True),
     S(lake,V(816,822,1530),lambda f:pair(f,True),pan=(0,0,1.06),transition='out'),cues=['no more prizes','from now on'])

# The whip deliberately sweeps the lens across Ben's edge for one frame
# between the laughing teen and the settled reaction close-up.
WAIVE={'HEAD_EDGE':{'c04_n2_02'}}
# Bell rides inside the moving van. His clipped cab rig follows the vehicle
# above open water, then climbs out through the window beyond the pier.
WAIVE['SLIDE_NO_STEPS']={'c04_n5_02','c04_n5_03','c04_n8_01','c04_n9_01'}
# Bell is seated in the distant van on the pier beyond the downhill walk zone.
WAIVE['FEET_OFF_FLOOR']={'c04_n5_02','c04_n8_01','c04_n9_01'}
