"""July. Three attempts at being useful."""
from ts_kit import *
G=globals()
garden='ts_home:day+garden'
ditch='ts_park:day+ditch'
pine='ts_park:day+forest'
stairs='ts_stairs:day'
stage='ts_stage:day'
ink='493547'

def plan(f,c,detail=False):
    wood(c)
    box(c,268,90,1384,900,'fff8df',25,6)
    for i in range(12):stroke(c,[(300,180+i*67),(1620,180+i*67)],'c6d9cf',3)
    oval(c,717,518,345,345,'fffbec',7)
    for i in range(60):
        a=i*pi/30
        stroke(c,[(717+r*sin(a),518-r*cos(a)) for r in (310 if i%5==0 else 327,342)],ink,5)
    label(c,'86,400',717,550,136)
    stroke(c,[(717,303),(717,172)],'df4739',10)
    x=1140 if detail else 717+530*(1-f.u(0,.53))
    y=421+9*sin(4*pi*f.p) if detail else 170+130*f.u(.54,1)
    if detail:
        box(c,1130,248,380,173,'fff4c4',5,8)
        label(c,'10 SEC',1320,355,86)
        box(c,x-180,y,675,100,'f5bd53',7)
        for i in range(31):stroke(c,[(x-150+i*20,y),(x-150+i*20,y+22+i%2*14)],ink,4)
        T.watch(c,692,526,'10.00',2.8)
    else:
        stroke(c,[(x,y),(x+440,y+210)],'ef9232',32)
    arm(c,1950,850,x+326,y+150,'358855')
    palm(c,x+326,y+150,6,skin=DARK)

def friends(f):
    f.on('BEN',(937,1130),emo='happy',look=(1,.2))
    f.on('OMAR',(1400,1130),d=-1,look=(-.5,1),reach={'r':(-.16,-.44)})
    f.put(1200,lambda c:(box(c,570,934,1220,320,'ad613d'),box(c,560,880,1240,70,'ecac65'),box(c,1090+16*f.u(),860,300,25,'ffdb65')))
line(G,'c03_n1',ins(plan,transition='in'),ins(lambda f,c:plan(f,c,True),push=1.15),
     S(garden,V(1170,769,1100),friends),cues=['and omar','very carefully'])

def auto(f,phase):
    def draw(c):
        lift=[f.u(.05,.83),1,1-f.u(0,.36)][phase]
        turn=[0,f.u(.16,.86),1][phase]
        P.car(c,1250,1160,f.t,k=1,turn=turn,lift=lift)
        if phase==1:T.count(c,1250,612,4,1.3)
        if phase==0:
            for i in (0,1,2,6,7,8):
                x=960+i*73;y=1140-351*lift
                stroke(c,[(x,y),(x-12,y+45),(x-7,y+65+17*sin(i))],'809635',6)
    if phase==2:
        f.put(100,lambda c:[stroke(c,[(x,963),(x-98,1330)],'fff7dc',18) for x in (657,1870)])
        f.on('OMAR',(1990,1150),d=-1,look=(-1,1),reach={'r':(-.25,-.38)})
        f.put(1200,lambda c:box(c,1720,967,244,26,'ffd345'))
    f.put(1160,draw)
line(G,'c03_n2',S(ditch,V(1350,781,2040),lambda f:f.walk('BEN',738,1250,1160,k=1),live=dict(car=True)),
     S(ditch,V(1250,880,1720),lambda f:auto(f,0),tilt=-129),
     S(ditch,V(1130,778,1740),lambda f:auto(f,1),pan=(223,-40,1)),
     S(ditch,V(1320,848,2070),lambda f:auto(f,2),shake=.35),cues=['you lift','there are','now'])

def tree(c,x,y,k,a=0):
    T.at(c,x,y,k,1,a)
    box(c,-346,-31,787,62,'996043',17,6)
    for i in range(10):
        oval(c,387+104*sin(i*2.4),104*cos(i*2.4),94,91,('277953','40964e','7ebb46')[i%3],3)
    c.restore()
def sky(f,c):
    grad(c,0,0,1920,1080,'3aaddc','fffbc2')
    halo(c,972,470,600,570,'fffdda',.94)
    tree(c,960,435+176*(2*f.p-1)**2,.055+1.25*(2*f.p-1)**4,5*f.p)
def escape(f):
    x=1050
    f.walk('BEN',x,1940,1160,'run',speed=.47,k=1,emo='surprise')
    f.walk('OMAR',1360,2200,1130,'run',speed=.47,k=1,emo='surprise')
    f.put(990,lambda c:(oval(c,825,1150,550,52,'37263f',0,.3,False),
        tree(c,730,-220+1190*f.u(.42,.84),1,.06),T.count(c,1250,1190,4,.92)))
