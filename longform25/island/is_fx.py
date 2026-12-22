"""Island world FX. Cairo, local seconds, s = pixels/metre, y down. See out/fx/FX_REPORT.md."""
from contextlib import contextmanager
from math import sin, cos, pi, tau, exp, atan2, ceil
from random import Random
import cairo
import is_sets as S
import is_sets_beach as B
import is_sets_sea as Sea
import is_sets_jungle as J
import is_sets_city as City
import is_sets_home as Home
from is_sets import line, oval, poly, box, label, halo, shadow, P, hexmix

WHITE = 'fffefa'
FOAM = 'dcffff'


def _u(v):
    return min(1., max(0., v))


def _mix(a, b, u):
    return tuple(x+(y-x)*u for x,y in zip(a,b))


@contextmanager
def _at(c,x=0,y=0,k=1,a=0):
    c.save()
    try:
        c.translate(x,y)
        c.rotate(a)
        c.scale(k,k)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        yield
    finally:
        c.restore()


def _dot(c,x,y,r,col=WHITE,a=1,h=1):
    oval(c,x,y,r,r*h,col,0,a,False)


def _clip(c,pts):
    c.new_path()
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.clip()


def _sample(pts,x):
    for (a,b),(d,e) in zip(pts,pts[1:]):
        if x <= d:
            return b+(e-b)*_u((x-a)/(d-a))
    return pts[-1][1]


def waves(c,t,shore,amp=9,rows=3):
    pts = [(0,shore),(2400,shore)] if isinstance(shore,(int,float)) else shore
    for j in range(rows):
        row=[]
        for x in range(int(pts[0][0]),int(pts[-1][0])+1,6):
            y=_sample(pts,x)+amp*(sin(t*2.6-x*.009)+.4*sin(x*.04+t*4)-j*2.1)
            row.append((x,y))
        poly(c,row+[(x,y-amp*1.6) for x,y in reversed(row)],'68d5dc',0,.42,False)
        line(c,row,FOAM,amp*.45,.86)
        for i,(x,y) in enumerate(row):
            p=(i*.317+t*.94)%1
            if sin(i*.27+t*3)>-.3:
                _dot(c,x,y-amp*p,amp*(1-p),WHITE,.8,.55)


def spray(c,x,y,t,r=80):
    rng=Random(5)
    for i in range(42):
        u=(rng.random()+t*1.8)%1
        dx=r*rng.uniform(-1.4,1.4)
        h=r*rng.uniform(.18,1)
        line(c,[(x+dx*v,y-4*h*v*(1-v)) for v in (max(0,u-.045),u)],FOAM,r*.044,.9*(1-u*u))


def rain(c,t,k=1):
    rng=Random(31)
    for i in range(int(1300*k)):
        z=rng.uniform(.4,1.4)
        x=(rng.random()*2650-t*490*z)%2650-120
        y=(rng.random()*1580+t*1540*z)%1580-110
        line(c,[(x,y),(x-20*z,y+63*z)],'d1edff',2*z,.35*z)
    for i in range(7):
        halo(c,(i*530-t*490)%3500-550,680,560,1460,'accdde',.14*k)


def lightning(c,t,x=1640,y=600):
    k=max(0,1-abs(t-.04)*19,.65-abs(t-.19)*12)
    if not k:return
    rng=Random(17)
    path=[(x+(y-i*y/16)*.28+rng.uniform(-48,48),i*y/16) for i in range(16)]+[(x,y)]
    for w,a in [(36,.22),(12,.6),(5,1)]:
        line(c,path,WHITE,w,a*k)
    c.save()
    c.set_source_rgba(.84,.95,1,.57*k)
    c.paint()
    c.restore()


@contextmanager
def ferry_tilt(c,t,k=1):
    """Wrap deck, rail and people. Keep horizon and weather outside."""
    a=k*(-4.3+2.8*sin(2.4*t)+.7*sin(5*t))*pi/180
    with _at(c,1200,760,1,a):
        c.translate(-1200,-760)
        yield a


def dolphins(c,x,y,t,length=145):
    for i in range(2):
        u=(t/2.8-i*.16)%1
        if u>.58: continue
        v=u/.58
        px=x+length*(4*v-2-i*1.4)
        py=y+length*.52*i
        with _at(c):
            c.rectangle(px-length,py-3*length,2*length,3*length)
            c.clip()
            Sea.dolphin(c,px,py+length*(.5-6*v*(1-v)),length,atan2(12*v-6,4))
        if v<.2 or v>.8:
            spray(c,px,py,t,length*.36)


