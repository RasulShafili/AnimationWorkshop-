"""Interior door with a transparent opening. Left hinge when facing right."""
from math import cos, sin, pi
from ..core import _save, _box, _grad, _line, _oval
from ._bedroom import space, screw

meta=dict(name="door",size_m=(1.04,2.14),depth_m=.14,
          contacts={"handle":(.37,.99),"hinge":(-.44,.99),"threshold":(0,0)},
          animatable={"open":(0,1)})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    a=min(1,max(0,(state or {}).get("open",0)))*pi/2
    with space(c,x,ground_y,px_per_m,facing):
        for d in (-1,1):
            with _save(c):
                c.scale(d,1)
                _box(c,44,-208,8,207.8,.3,_grad(-208,0,"fff6d8","e6c4a3"),"a27765",.47)
                for i in (46,50):
                    _line(c,[(i,-207),(i,-1)],"c49578",.5)
                    _line(c,[(i+.55,-207),(i+.55,-1)],"fff8dc",.48)
        _box(c,-52,-214,104,8,.5,"fff0cb","a27765",.48)
        _box(c,-51,-209,102,2.5,.2,"dbaf8c")
        _box(c,44,-103,1.7,10,.3,"a68162","775645",.28)
        _box(c,44,-100,1.3,3,0,"714c45")
        c.translate(-44,0)
        w=87.8*cos(a)
        t=4*sin(a)
        _box(c,0,-205.8,w+t,205,.2,"497579","385864",.48)
        if w>.05:
            with _save(c):
                c.scale(cos(a),1)
                _box(c,0,-205.8,87.8,205,.3,_grad(-205,0,"acdcd1","77b1ae"),"477678",.48)
                for i in (10,47):
                    for y,h in ((-195,83),(-85,71)):
                        _box(c,i,y,31,h,.8,"568888","48787c",.45)
                        _box(c,i+.6,y+1.8,30,h-2,.4,"c2e4cc")
                        _box(c,i+2.7,y+3,25.6,h-6,.6,_grad(y,y+h,"71aaa8","99c9be"),"578888",.48)
                        _line(c,[(i+3,y+h-3),(i+3,y+3),(i+28,y+3)],"def5d8",.59)
        for y in (-182,-102,-22):
            _box(c,-1.2,y-5,2.4,10,.55,_grad(y-5,y+5,"ffe9a6","b07c4c"),"845637",.35)
            for k in (-3,0,3):
                _line(c,[(-1,y+k),(1,y+k)],"805942",.34)
        if t>.25:
            _box(c,w+.15*t,-104,.7*t,13,.18,"f3c777","865741",.25)
            _box(c,w+.2*t,-100,.6*t,2.8,.15,"926545")
            for y in (-102,-93):
                screw(c,w+t*.5,y)
        # Rosettes and levers on both faces project away from the slab.
        f,s=cos(a),sin(a)
        for side in (1,-1):
            u=81*f+(t if side==1 else 0)
            if side==1:
                if u+7.1*s<=w+t:
                    continue
                c.save()
                c.rectangle(w+t,-105,10,18)
                c.clip()
            if side==-1 and f>.01:
                with _save(c):
                    c.scale(f,1)
                    _box(c,78.4,-103,5.2,14,2,_grad(-103,-89,"ffe695","c48339"),"855033",.38)
                    _oval(c,81,-93,1,1.2,"85543c")
                    _oval(c,81,-99,2.2,2.2,"bd7737","95542b",.3)
            if s>.01:
                _box(c,u+min(0,side*s),-103,s,14,.25,"dca04b","855033",.28)
                _box(c,u+min(0,side*6*s),-100.4,6*s,2.8,.35,
                     _grad(-100.4,-97.6,"fff6bc","e9aa43","ad662d"),"905233",.32)
            tip=u+side*6*s
            if side==-1:
                _box(c,tip-12*f-1,-100.3,12*f+2,2.6,1,
                     _grad(-100.3,-97.7,"fff6bc","efb449","ad662d"),"905233",.36)
            else:
                _oval(c,tip,-99,1.1*s,1.32,"f6c563","905233",.3)
                c.restore()
