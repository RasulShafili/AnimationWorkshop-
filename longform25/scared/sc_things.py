"""Whitepan. Hand props in pixels/metre, insert plates in 1920 x 1080."""
from contextlib import contextmanager
from math import sin,cos,pi,atan2
import cairo
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,line,oval,poly,label,halo,grad,string_lights,dk,lt
from la_hands import ball,grasp

RED='e03a3a'
INK='382839'
MIL='f0c330'
SK='f8d0aa'

@contextmanager
def at(c,x,y,s=1,rot=0,d=1):
    c.save()
    c.translate(x,y)
    c.rotate(rot)
    c.scale(s*d,s)
    try: yield
    finally: c.restore()

def ease(u):
    u=max(0,min(1,u))
    return u*u*(3-2*u)

def _txt(c,text,x,y,size,w,col=INK):
    with at(c,x,y):
        c.select_font_face('Nunito',0,1)
        c.set_font_size(size)
        c.scale(min(1,w/max(1,c.text_extents(str(text)).x_advance)),1)
        label(c,str(text),0,0,size,col)

def torch(c,x,y,m,d=1,rot=0,on=1,reach=2.5):
    return OB.flashlight(c,x,y,m,at='grip',rot=rot+d*pi/2,on=on,reach=reach)
def suitcase(c,x,y,m,d=1,rot=0,**kw):
    return OB.suitcase(c,x,y,m,at='grip',d=d,rot=rot,col=kw.pop('col','c96a3f'),**kw)
def _shared(fn):
    def draw(c,x,y,m,d=1,rot=0,**kw):
        return fn(c,x,y,m,at='grip',d=d,rot=rot,**kw)
    return draw
umbrella,megaphone,phone=map(_shared,(OB.umbrella,OB.megaphone,OB.phone))

def _prop(fn):
    def draw(c,x,y,m,d=1,rot=0,**kw):
        with at(c,x,y,m/1000,rot,d):fn(c,**kw)
    draw.__name__=fn.__name__
    return draw

@_prop
def pot(c):
    box(c,-45,-16,415,32,'493243',10,5)
    box(c,81,-47,244,145,'9ba5ab',34,6)
    box(c,98,-38,35,119,'e5eeee',12,0)
    oval(c,203,-44,124,28,'f9f0dc',5)
    oval(c,203,-44,109,19,'635665',3)

@_prop
def spoon(c):
    line(c,[(0,82),(0,-210)],'613320',26)
    line(c,[(0,80),(0,-208)],'da8645',17)
    oval(c,0,-228,42,61,'e8a459',5)
    oval(c,1,-236,30,43,'b76234',0)
    line(c,[(-4,69),(-4,-166)],'ffcc83',4)
wooden_spoon=spoon

@_prop
def stick(c):
    line(c,[(0,670),(0,-212),(14,-240),(58,-250)],'492738',43)
    line(c,[(0,670),(0,-212),(14,-240),(58,-250)],'af6035',33)
    line(c,[(-8,622),(-8,-209),(8,-243)],'ecad67',6)
    box(c,-21,630,42,51,'543842',7,4)
    box(c,-21,-160,42,25,'e9ad59',4,4)

@_prop
def sign(c,text='STOP'):
    box(c,-19,-422,38,565,'bc7448',8,5)
    box(c,-328,-655,656,328,'fff5c9',26,9)
    box(c,-306,-632,612,283,'b43c38',20,0)
    _txt(c,text,0,-432,163,569,'fff6de')

@_prop
def comb(c):
    for j in range(18):
        box(c,-3,-54-8*j,47,5,'933437',2,1)
    box(c,-10,-200,23,250,'dc5444',8,3)
    line(c,[(-5,-188),(-5,32)],'ffaf78',3)

@_prop
def cookie(c):
    oval(c,0,-34,54,54,'c0763a',4)
    oval(c,-2,-39,50,47,'f0b458',0)
    for i in range(9):
        a=i*2.4;r=13+i*3.6
        oval(c,r*cos(a),-39+r*sin(a),6,5,'743725',1)

@_prop
def blanket(c,col='b85362'):
    box(c,-288,-74,576,435,col,67,7)
    for i in range(-2,3):
        line(c,[(i*103,-66),(i*106,337)],lt(col),14)
    for y in (20,230,296):line(c,[(-282,y),(282,y)],'fff1c9',16)
    for x in range(-249,250,37):line(c,[(x,355),(x-8,394)],col,12)

@_prop
def cushion(c):
    box(c,-247,-182,494,358,'c7886a',68,7)
    box(c,-237,-171,465,325,'ffdda4',62,4)
    for i in (-1,1):
        for j in (-1,1):line(c,[(i*210,j*135),(i*172,j*97)],'d1946c',8)

@_prop
def lamp(c,on=0):
    if on:halo(c,0,-156,382,320,'ffcf72',.6)
    box(c,-15,-205,30,310,'af6738',8,5)
    oval(c,0,114,108,21,'d89a50',5)
    oval(c,0,-95,42,50,'fff196',4)
    poly(c,[(-87,-284),(87,-284),(152,-86),(-152,-86)],'ffcf6a',6)
    for i in range(-2,3):line(c,[(i*32,-276),(i*57,-96)],'ee9751',7)
    line(c,[(85,-82),(85,18)],INK,4)
    oval(c,85,19,10,12,'df8637',3)

def cushion_lamp(c,x,y,m,d=1,rot=0):
    with at(c,x,y,m/1000,rot,d):
        cushion(c,-142,0,880)
        lamp(c,129,0,930)

def number_plate(c,x,y,m,number=7,rot=0):
    with at(c,x,y,m/1000,rot):
        box(c,-120,-71,240,142,'ad632a',25,5)
        box(c,-113,-65,226,122,'f4c86b',19,2)
        line(c,[(-88,-56),(86,-56)],'fffac9',5)
        for i in (-99,99):oval(c,i,0,6,6,'7c4933',1)
        _txt(c,number,0,36,113,169)

