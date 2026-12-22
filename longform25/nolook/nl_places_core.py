"""No Look, places: the shared engine (colours of the times of day, live Scene, scrolling strips, church, houses). Shots import nl_places.
Everything is painted in DAY colours; `with graded(tod):` turns every colour of a painter into that hour. `lit()` inside it = lamps, windows."""
import contextlib
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import cairo
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
for _p in (HERE.parent / "ifn", HERE.parent / "lib_anime", HERE):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
import la_cast as C
import la_moves as M
import la_acting as A
import la_objects as OB
import la_moves_extra as X            # noqa: F401  (adds its moves to M, A)
import la_fx as FX
import la_fx_extra as XF              # noqa: F401
import la_core as S
import la_nature as N
import la_props as K
import sets_engine as R
import sets_lib as SL
from la_core import W, H, INK, grad, rect, poly, oval, line, box, halo, label

I = S.I
Cam, box_floor, sin, cos, pi, tau = R.Cam, R.box_floor, math.sin, math.cos, math.pi, math.tau
CREAM, BRICK, TEAL, NAVY, GOLD, WHITE = "fbeed3", "c8604a", "2f7f86", "24344a", "efb94a", "fffaf0"
WALLS = ("f8e6c8", "f4d3a8", "f0c29c", "e6a583", "fbeed3", "d98d6c", "cfe0d2", "f6dcb4")
ROOFS = ("c8604a", "b4513f", "d87a56", "a9493d", "c46a4e", "748690", "bd5a47")
HONEY = "ffcf6e"

# ------------------------------------------------------------------ hours
#           r mul  g mul  b mul   r + g + b    grey part
GRADE = dict(day=((1, 1, 1), (0, 0, 0), 0), night=((.27, .43, .55), (.012, .055, .10), .05), dusk=((1.0, .83, .77), (.03, .0, .03), .05),
             sunrise=((1.0, .87, .80), (.045, .02, .03), 0), storm=((.56, .64, .69), (.02, .035, .055), .10), red=((1, .6, .5), (.1, 0, 0), .1))
SKY = dict(day=("2f8fd8", "7cc6f0", "e4f6f6"), night=("051426", "0b3247", "2b6c7a"), dusk=("34407c", "d8728a", "ffc67e"),
           sunrise=("5b9ad6", "ffc0a4", "ffe9b0"), storm=("39505c", "5f7a84", "9db0b2"), red=("16091f", "5a1a2c", "f0602a"))
CLOUD = dict(day=("b9d5ea", "f1f9ff", "ffffff"), night=("0d3145", "1d4d60", "3d7886"), dusk=("b5688c", "ef9a90", "ffd9a0"),
             sunrise=("eda39e", "ffd0b8", "fff4d8"), storm=("4c626c", "6c828a", "8ea2a6"), red=("1a0d1c", "3a1626", "8a2c22"))
_RAW, _BASE = I.C, []


def _g(rgb, tod):
    m, a, k = GRADE[tod]
    l = (rgb[0] + rgb[1] + rgb[2]) / 3
    return tuple(min(1., rgb[i] * m[i] * (1 - k) + l * k * m[i] * 1.4 + a[i]) for i in range(3))


@contextlib.contextmanager
def graded(tod):
    if tod == "day" and not _BASE:
        yield
        return
    old, base = I.C, _BASE[0] if _BASE else I.C                      # nested calls replace each other, they never multiply
    _BASE.append(base)
    mix = {m: m.hexmix for m in (S, R, N, K) if hasattr(m, "hexmix")}

    def c2(h, a=None):
        q = _g(base(h), tod)
        return q if a is None else (*q, a)

    def raw_mix(a, b, t):                                          # lt() / dk() mix day colours: otherwise they would be graded twice
        return "".join(f"{round(v * 255):02x}" for v in I.mix(_RAW(a), _RAW(b), t))
    I.C = c2
    for m in mix:
        m.hexmix = raw_mix
    try:
        yield
    finally:
        I.C = old
        _BASE.pop()
        for m, f in mix.items():
            m.hexmix = f


@contextlib.contextmanager
def lit():
    """true colours inside graded(): lamps, screens, lit windows, people behind glass"""
    old, I.C = I.C, _RAW
    try:
        yield
    finally:
        I.C = old


# rooms at night are lit by lamps: warm and dim instead of teal
GRADE.update(room_night=((.80, .68, .64), (.0, .01, .035), .04), room_dusk=((1, .86, .78), (.02, 0, .01), .02), room_sunrise=((1, .92, .84), (.02, .01, 0), 0),
             room_storm=((.70, .74, .78), (.0, .01, .02), .06))
ROOMS = set()


def hour(name, tod):
    return "room_" + tod if name in ROOMS and "room_" + tod in GRADE else tod


def prop(tod):
    """hero props (plates, posters, kites) stay readable in the dark: half the grade"""
    if "half_" + tod not in GRADE:
        m, a, k = GRADE[tod]
        GRADE["half_" + tod] = tuple(.42 + .58 * v for v in m), tuple(.5 * v for v in a), k * .5
    return graded("half_" + tod if tod != "day" else "day")


