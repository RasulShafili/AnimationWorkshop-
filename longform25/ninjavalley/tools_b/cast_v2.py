"""v2 cast sheet: Master Jun (front, 3/4 both ways, side, back, staff poses) next to Ben s1/s5 + the man anchor
-> out/moves/v2_cast.png"""
import sys, math; from pathlib import Path
H = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(H), str(H.parent / "ifn")]
import cairo, cast as CA
W, Ht = 1600, 900
sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, Ht); c = cairo.Context(sf); c.set_source_rgb(.95, .93, .90); c.paint()
F = 820; k = .9
CA.draw(c, "BEN", 110, F, {"face": .0}, scale=k, stage=1, outfit="robe")
CA.draw(c, "BEN", 290, F, {"face": .0}, scale=k, stage=5, outfit="robe")
poses = [("front", {"staff": {"hand": "r", "ang": .10}}, "front"),
         ("3/4 R", {"motion_yaw": .6, "staff": {"hand": "r", "ang": .12}}, "front"),
         ("side L", {"motion_yaw": -1.3, "staff": {"hand": "l", "ang": -.15}}, "front"),
         ("back", {"staff": {"hand": "r", "ang": .1}}, "back"),
         ("point", {"motion_yaw": 1.2, "reach": {"r": (.42, -.62)}, "staff": {"hand": "r", "ang": 1.45, "grip": .2}}, "front"),
         ("block 2h", {"motion_yaw": .9, "reach": {"r": (.30, -.70), "l": (.18, -.42)},
                       "staff": {"hand": "r", "hand2": "l", "grip": .62}}, "front")]
for i, (lab, p, v) in enumerate(poses):
    CA.draw(c, "JUN", 450 + i * 150, F, dict(p, emo="smile" if i < 2 else "neutral"), scale=k, view=v)
CA.draw(c, "ANCHOR", 1470, F, {"face": .2}, scale=k)
sf.write_to_png(str(H / "out/moves/v2_cast.png"))
