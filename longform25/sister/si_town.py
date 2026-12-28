"""Port Gladys. Import before resolving stages. Queue live(scene) once."""
from math import sin,cos,pi
from random import Random
from filmkit.lib import SL,K
import la_nature as N
import la_props as P
from la_core import box,rect,line,poly,halo,oval,grad,label,plant
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,gold,berry,green='32334d','fff3d5','ffc553','b74657','157174'
actions={}
def stage(name,points,zones,views,chair=None,cam=R.Cam(405,2.55,1120)):
    key='si_'+name
    def register(fn):
        floors=[[cam.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]] for a,b,d,e in zones]
        seats={'chair':(*cam.world(*chair),'front',.30)} if chair else {}
        R.register(key,cam,{k:cam.world(*v) for k,v in points.items()},floors,[],seats,framings=views)
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        @S.stage(key,native=True,info=name)
        def draw(L,o):
            c=L.ctx['mid']
            tod=o['tod']
            fn(c,tod,o['variant'])
            if chair:
                seatcam=R.Cam(405,2.97,1120) if name=='steps' else cam
                with seatcam.on(): P.chair(c,*seatcam.world(*chair),col='d88655',wd=.55)
            if tod in ('night','red','storm','dusk','sunrise'):
                rect(c,0,0,2400,1350,*dict(night=('101743',.48),red=('291832',.38),storm=('48476a',.27),dusk=('fa7446',.17),sunrise=('ffbeda',.09))[tod])
        return fn
    return register

def live(s,t=None,**opts):
    key,tod,v=SL.parse(s.stage)[:3]
    if key in actions: actions[key](s.put,s.u if t is None else t,tod,v,**opts)

def patch(c,p,col,a=1):
    poly(c,p,col,0,a,False)

def dot(c,x,y,r,col,a=1):
    oval(c,x,y,r,r,col,0,a,False)

def sky(c,tod,h=690):
    N.sky_grad(c,0,h+80,tod)
    halo(c,1480,205,430,430,'fff3b0',.54)
    dot(c,1480,205,80,cream)
    for i in range(5):
        N.cumulus(c,i*562,310+112*sin(i*4),660,143,tod,35+i,.88)

def cone(c,x,y,w,h):
    c.save()
    c.translate(x,y)
    c.scale(w/1000,h/600)
    patch(c,[(-1000,600),(-640,470),(-360,274),(-205,102),(-131,0),(125,0),(255,165),(543,395),(1000,600)],'57527d')
    for i in range(-8,9):
        u=i*15
        b=i*104
        patch(c,[(u,0),(u+22,25),(b*.56+34,327),(b+130,600),(b,600),(b*.42,337)],['78729a','686392','454576','9790ac'][i%4])
    patch(c,[(-1000,600),(-540,487),(-361,424),(-432,492),(-47,408),(233,506),(391,463),(1000,600)],'37838a')
    oval(c,0,1,132,18,'392e4d',4)
    c.restore()

def house(c,x,y,w,h,i=0,night=False):
    wall=['ffa2a2','ffd2b9','ef8497','ffb3bd'][i%4]
    c.save(); c.rectangle(x,y,w,h); c.clip()
    rect(c,x,y,w,h,wall)
    rect(c,x,y,w*.12,h,'753769',.24)
    for j in range(int(h/(w*.45))+1):
        for k in range(2):
            a=x+w*(.19+.42*k)
            b=y+w*(.11+.45*j)
            box(c,a,b,.24*w,.29*w,cream,w*.04,2)
            box(c,a+w*.025,b+w*.02,.19*w,.245*w,gold if night else '346581',w*.03,1)
            rect(c,a+w*.11,b+w*.02,w*.015,w*.25,cream)
            rect(c,a,b+w*.13,w*.22,w*.015,cream)
            rect(c,a-.038*w,b+.27*w,.31*w,.04*w,berry)
            if w>300:
                for n in range(9):
                    dot(c,a+n*w*.03,b+.255*w+sin(n*5)*10,15,green)
                    dot(c,a+n*w*.03,b+.235*w+sin(n*5)*10,7,cream if n%2 else 'fa396e')
    c.restore()
    poly(c,[(x-12,y),(x+w*.18,y-w*.14),(x+w*.86,y-w*.14),(x+w+12,y)],berry)
    line(c,[(x-10,y),(x+w+10,y)],cream,max(4,w*.028))

