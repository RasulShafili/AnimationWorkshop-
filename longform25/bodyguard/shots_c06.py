"""Two lunches, one crate. All cuts use the final spoken line."""
from bg_kit import *
from filmkit.lib import A as actors
G=globals()
HOME='bg_home:night'
HOUSE='bg_house:night'
PORCH='bg_porch:night+open'
ICE='bg_mill:sunrise'
BRICK='bg_boiler+2'
INK='38293e'
SNOW='fff6db'
# Webb and the locker rescue are separate memories at the same school.
NEW_TIME={'c06_n8_03','c06_n10_03','c06_n10_04'}


def cocoa(f):
    def mugs(c,r):
        for hand,d in [('l',-1),('r',1)]:
            x,y=r['hands'][hand]
            T.cocoa(c,x+d*(20 if d<0 else 39),y,277,d>0,-d)
            T.grasp(c,'TOBY',r,hand)
    f.on('TOBY',(769,1095),reach={'l':(-.22,-.59),'r':(.22,-.60+.024*sin(pi*f.p))},arms_front=True,
         elbows={'l':(-.123,-.49),'r':(.125,-.49)},
         after=mugs,look=(.92,-.34),face_yaw=.41,emo='sad')


def steps(f):
    cocoa(f)
    def stairs(c):
        for i in range(4):
            x=1167+108*i
            box(c,x,1060-i*70,620,135+i*70,'8b4939',4)
            box(c,x-11,1051-i*70,642,17,'e69a56',5)
        oval(c,1240,1051,116,12,'7e544a',0,.44)
        r=M.draw(c,'sit','BEN',1340,1140,f.t,-1,f.k(1140),seat=(1340,981),
                 over={**f.face('BEN','BEN'), 'emo':'sad','look':(-.9,.28),'scarf':'f1ede4','face_yaw':-.65,'reach':{'l':(-.16,-.24),'r':(.08,-.36)}})
        f.s.rigs['BEN']=r
        x,y=r['head'][:2]
        for i in range(3):
            xx=x+(-.13+.14*i)*r['h']
            yy=y-r['h']*(.15-.035*abs(i-1))
            stroke(c,[(xx,yy),(xx-3,yy+9)],'a6ddfc',4)
    f.put(1140,stairs)


line(G,'c06_n1',S(HOME+'+outside',V(784,774,1175),cocoa,pan=(0,50,1),push=1.1,transition='in'),
     S(HOME,V(813,878,441),cocoa,pan=(11,12,1)),cues=['one of'])
line(G,'c06_t1',S(HOME,V(1032,833,923),steps))
line(G,'c06_b1',S(HOME,V(1215,780,562),steps))
line(G,'c06_t2',S(HOME,V(877,820,551),steps,push=1.06))


def bus(f):
    def shelter(c):
        box(c,772,534,911,458,'c0dfdc',8,7,.72)
        for x in (785,1168,1690):
            box(c,x,534,24,465,'496571')
        box(c,729,505,989,65,'d85339',12,5)
        box(c,724,494,1001,23,'fff7ea',12)
        box(c,652,577,18,491,INK)
        box(c,574,528,171,149,'ce483f',25,5)
        label(c,'BUS',660,605,64,SNOW)
    f.put(1000,shelter)
    f.on('TOBY',(821,1137),look=(1,-.6),face_yaw=.55,reach={'r':(.21,-.66-.06*f.u(.18,.46))})
    for i,(x,y) in enumerate(((1040,1125),(1304,1075),(1570,1155))):
        a=f.u(.38+i*.07,.62+i*.07)
        f.on(P.KIDS[3+i],(x,y),face_yaw=-.5+1.15*a,look=(2*a-1,-.14),
             reach={'r':(.14+.23*a,-.38-(.27+i*.026)*a)})


def skyline(f):
    def trees(c):
        for x,h in [(749,420),(841,271),(1478,320),(1546,405)]:
            B.pine(c,x,954,h,False)
    f.put(950,trees)


