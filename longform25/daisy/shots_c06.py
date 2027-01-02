"""One kitchen light. The broken pencil, and the hand that almost rings."""
from copy import copy
from filmkit import core
from dy_kit import *

G=globals()
kitchen='dy_canteen+evening'
old='dy_room9_old'
door='dy_remy'
def cut(id,*shots,cues=()):
    groups={'p1':(3,5),'p2':(5,),'p4':(2,3,3),'b1':(5,),'p5':(5,)}
    if id in groups:
        for shot in shots:shot.bubble_groups=groups[id]
    line(G,'c06_'+id,*shots,cues=cues)

def window(f):
    def night(c):
        rect(c,-50,-50,2500,1450,'131435',.64)
        halo(c,1086,638,240,225,'ff9c32',.72)
        for i in range(2):
            for j in range(2):
                rect(c,1053+i*35,577+j*61,30,55,'ffdf8a')
    f.put(2800,night)

def menu_edge(f,x,y):
    # Tight reverse angle: the near corner of the serving board and its hook.
    def paint(c):
        with T.at(c,x,y,1.42):
            box(c,-36,-520,465,546,'9c593a',14,4)
            box(c,-22,-508,435,518,'253834',6,3)
            box(c,62,-18,48,12,'fff1cd',4,0)
            oval(c,0,0,8,8,'d2a15e',2)
            with T.at(c,0,0,1,.075*sin(pi*f.p)):
                stroke(c,[(0,3),(0,91)],'fff6dc',5)
                for j in range(7):stroke(c,[(-2,7+j*12),(2,11+j*12)],'c73230',3)
                T.pencil(c,0,117,9,745,-pi/2,'hers',False)
                stroke(c,[(-5,91),(5,91)],'c73230',4)
    f.put(1290,paint)

def scrub(f):
    menu_edge(f,1060,421)
    w=sin(6*pi*f.p)*(1-f.u(.62,.89))
    f.on('PLUM','pot',props=False,emo='focused',look=(.55*w,.86),
         motion_yaw=0,face_yaw=.18,lean=.04*w,arms_front=True,reach={'l':(-.22,-.6),'r':(.18+.08*w,-.63)},
         elbows={'l':(-.18,-.51),'r':(.17,-.48)},
         after=lambda c,r:T.sponge(c,*r['hands']['r'][:2],700))
def cook(f):
    f.on('PLUM','plum',emo='smile',look=(.86,.12),face_yaw=.56)
cut('n1',S('dy_front+evening',V(1100,609,2020),window,parallax='branch',pan=(0,0,.92),push=1.22,transition='in'),
    S(kitchen,V(706,543,1030),scrub,live=dict(inside=True,steam=.44),pan=(0,0,.92),push=1.13),cues=["mrs"])
def talk(paint=cook,**opts):
    return S(kitchen,V(1435,472,1190),paint,live=dict(steam=.2),**opts)
cut('p1',talk(pan=(0,0,.92),push=1.07))

def serve(f):
    a=f.u(.03,.57)
    f.on('PLUM','plum',props=False,emo='smile',reach={'r':(.18+.105*a,-.61)},arms_front=True)
    def dish(c):
        x=1170+139*f.u(.04,.85)
        oval(c,x,643,68,9,'723e31',0,.55)
        T.soup(c,x,615,610,t=f.t)
    f.put(1050,dish)
def boy(f):
    q=f.u(.12,.42)
    f.on('BEN',(1490,1080),d=-1,emo='sad',face_yaw=-.58+1.16*q,
         look=(-.85+1.7*q,.39-.98*q),face_roll=-.06+.13*q)
    f.put(1050,lambda c:T.soup(c,1309,615,610,t=f.t))
def string(f,part=0):
    # Support the shaft before it lifts. The hand and set share the knot pivot.
    turn=(.65*f.u(.28,.97),.65+.35*f.u(),1+.24*f.u(.18,1))[part]
    f.live(near=1,focus=f.u(.05,.47) if not part else 1,turn=turn,swing=0)
    def palm(c):
        angle=(turn-1)*pi/2
        with T.at(c,1910,519+91*3.9,1,angle):
            T._arm(c,-46,50+(0 if part else 208*(1-f.u(.02,.29))),43,'f4ddbe','a8714a',.7)
    f.put(1299,palm)

