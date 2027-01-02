"""Daisy C. Import to register. Call live(scene, **options) once. See PLACES_C.md."""
from math import sin, cos, pi, tau
from random import Random
import cairo
from filmkit.lib import K, M, A, SL, FX, OB
import la_props as P
from la_core import box, line, oval, rect, poly, grad, halo, label, dk, lt
R,S=SL.R,SL.S
ink,white,cream,gold,RED='211d31','fffcf2','ffe7bc','efaf39','c94339'
CAM,views,sets,LIVE={},{},{},{}
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
points,chairs={},{} 

def place(name,stand,frames,seats=None,variants=(),tod='day',cam=None):
    key='dy_'+name
    cam=cam or R.Cam(430,1.5,1400)
    for v in ('',*variants):
        k=key+('+'+v if v else '')
        views[k]=dict(wide=(1200,675,2400),medium=(1200,650,1550),close=(1200,510,840),**{})
        views[k].update(frames)
        R.register(k,cam,{n:cam.world(*p) for n,p in stand.items()},[[cam.world(x,y) for x,y in [(0,840),(2400,840),(2400,1350),(0,1350)]]],
                   seats={n:(*cam.world(x,y),d,h) for n,(x,y,d,h) in (seats or {}).items()},
                   variants=variants,framings=views[k],views=views[k])
        CAM[k]=cam
        points[k]=S.MARKS[k]['stand']
        chairs[k]=S.MARKS[k]['seats']
    R.MODULE[key]=__file__
    def wrap(fn):
        @S.stage(key,native=True,tod=tod,info=fn.__doc__ or name)
        def draw(L,o):
            with cam.on(): fn(L,o,cam)
        sets[key]=draw
        return fn
    return wrap

def parts(stage,t=0.,**opts):
    key,tod,v,flags=SL.parse(stage)[:4]
    out=[]
    if key in LIVE:
        LIVE[key](lambda y,f:out.append((y,f)),t,tod,v,**{**flags,**opts})
    return out

def floor_shadow(c,rig):
    if not rig or 'floor' not in rig:return
    x,y,h=rig['x'],rig['floor'],rig['h']
    d=1 if x>=1200 else -1
    c.save()
    c.translate(x,y)
    c.transform(cairo.Matrix(d*h,.22*h,-.36*d*h,.09*h,0,0))
    c.push_group()
    col='070619'
    for side in (-1,1):
        line(c,[(0,side*.06),(.28,side*.054)],col,.078)
    poly(c,[(.17,-.16),(.81,-.105),(.91,0),(.81,.105),(.17,.16)],col,0)
    oval(c,.957,0,.122,.104,col,0)
    c.pop_group_to_source();c.paint_with_alpha(.73)
    c.restore()

def live(s,t=None,**opts):
    # The queued rig supplies Crow's actual floor point, even when he walks.
    if SL.parse(s.stage)[0]=='dy_empty' and opts.get('shadow',True):
        s.put(1351,lambda c:floor_shadow(c,s.rigs.get('CROW')))
    for y,f in parts(s.stage,s.u if t is None else t,**opts): s.put(y,f)

def room(c,wall,floor,y=900):
    grad(c,0,0,2400,y,dk(wall,.35),wall)
    grad(c,0,y,2400,1350-y,dk(floor,.22),floor)
    for i in range(-10,11):
        line(c,[(1200+i*170,y),(1200+i*170*920/(y-430),1350)],ink,3,.23)
    for j in [30,100,205,360]: line(c,[(0,y+j),(2400,y+j)],ink,3,.2)
    rect(c,0,y-26,2400,26,dk(wall,.42))

def lamp(c,x,y,w,bottom):
    halo(c,x,bottom,w*3,w*.68,'ffc56a',.45)
    poly(c,[(x-w*.45,y),(x+w*.45,y),(x+w*2.5,bottom),(x-w*2.5,bottom)],'ffe6ae',0,.09)
    line(c,[(x,-10),(x,y)],ink,7)
    box(c,x-w*.14,y-w*.53,w*.28,w*.33,'ac6b35',8)
    poly(c,[(x-w*.18,y-w*.36),(x+w*.18,y-w*.36),(x+w*.5,y),(x-w*.5,y)],'733b38')
    oval(c,x,y,w*.5,w*.065,'fff6ce',2)
    halo(c,x,y,w*1.65,w*1.4,'ffbc55',.61)

def table(c,x,y,w,col):
    for X in (x+24,x+w-55):
        box(c,X,y+20,31,336,'573d40',6)
    box(c,x,y,w,70,lt(col,.22),10)
    box(c,x,y+56,w,40,col,7)

@place('canteen',dict(center=(1270,1160),plum=(1020,950),pot=(690,950),queue=(1460,1160),menu=(1810,1150)),
       dict(hatch=(1160,510,1560),menu=(1765,423,844),pencil=(1828,874,288),pot=(750,550,1100),table=(1190,720,1940)),
       dict(ben=(920,1180,'front',.35),remy=(1450,1180,'front',.35)),('evening',))
