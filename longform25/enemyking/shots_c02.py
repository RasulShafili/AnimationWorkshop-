"""Saturday's geography, a king's blind spot, and the third place setting."""
from ek_kit import *
from ek_kit import _scale, _grasp, _cord

ns=globals()
W,R=P.WHITE,P.RED
town='ek_whitetown'
street=town+'+street'
home='ek_home:dusk'
bed='ek_bedroom:night+old'
match='ek_bridge+match'
quiet=(0,0,.97)

def empty(f):pass

def yline(f):f.put(11,lambda c:rect(c,1190,680,20,159,'fff1b8'))
def wider(f):yline(f)
def valley(f):
    yline(f)
    # The kit mask is authored for screen pixels, independent of plate crop.
    if f.p<.15:TOP.append(lambda c:bridge(c,1,f.p/.15))
    f.on('BEN',(880,1215),'idle',1,k=390/K.HEIGHT['BEN'],view='back',helmet=.06,lace='clover',head_x=.012*sin(1.3*f.t),face_roll=.05*sin(1.3*f.t))
def toes(f):
    """You walk up to the line and stop with your toes at the paint."""
    f.walk('BEN',930,1118,1100,'walk',1,.9,helmet=.06,lace='clover',look=(.45,.95),face_yaw=.3,emo='surprised')

line(ns,'c02_n1',
     S('ek_hill',V(1200,675,2370),valley,transition=False,pan=(-130,0,1.01),parallax='branch'),
     S('ek_hill',V(672,640,1290),wider,whip=V(1725,640,1290),pan=(0,0,.96)),
     S('ek_under',V(1110,715,1920),empty,pan=(202,-86,1)),
     S('ek_bridge_high',V(1200,675,2360),empty,pan=(186,91,1.03)),
     S('ek_bridge',V(1215,905,820),toes,push=1.1,pan=quiet,live=dict(light='gold')),
     cues=['the white','in the','there\'s the','and it\'s'])

def charge(f):
    """Four duels at four depths: two miss, one runs away, one is caught on your side, one is pulled over the line."""
    o=dict(helmet=0,emo='focused',mouth=.28)
    f.walk(W[2],420,2200,824,'run',1,.95,z=825,**o);f.walk(R[2],2040,300,836,'run',-1,.95,z=837,**o)
    f.walk(W[3],690,2300,905,'run',1,.9,z=906,**dict(o,helmet=False));f.walk(R[3],1290,2500,912,'run',1,.93,z=913,**dict(o,emo='scared',mouth=.6))
    f.walk(W[4],300,815,1010,'run',1,.8,stop='tag',z=1011,**o);f.walk(R[4],1880,975,1014,'run',-1,1.05,stop='frozen',z=1012,**dict(o,emo='scared',mouth=.6))
    pull=ramp(f.p,.58,.95)
    if pull<=0:
        f.walk(W[5],430,1190,1140,'run',1,1.05,stop='tag',z=1141,**o)
        f.walk(R[5],2050,1390,1146,'run',-1,1.05,stop='idle',z=1147,**dict(o,emo='scared',mouth=.5))
    else:                                        # he takes him along: both walk to the white side, step for step
        for who,x,y,q in ((W[5],1190,1140,dict(o,emo='happy',reach={'l':(-.17,-.45),'r':(.30,-.56)})),(R[5],1390,1146,dict(o,emo='sad',mouth=.1,reach={'l':(-.27,-.55),'r':(.15,-.42)}))):
            f.on(who,(x-190*pull,y),'walk',-1,z=y+1,t=TFOR(who,190*pull,K.height(who,f.k(y)),-1),**q)

