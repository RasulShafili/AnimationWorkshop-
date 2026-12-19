"""Jun head close-ups: facings x emotions (v3 E3 brow check) → /tmp/jun_heads.png"""
import sys, cairo
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film as F
F.load(str(HERE))
import cast as CA
yaws = [None, .45, -.45, 1.0, -1.0]
emos = ["neutral", "happy", "sad", "shock", "angry"]
W, Hh = 320, 300
s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * len(yaws), Hh * len(emos)); c = cairo.Context(s)
c.set_source_rgb(.85, .9, .8); c.paint()
for i, y in enumerate(yaws):
    for j, e in enumerate(emos):
        c.save(); c.rectangle(i * W, j * Hh, W, Hh); c.clip()
        p = {"emo": e, "look": (0, 0)}
        if y is not None: p["motion_yaw"] = y
        CA.draw(c, "JUN", i * W + W / 2, j * Hh + 600, p, 0., 1.0 * 1150 / CA.height("JUN") * .45)
        c.restore()
s.write_to_png("/tmp/jun_heads.png")
