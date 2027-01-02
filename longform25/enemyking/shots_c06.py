"""Friday. The only adult who looks down."""
from ek_kit import *
from filmkit import core
from la_core import halo,box,oval,rect,line as stroke

def cut(tag,*beats,cues=()):
    line(globals(),'c06_'+tag,*beats,cues=cues)

room='ek_whitetown+map'
street='ek_whitetown+street'
doors='ek_whitetown:night+doors'
bridge='ek_bridge:night'
gate='ek_bridge_red:night+gate'
low='ek_bridge_low:night'

def doorstep(f):
    day=min(2,int(3*f.p))
    u=3*f.p-day
    turn=ramp(u,.49,.66)
    tint=('ffd780','8fa4b7','cd8052')[day]
    f.put(912,lambda c:rect(c,0,0,2400,1350,tint,(.12,.31,.25)[day]))
    d=1 if day==1 else -1
    f.walk(P.WHITE[4+day],1310-350*d,1310+350*d,949,d=d,k=.98,helmet=False,
           t0=day*f.s.shot.duration/3,view='three')
    if u>.66:
        f.walk('BEN',820,430,983,d=-1,t0=(day+.66)*f.s.shot.duration/3,emo='sad')
    else:
        f.on('BEN',(820,983),emo='sad',motion_yaw=.6-1.6*turn,face_yaw=.51-1.46*turn,
             look=(.58-1.24*turn,-.82+.98*turn),ra=(.3+1.86*ramp(u,.03,.4)*(1-ramp(u,.43,.63)),.2))

def dash(f):
    def satchel(c,r):
        x,y=r['hands']['r'][:2]
        c.save()
        c.translate(x,y)
        c.rotate(.044*sin(2*pi*f.p+x))
        stroke(c,[(-47,49),(0,0),(47,49)],'492e2b',10)
        box(c,-76,42,152,112,'a86a40',15)
        box(c,-76,42,152,54,'d99756',14)
        box(c,-12,78,24,31,'e8ba54',5)
        c.restore()
    for i,x in enumerate((345,925,1430,1980)):
        f.on(P.WHITE[i],(x,951+i%2*40),d=(-1)**i,helmet=False,look=(-.7,.3),
             ra=(.48,.13),after=satchel)
    f.walk('BEN',430,1800,1120,'run',speed=.91,k=1.06,emo='focused')

def court(f):
    lid=f.id
    f.on('BERTRAM',(1750,1050),d=-1,view='three',look=(-.84,-.21 if lid=='c06_t1' else .24),
         emo='smile' if lid=='c06_t2' else 'focused',face_roll=.1,la=(-.38-.54*f.u(),-.38))
    fleet(f,f.g.live.get('roll',0))
    for i,x in enumerate((831,2148)):
        f.on(P.WHITE[4+2*i],(x,1152+i*12),'shrug' if lid=='c06_n3' else 'idle',
             d=1-2*i,helmet=False,k=1.3,look=(.85-1.7*i,0 if lid=='c06_n3' else .32))
    jumping=lid=='c06_n2' and f.s.shot.action.endswith('a1')
    h=142*sin(pi*f.u(.15,.68)) if jumping else 0
    a=f.u(.02,.24)*(1-f.u(.65,.97)) if jumping else 0
    x=1058-39*a
    y=960-116*a-h
    def signal(c):
        stroke(c,[(x+17,y+165),(x-26,y-251)],'664434',12)
        T.helmet(c,x-26,y-254,333)
    f.put(1119,signal)
    if jumping:
        f.on('BEN',(1170,1134-h),'shout',k=f.k(1134),z=1140,look=(.6,-.75),huge=True,
             ra=(2.4,.2),no_shadow=True,reach={'l':((x-1170)/441,(y+h-1134)/441)})
        f.put(1120,lambda c:oval(c,1170,1137,90,13,'37222c',0,.28))

    elif lid=='c06_n1' or lid=='c06_t1':
        a=sin(4*pi*f.p)
        f.on('BEN',(1170,1134),emo='sad',look=(.67,-.7),ra=(1.27+.37*a,.51),la=(-.36+.19*a,-.35),mouth=.61+.3*a)
    else:
        u=f.u(0,.48) if lid=='c06_n2' and f.s.shot.action.endswith('a2') else 1
        f.on('BEN',(1170+254*u,1134-112*u-129*sin(pi*u)),z=1120,look=(.61,-.78),emo='sad',
             k=1.24,ankles={'l':(-.052,-.0385),'r':(.041,-.0385)},ra=(.18+1.54*sin(pi*u),.21),no_shadow=u<1)