runner=W[2]
rk=_scale(match,1100)
SP=.74;TRIP=1.06
trip_x=520+(M.pose('run',TRIP*SP,1,runner)['travel']-M.pose('run',0,1,runner)['travel'])*K.height(runner,rk)
def sprint(f):
    def scarf(c,r):
        x,y,radius=r['head'];y+=radius*1.02
        a=f.u(.42,.62)
        # It streams behind him, then the end winds round his own ankle and goes taut.
        foot=r['ankles']['l']
        x0=x-radius*.42;sway=sin(4*pi*f.p)
        end=(mix(x-330,foot[0],a),mix(y+22+26*sway,foot[1]-25,a))
        pts=[]
        for j in range(25):
            t=j/24
            bow=(1-a)*24*sin(2*pi*(1.25*t-2.2*f.p))*t+a*34*sin(pi*t)*(1-f.u(.62,.8))
            pts.append((mix(x0,end[0],t)-.5*a*bow,mix(y+6,end[1],t)+bow))
        stroke(c,pts,'512734',40);stroke(c,pts,'e69a26',30)
        for t in (5,10,15,20):stroke(c,pts[t:t+2],'fff0be',28)
        if a>.9:
            q=[(end[0]-30,end[1]-3),(end[0]+30,end[1]+7)]
            stroke(c,q,'512734',34);stroke(c,q,'e69a26',24)
        # One wrap lies under the chin, in front of the coat.
        wrap=[(x-radius*.56,y-3),(x-radius*.2,y+17),(x+radius*.22,y+17),(x+radius*.56,y-3)]
        stroke(c,wrap,'512734',42);stroke(c,wrap,'e69a26',31)
        for q in 'lr':
            if abs(r['hands'][q][1]-y)<70:_grasp(c,runner,r,q)
    if f.t<TRIP:
        f.walk(runner,520,2200,1100,'run',speed=SP,k=rk,after=scarf,helmet=False,
               emo='shock' if f.p>.59 else 'focused',mouth=.08+.49*f.u(.5,.66))
        return
    # The taut scarf holds his foot: he goes over it like a plank and lies flat.
    q=f.t-TRIP;a=ramp(q,0,.27);hop=14*sin(pi*ramp(q,.27,.42))
    def flat(c):
        h=K.height(runner,rk);oval(c,trip_x+.5*h*a,1106,.5*h*a+40,17,'492739',0,.22)
        with T.at(c,trip_x,1100-.085*h*a-hop,1,1.5*a):
            r=P.person(c,runner,0,0,TRIP*SP,1,rk,'run',helmet=False,no_shadow=True,emo='shock',mouth=.7,face_yaw=.2,
                       reach={'l':(-.16,-.50-.38*a),'r':(.24,-.52-.36*a)},ankles={'l':(-.12,-.06),'r':(.07,-.05)})
            scarf(c,r)
        SHOCK(c,trip_x+.55*h,1100,70,q-.27,'e6cfa2')
    f.put(1101,flat)

def hide(f):
    f.on(W[1],(1078,1070),d=1,lean=.34*f.u(.08,.66),emo='scared',helmet=False)
    f.on(W[23],(1250,1100),d=1,emo='focused',look=(.9,-.15),face_yaw=.55,lean=.12*f.u())
    def sapling(c):
        halo(c,1232,1140,84,15,'553432',.52)
        stroke(c,[(1232,1062),(1223,604),(1242,435)],'532c25',28)
        stroke(c,[(1229,1062),(1220,604),(1239,435)],'be7941',16)
        T.paint_pot(c,1232,1095,403)
        for i in range(5):
            oval(c,1236+61*cos(i*1.4),492+36*sin(i*1.4),60,46,'d88b30',3)
    f.put(1131,sapling)

def front(f):
    for i,x in enumerate([710,900,1080]):
        f.on(W[(23,16,14)[i]],(x,1040+21*i),d=1,emo='focused',helmet=0 if i!=1 else False)
    f.on('BEN',(1169,1125),helmet=.2,emo='scared',look=(.8,-.4))

def shelf(f):
    a=f.u(.47,.71)
    def rack(c):
        # A booth on the square: wall, two posts to the ground, the slots, one sign.
        box(c,352,214,1246,900,'b87748',10,8)
        for i in range(1,8):stroke(c,[(354,214+i*112),(1596,214+i*112)],'8a5233',6,.6)
        for x in (338,1572):box(c,x,180,46,956,'70462f',8,7)
        halo(c,975,1128,700,26,'3a2530',.4)
        box(c,748,668,470,104,'f3e3bd',12,7);label(c,'HELMETS',983,746,70,'6b2f2b')
        c.save();c.translate(0,-180)
        for x in (398,700,1002,1304):
            box(c,x,418,254,332,'73422e',9,7)
            box(c,x+15,435,224,277,'482837',5,3)
            box(c,x+78,684,68,29,'d4984c',4)
        box(c,370,738,1210,38,'db9151',6,6)
        c.restore()
    f.put(50,rack)
    f.on('BEN',(1430,1150),helmet=False if a<1 else f.u(.71,.89),emo='shock',look=(0,-1))
    if a<1:
        def drop(c):
            x,y,r=f.s.rigs['BEN']['head']
            with P.at(c,x,mix(581,y,a),r):P.helmet(c,0)
        f.put(1160,drop)
