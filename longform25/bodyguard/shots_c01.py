"""The seat nobody takes. The same sightline becomes the last shot on the ice."""
from bg_kit import *
from bg_kit import _table
from la_hands import grasp

G=globals()
CAFE='bg_cafe'
NIGHT='bg_mill:night'
INK='352b3c'
Y=1190
X=935
BOY,GIRL=790,1080

def cafe(view,paint,**opts):
    return S(CAFE,V(*view),paint,live=dict(mood='freeze',tables=False,target=(X,795)),**opts)

def fork(c,x,y,h,angle=0):
    with P.at(c,x,y,h/500,angle):
        for color,w in [(INK,10),('d9ecf5',5)]:
            stroke(c,[(0,21),(0,-46)],color,w)
            for i in (-1,0,1):
                stroke(c,[(0,-46),(10*i,-52),(10*i,-71)],color,w-1)

def hush(f):
    # Wash the distant tables back into the window light.
    def light(c):
        rect(c,0,0,2400,1350,'476466',.25)
        halo(c,1020,680,695,575,'ffdf99',.31)
    f.put(1030,light)

def pair(f):
    hush(f)
    act=f.s.shot.action
    k=f.k(Y);m=K.PPM*k
    openbeat=act=='c01_n1_a1'
    sit=act=='c01_n1_a3'
    tip=f.u(.01,.22)-f.u(.25,.65) if sit else 0
    rise=68-12*f.u() if openbeat else 56*(1-f.u(0,.16)) if sit else 0
    wait=act=='c01_n4_a1'
    turn=f.u(.12,.92) if act=='c01_n4_a3' else 0
    guess=f.id=='c01_n5'
    look=1-2*(f.u(.02,.18)-f.u(.32,.53)+f.u(.71,.87)) if wait else 1
    if f.id=='c01_g3':look=1-.8*f.u(.5,.8)
    if guess:look=-1+2*f.u(.22,.36)-1.7*f.u(.64,.76)
    drop=f.u(.29,.69) if f.id=='c01_b1' else 0
    eat=f.u(.55,.84) if f.id=='c01_g3' else 0
    push=f.u(.18,.52) if f.id=='c01_g3' else int(guess)
    delivery=act=='c01_n1_a4'
    slide=f.u(.08,.59) if delivery else 1
    plate=1020-119*slide-81*push
    top=Y-.59*m
    def bench(c):
        with P.at(c,X,1080-8*tip,1,.055*tip):
            box(c,-312,0,625,30,'cf8050',9,5)
            for a in (-264,238):box(c,a,30,24,80,'754438',4,4)
    f.put(1150,bench)

    hasfork=f.id not in ('c01_g3','c01_n5')
    def cutlery(c,r):
        if not hasfork:return
        x,y=r['hands']['l']
        fork(c,x-30*drop,y+(top-y-7)*drop,r['h'],-1.57*drop)
        grasp(c,'BEN',r,'l')
    f.on('BEN',(BOY,Y-16*tip),'sofa',k=k,z=Y,emo='sad' if guess else 'scared' if openbeat or sit else 'surprise',
         mouth=f.face('BEN','BEN').get('mouth',.05),face_yaw=.35*look,look=(.81*look,.67 if eat or delivery else -.65),
         reach={'l':(-.21,-.51 if hasfork else -.30),'r':(.07-.05*eat,-.365-.221*eat)},
         motion_yaw=0,elbows={'r':(.19,-.32-.18*eat)},arms_front=True,after=cutlery)
    straight=f.id in ('c01_g2','c01_b1')
    f.on('GRETA',(GIRL,Y-rise),'sofa',d=1 if straight else -1,k=k,z=Y,emo='neutral',
         mouth=f.face('GRETA','GRETA').get('mouth',0),face_yaw=0 if straight else -.31-.48*turn,look=(0,0) if straight else (-.74,.49-.68*turn),
         reach={'l':((plate+74-GIRL)/598,-.34) if delivery or f.id=='c01_g3' else (-.14,-.26),'r':(.16,-.29)},arms_front=True)
    def lunch(c):
        _table(c,X,top,m)
        if openbeat or sit:return
        if not hasfork:fork(c,655,top-7,500,-1.57)
        oval(c,plate,top+2,85,14,'fffdf2',4)
        oval(c,plate,top,62,8,'d6e7dd',1)
        r=f.s.rigs['BEN']
        a,b=r['hands']['r']
        if not guess:
            T.sandwich(c,plate+(a-plate-13)*eat,top-17+(b-top+4)*eat,m*1.75,half=True)
            if eat:grasp(c,'BEN',r,'r')
        if delivery or f.id=='c01_g3':grasp(c,'GRETA',f.s.rigs['GRETA'],'l')
    f.put(Y+2,lunch)

