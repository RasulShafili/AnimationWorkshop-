"""The second knock. Monday morning in Room Nine."""
from dy_kit import *
import la_hands as palms

front='dy_front+new'
street='dy_street+motion'
room='dy_room9+new'
back='dy_room9_back+new'
gallery='dy_empty+c08'
def cut(id,*shots,cues=()):
    line(globals(),'c08_'+id,*shots,cues=[w.lower() for w in cues])

def bouquet(c,x,y,h):
    for i in (-1,0,1):
        a,b=x+i*h*.049,y-(.13-.026*abs(i))*h
        stroke(c,[(x,y+.03*h),(a,b)],'52812c',h*.01)
        oval(c,a,b,h*.036,h*.035,('ed7760','ffcf3d','fb9b6d')[i],1)

def school(f):
    # Arrivals behind the gate. Continue from their last marks on the lemonade cut.
    for i,x in enumerate((195,328,416,576,726,904,1230,1510,1750,1940,2075,2215)):
        d=1 if i<7 else -1
        y=1076+(i*31)%55
        target=x+d*(134+19*(i%4))
        mood=("happy","smile","focused")[i%3]
        if f.g is MOVES["c08_n1_a1"]:
            f.walk(P.KIDS[i+4],x,target,y,speed=.24+.026*(i%3),emo=mood)
        else:
            f.on(P.KIDS[i+4],(target,y),"idle",d,emo=mood,face_yaw=d*(.12+.47*f.u(.1,.78)),reach={"r":(.18,-.48-.29*f.u(.06,.54)*(i%2))})
    for i,x in enumerate((965,1120,1420,1650)):
        f.on(P.KIDS[i],(x,1190-i%2*80),'idle',1 if i%2==0 else -1,
             motion_yaw=0,face_yaw=.19*(-1)**i,elbows={'r':(.18,-.466)},reach={'r':(.102,-.58)},emo=('smile','happy')[i%2],after=held(bouquet,m=1.4))
cut('n1',S(front,V(1250,645,2020),school,transition='in',pan=(-50,30,.745)),
    S(front,V(616,961,1190),school,pan=(-155,75,1.03)),cues=['and the big'])

def hat(c,x,y,h):
    box(c,x-.06*h,y,.12*h,.075*h,'403744',.02*h,2)
    oval(c,x,y,.092*h,.018*h,'29232e',2)
def names(c,x,y,h):
    OB.clipboard(c,x,y,h*.87,at='grip',d=1,rot=-.04,items=('Mills','Diaz','Patel','Jones'),done=2)
def visit(f):
    first=f.id=='c08_n2' and f.g is arrival
    last=f.g is refusal
    tap=f.u(.52,.69) if last else f.u(.01,.09)*(1-f.u(.14,.34))
    if first:tap=0
    f.on('CROW',(1002,1020),'knock',1,knock=tap,c08=True,after=held(hat,'l'),soft=True,
         reach={'l':(-.115,-.41),'r':(.207+.12*tap,-.46-.23*(f.u(.68,.97) if first else (1-f.u(.12,.29) if not last else f.u(.37,.57))))},
         look=(.7,.18),mouth=.25*sin(pi*f.u(.43,.92)) if not first else 0)
    f.on('LENA',(804,1060),'idle',1,reach={'r':(.15,-.49)},after=held(names),emo='focused')
    opening=1-f.u(.09,.26) if last else 0 if first else f.u(.16,.39)
    f.live(letter=False,door=opening)
    if opening:
        def neighbour(c):
            edge=1112+175*(1-.94*opening)
            c.save();c.rectangle(edge,650,1286-edge,312);c.clip()
            r=P.person(c,P.CITY[18],1214,963,f.t,-1,154/K.PPM,'idle',
                       face_yaw=-.45,emo='focused' if last else 'sad',look=(-.86,-.28),
                       reach={'l':((edge-1214)/K.height(P.CITY[18],154/K.PPM),-.51)},arms_front=True)
            c.restore()
            if opening>.24:palms.grasp(c,P.CITY[18],r,'l')
        f.put(990,neighbour)
