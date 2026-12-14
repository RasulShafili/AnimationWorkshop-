from ..core import _box, _oval, _grad, _line, _shape, _save
from ._tools import asset, frame, label

meta=asset("book",160,230,(0,38),open=(False,True))
meta["open_size_m"]=(.32,.23)
meta["thickness_m"]=.032

def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    with frame(c,x,ground_y,px_per_m,facing,230):
        edge="56345e"
        gold="ffdc83"
        if (state or {}).get("open",False):
            for sign in (-1,1):
                with _save(c):
                    c.scale(sign,1)
                    _box(c,-1,9,160,220,5,"804578",edge,2)
                    for offset in (8,4,0):
                        with _save(c):
                            c.translate(offset*.5,offset)
                            _shape(c,[(0,15),(29,-6,87,3,151,5),(151,211),
                                      (80,209,30,201,0,220)],
                                   "fff6d9" if offset else _grad(0,220,"fffdf1","fff0cd"),"c5ac87",1.4)
                    _shape(c,[(0,15),(7,10),(17,7),(14,213),(0,220)],"eed7b4")
                    for i in range(17):
                        v=30+i*10
                        _line(c,[(23,v+1),(45,v-5,74,v-4,93 if i%6==4 else 131,v-3)],"b59c84",2.6)
            _line(c,[(0,16),(0,220)],"ba936f",2)
            return
        _box(c,-79,4,158,225,6,"87436e",edge,2)
        _box(c,-72,6,146,219,4,"ffedc4","ae835f",1.6)
        _line(c,[(-60,221),(71,221)],"c59e76",1)
        _shape(c,[(36,214),(52,214),(52,229.5),(44,225),(36,229.5)],"e65b4c","b14340",1)
        _box(c,-79,1,158,215,6,_grad(0,216,"ac689b","814582","643770"),edge,2)
        _box(c,-78,2,20,213,5,"69396e",edge,1.6)
        _line(c,[(-73,8),(-73,208)],"b471ab",2)
        for v in (22,29,189,196):
            _line(c,[(-77,v),(-59,v)],gold,3)
        _box(c,-48,13,116,190,4,"ffffff00",gold,2)
        label(c,facing,"ATLAS",10,39,94,23,gold)
        _oval(c,10,127,43,43,"593663",gold,2)
        _oval(c,10,127,36,36,"673e73","c78c75",1)
        for i in range(4):
            with _save(c):
                c.translate(10,127)
                c.rotate(i*1.57079633)
                _shape(c,[(0,-39),(-9,0),(0,0)],"fff0af")
                _shape(c,[(0,-39),(9,0),(0,0)],"e7a858")
        _oval(c,10,127,5,5,"fff2be",edge,1)
