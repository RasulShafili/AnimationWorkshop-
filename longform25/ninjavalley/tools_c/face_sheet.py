"""v4 E10 face sheet: head close-ups, 5 facings x emotions, every character with eyes/lids.
python3 tools_c/face_sheet.py [who ...] → /tmp/faces_<who>.png  (who: BEN1..BEN5, BEN5b (bearded), ROSIE, OMAR, MAYA,
JUN, ANCHOR, MOM, LEO, CROWD). Rows = emotions, columns = facings."""
import sys
from pathlib import Path
import cairo
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film as F
F.load(str(HERE))
import cast as CA
import ifnlib as I

YAWS = [("front", None), ("y+.45", .45), ("y-.45", -.45), ("y+1.0", 1.0), ("y-1.0", -1.0)]
EMOS = [("confident", {}), ("focused", {}), ("angry", {}), ("sleepy", {"blink": .5}), ("blink", {"blink": 1.}),
        ("sad", {})]
CELL = 230


def draw_one(c, who, x, floor, p, scale):
    if who.startswith("BEN"):
        st = int(who[3]); q = dict(p)
        if who.endswith("b"):
            q.update(beard=.55, mane=.55)
        return CA.draw(c, "BEN", x, floor, q, 0., scale, stage=st, outfit="robe" if st > 1 else "hoodie")
    if who == "CROWD":
        return I.draw_char(c, CA.extra(3), x, floor, CA.M(1.72) * scale, p, 0.)
    return CA.draw(c, who, x, floor, p, 0., scale)


def sheet(who):
    W, Hh = CELL * len(YAWS), CELL * len(EMOS)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, Hh); c = cairo.Context(s)
    c.set_source_rgb(.86, .91, .84); c.paint()
    scratch = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 10, 10))
    for j, (emo, extra) in enumerate(EMOS):
        for i, (lab, yaw) in enumerate(YAWS):
            p = {"emo": emo, "look": (0, 0)}; p.update(extra)
            if yaw is not None:
                p["motion_yaw"] = yaw
            scale = 1.0
            rig = draw_one(scratch, who, 0, 0, p, scale)
            hx, hy, r = rig["head"]
            cx, cy = i * CELL + CELL / 2, j * CELL + CELL / 2 + 10
            c.save(); c.rectangle(i * CELL, j * CELL, CELL, CELL); c.clip()
            draw_one(c, who, cx - hx, cy - hy, p, scale)
            c.restore()
            c.set_source_rgb(0, 0, 0); c.select_font_face("DejaVu Sans"); c.set_font_size(13)
            c.move_to(i * CELL + 4, j * CELL + 14); c.show_text(f"{who} {emo} {lab}")
    out = f"/tmp/faces_{who}.png"
    s.write_to_png(out)
    return out


if __name__ == "__main__":
    for w in sys.argv[1:] or ["BEN5b"]:
        print(sheet(w))
