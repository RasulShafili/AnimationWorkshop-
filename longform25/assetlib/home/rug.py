"""Woven medallion rug. Ground anchor is the centre of the near binding."""
import cairo
from ..core import _save, _box, _line, _shape, _grad

meta=dict(name="rug",size_m=(2.4,.012),depth_m=1.6,views=("side","3/4"),
          contacts={"near":(0,.012),"far":(0.,.012)},animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        offset=(state or {}).get("view")=="3/4"
        def pt(a,b):
            if offset:
                # Same depth vector as the 94 cm sofa.
                return (a-34*b/94,-1.2-11*b/94)
            return (a*(1-.18*b/160),-1.2-b*.405)
        def poly(points,*style):
            _shape(c,[pt(*p) for p in points],*style)
        def diamond(a,b,u,v,col):
            poly([(a-u,b),(a,b-v),(a+u,b),(a,b+v)],col)
        _box(c,-116,-1.5,232,1.5,.4,"853d44","713843",.28)
        for d in (-1,1):
            for j in range(2,160,6 if offset else 3):
                _line(c,[pt(d*115,j),pt(d*120,j+.6)],"ad7658",.85 if offset else 1.7)
                _line(c,[pt(d*115,j),pt(d*120,j+.6)],"ffe5ad",.55 if offset else 1.2)
        for i,col in ((0,_grad(-66,0,"b74e48","df7255")),(3,"ffd99a"),(5,"345966"),
                      (19,"ffe7b5"),(22,"b74943"),(25,"ee8860")):
            a=116-i
            poly([(-a,i),(a,i),(a,160-i),(-a,160-i)],col,"883e40",.32)
        for d in (-1,1):
            for j in range(-6,7):
                diamond(15*j,80+d*68,6,3.8,"f6bd71" if j%2 else "97cbb3")
            for j in range(-4,5):
                diamond(104*d,80+j*15,5,4.5,"ffcc88" if j%2 else "8ecabc")
            for k in (-1,1):
                diamond(69*d,80+30*k,16,16,"b34943")
                diamond(69*d,80+30*k,10,10,"ffe19a")
                diamond(69*d,80+30*k,5,5,"387580")
        for r,col in ((1,"ac4441"),(.91,"ffe5a7"),(.8,"387580"),(.61,"274f60"),(.47,"f4bf6e"),(.32,"e16850"),(.14,"ffecbd")):
            diamond(0,80,85*r,54*r,col)
