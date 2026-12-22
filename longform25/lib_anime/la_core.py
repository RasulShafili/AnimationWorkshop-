"""lib_anime core — reusable set library engine (libA, 2026-12-21). Pattern from island/is_sets.py (approved look:
bright IFNation vector + dramatic anime skies and light). Films import `sets_lib`, never this file directly.

World 2400x1350, people line F = 1120, PPM = 251.7 px/m at F (a 1.71 m teen = HREF 430 px there).
One camera for the whole library: horizon YV = 560, eye 2.22 m, FOC 1088 (p = FOC/z; F is z = 4.32 m), so plates cut
together. Rooms are real 3D boxes drawn with pt(x, h, z): back wall, side walls, ceiling with lights, perspective floor. Depth scale P(y, yv) = PPM*(y-yv)/(F-yv):
an object standing on floor point y is P(y) px per metre. Camera eye height = (F-yv)/PPM metres.
One-point perspective: vanishing point (VX, yv), VX = 1200. World x (m, 0 = centre) at floor depth y -> VX + X*P(y).

FURNITURE IS CAST-FITTED (owner seated rule): house rigs sit with seat_top ~.15-.18 Hs, so every chair / sofa / bench /
bed in the library has its seat at SEAT_M = .30 m (= .175 x 1.71 m) and tables at TABLE_M = .62 m, school desks .62 m,
counters .86 m. Doors 2.05 m, windows, cars, trees, shelves keep real sizes.

Stage key: "name[:tod][+variant][+p<N>][+c<N>][+empty][+no<layer>][+with<layer>]"
  tod      day | dusk | night  (also sunrise / storm / red for exteriors)
  p<N>     palette index (each set has 3: p0, p1, p2); or pass a dict to the set function
  c<N>     clutter 0 (clean, ~10 props) | 1 (default, ~15) | 2 (busy, ~20)
  empty    no baked people (crowds, far extras) and no loose hand props a shot may animate (cups, books on tables...)
Layers: sky, far, mid (floor + furniture), fronts (depth-sorted occluders: desks/tables/counters drawn OVER people whose
feet are behind their base y), movable layers, near (frame-edge foreground, drawn over everything)."""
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
for _p in (str(HERE), str(HERE.parent / "ifn")):
    if _p not in sys.path:
        sys.path.append(_p)
import ifnlib as I

W, H = 2400, 1350
SEAM, F = 1000, 1120
VX = 1200
PPM = 365 / 1.45
BEN_M = 1.71
HREF = round(BEN_M * PPM)
INK = "3a2f3e"
CREAM = "fff4dc"
TIMES = ("day", "dusk", "night", "sunrise", "storm", "red")
SEAT_M, TABLE_M, DESK_M, COUNTER_M, BED_M = .30, .62, .62, .86, .34
YV = 560                       # library horizon (all sets unless a set says otherwise)
EYE = (F - YV) / PPM           # camera eye height, m (2.22)
FOC = 1088.                    # p = FOC / z  (z = metres from the camera; F is z = 4.32 m)


def pz(z):
    """px per metre at camera distance z (m)."""
    return FOC / z


def zy(z, yv=YV):
    """floor y at camera distance z."""
    return yv + FOC * (F - yv) / PPM / z


def yz(y, yv=YV):
    """camera distance z of floor point y."""
    return FOC * (F - yv) / PPM / (y - yv)


def pt(xm, hm, z, yv=YV):
    """3D -> screen: world x (m from centre), height above floor (m), distance z (m)."""
    p = FOC / z
    return VX + xm * p, yv + p * ((F - yv) / PPM - hm)


def P(y, yv=YV):
    """px per metre at floor depth y (PPM at F)."""
    return PPM * (y - yv) / (F - yv)


def M(m):
    return m * PPM


def X(xm, y, yv=YV):
    """screen x of world x (metres from the centre line) at floor depth y."""
    return VX + xm * P(y, yv)


def floor_at(p, yv=YV):
    """floor y where the scale is p px/m."""
    return yv + p * (F - yv) / PPM


def up(y, hm, yv=YV):
    """screen y of a point hm metres above floor point y."""
    return y - hm * P(y, yv)


