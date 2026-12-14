from ..core import _box, _oval, _grad, _line
from ._tools import asset, frame, label

meta=asset("notebook",150,210,(-50,40),open=(False,True))
meta["open_size_m"]=(.294,.21)

def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    opened=(state or {}).get("open",False)
    with frame(c,x,ground_y,px_per_m,facing,210):
        edge="236071"
        spine=0 if opened else -68
        for start in ([-146,1] if opened else [-72]):
            _box(c,start,1,145,208,6,"318590",edge,2)
            _box(c,start+2,3,141,203,4,"dedcca","9c9b91",1)
            if opened:
                _box(c,start+3,3,139,200,4,_grad(3,203,"fffef9","fff8e4"),"c6bda6",1)
                for v in range(36,196,10):
                    _line(c,[(start+6,v),(start+139,v)],"94bcd5",.75)
                _line(c,[(start+26,6),(start+26,201)],"ef9285",1)
            else:
                _box(c,-72,1,145,202,5,_grad(1,203,"72ded1","39b8b4","249497"),edge,2)
                _line(c,[(-58,7),(64,7)],"a4f4df",2)
                _box(c,-45,36,98,52,5,"fffce6",edge,1.5)
                label(c,facing,"NOTES",4,47,64,14,edge)
                _line(c,[(-31,75),(39,75)],"94bdb3",1.5)
                for i in range(3):
                    _line(c,[(25+i*16,197),(67,155+i*16)],"9be9cf",5)
        for v in range(12,202,13):
            for u in ([spine-10,spine+10] if opened else [spine+10]):
                _oval(c,u,v,3.6,3.6,"33536a","d6e9df",1)
            left=spine-10 if opened else -72
            arc=[(left,v),(left,v-4,spine+10,v-5,spine+10,v)]
            _line(c,arc,"435568",5)
            _line(c,arc,"d4e4e8",2.7)