def offer(f):
    skyline(f)
    approach=f.g is walk_up
    q=0 if approach else f.u(.33,.68)
    f.on('GRETA',(1310,1115),d=-1,look=(-.79,.8),face_yaw=-.53)
    def money(c,r):
        x,y=r['hands']['r']
        for i in range(3):
            oval(c,x+2*sin(i),y-13-4*i,10,3,'fbc548',1)
    if approach:
        f.walk('TOBY',720,1010,1115,speed=.89,look=(.8,-.85),face_yaw=.66,
               reach={'r':(.23,-.46)},after=money)
        return
    f.on('TOBY',(1010,1115),look=(.8,-.85),face_yaw=.66,
         reach={'r':(.23+.085*q,-.46-.35*q)},after=money)


def gift(f):
    skyline(f)
    f.put(1115,lambda c:T.kneel(c,1297,1115,f.t,-1,f.k(1115),
          emo='surprise' if f.p<.37 else 'smile',reach={'l':(-.15,-.37),'r':(.11,-.34)}))


SHORE='bg_shore:sunrise'
walk_up=S(SHORE,V(1037,869,1330),offer,mem=True,pan=(119,-11,1))
line(G,'c06_n2',S(SHORE,V(1089,825,1520),bus,mem=True,pan=(115,-12,1)),
     walk_up,
     S(SHORE,V(1171,824,875),offer,mem=True,pan=(-15,-18,.99)),
     S(SHORE,V(1174,877,831),gift,mem=True,push=1.06),cues=['then','he asked','she told'])


def empty(f):
    # Draw the same banks continuously so hands and spoons animate between
    # the set's cached pose samples. Keep the taller pupils in the front row.
    f.live(crowd=False)
    for row,(base,n) in enumerate(A.ROWS):
        start=sum(count for _,count in A.ROWS[:row])
        people=tuple(P.KIDS[j if j!=25 else 32] for j in range(start,start+n))
        def diners(c,row=row,people=people,base=base):
            bank=A.bank.__wrapped__(row,'eat',f.t/.3,None,people)
            c.save()
            c.set_source_surface(bank,0,base-350)
            c.paint()
            c.restore()
        f.put(base,diners)
    f.sit('BEN','ben_seat','table',d=1,eat=False,over=dict(emo='sad',look=(.95,.32),lean=.045-.06*f.u(.19,.61)))
    f.put(1250,lambda c:T.sandwich(c,441,960,379))


def hidden(f):
    # Keep the newly written line in shadow until the lamp rises.
    a=1-f.u(.04,.78) if f.id=='c06_n3' and f.g is reveal else 1
    def shade(c):
        c.save()
        c.rectangle(1190,516,1005,196)
        c.clip()
        c.push_group()
        A.bg_boiler(c,'day','1')
        c.pop_group_to_source()
        c.paint_with_alpha(a)
        c.restore()
        g=cairo.RadialGradient(1610,790,0,1610,790,950)
        g.add_color_stop_rgba(0,.2,.09,.16,.53*a)
        g.add_color_stop_rgba(1,.2,.09,.16,0)
        c.set_source(g)
        c.paint()
    f.put(10,shade)


def lamp(f):
    hidden(f)
    def light(c,x,y,h):
        halo(c,x,y+39,168,175,'ffb644',.59)
        box(c,x-17,y,34,42,INK,12,5)
        box(c,x-25,y+15,50,57,'fff4ac',7,4)
        for z in (12,68):box(c,x-30,y+z,60,9,'713935',3)
    f.on('BEN',(993,1160),face_yaw=.74,look=(.9,-.7),reach={'r':(.26,-.61-.124*f.u(.37,.85))},after=held(light))


reveal=S(BRICK,V(1694,393,1360),hidden,tilt=88,pan=(0,0,.96))
line(G,'c06_n3',S('bg_cafe+grey',V(632,877,1260),empty,pan=(53,0,1)),
     S(BRICK,V(1200,658,2399),lamp,pan=(158,-80,.98),push=1.06),
     S(BRICK,V(1668,298,1350),hidden,pan=(54,0,.96),tilt=173),
     reveal,
     cues=['so you','is anybody','and under'])
