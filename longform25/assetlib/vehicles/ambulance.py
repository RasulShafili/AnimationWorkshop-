"""Box ambulance. Rear leaves swing out together through 90 degrees."""
from math import pi, sin, cos
import cairo
from ..core import _save, _line, _shape, _grad, _oval, _box
from ._fleet import EDGE, WHITE, BLUE, RED, STEEL, metadata, shell, lamp, label, latch, draw_truck

meta = metadata('AMBULANCE',3.04,{'rear_door':(-3.69,1.03),'side_door':(.34,1.03)},
                lights_on=(False,True),rear_doors=(0.,1.))


def _star(c,x,y,k):
    with _save(c):
        c.translate(x,y)
        c.scale(k,k)
        for w,color in ((36,WHITE),(30,BLUE),(26,'2075c6')):
            with _save(c):
                for i in range(3):
                    _box(c,-w/2,-50,w,100,1,color)
                    c.rotate(pi/3)
        _line(c,[(0,-34),(0,34)],WHITE,4)
        _line(c,[(8,-24),(-14,-30,-14,-12,0,-8),(16,-4,13,6,0,10),
                 (-11,14,-8,21,2,24)],WHITE,4)
        _oval(c,8,-24,5,3,WHITE)


def _doors(c,v,t):
    a = t*pi/2
    for z,d in ((234,-1),(-6,1)):
        x0,y0 = v.point(6,-293,z)
        x1,y1 = v.point(6-sin(a),-293,z+d*cos(a))
        x2,y2 = v.point(6,-292,z)
        if abs((x1-x0)*(y2-y0)-(y1-y0)*(x2-x0))>.005:
            with _save(c):
                c.transform(cairo.Matrix(x1-x0,y1-y0,x2-x0,y2-y0,x0,y0))
                _box(c,0,0,119,181,3,_grad(0,181,*STEEL),EDGE,1.4)
                _box(c,6,6,107,168,3,'edf4f8','9daebb')
                _box(c,16,17,87,61,7,'465169',EDGE)
                _box(c,20,21,79,53,5,_grad(21,74,'244661','80afc4'))
                _box(c,7,88,105,19,0,RED)
                _box(c,7,109,105,6,0,'ffc73d')
                latch(c,93,133)
        end = v.point(6-119*sin(a),-293,z+d*119*cos(a))
        bottom = v.point(6-119*sin(a),-112,z+d*119*cos(a))
        _line(c,[end,bottom],EDGE,5)
        _line(c,[end,bottom],'c4cfda',3)


def _body(c,v,f,s):
    t = max(0,min(1,s.get('rear_doors',s.get('doors',0))))
    _doors(c,v,t)
    shell(c,v,-304)
    with v.plane(c,-6):
        _box(c,17,-193,468,27,0,RED)
        _box(c,17,-163,468,10,0,'ffc52b')
        _box(c,17,-150,468,4,0,RED)
        for x in (23,223,436):
            lamp(c,x,-287,42,20,s.get('lights_on'))
        _star(c,88,-214,1.16)
        label(c,f,'AMBULANCE',154,-244,187,29,RED)
        for x in (26,185):
            _box(c,x,-141,150,23,3,'d3dee6',EDGE)
            latch(c,x+75,-130)
        _box(c,354,-260,117,143,4,'eef6fa00',EDGE,2)
        _box(c,369,-249,87,49,6,'36475e',EDGE)
        _box(c,373,-245,79,41,4,_grad(-245,-204,'33536b','8ebac7'))
        _shape(c,[(402,-245),(421,-245),(399,-204),(380,-204)],'ffffff51')
        latch(c,378,-176)
        for y in (-241,-141):
            _box(c,465,y,12,14,2,'b8c4d0',EDGE)
            _line(c,[(471,y+2),(471,y+12)],WHITE,2)
        for y in (-268,-206,-139):
            _box(c,1,y,14,8,1,'bac4d0',EDGE)
            _box(c,1,y-1,5,10,1,WHITE,EDGE)


def _badge(c,f):
    _box(c,524,-138,108,17,0,RED)
    _box(c,524,-119,105,6,0,'ffc329')
    _star(c,585,-128,.47)


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    draw_truck(c,x,ground_y,px_per_m,facing,state,_body,_badge,'ems')