def grade(c,x,y,m,letter='D',rot=0):
    with at(c,x,y,m/1000,rot):
        box(c,-105,-140,210,285,'fff9e6',4,4)
        for j in range(4):line(c,[(-79,49+j*21),(68-j%2*48,49+j*21)],'b8adb1',6)
        oval(c,0,-48,68,68,'c32f36',0)
        oval(c,0,-48,63,63,'fff9e6',0)
        _txt(c,letter,0,-9,114,104,'c32f36')
def d_paper(c,x,y,m,d=1,rot=0):grade(c,x,y,m,'D',rot)
def tongs(c,x,y,m,d=1,rot=0):
    grade(c,x+d*682*m/1000*cos(rot),y+d*682*m/1000*sin(rot)+121*m/1000,m,'A')
    with at(c,x,y,m/1000,rot,d):
        for i in (-1,1):
            pts=[(-40,0),(122,i*46),(610,i*23),(686,0)]
            line(c,pts,INK,23);line(c,pts,'d1d7d4',14)
        oval(c,678,0,37,20,'808892',4)
        box(c,-60,-18,133,36,'ae4136',14,4)

def fry(c,x,y,m,rot=0):
    with at(c,x,y,m/1000,rot):
        box(c,-8,-53,16,106,'f09725',3,1.6)
        box(c,-6,-52,9,100,'ffdf69',2,0)
        line(c,[(-5,-48),(-5,7)],'fff4ae',2)
def fries(c,x,y,m,count=17):
    with at(c,x,y,m/1000):
        halo(c,7,11,180,62,INK,.5)
        oval(c,0,0,149,53,'bfaba1',3)
        oval(c,0,-8,151,52,'fff6e1',3)
        oval(c,0,-9,134,43,'cf5941',0)
        oval(c,0,-8,130,40,'ffe9c3',0)
        for i in range(count):
            fry(c,(i*37%145)-72,-31+i*2,1000,1.58+.66*sin(i*12.9+i*i))
plate=fries

def string(c,x,y,X,Y,w=5,sag=15,knot=False):
    pts=[(x+(X-x)*i/32,y+(Y-y)*i/32+sag*sin(pi*i/32)) for i in range(33)]
    line(c,pts,'84242d',1.38*w);line(c,pts,RED,w)
    if knot:
        a,b=pts[16]
        for j in (-1,1):
            line(c,[(a,b),(a+j*3*w,b+4*w)],RED,w)
            oval(c,a+j*w*.6,b,w,1.4*w,RED,w*.2)

def puff(c,x,y,r,u=.35):
    for i in range(13):
        a=2.4*i
        halo(c,x+r*u*cos(a),y+r*u*(sin(a)*.55-.54),r*(.36+u*.51),r*(.3+u*.36),'fffdf4',.66*(1-u))
def ring(c,x,y,r,u=.4):
    for i in range(64):
        a=i*pi/32
        R=r*(.25+.75*u+.023*sin(i*2.4))
        halo(c,x+R*cos(a),y+R*sin(a),r*(.078+.024*sin(i*1.32)),r*.078,'ffffff',.31*(1-u))
def wall(c,x,y,w,h,u=.6,t=0):
    for i in range(42):
        a=(i*17%43)/42
        halo(c,x+w*a,y-h*u*(.36+.27*sin(i*4+t)),w*.21,h*(.24+.6*u),'fffaf2',.76*u)
def falling(c,x,y,w,h,t=0,amount=1):
    for i in range(int(125*amount)):
        r=2+i%8
        halo(c,x+(i*.618%1)*w+10*sin(t+i),y+((i*.313+t*(.15+i%7*.026))%1)*h,r,r*1.4,'ffffff',.83)
dust_puff,dust_ring,dust_wall,dust_falling=puff,ring,wall,falling

from functools import wraps
def _insert(fn):
    @wraps(fn)
    def draw(c,u=0,t=0,*args,**kw):
        with at(c,960,540,2.03+.092*u):
            c.translate(-480+3*sin(t*.7),-270)
            fn(c,u,t,*args,**kw)
            halo(c,90,0,672,470,'ffd692',.12)
    return draw

def _boards(c,night=False,width=1020):
    grad(c,-30,-30,width,600,*(['354659','865252'] if night else ['ffcc88','af5a3e']))
    for j in range(8):
        y=j*84-40
        line(c,[(-20,y),(width,y+35)],INK,5,.42)
        line(c,[(-20,y+4),(width,y+39)],'ffddad',3,.33)
        x=(j*373)%950
        line(c,[(x,y+x*.034),(x-20,y+x*.034+84)],INK,3,.35)
        for i in range(7):
            a=(j*329+i*201)%960
            b=y+10+i*9+a*.034
            line(c,[(a,b),(a+78,b+2),(a+163,b+8)],INK,2,.12)
    poly(c,[(-30,60),(593,-25),(92,565),(-30,565)],'ffe09b',0,.15)

def _arm(c,x,y,X,Y,r=61,col=MIL,skin=SK,striped=False):
    a=atan2(Y-y,X-x)
    with at(c,x,y,1,a):
        L=((X-x)**2+(Y-y)**2)**.5
        box(c,0,-.89*r,L,1.78*r,col,r*.4,4)
        if striped:
            for offset in range(83,int(L)-13,53):
                rect(c,offset,-.89*r+2,13,1.78*r-4,'b4614f')
        line(c,[(r*.6,-.67*r),(L,-.67*r)],lt(col),r*.18)
        box(c,.45*r,-.92*r,r*.66,1.84*r,dk(col,.13),r*.22,3)
    ball(c,x,y,r,skin)
    if skin=='ab7350':
        oval(c,x,y,.956*r,.956*r,'ab7350',0,.64)
        halo(c,x-.22*r,y-.26*r,.76*r,.68*r,'ffce94',.24)

def _knocks(u):
    return max(ease(1-abs(u-a)/.095) for a in (.30,.60,.90))
