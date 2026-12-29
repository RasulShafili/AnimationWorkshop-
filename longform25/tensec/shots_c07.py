"""The long minute. Street coordinates in the side elevation. All clocks use VO time."""
from ts_kit import *
import json
from pathlib import Path
from math import hypot, sqrt

G=globals()
ST='ts_street:night+'
TW='ts_tower:night+'
WH='ts_wheel:night+'
lines7={l['id'][4:]:l for l in json.loads(Path(__file__).with_name('out').joinpath('global.json').read_text())['lines'] if l['ch']=='c07'}
def at(l,w=None,i=0):
    r=lines7[l]
    if not w:return r['t0']
    return [a for a,b,s in r['words'] if s.lower().strip('.,!?…')==w][i]

def cut(l,cues,*shots):
    line(G,'c07_'+l,*shots,cues=cues.split('/') if cues else [])

# x, dx/dt at landmarks. The gate starts almost still. Ease into both stops.
path=[
 (at('n1'),108,4),(at('n4'),329,10),(at('n5','lamp'),410,14),
 (at('n5','bakery'),614,15),(at('n7'),888,18),
 (at('n7','six'),1060,48),(at('n7','tower'),1155,90),
 (at('n7','stops'),1820,0),(at('n9'),1820,0),
 (at('n10','catch'),1880,0),(at('n10','five'),1450,-34),
 (at('n10','gently'),1380,0)]
def pos(t):
    for (a,x,v),(b,y,w) in zip(path,path[1:]):
        if t<=b:
            u=clamp((t-a)/(b-a))
            return x+(y-x)*smooth(u)+(b-a)*u*(1-u)*(v*(1-u)-w*u)
    return path[-1][1]
def angle(t):return (pos(t)-1380)*hypot(1,.078)/449
def minute(t):return -1+ramp(t,at('n9','strikes'),at('n9','midnight'))
def riders(t):
    return dict(rosie=0,crowd=True,t=t,panic=True,swing=.13*sin(4*t),doors={
        j:ramp(t,at('n11','people')+j*.04,at('n11','another')) for j in range(1,20)})
def world(f):
    t=f.T
    f.live(roll=pos(t),rot=angle(t),riders=riders(t),minute=minute(t),
           fall=ramp(t,at('n5','lamp'),at('n5','post')),sign=ramp(t,at('n5','bakery'),at('n5','sign')))
def wide(x,y,w,fn=world,**opt):return S(ST+'side',V(x,y,w),fn,'wide',**opt)
def empty(f):pass
def cabin(f):
    a=angle(f.T)
    # Ride with a hinge. The counter-rotation is in the cabin rig.
    j=10
    b=a+j*pi/10
    r=2420
    f.live(x=1200-.867*r*sin(b),y=610+.867*r*cos(b),r=r,rot=a,stand=False,riders=riders(f.T))
def mass(f,c):
    a=angle(f.T)
    A.sky(c,'night',1300)
    A.wheel(c,1160,480,3660,a)
    c.save();c.translate(1160,480);c.rotate(a+2.75)
    box(c,-310,-103,620,205,A.ink,28,8)
    label(c,'100 T',0,66,182,A.cream)
    c.restore()
    T.watch(c,440,1180-610*f.u(.13,.86),'10.00',2.15)
def tiles(f):
    def paint(c):
        for j in range(10):
            y=649+39*j+2*j*j
            for d in (-1,1):
                x=1200+d*(35+12*j)
                box(c,x-30-8*j,y,60+16*j,19+j*3,A.cream if d>0 else A.ink,5,2)
    f.put(50,paint)

cut('n1','twenty/forty',
    wide(665,588,1320,pan=(132,-38,1.03)),
    S(WH+'low',V(1200,698,2160),lambda f:f.live(r=676,x=1200,y=765,stand=False,rot=angle(f.T),riders=riders(f.T)),tilt=-85),
    S(WH+'top',V(1200,675,880),cabin,pan=(45,0,1.08)))
cut('n2','and',wide(895,610,1750,pan=(608,70,1.04)),S(ST+'down',V(1200,621,1520),empty,tilt=-130,push=1.5))

R=3750
H=K.height('BEN',1)
def gait(who,dx,k=1,move='run',d=1):
    return dx/((M.pose(move,1,d,who)['travel']-M.pose(move,0,d,who)['travel'])*K.height(who,k))
