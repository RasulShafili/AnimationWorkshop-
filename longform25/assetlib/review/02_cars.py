"""Run from assetlib with python3 -B review/02_cars.py."""
import sys
from pathlib import Path
import cairo
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parents[1]))
from assetlib.vehicles import sedan,taxi,police_car,suv,pickup
from assetlib.review import _street,_silhouette
from assetlib.core import _box,_save

for suffix,model in zip('abcde',(sedan,taxi,police_car,suv,pickup)):
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(surface)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    L=model.meta['size_m'][0]
    _street(c,1.22,531,-74,569)
    scale=min(1390/L,265)
    model.draw(c,758,531,scale,state=dict(driver=True,lights_on=True))
    for x,h in [(1570,1.45),(1770,1.75)]:
        _silhouette(c,x,531,scale*h,h<1.5)
    with _save(c):
        c.rectangle(0,602,1920,478)
        c.clip()
        _street(c,.83,995,-56,1050)
        model.draw(c,377,987,855/(.8*L+1.2),state=dict(view='3/4',colour='red',wheel_angle=.48))
        model.draw(c,1437,982,891/L,-1,dict(colour='silver',doors=1,driver=True,lights_on=True))
    _box(c,0,596,1920,6,0,'fff8ee')
    surface.write_to_png(str(out/f'02_cars_{suffix}.png'))

# Additional check of the moving door from the opposite 3/4 angle.
surface=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
c=cairo.Context(surface)
c.set_line_join(cairo.LINE_JOIN_ROUND)
c.set_line_cap(cairo.LINE_CAP_ROUND)
for row,models in enumerate(((sedan,taxi),(police_car,suv),(pickup,sedan))):
    with _save(c):
        c.translate(0,row*360)
        c.rectangle(0,0,1920,360)
        c.clip()
        _street(c,.61,303,-50,347)
        for j,model in enumerate(models):
            x=j*960+455
            ppm=126 if model==pickup else 134
            model.draw(c,x,293,ppm,-1,dict(view='3/4',driver=True,lights_on=True,
                      doors=.5 if row==2 and j else 1,colour='silver' if row==2 else 'blue'))
            _silhouette(c,x+325,305,ppm*1.45,True)
            _silhouette(c,x+426,305,ppm*1.75,False)
        _box(c,0,356,1920,4,0,'fff8ee')
surface.write_to_png(str(out/'02_cars_detail.png'))
