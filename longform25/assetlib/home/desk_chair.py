"""Right-facing upholstered swivel chair, five-spoke base."""
from ..core import _save, _box, _grad, _line, _shape, _oval
from ._bedroom import space

meta=dict(name="desk_chair",size_m=(.68,.99),depth_m=.68,
          contacts={"seat":(0,.46),"arm":(.025,.65),"lever":(.17,.36)},
          animatable={"height":(0,1)})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    lift=9*min(1,max(0,(state or {}).get("height",0)))
    with space(c,x,ground_y,px_per_m,facing):
        dark="36354c"
        for i,a in enumerate((-21,13,27,-29,3)):
            b=a+(1.4 if a>0 else -1.4)
            _box(c,a-1.2,-8,2.4,4,.4,"858595",dark,.33)
            _box(c,min(a,b)-2,-5.7,abs(a-b)+4,3.8,1.4,"64637a",dark,.4)
            _oval(c,b,-2.8,2.72,2.72,"48465c",dark,.32)
            _oval(c,b,-2.8,1.5,1.5,"a19ca5",dark,.26)
            _oval(c,b,-2.8,.65,.65,"686779")
            sign=1 if a>0 else -1
            _shape(c,[(0,-14),(a*.7,-12,a,-10,a+1.6*sign,-8),(a+1.5*sign,-6.6),(a-1.6*sign,-6.6),
                      (a*.65,-8,0,-9,0,-9)],_grad(-14,-7,"9896a6","59596f" if i>=2 else "414359"),dark,.4)
        _box(c,-2.25,-37-lift,4.5,22+lift,.7,"afbac8","595970",.38)
        _box(c,-1.2,-37-lift,1.18,20+lift,.25,"eef6fa")
        _box(c,-3.55,-24,7.1,15,1,"55556b",dark,.4)
        _box(c,-3.65,-24,7.3,2,.6,"86859a",dark,.3)
        _box(c,-4.45,-14,8.9,5.6,1.4,_grad(-14,-9,"79798b","494a62"),dark,.36)
        c.translate(0,-lift)
        _line(c,[(-4,-38),(-23,-36),(-28,-70)],dark,4)
        _line(c,[(-4,-38),(-23,-36),(-28,-70)],"7c7d91",2.8)
        _line(c,[(3,-39),(16,-36)],dark,1)
        _box(c,13,-37,8,2.7,1.2,"626177",dark,.35)
        _box(c,-11,-40,21,6,1.9,"4c4b63",dark,.4)
        _box(c,-23,-44,46,5,2.45,"696980",dark,.43)
        for back in (True,False):
            if not back:
                _shape(c,[(-31,-96),(-31,-100,-23,-100,-22,-97),(-19,-87,-24,-77,-19,-63),
                          (-16,-52,-20,-49,-24,-50),(-31,-51,-27,-69,-31,-86)],
                       _grad(-99,-50,"9292c7","6669a6"),"464476",.46)
                _line(c,[(-27,-97),(-24,-86,-30,-68,-24,-52)],"55558b",.56)
                _line(c,[(-23,-95),(-21,-85,-25,-76,-20,-63)],"c0bee3",.57)
                _shape(c,[(-23,-43),(-23,-48,-12,-46,0,-46),(10,-46,24,-49,24,-43),
                          (24,-40,21,-40,17,-40),(-19,-40),(-22,-40,-23,-41,-23,-43)],
                       _grad(-47,-40,"aaa9dc","6666a7"),"484579",.44)
                _line(c,[(-21,-43),(-4,-41,11,-44,22,-43)],"bab7de",.51)
            with _save(c):
                if back:
                    c.translate(-4,-1.5)
                _line(c,[(-9,-41),(1,-43,3,-44,3,-49),(3,-63)],dark,4.3)
                _line(c,[(-9,-41),(1,-43,3,-44,3,-49),(3,-63)],"737389",3.4)
                _box(c,-10,-65,25,3.8,1.8,_grad(-65,-61,"8b899e","4e4f68"),dark,.37)
                _oval(c,3,-53,.96,.96,"beb9c3",dark,.25)
