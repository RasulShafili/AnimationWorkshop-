"""Open oak bookcase with adjustable shelves."""
import cairo
from math import sin, cos, pi
from ..core import _save, _box, _line, _shape, _oval, _grad
from .coffee_table import _slab

meta=dict(name="bookshelf",size_m=(.96,1.86),depth_m=.32,views=("side",),
          contacts={"shelves":tuple((0,h/100) for h in (10,45,80,115,150))},animatable={})

_COLORS=("cc5250","55b6ac","efad41","765689","547ba0","f18258","8ca651","f5daa0")

def _book(c,x,w,h,i,angle=0):
    with _save(c):
        c.translate(x,w*sin(angle))
        c.rotate(angle)
        a=-w if angle else 0
        c.translate(a,-h)
        _box(c,0,0,w,h,.55,_COLORS[i%8],"603749",.32)
        _box(c,.2,.2,w-.4,h-.4,.5,_grad(0,h,"ffffff33","73304100","49224139"))
        _line(c,[(.7,1),(.7,h-1)],"fffad663",.43)
        _line(c,[(w-.5,.5),(w-.5,h-.5)],"412b463e",.6)
        for y in (2,h-3,h-2):
            _line(c,[(.25,y),(w-.25,y)],"ffe79a",.44)
        if w>4:
            _box(c,.8,4,w-1.6,5,.3,"ffeabb","854343",.2)
            _line(c,[(1.3,6),(w-1.3,6)],"b96b47",.48)
            _oval(c,w/2,h-6,.65,.85,"ffde8f")

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        _box(c,-44,-12,88,12,.5,_grad(-12,0,"703532","b46440"),"79392f",.5)
        _box(c,-44,-184,88,175,0,"995538","814331",.6)
        for d in (-1,1):
            _box(c,d*44-2,-184,4,184,.3,_grad(-184,0,"ffbb71","d27942"),"8b4333",.5)
        for row,h in enumerate((10,45,80,115,150)):
            with _save(c):
                c.translate(0,-h)
                _box(c,-42,-32,84,32,0,_grad(-32,0,"723831","bb7044"))
                for d in (-1,1):
                    for yy in (-6,-12,-18,-24):
                        _oval(c,d*41,yy,.38,.38,"703934")
                _slab(c,-42,0,84,2.8,0,.7)
                if row%2:
                    c.scale(-1,1)
                a=-40
                for j in range(9 if row!=2 else 6):
                    w=(4,5,3.5,6,4,4.5)[(j+row)%6]
                    h_book=(22,27,24,29,26)[(j+2*row)%5]
                    _book(c,a,w,h_book,row*3+j)
                    a+=w+.12
                _book(c,a+5*cos(.24)+min(24,h_book)*sin(.24),5,24,row+2,-.24)
                if row in (0,3,2):
                    for j in range(4+row%2):
                        with _save(c):
                            c.translate(39-j%2,-4.5*j)
                            c.rotate(-pi/2)
                            _book(c,0,4.5,24+j%3,5+row+j)
                else:
                    for j in range(5):
                        _book(c,15+j*5,5,21+(j*4+row)%10,row+j*3)
        _slab(c,-48,-186,96,3,1,1)