def _rings(c,x,y,u):
    for a in (.30,.60,.90):
        q=(u-a)/.18
        if 0<=q<1:ring(c,x,y,158,q)

def clock(c,x,y,r,hour='3:07',t=0):
    H,N=map(int,hour.split(':'))
    with at(c,x,y,r/200):
        for R,col in [(200,'402c39'),(191,'e39346'),(183,'ffdb86'),(176,'543539'),(169,'ffedb6')]:
            oval(c,0,0,R,R,col,2)
        halo(c,-36,-52,170,178,'fffdf0',.86)
        for j in range(60):
            with at(c,0,0,1,j*pi/30):
                line(c,[(0,-162),(0,-150 if j%5==0 else -157)],INK,4 if j%5==0 else 2)
        for j in range(1,13):
            a=j*pi/6
            _txt(c,j,128*sin(a),10-128*cos(a),31,42)
        for a,L,w,col in [((H+N/60)*pi/6,90,13,INK),(N*pi/30,108,8,INK),(t*pi/30,105,2.5,'ae4534')]:
            with at(c,0,0,1,a):line(c,[(0,18),(0,-L)],col,w)
        oval(c,0,0,10,10,'ed9756',3)
        for j in (-1,1):box(c,63*j-6,185,12,40,'e39346',4,3)
        box(c,-107,204,214,75,'ffda8a',12,4)
        box(c,-100,211,200,61,'452c36',8,2)
        _txt(c,hour,0,262,58,180,'fff1b3')

def _tower(c,t):
    grad(c,-30,-30,1020,600,'112739','52828a')
    for i in range(45):halo(c,(i*391)%980,(i*79)%397,4,4,'fff8cf',.7+.28*sin(i+t))
    for i in range(9):
        x=i*135-64;y=404+43*sin(i)
        box(c,x,y,129,203,'52606a',1,3)
        poly(c,[(x-12,y),(x+63,y-70),(x+143,y)],'39374a',4)
        for j in (19,76):box(c,x+j,y+26,32,59,'ffcd77' if i%3 else INK,3,4)
    for x in (112,726):
        box(c,x,-60,122,680,'88615c',3,5)
        for i in range(7):
            box(c,x+4,i*94-42,114,90,'b58a71',5,3)
            rect(c,x+88,i*94-42,30,90,'593c4a',.46)
        box(c,x-13,428,148,47,'dcac7d',4,5)
        box(c,x-27,472,176,163,'865652',3,5)

@_insert
def ins_clock(c,u,t,hour='3:07',text=None):
    _tower(c,t)
    grad(c,230,-20,500,600,'593d42','a7624a')
    for j in range(9):line(c,[(233,j*70),(728,j*70)],INK,4,.38)
    halo(c,480,269,391,386,'ffa64c',.61)
    clock(c,480,228,184,text or hour,t)

@_insert
def ins_bell(c,u,t,swing=None):
    _tower(c,t)
    q=sin(4*pi*u) if swing is None else swing
    box(c,185,-30,590,111,'6d3d31',12,7)
    for x in (250,710):oval(c,x,41,14,14,'af8d64',4)
    with at(c,480,72,1,.46*q):
        line(c,[(0,-22),(0,90)],INK,40)
        with at(c,0,94,1,-.26*q):
            line(c,[(0,0),(0,263)],INK,21)
            oval(c,0,270,37,40,'b46a38',6)
        poly(c,[(-188,306),(-139,258),(-114,127),(-88,81),(-45,57),(45,57),(88,81),(114,127),(139,258),(188,306)],'c77936',6)
        poly(c,[(-135,272),(-106,126),(-74,80),(-34,68),(-59,266)],'ffca61',0)
        poly(c,[(68,80),(101,121),(131,260),(91,260)],'8a4932',0)
        for y,w in [(83,87),(263,146),(298,188)]:
            box(c,-w,y,2*w,21,'ffbd53',9,4)
        oval(c,0,0,25,25,'d49450',5)
    falling(c,250,70,465,420,t,.18)

def _grain(c,x,y,r):
    poly(c,[(x-r,y),(x-r*.37,y-r),(x+r*.88,y-r*.66),(x+r,y+.58*r),(x,y+r)],'fffdf3',0)
    poly(c,[(x,y+r),(x+r,y+.58*r),(x+r*.88,y-r*.66)],'b1c8d3',0)

def _foot(c,x,y,d=1,milo=False):
    with at(c,x,y,1,0,d):
        box(c,-128,49,256,474,SK,69,5)
        box(c,-141,264,282,312,'f5e6c9' if milo else '9cc3ef',36,6)
        line(c,[(-123,301),(121,301)],'b4614f' if milo else '618bc1',9)
        for i in range(5):
            r=[46,32,29,26,23][i]
            a=[-81,-11,46,94,132][i]
            b=[44,53,74,100,133][i]
            oval(c,a,b,r,r*1.12,SK,4)
            oval(c,a-5,b-11,r*.61,r*.49,'ffdfc1',0)
        oval(c,0,147,124,79,SK,0)
        if milo:
            for j in range(6):line(c,[(-127,333+j*39),(127,333+j*39)],'b4614f',12)
            return
        for x in (-72,67):
            with at(c,x,358,1,.48):
                poly(c,[(-17,12),(0,-31),(17,12)],RED,3)
                oval(c,0,0,6,7,'fff5df',2)
                line(c,[(-5,19),(0,34),(6,19)],'ffbf50',5)

@_insert
def ins_toes_salt(c,u,t):
    _boards(c)
    for d in (-1,1):
        with at(c,480+185*d,88+7*sin(t*2+d),1,.11*d,d):
            _foot(c,0,0)
            for i in range(31):
                x=[-41,20,72,109][i%4]+10*sin(i*4)
                y=[50,68,92,117][i%4]+14*cos(i*2)
                _grain(c,x,y,4+i%5)
                if i%5==1:halo(c,x,y,22,22,'ffffff',.6+.4*sin(4*t+i))

