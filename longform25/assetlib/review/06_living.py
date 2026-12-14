"""Run from assetlib with PYTHONPATH=.. python3 review/06_living.py."""
import cairo
from assetlib.home import sofa,armchair,coffee_table,tv_stand,bookshelf,floor_lamp,rug,window
from assetlib.core import _box,_grad,_line
from assetlib.review import _silhouette

def room(p,base,wall,people,night=False):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(s)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    _box(c,0,0,1920,1080,0,_grad(0,wall,*("9394a8","cec9ce") if night else ("d7d9dc","f3ede5")))
    _box(c,0,wall-35,1920,35,0,_grad(wall-35,wall,"fffbef","e2d6cb"),"b8aead",2)
    _box(c,0,wall,1920,1080-wall,0,_grad(wall,1080,"c8bcb4","e7d9c8"))
    for a in range(wall,1080,97):
        _line(c,[(0,a),(1920,a)],"b7aba672",1.6)
    scale_people(c,base,p,people)
    return c

def scale_people(c,base,p,people):
    for i,x in enumerate(people):
        _silhouette(c,x,base,p*(1.75 if i else 1.45),not i)

def output(c,letter):
    c.get_target().write_to_png('review/06_living_'+letter+'.png')

c=room(476,1020,376,(1360,1720))
for d in (1,-1):
    sofa.draw(c,597-285*d,486,476,d)
sofa.draw(c,615,1020,476,1,{"view":"3/4"})
output(c,'a')
c=room(440,1020,390,(1370,1725))
for d in (1,-1):
    armchair.draw(c,605-300*d,490,440,d)
    armchair.draw(c,605-300*d,1020,440,d,{"view":"3/4"})
output(c,'b')
c=room(440,1000,321,(1480,1760))
for d in (1,-1):
    coffee_table.draw(c,671-303*d,390,440,d)
rug.draw(c,650,735,440)
for d in (1,-1):
    rug.draw(c,674+126*d,935-65*d,440,d,{"view":"3/4"})
output(c,'c')
c=room(382,845,705,(1500,1770))
for d in (1,-1):
    tv_stand.draw(c,695-344*d,845,382,d,{"on":d<0,"image":"coast"})
output(c,'d')
c=room(470,1020,935,(),True)
lit={"on":True,"glow_separate":True}
floor_lamp.draw_glow(c,1064,1020,470,-1,lit)
scale_people(c,1020,470,(1400,1750))
bookshelf.draw(c,283,1020,470)
for d in (1,-1):
    floor_lamp.draw(c,895-169*d,1020,470,d,lit if d<0 else {})
output(c,'e')
c=room(331,950,910,(1530,1780))
for d in (1,-1):
    window.draw(c,715-355*d,950,331,d,{"time":"day" if d>0 else "night","curtains":1 if d>0 else .64})
output(c,'f')
