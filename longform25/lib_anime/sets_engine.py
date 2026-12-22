"""lib_anime SETS ENGINE (sets helper, 2026-12-22): rankzero's approved set engine, made generic. Films import `sets_lib`.

Cam          = one lens per set (horizon px, eye height m, focal): pt(xm, hm, z) -> px; every mark is given in WORLD METRES
register()   = MARKS / WALK / blocks / framings in metres; seats {name: (xm, z, face[, seat h])}
stage(name)  = painter fn(L, o), themes p0..p5 for free (colour map while the set is baked)
bake / layers / paint = compose, disk cache in cache/ (rebuilt when la_*.py, this file or the set's module changes)
home_grade() = lamp-lit rooms at dusk / night / red / storm (set name must be in S.NATIVE)
Helpers: decor (star, planter, poster_art, screen, trophy, lockers, swing_door, arch_window), towers, trees, far people."""
import colorsys
import contextlib
import hashlib
import json
import math
import os
import random
import sys
from functools import lru_cache
from pathlib import Path

import cairo

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import la_core as S
import la_nature as N
import la_props as K
from la_core import (W, H, INK, CREAM, SEAT_M, TABLE_M, BED_M, COUNTER_M, rect, poly, oval, line, grad, halo, label, lt, dk,
                     hexmix, fin)
I = S.I
BEN_M = S.BEN_M

# ------------------------------------------------------------------ palette
WHITE, IVORY, GOLD, GOLD2 = "fdfbf6", "f4eee2", "e9b949", "b98a2c"
VIO, VIO2, LAV, LAV2, NAVY = "6a55b8", "4a3a8e", "e6e0f6", "cfc6ea", "2c2558"
CRIM, FIRE, ROSE, MINT, SAND = "c8403a", "ff7a2a", "e88aa6", "8fc7a8", "e8d6b4"
TOPS = ("ef8a6b", "f7d77a", "9cbf7a", "c7b2e0", "e9e2d0", "c8714f", "9a6b8f", "8a8a96", "6a8a6a", "d9a05a", "b05a5a")

# Sky tables: VIOLET (rankzero) for theme 1, BLUE (island) for all other themes. SKIES / CLOUDS are swapped in place per bake.
SKY_VIO = dict(day=("4b46c4", "7c8cf0", "dfe6ff"), dusk=("2f2470", "a4509a", "ffb56a"), night=("0b0a2c", "221c5e", "4a3f92"),
               red=("16091f", "5a1a2c", "f0602a"), storm=("20263a", "46506a", "8a94a6"), sunrise=("6a86d8", "f2a8b8", "ffe2a8"))
SKY_BLU = dict(day=("2f86dc", "74bdf0", "dff4fb"), dusk=("3a2f78", "d0688e", "ffc078"), night=("0a1030", "1c2a62", "42568e"),
               red=("16091f", "5a1a2c", "f0602a"), storm=("20263a", "46506a", "8a94a6"), sunrise=("6a9fe0", "f7b4b4", "ffe6ac"))
CLOUD_VIO = dict(day=("b9b4ea", "f1f0ff", "ffffff"), dusk=("c46a90", "e88a92", "ffcf98"), night=("1c1850", "2f2a74", "4e4796"),
                 red=("1a0d1c", "3a1626", "8a2c22"), storm=("20242f", "343b4c", "5a6478"), sunrise=("e29ab4", "ffc8c0", "fff0d8"))
CLOUD_BLU = dict(CLOUD_VIO, day=("b4cdea", "eef6ff", "ffffff"), night=("16204a", "28366e", "465a92"))
SKIES, CLOUDS = dict(SKY_BLU), dict(CLOUD_BLU)
def _sky_tables(violet):
    SKIES.update(SKY_VIO if violet else SKY_BLU); CLOUDS.update(CLOUD_VIO if violet else CLOUD_BLU)
    for _k in SKIES:                                   # additive keys (lib tables keep their own values)
        N.SKYG["rz_" + _k] = SKIES[_k]
        N.CLOUD["rz_" + _k] = CLOUDS[_k]


_sky_tables(False)


# ------------------------------------------------------------------ camera
class Cam:
    def __init__(self, yv=S.YV, eye=S.EYE, foc=S.FOC, vx=1200):
        self.yv, self.eye, self.foc, self.vx = yv, eye, foc, vx

    def pt(self, xm, hm, z, *_):
        p = self.foc / z
        return self.vx + xm * p, self.yv + p * (self.eye - hm)

    def pz(self, z):
        return self.foc / z

    def zy(self, z, *_):
        return self.yv + self.foc * self.eye / z

    def yz(self, y, *_):
        return self.foc * self.eye / (y - self.yv)

    def ppm(self, y):
        return (y - self.yv) / self.eye

    def world(self, x, y):
        """floor point of screen (x, y) -> (xm, z)."""
        z = self.yz(y)
        return (x - self.vx) * z / self.foc, z

    @contextlib.contextmanager
    def on(self):
        """Run la_props helpers through this camera (they look pt/pz/zy/EYE up as module globals)."""
        old = {k: getattr(K, k) for k in ("pt", "pz", "zy", "yz", "EYE")}
        try:
            K.pt, K.pz, K.zy, K.yz, K.EYE = self.pt, self.pz, self.zy, self.yz, self.eye
            yield self
        finally:
            for k, v in old.items():
                setattr(K, k, v)

    # integer helpers for MARKS
    def P2(self, xm, hm, z):
        x, y = self.pt(xm, hm, z)
        return round(x), round(y)

    def fl(self, z):
        return round(self.zy(z))

    def poly(self, pts):
        """floor polygon from world (xm, z) points."""
        return [self.P2(xm, 0, z) for xm, z in pts]

    def block(self, lab, xm0, xm1, z0, z1):
        xs = [self.pt(xm, 0, z)[0] for xm in (xm0, xm1) for z in (z0, z1)]
        return (lab, round(min(xs)), round(max(xs)), self.fl(z1), self.fl(z0))

    def rect(self, xm0, xm1, h0, h1, z):
        """camera-facing world rectangle -> (x, y, w, h) px."""
        x0, y0 = self.pt(xm0, h1, z)
        x1, y1 = self.pt(xm1, h0, z)
        return round(x0), round(y0), round(x1 - x0), round(y1 - y0)

    def top(self, xm0, xm1, hm, z):
        """table-top front edge -> (x0, x1, y)."""
        return round(self.pt(xm0, hm, z)[0]), round(self.pt(xm1, hm, z)[0]), round(self.pt(0, hm, z)[1])

    def door(self, xm, z, wd, hd, *extra):
        x, y = self.P2(xm, 0, z)
        return (x, y, round(wd * self.pz(z)), round(hd * self.pz(z))) + extra


THEME = dict(violet=False, name="p0")
LIBCAM = Cam()
LAYER_Z = {}                                          # set -> {movable layer: floor base y}: depth-sorted with fronts and cast
CAMS = {}                                             # set name or name+variant -> Cam
FLOORS = {}                                           # key -> [(world polygon [(xm, z)...])]
FRAMES = {}                                           # key -> {name: (cx, cy, w)} own camera framings
BLOCKS = {}                                           # key -> [(label, xm0, xm1, z0, z1)]


def register(key, cam, stand, floor, blocks=(), seats=None, note="", variants=(), z_main=None, framings=None, **kw):
    """MARKS/WALK entry in WORLD units. stand {name: (xm, z)}; seats {name: (xm, z, face[, seat height m])};
    floor = list of world polygons [(xm, z)...]; blocks = [(label, xm0, xm1, z0, z1)].
    Extra kw go to MARKS as they are (rects, tops, doors, props...)."""
    if "center" not in stand and stand:                    # every set has a "center" stand
        stand = dict(center=stand.get("hero", next(iter(stand.values()))), **stand)
    st = {k: cam.P2(v[0], 0, v[1]) for k, v in stand.items()}
    seats = seats or {}
    hz = {k: (v[3] if len(v) > 3 else SEAT_M) for k, v in seats.items()}
    zf = z_main or (stand[next(iter(stand))][1])
    m = dict(floor_y=cam.fl(zf), stand=st, yv=cam.yv, eye=cam.eye, foc=cam.foc, vx=cam.vx, yref=cam.fl(zf),
             href=BEN_M * cam.pz(zf), hs={k: round(BEN_M * cam.pz(v[1])) for k, v in stand.items()},
             ppm={k: round(cam.pz(v[1]), 1) for k, v in stand.items()}, ppm_floor=round(cam.pz(zf), 1),
             world={k: (v[0], v[1]) for k, v in stand.items()},
             seats={k: cam.P2(v[0], hz[k], v[1]) for k, v in seats.items()},
             seat_floors={k: cam.fl(v[1]) for k, v in seats.items()}, seat_h=hz,
             seat_hs={k: round(BEN_M * cam.pz(v[1])) for k, v in seats.items()},
             seat_face={k: v[2] for k, v in seats.items()}, seat_world={k: (v[0], v[1]) for k, v in seats.items()},
             tops={}, props={}, doors={}, rects={}, note=note, variants=list(variants))
    m.update(kw)
    S.MARKS[key] = m
    S.WALK[key] = dict(floor=[cam.poly(p) for p in floor], block=[cam.block(*b) for b in blocks])
    CAMS[key] = cam
    FRAMES[key] = dict(framings or {})
    FLOORS[key] = [list(p) for p in floor]
    BLOCKS[key] = list(blocks)
    return m


