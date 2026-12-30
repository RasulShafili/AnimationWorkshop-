"""The thirty-step rescue. Distances measured along the long axis of the ice."""
from wk_kit import *

G=globals()
R='wk_rink:night+'
O='wk_rinkout:night+'
Y=1100
def beat7(n,*shots,cues=()):
    line(G,'c07_'+str(n if isinstance(n,str) else 'n'+str(n)),*shots,cues=cues)

def rink(view,paint,variant='front',**kw):
    return S(R+variant,V(*view),paint,**kw)

def gait(distance,who,k):
    return abs(distance)/(M.pose('run',1,1,who)['travel']*K.height(who,k))

def fans(f,scared=False):
    for i,who in enumerate(P.TOWN+P.HOCKEY):
        if len(P.TOWN)-2<=i<len(P.TOWN):continue
        d=1 if i%2==0 else -1
        j=i//2
        x=1200+d*(155*(j%4)-1090+42*(j//4))
        y=568+74*(j//4)+9*sin(i)
        move='idle' if scared else ['clap','cheer','clap'][i%3]
        f.on(who,(x,y),move,d,k=.33+.04*(j//4),t=f.T+i,
             emo='scared' if scared else 'happy',lean=.23*d*f.u() if scared else 0)
        if i>=18:
            def stick(c,x=x,y=y,d=d):
                a=25*sin(f.T*7+x)
                stroke(c,[(x+36*d,y-52),(x+58*d,y-237+a),(x+91*d,y-247+a)],'3c2940',10)
            f.put(y-1,stick)

def gift(f,drop=1):
    def draw(c):
        T.plough(c,1840,1020,824,-1)
        x,y=1615,775+239*drop
        halo(c,x,899,115,67,'fff8bd',.65*sin(pi*drop))
        for d in [-1,1]:
            poly(c,[(x,y),(x+d*61,y-39),(x+d*58,y+26)],'e73852',4)
            stroke(c,[(x,y),(x+34*d,y+43-46*drop)],'bf233e',13)
        oval(c,x,y,14,13,'ff6071',3)
    f.put(1020,draw)

def opening(i):
    def paint(f):
        fans(f,i>4)
        if i<3:f.live(doors=0)
        gift(f,0 if i==0 else f.u(.2,.95) if i==1 else 1)
        if i==3:
            for j,x in enumerate((965,1435)):
                f.on(P.TOWN[-1-j],(x,825+83*f.u()),'idle',1,k=.54,emo='happy')
            f.live(doors=f.u(.08,.7))
            return
        f.on('ROSIE',(1440,Y),d=-1,cape=True,view='back' if i==5 else 'front',
             look=(-.9+.6*f.u(),-.82 if i>=4 else -.1),
             emo='shock' if i>=4 else 'sad',lean=.12*f.u() if i==4 else 0)
        if i==4:
            def grains(c):
                for j in range(7):
                    y=610+(j*73+460*f.p)%360
                    oval(c,1406+41*sin(j),y,4,5,'ffffff',0)
            f.put(1400,grains)
    return paint

beat7(1,rink((1200,675,2390),opening(0),parallax='seats'),
      rink((1590,937,1340),opening(1),tilt=-196),
      rink((1440,798,550),opening(2)),
      rink((1200,652,965),opening(3),push=1.14),
      cues=["somebody's",'rosie',"she's looking"])

def enter(f):
    y=1150-195*f.p
    f.on('BEN',(1125+75*f.p,y),'walk',1,t=f.p*.64,outside=True,view='back',
         after=T.held,reach={'l':(-.18,-.31)})
    f.live(opening=f.u(0,.45))

def far(f):
    f.on('ROSIE',(1192,463),k=.078,cape=True)
    for j,who in enumerate(P.TOWN):
        d=(-1)**j
        x=1200+d*(260+80*(j//2))
        def fan(c,who=who,x=x,d=d,j=j):                       # behind the boards: only what is above the red rail
            dx=abs(x-1200);k=dx/3000;rail=430+.07*(dx-200)
            c.save();c.rectangle(x-400,0,800,rail);c.clip()
            P.person(c,who,x,rail+.42*K.height(who,k),f.t+.37*j,-d,k,'clap');c.restore()
        f.put(300,fan)
    f.on('BEN',(744,1220),d=1,outside=True,view='back',after=T.held)

beat7(2,S(O+'back',V(1200,854,1290),enter,pan=(0,-145,1.23)),
      rink((1200,686,2300),far,'whole',pan=(0,-127,1.46)),cues=["it's"])
beat7(3,rink((1260,181,610),lambda f:None,live=dict(crack=lambda f:f.u(.12,.91)),pan=(91,-6,1.12)),
      rink((1440,796,600),opening(4),live=dict(crack=1,dust=.22),shake=.65),cues=['it sounds'])

def sag(a,b):
    return dict(state=lambda f:a+(b-a)*f.u(),contact=756,crack=1,t=lambda f:f.T)
beat7(4,rink((1340,645,1390),opening(5),tilt=-155,live=sag(0,.18)),
      rink((1200,675,2395),opening(6),live=sag(.18,.37)),
      rink((595,455,880),opening(7),whip=V(469,612,882),live=sag(.37,.47)),
      cues=['not all','right over'])

def decide(f):
    fans(f,True)
    gift(f)
    f.walk('ROSIE',1440,1200,Y,'run',speed=gait(240,'ROSIE',f.k(Y))/(.62*f.s.length),
           cape=True,look=(-.65,-.8),emo='focused')

def approach(a,b,gap,endgap,rise=.38,last=None):
    # Compressed long lens. Keep the last stride in view above the ice.
    def paint(f):
        p=f.u()
        k=f.k(Y)
        r=rise if last is None else rise+(last-rise)*f.u(.45,1)
        h=T.beam_contact(Y,k,r)-gap-(endgap-gap)*f.u(0,.46 if endgap==0 else 1)
        f.live(state=1,contact=h,t=f.T,dust=.52)
        f.put(Y,lambda c:T.support(c,1200,Y,f.T,-1,k,r,draw=False,emo='scared',look=(0,-.7)))
        if a:
            steps=a+(b-a)*f.p
            z=1/(1+steps*.034)
            x=1200-710*z
            f.on('BEN',(x,800+283*z),'run',-1,k=z,outside=True,
                 reach={"r":(-.21,-.36)},after=lambda c,r:T.held(c,r,d=-1),emo='focused')
    return paint

beat7(5,rink((1430,806,1120),decide,pan=(-230,0,1.06),live=sag(.47,.65)),
      FACE('beam',emo='scared',beam_gap=104),
      rink((1200,821,1170),approach(0,0,146,118),tilt=-97),cues=['she knows','she does'])

def stream(f):
    for i,who in enumerate(P.TOWN):
        d=(-1)**i
        q=(i//2+f.p*3)/12
        y=1035-206*q
        f.on(who,(1200+d*(1050-820*q),y),'run',-d,k=.72-.25*q,t=f.t*.57+i,emo='scared')
    f.on('BEN',(1280-163*f.p,800),'run',-1,k=.31,outside=True,reach={"r":(-.21,-.36)},after=lambda c,r:T.held(c,r,d=-1))

def counter(f):
    k=.78
    f.walk('BEN',1980,320,1090,'run',speed=gait(1460,'BEN',k)/f.s.length,k=k,outside=True,
           reach={"r":(-.21,-.36)},after=lambda c,r:T.held(c,r,d=-1))
    for j in range(6):
        f.walk(P.TOWN[j],j*390-400,2600,986-17*(j%2),'run',k=.59,speed=.85,emo='scared')

beat7(6,rink((1200,680,2380),stream,live=sag(.5,.52)),
      rink((1930,890,940),counter,'side',pan=(-1460,0,1.02)),cues=["you're"])
beat7(7,STEPS([80,60],True),
      rink((799,838,1230),approach(40,32,118,43),pan=(240,0,1.05)),
      rink((1040,823,1090),approach(32,31,43,0),push=1.28),
      rink((1010,775,776),approach(31,30,0,0,.38,0)),cues=['forty','thirty','thirty'])

def exits(f,mode):
    if mode in ('queue','parents','clock'):
        for i,who in enumerate(P.TOWN):
            d=(-1)**i
            if who in ('TOWN12','TOWN15','TOWN5','TOWN8','TOWN1'):continue
            if mode=='clock' and (i<12 or d>0 and i<14):continue      # nobody walks behind the clock
            distance=148*f.p
            x=1200+d*(1000-75*(i//2)-distance)
            y=990-8*(i//2)+15*(i%3)-22*f.p
            k=.53+.02*(i%3)
            stride=M.pose('walk',1,1,who)['travel']*K.height(who,k)
            f.on(who,(x,y),'walk',-d,k=k,t=distance/stride+i,emo='scared')
        f.on('DAD',(1435,850),k=.45,emo='focused',reach={'r':(.28,-.65)})
        f.on('MOM',(1520,871),k=.46,emo='focused',motion_yaw=0,reach={'r':(.37,-.57),'l':(-.37,-.57)})
        if mode=='clock':
            def clock(c):
                x,y=1750,735
                oval(c,x,y,90,90,'fffae9',8)
                for i in range(12):
                    a=i*pi/6
                    stroke(c,[(x+r*sin(a),y-r*cos(a)) for r in (72,80)],'213151',5)
                a=pi/6*f.u(.1,.88)
                stroke(c,[(x-34,y+16),(x,y),(x+68*sin(a),y-68*cos(a))],'213151',7)
            f.put(990,clock)
    if mode in ('omar','steve'):
        p=f.p if mode=='omar' else 1
        x=2020-570*p-43*(mode=='steve')*f.u()
        y=994-161*p
        f.on('OMAR',(x,y),'run' if mode=='omar' else 'idle',-1,k=.57-.135*p,
             emo='scared',reach={'r':(-.09,-.55),'l':(-.18,-.56)},
             after=lambda c,r:T.held(c,r,'steve','l',-1))

def slab(f,c):
    q=f.u(.27,.64) if f.id=='c07_n10' and f.g.shock else 1
    c.save()
    c.translate(560,319+651*q*q)
    c.rotate(.24-.36*q)
    T.beam(c,0,0,679,104)
    A.drift(c,0,-103,331,81)
    c.restore()
    if q>.9:halo(c,568,955,468,113,'ffffff',.58)

def lunch(c,r,opened):
    if not opened:return T.held(c,r,hand="r")
    x,y=r['hands']['r']
    T.lunchbox(c,x,y+45,121,'open')
    for d,kind in [(-1,'cheese'),(1,'ham')]:
        a=x+28*d
        T.sandwich(c,a,y+1,53,kind)
        box(c,a-25,y,50,14,'fffced',3,1)
        label(c,kind.upper(),a,y+11,10,'73321c')
    grasp(c,'BEN',r,'r')

def under(mode):
    def paint(f):
        k=f.k(Y)
        p=f.u()
        down=mode=='dip'
        rise={'plant':0,'rise':f.u(.08,.88),'brace':1-.42*p,'throw':.58+.42*f.u(0,.32),
              'dip':1-.39*sin(pi*p)}.get(mode,1)
        toss=f.u(.18,.83) if mode=='throw' else 0
        height=T.beam_contact(Y,k,rise,toss)
        buried=p if mode=='snow' else int(mode in ('alone','dip','eyes','mirror','brace','throw','grab'))
        exits(f,mode)
        if mode not in ('plant','rise','see','queue','parents','clock','reach','stay','warn','reply','route'):
            f.put(955,lambda c:slab(f,c))
        if mode=='grab':toss=1
        f.live(state=1,throw=T.smooth((toss-.33)*1.5),contact=height,
               buried=buried,t=f.T,dust=.78 if mode in ('rise','snow','throw') else .34,
               swing=.29 if mode in ('plant','rise','throw') else .07)
        def draw(c):
            if mode=='grab':
                u=f.u(.03,.65)
                rr=P.person(c,'ROSIE',1200,Y,f.T,-1,k,cape=True,emo='focused',
                    elbows={'l':(-.08,-.76+.28*u),'r':(.18,-.78+.33*u)},reach={'l':(-.22,-.94+.46*u),'r':(.23,-.94+.53*u)})
                bx=1200-222*k
                hx,hy=rr['hands']['l']
                H=K.height('BEN',k)
                rb=T.beside(c,bx,Y,f.T,1,k,outside=True,arms_front=True,
                    reach={'l':(.16+u*((hx-bx)/H-.16),-.33+u*((hy-Y)/H+.33)),'r':(-.08,-.29)})
                T.held(c,rb,hand='r')
                f.rigs(rb,rr)
                return
            x=1200-222*k
            by=Y
            scale=k
            if mode in ('plant','rise','see'):
                # Close the remaining distance only after the plant.
                u={'plant':0,'rise':p*.56,'see':.56+.44*p}[mode]
                scale=.49+(k-.49)*u
                by=939+(Y-939)*u
                x=851+(x-851)*u
            jitter=sin(62*f.p) if mode=='legs' else 0
            look=mode in ('eyes','mirror')
            offer=mode in ('open','offer','cheese')
            lift={'reach':f.u(.15,.95),'stay':1-f.u(0,.55)}.get(mode,0)
            a=f.u(0,.62) if mode=='open' else 1-f.u(.53,.96) if mode=='cheese' else int(offer)
            params=dict(elbows={'l':(-.17,-.35+.03*lift)} if mode in ('reach','stay') else {},outside=True,emo='scared' if mode in ('legs','panel') else 'sad' if mode=='stay' else 'focused',
                        look=(.79,.83*(f.u(0,.4) if look else a)-.8*lift),
                        reach={'l':(-.18+.16*lift,-.25-.17*lift),'r':(.23+.03*a,-.28-.105*a)},**f.face('BEN','BEN'))
            if mode in ('plant','rise','see'):
                rb=P.person(c,'BEN',x,by,f.T,1,scale,'idle' if mode=='plant' else 'run',**params)
            else:
                rb=T.beside(c,x+3*jitter+6*sin(2*pi*p),by,f.T,1,k,rise,lean=.18+.09*down+.015*jitter,**params)
            lunch(c,rb,a>.52)
            gaze=f.u(.48,.92) if look else a
            rr=T.support(c,1200,Y,f.T,-1,k,rise,toss,draw=False,
                         look=(-.76,-.5 if mode in ('rise','plant','throw') else .89*gaze),
                         emo='smile' if mode=='cheese' else 'scared' if mode in ('warn','panel','see') else 'focused',
                         **f.face('ROSIE','ROSIE'))
            f.rigs(rb,rr)
        def reflected(c):
            c.push_group()
            draw(c)
            pair=c.pop_group()
            c.save()
            c.translate(0,Y*1.49)
            c.scale(1,-.49)
            c.set_source(pair)
            c.paint_with_alpha(.32)
            c.restore()
            for y in (1164,1201):
                stroke(c,[(850,y),(1200,y+20),(2050,y-70)],'ffffff',7,.75)
            c.set_source(pair)
            c.paint()
        if mode=='route':
            def beacon(c):
                halo(c,1464,786,77,80,'ffe569',.82)
                box(c,1445,752,38,67,'fff5ae',3,5)
                stroke(c,[(1447,820),(882,1080)],'fff4bb',4,.5)
                stroke(c,[(1481,820),(1325,1080)],'fff4bb',4,.5)
            f.put(24,beacon)
        f.put(Y,reflected if mode in ('mirror','legs') else draw)
    return paint

def duo(mode,view=(1090,837,876),**kw):
    g=rink(view,under(mode),'whole' if mode=='route' else 'front',**kw)
    g.shock=mode=='panel'
    return g

beat7(8,duo('plant',(844,913,548),whip=V(1042,862,927)),
      duo('rise',(1150,759,1380),tilt=-48,pan=(50,0,.60),shake=.59),cues=['and rosie'])
beat7('r1',duo('see',(1092,812,776)))
beat7(9,duo('queue',(1030,808,1740),pan=(315,0,1.06)),
      duo('parents',(1290,791,1100)),duo('clock',(1370,790,1200),push=1.13),
      duo('reach',(1067,862,1020)),duo('stay',(1036,791,632)),
      cues=["mom's",'it still','and you stand',"you can't help"])
beat7('r2',duo('warn',(1107,811,798)))
beat7('b1',duo('reply',(1053,807,659)))
beat7(10,duo('panel',(1040,800,1100),pan=(-75,0,.59),shake=.65),
      duo('legs',(1067,1050,591)),duo('open',(1073,881,718)),cues=['your legs','so you'])
beat7('b2',duo('offer',(1088,865,642)))
beat7('r3',duo('cheese',(1103,863,713)))
beat7(11,duo('omar',(1520,810,1460),pan=(-225,0,1.17)),
      duo('steve',(1230,754,694)),duo('snow',(1290,749,850),whip=V(1200,762,1780)),
      duo('alone',(1200,675,2350),pan=(0,0,1.09)),cues=["he's carrying",'and then','now'])
beat7(12,duo('route',(1250,818,1630),push=1.26),duo('dip'),cues=['and if'])
beat7(13,duo('eyes',(1087,799,650)),duo('mirror',(1090,982,1270),tilt=38),
      SLIDE(mem=True),cues=['she looks',"you've gone"])
beat7('r4',duo('brace'))

def bays(f,q):
    """Broken trusses rotate about the leading joint. The next bay stays up."""
    def paint(c):
        grad(c,0,0,2400,329,'091e40','507eb4')
        for j in range(95):
            oval(c,j*337%2400,j*j*113%316,3,3,'ffffff',0,.82)
        halo(c,692,167,211,205,'cdf4ff',.68)
        oval(c,692,167,69,69,'eefbff',0)
        A.door(c,2190,825,235,351)
        for i in range(8):
            x=i*310
            v=clamp(q-i)
            p=v*v
            c.save()
            c.translate(x+155,361+684*p)
            c.rotate(-.39*sin(pi*v)-.095*p)
            T.beam(c,0,0,315,79)
            for a in (-151,0,151):
                stroke(c,[(a,-79),(a*.6,-208)],'142d49',17)
                stroke(c,[(a,-75),(a*.6,-208)],'6291ab',8)
            stroke(c,[(-148,-80),(0,-208),(148,-80)],'354f70',14)
            box(c,-156,-229,315,34,'a5cfdf',4,5)
            A.drift(c,0,-222,162,94)
            if i%2:
                stroke(c,[(0,0),(0,65)],'193052',6)
                halo(c,0,64,124,92,'fff2be',.55)
                oval(c,0,64,48,9,'fffad1',4)
            c.restore()
            if v:
                for j in range(31):
                    a=x+(j*71)%310
                    b=181+((j*97+v*669)%837)
                    oval(c,a,b,2+j%6,3+j%5,'ffffff',0,.8)
            if p>.68:
                dust=ramp(p,.68,1)
                A.drift(c,x+132,1063,199,94*dust)
                for j in range(6):
                    halo(c,x+j*58,1027-66*sin(j),146,141,'e3faff',.66*dust)
    f.put(23,paint)
    f.put(1700,lambda c:A.snow(c,f.T,87,300))

def sprint(kind,k,x0,dist):
    def paint(f):
        bays(f,0)
        def draw(c):
            travel=dist*f.p
            x=x0+travel
            h=K.height('BEN',k)
            y=1110
            lead=.37
            if kind=='pass':lead=-.43+.80*f.u(.04,.79)
            a=f.u(.08,.71) if kind=='box' else 0
            for i,who in enumerate(('ROSIE','BEN')):
                X=x+(i-.5)*h*lead
                Y0=y-(1-i)*h*(.19 if kind=='pass' else .115)
                H=K.height(who,k)
                side='l' if i else 'r'
                grip=((x-X)/H,(y-.51*h-Y0)/H)
                reach={side:grip}
                if not i:reach['l']=(-.20,-.39)
                if i:reach['r']=(.22+.15*a,-.43-.15*sin(a*pi))
                r=P.person(c,who,X,Y0,gait(travel,who,k),1,k,'run',cape=not i,outside=bool(i),
                           elbows={side:(grip[0]*.5,-.548)} if i else {'r':(grip[0]*.5,-.47)},reach=reach,arms_front=True,emo='focused')
                if i:
                    if a:
                        xx,yy=r['hands']['r']
                        T.lunchbox(c,xx+.52*a*h,(yy+.165*h)*(1-a)+y*a-.16*h*sin(pi*a),.24*h)
                    else:T.held(c,r,hand='r')
            for j in range(13):
                u=(f.p*9+j*.17)%1
                oval(c,x-h*(.28+u*.57),y-h*.13*sin(pi*u),3,3,'ffffff',0,1-u)
        f.put(1110,draw)
    return paint

def runshot(kind,k,x,dist,cy,w):
    return rink((x,cy,w),sprint(kind,k,x,dist),'slide',flat=True,pan=(dist,0,1.01))

def glide(start,end,fall,finish,dive=False):
    def paint(f):
        bays(f,fall+(finish-fall)*f.p)
        x=start+(end-start)*f.u()
        f.put(1110,lambda c:f.rigs(*T.slide(c,x,1110,f.T,k=f.k(1110),u=f.u(.08,.91) if dive else 1,rescue=True)))
    return paint

beat7(14,duo('throw',(1190,809,1530),tilt=-161,shake=.44),
      duo('grab',(1070,836,851)),runshot('pass',.77,481,1430,897,936),
      runshot('feet',.87,395,1590,1054,724),runshot('lead',.52,741,932,844,1460),
      cues=['you grab','and you run',"you've been","you're the"])
beat7(15,runshot('box',.86,525,1250,959,1010),
      rink((679,909,1300),glide(571,1170,0,0,True),'slide',flat=True,pan=(599,0,1.02)),
      rink((620,969,1210),glide(535,1785,0,1.05),'slide',flat=True,pan=(1250,0,1.03)),
      rink((937,700,1860),glide(1110,1870,1.05,5.03),'slide',flat=True,pan=(512,0,1.01),shake=.59),
      cues=['you both','and you slide','behind you'])

def landing(last):
    def paint(f):
        u=.57+.43*f.u(0,.62) if last else .57*f.p
        x=1100+121*u
        y=952+299*u
        f.put(y,lambda c:f.rigs(*T.slide(c,x,y,f.T,k=.31+.59*u,rescue=True)))
        f.live(t=f.T,collapse=f.u(.1,.69) if last else 0)
    return paint
beat7(16,S(O+'boots',V(1200,899,952),landing(False),pan=(60,108,.88)),
      S(O+'boots',V(1200,819,1860),landing(True),pan=(0,-89,.87),shake=.31),cues=['into'])

# The floor polygon is the ice. Spectators stand on the elevated stepped
# red banks, and in the long view the entire far end is above that polygon.
WAIVE={
 'FEET_OFF_FLOOR':{'c07_n1_a1','c07_n1_a2','c07_n2_a2','c07_n4_a1','c07_n4_a2','c07_n4_a3','c07_n5_a1'},
 # The sole plant whips out to the whole pair. The chase detail is shoes only.
 'HEAD_EDGE':{'c07_n8_a1','c07_n14_a4'},
 # Cut between successive bays of the repeated side plate. Each tracking
 # shot resets the plate origin. The box detail changes scale at the cut.
 'CUT_JUMP':{'c07_n14_a4','c07_n15_a2','c07_n15_a3'},
 'CUT_SIZE':{'c07_n15_a1'},
 # Five minutes of evacuation elapse. Parents leave before Ben reaches up.
 # Omar has crossed the sill before the snow closes the exit.
 'CUT_GONE':{'c07_n9_a4','c07_n11_a3'},
 # Mom holds both leaves apart. Her far hand reaches against her gaze.
 'ARM_DIR':{'c07_n9_a1','c07_n9_a2','c07_n9_a3'},
}
# Reviewed f16153–67 and f16217–37. Rosie lowers both arms out to
# the sides after the throw, facing almost front. Ben then pulls with
# the elbow trailing behind his shoulder as their joined hands change
# sides. Both are intentional exceptions to the forward swing test.
WAIVE['ELBOW']={'c07_n14_a2','c07_n14_a3'}
