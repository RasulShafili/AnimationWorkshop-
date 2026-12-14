from math import tau
from ..core import _save,_line,_oval,_grad,_shape
from ._forms import frame,leaf
from .grass_patch import tuft

meta=dict(name='flowers',size_m=(1.6,.51),contacts={'roots':(0,0)},animatable={},views=('side',))

def bloom(c,x,y,r,tilt,tone):
    pale,base,edge=[('fffdf4','fff1d5','d6ad74'),('ffb89a','fa7561','cc514b'),
                    ('fff39a','ffbd42','e08a34')][tone]
    with _save(c):
        c.translate(x,y)
        c.rotate(tilt)
        c.scale(r,r*.91)
        for j in range(8):
            c.rotate(tau/8)
            _oval(c,0,-.59,.245,.43,_grad(-1,-.22,pale,base),edge,.029)
            _line(c,[(0,-.33),(0,-.57)],edge+'85',.04)
        _oval(c,0,0,.37,.36,_grad(-.35,.28,'ffdc5a','ed8b29'),'c67129',.038)
        _oval(c,-.09,-.12,.14,.07,'ffef8a')

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        for i in range(7):
            tuft(c,i*21-63,0,34,19+4*(i%3),(-1)**i,'83bf54','398455')
        for i,(a,h,r,t) in enumerate([(-65,25,6,2),(-47,37,8,1),(-31,29,7,0),
                 (-12,43,8.5,0),(10,32,7,2),(31,39,8,1),(52,32,7,0),
                 (68,22,5,2),(-54,17,5,0),(-17,21,6,2),(17,18,6,1),(45,15,5,1)]):
            d=(-1)**i
            stem=[(a+4*d,-1),(a+2*d,-h*.35,a+6*d,-h*.76,a,-h)]
            _line(c,stem,'42814b',1.5)
            _line(c,stem,'91bd55',.68)
            for q in [-1,1]:
                leaf(c,a+3.5*d,-h*(.37+.09*q),q*r*1.45,-r,3.7,'96cd5b','519f51')
            bloom(c,a,-h,r,d*.28,t)
        for i in range(8):
            tuft(c,i*19-66,0,26,9+3*(i%3),(-1)**i,'c5e96f','70ac4d')