def smoke(c,x,y,t,r=42,height=320,dark=False,age=None):
    rng=Random(99)
    for i in range(50):
        u=(i/50+t*.24)%1
        dx,dy=rng.uniform(-.75,.75),rng.uniform(.65,1.1)
        if age is not None and u>age*.24:continue
        rad=r*(.24+1.27*u)*dy
        px=x+height*(.32*u*u+.04*sin(u*12-t*2)*u)+dx*rad
        py=y-height*u
        a=(1-u**3)*(.93 if dark else .34)
        _dot(c,px,py,rad,'27222b' if dark else 'ddd8ce',a)
        _dot(c,px-rad*.23,py-rad*.22,rad*.69,'51434a' if dark else WHITE,a*.42)


def explosion(c,x,y,t,r=175):
    if t<0:return
    smoke(c,x,y,t,r*.96,r*4.6,True,t)
    if t>1.6:return
    rng=Random(29)
    k=_u(t*8)*_u((1.35-t)*1.4)
    halo(c,x,y,r*2,r*2,'ff761a',k)
    for i in range(32):
        v=t/rng.uniform(.65,1.6)
        dx,h=rng.uniform(-2,2),rng.uniform(.65,2.1)
        if v<1:
            with _at(c,x+r*dx*v,y-r*4*h*v*(1-v),r/180,v*(10+i)):
                poly(c,[(-9,-4),(10,-6),(4,7)],'473439',1)
    for col,f in [('ce3820',1),('ff8615',.83),('ffed79',.62),('fffadb',.32)]:
        _dot(c,x,y-r*.7*t,r*k*f*.6,col,k)
        for i in range(12):
            a=i*tau/12
            _dot(c,x+r*k*f*.65*cos(a),y-r*(.7*t+k*f*.68*sin(a)),r*k*f*(.48+.1*sin(i*7+t*12)),col,k)


def campfire(c,x,y,t,s=150,k=1):
    if k<=0:return
    with _at(c,x,y-.09*s,s*k/150):
        smoke(c,0,-60,t,39,310)
        halo(c,0,-40,190,160,'ff991e',.59)
        for col,f in [('ee4922',1),('ffb710',.75),('fff596',.49)]:
            for i in range(-2,3):
                w=24*f
                x0=i*20*f
                h=(120-25*abs(i)+17*sin(t*15+i*8))*f
                tip=x0+18*sin(t*8+i)
                c.move_to(x0-w,0)
                c.curve_to(x0-w*2,-h*.42,tip+10,-h*.7,tip,-h)
                c.curve_to(tip+4,-h*.61,x0+2*w,-h*.24,x0+w,0)
                c.set_source_rgb(*S.I.C(col))
                c.fill()
        for i in range(18):
            u=(i*.38+t*.8)%1
            _dot(c,37*sin(i*8+u*4)+30*u,-25-185*u,3*(1-u),'ffe989')


def focus(c,x,y,t,s=150,lens=None):
    lx,ly=lens or (x-.36*s,y-.92*s)
    if lens is None or t<2.6:
        if lens is None:
            # A forked stick supports the glasses for the hands-free insert.
            line(c,[(lx-.14*s,y),(lx-.14*s,ly),(lx-.2*s,ly-.08*s)],'764729',5)
            line(c,[(lx-.14*s,ly),(lx-.08*s,ly-.07*s)],'764729',4)
        with _at(c,lx,ly,s/150):
            for i in (0,50):
                oval(c,i,0,22,14,'b5eafa',3,.72)
                line(c,[(i+19,-7),(i+33,-33),(i+40,-30)],'423648',3)
            line(c,[(22,0),(28,0)],'423648',3)
        if t<2.6:poly(c,[(lx-.13*s,ly),(lx+.13*s,ly),(x,y-.09*s)],'fffba3',0,.57,False)
        if t<2.6:halo(c,x,y-.09*s,s*.3,s*.3,'ffcc29',.92)
        if t<2.6:_dot(c,x,y-.09*s,6+sin(t*18))
    if .65<t<2.4:smoke(c,x,y-.09*s,t,s*.1,s,age=t-.65)
    campfire(c,x,y,t,s,_u((t-1.5)/1.2))


def still(c,t,x=1820,y=1150,s=None):
    s=s or P(y,B.CP_HZ)
    with _at(c,x,y,s/200):
        for i in range(6):
            u=(t*.43+i/6)%1
            v=_u((u-.26)/.52)
            px=(-1)**i*(70+i*10)*(1-v*v)-8
            py=-22+12*v*v+16*_u((u-.78)/.22)**2
            r=4.4*_u(u*4)
            oval(c,px,py,r,r*1.26,'62caf2',.8)
            _dot(c,px-1,py-1,r*.44)
        _dot(c,-8,7,3+9*(t*2.58%1),FOAM,.74,.23)