def hexmix(a, b, t):
    return "".join(f"{round(v * 255):02x}" for v in I.mix(I.C(a), I.C(b), t))


def dk(col, t=.3):
    return hexmix(col, "1a1626", t)


def lt(col, t=.35):
    return hexmix(col, "ffffff", t)


def halo(c, x, y, rx, ry, color, strength):
    c.save()
    c.translate(x, y)
    c.scale(max(rx, 1), max(ry, 1))
    paint = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    paint.add_color_stop_rgba(0, *I.C(color), strength)
    paint.add_color_stop_rgba(1, *I.C(color), 0)
    c.arc(0, 0, 1, 0, math.tau)
    c.set_source(paint)
    c.fill()
    c.restore()


# ----------------------------------------------------------------- drawing helpers (thin dark-tone outlines = house look)
def fin(c, col, lw=3., a=1.):
    r = I.C(col)
    c.set_source_rgba(*r, a)
    c.fill_preserve()
    c.set_source_rgba(*I.mix(r, I.C(INK), .44), a)
    c.set_line_width(lw)
    c.stroke()


def box(c, x, y, w, h, col, r=8, lw=3., a=1.):
    I.rrect(c, x, y, w, h, max(0, min(r, abs(w) / 2, abs(h) / 2)))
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
    I.ell(c, x, y, max(rx, .1), max(ry, .1))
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


def label(c, text, x, y, size=32, col=INK, bold=True, font="Nunito", anchor="c"):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(text)
    dx = {"c": e.x_advance / 2, "l": 0, "r": e.x_advance}[anchor]
    c.move_to(x - dx, y)
    c.set_source_rgb(*I.C(col))
    c.show_text(text)
    return e.x_advance


def shadow(c, x, y, w, a=.22):
    halo(c, x, y, w, max(8, w * .09), "4a3a50", a)


def asset(mod, c, x, ground, d=1, st=None, s=PPM):
    mod.draw(c, x, ground, s, d, st or {})


def floor_lines(c, y0, y1, col, step=230, vx=1200, k=.65, rows=(1040, 1100, 1190, 1310), w=2, a=1.):
    for x in range(-900, 3301, step):
        line(c, ((vx + (x - vx) * k, y0), (x, y1)), col, w, a)
    for y in rows:
        if y0 < y < y1:
            line(c, ((0, y), (W, y)), col, w, a)


def wall_frame(c, x, y, w, h, kind="landscape", seed=0, frame="9a6a48"):
    """Small framed picture on a wall (no real artwork)."""
    rng = random.Random(seed)
    box(c, x, y, w, h, frame, 4)
    box(c, x + 9, y + 9, w - 18, h - 18, CREAM, 2)
    ix, iy, iw, ih = x + 16, y + 16, w - 32, h - 32
    c.save(); c.rectangle(ix, iy, iw, ih); c.clip()
    if kind == "landscape":
        grad(c, ix, iy, iw, ih, "ffd9a8", "fff1d6")
        poly(c, [(ix, iy + ih), (ix + iw * .35, iy + ih * .45), (ix + iw * .6, iy + ih * .7), (ix + iw * .8, iy + ih * .5),
                 (ix + iw, iy + ih)], "9cbf7a", 2)
        oval(c, ix + iw * .72, iy + ih * .3, iw * .09, iw * .09, "f2a93b", 2)
    elif kind == "family":
        grad(c, ix, iy, iw, ih, "ffe3c4", "f6c9a8")
        for dx, s_, col in ((.26, 1., "c8714f"), (.5, .62, "2879dc"), (.74, .9, "9a6b8f")):
            hx, hy = ix + iw * dx, iy + ih * (.55 - .12 * s_)
            box(c, hx - iw * .1 * s_, hy + ih * .1, iw * .2 * s_, ih, col, 6, 1.5)
            oval(c, hx, hy, iw * .09 * s_, iw * .09 * s_, "1b1820", 1.5)
    else:
        grad(c, ix, iy, iw, ih, "fbefe0", "f3e0c6")
        for _ in range(3):
            oval(c, ix + iw * rng.uniform(.2, .8), iy + ih * rng.uniform(.25, .75), iw * .18, iw * .18,
                 rng.choice(("ef8a6b", "f7d77a", "9cbf7a", "c7b2e0")), 1.5, .85)
    c.restore()