def dark(tod):
    return tod in ("night", "storm")


def lamp(c, x, y, r, a=.5, col="ffd98a"):
    """soft light (screen blend: never burns to white)"""
    with lit():
        c.save(); c.set_operator(cairo.OPERATOR_SCREEN); halo(c, x, y, r, r * .85, col, a); c.restore()


# ------------------------------------------------------------------ registration
LIVE, HIGH, ALIAS, STATIC = {}, {}, {}, {}
TODS = dict(dawn="sunrise", rain="storm")


def place(name, cam, stand, floor, blocks=(), seats=None, views=None, note="", tod="day", room=False, bare=(), **kw):
    """@place("street", cam, marks, ...) over fn(L, c, tod): static layers. c = far layer. Registers nl_<name> in sets_lib too.
    bare = variants that are painted completely by live painters."""
    key = "nl_" + name
    R.register(key, cam, stand, floor, blocks, seats, note=note, framings=views or {}, **kw)
    ALIAS.setdefault(name, key)
    if room:                                                       # room = violet library trims become teal, lamp light at night
        ROOMS.add(key); R.ENGINE_SETS.add(key)

    def wrap(fn):
        def paint(L, o):
            if o.get("variant") in bare:
                return
            with cam.on(), graded(hour(key, L.tod)):
                fn(L, L.ctx["far"], L.tod)
        S.stage(key, tod=tod, native=True, info=(fn.__doc__ or name).split("\n")[0])(paint)
        R.MODULE[key] = sys.modules[fn.__module__].__file__
        return fn
    return wrap


def live(name, base, var=""):
    """@live("street", y): fn(c, t, o) on every frame at that floor row ("under" = behind the middle layer, "over" = in front of all).
    Runs graded; o = dict(key, tod, flags, var, t) + the shot's extra. var = the variant it belongs to ("*" = all). "lib:hallway" = a library set."""
    def wrap(fn):
        LIVE.setdefault(name[4:] if name.startswith("lib:") else "nl_" + name, []).append((base, fn, var))
        return fn
    return wrap


def resolve(key):
    """storyboard name ("street:rain", "roofs:dawn+clouds") or library key -> library key"""
    base, *opts = key.split("+")
    name, _, tod = base.partition(":")
    name, *more = ALIAS.get(name, name).split("+")
    tod = TODS.get(tod, tod) or S.DEFAULT_TOD.get(name, "day")
    return "+".join([f"{name}:{tod}"] + more + [o for o in opts if o not in more])


def _k(fn):
    return lambda key, *a, **kw: fn(resolve(key), *a, **kw)


marks, stand, seat, ppm, hs_at, camera, framings = map(_k, (SL.marks, SL.stand, SL.seat, SL.ppm, SL.hs_at, SL.camera, SL.framings))


def _hi(key):
    n, _, v = S.parse(resolve(key))[:3]
    return HIGH.get(n + ("+" + v if v else ""), HIGH.get(n, {}))


def at(key, name):
    """dict(x, floor, scale) for M.draw / A.pair: a mark on the ground, or a raised or air mark (roof ridge, stage, "fly")."""
    hi = _hi(key)
    if name in hi:
        x, y, p = hi[name][:3]
        return dict(x=x, floor=y, scale=p / C.PPM)
    s = stand(key, name)
    return on_floor(key, s["x"], s["y"])


def on_floor(key, x, y):
    return dict(x=x, floor=y, scale=ppm(key, y) / C.PPM)


def sit(key, name, who):
    """arguments for a sitting move: M.draw(c, "sofa", who, t=t, **sit(key, "bench", who)). Works for ground seats and raised ones."""
    hi = _hi(key)
    if name in hi:
        x, y, p, d = (*hi[name], 1)[:4]                          # y = seat top; the feet hang below it
        return dict(x=x, floor=y + .30 * p, scale=p / C.PPM, d=d, seat=(x, y))
    return A.on_seat(SL, resolve(key), name, who)


def man(key, name, move, who, t=0., d=1, sort=None, **kw):
    """One entry of movers=: somebody at a mark, an air mark or on a seat. sort = own depth row (people in the air: over 1000 = in front)."""
    m = marks(key)
    if name in m["seats"] and name not in _hi(key) or name in _hi(key) and len(_hi(key)[name]) > 3:
        q = sit(key, name, who)
        y = A.seat_y(who, q)
    else:
        q = dict(at(key, name), d=d)
        y = q["floor"]
    return (y if sort is None else sort), lambda c: M.draw(c, move, who, t=t, **{**q, **kw})


# ------------------------------------------------------------------ surfaces and strips
def surf(w, h, fn, ox=0, oy=0):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w), int(h))
    c = cairo.Context(sf); c.translate(-ox, -oy)
    fn(c); sf.flush()
    return sf


