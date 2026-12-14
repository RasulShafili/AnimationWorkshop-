"""Continuous run, length in metres including both end posts."""
from math import ceil
from ..core import _save,_grad,_shape,_box,_line,_oval
from ._forms import frame

def dimensions(length=3.2):
    if length<.35:
        raise ValueError('Two posts and a picket require at least 0.35 m')
    n=ceil((length-.12)/1.65)
    posts=tuple(((length-.12)*(j/n-.5),0) for j in range(n+1))
    return (length,1.16),{'posts':posts}

size,contacts=dimensions()
meta=dict(name='fence',size_m=size,contacts=contacts,views=('side',),
          animatable={'length':'metres >= 0.35'})
edge='975936'

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    length=(state or {}).get('length',3.2)
    posts=[100*a for a,_ in dimensions(length)[1]['posts']]
    with frame(c,x,ground_y,px_per_m,facing):
        for y in (-87,-32):
            _box(c,posts[0],y,posts[-1]*2,10,.4,_grad(y,y+10,'c38550','a1603d'),edge,.43)
            _line(c,[(posts[0],y+.7),(posts[-1],y+.7)],'f2bb79',.8)
        for left,right in zip(posts,posts[1:]):
            gap=right-left-10
            n=max(1,round(gap/14))
            pitch=gap/n
            for j in range(n):
                with _save(c):
                    c.translate(left+5+pitch*(j+.5),0)
                    c.scale(min(1,pitch/13),1)
                    _shape(c,[(-5,-4),(-5,-98),(0,-105),(5,-98),(5,-4)],
                           _grad(-102,-4,'f8cd87','db9154'),edge,.42)
                    _shape(c,[(0,-104.6),(4.8,-98),(4.8,-4.2),(3.3,-4.2),(3.3,-97)],'bd7749')
                    _line(c,[(-4,-6),(-4,-97),(-.4,-102.5)],'ffe3aa',.67)
                    a=-50-(j*11)%21
                    _line(c,[(-2,a-10),(-2,a-6,-3,a+4,-2,a+11)],'c77d4777',.43)
                    if j%3==1:
                        _oval(c,.35,a,1,2.4,'c5854e')
                        _oval(c,.35,a,.42,1.4,'a96840')
                    for y in (-82,-27):
                        _oval(c,0,y,.91,.91,'877568','945635',.23)
                        _oval(c,-.18,y-.27,.47,.34,'eee2cc')
        for a in posts:
            _box(c,a-5,-109,10,108.75,.25,_grad(-109,0,'eab273','c67846'),edge,.46)
            _box(c,a+2.4,-109,2.35,108.7,0,'b96c40')
            _line(c,[(a-4,-105),(a-4,-2)],'ffce87',.75)
            _box(c,a-5,-109,10,3,0,'9f5936')
            _box(c,a-6,-111,12,3,.5,'dd9154',edge,.46)
            _shape(c,[(a-6,-111),(a,-115.8),(a+6,-111)],'ffd598',edge,.45)