line(G,'c03_n3',S(pine,V(1260,888,1920),lambda f:(f.walk('BEN',847,1150,1160,k=1),f.on('OMAR',(1920,1130),d=-1),f.put(1180,lambda c:tree(c,1140,984,1)))),
     S(pine,V(1250,840,1640),lambda f:f.put(1160,lambda c:P.throw(c,1150,1160,f.t,u=f.p)),tilt=-365),
     ins(sky),S(pine,V(1210,838,1970),escape,track=chase(1050,838,speed=.47,end=1940),shake=.84),
     cues=['you throw','it goes','you and omar'])

def upstairs(f):
    def arrow(c):
        box(c,985,260,219,114,'297466',15)
        label(c,'3',1139,352,102,'fff6d1')
        stroke(c,[(1016,340),(1082,286),(1082,327),(1082,286),(1037,286)],'fff6d1',11)
    f.put(6,arrow)
def climb(f):
    upstairs(f)
    u=f.u()
    h=K.height('BEN')
    clock=794*u/(M.pose('walk',1,1,'BEN')['travel']*h)
    stride=M.pose('walk',clock,1,'BEN')
    x=421+h*stride['travel']
    y=max(830,1270-44*(x-91)/82)
    ankles={}
    for side,(dx,dy) in stride['ankles'].items():
        tread=min(10,round((x+dx*h-91)/82))
        ankles[side]=(dx,dy+(B.step(tread)[1]-y)/h)
    f.put(1100,lambda c:P.piano(c,x,y,clock,ankles=ankles))
def land(f):
    upstairs(f)
    f.on('OMAR',(1940,830),'talk',d=-1,emo='shock' if .49<f.p<.81 else 'neutral')
    def draw(c):
        z=f.u(.49,.69)
        P.person(c,'BEN',1390,830,f.t,root_y=.13*z,lean=.21*(1-z),motion_yaw=.16,arms_front=True,
                 reach={'l':(-.22,-.42+.16*z)},emo='surprise' if z else 'focused')
        OB.piano(c,1100,830-219*(1-z),K.PPM,at='base',rot=.23*(1-z))

    f.put(850,draw)
def play(f):
    upstairs(f)
    who=P.TOWN[1]
    def draw(c):
        y=830-M.seat_top(who)*K.height(who)
        for x in (1350,1450):box(c,x,y,14,830-y,'743c39')
        box(c,1320,y,170,22,'c46648')
        pose=M.sit_down(f.u(.02,.46),-1,who)
        z=f.u(.36,.57)
        pose['lean']*=.32
        pose.update(reach={'r':(-.18-.18*z,-.44-.03*z+.016*sin(f.p*28)),
                           'l':(-.23-.11*z,-.42-.05*z-.016*sin(f.p*28))},
                    emo='happy' if z else 'neutral',arms_front=True)
        OB.piano(c,1100,830,K.PPM,open_=1,at='base')
        K.draw(c,who,1400,830,pose,f.t,1)

        box(c,1550,646,135,184,'eab365')
        for i in range(3):oval(c,1586+36*i,648,23,24,'da4834')
    f.put(850,draw)
line(G,'c03_n4',S(stairs,V(661,780,1560),climb,pan=(522,0,1),tilt=-242),S(stairs,V(1460,607,1480),land,shake=.69),cues=['on the second'])
line(G,'c03_n5',S(stairs,V(1290,576,1380),play,push=1.12))

def paper(f,c,snip=False):
    wood(c)
    box(c,321,57,1180,1000,'fff3d6')
    label(c,'BELLWATER POST',922,177,85)
    box(c,414,220,968,713,'d3dad2',3)
    label(c,'MR. TEN',897,361,145)
    OB.car(c,910,648,178,colour='red')
    oval(c,907,707,56,57,ink)
    stroke(c,[(829,649),(910,775),(995,649)],ink,29)
    stroke(c,[(910,747),(910,814)],ink,56)
    stroke(c,[(835,897),(910,810),(991,897)],ink,34)
    if snip:
        arm(c,1700,1280,1480-410*f.p,967,'2474cf',91)
        x=1320-410*f.p
        for j in (-1,1):
            h=j*(6+66*cos(3*pi*f.p)**2)
            stroke(c,[(x-225,952-h),(x+137,952+h*.6)],'72878e',21)
            oval(c,x+142,952+h*.6,54,37,'cf4646',8)
        palm(c,x+160,967,4)
        if f.p>.83:
            stroke(c,[(1380,935),(1380-915*f.u(.83,1),935)],'725344',6)
