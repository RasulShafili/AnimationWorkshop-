"""Run from repository root with python3 -m longform25.assetlib._review13."""
from pathlib import Path
import sys
import cairo
from . import interact as it
from .home import sofa,armchair,chair,desk_chair,desk,dining_table,bed,fridge,wardrobe,door
from .school import bleachers,class_desk
from .nature import picnic_table
from .street import bench
from .props import phone,cup,coin,banknote,book,notebook,soccer_ball,backpack
from .vehicles import sedan,taxi,police_car,suv,pickup,box_truck,school_bus,city_bus
from .core import _box,_grad,_save
from .review import _silhouette
import autoqa

OUT=Path(__file__).parent/'review'
autoqa.watch(it.I)


def sample(c,fn,item,x,y,s,ch,d,**options):
    autoqa.begin(it._name(item))
    with _save(c):
        fn(item,c,x,y,s,ch,d,**options)
    for error in autoqa.end():
        if error[0] in ('HANDS_LOW','ELBOW'):
            raise AssertionError((item.__name__,ch,d,options,error))


def sheet(letter,fn,items):
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(sf)
    n=len(items)
    w=1920/n
    for col,(item,s,offset,opts) in enumerate(items):
        for i in range(2):
            d=1-2*i
            ch='BEN' if (i+col)%2==0 else 'DAD'
            with _save(c):
                c.translate(w*col,i*540)
                c.rectangle(0,0,w,540)
                c.clip()
                _box(c,0,0,w,540,0,_grad(0,480,'d0e0e2','f6eee1'))
                _box(c,0,450,w,90,0,_grad(450,540,'b4adb2','d6cbc2'))
                _box(c,0,429,w,21,0,'fff7ed','baa9a1',1)
                y=502
                stand=None
                if letter=='a':
                    s=245
                    offset=.39
                    stand=1.005
                if letter=='b':
                    s=232
                    offset={desk_chair:.08,class_desk:-.32,picnic_table:-.59,bleachers:.85}[item]
                    stand={desk_chair:-.63,class_desk:-.95,picnic_table:-1.235,bleachers:1.425}[item]
                if letter=='i':
                    s=270
                    stand=-.83
                    offset=.45 if opts.get('table') else 0
                if opts.get('sitting'):
                    s=218
                    offset=.34
                    stand=1.45
                if fn==it.drive:
                    y=270+(item.meta['contacts']['driver_seat'][1]+.52)*s
                if item==bleachers:
                    y+=.34*s
                if letter in ('n','o'):
                    h=1.45 if ch=='BEN' else 1.75
                    tx,ty=.232*h,.628*h
                    if item in (book,notebook): ty+=.065
                    if item==coin:
                        tx+=.043*h
                        ty+=.006*h
                    if item==phone: ty+=.045
                    if item==soccer_ball:
                        tx,ty=.202*h+.087,.56*h
                    elif item==backpack:
                        ty=.46*h-.19
                    center=w/2-d*(tx+offset)*s
                    y=270+ty*s
                elif letter=='p':
                    s=188
                    stand=1.04
                    center=w/2-d*1.065*s
                    for shift,ht in ((1.7,1.45),(2.375,1.75)):
                        _silhouette(c,center+d*(offset+shift)*s,y,s*ht,ht==1.45)
                elif letter in ('j','k'):
                    y=485
                    center=w/2-.7*s*d
                    for shift,ht in ((.44,1.45),(1.15,1.75)):
                        _silhouette(c,center+d*(item.meta['size_m'][0]/2+shift)*s,y,s*ht,ht==1.45)
                else:
                    center=w/2-d*offset*s
                sample(c,fn,item,center,y,s,ch,d,**opts)
                if stand is not None:
                    actor,h=it._actor(ch,None)
                    with _save(c):
                        c.translate(center+d*stand*s,502)
                        it._person(c,actor,h,s,d,0)
                _box(c,0,0,w,540,0,'ffffff00','fffaf2',5)
    sf.write_to_png(str(OUT/f'13_interact_{letter}.png'))


def run():
    jobs={
      'a':(it.sit_on,[(a,291,.11,{}) for a in (sofa,armchair,chair,bench)]),
      'b':(it.sit_on,[(desk_chair,292,.43,{'table':desk}),(class_desk,300,0,{}),
                     (picnic_table,295,-.27,{}),(bleachers,285,.46,{'row':1})]),
      'c':(it.lie_in_bed,[(bed,296,0,{}),(bed,296,0,{'arms_out':True}),(bed,275,0,{'sitting':True})]),
      'd':(it.open_door,[(door,219,.22,{'k':.62}),(fridge,253,-.17,{'k':.48}),
                         (wardrobe,232,0,{'k':.73}),(sedan,264,.23,{'k':.64})]),
      'e':(it.hold,[(a,271,.12,{}) for a in (phone,cup,book,notebook,coin)]),
      'f':(it.hold,[(a,271,.1,{}) for a in (banknote,soccer_ball,backpack)]+[(backpack,271,0,{'worn':True})]),
      'g':(it.drive,[(a,514,a.meta['contacts']['driver_seat'][0]+.085,{}) for a in (sedan,taxi,police_car,suv)]),
      'h':(it.drive,[(pickup,483,.64,{}),(box_truck,394,2,{}),(school_bus,355,3.3,{}),(city_bus,355,4.93,{})]),
      'j':(it.drive,[(sedan,144,0,{}),(pickup,134,0,{'passenger':True})]),
      'k':(it.drive,[(box_truck,101,0,{}),(school_bus,68,0,{'passenger':True})]),
      'l':(it.drive,[(sedan,514,.33,{'passenger':True}),(box_truck,398,2,{'passenger':True}),
                     (school_bus,454,.69,{'passenger':True}),(city_bus,348,1.38,{'passenger':True})]),
      'm':(it.open_door,[(door,217,-.15,{'k':1}),(fridge,244,.42,{'k':1}),
                         (wardrobe,228,-.08,{'k':1}),(sedan,260,.58,{'k':1})]),
      'n':(it.hold,[(phone,1740,0,{}),(cup,2540,.05,{}),(coin,5700,0,{}),(banknote,2010,.08,{})]),
      'o':(it.hold,[(book,1530,0,{}),(notebook,1510,.05,{}),(soccer_ball,1370,.017,{}),(backpack,920,0,{})]),
      'p':(it.sit_on,[(sofa,225,0,{}),(chair,225,0,{}),(class_desk,225,0,{})]),
      'i':(it.sit_on,[(chair,288,.78,{'table':dining_table}),(desk_chair,276,.06,{'state':{'height':1}})]),
    }
    for key in sys.argv[1:] or jobs:
        sheet(key,*jobs[key])

if __name__=='__main__':
    run()