def box_floor(hw, z0, z1):
    return [(-hw, z1), (hw, z1), (hw, z0), (-hw, z0)]


# ------------------------------------------------------------------ skies
def hsky(c, tod, hz, seed=1, sun=None, clouds=None, streaks=5, cc=None):
    """Hero sky: violet-blue anime gradient, painterly cumulus. sun = (x, y, r)."""
    t = "rz_" + tod
    N.sky_grad(c, -20, hz + 4, t)
    rect(c, -50, hz + 3, W + 100, H, SKIES[tod][2])
    rng = random.Random(seed)
    if tod == "night":
        for _ in range(460):
            r = rng.choice((1.1, 1.4, 1.8, 2.5))
            oval(c, rng.uniform(0, W), rng.uniform(0, hz * .8), r, r, "ffffff", 1, rng.uniform(.35, 1.), out=False)
        for _ in range(120):
            u = rng.random()
            halo(c, u * W, hz * .15 + u * hz * .3 + rng.gauss(0, 40), 80, 44, "a89cf0", .05)
    if sun:
        x, y, r = sun
        if tod == "day":
            halo(c, x, y, r * 7, r * 6, "fff3c8", .6)
            oval(c, x, y, r, r, "fffdf0", 1, out=False)
        elif tod == "dusk":
            halo(c, x, y, r * 9, r * 5, "ffc06a", .75)
            oval(c, x, y, r, r, "fff0b8", 1, out=False)
        elif tod == "night":
            halo(c, x, y, r * 4, r * 4, "e4dcff", .32)
            oval(c, x, y, r, r, "fff6dc", 1, out=False)
            oval(c, x + r * .3, y - r * .2, r * .2, r * .18, "e6dabc", 1, .7, out=False)
    for i, (cx, base, w, h) in enumerate(clouds or ()):
        for off in ((-W, 0, W) if cc else (0,)):                      # periodic in x, so the layer can drift for ever
            if -w < cx + off < W + w:
                N.cumulus(cc or c, cx + off, base, w, h, t, seed * 31 + i)
    for _ in range(streaks):
        N.streak(c, rng.uniform(0, W), rng.uniform(hz * .1, hz * .45), rng.uniform(160, 380), t, .3)
    if sun and tod in ("day", "dusk"):
        N.rays(c, sun[0], sun[1], tod, 9, seed=seed, a=.06 if tod == "day" else .1)


DEFAULT_CLOUDS = ((360, .80, 620, 210), (1180, .62, 460, 150), (1950, .86, 760, 260))


def sky_layer(L, tod, hz, **kw):
    """Sky painted after the grade with the real tod; clouds go to their own drifting layer (SL.paint(..., t=seconds))."""
    if kw.get("clouds") is None:
        kw["clouds"] = [(x, hz * b, w, h) for x, b, w, h in DEFAULT_CLOUDS]
    cs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    L.cloud_surf = cs

    def fn(c, t):
        hsky(c, t, hz, cc=cairo.Context(cs), **{k: (v(t) if callable(v) else v) for k, v in kw.items()})
    L.sky_fn = fn


# ------------------------------------------------------------------ hero-academy decor kit (uses K.pt = active camera)
def star(c, x, y, r, col, lw=2., inner=.45, rot=0.):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + rot + i * math.pi / 5
        q = r if i % 2 == 0 else r * inner
        pts.append((x + math.cos(a) * q, y + math.sin(a) * q))
    poly(c, pts, col, lw)


def crest(c, x, y, r, field=VIO, ring=GOLD):
    """Academy crest: gold ring, violet field, white winged star."""
    oval(c, x, y, r, r, ring, max(1.2, r * .05))
    oval(c, x, y, r * .82, r * .82, field, max(1, r * .035))
    for s in (-1, 1):
        for k in range(3):
            a = .25 - k * .38
            x1, y1 = x + s * r * .16, y + r * (.12 + k * .1)
            x2, y2 = x + s * math.cos(a) * r * (.7 - k * .1), y + r * .12 - math.sin(-a) * r * .5 + k * r * .06
            line(c, ((x1, y1), (x2, y2 - r * .1)), WHITE, r * .1)
    star(c, x, y - r * .04, r * .4, ring, max(1, r * .035))


def crest_at(c, xm, hm, z, r, field=VIO):
    x, y = K.pt(xm, hm, z)
    crest(c, x, y, r * K.pz(z), field)


def pillar(c, xm, z, hm, r=.28, col=WHITE, trim=GOLD, base=.35):
    """Round marble pillar with gold capital, standing on the floor (or on height 0) up to hm."""
    x, y = K.pt(xm, 0, z)
    p = K.pz(z)
    yt = K.pt(xm, hm, z)[1]
    w = r * p
    S.shadow(c, x, y, w * 2, .22)
    g = cairo.LinearGradient(x - w, 0, x + w, 0)
    for t, cc in ((0, dk(col, .16)), (.3, col), (.62, col), (1, dk(col, .22))):
        g.add_color_stop_rgb(t, *I.C(cc))
    c.rectangle(x - w, yt, 2 * w, y - yt); c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*I.C(dk(col, .4))); c.set_line_width(2); c.stroke()
    for k in (-.45, 0, .45):
        line(c, ((x + k * w, yt + .3 * p), (x + k * w, y - (base + .05) * p)), dk(col, .12), 1.6, .7)
    S.box(c, x - w * 1.35, y - base * p, w * 2.7, base * p, lt(col, .1), 4, 2)
    S.box(c, x - w * 1.2, y - base * p - .07 * p, w * 2.4, .08 * p, trim, 3, 1.6)
    S.box(c, x - w * 1.2, yt + .16 * p, w * 2.4, .08 * p, trim, 3, 1.6)
    S.box(c, x - w * 1.4, yt - 1, w * 2.8, .17 * p, lt(col, .1), 3, 2)


def hang_banner(c, xm, h_top, z, wm=.8, hh=1.9, col=VIO, emblem="crest"):
    """Vertical house banner with a swallow-tail bottom, gold rod and crest."""
    p = K.pz(z)
    x0, y0 = K.pt(xm - wm / 2, h_top, z)
    x1, y1 = K.pt(xm + wm / 2, h_top - hh, z)
    xm_ = (x0 + x1) / 2
    poly(c, [(x0, y0), (x1, y0), (x1, y1), (xm_, y1 - .22 * p), (x0, y1)], col, 2)
    line(c, ((x0 + .06 * p, y0 + 3), (x0 + .06 * p, y1 - .06 * p)), GOLD, max(1.5, .03 * p))
    line(c, ((x1 - .06 * p, y0 + 3), (x1 - .06 * p, y1 - .06 * p)), GOLD, max(1.5, .03 * p))
    line(c, ((x0 - .08 * p, y0), (x1 + .08 * p, y0)), GOLD2, max(3, .05 * p))
    if emblem == "crest":
        crest(c, xm_, y0 + (y1 - y0) * .4, wm * .3 * p, dk(col, .2))
    elif emblem == "star":
        star(c, xm_, y0 + (y1 - y0) * .4, wm * .32 * p, GOLD, 1.6)


def wings_arch(c, xm, z, w, hm, col=WHITE, trim=GOLD, wall=None):
    """Round-arched opening frame (gate / door surround). Opening w x hm (crown); returns opening polygon px."""
    r = w / 2
    pts = [K.pt(xm - r, 0, z), K.pt(xm - r, hm - r, z)]
    for k in range(1, 24):
        a = math.pi - math.pi * k / 24
        pts.append(K.pt(xm + math.cos(a) * r, hm - r + math.sin(a) * r, z))
    pts += [K.pt(xm + r, hm - r, z), K.pt(xm + r, 0, z)]
    return pts


def path_of(c, pts):
    c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path()


def outline(c, pts, col, w, close=False):
    line(c, list(pts) + ([pts[0]] if close else []), col, w)