def boots(f):
    hush(f)
    for d in (-1,1):
        x=1080-305*d
        f.put(1138,lambda c,x=x:A.chair(c,x,1140,298))
        f.on('KID31' if d==1 else 'KID32',(x,1140),'sofa',d=d,emo='surprise',mouth=0,
             lean=-d*.22*f.u(.12,.69),ankles={j:(s*.08-d*.13*f.u(.1,.6),-.0385) for j,s in zip('lr',(-1,1))})
    def bench(c):
        box(c,905,1080,343,30,'cf8050',9,5)
        for a in (925,1200):box(c,a,1110,24,80,'754438',4,4)
    f.put(1139,bench)
    f.on('GRETA',(GIRL,Y),d=-1,emo='neutral',look=(-.56,.82),mouth=0,face_yaw=-.23)
    for x in (316,1825):f.put(1160,lambda c,x=x:_table(c,x,970,245))

line(G,'c01_n1',
     cafe((922,818,869),pair,push=1.15),
     cafe((1080,1105,795),boots,pan=(0,-390,1.21)),
     cafe((920,823,798),pair,shake=.16),
     cafe((957,1010,333),pair,pan=(-64,0,1.07)),
     cues=['school','next','brought'])
line(G,'c01_g1',cafe((950,787,658),pair))

def salad(f):
    if f.s.shot.action.endswith('a1'):pair(f)
    def draw(c):
        T.brock_salad(c,1880,1080,f.T,-1,f.k(1080),root_y=.235,motion_yaw=0,face_yaw=-.15)
        u=f.u(.28,.86) if f.s.shot.action.endswith("a2") else int(f.id=='c01_n3')
        with P.at(c,1943+61*u+16*sin(pi*u),783+87*u*u,1,3*u):
            oval(c,0,0,20,11,'9ccb42',3)
            stroke(c,[(-21,0),(10,0)],'427545',3)
    f.put(1080,draw)

line(G,'c01_n2',cafe((1080,787,794),salad,whip=V(1880,780,661)),
     cafe((1850,747,553),salad,pan=(69,63,1.04)),cues=['brock\'s'])

def kids(f):
    hush(f)
    mode=f.s.shot.action
    whisper=mode=='c01_n3_a3'
    noodle=mode=='c01_n3_a2'
    cover=f.u(.29,.54) if whisper else 0
    m=f.k(Y)*K.PPM
    for i,x in enumerate([445,657,873,1089,1305]):
        who=P.KIDS[30+i]
        down=0 if whisper or noodle else f.u(i*.15,i*.15+.27)
        d=1 if i<2 else -1
        if whisper and i in (1,3):d=2-i
        def pasta(c,r):
            a,b,h=r['head']
            stroke(c,[(a-2+5*sin(j*.68)+j*.45*sin(5*f.t),b+.48*h+j*5) for j in range(22)],'db8e26',8)
            stroke(c,[(a-2+5*sin(j*.68)+j*.45*sin(5*f.t),b+.48*h+j*5) for j in range(22)],'ffe582',4)
        f.put(1170,lambda c,x=x: A.chair(c,x,Y,m))
        args=dict(blink=max(0,1-abs(f.p-(.34+.11*i))/.035)) if noodle else {}      # nobody chews, but everybody blinks
        if i==2 and whisper:
            args=dict(reach={j:(s*(.18+.19*cover),-.4-(.194 if s<0 else .169)*cover) for j,s in zip('lr',(-1,1))},arms_front=True)
        f.on(who,(x,Y),'sofa',d=d,z=Y+(i==2),emo='surprise',mouth=.28,
             look=(0 if noodle else .74*d*(1-down),.94*down),face_yaw=0 if noodle else .44*d*(1-down),
             face_roll=d*.22*down,lean=.14*down,after=pasta if noodle and i==1 else None,**args)
    def front(c):
        _table(c,873,1004,m)
        for x in range(445,1306,215):
            oval(c,x,1004,68,11,'fff1cb',3)
            oval(c,x,1000,47,8,'cb612e',1)
    f.put(1200,front)

