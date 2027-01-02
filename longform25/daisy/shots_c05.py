"""Thursday. The lie goes around the block and comes home to Dot."""
from dy_kit import *
G=globals()
gate='dy_front'
room='dy_room9'
def tell(f):
    return .19+.43*sin(f.p*20)**2 if .08<f.p<.78 else 0
def morning(f):
    A.class_sit(f,lambda i:dict(emo='sad',look=(.68,.65)) if i==12 else 'focused',skip=['REMY'],rows=[3])
def classlie(f):
    def act(i):
        if i==12:return dict(emo='scared',look=(-.87,0),face_yaw=-.5,mouth=tell(f))
        return dict(emo='surprise' if i%2 else 'sad',face_yaw=.64,look=(.88,0))
    A.class_sit(f,act,rows=[3,4,5],skip=['REMY'])
def home(f):
    f.on('BEN','ben','idle',1,emo='sad',look=(.72,.64),mouth=tell(f),reach={'r':(.23,-.51)})
    f.on('DOT','dot','idle',-1,emo='surprise',look=(-.8,-.81))
def bus(f):
    seat=SL.seat('dy_bus','driver')
    k=seat['ppm']/K.PPM
    h=K.height('DRIVER',k)
    x,y=M.seated_at('table','DRIVER',seat['x'],seat['y'],scale=k)
    grips={side:((gx-x)/h,(gy-y)/h) for side,(gx,gy) in zip('lr',C.wheel_hands())}
    f.sit('DRIVER','driver','table',over=dict(emo='surprise',look=(f.u(.37,.65),0),reach=grips))
    f.on('BEN','driver_talk','talk',-1,emo='shame',mouth=tell(f))
line(G,'c05_n1',S(room+'_close',V(1075,885,1210),morning,transition='in'),
    S(room,V(1590,770,1130),classlie),S('dy_home+morning',V(792,573,1230),home),
    S('dy_bus','pair',bus,pan=(-108,0,1)),cues=['you tell','you tell','you tell'])
def hop(f):
    f.on('DOT',(710,1230),'jump',-1,t=f.u(.25,.88)*M.MOVES['jump'].dur,look=(-.8,-.54),emo='happy')
def read(f,c):
    if not 1/3<=f.p<2/3:
        T.ins_sign_reads(c,f.p,f.t,'STOP' if f.p<1/3 else 'NO DOGS')
        return
    grad(c,-200,-200,2400,1500,'accfd2','ffdfb3')
    B.skyline(c,840,pan=15*f.p)
    rect(c,-200,628,2400,640,'c79776')
    for x in range(-110,2120,205):
        box(c,x,-190,67,1600,'303441',6,6)
        rect(c,x+8,-190,12,1600,'56566a')
    for y in (95,694):
        box(c,-200,y,2220,82,'33313c',6,6)
    box(c,392,152,1136,406,'752c28',25,10)
    box(c,409,165,1102,365,'b94033',18,5)
    for x in (452,1468):
        for y in (212,484):oval(c,x,y,13,13,'f9cb88',3)
    label(c,'PUSH',960,437,236,'fff5dc')
    for x in (194,1532):
        box(c,x,652,201,286,'272736',21,9)
        box(c,x+21,677,159,178,'92816b',12,5)
    box(c,234,727,1446,148,'463d41',24,10)
    box(c,234,703,1446,121,'e5ad55',22,8)
    rect(c,253,721,1406,19,'ffe09a')
def sign(f,c):T.ins_sign_reads(c,f.p,f.t,'DEMOLITION')
def point(f):
    f.on('DOT',(705,1230),'point',-1,emo='smile',look=(-.9,-.27),reach={'l':(-.355,-.55-.115*f.u(.44,.75))})
line(G,'c05_n3',S(gate,V(771,1110,700),hop,air=True,pan=(-94,24,1.04)),
     ins(read),ins(sign),cues=['she\'s just','even the'])
