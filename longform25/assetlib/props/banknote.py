"""Fictional ten-unit note."""
from math import sin, cos, tau
from ..core import _box, _oval, _grad, _shape, _line
from ._tools import asset, frame, label

meta=asset("banknote",150,68,(-54,22))

def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    with frame(c,x,ground_y,px_per_m,facing,68):
        ink="286957"
        _box(c,-74.5,.5,149,67,1,_grad(0,68,"eff6cc","abdcb5"),"528f74",1)
        _box(c,-70,5,140,58,2,"78b995",ink,.75)
        _box(c,-68,7,136,54,2,"dbedbf",ink,.45)
        for side in (-1,1):
            u=side*54
            for i in range(7):
                _line(c,[(side*65,25+3*i),(side*43,16+3*i,side*34,42+3*i,side*17,26+3*i)],"91c8a0",.7)
            for v in (15,53):
                label(c,facing,"10",u,v-5,16,10,ink)
            _oval(c,u,34,8,8,"6cab83",ink,.65)
            _shape(c,[(u+cos(i*tau/10-tau/4)*r,34+sin(i*tau/10-tau/4)*r)
                      for i,r in enumerate([6,2.8]*5)],"fdf4b1")
        _oval(c,0,34,28,31,"acd9af",ink,.8)
        _oval(c,0,34,25,28,_grad(6,62,"539e78",ink),"f1f7cb",1)
        label(c,facing,"10",0,22,34,24,"fff7c9")
        for v in (15,53):
            _line(c,[(-10,v),(10,v)],"a5dfb4",1)
            _oval(c,0,v,2,2,"fff7c9")
