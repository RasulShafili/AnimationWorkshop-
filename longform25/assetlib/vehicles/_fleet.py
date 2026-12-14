"""Common bodywork in the approved truck's centimetre coordinates."""
import cairo
from . import box_truck as truck
from ..core import _save, _box, _grad, _line, _oval, _word, _rgb

EDGE = '596578'
WHITE = 'fffefa'
RED = 'cf2737'
BLUE = '164a95'
STEEL = ('fafafa','cbd2db','909dad')


def metadata(name, height, contacts, **parts):
    base = truck.meta
    return dict(base, name=name, size_m=(7.5,height), views=('side','3/4'),
                contacts={k:v for k,v in base['contacts'].items() if k!='rear_door'} | contacts,
                animatable=base['animatable'] | parts)


def label(c,facing,text,x,y,w,h,color):
    with _save(c):
        c.translate(x + (w if facing < 0 else 0), y)
        c.scale(facing,1)
        _word(c,text,0,0,w,h,color)


# Filter only enamel colours as the imported cab paints them. Leave the
# approved drawing globals, glass, upholstery, driver and signals untouched.
class _Enamel:
    def __init__(self,c,fire):
        self.ctx = c
        self.colors = {}
        for group,light,red in [
            ('ff9c58 ffab5d ffbd78 ffa861 ff9f57 ffb566','ffffff','ff6651'),
            ('ef733d f88a47 f88a45 f98a45 e76632','e5eef4','e42936'),
            ('d65731 e06838 dc5b30 dc5a31 dd6b36 c85731','b7c7d6','ba192c'),
            ('b94629 c4492d b7462e b1472b b94b2b a6432c ae4528','91a5bb','971c32'),
            ('ffd28b ffce83 ffab68 ffab6e ffbe75 ffad65 ffd184 fa9755 fa9150 fa9155 f27a42','ffffff','ff9180'),
            ('93432e 943f2b a74628 9f412b 703f36 813a2b c5502d af4627 bc4b2c 904330 8f3b27 833e34 b85b35 c75830 c1512a 8f3827 814438 873629 893a2e 813c2c','59697e','882039'),
            ('ffbc777c','ffffffaa','ffaaa07c')]:
            for col in group.split():
                self.colors[_rgb(col)] = _rgb(red if fire else light)

    def __getattr__(self,key):
        return getattr(self.ctx,key)

    def set_source_rgba(self,*rgba):
        self.ctx.set_source_rgba(*self.colors.get(rgba,rgba))

    def set_source(self,g):
        if isinstance(g,cairo.LinearGradient):
            tinted = cairo.LinearGradient(*g.get_linear_points())
            for pos,*rgba in g.get_color_stops_rgba():
                tinted.add_color_stop_rgba(pos,*self.colors.get(tuple(rgba),rgba))
            g = tinted
        self.ctx.set_source(g)


def shell(c,v,top,fire=False):
    trim = '842339' if fire else EDGE
    paint = ('ff5949','e12a35','ac172e') if fire else ('ffffff','f5f9fc','c9d7e4')
    if v.three:
        v.strip(c,(6,top),(497,top),-6,234,'dfe6eb',EDGE)
        for x in range(64,496,72):
            _line(c,[v.point(x,top,0),v.point(x,top,230)],'acb9c6',1)
        with v.plane(c,front=497):
            _box(c,-6,top,240,-103-top,2,'a21e31' if fire else 'afc2d3',trim)
            for z in (2,48,94,140,186,228):
                _line(c,[(z,top+6),(z,-110)],trim+'66',2)
                _line(c,[(z+2,top+6),(z+2,-110)],'ffffff65',2)
            _box(c,-6,top,240,7,1,'c1cad4',EDGE)
            for z in (10,217):
                truck._marker(c,z,top+13)
    with v.plane(c,-6):
        _box(c,6,top,491,-103-top,4,_grad(top,-103,*paint),trim,1.4)
        for x in (5,485):
            _box(c,x,top+3,12,-112-top,1,'c3ccd6',EDGE)
            _box(c,x+2,top+4,3,-115-top,1,WHITE)
            for y in range(top+16,-116,33):
                truck._bolt(c,x+7,y,1.3)
        for y,h in ((top,8),(-114,11)):
            _box(c,4,y,494,h,2,_grad(y,y+h,*STEEL),EDGE)
        for x in range(25,480,32):
            truck._bolt(c,x,top+4)
        for x in range(27,470,64):
            _box(c,x,-111,56,5,1,WHITE,EDGE,.6)
            _box(c,x,-111,28,5,1,'dd4238')
        for x in (32,467):
            if not fire:
                truck._marker(c,x,top+14,x==32)
        _box(c,2,-157,7,30,2,'892139','66273b')
        for i,col in enumerate(('ff5944','ffb435','fff5dd')):
            _box(c,3,-155+i*9,5,7,1,col)