def ripple(c,x,y,t,r=120,angle=0):
    with _at(c,x,y,1,angle):
        for i in range(3):
            u=(i/3+t*1.4)%1
            line(c,[(r*u*cos(j*.08),r*u*sin(j*.08)) for j in range(-8,9)],WHITE,3,.95*(1-u))


def doorbell(c,t):
    x,g=J.TH_BELL
    y=J.TH_PLAT+.45*J.TH_S
    k=_u((t-.2)*9)
    ring=sin(24*(t-.32))*exp(-3*max(t-.32,0)) if t>.32 else 0
    with _at(c,x,g,J.TH_S/150):
        shadow(c,24,0,26)
        for d in (-1,1):
            for i in range(3):
                line(c,[(23,-9),(23+d*(20+i*3),-11+i*3),(23+d*(25+i*4),0)],'a3342e',2)
            p=23+d*23
            line(c,[(23+d*13,-10),(p,-22)],'bd3626',4)
            for a in (-1,1):
                poly(c,[(p-5,-21),(p+5,-21),(p+a*(8-7*k),-33)],'fa6242',1)
        oval(c,23,-12,18,10,'f65b37',1.5)
        for p in (16,30):
            oval(c,p,-22,4,5,WHITE,1)
            _dot(c,p-1,-22,2,'271924')
    with _at(c,x,y,J.TH_S/150,ring*.28):
        oval(c,0,0,34,37,'ffdfbd',2)
        for i in range(-2,3):
            line(c,[(0,-32),(i*12,26-3*i*i)],'d69574',2)
        _dot(c,0,-29,4,'a76848')
    if abs(ring)>.06:
        for a in (0,pi):ripple(c,x,y,t,100,a)


def parrot(c,x,y,t,s=150):
    with _at(c,x,y,s/150):
        poly(c,[(-8,-24),(-21,16),(-1,0)],'326bad',1)
        for p in (-4,4):
            line(c,[(p,-14),(p,0),(p+4,1)],'65402a',3)
        oval(c,0,-28,13,20,'e9462e',2)
        oval(c,-5,-26,8,14,'ffc130',1)
        with _at(c,2,-41,1,.58*sin(t*3)**5):
            oval(c,1,-8,11,12,'ed5035',1.5)
            oval(c,5,-9,5,5,WHITE,1)
            _dot(c,6,-9,2.6,'241925')
            poly(c,[(10,-9),(20,-3),(12,2)],'423842',1)


def windmill(c,t,rpm=23):
    J.blades(c,*J.WM_HUB,J.WM_S,t*tau*rpm/60)
    for d,x,g in [(-1,300,1080),(1,2150,1060)]:
        a=(J.WM_X+d*.3*J.WM_S,J.WM_G-3.2*J.WM_S)
        b=(x,g-2.6*P(g,J.WM_HZ))
        for i in range(9):
            u=(i+.5)/9
            px,py=_mix(a,b,u)
            py+=70*sin(pi*u)
            dt=t-.073*i
            k=_u(dt*6)*(.91+.09*sin(dt*27) if dt>.34 else .52+.47*sin(dt*51))
            halo(c,px,py+18,57,57,'ffcb32',k)
            _dot(c,px,py+18,6,WHITE,k,1.32)
            if d==1 and i==6:parrot(c,px,py,t,P(g,J.WM_HZ))


def trolley(c,u,t=0,speed=0):
    x=_mix(B.ZP_TOP,B.ZP_END,_u(u))[0]
    y,s=B.cable_y(x),B.rider_scale(x)
    if speed:
        from is_cast import speed_lines
        speed_lines(c,2400,1350,x,y+s,speed,1.55*s,seed=int(t*24))
    B.pulley(c,x,y,s)
    a=x/(.09*s)
    line(c,[(x,y),(x+.068*s*cos(a),y+.068*s*sin(a))],'3d414a',2)
    return x,y+.55*s,s


def bike(c,x,floor,H,t,d=1,rpm=55,layer='back',drive=False):
    from is_moves import bike_prop, bike_geom
    if layer=='back':
        shadow(c,x,floor,H*.48)
        if drive:
            a,b=bike_geom('OMAR')['rear']
            px,py=x+d*a*H,floor+b*H
            cx,cy=S.marks('bencity')['props']['crank']
            for j in (-1,1):
                line(c,[(px+j*9,py+j*7),(cx+j*34,cy+j*29)],'574438',3)
    with _at(c,x,floor):
        c.scale(d,1)
        bike_prop(c,0,0,H,'OMAR',1,tau*rpm*t/60,layer)


