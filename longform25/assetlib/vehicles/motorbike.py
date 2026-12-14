"""Retro roadster, side elevation. Paired grips and pegs coincide in projection."""
from math import tau,pi
import cairo
from ..core import _save,_oval as O,_box as B,_line as L,_shape as P,_grad as G
from .bicycle import tube

ink='302e40'
rim='565567'
red='c93832'
edge='842f36'
chrome=lambda y,h:G(y,y+h,'fff6df','b2b5c2','78778a')
meta=dict(name='Motorbike',size_m=(2.06,1.21),width_m=.79,views=('side',),
          anchor='middle of ground line',
          contacts=dict(tyres=((- .71,0),(.71,0)),saddle=(-.16,.79),
                        hands=((.41,1.0),)*2,pegs=((-.1,.34),)*2),
          animatable=dict(wheel_angle='radians',lights_on=(False,True),stand=(False,True)))


def bolt(c,x,y,r=1):
    O(c,x,y,r,r,chrome(y-r,2*r),ink,.4)
    O(c,x,y,r*.36,r*.36,rim)


def wheel(c,x,a):
    with _save(c):
        c.translate(x,-32)
        O(c,0,0,31.6,31.6,G(-32,32,'535064','383747','262536'),ink,.8)
        O(c,0,0,28,28,'383849','242333',.6)
        O(c,0,0,24,24,chrome(-24,48),ink,.8)
        O(c,0,0,22,22,'353547',ink,.6)
        c.rotate(a)
        for i in range(48):
            L(c,[(0,-31.5),(-1.2,-29.7)],ink,.74)
            c.rotate(tau/48)
        for i in range(6):
            P(c,[(0,-3),(-6,-22),(-2,-22),(3,-4)],'9797a7',rim,.7)
            L(c,[(-5,-22),(-2,-12)],'e3e1df',.65)
            c.rotate(pi/3)
        O(c,0,0,15,15,chrome(-15,30),ink,.7)
        O(c,0,0,10,10,rim,ink,.6)
        for i in range(20):
            O(c,0,-12.7,.8,.8,ink)
            c.rotate(tau/20)
        for i in range(5):
            bolt(c,0,-7)
            c.rotate(tau/5)


def drive(c,angle):
    for x,y,r,a in ((-71,-32,11,angle),(-18,-37,5.5,2*angle)):
        with _save(c):
            c.translate(x,y)
            c.rotate(a)
            O(c,0,0,r,r,'a3a1aa',ink,.8)
            O(c,0,0,r*.77,r*.77,rim,ink,.5)
            for i in range(6):
                O(c,r*.57,0,r*.15,r*.15,'30303f')
                c.rotate(tau/6)
            bolt(c,0,0,r*.31)
    chain=[(-71,-43),(-18,-42.5),(-10.6,-42.5,-10.6,-31.5,-17,-31.5),
           (-69,-21.2),(-86,-18.4,-87,-43,-71,-43)]
    L(c,chain,ink,2.4)
    L(c,chain,'9b8c77',1.42)
    with _save(c):
        c.set_dash([.25,2.05],angle*11)
        L(c,chain,'f7d190',.88)


