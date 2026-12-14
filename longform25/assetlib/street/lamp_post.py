import cairo
from ..core import _box, _line, _oval, _shape, _grad
from ._metal import frame, pole, tube, bolt, edge, iron

meta = dict(name='Lamp post',size_m=(2.28,5.18),anchor='pole base',
            views=('side',),contacts={'base':(0,0),'lamp':(1.58,4.96)},
            animatable={'on':(0.,1.)})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    on = max(0,min(1,float((state or {}).get('on',0))))
    with frame(c,x,ground_y,px_per_m,facing):
        pole(c,443,14)
        arm=[(0,-431),(0,-504,74,-506,125,-506)]
        for col,w in [(edge,15),('768295',13),('b5c2cb',8)]:
            _line(c,arm,col,w)
        _line(c,[(-3,-431),(-3,-507,74,-509,125,-509)],'edf2ee',2)
        tube(c,-9,-446,18,21,2,iron)
        for y in (-441,-430):
            bolt(c,0,y,1.6)
        tube(c,105,-514,15,17,2,iron)
        _shape(c,[(124,-502),(131,-476,191,-478,198,-502)],
               _grad(-502,-481,'99acb8','f6f4de'),edge,1)
        if on:
            glow=cairo.RadialGradient(160,-493,4,160,-493,108)
            for pos,a in [(0,1),(.34,.68),(1,0)]:
                glow.add_color_stop_rgba(pos,1,.86,.42,a*on)
            _oval(c,160,-493,109,109,glow)
            _shape(c,[(124,-502),(131,-476,191,-478,198,-502)],'fffcdc%02x'%round(on*255))
        _shape(c,[(114,-513),(134,-520,188,-519,201,-510),(207,-506,207,-499,201,-498),
                  (121,-498),(113,-498,110,-506,114,-513)],_grad(-518,-498,'9dabb9','45526a'),edge,1)
        _line(c,[(118,-511),(145,-517,186,-515,197,-509)],'d6dfdf',1.8)
        _line(c,[(120,-501),(202,-501)],'333c51',2)
        for i in range(5):
            _line(c,[(124+i*5,-508),(126+i*5,-505)],edge,1.8)
