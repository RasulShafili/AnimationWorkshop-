from ..core import _box, _oval, _grad, _shape, _line, _path, _save
from ._tools import asset, frame

meta=asset("cup",120,100,(51,50))
meta["contacts"]["base"]=(-.016,0)

def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    with frame(c,x,ground_y,px_per_m,facing,100):
        edge="a54436"
        handle=[(20,30),(67,8,64,70,17,76)]
        for col,w in [(edge,13),("e46340",11),("ff995f",7)]:
            _line(c,handle,col,w)
        _line(c,[(28,24),(39,21,47,22,50,30)],"ffd19a",2)
        _box(c,-44,90,56,9.4,4,"fff1db","ba8676",1.2)
        body=[(-59,10),(-56,85),(-55,100,-41,97,-16,97),
              (9,97,23,100,24,85),(27,10)]
        with _save(c):
            _path(c,body)
            c.clip()
            _box(c,-60,8,90,91,0,_grad(9,98,"ffad6a","fa7145","df4f35"))
            _shape(c,[(10,10),(13,78,6,94,-57,85),(-56,100),(30,100),(30,10)],"c84632")
            for v in (63,70):
                _line(c,[(-58,v),(-40,v+6,10,v+6,26,v)],"ffefbc",3)
            _line(c,[(-49,27),(-48,52)],"ffd397",4)
        _line(c,body,edge,1.35)
        _oval(c,-16,10,43,9.3,"fff3dd",edge,1.3)
        _oval(c,-16,10,38,6,_grad(4,16,"b08479","ffdcc1"),"d59b87",.8)
