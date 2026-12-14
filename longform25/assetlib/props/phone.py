from ..core import _box, _oval, _grad, _shape, _line, _save, _rect
from ._tools import asset, frame, label

meta = asset("phone", 76, 154, (0, 49), screen=("on","off"))

def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    on = (state or {}).get("screen","on") in ("on", True)
    with frame(c,x,ground_y,px_per_m,facing,154):
        for u,v,h in [(-37.6,32,7),(-37.6,46,13),(-37.6,62,13),(35,48,21)]:
            _box(c,u,v,2.6,h,1,"8895ae","41465e",.65)
        _box(c,-36.5,.5,73,153,11,_grad(0,154,"dae4ee","8399b3","566481"),"383950",1)
        _box(c,-35,2,70,150,10,"242538","50536b",.7)
        with _save(c):
            _rect(c,-32.5,5,65,144,8)
            c.clip()
            _box(c,-33,4,66,146,0,_grad(5,149,*(
                ("5767ca","ff9986","ffcd86") if on else ("3b4258","1e2033"))))
            if on:
                c.scale(facing,1)
                _oval(c,12,83,12,12,"fff2bd")
                for i,col in enumerate(("ae6088","644c91","313961")):
                    v=90+12*i
                    _shape(c,[(-34,v),(4,v-23*(-1)**i,14,v+14*(-1)**i,34,v-7),
                              (34,150),(-34,150)],col)
                label(c,1,"9:41",0,31,40,14,"ffffff")
                _box(c,19,10,8,4,1,"ffffff")
                _box(c,27,11,1,2,.4,"ffffff")
                for i in range(4):
                    _box(c,10+2*i,13-i,1.3,1+i,.4,"ffffff")
                _box(c,-12,143,24,1.5,1,"ffffff")
            else:
                for i,w in [(7,19),(30,5)]:
                    _shape(c,[(i,4),(i+w,4),(i+w-72,149),(i-72,149)],"ffffff12")
        _box(c,-10,8,20,5.8,3,"212236")
        _oval(c,6.7,10.9,1.6,1.6,"485273")
        _oval(c,6.2,10.4,.55,.55,"9ddaf4")
        _box(c,-6,10,9,1.4,.7,"434459")