def fleet(f,u):
    # Eight lanes in perspective. One crossbar touches every rear drum.
    f.live(rollers=0)
    def line_up(c):
        x=1260+290*u
        for i in range(8):
            y=691+19*i
            with T.at(c,x,y):
                oval(c,0,0,37,3,'693721',0,.36)
                c.scale(1,.45)
                T.map_roller(c,0,0,482,roll=4*u)
        if f.s.shot.action=='c06_n2_a6':
            stroke(c,[(x-43,672),(x-43,824)],'502f26',16)
            stroke(c,[(x-43,672),(x-43,824)],'c48347',8)
            T._arm(c,x-222,532,x-71,749,26,'f3dcac')
    f.put(1116,line_up)

def models(f):
    fleet(f,f.u(.13,.81))

cut('n1',S('ek_whitetown:day+doors',V(890,699,1450),doorstep,tilt=-28),
    S(street,V(550,792,1390),dash,track=chase(430,792,.91,lead=110,k=1.06,end=1800)),
    S(room,V(1470,773,1930),court,pan=(-85,0,1)),cues=['and on friday','you tell'])
cut('t1',S(room,V(1660,560,824),court))
cut('n2',S(room,V(1450,760,1950),court,air=True),
    S(room,V(1360,1049,604),court,air=True),
    S(room,V(1574,599,912),court,tilt=74),
    S(room,V(1808,748,412),lambda f:None,push=1.07),
    S(room,V(1630,626,1020),court,pan=(-119,0,.91)),
    S(room,V(1280,755,454),models,pan=(265,0,.98)),
    cues=['you climb','but','there\'s','tomorrow','so'])
cut('t2',S(room,V(1590,568,1010),court,live=dict(roll=1)))
cut('n3',S(room,V(1480,782,1910),court,still=True,live=dict(roll=1)))

def airlight(f):
    def light(c):
        halo(c,1130,674,464,445,'fff0bb',.16)
        for i in range(24):
            x=548+(i*371)%1320+22*sin(f.T+i)
            y=396+(i*73)%660+16*cos(f.T*.7+i)
            halo(c,x,y,7,7,'ffdf8f',.48+.35*sin(f.T*2+i))
    f.put(900,light)
    f.live(grade=.20,mist=.22)

def alone(f):
    f.live(grade=.20)
    f.walk('BEN',599,1045,1100,k=.93,lace='open',emo='sad',look=(.67,-.55))
def lock(f):
    f.live(grade=.20)
    f.on('BEN',(1045,1100),k=.93,lace='open',look=(.7,.54*f.u()))
