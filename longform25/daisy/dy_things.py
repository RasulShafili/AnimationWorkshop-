"""Daisy. Props in pixels per metre, plates 1920 by 1080."""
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

BLUE='2879dc'
PLUM='7a3b6b'
BLACK='24212b'
GREEN='2f9e5b'
PAPER='fff4d6'
BRASS='dda24b'
EDGE=[(0,-4),(.9,-2.9),(-1.2,-2),(.35,-.65),(-.8,.7),(1.2,2),(-.45,3),(0,4)]
COLS=['da5342','9b5894','62aa74','eb8434','604060','bb3949','559585']

def _bites(c,roll=0):
    for i,offset in enumerate([1.3,2.25,3.38,6.28,7.53,8.64,11.7]):
        a=offset
        side=(-1)**i
        b=side*(3.68-.37*sin(i*4+roll))
        with at(c,a,b,.78+.19*cos(i),.4*sin(6*i)):
            poly(c,[(-1.5,side),(-1,-.7*side),(-.34,-1.16*side),(.3,-.97*side),
                    (1.23,-.65*side),(1.72,side)],'ffeca0',0)
            poly(c,[(-1.17,.71*side),(-.86,-.44*side),(.13,-.84*side),
                    (.93,-.54*side),(1.38,.74*side)],'d48439',0)
            line(c,[(-.89,.42*side),(-.53,-.28*side),(.51,-.43*side),(.88,.22*side)],'8f451f',.3)

def pencil(c,x,y,length_cm,ppm,angle=0,half='his',letters=True,*,col='ffcb25',roll=0,chewed=True,seam=True):
    L=10*length_cm
    with at(c,x,y,ppm/1000,angle):
        if half=='whole':
            for d,h in [(-1,'his'),(1,'hers')]:
                pencil(c,L*d/4,0,L/20,1000,0,h,letters,col=col,roll=roll,chewed=chewed,seam=False)
            return
        d=-1 if half=='hers' else 1
        relic=half in ('his','hers')
        if half=='remy': col='f6ac20'
        with at(c,L*d/2,0,1,0,d):
            edge=[(a*d,b) for a,b in EDGE] if relic and seam else [(0,-4),(0,4)]
            q=min(12,L*.32)
            pts=[(-L,0),(-L+q,-4)]+edge+[(-L+q,4)]
            poly(c,pts,col,.38)
            c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            c.clip()
            r=1.65*sin(roll)
            rect(c,-L,-5,L+2,2.6+r,'fff8a0',.64)
            rect(c,-L,2.25+r,L+2,5,'8a370c',.47)
            line(c,[(-L,-2.4+r),(2,-2.4+r)],'fffbc0',.24)
            poly(c,[(-L,0),(-L+q,-4),(-L+q-.8,-2),(-L+q+.7,.5),(-L+q,4)],'e9ac72',0)
            poly(c,[(-L,0),(-L+q,-4),(-L+q-.8,-2)],'ffe4ae',0)
            poly(c,[(-L,0),(-L+q,4),(-L+q+.4,2)],'ae6041',0)
            rect(c,-L,-4,q*.27,8,'36313b')
            if relic and not seam:
                rect(c,-.32,-4,.32,8,col)
                rect(c,-.32,-4,.32,1.6,'fff8a0',.64)
                rect(c,-.32,2.25,.32,1.75,'8a370c',.47)
            if relic and seam:
                line(c,edge,'9d4b23',1.1)
                line(c,edge,'ffd996',.8)
            if chewed and half!='plain':
                with at(c,-L+q,0):_bites(c,roll)
                for i in (0,1,2):
                    a=-L+q+4*i
                    line(c,[(a,2.72),(a+1.8,2.8)],'ffed99',.16,.8)
            if half=='remy':
                for a in [-4,-7]:rect(c,a,-4,1.6,8,'af3725')
        if letters and relic and cos(roll)>.06:
            w=min(21 if d==1 else 73,L-q-3)
            c.rectangle(-L/2,-3.87,L,7.74)
            c.clip()
            if d<0:
                c.select_font_face('Nunito',0,1)
                c.set_font_size(4.6)
                w=min(w,c.text_extents('RETURN TO ROOM NINE').x_advance)
            with at(c,d*(L/2-w/2-2),3.9*sin(roll)):
                c.scale(1,cos(roll))
                s='PLEASE' if d==1 else 'RETURN TO ROOM NINE'
                for a,b,color in [(0,.25,'914409'),(0,0,'793a13'),(.06,-.13,'fff09e')]:
                    _txt(c,s,a,1.68+b,4.6,w,color)

def crow(c,x,y,size,col='dbe5e8'):
    with at(c,x,y,size/100):
        poly(c,[(-51,28),(-25,0),(-10,-12),(6,-17),(11,-29),(23,-33),(34,-28),(38,-21),(53,-14),(33,-13),(26,6),(10,17),(-15,18),(-42,35),(-37,25)],col,2)
        poly(c,[(-33,17),(-13,-5),(11,-10),(1,4)],'585565',0,.65)
        oval(c,26,-23,3,3,INK,0)
        for a in [-6,7]:line(c,[(a,15),(a-4,27),(a+4,27)],col,3)

