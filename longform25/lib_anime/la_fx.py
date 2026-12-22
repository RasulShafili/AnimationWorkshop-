"""la_fx — shared FX library (helper fx, 2026-12-22). README_FX.md = how to use, la_fx_index.json = search by tag.

    import la_fx as fx
    fx.fire_ground(c, x, floor_y, t, 120, width=600)          # loop: t = any running clock (seconds)
    fx.explosion(c, x, floor_y, t - t_hit, 260)               # one-shot: t = seconds since the event
    fx.fire_ground(c, x, floor_y, t, 120, night=1)            # night 0..1 = same effect graded for a night plate

One signature: fx.<name>(c, x, y, t, size, *, night=0, seed=0, ...). Pixels, y down, cairo context c.
- kind "loop": seamless, frame(t) == frame(t + period). Any t, also negative.
- kind "shot": draws nothing for t < 0 or t >= dur; starts from nothing and ends in nothing.
- kind "hold": grows from nothing at t = 0, then stays (idle shimmer); end it with its own parameter (melt, k, open).
- size and the anchor (x, y) are described per effect: fx.info("explosion") or the index. anchor "ground" = y is the floor
  line, "hand" = the point in the hand, "centre" = middle, "foot" = the ankle, "frame" = top-left of the picture region.
- layer="back"/"front"/"both" where an actor can stand inside (tornado, fire_ring, power_ring).
- seed changes the shapes AND shifts the loop, so two copies never move together.
Nothing here imports a film. Copied and rebuilt from island/is_fx, rankzero/rz_fx, loser/lo_fx (approved films)."""
import functools
import inspect
import math
import os
import sys
from contextlib import contextmanager
from math import cos, exp, pi, sin, tau
from pathlib import Path
from random import Random

import cairo

_ifn = str(Path(__file__).resolve().parents[1] / "ifn")
if _ifn not in sys.path:
    sys.path.append(_ifn)
import ifnlib as I  # noqa: E402

INK, WHITE, CREAM = "3a2f3e", "fffefa", "fff4dc"
GOLD, NIGHT = "ffcb45", "1a2250"
REG = {}
CLIP_GROUPS = True          # test_la_fx switches it off to prove that no group clip ever cuts a picture


def fx(kind, dur, size, anchor, tags):
    """Register an effect. dur = loop period (s) or one-shot length (s)."""
    def wrap(fn):
        @functools.wraps(fn)
        def run(c, x, y, t, size_=None, *a, **k):
            if size_ is None:
                size_ = k.pop("size", inspect.signature(fn).parameters["size"].default)
            d = run.length(k) if run.length else dur
            if size_ <= 0 or (kind != "loop" and t < 0) or (kind == "shot" and t >= d):
                return None
            if kind == "loop":
                t = (t + k.get("seed", 0) * .618 * dur) % dur
            c.save()
            try:
                c.new_path()
                c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.set_line_join(cairo.LINE_JOIN_ROUND)
                return fn(c, x, y, t, size_, *a, **k)
            finally:
                c.restore()
        run.kind, run.dur, run.length = kind, dur, None
        REG[fn.__name__] = dict(kind=kind, dur=dur, size=size, anchor=anchor, tags=tags.split(),
                                doc=" ".join((fn.__doc__ or "").split()), fn=run,
                                args=str(inspect.signature(fn)))
        return run
    return wrap


def info(name):
    r = REG[name]
    return f"{name}{r['args']}\n  {r['kind']} {r['dur']} s | size = {r['size']} | anchor = {r['anchor']}\n  {r['doc']}\n  status: {' '.join(__import__('la_status').of('fx', name))}"


def find(*words):
    """fx.find('water') -> names whose name, tags or doc hold every word."""
    import la_status
    return la_status.keep("fx", [n for n, r in REG.items() if all(w.lower() in " ".join((n, *r["tags"], r["doc"])).lower() for w in words)])


# ------------------------------------------------------------------------------------------------------------ helpers
def clamp(v, a=0., b=1.):
    return a if v < a else b if v > b else v


