"""Full-frame inserts. Draw directly in the 1920x1080 shot, before camera."""
from functools import wraps
from math import sin,cos
from random import Random
from filmkit.lib import OB, XF
import dr_ink as I
import dr_people as P


def picture(fn):
    @wraps(fn)
    def render(c,*args,**kw):
        c.save()
        try:
            c.scale(2,2)
            c.rectangle(0,0,960,540)
            c.clip()
            c.set_line_cap(1)
            c.set_line_join(1)
            return fn(c,OB.Pen(c,230,1,0),*args,**kw)
        finally:
            c.restore()
    return render


def book(p):
    p.box(0,-540,960,0,'ab633c',lw=0)
    for i in range(10):
        p.line([(0,-54*i),(960,-54*i)],'804328',4)
    p.box(70,-545,876,6,'583327',26)
    p.box(79,-537,868,12,'ae4838',20)
    p.box(107,-526,853,-20,'dacba7',13)
    p.box(109,-515,853,-12,'f4e4c4',13)
    for y in range(42,520,48):
        p.oval(133,-y,9,10,'623f38')
        p.line([(72,-y),(134,-y)],'3e3041',12)
        p.line([(73,3-y),(133,3-y)],'ffe6bb',4)


def nib(c,p,x,y,col='24212c'):
    c.save()
    c.translate(x,y)
    p.poly([(105,-65),(192,-21),(1190,-399),(1140,-650),(182,-188),(126,-145)],'2369bc')
    p.poly([(84,-42),(141,-29),(240,-72),(210,-161),(106,-143),(48,-121),(36,-83)],'f3bc8f',smooth=True)
    p.oval(130,-71,66,63,"f3bc8f",0)
    p.oval(115,-32,40,32,"f3bc8f",0)
    for i in range(3):
        p.oval(99+25*i,-118-6*i,30,25,'f8c99d')
    OB.pen(c,0,0,1580,at='tip',rot=1.23,col=col)
    p.poly([(50,-17),(76,50),(150,49),(196,-36),(163,-75),(142,-31),(98,-20),(76,-45)],'f9c99d',smooth=True)
    p.oval(87,-56,46,25,'ffd2a8')
    for u,v,r in [(57,-45,8),(67,-52,4),(83,16,6),(102,-112,5)]:
        p.oval(u,v,r,r,'261e2b',0)
    c.restore()


@picture
def PAGE(c,p,t=0.,name='cat',hand=True,tip=None,peel=None,artist=None,**kw):
    book(p)
    m=min(575/I.WIDTH.get(name,1),394/dict(fish=.29,study=.32,cat=.54,sandwich=.25,knight=1.9,
          moon=9,head=3.7,small=3,dragon=44,hands=2.3,statue=2).get(name,.1))
    def art(q):
        if artist:
            artist(q)
        elif name=='omar2':
            I.omar_two(q,0,0,187,0.,over={'no_shadow':True})
        elif name:
            I.draw(q,name,0,0,m,t if peel is not None and peel>.8 else 0,
                   **({'view':'wave',**kw} if name=='cat' else kw))
    if peel is None:
        c.save()
        c.translate(444,463)
        art(c)
        c.restore()
    else:
        XF.peel(c,art,peel,444,463,tilt=1.)
    if hand:
        nib(c,p,*(tip or (645+8*sin(4*t),251+9*cos(4*t))))


