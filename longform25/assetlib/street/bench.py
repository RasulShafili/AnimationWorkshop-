from ..core import _save, _box, _grad, _line, _shape
from ._metal import frame, tube, bolt, edge, iron

meta=dict(name='Park bench',size_m=(1.84,.89),depth_m=.64,anchor='feet midpoint',
          views=('side','end'),contacts={'seat':(0,.46),'armrest':(.78,.66),
          'feet':((-.78,0),(.78,0))},animatable={})
wood='984829'

def plank(c,x,y,w,h):
    _box(c,x,y,w,h,.8,_grad(y,y+h,'ffc070','ed8943','da6d32'),wood,.46)
    _line(c,[(x+1,y+.72),(x+w-1,y+.72)],'ffdb96',.52)
    _box(c,x+.35,y+h-1,w-.7,.75,.25,'bc582e')

def foot(c,x):
    _box(c,x-5,-2.8,10,2.54,.6,_grad(-3,0,'788597','394356'),edge,.5)
    for d in (-1,1):
        bolt(c,x+d*3.8,-1.6,.55)

def rail(c,p):
    for col,w in [(edge,5.8),('55647a',4.7),('8493a2',1.15)]:
        _line(c,p,col,w)

def end(c):
    for d in (-1,1):
        rail(c,[(23*d,-3),(14*d,-40)])
        foot(c,23*d)
    rail(c,[(-31,-85),(-23,-40),(23,-40)])
    rail(c,[(-25,-63),(13,-63),(23,-63,22,-54,22,-45)])
    for i in range(5):
        plank(c,-23+i*10,-46,9.3,4)
    with _save(c):
        c.translate(-22,-53)
        c.rotate(-.17)
        for i in range(3):
            plank(c,-2,-11-i*11.5,4,10.5)
    for dx in (-15,15):
        bolt(c,dx,-40,1.3)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        if (state or {}).get('view')=='end':
            return end(c)
        _box(c,-78,-30,156,4,1,_grad(-30,-26,'798899','38435a'),edge,.45)
        for d in (-1,1):
            dx=d*78
            rail(c,[(dx,-86),(dx,-36)])
            tube(c,dx-3.5,-41,7,39,1,iron)
            foot(c,dx)
            _box(c,dx-6,-42,12,6,1.2,'546277',edge,.5)
            bolt(c,dx,-39,1.2)
        for y in (-88.7,-76.7,-64.7):
            plank(c,-91.7,y,183.4,10.6)
            for dx in (-78,78):
                bolt(c,dx,y+5.3,1.05)
        for i in range(4):
            _box(c,-91.7,-52+i*1.5,183.4,1.5,.4,'ffb561',wood,.32)
        plank(c,-91.7,-46,183.4,5)
        for dx in (-78,78):
            bolt(c,dx,-43.5,.85)
            tube(c,dx-2.6,-64,5.2,17.8,1,iron)
            _box(c,dx-4.3,-66,8.6,4,1.6,_grad(-66,-62,'8596a6','414a60'),edge,.45)
            bolt(c,dx,-50,1)
