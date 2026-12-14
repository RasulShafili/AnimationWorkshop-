"""Street elevations in cm. The door swings inward on its outer jamb."""
from math import cos, sin, pi
from ..core import _box, _oval, _shape, _grad, _line, _save
from ._metal import frame, bolt, label, tube

# sign, wall, awning, joinery, outline, inner wall
shops = {
    'bakery': ('HONEY BAKERY','ffdaaa','ed7355','aa4340','763442','ac6152'),
    'cafe': ('BEAN CAFE','eac3a0','439f91','246161','193e48','825040'),
    'market': ('GROVE MARKET','f6dfac','85b952','407549','275045','617751'),
    'pharmacy': ('PHARMACY','d9edea','22bba3','147d79','205565','557f93'),
}
meta = dict(name='Shop front', size_m=(6.,4.5), anchor='facade base centre',
            views=('side',), contacts={'door':(2.07,.02),'hinge':(2.6,0),
            'handle':(1.665,1.04),'sill':(-.93,.57)},
            animatable={'kind':tuple(shops),'door':(0.,1.)})

cream, gold, wood = 'fff4d9','ffc56b','744436'


def emblem(c,k):
    if k=='pharmacy':
        for w,h in [(40,14),(14,40)]:
            _box(c,-w/2,-h/2,w,h,2,'119582')
    elif k=='market':
        _line(c,[(0,-6),(-3,-17)],wood,3)
        _shape(c,[(0,-10),(1,-21,13,-20,16,-19),(12,-10,8,-9,0,-10)],'5f983d')
        _shape(c,[(0,-7),(-24,-18,-20,14,-7,18),(-2,20,0,16,6,18),
                  (18,20,26,-16,0,-7)],'e85539','b03d2c',1)
        _line(c,[(-11,3),(-11,-1,-10,-2,-7,-3)],'ffa478',3)
    elif k=='cafe':
        _oval(c,13,2,7,6,cream,wood,3)
        _shape(c,[(-16,-5),(14,-5),(13,18,-15,18,-16,-5)],wood)
        _line(c,[(-17,15),(16,15)],wood,3)
        for x in (-7,2):
            _line(c,[(x,-10),(x+5,-14,x-4,-14,x+1,-19)],wood,2)
    else:
        c.rotate(-.4)
        _box(c,-21,-11,42,23,11,'e99335','b35c29',2)
        for x in (-11,-2,7):
            _line(c,[(x,-8),(x+4,0)],cream,3)


def bread(c,x,y,w,h):
    _box(c,x,y-h,w,h,h*.49,_grad(y-h,y,'ffda77','cf6929'),'a85129',1)
    for j in range(3):
        u=x+w*(.23+j*.2)
        _line(c,[(u,y-h*.87),(u+4,y-h*.47)],'ffebac',2.5)


def cake(c,x,y,w,col):
    _box(c,x,y-22,w,22,3,'f7ba79',wood,1)
    _box(c,x,y-11,w,4,0,cream)
    _box(c,x-1,y-24,w+2,8,4,col,wood,.8)
    for i in range(3):
        u=x+w*(i+.5)/3
        _oval(c,u,y-25,5,4,cream)
        _oval(c,u,y-29,3,3,'e04542','ae3732',.7)
    _box(c,x-4,y-2,w+8,2,1,cream)


def produce(c,x,y,i):
    col,edge=[('f35a3a','ba3627'),('ffb430','ce7123'),('a5cf46','5a882e'),
              ('9961ad','673e82')][i%4]
    for j in range(2):
        for n in range(3+j):
            a,b=x+13+n*18+(1-j)*9,y-33+j*12
            _oval(c,a,b,10,10,_grad(b-10,b+8,col,edge),edge,.8)
            _oval(c,a-4,b-4,2,1.6,'fff7bdac')
            _shape(c,[(a,b-8),(a-1,b-15,a+7,b-14,a+8,b-14),(a+6,b-8)],'46813a')
    _box(c,x,y-20,80,20,1,'925337',wood,1)
    for h in (9,20):
        _box(c,x,y-h,80,9,1,'e59a53',wood,.8)
        for a in (5,75):
            _oval(c,x+a,y-h+4,1,1,wood)
    _box(c,x+27,y-18,26,12,1,cream)
    _line(c,[(x+32,y-12),(x+47,y-12)],'ae6244',2)


