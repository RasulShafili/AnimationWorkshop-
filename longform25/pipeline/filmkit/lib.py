"""The shared library lib_anime for film code, plus Scene: put people on a set without writing any drawing code.

    from filmkit.lib import K, M, A, SL, FX, OB, Scene       # cast, moves, acting, sets, effects, objects

The six modules are loaded from longform25/lib_anime and nowhere else: a film (or another film on sys.path) that has a
file with the same name raises an error here instead of drawing the wrong people. One copy only: never import them as
`longform25.lib_anime.x`, that would make a second cast.

    def kitchen_talk(s):                                   # s = Scene, one per frame
        s.on("BEN", "talk", "left")                        # mark of the set, or (x, y)
        s.seat("ROSIE", "table", "chair_l")                # hips on that seat of the set
        s.walk("OMAR", "door", "center", t0=.4)            # along the floor line of "center"; feet stick to the floor
        s.pair("high_five", ("BEN", "OMAR"), "center", at=2.)
        s.put(1200, lambda c: FX.fire_ground(c, 900, 1200, s.t, 120))      # anything else, sorted by its floor line
Mouths follow the voice by themselves. People are sorted by depth, furniture in front of them is painted again over them.
"""
import importlib
import sys
from functools import lru_cache

import cairo

from . import film as _film

LIB = _film.LONGFORM / "lib_anime"


def load(name):
    for p in (str(LIB), str(_film.IFN)):
        if p not in sys.path:
            sys.path.append(p)
    m = importlib.import_module(name)
    if not str(getattr(m, "__file__", "")).startswith(str(LIB)):
        raise ImportError(f"'{name}' was loaded from {m.__file__}, not from lib_anime: rename the film's file")
    return m


K, M, A, SL, FX, OB = (load(n) for n in ("la_cast", "la_moves", "la_acting", "sets_lib", "la_fx", "la_objects"))


def _surface(im):
    """PIL RGBA -> (cairo surface of its painted part, x, y)."""
    import numpy as np
    box = im.getchannel("A").getbbox()
    if not box:
        return None
    a = np.asarray(im.crop(box).convert("RGBa"))[..., [2, 1, 0, 3]].copy()
    h, w = a.shape[:2]
    return cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, w, h, w * 4), box[0], box[1]


@lru_cache(maxsize=2)
def plates(stage):
    """([(base y, surface)] of the furniture that people can stand behind, near layer or None)"""
    lay = SL.layers(stage)
    return [(b, _surface(im)) for b, im in lay["fronts"]], _surface(lay["near"])


def walk_zone(stage):
    """motionqa cfg.WALK: floor polygons, and the blocks that Scene does NOT paint again in front of people."""
    zone = SL.walk(stage)
    if not zone:
        return None
    bases = [b for b, _ in SL.layers(stage)["fronts"]]
    return dict(floor=zone["floor"], block=[b for b in zone["block"] if not any(abs(b[4] - q) <= 14 for q in bases)])


class Scene:
    def __init__(self, c, shot, u, t, rigs):
        self.c, self.shot, self.u, self.t, self.rigs = c, shot, u, t, rigs
        self.stage, self.length = shot.stage, shot.duration
        self.q = A.Queue(c)

    # ---- places
    def xy(self, at):
        """(x, y) in the picture of the set for a mark name or a point."""
        if not isinstance(at, str):
            return at
        marks = SL.marks(self.stage)["stand"]
        if at not in marks:
            raise KeyError(f"set '{self.stage}' has no mark '{at}'; it has {', '.join(marks)}")
        return marks[at]

    def scale(self, y):
        return SL.ppm(self.stage, y) / K.PPM

    def _face(self, who, over):
        """Voice → mouth of whoever speaks this line."""
        from . import core
        line = self.shot.line
        mouth = core.speaking(self.shot, self.t) if self.shot.dialogue and line["who"] == who else 0

        def add(p):
            extra = dict(over(p) if callable(over) else over or {})
            return {**({"mouth": mouth} if mouth else {}), **extra}
        return add

    def _keep(self, who, fn):
        def go():
            self.rigs[who] = r = fn()
            return r
        return go

    # ---- people
    def on(self, who, move="idle", at="center", d=1, t=None, over=None, **kw):
        """Somebody doing `move` at a mark; t = clock of the move (default: seconds in this shot)."""
        x, y = self.xy(at)
        self.q.at(y, self._keep(who, lambda: M.draw(self.c, move, who, x, y, self.u if t is None else t, d, self.scale(y),
                                                    over=self._face(who, over), **kw)))

    def seat(self, who, move, seat, t=None, over=None, **kw):
        place = A.on_seat(SL, self.stage, seat, who, kw.pop("d", None))
        self.q.at(A.seat_y(who, place), self._keep(who, lambda: M.draw(
            self.c, move, who, t=self.u if t is None else t, over=self._face(who, over), **place, **kw)))

    def walk(self, who, start, end, t0=.2, gait="walk", stand="idle", over=None, **kw):
        """Walks from the x of `start` to the mark `end`, along the floor line of `end`. Returns the Walk (.t1 = seconds in the shot when he is there)."""
        (x0, _), (x1, y) = self.xy(start), self.xy(end)
        w = A.Walk(who, x0, x1, self.scale(y), t0, gait, stand)
        self.q.at(y, self._keep(who, lambda: w.draw(self.c, y, self.u, over=self._face(who, over), **kw)))
        return w

    def pair(self, name, who, at="center", start=0., d=1, **kw):
        """Two people in contact (la_acting.PAIRS). `start` = seconds in the shot when the contact move begins."""
        x, y = self.xy(at)

        def go():
            r = A.pair(self.c, name, x, y, max(0., self.u - start), d, self.scale(y), who=who, **kw)
            self.rigs.update({w: r[w] for w in who if w in r})
        self.q.at(y, go)

    def put(self, y, fn, layer=0):
        """fn(c) painted in depth order at floor line y (objects, effects)."""
        self.q.at(y, lambda: fn(self.c) and None, layer)

    # ---- paint
    def flush(self):
        fronts, near = plates(self.stage)
        c = self.c

        def blit(q):
            c.set_source_surface(q[0], q[1], q[2])
            c.paint()
        if self.q.items:
            far = min(i[0] for i in self.q.items)
            fronts = [(b, lambda q=q: blit(q)) for b, q in fronts if q and b > far]
            self.q.flush(fronts)
            if near:
                blit(near)
