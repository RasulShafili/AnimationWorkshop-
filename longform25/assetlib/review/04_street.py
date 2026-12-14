"""Run with python3 -B longform25/assetlib/review/04_street.py."""
from pathlib import Path
import sys
import cairo
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from longform25.assetlib.review import _silhouette
from longform25.assetlib.core import _box, _grad, _line
from longform25.assetlib.street import (bench, bus_stop, lamp_post, traffic_light,
                                      street_sign, trash_bin, fire_hydrant, crosswalk)

def start():
    global c,s
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(s)
    _box(c,0,0,1920,1080,0,'fff7e8')

def floor(x,y,w,h,base,road_depth=None):
    curb=base-(road_depth if road_depth is not None else h*.08)
    _box(c,x,y,w,h,0,_grad(y,curb,'cad6dd','f1eae0'))
    _box(c,x,curb-22,w,22,0,_grad(curb-22,curb,'d7cbc0','baaeb0'))
    _box(c,x,curb,w,h+y-curb,0,_grad(curb,y+h,'9595a0','afadb5'))
    _line(c,[(x,curb),(x+w,curb)],'857f8b',2)

def pair(x,y,p):
    _silhouette(c,x,y,p*1.45,True)
    _silhouette(c,x+.75*p,y,p*1.75,False)

def finish(letter):
    s.write_to_png(str(Path(__file__).with_name('04_street_'+letter+'.png')))

start()
floor(0,0,817,1080,990)
for d,xx in [(1,65),(-1,752)]:
    lamp_post.draw(c,xx,990,153,d,{'on':int(d==1)})
pair(337,990,153)
floor(824,0,480,1080,990)
for i,col in enumerate(('red','yellow','green')):
    traffic_light.draw(c,908+i*156,990,265,(-1)**i,{'color':col})
floor(1311,0,609,1080,990)
street_sign.draw(c,1464,990,220)
street_sign.draw(c,1762,990,220,-1,{'text':'OAK AVE','blades':2,'cross_text':'MAIN ST'})
finish('a')

start()
floor(0,0,615,1080,970)
fire_hydrant.draw(c,307,970,1060)
floor(622,0,584,1080,970)
trash_bin.draw(c,914,970,840)
floor(1213,0,707,1080,970)
fire_hydrant.draw(c,1324,970,222,-1)
trash_bin.draw(c,1496,970,222,-1)
pair(1644,970,222)
finish('b')

start()
floor(0,0,1920,1080,972)
bench.draw(c,450,972,452)
bench.draw(c,1040,972,452,-1,{'view':'end'})
pair(1360,972,452)
finish('c')

start()
floor(0,0,1920,1080,977)
bus_stop.draw(c,692,977,300)
pair(1504,977,300)
finish('d')

start()
floor(0,0,950,665,616,288*7*.135)
crosswalk.draw(c,475,616,288)
floor(957,0,963,665,616,240*2.55*7/(2.35+7))
crosswalk.draw(c,1438,616,240,-1,{'view':'perspective'})
floor(0,672,1160,408,1042)
floor(1167,672,753,408,1042)
bus_stop.draw(c,305,1042,113,-1)
bench.draw(c,765,1042,113,-1)
pair(981,1042,113)
traffic_light.draw(c,1245,1042,98)
street_sign.draw(c,1410,1042,98)
pair(1560,1042,98)
finish('e')