def dist(t):return pos(t)*R/449*hypot(1,.078)
def road(f,shore=False):
    # Tracking plate. Stripe phase and the rotating rim use identical travel.
    s=dist(f.T)
    def paint(c):
        if not shore:
            for j in range(-1,4):
                x=j*940-s%940
                A.shop(c,x,927,942,'night',(j+int(s//940))%5)
            x=1190+((1380 if f.id=='c07_n10' else 1155)-pos(f.T))*5
            if -850<x<3250:
                A.masonry(c,x-680,1360,'night')
                for j in range(5):box(c,x-810-37*j,762+54*j,1620+74*j,55,'db9d80',6,4)
        grad(c,0,930,2400,430,'575378','272548')
        for j in range(-1,13):
            x=j*220-s%220
            stroke(c,[(x,930),(x+39,1350)],A.ink,4,.45)
            rect(c,x+52,1180,105,12,A.gold)
        for y in (938,1025,1125,1275):stroke(c,[(0,y),(2400,y)],'92869b',4)
    f.put(18,paint)
def run(f):
    t=f.T
    road(f)
    dx=dist(t)
    wait=t>=at('n4')
    x=1330
    if f.id=='c07_n5':
        bx=710-(dx-dist(at('n5',"everybody's")))
        f.on(P.TOWN[1],(bx,980),k=.86,emo='surprise',mouth=.94,ra=(2.1,.35))
    f.put(40,lambda c:A.wheel(c,-560,1095-R,R,angle(t),riders=riders(t)))
    q={}
    if f.id=='c07_b1':
        q.update(reach={'l':(-.18,-.53),'r':(.226,-.33)},arms_front=True)
    if wait:
        a=.09+.058*cos(pi*f.p*2)
        q.update(reach={'l':(.19,-.5-a*.54),'r':(.22+a,-.5+a*.54)},arms_front=True)
    f.on('BEN',(x,1120),'run',motion_yaw=-.18 if f.id=='c07_b1' else 1.17,t=gait('BEN',dx),k=1,look=(-.75,0) if f.id=='c07_b1' else (.55,-.3),face_yaw=-.58 if f.id=='c07_b1' else .72,emo='focused',**q)
    f.on('OMAR',(987,1090),'run',t=gait('OMAR',dx),k=1,emo='surprise',look=(.89,-.12))
def race(x,y,w,**kw):return S(ST+'run',V(x,y,w),run,flat=True,**kw)
def eyes(f):
    now=f.id=='c07_o2'
    u=f.u(.23,.49) if now else f.u(.16,.7)
    road(f)
    f.on('OMAR',(1020,1095),'run',k=1,t=gait('OMAR',dist(f.T)),emo='surprise' if u>.46 else 'focused',
         face_yaw=.28+.48*u,look=(.57,.93-1.38*u),mouth=.18+.66*u,reach={'r':(.22,-.54)})
cut('o1','you',ins(mass,dlg=False),race(1460,752,1620,parallax='lamp',pan=(-55,0,.88)))
cut('b1','',race(1174,736,1050,pan=(18,0,1.01)))
cut('n3','then',WATCH('23:59',stop='10.00'),S(ST+'run',V(1100,754,726),eyes,push='fast',flat=True))
cut('n4','if you clap/if you wait/so',WATCH('23:59',stop=lambda f:'10.00' if f.p<.55 else '00.00'),
    race(1465,840,707),S(ST+'down',V(1200,859,1540),tiles,tilt=-205,push=1.28),
    race(1110,847,1680,parallax='lamp'))
def crash(f):
    lamp=f.p
    a=f.u(.19,.68)
    first=f.s.shot.action.endswith('a1')
    # The detached sign stays in front of the passing wheel.
    f.put(30,lambda c:A.lamp(c,334,926,1.16,1-a if first else 0,a if first else 1))
    def hit(c):
        x=(334 if first else 1160)+dist(f.T)-dist(at('n5','lamp' if first else 'bakery'))
        A.wheel(c,x-R,430,R,angle(f.T),riders=riders(f.T))
        if not first:
            c.save()
            c.translate(1160+225*a,270+516*a)
            c.rotate(.18*a+1.35*sin(pi*a))
            box(c,-242,-58,484,116,A.berry,19,9)
            label(c,'BAKERY',-42,23,55,A.cream)
            oval(c,146,1,62,34,A.gold,5)
            for j in (-1,0,1):stroke(c,[(133+j*26,-12),(149+j*26,13)],A.cream,6)
            c.restore()
        for i in range(24):
            u=clamp((lamp-.34-.008*i)*2.6)
            X=334+510*u*(.65+.4*sin(i));Y=607+300*u*u-192*u*cos(i)
            if first:stroke(c,[(X,Y),(X-30,Y-22*u)],A.gold,6,sin(pi*u))
    f.put(52,hit)
cut('n5','it eats the/everybody\'s',
    S(ST+'bakery',V(544,550,1070),crash,flat=True,tilt=256,shake=.46),
    S(ST+'bakery',V(1260,371,1200),crash,flat=True,tilt=339,shake=.48),
    race(987,827,1530,whip=V(1350,847,935)))
def girl(f):
    plea=f.id=='c07_r1'
    sad=f.s.shot.action.endswith('a3')
    u=f.u()
    f.live(stand=False,cabins=0,r=4300,x=1200,y=4610,rot=angle(f.T))
    def glass(c):
        box(c,390,140,1620,1180,A.berry,164,20)
        box(c,460,199,1480,970,'548097',140,12)
        for x in (580,1610):poly(c,[(x,252),(x+149,252),(x-69,834),(x-137,834)],'d9fffc',0,.22)
    f.put(42,glass)
    f.on('ROSIE',(1080,1250),k=2.45,d=-1,motion_yaw=-.19,face_yaw=-.28,emo='sad' if sad and u>.4 else 'surprise',look=(-.44,.84),lean=-.17*u,
         reach={'l':(-.225,-.557),'r':(.225,-.557)} if plea else {'l':(-.21,-.42),'r':(.21,-.42)})
    f.put(1400,lambda c:box(c,426,984,1548,254,A.berry,54,10))
def window(f):
    run(f)
    f.put(1400,lambda c:(rect(c,0,0,2400,1350,'89e9f8',.12),stroke(c,[(910,500),(657,1180)],'ecffff',44,.36)))
cut('n6',"you're right/and you're",S(WH+'top',V(1200,588,1760),girl,tilt=91),
    S(ST+'run',V(1260,881,1180),window,flat=True,push=1.25),S(WH+'top',V(1080,539,1260),girl))
cut('r1','',S(WH+'top',V(865,600,1750),girl,shake=.38))
cut('o2','',S(ST+'run',V(1095,822,691),eyes,flat=True,whip=V(1125,759,564)))

def number(t):
    second=t>=at('n10')
    l='n10' if second else 'n7'
    marks=[(at(l,w),n) for w,n in (('ten',10),('eight',8),('five',5),('two',2),('one',1))] if second else [
        (at(l,w),n) for w,n in (('ten',10),('eight',8),('six',6),('three',3),('two',2),('one',1))]
    if second and t<=at(l,'catch'):return 10
    for (a,n),(b,m) in zip(marks,marks[1:]):
        if t<b:return n-int(clamp((t-a)/(b-a))*(n-m))
    return int(t<at('n8') or second)

def bicycle(c,x,y):
    for d in (-1,1):
        A.ring(c,x+d*136,y-74,71,A.ink,13)
        A.ring(c,x+d*136,y-74,62,A.cream,5)
    for pts in [[(-136,-74),(-62,-171),(0,-74),(-136,-74)],[(0,-74),(104,-179),(-62,-171)],[(136,-74),(98,-224),(138,-239)],[(-62,-171),(-78,-207),(-116,-207)]]:
        stroke(c,[(x+a,y+b) for a,b in pts],A.gold,11)

def contact(f):
    t=f.T
    x=pos(t)
    l=f.id[4:]
    i=int(f.s.shot.action[-1])
    uphill=l=='n10' and i>=4
    leap=l=='n7' and i==2
    lost=l=='n10' and i==1
    peel=l=='n10' and i==7
    shore=l in ('n8','n9') or l=='n7' and i>=5 or l=='n10' and i<=3
    # The minimum registry duration is longer than "You clap". Bridge the
    # two shot boundaries with one continuous insert, anchored on the wave.
    if l=='n10' and at(l,'go')+.48*(at(l,'clap')-at(l,'go'))<=t<at(l,'ten'):
        def hands(c):
            c.save()
            c.translate(1340,852)
            c.scale(.49,.49)
            c.translate(-960,-540)
            blur(c,'31646e','dda462')
            hit=at(l,'clap')
            start=at(l,'go')+.48*(hit-at(l,'go'))
            phase=.37*clamp((t-start)/(hit-start))+.63*clamp((t-hit)/(at(l,'ten')-hit))
            T.clap(c,960,540,phase,2.6,True)
            c.restore()
        f.put(1000,hands)
        return
    road(f,shore)
    dx=dist(t)
    gap=(1-f.u(.13,.75))*317 if leap else 0
    let=f.u(.07,.46) if lost else f.u(.12,.71) if peel else 1-ramp(t,at(l,'ten'),at(l,'catch')) if l=='n10' and i<=3 else 0
    bx=1330
    by=1095-188*sin(pi*f.u(.13,.75)) if leap else 1095
    # The upper palm is farther right on the circular tyre.
    def edge(h):return sqrt(2*R*h-h*h)
    cx=1330-.351*H-edge(.53*H)
    def paint(c):
        if uphill and i>=6:
            bicycle(c,1830+(1380-x)*5,986)
        if l!='n7' or i>2:
            for y in (1087,1100):
                stroke(c,[(0,y),(2400 if uphill else 1370,y)],'312239',9)
        A.wheel(c,cx,1095-R,R,angle(t),.32,1,riders(t))
        if l=='n7' and i==5:
            for j in range(35):
                u=(j*.137+f.p*2)%1
                oval(c,1800-468*u+113*sin(j),1055-(330+147*sin(j*8))*sin(pi*u),7,12,'b8efff',0,sin(pi*u))
        if not lost and l!='n9':
            low=l=='n7' and i==3
            c.push_group()
            T.count(c,1117 if low else 808 if leap else 1059,1220 if low else 932 if leap else 826,number(t),1.02 if low else .87,-.13)
            c.pop_group_to_source();c.paint_with_alpha(1-f.u(.22,.69) if l=='n8' else 1)
        reach={}
        for side,h in [('r',.496),('l',.564)]:
            reach[side]=((cx+edge(h*H)-46-1330)/H+.29*let,-h+.13*let)
        if leap and gap>0:
            r=P.person(c,'BEN',bx-gap,by,f.p,-1,1,'run',emo='focused',reach=reach)
        else:
            walk=uphill and x>1380
            b=gait('BEN',dx-dist(at('n10','catch')),1,'walk',-1) if walk else t
            r=P.brace(c,bx,by,b,-1,1,slide=2 if l=='n7' and 3<=i<=5 else 0,
                       uphill=walk,reach=reach,lean=-.34+.18*let,emo='scared' if l in ('n9','n8') else 'focused')
        f.s.rigs['BEN']=r
    f.put(1000,paint)
def hold(x,y,w,**opts):return S(ST+'shore',V(x,y,w),contact,flat=True,**opts)
def longview(f):
    world(f)
    x=pos(f.T)
    y=A.slope(x)+54
    f.on('BEN',(x+154,y),d=-1,k=.12,emo='focused',reach={'r':(-.42,-.47),'l':(-.37,-.54)})
    f.put(1220,lambda c:T.count(c,x+79,y-57,number(f.T),.71,-.11))
cut('n7','ten/eight/six/three/two/one',CLAP(),
    hold(1174,844,1520,shake=.74,air=True,pan=(136,0,1.08)),
    hold(1220,1100,720,pan=(70,-20,1)),
    hold(1280,841,1000,parallax='lamp'),
    hold(1400,846,1130,pan=(52,-42,1.03)),
    wide(1630,631,1518,longview,shake=.46),
    hold(1198,795,611))
cut('n8',"can't",hold(1180,843,1540,tilt=-220),JAM(mem=True))
cut('n9','and',hold(881,1015,509,pan=(-73,28,1)),S(TW+'low',V(1200,697,1210),empty,tilt=-247,live=dict(minute=lambda f:minute(f.T))))
cut('n10','you clap/ten/eight/five/very/two',
    hold(1340,852,846,pan=(0,0,.96)),hold(1340,852,846),
    hold(1220,823,1120,push='fast',shake=.14),
    hold(1250,915,1530,pan=(-107,10,1)),
    wide(1370,608,1640,longview,tilt=188),
    hold(1460,847,1480),hold(1228,819,738))

def exits(f):
    world(f)
    for j in range(5):
        u=clamp((f.T-at('n11','people'))/(at('n11',"rosie's")-at('n11','people'))*1.68-.19*j)
        if u>=0:
            x=1400-215*u+51*(j-2)
            y=990+10*(j%2)
            f.on(P.TOWN[j],(x,y),'walk' if 0<u<1 else 'idle',d=-1,k=.106,t=gait(P.TOWN[j],-215*u,.106,'walk',-1))
def top(f):
    f.live(door=f.u(.05,.58),riders=False,rosie=False)
    # The rider is behind the sill. Only the loose shoe crosses in front.
    def sock(c,r):
        x,y=r['ankles']['l']
        box(c,x-25,y-16,48,30,'fff4de',10,2)
        rect(c,x-18,y-13,34,5,'de5672')
    # Keep the threshold in front until the door clears.
    def opening(c):
        u=f.u(.05,.58)
        c.save()
        c.rectangle(1720,660,480,224+214*u)
        c.clip()
        r=P.person(c,'ROSIE',1960,1095,f.T,-1,.96,emo='scared',look=(-.54,.88))
        sock(c,r)
        c.restore()
    f.put(40,opening)
    def loose(c):
        u=f.u(.46,1)
        if u<=0:return
        shoe(c,1917-206*u,1076+357*u*u,.51+.27*u,3*u)
    f.put(1200,loose)
def shoe(c,x,y,k,a):
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k)
    box(c,-50,-46,77,59,'fbf9de',12,5)
    box(c,-54,-21,127,42,'fff6e2',15,5)
    rect(c,-49,6,118,10,'de5672')
    for x in (3,17,31):stroke(c,[(x,-20),(x-5,-6)],A.ink,3)
    c.restore()
def fall(f):
    u=f.u(.05,.87)
    f.put(80,lambda c:shoe(c,1430-160*u,257+996*u*u-(55*sin(pi*f.u(.87,1))),.22+1.27*u,4*pi*u))
cut('n11',"rosie's/then/one of",wide(1320,860,938,exits,pan=(0,27,1.24)),
    wide(1320,742,1570,exits,tilt=-514,push=1.76),
    S(TW+'ledge',V(1894,809,1080),top,tilt=99),
    S(TW+'low',V(1360,355,1170),fall,tilt=711))
def stairs(who):
    def climb(f):
        z=2+12*f.u()
        j=int(z)
        x,y=A.stair(z)
        k=.685 if who=='IDA' else .78
        h=K.height(who,k)
        legs={}
        for foot in 'lr':
            planted=foot=='lr'[j%2]
            u=z-j
            a,b=A.stair(j if planted else j-1+2*smooth(u))
            if not planted:b-=58*sin(pi*u)
            legs[foot]=((a-x)/h,(b-y)/h-.038)
        f.on(who,(x,y),'run',k=k,t=z*.28,ankles=legs,look=(.66,-.42))
    return S(TW+'stairs',V(618,878,1380),climb,pan=(1488,-692,.94),air=True,live=dict(first=186))
def rescue(f):
    l=f.id[4:]
    i=int(f.s.shot.action[-1])
    pull=l=='n16' and i==5
    ida=l=='n16' and i>=4
    u=f.u(.04,.91) if pull else 0
    f.live(door=1,riders=False,rosie=False)
    def grip(c):
        q=dict(reach={'r':(.44,-.51),'l':(.035,-.356)},emo='scared' if l=='n13' else 'sad' if l=='b2' else 'focused',**f.face('BEN','BEN'))
        r=dict(emo='sad' if l=='r2' else 'scared',**f.face('ROSIE','ROSIE'))
        if l=='r2':r['look']=(-.55,.47-1.15*f.u(.15,.65))
        if l=='b2':
            q.update(lean=.57-.23*f.u(),look=(.8,-.6),face_yaw=.61)
        if l=='n12' and i==2:
            a=f.u()
            rb=P.person(c,'BEN',1195,1095,f.T,1,1.13,lean=.23+.53*a,reach={'r':(.25+.15*a,-.47),'l':(.04,-.359)},emo='focused')
            rr=P.person(c,'ROSIE',1830-264*a,1095,gait('ROSIE',-264*a,1.13,'walk',-1),-1,1.13,'walk',lean=-.23,reach={'l':(-.28,-.51)},emo='scared')
            ax,ay=rr['ankles']['l']
            box(c,ax-32,ay-17,63,34,'fff4de',11,3)
            rect(c,ax-22,ay-12,44,5,'de5672')
            f.rigs(rb,rr)
            return
        if l=='n12' and i==3:
            a=1-f.u(.04,.32)
            q.update(reach={'r':(.416-.162*a,-.445+.086*a),'l':(.035,-.356)})
        rb,rr,ri=P.rescue(c,1195-153*u,1095,f.T,1,1.13,u,ida,ben=q,rosie=r)
        f.rigs(rb,rr)
    f.put(1320,grip)
def ledge(x,y,w,**kw):return S(TW+'ledge',V(x,y,w),rescue,**kw)
def grip(**kw):return ledge(1432,853,381,**kw)
cut('n12','you lean/and you/her foot',stairs('BEN'),ledge(1120,788,1550,pan=(198,0,1.07)),
    grip(push='fast'),ledge(1548,1064,538,pan=(25,43,1.06)))
cut('n13','',ledge(1412,760,786))
cut('r2','',ledge(1492,705,983))
cut('b2','',ledge(1480,720,942))
def street(f):
    eleven=f.id=='c07_o3'
    many=f.id=='c07_n16'
    u=f.u(.09,.65)
    f.on('OMAR',(936,1255),k=1.18,emo='surprise' if eleven or many else 'focused',look=(.54,-.98),
         face_yaw=.35,mouth=.52+.47*(u if eleven else abs(sin(5*f.T))),
         reach={'r':(.31,-.50-.17*u)},cord=False,
         after=lambda c,r:T.dial(c,*r['hands']['r'],.51,'',False))
    for j,x in enumerate((195,417,653,1450,1690,1930,2190)):
        f.on(P.TOWN[j+7],(x,1224+23*sin(j*7)),d=1 if j<3 else -1,k=.89+.034*sin(j*7),
             look=(.27,-.92),emo='surprise',mouth=.57+.34*sin(8*f.T+j),ra=(1.53+.14*j,.26))
    if many:
        def ascent(c):
            c.save()
            for j in range(3):
                c.rectangle(1146,687+164*j,108,105)
            c.clip()
            P.person(c,'IDA',1162+77*f.u(),1041-257*f.u(),gait('IDA',77*f.u(),.214),1,.214,'run',look=(.35,-.74))
            c.restore()
        f.put(55,ascent)
def watch(f):
    return '08.00' if f.T<at('n14','nine') else '09.00' if f.T<at('n14','ten') else '10.%02d'%int(f.u(.81,1)*97)
cut('n14','eight',S(TW+'low',V(1080,976,1260),street),WATCH(watch))
cut('n15','',grip())
cut('o3','',S(TW+'low',V(1045,857,936),street,push='fast'))
cut('n16','twenty/your/and at/and pulls',S(TW+'low',V(1195,751,2130),street,tilt=16,pan=(0,0,.92),air=True),
    stairs('IDA'),grip(shake=.46),ledge(1340,767,1010,pan=(-56,0,.67)),
    ledge(1230,841,1430,pan=(-120,0,.91)))

# Contact inserts deliberately frame only a cuff and part of each torso.
hand_details={'c07_n12_03','c07_n15_01','c07_n16_03'}
WAIVE={
    # Intentional cut away from Ben to the hand insert, then back on Ten.
    'POP':{'c07_n10_01','c07_n10_02'},
    # The test compares a rotated baseline to an axis-aligned panel. Both
    # flagged angles checked full size, all letters inside the red rectangle.
    'TEXT_OUT':{'c07_n5_02'},
    'HEAD_EDGE':hand_details,
    'EDGE_CUT':{'c07_n15_01','c07_n16_03'},
    # Tracking lenses hold Ben still. Paving moves at Ben's gait speed.
    'WALK_IN_PLACE':{'c07_n10_04','c07_n5_03'},
    # Cabin floor high above Main St, then the cabin sill. On the lip it is
    # the inside sock, not the hip projection, which rests on stone.
    'FEET_OFF_FLOOR':{'c07_n11_02','c07_n11_03','c07_n12_02','c07_n16_04','c07_n16_05'},
    # The baker is stationary relative to the tracking street. Ida hauls the
    # pair bodily back from the edge, no walking during this short skid.
    'SLIDE_NO_STEPS':{'c07_n5_03','c07_n16_05'},
}
