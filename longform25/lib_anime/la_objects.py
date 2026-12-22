"""la_objects — hand props, big props, vehicles and in-world graphics (helper fx, 2026-12-22). See README_FX.md.

    import la_objects as ob
    g = ob.tray(c, hx, hy, m, at="left")          # m = px per metre at that depth (la_core.P(y)); real sizes in metres
    hand_l, hand_r = g["left"], g["right"]        # every draw returns ALL its grip points in screen px: put the hands there
    g = ob.where("tray", hx, hy, m, at="left")    # the same dict without drawing (to pose the arms first)

One signature: ob.<name>(c, x, y, m, *, at=None, view=None, d=1, rot=0, night=0, **state).
- `at` = the point of the object that lands on (x, y): a grip name or "base" (bottom centre). Default: hand props "grip",
  things that stand on the floor "base".
- d = -1 mirrors the object; text is NEVER mirrored. rot in radians (clockwise on screen).
- Text always fits its panel: it shrinks; a text that would need less than 35 % of the wanted size raises AssertionError.
- Screens (phone, tablet, laptop, tv, board): screen=fn(c, w, h) paints px inside a clip, 0,0 = top-left. Use the ready
  components: screen=lambda c, w, h: ob.ranking(c, w, h, t, rows=...). ob.find("news") searches names, tags and docs.
Vehicles are the owner-approved assetlib drawings (imported, never edited) + front views and craft drawn here."""
import functools
import importlib
import inspect
import math
import sys
from math import cos, pi, sin, tau
from pathlib import Path
from random import Random

import cairo

_here = Path(__file__).resolve().parent
for _p in (str(_here), str(_here.parent)):
    if _p not in sys.path:
        sys.path.append(_p)
import la_fx as fx  # noqa: E402
from la_fx import I, clamp, dk, ease, lt, mix, nt, rgb, seg  # noqa: E402

INK, CREAM, WHITE, GOLD = "3a2f3e", "fff4dc", "ffffff", "f6b91e"
REG = {}
COMP = {}


def say(c, s, cx, cy, w, h, col, a=1., anchor="c", least=.35, font=None):
    """one line of text fitted into w x h px round (cx, cy). Below 3.5 px it becomes a bar (unreadable anyway)."""
    s = str(s)
    if not s.strip() or a <= 0:
        return 0
    size = fx.fit_size(c, s, w, h, least=least, font=font)
    if size < 3.5:
        tw = min(w, fx.text_width(c, s, 100, font) / 100 * size)
        fx.ink(c, col, a * .7)
        c.rectangle(cx - tw * dict(l=0, c=.5, r=1)[anchor], cy - size * .25, tw, size * .45)
        c.fill()
    else:
        fx.text(c, s, cx, cy, size, col, a, anchor, font)
    return size


class Pen:
    """draws in metres, y UP from the bottom centre of the object"""

    def __init__(self, c, m, d, night):
        self.c, self.m, self.d, self.night = c, m, d, night
        self.lw = (min(3.2, max(1., .012 * m)) + .0008 * m) / m

    def col(self, col):
        return nt(col, self.night, .5)

    def fin(self, col, lw=1., a=1., line=None):
        k = self.col(col)
        fx.ink(self.c, k, a)
        if lw:
            self.c.fill_preserve()
            fx.ink(self.c, self.col(line) if line else dk(k, .42), a)
            self.c.set_line_width(self.lw * lw)
            self.c.stroke()
        else:
            self.c.fill()

    def box(self, x0, y0, x1, y1, col, r=.0, lw=1., a=1.):
        x0, x1, y0, y1 = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1)
        if r:
            I.rrect(self.c, x0, -y1, x1 - x0, y1 - y0, r)
        else:
            self.c.new_path()
            self.c.rectangle(x0, -y1, x1 - x0, y1 - y0)
        self.fin(col, lw, a)

    def oval(self, x, y, rx, ry, col, lw=1., a=1.):
        I.ell(self.c, x, -y, rx, ry)
        self.fin(col, lw, a)

    def poly(self, pts, col, lw=1., a=1., smooth=False):
        q = [(x, -y) for x, y in pts]
        (fx.smooth if smooth else fx.path)(self.c, q)
        self.fin(col, lw, a)

    def line(self, pts, col, w=.01, a=1., edge=False):
        q = [(x, -y) for x, y in pts]
        if edge:
            fx.stroke(self.c, q, dk(self.col(col), .42), w + 2 * self.lw, a)
        fx.stroke(self.c, q, self.col(col), w, a)

    def px(self, x, y):
        """context manager-free helper: enter px space at (x, y), unmirrored; caller restores"""
        self.c.save()
        self.c.translate(x, -y)
        self.c.scale(self.d / self.m, 1 / self.m)

    def text(self, s, cx, cy, w, h, col="3a2f3e", anchor="c", least=.35, lit=False):
        if self.d < 0:
            anchor = dict(l="r", r="l", c="c")[anchor]
        self.px(cx, cy)
        say(self.c, s, 0, 0, w * self.m, h * self.m, col if lit else self.col(col), 1, anchor, least)
        self.c.restore()

    def screen(self, x0, y0, x1, y1, draw, off="1b2230", r=.0):
        """lit screen: draw(c, w_px, h_px) in an unmirrored clip"""
        w, h = (x1 - x0) * self.m, (y1 - y0) * self.m
        self.px(x0 if self.d > 0 else x1, y1)
        I.rrect(self.c, 0, 0, w, h, max(.01, r * self.m))
        fx.ink(self.c, off)
        if draw:
            self.c.fill_preserve()
            self.c.clip()
            self.c.new_path()
            draw(self.c, w, h)
        else:
            self.c.fill()
        self.c.restore()

    def shadow(self, w, a=.22):
        I.ell(self.c, 0, 0, w / 2, w * .06)
        fx.ink(self.c, "2a2036", a)
        self.c.fill()


def obj(size, grips, tags, views=("front",), anchor="grip", group="hand"):
    """size (w, h) in m. grips {name: (x, y up)} in m or fn(view, **state) -> dict"""
    def wrap(fn):
        sig = inspect.signature(fn)

        def all_grips(view, state):
            g = grips(view, **state) if callable(grips) else grips
            return {"base": (0., 0.), **g}

        def spot(x, y, m, at, view, d, rot, state):
            g = all_grips(view, state)
            if (at or anchor) not in g:
                raise KeyError(f"{fn.__name__}: no grip {at!r}, use one of {sorted(g)}")
            ax, ay = g[at or anchor]
            cs, sn = cos(rot), sin(rot)

            def T(px, py):
                u, v = (px - ax) * d * m, -(py - ay) * m
                return x + u * cs - v * sn, y + u * sn + v * cs
            return T, {k: T(*v) for k, v in g.items()}

        @functools.wraps(fn)
        def run(c, x, y, m, *, at=None, view=None, d=1, rot=0., night=0, **state):
            view = view or views[0]
            if view not in views:
                raise ValueError(f"{fn.__name__}: view {view!r}, use one of {views}")
            T, g = spot(x, y, m, at, view, d, rot, state)
            if m <= 0:
                return g
            c.save()
            try:
                c.new_path()
                c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.set_line_join(cairo.LINE_JOIN_ROUND)
                c.translate(*T(0, 0))
                c.rotate(rot)
                c.scale(m * d, m)
                fn(Pen(c, m, d, night), view, **state)
            finally:
                c.restore()
            return g
        run.spot = lambda x, y, m, at=None, view=None, d=1, rot=0., **state: spot(x, y, m, at, view or views[0], d, rot, state)[1]
        g0 = all_grips(views[0], {})
        REG[fn.__name__] = dict(size_m=size, grips=sorted(g0), views=list(views), anchor=anchor, group=group, tags=tags.split(),
                                state=str(sig).replace("(p, v, ", "(").replace("(p, v)", "()"), doc=" ".join((fn.__doc__ or "").split()), fn=run)
        return run
    return wrap


def where(name, x, y, m, **kw):
    """grip points {name: (x, y)} of an object without drawing it"""
    kw.pop("night", None)
    return REG[name]["fn"].spot(x, y, m, **kw)


def hold(name, c, r, m, hand="r", at=None, **kw):
    """Object in ONE hand of a drawn rig: r = K.draw(...) / M.draw(...), hand "l" / "r". Returns the grips (screen px)."""
    return REG[name]["fn"](c, *r["hands"][hand][:2], m, at=at or ("grip" if "grip" in REG[name]["grips"] else None), **kw)


def hold2(name, c, r, m, tilt=True, **kw):
    """Object between BOTH hands of a rig: centred on them, turned with them, real size kept. Returns grips + "gap": how far (m)
    each hand is from its grip. Over about .08 the pose does not fit this object: move the hands to ob.where(...) instead."""
    (ax, ay), (bx, by) = sorted((tuple(r["hands"]["l"][:2]), tuple(r["hands"]["r"][:2])))
    rot = math.atan2(by - ay, bx - ax) if tilt and bx - ax > .06 * m else 0.
    kw.setdefault("rot", rot)
    pos = {k: v for k, v in kw.items() if k not in ("night",)}
    g = where(name, 0, 0, m, at="base", **pos)
    mx, my = (g["left"][0] + g["right"][0]) / 2, (g["left"][1] + g["right"][1]) / 2
    out = REG[name]["fn"](c, (ax + bx) / 2 - mx, (ay + by) / 2 - my, m, at="base", **kw)
    ends = sorted((out["left"], out["right"]))
    out["gap"] = max(math.dist(ends[0], (ax, ay)), math.dist(ends[1], (bx, by))) / m
    return out


def find(*words):
    import la_status
    return la_status.keep(lambda n: "object" if n in REG else "screen", [n for reg in (REG, COMP) for n, r in reg.items() if all(w.lower() in " ".join((n, *r["tags"], r["doc"])).lower() for w in words)])


def info(name):
    r = REG.get(name) or COMP[name]
    return f"{name}{r.get('state') or r.get('args')}\n  " + " | ".join(f"{k} {r[k]}" for k in ("size_m", "views", "grips", "anchor") if k in r) + f"\n  {r['doc']}\n  status: {' '.join(__import__('la_status').of('object' if name in REG else 'screen', name))}"


# =============================================================================================================== HAND PROPS
@obj((.08, .165), dict(grip=(0, .05), left=(-.04, .06), right=(.04, .06), top=(0, .165)), "phone smartphone screen call message", ("front", "back", "side"))
def phone(p, v, screen=None, col="2b2f3d", case=None):
    """Smartphone. view back shows the camera (a person filming / reading), side is thin. screen=fn(c, w, h)."""
    if v == "side":
        p.box(-.005, 0, .005, .165, case or col, .004)
        return
    p.box(-.04, 0, .04, .165, case or col, .012)
    if v == "front":
        p.screen(-.0355, .0055, .0355, .1595, screen or (lambda c, w, h: phone_home(c, w, h, 0)), r=.008)
        p.box(-.008, .152, .008, .1555, "10131c", .0017, 0)
    else:
        p.box(-.034, .118, -.004, .157, lt(p.col(case or col), .15), .008, .6)
        for x, y in ((-.026, .148), (-.026, .128), (-.012, .138)):
            p.oval(x, y, .0055, .0055, "10131c", .5)


@obj((.25, .18), dict(grip=(.105, .06), left=(-.12, .07), right=(.12, .07)), "tablet ipad screen", ("front", "back"))
def tablet(p, v, screen=None, col="3a4050"):
    """Tablet, landscape, held at both short sides."""
    p.box(-.125, 0, .125, .18, col, .012)
    if v == "front":
        p.screen(-.113, .011, .113, .169, screen, r=.005)
    else:
        p.oval(.1, .155, .007, .007, "10131c", .5)
        fx.star4(p.c, 0, -.09, .022, lt(p.col(col), .4), 1, .45, n=5)


@obj((.36, .25), dict(grip=(.0, .02), left=(-.17, .02), right=(.17, .02), keys=(0, .03)), "laptop computer notebook work type", ("front", "back", "side"), "base", "stand")
def laptop(p, v, screen=None, col="b9c0cc", open=1.):
    """Open laptop on a table; base = table top. Side view: screen leans back, open 0..1."""
    if v == "side":
        p.box(-.12, 0, .12, .016, col, .006)
        a = pi * (1 - .6 * open)
        x1, y1 = .118 + cos(a) * .24 * (1 if open else 1), .016 + sin(a) * .24
        p.line([(.118, .014), (x1, y1)], col, .01, edge=True)
        return
    if v == "back":
        p.box(-.17, .012, .17, .235, col, .012)
        fx.star4(p.c, 0, -.125, .026, lt(p.col(col), .5), 1, .45, n=5)
        p.box(-.18, 0, .18, .014, dk(col, .1), .006)
        return
    p.box(-.17, .03, .17, .25, col, .012)
    p.screen(-.158, .043, .158, .239, screen, r=.004)
    p.poly([(-.17, .03), (.17, .03), (.18, .008), (-.18, .008)], lt(col, .2))
    p.poly([(-.14, .026), (.14, .026), (.146, .014), (-.146, .014)], "59606e", .5)
    p.box(-.18, 0, .18, .009, dk(col, .12), .004)


