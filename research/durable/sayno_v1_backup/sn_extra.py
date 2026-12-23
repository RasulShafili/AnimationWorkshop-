"""Say No insert sets. Import before resolving stages. See EXTRA.md."""
from math import pi, tau, sin, cos
from filmkit.lib import K, M, A, SL, FX, OB
import cast
import sn_extra_moves
from la_core import rect, box, oval, poly, line, label, grad, halo

R, S = SL.R, SL.S
ink = '24304a'
ROUTES = {'bus:day':'sn_extra_bus:day', 'field:day':'sn_extra_field:day', 'cinema:night':'sn_extra_cinema:night'}


def place(name, cam, marks, floor, seats, views, tod='day', blocks=()):
    def register(fn):
        key = 'sn_extra_'+name
        R.register(key, cam, marks, floor, blocks, seats, framings=views)
        R.ENGINE_SETS.add(key)
        R.MODULE[key] = __file__
        return S.stage(key, tod=tod, native=True, info=fn.__doc__)(fn)
    return register


# Side seat geometry adapted from nolook/nl_places_school.
QB = R.Cam(560, 1.45, 1250)
B_SEATS = [(-3.48,'rear'),(-2.27,'middle'),(-1.06,'front'),(.15,'spare'),(2.48,'driver')]
DRIVER = 'DRIVER'


def street(c, offset):
    c.save()
    for i in range(5):
        c.rectangle(20+i*480,250,440,395)
    c.clip()
    grad(c,0,245,2400,410,'7cc9f6','fffdd9')
    for i in range(9):
        x = (i*400-offset)%3600-600
        y = 360+45*sin(i*4)
        box(c,x,y,384,350,('ffe4ae','f9af87','f8edd8')[i%3])
        poly(c,[(x-8,y),(x+80,y-73),(x+312,y-73),(x+392,y)],'ad5851')
        for j in range(4):
            for k in range(3):
                u,v=x+23+90*j,y+22+106*k
                box(c,u,v,64,81,'6595ac',3)
                rect(c,u,v,64,12,'44647d')
                rect(c,u+28,v,6,81,'fff7e2')
    for i in range(6):
        x=(i*600+150-offset*1.4)%3600-600
        rect(c,x-13,485,26,210,'885851')
        for dx,dy,r,col in [(-67,500,92,'517d56'),(55,485,104,'75aa56'),(0,401,85,'a7cf60')]:
            oval(c,x+dx,dy,r,r,col,0,1,False)
    for i in range(5):
        x=120+i*480
        poly(c,[(x,245),(x+90,245),(x-40,650),(x-130,650)],'ffffff',0,.2,False)
    c.restore()


@place('bus', QB, dict(hero=(1.23,4.04),boy=(-.19,4.04),aisle=(-3,4.04)),
       [R.box_floor(3.35,3.44,4.32)], {n:(x,4.75,'right',.46) for x,n in B_SEATS},
       dict(two=(1710,706,1190),driver=(1900,690,875),front=(1060,733,1340)))
def bus(L,o):
    """School route, facing right."""
    m=L.ctx['mid']
    grad(m,0,0,2400,900,'f9edcf','ecae41')
    street(m,0)
    for i in range(5):
        x=i*480
        for y in (244,652):
            box(m,x+8,y-9,464,18,ink,6)
        for u in (x+14,x+466):
            rect(m,u-6,242,12,410,ink)
        box(m,x+95,44,290,32,'fffde8')
    line(m,[(0,128),(2400,128)],ink,18)
    line(m,[(0,124),(2400,124)],'ccdbdd',7)
    for x in range(110,1750,260):
        line(m,[(x,129),(x,175)],'b45b46',11)
        m.arc(x,199,24,0,tau)
        m.set_source_rgb(1,.98,.88)
        m.set_line_width(10)
        m.stroke()
    box(m,1840,141,433,81,ink)
    label(m,'07   SCHOOL',2056,199,45,'ffce68')
    grad(m,0,880,2400,470,'566277','a2a5ab')
    for y in (920,983,1075,1200):
        line(m,[(0,y),(2400,y)],'495665',4)
    box(m,2170,704,310,238,'42566a')
    box(m,2135,672,290,55,'71889a')
    line(m,[(2020,955),(2020,919)],ink,14)
    f=L.front(QB.zy(4.62))
    for x,n in B_SEATS:
        seat_(m,QB.pt,x,True)
        seat_(f,QB.pt,x,False)