def ice(c,t,rpm=55):
    x,g=City.BC_ICE
    s=P(g,City.BC_HZ)
    with _at(c,x,g,s/150):
        with _at(c,-112.5,-210,1,tau*t*rpm/60):
            oval(c,0,0,35,35,'8a939c',2)
            for i in range(6):
                line(c,[(0,0),(34*cos(i*pi/3),34*sin(i*pi/3))],'505868',4)
            _dot(c,0,0,6,'d4dada')
            _dot(c,27,0,4,'ffa549')
        box(c,98,-202,20,15,'999eaa',3,1.4)
        u=t*1.35%1
        _dot(c,108,-189+187*_u((u-.53)/.47)**2,5*_u(u*3),'fff1cc',1,1.65)
        _dot(c,108,0,21+2*sin(u*tau),'ffedc7',1,.21)


def cinema(c,t,source,screen=None):
    l,a,r,b=screen or S.marks('bencity')['screen_rect']
    k=.86+.08*sin(51*t)+.06*sin(93*t)
    x,y=source
    with _at(c):
        _clip(c,[source,(l,a),(r,a),(r,b)] if x<l else [source,(l,b),(l,a),(r,a)])
        beam=cairo.LinearGradient(x,y,(l+r)/2,(a+b)/2)
        beam.add_color_stop_rgba(0,1,.94,.73,.52*k)
        beam.add_color_stop_rgba(1,1,.98,.8,.12*k)
        c.set_source(beam)
        c.paint()
    for d in (-1,1):
        line(c,[(x,y+8),(x+d*36,y+120)],'393443',8)
    box(c,x-51,y-19,57,44,'454152',6,2)
    oval(c,x,y,12,17,'fffad5',2)
    halo(c,*source,50,50,WHITE,k)
    halo(c,(l+r)/2,(a+b)/2,(r-l)*.78,(b-a)*.86,'fffad5',.42*k)


def aerial(c,x,y,t,r=150):
    rng=Random(int(t*18))
    for d in (-1,1):
        ripple(c,x,y,t,r,pi if d<0 else 0)
        line(c,[(x+d*i*r*.063,y+r*rng.uniform(-.09,.09) if i else y) for i in range(6)],'fff690',2.5)
    halo(c,x,y,35,35,'7dedff',.9)


def lake(c,t,level):
    """Between far and mid. Repaint the reservoir bed behind the logs."""
    u=_u(level)
    bed=S.marks('dam')['water']['lake']
    poly(c,bed,'956744',1)
    # Far bank closes the valley gap above the original horizon.
    bank=[(820+i*10,462-44*sin(i*pi/76)-7*sin(i*.31)) for i in range(77)]
    poly(c,bank+[(1560,584),(855,584)],'568648',1)
    for i,(px,py) in enumerate(bank[::2]):
        _dot(c,px,py,13+6*sin(i*4)**2,'427b45' if i%3 else '589846')
    for j in range(4):
        for i in range(22):
            px=867+i*31+9*sin(i+j)
            py=473+j*36-28*sin(i*pi/22)+7*sin(3*i+j)
            oval(c,px,py,22+6*sin(i),19+4*cos(i+j),
                 ('488641','4b914b','529947','579b46')[j],1)
    y=578-134*u
    w=207+103*u
    lip=[(1200+w*(i/20-1),y+2*sin(i*.6)) for i in range(41)]
    pts=lip+[(1672,839),(740,839)]
    with _at(c):
        _clip(c,pts)
        S.grad(c,680,y,1040,850-y,'398aba','6fe2dc')
        for i in range(44):
            px=744+i*83%880+14*sin(t*2+i)
            py=y+6+i*37%300
            line(c,[(px,py),(px+18+24*sin(i)**2,py)],FOAM,2,.7)
    line(c,lip,FOAM,3)


def _banks(y,flood):
    pts=J.river_poly(.35 if flood else 0)
    return tuple(_sample([(b,a) for a,b in side],y) for side in (pts[:6],pts[:5:-1]))


