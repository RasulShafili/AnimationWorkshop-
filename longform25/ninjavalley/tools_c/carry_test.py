"""v4 E8 carry check: MV.catch_person at several t, both facings → /tmp/carry_test.png (full size, plain bg)."""
import sys
from pathlib import Path
import cairo
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film as F
F.load(str(HERE))
import nv_moves as MV
import shots_c04 as C4
ts = [float(v) for v in (sys.argv[1].split(",") if len(sys.argv) > 1 else "0.8,1.0,1.3,2.4".split(","))]
ds = (1, -1)
W, Hh, h = 520, 640, 420
s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * len(ts), Hh * len(ds)); c = cairo.Context(s)
c.set_source_rgb(.93, .92, .88); c.paint()
for j, d in enumerate(ds):
    for i, t in enumerate(ts):
        c.save(); c.rectangle(i * W, j * Hh, W, Hh); c.clip()
        m = MV.catch_person(t, i * W + W / 2, j * Hh + Hh - 40, h, d=d, stage=5, outfit="hoodie", who="CLEANER")
        for e in m["cast"]:
            if e["who"] == "CLEANER":
                e["ch"] = C4.CLEANER
        MV.play(c, m, {}, t)
        c.restore()
s.write_to_png("/tmp/carry_test.png")
print("/tmp/carry_test.png")