def seat_(c, P, x, back):
    """double seat seen from the side, facing right: backrest at the left"""
    s = QB.pz(4.75)
    a, y = P(x, 0, 4.75)
    if back:
        poly(c, [(a - .42 * s, y - 1.12 * s), (a - .24 * s, y - 1.12 * s), (a - .16 * s, y - .42 * s), (a - .36 * s, y - .36 * s)], "2a6f74", 3)
        box(c, a - .34 * s, y - .47 * s, .72 * s, .13 * s, "3f979a", 10, 3)
    else:
        s2 = QB.pz(4.62)
        a, y = P(x, 0, 4.62)
        poly(c, [(a - .45 * s2, y - .98 * s2), (a - .33 * s2, y - .98 * s2), (a - .24 * s2, y - .40 * s2), (a - .42 * s2, y - .34 * s2)], "3f979a", 3)
        box(c, a - .38 * s2, y - .40 * s2, .80 * s2, .13 * s2, "3f979a", 10, 3)
        box(c, a - .34 * s2, y - .28 * s2, .70 * s2, .07 * s2, "24555a", 5, 2.4)
        box(c, a - .30 * s2, y - .24 * s2, .62 * s2, .24 * s2, "2f6166", 6, 2.6)      # closed seat base: no loose shoes under it
        c.new_path(); c.arc(a - .40 * s2, y - 1.02 * s2, .075 * s2, pi, tau); c.set_source_rgb(.77,.81,.84); c.set_line_width(9); c.stroke()


def wheel(c,r):
    x,y=r['hands']['r']
    line(c,[(x+46,y+19),(2180,776)],ink,24)
    line(c,[(x-14,y-52),(x+33,y+101)],ink,19)
    line(c,[(x,y),(x+46,y+19),(x+24,y+76)],ink,12)
    M._hands(c,dict(who=r['who'],r=r))


def live(s,speed=650,driver=DRIVER,face=None,score=None,pedal=0):
    name=SL.parse(s.stage)[0]
    if name=='sn_extra_bus':
        if speed:
            s.put(0,lambda c:street(c,s.u*speed))
        if driver:
            s.put(900,lambda c:line(c,[(1990,941-17*(1-pedal)),(2050,934-17*(1-pedal))],ink,14))
            p=M.sit(who=driver,leg_out=.84)
            a=M.lead(1)[1]
            x,y=p["ankles"][a]
            p["ankles"][a]=(x,y-.038*(1-pedal))
            p['reach']['r']=(.274,-.45)
            over=dict(ankles=p["ankles"],reach=p['reach'],arms_front=True,emo='neutral',mouth=0)
            over.update(face or {})
            s.seat(driver,'sit','driver',over=over,after=wheel)
    elif name=='sn_extra_cinema':
        s.put(0,lambda c:movie(c,s.u))
    elif name=='sn_extra_field' and score is not None:
        s.put(0,lambda c:board(c,score))

QF=R.Cam(490,1.56,1550)
TEAM={f'p{i+1}':(-4.45+i*1.04,8.45) for i in range(11)}


def board(c,score):
    for x in (1760,2180):
        box(c,x,249,28,351,'515868')
    box(c,1650,64,670,256,'35435c',20,8)
    box(c,1668,82,634,220,'161f31',12)
    for x,title in [(1810,'HOME'),(2160,'AWAY')]:
        label(c,title,x,139,45,'e3e7d7')
    label(c,'%d : %d'%tuple(score),1985,273,145,'ffcd58')


@place('field',QF,dict(TEAM,hero=(-4.4,6.6),left=(-.83,4.7),right=(.83,4.7),carry=(0,6.9)),
       [R.box_floor(7,3.1,10.8)],
       {'bench'+str(i+1):(x,12,'front',.265) for i,x in enumerate((3.8,4.65,5.5))},
       dict(pair=(1200,729,1570),band=(1000,687,545),team=(1200,505,2380)))
