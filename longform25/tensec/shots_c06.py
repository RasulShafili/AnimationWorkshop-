"""Sunday. The two missing minutes."""
from ts_kit import *
import tensec_shots_c05 as show
G=globals()
STEPS='ts_tower:storm'
FAIR='ts_fair:night+closing'
def waiting(f):
    alone=f.id=='c06_n1'
    thinking=f.id=='c06_n2'
    def lap(c,r):
        show.held(c,r,.38)
    f.sit('BEN','ben',d=1,over=dict(emo='focused' if thinking and f.p>.78 else 'sad',face_yaw=.49,
        look=(.71,.45-.96*f.u(.74,.91) if thinking else .46-.7*f.u()),lean=.13-.14*f.u(),arms_front=True,reach={'r':(.12,-.45),'l':(-.1,-.31)}),after=lap)
    if alone and f.s.shot.action.endswith('1'):
        for j in range(3):
            f.walk(P.TOWN[6+j],105+j*214,2190,1240+j*33,speed=.78,k=1.08)
    elif not alone:
        def paper(c,r):
            x,y=r['hands']['l']
            box(c,x-72,y-81,145,90,'fff3c8')
            label(c,'86,390',x,y-24,31,'543345')
        f.sit('OMAR','omar',d=-1,over=dict(emo='sad' if f.id=='c06_o2' else 'smile',
            **(dict(mouth=.3+.25*sin(24*f.p)) if f.id=='c06_o1' else {}),
            look=(-.74,.6*sin(pi*f.p)),lean=-.12*sin(pi*f.p),face_yaw=-.5),after=paper)
    if thinking:
        def ticks(c):
            for i in range(4):
                a=-.66+i*.41
                if i/4<f.p<i/4+.21:stroke(c,[(1056+124*sin(a),825-124*cos(a)),(1056+157*sin(a),825-157*cos(a))],'fff5be',9)
        f.put(1150,ticks)
line(G,'c06_n1',S(STEPS,'wide',waiting,transition='in',live=dict(flags=lambda f:1-f.u(),lamps=lambda f:1-f.u()),tilt=102),
     S(STEPS,V(879,863,851),waiting,live=dict(lamps=0)),cues=['you sit'])
def planner(f,c):
    wood(c,'675167','b47f76')
    box(c,588,102,1080,898,'fff3cc',28)
    for i in range(11):box(c,556,170+74*i,85,24,'926353')
    T.ticket(c,364,701,1.41)
    for s,y in [('86,400',320),('− 10',513),('86,390',774)]:
        label(c,s,1150,y,164,'38364c' if y!=774 else 'ac4044')
    stroke(c,[(772,568),(1510,568)],'394252',10)
    arm(c,1950,1030,1506,864-47*sin(pi*f.p),'409859')
    palm(c,1506,864-47*sin(pi*f.p),skin=DARK)
line(G,'c06_o1',S(STEPS,V(1190,869,1020),waiting,dlg=False,live=dict(lamps=0)),ins(planner,dlg=False),cues=['eighty'])
line(G,'c06_b1',S(STEPS,V(1155,763,689),waiting,live=dict(lamps=0)))
line(G,'c06_o2',S(STEPS,V(1250,747,788),waiting,live=dict(lamps=0)))
line(G,'c06_n2',S(STEPS,V(1100,805,917),waiting,live=dict(lamps=0)),S('ts_street:night+run',V(1250,870,1340),
     lambda f:f.walk('BEN',2070,297,1095,'run',k=1,emo='focused'),track=chase(2070,870,k=1,end=297,d=-1,lead=-118),parallax='lamp'),cues=['then you get'])
def backstage(f):
    first=f.s.shot.action.endswith('1')
    f.put(940,show.props)
    def stack(c):
        for i in range(3):
            y=962-32*i
            for x in (1631,1774):stroke(c,[(x,y),(x,y-221)],'483245',11)
            box(c,1618,y-136,172,27,'c44653')
            box(c,1618,y-228,172,72,'b84848')
    f.put(950,stack)
    f.on('BELL',(1514,1004),d=1,k=1,emo='sad',face_yaw=.46 if first else -.46+.18*sin(4*pi*f.p),look=(-.62,-f.u()),
         motion_yaw=.21,elbows={'r':(.209,-.45)},reach={'r':(.28,-.48-.22*f.u())},arms_front=True)
    if first:f.walk('BEN',470,1130,1004,k=1,emo='sad')
    else:f.on('BEN',(1130,1004),k=1,emo='sad',look=(.72,-f.u()))
def up(f):
    f.on('BELL',(746,1095),k=1,view='back',reach={'r':(.34,-.74)})
    f.on('BEN',(1070,1095),view='back',k=1)
