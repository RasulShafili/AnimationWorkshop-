"""Import before LP.Scene. Coordinates in metres unless marked px. All animation uses world seconds."""
from math import sin,cos,pi
import lp_world as LP
import sys
sys.path.insert(0,str(LP.HERE.parent/"pipeline"))
from lp_kit import (R,K,S,M,Cam,register,stage,box_floor,rect,oval,line,poly,
                    skyline,fquad,pigeon,grass,TEAL,CREAM,NAVY,GOLD,WHITE,INK)

def place(name,cam,hero,other,views,seats=None,blocks=(),floor=None,props=None,**marks):
    key='lp_'+name
    register(key,cam,dict(hero=hero,other=other,**marks),floor or [box_floor(10,2,12)],
             blocks,seats,framings=views,props=props or {})
    def wrap(fn):
        @stage(key,tod=LP.STOP_TOD.get(key,'day'),info=fn.__doc__ or name)
        def paint(L,o):
            with cam.on():
                fn(L,L.ctx['far'],L.tod)
        return fn
    return wrap

def town(L,c,t,h=440):
    R.sky_layer(L,t,h+15,seed=4)
    skyline(c,h+14,7,lit=.6 if t=='night' else 0)
    K.ground_band(c,.6,400,'f5d9b4','d4ad99')
    for j,col in enumerate(('e99474','ffcf86','90c6be','ec9878','f1cd94','a9bfce')):
        x=-36+j*12
        K.facade(c,x,x+12,27,6+j%3,col,floors=2,depth=.1,trim=CREAM)
        K.door(c,x+6,26.95,2,2.6,TEAL,CREAM)
        K.awning(c,x+2,x+10,3,26.8)
    for x in (-16,-9,8,16):
        R.tree_round(c,x,18,5,x+20)
    for x in range(-15,16):
        line(c,[K.pt(x,0,z) for z in (1,17)],'a68072',2,.42)
    for z in range(2,18):
        line(c,[K.pt(x,0,z) for x in (-24,24)],'a68072',2,.42)

Q=Cam(440,2.4,1250)
@place('square',Q,(-1.4,5),(2,5),dict(rim=(1200,700,1250),bird=(1700,1060,670),bench=(1870,780,1040)),
       {'bench':(3.5,6,-1),'end':(4.3,6,-1)},[('basin',-2,2,6.5,10.5),('bench',2.8,5,6.1,6.7)],
       props=dict(pigeon=(1710,1100),rim=(1200,810)),violin=(-4,7),back=(0,11),lap=(0,5.9))
def square(L,c,t):
    """Market square. extra={'takeoff': world second} launches the pigeon."""
    town(L,c,t)
    K.pennants(c,-17,17,19,6)
    K.bench(L.front(Q.zy(6.3)),3.9,6.3,2.2)
    for x in (-6,6): R.planter(L.front(Q.zy(7)),x,7,1.6)
    f=L.front(Q.zy(6.5))
    oval(f,1200,806,344,82,NAVY,0,.22)
    for x,y,r,h,col in [(1200,795,305,77,'bc8066'),(1200,770,310,77,'e6ac7d'),(1200,747,319,78,CREAM),(1200,747,290,64,'37b8c7'),(1200,743,255,51,'68e2e2')]:
        oval(f,x,y,r,h,col,3)
    for y,w in [(720,83),(694,62),(655,39),(622,36),(594,79),(578,105)]:
        S.box(f,1200-w,y,2*w,38,CREAM,17,3)
    oval(f,1200,578,106,23,'62dce5')
    oval(f,1200,546,27,29,GOLD)

@LP.live('lp_square',904)
def jets(c,t,o):
    for d in (-1,1):
        for r in (145,230):
            for j in range(35):
                u=(j/35+t*.78)%1
                x=1200+d*(23+r*u)
                y=540+206*u-(610+r)*u*(1-u)
                a=4+3*sin(j*12)
                oval(c,x,y,a,a*1.45,'64dffc',1.4)
                oval(c,x-1,y-2,a*.55,a*.65,WHITE,0)
            oval(c,1200+d*(23+r),746,18+6*sin(t*8),5,'dcffff',0)