def road(c,x,y,w,h,hot=False):
    # A switchback widening towards the quay.
    pts=[]
    for i in range(101):
        u=i/100
        pts.append((x+w*((.12+.28*u)*sin(13*u)-.53*u),y+h*u,9+80*u*u))
    for k,col in [(1.65,'548578'),(1.15,ink),(1,cream),(.82,'ff5924' if hot else 'af7e77')]:
        for (a,b,r),(d,e,q) in zip(pts,pts[1:]):
            line(c,[(a,b),(d,e)],col,k*q)
            dot(c,d,e,k*q/2,col)
    for i in range(1,100,4):
        line(c,[p[:2] for p in pts[i:i+3]],gold,max(2,pts[i][2]*.08))

def bay(c,tod,h=584):
    sky(c,tod,h)
    cone(c,775,h-min(421,h-85),738,min(441,h-65))
    N.sea(c,h,1350,tod,sun_x=1510)
    shore=[(0,h-23),(1080,h-46),(1520,h+24),(1610,h+74),(1390,h+115),
           (1260,h+194),(1510,h+302),(1830,h+372),(2400,h+499),(2400,1400),(0,1400)]
    patch(c,shore,ink)
    patch(c,[(x,y-20) for x,y in shore],'579486')
    for j in range(5):
        w=68+j*28
        for i in range(int([1220,1400,1150,1240,1660][j]/w)):
            house(c,i*w,h-94+j*59+24*sin(i*4+j),w+5,w*1.5,i+j,tod in ('night','red'))
    road(c,775,h-195,660,520,tod=='red')
    for i in range(6):
        x,y=1580+(i*317)%800 if h!=584 else 1960+(i*163)%380,h+84+(i*97)%226
        if h==584 and i>2:continue
        if x<1710 and y<h+150:continue
        a=.52+(y-h)/460
        poly(c,[(x-61*a,y),(x+61*a,y),(x+36*a,y+20*a),(x-32*a,y+20*a)],berry if i%2 else green)
        line(c,[(x,y),(x,y-95*a)],ink,4)
        patch(c,[(x-4,y-88*a),(x-4,y-6),(x-48*a,y-6)],cream)
        line(c,[(x-43*a,y+26*a),(x+54*a,y+26*a)],cream,4,.75)

def tread(c,x,y,w,h):
    box(c,x,y,w,h+6,'b97876',3,2)
    rect(c,x,y,w,h*.49,'ffe2b2')
    line(c,[(x,y+h*.49),(x+w,y+h*.49)],cream,5)
    for i in range(int(w/240)):
        rect(c,x+i*240+75,y+h*.55,3,h*.44,ink,.32)

STAIRS=[(555+78*i,1046-29*i) for i in range(24)]
@stage('steps',dict(hero=(1000,1060),friend=(1400,1060),left=(665,1060),right=(1610,1060),**{f"step{i}":p for i,p in enumerate(STAIRS)}),
       [(523,1033,1690,1084)]+[(x-38,y-8,x+38,y+8) for x,y in STAIRS],
       dict(low=(1170,895,1530),high=(1150,677,2340),side=(1320,645,2160),poster=(1200,675,2400),strip=(1000,1010,530)),(454,1065),R.Cam(-20000,95,1120))