def alarm(f):
    def bell(c):
        grad(c,0,0,1240,562,'629b90','cee7bf')
        for j in range(6):rect(c,190*j,0,6,562,'579583',.42)
        off=f.u(.67,.76)
        box(c,340,86,415,332,'a63236',28,9)
        label(c,'FIRE',548,147,70,'fff6dd')
        with P.at(c,550,215,1,.36*off):
            oval(c,0,60,108,108,'6e2931',8)
            oval(c,0,50,98,98,'ac4143' if off else 'ff4934',6)
            oval(c,0,50,23,23,'f5c088',5)
            if not off:halo(c,0,50,154,147,'ffbf43',.56+.34*sin(48*f.p))
            stroke(c,[(121,86),(144,123)],INK,10)
            oval(c,121,86,16,16,'f1b16b',4)
        if not off:
            for d in (-1,1):
                for j in range(3):
                    a=177+17*j+6*sin(f.p*40)
                    stroke(c,[(550+d*a,215),(550+d*(a+12),265),(550+d*a,315)],'ffcd62',7)
        with P.at(c,-80+1290*f.u(.33,.79),280):
            c.push_group()
            oval(c,0,0,131,164,'201c35',0)
            poly(c,[(-128,-10),(119,-22),(180,275),(-190,275)],'201c35',0)
            c.pop_group_to_source();c.paint_with_alpha(.61)
    f.put(1200,bell)

line(G,'c01_n3',cafe((1170,745,1760),salad,pan=(-351,0,.99),push=1.09,parallax='seats'),
     cafe((657,871,515),kids,push=1.08),cafe((839,810,897),kids,pan=(59,0,1.14)),
     cafe((550,269,814),alarm,shake=.26),cues=['because','nobody even','last'])
line(G,'c01_n4',cafe((850,841,802),pair),cafe((1404,291,558),lambda f:None,tilt=-72),cafe((954,789,727),pair,push=1.15),
     cafe((631,833,820),kids,pan=(506,0,.96)),cues=['she doesn\'t','she looks','until'])
line(G,'c01_g2',cafe((1030,814,915),pair))
def question(f):
    pair(f)
    def words(c):
        import ifnlib as I
        from filmkit import core
        n=core._aligned_visible(f.s.shot.line,f.T)[0]
        rig=f.s.rigs.pop('BEN')
        f.s.rigs['BEN_speech']=rig
        x,y,r=rig['head']
        tip=c.user_to_device(x+.97*r,y+.5*r)
        c.save();c.identity_matrix()
        if n:I.bubble(c,f.s.shot.line['text'],n,1490,317,tip,6,*core._bubble_size())
        c.restore()
    f.put(3000,words)
line(G,'c01_b1',cafe((786,876,526),question))
line(G,'c01_g3',cafe((960,862,902),pair,pan=(-58,12,1.03)))