def case(c,x,y,ppm,inside=None,open=0,light=1):
    with at(c,x,y,ppm/1000):
        halo(c,0,-12,173,106,'ffe690',.35*light)
        box(c,-105,23,210,26,'593238',5,1.8)
        for i in range(5):
            for a in [-86,26]:
                z=34+2.54*i
                line(c,[(a,z),(a+22,z+.8*sin(i)),(a+56,z-.74*cos(i))],'b36a41',.51,.53)
        for a in [-99,95]:
            rect(c,a,30,4,18,'351e22',.67)
        box(c,-107,20,214,9,'a45b38',3,1)
        rect(c,-102,31,204,2,'eeb576')
        poly(c,[(-106,22),(-93,4),(93,4),(106,22)],'4e2531',1)
        poly(c,[(-99,21),(-90,7),(90,7),(99,21)],'8b4242',0)
        for x0 in [-70,56]:box(c,x0,3,14,5,'c0ac94',1,.8)
        with at(c,0,6):
            h=47+42*open
            w=92+10*open
            poly(c,[(-92,0),(-w,-h),(w,-h),(92,0)],'bcf0ff',1,.2)
            poly(c,[(-w,-h),(-104,-h+10),(104,-h+10),(w,-h)],'ecfbff',1,.38)
            box(c,-104,-h+10,208,56-7*open,'bceaf4',2,1,.16)
            for a in [-1,1]:
                line(c,[(a*92,0),(a*w,-h),(a*104,-h+10),(a*104,19-49*open),(a*92,0)],'dcfffe',1.6,.88)
            line(c,[(-104,-h+10),(104,-h+10)],'ffffff',1.4)
            line(c,[(-104,19-49*open),(104,19-49*open)],'edfdf8',1.5,.79)
            for a in [-93,-83,70]:
                poly(c,[(a,-h+11),(a+6,-h+11),(a+27,18-49*open),(a+21,18-49*open)],'ffffff',0,.31)
        if inside:
            oval(c,0,18,16 if inside=='stub' else 65,3,'331427',0,.5)
            if callable(inside):inside(c,0,14,1000)
            elif inside in ('fit','both'):
                pencil(c,-45,14,3,1000)
                pencil(c,15,14,9,1000,0,'hers')
            else:pencil(c,0,14,3 if inside=='stub' else 18 if inside=='whole' else 9,1000,0,'his' if inside=='stub' or inside==True else inside,inside!='his' and inside!=True)
        halo(c,-69,-31-42*open,38,21,'fff8d5',.43*light)
        line(c,[(-84,-31-42*open),(-51,-31-42*open)],'fffde5',1.6,.9*light)
        crow(c,0,37,29)

def torch(c,x,y,m,d=1,rot=0,on=1,reach=2.5):
    return OB.flashlight(c,x,y,m,at='grip',rot=rot+d*pi/2,on=on,reach=reach)
def suitcase(c,x,y,m,d=1,rot=0,**kw):
    return OB.suitcase(c,x,y,m,at='grip',d=d,rot=rot,col=kw.pop('col','c96a3f'),**kw)
def _prop(fn):
    def draw(c,x,y,m,d=1,rot=0,**kw):
        with at(c,x,y,m/1000,rot,d):fn(c,**kw)
    draw.__name__=fn.__name__
    return draw


@_prop
def ladle(c):
    line(c,[(0,-55),(0,193),(36,205)],INK,18)
    line(c,[(0,-55),(0,193),(36,205)],'c8d3ce',11)
    box(c,-12,-70,24,127,'b14b35',10,3)
    oval(c,48,209,59,36,'99a4a1',4)
    oval(c,48,196,62,20,'fdf4d7',3)
    oval(c,48,196,54,14,'713f32',0)

@_prop
def soup(c,t=0):
    oval(c,0,-25,96,70,'e7d5ad',4)
    box(c,-48,33,96,15,'a48271',6,3)
    oval(c,0,-51,101,34,'fff5cf',4)
    oval(c,0,-50,92,27,'b85229',0)
    oval(c,0,-46,87,23,'efa139',0)
    for i in range(9):oval(c,64*sin(i*4),-46+12*cos(i*3),8,4,COLS[i%3],0)
    FX.steam(c,0,-64,t,size=156)
bowl=soup_bowl=soup

@_prop
def sandwich(c):
    poly(c,[(-76,4),(73,5),(73,53),(-76,51)],'b86432',3)
    for y,col in [(27,'e79f4b'),(14,'983b39'),(4,'79ae47'),(-9,'ffcf55'),(-22,'ffe8a8')]:
        poly(c,[(-79,y+24),(6,y-44),(75,y+27)],col,3)
    for x in [-24,0,17]:oval(c,x,-14+x*.3,4,2,'dfa562',0)

@_prop
def plane(c):
    poly(c,[(-118,-53),(144,-16),(-81,39),(-39,0)],PAPER,3)
    poly(c,[(-74,-14),(144,-16),(-47,6),(-81,39)],'c7b392',3)
paper_plane=plane

@_prop
def sponge(c):
    box(c,-72,-29,144,54,'df9639',12,4)
    box(c,-73,6,146,23,'545052',7,3)
    for i in range(11):oval(c,i*12-60,-12+6*sin(i*7),4,3,'a3672c',0)

@_prop
def chalk(c):
    box(c,-35,-6,70,12,'fffef3',3,1)
    rect(c,-33,2,66,3,'c5bfa8')

@_prop
def egg(c,cracked=False):
    oval(c,0,0,23,30,'eac79e',1)
    oval(c,-2,-3,20,26,'fff4d7',0)
    oval(c,-10,-14,4,7,'ffffff',0)
    if cracked:line(c,[(-17,20),(-9,13),(-5,21),(2,15),(11,25)],INK,1)

def clipboard(c,x,y,m,d=1,rot=0,done=3,**kw):
    return OB.clipboard(c,x,y,m,at='grip',d=d,rot=rot,items=('Hall','Kitchen','Room 9','Tower'),done=done,**kw)

@_prop
def helmet(c,col='fff6dc'):
    c.rectangle(-150,-150,330,160);c.clip()
    oval(c,0,-23,114,93,col,4)
    box(c,-17,-122,34,108,'e4dabb',12,3)
    box(c,-120,-37,238,38,'c7bfa9',9,4)
    box(c,-123,-19,288,30,col,13,4)
    oval(c,-55,-75,19,11,'ffffff',0)