def hide(f,c):
    wood(c)
    rect(c,0,0,1920,644,'493441')
    y=795-571*f.u(.22,.96)
    box(c,602,y-217,660,364,'fff4da')
    label(c,'MR. TEN',930,y,97)
    arm(c,1220,1330,1061,y+144,'2675d5')
    palm(c,1061,y+144)
    box(c,-10,-25,1960,445,'a65539')
    box(c,116,301,162,516,'884134')
    box(c,-10,-45,1990,300,'ffbe54',63)
line(G,'c03_n6',ins(paper),ins(lambda f,c:paper(f,c,True),pan=(0,0,.88)),ins(hide),cues=['you cut','three tries'])

def checks(f,c):
    grad(c,0,0,1920,1080,'bb5046','723a48')
    for i in range(3):
        x=434+i*515
        T.bolt(c,x,472,2.33)
        for j in range(2):
            u=clamp(f.p*6-i*2-j)
            if u:stroke(c,[(x-109+135*j,737),(x-72+135*j,778),(x-72+135*j+89*u,778-132*u)],'fff6dd',15)
line(G,'c03_n7',S('ts_street:day+side',V(1130,729,1760),lambda f:None,pan=(-446,0,1.13)),
     WHEEL('day',lamps=0,build=.58,rot=0),
     S('ts_wheel:day+hub',V(1190,824,1280),lambda f:f.put(1100,lambda c:(box(c,440,1095,1580,60,'985136'),P.mechanic(c,1140,1095,f.t))),tilt=-119),
     ins(checks),cues=['the big wheel','one man','checks'])

def rehearsal(f,k):
    f.on('ROSIE',(1235,975),'talk',-1,k=.91*k,bow=True,emo='happy')
    def bench(c):
        h=K.height('BEN',k)
        y=1270-M.seat_top('BEN')*h
        K.draw(c,'BEN',838,1270,M.sit(f.t,1,'BEN',emo='happy'),f.t,k)
        box(c,705,y,16,1270-y,'884033')
        box(c,874,y,16,1270-y,'884033')
        box(c,670,y-111,231,151,'9e513d',27)
    f.put(1900,bench)
def bug(c,x,y,k,u):
    T.at(c,x,y,k)
    for j in (-1,1):oval(c,18*j,-23,22,16+9*sin(u*79),'d8ffff',3)
    oval(c,0,0,27,17,ink)
    oval(c,-20,-5,10,11,'fffdf5')
    oval(c,-24,-4,4,5,ink)
    z=ramp(u,.28,.77)
    stroke(c,[(-26,5),(-65,42),(-83+84*z,59-42*z)],ink,5)
    c.restore()
def joke(f):
    f.on('ROSIE',(1020,975),'talk',bow=True,look=(1,-.2),reach={'r':(.32,-.55-.26*sin(pi*f.p))})
    f.put(1300,lambda c:bug(c,1245+58*f.u(),657+33*sin(f.p*7),.48,0))
def close(f):
    f.on('BEN',(1200,975),emo='surprise',look=(0,1),motion_yaw=0,face_yaw=0,arms_front=True,
         reach={'l':(-.054,-.55),'r':(.054,-.55)})
    f.put(1400,lambda c:bug(c,998+413*f.p,762+10*sin(f.p*10),.35,0))
line(G,'c03_n8',S(stage,V(1100,833,1700),lambda f:rehearsal(f,1)),S(stage,V(1100,833,1700),lambda f:rehearsal(f,.74),mem=True),cues=["she's been"])
line(G,'c03_r1',S(stage,V(1160,676,771),joke,'close'),ins(lambda f,c:(blur(c,'813449','efae70'),oval(c,966,1040,346,282,'564658'),bug(c,967,471,6,f.p)),dlg=False),cues=['it bit'])
def almost(f,c):
    blur(c,'b27669','ffda8d')
    u=f.u(0,.44)
    v=f.u(.39,.78)
    box(c,314,-880,1292,2080,'2875c7',87)
    for j in (-1,1):
        T.sleeve(c,960+j*(257+194*u-279*v),679-198*u-190*v,.76 if j<0 else pi-.76,153)
    box(c,564,520,792,459,'206bc4',96,14)
    for j in (-1,1):stroke(c,[(960+j*372,586),(960+j*372,894)],'154881',27)
def laugh(f):
    f.put(1500,lambda c:P.pockets(c,1200,975,f.t,k=.89,u=1,emo='happy',lean=.32*f.u(),look=(1,-.4)))
line(G,'c03_n9',S(stage,V(1200,697,553),laugh),ins(almost),cues=['your hands'])
line(G,'c03_n10',S(stage,V(1200,692,595),close,transition='out'))

# Same lens and marks eight years earlier, then return to teenage rehearsal.
NEW_TIME={'c03_n8_02','c03_r1_01'}
