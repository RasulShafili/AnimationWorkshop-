from ..core import _box, _line, _oval, _shape, _grad
from ._metal import frame, pole, tube, bolt, edge, iron

meta=dict(name='Traffic light',size_m=(.46,3.48),anchor='pole base',views=('side',),
          contacts={'base':(0,0),'red':(0,3.26),'yellow':(0,2.91),'green':(0,2.56)},
          animatable={'color':('red','yellow','green')})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    s=state or {}
    active=s.get('color',s.get('light','red'))
    with frame(c,x,ground_y,px_per_m,facing):
        pole(c,244,11)
        tube(c,-8,-239,16,10,1,iron)
        tube(c,-6,-347.5,12,5,2,iron)
        _box(c,-22.5,-344,45,106,5,_grad(-344,-238,'ffda65','ef951e'),'ab6024',1)
        _box(c,-19,-341,38,100,3,'44495b','9a5421',.65)
        for y,name,hi,lo in [(-326,'red','ff9565','fa233a'),(-291,'yellow','fffd94','ffaa08'),
                              (-256,'green','a0ffb3','06c888')]:
            _box(c,-17,y-15.5,34,31,2,_grad(y-15,y+15,'727586','555767'),'33374a',.6)
            _oval(c,0,y,13.5,13.5,'292d41','90919b',.6)
            colors=(lo,hi,lo) if active==name else ('27273a','454659','36374c')
            _oval(c,0,y,11.7,11.7,_grad(y-12,y+12,*colors))
            _line(c,[(-8,y+5),(-5,y+10,3,y+11,7,y+7)],'ffffff61',1)
            _shape(c,[(-14,y+1),(-17,y-22,17,y-22,14,y+1),
                      (10,y-13,-10,y-13,-14,y+1)],_grad(y-15,y,'515569','272f42'),'303749',.7)
            _line(c,[(-13,y-7),(-9,y-17,9,y-17,13,y-7)],'999da6',.65)
            for d in (-1,1):
                bolt(c,d*15,y+13)
