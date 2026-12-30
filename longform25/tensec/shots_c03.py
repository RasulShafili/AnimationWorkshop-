"""July. Three attempts at being useful."""
from ts_kit import *
G=globals()
garden='ts_home:day+garden'
ditch='ts_park:day+ditch'
pine='ts_park:day+forest'
stairs='ts_stairs:day'
stage='ts_stage:day'
ink='493547'
lerp=lambda a,b,u:a+(b-a)*u

def omar_ruler(f,c):
    """Omar at the desk. The ruler is in his OWN arm (the rig's), the one on the right of the picture."""
    H=K.height('OMAR',4.8);X=930;Y=.82*H-457
    settle=f.u(.31,.815)
    angle=-.065+.29*settle
    hx=lerp(1385+30*f.u(.04,.28),1436,settle);hy=lerp(-262,401,settle)
    e=(1500,72)                                    # the elbow rests on the desk, the forearm swings down round it
    unit=lambda x,y:((x-X)/H,(y-Y)/H)
    tilt=f.u(.43,.89)
    fix,K._elbow_fix=K._elbow_fix,lambda sh,el,wr,*a:(el,wr)   # half way the forearm points at the lens: keep hand and elbow where they are
    try:
        r=P.person(c,'OMAR',X,Y,f.t,k=4.8,emo='focused',blink=.35*(1-f.u(.28,.5)),look=(-.65+.45*tilt,.72),
                   face_yaw=-.12,motion_yaw=0,cord=False,arms_front=True,no_shadow=True,
                   elbows={'r':unit(*e)},reach={'r':unit(hx,hy)})
    finally:K._elbow_fix=fix
    return r,angle

def omar_arm(c,r,angle):
    """The same rig arm once more, in front of the desk, with the ruler in its hand."""
    sh,el,wr=r['arms'][1][:3];H=r['h']
    x=wr[0]-756*cos(angle)+55*sin(angle);y=wr[1]-756*sin(angle)-55*cos(angle)
    c.save();c.translate(x,y);c.rotate(angle)
    box(c,0,-4,993,106,'f6bf57',9,6)
    for i in range(49):
        h=46 if i%5==0 else 20+9*(i%2)
        stroke(c,[(14+i*20,0),(14+i*20,h)],ink,4)
    stroke(c,[(12,4),(12,90)],'db4536',7)
    c.restore()
    c.save();c.scale(H,H)
    s,e,w=[(a/H,b/H) for a,b in (sh,el,wr)]
    K.I._sleeve(c,K.ch_for('OMAR'),s,e,K.I._between(w,e,.11),K.CAST['OMAR']['body']['arm_thick']/.075,.004,True)
    c.restore()
    P.hands.ball(c,*wr,98,DARK)

