from ..core import _box, _line
from ._parts import frame, leg, tube, slab, bolt, teal, maple

meta=dict(name="Cafeteria table",size_m=(2.4,.76),width_m=1.55,
          contacts=dict(table_top=(0,.76),seats=tuple((x,.44) for x in (-.92,-.37,.19,.74)),
                        far_seats=tuple((x,.44) for x in (-.71,-.16,.40,.95))),
          far_floor_offset_m=.14,animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        for s in (-90,76):
            leg(c,s+22,-54,s+24,-16,5,True)
            tube(c,[(s,-34),(s+25,-50)],6,True)
            tube(c,[(s+20,-48),(s+20,-56)],5,True)
        slab(c,-99,-58,222,4,5,3,teal)
        tube(c,[(-84,-28),(85,-28)],4,True)
        for s,d in ((-90,1),(76,-1)):
            leg(c,s+10,-73,s+6,-7,6)
            tube(c,[(s+8,-39),(s+39*d,-71)],4)
            leg(c,s,-40,s-3,0,5)
            tube(c,[(s,-34),(s+10,-39),(s+15,-72)],5)
            _box(c,s-6,-40,13,6,1,'778799','556273',.5)
            bolt(c,s,-36.5,1.25)
        _box(c,-106,-72,217,6,1,'748493','4d5767',.6)
        for s in (-98,-81,76,91):
            bolt(c,s,-69,1)
        slab(c,-113,-76,226,4,12,8,maple)
        slab(c,-120,-44,222,4,5,3,teal)
        for s in (-90,76):
            for dx in (-4,4):
                bolt(c,s+dx,-45.6,.72)