class Strip:
    """A painted band that repeats every `w` px. fn(c) paints x 0..w at plate heights y0..y0+h; it may stick out left and right."""
    def __init__(self, w, y0, h, fn):
        def three(c):
            for k in (-1, 0, 1):
                c.save(); c.translate(k * w, 0); fn(c); c.restore()
        self.w, self.y0 = w, y0
        self.sf = surf(w, h, three, 0, y0)

    def draw(self, c, dx=0., dy=0.):
        x = dx % self.w - self.w
        while x < W + 400:
            if x + self.w > -400:
                c.set_source_surface(self.sf, round(x), self.y0 + dy); c.paint()      # whole px: no seam between the copies
            x += self.w

    def xs(self, x, dx):
        """screen x of every visible copy of a strip point"""
        q = (x + dx) % self.w
        return [v for v in (q - self.w, q, q + self.w) if -500 < v < W + 500]


@lru_cache(maxsize=6)
def cached(fn, *a):
    """Strips and pictures that are expensive: built once per process, dropped when six newer ones exist"""
    return fn(*a)


# ------------------------------------------------------------------ skies
def sky(c, tod, hz, seed=3, stars=1.):
    a, b, d = SKY[tod]
    with lit():
        g = cairo.LinearGradient(0, 0, 0, hz)
        for u, q in ((0, a), (.55, b), (1, d)):
            g.add_color_stop_rgb(u, *I.C(q))
        c.rectangle(-60, -60, W + 120, H + 120); c.set_source(g); c.fill()
        if tod == "night":
            rng = random.Random(seed)
            for _ in range(int(420 * stars)):
                r = rng.choice((1.1, 1.4, 1.9, 2.6))
                oval(c, rng.uniform(0, W), hz * .92 * rng.random() ** 1.3, r, r, "eafcff", 1, rng.uniform(.3, 1), out=False)


def moon(c, x, y, r, tod="night"):
    with lit():
        if tod == "night":
            halo(c, x, y, r * 4.2, r * 4.2, "bff0ea", .34)
            oval(c, x, y, r, r, "fff6d8", 1, out=False)
            for a, b, q in ((.3, -.22, .22), (-.35, .2, .16), (.12, .42, .12), (-.2, -.42, .1)):
                oval(c, x + a * r, y + b * r, q * r, q * r * .92, "eadfb8", 1, .75, out=False)
        else:
            col = {"dusk": "fff0b8", "sunrise": "fff4c8"}.get(tod, "fffdf0")
            halo(c, x, y, r * 6, r * 4.4, {"dusk": "ffb866", "sunrise": "ffd080"}.get(tod, "fff3c8"), .7)
            oval(c, x, y, r, r, col, 1, out=False)


def cumulus(c, x, base, w, h, tod, seed=0, a=1.):
    N.CLOUD["nl_" + tod] = CLOUD[tod]
    with lit():
        if a >= 1:
            N.cumulus(c, x, base, w, h, "nl_" + tod, seed, 1.)
            return
        c.save(); c.rectangle(x - w, base - h * 2.6, 2 * w, h * 2.6 + 12); c.clip(); c.push_group()     # one veil: the puffs must not show through each other
        N.cumulus(c, x, base, w, h, "nl_" + tod, seed, 1.)
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def sky_to(L, tod, hz, sun=None, clouds=((360, .80, 620, 200), (1180, .60, 460, 140), (1980, .84, 740, 240)), seed=3):
    """sky and drifting clouds of a static set"""
    cs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    L.cloud_surf = cs
    sun = sun or (1900, hz * .28, 62)

    def fn(c, t):
        sky(c, t, hz, seed)
        if t != "storm":
            moon(c, *sun, t)
        q = cairo.Context(cs)
        for i, (x, b, w, h) in enumerate(clouds):
            for off in (-W, 0, W):
                if -w < x + off < W + w:
                    cumulus(q, x + off, hz * b, w, h, t, seed * 31 + i, .55 if t == "night" else 1)
    L.sky_fn = fn


# ------------------------------------------------------------------ town pieces (px, s = px per metre, y = ground)
def tiles(c, pts, col, s, seed=0, lw=2.5):
    """roof slope: pts = [bottom left, bottom right, top right, top left]; rows of tiles, a few lighter ones"""
    poly(c, pts, col, lw)
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
    n = max(3, int(abs(y0 - y3) / (.34 * s)))
    rng = random.Random(seed)
    for k in range(n):
        u, v = k / n, (k + 1) / n
        a, b = (x0 + (x3 - x0) * u, y0 + (y3 - y0) * u), (x1 + (x2 - x1) * u, y1 + (y2 - y1) * u)
        a2, b2 = (x0 + (x3 - x0) * v, y0 + (y3 - y0) * v), (x1 + (x2 - x1) * v, y1 + (y2 - y1) * v)
        if k:
            line(c, (a, b), S.dk(col, .26), max(1.2, .028 * s), .8)
        m = max(3, int((b[0] - a[0]) / (.42 * s)))
        for j in range(m):
            q = (j + (.5 if k % 2 else 0)) / m
            p, p2 = (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q), (a2[0] + (b2[0] - a2[0]) * q, a2[1] + (b2[1] - a2[1]) * q)
            if s > 26 and j + k:
                line(c, (p, p2), S.dk(col, .2), max(1, .02 * s), .5)
            if rng.random() < .10:
                q2 = q + 1 / m
                if q2 <= 1:
                    r1, r2 = (a[0] + (b[0] - a[0]) * q2, a[1] + (b[1] - a[1]) * q2), (a2[0] + (b2[0] - a2[0]) * q2, a2[1] + (b2[1] - a2[1]) * q2)
                    poly(c, (p, r1, r2, p2), S.lt(col, .2) if rng.random() < .6 else S.dk(col, .1), 0, .7, out=False)


