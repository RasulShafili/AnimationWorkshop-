from ..core import _box, _oval, _grad, _shape, _line
from ._tools import asset, frame

meta=asset("plate",250,30,(108,22))
meta["projection_height_m"]=.056

def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    # Slight elevation shows the well and the glazed rim.
    with frame(c,x,ground_y,px_per_m,facing,56):
        _box(c,-65,45,130,10,5,"c2d2de","8194ac",2)
        _shape(c,[(-124,19),(-115,38,-75,52,0,52),(75,52,115,38,124,19)],
               _grad(20,52,"90a6c2","e0edf4"),"758ca5",1.8)
        _oval(c,0,20,124,19,_grad(1,39,"dae8f5","ffffff"),"8499b3",1.8)
        _oval(c,0,20,116,15,"f7fcff","478da6",3)
        _oval(c,0,20,108,12.5,"ffffff","68bdbf",1)
        _oval(c,0,20,87,10,_grad(10,30,"a8bfd3","e9f3fb","ffffff"),"b3c9da",1)
