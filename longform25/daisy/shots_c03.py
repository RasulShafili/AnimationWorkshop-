"""Tuesday's arithmetic. Wednesday's unanswered hand."""
from dy_kit import *
from la_core import line as inkline

ROOM='dy_room9'
BACK=ROOM+'_back'
SIDE=ROOM+'_close'
HOME='dy_home+evening'
AM='dy_home+morning'
DAWN=SIDE+'+dawn'
def cut(n,*beats,cues=()):
    line(globals(),'c03_'+n,*beats,cues=[w.lower() for w in cues])
def blank(f):pass
def insert(fn,**kw):
    return ins(lambda f,c:fn(c,f.p,f.t,**kw))

def calendar(f):
    def page(c):
        box(c,1669,363,179,82,'fff1ce',6)
        box(c,1669,363,179,22,'c64732',4)
        for x in (1700,1818):box(c,x,354,8,21,'383138',3)
        label(c,'TUESDAY',1759,427,33,'713726')
    f.put(5,page)

def pupil(f,think=False):
    A.class_sit(f,'focused',rows=[3],skip=['BEN'])
    u=f.u(.24,.62)
    def pencil(c,r):
        x,y=r['hands']['r'][:2]
        T.pencil(c,x,y-13,17,410,-1.08,'plain',False,col='e57336')
        if think:T.puff(c,962,637,f.p,139,k=.94)
    f.sit('BEN','ben','sit',-1,after=pencil,over=dict(emo='happy' if think or u>.6 else 'focused',
        look=(-.4,.9-1.5*u),mouth=.08+.3*u,arms_front=True,reach={'r':(-.24+.015*sin(f.p*32)*(1-u),-.396-.09*u)}))
cut('n1',S(BACK,V(1756,313,590),calendar,transition='in',tilt=38),
    S(SIDE,V(753,758,776),pupil,push=1.13),cues=['in Room'])

def hush(f):
    def sun(c):
        poly(c,[(570,215),(765,215),(1190,627),(915,627)],'ffe5a0',0,.11)
        for i in range(23):
            oval(c,775+i*10,340+86*sin(i*4)+14*f.p,1.4,1.4,'fff5d2',0,.42)
    f.put(4,sun)
    f.on('CROW',(961,756),reach={'r':(.18,-.48-.16*f.u(.08,.49)),'l':(-.14,-.41)},look=(.35,.35),mouth=.23*max(0,sin(f.p*17))*(1-f.u(.55,.75)))
def still_pens(f):
    A.class_sit(f,'focused',rows=[3],skip=['BEN','REMY'])
    for i,who in enumerate(('BEN','REMY')):
        u=f.u(.4,.75) if not i else 0
        def catch(c,r,i=i,u=u):
            x,y=r['hands']['r'][:2]
            T.pencil(c,x,y-12,17,380,-1.2,'plain',False,col='e86822')
            if not i:
                x,y=r['hands']['l'][:2]
                a=1-f.u(.04,.59)
                x-=130*a;y-=75*a-21*sin(a*9)+18
                for d in (-1,1):oval(c,x+d*7,y-6,7,4,'fbfffc',1)
                oval(c,x,y,6,8,'302637',1)
        f.sit(who,('ben','remy')[i],'sit',-1,after=catch,over=dict(emo='focused',look=(-.9,.65-u*.48),
              reach={'r':(-.16,-.49),'l':(-.30,-.458-.095*u)},arms_front=True,**({'scarf':'ff7926'} if i else {})))
cut('n2',S(BACK,V(940,418,327),hush,push=1.12,live=dict(board='')),
    S(ROOM,'wide',lambda f:LEAN(f,None,'forward',(.03,.85),spread=.64),push=1.11),
    S(SIDE,V(870,806,860),still_pens),S(SIDE,V(831,685,548),lambda f:pupil(f,True),push=1.09),
    cues=['Only','because','thinking'])