@T._plate
def read_half(c,u,t):
    T.grad(c,-120,-120,2200,1320,'1a141e','553019')
    halo(c,950,510,1147,656,'d39240',.6)
    p=T.ease(u*1.44)
    with T.at(c,970,548,1,.38*(1-p)+.04*sin(pi*p)):
        T._arm(c,360+210*p,354,308,'f4ddbe','a8714a')
        T.pencil(c,0,0,9,17400,0,'hers',roll=-2.42*(1-p))
        T._knot(c,591,-65,t)
cut('n2',S(kitchen,V(1425,477,1200),serve,pan=(8,0,1.035)),
    S(kitchen,V(1595,465,991),boy,pan=(70,-5,1.08)),
    S(kitchen,V(1850,957,591),string,pan=(0,0,.92),push=1.14),
    S(kitchen,V(1818,935,386),lambda f:string(f,1),pan=(0,-58,1.07)),
    S(kitchen,V(1825,875,300),lambda f:string(f,2),pan=(0,-35,1.04)),
    cues=['and you look',"there's","it's broken","you've seen"])
cut('n3',ins(lambda f,c:read_half(c,min(1,f.p*2.1),f.t),still=True))
cut('n4',ins(lambda f,c:T.ins_fit(c,.54*f.u(.02,.71),f.t),pan=(0,0,1.018)),
    ins(lambda f,c:T.ins_fit(c,.54+.46*f.p,f.t),pan=(0,0,1.025)),cues=['please'])
cut('p2',talk(lambda f:f.on('PLUM','plum',emo='shock',look=(.75,.6),arms_front=True,reach={'r':(.23,-.67)},after=lambda c,r:T.ladle(c,*r['hands']['r'][:2],500,rot=-1.08)),still=True))

def memory(f):
    A.class_sit(f,lambda i:'smile' if i==13 else 'mixed')
    def dissolve(c):
        c.save();c.identity_matrix()
        for i in range(5):
            halo(c,i*480,547-750*f.u(0,.52),740,920,'ffeac1',1-f.u(0,.52))
        c.restore()
    f.put(2800,dissolve)
def teacher(f):
    A.class_sit(f,'focused')
    f.on('HEADMASTER',(1160,753),'point',d=1,props=False,mouth=.35+.25*sin(f.p*29),emo='focused')
def raised(up,**kw):
    return HAND('CROW7',old+'_close',up=up,emo='sad',mem=True,d=-1,x=850,y=1155,live=dict(desks=False),**kw)
cut('n5',S(old+'_close',V(1180,897,905),memory,mem=True,pan=(0,0,.92),push=1.12),
    S(old+'_close',V(871,887,912),lambda f:A.class_sit(f,'mixed'),mem=True,pan=(-60,0,1.13)),
    S(old+'_back',V(1175,570,1210),teacher,mem=True,pan=(0,0,.92),push=1.1),
    raised((.12,.61)),cues=['one day','the teacher','and he'])
def laughter(f):
    def mood(i):
        if i==12 and f.s.shot.action=='c06_n6_a4':
            h=1-f.u(.12,.76)
            angle=2.91*(1-h)+.22
            flex=.63*sin(pi*h)
            elbow=(.052+.18*sin(angle+flex),-.495-.18*cos(angle+flex)-.046*h)
            hand=(elbow[0]+.18*sin(angle-.12-flex),elbow[1]-.18*cos(angle-.12-flex)-.05*h)
            lead=M.lead(-1)[1]
            return dict(emo='sad',look=(.28,.42),arms_front=True,
                        reach={lead:hand,'l':(-.145,-.23)},elbows={lead:elbow})
        if i==12:return dict(emo='sad',look=(.3,.42))
        if i==13:return dict(emo='sad',look=(-.8,.1))
        return ('giggle','laugh','smile','giggle','happy')[i%5]
    A.class_sit(f,mood)