line(G,'c05_d1',S(gate,V(665,1086,459),point,pan=(-26,0,.95)))
def city_mark(f,c):
    # Let the bird sit on the same point across the cut. Pull the city
    # out of the close-up only after the matching silhouette has read.
    q=f.u(.17,.91)
    grad(c,-200,-200,2400,1500,'9dc6d8','fff0d0')
    B.skyline(c,1130,cranes=True,pan=43*q)
    with T.at(c,960,540,1-.69*q):
        B.jib(c,0,3600,0,-220,184)
        B.jib(c,-1720,-690,4270,-2020,143)
        stroke(c,[(-1720,-690),(0,-1740),(4270,-2020)],'29282f',42)
        box(c,-1065,-940,1940,1320,'29282f',30,15)
        box(c,-941,-804,1691,528,'95b3ab',14,12)
        rect(c,-870,271,1654,22,'e5a739')
        for i in range(6):box(c,-839,-220+i*72,311,31,'15151f',10,3)
        T.crow(c,0,0,479,'fffcea')
def glass_mark(f,c):
    q=f.u(.13,.86)
    T._room(c)
    box(c,-180,683,2270,530,'a86042',6,9)
    for i in range(3):rect(c,-170,734+i*117,2260,9,'6b392c')
    m=16500-10100*q
    T.case(c,960,540-.037*m+246*q,m)
def match(which):
    if which=='sign':
        return ins(lambda f,c:T.ins_crow_match(c,f.p,f.t,'sign'),push=1.18,pan=(0,0,.97))
    return ins(city_mark if which=='crane' else glass_mark,pan=(0,0,.95))
line(G,'c05_n4',match('sign'),match('crane'),match('case'),cues=['it\'s on every','and it\'s on'])
def hat(c,x,y,h):
    with T.at(c,x,y,h/500,.43):
        box(c,-55,0,110,68,'272431',14,4)
        rect(c,-55,43,110,15,'574453')
        oval(c,0,64,88,10,'221f2a')
def owner_at_gate(f):
    f.on('CROW',(730,1245),'idle',1,look=(.88,-.35-.65*f.u(.02,.27)),face_yaw=.71,face_roll=-.36*f.u(.02,.32),after=held(hat,'l'))
def week(f):
    # Three memories share the phrase "learned all your names".
    if .30<=f.p<.64:
        LEAN(f,None,'forward',(.31,.60),scarf=True)
        return
    def room_light(c):
        with T.at(c,0,0,1.25):
            T._room(c)
            box(c,538,36,1342,870,'804e38',14,9)
            box(c,568,65,1280,813,'314f4d',3,6)
            poly(c,[(325,30),(701,30),(1473,988),(955,988)],'ffeec5',0,.12)
    f.put(1460,room_light)
    if f.p<.30:
        f.on('CROW',(1020,1155),'egg',1,z=1520,view='three')
    else:
        q=f.u(.65,.91)
        f.on('CROW',(1020,1155),'idle',1,z=1520,view='three',brow=.57*q,
             reach={'l':(-.16,-.41),'r':(.18+.055*q,-.45-.31*q)},
             elbows={'r':(.14,-.52)},arms_front=True)
    def table(c):
        box(c,242,926,2000,412,'884930',9,6)
        box(c,234,896,2016,62,'d79759',7,6)
        T.case(c,1300,862,785)
    f.put(1680,table)
# Deliberate hard cuts at .30 and .64 of the same brief phrase, between
# the teacher and the reverse view of his pupils. Both full casts change.
WAIVE={'POP':{'c05_n5_02'}}
line(G,'c05_n5',S(gate,V(819,994,981),owner_at_gate,whip=V(1409,332,1030),pan=(0,0,.91),live=dict(clock=(15,10))),S(room,V(1020,699,1030),week,mem=True),
    ins(sign),cues=['he\'s learned','and tomorrow'])
def relief(f):
    q=f.u(.41,.76)
    f.on('BEN',(920,1230),'idle',1,lean=.12*(1-q),face_roll=.17*(1-q),look=(.4,.71-.94*q),
         emo='smile' if q>.65 else 'sad',reach={'r':(.17,-.46-.17*q)})
def judge(f):
    f.walk('BEN',920,1144,1230,speed=.48,emo='smile',face_roll=-.09)
def scales(f,c):
    with T.at(c,960,540,.865):
        c.translate(-960,-540)
        T.ins_scales(c,f.u(.23,.97),f.t)
