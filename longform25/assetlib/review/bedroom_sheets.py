"""Run from assetlib with python3 -B review/bedroom_sheets.py."""
import sys
from pathlib import Path
import cairo
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from longform25.assetlib.core import _box,_line,_grad,_oval,_shape
from longform25.assetlib.review import _silhouette
from longform25.assetlib.home import bed,wardrobe,desk,desk_chair,nightstand,door,potted_plant

def sheet():
    global surf,c
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(surf)
    _box(c,0,0,1920,1080,0,"fffaf1")

def room(x,y,w,h,g):
    _box(c,x,y,w,h,0,_grad(y,g,"d3dce0","f2eee6"))
    _box(c,x,g-58,w,58+h+y-g,0,_grad(g-58,g+90,"c9bbb4","e6dcd1"))
    _box(c,x,g-87,w,29,0,"fdf6e9","b1a3a0",1.5)
    _box(c,x,g-81,w,3,0,"e2d8cf")
    for i in range(x+76,x+w-36,170):
        _line(c,[(i,g-57),(i+29,y+h)],"b6a9a756",1.8)

def people(x,g,p):
    _silhouette(c,x,g,p*1.45,True)
    _silhouette(c,x+p*.8,g,p*1.75,False)

def save(letter):
    surf.write_to_png(str(Path(__file__).with_name("08_bedroom_"+letter+".png")))

sheet()
room(0,0,1920,572,536)
bed.draw(c,562,536,498)
room(1110,0,810,572,536)
bed.draw(c,1350,536,200)
people(1650,536,200)
room(0,579,1920,501,1042)
s=dict(size="double",lift=.72)
bed.draw_base(c,550,1042,450,-1,s)
_oval(c,888,681,76,76,"484758")
_shape(c,[(830,660),(758,636,711,665,630,678),(150,749),(150,809),(762,809),(814,805,818,737,830,718)],"484758")
bed.draw_quilt(c,550,1042,450,-1,s)
room(1060,579,860,501,1042)
bed.draw(c,1304,1042,216,-1,dict(size="double"))
people(1653,1042,216)
save("a")

for m,letter,p in ((wardrobe,"b",450),(door,"c",440)):
    sheet()
    room(0,0,1920,1080,986)
    for x,d,k in ((316,1,0),(925,1,.57),(1528,1,1)):
        m.draw(c,x,986,p,d,dict(open=k))
    save(letter)

sheet()
room(0,0,1920,1080,990)
wardrobe.draw(c,330,990,451,-1,{"open":.86})
people(858,990,451)
door.draw(c,1614,990,451,-1,{"open":.38})
save("d")

sheet()
room(0,0,1920,615,573)
desk.draw(c,560,573,666)
room(1120,0,800,615,573)
desk_chair.draw(c,1520,573,486,-1,{"height":1})
room(0,622,1920,458,1040)
desk.draw(c,420,1040,397,-1)
desk_chair.draw(c,962,1040,397)
room(1170,622,750,458,1040)
desk.draw(c,1346,1040,220)
people(1605,1040,220)
save("e")

sheet()
room(0,0,1920,1080,997)
nightstand.draw(c,361,997,1230)
room(695,0,655,1080,997)
desk_chair.draw(c,1010,997,912)
room(1350,0,570,582,539)
nightstand.draw(c,1635,539,675,-1,dict(minutes=610))
room(1350,589,570,491,1043)
nightstand.draw(c,1412,1043,199)
desk_chair.draw(c,1550,1043,199,-1)
people(1676,1043,199)
save("f")

sheet()
room(0,0,1920,1080,1005)
room(618,0,535,1080,1005)
room(1153,0,767,1080,1005)
for x,p,k in ((311,780,"rubber"),(884,1060,"snake"),(1498,1450,"daisy")):
    potted_plant.draw(c,x,1005,p,state={"kind":k})
save("g")
sheet()
room(0,0,1920,1080,996)
for x,k in ((235,"rubber"),(599,"snake"),(911,"daisy")):
    potted_plant.draw(c,x,996,534,-1,{"kind":k})
people(1250,996,534)
save("h")

sheet()
room(0,0,1920,1080,994)
wardrobe.draw(c,172,994,454,1,dict(view="side",open=1))
nightstand.draw(c,721,994,454,1,dict(view="side"))
desk.draw(c,1033,994,454,1,dict(view="side"))
people(1392,994,454)
save("i")
