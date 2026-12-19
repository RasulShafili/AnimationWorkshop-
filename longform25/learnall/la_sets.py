"""learnall sets — core (layers, grades, bake, MARKS, WALK, depth scale, shared props).
Painters live in la_sets_home.py (house/backyard/flat/park), la_sets_school.py (school), la_sets_city.py (city/river/TV).

API (same shape as ninjavalley nv_sets, so nv_kit-style parallax works):
  bake(name, tod="day", blur=0, **opts) -> PIL RGB 2400x1350 (cached, read-only)
  bake_layers(name, tod, **opts) -> dict(far RGB, mid RGBA, near RGBA)   (bridge adds tow and bus before near, near drawn OVER cast)
  MARKS[name]  floor_y, stand{key:(x,y)}, hs{key:px}, seats{key:(x,y_hip)}, yv (perspective horizon), + per-set points
  WALK[name]   floor = polygons a foot may stand on; block = (label, x0, x1, top, base) props baked on that floor
  hs_at(name, y) -> character height in px for a floor point at depth y (Ben 1.76 m = 443 px at the set's ref line)
World 2400x1350; interiors: back-wall base SEAM = 1000, people line F = 1120, 251.7 px/m (Ben 443 px at F).
Times: day, dusk, night, sunrise, storm (night = navy grade + warm light pools registered with L.light()).
Preview: python3 la_sets.py [name[:tod] ...]  -> assets/sets_<name>.png + assets/sets_sheet_<group>.png"""
import math
import os
import random
import sys
from functools import lru_cache
from pathlib import Path

import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
for _p in (str(HERE.parent / "ifn"), str(HERE.parent.parent)):
    if _p not in sys.path:
        sys.path.append(_p)
import ifnlib as I
import sets_kit as K

W, H = 2400, 1350
SEAM, F = 1000, 1120
PPM = 365 / 1.45
INK = "34334a"
CREAM = "fff3db"
TIMES = ("day", "dusk", "night", "sunrise", "storm")
_rgb = I.C


def hexmix(a, b, t):
    return "".join(f"{round(v * 255):02x}" for v in I.mix(I.C(a), I.C(b), t))


def dk(col, t=.3):
    return hexmix(col, "1a1626", t)


def lt(col, t=.35):
    return hexmix(col, "ffffff", t)


# ----------------------------------------------------------------- drawing helpers (thin dark-tone outlines = house look)
def fin(c, col, lw=3., a=1.):
    r = I.C(col)
    c.set_source_rgba(*r, a)
    c.fill_preserve()
    c.set_source_rgba(*I.mix(r, I.C(INK), .44), a)
    c.set_line_width(lw)
    c.stroke()


def box(c, x, y, w, h, col, r=8, lw=3., a=1.):
    I.rrect(c, x, y, w, h, max(0, min(r, w / 2, h / 2)))
    fin(c, col, lw, a)


def rect(c, x, y, w, h, col, a=1.):
    c.rectangle(x, y, w, h)
    c.set_source_rgba(*I.C(col), a)
    c.fill()


def poly(c, pts, col, lw=3., a=1., out=True):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    if out:
        fin(c, col, lw, a)
    else:
        c.set_source_rgba(*I.C(col), a)
        c.fill()


def oval(c, x, y, rx, ry, col, lw=3., a=1., out=True):
    I.ell(c, x, y, rx, ry)
    if out:
        fin(c, col, lw, a)
    else:
        c.set_source_rgba(*I.C(col), a)
        c.fill()


def line(c, pts, col, w=3., a=1.):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(*I.C(col), a)
    c.set_line_width(w)
    c.stroke()


def grad(c, x, y, w, h, top, bot, horiz=False):
    g = cairo.LinearGradient(x, y, x + w, y) if horiz else cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgb(0, *I.C(top))
    g.add_color_stop_rgb(1, *I.C(bot))
    c.rectangle(x, y, w, h)
    c.set_source(g)
    c.fill()


def halo(c, x, y, rx, ry, col, a):
    K.halo(c, x, y, max(rx, 1), max(ry, 1), col, a)


def label(c, text, x, y, size=32, col=INK, bold=True, font="Nunito"):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(text)
    c.move_to(x - e.x_advance / 2, y)
    c.set_source_rgb(*I.C(col))
    c.show_text(text)


def shadow(c, x, y, w, a=.25):
    halo(c, x, y, w, max(10, w * .09), "4a3a50", a)


def asset(mod, c, x, ground, d=1, st=None, s=PPM):
    mod.draw(c, x, ground, s, d, st or {})


