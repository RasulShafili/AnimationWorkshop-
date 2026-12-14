"""python3 -m longform25.assetlib._review17"""
from pathlib import Path
import cairo
from .core import _box,_grad,_save
from .review import _silhouette
from .animals import whale
from .vehicles import fishing_boat
from .street import airport_hall as hall, harbor
from .props import letter


def sheet():
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(surface)
    c.set_line_cap(1)
    c.set_line_join(1)
    return c


def write(c,id):
    c.get_target().write_to_png(str(Path(__file__).parent/'review'/f'17_harbor_airport_{id}.png'))


def people(c,x,y,s):
    _silhouette(c,x,y,s*1.45,True)
    _silhouette(c,x+.76*s,y,s*1.75,False)


c=sheet()
for i in (0,1):
    with _save(c):
        c.translate(0,542*i)
        c.rectangle(0,0,1570,538)
        c.clip()
        _box(c,0,0,1570,538,0,_grad(0,310,"bfd6e4","ffefd8"))
        d=1-2*i
        s=62
        deck=202
        y=harbor.draw_sea(c,0,1570,deck+1.15*s,s,i)
        harbor.draw_pier(c,125,deck,s,3.9,d)
        people(c,57 if not i else 146,deck,s)
        harbor.draw_net(c,125,y,s,3.5)
        fishing_boat.draw(c,464,y,s,d,{"rock":i})
        pose="swim" if i else "surface"
        whale.draw(c,1117,y+27*i,s,d,dict(pose=pose))
        whale.draw(c,460,y+117,s,-d,dict(pose=pose,size="calf"))
_box(c,1570,0,350,1080,0,_grad(0,1080,"a2e6e3","4789ab"))
whale.draw(c,1675,540,62,1,dict(pose="sing"))
whale.draw(c,1880,659,62,-1,dict(pose="sing",size="calf"))
_box(c,1567,0,5,1080,0,"fffaf0")
_box(c,0,538,1567,4,0,"fffaf0")
write(c,'a')
c=sheet()
with _save(c):
    c.rectangle(0,0,1920,778)
    c.clip()
    hall.draw_hall(c,1920,778,155,755)
    people(c,818,755,155)
_box(c,0,778,1920,302,0,_grad(778,1080,"ddd5ce","f4eee5"))
_box(c,0,1005,1920,75,0,"c3c0be")
hall.draw_suitcase(c,147,1061,252)
hall.draw_suitcase(c,346,1061,252,-1)
for a,p,s in [(747,"closed",2310),(1260,"open",1380),(1682,"held",1770)]:
    letter.draw(c,a,1063,s,state={"pose":p})
write(c,'b')