def wall_clock(c, x, y, r=44, rim="c8714f"):
    oval(c, x, y, r, r, rim)
    oval(c, x, y, r * .84, r * .84, "fffdf6")
    for i in range(12):
        a = i * math.tau / 12
        oval(c, x + r * .68 * math.sin(a), y - r * .68 * math.cos(a), 2, 2, INK, 1, out=False)
    line(c, ((x, y), (x + r * .32, y - r * .2)), INK, 4)
    line(c, ((x, y), (x - r * .06, y - r * .56)), INK, 3)


def plant(c, x, g, s=1., kind=0, pot="cb805f"):
    rng = random.Random(kind * 7 + int(x))
    shadow(c, x, g, 50 * s, .2)
    for _ in range(9):
        a = -math.pi / 2 + rng.uniform(-1.1, 1.1)
        ln = rng.uniform(70, 130) * s
        ex, ey = x + math.cos(a) * ln, g - 60 * s + math.sin(a) * ln
        line(c, ((x, g - 55 * s), (ex, ey)), "5f8a45", 3 * s)
        c.save(); c.translate(ex, ey); c.rotate(a + math.pi / 2)
        oval(c, 0, 0, 15 * s, 30 * s, rng.choice(("7aa35c", "8fb86a", "9cbf7a", "6e9a52")), 2)
        c.restore()
    poly(c, [(x - 38 * s, g - 62 * s), (x + 38 * s, g - 62 * s), (x + 27 * s, g), (x - 27 * s, g)], pot, 2.5)
    box(c, x - 42 * s, g - 66 * s, 84 * s, 13 * s, lt(pot, .2), 4, 2.5)


def books_row(c, x, y, n=8, seed=0, h0=60):
    rng = random.Random(seed)
    for _ in range(n):
        h = rng.uniform(h0 * .7, h0 * 1.1)
        w = rng.uniform(16, 26)
        box(c, x, y - h, w, h, rng.choice(("ef8a6b", "9cbf7a", "f7d77a", "c7b2e0", "c8714f", "f4a3b4", "8fd0f0")), 2, 2)
        line(c, ((x + 3, y - h * .22), (x + w - 3, y - h * .22)), CREAM, 1.5)
        x += w + 2
    return x


def poster(c, x, y, w, h, title, col, sub=None, txt="fffdf6"):
    box(c, x, y, w, h, CREAM, 3)
    box(c, x + 7, y + 7, w - 14, h - 14, col, 2, 2)
    label(c, title, x + w / 2, y + h * .32, min(w * .15, 34) if len(title) > 6 else min(w * .2, 40), txt)
    if sub:
        label(c, sub, x + w / 2, y + h * .32 + min(w * .13, 28), min(w * .1, 22), txt)
    for dy, ln in ((.62, .67), (.74, .54), (.86, .62)):
        line(c, ((x + w * .18, y + h * dy), (x + w * ln, y + h * dy)), txt, 2, .8)
    oval(c, x + w / 2, y + 5, 6, 6, "d0453d", 1.5)


SKY = dict(day=("6cc4ef", "d9f2f5"), dusk=("8c6fb5", "ffc27a"), night=("0f1838", "2d3c74"), sunrise=("f0a7b9", "ffe0a8"))


