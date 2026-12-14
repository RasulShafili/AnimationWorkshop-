from math import atan2, hypot
from ..core import _save, _box, _grad, _line, _oval, _shape
from ._metal import frame, tube, bolt

meta=dict(name='Fire hydrant',size_m=(.56,.82),anchor='base centre',views=('side',),
          contacts={'base':(0,0),'outlet':(0,.465),'valve':(0,.8)},animatable={})
red=('ce3534','ff7451','f34538','b62937')
rim='932839'

def band(c,w,y,h):
    tube(c,-w/2,y,w,h,.65,red,rim,.35)
    _line(c,[(1-w/2,y+.45),(w/2-1,y+.45)],'ffb480',.35)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        band(c,31,-12,11)
        band(c,27,-61,49)
        band(c,34,-14,4)
        band(c,37,-4,3.82)
        for dx in (-15,-9,0,9,15):
            tube(c,dx-1.25,-5.6,2.5,1.6,.25,lw=.25)
        _box(c,-13.4,-58,26.8,3,0,'91213883')
        for d in (-1,1):
            def cuff(offset,w,h):
                _box(c,d*offset-w/2,-46.5-h/2,w,h,.7,_grad(-46.5-h/2,-46.5+h/2,*red),rim,.35)
            cuff(16,10,13)
            cuff(20,2,17)
            cuff(26,3.6,6)
            cuff(23.5,5,15)
            cuff(22,1.2,16)
        band(c,8,-81.8,6)
        band(c,12,-78,3)
        _shape(c,[(-15,-63),(-14,-81,14,-81,15,-63)],_grad(-77,-63,'ff8858','de3032'),rim,.4)
        _shape(c,[(4,-76),(10,-73,11,-68,9,-63),(15,-63),(14,-71,10,-75,4,-76)],'ba2b38')
        _line(c,[(-11,-68),(-10,-71,-8,-72,-6,-73)],'ffc08a',1.1)
        band(c,34,-64,3)
        band(c,33,-61,3)
        for dx in (-13,-6,6,13):
            tube(c,dx-1.35,-65.8,2.7,1.8,.3,lw=.23)
        for dx in (-10,10):
            bolt(c,dx,-60,1)
        for r,cols in [(11,('bb2b35','a02534')),(9.8,('ff9564','cc3235')),(8.3,('bc2232','f75941'))]:
            _oval(c,0,-46.5,r,r,_grad(-46.5-r,-46.5+r,*cols),rim,.35)
        _box(c,-3.8,-49.6,7.6,7.6,.6,'a42333')
        _box(c,-3.6,-50.3,7.2,7.2,.5,_grad(-50,-43,'ff9765','e93b34'),rim,.35)
        # Linked retaining chains from each cap to a cast lug.
        for d in (-1,1):
            bolt(c,d*11,-30,1.4)
            # Sample by arc length so links overlap evenly along the bend.
            links=[(23*d,-39)]
            length=0
            prev=links[0]
            for i in range(1,201):
                t=i/200
                xx,yy=d*(23-12*t),-39+9*t+34*t*(1-t)
                length+=hypot(xx-prev[0],yy-prev[1])
                prev=(xx,yy)
                if length>=1.8:
                    links.append(prev)
                    length-=1.8
            for i,(xx,yy) in enumerate(links):
                with _save(c):
                    c.translate(xx,yy)
                    c.rotate(atan2(43-68*(23-d*xx)/12,-12*d))
                    _oval(c,0,0,1.17,.65 if i%2 else .4,'ffffff00','47435a',.4)
                    _line(c,[(-.35,-.48),(.15,-.48)],'c4bac0',.18)