def steps(c,tod,v):
    high=v=='high'
    lit=tod in ('night','red')
    bay(c,tod,290 if high else 584)
    if v=='side':
        house(c,-122,235,480,900,2,lit)
        rect(c,0,1050,520,340,'ab6869')
        tread(c,-10,1040,526,48)
        for i,(x,y) in enumerate(STAIRS):
            rect(c,x-39,y,80,1360-y,'ae696a')
            tread(c,x-39,y-7,78,29)
            for j in range(2,16,2):
                rect(c,x-39,y+j*29,79,3,'79485a',.35)
            if i%3==0:line(c,[(x,y-8),(x,y-120)],ink,9)
        for dy,col,w in [(120,ink,15),(125,gold,5)]:
            line(c,[(555,1046-dy),(2427,350-dy)],col,w)
        for x in (1020,1490,1960):
            y=1030-(x-1020)*.37
            box(c,x,y,350,800,'844c5d',175,6)
            box(c,x+26,y+28,298,740,'593853',149,5)
        return
    top=544 if high else 378
    if not high:
        # White school and open belfry on the ridge.
        box(c,992,255,356,145,'fffdf3',5,4)
        poly(c,[(967,256),(1169,184),(1370,256)],berry)
        box(c,1122,113,94,108,cream)
        box(c,1134,128,70,81,ink,28)
        poly(c,[(1106,114),(1169,56),(1232,114)],green)
        dot(c,1169,185,8,gold)
        dot(c,1169,159,20,gold)
        patch(c,[(1150,156),(1188,156),(1198,181),(1140,181)],gold)
        for x in [1020,1070,1235,1285]:
            box(c,x,291,34,56,green)
            rect(c,x+14,291,5,56,cream)
        box(c,1133,284,72,101,'6b4154',30)
        dot(c,1188,340,5,gold)
    # The flight broadens towards the viewer. Its top planes dominate on descent.
    def edge(u,d):
        return 1170+132*sin(8*u)*(1-u)+d*(74+1030*u**1.45),top+(1400-top)*u
    for i,u in enumerate((.06,.15,.28,.43,.62,.84,1)):
        for d in (-1,1):
            x,y=edge(u,d)
            w=125+560*u
            h=w*(.84 if d==1 else 1.33)
            if high:h*=.59
            else:h*=.34 if d<0 else .54
            house(c,x-(w if d<0 else 0)-d*14,y-h*.69,w,1450,i+(d==1),lit)
    for i in range(52):
        u=(i/52)**2.35
        z=((i+1)/52)**2.35
        mid=u+(z-u)*(.86 if high else .46)
        for a,b,col in [(u,mid,'ffdeb5'),(mid,z,'b67878')]:
            patch(c,[edge(a,-1),edge(a,1),edge(b,1),edge(b,-1)],col)
        line(c,[edge(mid,-1),edge(mid,1)],cream,1+5*u)
        for d in (-1,1):
            line(c,[edge(u,d),edge(z,d)],ink,3+20*u)
            line(c,[edge(u,d),edge(z,d)],gold,1+9*u)
        for d in (-.6,0,.6):
            line(c,[edge(mid,d),edge(z,d)],ink,1+3*u,.4)
    rect(c,0,1017,2400,360,'b67878')
    for i in range(4):
        tread(c,-4,1017+i*96,2410,96)
    N.palm(c,144,996,3,142,lean=.25)
    for x,y in [(182,1120),(1910,1150),(2190,1230)]:
        plant(c,x,y,1.55)
        for j in range(18):
            dot(c,x+sin(j*4)*101,y-235+cos(j)*51,18,'ff527f' if j%3 else cream)

def breeze(put,t,tod,v,wind=1):
    def birds(c):
        for i in range(4):
            x=1100+(i*108+t*39*wind)%600
            y=142+49*sin(i*4+t*.5)
            line(c,[(x-18,y),(x,y+8+7*sin(t*5+i)),(x+18,y)],ink,5)
    put(0,birds)
actions['si_steps']=breeze

