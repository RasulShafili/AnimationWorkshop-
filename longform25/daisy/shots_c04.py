"""Wednesday. The space between the two desks."""
from dy_kit import *
G=globals()
# Saturday's loan and Monday's return are different days in the same hall.
NEW_TIME={'c04_n3_02','c04_n3_03'}
room='dy_room9'
back=room+'_back'
pair=room+'_close'
clock=dict(clock=(9,0))
def teacher(f):
    if f.id=='c04_n6':
        def light(c):
            # The window mullion leaves a narrow band of green in the light.
            for x,w in ((842,94),(954,29)):
                poly(c,[(x,231),(x+w,231),(x+w+282,617),(x+282,617)],'e5fcf5',0,.115)
            for j in range(13):
                oval(c,1010+52*sin(j*5),398+73*cos(j)+8*f.p,1.1,1.1,'ffffff',0,.38)
        f.put(4,light)
    f.on('CROW',(1150,753),'stare',1,eyes=.58*f.u(.28,.72),lean=.017*f.u(.1,.86),look=(.53*f.u(.1,.76),.25))
def soft_foreground(c,paint,r):
    # Record at plate resolution, then downsample only the painted layer.
    c.push_group()
    paint(c)
    layer=c.pop_group()
    def composite(q):
        q.set_source(layer)
        q.paint()
    soft_layer(c,composite,r)

def foreground_heads(f):
    teacher(f)
    def students(c):
        for i,x in enumerate((928,1420)):
            y=1012+i*52
            P.person(c,'KID'+str(i+1),x,y,f.t,1,f.k(y),'idle',view='back',no_shadow=True)
    f.put(1800,lambda c:soft_foreground(c,students,12))

def near_window(f):
    from filmkit import core
    f.on('CROW',(1110,1040),'stare',1,view='three',look=(.8,.45),
         mouth=core.speaking(f.s.shot,f.T))
    def glass(c):
        poly(c,[(471,80),(862,80),(1630,948),(1210,948)],'fff3c4',0,.16)
        box(c,600,757,1060,350,'85482e',5,4)
        box(c,595,749,1070,26,'d79b58',4,3)
        T.case(c,1323,706,905)
    f.put(1700,glass)
    f.put(2900,lambda c:TALKBOX(c,f.s.shot,f.T,f.s.rigs['CROW'],{}))

def over_blue(f):
    teacher(f)
    def shoulder(c):
        P.person(c,'BEN',1370,1010,f.t,-1,1.54,'idle',view='back',no_shadow=True)
    f.put(1820,lambda c:soft_foreground(c,shoulder,11))

def master(view,**kw):
    return S(back,view,teacher,live=dict(clock=(9,0),rows=[],board=''),**kw)
def warm(f):
    q=f.u(.01,.42)
    def act(i):
        if i==12:
            p=M.sit_down(q,-1,'BEN')
            feel=f.u(.18,.48)
            p.update(emo='surprise',face_yaw=-.72+.99*feel,face_roll=.28*feel,
                     look=(.72*feel,1),arms_front=True,
                     reach={'r':(.095,-.39+.18*q),'l':(-.23,-.4)})
            return p
        return 'focused'
    A.class_sit(f,act,rows=[3])
line(G,'c04_n1',S(back,V(1758,267,462),lambda f:None,live=dict(rows=[],clock=(9,0),board=''),transition='in'),
     S(back,V(1185,482,716),foreground_heads,live=dict(rows=[],board=''),pan=(-17,0,1.065)),
     S(pair,V(881,773,1055),warm,tilt=83),cues=['behind his desk','but your'])
def statement(f):
    # Filmkit locks a dialogue beat for a whole line. Use its same VO and
    # bubble alignment on both sides of the cut from the case to his eyes.
    from filmkit import core
    f.on('CROW',(1150,753),'stare',1,front=True,eyes=.41,
         mouth=core.speaking(f.s.shot,f.T),lean=.011*f.u(),look=(.53,.25))
    f.put(2900,lambda c:TALKBOX(c,f.s.shot,f.T,f.s.rigs['CROW'],{}))
line(G,'c04_c1',S(pair,V(1200,541,934),near_window,live=dict(desks=False),dlg=False,tilt=25),
     S(back,V(1240,469,521),statement,live=dict(rows=[],board=''),dlg=False),cues=["and it's yellow"])