def arch_window(L, layer, xm, h0, wm, hm, z, tod, view="sky", frame=GOLD, seed=1, bars=2):
    """Tall arched window; the view is painted after the grade."""
    c = L.ctx[layer]
    pt = K.pt
    pz = K.pz(z)

    def shape(g):
        r = wm / 2 + g
        pts = [pt(xm - r, h0 - g, z), pt(xm - r, h0 + hm - wm / 2, z)]
        for k in range(1, 16):
            a = math.pi - math.pi * k / 16
            pts.append(pt(xm + math.cos(a) * r, h0 + hm - wm / 2 + math.sin(a) * r, z))
        pts += [pt(xm + r, h0 + hm - wm / 2, z), pt(xm + r, h0 - g, z)]
        return pts
    out, inn = shape(.09), shape(0)
    vbar = [(pt(xm - wm / 2 + wm * k / (bars + 1), h0, z), pt(xm - wm / 2 + wm * k / (bars + 1), h0 + hm - .1, z)) for k in range(1, bars + 1)]
    hbar = [(pt(xm - wm / 2, h0 + hm * k / 3, z), pt(xm + wm / 2, h0 + hm * k / 3, z)) for k in (1, 2)]
    sill = [pt(xm - wm / 2 - .16, h0 - .09, z), pt(xm + wm / 2 + .16, h0 - .09, z), pt(xm + wm / 2 + .16, h0 - .17, z), pt(xm - wm / 2 - .16, h0 - .17, z)]
    poly(c, out, frame, 2.2)

    def paint(L_):
        xs, ys = [q[0] for q in inn], [q[1] for q in inn]
        c.save(); path_of(c, inn); c.clip()
        academy_view(c, min(xs), min(ys), max(xs), max(ys), tod, seed, view)
        c.restore()
        fr = frame if tod == "day" else dk(frame, .45 if tod == "night" else .15)
        for a, b in vbar + hbar:
            line(c, (a, b), fr, max(2.5, .035 * pz))
        path_of(c, inn); c.set_source_rgb(*I.C(dk(fr, .3))); c.set_line_width(2); c.stroke()
    if tod == "day":
        paint(L)
    else:
        L.post.append(paint)
    poly(c, sill, WHITE, 1.6)
    if tod in ("day", "dusk"):
        fx, fy = pt(xm, 0, max(z - 1.4, 1.5))
        L.light("mid", fx, fy, wm * pz * 1.5, "fff0c8" if tod == "day" else "ffb070", .4)
    return inn


def side_arch(L, xm, z0, z1, h0, h1, tod, view="sky", seed=1):
    """Tall window in a side wall (plane x = xm)."""
    c = L.ctx["far"]
    pt = K.pt
    K.sidequad(c, xm, z0 - .09, z1 + .09, h0 - .09, h1 + .09, GOLD, 2.2)
    pts = [pt(xm, h0, z0), pt(xm, h1, z0), pt(xm, h1, z1), pt(xm, h0, z1)]
    zm = (z0 + z1) / 2
    bars = [(pt(xm, h0, zm), pt(xm, h1, zm)), (pt(xm, h0 + (h1 - h0) * .5, z0), pt(xm, h0 + (h1 - h0) * .5, z1))]
    wd = max(3, .05 * K.pz(zm))

    def paint(L_):
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]
        c.save(); path_of(c, pts); c.clip()
        academy_view(c, min(xs), min(ys), max(xs), max(ys), tod, seed, view)
        c.restore()
        fr = GOLD if tod == "day" else dk(GOLD, .45 if tod == "night" else .15)
        for a, b in bars:
            line(c, (a, b), fr, wd)
    if tod == "day":
        paint(L)
    else:
        L.post.append(paint)
    if tod in ("day", "dusk"):
        fx, fy = pt(xm * .7, 0, zm)
        L.light("mid", fx, fy, 1.5 * K.pz(zm), "fff0c8" if tod == "day" else "ffb070", .3)


def academy_view(c, x0, y0, x1, y1, tod, seed=1, kind="sky"):
    """What you see through an Academy window: violet sky, clouds, a far floating tower or trees."""
    a, b, d = SKIES[tod if tod in SKIES else "day"]
    g = cairo.LinearGradient(0, y0, 0, y1)
    for t, cc in ((0, a), (.5, b), (1, d)):
        g.add_color_stop_rgb(t, *I.C(cc))
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()
    w, h = x1 - x0, y1 - y0
    rng = random.Random(seed)
    cl = CLOUDS[tod if tod in CLOUDS else "day"]
    if tod == "night":
        for _ in range(int(w * h / 1600)):
            oval(c, rng.uniform(x0, x1), rng.uniform(y0, y0 + h * .7), 1.4, 1.4, "ffffff", 1, rng.uniform(.4, .9), out=False)
    m = max(w, h * .5)
    for _ in range(2):
        cx, cy = x0 + rng.uniform(0, 1) * w, y0 + rng.uniform(.3, .65) * h
        for dx, dy, r in ((-.2, .03, .12), (-.05, -.03, .17), (.12, 0, .14), (.26, .04, .09)):
            oval(c, cx + dx * m, cy + dy * m, r * m, r * m * .8, cl[1], 1, .95, out=False)
    if kind == "tower" and THEME["violet"]:
        s = min(h / 10.5, w / 4.2)
        mini_tower(c, x0 + w * rng.uniform(.4, .6), y0 + h * .62, s, tod)
    if kind in ("trees", "tower", "city"):
        tc = {"day": ("5f9e58", "7fb86a"), "dusk": ("5a5a7a", "7a6a80"), "night": ("1c2850", "26346a")}.get(tod, ("5f9e58", "7fb86a"))
        if kind == "city" or (kind == "tower" and not THEME["violet"]):
            x = x0 - 6
            while x < x1:
                bw, bh = rng.uniform(.1, .2) * m, rng.uniform(.15, .4) * h
                bc = rng.choice(("cfc8ec", "e6dcea", "bcb6e2") if tod == "day" else (("6a5490", "8a6294") if tod == "dusk" else ("221d56", "2c2668")))
                S.box(c, x, y1 - h * .12 - bh, bw, bh + h * .2, bc, 2, 1)
                for j in range(int(bh / 13)):
                    for i in range(int(bw / 13)):
                        if rng.random() < .45:
                            rect(c, x + 4 + i * 13, y1 - h * .12 - bh + 5 + j * 13, 6, 7, "ffd98a" if tod != "day" else "ffffff")
                x += bw + rng.uniform(2, 12)
        x = x0 - 20
        while x < x1 + 20:
            r = rng.uniform(.06, .11) * m
            oval(c, x, y1 - h * .1 + r * .2, r, r * .9, rng.choice(tc), 1, out=False)
            x += r * 1.2
        rect(c, x0, y1 - h * .1 + 2, w, h * .2, tc[0])


def mini_tower(c, x, y, s, tod="day", seed=0):
    """Small far floating tower, s = px per 'unit' (about 1/7 of its height), y = rock underside level."""
    t = {"day": 0, "dusk": .3, "night": .62, "red": .6}.get(tod, 0)
    tint = {"day": "ffffff", "dusk": "9a4a80", "night": "15123c", "red": "3a0c14"}.get(tod, "ffffff")

    def q(col):
        return hexmix(col, tint, t)
    rng = random.Random(seed)
    poly(c, [(x - 1.5 * s, y - .5 * s), (x + 1.5 * s, y - .5 * s), (x + .8 * s, y + .35 * s), (x + .2 * s, y + 1.2 * s), (x - .5 * s, y + .5 * s)],
         q("9088b0"), 1.5)
    oval(c, x, y - .5 * s, 1.55 * s, .22 * s, q("7fb86a"), 1.5)
    S.box(c, x - .7 * s, y - 3.4 * s, 1.4 * s, 2.9 * s, q(WHITE), 2, 1.5)
    S.box(c, x - .85 * s, y - 3.6 * s, 1.7 * s, .25 * s, q(GOLD), 2, 1.2)
    poly(c, [(x - .8 * s, y - 3.6 * s), (x + .8 * s, y - 3.6 * s), (x, y - 5.4 * s)], q(VIO), 1.5)
    oval(c, x, y - 5.45 * s, .1 * s, .1 * s, q(GOLD), 1)
    for j in range(3):
        for i in (-.35, .05):
            S.box(c, x + i * s, y - (3.1 - j * .85) * s, .3 * s, .5 * s, "ffd98a" if tod in ("night", "dusk", "red") else "a9b4f4", 2, 1)


# ------------------------------------------------------------------ rooms
def hall_room(L, zw, wid, ceil, wall=WHITE, side=None, floor=("efe9dc", "d8cfe6"), kind="stone", tile=.8, dado=(1.0, LAV),
              beams=True, lights="panel", nl=(3, 2), ceil_col="f3effa", light_col="fff0cc"):
    """Academy room shell: lib room + gold dado line, cornice and coffered ceiling beams."""
    g = K.room(L, zw, wid, ceil, wall, side or dk(wall, .05), floor, kind, tile, ceil_col, lights, nl, dk(LAV2, .15), wains=dado,
               light_col=light_col)
    f, sk = L.ctx["far"], L.ctx["sky"]
    hw = wid / 2
    if dado:
        K.quad(f, -hw, hw, dado[0], dado[0] + .06, zw - .005, GOLD, 1.5)
        for s in (-hw, hw):
            K.sidequad(f, s * .999, .3, zw, dado[0], dado[0] + .06, GOLD, 1.2)
    K.quad(f, -hw, hw, ceil - .2, ceil, zw - .005, lt(wall, .3), 1.5)
    K.quad(f, -hw, hw, ceil - .24, ceil - .19, zw - .006, GOLD, 1.2)
    for s in (-hw, hw):
        K.sidequad(f, s * .999, .3, zw, ceil - .24, ceil - .17, GOLD, 1.2)
    if beams:
        beam_grid(L, zw, hw, ceil, ceil_col)
    return g