def sky(c, x, y, w, h, tod, clouds=True, seed=3, sun=None):
    top, bot = SKY[tod]
    grad(c, x, y, w, h, top, bot)
    rng = random.Random(seed)
    if tod in ("dusk", "sunrise") and sun:
        sx, sy, sr = sun
        halo(c, sx, sy, sr * 5, sr * 3.2, "ffe2a0", .6)
        oval(c, sx, sy, sr, sr, "fff0b8" if tod == "sunrise" else "ffd36b", 1, out=False)
    if tod == "night":
        for _ in range(int(w * h / 9000)):
            oval(c, x + rng.uniform(0, w), y + rng.uniform(0, h * .7), 1.6, 1.6, "ffffff", 1, rng.uniform(.4, .9), out=False)
        if sun:
            oval(c, sun[0], sun[1], sun[2] * .7, sun[2] * .7, "fff3cf", 1, out=False)
            halo(c, sun[0], sun[1], sun[2] * 3, sun[2] * 3, "fff3cf", .25)
    elif clouds:
        for _ in range(max(2, int(w / 520))):
            cx, cy, s = x + rng.uniform(.05, .95) * w, y + rng.uniform(.12, .45) * h, rng.uniform(.6, 1.1)
            col = dict(day="fffaf2", dusk="ffd2b8", sunrise="ffe6e0")[tod]
            for dx, dy, r in ((-60, 8, 40), (-15, -14, 55), (40, -4, 46), (80, 12, 32)):
                oval(c, cx + dx * s, cy + dy * s, r * s * 1.25, r * s, col, 1, .95, out=False)


def tree_round(c, x, g, s=1., seed=0, cols=("7aa35c", "9cbf7a", "6a9450"), bare=False):
    """Round summer tree, trunk base on g. s=1 → ~3.4 m tall."""
    rng = random.Random(seed)
    shadow(c, x, g, 90 * s, .2)
    poly(c, [(x - 16 * s, g), (x - 9 * s, g - 175 * s), (x + 9 * s, g - 175 * s), (x + 16 * s, g)], "8a6450", 2.5)
    if bare:
        for a, ln in ((-2.2, 120), (-1.9, 150), (-1.2, 140), (-.9, 110), (-1.55, 170)):
            ex, ey = x + math.cos(a) * ln * s, g - 170 * s + math.sin(a) * ln * s
            line(c, ((x, g - 160 * s), (ex, ey)), "8a6450", 9 * s)
        return
    for _ in range(9):
        a = rng.uniform(0, math.tau)
        r = rng.uniform(40, 75) * s
        oval(c, x + math.cos(a) * 60 * s, g - 230 * s + math.sin(a) * 50 * s, r, r * .9, rng.choice(cols), 2.5)
    oval(c, x, g - 250 * s, 70 * s, 62 * s, cols[1], 2.5)
    for _ in range(6):
        oval(c, x + rng.uniform(-70, 70) * s, g - rng.uniform(200, 290) * s, 10 * s, 7 * s, lt(cols[1], .35), 1, .8, out=False)


def house_row(c, base, rng, x0=-60, x1=2460, cols=("f3c9a0", "f7e1a8", "e9b7a8", "d8d7a0", "f2d4c4"),
              roofs=("c8714f", "9a6b8f", "b0574a", "8a6a55"), hmin=150, hmax=230, lit=0.):
    """Far suburban houses (small, simple), bases on `base`."""
    x = x0
    while x < x1:
        w = rng.uniform(190, 280)
        h = rng.uniform(hmin, hmax)
        col, roof = rng.choice(cols), rng.choice(roofs)
        box(c, x, base - h, w, h, col, 3, 2)
        poly(c, [(x - 14, base - h + 4), (x + w / 2, base - h - h * .45), (x + w + 14, base - h + 4)], roof, 2)
        for k in range(2):
            wx = x + w * (.2 + .42 * k)
            on = rng.random() < lit
            box(c, wx, base - h * .7, w * .2, h * .28, "ffd98a" if on else "cfe8f2", 2, 1.5)
        box(c, x + w * .44, base - h * .42, w * .14, h * .42, dk(col, .25), 2, 1.5)
        x += w + rng.uniform(30, 90)


def hedge(c, x0, x1, base, h, col="7aa35c", seed=1):
    rng = random.Random(seed)
    box(c, x0, base - h, x1 - x0, h, col, 18, 2.5)
    for x in np.arange(x0 + 20, x1 - 10, 46):
        oval(c, x, base - h + rng.uniform(-4, 6), 32, 22, lt(col, .12), 1.5, out=False)