def lava(t,level=1,top=985,bottom=1350):
    """Cairo painter. Surface rises from bottom to top."""
    def paint(c):
        if level<=0:return
        h=(bottom-top)*min(1,level)
        y=bottom-h
        c.save()
        c.rectangle(0,y,2400,h); c.clip()
        grad(c,0,y,2400,h,'ffeb77','ed3d14')
        rng=Random(117)
        for i in range(12):
            z=i/11
            b=y+z*h+rng.uniform(-.026,.026)*h
            for j in range(9):
                x=(j*370+rng.uniform(-150,150)+170*sin(i*17)+t*(12+19*z))%3330-430
                r=rng.uniform(135,256)
                pts=[(x+cos(k*pi/4)*r*rng.uniform(.75,1.16),
                      b+sin(k*pi/4)*h*rng.uniform(.032,.068)) for k in range(8)]
                poly(c,pts,'af3021',6,1,False)
                line(c,pts+[pts[0]],'ffda4a',5+2*sin(i+j+t))
                patch(c,[(x+(a-x)*.87,b+(d-b)*.76) for a,d in pts],'522637')
                line(c,[pts[1],(x+23,b),(x-46,b+3)],'ff6920',3)
        c.restore()
        halo(c,1200,y,1710,240,'ff7720',.46)
    return paint

def heat(put,t,level,top):
    if level<=0:return
    put(20,lava(t,level,top))
    def glow(c):
        halo(c,1200,1130,2100,800,'ff8426',level*(.34+.035*sin(t*3)))
    put(2000,glow)

streetcam=R.Cam(-300,6.4,1200)
@stage('town',dict(hero=(960,1195),friend=(1440,1195),roof=(365,458),lamp=(810,576),
                   bus=(1410,676),statue=(2070,594),wrong=(310,1240),safe=(1880,1240),counter=(300,1010),front=(1710,1220)),
       [(20,1110,2380,1335),(10,448,581,476),(750,570,870,586),(1040,664,1710,686),
        (2010,588,2130,610),(30,990,568,1030)],
       dict(low=(1150,940,1450),route=(1200,675,2400),bakery=(558,852,1116),cake=(670,994,1130)),
       (2250,1050),streetcam)
def town(c,tod,v):
    sky(c,tod,890)
    cone(c,1310,162,1140,690)
    rect(c,545,840,1300,175,'609087')
    for i in range(14):
        if i in (3,4,5):continue
        house(c,182*i,626+sin(i*7)*68,190,405,i,tod in ('night','red'))
    patch(c,[(545,565),(827,620),(1094,575),(1094,1012),(545,1012)],'609087')
    house(c,542,622,165,341,1,tod=='night')
    road(c,1310,347,680,521,tod=='red')
    patch(c,[(942,840),(1009,855),(755,1010),(544,1010)],'af7e77')
    house(c,800,777,295,235,2,tod=='night')
    house(c,1810,314,672,770,3,True)
    grad(c,0,1010,2400,400,'a58188','ebba99')
    for x in range(-2200,4800,380):
        line(c,[(1200+(x-1200)*.28,1010),(x,1360)],cream,4,.39)
    for y in [1030,1085,1170,1290]:rect(c,0,y,2400,6,ink,.24)
    house(c,-85,458,651,587,0)
    rect(c,0,453,585,24,cream)
    box(c,-14,483,565,110,green)
    label(c,'BAKERY',268,554,74,cream)
    box(c,0,646,530,385,'51344b')
    for i in range(11):
        box(c,i*51,603,52,98,cream if i%2 else berry,19,2)
    for j in range(2):
        rect(c,22,774+j*90,486,13,'d58c55')
        for i in range(6):
            x,y=66+i*78,752+j*90
            oval(c,x,y,34,21,'eca951')
            for n in [-13,0,13]: line(c,[(x+n-5,y-13),(x+n+2,y-4)],cream,5)
    for x in (810,2340):
        box(c,x-18,600,36,455,ink)
        box(c,x-45,981,90,82,green)
        box(c,x-47,591,94,125,gold)
        for j in (-37,0,37):rect(c,x+j,595,7,119,ink)
        box(c,x-67,576,134,23,green)
        halo(c,x,650,146,165,'ffd661',.53)
    box(c,1920,850,300,220,'827686')
    for y in (850,1023):box(c,1895,y,350,47,'d7b19b')
    label(c,'1927',2070,954,52,cream)
    # Bronze harbour captain, sou'wester and telescope
    poly(c,[(1977,850),(2010,697),(2128,697),(2170,850)],green)
    dot(c,2070,664,62,'43928a')
    box(c,2015,594,110,49,green,20)
    box(c,1993,630,154,18,'255763')
    line(c,[(2020,743),(1972,717),(2002,665)],green,39)
    box(c,1880,649,161,32,'5c9c89')
    box(c,1875,640,24,51,green)
    for y in (749,785,821):dot(c,2070,y,7,gold)

