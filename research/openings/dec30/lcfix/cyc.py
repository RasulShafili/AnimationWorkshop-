"""worm cycle alone, 8 phases"""
import sys,os
R='/home/rasul/Desktop/Animations/longform25';D=os.path.dirname(os.path.abspath(__file__))
sys.path[:0]=[R+'/pipeline'];os.chdir(R)
from filmkit import film,core
film.load(R+'/lunchchef');core.registry()
import lc_kit as q,cairo
s=cairo.ImageSurface(1,1600,760);c=cairo.Context(s);c.set_source_rgb(.75,.7,.68);c.paint()
for i in range(8):
    c.save();c.translate(210+i%4*400,330+i//4*370);c.scale(.82,.82);q.worm_man(c,i/8,float(sys.argv[1]) if len(sys.argv)>1 else 0);c.restore()
s.write_to_png(D+'/cyc.png')