@LP.live('lp_square',1100)
def dove(c,t,o):
    pigeon(c,1710,1100,96,t,d=-1,step=.25,fly=max(0,t-o.get('takeoff',1e6)),eye=o.get('eye',False))

H=Cam(420,2,1250)
def downhill(x,offset=0):
    """Screen y of wheel contact along the road at plate x."""
    return 890+.21*(x-1200)+offset

@place('hill',H,(-1,6),(1,5),dict(socket=(520,656,980),hole=(1540,913,1020),dot=(1990,865,800)),
       {'dot':(3.5,5.8,-1),'ben':(4.3,5.8,-1)},props=dict(socket=(490,741),hole=(1510,955)),sign=(-3.3,7),pram=(0,5.3))
def hill(L,c,t):
    """Positive x downhill. extra fence=True for impact, mail_up=True for finale."""
    town(L,c,t,420)
    for dy,col in [(-175,'8bc76a'),(-95,CREAM),(-70,'bb907d'),(-49,'787d91'),(231,'eed3ba')]:
        poly(c,[(0,downhill(0,dy)),(2400,downhill(2400,dy)),(2400,1500),(0,1500)],col,2)
    for x in range(-50,2400,340):
        line(c,[(i,downhill(i,99)) for i in (x,x+178)],CREAM,10)
    for x in (195,840,1190,1620):
        y=downhill(x,-120)
        line(c,[(x,y),(x,y-130)],'824641',15)
        S.box(c,x-41,y-164,86,56,'af443d',14)
        line(c,[(x-26,y-143),(x+21,y-143)],NAVY,6)
    f=L.front(829)
    for w,h,col in [(187,69,'c49572'),(167,58,'65434a'),(145,43,'282337')]:
        poly(f,[(1510+w*cos(i*pi/10)*(1+.07*sin(7*i)),955+h*sin(i*pi/10)+w*.2*cos(i*pi/10)) for i in range(20)],col)
    S.box(c,434,725,112,22,NAVY)
    S.box(c,474,684,32,49,'a0a5af')
    oval(c,490,686,16,6,INK)
    K.bench(L.front(815),3.9,6.1,2.2)
    oval(c,873,888,140,20,'add0dd',2)
@LP.live('lp_hill',1240)
def pickets(c,t,o):
    for x in (195,840,1190,1620):
        y=downhill(x,-263)
        if not o.get('flags_behind'): line(c,[(x+28,y),(x+28,y-64 if o.get("mail_up") else y+21)],WHITE,5)   # flags_behind: this layer lies over the people
        if o.get('flags'):S.box(c,x+25,y-79,30,21,'ff462c',2)
    for x in range(0,2400,460):
        oval(c,x+90*t%450,downhill(x,60)+14*sin(t*4+x),12,5,'e8b452',1)
    for x in range(-20,2470,99):
        if o.get('fence') or x<290:
            y=downhill(x,300)
            poly(c,[(x,y-395),(x+44,y-445),(x+88,y-395),(x+88,1500),(x,1500)],'905247')





B=Cam(500,1.6,1600)
LP.HIGH['lp_hall']={f'step{i}':(-.9-.35*i,5.6,.18*i,1) for i in range(1,10)}
@place('hall',B,(-.5,5),(1,5),dict(stairs=(655,593,1230),window=(1860,604,1070),door=(1160,619,920)),
       {'mom':(1.8,5.7,-1),'dad':(2.9,5.7,1)},[('stairs',-4.7,-1.05,5,6.4)],
       door=(0,6.3),lamp=(1.1,6))
