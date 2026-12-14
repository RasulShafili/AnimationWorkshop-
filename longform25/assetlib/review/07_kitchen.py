"""Run from assetlib with python3 review/07_kitchen.py."""
from pathlib import Path
import sys
import cairo
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root.parent))
from assetlib.home import kitchen_counter as run, fridge, sink, stove, dining_table as table, chair, microwave, kettle
from assetlib.core import _box,_grad,_line,_word
from assetlib.review import _silhouette

def sheet(base=1010):
    global c,s
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(s)
    _box(c,0,0,1920,1080,0,_grad(0,base,"e0dbd7","faf2e6"))
    _box(c,0,base-82,1920,29,0,_grad(base-82,base-53,"fff7eb","dbd0c4"),"b8aea7",2)
    _box(c,0,base-53,1920,210,0,_grad(base-53,base+70,"b6afb0","dbcebf"))
    for i in range(-5,6):
        _line(c,[(960+231*i,base-52),(960+285*i,1090)],"b2a5a3",1.5)

def ledge(x,w,y):
    _box(c,x,0,w,y+23,0,_grad(0,y,"d8d6d5","f7f1ea"))
    _box(c,x,y-30,w,58,0,_grad(y-30,y+28,"b3abac","dacdc1"))
    _box(c,x,y+28,w,6,0,"fffaf2")

def save(letter):
    s.write_to_png(str(root/'review'/f'07_kitchen_{letter}.png'))

def people(x,p,y=1010):
    _silhouette(c,x,y,p*1.45,True)
    _silhouette(c,x+.89*p,y,p*1.75,False)

sheet()
run.draw(c,606,1010,430)
people(1350,430)
save('a')
sheet()
fridge.draw(c,220,1010,459,1)
fridge.draw(c,642,1010,459,1,dict(door_open=1,stocked=True))
people(1315,459)
save('b')
sheet()
stove.draw(c,344,1010,843,1,dict(burner_on=[False,True,True,False]))
sink.draw(c,1060,1010,723)
ledge(1450,470,498)
stove.draw(c,1670,498,455,-1)
sink.draw(c,1670,1010,368,-1)
save('c')
sheet()
table.draw(c,662,1010,765)
chair.draw(c,1594,1010,963)
ledge(0,1300,374)
chair.draw(c,223,374,360,-1)
table.draw(c,676,374,360,-1)
chair.draw(c,1121,374,360)
save('d')
sheet()
microwave.draw(c,593,1010,2080)
kettle.draw(c,1515,1010,2560,1,dict(on=True))
ledge(0,1920,299)
microwave.draw(c,736,299,880,-1)
kettle.draw(c,1201,299,1070,-1)
save('e')
sheet()
run.draw(c,325,1010,362,-1,dict(length=1.65))
microwave.draw(c,180,684.2,362,-1)
kettle.draw(c,469,684.2,362)
join=325+1.65*362/2
stove.draw(c,join+.38*362,1010,362,-1)
sink.draw(c,join+(.76+.5)*362,1010,362,-1)
people(1415,362)
save('f')
sheet()
chair.draw(c,140,1010,415)
table.draw(c,630,1010,415)
chair.draw(c,1122,1010,415,-1)
people(1375,415)
save('g')
sheet()
fridge.draw(c,220,1010,440,1,dict(door_open=.26,stocked=True))
fridge.draw(c,657,1010,440,1,dict(door_open=90/165))
fridge.draw(c,1080,1010,440,1,dict(door_open=.75))
fridge.draw(c,1710,1010,440,-1,dict(door_open=.59,stocked=True))
_word(c,"MIRRORED",1610,126,200,26,"586175")
save('h')