def chimney(c, x, y, s, h=1.5, w=.8, pots=2, col="b0553f"):
    """y = where it leaves the roof (its middle)"""
    a, b = w * s, h * s
    poly(c, [(x - a / 2, y - b), (x + a / 2, y - b), (x + a / 2, y + .28 * s), (x - a / 2, y + .02 * s)], col, 2.4)
    if s > 40:
        for k in range(1, int(h / .22)):
            yy = y - b + k * .22 * s
            line(c, ((x - a / 2 + 2, yy), (x + a / 2 - 2, yy)), S.dk(col, .28), 1.5, .7)
            for j in range(3):
                xx = x - a / 2 + (j + (.5 if k % 2 else .15)) * a / 3
                line(c, ((xx, yy), (xx, yy - .22 * s)), S.dk(col, .28), 1.4, .7)
    box(c, x - a * .6, y - b - .12 * s, a * 1.2, .2 * s, S.lt(col, .35), 3, 2.2)
    for k in range(pots):
        px = x + (k - (pots - 1) / 2) * .36 * s
        box(c, px - .11 * s, y - b - .5 * s, .22 * s, .4 * s, "d98a5c", 3, 2)
        box(c, px - .14 * s, y - b - .54 * s, .28 * s, .09 * s, "e8a272", 2, 1.6)


def pane(c, x, y, w, h, wins=None, frame=CREAM, shut=None, sw=.42):
    """window with frame; its glass is remembered in wins for the lights"""
    f = max(1.5, w * .09)
    if shut:
        for d in (-1, 1):
            box(c, x + (w + f if d > 0 else -w * sw - f), y - f * .5, w * sw, h + f, shut, 2, 1.8)
    box(c, x - f, y - f, w + 2 * f, h + 2 * f, frame, 2, 1.8)
    rect(c, x, y, w, h, "9fd0da")
    poly(c, [(x + w * .1, y + h * .62), (x + w * .1, y + h * .1), (x + w * .55, y + h * .1)], "dff6f8", 0, .7, out=False)
    line(c, ((x + w / 2, y), (x + w / 2, y + h)), frame, f * .7)
    line(c, ((x, y + h * .45), (x + w, y + h * .45)), frame, f * .7)
    if wins is not None:
        wins.append((x, y, w, h))