@picture
def FAMILY(c,p,t=0.,state='old',black=None,hand=False):
    book(p)
    p.box(172,-481,810,-52,'fffae5',2,.5)
    rng=Random(717)
    def crayon(points,col,w=7):
        for j in range(5):
            p.line([(x+rng.uniform(-3,3),y+rng.uniform(-3,3)) for x,y in points],col,w*.58,.68)
    new=state=='new'
    p.text('OUR FAMILY',490,-128,420,70,'c0423c')
    crayon([(300,-170),(458,-164),(688,-174)],'e9ac26',5)
    if not new: p.text('Rosie, 7',734,-102,93,22,'a24d45')
    for i,col in enumerate(['915a95','276bd4','e74b80','955e31','418044']):
        x=248+i*120
        y=(-229,-249,-275,-224,-252)[i]
        crayon([(x,y-24),(x+3,-377)],col,13)
        for d in (-1,1):
            crayon([(x,-377),(x+d*31,-427)],col,9)
            u=x+d*44
            crayon([(x,y-55),(u,y-37)],col)
            for j in range(3 if new else 5):
                crayon([(u,y-37),(u+j*7-13,y-14),(u+j*8-21,y-7)],col,6 if new else 4)
        p.oval(x,y,33,34,'ffe1ac' if i!=4 else 'be8057',.5)
        crayon([(x-30,y+7),(x-21,y+27),(x,y+22),(x+16,y+31),(x+29,y+13)],'583124',12)
        for d in (-1,1):
            p.oval(x+d*11,y,4,6,'48292b',0)
            if i==2:p.oval(x+d*29,y+23,11,13,'583124',0)
            if i==4:crayon([(x+d*2,y+8),(x+d*21,y+8),(x+d*21,y-8),(x+d*2,y-8),(x+d*2,y+8)],'312332',3)
        crayon([(x-11,y-10),(x,y-18),(x+12,y-10)],'89382d',4)
    crayon([(205,-436),(332,-430),(579,-442),(777,-432)],'77a747')
    if new:
        for x in (527,):
            crayon([(x,-431),(x,-401),(x+6,-382),(x+17,-398),(x+28,-387),(x+35,-430)],'51444a',4)
            for j in (9,23):p.oval(x+j,-408,3,3,'3e3134')
    count=int(64*(black if black is not None else float(state=='black')))
    for i in range(count):
        x=192+i*9.28
        p.line([(x,-454+rng.uniform(-8,8)),(x+25,-85+rng.uniform(-12,12)),(x+9,-449)],'191520',24)
    if hand:
        nib(c,p,198+max(0,count-1)*9.28,450-365*abs(sin(17*t)))
    for x in (228,760):
        p.box(x-42,-74,x+42,-36,'e9bd65',0,0,.73)


@picture
def SEAT(c,p,t=0.,state='omar'):
    p.box(0,-540,960,0,'261c36',lw=0)
    for x in range(-120,1200,200):
        p.box(x,-330,x+183,-14,'602b40',33)
        p.box(x+10,-200,x+171,-28,'82334d',30)
    for x,n in [(299,'BEN'),(661,'OMAR')]:
        p.box(x-168,-529,x+168,-75,'741933',45)
        p.box(x-149,-445,x+149,-93,'b53448',41)
        p.box(x-137,-259,x+137,-112,'cf4350',31)
        p.box(x-153,-439,x+153,-402,'912239',23)
        p.box(x-152,-423,x+152,-395,'dd4852',23)
        if state in (n.lower(),'both'):
            P.draw(c,n,x,480,278,t,'sit',d=1 if n=='BEN' else -1,ch=8 if state=='both' else 3,
                   seat=(x,395),yaw=.08,hands='arms',over=dict(ankles={'l':(-.075,-.0385),'r':(.075,-.0385)},reach={'l':(-.175,-.23),'r':(.175,-.23)},face_yaw=.32 if n=='BEN' else -.32,emo='smile' if state=='both' else 'sad',look=(0,-.55)))
    for x in (119,480,841):
        p.box(x-32,-536,x+32,-339,'462537',17)
        p.box(x-31,-408,x+31,-335,'9e364a',15)
    p.box(0,-540,960,0,'fff4c7',0,0,.05+.022*sin(11*t))


@picture
def EYEBROWS(c,p,t=0.,fix=0.,pen=False):
    p.box(0,-540,960,0,'392c47',lw=0)
    for i in range(32):
        x=(i*177-97*t)%1050
        y=-(89*i+292*t)%620-610
        p.line([(x,y),(x-15,y-47)],'d5cedb',3,.42)
    g=I.draw(c,'head',480,745,236,t,brow=2*fix-1,wet=fix,open_=.05)
    if pen:
        nib(c,p,*g['brow_r' if pen=='right' else 'brow_l'],col='ffca20')
    return {k:(x*2,y*2) for k,(x,y) in g.items()}

page,seat,family,eyebrows=PAGE,SEAT,FAMILY,EYEBROWS
