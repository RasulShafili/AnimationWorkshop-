"""Spring light on the ice. The small boy takes the tall seat in the composition."""
from bg_kit import *
import motionqa as QA
from functools import lru_cache
from la_hands import grasp
G=globals()
lake='bg_lake:sunrise'
mill='bg_mill:sunrise'
cafe='bg_cafe+sun'
room='bg_boiler+3'
bare=dict(crowd=False,tables=False)
ink='3a293b'

# Thirty-eight listeners, Greta and the flag carrier. Keep the back row
# inexpensive, with six cels for the progression of the listening pose.
@lru_cache(6)
def listeners(down):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,2400,1000)
    c=cairo.Context(s)
    for i in range(38):
        row=i>=22
        q=(i-22)/15 if row else i/21
        x=120+2160*q+(30 if row else 0)
        if i in (8,9,10):x-=72
        if i in (11,12,13):x+=75
        if i==6:x-=99
        if i==5:x-=94
        if i==4:x-=81
        if i==3:x-=55
        if i==2:x-=42
        if i==1:x-=34
        if i==26:x-=107
        if i==25:x-=68
        if i==24:x-=27
        y=642+96*row+149*(2*q-1)**2+12*sin(i*4)
        d=1 if x<1200 else -1
        P.person(c,{8:'KID23',17:'TOWN39',26:'TOWN38',35:'KID11'}.get(i,P.TOWN[i]),x,y,i*.49,d,B.scale(y),'idle',lean=(.045+.235*down/5)*d,
                 face_roll=d*(.02+.31*down/5),look=(d*.54,.25+.6*down/5))
    return s
def flags(c,x,y,h):
    for j in range(5):
        T.flag(c,x,y,h*.65,d=-1,rot=(j-2)*.29)
def watch(f):
    close=f.g.size=='close'
    def bank(c):
        c.set_source_surface(listeners(round(5*f.u(.25,.75)) if close else 0),0,0);c.paint()
    f.put(940,bank)
    def tap(c):
        p=sin(pi*f.u(.001,.19)) if close else 0
        f.s.rigs['GRETA']=T.axe_tap(c,1160,1095,f.t,1,f.k(1095),u=p,later=True)
    f.put(1095,tap)
    f.on('BROCK',(753,1042),after=held(flags,'l'),reach={'l':(-.21,-.5)},arms_front=True,look=(.7,.62))
def hobby(f):
    f.put(940,lambda c:(c.set_source_surface(listeners(5),0,0),c.paint()))
    f.on('BROCK',(753,1042),motion_yaw=0,after=held(flags,'l'),arms_front=True,
         reach={'l':(-.21,-.5-.07*f.u(.44,.70))},emo='smile',look=(.5,-.25*f.u(.41,.78)),face_yaw=.22)
line(G,'c08_n1',S(lake,V(1200,753,2380),watch,'wide',transition='in',pan=(0,0,.97)),
     S(lake,V(1190,849,1180),watch,'close',shake=.098),S(lake,V(690,750,867),hobby,pan=(-34,-12,.98)),
     cues=['greta knocks','brock'])

def hats(f):
    for i in range(10):
        x=283+179*i;y=814+25*sin(i*4)
        def cap(c,r,i=i):T.hat(c,r['head'][0],r['head'][1]-.6*r['head'][2],r['head'][2]*5,i)
        f.on(P.KIDS[i],(x,y),d=1 if i<5 else -1,after=cap,look=(.24,.42),emo='smile')
    a=f.u(.22,.6)
    b=f.u(.59,.89)
    def last(c,x,y,h):
        T.hat(c,x+41,y+4,h*.83,7)
    f.on('BEN',(1050,1160),outside=True,emo='sad',look=(.67,.57),lean=.14*sin(pi*f.u(.46,.97)),
         arms_front=True,reach={'r':(.151+.123*a,-.5)},after=None if b else held(last))
    f.on('KID19',(1390,1160),d=-1,emo='smile',arms_front=True,look=(-.7,.26),
         reach={'l':(-.15-.13*a+.08*b,-.4-.11*a-.096*b)},after=held(lambda c,x,y,h:T.hat(c,x-42,y+4,h*.84,7),'l') if b else None)
