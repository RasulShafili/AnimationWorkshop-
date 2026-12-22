"""Last Place: the world that can stop. One painter for every place of the film (own lp_* sets and library sets).

    import lp_sets, lp_world as LP
    clock = LP.Clock(stop=[(1.2, 4.0)])                 # the world stands from 1.2 s to 4.0 s of the shot (None = until the end)
    sc = LP.Scene("square:stop")                        # storyboard name, or any library key ("city_street:night+stop")
    sc.draw(c, t, clock, still=crowd.items(clock.wt(t)), movers=[(y, lambda c: M.draw(c, "jog", "BEN", x, y, t, 1, s))])

still  = [(feet_y, fn(c))] things that BELONG to the world: they go violet with it. Give them WORLD time: clock.wt(t).
movers = [(feet_y, fn(c))] Ben / Rosie: always full colour, sorted by depth between the furniture and the still people.
The colour snap (a ring that runs out in .3 s) needs nothing else: both pictures share one world time, so nothing jumps.
Everything alive in a set (fountain, flags, glass, smoke, birds) is a LIVE painter on world time: it hangs by itself.
bake(key) -> RGB plate for filmkit. Marks: LP.stand / seat / ppm / marks / camera take the same keys."""
import math
import sys
from pathlib import Path

import cairo
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
for _p in (HERE.parent / "ifn", HERE.parent / "lib_anime", HERE):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
import la_core as S
import sets_engine as R
import sets_lib as SL
import la_fx as fx
import la_fx_extra as XF
from la_core import W, H

ALIAS = dict(arena_gate="lp_gate", arena="lp_arena", arena_stand="lp_stand", track="lp_track", street="lp_street", aerial="lp_aerial", square="lp_square", bank="lp_bank",
             pool="lp_pool", tower="lp_tower", classroom="classroom+board", hall="lp_hall", hill="lp_hill", balcony="lp_balcony",
             warehouse="lp_warehouse", sickroom="hospital_room")
STOP_TOD = dict(lp_arena="night", lp_stand="night", lp_hall="night", lp_warehouse="night")          # tod of "name:stop" (else day)
LIVE = {}                                              # set -> [(base_y | "under" | "over", fn(c, wt, o))]; o = dict(key tod var flags t stop)
SNAP = .30


BOB = {}                                               # set -> {layer: (px, Hz, phase)}: baked crowds that breathe on world time; extra=dict(bob=2.) = wilder


def live(name, base):
    """@live("lp_square", y): paints on world time at that floor row ("under" = behind the middle layer, "over" = in front of all)."""
    def wrap(fn):
        LIVE.setdefault(name, []).append((base, fn))
        return fn
    return wrap


def resolve(key):
    """storyboard or library key -> (library key, stopped?)"""
    base, *opts = key.split("+")
    name, _, tod = base.partition(":")
    stop = tod == "stop" or "stop" in opts
    opts = [o for o in opts if o != "stop"]
    name, *more = ALIAS.get(name, name).split("+")
    if tod in ("stop", ""):
        tod = STOP_TOD.get(name) or S.DEFAULT_TOD.get(name, "day")
    return "+".join([f"{name}:{tod}"] + more + [opt for opt in opts if opt not in more]), stop


def _k(fn):
    return lambda key, *a, **kw: fn(resolve(key)[0], *a, **kw)


marks, stand, seat, ppm, hs_at, camera, framings = map(_k, (SL.marks, SL.stand, SL.seat, SL.ppm, SL.hs_at, SL.camera, SL.framings))


def cam(key):
    return R.cam_of(resolve(key)[0])


def pt(key, xm, z, h=0.):
    """screen point of (metres right of the middle, metres from the lens, metres above the floor)"""
    return cam(key).pt(xm, h, z)


def on_floor(key, x, y):
    """x, floor, scale for M.draw / A.pair"""
    import la_cast as C
    return dict(x=x, floor=y, scale=ppm(key, y) / C.PPM)


def at3(key, xm, z, h=0.):
    """x, floor, scale of somebody who stands h metres above the floor (steps of a stand, a box, a kerb)"""
    import la_cast as C
    x, y = pt(key, xm, z, h)
    return dict(x=x, floor=y, scale=cam(key).pz(z) / C.PPM)


HIGH = {}                                              # "set+variant" -> {name: (xm, z, h of the step, face)}: seats and stands above the floor


def high(key, name):
    """dict(x, floor, scale, seat=(x, hip y)) of a raised place, for M.draw(c, "sofa", who, **...) ; leave seat out for a standing move"""
    n, _, v = S.parse(resolve(key)[0])[:3]
    xm, z, h = HIGH[n + ("+" + v if v else "")][name][:3]
    q = at3(key, xm, z, h)
    return dict(q, seat=(q["x"], pt(key, xm, z, h + .265)[1]))


