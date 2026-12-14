from ..core import _save, _box, _line, _shape, _grad, _oval
from ._metal import frame, bolt, tube, label, iron, edge
from .bench import plank, foot

meta=dict(name='Bus shelter',size_m=(3.8,3.11),depth_m=1.48,anchor='roof centre projected to ground',
          views=('side',),contacts={'seat':(-.38,.46),'sign':(1.48,2.815),
          'timetable':(1.05,1.48),'entrance':(.85,0)},animatable={})

def transit(c,d):
    _box(c,119,-272.5,58,58,6,_grad(-272,-215,'3776aa','244477'),'233d62',1)
    _box(c,121,-270.5,54,54,5,'ffffff00','fff6de',.85)
    for dx in (139,157):
        _box(c,dx-2.3,-243,4.6,7,1.5,'fff8e3')
        _box(c,148+(dx-148)*1.7-1.4,-256,2.8,7,1,'fff8e3')
    _box(c,134.5,-265,27,26.5,4,'fff8e3')
    _box(c,137,-259,22,12,2,'315985')
    _box(c,143,-263,10,2,.6,'315985')
    for dx in (139,157):
        _oval(c,dx,-242.8,1.8,1.8,'315985')
    label(c,d,'BUS',148,-226.5,22,9)

def schedule(c,d):
    _box(c,82,-181,46,66,2,'727f91',edge,.65)
    _box(c,84,-179,42,62,1,'fff9e4',edge,.4)
    _box(c,84,-179,42,13,1,'315985')
    label(c,d,'12',93,-172.5,9,6)
    label(c,d,'PARK',113,-172.5,17,5)
    pts=[(90,-159),(90,-150),(102,-138),(119,-138),(119,-125)]
    _line(c,pts,'d77137',1.8)
    for xx,yy in pts:
        _oval(c,xx,yy,1.7,1.7,'fffbea','b75732',.72)
    for xx,yy in [(96,-159),(96,-150),(88,-131),(88,-125)]:
        _line(c,[(xx,yy),(xx+13,yy)],'819099',1.4)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        for start in (-166,-54,58):
            _box(c,start,-215,108,201,0,_grad(-215,-14,'57869eba','b6e6e970','72aaba99'),'578095',.8)
            with _save(c):
                c.rectangle(start,-215,108,201)
                c.clip()
                for dx,w in [(46,24),(78,7),(137,14)]:
                    a=start+dx
                    _shape(c,[(a,-215),(a+w,-215),(a+w-84,-14),(a-84,-14)],'f1ffff55')
            for j in range(9):
                _box(c,start+6+j*11,-110,7,3,.6,'fffce3ca')
        for y in (-219,-19):
            _box(c,-169,y,338,6,1,_grad(y,y+6,'708398','3e485f'),edge,.7)
        for dx in (-168,-56,56,168):
            tube(c,dx-4,-222,8,219,.8,iron)
            _box(c,dx-7,-5,14,4.6,.8,'536175',edge,.75)
            for y in (-209,-16):
                bolt(c,dx,y,1.25)
            for s in (-1,1):
                bolt(c,dx+s*5,-3,1)
        for dx in (-116,40):
            tube(c,dx-3.3,-83,6.6,80.5,1,iron)
            foot(c,dx)
        for y,h in [(-86,11),(-73,11),(-50,4),(-46,6)]:
            plank(c,-137,y,198,h)
            for dx in (-116,40):
                bolt(c,dx,y+h/2,.95)
        schedule(c,facing)
        _box(c,-185,-230,370,16,2,_grad(-230,-214,'6b778b','343849'),edge,.8)
        _box(c,-189.5,-240,379,19,4,_grad(-240,-221,'ffc568','f38036'),'ae5126',1)
        _line(c,[(-186,-237),(186,-237)],'ffe5a3',1.4)
        _box(c,-187,-225,374,3,1,'d7612d')
        for dx in (-168,-56,56,168):
            bolt(c,dx,-230,1.15)
        tube(c,144,-256,8,16,1)
        tube(c,139,-244,18,4,1,iron)
        for dx in (142,154):
            bolt(c,dx,-242,.85)
        with _save(c):
            c.translate(0,-38)
            transit(c,facing)
