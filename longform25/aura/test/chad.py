import sys; sys.path.insert(0, "..")
from rlib import *
sf = surf(W, H); c = cairo.Context(sf); c.set_source_rgb(*C("3a4450")); c.paint()
for k, (kc, f, e) in enumerate(((0, 0, "neutral"), (.5, 0, "smug"), (1, 0, "smug"), (1, 1, "smug"), (1, -1, "neutral"), (1, 0, "happy"))):
    draw_char(c, MAX, 180 + k * 310, 1000, 420, dict(face=f, expr=e, chad=kc, la=HIPS if k == 2 else DOWN), 1.0)
draw_char(c, KAI, 1800, 1000, 420, dict(face=0, expr="smug"), 1.0)
sf.write_to_png("../out/chad.png")