line(ns,'c02_n2',
     S('ek_bridge_red+match','gate',empty,live=dict(gate=lambda f:f.u(.07,.95))),
     S(match,V(1200,805,1830),charge,shake=.65,live=dict(mood='run')),
     S('ek_bridge_side+match',V(1200,677,2320),empty,pan=(0,-20,.84),live=dict(mood='run')),
     S(match,V(650,835,1190),sprint,track=chase(520,835,SP,1,'run',82,rk,runner,end=trip_x),pan=quiet),
     S(match,V(1190,806,1260),hide,pan=(63,0,1)),
     S(match,V(1000,848,1200),front,pan=(66,23,.99)),
     S(street,V(1200,596,1160),shelf,shake=.71,tilt=138),
     cues=['both',"it's the",'the fast','the clever','and you','because'])

def edge(f):
    a=f.u(.3,.72);b=f.u(.48,.76)
    x=1410+422*a
    f.on(W[8],(1247,1000),'tag',1,z=1060,emo='focused',look=(.8,-.2))
    q=sin(10*pi*f.p)*(1-b)
    wind=f.u(.36,.5)
    f.on('RUFUS',(x,1000+245*b-55*sin(pi*a)),d=-1,k=f.k(1000),z=1050,
         emo='shock',motion_yaw=0,face_yaw=-.19,look=(-.74,.2),mouth=.41,lean=.14+.14*sin(pi*a),la=(-.19+wind*(-1.06+.65*q),-.26),ra=(1.24+.65*q,.52))
    if b:f.live(wade=(x,1150,230),splash=(x,1140,f.u(.63,1)))

def prize(f):
    """The key is in your hand, the gate of the new garden stands open behind you."""
    def garden(c):
        for x0,x1 in ((500,1030),(1330,1900)):
            for i in range(int((x1-x0)/58)):
                x=x0+i*58;poly(c,[(x,1085),(x,905),(x+18,878),(x+36,905),(x+36,1085)],'fffaf0',4)
            for y in (935,1030):box(c,x0-12,y,x1-x0+10,20,'fffaf0',4,4)
        for x in (1022,1318):box(c,x,850,40,245,'efe2c6',6,5);oval(c,x+20,846,26,24,'e0a24a',5)
        with T.at(c,1318,900,1,0):
            c.transform(cairo.Matrix(1,.16,0,1,0,0))
            for i in range(4):box(c,-34-i*36,-30,28,190,'fffaf0',6,4)
            box(c,-150,0,146,18,'fffaf0',4,4);box(c,-150,110,146,18,'fffaf0',4,4)
    f.put(1000,garden)
    def blooms(c):
        for i in range(30):
            x=470+i*52+(i*37)%23;y=1120+(i*53)%46;sway=3*sin(2*f.t+i)
            if 1000<x<1330 and y<1150:continue
            for j in (-1,1):oval(c,x+17*j,y+18,24,11,'5f8a3f',3)
            stroke(c,[(x,y+20),(x+sway,y-26)],'4d7438',6)
            col=('e8863a','f0c23e','b3484a','f3e6ef')[i%4]
            for j in range(5):oval(c,x+sway+13*cos(j*2*pi/5+.3),y-32+13*sin(j*2*pi/5+.3),10,10,col,2.5)
            oval(c,x+sway,y-32,7,7,'7a4a26',0)
    f.put(1160,blooms)
    lift=f.u(.02,.3)
    f.on('BEN',(1165,1105),'idle',1,helmet=False,lace='clover',emo='happy',mouth=.25+.35*lift,look=(.75,-.15),face_yaw=.35,
         reach={'r':(mix(.17,.25,lift),mix(-.42,-.70,lift)+.006*sin(6*f.t)),'l':(-.17,-.42)},arms_front=True,
         after=held('key',m=2.2,rot=.9+.12*sin(5*f.t)))