def house(c, x, y, w, floors, s, seed, wins=None, kind=None, slope=2.2, roof=None, wall=None, chim=True, dormer=None):
    """town house, x = left, y = ground, w metres; we look a little from above, so the near roof slope shows. Returns ridge (x0, x1, y)."""
    rng = random.Random(seed)
    wall, roof = wall or rng.choice(WALLS), roof or rng.choice(ROOFS)
    kind = kind or rng.choice(("eave", "eave", "gable", "eave", "gable"))
    pw, fh = w * s, 2.7 * s
    top = y - floors * fh - .3 * s
    box(c, x, top, pw, y - top, wall, 1, 2.4)
    rect(c, x + pw * .86, top, pw * .14 - 1, y - top - 1, S.dk(wall, .10), .8)
    n = max(1, int((w - .5) / 1.75))
    gap = pw / n
    ww, wh = .85 * s, 1.25 * s
    shut = rng.choice((None, None, "3f8a86", "b4513f", "6f9470"))
    for f in range(floors):
        yy = top + f * fh + .75 * s
        for k in range(n):
            pane(c, x + gap * (k + .5) - ww / 2, yy, ww, wh, wins, shut=shut if s > 24 else None)
            if s > 34 and rng.random() < .3:
                bx = x + gap * (k + .5)
                box(c, bx - ww * .62, yy + wh + .06 * s, ww * 1.24, .2 * s, "a86a48", 2, 1.6)
                for j in range(6):
                    oval(c, bx + (j - 2.5) * ww * .2, yy + wh + .02 * s, .1 * s, .1 * s, rng.choice(("ee7f6a", "f7c95e", "7aac62", "7aac62")), 1)
    o = .28 * s
    if kind == "gable":
        ap = (x + pw / 2, top - pw * .42)
        poly(c, [(x, top), (x + pw, top), ap], wall, 2.4)
        q = min(.8 * s, pw * .2)
        pane(c, ap[0] - q / 2, top - pw * .17, q, q * 1.1, wins)
        for d in (-1, 1):
            e = ap[0] + d * (pw / 2 + o)
            poly(c, [(ap[0], ap[1] - .32 * s), (ap[0], ap[1] + .06 * s), (e, top + .30 * s), (e, top - .06 * s)], roof, 2.4)
        ridge = (ap[0] - 4, ap[0] + 4, ap[1] - .32 * s)
        if chim:
            chimney(c, x + pw * .78, top - pw * .2, s, 1.5, .7, rng.choice((1, 2)))
    elif kind == "flat":
        box(c, x - .12 * s, top - .5 * s, pw + .24 * s, .62 * s, S.lt(wall, .3), 2, 2.4)
        ridge = (x, x + pw, top - .5 * s)
    else:
        rh, inset = slope * s, rng.uniform(.0, .5) * s
        p = [(x - o, top + .18 * s), (x + pw + o, top + .18 * s), (x + pw + o - inset, top - rh), (x - o + inset, top - rh)]
        if chim:
            chimney(c, x + pw * rng.choice((.2, .78)), top - rh + .1 * s, s, 1.15, .75, rng.choice((1, 2, 3)))
        tiles(c, p, roof, s, seed)
        line(c, (p[3], p[2]), S.lt(roof, .22), .2 * s); line(c, ((p[3][0], p[3][1] - .1 * s), (p[2][0], p[2][1] - .1 * s)), S.dk(roof, .4), 2)
        box(c, x - o - 2, top + .13 * s, pw + 2 * o + 4, .13 * s, CREAM, 2, 1.8)
        if dormer if dormer is not None else rng.random() < .55:
            for k in range(1 if w < 6 else 2):
                dx = x + pw * ((.5,), (.3, .7))[w >= 6][k]
                q, dy = .95 * s, top - rh * .22
                box(c, dx - q * .62, dy - q * 1.1, q * 1.24, q * 1.15, wall, 1, 2.2)
                pane(c, dx - q * .32, dy - q * .92, q * .64, q * .8, wins)
                poly(c, [(dx - q * .85, dy - q * 1.0), (dx + q * .85, dy - q * 1.0), (dx, dy - q * 1.75)], S.dk(roof, .12), 2.2)
        ridge = (p[3][0], p[2][0], p[3][1])
    return ridge


def clock_face(c, x, y, r, h=9, m=0, sec=None, glow=0.):
    """church clock: h, m = hands (floats allowed: 12.5 minutes)"""
    oval(c, x, y, r * 1.14, r * 1.14, GOLD, 3)
    with (lit() if glow else contextlib.nullcontext()):
        oval(c, x, y, r, r, "fff3cf" if glow else "fffaf0", 2.4)
        for k in range(12):
            a = k * tau / 12
            q = .74 if k % 3 == 0 else .82
            line(c, ((x + sin(a) * r * q, y - cos(a) * r * q), (x + sin(a) * r * .93, y - cos(a) * r * .93)), NAVY, r * (.085 if k % 3 == 0 else .045))
        for a, ln, wd in (((h % 12 + m / 60) * tau / 12, .5, .11), (m * tau / 60, .78, .075)):
            line(c, ((x - sin(a) * r * .14, y + cos(a) * r * .14), (x + sin(a) * r * ln, y - cos(a) * r * ln)), NAVY, r * wd)
        if sec is not None:
            a = sec * tau / 60
            line(c, ((x, y), (x + sin(a) * r * .82, y - cos(a) * r * .82)), "d8503c", r * .028)
    oval(c, x, y, r * .09, r * .09, GOLD, 1.6)