def plan(f,c,detail=False):
    if not detail:
        # Follow Omar's sightline from the raised ruler to the page.
        c.save()
        c.translate(0,870*(1-f.u(.43,.89)))
        c.save()
        c.translate(0,-900)
        blur(c,'77caef','def5ca')
        for j in range(10):
            oval(c,215*j,740,190,225+60*sin(j*3),'79bc65',0)
        c.restore()
        rig=omar_ruler(f,c)
    wood(c)
    box(c,268,90,1384,900,'fff8df',25,6)
    for i in range(12):stroke(c,[(300,180+i*67),(1620,180+i*67)],'c6d9cf',3)
    oval(c,717,518,345,345,'fffbec',7)
    for i in range(60):
        a=i*pi/30
        stroke(c,[(717+r*sin(a),518-r*cos(a)) for r in (310 if i%5==0 else 327,342)],ink,5)
    label(c,'86,400',717,550,136)
    stroke(c,[(717,303),(717,172)],'df4739',10)
    x=1140
    y=421+9*sin(4*pi*f.p)
    if detail:
        box(c,1130,248,380,173,'fff4c4',5,8)
        label(c,'10 SEC',1320,355,86)
        box(c,x-180,y,675,100,'f5bd53',7)
        for i in range(31):stroke(c,[(x-150+i*20,y),(x-150+i*20,y+22+i%2*14)],ink,4)
        T.watch(c,692,526,'10.00',2.8)
    else:
        omar_arm(c,*rig)
        c.restore()
        return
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
        f.on('OMAR',(1990,1150),d=-1,k=1,look=(-1,1),reach={'r':(-.25,-.38)})
        f.put(1200,lambda c:box(c,1720,994,244,26,'ffd345'))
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
line(G,'c03_n3',S(pine,V(1260,888,1920),lambda f:(f.walk('BEN',847,1150,1160,k=1),f.on('OMAR',(1920,1130),d=-1,k=1),f.put(1180,lambda c:tree(c,1140,984,1)))),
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
    f.on('OMAR',(1940,830),'talk',d=-1,k=1,emo='shock' if .49<f.p<.81 else 'neutral')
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
        OB.piano(c,1100,830,K.PPM,at='base')
        K.draw(c,who,1400,830,pose,f.t,1)

        box(c,1550,646,135,184,'eab365')
        for i in range(3):oval(c,1586+36*i,648,23,24,'da4834')
    f.put(850,draw)
line(G,'c03_n4',S(stairs,V(661,780,1560),climb,pan=(522,0,1),tilt=-242),S(stairs,V(1460,607,1480),land,shake=.69),cues=['on the second'])
line(G,'c03_n5',S(stairs,V(1290,576,1380),play,push=1.12))

def paper(f,c,snip=False):
    wood(c)
    lift=f.u(.79,1) if snip else 0
    # The central clipping leaves an actual hole showing the tabletop.
    c.save()
    c.rectangle(238,56,1444,970)
    c.rectangle(570,898,780,-650)
    c.set_fill_rule(1)
    c.clip()
    rect(c,232,50,1460,990,'fff3d6')
    label(c,'BELLWATER POST',960,166,80)
    for y in (213,222,938):
        stroke(c,[(286,y),(1634,y)],ink,4)
    for x in (290,1390):
        for i in range(32):
            if i%11==10:continue
            w=152 if i%11==9 else 225-(i*13+x)%21
            rect(c,x,260+20*i,w,12 if i%11==0 else 7,'615862' if i%11==0 else 'a49b93')
    c.restore()
    dx=-92*lift
    dy=-74*lift
    if lift:box(c,570+dx+32*lift,248+dy+35*lift,780,650,'583939',1,0)
    c.save()
    c.translate(960+dx,573+dy)
    c.rotate(-.09*lift)
    c.scale(1+.13*lift,1+.13*lift)
    c.translate(-960,-573)
    box(c,570,248,780,650,'fff3d6',0,0)
    label(c,'MR. TEN',960,322,113)
    rect(c,592,391,736,481,'b7dbe0')
    for i in range(7):
        x=596+i*105
        y=450+28*sin(i*4)
        rect(c,x,y,99,714-y,('d9af8d','e8d2a6','af9288')[i%3])
        rect(c,x,y,99,12,ink)
        for j in (16,57):
            rect(c,x+j,y+30,26,47,'627282')
    rect(c,592,696,736,176,'89838a')
    rect(c,592,697,736,17,'eee1ce')
    for x in range(612,1300,150):rect(c,x,789,88,8,'fff5da')
    oval(c,960,844,126,13,'635864',0)
    OB.car(c,960,627,147,colour='red')
    oval(c,960,684,45,46,ink)
    stroke(c,[(886,628),(924,707),(996,707),(1034,628)],ink,24)
    stroke(c,[(960,706),(960,771)],ink,68)
    for d in (-1,1):stroke(c,[(960,760),(960+d*61,838),(960+d*74,838)],ink,27)
    c.restore()

    take=f.u(.63,.8) if snip else 0
    x=262+take*363-104*lift
    y=716+86*take-74*lift
    arm(c,-120,1250,x,y,'2675d5',125)
    palm(c,x,y,4.7)
    if not snip:
        arm(c,2030,1280,1660,728,'2675d5',125)
        palm(c,1660,728,4.7)
        return

    path=[(1350,898),(570,898),(570,248),(1350,248),(1350,898)]
    progress=4*min(1,f.p/.79)
    i=min(3,int(progress))
    t=progress-i
    x,y=path[i]
    X,Y=path[i+1]
    x+=(X-x)*t
    y+=(Y-y)*t
    if not lift:stroke(c,path[:i+1]+[(x,y)],'68483a',8)
    corner=min(1,max(0,(t-.84)/.16)) if i<3 else 0
    a=pi+(i+corner*corner*(3-2*corner))*pi/2
    x+=740*f.u(.79,.99)
    hx=x-115*cos(a)
    hy=y-115*sin(a)
    arm(c,2100,1330,hx,hy,'2675d5',102)
    c.save()
    c.translate(x,y)
    c.rotate(a)
    c.scale(.72,.72)
    for j in (-1,1):
        h=j*(4+26*sin(18*pi*progress/4)**2)
        stroke(c,[(98,h),(-118,-h)],'424453',19)
        stroke(c,[(98,h),(-118,-h)],'c1d0ce',11)
        oval(c,-140,-h-j*23,44,28,'ce4942',5)
    oval(c,0,0,11,11,'f8ce68',3)
    c.restore()
    palm(c,hx,hy,3.3)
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
line(G,'c03_n6',ins(paper,pan=(0,0,.94)),ins(lambda f,c:paper(f,c,True),pan=(0,0,.98)),ins(hide),cues=['you cut','three tries'])

def checks(f,c):
    grad(c,0,0,1920,1080,'70c0df','ffebbb')
    for i in range(-4,5):
        end=(960+i*410,-90)
        stroke(c,[(960,1680),end],ink,70)
        stroke(c,[(960,1680),end],'f2a76c',42)
    for r,col in [(1520,'30263e'),(1470,'bf4655'),(1110,'ffc654'),(1040,'22797a')]:
        oval(c,960,1680,r,r,col,0)
    for i in range(-4,5):
        a=i*pi/12
        poly(c,[(960+r*sin(a+b),1680-r*cos(a+b)) for r,b in [(730,-.13),(980,0),(730,.13)]],'ffc654',0)
    phase=min(2.999,3*f.p)
    n=int(phase)
    t=phase-n
    def mount(i):
        return 960+1290*sin((i-1)*.39),1680-1290*cos((i-1)*.39)
    for i in range(3):
        x,y=mount(i)
        oval(c,x,y,102,102,'773347',7)
        oval(c,x,y,88,88,'f3af66',6)
        angle=pi/3*clamp((phase-i)/.78)
        poly(c,[(x+58*cos(angle+j*pi/3),y+58*sin(angle+j*pi/3)) for j in range(6)],'c0bfcb',6)
        oval(c,x,y,29,29,'827e90',4)
        stroke(c,[(x,y),(x+24*cos(angle),y+24*sin(angle))],'fff1ce',7)
        for j in range(2):
            u=clamp((phase-i-.24-.38*j)*7)
            if u:
                X=x+121+80*j
                stroke(c,[(X,y),(X+22,y+24),(X+22+51*u,y+24-80*u)],'fff6dd',13)
    x,y=mount(n)
    X,Y=mount(n+1)
    move=clamp((t-.78)/.22) if n<2 else 0
    x+=(X-x)*move
    y+=(Y-y)*move-94*sin(pi*move)
    a=-pi/6+pi/3*(clamp(t/.78)-move)
    dx,dy=-sin(a),cos(a)
    T.spanner(c,x+440*dx,y+440*dy,2,a)
    hx,hy=x+375*dx,y+375*dy
    arm(c,hx-260,1300,hx,hy,'ee882e',135)
    palm(c,hx,hy,4.6,skin='bc774e')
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
def childhood(f):
    def kids(c):
        K.draw(c,'LBEN',980,1180,M.pose('idle',f.t,1,'LBEN'),f.t,1.34,
               outfit='pyjama',pants='428ce3',look=(.95,.28),
               emo='happy' if f.p>.48 else 'neutral',mouth=.52 if f.p>.48 else 0)
        pose=M.pose('talk',f.t,-1,'LROSIE')
        pose.update(arms_front=True,reach={'l':(-.235,-.455+.025*sin(8*f.t))})
        r=K.draw(c,'LROSIE',1380,1180,pose,f.t,1.37,look=(-.85,-.3),emo='happy')
        hx,hy,radius=r["head"]
        for side in (-1,1):
            bx=hx+side*.68*radius
            oval(c,bx,hy-.83*radius,24,24,"593024",3)
            oval(c,bx-5,hy-.83*radius-10,10,5,"845039",0)
        x,y=r['hands']['l']
        stroke(c,[(x-6,y+19),(x+14,y-55)],ink,13)
        stroke(c,[(x-6,y+19),(x+14,y-55)],'d1dae1',7)
        oval(c,x+17,y-61,15,22,'c2cdd3',4)
        oval(c,x+14,y-67,5,9,'fff9eb',0)
        P.grip(c,r,'l')
    f.put(1180,kids)

line(G,'c03_n8',S(stage,V(1100,833,1700),lambda f:rehearsal(f,1)),S('ts_home:dusk',V(1180,1000,1030),childhood,mem=True),cues=["she's been"])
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

# c03_n1_01: the camera tilts from Omar's face down to the paper on purpose; his forearm swings toward the camera for a third of a second (foreshortened), looked at large.
WAIVE = {'HEAD_EDGE': {'c03_n1_01'}, 'ELBOW_BACKWARD': {'c03_n1_01'}, 'ELBOW': {'c03_n1_01'}}
