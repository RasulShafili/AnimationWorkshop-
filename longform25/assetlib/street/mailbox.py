"""US street collection box, viewed from the deposit side."""
from ..core import _box, _oval, _line, _grad, _shape
from ._metal import frame, tube, bolt, label

meta=dict(name='Blue collection mailbox',size_m=(.64,1.24),anchor='feet centre',
          views=('side',), contacts={'feet':((-.25,0),(.25,0)),
          'slot':(0,1.025),'handle':(0,.981),'service_lock':(.172,.52)},
          animatable={'flap':(0.,1.)})
navy='173966'
blue=('2263a9','478ddd','276bbb','194883')


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    flap=max(0,min(1,(state or {}).get('flap',0)))
    with frame(c,x,ground_y,px_per_m,facing):
        for u in (-25,25):
            tube(c,u-3.6,-33,7.2,32,.5,blue,navy)
            _box(c,u-5,-2.3,10,2.05,.4,'214a7e',navy,.5)
            bolt(c,u,-6)
        _box(c,-30,-103,60,79,2,_grad(-103,-24,'2055a1','347acf','22569a'),navy,.55)
        _box(c,-29.5,-33,59,8,1,'1538705f')
        for u in (-28,28):
            tube(c,u-1.4,-96,2.8,70,.6,blue,navy,.32)
            for v in (-87,-31):
                bolt(c,u,v,.59)
        _box(c,-24,-82,48,53,1.6,navy)
        _box(c,-23.4,-81.2,46.8,51.7,1.4,_grad(-81,-30,'327ed1','245fae'),navy,.45)
        _line(c,[(-22,-31),(-22,-80),(22,-80)],'66abed',.38)
        for y in (-78,-56,-37):
            tube(c,-25,y,3.3,6,.5,blue,navy,.36)
            _line(c,[(-25,y+3),(-22,y+3)],navy,.35)
        _box(c,14,-57,6.4,10,1.5,'194882',navy,.36)
        _oval(c,17.2,-52,2,2,_grad(-54,-50,'faf4dd','828ea4'),navy,.4)
        _line(c,[(17.2,-53),(17.2,-51)],'485268',.65)
        # Enamel insignia and posted collection hours.
        _box(c,-11,-75,22,14,1.5,'fff9ed',navy,.45)
        _line(c,[(-10,-74),(0,-66),(10,-74)],'306abd',1)
        for d in (-1,1):
            _line(c,[(d*10,-62),(d*4,-68)],'306abd',.6)
        label(c,facing,'MAIL',0,-55.5,21,6,'ffffff')
        _box(c,-10,-48,20,13,.65,'fffdf2',navy,.48)
        _box(c,-9.6,-47.6,19.2,3,.3,'d94c42')
        for y in (-42,-40,-38):
            for a,b in ((-8,-1),(3,8)):
                _line(c,[(a,y),(b,y)],'637689',.6)
        _shape(c,[(-31.7,-91),(-31.7,-114,-21,-123.7,0,-123.7),
                  (21,-123.7,31.7,-114,31.7,-91)],
               _grad(-124,-91,'69a8ee','387fd2','205ba6'),navy,.6)
        _line(c,[(-29,-102),(-26,-121,0,-126,19,-118)],'98d1ff',.65)
        _box(c,-31.6,-92,63.2,3,.7,'194e90',navy,.5)
        _box(c,-24,-110,48,18,1.5,'113059',navy,.7)
        y=-108+flap*8
        lip=22+1.8*flap
        _shape(c,[(-lip,y),(lip,y),(22,-92),(-22,-92)],
               _grad(y,-92,'458bdd','225ba3'),navy,.55)
        if flap:
            _shape(c,[(-lip,y),(lip,y),(22,y-1.8*flap),(-22,y-1.8*flap)],
                   '8ecbff',navy,.28)
        _line(c,[(-22,-92),(22,-92)],navy,.85)
        for u in (-15,15):
            _box(c,u-4,-93,8,2,.5,_grad(-93,-91,'9acfff','22569a'),navy,.35)
            _line(c,[(u,-93),(u,-91)],navy,.32)
        _box(c,-18,-109,36,2,.6,'133052')
        for u in (-19,19):
            bolt(c,u,-95)
        y=-98.1+flap*2.7
        for u in (-11,11):
            _box(c,u-1.6,y-2.6,3.2,4.6,.6,navy)
        _box(c,-13,y-1.25,26,2.5,.95,_grad(y-1.25,y+1.25,'f4f6ee','8797ac'),navy,.4)
