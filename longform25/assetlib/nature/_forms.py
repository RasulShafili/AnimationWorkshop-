"""Local drawing space in centimetres, with the baseline at zero."""
from contextlib import contextmanager
import cairo
from ..core import _save, _shape, _grad, _path, _line

@contextmanager
def frame(c,x,y,ppm,facing):
    with _save(c):
        c.translate(x,y)
        c.scale(facing*ppm/100,ppm/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        yield

def leaf(c,x,y,dx,dy,w,light,dark):
    # Normal to the midrib
    k=w/(dx*dx+dy*dy)**.5
    def p(t,s):
        return x+t*dx-s*dy*k,y+t*dy+s*dx*k
    _shape(c,[(x,y),(*p(.18,1),*p(.72,.68),*p(1,0)),
              (*p(.66,-.73),*p(.23,-1),x,y)],light,dark,w*.07)
    _shape(c,[(x,y),(*p(.18,1),*p(.72,.68),*p(1,0)),p(.39,.12)],dark)

def crown(c,x,y,w,h,palette):
    """Layered sprays, bounded by x +/- w/2 and y-h .. y."""
    with _save(c):
        c.translate(x,y)
        c.scale(w/100,h/80)
        hi,light,mid,low,edge=palette
        rim=[(-38,-10),(-52,-13,-54,-36,-41,-41),
             (-42,-52,-35,-60,-25,-59),(-20,-78,4,-88,17,-72),
             (31,-75,40,-61,38,-50),(50,-47,54,-29,46,-22),
             (47,-11,35,-4,25,-6),(18,2,5,2,-2,-2),
             (-12,2,-20,0,-24,-4),(-30,-3,-36,-5,-38,-10)]
        _shape(c,rim,_grad(-78,0,light,mid),edge,.57)
        with _save(c):
            _path(c,rim)
            c.clip()
            _shape(c,[(-52,-32),(-49,-22,-40,-18,-33,-21),
                (-29,-12,-18,-11,-12,-15),(-4,-9,7,-12,10,-20),
                (22,-17,30,-25,30,-33),(39,-33,44,-43,39,-54),
                (54,-54),(55,4),(-55,4)],low)
            _shape(c,[(-42,-39),(-39,-53,-31,-57,-23,-56),
                (-17,-75,4,-85,17,-70),(25,-73,32,-67,33,-61),
                (25,-66,17,-63,14,-59),(2,-65,-12,-58,-15,-50),
                (-26,-53,-36,-47,-42,-39)],hi)
        for a,b,d,col in [(-27,-39,1,hi),(2,-48,-1,hi),(17,-28,1,light),
                           (-18,-23,-1,light),(33,-19,-1,mid)]:
            leaf(c,a,b,6*d,-5,2.2,col,col)
            leaf(c,a-d,b,-3*d,-4,1.6,col,col)
        _line(c,[(-9,-33),(-6,-38,-1,-40,4,-38),(6,-41,10,-42,13,-41)],low,.68)

green=('c4e77b','a4d75e','69b953','469557','397e49')
deep=('9bd86c','74c863','43a361','36835a','307550')