@obj((.42, .05), dict(grip=(0, .0), left=(-.2, .022), right=(.2, .022), top=(0, .03)), "tray food cafeteria lunch plate carry", ("front", "side"))
def tray(p, v, food="lunch", col="e8574f"):
    """Cafeteria tray carried with two hands (left, right). food: lunch / cups / none. Nothing floats: all stands on the tray."""
    w = .21 if v == "front" else .15
    if food == "lunch":
        p.oval(-.05, .036, .075, .012, WHITE)
        p.poly([(-.11, .04), (-.09, .075), (-.05, .085), (-.005, .07), (.01, .04)], "f2c14e", smooth=True)
        p.oval(-.03, .078, .014, .012, "d9503f", .7)
        p.box(.05, .028, .095, .095, "8fd0f0", .006)
        p.box(.045, .09, .1, .1, WHITE, .004)
        p.line([(.075, .1), (.09, .15)], "ef5a5a", .006)
        if v == "front":
            p.oval(.145, .052, .026, .026, "d9402f")
            p.line([(.145, .076), (.152, .09)], "6a4a30", .005)
    elif food == "cups":
        for x in ((-.13, -.045, .04, .125) if v == "front" else (-.07, .07)):
            p.poly([(x - .028, .1), (x + .028, .1), (x + .02, .028), (x - .02, .028)], "fff4dc")
            p.box(x - .031, .097, x + .031, .107, "c8714f", .004)
    p.poly([(-w, .034), (w, .034), (w - .02, .008), (-w + .02, .008)], col)
    p.box(-w - .004, .03, w + .004, .04, lt(col, .2), .005)


@obj((.16, .23), lambda v, open=0, **k: dict(grip=(0, .03), left=(-.15 if open else -.075, .08), right=(.15 if open else .075, .08)), "book read novel diary magic school", ("front", "side", "back"))
def book(p, v, title="", open=0, col="b8433f", pages=None):
    """Book. open=1 shows two pages (pages=fn(c, w, h) may draw on them), title on the cover. back = the reader's side cover."""
    if v == "side":
        p.box(-.016, 0, .016, .23, col, .003)
        p.box(-.011, .004, .017, .226, CREAM, 0, .5)
        return
    if open:
        p.poly([(-.165, .0), (0, -.008), (.165, 0), (.165, .23), (0, .218), (-.165, .23)], col)
        if v == "back":
            p.line([(0, -.008), (0, .218)], dk(col, .3), .006)
            if title:
                p.text(title, -.083, .13, .12, .035, CREAM)
            return
        for s in (-1, 1):
            p.poly([(0, .004), (s * .08, .013), (s * .155, .01), (s * .155, .222), (s * .08, .226), (0, .212)], CREAM, .6)
            if not pages:
                for i in range(8):
                    p.line([(s * .022, .186 - i * .021), (s * (.135 if i % 4 != 3 else .09), .19 - i * .021)], "b9a98c", .0035)
        if pages:
            p.screen(-.15, .012, .15, .22, pages, CREAM)
        p.line([(0, .004), (0, .212)], "c9b893", .004)
        return
    p.box(-.075, .003, .083, .228, CREAM, .002, .8)
    p.box(-.08, 0, .078, .23, col, .006)
    p.box(-.08, 0, -.062, .23, dk(col, .22), .004, .5)
    p.box(-.05, .02, .066, .21, lt(col, .1), .004, .5)
    if title and v == "front":
        ws = title.split()
        for i, w in enumerate(ws[:4]):
            p.text(w, .008, .175 - i * .034, .1, .03, GOLD)
    elif v == "front":
        fx.star4(p.c, .008, -.14, .03, p.col(GOLD), 1, .45, n=5)


@obj((.32, .46), dict(grip=(0, .45), strap=(.1, .4), left=(-.16, .2), right=(.16, .2)), "backpack school bag rucksack", ("front", "side", "back"))
def backpack(p, v, col="e8574f", patch="star"):
    """School backpack. back = the side with the straps (seen when somebody wears it on the chest or it lies open)."""
    if v == "side":
        p.line([(.075, .4), (.13, .3), (.12, .12), (.07, .05)], dk(col, .3), .024, edge=True)
        p.poly([(-.09, 0), (.075, 0), (.085, .2), (.075, .4), (.0, .43), (-.07, .38), (-.1, .2)], col, smooth=True)
        p.poly([(-.09, .03), (-.135, .05), (-.14, .17), (-.095, .2)], lt(col, .14), smooth=True)
        return
    p.line([(-.035, .42), (-.03, .46), (.03, .46), (.035, .42)], dk(col, .35), .014, edge=True)
    p.poly([(-.148, .06), (-.115, .004), (0, -.002), (.115, .004), (.148, .06), (.155, .2), (.14, .37), (.08, .43), (-.08, .43), (-.14, .37), (-.155, .2)], col, smooth=True)
    if v == "back":
        for s in (-1, 1):
            p.line([(s * .05, .39), (s * .1, .3), (s * .1, .14), (s * .08, .05)], dk(col, .3), .036, edge=True)
        return
    p.line([(-.125, .33), (-.08, .385), (.08, .385), (.125, .33)], dk(col, .35), .008)
    p.box(-.11, .035, .11, .2, lt(col, .14), .03)
    p.line([(-.095, .165), (.095, .165)], dk(col, .35), .008)
    p.oval(.06, .155, .008, .012, GOLD, .7)
    if patch == "star":
        fx.star4(p.c, 0, -.27, .042, p.col(GOLD), 1, .45, n=5)
    elif patch:
        p.text(patch, 0, .27, .2, .05, CREAM)


@obj((.12, .08), lambda v, length=0., **k: dict(grip=(0, .035), hook=(.05 + max(length, .02), .012)), "tape measure ruler length metre distance", ("side",))
def tape_measure(p, v, length=0., col="f6b91e", unit=1):
    """Steel tape. length in m: the blade is drawn to scale with a number at every metre (every .1 m a tick). hook = the free end."""
    L = max(length, .02)
    p.box(.03, .004, .05 + L, .02, "ffe27a", 0, .7)
    if p.m > 90:
        for i in range(1, int(L * 10 + 1e-6) + 1):
            big = i % 10 == 0
            p.line([(.05 + i * .1, .02), (.05 + i * .1, .004 if big else .012)], "d9402f" if big else INK, .003)
    for i in range(1, int(L + 1e-6) + 1):
        p.text(f"{i} m", .05 + i - .045, .012, .06, .014)
    p.box(.047 + L, -.004, .053 + L, .023, "8a909c", 0, .7)
    p.box(-.045, 0, .045, .075, col, .018)
    p.box(-.03, .012, .03, .062, "4a4f5c", .02, .6)
    p.oval(0, .037, .013, .013, lt(col, .2), .6)


@obj((.4, .3), lambda v, w=.4, h=.3, **k: dict(grip=(0, 0), left=(-w / 2, h * .35), right=(w / 2, h * .35), top=(0, h)), "box cardboard parcel package moving delivery", ("front", "side", "3/4"), "base", "stand")
def box(p, v, w=.4, h=.3, open=0., label="", col="cf9d62", fragile=False):
    """Cardboard box w x h m. open 0..1 swings the flaps. Carry it with left / right."""
    x = w / 2
    if v == "3/4":
        s = w * .32
        p.poly([(x, 0), (x + s, h * .16), (x + s, h * 1.16), (x, h)], dk(col, .16))
        if open < .5:
            p.poly([(-x, h), (-x + s, h * 1.16), (x + s, h * 1.16), (x, h)], lt(col, .16))
            p.poly([(-.03, h), (-.03 + s, h * 1.16), (.03 + s, h * 1.16), (.03, h)], "e9cfa0", .5)
    if open:
        p.poly([(-x, h), (-x + w * .1, h + .05), (x - w * .1, h + .05), (x, h)], dk(col, .42))
        for s in (-1, 1):                                      # side flaps swing from upright to hanging outwards
            a = pi / 2 - open * 1.15
            ex, ey = x + w * .4 * cos(a), h + w * .4 * sin(a) * .8
            p.poly([(s * (x - .012), h), (s * x, h - .004), (s * ex, ey - .012), (s * (ex - .012), ey)], lt(col, .1))
            p.poly([(s * (x - w * .1), h + .05), (s * (x - .004), h), (s * ex, ey), (s * (ex - w * .07), ey + .03)], lt(col, .2))
    p.box(-x, 0, x, h, col, .004)
    p.box(-.03, h * (.72 if open else .55), .03, h, "e9cfa0", 0, .5)
    if label:
        p.box(-x * .72, h * .16, x * .72, h * .46, CREAM, .006, .6)
        p.text(label, 0, h * .31, w * .66, h * .22)
    if fragile:
        p.text("FRAGILE", 0, h * .64, w * .7, h * .16, "c23b32")
    p.line([(-x + .015, .012), (x - .015, .012)], dk(col, .2), .005)


@obj((.22, .15), lambda v, open=0., **k: dict(grip=(.09, .03), left=(-.1, .05), right=(.1, .05)), "letter envelope mail note paper invitation secret", ("front", "back"))
def letter(p, v, open=0., text=(), seal="c23b32", name=""):
    """Envelope. front shows the address (name), back the flap with a wax seal; open 0..1 lifts the flap and slides out a sheet
    with text=(line, ...)."""
    if v == "front":
        p.box(-.11, 0, .11, .15, CREAM, .004)
        p.box(.07, .105, .1, .14, "8fc7e8", .002, .6)
        if name:
            p.text(name, -.005, .07, .17, .034)
        else:
            for i in range(3):
                p.line([(-.05, .075 - i * .018), (.05 - i * .02, .075 - i * .018)], "9a8f86", .004)
        return
    p.box(-.11, 0, .11, .15, dk(CREAM, .12), .004)
    if open:
        p.poly([(-.11, .15), (0, .15 + .085 * open), (.11, .15)], dk(CREAM, .06))
        up = .15 * ease((open - .3) / .7)
        p.box(-.1, .01, .1, .135 + up, WHITE, .002, .7)
        for i, s in enumerate(text):
            if .135 + up - .022 - i * .024 > .075:
                p.text(s, 0, .135 + up - .022 - i * .024, .18, .018)
    p.poly([(-.11, 0), (-.11, .148), (0, .06), (.11, .148), (.11, 0)], CREAM)
    p.line([(-.11, .002), (-.012, .07)], dk(CREAM, .25), .003)
    p.line([(.11, .002), (.012, .07)], dk(CREAM, .25), .003)
    if not open:
        p.poly([(-.11, .15), (0, .055), (.11, .15)], lt(CREAM, .3))
        p.oval(0, .064, .017, .017, seal)
        fx.star4(p.c, 0, -.064, .009, lt(p.col(seal), .4), 1, .45, n=5)


@obj((.21, .297), dict(grip=(0, .03), left=(-.1, .12), right=(.1, .12), top=(0, .29)), "paper sheet note test exam contract letter grade", ("front", "back"))
def paper(p, v, title="", lines=(), grade="", col=WHITE, k=1.):
    """A4 sheet: title, up to 9 lines, red grade in a circle (A+, F, 0). k 0..1 writes the lines."""
    p.box(-.105, 0, .105, .297, col, .002, .8)
    if v == "back":
        return
    y = .27
    if title:
        p.text(title, 0, y, .18, .026)
        y -= .032
    if lines:
        done = k * len(lines)
        for i, s in enumerate(lines):
            f = clamp(done - i)
            if f > 0:
                p.text(s[:max(1, round(len(s) * f))], -.09, y - i * .026, .18, .018, anchor="l")
    else:
        for i in range(8):
            p.line([(-.085, y - i * .026), (.085 if i % 3 != 2 else .02, y - i * .026)], "b7bccb", .004)
    if grade:
        I.ell(p.c, .062, -.05, .034, .03)
        fx.ink(p.c, p.col("d9302f")); p.c.set_line_width(.005); p.c.stroke()
        p.text(grade, .062, .05, .045, .034, "d9302f")