arrival=S(street,V(1140,770,1380),visit,pan=(-95,20,1.08))
refusal=S(street,V(1050,755,800),visit,shake=.26)
cut('n2',arrival,S(street,V(1010,776,782),visit),
    S(street,V(784,503,1600),lambda f:None,live=dict(state='new',roof=lambda f:1-f.u(.06,.88)),tilt=86),
    refusal,cues=['He knocked','And now','Some people'])

def confess(f):
    f.on('REMY',(1260,1120),'idle',-1,scarf=False,emo='smile',look=(-.65,0))
    f.on('BEN',(1080,1140),'idle',1,emo='sad',front=True,reach={'r':(.078,-.62-.055*f.u(.12,.55))},elbows={'r':(.18,-.52)},mouth=.19+.15*sin(f.p*33))
    for i in range(12):
        f.on(P.KIDS[i],(692+i%6*174+82*(i//6),1566+95*(i//6)),'idle',view='back',z=1700+i,k=1.02,face_roll=.08*sin(i*3.6))
def counter(f):
    handoff=f.s.shot.action.endswith('a3')
    q=f.u(.02,.35) if handoff else 0
    release=f.u(.37,.56) if handoff else 0
    gone=handoff and f.p>.63
    f.on('REMY',(1190,1120),'idle',-1,scarf=False,emo='smile',front=True,look=(-.68,.18),
         reach={'l':(-.21-.012*q+.10*release,-.57+.09*release),'r':(.175,-.56)},arms_front=True)
    for i in range(3):
        who=P.KIDS[7+i]
        if gone:
            f.walk(who,933-186*i,490-186*i,1165-i*40,t0=.63*f.s.shot.duration,speed=.33,emo='happy',
                   after=held(lambda c,x,y,h:T.pencil(c,x,y,19,h*.9,-.9,'plain',False),'l') if not i else None)
        else:
            f.on(who,(930-230*i,1165-i*40),'idle',1,emo=('smile','focused','happy')[i],look=(.75,0),
                 arms_front=True,reach={'r':(.19+.009*q-.082*release,-.59-.058*q+.075*release)} if i==0 else {})
    def pass_pencil(c):
        a,b=f.s.rigs['REMY'],f.s.rigs[P.KIDS[7]]
        x,y=a['hands']['l']
        u,v=b['hands']['r']
        grip=ramp(q,.69,1)
        ax=mix(x-25,u+25,grip)
        ay=mix(y+5,v-5,grip)
        T.pencil(c,ax,ay,19,584,-.22,'plain',False)
        palms.grasp(c,'REMY',a,'l')
        palms.grasp(c,P.KIDS[7],b,'r')
    if not gone:f.put(1350,pass_pencil)
    def desk(c):
        box(c,975,970,620,300,'884534',8)
        box(c,954,945,662,42,'cc864d',9)
        box(c,1050,1002,463,79,'ffebba',6)
        label(c,'LOST PROPERTY',1280,1044,43)
        if gone:return
        T.hats(c,1440,943,492)
        for i in range(10):T.pencil(c,1029+i%4*87,943-i//4*5,19,420,0,'plain',False)
    f.put(1400,desk)
def shoes(f):
    f.on('REMY',(1190,1120),'idle',-1,scarf=False,ankles={'r':(.15,-M.SOLE-.16*f.u(.14,.48)),'l':(-.09,-M.SOLE)})
    def red(c,r):
        x,y=r['ankles']['l'][:2]
        oval(c,x,y+6,32,14,'d8372c',2)
        stroke(c,[(x-23,y+7),(x+23,y+7)],'fff2db',1.8)
    f.on('BEN',(914,1120),'idle',after=red)
hall='dy_corridor+new'
cut('n3',S(front,V(1160,988,850),confess,push=1.1),
    S(hall,V(978,864,1510),counter,pan=(136,0,.99)),
    S(hall,V(1225,789,1180),counter,pan=(0,0,.93)),
    S(hall,V(1060,1050,590),shoes),cues=['Remy','eleven','still'])
def homework(f,c):T.ins_homework(c,f.p,f.t,marked=f.g is marked)
marked=ins(homework)
def eye(f):f.on('CROW',(1190,753),'stare',-1,c08=True,eyes=.7-f.u(.36,.69))
cut('n4',ins(homework),marked,S(back,V(1190,409,226),eye,live=dict(board='')),cues=['And next','Sadly'])

def tour(f):
    f.walk('DOT',1110,1420,1220,speed=.38,emo='smile',look=(.68,-.69),reach={'r':(.245,-.72)},elbows={'r':(.164,-.543)})
    f.walk('CROW',790,1070,1200,speed=.25,c08=True,soft=True,look=(.92,.54-.68*f.u(.29,.76)),face_roll=.13-.16*f.u(.35,.9),reach={'r':(.12,-.456)})
cut('n5',S(gallery,V(1200,670,2380),lambda f:None,pan=(0,0,.94)),
    S(gallery,V(488,523,965),lambda f:None,pan=(1416,0,.97)),
    S(gallery,V(1100,535,1640),tour,pan=(302,4,1.04)),cues=['there are','And everyone\'s'])

def door(f):
    A.class_sit(f,'focused',rows=[1,2],skip=[1,2,3,7,8,9])
    f.on('CROW','door','door',-1,c08=True,bend=.12+.15*f.u(.03,.47)+.29*f.u(.59,.93),soft=True,
         look=(-.91+.82*f.u(.05,.6),.35),face_yaw=-.75+.46*f.u(.06,.64),
         shrug=.009*sin(4*pi*f.p),blink=sin(pi*f.u(.33,.38)),
         reach={'l':(-.165,-.515),'r':(.021,-.52)},elbows={'l':(-.03,-.606),'r':(.012,-.606)})
def greeting(f):
    A.class_sit(f,lambda i:dict(emo='happy' if i%3 else 'smile',mouth=.12+.22*sin(f.p*pi*3+i*.12)**2))
    def table(c):
        c.save()
        c.identity_matrix()
        box(c,-40,948,2000,187,'975539',12)
        box(c,-40,924,2000,88,'dc9356',14)
        for x in (356,1564):T.soup(c,x,934,1320,t=f.t)
        T.case(c,960,897,1410,'fit')
        c.restore()
    f.put(2100,table)
def pupils(f):
    def glance(i):
        if i==14:
            z=f.u(.28,.73)
            return dict(emo='smile',look=(.73*z,0),face_yaw=.42*z,reach={'r':(.19,-.42-.086*z)})
        return 'mixed'
    A.class_sit(f,glance,rows=[3,4,5])
def teacher(f):
    f.on('CROW','teacher','idle',1,c08=True,soft=True,look=(-.68+1.36*f.u(.1,.86),.28))
cut('n6',S(back,V(1830,556,973),door,live=dict(door=1),whip=V(1940,561,830)),
    S(room,V(1200,735,2190),greeting,pan=(0,0,1.01)),
    S(room,V(1840,746,762),pupils,pan=(29,0,1.01)),
    S(room,V(1720,736,1180),pupils,pan=(-176,0,.97)),cues=['at the door','there\'s','next to'])
cut('c1',S(back,V(1295,477,718),teacher,live=dict(board='',desks=False,inside='fit')))
MOVES['c08_c1_a1'].bubble_groups=(5,)
BUBBLE_AT['c08_c1']=(1265,402,78)
def hand(lo,hi):
    def classmates(f):
        f.s._room9_shifts={'r4c1':(.46,0),'r4c2':(.29,0)}
        A.class_sit(f,'focused',skip=['NEWGIRL'],rows=[3,4])
    return HAND('NEWGIRL','dy_room9_row+new',up=lambda f:lo+(hi-lo)*f.u(.2,.86),d=-1,locked=True,
                back=classmates)
cut('n7',hand(0,.55),hand(.55,1),cues=['very'])
def faces(f):
    def mood(i):
        if i==12:return dict(emo='sad',arms_front=True,reach={'r':(.193,-.972)},elbows={'r':(.18,-.772)})
        z=f.u(i*.012,.51+i*.012)
        return dict(emo='focused',face_yaw=.58*z,look=(.83*z,-.23),
                    lean=(.28 if i in (0,6) else -.16 if i in (1,7) else 0))
    f.s._room9_shifts={'r2c1':(.34,0),'r1c2':(-.13,0)}
    A.class_sit(f,mood)
    def highlight(c):
        x,y=f.s.rigs['NEWGIRL']['hands']['r']
        halo(c,x,y,90,97,'ffda81',.52)
    f.put(1010,highlight)
@T._plate
def first_snap(c,u,t):
    T._room(c)
    z=T.ease((u-.44)*7)
    for d in (-1,1):
        with T.at(c,960+d*147*z,474+80*z,1,-d*.35*z):
            T.pencil(c,d*320,0,9,64000/9,0,"his" if d<0 else "hers",False,col="bc4239",chewed=False,seam=z>0)
            T._arm(c,d*510,4,182,T.BLUE,T.SK,d)
    if not z:T.rect(c,955,446,10,56,"bc4239")
    if u>.44:T.puff(c,960,473,min(1,(u-.44)*3),164,"efaf63")
cut('n8',S(room,V(1200,675,2390),faces,pan=(186,-73,1.18)),
    ins(lambda f,c:first_snap(c,.69*f.p,f.t),shake=.65),cues=['And then'])

# Let the camera discover the grip before the sound of the row answering.
def breaking(f):
    def snap(i):
        start=.18+(5-i%6)*.105+.09*(i//6)
        return f.u(start,start+.075)
    def grip(i):
        if i>=12:return dict(emo='focused',look=(.48,.31))
        z=snap(i)
        lift=f.u(.02,.17)
        return dict(emo='smile',reach={a:(d*(.055+.119*z),-.48-.074*lift-.118*z) for a,d in zip('lr',(-1,1))},
                    elbows={'l':(-.16,-.44),'r':(.16,-.44)},arms_front=True,look=(0,.44),motion_yaw=0,face_yaw=.08)
    A.class_sit(f,grip,rows=[1,2,3,4])
    def pencils(c,row):
        for i in range(6*row,6*row+6):
            name=P.KIDS[i]
            r=f.s.rigs[name]
            h=r['h']
            z=snap(i)
            for a,d in zip('lr',(-1,1)):
                x,y=r['hands'][a]
                T.pencil(c,x-d*.024*h,y-.025*h*z,9,h*1.59,-d*1.12*z,
                         'his' if d<0 else 'hers',False,col=T.COLS[i%7],chewed=False,seam=z>0)
                palms.grasp(c,name,r,a)
    f.put(1140,lambda c:pencils(c,1))
    f.put(1290,lambda c:pencils(c,0))

def answer(f):
    def mood(i):
        if i==12:
            return dict(emo='smile' if f.p>.46 else 'sad',look=(-.47+.58*f.p,.32),face_roll=.09*f.u(.26,.68))
        return dict(emo='smile',look=(.63,.18))
    A.class_sit(f,mood,rows=[3,4,5],skip=[16,17,18,22,23,24,28,29,30])
    def gifts(c):
        c.save()
        c.identity_matrix()
        # Leave the girl's eyes in the opening between two fans of sleeves.
        for i in range(29):
            d=(-1,1)[i%2]
            j=i//2
            depth=j//5
            x=960+d*(482+107*(j%5)-23*depth+33*sin(i*4))
            rise=f.u(.014*i,.014*i+.39)
            y=468+233*depth+115*cos(3.5*i)+787*(1-rise)
            size=.77+.20*depth+.11*sin(i*2)
            with T.at(c,x,y,size):
                angle=.39+.28*sin(i*4.73)
                T.pencil(c,-82*d*cos(angle),-82*sin(angle),9,2460,d*angle,
                         'hers' if d>0 else 'his',False,
                         col='bc4239' if not i else T.COLS[(i+2)%7],chewed=False)
                T._arm(c,0,0,68,T.BLUE if not i else T.COLS[i%7],
                       T.SK if not i else ('a8714a','7a4a30','ebae85',T.SK)[i%4],d*(.78+.51*cos(i)))
        c.restore()
    f.put(2400,gifts)

def flower(f):
    z=f.u(.05,.48)
    f.on('CROW','teacher','idle',1,c08=True,soft=True,front=True,
         reach={'r':(.134-.082*z,-.47-.236*z)},arms_front=True,look=(.5,.3+.4*z))
    if f.p>.52:
        def detail(c):
            c.save();c.identity_matrix()
            grad(c,-60,-60,2040,1200,'513632','c17a49')
            def inscription(c,x,y,m):
                with T.at(c,x,y,1):
                    c.scale(1,1.4)
                    T.pencil(c,-45,0,3,m,0,'his',False)
                    T.pencil(c,15,0,9,m,0,'hers',False)
                    T._txt(c,'PLEASE',-41.6,1.7,4.8,18.5,'54280e')
                    T._txt(c,'RETURN TO ROOM NINE',10.8,1.7,4.8,69,'54280e')
            T.case(c,960,340,12800+1080*f.u(.52,1),inscription)
            c.restore()
        f.put(2500,detail)

def end(f):
    # The view stays at his real seat. Throw the neighbouring desks out of focus.
    A.class_sit(f,'smile',skip=['BEN'],rows=[3,4,5])
    f.put(1100,lambda c:soften(c,32))
    z=f.u(.18,.73)
    def boy(c):
        import la_acting
        place=la_acting.on_seat(SL,f.s.stage,'r3c3','BEN',-1)
        x,y=dict(A.layout('front'))['r3c3']
        def furniture(front):
            c.save()
            A.furniture(c,x,y,'front','new',front,'r3c3',dict(_shifts={}))
            c.restore()
        furniture(False)
        f.s.rigs['BEN']=M.draw(c,'sofa','BEN',t=f.t,over=dict(emo='smile',motion_yaw=0,face_yaw=0,mouth=0,
            look=(0,0),arms_front=True,reach={'r':(.208+.076*sin(pi*z),-.466-.423*z)},
            elbows={'r':(.205+.044*sin(pi*z),-.453-.26*z)}),**place)
        furniture(True)
    f.put(1110,boy)
cut('n9',S(room,V(573,901,1110),breaking,pan=(910,0,.86)),
    S(room,V(1875,708,587),answer,pan=(0,0,.99)),cues=['half'])
# Hold the row through the first group snap, then let the last snaps carry the offers.
CUTS[-1][2][0]=(None,.86)
cut('n10',S(back,V(1190,516,585),flower,live=dict(board='',desks=False,inside='fit')),
    S(room,V(1347,654,712),end,pan=(0,0,.98)),cues=['you a question'])

# Tracking the front row's hands. Ben and Remy are seated two rows
# behind the action and pass through the side of the frame as extras.
WAIVE = {'HEAD_EDGE': {'c08_n9_a1'}}
# HAND holds the seated background still while the new girl's arm rises.
# The freeze detector only follows Ben and Remy here.
WAIVE['FROZEN'] = {'c08_n7_a2'}
# Reaction close-up. Remy stays at the adjacent desk, deliberately cropped
# at left behind the offers so the girl's face stays clear between the hands.
WAIVE['HEAD_EDGE'].add('c08_n9_a2')
WAIVE['EDGE_CUT'] = {'c08_n9_a2'}
# The solid moving door masks CITY18. Only the opening exposes the resident.
WAIVE['POP']={'c08_n2_a2','c08_n2_a4'}