def field(L,o):
    """School football ground, looking down the pitch."""
    from la_nature import asky,bush
    c=L.ctx['mid']
    asky(c,'day',570,seed=24)
    for i in range(16):
        bush(c,i*170,570,5,58,i,cols=('44856a','77ae67','407660'))
    grad(c,0,555,2400,800,'94d36c','4caa65')
    for z in (4,8,12,16,20,24,28,32):
        y=QF.zy(z+2)
        rect(c,0,y,2400,QF.zy(z)-y,'e9f987',.17)
    for i in range(16):
        M.draw(c,'idle',K.extra(802+i,'teen'),800+i*47,563,i*.43,1,62/K.PPM)
    box(c,-5,530,2410,47,'f8eee0',3)
    rect(c,0,538,2400,8,'d77351')
    # 7.32 by 2.44 m goal, near the far touchline
    x,y,w,h=65,614,672,224
    poly(c,[(x,y),(x+39,y-23),(x+w+39,y-23),(x+w,y)],'27594e',0,.26,False)
    for j in range(29):
        a=x+j*24
        line(c,[(a,y-h),(a+35,y-h+16),(a+35,y-20)],'ffffff',2,.78)
    for j in range(9):
        b=y-h+16+j*23
        line(c,[(x,b-16),(x+35,b),(x+w+35,b)],'ffffff',2,.75)
    for a in (x,x+w):
        line(c,[(a,y),(a+35,y-20),(a+35,y-h+16),(a,y-h)],'dfebed',7)
    for col,lw in [(ink,17),('fffaf0',12)]:
        line(c,[(x,y),(x,y-h),(x+w,y-h),(x+w,y)],col,lw)
    line(c,[(0,615),(2400,615)],'fffce5',5)
    line(c,[(1040,616),(851,766),(0,766)],'fffce5',8)
    line(c,[(0,1150),(2400,1150)],'fffce5',13)
    oval(c,1200,1150,550,144,'fffce5',0,.12,False)
    c.save()
    c.translate(1200,1150)
    c.scale(1,.27)
    c.arc(0,0,550,0,tau)
    c.set_source_rgb(1,1,.89)
    c.set_line_width(22)
    c.stroke()
    c.restore()
    board(c,(0,0))
    oval(c,1800,692,205,19,'24563f',0,.35,False)
    for x in (1630,1940):
        box(c,x,556,15,136,ink)
    for y in (558,600,657):
        box(c,1590,y,420,20,'db8850')
        rect(c,1595,y+2,410,5,'ffcb84')

QC=R.Cam(260,2.12,1500)
ROWS=(5.1,4.05,3.23)
BACK=dict(view='back')


def movie(c,t):
    c.save()
    c.rectangle(465,36,1470,646)
    c.clip()
    grad(c,465,36,1470,646,'323579','ff9a93')
    for j in range(75):
        oval(c,465+(j*317-44*t)%1470,40+j*157%627,3,3,'fff7ca',0,.8,False)
    halo(c,1520,283,422,422,'ffe7be',.46)
    oval(c,1520,283,158,158,'ffe3ac',0,1,False)
    for i in range(3):
        poly(c,[(460,700)]+[(460+j*20,473+75*i+61*sin(j*.15+i*4+t*.32)+19*cos(j*.43+i)) for j in range(76)]+[(1960,700)],
             ('81568a','503967','332748')[i],0,1,False)
    # A little biplane crossing the sunset
    c.translate(960+170*sin(.82*t),290+54*cos(t*1.7))
    c.rotate(-.14+.1*sin(2*t))
    poly(c,[(-145,0),(-176,-58),(-135,-58),(-99,-13),(84,-30),(98,19),(-113,19)],'f65c43',6)
    for x in (-62,44):
        line(c,[(x,-60),(x,36)],ink,8)
    for y in (-70,31):
        box(c,-95,y,183,15,'ffcd65',7,5)
    box(c,73,-39,37,70,'ffcb5f')
    oval(c,119,-4,10,68,'fff8db',0,.52,False)
    oval(c,118,-4,14,14,ink)
    c.restore()


@place('cinema',QC,dict(aisle=(-3.47,4.98),exit=(3.47,4.98)),
       [[(d*x,z) for x,z in ((3.07,5.35),(3.85,5.35),(3.85,4.87),(3.07,4.87))] for d in (-1,1)],
       dict(ben=(-.5,ROWS[0],'front',.28),omar=(.5,ROWS[0],'front',.28),
            kevin=(1.5,ROWS[1],'front',.28)),dict(pair=(1290,801,1870)),
       'night',[('rows',-3,3,3,5.4)])
def cinema(L,o):
    """Empty house, twilight flight."""
    c=L.ctx['mid']
    grad(c,0,0,2400,1350,'160f28','493048')
    for x in (0,1950):
        for j in range(9):
            grad(c,x+50*j,0,50,950,'35132d','842b45',True)
        halo(c,x+225,402,195,225,'ff864d',.4)
        box(c,x+199,335,52,130,'ffe7ac')
    box(c,440,12,1520,694,ink)
    movie(c,0)
    for i,z in enumerate(ROWS):
        y=QC.zy(z)
        m=QC.pz(z)
        f=L.front(y+30)
        for j in range(-3,3):
            x=1200+(j+.5)*m
            box(c,x-.45*m,y-.28*m,.90*m,.28*m,'64213b',18)
            box(f,x-.47*m,y-.64*m,.94*m,.73*m,('b73751','862645','541934')[i],40,7)
            box(f,x-.43*m,y-.59*m,.86*m,.64*m,('85203e','641732','36122a')[i],34,3)
            box(f,x-.54*m,y-.46*m,.13*m,.51*m,ink,15)
            rect(f,x-.38*m,y-.58*m,.76*m,5,'ffc99a',.45)
SNACK=dict(_away=True,arms_front=True,reach={'l':(-.09,-.38),'r':(.23,-.55)})
