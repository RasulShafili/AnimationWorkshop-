"""Run from assetlib with PYTHONPATH=../.. python3 -B review/12_animals.py."""
from pathlib import Path

import cairo

from longform25.assetlib.animals import dog, cat, pigeon
from longform25.assetlib.core import _box, _grad, _line, _save
from longform25.assetlib.review import _silhouette, _street

# Per-pose enlargements. The lower street is at one uniform scale throughout.
PLATES = (
    ("a",dog,"standing",696,43),
    ("b",dog,"sitting",763,59),
    ("c",dog,"walking",687,45),
    ("d",cat,"sitting",1650,32),
    ("e",cat,"walking",1360,53),
    ("f",pigeon,"standing",2510,46),
    ("g",pigeon,"flying",1810,2),
)


def street(c):
    base, ppm = 1050, 174
    with _save(c):
        c.rectangle(0,725,1920,355)
        c.clip()
        _street(c,.55,base,-41,1069)
        _silhouette(c,895,base,ppm*1.45,True)
        _silhouette(c,1059,base,ppm*1.75,False)
        for m,x,pose in (
            (dog,202,"standing"), (dog,457,"walking"), (dog,699,"sitting"),
            (cat,1220,"sitting"), (cat,1407,"walking"),
            (pigeon,1584,"standing"), (pigeon,1765,"flying")
        ):
            m.draw(c,x,base,ppm,1 if x < 900 else -1,
                   {"pose":pose,"altitude":.98})


def sheet(letter,module,pose,ppm,offset):
    surface = cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    c = cairo.Context(surface)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    _box(c,0,0,1920,725,0,"fffcf5")
    _box(c,0,0,1920,608,0,_grad(0,608,"c6dbe3","eff2ee"))
    _box(c,0,608,1920,110,0,_grad(608,718,"ccc1bc","e6dcd1"))
    _line(c,[(0,608),(1920,608)],"b5acae",2)
    for facing in (1,-1):
        state = {"pose":pose}
        if pose == "walking":
            state["phase"] = .885 if facing==1 else .385
        if pose == "flying":
            state.update(phase=.104 if facing==1 else .396,
                         altitude=.111 if facing==1 else .272)
        module.draw(c,960-facing*(480-offset),664,ppm,facing,state)
    street(c)
    surface.write_to_png(str(Path(__file__).with_name(f"12_animals_{letter}.png")))


if __name__ == "__main__":
    for plate in PLATES:
        sheet(*plate)