def winrule(f,c):
    """The rule as the painted board of c01: the gold crown pushes the iron one off the last plank."""
    grad(c,-500,-400,3000,1900,'f0cf95','f7e9c4')
    oval(c,300,780,900,170,'a9a65a',0);oval(c,1700,800,1000,190,'c98a50',0)
    rect(c,-500,800,3000,800,'7fa9a6')
    for i in range(16):stroke(c,[((i*337)%2100-100,830+i*19),((i*337)%2100+40+i*9,830+i*19)],'c9dfda',4,.6)
    for x in (430,1490):box(c,x-34,120,68,1300,'70462f',12,8)
    box(c,250,150,1420,690,'c98a50',26,12)
    for j in range(1,5):stroke(c,[(262,150+j*138),(1658,150+j*138)],'8a5735',6,.55)
    for x in (300,1620):
        for y in (196,792):oval(c,x,y,13,13,'6a4636',4)
    label(c,'HOW TO WIN',960,262,92,'7c1f22')
    u=f.u(.1,.46);fall=ramp(f.p,.44,.62)
    rect(c,1240,640,400,150,'5f9ea3',1)
    for j in range(4):stroke(c,[(1262+j*92,668+18*(j%2)),(1310+j*92,668+18*(j%2))],'d9ecea',6)
    box(c,300,596,930,48,'fff0d2',8,7);box(c,800,596,430,48,'b3262e',8,7)
    for x in (380,1150):box(c,x,644,40,146,'70462f',6,6)
    X=mix(430,985,u)
    T.crown_white(c,X,520+5*sin(20*f.t)*(u<1),690)
    c.save();c.rectangle(262,300,1390,380 if fall>.5 else 800);c.clip()
    T.crown(c,mix(900,1160,u)+250*fall,536+190*fall*fall-60*sin(pi*fall),690,1,1.1*fall);c.restore()
    stroke(c,[(X-240,420),(X-70,420)],'7c1f22',22);poly(c,[(X-84,378),(X-14,420),(X-84,462)],'7c1f22',0)
    s=ramp(f.p,.56,.74)
    if s>0:
        for j in range(7):
            a=-pi*(j+.5)/7;q=sin(pi*min(1,s))
            stroke(c,[(1410+60*cos(a),640+40*sin(a)),(1410+150*cos(a)*(.5+s*.5),640+190*sin(a)*(.35+.65*s))],'eef8f4',16*(1.15-s*.6))

line(ns,'c02_n3',
     ins(winrule,push=1.08),
     ins(lambda f,c:(T.ins_week(c,f.p,f.t),T.paint_pot(c,325,894,732))),
     S(street,V(1215,872,1040),prize,push=1.08),
     S('ek_bedroom:day','bed',empty,pan=(90,-20,.97)),
     cues=['and then','with the','and the beds'])