cut('n6',S(old+'_row',V(1530,805,823),laughter,mem=True,pan=(-222,62,1.06)),
    raised(lambda f:1-.58*f.u(.04,.6),look=(.85,.69)),
    raised(lambda f:.42+.58*f.u(.09,.32),mouth=lambda f:.45*sin(pi*f.u(.72,.92))),
    S(old+'_row',V(965,884,864),laughter,mem=True,pan=(174,-22,.57)),
    cues=['he thought','so he','and they'])

def treasure(c,r):
    (x,y),(a,b)=[r['hands'][h][:2] for h in ('l','r')]
    halo(c,(x+a)/2,(y+b)/2,96,75,'ffca48',.66)
    T.pencil(c,(x+a)/2,(y+b)/2,9,850,0,letters=False)
def handoff(c,r,f):
    x,y=r['hands']['l'][:2]
    u=f.u(.06,.53)
    a=x-21-420*u
    stroke(c,[(a-495,y+85),(a,y)],'82375d',46)
    oval(c,a,y,21,21,'a8714a',2)
    treasure(c,r)

def gift(f):
    A.class_sit(f,'focused',skip=['CROW7','PLUM7'])
    f.sit('CROW7','ben','sit',-1,over=dict(emo='sad',arms_front=True,look=(0,.65),
        reach={'l':(-.245,-.46),'r':(-.125,-.46)},elbows={'l':(-.15,-.33),'r':(.015,-.32)}),after=lambda c,r:handoff(c,r,f))
def absent(f):
    A.class_sit(f,lambda i:'sad' if i==13 else 'focused',skip=['CROW7'])
def remember(f):
    menu_edge(f,1320,376)
    f.on('PLUM','plum',emo='sad',look=(.2,.56),mouth=core.speaking(f.s.shot,f.T))
cut('p3',S(kitchen,V(1077,463,645),remember,push=1.08,dlg=False),
    ins(lambda f,c:T.ins_snap(c,.44*f.p/.718 if f.p<.718 else .44+1.5*(f.p-.718),f.t),mem=True,dlg=False),
    S(old+'_close',V(796,879,550),gift,mem=True,pan=(0,0,.92),push=1.17,dlg=False),
    S(old+'_close',V(931,922,1020),absent,mem=True,still=True,dlg=False),
    cues=['broke','he held','and the next'])

def cart(f):
    x=1045+148*f.p
    def bed(c):
        for dx in (-293,307):
            oval(c,x+dx,1095,97,97,'432b29',6)
            oval(c,x+dx,1095,74,74,'bd9058',6)
            for i in range(6):
                a=i*pi/3+148*f.p/73
                stroke(c,[(x+dx,1095),(x+dx+69*cos(a),1095+69*sin(a))],'663e2d',8)
        box(c,x-470,956,950,74,'8f5338',10,6)
        stroke(c,[(x+479,977),(x+871,827)],'59372c',25)
        for i in range(2):
            box(c,x-422,820+i*69,820,72,'e8cda6',31,5)
            for j in range(14):rect(c,x-380+j*54,827+i*69,12,59,'b77759',.65)
        T.suitcase(c,x-253,584,394)
    f.put(1100,bed)
    f.on('CROW7',(x+91,945),'sofa',1,k=470/K.PPM,z=1140,mouth=0,after=treasure,emo='sad',
         look=(.6,.2),arms_front=True,reach={'l':(-.06,-.42),'r':(.06,-.42)})
def eviction(f,c):
    # His family's notice predates his firm. No crow stamp.
    T._wood(c)
    box(c,65,60,1790,954,'68392f',55,12)
    for i in range(57):stroke(c,[(123+i*30,110),(114+i*30,962)],'c28c51',16,.58)
    with T.at(c,945,535+255*(1-f.u(.02,.54)),1,.13-.19*f.u(.02,.54)):
        box(c,-795,-332,1630,709,'3a2532',9,0,.51)
        box(c,-825,-360,1650,712,'f0cf99',6,5)
        for i in range(25):halo(c,802*sin(i),325*cos(9*i),142,94,'a45524',.23)
        for y in (-146,146):rect(c,-817,y,1634,6,'ad7547',.33)
        T._txt(c,'MOVE OUT BY FRIDAY',0,50,143,1390)
