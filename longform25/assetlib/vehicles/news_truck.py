"""City News outside broadcast unit. Dish travel raises the mast and tilts the reflector."""
from ..core import _save, _grad, _line, _shape, _box, _oval
from ._fleet import BLUE, EDGE, WHITE, STEEL, metadata, shell, label, latch, draw_truck

meta = metadata('CITY NEWS 7',3.79,{'studio_door':(.24,1.03),'dish_base':(-2.28,3.04)},
                dish=(0.,1.))
meta['deployed_height_m'] = 4.94


def _logo(c,f,x,y,k):
    with _save(c):
        c.translate(x,y)
        c.scale(k*f,k)
        _oval(c,0,0,50,50,'103977',WHITE,4)
        _oval(c,0,0,46,46,_grad(-46,46,'39baf1','1857b9','112a67'))
        _shape(c,[(-31,-30),(30,-30),(30,-17),(0,32),(-22,32),(9,-13),(-31,-13)],WHITE)
        _line(c,[(-55,22),(-49,47,60,-3,55,-18)],'ffbd46',5)


def _body(c,v,f,s):
    shell(c,v,-304)
    with v.plane(c,-6):
        _shape(c,[(17,-253),(180,-228,344,-284,485,-254),(485,-119),(17,-119)],
               _grad(-254,-119,'237bd0','134b9b','102f69'))
        _shape(c,[(17,-161),(163,-101,318,-193,485,-157),(485,-147),
                  (318,-181,163,-83,17,-146)],'40c2ec')
        _line(c,[(18,-166),(163,-106,318,-198,484,-162)],'fffaf0',2.6)
        _logo(c,f,86 if f==1 else 299,-208,1.02)
        tx = 153 if f==1 else 43
        label(c,f,'CITY',tx,-283,94,25,BLUE)
        label(c,f,'NEWS',tx,-232,184,49,WHITE)
        for x in (32,169):
            _box(c,x,-139,121,21,3,'244579','102958')
            for i in range(3):
                _line(c,[(x+6,-134+5*i),(x+115,-134+5*i)],'7899be',2)
        _box(c,360,-284,111,168,5,'102e5a')
        with _save(c):
            c.rectangle(363,-281,105,162)
            c.clip()
            _box(c,363,-281,105,162,4,_grad(-281,-119,'ffffff','c0d3e7'))
            _box(c,363,-253,105,100,0,BLUE)
            _box(c,363,-151,105,7,0,'42c4ed')
        _box(c,375,-268,81,64,8,'293f60',EDGE,2)
        _box(c,379,-264,73,56,5,_grad(-264,-208,'244568','81bfd1'))
        _shape(c,[(407,-263),(423,-263),(396,-209),(380,-209)],'ffffff50')
        _shape(c,[(433,-263),(440,-263),(413,-209),(406,-209)],'ffffff50')
        latch(c,384,-180)
        for y in (-257,-139):
            _box(c,463,y,11,12,2,'bccbd9',EDGE)
            _line(c,[(468,y+1),(468,y+11)],WHITE,2)
    t = max(0,min(1,s.get('dish',0)))
    with v.plane(c,78):
        _box(c,310,-330,121,26,6,_grad(-330,-304,*STEEL),EDGE)
        for x in range(324,420,8):
            _line(c,[(x,-323),(x,-311)],EDGE,3)
        _box(c,101,-315,92,11,3,EDGE,'394659')
        cy = -327-95*t
        for i,w in enumerate((32,24,16)):
            y = -322-(i+1)*95*t/3
            _box(c,147-w/2,y,w,-313-y,2,'a3b2c4',EDGE)
            _box(c,150-w/2,y,4,-313-y,1,WHITE)
        for i in range(3):
            _box(c,129+4*i,-322-(i+1)*95*t/3,36-8*i,6,2,EDGE)
        _line(c,[(147,cy),(147,cy+9)],EDGE,12)
        with _save(c):
            c.translate(147,cy)
            c.rotate(-1.02*t)
            _shape(c,[(-69,-23),(-44,11,44,11,69,-23)],_grad(-23,3,'e3edf5','859ab2'),EDGE,1.5)
            _oval(c,0,-23,69,9,'f8fcff',EDGE,1.3)
            _oval(c,0,-23,63,6,'c2d4e3')
            for x in (-48,48):
                _line(c,[(x,-22),(0,-45)],EDGE,3)
            _box(c,-10,-51,20,12,3,BLUE,'203b5a')
            _box(c,-6,-49,12,3,1,'6ed5ff')
            _oval(c,0,0,10,10,EDGE,'374259')
            _oval(c,0,0,5,5,'d6dee8')


def _badge(c,f):
    _box(c,524,-138,109,23,1,BLUE)
    _logo(c,f,581,-127,.34)


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    draw_truck(c,x,ground_y,px_per_m,facing,state,_body,_badge,'news')
