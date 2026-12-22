"""No Look, festival family: painter, sloped camera and shared pieces. Films use nl_fest.py (this file is imported by it).

Fest(key).draw(c, t, crowd=cues, movers=[(feet_y, fn(c))], ...)     # c in plate pixels 2400 x 1350, under any camera
key = "festival:night+ots" (storyboard name) or "nl_fest_ots:night". Metres: x right, z away from the lens, h above the local ground."""
import hashlib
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
        sys.path.append(str(_p))
import la_core as S
import la_nature as N
import la_props as K
import sets_engine as R
import sets_lib as SL
from la_core import W, H, INK, rect, poly, oval, line, grad, halo, label, lt, dk, hexmix

I = S.I
TAU = math.tau
CORAL, TURQ, GOLD, CREAM, NAVY = "f0705c", "2fb8ae", "f4b942", "fff1d6", "22304a"
BERRY, LEAF, PLUM, SAND, WOOD, STONE = "c8457a", "7fb65a", "7d5aa6", "f0d9ae", "b57a4a", "d9c6a4"
ALIAS = dict(festival="nl_fest_wide", lawn="nl_fest_lawn", tower_air="nl_fest_tower")
VIEWS = {("festival", v): f"nl_fest_{v}" for v in ("wide", "ots", "low", "aerial", "mic", "field")}
VIEWS.update({("lawn", "tent"): "nl_fest_tent", ("lawn", "stand"): "nl_fest_stand"})


def resolve(key):
    """storyboard key -> library key: festival:night+ots -> nl_fest_ots:night. tod defaults to night."""
    base, *opts = key.split("+")
    name, _, tod = base.partition(":")
    if name in ALIAS:
        real = ALIAS[name]
        for o in list(opts):
            if (name, o) in VIEWS:
                real = VIEWS[name, o]; opts.remove(o)
        name = real
    return "+".join([f"{name}:{tod or 'night'}"] + opts)


# ------------------------------------------------------------------ camera with a hill
class HillCam(R.Cam):
    """R.Cam whose ground has a height g(z) in metres: every la_props helper follows the hill."""
    def __init__(self, yv, eye, foc, vx=1200, g=None):
        super().__init__(yv, eye, foc, vx)
        self.g = g or (lambda z: 0.)

    def pt(self, xm, hm, z, *_):
        p = self.foc / z
        return self.vx + xm * p, self.yv + p * (self.eye - hm - self.g(z))

    def zy(self, z, *_):
        return self.pt(0, 0, z)[1]


CAM, MARK_H = {}, {}                                  # MARK_H: marks of that view stand this high (stage boards)


def view(name, cam, stand, floor=None, blocks=(), framings=None, seats=None, info="", mark_h=0., **kw):
    """register a view: marks in metres + painter fn(L, c, tod) (c = far layer). Colours are graded by the engine (night_k),
    everything that shines is painted in L.post."""
    CAM[name] = cam
    MARK_H[name] = mark_h
    R.register(name, R.Cam(cam.yv, cam.eye - mark_h, cam.foc, cam.vx) if mark_h else cam, stand, floor or [R.box_floor(9, 1.2, 12)], blocks, seats, framings=framings or {}, **kw)

    def wrap(fn):
        @R.stage(name, tod="night", info=info or (fn.__doc__ or name))
        def paint(L, o):
            L.night_k, L.name_ = .56, name
            with cam.on():
                fn(L, L.ctx["far"], L.tod)
        R.MODULE[name] = sys.modules[fn.__module__].__file__             # an edit of the view's own file bakes it again
        return fn
    return wrap


def lit(L, fn):
    """fn() runs after the night grade, under the camera of now: lamps, screens, bulbs keep their colour"""
    now = {k: getattr(K, k) for k in ("pt", "pz", "zy", "yz", "EYE")}

    def go(L_):
        old = {k: getattr(K, k) for k in now}
        for k, v in now.items():
            setattr(K, k, v)
        try:
            fn()
        finally:
            for k, v in old.items():
                setattr(K, k, v)
    L.post.append(go)


