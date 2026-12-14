from ..core import _box, _grad, _shape, _line
from ._tools import asset, frame

meta=asset("pencil",180,8,(57,4))

def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    with frame(c,x,ground_y,px_per_m,facing,8):
        _box(c,-89.85,.35,13,7.3,1.4,_grad(0,8,"ffbeb0","f77d81","cf5166"),"a74658",.3)
        _shape(c,[(-70,.3),(74,.3),(89.8,4),(74,7.7),(-70,7.7)],"ffdaa0","ad692d",.32)
        _shape(c,[(74,5.8),(89,4),(74,7.55)],"dc9451")
        for v,col in [(.3,"ffed87"),(2,"ffbc27"),(5.8,"e9841b")]:
            end=5.8 if v==2 else v+1.8
            _shape(c,[(-70,v),(74,v),(71,v,71,end,74,end),(-70,end)],col,"c47a21",.18)
        _shape(c,[(85,2.95),(89.8,4),(85,5.05)],"42425a","39364b",.32)
        _box(c,-81,.16,11,7.68,.6,_grad(0,8,"9d98a3","fff9e8","a7a5b0","65617a"),"646176",.32)
        for u in (-80,-78.7,-72.3,-71):
            _line(c,[(u,.55),(u,7.45)],"706d82",.38)