def string_lights(c, x0, y0, x1, y1, sag=40, n=14, cols=("ffd86b", "ef8a6b", "f4a3b4", "bfe3c2", "fff4dc"), glow=False):
    pts = [(x0 + (x1 - x0) * k / 40, y0 + (y1 - y0) * k / 40 + sag * math.sin(math.pi * k / 40)) for k in range(41)]
    line(c, pts, "5a4a50", 2)
    for i in range(n):
        u = (i + .5) / n
        px = x0 + (x1 - x0) * u
        py = y0 + (y1 - y0) * u + sag * math.sin(math.pi * u) + 9
        col = cols[i % len(cols)]
        if glow:
            halo(c, px, py, 26, 26, col, .45)
        oval(c, px, py, 7, 10, col, 1.5)


def crowd(c, x0, x1, y, s, rng, cols=("ef8a6b", "f7d77a", "9cbf7a", "c7b2e0", "f4a3b4", "e9e2d0", "c8714f", "9a6b8f",
                                       "ffffff", "f2b733"), dense=1., arms=0., head="1d1a26", gap=None):
    """One row of far spectators: hoodie torso + glossy ball head (no blue). s = head radius px."""
    x = x0 + rng.uniform(0, s)
    while x < x1:
        if gap and gap[0] < x < gap[1]:
            x += s * 2.4
            continue
        col = rng.choice(cols)
        yy = y + rng.uniform(-s * .15, s * .15)
        box(c, x - s * 1.05, yy - s * .2, s * 2.1, s * 1.7, col, s * .6, 1.2)
        if arms and rng.random() < arms:
            line(c, ((x - s * .8, yy), (x - s * 1.2, yy - s * 1.6)), col, s * .45)
            line(c, ((x + s * .8, yy), (x + s * 1.3, yy - s * 1.5)), col, s * .45)
        oval(c, x, yy - s * .9, s, s, head, 1)
        oval(c, x - s * .35, yy - s * 1.2, s * .22, s * .14, "ffffff", 1, .35, out=False)
        x += s * rng.uniform(2.1, 2.6) / dense



# ----------------------------------------------------------------- layers / grades / bake
class Layers:
    def __init__(self, tod, opts):
        self.tod = tod
        self.opts = opts
        self.surf = {k: cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H) for k in ("sky", "far", "mid", "near")}
        self.ctx = {k: cairo.Context(v) for k, v in self.surf.items()}
        self.movable = {}
        self.under = set()
        self.off = set()
        self.fronts = {}        # base y -> surface (depth-sorted occluders)
        self.lights = []
        self.post = []          # fn(L) after the grade (window views, lit screens)
        self.sky_fn = None
        self.interior = False   # gentler night grade for rooms lit by lamps
        self.night_k = None

    @property
    def pal(self):
        return self.opts["pal"]

    @property
    def clutter(self):
        return self.opts["clutter"]

    @property
    def empty(self):
        return self.opts["empty"]

    def light(self, layer, x, y, r, col="ffcf86", a=.7):
        self.lights.append((layer, x, y, r, col, a))

    def layer(self, key, under=False, off=False):
        if key not in self.movable:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            self.movable[key] = s
            self.ctx[key] = cairo.Context(s)
            if under:
                self.under.add(key)
            if off:
                self.off.add(key)
        return self.ctx[key]

    def front(self, base):
        """Occluder layer for furniture whose floor contact is `base`: people with feet y < base are drawn BEFORE it
        (sitting behind a desk), people with feet y >= base after it."""
        base = int(round(base))
        if base not in self.fronts:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            self.fronts[base] = s
            self.ctx[("front", base)] = cairo.Context(s)
        return self.ctx[("front", base)]


def _arr(s):
    s.flush()
    return np.ndarray((H, W, 4), np.uint8, s.get_data())


def _surfaces(L):
    out = [L.surf[k] for k in ("sky", "far", "mid", "near")]
    out += list(L.movable.values()) + list(L.fronts.values())
    return out


