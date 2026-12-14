"""City bicycle. contacts() returns side elevation points in metres, height up."""
from math import pi,tau,cos,sin
import cairo
from ..core import _save,_oval as O,_box as B,_line as L,_shape as P,_grad as G

ink='303040'
silver='c6c9d1'
red='d74834'


def contacts(state=None):
    s=state or {}
    k=.86 if s.get('size')=='kid' else 1
    a=s.get('pedal_angle',.55)
    return dict(saddle=(-.23*k,.91*k),hands=((.35*k,1.02*k),)*2,
                pedals=tuple((k*(-.10+i*.17*cos(a)),k*(.29-i*.17*sin(a))) for i in (1,-1)),
                tyres=((- .53*k,0),(.53*k,0)))


meta=dict(name='Bicycle',size_m=(1.74,1.04),width_m=.61,views=('side',),
          sizes_m=dict(adult=(1.74,1.04),kid=(1.4964,.8944)),
          anchor='middle of ground line',contacts=contacts(),
          kid_contacts=contacts(dict(size='kid')),
          animatable=dict(size=('adult','kid'),wheel_angle='radians',pedal_angle='radians'))


def wheel(c,x,a):
    with _save(c):
        c.translate(x,-34)
        c.rotate(a)
        for i in range(32):
            u=i*tau/32
            v=u+(-1 if i%2 else 1)*.82
            L(c,[(2*cos(v),2*sin(v)),(30*cos(u),30*sin(u))],'777988',.31)
        for r,w,col in ((31.7,4.55,'252637'),(32,3.1,'494858'),(31,.8,'e9d7b9'),
                        (29.6,1.7,ink),(29.6,1,'c8cbd1')):
            c.arc(0,0,r,0,tau)
            c.set_source_rgb(*(b/255 for b in bytes.fromhex(col)))
            c.set_line_width(w)
            c.stroke()
        B(c,-.33,-29,.66,2.7,.22,ink)
        for i in range(48):
            L(c,[(0,-33.55),(.65,-32.85)],ink,.52)
            c.rotate(tau/48)
        B(c,-3,21,6,1.8,.7,'ffbf49','a76827',.35)
        O(c,0,0,3,3,silver,ink,.6)


def tube(c,pts,w,col=red,edge='862e2a'):
    L(c,pts,edge,w+.8)
    L(c,pts,col,w)
    with _save(c):
        c.translate(-.25,-w*.25)
        L(c,pts,'ffffff7a',w*.21)


def pedal(c,a):
    x,y=-10+17*cos(a),-29+17*sin(a)
    tube(c,[(-10,-29),(x,y)],2.2,'838594',ink)
    B(c,x-5,y-1.6,10,3.2,.7,'484855',ink,.5)
    B(c,x-4,y-.8,8,1.5,.3,'ffbc40')
    O(c,x,y,.95,.95,silver,ink,.4)


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    _draw(c,x,ground_y,px_per_m,facing,state)


def _draw(c,x,ground_y,px_per_m,facing,state,far_leg=None):
    s=state or {}
    k=px_per_m*(.0086 if s.get('size')=='kid' else .01)
    a=s.get('pedal_angle',.55)
    with _save(c):
        c.translate(x,ground_y)
        c.scale(k*facing,k)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        for u in (-53,53):
            wheel(c,u,s.get('wheel_angle',0))
        if far_leg:
            far_leg(c)
        pedal(c,a+pi)
        tube(c,[(-10,-29),(-23,-86)],2.55,silver,ink)
        tube(c,[(-53,-34),(-20,-72)],1.8)
        tube(c,[(-53,-34),(-10,-29)],2)
        tube(c,[(-10,-29),(39,-72)],4.45)
        tube(c,[(-20,-72),(35,-83)],3)
        tube(c,[(-10,-29),(-20.6,-75)],3.5)
        tube(c,[(36,-82),(46,-47),(48,-39,50,-36,53,-34)],2.6)
        tube(c,[(39,-72),(32,-94),(40,-97),(35,-102)],2.3,silver,ink)
        tube(c,[(34,-86),(39.5,-69)],4.4)
        for u,y in ((-20.5,-75),(34,-86),(39.5,-69)):
            L(c,[(u-2.5,y+.6),(u+2.5,y-.6)],ink,1.7)
        for u,y in ((15,-51),(18,-53.6)):
            L(c,[(u-1.45,y-1.6),(u+1.45,y+1.6)],'ffcc75',1.5)
        # Saddle rails, stitched cover and rear reflector
        L(c,[(-31,-87),(-24,-83),(-15,-87)],ink,1.1)
        P(c,[(-34,-88),(-34,-93,-21,-90,-10,-89),(-7,-89,-7,-86,-11,-86),
             (-22,-86),(-28,-82,-34,-84,-34,-88)],G(-91,-84,'955639','5b3740'),ink,.7)
        L(c,[(-31,-89),(-24,-89,-18,-88,-12,-88)],'f1ae77',.55)
        B(c,-26,-82,4,3,1,'fc5a35',ink,.6)
        L(c,[(40,-102),(60,-88,46,-84,39,-70)],ink,.55)
        L(c,[(38,-101),(49,-88,21,-88,18,-80)],ink,.52)
        L(c,[(36,-102),(42,-101),(45,-96)],ink,1)
        B(c,31,-103.7,9,3.4,1.6,'764639',ink,.65)
        O(c,35,-102,1.9,1.9,'99593c',ink,.55)
        B(c,35,-91,6,4,1,ink)
        B(c,40,-91,2,4,.7,'fff1ae',ink,.45)
        # Chain, rear sprocket and five-arm crank spider
        O(c,-53,-34,5,5,'9193a0',ink,.7)
        O(c,-10,-29,9,9,'535664',ink,.6)
        with _save(c):
            c.translate(-10,-29)
            c.rotate(a)
            for i in range(5):
                O(c,5.5,0,2.3,2.1,'cacbd1',ink,.5)
                c.rotate(tau/5)
        chain=[(-53,-39),(-10,-38), (2,-38,2,-20,-10,-20),(-54,-29),
               (-60,-30,-60,-39,-53,-39)]
        L(c,chain,ink,1.25)
        with _save(c):
            c.set_dash([.65,.8])
            L(c,chain,silver,.5)
        # Offset alloy shoulder at the far crank mounting.
        tube(c,[(-10,-29),(-10-11*cos(a),-29-11*sin(a))],2.45,'9295a3',ink)
        pedal(c,a)
        for u,y in ((-53,-34),(-10,-29),(53,-34)):
            O(c,u,y,1.8,1.8,silver,ink,.55)
            O(c,u,y,.8,.8,'686a77')


def rider_pose(state=None):
    """Metres forward/up from ground centre. Hands and sole targets are near, far."""
    points = contacts(state)
    scale = .86 if (state or {}).get('size') == 'kid' else 1.
    x, y = points['saddle']
    return dict(hip=(x, y + .04 * scale), hands=points['hands'],
                feet=tuple((u, v + .016 * scale) for u, v in points['pedals']))