def drawing(f):
    A.class_sit(f,lambda i:dict(emo='focused',lean=-.15,look=(-.5,.85),
        arms_front=True,reach={'r':(-.25+.022*sin(f.p*16),-.47),'l':(-.13,-.4)},elbows={'r':(-.07,-.44)}) if i==13 else 'fear',rows=[3])
    def pen(c):
        r=f.s.rigs['REMY']
        x,y=r['hands']['r'][:2]
        T.pencil(c,x+11,y-14,16,386,-.83,'plain',col='cb5140')
        import la_hands
        la_hands.grasp(c,'REMY',r,'r')
    f.put(1120,pen)
line(G,'c04_n2',S(room,V(1230,803,1640),lambda f:A.class_sit(f,'surprise'),live=clock),
     S(room,V(1180,729,2240),lambda f:DOMINO(f,at=(0,.84),order=sorted(range(30),key=lambda i:-i%6,reverse=True)),pan=(225,-36,1.035),live=clock),
     S(pair,V(1298,762,700),drawing),cues=['and then','they look at remy'])
def ruler(c,x,y,h):
    with T.at(c,x,y,h/500,-.25):
        box(c,-105,-12,130,24,'ffd57c',3,2)
        for j in range(23):rect(c,-99+j*5,-11,1,6+5*(j%5==0),'914222')
def borrow(f):
    f.on('BEN',(846,1120),'idle',1,emo='smile',reach={'r':(.27,-.55)})
    f.on('REMY',(1140,1120),'idle',-1,emo='happy',reach={'l':(-.27+.13*f.u(.3,.76),-.55-.08*f.u(.3,.76))},after=held(ruler,'l'))
def fish(f):
    f.walk('REMY',760,1570,1130,speed=.67,emo='happy',reach={'r':(.20,-.397)},after=held('pram',t=f.p*6))
def bow(f):
    q=sin(pi*f.u(.03,.65))**2
    f.on('REMY',(1450,1130),lean=.28*q,face_roll=.20*q,blink=q,emo='smile',reach={'r':(.20,-.397)},after=held('pram',t=f.p*7))
    f.on('KID5',(1910,1120),'whisper',1,emo='happy')
    f.on('KID7',(2110,1110),'laugh',-1)
hall='dy_corridor'
line(G,'c04_n3',S(hall,V(1000,750,1024),borrow,mem=True),
     S(hall,V(1000,859,1310),fish,track=chase(760,859,.67,move='walk',lead=167,k=SL.ppm(hall,1130)/K.PPM,who='REMY',end=1570),mem=True),
     S(hall,V(1670,859,1430),bow,pan=(84,0,1),mem=True),cues=['he once','he always'])
def satchel(c,x,y,h):
    with T.at(c,x,y,h/500):
        box(c,-31,0,62,52,'502e28',13,5)
        box(c,-18,11,36,39,'be8554',7,0)
        box(c,-84,30,168,148,'784235',19,5)
        box(c,-76,65,152,104,'a96238',16,4)
        box(c,-84,32,168,67,'cc8149',13,4)
        box(c,-12,82,24,33,'fbc462',4,3)
def spill(f,c):
    T._wood(c)
    q=f.u(.03,.53)
    with T.at(c,949,400-55*q,3,-2.86*q):
        satchel(c,0,-132,500)
        oval(c,0,-98,77,13,'42282a')
        for i in range(11):
            with T.at(c,-64+i*13,-103-(.9+.13*(i%3))*540*f.u(.46+.017*i,.92),1,(i-5)*.05):
                T.pencil(c,0,0,14,710,pi/2,'plain',col=T.COLS[i%7])
        T._arm(c,77,-21,32,'a64b59','edb88f',cos(2.86*q)-.35*sin(2.86*q),sin(2.86*q)+.35*cos(2.86*q))
