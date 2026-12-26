"""Finale plates and depth-sorted live painters. Import before stage lookup."""
from math import sin, cos, pi, exp
from random import Random
from functools import lru_cache
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,line,poly,grad,halo,label
import la_props as P

R=SL.R
cam=R.Cam(420,1.95,1080)
ink,ice,gold,white='121933','c7e4ff','ffca66','fffbed'
moves={}
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake

def register(name,points,seats,views,areas,lens=cam):
    key='lc_'+name
    floor=[[lens.world(x,y) for x,y in ((a,b),(d,b),(d,e),(a,e))] for a,b,d,e in areas]
    R.register(key,lens,{k:lens.world(*v) for k,v in points.items()},floor,(),
               {k:(*lens.world(*v),'front',.30) for k,v in seats.items()},
               framings=dict(wide=(1200,675,2400),**views))
    return R.stage(key)

def live(s,**opts):
    fn=moves.get(SL.parse(s.stage)[0])
    if fn: fn(s.put,opts.pop('t',s.u),**opts)

def dot(c,x,y,r,col,a=1):
    oval(c,x,y,r,r,col,0,a,False)

def star(c,x,y,r,a=1):
    halo(c,x,y,4*r,4*r,'ffcb72',.32*a)
    dot(c,x,y,r*1.6,'ffde8e',.42*a)
    dot(c,x,y,r,white,a)
    if r>5:
        for dx,dy in [(3*r,0),(0,4*r)]:
            line(c,[(x-dx,y-dy),(x+dx,y+dy)],white,1.8,.68*a)

def chair(c,x,y,w=312,col='ac354c',lens=cam):
    top=y-.30*lens.ppm(y)
    for i in (-1,1):
        rect(c,x+i*w*.32-12,top,24,y-top,ink)
    box(c,x-w/2,top-w*.77,w,w*.83,col,34,6)
    line(c,[(x-w*.39,top-w*.63),(x+w*.39,top-w*.63)],white,7,.36)
    box(c,x-w*.53,top,w*1.06,38,col,14,5)

def stairs(c,x,y,n,w,h):
    for i in range(n):
        box(c,x+i*w,y+i*h,w+5,(n-i)*h,'617895',2,3)
        rect(c,x+i*w,y+i*h,w+3,8,gold)
    for i in range(0,n,3):
        line(c,[(x+i*w,y+i*h),(x+i*w,y+i*h-188)],ink,14)
    line(c,[(x,y-188),(x+(n-1)*w,y+(n-1)*h-188)],gold,15)