def floor_lines(c, y0, y1, col, step=230, vx=1200, k=.65, rows=(1040, 1100, 1190, 1310), w=2):
    for x in range(-900, 3301, step):
        line(c, ((vx + (x - vx) * k, y0), (x, y1)), col, w)
    for y in rows:
        if y0 < y < y1:
            line(c, ((0, y), (W, y)), col, w)


def wall_frame(c, x, y, w, h, kind="landscape", seed=0):
    """Small framed picture on a wall (no real artwork)."""
    rng = random.Random(seed)
    box(c, x, y, w, h, "8a5c45", 4)
    box(c, x + 9, y + 9, w - 18, h - 18, CREAM, 2)
    ix, iy, iw, ih = x + 16, y + 16, w - 32, h - 32
    c.save(); c.rectangle(ix, iy, iw, ih); c.clip()
    if kind == "landscape":
        grad(c, ix, iy, iw, ih, "a9d6ef", "eef6f2")
        poly(c, [(ix, iy + ih), (ix + iw * .35, iy + ih * .45), (ix + iw * .6, iy + ih * .7), (ix + iw * .8, iy + ih * .5),
                 (ix + iw, iy + ih)], "7fb08f", 2)
        oval(c, ix + iw * .75, iy + ih * .28, iw * .08, iw * .08, "f6c75e", 2)
    elif kind == "family":          # simple ball-head family snapshot
        grad(c, ix, iy, iw, ih, "ffe3c4", "f6c9a8")
        for k_, (dx, s_, col) in enumerate(((.28, 1., "8a6a55"), (.5, .7, "2879dc"), (.72, .92, "c9a26b"))):
            hx, hy = ix + iw * dx, iy + ih * (.55 - .12 * s_)
            box(c, hx - iw * .1 * s_, hy + ih * .1, iw * .2 * s_, ih, col, 6, 1.5)
            oval(c, hx, hy, iw * .09 * s_, iw * .09 * s_, "1b1820", 1.5)
    else:                           # abstract print
        grad(c, ix, iy, iw, ih, "f4ede2", "efe2cf")
        for k_ in range(3):
            oval(c, ix + iw * rng.uniform(.2, .8), iy + ih * rng.uniform(.25, .75), iw * .18, iw * .18,
                 rng.choice(("e0745a", "f2c14e", "4f9a8e", "6b7fd6")), 1.5, .85)
    c.restore()


def wall_clock(c, x, y, r=44):
    oval(c, x, y, r, r, "8a5c45")
    oval(c, x, y, r * .84, r * .84, "fffdf6")
    for i in range(12):
        a = i * math.tau / 12
        oval(c, x + r * .68 * math.sin(a), y - r * .68 * math.cos(a), 2, 2, INK, 1, out=False)
    line(c, ((x, y), (x + r * .32, y - r * .2)), INK, 4)
    line(c, ((x, y), (x - r * .06, y - r * .56)), INK, 3)


def plant(c, x, g, s=1., kind=0, pot="cb805f"):
    """Leafy pot plant standing at (x, g)."""
    rng = random.Random(kind * 7 + int(x))
    shadow(c, x, g, 50 * s, .2)
    for k_ in range(9):
        a = -math.pi / 2 + rng.uniform(-1.1, 1.1)
        ln = rng.uniform(70, 130) * s
        ex, ey = x + math.cos(a) * ln, g - 60 * s + math.sin(a) * ln
        line(c, ((x, g - 55 * s), (ex, ey)), "477e65", 3 * s)
        c.save(); c.translate(ex, ey); c.rotate(a + math.pi / 2)
        oval(c, 0, 0, 15 * s, 30 * s, rng.choice(("579c74", "76af70", "8ab47b", "619e79")), 2)
        c.restore()
    poly(c, [(x - 38 * s, g - 62 * s), (x + 38 * s, g - 62 * s), (x + 27 * s, g), (x - 27 * s, g)], pot, 2.5)
    box(c, x - 42 * s, g - 66 * s, 84 * s, 13 * s, lt(pot, .2), 4, 2.5)


def books_row(c, x, y, n=8, seed=0, h0=60):
    rng = random.Random(seed)
    for i in range(n):
        h = rng.uniform(h0 * .7, h0 * 1.1)
        w = rng.uniform(16, 26)
        box(c, x, y - h, w, h, rng.choice(("e5987a", "80aba3", "eac56f", "b492af", "6b8fd6", "d36b6b", "7fbf8f")), 2, 2)
        line(c, ((x + 3, y - h * .22), (x + w - 3, y - h * .22)), CREAM, 1.5)
        x += w + 2
    return x