@_prop
def hats(c):
    for i,col in enumerate(['af463a','d99a29','84517b']):
        with at(c,(-1)**i*10,-i*76,1,(-1)**i*.08):
            c.rectangle(-176,-170,350,184);c.clip()
            if i==1:box(c,-99,-102,198,99,col,18,4)
            else:oval(c,0,-38,112,77,col,4)
            box(c,-106,-47,212,45,dk(col,.75),13,4)
            if i<2:oval(c,16,-7,139,15,col,4)
            else:oval(c,0,-118,26,26,'ffd579',4)
three_hats=lost_hats=hats

@_prop
def pram(c,t=0):
    line(c,[(0,0),(110,0),(245,390),(594,584)],INK,25)
    line(c,[(543,369),(210,584)],INK,24)
    for x in [210,594]:
        oval(c,x,584,91,91,INK,0)
        oval(c,x,584,67,67,PAPER,0)
        oval(c,x,584,20,20,BRASS,4)
    oval(c,399,100,146,141,'bcf4e5',6,.85)
    oval(c,399,8,119,22,'ceffff',5)
    oval(c,399,48,132,18,'75c2bd',0)
    with at(c,387+21*sin(t),115):
        poly(c,[(35,0),(90,-36),(90,36)],'fc8339',4)
        oval(c,0,0,61,39,'ffa22d',4)
        oval(c,-29,-9,9,9,INK,0)
    oval(c,302,68,15,33,'ffffff',0,.8)
    poly(c,[(156,201),(638,201),(568,389),(283,389)],'b24146',7)
    box(c,144,180,522,83,'ed7658',35,7)
goldfish_pram=goldfish=pram

@_prop
def key(c):
    oval(c,0,-29,30,34,BRASS,3)
    oval(c,0,-29,19,22,'754636',2)
    box(c,-8,-4,16,111,BRASS,3,2)
    for y in [72,93]:box(c,6,y,26,13,BRASS,2,2)
    line(c,[(-4,2),(-4,98)],PAPER,2)

@_prop
def crayons(c,n=4):
    for i in range(n):
        with at(c,15*(i-(n-1)/2),0,1,.14*(i-(n-1)/2)):
            col=COLS[i%7]
            box(c,-6,-34,12,68,col,2,1)
            poly(c,[(-6,-34),(0,-47),(6,-34)],col,1)
            rect(c,-6,-19,12,31,PAPER,.55)

@_prop
def roll(c):
    oval(c,0,0,62,37,'bc612a',3)
    oval(c,-2,-6,56,29,'f0a544',0)
    for x in [-28,-4,20]:line(c,[(x,-9),(x+10,-25)],'ffe39d',7)
bread_roll=roll

@_prop
def daisy(c):
    line(c,[(0,0),(-3,37)],'668b47',4)
    for i in range(12):
        with at(c,0,0,1,i*pi/6):oval(c,0,-13,5,12,'fffef1',.7)
    oval(c,0,0,9,9,'fbb22b',1)

def puff(c,x,y,t,size=150,col='faf5dd',k=1):
    for i in range(14):
        a=i*2.4
        oval(c,x+size*(t+.09)*cos(a),y+size*(.64*t+.11)*sin(a)-t*size*.37,
             size*.012,size*.009,col,0,k*(1-ease(t)))
        r=size*(.16+.65*t)
        halo(c,x+r*cos(a),y+r*.63*sin(a)-t*size*.42,size*.55,size*.45,col,k*.41*(1-ease(t)))

def wall(c,x,y,t,size=1000,k=1,opening=0,col='dcc0a1'):
    # Hold a fully opaque core until the reveal starts, even when the clouds drift.
    if opening<.5:
        c.save()
        c.translate(x,y)
        c.scale(size,size)
        g=cairo.RadialGradient(0,0,.46,0,0,.78)
        rgb=tuple(int(col[j:j+2],16)/255 for j in (0,2,4))
        g.add_color_stop_rgba(0,*rgb,k*(1-ease(2*opening)))
        g.add_color_stop_rgba(1,*rgb,0)
        c.set_source(g); c.paint(); c.restore()
    for i in range(64):
        d=(-1)**i
        a=x+d*size*(.13+.24*(i%5)+.04*sin(i+t)+opening*.81)
        b=y+size*(.65*sin(i*13)+.06*cos(t+i))
        shade=lt(col,.34) if i%3==1 else dk(col,.13) if i%3==2 else col
        halo(c,a,b,size*.52,size*.42,shade,k*.87)
        if i%2:
            halo(c,a,b-size*.15,size*.19,size*.14,lt(col,.36),k*.45)
def falling(c,x,y,t,size=540,col='dcb893',k=1):
    for i in range(38):
        p=(t*.52+i*.617)%1
        a=x+size*(sin(i*6.4)+.06*cos(i+t*4))
        b=y+size*p*p
        oval(c,a,b,2+i%6,3+i%8,col,0,k*sin(pi*p))
def opening(c,x,y,t,size=1000,u=None,**kw):
    wall(c,x,y,t,size,opening=ease(t if u is None else u),**kw)
dust_puff,dust_wall,dust_falling,dust_opening=puff,wall,falling,opening

def _wood(c):
    grad(c,-180,-170,2280,1450,'aa6543','61302b')
    for i in range(8):
        with at(c,920,i*195-120,1,-.046):
            rect(c,-1200,0,2400,8,'542932')
            rect(c,-1200,8,2400,5,'f9bf78',.65)
            for j in range(11):
                x=870*sin(i*71+j*34)
                y=18+15*j
                line(c,[(x-220,y),(x,y+6),(x+265,y)],'fbb572',3,.15)
            oval(c,790*cos(4*i),119,74,12,'662b27',0,.39)