def cup(c,x,y,col):
    _oval(c,x+10,y-11,5,5,wood,col,2.6)
    _shape(c,[(x-11,y-19),(x+11,y-19),(x+10,y+3,x-10,y+3,x-11,y-19)],
           _grad(y-19,y,col,'c28c63'),wood,.8)
    _line(c,[(x-11,y-18),(x+11,y-18)],cream,1.6)
    _box(c,x-14,y-3,28,3,1.5,cream,wood,.7)


def pastry(c,x,y,muffin):
    with _save(c):
        c.translate(x,y)
        if muffin:
            _shape(c,[(-12,-16),(12,-16),(9,0),(-9,0)],'d78251',wood,1)
            for a in (-7,-2,3,8):
                _line(c,[(a,-13),(a*.8,-2)],gold,1.4)
            _box(c,-14,-28,28,15,7,_grad(-28,-13,'da9258','874733'),wood,1)
            for a,b in [(-7,-21),(0,-24),(5,-19)]:
                _oval(c,a,b,2,2,'583536')
        else:
            _shape(c,[(-21,0),(-20,-27,20,-27,21,0),(11,-8,-11,-8,-21,0)],
                   _grad(-20,0,'ffdd77','c76727'),wood,1)
            for a in (-1,1):
                _line(c,[(a*14,-13),(a*10,-6)],'ad5527',1.5)
            _shape(c,[(-9,-18),(-6,-23,6,-23,9,-18),(5,-6),(-5,-6)],
                   _grad(-22,-6,'ffe393','ef9632'),'ae5725',1)


