from math import sin,cos,tau
from ..core import _line, _box, _grad, _oval, _shape
from ._parts import frame, tube, bolt, slab

meta=dict(name="Basketball hoop",size_m=(2.03,3.95),width_m=1.8,
          anchor="pole centre at floor",contacts=dict(rim=(1.59,3.05),pole=(0,0)),
          animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        tube(c,[(0,-12),(0,-234),(0,-265,18,-280,41,-295),(110,-340)],17)
        for y in (-385,-300):
            tube(c,[(46,-298),(106,y)],7)
            _box(c,97,y-5,11,10,1,'647487','49546b',1)
            bolt(c,102,y,1.6)
        slab(c,-21,-6,40,5.5,6,4,('f2f3eb','b7c5cb','758392','536375'))
        for a in (-16,16):
            _box(c,a-2,-10,4,5,.6,'9daeba','586778',.8)
        _box(c,-14,-208,28,194,4,_grad(-208,-16,'476598','304779','253763'),'1f3058',1)
        _box(c,-11,-203,5,181,2,'7095bc66')
        for y in (-182,-46):
            _box(c,-14,y,28,6,1,'213760','192e52',.7)
            _box(c,4,y+.4,7,5,.6,'8297af','495971',.7)
        # Narrow oblique glimpse of the board face and painted shooter's square.
        _shape(c,[(111,-395),(142,-400),(142,-295),(111,-290)],'d8f0f4bc','536c81',2)
        _shape(c,[(114,-389),(139,-393),(139,-301),(114,-297)],'a4d3df88','fffef6',2)
        _line(c,[(120,-305),(120,-350),(131,-352),(131,-307),(120,-305)],'da5731',2)
        _box(c,104,-395,7,105,1,_grad(-395,-290,'f4faf7','98adbd'),'52657a',1)
        for y in (-389,-303):
            bolt(c,107.5,y,1.5)
        _shape(c,[(124,-306),(143,-306),(124,-292)],'d95529','9d3925',1)
        _box(c,121,-311,6,19,1,'f27b37','9d3925',1)
        bolt(c,124,-300,1.4)
        _oval(c,159,-303,22.5,4,'ffffff20','ab3825',3.6)
        # Two sets of interlaced cords on tapered rings.
        def knot(i,j):
            a=tau*(i+.5*j)/16
            return (159+(22,19,15,13,12,13)[j]*cos(a),-303+8*j+4*sin(a))
        for i in range(16):
            for j in range(5):
                pts=[knot(i,j+1),knot(i,j),knot(i-1,j+1)]
                _line(c,pts,'768999',1.24)
                _line(c,pts,'fffef6',.8)
            _line(c,[knot(i,5),knot(i+1,5)],'8298aa',1)
        _line(c,[(126,-304),(136,-304),(136,-297,182,-297,182,-303)],'a43424',4)
        _line(c,[(126,-305),(136,-305),(136,-298,182,-298,182,-304)],'ff7536',2.3)
