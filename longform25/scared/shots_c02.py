"""Whitepan's impeccable manners. The last smile costs Milo a little more."""
from sc_kit import *
from filmkit.lib import A as acting
G=globals()
Y='BEN'
def empty(f):pass

def morning(f):
    for i,x in enumerate((616,802,980,1190,1380,1570,1750)):
        d=1 if i<3 else -1
        q=f.u(.03*i,.03*i+.25)
        f.on(P.TOWN[[4,9,2,5,6,11,16][i]],(x,961),'polite',d,
             emo='happy',mouth=.52+.31*q,lean=-d*(.025+.16*q),face_yaw=.58*d,
             reach={'l':(-.22,-.395-.05*q),'r':(.2,-.42-.04*sin(i))})
    q=f.u(.05,.35)
    tremble=q*(.012*sin(97*f.p)+.046*sin(26*f.p))
    for who,x,d in [(Y,990,1),(P.TOWN[14],1290,-1)]:
        h=K.height(who,f.k(1150))
        hand=((1140-x-6*d)/h,(880-1150)/h+tremble+.1*(1-q))
        f.on(who,(x,1150),'idle' if d==1 else 'polite',d,
             emo='happy',mouth=.38+.48*q,lean=.06*d*q,face_yaw=.75*d,
             reach={'r':hand,'l':(-.18,-.35-.035*q)} if d==1 else
                   {'l':hand,'r':(.19,-.39+.025*sin(24*f.p))})
line(G,'c02_n1',S('sc_street',V(1140,784,1410),morning,push=1.36,
    parallax='lamp',transition='in',live=dict(eyes=False,front=False)))

def driver(f):
    shake=sin(62*f.p)*f.u(0,.3)*.015
    f.sit('DRIVER','driver','sit',1,over=dict(emo='smile',fx={'sweat'},lean=.12,
        reach={'l':(.229+shake,-.486),'r':(.34+shake,-.277)}))
def rider(f):
    f.sit(Y,'r1b',over=dict(emo='happy',face_yaw=.25,reach={'r':(.25,-.6)}))
bus='sc_bus+driver'
line(G,'c02_d1',S(bus,V(1110,620,1080),driver,live=dict(go=0)))
line(G,'c02_n2',S('sc_bus',V(1005,693,785),rider),
     S(bus,V(1040,564,820),driver),S(bus,V(1180,706,570),driver,shake=.65,live=dict(humming=1)),
     S('sc_bus',V(1190,714,1490),rider,whip=V(1200,570,954),live=dict(humming=1,mood='scared')),
     cues=["he's fifty",'and his','the whole'])

def school(f):
    q=f.u(.12,.85)
    f.sit(Y,'ben',over=dict(blink=1,emo='neutral',mouth=0,lean=.35+.05*q,face_roll=.43+.11*q))
    f.on('TEACHER',(877,977),'polite',lean=-.12+.18*q,reach={'r':(.29,-.57+.076*q)},
         after=held('tongs',m=1.26,rot=.06*q))
def pitch(f):
    q=.39+.61*f.u(.23,.54)
    x,y=1655,733
    p=acting.touch(M.pose('idle',f.t,-1,'GOALKEEPER'),'GOALKEEPER',x,y,f.k(y),l=B.net_hand('sc_pitch',q))
    f.on('GOALKEEPER',(x,y),'polite',-1,reach=p['reach'],lean=.08,look=(-.8,.1))
    # A tiny side-foot pass, then an absurdly proud celebration.
    backswing=f.u(.02,.115)-f.u(.115,.21)
    tap=f.u(.115,.21)-f.u(.235,.365)
    cheer=f.u(.59,.76)
    f.on(Y,(631,989),emo='happy' if cheer>.5 else 'smile',look=(.87,.4-.35*cheer),
         motion_yaw=.12,face_yaw=.66,lean=-.08*tap,
         ankles={'l':(-.045,-M.SOLE),'r':(.066-.16*backswing+.143*tap,-M.SOLE-.075*backswing-.035*tap)},
         reach={'l':(-.19,-.4-.19*cheer),'r':(.23,-.49-.16*cheer)})
    roll=clamp((f.p-.21)/.79)
    f.live(roll=2.15*roll*(1.10-.10*roll),lift=q,flutter=0,mood='polite')
line(G,'c02_n3',S('sc_class',V(1080,663,1000),school,pan=(68,48,1)),
     S('sc_pitch',V(1140,746,1700),pitch,pan=(25,-27,.94)),cues=['in football'])