def beam_grid(L, zw, hw, ceil, col, step=2.2, across=2.0):
    """Coffered ceiling: panels with gold inner line between white beams (real perspective)."""
    sk = L.ctx["sky"]
    n = max(2, round(2 * hw / step))
    st = 2 * hw / n
    zz = zw
    while zz > .75:
        za = max(zz - across, .5)
        for k in range(n):
            a = -hw + k * st
            K.hquad(sk, a + .14, a + st - .14, za + .14, zz - .14, ceil + .0, dk(col, .07), 1.5)
            pts = [K.pt(a + .3, ceil, zz - .3), K.pt(a + st - .3, ceil, zz - .3), K.pt(a + st - .3, ceil, za + .3), K.pt(a + .3, ceil, za + .3)]
            if za + .3 < zz - .3:
                outline(sk, pts, GOLD, max(1.5, .025 * K.pz(zz)), True)
        zz -= across


def ceil_lamps(L, pts, ceil, drop=.7, r=.24, on=True):
    """Gold globe pendants hanging from the ceiling at world (xm, z)."""
    sk = L.ctx["mid"]                                     # over the walls, so a globe is never cut by the wall edge
    for xm, z in pts:
        p = K.pz(z)
        x, y = K.pt(xm, ceil, z)
        yb = K.pt(xm, ceil - drop, z)[1]
        line(sk, ((x, y), (x, yb)), GOLD2, max(2, .03 * p))
        oval(sk, x, yb + r * p, r * p, r * p, "fff6dc", 2)
        S.box(sk, x - r * .5 * p, yb - .04 * p, r * p, .09 * p, GOLD, 3, 1.5)
        oval(sk, x - r * .3 * p, yb + r * .7 * p, r * .22 * p, r * .16 * p, "ffffff", 1, .8, out=False)
        if on:
            L.light("mid", x, yb + r * p, 1.0 * p, "ffe2a0", .8)
            fx, fy = K.pt(xm, 0, z)
            L.light("mid", fx, fy, 2.4 * p, "ffe2a0", .14)


def lockers(c, xm0, n, z, wd=.45, hm=1.9, cols=(VIO, "7a66c4"), nums=None):
    """Frontal locker bank with gold number plates. Returns list of door rects (world xm0, xm1)."""
    K.quad(c, xm0 - .03, xm0 + n * wd + .03, 0, .12, z - .01, NAVY, 1.5)
    out = []
    p = K.pz(z)
    for k in range(n):
        a = xm0 + k * wd
        col = cols[k % len(cols)]
        K.quad(c, a + .01, a + wd - .01, .12, hm, z - .01, col, 1.8)
        for j in range(4):
            line(c, (K.pt(a + .12, hm - .18 - j * .06, z - .02), K.pt(a + wd - .12, hm - .18 - j * .06, z - .02)), dk(col, .28), max(1.5, .012 * p))
        line(c, (K.pt(a + wd - .08, .95, z - .02), K.pt(a + wd - .08, 1.14, z - .02)), "e8e4f4", max(2.5, .025 * p))
        K.quad(c, a + .15, a + wd - .15, 1.28, 1.37, z - .02, GOLD, 1)
        out.append((a, a + wd))
    K.quad(c, xm0 - .03, xm0 + n * wd + .03, hm, hm + .09, z - .02, GOLD, 1.5)
    return out


def swing_door(c, xm, z, wd=1.0, hd=2.1, col="8a6fc4", glass=True, sign=None):
    """Academy double-panel door: white frame, gold trim, optional gold-lettered sign. Ground anchored."""
    K.quad(c, xm - wd / 2 - .12, xm + wd / 2 + .12, 0, hd + .12, z, WHITE, 2)
    K.quad(c, xm - wd / 2 - .04, xm + wd / 2 + .04, 0, hd + .04, z - .004, GOLD, 1.5)
    K.quad(c, xm - wd / 2, xm + wd / 2, 0, hd, z - .008, col, 2)
    K.quad(c, xm - wd / 2 + .12, xm + wd / 2 - .12, .16, .86, z - .01, dk(col, .1), 1.5)
    if glass:
        K.quad(c, xm - wd / 2 + .16, xm + wd / 2 - .16, 1.15, hd - .2, z - .01, "cfd6ff", 1.8)
        line(c, (K.pt(xm - .12, hd - .3, z - .02), K.pt(xm + .08, 1.3, z - .02)), "ffffff", 3, .6)
    else:
        K.quad(c, xm - wd / 2 + .12, xm + wd / 2 - .12, 1.05, hd - .16, z - .01, dk(col, .1), 1.5)
    x, y = K.pt(xm + wd / 2 - .1, 1.0, z - .01)
    oval(c, x, y, .035 * K.pz(z), .035 * K.pz(z), GOLD, 1.5)
    if sign:
        plate(c, xm, hd + .2, z - .01, max(.75, .13 * len(sign)), .26, sign)


def plate(c, xm, hm, z, wm, hh, text, col=NAVY, txt="fff2cc", rim=GOLD, k=.6):
    """Sign plate with a gold rim; text always fits. hm = bottom."""
    K.quad(c, xm - wm / 2 - .03, xm + wm / 2 + .03, hm - .03, hm + hh + .03, z, rim, 1.5)
    x0, y0, x1, y1 = K.quad(c, xm - wm / 2, xm + wm / 2, hm, hm + hh, z - .001, col, 1.2)
    size = min((y1 - y0) * k, (x1 - x0) * .9 / max(1, tw(c, text, 100)) * 100)
    label(c, text, (x0 + x1) / 2, (y0 + y1) / 2 + size * .35, size, txt)
    return x0, y0, x1, y1


