"""Three indoor cultivars, each anchored at the saucer."""
from math import pi, hypot, atan2
from ..core import _save, _box, _grad, _line, _shape, _oval, _path
from ._bedroom import space

meta=dict(name="potted_plant",size_m=(.68,1.24),sizes_m={"rubber":(.68,1.24),
          "snake":(.42,.89),"daisy":(.46,.62)},contacts={"soil":(0,.32)},
          animatable={"kind":("rubber","snake","daisy")})

def _leaf(c,x,y,u,v,w,bend,light=False,sword=False):
    with _save(c):
        c.translate(x,y)
        c.rotate(atan2(u-x,y-v))
        l=hypot(u-x,v-y)
        hi,mid,lo,edge=(("cde87b","83b94f","56904b","427442") if light else
                        ("8ed382","419b69","2e795f","24624e"))
        p=[(0,0),(bend-w,-l*.14,bend-w,-l*.78,0,-l),
           (bend+w,-l*.72,bend+w,-l*.17,0,0)]
        _shape(c,p,_grad(-l,0,hi,mid),edge,.33)
        _shape(c,[(0,0),(bend,-l*.2,bend,-l*.68,0,-l),
                   (bend+w,-l*.72,bend+w,-l*.17,0,0)],lo+"ba")
        if sword:
            _path(c,p)
            c.clip()
            for i in range(2,int(l/4)):
                a=-i*4
                _shape(c,[(-14,a-2),(0,a+2),(14,a-3),(14,a),(0,a+3),(-14,a)],"d6ee8b65")
            _line(c,p,"f6dc70",1.33)
        else:
            _line(c,[(0,0),(bend,-l*.2,bend,-l*.68,0,-l*.91)],"e7f6ad99",.4)

def _flowers(c):
    for x,y in ((-15,-48),(12,-51),(-4,-55),(1,-43)):
        _line(c,[(0,-31.8),(x*.7,-37,x,-42,x,y)],"427d46",.77)
    for i,(x,y) in enumerate(((-19,-46),(21,-45),(-22,-35),(21,-34),(-7,-46),(9,-42))):
        _leaf(c,x*.2,-31,x,y,6,3 if x<0 else -3,i%2)
    for x,y in ((-15,-48),(12,-51),(-4,-55),(1,-43)):
        with _save(c):
            c.translate(x,y)
            for i in range(10):
                c.rotate(pi/5)
                _oval(c,0,-3.8,1.57,3.1,_grad(-7,-1,"fffef0","ffcdaa"),"d99272",.21)
            _oval(c,0,0,2.86,2.86,_grad(-3,3,"ffde58","ed8f29"),"c97832",.31)
            _oval(c,-.7,-1,.98,.62,"fff09a")

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    kind=(state or {}).get("kind","rubber")
    with space(c,x,ground_y,px_per_m,facing):
        _box(c,-15,-3.2,30,3.05,1.25,"b4543d","923f36",.33)
        _shape(c,[(-17,-30),(17,-30),(12.5,-2),(-12.5,-2)],
               _grad(-30,-2,"da643e","ffae69","e07845"),"a44838",.4)
        _shape(c,[(7,-29),(16.8,-29),(12.4,-2.2),(5,-2.2)],"b0413566")
        _shape(c,[(-16,-26),(16,-26),(15,-21),(-15.5,-23)],"9a3d3355")
        for i in (0,2):
            _line(c,[(-14,-13+i),(0,-11+i,10,-12+i,14,-13+i)],"ffdb98",.77)
        _box(c,-16,-4,32,2.4,.79,"ed8553","9b4036",.34)
        _box(c,-18,-32,36,6.8,1.1,_grad(-32,-25,"ffbd78","eb7c47"),"a44937",.37)
        _oval(c,0,-32,17.8,2.3,"ffc27b","a54a39",.35)
        _oval(c,0,-32,15.9,1.65,"713e36")
        if kind=="snake":
            for i,(x,y,b) in enumerate(((-19,-73,4),(10,-89,-6),(18,-67,-4),(-7,-84,2),
                                         (-21,-55,5),(21,-51,-4),(-3,-65,6))):
                _leaf(c,x*.43,-31.6,x,y,6,b,i%3==1,True)
        elif kind=="daisy":
            _flowers(c)
        else:
            _line(c,[(0,-32),(-6,-61,8,-74,-2,-109)],"705137",2.35)
            _line(c,[(-.55,-32),(-6.55,-61,7.45,-74,-2.55,-109)],"b48049",.85)
            for i,(x,y,u,v,b) in enumerate(((-2,-108,8,-124,-4),(0,-94,-28,-112,6),
                  (1,-90,31,-103,-6),(1,-78,-34,-84,7),(1,-73,33,-77,-6),
                  (-1,-62,-31,-53,6),(-1,-56,30,-47,-8),(-1,-48,-19,-39,3))):
                a=x+u*.21
                _line(c,[(x,y),(a,y-5)],"587449",1.27)
                _leaf(c,a,y-5,u,v,9 if i else 7,b,i in (0,2,5,7))