def _rush(c,t,rows,force):
    path=[(l,y) for y,l,r in rows]+[(r,y) for y,l,r in reversed(rows)]
    lo,hi=rows[0][0],rows[-1][0]
    if hi-lo<1:return
    with _at(c):
        _clip(c,path)
        S.grad(c,0,lo,2400,hi-lo,'226b91','44c8cf')
        rng=Random(710)
        for i in range(160):
            v=rng.random()
            u=(rng.random()+t*(.18+.57*force)*(.8+.36*rng.random()))%1
            pts=[]
            for j in range(5):
                y=lo+(hi-lo)*(u+j*.015)
                l,r=(_sample([(row[0],row[p]) for row in rows],y) for p in (1,2))
                pts.append((l+(r-l)*v+4*sin(i+u*10+j),y))
            line(c,pts,FOAM if i%3 else '155c83',1+u*6,.25+.36*force)
            if i%3==0:_dot(c,*pts[0],3+u*7,WHITE,.65,.43)
    for side in (path[:len(rows)],path[len(rows):]):
        line(c,side,FOAM,3+4*force,.8)


def river(c,t,level=1,flood=False,front=1):
    """Use kai+dry for draining, kai+flood for the returning surge."""
    if level<=0 or front<=0:return
    rows=[]
    for i in range(43):
        y=700+670*_u(front)*i/42
        a,b=_banks(y,flood)
        w=(b-a)*.48*_u(level)
        m=(a+b)/2
        rows.append((y,m-w,m+w))
    _rush(c,t,rows,int(flood))
    if flood and front<1:
        y,l,r=rows[-1]
        water_wall(c,(l+r)/2,y,t,r-l,(r-l)*.42)


def water_wall(c,x,y,t,w,h):
    with _at(c,x,y):
        edge=[(w*(i/44-.5),-h*(.4+.54*sin(pi*i/44)+.065*sin(i*2+t*9))) for i in range(45)]
        with _at(c):
            _clip(c,edge+[(w*.5,0),(-w*.5,0)])
            S.grad(c,-w*.5,-h*1.1,w,h*1.1,'afffff','13759f')
            for i,(p,q) in enumerate(edge):
                v=(i*.61+t*1.9)%1
                line(c,[(p,q*(1-v)),(p+w*.025*sin(i),q*(.74-v))],FOAM,w*.014,.62)
        for i,(p,q) in enumerate(edge):
            _dot(c,p,q,w*(.023+.018*sin(i+t*6)**2),FOAM,.92)
            _dot(c,p,q-h*.17*sin(i+t*4)**2,w*.008)
        for i in range(37):
            u=(i*.37+t*1.5)%1
            p=w*(i/36-.5)
            _dot(c,p,h*.06*sin(i*7+t*4),w*(.015+.025*u),FOAM,.98-u*.4,.62)
        spray(c,0,-h*.9,t,h*.46)


def burst(c,t):
    if t<0:return
    y,l,r=860,1080,1340
    end=860+510*_u(t/.95)
    rows=[(y,l,r)]
    if end>1000:rows.append((1000,1000,1520))
    rows.append((end,_sample([(860,l),(1000,1000),(1370,900)],end),
                 _sample([(860,r),(1000,1520),(1370,1700)],end)))
    _rush(c,t,rows,1)
    water_wall(c,1210,865,t,285,200*_u(t*5)+1)
    if t<.95:
        y,l,r=rows[-1]
        water_wall(c,(l+r)/2,y,t,r-l,95+t*105)


def fish(c,x,g,t,s=180):
    k=max(0,sin(t*15))**3
    shadow(c,x,g,.15*s)
    with _at(c,x,g-s*(.056+.075*k),s/180,.29*sin(t*15)):
        poly(c,[(-13,0),(-32,-11+6*k),(-30,9+6*k)],'4886ac',1)
        oval(c,0,0,22,10,'65b4c7',1.5)
        _dot(c,2,4,15,'d4f0dc',.92,.26)
        _dot(c,13,-3,4)
        _dot(c,14,-3,2,'21283a')
        line(c,[(-4,-3),(-8,4)],'326e85',2)


def tomato(c,x,y,s=225,state=0):
    with _at(c,x,y,s/225):
        oval(c,0,0,12,11,hexmix('ed4225','a36436',_u(state)),1.2)
        _dot(c,-5,-4,3,'ffb78a',.85)
        poly(c,[(-9,-9),(-2,-11),(0,-15),(2,-11),(9,-9),(2,-8),(0,-5),(-3,-8)],'457532',.7)


def wilt(c,x,g,state,s=200):
    k=_u(state)
    with _at(c,x,g,s/200):
        shadow(c,0,0,47)
        line(c,[(-6,0),(-6,-163)],'866040',6)
        stem=[(42*k*u**4,-146*u+68*k*u**5) for u in [i/12 for i in range(13)]]
        line(c,stem,'607331',5)
        for i in range(3,13):
            d=(-1)**i
            x0,y0=stem[i]
            with _at(c,x0,y0,1,d*(k*1.47-.47)):
                c.scale(d,1)
                poly(c,[(0,0),(16,-10),(39,-5),(49,4),(23,10)],hexmix('52943e','b18b43',k),1)
                line(c,[(0,0),(37,1)],'7c8133',1.5)
            if i in (4,7,10):
                line(c,[(x0,y0),(x0+d*20,y0+10)],'647538',3)
                tomato(c,x0+d*20,y0+20,210,k)