def tw(c, text, size):
    c.select_font_face("Nunito", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    return c.text_extents(text).x_advance


def fit(c, text, x, y, maxw, size, col=INK):
    """Centred label shrunk to maxw."""
    s = min(size, maxw / max(1, tw(c, text, 100)) * 100)
    label(c, text, x, y, s, col)
    return s


def poster_art(c, xm, hm, z, wm, hh, title, sub, col, art="star", rim=GOLD, side=False):
    """Hero poster: rim, colour field with rays, icon, title band."""
    K.quad(c, xm - wm / 2 - .03, xm + wm / 2 + .03, hm - .03, hm + hh + .03, z, rim, 1.5)
    x0, y0, x1, y1 = K.quad(c, xm - wm / 2, xm + wm / 2, hm, hm + hh, z - .001, col, 1.2)
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, y0 + h * .36
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    for k in range(12):
        a = k * math.tau / 12
        poly(c, [(cx, cy), (cx + math.cos(a) * h, cy + math.sin(a) * h), (cx + math.cos(a + .2) * h, cy + math.sin(a + .2) * h)], lt(col, .25), 0, .5,
             out=False)
    c.restore()
    r = min(w, h) * .24
    if art == "star":
        star(c, cx, cy, r, GOLD, 1.6)
    elif art == "crest":
        crest(c, cx, cy, r, NAVY)
    elif art == "mask":
        poly(c, [(cx - r, cy - r * .3), (cx, cy - r * .12), (cx + r, cy - r * .3), (cx + r * .75, cy + r * .35), (cx + r * .2, cy + r * .2),
                 (cx - r * .2, cy + r * .2), (cx - r * .75, cy + r * .35)], WHITE, 1.6)
        for s in (-1, 1):
            oval(c, cx + s * r * .48, cy + r * .02, r * .2, r * .12, NAVY, 1)
    elif art == "bolt":
        poly(c, [(cx + r * .2, cy - r), (cx - r * .55, cy + r * .15), (cx - r * .05, cy + r * .1), (cx - r * .25, cy + r), (cx + r * .55, cy - r * .2),
                 (cx + r * .05, cy - r * .12)], GOLD, 1.6)
    elif art == "wing":
        for s in (-1, 1):
            for k in range(3):
                line(c, ((cx, cy + r * .1), (cx + s * r * (1.1 - k * .2), cy - r * (.5 - k * .4))), WHITE, r * .2)
        oval(c, cx, cy, r * .22, r * .22, GOLD, 1.4)
    rect(c, x0 + 2, y0 + h * .66, w - 4, h * .32, NAVY)
    fit(c, title, cx, y0 + h * .79, w * .88, h * .13, "fff2cc")
    if sub:
        fit(c, sub, cx, y0 + h * .92, w * .84, h * .085, WHITE)
    return x0, y0, x1, y1


def screen(c, xm, hm, z, wm, hh, bez=.05, col=NAVY):
    """Dark wall screen; returns content rect px (x, y, w, h). The shot draws the picture."""
    K.quad(c, xm - wm / 2 - bez - .03, xm + wm / 2 + bez + .03, hm - bez - .03, hm + hh + bez + .03, z, GOLD, 1.6)
    K.quad(c, xm - wm / 2 - bez, xm + wm / 2 + bez, hm - bez, hm + hh + bez, z - .002, "171430", 1.6)
    x0, y0 = K.pt(xm - wm / 2, hm + hh, z - .004)
    x1, y1 = K.pt(xm + wm / 2, hm, z - .004)
    grad(c, x0, y0, x1 - x0, y1 - y0, "2c2760", "1c1842")
    line(c, ((x0 + (x1 - x0) * .08, y0 + (y1 - y0) * .85), (x0 + (x1 - x0) * .25, y0 + (y1 - y0) * .1)), "ffffff", 3, .1)
    return round(x0), round(y0), round(x1 - x0), round(y1 - y0)


def trophy(c, x, y, s, col="f2c330"):
    poly(c, [(x - .06 * s, y), (x + .06 * s, y), (x + .04 * s, y - .06 * s), (x - .04 * s, y - .06 * s)], "7a5a30", 1)
    line(c, ((x, y - .06 * s), (x, y - .13 * s)), dk(col, .15), .025 * s)
    c.new_path(); c.arc(x, y - .24 * s, .08 * s, 0, math.pi); c.close_path(); fin(c, col, 1.2)
    for q in (-1, 1):
        c.new_path(); c.arc(x + q * .085 * s, y - .21 * s, .035 * s, 0, math.tau)
        c.set_source_rgb(*I.C(dk(col, .15))); c.set_line_width(.014 * s); c.stroke()


def planter(c, xm, z, hm=1.2, seed=0, box_=True):
    """White-gold planter with a clipped laurel ball or leafy plant."""
    x, y = K.pt(xm, 0, z)
    p = K.pz(z)
    S.shadow(c, x, y, .35 * p, .22)
    poly(c, [(x - .24 * p, y - .42 * p), (x + .24 * p, y - .42 * p), (x + .18 * p, y), (x - .18 * p, y)], WHITE, 2)
    S.box(c, x - .27 * p, y - .47 * p, .54 * p, .09 * p, GOLD, 3, 1.5)
    r = (hm - .55) / 2
    line(c, ((x, y - .45 * p), (x, y - (.55 + r) * p)), "7a5a40", .05 * p)
    rng = random.Random(seed)
    cy = y - (.5 + r) * p
    for _ in range(16):
        a, q = rng.uniform(0, math.tau), rng.uniform(.2, .75)
        oval(c, x + math.cos(a) * q * r * p, cy + math.sin(a) * q * r * p, r * .42 * p, r * .38 * p,
             rng.choice(("5a9a5e", "74b46a", "4a8656")), 1.4)
    for _ in range(6):
        oval(c, x + rng.uniform(-.6, .3) * r * p, cy - rng.uniform(0, .7) * r * p, r * .12 * p, r * .1 * p, "a8d890", 1, .8, out=False)


def tree_round(c, xm, z, hm=5., seed=0, tint=None):
    cols = ("6aa858", "8cc870", "548e50") if not tint else tint
    K.tree3(c, xm, z, hm, seed, cols, "8a6a5a")


def bush(c, xm, z, wm=1.2, hm=.8, seed=0, flowers=None, cols=("5f9e48", "7ab85a", "4c8a3e")):
    """Rounded shrub: overlapping leaf clumps with a flat foot on the ground, light tops, optional small flowers."""
    x, y = K.pt(xm, 0, z)
    p = K.pz(z)
    rng = random.Random(seed)
    S.shadow(c, x, y, wm * .62 * p, .24)
    w, h = wm * p, hm * p
    c.save(); c.rectangle(x - w * 1.2, y - h * 2, w * 2.4, h * 2 + 1); c.clip()
    pts = []
    for row, (n, hy, r) in enumerate(((5, .62, .30), (6, .34, .30), (7, .12, .26))):
        for k in range(n):
            u = (k + .5) / n - .5
            span = (.62, .86, 1.)[row]
            pts.append((x + u * w * span + rng.uniform(-.02, .02) * w, y - h * (hy + .14 * (1 - abs(u) * 2) + rng.uniform(-.03, .03)), r * h * rng.uniform(.9, 1.15), row))
    for px, py, r, row in pts:
        oval(c, px, py, r * 1.12, r, (cols[1], cols[0], cols[2])[row], 1.8)
        oval(c, px - r * .25, py - r * .35, r * .42, r * .26, lt((cols[1], cols[0], cols[2])[row], .22), 1, .8, out=False)
    c.restore()
    if flowers:
        for k in range(9):
            px, py = x + rng.uniform(-.4, .4) * w, y - h * rng.uniform(.2, .85)
            q = .035 * p
            for a in range(5):
                oval(c, px + math.cos(a * 1.257) * q, py + math.sin(a * 1.257) * q, q * .8, q * .8, flowers[k % len(flowers)], .8)
            oval(c, px, py, q * .6, q * .6, "e9a03a", .8)


# ------------------------------------------------------------------ towers (exterior)
def tower(c, xm, z, h0, wm, hm, roof=3., L=None, lit=0., seed=0, rows=None, rock=False, banner=None):
    """Round white tower from height h0 up hm metres, violet cone roof, gold rings, arched windows. rock = floating base."""
    if rock and not THEME["violet"]:                                     # floating magic towers belong to the academy theme (p1) only
        return K.pt(xm, h0 + hm, z), K.pt(xm, h0, z)
    pt, p = K.pt, K.pz(z)
    x, yb = pt(xm, h0, z)
    yt = pt(xm, h0 + hm, z)[1]
    w = wm / 2 * p
    rng = random.Random(seed)
    if rock:                                                             # floating rock with grass and hanging roots
        rw = w * 1.75
        pts = [(x - rw, yb)]
        n = 11
        for k in range(1, n):
            u = k / n
            d = (math.sin(math.pi * u) ** .8) * wm * 1.05 * p * rng.uniform(.75, 1.1)
            pts.append((x - rw + 2 * rw * u, yb + d))
        pts.append((x + rw, yb))
        poly(c, pts, "8d84b4", 2.5)
        for k in range(2, n - 1, 2):
            line(c, ((pts[k][0], yb + 6), (pts[k][0] + rng.uniform(-10, 10), pts[k][1] - 6)), dk("8d84b4", .18), 2, .8)
        poly(c, [pts[0], pts[1], pts[2], (x - rw * .45, yb)], lt("8d84b4", .2), 0, .6, out=False)
        oval(c, x, yb, rw, .32 * p * wm * .28, "7dbb6a", 2.2)
        for _ in range(7):
            u = rng.uniform(-.92, .92)
            r = rng.uniform(.1, .18) * w * 1.6
            oval(c, x + u * rw, yb - r * .3, r, r * .8, rng.choice(("5a9a5e", "74b46a", "8cc870")), 1.5)
    g = cairo.LinearGradient(x - w, 0, x + w, 0)
    for t, cc in ((0, "d9d2ee"), (.32, WHITE), (.6, WHITE), (1, "bdb3df")):
        g.add_color_stop_rgb(t, *I.C(cc))
    c.rectangle(x - w, yt, 2 * w, yb - yt); c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*I.C("8a80b0")); c.set_line_width(2); c.stroke()
    n = rows or max(1, int(hm / 3.2))
    for k in range(n):
        yy = yb - (yb - yt) * (k + .1) / n
        if k:
            S.box(c, x - w * 1.03, yy, w * 2.06, .16 * p, GOLD, 2, 1.2)
        ww, wh = .62 * p * min(1.3, wm / 3.4), 1.25 * p
        cnt = 3 if wm >= 4.5 else 2
        for i in range(cnt):
            wx = x + (i - (cnt - 1) / 2) * w * (1.15 if cnt == 2 else .62)
            wy = yb - (yb - yt) * (k + .78) / n
            on = rng.random() < lit
            c.new_path(); c.move_to(wx - ww / 2, wy + wh); c.line_to(wx - ww / 2, wy + ww / 2)
            c.arc(wx, wy + ww / 2, ww / 2, math.pi, math.tau); c.line_to(wx + ww / 2, wy + wh); c.close_path()
            fin(c, "ffd98a" if on else "9ea8ee", 1.8)
            line(c, ((wx, wy + 2), (wx, wy + wh)), GOLD, max(1.2, .05 * p))
            if on and L:
                L.light("far", wx, wy + wh * .5, .9 * p, "ffd27a", .75)
    S.box(c, x - w * 1.18, yt - .1 * p, w * 2.36, .5 * p, WHITE, 3, 2)              # parapet
    S.box(c, x - w * 1.22, yt - .22 * p, w * 2.44, .2 * p, GOLD, 3, 1.5)
    apex = (x, yt - (roof + .2) * p)
    poly(c, [(x - w * 1.12, yt - .2 * p), (x + w * 1.12, yt - .2 * p), apex], VIO, 2.2)
    poly(c, [(x + w * .2, yt - .2 * p), (x + w * 1.12, yt - .2 * p), apex], VIO2, 0, .55, out=False)
    for k in (1, 2, 3):
        u = k / 4
        ww = w * 1.12 * (1 - u)
        line(c, ((x - ww, yt - .2 * p - roof * p * u), (x + ww, yt - .2 * p - roof * p * u)), lt(VIO, .2), max(1.2, .05 * p), .7)
    line(c, (apex, (apex[0], apex[1] - .9 * p)), GOLD2, max(2, .07 * p))
    star(c, apex[0], apex[1] - 1.1 * p, .32 * p, GOLD, 1.2)
    if banner:
        hh = min(hm * .45, 5.)
        bx, by = x, yt + (yb - yt) * .28
        poly(c, [(bx - .5 * p, by), (bx + .5 * p, by), (bx + .5 * p, by + hh * p), (bx, by + (hh - .5) * p), (bx - .5 * p, by + hh * p)], banner, 1.6)
        star(c, bx, by + hh * .4 * p, .32 * p, GOLD, 1.2)
    return (x, yt), (x, yb)