def poster(c, x, y, w, h, title, col, sub=None, txt="fffdf6", icon=None):
    box(c, x, y, w, h, CREAM, 3)
    box(c, x + 7, y + 7, w - 14, h - 14, col, 2, 2)
    label(c, title, x + w / 2, y + h * .3, min(w * .15, 34) if len(title) > 6 else min(w * .2, 40), txt)
    if sub:
        label(c, sub, x + w / 2, y + h * .3 + min(w * .13, 28), min(w * .1, 22), txt)
    if icon:
        icon(c, x + w / 2, y + h * .66, min(w, h) * .22)
    else:
        for dy, ln in ((.62, .67), (.74, .54), (.86, .62)):
            line(c, ((x + w * .18, y + h * dy), (x + w * ln, y + h * dy)), txt, 2, .8)
    oval(c, x + w / 2, y + 5, 6, 6, "d0453d", 1.5)


def sky(c, x, y, w, h, tod, clouds=True, seed=3):
    top, bot = dict(day=("7cc3ec", "e4f5f3"), dusk=("8a7bc0", "ffc89a"), night=("141d48", "3b4c80"))[tod]
    grad(c, x, y, w, h, top, bot)
    rng = random.Random(seed)
    if tod == "dusk":
        halo(c, x + w * .7, y + h * .92, w * .4, h * .35, "ffd59a", .55)
    if tod == "night":
        for _ in range(int(w * h / 9000)):
            oval(c, x + rng.uniform(0, w), y + rng.uniform(0, h * .7), 1.6, 1.6, "ffffff", 1, rng.uniform(.4, .9), out=False)
    elif clouds:
        for _ in range(max(2, int(w / 500))):
            cx, cy, s = x + rng.uniform(.05, .95) * w, y + rng.uniform(.12, .45) * h, rng.uniform(.6, 1.1)
            col = "fff7f2" if tod == "day" else "ffd9c8"
            for dx, dy, r in ((-60, 8, 40), (-15, -14, 55), (40, -4, 46), (80, 12, 32)):
                oval(c, cx + dx * s, cy + dy * s, r * s * 1.25, r * s, col, 1, .95, out=False)


def city_skyline(c, x0, x1, base, rng, tod, hmin=120, hmax=360, cols=("b9c6dd", "a7b5d1", "c7d0e3"), lit=.0):
    x = x0
    while x < x1:
        w = rng.uniform(70, 160)
        h = rng.uniform(hmin, hmax)
        col = rng.choice(cols)
        box(c, x, base - h, w, h + 4, col, 3, 2)
        for wy in np.arange(base - h + 16, base - 16, 26):
            for wx in np.arange(x + 10, x + w - 14, 22):
                on = rng.random() < lit
                rect(c, wx, wy, 10, 13, "ffd98a" if on else dk(col, .12), .9 if on else .5)
        if rng.random() < .25:
            line(c, ((x + w / 2, base - h), (x + w / 2, base - h - 40)), dk(col, .3), 3)
        x += w + rng.uniform(-10, 14)


def tree_round(c, x, g, s=1., seed=0, cols=("6fb26b", "8cc47a", "5c9a63")):
    rng = random.Random(seed)
    shadow(c, x, g, 90 * s, .2)
    poly(c, [(x - 14 * s, g), (x - 9 * s, g - 170 * s), (x + 9 * s, g - 170 * s), (x + 14 * s, g)], "8a6450", 2.5)
    for k_ in range(9):
        a = rng.uniform(0, math.tau)
        r = rng.uniform(40, 75) * s
        oval(c, x + math.cos(a) * 60 * s, g - 230 * s + math.sin(a) * 50 * s, r, r * .9, rng.choice(cols), 2.5)
    oval(c, x, g - 250 * s, 70 * s, 62 * s, cols[1], 2.5)
    for k_ in range(6):
        oval(c, x + rng.uniform(-70, 70) * s, g - rng.uniform(200, 290) * s, 10 * s, 7 * s, lt(cols[1], .35), 1, .8, out=False)


