"""rzK sheets (<= 1600 px wide).  ulimit -v 1500000; python3 rz_sheets.py cast|lineup|goat|moves|pairs [NAME ...]"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cairo                                   # noqa: E402
import rz_cast as K                            # noqa: E402

I, OUT, W = K.I, HERE / "assets", 1600


def surface(w, h, bg="eef1f5"):
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, int(w), int(h))
    c = cairo.Context(sf); c.set_source_rgb(*I.C(bg)); c.paint()
    return sf, c


def label(c, x, y, txt, size=15, center=False):
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(size)
    if center:
        x -= c.text_extents(txt).x_advance / 2
    c.move_to(x, y); c.set_source_rgb(*I.C("2a2a33")); c.show_text(txt)


def side(d):
    return {"r" if d > 0 else "l": (d * .135, -.355), "l" if d > 0 else "r": (-d * .125, -.349)}


FACES = {"talk": dict(emo="smile", mouth=.5), "angry": dict(emo="angry", mouth=.35), "shock": dict(emo="shock", mouth=.6),
         "shame": dict(emo="shame", look=(-.5, .7)), "cry": dict(emo="cry", mouth=.4), "happy": dict(emo="happy", mouth=.8)}


def cast_sheet(who, extra=()):
    w, h = W, 640
    sf, c = surface(w, h)
    s = 560 / max(K.height(who), K.height("BEN") * 1.12)
    vs = [("front", dict(motion_yaw=0.), "front"), ("3/4 R", dict(motion_yaw=.6, reach=side(1)), "front"),
          ("3/4 L", dict(motion_yaw=-.6, reach=side(-1)), "front"),
          ("profile", dict(motion_yaw=1.45, reach={"l": (-.03, -.36), "r": (.11, -.37)}), "front"), ("back", dict(motion_yaw=0.), "back")]
    cw = 940 / 5
    for j, (ti, p, v) in enumerate(vs):
        c.save(); c.rectangle(j * cw + 2, 2, cw - 4, h - 4); c.set_source_rgb(*I.C("e3eaf2")); c.fill_preserve(); c.clip()
        K.draw(c, who, (j + .5) * cw, h - 26, dict(p, emo="smile"), .3, scale=s, view=v); c.restore()
        label(c, (j + .5) * cw, 20, ti, center=True)
    faces = list(FACES.items())
    if extra:
        faces[-len(extra):] = list(extra)
    for i, (n, p) in enumerate(faces):
        x0, y0 = 940 + (i % 3) * 220, (i // 3) * 320
        b = K.CAST[who]["body"]
        fs = 170 / (.30 * b["head_scale"]) / K.height(who)
        c.save(); c.rectangle(x0 + 2, y0 + 2, 216, 316); c.set_source_rgb(*I.C("f3ece4")); c.fill_preserve(); c.clip()
        K.draw(c, who, x0 + 110, y0 + 70 + K.height(who, fs), dict(p, motion_yaw=.15), .3, scale=fs); c.restore()
        label(c, x0 + 8, y0 + 20, n)
    label(c, 8, h - 8, K.CAST[who]["label"], 18)
    sf.write_to_png(str(OUT / f"cast_{who.lower()}.png"))


SPECIAL = {"BLAZE": [("proud", dict(emo="confident")), ("soot", dict(emo="shock", mouth=.4, soot=1.))],
           "OMAR": [("lobes dark", dict(emo="neutral", glow=0.)), ("lobes glow", dict(emo="smile", mouth=.4, glow=1.))],
           "PIP": [("sneeze", dict(emo="happy", mouth=.3))], "BEN": [("breath held", dict(emo="scared", puff=1.))],
           "JUNE": [("blush", dict(emo="blush", fx={"blush"}))]}


def lineup(names, out, s=None):
    sf, c = surface(W, 620, "f3f1ec")
    s = s or 520 / K.height("VALE")
    gaps = [K.CAST[n]["body"]["shoulder_w"] * K.height(n, s) + 40 for n in names]
    k = (W - 40) / sum(gaps)
    x = 20
    for n, g in zip(names, gaps):
        K.draw(c, n, x + g * k / 2, 590, dict(motion_yaw=.3, reach=side(1), emo="smile"), .3, scale=s)
        label(c, x + g * k / 2, 20, K.CAST[n]["label"], 12, True)
        x += g * k
    sf.write_to_png(str(OUT / out))


def goat_sheet():
    sf, c = surface(W, 900)
    H = 330
    for i in range(8):
        d = 1 if i < 4 else -1
        x, y = 200 + (i % 4) * 400, 420 + (i // 4) * 440
        g = ("stand", "walk", "gallop", "gallop")[i % 4]
        K.goat(c, x, y, H, .2 + (i % 4) * .13, d, g, mouth=.6 if i % 4 == 2 else 0)
        label(c, x - 180, y - 390, f"{g} {'→' if d > 0 else '←'}")
    sf.write_to_png(str(OUT / "cast_goat.png"))


if __name__ == "__main__":
    what, names = sys.argv[1], sys.argv[2:]
    if what == "cast":
        for n in names or K.LEADS:
            cast_sheet(n, SPECIAL.get(n, ()))
    elif what == "lineup":
        lineup(K.LEADS[:14], "cast_lineup.png")
        lineup(["BEN", "ROSIE", "LBEN", "LROSIE"] + K.EXTRAS, "cast_students.png")
    elif what == "goat":
        goat_sheet()
    else:
        import rz_sheets_moves as SM
        SM.main(what, names)