@_insert
def ins_string_tie(c,u,t):
    _boards(c,True)
    with at(c,0,0,1,-.05):
        box(c,-60,49,1110,535,'bc9b9e',89,7)
        for j in range(8):line(c,[(0,90+j*70),(995,90+j*70)],'f9dac3',11,.4)
    with at(c,387,138,1.4,0,-1):_foot(c,0,0)
    q=ease(u*1.7)
    X=504+202*cos(pi*(1-q));Y=243-93*sin(q*pi)
    string(c,491,239,X,Y,10,22)
    string(c,441,214,560,214,11,20)
    string(c,546,224,1050,474,10,52)
    if q>.7:string(c,503,230,552,227,9,0,True)
    _arm(c,X,Y,1140,Y-164,57,col='fff0d2',striped=True)

@_insert
def ins_string_floor(c,u,t,walk=None):
    q=u if walk is None else walk
    with at(c,-1050*q,0):
        _boards(c,True,2130)
        # Low threshold and woven runner lead through the open door.
        poly(c,[(856,206),(1091,206),(1550,587),(417,587)],'4e384b',5)
        for i in range(13):
            a=(i/13)**1.5
            line(c,[(854-431*a,209+381*a),(1091+451*a,209+381*a)],'896064',7)
        for d in (-1,1):
            line(c,[(973+99*d,210),(973+502*d,584)],'d7a577',9)
        for x in (-70,1720):
            box(c,x,0,373,240,'68413f',13,6)
            box(c,x+53,211,63,160,'844c38',8,4)
            box(c,x-30,-50,433,235,'e6b09c',49,7)
            for j in range(5):line(c,[(x+j*75,0),(x+j*75,161)],'bb7a76',8)
        for x in (824,1112):
            box(c,x,-30,95,252,'8c5751',4,5)
            line(c,[(x+18,0),(x+18,188)],'ba7960',8)
            box(c,x+33,-43,46,221,'5e393c',4,3)
            box(c,x-10,193,115,44,'ffca93',4,4)
        poly(c,[(917,-20),(1111,-20),(1481,581),(792,581)],'ffdf8c',0,.23)
        for x,d in [(149,1),(1841,-1)]:
            with at(c,x,0,.48,pi,d):
                _foot(c,0,-166,milo=d<0)
                string(c,-125,-113,-43,-113,12,11)
        pts=[(185,53),(249,221),(339,366),(531,401),(956,335),(1220,372),(1660,327),(1804,53)]
        # Smooth the complete thread, including the doorway bend.
        for width,col in ((12,'872b35'),(8,RED)):
            c.move_to(*pts[0])
            for j in range(1,len(pts)-1):
                x,y=pts[j]; X,Y=pts[j+1]
                c.curve_to(x,y,x,y,(x+X)/2,(y+Y)/2)
            c.line_to(*pts[-1])
            c.set_source_rgb(*(int(col[i:i+2],16)/255 for i in (0,2,4)))
            c.set_line_width(width);c.stroke()

@_insert
def ins_scissors(c,u,t,snip=.48,hands=False):
    _boards(c,True)
    q=ease((u-snip)/max(.01,1-snip))
    if hands:
        _arm(c,106,203,-85,281,67,'2879dc')
        _arm(c,854,203,1050,307,55)
    for x in (() if hands else (106,854)):
        box(c,x-39,179,78,414,'733832',16,5)
        line(c,[(x-26,216),(x-26,540)],'c37547',10)
        box(c,x-46,169,92,65,'9e5634',9,4)
        oval(c,x,151,54,48,'c87c40',5)
        oval(c,x-14,135,24,14,'f5ba67',0)
        for j in (193,202,211):
            string(c,x-43,j,x+43,j,7,5)
    def thread():
        if not q:
            string(c,106,203,854,203,10,0)
        else:
            for d in (-1,1):
                string(c,480+374*d,203,480+d*191*q,203+295*q*q,10,25*q)
    if q:thread()
    with at(c,480,304+255*q*q+(215*(1-ease(u/max(.01,snip*.66))) if hands else 0)):
        for d in (-1,1):
            if d==1 and not q:
                with at(c,-480,-304-(215*(1-ease(u/max(.01,snip*.66))) if hands else 0)):thread()
            with at(c,0,0,1,d*(.07+.46*(1-ease((u-snip+.21)/.21)))):
                poly(c,[(-12,87),(-24,-172),(-12,-231),(13,-128),(13,87)],'b5c7ce',4)
                line(c,[(-11,-191),(-2,-18)],'fffcdf',6)
                oval(c,d*34,124,44,74,'ca4c33',5)
                oval(c,d*34,128,27,50,'753942',3)
        oval(c,0,0,15,15,'ddaa6a',4)
        _arm(c,25,145,601,253,74,'2879dc')

@_insert
def ins_string_finger(c,u,t):
    _boards(c,True)
    _arm(c,421,261,0,568,105)
    a=u*pi*4
    x=579+49*cos(a);y=256+111*sin(a)
    string(c,356,215,272,492,10,33)
    for i in range(3):
        q=ease(3*u-i)
        if q: string(c,331,218+i*28,331+187*q,218+i*28+29*q,11,18*q)
    string(c,438,242+56*u,x,y,10,14)
    _arm(c,x,y,1075,y-162,67)

@_insert
def ins_fry(c,u,t,canteen=False):
    if canteen:
        grad(c,-40,-40,1050,650,'fff7df','ffebc9')
        box(c,94,63,748,418,'e8c9a0',9,4)
    else:
        _boards(c)
        box(c,84,83,790,398,'739588',51,6)
        box(c,105,103,748,357,'a2b8a3',42,3)
        box(c,148,141,184,242,'fff5db',5,2)
    fries(c,454,317,1890)
    q=ease(u/.45);p=ease((u-.45)/.55)
    x=518+497*(1-q)+336*p
    y=235-185*(1-q)-254*p
    fry(c,490+336*p,284-254*p,1620,.54)
    _arm(c,x,y,1140,y-203,84,'7f8f4a','ab7350')

