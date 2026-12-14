"""Execute directly with python3 -B review/05_shops.py from assetlib."""
import sys
from pathlib import Path
import cairo

out = Path(__file__).resolve().parent
sys.path.insert(0,str(out.parents[2]))
from longform25.assetlib.street import shop_front
from longform25.assetlib.core import _box, _grad, _line
from longform25.assetlib.review import _silhouette


def sheet(rows):
    global surface,c
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(surface)
    for y in range(0,1080,1080//rows):
        base=y+1080//rows-32
        _box(c,0,y,1920,base-y,0,_grad(y,base,'cfdee3','f3eee4'))
        _box(c,0,base,1920,32,0,_grad(base,base+32,'b7afb0','d7cccc'))
        for x in range(0,1921,240):
            _line(c,[(x,base),(x+(x-960)*.03,base+32)],'a69fa2',1)
        _line(c,[(0,base),(1920,base)],'958d96',2)


def save(s):
    surface.write_to_png(str(out/('05_shops_'+s+'.png')))


def people(x,y,p):
    _silhouette(c,x,y,p*1.45,True)
    _silhouette(c,x+.83*p,y,p*1.75,False)


for d,s in [(1,'a'),(-1,'b')]:
    sheet(2)
    for i,k in enumerate(shop_front.shops):
        x,y=400+i%2*960,508+i//2*540
        shop_front.draw(c,x,y,108,d,dict(kind=k,door=0 if d==1 else (1,.55,.8,.35)[i]))
        people(x+390,y,108)
    save(s)

from longform25.assetlib.street import mailbox, traffic_cone, barrier
sheet(1)
mailbox.draw(c,330,1048,810)
mailbox.draw(c,880,1048,810,-1,dict(flap=1))
mailbox.draw(c,1290,1048,330)
people(1510,1048,330)
save('c')
sheet(1)
traffic_cone.draw(c,390,1048,1370)
traffic_cone.draw(c,1070,1048,1370,-1)
for i,mod in enumerate((mailbox,traffic_cone)):
    mod.draw(c,1440+110*i,1048,190)
people(1660,1048,190)
save('d')
sheet(2)
for d,y in [(1,508),(-1,1048)]:
    barrier.draw(c,495,y,410,d,dict(lit=d==-1))
    barrier.draw(c,1210,y,256,d,dict(lit=d==-1))
    people(1550,y,256)
save('e')