@obj((.24, .34), dict(grip=(0, .1), left=(-.12, .23), right=(.12, .23), top=(0, .34)), "trophy cup win prize champion award gold", ("front",))
def trophy(p, v, text="1", col=GOLD):
    """Two-handled cup on a plinth; text on the plate (1, WINNER, BEN). Hands: left / right handles or grip on the stem."""
    for s in (-1, 1):
        p.c.new_path()
        p.c.arc(s * .085, -.235, .038, 0, tau)
        fx.ink(p.c, dk(p.col(col), .42)); p.c.set_line_width(.016 + 2 * p.lw); p.c.stroke_preserve()
        fx.ink(p.c, p.col(col)); p.c.set_line_width(.016); p.c.stroke()
    p.box(-.075, 0, .075, .07, "5a3a34", .006)
    p.box(-.055, .068, .055, .085, "7a4d42", .004)
    p.box(-.05, .017, .05, .053, lt(col, .25), .003, .6)
    p.text(text, 0, .035, .09, .03)
    p.poly([(-.035, .085), (.035, .085), (.013, .11), (.013, .15), (-.013, .15), (-.013, .11)], dk(col, .1))
    p.poly([(-.09, .33), (.09, .33), (.085, .24), (.055, .175), (.0, .148), (-.055, .175), (-.085, .24)], col, smooth=False)
    p.poly([(-.07, .32), (-.045, .32), (-.042, .23), (-.02, .175), (-.05, .195), (-.068, .245)], lt(col, .5), 0)
    p.box(-.097, .322, .097, .34, lt(col, .2), .008)
    fx.star4(p.c, .012, -.255, .035, lt(p.col(col), .55), 1, .45, n=5)


@obj((.075, .5), dict(grip=(0, .42), centre=(0, .035)), "medal gold winner first ribbon necklace", ("front",))
def medal(p, v, text="1", col=GOLD, ribbon="d9402f"):
    """Medal on a V ribbon; grip = the neck point (top of the ribbon)."""
    for s in (-1, 1):
        p.line([(s * .06, .42), (0, .07)], ribbon if s < 0 else dk(ribbon, .15), .022, edge=True)
    p.oval(0, .035, .037, .037, col)
    p.oval(0, .035, .027, .027, lt(col, .3), .6)
    p.text(text, 0, .035, .036, .034)


@obj((.055, .23), dict(grip=(0, .08), top=(0, .21)), "microphone mic reporter interview sing stage", ("front",))
def mic(p, v, col="3a4050", cube=""):
    """Hand microphone; cube = channel name on the block (NEWS)."""
    p.poly([(-.014, 0), (.014, 0), (.02, .15), (-.02, .15)], col)
    p.oval(0, .188, .031, .036, "8f97a6")
    p.line([(-.029, .188), (.029, .188)], "6a7080", .005)
    p.box(-.021, .145, .021, .157, "c9ced8", .003, .7)
    if cube:
        p.box(-.036, .088, .036, .142, "d9302f", .006)
        p.text(cube, 0, .115, .062, .032, WHITE)


@obj((.24, .13), dict(grip=(-.03, .025), trigger=(-.035, .05), tip=(.13, .1)), "scanner gun reader power level detector beep device", ("side",))
def scanner(p, v, value="0", beam=0., t=0., lit="54e0ff", col="e9edf5"):
    """Hand scanner pointing to +x. value on its small screen, beam 0..1 = light fan out of the tip (draw before the target)."""
    if beam:
        g = cairo.LinearGradient(.12, 0, .12 + 1.2 * beam, 0)
        g.add_color_stop_rgba(0, *rgb(lit), .55); g.add_color_stop_rgba(1, *rgb(lit), 0)
        fx.path(p.c, [(.12, -.1), (.12 + 1.2 * beam, -.1 - .3 * beam), (.12 + 1.2 * beam, -.1 + .3 * beam)])
        p.c.set_source(g); p.c.fill()
        y = .3 * beam * sin(t * 7)
        fx.taper(p.c, [(.12, -.1), (.12 + .6 * beam, -.1 + y / 2), (.12 + 1.15 * beam, -.1 + y)], .012, lt(lit, .6), .9)
    p.poly([(-.055, 0), (-.012, 0), (.012, .075), (-.045, .075)], "4a5266")
    p.poly([(-.1, .065), (.09, .065), (.122, .085), (.122, .115), (.09, .13), (-.1, .13)], col)
    p.box(.112, .082, .128, .118, lit, .004)
    p.screen(-.09, .075, .03, .122, lambda c, w, h: say(c, value, w / 2, h / 2, w * .86, h * .7, lit), "10203a", .004)
    p.line([(-.0, .055), (.018, .045)], "d9302f", .01)


@obj((.17, .1), dict(grip=(-.05, .05), left=(-.08, .05), right=(.08, .05)), "gamepad controller game play console", ("front",))
def gamepad(p, v, col="4a4f6a"):
    """Game controller held with two hands."""
    p.poly([(-.06, .1), (.06, .1), (.085, .075), (.09, .01), (.065, .0), (.04, .03), (-.04, .03), (-.065, 0), (-.09, .01), (-.085, .075)], col, smooth=True)
    p.box(-.062, .056, -.03, .066, "1f2333", .002, 0); p.box(-.051, .045, -.041, .077, "1f2333", .002, 0)
    for x, y, k in ((.036, .061, "ff5a5f"), (.056, .061, "ffcb45"), (.046, .072, "3fc98a"), (.046, .05, "4aa8ff")):
        p.oval(x, y, .006, .006, k, .3)


@obj((.3, .36), dict(grip=(0, .33), left=(-.1, .3), right=(.1, .3)), "money bag cash sack rich bank robbery", ("front",), "base", "stand")
def money_bag(p, v, text="$", col="b98d57"):
    """Tied sack; grip = the knot."""
    p.poly([(-.06, .27), (-.09, .36), (-.03, .335), (0, .365), (.035, .335), (.09, .36), (.06, .27)], lt(col, .1))
    p.poly([(-.05, .28), (-.13, .19), (-.155, .08), (-.12, .01), (0, 0), (.12, .01), (.155, .08), (.13, .19), (.05, .28)], col, smooth=True)
    p.box(-.062, .265, .062, .285, "7a4d2c", .008)
    p.oval(0, .13, .07, .07, lt(col, .4), .6)
    p.text(text, 0, .13, .1, .095, "4a7a3a")


@obj((.32, .32), lambda v, s=.3, **k: dict(grip=(0, 0), left=(-s / 2, s * .4), right=(s / 2, s * .4), top=(0, s * 1.05)), "gift present birthday box surprise ribbon", ("front",), "base", "stand")
def gift(p, v, s=.3, col="ff8fc8", ribbon="f6b91e", open=0.):
    """Present s m wide. open 0..1 lifts the lid (draw fx.sparkles in between)."""
    x = s / 2
    p.box(-x, 0, x, s * .8, col, .006)
    p.box(-s * .08, 0, s * .08, s * .8, ribbon, 0, .6)
    lift = s * .5 * ease(open)
    p.c.save(); p.c.translate(x * open * .5, -lift); p.c.rotate(.35 * open)
    p.box(-x * 1.07, s * .76, x * 1.07, s * .96, lt(col, .12), .006)
    p.box(-s * .08, s * .76, s * .08, s * .96, ribbon, 0, .6)
    for d in (-1, 1):
        p.poly([(0, s * .96), (d * s * .24, s * 1.16), (d * s * .3, s * 1.0)], ribbon, smooth=True)
    p.oval(0, s * .985, s * .055, s * .045, lt(ribbon, .2))
    p.c.restore()


@obj((.42, .62), dict(grip=(0, .6), left=(-.21, .3), right=(.21, .3)), "suitcase luggage travel airport trip", ("front", "side"), "base", "stand")
def suitcase(p, v, col="4f9aa8", stickers=True, handle=1.):
    """Trolley case; grip = the pulled-out handle (handle 0..1)."""
    w = .2 if v == "front" else .12
    p.line([(-.06, .5), (-.06, .5 + .1 * handle), (.06, .5 + .1 * handle), (.06, .5)], "8a909c", .012, edge=True)
    for s in (-1, 1):
        p.oval(s * (w - .04), .022, .022, .022, "2b2f3d")
    p.box(-w, .035, w, .52, col, .035)
    for i in range(3 if v == "front" else 1):
        x = (i - 1) * .1 if v == "front" else 0
        p.line([(x, .08), (x, .475)], dk(col, .15), .008)
    if stickers and v == "front":
        p.oval(-.1, .38, .042, .042, "ffcb45", .6); fx.star4(p.c, -.1, -.38, .025, p.col("d9402f"), 1, .45, n=5)
        p.box(.02, .13, .15, .2, CREAM, .006, .6); p.text("HELLO", .085, .165, .11, .04)


@obj((.05, .2), dict(grip=(0, .07), tip=(0, .2)), "flashlight torch light dark beam night", ("side",))
def flashlight(p, v, on=0., reach=2.5, col="e8574f"):
    """Torch pointing up (+y); rot=pi/2 points right. on = beam strength, reach in m."""
    if on:
        g = cairo.LinearGradient(0, -.2, 0, -.2 - reach)
        g.add_color_stop_rgba(0, *rgb("fff3b8"), .6 * on); g.add_color_stop_rgba(1, *rgb("fff3b8"), 0)
        fx.path(p.c, [(-.024, -.2), (.024, -.2), (reach * .28, -.2 - reach), (-reach * .28, -.2 - reach)])
        p.c.set_source(g); p.c.fill()
    p.box(-.016, 0, .016, .14, col, .006)
    p.poly([(-.016, .14), (.016, .14), (.026, .17), (.026, .2), (-.026, .2), (-.026, .17)], "3a4050")
    p.box(-.007, .08, .007, .105, "ffd86b", .003, .6)


@obj((.24, .3), dict(grip=(0, .06), left=(-.12, .1), right=(.12, .1), pen=(.05, .16)), "clipboard checklist doctor coach list form", ("front", "back"))
def clipboard(p, v, title="", items=(), done=0, col="b07a48"):
    """Clipboard with a check list: the first `done` items are ticked (fractions draw the tick)."""
    p.box(-.12, 0, .12, .3, col, .01)
    if v == "back":
        return
    p.box(-.105, .012, .105, .28, WHITE, .002, .6)
    p.box(-.04, .27, .04, .305, "9aa2b0", .008)
    if title:
        p.text(title, 0, .248, .18, .024)
    n = max(len(items), 1)
    step = min(.036, .2 / n)
    for i, s in enumerate(items):
        y = .212 - i * step
        p.box(-.095, y - .009, -.077, y + .009, "eef1f7", .002, .6)
        p.text(s, -.066, y, .16, step * .62, anchor="l")
        f = clamp(done - i)
        if f:
            pts = [(-.093, y + .001), (-.086, y - .008), (-.073, y + .014)]
            q = pts[:2] if f < .4 else [pts[0], pts[1], tuple(a + (b - a) * (f - .4) / .6 for a, b in zip(pts[1], pts[2]))]
            p.line(q, "2f9a55", .005)


@obj((1.0, .95), dict(grip=(0, .04), top=(0, .95)), "umbrella rain weather", ("front", "closed"))
def umbrella(p, v, col="ff8fc8"):
    """Open umbrella; grip = the hook handle. Draw it behind the head, or in front of the rain."""
    p.line([(0, .1), (0, .93)], "8a909c", .014, edge=True)
    p.line([(0, .14), (0, .045), (.025, .02), (.05, .045)], "6a4a3a", .022, edge=True)
    if v == "closed":
        p.poly([(-.035, .3), (.035, .3), (.02, .85), (0, .93), (-.02, .85)], col)
        return
    p.c.new_path()
    p.c.arc(0, -.55, .5, pi, tau)
    for i in range(4):
        x = .5 - i * .25
        p.c.curve_to(x - .06, -.6, x - .19, -.6, x - .25, -.55)
    p.fin(col)
    for x in (-.25, .0, .25):
        p.c.new_path(); p.c.move_to(x, -.55); p.c.curve_to(x * .95, -.8, x * .5, -1.0, 0, -1.05)
        fx.ink(p.c, dk(p.col(col), .25)); p.c.set_line_width(p.lw); p.c.stroke()
    p.line([(0, 1.05), (0, 1.09)], "8a909c", .014, edge=True)