# ------------------------------------------------------------------ geometry for shots
def circle_pts(key, x, y, r=3.0, n=72, zmin=.45):
    """The 3 m circle of Ben standing at screen floor point (x, y): true ground circle as a screen polygon."""
    cam = cam_of(key)
    xm, z = cam.world(x, y)
    out = []
    for k in range(n):
        a = k * math.tau / n
        out.append(cam.pt(xm + math.cos(a) * r, 0, max(zmin, z + math.sin(a) * r)))
    return out


def cam_of(key):
    name, tod, var = S.parse(key)[:3]
    for k in (f"{name}:{tod}+{var}", f"{name}+{var}", f"{name}:{tod}", name):
        if k in CAMS:
            return CAMS[k]
    return LIBCAM


def inside(pt_, pg):
    x, y = pt_
    r, j = False, len(pg) - 1
    for i in range(len(pg)):
        (x1, y1), (x2, y2) = pg[i], pg[j]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            r = not r
        j = i
    return r


# ------------------------------------------------------------------ far people (LAYERS ONLY, never baked): same look as rz_cast students
SKINS = ("f2cba6", "f6d3b4", "eab98e", "f0c49c", "c98a5e", "a8714c", "8a5a3e", "d9a27a")
HAIRS = ("5b3524", "2a1c1a", "c89a4a", "8a3f22", "3a2622", "b8542a", "6a4a34")
KID_TOPS = ("c9c0b0", "b4cf86", "d8d2c6", "a85448", "8a8880", "dfc49a", "76805e", "9a6684", "4a464c", "cfa03e", "a47c50", "8f6fb4")
KID_PANTS = ("3a3544", "4a4050", "5a4a40", "33303c")


def head_s(c, x, y, r, rng, face=0., eyes=True, back=False):
    """Skin-coloured anime head of radius r centred at (x, y): hair cap, ink rim, eyes."""
    skin, hair = rng.choice(SKINS), rng.choice(HAIRS)
    kind = rng.randint(0, 5)
    lw = max(1., r * .07)
    if kind == 1:                                                    # long hair behind the head
        S.box(c, x - r * 1.08, y - r * .5, r * 2.16, r * 1.75, hair, r * .5, lw)
    elif kind == 2:                                                  # curly volume
        for k in range(9):
            a = math.pi * (.92 + k * 1.16 / 8)
            oval(c, x + math.cos(a) * r * .95, y + math.sin(a) * r * .9, r * .36, r * .34, hair, lw)
    elif kind == 3:
        oval(c, x, y - r * 1.22, r * .42, r * .38, hair, lw)
    oval(c, x, y, r, r, skin if not back else hair, lw)
    if back:
        return
    if r > 5:                                                        # soft cheek shade
        c.save(); c.new_path(); c.arc(x, y, r * .96, 0, math.tau); c.clip()
        oval(c, x + r * .3, y + r * .95, r * 1.1, r * .55, dk(skin, .12), 0, .5, out=False)
        c.restore()
    c.new_path(); c.arc(x, y, r * 1.04, math.pi * 1.04, math.pi * 1.96)
    if kind in (0, 4):
        for k in range(6):
            u = k / 5
            c.line_to(x + r * (.98 - 1.96 * u), y - r * (.34 + (.2 if k % 2 else 0)))
    else:
        c.curve_to(x + r * .5, y - r * .5, x - r * .3, y - r * .62, x - r * 1.0, y - r * .12)
    c.close_path(); fin(c, hair, lw)
    if eyes:
        for s in (-1, 1):
            ex = x + (s * .36 + face * .3) * r
            oval(c, ex, y + r * .12, r * .17, r * .22, "ffffff", 1, out=False)
            oval(c, ex + face * r * .04, y + r * .14, r * .1, r * .16, "33241f", 1, out=False)
        if r > 9:
            line(c, ((x + face * r * .3 - r * .12, y + r * .55), (x + face * r * .3 + r * .12, y + r * .55)), "6a3a34", max(1, r * .06))


def kid(c, xm, z, rng, pose="stand", hm=None, face=None, h0=0., top=None, back=False):
    """One far person standing at world (xm, z), height hm metres. pose: stand | walk | run | cheer | sit (on a .30 m seat)."""
    x, y = K.pt(xm, h0, z)
    p = K.pz(z) * (hm or rng.uniform(1.52, 1.78)) / 1.71
    face = rng.uniform(-.7, .7) if face is None else face
    top = top or rng.choice(KID_TOPS)
    pants = rng.choice(KID_PANTS)
    d = 1 if face >= 0 else -1
    lw = max(1., .012 * p)
    if pose != "sit":
        S.shadow(c, x, y, .32 * p, .2)
    hipy, shy = y - .66 * p, y - 1.13 * p
    if pose == "sit":
        hipy, shy = y - .34 * p, y - .84 * p
        for s in (-1, 1):
            line(c, ((x + s * .12 * p, y - .3 * p), (x + s * .13 * p, y - .05 * p)), pants, .13 * p)
            oval(c, x + s * .12 * p, y - .33 * p, .1 * p, .085 * p, pants, lw)
            oval(c, x + s * .14 * p, y - .03 * p, .1 * p, .05 * p, "f0ecf4", lw)
    else:
        sw = dict(walk=.17, run=.34).get(pose, 0)
        for s in (-1, 1):
            fx = x + s * .1 * p + (s * sw * p if sw else 0)
            lift = .16 * p if pose == "run" and s != d else 0
            if pose == "run":
                kx, ky = x + s * (.16 if s == d else .06) * p + (0 if s == d else -d * .02 * p), y - .36 * p
                line(c, ((x + s * .06 * p, hipy + .02 * p), (kx, ky), (fx, y - .06 * p - lift)), pants, .13 * p)
            else:
                line(c, ((x + s * .1 * p, hipy), (fx, y - .07 * p)), pants, .14 * p)
            oval(c, fx + d * .03 * p, y - .035 * p - lift, .11 * p, .052 * p, "f0ecf4", lw)
    skin_state = rng.getstate()
    skin = rng.choice(SKINS); rng.setstate(skin_state)
    arms = dict(stand=((.27, .5), (-.27, .5)), walk=((.33, .42), (-.3, .44)), run=((.36, .2), (-.34, .3)), cheer=((.34, -.42), (-.34, -.42)),
                sit=((.2, .42), (-.2, .42))).get(pose)
    S.box(c, x - .23 * p, shy, .46 * p, hipy - shy + .06 * p, top, .11 * p, lw)
    rect(c, x - .21 * p, shy + .24 * p, .42 * p, .07 * p, lt(top, .5))
    for ax, ay in arms:
        s = 1 if ax > 0 else -1
        a, b = (x + s * .19 * p, shy + .09 * p), (x + ax * p, shy + ay * p)
        m = (x + s * .29 * p, shy + ay * .5 * p)
        line(c, (a, m, b), dk(top, .3), .125 * p); line(c, (a, m, b), top, .1 * p)
        oval(c, b[0], b[1] + (.03 if ay > 0 else -.03) * p, .06 * p, .06 * p, skin, lw)
    head_s(c, x + face * .02 * p, shy - .25 * p, .285 * p, rng, face, back=back)


def dots(c, x0, x1, y, r, rng, dense=1.):
    """Very far crowd row (< 9 px heads): shirt + skin dot + hair arc."""
    x = x0 + rng.uniform(0, r)
    while x < x1:
        yy = y + rng.uniform(-r * .2, r * .2)
        rect(c, x - r, yy + r * .5, 2 * r, r * 1.7, rng.choice(KID_TOPS))
        c.new_path(); c.arc(x, yy, r, 0, math.tau); c.set_source_rgb(*I.C(rng.choice(SKINS))); c.fill()
        c.new_path(); c.arc(x, yy - r * .1, r * 1.02, math.pi, math.tau); c.set_source_rgb(*I.C(rng.choice(HAIRS))); c.fill()
        x += r * rng.uniform(2.2, 2.9) / dense