def _room(c):
    grad(c,-160,-120,2300,1450,'5b807b','2f323a')
    for i in range(4):
        box(c,i*590-255,-136,511,921,'876453',10,14)
        grad(c,i*590-223,-130,447,836,'c3dbd2','fff5d0')
        rect(c,i*590-223,284,447,36,'b88a62')
    rect(c,-110,762,2200,54,'734939')
    for i in range(15):rect(c,i*148-95,818,140,340,'42695d')

def _plate(fn):
    from functools import wraps
    @wraps(fn)
    def draw(c,u,t,*args,**kw):
        with at(c,960-10*u,540,.963+.046*u):
            c.translate(-960,-540)
            c.rectangle(-160,-160,2240,1400)
            c.clip()
            _wood(c)
            halo(c,614+90*u,340,1290,1000,'ffda82',.45)
            fn(c,u,t,*args,**kw)
    return draw

def _arm(c,x,y,r,col=BLUE,skin=SK,d=1,dy=1):
    with at(c,x,y,r/100,-atan2(d,dy)):
        box(c,-107,65,214,2100,dk(col,.23),57,6)
        box(c,-92,101,130,2030,col,46,0)
        box(c,-108,65,216,82,col,23,6)
        for i in range(-4,5):line(c,[(i*21,83),(i*21,130)],dk(col),5,.6)
        ball(c,0,0,100,skin)

@_plate
def ins_pencil_turn(c,u,t):
    rect(c,-120,-120,2200,1340,'000000')
    halo(c,930,548,980,310,'bc5327',.21)
    pencil(c,960,536,9,16500,-.36+.54*ease(u),letters=False,roll=5*u)
    halo(c,330+1200*u,534+(1200*u-630)*(-.36+.54*ease(u)),125,105,'fffacb',.48)

def _ben(c,u,t,mode):
    _room(c)
    jam=mode=='jam'
    drop=mode=='drop'
    with at(c,940 if jam else 550,488 if not drop else 85,13*352/K.height("BEN")):
        K.draw(c,'BEN',K.height("BEN")*.0311,K.height("BEN")*.8417,face=-.96,emo='scared',look=(-.6,.35),t=t)
    if jam:
        pencil(c,1332,540,9,7650,-.24,letters=False)
        oval(c,1300,712,128,150,SK,10)
        oval(c,1288,716,75,94,'e79b7b',0)
        oval(c,1260,754,57,60,SK,0)
        p=ease((u-.16)*1.6)
        x=812+201*p
        if p<1:
            for i in range(8):
                oval(c,x+i*14,654+20*sin(i),42*(1-p),32*(1-p),'b6223f',0)
            oval(c,x+37,651,24*(1-p),8*(1-p),'ff8e70',0)
        _arm(c,562+559*p,653+600*ease((u-.7)*4),185)
        return
    if drop:
        oval(c,1170,914,603,246,BLUE,15)
        oval(c,1180,914,546,186,'142e5f',10)
    p=ease((u-.14)/.76) if drop else 0
    pencil(c,942+276*p,164+680*p+545*p**4 if drop else 565,9,7650,-.24+1.66*p,letters=False)
    oval(c,910,723 if not drop else 337,128,150,SK,10)
    oval(c,898,727 if not drop else 341,75,94,'e79b7b',0)
    oval(c,870,765 if not drop else 379,57,60,SK,0)
    if drop:
        poly(c,[(596,914),(770,1030),(1190,1095),(1573,1026),(1735,902),(1660,1220),(700,1220)],BLUE,0)
        line(c,[(598,914),(770,1030),(1190,1095),(1573,1026),(1735,902)],'152d5e',182)
        line(c,[(598,914),(770,1030),(1190,1095),(1573,1026),(1735,902)],BLUE,163)

@_plate
def ins_ear(c,u,t):_ben(c,u,t,'ear')
@_plate
def ins_hood_drop(c,u,t):_ben(c,u,t,'drop')
@_plate
def ins_jam(c,u,t):_ben(c,u,t,'jam')

def _board(c):
    box(c,48,38,1824,1006,'77442f',16,12)
    grad(c,82,75,1756,928,'315851','173534')
    for i in range(30):oval(c,910+620*sin(i*14),520+410*cos(i*3),250,30,'ffffff',0,.018)

@_plate
def ins_chalk_name(c,u,t):
    _board(c)
    p=ease(u/.69)
    x=245+1420*p
    with at(c,0,0):
        c.rectangle(160,236,x-160,501);c.clip()
        _txt(c,'MR',463,620,284,425,'fffdf1')
        _txt(c,'DAISY',1207,620,284,903,'fffdf1')
    if u>=.8:oval(c,708,603,24,24,'fffdf1',0)
    x-=957*ease((u-.69)/.11)
    b=ease((u-.8)/.2)
    y=572+59*sin(14*pi*p)+210*b
    _arm(c,x+150+240*b,y+57,126,BLACK,'eac1a4')
    chalk(c,x+98+220*b,y+39,2900-860*b,rot=.32)
    if u>.8:
        chalk(c,708-100*b,604+b*b*690,1150,rot=5*b)
        puff(c,708,604,b,240)

@_plate
def ins_homework(c,u,t,marked=False,state=None):
    with at(c,960,540,1,-.036+.019*u):
        box(c,-823,-412,1700,1210,'472a29',19,0,.6)
        box(c,-850,-447,1700,1210,PAPER,16,6)
        for i in range(8):rect(c,-837,-234+132*i,1673,4,'c8cabb')
        rect(c,-710,-444,4,1200,'efaba0')
        _txt(c,'Name:  _______________',-232,-262,84,860)
        _txt(c,'1. What is the capital of Australia?',36,-15,100,1430)
        _txt(c,'A.',-496,218,181,254)
        if marked or state=='marked':
            line(c,[(-340,128),(-282,204),(-167,64)],'b02631',24)
            _txt(c,'Correct. Sadly.',316,201,110,860,'b02631')