def canteen(L,o,cam):
    n=o['tod'] in ('dusk','night') or o['variant']=='evening'
    c=L.ctx['sky']
    room(c,'343044' if n else 'afceba','45364a' if n else 'd4bf9b',940)

    # Green tile wainscot and pass-through
    for i in range(26):
        for j in range(6):
            box(c,96*i,397+88*j,94,86,('333047','38374a')[(i+j)%2] if n else ('74a999','79af9f')[(i+j)%2],4,0)
    for x in (50,2080):
        box(c,x,80,270,505,'674547',12)
        grad(c,x+14,95,242,466,'232236' if n else '94c8cb','624459' if n else 'fff3cd')
        for i in range(4):rect(c,x+15,102+i*27,240,21,'382736' if n else 'e3c498')
        rect(c,x+126,200,16,365,'65424a')
        box(c,x-15,565,300,29,'865449')
    box(c,372,90,1650,790,'65393a',22)
    grad(c,400,117,1594,710,'713637' if n else '638b83','ffb854' if n else 'ffebb8')
    for x,w in [(412,358),(1160,415)]:
        for y in (307,470):
            for j in range(5):
                u=x+20+65*j;h=68+(j*73+y)%51
                box(c,u,y-h,55,h,['9b4134','f2be6a','95473e','658263','fff1c8'][j],11)
                box(c,u-2,y-h-7,59,15,'693f3e',4)
                box(c,u+5,y-46,45,32,cream,2,0)
            box(c,x,y,w,23,'804433',4)
    if n:
        rect(c,400,117,1594,650,'431634',.38)
        halo(c,979,462,765,648,'ffc351',.79)
        lamp(c,940,187,263,702)
    else:
        for x in (630,1340):box(c,x-145,135,290,25,'fffde0',8)
    for j in range(7):box(c,1300,620-j*14,158,20,'ffe3ac',10,2)
    f=L.front(1020)
    box(f,355,674,1690,343,'56333b' if n else '48897c',9)
    for x in range(390,1990,321):box(f,x,738,300,235,'713837' if n else '6ca896',12,2)
    box(f,326,645,1750,67,'b96a3b',10)
    box(f,328,644,1746,21,'ffd58a',7,0)
    box(f,1570,216,390,334,'aa6739',16)
    box(f,1587,234,356,294,'224339',5)
    for i,ch in enumerate('SOUP'):
        label(f,ch,1652+76*i,367+5*sin(i*4),100,cream,font='Nunito')
    line(f,[(1630,392),(1862,386)],cream,4)
    for j in range(3):line(f,[(1700+35*j,441),(1695+35*j,431),(1703+35*j,414)],white,4)
    poly(f,[(1655,453),(1824,453),(1787,497),(1694,497)],cream,0)
    box(f,1608,514,48,13,white,5,0)
    if n:
        halo(f,925,644,772,195,'ffbb52',.48)
        rect(f,1570,216,390,334,'52152a',.18)
    c=L.front(1125)
    for x in (920,1450):
        box(c,x-111,787,222,300,'784341',21)
        box(c,x-120,1005,240,45,'b96842')
        for u in (-91,91):box(c,x+u-10,1050,20,130,'634347')
    for x in (-500,2050):table(L.front(1130),x,811,864,'4c3141' if n else 'b47445')
    q=L.front(1270)
    table(q,160,922,2080,'734042' if n else 'b57143')
    for x in (360,1950):
        for i,col in enumerate((RED,'ffb324','fef4da')):
            box(q,x+i*63,852,51,108,col,14)
            box(q,x+i*63+11,827,29,33,'84443b',5)
            box(q,x+i*63+3,890,45,43,cream,4,0)
    if n:
        rect(L.ctx['near'],0,0,2400,1350,'160f26',.09)
        halo(L.ctx['near'],1190,1330,2300,595,'100c23',.88)
        halo(L.ctx['near'],960,446,750,663,'ffad48',.13)

def kitchen_live(put,t,tod,v,swing=None,focus=0,letters=False,fill=0,steam=1,
                 near=0,turn=0,inside=False,**kw):
    import dy_things as T
    def back(c):
        oval(c,689,516,193,39,'623339',5)
        if fill:oval(c,689,540-22*fill,182,10+17*fill,'f49e26',2)
    def pot(c):
        for x in (450,818):
            box(c,x,533,110,47,'5a3734',14)
            box(c,x+13,546,82,19,'d38b4a',6)
        box(c,494,512,390,148,'8e5541',47)
        grad(c,502,525,374,99,'b35834','ffbd66',True)
        for x in (521,548,817):line(c,[(x,542),(x,620)],cream,9,.5)
        oval(c,689,516,200,36,'efb66e',5)
        oval(c,689,512,188,29,'643639',1)
        if fill:oval(c,689,534-21*fill,181,6+17*fill,'f8ae2e',0)
    def mist(c):
        for i in range(6):
            u=(t*.49+i*.176)%1
            x=550+i%3*123+31*sin(7*u+i)
            halo(c,x,(638 if inside else 508)-248*u,45+59*u,95,white,steam*.55*sin(pi*u))
    if not inside:put(927,back)
    else:put(924,lambda c:oval(c,690,613,262,51,'693230',5))
    if inside:
        def front(c):
            box(c,470,795,438,223,'643735',20);box(c,448,794,482,35,'a96236',9)
            c.save();c.translate(-237,-60);c.scale(1.34,1.32);c.rectangle(400,546,600,147);c.clip();pot(c);c.restore()
            line(c,[(428+524*i/24,613+49*sin(i*pi/24)) for i in range(25)],'f7c67a',11)
        put(1030,front)
    else:put(977,pot)
    put(1040,mist)
    def pencil(c):
        c.save();c.translate(1910,519);c.rotate(.2*sin(4*t) if swing is None else swing)
        scale=1+2.9*near
        c.scale(scale,scale)
        line(c,[(0,0),(0,91)],white,5)
        for y in range(0,92,9):line(c,[(-2,y),(2,y+3)],RED,3)
        oval(c,0,0,7,7,'c89754',1)
        c.rectangle(-72,21,143,143);c.clip()

        c.save()
        c.translate(0,91);c.rotate(-pi/2+turn*pi/2)
        # Readable silhouette in the wide shot, natural proportions in the rack focus.
        c.scale(1,1+2.5*(1-near)*(1-focus))
        if focus>=.995:
            T.pencil(c,-21,0,9,625,0,'hers',letters)
        else:
            # Blur premultiplied BGRA, limited to the pencil's own bounding box.
            from PIL import Image, ImageFilter
            s=cairo.ImageSurface(cairo.FORMAT_ARGB32,320,100)
            q=cairo.Context(s);q.translate(240,50);q.scale(4,4)
            T.pencil(q,-21,0,9,625,0,'hers',letters,roll=(1-focus)*1.4)
            s.flush()
            raw=s.get_data()
            im=Image.frombytes('RGBA',(320,100),bytes(raw))
            raw[:]=im.filter(ImageFilter.GaussianBlur((3+5*near)*(1-focus))).tobytes()
            s.mark_dirty()
            c.scale(.25,.25);c.set_source_surface(s,-240,-50);c.paint()
        c.restore()
        c.translate(0,91);c.rotate(turn*pi/2)
        line(c,[(-3,0),(3,0)],RED,3)
        line(c,[(-3,-1),(3,-1)],white,1)
        c.restore()
    put(1300 if near else 1040,pencil)
LIVE['dy_canteen']=kitchen_live


