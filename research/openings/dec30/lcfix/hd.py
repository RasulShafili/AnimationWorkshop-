import sys,os
R='/home/rasul/Desktop/Animations/longform25';sys.path[:0]=[R+'/pipeline'];os.chdir(R)
from filmkit import film,core
film.load(R+'/lunchchef');core.registry()
import lc_kit as q,cairo
c=cairo.Context(cairo.ImageSurface(1,50,50))
for b in (0,.2,.45,.7,1.3,7.9):
    print(q.K.draw(c,'HEADMASTER',0,0,dict(q.C.pose('HEADMASTER',b,1,'laugh'),root_x=0,root_y=0,bob=0,lean=0,upright=True),b)['head'])
