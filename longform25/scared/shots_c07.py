"""One hand, then a whole hillside. Screen right is always safety."""
from sc_kit import *
from filmkit.lib import A as Acting
from functools import lru_cache
TFOR=lru_cache(maxsize=128)(TFOR)

SQ='sc_square:night+motion'
HI='sc_hill:night+motion'
ST='sc_street:night'
DO='sc_door:night'
PU='sc_pump:night+motion'
PJ=dict(pj=True,hoodie=True)
EMPTY=dict(crowd=False)
HILL=dict(sink=.78,crowd=False,dust=.22)
ROAD=dict(holes=[12],front=False,scroll=1220,eyes=False)
def cut(lid,*shots,cues=()):
    if lid in ('b1','b2','b3','y1','y2','m2'):
        g=shots[0]
        paint=g.paint
        def staged(f):
            paint(f)
            f.put(3000,lambda c:dialogue(f,c,lid))
        g.paint=staged
    line(globals(),'c07_'+lid,*shots,cues=cues)

def dialogue(f,c,lid):
    """Pin fast phrases on the same side, clear of the other speaker."""
    from filmkit import core
    import ifnlib as I
    ln=f.s.shot.line
    r=f.s.rigs.pop(ln['who'])
    f.s.rigs[ln['who']+'_speech']=r
    n=core._aligned_visible(ln,f.T)[0]
    if not n:return
    for words in phrases(f.id,ln['text']):
        if n<=len(words):break
        n-=len(words)
    x,y,radius=r['head']
    d=-1 if lid in ('y1','y2') else 1
    tip=c.user_to_device(x+d*.93*radius,y+.44*radius)
    if lid=='m2':tip=c.user_to_device(x+.26*radius,y+.94*radius)
    bx,by={'b1':(1390,108),'b2':(1280,152),'b3':(1090,185),'y1':(732,238),'y2':(914,270),'m2':(1350,806)}[lid]
    TOP.append(lambda ctx:I.bubble(ctx,' '.join(words),n,bx,by,tip,6,*core._bubble_size()))

def blank(f):pass

def boy(f,x=1200,y=1095,move='idle',d=1,**opts):
    f.on('BEN',(x,y),move,d,**PJ,**opts)

def path(stage,who,x,end,y,width,cy,move='run',lead=0,extra=blank,opts=None,**kw):
    """A single gait drives the camera and the feet."""
    d=1 if end>x else -1
    k=SL.ppm(stage,y)/K.PPM
    length=TFOR(who,end-x,K.height(who,k),d,move)
    def paint(f):
        extra(f)
        f.walk(who,x,end,y,move,speed=length/f.s.length,**(opts or {}))
    g=S(stage,V(x+lead,cy,width),paint,**kw)
    g.follow=lambda u,duration:chase(x,cy,length/duration,d,move,lead,k,who,end)(u,0)
    return g

def switch(f):
    p=f.u(.14,.48)
    def sleeve(c):
        x=897+446*f.u(.58,.92)
        y=588-130*p+248*f.u(.58,.92)
        arm(c,1720,967,x,y,'2879dc',78)
        palm(c,x,y,2.26,skin='BEN')
    f.put(1200,sleeve)
    f.live(running=p)

def flood(f):
    boy(f,1438,1070,emo='surprise',mouth=.42,reach={'r':(.185,-.51)})
    f.on('JUNO',(1250,1090),'flat',listen=True,arms_front=False,arms_back=True)
    f.on('MILO',(1715,1140),emo='scared',look=(1,.3))
    f.live(running=1,water=1 if f.g.live else .06+.94*f.u())

cut('n1',ins(lambda f,c:T.ins_clock(c,f.p,f.t,'3:00'),transition='in'),
    S(PU,V(821,602,925),switch,pan=(-211,0,.91)),
    S(PU,V(1710,842,1340),flood,shake=.54),
    S(PU,V(1475,804,916),flood,live=dict(water=1),push=1.07),
    cues=['you push','but the','in seven'])

def friends(f):
    for who,x,y in [('JUNO',432,1010),('MILO',284,1110)]:
        f.walk(who,x,x+1120,y,'run',listen=who=='JUNO',speed=TFOR(who,1120,K.height(who,f.k(y)),1,'run')/f.s.length,emo='scared')
def trio(f,shout=False):
    if shout and f.s.shot.action!='c07_n3_a3':
        for j in range(3,9):
            x=290+j*164
            y=816+30*sin(j*4)
            f.on(P.TOWN[17 if j==4 else j],(x,y),'flat',1 if j<6 else -1,
                 reach={'l':(-.28,-.64),'r':(.30,-.61)})
    f.on('JUNO',(945,986),emo='focused',listen=True,reach={'l':(-.27,-.48)},d=-1)
    f.on('MILO',(1418,1080),emo='surprise')
    boy(f,1195,1060,emo='scared' if shout else 'sad',reach={'r':(.34,-.59-.13*f.u()) if shout else (.19,-.52)},arms_front=True)
def instruments(c,r,horn):
    x,y=r['hands']['r']
    if horn:
        stroke(c,[(x-43,y),(x+62,y)],'f6aa31',15)
        poly(c,[(x+44,y),(x+94,y-32),(x+94,y+32)],'ffc34b',4)
        box(c,x-12,y+4,57,24,'ffcd4c',10,3)
        rect(c,x-4,y+6,39,13,'623944')
        oval(c,x,y+10,14,14,K.CAST['TEACHER']['skin'],3)
    else:
        stroke(c,[(x-6,y+6),(x+28,y-37)],'f1bf87',8)
        x,y=r['hands']['l']
        box(c,x-5,y,123,78,'d55441',8,4)
        oval(c,x+56,y,62,17,'ffebbc',4)
        for i in range(3):stroke(c,[(x+40*i,y+12),(x+20+40*i,y+70),(x+40+40*i,y+12)],'ffca69',5)
def party(f):
    trio(f)
    p=elapsed(f)
    for j in range(12):
        q=ramp(p,.804+.009*j,.867+.009*j)
        x=290+j*164
        y=816+30*sin(j*4)
        f.on(P.TOWN[17 if j==4 else j],(x,y),'flat' if q>.85 else 'dance',1 if j<6 else -1,t=f.T+.37*j,face_yaw=(1 if j<6 else -1)*(-.53+1.29*q),emo='surprise' if q>.5 else 'happy',lean=.085*(1-q)*sin(f.T*5+j),reach={'l':(-.28,-.48-.16*q),'r':(.3,-.5-.11*q)})
    for i in range(2):
        cue='trumpet' if i else 'drum'
        start,end=next((a,b) for a,b,w in f.s.shot.line['words'] if w.strip('.,').lower()==cue)
        u=ramp(f.T,start,end)
        f.on(['BAKER','TEACHER'][i],(1620+i*204,1065+37*i),d=-1,emo='surprise' if u>.45 else 'happy',
             motion_yaw=0,face_yaw=.66-1.42*u,elbows={'l':(-.174,-.49),'r':(.193,-.472)},reach={'l':(-.17,-.43),'r':(.145,-.782+.228*u) if i else (.116,-.63+.087*u+.036*sin(18*pi*p)*(1-u))},
             after=lambda c,r,i=i:instruments(c,r,i))
    f.live(crowd=False)