line(G,'c06_n4',S(BRICK,'wall',lambda f:None,locked=True))


def compare(f):
    def paper(c):
        y=1150-454*f.u(.05,.68)
        arm(c,1021,y+520,1378,y+50,'2879dc',165)
        T.receipt(c,1640,y,1940)
        palm(c,1378,y+50,3.7,skin='BEN')
    f.put(2110,paper)


def lunches(both):
    def draw(f):
        def panel(c,who,offset):
            c.save()
            c.translate(offset,0)
            c.rectangle(466,286,882,1064)
            c.clip()
            A.bg_boiler(c,'day','0')
            A.boiler(c)
            x,y=1166,660
            oval(c,x,y,106,106,'793831',6)
            oval(c,x,y,96,96,SNOW,4)
            for i in range(12):
                a=i*pi/6
                label(c,str(i or 12),x+76*sin(a),y-76*cos(a),24)
            a=pi/6 if who=='BEN' else 0
            stroke(c,[(x,y-55),(x,y),(x+39*sin(a),y-39*cos(a))],INK,8)
            oval(c,x,y,7,7,'cd493c',1)
            r=M.draw(c,'sit',who,t=f.t,**actors.on_seat(SL,'bg_boiler','crate',who,1),
                     over=dict(emo='sad',look=(.39,.9),face_yaw=.48,reach={'r':(.214,-.32-.034*sin(pi*f.p))}))
            x,y=r['hands']['r']
            if who=='BEN':T.sandwich(c,x+19,y-11,300)
            else:
                oval(c,x+15,y,41,27,'ebc878',3)
                oval(c,x+15,y-13,41,14,SNOW,3)
                oval(c,x+15,y-12,34,9,'da6f39',0)
                for j in (-1,1):stroke(c,[(x+j*11+15,y-33),(x+j*12+11,y-49),(x+j*12+16,y-61)],SNOW,4,.73)
            T.grasp(c,who,r,'r')
            c.restore()
        def pair(c):
            rect(c,0,0,2400,1350,INK)
            panel(c,'GRETA',0)
            if both:panel(c,'BEN',894)
        f.put(3000,pair)
    return draw


line(G,'c06_n5',S(BRICK,V(1685,486,1390),compare,pan=(-27,31,.96)),
     S('bg_boiler',V(908,756,879),lunches(False),pan=(0,0,.91),mem=True),
     S('bg_boiler',V(1356,834,1756),lunches(True),pan=(56,0,.91),mem=True),
     cues=['it was her','one hour'])


def calendar(f):
    def page(c):
        day=24+int(6*min(1,f.p/.34))
        box(c,1150,536,218,223,'723847',6,5)
        box(c,1157,554,204,197,SNOW,5,3)
        box(c,1157,550,204,42,'db4842',4,2)
        for x in range(1179,1350,39):box(c,x,521,12,43,INK)
        label(c,str(day),1259,711,113,INK)
    f.put(50,page)
    f.on('BEN',(941,1095),d=-1,look=(-.83,.49),face_yaw=-.72,emo='sad')


def leaves(f):
    x,t=GX(f,'TOBY',1260,1075,speed=.98)
    glance=f.u(.24,.49)-f.u(.72,.92)
    f.put(1080,lambda c:T.toby_star(c,x,1075,t,1,f.k(1075),'walk',look=(.8-1.7*glance,-.4),
             face_yaw=.52-1.29*glance,emo='sad'))
    f.live(door=1)


def dash(f):
    f.put(1048,lambda c:(oval(c,1970,983,310,52,'c1d8ec',0),B.cabin(c,1955,977,383,240,0,True)))
    f.walk('BEN',398,1880,1095,'run',speed=.63,outside=True)


