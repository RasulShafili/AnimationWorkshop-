"""Cast sheet: everyone front / turned right / turned left at film scale -> assets/cast_sheet.png"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cairo
import cast as CA
import ifnlib as I
W, H = 2400, 1500
sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf)
c.set_source_rgb(*I.C("fbe6e9")); c.paint()
c.set_source_rgb(*I.C("efc9d2")); c.rectangle(0, 680, W, 70); c.fill(); c.rectangle(0, 1400, W, 100); c.fill()
row1 = [("BEN", dict(stage=1)), ("BEN", dict(stage=3, outfit="robe")), ("BEN", dict(stage=5, outfit="robe")),
        ("ROSIE", {}), ("OMAR", {}), ("MAYA", {}), ("MOM", {}), ("LEO", {}), ("HANA", {})]
x = 130
for who, kw in row1:
    CA.draw(c, who, x, 700, {"face": .0, "emo": "smile"}, **kw); x += 265
x = 130
poses = [{"motion_yaw": .65}, {"motion_yaw": -.65}]
for i, (who, kw) in enumerate(row1):
    p = dict(poses[i % 2])
    if who == "HANA": p["broom"] = "r" if p["motion_yaw"] > 0 else "l"
    CA.draw(c, who, x, 1420, p, **kw); x += 265
for i in range(4):
    I.draw_char(c, CA.extra(i), 2050 + (i % 2) * 150, 1000 + (i // 2) * 0, CA.HEIGHT["OMAR"] * .4, {}, 0)
out = Path(__file__).resolve().parent.parent / "assets" / "cast_sheet.png"
sf.write_to_png(str(out)); print(out)