def hall(L,c,t):
    """LP.high('hall','step2') etc. Remove seat for standing. extra siren=True."""
    R.hall_room(L,7,10.8,4,'ffe2b6',floor=('d29a71','f2be8d'),kind='wood',beams=False,dado=(.85,'ad6449'))
    K.window(L,'far',1.5,4.3,.84,2.84,6.98,t,curtains='b4584a')
    K.door(c,0,6.96,1.3,2.48,TEAL,CREAM)
    R.poster_art(c,-1.7,2.33,6.96,1.2,1.4,'RUN','',TEAL)
    K.lamp_floor(L,'far',1.03,6.4,1.74,on=True)
    for x in (1.8,2.9):
        K.chair(L.front(B.zy(6)),x,6,'bf6851',wd=.66)
    for i in range(1,12):
        x=-.9-.35*i
        K.box3(c,x-.175,x+.175,5,6.4,0,.18*i,'ad6449',top='ffcf91')
        line(c,[K.pt(x,.18*i,6.35),K.pt(x,.18*i+.8,6.35)],'773f3c',12)
    line(c,[K.pt(-.9-.35*i,.18*i+.8,6.35) for i in (1,11)],'70383a',22)
    R.planter(L.front(1100),-2.78,4.45,1.14)
@LP.live('lp_hall',800)
def passing(c,t,o):
    c.save()
    c.rectangle(1550,231,627,428);c.clip()
    x=1550+t*370%630
    line(c,[(x-102,572),(x,564)],'ff4736' if o.get('siren') else 'ffedb0',8,.46)
    c.restore()



T=Cam(430,2,1350)
@place('street',T,(1,4.9),(2.6,5.6),dict(cab=(865,595,1180),rails=(1260,826,1370),tree=(1930,584,940)),
       {}, [('tram',-8,-.7,7,9)],boy=(.2,7),pavement=(2,4))
def street(L,c,t):
    """Tram nose x=1060. extra tram=False for the later street."""
    town(L,c,t,430)
    fquad(c,-20,20,5.1,11,'747686')
    for z in (7.3,8.6,5.1,11):
        line(c,[K.pt(x,0,z) for x in (-14,14)],CREAM,9)
    for x in (-7,6):
        R.tree_round(c,x,10,4.5,9)
        a,b=K.pt(x-.9,3,10)
        line(c,[(a,700),(a,b)],NAVY,13)
        oval(c,a,b,37,18,'fff596')
        if t=='night':L.light('far',a,b,310,'ffe294',.95)
    K.hydrant(L.front(1110),-2.8,4)
    for y in (90,134):line(c,[(0,y),(2400,y)],NAVY,4)
@LP.live('lp_street',808)
def tram(c,t,o):
    if not o.get('tram',True):
        oval(c,300+t*233%1600,858,13,5,GOLD,1)
        return
    line(c,[(420,249),(292,178),(472,90)],INK,12)
    for x in (130,272,779,921):
        oval(c,x,750,53,53,INK)
        oval(c,x,750,27,27,'9098aa')
    S.box(c,-100,220,1160,518,'d4493a',46,7)
    S.box(c,-110,255,1170,330,CREAM,36,4)
    for x in range(-83,1010,185):
        S.box(c,x,293,160,243,'487585',18,7)
        poly(c,[(x+12,309),(x+144,309),(x+12,430)],'87c2ca',0)
    c.save(); c.rectangle(856,305,132,224); c.clip()
    M.draw(c,'shout','TEACHER',922,627,t,1,.72)
    c.restore()
    R.fit(c,'07   CENTRAL',525,646,510,48,WHITE)
    for x in (52,981):oval(c,x,650,32,32,'ffefa1',5)
    for j in range(12):
        u=(t+j/12)%1
        oval(c,889-250*u,758-u*104+18*sin(j),21+42*u,24+33*u,'efe6de',0,.62*(1-u))