def _metal(c,t):
    grad(c,-30,-30,1020,600,'477d68','17333a')
    for x in (58,754):
        box(c,x,-55,143,691,'234943',17,6)
        for j in range(13):box(c,x+16,43*j,110,21,'122d32',9,2)
    for x in (31,928):
        for y in range(0,560,90):
            oval(c,x,y,13,13,'9f9a79',3)
            line(c,[(x-5,y-5),(x+5,y+5)],INK,4)
    halo(c,365+43*sin(t),177,534,461,'ffde83',.57)

def _page(c,x,y,w,h,col='ffeecc'):
    box(c,x+13,y+17,w,h,'231e2b',6,0,.46)
    box(c,x,y,w,h,col,5,4)
    poly(c,[(x+w-35,y+h),(x+w-35,y+h-36),(x+w,y+h-36)],dk(col,.18),2)
    line(c,[(x+6,y+5),(x+w-6,y+5)],'ffffff',4,.6)

def _note(c):
    _page(c,-262,-164,524,328,'ffe38a')
    _txt(c,'OFF AT 3:00',0,-49,78,468,'9e3032')
    line(c,[(-220,-28),(220,-28)],'ba4933',4)
    _txt(c,'SAVE MONEY',0,42,65,461)
    _txt(c,'MAYOR DOLE',0,115,43,391,'744235')
    rect(c,-72,-184,144,45,'f2e2c6',.84)

def note(c,x,y,m,rot=0):
    with at(c,x,y,m/2000,rot):_note(c)
@_insert
def ins_note(c,u,t):
    _metal(c,t)
    box(c,91,55,372,437,'688477',36,6)
    box(c,129,91,126,351,'283438',23,5)
    box(c,173,121,40,228,'c6ac8c',11,4)
    box(c,106,117,166,88,'bc4234',18,5)
    line(c,[(129,137),(252,137)],'ff8e5d',9)
    note(c,568,271,2090,-.054+.008*sin(t*2))

def _paper(c):
    _page(c,-287,-205,574,410)
    for j in (-1,1):line(c,[(-250,167*j),(250,167*j)],'ad7543',4)
    _txt(c,'WHITEPAN',0,-104,38,311,'975c35')
    _txt(c,'MINE: SAFE',0,-4,94,512)
    for i in range(2):line(c,[(-226,28+i*19),(207-45*i,28+i*19)],'c1a489',5)
    oval(c,-188,110,43,43,'af4635',0)
    oval(c,-188,110,36,36,'ffe0ac',0)
    _txt(c,'W',-188,126,42,58,'ad4430')
    with at(c,89,125,1,-.07):
        c.transform(cairo.Matrix(1,0,-.31,1,0,0))
        label(c,'M. Dole',0,0,68,'593638',False,'URW Chancery L')
        line(c,[(-145,14),(129,9),(4,22)],'593638',3)

def paper(c,x,y,m,d=1,rot=0):
    with at(c,x,y,m/1850,rot):_paper(c)
safe_paper=paper
@_insert
def ins_paper(c,u,t):
    _boards(c,True)
    paper(c,480,265,1820,rot=.04*sin(t))
    for d in (-1,1):_arm(c,480+283*d,385+10*d*sin(t),480+531*d,614,55,'a7a093','b49e8b')

@_insert
def ins_poster(c,u,t):
    _boards(c)
    with at(c,480,270,1,.021):
        _page(c,-321,-218,642,436,'ffce78')
        box(c,-302,-199,604,397,'54304a',9,2)
        string_lights(c,-292,-185,292,-185,42,13,glow=True)
        _txt(c,'NIGHT',0,-34,109,531,'fff3c0')
        _txt(c,'MARKET',0,68,118,554,'fff3c0')
        box(c,-283,92,566,83,'e76343',8,2)
        _txt(c,'SATURDAY',0,157,72,528,'fff6cf')
        for j in (-1,1):
            oval(c,j*241,-72,33,48,'f28243',3)
            halo(c,j*241,-74,65,68,'ffdc61',.6+.22*sin(t*3))
            box(c,j*241-17,-124,34,13,'edb33d',3,2)

@_insert
def ins_calendar(c,u,t,day=None):
    _boards(c)
    days=['TUESDAY','WEDNESDAY','THURSDAY','FRIDAY']
    idx=min(3,int(u*4)) if day is None else day
    text=days[idx%4] if isinstance(idx,int) else str(idx).upper()
    for j in range(3,-1,-1):_page(c,181+j*5,76+j*6,599,384)
    box(c,180,67,602,101,'b23835',9,3)
    for j in range(9):box(c,220+j*63,37,21,75,'e4c299',9,3)
    _txt(c,text,480,293,93,542)
    for j in range(4):
        x=306+j*116
        box(c,x-35,335,70,67,'ecddbf',9,2)
        if j<=(idx if isinstance(idx,int) else next((k for k,d in enumerate(days) if d.startswith(text)),0)):
            line(c,[(x-23,365),(x-3,386),(x+34,341)],'348564',12)

@_insert
def ins_stone_bus(c,u,t):
    grad(c,-10,-10,990,570,'ffe47e','c57435')
    box(c,-50,-111,728,249,'25404b',21,9)
    poly(c,[(62,0),(257,0),(138,126),(-24,126)],'ffffff',0,.14)
    for y in (163,431):
        box(c,-29,y,1040,43,'473843',9,4)
        line(c,[(0,y+7),(970,y+7)],'866f63',6)
    for j in range(10):oval(c,20+j*106,407,6,6,'d48845',2)
    X=643-162*_knocks(u)
    halo(c,X-13,344,184,116,INK,.52)
    with at(c,X,299,1,.19):
        poly(c,[(-33,-36),(19,-68),(99,-23),(87,46),(17,58),(-36,17)],'8c8582',5)
        poly(c,[(-30,-32),(19,-63),(71,-32),(1,-10)],'dec6ac',0)
    _arm(c,X+101,314,1084,496,79)
    _rings(c,452,292,u)

