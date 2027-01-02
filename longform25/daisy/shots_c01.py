"""Monday. The plane stops, then the class, then the man."""
from dy_kit import *

ns=globals()
room='dy_room9+morning'
back='dy_room9_back+morning'
row='dy_room9_close+morning'
desk='dy_room9_desk+morning'
bare=dict(desks=False,teacher_desk=False)
# Trade the curly-haired pupil with the crew-cut boy in row two.
seats={'r1c3':'KID6','r2c1':'KID2'}

def entrance(f):
    i=int(f.s.shot.action[-1])
    q=f.u()
    if i<=2:
        f.on('CROW',(2130-38*(i-1+q),756),'door',-1,bend=.63+.11*sin(pi*q),view='side')
        if i==1:A.class_sit(f,'fear',skip=[1,2,3,6,7,8,9,12,13,14,15,18],rows=[1,2,3])
        for j in [5,11,17]:
            f.s.seat('KID'+str(j if j<12 else j-2),'sofa','r%dc6'%(1+j//6),d=1,
                     over=dict(emo='scared',look=(.8,-.6),face_yaw=.47,mouth=.31))
        if i==1:f.put(1300,lambda c:T.plane(c,1380+470*f.p,506-55*sin(f.p*pi),470))
    else:
        f.on('CROW',(2010,808),'stare',-1,front=True,eyes=.24,blink=.18)
        if i==4:
            a=f.u(.36,.94)
            f.put(1400,lambda c:T.plane(c,1936+6*a,423+161*a*a,186,rot=1.5*a))

line(ns,'c01_n1',
     S(back,V(1830,556,973),entrance,whip=V(1940,561,830),live=dict(door=lambda f:.76+.24*f.u(),teacher_desk=False)),
     S(back,V(2050,479,415),entrance,tilt=-39,pan=(-32,0,1.16),live=dict(door=1,**bare)),
     S(back,V(2010,598,795),entrance,tilt=-109,pan=(0,0,1.09),live=dict(door=1,**bare)),
     S(back,V(1992,420,186),entrance,live=dict(door=1,**bare)),
     S(back,V(2000,426,119),entrance,pan=(20,0,1.12),live=dict(door=1,**bare)),
     cues=['bend','long','coldest','and then'])

@T._plate
def board_name(c,u,t):
    T._board(c)
    progress=ramp(u,0,.7)
    x=245+1420*progress
    c.save();c.rectangle(160,236,x-160,501);c.clip()
    T._txt(c,'MR.',484,620,284,487,'fffdf1')
    T._txt(c,'DAISY',1207,620,284,903,'fffdf1')
    c.restore()
    x-=957*ramp(u,.7,.81)
    b=ramp(u,.81,1)
    y=572+59*sin(14*pi*progress)+210*b
    T._arm(c,x+150+240*b,y+57,126,T.BLACK,'eac1a4')
    T.chalk(c,x+98+220*b,y+39,2900-860*b,rot=.32)
    if b:
        T.chalk(c,708-100*b,604+b*b*690,1150,rot=5*b)
        T.puff(c,708,604,b,240)

def chalk(f,c):
    # Tight over the writing hand, with the profile at the edge of the board.
    c.save();c.scale(.852,1);board_name(c,f.p,f.t);c.restore()
    r=P.person(c,"CROW",1770,2600,f.t,-1,1150/K.PPM,"idle",view="side",
               look=(-.82,.48),no_shadow=True,mouth=.24*f.face("CROW","CROW").get("mouth",0))
    f.s.rigs["CROW"]=r
BUBBLE_AT["c01_c1"]=(1160,224,84)
line(ns,'c01_c1',ins(chalk,shake=.81))

def boy(f):
    laugh=f.s.shot.action.endswith('1')
    a=f.u(.05,.5)
    def act(i):
        if i!=2:return 'focused'
        if laugh:return dict(emo='happy',blink=.94,mouth=.58+.23*sin(6*pi*f.p),reach={'r':(.032,-.62)},arms_front=True)
        return dict(emo='sad',look=(.12,1),face_yaw=.58*a,lean=.36*a,head_x=-.068*a,face_roll=.42*a,blink=.36*a,mouth=.24*sin(5*pi*f.p)**2)
    A.class_sit(f,act,rows=[1,2],skip=[1,5,6,7,8,9,11,12],occupants=seats)
def stare(f):
    f.on('CROW','teacher','stare',1,front=True,look=(-.4+1.35*f.u(.31,.56),.26))
line(ns,'c01_n2',S(room,V(1385,796,613),boy,pan=(0,0,1.16)),
     S(back,V(1190,416,229),stare,push=1.14,live=bare),
     S(room,V(1398,836,671),boy,tilt=24),cues=['mr','and the boy'])

def classfront(f):
    crop=f.s.shot.action[-1]
    skip=[] if crop=='1' else [i for i in range(13,31) if i not in (13,19,20,25,26)]
    A.class_sit(f,lambda i:dict(emo='scared',mouth=.24,look=(-.28,-.47),lean=.06) if i==12 else ['gasp','watch','focused','whisper'][i%4],rows=[3,4,5],skip=skip,pencil_ear=False)
    breakfast(f)

def raven(f):
    def shadow(c):
        c.save();c.translate(1190,403);c.scale(1+.08*f.u(),1+.08*f.u())
        c.push_group()
        ink='101628'
        for d in (-1,1):
            c.save();c.scale(d,1)
            poly(c,[(22,-23),(78,-62),(135,-82),(271,-147),(241,-91),
                    (286,-102),(238,-54),(284,-56),(226,-18),(265,-8),
                    (199,12),(228,30),(150,37),(164,52),(72,49),(27,80)],ink,0)
            c.restore()
        oval(c,0,-2,70,100,ink,0)
        poly(c,[(-44,40),(-128,151),(-76,143),(-79,171),(0,144),(78,171),(73,145),(126,151),(44,40)],ink,0)
        oval(c,5,-87,54,53,ink,0)
        poly(c,[(42,-113),(106,-94),(128,-75),(51,-80)],ink,0)
        oval(c,30,-102,5,5,'c4e1df',0)
        c.pop_group_to_source();c.paint_with_alpha(.84)
        c.restore()
    f.put(15,shadow)
    f.on('CROW','teacher','stare',1,front=True,eyes=.17)
def reflected(f):
    classfront(f)
    def glint(c):
        x,y,r=f.s.rigs['BEN']['head']
        for d in (-1,1):
            P.person(c,'CROW',x+(-.207+d*.32)*r,y-.027*r,0,1,.107*r/K.PPM,'stare',front=True,no_shadow=True)
    f.put(1900,glint)
line(ns,'c01_n3',S(room,V(1324,655,1280),classfront,pan=(347,0,1.025)),
     S(room,V(1882,667,407),classfront),
    S(back,V(1190,404,711),raven,pan=(0,0,1.15),live=bare),
     S(room,V(1873,640,152),reflected),cues=['only','that\'s','scariest'])
def hide(f):
    def passing_shadow(c):
        # A second plane across the stairs, going past the gap.
        x=1440+900*f.u(.12,.96)
        c.save();c.translate(x,410)
        poly(c,[(-175,460),(-139,151),(-85,44),(-61,34),(-75,-59),(-50,-118),(3,-134),(61,-101),(70,-48),(97,-12),(65,-12),(62,40),(112,80),(146,460)],'271d30',0,.67)
        c.restore()
    f.put(1600,passing_shadow)
    f.on('BEN','hide','think',-1,emo='scared',look=(-.85+1.2*f.u(),.13))
line(ns,'c01_n4',S('dy_hall:night',V(1840,474,955),hide,mem=True,live=dict(torch=False,curtain=.28,shadow=0),pan=(-57,0,1.07)))

def setdown(f,c):
    wood(c)
    y=485-430*(1-f.u(.04,.44))
    T.case(c,960,y,5400,light=.38+.62*f.u(.34,.68))
    for d in (-1,1):
        x=960+d*(603+590*f.u(.48,.9))
        stroke(c,[(x+240*d,y-600),(x,y)],'171925',224)
        oval(c,x,y,130,130,'edc09e',10)
line(ns,'c01_n5',ins(setdown,push=1.065))

def through(f):
    from filmkit import core
    f.put(3000,lambda c:spoken(f,c))
    f.on('CROW','teacher','stare',1,front=True,look=(-.6+1.2*f.u(),.26),mouth=.35*core.speaking(f.s.shot,f.T))
    def glass(c):
        rect(c,900,470,500,98,'b47749')
        rect(c,900,471,500,20,'e1a769')
        for x in (980,1082,1188):
            T.line(c,[(x,487),(x+53,486),(x+89,487)],'855133',.7,.52)
        oval(c,1159,481,78,5,'542f30',0,.55)
        T.case(c,1159,452,604,light=1)
    f.put(1500,glass)
def warning(f):
    f.put(3000,lambda c:spoken(f,c))
    A.class_sit(f,lambda i:dict(lean=.065*sin(pi*f.p),emo='scared') if i==12 else 'mixed',occupants=seats,pencil_ear=False)
    breakfast(f)
    f.s.rigs['CROW']=dict(head=(-20,1020,120),d=1)
line(ns,'c01_c2',S(back,V(1119,424,308),through,bubble_at=(583,338,72),dlg=False,live=bare),
     S(desk,'wide',warning,dlg=False),cues=['i want'])

def ear(c,r):
    # The front-view ear sits at screen left. In profile it belongs behind the eye.
    x,y,R=r['head']
    X,Y=x+.56*R,y+.13*R
    T.pencil(c,X+.04*R,Y-.24*R,9,8.4*R,-.24,letters=False)
    oval(c,X,Y,.145*R,.184*R,'ffdaaf',.022*R)
    oval(c,X-.02*R,Y+.01*R,.079*R,.105*R,'e99f78',0)
    oval(c,X-.055*R,Y+.055*R,.056*R,.063*R,'ffdaaf',0)

def friends(f):
    reveal=f.id=='c01_n6' and f.s.shot.action.endswith('4')
    relieved=f.id=='c01_n8'
    empty=f.id=='c01_n9'
    def mood(i):
        if i==12 and empty:return dict(emo="sad",face_yaw=-.6+.99*f.u(.12,.8),look=(.84,.72),lean=-.08*f.u())
        if i==12:return dict(emo= 'smile' if relieved else 'scared',
            look=(-.6,-.18),mouth=f.face("BEN","BEN").get("mouth",0)*.38 if f.id=="c01_b1" else .25*(1-f.u(.35,.55)),lean=(.18*f.u() if f.s.shot.action.endswith('2') else .18*(1-f.u(.1,.55))) if relieved else 0)
        if i==13:return dict(emo='focused',look=(-.95,.68-.74*f.u(.65,.9) if reveal else 0),face_yaw=-.8,lean=-.14*f.u(.2,.58) if reveal else 0)
        return 'watch'
    A.class_sit(f,mood,skip=['REMY'] if empty or (relieved and f.s.shot.action.endswith('2')) else [],rows=[3],pencil_ear=False)
    if empty:f.put(2000,lambda c:rect(c,0,0,2400,1350,"a2bbcf",.18))
    if not empty:
        def detail(c):
            r=f.s.rigs['BEN']
            ear(c,r)
            if not relieved:jam(c,r)
        f.put(1155.5,detail)
        f.put(1198,lambda c:toast(c,680,892,1.15))
def game(f):
    A.class_sit(f,lambda i:dict(lean=1.03*f.u(),face_roll=.32*f.u(),look=(0,1),emo='focused') if i==2 else
                dict(emo='scared',mouth=.22) if i==12 else ['whisper','giggle','happy'][i%3],occupants=seats,pencil_ear=False)
    breakfast(f)
def insert(fn):
    return ins(lambda f,c:fn(c,f.p,f.t))
line(ns,'c01_n6',S(room,V(1300,846,1490),game),S(row,V(801,755,484),friends),
     insert(T.ins_pencil_turn),S(row,V(994,722,852),friends,whip=V(967,722,748),pan=(0,0,1)),
     cues=['you','a pencil','and right'])

def passing(f):
    friends(f)
    if f.id=='c01_n8':f.walk('CROW',345,1550,1210,z=1230,speed=.72,view='side',arms_back=True,reach={'l':(-.15,-.51),'r':(-.16,-.53)})
    elif f.s.shot.action.endswith('1'):
        f.walk('CROW',115,345,1155,speed=.26,view='side')
        # Look between two shoulders. Each pupil ducks as his shoes reach them.
        def duck(c):
            B.passenger(c,'KID7',7,1020+310*f.u(.08,.40),94,1,f.t)
            B.passenger(c,'KID18',639,1010+317*f.u(.38,.79),106,-1,f.t)
        f.put(1600,duck)
    else:f.on('CROW',(345,1155),view='side')
def jam(c,r):
    x,y,R=r['head']
    preserve(c,x-.19*R,y+.245*R,.158*R)
def close(f):
    friends(f)
    a=f.u(.03,.58) if f.id=='c01_n7' else 1
    e=f.u(.61,.73)-f.u(.79,.95) if f.id=='c01_n7' else 0
    f.on('CROW',(345,1155),'nose',1,bend=1.044*a,mouth=.25*f.face("CROW","CROW").get("mouth",0),look=(.86,.25-.48*e),view='side')

line(ns,'c01_n7',S(row,V(291,1009,631),passing,pan=(96,0,1)),
     S(row,V(345,1072,423),passing),S(row,V(589,625,759),close,tilt=106,pan=(64,0,1.11)),
     cues=['he stops','and he bends'])
BUBBLE_AT.update(c01_c3=(1518,930,75),c01_b1=(862,945,80),c01_c4=(1037,933,87))
for lid,x,w in [('c3',674,535),('b1',726,549),('c4',646,528)]:
    line(ns,'c01_'+lid,S(row,V(x,736,w),close,still=lid=='c4'))
line(ns,'c01_n8',ins(lambda f,c:wipe_jam(c,f.p,f.t)),S(row,V(808,746,535),friends),
     S(row,V(428,1064,813),passing,pan=(625,0,.99)),insert(T.ins_hood_drop),cues=["it's only","he walks","and the pencil"])

def fence(f):
    last=f.s.shot.action.endswith('3')
    f.town([(x+12*sin(j*3.7),1116+52*(j%3)) for j,x in enumerate(range(906,1920,107))],
           who=P.KIDS,d=lambda i:1 if i<4 else -1,emo=lambda i:['shock','sad','focused'][i%3],face_yaw=lambda i:.12*(4-i),look=lambda i:(.12*(4-i),-.24),lean=lambda i:.05*sin(i*4+f.p))
    f.on('CROW',(1080,1580),'idle',1,k=476/K.PPM,view='back',
         wind=.5+.26*sin(2*pi*f.p),hand=.07+.30*f.u(.19,.86) if last else .07*f.u(),no_shadow=True)
future=dict(crowd=True)
line(ns,'c01_n9',S(row,V(1025,861,1020),friends,pan=(47,0,.95)),
     S('dy_front+demolition',V(1200,675,2390),fence,live=future,pan=(0,0,1.05)),
     S('dy_front+demolition',V(1000,855,1680),fence,live=future,transition='out'),
     cues=['and magnus','and for'])

def spoken(f,c):
    # A dialogue-locked beat must cover the entire voice. Here two angles share it.
    m=c.get_matrix()
    def draw(c):
        c.set_matrix(m)
        TALKBOX(c,f.s.shot,f.T,f.s.rigs['CROW'],f.s.rigs)
    TOP.append(draw)

# In both bows the two hands are deliberately clasped behind the waist.
# His elbows stay above the wrists as his shoulders rotate towards the floor.
bows={'c01_n1_a1','c01_n1_a2','c01_n7_a3','c01_c3_a1','c01_b1_a1','c01_c4_a1'}
# Tracking past classmates and extreme detail inserts deliberately crop heads.
# In the two-shot only Crow's trailing coat and bent elbows are out of frame.
# At the board we see the near eye, nose, speaking mouth and chalk. The back of the head is beyond the right edge.
eyes={'c01_n1_a5','c01_n3_a4','c01_c1_a1'}
details={'c01_n8_a1','c01_n8_a4'}
reflections={'c01_n3_a4'}  # Two optical images inside the eyes, no second actor or floor.
WAIVE={
    'ELBOW':bows,'ARM_DIR':bows,
    'HEAD_EDGE':eyes|details|{'c01_n3_a1'},
    'EDGE_CUT':eyes|details|(bows-{'c01_n1_a1','c01_n1_a2'}),
    'DOUBLE_DRAW':reflections,'EXTRA_TWICE':reflections,'FEET_OFF_FLOOR':reflections,
}

def preserve(c,x,y,r):
    if r<=0:return
    with T.at(c,x,y,r/100,-.2):
        for a,b,w,h in [(-54,0,56,51),(3,10,78,67),(68,17,40,43)]:
            oval(c,a,b,w,h,'b0306a',0)
        oval(c,-33,42,42,20,'922053',0)
        oval(c,-37,-24,32,10,'ffb3cf',0)
        oval(c,7,-29,10,8,'fff1ed',0)
        for a,b in [(23,17),(-57,21),(62,6)]:oval(c,a,b,6,10,'ffc370',0)
        poly(c,[(65,46),(93,38),(106,68),(88,86),(58,75)],'ffcb76',6)

def toast(c,x,y,k):
    with T.at(c,x,y,k):
        oval(c,0,5,58,12,'7d4231',0,.45)
        c.scale(1,.55)
        crust=[(-47,16),(-53,-10),(-44,-26),(-13,-30),(-2,-15),(12,-19),(21,-8),(43,-14),(51,16),(41,25),(-39,24)]
        poly(c,crust,'c2783b',3)
        c.translate(0,-9);poly(c,crust,'ffe0a1',2)
        c.scale(.83,.72);poly(c,crust,'b0306a',0)
        oval(c,-18,-7,12,4,'ff99bf',0)
        for a,b in [(8,5),(-25,7),(27,0)]:oval(c,a,b,2,3,'ffeeae',0)
        for a,b in [(56,-28),(7,-39),(27,-35)]:oval(c,a,b,5,4,'ffdb95',1)

def breakfast(f):
    def cheek(c):
        x,y,r=f.s.rigs['BEN']['head']
        X,Y=x-.98*r,y+.21*r
        T.pencil(c,X+.04*r,Y-.26*r,9,r*8.1,1.23,letters=False)
        oval(c,X,Y,.126*r,.18*r,'ffdaaf',.02*r)
        oval(c,X+.01*r,Y,.072*r,.117*r,'e69b79',0)
        oval(c,X+.037*r,Y+.05*r,.052*r,.061*r,'ffdaaf',0)
        preserve(c,x-.595*r,y+.286*r,.163*r)
    f.put(1006,cheek)
    f.put(1048,lambda c:toast(c,1870,789,.98))

@T._plate
def wipe_jam(c,u,t):
    T._room(c)
    with T.at(c,940,488,13*352/K.height('BEN')):
        K.draw(c,'BEN',K.height('BEN')*.0311,K.height('BEN')*.8417,face=-.96,emo='scared',look=(-.6,.35),t=t)
    T.pencil(c,1332,540,9,7650,-.24,letters=False)
    oval(c,1300,712,128,150,T.SK,10)
    oval(c,1288,716,75,94,'e79b7b',0)
    oval(c,1260,754,57,60,T.SK,0)
    q=ramp(u,.13,.71)
    preserve(c,843+128*q,672,137*(1-ramp(u,.25,.68)))
    T._arm(c,585+493*q,700+174*(1-ramp(u,.08,.38))+600*ramp(u,.68,.94),176)

# Keep the short sentences intact, including the period in the honorific.
MOVES['c01_c1_a1'].bubble_groups=(2,)
MOVES['c01_c3_a1'].bubble_groups=(4,)
for angle in ('c01_c2_a1','c01_c2_a2'):
    MOVES[angle].bubble_groups=(3,3,3,3,3,4)


# Reverse the entire row axis together. The speech layer uses the resulting
# matrix to place the cheek, and still paints its text in screen coordinates.
def right_ear_angle(paint):
    def reverse(f):
        from filmkit import core
        c=f.s.c
        m=c.get_matrix()
        c.set_matrix(cairo.Matrix(-m.xx,m.yx,-m.xy,m.yy,1920-m.x0,m.y0))
        if not f.g.flat:
            sh=f.s.shot
            c.set_source_surface(core.background(sh.stage,sh.size,sh.camera[2]))
            c.paint()
        paint(f)
    return reverse

for action,move in MOVES.items():
    if action.startswith(('c01_n6_a2','c01_n6_a4','c01_n7_', 'c01_c3_', 'c01_b1_', 'c01_c4_', 'c01_n8_', 'c01_n9_a1')):
        move.paint=right_ear_angle(move.paint)
