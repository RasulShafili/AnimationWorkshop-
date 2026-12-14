"""Run from workspace root with python3 -m longform25.assetlib.school._review09."""
import cairo
from pathlib import Path
from ..core import _box,_line,_grad
from ..review import _silhouette
from . import class_desk,teacher_desk,cafeteria_table,chalkboard,lockers,soccer_goal,basketball_hoop,bleachers

def start():
    global c
    c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080))
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)

def room(x,y,w,h,ppm,people,outdoor=False):
    base=y+h*.915
    c.save()
    c.rectangle(x,y,w,h)
    c.clip()
    wall=base-ppm*.31
    _box(c,x,y,w,h,0,_grad(y,wall,'bfd7e4','edf5ef') if outdoor else _grad(y,wall,'dcd8d4','f7eee1'))
    _box(c,x,wall,w,h,0,_grad(wall,y+h,'a6abb1','c3c7c8') if outdoor else _grad(wall,y+h,'c6bcb6','e3dacf'))
    if not outdoor:
        _box(c,x,wall-ppm*.09,w,ppm*.09,0,'b2aaac','948e92',1)
        for i in range(-1,12):
            a=x+i*ppm*.82
            _line(c,[(a,wall),(a+(a-x-w/2)*.09,y+h)],'b5aaa5',1.3)
    else:
        _box(c,x,wall-ppm*.12,w,ppm*.12,0,'93b6ae')
        _box(c,x,base+ppm*.12,w,ppm*.02,0,'f4f1df')
    for d in (-1,1):
        _silhouette(c,people+d*ppm*.36,base,ppm*(1.45 if d<0 else 1.75),d<0)
    c.restore()
    return base

def finish(letter):
    c.get_target().write_to_png(str(Path(__file__).resolve().parents[1]/'review'/('09_school_'+letter+'.png')))

def pair(mod,y,h,ppm,offset,options=({},{})):
    b=room(0,y,1920,h,ppm,960)
    for d,opts in zip((1,-1),options):
        mod.draw(c,960-d*offset,b,ppm,d,opts)

if __name__=='__main__':
    start()
    pair(class_desk,0,1080,498,647)
    finish('a')
    start()
    pair(teacher_desk,0,540,272,576)
    pair(cafeteria_table,540,540,272,576)
    finish('b')
    start()
    pair(chalkboard,0,520,222,575,({'text':'Science Club\nFriday at 3 PM'},{}))
    pair(lockers,520,560,259,575,({'open':1},{}))
    finish('c')
    start()
    b=room(0,0,1920,540,165,1700,True)
    soccer_goal.draw(c,745,b,165,1,{'view':'front'})
    b=room(0,540,1280,540,128,1130,True)
    soccer_goal.draw(c,516,b,128,1,{'view':'3/4'})
    b=room(1280,540,640,540,170,1776,True)
    soccer_goal.draw(c,1474,b,170,-1)
    finish('d')
    start()
    b=room(0,0,1080,1080,235,560,True)
    basketball_hoop.draw(c,80,b,235)
    basketball_hoop.draw(c,1010,b,235,-1)
    for i in range(2):
        b=room(1080,540*i,840,540,164,1804,True)
        bleachers.draw(c,1392,b,164,1-2*i)
    finish('e')