@_insert
def ins_salt_glass(c,u,t):
    _metal(c,t)
    with at(c,0,392):_boards(c)
    halo(c,517,470,292,74,INK,.65)
    poly(c,[(301,102),(659,102),(619,459),(341,459)],'c0eee5',5,.32)
    oval(c,480,452,141,32,'a9dbd8',4)
    poly(c,[(320,210),(640,210),(612,448),(348,448)],'69b9bc',0,.79)
    oval(c,480,443,132,26,'72bfc4',0)
    oval(c,480,210,160,30,'c3efdf',2)
    q=ease((u-.14)/.38)
    r=53*(1-ease((u-.45)/.5))
    if r>.1:
        with at(c,480,71+327*q,1,u*3):_grain(c,0,0,r)
    if u>.29:
        a=ease((u-.29)/.19)
        if a<1:
            oval(c,480,210,146*a,25*a,'ffffff',0,1-a)
        for j in range(29):
            z=((u-.29)*2.3+j*.317)%1
            halo(c,480+98*sin(j)*z,393-167*z,11,14,'ffffff',.8*(1-z)*a)
    oval(c,480,102,179,35,'fffdee',4,.16)
    for x,d in [(301,1),(659,-1)]:
        line(c,[(x,104),(x+d*39,452)],'fffee9',7,.8)
        line(c,[(x+d*26,165),(x+d*46,359)],'ffffff',14,.52)
    _arm(c,538+433*ease((u-.14)/.34),51-129*ease((u-.14)/.34),1030,35,66,'7f8f4a','ab7350')

def cereal(c,x,y,m,t=0):
    with at(c,x,y,m/1000):
        halo(c,16,0,153,37,INK,.51)
        box(c,-65,-21,130,21,'b74734',8,3)
        poly(c,[(-113,-94),(113,-94),(94,-42),(61,-12),(-61,-12),(-94,-42)],'ed7346',3)
        line(c,[(-98,-65),(-79,-39),(79,-39),(98,-65)],'ffd17c',6)
        oval(c,0,-94,113,34,'ffd08d',3)
        oval(c,0,-91,104,27,'fff8da',1)
        for i in range(31):
            a=i*2.4;R=(i/31)**.5
            X=91*R*cos(a);Y=-91+20*R*sin(a)+sin(t*3+i)
            oval(c,X,Y,9,6,['e69230','cb573a','944d34'][i%3],.8)
            oval(c,X,Y,4,2,'ffe4ae',0)

@_insert
def ins_cereal(c,u,t,milo=True):
    if milo:
        _breakfast(c,u,t)
        return
    _boards(c)
    box(c,89,80,782,415,'e5ad6a',34,6)
    for j in range(13):line(c,[(125+j*59,89),(125+j*59,485)],'f9d999',9)
    line(c,[(495,295),(780,48)],INK,28)
    line(c,[(495,295),(780,48)],'dae2df',21)
    cereal(c,456,437,2610,t)
    string(c,-26,453,1034,472,7,29)
    for j in range(16):_grain(c,239+j*19,481+sin(j)*7,4+j%4)

def _map(c,reveal,walk,circle):
    _page(c,69,41,822,459,'f2d7a2')
    for j in range(20):line(c,[(80+42*j,54),(80+42*j,487)],'ae916c',1,.52)
    for j in range(11):line(c,[(83,61+42*j),(876,61+42*j)],'ae916c',1,.52)
    for x in (99,859):
        for y in (67,468):oval(c,x,y,9,9,'b05835',2)
    poly(c,[(76,89),(139,121),(104,243),(150,336),(100,440),(76,439)],'d58477',0)
    pts=[(189,150),(189,276),(189,395),(302,395),(302,276),(302,150),(414,150),(414,276)]
    for y in (150,276,395):
        line(c,[(174,y),(496,y),(599,272),(702,272)],'73534b',44)
    for x in (189,302,414):line(c,[(x,150),(x,395)],'73534b',44)
    for y in (150,276,395):
        line(c,[(174,y),(496,y),(599,272),(702,272)],'ad8965',33)
    for x in (189,302,414):line(c,[(x,150),(x,395)],'ad8965',33)
    for x in (189,302,414,491):
        for y in (150,276,395):
            oval(c,x,y,14,14,'ffffed',2)
            if x<490:
                box(c,x-21,y-66,42,31,'fef2d1',2,2)
                poly(c,[(x-28,y-65),(x,y-88),(x+28,y-65)],'a3523d',2)
                rect(c,x-5,y-54,10,19,'8f6952')
    for j,(x,y) in enumerate(pts):
        q=ease(8*reveal-j)
        if q:
            for d in (-1,1):line(c,[(x-24*q,y-24*d*q),(x+24*q,y+24*d*q)],'c51f2c',10)
    oval(c,704,272,127,127,'805b48',5)
    oval(c,704,272,115,115,'ac8463',2)
    for j in range(12):
        a=pi*j/6
        oval(c,704+95*cos(a),272+95*sin(a),9,9,'fff9da',1)
    _txt(c,'SQUARE',704,285,33,162,'fff6dc')
    if circle:
        line(c,[(704+139*cos(i*.063),272+136*sin(i*.063)) for i in range(int(102*circle)+1)],RED,8)
    if walk is not None:
        x=189+494*walk
        _arm(c,x,305+41*ease((walk-.72)/.28)+268*ease(circle),186+x,699,45,'2879dc')

def mine_map(c,x,y,m,reveal=1,walk=None,circle=0):
    with at(c,x,y,m/1000):
        c.translate(-480,-270)
        _map(c,reveal,walk,circle)

@_insert
def ins_map(c,u,t,reveal=None,walk=None,circle=0):
    _metal(c,t)
    # Move the room into the centre for the overhead square match cut.
    z=ease(circle)
    with at(c,480,270,1+.44*z):
        c.translate(-480-222*z,-270-2*z)
        _map(c,u if reveal is None else reveal,walk,circle)