def slide(f):
    # Foreshortened bottom rail and a brass lock on the joint.
    def stile(c):
        for i in range(6):
            x=494+52*i
            box(c,x,310,32,615,'777481',4,4)
            rect(c,x+5,310,6,607,'b7b3ba',.54)
        for y in (688,898):
            box(c,472,y,334,39,'454356',7,5)
            rect(c,477,y+4,322,6,'9895a0')
            for x in range(504,802,52):oval(c,x,y+20,7,7,'96959d',2)
        stroke(c,[(610,784),(610,737),(626,718),(650,718),(665,737),(665,784)],'302b39',17)
        box(c,591,756,92,77,'bb9156',8,5)
        oval(c,637,787,9,9,'443443',1)
        rect(c,633,790,8,18,'443443')
    f.live(grade=.2)
    f.put(1150,stile)
    # Alternate planted palms. The body passes over each successive grip.
    phase=4*f.u(.04,.96)
    reach={}
    elbows={}
    for i,j in enumerate('lr'):
        a=(phase+i)%2
        dx=.59-.225*a+.45*ramp(a,1,2)
        reach[j]=(dx,-.047-.071*max(0,-sin(pi*a)))
        elbows[j]=(.31+.21*(dx-.34),-.082-.035*cos(pi*a))
    f.on('BEN',(359+140*phase,1100),'slide',lace='open',k=.92,
         reach=reach,elbows=elbows,arms_front=True)

def pair(f):
    airlight(f)
    asking=f.id=='c06_b2'
    noise=f.id=='c06_n7' and f.s.shot.action.endswith('2')
    down=f.u(.18,.57) if noise else 0
    asking_string=f.id=='c06_n6'
    reveal=f.u(.12,.58) if asking_string else float(f.id=='c06_k3')
    take=f.u(.49,.92) if asking_string else 0
    gaze=.07 if asking_string else -.69+1.49*down
    child={}
    if asking_string:
        child['reach']={'r':(.16+.225*take,-.33-.27*take)}
    f.on('BEN',(1000,1100),k=1.7,emo='shock' if down>.46 else 'smile' if asking and f.p<.67 else 'sad',view='three',
         ra=(.26+1.14*sin(pi*f.p) if asking else .25,.12),look=(.74,gaze),**child,
         lace='open' if f.id in ('c06_n4','c06_b1','c06_k1') else 'clover')
    opts={}
    if f.id.startswith('c06_k'):
        opts['mouth']=min(1,1.44*core.speaking(f.s.shot,f.T))
    if reveal:
        opts['reach']={'l':(-.17,-.33),'r':(.165-.076*reveal,-.363-.083*reveal)}
    f.on('RUFUS',(1410,1100),d=-1,k=1.7,view='three',emo='focused' if f.id=='c06_k5' else 'sad',
         look=(-.74,.38+.51*f.u() if f.id=='c06_k1' else .45-.68*f.u() if f.id=='c06_k4' else .48),
         face_roll=-.09,**opts)
    if reveal:
        def lining(c):
            r=f.s.rigs['RUFUS']
            x,y=r['hands']['r'][:2]
            a=1392
            edge=a+(x-a)*reveal
            left=a-76*reveal
            opening=[(a,562),(edge,682),(edge,784),(a,885),(left,787),(left,682)]
            poly(c,opening,'553339',4)
            c.save()
            for point in opening:c.line_to(*point)
            c.close_path();c.clip()
            T.string_waist(c,a,693,498)
            c.restore()
            poly(c,[(a,562),(edge,682),(edge,784),(a,885),(edge+19,787),(edge+24,669)],'da5144',3)
            if take:
                bx,by=f.s.rigs['BEN']['hands']['r'][:2]
                tx=mix(left,bx,take)
                ty=mix(732,by,take)
                T.string_line(c,[(left+16,713),((left+tx)/2,ty+33*take),(tx,ty),(left+20,746)],4,5)
                oval(c,bx,by,17,17,'f9cfa9',3)
            oval(c,x,y,26,26,'f3c39e',3)
        f.put(1101,lining)

    if f.id=='c06_k4':
        # Catch one window across the river as he looks past the child.
        def window(c):
            a=f.u(.23,.7)
            box(c,707,677,47,62,'45384c',4,2)
            box(c,712,682,37,52,'ffd184',2,1)
            rect(c,729,682,3,52,'ab663c')
            halo(c,730,707,75,82,'ffbf52',.21+.67*a)
        f.put(898,window)
    if f.id=='c06_k5':
        # Two views in one speech. Filmkit's dialogue lock expects one uncut beat.
        def talk(c):
            import shots
            shots.PENDING[:]=[(c.get_matrix(),(f.s.shot,f.T,f.s.rigs['RUFUS'],{'BEN':f.s.rigs['BEN']}))]
        f.put(3100,talk)

