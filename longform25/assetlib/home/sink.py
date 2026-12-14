"""Inset stainless sink and single lever mixer on matching base."""
from ..core import _box,_oval,_line,_grad
from .kitchen_counter import _base,_local,_steel,TOP_BACK,TOP_DEPTH

meta=dict(name="sink",size_m=(1,1.28),depth_m=.62,
          contacts=dict(worktop=(0,.9),tap=(.089,1.105),lever=(-.195,1.068),basin=(0,.72)),
          animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with _local(c,x,ground_y,px_per_m,facing):
        _base(c,1000,2,False)
        y=TOP_BACK+17
        h=TOP_DEPTH-23
        _box(c,-371,y,742,h,22,_steel(y,h),"757e90",3)
        _box(c,-344,y+7,688,h-14,21,_grad(y+7,y+h-7,"394d61","788ea1","b6ccd8"),"536378",3)
        _box(c,-305,y+34,610,h-42,12,_grad(y+34,y+h-8,"859cac","d6e5ed"),"687f90",2)
        _oval(c,0,y+47,44,8,"526479","dae3eb",2)
        for x0 in range(-24,25,12):
            _line(c,[(x0,y+44),(x0,y+50)],"94a3b1",3)
        path=[(-134,-988),(-134,-1150),(-134,-1302,89,-1302,89,-1150),(89,-1128)]
        for w,col in [(34,"697487"),(28,"abbcca"),(15,"eaf7ff")]:
            _line(c,path,col,w)
        for x0,y,w,h in [(-176,TOP_BACK+1,84,21),(-161,-1027,54,49),(-166,-1044,64,31),(66,-1147,46,39)]:
            _box(c,x0,y,w,h,7,_steel(y,h),"687387",3)
        _line(c,[(-157,-1033),(-201,-1074)],"677588",17)
        _line(c,[(-157,-1035),(-201,-1076)],"e4f0f5",10)
        for i,col in enumerate(("ef7556","4ba7d8")):
            _oval(c,-140+12*i,-1028,5,5,col)
        _box(c,71,-1115,36,10,2,"576576")
