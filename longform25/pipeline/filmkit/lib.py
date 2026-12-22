"""The shared library lib_anime for film code, plus Scene: put people on a set without writing any drawing code.

    from filmkit.lib import K, M, A, SL, FX, OB, Scene       # cast, moves, acting, sets, effects, objects
    from filmkit.lib import X, XF                            # extra group tools: X.hand_chain, X.push_rolling, XF.peel ...

The moves, pairs, effects and objects of README_EXTRA are inside M, A, FX and OB from the start. The modules are loaded from longform25/lib_anime and nowhere else: a film (or another film on sys.path) that has a
file with the same name raises an error here instead of drawing the wrong people. One copy only: never import them as
`longform25.lib_anime.x`, that would make a second cast.

    def kitchen_talk(s):                                   # s = Scene, one per frame
        s.on("BEN", "talk", "left")                        # mark of the set, or (x, y)
        s.seat("ROSIE", "table", "chair_l")                # hips on that seat of the set
        s.walk("OMAR", "door", "center", t0=.4)            # along the floor line of "center"; feet stick to the floor
        s.pair("high_five", ("BEN", "OMAR"), "center", start=2.)
        s.on("OMAR", "carry", "right", hold="soup_pot")    # a thing in both hands (one hand: hold=("phone", "r"))
        s.crowd(700, 1900, 860, 940, 2, 6, [(0, "watch"), (1.5, "gasp"), (2.6, "cheer")])      # everybody reacts in his own time
        s.pair("heal_hand", ("BEN", "OMAR"), after=lambda c, r: FX.heal_pulse(c, *r["hit"], s.u, 60))     # effect on the contact
        s.put(1200, lambda c: FX.fire_ground(c, 900, 1200, s.t, 120))      # anything else, sorted by its floor line
Mouths follow the voice by themselves. People are sorted by depth, furniture in front of them is painted again over them.
"""
import importlib
import math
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
XF, X = load("la_fx_extra"), load("la_moves_extra")           # importing them adds their items to M, A, FX, OB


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


