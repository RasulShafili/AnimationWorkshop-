from ..core import _box, _line, _grad, _shape, _oval
from ._parts import frame, bolt, slab, maple

meta=dict(name="Teacher desk",size_m=(1.6,.76),width_m=.75,
          contacts=dict(table_top=(0,.76),centre_pull=(-.195,.637),drawer_pulls=tuple((.505,y) for y in (.647,.487,.327))),
          animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        for a,y in [(-76,0),(-63,-6),(32,0),(44,-6),(65,0),(77,-6)]:
            _box(c,a,y-11,6,10.8,.7,'4e5060','393e50',.45)
            _box(c,a+.5,y-3,5,1,.3,'91919a')
        _box(c,-62,-74,138,49,1,_grad(-74,-25,'794335','b86a45'),'753f32',.6)
        _box(c,-60,-34,100,2,.6,'884831')
        for a in (-58,26):
            for y in (-52,-29):
                bolt(c,a,y)
        walnut=('f1b778','c47748','965136','6f3d30')
        slab(c,-77,-72,8,65,13,6,walnut)
        _box(c,-68,-72,100,14,1,'754335','633b32',.5)
        _shape(c,[(72,-72),(85,-78),(85,-13),(72,-7)],'884732','6c382e',.5)
        _box(c,29,-73,43,66,.7,'814731','65392e',.55)
        for a,y,w,h in [(-67,-70,95,11),(30,-71,41,15),(30,-55,41,15),(30,-39,41,28)]:
            _box(c,a,y,w,h,.85,_grad(y,y+h,'df9157','c17343'),'824126',.48)
            _line(c,[(a+1,y+1),(a+w-1,y+1)],'f8bc7c',.52)
            mid=a+w/2
            for end in (-6,6):
                _box(c,mid+end-1.5,y+4,3,4,1,'755047','643b31',.4)
            _box(c,mid-7,y+5,14,2.6,1,_grad(y+5,y+7.6,'fff9de','b49a86'),'674c45',.45)
        _oval(c,66,-64,2,2,'f1dab5','755445',.5)
        _line(c,[(66,-65),(66,-63)],'574655',.8)
        slab(c,-80,-76,148,4,17,6,maple)
        _oval(c,49,-79,4,1.2,'695647','9b6b43',.4)
