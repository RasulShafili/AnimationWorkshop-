"""School fittings in cm, origin on the near floor, y down."""
from contextlib import contextmanager
import cairo
from ..core import _save, _grad, _line, _box, _oval, _shape

@contextmanager
def frame(c,x,y,ppm,d):
    with _save(c):
        c.translate(x,y)
        c.scale(d*ppm/100,ppm/100)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        yield

def bolt(c,x,y,r=.8):
    _oval(c,x,y,r,r,_grad(y-r,y+r,'fff9ec','acadb5'),'606575',r*.32)
    _line(c,[(x-r*.42,y+r*.2),(x+r*.42,y-r*.2)],'77798a',r*.28)

def tube(c,pts,w=3,far=False):
    for k,col in zip((1,.83,.54,.19),('505969','778597','939fac','bbc6cb') if far else
                     ('505969','8996a7','b2c4ce','edf5f4')):
        _line(c,pts,col,w*k)

def leg(c,x,y,foot,base=0,w=3,far=False):
    tube(c,[(x,y),(foot,base-w*.52)],w,far)
    _box(c,foot-w*.57,base-w*.9,w*1.14,w*.86,.45,'515666','404555',.24)
    _line(c,[(foot-w*.34,base-w*.65),(foot+w*.31,base-w*.65)],'858997',.32)

def slab(c,x,y,w,h,dx,dy,palette):
    light,mid,dark,edge=palette
    _shape(c,[(x,y),(x+dx,y-dy),(x+w+dx,y-dy),(x+w+dx,y+h-dy),
              (x+w,y+h),(x,y+h)],dark,edge,.42)
    _shape(c,[(x,y),(x+dx,y-dy),(x+w+dx,y-dy),(x+w,y)],_grad(y-dy,y,light,mid),edge,.38)
    _box(c,x,y,w,h,.45,_grad(y,y+h,mid,dark),edge,.38)
    _line(c,[(x+.7,y+.45),(x+w-.7,y+.45)],light,.4)

maple=('fff1c3','efb768','cf8043','93522f')
teal=('96e5dc','43b5b6','298490','20596c')