line(G,'c06_n6',S(HOME,V(1076,739,874),calendar,pan=(31,-24,1)),
     S(HOME+'+open',V(1440,852,1050),leaves,pan=(284,0,.97)),
     S('bg_shore:night',V(650,890,1200),dash,track=chase(398,890,.63,k=250/K.PPM,lead=233,end=1880),
       parallax='branch'),cues=['toby leaves','and you walk'])


def welcome(f):
    p=1 if f.g is not opens else f.u(0,.32)
    a=1 if f.g is not opens else f.u(.28,.5)
    # Door opens towards us in the composition. Keep Grandpa behind the leaf.
    f.on('GRANDPA',(1042,1006),z=76,face_yaw=.43,look=(.83,-.1),emo='smile')
    f.on('BEN',(1313,1095),d=-1,face_yaw=-.63,look=(-.82,-.93+.99*a),outside=True,
         emo='surprise' if a<.9 else 'sad')
    f.live(door=p)


opens=S(PORCH,V(1165,614,903),welcome,tilt=147,pan=(0,0,.95))
line(G,'c06_n7',opens,S(PORCH,V(1113,777,735),welcome,pan=(-13,-6,1)),cues=['kindest'])
line(G,'c06_p1',S(PORCH,V(1151,739,664),welcome))


def tea(f):
    from filmkit import core
    tap=0
    if f.id.endswith('p2'):
        tap=f.u(.01,.05)-f.u(.05,.085)+f.u(.1,.15)-f.u(.15,.19)
    f.sit('BEN','chair_l','sit',d=1,over=dict(emo='sad',look=(.86,-.96 if f.id.endswith('b2') else .11),
           reach={'r':(.22,-.42)}))
    f.sit('GRANDPA','chair_r','sit',d=-1,over=dict(emo='smile',look=(-.94,.24),
           reach={'l':(-.286,-.405-.133*tap-.056*sin(pi*f.p) if f.id.endswith('n8') else -.405-.133*tap)},arms_front=True,mouth=core.speaking(f.s.shot,f.T) if f.id.endswith('p2') else 0,face_roll=.105*f.u(.32,.45) if f.id.endswith('p2') else 0))
    def board(c):
        for x in (880,1169):box(c,x,941,45,142,'804133',6,4)
        box(c,805,923,490,42,'aa5630',6,4)
        box(c,795,905,510,25,'e79953',8,4)
        for x,d in ((964,-1),(1072,1)):
            c.save()
            c.translate(x,912)
            c.scale(.76,.76)
            c.translate(-x,-884)
            oval(c,x,884,42,7,SNOW,2)
            oval(c,x+d*28,859,12,12,SNOW,3)
            box(c,x-26,839,52,45,'f6ddaf',8,3)
            oval(c,x,839,26,7,'8e4a2c',3)
            for i in (-1,1):
                stroke(c,[(x+i*9,823),(x+i*8+6*sin(5*f.t),806),(x+i*9,786)],SNOW,4,.7)
            c.restore()
    f.put(1200,board)
    if f.id.endswith('p2'):
        # Only the first sentence is spoken on camera. Filmkit would hold
        # a dialogue shot to the end of both sentences.
        def words(c):
            import ifnlib as I
            r=f.s.rigs['GRANDPA']
            x,y,R=r['head']
            px,py=c.user_to_device(x-1.04*R,y+.38*R)
            n=core._aligned_visible(f.s.shot.line,f.T)[0]
            c.save()
            c.identity_matrix()
            I.bubble(c,'She knocks on the ice, and she listens.',min(8,n),475,332,(px,py),6,*core._bubble_size())
            c.restore()
        f.put(2990,words)


