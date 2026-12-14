"""Dining chair in profile with upholstered pad, curved rails and raked back."""
from ..core import _shape,_box,_line,_grad,_oval
from .kitchen_counter import _local
from .dining_table import _leg

meta=dict(name="chair",size_m=(.55,.94),depth_m=.46,seat_line=.45,
          contacts=dict(seat=(.032,.45),back=(-.201,.68)),animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with _local(c,x,ground_y,px_per_m,facing):
        for far in (True,False):
            shift=71 if far else 0
            y=-29 if far else 0
            _leg(c,-166+shift,-413,y,-52,43,far)
            _leg(c,203-shift,-412,y,31,44,far)
            _line(c,[(-184+shift,-169+y),(214-shift,-169+y)],"88452e",24)
            _line(c,[(-184+shift,-172+y),(214-shift,-172+y)],"c47b4a" if far else "edab67",14)
        _box(c,-190,-418,417,66,7,_grad(-418,-352,"a45233","dd9456"),"874733",4)
        for xx in (-166,203):
            _oval(c,xx,-373,6,6,"a3613b","f4bd7a",2)
        for xx in (-191,-265):
            _shape(c,[(xx+4,-923),(xx+37,-923),(xx+110,-537),(xx+117,-391),
                      (xx+78,-391),(xx+69,-532)],_grad(-930,-414,"ecaa62","b15f3c"),"874632",4)
        for y in (-711,-813,-931):
            dx=(y+931)*.18
            _box(c,-263+dx,y,125,66 if y!=-931 else 91,10,_grad(y,y+90,"f6bd74","bc693b"),"8a4931",4)
            _line(c,[(-254+dx,y+9),(-148+dx,y+9)],"ffdb94",5)
        _box(c,-197,-421,469,39,10,_grad(-421,-382,"ffcc83","cb7442"),"8a4732",4)
        _box(c,-150,-450,413,46,19,_grad(-450,-404,"c1e1bf","74ab92"),"417867",4)
        _line(c,[(-136,-416),(247,-416)],"609882",4)
        _line(c,[(-132,-443),(239,-443)],"e1f0cb",4)