# ----------------------------------------------------------------- heart object + pianos (shared by several sets/shots)
def dad_page(c, cx, cy, w, state="clean", rot=0.):
    """Dad's handwritten page: 'FOR BEN' title, staves with notes that STOP halfway, 'PART 2 WHEN YOU'RE READY' at the
    bottom, coffee ring. state: clean / crumpled / framed / part3 (a fresh page titled PART 3). (cx, cy) = centre."""
    h = w * 1.3
    c.save(); c.translate(cx, cy); c.rotate(rot)
    if state == "framed":
        box(c, -w * .62, -h * .6, w * 1.24, h * 1.2, "8a5c45", 6)
        box(c, -w * .56, -h * .55, w * 1.12, h * 1.1, "f4ead6", 3, 2)
    pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    if state == "crumpled":
        rng = random.Random(5)
        pts = []
        for k_ in range(16):
            a = k_ / 16 * math.tau
            pts.append((math.cos(a) * w * .5 * rng.uniform(.8, 1.05), math.sin(a) * h * .45 * rng.uniform(.8, 1.05)))
    poly(c, pts, "fffaf0", max(1.5, w * .012))
    if state == "crumpled":
        for k_ in range(7):
            a = k_ * .9
            line(c, ((0, 0), (math.cos(a) * w * .42, math.sin(a) * h * .38)), "d8ccb8", max(1, w * .008))
    ink = "2d3561"
    lw = max(1., w * .007)
    title = "PART 3" if state == "part3" else "FOR BEN"
    c.save(); c.rotate(-.03)
    label(c, title, 0, -h * .37, w * .1, ink, font="Comic Sans MS")
    c.restore()
    n_st = 5
    for s_ in range(n_st):
        y0 = -h * .27 + s_ * h * .12
        for l_ in range(5):
            line(c, ((-w * .42, y0 + l_ * w * .016), (w * .42, y0 + l_ * w * .016)), "8d96b8", max(.8, w * .003))
        stop = 1. if s_ < 2 else (.45 if s_ == 2 else 0.)          # the song stops in the middle of staff 3
        if state == "part3":
            stop = 1. if s_ < 1 else (.3 if s_ == 1 else 0.)
        k_n = int(10 * stop)
        rng = random.Random(s_ + (9 if state == "part3" else 0))
        for k_ in range(k_n):
            nx = -w * .36 + k_ * w * .076
            ny = y0 + rng.randint(-1, 5) * w * .008
            oval(c, nx, ny, w * .014, w * .01, ink, 1, out=False)
            line(c, ((nx + w * .012, ny), (nx + w * .012, ny - w * .06)), ink, lw)
        if 0 < stop < 1:
            line(c, ((-w * .36 + k_n * w * .076, y0 - w * .01), (-w * .36 + k_n * w * .076 + w * .02, y0 + w * .07)),
                 ink, lw)
    if state != "part3":
        label(c, "PART 2 WHEN YOU'RE READY", 0, h * .4, w * .058, ink, font="Comic Sans MS")
        c.arc(w * .26, h * .16, w * .1, 0, math.tau)
        c.set_source_rgba(*I.C("b98a5c"), .45); c.set_line_width(max(1.5, w * .012)); c.stroke()
    c.restore()


def upright_piano(c, x, g, s=1., col="6b3f2e", page=False, dust=False, extras=True, lid_open=True):
    """Old upright piano, front view, centred at x, feet on g. s=1: 1.5 m wide, 1.3 m tall. Returns key points."""
    u = PPM * s
    w, h = 1.5 * u, 1.3 * u
    x0, top = x - w / 2, g - h
    shadow(c, x, g, w * .6, .3)
    box(c, x0, top, w, h, col, 10)                                          # case
    box(c, x0 - 10, top - 14, w + 20, 26, lt(col, .12), 6)                  # top lid
    box(c, x0 + 26, top + 40, w - 52, h * .34, dk(col, .15), 6)              # upper panel
    for k_ in range(3):                                                     # carved panel lines
        box(c, x0 + 46 + k_ * (w - 92) / 3, top + 58, (w - 92) / 3 - 14, h * .34 - 36, lt(col, .06), 8, 2)
    for k_ in (-1, 1):                                                      # brass candle sconces
        sx = x + k_ * w * .42
        line(c, ((sx, top + 70), (sx + k_ * 24, top + 96)), "c79a3e", 5)
        box(c, sx + k_ * 24 - 8, top + 74, 16, 26, "f2e6cc", 3, 2)
    ky = top + h * .48                                                      # keybed
    box(c, x0 - 18, ky - 8, w + 36, 26, lt(col, .08), 5)
    box(c, x0 + 14, ky + 14, w - 28, .11 * u, "fffdf6", 3, 2)               # white keys
    nk = 36
    kw = (w - 28) / nk
    for k_ in range(nk + 1):
        line(c, ((x0 + 14 + k_ * kw, ky + 16), (x0 + 14 + k_ * kw, ky + 14 + .11 * u)), "c9c3b8", 1.4)
    for k_ in range(nk):
        if k_ % 7 in (0, 1, 3, 4, 5):
            rect(c, x0 + 14 + (k_ + .62) * kw, ky + 14, kw * .72, .065 * u, "201a24")
    box(c, x0 - 18, ky + 14 + .11 * u, w + 36, 30, col, 5)                  # key slip
    box(c, x0 + 30, ky + 60 + .11 * u, w - 60, g - ky - 90 - .11 * u, dk(col, .08), 6)   # lower panel
    for k_ in (-1, 1):                                                      # legs / toe blocks
        box(c, x + k_ * (w / 2 - 20) - 18, ky + 40, 36, g - ky - 40, lt(col, .05), 6)
    for k_ in (-1, 0, 1):                                                   # pedals
        oval(c, x + k_ * 34, g - 22, 12, 6, "d8b45a", 2)
    stand_y = top + 40 + h * .34 - 6                                        # music desk ledge
    box(c, x - w * .3, stand_y - 4, w * .6, 14, lt(col, .1), 4)
    pts = dict(keys=(x, ky + 14), keys_w=w - 28, stand=(x, stand_y - .17 * u), page_w=.23 * u, top=(x, top - 14),
               bench_x=x, left=x0, right=x0 + w)
    if extras:
        mx = x + w * .3                                                     # metronome + photo + plant on the lid
        poly(c, [(mx - 22, top - 14), (mx + 22, top - 14), (mx + 10, top - 92), (mx - 10, top - 92)], "a8743f", 2)
        line(c, ((mx, top - 22), (mx + 9, top - 84)), "3a3a44", 2.5)
        wall_frame(c, x - w * .36, top - 104, 80, 90, "family")
        oval(c, x - w * .06, top - 30, 18, 14, "6aa8c8", 2)                 # little vase
        line(c, ((x - w * .06, top - 40), (x - w * .1, top - 80)), "4f8a5c", 2.5)
        oval(c, x - w * .1, top - 84, 9, 9, "f2c14e", 1.5)
    if dust:
        for k_ in range(40):
            rng = random.Random(k_)
            oval(c, x0 + rng.uniform(0, w), top - 12 + rng.uniform(-3, 3), 2, 1.2, "e8e0d0", 1, .6, out=False)
    if page:
        dad_page(c, x, stand_y - .17 * u, .23 * u)
    return pts