cut('n7',ins(eviction,mem=True,pan=(0,0,1.024)),S('dy_street',V(1110,805,1590),cart,parallax='branch',pan=(110,0,1.04),mem=True),cues=['by friday'])
def turning(f):
    def pencil(c,r):
        x,y=r['hands']['l'][:2];a,b=r['hands']['r'][:2]
        T.pencil(c,(x+a)/2,(y+b)/2,9,1080,0,'hers',False,roll=f.p*pi)
        # The free cord sags between the knot and the menu pin.
        X,Y=(x+a)/2+36,(y+b)/2
        cord=[(X+(1910-X)*u,Y+(519-Y)*u+74*u*(1-u)) for u in (i/92 for i in range(93))]
        stroke(c,cord,"fff4d9",5)
        for i in range(0,92,2):stroke(c,cord[i:i+2],"c52d32",4)
        stroke(c,[(X-1,Y-5),(X+1,Y+5)],"a8262a",5)
    f.on('PLUM','plum',props=False,motion_yaw=0,face_yaw=.18,emo='sad',look=(.12+.71*f.u(.58,.86),.78-.94*f.u(.58,.86)),
         arms_front=True,reach={'l':(-.07,-.625),'r':(.07,-.625)},elbows={'l':(-.17,-.45),'r':(.18,-.45)},after=pencil)
cut('p4',S(kitchen,V(1160,530,810),turning,pan=(0,0,.92),push=1.11))

# Two timeline rows, one walk. The posts mask the two wardrobe/age changes.
def years(f):
    parts=[s for s in core.registry().shots if s.action in ('c06_n8_a1','c06_n8_a2')]
    q=copy(f);q.s=copy(f.s)
    q.s.length=sum(s.duration for s in parts)
    q.t=f.t+(parts[0].duration if f.s.shot.action==parts[1].action else 0)
    q.p=q.t/q.s.length
    grow.paint(q)
