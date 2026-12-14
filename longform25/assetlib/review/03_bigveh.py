"""Run with python3 -B review/03_bigveh.py from assetlib."""
from pathlib import Path
import sys
import cairo
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parents[1]))
from assetlib.review import _street,_silhouette
from assetlib.core import _save,_box
from assetlib.vehicles import school_bus,city_bus,van

def start():
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(surface)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    return surface,c

def people(c,x,y,p):
    _silhouette(c,x,y,p*1.45,True)
    _silhouette(c,x+p*.84,y,p*1.75,False)

for suffix,m in zip('abc',(school_bus,city_bus,van)):
    if '--riders-only' in sys.argv:
        break
    surface,c=start()
    for i in range(2):
        with _save(c):
            c.rectangle(0,540*i,1920,540)
            c.clip()
            y=496+i*496
            p=([205,163] if m==van else [131,102])[i]
            _street(c,1.31,y,-45,530+i*526)
            x=([802,946] if m==van else [820,902])[i]
            m.draw(c,x,y,p,1-2*i,dict(view=['side','3/4'][i],door_open=i,
                   kids=True,stop_arm=i,lights_on=i))
            people(c,1540 if m==van else 1700,y,p)
    _box(c,0,537,1920,6,0,'fffbee')
    surface.write_to_png(str(out/f'03_bigveh_{suffix}.png'))

from assetlib.vehicles import bicycle,motorbike
from riders import rider

surface,c=start()
for i,size in enumerate(('adult','kid')):
    with _save(c):
        c.rectangle(0,i*540,1920,540)
        c.clip()
        p=232 if size=="adult" else 268
        y=490+i*540
        _street(c,1.35,y,-85,y+33)
        people(c,1563,y,p)
        bicycle.draw(c,253,y,p,1,dict(size=size,pedal_angle=.35))
        for x,d,a in [(741,1,.60),(1227,-1,3.55)]:
            rider(c,bicycle,x,y,p,d,dict(size=size,pedal_angle=a))
_box(c,0,537,1920,6,0,'fffbee')
surface.write_to_png(str(out/'03_bigveh_d.png'))

surface,c=start()
_street(c,2.08,936,-85,1037)
people(c,817,936,330)
motorbike.draw(c,365,936,330,state=dict(stand=True))
rider(c,motorbike,1555,936,330,-1,dict(lights_on=True))
surface.write_to_png(str(out/'03_bigveh_e.png'))