def kickstand(c,down):
    with _save(c):
        c.translate(-16,-20)
        if not down:
            c.rotate(.91)
        tube(c,[(0,0),(-10,18)],2.2,'89899a',ink)
        B(c,-14,17,9,2.6,.8,rim,ink,.7)
        bolt(c,0,0,2.2)


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    s=state or {}
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        for u in (-71,71):
            wheel(c,u,s.get('wheel_angle',0))
        tube(c,[(-91,-64),(-71,-72),(-22,-68),(38,-82),(22,-21),(-11,-21),
                (-30,-67)],5,rim,ink)
        tube(c,[(-71,-32),(-13,-39)],6,'7d7c8f',ink)
        tube(c,[(-70,-33),(-45,-72)],3,'bdbdca',ink)
        for i in range(9):
            u=-61+i*1.6
            tube(c,[(u-3,-44-i*2.5),(u+3,-41-i*2.5)],1.35,'fbab37','95542b')
        bolt(c,-71,-32,3)
        P(c,[(-99,-59),(-94,-67),(-72,-71),(-56,-70),(-60,-66),(-88,-62),
             (-96,-54)],rim,ink,.85)
        B(c,-99,-71,13,6,2,'e44a37',ink,.8)
        B(c,-98,-70,8,2,1,'ff9d72')
        P(c,[(-89,-71),(-77,-80),(-31,-78),(-19,-67),(-48,-65),(-74,-69)],
          G(-80,-65,'fc6550',red),edge,.85)
        P(c,[(-50,-67),(-6,-69),(-11,-42),(-27,-41)],G(-69,-41,'777483',ink),ink,1)
        for i in range(3):
            L(c,[(-39+i*4,-62),(-35+i*4,-56)],ink,1.7)
        bolt(c,-22,-50)
        # Cooling fins, head, oil sump and clutch housing
        with _save(c):
            c.translate(8,-45)
            c.rotate(.23)
            B(c,-12,-25,25,33,3,rim,ink)
            for i in range(8):
                B(c,-14,-19+i*2.8,29,1.6,.6,chrome(-19+i*2.8,2),ink,.35)
            B(c,-13,-26,27,7,2,chrome(-26,7),ink,.7)
            B(c,-3,-20,5,22,1,rim,ink,.4)
            bolt(c,-9,-22)
            bolt(c,9,-22)
        B(c,-17,-45,37,24,6,chrome(-45,24),ink)
        O(c,0,-34,13,13,chrome(-47,26),ink,.8)
        O(c,0,-34,9,9,rim,ink,.6)
        O(c,0,-34,6,6,chrome(-40,12),ink,.6)
        for u,y in ((-8,-41),(8,-41),(-7,-26),(7,-26)):
            bolt(c,u,y)
        drive(c,s.get('wheel_angle',0))
        kickstand(c,s.get('stand',False))
        tube(c,[(22,-54),(36,-51,35,-18,19,-16),(2,-14,-26,-14,-46,-15)],4.4,'bdbdca',ink)
        P(c,[(-33,-17),(-38,-11),(-87,-11),(-94,-15),(-91,-21),(-49,-20)],
          G(-21,-11,'818290','343343'),ink,1)
        P(c,[(-41,-17),(-48,-14),(-86,-14),(-88,-19)],chrome(-19,5),ink,.6)
        bolt(c,-81,-16)
        bolt(c,-51,-16)
        B(c,-94,-20,4,8,1,rim,ink,.7)
        tube(c,[(-16,-37),(-10,-34)],2,'bdbdca',ink)
        B(c,-15,-36,10,4,1,ink)
        for u in range(-14,-5,2):
            B(c,u,-35.6,.8,3,.2,'858699')
        O(c,-10,-34,2.65,2.65,chrome(-37,6),ink,.5)
        O(c,-10,-34,1.8,1.8,rim,ink,.45)
        bolt(c,-10,-34,.9)
        # Seat and enamel tank
        P(c,[(-80,-76),(-79,-86,-60,-86,-44,-82),(-28,-78,-15,-79,-4,-80),
             (1,-77),(-6,-71),(-32,-71),(-65,-76)],
          G(-85,-71,'885646','513640','382c39'),ink,.9)
        L(c,[(-76,-80),(-59,-85,-35,-74,-9,-76)],'df9c73',.65)
        for u in range(-69,-43,5):
            L(c,[(u,-83+(u+69)*.1),(u-2,-79+(u+69)*.1)],'56333a',.65)
        B(c,12,-94,10,4,1,'bdbdca',ink,.6)
        P(c,[(-8,-79),(0,-95,24,-96,36,-86),(40,-80,32,-69,19,-66),
             (4,-63,-7,-68,-8,-79)],G(-93,-65,'ff7861','e34136','982739'),edge,1)
        L(c,[(-1,-83),(8,-92,24,-91,30,-87)],'ffb58b',1.4)
        P(c,[(-6,-77),(19,-78),(33,-82),(20,-74),(0,-72)],'ffe5b2')
        O(c,16,-76,4,4,'f3c478',edge,.7)
        O(c,16,-76,2,2,edge)
        # Fork, mudguard and front brake
        P(c,[(39,-50),(51,-73,83,-76,98,-54),(79,-65,57,-64,44,-48)],
          G(-69,-49,'ff7455',red),edge,.8)
        L(c,[(47,-58),(60,-69,75,-69,88,-62)],'ffab7d',1)
        tube(c,[(39,-91),(71,-32)],5.5,'bdbdca',ink)
        tube(c,[(56,-59),(71,-32)],7,rim,ink)
        L(c,[(55,-57),(67,-36)],'aaa9b6',1)
        bolt(c,71,-32,3)
        B(c,53,-39,9,13,2,'b36537',ink,.8)
        bolt(c,57,-35)
        tube(c,[(38,-80),(52,-82)],3,rim,ink)
        O(c,54,-83,10,10,chrome(-93,20),ink,.85)
        O(c,60,-83,5,10,'fff2b7' if s.get('lights_on') else 'c5dbe1',ink,.85)
        O(c,61,-85,2,6,'fffef1')
        B(c,44,-76,12,6,3,'ff9c32',ink,.7)
        B(c,49,-75,5,2,1,'fff2a6')
        L(c,[(40,-100),(58,-98,38,-78,53,-60)],ink,.9)
        tube(c,[(38,-88),(34,-97),(41,-100)],2.6,'bdbdca',ink)
        L(c,[(40,-100),(44,-113),(52,-116)],ink,1.5)
        O(c,54,-116,7,4.5,chrome(-121,10),ink,.8)
        O(c,54,-116,5.8,3.2,'7894a8')
        B(c,34,-102,11,5,2,ink)
        O(c,41,-100,2.6,2.6,rim,ink,.6)
        bolt(c,41,-100)


def rider_pose(state=None):
    """Metres forward/up from ground centre. Hands and sole targets are near, far."""
    points = meta['contacts']
    x, y = points['saddle']
    return dict(hip=(x - .10, y + .05), hands=points['hands'],
                feet=tuple((u, v + .0265) for u, v in points['pegs']))
