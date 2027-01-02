"""Enemy King props in pixels per metre and full-frame inserts."""
from contextlib import contextmanager
from math import sin,cos,pi,atan2,hypot
from functools import wraps
import cairo
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import hexmix,box,rect,line,oval,poly,label,halo,grad,dk,lt
from la_hands import ball

INK='382839'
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

BLUE='2879dc'
RED='b3262e'
WHITE='fff5df'
GOLD='efaf42'
WOOD='965033'
IRON='777783'

def _cord(c,pts,w,col='fffdf0'):
    for color,k,dy in [(INK,1.42,0),('c49870',1,0),(col,.78,-.11)]:
        line(c,[(x,y+w*dy) for x,y in pts],color,k*w)

def _lace(c,x,y,size,p,n,ends=None):
    with at(c,x,y,size/100):
        for d in (-1,1):
            q=ease(p*2)
            tip_x,tip_y=d*(91-66*q),68-39*q
            if ends:
                X,Y,release=ends[d]
                tip_x=tip_x*release+(X-x)*100/size*(1-release)
                tip_y=tip_y*release+(Y-y)*100/size*(1-release)
            pts=[]
            for j in range(21):
                f=j/20
                pts.append((tip_x*f+d*3*sin(f*2*pi),tip_y*f+5*sin(pi*f)))
            _cord(c,pts,6)
        for i,a in enumerate((-1.15,1.15,0)[:n]):
            q=ease(p*n-i)
            if q<.02:continue
            with at(c,0,0,1,a):
                _cord(c,[(q*13*sin(j*pi/16)*(1-.26*cos(j*pi/16)),q*23*(cos(j*pi/16)-1)) for j in range(33)],7)
        if p>.04:
            oval(c,0,0,9,7,'ddb389',2)
            line(c,[(-4,3),(3,-4)],WHITE,6)

def knot(c,x,y,size,progress=1):
    _lace(c,x,y,size,progress,3)

def bow2(c,x,y,size,progress=1):
    _lace(c,x,y,size,progress,2)

def lace_open(c,x,y,size):
    bow2(c,x,y,size,0)

def string_line(c,points,knots=0,width=5):
    pts=list(points)
    if len(pts)<2:return
    _cord(c,pts,width)
    seg=[(a,b,hypot(b[0]-a[0],b[1]-a[1])) for a,b in zip(pts,pts[1:])]
    total=sum(s for a,b,s in seg)
    if isinstance(knots,(int,float)):
        knots=[(i+.5)/knots for i in range(int(knots))]
    for f in knots:
        r=total*f
        for (x,y),(X,Y),s in seg:
            if s and r<=s:
                with at(c,x+(X-x)*r/s,y+(Y-y)*r/s,1,atan2(Y-y,X-x)):
                    knot(c,0,0,width*6)
                break
            r-=s

def string_waist(c,x,y,m,turns=9,t=0):
    with at(c,x,y,m/1000):
        for i in range(turns):
            string_line(c,[(j*14,8*i+23*(1-(j/16)**2)+j*sin(i*3)) for j in range(-16,17)],[(.14+i*.29)% .84+.08],9)
        knot(c,-193,13,78)

def coil(c,x,y,m,turns=5):
    with at(c,x,y,m/1000):
        for i in range(turns):
            string_line(c,[((125-i*10)*cos(j*pi/24),(97-i*10)*sin(j*pi/24)) for j in range(49)],[(i*.27)%1],9)

def throw_arc(c,start,end,u,height=380,knots=6,width=6):
    x,y=start
    X,Y=end
    fs=[ease(u)*i/40 for i in range(41)]
    pts=[(x+(X-x)*f,y+(Y-y)*f-4*f*(1-f)*height) for f in fs]
    if u>0:
        fs=[(i+.5)/knots for i in range(knots)] if isinstance(knots,int) else knots
        string_line(c,pts,[f/ease(u) for f in fs if f<=ease(u)],width)
    return pts[-1]

def tight(c,start,end,u=1,knots=3,width=6):
    return throw_arc(c,start,end,1,-(1-ease(u))*160,knots,width)

def _prop(fn):
    def draw(c,x,y,m,d=1,rot=0,**kw):
        with at(c,x,y,m/1000,rot,d):fn(c,**kw)
    draw.__name__=fn.__name__
    draw.__doc__=fn.__doc__
    return draw

@_prop
def plate(c,col=WHITE):
    oval(c,0,6,136,41,dk(col,.25),5)
    oval(c,0,0,138,37,col,4)
    oval(c,0,0,104,23,dk(col,.13),2)
    oval(c,0,4,95,18,col,0)

@_prop
def helmet(c,flat=False,strap=True,tied=False,tiny=False):
    if flat:return plate(c,0,0,1650)
    if strap:
        pts=[(-181,31),(-144,212),(-90,254),(0,274),(90,254),(144,212),(181,31)]
        line(c,pts,INK,27)
        line(c,pts,'975838',18)
        line(c,pts,'efb76e',3)
    oval(c,0,12,219,163,WHITE,7)
    oval(c,27,21,186,141,'dcccb7',0)
    oval(c,-22,-12,189,132,WHITE,0)
    for d in (-1,1):
        line(c,[(d*56,-143),(d*94,-86),(d*108,46)],'c59666',5)
        for j in range(7):line(c,[(d*96,12*j-49),(d*96,12*j-43)],'d5ae8f',3)
    box(c,-230,44,460,61,'e1c7a7',24,7)
    box(c,-223,49,445,29,WHITE,13,0)
    for i in (-188,188):oval(c,i,77,11,11,'ab8050',4)
    oval(c,0,129,192,40,'776052',6)
    oval(c,0,132,168,31,'443039',0)
    if strap and (tied or tiny):knot(c,0,274,155)