def dragon(c,x,y,size,i):
    """Dot's crayon drawing, centred, no paper. Same number = same dragon."""
    i=int(i)%19
    r=Random(i+876)
    c.save();c.translate(x,y);c.scale(size/100*(-1 if i%2 else 1),size/100)
    col=['e44b32','61a534','ac4aaa','de8722','268977','8144ba','da5072'][i%7]
    edge=dk(col,.35)
    accent=['ffac20','e74e39','7fb738','9958bc','d95a73'][i%5]
    def scrib(pts,k=col,w=2):
        for j in range(3):
            line(c,[(a+r.uniform(-.8,.8),b+r.uniform(-.8,.8)) for a,b in pts],k,w*.59,.69)
    def shape(p,k=col):
        poly(c,p,k,0,.5)
        scrib(p+[p[0]],dk(k,.21),2)
    def blob(x,y,w,h,k=col):
        p=[(x+w*cos(j*pi/9),y+h*sin(j*pi/9)) for j in range(18)]
        shape(p,k)
        for j in range(-6,7):
            a=w*(1-(j/7)**2)**.5
            line(c,[(x-a,y+h*j/7+1),(x+a,y+h*j/7-1)],k,r.uniform(.55,2),.69)
    lift=5*(i%4)
    scrib([(-43,34),(4,36),(33,33)],'94b250',1.6)
    shape([(-8,15),(-26,21),(-42,4+lift),(-36,25),(-12,27)])
    for u in (-12,5):
        scrib([(u,17),(u-2,32),(u+6,32)],edge,4)
    for j in range(3):
        u=-22+j*11
        shape([(u,5),(u+1,-9-j*3),(u+10,2)],accent)
    blob(-5,10,18+i%4,14+i%5)
    blob(-1,14,9,10,'f1ae32')
    shape([(-6,6),(-24,-24+lift),(-34,-21+lift),(-30,-11+lift),(-35,-6+lift),(-17,6)],accent)
    scrib([(-28,-15+lift),(-12,2)],edge)
    h=-16+i%4*3
    scrib([(8,7),(16,h)],col,10)
    for u in (9,20):
        shape([(u-4,h-5),(u-6,h-19+i%5),(u+4,h-6)],accent)
    blob(16,h,13,11)
    blob(27,h+5,11+i%4,7)
    for u in (12,22):
        oval(c,u,h-4,4,5,white,0)
        oval(c,u+(i%3-1),h-4+(i%2),1.7,2,ink,0)
    for u in (30,34):oval(c,u,h+3,1,1,ink,0)
    scrib([(20,h+6),(24,h+9),(34,h+9)],ink,1)
    if i%4==0:shape([(23,h+9),(28,h+16),(31,h+9)],'dc4540')
    if i%4==1:
        for u in (12,22):line(c,[(u+6*cos(j*pi/8),h-4+6*sin(j*pi/8)) for j in range(17)],ink,1.5)
    if i%4==2:shape([(5,h-12),(12,h-27),(25,h-11)],'cf4141')
    if i%4==3:scrib([(14,h+7),(11,h+13),(14,h+18),(19,h+13),(22,h+8)],'d34941',4)
    for j in range(3):
        u=-36+10*j;v=-34+r.random()*6
        scrib([(u-3,v),(u,v+4),(u+5,v-3)],accent,1.7)
    c.restore()

@place('home',dict(center=(1220,1100),dot=(1010,1100),ben=(570,1100),fridge=(1520,1070)),
       dict(fridge=(1645,595,1430),pot=(1180,795,630),table=(980,686,1660)),
       dict(left=(676,1120,'front',.33),right=(1330,1120,'front',.33)),('evening','morning'),tod='dusk')
def home(L,o,cam):
    c=L.ctx['sky']
    am=o['variant']=='morning' or (o['tod'] in ('day','sunrise') and o['variant']!='evening')
    room(c,'ffd895' if am else 'cb805b','cb8650' if am else '934d42',930)
    for i in range(24):
        for j in range(4):box(c,100*i,373+76*j,98,74,('a3bca4' if am else '966358'),3,0)
    for i in range(5):
        x=i*304
        box(c,x,611,303,312,'a6523d',6)
        box(c,x+15,628,271,270,'cd7850',4)
        box(c,x+94,650,112,20,'764333')
        if i in (0,3,4):
            box(c,x,32,302,302,'9f5442')
            box(c,x+12,45,278,273,'d68550')
            oval(c,x+45,276,14,14,gold)
    box(c,-10,589,1550,42,'ffe3a8')
    box(c,318,47,575,477,'7c4441')
    grad(c,338,64,535,440,'90c7d1' if am else '473967','ffe4b0' if am else 'e38969')
    for j in range(6):
        x=340+j*89;y=337+55*sin(8*j)
        rect(c,x,y,88,509-y,'91605a' if am else '47344d')
        for k in range(3):rect(c,x+14+k*22,y+20,13,30,'ffc16a' if not am else 'ffe9ce')
    for x in (505,684):rect(c,x,57,18,462,'7d4744')
    box(c,293,515,627,33,'ffe8be')
    for x in (112,1360):
        for a in range(5):
            oval(c,x+47*sin(a*2),480+33*cos(a*2),29,54,('748043','547045')[a%2],2)
        poly(c,[(x-64,506),(x+64,506),(x+46,588),(x-46,588)],'d04d39')
    for j in range(3):
        box(c,986+76*j,470+23*j,71,119-23*j,'ffe0ab',10)
        box(c,982+76*j,465+23*j,79,17,'ac3f32')
    box(c,1610,260,534,696,'98c2a7',46,6)
    box(c,1626,271,496,658,'c6e4c6',38,0)
    line(c,[(1614,529),(2139,529)],'4f6760',8)
    box(c,2092,555,23,154,'ffeccc')
    box(c,2092,397,23,109,'ffeccc')
    for j in range(3):box(c,1660+j*126,182+20*j,118,78-20*j,['ac4434','cd8133','e7bb71'][j],11)
    P.bigplant(c,3.26,4.1,1.35,seed=5)
    if am:
        shaft(L.ctx['near'],[(300,52),(751,53)],[(1730,1350),(2340,1350)],'ffed9e',.21)
        halo(c,520,250,690,625,'fff5b1',.65)
    else:
        rect(c,0,0,2400,1350,'341b43',.23)
        halo(c,920,612,1150,970,'ffbc53',.56)
        lamp(c,920,174,272,900)
    for x in (676,1330):
        box(c,x-100,732,200,252,'95503f',30)
        for a in (-90,75):box(c,x+a,970,20,150,'703c32')
        box(c,x-110,960,220,39,'d47744')
    f=L.front(1190)
    table(f,254,824,1370,'af5739')
    for x in (503,1410):
        oval(f,x,864,111,25,cream,2)
        oval(f,x,864,89,16,'fff7d9',1)
    box(f,735,751,61,108,'d6fcff',11,2,.59)
    box(f,739,779,53,73,'fff5d6',6,0)

def pot_front(c):
    box(c,1103,754,124,106,RED,14)
    box(c,1099,746,132,18,'ea6841')
    oval(c,1165,810,38,37,cream,0)
    dragon(c,1166,810,76,2)