def volcano(c,x,y,t,s=1):
    smoke(c,x,y,t,104*s,490*s,True)
    halo(c,x,y,230*s,140*s,'ff5020',.88+.08*sin(t*13))
    _dot(c,x,y,65*s,'ff9c16',1,.2)
    for i in range(32):
        v=(i*.618+t*1.65)%1
        _dot(c,x+s*85*sin(i*7)*v,y-s*4*v*(1-v)*(38+i*2),s*(2+i%5),'ffe061')


def arc_point(start,end,h,u):
    x,y=_mix(start,end,_u(u))
    return x,y-4*h*_u(u)*(1-_u(u))


def bomb(c,start,end,h,t,d=2,predict=True,r=15):
    if predict:
        for i in range(37):
            p=arc_point(start,end,h,i/36)
            halo(c,*p,12,12,'23caff',.7)
            _dot(c,*p,3.7,'92faff')
        oval(c,*end,23,6,'48dfff',1,.55)
    u=t/d
    if 0<=u<=1:
        for i in range(12,0,-1):
            p=arc_point(start,end,h,u-i*.005)
            _dot(c,*p,r*(1-i/13),'ff8521',.86)
        x,y=arc_point(start,end,h,u)
        halo(c,x,y,3*r,3*r,'ff6920',.98)
        with _at(c,x,y,r/16,t*9):
            poly(c,[(-15,-3),(-5,-16),(12,-11),(16,7),(1,15),(-13,9)],'493035',2)
            line(c,[(-11,10),(2,2),(-1,-4),(9,-11)],'ffad1d',3)
        return x,y
    if 1<u<1+.75/d:
        spray(c,*end,t-d,r*5)
        smoke(c,*end,t-d,r*1.6,r*7,age=t-d)


def lava(c,path,t,front=1,w=40):
    if front<=0:return
    n=(len(path)-1)*_u(front)
    pts=list(path[:ceil(n)])+[_mix(path[ceil(n)-1],path[ceil(n)],n-ceil(n)+1)]
    with _at(c):
        for j,(a,b) in enumerate(zip(path,path[1:])):
            for i in range(13):
                v=i/13
                if j+v>n:break
                x,y=_mix(a,b,v)
                _dot(c,x+w*.36*sin(i*2+j*5),y,w*(.27+.14*sin(i+4*t)**2),'b02c14')
        for f,col in [(1.28,'782424'),(1,'ed3e10'),(.58,'ffa312')]:
            line(c,pts,col,w*f)
        for i in range(36):
            v=(i/36+t*.28)%1*(len(path)-1)
            if v<=n:
                x,y=_mix(path[int(v)],path[int(v)+1],v%1)
                _dot(c,x+.29*w*sin(i),y,w*.105,'fff079')
        halo(c,*pts[-1],2*w,2*w,'ff591b',.85)
        _dot(c,*pts[-1],w*.38,'ffdb48')


def ash(c,t,count=440):
    rng=Random(54)
    for i in range(count):
        z=rng.uniform(.4,1.5)
        x=(rng.random()*2400+z*87*t+27*sin(i+t*2))%2400
        y=(rng.random()*1350+z*t*156)%1350
        _dot(c,x,y,3*z,'ffae50' if i%9==0 else '534045',.8,.64)


def raft(c,x,y,t,s,crew=None):
    with _at(c,x,y+sin(3*t)*s*.06,1,.028*sin(t*2)):
        deck=Sea.raft_draw(c,0,0,s)
        if crew:crew(c,deck,s)
        waves(c,t,[(-2.75*s,0),(2.75*s,0)],s*.048,1)