def piano_bench(c, x, g, s=1., col="6b3f2e", w_m=.95):
    u = PPM * s
    w, sh = w_m * u, .5 * u
    shadow(c, x, g, w * .55)
    for k_ in (-1, 1):
        box(c, x + k_ * (w / 2 - 14) - 9, g - sh, 18, sh, dk(col, .05), 4)
    box(c, x - w / 2, g - sh - 22, w, 30, lt(col, .05), 7)
    box(c, x - w / 2 + 8, g - sh - 34, w - 16, 16, "8c2f3a", 7, 2)        # red cushion
    return g - sh - 34                                                    # seat top (hip line)


def grand_piano(c, x, g, s=1., col="1d1b24", d=1, lid=True, shine=True):
    """Concert grand, side view (keyboard toward d), centred at x. 2.2 m long. Returns key points."""
    u = PPM * s
    L_, hh = 2.2 * u, 1.0 * u
    kx = x + d * L_ * .45                                                 # keyboard end
    tail = x - d * L_ * .55
    cy = g - .72 * u                                                       # rim top line
    shadow(c, x, g, L_ * .55, .35)
    for lx in (kx - d * .12 * u, tail + d * .35 * u, x - d * .05 * u):      # legs
        box(c, lx - 12, cy + .2 * u, 24, g - cy - .2 * u, col, 5)
        oval(c, lx, g - 4, 16, 6, "c9a24a", 2)
    box(c, x - .05 * u - 6, cy + .32 * u, 12, .3 * u, "c9a24a", 3, 1.5)   # pedal lyre
    rim = [(kx, cy), (kx, cy + .22 * u), (tail + d * .25 * u, cy + .22 * u), (tail, cy + .12 * u), (tail, cy)]
    poly(c, rim, col, 3)
    if lid:
        poly(c, [(kx - d * .2 * u, cy), (tail + d * .02 * u, cy - .02 * u), (tail + d * .55 * u, cy - .72 * u)], lt(col, .1), 3)
        line(c, ((x + d * .05 * u, cy), (tail + d * .55 * u - d * .02 * u, cy - .66 * u)), "c9a24a", 4)   # prop stick
    box(c, min(kx, kx + d * .18 * u) - 2, cy - .02 * u, .2 * u, .1 * u, "fffdf6", 2, 2)     # keys (side)
    rect(c, min(kx, kx + d * .18 * u), cy - .02 * u, .2 * u, .025 * u, "201a24")
    box(c, kx - (0 if d > 0 else .03 * u) - (.03 * u if d > 0 else 0) * 0, cy - .2 * u, .03 * u, .2 * u, col, 3, 2)   # music desk
    if shine:
        line(c, ((tail + d * .3 * u, cy + .06 * u), (kx - d * .3 * u, cy + .06 * u)), "6a6680", 3, .7)
    return dict(keys=(kx + d * .1 * u, cy - .02 * u), stand=(kx, cy - .2 * u), bench_x=kx + d * .55 * u, top=cy)