ROUTE=[(70,1110),(430,1110),(430,690),(1640,690),(1640,265),(2290,265)]
@place('aerial',Q,(0,5),(1,5),dict(bridge=(1200,690,1140),park=(655,494,1040)),props=dict(route=ROUTE))
def aerial(L,c,t):
    """Map plate only. ROUTE in pixels for run_line. No ground-level cast."""
    import random
    g=random.Random(65)
    rect(c,0,0,2400,1350,'8b94a2')
    for x in range(-150,2520,300):
        for y in range(-125,1350,210):
            S.box(c,x,y,258,163,'eee1c2',17,1)
            if x==450 and y in (295,505):
                S.box(c,x+3,y+3,252,157,'92cb69',14,1)
                for _ in range(18):
                    oval(c,x+g.randrange(25,226),y+g.randrange(20,145),16,17,'489857',1)
                continue
            for j in range(3):
                a=x+11+81*j
                b=y+19+g.randrange(18)
                col=g.choice(['cf6450','ecc980','87b8bf','efaa81','fff1d6'])
                S.box(c,a+5,b,76,118,'626578',4,1)
                S.box(c,a,b-14,73,116,col,4,2)
                S.box(c,a+11,b,48,25,CREAM,3,1)
    def river(y):return 1190+91*sin(y*.005)
    for w,col in [(316,'b5d88b'),(271,'fff4cc'),(249,'47b9cc')]:
        line(c,[(river(y),y) for y in range(-90,1510,25)],col,w)
    for y in (265,690,1110):
        for w,col in [(86,NAVY),(78,CREAM),(55,'858ea0')]:
            line(c,[(900,y),(1480,y)],col,w)
        for x in range(910,1470,46):line(c,[(x,y),(x+22,y)],WHITE,3)
@LP.live('lp_aerial',1350)
def traffic(c,t,o):
    for j in range(36):
        x=(j*673+(-1)**j*t*84)%2400
        S.box(c,x,265+420*(j%3)+(-1)**j*11,23,11,(WHITE,GOLD,'db5645')[j%3],4,1)


@place('warehouse',T,(1,5),(3,6),dict(engine=(640,650,1280),door=(1680,627,1200)),floor=[box_floor(10,2,14.7)],blocks=[('engine',-7,-.3,7.3,10)],door=(3.8,12))
def warehouse(L,c,t):
    """Smoke and beacon. Entrance kept open for the helmet and dust."""
    R.sky_layer(L,t,450)
    K.ground_band(c,1,400,'92868c','545066')
    K.quad(c,-13,14,0,5.4,15,'a56356')
    for i in range(-13,14):
        K.quad(c,i,i+.06,0,5.36,14.99,'733e40')
    K.quad(c,-13,14,5.14,5.4,14.9,CREAM)
    R.plate(c,-3,4.35,14.8,5.5,.94,'DEPOT   6')
    K.quad(c,2,8,0,4.3,14.8,NAVY)
    K.quad(c,2.3,7.7,0,4,14.75,'522f3c')
    L.light('far',1670,534,670,'ff6739',.93)
    f=L.front(805)
    S.box(f,31,337,1115,386,'d53d36',26,6)
    for x in (224,921):
        for r,col in [(86,INK),(53,'838596'),(29,CREAM)]:oval(f,x,713,r,r,col)
    for x in (65,333):
        S.box(f,x,385,246,206,'b4bec4',7)
        for y in range(410,590,23):line(f,[(x,y),(x+244,y)],NAVY,3)
    S.box(f,740,371,377,187,'558593',14)
    line(f,[(924,372),(924,557)],INK,10)
    line(f,[(37,613),(1146,613)],CREAM,29)
    R.fit(f,'FIRE',865,618,180,29,'bf322e')
    for y in (260,309):line(f,[(45,y),(825,y)],'ced5db',14)
    for x in range(60,813,55):line(f,[(x,260),(x,309)],'ced5db',9)
    S.box(f,937,296,102,42,'ff5141')
@LP.live('lp_warehouse',645)
def smoke(c,t,o):
    for j in range(34):
        u=(j/34+t*.28)%1
        r=58+149*u
        oval(c,1640+sin(j*7)*131-u*270,554-u*768,r,r*.81,('554457','756275','493947')[j%3],0,.61)
    for i in range(18):
        oval(c,1460+i*22,555-(i*91+t*152)%385,4,7,'ffbb5d',0)
