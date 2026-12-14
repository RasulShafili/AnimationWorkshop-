"""Flip around the vertical diameter. At pi the reverse is visible."""
from math import sin, cos, pi, tau
from ..core import _oval, _grad, _shape, _line, _save
from ._tools import asset, frame, label

meta = asset("coin",26,26,(0,13),side=("heads","tails"),flip_angle="radians")
meta["thickness_m"] = .002

def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    s=state or {}
    a=s.get("flip_angle",0)
    heads=(s.get("side","heads")=="heads") != (cos(a)<0)
    r=12.9*abs(cos(a))
    d=sin(a)*(1 if cos(a)>=0 else -1)
    bronze="b56825"
    with frame(c,x,ground_y,px_per_m,facing,26):
        c.translate(0,13)
        _shape(c,[(-abs(d),-12.9),(abs(d),-12.9),(abs(d),12.9),(-abs(d),12.9)],
               _grad(-13,13,"d99134","fff2a3","c27426"),bronze,.18)
        if r>.01:
            _oval(c,-d,0,r,12.9,"da9231",bronze,.18)
        for i in range(-14,15):
            v=12.8*sin(i*pi/30)
            u=-r*cos(i*pi/30)*(1 if d>0 else -1)
            _line(c,[(u-d,v),(u+d,v)],bronze,.13)
        if r<.05:
            return
        c.translate(d,0)
        c.scale(r/12.9,1)
        _oval(c,0,0,12.87,12.87,_grad(-13,13,"fff299","ffc044","ee972c"),bronze,.25)
        _oval(c,0,0,11.95,11.95,"fff6aa",bronze,.14)
        _oval(c,0,0,11.6,11.6,_grad(-11,11,"ffc651","ffe786","f6ac36"))
        for i in range(44):
            t=tau*i/44
            _oval(c,10.8*cos(t),10.8*sin(t),.23,.23,"c77c29")
        if heads:
            bust=[(-6,6.6),(-5,4,-2,5,-2,2),(-6,-1,-6,-7,0,-7),
                  (4,-7,4,-4,4,-2),(5.4,0),(4.2,.3),(4,3,3,3,1.7,2.8),
                  (1.7,5,5,4,6,6.6)]
            _shape(c,bust,_grad(-7,7,"fff8ba","ffd054"),bronze,.35)
            _line(c,[(-4.4,-1),(-1,-1,-2,-4,3.5,-4.4)],"dc9030",.4)
            _oval(c,2.6,-1.8,.36,.36,bronze)
            _line(c,[(-1,0),(-2,-2,.4,-2,-.1,-.6)],bronze,.25)
        else:
            label(c,facing,"1",0,-6,6,12,bronze)
            label(c,facing,"1",0,-6.4,6,12,"fff6af")
            for side in (-1,1):
                with _save(c):
                    c.scale(side,1)
                    _line(c,[(2,8),(7,6,8,2,7,-3)],bronze,.27)
                    for i in range(5):
                        t=.1+.18*i
                        u=7*(1-t)**3+24*t*(1-t)**2+21*t*t*(1-t)+2*t**3
                        v=-3*(1-t)**3+6*t*(1-t)**2+18*t*t*(1-t)+8*t**3
                        _shape(c,[(u,v),(u-1.65,v-2),(u-1.5,v,u,v+.4,u,v+.4)],"cc812a")
