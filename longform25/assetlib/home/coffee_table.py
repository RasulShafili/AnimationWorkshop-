"""Low walnut table. Offset rear rail for a clear view of all four feet."""
import cairo
from ..core import _save, _box, _line, _shape, _oval, _grad

meta=dict(name="coffee_table",size_m=(1.2,.42),depth_m=.6,views=("side",),
          contacts={"top":(0,.42),"shelf":(0,.14)},animatable={})

def _slab(c,x,y,w,h,dx,dy):
    _shape(c,[(x,y),(x-dx,y-dy),(x+w-dx,y-dy),(x+w,y)],
           _grad(y-dy,y,"df9057","ffca82"),"975032",.42)
    _line(c,[(x+1,y-.45),(x+w-1,y-.45)],"ffe5ad",.6)
    _shape(c,[(x,y),(x-dx,y-dy),(x-dx,y-dy+h),(x,y+h)],"a65538","803f31",.45)
    _box(c,x,y,w,h,.45,_grad(y,y+h,"d98146","b95e37"),"863f30",.45)
    _line(c,[(x+.6,y+.55),(x+w-.6,y+.55)],"ffc987",.42)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        def pair(dx,dy):
            for a in (-51,51):
                with _save(c):
                    c.translate(a+dx,dy)
                    b=2 if a>0 else -2
                    _shape(c,[(-3,-39),(3,-39),(b+1.9,0),(b-1.9,0)],
                           _grad(-39,0,"824335","cf7842"),"773c2f",.45)
                    _shape(c,[(-3,-39),(-.8,-39),(b-.5,-.2),(b-1.8,-.2)],"864332")
                    _line(c,[(b-1.8,-1),(b+1.8,-1)],"643a33",1.4)
                    for y in (-33,-14):
                        _oval(c,b*(39+y)/39,y,.57,.57,"ffe4a0","834430",.28)
        pair(-13,-10)
        _box(c,-53,-39,106,8,.5,_grad(-39,-31,"6e3630","ac5435"),"773c2f",.45)
        _slab(c,-50,-14,100,2.4,13,10)
        pair(0,0)
        _slab(c,-60,-42,120,4,16,12)