def church(c, x, y, s, tod="day", body=True, clock=None):
    """St. brick church tower, 24 m: cream corners, teal spire, vane. Returns dict(clock=(x, y, r), vane=(x, y), ledge=(x, y)) in px.
    clock = (h, m) paints the hands; leave None and call clock_face live."""
    w = 4.4 * s
    if body:                                             # nave to the right
        tiles(c, [(x + w * .3, y - 5.2 * s), (x + 13 * s, y - 5.2 * s), (x + 12.2 * s, y - 9.6 * s), (x + w * .3, y - 9.6 * s)], "748690", s, 5)
        box(c, x + w * .3, y - 5.2 * s, 12.2 * s, 5.2 * s, "e3a27c", 1, 2.4)
        for k in range(4):
            q = x + (4 + k * 2.6) * s
            c.new_path(); c.move_to(q - .5 * s, y - 1.2 * s); c.line_to(q - .5 * s, y - 3.4 * s); c.arc(q, y - 3.4 * s, .5 * s, pi, tau)
            c.line_to(q + .5 * s, y - 1.2 * s); c.close_path(); S.fin(c, "8cc4cc", 2)
    top = y - 16 * s
    box(c, x - w / 2, top, w, 16 * s, "d98d6c", 1, 2.6)
    rect(c, x + w * .28, top, w * .22 - 1, 16 * s, S.dk("d98d6c", .13), .8)
    if s > 9:
        rng = random.Random(4)
        for _ in range(int(46)):
            a, b = rng.uniform(-.4, .36) * w, rng.uniform(.4, 15.4) * s
            box(c, x + a, y - b, .42 * s, .2 * s, S.dk("d98d6c", rng.choice((.1, .16))), 1, 0)
    for d in (-1, 1):
        for k in range(8):
            q = (.6 if k % 2 else .42) * s
            box(c, x + (w / 2 - q if d > 0 else -w / 2), top + k * 2 * s, q, 1.05 * s, CREAM, 1, 1.4)
    for h in (15.7, 11.1, 6.4):
        box(c, x - w * .55, y - h * s - .16 * s, w * 1.1, .34 * s, CREAM, 2, 2)
    for d in (-.22, .22):                                # belfry
        q, b = x + d * w, y - 6.9 * s
        c.new_path(); c.move_to(q - .5 * s, b); c.line_to(q - .5 * s, b - 2.3 * s); c.arc(q, b - 2.3 * s, .5 * s, pi, tau)
        c.line_to(q + .5 * s, b); c.close_path(); S.fin(c, "38505c", 2)
        for k in range(4):
            line(c, ((q - .45 * s, b - (.4 + k * .55) * s), (q + .45 * s, b - (.4 + k * .55) * s)), "8f7a6a", .12 * s)
    c.new_path(); c.move_to(x - .75 * s, y); c.line_to(x - .75 * s, y - 1.9 * s); c.arc(x, y - 1.9 * s, .75 * s, pi, tau); c.line_to(x + .75 * s, y)
    c.close_path(); S.fin(c, TEAL, 2.2)
    spire = [(x - w * .58, top), (x + w * .58, top), (x + .2 * s, top - 7 * s), (x - .2 * s, top - 7 * s)]
    poly(c, spire, "4f9a92", 2.6)
    poly(c, [(x + w * .16, top), spire[1], spire[2], (x, top - 7 * s)], S.dk("4f9a92", .2), 0, .8, out=False)
    for k in (1, 2, 3, 4):
        u = k / 5
        a = w * .58 * (1 - u) + .2 * s * u
        line(c, ((x - a, top - 7 * s * u), (x + a, top - 7 * s * u)), S.dk("4f9a92", .28), max(1.2, .07 * s), .7)
    ck = (x, y - 13.4 * s, 1.55 * s)
    if clock:
        clock_face(c, *ck, *clock, glow=dark(tod))
    v = (x, top - 8.3 * s)
    line(c, ((x, top - 7 * s), (x, v[1] - .5 * s)), NAVY, max(2, .12 * s))
    oval(c, x, top - 7.2 * s, .2 * s, .2 * s, GOLD, 1.5)
    return dict(clock=ck, vane=v, ledge=(x + w * .55, y - 11.1 * s))


def vane(c, x, y, s, turn=0., bag=False, t=0.):
    """weather vane: gold cockerel on an arrow; turn = -1..1 (which way it points). bag = the school bag of c02_n5b hangs on it."""
    k = turn if abs(turn) > .12 else .12
    line(c, ((x - 1.1 * s * k, y), (x + 1.1 * s * k, y)), NAVY, .1 * s)
    poly(c, [(x + 1.5 * s * k, y), (x + 1.0 * s * k, y - .22 * s), (x + 1.0 * s * k, y + .22 * s)], GOLD, 2)
    poly(c, [(x - 1.1 * s * k, y), (x - 1.45 * s * k, y - .24 * s), (x - 1.45 * s * k, y + .24 * s)], GOLD, 2)
    b = [(-.75, -.95), (-.62, -.4), (-.2, -.16), (.3, -.2), (.55, -.5), (.62, -.95), (.8, -.98), (.62, -1.2), (.42, -1.12), (.28, -.72), (-.1, -.55), (-.4, -.62)]
    poly(c, [(x + a * k * s, y + q * s) for a, q in b], GOLD, 2)
    oval(c, x + .5 * k * s, y - 1.24 * s, .12 * s, .1 * s, "d8503c", 1.4)
    if bag:
        a = .16 * sin(t * 2.1)
        c.save(); c.translate(x - .95 * s * k, y); c.rotate(a)
        line(c, ((0, 0), (-.18 * s, .5 * s)), "7a3f34", .07 * s); line(c, ((0, 0), (.18 * s, .5 * s)), "7a3f34", .07 * s)
        box(c, -.48 * s, .42 * s, .96 * s, 1.05 * s, "e0563f", .2 * s, 2.6)
        box(c, -.34 * s, .86 * s, .68 * s, .48 * s, "f7c95e", .1 * s, 2.2)
        line(c, ((-.4 * s, .7 * s), (.4 * s, .7 * s)), "9c3a2c", .05 * s)
        oval(c, 0, 1.0 * s, .06 * s, .06 * s, WHITE, 1.2)
        c.restore()