def _grade(L, kind, lights_only=False):
    for surf in (() if lights_only else _surfaces(L)):
        a = _arr(surf)
        f = a.astype(np.float32)
        al = f[..., 3:4] / 255
        if kind == "night":
            k = L.night_k or (.52 if L.interior else .3)
            lum = f[..., :3].mean(axis=2, keepdims=True)
            f[..., :3] = f[..., :3] * k + lum * .1
            f[..., 0] = f[..., 0] * 1.45 + 16 * al[..., 0]
            f[..., 1] = f[..., 1] * 1.02 + 4 * al[..., 0]
            f[..., 2] = f[..., 2] * (1.08 if L.interior else .95) + 2 * al[..., 0]
        elif kind == "dusk":
            f[..., 0] = f[..., 0] * .78
            f[..., 1] = f[..., 1] * .88
            f[..., 2] = f[..., 2] * 1.04 + 10 * al[..., 0]
        elif kind == "storm":
            lum = f[..., :3].mean(axis=2, keepdims=True)
            f[..., :3] = f[..., :3] * .38 + lum * .32
            f[..., 0] = f[..., 0] * .95 + 14 * al[..., 0]
            f[..., 1] = f[..., 1] * 1.0 + 16 * al[..., 0]
            f[..., 2] = f[..., 2] * .86 + 6 * al[..., 0]
        elif kind == "red":
            lum = f[..., :3].mean(axis=2, keepdims=True)
            f[..., :3] = f[..., :3] * .5 + lum * .2
            f[..., 0] = f[..., 0] * .55
            f[..., 1] = f[..., 1] * .72
            f[..., 2] = f[..., 2] * 1.12 + 26 * al[..., 0]
        else:
            f[..., 0] = f[..., 0] * .9 + 6 * al[..., 0]
            f[..., 1] = f[..., 1] * .92
            f[..., 2] = f[..., 2] * 1.02 + 10 * al[..., 0]
        f[..., :3] = np.minimum(f[..., :3], f[..., 3:4])
        a[:] = np.clip(f, 0, 255).astype(np.uint8)
        surf.mark_dirty()
    for layer, x, y, r, col, a in L.lights:
        c = L.ctx[layer]
        c.save(); c.set_operator(cairo.OPERATOR_ADD)
        k_ = .55 if kind in ("night", "storm") else .3
        halo(c, x, y, r, r * .85, col, a * k_)
        halo(c, x, y, r * .3, r * .28, "fff1cf", a * (.8 if kind in ("night", "storm") else .4))
        c.restore()


def _to_rgba(s):
    a = _arr(s).astype(np.float32)
    al = a[..., 3:4]
    rgbv = np.where(al > 0, a[..., :3] * 255 / np.maximum(al, 1), 0)
    out = np.concatenate([rgbv[..., ::-1], al], axis=2)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")


DRAW, MARKS, WALK, NATIVE, DEFAULT_TOD, PALS, INFO = {}, {}, {}, set(), {}, {}, {}


def stage(name, marks=None, walk=None, native=False, tod="day", pals=None, info=""):
    """Register painter fn(L, o). pals = list of palette dicts (p0, p1, p2...)."""
    def wrap(fn):
        DRAW[name] = fn
        if marks is not None:
            MARKS[name] = marks
        if walk is not None:
            WALK[name] = walk
        if native:
            NATIVE.add(name)
        DEFAULT_TOD[name] = tod
        PALS[name] = pals or [{}]
        INFO[name] = info or (fn.__doc__ or "").strip().split("\n")[0]
        return fn
    return wrap


def mk(floor, stand, yv=YV, yref=F, href=HREF, **kw):
    """MARKS entry. stand values: x (on `floor`) or (x, y). hs = 1.71 m height in px at every stand / seat floor."""
    st = {k: (v if isinstance(v, tuple) else (v, floor)) for k, v in stand.items()}
    d = dict(floor_y=floor, stand=st, yv=yv, yref=yref, href=href, seats=kw.pop("seats", {}),
             seat_floors=kw.pop("seat_floors", {}), seat_h=kw.pop("seat_h", {}), seat_face=kw.pop("seat_face", {}),
             tops=kw.pop("tops", {}), props=kw.pop("props", {}), doors=kw.pop("doors", {}))
    d["hs"] = {k: round(href * (y - yv) / (yref - yv)) for k, (x, y) in st.items()}
    d["seat_hs"] = {k: round(href * (d["seat_floors"].get(k, floor) - yv) / (yref - yv)) for k in d["seats"]}
    for k in d["seats"]:
        d["seat_h"].setdefault(k, SEAT_M)
        d["seat_face"].setdefault(k, "front")
    d.update(kw)
    return d