def front(t,x):
    """Painter for c07_n1. Advance the nose from x=550 to 1370."""
    def paint(c):
        tip=max(550,min(1370,x))
        p=(tip-550)/820
        y=970+530*p**1.55
        r=40+135*p
        halo(c,620,893,472,448,'ff6c12',.49+.07*sin(t*4))
        halo(c,tip,y-100,600,615,'ff7415',.36+.2*p)
        # Round the bakery corner before spilling towards the camera.
        c.save()
        c.move_to(508,945)
        c.curve_to(530+107*p,915,tip-r*.36,y-r*.72,tip+r*.51,y-r*.48)
        c.curve_to(tip+r*1.4,y-r*.25,tip+r*1.24,y+r*.52,tip,y+r*.51)
        c.curve_to(tip-r*1.34,y+r*.6,614,1076,508,1002)
        c.close_path()
        c.set_line_join(1)
        for w,col in [(34,'873044'),(27,'ff5521'),(14,'ffdf46')]:
            c.set_source_rgb(*(int(col[j:j+2],16)/255 for j in (0,2,4)))
            c.set_line_width(w)
            c.stroke_preserve()
        c.clip()
        rect(c,400,850,1300,790,'ff8a19')
        lava(t,1,898,1530)(c)
        halo(c,tip,y+5,r*1.4,r*.74,'ffad19',.8)
        c.restore()
        # Pot skids on contact and tips in the direction of travel.
        q=max(0,p-.43)
        c.save()
        c.translate(1020+972*q,1126+530*(max(.43,p)**1.55-.43**1.55))
        c.rotate(min(.62,q*2)+.04*sin(t*9)*min(1,20*q))
        oval(c,0,0,67,12,ink,0,.45,False)
        for i in range(7):
            a=(i-3)*19
            b=-117-42*cos(i*5)
            line(c,[(0,-52),(a,b)],green,7)
            dot(c,a,b,17,cream if i%2 else 'ff5484')
            dot(c,a,b,6,gold)
        poly(c,[(-49,-69),(49,-69),(35,0),(-35,0)],'da6044')
        box(c,-55,-80,110,23,'ffa867',6)
        c.restore()
    return paint

def street(put,t,tod,v,party=None,level=None,bus_x=1410,cake=None,wind=1,front_x=None):
    party=v=='party' if party is None else party
    level=float(v=='lava') if level is None else level
    def bus(c):
        c.save()
        c.translate(bus_x,1082); c.scale(88/180,140/180)
        with streetcam.on():
            c.translate(-1200,-streetcam.zy(1200/180))
            P.school_bus(c,0,1200/180)
        c.restore()
        for x in (bus_x-273,bus_x+246):
            for radius,color in ((70,ink),(39,"bfc2cb"),(12,ink)):
                dot(c,x,1012,radius,color)
    put(10,bus)
    if tod=="red":put(2,lambda c:vent(c,t,1310,162,1.14,.82))
    if front_x is not None:put(21,front(t,front_x))
    heat(put,t,level,975)
    if party:
        def flags(c):
            pts=[(x,89+182*sin(x*pi/2400)) for x in range(0,2401,100)]
            line(c,pts,ink,5)
            for i,(x,y) in enumerate(pts[:-1]):
                patch(c,[(x,y),pts[i+1],(x+43+16*sin(t*wind*3+i),y+106)],(gold,green,cream,berry)[i%4])
        put(3,flags)
    def counter(c):
        for x in (35,486):box(c,x,925,35,155,'76434b')
        box(c,10,900,542,48,'df9756')
        if (party if cake is None else cake):
            oval(c,280,888,179,24,cream)
            poly(c,[(130,883),(212,752),(330,752),(422,883)],'753837')
            line(c,[(171,824),(226,753),(323,753),(360,813)],'ff5444',22)
            for x in (238,278,318):
                rect(c,x,706,12,44,cream)
                oval(c,x+6,696,7,14+3*sin(x+t*7),gold)
    put(15 if level else 1075,counter)