def grand_front(c, x, g, s=1., col="1d1b24", lid=True, page=None):
    """Concert grand seen from the audience side at ~3/4: keyboard toward the viewer-left, lid open. Wide hero shots."""
    u = PPM * s
    w = 1.6 * u
    cy = g - .74 * u
    shadow(c, x, g, w * .7, .35)
    for lx in (x - w * .42, x + w * .38, x + w * .05):
        box(c, lx - 13, cy + .16 * u, 26, g - cy - .16 * u, col, 5)
        oval(c, lx, g - 4, 17, 6, "c9a24a", 2)
    body = [(x - w * .5, cy), (x + w * .2, cy - .1 * u), (x + w * .5, cy - .02 * u), (x + w * .52, cy + .1 * u),
            (x + w * .3, cy + .2 * u), (x - w * .5, cy + .2 * u)]
    poly(c, body, col, 3)
    if lid:
        poly(c, [(x - w * .3, cy - .02 * u), (x + w * .45, cy - .06 * u), (x + w * .2, cy - .95 * u)], lt(col, .12), 3)
        line(c, ((x + w * .1, cy - .05 * u), (x + w * .19, cy - .86 * u)), "c9a24a", 4)
        halo(c, x + w * .12, cy - .5 * u, w * .25, .3 * u, "ffffff", .12)
    box(c, x - w * .52, cy - .02 * u, w * .55, .09 * u, "fffdf6", 3, 2)        # keyboard strip
    for k_ in range(30):
        if k_ % 7 in (0, 1, 3, 4, 5):
            rect(c, x - w * .5 + (k_ + .6) * w * .53 / 30, cy - .02 * u, w * .53 / 30 * .6, .05 * u, "201a24")
    box(c, x - w * .45, cy - .26 * u, w * .4, .2 * u, col, 4, 2)               # music desk
    if page:
        dad_page(c, x - w * .25, cy - .17 * u, .2 * u, page)
    line(c, ((x - w * .45, cy + .1 * u), (x + w * .4, cy + .08 * u)), "6a6680", 3, .6)
    return dict(keys=(x - w * .25, cy), keys_w=w * .53, stand=(x - w * .25, cy - .16 * u), bench_x=x - w * .25, top=cy)


# ----------------------------------------------------------------- layers / grades / bake
class Layers:
    def __init__(self, tod):
        self.tod = tod
        self.surf = {k: cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H) for k in ("sky", "far", "mid", "near")}
        self.ctx = {k: cairo.Context(v) for k, v in self.surf.items()}
        self.lights = []
        self.post = []

    def light(self, layer, x, y, r, col="ffcf86", a=.7):
        self.lights.append((layer, x, y, r, col, a))


def _arr(s):
    s.flush()
    return np.ndarray((H, W, 4), np.uint8, s.get_data())


def _grade(L, kind):
    for k in ("sky", "far", "mid", "near"):
        a = _arr(L.surf[k])
        f = a.astype(np.float32)
        al = f[..., 3:4] / 255
        if kind == "night":
            lum = f[..., :3].mean(axis=2, keepdims=True)
            f[..., :3] = f[..., :3] * .3 + lum * .1
            f[..., 0] = f[..., 0] * 1.45 + 16 * al[..., 0]     # B
            f[..., 1] = f[..., 1] * 1.0 + 4 * al[..., 0]       # G
            f[..., 2] = f[..., 2] * .95 + 2 * al[..., 0]       # R
        else:                                                   # dusk: warm, a little lower
            f[..., 0] = f[..., 0] * .86
            f[..., 1] = f[..., 1] * .93
            f[..., 2] = f[..., 2] * 1.02 + 6 * al[..., 0]
        f[..., :3] = np.minimum(f[..., :3], f[..., 3:4])
        a[:] = np.clip(f, 0, 255).astype(np.uint8)
        L.surf[k].mark_dirty()
    for layer, x, y, r, col, a in L.lights:
        c = L.ctx[layer]
        c.save(); c.set_operator(cairo.OPERATOR_ADD)
        halo(c, x, y, r, r * .85, col, a * (.55 if kind == "night" else .3))
        halo(c, x, y, r * .3, r * .28, "fff1cf", a * (.8 if kind == "night" else .4))
        c.restore()
    for fn in L.post:
        fn(L)