def erase(f):
    # Match cut to the last three houses on each street. Crow stays planted.
    q=min(2.999,3*f.p)
    row=int(q);a=q-row;u=ramp(a,.035,.96)
    count=12*row+9+(2 if row==2 else 3)*u
    f.live(houses=True,wipe=count/36,desks=False,teacher_desk=False)
    x=596+80*(count-12*row);y=303+117*row
    def sweep(c,r):
        X,Y=r['hands']['r']
        T.sponge(c,X,Y,615,rot=-.08)
        oval(c,X,Y,20,20,'efbf97',2)
        if .12<a<.78:T.puff(c,X-55,Y,a/.78,86,k=.6)
    k=f.k(756)*1.32
    h=K.height('CROW',k)
    dx=x-1262
    f.on('CROW',(1262,833),view='back',k=k,no_shadow=True,after=sweep,
         reach={'r':(dx/h,(y-833)/h),'l':(-.14,-.4)},
         elbows={'r':(.245,(y+96-833)/h)})
last=dict(houses=True,wipe=35/36,board='',desks=False,teacher_desk=False)
def math(f):
    f.put(8,lambda c:label(c,'12 × 3',1080,444,116,'fff7dc'))
def lena(f):
    A.class_sit(f,'focused',rows=[3],skip=['r3c3'])
    h=f.u(.12,.77) if f.id.endswith('n3') else 1
    f.sit('LENA','r3c3','sit',-1,over=dict(motion_yaw=-.16,face_yaw=-.9,emo='sad',look=(-.8,-.35),arms_front=True,
        reach={'r':(.275,-.49-.48*h)},elbows={'r':(.22,-.39-.32*h*h)}))
def question(f):
    math(f)
    u=f.u(.05,.44) if f.g.push else 1
    f.on('CROW',(1380,756),'idle',1,brow=u,face_yaw=.08+.66*u,look=(u,.25),arms_front=True,
         reach={'r':(.23,-.43-.10*u)},after=held('sponge','r',1.45))
cut('n3',S(BACK,V(1080,417,1310),blank,live=dict(houses=True,desks=False,teacher_desk=False)),
    S(BACK,V(1363,435,747),erase),S(BACK,V(1112,423,1050),math,live=last,tilt=-24),
    S(SIDE,V(1564,665,693),lena,tilt=-40),cues=['knock','families','And Lena'])
# Reframe on each match cut so the reset reads as an edit, not a fast arm.
MOVES['c03_n3_a2'].follow=lambda u,duration:(1363,350+69*min(2,int(3*u/duration)))
BUBBLE_AT['c03_l1']=(657,243,72)
cut('l1',S(SIDE,V(1447,641,740),lena))
cut('n4',S(BACK,V(1433,493,617),question,live=last,push=1.18),S(BACK,V(1504,538,289),question,live=last,still=True),cues=['It'])

def bell(f):
    def ring(c):
        box(c,1854,257,129,71,'703938',7)
        oval(c,1918,271,59,59,'9c2e29',4)
        oval(c,1910,264,49,48,'df5842',3)
        oval(c,1918,271,10,10,'ffdc84',3)
        x=1918+31*sin(f.p*38)*(1-f.u(.7,1))
        inkline(c,[(1918,349),(x,331)],'383440',7)
        oval(c,x,331,9,9,'bda788',2)
    f.put(5,ring)
def goodbye(f):
    for i in range(3):
        f.walk('KID'+str(7+i),2220-107*i,2650,779+i*9,speed=1.55,emo='happy')
    f.on('KID1',(1930,814),'idle',-1,arms_front=True,reach={'l':(-.235+.055*sin(f.p*14),-.91)},elbows={'l':(-.23,-.64)},emo='happy',mouth=.4,look=(-1,-.5))
def wave(f):
    u=f.u(.08,.39)
    f.on('CROW',(1400,756),d=1,look=(.96,.2),mouth=.4*u,face_yaw=.4,arms_front=True,
        reach={'r':(.145+.063*u,-.42-.23*u)},elbows={'r':(.156,-.55)})
cut('n5',S(BACK,V(1839,266,461),bell,live=dict(clock=(15,0)),shake=.32),
    S(BACK,V(2017,611,865),goodbye,live=dict(door=1,desks=False,clock=(15,0))),
    S(BACK,V(1440,493,587),wave,live={**last,'clock':(15,0)},still=True),cues=['somebody','And he'])