line(G,'c04_n4',ins(spill),ins(lambda f,c:floor(f,c),pan=(0,0,.91)),cues=['eleven'])
def knees(f):
    lid=f.id
    wait=lid=='c04_n6'
    closing=lid=='c04_n5' and not f.g.still
    q=f.u(.3,.78) if closing else int(wait or lid in ('c04_n5','c04_n7'))
    drop=lid=='c04_n7'
    f.on('REMY',(1200,1140),'kneel',-1,emo='sad' if wait or drop or f.g.still else 'scared',
         look=(-.8*f.u(.08,.38) if wait else -.5,-.64+1.5*f.u(.14,.65)*drop),
         lean=-.06-.046*sin(pi*f.p) if lid=='c04_r1' else -.06,
         **({} if lid=='c04_r1' else dict(mouth=.34*(1-q) if not drop else 0)))
    for i,d in enumerate((-1,1)):
        a=f.u(.30+.11*i,.78+.11*i) if closing else q
        who='KID'+str(i+4)
        y=1260-i*27
        travel=M.pose('walk',1,-d,who)['travel']*K.height(who,f.k(y))
        f.on(who,(1200+d*(417-194*a),y),'walk' if 0<a<1 else 'idle',-d,t=-d*194*a/travel,view='back' if a>.38 else 'front',
             face_yaw=-d*(1-a),emo='angry',look=(-d,.6))
def gap(v,**kw):return S(pair,v,knees,live=dict(desks=False),**kw)
line(G,'c04_r1',gap(V(1060,877,950)))
line(G,'c04_n5',gap(V(1200,864,930)),gap(V(1180,808,757),still=True),cues=['and nobody'])
def keepsakes(c,x=686,y=874,k=.83):
    with T.at(c,x,y,k):
        ruler(c,44,0,445)
        for i in range(2):
            x=4+i*35
            box(c,x,-9,35,92,'f67c21',5,2)
            rect(c,x,55,35,10,'ffcd55')
            for j in range(5):stroke(c,[(x+3+j*7,83),(x+3+j*7,94)],'d15b21',4)
        for j in range(2):box(c,-6,-27+15*j,88,21,'ff8024',9,2)
def alone(f):
    A.class_sit(f,lambda i:dict(emo='shame',look=(.68,.66),face_roll=.15,face_yaw=.36,lean=-.04-.018*sin(pi*f.p)) if i==12 else 'focused',skip=['REMY'],rows=[3])
    f.put(1030,lambda c:soften(c,12))
    if f.id=='c04_n10':f.put(1210,keepsakes)
line(G,'c04_n6',gap(V(1178,793,615),pan=(0,0,1.14)),S(pair,V(850,790,650),alone),master(V(1135,444,306),tilt=-18),cues=['he just','and so'])
BUBBLE_AT['c04_c2']=(1542,912,78)
line(G,'c04_c2',master(V(1180,409,144),still=True))
def witnesses(f):
    A.class_sit(f,'focused',skip=['BEN','REMY','KID4','KID5','r3c3','r2c5'],rows=[2,3])
def ear(**opts):
    return HAND('BEN',emo='shame',look=(.51,.46),locked=True,back=witnesses,**opts)
line(G,'c04_n7',ins(lambda f,c:T.ins_sleeve(c,f.p,f.t)),ear(up=lambda f:.39*f.u(.035,.38)+.16*f.u(.62,.98)),
     ear(up=.55,scratch=(.42,.89)),gap(V(1176,780,526)),cues=['you only','ear','your ear'])
def lift(f):
    for who,x,y,d in [('KID4',650,1260,1),('KID5',1570,1233,-1)]:
        f.on(who,(x,y),'idle',d,view='back')
    a=f.u(.12,.74)
    f.on('REMY',(1190,1140),'kneel',-1,look=(-.53,.85),emo='sad',lean=-.23*(1-a),
         reach={'l':(-.24,-.353-.176*a)},after=held(satchel,'l'))
def leave(f):
    def exitdoor(c):
        def shoes(c):
            r=P.person(c,'REMY',2080,749,f.t,1,f.k(749),'idle',view='back',scarf=False,reach={'l':(-.171,-.48)})
            held(satchel,'l',m=.68)(c,r)
        A.door(c,2080,756,1-f.u(.21,.91),'day',through=shoes)
    f.put(900,exitdoor)
def return_ruler(f,c):
    q=1-f.u(.12,.65)
    with T.at(c,0,-558*q):
        # Clip above the ruler so the fringe cannot enter on this cut.
        c.rectangle(-160,194,2240,1010)
        c.clip()
        T.ins_scarf_ruler(c,0,0)
    T._arm(c,1350+950*f.u(.57,.97),460-558*q,139,T.GREEN,'7a4a30',1,-.44)