@_plate
def ins_letter(c,u,t,old=False):
    box(c,73,64,1774,945,'58352f',75,15)
    for i in range(59):line(c,[(104+i*29,136),(128+i*29,937)],'d28e56',17,.55)
    with at(c,935,510+340*(1-ease(u*2)),1,.12-.19*ease(u*2)):
        box(c,-799,-309,1671,719,'382431',6,0,.62)
        box(c,-835,-354,1670,716,'efc78b' if old else PAPER,5,5)
        if old:
            for i in range(25):halo(c,802*sin(i),325*cos(9*i),142,94,'a45524',.24)
        for a in [-143,142]:rect(c,-826,a,1652,6,'ac7244',.3)
        _txt(c,'MOVE OUT BY FRIDAY',0,51,152,1480)
        crow(c,640,242,167,INK)

@_plate
def ins_menu_week(c,u,t):
    _board(c)
    for i,name in enumerate('MON TUE WED THU FRI'.split()):
        a=272+i*344
        if i:line(c,[(a-172,145),(a-172,933)],PAPER,4,.5)
        _txt(c,name,a,301,119,287,PAPER)
        _txt(c,'SOUP',a,497,118,297,'ffdc84')
        with at(c,a,827,1.59+.22*max(0,1-abs(u*5-i-.5))):
            soup(c,0,0,835,t=t+i)

@_plate
def ins_egg(c,u,t):
    _room(c)
    rect(c,-200,777,2400,600,'8a4d32')
    case(c,1440,691,3500)
    y=485+170*max(0,1-abs(u-.45)*4)**2
    oval(c,774,814,249,36,'502827',0,.5)
    _arm(c,525,y-42,218,BLACK,'eac1a4',-1,-.45)
    egg(c,772,y,5230,cracked=u>=.45)

@_plate
def ins_pot40(c,u,t,take=False,night=False):
    if night:
        grad(c,-200,-180,2400,1000,'172035','645366')
        for i in range(19):
            x=i*132-180
            y=218+118*sin(i*7)
            rect(c,x,y,132,790,'28283c')
            for j in range(4):
                rect(c,x+18+(j%2)*53,y+40+j*72,23,34,'ffc777',.35+.22*sin(i+j))
        for x in (130,1688):
            box(c,x,-160,83,960,'83472f',6,6)
            rect(c,x,0,11,776,'e49b55')
        halo(c,302,0,1010,1089,'ffb854',.43)
    else:_room(c)
    rect(c,-140,768,2300,470,'9e5431')
    oval(c,1040,924,561,73,'47202e',0,.56)
    oval(c,960,472,303,56,INK,7)
    c.save();c.rectangle(440,-120,1060,645);c.clip()
    for i in range(40):
        a=(i%10-4.5)*49+15*sin(i)
        pencil(c,960+a,475-52*cos(8*i),12,4520,pi/2+a*.00124,'plain',col=COLS[i%7])
    c.restore()
    p=ease((u-.24)*1.4) if take else 1-ease(u*1.4)
    c.save();c.rectangle(440,-120,1060,645);c.clip()
    pencil(c,967+84*p,426-591*p,9,4950,-1.38,letters=False)
    c.restore()
    _arm(c,999+84*p,214-591*p-640*(ease((u-.72)*4) if not take else 1-ease(u*5)),122,'fdd24f' if take else BLUE,'f2c9a4' if take else SK,1,-1)
    from dy_placesC import pot_front
    with at(c,960,466,4.65):
        c.translate(-1165,-746)
        pot_front(c)

@_plate
def ins_shavings(c,u,t):
    for i in range(33):
        with at(c,920+735*sin(i*49),548+382*cos(i*4),.65+.36*sin(i),i*.7):
            for j in range(12):
                with at(c,0,0,1,j*.22):
                    poly(c,[(0,0),(67,-9),(77,0),(68,10)],'f7bf83',1)
                    line(c,[(67,-9),(77,0),(68,10)],'ffc21d',7)
    oval(c,968,597,358,64,INK,0,.4)
    pencil(c,950,529,3,21600,-.09,letters=False)

@_plate
def ins_please(c,u,t):
    _arm(c,530,919,433,'fdd24f','f2c9a4',-1)
    pencil(c,944,487,3,46900,-.13+.12*u,roll=.12*sin(t))

@_plate
def ins_sleeve(c,u,t):
    with at(c,950,512,1,-.56):
        box(c,-1600,-344,1580,688,BLUE,120,12)
        oval(c,0,0,210,344,'103366',12)
        ball(c,350,64,313)
        pencil(c,25-107*u,-226,3,14300,.02)
        box(c,-387,-355,385,710,'2467bb',79,12)
        for i in range(7):line(c,[(-341+i*48,-274),(-341+i*48,274)],'174688',16)