def fence(f):
    for i,w in enumerate(('KID4','LENA','BEN','REMY')):
        q=f.u(.04+i*.1,.53+i*.1)
        x,y=((576,1198),(706,1224),(847,1207),(983,1186))[i]
        # Four different responses to the same notice, travelling down the row.
        pose=({'face_roll':-.17*q,'lean':-.08*q},
              {'reach':{'l':(-.105,-.41-.24*q)},'arms_front':True},
              {'face_roll':-.11*q,'mouth':.28*(1-q)},
              {'reach':{'r':(.1,-.48-.135*q)},'arms_front':True})[i]
        f.on(w,(x,y),d=-1,z=y,emo=('sad','surprise','shame','sad')[i],
             face_yaw=-.65+.4*q,look=(-.96,.15+.6*q),**pose)
cut('n6',S('dy_front',V(1320,617,1770),blank,pan=(-116,57,.82),parallax='branch'),
    S('dy_front',V(405,984,877),blank,whip=V(343,1043,681),pan=(0,0,.90)),
    S('dy_front',V(783,1050,663),fence,pan=(14,2,.97)),cues=['And','Nobody'])

# Chalk follows a rounded figure 3, lifts, then curls into the 6.
def board(f):
    writing=f.g.paint is board and f.id=='c03_n7'
    q=f.u(.08,.98) if writing else 1
    three=[(991,397),(1004,386),(1020,386),(1031,395),(1030,408),(1022,418),(1009,421),
           (1027,424),(1035,436),(1031,451),(1018,459),(1001,458),(990,450)]
    six=[(1095,385),(1081,390),(1069,403),(1060,424),(1059,442),(1065,454),
         (1079,460),(1093,455),(1100,442),(1095,427),(1084,421),(1070,423),(1060,434)]
    def path(points,u):
        t=12*clamp(u)
        i=min(11,int(t))
        return points[:i+1]+[tuple(a+(b-a)*(t-i) for a,b in zip(points[i],points[i+1]))]
    left,right=path(three,q/.46),path(six,(q-.55)/.45)
    def marks(c):
        inkline(c,left,'fff6da',10)
        if q>.55:inkline(c,right,'fff6da',10)
    f.put(5,marks)
    u=ramp(q,.46,.55)
    x,y=[a+(b-a)*u for a,b in zip(left[-1],right[-1])]
    h=K.height('CROW',f.k(756))
    f.on('CROW',(898,756),'board',reach={'r':((x-918)/h,(y-756)/h),'l':(-.14,-.4)})
def sneak(f):
    def both(c,r):
        held('sandwich','l',1.4)(c,r)
        x,y=r['hands']['r'][:2];T.pencil(c,x+7,y,9,365,-.25,letters=False)
    f.walk('BEN',1070,1196,828,'sneak',speed=.46,emo='scared',look=(.9,.24),arms_front=True,
           reach={'r':(.21,-.58),'l':(-.17,-.44)},after=both)
    board(f)
def steal(f):
    def hand(c):
        y=787+192*f.u(.39,.94);x=1610-265*f.u(.03,.75)
        inkline(c,[(2320,350),(x,y)],'152437',178)
        inkline(c,[(2320,350),(x,y)],'2869d9',153)
        oval(c,x,y,99,99,'f4c294',8)
        T.pencil(c,x-52,y+44,9,2320,-.21,letters=False)
    f.put(1600,hand)
cut('n7',S(BACK,V(947,488,705),board,live=dict(board='',desks=False)),
    S(BACK,V(1166,617,1080),sneak,live=dict(board='',desks=False)),
    S(ROOM+'_desk',V(1220,960,1390),steal,live=dict(case_open=lambda f:f.u(.06,.39)),push=1.09,pan=(0,0,.96)),cues=['You creep','Your'])
cut('c1',S(BACK,V(1020,468,756),board,live=dict(board='',case_open=1,desks=False)))