def cam(key):
    return CAM[resolve(key).split(":")[0]]


def at(key, x, z=None, h=0.):
    """dict(x, floor, scale) for M.draw / K.draw / A.pair: at(key, "mic") = a mark, at(key, xm, z, h) = metres"""
    import la_cast as C
    if isinstance(x, str):
        n = resolve(key).split(":")[0]; x, z = S.MARKS[n]["world"][x]; h += MARK_H[n]
    q = cam(key)
    u, v = q.pt(x, h, z)
    return dict(x=u, floor=v, scale=q.pz(z) / C.PPM)


def grade_rgb(tod):
    """(multiply, add) for things painted live, close to the engine's grade of the plate"""
    return {"night": ((.70, .70, .84), (.035, .035, .085)), "dusk": ((1., .87, .82), (.030, .008, .015))}.get(tod, ((1, 1, 1), (0, 0, 0)))


def gc(col, tod, k=1.):
    """hex colour in the light of `tod`"""
    m, a = grade_rgb(tod)
    r = I.C(col) if not isinstance(col, tuple) else col
    return "%02x%02x%02x" % tuple(int(255 * max(0, min(1, v * (1 + (mm - 1) * k) + aa * k))) for v, mm, aa in zip(r, m, a))


# ------------------------------------------------------------------ balloons
def env(u):
    """radius of the envelope (1 = widest) at height u: 0 mouth .. 1 crown"""
    if u < .58:
        return .15 + .85 * math.sin(u / .58 * math.pi / 2) ** 1.12
    s = (u - .58) / .42
    return math.sqrt(max(0., 1 - s * s))


# body, second colour, pattern. Coral belongs to Rosie's balloon only.
DESIGNS = [(GOLD, CREAM, "gore"), (TURQ, CREAM, "zig"), (BERRY, GOLD, "band"), (LEAF, CREAM, "gore"), (PLUM, GOLD, "star"), (CREAM, TURQ, "gore"),
           (TURQ, GOLD, "band"), (GOLD, BERRY, "zig"), (CREAM, BERRY, "band"), (PLUM, CREAM, "gore")]


