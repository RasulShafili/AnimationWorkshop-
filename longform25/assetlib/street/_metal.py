"""Street fittings in centimetres. Contacts use metres, positive up."""
from contextlib import contextmanager
import cairo
from ..core import _save, _box, _line, _oval, _grad, _word

edge = '414556'
steel = ('8993a3','cdd6d8','939dab','64687c')
iron = ('52657a','74869a','47536a','343a50')

@contextmanager
def frame(c,x,y,ppm,d):
    if d not in (-1,1) or ppm <= 0:
        raise ValueError('Expected facing ±1 and positive px_per_m')
    with _save(c):
        c.translate(x,y)
        c.scale(ppm*d/100,ppm/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        yield

def tube(c,x,y,w,h,r=0,colors=steel,rim=edge,lw=.45):
    g = cairo.LinearGradient(x,0,x+w,0)
    for i,col in enumerate(colors):
        g.add_color_stop_rgb(i/(len(colors)-1),*[v/255 for v in bytes.fromhex(col)])
    _box(c,x,y,w,h,r,g,rim,lw)

def bolt(c,x,y,r=.72):
    _oval(c,x,y,r,r,_grad(y-r,y+r,'fffcdf','8d94a4'),edge,r*.33)
    _line(c,[(x-r*.4,y),(x+r*.4,y)],'63667a',r*.25)

def pole(c,h,w=9):
    tube(c,-w/2,-h,w,h-6,1)
    tube(c,-w*.78,-39,w*1.56,36,2,iron)
    tube(c,-w*.88,-40,w*1.76,3,1)
    _box(c,-w*1.5,-4,w*3,3.75,.8,_grad(-4,0,'808899','414457'),edge,.5)
    for d in (-1,1):
        tube(c,w*d*1.16-1.3,-5.5,2.6,1.6,.3)
    _box(c,-4,-32,8,22,2,'444d62',edge,.5)
    for y in (-30,-12):
        bolt(c,0,y)

def label(c,d,text,x,y,w,h,col='fffef1'):
    if text.strip():
        with _save(c):
            c.translate(x,y)
            c.scale(d,1)
            _word(c,text,-w/2,-h/2,w,h,col,3)
