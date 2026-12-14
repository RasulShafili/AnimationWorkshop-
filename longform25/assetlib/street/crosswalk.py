"""Paint only. Anchor at the middle of the near edge of the crossing."""
from ..core import _shape, _grad
from ._metal import frame

meta=dict(name='Crosswalk',size_m=(3.,0.),depth_m=7.,anchor='near edge centre',
          views=('side','perspective'),contacts={'near':(0,0),'far_xz':(0,7.)},
          animatable={'view':('side','perspective')})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    perspective=(state or {}).get('view','side')=='perspective'
    def project(u,z):
        if not perspective:
            return u,-.135*z
        # Ground plane in cm. Width and distance below the horizon share
        # the same depth factor. Project each boundary at its own depth.
        k=235/(235+z)
        return u*k,-255*(1-k)
    with frame(c,x,ground_y,px_per_m,facing):
        # Seven half-metre bars, six equal gaps and two 25 cm margins.
        for z in range(625,0,-100):
            pts=[project(u,v) for u,v in [(-150,z),(150,z),(150,z+50),(-150,z+50)]]
            _shape(c,pts,_grad(pts[2][1],pts[0][1],'fffdf0','eeeade'),'d4d0c8',.4)