@_plate
def ins_eleven(c,u,t):
    for i in range(11):
        p=ease((u-.02*i)*1.39)
        x=370+545*(i%3)+74*sin(i)
        y=185+225*(i//3)-1030*(1-p)
        with at(c,x,y,1,.35*sin(i*5)+.75*(1-p)):
            oval(c,18,32,224,21,INK,0,.45)
            pencil(c,0,0,14,3240,0,'plain',col=COLS[i%7],roll=p*14)

@_plate
def ins_scarf_ruler(c,u,t):
    with at(c,890,537,1,-.14):
        box(c,-731,-111,1500,201,'fdd081',15,7)
        for i in range(61):
            x=-700+i*24
            rect(c,x,-109,4,76 if i%5==0 else 41,INK)
            if not i%5:_txt(c,str(i//2) if i%10==0 else '',x,37,47,70)
    p=1-ease(u*1.48)
    with at(c,1160,571-920*p,1,.24):
        for x in [-132,101]:
            for i in range(7):line(c,[(x+i*30,281),(x+i*30,396)],'c65122',18)
            box(c,x-18,-302,230,640,'ed7826',25,9)
            rect(c,x-13,196,220,39,'ffcd65')
        for y in [-197,-56,80]:box(c,-277,y-120,606,175,'ff852d',76,8)
        _arm(c,225+540*ease((u-.67)*3),-178-665*ease((u-.67)*3),163,GREEN,'7a4a30',1,-1)

def _brick(c):
    rect(c,-200,-200,2400,1450,'d3ac88')
    for i in range(9):
        for j in range(7):
            x=j*406-310+(i%2)*203
            y=i*159-127
            box(c,x,y,393,146,['944b3d','be6749','aa543e'][(i+j*2)%3],13,1)
            rect(c,x+14,y+9,360,9,'ffc082',.43)
            for h in range(6):oval(c,x+174+146*sin(7*h+i),y+70+50*cos(j*h+i),16,5,'672e2b',0,.23)

def _sign(c,show=True):
    _room(c)
    for i in range(13):
        box(c,i*172-64,-200,49,1500,'30323a',9,6)
    demolition_sign(c,show)

def demolition_sign(c,show=True):
    box(c,174,119,1572,842,'f3d18e',26,17)
    box(c,204,152,1512,780,'fff4d7',17,8)
    rect(c,225,175,1470,310,'af342b')
    _txt(c,'DEMOLITION',960,408,217,1350,PAPER)
    _txt(c,'FRIDAY 4:00',960,731,196,1320)
    for x in (242,1679):
        for y in (195,895):oval(c,x,y,15,15,'696668',3)
    if show:crow(c,1500,837,181,INK)

@_plate
def ins_sign_reads(c,u,t,sign=None):
    signs=['STOP','PUSH','NO DOGS','DEMOLITION']
    s=sign or signs[min(3,int(4*u))]
    if s.startswith('DEM'): _sign(c);return
    _brick(c)
    rect(c,899,485,122,800,'494044')
    with at(c,960,493,1,-.035+.06*u):
        if s=='STOP':
            for r,col in [(460,PAPER),(427,'bd322d')]:
                poly(c,[(r*cos((i+.5)*pi/4),r*sin((i+.5)*pi/4)) for i in range(8)],col,7)
        else:box(c,-661,-227,1322,454,'a83232',32,14)
        _txt(c,s,0,92,246,691 if s=='STOP' else 1190,PAPER)

@_plate
def ins_crow_match(c,u,t,which=None):
    n=which if which is not None else min(2,int(3*u))
    if n in (0,'sign'):
        with at(c,960,540,2.65):
            c.translate(-1500,-837)
            _sign(c,False)
        col=INK
    elif n in (1,'crane'):
        _room(c)
        box(c,-105,-400,1940,1320,'29282f',30,15)
        box(c,19,-264,1691,528,'95b3ab',14,12)
        rect(c,90,811,1654,22,'e5a739')
        for i in range(6):box(c,121,320+i*72,311,31,'15151f',10,3)
        col='fffcea'
    else:
        case(c,960,540-37*16.5,16500)
        return
    crow(c,960,540,479,col)

def _school(c):
    box(c,-258,-262,516,260,'b36241',5,7)
    for i in range(6):
        for y in [-212,-109]:box(c,-228+i*80,y,48,71,'ffdca0',3,5)
    poly(c,[(-302,-262),(0,-377),(302,-262)],'612f34',8)
    box(c,-61,-319,122,315,'d49365',5,6)
    oval(c,0,-247,46,46,PAPER,5)
    line(c,[(-24,-247),(0,-247),(0,-278)],INK,6)
    box(c,-44,-134,88,134,'613234',30,5)

@_plate
def ins_scales(c,u,t):
    grad(c,-180,-140,2300,1500,'49293a','ab6445')
    halo(c,960,558,946,693,'ffc366',.55)
    box(c,922,254,76,735,BRASS,30,10)
    box(c,670,959,580,84,BRASS,36,9)
    v=168*ease(u*1.5)
    line(c,[(423,298+v),(1497,298-v)],INK,39)
    line(c,[(423,298+v),(1497,298-v)],BRASS,22)
    oval(c,960,298,49,49,'ffde89',8)
    for d in [-1,1]:
        with at(c,960+d*537,298-d*v):
            for a in [-314,314]:line(c,[(0,0),(a,496)],'ffdc85',11)
            oval(c,0,494,342,43,BRASS,8)
            if d<0:
                with at(c,0,495,.82):_school(c)
            else:pencil(c,0,449,3,12200)

@_plate
def ins_bend(c,u,t,compact=False):
    _brick(c)
    a=.17*sin(pi*u)
    # Map the stub's longitudinal facets to a parabola without raster seams.
    with at(c,960,507,.77 if compact else 1):
        def point(x,y):
            return x,y+a*(x*x/664-664)
        def strip(x0,x1,y0,y1,col):
            pts=[point(x0+(x1-x0)*j/32,y0) for j in range(33)]
            pts.extend(point(x1+(x0-x1)*j/32,y1) for j in range(33))
            poly(c,pts,col,0)
        end=[point(650+x*43,y*43) for x,y in EDGE]
        pts=[point(-650,0),point(-234,-172)]
        pts.extend(point(x,-172) for x in range(-228,640,15))
        pts.extend(end)
        pts.extend(point(x,172) for x in range(630,-235,-15))
        poly(c,pts,'ffcb25',15)
        strip(-234,641,-172,-103,'ffea73')
        strip(-234,641,-106,-96,'fffbba')
        strip(-234,641,96,172,'cc811b')
        line(c,end,'ffd596',22)
        poly(c,[point(-650,0),point(-234,-172),point(-267,-94),
                point(-205,20),point(-234,172)],'e9ac72',0)
        poly(c,[point(-650,0),point(-234,-172),point(-267,-94)],'ffe4ae',0)
        poly(c,[point(-650,0),point(-533,-59),point(-533,36)],INK,0)
        c.save()
        c.move_to(*pts[0])
        for q in pts[1:]:c.line_to(*q)
        c.clip()
        with at(c,*point(-234,0),43,-.67*a):_bites(c)
        c.restore()
        for i,letter in enumerate('PLEASE'):
            x=-143+87*i
            with at(c,*point(x,0),1,2*a*x/664):
                _txt(c,letter,0,65,137,82,'803b12')
                _txt(c,letter,2,54,137,82,'fff19c')
        for d in [-1,1]:
            if compact:_arm(c,d*694,202,387,BLUE,SK,d)
            else:_arm(c,d*624,631-507,272,BLUE,SK,d)

def _knot(c,x,y,t):
    pts=[(x-99*sin(t)-147*(1-i/20),y-1250+i*62.5) for i in range(21)]
    pts=[(a+(99*sin(t))*(i/20),b) for i,(a,b) in enumerate(pts)]
    line(c,pts,INK,22)
    line(c,pts,PAPER,17)
    for a,b in pts:line(c,[(a-1,b-15),(a+2,b)],'cf3934',17)
    for i in [-1,1]:line(c,[(x+i*10,y-6),(x+i*6,y+61)],PAPER if i==1 else RED,14)

@_plate
def ins_return(c,u,t):
    grad(c,-120,-120,2200,1320,'1a141e','553019')
    halo(c,950,510,1147,656,'d39240',.6)
    p=ease(u*1.44)
    with at(c,970,548,1,.42*(1-p)+.04*sin(t)):
        pencil(c,0,0,9,17400,0,'hers',roll=-2.42*(1-p))
        _knot(c,591,-65,t)

@_plate
def ins_fit(c,u,t,scene='c06',old=False):
    warm=scene in ('c07',7,'old') or old
    grad(c,-180,-180,2400,1500,'75452d' if not warm else 'c37b4a','251928')
    halo(c,1000,466,1150,710,'ffd374',.46)
    p=ease(u/.54)
    left=-144*(1-p)
    right=104*(1-p)
    _arm(c,320+left,718,215,('946040' if old else BLACK) if warm else BLUE,'eac1a4' if warm else SK,-1)
    _arm(c,1537+right,718,215,'803765' if old else 'f4ddbe','a8714a')
    pencil(c,420+left,526,3,12000)
    pencil(c,1140+right,526,9,12000,0,'hers')
    if not old:_knot(c,1543+right,480,t)
    if u>.5:
        a=ease((u-.5)/.42)
        halo(c,230+1460*a,513,188,111,'fffad8',.73*sin(pi*a))

@_plate
def ins_snap(c,u,t,old=True):
    _room(c)
    if old:rect(c,-120,-120,2200,1320,'e79232',.32)
    p=ease((u-.44)*7)
    for d in [-1,1]:
        with at(c,960+d*147*p,474+80*p,1,d*(-.35*p)):
            _arm(c,d*480,56 if old else 97,113 if old else 194,PLUM if old else BLUE,'a8714a' if old else SK,d)
            if old:pencil(c,d*320,0,9,64000/9,0,'his' if d<0 else 'hers',seam=p>0)
            else:
                pencil(c,d*320,0,9,64000/9,0,'his' if d<0 else 'hers',False,col='bc4239',chewed=False,seam=p>0)
    if p==0:
        rect(c,955,446,10,56,'ffcb25' if old else 'bc4239')
        rect(c,955,446,10,11,'fff8a0',.64)
        rect(c,955,490,10,12,'8a370c',.47)
    if u>.44:puff(c,960,473,min(1,(u-.44)*3),164,'efaf63')

@_plate
def ins_case_put(c,u,t):
    p=ease(u/.59)
    case(c,960,522,7440,'stub' if p==1 else None,1-ease((u-.75)*4))
    _arm(c,930,-37+558*p-881*ease((u-.59)*4),129,BLUE,SK,.33,-1)
    if p<1:pencil(c,960,68+p*558,3,7440)
    halo(c,960,627,241,119,'ffdd79',.24*p)

@_plate
def ins_register_ill(c,u,t):
    with at(c,960,540,1,-.052):
        box(c,-851,-463,1702,984,'703739',35,10)
        box(c,-815,-425,1630,898,PAPER,16,6)
        for i,s in enumerate(['FRIDAY','Lena','Remy','Mia']):
            y=-267+i*202
            rect(c,-810,y+46,1618,5,'aa7352')
            _txt(c,s,-380,y,112,552)
            if i==2:_txt(c,'ill',355,y,142,300,'ab3636')
            elif i:line(c,[(253,y-44),(302,y),(414,y-109)],'356c42',21)
        rect(c,-12,-422,5,888,'986744')

@_plate
def ins_key_hook(c,u,t,empty=True):
    _brick(c)
    box(c,111,82,1702,854,'794335',25,11)
    for i,s in enumerate(['HALL','TOWER','YARD']):
        x=412+i*547
        box(c,x-211,143,422,137,'ffdb90',22,7)
        _txt(c,s,x,249,93,350)
        oval(c,x,424,74,76,'432c29',6)
        if i!=1 or not empty:key(c,x,537,3370,rot=.056*sin(i+t))
        line(c,[(x,414),(x,476),(x+53,460),(x+65,411)],INK,39)
        line(c,[(x,414),(x,476),(x+53,460),(x+65,411)],BRASS,23)

@_plate
def ins_nohandle(c,u,t):
    _brick(c)
    p=ease(u*2)
    rect(c,-150,-150,1820,1500,'37242a')
    with at(c,-650*(1-p),0):
        c.rectangle(-150,-150,1770,1500);c.clip()
        _wood(c)
        box(c,1060,229,301,595,'4e3d39',45,12)
        for x in [1114,1304]:
            for y in [285,764]:oval(c,x,y,21,21,BRASS,4)
        oval(c,1210,441,64,64,'20161f',7)
        oval(c,1210,441,42,42,'794933',3)
        oval(c,1210,619,41,41,'171219',0)
        poly(c,[(1210,618),(1176,728),(1244,728)],'171219',0)
    rect(c,1620,-150,600,1500,'4c292a')
    rect(c,1620,-150,26,1500,'261c24')
    _arm(c,748+321*sin(pi*u),579,180,GREEN,'7a4a30',-1)

@_plate
def ins_spider(c,u,t):
    _room(c)
    with at(c,1390,0):
        c.rectangle(0,-100,1000,1400);c.clip();_brick(c)
    x=1237-889*(1-ease(u*1.86))
    oval(c,x-1950,508,1950,1950,'21202a',18)
    oval(c,x-1960,508,1937,1937,'393842',0)
    halo(c,x-454,116,734,672,'cec6b6',.34)
    with at(c,1487+250*ease((u-.18)*2),538-280*ease((u-.17)*2)):
        for d in [-1,1]:
            for i in range(4):
                y=i*30-33
                line(c,[(0,y),(d*86,y*1.8-35),(d*(111+14*cos(i+t*15)),2*y)],BLACK,10)
        oval(c,0,33,56,72,BLACK,3)
        oval(c,0,-25,48,43,BLACK,3)
        for d in [-1,1]:
            oval(c,d*19,-32,17,19,PAPER,0)
            oval(c,d*19-6,-32,9,12,INK,0)

@_plate
def ins_harness(c,u,t):
    _brick(c)
    box(c,255,-171,1410,1540,BLUE,185,17)
    for d in [-1,1]:
        x=960+d*(139+174*(1-ease(1.6*u)))
        line(c,[(960+511*d,-125),(x,561),(960+373*d,1209)],INK,148)
        line(c,[(960+511*d,-125),(x,561),(960+373*d,1209)],'fa9234',109)
        for j in range(15):
            a=j/15
            line(c,[(x+(960+511*d-x)*r,561-686*r) for r in (a,a+.036)],'ffe5ae',9)
        box(c,x-142,428,284,262,'5b5752',32,12)
        box(c,x-117,456,234,203,'c8c5b6',23,8)
        _arm(c,x+169*d+652*d*ease((u-.66)*3),616,186,'604c45','d49768',d,.51)
    if u>=.63:box(c,903,491,114,129,'43815a',22,6)

@_plate
def ins_otherpencil(c,u,t):
    _brick(c)
    _arm(c,998,745,257,GREEN,'7a4a30')
    pencil(c,957,528,15,8610,-.42+.27*ease(u),'remy',False)

@_plate
def ins_halves(c,u,t):
    _room(c)
    for row,n in enumerate([10,9,10]):
        for j in range(n):
            i=row*10+j
            x=960+(j-(n-1)/2)*165
            y=321+row*292+529*(1-ease(u*2-row*.34)) + 13*sin(t+i*5)
            with at(c,x,y,1,.14*sin(i)):
                _arm(c,0,0,76,BLUE if i==0 else COLS[i%7],SK if i==0 else [SK,'a8714a','7a4a30','ebae85'][i%4],0)
                pencil(c,42,-98,9,2280,-1.42,'hers',False,col='bc4239' if i==0 else COLS[(i+2)%7],chewed=False)

@_plate
def ins_map_lastspot(c,u,t):
    with at(c,960,540,1,-.07):
        box(c,-873,-446,1746,909,'f8e5ad',8,7)
        for i in range(10):
            for j in range(6):
                x=-825+i*167
                y=-395+j*139
                if (i,j)==(4,3):continue
                box(c,x,y,137,110,'bca97d',7,3)
                for b in range(3):rect(c,x+8+b*44,y+9,33,87,'654935',ease(2*u-(i+j)*.062))
        halo(c,-93,76,154,154,'cc241c',.7)
        oval(c,-93,76,36+8*sin(8*t),36+8*sin(8*t),RED,6)
        line(c,[(-93,76),(60,-83),(171,-83)],'a33125',9)
        box(c,94,-183,648,175,PAPER,8,6)
        _txt(c,'ROOM NINE',419,-55,96,590,'a33125')

@_plate
def ins_bank(c,u,t,stage=None):
    grad(c,-160,-160,2250,1440,'995d43','ffdb8d')
    for x in range(0,2100,490):
        box(c,x,-150,184,1300,'f5c790',23,10)
        rect(c,x+23,-120,42,1340,'ffe8b1')
    p=min(2,int(u*3)) if stage is None else stage
    with at(c,960,738-24*sin(3*pi*u)):
        for d in [-1,1]:_arm(c,418*d,239,154,'563b37',SK,d)
        box(c,-636,-42,1272,231,'a82b42',103,13)
        line(c,[(-626,71),(631,71)],BRASS,17)
        if p in (0,'pen'):
            with at(c,0,-108,1,-.03):
                box(c,-460,-62,865,126,INK,48,9)
                rect(c,-139,-61,37,121,BRASS)
                poly(c,[(386,-55),(519,0),(386,55)],BRASS,8)
                line(c,[(-409,-52),(-201,-52)],BRASS,22)
        elif p in (1,'keys'):
            for i in range(3):key(c,-243+233*i,-177,3260,rot=-1+i*.84)
        else:
            box(c,-415,-452,830,411,'c58956',11,9)
            for i in range(6):box(c,-388+140*i,-371,69,324,PAPER,6,6)
            poly(c,[(-492,-388),(0,-621),(492,-388)],'fff1c0',8)
            _txt(c,'BANK',0,-435,96,343)
            rect(c,-41,-403,82,363,RED)
            for d in [-1,1]:oval(c,99*d,-244,117,78,'c12436',9)
            oval(c,0,-244,59,59,RED,8)