line(G,'c06_n3',S(show.DARKROOM,'wide',backstage,live=dict(bulbs=lambda f:.28*(1-f.u()))),
     S(show.DARKROOM,V(1310,792,1055),backstage),S('ts_street:night+up',V(1170,875,1660),up,tilt=-489),
     cues=['mr bell','she wanted'])
riders=dict(crowd=True,rosie=0)
def roofs(f):
    f.on('BEN',(641,1260),k=1,view='back',look=(.67,-.67))
line(G,'c06_n4',S('ts_wheel:night+roofs',V(1200,876,1700),roofs,tilt=-480,live=dict(riders=riders,rot=lambda f:-.125*(1-f.u()))),
     S('ts_wheel:night+top',V(1200,791,1940),lambda f:None,live=dict(riders=riders,rot=0),push=1.16),cues=["she's in"])
def grass(c):
    oval(c,1220,1136,483,65,'76814c',0)
    for i in range(43):
        x=858+i*17;y=1141+25*sin(18*i)
        stroke(c,[(x,y),(x-6,y-10-5*sin(i))],'afae65',4)
    oval(c,1216,1137,146,19,'63494b',0)
def bolt(f):
    fall=f.id=='c06_n5' and f.s.shot.action.endswith('2')
    measure=f.id=='c06_n5' and not fall
    a=f.u(.48,.65) if fall else 1
    b=sin(pi*f.u(.65,.84)) if fall else 0
    f.put(1052,grass)
    if not measure:f.on('BEN',(985,1130),k=1,emo='shock',look=(.67,.96))
    f.put(1151,lambda c:T.bolt(c,1215,1104-1240*(1-a*a)-42*b,1.38,1.33*(1-a)+.17*b))
    if measure:
        def sleeve(c):
            y=1033-34*(1-f.u())
            arm(c,733,y,1298,y,'2879dc',52)
            palm(c,1298,y,1.51)
            box(c,1223,y-29,50,58,'2065b5')
        f.put(1210,sleeve)
    if f.id=='c06_n6':
        def tool(c,r):
            x,y=r['hands']['r']
            u=f.u(.63,.91)
            T.spanner(c,x+82*u,y+(1120-y)*u*u,1,.85+.72*u)
        f.on('SPANNER',(1460,1130),d=-1,k=1,look=(-.54,.98-1.97*f.u(.48,.63)),emo='shock',after=tool,
             motion_yaw=.08,reach={'r':(.24,-.43)},arms_front=True)
line(G,'c06_n5',S('ts_tower:night+clock',V(745,575,1990),lambda f:None,live=dict(minute=-2)),
     S(FAIR,V(1090,812,951),bolt,whip=V(1127,1080,751),shake=.65),S(FAIR,V(1205,1061,491),bolt),
     cues=['and next',"it's a bolt"])
def hub(f):
    a=f.u(.39,.95)
    f.live(stand=False,rot=.27*f.u(),x=1200+206*a,riders=riders)
    def socket(c):
        for d in (-1,1):
            stroke(c,[(1200,685),(1200+d*516,1400)],'3c3249',172)
            stroke(c,[(1200,685),(1200+d*516,1400)],'398278',139)
        oval(c,1200,685,183,183,'e58a53',14)
        oval(c,1200,685,111,111,'45334a',9)
        oval(c,1224,670,82,82,'221c38',0)
    f.put(50,socket)
def leave(f):
    u=f.u(.1,.97)
    x=891+991*u
    f.live(x=x,y=622,r=524,stand=False,rot=.27+(x-891)/524,riders=riders)
    def fork(c):
        for d in (-1,1):
            for w,col in [(65,'352943'),(49,'20786b'),(17,'fff1c6')]:
                stroke(c,[(891,622),(891+d*289,1174)],col,w)
        oval(c,891,622,44,44,'e6955d')
        oval(c,891,622,27,27,'332942')
        P.person(c,'SPANNER',424,1188,f.t,1,.148,emo='shock',look=(.72,-.89))
    f.put(21,fork)
line(G,'c06_n6',S(FAIR,V(1298,873,1550),bolt,pan=(78,0,.95)),
     S('ts_wheel:night+hub','wide',hub,shake=.6),S('ts_wheel:night+whole','wide',leave,pan=(110,0,.94),transition='out'),
     cues=['and the big','and leaves'])

# The tilt leaves Ben below the frame to reveal the crown. The whip
# deliberately leaves his head to frame the falling bolt beside his feet.
WAIVE={'HEAD_EDGE':{'c06_n4_01','c06_n5_02'},'EMPTY_EDGE':{'c06_n4_01'}}