def _to_rgba(s):
    a = _arr(s).astype(np.float32)
    al = a[..., 3:4]
    rgbv = np.where(al > 0, a[..., :3] * 255 / np.maximum(al, 1), 0)
    out = np.concatenate([rgbv[..., ::-1], al], axis=2)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")


DRAW, MARKS, WALK, NATIVE = {}, {}, {}, set()


def stage(name, marks=None, walk=None, native=False):
    """Register a painter fn(L, o). native=True: the painter draws its own night (no generic grade)."""
    def wrap(fn):
        DRAW[name] = fn
        if marks is not None:
            MARKS[name] = marks
        if walk is not None:
            WALK[name] = walk
        if native:
            NATIVE.add(name)
        return fn
    return wrap


def mk(floor, stand, yv=350, yref=F, href=443, **kw):
    """MARKS entry. stand values: x (on `floor`) or (x, y). hs per stand from the depth line through yv."""
    st = {k: (v if isinstance(v, tuple) else (v, floor)) for k, v in stand.items()}
    d = dict(floor_y=floor, stand=st, yv=yv, yref=yref, href=href, seats=kw.pop("seats", {}))
    d["hs"] = {k: round(href * (y - yv) / (yref - yv)) for k, (x, y) in st.items()}
    d.update(kw)
    return d


def hs_at(name, y):
    m = MARKS[name.split("+")[0].split(":")[0]]
    return m["href"] * (y - m["yv"]) / (m["yref"] - m["yv"])


def rc(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


ROOM_FLOOR = [rc(-50, 2450, SEAM - 15, 1400)]


@lru_cache(maxsize=2)
def _layers(name, tod, options):
    if tod not in TIMES:
        raise ValueError(tod)
    L = Layers(tod if name in NATIVE else {"storm":"dusk","sunrise":"day"}.get(tod,tod))
    opts = dict(options)
    DRAW[name](L, opts)
    if tod != "day" and name not in NATIVE:
        _grade(L, "night" if tod=="storm" else tod)
    far = _to_rgba(L.surf["sky"])
    far.alpha_composite(_to_rgba(L.surf["far"]))
    mid, near = _to_rgba(L.surf["mid"]), _to_rgba(L.surf["near"])
    comp = far.copy()
    comp.alpha_composite(mid)
    movable = {}
    if name == "river_bridge" and opts.get("broken", tod in ("storm","night") or opts.get("variant")=="broken"):
        from la_sets_city import bridge_bus, tow_truck
        for key, draw in (("tow",tow_truck),("bus",bridge_bus)):
            if opts.get(key,True):
                surface = cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
                draw(cairo.Context(surface))
                movable[key] = _to_rgba(surface)
                comp.alpha_composite(movable[key])
    comp.alpha_composite(near)
    vig = Image.radial_gradient("L").resize((W, H))
    dark_ = Image.new("RGBA", (W, H), (18, 20, 40, 0))
    dark_.putalpha(vig.point(lambda v: int(max(0, v - 150) * (.3 if tod == "day" else .6))))
    comp.alpha_composite(dark_)
    return dict(far=far.convert("RGB"), mid=mid, near=near, comp=comp.convert("RGB"), movable=movable)


def split(stage_key):
    base, _, opt = stage_key.partition("+")
    name, _, tod = base.partition(":")
    default="dusk" if opt in ("blackout","crash") else "night" if name=="festival_square" else "day"
    return name, tod or default, opt


def bake_layers(name, tod="day", **opts):
    name,tod,opts = _resolve(name,tod,opts)
    d = _layers(name, tod, tuple(sorted(opts.items())))
    return dict(far=d["far"], mid=d["mid"], **d["movable"], near=d["near"])


@lru_cache(maxsize=4)
def _bake(name, tod, blur, options):
    im = _layers(name, tod, options)["comp"]
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im


def _resolve(name,tod,opts):
    base,time,variant=split(name)
    if variant:
        opts.setdefault("variant",variant)
    if ":" in name or tod=="day" and (variant or base=="festival_square"):
        tod=time
    return base,tod,opts


def bake(name, tod="day", blur=0, **opts):
    name,tod,opts = _resolve(name,tod,opts)
    return _bake(name, tod, blur, tuple(sorted(opts.items())))


def sheet(items, path, cols=2, cw=786):
    ch = round(cw * H / W)
    rows = math.ceil(len(items) / cols)
    out = Image.new("RGB", (cols * cw + (cols + 1) * 6, rows * (ch + 6) + 6), "white")
    d = ImageDraw.Draw(out)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 26)
    except OSError:
        font = ImageFont.load_default()
    for i, (lab, im) in enumerate(items):
        x, y = 6 + (i % cols) * (cw + 6), 6 + (i // cols) * (ch + 6)
        if isinstance(im, Path):
            with Image.open(im) as frame:
                out.paste(frame.resize((cw, ch), Image.LANCZOS), (x,y))
        else:
            out.paste(im.resize((cw, ch), Image.LANCZOS), (x,y))
        d.rectangle((x, y, x + len(lab) * 16 + 20, y + 38), fill=(20, 20, 30))
        d.text((x + 10, y + 5), lab, fill="white", font=font)
    out.save(path)


def walk_overlay(im, name):
    """Debug: draw WALK floor polygons (green) and blocks (red) + stand marks on a copy of a baked set."""
    im = im.copy().convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    z = WALK.get(name, {})
    for p in z.get("floor", []):
        d.polygon([tuple(map(int, q)) for q in p], fill=(40, 220, 90, 60), outline=(20, 160, 60, 255))
    for lab, x0, x1, top, base in z.get("block", []):
        d.rectangle((x0, top, x1, base), outline=(230, 40, 40, 255), width=4)
    for k, (x, y) in MARKS.get(name, {}).get("stand", {}).items():
        hs = MARKS[name]["hs"][k]
        d.line((x, y, x, y - hs), fill=(30, 90, 230, 255), width=5)
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(30, 90, 230, 255))
    im.alpha_composite(ov)
    return im.convert("RGB")