@obj((.3, .19), dict(grip=(-.03, .02), mouth=(-.13, .1), bell=(.17, .1)), "megaphone loud shout coach protest", ("side",))
def megaphone(p, v, col="f04e3e"):
    """Megaphone pointing to +x: mouth at the mouth, fx.sound_waves from bell."""
    p.line([(-.05, .08), (-.045, .015), (-.01, .015), (0, .07)], "4a5266", .018, edge=True)
    p.poly([(-.09, .075), (-.09, .125), (.12, .185), (.12, .015)], WHITE)
    p.poly([(-.09, .075), (-.09, .125), (-.02, .145), (-.02, .055)], col)
    p.oval(.12, .1, .022, .092, col)
    p.box(-.135, .075, -.088, .125, "4a5266", .006)


@obj((.15, .11), dict(grip=(.05, .03), left=(-.07, .04), right=(.07, .04), eye=(0, .06)), "camera photo picture reporter paparazzi flash", ("front", "back"))
def camera(p, v, flash=0., col="3a4050", screen=None):
    """Photo camera. flash 0..1 = the lamp fires. back shows the display."""
    p.box(-.03, .085, .03, .112, col, .008)
    p.box(-.075, 0, .075, .092, col, .012)
    p.box(-.075, .025, .075, .06, "5b6478", 0, .5)
    if v == "back":
        p.screen(-.055, .014, .03, .076, screen or (lambda c, w, h: photo(c, w, h, 0)), r=.003)
        return
    p.oval(0, .044, .038, .038, "20242f"); p.oval(0, .044, .025, .025, "4f86a8", .6); p.oval(-.009, .053, .007, .007, WHITE, 0, .8)
    p.oval(.055, .078, .007, .007, "d9402f", .5)
    if flash:
        fx.glow(p.c, 0, -.1, .35 * flash, WHITE, flash)
        fx.star4(p.c, 0, -.1, .2 * flash, WHITE, flash, .12)


@obj((.22, .63), dict(grip=(0, -.35), knot=(0, 0)), "balloon party birthday string float", ("front",))
def balloon(p, v, col="ff5a5f", t=0., text=""):
    """Balloon on a string: grip = the hand at the end of the string, .35 m below the knot. t sways it."""
    s = .03 * sin(t * 1.7)
    p.line([(s * k * k + .012 * sin(k * 6), -.35 + .35 * k) for k in [i / 12 for i in range(13)]], "8a7f8a", .004)
    p.poly([(s - .012, -.012), (s + .012, -.012), (s, .012)], dk(col, .1))
    p.oval(s, .145, .11, .135, col)
    p.oval(s - .042, .2, .018, .032, WHITE, 0, .6)
    if text:
        p.text(text, s, .14, .16, .07, WHITE)


# =============================================================================================================== STANDING THINGS
@obj((1.24, .78), dict(grip=(0, .05), screen=(0, .42)), "tv television screen news living room flat", ("front", "side"), "base", "stand")
def tv(p, v, screen=None, w=1.24, col="20242f", wall=False):
    """Flat TV, w m wide, on a foot (wall=True without). Base = the furniture it stands on."""
    h = w * 9 / 16 + .04
    y = 0 if wall else .07
    if v == "side":
        p.box(-.02, y, .02, y + h, col, .008)
        if not wall:
            p.box(-.12, 0, .12, .018, col, .008); p.box(-.012, .01, .012, .1, col, 0)
        return
    if not wall:
        p.poly([(-.05, .1), (.05, .1), (.07, .015), (-.07, .015)], dk(col, .1)); p.box(-.24, 0, .24, .02, col, .008)
    p.box(-w / 2, y, w / 2, y + h, col, .012)
    p.screen(-w / 2 + .018, y + .024, w / 2 - .018, y + h - .016, screen, "2c3850", .004)
    if not screen:
        p.poly([(-w * .3, y + h - .02), (-w * .12, y + h - .02), (-w * .3, y + .03), (-w * .44, y + .03)], WHITE, 0, .08)


@obj((2.2, 2.3), dict(screen=(0, 1.3)), "ranking board scoreboard leaderboard list stand screen school hall", ("front",), "base", "stand")
def board(p, v, screen=None, w=2.2, h=1.5, foot=.7, frame="c8932f", col="241f52"):
    """Big frame w x h m on two posts (foot = height of its lower edge, 0 = hung: use at="base" on the lower edge). Fill it
    with ob.ranking, ob.scoreboard, ob.city_map, ob.calendar, ob.chart ..."""
    if foot:
        for s in (-1, 1):
            p.box(s * (w / 2 - .16) - .035, 0, s * (w / 2 - .16) + .035, foot + .05, dk(frame, .3), .01)
            p.box(s * (w / 2 - .16) - .2, 0, s * (w / 2 - .16) + .2, .05, dk(frame, .3), .02)
    p.box(-w / 2 - .06, foot - .06, w / 2 + .06, foot + h + .06, frame, .03)
    p.box(-w / 2 - .02, foot - .02, w / 2 + .02, foot + h + .02, dk(frame, .35), .015, .6)
    p.screen(-w / 2, foot, w / 2, foot + h, screen, col)
    for s in (-1, 1):
        for y in (foot - .035, foot + h + .035):
            p.oval(s * (w / 2 + .03), y, .013, .013, lt(frame, .5), .5)


@obj((1.8, 1.25), dict(left=(-.85, .7), right=(.85, .7), write=(0, .75)), "whiteboard chalkboard blackboard school lesson teacher write", ("front",), "base", "stand")
def blackboard(p, v, screen=None, w=1.8, h=1.1, col="2f5a4a", white=False):
    """School board without a stand (base = its lower edge); hang it on the wall. Use ob.chalk as the screen."""
    p.box(-w / 2 - .04, 0, w / 2 + .04, h + .08, "b07a48" if not white else "aeb6c2", .012)
    p.screen(-w / 2, .04, w / 2, .04 + h, screen, "f7f9fc" if white else col)
    p.box(-w / 2, -.03, w / 2, .012, "8a5a38" if not white else "8e96a4", .01)
    for i, k in enumerate(("ffffff", "ffcb45", "ff8fc8")):
        p.box(-w * .3 + i * .1, .01, -w * .3 + i * .1 + .06, .026, k, .004, .6)


@obj((.62, 2.4), lambda v, h=2.4, **k: dict(left=(-.2, 1.1), right=(.2, 1.1), top=(0, h), **{f"rung{i}": (0, .3 * i) for i in range(1, int(h / .3))}), "ladder climb rescue paint high", ("front", "side"), "base", "stand")
def ladder(p, v, h=2.4, col="d9a441", lean=.28):
    """front: ladder against a wall, rung1, rung2 ... every .3 m for feet and hands. side: standing A-ladder."""
    if v == "side":
        for s in (-1, 1):
            p.line([(s * lean * h * .55, 0), (0, h)], col if s < 0 else "8a909c", .05, edge=True)
        for i in range(1, int(h / .3)):
            x = -lean * h * .55 * (1 - .3 * i / h)
            p.line([(x - .05, .3 * i), (x + .05, .3 * i)], lt(col, .2), .025, edge=True)
        p.line([(-lean * h * .3, h * .45), (lean * h * .3, h * .45)], "8a909c", .014)
        p.box(-.07, h - .02, .07, h + .03, "e8574f", .01)
        return
    for i in range(1, int(h / .3)):
        p.box(-.23, .3 * i - .018, .23, .3 * i + .018, lt(col, .2), .008)
    for s in (-1, 1):
        p.box(s * .25 - .028, 0, s * .25 + .028, h, col, .01)
        p.box(s * .25 - .034, 0, s * .25 + .034, .05, "3a4050", .01)


@obj((1.0, 2.15), dict(left=(-.5, 1.0), right=(.5, 1.0), centre=(0, 1.0)), "scanner gate security airport walk through power detector", ("front",), "base", "stand")
def scan_gate(p, v, t=0., value="", ok=None, lit="54e0ff", layer="both"):
    """Walk-through scanner (inner width .74 m). layer="back", the person, layer="front" (light plane + the near posts).
    value on the top display; ok True green / False red / None blue."""
    lit = lit if ok is None else ("4fe08a" if ok else "ff4a4a")
    if layer != "front":
        p.box(-.5, 0, .5, .035, "7d879a", .01)
        p.poly([(-.37, .035), (.37, .035), (.37, 1.85), (-.37, 1.85)], lit, 0, .1)
    if layer != "back":
        y = 1.0 + .8 * sin(t * tau / 2.4)
        g = cairo.LinearGradient(0, -y - .12, 0, -y + .12)
        for u, a in ((0, 0), (.5, .6), (1, 0)):
            g.add_color_stop_rgba(u, *rgb(lit), a)
        p.c.rectangle(-.37, -y - .12, .74, .24); p.c.set_source(g); p.c.fill()
        for s in (-1, 1):
            p.box(s * .37, .0, s * .5, 1.9, "dfe5ee", .02)
            p.box(s * .385, .15, s * .4, 1.75, lit, .006, 0)
        p.box(-.5, 1.83, .5, 2.15, "dfe5ee", .04)
        p.screen(-.36, 1.89, .36, 2.09, (lambda c, w, h: say(c, value, w / 2, h / 2, w * .9, h * .75, lit)) if value else None, "141a30", .02)


@obj((.6, 1.12), dict(top=(0, 1.1), left=(-.27, 1.02), right=(.27, 1.02), mic=(0, 1.35)), "podium lectern speech stage president news", ("front",), "base", "stand")
def podium(p, v, text="", col="8a5a38"):
    """Speaker's desk: the speaker stands BEHIND it (draw the person first). text on the front."""
    p.line([(.06, 1.08), (.03, 1.25), (0, 1.33)], "3a4050", .012, edge=True); p.oval(0, 1.35, .022, .03, "3a4050")
    p.box(-.3, 0, .3, .06, dk(col, .2), .01)
    p.poly([(-.23, .06), (.23, .06), (.27, 1.0), (-.27, 1.0)], col)
    p.box(-.31, .99, .31, 1.08, lt(col, .12), .012)
    p.poly([(-.18, .3), (.18, .3), (.2, .82), (-.2, .82)], lt(col, .18), .7)
    if text:
        p.text(text, 0, .58, .33, .13, CREAM)
    else:
        fx.star4(p.c, 0, -.58, .12, p.col(GOLD), 1, .45, n=5)


@obj((.7, .75), dict(door=(.0, .4), dial=(.08, .42)), "safe vault bank lock money treasure", ("front",), "base", "stand")
def safe(p, v, open=0., turn=0., col="5b6a86"):
    """Steel safe; turn = dial angle, open 0..1 swings the door to the left (inside is dark and has a shelf with gold)."""
    for s in (-1, 1):
        p.box(s * .24 - .05, 0, s * .24 + .05, .06, "2b2f3d", .01)
    p.box(-.35, .04, .35, .75, col, .03)
    p.box(-.29, .1, .29, .69, "20283a", .01)
    if open:
        for i in range(5):
            p.poly([(-.2 + i * .08, .1), (-.13 + i * .08, .1), (-.14 + i * .08, .14), (-.19 + i * .08, .14)], GOLD, .7)
        p.box(-.29, .38, .29, .4, "4a5670", 0, .6)
    k = cos(open * pi * .62)
    x1 = -.29 + .58 * k
    e = .06 * sin(open * pi * .62)
    p.poly([(-.29, .1), (x1, .1 - e), (x1, .69 + e), (-.29, .69)], lt(col, .16))
    if k > .25:
        cx = -.29 + .58 * k * .6
        p.c.save(); p.c.translate(cx, -.42); p.c.scale(k, 1)
        p.c.rotate(turn)
        fx.dot(p.c, 0, 0, .085, p.col("dfe5ee"), 1, 1, dk(p.col("dfe5ee"), .5), p.lw)
        for i in range(12):
            a = i * tau / 12
            fx.stroke(p.c, [(cos(a) * .065, sin(a) * .065), (cos(a) * .078, sin(a) * .078)], INK, .006)
        fx.stroke(p.c, [(0, 0), (0, -.055)], "d9302f", .012)
        p.c.restore()
        p.line([(-.29 + .58 * k * .28, .5), (-.29 + .58 * k * .28, .32)], "dfe5ee", .03, edge=True)


@obj((.34, .5), dict(grip=(0, .47)), "traffic cone street work warning", ("front",), "base", "stand")
def cone(p, v, col="ff7a2f"):
    """Traffic cone."""
    p.box(-.17, 0, .17, .035, dk(col, .15), .012)
    p.poly([(-.12, .035), (.12, .035), (.025, .5), (-.025, .5)], col)
    p.poly([(-.092, .17), (.092, .17), (.066, .3), (-.066, .3)], WHITE, .5)


