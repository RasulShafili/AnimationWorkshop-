"""Run from assetlib with python3 review/01_truckvars.py."""
import sys
from pathlib import Path
import cairo

out = Path(__file__).resolve().parent
sys.path.insert(0,str(out.parents[1]))
from assetlib.vehicles import ambulance, news_truck, fire_truck
from assetlib.review import _street, _silhouette
from assetlib.core import _box, _save


def sheet(asset,suffix,active):
    surface = cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c = cairo.Context(surface)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for row in (0,1):
        with _save(c):
            c.rectangle(0,row*540,1920,540)
            c.clip()
            c.translate(0,row*540)
            _street(c,.83,467,-70,520)
            scale = 90 if asset==news_truck else 94 if asset==ambulance else 105
            base = 490
            for x,h,child in [(900,1.45,True),(1004,1.75,False)]:
                _silhouette(c,x,base,h*scale,child)
            f = 1-2*row
            side_x = 375 if asset==ambulance and row else 441
            asset.draw(c,side_x,base,scale,f,active if row else {})
            opts = dict(view='3/4')
            if not row:
                opts.update(active)
            offset = 36 if asset==ambulance and not row else 0
            asset.draw(c,1464+offset-f*74*scale/100,base-14 if asset==news_truck else base-33,scale,f,opts)
    _box(c,0,537,1920,6,0,'fff7eb')
    surface.write_to_png(str(out/f'01_truckvars_{suffix}.png'))


if __name__=='__main__':
    sheet(news_truck,'a',dict(dish=1))
    sheet(fire_truck,'b',dict(lights_on=True))
    sheet(ambulance,'c',dict(lights_on=True,rear_doors=1))