def locker(f):
    drop=f.u(.34,.63)
    opening=f.u(.135,.365)
    def door(c):
        with P.at(c,560,794+47*f.u(.26,.37),1,-opening*1.56):
            box(c,0,-481,167,481,'79c5ae',6,5)
            box(c,45,-450,78,36,SNOW)
            label(c,'204',84,-432,26)
            for y in (-390,-370,-350,-80,-60,-40):
                stroke(c,[(42,y),(128,y)],'377566',8)
            box(c,123,-278,24,81,SNOW)
    f.put(900,door)
    f.on('KID0',(640+151*drop,775+132*drop),z=920 if drop>.12 else 880,k=.68+.1*drop,
         emo='scared' if drop<1 else 'smile',look=(.95,-.3),lean=.12*drop,_mq_air=drop<1,
         reach={'r':(.26,-.59),'l':(-.15,-.4)},no_shadow=True)
    f.on('GRETA',(890,916),d=-1,face_yaw=-.59,look=(-.9,.53),lean=-.14,
         reach={'l':(-.28+.008*drop-.198*(1-f.u(.137,.265)),-.46+.132*drop-.327*(1-f.u(.137,.265))),'r':(-.18-.025*drop,-.357+.088*drop)},arms_front=True)


    # The near sleeve comes around his waist as he slips from the locker.
    f.put(930,lambda c:M.redraw_arm(c,'GRETA',f.s.rigs['GRETA'],'r'))


def reunion(f):
    a=f.u(.13,.76)
    def pet(c,r):
        x,y=r['hands']['r']
        T.dog(c,x+8,y+1,226,1,f.t)
        T.grasp(c,'GRETA',r,'r')
    f.on('GRETA',(977,1130),face_yaw=.55,look=(.94,.5),emo='smile',after=pet,
         reach={'r':(.218+.124*a,-.48),'l':(.125+.124*a,-.48)},lean=.12*a)
    f.on('WEBB',(1390,1130),d=-1,look=(-.87,.63),face_yaw=-.55,emo='smile' if a>.25 else 'surprise',
         reach={'l':(-.18-.222*a,-.511),'r':(-.062-.16*a,-.44)},lean=-.15*a,after=tears)


def tears(c,r):
    x,y=r['head'][:2]
    for dx in (-.102,-.003):
        stroke(c,[(x+dx*r['h'],y+12),(x+dx*r['h'],y+28)],'a5e7ff',6)


line(G,'c06_n8',S(HOUSE,V(916,774,1490),tea,pan=(129,29,1),push=1.06),
     S('bg_hall',V(719,632,1240),locker,live=dict(crowd=False),mem=True,shake=.31),
     S('bg_hall',V(1162,810,1050),reunion,mem=True,live=dict(crowd=False),tilt=-20),
     cues=['the locker','mr webb'])
line(G,'c06_b2',S(HOUSE,V(1093,697,995),tea))


def knock(f):
    f.put(1095,lambda c:T.axe_tap(c,1062,1095,f.t,1,f.k(1095),u=f.u(.18,.5)-f.u(.65,.97)))


def listen(f):
    f.put(1000,lambda c:oval(c,1125,950,252,35,'28556f',0,.27))
    f.on('GRETA',(1085,1095),'face_down',reach={'r':(.14,-.434),'l':(-.09,-.41)},elbows={'r':(.108,-.54),'l':(-.06,-.54)},look=(.4,.6),emo='sad')
    f.put(1132,lambda c:T.axe(c,1100,1081,250,1,-pi/2))


line(G,'c06_p2',S(HOUSE,V(1208,819,620),tea,dlg=False), S(ICE,V(1123,860,1050),knock,mem=True,dlg=False), S(ICE,V(1172,965,842),listen,mem=True,dlg=False), cues=['every morning','you children'])


def sample(thin):
    def paint(f,c):
        blur(c,'70b1c2','e0f7ff')
        top=508 if thin else 325
        base=586 if thin else 769
        a=23*f.u()
        with P.at(c,960,540+a):
            arm(c,-1320,483,-441,83,'282835',262)
            arm(c,1320,483,441,83,'282835',262)
            poly(c,[(-438,top-540),(-282,top-643),(438,top-643),(298,top-540)],'e6ffff',8)
            poly(c,[(298,top-540),(438,top-643),(438,base-643),(298,base-540)],'499ab7',7)
            box(c,-438,top-540,736,base-top,'88e1ec',6,8)
            for x,w in ((-213,34),(-275,87),(131,58)):
                h=base-top-16
                poly(c,[(x,top-532),(x+w,top-532),(x+w-.4*h,base-548),(x-.4*h,base-548)],'e9ffff',0,.63)
            for d in (-1,1):palm(c,d*414,27,7,skin='GRETA')
    return ins(paint,mem=True)


