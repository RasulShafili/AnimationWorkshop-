"""End elevation with receding planks. Anchor between near feet."""
from ..core import _shape,_line,_grad,_oval,_save
from ._forms import frame

meta=dict(name='picnic_table',size_m=(1.68,.76),projected_size_m=(2.12,.924),depth_m=1.83,views=('side',),
          contacts={'feet':((-.465,0),(.465,0)), 'seat_left':(-.70,.46),
                    'seat_right':(.70,.46),'table_top':(0,.76)},
          seat_height=.46,table_top=.76,animatable={})
edge='874931'

def bolt(c,x,y):
    _oval(c,x,y,1.5,1.5,'81432e')
    _oval(c,x,y-.2,1.22,1.22,_grad(y-1,y+1,'e9e8dc','797a81'),'625a59',.22)
    _line(c,[(x-.49,y-.2),(x+.34,y-.67)],'736968',.28)

def beam(c,x,y,w,h):
    _shape(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],
           _grad(y,y+h,'ca7846','a85737'),edge,.38)
    _line(c,[(x+1,y+h-1),(x+w-1,y+h-1)],'de8950',.42)

def trestle(c,near):
    for d in (-1,1):
        a,b=46.5*d,21*d
        _shape(c,[(a+5,-.2),(a+6.6,-.9),(b+6.6,-72),(b+5,-71)],'86432f',edge,.37)
        _shape(c,[(a-5,-.2),(a+5,-.2),(b+5,-72),(b-5,-72)],
               _grad(-71,0,'a95735','e09658' if near else 'bc6b43'),edge,.4)
        _line(c,[(a-4,-2),(b-4,-70)],'f6b673',.55)
        _line(c,[(a+2,-5),(a+2-8*d,-27)],'af6137',.48)
    beam(c,-31,-72,62,8)
    _shape(c,[(-81,-42),(81,-42),(74,-33),(-74,-33)],
           _grad(-42,-33,'bb613d','d88951'),edge,.4)
    _line(c,[(-78,-40),(78,-40)],'975033',1.2)
    _line(c,[(-73,-34),(73,-34)],'eda262',.55)
    for d in (-1,1):
        for a,b in [(21,-68),(32,-39),(36,-35.7)]:
            bolt(c,d*a,b)

def board(c,x,y,w,i):
    dx,dy=44,-18
    _shape(c,[(x+w,y),(x+w+dx,y+dy),(x+w+dx,y+dy+4),(x+w,y+4)],
           _grad(y+dy,y+4,'b5643a','9d5033'),edge,.37)
    _shape(c,[(x,y),(x+dx,y+dy),(x+w+dx,y+dy),(x+w,y)],
           _grad(y+dy,y,'e59859' if i%2 else 'eda566','ffd18a'),edge,.41)
    _line(c,[(x+1.4,y-.24),(x+dx+.5,y+dy+.25)],'ffe1a1',.55)
    _shape(c,[(x,y),(x+w,y),(x+w,y+3.9),(x,y+3.9)],'da8248',edge,.4)
    _line(c,[(x+.5,y+.56),(x+w-.5,y+.56)],'ffc071',.51)
    for t in (.09,.91):
        _oval(c,x+w*.5+t*dx,y+t*dy,.87,.43,'78635a')
    _line(c,[(x+13,y-4),(x+23,y-8,x+25,y-7.6,x+31,y-11)],'bf723e88',.39)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        with _save(c):
            c.translate(36,-14.73)
            trestle(c,False)
        # Long stretcher and diagonal knee braces
        _shape(c,[(0,-40),(36,-54.73),(36,-48),(0,-33)],'985138',edge,.4)
        for a,b in [(0,18),(36,18)]:
            _shape(c,[(a-3,-39-a*.409),(a+3,-39-a*.409),
                      (b+3,-72-b*.409),(b-3,-72-b*.409)],'bd7046',edge,.4)
        trestle(c,True)
        c.translate(-4,1.64)
        for i,a in enumerate((-84,-69.7,56,70.3)):
            board(c,a,-46,13.7,i)
        for i in range(5):
            board(c,-37+14.9*i,-76,14.4,i)