@obj((1.3, 2.3), lambda v, h=2.3, **k: dict(top=(0, h), centre=(0, h - .3)), "sign post direction street arrow shop name", ("front",), "base", "stand")
def sign(p, v, text="SIGN", h=2.3, w=1.3, th=.42, col="2f8a5a", arrow=0, txt=WHITE):
    """Sign on a post, lower edge at h - th. arrow -1 / 1 gives the plate a pointed end."""
    p.box(-.035, 0, .035, h - .1, "7d879a", .01)
    x, y0, y1 = w / 2, h - th, h
    if arrow:
        a = arrow
        pts = [(-a * x, y0), (a * (x - .15), y0), (a * x, (y0 + y1) / 2), (a * (x - .15), y1), (-a * x, y1)]
        p.poly(pts, col)
        p.text(text, -a * .05, (y0 + y1) / 2, w - .32, th * .62, txt)
    else:
        p.box(-x, y0, x, y1, col, .03)
        p.box(-x + .03, y0 + .03, x - .03, y1 - .03, col, .02, 0)
        p.text(text, 0, (y0 + y1) / 2, w - .16, th * .66, txt)


# =============================================================================================================== VEHICLES
ASSET = dict(car="sedan", suv="suv", taxi="taxi", police_car="police_car", van="van", bus="city_bus", school_bus="school_bus", bike="bicycle",
             motorbike="motorbike", fire_truck="fire_truck", ambulance="ambulance", truck="box_truck", pickup="pickup", news_van="news_truck",
             fishing_boat="fishing_boat")


@functools.lru_cache(None)
def _asset(name):
    return importlib.import_module("assetlib.vehicles." + ASSET[name])


def _wheel_r(name):
    return dict(car=.33, suv=.37, taxi=.33, police_car=.33, pickup=.4, van=.36, bike=.34, motorbike=.32).get(name, .5)


def roll(name, dx_px, m):
    """wheel angle for a travel of dx_px (wheels must turn with the road): ob.car(..., wheel_angle=ob.roll("car", x - x0, m))"""
    return dx_px / m / _wheel_r(name)


def _tint(p, draw, box_px):
    """approved day drawing, graded for the night only where it has paint"""
    if not p.night:
        draw()
        return
    c = p.c
    c.save()
    c.rectangle(*box_px)
    c.clip()
    c.push_group()
    draw()
    c.set_operator(cairo.OPERATOR_ATOP)
    c.set_source_rgba(*rgb("16204e"), .46 * p.night)
    c.paint()
    c.pop_group_to_source()
    c.paint()
    c.restore()


def _front_car(p, name, col, lights):
    """front view with the real width of the approved asset"""
    w, h, body = dict(car=(1.84, 1.45, "3f7fd0"), taxi=(1.84, 1.6, "f6b91e"), police_car=(1.84, 1.55, "3a4050"), suv=(1.95, 1.75, "2f9d92"),
                      van=(1.94, 2.17, "f1ede4"), pickup=(2., 1.84, "ee7a2c"), bus=(2.55, 3.1, "3f9aa8"), ambulance=(2.4, 3.04, "f4f6fa"), news_van=(2.4, 3.1, "e4edf8"), truck=(2.4, 3.4, "f08030"), school_bus=(2.5, 3.1, "f2b733")).get(name, (2.4, 3.2, "d9503f"))
    body = col or body
    x, big = w / 2, h > 2
    p.shadow(w * 1.1)
    for s in (-1, 1):
        p.box(s * (x - .3), 0, s * (x - .06), .5, "2b2f3d", .06)
    belt = h * (.4 if big else .55)
    if big:
        p.box(-x, .28, x, h, body, .16)
        if name == "van" and not col:                            # two colours like the side view: orange below the windows
            p.box(-x, .28, x, belt - .02, "f0772f", .10)
        p.box(-x + .14, belt, x - .14, h - .5, "bfe3f2", .08)
        p.line([(0, belt), (0, h - .5)], dk(body, .3), .04)
        p.poly([(-x + .3, belt + .05), (-x + .55, belt + .05), (-x + .95, h - .55), (-x + .7, h - .55)], WHITE, 0, .4)
        if name in ("ambulance", "news_van", "fire_truck"):
            stripe, word = dict(ambulance=("d9302f", "AMBULANCE"), news_van=("2f6fd0", "CITY NEWS 7"), fire_truck=("f6d36a", "FIRE DEPT 12"))[name]
            p.box(-x + .02, belt - .28, x - .02, belt - .14, stripe, 0, .5)
            p.text(word, 0, h - .27, w * .7, .24, WHITE if name == "fire_truck" else stripe)
            if name != "news_van":
                p.box(-.7, h, -.2, h + .12, "e8303a", .04); p.box(.2, h, .7, h + .12, "e8303a" if name == "fire_truck" else "3f7fff", .04)
        if "bus" in name:
            p.box(-x * .62, h - .4, x * .62, h - .12, "20242f", .04)
            p.text("SCHOOL BUS" if name == "school_bus" else "CITY 12", 0, h - .26, w * .54, .2, "ffcb45", lit=True)
    else:
        p.poly([(-x + .1, belt), (-x + .34, h - .03), (-x + .5, h), (x - .5, h), (x - .34, h - .03), (x - .1, belt)], body)
        p.poly([(-x + .23, belt + .02), (-x + .42, h - .1), (x - .42, h - .1), (x - .23, belt + .02)], "bfe3f2", .8)
        p.poly([(-x + .4, belt + .05), (-x + .62, belt + .05), (-x + .78, h - .13), (-x + .58, h - .13)], WHITE, 0, .45)
        p.poly([(-x, .3), (-x - .01, belt - .12), (-x + .14, belt + .03), (x - .14, belt + .03), (x + .01, belt - .12), (x, .3)], body)
        for s in (-1, 1):
            p.box(s * (x - .02), belt + .02, s * (x + .16), belt + .16, dk(body, .1), .04)
    p.box(-x * .5, .42, x * .5, .42 + .2, "20242f", .03)
    for i in range(3):
        p.line([(-x * .44, .47 + i * .05), (x * .44, .47 + i * .05)], "7d879a", .012)
    p.box(-x - .02, .22, x + .02, .38, dk(body, .28) if not big else "7d879a", .05)
    p.box(-.26, .235, .26, .365, WHITE, .02, .7)
    p.text("WHAT-IF", 0, .3, .44, .1)
    for s in (-1, 1):
        cx = s * (x - .26)
        if lights:
            fx.glow(p.c, cx, -.55, .9, "fff3b8", .55 * lights)
        p.oval(cx, .55, .14, .1, "fff6d0" if lights else "e9edf5")
        p.oval(cx, .55, .07, .06, WHITE, .5)
    if name == "taxi":
        p.box(-.25, h, .25, h + .16, "fff4dc", .03); p.text("TAXI", 0, h + .08, .4, .12)
    if name == "police_car":
        p.box(-.45, h, 0, h + .1, "e8303a", .03); p.box(0, h, .45, h + .1, "3f7fff", .03)


def _vehicle(name, tags, doc):
    from types import SimpleNamespace
    size = {}

    def grips(v, **k):
        try:
            mt = _asset(name).meta
        except Exception:
            return {}
        out = {}
        for key, val in mt["contacts"].items():
            if isinstance(val, tuple) and val and isinstance(val[0], (int, float)):
                out[key] = tuple(val)
            elif isinstance(val, tuple):
                for i, q in enumerate(val):
                    if isinstance(q, tuple):
                        out[f"{key}{i}"] = tuple(q)
        return out

    def paint(p, v, **state):
        mod = _asset(name)
        if v == "front":
            _front_car(p, name, state.get("col"), state.get("lights", p.night))
            return
        st = dict(state)
        if v != "side":
            st["view"] = v
        if p.night and "lights_on" in mod.meta["animatable"]:
            st.setdefault("lights_on", True)
        w, h = mod.meta["size_m"]
        h = mod.meta.get("deployed_height_m", h)
        c = p.c
        c.scale(1 / p.m, 1 / p.m)                              # asset draws in px; the mirror stays in our matrix
        _tint(p, lambda: mod.draw(c, 0, 0, p.m, 1, st), (-w * .75 * p.m, -h * 1.25 * p.m, w * 1.5 * p.m, h * 1.4 * p.m))
    paint.__name__ = name
    paint.__doc__ = doc
    mt = _asset(name).meta
    views = tuple(q for q in mt.get("views", ("side",)) if q in ("side", "3/4", "rear"))
    if name not in ("bike", "motorbike", "fishing_boat"):
        views += ("front",)
    f = obj(mt["size_m"], grips, "vehicle " + tags, views, "base", "vehicle")(paint)
    REG[name]["state"] = "(" + ", ".join(f"{k}={v}" for k, v in mt["animatable"].items()) + ")"
    REG[name]["source"] = "assetlib/vehicles/" + ASSET[name] + ".py (approved)"
    globals()[name] = f


for _n, _t, _d in (
        ("car", "car sedan auto drive family", "Family car, front to +x. State goes to the approved asset: wheel_angle, driver, doors, colour."),
        ("suv", "car suv family big", "Tall family car."), ("taxi", "car taxi cab city ride", "Yellow cab."),
        ("police_car", "car police chase siren", "Police car, lights_on blinks when you toggle it."),
        ("van", "van delivery parcel", "Delivery van with a sliding door (door_open)."), ("bus", "bus city public ride", "12 m city bus."),
        ("school_bus", "bus school kids yellow", "Yellow school bus: kids, stop_arm."),
        ("bike", "bicycle bike ride cycle kid", "Bicycle; grips saddle, hands0/1, pedals0/1 (state pedal_angle, wheel_angle, size kid)."),
        ("motorbike", "motorbike motorcycle fast", "Motorbike; saddle, hands, pegs."),
        ("fire_truck", "fire truck engine rescue ladder", "Fire engine."), ("ambulance", "ambulance hospital emergency", "Ambulance, rear_doors 0..1."),
        ("truck", "truck lorry cargo piano", "Box truck."), ("pickup", "pickup truck farm", "Pickup."),
        ("news_van", "news van tv satellite dish reporter", "TV van, dish 0..1 rises."),
        ("fishing_boat", "boat fishing sea ship harbor", "Harbour boat, base = the waterline; put fx.ripples / fx.flood over the hull foot.")):
    _vehicle(_n, _t, _d)


@obj((2.9, .95), lambda v, oars=0., **k: dict(seat=(-.35, .345), seat2=(.55, .345), oar=(.1 - .42 * cos(-.5 + .35 * sin(oars)), .38 - .42 * sin(-.5 + .35 * sin(oars)))), "boat rowing row lake small wood", ("side", "front"), "base", "vehicle")
def rowboat(p, v, col="c8714f", oars=0., rock=0., front=True):
    """Wooden rowing boat; base = waterline. Sitters: draw with front=None (inside + seats), sitters, then front="hull" (near side).
    front=True draws all. oars = stroke angle in radians."""
    p.c.rotate(rock)
    if v == "front":
        p.poly([(-.62, .5), (-.45, .02), (0, -.12), (.45, .02), (.62, .5)], col, smooth=False)
        p.poly([(-.62, .5), (0, .58), (.62, .5), (0, .44)], dk(col, .35))
        return
    if front != "hull":
        p.poly([(-1.38, .46), (1.45, .6), (1.2, .36), (-1.2, .3)], dk(col, .4))
        for x in (-.35, .55):
            p.box(x - .16, .29, x + .16, .345, lt(col, .25), .01)
    if front:
        p.poly([(-1.4, .47), (-1.0, .38), (0, .35), (1.0, .42), (1.48, .64), (1.2, .12), (.8, -.14), (-1.0, -.14), (-1.3, .05)], col)
        for y0, y1 in ((.26, .3), (.1, .13)):
            p.line([(-1.32 + (.3 - y0) * .2, y0), (0, y0 - .03), (1.28, y1 + .06)], dk(col, .22), .015)
        p.line([(-1.4, .47), (-1.0, .38), (0, .35), (1.0, .42), (1.48, .64)], lt(col, .3), .05, edge=True)
        a = -.5 + .35 * sin(oars)
        x0, y0 = .1, .38
        p.line([(x0 - .45 * cos(a), y0 - .45 * sin(a)), (x0 + 1.05 * cos(a), y0 + 1.05 * sin(a))], "e0b878", .035, edge=True)
        ex, ey = x0 + 1.05 * cos(a), y0 + 1.05 * sin(a)
        p.poly([(ex, ey + .03), (ex + .3 * cos(a), ey + .3 * sin(a) + .08), (ex + .32 * cos(a), ey + .32 * sin(a) - .07), (ex, ey - .04)], "e0b878")


