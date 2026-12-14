"""Millimetres in local drawings. Contacts are (right, up) in metres before reflection."""
from contextlib import contextmanager
import cairo
from ..core import _save, _box, _line, _grad, _oval, _shape

# Projected depth in drawing units. The front edge is the placement contact.
TOP_DEPTH = 90
TOP_FRONT = -900
TOP_BACK = TOP_FRONT - TOP_DEPTH

def _top(c,L,fill,rim):
    # Back the join so fractional scaling cannot expose the wall between strokes.
    _box(c,-L/2+2,TOP_FRONT-3,L-4,6,1,rim)
    _box(c,-L/2+2,TOP_BACK+2,L-4,TOP_DEPTH-4,6,fill,rim,4)

meta=dict(name="kitchen_counter",size_m=(2.4,2.2),depth_m=.62,
          contacts=dict(worktop=(0,.9),wall_bottom=(0,1.46),drawer=(.3,.764)),
          animatable={"length":"metres, minimum 0.45"})

@contextmanager
def _local(c,x,y,p,facing):
    with _save(c):
        c.translate(x,y)
        c.scale(facing*p/1000,p/1000)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        yield

def _steel(y,h):
    return _grad(y,y+h,"a0a5b0","fffdf2","c1cad1","858998")

def _pull(c,x,y,w,vertical=False):
    with _save(c):
        c.translate(x,y)
        if vertical:
            c.rotate(1.570796327)
        for a in (-w/2+15,w/2-15):
            _box(c,a-9,-10,18,27,4,"805338","664637",2)
        _box(c,-w/2,-9,w,18,7,_grad(-9,9,"fff1b9","e9b364","bd7942"),"795037",2.6)
        _line(c,[(-w/2+7,-4),(w/2-7,-4)],"fff3cb",2.5)

def _panel(c,x,y,w,h):
    _box(c,x,y,w,h,6,_grad(y,y+h,"abd2bc","7fb49e"),"3c7167",4)
    _line(c,[(x+5,y+h-9),(x+5,y+6),(x+w-6,y+6)],"d6efd3",4)
    _line(c,[(x+5,y+h-5),(x+w-5,y+h-5),(x+w-5,y+6)],"639683",5)
    if h>230:
        _box(c,x+48,y+49,w-96,h-92,5,"c5e6ca")
        _box(c,x+48,y+45,w-96,h-94,4,"609582","51897b",3)
        _box(c,x+56,y+59,w-107,h-112,3,_grad(y,y+h,"8cbca6","a5ceb2"),"739e8a",2)

def _base(c,L,n,drawers):
    a=-L/2
    _box(c,a+40,-134,L-80,132,2,_grad(-108,0,"375858","547d72"),"385854",4)
    _box(c,a+10,-855,L-20,746,4,"48776e","375f5a",5)
    _box(c,a+7,-127,L-14,23,3,"76a893","3e7166",4)
    w=(L-30)/n
    for i in range(n):
        x=a+17+i*w
        if drawers:
            _panel(c,x,-841,w-4,154)
            _pull(c,x+w/2,-764,148)
        y=-681 if drawers else -841
        _panel(c,x,y,w-4,-y-133)
        _pull(c,x+(24 if i%2 else w-28),y+129,153,True)
    _box(c,a+10,-850,L-20,29,0,"34564f46")
    _box(c,a+2,-898,L-4,52,8,_grad(-898,-846,"fffbed","ded4c6"),"998781",4)
    _top(c,L,_grad(TOP_BACK,TOP_FRONT,"e7dfd4","fffcf0"),"998781")
    _line(c,[(a+7,-873),(-a-7,-873)],"c2afa2",3)
    _line(c,[(a+8,-869),(-a-8,-869)],"fff8e9",4)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    L=max(450,1000*(state or {}).get("length",2.4))
    n=max(1,round(L/575))
    with _local(c,x,ground_y,px_per_m,facing):
        _base(c,L,n,True)
        a=-L/2
        _box(c,a+8,-2180,L-16,718,4,"537e71","416c61",4)
        w=(L-30)/n
        for i in range(n):
            xx=a+17+i*w
            _panel(c,xx,-2171,w-4,678)
            _pull(c,xx+(24 if i%2 else w-28),-1621,148,True)
        for y,h in ((-2198,30),(-1493,31)):
            _box(c,a+3,y,L-6,h,4,_grad(y,y+h,"c1debd","689e89"),"46776b",4)