def lunch(f,drop=False):
    board(f)
    u=1 if drop else f.u(.25,.65)
    fall=f.u(.16,.64) if drop else 0
    def bread(c,r):
        x,y=r['hands']['l'][:2]
        if not fall:held('sandwich','l',1.7)(c,r)
        else:T.sandwich(c,x-13*fall,y+255*fall*fall,740,rot=fall*2)
        x,y=r['hands']['r'][:2]
        T.pencil(c,x+9,y,9,565,-.7,letters=False)
    f.on('BEN',(1063,1050),d=-1,arms_front=True,emo='sad' if drop else 'scared',
         look=(.84-1.8*u,.12+.79*u),face_yaw=-.45*u,reach={'l':(-.27,-.57-.04*u),'r':(.16,-.45)},after=bread)
    def bin_(c):
        x=908
        oval(c,x,1049,103,16,'443337',0,.28)
        poly(c,[(x-90,856),(x+90,856),(x+66,1052),(x-66,1052)],'41615c',5)
        for j in range(-2,3):inkline(c,[(x+j*30,875),(x+j*23,1034)],'658980',10)
        oval(c,x,857,93,18,'1f2e31',5)
        box(c,x-94,857,188,21,'749a8b',7)
    f.put(1100,bin_)
cut('n8',S(BACK,V(1090,595,969),lunch,live=dict(desks=False,case_open=1,board='')),
    S(BACK,V(1069,698,1450),lambda f:lunch(f,True),live=dict(desks=False,case_open=1,board=''),tilt=16,pan=(0,0,.91)),cues=['so'])

def options(f):
    def choices(c):
        box(c,595,762,181,78,'cf5135',34)
        box(c,588,820,198,25,'fff3cf',10)
        for x in range(679,746,22):inkline(c,[(x,763),(x-13,793)],'fff9df',9)
        box(c,833,641,168,202,'f9e5ba',15)
        box(c,820,634,194,34,'c06237',4)
        label(c,'FLOUR',915,764,37,'8c4a30')
        oval(c,1473,784,126,68,'d68039',4)
        inkline(c,[(1553,801),(1615,797),(1641,737)],'be6126',34)
        for x in (1351,1443):poly(c,[(x-23,726),(x-19,652),(x+31,707)],'e58a3c',4)
        oval(c,1398,745,85,71,'ef9842',4)
        for d in (-1,1):
            x=1398+33*d
            inkline(c,[(x-12,743),(x,749),(x+12,743)],'56342c',6)
            oval(c,x,828,32,19,'ffdfac',3)
        oval(c,1398,766,9,6,'723534',1)
    f.put(1210,choices)
def hiding(f):
    options(f)
    f.on('BEN',(1060,1040),emo='focused',look=(-1+2*f.u(.18,.85),.85),face_yaw=f.u(.12,.89)-.5)
def proud(f):
    options(f)
    f.on('BEN',(1060,1040),emo='happy',look=(.87,.7),mouth=.26,face_yaw=.5)
cut('n9',S(HOME,V(1100,593,1367),hiding,pan=(93,0,1.05)),
    S(HOME,V(1095,550,1044),proud),insert(T.ins_pot40,night=True),cues=['and','you put'])

def brush(f):
    def toothbrush(c,r):
        x,y=r['hands']['r'][:2];hx,hy,rad=r['head']
        b=(hx+.18*rad,hy+.39*rad)
        inkline(c,[(x,y),b],'48b097',15)
        oval(c,*b,22,11,'fcfffc',1)
    options(f)
    f.on('BEN',(697,997),emo='happy',face_yaw=.3,look=(-.8,0),reach={'r':(.17+.025*sin(24*f.p),-.68)},arms_front=True,after=toothbrush)
    f.on('DOT',(1314,1077),d=-1,lean=-.08*f.u(.04,.63),emo='smile',look=(-.8,.67),face_yaw=-.52,reach={'l':(-.25,-.61)},arms_front=True)
cut('n10',S(HOME,V(1275,663,746),brush,live=dict(extra=True),push=1.1),
    insert(T.ins_pot40,take=True,night=True),S(HOME,V(750,490,750),brush),cues=['draws','you'])
def milk(f):
    def glass(c,r):
        x,y=r['hands']['r'][:2]
        box(c,x-18,y-62,79,119,'d7f7fb',9,3,.73)
        box(c,x-12,y-29,67,79,'fffaeb',4,1)
        oval(c,x,y,24,24,'ffd5ae',3)
    f.on('BEN',(896,1040),after=glass,emo='scared',look=(1,.08),face_yaw=.55,arms_front=True,
        reach={'r':(.225,-.51-.137*f.u(0,.32))})