@obj((3.2, .5), dict(stand=(0, .16), seat=(-.5, .16), seat2=(.5, .16)), "raft wood island sea survive float", ("side",), "base", "vehicle")
def raft(p, v, col="b98a5a", rock=0., sail=None):
    """Log raft, base = waterline, people stand at stand (deck). sail = colour of a small sail."""
    p.c.rotate(rock)
    if sail:
        p.line([(0, .1), (0, 2.5)], "8a5a38", .07, edge=True)
        p.poly([(.05, 2.4), (.05, .8), (1.15, .95)], sail)
    for i in range(8):
        x = -1.4 + i * .4
        p.oval(x, .02, .2, .13, col)
        p.oval(x, .02, .1, .065, lt(col, .35), .6)
    p.box(-1.62, .09, 1.62, .16, lt(col, .15), .02)
    for x in (-1.2, 0, 1.2):
        p.line([(x, .17), (x - .03, -.06)], "e9d6a8", .035, edge=True)


@obj((.9, .3), dict(centre=(0, .15), hook=(0, .02)), "drone fly quadcopter camera delivery", ("front",), "centre", "vehicle")
def drone(p, v, t=0., col="e9edf5", eye="54e0ff", parcel=False, tilt=0.):
    """Quadcopter (.9 m). Propellers blur with t. (x, y) = its centre in the air. parcel hangs a box under it."""
    p.c.translate(0, -.15); p.c.rotate(tilt); p.c.translate(0, .15)
    if parcel:
        p.line([(-.1, .1), (-.1, -.06)], INK, .012); p.line([(.1, .1), (.1, -.06)], INK, .012)
        p.box(-.17, -.3, .17, -.05, "cf9d62", .01); p.box(-.03, -.3, .03, -.05, "e9cfa0", 0, .5)
    for s in (-1, 1):
        for x, y in ((.4, .2), (.26, .24)):
            p.line([(s * .08, .15), (s * x, y - .02)], dk(col, .3), .028, edge=True)
            p.box(s * x - .02, y - .05, s * x + .02, y + .03, "4a5266", .006)
            k = .5 + .5 * abs(cos(t * 34 + x * 9))
            p.oval(s * x, y + .04, .15, .017, "9fb4c8", 0, .35)
            p.line([(s * x - .15 * k, y + .04), (s * x + .15 * k, y + .04)], "5b6478", .012)
    p.line([(-.12, .07), (-.16, 0), (-.22, 0)], "4a5266", .016); p.line([(.12, .07), (.16, 0), (.22, 0)], "4a5266", .016)
    p.poly([(-.15, .08), (.15, .08), (.18, .14), (.11, .22), (-.11, .22), (-.18, .14)], col)
    p.oval(0, .135, .05, .05, "20242f"); p.oval(0, .135, .028, .028, eye, 0)
    fx.glow(p.c, 0, -.135, .12, eye, .5)


@obj((.8, .13), dict(deck=(0, .115), left=(-.2, .115), right=(.2, .115), grip=(-.36, .13)), "skateboard skate trick street", ("side", "front"), "base", "vehicle")
def skateboard(p, v, col="ff5a5f", turn=0.):
    """Skateboard; feet on left / right of the deck."""
    xs = (-.25, .25) if v == "side" else (-.08, .08)
    for x in xs:
        p.oval(x, .032, .032, .032, CREAM)
        p.line([(x, .032), (x + .02 * cos(turn), .032 + .02 * sin(turn))], "8a909c", .008)
        p.box(x - .03, .06, x + .03, .085, "8a909c", .005, .7)
    if v == "side":
        p.line([(-.4, .13), (-.32, .1), (.32, .1), (.4, .13)], col, .022, edge=True)
    else:
        p.box(-.1, .085, .1, .105, col, .01)


@obj((1.0, 1.1), dict(left=(.32, 1.02), right=(.32, 1.02), deck=(-.02, .12)), "scooter kick ride kid", ("side",), "base", "vehicle")
def scooter(p, v, col="3fc98a", turn=0.):
    """Kick scooter; both hands on the bar, feet on deck."""
    for x in (-.42, .42):
        p.oval(x, .09, .09, .09, "2b2f3d"); p.oval(x, .09, .04, .04, "dfe5ee", .6)
        p.line([(x, .09), (x + .035 * cos(turn), .09 + .035 * sin(turn))], "7d879a", .01)
    p.line([(-.42, .11), (-.3, .1), (.25, .1), (.38, .26)], col, .045, edge=True)
    p.line([(.42, .09), (.32, 1.02)], "8a909c", .035, edge=True)
    p.line([(.24, 1.02), (.4, 1.02)], "2b2f3d", .035, edge=True)


# =============================================================================================================== IN-WORLD GRAPHICS
def comp(tags, ratio):
    """screen component: fn(c, w, h, t, ...) paints 0..w x 0..h px; t = seconds since it appeared; everything is up by its end"""
    def wrap(fn):
        @functools.wraps(fn)
        def run(c, w, h, t=99., *a, **k):
            c.save()
            try:
                c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
                return fn(c, w, h, max(0., t), *a, **k)
            finally:
                c.restore()
        COMP[fn.__name__] = dict(tags=tags.split(), ratio=ratio, args=str(inspect.signature(fn)), doc=" ".join((fn.__doc__ or "").split()), fn=run)
        return run
    return wrap


def _bg(c, w, h, top, bot=None):
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgb(0, *rgb(top)); g.add_color_stop_rgb(1, *rgb(bot or top))
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()


def _card(c, x, y, w, h, col, r=.12, a=1.):
    I.rrect(c, x, y, max(w, .01), max(h, .01), min(w, h) * r)
    fx.fill(c, col, a)


def num(v):
    return f"{int(round(v)):,}"


@comp("ranking leaderboard board list rank score table edit rows", 1.45)
def ranking(c, w, h, t, rows=(("ROSIE", 9415), ("TWIN I", 8940), ("BLAZE", 5570), ("PIP", 5102), ("BEN", 0)), title="HERO RANKING", hi="BEN", change=None,
            t0=1., dur=1.1, first=1, ranks=None, cols=("241f52", "3a3480", "f6b91e")):
    """Editable board: rows = (name, score). change={"BEN": 9999} counts the score from t0 and slides every row to its new place
    (the list is re-sorted). hi = highlighted name. ranks = own rank labels in the start order (e.g. 1, 2, 40, 57, 0)."""
    _bg(c, w, h, dk(cols[0], .2), cols[0])
    top = h * (.17 if title else .04)
    if title:
        say(c, title, w / 2, h * .09, w * .9, h * .1, CREAM)
    change = change or {}
    k = ease((t - t0) / dur)
    old = {n: i for i, (n, _) in enumerate(rows)}
    new = {n: i for i, (n, _) in enumerate(sorted(((n, change.get(n, s)) for n, s in rows), key=lambda q: -q[1]))} if change else old
    rh = (h - top - h * .04) / len(rows)
    for n, s in sorted(rows, key=lambda q: q[0] in change):         # the moving row is painted last, over the others
        i = old[n] + (new[n] - old[n]) * k
        y = top + rh * i
        on = n == hi
        pop = 1 + .03 * fx.bell(k) * (n in change)
        x0, ww = w * (.5 - .46 * pop), w * .92 * pop
        _card(c, x0, y + rh * .07, ww, rh * .86, cols[2] if on else cols[1], .16)
        ink_ = "2b2036" if on else CREAM
        lab = (ranks[old[n]] if ranks and k < .5 and ranks else None)
        lab = lab if lab is not None else (ranks[new[n]] if ranks else first + round(i))
        say(c, lab, x0 + ww * .075, y + rh / 2, ww * .11, rh * .56, ink_)
        say(c, n, x0 + ww * .17, y + rh / 2, ww * .5, rh * .56, ink_, anchor="l")
        say(c, num(s + (change.get(n, s) - s) * k), x0 + ww * .965, y + rh / 2, ww * .26, rh * .56, ink_, anchor="r")


@comp("scoreboard sport match score time clock team game", 2.)
def scoreboard(c, w, h, t, home="HOME", away="GUEST", score=(0, 0), new=None, t0=1., clock=60., run=True, period="2ND HALF", lit="ffcb45"):
    """Two teams, big digits and a running clock (counts DOWN from `clock` s). new=(h, a) flips the digits at t0."""
    _bg(c, w, h, "151a2e", "232b4a")
    left = max(0, clock - (t if run else 0))
    _card(c, w * .36, h * .07, w * .28, h * .27, "0b0f1c")
    say(c, f"{int(left // 60)}:{int(left % 60):02d}", w / 2, h * .205, w * .24, h * .22, "ff5a4a")
    say(c, period, w / 2, h * .43, w * .26, h * .1, "9fb0d8")
    for i, (name, x) in enumerate(((home, .19), (away, .81))):
        say(c, name, w * x, h * .17, w * .29, h * .15, WHITE)
        _card(c, w * (x - .15), h * .32, w * .3, h * .6, "0b0f1c", .1)
        k = seg(t, t0, t0 + .35) if new and new[i] != score[i] else 0
        v = new[i] if k >= .5 else score[i]
        sq = abs(cos(pi * k))
        c.save(); c.translate(w * x, h * .62); c.scale(1, max(.03, sq))
        say(c, v, 0, 0, w * .26, h * .52, lit)
        c.restore()
    say(c, ":", w / 2, h * .66, w * .1, h * .3, "9fb0d8")


@comp("ticker news text scroll band tv running", 14.)
def ticker(c, w, h, t, text="BREAKING: BOY WITH NO POWER STOPS THE FIRE", speed=.16, col="d9302f", txt=WHITE):
    """Endless running text band; speed in band widths per second. Put it at the bottom of a screen."""
    _bg(c, w, h, col, dk(col, .15))
    size = h * .62
    s = text.strip() + "   ★   ".replace("★", "•")
    tw = fx.text_width(c, s, size)
    x = -((t * speed * w) % tw)
    c.rectangle(0, 0, w, h); c.clip()
    while x < w:
        if size >= 3.5:
            fx.text(c, s, x, h / 2, size, txt, 1, "l")
        x += max(tw, 1)


@comp("tv news broadcast breaking live headline reporter anchor", 16 / 9)
def news(c, w, h, t, headline="FIRE AT HERO DAY", tag="BREAKING NEWS", channel="CITY 7", line="THOUSANDS WATCH LIVE", picture=None, viewers=None):
    """Full TV news picture: picture=fn(c, w, h) behind, LIVE mark, channel, sliding lower third, ticker."""
    if picture:
        c.save(); c.rectangle(0, 0, w, h); c.clip(); picture(c, w, h); c.restore()
    else:
        photo(c, w, h, t)
    k, bar = ease(t / .5), h * .085
    c.save(); c.translate(0, h - bar); ticker(c, w, bar, t, line); c.restore()
    y, ww = h - bar - h * .17, w * .8 * k
    if k > .02:
        c.save(); c.rectangle(0, 0, w * .04 + ww, h); c.clip()
        _card(c, w * .04, y, w * .8, h * .145, CREAM, .06)
        _card(c, w * .04, y - h * .068, w * .34, h * .075, "d9302f", .08)
        say(c, tag, w * .21, y - h * .03, w * .3, h * .052, WHITE)
        say(c, headline, w * .06, y + h * .073, w * .76, h * .1, "231f3a", anchor="l")
        c.restore()
    _card(c, w * .04, h * .05, w * .13, h * .075, "d9302f", .2)
    fx.dot(c, w * .06, h * .0875, h * .013, WHITE, .35 + .65 * (t % 1 < .6))
    say(c, "LIVE", w * .117, h * .0875, w * .08, h * .055, WHITE)
    _card(c, w * .8, h * .05, w * .16, h * .085, "231f52", .15)
    say(c, channel, w * .88, h * .0925, w * .14, h * .06, "ffcb45")
    if viewers is not None:
        _card(c, w * .19, h * .05, w * .2, h * .075, "231f3a", .2, .85)
        say(c, num(viewers) + " watching", w * .29, h * .0875, w * .18, h * .05, WHITE)


@comp("picture photo placeholder landscape city sky image", 1.5)
def photo(c, w, h, t, kind="day"):
    """Simple landscape used when a screen gets no picture of its own."""
    _bg(c, w, h, *(("7cc8ee", "e4f5f5") if kind == "day" else ("1a2350", "46569a")))
    fx.dot(c, w * .78, h * .24, h * .1, "fff1a8" if kind == "day" else "f4f1dc")
    for i in range(9):
        x, hh = w * i / 8 - w * .06, h * (.28 + .16 * sin(i * 2.3) ** 2)
        c.rectangle(x, h * .72 - hh, w * .115, hh); fx.ink(c, "9ab6cf" if kind == "day" else "2a3568"); c.fill()
    c.rectangle(0, h * .7, w, h * .3); fx.ink(c, "8fc27a" if kind == "day" else "24405a"); c.fill()


