import cairo
from ..core import _box, _grad, _save
from ._metal import frame, pole, tube, bolt, label

meta=dict(name='Street sign',size_m=(.95,2.86),anchor='pole base',views=('side',),
          contacts={'base':(0,0),'plate':(0,2.62),'cross_plate':(0,2.28)},
          animatable={'text':'MAIN ST','blades':(1,2),'cross_text':'OAK AVE'})

def blade(c,facing,text,y,width,rise):
    # Orthographic projection of a 95 cm blade about its centre clamp.
    with _save(c):
        c.translate(0,y)
        c.transform(cairo.Matrix(width,rise,0,1,0,0))
        _box(c,-47.1,-13,94.2,26,2.2,_grad(-13,13,'34a57f','087164'),'195953',.8)
        _box(c,-45,-11,90,22,1.4,'ffffff00','fffde9',.85)
        for d in (-1,1):
            bolt(c,42*d,0,.9)
        label(c,facing,text,0,0,min(77,11*len(text)),12)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    state=state or {}
    crossed=state.get('blades',1)==2
    with frame(c,x,ground_y,px_per_m,facing):
        pole(c,283,7)
        tube(c,-5,-285.6,10,6,2)
        for y in (-262,-228) if crossed else (-262,):
            tube(c,-5,y-16,10,32,1)
        if crossed:
            blade(c,facing,str(state.get('cross_text','OAK AVE')).strip(),-228,.48,.0877)
        blade(c,facing,str(state.get('text','MAIN ST')).strip(),-262,
              .877 if crossed else 1,-.048 if crossed else 0)