def ease(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def out3(u):
    return 1 - (1 - clamp(u)) ** 3


def back(u, k=1.7):
    """ease-out with a small overshoot"""
    u = clamp(u) - 1
    return 1 + (k + 1) * u ** 3 + k * u * u


def seg(t, a, b):
    return clamp((t - a) / (b - a))


def bell(u):
    return max(0., sin(pi * clamp(u)))


def rgb(col):
    return I.C(col) if isinstance(col, str) else tuple(col[:3])


def mix(a, b, u):
    a, b = rgb(a), rgb(b)
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def nt(col, night, k=.6):
    """colour of a thing that is LIT by the scene (smoke, dust, paper), graded for the night"""
    if not night:
        return rgb(col)
    r = rgb(col)
    lum = sum(r) / 3
    g = tuple((v * .88 + lum * .12) for v in r)
    return mix(g, NIGHT, k * night)


def dk(col, u=.35):
    return mix(col, "1a1020", u)


def lt(col, u=.35):
    return mix(col, "ffffff", u)


def ink(c, col, a=1.):
    c.set_source_rgba(*rgb(col), clamp(a))


def path(c, pts, closed=True):
    c.new_path()
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    if closed:
        c.close_path()


def smooth(c, pts, closed=True, new=True):
    """Catmull-Rom path through the points"""
    n = len(pts)
    if new:
        c.new_path()
    c.move_to(*pts[0])
    for i in range(n if closed else n - 1):
        p0, p1 = pts[(i - 1) % n if closed else max(i - 1, 0)], pts[i]
        p2, p3 = pts[(i + 1) % n], pts[(i + 2) % n if closed else min(i + 2, n - 1)]
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                   p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if closed:
        c.close_path()


def fill(c, col, a=1., edge=None, lw=0):
    ink(c, col, a)
    if edge is None or lw <= 0:
        c.fill()
    else:
        c.fill_preserve()
        ink(c, edge, a)
        c.set_line_width(lw)
        c.stroke()


def dot(c, x, y, r, col, a=1., h=1., edge=None, lw=0):
    if r <= 0 or a <= 0:
        return
    I.ell(c, x, y, r, r * h)
    fill(c, col, a, edge, lw)


def stroke(c, pts, col, w, a=1.):
    if a <= 0 or w <= 0 or len(pts) < 2:
        return
    path(c, pts, False)
    ink(c, col, a)
    c.set_line_width(w)
    c.stroke()


def taper(c, pts, w, col, a=1., head=0., tail=0.):
    """ribbon that is w wide in the middle, tail*w at the start, head*w at the end: no blunt line ends"""
    if a <= 0 or len(pts) < 2:
        return
    n = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        x0, y0 = pts[max(0, i - 1)]
        x1, y1 = pts[min(n - 1, i + 1)]
        d = math.hypot(x1 - x0, y1 - y0) or 1
        u = i / (n - 1)
        k = w / 2 * max(bell(u) ** .7, tail * (1 - u), head * u)
        left.append((x - (y1 - y0) / d * k, y + (x1 - x0) / d * k))
        right.append((x + (y1 - y0) / d * k, y - (x1 - x0) / d * k))
    path(c, left + right[::-1])
    fill(c, col, a)


def glow(c, x, y, r, col, a=1., h=1., add=False):
    if r <= 0 or a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(r, r * h)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    for u, k in ((0, 1), (.25, .68), (.5, .3), (.75, .08), (1, 0)):
        g.add_color_stop_rgba(u, *rgb(col), clamp(a) * k)
    if add:
        c.set_operator(cairo.OPERATOR_ADD)
    c.set_source(g)
    c.new_path()
    c.arc(0, 0, 1, 0, tau)
    c.fill()
    c.restore()


def star4(c, x, y, r, col=WHITE, a=1., k=.2, rot=0., n=4):
    if r <= 0 or a <= 0:
        return
    path(c, [(x + sin(rot + i * pi / n) * r * (k if i % 2 else 1), y - cos(rot + i * pi / n) * r * (k if i % 2 else 1))
             for i in range(2 * n)])
    fill(c, col, a)


@contextmanager
def at(c, x=0, y=0, k=1, rot=0, kx=None):
    c.save()
    try:
        c.translate(x, y)
        if rot:
            c.rotate(rot)
        sx = kx if kx is not None else k
        c.scale(math.copysign(max(abs(sx), 1e-3), sx), math.copysign(max(abs(k), 1e-3), k))   # never a singular matrix
        yield
    finally:
        c.restore()


@contextmanager
def group(c, x0, y0, x1, y1, a=1.):
    """draw the block as one flat layer with alpha a (overlapping puffs do not add up)"""
    c.save()
    try:
        if CLIP_GROUPS:
            c.rectangle(x0, y0, x1 - x0, y1 - y0)
            c.clip()
        c.push_group()
        try:
            yield
        finally:
            c.pop_group_to_source()
        c.paint_with_alpha(clamp(a))
    finally:
        c.restore()


def puffs(c, balls, col, a=1., lw=2., light=None, shade=None, edge=None):
    """one outlined cloud made of balls [(x, y, r)...]: a single outline round the whole shape, soft light on top-left"""
    balls = [b for b in balls if b[2] > .3]
    if not balls or a <= 0:
        return
    light, shade, edge = light or lt(col, .1 + .42 * sum(rgb(col)) / 3), shade or dk(col, .14), edge or dk(col, .42)
    m = lw + 2
    box = (min(x - r for x, y, r in balls) - m, min(y - r for x, y, r in balls) - m,
           max(x + r for x, y, r in balls) + m, max(y + r for x, y, r in balls) + m)
    with group(c, *box, a):
        for f, cc in ((0, edge), (1, shade), (2, col), (3, light)):
            ink(c, cc)
            for x, y, r in balls:
                if f == 0:
                    q = (x, y, r + lw)
                elif f == 1:
                    q = (x, y, r)
                elif f == 2:
                    q = (x - r * .1, y - r * .13, r * .84)
                else:
                    q = (x - r * .27, y - r * .33, r * .45)
                c.new_path()
                c.arc(*q, 0, tau)
                c.fill()


def text_width(c, s, size, font=None):
    c.select_font_face(font or I.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    return c.text_extents(s).x_advance


def fit_size(c, s, w, h, size=None, font=None, least=.35):
    """largest font size (<= size) whose ink fits w x h. AssertionError when the text is far too long for its panel (it would
    shrink below `least` of the wanted size): shorten the text. Independent of the zoom, so wide shots never crash."""
    want = size = min(size or h, h / .74)
    tw = text_width(c, s, 100, font) / 100
    if tw * size > w:
        size = w / tw
    assert size >= least * want, f"text too long: {s!r} would shrink to {size / want:.0%} in a {w:.0f} x {h:.0f} px panel"
    return size


def text(c, s, x, y, size, col, a=1., anchor="c", font=None, box=None, halo=None, hw=0):
    """text with its CAP MIDDLE on y; box=(w, h) shrinks it to fit. Returns the used size."""
    s = str(s)
    if not s:
        return size
    if box:
        size = fit_size(c, s, *box, size=size, font=font)
    w = text_width(c, s, size, font)
    c.new_path()
    c.move_to(x - w * dict(l=0, c=.5, r=1)[anchor], y + size * .355)
    c.text_path(s)
    if halo:
        ink(c, halo, a)
        c.set_line_width(hw or size * .16)
        c.stroke_preserve()
    ink(c, col, a)
    c.fill()
    return size


# =============================================================================================================== FIRE
FIRE_DAY = ("d92a16", "ff6a1a", "ffb41f", "fff3a6")
FIRE_COLS = dict(red=FIRE_DAY, blue=("1b46c8", "2f8cff", "6fd6ff", "effcff"), green=("127a3a", "2fc258", "a4f06a", "f8ffd8"),
                 pink=("b3207a", "ff4fa3", "ff9fd0", "fff0f8"), dark=("3a0f2e", "7a1440", "d92a3a", "ff9a4a"))


def _tongue(c, x, y, h, w, ph, lean, col, a=1., edge=None, lw=0):
    """one flame tongue: round belly, moving S-shaped tip"""
    n, w = 11, min(w, h * .3)
    left, right = [], []
    for i in range(n + 1):
        p = i / n
        sway = h * (.13 * p * sin(5.2 * p - ph) + .05 * p * sin(10 * p - 2 * ph)) + lean * h * p * p
        half = w * (.62 + .9 * p) * (1 - p) ** .92 * (1 + .1 * sin(9 * p - 2 * ph)) if p < .62 else \
            w * (.62 + .9 * p) * (1 - p) ** .92 * (1 + .22 * sin(9 * p - 2 * ph))
        left.append((x + sway - half, y - h * p))
        right.append((x + sway + half, y - h * p))
    pts = left + right[-2::-1] + [(x + w * .42, y + w * .2), (x, y + w * .27), (x - w * .42, y + w * .2)]   # round belly
    smooth(c, pts)
    fill(c, col, a, edge, lw)


def _fire_edge(night, cols):
    return dk(cols[0], .25) if night < .5 else None


@fx("loop", 1.6, "flame height", "ground", "fire flame candle torch match burn hot light")
def flame(c, x, y, t, size=100, lean=0., cols="red", night=0, seed=0, embers=True):
    """One flame (torch, candle, burning hand). lean -1..1 bends the tip in the wind. cols: red blue green pink dark."""
    q = FIRE_COLS[cols] if isinstance(cols, str) else cols
    ph = tau * t / .8
    k = 1 + .05 * sin(ph * 2) + .03 * sin(ph * 3 + 1)
    glow(c, x, y - size * .4, size * (1. + .35 * night), q[1], .3 + .3 * night, 1.05)
    w = size * .3
    for i, (d, f) in enumerate(((-.62, .6), (.6, .66), (0, 1.))):
        _tongue(c, x + d * w, y, size * f * k, w * (.62 if d else 1), ph + i * 2.1 + seed, lean + d * .15, q[0], 1,
                _fire_edge(night, q), max(1., size * .02))
    for col, f, g in ((q[1], .84, .8), (q[2], .62, .58), (q[3], .36, .34)):
        if f > .6:
            for i, (d, e) in enumerate(((-.62, .6), (.6, .66))):
                _tongue(c, x + d * w * .9, y - 1, size * e * f * k, w * .62 * g, ph + i * 2.1 + seed, lean + d * .15, col)
        _tongue(c, x, y - 1, size * f * k, w * g, ph + 4.2 + seed, lean, col)
    if embers:
        _embers(c, x, y - size * .3, t, 1.6, size, w * 1.6, 7, q, seed, lean)


def _embers(c, x, y, t, L, h, w, n, q, seed=0, lean=0., r=.022):
    rng = Random(77 + seed)
    for i in range(n):
        u = (t / L * rng.choice((1, 2)) + rng.random()) % 1
        px = x + rng.uniform(-.5, .5) * w + sin(u * 9 + i) * w * .12 + lean * h * u
        dot(c, px, y - h * (.25 + 1.05 * u), h * r * (1 - u) * rng.uniform(.7, 1.4), q[2 + i % 2], min(1, 5 * (1 - u)))


@fx("loop", 1.6, "height of the tallest flames", "ground", "fire ground field line burning floor wall blaze")
def fire_ground(c, x, y, t, size=120, width=600, k=1., depth=.35, cols="red", lean=0., night=0, seed=0, scorch=True):
    """Fire line on the floor, centred on x, `width` px wide. Three rows (depth = row distance / size), lower towards both
    ends so it never stops at a wall of flame. k 0..1 grows it from single flames to the full field."""
    q = FIRE_COLS[cols] if isinstance(cols, str) else cols
    if k <= 0:
        return
    w = width / 2 * (.25 + .75 * ease(k))
    if scorch:
        glow(c, x, y, w * 1.25, "2a1418", .5, size * .3 / (w * 1.25))
    glow(c, x, y - size * .3, w * 1.25, q[1], .3 + .3 * night, clamp(size * 1.1 / w, .1, 1.2))
    rng = Random(5 + seed)
    step = size * .3
    n = max(1, int(2 * w / step))
    for row in range(3):
        yy = y + size * depth * (row - 1) * .3
        for i in range(n + 1):
            d = (i + .5 * (row % 2) + rng.uniform(-.25, .25)) / n * 2 - 1
            jit, ph0 = rng.uniform(.6, 1.05), rng.uniform(0, tau)
            if abs(d) > 1:
                continue
            h = size * jit * (1 - abs(d) ** 3 * .85) * (.8 + .2 * row / 2) * ease(k * 1.6 - abs(d) * .6)
            if h < size * .08:
                continue
            xx = x + d * w
            ph = tau * t / .8 + ph0
            h *= 1 + .1 * sin(ph)
            _tongue(c, xx, yy, h, size * .17, ph, lean, q[0], 1, _fire_edge(night, q), max(1., size * .014))
            _tongue(c, xx, yy, h * .8, size * .135, ph, lean, q[1])
            _tongue(c, xx, yy, h * .52, size * .1, ph, lean, q[2])
            if row:
                _tongue(c, xx, yy, h * .27, size * .06, ph, lean, q[3])
    _embers(c, x, y - size * .2, t, 1.6, size * 1.3, w * 1.7, int(10 + n * k), q, seed, lean, .016)


@fx("loop", 1.6, "ring radius (px, along x)", "ground", "fire ring circle ground surround safe zone")
def fire_ring(c, x, y, t, size=300, h=70, pitch=.26, layer="both", gap=None, k=1., cols="red", night=0, seed=0):
    """Flames on a floor circle (ellipse, pitch = ry/rx) round an actor: draw layer="back", the actor, layer="front".
    gap=(a0, a1) in radians leaves an opening (0 = right, pi/2 = nearest to the camera)."""
    q = FIRE_COLS[cols] if isinstance(cols, str) else cols
    n = max(12, int(tau * size / (h * .36)))
    if layer != "front":
        glow(c, x, y, size * 1.3, q[1], .22 + .25 * night, pitch * 1.3)
    items = []
    rng = Random(9 + seed)
    for i in range(n):
        a = tau * i / n
        jit, ph0 = rng.uniform(.62, 1.08), rng.uniform(0, tau)
        if gap and gap[0] <= a <= gap[1]:
            continue
        items.append((sin(a), a, jit, ph0))
    for sn, a, jit, ph0 in sorted(items):
        if layer != "both" and (sn > 0) != (layer == "front"):
            continue
        s = h * jit * (1 + .24 * sn) * k
        ph = tau * t / .8 + ph0
        xx, yy = x + size * cos(a), y + size * pitch * sn
        _tongue(c, xx, yy, s, s * .2, ph, 0, q[0], 1, _fire_edge(night, q), max(1., h * .015))
        for f, g, col in ((.8, .16, q[1]), (.52, .115, q[2]), (.27, .07, q[3])):
            _tongue(c, xx, yy, s * f, s * g, ph, 0, col)


def _twister(c, x, y, t, L, size, r0, r1, q, layer, k, night, edge, sway, bands=5, twist=8.5, top_flames=True, dusty=False):
    """funnel used by fire_column, fire_tornado and wind_tornado"""
    w1 = tau / L

    def rad(p):
        return (r0 + (r1 - r0) * p ** 1.7) * size * (1 + .05 * sin(9 * p - 2 * w1 * t))

    def mid(p):
        return x + sway * size * p * sin(3.2 * p - w1 * t)

    n = 70
    H = size * k
    if layer != "front":
        for i in range(6):
            p = i / 5
            glow(c, mid(p), y - H * p, rad(p) * 2.6, q[1], (.1 if dusty else .2) + (.04 if dusty else .16) * night, 1.1)
        # solid body: ragged sides, crown of tongues on the rim
        for i in range(16 if top_flames else 0):               # licks that climb along both sides
            p = (i / 16 + t * (1 + i % 2) / L * .5 * 2) % 1
            d = 1 if i % 2 else -1
            hh = size * k * .15 * bell(p) ** .5
            for f, col in ((1, q[0]), (.7, q[1])):
                _tongue(c, mid(p) + d * rad(p) * (.8 if f == 1 else .72), y - H * p * .86, hh * f, hh * .3 * f, 3 * w1 * t + i * 2, d * .4, col, 1,
                        edge if f == 1 else None, max(1., size * .003))
        if top_flames:
            for j in range(9):
                d = (j / 8 * 2 - 1) * .8
                hh = size * (.15 + .07 * sin(j * 2.4 + 2 * w1 * t)) * (1.1 - .5 * abs(d))
                for f, col in ((1, q[0]), (.78, q[1]), (.5, q[2])):
                    _tongue(c, mid(1) + d * rad(1) * .86, y - H * .985 + size * .015, hh * f, rad(1) * .3 * f, 4 * w1 * t + j * 1.7,
                            d * .25, col, 1, edge if f == 1 else None, max(1., size * .003))
        for f, col in ((1., q[0]), (.86, q[1])):
            left, right = [], []
            for i in range(n + 1):
                p = i / n
                wob = 1 + .09 * sin(26 * p - 5 * w1 * t) + .05 * sin(47 * p - 8 * w1 * t + 1)
                wob2 = 1 + .09 * sin(24 * p - 5 * w1 * t + 2.2) + .05 * sin(43 * p - 8 * w1 * t)
                left.append((mid(p) - rad(p) * f * wob, y - H * p))
                right.append((mid(p) + rad(p) * f * wob2, y - H * p))
            path(c, left + right[::-1])
            fill(c, col, 1, edge if f == 1 else None, max(1., size * .004))
        if top_flames:                                         # front row of the crown: melts the rim into the body
            for j in range(8):
                d = (j / 7 * 2 - 1) * .82
                hh = size * (.17 + .05 * sin(j * 1.9 + 2 * w1 * t + 2))
                base = y - H * .985 + size * (.085 - .05 * abs(d))
                for f, col in ((1, q[1]), (.68, q[2]), (.4, q[3])):
                    _tongue(c, mid(1) + d * rad(1), base, hh * f, rad(1) * .34 * f, 4 * w1 * t + j * 2.3, d * .3, col)
    # spiral sheets: each band climbs while it turns; the far side is darker
    for front in ((False, True) if layer == "both" else ((layer == "front"),)):
        for j in range(bands):
            for wd, col in ((.092, q[0]), (.066, q[1]), (.045, q[2]), (.018, q[3])) if front else ((.06, dk(q[0], .2)), (.03, q[0])):
                run = []

                def flush():
                    if len(run) > 3:
                        m = len(run)
                        up, lo = [], []
                        for i, (px, py, s) in enumerate(run):
                            b = bell(i / (m - 1)) ** .6 * s[0]
                            up.append((px + s[1] * b * .5, py - b * (1 + 1.9 * s[1])))
                            lo.append((px, py + b * .8))
                        smooth(c, up + lo[::-1])
                        fill(c, col, 1 if front else .9)
                    run.clear()
                m = 150
                for i in range(m + 1):
                    p = i / m * .93 + .02
                    a = j * tau / bands + twist * p ** .8 - 2 * w1 * t
                    sn = sin(a)
                    if (sn > .02) != front:
                        flush()
                        continue
                    r = rad(p) * (1.03 if front else .92)
                    lick = max(0., sin(41 * p + j * 2.3 - 3 * w1 * t)) ** 3 * (1 if p < .9 else (1 - p) * 10)
                    fat = .62 + .38 * sin(17 * p + j * 1.9 + 2 * w1 * t)
                    run.append((mid(p) + r * cos(a), y - H * p + sn * r * .2, (size * wd * fat * (.45 + .75 * p), lick)))
                flush()
    return rad, mid


def _base_skirt(c, x, y, t, L, size, r, q, layer, edge, night):
    for i in range(13):
        a = tau * i / 13 + .2
        if layer != "both" and (sin(a) > 0) != (layer == "front"):
            continue
        ph = tau * 4 * t / L + i * 2.3
        h = size * (.1 + .035 * sin(ph * .5 + i))
        for f, col in ((1, q[0]), (.78, q[1]), (.5, q[2])):
            _tongue(c, x + r * 1.45 * cos(a), y + r * .32 * sin(a), h * f, h * .24 * f, ph, cos(a) * .35, col, 1,
                    edge if f == 1 else None, max(1., size * .003))


@fx("loop", 1.6, "column height", "ground", "fire column pillar blast hot jet flame")
def fire_column(c, x, y, t, size=600, width=.2, layer="both", k=1., cols="red", night=0, seed=0):
    """Straight pillar of fire. width = width / height. k grows it. layer back / front round an actor inside."""
    q = FIRE_COLS[cols] if isinstance(cols, str) else cols
    if k <= 0:
        return
    edge = _fire_edge(night, q)
    r = width / 2
    if layer != "front":
        glow(c, x, y, size * width * 2.2, q[1], .5, .28)
        _base_skirt(c, x, y, t, 1.6, size * k, r * size, q, "back", edge, night)
    _twister(c, x, y, t, 1.6, size, r, r * 1.12, q, layer, k, night, edge, .006, twist=9)
    if layer != "back":
        _base_skirt(c, x, y, t, 1.6, size * k, r * size, q, "front", edge, night)
    if layer != "back":
        _embers(c, x, y - size * .2, t, 1.6, size * k, size * width * 2.2, 26, q, seed, 0, .008)


@fx("loop", 2.4, "tornado height", "ground", "fire tornado whirl twister vortex storm climax")
def fire_tornado(c, x, y, t, size=800, layer="both", k=1., r0=.07, r1=.2, cols="red", night=0, seed=0):
    """Fire whirl: narrow foot on the ground, wide flaming mouth, flying embers. k 0..1 = growth; run k back to 0 to let it die.
    Actor inside: layer="back", actor, layer="front"."""
    q = FIRE_COLS[cols] if isinstance(cols, str) else cols
    if k <= 0:
        return
    edge = _fire_edge(night, q)
    if layer != "front":
        glow(c, x, y, size * .42, q[1], .45 + .2 * night, .22)
        _base_skirt(c, x, y, t, 2.4, size * k, r0 * size, q, "back", edge, night)
    rad, mid = _twister(c, x, y, t, 2.4, size * k, r0, r1, q, layer, 1., night, edge, .035)
    if layer != "back":
        _base_skirt(c, x, y, t, 2.4, size * k, r0 * size, q, "front", edge, night)
        rng = Random(31 + seed)
        for i in range(60):
            p = (rng.random() + t / 2.4) % 1
            a = rng.uniform(0, tau) + tau * 2 * t / 2.4
            rr = rad(p) * rng.uniform(1.15, 1.7)
            s = size * k * rng.uniform(.003, .008) * bell(p) ** .4
            px, py = mid(p) + rr * cos(a), y - size * k * p + rr * .2 * sin(a)
            dot(c, px, py, s, q[2 + i % 2], 1, 1.6)


@fx("loop", .8, "ball radius", "centre", "fire fireball ball trail comet projectile magic hand")
def fireball(c, x, y, t, size=40, ang=0., speed=1., cols="red", night=0, seed=0):
    """Burning ball. speed 0 = held above the palm (flames go up), 1 = flying with a trail; ang = flight direction (radians,
    0 = right). Text-free, so it may also be used mirrored."""
    q = FIRE_COLS[cols] if isinstance(cols, str) else cols
    glow(c, x, y, size * 3.2, q[1], .4 + .3 * night)
    edge = _fire_edge(night, q)
    ph = tau * t / .8
    rot = -pi / 2 if speed < .15 else ang + pi             # direction the tail points to
    L = size * (2. + 4.2 * speed)
    with at(c, x, y, 1, rot + pi / 2):                     # tail goes "up" in the local frame
        for i, (d, f) in enumerate(((-.62, .62), (.62, .68), (-.3, .86), (.3, .8), (0, 1.))):
            _tongue(c, d * size, size * .25, L * f, size * .5, ph + i * 1.9, 0, q[0], 1, edge, max(1., size * .05))
        for col, f, g in ((q[1], .78, .42), (q[2], .5, .32)):
            for i, (d, e) in enumerate(((-.5, .62), (.5, .68), (0, 1.))):
                _tongue(c, d * size * .8, size * .2, L * e * f, size * g, ph + i * 1.9, 0, col)
        for i in range(12):
            u = (i * .618 + t / .8) % 1
            dot(c, sin(i * 5 + u * 5) * size * (.5 + .3 * u), -L * (.3 + .95 * u), size * .11 * (1 - u), q[2 + i % 2])
    for f, col in ((1, q[1]), (.8, q[2]), (.52, q[3])):
        dot(c, x + cos(rot) * size * .1 * (1 - f), y + sin(rot) * size * .1 * (1 - f), size * f, col, 1, 1,
            edge if f == 1 else None, max(1., size * .05))


@fx("shot", 1.7, "ball radius", "hand", "fire fireball throw shoot projectile hit burst attack")
def fireball_throw(c, x, y, t, size=40, to=(600, 0), arc=0., cols="red", night=0, seed=0):
    """Whole throw: charges .5 s in the hand (x, y), flies .5 s to `to` = (X, Y) absolute, bursts there. arc = extra height px."""
    if t < .5:
        k = back(t / .4)
        fireball(c, x, y - size * .3, t, size * k, speed=0, cols=cols, night=night)
        for i in range(8):
            a, u = i * tau / 8 + t * 3, (t * 2.5 + i * .37) % 1
            star4(c, x + cos(a) * size * 3 * (1 - u), y + sin(a) * size * 3 * (1 - u), size * .22 * u, GOLD)
    elif t < 1.:
        u = (t - .5) / .5
        X, Y = to
        dx, dy = X - x, Y - y
        px, py = x + dx * u, y - size * .3 * (1 - u) + dy * u - arc * 4 * u * (1 - u)
        fireball(c, px, py, t, size, math.atan2(dy - arc * 4 * (1 - 2 * u), dx), min(1, u * 5), cols=cols, night=night)
    else:
        burst(c, *to, t - 1., size * 2.6, cols=cols, night=night)


@fx("shot", .7, "burst radius", "centre", "fire burst hit flash pop magic impact")
def burst(c, x, y, t, size=100, cols="red", night=0, seed=0):
    """Small round fire/magic burst in the air (a hit, a spell). For a big one on the ground use explosion."""
    q = FIRE_COLS[cols] if isinstance(cols, str) else cols
    u = t / .7
    glow(c, x, y, size * 1.9, q[1], (.5 + .3 * night) * (1 - u) * min(1, u * 12))
    n = 14
    for col, f, d in ((q[0], 1, 0), (q[1], .82, .04), (q[2], .6, .08), (q[3], .36, .1)):
        k = out3(u * 2.4) * f
        hole = ease((u - .2 - d * .4) / .62)
        if hole >= 1:
            continue
        pts = [(x + cos(a) * size * k * r, y + sin(a) * size * k * r) for i in range(n * 2)
               for a, r in ((i * pi / n + .2, (1 if i % 2 == 0 else .68) * (.86 + .14 * sin(i * 5 + seed))),)]
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        smooth(c, pts)
        if hole > 0:
            smooth(c, [(x + (px - x) * hole, y + (py - y) * hole) for px, py in pts], new=False)
        fill(c, col, 1 - ease((u - .55) / .45))
        c.set_fill_rule(cairo.FILL_RULE_WINDING)
    rng = Random(8 + seed)
    for i in range(16):
        a, v = rng.uniform(0, tau), rng.uniform(.8, 1.6)
        r = size * v * out3(u)
        dot(c, x + cos(a) * r, y + sin(a) * r + size * .4 * u * u, size * .06 * (1 - u) * v, q[2 + i % 2])


# ================================================================================= SMOKE, STEAM, DUST, SPARKS, EXPLOSION
@fx("shot", 1.1, "puff width", "ground", "smoke puff poof cloud vanish appear cartoon outlined")
def smoke_puff(c, x, y, t, size=200, col="f1ece4", night=0, seed=0):
    """Outlined cartoon poof sitting on the ground: swells in .2 s, breaks into small balls that rise and shrink away."""
    u = t / 1.1
    rng = Random(3 + seed)
    col = nt(col, night)
    balls = []
    for i in range(15):
        a = pi * (i + .5) / 15 + rng.uniform(-.1, .1)
        lay = i % 3
        d = (.3, .19, .08)[lay] * rng.uniform(.9, 1.1)
        g = out3(u * 4)
        spread = 1 + .75 * ease(u)
        r = size * (.15, .19, .2)[lay] * rng.uniform(.8, 1.1) * g * (1 - ease((u - .25 - .2 * rng.random()) / .55))
        px = x + cos(a) * size * d * 1.35 * spread * g
        py = y - r * .75 - sin(a) * size * d * 1.2 * spread * g - size * .28 * u * u
        balls.append((px, py, r))
    puffs(c, balls, col, 1, max(1.5, size * .012))


@fx("loop", 4., "column height", "ground", "smoke column chimney fire grey dark rising")
def smoke_column(c, x, y, t, size=400, width=.18, dark=0., drift=.25, k=1., night=0, seed=0):
    """Rising smoke from (x, y). dark 0 light grey .. 1 black oil smoke. drift = how far the top leans (of the height)."""
    col = nt(mix("d6d0cc", "3a343c", dark), night)
    n = 22
    items = []
    for i in range(n):
        u = (i / n + t / 4.) % 1
        r = size * width * (.28 + .8 * u) * (1 + .15 * sin(i * 5)) * min(1, u * 7)
        px = x + size * drift * u * u + size * .03 * sin(u * 9 + i * 2.4) * u + sin(i * 7.7 + seed) * r * .5
        items.append((u, px, y - size * (.03 + .97 * u) * (.4 + .6 * k), r * k))
    for u, px, py, r in sorted(items, reverse=True):
        a = min(1, (1 - u) * 2.2)
        e = 1 + .5 * u
        balls = [(px + cos(j * 2.1 + u * 3) * r * .5, py + sin(j * 2.1 + u * 3) * r * .42, r * (.72 - .12 * j)) for j in range(3)]
        puffs(c, balls, mix(col, lt(col, .4), u * .6), a, max(1., size * .004) * e, edge=dk(col, .25),
              light=lt(mix(col, lt(col, .4), u * .6), .1), shade=dk(col, .1))


@fx("loop", 2., "steam height", "ground", "steam hot tea coffee food soup kettle breath vapour")
def steam(c, x, y, t, size=100, width=.5, k=1., night=0, seed=0):
    """Soft white wisps over a cup, a plate or a kettle. No outline, never hides a face."""
    for i in range(3):
        u = (t / 2. + i / 3) % 1
        dx = (i - 1) * size * width * .33
        pts = [(x + dx + size * .075 * sin(p * 6.5 - tau * t / 2. + i * 2) * (.3 + p), y - size * (p * .75 + .25 * u)) for p in
               [j / 16 for j in range(17)]]
        a = bell(u) * k * (.75 - .2 * night)
        taper(c, pts, size * .15, "ffffff", a * .4)
        taper(c, pts, size * .07, "ffffff", a)


@fx("shot", .9, "half width of the burst", "ground", "dust landing jump stomp ground kick fall")
def dust(c, x, y, t, size=150, d=0, col="d9c7a8", night=0, seed=0):
    """Dust kicked up by a landing or a stomp: balls roll out along the floor to both sides (d = 0) or only to d = ±1."""
    u = t / .9
    rng = Random(12 + seed)
    col = nt(col, night)
    for side in ((-1, 1) if d == 0 else (d,)):
        balls = []
        for i in range(7):
            v = (.35 + .65 * i / 6) * rng.uniform(.9, 1.1)
            r = size * .17 * (1.25 - .6 * i / 6) * min(1, u * 9) * (1 - ease((u - .2) / .8)) * rng.uniform(.8, 1.15)
            balls.append((x + side * size * (.08 + v * out3(u * 1.3)), y - r * .8 - size * .16 * u * rng.random(), r))
        puffs(c, balls, col, 1, max(1.2, size * .012))
    for i in range(9):
        s = (rng.choice((-1, 1)) if d == 0 else d) * rng.uniform(.2, 1.)
        h = rng.uniform(.25, .6)
        dot(c, x + s * size * u * 1.2, y - size * h * 4 * u * (1 - u), size * .02 * (1 - u ** 3), dk(col, .3))


@fx("loop", .8, "runner height", "foot", "dust run trail speed feet behind runner car wheel")
def dust_trail(c, x, y, t, size=430, d=1, k=1., col="d9c7a8", night=0, seed=0):
    """Puffs left behind a runner or a wheel moving in direction d (±1). (x, y) = the rear foot on the floor.
    The puffs drift back from the foot: use it in shots where the camera follows the runner."""
    col = nt(col, night)
    for i in range(6):
        u = (i / 6 + t / .8) % 1
        r = size * .075 * bell(u ** .6) * (1 + .2 * sin(i * 4)) * k
        px = x - d * size * (.03 + .75 * u)
        puffs(c, [(px, y - r * .8, r), (px - d * r * .9, y - r * .6, r * .7), (px + d * r * .6, y - r * .55, r * .6)], col,
              1 - ease((u - .6) / .4), max(1.2, size * .004))


@fx("shot", .7, "spray radius", "centre", "sparks metal grind hit electric weld friction")
def sparks(c, x, y, t, size=150, ang=-pi / 2, spread=pi, n=26, floor=None, night=0, seed=0):
    """Hot metal sparks thrown from a point in direction ang +- spread/2. floor = y where they bounce."""
    rng = Random(4 + seed)
    glow(c, x, y, size * .6, "ffb63a", (.6 + .3 * night) * (1 - seg(t, 0, .22)) * min(1, t * 40))
    for i in range(n):
        a, v, life = ang + rng.uniform(-.5, .5) * spread, rng.uniform(.6, 1.5), rng.uniform(.35, .7)
        if t >= life:
            continue

        def pos(s):
            s = max(0, s)
            px, py = x + cos(a) * v * size * 3.6 * s * (1 - .5 * s), y + sin(a) * v * size * 3.6 * s * (1 - .5 * s) + size * 2.6 * s * s
            if floor is not None and py > floor:
                py = floor - (py - floor) * .4
            return px, py
        w = max(1., size * .022) * (1 - (t / life) ** 2)
        tail = [pos(t - .07 * j / 5) for j in range(5, -1, -1)]
        if night < .5:
            taper(c, tail, w * 2.6, "e0701a", 1, head=1)
        taper(c, tail, w * 1.6, ("ffd35a", "fff6cf")[i % 2], 1, head=1)
    star4(c, x, y, size * .5 * (1 - seg(t, 0, .16)) * min(1, t * 30), "fffbe6", 1, .16, .3)


@fx("shot", 1.3, "throw radius", "ground", "debris rubble rocks pieces break wall floor bounce")
def debris(c, x, y, t, size=250, col="9a8f8a", n=16, kind="rock", night=0, seed=0):
    """Pieces fly from (x, y) on the floor, bounce once ON the floor line y, lie still and shrink away. kind rock, wood, glass."""
    rng = Random(21 + seed)
    for i in range(n):
        base = nt(rng.choice((col, lt(col, .2), dk(col, .18))), night)
        vx, vy, s = rng.uniform(-1, 1), rng.uniform(.6, 1.3), size * rng.uniform(.035, .085)
        T = .38 + .3 * vy                                    # first flight time
        h = size * .95 * vy
        if t < T:
            u = t / T
            py, px = 4 * h * u * (1 - u), vx * size * u * .8
        elif t < T * 1.4:
            u = (t - T) / (T * .4)
            py, px = 4 * h * .12 * u * (1 - u), vx * size * (.8 + .16 * u)
        else:
            py, px = 0, vx * size * .96
        k = min(1, t * 14) * (1 - ease((t - 1.05) / .25))
        rot = rng.uniform(4, 11) * vx * min(t, T * 1.4) + rng.uniform(0, 6)
        if py < size * .1:
            dot(c, x + px, y, s * 1.1 * k, "2a1f2c", .22, .25)
        with at(c, x + px, y - py - s * .55 * k, k, rot):
            if kind == "wood":
                path(c, [(-s * 1.7, -s * .3), (s * 1.3, -s * .35), (s * 1.8, 0), (s * 1.2, s * .3), (-s * 1.6, s * .3), (-s * 1.2, 0)])
            elif kind == "glass":
                path(c, [(-s, s * .6), (s * .2, -s * 1.1), (s * .9, s * .5)])
            else:
                path(c, [(cos(a) * s * r, sin(a) * s * r) for a, r in zip((0, 1.1, 2.2, 3.3, 4.4, 5.4), [rng.uniform(.75, 1.15) for _ in range(6)])])
            fill(c, base, .75 if kind == "glass" else 1, dk(base, .4), max(1., size * .006))


@fx("shot", 1.8, "fire ball radius", "ground", "explosion blast boom bomb blow fire smoke big")
def explosion(c, x, y, t, size=260, col="5b5058", night=0, seed=0, ring=True, bits=True):
    """Ground explosion: white flash, fire ball with outlined balls, turns into dark smoke that lifts and thins out, shock ring on
    the floor, rubble. Hit = t 0; the biggest fire is at .15 s."""
    q = FIRE_DAY
    rng = Random(6 + seed)
    if ring:
        u = out3(t / .55)
        if t < .55:
            I.ell(c, x, y, size * 2.1 * u, size * .42 * u)
            ink(c, nt("fff2d8", night * .3), .8 * (1 - t / .55))
            c.set_line_width(size * .12 * (1 - t / .55) + 1)
            c.stroke()
    glow(c, x, y - size * .5, size * 2.6, "ff8a2a", (.5 + .35 * night) * min(1, t * 25) * (1 - seg(t, .12, .75)))
    shape = []
    for n, d in ((9, .95), (7, .58), (4, .25)):
        for i in range(n):
            a = pi * (i + .5 + rng.uniform(-.3, .3)) / n
            e = d * rng.uniform(.88, 1.12)
            shape.append((cos(a) * e, sin(a) * e, rng.uniform(.24, .4), rng.random()))
    g = max(0., back(t / .16, 1.1)) if t < .16 else 1 + .28 * out3((t - .16) / 1.6)
    lift = size * .75 * ease((t - .2) / 1.6)
    fire_k = 1 - seg(t, .22, .62)
    # smoke body
    sm = nt(col, night)
    balls = [(x + px * size * g, y - (py * size * g + r * size * .25) - lift * (.4 + .6 * py), r * size * min(g, 1.15) *
              (1 - ease((t - .75 - .5 * z) / .55))) for px, py, r, z in shape]
    puffs(c, balls, mix("e2511c", sm, seg(t, .16, .5)), 1, max(2., size * .014), edge=dk(sm, .45), light=mix("ffb13a", lt(sm, .28), seg(t, .16, .55)))
    if fire_k > 0:
        for f, cc in ((.8, q[1]), (.62, q[2]), (.4, q[3])):
            s = f * (.35 + .65 * fire_k) * min(1, fire_k * 3)
            for px, py, r, z in shape:
                dot(c, x + px * size * g * .78, y - (py * .8 + .12) * size * g - lift * .3, r * size * s * min(g, 1), cc)
    if t < .09:
        dot(c, x, y - size * .45, size * 1.05 * min(1, t * 30), "fffdf0", 1 - t / .11, .95)
        star4(c, x, y - size * .45, size * 1.9 * min(1, t * 30), "fffdf0", 1 - t / .11, .3, .2, 8)
    if bits:
        debris(c, x, y, t - .06, size * 1.7, nt(col, 0), 13, night=night, seed=seed + 1)


# ============================================================================================== WATER, ICE, LIGHTNING, WIND
WATER = ("2f87c8", "49b6dc", "8fe3ee", "f2ffff")            # deep, body, light, foam


def _wet(night):
    return [mix(v, n, k * night) for v, n, k in zip(WATER, ('0a2466', '0f3f8c', '2a6fb8', '8fc4f0'), (.62, .6, .55, .5))]


@fx("shot", 1.1, "splash height", "ground", "water splash jump pool puddle drop dive wet")
def splash(c, x, y, t, size=250, width=.9, night=0, seed=0):
    """Something falls into water at (x, y) on the surface: crown of water, drops on true arcs, rings on the surface."""
    q = _wet(night)
    u = t / 1.1
    w = size * width / 2
    for j in range(3):
        v = seg(t, .08 + .16 * j, .75 + .16 * j)
        if 0 < v < 1:
            I.ell(c, x, y, w * (.5 + 1.7 * out3(v)), w * (.5 + 1.7 * out3(v)) * .2)
            ink(c, q[3], .8 * (1 - v))
            c.set_line_width(size * .022 * (1 - v) + .5)
            c.stroke()
    rng = Random(2 + seed)
    k = bell(min(1, t / .72)) ** .8 if t < .72 else 0
    if k > 0:
        n = 9
        for lay, (h, ww, dy) in enumerate(((.8, 1., -.05), (.5, .84, .03))):
            tips = [rng.uniform(.65, 1.1) for _ in range(n)]
            g0 = min(1, t * 16)
            pts = [(x - w * ww * .62 * g0, y + size * dy)]
            for i in range(n):
                d = i / (n - 1) * 2 - 1
                fl = min(1, t * 16) * (1 + .55 * min(1, t / .5))
                pts.append((x + w * ww * d * .72 * fl, y - size * h * k * tips[i] * (1 - .35 * d * d)))
                if i < n - 1:
                    e = (i + .5) / (n - 1) * 2 - 1
                    pts.append((x + w * ww * e * .68 * fl, y - size * h * k * .42 * (1 - .3 * e * e)))
            pts.append((x + w * ww * .62 * g0, y + size * dy))
            pts.append((x, y + size * (dy + .055 * g0)))
            smooth(c, pts)
            g = cairo.LinearGradient(0, y - size * h * k, 0, y)
            g.add_color_stop_rgba(0, *q[3], .95); g.add_color_stop_rgba(.45, *q[2], .95); g.add_color_stop_rgba(1, *q[1], .95)
            c.set_source(g)
            c.fill_preserve()
            ink(c, dk(q[0], .1), .9)
            c.set_line_width(max(1.2, size * .009))
            c.stroke()
    for i in range(24):
        vx, vy, T = rng.uniform(-1, 1), rng.uniform(.55, 1.15), rng.uniform(.6, 1.)
        v = t / (T * 1.05)
        if v >= 1:
            continue
        r = size * rng.uniform(.012, .034) * min(1, t * 12) * (1 - .5 * v)
        px, py = x + vx * w * (.35 + 1.5 * v), y - size * vy * 4 * v * (1 - v)
        dot(c, px, py, r, q[2], 1, 1.25, dk(q[0], .05), max(1., size * .006))
        dot(c, px - r * .25, py - r * .35, r * .35, q[3])


@fx("loop", 2., "ring radius", "ground", "water ripple rings puddle pond calm drop")
def ripples(c, x, y, t, size=150, pitch=.22, night=0, seed=0):
    """Endless rings on calm water round a floating or standing thing."""
    q = _wet(night)
    for j in range(3):
        u = (t / 2. + j / 3) % 1
        I.ell(c, x, y, size * (.15 + .85 * u), size * (.15 + .85 * u) * pitch)
        ink(c, q[3], .85 * bell(u) ** .7)
        c.set_line_width(max(1., size * .03 * (1 - u) + .8))
        c.stroke()


def _surface(xx, t, L, amp, seed=0, wl=420.):
    w1 = tau / L
    return amp * (.62 * sin(xx / wl * tau - w1 * t + seed) + .28 * sin(xx / wl * tau * 2.3 - 2 * w1 * t + 1) + .1 * sin(xx / wl * tau * 5 + 3 * w1 * t))


@fx("loop", 3., "water depth", "ground", "water flood river level rising edge street basement sea")
def flood(c, x, y, t, size=160, width=800, ends="both", amp=None, clear=.8, front=True, night=0, seed=0):
    """Standing or rising water. x = left end, y = BOTTOM of the water (floor line), size = depth: animate size to raise it.
    ends: "left" / "right" / "both" run out in a thin foamy tongue; "none" only when both ends are outside the picture or
    at a wall (or in front of a set front). width at least 5 x size, otherwise it reads as a hill. clear = opacity (people inside stay visible: draw them first, then the flood)."""
    q = _wet(night)
    amp = size * .07 + 3 if amp is None else amp
    n = max(24, int(width / 14))
    te = min(width * .28, size * .8 + 40)                    # short round ends and a level surface: never a blue hill

    def top(px):
        k = 1.
        if ends in ("both", "left"):
            k *= out3((px - x) / te) ** .55 if px < x + te else 1
        if ends in ("both", "right"):
            k *= out3((x + width - px) / te) ** .55 if px > x + width - te else 1
        return y - size * k + _surface(px, t, 3., amp, seed) * k
    edge = [(x + width * i / n, top(x + width * i / n)) for i in range(n + 1)]
    bulge = [(x + width * (1 - i / 20), y + min(size * .12, 26) * bell(i / 20) ** .5) for i in range(21)]   # floor contact, nearer to us
    path(c, edge + (bulge if ends == "both" else [(x + width, y), (x, y)]))
    g = cairo.LinearGradient(0, y - size - amp, 0, y)
    g.add_color_stop_rgba(0, *q[2], clear); g.add_color_stop_rgba(.25, *q[1], clear); g.add_color_stop_rgba(1, *q[0], min(1, clear + .1))
    c.set_source(g)
    c.fill()
    rng = Random(40 + seed)
    for i in range(int(width / 45)):                          # light streaks that drift inside
        u = (rng.random() + t / 3. * rng.choice((1, 1, 2))) % 1
        px, d = x + width * u, rng.uniform(.2, .9)
        L = rng.uniform(30, 90) * min(1, size / 80)
        yy = top(px) + (y - top(px)) * d
        a = min(1, 6 * u, 6 * (1 - u)) * min(1, max(0., (y - top(px)) / (size * .6)) ** 2, max(0., (y - top(min(px + L, x + width))) / (size * .6)) ** 2)
        taper(c, [(px + L * j / 6, yy + 3 * sin(j + tau * t / 3. + i)) for j in range(7)], 5, q[2], .6 * a)
    if front:
        taper(c, [(a, b + 1) for a, b in edge], max(4., size * .06), q[3], .95, .3, .3)
        for i, (px, py) in enumerate(edge):
            s = .5 + .5 * sin(i * 1.7 + 2 * tau * t / 3.)
            e = min(1, max(0., (y - py) / size)) if size else 0
            dot(c, px, py + 2, max(3., size * .045) * (.35 + .65 * s) * (1.4 - .6 * e), q[3], .95, .7)


@fx("loop", 2., "wave height", "ground", "water wave tsunami surf tidal wall sea storm giant")
def wave(c, x, y, t, size=400, d=1, length=2.6, night=0, seed=0):
    """Big breaking wave that travels in direction d (move x yourself). (x, y) = the foot of its front on the ground line,
    size = height, the back slopes down over length*size to nothing."""
    q = _wet(night)
    w1 = tau / 2.
    with at(c, x, y, size, 0, size * d):
        b = .02 * sin(w1 * t)
        back_ = [(-length * (1 - i / 14), -(.02 + .93 * ease(i / 14) ** 1.25) + .018 * sin(i * 1.3 - w1 * t) * min(1, i / 3)) for i in range(15)]
        curl = [(.16, -1.0 + b), (.32, -.93 + b), (.43, -.8 + b), (.45, -.66 + b)]
        inner = [(.36, -.7 + b), (.25, -.75), (.12, -.68), (.03, -.5), (.02, -.3), (.1, -.12), (.24, -.03), (.36, 0)]
        body = back_ + curl + inner
        smooth(c, [(-length, 0)] + body, closed=False)
        c.close_path()
        g = cairo.LinearGradient(0, -1, 0, 0)
        g.add_color_stop_rgb(0, *q[2]); g.add_color_stop_rgb(.3, *q[1]); g.add_color_stop_rgb(1, *q[0])
        c.set_source(g)
        c.fill_preserve()
        c.save()
        c.clip_preserve()
        c.new_path()
        smooth(c, body, closed=False)                          # no outline along the ground: the foot ends in foam
        ink(c, dk(q[0], .3))
        c.set_line_width(.024)
        c.stroke()
        smooth(c, [(.45, -.66), (.36, -.7), (.25, -.75), (.12, -.68), (.03, -.5), (.02, -.3), (.1, -.12), (.24, -.03), (.36, 0), (.1, .05),
                   (-.09, -.12), (-.14, -.34), (-.09, -.6), (.06, -.82), (.26, -.87), (.4, -.78)])
        fill(c, dk(q[0], .12), .5)
        for i in range(13):                                    # water climbs the back and falls in the curl
            u = (i / 13 + t / 2.) % 1
            off = (i * .37) % 1
            pts = []
            for j in range(9):
                v = clamp(u + j * .022)
                k = v * 14
                m = min(13, int(k))
                px = back_[m][0] + (back_[m + 1][0] - back_[m][0]) * (k - m)
                py = back_[m][1] + (back_[m + 1][1] - back_[m][1]) * (k - m)
                pts.append((px, py * (.93 - .7 * off)))
            taper(c, pts, .028, q[2] if i % 2 else q[3], .75 * min(1, 5 * u, 5 * (1 - u)))
        for i in range(6):
            u = (i / 6 + t / 2.) % 1
            r = .3 + .04 * i
            pts = [(.32 + r * cos(a) * .95, -.42 + r * sin(a) * 1.05) for a in [pi * (.75 + .5 * (u + j * .03)) for j in range(8)]]
            taper(c, pts, .02, q[2], .8 * bell(u))
        c.restore()
        rng = Random(3 + seed)
        for i, (px, py) in enumerate(back_[9:] + curl + curl[-1:]):   # foam cap
            for j in range(3):
                r = .045 + .02 * sin(i * 2.1 + j * 2 + 2 * w1 * t)
                r *= min(1, .35 + i * .12)
                dot(c, px + rng.uniform(-.05, .05), py + rng.uniform(-.02, .04), r, q[3], 1, .85)
        nf = int(length * 14)
        for i in range(nf):                                    # low foam where the back meets the ground
            u = i / nf
            dot(c, -length * (1 - u) + .012 * sin(i * 3.1 + w1 * t), .004 * sin(i * 1.9), (.016 + .022 * u) * (.75 + .25 * sin(i * 2.3 + 2 * w1 * t)), q[3], .95, .6)
        for i in range(11):                                    # foam at the foot
            r = .055 + .025 * sin(i * 2.6 + 2 * w1 * t)
            dot(c, .08 + i * .034, -.02 - .02 * sin(i * 1.7), r * min(1, (12 - i) / 5), q[3], 1, .7)
        for i in range(26):                                    # spray thrown ahead of the lip
            u = (rng.random() + t / 2. * 2) % 1
            vx, vy = rng.uniform(.1, .75), rng.uniform(.1, .45)
            dot(c, .2 + vx * u, -.95 - vy * 4 * u * (1 - u) * .6 + .5 * u * u, .016 * (1 - u) * rng.uniform(.6, 1.4), q[3])


@fx("loop", 1.2, "stream length to the hit point is given by `to`; size = stream thickness", "hand", "water hose stream jet pump firefighter pistol")
def water_jet(c, x, y, t, size=30, to=(500, 0), arc=.15, night=0, seed=0):
    """Water stream from a nozzle at (x, y) to `to` = (X, Y) absolute, with a splash of drops where it lands."""
    q = _wet(night)
    X, Y = to
    D = math.hypot(X - x, Y - y)
    if D < 1:
        return
    pts = []
    for i in range(41):
        p = i / 40
        pts.append((x + (X - x) * p, y + (Y - y) * p - arc * D * 4 * p * (1 - p) + size * .12 * p * sin(14 * p - 2 * tau * t / 1.2)))
    for w, col in ((1.35, dk(q[0], .1)), (1.15, q[1]), (.7, q[2]), (.28, q[3])):
        path(c, _ribbon(pts, size * w * .55, size * w))
        fill(c, col)
    rng = Random(4 + seed)
    for i in range(22):
        u = (rng.random() + t / 1.2 * rng.choice((1, 2))) % 1
        a, v = rng.uniform(-2.8, -.35), rng.uniform(.8, 2.8) * size
        r = size * rng.uniform(.12, .28) * (1 - u) * min(1, u * 8)
        dot(c, X + cos(a) * v * u * 1.5, Y + sin(a) * v * u * 1.8 + size * 3 * u * u, r, q[2], 1, 1.1, dk(q[0], .05), max(1., size * .04))
    for i in range(7):
        r = size * (.55 + .15 * sin(i * 2 + 2 * tau * t / 1.2))
        dot(c, X + (i - 3) * size * .36, Y + size * .1 * abs(i - 3), r * (1 - .17 * abs(i - 3)), q[3], .95)


def _ribbon(pts, w0, w1):
    left, right = [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        k = (w0 + (w1 - w0) * i / (n - 1)) / 2
        left.append((x - (b[1] - a[1]) / d * k, y + (b[0] - a[0]) / d * k))
        right.append((x + (b[1] - a[1]) / d * k, y - (b[0] - a[0]) / d * k))
    return left + right[::-1]


@fx("loop", 1., "region height", "frame", "water rain storm weather wet drops")
def rain(c, x, y, t, size=1080, width=1920, k=1., wind=-.18, ground=.72, night=0, seed=0):
    """Rain over a picture region: (x, y) top-left, size = height, width. k = strength .3 drizzle .. 2 storm. Rings and hops on the
    ground start at ground*size. Drops are drawn whole and fade in at the border of the region."""
    rng = Random(31 + seed)
    s = size / 1080
    for i in range(int(330 * k * width / 1920)):
        z = rng.uniform(.45, 1.3)
        n = 1 if z < .7 else 2
        u = (rng.random() + t * n) % 1
        end = size * (ground + (1 - ground) * rng.random())
        L = 95 * z * s
        py = y + u * (end - L)
        px = x + rng.uniform(-.02, 1.2) * width + wind * (u - .5) * size
        a = (.45 + .35 * z) * min(1, u * 12) * min(1, max(0., min(px - x, x + width - px) / (30 * s)))
        taper(c, [(px, py), (px + wind * L, py + L)], 3.4 * z * s, "e9f8ff" if night else "ffffff", a, head=1)
        if not night:
            taper(c, [(px + 1.6 * s, py), (px + 1.6 * s + wind * L, py + L)], 1.6 * z * s, "5f93b8", a * .7, head=1)
    for i in range(int(60 * k * width / 1920)):
        u = (rng.random() + t * 2) % 1
        gx, g = x + rng.uniform(.02, .98) * width, rng.random()
        gy = y + size * (ground + (1 - ground) * g * .97)
        r = (9 + 20 * g) * s
        I.ell(c, gx, gy, r * (.3 + u), r * .28 * (.3 + u))
        ink(c, "ffffff", .7 * (1 - u))
        c.set_line_width(1.6 * s)
        c.stroke()
        for d in (-1, 1):
            dot(c, gx + d * r * .7 * u, gy - r * 2.2 * u * (1 - u) * 1.4, 2.4 * s * (1 - u), "ffffff", .9)


@fx("loop", 4., "region height", "frame", "snow winter cold weather flakes")
def snow(c, x, y, t, size=1080, width=1920, k=1., wind=.06, night=0, seed=0):
    """Slow snow over a picture region, (x, y) = top-left."""
    rng = Random(61 + seed)
    s = size / 1080
    for i in range(int(170 * k * width / 1920)):
        z = rng.uniform(.4, 1.3)
        n = 1 if z < .95 else 2
        u = (rng.random() + t / 4. * n) % 1
        px = x + rng.uniform(.01, .99) * width + wind * (u - .5) * size + 22 * s * sin(tau * (u * 2 + rng.random()))
        r = 6.5 * z * s
        a = min(1, u * 14, (1 - u) * 14) * min(1, max(0., min(px - x, x + width - px) / (30 * s)))
        if not night:
            dot(c, px, y + u * size, r * 1.25, "8fb4d0", .45 * a)
        dot(c, px, y + u * size, r, "ffffff", .95 * a)


@fx("hold", 1.4, "height of the tallest crystal", "ground", "ice freeze crystal frost cold grow spikes winter magic")
def ice(c, x, y, t, size=260, width=700, d=0, melt=0., night=0, seed=0):
    """Ice spikes shoot out of the floor from x outwards (d = 0 both ways, ±1 one way) in 1.4 s, then stay and glint.
    melt 0..1 sinks them back into a puddle."""
    if melt >= 1:
        return
    rng = Random(15 + seed)
    q = [mix(v, n, .55 * night) for v, n in (("3f9fc4", "0f3f9c"), ("7fd4ea", "2a68c0"), ("c4f3fb", "5fa8e8"), ("ffffff", "cfe8ff"))]
    half = width / 2 if d == 0 else width
    k0 = ease(t / 1.2)
    cx = x + d * half * k0 / 2
    rx = half * k0 * (1 if d == 0 else .5)
    I.ell(c, cx, y, rx * 1.05 + 1, size * .09 * k0 * (1 + .3 * melt))
    fill(c, q[2], .85 * k0 * (1 - melt * .6), q[1], 2)
    items = []
    for i in range(int(width / (size * .085))):
        p = rng.random() ** .85
        side = d or rng.choice((-1, 1))
        row = rng.choice((-1, 0, 1))
        items.append((row, x + side * half * p * .94, p, rng.uniform(.6, 1.) * (1 - .72 * p) , rng.uniform(-.28, .28) + side * .22 * p, rng.random()))
    for i, (row, px, p, h, lean, z) in enumerate(sorted(items)):
        g = back(clamp((t - p * .85) / .32), 1.2)
        if t <= p * .85:
            continue
        hh = size * h * g * (1 - ease(melt * 1.15 - .15 * z))
        if hh < 1:
            continue
        w = size * .085 * (.7 + .5 * h) * min(1, g) * (1 + .3 * melt)
        yy = y + row * size * .035
        tip = (px + lean * hh, yy - hh)
        sh = (px + lean * hh * .7 - w * .9, yy - hh * .7)
        sr = (px + lean * hh * .62 + w * .95, yy - hh * .62)
        mid = (px + lean * hh * .55 + w * .1, yy - hh * .55)
        bl, br = (px - w, yy), (px + w, yy)
        path(c, [bl, sh, tip, sr, br])
        fill(c, q[1], 1, dk(q[0], .1), max(1.4, size * .009))
        path(c, [bl, sh, tip, mid, (px, yy)])
        fill(c, q[2])
        path(c, [(px + w * .05, yy), mid, tip, sr, br])
        fill(c, q[1])
        path(c, [(px + w * .45, yy), (px + lean * hh * .5 + w * .55, yy - hh * .5), sr, br])
        fill(c, q[0], .55)
        stroke(c, [(bl[0] + w * .45, yy - hh * .08), (sh[0] + w * .4, sh[1] + hh * .06)], q[3], max(1.2, size * .012), .9)
        if i % 4 == 0 and t > 1.2 and melt < .3:
            tw = max(0., sin(tau * t / 2 + i)) ** 6
            star4(c, tip[0], tip[1] + hh * .12, size * .09 * tw, "ffffff")
    for i in range(14):                                       # frost dust while it grows
        u = t / 1.2 - rng.random() * .4
        if 0 < u < 1:
            side = d or rng.choice((-1, 1))
            dot(c, x + side * half * u * rng.uniform(.6, 1.05), y - size * rng.uniform(.1, .7) * bell(u), size * .016 * (1 - u), "ffffff", .9)


def _bolt(x0, y0, x1, y1, rng, rough=.16, n=5):
    pts = [(x0, y0), (x1, y1)]
    D = math.hypot(x1 - x0, y1 - y0) * rough
    for _ in range(n):
        new = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
            o = rng.uniform(-.5, .5) * D
            m = rng.uniform(.4, .6)
            new += [(a[0] + (b[0] - a[0]) * m - (b[1] - a[1]) / L * o, a[1] + (b[1] - a[1]) * m + (b[0] - a[0]) / L * o), b]
        pts = new
        D *= .52
    return pts


def flash_k(t):
    """strength 0..1 of the whole-picture flash of `lightning` (two beats)"""
    return max(0., 1 - abs(t - .05) * 14, .6 - abs(t - .22) * 7) * min(1, t * 40) if t >= 0 else 0.


@fx("shot", .6, "bolt height", "ground", "lightning thunder strike bolt storm electric sky power")
def lightning(c, x, y, t, size=900, flash=None, col="9fc4ff", night=0, seed=0):
    """Bolt from the sky to (x, y), two flickers, light pool and sparks on the ground. flash=(w, h) also flashes a w x h picture
    at the origin (call it last)."""
    k = flash_k(t)
    rng = Random(int(17 + seed + (t > .14) * 7))
    if flash:
        ink(c, "f2f6ff", .55 * k)
        c.rectangle(0, 0, *flash)
        c.fill()
    grow = min(1, t / .05)
    pts = _bolt(x + size * rng.uniform(-.25, .25), y - size, x, y, rng)
    pts = pts[:max(2, int(len(pts) * grow))]
    br = [_bolt(*pts[i], pts[i][0] + s * size * rng.uniform(.12, .3), min(y, pts[i][1] + size * rng.uniform(.12, .3)), rng, .2, 4)
          for i, s in ((int(len(pts) * f), s) for f, s in ((.22, 1), (.42, -1), (.63, 1)))]
    if k > 0:
        glow(c, x, y, size * .4, col, .8 * k, .2)
        edge = "6a4fd0" if night < .5 else col
        for w, cc, a in ((.05, col, .25 + .15 * night), (.026, edge, .85), (.012, "ffffff", 1)):
            for b in br:
                path(c, _ribbon(b, size * w * .5, size * w * .06)); fill(c, cc, a * k)
            path(c, _ribbon(pts, size * w * 1., size * w * .45)); fill(c, cc, a * min(1, k * 1.6))
    if t > .04:
        sparks(c, x, y - 2, t - .04, size * .09, n=16, floor=y, night=night, seed=seed)


@fx("loop", .8, "radius of the charged area", "centre", "electric electricity arcs shock charge power robot battery magic")
def electric(c, x, y, t, size=120, h=1., n=5, col="8fd0ff", night=0, seed=0):
    """Small arcs crawling round a charged body or object (ellipse size x size*h). Redraws 15 times a second."""
    step = int(t * 15 + 1e-6) % 12
    glow(c, x, y, size * 1.3, col, .22 + .2 * night, h)
    for i in range(n):
        rng = Random(100 * seed + 13 * i + step)
        if rng.random() < .25:
            continue
        a = rng.uniform(0, tau)
        b = a + rng.uniform(.5, 1.1)
        p0, p1 = [(x + size * rng.uniform(.8, 1.) * cos(v), y + size * h * rng.uniform(.8, 1.) * sin(v)) for v in (a, b)]
        pts = _bolt(*p0, *p1, rng, .5, 4)
        if night < .5:
            taper(c, pts, size * .09, "4a5fd8", .9)
        taper(c, pts, size * .055, col, 1)
        taper(c, pts, size * .028, "ffffff")


@fx("loop", 2., "height of the wind field", "centre", "wind gust breeze storm air blow streams curls")
def wind(c, x, y, t, size=300, width=900, d=1, n=6, k=1., night=0, seed=0):
    """Wind lines blowing in direction d with the anime curl at the end, centred on (x, y). k = strength / opacity."""
    rng = Random(18 + seed)
    for i in range(n):
        u0, row, L, z = i / n + rng.uniform(-.06, .06), (i * .618) % 1, rng.uniform(.4, .62), rng.uniform(.7, 1.2)
        u = (u0 + t / 2.) % 1
        pts = []
        R = size * .085 * z
        for j in range(60):                                    # travelling window of a fixed streamline
            s = u * 1.7 - .35 - j / 59 * .4
            run = clamp(s, 0, 1)
            if s < 0:
                break
            q = run * (1 + .35)
            px = -width / 2 + width * (.08 * z + min(q, 1) * L * 1.45)
            py = (row - .5) * size + size * .07 * sin(min(q, 1) * 6 + i)
            if q > 1:
                a = (q - 1) / .35 * 4.6
                rr = R * (1 - .35 * (q - 1) / .35)
                px += rr * sin(a)
                py += rr * (cos(a) - 1)
            pts.append((x + d * px, y + py))
        if len(pts) > 3:
            a = k * min(1, 5 * u, 4 * (1 - u))
            if night < .5:
                taper(c, [(px, py + size * .012) for px, py in pts], size * .034 * z, "6f9fc0", a * .55)
            taper(c, pts, size * .026 * z, "ffffff", a * (.95 - .2 * night))


@fx("shot", .9, "gust height", "hand", "wind sneeze blow gust breath push air shock")
def gust(c, x, y, t, size=260, d=1, reach=3., night=0, seed=0):
    """One blast of air from a mouth or a hand at (x, y) in direction d: widening streams with curls."""
    u = t / .9
    for j in range(7):
        r = (j - 3) / 3
        pts = []
        for i in range(50):
            p = i / 49
            s = p * out3(u * 1.4) * 1.18
            q = min(s, 1)
            px, py = size * reach * q * (1 - .22 * abs(r)), size * .5 * r * q ** .8 + size * .03 * sin(9 * q + j)
            if s > 1:
                a = (s - 1) / .18 * 4.4
                px += size * .1 * sin(a)
                py -= size * .1 * (1 - cos(a)) * (1 if r <= 0 else -1)
            pts.append((x + d * px, y + py))
        cut = int(49 * ease((u - .35) / .65))
        pts = pts[cut:]
        if len(pts) > 3:
            if night < .5:
                taper(c, [(a, b + size * .014) for a, b in pts], size * .045, "6f9fc0", .55 * (1 - u))
            taper(c, pts, size * .034, "ffffff", 1 - u ** 3)


@fx("loop", 2.4, "tornado height", "ground", "wind tornado twister storm whirl dust weather")
def wind_tornado(c, x, y, t, size=700, layer="both", k=1., r0=.05, r1=.26, col="b9c3cc", night=0, seed=0):
    """Grey weather twister with dust at its foot (no fire). Same layers as fire_tornado."""
    if k <= 0:
        return
    b = nt(col, night)
    q = (dk(b, .28), b, lt(b, .35), lt(b, .7))
    _twister(c, x, y, t, 2.4, size * k, r0, r1, q, layer, 1., night, dk(b, .5), .05, top_flames=False, dusty=True)
    if layer != "front":                                       # cloud lid instead of an open rim
        puffs(c, [(x + size * k * (r1 * 1.25 * cos(pi * i / 8)) + size * k * .035 * sin(3.2 - tau * t / 2.4),
                   y - size * k * (.99 + .05 * sin(pi * i / 8)), size * k * (.085 + .02 * sin(i * 2 + tau * t / 2.4))) for i in range(9)],
              lt(b, .1), 1, max(1.5, size * .004))
    if layer != "back":
        puffs(c, [(x + size * k * r0 * 3.4 * cos(tau * (i / 9 + t / 2.4)), y - size * .02 + size * k * r0 * .8 * sin(tau * (i / 9 + t / 2.4)),
                   size * k * (.036 + .012 * sin(i * 3))) for i in range(9)], nt("cdb893", night), 1, max(1.2, size * .003))
        rng = Random(5 + seed)
        for i in range(24):
            p = (rng.random() + t / 2.4) % 1
            a = rng.uniform(0, tau) + tau * 2 * t / 2.4
            rr = size * k * (r0 + (r1 - r0) * p ** 1.7) * 1.35
            with at(c, x + rr * cos(a), y - size * k * p * .9 + rr * .2 * sin(a), bell(p) ** .5, i + tau * 2 * t / 2.4 * rng.choice((1, -1))):
                s = size * rng.uniform(.006, .014)
                path(c, [(-s, -s * .5), (s, -s * .7), (s * .7, s * .6), (-s * .8, s * .5)])
                fill(c, nt(rng.choice(("8a6a4a", "6f8a4a", "7a7078")), night), 1, dk("6a5040", .3), 1)


# ============================================================================================== LIGHT, SPEED, IMPACT, MAGIC
@fx("loop", 12., "glow radius", "centre", "glow halo light rays shine holy treasure prize trophy sun")
def halo(c, x, y, t, size=200, col="ffd86b", rays=10, k=1., night=0, seed=0):
    """Soft glow with slowly turning light rays, BEHIND a prize or a hero. rays=0 gives the plain glow."""
    glow(c, x, y, size * 1.05, col, (.6 + .25 * night) * k * (1 + .06 * sin(tau * 4 * t / 12.)))
    rays = rays // 2 * 2
    for i in range(rays):                                      # two-fold pattern: half a turn per period is seamless
        a, m = tau * i / rays + pi * t / 12., i % max(1, rays // 2)
        ln = size * (1.22 + .2 * sin(m * 2.4 + tau * 3 * t / 12.))
        w = .5 * pi / rays * (1 + .35 * sin(m * 1.7))
        g = cairo.RadialGradient(x, y, 0, x, y, ln)
        for u, q, al in ((0, .6, 0), (.12, .55, .35), (.3, .45, .7), (.6, .3, .32), (1, 0, 0)):
            g.add_color_stop_rgba(u, *lt(col, q), al * k)
        path(c, [(x, y), (x + cos(a - w) * ln, y + sin(a - w) * ln), (x + cos(a + w) * ln, y + sin(a + w) * ln)])
        c.set_source(g)
        c.fill()


@fx("loop", 1.6, "height of the actor", "ground", "aura power energy hero super charge rage glow body")
def aura(c, x, y, t, size=430, col="ffc543", width=.55, k=1., night=0, seed=0):
    """Power aura BEHIND a standing actor: flame-shaped glow from the floor to above the head, rising streaks and grit."""
    w = size * width / 2 * (.6 + .4 * k)
    hot = lt(col, .55)
    glow(c, x, y - size * .5, size * .85, col, (.35 + .3 * night) * k, 1.05)
    glow(c, x, y, w * 1.9, col, .5 * k, .2)
    ph = tau * t / .8
    for f, cc, a in ((1., col, .5), (.86, lt(col, .3), .6), (.7, hot, .55)):
        with group(c, x - w * 3 - size * .3, y - size * 1.7, x + w * 3 + size * .3, y + size * .2, a * k):
            I.ell(c, x, y - w * .02, w * 1.12 * f, w * .2 * f)
            fill(c, cc)
            for i in range(9):
                d = (i / 8 * 2 - 1)
                d = d * (1.05 - .05 * abs(d))
                h = size * f * (1.32 - .62 * abs(d) ** 1.6) * (1 + .05 * sin(ph + i * 2.2))
                _tongue(c, x + d * w * .92 * f, y + w * .12 * (1 - d * d), h, w * .34, ph + i * 1.9 + seed, d * .1, cc)
    rng = Random(8 + seed)
    for i in range(16):
        u = (rng.random() + t / 1.6 * rng.choice((1, 2))) % 1
        px = x + rng.uniform(-1.35, 1.35) * w
        L = size * rng.uniform(.08, .2)
        yy = y - size * 1.2 * u
        taper(c, [(px, yy), (px, yy - L * .5), (px, yy - L)], size * .012, hot if night > .5 else dk(col, .12), bell(u) * k)


@fx("loop", 1.6, "radius of the area", "centre", "sparkle glitter twinkle clean magic shine new star")
def sparkles(c, x, y, t, size=150, n=9, col="fff6c4", night=0, seed=0):
    """Twinkling four-point stars over something clean, new or magic."""
    rng = Random(14 + seed)
    for i in range(n):
        a, d = i * 2.4 + rng.uniform(-.3, .3), ((i + .5) / n) ** .5
        u = (rng.random() + t / 1.6) % 1
        k = bell(u / .6) if u < .6 else 0
        px, py, r = x + cos(a) * d * size, y + sin(a) * d * size, size * rng.uniform(.1, .22) * k
        if night < .5:
            star4(c, px, py, r * 1.35, "e39a1c", .9, .26)
        glow(c, px, py, r * 1.6, col, .5)
        star4(c, px, py, r, col if night < .5 else "ffffff", 1, .2)


@fx("loop", .4, "picture height", "frame", "speed focus lines manga zoom shock radial dramatic")
def focus_lines(c, x, y, t, size=1080, width=1920, at_=None, inner=.34, col=None, k=1., night=0, seed=0):
    """Manga focus lines from the picture border towards a point (at_ = (X, Y) absolute, default the middle). They always start
    outside the picture. inner = free radius / size, keep faces inside it."""
    X, Y = at_ or (x + width / 2, y + size / 2)
    col = col or ("ffffff" if night > .5 else "2b2440")
    step = int(t * 15 + 1e-6) % 6
    rng = Random(300 * seed + step)
    R = math.hypot(max(X - x, x + width - X), max(Y - y, y + size - Y)) + 20
    c.save()
    c.rectangle(x, y, width, size)
    c.clip()
    n = 64
    for i in range(n):
        a = tau * (i + rng.uniform(-.4, .4)) / n
        r0 = size * inner * rng.uniform(1., 1.7)
        w = rng.uniform(.004, .016)
        path(c, [(X + cos(a) * r0 * 1.25, Y + sin(a) * r0), (X + cos(a - w) * R * 1.25, Y + sin(a - w) * R),
                 (X + cos(a + w) * R * 1.25, Y + sin(a + w) * R)])
        fill(c, col, .8 * k)
    c.restore()


@fx("loop", .5, "height of the band", "centre", "speed lines motion run fast dash behind horizontal")
def speed_lines(c, x, y, t, size=300, d=1, length=1.6, n=14, col="ffffff", k=1., night=0, seed=0):
    """Motion lines BEHIND something that moves in direction d: (x, y) = its trailing edge, middle height. Pointed at both ends."""
    rng = Random(24 + seed)
    for i in range(n):
        row = (i + rng.uniform(.1, .9)) / n
        u = (rng.random() + t / .5) % 1
        L = size * length * rng.uniform(.25, .6)
        px = x - d * size * (.03 + (length - .3) * u * .75)
        py = y + (row - .5) * size
        w = size * rng.uniform(.012, .028)
        a = k * min(1, 6 * u, 3 * (1 - u))
        pts = [(px - d * L * j / 10, py) for j in range(11)]
        if night < .5:
            taper(c, [(p, q + w * .5) for p, q in pts], w * 1.5, "4f86a8", a * .6)
        taper(c, pts, w, col, a)


@fx("shot", .4, "star radius", "centre", "impact hit star punch bang pow comic contact kick")
def impact_star(c, x, y, t, size=150, col="ffd43b", n=9, night=0, seed=0):
    """Comic hit star with an outline: pops in .06 s, opens from the middle and is gone."""
    u = t / .4
    g = back(clamp(t / .09), 2.2) * (1 + .15 * u)
    hole = ease((u - .45) / .5)
    rng = Random(7 + seed)
    rr = [rng.uniform(.8, 1.12) for _ in range(n)]
    rot = rng.uniform(0, 1)

    def shape(k, inner=.5):
        return [(x + sin(rot + i * pi / n) * size * k * (rr[i // 2] if i % 2 == 0 else inner),
                 y - cos(rot + i * pi / n) * size * k * (rr[i // 2] if i % 2 == 0 else inner)) for i in range(2 * n)]
    if hole < 1 and g > 0:
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        for k, cc, e in ((1, "f2542d", INK), (.8, col, None), (.52, "fffdf0", None)):
            path(c, shape(k * g))
            if hole > 0:
                p2 = shape(k * g * hole)
                c.move_to(*p2[0])
                for p in p2[1:]:
                    c.line_to(*p)
                c.close_path()
            fill(c, cc, 1, e, size * .035 * (1 - hole))
        c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for i in range(n):
        a = rot + (i + .5) * tau / n
        r0, r1 = size * (1 + .5 * out3(u)), size * (1.12 + .62 * out3(u * 1.3))
        taper(c, [(x + sin(a) * r0, y - cos(a) * r0), (x + sin(a) * (r0 + r1) / 2, y - cos(a) * (r0 + r1) / 2), (x + sin(a) * r1, y - cos(a) * r1)],
              size * .06 * min(1, t * 20) * (1 - u), INK if night < .5 else "ffffff")


@fx("shot", .8, "final radius", "ground", "shock ring wave stomp landing blast ground pulse")
def shock_ring(c, x, y, t, size=300, pitch=.24, col="ffffff", night=0, seed=0):
    """Flat pressure ring running out over the floor. pitch=1 gives a round ring in the air."""
    for j in range(2):
        v = clamp((t - .09 * j) / (.8 - .09 * j))
        if v <= 0 or v >= 1:
            continue
        r = size * out3(v) * (1 - .25 * j)
        for w, cc, a in ((.16, "5f93b8" if night < .5 else "7fa8ff", .35), (.085, col, .95)):
            r2 = max(.1, r - size * w * (1 - v))
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            I.ell(c, x, y, r, r * pitch)
            c.new_sub_path()
            c.save(); c.translate(x, y); c.scale(1, pitch); c.arc(0, 0, r2, 0, tau); c.restore()
            fill(c, cc, a * (1 - v) ** .6)
            c.set_fill_rule(cairo.FILL_RULE_WINDING)


def ring_points(x, y, ppm, radius_m=3., yv=560., vx=1200., foc=1088., n=180):
    """A circle of radius_m on the floor round floor point (x, y) in TRUE perspective: ppm = px per metre at (x, y), horizon yv,
    vanishing point vx, foc = the camera of la_core. Returns (points, angles); angle pi/2 is nearest to the camera."""
    z0 = foc / ppm
    eye = (y - yv) / ppm
    if radius_m >= z0 * .95:
        raise ValueError(f"ring of {radius_m} m reaches the camera ({z0:.1f} m away): move the actor back or use a wider shot")
    xm, out = (x - vx) / ppm, []
    for i in range(n):
        a = tau * i / n
        z = z0 - radius_m * sin(a)
        out.append(((vx + (xm + radius_m * cos(a)) * foc / z, yv + eye * foc / z), a))
    return [p for p, _ in out], [a for _, a in out]


def in_ring(px, py, x, y, ppm, radius_m=3., yv=560., vx=1200., foc=1088.):
    """True if floor point (px, py) lies inside that ring (use it for the story: who stands inside?)."""
    eye = (y - yv) / ppm
    z, z0 = eye * foc / (py - yv), foc / ppm
    return math.hypot((px - vx) * z / foc - (x - vx) / ppm, z - z0) <= radius_m


@fx("loop", 3., "px per metre at (x, y)", "ground", "power ring circle ground field zone radius true scale magic")
def power_ring(c, x, y, t, size=251.7, radius_m=3., k=1., layer="both", yv=560., vx=1200., foc=1088., cols=("4fd8ff", "ffd45c", "ffffff"),
               fill_a=.12, wall=.0, wall_y=None, night=0, seed=0):
    """Glowing circle on the floor round an actor, radius in METRES, correct perspective (default camera = la_core sets).
    k 0..1 opens it. wall = height in m of a light curtain. wall_y = foot of the back wall: the ring is clipped there so it
    never climbs a wall. Actor in the middle: layer="back", actor, layer="front"."""
    if k <= 0:
        return
    pts, an = ring_points(x, y, size, radius_m * out3(k), yv, vx, foc)
    if wall_y is not None:
        l_, t_, r_, b_ = c.clip_extents()
        c.rectangle(l_, wall_y, r_ - l_, max(0, b_ - wall_y))
        c.clip()
    if layer != "front" and fill_a:
        path(c, pts)
        g = cairo.RadialGradient(x, y, 0, x, y, max(p[0] for p in pts) - x)
        g.add_color_stop_rgba(0, *rgb(cols[0]), 0); g.add_color_stop_rgba(.6, *rgb(cols[0]), fill_a * .4); g.add_color_stop_rgba(1, *rgb(cols[0]), fill_a * (1.6 + night))
        c.set_source(g)
        c.fill()
    halves = {"both": (0, 1), "back": (0,), "front": (1,)}[layer]
    n = len(pts)
    for h in halves:
        half = [pts[i % n] for i in (range(n // 2, n + 1) if h == 0 else range(0, n // 2 + 1))]
        ps = size * (1.12 if h else .85)
        if wall > 0:
            for i in range(len(half) - 1):
                (x0, y0), (x1, y1) = half[i], half[i + 1]
                hh = wall * ps * (1 + .15 * sin(i * .5 + 2 * tau * t / 3.))
                g = cairo.LinearGradient(0, y0, 0, y0 - hh)
                g.add_color_stop_rgba(0, *rgb(cols[0]), .42); g.add_color_stop_rgba(1, *rgb(cols[0]), 0)
                path(c, [(x0, y0), (x1 + .4, y1), (x1 + .4, y1 - hh), (x0, y0 - hh)])
                c.set_source(g); c.fill()
        for w, col, a in ((.2, cols[0], .2 + .1 * night), (.09, cols[0] if night > .5 else dk(cols[0], .25), .75), (.05, cols[1], .95), (.022, cols[2], 1)):
            stroke(c, half, col, max(.8, w * ps), a)
    for i in range(14):                                        # runners on the line
        a = (tau * i / 14 + tau * t / 3. * (1 if i % 2 else -1) / 7 * 1) % tau
        if layer != "both" and (sin(a) > 0) != (layer == "front"):
            continue
        q = a / tau * n
        i0 = int(q) % n
        (x0, y0), (x1, y1) = pts[i0], pts[(i0 + 1) % n]
        f = q - int(q)
        s = size * .11 * (.6 + .4 * sin(i * 2 + 2 * tau * t / 3.))
        star4(c, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, s, cols[2], 1, .2)


def trail_points(fn, t, seconds=.8, n=24):
    """past positions for flying_trail: fn(time) -> (x, y) of the foot"""
    return [fn(t - seconds * (1 - i / (n - 1))) for i in range(n)]


@fx("loop", 1.6, "trail width at the foot", "foot", "flying trail flight hero ribbon comet foot swoosh magic")
def flying_trail(c, x, y, t, size=60, path=None, col="ff609d", fade=1., night=0, seed=0):
    """Light ribbon that hangs on the foot of a flying hero. path = older foot positions, oldest first (see trail_points);
    (x, y) = the foot NOW: the ribbon always ends exactly there. Thin at the old end. Draw it before the hero."""
    pts = [tuple(p) for p in (path or [(x - size * 6 * (1 - i / 12), y + size * 1.2 * sin(i / 12 * 3)) for i in range(12)])]
    if math.hypot(pts[-1][0] - x, pts[-1][1] - y) > .5:
        pts.append((x, y))
    fine = []                                                  # Catmull-Rom resample: no corners in fast turns
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        for j in range(5):
            u = j / 5
            fine.append(tuple(.5 * (2 * b + (e - a) * u + (2 * a - 5 * b + 4 * e - f) * u * u + (3 * b - a - 3 * e + f) * u ** 3)
                              for a, b, e, f in zip(p0, p1, p2, p3)))
    fine.append((x, y))
    n = len(fine)
    glow(c, x, y, size * 1.6, col, .4 + .2 * night)
    for w, cc, a in ((1.25, col, .28 + .15 * night), (.92, dk(col, .12) if night < .5 else col, .9), (.6, lt(col, .45), 1), (.22, "ffffff", 1)):
        left, right = [], []
        for i, (px, py) in enumerate(fine):
            p = i / (n - 1)
            (ax, ay), (bx, by) = fine[max(0, i - 1)], fine[min(n - 1, i + 1)]
            d = math.hypot(bx - ax, by - ay) or 1
            r = size * w / 2 * p ** 1.1 * (1 + .1 * sin(p * 24 - 2 * tau * t / 1.6)) * (1 - .25 * ease((p - .85) / .15))
            left.append((px - (by - ay) / d * r, py + (bx - ax) / d * r))
            right.append((px + (by - ay) / d * r, py - (bx - ax) / d * r))
        globals()["path"](c, left + right[::-1])
        fill(c, cc, a * fade)
    dot(c, x, y, size * .4, lt(col, .45), fade)
    dot(c, x, y, size * .2, "ffffff", fade)
    rng = Random(6 + seed)
    for i in range(12):
        u = (rng.random() + t / 1.6) % 1
        px, py = fine[int(rng.uniform(.2, .97) * (n - 1))]
        star4(c, px + rng.uniform(-1, 1) * size * .8, py + size * (rng.uniform(-.6, .6) + u * .9), size * .2 * bell(u), "fff3b0" if i % 2 else "ffffff", fade)


def magic_cover(t):
    """0..1 how much of the actor magic_cloud hides at time t: swap the costume while it is 1 (t .5 .. .8)."""
    return clamp(t / .5) if t < .5 else 1. if t < .8 else 1 - clamp((t - .8) / .4)


@fx("shot", 1.5, "height of the actor", "ground", "magic transformation cloud costume change transform swirl poof appear")
def magic_cloud(c, x, y, t, size=430, col="ff8fc8", col2="8f7bff", width=.8, night=0, seed=0):
    """Transformation: a swirl of light climbs the body, a pink-violet cloud closes (full cover t .5 to .8, swap the actor
    then, see magic_cover), bursts into stars. Draw AFTER the actor."""
    rng = Random(11 + seed)
    w = size * width / 2
    a1 = 1 - ease((t - .95) / .5)
    glow(c, x, y - size * .5, size * 1., col, (.4 + .25 * night) * min(1, t * 4) * a1)
    if t < .95:                                                # climbing ribbon
        h = out3(t / .55)
        for j in range(2):
            run = [(x + w * 1.15 * cos(p * 11 + j * pi + t * 9), y - size * 1.12 * p * h + w * .2 * sin(p * 11 + j * pi + t * 9)) for p in [i / 60 for i in range(61)]]
            taper(c, run, size * .06, ("fff0a8", "ffffff")[j], (1 - ease((t - .6) / .3)) * min(1, t * 8))
    g = ease(t / .48)
    if g > 0:
        balls, balls2 = [], []
        for i in range(50):
            row, cl = i // 5, i % 5
            px = (cl - 2) / 2 * w * (.95 - .3 * abs(row - 4) / 5) * (1 + .12 * sin(row * 2.1)) + rng.uniform(-.05, .05) * size
            py = -size * (.05 + row * .118) + rng.uniform(-.03, .03) * size
            delay = row * .02
            r = size * rng.uniform(.105, .165) * back(clamp((t - delay) / .4), .8) * (1 + .05 * sin(t * 9 + i))
            v = ease((t - .8 - .12 * rng.random()) / .5)
            q = (x + px * (1 + 1.3 * v), y + py - size * .22 * v, r * (1 - v))
            (balls if sin(row * 1.3 + cl * 1.1) > -.25 else balls2).append(q)
        puffs(c, balls2, mix(col2, NIGHT, .2 * night), 1, max(2., size * .008), light=mix(lt(col2, .22), NIGHT, .2 * night), shade=mix(dk(col2, .07), NIGHT, .2 * night))
        puffs(c, balls, mix(col, NIGHT, .2 * night), 1, max(2., size * .008), light=mix(lt(col, .3), NIGHT, .2 * night), shade=mix(dk(col, .07), NIGHT, .2 * night))
    for i in range(18):
        s = t - .45 - rng.random() * .35
        if s < 0:
            continue
        a, v = rng.uniform(0, tau), rng.uniform(.6, 1.15)
        r = size * v * out3(s / .6)
        k = size * .055 * (1 - clamp(s / .68)) * min(1, s * 14)
        px, py = x + cos(a) * r * .8, y - size * .5 + sin(a) * r * .75
        star4(c, px, py, k * 1.3, dk(GOLD, .25), 1, .3)
        star4(c, px, py, k, ("fff6c4", "ffffff", "ffd45c")[i % 3], 1, .26)


@fx("loop", .8, "beam thickness", "hand", "magic beam ray laser energy power shoot stream")
def magic_beam(c, x, y, t, size=50, to=(500, 0), k=1., col="7f8bff", night=0, seed=0):
    """Energy beam from a hand at (x, y) to `to` = (X, Y) absolute. k 0..1 extends it."""
    X, Y = x + (to[0] - x) * k, y + (to[1] - y) * k
    D = math.hypot(X - x, Y - y)
    if D < 1:
        return
    with at(c, x, y, 1, math.atan2(Y - y, X - x)):
        for w, cc, a in ((1.7, col, .3), (1., dk(col, .15) if night < .5 else col, 1), (.66, lt(col, .5), 1), (.3, "ffffff", 1)):
            up = []
            for i in range(41):
                p = i / 40
                r = size * w / 2 * min(1, .35 + p * 9) * (1 + .13 * sin(p * D / size * 2.2 - 4 * tau * t / .8) + .06 * sin(p * D / size * 5 - 6 * tau * t / .8))
                up.append((p * D, r))
            path(c, [(a_, -r) for a_, r in up] + [(a_, r) for a_, r in up[::-1]])
            fill(c, cc, a)
        for j in range(2):
            stroke(c, [(p * D, size * .62 * sin(p * D / size * 1.5 - 2 * tau * t / .8 + j * pi)) for p in [i / 80 for i in range(81)]], lt(col, .6), size * .07, .9)
    for px, py, r in ((x, y, .75), (X, Y, 1.25)):
        r *= 1 + .1 * sin(4 * tau * t / .8)
        glow(c, px, py, size * r * 1.7, col, .6)
        dot(c, px, py, size * r * .72, lt(col, .5), 1, 1, dk(col, .15), size * .05)
        dot(c, px, py, size * r * .45, "ffffff")
    rng = Random(2 + seed)
    for i in range(14):
        u = (rng.random() + t / .8) % 1
        a = rng.uniform(0, tau)
        star4(c, X + cos(a) * size * 2.6 * u, Y + sin(a) * size * 2.6 * u, size * .3 * (1 - u), "ffffff" if i % 2 else lt(col, .5))


# ============================================================================================== PARTY, MONEY, INFO GRAPHICS
PARTY = ("ff5a5f", "ffcb45", "3fc98a", "4aa8ff", "b06bff", "ff8fc8")


def _paper(c, x, y, s, spin, rot, col, night):
    """small paper that turns over: width follows the spin, the back is darker"""
    k = cos(spin)
    with at(c, x, y, 1, rot):
        c.scale(max(.12, abs(k)), 1)
        c.rectangle(-s * .5, -s * .32, s, s * .64)
    fill(c, nt(col if k > 0 else dk(col, .22), night, .35))


@fx("loop", 4., "region height", "frame", "confetti party win celebration birthday trophy")
def confetti(c, x, y, t, size=1080, width=1920, k=1., cols=PARTY, night=0, seed=0):
    """Endless confetti falling through a picture region (x, y top-left)."""
    rng = Random(51 + seed)
    s = size / 1080
    for i in range(int(150 * k * width / 1920)):
        u = (rng.random() + t / 4. * rng.choice((1, 1, 2))) % 1
        px = x + rng.uniform(-.02, 1.02) * width + 34 * s * sin(tau * (u * 2 + rng.random()))
        _paper(c, px, y - 25 * s + u * (size + 50 * s), rng.uniform(16, 27) * s, tau * (u * rng.choice((3, 4, 5)) + rng.random()),
               .7 * sin(tau * (u * 2 + rng.random())), rng.choice(cols), night)


@fx("shot", 2.2, "height of the burst", "ground", "confetti cannon burst party win surprise popper")
def confetti_burst(c, x, y, t, size=500, spread=1.3, cols=PARTY, night=0, seed=0):
    """Confetti cannon: shoots up from (x, y), flutters down and shrinks away."""
    rng = Random(52 + seed)
    for i in range(60):
        vx, h, ph = rng.uniform(-1, 1), rng.uniform(.45, 1.05), rng.random()
        up = out3(t / .6)
        fall = max(0., t - .4)
        px = x + vx * size * spread * .6 * out3(t / 1.1) * h ** .4 + size * .035 * sin(5 * t + ph * 7) * min(1, t)
        py = y - size * h * up + size * .3 * fall ** 1.5
        s = size * rng.uniform(.026, .05) * min(1, t * 12) * (1 - ease((t - 1.45 - .4 * ph) / .35))
        _paper(c, px, py, s, t * rng.uniform(6, 13) + ph * 6, t * rng.uniform(-3, 3) + ph * 6, rng.choice(cols), night)


def _bill(c, x, y, s, spin, rot, night, col="6fbf73"):
    """play-money note: house design, no real currency"""
    k = cos(spin)
    a, b = nt(col, night, .4), nt("e9f7df", night, .4)
    with at(c, x, y, 1, rot):
        c.scale(max(.14, abs(k)) * max(s, .01), max(s, .01))
        I.rrect(c, -.5, -.23, 1, .46, .035)
        fill(c, a, 1, dk(a, .4), .025)
        I.rrect(c, -.43, -.165, .86, .33, .02)
        fill(c, b)
        dot(c, 0, 0, .125, a)
        if k > 0:
            text(c, "$", 0, 0, .2, b)
        for d in (-1, 1):
            dot(c, d * .33, 0, .05, a)


def _coin(c, x, y, s, spin, night):
    k = max(.16, abs(cos(spin)))
    g = nt("f6b91e", night, .3)
    with at(c, x, y, s, 0, s * k):
        dot(c, 0, 0, .5, g, 1, 1, dk(g, .35), .06)
        dot(c, 0, 0, .36, lt(g, .4))
        star4(c, 0, 0, .27, g, 1, .45, n=5)


@fx("loop", 4., "region height", "frame", "money rain bills cash rich win lottery dollar")
def money_rain(c, x, y, t, size=1080, width=1920, k=1., coins=.25, night=0, seed=0):
    """Bills (and some coins) falling through a picture region (x, y top-left). Own play-money design."""
    rng = Random(71 + seed)
    s = size / 1080
    for i in range(int(46 * k * width / 1920)):
        coin = rng.random() < coins
        z = rng.uniform(.75, 1.25)
        u = (rng.random() + t / 4. * (2 if coin else 1)) % 1
        px = x + rng.uniform(0, 1) * width + (0 if coin else 60 * s * sin(tau * (u * 2 + rng.random())))
        py = y - 90 * s + u * (size + 180 * s)
        if coin:
            _coin(c, px, py, 46 * s * z, tau * (u * 5 + rng.random()), night)
        else:
            _bill(c, px, py, 125 * s * z, tau * (u * rng.choice((2, 3)) + rng.random()), .45 * sin(tau * (u * 2 + rng.random())), night)


@fx("shot", 1.8, "height of the burst", "ground", "money burst cash coins bag vault win explode pay")
def money_burst(c, x, y, t, size=450, coins=.45, night=0, seed=0):
    """Bills and coins burst out of (x, y) (bag, safe, machine); coins drop back to the line y, bills float."""
    rng = Random(72 + seed)
    for i in range(34):
        vx, h, ph = rng.uniform(-1, 1), rng.uniform(.5, 1.), rng.random()
        coin = rng.random() < coins
        k = min(1, t * 12) * (1 - ease((t - 1.25 - .25 * ph) / .28))
        if coin:
            T = .95 * h ** .5
            v = min(1, t / T)
            _coin(c, x + vx * size * .75 * v, y - size * h * 4 * v * (1 - v) - size * .035, size * .075 * k, 9 * v + ph * 6, night)
        else:
            _bill(c, x + vx * size * .8 * out3(t), y - size * h * out3(t / .6) + size * .35 * max(0, t - .5) ** 1.4, size * .19 * k,
                  4 * t + ph * 6, .6 * sin(3 * t + ph * 6), night)


def _heart(c, x, y, s, col, a=1., edge=None):
    c.new_path()
    c.move_to(x, y + s * .5)
    c.curve_to(x - s * .95, y - s * .1, x - s * .5, y - s * .75, x, y - s * .25)
    c.curve_to(x + s * .5, y - s * .75, x + s * .95, y - s * .1, x, y + s * .5)
    c.close_path()
    fill(c, col, a, edge, s * .08)


@fx("loop", 2.4, "how high they rise", "centre", "heart love like popular kiss happy followers")
def hearts(c, x, y, t, size=300, width=.7, n=9, col="ff4f7f", night=0, seed=0):
    """Hearts rising from (x, y) and swaying (love, likes on a phone)."""
    rng = Random(81 + seed)
    for i in range(n):
        u = (i / n + t / 2.4) % 1
        px = x + rng.uniform(-.5, .5) * size * width + size * .05 * sin(tau * (u * 2 + rng.random()))
        s = size * rng.uniform(.09, .15) * bell(u) ** .45
        cc = nt(rng.choice((col, lt(col, .25))), night, .12)
        _heart(c, px, y - size * u, s, cc, min(1, 4 * (1 - u)), dk(cc, .35))
        dot(c, px - s * .32, y - size * u - s * .22, s * .11, "ffffff", .8 * min(1, 4 * (1 - u)))


MONO = "DejaVu Sans"


@fx("loop", 4., "panel height", "hand", "hologram panel screen ui interface scan data futuristic info display")
def hologram(c, x, y, t, size=300, w=None, title="", lines=(), k=1., draw=None, lift=.32, col="54e0ff", side=0, night=0, seed=0):
    """Light panel floating above a hand, a watch or a projector at (x, y). lines = short strings, typed as k goes 0..1 (k also
    unfolds the panel). draw(c, w, h) paints your own content (0, 0 = top-left, inside the frame). Text always fits.
    side moves the panel sideways (fraction of w)."""
    if k <= 0:
        return
    w = w or size * 1.35
    o = ease(k / .35)
    gap = size * lift
    px, py = x - w / 2 + side * w, y - gap - size
    ch = nt(col, 0)
    bob = size * .012 * sin(tau * t / 4.)
    py += bob
    cx, cy = px + w / 2, py + size / 2
    hw, hh = w / 2 * min(1, o * 1.5), size / 2 * max(.02, o)
    g = cairo.LinearGradient(0, y, 0, cy + hh)
    g.add_color_stop_rgba(0, *ch, .65); g.add_color_stop_rgba(1, *ch, .08)
    path(c, [(x - 2, y), (x + 2, y), (cx + hw, cy + hh), (cx - hw, cy + hh)])
    c.set_source(g)
    c.fill()
    glow(c, x, y, size * .12, col, .9)
    glow(c, cx, cy, hw * 1.35, col, .12 + .18 * night, hh / hw)
    I.rrect(c, cx - hw, cy - hh, 2 * hw, 2 * hh, size * .05)
    c.set_source_rgba(*mix("0b3a66", "071c3c", night), .82)
    c.fill_preserve()
    ink(c, lt(col, .2)); c.set_line_width(max(1.5, size * .011)); c.stroke_preserve()
    c.save()
    c.clip()
    for i in range(int(size / max(4, size * .035)) + 1):        # scan lines, one brighter band travelling down
        yy = py + i * size * .035
        ink(c, col, .1); c.rectangle(px, yy, w, size * .012); c.fill()
    b = py + size * ((t / 4. * 2) % 1) * 1.2 - size * .1
    g = cairo.LinearGradient(0, b - size * .1, 0, b + size * .1)
    for u, a in ((0, 0), (.5, .22), (1, 0)):
        g.add_color_stop_rgba(u, *ch, a)
    c.set_source(g); c.rectangle(px, b - size * .1, w, size * .2); c.fill()
    if o >= .99:
        m = size * .08
        if draw:
            c.save(); c.translate(px, py); draw(c, w, size); c.restore()
        top = py + m
        typed = (k - .35) / .65
        if title:
            text(c, title, px + m, top + size * .06, size * .115, lt(col, .55), min(1, max(0, typed) * 8), "l", box=(w - 2 * m, size * .12))
            ink(c, col, .8); c.rectangle(px + m, top + size * .145, (w - 2 * m) * clamp(typed * 5), max(1.5, size * .009)); c.fill()
            top += size * .2
        if lines:
            row = (py + size - m - top) / len(lines)
            fs = min(fit_size(c, s_, w - 2 * m, row * .8, size * .12) for s_ in lines)
            total = sum(len(s_) for s_ in lines)
            left = total * clamp(typed * 1.05)
            for i, s_ in enumerate(lines):
                shown = s_[:max(0, int(round(left)))]
                left -= len(s_)
                if shown:
                    text(c, shown, px + m, top + row * (i + .5), fs, "eafcff", 1, "l")
    c.restore()
    for sx in (-1, 1):                                           # corner brackets
        for sy in (-1, 1):
            X, Y, L = cx + sx * (hw + size * .03), cy + sy * (hh + size * .03), size * .09 * o
            stroke(c, [(X - sx * L, Y), (X, Y), (X, Y - sy * L)], lt(col, .4), max(2., size * .014))


FORMULAS = ("E = mc²", "∫ f(x) dx", "π ≈ 3.14159", "a² + b² = c²", "Σ xₙ", "F = ma", "√2", "Δx / Δt", "sin θ", "e^{iπ} + 1 = 0", "λ = h / p", "PV = nRT")


@fx("loop", 24., "head radius", "centre", "genius formulas math equations smart think iq brain idea calculate")
def formulas(c, x, y, t, size=100, n=8, rx=2.7, ry=1.75, items=FORMULAS, k=1., night=0, seed=0):
    """Equations, a triangle and a cube drift round a thinking head at (x, y). Nothing ever covers the face: everything stays
    outside 1.45 head radii. Text is never mirrored or turned over."""
    main = "fff2b8" if night > .5 else "28356b"
    edge = "2a3570" if night > .5 else "ffffff"
    for i in range(n):
        a = tau * (i / n + t / 24.) - pi / 2                    # slow full circle
        px, py = x + cos(a) * size * rx, y - size * .15 + sin(a) * size * ry
        fadeq = clamp((.86 - sin(a)) * 4)                      # gone under the chin
        if fadeq * k <= 0:
            continue
        pop = 1 + .06 * sin(8 * tau * t / 24. + i)
        j = i
        if n and j % 4 == 3:                                   # a drawn figure
            with at(c, px, py, size * .5 * pop, .12 * sin(4 * tau * t / 24. + i)):
                for wd, cc in ((.2, edge), (.075, main)):
                    if j % 8 == 3:
                        figs = [[(-.6, .5), (.7, .5), (-.6, -.55), (-.6, .5), (.7, .5)], [(-.6, .3), (-.4, .3), (-.4, .5)]]
                    else:
                        q = [(-.6, -.25), (.2, -.25), (.2, .55), (-.6, .55), (-.6, -.25), (-.25, -.6), (.55, -.6), (.2, -.25)]
                        figs = [q, [(.55, -.6), (.55, .2), (.2, .55)]]
                    for f in figs:
                        stroke(c, f, cc, wd, fadeq * k)
            continue
        s = items[(j + seed) % len(items)].replace("e^{iπ}", "eⁱᵖ")
        text(c, s, px, py, size * .4 * pop, main, fadeq * k, font=MONO, box=(size * 1.9, size * .5), halo=edge, hw=size * .09)


@fx("loop", 1.2, "reach of the waves", "hand", "sound waves noise loud speaker shout alarm scream radio signal")
def sound_waves(c, x, y, t, size=300, ang=0., spread=.75, n=4, col="ffffff", night=0, seed=0):
    """Arcs running out of a mouth, speaker or bell at (x, y) in direction ang (radians, 0 = right, pi = left)."""
    for i in range(n):
        u = (i / n + t / 1.2) % 1
        r = size * (.12 + .88 * u)
        half = spread * (1 + .06 * sin(4 * tau * t / 1.2 + i * 2))
        arc = [(x + cos(ang + half * (j / 12 - 1) * 1.) * r, y + sin(ang + half * (j / 12 - 1)) * r) for j in range(25)]
        a = min(1, 6 * u, 2.5 * (1 - u))
        w = size * .05 * (1 - .45 * u)
        if night < .5:
            taper(c, arc, w * 1.75, "35608f", a * .85, .25, .25)
        taper(c, arc, w, col, a, .25, .25)


@fx("loop", 2.4, "how high they rise", "hand", "music notes song sing dance radio phone guitar")
def music_notes(c, x, y, t, size=300, d=1, n=5, cols=("4a3f8f", "d9437a", "e08a1e"), night=0, seed=0):
    """Notes rising from (x, y) (mouth, speaker, phone) and drifting in direction d."""
    for i in range(n):
        u = (i / n + t / 2.4) % 1
        s = size * .13 * bell(u) ** .4
        px, py = x + d * size * (.12 + .75 * u) + size * .05 * sin(tau * 2 * u + i), y - size * u ** .85
        cc = lt(cols[i % len(cols)], .55 * night)
        with at(c, px, py, s, .25 * sin(tau * 2 * u + i * 2)):
            for wd, col in ((.34, "ffffff" if night < .5 else "1a2250"), (0, cc)):
                two = i % 2
                for hx in ((-.38, .42) if two else (0,)):
                    I.ell(c, hx, .5, .27 + wd / 2, .2 + wd / 2, -.35); fill(c, col)
                    stroke(c, [(hx + .22, .45), (hx + .22, -.6)], col, .11 + wd)
                if two:
                    path(c, [(-.16, -.68), (.64, -.68), (.64, -.42), (-.16, -.42)]); fill(c, col, 1, col, wd + .01)
                else:
                    stroke(c, [(.22, -.6), (.5, -.35), (.45, -.05)], col, .13 + wd)


@fx("shot", 1.2, "symbol height", "centre", "emote manga symbol sweat anger question alert idea shock sleep")
def emote(c, x, y, t, size=100, kind="alert", night=0, seed=0):
    """Anime reaction mark beside a head (put it at 1.3 head radii up and out). kind: alert ! / question ? / anger / sweat / idea."""
    k = back(t / .16, 2.4) * (1 - ease((t - .98) / .2))
    if k <= 0:
        return
    wob = .1 * sin(t * 16) * exp(-t * 3.5)
    glow(c, x, y, size * 1.1 * k, "fff3c4", .35 * night)
    with at(c, x, y, size * k, wob):
        if kind in ("alert", "question"):
            s, col = ("!", "f2402f") if kind == "alert" else ("?", "3a78e0")
            text(c, s, 0, 0, 1.2, col, halo="ffffff", hw=.2)
        elif kind == "anger":
            for i in range(4):
                a = i * pi / 2 + .2
                with at(c, 0, 0, 1, a):
                    for wd, cc in ((.24, "ffffff"), (.13, "e0242c")):
                        c.new_path(); c.move_to(.12, -.42); c.curve_to(.14, -.18, .18, -.14, .42, -.12)
                        ink(c, cc); c.set_line_width(wd); c.stroke()
        elif kind == "sweat":
            c.translate(0, .35 * ease(t / 1.1) - .15)
            c.new_path(); c.move_to(0, -.5); c.curve_to(.12, -.2, .3, 0, .3, .2); c.arc(0, .2, .3, 0, pi); c.curve_to(-.3, 0, -.12, -.2, 0, -.5)
            c.close_path()
            fill(c, "8fdcff", 1, "2a7ab8", .06)
            dot(c, -.1, .2, .07, "ffffff", .9, 1.5)
        elif kind == "idea":
            for i in range(7):
                a = -pi + i * pi / 6
                stroke(c, [(cos(a) * .55, -.1 + sin(a) * .55), (cos(a) * (.68 + .05 * sin(t * 20)), -.1 + sin(a) * .7)], "f0a51c", .07)
            glow(c, 0, -.1, .8, "ffe27a", .7)
            dot(c, 0, -.1, .34, "ffe27a", 1, 1, "8a5a14", .05)
            I.rrect(c, -.15, .2, .3, .24, .05); fill(c, "9aa0ad", 1, "4a4f5c", .05)
            stroke(c, [(-.1, .2), (-.08, -.08), (0, 0), (.08, -.08), (.1, .2)], "8a5a14", .035)
        else:
            raise ValueError(f"emote kind {kind!r}")
