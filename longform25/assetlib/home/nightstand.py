"""Two-drawer stand with a removable twin-bell alarm clock."""
from math import pi,cos,sin
from ..core import _save, _box, _grad, _line, _oval
from ._bedroom import end_panel, space, oak, leg, pull, edge

meta=dict(views=("front","side"),name="nightstand",size_m=(.5,.56),depth_m=.4,with_clock_m=(.5,.755),
          contacts={"top":(0,.56),"clock":(-.06,.56),"handles":((0,.41),(0,.22))},
          animatable={"clock":(True,False),"minutes":"minutes since midnight"})

def _clock(c,minutes,d):
    c.translate(-6,-56)
    c.scale(d,1)
    for a in (-1,1):
        _line(c,[(a*3.5,-4),(a*5.2,-.65)],"86504a",1.35)
        _box(c,a*5.2-1,-.8,2,.7,.3,"794343")
        _line(c,[(a*3,-13),(a*6,-17)],"96613a",.98)
    _line(c,[(-4,-16),(-4,-20.5,4,-20.5,4,-16)],"b7763f",.64)
    _line(c,[(0,-15),(0,-17)],"9c6839",.55)
    _box(c,-1.2,-17.5,2.4,1,.42,"f9c659","a76039",.25)
    for a in (-1,1):
        with _save(c):
            c.translate(a*5.4,-16.55)
            c.rotate(a*.56)
            _oval(c,0,-2,.69,.99,"ffcc68","ac613b",.2)
            _oval(c,0,0,3.4,2.33,_grad(-2,1,"ffaf79","e84c42"),"a63439",.28)
            _box(c,-3.7,.02,7.4,1.35,.64,"fa7052","a63734",.29)
    c.translate(0,-8.5)
    _oval(c,0,0,7.55,7.55,_grad(-7,7,"ff9671","ec5546","bc3541"),"923840",.32)
    _oval(c,0,0,6.42,6.42,"ffda88","a83933",.23)
    _oval(c,0,0,5.94,5.94,"fff8db","c27d49",.21)
    for i in range(12):
        a=i*pi/6
        r=4.2 if i%3==0 else 4.76
        _line(c,[(r*cos(a),r*sin(a)),(5.28*cos(a),5.28*sin(a))],"654752",.44 if i%3==0 else .28)
    for t,r,w in ((minutes/720,2.94,.6),(minutes/60,4,.42)):
        _line(c,[(0,0),(r*sin(t*2*pi),-r*cos(t*2*pi))],"503e4e",w)
    _oval(c,0,0,.65,.65,"f05e43","9c3936",.19)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    s=state or {}
    with space(c,x,ground_y,px_per_m,facing):
        if (state or {}).get("view")=="side":
            for d in (-1,1):
                leg(c,13*d,14,2*d)
            end_panel(c,-18,-54,34,43)
            oak(c,16,-52,2,40,.4)
            for y in (-41,-22):
                _box(c,18,y-1,2.5,2,.45,"f3bf6c",edge,.3)
            oak(c,-19,-13,38,3)
            oak(c,-20,-56,40,3.4)
            if s.get("clock",True):
                _clock(c,s.get("minutes",430),facing)
            return
        for d in (-1,1):
            leg(c,18*d,14,2*d)
        _box(c,-23,-54,46,44,1.1,"a85d3e",edge,.42)
        oak(c,-23.5,-13,47,3,.66)
        for y in (-51,-32):
            oak(c,-22,y,44,18,.86)
            _box(c,-20,y+2,40,14,.7,"ffffff00","c77947",.23)
            pull(c,0,y+10,11)
        oak(c,-25,-56,50,3.4,.74)
        _line(c,[(-22.7,-52),(22.7,-52)],"733f3755",.83)
        if s.get("clock",True):
            _clock(c,s.get("minutes",430),facing)