def snip(f):
    f.sit(Y,'chair',over=dict(emo='smile',blink=f.u(.15,.4)-f.u(.7,1)))
    f.on('BARBER',(952,1026),'polite',comb=True,reach={'r':(.235,-.79+.04*sin(32*f.p))})
def spin(f):
    a=2*pi*f.u()
    wx,wy=B.cam_of("sc_barber").pt(1.95,1.62,3.3)
    f.put(1200,lambda c:stroke(c,[(wx,0),(wx,wy-98)],"79452f",6))
    move,d,v=B.chair_view(a)
    f.sit(Y,'chair',move,d,wear=dict(view=v),over=dict(emo='surprise',face_yaw=sin(a),motion_yaw=1.3*sin(a)))
    f.live(turn=a,door=1-f.u(.1,.38),seconds='9')
def parking(f):
    reveal=f.g.size=="wide"
    exam=1-f.u(.26,.78) if reveal else f.u(.3,.72)
    def draw(c):
        c.save()
        c.translate(0,141)
        grad(c,0,-160,2400,870,'78cbdd','fff0d2')
        halo(c,1630,377,500,370,'fff7bf',.84)
        for i in range(23):
            x=i*115
            y=530+43*sin(i*7)
            rect(c,x,y,120,198,'d9b6a1')
            for j in range(3):
                rect(c,x+8+j*36,y+16,22,44,'ae8e88')
        for i in range(50):
            x=51*i
            y=630+19*sin(i*4)
            oval(c,x,y,74,62,'407365',2)
            oval(c,x-12,y-18,58,47,'88aa64',0)
        grad(c,0,674,2400,676,'827c89','b1a19d')
        box(c,0,658,2400,28,'fce1bd',2,3)
        for x in range(0,2450,135):
            rect(c,x,672,66,13,'8c6b60')
        for x in range(195,2420,251):
            stroke(c,[(x,703),(x+(x-1280)*.41,991)],'fff5d8',7)
        for x in range(0,2400,357):
            stroke(c,[(x,1050),(x+178,1050)],'fff5d8',11)
        for x,col in ((2197,'aa5548'),(1038,'e6aa44'),(1621,'48877a'),(1910,'eee5d9')):
            OB.car(c,x,821,119,view='front',col=col)
        box(c,1459,508,13,216,'495864',3,2)
        box(c,1412,452,108,108,'276478',11,4)
        label(c,'P',1466,539,90,'ffffff')
        c.restore()
    f.put(785,draw)
    def tools(c,r):
        held('megaphone','l',1.3,d=-1)(c,r)
        x,y=r['hands']['r'][:2]
        for dx in (-9,9):
            box(c,x+dx-8,y-16,16,21,'424055',7,2)
            oval(c,x+dx,y-13,8,7,'80b5c4',4)
    f.on('DENTIST',(1327,977),'polite',-1,k=.46,front=True,reach={'l':(-.17,-.63),'r':(.21,-.54-.042*exam)},after=tools)
    def sill(c):
        box(c,0,1155,2400,195,'e7b27d',3,5)
        box(c,0,1130,2400,52,'fff4da',3,6)
        box(c,263,0,61,1130,'fff4da',2,5)
    f.put(1300,sill)
    f.on(Y,(658,1800),k=2.85,emo="happy" if reveal and exam<.28 else "surprise",mouth=exam if reveal else 1,view="side",look=(1,.28))
line(G,'c02_n4',S('sc_barber',V(1090,607,996),snip,live=dict(hair=lambda f:f.p)),
     S('sc_barber',V(1530,674,1540),spin,shake=.35),
     S('sc_street',V(1104,799,1390),parking,live=dict(front=False,eyes=False)),
     S('sc_street',V(1240,807,2160),parking,"wide",live=dict(front=False,eyes=False),pan=(70,0,1)),
     cues=['nine','the dentist','he says'])
def lunch(f):
    close=f.g.size=='close'
    # Two staggered benches. The front row hides the knees of the back row.
    def crush(c):
        for row,(left,y,step,ppm) in enumerate(((35,733,58,134),(-34,906,62,166))):
            for x in (left+82,left+step*13):
                box(c,x,y,17,ppm*.34,'805039',3,3)
            box(c,left-38,y-10,step*15+20,27,'c58a50',5,4)
            for j in range(15):
                i=row*15+j
                who=P.KIDS[i] if i<24 else P.TOWN[i-24]
                B.pupil(c,i,left+j*step,B.sit_y(who,y,ppm),ppm,
                        'scared' if j%3 else 'polite',f.t,1,'sit',who)
    f.put(937,crush)
    q=f.u(.32,.7) if close else 0
    f.sit(Y,'far3',over=dict(emo='smile' if q<.5 else 'neutral',mouth=(.25+.25*sin(29*f.p))*(1-.88*q),
          look=(-.7*q,.34),reach={'r':(.13,-.48-.09*(1-q)+.02*sin(11*f.p))}),after=held('fry',m=2.25,rot=-.65))
