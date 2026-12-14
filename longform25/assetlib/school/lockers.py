from math import pi,cos,sin
from ..core import _save, _box, _line, _grad, _word, _oval, _shape
from ._parts import frame, bolt, slab

meta=dict(name="School lockers",size_m=(2.4,1.83),width_m=.48,
          contacts=dict(door=(.6,.95),hinge=(.8,.95),handle=(.49,1.)),
          animatable=dict(open=(0.,1.)))

def door(c,i,d,inside=False):
    _box(c,-39,-181,38,172,.6,_grad(-181,-9,'75c8ca','51a7b1','408797'),'255967',.55)
    _line(c,[(-38,-10),(-38,-180),(-2,-180)],'a3e3df',.62)
    _box(c,-3,-179,1.6,169,.5,'377883')
    for y in (-164,-159,-154,-149,-38,-33,-28,-23):
        _box(c,-32,y,24,2.6,1,'286272')
        _box(c,-32,y-.5,24,1.5,.7,'97d5d4')
    if inside:
        _box(c,-36,-173,3,154,.4,'397986','285966',.5)
        for y in (-169,-96,-22):
            bolt(c,-34.5,y)
    _box(c,-29,-177,18,8,1,'ebecda','426777',.5)
    with _save(c):
        c.translate(-20,-175.5)
        c.scale(-d if inside else d,1)
        _word(c,str(201+i if d>0 else 206-i),-5,0,10,5,'425063')
    for s in (-28,-12):
        bolt(c,s,-173,.6)
    _box(c,-36,-111,10,23,1.5,'c4d0d1','2c6371',.6)
    _box(c,-35,-109,8,14,1,'344955')
    _box(c,-34,-104,6,8,1,_grad(-104,-96,'f4f1de','8e999e'),'516172',.5)
    _oval(c,-31,-91.5,2.3,2.3,'5c6973','414b55',.5)
    _line(c,[(-31,-92.5),(-31,-90.5)],'ebe5cf',.7)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    angle=min(1,max(0,(state or {}).get('open',0)))*pi*.78
    with frame(c,x,ground_y,px_per_m,facing):
        _box(c,-118,-12,238,11.7,.6,'345969','254556',.55)
        _shape(c,[(120,-183),(130,-189),(130,-13),(120,-7)],'357886','245468',.6)
        _box(c,-120,-183,240,176,.6,'377e89','245663',.55)
        slab(c,-120,-183,240,1.5,10,6,('bee9e0','72babc','48919b','2b606f'))
        for i in range(6):
            with _save(c):
                c.translate(-80+40*i,0)
                if i!=4:
                    door(c,i,facing)
                else:
                    _box(c,-39,-181,38,172,0,_grad(-181,-9,'193e52','386779'),'21475a',.6)
                    _shape(c,[(-39,-181),(-31,-181),(-31,-15),(-39,-9)],'2c566b')
                    for y in (-144,-11):
                        slab(c,-39,y,35,2,3,4,('9ac3c7','588898','406a7a','284e62'))
                    _line(c,[(-18,-134),(-18,-124),(-18,-120,-12,-120,-12,-126)],'acc4c8',2)
                for y in (-170,-98,-26):
                    _box(c,-1.5,y,3,8,.7,'aac4c6','356475',.5)
                    _line(c,[(-1,y+4),(1,y+4)],'527481',.6)
        c.translate(80,0)
        a=cos(angle)
        if abs(a)>.025:
            import cairo
            with _save(c):
                c.transform(cairo.Matrix(a,-.15*sin(angle),0,1,0,0))
                door(c,4,facing,a<0)
        u=-38*a
        _box(c,u-1,-181+5.7*sin(angle),2,172,.35,'609fab','285968',.45)
