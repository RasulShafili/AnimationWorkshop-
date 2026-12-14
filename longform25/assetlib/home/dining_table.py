"""Oak table, slightly raised sightline to separate the far pair of legs."""
from ..core import _line,_shape,_box,_grad,_oval
from .kitchen_counter import _local

meta=dict(name="dining_table",size_m=(1.6,.75),depth_m=.85,
          contacts=dict(top=(0,.75),left=(-.8,.75),right=(.8,.75),apron=(0,.60)),animatable={})

def _leg(c,x,y,bottom,offset,width,far):
    w=width/2
    a=x+offset
    col="824331" if far else "ad5c38"
    _shape(c,[(x-w,y),(x+w,y),(a+.65*w,bottom-2),(a-.65*w,bottom-2)],
           _grad(y,bottom,col,"b46b42" if far else "da9054"),"814630",4)
    _shape(c,[(x-w+2,y),(x-w*.33,y),(a-.25*w,bottom-4),(a-.65*w+2,bottom-4)],"814331aa")
    _line(c,[(x+w-6,y+19),(a+.65*w-5,bottom-13)],"ffcb856f",4)
    _line(c,[(a-.6*w,bottom-9),(a+.6*w,bottom-9)],"824532",6)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with _local(c,x,ground_y,px_per_m,facing):
        for d in (-1,1):
            _leg(c,551*d,-697,-70,d*21,83,True)
        _box(c,-721,-692,1442,94,6,_grad(-692,-598,"93462f","d4864b"),"85462f",5)
        _line(c,[(-679,-611),(679,-611)],"f1a662",6)
        for d in (-1,1):
            _leg(c,694*d,-691,0,d*35,90,False)
            for y in (-649,-620):
                _oval(c,694*d,y,7,7,"9b5133","f0ac67",2)
        _box(c,-797,-748,1594,73,15,_grad(-748,-675,"ffc783","cf7845"),"924b32",5)
        _box(c,-797,-763,1594,49,15,_grad(-763,-714,"ffe0a4","f5b96e"),"a65c37",5)
        _line(c,[(-783,-708),(783,-708)],"ffd58a",6)
        _line(c,[(-776,-683),(776,-683)],"b55e37",6)