line(G,'c02_n5',S('sc_canteen',V(1199,760,2390),lunch,push=1.07,pan=(103,-54,.99),live=dict(plate='far3',crowd=False)),
     S('sc_canteen',V(1420,642,633),lunch,'close',live=dict(plate='far3',crowd=False)),cues=["you've told"])

def cutaway(f):
    def sleeper(c,t):
        h=1.12*215
        k=h/K.height(Y)
        p=M.pose('sleep',t,1,Y)
        p.update(pj=True)
        p["reach"]["r"]=(.058+.023*p["_breath"],-.37)
        q=dict(x=1220,bed_y=355,H=h,d=1,who=Y,p=p,r0=M.probe(Y,1220,355,p,t,k))
        M.pr_bed(c,q)
        with P.open_collar(True):
            q['r']=M.draw(c,'sleep',Y,seat=(1220,355),scale=k,t=t,p=p,
                          outfit=dict(costume='plain',top='9cc3ef',sleeve='9cc3ef'),
                          wear=dict(pants='9cc3ef',shoes='f8d0aa'))
        M.pr_quilt(c,q,'ec853f')
        P.rocket(c,1168,320,.32)
        for y in (358,368):
            stroke(c,[(q['r']['collar'][0]+20,y),(1315,y)],'ffce78',5)
    f.live(water=0,sleeper=lambda _:sleeper)

def silence(f):
    # Keep the rail, the shutter and her grip on the same walk cycle.
    who='TOWN16'
    h=K.height(who,f.k(987))
    t=f.u(.14,.93)
    def advance(v):
        return h*(M.pose('walk',v,-1,who)['travel']-M.pose('walk',0,-1,who)['travel'])
    # Library walk travel is linear in the gait clock.
    gait=-383*t/advance(1)
    q=t
    def plaque(c):
        box(c,860,517,870,448,'e6c9aa',4,6)
        box(c,879,545,813,25,'75513f',5,4)
        box(c,897,586,395,234,'543e3a',9,6)
        box(c,905,596,379,212,'a2583b',4,4)
        label(c,'SALT MINE',1094,683,56,'ffe3a6')
        label(c,'1827',1094,753,47,'ffe3a6')
        for x in (923,1262):
            for y in (617,786):oval(c,x,y,8,8,'69524b',2)
        X=1290-383*q
        for i in range(8):
            box(c,X+49*i,569,49,263,'53847a',4,4)
        for y in (590,774):box(c,X-3,y,398,37,'83aa89',3,4)
        box(c,X+15,732,25,91,'c19a5b',8,3)
    f.put(953,plaque)
    f.on(who,(1317+.25*h-383*q,987),"walk" if 0<t<1 else "idle",-1,t=gait,emo='scared',look=(-.8,.3),
         reach={'l':(-.25,-211/h)})
line(G,'c02_n6',S('sc_hill','town',empty,push=1.09,pan=(-35,-15,1),live=dict(bus=False,crowd=False)),
     S('sc_lake',V(827,580,1530),empty,pan=(-65,0,1)),
     S('sc_cut',V(1198,412,1450),cutaway,tilt=289,pan=(0,0,.53)),
     S('sc_street',V(1255,700,988),silence,live=dict(front=False,eyes=False)),cues=['next to','they dug','nobody'])
def family(f):
    turning=f.id=='c02_o1'
    q=.53+.47*f.u(.08,.32) if turning else .53*f.u(.77,1)
    f.on(Y,'ben',look=(.8,.04),emo='neutral' if turning else 'surprise',mouth=0 if turning else .35,reach={'r':(.24,-.56)})
    f.on('MOM','sink',d=-1,face_yaw=-.8+1.68*q,motion_yaw=-.35+1.08*q,emo='smile',look=(-.75+1.5*q,.05),reach={'r':(.24,-.43)})