def wallet(f,c):
    wood(c)
    box(c,268,197,1384,707,'703934',64,18)
    box(c,298,226,1324,647,'b96943',48,10)
    for i in range(2):
        with P.at(c,330+138*i,345-83*i,1,-.09+.12*i):
            box(c,0,0,495,284,'b7d590',12,7)
            box(c,18,18,459,248,'dceab9',7,5)
            oval(c,247,142,92,108,'85ae74',4)
            label(c,'$1',247,146,103,'25483a')
            label(c,'1',69,78,58,'25483a')
    box(c,1014,302,530,336,'f5d06b',23,8)
    label(c,'BUS CARD',1279,375,78,'4b3035')
    box(c,1151,439,253,84,'e58143',13,6)
    for i in range(4):box(c,1165+i*59,448,45,38,'e0f4ec',4,3)
    for x in (1196,1356):oval(c,x,529,21,21,INK,3)
    for x in (317,975):
        box(c,x,568,622,284,'914633',28,9)
        for i in range(18):stroke(c,[(x+21+i*33,598),(x+37+i*33,598)],'ffce86',5)

line(G,'c01_n5',cafe((850,814,708),pair),ins(wallet,dlg=False),
     cafe((852,809,823),pair,pan=(96,0,1)),cues=["you've",'so'])

def retreat(c,progress):
    # Same slots and people as B.lanterns. Keep the light ahead of the
    # runner on the left, and derive the stride from distance on the ice.
    pool=tuple(P.TOWN)+tuple(P.KIDS)
    slots=[]
    for i in range(46):
        x=55+950*(i%23+.45*(i//23%2))/23
        y=689+(i//23)*85+6*sin(i*3.3)+19*sin(i%23*.17)
        slots.append((y,x,i))
    for y,x,i in sorted(slots):
        k=B.scale(y)
        m=B.ppm(y)
        who=pool[i*13%len(pool)]
        distance=600*progress
        if x-distance < -m:continue
        speed=abs(M.pose('run',1,-1,who)['travel'])*K.height(who,k)
        u=distance/speed+.183*i
        rig=P.person(c,who,x-distance,y,u,-1,k,'run',
                     reach={'l':(-.235,-.58)},elbows={'l':(-.066,-.45)})
        a,b=rig['hands']['l']
        stroke(c,[(a,b),(a-.10*m,b-.56*m)],'72452c',max(1.4,m*.026))
        B.lantern(c,a-.10*m,b-.56*m,m)
        halo(c,x-distance,y+7,m*.65,m*.17,'ffd65a',.49)

def lake(f):
    fleeing=f.s.shot.action=='c01_n6_a3'
    ice=f.s.shot.action=='c01_n6_a2'
    if fleeing:f.put(42,lambda c:retreat(c,f.u()))
    f.live(lanterns=None if fleeing else dict(count=46,spread=950,x=55,y=769,
                         mode='stand'),
           crack=(((850,804),(990,862),(954,897),(1173,968),(1120,990),(1450,1090)),f.u(.05,.9) if ice else float(fleeing)))
    f.put(1095,lambda c:T.axe_walk(c,1790,1095,f.T,-1,f.k(1095),move='idle',emo='scared'))

def fear(f):
    def wet(c,r):
        x,y,h=r['head']
        for a in (-.54,.14):
            oval(c,x+a*h,y+.163*h,.145*h,.038*h,'cfefff',0,.81)
            oval(c,x+(a+.10)*h,y+.143*h,.033*h,.033*h,'ffffff',0)

    f.on('GRETA',(1790,1095),d=-1,emo='scared',look=(-.79,.16),face_yaw=-.23,after=wet)

line(G,'c01_n6',S(NIGHT,V(1200,675,2380),lake,push=1.09,pan=(0,0,1)),
     S(NIGHT,V(1070,929,831),lake,pan=(155,66,1)),
     S(NIGHT,V(1350,766,2060),lake,pan=(-195,0,1)),
     S(NIGHT,V(1755,711,368),fear,locked=True,transition='out'),
     cues=['very','and every','who'])

# The vertical move runs from boots through the coat to Greta's face.
# The wide scan leaves Brock behind to settle on the pair.
# The sideways whip passes both diners en route to Brock. No edge holds.
WAIVE={'HEAD_EDGE':{'c01_n1_02','c01_n2_01','c01_n3_01'}}
# KID33 sits on the same A.chair at x=1089, floor Y, as the row.
# The checker does not register the cafe's hand-painted chairs behind the plank.
WAIVE['SEAT_MISSING']={'c01_n3_03','c01_n4_04'}