actions['si_town']=street

# Both directions use this axis. The gap itself has no walk polygon.
GAP=(640,1680,855)
@stage('tower',dict(hero=(576,855),friend=(1845,855),run=(140,855),land=(1745,855),back=(2115,855)),
       [(10,836,640,875),(1680,836,2390,875)],
       dict(gap=(1200,675,2400),low=(1840,747,1120),bell=(1910,326,980),pair=(1920,621,960)),
       cam=R.Cam(200,3.35,1170))
def tower(c,tod,v):
    bay(c,tod,668)
    for i in range(11):
        house(c,i*228,928+52*sin(4*i),245,510,i,True)
    house(c,-86,864,726,550,2,True)
    rect(c,0,840,640,40,cream)
    for x in (1740,2280):
        box(c,x,277,90,592,'c98973')
        rect(c,x+9,289,21,550,'ffe0a3')
        for y in (293,734,791):box(c,x-15,y,120,44,'f2c299')
    rect(c,1710,861,690,520,'d58b73')
    c.save(); c.rectangle(1710,864,700,500); c.clip()
    for i in range(9):
        for j in range(6):
            box(c,1710+j*145-i%2*72,870+i*59,144,57,'eda889' if (i+j)%3 else 'db9075',4,2)
    c.restore()
    for x in (1844,2110):
        box(c,x,945,151,342,ink,74)
        for y in range(1020,1280,40):rect(c,x+10,y,130,10,green)
    box(c,1678,842,764,55,cream,6,5)
    box(c,1718,896,714,24,berry)
    poly(c,[(1650,273),(2043,46),(2440,273)],green,6)
    for x in range(1700,2450,90):line(c,[(2043,53),(x,273)],'62b49c',7)
    box(c,1644,265,816,44,'784155')
    dot(c,2043,51,27,gold)

def belfry(put,t,tod,v,level=None,swing=.18):
    def bell(c):
        c.save()
        c.translate(2045,300)
        c.rotate(swing*sin(3*t))
        box(c,-19,-14,38,100,ink)
        dot(c,0,246,36,'844336')
        dot(c,0,145,111,'ed912d')
        poly(c,[(-106,124),(-129,203),(-162,241),(162,241),(125,202),(106,124)],'ed912d',0,1,False)
        patch(c,[(-76,102),(-29,76),(-53,208),(-104,220)],'ffdf76')
        box(c,-168,219,336,32,gold,14)
        line(c,[(-122,187),(122,187)],'ac5129',10)
        c.restore()
    put(5,bell)
    if tod=="red":put(2,lambda c:vent(c,t,775,247,.74,.82))
    heat(put,t,float(v=='lake' or tod=='red') if level is None else level,1035)
actions['si_tower']=belfry

