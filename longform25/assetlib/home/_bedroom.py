"""Shared centimetre drawing space and oak hardware."""
from contextlib import contextmanager
import cairo
from ..core import _save, _box, _line, _oval, _grad, _shape

edge = "854635"

@contextmanager
def space(c,x,y,p,d):
    with _save(c):
        c.translate(x,y)
        c.scale(d*p/100,p/100)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        yield

def oak(c,x,y,w,h,r=1):
    _box(c,x,y,w,h,r,_grad(y,y+h,"ffcf90","e49959"),edge,.43)
    _line(c,[(x+.6,y+h-r),(x+.6,y+.6),(x+w-.7,y+.6)],"ffe3aa",.48)
    _line(c,[(x+.6,y+h-.65),(x+w-.65,y+h-.65),(x+w-.65,y+1)],"bb6542",.8)

def screw(c,x,y):
    _oval(c,x,y,.71,.71,"ebcfab","8f6252",.23)
    _line(c,[(x-.28,y+.28),(x+.28,y-.28)],"855946",.18)

def pull(c,x,y,w=13,vertical=False):
    with _save(c):
        c.translate(x,y)
        if vertical:
            c.rotate(1.570796327)
        for a in (-w/2+1,w/2-1):
            _oval(c,a,.36,1.29,1.34,"865138")
            _oval(c,a,0,1.2,1.17,"f4bd61","895039",.25)
        _box(c,-w/2,-.77,w,1.54,.55,_grad(-.77,.77,"fff3b1","f7be52","ba712e"),"935135",.27)

def leg(c,x,h,lean=0):
    _shape(c,[(x-3,-h),(x+3,-h),(x+lean+1.9,-.5),(x+lean-1.9,-.5)],
           _grad(-h,0,"894432","ce7741","f5ac61"),edge,.4)
    _shape(c,[(x-2.85,-h),(x-1.1,-h),(x+lean-.9,-1),(x+lean-1.7,-1)],"a55639")
    _box(c,x+lean-2,-1.5,4,1.4,.3,"74504a","603f40",.2)

def end_panel(c,x,y,w,h):
    _box(c,x,y,w,h,.6,_grad(y,y+h,"b8683e","e79653"),edge,.46)
    _box(c,x+4,y+4,w-8,h-8,.66,_grad(y,y+h,"c67a49","fac17c"),"a15537",.38)
    _line(c,[(x+4,y+h-4),(x+w-4,y+h-4),(x+w-4,y+4)],"ffd091",.54)
    for a in (x+2,x+w-2):
        for b in (y+2,y+h-2):
            screw(c,a,b)