def stock(c,k,y,row,d):
    if k=='bakery':
        for i in range(6):
            x=38+57*i
            if row:
                cake(c,x,y,44,['f88b8c',cream,'884737'][i%3])
            elif i in (0,5):
                for j in range(3):
                    with _save(c):
                        c.translate(x+22,y)
                        c.rotate((j-1)*.33)
                        c.rotate(-pi/2)
                        bread(c,0,7,63,14)
                _shape(c,[(x-3,y-26),(x+47,y-26),(x+42,y),(x+2,y)],'c47a38',wood,1)
                _box(c,x-5,y-27,54,6,2,gold,wood,1)
            else:
                bread(c,x-3,y,52,24)
                bread(c,x+5,y-23,38,17)
    elif k=='market':
        for i in range(4):
            produce(c,37+86*i,y,i+row*2)
    elif k=='pharmacy':
        for i in range(14):
            x=39+24*i
            col=('48ab9b','e97d59','5c97d3','a078ae')[(i//3+row)%4]
            h=30+(i//3%3)*6
            if (i//3+row)%2:
                _box(c,x+3,y-30,14,10,2,'aa673b')
                _box(c,x+2,y-34,16,7,1,'edf6f9','7594a1',.8)
                _box(c,x,y-26,20,26,4,'c87d45','8b4833',1)
                h=17
            _box(c,x,y-h-(3 if h==17 else 0),20,h,1,'f9f6e8','849ba6',.8)
            _box(c,x,y-h,20,6,0,col)
            _line(c,[(x+5,y-h+10),(x+15,y-h+10)],'8dafba',1.7)
    elif row:
        for x in (42,272):
            _box(c,x,y-4,100,4,2,cream,wood,1)
            for i in range(3):
                pastry(c,x+17+33*i,y-4,True)
        for x in (162,207,252):
            pastry(c,x,y,False)
    else:
        # Espresso machine with group heads, drip tray and stacked cups.
        _box(c,137,y-64,137,64,6,'bb4937',wood,1)
        _box(c,146,y-45,119,40,2,'553e39')
        for x in (166,222):
            _box(c,x,y-46,23,12,2,'b1b6b5',wood,1)
            _line(c,[(x+12,y-34),(x+34,y-34)],'453339',4)
            _oval(c,x+22,y-17,6,5,wood,cream,3)
            _box(c,x+2,y-25,20,18,5,cream)
            for j in (0,1):
                _box(c,x+j*23,y-76,20,12,3,cream,wood,1)
        for h,t in [(65,20),(8,8)]:
            _box(c,134,y-h,143,t,3,_grad(y-h,y-h+t,'faf2dc','989797'),wood,1)
        for x in (150,160,250,260):
            _oval(c,x,y-55,3,3,'4d565a')
        _oval(c,205,y-55,8,8,cream,wood,1)
        _line(c,[(205,y-55),(208,y-59)],wood,2)
        for x in (286,331):
            _box(c,x,y-43,37,43,4,'d9a367',wood,1)
            _box(c,x,y-46,37,6,1,'976041',wood,1)
            _oval(c,x+18,y-21,12,12,'4b756b')
            _oval(c,x+18,y-21,5,8,cream)
            _line(c,[(x+16,y-28),(x+21,y-15)],'4b756b',2)


        _box(c,43,y-64,85,64,3,'284b47','c18046',3)
        for j,(name,w) in enumerate([('COFFEE',65),('LATTE',43),('MOCHA',51)]):
            label(c,d,name,85,y-50+19*j,w,11 if j else 13,cream if j else gold)
        _line(c,[(53,y-41),(117,y-41)],gold,1)
        for x in (302,346):
            cup(c,x,y-46,cream)


def glass(c,x,y,w,h):
    with _save(c):
        c.rectangle(x,y,w,h)
        c.clip()
        _box(c,x,y,w,h,0,_grad(y,y+h,'477f923f','baf7ff13'))
        for dx,t in ((.21,.13),(.38,.04),(.92,.18)):
            a=x+w*dx
            _shape(c,[(a,y),(a+w*t,y),(a+w*t-h*.43,y+h),(a-h*.43,y+h)],'ffffff26')


def interior(c,k,edge,wall):
    _box(c,454,218,106,195,0,_grad(218,413,edge,wall))
    _box(c,454,413,106,35,0,_grad(413,448,'92796c','e3c6a1'))
    for u in (462,492,522,552):
        _line(c,[(u,413),(u+(u-507)*.36,448)],'876962',.9)
    for v in (424,440):
        _line(c,[(454,v),(560,v)],'876962',.9)
    _line(c,[(478,218),(478,258)],'51434a',2)
    _oval(c,478,265,7,8,'fff1ae')
    _shape(c,[(462,265),(472,252),(484,252),(494,265)],gold,wood,1)
    # Recessed counter, with a plinth meeting the back of the tiled floor.
    _box(c,454,338,72,75,1,_grad(338,413,'92523a','bc7850'),wood,1)
    _box(c,454,404,72,9,0,wood)
    for u in (464,485,506):
        _line(c,[(u,347),(u,403)],'844737',1.2)
    _box(c,454,331,76,9,1,_grad(331,340,'ffe1a6','cd8749'),wood,1)
    if k=='market':
        with _save(c):
            c.translate(458,331)
            c.scale(.8,.8)
            produce(c,0,0,2)
    elif k=='bakery':
        bread(c,458,331,56,19)
        bread(c,463,312,42,16)
    elif k=='cafe':
        cup(c,470,331,cream)
        cup(c,505,331,gold)
    else:
        for i,col in enumerate(('41aa9d','ee8754','41aa9d')):
            u=458+22*i
            _box(c,u,300,18,31,1,cream,'64919a',1)
            _box(c,u,305,18,7,0,col)
            _line(c,[(u+4,317),(u+14,317)],'7594a1',2)


def door(c,d,opening,trim,edge,wall,k):
    a=pi*.5*opening
    w=106*cos(a)
    _box(c,447,212,120,237,1,trim,edge,1.5)
    with _save(c):
        c.rectangle(454,218,106,230)
        c.clip()
        interior(c,k,edge,wall)
        # The exposed return remains visible when the glazed face is edge-on.
        t=10*sin(a)
        if t:
            _box(c,560-w-t,219,t,229,0,_grad(219,448,edge,trim,edge))
            _box(c,560-w-t,219,t,229,0,'241d3590')
            _line(c,[(561-w-t,220),(561-w-t,447)],trim,1)
    if w>.01:
        with _save(c):
            c.translate(560-w,0)
            c.scale(max(.001,cos(a)),1)
            _box(c,0,219,106,229,0,trim,edge,1.3)
            _box(c,10,230,86,173,1,_grad(230,403,'395567','94b9bb'),edge,2)
            glass(c,10,230,86,173)
            _box(c,9,412,88,26,1,edge)
            _box(c,12,415,82,20,1,trim)
            if w>=42.4:
                _line(c,[(30,280),(54,255),(78,280)],cream,1)
                _box(c,23,278,62,25,3,cream,edge,1)
                label(c,d,'OPEN',54,290,45,12,edge)
            for y in (329,363):
                _box(c,4,y-3,14,6,2,'d6964c',wood,.7)
            tube(c,10,326,5,40,2,('ca7e31','fff6c4','e59834'),wood,.6)
            _oval(c,6,379,3,3,gold,wood,.7)
            if opening:
                _box(c,0,219,106,229,0,edge+format(round(100*sin(a)),'02x'))
    _box(c,560,218,6,230,0,trim)
    _line(c,[(560,218),(560,448)],edge,1.5)
    for y in (235,338,419):
        tube(c,558,y,4,13,1)
    _box(c,445,448,124,1.8,0,'999392')


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    s=state or {}
    k=s.get('kind','bakery')
    title,wall,accent,trim,edge,inner=shops[k]
    opening=max(0,min(1,s.get('door',s.get('door_open',0))))
    with frame(c,x,ground_y,px_per_m,facing):
        c.translate(-300,-450)
        _box(c,1,1,598,448,0,_grad(0,450,cream,wall),'b6977f',1.5)
        for y in range(135,435,31):
            _line(c,[(2,y),(598,y)],'986a583e',1)
        for u in (6,575):
            _box(c,u,10,19,430,1,cream,'bc9f8a',1)
            _box(c,u+5,30,9,393,1,wall)
            _box(c,u-4,415,27,34,1,trim,edge,1.4)
        _box(c,32,194,350,255,2,trim,edge,2)
        for u in (42,155,268):
            _box(c,u,409,104,31,2,edge)
            _box(c,u+3,412,98,25,1,trim)
        _box(c,38,195,338,199,0,_grad(195,394,edge,inner))
        for u in ((88,326) if k=='cafe' else (88,207,326)):
            _line(c,[(u,200),(u,238)],'51434a',2)
            _oval(c,u,246,8,9,'fff1ae')
            _shape(c,[(u-18,246),(u-7,232),(u+7,232),(u+18,246)],gold,wood,1)
        for row,y in enumerate((324,390)):
            stock(c,k,y,row,facing)
            _box(c,37,y,340,8,1,_grad(y,y+8,'ffd18b','b27247'),wood,1)
        glass(c,38,195,338,199)
        _box(c,28,393,358,10,2,_grad(393,403,cream,'d2b091'),'a38370',1)
        door(c,facing,opening,trim,edge,inner,k)
        _box(c,18,16,564,98,3,_grad(16,114,trim,edge),edge,2)
        _box(c,26,25,548,80,2,trim,gold,1.4)
        _oval(c,90,65,33,33,cream,gold,2)
        with _save(c):
            c.translate(90,65)
            emblem(c,k)
        tw=min(387,len(title)*36)
        label(c,facing,title,341,65,tw,41,cream)
        for u in (34,566):
            for y in (34,96):
                bolt(c,u,y,2)
        _box(c,6,9,588,10,2,trim,edge,1.2)
        _box(c,1,1,598,11,1,_grad(1,12,cream,wall),'a88c77',1.5)
        _box(c,11,177,578,49,2,'57364336')
        for i in range(17):
            a,b=28+i*32,11+i*34
            light,dark=(accent,trim) if i%2==0 else (cream,'e9cfaf')
            _shape(c,[(a,114),(a+32,114),(b+34,183),(b,183)],
                   _grad(114,183,light,light,dark),'74534050',.95)
            _shape(c,[(b,183),(b+34,183),(b+34,197),
                      (b+34,219,b,219,b,197)],_grad(183,213,light,dark),'63383a70',1)
        _box(c,25,111,550,6,2,trim,edge,1)