def tree(c, x, y, h, s, seed=0, cols=("5f9f58", "86bd66", "46824a"), sway=0.):
    """leafy round tree, h metres"""
    rng = random.Random(seed)
    w = .055 * h * s
    S.shadow(c, x, y, h * .22 * s, .2)
    poly(c, [(x - w, y), (x + w, y), (x + w * .5, y - h * .55 * s), (x - w * .5, y - h * .55 * s)], "8f624a", 2.4)
    pts = []
    for _ in range(15):
        a, q = rng.uniform(0, tau), rng.random() ** .5
        pts.append((cos(a) * q * .27 * h, -.68 * h + sin(a) * q * .23 * h, rng.uniform(.1, .15) * h))
    for col, k, dx, dy in ((cols[2], 1.08, 0, .02), (cols[0], .96, -.01, -.01), (cols[1], .6, -.03, -.05)):
        for a, b, r in pts:
            oval(c, x + (a + dx * h) * s + sway * (-b / h) * s, y + (b + dy * h) * s, r * k * s, r * k * .92 * s, col, 2 if col == cols[2] else 0, out=col == cols[2])


def windows(c, wins, tod, on=.5, dark_=0., seed=1, dx=0., dy=0., late=()):
    """Honey light in the remembered windows. on = share that is lit; dark_ 0..1 = one after another they close (each a quick eyelid).
    late = indexes that stay on for ever."""
    if tod == "day":
        return
    rng = random.Random(seed)
    order = []
    for i, w in enumerate(wins):
        a, b, col = rng.random(), rng.random(), rng.choice((HONEY, "ffdf9a", "ffb95e", HONEY))
        if a < on or i in late:
            order.append((i, w, 2. if i in late else b, col))
    with lit():
        for i, (x, y, w, h), b, col in order:
            u = min(1., max(0., (dark_ * 1.08 - b * 1.0) / .06)) if b <= 1 else 0.           # 0 open .. 1 shut
            if u >= 1:
                continue
            x, y = x + dx, y + dy
            if not -200 < x < W + 200:
                continue
            hh = h * (1 - u)
            rect(c, x, y + (h - hh) / 2, w, hh, col)
            rect(c, x, y + (h - hh) / 2, w, hh * .4, "fff0b8", .5)
            m = max(1.2, w * .06)
            line(c, ((x + w / 2, y + (h - hh) / 2), (x + w / 2, y + (h + hh) / 2)), "a8672f", m)
            if hh > h * .6:
                line(c, ((x, y + h * .45), (x + w, y + h * .45)), "a8672f", m)
            if w > 16:
                c.save(); c.set_operator(cairo.OPERATOR_SCREEN); halo(c, x + w / 2, y + h / 2, w * 1.9, h * 1.5, "ffc060", .30 * (1 - u)); c.restore()


def quad_lights(c, quads, tod, on=.5, dark_=0., seed=1):
    """the same for windows seen in perspective: quads = [[4 points]]"""
    if tod == "day":
        return
    rng = random.Random(seed)
    with lit():
        for q in quads:
            a, b, col = rng.random(), rng.random(), rng.choice((HONEY, "ffdf9a", "ffb95e"))
            if a < on and dark_ * 1.08 < b + .03:
                poly(c, q, col, 0, out=False)
                m = [(q[0][i] + q[1][i]) / 2 for i in (0, 1)], [(q[2][i] + q[3][i]) / 2 for i in (0, 1)]
                line(c, m, "a8672f", max(1, abs(q[1][0] - q[0][0]) * .08))


def rain(c, t, k=1., x0=0, y0=0, w=W, h=H, floor=None, seed=0):
    """rain in front of everything; floor = (y0, y1): rings where the drops land"""
    rng = random.Random(seed)
    with lit():
        for i in range(int(190 * k)):
            z = rng.uniform(.5, 1.3)
            u = (rng.random() + t * 1.9 * z) % 1
            x, y = x0 + rng.random() * (w + 300) - 90 * u, y0 - 80 + u * (h + 160)
            line(c, ((x, y), (x - 9 * z, y + 62 * z)), "dcf0f2", 2.4 * z, .42)
        if floor:
            for i in range(int(46 * k)):
                p = rng.random()
                n = math.floor(t * 1.7 + p)
                u = (t * 1.7 + p) % 1
                q = random.Random(i * 77 + n)
                y = floor[0] + (floor[1] - floor[0]) * q.random()
                r = (6 + 26 * u) * (.5 + .8 * (y - floor[0]) / (floor[1] - floor[0]))
                c.save(); c.translate(x0 + q.random() * w, y); c.scale(1, .3); c.new_path(); c.arc(0, 0, r, 0, tau); c.restore()
                c.set_source_rgba(.86, .95, .96, .55 * (1 - u)); c.set_line_width(2.4); c.stroke()