def at(key, name):
    """the same for a named stand: M.draw(c, "jog", "BEN", t=t, d=1, **LP.at("track", "lane8"))"""
    s = stand(key, name)
    return on_floor(key, s["x"], s["y"])


# ------------------------------------------------------------------ time
class Clock:
    """World time. stop = [(from, to)] in shot seconds, to=None: until the end; from <= 0: stopped before the shot starts.
    flicker = [(t, length)]: his legs give up, the world jerks on for a moment (c06_n3)."""
    def __init__(self, stop=(), flicker=()):
        ev = []
        for a, b in stop:
            b = 1e9 if b is None else b
            for f, ln in sorted(flicker):
                if a < f < b:
                    ev.append((a, f)); a = f + ln
            ev.append((a, b))
        self.stops = ev

    def wt(self, t):
        """world seconds at shot second t (a stopped world does not count)"""
        return t - sum(max(0., min(t, b) - max(0., a)) for a, b in self.stops if a < t)

    def stopped(self, t):
        return any(a <= t < b for a, b in self.stops)

    def snap(self, t):
        """(now stopped?, 0..1 progress of the last snap)"""
        now = self.stopped(t)
        last = max([q for a, b in self.stops for q in (a, b) if 0 < q <= t], default=None)
        return now, 1. if last is None else min(1., (t - last) / SNAP)


ALWAYS = Clock([(-1, None)])
NEVER = Clock()


# ------------------------------------------------------------------ the painter
def _surf(im):
    a = np.asarray(im).astype(np.uint16)
    al = a[..., 3:4]
    out = np.empty(a.shape, np.uint8, "C")
    out[..., :3] = (a[..., 2::-1] * al + 127) // 255
    out[..., 3] = a[..., 3]
    sf = cairo.ImageSurface.create_for_data(bytearray(out.tobytes()), cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4)
    return sf


