"""Paired hinged leaves. The opening angle runs from zero to 90 degrees."""
from cairo import Matrix
from math import cos, sin, pi
from ..core import _save, _box, _grad, _line, _oval, _shape
from ._bedroom import end_panel, space, oak, screw, pull, edge, leg

meta=dict(views=("front","side"),name="wardrobe",size_m=(1.24,2.04),depth_m=.6,leaf_width_m=.62,
          contacts={"handles":((-.06,1.06),(.06,1.06)),"rail":(0,1.65),
                    "hinges":((-.62,1.06),(.62,1.06)),"shelf":(0,1.74)},
          animatable={"open":(0,1)})

def _inside(c):
    _box(c,-57,-197,114,184,0,_grad(-197,-13,"693735","a45337","d3884d"),edge,.45)
    for y in (-174,-43):
        _box(c,-57,y,114,6,0,"5e323950")
        oak(c,-57,y,114,2.7,.3)
    for x in (-49,-12,25):
        _box(c,x,-192,29,18,1,"a5c2b9","526e73",.4)
        _box(c,x-.6,-193,30.2,4,.65,"cfe4cd","688887",.38)
        _box(c,x+9,-185,11,3,1.5,"516269","e3ead4",.5)
    _box(c,-57,-166,114,2,1,_grad(-166,-164,"fff0d3","918184"),"73565a",.3)
    for x,light,mid,dark in [(-28,"ffaf7c","e36f53","a33b40"),(-7,"ffdf8c","f4ac4c","ae5a36"),
                             (14,"c8a4da","926cb6","67447e"),(31,"87cec3","469b9a","326773")]:
        with _save(c):
            c.translate(x,-165)
            _line(c,[(-3,1),(-4,-4,4,-4,3,1),(3,3,0,3,0,6),(0,9)],"efd3a4",.95)
            _shape(c,[(-5,8),(0,6),(6,8),(17,14),(-17,14)],"f7c17d",edge,.5)
            _shape(c,[(-6,8),(-5,15,5,15,6,8),(18,13),(22,36),(15,38),(14,32),(15,70),
                      (5,73,-7,70,-15,71),(-14,32),(-16,38),(-23,35),(-18,14)],
                   _grad(8,70,light,mid),dark,.5)
            _shape(c,[(-14,32),(-11,24),(-9,62,-4,62,2,70),(-15,70)],dark+"69")
            _line(c,[(-8,9),(-6,18,6,18,8,9)],dark+"a5",.8)
            _line(c,[(-14,67),(1,66,6,69,14,66)],light,.6)
    for x in (-50,3):
        for i,col in enumerate(("b3d7cf","fbcc8a","d88674")):
            y=-50-i*7
            _box(c,x,y,46,7,3,_grad(y,y+7,col,"fffaf44a"),"754c42",.37)
            _line(c,[(x+4,y+5),(x+40,y+5)],"81464155",.6)
        oak(c,x,-36,46,21)
        pull(c,x+23,-28)

def _leaf(c,f,s,side=False):
    # f projects the 62 cm face, s the depth of the door and pull.
    w,t=62*f,2.8*s
    drop=6*f*s if not side else 0
    if t>.01:
        x=-t if side else w
        _box(c,x,-198+drop,t,184,.15,_grad(-198,-14,"cf8046","99422d"),edge,.36)
        _line(c,[(x+t*.28,-197+drop),(x+t*.28,-15+drop)],"ffbf79",.38)
        if not side and drop>.01:
            # Recessed inner lip just beyond the bevel on the free edge.
            lip=min(1.5*drop, max(0,62-w-t))
            _shape(c,[(w+t,-198+drop),(w+t+lip,-198+drop*.5),
                      (w+t+lip,-14+drop*.5),(w+t,-14+drop)],
                   _grad(-198,-14,"ae603c","e19353"),edge,.3)
    if w>.05:
        with _save(c):
            c.scale(f,1)
            if drop:
                c.transform(Matrix(1,drop/62,0,1,0,0))
            oak(c,0,-198,62,184)
            for y,h in ((-191,112),(-72,51)):
                _box(c,6,y,50,h,1,"bf7345","ad603e",.48)
                _box(c,7.4,y+2,47.2,h-3,1,_grad(y,y+h,"e9a363","ffd396"),"f9c888",.5)
                _line(c,[(6,y+h),(56,y+h)],"ffe4a6",.7)
    x=56*f
    y=-106+drop*56/62
    offset=(4 if side else -4)*s
    for k in (-9.5,9.5):
        _oval(c,x,y+k,1.16*f+.35,1.4,"efb65a","895039",.29)
        if s>.01:
            _box(c,min(x,x+offset),y+k-.81,4*s,1.62,.28,"d89140","905133",.25)
    _box(c,x+offset-.84,y-10.5,1.68,21,.66,
         _grad(y-10.5,y+10.5,"fff3b1","f7be52","ba712e"),"935135",.3)
    _line(c,[(x+offset-.34,y-9.5),(x+offset-.34,y+9.5)],"ffeb9b",.32)
    for y in (-181,-106,-31):
        _box(c,-1.3,y-4,2.5,8,.6,_grad(y-4,y+4,"fee3a4","c18a56"),"844d3a",.4)
        screw(c,0,y-2)
        screw(c,0,y+2)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    a=min(1,max(0,(state or {}).get("open",0)))*pi/2
    with space(c,x,ground_y,px_per_m,facing):
        if (state or {}).get("view")=="side":
            for d in (-1,1):
                leg(c,22*d,11,2*d)
            end_panel(c,-28,-200,57,191)
            oak(c,-30,-204,60,5)
            oak(c,-29,-13,58,5)
            c.translate(29,0)
            _box(c,-3,-198,3,184,.3,"a85b39",edge,.35)
            _leaf(c,sin(a),cos(a),True)
            return
        for d in (-1,1):
            leg(c,52*d,11,1.5*d)
        _box(c,-62,-200,124,191,1,"af5e3b",edge,.6)
        _inside(c)
        oak(c,-62,-204,124,5)
        oak(c,-61,-13,122,5)
        for d in (-1,1):
            with _save(c):
                c.scale(d,1)
                c.translate(-62,0)
                _leaf(c,cos(a),sin(a))
