"""Skid-mounted Type II striped barricade in broadside elevation."""
import cairo
from ..core import _box, _save, _shape, _line, _grad, _oval
from ._metal import frame, tube, bolt, iron, edge

meta=dict(name='Construction barrier',size_m=(1.8,1.16),depth_m=.56,anchor='feet centre',
          views=('side',),contacts={'feet':((-.655,0),(.655,0)),
          'rail_top':(0,.97),'lamp':(-.78,1.08)},animatable={'lit':(False,True)})


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        for u in (-78,78):
            with _save(c):
                c.translate(u,0)
                c.scale(1 if u>0 else -1,1)
                # Show the depth of the rubber skid with a shallow oblique top.
                _shape(c,[(-20,-5),(-4,-12),(11,-12),(-5,-5)],
                       '888d9b',edge,.55)
                _shape(c,[(-5,-5),(11,-12),(11,-7),(-5,-.3)],
                       '404554',edge,.55)
                _box(c,-20,-5,15,4.7,.6,_grad(-5,0,'696e7d','383b4a'),edge,.6)
                tube(c,-4,-99,8,92,1)
                _line(c,[(-2,-97),(-2,-10)],'f7f8eb',.55)
                _shape(c,[(-14,-6),(-4,-17),(-4,-7)],'a6afbd',edge,.45)
                _box(c,-5,-11,10,4,1,'70798c',edge,.5)
                for y in (-94,-66,-16,-9):
                    bolt(c,0,y,1)
        for y in (-97,-54):
            _box(c,-89.6,y,179.2,27,1.5,_grad(y,y+27,'fcfbeb','c8c9cc'),'85828a',.75)
            with _save(c):
                c.rectangle(-89,y+1,178,24)
                c.clip()
                for u in range(-105,100,32):
                    _shape(c,[(u,y),(u+16,y),(u-10,y+26),(u-26,y+26)],
                           _grad(y,y+26,'ff9132','f6581a'))
            _line(c,[(-88,y+1),(88,y+1)],'fff8d5',.7)
            for u in (-78,78):
                for v in (5,21):
                    bolt(c,u,y+v,1.27)
        tube(c,-81,-106,6,8,1,iron)
        _box(c,-84,-101,12,5,1,'f4a329','a55223',.6)
        bolt(c,-78,-98.4)
        lit=(state or {}).get('lit',False)
        if lit:
            halo=cairo.RadialGradient(-78,-108,4,-78,-108,15)
            halo.add_color_stop_rgba(0,1,.78,.12,.86)
            halo.add_color_stop_rgba(.48,1,.67,.08,.36)
            halo.add_color_stop_rgba(1,1,.57,0,0)
            _oval(c,-78,-108,15,15,halo)
        for r,col in [(7.7,'ffb024'),(6.3,'d86517'),(5.5,'ff9720'),(4,'ffd550' if lit else 'e87918')]:
            _oval(c,-78,-108,r,r,col,'b9541c',.5)
        _oval(c,-78,-108,2.6,2.6,'fffcdc' if lit else 'ffb937')
        _line(c,[(-82,-109),(-81,-111,-80,-112,-78,-112)],'fff5ae',.75)