def rc(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


ROOM_FLOOR = [rc(-50, 2450, SEAM + 8, 1400)]


def parse(key):
    """'classroom:night+empty+p1+c2+nocar' -> ('classroom', 'night', variant, flags, pal, clutter, empty)."""
    base, *opts = key.split("+")
    name, _, tod = base.partition(":")
    variant, flags, pal, clutter, empty = "", {}, 0, 1, False
    for o in opts:
        if o == "empty":
            empty = True
        elif len(o) == 2 and o[0] == "p" and o[1].isdigit():
            pal = int(o[1])
        elif len(o) == 2 and o[0] == "c" and o[1].isdigit():
            clutter = int(o[1])
        elif o.startswith("no") and len(o) > 2:
            flags[o[2:]] = False
        elif o.startswith("with") and len(o) > 4:
            flags[o[4:]] = True
        else:
            variant = o
    return name, tod or DEFAULT_TOD.get(name, "day"), variant, flags, pal, clutter, empty


def _pal(name, pal):
    pals = PALS.get(name, [{}])
    if isinstance(pal, dict):
        d = dict(pals[0]); d.update(pal)
        return d
    return dict(pals[pal % len(pals)])


@lru_cache(maxsize=2)
def _layers(name, tod, variant, flags, pal, clutter, empty):
    if tod not in TIMES:
        raise ValueError(tod)
    if name not in DRAW:
        raise KeyError(f"unknown set {name!r}; known: {sorted(DRAW)}")
    opts = dict(flags)
    opts.update(variant=variant, pal=_pal(name, pal if not isinstance(pal, tuple) else dict(pal)), clutter=clutter,
                empty=empty, tod=tod)
    L = Layers(tod, opts)
    DRAW[name](L, opts)
    if tod != "day":
        _grade(L, tod, lights_only=name in NATIVE)
        if L.sky_fn and name not in NATIVE:
            sc = L.ctx["sky"]
            sc.save(); sc.set_operator(cairo.OPERATOR_CLEAR); sc.paint(); sc.restore()
            L.sky_fn(sc, tod)
    for fn in L.post:
        fn(L)
    far = _to_rgba(L.surf["sky"])
    far.alpha_composite(_to_rgba(L.surf["far"]))
    mid, near = _to_rgba(L.surf["mid"]), _to_rgba(L.surf["near"])
    fronts = [(b, _to_rgba(L.fronts[b])) for b in sorted(L.fronts)]
    comp = far.copy()
    movable = {k: _to_rgba(s) for k, s in L.movable.items()}
    for k, im in movable.items():
        if k in L.under and opts.get(k, k not in L.off):
            comp.alpha_composite(im)
    comp.alpha_composite(mid)
    for b, im in fronts:
        comp.alpha_composite(im)
    for k, im in movable.items():
        if k not in L.under and opts.get(k, k not in L.off):
            comp.alpha_composite(im)
    comp.alpha_composite(near)
    vig = Image.radial_gradient("L").resize((W, H))
    dark_ = Image.new("RGBA", (W, H), (18, 20, 40, 0))
    dark_.putalpha(vig.point(lambda v: int(max(0, v - 150) * (.22 if tod in ("day", "sunrise") else .5))))
    comp.alpha_composite(dark_)
    return dict(far=far.convert("RGB"), mid=mid, near=near, fronts=fronts, comp=comp.convert("RGB"), movable=movable,
                under=tuple(k for k in movable if k in L.under), off=tuple(L.off))


def _key(stage_key, **kw):
    name, tod, variant, flags, pal, clutter, empty = parse(stage_key)
    pal = kw.get("palette", pal)
    if isinstance(pal, dict):
        pal = tuple(sorted(pal.items()))
    return (name, kw.get("tod", tod), kw.get("variant", variant), tuple(sorted(flags.items())), pal,
            kw.get("clutter", clutter), kw.get("empty", empty))


@lru_cache(maxsize=4)
def _bake(k, blur):
    im = _layers(*k)["comp"]
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im


def bake(stage_key, blur=0, **kw):
    return _bake(_key(stage_key, **kw), blur)


def bake_layers(stage_key, **kw):
    """Paint order: far, <under movables>, mid, fronts [(base_y, RGBA)...] (depth-sort the cast against them),
    <over movables>, near (over the cast). Movables listed in d['off'] are animated props, not in comp by default."""
    d = _layers(*_key(stage_key, **kw))
    out = dict(far=d["far"])
    out.update({k: v for k, v in d["movable"].items() if k in d["under"]})
    out["mid"] = d["mid"]
    out["fronts"] = d["fronts"]
    out.update({k: v for k, v in d["movable"].items() if k not in d["under"]})
    out["near"] = d["near"]
    out["off"] = d["off"]
    return out


def _lookup(table, stage_key):
    name, tod, variant = parse(stage_key)[:3]
    for k in (f"{name}:{tod}+{variant}", f"{name}+{variant}", f"{name}:{tod}", name):
        if k in table:
            return table[k]
    return {}


def marks(stage_key):
    return _lookup(MARKS, stage_key)


def walk(stage_key):
    return _lookup(WALK, stage_key)


def hs_at(stage_key, y):
    m = marks(stage_key)
    return m["href"] * (y - m["yv"]) / (m["yref"] - m["yv"])


def clear_cache():
    _layers.cache_clear()
    _bake.cache_clear()


def sheet(items, path, cols=2, cw=786):
    ch = round(cw * H / W)
    rows = math.ceil(len(items) / cols)
    out = Image.new("RGB", (cols * cw + (cols + 1) * 6, rows * (ch + 6) + 6), "white")
    d = ImageDraw.Draw(out)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 22)
    except OSError:
        font = ImageFont.load_default()
    for i, (lab, p) in enumerate(items):
        x, y = 6 + (i % cols) * (cw + 6), 6 + (i // cols) * (ch + 6)
        with Image.open(p) as frame:
            out.paste(frame.resize((cw, ch), Image.LANCZOS), (x, y))
        tw = d.textlength(lab, font=font)
        d.rectangle((x, y, x + tw + 20, y + 32), fill=(20, 20, 30))
        d.text((x + 10, y + 4), lab, fill="white", font=font)
    out.save(path)


def walk_overlay(im, key):
    """Debug: WALK floor (green), blocks (red), stand marks with 1.71 m height (blue), seats (orange, with the seat
    height bar), tops (magenta), props (cyan), doors (yellow)."""
    im = im.copy().convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    z, m = walk(key), marks(key)
    for p in z.get("floor", []):
        d.polygon([tuple(map(int, q)) for q in p], fill=(40, 220, 90, 50), outline=(20, 160, 60, 255))
    for lab, x0, x1, top, base in z.get("block", []):
        d.rectangle((x0, top, x1, base), outline=(230, 40, 40, 255), width=4)
    for k, (x, y) in m.get("stand", {}).items():
        hs = m["hs"].get(k, round(hs_at(key, y)))
        d.line((x, y, x, y - hs), fill=(30, 90, 230, 200), width=6)
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(30, 90, 230, 255))
        d.text((x + 12, y - 30), k, fill=(20, 40, 160, 255))
    for k, (x, y) in m.get("seats", {}).items():
        fl = m["seat_floors"].get(k, m["floor_y"])
        d.line((x, y, x, fl), fill=(255, 140, 0, 255), width=3)
        d.ellipse((x - 11, y - 11, x + 11, y + 11), outline=(255, 140, 0, 255), width=4)
        d.text((x + 12, y - 8), k, fill=(200, 90, 0, 255))
    for k, (x0, x1, y) in m.get("tops", {}).items():
        d.line((x0, y, x1, y), fill=(220, 0, 200, 255), width=5)
    for k, (x, y) in m.get("props", {}).items():
        d.rectangle((x - 7, y - 7, x + 7, y + 7), outline=(0, 200, 230, 255), width=3)
        d.text((x + 10, y - 8), k, fill=(0, 120, 150, 255))
    for k, v in m.get("doors", {}).items():
        x, y, w = v[:3]
        d.line((x - w / 2, y, x + w / 2, y), fill=(240, 220, 0, 255), width=7)
        d.text((x - 20, y + 6), k, fill=(150, 130, 0, 255))
    im.alpha_composite(ov)
    return im.convert("RGB")
