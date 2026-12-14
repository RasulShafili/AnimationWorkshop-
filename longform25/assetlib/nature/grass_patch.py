from ..core import _save,_shape,_grad
from ._forms import frame

meta=dict(name='grass_patch',size_m=(1.24,.27),contacts={'roots':(0,0)},animatable={},views=('side',))

def tuft(c,x,y,w,h,d,light,dark):
    with _save(c):
        c.translate(x,y)
        c.scale(d*w/40,h/28)
        _shape(c,[(-12,-.12),(-13,-7,-16,-10,-20,-12),(-15,-12,-10,-8,-8,-6),
              (-10,-15,-14,-20,-18,-22),(-10,-21,-5,-14,-3,-10),
              (-4,-17,-2,-24,2,-28),(0,-19,2,-17,3,-10),
              (5,-16,11,-21,16,-22),(10,-16,8,-11,8,-6),
              (12,-10,16,-11,20,-11),(14,-8,13,-5,11,-.12)],
              _grad(-25,0,light,dark),dark,.24)
        _shape(c,[(-7,-.3),(-12,-8),(-4,-3),(-4,-10),(1,-4),(8,-12),(5,-4),(11,-7),(8,-.3)],dark)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        for a,w,h,d in [(-42,40,17,1),(-23,36,27,-1),(4,39,20,1),(33,40,24,-1),(47,30,12,1)]:
            tuft(c,a,0,w,h,d,'9ccc57','488d49')
        for a,w,h,d in [(-39,28,10,-1),(-14,31,15,1),(16,35,13,-1),(38,26,10,1)]:
            tuft(c,a,0,w,h,d,'d6e774','80b847')
