from ..core import _grad, _box, _shape, _line
from ._parts import frame, bolt, tube, leg, slab, maple, teal

meta=dict(name="Student desk and chair",size_m=(1.06,.8),width_m=.65,
          contacts=dict(seat=(-.31,.42),table_top=(.255,.72)),animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        for far in (True,False):
            s,b=(6,-3) if far else (0,0)
            for a,f in ((-45,-51),(-17,-12)):
                leg(c,a+s,-39+b,f+s,b,2.6,far)
            tube(c,[(-46+s,-34+b),(-16+s,-34+b)],2.4,far)
            tube(c,[(-43+s,-36+b),(-50+s,-74+b)],2.65,far)
            if not far:
                for a in (-46,-16):
                    bolt(c,a,-34,.68)
        _shape(c,[(-52,-78),(-52,-80,-43,-81,-41,-78),(-38,-61),
                  (-38,-58,-47,-57,-48,-60),(-52,-78)],_grad(-80,-59,*teal[:3]),teal[3],.38)
        _line(c,[(-50,-78),(-47,-79,-45,-79,-43,-78)],teal[0],.55)
        _line(c,[(-50,-76),(-47,-61)],teal[2],1.5)
        for y in (-74,-63):
            bolt(c,-49+(y+74)*.19,y)
        slab(c,-49,-42,37,2.9,6,2.5,teal)
        for far in (True,False):
            s,b=(9,-4) if far else (0,0)
            for a,f in ((6,3),(38,42)):
                leg(c,a+s,-68+b,f+s,b,3.3,far)
                if not far:
                    for y in (-32,-29,-26):
                        _box(c,a+(f-a)*.55-0.34,y,.68,.78,.3,'566478')
                    _box(c,a+(f-a)*.49-1.95,-36,3.9,2,.35,'727b8b','485365',.28)
            tube(c,[(5+s,-51+b),(39+s,-51+b)],3,far)
        _box(c,2,-69,41,15,1.4,_grad(-69,-54,'59667a','94acbb'),'505969',.42)
        _box(c,3,-67,39,12,1,'8299aa')
        for a in (6,39):
            bolt(c,a,-64)
            bolt(c,a,-51)
        for y in (-63,-60):
            _box(c,14,y,17,1,.5,'536677')
            _line(c,[(15,y+1.15),(30,y+1.15)],'b2ccd6',.28)
        _shape(c,[(43,-69),(51,-73),(51,-58),(43,-55)],'61798e','46556a',.4)
        slab(c,0,-72,45,3,9,4,maple)
        _line(c,[(11,-74.8),(29,-74.8)],'c48844',.8)