def distant(f):
    f.live(mist=.23)
    f.on('BEN',(931,639),k=.12,lace='open')
    f.on('RUFUS',(1216,626),k=.12,d=-1)

cut('n4',S(gate,V(1020,802,1590),alone,pan=(108,0,.98)),
    S(gate,V(1194,769,620),lock,tilt=137),
    S(bridge,V(615,976,940),slide,pan=(153,0,.96),air=True),
    S('ek_bridge_side:night',V(963,539,1680),distant,pan=(365,11,.98),parallax='branch'),
    S(low,V(1176,1033,765),pair,tilt=-34),
    S(low,V(1200,652,2210),pair,push=1.10,pan=(27,0,.97)),
    S(low,V(1200,551,1660),pair,still=True),
    cues=["the gate's","and for","the moon's","and right","somebody's","he stands"])
cut('b1',S(low,V(930,690,650),pair))
cut('k1',S(low,V(1364,358,810),pair))

def kneel(f):
    airlight(f)
    u=f.u(.02,.97)
    # Same final positions, wrist offsets and shoe as the first SHOE pose.
    h=K.height('RUFUS',f.k(1100))
    s=K.height('BEN',f.k(1100))
    a=f.u(.24,.98)
    f.on('BEN',(1200-.198*s,1100),lace='open',look=(.73,-.6+1.27*u),
         ankles={'l':(-.069,-.0385),'r':(.189,-.0385)})
    space=.05+.014*sin(6*pi*.03)
    lift=.023*sin(3*pi*.03)
    reach={j:(mix(i*.183,-.416+i*space,a),mix(-.36,-.052*s/h-.018+i*lift,u))
           for j,i in zip('lr',(-1,1))}
    x=mix(1430,1200+.416*h,u)
    f.on('RUFUS',(x,1100),'creak',d=-1,down=u,lean=-.73*u,look=(-.48,.83),
         motion_yaw=-.54-.34*u,head_x=.111*u,face_roll=.47*u,reach=reach,
         ankles={'l':(.13+.09*u,-.0385-.0095*u),'r':((1310-x)/h,-.0385)},
         knees={'l':(.115-.09*u,-.202+.159*u),'r':(-.109-.081*u,-.205)})

shoe=SHOE(stage=low,tie=lambda f:.03+.09*f.u(),BIG=dict(head_x=.111,face_roll=.47),SMALL=dict(lace=False),live=dict(grade=.12))
def shoe_contact(base):
    def paint(f):
        on=f.on
        def place(who,at,*args,**kw):
            if who=='RUFUS':
                dx=.07*K.height(who,kw['k'])
                at=(at[0]-dx,at[1])
                kw['reach']={h:(x+.07,y) for h,(x,y) in kw['reach'].items()}
            on(who,at,*args,**kw)
        f.on=place
        base(f)
        f.on=on
    return paint
shoe.paint=shoe_contact(shoe.paint)
cut('n5',S(low,V(1340,618,2130),kneel,tilt=137),shoe,cues=['and he'])
def loop(a,b):
    return ins(lambda f,c:T.ins_knot_steps(c,a+(b-a)*f.u(),f.t),dlg=False)
cut('k2',loop(0,.32),loop(.32,.61),loop(.61,1),cues=['under','and once'])
cut('n6',S(low,V(1188,553,1430),pair,pan=(18,39,1.06)),
    ins(lambda f,c:T.ins_string572(c,f.u(),f.t,touch=True)),cues=["it's got"])
