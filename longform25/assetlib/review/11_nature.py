"""From assetlib run PYTHONPATH=../.. python3 -B review/11_nature.py."""
from pathlib import Path
import cairo
from longform25.assetlib.core import _box,_grad,_line
from longform25.assetlib.review import _silhouette
from longform25.assetlib.nature import tree,bush,flowers,grass_patch,rocks,fence,picnic_table,clouds

def sheet():
    global surface,c
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(surface)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    _box(c,0,0,1920,1080,0,'fffaf2')

def floor(top,base,end,depth=24):
    _box(c,0,top,1920,base-top-depth,0,_grad(top,base,'c7dce4','f8f5e9'))
    _box(c,0,base-depth,1920,end-base+depth,0,_grad(base-depth,end,'d6cabe','eee6da'))
    _line(c,[(0,base-depth),(1920,base-depth)],'bdb3ad',1.4)

def people(x,y,s):
    _silhouette(c,x,y,1.45*s,True)
    _silhouette(c,x+.76*s,y,1.75*s,False)

def save(letter):
    surface.write_to_png(str(Path(__file__).with_name('11_nature_'+letter+'.png')))

sheet()
floor(0,744,774)
floor(781,1057,1080)
for x,k,s in [(328,'round',136),(894,'pine',113),(1570,'palm',121)]:
    tree.draw(c,x,744,s,state={'kind':k})
    people(x+(254 if k=="pine" else 130),744,s)
    tree.draw(c,x,1057,43,-1,{'kind':k})
    people(x+122,1057,43)
save('a')

sheet()
for top,y,end in [(0,488,535),(542,1029,1080)]:
    floor(top,y,end)
bush.draw(c,465,488,466)
rocks.draw(c,1430,488,508)
flowers.draw(c,465,1029,535)
grass_patch.draw(c,1430,1029,685)
save('b')

sheet()
for i,k in enumerate(clouds.sizes):
    top=i*362
    _box(c,0,top,1920,356,0,_grad(top,top+356,'8ebbd5','c5e2ed'))
    for x,d in [(478,1),(1442,-1)]:
        clouds.draw(c,x,top+177+clouds.sizes[k][1]*3.8,7.6,d,{'shape':k})
save('c')

sheet()
floor(0,592,642,72)
floor(649,1047,1080)
people(841,592,318)
people(899,1047,212)
for d in (1,-1):
    picnic_table.draw(c,960-d*654,592,318,d)
    fence.draw(c,960-d*550,1047,212,d,{'length':3.4 if d==1 else 3.1})
save('d')
