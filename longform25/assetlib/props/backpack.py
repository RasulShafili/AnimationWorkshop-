"""Side profile. With worn=True the strap reaches over the shoulder on +x."""
from ..core import _box, _oval, _grad, _line, _shape
from ._tools import asset, frame

meta=asset("backpack",230,440,(9,430),worn=(False,True))
meta["width_m"]=.30
meta["worn_size_m"]=(.35,.44)
meta["contacts"]["shoulder"]=(.086,.383)
meta["contacts"]["worn_grip"]=(-.053,.430)

def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    worn=(state or {}).get("worn",False)
    with frame(c,x,ground_y,px_per_m,facing,440):
        if worn:
            c.scale(350/356.5,1)
            c.translate(-63.25,0)
        else:
            c.scale(230/235,1)
            c.translate(-2.5,0)
        navy="393957"
        for w,col in [(19,navy),(12,"6b6780")]:
            _line(c,[(-11,54),(-18,-3,43,-3,37,55)],col,w)
        strap=([(63,78),(171,-14,249,101,209,202),(190,254),(152,313),(72,372)]
               if worn else [(66,78),(102,90,103,185,93,249),(81,381)])
        for w,col in [(25,navy),(18,"6d677e")]:
            _line(c,strap,col,w)
        pad=strap[:3] if worn else strap[:2]
        for w,col in [(43,navy),(35,"645c78"),(20,"887f94")]:
            _line(c,pad,col,w)
        u,v=(190,254) if worn else (93,249)
        _box(c,u-20,v-13,40,26,6,"aaa6ad",navy,4)
        _box(c,u-13,v-6,26,12,3,navy)
        edge="993d47"
        _shape(c,[(-81,405),(-78,126),(-78,61,-35,39,16,39),
                  (84,39,85,93,85,146),(85,411),(84,442,36,438,-47,438),
                  (-74,438,-81,426,-81,405)],_grad(39,438,"ff9968","ef5c4d","b33949"),edge,4)
        _shape(c,[(48,51),(87,63,85,108,83,160),(83,408),(53,425),(52,91)],"c23d46")
        _line(c,[(62,80),(67,373)],"ff8963",3)
        zipline=[(-73,335),(-61,123),(-58,75,-29,56,24,44)]
        _line(c,zipline,edge,13)
        _line(c,zipline,"ffbf82",4)
        _line(c,[(-40,143),(-37,94,-26,85,-12,76)],"ffb283",7)
        _box(c,-113,210,67,202,29,_grad(210,412,"ffab68","ed6942"),edge,4)
        _line(c,[(-109,259),(-108,231,-89,226,-59,226)],edge,7)
        _box(c,-29,236,95,165,13,_grad(236,401,"726985","474462"),navy,4)
        _box(c,-33,232,101,20,7,"9488a1",navy,4)
        _box(c,-12,276,60,19,7,"ffce75","c08052",3)
        _shape(c,[(-110,378),(-56,395,48,394,85,377),(85,408),
                  (85,435,62,438,41,438),(-70,438),(-102,438,-110,416,-110,378)],
               _grad(378,438,"615773","433f5e"),navy,4)
        _line(c,[(-99,398),(-53,412,36,411,74,397)],"887e97",3)
        for u,v in [(-48,79),(-91,230)]:
            _oval(c,u,v,7,7,"fcde94","a4583e",3)
            _box(c,u-7,v+4,14,31,5,"ffcd67","aa553a",3)
            _box(c,u-3,v+18,6,10,3,"b26041")