def crumb(f):
    """The biscuit that fell in March, and the calendar on its nail on the throne."""
    f.live(biscuit=False)
    def go(c):
        halo(c,1430,1030,70,16,'5a3320',.45)
        T.biscuit(c,1430,1020,560,plain=True)
        with T.at(c,1552,868,1,.02):
            box(c,-52,0,104,106,'fff5dc',4,4);box(c,-52,0,104,32,'b3262e',4,4);label(c,'MARCH',0,24,22,'fff5dc')
            for i in range(31):label(c,str(i+1),-39+i%7*13,47+i//7*12,10,'51394a')
        stroke(c,[(1530,868),(1552,850),(1574,868)],'51394a',3);oval(c,1552,850,5,5,'d9d4cc',2)
    f.put(1031,go)
def throne(f):
    crumb(f)
    f.on('BERTRAM','king',d=-1,emo='smile',look=(-.6,-.55))

def nobody(f):
    crumb(f)
    # Left on "left", right on "right". His chin stays up all the time.
    a=ramp(f.word('left'),-.35,.05);b=ramp(f.word('right'),-.35,.1)
    q=-.25-.5*a+1.4*b
    f.on('BERTRAM','king',d=-1,emo='smile',look=(q,-.5),face_yaw=.85*q,face_roll=.16*q)

def court(f):
    throne(f)
    f.on('BEN',(1130,1100),d=1,look=(.53,-.83),face_roll=-.18,emo='sad',lace='clover')

line(ns,'c02_n4',
     S(town,V(1780,618,1000),court,tilt=-202,pan=quiet),
     S(town,V(1770,465,728),court,pan=(12,-28,.99)),
     S(town,V(1452,985,400),throne,pan=(58,-52,1.06)),
     cues=["he's never","there's"])
def showshoe(f):
    """You hold the foot with the clover knot up to him."""
    throne(f);a=f.u(.02,.22);w=.012*sin(8*f.t)*a
    f.on('BEN',(1120,1100),d=1,look=(.53,-.83),face_roll=-.14,emo='sad',lace='clover',lace_side='r',lean=-.05*a,motion_yaw=.5,
         ankles={'l':(-.045,-.0385),'r':(mix(.06,.27,a),-.0385-.20*a+w)},knees={'l':(-.03,-.2),'r':(mix(.06,.17,a),-.22-.10*a)},foot_roll={'r':-.35*a,'l':0})
line(ns,'c02_b1',S(town,V(1300,868,1080),showshoe,pan=(-20,-8,.98)))
line(ns,'c02_t1',S(town,V(1630,468,858),court,pan=quiet))

MIXED=[w for _,w in sorted({K.CAST[w]['skin']:w for w in W if K.height(w)>K.height(W[5])*.9}.items())]
low=LOWWORLD(street,people=[MIXED[0],MIXED[-1],MIXED[len(MIXED)//2],W[5]],hero_pose=dict(lace='clover',look=(.56,-.84),emo='sad',helmet=False))
line(ns,'c02_n5',
     S(town,V(1768,455,600),nobody,pan=(8,-10,.95)),
     S(town,V(1090,340,835),court,tilt=435,pan=quiet),
     low,
     cues=['he never','you live'])

def supper(f):
    placing=f.id=='c02_n6' and f.s.shot.action.endswith('a1')
    a=f.u(.06,.44) if placing else 1
    retract=f.u(.44,.75) if placing else 1
    count=f.u(.51,.98) if placing else 1
    one=two=count
    if f.s.shot.action.endswith('n6_a3'):
        # One, two, and once more: the sum does not work out.
        one=f.u(.04,.16)-f.u(.5,.6)+f.u(.66,.78)
        two=f.u(.24,.38)-f.u(.5,.6)+f.u(.8,.94)
        count=two
    # The high booster brings both counting hands above the tabletop.
    def booster(c):
        box(c,805,752,190,94,'ad6235',14)
        box(c,798,735,204,29,'e0a457',8)
    f.put(934,booster)
    k=f.k(1040)
    f.on('BEN',M.seated_at('sofa','BEN',900,743,1,k),'sofa',1,k=k,z=999,
         emo='sad',mouth=.02,look=(.16+.68*count,.6),lace='clover',
         reach={'l':(-.184,-.40-.125*one),'r':(.194,-.49-.08*two)})
    f.on('MUM',(1260,1025),'plates',1,z=1026,k=f.k(1120),look=(.44,.8),
         reach={'r':(.237-.125*retract,-.55+.116*a-.045*sin(pi*retract))},emo='sad')
    def third(c):
        r=f.s.rigs['MUM'];x,y=r['hands']['r'][:2]
        # Carry the wrist and plate in front of the table edge.
        if a<1:T.plate(c,1420,y+6,700)
        c.save()
        c.rectangle(960,300,610,550-124*ramp(retract,.5,1));c.clip()
        M.redraw_arm(c,'MUM',r,'r')
        _grasp(c,'MUM',r,'r')
        c.restore()
    if placing and retract<1:f.put(1112,third)
    f.live(plates=2 if a<1 else 3)

line(ns,'c02_n6',
     S(home,V(1160,637,1260),supper,pan=(43,16,.96)),
     S(home,V(1410,665,825),supper,pan=quiet),
     S(home,V(876,607,555),supper,pan=quiet),
     cues=['she always','you think'])

def stairs(f):
    cue=f.s.shot.action
    first=cue.endswith('n7_a1')
    second=cue.endswith('n7_a2')
    pull=(f.u(.23,.56)-f.u(.64,.96))*.38 if first else (f.u(.13,.68) if second else 1)
    y=1090;k=f.k(y);h=K.height('MUM',k);s=K.height('BEN',k)
    x=584-39*pull
    answer=f.id=='c02_b2'
    def snack(c,r):
        hx,hy=r['hands']['r'][:2]
        c.save()
        if answer:
            # A bite out of the rim, and crumbs caught on his cheek.
            c.rectangle(hx-55,hy-45,110,75)
            c.new_sub_path();c.arc(hx-20,hy-22,11,0,2*pi)
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.clip()
        T.biscuit(c,hx,hy-13,518,dust=False)
        c.restore()
        if answer:
            xx,yy,rad=r['head']
            for dx,dy,size in ((.07,.48,3),(.18,.54,2.7),(.21,.45,2)):
                oval(c,xx+dx*rad,yy+dy*rad,size,size*.88,'d59339',.8)
        _grasp(c,'BEN',r,'r')
    f.on('BEN',(x+.282*s,y),d=-1,look=(-.43,.84),k=k,
         lean=.105-.045*pull,emo='shock' if second else 'sad',lace=False,
         reach={'r':(.159,-.586)},elbows={'r':(.226,-.47)},motion_yaw=-.12,after=snack,
         ankles={'l':(-.282,-.0385-.055*pull),'r':(.057+39*pull/s,-.0385)})
    def neck(c,r):
        x0,y0,rad=r['head'];a,b=r['collar']
        c.save();c.rectangle(x0-3*rad,y0-3*rad,6*rad,6*rad);c.new_sub_path();c.arc(x0,y0,rad*1.02,0,2*pi)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.clip()
        pts=[(mix(a,x0,.3),mix(b,y0,.3)),(x0,y0)]
        stroke(c,pts,'8b7d68',.096*r['h']);stroke(c,pts,'d9ceb5',.084*r['h'])
        c.restore()
    q=f.u(.07,.67) if f.id=='c02_m1' else int(answer)
    f.on('MUM',(x-.416*h,y),'tie',1,after=neck,k=k,z=y+1,props=False,head_x=(-.085 if cue.endswith('n7_a4') else -.16)+(.003*sin(2*pi*f.p) if cue.endswith('n7_a4') else 0),
         ankles={'l':(-.22+39*pull/h,-.078),'r':(.14+39*pull/h,-.0385)},
         face_roll=-.59-.58*q+.012*sin(f.p*pi),look=(.33+.47*q,.91-1.48*q),emo='focused' if first or second else 'sad',
         reach={'l':(.37,-.072-.04*pull),'r':(.459,-.07-.04*pull)})
    def tug(c):
        rig=f.s.rigs['MUM'];yy=y-s*(.056+.055*pull)
        for j in 'lr':
            hx,hy=rig['hands'][j][:2]
            _cord(c,[(x,yy),(hx,hy)],5)
            _grasp(c,'MUM',rig,j)
        T.knot(c,x,yy,.16*s)
    f.put(y+2,tug)
    f.live(table=False)

line(ns,'c02_n7',
     S(home,V(572,864,1030),stairs,pan=(-26,10,.97)),
     S(home,V(566,873,944),stairs,pan=(-37,-6,.96)),
     ins(lambda f,c:T.ins_knot_close(c,f.u(),f.t),pan=quiet),
     S(home,V(366,836,516),stairs,pan=quiet),
     cues=['so she','but this','she stops'])
line(ns,'c02_m1',S(home,V(531,797,788),stairs,pan=quiet))
line(ns,'c02_b2',S(home,V(521,745,737),stairs,pan=quiet))

def silence(f):
    """She sits on the second step, he stands in front of her on both feet."""
    a=f.u(0,.42) if f.s.shot.action.endswith('a1') else 1
    k=f.k(1060);H=K.height('MUM',k)
    x,y=M.seated_at('sofa','MUM',505,871,1,k)
    sit=M.sofa(0,1,'MUM')
    f.on('MUM',(x,y),'sofa',1,k=k,z=1061,emo='sad',mouth=0,look=(.55,.85),
         face_yaw=.42,face_roll=-.03-.13*a,lean=.03+.17*sin(pi*a),motion_yaw=.22,root_y=sit['root_y']*a,
         head_x=.004*sin(1.9*f.t))
    f.on('BEN',(745,1100),d=-1,look=(-.72,-.2),face_yaw=-.45,emo='sad',lace='clover',lace_side='l',
         ankles={'l':(-.13,-.0385),'r':(.075,-.0385)})
    f.live(table=False)

def quilt(c,t):
    """One outline: feet, knees and belly lift it, the front hangs over the edge of the bed."""
    b=5*sin(1.5*t)
    def path():
        c.new_path();c.move_to(930,952);c.line_to(930,640)
        c.curve_to(932,545,985,548,1030,590);c.curve_to(1070,622,1095,560,1140,556-b);c.curve_to(1200,548-b,1235,580-b,1262,600)
        c.curve_to(1290,614,1290,640,1288,690);c.line_to(1288,944);c.curve_to(1180,964,1040,940,930,952);c.close_path()
    path();K.I.fill_line(c,K.C('678572'),5,K.C('40313c'))
    c.save();path();c.clip()
    rect(c,1246,500,60,480,'96b591')
    for i in range(4):stroke(c,[(940+j*36,640+i*84+14*sin(j*.8+i)) for j in range(9)],'f3eac4',5,.55)
    for x in (1046,1168):stroke(c,[(x,612),(x-14,700),(x-4,800)],'4f6b5b',9,.45)
    c.restore()
def night(f):
    if f.s.shot.action.endswith('a4') and f.p>.78:
        TOP.append(lambda c:bridge(c,2,(f.p-1)/.22))
    def door(c):
        box(c,75,218,536,783,'68382a',8,9)
        grad(c,105,245,474,734,'af5732','ffd387')
        box(c,72,965,538,39,'995032',6)
    f.put(80,door)
    # Same depth scale as the sleeper: 1.66 m against 1.28 m.
    f.on('MUM',(342,975),d=1,k=640/K.height('MUM',1),look=(.96,.16),emo='sad',face_roll=.09)
    def tucked(c):
        C.bed(c,stars=False,blanket=False)
        box(c,766,646,796,162,'e1c6a4',48,4)
        T.pillow(c,1418,720,329)
        c.save();c.rectangle(1230,300,600,700);c.clip()
        with C.at(c,895,676,1,pi/2):
            P.person(c,'BEN',0,0,f.t,1,557/K.height('BEN',1),'idle',no_shadow=True,
                     helmet=False,motion_yaw=0,face_yaw=0,emo='sleep',blink=1,lace=False)
        c.restore()
        # Both shoes past the end of the quilt, soles to the foot of the bed, toes up.
        for x,y in ((878,594),(908,622)):
            with T.at(c,x,y,.135,pi/2+.05*sin(1.3*f.t),-1):T._shoe(c,0,0,1);T.knot(c,20,-60,330)
        quilt(c,f.t)
    f.put(790,tucked)
    f.live(bed=False)
line(ns,'c02_n8',
     S(home,V(557,783,1220),silence,pan=quiet),
     S(home,V(532,652,809),silence,pan=quiet),
     S(bed,V(988,674,1910),night,pan=(-45,15,.95)),
     S(bed,V(904,669,726),night,transition=False,pan=(-92,7,.97)),
     cues=['she doesn\'t','and then','with your'])

# The old bed is a side elevation. The sleeping rig is rotated onto a pillow,
# with both feet on the mattress. The doorway behind it uses the room floor.
# Bertram stands on the throne dais at its designated 1780,865 mark.
# The camera sees only his boots beside the boy and tilts down to reveal the boy.
# n3_a1 AIR marks a backwards fall off the deck into shallow water.
WAIVE={
    # He falls over his own scarf: the whole rig is turned, the arms fly over the head.
    'ELBOW':{'c02_n2_04'},
    # The hips descend onto the stair. Contact starts only after the sit-down.
    'SEAT_MISSING':{'c02_n8_a1'},
    'HEAD_EDGE':{'c02_b1_a1','c02_n5_a2'},
    'FEET_OFF_FLOOR':{'c02_n8_a3','c02_n4_a1','c02_b1_a1'},
    'DEPTH_SCALE':{'c02_n8_a3'},
}