def balloon(c, x, y, m, design=0, tod="day", burn=0., rip=0., t=0., rosie=False, basket=True, sag=0., lean=0.):
    """hot-air balloon 16.5 m high, 11 m wide. (x, y) = bottom of the basket, m = px per metre. rosie = the coral one with the turquoise band.
    burn 0..1 lights it from inside; rip 0..1 = the torn side, its edge flaps with t; sag = the cloth goes soft."""
    body, second, pat = (CORAL, "ff9a78", "gore") if rosie else DESIGNS[design % len(DESIGNS)]
    q = lambda col, k=1.: hexmix(gc(col, tod, k), col, .75 * burn) if tod != "day" else col
    R0, y0, hh = 5.5 * m, y - 3.1 * m, 13.4 * m * (1 - .10 * sag)
    c.save()
    c.translate(x, y); c.rotate(lean); c.translate(-x, -y)

    def wob(u, s):
        return 1 + sag * (.05 * math.sin(9 * u + s * 2 + t * 3.1) - .16 * max(0, u - .55))

    def side(s, k=1.):
        return [(x + s * k * R0 * env(i / 36) * wob(i / 36, s), y0 - hh * i / 36) for i in range(37)]
    hull = side(-1) + side(1)[::-1]
    lw = max(1., .07 * m)
    ink = dk(q(body), .45)

    def path(p):
        c.new_path()
        for v in p:
            c.line_to(*v)
        c.close_path()
    path(hull); c.set_source_rgb(*I.C(q(body))); c.fill()
    c.save(); path(hull); c.clip()
    ks = [math.sin(a * math.pi / 180) for a in (-90, -64, -38, -13, 13, 38, 64, 90)]
    if pat == "gore":
        for i in range(1, 7, 2):
            path(side(1, ks[i]) + side(1, ks[i + 1])[::-1]); c.set_source_rgb(*I.C(q(second))); c.fill()
    elif pat == "band":
        for a, b in ((.36, .50), (.70, .80)):
            rect(c, x - R0 * 1.1, y0 - hh * b, 2.2 * R0, hh * (b - a), q(second))
    elif pat == "zig":
        for a, col in ((.38, second), (.60, second)):
            top = [(x + R0 * (i / 6 - 1), y0 - hh * (a + (.10 if i % 2 else .20))) for i in range(13)]
            path(top + [(px, py + hh * .10) for px, py in top[::-1]]); c.set_source_rgb(*I.C(q(col))); c.fill()
    elif pat == "star":
        R.star(c, x, y0 - hh * .60, R0 * .46, q(second), lw)
        rect(c, x - R0 * 1.1, y0 - hh * .30, 2.2 * R0, hh * .07, q(second))
    if rosie:                                                       # THE turquoise band
        for a, b, col in ((.40, .56, TURQ), (.40, .415, CREAM), (.545, .56, CREAM)):
            n = 24
            up = [(x + R0 * 1.1 * (2 * i / n - 1), y0 - hh * b + .5 * m * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]
            dn = [(x + R0 * 1.1 * (2 * i / n - 1), y0 - hh * a + .5 * m * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]
            path(up + dn[::-1]); c.set_source_rgb(*I.C(q(col))); c.fill()
    for k in ks[1:-1]:                                              # seams
        c.new_path()
        for v in side(1, k):
            c.line_to(*v)
        c.set_source_rgba(*I.C(ink), .38); c.set_line_width(max(.7, .035 * m)); c.stroke()
    g = cairo.LinearGradient(x - R0, 0, x + R0, 0)                  # round: shade on one side, light on the other
    g.add_color_stop_rgba(0, 1, 1, 1, .20); g.add_color_stop_rgba(.35, 1, 1, 1, .05); g.add_color_stop_rgba(.62, .05, .03, .16, .04); g.add_color_stop_rgba(1, .05, .03, .16, .36)
    c.set_source(g); c.paint()
    if burn > 0:
        g = cairo.RadialGradient(x, y0 - hh * .12, 0, x, y0 - hh * .12, hh * .85)
        g.add_color_stop_rgba(0, 1, .93, .62, .85 * burn); g.add_color_stop_rgba(.35, 1, .78, .40, .42 * burn); g.add_color_stop_rgba(1, 1, .5, .3, 0)
        c.set_source(g); c.paint()
    if rip > 0:                                                     # a long split from the crown down the right side: dark inside, cloth edges
        rng = random.Random(4)
        n = 12
        mid = [(x + R0 * (.10 + .50 * i / n), y0 - hh * (.97 - .60 * i / n)) for i in range(n + 1)]
        wd = [rip * 1.75 * m * math.sin(math.pi * (.06 + .90 * i / n)) for i in range(n + 1)]
        a = [(p[0] - w * rng.uniform(.7, 1.1), p[1] - .25 * w) for p, w in zip(mid, wd)]
        b = [(p[0] + w * rng.uniform(.8, 1.2), p[1] + .25 * w) for p, w in zip(mid, wd)]
        path(a + b[::-1]); c.set_source_rgb(*I.C(q("5d2338"))); c.fill_preserve(); c.set_source_rgb(*I.C(ink)); c.set_line_width(lw); c.stroke()
        for i in range(1, n - 1, 2):                                # loose rags along the edge
            f = m * rip * (.9 + .5 * math.sin(t * 7 + i * 1.7))
            for e, s in ((a, -1), (b, 1)):
                p0, p1 = e[i], e[i + 1]
                path([p0, p1, ((p0[0] + p1[0]) / 2 + s * f * .9, (p0[1] + p1[1]) / 2 - f * .5)])
                c.set_source_rgb(*I.C(q("ff9a78"))); c.fill_preserve(); c.set_source_rgb(*I.C(ink)); c.set_line_width(lw * .7); c.stroke()
    c.restore()
    path(hull); c.set_source_rgb(*I.C(ink)); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    if basket:
        rope = q("6a4a3a")
        for s in (-1, -.4, .4, 1):
            line(c, ((x + s * .15 * R0, y0), (x + s * .72 * m, y - 1.15 * m)), rope, max(.8, .045 * m))
        if burn > .05:
            f = burn * (1 + .18 * math.sin(t * 23))
            halo(c, x, y0 - .2 * m, 2.6 * m, 2.4 * m, "ffb050", .7 * burn)
            for w, h, col in ((.34, 1.9, "ff9a3a"), (.19, 1.25, "fff0b0")):
                path([(x - w * m, y - 2.2 * m), (x, y - (2.2 + h * f) * m), (x + w * m, y - 2.2 * m)]); c.set_source_rgb(*I.C(col)); c.fill()
        rect(c, x - .22 * m, y - 2.3 * m, .44 * m, .22 * m, q("5a5f6e"))
        S.box(c, x - .82 * m, y - 1.15 * m, 1.64 * m, 1.15 * m, q("bf8450"), .14 * m, lw * .8)
        for i in range(1, 4):
            line(c, ((x - .76 * m, y - 1.15 * m + i * .28 * m), (x + .76 * m, y - 1.15 * m + i * .28 * m)), q("8a5638"), max(.7, .05 * m))
        S.box(c, x - .92 * m, y - 1.25 * m, 1.84 * m, .22 * m, q("8a5638"), .09 * m, lw * .8)
    c.restore()


_PIC = {}


def pic(key, w, h, ax, ay, fn):
    """fn(c) painted once on a surface of w x h px with its anchor at (ax, ay)"""
    if key not in _PIC:
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, max(1, int(w) + 2), max(1, int(h) + 2))
        g = cairo.Context(sf); g.translate(ax, ay); fn(g)
        if len(_PIC) > 160:
            _PIC.pop(next(iter(_PIC)))
        _PIC[key] = sf, ax, ay
    return _PIC[key]


def stamp(c, q, x, y, s=1., rot=0., a=1.):
    sf, ax, ay = q
    c.save(); c.translate(x, y)
    if rot:
        c.rotate(rot)
    c.scale(s, s); c.set_source_surface(sf, -ax, -ay); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(a); c.restore()


def zoom(c):
    a, b = c.user_to_device_distance(1, 0)
    return max(.2, math.hypot(a, b))


def fleet(c, t, spots, tod, seed=0, wind=.0):
    """many balloons cheaply: spots = [(x, y, m, design)]; cached pictures that bob, sway and light up one after another (burner)"""
    z = zoom(c)
    for i, (x, y, m, d) in enumerate(sorted(spots, key=lambda q: q[2])):
        ph = (i * 2.399 + seed) % TAU
        x += wind * t * m * .25 + .10 * m * math.sin(.31 * t + ph * 2)
        y += .22 * m * math.sin(.42 * t + ph)
        mm = 1.25 ** math.ceil(math.log(max(2., m * z), 1.25))
        b = max(0., math.sin(.55 * t + ph * 3)) ** 3 if tod != "day" else 0.
        for lv, al in ((0, 1.), (1, b)):
            if al < .02:
                continue
            q = pic(("bal", d, round(mm, 1), tod, lv), 12 * mm, 17.2 * mm, 6 * mm, 16.9 * mm, lambda g: balloon(g, 0, 0, mm, d, tod, burn=.22 if tod != "day" and not lv else lv * .95))
            stamp(c, q, x, y, m / mm, .035 * math.sin(.36 * t + ph), al)


# ------------------------------------------------------------------ light
def glow(c, x, y, r, col="ffd98a", a=.6):
    q = pic(("glow", col), 128, 128, 64, 64, lambda g: halo(g, 0, 0, 63, 63, col, 1.))
    c.save(); c.set_operator(cairo.OPERATOR_SCREEN); stamp(c, q, x, y, r / 63, 0, a); c.restore()


BULB = ("ffd86b", "ff9a78", "7fe0d2", "fff4dc")


def bulbs(c, p0, p1, sag, n, r, tod, seed=0, wire="2b2a3a"):
    """one string of lights in px"""
    pts = [(p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u + sag * 4 * u * (1 - u)) for u in (i / (2 * n) for i in range(2 * n + 1))]
    line(c, pts, wire, max(1., r * .28))
    for i, (x, y) in enumerate(pts[1::2]):
        col = BULB[(i + seed) % 4]
        if tod != "day":
            glow(c, x, y + r, r * (6. if tod == "night" else 4), col, .55 if tod == "night" else .4)
        oval(c, x, y + r, r, r * 1.2, col, max(.6, r * .16))
        oval(c, x - r * .2, y + r * .7, r * .45, r * .5, "fffdf0", 0, .9, out=False)


def strings(L, layer, masts, tod, hm=6.2, sag=1.1, per=9, links=None, seed=0):
    """masts = [(xm, z)] with a lamp, strings of bulbs from mast to mast (links = index pairs, default neighbours)"""
    c = L.ctx[layer]
    for x, z in masts:
        u, v = K.pt(x, 0, z); p = K.pz(z)
        line(c, ((u, v), (u, v - hm * p)), "5a4a52", max(1.6, .11 * p)); oval(c, u, v - hm * p, .11 * p, .11 * p, GOLD, 1)

    def go():
        for j, (a, b) in enumerate(links or [(i, i + 1) for i in range(len(masts) - 1)]):
            (x0, z0), (x1, z1) = masts[a], masts[b]
            p = (K.pz(z0) + K.pz(z1)) / 2
            q0, q1 = K.pt(x0, hm - .1, z0), K.pt(x1, hm - .1, z1)
            bulbs(c, q0, q1, sag * p, per, max(1.6, .085 * p), tod, seed + j)
    lit(L, go)


# ------------------------------------------------------------------ painter
def _surf(im):
    a = np.asarray(im).astype(np.uint16); al = a[..., 3:4]
    out = np.empty(a.shape, np.uint8, "C")
    out[..., :3] = (a[..., 2::-1] * al + 127) // 255; out[..., 3] = a[..., 3]
    return cairo.ImageSurface.create_for_data(bytearray(out.tobytes()), cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4)


SEAS, _SEA = {}, {}                                    # set -> function that builds its crowd
LIVE = {}                                              # set -> [(base, fn(c, t, o))]; base = "sky" behind the far layer, "under", a floor y, "over"


def live(name, base):
    def wrap(fn):
        LIVE.setdefault(name, []).append((base, fn))
        return fn
    return wrap


@lru_cache(maxsize=None)
def _parts():
    return hashlib.sha1(b"".join((HERE / f).read_bytes() for f in ("nl_fest_core.py", "nl_fest_parts.py"))).hexdigest()


class Fest:
    """One per shot (get() keeps the last two)."""
    def __init__(self, key):
        self.key = resolve(key)
        self.name, self.tod, self.var, self.flags = S.parse(self.key)[:4]
        d = R._dir(self.key, None); mark = d / "parts.txt"               # shared pieces changed: this plate is baked again
        if (d / "meta.json").exists() and (not mark.exists() or mark.read_text() != _parts()):
            (d / "meta.json").unlink(missing_ok=True)
        self.dir, self.meta = R._meta(self.key)
        mark.write_text(_parts())
        self.cam = CAM[self.name]
        self._s = {}

    def sea(self):
        """the crowd of this view (nl_fest_crowd.Sea) or None"""
        if self.name not in _SEA:
            _SEA[self.name] = SEAS[self.name]() if self.name in SEAS else None
        return _SEA[self.name]

    def surf(self, k):
        if k not in self._s:
            im = Image.open(self.dir / f"{k}.png").convert("RGBA")
            bb = im.getbbox() or (0, 0, 1, 1)
            self._s[k] = _surf(im.crop(bb)), bb[0], bb[1]
        return self._s[k]

    def blit(self, c, k, dx=0., dy=0.):
        sf, x, y = self.surf(k)
        a, b, a1, b1 = c.clip_extents()
        if x + dx > a1 or y + dy > b1 or x + dx + sf.get_width() < a or y + dy + sf.get_height() < b:
            return
        c.set_source_surface(sf, x + dx, y + dy); c.paint()

    def draw(self, c, t=0., crowd=None, movers=(), on=(), hide=(), wind=10., vignette=True, **o):
        """crowd = state name, cues or None (= "look"); movers = [(feet_y, fn(c))] people and things of the shot, sorted by floor line;
        on / hide = optional layers; o = extras for the live painters of the view (torn=, burn=, screen= ...), see nl_fest.INFO."""
        order, under = self.meta["order"], self.meta["under"]
        o = dict(o, key=self.key, tod=self.tod, var=self.var, crowd=crowd, on=on, hide=hide, fest=self, wind=o.get("gust"))
        vis = lambda k: k in on or (k not in hide and self.flags.get(k, k not in self.meta["off"]))
        alive = LIVE.get(self.name, ())
        self.blit(c, "sky")
        if "clouds" in order:
            dx = t * wind % W
            self.blit(c, "clouds", dx); self.blit(c, "clouds", dx - W)
        for b, f in alive:
            if b == "sky":
                f(c, t, o)
        self.blit(c, "farfg")
        for k in order:
            if k in under and vis(k):
                self.blit(c, k)
        for b, f in alive:
            if b == "under":
                f(c, t, o)
        self.blit(c, "mid")
        special = ("sky", "clouds", "farfg", "mid", "near")
        lz = self.meta["lz"]
        over = [k for k in order if k not in special and k not in under and not k.startswith("front_") and vis(k)]
        items = [(int(k[6:]), 2, k) for k in order if k.startswith("front_") and k not in hide] + [(lz[k], 0, k) for k in over if k in lz]
        items += [(b, 1, lambda c, f=f: f(c, t, o)) for b, f in alive if not isinstance(b, str)] + [(y, 1.5, f) for y, f in movers]
        sea = self.sea()
        if sea and crowd != "none":
            items += [(y, 1, lambda c, f=f: f()) for y, f in sea.items(c, t, crowd or "look", self.tod, wind=o.get("gust"), solo=o.get("solo", ()), skip=o.get("skip", ()))]
        for y, _, f in sorted(items, key=lambda q: q[:2]):
            self.blit(c, f) if isinstance(f, str) else f(c)
        for k in over:
            if k not in lz:
                self.blit(c, k)
        for b, f in alive:
            if b == "over":
                f(c, t, o)
        if "near" in order:
            self.blit(c, "near")
        if vignette:
            k = .2 if self.tod == "day" else .42
            c.set_source_surface(_vig(k)); c.paint()


_V, _GET = {}, {}


def _vig(k):
    if k not in _V:
        _V[k] = _surf(R._vig(k))
    return _V[k]


def get(key):
    key = resolve(key)
    if key not in _GET:
        while len(_GET) > 1:
            _GET.pop(next(iter(_GET)))
        _GET[key] = Fest(key)
    return _GET[key]


def picture(key, t=0., box=(0, 0, W, H), width=1600, **kw):
    """PIL picture of a crop (x, y, w, h) of the plate, as the film camera sees it"""
    x, y, w, h = box
    z = width / w
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, width, round(h * z))
    c = cairo.Context(sf); c.scale(z, z); c.translate(-x, -y)
    get(key).draw(c, t, **kw)
    sf.flush()
    a = np.ndarray((sf.get_height(), sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :width]
    return Image.fromarray(a[..., 2::-1].copy(), "RGB")


def bake(key):
    """RGB plate 2400 x 1350 for filmkit (balloons and crowd at t = 0)"""
    return picture(key, width=W)