@_prop
def crown(c,gold=False,flat=False,white=False):
    gold=gold or white
    base,lit,dim=(GOLD,'fff39a','9c551f') if gold else (IRON,'e4dcd6','393542')
    if flat:return plate(c,0,0,1550,col=base)
    h=212 if gold else 132
    poly(c,[(-210,-h),(-107,-22),(-68,-h+12),(0,-23),(68,-h+12),(107,-22),(210,-h),(185,81),(0,98),(-185,81)],base,8)
    poly(c,[(-198,-h+26),(-115,-16),(-161,30)],lit,0)
    poly(c,[(198,-h+32),(180,76),(83,86)],dim,0)
    line(c,[(-183,30),(0,46),(183,30)],dim,18)
    line(c,[(-183,24),(0,40),(183,24)],lit,5)
    for i in range(-2,3):oval(c,i*74,71-4*abs(i),9,9,lit,3)

def crown_white(c,x,y,m,d=1,rot=0,**kw):crown(c,x,y,m,d,rot,gold=True,**kw)
crown_red=crown

@_prop
def biscuit(c,dust=True,plain=False):
    if plain:                                    # exA: small round biscuit, a bite out of it, docker holes, grey dust
        c.save();c.rectangle(-90,-70,180,140);c.new_sub_path();c.arc(50,-12,19,0,2*pi);c.new_sub_path();c.arc(38,-26,13,0,2*pi)
        c.set_fill_rule(cairo.FILL_RULE_WINDING)
        c.restore();c.push_group()
        oval(c,0,8,55,26,'a9682f',3);oval(c,0,0,55,25,'e9b566',3);oval(c,0,-1,46,19,'f2c67c',0)
        for a,b in ((-26,-6),(-10,-10),(6,-10),(-32,4),(-15,2),(2,1),(18,2),(-20,11),(-2,12),(14,11)):oval(c,a,b,2.4,1.5,'a9682f',0)
        if dust:
            for a,b,r in ((-22,-5,19),(4,4,22),(-34,5,11)):oval(c,a,b,r,r*.36,'cfc9bd',0,.55)
        c.set_operator(cairo.OPERATOR_CLEAR)
        for a,b,r in ((53,-10,17),(41,-23,13),(57,6,11)):c.arc(a,b,r,0,2*pi);c.fill()
        c.set_operator(cairo.OPERATOR_OVER);c.pop_group_to_source();c.paint()
        for a,b in ((72,14),(84,8),(66,24)):oval(c,a,b,3.6,2.4,'e9b566',1)
        return
    oval(c,0,6,55,27,'a45532',3)
    oval(c,0,0,56,25,'f3b762',3)
    for i in range(15):
        oval(c,40*cos(i*2.4)*(i/15)**.5,18*sin(i*2.4)*(i/15)**.5,4,2.4,'783227',0)
    if dust:
        for i in range(32):
            oval(c,44*cos(i*2.4)*sin(i),17*sin(i*2.4),4+i%6,3+i%5,'cec4ad',0,.73)

@_prop
def sausage(c):
    pts=[(j*10,10-.3*j*j) for j in range(-9,10)]
    for d in (-1,1):poly(c,[(d*98,-20),(d*118,-42),(d*126,-18)],'9c372c',4)
    for col,w,y in [(INK,53,0),('ae3e25',45,0),('ee6a38',32,-5),('ffc77b',6,-13)]:
        line(c,[(x,a+y) for x,a in pts],col,w)

@_prop
def key(c,string=False):
    if string:line(c,[(-105,-222),(0,-86),(105,-222)],INK,6)
    for col,w in [(INK,24),(GOLD,17)]:
        line(c,[(0,-24),(0,79),(30,79),(30,62)],col,w)
        line(c,[(0,43),(23,43)],col,w)
        line(c,[(32*sin(i*pi/16),-52+32*cos(i*pi/16)) for i in range(33)],col,w)
    line(c,[(-4,-17),(-4,68)],WHITE,4)
house_key=key

@_prop
def pillow(c,col=WHITE):
    poly(c,[(-314,-184),(-190,-153),(0,-177),(190,-153),(314,-184),(285,-48),(300,92),(320,177),(195,143),(0,175),(-200,146),(-316,177),(-284,20)],dk(col,.16),7)
    oval(c,-4,-14,287,155,col,0)
    for d in (-1,1):
        for q in (-1,1):line(c,[(d*283,q*150),(d*220,q*105)],dk(col,.25),6)