@LP.live('lp_warehouse',806)
def beacon(c,t,o):
    """extra=dict(soft=True): one smooth glow instead of eight rings (c06)."""
    if o.get('soft'):
        import cairo
        g=cairo.RadialGradient(990,302,10,990,302,300)
        for k in range(9):
            g.add_color_stop_rgba(k/8,1,.27,.15,.42*(1+sin(12*t))*(1-k/8)**2)
        c.new_path();c.arc(990,302,300,0,2*pi);c.set_source(g);c.fill()
    for i in range(0 if o.get('soft') else 8):
        oval(c,990,302,28+i*28,27+i*24,'ff4426',0,.12*(1+sin(12*t)))
    oval(c,990,311,32,12,WHITE,0,.6+.4*sin(t*12))



@place('bank',B,(-.8,5),(1,5),dict(teller=(1450,619,1190),vault=(490,590,950),bows=(1200,966,1030)),
       {'clerk':(1,7,-1)},[('counter',-.5,4,6,6.8)],clerk_back=(1,7.5),left=(-2.2,5),right=(.8,5))
def bank(L,c,t):
    """Counter in front of teller. Robbers staged across left, hero and right."""
    R.hall_room(L,9,14,4.8,'ffebc8',dado=(1,'659388'))
    R.plate(c,1.5,3.29,8.94,4,.76,'CITY BANK',TEAL)
    for x in (-5.6,4.8):
        K.window(L,'far',x,x+1.6,.65,3.5,8.95,t)
    for r,col in [(232,NAVY),(214,'aab1bb'),(181,'667488'),(146,'bccad1'),(60,NAVY),(45,GOLD)]:
        oval(c,685,548,r,r,col,5)
    for i in range(8):
        a=i*pi/4
        line(c,[(685+r*cos(a),548+r*sin(a)) for r in (49,129)],NAVY,13)
    K.chair(c,1,7.3,TEAL,wd=.64)
    f=L.front(B.zy(6))
    K.box3(f,-.5,4,6,6.8,0,.62,TEAL)
    K.box3(f,-.56,4.06,5.95,6.84,.62,.69,CREAM)
    for x in (.1,1.7,3.4):
        R.crest_at(f,x,.31,5.98,.17)
    R.planter(L.front(928),-3.91,6,1.35)
@LP.live('lp_bank',820)
def alarm(c,t,o):
    S.box(c,920,298,100,35,NAVY)
    oval(c,970,314,35,11,'ff4534' if sin(9*t)>0 else 'af252a',1)



P=Cam(286,3.75,1260)
LP.HIGH['lp_pool']={f'block{i+1}':((i-3)*2,8,.48,1) for i in range(7)}
@place('pool',P,(-1.7,5),(2,5.2),dict(blocks=(1200,753,1700),edge=(978,1035,1070)),
       floor=[box_floor(7,4.5,7.6)],edge=(0,7.38))
def pool(L,c,t):
    """LP.high block1..block7, facing away. Water begins at z=8.5."""
    R.hall_room(L,28,39,10,'b3e5e5',dado=(2,TEAL))
    for x in range(-18,18,6):
        K.window(L,'far',x,x+5,2.3,8.8,27.9,t)
    c=L.ctx["mid"]
    fquad(c,-7.6,7.6,8.4,26,'258ca8')
    fquad(c,-7,7,8.5,26,'47d5df')
    for i in range(-3,4):
        fquad(c,i*2-.078,i*2+.078,8.5,26,'309ab8')
        for j in range(68):
            z=8.6+j*.25
            for x in ([2*i-1,7] if i==3 else [2*i-1]):
                oval(c,*K.pt(x,.02,z),.135*K.pz(z),.064*K.pz(z),WHITE if j%4<2 else 'ed4b40',1)
        f=L.front(P.zy(7.85))
        K.box3(f,i*2-.25,i*2+.25,7.84,8.24,0,.4,CREAM)
        K.box3(f,i*2-.38,i*2+.38,7.72,8.38,.4,.48,TEAL)
        R.plate(f,i*2,.21,7.83,.36,.31,str(i+4))
    K.pennants(c,-10,10,13,3.6,sag=.6,size=.42)
@LP.live('lp_pool',792)
def ripples(c,t,o):
    for i in range(87):
        y=474+i*73%307
        x=1200+(i*53%121-60)*(y-286)/36
        line(c,[(x+j*7,y+3*sin(i+j+t*4)) for j in range(6)],WHITE,3,.62)