cut('n2',path(ST,'BEN',710,1830,1080,1040,837,lead=-118,pan=(0,-68,1.19),extra=friends,opts=dict(**PJ,emo='focused'),live=ROAD,parallax='lamp'),
    S(SQ,V(1240,788,1580),party,whip=V(1460,786,1430)),
    S(SQ,V(1480,782,1400),party,pan=(-277,-65,.59)),cues=['onto','first'])
cut('b1',S(SQ,V(1245,746,1020),lambda f:trio(f,True),live=EMPTY,push=1.07))

def faces(f):
    # Recoil ripples back through the market before the first turns home.
    for j in range(16):
        x=495+184*(j%8)+88*(j//8)
        y=806+108*(j//8)+22*sin(j*7)
        a=.05+.046*(j%8)+.13*(j<8)
        q=f.u(a,a+.23)
        turn=f.u(.6+.03*(j%7),.87+.02*(j%7))
        d=1 if j%4 else -1
        f.on(P.TOWN[{7:30,9:32}.get(j,j+10)],(x,y),'flat',d,emo='scared',lean=.14*sin(pi*q),
             face_yaw=-.74+(d+.74)*turn,look=(-1+(1+d)*turn,0),
             motion_yaw=.16*d*turn,elbows={'l':(-.16,-.45),'r':(.16,-.46)},reach={'l':(-.19,-.42-.19*q),'r':(.21,-.44-.16*q)})
    for i,w in enumerate(['MOM','DRIVER','BARBER','TEACHER']):
        a=.08*i
        q=f.u(a,a+.25)
        turn=f.u(.51+a,.75+a)
        d=1 if i%2 else -1
        f.on(w,(811+i*245,1030+54*(i%2)),'flat',-1,look=(-1+(1+d)*turn,.04),
             face_yaw=-.74+(d+.74)*turn,motion_yaw=.16*d*turn,elbows={'l':(-.16,-.45),'r':(.16,-.46)},
             lean=.10*sin(pi*q)+.08*d*turn,face_roll=.09*d*q,mouth=.46*q,
             reach={'l':(-.21,-.43-.18*q),'r':(.21,-.41-.24*q+.16*turn)})
def rush(f,uphill=False,back=False):
    # Offset lanes so the nearest runners cross the gaps in the far ranks.
    for row in range(3):
        for j in range(11):
            i=row*11+j
            if i in (4,16,22,31):continue
            who=P.TOWN[{3:33,17:34,5:35,6:36,7:37,8:38,13:39}.get(i,i)]
            y=970+row*122+13*sin(i*23)
            d=1 if uphill or j>=5 else -1
            x0=120+j*215+row*72+47*sin(i*31)
            k=f.k(y)
            h=K.height(who,k)
            length=(1720+285*row if uphill else 1100+227*row)
            if uphill:x0-=length*.54
            t=TFOR(who,length,h,d,'run')*f.p
            x=x0+h*M.pose('run',t,d,who)['travel']
            if x<-200 or x>2600 or (back and not 0<x<2400):continue
            toss=not uphill and i in (12,24,28)
            incline=max(946-y,.034*(1200-x)) if back else 0
            f.on(who,(x,y+incline),'run',d,k=k,t=t,emo='scared',mouth=.61,view='back' if back else 'front',
                 **({'hat':None} if toss else {}))
            if toss:
                def hat(c,x=x0,y=y,h=h,d=d,i=i):
                    u=clamp(f.p*1.32)
                    # Fallen caps stay on the ground.
                    with T.at(c,x+d*u*315,y-h-23-206*sin(pi*u)+h*u**3,h/400,d*6*u):
                        col=K.CAST[P.TOWN[i]]['hat_col']
                        oval(c,0,0,59,29,col,4)
                        box(c,-65,-1,143,19,col,8,4)
                f.put(y+1,hat)
def scatter(f):
    if f.s.stage==SQ:
        for j in range(3,9):
            x=290+j*164
            d=1 if j>=6 else -1
            who=P.TOWN[17 if j==4 else j]
            y=816+30*sin(j*4)
            f.walk(who,x,x+d*1750,y,'run',emo='scared')
        trio(f,True)
        rush(f)
        f.live(crowd=False)
        return
    opens={}
    for i,n in enumerate([8,9,1,2]):
        end=A.door_x(n,1220)
        d=-1 if i<2 else 1
        y=965+6*i
        distance=342+61*(i%2)
        q=f.p/(.61+.083*i)
        opens[n]=1-ramp(q,.925,1.04)
        if q<1:
            h=K.height(P.TOWN[i+9],f.k(y))
            t=TFOR(P.TOWN[i+9],distance,h,d,'run')*q
            x=end-d*distance+M.pose('run',t,d,P.TOWN[i+9])['travel']*h
            def enter(c,x=x,y=y,i=i,t=t,d=d,q=q,end=end):
                c.save()
                if q>.73:
                    edge=end+d*(105-194*ramp(q,.78,.96))
                    c.rectangle(edge-2600 if d==1 else edge,0,2600,1350);c.clip()
                P.person(c,P.TOWN[i+9],x,y,t,d,f.k(y),'run',emo='scared')
                c.restore()
            f.put(y,enter)
    f.live(**ROAD,open=opens)
cut('n3',S(SQ,V(1170,736,1200),faces,pan=(65,0,.93),live=EMPTY),
    S(SQ,V(1190,754,852),lambda f:trio(f,True),live=EMPTY),
    S(SQ,V(1200,868,2200),scatter,pan=(0,-53,.84)),S(ST,V(1060,778,2100),scatter,shake=.82),
    S('sc_living:night',V(1005,691,1280),lambda f:f.put(1099,lambda c:P.family_sofa(c,t=f.t,hold=f.p,sofa=False))),
    cues=['they only','so they','they run','they hide'])
cut('n4',S(SQ,V(1200,671,2220),trio,live=dict(swing=lambda f:5*f.p),pan=(0,-35,.9)),
    S(ST,V(1200,668,1620),blank,live=dict(holes=[12],scroll=lambda f:3370*f.u(),eyes=True,mail_eyes=True,curtains=.8,lights=.85),parallax='lamp'),cues=['and now'])
cut('y1',S(SQ,V(1317,652,820),lambda f:f.on('MAYOR',(1440,938),d=-1,dusty=True,emo='angry',reach={'l':(-.36,-.64)}),live=EMPTY))

def hand(f):
    if f.s.stage==SQ:
        q=f.u(.03,.43)
        boy(f,1110,emo='sad' if f.p<.69 else 'focused',face_yaw=.61,face_roll=.13*q,
            look=(.81,.95-.35*q),arms_front=True,lean=.054*q,
            elbows={'r':(.153,-.45)},reach={'r':(.29,-.49-.218*q)})
        return
    boy(f,1220 if f.id.endswith('n5') and f.s.stage==DO else 1110,emo='sad' if f.p<.58 else 'focused',look=(.75,.55),face_yaw=.55,reach={'r':(.23,-.42-.22*f.u(.04,.44))})
cut('n5',S(SQ,V(1145,857,1050),lambda f:f.walk('BEN',1315,1060,1095,speed=.82,stop='idle',emo='sad',**PJ),pan=(-103,0,1)),
    S(SQ,V(1170,764,541),hand,push=1.09),
    path(DO,'BEN',615,1220,1095,1070,844,'walk',lead=120,opts=dict(**PJ,emo='focused'),live=dict(number=11,color='2f8f8a')),
    S(DO,V(1370,748,774),hand,live=dict(number=11,color='2f8f8a')),cues=['but then','so you','and you'])
cut('n6',KNOCK(11,color='2f8f8a',still=True))

def porch(f):
    opening=f.s.shot.action.endswith('n7_a1')
    a=.61*f.u(.34,.64)+.39*f.u(.87,1) if opening else 1
    kneel=f.id.endswith('b2')
    if f.id.endswith('i1') or f.s.shot.action.endswith('n7_a2'):
        f.live(number=11,color='2f8f8a',open=.78,light=.88)
        f.on('IVY',(1490,1105),d=-1,emo='surprise',look=(-1,-.49),spoon=False,reach={'l':(-.14,-.54)})
        return
    boy(f,1240,1095,'kneel' if kneel else 'idle',emo='smile' if kneel else 'sad',look=(.8,.27),reach={'r':(.22,-.43 if kneel else -.54)})
    if opening:
        def reveal(c):
            c.save()
            c.rectangle(1380,548,314*(1-cos(.78*a*pi*.49)),602)
            c.clip()
            P.person(c,'IVY',1490,1105,f.t,-1,f.k(1105),emo='surprise',look=(-1,-.49),spoon=False,reach={'l':(-.14,-.54)})
            c.restore()
        f.put(1105,reveal)
    else:
        f.on('IVY',(1490,1105),d=-1,emo='surprise' if not kneel else 'smile',look=(-1,-.49),spoon=False,reach={'l':(-.14,-.54)})
    f.live(number=11,color='2f8f8a',open=.78*a,light=.88)
cut('n7',S(DO,V(1368,838,844),porch,whip=V(1434,896,363)),S(DO,V(1470,871,416),porch),S(DO,V(1360,867,1060),porch,tilt=6),cues=["it's a","you don't"])
cut('i1',S(DO,V(1438,869,447),porch))
cut('b2',S(DO,V(1360,880,761),porch,push=1.06))

def mug(c,x,y,m,d):
    for i,col in enumerate(('da5239','69ac7d')):
        stroke(c,[(x+26+i*34,y),(x+19+i*57,y-123)],col,15)
        box(c,x+14+i*57,y-136,27,47,'fff2d6',6,3)
    box(c,x-6,y-48,119,119,'f6e6bc',12,6)
    rect(c,x,y-20,108,19,'e47642')
def helper(who,obj,num):
    def paint(f):
        y=1095
        h=K.height(who,f.k(y))
        x=1388-.333*h-{'comb':31,'spoon':34,None:6,mug:52}[obj]
        u=f.p
        if who=='DENTIST' and f.s.shot.action.endswith('a5'):
            f.walk(who,451,x,y,'run',speed=TFOR(who,x-451,h,1,'run')/f.s.length,emo='focused',after=held(mug_at))
        else:
            hit=max(smooth(1-abs(u-a)/.128) for a in P.BEATS)
            f.on(who,(x,y),'knock',knock=u,knock_with=obj,listen=who=='JUNO',spoon=False,asleep=False,
                 emo='focused',face_roll=.14*hit,face_yaw=.58+.33*hit,lean=-.09+.22*hit,
                 elbows={'l':(-.16,-.48),'r':(.13,-.48)},
                 reach={'r':(.14+.193*hit,-.68+.078*hit),'l':(-.185,-.45-.052*hit)})
            for a in P.BEATS:
                if 0<u-a<.13:
                    f.put(1100,lambda c,a=a:T.ring(c,1388,y-.602*h-(48 if obj in ('comb','spoon') else 0),86,(u-a)/.13))
        f.live(number=num)
    return paint
def mug_at(c,x,y,h):
    with T.at(c,x,y,h/1000):mug(c,0,0,1000,1)
def hoot(f):
    hit=max(smooth(1-abs(f.p-a)/.13) for a in P.BEATS)
    f.on('DRIVER',(1244,1090),emo='focused',face_yaw=.75,lean=.14*hit,
         reach={'r':(.17+.16*hit,-.64+.09*hit),'l':(-.22,-.4)})
    f.put(1000,lambda c:target(c,2,843))
    f.live(bus=False,crowd=False)
    for a in P.BEATS:
        if 0<f.p-a<.17:f.put(1100,lambda c,a=a:T.ring(c,1400,843,110,(f.p-a)/.17))
cut('n8',S(DO,V(1210,890,865),helper('IVY','spoon',6),pan=(90,-11,.83)),
    S(DO,V(1254,759,703),helper('JUNO',None,5),spin=-.09,tilt=46,pan=(69,0,.87)),
    S(HI,V(1322,783,1080),hoot,pan=(-75,-35,1.14)),
    S(DO,V(1250,730,566),helper('BARBER','comb',4),spin=.105,pan=(30,40,.73)),
    S(DO,V(815,857,1340),helper('DENTIST',mug,3),pan=(291,0,1.07)),
    S(DO,V(1263,774,540),helper('DENTIST',mug,3),shake=.6),
    cues=['juno','the bus','the barber','and the dentist','he does'])
# Slightly anticipate the last words to make room for the dentist's run.
# 4.25, 2.13, 2.01, 1.85, 1.68, 1.60 at the current line length.
CUTS[-1][2][:]=[(None,p) for p in (.314,.472,.621,.758,.882)]

def stream(f):
    rear=f.s.stage==HI
    if rear:f.live(bus=False,crowd=False,sink=0,lights=1)
    else:f.live(**ROAD,open=1,lights=1)
    rush(f,True,rear)

def collapse(f):
    fall=.16+.45*f.u()
    lights={n:1-ramp(12*fall-i-1,0,.26) for i,n in enumerate(A.HOUSES)}
    f.live(**ROAD,collapse=fall,open=1,lights=lights,dim_hall=True)

cut('n9',S(HI,'town',blank,live=dict(bus=False,crowd=False,lights=lambda f:f.u()),pan=(60,-51,.93)),
    S(ST,V(1080,729,1660),blank,live=dict(**ROAD,open=lambda f:f.u(),lights=1)),
    S(ST,V(1030,867,1660),stream,pan=(457,-54,.96),parallax='lamp'),
    S(HI,V(1160,722,1950),stream,pan=(57,-31,.91)),
    S(ST,V(1200,774,2200),collapse,shake=.52),
    cues=['all over','and this','they just','and behind'])

def step(f):
    y=1160
    h=K.height('MAYOR',f.k(y))
    top=y-M.SOFA_SEAT('MAYOR')*h
    def stone(c):
        import motionqa
        motionqa.seat(c,1225,1815,top,'front step')
        box(c,1240,top,560,y-top,'785d62',6,5)
        box(c,1225,top-10,590,26,'d9b794',4,4)
        for x in (1280,1570,1695):stroke(c,[(x,top+16),(x,y)],'503843',4)
    f.put(1100,stone)
    def paper(c,r):
        a,b=r['hands'].values()
        tremor=sin(9*pi*f.p if f.id.endswith('b3') else 33*pi*f.p)
        T.paper(c,(a[0]+b[0])/2,(a[1]+b[1])/2-28+4*tremor,313,rot=.035+.054*tremor)
    f.on('MAYOR',(1440,y),'sofa',-1,dusty=True,look=(-.7,-.4) if f.id.endswith('y2') and f.p>.48 else (-.3,.7),after=paper,
         **({} if f.id.endswith('y2') else dict(mouth=0)))
    boy(f,1030,1145,emo='sad',look=(.85,.27),reach={'r':(.18+.15*f.u(),-.51)} if f.id.endswith('b3') else {})
    f.live(number=10)
cut('n10',S(DO,V(1310,850,1235),step,tilt=70),ins(lambda f,c:T.ins_paper(c,f.p,f.t)),cues=['with a paper'])
cut('y2',S(DO,V(1304,865,916),step,push=1.04))
cut('b3',S(DO,V(1205,824,858),step))
def pull(f):
    q=f.u(.09,.54)-.76*f.u(.69,1)
    def rope(c,r):
        x,y=r['hands']['r']
        for w,col in [(16,'4b3441'),(11,'e2ad63'),(3,'ffe9b6')]:
            stroke(c,[(1355,280),(x,y-10)],col,w)
            stroke(c,[(x,y+9),(x+12+12*q,y+63),(x-17*q,y+99)],col,w)
        oval(c,x-17*q,y+99,13,11,'cc8046',3)
    f.on('MAYOR',(1200,1095),dusty=True,emo='focused',face_yaw=.71,look=(.76,-.95),
         lean=.15-.43*q,root_y=.095*q,arms_front=True,
         knees={'l':(-.033,-.21),'r':(.19,-.2)},ankles={'l':(-.177,-.04),'r':(.12,-.04)},
         elbows={'l':(-.205,-.415+.12*q),'r':(.13,-.49+.15*q)},
         reach={'r':(.265,-.79+.29*q),'l':(-.184,-.36-.021*q)},after=rope)
    f.live(clock=(3,19))
def bell(f):
    def swing(c):
        box(c,1114,337,172,176,'272638',66,5)
        c.save()
        c.translate(1200,350)
        c.rotate(.39*sin(4*pi*f.p))
        stroke(c,[(0,-9),(0,104)],'e4a148',9)
        oval(c,0,108,13,13,'ffc363',3)
        poly(c,[(-59,97),(-42,75),(-34,25),(-16,7),(16,7),(34,25),(42,75),(59,97)],'ef9c31',4)
        stroke(c,[(-31,72),(-25,31),(-14,21)],'ffe29a',8)
        box(c,-63,90,126,14,'ffbf47',6,3)
        c.restore()
        T.clock(c,1200,223,95,'3:19')
    f.put(750,swing)
cut('n11',path(ST,'MAYOR',605,1790,1095,1110,850,opts=dict(dusty=True,emo='focused'),parallax='lamp',live=dict(**{**ROAD,'scroll':3030},open=1)),
    S(SQ,V(1250,812,1090),pull,shake=.51,tilt=27),S(SQ,V(1200,310,808),bell,live=dict(clock=(3,19)),pan=(0,-8,1.07)),
    cues=['the nine','nineteen'])

def banks(f,shout=False):
    for i in range(12):
        d=1 if i<6 else -1
        x=84+199*(i%3)+63*((i//3)%2)
        y=973+139*((i//3)%2)+18*sin(i*7)
        f.on(P.TOWN[[12,7,14,0,16,2,3,25,29,5,34,38][i]],(x if d>0 else 2310-x,y),d=d,view='back' if shout else 'front',emo='scared' if i%3 else 'sad',
             mouth=(.86 if shout else .18)+.14*sin(f.p*12+i),face_yaw=d*(.21+.51*sin(i+elapsed(f)*17)),face_roll=.11*sin(19*elapsed(f)+i),lean=.05*sin(i*5),reach={'l':(-.26,-.52-.05*sin(i)),'r':(.25,-.55+.04*cos(i))},motion_yaw=0,
             elbows={'l':(-.154,-.444),'r':(.152,-.453)})
def counting(f):
    banks(f)
    sweep=sin(18*elapsed(f))
    f.live(sink=.57,dust=.12,crowd=False)
    if f.s.shot.action.endswith('n12_a1'):
        scan=f.u(.1,.86)
        for i,(who,x,y) in enumerate([('MOM',1020,1080),('JUNO',1284,1060),('MILO',1490,1110)]):
            a=.16+.25*i
            up=f.u(a,a+.14)-f.u(a+.23,a+.37)
            f.on(who,(x,y),d=-1,listen=who=='JUNO',torch=False,emo='sad',
                 motion_yaw=0,face_yaw=-.4-.39*up,look=(-1,-.18),
                 arms_front=who!='JUNO',arms_back=who=='JUNO',
                 elbows={'l':(-.16,-.44),'r':(.19+.065*up,-.43-.25*up)},reach={'r':(.24,-.4-.49*up),'l':(-.19,-.47)})
        f.on('TEACHER',(800,1120),emo='focused',face_yaw=.51+.42*scan,
             look=(1,-.4+.6*scan),lean=.12*scan,
             reach={'r':(.28+.085*scan,-.72+.14*scan),'l':(-.16,-.48)})
        return
    f.on('MOM',(1020,1080),emo='sad',face_yaw=.59*sweep,reach={'r':(.26,-.49)})
    f.on('JUNO',(1284,1060),d=-1,face_yaw=-.65*sweep,listen=True,emo='sad',reach={'l':(-.27,-.5)})
    f.on('MILO',(1490,1110),emo='sad',d=-1)
    f.on('TEACHER',(800,1120),emo='focused',face_yaw=.55+.25*sweep,reach={'r':(.29,-.59-.08*sin(f.p*4*pi))})
def dogs(f):
    counting(f)
    for i in range(11):
        x=284+i*181+17*sin(4*i);y=1151+52*sin(4*i)
        def dog(c,x=x,y=y,i=i):
            with T.at(c,x,y,.62+.15*sin(i*5)):
                C.shadow(c,0,155,122)
                stroke(c,[(66,108),(109,81),(125+18*sin(f.p*12+i),43)],'d19155',24)
                P.dog(c,0,0,1,f.p)
                for a in (-1,1):oval(c,a*43,141,24,16,'f9d499',3)
        f.put(1240+y*.01,dog)
def string(f):
    def legs(c):
        for d in (-1,1):
            x=1360+d*(139+6*sin(4*f.p))
            c.save();c.translate(x,0);c.scale(d,1)
            poly(c,[(24,536),(154,536),(128,1102),(-7,1102),(5,916),(-3,866)],'433952' if d<0 else '51404a',5)
            stroke(c,[(45,560),(27,855),(59,883),(28,880),(20,1090)],'817082',5)
            box(c,-14,1063,149,58,'685764',6,5)
            c.restore()
    f.put(1270,legs)
    q=1 if f.id.endswith('m1') else f.u(.54,.96)
    f.on('MILO',(1360,1095),d=-1,emo='sad',look=(.85-1.53*q,.81-1.04*q),
         motion_yaw=0,face_yaw=.58-1.09*q,face_roll=.115*(1-q),elbows={'r':(.164,-.435)},
         reach={'l':(-.21,-.46),'r':(.235,-.6+.089*q)},
         after=held('half_string','r',m=1.3,t=f.t),string=False)
    f.live(**HILL)
cut('n12',S(HI,V(1110,765,1930),counting,pan=(92,70,1.04)),
    S(HI,V(1190,896,2280),dogs,tilt=24,pan=(0,0,.89)),S(HI,V(1390,887,486),string),cues=['nine hundred','and then'])
cut('m1',S(HI,V(1320,849,497),string))

def bench(c):
    for x in (1545,1910):
        box(c,x,950,29,125,'473b49',5,4)
        box(c,x-10,1063,49,15,'aa8564',5,3)
    for j in range(3):
        box(c,1490,933+j*22,506,24,'ad644a',6,4)
        rect(c,1500,937+j*22,485,4,'fac18e')
        for x in (1558,1924):oval(c,x,945+j*22,4,4,'553948',1)

def tired(f):
    f.put(1010,bench)
    closing=f.s.shot.action.endswith('a2')
    q=(.24+.35*f.u(.02,.44)-.14*f.u(.44,.59)+.55*f.u(.61,.84)) if closing else 0
    dip=sin(pi*f.u(.04,.62)) if closing else 0
    boy(f,1700,1100,'sofa',-1,emo='neutral' if q else 'sad',blink=q,face_roll=-.14*q-.1*dip,mouth=.08*(1-q),look=(-.4,.7),
        **(dict(lean=-.08-.16*dip-.08*q) if closing else {}))
    f.live(clock=(3,19))
def quake(f):
    f.put(1010,bench)
    boy(f,1700,1100,'sit_asleep',-1)
    f.put(1099,lambda c:C.echoes(c,1660,1120,.3*f.p))
    f.live(clock=(3,19))
def feet(f):
    f.put(1010,bench)
    boy(f,1700,1100,'stand_up',-1,asleep=True,t=Acting.Rise.UP*f.u(.06,.85))
    f.live(clock=(3,19))
cut('n13',S(SQ,V(1790,893,1170),tired),S(SQ,V(1680,823,587),tired,push=1.07),
    S(SQ,V(1410,906,1560),quake,shake=.6),S(SQ,V(1670,1030,483),feet,tilt=-45),
    cues=['but you','and under','so your'])

# One sleepwalk. Time and scenery carry over from the foot detail to the high wide.
def elapsed(f):
    ln=f.s.shot.line
    return clamp((f.T-ln['t0'])/(ln['t1']-ln['t0']))
def alone(f):
    p=elapsed(f)
    y=1100
    t=TFOR('BEN',515,K.height('BEN',f.k(y)),-1)*p
    x=1700+M.pose('walk',t,-1,'BEN')['travel']*K.height('BEN',f.k(y))
    f.put(y-2,lambda c:C.shadow(c,x,y,158))
    if p<.81:f.put(1010,lambda c:fading_bench(c,p))
    boy(f,x,y,'walk',-1,t=t,asleep=True,view='side',emo='smile')
    f.live(t=f.T,clock=(3,19),sink=ramp(p,.44,.99),dust=.24*ramp(p,.82,1))
def fading_bench(c,p):
    c.save();c.rectangle(0,0,2400,1053);c.clip();c.translate(0,510*ramp(p,.69,.81));bench(c);c.restore()
cut('n14',S(SQ,V(1612,875,935),alone,pan=(-152,-23,.79)),
    S(SQ,V(1460,852,1030),alone,pan=(-120,12,1030/1190-.12)),
    S(SQ,V(1340,864,1190),alone,pan=(-140,-188,.38)),cues=['you walk','into the'])

def cryout(f):
    banks(f,True)
    for j in range(8):
        f.on(P.TOWN[[11,18,6,20,21,15,23,24][j]],(681+155*j,959+13*sin(j*5)),d=-1,view='back',lean=.07*sin(9*f.p+j),emo='scared',mouth=.87+.13*sin(18*f.p+j),
             motion_yaw=0,elbows={'l':(-.16,-.45),'r':(.16,-.46)},reach={'l':(-.25,-.65),'r':(.15,-.6)})
    f.live(sink=.86,dust=.32,crowd=False)
    for i,w in enumerate(['MOM','JUNO','MILO','DRIVER']):
        f.on(w,(810+i*261,1050+42*(i%2)),'flat',-1,view='back',listen=w=='JUNO',lean=.09*sin(9*f.p+i),emo='scared',mouth=0 if w=='MILO' else .85+.15*sin(6*pi*f.p+i),look=(-1,.16),torch=False,
             reach={'l':(-.26,-.67),'r':(.115,-.63)})
def realize(f):
    q=f.u(.25,.79)
    f.on('MILO',(1280,1095),d=-1,emo='surprise' if q<.5 else 'focused',look=(-.86+1.61*q,.09+.6*q),mouth=0,face_yaw=-.6+q,torch=False,reach={'l':(-.18,-.5)})
    f.live(**HILL)
cut('n15',S(HI,V(1220,767,1524),cryout,pan=(-87,0,1)),
    S(HI,V(1260,866,380),realize,push=1.07),cues=['milo'])
def rock(c,x,bottom,k):
    # Shared flat contact face for the road and rail.
    with T.at(c,x,bottom,k):
        poly(c,[(-52,-38),(-32,-86),(14,-91),(53,-53),(34,0),(-29,0)],'867975',5)
        poly(c,[(-48,-39),(-29,-82),(13,-86),(6,-55)],'cbbcaf',0)
        stroke(c,[(6,-54),(31,-10)],'5a5057',4)
        stroke(c,[(-17,-8),(24,-8)],'b99c83',5)

def pickup(f,c):
    grad(c,0,0,1920,1080,'594f62','a08789')
    for i in range(67):
        oval(c,i*567%1920,i*351%1080,8+i%9,4,'e7c1a0',0,.24)
    stroke(c,[(0,507),(1920,214)],'f9cb71',65)
    p=f.u(0,.54);q=f.u(.57,1)
    halo(c,922,839,293,71,'30283b',.68)
    arm(c,1880,-122,1291-187*p,81+651*p-410*q,'efbd31',271)
    palm(c,1291-187*p,81+651*p-410*q,7)
    oval(c,924,838,119,12,'342835',0,.79*(1-q))
    rock(c,924,838-410*q,2.03)
def first(f,c):
    after=after_line(f)[0]                 # seconds since the first of the three knocks
    if after<-.62:
        grad(c,0,0,1920,1080,'40344a','f8b747')
        for y in (147,951):box(c,-80,y,2200,86,'423443',15,6)
        halo(c,1230,495,760,680,'ffdf95',.8)
        k=720/K.height('MILO',1)
        P.person(c,'MILO',911,2210,f.t,1,k*2.9,
                 torch=False,emo='cry',mouth=0,face_yaw=.38,look=(.66,.45-f.u(.08,.38)*.52))
    else:T.ins_stone_bus(c,max(0,min(1,.30+after*.30/.35)),f.t)
cut('n16',ins(pickup),ins(first,still=True),cues=['and he'])

# The six names come faster than the registry's minimum cut length.
# Switch the live portrait itself at each word, always striking on screen right.
TOOLS=['JUNO','MOM','DRIVER','BARBER','TEACHER','MAYOR']
def striker(kind):
    def draw(c,x,y,h):
        with T.at(c,x,y,h/440):
            if kind==3:
                for d in (-1,1):
                    oval(c,-9,14*d,15,12,'db5450',4)
                    oval(c,-9,14*d,7,5,'452b41',1)
                    poly(c,[(0,10*d),(32,-7*d),(105,-18*d),(39,4*d)],'e4edec',3)
                oval(c,33,0,5,5,'977758',2)
            elif kind==5:
                stroke(c,[(-20,9),(110,-30)],'502e33',17)
                stroke(c,[(-20,9),(110,-30)],'bf783e',10)
                oval(c,110,-30,20,23,'d49c4b',4)
                rect(c,104,-50,9,39,'ffe195')
            else:
                T.stone(c,11,7,445)
    return draw
def metal(c,x,y,col):
    box(c,x,y-505,585,1550-y,col,39,8)
    box(c,x-8,1003,590,40,'413844',8,4)
    for r,shade in ((104,'262439'),(59,'797580'),(29,'dfd7bb')):oval(c,x+263,996,r,r,shade,4)
    box(c,x+29,y-475,462,229,'284557',21,7)
    poly(c,[(x+56,y-442),(x+197,y-442),(x+97,y-279),(x+56,y-279)],'7a9da6',0,.53)
    box(c,x+33,y-203,125,32,'46333b',12,4)
    rect(c,x+14,y+66,502,19,'ffdb96')
    for i in range(7):oval(c,x+30+64*i,y+116,5,5,'5c4640',2)

def target(c,i,y):
    if i==0:
        metal(c,1400,y+92,'bc4e43')
        stroke(c,[(1620,y-242),(1620,y+160)],'723d46',5)
    elif i==2:
        box(c,1400,200,960,836,'eda62c',23,7)
        for j in range(4):box(c,1413+229*j,345,214,298,'354456',13,9)
        for a in (659,919):box(c,1400,a,975,29,'493846',4,5)
        for j in range(12):oval(c,1417+j*66,899,5,5,'a25e33',1)
    elif i==3:
        box(c,1400,573,76,517,'fdf1d2',16,6)
        for j in range(7):
            a=636+j*62
            poly(c,[(1403,a),(1473,a-37),(1473,a-9),(1403,a+28)],'cb4340',0)
        for a in (577,1051):box(c,1387,a,102,36,'675359',8,4)
        oval(c,1438,551,43,37,'ffda84',5)
    elif i==4:T.sign(c,1505,y+171,345,text='STOP')
    elif i==5:
        for a in (1428,1703):box(c,a,y,39,1090-y,'715048',7,5)
        box(c,1400,y-19,891,45,'ac6850',7,5)
        rect(c,1405,y-13,874,8,'ffdba3')
        for j in range(4):oval(c,1445+j*275,y+7,6,6,'674343',1)

def answer(f,override=None,phase=None):
    words=f.s.shot.line['words']
    marks=[next(a for a,b,w in words if w.strip('.,').upper()==name) for name in TOOLS]+[next(a for a,b,w in words if w=='On')]
    i=max([0]+[j for j,a in enumerate(marks[:-1]) if a<=f.T])
    if override is not None:i=override
    who=TOOLS[i]
    q=phase if phase is not None else clamp((f.T-marks[i])/(marks[i+1]-marks[i]))
    swing=ramp(q,.23,.59)-.64*ramp(q,.63,1)
    # Strike inside the spoken noun and hold through the pause.
    if i==3:
        end=next(b for a,b,w in words if a==marks[i])
        q=clamp((f.T-marks[i])/(end-marks[i]))
        swing=ramp(q,.05,.68)-.45*ramp((f.T-end)/(marks[i+1]-end),.45,1)
    y=1090;h=K.height(who,f.k(y))
    span=(26,0,26,105,26,130)[i]*h/440
    x=1400-.333*h-span
    hit=y-.602*h-(30 if i==5 else 15 if i==3 else 0)*h/440
    f.put(1000,lambda c:target(c,i,hit))
    if i==1:
        f.on(who,(1200,1090),emo='focused',arms_front=True,after=held('pot','l',m=1.55),
             look=(.2,.9),motion_yaw=0,reach={'l':(-.16,-.49),'r':(.04,-.74+.17*swing)})
        hit=1090-.55*h
    else:
        f.on(who,(x,y),dusty=i==5,emo='focused',listen=True,arms_front=True,
             motion_yaw=.64,face_yaw=.74,lean=.09*swing,look=(.86,.44),
             reach={'l':(-.18,-.46),'r':(.157+.176*swing,-.69+.088*swing)},after=held(striker(i)))
    if .59<q<1:f.put(1100,lambda c:T.ring(c,1215 if i==1 else 1400,hit,120,ramp(q,.59,1)))
    f.live(**HILL)
# Keep the named foreground cast out of the ranks behind them.
_hill_cast=([P.TOWN[j] for j in (0,3,8,24,15,18,20,27,26,32,37,31)]
            +[P.KIDS[j] for j in (2,4,6,5,8,11,12,17,16,19,21,22)])

@lru_cache(maxsize=40)
def _hill_back(who,res):
    # The sprite and its anchor are in body heights, regardless of resolution.
    pic=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(.62*res),int(1.2*res))
    pic.set_device_scale(res,res)
    c=cairo.Context(pic)
    c.translate(.35,.15)
    # Crop the extended right sleeve at its root for the moving arm.
    c.rectangle(-.35,-.15,.62,.45)
    c.rectangle(-.35,.30,.50,.75)
    c.clip()
    P.person(c,who,0,1,k=1/K.height(who,1),view='back',motion_yaw=0,
             reach={'r':(.405,-.62),'l':(-.165,-.47)},elbows={'r':(.26,-.62)})
    return pic

def _hill_strike(c,who,i,beat):
    spec=K.CAST[who]
    lift=1-beat
    ex=239+12*sin(i)
    ey=424-110*lift+17*cos(i)
    x=ex+61-48*lift
    y=ey-67-93*lift
    path=[(113,376),(ex,ey),(x,y)]
    stroke(c,path,'332434',78)
    stroke(c,path,spec['top'],69)
    if i%3:
        rock(c,x+23,y+47,1.16)
    else:
        dx=33+97*beat
        dy=-166+117*beat
        stroke(c,[(x,y),(x+dx,y+dy)],'362837',30)
        stroke(c,[(x,y),(x+dx,y+dy)],'efe5cd',18)
        with T.at(c,x+dx,y+dy,1):
            c.rotate(.21+beat)
            oval(c,0,0,38,56,'c8c5c8',6)
            oval(c,-6,-9,19,32,'fff4d5',0)
    oval(c,x,y,37,37,spec['skin'],5)

def hillside(f):
    f.live(**HILL,bus=False)
    # One clock for every rank. Leave time for the echoes after "you".
    t=f.p if f.s.shot.action.endswith('a5') else f.p-1
    hits=(.16,.31,.46)
    beat=max(smooth(1-abs(t-a)/.073) for a in hits)
    if t<0:beat=max(smooth(1-abs(f.p-a)/.116) for a in (.23,.45,.67))
    def overlook(c):
        for a in hits:
            u=(t-a)/.54
            if 0<u<1:
                c.save();c.rectangle(0,0,2400,840);c.clip()
                c.push_group()
                for w,col in [(46,'ea8634'),(21,'ffce62'),(9,'fffde0')]:
                    C.stroke(c,1200,927,1640*u,845*u,col,w)
                c.pop_group_to_source();c.paint_with_alpha(1-ramp(u,.76,1));c.restore()
        # A shallow arc follows the fence. Tint each completed rank as a unit.
        for row,(count,top,h) in enumerate(((31,851,121),(25,884,151),(20,926,189),(16,976,237))):
            step=2400/count
            c.save()
            c.rectangle(0,780,2400,510);c.clip()
            c.push_group()
            for j in range(count):
                i=row*37+j
                x=(j+.31+.37*(row%2)+.06*sin(17*i))*step
                y=top-36*(x/2400)**2+h*(.063*cos(7*i)+.026*beat)
                who=_hill_cast[2*(((5 if row%2 else 7)*j+3*row)%12)+row//2]
                size=180 if row<2 else 320
                pic=_hill_back(who,size)
                with T.at(c,x,y,h*(1+.045*sin(i*11))):
                    c.set_source_surface(pic,-.35,-.15)
                    c.paint()
                    c.scale(.001,.001)
                    _hill_strike(c,who,i,beat)
            c.set_operator(cairo.OPERATOR_ATOP)
            c.set_source_rgba(.10,.065,.17,.34-.085*row)
            c.paint()
            c.pop_group_to_source()
            c.set_operator(cairo.OPERATOR_OVER)
            c.paint();c.restore()
        # Near safety rail. Stone bottoms meet the top of the rail on impact.
        rail=1152
        for x in range(176,2400,400):box(c,x,rail,30,238,'713e39',4,3)
        box(c,0,rail,2400,47,'984e3b',6,5)
        rect(c,0,rail+3,2400,10,'ffc17e')
        front=[P.TOWN[5],'DAD',P.TOWN[7],'DRIVER','MOM','JUNO','BARBER',
               'TEACHER',P.TOWN[9],'BAKER',P.TOWN[2],P.TOWN[11]]
        left,_,right,_=c.clip_extents()
        for j,who in enumerate(front):
            x=74+200*j
            if x+165<left or x-128>right:continue
            h=363+22*sin(9*j)
            y=rail-43+.60*h
            r=P.person(c,who,x,y,f.T,k=h/K.height(who,1),view='back',listen=who=='JUNO',
                       motion_yaw=0,comb=False,reach={'r':(.254,-.827+.227*beat),'l':(-.171,-.49)})
            a,b=r['hands']['r']
            if beat>.6:halo(c,a,rail,59,25,'ffdc65',beat*.84)
            rock(c,a+8,b+43,.58)
            oval(c,a,b,13,13,K.CAST[who]['skin'],2)
            if beat>.6:
                for d in (-1,1):
                    stroke(c,[(a+d*34,rail-9),(a+d*49,rail-23)],'fff2bd',4)
    f.put(1200,overlook)
def road_hit(f,c):
    # The same stone in the yellow cuff, with the road stripe behind it.
    grad(c,430,430,1650,920,'4a4459','987e7a')
    for j in range(98):
        oval(c,549+1379*j%1410,483+307*j%841,3+j%5,2,'ebceaa',0,.23)
    stroke(c,[(486,820),(1937,571)],'f2c179',48)
    drop=f.u(.666,.803)-.78*f.u(.831,.956)
    y=806+244*drop
    halo(c,1270,1055,205,32,'291e39',.45+.44*drop)
    oval(c,1270,1051,73,8,'342835',0,.8*drop)
    if f.p>.8:
        with T.at(c,1270,1051,1):
            c.scale(1,.33)
            T.ring(c,0,0,398,f.u(.80,.97))
    arm(c,841,418,1210,y-160,'efbd31',184)
    stroke(c,[(1090,y-149),(1183,y-233)],'ffdf75',18)
    rock(c,1270,y,1.68)
    palm(c,1218,y-148,4.91,skin='MILO')

def objects(f):
    i=0 if f.word('car')<0 else 1 if f.word('road')<0 else 2
    u=clamp((3*f.p)-i)
    who,obj=[('MOM','pot'),('JUNO','stone'),('MILO','stone')][i]
    if i==1:
        answer(f,0,u)
        return
    if i==2:
        f.put(1280,lambda c:road_hit(f,c))
    elif i==0:
        f.on(who,(1200,1120),emo='focused',look=(.4,.9),arms_front=True,after=held('pot','l',m=1.35),motion_yaw=0,elbows={'l':(-.185,-.477),'r':(.209,-.481)},
             reach={'l':(-.16,-.45),'r':(.078,-.654+.139*sin(pi*u)**4)})
    f.live(**HILL)
cut('n17',S(HI,V(1230,774,865),answer),S(HI,V(1230,774,865),answer),
    S(HI,V(1260,889,1080),objects),S(HI,V(1200,1042,1240),hillside,pan=(0,-151,.54)),
    S(HI,V(1200,691,2300),hillside,tilt=-55,pan=(0,0,1.14)),cues=['driver','on pots','nine hundred','and now'])

def wake(f):
    p=elapsed(f)
    turn=ramp(p,.46,.56)
    yaw=-.12-.86*ramp(p,.09,.24)+1.85*turn
    q=ramp(p,.004,.046)
    boy(f,1190,1100,d=-1 if turn<.5 else 1,blink=1-q,emo='surprise' if p<.82 else 'focused',
        motion_yaw=.79*yaw,face_yaw=yaw,face_roll=.14*sin(pi*turn),look=(-.95+1.9*ramp(p,.39,.43),.09),
        reach={'l':(-.22,-.42-.13*q+.13*turn),'r':(.213,-.42-.13*turn)},mouth=.34*q*(1-ramp(p,.72,.86)))
    f.live(sink=1,dust=.52+.48*ramp(p,.06,.28),clock=(3,19),t=f.T)
    def across(c):
        for i in range(2):
            a=f.word('three',i)/(f.s.shot.line['t1']-f.s.shot.line['t0'])
            if 0<a<.14:C.echoes(c,2530,914,a*8.4)
    f.put(1089,across)
cut('n18',S(SQ,V(1180,748,548),wake),S(SQ,V(1210,767,1770),wake,pan=(-151,30,.98)),
    S(SQ,V(1280,847,1210),wake,push=1.06),S(SQ,V(1260,785,736),wake,pan=(72,0,.98)),
    S(SQ,V(1250,744,532),wake,push=1.08),cues=["there's dust","there's only","all your","this time"])

def reach(f):
    f.live(**HILL)
    f.on('MILO',(1394,1100),d=-1,emo='cry',torch=False,motion_yaw=-.08,face_yaw=-.6,look=(-1,-.26),arms_front=True,
         reach={'l':(-.35,-.58-.06*f.u()),'r':(.18,-.43-.045*f.u())})
    f.put(1095,lambda c:T.wall(c,330,1150,891,742,1-f.u(),f.t))
    h=K.height('BEN',f.k(1100))
    t=TFOR('BEN',700,h,1,'run')*f.p
    x=535+M.pose('run',t,1,'BEN')['travel']*h
    boy(f,x,1100,'run',t=t,emo='surprise',look=(.83,.48),lean=.22)
    f.put(1110,lambda c:T.wall(c,290,1170,762,685,1-f.u(),f.t))
def embrace(f):
    f.live(**HILL)
    def back(c):
        for i in range(14):
            x=i*126+525;y=810+65*sin(i*7)
            halo(c,x,y+180,119,280,('ba6d49','675069','c49b52')[i%3],.94)
            halo(c,x,y,91,96,'ffd0a0',.96)
            halo(c,x,y-35,110,87,'543347',.87)
        halo(c,1360,785,500,427,'ffc26c',.5)
    f.put(1080,back)
    def draw(c):
        hold=1 if f.id.endswith('m2') else f.u(.32,.87)
        a,b=P.hug(c,1340,1100,f.t,k=f.k(1100),hold=hold,approach=1 if hold else f.u(0,.32))
        f.s.rigs.update(BEN=a,MILO=b)
    f.put(1100,draw)
def chase_out(close):
    # The first tracking shot crosses the disc. The second follows his
    # shoulders along the uphill path through the whiteout.
    y=1090
    x0=475 if close else 565
    end=1960 if close else 1850
    k=C.scale(y)
    h=K.height('BEN',k)
    length=TFOR('BEN',end-x0,h,1,'run')
    def at(p):
        return x0+h*M.pose('run',length*p,1,'BEN')['travel']
    def paint(f):
        x=at(f.p)
        f.live(sink=1,dust=.67+.3*elapsed(f),t=f.T)
        def edge(c):
            e=x-147
            # The safe strip narrows behind his heels.
            poly(c,[(0,979),(2400,953),(2400,1185),(0,1155)],'816671',4)
            for j in range(11):
                a=j*234
                stroke(c,[(a,978),(a-21,1044),(a+14,1088),(a+3,1159)],'5b4359',4)
            if not close:
                gap=[(1115,977),(1255,969),(1244,1021),(1306,1085),(1290,1192),(1102,1175),(1129,1093),(1098,1030)]
                poly(c,gap,'302438',5)
                poly(c,[*gap[1:5],(1247,1189),(1261,1097),(1210,1034)],'aa8376',3)
                stroke(c,gap[1:5],'fff4de',7)
            lip=[(e+18*sin(i*17)-.72*(i-7)**2,979-.011*e+i*20) for i in range(21)]
            poly(c,[(-60,979),*lip,(-60,1350)],'272b42',0)
            for i,((a,b),(j,l)) in enumerate(zip(lip,lip[1:])):
                poly(c,[(a,b),(j,l),(j-56,l+49),(a-56,b+49)],('835c64','b99386','a77f72')[i%3],2)
                if i%5==0:stroke(c,[(a,b),(a+36,b-18),(a+50,b-6),(a+91,b-31)],'443445',5)
            stroke(c,lip,'fff9dd',7)
            for i in range(14):
                u=(i*.618+f.p*3)%1
                a=e-338*u
                b=1082+86*sin(i*14)-178*sin(pi*u)
                halo(c,a,b,55+61*u,36+47*u,'fffdf5',.83*(1-u))
                if i%3==0:poly(c,[(a,b),(a+17,b-8),(a+29,b+12)],'ffe5cb',0,.9*(1-u))
        f.put(y-1 if close else y-130,edge)
        leap=0 if close else sin(pi*clamp((x-935)/530))
        boy(f,x,y-119*leap,'run',k=k,t=f.p*length,emo='focused',face_yaw=.79)
        if close:
            f.put(y+1,lambda c:T.wall(c,x-740,1105,1280,776,.12+.32*f.u(.62,1),f.T))
    cy=765 if close else 840
    g=S(SQ,V(x0,cy,780 if close else 1320),paint,shake=.34 if close else .7)
    g.follow=lambda u,duration:(at(u/duration)+(70 if close else -32),cy-(0 if close else 74*sin(pi*clamp((at(u/duration)-935)/530))))
    return g
cut('n19',chase_out(False),chase_out(True),S(HI,V(1130,844,1320),reach,pan=(118,0,1.03)),
    S(HI,V(1335,872,962),embrace,pan=(0,10,1.24)),cues=["you don't","and you come","right into"])
cut('m2',S(HI,V(1380,855,610),embrace,still=True,transition='out'))

# The baby's feet are off-camera inside the clipped sofa family portrait.
# The elbow at the pump is the miner in the framed photograph on the wall.
# The door reveals Ivy, and n17 splices portraits on the individual names
# and objects (shorter than the registry's minimum beat).
# FROZEN tracks skeleton points only: mayor confesses with eyes and mouth,
# breathing/eyelids at the bench, held sleep amid falling lights, held hug.
WAIVE={
    'EMPTY_EDGE':{'c07_n17_03'},  # Last second is a hand-drawn cuff, fist and stone hitting asphalt, no full-body rig.
    'HEAD_EDGE':{'c07_n7_01'},  # move past his shoulder to isolate Ivy in the opening
    'CUT_JUMP':{'c07_n19_02'},  # tight tracking cut rebases the 2400 px set for the next stretch; both gaits run right
    'FEET_OFF_FLOOR':{'c07_n3_05'},
    'ELBOW':{'c07_n1_03'},
    'POP':{'c07_n16_02',  # intentional cut from Milo's tears to the bus insert
           'c07_n3_04',  # clipped progressively by door jambs as the four cross their thresholds
           'c07_n17_01','c07_n17_02','c07_n17_03'},
    'FROZEN':{'c07_y2_01','c07_n13_02','c07_n13_03','c07_n14_03','c07_m2_01'},
}
# Ivy leaves her own porch to knock at a neighbour's door.
NEW_TIME={'c07_n8_01','c07_n19_02'}  # rebase on the uphill stretch beyond the fractured disc
