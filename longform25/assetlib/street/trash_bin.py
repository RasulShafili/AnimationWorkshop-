from ..core import _box, _shape, _grad, _line
from ._metal import frame, bolt, tube

meta=dict(name='Street litter bin',size_m=(.63,1.06),views=('side',),anchor='base centre',
          contacts={'base':(0,0),'opening':(0,.82),'latch':(.228,.66)},animatable={})
pine=('235357','498781','326967','183e49')
rim='1c424b'

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        tube(c,-25,-9,50,8.8,1,pine,rim)
        tube(c,-28,-69,56,61,2,pine,rim)
        for i in range(-6,7):
            dx=i*4.15
            _box(c,dx-1.35,-63,2.7,50,1.3,'15374193')
            _line(c,[(dx+1.35,-61),(dx+1.35,-15)],'a5dbbf66',.45)
        for y in (-70,-12):
            tube(c,-29,y,58,6,1,pine,rim)
            _line(c,[(-27,y+.8),(26,y+.8)],'8cb7a5',.5)
            for dx in (-24,24):
                bolt(c,dx,y+3,.75)
        _shape(c,[(-30,-71),(-30,-93),(-30,-110,30,-110,30,-93),(30,-71)],
               _grad(-106,-71,'6fa69a','326c6a','244955'),rim,.5)
        _shape(c,[(16,-103),(24,-99,24,-96,24,-90),(24,-71),(30,-71),(30,-93),
                  (30,-98,24,-101,16,-103)],'193e495e')
        _line(c,[(-25,-95),(-23,-100,-14,-102,-7,-102.5)],'aad2b9',1.2)
        _box(c,-23,-94,46,20,6,'638d85',rim,.5)
        _box(c,-22,-93.6,44,18.4,5,_grad(-94,-75,'19323e','394957'),rim,.6)
        _box(c,-20,-79,40,2.8,1.4,'202f3b')
        tube(c,-31.25,-73,62.5,5,1,pine,rim)
        _box(c,-29,-71.7,58,1.4,.45,'f7bd59','ad7438',.22)
        _box(c,20,-71,5.6,8,1,_grad(-71,-63,'c0c6c4','717888'),rim,.4)
        _box(c,22,-68,1.6,3,.7,'384754')
        for dx in (-27,-23):
            tube(c,dx,-71,3.8,6,.7)
        _line(c,[(-27,-68),(-19,-68)],rim,.7)