def plant(f):
    a=f.u(.26,.74)
    f.on('GRETA',(1104,1095),'kneel',lean=.18,knees={'r':(.15,-.184),'l':(.01,-.043)},ankles={'r':(.17,-.039),'l':(-.2,-.044)},look=(.76,.82),face_yaw=.53,
         reach={'r':(.31,-.31+.177*a),'l':(.04,-.3)},after=held('flag',t=f.t))


line(G,'c06_n9',sample(False),S(ICE,V(1094,634,1610),lambda f:None,mem=True,push=1.1,tilt=70),
     sample(True),S(ICE,V(1194,896,942),plant,mem=True,tilt=21),
     cues=['but by','and there','so wherever'])


def pins(f):
    def trace(c):
        T.lake_map(c,985,527,644)
        # The route crosses the pin nearest the wheel.
        x,y=985+198.35*cos(9*pi/7),547+96.6*sin(9*pi/7)
        q=f.u(.49,.78)
        oval(c,x+12,y-30,41,44,'cc413a',0,.19*q)
        c.arc(x+12,y-29,42,-pi/2,-pi/2+q*1.98*pi)
        c.set_source_rgba(.75,.12,.11,.82)
        c.set_line_width(4)
        c.stroke()
    f.put(300,trace)


def stay(f):
    def bed(c):
        box(c,1492,905,837,113,'864534',11,5)
        box(c,2250,699,91,291,'a2543d',26,5)
        box(c,1480,869,833,54,'f5d3b2',22,4)
        box(c,1980,809,247,69,SNOW,31,4)
        box(c,1468,858,559,66,'bb4541',20,5)
        for x in range(1510,2010,91):stroke(c,[(x,863),(x-9,919)],'f7b479',8)
        M.draw(c,'sit','GRETA',1649,1060,f.t,-1,f.k(1060),seat=actors._seat(1649,858,975),
               over=dict(emo='sad',face_yaw=-.47,look=(-.59,.91),lean=-.13+.03*f.u(.24,.72),reach={'l':(-.14,-.24),'r':(.142,-.24)},elbows={'r':(.129,-.38),'l':(-.092,-.368)}))
    f.put(1060,bed)


def regret(f):
    def echo(c,r):
        rect(c,0,0,2400,1350,'151337',.31)
        x,y=r['head'][:2]
        poly(c,[(x+51,y+24),(x+147,y-45),(x+175,y-45)],'fff0cd',3)
        box(c,x+102,y-119,312,85,'fff0cd',17,3)
        label(c,"I don't need you.",x+258,y-78,30,INK)
    f.sit('BEN','chair_l','sit',d=1,over=dict(emo='sad',face_yaw=.31,look=(.3,.95),lean=.02+.053*f.u(.28,.64)),after=echo)


line(G,'c06_n10',S(HOUSE,V(988,524,909),pins,pan=(-65,-32,1),push=1.08),
     S('bg_mill:night',V(1160,751,1630),lambda f:f.live(clock=(7,30)),mem=True,pan=(7,74,1)),
     S(HOUSE,V(1727,692,1060),stay,pan=(-102,-27,1)),
     S(HOUSE,V(967,732,776),regret),cues=['nobody goes','she always','but this year'])