@_insert
def ins_phone_video(c,u,t,table=False):
    import sc_people as P
    if not table:_boards(c)
    with at(c,477,274,1,0 if table else .018*sin(t*1.4)):
        box(c,-421,-217,842,444,'844436',66,7)
        box(c,-419,-224,838,442,'262331',56,5)
        c.save()
        c.translate(-384,-201)
        c.rectangle(0,0,768,401);c.clip()
        grad(c,0,0,768,401,'15353e','567065')
        for i in range(5):
            x=i*133-80;y=211+32*sin(i+t*.1)
            box(c,x,y,131,224,'69897d',3,3)
            poly(c,[(x-12,y),(x+63,y-71),(x+144,y)],'2c4744',4)
            for j in (16,83):
                box(c,x+j,y+21,34,61,'293d38' if j==16 else 'efd382',5,3)
        line(c,[(109,102),(109,429)],INK,13)
        halo(c,109,89,150,144,'fee394',.66)
        box(c,85,60,48,66,'ffed9f',8,4)
        box(c,76,39,66,23,INK,6,2)
        h=K.height('BEN',1.44)
        X=297+(.333+.035*K.hand_size('BEN'))*h
        box(c,X,-27,289,474,'218276',7,5)
        for y in (-60,259):
            box(c,X+33,y,177,263,'134f50',7,5)
            box(c,X+44,y+12,156,240,'30988a',6,4)
        number_plate(c,X+109,120,447,12)
        r=P.person(c,'BEN',297,651,t,1,1.44,'knock',knock=u,pj=True)
        _rings(c,X,651-.602*r['h'],u)
        rect(c,0,0,768,401,'46bb7e',.23)
        for j in range(0,401,5):rect(c,0,j,768,1,'0d382b',.15)
        oval(c,36,38,8,8,'ff5744',0)
        _txt(c,'03:07',112,51,36,111,'ffffff')
        c.restore()
        oval(c,-399,0,8,8,'6d6066',0)
        if not table:
            for d in (-1,1):_arm(c,d*407,134,d*560,340,52,'7f8f4a','ab7350')

def _mine(c,t):
    grad(c,-30,-30,1030,620,'30242a','996648')
    for j in range(8):
        for i in range(6):
            x=i*218-126*(j%2)
            y=j*81-60
            box(c,x,y,214,79,['6b4437','764b39','533638'][(i*j+2*i+j)%3],10,2)
            line(c,[(x+15,y+7),(x+185,y+7)],'e5b171',3,.32)
    for x in (80,828):
        box(c,x,-36,78,610,'6f3e27',6,6)
        line(c,[(x+15,0),(x+15,545)],'d79556',6)
    box(c,35,-32,903,88,'9c5f36',8,7)
    for x in (116,871):oval(c,x,24,12,12,'cd9769',3)
    line(c,[(729,0),(729,105)],INK,6)
    box(c,707,97,44,72,'ffebad',12,4)
    box(c,698,90,62,19,'55383a',5,3)
    halo(c,729,134,211,225,'ffba50',.75+.07*sin(t*3))

def _sepia(c):
    c.save()
    c.set_operator(cairo.OPERATOR_HSL_COLOR)
    rect(c,-40,-40,1050,630,'aa744a',.95)
    c.restore()
    rect(c,-25,-25,1010,590,'f7b55b',.12)
    for i in range(90):
        x=i*507%967;y=i*83%541
        line(c,[(x,y),(x+1,y+3)],'ffecc6',1.7,.26)

def _baby(c,x,y,s):
    with at(c,x,y,s,-.28):
        box(c,-41,-44,200,90,'f6db9c',42,5)
        for j in range(3):line(c,[(48+j*22,-36),(84+j*22,31)],'c88b53',6)
        oval(c,0,-14,63,62,'ffcca2',5)
        for j in range(4):oval(c,-28+j*16,-69,16,11,'55392e',0)
        for d in (-1,1):
            line(c,[(d*14,-16),(d*23,-12),(d*32,-16)],INK,4)
            oval(c,d*39,1,13,6,'eb936f',0)
        oval(c,0,9,6,5,'8c4f3b',1)

def _portrait(c,t):
    import sc_people as P
    _mine(c,0)
    box(c,207,181,139,413,'7f4933',16,6)
    for j in range(4):box(c,218,206+70*j,92,41,'c4884e',4,4)
    box(c,231,462,285,97,'c07d49',8,5)
    r=P.person(c,'GRANDPA',365,563,0,1,1.36,'sit',emo='smile',face_yaw=.17,
               motion_yaw=.45,face_roll=.075,reach={'l':(-.2,-.34),'r':(.245,-.23)})
    x,y=r['hands']['l']
    stick(c,x,y,409,d=-1)
    grasp(c,'GRANDPA',r,'l')
    _baby(c,427,415,.87)
    grasp(c,'GRANDPA',r,'r')
    _sepia(c)

def photo(c,x,y,m,t=0,rot=0):
    with at(c,x,y,m/4800,rot):
        _page(c,-491,-288,982,576,'ffedca')
        c.translate(-480,-270)
        c.rectangle(15,9,930,520);c.clip()
        _portrait(c,t)

@_insert
def ins_photo(c,u,t):
    _metal(c,t)
    photo(c,480,269,3940+188*u,t,-.04)

