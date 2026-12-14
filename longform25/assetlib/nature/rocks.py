from ..core import _save,_grad,_shape,_line
from ._forms import frame

meta=dict(name='rocks',size_m=(1.65,.66),contacts={'base':(0,0),'top':(-.17,.66)},animatable={},views=('side',))

def stone(c,x,w,h,d,p):
    with _save(c):
        c.translate(x,0)
        c.scale(d*w/100,h/65)
        rim,light,mid,dark,edge=p
        _shape(c,[(-50,-8),(-44,-35),(-24,-58),(-20,-62),(-1,-65),(26,-59),
            (43,-41),(50,-14),(47,-5),(35,-.4),(-37,-.4),(-48,-3)],
            _grad(-57,0,light,mid),edge,.54)
        _shape(c,[(-49.5,-8),(-43.7,-35),(-23,-43),(-28,-19),(-37,-.7),(-48,-3)],mid)
        _shape(c,[(-43.6,-35),(-24,-58),(-20,-61.6),(-1,-64.6),(26,-58.7),
            (36,-48),(11,-43),(-12,-46)],rim)
        _shape(c,[(11,-43),(36,-48),(42.7,-41),(49.7,-14),(46.7,-5),
                  (35,-.7),(-37,-.7),(-21,-9),(4,-10),(20,-26)],dark)
        _shape(c,[(11,-43),(36,-48),(20,-26)],mid)
        _line(c,[(-19,-55),(-4,-58),(7,-56)],'ffffff75',1)
        if w < 65:
            return
        _line(c,[(-12,-46),(-9,-39),(-13,-34),(-11,-27)],dark,.85)
        _line(c,[(-9,-39),(-4,-38)],dark,.65)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    warm=('ece0cf','d5c5b4','b4a398','968781','897975')
    cool=('d8d9da','bec3c7','979ca4','747886','656978')
    with frame(c,x,ground_y,px_per_m,facing):
        stone(c,-17,108,66,1,cool)
        stone(c,42,68,40,-1,warm)
        stone(c,-63,39,23,1,warm)
        stone(c,8,41,19,1,cool)
        stone(c,69,27,12,1,cool)