night='sc_street:night'
home='sc_kitchen:night'
def evening(f,c):
    grad(c,0,0,1920,1080,'192440','986080')
    for i in range(46):
        oval(c,40+i*137%1850,27+i*i*37%696,2+i%3,3,'fff4cc',0,.6)
    halo(c,1490,292,364,360,'ffedbf',.32)
    oval(c,1490,292,103,103,'fff3cb')
    for i in (0,1,3,4):
        C.house(c,i*384,1230,409,True,True,i)
    C.tower(c,960,1440,2,'9:00')
line(G,'c02_n7',ins(evening,pan=(0,34,1.08)),
     ins(lambda f,c:T.ins_bell(c,f.p,f.t)),
     S(night,V(850,751,843),empty,whip=V(1930,751,843),live=dict(eyes=False,lights=1,curtains=0,handle=0),parallax='lamp'),
     S(night,V(1880,741,700),empty,shake=.13,live=dict(eyes=False,lights=1,curtains=lambda f:f.u(.39,.89),handle=lambda f:f.u(0,.14))),
     S(home,V(714,665,1190),family,live=dict(water=True)),cues=['a bell','three hundred','click','you asked'])
line(G,'c02_o1',S(home,V(1156,567,744),family,live=dict(water=lambda f:f.p<.25)))
def windless(f,c):
    grad(c,0,0,1920,1080,'172841','8f7390')
    halo(c,790,288,482,460,'e5f8ff',.45)
    oval(c,790,288,148,148,'fff7d5')
    for i in range(6):
        C.house(c,i*336-48,1180+42*sin(i),356,True,i==2,i)
    stroke(c,[(1540,1110),(1540,744),(1500,432),(1440,220)],'273143',91)
    for i in range(13):
        x,y=1490+332*sin(i*2.4),180+203*cos(i*2.4)
        stroke(c,[(1520,604),(x,y)],'273143',23)
        oval(c,x,y,194,131,'789394')
        oval(c,x+6,y+14,194,131,'254656' if i%2 else '305762')
    def cord(x):return 388+168*sin(pi*x/1600)
    stroke(c,[(i*20,cord(i*20)) for i in range(78)],'242338',9)
    for i,x in enumerate((237,574,884,1193)):
        y=cord(x)
        col=['bf8388','f7efda','9fb8ae','e8b675'][i]
        poly(c,[(x-96,cord(x-96)),(x, y+31),(x+96,cord(x+96)),(x+150,y+139),
                (x+94,y+159),(x+94,y+340),(x-94,y+340),(x-94,y+159),(x-150,y+139)],col,6)
        for d in (-87,87):
            box(c,x+d-9,cord(x+d)-26,18,67,'d49d69',5,3)
        for h in (288,306):rect(c,x-91,y+h,182,9,'765577',.46)
    for x in (0,1770):box(c,x,-30,150,1190,'422f44',0,9)
    box(c,0,993,1920,132,'583748',0,8)
line(G,'c02_n8',ins(windless,pan=(0,0,1.025)))
bed='sc_bedroom:dusk'
def brothers(f):

    def slicker(c):
        c.save()
        c.translate(1805,652)
        stroke(c,[(-12,46),(10,-32),(12,46)],'e5ae23',9)
        poly(c,[(-49,51),(-108,169),(-74,193),(-49,146),(-64,259),
                (61,259),(48,139),(70,183),(105,168),(47,51)],'f0c330',5)
        oval(c,0,63,59,42,'ffdb4c',5)
        oval(c,0,66,42,25,'ae711f',3)
        stroke(c,[(0,95),(0,254)],'ae711f',4)
        for y in (124,160,196):oval(c,11,y,5,5,'fff4ab',2)
        c.restore()
    f.put(970,slicker)
    reverse=f.g.size=='shoulder'
    f.on(Y,(1050,1325) if reverse else (1120,1110),k=1.81 if reverse else None,view='back' if reverse else 'front',pj=True,emo='smile',look=(.82,.52),reach={'r':(.19,-.5)})
    pose=dict(coat=False,torch=f.g.size=='wide',string=f.g.size=='wide',emo='smile',look=(-.7,-.6))
    if f.g.size=='wide':f.walk('MILO',1950,1560,1095,**pose)
    else:f.on('MILO',(1560,1095),d=-1,face_roll=.08*f.u(.22,.6),reach={'l':(-.21,-.6)},**pose)
line(G,'c02_n9',S(bed,V(1500,798,1470),brothers,'wide',pan=(-86,0,1)),
     ins(lambda f,c:T.ins_string_tie(c,f.p,f.t)),
     ins(lambda f,c:T.ins_string_floor(c,f.u(),f.t),pan=(0,0,.99)),
     S(bed,V(1377,748,963),brothers,'shoulder'),cues=['every night','the other',"he says"])