D=Cam(750,2,1380)
LP.HIGH['lp_balcony']={'girl':(0,10,5.75,1)}
@place('balcony',D,(-1,6),(1,6.5),dict(rail=(1200,205,850),lawn=(1100,987,1370)),
       {'bench':(3.9,7,-1)},lawn=(0,7))
def balcony(L,c,t):
    """extra bend=0..1 or rail=False for the fallen railing."""
    R.sky_layer(L,t,768)
    grass(c,1,60)
    K.facade(c,-13,13,12,13,'f4b88b',floors=4,trim=CREAM)
    for x in (-6,0,6):
        K.quad(c,x-1.2,x+1.2,5.75,8.1,11.96,TEAL)
        K.quad(c,x-1,x+1,5.87,8,11.9,'b1e1ea')
        K.box3(c,x-2,x+2,9.7,12,5.49,5.75,CREAM)
        if x:
            for j in range(11):
                K.quad(c,x-2+j*.4,x-1.94+j*.4,5.75,6.72,9.68,NAVY)
            K.quad(c,x-2,x+2,6.7,6.78,9.67,NAVY)
    for x in (-6,6):
        R.tree_round(c,x,9,4,8)
        R.bush(c,x,8,3,1)
    K.bench(L.front(D.zy(7.3)),3.9,7.3,2)
@LP.live('lp_balcony',300)
def railing(c,t,o):
    if o.get('rail',True):
        points=[]
        for j in range(13):
            x=915+j*47.5
            b=sin(j*pi/12)*o.get('bend',0)
            points.append((x+40*b,78+95*b))
            line(c,[(x,232),points[-1]],NAVY,8)
        line(c,[(915,232),(1485,232)],NAVY,9)
        line(c,points,'7e4b42',16)
    for j in range(7):
        oval(c,233+j*29+20*sin(t*3+j),450+(j*134+t*87)%534,11,5,'98b546',1)



V=Cam(1010,2,1250)
LP.HIGH['lp_tower']={'cradle':(0,35,25.6,1)}
@place('tower',V,(-3,11),(3,14),dict(cradle=(1200,172,580),landing=(1200,1030,1480)),
       floor=[box_floor(20,8,35)],props=dict(grip=(1278,166)),landing=(0,32))
def tower(L,c,t):
    """Ninth floor at 25.6 m. grip in plate pixels. Bucket spill on world time."""
    R.sky_layer(L,t,1024)
    skyline(c,1025,9,hh=(260,610))
    K.ground_band(c,1,400,'eee6d1','d9b69d')
    K.quad(c,-14,14,0,36,36,'37637f')
    for i in range(-6,6):
        for j in range(11):
            x=i*2.3
            y=j*3.2
            K.quad(c,x,x+2.23,y+.2,y+3.06,35.95,('96daeb','6cbaca','c2eff1')[(i+j//4)%3])
            poly(c,[K.pt(x+a,y+b,35.9) for a,b in ((0,3),(2.2,3),(0,.4))],WHITE,0,.3)
    K.door(c,0,35.88,4.6,3,TEAL,CREAM)
    for x in (-18,18):
        K.facade(c,x-4,x+4,32,13,'efb481',floors=4)
        R.tree_round(c,x,26,6)
    for x in (-10,10):R.planter(L.front(V.zy(19)),x,19,2)
    f=L.front(185)
    for x in (1123,1277):
        line(f,[(x,-10),(x,165)],INK,4)
    for x in range(1123,1278,22):line(f,[(x,130),(x,166)],NAVY,3)
    S.box(f,1114,161,172,13,GOLD,2,3)
    line(f,[(1122,130),(1278,130)],INK,5)
    S.box(f,1258,140,25,21,'dc5b42',4,2)
@LP.live('lp_tower',190)
def spill(c,t,o):
    for j in range(19):
        u=(j/19+t*.65)%1
        oval(c,1286+85*u+6*sin(j),150+264*u*u,3,5+5*u,'87edff',1)