GROUPS = {}


def _load():
    import importlib
    for g in ("home", "school", "town", "city"):
        try:
            m = importlib.import_module("la_sets_" + g)
        except ModuleNotFoundError as e:
            if e.name != "la_sets_" + g:
                raise
            continue
        GROUPS[g] = m.NAMES
    # The ditch, crash and broken crossing have different footprints from their base plates.
    for keys in GROUPS.values():
        for key in keys:
            name,tod,variant=split(key)
            if key==name:
                continue
            MARKS[key]=MARKS[name]
            WALK[key]=WALK[name]
            if variant=="ditch":
                WALK[key]=dict(floor=[rc(0,W,970,H)],block=[("ditch",1026,2050,982,1200)])
                MARKS[key]=mk(1060,dict(lift=667,giant=753,crowd=2110),yref=1060,href=258,
                              ditch=(1550,1080),truck=(1430,1069))
            if variant=="crash":
                WALK[key]=dict(WALK[name],block=WALK[name]["block"]+[("van",514,1405,882,988)])
            if name=="river_bridge":
                WALK[key]=dict(WALK[name],block=[("bus",990,1510,846,929),("tow",79,609,846,929)])
                MARKS[key]=dict(MARKS[name],bumper=(996,839),roof=(1059,567),sleeve=(1679,774),eye=(2160,1024))
            if variant:
                MARKS[name+"+"+variant]=MARKS[key]
                WALK[name+"+"+variant]=WALK[key]
    WALK["river_bridge"]=dict(floor=[rc(0,W,780,1000)],block=[])


# A shot may import a prop module first. Finish registration after that module
# has defined its painters, so cyclic imports never expose half-built tables.
_first_painter = next((n for n in ("la_sets_home","la_sets_school","la_sets_town","la_sets_city")
                       if n in sys.modules), None)


def painter_ready(module):
    if module == _first_painter and not GROUPS:
        _load()


if __name__ != "__main__" and _first_painter is None:
    _load()


def _main():
    os.makedirs(HERE / "assets", exist_ok=True)
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    walk = "--walk" in sys.argv
    groups = {g: v for g, v in GROUPS.items() if g in args} or (GROUPS if not args else {})
    keys = [a for a in args if a not in GROUPS]
    jobs = [(g, k) for g, ks in groups.items() for k in ks] + [("x", k) for k in keys]
    by = {}
    for g, key in jobs:
        name, tod, variant = split(key)
        im = bake(name, tod, variant=variant)
        fn = f"sets_{name}.png" if tod == "day" else f"sets_{name}_{tod}.png"
        if variant:
            fn = fn[:-4]+"_"+variant+".png"
        if walk:
            im = walk_overlay(im,name)
        path = HERE / "assets" / fn
        im.save(path)
        by.setdefault(g, []).append((key, path))
        print("wrote", fn, flush=True)
    for g, items in by.items():
        if g != "x":
            sheet(items, HERE / "assets" / f"sets_sheet_{g}{'_walk' if walk else ''}.png")
            print("wrote", f"sets_sheet_{g}.png")


if __name__ == "__main__":
    import la_sets
    la_sets._main()