class Scene:
    """Keep ONE per shot (about 60-150 MB of layers); drop it when the shot changes."""
    def __init__(self, key):
        self.key, self.stop = resolve(key)
        self.name, self.tod, self.var, self.flags = S.parse(self.key)[:4]
        self.dir, self.meta = R._meta(self.key)
        self._s = {}
        self.lz = dict(self.meta["lz"])

    def surf(self, k, stop):
        """(surface, x, y) of a layer cut to its ink; the stopped one is graded once"""
        q = self._s.get((k, stop))
        if q is None:
            if stop:
                sf, x, y = self.surf(k, False)
                g = cairo.ImageSurface(cairo.FORMAT_ARGB32, sf.get_width(), sf.get_height())
                XF.tint(cairo.Context(g), lambda c: (c.set_source_surface(sf, 0, 0), c.paint()))
                q = g, x, y
                if self.lone:
                    self._s.pop((k, False), None)
            else:
                im = Image.open(self.dir / f"{k}.png").convert("RGBA")
                bb = im.getbbox() or (0, 0, 1, 1)
                q = _surf(im.crop(bb)), bb[0], bb[1]
            self._s[k, stop] = q
        return q

    lone = True                                        # stopped shot: the colour copies are not kept

    def blit(self, c, k, stop, dx=0., dy=0.):
        sf, x, y = self.surf(k, stop)
        c.set_source_surface(sf, x + dx, y + dy); c.paint()

    def _vis(self, k, on, hide):
        return k in on or (k not in hide and self.flags.get(k, k not in self.meta["off"]))

    def one(self, c, t, wt, stop, still, movers, on, hide, wind, extra):
        """the whole picture in one state of the world"""
        order, under = self.meta["order"], self.meta["under"]
        tint = (lambda fn: XF.tint(c, fn)) if stop else (lambda fn: fn(c))
        o = {**dict(key=self.key, tod=self.tod, var=self.var, flags=self.flags, t=t, stop=stop), **(extra or {})}
        alive = [(b, (lambda c, f=f: f(c, wt, o))) for b, f in LIVE.get(self.name, ())]
        self.blit(c, "sky", stop)
        if "clouds" in order:
            dx = wt * wind % W
            self.blit(c, "clouds", stop, dx)
            if dx:
                self.blit(c, "clouds", stop, dx - W)
        self.blit(c, "farfg", stop)
        bob = BOB.get(self.name, {})

        def lay(k):
            a, hz, ph = bob.get(k, (0, 0, 0))
            self.blit(c, k, stop, 0, -abs(math.sin(math.pi * (hz * wt + ph))) * a * o.get("bob", 1.) if a else 0.)
        for k in order:
            if k in under and self._vis(k, on, hide):
                lay(k)
        far = [f for b, f in alive if b == "under"]
        if far:
            tint(lambda c: [f(c) for f in far])
        self.blit(c, "mid", stop)
        special = ("sky", "clouds", "farfg", "mid", "near")
        over = [k for k in order if k not in special and k not in under and not k.startswith("front_") and self._vis(k, on, hide)]
        items = [(int(k[6:]), 2, "blit", k) for k in order if k.startswith("front_") and k not in hide] + [(self.lz[k], 0, "blit", k) for k in over if k in self.lz]
        items += [(b, 1, "still", f) for b, f in alive if not isinstance(b, str)] + [(y, 1, "still", f) for y, f in still] + [(y, 1.5, "go", f) for y, f in movers]
        batch = []

        def flush():
            if batch:
                fs = list(batch); batch.clear()
                tint(lambda c: [f(c) for f in fs])
        for y, _, kind, f in sorted(items, key=lambda q: q[:2]):
            if kind == "still":
                batch.append(f)
                continue
            flush()
            lay(f) if kind == "blit" else f(c)
        flush()
        for k in over:
            if k not in self.lz:
                lay(k)
        top = [f for b, f in alive if b == "over"]
        if top:
            tint(lambda c: [f(c) for f in top])
        if "near" in order:
            self.blit(c, "near", stop)

    def draw(self, c, t=0., clock=None, still=(), movers=(), on=(), hide=(), wind=14., snap_at=None, dust=1., extra=None):
        """c = context in plate pixels (2400 x 1350, under any camera). snap_at = (x, y) where the snap starts (Ben).
        dust = hanging motes of the stopped air (0 = none). extra = dict for the LIVE painters of the set (each set's note)."""
        clock = clock or (ALWAYS if self.stop else NEVER)
        now, u = clock.snap(t)
        wt = clock.wt(t)
        # Glass must be identical on both sides of the transition ring.
        if self.name in ("lp_arena", "lp_stand") and "+withhole" in self.key and self.stop:
            extra = {"glass": .55, **(extra or {})}
        args = (still, movers, on, hide, wind, extra)
        self.lone = u >= 1 and clock is ALWAYS
        if u < 1:
            self.one(c, t, wt, not now, *args)
            x, y = snap_at or (movers and (W / 2, movers[0][0] - 150)) or (W / 2, H * .6)
            far = max(math.hypot(x - a, y - b) for a in (0, W) for b in (0, H))
            r = far * 1.05 * (u * u * (3 - 2 * u)) ** 1.3 + .01
            c.save(); c.new_path(); c.arc(x, y, r, 0, math.tau); c.clip()
            self.one(c, t, wt, now, *args)
            c.restore()
            a = math.sin(math.pi * u)
            for w, al in ((95, .2), (40, .35), (11, .9)):
                c.new_path(); c.arc(x, y, r, 0, math.tau); c.set_source_rgba(*((.945, .933, 1) if now else (1, .965, .85)), al * a); c.set_line_width(w); c.stroke()
        else:
            self.one(c, t, wt, now, *args)
        k = (u if now else 1 - u) * dust
        if k > 0:
            c.save(); XF.hang_dust(c, 0, 0, t, H, W, 60, k); c.restore()
        c.set_source_surface(_vig(.2 if self.tod in ("day", "sunrise") else .5)); c.paint()


_V = {}


def _vig(k):
    if k not in _V:
        _V[k] = _surf(R._vig(k))
    return _V[k]


def picture(key, t=0., clock=None, box=(0, 0, W, H), width=1600, **kw):
    """PIL picture of a crop (x, y, w, h) of the plate, as the film camera would see it"""
    x, y, w, h = box
    z = width / w
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, width, round(h * z))
    c = cairo.Context(sf); c.scale(z, z); c.translate(-x, -y)
    (key if isinstance(key, Scene) else Scene(key)).draw(c, t, clock, **kw)
    sf.flush()
    a = np.ndarray((sf.get_height(), sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :width]
    return Image.fromarray(a[..., 2::-1].copy(), "RGB")


def bake(key, blur=0):
    """RGB plate 2400 x 1350 (filmkit contract), ":stop" in violet. Alive things stand at world time 0: redraw them with Scene in the shot."""
    im = picture(key, width=W, dust=0.)
    if blur:
        from PIL import ImageFilter
        im = im.filter(ImageFilter.GaussianBlur(blur))
    return im
