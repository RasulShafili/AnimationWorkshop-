"""28 inch reflective road cone on a weighted square rubber base."""
from ..core import _save, _box, _oval, _shape, _grad, _line, _path
from ._metal import frame

meta=dict(name='Traffic cone',size_m=(.4,.71),anchor='base centre',views=('side',),
          contacts={'base':(0,0),'grip':(0,.66)},animatable={})


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        _box(c,-19.85,-3.9,39.7,3.75,.75,_grad(-4,0,'636374','383847'),'313041',.3)
        _line(c,[(-19,-3.2),(19,-3.2)],'888795',.35)
        for u in (-17,-14,14,17):
            _box(c,u-.65,-1.3,1.3,1.2,.18,'302f40')
        edge='b23e1b'
        profile=[(-16.5,-4),(-15,-5,-14.7,-6,-14.3,-8),(-3.1,-69.6),
                 (-3,-70.5,-2.8,-70.8,-2.2,-70.8),(2.2,-70.8),
                 (2.8,-70.8,3,-70.5,3.1,-69.6),(14.3,-8),(14.7,-6,15,-5,16.5,-4)]
        _shape(c,profile,_grad(-71,-4,'ff8933','ff5516','ed4713'),edge,.32)
        with _save(c):
            _path(c,profile)
            c.clip()
            _shape(c,[(1,-71),(8,-4),(18,-4),(4,-71)],'6a30362e')
            for y,h in [(-60,15),(-36,10)]:
                _box(c,-16,y,32,h,0,_grad(y,y+h,'fffef4','f4f8f6'),'cf9372',.2)
                with _save(c):
                    c.rectangle(-16,y,32,h)
                    c.clip()
                    _shape(c,[(1,-71),(8,-4),(18,-4),(4,-71)],'91b3c233')
            _shape(c,[(-2.6,-71),(-13,-4),(-9,-4),(-1.7,-71)],'ffffff42')
            _line(c,[(-2.4,-69),(-12.4,-6)],'fff8d57e',.24)
        _box(c,-16.6,-5.5,33.2,1.7,.7,_grad(-5.5,-3.8,'ff8626','db3f10'),edge,.28)
        _oval(c,0,-70.65,2.2,.28,'9e391a')