@_prop
def blanket(c,col='753e61'):
    box(c,-422,-260,844,520,col,43,8)
    box(c,-400,-236,800,472,lt(col,.14),30,5)
    for i in range(21):
        x,y=(i%7-3)*116,(i//7-1)*144
        poly(c,[(x+sin(j*pi/5)*r,y-cos(j*pi/5)*r) for j,r in enumerate([51,22]*5)],'ffdc83',3)
    for i in range(22):line(c,[(i*37-390,252),(i*37-398,288)],'f3cd95',15)

@_prop
def paint_pot(c):
    line(c,[(-101,-90),(-81,-169),(0,-202),(81,-169),(101,-90)],INK,10)
    box(c,-110,-106,220,211,'978477',20,7)
    rect(c,-83,-89,34,178,'c4b3a0')
    oval(c,0,-104,111,28,WHITE,6)
    for x,h in [(-63,44),(20,112),(49,70)]:line(c,[(x,-92),(x,h-92)],WHITE,31)

@_prop
def brush(c,col=WHITE):
    box(c,-17,-45,34,207,WOOD,15,5)
    box(c,-64,-156,128,130,'bc8756',9,6)
    for i in range(9):line(c,[(-56+14*i,-148),(-56+14*i,-109+14*sin(i))],col,13)
    box(c,-67,-73,134,54,IRON,7,6)
    line(c,[(-54,-61),(-27,-61)],WHITE,6)

@_prop
def scroll(c):
    box(c,-95,-148,190,296,'ffe1a4',10,5)
    for y in (-140,140):
        box(c,-122,y-19,244,38,'df9e5c',16,5)
        oval(c,107,y,12,15,WOOD,3)
    for i in range(7):line(c,[(-66,i*24-90),(51+16*sin(i),i*24-90)],WOOD,5)
    oval(c,41,91,24,23,RED,3)

@_prop
def lantern(c,t=0):
    halo(c,0,0,450,450,'ffaf39',.55+.06*sin(8*t))
    oval(c,0,-122,46,64,IRON,7)
    oval(c,0,-122,34,49,INK,0)
    box(c,-87,-105,174,210,'ffad36',29,10)
    oval(c,0,26,46,69+9*sin(t*9),'fff89b',0)
    for d in (-1,1):
        line(c,[(d*61,-99),(d*61,97)],INK,10)
        box(c,-100,d*108-17,200,34,'664641',12,7)

@_prop
def scarf(c,col=RED,t=0):
    pts=[(i*30,34*sin(.42*i-t*4)+i*3) for i in range(-10,11)]
    line(c,pts,INK,108)
    line(c,pts,col,96)
    for x,y in pts[::4]:line(c,[(x,y-38),(x,y+38)],lt(col),18)

@_prop
def flag(c,col=RED,t=0):
    line(c,[(0,0),(0,-1240)],INK,33)
    line(c,[(0,0),(0,-1240)],WOOD,22)
    oval(c,0,-1240,27,27,GOLD,5)
    a=[(j*22,-1210+52*sin(j*.22-t*5)*j/28) for j in range(29)]
    poly(c,a+[(x,y+372) for x,y in a[::-1]],col,7)
    line(c,[(x,y+323) for x,y in a],lt(col),15)

@_prop
def three_plates(c,fade=0,flat=False):
    for i in (-1,0,1):
        c.push_group()
        plate(c,i*374,0,1000,col=IRON if flat and i==1 else WHITE)
        c.pop_group_to_source()
        c.paint_with_alpha(1-ease(fade) if i else 1)

@_prop
def cake(c):
    plate(c,0,72,1710)
    box(c,-196,-51,392,145,'cc633d',36,5)
    rect(c,-192,21,384,26,'ffdeb0')
    for j in range(-4,5):oval(c,j*42,-23,24,34+14*sin(j),WHITE,2)
    oval(c,0,-55,199,104,WHITE,6)
    for j in range(18):oval(c,176*sin(j*pi/9),-55+86*cos(j*pi/9),13,11,RED,2)
    oval(c,0,-52,79,62,SK,5)
    poly(c,[(-79,-41),(-97,-88),(-68,-84),(-76,-116),(-27,-104),(-4,-138),(12,-114),(65,-125),(54,-108),(98,-91),(79,-42),(34,-82),(0,-63),(5,-79),(-48,-60),(-44,-78)],'46282c',4)
    for d in (-1,1):
        oval(c,d*33,-44,9,12,INK,0)
        oval(c,d*33-3,-49,3,3,WHITE,0)
        oval(c,d*53,-28,12,5,'eb8a75',0)
    line(c,[(-14,-26),(0,-18),(14,-26)],INK,5)
    poly(c,[(-56,0),(0,12),(56,0),(40,19),(-30,20)],BLUE,3)

def _wheel(c,x,r,roll):
    with at(c,x,-r,r/100,roll):
        for size,col in [(100,INK),(94,IRON),(76,'48424c'),(63,'9c9286'),(27,INK),(19,GOLD)]:
            oval(c,0,0,size,size,col,0)
        for j in range(8):
            oval(c,45*cos(j*pi/4),45*sin(j*pi/4),6,6,'e6d7ca',2)

@_prop
def cart(c,t=0,roll=0):
    line(c,[(-1020,-978),(-607,-966),(395,-966)],INK,48)
    for x in (-554,554):line(c,[(x,-970),(x,-1930)],WOOD,39)
    box(c,-655,-995,1310,672,RED,60,12)
    for x in (-392,392):_wheel(c,x,245,roll)
    box(c,-705,-1027,1410,81,'e9b654',17,11)
    box(c,-767,-2050,1534,234,RED,80,14)
    for i in range(9):
        box(c,-765+i*170,-1970,170,242,WHITE if i%2 else RED,64,9)
    with at(c,0,0,1,d=-1 if c.get_matrix().xx*c.get_matrix().yy<c.get_matrix().xy*c.get_matrix().yx else 1):
        label(c,'HOT DOGS',0,-645,193,WHITE)
    for i in range(4):sausage(c,i*237-320,-1060,1000)
    FX.smoke_column(c,0,-1092,t,460,k=.4)
hotdog_cart=cart

@_prop
def steamroller(c,t=0,driver=True,smoke=True,roll=0,angry=False):
    if smoke:FX.smoke_column(c,755,-1870,t,1350,dark=.56,drift=-.48)
    box(c,-1410,-791,2440,271,'4c4047',38,20)
    if driver:
        from ek_people import person
        person(c,'WHITE3' if driver is True else driver,-746,-790,t,1,1000/K.PPM,
               view='three',mood='angry' if angry else 'focused',look=(.8,.17),no_shadow=True)
    box(c,652,-1940,207,876,'54434a',32,20)
    box(c,593,-1980,317,145,INK,21,15)
    box(c,-221,-1481,1426,769,'b4652b',137,22)
    box(c,-201,-1438,1378,489,'e6a343',110,0)
    for i in range(7):box(c,37+i*90,-1321,43,290,'5e3a32',19,6)
    oval(c,1110,-1265,128,128,INK,10)
    oval(c,1137,-1281,94,92,'fff09e',0)
    box(c,-1444,-1140,1354,546,'8d372b',64,19)
    line(c,[(-1362,-1072),(-164,-1072)],GOLD,35)
    _wheel(c,-860,468,roll*1.25)
    _wheel(c,862,585,roll)
    line(c,[(18,-851),(862,-585)],INK,128)
    line(c,[(18,-864),(862,-598)],GOLD,76)
    oval(c,862,-585,81,81,IRON,16)

def map_roller(c,x,y,m,d=1,rot=0,**kw):
    steamroller(c,x,y,.05*m,d,rot,driver=False,smoke=False,**kw)
roller=steamroller
little_roller=map_roller

def splash(c,x,y,t,size=350):
    c.save();c.push_group()
    FX.splash(c,x,y,t,size)
    c.pop_group_to_source();c.paint_with_alpha(.7);c.restore()
soft_splash=splash
confetti=FX.confetti

def mist(c,x,y,t,size=600):
    for i in range(5):
        halo(c,x+size*(sin(i*7+t*.4)*.62),y+size*.12*cos(i+t),size*.76,size*.22,'fff7de',.21)

def mud(c,x,y,t,size=240):
    for j in range(20):
        u=t*(1.2+j%5*.11)
        if 0<u<1:
            r=size*.018*(1+j%4)*(1-u)
            oval(c,x+size*u*sin(j*7),y-size*3*u*(1-u)*(.36+j%6*.12),r,r*1.4,'835035',0)

def wood_dust(c,x,y,t,size=300):
    FX.dust(c,x,y,t,size,col='deb67c')
    for j in range(12):
        u=t*(1+j%4*.18)
        if 0<u<1:
            with at(c,x+size*u*sin(j*4),y-size*2*u*(1-u),size*(1-u),j+t*7):
                poly(c,[(0,0),(.11,0),(.02,.03)],'ffce82',0)

def _insert(fn):
    @wraps(fn)
    def draw(c,u,t,*a,**kw):
        with at(c,960,540,1+.065*u):
            c.translate(-960,-540)
            fn(c,u,t,*a,**kw)
    return draw

def _boards(c,col='a06244'):
    grad(c,-500,-400,3000,1900,dk(col),col)
    for i in range(-2,8):
        y=212*i
        line(c,[(-500,y),(2500,y)],dk(col,.67),12)
        line(c,[(-500,y+10),(2500,y+10)],lt(col,.22),5,.6)
        for j in range(13):
            x=(j*541+i*311)%2700-460
            Y=y+25+j*14
            line(c,[(x,Y),(x+123,Y+6),(x+280+130*sin(j),Y-3)],dk(col),3+j%6,.33)
        for x in (142,1.52):
            oval(c,x,y+45,14,12,dk(col,.64),0)
            line(c,[(x-7,y+39),(x+6,y+48)],lt(col),3)
    halo(c,642,306,1280,970,'ffe599',.22)

def _arm(c,x,y,X,Y,r,col,skin=SK):
    for w,k in [(2.34,INK),(2.17,dk(col)),(1.92,col)]:
        line(c,[(x,y),(X,Y)],k,w*r)
    ang=atan2(Y-y,X-x)
    with at(c,X,Y,r/100,ang):
        box(c,-178,-121,97,242,lt(col,.23),30,7)
        line(c,[(-148,-100),(-148,94)],dk(col,.16),8)
    ball(c,X,Y,r,skin)

def _house(c,x,y,s,col=RED,light=1):
    with at(c,x,y,s/200):
        box(c,-84,-151,168,151,col,4,5)
        box(c,41,-215,29,90,dk(col),3,4)
        poly(c,[(-104,-142),(0,-245),(104,-142)],dk(col,.25),6)
        line(c,[(-104,-146),(0,-249),(104,-146)],lt(col,.22),8)
        box(c,-22,-73,44,73,WOOD,7,4)
        for d in (-1,1):
            box(c,d*48-21,-126,42,53,hexmix(INK,'ffda6c',light),5,5)
            if light:halo(c,d*48,-95,72,75,'ffdc70',.52*light)

def _shoe(c,x,y,s=1):
    with at(c,x,y,s):
        halo(c,0,241,721,131,INK,.75)
        box(c,-420,-535,341,565,'363040',62,13)
        box(c,-451,-250,396,413,'e4cfb9',72,13)
        poly(c,[(-426,-158),(-113,-168),(163,0),(377,18),(480,107),(480,202),(-434,202)],WHITE,12)
        oval(c,300,103,181,90,WHITE,0)
        box(c,-464,152,972,92,'cdb099',37,11)
        line(c,[(-433,179),(468,179)],WHITE,18)
        for j in range(3):
            a,b=-220+92*j,-77+42*j
            oval(c,a,b,23,23,INK,3)
            _cord(c,[(a,b),(a+32,b-52)],21)
        line(c,[(-416,-104),(-371,108),(14,122)],'bc9a8a',9)

@_insert
def ins_knot_close(c,u,t):
    _boards(c)
    _shoe(c,945,613,1.52)
    knot(c,945,613,636)

@_insert
def ins_knot_steps(c,u,t,hands='king',deck=None):
    king=hands=='king'
    if deck:deck(c)
    else:_boards(c,'514858' if king else 'ab6940')
    _shoe(c,960,625,1.27)
    p=min(1,max(0,(u-.03)/.87))
    ends={}
    for d in (-1,1):
        X=960+d*(281+65*cos(6*pi*p)+393*ease((u-.82)*6))
        Y=604-92*sin(p*3*pi+d*.8)
        _arm(c,960+d*1350,-264,X,Y,173 if king else 141,RED if king else BLUE)
        ends[d]=(X,Y,ease((u-.68)/.14))
    _lace(c,960,625,515,p,3,ends)

@_insert
def ins_two_knots(c,u,t):
    _boards(c,'754232')
    helmet(c,489,98,2140,tied=True)
    c.save();c.rectangle(961,-400,1500,2000);c.clip()
    _boards(c,'895633')
    _shoe(c,1437,684,1.02)
    knot(c,1437,684,332)
    c.restore()
    line(c,[(960,-320),(960,1460)],INK,18)

@_insert
def ins_helmet_dark(c,u,t):
    rect(c,-500,-400,3000,1900,'09070f')
    c.save()
    for x in (535,1385):
        with at(c,x,625+10*sin(t*6),1,.054 if x<900 else -.054):
            c.rectangle(-340,-75,680,150)
    c.clip()
    _boards(c,'b29373')
    for d in (-1,1):
        a=u*3+d*.8
        with at(c,960+d*(273+115*u),592+109*u+68*sin(a*pi),.44+.76*u):
            box(c,-135,-799,270,791,'91222c',50,12)
            box(c,-182,-165,364,174,'942331',72,11)
            box(c,-188,-34,376,58,INK,21,6)
            line(c,[(-123,-74),(-79,-105)],'d96048',17)
    c.restore()

def _rule(c,u,gap):
    grad(c,-500,-400,3000,1900,'48364c','e39262')
    for i in range(-2,9):
        q=1 if gap else 1-ease((u-.54-max(i,0)*.045)*12)
        _house(c,90+i*301,587,289,hexmix('492b40',RED,q),q)
    c.save();c.rectangle(-500,586,3000,1000);c.clip();_boards(c,'92634a');c.restore()
    q=ease(u/.54)
    a=.48 if gap else q*.84
    h=842-(175 if gap else 213*(1-q))
    halo(c,960,837,636,89,INK,.61)
    with at(c,1150,h,1.49,a):
        crown(c,-185,-81,1000)
    if gap:
        box(c,1175,651,103,184,'f8ca78',9,7)
        for i in range(9):line(c,[(1178,662+i*20),(1220+22*(i%2),662+i*20)],INK,6)
    elif .54<u<.8:wood_dust(c,1150,835,(u-.54)*4,213)

@_insert
def ins_crown_rule(c,u,t):_rule(c,u,False)
@_insert
def ins_crown_gap(c,u,t):_rule(c,u,True)

@_insert
def ins_tagged(c,u,t):
    grad(c,-500,-400,3000,1900,'f6d6a8','ae6345')
    rect(c,-500,982,3000,557,'a26743')
    for j in range(10):_house(c,j*297-350,982,295,WHITE)
    box(c,699,-550,520,921,SK,181,10)
    def coat(col):
        for d in (-1,1):
            line(c,[(960+d*331,460),(960+d*582,1480)],INK,408)
            line(c,[(960+d*331,460),(960+d*582,1480)],dk(col,.13),384)
        box(c,516,238,888,1400,col,178,15)
        for d in (-1,1):
            poly(c,[(960,551),(960+d*423,293),(960+d*311,135),(960,311)],dk(col,.23),10)
        for i in range(4):oval(c,960,599+i*172,43,43,GOLD,8)
    coat(WHITE)
    c.save();c.rectangle(-500,-400,3000,2000*ease((u-.37)*2.45));c.clip();coat(RED);c.restore()
    _arm(c,2320,42,1450+864*(1-ease(u*3)+ease((u-.6)*3)),348,174,RED)

@_insert
def ins_string572(c,u,t,touch=False):
    grad(c,-500,-400,3000,1900,'352734','74423f')
    for j in range(8):
        y=32+j*142+(119 if j>=5 else 0)-(96 if j<=3 else 0)
        pts=[(i*65-535,y+48*sin(i*.12+j*.29)) for i in range(47)]
        fs=[(i+.5)/9 for i in range(9) if touch or j!=4 or i!=4]
        string_line(c,pts,fs,24)
    if touch:_arm(c,1210,1550,413+1088*u,574+28*sin(t*7),139,BLUE)
    else:knot(c,960,566,291,ease(u*1.5))

@_insert
def ins_week(c,u,t):
    grad(c,-500,-400,3000,1900,'ebc594','fff4c7')
    oval(c,960,1080,2150,740,'c6ae55',0)
    rect(c,-500,747,3000,850,'bd8552')
    x=-705+3080*ease(u)
    for painted in (False,True):
        c.save()
        if painted:
            c.move_to(-550,-500)
            for j in range(42):c.line_to(x+16*sin(j*9),j*45-430)
            c.line_to(-550,1510);c.close_path();c.clip()
        for i in range(-1,5):
            _house(c,235+i*484,756,450,WHITE if painted else RED)
        halo(c,1260,982,224,54,INK,.65)
        OB.cat(c,1260,982,764,col=WHITE if painted else 'd87538',look=cos(t*5))
        c.restore()
    with at(c,x,545,1,-.09):
        line(c,[(0,-344),(168,-344),(168,362),(216,415),(216,590)],INK,34)
        box(c,-104,-433,208,879,WHITE,82,9)
        line(c,[(-51,-351),(-51,369)],'e7cab1',31)
        _arm(c,581,1140,216,337,111,WHITE,'bc7652')

@_insert
def ins_closed(c,u,t):
    _boards(c,'633d33')
    for x in range(-2,9):box(c,242*x,-380,235,1830,'975134',23,10)
    box(c,485,12,950,219,'e8bb6e',24,9)
    label(c,'SCHOOL',960,174,152,INK)
    with at(c,960,292,1,.33*sin(11*u)*(1-u)):
        line(c,[(-514,235),(0,0),(514,235)],INK,20)
        oval(c,0,0,26,26,GOLD,6)
        box(c,-720,218,1440,424,'601f2a',32,11)
        box(c,-710,206,1420,409,RED,28,9)
        box(c,-680,232,1360,353,'ffdf98',20,4)
        label(c,'CLOSED',0,500,265,'802325')
        q=ease((u-.2)*2)
        _arm(c,-1430,1320,-646-811*q,550+693*q,130,BLUE)

@_insert
def ins_mattress(c,u,t):
    _boards(c,'673527')
    halo(c,940,567,1021,754,'ffbc4a',.53)
    with at(c,960,615,1,-.052):
        for i,ch in enumerate('RUBY'):
            for dy,color in [(7,'f4b569'),(0,'542820')]:
                with at(c,i*267-406,93+dy,1,.056*cos(i*5)):
                    label(c,ch,0,0,294,color)
                    line(c,[(-63,-3),(41,-181)],color,4)
    y=947-620*ease(u*1.52)
    with at(c,960,y,1,-.057):
        box(c,-1480,-1269,2960,1269,'dfb180',93,14)
        for i in range(-7,8):
            for j in range(7):
                oval(c,i*208,-106-j*148,26,19,'ba8055',3)
        line(c,[(-1450,-33),(1450,-33)],WHITE,19)
        blanket(c,0,-983,3060)
        _arm(c,1583,691,574,-9,142,BLUE)

@_insert
def ins_map(c,u,t):
    _boards(c)
    box(c,55,37,1810,1000,'f5d79b',22,12)
    box(c,91,73,1738,930,'ffebba',6,4)
    for i in range(18):
        x=216+i*91
        line(c,[(x,105),(x,973)],WOOD,2,.16)
    line(c,[(987,80),(933,297),(1023,756),(912,996)],'69ab99',201)
    for j in range(16):box(c,737+31*j,405,31,266,'bb8055',3,3)
    for j in range(5):
        for i in range(5):_house(c,1186+i*124,253+175*j,107,RED if j==2 else WHITE,j==2)
    q=ease(u)
    for j in range(8):
        x=299+j%2*319+q*193
        y=311+j//2*203
        halo(c,x,y,154,31,WOOD,.54)
        map_roller(c,x,y,1451)
    _arm(c,-480,923,161+q*193,636,123,WHITE)
    oval(c,-7+q*193,678,28,28,GOLD,4)

def _river(c,t,y=0):
    grad(c,-500,y,3000,1570,'2b5058','6c9791')
    for j in range(102):
        x=(j*1067+87*sin(j*12)+118*t)%2840-530
        Y=y+(j*207+126*cos(j))%1420
        line(c,[(x,Y),(x+83,Y-6),(x+131+j%7*18,Y+1)],'f6ecc8' if j%3 else INK,6+j%12,.24)

def _post(c,x,y,s,angle=0):
    with at(c,x,y,s,angle):
        box(c,-56,0,112,712,'704030',8,6)
        box(c,-49,6,39,696,'a36741',6,0)
        for i in range(8):
            line(c,[(i*12-42,70),(i*12-41,331),(i*12-44,640)],INK,2,.26)
        for j in (36,121):
            box(c,-60,j,120,32,'5b5555',4,4)
            oval(c,-19,j+15,7,7,'b29d79',2)
        box(c,-139,-55,278,72,'b17444',5,6)
        line(c,[(-130,-48),(130,-48)],'ffcb85',6)

@_insert
def ins_post_crack(c,u,t):
    grad(c,-500,-400,3000,1900,'221c33','786a70')
    _river(c,t,794)
    for x in (111,1738):_post(c,x,125,1.04)
    _post(c,970,-855,3.8)
    rect(c,-500,-500,3000,607,'352a33')
    pts=[(784,1030),(906,827),(868,666),(1016,574),(949,442),(1061,251),(1053,176),(1166,113)]
    for j,(a,b) in enumerate(zip(pts,pts[1:])):
        f=ease(u*8-j)
        if f:
            x,y=a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f
            line(c,[(a[0]+14,a[1]),(x+14,y)],'f1b47e',34-j*3)
            line(c,[a,(x,y)],'241622',37-j*3)
            if j in (2,4):line(c,[a,(a[0]-102*f,a[1]-68*f)],INK,13)
            wood_dust(c,x,y,(u*8-j)*.33,127)

@_insert
def ins_dominoes(c,u,t):
    grad(c,-500,-400,3000,1900,'5b5861','dfb080')
    mist(c,997,244,t,963)
    for i in range(7):oval(c,i*482-300,822,596,326+95*sin(i*4),'686445',0)
    for i in range(17):
        _house(c,i*137-134,704+34*cos(i*8),128,WHITE if i<8 else RED,.26)
    mist(c,934,693,t,1148)
    _river(c,t,793)
    with at(c,960,817,1.23-.23*u):
        c.translate(-960+369*(1-u),-817)
        for i in [*range(-6,0),*range(6,0,-1),0]:
            q=0 if i==0 else ease(10*u-(i+6 if i<0 else i+5)*.79)
            x=960+i*237
            with at(c,x,831,1,q*1.44):
                _post(c,0,-604,.86)
            if q:splash(c,x,795,q,297)
        _river(c,t,831)

@_insert
def ins_mill(c,u,t,item='helmet',**kw):
    metal=item=='crown' or kw.get('crown',False)
    grad(c,-500,-400,3000,1900,'ffdfa1','94653f')
    for i in range(-1,5):_house(c,220+i*590,737,587,'c06d43')
    _river(c,t,673)
    x=266+1388*ease(u)
    y=719+24*sin(t*8)
    (crown if metal else helmet)(c,x,y,955,rot=.13*sin(t*5),flat=x>960)
    with at(c,960,292,1,-u*3.82):
        for i in range(12):
            with at(c,0,0,1,i*pi/6):
                line(c,[(0,0),(0,523)],INK,66)
                line(c,[(0,0),(0,523)],WOOD,46)
                box(c,-56,448,112,173,'aa6232',17,11)
        for r,w,col in [(480,102,INK),(480,81,'99502e'),(451,11,'ffc173')]:
            line(c,[(r*sin(i*pi/64),r*cos(i*pi/64)) for i in range(129)],col,w)
        oval(c,0,0,112,112,'be7a42',15)
        oval(c,0,0,57,57,IRON,12)
    for i in range(6):splash(c,737+i*96,855,(t+i*.18)%1,207)

@_insert
def ins_unwind(c,u,t):
    _river(c,t,-300)
    box(c,812,-485,1540,1978,'542d32',231,19)
    # The coat is off. A waistcoat seam, belt loops and bone buttons
    # keep the stationary wrap legible against the moving turns.
    line(c,[(817,-300),(817,1530)],INK,31)
    line(c,[(853,-300),(853,1530)],'a16149',12)
    box(c,1244,-395,381,1950,'39242c',22,10)
    for j in range(7):
        y=j*204-63
        line(c,[(872,y),(1153,y+21),(1234,y-5)],'673737',22)
        oval(c,915,y,46,46,'b8805a',8)
        for side in (-1,1):oval(c,915+side*13,y,6,8,INK,0)
    for i in range(10,-1,-1):
        f=ease(11*u-(10-i)) if i else 0
        if f>=1:continue
        pts=[(1375+(21*i*min(1,j/5)+57*sin(pi*j/40)+f*231*sin(pi*j/40))*(1-f),
              896-j*34*(1-f)) for j in range(41)]
        string_line(c,pts,[(.143*i+.24)%.87+.05] if f<.65 else 0,19)
    string_line(c,[(1375,896),(1360,1140),(1377,1480)],0,19)
    end=993-1550*ease(u)
    pts=[(1375,896)]
    for j in range(1,81):
        f=j/80
        pts.append((1375+(end-1375)*f+159*sin(f*11+u*18)*sin(pi*f),
                    896-423*f-449*sin(pi*f)+145*sin(f*14-u*22)*sin(pi*f)))
    string_line(c,pts,[.23,.39,.55,.71,.87],20)
    knot(c,1375,896,184)

def _loop(c,u,t,tying):
    _river(c,t,-300)
    shake=sin(t*39)*(1-u)*14
    with at(c,0,shake):
        q=min(1,u*1.21) if tying else 1
        sag=201*(1-ease(u*2.17)) if not tying else 44
        pts=[(936+i*40,524+sag*sin(i*pi/29)) for i in range(30)]
        string_line(c,pts,[.41,.76],31)
        if tying:
            release=ease((u-.81)*6)
            _arm(c,-360,1410,1035+91*cos(q*6*pi)-815*release,650+40*sin(q*6*pi)+766*release,153,BLUE)
        # Left palm sits inside an open bight. Both strands return to the knot.
        _arm(c,-373,391,527,534,209,BLUE)
        loop=[(936,524)]
        loop.extend((528+248*cos(j*pi/24),530+248*sin(j*pi/24)) for j in range(-8,-32,-1))
        # Near strand crosses the palm, clear of the cuff.
        loop.extend([(395,732),(435,733),(495,725),(588,700),(718,648),(936,524)])
        _cord(c,loop,37)
        knot(c,936,524,438,q)

@_insert
def ins_wrist(c,u,t):_loop(c,u,t,True)
@_insert
def ins_tight(c,u,t):_loop(c,u,t,False)

@_insert
def ins_above(c,u,t,support=None):
    _river(c,t,-320)
    with at(c,960,540,2.34-1.54*ease(u)):
        if support:support(c,False)
        for d in (-1,1):
            for i in range(10):
                col=RED if d>0 else WHITE
                skin=[SK,'b4764d','dd9764'][i%3]
                x=d*(337+i*189) if d>0 else d*(194+i*189)
                if i==0 and d>0:col='663c38'
                with at(c,x,6*sin(i*.71+t) if i else 0,1,0,d):
                    if i==0 and d<0:col='376449'
                    halo(c,0,9,174,68,INK,.51)
                    for side in (-1,1):
                        line(c,[(34,14*side),(104,19*side)],INK,24)
                        oval(c,105,side*21,13,14,WOOD,2)
                        Y=20*side if i else 9*side
                        line(c,[(-26,29*side),(-84,Y)],dk(col),19)
                        ball(c,-84,Y,12,skin)
                    box(c,-32,-41,95,82,col,27,4)
                    oval(c,-31,0,38,39,'472831' if i==0 else dk(col,.19),4)
                    if i==0 and d>0:
                        with at(c,30,0,.177,-pi/2):string_waist(c,0,0,1000,1)
        string_line(c,[(92,0),(254,0),(283,40),(367,39)], [.16,.36],6)
        knot(c,367,39,26)
        for d in (-1,1):
            line(c,[(d*11,17),(d*21,74)],INK,20)
            oval(c,d*21,78,12,17,WHITE,2)
            line(c,[(0,0),(89*d,0)],BLUE,31)
            ball(c,92*d,0,15)
        oval(c,0,0,54,48,BLUE,4)
        line(c,[(-26,31),(42,-14)],WHITE,9)
        oval(c,0,-8,36,35,'432632',3)
        for j in range(5):
            poly(c,[(-31+j*12,-25),(-23+j*12,-52+6*cos(j)),(-9+j*12,-26)],'432632',0)

        if support:support(c,True)

@_insert
def ins_finds(c,u,t):
    _boards(c,'a76a44')
    with at(c,424-467*ease(u),0):
        for x in (-180,1430):
            box(c,x,-481,201,1324,WOOD,48,12)
            box(c,x-51,709,303,144,GOLD,47,11)
        box(c,-302,-490,2019,860,RED,62,13)
        line(c,[(-262,313),(1680,313)],GOLD,48)
        for i in range(2):
            x=388+i*524
            halo(c,x,916,246,59,INK,.58)
            OB.cat(c,x,916,1053,col=('dc823a','89716a')[i],look=sin(t*4+i))
        with at(c,1299,913,1,-.18):
            line(c,[(-201,0),(132,0)],INK,53)
            line(c,[(-201,0),(132,0)],'c6bab1',38)
            oval(c,163,0,105,61,'e2d9cc',9)
            oval(c,176,3,79,42,'92888a',0)
            oval(c,143,-11,27,9,WHITE,0)
        biscuit(c,89,956,2711)

@_insert
def ins_calendar(c,u,t):
    _boards(c,'975737')
    box(c,1151,-428,436,1297,WOOD,67,16)
    box(c,1099,645,543,233,GOLD,39,14)
    box(c,1018,757,698,134,'c28235',36,12)
    halo(c,1362,934,557,122,INK,.72)
    biscuit(c,1362,882,6088)
    with at(c,554,137,1,.055*sin(5*u)):
        box(c,-404,0,808,784,'c29a73',28,11)
        box(c,-401,-16,802,772,WHITE,24,8)
        box(c,-401,-19,802,223,RED,23,9)
        for x in (-305,305):box(c,x-22,-62,44,111,GOLD,20,6)
        label(c,'MARCH',0,156,161,WHITE)
        for i in range(31):
            label(c,str(i+1),-323+i%7*107,312+i//7*94,63,INK)