def lamp_post(c, x, y, s, L=None, on=False, h=3.7):
    """old town lamp, s = px a metre at y; returns the lantern point"""
    S.shadow(c, x, y, .34 * s, .25)
    box(c, x - .15 * s, y - .5 * s, .3 * s, .5 * s, "2f5560", 5, 2.6)
    box(c, x - .055 * s, y - h * s, .11 * s, (h - .4) * s, "2f5560", 4, 2.6)
    line(c, ((x - .34 * s, y - (h - .55) * s), (x + .34 * s, y - (h - .55) * s)), "2f5560", .05 * s)
    b = y - h * s
    with (lit() if on else contextlib.nullcontext()):
        poly(c, [(x - .16 * s, b), (x + .16 * s, b), (x + .25 * s, b - .5 * s), (x - .25 * s, b - .5 * s)], "ffe9a8" if on else "e8f2ea", 2.6)
    poly(c, [(x - .31 * s, b - .5 * s), (x + .31 * s, b - .5 * s), (x, b - .78 * s)], "2f5560", 2.6)
    oval(c, x, b - .82 * s, .06 * s, .06 * s, GOLD, 1.8)
    return x, b - .25 * s


# ------------------------------------------------------------------ the painter
def _surf(im):
    a = np.asarray(im.convert("RGBa"))[..., [2, 1, 0, 3]].copy()
    return cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4)


@lru_cache(maxsize=4)
def _vig(k):
    return _surf(R._vig(k))


class Scene:
    """Keep ONE per shot. sc = Scene("street:night"); sc.draw(c, t, movers=[(feet_y, fn(c))], extra=dict(dark=.4)).
    movers are sorted by feet_y against furniture; use a bigger or smaller sort key for somebody in the air."""
    def __init__(self, key):
        self.key = resolve(key)
        self.name, self.tod, self.var, self.flags = S.parse(self.key)[:4]
        self.dir, self.meta = R._meta(self.key)
        self._s, self.lz = {}, dict(self.meta["lz"])

    def blit(self, c, k, dx=0., dy=0.):
        q = self._s.get(k)
        if q is None:
            im = Image.open(self.dir / f"{k}.png").convert("RGBA")
            bb = im.getbbox() or (0, 0, 1, 1)
            q = self._s[k] = (_surf(im.crop(bb)), bb[0], bb[1])
        c.set_source_surface(q[0], q[1] + dx, q[2] + dy); c.paint()

    def _vis(self, k, on, hide):
        return k in on or (k not in hide and self.flags.get(k, k not in self.meta["off"]))

    def draw(self, c, t=0., movers=(), on=(), hide=(), wind=14., extra=None, vig=True):
        order, under = self.meta["order"], self.meta["under"]
        o = {**dict(key=self.key, tod=self.tod, var=self.var, flags=self.flags, t=t), **(extra or {})}

        def go(f):
            with graded(hour(self.name, self.tod)):
                f(c, t, o)
        alive = [(b, f) for b, f, v in LIVE.get(self.name, ()) if v in ("*", self.var) and f.__name__ not in hide]
        alive = [((b(o) if callable(b) else b), f) for b, f in alive]
        self.blit(c, "sky")
        if "clouds" in order:
            dx = t * wind % W
            self.blit(c, "clouds", dx)
            if dx:
                self.blit(c, "clouds", dx - W)
        self.blit(c, "farfg")
        for k in order:
            if k in under and self._vis(k, on, hide):
                self.blit(c, k)
        for b, f in alive:
            if b == "under":
                go(f)
        self.blit(c, "mid")
        special = ("sky", "clouds", "farfg", "mid", "near")
        over = [k for k in order if k not in special and k not in under and not k.startswith("front_") and self._vis(k, on, hide)]
        items = [(int(k[6:]), 2, "blit", k) for k in order if k.startswith("front_") and k not in hide]
        items += [(self.lz[k], 0, "blit", k) for k in over if k in self.lz]
        items += [(b, .5, "live", f) for b, f in alive if not isinstance(b, (str, type(None)))] + [(q[0], 1, "man", q[1]) for q in movers]
        for y, _, kind, f in sorted(items, key=lambda q: q[:2]):
            self.blit(c, f) if kind == "blit" else go(f) if kind == "live" else f(c)
        for k in over:
            if k not in self.lz:
                self.blit(c, k)
        for b, f in alive:
            if b == "over":
                go(f)
        if "near" in order:
            self.blit(c, "near")
        if vig:
            c.set_source_surface(_vig(.18 if self.tod in ("day", "sunrise") else .42)); c.paint()


def picture(key, t=0., box=(0, 0, W, H), width=1600, **kw):
    """PIL picture of a crop (x, y, w, h) of the plate, as the film camera sees it; box may be a framing name."""
    sc = key if isinstance(key, Scene) else Scene(key)
    x, y, w, h = SL.framings(sc.key)[box] if isinstance(box, str) else box
    z = width / w
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, width, round(h * z))
    c = cairo.Context(sf); c.scale(z, z); c.translate(-x, -y)
    sc.draw(c, t, **kw)
    sf.flush()
    a = np.ndarray((sf.get_height(), sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :width]
    return Image.fromarray(a[..., 2::-1].copy(), "RGB")


@lru_cache(maxsize=2)
def bake(key):
    """RGB plate 2400 x 1350 (filmkit contract). Live things stand at time 0: a shot that wants them moving draws Scene itself."""
    return picture(key, width=W)