line(G,'c05_n6',S(gate,V(946,1040,416),relief,tilt=-19),
     S(gate,V(990,1092,683),judge,track=chase(920,1092,.48,move='walk',lead=65,k=SL.ppm(gate,1230)/K.PPM,end=1144)),
     ins(scales,pan=(0,0,.91)),cues=['because now','he\'s taking'])
def bend(f,c):
    T.ins_bend(c,.5*f.u(.45,.89),f.t,compact=True)
line(G,'c05_n7',ins(bend,pan=(0,0,.90),push=1.12))
def crayon(c,x,y,h):
    with T.at(c,x,y,h/453,.89):
        box(c,-6,-39,12,83,'be293e',3,2)
        poly(c,[(-6,-39),(0,-51),(6,-39)],'f65040',1)
def question(f):
    f.on('DOT',(1240,1230),'idle',-1,emo='surprise',look=(-.75,-.86),reach={'l':(-.122,-.682)},after=held(crayon,'l'))
line(G,'c05_d2',S(gate,V(1188,1092,269),question,still=True))
def kerb(f):
    y=1230
    k=f.k(y)
    a,b=f.u(.025,.50),f.u(.12,.55)
    def step(c):
        # The dropped kerb slopes between the two different seat heights.
        left,right=[y-M.seat_top(who)*K.height(who,k) for who in ('BEN','DOT')]
        poly(c,[(1119,left),(1224,right),(1224,y),(1119,y)],'957771',2)
        poly(c,[(1119,left),(1126,left-15),(1232,right-15),(1224,right)],'dfc9ad',2)
        for who,x,w in [('BEN',721,400),('DOT',1222,385)]:
            top=y-M.seat_top(who)*K.height(who,k)
            box(c,x,top,w,y-top,'957771',3,2)
            poly(c,[(x,top),(x+8,top-15),(x+w-8,top-15),(x+w,top)],'dfc9ad',2)
            for j in range(1,4):stroke(c,[(x+j*90,top),(x+j*90,y)],'684b4a',2)
            halo(c,1104 if who=='BEN' else 1247,top-3,42,9,'5a3634',.44*(a if who=='BEN' else b))
        halo(c,1204,1036,402,330,'ffc67d',.22)
        # Fallen autumn leaves sit flat on the paving.
        for x,z,r in [(1012,1089,.23),(1317,1110,-.54),(1329,1101,.62)]:
            with T.at(c,x,z,1,r):
                oval(c,0,2,11,3,'855d43',0,.28)
                poly(c,[(-9,0),(-2,-4),(5,-3),(10,0),(3,3),(-3,3)],'c97432',.5)
                stroke(c,[(-12,0),(5,0)],'ffe09b',.7)
    f.put(y-2,step)
    p=M.sit_down(a,1,'BEN')
    p.update(emo='sad',face_roll=.51*a,lean=.24*a,look=(.26,.86),
             reach={'l':(.104,-.56+.254*a),'r':(.221,-.56+.254*a)},arms_front=True)
    def yellow(c,r):
        x,y=r['hands']['l'][:2]
        X,Y=r['hands']['r'][:2]
        # Only the length between the inner edges of the palms is visible.
        span=X-x-.053*r['h']
        T.pencil(c,(x+X)/2,(y+Y)/2,3,span/.03,0,letters=False)
    f.on('BEN',(1107,y),after=yellow,**p)
    p=M.sit_down(b,-1,'DOT')
    root=p.get('root_x',0)
    p.update(emo='sad',look=(-.84,-.47),lean=-.105*b,
             reach={'l':(root-.147-.04*b,-.652+.302*b),'r':(root+.109,-.37+.04*b)},elbows={'l':(root-.19,-.51+.1*b),'r':(root+.129,-.51+.075*b)},arms_front=True)
    f.on('DOT',(1240,y),after=held(crayon,'l'),**p)
line(G,'c05_n8',S(gate,V(1184,1067,391),kerb,tilt=49,pan=(0,0,1.055),transition='out'))

MOVES['c05_d1_a1'].bubble_groups=(1,2,5)
MOVES['c05_d2_a1'].bubble_groups=(6,)
BUBBLE_AT['c05_d1']=(774,364,75)
BUBBLE_AT['c05_d2']=(548,754,75)