def latch(c,x,y):
    _box(c,x-10,y-5,20,10,2,'667182','42495c')
    _box(c,x-8,y-4,16,5,1,_grad(y-4,y+1,*STEEL),EDGE,.7)
    _oval(c,x,y+2.6,1,1,WHITE)


def lamp(c,x,y,w,h,on):
    _box(c,x,y,w,h,3,'493b4d','533347')
    colors = ('ffcd77','ff5333','f51e26') if on else ('ff7773','cf2637','971631')
    _box(c,x+2,y+2,w-4,h-4,2,_grad(y,y+h,*colors))
    _box(c,x+4,y+3,w-8,2,1,'ffe3d8')
    if on:
        _box(c,x+5,y+h*.38,w-10,h*.36,1,'fffdd3')


def bar(c,v,on):
    if v.three:
        v.strip(c,(547,-287),(591,-287),22,206,'f68c85','883648')
        with v.plane(c,front=591):
            for z in (39,167):
                _box(c,z,-274,16,10,1,EDGE)
            _box(c,22,-287,184,17,2,'4b5060','384357')
            for i in range(6):
                z = 23+30.4*i
                if i in (1,4):
                    _box(c,z,-286,30,13,2,WHITE if on else 'dce8ee',EDGE)
                else:
                    lamp(c,z,-287,30,16,on)
    with v.plane(c,22):
        _box(c,554,-273,30,9,2,EDGE)
        _box(c,547,-276,44,6,1,'394258')
        lamp(c,547,-287,44,16,on)


def draw_truck(c,x,ground_y,ppm,facing,state,body,badge,kind):
    s = state or {}
    view = s.get('view','side')
    if facing not in (-1,1) or ppm<=0 or view not in ('side','3/4'):
        raise ValueError('Expected positive scale, facing ±1 and side or 3/4')
    v = truck._View(view=='3/4',max(0,min(1,s.get('brake_dip',0))))
    angle = s.get('wheel_angle',0)
    driver = s.get('driver',False)
    on = s.get('lights_on',False)
    path = c.copy_path()
    c.new_path()
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*ppm/100,ppm/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_dash([])
        if v.three:
            for a in truck._AXLES[:2]:
                for z in (205,179):
                    truck._tyre(c,v,a,z,angle)
            truck._tyre(c,v,663,200,angle)
        truck._frame(c,v)
        body(c,v,facing,s)
        cab = _Enamel(c,kind=='fire')
        if v.three:
            truck._nose(cab,v,driver)
            if kind=='ems':
                with v.plane(c,front=738):
                    _box(c,23,-155,182,14,2,WHITE,EDGE,.7)
                    label(c,-facing,'AMBULANCE',30,-154,168,12,RED)
        truck._side_cab(cab,v,driver)
        with v.plane(c,7):
            badge(c,facing)
        if kind!='news':
            bar(c,v,on)
        for a in truck._AXLES:
            if v.three and a!=663:
                truck._tyre(c,v,a,26,angle)
            truck._tyre(c,v,a,0,angle,True)
        truck._bumper(c,v)
        if s.get('smoke'):
            truck._smoke(c,v,max(0,min(1,s['smoke'])))
    c.new_path()
    c.append_path(path)