@lru_cache(maxsize=32)
def _crowd(stage, x0, x1, y0, y1, rows, per_row, seed, ages, d, people, gap):
    h = [SL.ppm(stage, y) * 1.45 for y in (y0, y1)]                      # px of a 1.45 m person; Audience scales by the real height
    seats = [q for q in A.rows(x0, x1, y0, y1, rows, per_row, *h, seed=seed) if not gap or not gap[0] < q["x"] < gap[1]]
    a = A.Audience(seats, seed, people=people, sit=False, bench=None, ages=ages)
    for q in a.people:
        q["d"] = d or (1 if q["x"] < (x0 + x1) / 2 else -1)
    return a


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
            out = {**({"mouth": mouth} if mouth else {}), **extra}
            return K.check_emo(out) if _film.current().cfg["render"].get("strict") else out
        return add

    def _keep(self, who, fn, hold=None, after=None, m=0.):
        """paint the person, then the thing in the hands, then after(c, rig)"""
        def go():
            self.rigs[who] = r = fn()
            if hold:
                name, hand, *kw = (hold, None) if isinstance(hold, str) else hold
                kw = kw[0] if kw else {}
                r["held"] = OB.hold(name, self.c, r, m, hand, **kw) if hand else OB.hold2(name, self.c, r, m, **kw)
                if not hand:                                      # from the side: the near arm goes round the thing, from the front: both hands
                    if abs(math.sin(r.get("yaw", 0.))) > .5:
                        M.redraw_arm(self.c, who, r, M.lead(1 if r["yaw"] > 0 else -1)[1])
                    else:
                        M._hands(self.c, dict(who=who, r=r))
            if after:
                after(self.c, r)
            return r
        return go

    # ---- people
    def on(self, who, move="idle", at="center", d=1, t=None, over=None, hold=None, after=None, **kw):
        """Somebody doing `move` at a mark; t = clock of the move (default: seconds in this shot).
        hold = "box" (both hands) or ("phone", "r"[, dict(view="back")]); after(c, rig) paints on top of him."""
        x, y = self.xy(at)
        self.q.at(y, self._keep(who, lambda: M.draw(self.c, move, who, x, y, self.u if t is None else t, d, self.scale(y),
                                                    over=self._face(who, over), **kw), hold, after, SL.ppm(self.stage, y)))

    def seat(self, who, move, seat, t=None, over=None, hold=None, after=None, **kw):
        place = A.on_seat(SL, self.stage, seat, who, kw.pop("d", None))
        self.q.at(A.seat_y(who, place), self._keep(who, lambda: M.draw(
            self.c, move, who, t=self.u if t is None else t, over=self._face(who, over), **place, **kw), hold, after, place["scale"] * K.PPM))

    def walk(self, who, start, end, t0=.2, gait="walk", stand="idle", over=None, hold=None, after=None, **kw):
        """Walks from the x of `start` to the mark `end`, along the floor line of `end`. Returns the Walk (.t1 = seconds in the shot when he is there)."""
        (x0, _), (x1, y) = self.xy(start), self.xy(end)
        w = A.Walk(who, x0, x1, self.scale(y), t0, gait, stand)
        self.q.at(y, self._keep(who, lambda: w.draw(self.c, y, self.u, over=self._face(who, over), **kw), hold, after, SL.ppm(self.stage, y)))
        return w

    def rise(self, who, seat, end, t0=.4, gait="walk", stand="idle", over=None, hold=None, after=None, **kw):
        """Gets up from `seat` (name, or (x, top y) of a chair you drew) and walks to the x of `end`, along the floor line of `end`. Returns A.Rise (.t1)."""
        (x1, y), q = self.xy(end), SL.seat(self.stage, seat) if isinstance(seat, str) else None
        w = A.Rise(who, (q["x"], q["y"]) if q else seat, x1, y, self.scale(y), t0, gait, stand)
        self.q.at(y, self._keep(who, lambda: w.draw(self.c, y, self.u, over=self._face(who, over), **kw), hold, after, SL.ppm(self.stage, y)))
        return w

    def pair(self, name, who, at="center", start=0., d=1, over=None, after=None, **kw):
        """Two people in contact (la_acting.PAIRS). `start` = seconds in the shot when the contact move begins.
        over = {name: pose changes}; after(c, rigs) paints on the contact (rigs["hit"], rigs["touch"])."""
        x, y = self.xy(at)

        def go():
            r = A.pair(self.c, name, x, y, max(0., self.u - start), d, self.scale(y), who=who,
                       over={w: self._face(w, (over or {}).get(w)) for w in who}, **kw)
            self.rigs.update({w: r[w] for w in who if w in r})
            if after:
                after(self.c, r)
        self.q.at(y, go)

    def crowd(self, x0, x1, y0, y1, rows=2, per_row=6, states="watch", seed=1, ages=("teen", "adult", "kid", "elder"), d=None, people=None, gap=None):
        """Standing people in depth rows (feet y0 far .. y1 near, right size for the depth), each with his own reaction time.
        states = a crowd state or cues [(0, "watch"), (1.2, "gasp")]: watch smile laugh cheer clap gasp point scared bored film run yawn.
        d = 1 / -1 all look that way, None = to the middle of the rows. gap = (xa, xb) that stays free."""
        a = _crowd(self.stage, x0, x1, y0, y1, rows, per_row, seed, tuple(ages), d, people and tuple(people), gap)
        for y, fn in a.row_items(self.c, self.u, states):
            self.q.at(y, fn)
        for i, q in enumerate(a.people):                          # their heads: bubbles keep off them (they are pictures, not rigs)
            h = q["h"] * q["k"]
            self.rigs[f"crowd{seed}_{i}"] = dict(head=(q["x"], q["y"] - .84 * h, .15 * h))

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