def praise(f):
    def stub(c,r):
        x,y=r['hands']['l'][:2]
        T.pencil(c,x-9,y-15,3,1080,-1.32)
    f.on('DOT',(1330,1080),d=-1,emo='happy',look=(-.8,-.47),face_yaw=-.34,after=stub,
        arms_front=True,reach={'l':(-.31,-.53-.29*f.u(.06,.39))})
cut('n11',S(AM,V(1850,594,1125),blank,pan=(-110,0,.74)),S(AM,V(938,477,860),milk),
    insert(T.ins_shavings),cues=['on the fridge','hardly'])
cut('d1',S(AM,V(1215,714,870),praise,push=1.12))

def sprint(f):
    def shadow(c):
        x,_=chase(409,922,speed=.59,k=f.k(1110))(f.t,f.T)
        c.save();c.translate(x,1112);c.transform(cairo.Matrix(1,-.125,.4,1,0,0))
        halo(c,-211,0,351,33,'553146',.57)
        c.restore()
    f.put(1109,shadow)
    def toast(c,r):
        x,y,rad=r['head']
        c.save();c.translate(x+.42*rad,y+.4*rad);c.rotate(.48)
        box(c,-8,-6,52,45,'bd6728',9,3)
        box(c,-3,-2,42,36,'ffdc87',6,0);c.restore()
    f.walk('BEN',409,2200,1110,'run',speed=.59,after=toast,emo='focused',face_yaw=.74)
def broken(f,c):T.ins_please(c,.67+.33*f.p,f.t)
cut('n12',ins(lambda f,c:T.ins_please(c,.67*f.p,f.t)),ins(broken,push=1.23),
    S('dy_street+motion',V(510,922,976),sprint,live=dict(letter=False),track=chase(409,922,speed=.59,k=SL.ppm('dy_street',1110)/K.PPM,lead=95),parallax='branch'),
    cues=['right where','you run'])

def crack(f):
    f.on('CROW',(850,1155),'tiny',1,view='back',front=True,hand=1,head_x=.004*sin(2*pi*f.p))
    def jamb(c):
        for x in (790,894):box(c,x,906,15,245,'754735',4,3)
        box(c,779,896,141,53,'ad6843',8,4)
        box(c,776,982,147,20,'995135',5,3)
        for x,w in [(0,678),(1022,1378)]:
            rect(c,x,0,w,1350,'291f27')
            rect(c,x+w-17 if not x else x,0,17,1350,'7b4735')
    f.put(2000,jamb)
def knees(f):
    f.on('CROW',(850,1155),'tiny',-1,front=True,hand=1,head_x=-.004*sin(2*pi*f.p),child=True,look=(-.18,-.2))
def peek(f):
    f.on('BEN',(1390,1020),d=1,emo='sad',look=(.93,-.08),face_yaw=.56)
cut('n13',S('dy_corridor+dawn','door',blank,push=1.15),
    S(DAWN,V(849,851,1210),crack,live=dict(rows=[3]),push=1.09),
    S(DAWN,V(850,881,1510),knees,live=dict(rows=[3]),push=1.1,pan=(0,0,.91)),
    S(DAWN,V(837,735,539),knees,live=dict(rows=[3]),push=1.09),cues=['and he','he\'s on','his knees'])
cut('n14',HAND('CROW',DAWN,up=1,move='tiny',tiny_side=True,child=True,head_x=lambda f:-.067-.004*sin(2*pi*f.p),x=850,y=1155,d=-1,live=dict(rows=[3]),still=True))
cut('n15',S(BACK+'+dawn',V(1164,486,1520),blank,live=dict(board='',rows=[])),
    S(DAWN,V(849,730,486),knees,live=dict(rows=[3]),still=True),
    S('dy_corridor+dawn',V(1373,620,687),peek,live=dict(door=.15),still=True,transition='out'),cues=['but','like'])

MOVES['c03_l1_a1'].bubble_groups=(5,)
MOVES['c03_c1_a1'].bubble_groups=(6,)
MOVES['c03_d1_a1'].bubble_groups=(5,3)
BUBBLE_AT['c03_c1']=(1215,169,66)
BUBBLE_AT['c03_d1']=(595,282,74)
