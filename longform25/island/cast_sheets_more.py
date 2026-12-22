"""isK cast + move sheets (called by cast_sheets.py)."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
import cairo                                   # noqa: E402
import is_cast as K                            # noqa: E402
import is_moves as M                           # noqa: E402
from cast_sheets import surface, label, bust, OUT, W   # noqa: E402

I = K.I
FIG = 400                                      # Ben drawn 400 px tall on the move sheets (arm-pose-check: >= 380 px)


def move_sheet(who, names=None, out=None):
    names = names or [n for n, mv in M.MOVES.items() if who in mv.who]
    s = FIG / K.height(who)                      # every character ~400 px tall on its own sheet
    H = K.height(who, s)
    cw, rh = W / 8, int(max(560, H * 1.15 + 90))
    rows = math.ceil(len(names) / 2)
    sf, c = surface(W, rows * rh, "eef1f5")
    for i, name in enumerate(names):
        mv = M.MOVES[name]
        row, half = divmod(i, 2)
        y0 = row * rh
        ta, tb = .3, .3 + mv.cyc * .5
        for j, (d, t) in enumerate(((1, ta), (1, tb), (-1, ta), (-1, tb))):
            x0 = (half * 4 + j) * cw
            c.rectangle(x0 + 2, y0 + 2, cw - 4, rh - 4)
            c.set_source_rgb(*I.C("e4ebf3" if (half + j // 2) % 2 == 0 else "eae6f1")); c.fill()
            floor = y0 + rh - 46
            if name == "zipline":
                floor = y0 + rh - 40
            c.save(); c.rectangle(x0 + 2, y0 + 2, cw - 4, rh - 4); c.clip()
            c.set_source_rgba(0, 0, 0, .25); c.set_line_width(1); c.move_to(x0, floor); c.line_to(x0 + cw, floor); c.stroke()
            xx = x0 + cw / 2 - d * cw * .17               # room in front for arms + props
            p = mv.fn(t, d=d, who=who)
            if mv.travel and "travel" in p:
                xx -= H * p["travel"]                    # show the travelling figure centred (QA checks travel)
            if name == "climb":
                floor += p["_climb"] * H
            M.draw(c, name, who, xx, floor, t, d, scale=s)
            c.restore()
            label(c, x0 + 8, y0 + 20, f"{name}  {'→' if d > 0 else '←'}  t={t:.2f}", 14)
    out = out or OUT / f"moves_{who.lower()}.png"
    sf.write_to_png(str(out))
    return out


def cast_sheet(who):
    sf, c = surface(W, 1080, "f1f3f6")
    s = (560 if who != "TANK" else 520) / K.height(who) * min(1., K.height(who) / K.height("PARK"))
    s *= {"TANK": .66, "OMAR": .80}.get(who, 1.)          # wide builds: keep both arms inside the 220 px column
    views = [("front", dict(face=0.), "front"), ("3/4 right", dict(motion_yaw=.6, reach=M._hands_side(1)), "front"),
             ("3/4 left", dict(motion_yaw=-.6, reach=M._hands_side(-1)), "front"),
             ("profile right", dict(motion_yaw=1.45, reach={"l": (-.03, -.36), "r": (.11, -.37)}), "front"), ("back", dict(face=0.), "back")]
    cw = 1100 / 5
    for j, (title, p, view) in enumerate(views):
        x0 = j * cw
        c.rectangle(x0 + 3, 3, cw - 6, 1074); c.set_source_rgb(*I.C("e3eaf2")); c.fill()
        label(c, x0 + cw / 2, 30, title, 18, center=True)
        c.save(); c.rectangle(x0 + 3, 3, cw - 6, 1074); c.clip()
        xo = -22 if title.startswith("profile") else 0       # stooped Kai's head leads in profile
        K.draw(c, who, x0 + cw / 2 + xo, 1040, dict(p, emo="smile"), .3, scale=s, view=view)
        c.restore()
    ex = ["smile_talk", "sparkle", "shock", "blush" if who not in K.MALE else "sweat", "angry", "cry"]
    bw, bh = (W - 1100) / 2, 1080 / 3
    for i, e in enumerate(ex):
        col, row = i % 2, i // 2
        x0, y0 = 1100 + col * bw, row * bh
        c.rectangle(x0 + 3, y0 + 3, bw - 6, bh - 6); c.set_source_rgb(*I.C("f3e8ee" if who not in K.MALE else "e2ecf4")); c.fill()
        bust(c, who, x0 + bw / 2, y0 + 40, 150, dict(M.expression(e), face=.15), clip=(x0 + 3, y0 + 3, bw - 6, bh - 6))
        c.rectangle(x0 + 3, y0 + bh - 36, bw - 6, 33); c.set_source_rgba(1, 1, 1, .85); c.fill()
        label(c, x0 + bw / 2, y0 + bh - 14, e, 16, center=True)
    label(c, 14, 1066, K.CAST[who]["label"], 22, "1f2a44")
    sf.write_to_png(str(OUT / f"cast_{who.lower()}.png"))


def lineup():
    sf, c = surface(W, 1080, "f3f1ec")
    s = 760 / K.height("TANK")
    xs = [150, 420, 665, 895, 1170, 1460, 1740]
    for who, x in zip(K.ORDER, xs):
        c.set_source_rgba(0, 0, 0, .1); I.ell(c, x, 1050, 90, 12); c.fill()
        K.draw(c, who, x, 1050, dict(motion_yaw=.35, reach=M._hands_side(1), emo="smile"), .3, scale=s)
        label(c, x, 40, K.CAST[who]["label"], 22, center=True)
    sf.write_to_png(str(OUT / "cast_lineup.png"))


def hug_sheet():
    """3 hug pairs (any heights), arms opening -> wrap, both sides."""
    pairs = [("BEN", "ROSIE"), ("BEN", "KAI"), ("MIA", "BEN"), ("OMAR", "BEN")]
    sf, c = surface(W, 1080, "eef1f5")
    s = 380 / K.height("BEN")
    for i, (a, b) in enumerate(pairs):
        for j, k in enumerate((.35, 1.)):
            x0, y0 = (i % 2) * 960 + j * 480, (i // 2) * 540
            c.rectangle(x0 + 2, y0 + 2, 476, 536); c.set_source_rgb(*I.C("e4ebf3" if (i + j) % 2 else "eae6f1")); c.fill()
            floor = y0 + 510
            Ha, Hb = K.height(a, s), K.height(b, s)
            (ax, pa), (bx, pb) = M.hug_pair(x0 + 170, x0 + 330, floor, Ha, Hb, k)
            K.draw(c, a, ax, floor, pa, .3, scale=s)
            K.draw(c, b, bx, floor, pb, .3, scale=s)
            label(c, x0 + 10, y0 + 22, f"hug {a}+{b}  k={k}", 14)
    sf.write_to_png(str(OUT / "moves_hug.png"))


def main(what, who):
    who = who or K.ORDER
    if what in ("cast", "all"):
        lineup()
        for w in who:
            cast_sheet(w)
    if what in ("moves", "all"):
        for w in who:
            move_sheet(w)
        hug_sheet()