def blossom(c, xm, z, hm=5.5, seed=0, cols=("f4bcd4", "eda3c3", "f9d6e4", "df8db3")):
    """Pink blossom tree: forked trunk, dense small puffs (never big blobs)."""
    x, y = K.pt(xm, 0, z)
    p = K.pz(z)
    rng = random.Random(seed)
    S.shadow(c, x, y, 1.0 * p, .2)
    tw_ = .2 * p
    poly(c, [(x - tw_, y), (x - tw_ * .55, y - hm * .42 * p), (x + tw_ * .55, y - hm * .42 * p), (x + tw_, y)], "8a6470", 2)
    cy = y - hm * .7 * p
    for a in (-.75, -.25, .3, .8):
        line(c, ((x, y - hm * .36 * p), (x + a * hm * .3 * p, cy)), "8a6470", tw_ * .55)
    rx, ry = hm * .34 * p, hm * .29 * p
    puffs = []
    for _ in range(80):
        a, q = rng.uniform(0, math.tau), math.sqrt(rng.random())
        puffs.append((x + math.cos(a) * q * rx, cy + math.sin(a) * q * ry, rng.uniform(.26, .42) * p))
    puffs.sort(key=lambda t: -t[1])
    for q, (px, py, r) in enumerate(puffs):
        u = (py - (cy - ry)) / (2 * ry)
        oval(c, px, py, r, r * .9, cols[3] if u > .72 else (cols[1] if u > .42 else cols[0]), 1.6)
    for px, py, r in puffs[::3]:
        oval(c, px - r * .2, py - r * .3, r * .45, r * .35, cols[2], 1, .8, out=False)
    for _ in range(26):                                              # fallen petals on the ground (flat)
        qx, qz = xm + rng.uniform(-1.4, 1.4), z + rng.uniform(-.6, .8)
        a, b = K.pt(qx, 0, qz)
        oval(c, a, b, .045 * p, .018 * p, cols[1], 1, .9, out=False)


def _bbox(a):
    from PIL import Image
    return Image.fromarray(a[..., 3].copy(), "L").getbbox()


def to_rgba(surf):
    """cairo layer (premultiplied BGRA) -> PIL RGBA; PIL does the un-premultiply in C."""
    from PIL import Image
    S._arr(surf)
    return Image.frombuffer("RGBa", (W, H), bytes(surf.get_data()), "raw", "BGRa", 0, 1).convert("RGBA")


def warm_night(L, k=(.86, .70, .62), add=(6, 3, 8)):
    """Lamp-lit home at night: warm amber-violet dim instead of the lib's cold night grade (the set must be in S.NATIVE)."""
    import numpy as np
    for surf in S._surfaces(L):
        full = S._arr(surf)
        bb = _bbox(full)
        if bb is None:
            continue
        a = full[bb[1]:bb[3], bb[0]:bb[2]]                                # only the painted part of the layer
        f = a.astype(np.float32)
        al = f[..., 3:4] / 255
        for ch, (m, d) in enumerate(((k[2], add[2]), (k[1], add[1]), (k[0], add[0]))):     # BGR
            f[..., ch] = f[..., ch] * m + d * al[..., 0]
        f[..., :3] = np.minimum(f[..., :3], f[..., 3:4])
        a[:] = np.clip(f, 0, 255).astype(np.uint8)
        surf.mark_dirty()


def home_grade(L, tod):
    """Room lit by lamps: call at the end of a painter for every tod except day (set in S.NATIVE)."""
    if tod == "night":
        warm_night(L)
    elif tod in ("dusk", "sunrise"):
        warm_night(L, (.98, .86, .78), (6, 2, 4))
    elif tod == "red":
        warm_night(L, (.74, .46, .50), (16, 0, 6))
    elif tod == "storm":
        warm_night(L, (.56, .60, .70), (2, 4, 12))


def glow(L, lights, tod):
    """Lamp halos after the grade. Screen blend, and overlapping pools share one budget, so pale floors never burn to white."""
    night = tod in ("night", "storm")
    for i, (layer, x, y, r, col, a) in enumerate(lights):
        tot = sum(a2 * max(0, 1 - math.hypot(x - x2, y - y2) / (r + r2)) for l2, x2, y2, r2, _, a2 in lights if l2 == layer)
        a *= min(1, .55 / max(tot, 1e-6))
        c = L.ctx[layer]
        c.save(); c.set_operator(cairo.OPERATOR_SCREEN)
        S.halo(c, x, y, r, r * .85, col, a * (.6 if night else .3))
        S.halo(c, x, y, r * .3, r * .28, "fff1cf", a * (.8 if night else .4))
        c.restore()


def tame_lights(L, k=.25):
    """Weaken every registered light (panel-lit rooms at dusk / night: the additive pools would burn the floor out)."""
    L.lights = [(a, x, y, r, col, s_ * k) for a, x, y, r, col, s_ in L.lights]


# ------------------------------------------------------------------ themes
_VIO = (VIO, VIO2, LAV, LAV2, NAVY, "7a66c4", "8a6fc4", "7a66a8", "8a78c0", "6a4a86", "8a6aa6", "b78ac8", "9088b0", "8d84b4", "d9d0e6", "cbbfdc", "f3eef8",
        "f3effa", "b79cf0", "d8cfe6", "d8cbe6")
_GLASS = {"aab6ee": "b9dff2", "9ea8ee": "a9d6ee", "cfd6ff": "d3ecf6", "a9b4f4": "b2daf0", "cfc8ec": "ccd9e4", "e6dcea": "e4e4e2", "bcb6e2": "b8cbdc", "75708a": "6d7280",
          "d9d2de": "dcd8cf", "c0b8c8": "c2bfb8", "d9cfe0": "ddd8ce", "b9aec4": "b9b4ac"}


def _th(main, deep, pale, pale2, dark, wall=None, wall2=None):
    """Accent family replacing the academy violets. wall / wall2 = the lilac bedroom walls."""
    m = (main, deep, pale, pale2, dark, hexmix(main, "ffffff", .16), hexmix(main, "ffffff", .22), hexmix(main, "3a3a4a", .12), hexmix(main, "ffffff", .3),
         hexmix(main, "20202c", .25), hexmix(main, "ffffff", .24), hexmix(main, "ffffff", .4), "9a948c", "958f88", wall or pale2, wall2 or hexmix(pale2, "3a3a4a", .08),
         hexmix(pale, "ffffff", .5), hexmix(pale, "ffffff", .4), hexmix(main, "ffffff", .5), hexmix(pale2, "ffffff", .2), hexmix(pale2, "ffffff", .1))
    return dict(_GLASS, **dict(zip(_VIO, m)))


THEMES = [dict(name="teal", map=_th("2f8f8a", "1f6a66", "e4f1ee", "cbe2dc", "1f3f48", "cfe3ea", "bfd5dd")),
          dict(name="academy violet", map={}, violet=True),
          dict(name="brick", map=_th("bf5a48", "93402f", "f8eadf", "efd3c2", "4a2a2c", "f4dcc6", "e8ccb2")),
          dict(name="leaf", map=_th("5a8f4a", "3f6c34", "eef3df", "d6e2bd", "2c402c", "e2ecc8", "d0dcb2")),
          dict(name="amber", map=_th("d9912e", "a86a1c", "fbf0d8", "f3deb0", "4a3418", "fbe8b8", "efd89e")),
          dict(name="rose", map=_th("cc5f86", "9c4064", "fae8ee", "f2cfdb", "4a2438", "f7dbe4", "ebc9d5"))]
_SKYCOLS = {q for t in (SKY_VIO, SKY_BLU, CLOUD_VIO, CLOUD_BLU) for v in t.values() for q in v} | {"a89cf0", "cfc8ff", "e4dcff", "cfd8ff", "cfc4ff"}


@lru_cache(maxsize=None)
def _unviolet(h, main):
    """Any other light or mid violet of the academy plates: strong ones take the theme hue, pale ones become a soft warm-neutral tint."""
    if h in _SKYCOLS:
        return h
    hh, l, s_ = colorsys.rgb_to_hls(*_C(h))
    if .625 < hh <= .70 and l > .62 and s_ > .5:                         # periwinkle window glass -> sky-blue glass
        return "".join(f"{round(v * 255):02x}" for v in colorsys.hls_to_rgb(.555, l, .62))
    if not .655 < hh < .82 or l < .24:
        return h
    mh, ml, ms = colorsys.rgb_to_hls(*_C(main))
    if l > .74:
        r = colorsys.hls_to_rgb(mh, l, min(s_, .30) * .55)
    else:
        r = colorsys.hls_to_rgb(mh, l, min(s_, ms))
    return "".join(f"{round(v * 255):02x}" for v in r)


TEXT = {}                                             # {"OLD SIGN": "NEW SIGN"}: set by sets_lib.bake(key, text={...})
_C, _LABEL, _TW = I.C, S.label, tw