line(G,'c02_m1',S(bed,V(1522,782,545),brothers))
def doze(f,c,nod):
    def pose(c,t):
        # The near elbow is planted, so the weight lands on a sleeve.
        box(c,358,156,301,163,'fff0d2',64,5)
        for y in (208,250,292):
            rect(c,364,y,284,11,'b4614f')
        for x,d in ((350,-1),(629,1)):
            stroke(c,[(x,211),(x+86*d,302)],'281c2b',91)
            stroke(c,[(x,211),(x+86*d,302)],'fff0d2',82)
            for i in (.3,.69):
                X=x+86*d*i
                y=211+91*i
                stroke(c,[(X-25,y+24*d),(X+25,y-24*d)],'b4614f',10)
        T._arm(c,407,299,233,287,46,'fff0d2',striped=True)
        T._arm(c,760,353,690,289,41,'fff0d2',striped=True)
        T.cereal(c,480,454,1510,t)
        c.save()
        c.move_to(0,-200);c.line_to(960,-200);c.line_to(960,307);c.line_to(618,307)
        c.curve_to(560,346,400,346,342,307);c.line_to(0,307);c.close_path();c.clip()
        c.translate(485-99*nod,125+78*nod+2*sin(t*3))
        c.rotate(-.13-.62*nod)
        c.scale(.79,.79)
        c.translate(-480,-174)
        c.push_group()
        rig=P.person(c,'MILO',480,923,t,1,3.35,'sit_asleep',coat=False,torch=False,string=False,
                     asleep=nod>.45,blink=min(1,.56+nod),face_yaw=0,motion_yaw=0,no_shadow=True)
        head=c.pop_group()
        hx,hy,r=rig['head']
        c.save()
        c.translate(hx,hy)
        c.scale(r*1.019,r*1.019)
        K._head_path(c,True)
        c.rectangle(-1.6,-1.7,3.2,2.04)
        c.restore()
        c.clip()
        c.set_source(head)
        c.paint()
        for x in (420,531):
            oval(c,x,219,41,15,'693953',0,.21,False)
        c.restore()
        if nod>.91:
            for x,y in [(385,321),(414,331),(448,338),(523,336)]:
                oval(c,x,y,15,9,'d48436',1.5)
                oval(c,x,y,6,4,'fff9dc',0)
            oval(c,454,314,10,6,'fff7da',0)
    T._breakfast(c,.04,f.t,pose=pose)

def breakfast(f,c):
    c.scale(2,2)
    c.save()
    rect(c,-50,-50,145,650,"935747")
    c.translate(73,0)
    doze(f,c,.15*f.u(.08,.43)+.85*f.u(.56,1))
    c.restore()
    P.person(c,Y,197,789,f.t,1,1.64,'idle',face_yaw=.85,look=(.97,.35),
             emo='smile',reach={'r':(.11,-.53+.04*sin(8*f.p))})

def sleepy(f,c):
    c.scale(2,2)
    # Cut into the cheek, then pull back to reveal the string and salt.
    zoom=1+.24*(1-f.u(.28,.85))
    c.translate(960*(1-zoom)*.52,540*(1-zoom)*.42)
    c.scale(zoom,zoom)
    doze(f,c,1)
    # Keep the ring on the salt, below his chin.
    q=f.u(.83,1)
    if q:
        c.save()
        c.translate(480,493)
        c.scale(1,.38)
        salt(c,0,0,18+425*q,q**2,260)
        c.restore()
line(G,'c02_n10',ins(breakfast,pan=(0,0,1.01)),
     ins(sleepy,pan=(0,0,.981)),cues=['milo says'])

# B.sprite draws each blink variant once to a separate Cairo surface at RES.
# QA sees those one-frame builds in sprite coordinates (not the pupils on
# screen). The composited pupils stay on their benches or at the fence.
_school_sprites={'c02_n2_a1','c02_n2_a4','c02_n3_a1','c02_n5_a1','c02_n5_a2'}
WAIVE={
    'FROZEN':{'c02_n10_a2'}, # deliberate sleeping hold in the cereal insert, milk and salt move
    'POP':_school_sprites|{'c02_n3_a2'},
    'SEAT_MISSING':_school_sprites,
    'FEET_OFF_FLOOR':_school_sprites,
    'DEPTH_SCALE':{'c02_n3_a2'}, # keeper compared to the fence-kids' offscreen source size
    'HEAD_EDGE':{'c02_n2_a3'}, # intentional cut-in on wheel and hands only
}