@T._plate
def city_plan(c,u,t):
    with T.at(c,960,540,1,-.055):
        box(c,-875,-447,1750,905,'fff0bf',12,6)
        c.save()
        c.rectangle(-848,-422,1696,854);c.clip()
        rect(c,-849,-423,1700,858,'e9d29e')
        # Lots darken across the paper, stopping at the one red school.
        for i in range(9):
            for j in range(5):
                x,y=-836+i*190,-408+j*171
                if (i,j) in ((3,2),(4,2)):continue
                if (i,j) in ((1,1),(6,4),(5,0)):
                    box(c,x,y,157,130,'94ad74',18,2)
                    for k in range(7):
                        oval(c,x+25+51*(k%3),y+21+40*(k//3),14,14,'597954',1)
                    continue
                for k in range(2+i%2):
                    w=147//(2+i%2)
                    h=54+((i+5*j+3*k)*23)%66
                    box(c,x+k*w,y,w-8,h,'c69b68',3,2)
                    rect(c,x+k*w,y,w-8,h,'463737',.85*ramp(u,(i+j)*.036,.22+(i+j)*.036))
                    if h<95:box(c,x+k*w,y+h+8,w-8,118-h,'95724f',3,1)
        river=[(-660+103*sin(i*.21),-450+20*i) for i in range(48)]
        stroke(c,river,'557f80',83)
        stroke(c,river,'8cbdb6',72)
        roads=[[(-860,y),(865,y)] for y in (-252,261)]
        roads.extend([[(-300,-441),(-300,450)],[(299,-443),(299,450)],
                      [(-865,371),(-300,18),(24,-248),(499,-458)],
                      [(140,451),(315,228),(872,14)]])
        for col,width in [('947755',43),('fff6d4',34),('e9b868',5)]:
            for road in roads:stroke(c,road,col,width)
        c.restore()
        halo(c,-100,24,245,230,'ff562f',.54)
        box(c,-260,-27,300,151,'b94331',7,6)
        poly(c,[(-277,-24),(-233,-71),(7,-71),(44,-24)],'613738',5)
        for j in range(2):
            for i in range(4):box(c,-239+i*47,-4+j*57,28,41,'ffdc86',2,3)
        box(c,-49,-159,117,283,'d34a32',4,6)
        poly(c,[(-63,-155),(9,-238),(83,-155)],'56313b',5)
        oval(c,9,-94,46,46,'fff4ce',6)
        stroke(c,[(9,-125),(9,-94),(31,-83)],'432b2c',7)
        oval(c,9,12,22,22,'412f36',4)
        box(c,-13,69,45,53,'5f3031',2,3)
        stroke(c,[(71,35),(174,-66),(270,-66)],'ae2c25',9)
        oval(c,76,35,20+4*sin(3*pi*u),20+4*sin(3*pi*u),'ea3421',4)
        box(c,217,-146,593,162,'fff4d9',9,5)
        T._txt(c,'ROOM NINE',514,-31,92,531,'a33125')

ages=(.29,.59)
grow=GROW(at=ages,speed=.83,post_scale=.22)
cut('n8',S('living_room',(1200,675,1),years,flat=True,locked=True),
    S('living_room',(1200,675,1),years,flat=True,locked=True),
    ins(lambda f,c:city_plan(c,f.p,f.t),pan=(0,0,1.026)),cues=['again','and last'])
def vigil(f):
    # Glass top y=582. Hands stay planted while his shoulders breathe.
    f.on('CROW',(1378,1100),d=-1,bend=.405+.009*sin(2*pi*f.p),k=391/K.PPM,emo='sad',
         look=(.05,1),face_yaw=-.75,face_roll=.48,arms_back=False,
         arms_front=True,reach={'l':(-.251,-.666),'r':(-.182,-.666)},
         elbows={'l':(-.098,-.654),'r':(-.021,-.591)})
    f.put(1102,lambda c:halo(c,1200,556,151,188,'ffce79',.41))
cut('n9',S('dy_empty',V(1230,474,705),vigil,live=dict(inside='his'),pan=(0,0,.97),push=1.07),
    S('dy_empty',V(1240,646,1690),vigil,live=dict(inside='his'),still=True),cues=["it's"])
def confess(f):
    f.on('BEN',(1490,1080),d=-1,emo='sad',look=(-.9,.28),reach={'l':(-.115,-.61)},arms_front=True)
    f.put(1050,lambda c:T.soup(c,1309,615,610,t=f.t))
cut('b1',S(kitchen,V(1370,455,1300),confess,pan=(8,0,1.035)))
cut('p5',talk(lambda f:f.on('PLUM','plum',emo='surprise',look=(.9,.05))))
def decide(f):
    menu_edge(f,1262,401)
    f.on('PLUM',(1080,950),d=-1,look=(-.8,.56),emo='smile' if f.p>.66 else 'sad')
def refill(f):
    menu_edge(f,1262,401)
    lift=f.u(.02,.28)-.75*f.u(.91,1)
    tip=1.48*(f.u(.16,.61)-f.u(.78,.99))
    def scoop(c,r):
        x,y=r['hands']['l'][:2]
        X,Y=x-146,y-112
        stroke(c,[(x-13,y-10),(X,Y)],'49333a',20)
        stroke(c,[(x-13,y-10),(X,Y)],'d7b073',13)
        def carrot(a,b,angle):
            with T.at(c,a,b,1,angle):
                box(c,-19,-9,38,18,'ed6415',7,2)
                oval(c,12,0,6,8,'ffb344',1)
        with T.at(c,X,Y,1,-tip):
            oval(c,0,0,79,24,'46343a',4)
            for i in range(10):
                slide=f.u(.16+.042*i,.29+.042*i)
                if slide<1:
                    carrot((-49+26*(i%5))*(1-slide)-74*slide,
                           (-5-17*(i%2))*(1-slide)-12*slide,i+.7*slide)
            poly(c,[(-79,0),(-68,29),(-42,47),(34,47),(65,33),(79,0)],'9cabb0',4)
            stroke(c,[(-78,0),(-38,9),(34,9),(77,0)],'fff5cc',7)
            stroke(c,[(-49,19),(-32,33),(-14,34)],'d5edef',6)
        for i in range(10):
            a=(f.p-.29-.042*i)/.23
            if 0<=a<1:
                # Sample the lip at release. During the pour the wrist stays up.
                angle=1.48*ramp(.29+.042*i,.16,.61)
                sx=X-74*cos(angle)-12*sin(angle)
                sy=Y+74*sin(angle)-12*cos(angle)
                carrot(sx-(55+24*sin(i))*a,sy+(514-sy)*a*a,i+6*a)
    f.on('PLUM',(1080,950),d=-1,emo='smile',look=(-.82,.1),props=False,
         arms_front=True,elbows={"l":(-.225,-.59-.09*lift)},reach={'l':(-.26-.03*lift,-.76-.14*lift)},after=scoop)
    f.live(fill=f.u(.35,.97),steam=f.u(.4,1))
def place(f):
    def laid(c):
        # The saved place. A folded checked napkin and a polished soup spoon.
        with T.at(c,1696,955,1,-.12):
            box(c,-69,-32,146,72,'552b24',6,0,.48)
            box(c,-74,-40,146,72,'fff3d8',5,2)
            for a in range(-62,74,18):rect(c,a,-39,7,70,'bd5144',.28)
            for b in range(-34,29,14):rect(c,-73,b,144,5,'b64a3a',.29)
            poly(c,[(-73,-39),(20,-39),(-73,12)],'fff6da',1)
            stroke(c,[(-38,5),(48,3)],'574139',10)
            stroke(c,[(-38,3),(48,1)],'e5ded4',6)
            oval(c,-38,2,22,11,'928a8b',2)
            oval(c,-43,-1,13,4,'fff3d7',0)
        oval(c,1450,969,158,36,'402633',0,.6)
        oval(c,1450,953,146,31,'ffedbf',4)
        poly(c,[(1323,961),(1531,912),(1531,977)],'fffae4',2)
        T.roll(c,1437,920,1090)
        halo(c,1480,917,316,194,'ffbf51',.31)
    f.put(1300,laid)
cut('n10',S(kitchen,V(846,532,1110),decide,live=dict(steam=0),tilt=46),
    S(kitchen,V(867,443,968),refill,tilt=34),
    S(kitchen,V(1580,774,1010),place,pan=(-16,6,1.055)),cues=['and then','tomorrow'])
def leave(f):
    f.walk('BEN',1530,2350,1080,speed=.65,emo='sad',look=(.48,.61))
cut('n11',S(door,'door',lambda f:f.walk('BEN',1730,1530,1080,speed=.69,emo='sad',look=(-.6,.12)),pan=(0,0,.92),push=1.07),
    HAND('BEN',door,x=1530,y=1080,d=1,up=(.04,.74,.55),emo='sad',look=(-.8,.15),
         face_yaw=lambda f:-.57,motion_yaw=lambda f:-.24,
         reach=lambda f:{'l':(-.144-.083*f.u(.04,.46),-.38-.343*f.u(.04,.74)),'r':(.13,-.41)},
         elbows=lambda f:{'l':(-.163-.048*f.u(.08,.62),-.53-.025*f.u(.12,.76))}),
    S(door,'window',lambda f:None,live=dict(watch=True),tilt=50),
    S(door,'walk',leave,parallax='branch',live=dict(watch=True),pan=(65,0,.97),transition='out'),
    cues=['you put','and then',"it's always"])

# GROW keeps Crow at a fixed screen x. The paving travels by M.pose travel
# with each stride. At each lamp crossing an older rig replaces the last.
WAIVE={
    'WALK_IN_PLACE':{'c06_n8_a1','c06_n8_a2'},
    'POP':{'c06_n8_a1','c06_n8_a2'},
    # Each inscription rotates WITH its shaft. The detector measures
    # against a horizontal panel. Both words stay on wood through the snap.
    'TEXT_OUT':{'c06_p3_a2'},
    # lead 2 Jan: one frame while the raised arm falls, looked at
    'ELBOW':{'c06_n6_a4'},
}