@contextlib.contextmanager
def theme(k, text=None):
    """While active, colours in the theme map are swapped (every painter resolves colours through ifnlib.C)."""
    th = THEMES[k % len(THEMES)]
    mp, txt = th["map"], dict(TEXT, **(text or {}))
    old = (dict(THEME), S.label, globals()["label"], globals()["tw"])

    main = mp.get(VIO)

    def C(h, a=None):
        h = h.lstrip("#")
        return _C(mp.get(h) or (_unviolet(h, main) if main else h), a)

    def lab(c, t, *a, **k_):
        return _LABEL(c, txt.get(t, t), *a, **k_)

    def tw2(c, t, size):
        return _TW(c, txt.get(t, t), size)
    I.C = C
    S.label = K.label = lab; globals()["label"] = lab; globals()["tw"] = tw2
    THEME.update(violet=bool(th.get("violet")), name=th["name"])
    _sky_tables(THEME["violet"])
    try:
        yield
    finally:
        I.C = _C
        THEME.update(old[0]); K.label = old[1]; S.label, globals()["label"], globals()["tw"] = old[1:]
        _sky_tables(False)


ENGINE_SETS, MODULE = set(), {}


def stage(name, tod="day", pals=None, info=""):
    """Register a painter; the set gets all themes as palettes p0..p5."""
    def wrap(fn):
        ENGINE_SETS.add(name)
        MODULE[name] = sys.modules[fn.__module__].__file__
        return S.stage(name, tod=tod, pals=pals or [dict(theme=i) for i in range(len(THEMES))], info=info)(fn)
    return wrap


# ------------------------------------------------------------------ bake: layer stack, disk cache, compose
CACHE = HERE / "cache"


def _build(key, text=None):
    """All layers of a key as PIL images: [(name, image)] with sky, clouds, far (RGBA without sky), movables, mid, fronts, near."""
    name, tod, variant, flags, pal, clutter, empty = S.parse(key)
    if name not in S.DRAW:
        raise KeyError(f"unknown set {name!r}; known: {sorted(S.DRAW)}")
    if tod not in S.TIMES:
        raise ValueError(tod)
    with theme(pal if name in ENGINE_SETS else 1, text):
        opts = dict(flags)
        opts.update(variant=variant, pal=S._pal(name, pal), clutter=clutter, empty=empty, tod=tod)
        L = S.Layers(tod, opts)
        L.cloud_surf = None
        S.DRAW[name](L, opts)
        if tod != "day":
            lights, L.lights = L.lights, []
            if name not in S.NATIVE:
                S._grade(L, tod)
            glow(L, lights, tod)
        if L.sky_fn and (L.cloud_surf is not None or (tod != "day" and name not in S.NATIVE)):
            sc = L.ctx["sky"]
            sc.save(); sc.set_operator(cairo.OPERATOR_CLEAR); sc.paint(); sc.restore()
            L.sky_fn(sc, tod)
        for fn in L.post:
            fn(L)
    out = [("sky", to_rgba(L.surf["sky"]))]
    if L.cloud_surf is not None:
        out.append(("clouds", to_rgba(L.cloud_surf)))
    out.append(("farfg", to_rgba(L.surf["far"])))
    out += [(k, to_rgba(s)) for k, s in L.movable.items() if k in L.under]
    out.append(("mid", to_rgba(L.surf["mid"])))
    out += [(f"front_{b}", to_rgba(L.fronts[b])) for b in sorted(L.fronts)]
    out += [(k, to_rgba(s)) for k, s in L.movable.items() if k not in L.under]
    out.append(("near", to_rgba(L.surf["near"])))
    return out, sorted(L.under), sorted(L.off)


@lru_cache(maxsize=None)
def _src(name):
    h = hashlib.sha1()
    for p in (HERE / "la_core.py", HERE / "la_props.py", HERE / "la_nature.py", HERE / "sets_engine.py", Path(MODULE.get(name, __file__))):
        h.update(p.read_bytes())
    return h.hexdigest()[:16]


def fname(key):
    return key.replace(":", "_").replace("+", "_")


def _dir(key, text):
    return CACHE / (fname(key) + ("" if not text else "_t" + hashlib.sha1(repr(sorted(text.items())).encode()).hexdigest()[:8]))


def _meta(key, text=None):
    """Cache folder and meta of a key; bakes it first when missing or stale (meta.json is written last)."""
    d, name = _dir(key, text), S.parse(key)[0]
    try:
        meta = json.loads((d / "meta.json").read_text())
        if meta["src"] == _src(name):
            LAYER_Z.setdefault(name, {}).update(meta["lz"])
            return d, meta
    except (OSError, ValueError):
        pass
    lay, under, off = _build(key, text)
    os.makedirs(d, exist_ok=True)
    (d / "meta.json").unlink(missing_ok=True)
    order = []
    for k, im in lay:
        if im.getbbox() is None and k not in ("mid", "sky", "farfg"):
            continue                                                     # empty layer: nothing to compose
        im.save(d / f"{k}.png", compress_level=1)
        order.append(k)
    meta = dict(src=_src(name), order=order, under=under, off=off, lz=LAYER_Z.get(name, {}))
    tmp = d / f"meta{os.getpid()}.tmp"
    tmp.write_text(json.dumps(meta)); os.replace(tmp, d / "meta.json")
    return d, meta


@lru_cache(maxsize=2)
def _stack(key, text=None):
    from PIL import Image
    text = dict(text) if text else None
    d, meta = _meta(key, text)
    return {k: Image.open(d / f"{k}.png").convert("RGBA") for k in meta["order"]}, meta


def paint(key, cast=(), on=(), hide=(), t=0., vignette=True, text=None, wind=14.):
    """RGB plate with people between the layers. cast = [(feet_y, fn(im_rgba) -> None)]: a person is painted before every
    front / depth layer whose base y is lower on screen than the feet. on / hide = movable layers to switch.
    t (s) drifts the clouds at `wind` px/s (0 = still)."""
    from PIL import Image, ImageChops
    lay, meta = _stack(key, tuple(sorted(text.items())) if text else None)
    name, tod, _, flags = S.parse(key)[:4]
    lz, off, under = meta["lz"], meta["off"], meta["under"]

    def vis(k):
        return k in on or (k not in hide and flags.get(k, k not in off))
    im = lay["sky"].copy()
    if "clouds" in lay:
        dx = int(round(t * wind)) % W
        im.alpha_composite(ImageChops.offset(lay["clouds"], dx, 0) if dx else lay["clouds"])
    im.alpha_composite(lay["farfg"])
    special = ("sky", "clouds", "farfg", "mid", "near")
    for k in lay:
        if k in under and vis(k):
            im.alpha_composite(lay[k])
    im.alpha_composite(lay["mid"])
    fronts = [(int(k[6:]), 2, lay[k]) for k in lay if k.startswith("front_")]
    over = [k for k in lay if k not in special and k not in under and not k.startswith("front_") and vis(k)]
    items = [(y, 1, f) for y, f in cast] + fronts + [(lz[k], 0, lay[k]) for k in over if k in lz]
    for y, kind, o in sorted(items, key=lambda q: (q[0], q[1])):
        o(im) if kind == 1 else im.alpha_composite(o)
    for k in over:
        if k not in lz:
            im.alpha_composite(lay[k])
    if "near" in lay:
        im.alpha_composite(lay["near"])
    if vignette:
        im.alpha_composite(_vig(.2 if tod in ("day", "sunrise") else .5))
    return im.convert("RGB")


@lru_cache(maxsize=2)
def _vig(k):
    from PIL import Image
    vig = Image.radial_gradient("L").resize((W, H))
    d = Image.new("RGBA", (W, H), (18, 16, 40, 0))
    d.putalpha(vig.point(lambda v: int(max(0, v - 150) * k)))
    return d


# ------------------------------------------------------------------ framings
def framings(key):
    """{name: (x0, y0, w, h)} 16:9 crops of the plate: wide, medium, close (automatic from the marks) + the set's own."""
    m = S.marks(key)
    st = m.get("stand", {})
    out = dict(wide=(0, 0, W, H))
    own = {}
    name, tod, var = S.parse(key)[:3]
    for k in (name, f"{name}+{var}"):
        if k in FRAMES:
            own = FRAMES[k]
    if st:
        n0 = "center" if "center" in st else next(iter(st))
        x, y = st[n0]
        hs = m["hs"][n0]
        out["medium"] = _fit(x, y - .52 * hs, hs * 1.28 * 16 / 9)
        out["close"] = _fit(x, y - .80 * hs, hs * .62 * 16 / 9)
    if m.get("seats"):
        k = next(iter(m["seats"]))
        x, y = m["seat_floors"].get(k, m["floor_y"]), 0
        hs = m["seat_hs"][k]
        out["seat"] = _fit(m["seats"][k][0], x - .45 * hs, hs * 1.1 * 16 / 9)
    out.update({k: _fit(*v) for k, v in own.items()})
    return out


def _fit(cx, cy, w):
    w = min(max(w, 480), W)
    h = w * 9 / 16
    return (round(min(max(cx - w / 2, 0), W - w)), round(min(max(cy - h / 2, 0), H - h)), round(w), round(h))
