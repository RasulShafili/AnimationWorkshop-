"""Four 3 m rows. Project 70 cm of tread depth as (16, -6) cm."""
from ..core import _line
from ._parts import frame, bolt, slab, tube

_rows=tuple((.44+.34*i,.35+.70*i) for i in range(4))
meta=dict(name="Four-row bleachers",size_m=(3.,2.52),width_m=2.8,
          contacts=dict(seats=tuple((0,h) for h,z in _rows),
                        footrests=tuple((0,.34*i) for i in range(4))),
          row_depths_m=tuple(z for h,z in _rows),
          views=("side","3/4"),animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    seats=('ffbb85','ec6842','bd402d','953423')
    boards=('eff2ef','c5d4da','8997a6','596477')
    supports=(-138,0,138)
    with frame(c,x,ground_y,px_per_m,facing):
        if (state or {}).get("view")=="side":
            tube(c,[(-137,-3),(137,-3)],6)
            tube(c,[(105,-30),(-105,-137)],6,True)
            tube(c,[(-122,-144),(-122,-249)],5)
            for h in (-178,-213,-249):
                bolt(c,-122,h,1.4)
            for i in range(4):
                u,y=105-70*i,-44-34*i
                tube(c,[(u,-4),(u,y+7)],5)
                tube(c,[(u-14,y+7),(u+14,y+7)],5)
                if i:
                    tube(c,[(u,y+50),(u+51,y+50)],5)
                    slab(c,u+9,y+44,43,4,0,0,boards)
                slab(c,u-17,y,35,5,0,0,seats)
                for dx in (-12,12):
                    bolt(c,u+dx,y+2.5,1)
            return
        # Three stepped frames on continuous runners.
        for a in supports:
            tube(c,[(a-32,-3),(a+32,-27)],6)
            tube(c,[(a-24,-28),(a+24,-156)],6,True)
            for i in range(4):
                u=a-24+i*16
                y=-47-i*40
                tube(c,[(u,-6-i*6),(u,y+6)],5)
                tube(c,[(u-4,y+7),(u+4,y+4)],4)
                if i:
                    tube(c,[(u-12,y+50),(u,y+45)],5)
                    tube(c,[(u-12,y+50),(u-12,y+41)],4)
                bolt(c,u,y+6,1.3)
        # Rear guard shares the back edge of the upper bench.
        for a in (-147,0,147):
            tube(c,[(a+28,-166),(a+28,-271)],4.5)
        for h in (-200,-235,-271):
            tube(c,[(-120,h),(176,h)],5 if h==-271 else 3.6)
            for a in (-147,0,147):
                bolt(c,a+28,h,1)
        for i in reversed(range(4)):
            u=-178+16*i
            y=-45.5-40*i
            if i:
                slab(c,u-8,y+47,300,4,10,3.75,boards)
                _line(c,[(u-3,y+45),(u+297,y+45)],'95a6b0',.5)
            slab(c,u,y,300,5,8,3,seats)
            for a in supports:
                bolt(c,u+150+a,y+2.5,1.1)