def home_live(put,t,tod,v,dragons=None,pot=True,extra=False,**kw):
    if dragons is None: dragons=19 if v=='morning' or (tod in ('day','sunrise') and v!='evening') else 0
    def gallery(c):
        for i in range(min(19,int(dragons))):
            x,y=1692+111*(i%4),348+124*(i//4)
            c.save();c.translate(x,y);c.rotate(.088*sin(i*23))
            box(c,-54,-53,108,109,'fffcdf',2,1)
            dragon(c,0,2,110,i)
            oval(c,0,-51,6,6,(RED,gold,'367c71')[i%3],1)
            c.restore()
    put(960,gallery)
    def pencils(c):
        import dy_things as T
        halo(c,1160,852,128,24,ink,.55)
        r=Random(23)
        for j in range(40):
            x=1118+10*(j%10);a=(x-1160)/119+r.uniform(-.12,.12)
            T.pencil(c,x,780+r.uniform(-38,17),17,680,pi/2+a,'plain',False,col=['cf4037','a44c77','d88036','6a9544','437b68'][j%5])
        if extra:T.pencil(c,1159,721,9,780,1.53,'his',False)
        pot_front(c)
    if pot:put(1200,pencils)
LIVE['dy_home']=home_live


@place('empty',dict(center=(1200,1190),left=(943,1100),right=(1465,1100),dot=(810,1210),crow=(1520,1210)),
       dict(medium=(1200,622,2070),case=(1200,603,513),track=(1200,603,1030),first=(480,590,950),last=(1920,590,950)),variants=('c08','full'),tod='night')
def empty(L,o,cam):
    c=L.ctx['sky']
    full=o['variant'] in ('full','c08')
    room(c,'292337' if full else '141529','49343b' if full else '29263c',852)
    for i in range(9):
        x=35+260*i
        box(c,x,31,242,776,'392c39' if full else '1a1c32',2,2)
        box(c,x+9,45,224,746,'272134' if full else '15172c',4,0)
    if full:
        halo(c,1200,515,1830,990,'ffb450',.27)
        for i in range(19):
            x=120+i*240 if i<10 else 240+(i-10)*240
            y=895 if i<10 else 1085
            a=105 if i<10 else 268
            museum(c,x,y,a,.76 if i<10 else 1,i)
    else:
        halo(c,1200,550,780,710,'b9cbea',.17)
        museum(c,1200,1040,162,1,None)

def museum(c,x,y,a,k,i):
    w=200 if i is None else 115*k
    lamp(c,x,a,w,y)
    top=y-(422 if i is None else 360*k+(105 if i<10 else 0))
    shaft(c,[(x-w*.42,a),(x+w*.42,a)],[(x-w*1.55,y),(x+w*1.55,y)],'ffebb0',.29)
    halo(c,x,top-19,w*1.53,227,cream,.43)
    halo(c,x,y+5,178*k,34,ink,.92)
    poly(c,[(x-63*k,top),(x+63*k,top),(x+73*k,y),(x-73*k,y)],'493240',3)
    rect(c,x-56*k,top,21*k,y-top,'ab6747')
    rect(c,x+36*k,top,17*k,y-top,'31243a')
    for h in (y-25*k,top):
        box(c,x-88*k,h,176*k,25*k,'683737',5,3)
        rect(c,x-85*k,h+2,170*k,5*k,'f2ae58')
    if i is None:return
    # Tall glass covers for upright drawings
    c.save();c.translate(x,top);c.scale(k,k)
    box(c,-86,-165,172,163,'afe7ed',8,2,.29)
    box(c,-73,-151,146,141,'fff4d8',4,2)
    dragon(c,0,-82,147,i)
    for u in (-80,80):line(c,[(u,-157),(u,-7)],white,4,.8)
    line(c,[(-77,-160),(76,-160)],white,3)
    poly(c,[(-30,-159),(-12,-159),(-56,-7),(-74,-7)],white,0,.28)
    from dy_things import crow
    crow(c,0,12,24)
    c.restore()

def empty_live(put,t,tod,v,inside='his',open=0,case=True,dust=True,**kw):
    def display(c):
        import dy_things as T
        T.case(c,1200,598.4,400,inside,open)
    if not v and case:put(1041,display)
    def specks(c):
        r=Random(78)
        for j in range(95):
            y=210+(r.random()*725+t*16)%725
            x=1200+r.uniform(-1,1)*(1150 if v else 70+y*.21)+9*sin(t+j)
            oval(c,x,y,r.uniform(1,3),2,cream,0,.45*sin(pi*(y-210)/725))
    if dust:put(1042,specks)
LIVE['dy_empty']=empty_live


def clockface(c,x,y,r,i):
    c.save();c.translate(x,y);c.scale(r/100,r/100)
    for radius,col in ((100,'754326'),(95,'ffc45d'),(90,'c78337'),(83,'683423'),(79,'ffe0a1')):
        oval(c,0,0,radius,radius,col,2)
    for j in range(60):
        a=j*pi/30
        line(c,[(cos(a)*72,sin(a)*72),(cos(a)*(60 if j%5==0 else 69),sin(a)*(60 if j%5==0 else 69))],ink,4 if j%5==0 else 1)
    for a,l in [(i*2.2-.55,43),(i*.84-2,62)]:
        line(c,[(0,0),(l*cos(a),l*sin(a))],ink,6)
    oval(c,0,0,8,8,'d08930',2)
    line(c,[(-69,-60),(-48,-77),(-24,-87)],cream,5)
    c.restore()

@place('hall',dict(center=(1200,1140),hide=(1980,1080),stairs=(1480,1050),piano=(873,1140),clock=(424,1120)),
       dict(curtain=(1890,510,920),piano=(830,675,1340),stairs=(1470,545,1100),clocks=(504,312,1000)),tod='night')
def hall(L,o,cam):
    c=L.ctx['sky']
    room(c,'323452','493949')
    for j in range(12):
        box(c,10+200*j,-15,184,896,'474563',2)
        box(c,21+200*j,-14,162,884,'30314d',2,0)
    poly(c,[(1270,904),(1630,904),(2140,1350),(1070,1350)],'612135',4)
    for x in (0,1):line(c,[(1290+320*x,904),(1120+970*x,1350)],'bc884f',6)
    halo(c,1577,385,598,685,'ffbd63',.44)
    for i in reversed(range(13)):
        x=1070+65*i;y=887-52*i
        box(c,x,y,1170-65*i,65,'7a4e44',4)
        rect(c,x+70,y,456,55,'742539')
        for j in (83,507):rect(c,x+j,y,6,55,'db9853')
        box(c,x-7,y,1174-65*i,12,'b9855e',4,2)
        line(c,[(x+16,y),(x+16,y-240)],'352237',20)
        oval(c,x+16,y-99,17,28,'552e33',2)
    line(c,[(1070,659),(1910,-13)],ink,41)
    line(c,[(1070,644),(1910,-28)],'b28351',11)
    for i,(x,y,r) in enumerate([(164,256,132),(469,200,122),(778,290,138),(1024,139,86),(479,482,111)]):
        if i in (0,2):
            box(c,x-108,y,216,904-y,'694136',25)
            box(c,x-83,y+91,166,744-y,ink,39)
            line(c,[(x,y),(x,695)],gold,11)
            oval(c,x,695,65,65,'f2aa3e',5)
            box(c,x-140,828,280,79,'844532')
            for j in (-1,1):line(c,[(x+93*j,y+120),(x+93*j,828)],gold,10)
        clockface(c,x,y,r,i)
    # Crystal grand, lid and strut, legs on brass casters
    glass='aee2ec'
    for x in (435,627,1128):
        poly(c,[(x-26,676),(x+29,676),(x+12,988),(x-8,988)],glass,4,.66)
        oval(c,x,991,19,15,gold,3)
        line(c,[(x-17,700),(x-5,971)],white,4,.75)
    poly(c,[(380,542),(1133,265),(1180,311),(444,577)],glass,5,.41)
    line(c,[(387,542),(1132,268)],white,8,.88)
    line(c,[(1100,332),(1127,589)],'daac69',10)
    poly(c,[(380,543),(862,529),(1190,569),(1190,711),(687,711),(383,658)],glass,4,.62)
    for j in range(17):
        x=649+31*j
        box(c,x,677,31,48,white,1,2)
        if j%7 not in (2,6):rect(c,x+23,677,17,31,ink)
    line(c,[(646,727),(1182,727)],gold,10)
    line(c,[(412,554),(859,539),(1174,579)],white,5,.85)
    # Hard bevels and narrow paired reflections across transparent glass.
    for pts in [[(384,545),(443,576),(1176,309),(1133,266)],
                [(383,545),(383,658),(649,701)],[(1188,570),(1188,711)]]:
        line(c,pts,'c4f8ff',6,.92)
    for x in (435,627,1128):
        line(c,[(x+23,714),(x+9,972)],white,4,.94)
        poly(c,[(x-15,730),(x+21,730),(x-10,940)],white,0,.28)
    for x,w in [(503,58),(578,15),(971,29),(1013,9)]:
        top=548 if x<800 else 571
        poly(c,[(x,top),(x+w,top),(x+w-69,657),(x-69,657)],white,0,.42)
        top=543-(x-380)*.367
        poly(c,[(x,top),(x+w,top-w*.367),(x+w-25,top+60-w*.367),(x-25,top+60)],white,0,.46)
    for x,y in ((445,521),(863,538),(1130,268)):
        halo(c,x,y,68,59,'b9faff',.54)
        oval(c,x,y,8,6,white,0)
    rect(c,0,0,2400,1350,'101632',.11)

def hall_live(put,t,tod,v,curtain=0,torch=True,shadow=0,reflection=None,**kw):
    def drape(c):
        x=1898+curtain*310+4*sin(t*2)
        for j in reversed(range(9)):
            a=x+75*j
            poly(c,[(a+45,-12),(a+137,-12),(a+83,1010),(a,1010)],'59152d',2)
            poly(c,[(a+50,-12),(a+96,-12),(a+50,1014),(a+6,1004)],'992035',0)
            line(c,[(a+50,-10),(a+6,1004)],'bd3a39',6,.55)
            line(c,[(a+3,975),(a+52,991),(a+78,976)],gold,6)
        halo(c,x+161,1016,371,32,ink,.56)
    def light(c):
        x,y= (580+482*sin(t*1.39),395+145*sin(2*t)) if torch is True else torch
        shaft(c,[(1110,780),(1146,734)],[(x-128,y+96),(x+128,y-96)],cream,.18)
        halo(c,x,y,340,311,'ffcd76',.52)
        halo(c,x,y,202,165,'fff8cd',.37)
    def tall(c):
        c.save();c.translate(1550-177*shadow,809+120*shadow)
        c.push_group()
        poly(c,[(-43,0),(-76,-382),(-142,-544),(-87,-634),(-100,-725),(0,-640),(116,-608),(129,-551),(99,-199),(58,-84),(36,0)],ink,0)
        oval(c,-30,-710,88,122,ink,0)
        poly(c,[(-109,-758),(-132,-694),(-99,-698)],ink,0)
        c.pop_group_to_source();c.paint_with_alpha(min(1,shadow*3)*.88);c.restore()
    def mirror(c):
        c.save();c.rectangle(388,545,789,128);c.clip();c.push_group()
        M.draw(c,'walk','BEN',x=reflection,floor=992,t=t,scale=1.14,d=-1,travel=False)
        c.pop_group_to_source();c.paint_with_alpha(.43);c.restore()
    if shadow:put(910,tall)
    if reflection is not None:put(919,mirror)
    if torch:put(935,light)
    put(1100,drape)
LIVE['dy_hall']=hall_live


from gatekit import Gate
from la_core import tree_round
from la_nature import asky
GATE=Gate(695,1705,1030,510,hinge='both',post_w=101,post_over=60,eye_y=430)
@place('hill',dict(center=(1200,1130),gate=(1050,1080),wall=(510,1100),run=(1840,1150),behind=(430,971)),
       dict(house=(1200,389,1380),gate=(1200,763,1600),wall=(520,693,950)),variants=('day',),tod='night')
def hill(L,o,cam):
    c=L.ctx['sky'];day=o['tod']=='day' or o['variant']=='day'
    asky(c,'day' if day else 'night',849,55,(442,232,64) if day else (1772,142,92),
         clouds=[(500,326,882,79),(2016,381,810,131)])
    grass='6c874d' if day else '384669'
    oval(c,1200,1163,1510,721,grass,0)
    poly(c,[(1170,441),(1230,441),(1830,1055),(538,1055)],'c3966e' if day else '73648a',0)
    for i in range(16):
        y=464+2*i*i
        line(c,[(1170-y+441,y),(1230+y-441,y)],ink,2+i*.57,.44)
    wall='80534b' if day else '2f2942'
    for x,w,h in [(798,812,202),(812,184,147),(1390,210,136),(1058,298,164)]:
        box(c,x,h,w,458-h,wall,4)
        for j in range(int(w/63)):
            for q in range(2):
                a=x+19+j*63;b=h+29+85*q
                if b>380:continue
                box(c,a,b,35,63,ink,16)
                lit=(j*3+q+h)%4==1 and not day
                box(c,a+6,b+7,23,49,'ffcd6c' if lit else '9296a1' if day else '484563',8,0)
                if lit:halo(c,a+16,b+28,66,77,'ffbc55',.55)
        poly(c,[(x-26,h),(x+w*.48,h-(96 if w<350 else 124)),(x+w+26,h)],'1b1b31')
        box(c,x-12,h,w+24,14,'544154',2)
    for x in (1100,1282):
        box(c,x,314,28,144,'634959',4)
        box(c,x-9,302,46,18,'a77556',4)
    box(c,1160,337,90,123,ink,37)
    oval(c,1205,313,16,16,'ffcd72' if not day else '94674e',2)
    if not day:halo(c,1205,313,75,69,gold,.6)
    for i in range(10):
        x=687-97*i if i<5 else 1710+97*(i-5)
        tree_round(c,x,627+55*(i%5),1.23+.24*(i%5),i,**({} if day else dict(cols=('1c263d','283957','141c34'))))
    grad(c,0,1027,2400,323,'be936e' if day else '373451','ecd0a6' if day else '1f2439')
    for i in range(11):
        line(c,[(i*240,1030),(i*360-600,1350)],ink,4,.35)
    for y in (1086,1188,1325):line(c,[(0,y),(2400,y)],ink,4,.35)
    GATE.floor_strip(c,'ac896c' if day else '52455a',28)
    f=L.front(1032)
    for x in (-90,1775):
        for j in range(6):
            for i in range(6):
                box(f,x+130*i-61*(j%2),570+77*j,128,76,('9a6052','af7259')[(i+j)%2] if day else ('43364d','383249')[(i+j)%2],5,2)
        box(f,x,546,790,40,'b2836a' if day else '665671')
    GATE.posts(f,'534558' if not day else '9a5d49')
    for x in (644,1756):
        box(f,x-73,426,146,37,'514358')
        oval(f,x,384,51,51,'45374f',4)
        oval(f,x-13,364,23,11,'877486',0)
        box(f,x-68,958,136,85,'47384f')

def hill_live(put,t,tod,v,angle=0,birds=True,**kw):
    def iron(c):
        for side in ('left','right'):
            (x,y),(X,Y),(_,B),(_,b)=GATE.leaf_quad(angle,side)
            def pos(u,h):
                return x+(X-x)*u,(y+(Y-y)*u)*(1-h)+(b+(B-b)*u)*h
            for j in range(10):
                u=(j+.5)/10;px,py=pos(u,-.03+.13*sin(pi*u))
                line(c,[(px,py),pos(u,.98)],'101120',18)
                poly(c,[(px-16,py),(px,py-37),(px+16,py),(px,py+14)],'101120',1)
                if j%2==0:oval(c,*pos(u,.59),14,14,'896038',3)
            for h in (.18,.59,.95):line(c,[pos(0,h),pos(1,h)],'101120',22)
            line(c,[pos(1,0),pos(1,.98)],'101120',24)
    def flock(c):
        for i in range(7):
            x=115+(t*81+82*i)%1570;y=96+48*sin(3*i+t)
            a=27*sin(7*t+2*i)
            poly(c,[(x-39,y-a),(x-8,y-6),(x+1,y),(x+22,y-9),(x+41,y-a),(x+4,y+9),(x-9,y+9)],'121023',1)
            oval(c,x+8,y+5,7,7,'121023',0)
    if birds:put(810,flock)
    put(1031,iron)
LIVE['dy_hill']=hill_live


DOOR=Gate(894,1256,1034,485,post_w=32,post_over=22,eye_y=651)
BELL=(1370,719)
@place('remy',dict(center=(1210,1120),bell=(1540,1080),walk=(1920,1150),door=(997,1070)),
       dict(bell=(1450,659,704),door=(1160,731,1510),window=(1070,210,734),walk=(1300,675,2100)),tod='dusk',cam=R.Cam(651,1.5,1400))
def remy(L,o,cam):
    c=L.ctx['sky']
    grad(c,0,0,2400,1350,'373053','fa9765')
    for j in range(13):
        x=j*200;y=566+93*sin(2*j)
        box(c,x,y,210,570,'3f3350')
        for i in range(4):
            for k in range(3):rect(c,x+29+49*i,y+30+99*k,24,52,('ffbd6b','523d5c')[(j*i+k)%2])
    for j in range(17):
        for i in range(12):
            box(c,290+132*i+(j%2)*54,j*61,131,60,('86464a','844249','91494b')[(j+2*i)%3],3,1)
    for x in (268,1886):box(c,x,-10,61,1050,'493750')
    for y in (14,399,982):box(c,240,y,1730,45,'583c49')
    grad(c,0,1034,2400,316,'654451','30283d')
    for i in range(-4,5):line(c,[(1200+i*288,1034),(1200+i*492,1350)],ink,5,.52)
    for y in (1104,1231,1342):line(c,[(0,y),(2400,y)],ink,4,.5)
    for x,y in [(405,92),(936,87),(1462,87),(405,552),(1462,552)]:
        box(c,x-19,y-15,338,288,'623637',4)
        grad(c,x,y,300,261,'cf6f3e','ffe2a6')
        for u in (x,x+249):
            box(c,u,y,51,261,'b5523c',4)
            line(c,[(u+23,y+6),(u+13,y+251)],'863345',8)
        box(c,x-34,y+260,368,29,'c39878')
    rect(c,0,0,2400,1034,'161b3e',.28)
    grad(c,936,87,300,261,'d67d3a','ffeaa4')
    halo(c,1090,212,354,322,'ffbc59',.45)
    for x in (936,1198):rect(c,x,87,38,261,'a74334')
    DOOR.posts(c,'c59976',lintel=True)
    DOOR.leaf(c,0,'315153',brace=False)
    for x in (924,1089):
        for y in (525,800):box(c,x,y,134,174,'2b454a',6)
    box(c,990,746,165,37,'ab7341')
    box(c,1003,754,139,16,'483142',3)
    oval(c,1216,757,18,18,gold)
    poly(c,[(887,1037),(1264,1037),(1325,1108),(832,1108)],'aa5636')
    for j in range(4):line(c,[(888-j*10,1048+15*j),(1265+j*10,1048+15*j)],'733b36',6)
    for x in (538,1640):
        for j in range(9):
            oval(c,x+79*cos(3*j),884+45*sin(3*j),35,47,('465744','5d7143')[j%2],2)
        poly(c,[(x-108,911),(x+108,911),(x+73,1045),(x-73,1045)],'a95643')
        box(c,x-118,903,236,37,'c87752')
    halo(c,1380,650,323,551,'ffb73c',.39)
    box(c,1341,671,58,90,'c28637')
    oval(c,*BELL,19,19,'713c28',3)
    oval(c,*BELL,14,14,'fff3b6',2)
    box(c,1322,487,95,107,'ffe598')
    poly(c,[(1294,499),(1369,436),(1442,499)],ink)
    halo(c,1370,545,197,228,'ffcb66',.74)
    line(c,[(2110,1083),(2110,342),(2060,311),(1960,311)],ink,33)
    box(c,2050,988,120,101,'332739')
    oval(c,1960,335,78,28,'ffe3a1',3)
    halo(c,1960,335,376,341,'ffb24e',.59)
    shaft(c,[(1896,344),(2024,344)],[(1510,1146),(2371,1146)],'ffd37c',.25)
    halo(c,1950,1130,448,93,'ffc767',.42)

def remy_live(put,t,tod,v,watch=False,**kw):
    def silhouette(c):
        c.save();c.rectangle(974,87,224,261);c.clip()
        x=1082+19*sin(.9*t)
        oval(c,x,365,102,96,'282135',0)
        oval(c,x,230,75,79,'282135',0)
        for i in range(13):
            a=3.08+i*.277
            oval(c,x+70*cos(a),227+74*sin(a),16,21,'282135',0)
        poly(c,[(x+64,218),(x+85,243),(x+60,251)],'282135',0)
        c.restore()
    if watch:put(920,silhouette)
LIVE['dy_remy']=remy_live

# Side view adapted from scared's driver setup
def window(L,x0,x1,h0,h1,z,tod,seed,frame,far):
    P.window(L,'far',x0,x1,h0,h1,z,tod,frame=frame,seed=seed,panes=(1,1))
def pt(x, h, z): return P.pt(x, h, z)
def mline(c, pts, col, w, a=1.):
    """line through (x, h, z) points, width in metres"""
    line(c, [pt(*q) for q in pts], col, max(1.2, w * P.pz(pts[0][2])), a)
def moval(c, x, h, z, rx, ry, col, lw=2., a=1.):
    X, Y = pt(x, h, z); p = P.pz(z)
    oval(c, X, Y, rx * p, ry * p, col, lw, a, lw > 0)
def mlabel(c, s, x, h, z, size, col=ink):
    X, Y = pt(x, h, z); label(c, s, X, Y, size * P.pz(z), col)
def shaft(c, top, bottom, col='fff2c4', a=.3):
    """light beam: top edge (2 px points) to bottom edge (2 px points)"""
    g = cairo.LinearGradient(*top[0], *bottom[0])
    k = K.C(col)
    g.add_color_stop_rgba(0, *k, 0); g.add_color_stop_rgba(.3, *k, a); g.add_color_stop_rgba(1, *k, 0)
    c.move_to(*top[0]); c.line_to(*top[1]); c.line_to(*bottom[1]); c.line_to(*bottom[0]); c.close_path()
    c.set_source(g); c.fill()

def beam(L, top, bottom, col='fff2c4', a=.3):
    """light beam behind the people, only a breath of it before them: faces stay clear"""
    shaft(L.ctx['mid'], top, bottom, col, a); shaft(L.ctx['near'], top, bottom, col, a * .22)
def paper(c, x, h, z, w=.3, hh=.38, kind=0, col='fffaf0'):
    P.quad(c, x - w / 2, x + w / 2, h, h + hh, z, col, 1.5)
    def point(a,b):
        return pt(x+w*a,h+hh*b,z)
    def disc(a,b,r,col):
        moval(c,x+w*a,h+hh*b,z,w*r,w*r,col,1)
    if kind%4==1:
        # A tilted red rocket and a single round porthole
        poly(c,[point(a,b) for a,b in ((-.32,.42),(-.16,.6),(-.05,.47))],'ed9a2a',1)
        poly(c,[point(a,b) for a,b in ((-.36,.59),(-.19,.67),(.06,.82),(.32,.87),(.26,.67),(.08,.5),(.02,.34),(-.12,.49))],'d64b3b',1.3)
        disc(.08,.69,.096,'fff6d7')
    elif kind%4==2:
        poly(c,[point(-.12,.61),point(-.38,.78),point(-.38,.43)],'da5743',1)
        moval(c,x+.05*w,h+.61*hh,z,w*.3,w*.2,'f29b35',1.2)
        disc(.2,.65,.045,'422f41')
    elif kind%4==3:
        disc(0,.61,.27,'9962a6')
        mline(c,[(x-.4*w,h+.49*hh,z),(x+.4*w,h+.73*hh,z)],'f4a433',w*.082)
        disc(-.29,.81,.05,'f4a433')
    else:
        disc(0,.61,.29,'fffefa')
        disc(0,.61,.11,'3e3545')
        for j in range(5):
            a=j*2*pi/5
            disc(.22*cos(a),.61+.22*w/hh*sin(a),.053,'3e3545')
    for i in range(2):
        mline(c, [(x - w * .34, h + hh * (.12 + .11 * i), z), (x + w * (.34 - .2 * i), h + hh * (.12 + .11 * i), z)], '8a7a80', .012)

def handle(c, x, z, a):
    X, Y = pt(x, 2.05, z); p = P.pz(z)
    c.save(); c.translate(X, Y); c.rotate(a); line(c, [(0, 0), (0, .17 * p)], '6e5146', .025 * p)
    c.arc(0, .235 * p, .06 * p, 0, tau); c.set_source_rgb(*K.C('fff1d8')); c.set_line_width(.028 * p); c.stroke(); c.restore()
BUS=R.Cam(470,1.5,1130)
@place('bus',dict(center=(1560,1190),driver_talk=(1560,1190),entry=(1750,1210),aisle=(620,1190)),
       dict(pair=(1250,650,1450),driver=(1030,600,780)),
       dict(driver=(996,1026,'right',.46),back=(334,1035,'right',.32)),('driver',),cam=BUS)
def bus_front(L, o, cam):
    """driver's place from the side: he faces right, the steps and the door are in front of us at the right"""
    tod, f, c = o['tod'], L.ctx['far'], L.ctx['mid']
    zw = 4.0
    rect(L.ctx['sky'], 0, 0, 2400, 1350, 'f9eed7')
    for i in range(5): line(L.ctx['sky'], [pt(-4 + i * 2, 2.35, zw), pt(-4 + i * 2, 2.35, .8)], 'd9c39c', 4)
    P.quad(f, -6, 2.05, 0, 2.35, zw, 'f0c25a', 3)
    for h in (.32, .88): mline(f, [(-6, h, zw), (2.05, h, zw)], 'd8a13e', .05)
    # windscreen side, dashboard nose
    poly(f, [pt(2.05, 0, zw), pt(2.05, 2.35, zw), pt(3.1, 2.35, 1.5), pt(3.1, 0, 1.5)], 'e7b64e', 3)
    for i, x in enumerate((-3.6, -2.0)): window(L, x - .66, x + .66, 1.0, 1.95, zw, tod, 41 + i, frame='fff4dc', far=True)
    window(L, -.95, .62, 1.0, 1.95, zw, tod, 44, frame='fff4dc', far=True)
    c.save(); poly(c, [pt(-7, 0, zw), pt(2.05, 0, zw), pt(3.1, 0, 1.5), pt(3.4, 0, 1.0), pt(-7, 0, 1.0)], '8d7f86', 0, 1, False); c.restore()
    for i in range(6): mline(c, [(-5, .004, 1.6 + i * .42), (2.3, .004, 1.6 + i * .42)], '7b6d75', .014)
    poly(c, [pt(.35, .01, 2.2), pt(2.6, .01, 2.2), pt(2.8, .01, 1.4), pt(.2, .01, 1.4)], 'e0a23a', 3)
    # dashboard
    P.box3(c, 1.0, 2.3, 2.75, 3.7, 0, .84, '6e5a5e', top='8d757a')
    for i in range(3):
        moval(c, 1.25 + i * .24, .68, 2.74, .085, .085, 'fff1d8', 2); mline(c, [(1.25 + i * .24, .68, 2.73), (1.29 + i * .24, .735, 2.73)], RED, .012)
    for i in range(5): moval(c, 1.16 + i * .13, .5, 2.74, .028, .028, (RED, gold, '7f9a6a', gold, cream)[i], 1.2)
    P.box3(c, 1.95, 2.2, 2.9, 3.15, .84, 1.05, 'c8503f'); mlabel(c, 'TICKETS', 2.07, .92, 2.9, .055, cream)
    moval(c, 1.55, .95, 3.0, .05, .11, '7f9a6a', 1.5); moval(c, 1.55, 1.08, 3.0, .07, .06, 'e88f9b', 1.5)        # a little flower in a pot
    P.box3(c,1.46,1.64,2.91,3.08,.84,.95,'b84b31')
    # mirror, sun blind, notice
    mline(f, [(1.2, 2.35, 3.3), (1.2, 2.05, 3.3)], ink, .025); P.quad(f, .95, 1.5, 1.86, 2.07, 3.3, '4a4250', 3); P.quad(f, .98, 1.47, 1.89, 2.04, 3.29, 'cfe3dd', 1.5)
    paper(f, 1.35, 1.25, zw - .01, .34, .42, 1); P.quad(f, 1.68, 1.96, 1.3, 1.62, zw - .01, 'd9604e', 2); mlabel(f, '12', 1.82, 1.38, zw - .01, .2, white)
    # driver's seat
    P.box3(c,-.26,.20,2.86,3.24,0,.21,'554955',top='756478')
    for x in (-.19,-.09,.01,.11): mline(c,[(x,.216,2.89),(x,.216,3.19)],'42364a',.018)
    P.box3(c, -.75, -.38, 2.95, 3.2, 0, .35, '5c5060'); P.box3(c, -.84, -.27, 2.82, 3.28, .34, .46, 'a84d3b', top='c8654a')
    poly(c, [pt(-.98, .38, 3.05), pt(-.80, .38, 3.05), pt(-.90, 1.32, 3.05), pt(-1.06, 1.30, 3.05)], 'c8654a', 3)
    # seat row behind him
    for x in (-2.3, -3.5):
        P.box3(c,x-.21,x+.18,2.98,3.2,0,.22,'554955')
        P.box3(c, x - .3, x + .25, 2.9, 3.3, .2, .32, 'a84d3b', top='c8654a'); poly(c, [pt(x - .42, .3, 3.0), pt(x - .25, .3, 3.0), pt(x - .31, 1.05, 3.0), pt(x - .45, 1.05, 3.0)], 'c8654a', 3)
        mline(c, [(x - .44, 1.1, 3.0), (x - .28, 1.1, 3.0)], gold, .04)
    q = L.front(cam.zy(2.2)); mline(q, [(-1.35, 0, 2.2), (-1.35, 2.4, 2.2)], 'b88420', .05); mline(q, [(-1.345, 0, 2.2), (-1.345, 2.4, 2.2)], gold, .034)
    if tod in ('day', 'sunrise'): beam(L, (pt(2.9, 2.3, 1.8), pt(2.9, 1.0, 1.8)), (pt(-.9, .6, 3), pt(-.2, 0, 2.5)), a=.4)


WHEEL = (.10, .80, 3.0)                                               # centre of the steering wheel (x, h, z)


def front_live(put, cam, t, tod, go, humming, wheel=0., **_):
    j = humming * .012 * sin(70 * t)
    def steer(c):
        x, h, z = WHEEL; X, Y = pt(x + j, h, z); p = P.pz(z)
        line(c, [pt(.95, .55, z), (X, Y)], '5c5060', .05 * p)
        c.save(); c.translate(X, Y); c.rotate(-.42); c.scale(.38, 1); c.rotate(wheel)
        for w, col in ((.06, '33293c'), (.035, '6e5a5e')):
            c.arc(0, 0, .30 * p, 0, tau); c.set_source_rgb(*K.C(col)); c.set_line_width(w * p); c.stroke()
        for a in (0, tau / 3, 2 * tau / 3): line(c, [(0, 0), (.29 * p * cos(a), .29 * p * sin(a))], '4a4250', .04 * p)
        oval(c, 0, 0, .06 * p, .06 * p, gold, 2); c.restore()
    put(2.99, steer)
    for i in range(3): put(2.4, lambda c, i=i: handle(c, -2.6 + i * .55, 2.4, .08 * sin(2.3 * t + i) * (go > 0) + humming * .24 * sin(61 * t + i)))


def wheel_hands(stage='dy_bus'):
    """picture points for the driver's two hands on the wheel"""
    with BUS.on():
        x, h, z = WHEEL
        return pt(x - .07, h + .22, z), pt(x + .03, h - .2, z)
def bus_live(put,t,tod,v,wheel=0,humming=0,go=0,**kw):
    def emit(z,fn):
        def draw(c):
            with BUS.on():fn(c)
        put(BUS.zy(z),draw)
    front_live(emit,BUS,t,tod,go,humming,wheel)
LIVE['dy_bus']=bus_live
SETS=tuple(sets)