@comp("phone home screen clock apps lock", .5)
def phone_home(c, w, h, t, time="8:30", date="Friday"):
    """Lock screen with time and app icons."""
    _bg(c, w, h, "5b7fe0", "c07ad0")
    say(c, time, w / 2, h * .2, w * .7, h * .13, WHITE)
    say(c, date, w / 2, h * .295, w * .5, h * .045, WHITE)
    for i in range(12):
        _card(c, w * (.09 + .22 * (i % 4)), h * (.5 + .13 * (i // 4)), w * .16, w * .16, fx.PARTY[(i * 5 + 1) % 6], .25)


@comp("phone chat message text sms conversation typing", .5)
def chat(c, w, h, t, name="ROSIE", messages=(("them", "Where are you?"), ("me", "Behind you"), ("them", "WHAT")), every=1.1):
    """Messages pop up one after another (every s), three dots before each answer of `them`. who = me / them. Long text wraps."""
    _bg(c, w, h, "eef2fa")
    c.rectangle(0, 0, w, h * .115); fx.ink(c, "3b4a7a"); c.fill()
    fx.dot(c, w * .13, h * .0575, w * .07, "ffcb45")
    say(c, name, w * .25, h * .0575, w * .65, h * .055, WHITE, anchor="l")
    fs, y, items = w * .088, h * .15, []
    for i, (who, s) in enumerate(messages):
        lines, cur = [], ""
        for wd in s.split():
            q = (cur + " " + wd).strip()
            if fx.text_width(c, q, fs) > w * .66 and cur:
                lines.append(cur); cur = wd
            else:
                cur = q
        lines.append(cur)
        items.append((who, lines, i * every, y))
        y += fs * 1.28 * len(lines) + fs * 1.05
    shown = [q for q in items if t >= q[2]]
    last = (shown[-1][3] + fs * 1.28 * len(shown[-1][1]) + fs) if shown else 0
    c.rectangle(0, h * .115, w, h * .885); c.clip()
    c.translate(0, -max(0, last - h * .96))
    for i, (who, lines, t1, y0) in enumerate(items):
        k = fx.back((t - t1) / .22)
        ww = max(min(w * .74, fx.text_width(c, s, fs)) for s in lines) + fs * 1.1
        hh = fs * 1.28 * len(lines) + fs * .55
        x0 = w * .06 if who == "them" else w * .94 - ww
        if t < t1:
            if who == "them" and t > t1 - .7:
                _card(c, x0, y0, fs * 2.8, fs * 1.6, WHITE, .4)
                for j in range(3):
                    fx.dot(c, x0 + fs * (.75 + .65 * j), y0 + fs * .8 - fs * .15 * sin(t * 9 - j), fs * .17, "9aa5bd")
            break
        c.save(); ox = x0 if who == "them" else x0 + ww
        c.translate(ox, y0 + hh); c.scale(max(.02, k), max(.02, k)); c.translate(-ox, -y0 - hh)
        _card(c, x0, y0, ww, hh, WHITE if who == "them" else "3f8cff", .3 if len(lines) == 1 else .2)
        for j, s in enumerate(lines):
            say(c, s, x0 + fs * .55, y0 + fs * (.92 + 1.28 * j), w * .78, fs, "2b2f3d" if who == "them" else WHITE, anchor="l")
        c.restore()


@comp("phone call incoming ring caller answer", .5)
def call(c, w, h, t, name="MOM", face=None, col="ff8fc8"):
    """Incoming call: pulsing ring round the caller (face=fn(c, w, h) paints a square), green and red buttons."""
    _bg(c, w, h, "2a3568", "46569a")
    say(c, name, w / 2, h * .13, w * .84, h * .08, WHITE)
    say(c, "calling" + "." * (1 + int(t * 2) % 3), w / 2, h * .205, w * .6, h * .042, "c9d3f2")
    for j in range(2):
        u = (t / 1.4 + j / 2) % 1
        fx.dot(c, w / 2, h * .46, w * (.29 + .19 * u), WHITE, .28 * (1 - u))
    fx.dot(c, w / 2, h * .46, w * .29, col, 1, 1, WHITE, w * .018)
    if face:
        c.save(); c.arc(w / 2, h * .46, w * .28, 0, tau); c.clip(); c.translate(w * .22, h * .46 - w * .28); face(c, w * .56, w * .56); c.restore()
    else:
        say(c, name[:1], w / 2, h * .46, w * .4, w * .36, WHITE)
    for x, cc, r in ((.27, "e8303a", 2.35), (.73, "35c46a", 0)):
        fx.dot(c, w * x, h * .83, w * .125 * (1 + (.06 * sin(t * 9) if r == 0 else 0)), cc)
        c.save(); c.translate(w * x, h * .83); c.rotate(r - .8)
        c.set_line_width(w * .035); c.arc(0, w * .045, w * .075, -2.6, -.54); fx.ink(c, WHITE); c.stroke()
        for a in (-2.6, -.54):
            fx.dot(c, w * .075 * cos(a), w * .045 + w * .075 * sin(a), w * .027, WHITE)
        c.restore()


@comp("phone video viral likes views followers social feed count", .5)
def viral(c, w, h, t, frm=12, to=1200000, dur=3., label="views", picture=None, likes=True):
    """Vertical video with a counter that runs from frm to to, hearts rising."""
    if picture:
        picture(c, w, h)
    else:
        photo(c, w, h, t)
    g = cairo.LinearGradient(0, h * .6, 0, h)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .05, .05, .12, .8)
    c.rectangle(0, h * .6, w, h * .4); c.set_source(g); c.fill()
    counter(c, w, h * .13, t, frm, to, dur, bg=None, col=WHITE, y0=h * .78)
    say(c, label, w / 2, h * .935, w * .6, h * .05, "dfe5ff")
    if likes:
        fx.hearts(c, w * .76, h * .72, t, h * .42, .2, 6)


@comp("counter number odometer count up money subscribers digits", 4.)
def counter(c, w, h, t, frm=0, to=1000, dur=2., prefix="", suffix="", bg="241f52", col="ffcb45", y0=0.):
    """Rolling odometer: digits really turn, commas stay. Sized for the longest value, so the digits never change size."""
    c.translate(0, y0)
    if bg:
        _bg(c, w, h, dk(bg, .15), bg)
    v = frm + (to - frm) * ease(t / dur)
    wide = f"{int(max(abs(frm), abs(to))):,}"
    full = prefix + wide + suffix
    size = fx.fit_size(c, "0" * len(full), w * .92, h * .8)
    cell = fx.text_width(c, "0", size)
    small = fx.text_width(c, ",", size) * 1.1
    tot = fx.text_width(c, prefix, size) + fx.text_width(c, suffix, size) + sum(small if ch == "," else cell for ch in wide)
    x = w / 2 - tot / 2
    lead = max(1, len(str(int(abs(v)))))                       # hidden leading places: number and prefix stay together, centred
    places = sum(ch != "," for ch in wide)
    hide, q = 0., places
    for ch in wide:
        if ch == ",":
            hide += small if lead <= q else 0
        else:
            hide += cell if q > lead else 0
            q -= 1
    x -= hide / 2
    if prefix:
        fx.text(c, prefix, x + hide, h / 2, size, col, 1, "l"); x += fx.text_width(c, prefix, size)
    c.save(); c.rectangle(0, h / 2 - size * .52, w, size * 1.04); c.clip()
    for ch in wide:
        if ch == ",":
            if v >= 10 ** places:
                fx.text(c, ",", x + small / 2, h / 2, size, col)
            x += small
            continue
        places -= 1
        p10 = 10 ** places
        q = abs(v) / p10
        frac = q % 1 if places == 0 else clamp(((abs(v) % p10) / p10 - (1 - 1 / p10)) * p10)
        d0 = int(q) % 10
        for n, off in ((d0, -frac), ((d0 + 1) % 10, 1 - frac)):
            lead = int(q) + (n != d0) == 0 and places > 0
            if abs(off) < .999 and not lead:
                fx.text(c, n, x + cell / 2, h / 2 + off * size * 1.02, size, col)
        x += cell
    c.restore()
    if suffix:
        fx.text(c, suffix, x, h / 2, size, col, 1, "l")


@comp("timer countdown clock seconds bomb deadline stopwatch lcd", 2.2)
def timer(c, w, h, t, start=60., down=True, stop=0., lit="ff4a3a", tenths=False):
    """LCD clock mm:ss that runs with t (down to `stop`, blinks at zero)."""
    v = max(stop, start - t) if down else start + t
    _bg(c, w, h, "10131c", "1b2030")
    s = f"{int(v // 60):02d}:{int(v % 60):02d}" + (f".{int(v * 10 % 10)}" if tenths else "")
    size = fx.fit_size(c, "0" * len(s), w * .86, h * .74)
    cell = fx.text_width(c, "0", size)
    on = 1. if v > 0 or (t * 2) % 1 < .55 else .15
    ws = [cell if ch.isdigit() else cell * .5 for ch in s]
    x = w / 2 - sum(ws) / 2
    fx.glow(c, w / 2, h / 2, w * .5, lit, .18 * on, h / w)
    for ch, cw in zip(s, ws):
        if ch.isdigit():
            fx.text(c, "8", x + cw / 2, h / 2, size, lit, .08)
        fx.text(c, ch, x + cw / 2, h / 2, size, lit, on)
        x += cw


@comp("calendar month days date cross deadline event ring", 1.2)
def calendar(c, w, h, t, month="MAY", first=2, days=31, crossed=(1, 9), ring=19, every=.18, note="", col="e8574f"):
    """Month page: crosses out the days crossed[0]..crossed[1] one after another, then draws a red ring round `ring`.
    first = weekday of the 1st (0 = Monday)."""
    _bg(c, w, h, WHITE, "f6f1e6")
    c.rectangle(0, 0, w, h * .17); fx.ink(c, col); c.fill()
    say(c, month, w * .05, h * .085, w * (.4 if note else .9), h * .12, WHITE, anchor="l")
    if note:
        say(c, note, w * .95, h * .085, w * .46, h * .085, "ffe9c9", anchor="r")
    rows = math.ceil((first + days) / 7)
    cw, ch = w * .94 / 7, h * .7 / rows
    for i, s in enumerate("MTWTFSS"):
        say(c, s, w * .03 + cw * (i + .5), h * .225, cw * .5, h * .06, "9a8f86")
    pos = lambda d: (w * .03 + cw * ((first + d - 1) % 7 + .5), h * .275 + ch * ((first + d - 1) // 7 + .5))  # noqa: E731
    lw = min(cw, ch) * .075
    for d in range(1, days + 1):
        x, y = pos(d)
        _card(c, x - cw * .46, y - ch * .44, cw * .92, ch * .88, "ffe9b8" if d == ring else "f3ecdc", .14)
        say(c, d, x, y, cw * .6, ch * .55, INK)
        i = d - crossed[0]
        if crossed[0] <= d <= crossed[1]:
            k = clamp((t - i * every) / (every * .9))
            a, b = cw * .3, ch * .3
            if k > 0:
                fx.stroke(c, [(x - a, y - b), (x - a + 2 * a * min(1, k * 2), y - b + 2 * b * min(1, k * 2))], "d9302f", lw)
            if k > .5:
                fx.stroke(c, [(x + a, y - b), (x + a - 2 * a * (k * 2 - 1), y - b + 2 * b * (k * 2 - 1))], "d9302f", lw)
    k = ease((t - (crossed[1] - crossed[0] + 1) * every - .2) / .5)
    if ring and k > 0:
        x, y = pos(ring)
        pts = [(x + cos(a) * cw * (.47 + .02 * a), y + sin(a) * ch * (.45 + .02 * a)) for a in [-2 + 6.7 * k * j / 40 for j in range(41)]]
        fx.stroke(c, pts, "d9302f", lw * 1.25)


def write_point(lines, k, w, h, c, size=.13, x0=.07, y0=.14, gap=1.35):
    """position (px in the board) of the chalk tip at progress k 0..1 -> put the writer's hand there"""
    fs = h * size
    tot = max(1, sum(len(s) for s in lines))
    left = clamp(k) * tot
    for i, s in enumerate(lines):
        if left <= len(s) or i == len(lines) - 1:
            f = min(fs, fx.fit_size(c, s, w * (1 - 2 * x0), fs)) if s else fs
            n = int(left)
            tw = fx.text_width(c, s[:n], f) + (fx.text_width(c, s[n:n + 1], f) * (left - n) if n < len(s) else 0)
            return w * x0 + tw, h * y0 + i * fs * gap + (left % 1 - .5) * f * .5
        left -= len(s)


@comp("chalk blackboard whiteboard writing lesson teacher formula", 1.7)
def chalk(c, w, h, t, lines=("TODAY: FIRE", "HEAT + AIR + FUEL", "TAKE ONE AWAY = NO FIRE"), speed=11., cols=("fdfdf5", "ffe27a", "a8f0c0"), size=.13, bg=None):
    """Lines are written letter by letter (speed = letters/s). Returns the chalk tip (x, y) px: put the hand there
    (screen px = board corner + tip)."""
    if bg:
        _bg(c, w, h, bg)
    fs, tot = h * size, sum(len(s) for s in lines)
    k = clamp(t * speed / max(1, tot))
    left = k * tot
    for i, s in enumerate(lines):
        n = clamp(left, 0, len(s))
        left -= len(s)
        if n <= 0:
            break
        f = fx.fit_size(c, s, w * .86, fs)
        y = h * .14 + i * fs * 1.35
        c.save()
        c.rectangle(0, y - fs, w * .07 + fx.text_width(c, s[:int(n)], f) + (fx.text_width(c, s[int(n):int(n) + 1], f) * (n % 1)), fs * 2)
        c.clip()
        if f >= 3.5:
            fx.text(c, s, w * .07, y, f, cols[i % len(cols)], .95, "l")
        else:
            say(c, s, w * .07, y, w * .86, fs, cols[i % len(cols)], anchor="l")
        c.restore()
    return write_point(lines, k, w, h, c, size)


@comp("chart graph line up down stock grow fall business data", 1.6)
def chart(c, w, h, t, data=(2, 3, 2.6, 4, 3.7, 6, 9), title="", dur=2., good=True, col=None, labels=()):
    """Line graph that draws itself with an arrow head. Axis starts at zero. good=False paints it red."""
    col = col or ("2fb36a" if good else "e0393a")
    _bg(c, w, h, "fdfbf5")
    if title:
        say(c, title, w / 2, h * .1, w * .86, h * .1, INK)
    x0, y0, x1, y1 = w * .1, h * .86, w * .93, h * .22
    for i in range(4):
        y = y0 + (y1 - y0) * (i + 1) / 4
        fx.stroke(c, [(x0, y), (x1, y)], "e3dccd", h * .006)
    fx.stroke(c, [(x0, y1), (x0, y0), (x1, y0)], INK, h * .012)
    top = max(data)
    pts = [(x0 + (x1 - x0) * i / (len(data) - 1) * .96, y0 + (y1 - y0) * v / top) for i, v in enumerate(data)]
    for i, s in enumerate(labels):
        say(c, s, pts[min(i, len(pts) - 1)][0], h * .93, w * .8 / len(labels), h * .06, "8a7f8a")
    q = ease(t / dur) * (len(pts) - 1)
    n = min(int(q), len(pts) - 2)
    f = q - n
    tip = (pts[n][0] + (pts[n + 1][0] - pts[n][0]) * f, pts[n][1] + (pts[n + 1][1] - pts[n][1]) * f)
    run = pts[:n + 1] + [tip]
    if q <= 0:
        return tip
    fx.path(c, run + [(tip[0], y0), (x0, y0)]); fx.fill(c, col, .15)
    fx.stroke(c, run, col, h * .025)
    a = math.atan2(pts[n + 1][1] - pts[n][1], pts[n + 1][0] - pts[n][0])
    s = h * .055
    fx.path(c, [(tip[0] + cos(a) * s, tip[1] + sin(a) * s), (tip[0] + cos(a + 2.3) * s, tip[1] + sin(a + 2.3) * s), (tip[0] + cos(a - 2.3) * s, tip[1] + sin(a - 2.3) * s)])
    fx.fill(c, col)
    return tip


@comp("map city streets pins route location gps town plan", 1.4)
def city_map(c, w, h, t, pins=((.25, .3, "SCHOOL"), (.7, .62, "BANK")), route=(), t0=.4, dur=1.6, dark=False, seed=0):
    """Town map: blocks, park, river. pins = (x, y, label) 0..1 drop in one after another; route = [(x, y), ...] is drawn from t0."""
    land, block, street, river, park, ink_ = ("22305a", "2e3f74", "4a5c98", "3a7fc0", "2f6a5a", WHITE) if dark else ("efe6d2", "f8f2e2", "ffffff", "8fd0ee", "b5dc9a", INK)
    _bg(c, w, h, land)
    rng = Random(3 + seed)
    nx, ny = 7, 5
    for i in range(nx):
        for j in range(ny):
            x, y = w * i / nx, h * j / ny
            q = rng.random()
            _card(c, x + w * .012, y + w * .012, w / nx - w * .024, h / ny - w * .024, park if q < .16 else block, .08)
            if q >= .16:
                for b in range(3):
                    _card(c, x + w * (.022 + .035 * b), y + w * .024 + h * .05 * (rng.random()), w * .026, h * rng.uniform(.045, .075), mix(street, "d8c9a8" if not dark else "5a6cab", .8), .1)
    fx.stroke(c, [(w * (.52 + .09 * sin(k * 3.6)), h * (k * 1.1 - .05)) for k in [i / 30 for i in range(31)]], river, w * .045)
    for j in (1, 3):
        fx.stroke(c, [(0, h * j / ny), (w, h * j / ny)], street, w * .03)
    fx.stroke(c, [(w * 2 / nx, 0), (w * 2 / nx, h)], street, w * .03)
    if route:
        P = [(w * a, h * b) for a, b in route]
        D = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:])]
        left, run = sum(D) * ease((t - t0) / dur), [P[0]]
        for a, b, d in zip(P, P[1:], D):
            f = clamp(left / d) if d else 1
            run.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); left -= d
            if left <= 0:
                break
        fx.stroke(c, run, "ffffff", w * .022); fx.stroke(c, run, "e8303a", w * .013)
        fx.dot(c, *run[-1], w * .016, "e8303a", 1, 1, WHITE, w * .006)
    for i, (a, b, s) in enumerate(pins):
        k = clamp((t - .25 * i) / .3)
        if k <= 0:
            continue
        x, y, r = w * a, h * b - h * .5 * (1 - ease(k)) ** 2, w * .026
        fx.dot(c, w * a, h * b, r * .6 * k, "000000", .25, .4)
        c.new_path(); c.move_to(x, y); c.curve_to(x - r * .5, y - r, x - r, y - r * 1.4, x - r, y - r * 2); c.arc(x, y - r * 2, r, pi, tau)
        c.curve_to(x + r, y - r * 1.4, x + r * .5, y - r, x, y); fx.fill(c, "e8303a", 1, "7a1520", w * .004)
        fx.dot(c, x, y - r * 2, r * .4, WHITE)
        if s and k >= 1:
            left_ = a > .72
            size = min(h * .06, w * .04)
            tw = min(fx.text_width(c, s, size), w * .24)
            x2 = x + (-r * 1.4 - tw - size * .8 if left_ else r * 1.4)
            _card(c, x2, y - r * 2 - size * .8, tw + size * .8, size * 1.6, WHITE if not dark else "141c40", .3)
            say(c, s, x2 + size * .4 + tw / 2, y - r * 2, tw, size, ink_)