@lru_cache(None)
def bowl():
    rng=Random(162)
    cells=[]
    for row in range(25):
        step=10+row*.64
        for i in range(int(2460/step)):
            x=i*step+rng.uniform(-3,3)
            if (x-1200)%(step*19)<step*1.3: continue
            y=242+row*13+(row//8)*27-114*((x-1200)/1200)**2+rng.uniform(-4,4)
            delay=.016+.984*(.46*abs(x-790)/1660+.26*(24-row)/24+.28*rng.random())
            cells.append((x,y,step*.32,rng.choice(('ee9573','ac7490','9299c0','fbd391','96767e','677499')),delay,rng.random(),row))
    return cells

SLOTS={f's{i}':(180+i*340,1150) for i in range(7)}
@register('stadium',dict(mic=(1200,1170),left=(480,1170),right=(1600,1170),
    deck=(920,1170),ladder=(1400,1170),top=(690,730),foot=(1740,1140),door=(1970,1140)),
    SLOTS,dict(medium=(1200,820,1590),close=(1200,661,850),high=(1200,510,1800),
    pitch=(1200,675,2400),row9=(1030,820,1610),row30=(1390,820,1610),
    steps=(1210,750,2100),screen=(1200,209,740)),
    [(0,1020,2400,1350),(610,705,1790,1165)])
def stadium(L,o):
    c=L.ctx['mid']
    grad(c,0,0,2400,1350,'080e29','454679')
    for x in (255,2145):
        rect(c,x-14,70,28,190,'657098')
        box(c,x-188,39,376,88,ink)
        for j in range(12):
            for k in range(2): dot(c,x-164+j*30,65+k*36,12,white)
        halo(c,x,84,490,235,gold,.6)
    for y in (189,320,451,582,692):
        pts=[(x,y-114*((x-1200)/1200)**2) for x in range(0,2401,40)]
        line(c,pts,'434976',23)
        line(c,pts,gold,4)
    for x,y,r,col,delay,q,row in bowl():
        if row>=16:
            oval(c,x,y+7,r*1.48,r,col,0,.58,False)
            dot(c,x,y-3,r,ink)
        dot(c,x,y,r*.83,col,.83)
    grad(c,0,710,2400,640,'315764','132b43')
    oval(c,1200,1050,990,223,'37596a',0,1,False)
    for x in (340,2060):
        line(c,[(1200+(x-1200)*.5,710),(x,1350)],ice,7,.4)
    halo(c,1200,960,1150,350,gold,.24)

def pot(c,t,high=False,blue=0):
    x,y,w,h=(1200,455,1110,437) if high else (1200,683,596,112)
    for side in (-1,1):
        box(c,x+w*side-90,y+25,180,94,'8293a8',28,8)
    oval(c,x,y+286,w,h*.68,'5a6983',7)
    grad(c,x-w,y,2*w,287,'d7ecff','576489',True)
    for u in (-.82,-.75,.62):
        rect(c,x+w*u,y,w*.04,280,white,.36)
    oval(c,x,y,w,h,'d6ebff',8)
    oval(c,x,y,w-29,h*.84,'8e3d2e',5)
    oval(c,x,y+8,w-47,h*.74,'d77238',0,1,False)
    rng=Random(28)
    for i in range(92):
        a=i*2.4+t*.035
        u=rng.random()**.5
        oval(c,x+(w-83)*cos(a)*u,y+7+h*.63*sin(a)*u,6+i%11,3+i%6,
             ('ffc465','ffd795','875334','93a557')[i%4],0,1,False)
    if blue: oval(c,x,y+8,w-47,h*.74,"2040a6",0,.86*blue,False)
    if high:
        box(c,566,1150,1268,210,'627b92',12,7)
        for j in range(16): rect(c,604+77*j,1170,36,170,'2f455f')
    else:
        for j in range(8): line(c,[(735,695+j*48),(835,695+j*48)],ice,14)
        for u in (727,843): box(c,u-9,646,18,426,gold,8,4)

def rows(c,t,row,cry,phones,spoons,free):
    grad(c,0,700,2400,650,'445378','182540')
    for i,(x,y) in enumerate(SLOTS.values()):
        chair(c,x,y)
        if i in free: continue
        k=i+row*27
        v=max(0,1-abs(spoons-.1-i*.115)*6) if spoons else 0
        lit=phones>(i+1)*.11
        rig=M.draw(c,'sofa',K.extra(k,'adult' if i%3 else 'teen'),t=t,
                   **A.on_seat(SL,'lc_stadium',f's{i}',K.extra(k,'adult' if i%3 else 'teen')),
                   over=dict(emo='cry' if cry>(i+.1)/8 else 'neutral',mouth=.08,
                             reach={'l':(-.13,-.23),'r':(.26,-.24-.46*max(v,int(lit)))}))
        hx,hy=rig['hands']['r']
        if lit:
            box(c,hx-24,hy-72,48,84,ink,9)
            star(c,hx,hy-58,15)
        elif v:
            line(c,[(hx,hy),(hx+24,hy-93)],ice,9)
            oval(c,hx+25,hy-99,14,23,white)
    box(c,0,1225,2400,130,ink)
    label(c,'ROW  '+str(row),1200,1286,58,gold)

def dock(c):
    grad(c,0,0,2400,1350,'29334c','889ac3')
    for y in range(0,970,64):
        for x in range(-160,2401,164): box(c,x+(y//64%2)*82,y,162,62,'554357',3,2)
    rect(c,0,968,2400,400,ice)
    box(c,1670,218,592,750,ink)
    label(c,'STAGE DOOR',1966,155,62,white)
    halo(c,1970,202,470,560,gold,.6)
    box(c,60,269,1020,635,'c34233',19,9)
    box(c,1080,457,411,453,'e55a36',40,9)
    box(c,1130,500,318,190,'465374',25,7)
    label(c,'TOMATO SOUP',570,557,108,white)
    for x in (326,1265):
        dot(c,x,919,118,ink)
        dot(c,x,919,60,'a7bfd9')

def arena(put,t,view='pitch',spoons=0,cry=0,phones=0,snow=1,screen='00:00',free=(2,3,4),rope=.28,mic=True,blue=0):
    def draw(c):
        if view=='door': return dock(c)
        rect(c,0,100,2400,620,ink,.32*cry+.38*phones)
        for x,y,r,col,delay,q,row in bowl():
            if phones>=delay:
                star(c,x,y-6,r*(.32+q**4*.81),min(1,(phones-delay)*90))
            elif spoons:
                v=max(0,1-abs(spoons-(.08+.52*x/2400+.3*(24-row)/24))*9)
                if v:
                    line(c,[(x,y),(x+5,y-21*v)],ice,2)
                    oval(c,x+5,y-21*v,3,5,white,0,1,False)
            if cry and row>=16 and q<cry:
                line(c,[(x-2,y),(x-2,y+6)],ice,1.8,.8)
        if phones>0: star(c,790,600,9)
        if phones>=.01: star(c,800,578,8)
        for y in (15,34): line(c,[(0,y),(2400,y+131)],ink,6)
        x=2400*rope
        box(c,x-41,15+131*rope,82,52,ink)
        dot(c,x,67+131*rope,22,'374361')
        dot(c,x,67+131*rope,10,'91ccef')
        box(c,904,45,592,309,ink,17,8)
        box(c,919,60,562,279,'262344',6,2)
        if callable(screen):
            c.save()
            c.rectangle(920,61,560,277); c.clip()
            screen(c)
            c.restore()
        elif screen: label(c,str(screen),1200,200,156,gold)
        if view in ('pitch','high'): pot(c,t,view=='high',blue)
        if view in ('row9','row30'): rows(c,t,int(view[3:]),cry,phones,spoons,free)
        if view=='mic' and mic:
            line(c,[(1350,1168),(1350,830),(1298,762)],ink,12)
            oval(c,1298,762,26,20,'374361')
            oval(c,1350,1168,68,11,ink)
        if view=='steps': stairs(c,640,730,12,100,37)
    put(0,draw)
    if snow: put(1400,lambda c:FX.snow(c,0,0,t,1350,2400,.34*snow,night=1))
moves['lc_stadium']=arena

def hills(c,dawn=False,shift=0,dawn_lift=0):
    grad(c,0,0,2400,960,*(['aabde7','ffcca1'] if dawn else ['101634','486694']))
    if dawn:
        halo(c,1680,380-dawn_lift,825,495,'ffcc82',1)
        dot(c,1680,380-dawn_lift,103,white)
    for i in range(2):
        pts=[(x,437+i*131+74*sin((x+shift*.14)/294+i*4)+30*sin(x/132)) for x in range(0,2420,20)]
        poly(c,pts+[(2400,1100),(0,1100)],(['a39bb3','796e8e'] if dawn else ['324574','1d335e'])[i],0,out=False)
        line(c,pts,ice,10,.68)
    for j in range(41):
        x=(j*149-shift)%2600-100
        y=733+52*sin(j*25)
        h=110+j%6*24
        for k in range(3):
            z=y-h+k*h*.22
            w=h*(.22+.047*k)
            poly(c,[(x-w,z+h*.46),(x,z),(x+w,z+h*.46)],'263951',1)
            line(c,[(x-w,z+h*.46),(x,z),(x+w,z+h*.46)],ice,5,.7)

def train_tail(c,u):
    if u<.64:
        s=(1-u/.65)**2
        c.save()
        c.translate(1530+490*s,608+545*s)
        c.scale(s,s)
        box(c,-360,-830,720,783,'983743',106,14)
        box(c,-328,-725,656,431,ink,64,9)
        for x in (-290,24):
            box(c,x,-672,266,305,'536587',33,7)
            line(c,[(x+44,-490),(x+192,-640)],ice,21,.24)
        rect(c,-353,-270,706,19,gold)
        box(c,-208,-115,416,115,'1c2239',19)
        for x in (-246,246):
            dot(c,x,-188,66,ink)
            halo(c,x,-188,192,192,'ff1a23',1)
            dot(c,x,-188,46,'ff3932')
            dot(c,x,-188,22,'ffe1bc')
        c.restore()
    else:
        for i in range(25):
            x=1505+((u-.64)/.36)*1280-i*14
            if 1510<x<2380:
                y=575-104*sin((x-1500)/402)
                if i>=23:
                    halo(c,x,y,37,37,'ff3321',1)
                    dot(c,x,y,6,'ff4435')
                else: star(c,x,y,3.7)

@register('station',dict(near_l=(990,1220),near_r=(1410,1220),left=(790,1200),right=(1220,1200),edge=(1390,1000),lamp=(700,1210),
    first=(260,1062),last=(960,792)),dict(bench=(470,1070),end=(815,1070)),
    dict(medium=(946,790,1550),close=(486,743,880),high=(1200,675,2400),
         hill=(1910,495,965),clock=(620,235,800),stairs=(940,738,1860)),
    [(0,1130,1600,1350),(1000,865,1440,1130),(200,785,1030,1080)])
def station(L,o):
    platform(L.ctx['mid'],0)

def platform(c,t,depart=0,clock='19:59',sunrise=False,view='wide',snow=1,parked=False,sleeping=False):
    if view=="high": return overlook(c,t,"station",sunrise=sunrise,snow=snow)
    hills(c,sunrise,dawn_lift=95*min(1,t/2.5)-68 if sleeping else 0)
    poly(c,[(0,750),(1530,608),(2400,823),(2400,1350),(0,1350)],'8297b9')
    for i in range(15):
        d=((i+1)/15)**2
        line(c,[(1530+70*d,608+742*d),(1530+1320*d,608+742*d)],'48597a',24*d)
    for x in (1740,2730):
        line(c,[(1530,608),(x,1350)],ink,20)
        line(c,[(1530,608),(x,1350)],ice,7)
    train_tail(c,depart)
    poly(c,[(0,697),(1500,603),(1670,1350),(0,1350)],'f6e2d1' if sunrise else 'b3cae4')
    for y in (763,922,1160):
        line(c,[(0,y),(1520+(y-600)*.21,y)],'657a9f',4,.52)
    line(c,[(1460,611),(1588,1350)],gold,24)
    if parked:
        schoolbus(c,470 if sleeping else 680,716,80)
        if sleeping:
            c.save()
            c.translate(470+310*80/180,716)
            c.scale(80/180,80/180)
            c.rectangle(-83,-439,166,130)
            c.clip()
            M.draw(c,'idle','GUS',0,-157,scale=.61,over={'blink':1,'face_roll':.33,'lean':.08,'mouth':.08})
            line(c,[(43,-305),(78,-360)],ink,12)
            c.restore()
        else:M.draw(c,'idle','GUS',1170,721,scale=80/K.PPM)
    for i in range(3):
        x,y,s=1340-i*i*274,726+i*i*75,.24+i*i*.19
        rect(c,x-17*s,y-879*s,34*s,879*s,ink)
        box(c,x-112*s,y-915*s,224*s,74*s,white,14*s)
        halo(c,x,y-860*s,480*s,560*s,'ffbb58',.81)
    line(c,[(246,97),(859,97)],ink,32)
    box(c,385,91,477,178,ink,17,7)
    label(c,clock,623,182,116,gold)
    if view=='stairs':
        c.save(); c.translate(1240,0); c.scale(-1,1)
        rect(c,240,1088,782,268,"657a9f")
        stairs(c,240,792,10,78,30)
        c.restore()
    else:
        for x in (310,943): box(c,x,962,43,111,ink)
        for j in range(4): box(c,239,745+j*53,802,49,'ad623c',10,4)
        box(c,216,970,850,44,'dc9356')
        line(c,[(250,745),(1027,745)],white,12)
        halo(c,616,953,611,305,gold,.27)
    if snow: FX.snow(c,0,0,t,1350,2400,snow*.65,night=not sunrise)

def departure(put,t,**opts):
    put(0,lambda c:platform(c,t,**opts))
moves['lc_station']=departure

@register('train',dict(near_l=(990,1220),near_r=(1410,1220),left=(540,1240),right=(1840,1240),aisle=(1200,1270)),
    dict(omar=(997,1145),walter=(1403,1145),spare=(2100,1145)),
    dict(medium=(1200,810,1540),close=(1000,727,796),high=(1200,675,2400),window=(1220,467,1130)),
    [(0,1200,2400,1350),(0,960,715,1200)])
def coach(L,o):
    carriage(L.ctx['mid'],0)

def carriage(c,t,view='wide',stop=False,sunrise=False,speed=550,snow=1):
    if view=='high': return overlook(c,t,'train',speed*t,sunrise,snow,stop)
    grad(c,0,0,2400,1350,'e6c79f' if sunrise else 'ada0a7','615d76')
    rect(c,0,1012,2400,338,'443e56')
    for x in range(-800,3800,230):
        line(c,[(1200+(x-1200)*.66,1013),(x,1350)],'656075',3)
    for x in (-720,602,1924):
        box(c,x,171,1196,613,ink,64,6)
    c.save()
    for x in (-720,602,1924):
        c.new_sub_path()
        for a,b,r in [(x+1124,243,-.5),(x+1124,712,0),(x+72,712,.5),(x+72,243,1)]:
            c.arc(a,b,40,r*pi,(r+.5)*pi)
        c.close_path()
    c.clip()
    hills(c,sunrise,0 if stop else t*speed)
    if stop:
        rect(c,0,627,2400,200,ice)
        for x in (341,1070,1980):
            rect(c,x,285,18,380,ink)
            box(c,x-66,269,150,34,white)
            halo(c,x,276,234,268,gold,.75)
        box(c,1290,426,348,230,'975650')
        poly(c,[(1250,437),(1450,324),(1680,437)],white)
        for x in (1310,1440,1530): box(c,x,479,63,97,gold)
    else:
        for i in range(4):
            x=(i*910-speed*t*2.3)%3640
            rect(c,x,100,26,690,'263247')
    FX.snow(c,0,100,t,750,2400,snow,night=not sunrise)
    for x in range(-400,2600,488):
        poly(c,[(x,750),(x+300,172),(x+389,172),(x+89,750)],white,0,.09,False)
    c.restore()
    for x in (517,1839):
        rect(c,x,130,45,852,'584862')
        for j in range(3): box(c,x+6,453+j*23,33,9,ice,2)
    rect(c,0,0,2400,95,'473650')
    for x,col in ((232,'996141'),(480,'6a3642'),(1750,'535952')):
        box(c,x+55,7,96,69,ink)
        box(c,x,29,224,94,col,20)
        for j in (25,173): rect(c,x+j,29,18,94,'e2bd7c')
    box(c,-10,111,2420,33,'877884')
    box(c,800,107,800,30,white)
    halo(c,1200,107,930,382,gold,.45)
    for x in (997,1403,2100):
        chair(c,x,1145,384,'824258')
        for j in range(3): line(c,[(x-157,819+j*45),(x+157,819+j*45)],'592d49',6)
        box(c,x-161,694,322,109,'f1dabe',16,4)
    for x in (759,1641,1862,2338):
        box(c,x,953,35,192,ink)
        box(c,x-24,923,83,43,'ae8467')

def rail(put,t,**opts):
    put(0,lambda c:carriage(c,t,**opts))
moves['lc_train']=rail

def ribbon(c,x,y,w):
    pts=[(x+w*i/60,y+64*abs(sin(i*pi/20))) for i in range(61)]
    line(c,pts,'558267',18)
    for u,v in pts[::3]:
        for j in range(5): dot(c,u+12*cos(j*1.257),v+12*sin(j*1.257),10,'ffecdc')
        dot(c,u,v,8,'ed9966')

def schoolbus(c,x,y,p,travel=0,wedding=False,riders=()):
    c.save()
    c.translate(x,y)
    c.scale(p/180,p/180)
    c.save()
    with cam.on():
        c.translate(-1200,-cam.zy(6))
        P.school_bus(c,0,6)
    c.restore()
    for u in (-558,504):
        for j in range(6):
            a=travel/(.48*p)+j*pi/3
            dot(c,u+31*cos(a),-86+31*sin(a),7,'464354')
    for who,j in zip(riders,(5,4,3,2)):
        cx=-900+(j*1.15+.975)*180
        c.save()
        c.rectangle(cx-83,-439,166,130); c.clip()
        over={}
        if wedding and who in ('GUS','BELL'):
            from lc_people import wardrobe
            over=wardrobe(who,'wedding')
        M.draw(c,'idle',who,cx,-157,scale=.61,over=over)
        rect(c,cx-83,-439,166,130,ice,.12)
        c.restore()
    if wedding: ribbon(c,-849,-515,1450)
    c.restore()

@register('bus',dict(near_l=(990,1220),near_r=(1410,1220),left=(966,1180),right=(1426,1180),door=(1740,1110),curb=(320,1110)),
    dict(driver=(612,1145),passenger=(1788,1145),guest=(2160,1145)),
    dict(medium=(1200,811,1620),close=(605,703,864),high=(1200,675,2400),
         window=(1430,667,762),aisle=(1200,800,1200)),
    [(790,840,1590,1350),(0,1080,2400,1350)])
def bus(L,o):
    cabin(L.ctx['mid'],0)

def road(c,t,state,distance,snow):
    race=state=='racing'
    if race: hills(c,False,distance)
    if not race:
        grad(c,0,0,2400,720,'79b7d8','ffe1ae')
        for i in range(12):
            x=(i*243-distance)%2916-240
            y=682-i%3*41
            rect(c,x,y-192,217,244,'b76b4d' if i%2 else 'dfa255')
            poly(c,[(x-10,y-192),(x+104,y-287),(x+227,y-192)],'66364a')
            for j in range(3): box(c,x+18+69*j,y-145,42,83,'ffe6a6')
    rect(c,0,719,2400,631,ice if race else 'd5b68b')
    grad(c,0,812,2400,538,'394359','697189')
    for i in range(6):
        rect(c,(i*512-distance*1.5)%3072-420,1180,261,20,white)
    if snow: FX.snow(c,0,0,t,1350,2400,snow,wind=-.44,night=race)

def cabin(c,t,state='normal',distance=0,snow=0,door=0):
    road(c,t,state,distance,snow)
    poly(c,[(0,0),(2400,0),(1650,272),(750,272)],'d4a15d')
    for d in (-1,1):
        line(c,[(1200+d*510,0),(1200+d*258,272)],white,23)
        for i in (0,1,2,3):
            x=1200+d*(450+250*i)
            y=269-i*77
            line(c,[(x,y),(x,786+i*52)],ink,44)
        for y,z in ((271,37),(742,857)):
            line(c,[(1200+d*440,y),(1200+d*1200,z)],'8d5239',44)
    for d in (-1,1):
        c.save()
        c.translate(1200+470*d,239)
        c.scale(-d*(1-.89*door),1)
        box(c,0,0,470,611,'eaa841',16)
        box(c,49,88,352,370,'526481',21)
        c.restore()
    box(c,910,55,580,124,ink,35)
    box(c,925,67,550,99,'8598ac',26)
    line(c,[(1040,154),(1140,78)],white,21,.31)
    rect(c,0,830,2400,520,'483c41')
    for d in (-1,1):
        line(c,[(1200+d*152,830),(1200+d*503,1350)],'c28c58',10)
        for i in range(3):
            x=1200+d*(354+i*170)
            w=315+i*85
            box(c,x-w/2,590+64*i,w,305,'874536',42)
            box(c,x-w*.26,610+64*i,w*.52,42,'dda46d',12)
    for x in (612,1788,2160):
        chair(c,x,1145,359,'69443d')
    if state=='wedding': ribbon(c,49,116,2302)

def drive(put,t,view='inside',state='normal',distance=None,snow=None,riders=(),wheel=True,door=0):
    race=state=='racing'
    if distance is None: distance=t*1210 if race else 0
    if snow is None: snow=int(race)
    def draw(c):
        if view=='high': return overlook(c,t,'bus',distance,not race,snow)
        if view=='outside':
            road(c,t,state,distance,snow)
            schoolbus(c,1180,1030,210,distance,state=='wedding',riders)
            if race:
                for x in (529,1768):
                    for j in range(28):
                        u=(distance/380+j*.38196)%1
                        dot(c,x-49-210*u,1022-72*sin(u*pi)*(1+j%3*.42),4+j%9,ice,1-u)
                halo(c,2210,831,330,165,gold,.94)
                FX.snow(c,0,0,t,1350,2400,.4*snow,wind=-.76,night=1)
        else: cabin(c,t,state,distance,snow,door)
    def dashboard(c):
        box(c,0,1105,899,245,'283142',28,6)
        rect(c,592,952,40,164,ink)
        for j in range(3):
            a=j*2*pi/3+.09*sin(distance/140)
            line(c,[(612,951),(612+146*cos(a),951+127*sin(a))],ink,21)
        line(c,[(612+146*cos(i*pi/32),951+127*sin(i*pi/32)) for i in range(65)],ink,24)
        dot(c,612,951,46,'475165')
        for x in (141,269,397):
            dot(c,x,1212,54,ink)
            line(c,[(x,1212),(x+25,1181)],gold,6)
    put(0,draw)
    if view not in ('outside','high') and wheel and state!='wedding': put(1390,dashboard)
moves['lc_bus']=drive

def overlook(c,t,kind,distance=0,sunrise=False,snow=0,stop=False):
    """Upper footbridge or ceiling reverse. People walk on the near landing/aisle."""
    if kind=='station':
        grad(c,0,0,2400,1350,'485373','94add2')
        for j in range(21):
            y=10+j*43
            w=165+y*.43
            line(c,[(1200-w,y),(1200+w,y)],ink,12+y*.018)
        for d in (-1,1):
            line(c,[(1200+d*120,0),(1200+d*452,907)],ice,15)
            poly(c,[(1200+d*241,0),(1200+d*741,910),(1200+d*1200,910),(1200+d*1200,0)],'dae6f0')
            line(c,[(1200+d*286,0),(1200+d*815,910)],gold,25)
        rect(c,0,830,2400,520,'eedfd1' if sunrise else 'a4bddd')
        for x in range(0,2401,240): line(c,[(x,633),(x,850)],ink,18)
        rect(c,0,612,2400,29,ink)
        rect(c,0,610,2400,9,white)
        for x in (160,2240):
            halo(c,x,610,522,482,gold,.66)
            box(c,x-76,570,152,59,white)
        FX.snow(c,0,0,t,1350,2400,snow,night=not sunrise)
        return
    railcar=kind=='train'
    if not railcar and sunrise: road(c,t,"normal",distance,0)
    else: hills(c,sunrise,0 if stop else distance)
    FX.snow(c,0,0,t,1350,2400,snow,night=not sunrise)
    trim='805877' if railcar else 'd98c36'
    poly(c,[(809,0),(1591,0),(2460,1350),(-60,1350)],'50465a')
    for d in (-1,1):
        for y in range(0,1300,170):
            x=1200+d*(392+y*.64)
            line(c,[(x,y),(1200+d*1200,y-200)],ink,23)
        line(c,[(1200+d*390,0),(1200+d*1260,1350)],trim,74)
        line(c,[(1200+d*88,0),(1200+d*594,1350)],gold,6)
    for i in range(5):
        y=28+i*115+i*i*32
        w=198+y*.34
        for d in (-1,1):
            x=1200+d*(251+y*.63)
            poly(c,[(x-w*.44,y),(x+w*.44,y),(x+w*.5,y+w*.33),(x-w*.5,y+w*.33)],trim,6)
            box(c,x-w*.5,y+w*.29,w,w*.29,'5d3044' if railcar else '723c2d',17)
            box(c,x-w*.51,y+w*.24,w*1.02,w*.12,'f8d9b1' if railcar else 'ae6953',15)