cut('k3',S(low,V(1364,352,823),pair,still=True))
cut('b2',S(low,V(946,731,691),pair,pan=(-19,-14,.97)))
cut('k4',S(low,V(1175,472,1590),pair,pan=(-136,17,.98)))
cut('n7',S(low,V(1255,650,1940),pair,still=True),
    S(low,V(941,658,687),pair,tilt=59),
    S('ek_under:night','crack',lambda f:f.live(crack=f.u(.24,.63),lantern=.72),shake=.59),
    cues=['and then','from deep'])
cut('k5',S(low,V(1180,523,1580),pair,dlg=False),S(low,V(1265,314,724),pair,push=1.08,dlg=False),
    cues=["they can't"])

def unheard(f):
    x=(820,1610,1610,1610)[int(f.s.shot.action[-1])-1]
    end=f.s.shot.action.endswith('4')
    if not end:
        second=f.s.shot.action.endswith('2')
        change=second and f.p<.48
        door=x+150
        def trim(c):
            # Different door hardware, recessed panels and individual lamps.
            if door==1760 and not change:
                box(c,door-181,205,362,547,'304c4c',19,5)
                for i in range(5):
                    rect(c,door-154+i*69,230,6,498,'476561')
                for yy in (246,636):
                    box(c,door-177,yy,354,37,'242338',7,3)
                    for dx in (-146,146):oval(c,door+dx,yy+19,8,8,'cea65c',2)
                poly(c,[(door,319),(door+72,392),(door,465),(door-72,392)],'bc8348',6)
                stroke(c,[(door,386),(door,494)],'e9b965',24)
                oval(c,door,500,27,27,'dfa84b',5)
            else:
                for yy in (274,565):
                    box(c,door-139,yy,278,63,'6e3f3d',9,5)
            halo(c,door,411,156,212,'ffd996',.16)
        f.put(12,trim)

    f.on('BEN',(x,921 if end else 978),'sit' if end else 'idle',emo='sad',look=(.62,.54 if end else -.78),
         lace='clover',ra=(.21 if end else (2.14+.12*sin(5*pi*f.p))*(1-.88*f.u(.18,.88) if f.s.shot.action.endswith('3') else 1),.19))
cut('n8',S(doors,V(936,697,1390),unheard,tilt=-29),
    S(doors,V(1690,670,1430),unheard,live=dict(lit=lambda f:1-(f.u(.13,.43) if f.p<.48 else f.u(.61,.93)))),
    S(doors,V(1663,697,1300),unheard,live=dict(lit=0),tilt=87),
    S('ek_whitetown:sunrise+doors',V(1620,775,839),unheard,still=True,live=dict(lit=0)),
    cues=['all night','but','and nobody'])

# Door-to-door montage advances to the next house.
NEW_TIME={"c06_n8_02"}
# The two knockers are 790 px apart. This is the next house later that night,
# not continuous action. The legacy world-x check ignores NEW_TIME.
WAIVE={'CUT_JUMP':{'c06_n8_02'}}

# Let the question and the deflection stay readable through the silence.
for tag,counts in [('b1',[4]),('k1',[4]),('b2',[4,2,4]),('k3',[7]),
                   ('k4',[6]),('k5',[4,4,4,3]),('t2',[4,5,3])]:
    for angle in range(1,3 if tag=='k5' else 2):
        MOVES[f'c06_{tag}_a{angle}'].bubble_groups=counts
# Three separate days cut on the same raised hand. The street traffic changes at each cut.
WAIVE['POP']={'c06_n1_a1'}
# Left hand reaches back to lift the stick while he shouts right at Bertram.
WAIVE['ARM_DIR']={'c06_n2_a1'}
# White uniform colours match by design. Slim bareheaded officer at left, round
# moustached king with a high gold crown behind the table. Checked all three wides.
WAIVE['LOOKALIKE']={'c06_n1_a3','c06_n2_a1','c06_n3_a1'}
BUBBLE_AT['c06_k5_a2']=(403,190,50)
WAIVE['ELBOW']=set(WAIVE.get('ELBOW',()))|{'c06_n2_a1'}      # both arms wave in the jump, looked at
