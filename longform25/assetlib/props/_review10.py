"""From repository root run python3 -m longform25.assetlib.props._review10."""
from pathlib import Path
import cairo
from ..core import _box, _grad, _line, _shape, _word
from . import phone, coin, banknote, cup, plate, pencil, notebook, book, backpack, soccer_ball

def scale_row(c):
    _box(c,0,710,1920,370,0,_grad(710,1080,"e3dcd3","f8f3e9"))
    _box(c,0,1030,1920,50,0,"d5cbc2")
    base=1047
    ppm=700
    _word(c,"COMMON SCALE",46,755,188,16,"666278",7)
    _word(c,"7 cm palm",46,798,102,19,"666278")
    c.save()
    c.translate(98,base)
    c.scale(.7,.7)
    _shape(c,[(-22,0),(-22,-22),(-39,-45,-34,-58,-35,-83),
              (-35,-137),(-35,-149,-20,-149,-20,-137),(-20,-95),
              (-18,-155),(-18,-168,-2,-168,-2,-155),(-2,-96),(0,-164),
              (0,-176,16,-176,16,-164),(16,-96),(19,-149),
              (19,-162,35,-162,35,-149),(35,-73),(54,-96),
              (68,-106,73,-92,66,-82),(42,-42),(22,-20),(22,0)],"49465d")
    c.restore()
    _line(c,[(73.5,904),(73.5,914),(122.5,914),(122.5,904)],"6e6a81",2)
    for mod,u in zip((coin,phone,banknote,pencil,cup,plate,notebook,book,soccer_ball,backpack),
                     (205,300,432,600,752,936,1125,1285,1478,1720)):
        mod.draw(c,u,base,ppm)

for page in "ab":
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c=cairo.Context(surface)
    for y in (0,355):
        _box(c,0,y,1920,355,0,_grad(y,y+355,"ede9e4","faf7f1"))
        _box(c,0,y+312,1920,43,0,"ded7d1")
    scale_row(c)
    def put(mod,x,y,extent,f=1,**s):
        sz=mod.meta["open_size_m"] if s.get("open") else mod.meta["size_m"]
        mod.draw(c,x,y,extent/max(sz),f,s)
    if page=="a":
        put(phone,113,330,307)
        put(phone,303,330,307,-1,screen="off")
        put(coin,570,330,281)
        put(coin,891,330,281,-1,side="tails")
        put(coin,1120,330,281,flip_angle=1.22)
        put(banknote,1555,330,640)
        put(cup,206,685,350)
        put(cup,580,685,350,-1)
        put(plate,1330,685,970)
        put(pencil,1330,443,1030)
    else:
        put(backpack,145,330,310)
        put(backpack,454,330,310,-1,worn=True)
        put(soccer_ball,868,330,302)
        put(soccer_ball,1310,330,302,-1,angle=.7)
        put(backpack,1710,330,310,1,worn=True)
        put(notebook,166,685,303)
        put(notebook,570,685,427,open=True)
        put(book,1110,685,303,-1)
        put(book,1570,685,420,open=True)
    surface.write_to_png(str(Path(__file__).parents[1]/"review"/f"10_props_{page}.png"))