def boat(c,x,y,t,s,sink=0,fold=0,crew=None,rail_first=False):
    """Local crew callback (c, deck_y, ppm) before foreground gunwale."""
    f=_u(fold)
    dip=_u(sink)*(1-f)
    a=.29*dip+.028*sin(t*3)
    with _at(c,x,y):
        c.rectangle(-6*s,-8*s,12*s,8.02*s)
        c.clip()
        c.translate(0,(.09+.57*dip+.035*sin(4*t))*s)
        c.rotate(a)
        with _at(c):
            _clip(c,[(-5*s,-7*s),(2.42*s,-7*s),(2.42*s,1*s),(-5*s,s)])
            deck=Sea.big_boat(c,0,0,s)
        with _at(c,0,0,s/100):
            tip=(426-53*f,-151-108*f)
            base=(337,-4)
            poly(c,[(231,-154),tip,base,(231,0)],'c79456',3)
            for i in range(1,7):
                line(c,[(235,-150+21*i),_mix(tip,base,i/7)],'86512d',3)
            for i in range(8):
                p=_mix((232,-154),tip,i/8)
                q=_mix((232,-154),tip,(i+1)/8)
                line(c,[p,q],'edc575',12)
                line(c,[p,(p[0],p[1]+9)],'6e482d',3)
            if f>0:
                poly(c,[(236,-149),tip,(312,-145+88*f)],'ffe5ac',2,_u(f*4))
                poly(c,[(312,-145+88*f),tip,(357,-66)],'d9a86a',2,_u(f*4))
        if rail_first:line(c,[(-3.74*s,deck),(2.35*s,-1.54*s)],'815030',s*.105)
        if crew:crew(c,deck,s)
        if not rail_first:line(c,[(-3.74*s,deck),(2.35*s,-1.54*s)],'815030',s*.105)
    waves(c,t,[(x-3.5*s,y-.43*dip*s),(x-1.9*s,y),(x+3.49*s,y)],s*.047,1)
    if dip>.42:
        spray(c,x+3.75*s,y-.25*s,t,s*.67*dip)
        for i in range(18):
            v=i/17
            p=x+(2.63+1.6*v)*s
            q=y-s*dip*(.35*sin(pi*v)+.04*sin(19*v+7*t))
            _dot(c,p,(q+y)/2,.094*s,'55bdcb',.85,1+(y-q)/(.18*s))
            _dot(c,p,q,.077*s,FOAM,.9)


def flood_boat(c,t,u,crew=None):
    y=770+540*_u(u)
    l,r=_banks(y,True)
    boat(c,(l+r)/2,y,t,(r-l)/9,crew=crew)


def rescue_ship(c,x,y,t,s=40):
    """Distant approach, x at midships. Use the rescue_ship plate for boarding."""
    with _at(c,x,y+sin(t*1.8)*s*.05,s/40,.009*sin(t)):
        shadow(c,0,2,540)
        box(c,-260,-244,82,140,'ce4939',5,3)
        box(c,-261,-246,84,23,'394357',3,2)
        line(c,[(80,-210),(80,-331)],'3c5265',5)
        line(c,[(37,-298),(122,-298)],'3c5265',5)
        for j in range(3):
            w=355-83*j
            box(c,-w,-145-55*j,2*w,64,'f7f6ea',5,3)
            for p in range(-w+14,w-28,46):
                box(c,p,-132-55*j,31,23,'47657d',3,1)
        pts=[(-510,-132),(285,-132),(548,-174),(453,0),(-464,0)]
        poly(c,pts,'faf4e8',4)
        with _at(c):
            _clip(c,pts)
            line(c,[(-510,-23),(520,-23)],'c8443a',57)
            line(c,[(-510,-62),(520,-62)],'2f6fa8',7)
        for i in range(17):
            oval(c,-447+33*i,-98,8,8,'375064',2)
        label(c,'MV  NORTHERN  STAR',303,-92,27,'234778')
        waves(c,t,[(-480,0),(460,0)],5,1)
        spray(c,465,0,t,45)


def paper_boat(c,x,g,t=30,slow=False,number=None,width=62,progress=None,crooked=0):
    """Anchor bottom centre. Key poses at quarters of a 30 or 240 second fold."""
    u=_u(t/(240 if slow else 30) if progress is None else progress)
    i=min(3,int(4*u))
    v=4*u-i
    v=v*v*(3-2*v)
    # Left hem, left corner, peak, right corner, right hem, central crease.
    poses=[
        [(-91,0),(-91,-123),(0,-123),(91,-123),(91,0),(0,-61)],
        [(-91,0),(-91,-63),(0,-63),(91,-63),(91,0),(0,-63)],
        [(-91,0),(-91,-20),(0,-97),(91,-20),(91,0),(0,-20)],
        [(-45,0),(-71,-58),(0,-119),(71,-58),(45,0),(0,-59)],
        [(-58,0),(-100,-59),(crooked*10,-90),(100,-59+crooked*11),(58,0),(0,-32)]]
    with _at(c,x,g,width/200):
        a,b,p,d,e,m=[_mix(j,k,v) for j,k in zip(poses[i],poses[i+1])]
        poly(c,[a,b,p,d,e],'fffdf2',2)
        if u<.25:
            for j in range(5):
                y=-10-j*11
                line(c,[(-86,y),(86,y)],'b0d2de',1)
            line(c,[(-91,m[1]),(91,m[1])],'939bb3',1.5)
        else:
            tri=_u((u-.25)*4)
            l=_mix(b,(-35,-39),_u((u-.75)*4))
            r=_mix(d,(35,-39),_u((u-.75)*4))
            poly(c,[l,p,m],'e0e7ef',1,tri)
            poly(c,[m,p,r],'fffced',1,tri)
            poly(c,[a,b,m,d,e],'fff9e6',2)
            poly(c,[a,m,e],'e3ddcd',1,.6)
            line(c,[b,m,d],'8aa4bb',2)
        if number is not None:
            label(c,str(number),0,-7,24,'384774')
    return u