def returned(f,c):
    T._wood(c)
    return_ruler(f,c)
line(G,'c04_n8',S(pair,V(1108,916,1054),lift,live=dict(desks=False)),
     ins(returned),ins(lambda f,c:T.ins_scarf_ruler(c,f.p,f.t)),
     S(back,V(2080,701,414),leave,live=dict(rows=[],door=1)),cues=['he puts','he takes','and then'])
def floor(f,c):
    # The heels frame the last roll. Keep all eleven shafts inside the lens.
    T._wood(c)
    for x,d in [(125,1),(1790,-1)]:
        with T.at(c,x,488,1,.10*d):
            box(c,-38,-610,76,736,'694634',10,5)
            oval(c,0,123,62,14,'432628',0,.5)
            with T.at(c,0,319,1,.35*d):
                oval(c,0,14,72,177,'502d29',0,.6)
                box(c,-66,-165,132,341,'fff1d7',61,7)
                box(c,-61,-156,122,289,'6c4646',54,5)
                for y in range(-34,110,32):stroke(c,[(-39,y),(39,y)],'fff2dd',11)
    for i in range(11):
        t=f.u(.012*i,.64+.029*i)
        x=505+449*(i%3)+40*sin(i)+(-1)**i*98*(1-t)
        y=172+231*(i//3)-470*(1-t)
        with T.at(c,x,y,1,.25*sin(i*5)+.45*(1-t)):
            oval(c,6,20,168,16,'452d30',0,.34)
            T.pencil(c,0,0,14,2390,0,'plain',col=T.COLS[i%7],roll=t*14)
def applause(f):
    def mood(i):
        if i==12:return dict(emo='shame',lean=.043*f.u(.43,.8),look=(-.43,.7))
        w=.034+.048*(1+cos(24*f.p+i))
        return dict(emo='happy' if i%3 else 'laugh',arms_front=True,reach={'l':(-w,-.48),'r':(w,-.48)})
    A.class_sit(f,mood,skip=['REMY','KID16'],rows=[3,4,5] if f.g.size=='close' else None)
    f.put(1048,lambda c:keepsakes(c,1822,785,.74))
    # A congratulatory pat from the aisle behind the third row.
    a=(f.u(.1,.35)-.63*f.u(.39,.57)+.63*f.u(.59,.75)-.79*f.u(.78,.99)) if f.g.size=='close' else 0
    f.on('KID16',(2092,1000),'idle',-1,emo='happy',look=(-.82,.39),
         reach={'l':(-.21-.112*a,-.47-.098*a)},arms_front=True,z=1010)
def register(f):
    q=pi*f.u(.22,.86)
    h=K.height('CROW',f.k(753))
    x,y=1115-72*cos(q),606-78*sin(q)
    f.on('CROW',(1150,753),'stare',1,front=True,eyes=.55,look=(.47,.25),
         reach={'l':((x-1150)/h,(y-753)/h),'r':(.222,-.43)},arms_front=True)
    def shut(c):
        box(c,1115,604,97,20,'78324a',3,2)
        rect(c,1118,607,91,12,'ffeac6')
        stroke(c,[(1115,605),(1115-94*cos(q),605-100*sin(q))],'6b2437',7)
        import la_hands
        la_hands.grasp(c,'CROW',f.s.rigs['CROW'],'l')
    f.put(800,shut)
line(G,'c04_n9',S(room,V(1380,829,1660),applause,pan=(243,-66,1.03),live=clock),
     S(room,V(1901,716,864),applause,size='close',live=clock),
     S(back,V(1214,473,511),over_blue,live=dict(rows=[],board=''),pan=(25,-9,1.01)),S(back,V(1164,468,674),register,live=dict(rows=[],board='')),cues=["they've caught",'only mr','like he\'d'])
line(G,'c04_n10',S(pair,V(1026,877,1286),alone,pan=(26,0,1.03)),
     S(pair,V(1028,870,1130),alone,still=True,transition='out'),cues=['you never'])

# Keep Crow's short sentences whole across the two angles.
for action in ('c04_c1_a1','c04_c1_a2'):
    MOVES[action].bubble_groups=(3,5,4)
MOVES['c04_r1_a1'].bubble_groups=(4,5)
BUBBLE_AT['c04_c1']=(1230,416,76)
BUBBLE_AT['c04_r1']=(796,639,73)