def vent(c,t,x,y,s,e):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    if e>.2:
        for i in range(42):
            u=(t*.19+i*.137)%1
            a=sin(62*i)*(40+150*u)+180*u*u
            dot(c,a,-u*520,51+128*u,('473747','362e41','695162')[i%3],min(1,(e-.2)*4)*(1-u**4)*.74)
    if e>.4:
        power=min(1,5*(e-.4))
        halo(c,0,-8,370,262,'ff5421',power*(.88+.1*sin(t*4)))
        oval(c,0,1,130,16,'ffab18',0,power,False)
    if e>.6:
        for i in range(68):
            u=(t*.56+i*.157)%1
            dot(c,sin(i*7)*(42+u*242),-4*u*(1-u)*(85+192*abs(cos(i))),3+i%5,gold,min(1,(e-.6)*6))
    c.restore()

@stage('gladys',dict(hero=(367,1110),friend=(2034,1110),left=(730,1110),right=(1670,1110)),
       [(0,1090,863,1150),(1537,1090,2400,1150)],
       dict(crater=(1200,307,1090),socks=(535,490,1070),low=(1210,831,1770)),
       cam=R.Cam(400,3.1,1200))
def gladys(c,tod,v):
    sky(c,tod,1040)
    cone(c,1200,230,1310,850)
    for i in range(13):
        house(c,i*198,950+49*sin(6*i),201,496,i,tod in ('night','red'))
    for x in (-21,1537):
        house(c,x,1112,884,512,2,True)
        box(c,x,1092,884,46,cream)
    for x in (64,2336):
        box(c,x-13,306,26,784,'784054')
        dot(c,x,310,21,gold)

def eruption(put,t,tod,v,eruption=None,burn=None,level=None,wind=1,socks=True):
    e=eruption if eruption is not None else dict(rumble=.15,smoke=.36,mouth=.57,sparks=.74,river=1,breath=.43).get(v,0)
    fire=burn if burn is not None else min(1,max(0,(e-.55)*3))
    flow=level if level is not None else max(0,5*(e-.8))
    def mountain(c):
        if v=="breath":
            halo(c,1200,222,280,126,"ff3922",.36+.1*sin(t*3))
        else: vent(c,t,1200,230,1.31,e)
        if flow:
            c.save()
            path=[(1200,230),(1155,361),(1240,501),(1140,732),(1190,806),(1100,1370)]
            c.move_to(1180,230)
            for i,(x,y) in enumerate(path):c.line_to(x-18-i*17,y)
            for i,(x,y) in reversed(list(enumerate(path))):c.line_to(x+18+i*17,y)
            c.close_path(); c.clip()
            c.rectangle(0,230,2400,1140*flow); c.clip()
            lava(t,1,230,1370)(c)
            c.restore()
        for x in (495,1665):
            for i in range(8):
                h=abs(sin(t*16+i*2))*min(1,e*7)
                oval(c,x+i*26+sin(8*i)*16,1087-h*17,6+i%5*3,5+i%4*2,ink)
    put(3,mountain)
    def washing(c):
        points=[(64+i*71,349+218*sin(pi*i/32)+e*4*sin(22*t+i)) for i in range(33)]
        line(c,points,ink,6)
        for i,(x,y) in enumerate(points[1:-1:2]):
            if not socks:
                if i%3:box(c,x-6,y-15,12,29,'ae6939',2,2)
                continue
            c.save()
            c.translate(x,y)
            c.rotate(.16*sin(t*wind*3+i)+.08)
            col=(berry,cream,gold,green,'ec658c')[i%5] if fire<.92 else ink
            poly(c,[(-26,0),(26,0),(26,78),(60,94),(62,119),(4,119),(-26,104)],col,4)
            rect(c,-26,9,52,12,cream if i%5!=1 else berry)
            box(c,-6,-15,12,29,'ae6939',2,2)
            if fire:
                halo(c,9,70,116,157,'ff5511',fire)
                for j in range(5):
                    a=-32+j*19
                    b=105-fire*(114+65*sin(i+j+t*8))
                    patch(c,[(a-18,106),(a+9,b),(a+26,105)],gold if j%2 else 'ff4b18',fire)
            c.restore()
    put(7,washing)
    heat(put,t,flow,1180)
actions['si_gladys']=eruption