def plant(f):
    a=f.u(.18,.58)
    def flag(c,r):
        x,y=r['hands']['r'];m=f.k(1095)*K.PPM
        T.flag(c,x,y,m,t=f.t)
        grasp(c,'BEN',r,'r')
    f.on('BEN',(1100,1095),outside=True,lean=.1+.52*a,look=(.68,.77),arms_front=True,
         reach={'r':(.33,-.483+.325*a),'l':(-.138,-.356)},after=flag)
def missed(f):
    f.live(flags=[(1230,1095)])
    f.on('OTIS',(1680,741),emo='sad',look=(-.75,.52),d=-1,after=held('lunchbox','l'))
    clap=sin(pi*f.u(.03,.35))**4
    bends={'l':(-.195,-.493),'r':(.195,-.493)}
    f.on('BEN',(1100,1095),outside=True,emo='smile',look=(.42,.43),motion_yaw=0,
         arms_front=True,elbows=bends,reach={s:(d*(.14-.10*clap),-.53) for d,s in [(-1,'l'),(1,'r')]})
def reveal(u,t):
    # Pan on the last words of the thought. Keep the raised hands in view.
    from filmkit import core
    ln=core.registry().lines['c08_n2']
    words=ln['words']
    p=ramp(t,words[-3][0],ln['t1'])
    return 1080+334*p,810-46*p
line(G,'c08_n2',S(lake,V(1180,822,2070),hats,pan=(0,22,1.08)),
     S(mill,V(1187,892,957),plant,tilt=45),S(mill,V(1080,810,1040),missed,track=reveal,pan=(0,0,.93)),
     cues=['then you','and you thought'])

