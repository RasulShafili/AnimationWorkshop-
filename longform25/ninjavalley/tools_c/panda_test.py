"""Panda test strips → out/panda/*.jpg.  python3 tools_c/panda_test.py [poses|set]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "ifn")); sys.path.insert(0, str(HERE.parent / "pipeline"))
import cairo
from PIL import Image
import nv_panda as PD

OUT = HERE / "out" / "panda"; OUT.mkdir(parents=True, exist_ok=True)

CELLS = [
    ("sit eat b0", dict(mode="sit", bamboo=True, bite=0)),
    ("sit eat b1 chew", dict(mode="sit", bamboo=True, bite=1, chew=1)),
    ("sit smug", dict(mode="sit", emo="smug")),
    ("sit wave", dict(mode="sit", wave=1, emo="happy")),
    ("sit nod", dict(mode="sit", nod=1, emo="neutral")),
    ("stand", dict(mode="stand", emo="neutral")),
    ("stand stance", dict(mode="stand", stance=True, emo="focused")),
    ("walk .0", dict(mode="walk", phase=0)),
    ("walk .25", dict(mode="walk", phase=.25)),
    ("walk .5", dict(mode="walk", phase=.5)),
    ("old sit eat", dict(mode="sit", bamboo=True, bite=.4, age=1, emo="sleepy")),
    ("old stand wave L", dict(mode="stand", wave=1, age=1, emo="happy", _d=-1)),
]


def poses(cell=420, cols=4, s=260):
    rows = (len(CELLS) + cols - 1) // cols
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * cell, rows * cell)
    c = cairo.Context(sf)
    c.set_source_rgb(.80, .90, .78); c.paint()
    for i, (name, p) in enumerate(CELLS):
        x0, y0 = (i % cols) * cell, (i // cols) * cell
        c.set_source_rgb(.62, .80, .58); c.rectangle(x0, y0 + cell - 60, cell, 60); c.fill()
        d = p.pop("_d", 1)
        PD.draw_panda(c, x0 + cell / 2, y0 + cell - 40, s if p["mode"] != "stand" else s * .8, p, t=.3 * i, d=d)
        c.set_source_rgb(.6, 0, 0); c.select_font_face("Sans"); c.set_font_size(18); c.move_to(x0 + 8, y0 + 22); c.show_text(name)
    p = OUT / "poses.png"; sf.write_to_png(str(p))
    Image.open(p).convert("RGB").save(OUT / "poses.jpg", quality=92); print(OUT / "poses.jpg")


if __name__ == "__main__":
    poses()