@_insert
def ins_photo_alive(c,u,t):
    import sc_people as P
    _mine(c,t)
    grad(c,0,466,965,92,'bc885c','664332')
    box(c,0,0,216,534,'674139',4,6)
    for j in range(9):
        box(c,-43,j*69-18,248,68,'95644c',9,4)
        line(c,[(112,j*69-8),(198,j*69-8)],'d09768',6)
    # The stick tip contacts the wall at all three beats.
    v=min(1.2,max(0,(u-.13)/.52))
    lean=1-ease((u-.12)/.16)
    hit=_knocks(v)
    x=435-87*lean
    r=P.person(c,'GRANDPA',x,491,t,-1,.96,'idle',face_yaw=-1.07,motion_yaw=-.94,
               blink=lean,lean=-.12*lean,arms_front=True,reach={'l':(-.14-.11*hit,-.52)},emo='focused')
    a,b=r['hands']['l']
    end=216+35*(1-hit)*(1-lean)
    pts=[(end,b-23),(a,b),(a+104,b+29),(a+120,b+15)]
    line(c,pts,INK,23)
    line(c,pts,'ce8345',16)
    line(c,[(a+79,b+14),(a+76,b+29)],'ffe28d',7)
    grasp(c,'GRANDPA',r,'l')
    _rings(c,216,b-23,v)
    for x in (620,788):
        box(c,x-69,444,140,44,'362229',9,4)
        line(c,[(x-66,485),(x+66,485)],'d79861',5)
        box(c,x,-25,28,500,'47302a',3,4)
        for j in range(13):box(c,x-25,456-j*38.95,77,9,'edb16e',3,3)
    c.save();c.rectangle(488,-20,446,481);c.clip()
    for i,who in enumerate(('DRIVER','DAD')):
        q=max(0,(u-.54-i*.09)*2.64)
        if q:
            k=205/K.height(who,1)
            miner=P.person(c,who,620+168*i-38,689.7-683*q,q*683/(205*.19*.7),1,k,'climb',hat='cap',hat_col='ba803b',outfit=dict(top='925b3a'))
            mx,my,mr=miner['head']
            halo(c,mx+mr,my-mr*.66,26,24,'ffe285',.71)
            oval(c,mx+mr*.92,my-mr*.67,6,7,'fff6cc',2)
    c.restore()
    falling(c,216,38,667,403,t,.32)
    _sepia(c)

@_prop
def stone(c):
    poly(c,[(-45,-21),(-17,-69),(28,-66),(64,-25),(54,26),(5,31)],'837a73',5)
    poly(c,[(-40,-22),(-14,-62),(24,-59),(4,-31)],'c7b8a7',0)
    line(c,[(4,-30),(44,17)],'6a615e',4)

def half_string(c,x,y,m,d=1,rot=0,t=0):
    """Overlay after grasp. Milo's cut end around the hand."""
    with at(c,x,y,m/1000,rot,d):
        for i in (-1,1):
            string(c,-38,i*7-6,39,i*7+4,8,6)
        string(c,34,4,51+15*sin(3*t),133,8,17)
        for a in (-1,1):
            line(c,[(51+15*sin(3*t),133),(51+15*sin(3*t)+a*6,146)],RED,3)

@_insert
def ins_string_knot(c,u,t):
    """c08_n9. A repaired thread joins the two bare feet."""
    _boards(c,True)
    for x,d,s in [(211,-1,1.12),(769,1,.88)]:
        with at(c,x,162+7*sin(t*2+d),s,0,d):
            _foot(c,0,0,milo=d==1)
            string(c,-127,51,-39,51,11,13)
    string(c,331,228+7*sin(t*2-1),664,217+7*sin(t*2+1),10,58-37*ease(u),True)
    halo(c,493,265,151,134,'ffd978',.18)


def _breakfast(c,u,t,pose=None):
    import sc_people as P
    from la_core import plant
    grad(c,-30,-30,1020,600,'f8d39a','b56849')
    box(c,-49,-45,329,271,'935747',9,5)
    grad(c,-15,-20,277,225,'f6b9a3','fff5ce')
    for x in (51,142,231):
        box(c,x-38,123,76,127,'fff7d9',2,3)
        poly(c,[(x-44,123),(x,77),(x+43,123)],'cc6347',3)
        box(c,x-10,155,21,48,'a67d65',3,2)
    box(c,87,-29,19,245,'fff0c3',2,3)
    box(c,-18,202,316,31,'ffe3a9',6,4)
    plant(c,193,202,.64)
    box(c,692,156,321,28,'954729',5,4)
    for i,col in enumerate(('b45039','70876a','d59249')):
        x=716+i*91
        box(c,x,59+i*15,69,96-i*15,col,13,4)
        box(c,x-2,52+i*15,73,18,'682f29',4,3)
        box(c,x+8,108,54,30,'faddb0',4,2)
    halo(c,87,34,508,454,'fff5ba',.72)
    box(c,273,103,415,734,'a95936',54,7)
    box(c,294,120,373,650,'d4834f',35,4)
    box(c,239,708,471,67,'94533c',11,5)
    with at(c,0,307):_boards(c)
    box(c,137,331,686,146,'d79a5a',40,4)
    for j in range(12):line(c,[(172+j*55,342),(172+j*55,461)],'f5cc86',11)
    if pose:
        pose(c,t)
    else:
        cereal(c,480,454,1510,t)
        # The curved milk line hides the bottom of his face.
        c.save()
        c.move_to(0,0);c.line_to(960,0);c.line_to(960,307);c.line_to(618,307)
        c.curve_to(560,346,400,346,342,307);c.line_to(0,307);c.close_path();c.clip()
        P.person(c,'MILO',480,923,t,1,3.35,'sit_asleep',day=True,torch=False,string=False,
                 face_yaw=0,motion_yaw=0,face_roll=.16+.017*sin(t*2),no_shadow=True)
        c.restore()
        for x,y in [(385,321),(414,331),(448,338),(523,336),(550,330),(578,320)]:
            oval(c,x,y,15,9,'d48436',1.5)
            oval(c,x,y,6,4,'fff9dc',0)
        oval(c,503,311,10,6,'fff7da',0)
        oval(c,512,318,5,9,'fff7da',0)
    line(c,[(589,335),(766,240)],INK,17)
    line(c,[(589,335),(766,240)],'d0cebf',11)
    oval(c,585,335,25,10,'e3d8c7',2)
    string(c,-60,413,1036,428,7,65)
    for j in range(22):_grain(c,284+j*16,482-15*cos(j*.18)+sin(j)*8,4+j%4)