def procession(c,f,at_window):
    # Distant walkers reduced to silhouettes at window scale. One moving
    # stride drives the legs and ground travel. Leave open ice by the mill.
    u=f.p*.34 if at_window else .34+.66*f.p
    for i in range(399 if at_window else 381):
        row,col=divmod(i,38)
        x=38+20*col+179*u+14*sin(73*i)+18*(row%2)-1.7*(row-5)**2
        y=595+21*row+11*sin(23*i)+25*sin(col*.21)
        if not at_window:y=527+15*row+9*sin(23*i)+12*sin(col*.21)
        a=179*u/4.7+i*3
        h=31+row*1.75
        for d in (-1,1):
            stroke(c,[(x,y-h*.34),(x+d*6*sin(a),y-max(0,d*cos(a))*4)],'302845',4)
        stroke(c,[(x,y-h*.69),(x,y-h*.29)],('433154','603846','783540','314653')[i%4],11)
        oval(c,x,y-h*.8,7,8,'312841',0)
        z=y-h-7+1.5*sin(a)
        stroke(c,[(x,y-h*.54),(x+8,z)],'583847',2)
        halo(c,x+8,z,23,26,'ff9439',.83)
        oval(c,x+8,z,5,8,'ffcd4f',1)
        oval(c,x+8,z,3,6,'fff9b4',0)
        if row>=9:halo(c,x,y+13,11,22,'ffb23b',.47)
    if not at_window:
        for start,count,x0,y0 in [(12,10,36,655),(0,8,56,734)]:
            pool=[P.TOWN[{7:11,16:23}.get(i,i)] for i in range(start,start+12)]
            B.crowd(c,count=count,people=pool,x=x0,y=y0,
                    spread=704,progress=179*u/600,lights=True)
    x=913+179*u
    k=B.scale(800)
    t=179*u/(K.height('TOBY',k)*M.pose('walk',1,1,'TOBY')['travel'])
    if at_window:
        # At this scale the leader is a tiny reflection in the pane.
        stroke(c,[(x,777),(x,734)],'d8433c',28)
        oval(c,x,710,21,22,'f4c397',3)
        box(c,x-24,682,48,24,'ffd144',10,2)
        for d in (-1,1):
            stroke(c,[(x,775),(x+d*14*sin(t*8),800-max(0,d*cos(t*8))*7)],INK,8)
        stroke(c,[(x,745),(x+36,735)],'d8433c',11)
        T.lantern(c,x+36,736,139,True,t)
    else:
        T.toby_star(c,x,800,t,1,k,'walk')


def window(f):
    def view(c):
        c.save()
        c.rectangle(1600,340,620,410)
        c.clip()
        c.translate(1600,340)
        c.scale(620/2400,410/1350)
        procession(c,f,True)
        c.restore()
    f.put(60,view)
    f.on('BEN',(1632,1030),look=(.82,-.44),face_yaw=.89,emo='surprise')


def first(f):
    x,t=GX(f,'TOBY',595,1095,speed=.303)
    f.put(1095,lambda c:T.toby_star(c,x,1095,t,1,f.k(1095),'walk'))
    f.live(clock=(7,30),lanterns=dict(people=P.TOWN[:12],count=6,x=29,spread=393,y=912,progress=.397*f.p))


def remembered(f):
    def flag(c):
        T.flag(c,855,640,222,base=True,rot=-.17)
        for x,y in ((853,627),(837,536)):
            box(c,x-18,y,36,11,'ffe8ae',2,1)
    f.put(41,flag)


line(G,'c06_n11',
     S('bg_room:night+bare',V(864,573,407),remembered,mem=True,push=1.09),
     S('bg_room:night+bare',V(853,733,1235),remembered,mem=True,tilt=11,pan=(0,0,.96)),
     S(HOUSE,V(1790,648,994),window,pan=(77,-49,1),push=1.08),
     S('bg_mill:night',V(908,641,1890),lambda f:f.put(900,lambda c:procession(c,f,False)),live=dict(clock=(7,30)),pan=(122,52,1)),
     S('bg_mill:night',V(650,903,890),first,track=chase(595,903,.303,move='walk',lead=55,k=250/K.PPM,who='TOBY'),
       transition='out'),cues=["it's over",'you look','four hundred','and the first'])