def index(f,c):
    wood(c)
    c.save();c.translate(0,254-537*f.u())
    box(c,168,-224,1584,1570,'cc3847',32,9)
    box(c,211,-208,1498,1528,'fff7de',14,7)
    for i in range(15):oval(c,249,-160+i*105,12,13,ink)
    for j in range(23):rect(c,276,-120+61*j,1425,3,'a2c5c5')
    for j in range(46):
        x=348+663*(j//23);y=-147+61*(j%23)
        label(c,str(47-j),x,y,42,'62364a')
        for k in range(4):
            xx=x+61+k*103
            stroke(c,[(xx+7*i,y+6*sin(i*2+j*4)*cos(i*3+k)) for i in range(13)],'826059',4)
        a=f.u(.01+.011*j,.073+.011*j)
        if a:stroke(c,[(x-35,y+9),(x-35+a*(506+32*sin(j)),y+9-a*28)],'d23547',9)
    c.restore()
def truth(f,c):
    wood(c)
    box(c,60,-98,1800,1250,'d03842',25,6)
    box(c,112,-63,1690,1224,'fff7de',12,7)
    for i in range(13):rect(c,116,49+i*86,1680,3,'9bc6cb')
    for i in range(9):oval(c,161,81+i*117,14,14,ink)
    label(c,'#1',418,254,126,'ac3543')
    label(c,'5:00 AM',949,255,87,ink)
    for i in range(32):
        y=386+i*15
        stroke(c,[(300+23*sin(i),y),(1571+13*cos(i),y+6*sin(i))],'ffb3a6' if i<16 else '89d2d6',19)
    oval(c,1225,522,86,86,'ffedac',7)
    for x in range(354,1510,104):stroke(c,[(x-37,621),(x,570+26*sin(x)),(x+36,621)],ink,8)
    oval(c,782,505,57,68,ink)
    poly(c,[(736,511),(816,517),(847,712),(692,708)],ink)
    for x in (742,797):stroke(c,[(x,682),(x,753)],ink,23)
    stroke(c,[(820,574),(897,632)],ink,16)
    stroke(c,[(887,589),(937,748)],'8b4632',16)
    poly(c,[(925,703),(1004,677),(1018,733),(937,745)],'afadb6',8)
line(G,'c08_n3',ins(index,pan=(0,0,.95)),ins(truth),cues=['she only'])
def reading(f):
    f.on('ZADIE',(1010,1190),face_yaw=.26,look=(.63,.42-.8*f.u(.59,.85)),motion_yaw=0,
         emo='smile',arms_front=True,reach={'r':(.22,-.56)},after=held(lambda c,x,y,h:T.notebook(c,x-.06*h,y,h*.81,47)))
    f.on('GRETA',(1400,1190),d=-1,face_yaw=-.33,later=True,look=(-.62,.35+.19*f.u(.6,.93)),
         emo='blush' if f.p>.69 else 'smile')
line(G,'c08_z1',S(lake,V(1140,754,1190),reading,pan=(30,0,.96)))

def soup(c,x,y,m):
    oval(c,x,y,.204*m,.041*m,'784936',0,.45)
    oval(c,x,y-.076*m,.165*m,.092*m,'fffaf0',4)
    oval(c,x,y-.127*m,.17*m,.054*m,'fff6d6',4)
    oval(c,x,y-.124*m,.143*m,.035*m,'f29a3a',0)
    for j in (-1,0,1):
        for i in range(12):halo(c,x+.07*j*m+4*sin(i*.47+j),y-m*(.15+i*.012),9,10,'fffbec',.21-.012*i)
    for j in range(3):oval(c,x+(j-1)*.062*m,y-.128*m,.01*m,.008*m,'629345',0)
def seat_pose(who,y,k,top,settle=1):
    # Move the hips to the same board, keeping the ankle targets on the floor.
    h=K.height(who,k)
    ry=K.CAST[who]['body']['leg_len_ratio']-.127-.025-(y-top)/h
    seated=settle>.89
    return dict(sit=seated,seat_contact=int(seated),root_y=(ry+.127)*settle-.127*seated)
def feast(f):
    late=f.s.shot.action.endswith('a3')
    def clock(c):
        oval(c,1404,242,100,100,'a13931',6);oval(c,1404,242,87,87,'fff4ce',4)
        for i in range(12):
            a=i*pi/6
            oval(c,1404+76*sin(a),242-76*cos(a),4,4,ink)
        for a,r in ((.35 if late else 0,45),(4*pi/3 if late else 0,70)):
            stroke(c,[(1404,242),(1404+r*sin(a),242-r*cos(a))],ink,9)
    f.put(700,clock)
    f.put(1100,lambda c:(QA.seat(c,58,2345,1090),box(c,58,1090,2287,52,'b05b38',8,5)))
    guests=['KID3','BROCK','OTIS','BEN','GRETA','ZADIE','TOBY','GRANDPA','KID14']
    for i,who in enumerate(guests):
        x=1200+(i-4)*254;d=1 if i<4 else -1
        if who=='GRETA':
            u=(.3 if late else 1)*sin(pi*f.u(.03,.98))
            f.on(who,(x,1190),'sofa',**seat_pose(who,1190,f.k(1190),1090),later=True,emo='smile',face_yaw=.34*cos(f.p*pi),look=(.64*cos(pi*f.p),0),
                 mouth=.38+.32*sin(30*f.p),motion_yaw=0,arms_front=True,
                 reach={'l':(-.18-.047*u,-.46-.16*u),'r':(.18+.083*u,-.48-.08*u)})
        else:
            sleep=late and i in (1,3,6,8)
            f.on(who,(x,1190),'sofa',d=d,**seat_pose(who,1190,f.k(1190),1090),emo='neutral' if sleep else 'smile',
                 face_yaw=.26*d,look=(d*.75,-.25),mouth=0,blink=1 if sleep else 0,
                 lean=.17*d if sleep else .015*sin(5*f.p+i),face_roll=.21*d if sleep else 0)
    def front(c):
        box(c,12,1010,2376,288,'9e523a',8,6)
        box(c,7,986,2386,85,'ffbd70',9,6)
        for i in range(9):
            x=1200+(i-4)*254
            if i==4:soup(c,x,1034,425)
            else:
                oval(c,x,1029,89,19,'fff5e5',4)
                T.sandwich(c,x,1018,420,half=late)
    f.put(1260,front)
line(G,'c08_n4',S(cafe,V(1200,670,2400),feast,'wide',live=bare,pan=(0,0,.93)),
     S(cafe,V(1200,799,1280),feast,live=bare,pan=(0,23,.90)),
     S(cafe,V(1200,670,2400),feast,'wide',live=bare,pan=(0,0,.90)),cues=['on tuesday','it took'])

def pin(f):
    a=f.u(.07,.58)
    pinning=a-f.u(.62,.96)
    def paper(c,r):
        x,y=r['hands']['l'];T.receipt(c,x+40,y,410,new=True,rot=-.09)
        if a<1:P.badge(c,r['hands']['r'][0]+25,r['hands']['r'][1],269)
        for lab in 'lr':grasp(c,'TOBY',r,lab)
    f.on('GRETA',(1265,1190),'sofa',later=True,badge=a>=1,emo='smile',mouth=0,face_yaw=-.29,look=(-.6,.58))
    f.put(1180,lambda c:box(c,1116,1076,301,114,'af6543',8,5))
    f.on('TOBY',(1100,1220),arms_front=True,reach={'l':(-.19,-.44),'r':(.19+.178*pinning,-.51-.194*pinning)},after=paper,emo='smile')
line(G,'c08_n5',S(cafe,V(1170,872,972),pin,live=bare))
def gaps(f):
    def teeth(c,r):
        x,y,R=r['head']
        with P.at(c,x,y,R):
            rect(c,.023,.444,.059,.067,'633039')
    f.on('TOBY',(1063,1220),face_yaw=0,emo='smile',mouth=.34+.45*abs(sin(10*f.p)),after=teeth)
    f.put(1700,lambda c:speech(c,f.s.shot,f.T,f.s.rigs['TOBY'],f.s.rigs))
line(G,'c08_t1',RECEIPT(new=True),S(cafe,V(1110,916,478),gaps,dlg=False,live=bare),cues=['another tooth'])

def chair(f):
    T0=f.k(1120)
    def spare(c):
        box(c,1479,884,14,131,'6e4332',4,3)
        T.chair(c,1430,1120,T0,-1)
    f.put(1119,spare)
    f.walk('BEN',835,1215,1120,speed=.46,face_yaw=.38,look=(.76,.52-.83*f.u(.7,.95)))
line(G,'c08_n6',S(room,V(1080,789,1380),chair,track=chase(835,789,.46,lead=116,k=SL.ppm(room,1120)/K.PPM,end=1215)),
     S(room,V(1694,400,1390),lambda f:None,tilt=268),WALL(3,tiny=True),cues=["and there's","in very small"])

# Match the horizontal positions of the opening SIDE. Only the speaker changes.
Y=1240
O=815
B0=1105
G0=1412
def bench(f,tip=0):
    # Reverse on the unlettered wall under the stairs, looking back to the door.
    def doorway(c):
        rect(c,885,158,1515,737,'603738')
        for i in range(8):
            for j in range(8):
                x=890+j*205+101*(i%2)
                box(c,x,160+i*92,200,86,('954e3b','8f4436','924633')[(i*5+j)%3],6,0)
        A.pipe(c,[(855,828),(937,828),(937,320),(2254,320)],26)
        box(c,1260,344,440,644,'69332a',9,7)
        grad(c,1282,365,395,601,'ffab84','fff1a4')
        for j in range(4):
            x=1283+98*j
            box(c,x,492,96,368,'9cbea0',3,3)
            for a in range(3):rect(c,x+23,522+10*a,54,4,'677b60')
        box(c,1274,364,67,603,'b56b41',4,5)
        oval(c,1320,794,10,13,'ffbf59',3)
        poly(c,[(1282,961),(1677,961),(2115,1350),(894,1350)],'ffd675',0,.48)
        halo(c,1409,712,714,730,'ffc466',.33)
    f.put(1052,doorway)
    f.put(1053,lambda c:halo(c,1586,567,557,511,"fff7bf",.48))
    def plank(c):
        with P.at(c,1120,1138-9*tip,1,.051*tip):
            for middle in (-305,-15,292):QA.seat(c,middle-139,middle+139,0)
            box(c,-451,0,904,35,'e89348',8,6)
            for a in (-383,350):box(c,a,34,32,68,'743c34',4,5)
    f.put(1140,plank)
def knit(c,x,y,a=1):
    box(c,x-111,y-54,123,97,'e8793a',17,0)
    for yy in (-24,4):
        stroke(c,[(x-104+17*j,y+yy+10*(j%2)) for j in range(7)],'ffd7ad',6)
    stroke(c,[(x-107,y-56+94*a),(x+6,y-56+94*a)],'cc632d',6)

def covered(c):
    # Head-local units. Paint before the sleeves so the bite clears the knit.
    with P.at(c,0,0,1/74):
        knit(c,57,152)

def hide(f):
    a=f.u(.34,.76)
    bench(f)
    def tuck(c,r):
        x,y=r['hands']['r']
        T.lunchbox(c,x-50,y,369)
        if a:
            # A descending knit hem covers the lunch box and settles flush.
            c.save()
            c.rectangle(x-122,y-56,143,98*a);c.clip()
            knit(c,x,y,a)
            c.restore()
        grasp(c,'OTIS',r,'r')
    f.on('OTIS',(O,Y),'sofa',**seat_pose('OTIS',Y,f.k(Y),1138),emo='scared',mouth=.12,face_yaw=.36,look=(.7,-.71),
         motion_yaw=0,arms_front=True,reach={'r':(.129,-.32-.102*a)},after=tuck)
def faces(f):
    last=f.id.endswith('n9')
    sit=f.s.shot.action=='c08_n7_a3'
    arrival=last and f.s.shot.action.endswith('a1')
    tip=sin(pi*f.u(.78,1)) if arrival else 0
    bench(f,tip)
    giving=f.id.endswith('n8')
    bite=giving and f.s.shot.action.endswith('a2')
    take=1 if bite or last else f.u(.05,.83) if giving else 0
    eat=f.u(.04,.55) if bite else 0
    food=last or giving
    def bread(c,r):
        x,y=r['hands']['r']
        T.sandwich(c,x+29,y-10,460,d=-1,bite=last or eat>.8);grasp(c,'OTIS',r,'r')
    f.on('OTIS',(O,Y-24*tip),'sofa',k=f.k(Y),**seat_pose('OTIS',Y,f.k(Y),1138),lean=.013*sin(pi*f.p),emo='smile' if last or bite else 'sad',
         face_yaw=.3,look=(.64,-.44),mouth=.35*eat*(1-f.u(.7,.96)),arms_front=True,
         head_overlay=covered,elbows={'r':(.146+.067*eat,-.383-.157*eat)},
         reach={'r':(.217-.157*eat if food and not last else .139,-.42-.207*eat)},after=bread if take>=.97 else None)
    def offer(c,r):
        x,y=r['hands']['l'];T.sandwich(c,x-32,y-10,460);grasp(c,'BEN',r,'l')
    sit_u=f.u(.06,.8) if sit else 1
    def apple(c,r):
        x,y=r['hands']['l']
        x-=10*nibble; y-=7*nibble
        stroke(c,[(x+3,y-16),(x-7,y-45)],'63371f',6)
        oval(c,x-14,y-42,11,6,'82b53e',2)
        oval(c,x+3,y-17,21,21,'d73739',3)
        oval(c,x-6,y-26,5,4,'fff9cd',0)
        grasp(c,'BEN',r,'l')
    nibble=sin(pi*f.u(.03,.62)) if arrival else 0
    turn=f.u(.44,.9) if arrival else int(last)
    f.on('BEN',(B0,Y-9*tip),'sofa',k=f.k(Y),z=1241,mouth=f.face('BEN','BEN').get('mouth',.31*nibble),
         **seat_pose('BEN',Y,f.k(Y),1138,sit_u),lean=-.16*sin(pi*sit_u)+.009*sin(2*pi*f.p),
         face_yaw=-.32+.68*turn if food else 0,look=(-.58+1.26*turn,.42-.88*turn) if food else (0,0),emo='smile' if food else 'neutral',
         elbows={'l':(-.207+.119*nibble if last else -.121-.024*take,-.295-.045*take-.055*nibble)} if food else {},
         arms_front=True,reach={'l':(-.13-.105*take+.09*(eat if not last else 1)+.137*nibble,-.36-.015*take-.218*nibble)},after=offer if giving and take<.97 else apple if last else None)
    if last:
        def bowl(c,r):
            x,y=r['hands']['r'];soup(c,x-33,y+30,338);grasp(c,'GRETA',r,'r')
        if arrival:
            def shadow(c):
                c.save();c.rectangle(1282,365,395,601);c.clip()
                c.push_group()
                x=1762-288*f.u(0,.44)
                box(c,x-137,578,274,620,'362337',106,0)
                oval(c,x,586,137,145,'362337',0)
                box(c,x-96,733,192,403,'362337',39,0)
                c.pop_group_to_source();c.paint_with_alpha(.4*(1-f.u(.31,.69)));c.restore()
            f.put(1141,shadow)
        # One stride clock carries her into the frame before her knees fold.
        if arrival and f.p<.59:
            offset=555*(1-f.u(0,.59))
            t=TFOR('GRETA',555-offset,K.height('GRETA',f.k(Y)),-1)
            f.on('GRETA',(G0+offset,Y),'walk',d=-1,t=t,motion_yaw=-.14,elbows={'r':(.147,-.453)},later=True,badge=True,face_yaw=-.33,
                 look=(-.69,.48),emo='smile',after=bowl,arms_front=True,
                 reach={'r':(.205,-.569),'l':(-.16,-.36)})
            return
        settle=f.u(.59,.87) if arrival else 1
        f.on('GRETA',(G0,Y),'sofa',k=f.k(Y),z=1242,later=True,badge=True,
             **seat_pose('GRETA',Y,f.k(Y),1138,settle),lean=-.15*sin(pi*settle),
             elbows={'l':(-.125-.023*settle,-.483+.206*settle),'r':(.147,-.453+.175*settle)},
             face_yaw=-.33,look=(-.69,.48),mouth=0,emo='smile',motion_yaw=0,after=bowl,arms_front=True,reach={'r':(.205,-.424-.145*(1-settle)),'l':(-.172,-.307-.053*(1-settle))})
def understand(f):
    bench(f)
    f.on('BEN',(B0,Y),emo='sad',face_yaw=-.33,look=(-.68,.79),lean=.06*f.u())
line(G,'c08_n7',S(room,V(784,944,840),hide,pan=(27,8,1)),
     S(room,V(1100,827,626),understand),S(room,V(1005,872,964),faces,tilt=30),
     cues=["he's hiding","so you"])
line(G,'c08_b1',S(room,V(1055,882,915),faces))
line(G,'c08_n8',S(room,V(977,933,834),faces),S(room,V(965,936,820),faces),cues=['the whole'])
line(G,'c08_n9',S(room,V(1120,814,1340),faces,pan=(18,44,.86)),
     S(room,V(1138,858,1450),faces,locked=True),cues=['sat down'])

# Cut to Toby bringing the receipt after the long lunch.
NEW_TIME={'c08_n5_01'}
# The listener bank is cached on a transparent surface. Its new lean cels
# register when built, but every person stays in the same spot throughout.
# Cached cels use plate coordinates, unlike the camera-transformed leads.
# Town feet stay at y=630..899, behind Brock (1042) and Greta (1095).
WAIVE={'POP':{'c08_n1_01','c08_n1_02','c08_n1_03'},
       'DEPTH_SCALE':{'c08_n1_01'}}
# On "it wasn't" the camera pans past the flag to discover stationary Otis.
# His head crosses the right edge for three frames, then clears it (strip 12).
WAIVE['HEAD_EDGE']={'c08_n2_03'}