def crown(c,x,y,s=230,rig=None,tilt=0):
    if rig is not None:
        from is_moves import crown_prop
        crown_prop(c,rig,tilt)
    else:
        with _at(c,x,y-.145*s,s/200,tilt):
            c.scale(1,.4)
            for i in range(8):
                a=i*pi/4
                p=(68*cos(a),68*sin(a))
                line(c,[(0,0),p],'86471f',7)
                oval(c,*p,7,11,'e3b050',2)
            for w,col in [(15,'694128'),(10,'b2723b')]:
                c.arc(0,0,50,0,tau)
                c.set_source_rgb(*S.I.C(col))
                c.set_line_width(w)
                c.stroke()
            oval(c,0,0,15,15,'e4ae42',3)


def notebook(c,x,y,w=76):
    with _at(c,x,y,w/200):
        box(c,-104,-131,211,269,'cf5964',9,3)
        box(c,-100,-130,200,260,'fffcf0',5,2)
        for i in range(12):
            line(c,[(-96,-92+18*i),(96,-92+18*i)],'adcada',1)
        line(c,[(-72,-128),(-72,128)],'f19e90',1)
        for i in range(9):
            _dot(c,-90,-107+i*26,5,'655550')
            line(c,[(-111,-109+i*26),(-90,-107+i*26)],'605b67',4)
        label(c,'60',9,0,74,'293a52')
        label(c,'DAYS',9,42,39,'293a52')
        line(c,[(-56,56),(67,52)],'d14c42',4)


def cone(c,x,y,t,s=232,sound=True):
    with _at(c,x,y,s/200):
        poly(c,[(-75,-14),(55,-67),(55,-2),(-75,-3)],'f57528',2)
        poly(c,[(-27,-33),(-4,-43),(-4,-3),(-27,-3)],'fff5dc',1)
        oval(c,55,-34,15,34,'ff8c39',2)
        oval(c,56,-34,11,28,'7a321e',1)
        _dot(c,54,-34,6+sin(t*40),'db6535',1,2)
        box(c,-79,-17,13,16,'493535',3,1)
        if sound:ripple(c,69,-34,t,158)


def countdown(c,t,x=520,g=1080,s=None,d=90):
    s=s or P(g,B.CX_HZ)
    value=ceil(90*(1-_u(t/d))-1e-9)
    B.board90(c,x,g,s,str(value))
    return value


def tv_banner(c,x=1200,y=455,w=1360,inset=False):
    with _at(c,x,y,w/1360):
        box(c,-680,-95,1360,190,'d9503f',14,3)
        box(c,-660,-75,1320,150,'e8574a',10,0)
        label(c,'GENIUS KID SAVES CLASS',0,43 if inset else 25,76 if inset else 82,WHITE)
        box(c,-680,-95,220,60,'f2b733',10,2)
        label(c,'LIVE',-570,-52,40,'a93427')


def mia_map(c,x=1200,top=430,w=480,route=0,framed=False):
    with _at(c,x,top,w/480):
        if framed:
            box(c,-258,-18,516,366,'855634',6,4)
            box(c,-249,-9,498,348,'e7b96a',4,2)
        Home.island_map(c,-240,0,480,330,False)
        points=[(-38,185),(-24,158),(58,119),(144,73)]
        for i in range(18):
            a,b=points[i//6:i//6+2]
            v=_u(18*route-i)
            if v>0:
                line(c,[_mix(a,b,(i%6+j)/6) for j in (0,.55*v)],'d9503f',3.5)
        if route>=1:
            line(c,[(134,56),(173,56),(173,89),(134,89),(134,56)],'d9503f',3)
            label(c,'HOME',154,43,20,'d9503f')