@comp("search bar typing browser google internet question computer", 1.6)
def search(c, w, h, t, text="how to be a hero", speed=12., results=("10 easy steps", "Try helping people", "Capes: yes or no?")):
    """Search page: the question types itself, then results slide in."""
    _bg(c, w, h, "f4f6fb")
    c.rectangle(0, 0, w, h * .1); fx.ink(c, "d5dbe8"); c.fill()
    for i, k in enumerate(("ff6a5f", "ffcb45", "3fc98a")):
        fx.dot(c, w * (.03 + .035 * i), h * .05, h * .02, k)
    _card(c, w * .07, h * .19, w * .86, h * .16, WHITE, .5)
    I.rrect(c, w * .07, h * .19, w * .86, h * .16, h * .08); fx.ink(c, "9aa5bd"); c.set_line_width(h * .008); c.stroke()
    n = int(t * speed)
    size = fx.fit_size(c, text, w * .68, h * .1)
    if n and size >= 3.5:
        fx.text(c, text[:n], w * .12, h * .27, size, INK, 1, "l")
    if t % 1 < .55:
        x = w * .125 + fx.text_width(c, text[:n], size)
        c.rectangle(x, h * .22, max(1, w * .004), h * .1); fx.ink(c, INK); c.fill()
    fx.dot(c, w * .875, h * .262, h * .032, WHITE, 1, 1, "3f7fff", h * .014)
    fx.stroke(c, [(w * .875 + h * .024, h * .286), (w * .875 + h * .05, h * .312)], "3f7fff", h * .016)
    for i, s in enumerate(results):
        k = ease((t - len(text) / speed - .25 - .15 * i) / .3)
        if k > 0:
            y = h * (.45 + .175 * i) + h * .05 * (1 - k)
            say(c, s, w * .1, y, w * .8, h * .075, "2a5fd0", k, "l")
            fx.ink(c, "b7bccb", k); c.rectangle(w * .1, y + h * .055, w * (.6 - .08 * i), h * .016); c.fill()


@comp("gauge meter dial needle power speed level pressure", 1.2)
def gauge(c, w, h, t, value=.8, frm=0., dur=1., label="POWER", marks=("0", "50", "100"), red=.78, shake=0.):
    """Half-round dial: the needle swings from frm to value (0..1) with a small overshoot, shake trembles it."""
    _bg(c, w, h, "f6ecd4", "ead9b4")
    R = min(w * .43, h * .60)
    cx, cy = w / 2, h * .85
    fx.path(c, [(cx + cos(pi + pi * i / 40) * R * 1.09, cy + sin(pi + pi * i / 40) * R * 1.09) for i in range(41)] + [(cx + R * 1.09, cy + R * .16), (cx - R * 1.09, cy + R * .16)])
    fx.fill(c, "fffdf6", 1, INK, R * .035)
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    for a, b, k in ((0, red, "3fb37a"), (red, 1, "e0393a")):
        c.new_path(); c.arc(cx, cy, R * .9, pi + pi * a, pi + pi * b); fx.ink(c, k); c.set_line_width(R * .1); c.stroke()
    for i in range(11):
        a = pi + pi * i / 10
        fx.stroke(c, [(cx + cos(a) * R * .72, cy + sin(a) * R * .72), (cx + cos(a) * R * .82, cy + sin(a) * R * .82)], INK, R * (.024 if i % 5 == 0 else .012))
    for i, s in enumerate(marks):
        a = pi + pi * (i / (len(marks) - 1) * .9 + .05)
        say(c, s, cx + cos(a) * R * .57, cy + sin(a) * R * .57, R * .3, R * .15, INK)
    u = clamp(t / dur)
    v = frm + (value - frm) * (fx.back(u, 1.2) if u < 1 else 1) + shake * .02 * sin(t * 47)
    a = pi + pi * clamp(v, -.02, 1.03)
    fx.taper(c, [(cx - cos(a) * R * .12 * (1 - j), cy - sin(a) * R * .12 * (1 - j)) if j < 1 else (cx + cos(a) * R * .8 * (j - 1) / 8, cy + sin(a) * R * .8 * (j - 1) / 8) for j in range(10)], R * .07, "d9302f", 1, 0, .5)
    fx.dot(c, cx, cy, R * .085, INK)
    say(c, label, cx, h * .095, w * .8, R * .19, "8a5a38")          # above the dial: on the dial the needle crossed it


@comp("progress bar loading download scan percent upload", 5.)
def progress(c, w, h, t, dur=2., frm=0., to=1., label="LOADING", col="54e0ff", bg="16204a"):
    """Bar with a percentage that fills in dur seconds."""
    _bg(c, w, h, bg)
    k = frm + (to - frm) * ease(t / dur)
    say(c, label, w * .05, h * .27, w * .62, h * .34, WHITE, anchor="l")
    say(c, f"{round(k * 100)}%", w * .95, h * .27, w * .25, h * .34, col, anchor="r")
    _card(c, w * .05, h * .55, w * .9, h * .3, dk(bg, .4), .5)
    if k > .01:
        _card(c, w * .05, h * .55, max(h * .3, w * .9 * k), h * .3, col, .5)
