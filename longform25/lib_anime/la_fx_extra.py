"""la_fx_extra — effects and things for lastplace / nolook / drawn / healer (helper moves2, 2026-12-22). README_EXTRA.md = how to use.

    import la_fx as fx, la_objects as ob, la_fx_extra as XF       # the import adds everything below to fx.* / ob.* , find() and info()
    fx.fountain(c, x, y, t_stop, 300, hang=t)                      # same calling rules as la_fx: loop / shot / hold, px, night=, seed=
    ob.trolley(c, x, floor_y, m)                                   # same calling rules as la_objects: metres, grips, at=, d=, view=

Sections: stopped world | healing | ink (drawings that live) | flight | glass roof | transitions | things.
Functions that take a painter instead of a size (inked, peel, tear, tint, bronze) are called as XF.<name>."""
import math
from math import cos, pi, sin, tau
from random import Random

import cairo
import la_fx as fx
import la_objects as ob
from la_fx import I, at, bell, clamp, dk, dot, ease, fill, glow, ink, lt, mix, nt, out3, path, rgb, seg, smooth, star4, stroke, taper, text

NEW_FX, NEW_OB = [], []


def _fx(*a):
    """la_fx.fx + publish in la_fx, so that fx.<name>, find() and info() know it"""
    def wrap(fn):
        if fn.__name__ in fx.REG:
            raise NameError(f"la_fx already has {fn.__name__}")
        run = fx.fx(*a)(fn)
        setattr(fx, fn.__name__, run)
        NEW_FX.append(fn.__name__)
        return run
    return wrap


def _obj(*a, **k):
    def wrap(fn):
        if fn.__name__ in ob.REG:
            raise NameError(f"la_objects already has {fn.__name__}")
        run = ob.obj(*a, **k)(fn)
        setattr(ob, fn.__name__, run)
        NEW_OB.append(fn.__name__)
        return run
    return wrap


# =================================================================================================== THE STOPPED WORLD
STOP, STOP_COOL = "87849f", "cfcde8"


def _grade(c, k, paint):
    """violet-grey: hue and colour are replaced, light and dark stay. paint(c) = c.paint or a mask of one figure"""
    c.set_operator(cairo.OPERATOR_HSL_COLOR); ink(c, STOP, .86 * k); paint()
    c.set_operator(cairo.OPERATOR_MULTIPLY); ink(c, STOP_COOL, .60 * k); paint()
    c.set_operator(cairo.OPERATOR_OVER)


def tint(c, fn, k=1., grade=_grade):
    """run painter fn(c) and grade ONLY what it draws (frozen person or prop, on any plate or layer). Returns fn's result."""
    if k <= 0:
        return fn(c)
    c.push_group()
    try:
        r = fn(c)
    except BaseException:
        c.pop_group()
        raise
    fig = c.pop_group()
    c.push_group()
    c.set_source(fig); c.paint()
    grade(c, k, lambda: c.mask(fig))
    c.set_operator(cairo.OPERATOR_DEST_IN); c.set_source(fig); c.paint()
    c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint()
    return r


def _bronze(c, k, paint):
    c.set_operator(cairo.OPERATOR_HSL_COLOR); ink(c, "a8703a", k); paint()
    c.set_operator(cairo.OPERATOR_MULTIPLY); ink(c, "d9b080", .75 * k); paint()
    c.set_operator(cairo.OPERATOR_OVER)


def bronze(c, fn):
    """the same person as a bronze statue"""
    return tint(c, fn, 1., _bronze)


@_fx("loop", 4., "height of the frame region", "frame", "stop time frozen world violet grade pause grey still")
def stop_grade(c, x, y, t=0, size=1080, width=1920, k=1., night=0, seed=0):
    """Grades everything painted BEFORE it: plate, crowd, props. Then draw the movers: they keep full colour. Needs an opaque
    picture below. Frozen people who stand IN FRONT of a mover are drawn after it with tint() / X.frozen: same colours."""
    c.rectangle(x, y, width, size); c.clip()
    _grade(c, clamp(k), c.paint)


@_fx("hold", .5, "height of the frame region", "frame", "stop time snap transition world freeze colour back")
def stop_wave(c, x, y, t, size=1080, width=1920, at_=None, back=False, night=0, seed=0):
    """The snap: a ring runs out from at_ in .3 s, behind it the world is violet; it stays graded. back=True: colour runs out instead
    and after .3 s nothing is left. Same place in the paint order as stop_grade."""
    ax, ay = at_ or (x + width / 2, y + size * .55)
    far = max(math.hypot(ax - p, ay - q) for p in (x, x + width) for q in (y, y + size))
    r = far * 1.05 * ease(t / .3) ** 1.3
    c.rectangle(x, y, width, size); c.clip()
    c.save(); c.new_path()
    if back:
        c.rectangle(x, y, width, size); c.new_sub_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.arc(ax, ay, max(r, .01), 0, tau); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    _grade(c, 1., c.paint)
    c.restore()
    a = bell(t / .34)
    for w, al in ((.07, .20), (.03, .35), (.008, .9)):
        c.new_path(); c.arc(ax, ay, max(r, .01), 0, tau); ink(c, "f1eeff" if not back else "fff6d8", al * a); c.set_line_width(size * w); c.stroke()


def _drop(c, x, y, r, ang=0., a=1., gl=0., night=0):
    """a glassy bead: dark rim, light body, highlight; ang = direction of flight (stretched)"""
    with at(c, x, y, 1, ang):
        I.ell(c, 0, 0, r * 1.25, r); fill(c, nt("bfe6f5", night), .82 * a, nt("4b86b0", night), max(.8, r * .16))
        I.ell(c, -r * .1, r * .3, r * .8, r * .42); fill(c, nt("7fc3e4", night), .6 * a)
        dot(c, -r * .35, -r * .35, r * .3, "ffffff", a)
    if gl > .02:
        star4(c, x - r * .3, y - r * .3, r * 2.2 * gl, "ffffff", a * gl, .16)


@_fx("loop", 2., "height of the jet", "ground", "water fountain drops square park hang frozen stop")
def fountain(c, x, y, t, size=300, width=.62, hang=None, n=170, night=0, seed=0):
    """Fountain water: a middle jet and a ring of falling arcs, y = the water level of the basin. STOPPED: give the constant t of the stop and
    hang=running clock: the same drops hang like glass beads and only their glints move. Draw the basin yourself, water in front."""
    rng = Random(5 + seed)
    drops = []
    for i in range(n):
        jet = i % 3 == 0
        a, sp, u0 = rng.uniform(0, tau), rng.uniform(.85, 1.1), rng.random()
        k = 2 if jet else 1
        u = (u0 + k * t / 2.) % 1
        if jet:
            px, py = x + sin(a) * size * .05 * (.3 + u) , y - size * sp * 4 * u * (1 - u) * .93
            vx, vy = sin(a) * .05, -(1 - 2 * u) * 4
        else:
            v = u ** .9
            px = x + cos(a) * size * width * v
            py = y + sin(a) * size * .10 * v - size * sp * (.70 + 1.1 * v - 1.8 * v * v)
            vx, vy = cos(a) * width, -(1.1 - 3.6 * v)
        drops.append((sin(a), px, py, vx, vy, rng.uniform(.6, 1.25), min(1, u * 12, (1 - u) * 12), i))
    drops.sort()
    st = .8 if hang is None else .32                             # the streams: full when it runs, a faint thread of glass when it stopped
    for j in range(9):
        aa = tau * j / 9 + .3
        arc_ = [(x + cos(aa) * size * width * v, y + sin(aa) * size * .10 * v - size * .97 * (.70 + 1.1 * v - 1.8 * v * v)) for v in [q / 14 for q in range(15)]]
        taper(c, arc_, size * .020, nt("d3eef8", night), .55 * st, tail=1.)
    jet = [(x, y - size * q / 14 * .93) for q in range(15)]
    taper(c, jet, size * .085, nt("bfe4f3", night), .75 * st, tail=1., head=.8)
    taper(c, jet, size * .035, nt("ffffff", night), .8 * st, tail=1., head=.6)
    for _, px, py, vx, vy, r, a, i in drops:
        g = 0. if hang is None else max(0., sin(tau * (hang * .35 + i * .37))) ** 8
        _drop(c, px, py, size * (.017 if hang is None else .021) * r, math.atan2(vy, vx) if hang is None else 0., a, g, night)


@_fx("loop", 5., "size of the cloud of drops", "centre", "water drops sweat hang air stop frozen glass beads splash")
def hang_drops(c, x, y, t, size=200, n=14, shape="scatter", night=0, seed=0):
    """Drops that hang in the stopped air, only glints move. shape scatter (sweat shaken off, rain), crown (a splash that stopped)."""
    rng = Random(11 + seed)
    for i in range(n):
        if shape == "crown":
            a = pi * (1.08 + .84 * i / max(1, n - 1))
            d = size * .5 * rng.uniform(.75, 1.05)
            px, py = x + cos(a) * d * 1.1, y + sin(a) * d
        else:
            a, d = i * 2.39996 + seed, size * .5 * math.sqrt((i + .5) / n)
            px, py = x + cos(a) * d * 1.15, y + sin(a) * d * .9
        py += size * .006 * sin(tau * (t / 5. + rng.random()))
        _drop(c, px, py, size * rng.uniform(.016, .034), 0., 1., max(0., sin(tau * (t * .4 + rng.random()))) ** 6, night)


@_fx("loop", 6., "height of the region", "frame", "dust hang air stop frozen motes light particles still")
def hang_dust(c, x, y, t, size=1080, width=1920, n=46, k=1., night=0, seed=0):
    """Dust that hangs in the stopped air over the whole picture: it does not fall, it only breathes and catches the light."""
    rng = Random(21 + seed)
    for i in range(n):
        px, py, s, ph = rng.random(), rng.random(), rng.random(), rng.random()
        w = tau * (t / 6. + ph)
        r = size * (.0016 + .0042 * s ** 3)
        px, py = x + width * px + size * .004 * cos(w), y + size * py + size * .003 * sin(w)
        a = (.35 + .4 * s + .25 * sin(w * 2)) * k
        if s > .8:
            glow(c, px, py, r * 4, "f4f0ff", a * .5)
        dot(c, px, py, r, nt("fbf8ff", night, .35), a)
        if i % 9 == 0:
            star4(c, px, py, r * 4 * max(0., sin(w)) ** 4, "ffffff", .9 * k, .16)


@_fx("loop", 1.2, "length of the shoe", "foot", "shoe sole smoke hot run burn melt speed")
def hot_soles(c, x, y, t, size=40, k=1., d=1, fire=0., night=0, seed=0):
    """Smoking sole: (x, y) = the ankle of one foot (rig['ankles']). Orange edge under the shoe, two thin wisps, k = how hot.
    fire > 0 adds small flames (the last race). Draw after the runner."""
    y1 = y + size * .22
    glow(c, x, y1, size * .8 * (.7 + .3 * k), "ff7a2a", .55 * k, .35)
    taper(c, [(x - size * .5, y1), (x, y1 + size * .03), (x + size * .5, y1 - size * .02)], size * .10, "ffb04a", .9 * k)
    for i in range(7):
        u = (t / 1.2 + i / 7) % 1
        px = x - d * size * (.25 + .9 * u * u) + size * .10 * sin(i * 2.4 + u * 5)
        py = y1 - size * (.08 + 1.25 * u)
        r = size * (.10 + .20 * u) * (.75 + .25 * sin(i * 3.1))
        al = k * min(1, u * 7) * (1 - u) ** 1.1
        dot(c, px, py, r * 1.18, nt("7d7888", night), .38 * al)
        dot(c, px, py, r, nt("efeaf0", night), .80 * al)
    if fire > 0:
        for i in range(3):
            h = size * fire * (.55 + .2 * sin(tau * 2 * t / 1.2 + i * 2.1))
            fx._tongue(c, x + (i - 1) * size * .32, y1 + size * .05, h, size * .26, tau * (t / 1.2 + i * .3), -d * .4, "ff7a1a")
            fx._tongue(c, x + (i - 1) * size * .32, y1 + size * .05, h * .55, size * .14, tau * (t / 1.2 + i * .3), -d * .4, "ffe27a")


@_fx("hold", 2., "width of the line", "centre", "run line map city speed path route aerial blue")
def run_line(c, x, y, t, size=9, path_=((0, 0), (300, -40), (500, 90), (800, 30)), dur=1.2, col="2879dc", hops=0, night=0, seed=0):
    """His way seen from above: a line that draws itself along path_ (px from x, y) in dur seconds, bright head. hops=5: a row of
    jumps instead (the sack). Run it backwards with a reversed path."""
    pts = [(x + a, y + b) for a, b in path_]
    fine = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        fine += [tuple(.5 * (2 * b + (e - a) * u + (2 * a - 5 * b + 4 * e - f) * u * u + (3 * b - a - 3 * e + f) * u ** 3) for a, b, e, f in zip(p0, p1, p2, p3)) for u in [j / 16 for j in range(16)]]
    fine.append(pts[-1])
    k = ease(t / dur)
    n = max(2, int(1 + k * (len(fine) - 1)))
    q = fine[:n]
    if hops:
        out = []
        for i, (a, b) in enumerate(q):
            out.append((a, b - size * 5 * abs(sin(pi * hops * i / (len(fine) - 1)))))
        q = out
    g = clamp(t / .08)
    if night:
        stroke(c, q, lt(col, .3), size * 4, .22 * g * night)
    stroke(c, q, "ffffff", size * 1.9, .55 * g)
    stroke(c, q, col, size, g)
    hx, hy = q[-1]
    glow(c, hx, hy, size * 4 * g, lt(col, .4), .9)
    dot(c, hx, hy, size * 1.25 * g, lt(col, .3), 1, 1, "ffffff", size * .35)
    return hx, hy


# =================================================================================================== HEALING (gold is only the power)
HEAL = ("ffb52e", "ffd75e", "fff3bf")


def _resample(pts, step):
    """points every `step` px along a polyline -> (points, cumulative length)"""
    out, cum = [tuple(pts[0])], [0.]
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a, b)
        for j in range(1, max(1, int(L / step)) + 1):
            u = j / max(1, int(L / step))
            out.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)); cum.append(cum[-1] + L / max(1, int(L / step)))
    return out, cum


def _flick(t, k):
    """1 = steady .. 0; a bad bulb: k = strength of the flicker"""
    if k <= 0:
        return 1.
    n = sin(t * tau * 3) + sin(t * tau * 5 + 1.3) + sin(t * tau * 9 + .4)
    return clamp(1 - k * (.55 + .45 * n / 1.6))


@_fx("loop", 1., "height of the healer (px) x .2", "hand", "heal gold glow hand touch power pulse magic palm")
def heal_pulse(c, x, y, t, size=80, k=1., flicker=0., col=None, night=0, seed=0):
    """Gold light under a palm that lies on skin: warm glow, rings that run out under the skin, small motes. k 0..1 = strength,
    flicker 0..1 = the power is running out. (x, y) = the point of contact."""
    a = k * _flick(t, flicker)
    if a <= .01:
        return
    deep, mid, hot = (col, lt(col, .4), lt(col, .8)) if col else HEAL
    glow(c, x, y, size * (1.5 + .12 * sin(tau * t)), deep, (.55 + .25 * night) * a)
    glow(c, x, y, size * .75, hot, .95 * a)
    for i in range(2):
        u = (t + i / 2) % 1
        c.new_path(); I.ell(c, x, y, size * (.18 + .72 * u), size * (.18 + .72 * u) * .8)
        ink(c, mid, a * bell(u) * .9); c.set_line_width(size * .05 * (1 - .6 * u)); c.stroke()
    dot(c, x, y, size * .16, hot, .9 * a)
    rng = Random(3 + seed)
    for i in range(7):
        u = (t + rng.random()) % 1
        b = rng.uniform(0, tau)
        star4(c, x + cos(b) * size * (.3 + .5 * u), y + sin(b) * size * .3 - size * .7 * u, size * .11 * bell(u), hot, a)


@_fx("hold", 1.6, "width of the light", "hand", "heal gold run arm chain pass light hand river line power")
def heal_run(c, x, y, t, size=16, path_=None, dur=1.2, keep=.35, tail=.35, k=None, col=None, night=0, seed=0):
    """Light that runs along path_ (ABSOLUTE points: rig arms, a chain of hands, the river bend) in dur seconds with a bright head,
    and leaves a faint afterglow (keep 0..1). k = head position 0..1 set by hand. Ends quietly: after the head has left only keep stays.
    X.hand_chain gives the path. Returns the head point (x, y) or None when it has left."""
    path_ = path_ or [(x + i * size * 2, y + size * 2 * sin(i * .7)) for i in range(14)]
    pts, cum = _resample(path_, max(3., size * .45))
    deep, mid, hot = (col, lt(col, .4), lt(col, .8)) if col else HEAL
    L = cum[-1]
    h = (t / dur if k is None else k) * (1 + tail)
    on = clamp(t / .12) if k is None else 1.
    lit = [(p, s / L) for p, s in zip(pts, cum) if s / L <= h]
    if len(lit) < 2:
        return pts[0]
    q = [p for p, _ in lit]
    if night:
        stroke(c, q, deep, size * 4, .16 * on * night)
    if keep > 0:
        stroke(c, q, deep, size * 1.9, .30 * keep * on)
        stroke(c, q, mid, size * .7, .9 * keep * on)
    n = len(lit)
    for i in range(1, n):                                        # the comet: alpha and width grow toward the head
        v = 1 - (h - lit[i][1]) / tail
        if v > 0:
            a, b = lit[i - 1][0], lit[i][0]
            ink(c, deep, .42 * v * on); c.new_path(); c.move_to(*a); c.line_to(*b); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_width(size * (1. + 1.5 * v)); c.stroke()
            ink(c, hot, v * on); c.new_path(); c.move_to(*a); c.line_to(*b); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(size * (.25 + .55 * v)); c.stroke()
    if h <= 1:
        hx, hy = q[-1]
        glow(c, hx, hy, size * 5.5, deep, .75 * on)
        glow(c, hx, hy, size * 2.4, hot, on)
        star4(c, hx, hy, size * 2.6, "ffffff", .9 * on, .2)
        return hx, hy
    return None


@_fx("shot", 1.3, "height of the person", "ground", "heal gold healed well better ring sparkle chime")
def heal_done(c, x, y, t, size=360, col=None, night=0, seed=0):
    """The chime: somebody is well again. A soft gold ring rises from the floor to the shoulders (never over the face), motes float up. y = the floor line."""
    deep, mid, hot = (col, lt(col, .4), lt(col, .8)) if col else HEAL
    u = t / 1.3
    a = bell(u)
    if night:
        glow(c, x, y - size * .45, size * .6, deep, .35 * a * night, 1.1)
    glow(c, x, y - size * .40, size * .50, mid, .60 * a, 1.25)
    glow(c, x, y, size * .42, deep, .70 * a, .22)
    v = ease(u * 1.15) * .70
    for w, q in ((.030, .5), (.010, 1.)):
        c.new_path(); I.ell(c, x, y - size * v, size * (.21 + .05 * v), size * .06); ink(c, mid if q < 1 else hot, a * q); c.set_line_width(size * w); c.stroke()
    rng = Random(9 + seed)
    for i in range(16):
        d = rng.random() * .4
        w = clamp((u - d) / .6)
        star4(c, x + rng.uniform(-.27, .27) * size, y - size * (.05 + rng.random() * .4 + .55 * w), size * .035 * bell(w), hot, 1)


@_fx("hold", 2., "width of the line", "centre", "light line river gold aerial chain far wide heal")
def light_line(c, x, y, t, size=8, path_=None, dur=1.6, n=60, night=0, seed=0):
    """The chain of people seen from far above: tiny people as dots along path_ (absolute points) light up one after another until the whole
    line burns gold."""
    path_ = path_ or [(x + i * size * 7, y + size * 7 * sin(i * .55)) for i in range(14)]
    pts, cum = _resample(path_, max(2., size * .5))
    L, h = cum[-1], ease(t / dur) * 1.02
    q = [p for p, s in zip(pts, cum) if s / L <= h]
    f = clamp(t / .15)
    if len(q) > 1:
        for w, col, a in ((6., HEAL[0], .16), (3., HEAL[0], .32), (1.2, HEAL[1], .9), (.5, "ffffff", .95)):
            stroke(c, q, col, size * w * (1 + .05 * sin(tau * t)), a * f)
        if h < 1:
            glow(c, *q[-1], size * 9, HEAL[1], .9 * f)
    for i in range(n):
        s = i / (n - 1)
        p = pts[min(len(pts) - 1, int(s * (len(pts) - 1)))]
        on = h >= s
        dot(c, p[0], p[1] - size * .4, size * .42, HEAL[2] if on else nt("6b5a55", night), f)


# =================================================================================================== INK (drawings that come alive)
PAPER, INKC = "fdfcf6", "16141c"
BOIL = 8.                                                        # line wobble: new drawing 8 times a second, 4 drawings in turn


def extent(fn):
    """(x0, y0, x1, y1) of what painter fn(c) draws, in its own units"""
    s = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)
    fn(cairo.Context(s))
    x, y, w, h = s.ink_extents()
    return x, y, x + w, y + h


def _raster(c, fn, box, pad=10., fine=1.):
    """fn drawn into its own picture at the resolution of c -> (PIL RGBa premultiplied, box, px per unit)"""
    from PIL import Image
    k = clamp(math.hypot(*c.user_to_device_distance(1, 0)), .05, 6.) * fine
    x0, y0, x1, y1 = box or extent(fn)
    pad = pad / k
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    w, h = max(2, math.ceil((x1 - x0) * k)), max(2, math.ceil((y1 - y0) * k))
    if w * h > 9e6:
        raise ValueError(f"picture of {w} x {h} px: pass a smaller box=(x0, y0, x1, y1)")
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    q = cairo.Context(s)
    q.scale(k, k); q.translate(-x0, -y0)
    fn(q)
    s.flush()
    return Image.frombuffer("RGBa", (w, h), bytes(s.get_data()), "raw", "BGRa", s.get_stride(), 1), (x0, y0, x1, y1), k


def _stamp(c, im, x0, y0, k, a=1.):
    """premultiplied PIL picture back on c, top-left at (x0, y0)"""
    raw = bytearray(im.tobytes("raw", "BGRa"))
    s = cairo.ImageSurface.create_for_data(raw, cairo.FORMAT_ARGB32, im.width, im.height)
    c.save(); c.translate(x0, y0); c.scale(1 / k, 1 / k)
    c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(a); c.restore()


def _shake(im, t, amp, seed=0):
    """line wobble: the picture bends a little, in 4 fixed ways that take turns"""
    from PIL import Image
    if amp <= .05:
        return im
    n = 7
    rng = Random(int(t * BOIL) % 4 * 97 + seed + 5)
    w, h = im.size
    g = [[(w * i / n + (rng.uniform(-amp, amp) if 0 < i < n else 0), h * j / n + (rng.uniform(-amp, amp) if 0 < j < n else 0)) for i in range(n + 1)] for j in range(n + 1)]
    mesh = []
    for j in range(n):
        for i in range(n):
            box = (int(w * i / n), int(h * j / n), int(w * (i + 1) / n), int(h * (j + 1) / n))
            if box[2] > box[0] and box[3] > box[1]:
                (ax, ay), (bx, by), (cx, cy), (dx, dy) = g[j][i], g[j + 1][i], g[j + 1][i + 1], g[j][i + 1]
                mesh.append((box, (ax, ay, bx, by, cx, cy, dx, dy)))
    return im.transform(im.size, Image.MESH, mesh, Image.BILINEAR)


def wobble(c, fn, t=0., amp=1.6, box=None, seed=0):
    """painter fn(c) with the line wobble of a living drawing (for things that are already black on white)"""
    im, (x0, y0, *_), k = _raster(c, fn, box)
    _stamp(c, _shake(im, t, amp * k, seed), x0, y0, k)


def inked(c, fn, t=0., lw=3.4, box=None, amp=1.4, black=.15, seed=0, paper=PAPER):
    """Painter fn(c) (a person, a prop, a crowd) becomes a drawn thing: black ink lines, paper-white inside, no colour, wobble at 8 fps.
    lw = width of the outline in units of c (ours is about 2), black = brightness below which a surface stays black (hair, pupils)."""
    import numpy as np
    from PIL import Image, ImageFilter
    im, (x0, y0, *_), k = _raster(c, fn, box, pad=8 + lw * 2, fine=1.6)
    a8 = im.getchannel("a")
    a = np.asarray(a8, np.float32) / 255
    rgbp = np.asarray(im, np.float32)[..., :3] / 255 + (1 - a)[..., None]                  # over white
    lum = rgbp @ np.array((.3, .59, .11), np.float32)
    e = np.zeros_like(lum)
    d1, d2 = np.abs(np.diff(rgbp, axis=1)).max(2), np.abs(np.diff(rgbp, axis=0)).max(2)
    e[:, :-1] = d1; e[:-1] = np.maximum(e[:-1], d2)
    line = np.clip((e - .10) * 9, 0, 1) * (a > .5)
    dark = np.clip((black + .05 - lum) * 18, 0, 1) * a
    m = Image.fromarray((np.maximum(line, dark) * 255).astype(np.uint8), "L")
    r = max(0, round(lw * k * .15))
    if r:
        m = m.filter(ImageFilter.MaxFilter(2 * r + 1))
    m = m.filter(ImageFilter.GaussianBlur(.9)).point(lambda v: max(0, min(255, int((v - 60) * 1.9))))
    q = max(1, round(lw * k * .60))
    out = a8.filter(ImageFilter.MaxFilter(2 * q + 1)).filter(ImageFilter.GaussianBlur(.7))
    A_, M_ = np.asarray(out, np.float32) / 255, np.asarray(m, np.float32) / 255
    inner = np.asarray(a8.filter(ImageFilter.GaussianBlur(.6)), np.float32) / 255
    kk = np.clip(np.maximum(M_ * 1.15, 1 - inner), 0, 1)[..., None]
    col = np.array(rgb(paper), np.float32) * (1 - kk) + np.array(rgb(INKC), np.float32) * kk
    pic = np.concatenate([col * A_[..., None], A_[..., None]], 2)
    res = Image.frombuffer("RGBa", im.size, (np.clip(pic, 0, 1) * 255).astype(np.uint8).tobytes(), "raw", "RGBa", 0, 1)
    _stamp(c, _shake(res, t, amp * k, seed), x0, y0, k)


PEEL_T = 1.5


def peel(c, fn, t, x, y, page=None, d=1, tilt=.36, box=None, ghost=True, k0=1., dur=PEEL_T, lift=0.):
    """A drawing leaves its page: fn(c) paints the finished thing with its feet at (0, 0). It lies flat on the page at page=(x, y, size factor)
    (default: where it will stand), the top corner lifts, it peels up like a sticker and pops to life standing at (x, y).
    t < 0: still flat on the page (nib work). After dur (1.5 s) it stands; draw it yourself with fn from then on, or keep calling.
    tilt = how flat the page looks (0 edge-on .. 1 from above), ghost = the white shape that stays on the page. sound: sticker peel, pop at .8 * dur."""
    from PIL import Image
    im, (x0, y0, x1, y1), k = _raster(c, fn, box, 6)
    px, py, ps = page or (x, y, k0)
    u = clamp(t / dur)
    if ghost and u > 0:
        al = im.getchannel("a")
        w = Image.merge("RGBa", [al, al, al, al])
        c.save(); c.translate(px, py); c.transform(cairo.Matrix(ps, 0, -d * .30 * tilt * ps, tilt * ps, 0, 0))
        _stamp(c, w, x0, y0, k, .92)
        c.restore()
    if u >= 1:
        _stamp_at(c, im, x, y, x0, y0, k, 1.)
        return 1.
    n = 26
    W, H = im.size
    e = ease(seg(u, .30, .85))                                    # travel from the page to its place
    bx, by, bs = px + (x - px) * e, py + (y - py) * e, ps + (1 - ps) * e
    by -= lift * sin(pi * e)
    pop = 1 + .16 * sin(pi * clamp((u - .78) / .22)) * (1 - u) * 3
    pts = []
    yy = 0.
    xx = 0.
    for i in range(n + 1):
        v = i / n                                                 # 0 bottom .. 1 top
        g = ease(seg(u, .06 + .42 * (1 - v), .42 + .42 * (1 - v)))   # the top peels first
        curl = sin(pi * g) * (.5 + .5 * v)
        pts.append((xx, yy, g, curl))
        dh = (y1 - y0) / n
        yy -= dh * (tilt + (1 - tilt) * g + .10 * curl)
        xx += dh * (d * .30 * tilt * (1 - g) - d * .55 * curl)
    base = y1                                                     # y of the picture's lower edge relative to the feet
    c.save(); c.translate(bx, by); c.scale(bs * (2 - pop), bs * pop)
    if u > .08:                                                   # contact shadow while it stands up
        c.save(); c.scale(1, .22); g_ = cairo.RadialGradient(0, 0, 0, 0, 0, (x1 - x0) * .55)
        g_.add_color_stop_rgba(0, .1, .08, .14, .30 * e); g_.add_color_stop_rgba(1, .1, .08, .14, 0); c.set_source(g_); c.arc(0, 0, (x1 - x0) * .55, 0, tau); c.fill(); c.restore()
    off = base * (tilt + (1 - tilt) * pts[0][2])
    for i in range(n):
        (ax, ay, ga, ca), (cx, cy, gb, cb) = pts[i], pts[i + 1]
        t1, t0 = H - H * i / n, H - H * (i + 1) / n               # source rows
        a0, b0 = int(t0), min(H, int(math.ceil(t1)) + 1)
        if b0 <= a0:
            continue
        s = im.crop((0, a0, W, b0))
        dh_src = (t1 - t0) / k
        c.save()
        ky = (ay - cy) / dh_src
        c.transform(cairo.Matrix(1, 0, -(cx - ax) / max(dh_src, 1e-6), max(ky, 1e-3), cx, cy + off))
        _stamp(c, s, x0, (a0 - t0) / k, k)
        if ca > .05:                                              # the underside catches less light
            al = Image.merge("RGBa", [Image.new("L", s.size, 0)] * 3 + [s.getchannel("a").point(lambda q: int(q * .22 * ca))])
            _stamp(c, al, x0, (a0 - t0) / k, k)
        c.restore()
    c.restore()
    return u


def _stamp_at(c, im, x, y, x0, y0, k, a):
    c.save(); c.translate(x, y)
    _stamp(c, im, x0, y0, k, a)
    c.restore()


def tear(c, fn, t, x, y, rest=None, box=None, spread=.32, dur=1.5):
    """The drawing it came from is torn: the living drawing (fn paints it with its feet at (0, 0)) stiffens, splits along a ragged line and two paper halves
    sag and sink to rest y (default: its floor). They stay there as flat paper. t < 0 = alive. sound: rip at t = 0."""
    im, (x0, y0, x1, y1), k = _raster(c, fn, box, 6)
    if t <= 0:
        _stamp_at(c, im, x, y, x0, y0, k, 1.)
        return
    rest = y if rest is None else rest
    rng = Random(4)
    w, h = x1 - x0, y1 - y0
    zig = [(x0 + w * .5 + w * .05 * (1 if i % 2 else -1) * rng.uniform(.5, 1.2), y0 + h * i / 11) for i in range(12)]
    rip = ease(t / .28)
    for sd in (-1, 1):
        f = ease(seg(t, .22 + (.12 if sd > 0 else 0), dur - (0 if sd > 0 else .12)))
        flat = 1 - .80 * f
        sway = sin(f * pi * 2.2) * (1 - f) * w * .18
        c.save()
        c.translate(x + sd * w * (.03 * rip + spread * f) + sway, y + (rest - y) * f)
        c.rotate(sd * (.05 * rip + .30 * f * (1 - f) * 2))
        c.transform(cairo.Matrix(1 + .06 * f, 0, sd * .35 * f, flat, 0, 0))
        edge = [(px + sd * 0., py) for px, py in zig]
        far = x0 - 4 if sd < 0 else x1 + 4
        cut = max(2, int(2 + rip * 10))                           # the rip runs from the top down
        path(c, [(far, y0 - 4), (edge[0][0], y0 - 4), *edge, (edge[-1][0], y1 + 4), (far, y1 + 4)]); c.clip()
        _stamp(c, im, x0, y0, k)
        c.restore()
        c.save()                                                  # white torn edge
        c.translate(x + sd * w * (.03 * rip + spread * f) + sway, y + (rest - y) * f)
        c.rotate(sd * (.05 * rip + .30 * f * (1 - f) * 2))
        c.transform(cairo.Matrix(1 + .06 * f, 0, sd * .35 * f, flat, 0, 0))
        solid = [p for p in edge[:cut] if y0 + h * .02 < p[1] < y1 - h * .02]
        if len(solid) > 1:
            stroke(c, solid, "c9c4b6", w * .030, rip); stroke(c, [(a + sd * w * .006, b) for a, b in solid], "ffffff", w * .020, rip)
        c.restore()


def _lash(c, a, b, e, w, col, al=1.):
    """curved lash: w wide at a, a point at e"""
    pts = [tuple((1 - u) ** 2 * p + 2 * u * (1 - u) * q + u * u * r for p, q, r in zip(a, b, e)) for u in [i / 8 for i in range(9)]]
    nx, ny = pts[1][1] - pts[0][1], pts[0][0] - pts[1][0]
    d = math.hypot(nx, ny) or 1
    path(c, [(x + nx / d * w * .5 * (1 - i / 8), y + ny / d * w * .5 * (1 - i / 8)) for i, (x, y) in enumerate(pts)] + [(x - nx / d * w * .5 * (1 - i / 8), y - ny / d * w * .5 * (1 - i / 8)) for i, (x, y) in reversed(list(enumerate(pts)))])
    fill(c, col, al)


# =================================================================================================== EYES, WIND, TRANSITIONS
SWAP = dict(eyelid=.40, ink_blot=.55, gold_ripple=0.)             # moment (s) at which the picture may change under the effect


@_fx("shot", .8, "height of the frame", "frame", "eyelid blink transition close open eye cut dark")
def eyelid(c, x, y, t, size=1080, width=1920, night=0, seed=0):
    """Two dark curves close over the picture and open again: the transition of nolook, and every blink that matters. Fully closed at .40 s: change
    the set there (XF.SWAP['eyelid'])."""
    k = ease(t / .34) if t < .40 else 1 - ease((t - .46) / .34)
    c.rectangle(x, y, width, size); c.clip()
    col = "0d0b16" if night else "17121f"
    m = y + size * .56                                            # the lids meet a little under the middle
    for up in (1, -1):
        e0 = y - size * .30 if up > 0 else y + size * 1.30
        e = e0 + (m - e0) * k
        bow = size * .30 * (1 - k * .82) * up
        far = y - size * .5 if up > 0 else y + size * 1.5
        c.new_path(); c.move_to(x - 9, far); c.line_to(x - 9, e + bow * .9 * (1 if up > 0 else 1)); c.curve_to(x + width * .3, e - bow * .75, x + width * .7, e - bow * .75, x + width + 9, e + bow * .9)
        c.line_to(x + width + 9, far); c.close_path()
        ink(c, col); c.fill_preserve(); ink(c, "e8a88a", .55 * bell(k * .9)); c.set_line_width(size * .012); c.stroke()
        if up > 0 and k < .999:                                   # lashes
            for i in range(9):
                u = (i + .5) / 9
                bx = x + width * u
                v = 1 - u
                by = (e + bow * .9) * (v ** 3 + u ** 3) + (e - bow * .75) * (3 * v * v * u + 3 * v * u * u)
                _lash(c, (bx, by - size * .01), (bx + (u - .5) * size * .06, by + size * .05), (bx + (u - .5) * size * .20, by + size * .085), size * .028, col)
    if k > .97:
        c.rectangle(x, y, width, size); ink(c, col); c.fill()


def _blob(x, y, r, seed, n=22, rough=.22):
    rng = Random(seed + 31)
    ph = [rng.uniform(0, tau) for _ in range(3)]
    return [(x + cos(tau * i / n) * r * (1 + rough * (.5 * sin(3 * tau * i / n + ph[0]) + .35 * sin(5 * tau * i / n + ph[1]) + .3 * sin(8 * tau * i / n + ph[2]))),
             y + sin(tau * i / n) * r * (1 + rough * (.5 * sin(3 * tau * i / n + ph[0]) + .35 * sin(5 * tau * i / n + ph[1]) + .3 * sin(8 * tau * i / n + ph[2])))) for i in range(n)]


@_fx("shot", 1.2, "height of the frame", "frame", "ink blot transition spread drawing black cut splash")
def ink_blot(c, x, y, t, size=1080, width=1920, at_=None, next_=None, night=0, seed=0):
    """A drop of ink falls on the picture, spreads over everything (black at .55 s: change the set, XF.SWAP) and the new set opens inside the blot.
    next_=fn(c) paints the new picture: then call it for the whole 1.2 s over the OLD one. Without next_ the caller swaps at .55 s."""
    dry = "0a0910" if night else INKC
    ax, ay = at_ or (x + width * .5, y + size * .52)
    far = max(math.hypot(ax - p, ay - q) for p in (x, x + width) for q in (y, y + size)) * 1.32
    c.rectangle(x, y, width, size); c.clip()
    r1, r2 = far * ease(t / .55) ** 1.5, far * ease((t - .62) / .58) ** 1.4
    if t < .62:
        smooth(c, _blob(ax, ay, max(r1, .5), seed)); ink(c, dry); c.fill()
        rng = Random(seed + 3)
        for i in range(12):
            a, q = rng.uniform(0, tau), rng.uniform(1.12, 1.6)
            dot(c, ax + cos(a) * r1 * q, ay + sin(a) * r1 * q, size * rng.uniform(.006, .022) * bell(t / .62), dry)
    else:
        c.save()
        if next_:
            c.save(); smooth(c, _blob(ax, ay, max(r2, .5), seed + 7)); c.clip(); next_(c); c.restore()
        c.new_path(); c.rectangle(x, y, width, size); c.new_sub_path()
        smooth(c, _blob(ax, ay, max(r2, .5), seed + 7), new=False)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ink(c, dry); c.fill(); c.restore()


@_fx("shot", .9, "height of the frame", "frame", "gold ripple transition palm heal ring open cut")
def gold_ripple(c, x, y, t, size=1080, width=1920, at_=None, next_=None, night=0, seed=0):
    """A gold ripple opens from a palm at at_ and the next set is inside it: next_=fn(c) paints the new picture (call it over the old one for .9 s).
    Without next_: only the rings (a strong pulse)."""
    ax, ay = at_ or (x + width * .5, y + size * .55)
    far = max(math.hypot(ax - p, ay - q) for p in (x, x + width) for q in (y, y + size)) * 1.12
    r = far * ease(t / .85) ** 1.4
    c.rectangle(x, y, width, size); c.clip()
    if next_ and r > 1:
        c.save(); c.new_path(); c.arc(ax, ay, r, 0, tau); c.clip(); next_(c); c.restore()
    a = min(1, t / .06) * clamp((.9 - t) / .16)
    for q, w, al, col in ((1., .085, .22, HEAL[0]), (1., .045, .5, HEAL[1]), (1., .014, 1., HEAL[2]), (.86, .010, .7, HEAL[1]), (.72, .007, .45, HEAL[1])):
        c.new_path(); c.arc(ax, ay, max(.01, r * q), 0, tau); ink(c, col, al * a * (1 + .2 * night)); c.set_line_width(size * w); c.stroke()
    rng = Random(8 + seed)
    for i in range(18):
        b = rng.uniform(0, tau)
        star4(c, ax + cos(b) * r, ay + sin(b) * r, size * .03 * rng.uniform(.4, 1.) * a, HEAL[2], 1)


@_fx("hold", .5, "height of the frame", "frame", "eye open close up insert look see watch reflection cat lens")
def eye_insert(c, x, y, t, size=1080, width=1920, kind="human", skin="f1c7a3", iris="3b7ad8", inside=None, look=(0., 0.), shut=0., night=0, seed=0):
    """INSERT: one eye fills the picture and opens (.28 s). kind human | cat | lens (a camera: red light comes on). inside=fn(c, r) paints something very small
    in it, round (0, 0), r = radius of the pupil (the flying boy). look = where it looks, shut 0..1 closes it again."""
    c.rectangle(x, y, width, size); c.clip()
    cx, cy, R = x + width * .5, y + size * .53, size * .34
    k = ease(t / .28) * (1 - shut)
    appear = clamp(t / .04)
    if kind == "lens":
        ink(c, "14161d", appear); c.paint()
        for q, col in ((1.32, "2b2f3a"), (1.16, "14161d"), (1.05, "3a4050"), (.94, "0b0c12")):
            dot(c, cx, cy, R * q, col, appear)
        g = cairo.RadialGradient(cx - R * .2, cy - R * .25, 0, cx, cy, R * .86)
        g.add_color_stop_rgba(0, *rgb("5a6fb0"), appear); g.add_color_stop_rgba(.55, *rgb("232a52"), appear); g.add_color_stop_rgba(1, *rgb("090a14"), appear)
        c.new_path(); c.arc(cx, cy, R * .86, 0, tau); c.set_source(g); c.fill()
        for i in range(6):                                        # the shutter opens
            a = tau * i / 6
            c.save(); c.new_path(); c.arc(cx, cy, R * .62, 0, tau); c.clip()
            o = R * (.10 + .50 * k)
            path(c, [(cx + cos(a) * o, cy + sin(a) * o), (cx + cos(a + tau / 6) * o, cy + sin(a + tau / 6) * o), (cx + cos(a + tau / 6) * R, cy + sin(a + tau / 6) * R), (cx + cos(a) * R, cy + sin(a) * R)])
            fill(c, "1c2030", appear, "343a4e", size * .003); c.restore()
        red = appear * k * (.75 + .25 * sin(tau * t * 1.5))
        glow(c, x + width * .82, y + size * .2, size * .14, "ff3a2f", red); dot(c, x + width * .82, y + size * .2, size * .026, "ff5a4a", appear * (.25 + .75 * k))
        pr = R * .5
    else:
        sk = nt(skin if kind == "human" else "8d8790", night, .45)
        ink(c, sk, appear); c.paint()
        W_, H_ = R * 1.75, R * (.94 if kind == "human" else 1.05)
        up, lo = H_ * k, H_ * (.55 + .45 * k)
        if kind == "cat":
            rng = Random(4)
            for i in range(90):
                a, q = rng.uniform(0, tau), rng.uniform(1.3, 3.2)
                px, py = cx + cos(a) * R * q * 1.3, cy + sin(a) * R * q
                taper(c, [(px, py), (px + cos(a) * R * .16, py + sin(a) * R * .16)], R * .03, dk(sk, .22), .6, tail=1.)

        def lid(upper, lower):
            c.new_path(); c.move_to(cx - W_, cy + H_ * .12)
            c.curve_to(cx - W_ * .55, cy - upper * 1.28, cx + W_ * .45, cy - upper * 1.38, cx + W_, cy - H_ * .02)
            c.curve_to(cx + W_ * .5, cy + lower * 1.12, cx - W_ * .45, cy + lower * 1.18, cx - W_, cy + H_ * .12); c.close_path()
        c.save(); c.translate(0, -R * .10); lid(H_ * (.25 + .85 * k), 0); ink(c, dk(sk, .16), appear); c.fill(); c.restore()
        lid(up, lo * (.25 + .75 * k))
        c.save(); c.clip_preserve(); ink(c, "fffefa" if kind == "human" else "ffd23a", appear); c.fill()
        ix, iy = cx + look[0] * W_ * .35, cy + look[1] * H_ * .3 - R * .02
        ir = R * .80
        if kind == "human":
            dot(c, ix, iy, ir, dk(iris, .45), appear); dot(c, ix, iy, ir * .93, iris, appear)
            for i in range(26):
                a = tau * i / 26
                stroke(c, [(ix + cos(a) * ir * .5, iy + sin(a) * ir * .5), (ix + cos(a) * ir * .88, iy + sin(a) * ir * .88)], lt(iris, .35), ir * .025, .55 * appear)
            dot(c, ix, iy + ir * .35, ir * .55, lt(iris, .3), .45 * appear, .7)
            pr = ir * .52
            dot(c, ix, iy, pr, "10101c", appear)
        else:
            pr = ir * .62
            I.ell(c, ix, iy, pr * .42, ir * .95); fill(c, "10101c", appear)
        cx, cy = ix, iy
        dot(c, ix - ir * .36, iy - ir * .40, ir * .20, "ffffff", .95 * appear); dot(c, ix + ir * .34, iy + ir * .36, ir * .09, "ffffff", .8 * appear)
        c.restore()
        shade = H_ * .5
        c.save(); lid(up, lo * (.25 + .75 * k)); c.clip(); glow(c, cx, cy - up - shade * .2, W_ * 1.2, "2a1a2a", .35 * appear, .32); c.restore()
        c.new_path(); m = x + width * .5; n_ = y + size * .53
        c.move_to(m - W_ * 1.02, n_ + H_ * .13); c.curve_to(m - W_ * .55, n_ - up * 1.28, m + W_ * .45, n_ - up * 1.38, m + W_, n_ - H_ * .02)
        ink(c, "1d1420", appear); c.set_line_width(R * .11); c.stroke()
        if kind == "human":
            for i in range(6):
                u = .30 + .13 * i
                v = 1 - u
                bx = (m - W_ * 1.02) * v ** 3 + 3 * v * v * u * (m - W_ * .55) + 3 * v * u * u * (m + W_ * .45) + (m + W_) * u ** 3
                by = (n_ + H_ * .13) * v ** 3 + 3 * v * v * u * (n_ - up * 1.28) + 3 * v * u * u * (n_ - up * 1.38) + (n_ - H_ * .02) * u ** 3
                q = (u - .5) * R * .5
                s = -1 if k > .35 else 1                          # shut: the lashes point down
                _lash(c, (bx, by), (bx + q * .4, by + s * R * .14), (bx + q * 1.4, by + s * R * .25), R * .10, "1d1420", appear)
    if inside and k > .5:
        c.save(); c.translate(cx, cy); inside(c, pr); c.restore()
    return cx, cy, pr


@_fx("shot", .55, "size of the star", "centre", "tink look seen watched power off star small glass")
def tink(c, x, y, t, size=60, night=0, seed=0):
    """The drop cue: somebody LOOKS. A tiny cold star and a broken ring at the eye that opened (or on the flyer). One dry sound with it."""
    u = t / .55
    a = clamp(t / .03) * (1 - ease((u - .35) / .65))
    star4(c, x, y, size * (.55 + .55 * out3(u * 3)), "ffffff", a, .13)
    star4(c, x, y, size * (.3 + .3 * out3(u * 3)), "bfe9ff", a, .2, rot=pi / 4)
    for i in range(8):
        b = tau * i / 8 + .2
        r0 = size * (.5 + .55 * out3(u * 1.6))
        stroke(c, [(x + cos(b) * r0, y + sin(b) * r0), (x + cos(b) * (r0 + size * .20 * (1 - u)), y + sin(b) * (r0 + size * .20 * (1 - u)))], "eaf8ff" if night else "ffffff", size * .055, a)


@_fx("loop", 2.4, "height of the flyer", "centre", "wind trail leaves paper turn after flyer swirl invisible")
def wind_trail(c, x, y, t, size=360, path_=None, kind="leaves", n=16, k=1., night=0, seed=0):
    """What a flyer without magic leaves behind: leaves (kind leaves | paper | both) are pulled along, tumble and sink; three thin threads of air.
    path_ = older positions, OLDEST first, ending at (x, y) (fx.trail_points gives them)."""
    p = [tuple(q) for q in (path_ or [(x - size * 2.2 * (1 - i / 11), y + size * .3 * sin(i * .5)) for i in range(12)])]
    L = len(p) - 1

    def on(u):
        f = clamp(u) * L
        i = min(L - 1, int(f))
        return p[i][0] + (p[i + 1][0] - p[i][0]) * (f - i), p[i][1] + (p[i + 1][1] - p[i][1]) * (f - i)
    for j in range(3):
        pts = []
        for i in range(18):
            u = .15 + .75 * i / 17
            q = on(u)
            pts.append((q[0], q[1] + (j - 1) * size * .16 + size * .05 * sin(u * 9 + tau * t / 2.4 + j)))
        taper(c, pts, size * .016, nt("ffffff", night, .3), .55 * k, tail=.0)
    rng = Random(17 + seed)
    cols = ("d98a3a", "c0563a", "8fa83e", "e3b04a")
    for i in range(n):
        u0, r1, r2, r3 = (rng.random() for _ in range(4))
        u = (u0 + t / 2.4) % 1                                    # age: 0 = just picked up at the flyer
        q = on(1 - .92 * u)
        a = min(1, u * 9) * clamp((1 - u) * 3) * k
        w = tau * (t / 2.4 * (1 + int(r1 * 2)) + r2)
        px, py = q[0] + cos(w) * size * .10 * (1 + u), q[1] + (r3 - .5) * size * .45 + sin(w) * size * .10 + size * .35 * u * u
        s = size * (.028 + .022 * r1)
        paper = kind == "paper" or kind == "both" and i % 2
        with at(c, px, py, 1, w * 1.0 + r3 * 6):
            c.scale(1, .35 + .65 * abs(cos(w + r1 * 3)))
            if paper:
                path(c, [(-s, -s * 1.3), (s, -s * 1.3), (s, s * 1.3), (-s, s * 1.3)]); fill(c, nt("fffdf4", night), a, nt("8d8790", night), max(.8, s * .09))
            else:
                c.new_path(); c.move_to(-s * 1.5, 0); c.curve_to(-s * .5, -s * 1.1, s * .8, -s * .8, s * 1.5, 0); c.curve_to(s * .8, s * .8, -s * .5, s * 1.1, -s * 1.5, 0)
                col = nt(cols[i % 4], night); fill(c, col, a, dk(col, .4), max(.8, s * .10)); stroke(c, [(-s * 1.8, 0), (s * 1.1, 0)], dk(col, .4), s * .10, a)


@_fx("shot", 2.8, "height the sheets reach", "ground", "paper sheets burst letters fly notes music up flutter")
def paper_burst(c, x, y, t, size=500, n=18, lines="music", col="fffdf4", night=0, seed=0):
    """Sheets of paper go up from (x, y), turn over and flutter down, gone before the floor. lines music | text | letter (envelopes, like birds)."""
    rng = Random(23 + seed)
    cc = nt(col, night)
    for i in range(n):
        a, v, sp, ph, dl = rng.uniform(-1., 1.), rng.uniform(.6, 1.), rng.uniform(.6, 1.4), rng.uniform(0, tau), rng.random() * .12
        u = (t - dl) / 2.55
        if not 0 < u < 1:
            continue
        rise = out3(min(1, u * 3.2))
        h = size * v * rise - size * .85 * v * ease(clamp((u - .28) / .72))
        px = x + a * size * .85 * out3(u * 1.7) + size * .07 * sin(u * 9 * sp + ph) * clamp(u * 3)
        s = size * .062 * min(1, u * 14)
        al = clamp((1 - u) * 5)
        with at(c, px, y - h, 1, .9 * sin(u * 7 * sp + ph)):
            f = cos(u * 11 * sp + ph)
            c.scale(1, math.copysign(max(.14, abs(f)), f))
            hh = s * (.62 if lines == "letter" else 1.32)
            path(c, [(-s, -hh), (s, -hh), (s, hh), (-s, hh)]); fill(c, cc if f > 0 else dk(cc, .1), al, nt("7d7888", night), max(.9, s * .06))
            if lines == "letter":
                stroke(c, [(-s, -hh), (0, hh * .15), (s, -hh)], nt("7d7888", night), s * .07, al); dot(c, 0, hh * .12, s * .16, nt("c23b32", night), al)
            else:
                for j in range(5):
                    yy = -hh * .72 + j * hh * .36
                    stroke(c, [(-s * .74, yy), (s * (.74 if lines == "music" or j % 2 else .3), yy)], nt("6a6578", night), s * .05, .8 * al)
                    if lines == "music":
                        dot(c, -s * .5 + (j * .37 % 1) * s, yy - s * .06, s * .10, nt("33303e", night), al, .8)


def phone_lights(c, spots, t, off=None, r=3.2, at_=None, speed=900., col="dff0ff", k=1.):
    """The small lights of phones in a dark crowd: spots = [(x, y)] or [(x, y, r)]; each trembles a little. off = clock of the wave (seconds since the first
    phone goes dark, None = all on): it runs out from at_ with `speed` px/s. Returns how many are still on."""
    rng = Random(3)
    on = 0
    ax, ay = at_ or (sum(s[0] for s in spots) / len(spots), max(s[1] for s in spots))
    for s in spots:
        q, w = rng.random(), rng.uniform(.6, 1.5)
        a = 1. if off is None else 1 - clamp((off - math.hypot(s[0] - ax, s[1] - ay) / speed - q * .35) / .10)
        if a <= 0:
            continue
        on += 1
        px, py, rr = s[0] + r * .4 * sin(t * 2 * w + q * 9), s[1] + r * .4 * cos(t * 1.7 * w + q * 7), s[2] if len(s) > 2 else r
        glow(c, px, py, rr * 5, col, .55 * a * k)
        I.rrect(c, px - rr * .7, py - rr, rr * 1.4, rr * 2, rr * .3); ink(c, "f6fbff", a * k); c.fill()
    return on


# =================================================================================================== GLASS (the roof of the arena)
GLASS = ("bfe3ee", "e9f8fc", "5f93a8")


def _shard(c, x, y, r, seed, rot=0., flat=1., a=1., night=0, gl=0.):
    """one piece of broken glass: 3-5 corners, light edge on one side, glint"""
    rng = Random(seed)
    n = rng.choice((3, 4, 4, 5))
    pts = []
    for i in range(n):
        b = tau * (i + rng.uniform(-.28, .28)) / n
        q = r * rng.uniform(.55, 1.15)
        px, py = cos(b) * q * 1.0, sin(b) * q * .72 * flat
        pts.append((x + px * cos(rot) - py * sin(rot), y + px * sin(rot) + py * cos(rot)))
    path(c, pts); ink(c, nt(GLASS[0], night, .45), .62 * a); c.fill_preserve(); ink(c, nt(GLASS[2], night, .3), .95 * a); c.set_line_width(max(1., r * .05)); c.stroke()
    m = (sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n)
    q = [(p[0] + (m[0] - p[0]) * .22, p[1] + (m[1] - p[1]) * .22) for p in pts]
    if r > 3:
        path(c, [q[0], q[1], m]); ink(c, "ffffff", .55 * a); c.fill()
        stroke(c, [pts[0], pts[1]], "ffffff", max(1., r * .07), .95 * a)
    if gl > .02:
        star4(c, *pts[0], r * .9 * gl, "ffffff", a * gl, .13)


@_fx("loop", 5., "length of the shard", "centre", "glass shard big hang broken roof danger sharp stop")
def glass_shard(c, x, y, t, size=220, tip=1.3, night=0, seed=0):
    """One big shard that hangs in the stopped air, tip = its direction (rad, pi/2 = straight down at somebody's hood). Only a line of light walks over it.
    For a falling one move x, y yourself."""
    cs, sn = cos(tip), sin(tip)
    w = .23
    P = lambda u, v: (x + (u * cs - v * sn) * size, y + (u * sn + v * cs) * size)
    out = [P(.55, .02), P(.05, w), P(-.32, w * .72), P(-.45, .05), P(-.28, -w * .8), P(.12, -w * .62)]
    path(c, out); ink(c, nt(GLASS[0], night, .4), .55); c.fill_preserve(); ink(c, nt(GLASS[2], night, .3)); c.set_line_width(max(1.4, size * .016)); c.stroke()
    path(c, [P(.55, .02), P(.05, w), P(-.32, w * .72), P(-.24, w * .45), P(.05, w * .62)]); ink(c, "ffffff", .55); c.fill()
    path(c, [P(.40, -.02), P(-.30, -w * .28), P(-.28, -w * .52), P(.10, -w * .40)]); ink(c, "ffffff", .28); c.fill()
    c.save(); path(c, out); c.clip()
    u = -.7 + 1.6 * (t / 5.)
    path(c, [P(u, -.4), P(u + .09, -.4), P(u + .25, .4), P(u + .16, .4)]); ink(c, "ffffff", .75); c.fill(); c.restore()
    star4(c, *P(.55, .02), size * .16 * (.55 + .45 * sin(tau * t / 5. * 2)), "ffffff", 1, .12)


@_fx("hold", 4., "height of the roof on the picture", "frame", "glass roof crack break shatter shards fall arena hall ceiling hang stop")
def glass_roof(c, x, y, t, size=330, width=1920, at_=(.5, .55), taper_=.62, cols=8, rows_=3, fall=900., n=110, broken=1.7, frame=None, night=0, seed=0):
    """A glass roof breaks, seen from inside: x, y = its top-left, the far edge is on top (taper_ = its width there). 0-.7 s: cracks run from at_ (0..1, 0..1) over
    the panes; .7 s: it bursts; shards rain down over `fall` px. STOPPED world: keep t constant (.95-1.25 = a sky of hanging glass), glints come from
    fx.hang_dust. After about 2.3 s only a hole with teeth stays. frame = colour: draws the roof itself (sky panes + steel), None = the set has a roof.
    Then fx.glass_rain on the seats."""
    H = size
    def P(u, v):                                                  # u 0..1 across, v 0 far (top) .. 1 near
        v = max(0., v)
        k = taper_ + (1 - taper_) * v ** 1.25
        return x + width * (.5 + (u - .5) * k), y + H * v ** 1.12
    grow = clamp(t / .10)
    if frame:
        path(c, [P(0, 0), P(1, 0), P(1, 1), P(0, 1)]); ink(c, nt("a9d4e8", night), grow); c.fill()
        for i in range(cols):
            if i % 3 == 0:
                u = i / cols
                path(c, [P(u + .01, .1), P(u + .05, .1), P(u + .10, .9), P(u + .04, .9)]); ink(c, "ffffff", .30 * grow); c.fill()
    rng = Random(40 + seed)
    au, av = at_
    # cracks: a star of broken lines with rings
    arms = []
    for i in range(15):
        a = tau * (i + rng.uniform(-.3, .3)) / 15
        q, L, pts = 0., rng.uniform(.55, 1.1), [(au, av)]
        while q < L:
            q += rng.uniform(.05, .10); a += rng.uniform(-.30, .30)
            pts.append((au + cos(a) * q * .55, av + sin(a) * q))
        arms.append((L, pts))
    k = out3(t / .62) * grow

    c.save(); path(c, [P(0, 0), P(1, 0), P(1, 1), P(0, 1)]); c.clip()
    for L, pts in arms:
        m = 1 + k * (len(pts) - 1)
        seg_ = [P(clamp(u), clamp(v)) for u, v in pts[:int(m)]]
        if int(m) < len(pts):
            (u0, v0), (u1, v1) = pts[int(m) - 1], pts[int(m)]
            f = m - int(m)
            seg_.append(P(clamp(u0 + (u1 - u0) * f), clamp(v0 + (v1 - v0) * f)))
        stroke(c, seg_, nt("4c7486", night, .3), size * .016, .75); stroke(c, seg_, "ffffff", size * .009, 1)
    for ring in (.16, .34):
        if k > ring + .2:
            q = [P(clamp(au + cos(tau * i / 15 + .1) * ring * .55 * rng.uniform(.8, 1.2)), clamp(av + sin(tau * i / 15 + .1) * ring * rng.uniform(.8, 1.2))) for i in range(15)]
            stroke(c, q + q[:1], "ffffff", size * .007, clamp((k - ring - .2) * 6))
    hole = out3((t - .70) / .35)
    if hole > 0:                                                  # the hole: night sky or bright day, with teeth
        hr = Random(77 + seed)
        q = []
        for i in range(34):
            a = tau * i / 34
            R = (.62 if i % 2 else .44) * hr.uniform(.85, 1.15) * hole * broken * .62
            q.append(P(clamp(au + cos(a) * R * .62, -.02, 1.02), clamp(av + sin(a) * R, -.02, 1.02)))
        path(c, q)
        ink(c, "16204a" if night else "dff3fb", 1); c.fill_preserve(); ink(c, "ffffff"); c.set_line_width(size * .014); c.stroke_preserve(); ink(c, nt("4c7486", night, .3)); c.set_line_width(size * .005); c.stroke()
        if night:
            for i in range(26):
                px, py = P(hr.random(), hr.random())
                if c.in_fill(px, py):
                    dot(c, px, py, size * .005, "ffffff")
    c.restore()
    if frame:
        for i in range(cols + 1):
            stroke(c, [P(i / cols, 0), P(i / cols, 1)], nt(frame, night), size * (.028 if i % (cols // 2) else .045), grow)
        for j in range(rows_ + 1):
            stroke(c, [P(0, j / rows_), P(1, j / rows_)], nt(frame, night), size * (.022 + .02 * j / rows_), grow)
    if t > .70:
        items = []
        for i in range(n):
            u, v = clamp(au + rng.gauss(0, .24), .02, .98), clamp(av + rng.gauss(0, .30), .03, 1.)
            r1, r2, r3, big = rng.random(), rng.random(), rng.random(), rng.random()
            d = .70 + .20 * math.hypot((u - au) * 1.2, v - av) + .05 * r1
            q = t - d
            if q <= 0:
                continue
            px, py = P(u, v)
            z = .45 + .85 * v                                     # near shards are bigger and fall faster on the picture
            dy = fall * z * (.5 * 2.1 * q * q + .10 * q * r2)
            if dy > fall * z:
                continue
            items.append((z, px + (u - au) * 260 * q * z, py + dy, size * (.030 + .10 * big ** 3) * z, i, r3 * tau + q * (r1 - .5) * 9, .35 + .65 * abs(cos(q * (2 + 5 * r2) + r3 * 6)), clamp(q / .04)))
        for z, px, py, r, i, ro, fl, a in sorted(items):
            _shard(c, px, py, r, i + 9 + seed, ro, fl, a, night, max(0., sin(i * 2.7 + t * 5)) ** 10)


@_fx("hold", 2.2, "height of the bursts", "ground", "glass rain land shatter seats floor bits crash broken")
def glass_rain(c, x, y, t, size=150, width=900, n=34, rows_=1, step=60, night=0, seed=0):
    """All the glass lands: streaks from above (.0-.25 s), every piece bursts on the line y (x = middle, width px; rows_ lines `step` px apart for the rows of seats)
    and a glittering litter stays. t = 0 is the moment the first ones arrive, just after the snap."""
    rng = Random(61 + seed)
    for row in range(rows_):
        for i in range(n):
            px, d, r1, r2 = x + (rng.random() - .5) * width, rng.random() ** 1.5 * .55 + row * .04, rng.random(), rng.random()
            fy = y - (rows_ - 1 - row) * step + rng.uniform(-.38, .38) * max(step, .3 * size)      # litter over the whole floor, not on a line
            q = t - d
            if -.16 < q < 0 and t > 0:
                py = fy + q / .16 * size * 5
                a = clamp(t / .04)
                taper(c, [(px, py - size * .8), (px, py)], size * .035, "ffffff", .55 * a, head=.8)
                _shard(c, px, py, size * (.07 + .10 * r1), i + 3, r2 * 6, .8, a, night)
            elif q >= 0:
                b = Random(i * 13 + row)
                for j in range(6):
                    vx, vy, s = b.uniform(-1, 1), b.uniform(.5, 1.25), size * b.uniform(.018, .055)
                    T = vy * .52
                    f = min(1., q / T)
                    hx, hy = px + vx * size * .75 * f, fy + b.uniform(-.2, .2) * max(step, .3 * size) * f - vy * size * 1.1 * 4 * f * (1 - f) * .55
                    _shard(c, hx, hy, s, i * 6 + j, b.random() * 6 + (f * 7 if f < 1 else 0), .9 if f < 1 else .42, 1, night, (max(0., sin(t * 3 + i + j * 2)) ** 14 if f >= 1 else 0))
                if q < .18:
                    star4(c, px, fy - size * .05, size * .24 * bell(q / .18), "ffffff", .9, .14, n=4)


# =================================================================================================== INK CREATURES (drawn; metres, y up; t = running clock: 8 fps wobble)
class _Ink:
    """draws in ink on a la_objects Pen: black outline about twice as thick as ours, paper-white fill, points jump a little 8 times a second"""

    def __init__(self, p, t, unit=1., seed=0):
        self.p, self.t, self.u, self.k = p, t, unit, int(t * BOIL) % 4 * 131 + seed
        self.w = max(1.8 / p.m, .014 * unit)
        self.n = 0

    def j(self, pts, a=.006):
        self.n += 1
        r = Random(self.k + self.n * 17)
        return [(x + r.uniform(-a, a) * self.u, y + r.uniform(-a, a) * self.u) for x, y in pts]

    def shape(self, pts, fill_=PAPER, w=1., smooth_=True, closed=True):
        q = [(x, -y) for x, y in self.j(pts)]
        c = self.p.c
        smooth(c, q, closed) if smooth_ else path(c, q, closed)
        if fill_ and closed:
            ink(c, self.p.col(fill_)); c.fill_preserve()
        ink(c, INKC if not self.p.night else "08070d"); c.set_line_width(self.w * w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

    def line(self, pts, w=1.):
        self.shape(pts, None, w, closed=False)

    def tube(self, pts, r, fill_=PAPER, caps=True):
        """a limb or a snake: outlined band of radius r along pts, no folds in tight turns"""
        q = [(x, -y) for x, y in self.j(pts, .004)]
        c = self.p.c
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND if caps else cairo.LINE_CAP_BUTT)
        for w, col in ((2 * r + self.w, INKC if not self.p.night else "08070d"), (2 * r - self.w, self.p.col(fill_))):
            smooth(c, q, False); ink(c, col); c.set_line_width(w); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND)

    def dot(self, x, y, rx, ry=None, fill_=INKC, w=0.):
        c = self.p.c
        I.ell(c, x, -y, rx, ry or rx); ink(c, self.p.col(fill_))
        if w:
            c.fill_preserve(); ink(c, INKC); c.set_line_width(self.w * w); c.stroke()
        else:
            c.fill()

    def hand(self, x, y, s, ang=0., open_=.6, flip=1):
        """a bunch of bananas: palm at (x, y), s = its size, ang = direction of the fingers (rad, y up)"""
        def T(a, b):
            b *= flip
            return x + (a * cos(ang) - b * sin(ang)) * s, y + (a * sin(ang) + b * cos(ang)) * s
        g = .30 + .28 * open_
        for a, ln, bend in ((.95 + .5 * open_, 1.3, .30), (-1.45 * g, 1.75, -.4), (-.5 * g, 2.05, -.34), (.45 * g, 1.95, -.28)):
            f = []
            for u, v in ((0, -.34), (ln * .5, -.44 + bend * .3), (ln * .92, -.22 + bend), (ln * 1.06, bend), (ln * .88, .16 + bend), (ln * .45, .34 + bend * .2), (0, .34)):
                u += .3
                f.append(T(u * cos(a) + v * sin(a), -u * sin(a) + v * cos(a)))
            self.shape(f, w=.8)
            u = ln * 1.02 + .3
            self.dot(*T(u * cos(a) + bend * sin(a), -u * sin(a) + bend * cos(a)), .10 * s)
        self.shape([T(.1 + .55 * cos(tau * i / 8), .5 * sin(tau * i / 8)) for i in range(8)], w=.8)


@_obj((.52, .46), dict(head=(.16, .36), back=(-.05, .27), hand=(.27, .02)), "ink cat drawn animal bored hands pet", ("sit", "walk", "wave", "stretch"), "base", "ink")
def ink_cat(p, v, t=0., look=0.):
    """The first drawing that lived: a bored cat, four strokes, tiny HUMAN hands for front paws. Never in a hurry. Views sit, walk (move it .25 m/s), wave, stretch."""
    k = _Ink(p, t, .5)
    s = sin(tau * t * .35)
    walk = v == "walk"
    ph = tau * t * 1.1
    by = .20 if walk else .17
    # tail
    k.line([(-.17, by - .02), (-.27, by + .04), (-.25 + .02 * s, by + .16), (-.33 + .03 * s, by + .22)], 2.6)
    if walk or v == "stretch":
        for i, x in enumerate((-.15, -.09, .10, .15)):
            dx = .045 * sin(ph + i * 2.2) if walk else (.10 if i > 1 else 0)
            up = .015 * max(0, cos(ph + i * 2.2)) if walk else 0
            if i > 1:
                k.line([(x, by), (x + dx, .045 + up)], 1.4); k.hand(x + dx + .005, .03 + up, .026, -.2, .5)
            else:
                k.shape([(x - .025, by), (x + dx - .03, .012 + up), (x + dx + .035, .010 + up), (x + .03, by)], w=1.)
        if v == "stretch":
            k.shape([(-.20, .23), (-.10, .27), (.05, .17), (.17, .10), (.18, .05), (.05, .08), (-.08, .12), (-.20, .13)])
            hx, hy = .20, .17
        else:
            k.shape([(-.20, .20), (-.12, .27), (.04, .26), (.16, .27), (.18, .19), (.08, .13), (-.10, .13), (-.19, .14)])
            hx, hy = .21, .31
    else:
        k.shape([(-.17, .01), (-.19, .10), (-.12, .22), (0, .31), (.11, .32), (.13, .18), (.13, .01), (0, -.002)])
        k.line([(-.14, .015), (-.05, .02), (-.02, .09)], .9)
        hx, hy = .10, .38
        lift = v == "wave"
        k.line([(.10, .19), (.11, .05)], 1.5); k.hand(.115, .03, .028, -.35, .4)
        if lift:
            w = .35 * sin(tau * t * 1.6)
            k.line([(.12, .20), (.20, .22), (.235, .30)], 1.7); k.hand(.24, .325, .032, 1.4 + w, 1.)
        else:
            k.line([(.05, .18), (.055, .05)], 1.5); k.hand(.06, .028, .028, -.35, .4)
    for sd in (-1, 1):
        k.shape([(hx + sd * .035 - .02, hy + .055), (hx + sd * .07, hy + .135), (hx + sd * .085, hy + .035)], smooth_=False)
    k.shape([(hx + .10 * cos(a), hy + .082 * sin(a)) for a in [tau * i / 9 for i in range(9)]])
    for sd in (-1, 1):                                            # half shut eyes: bored
        ex, ey = hx + .012 + sd * .038, hy + .012
        k.dot(ex, ey, .021, .021, PAPER, .8); k.dot(ex + .006 + .008 * look, ey - .004, .009)
        k.p.c.new_path(); k.p.c.arc(ex, -ey, .022, pi, tau); k.p.c.close_path(); ink(k.p.c, p.col(PAPER)); k.p.c.fill()
        k.line([(ex - .024, ey + .001), (ex + .024, ey + .001)], .9)
    k.dot(hx + .014, hy - .022, .008, .006)
    k.line([(hx - .012, hy - .040), (hx + .014, hy - .034), (hx + .040, hy - .041)], .7)
    for sd in (-1, 1):
        for q in (-.004, .010):
            k.line([(hx + sd * .065, hy - .02 + q), (hx + sd * .135, hy - .024 + q * 3)], .45)


def _brows(k, cx, y, w, brow, th, dx):
    """two thick lines: brow -1 = angry \\ / .. 0 flat .. +1 = sorry / \\"""
    for sd in (-1, 1):
        a = .30 * brow * w
        k.line([(cx + sd * dx * .30, y + a), (cx + sd * dx * .85, y + a * .15 + .03 * w), (cx + sd * dx * 1.45, y - a)], th)


@_obj((3.9, 3.6), dict(chin=(0, .15), nose=(0, 1.02), brow_l=(-.62, 2.12), brow_r=(.62, 2.12), eye=(.62, 1.62), neck=(0, 2.6)), "ink dragon head monster angry sorry eyebrows close giant", ("front",), "chin", "ink")
def dragon_head(p, v, t=0., brow=-1., open_=.25, look=(0., -.3), wet=0., drip=1., s=1.):
    """The dragon's head from the front, close. brow -1 = the two angry lines \\\\ / .. +1 = sorry / \\\\ (the mouth follows), wet 0..1 = eyes fill, open_ = jaw, look = pupils,
    s = size factor (1 = 3.9 m between the horns). Grips brow_l / brow_r: put the pen there. Everything black drips."""
    p.c.scale(s, s)
    k = _Ink(p, t, 3.)
    br = sin(tau * t * .22)
    for sd in (-1, 1):                                            # horns, ear fins
        k.shape([(sd * .75, 2.45), (sd * 1.05, 2.95), (sd * 1.75, 3.45), (sd * 1.45, 2.75), (sd * 1.10, 2.25)])
        k.line([(sd * 1.02, 2.62), (sd * 1.26, 2.50)], .7); k.line([(sd * 1.22, 2.90), (sd * 1.46, 2.76)], .7)
        dy = .10 * max(0, brow)
        k.shape([(sd * 1.15, 1.95), (sd * 1.75, 2.10 - 4 * dy), (sd * 1.95, 1.80 - 5 * dy), (sd * 1.60, 1.70 - 2 * dy), (sd * 1.78, 1.38 - 3 * dy), (sd * 1.15, 1.45)])
    jaw = .10 + .62 * open_
    if open_ > .02:                                               # lower jaw + mouth
        k.shape([(-.78, .72), (-.70, .35 - jaw * .5), (-.32, .02 - jaw * .55), (.32, .02 - jaw * .55), (.70, .35 - jaw * .5), (.78, .72)])
        k.shape([(-.62, .74), (-.52, .40 - jaw * .4), (0, .18 - jaw * .45), (.52, .40 - jaw * .4), (.62, .74)], "24212c")
        k.shape([(-.30, .24 - jaw * .38), (0, .40 - jaw * .30), (.30, .24 - jaw * .38), (0, .16 - jaw * .42)], "b9b4c4", .6)
        for x in (-.40, -.15, .15, .40):
            k.shape([(x - .07, .30 - jaw * .38 + abs(x) * .4), (x, .48 - jaw * .38 + abs(x) * .4), (x + .07, .30 - jaw * .38 + abs(x) * .4)], smooth_=False, w=.7)
    # skull
    k.shape([(-.55, 2.62), (0, 2.74), (.55, 2.62), (1.12, 2.25), (1.22, 1.70), (.98, 1.25), (.92, .92), (.62, .66), (0, .56), (-.62, .66), (-.92, .92), (-.98, 1.25), (-1.22, 1.70), (-1.12, 2.25)])
    for i in range(3):                                            # plates on the forehead
        k.line([(-.16 + i * .02, 2.62 - i * .15), (0, 2.55 - i * .15), (.16 - i * .02, 2.62 - i * .15)], .8)
    if open_ > .02:
        for x in (-.52, -.26, .26, .52):
            k.shape([(x - .09, .70 - .04 * (1 - abs(x))), (x, .42 + .10 * abs(x)), (x + .09, .70 - .04 * (1 - abs(x)))], smooth_=False, w=.8)
    else:
        q = -.16 * clamp(brow)
        k.line([(-.70, .80 + q), (-.35, .84 - .3 * q), (0, .76 - .6 * q), (.35, .84 - .3 * q), (.70, .80 + q)], 1.2)
        for sd in (-1, 1):
            if brow < .3:
                k.shape([(sd * .52, .80), (sd * .46, .56), (sd * .38, .82)], smooth_=False, w=.8)
    for sd in (-1, 1):                                            # nostrils
        k.dot(sd * .26, 1.03 + .01 * br, .105, .075)
        k.line([(sd * .14, 1.17), (sd * .30, 1.22), (sd * .44, 1.12)], .9)
        for q in range(3):
            k.dot(sd * (.62 + .10 * q), 1.02 + .07 * (q % 2), .02)
        # eyes
        ex, ey, R = sd * .62, 1.64, .36
        k.dot(ex, ey, R, R * (1.02 if brow > 0 else .92), "fffef8", 1.)
        px, py = ex + look[0] * .16, ey + look[1] * .14
        k.dot(px, py, R * (.44 + .14 * clamp(brow)))
        k.dot(px - .06, py + .08, .055, fill_="ffffff")
        if brow > 0:
            k.dot(px + .07, py - .07, .03 * brow, fill_="ffffff")
        if brow < 0:                                              # the angry lid cuts the eye
            c = p.c
            c.save(); I.ell(c, ex, -ey, R * 1.02, R); c.clip()
            a = -brow
            path(c, [(ex - .6, -(ey + .6)), (ex + .6, -(ey + .6)), (ex + .45, -(ey + (.10 + .20 * a * sd))), (ex - .45, -(ey + (.10 - .20 * a * sd)))])
            ink(c, p.col(PAPER)); c.fill_preserve(); ink(c, INKC); c.set_line_width(k.w); c.stroke(); c.restore()
        if wet > 0:
            I.ell(p.c, ex, -(ey - R * .72), R * .62, R * .20 * wet); ink(p.c, p.col("bfe3f5"), .95); p.c.fill()
            if wet > .6:
                u = (t * .45 + (.5 if sd > 0 else 0)) % 1
                x, y = ex + sd * .16, ey - R - .75 * u * u
                p.c.new_path(); p.c.move_to(x, -(y + .13)); p.c.curve_to(x + .10, -(y - .02), x + .07, -(y - .11), x, -(y - .11)); p.c.curve_to(x - .07, -(y - .11), x - .10, -(y - .02), x, -(y + .13))
                ink(p.c, p.col("bfe3f5"), bell(u) ** .5); p.c.fill_preserve(); ink(p.c, INKC, bell(u) ** .5); p.c.set_line_width(k.w * .7); p.c.stroke()
    _brows(k, 0, 2.14, .95, brow, 4.6, .62)
    if drip > 0:
        for i, (x, y0) in enumerate(((-.80, .72), (.45, .60), (.95, 1.25), (-1.62, 1.75), (.05, .56))):
            u = (t * .55 + i * .37) % 1
            L = .10 + .25 * ease(u * 1.6)
            if u < .62:
                k.shape([(x - .035, y0), (x - .045, y0 - L), (x, y0 - L - .06), (x + .045, y0 - L), (x + .035, y0)], INKC, .3)
            else:
                w = (u - .62) / .38
                k.dot(x, y0 - L - 1.6 * w * w, .05, .075)


@_obj((12.5, 25.), lambda v, h=20., **q: dict(head=(3.0, h * .80), rail=(0., h * .93), foot=(0., 0.)), "ink dragon lighthouse coil squeeze wrap big monster", ("front",), "base", "ink")
def ink_dragon(p, v, t=0., h=20., r=2.3, brow=-1., tight=0., layer="both", open_=.3, turns=3, hold_lamp=0., wet=0.):
    """The dragon wound round a tower: base = foot of the tower, h = height of its gallery (m), r = radius of the tower at half height. Draw layer="back", the tower
    (ob.lighthouse with the same h and r), layer="front". tight 0..1 = it squeezes. brow, wet, open_ as in dragon_head. hold_lamp=1: its hands turn the lamp."""
    k = _Ink(p, t, 9.)
    br = .06 * sin(tau * t * .3)
    R = r * (1.75 - .35 * tight) + br
    w0 = 1.25
    Y0, Y1 = .6, h * .76
    N = turns * 24

    def at_(u):                                                   # u 0 tail .. 1 neck
        a = tau * turns * u - .6
        taper_ = min(1., .25 + u * 3.2)
        return R * (1.10 - .22 * u) * sin(a), Y0 + (Y1 - Y0) * u + .25 * cos(a), cos(a), w0 * taper_

    def mid(i0, i1):
        return [at_(i / N)[:2] for i in range(i0, i1 + 1)]
    runs, i = [], 0
    while i < N:                                                  # stretches in front of / behind the tower
        f = at_((i + .5) / N)[2] >= 0
        j = i
        while j < N and (at_((j + .5) / N)[2] >= 0) == f:
            j += 1
        runs.append((f, i, j)); i = j
    if layer in ("both", "back"):
        k.line([(-R * .9, .5), (-R * 1.7, .2), (-R * 2.0, .9), (-R * 2.35, .6)], 4.)
        k.shape([(-R * 2.25, .65), (-R * 2.75, 1.0), (-R * 2.70, .2)], smooth_=False)
        for f, a, b in runs:
            if not f:
                k.tube(mid(max(0, a - 1), min(N, b + 1)), at_((a + b) / 2 / N)[3], "cfccd6")
    if layer in ("both", "front"):
        for f, a, b in runs:
            if f:
                w = at_((a + b) / 2 / N)[3]
                q = mid(max(0, a - 1), min(N, b + 1))
                for i in range(2, len(q) - 3, 3):                 # spikes behind the band, plates on it
                    (x0, y0), (x1, y1) = q[i], q[i + 2]
                    k.shape([(x0, y0 + w * .9), ((x0 + x1) / 2 - .1, (y0 + y1) / 2 + w + .75), (x1, y1 + w * .9)], smooth_=False, w=.9)
                k.tube(q, w)
                for i in range(1, len(q) - 1, 2):
                    (x0, y0) = q[i]
                    k.line([(x0 + .08, y0 - w * .93), (x0 - .02, y0 - w * .6), (x0 + .10, y0 - w * .30)], .7)
        x, y, _, w = at_(1.)
        hx, hy = 3.0, h * .80
        k.tube([(x, y), (x + .3, y + 1.3), (hx - .9, hy + 1.6), (hx, hy + 1.7)], w * .92)
        for sd, gx in ((-1, -r * .78), (1, r * .30)):             # banana hands on the gallery rail
            gy = h * (.955 if not hold_lamp else 1.03)
            k.tube([(x + .3 + sd * .5, y + 1.2), (gx + sd * .75, gy - 1.5), (gx, gy)], .30)
            k.hand(gx, gy, .50, pi / 2 + sd * -.25, .4, sd)
        c = p.c
        c.save(); c.translate(hx, -hy)
        q = type(p)(c, p.m, p.d, p.night)
        dragon_head.__wrapped__(q, "front", t=t, brow=brow, open_=open_, wet=wet, s=1.35)
        c.restore()


@_obj((9., 25.6), lambda v, h=20., **q: dict(rail=(0., h * .93), lamp=(0., h * 1.10), door=(0., 0.), top=(0., h * 1.28)), "lighthouse tower harbour lamp sea beacon", ("front",), "base", "stand")
def lighthouse(p, v, h=20., r=2.3, lit=1., t=0.):
    """Red and white lighthouse, h = height of the gallery (a real one: 20-40). lamp = where fx.light_beam starts. The width at the foot is r * 1.35."""
    f = lambda y: r * (1.35 - .62 * y / h)
    p.box(-r * 1.9, 0, r * 1.9, .7, "8f8a86", .05)
    n = 5
    for i in range(n):
        y0, y1 = .7 + (h * .9 - .7) * i / n, .7 + (h * .9 - .7) * (i + 1) / n
        p.poly([(-f(y0), y0), (f(y0), y0), (f(y1), y1), (-f(y1), y1)], "f6f1e6" if i % 2 else "d2453c")
    c = p.c
    path(c, [(f(.7) * .35, -.7), (f(.7), -.7), (f(h * .9), -h * .9), (f(h * .9) * .35, -h * .9)]); ink(c, "1a1430", .13); c.fill()
    for i in range(3):
        y = h * (.28 + .2 * i)
        p.box(-.35, y, .35, y + 1.1, "33475e", .3); p.box(-.35, y + .5, .35, y + .56, "f6f1e6", 0, 0)
    p.box(-.75, .7, .75, 2.9, "6b3a2a", .3); p.dot = None
    p.box(-r * 1.15, h * .89, r * 1.15, h * .93, "4a4f5e", .05)
    for i in range(9):
        x = -r * 1.12 + i * r * .28
        p.line([(x, h * .93), (x, h * .93 + 1.05)], "4a4f5e", .07)
    p.line([(-r * 1.14, h * .93 + 1.05), (r * 1.14, h * .93 + 1.05)], "4a4f5e", .11)
    p.box(-r * .62, h * .93, r * .62, h * 1.17, "2c3a4a", .04)
    if lit:
        ink(c, "ffe9a0", .9 * lit); c.rectangle(-r * .52, -h * 1.16, r * 1.04, h * .21); c.fill()
        glow(c, 0, -h * 1.10, r * 1.6, "fff3c0", .9 * lit)
    p.oval(0, h * 1.05, r * .24, h * .045, "fff6cf")
    for x in (-.31, 0, .31):
        p.line([(x * r * 1.7, h * .93), (x * r * 1.7, h * 1.17)], "4a4f5e", .06)
    p.poly([(-r * .82, h * 1.17), (0, h * 1.27), (r * .82, h * 1.17)], "d2453c")
    p.line([(0, h * 1.27), (0, h * 1.32)], "4a4f5e", .08)


@_obj((3.0, 2.5), dict(mouth=(1.0, 1.75), back=(-.4, 1.0)), "ink dragon small baby rear angry new born", ("side",), "base", "ink")
def dragon_small(p, v, t=0., brow=-1., open_=.5, rear=1.):
    """The dragon just born from the page: rears up on its tail, wings half open, much too angry for its size. Scale it with m."""
    k = _Ink(p, t, 1.6)
    s = .06 * sin(tau * t * .9)
    k.line([(-.35, .25), (-.95, .10), (-1.25, .35), (-1.05, .62), (-1.35, .82)], 4.)
    k.shape([(-1.28, .78), (-1.62, 1.02), (-1.22, 1.02)], smooth_=False)
    k.shape([(-.35, 1.05), (-1.00, 1.95 + s), (-1.35, 1.72 + s), (-1.10, 1.45), (-1.30, 1.25), (-.80, 1.12), (-.70, .92)], "e4e1e8")
    for x, y, a in ((-.58, .42, 3.05), (-.55, .75, 2.80), (-.38, 1.05, 2.50), (-.12, 1.30, 2.30), (.16, 1.50, 2.20)):   # back spikes: base inside the body, tip out
        ux, uy = cos(a), sin(a)
        k.shape([(x - .06 * ux - .12 * uy, y - .06 * uy + .12 * ux), (x + .24 * ux, y + .24 * uy), (x - .06 * ux + .12 * uy, y - .06 * uy - .12 * ux)], smooth_=False, w=.8)
    k.shape([(-.55, .10), (-.62, .55), (-.40, 1.05), (.05, 1.45), (.45, 1.70), (.70, 1.42), (.42, 1.05), (.38, .60), (.30, .10), (-.1, 0)])
    for i in range(5):
        k.line([(.36 + .05 * (i > 2) * i, .22 + .22 * i), (.12 + .05 * i, .26 + .22 * i)], .7)
    k.shape([(-.5, .02), (-.35, .22), (.05, .18), (.15, .0)]); k.shape([(.1, .02), (.25, .22), (.60, .14), (.62, .0)])
    k.line([(.30, 1.05), (.62, .95), (.78, 1.12)], 2.2); k.hand(.80, 1.15, .13, .9, .9)
    k.line([(.10, 1.02), (.36, .78), (.55, .84)], 2.2); k.hand(.57, .85, .13, .5, .9)
    c = p.c
    c.save(); c.translate(.72, -1.38)
    q = type(p)(c, p.m, p.d, p.night)
    dragon_head.__wrapped__(q, "front", t=t, brow=brow, open_=open_, s=.36, drip=0)
    c.restore()


@_obj((5.2, 2.2), dict(palm=(0, .55), left=(-1.4, .6), right=(1.4, .6)), "ink dragon hands giant palms hold sit lift banana", ("front",), "base", "ink")
def dragon_hands(p, v, t=0., layer="both"):
    """Two giant banana hands, cupped: somebody sits in them (hips at the grip palm). layer="back", the person, layer="front"."""
    k = _Ink(p, t, 3.)
    for sd in (-1, 1):
        if layer in ("both", "back"):
            for i, (a, ln) in enumerate(((1.95, 1.05), (1.60, 1.35), (1.25, 1.35))):
                a = a if sd > 0 else pi - a
                x0, y0 = sd * (.75 + .30 * i), .70
                d = (cos(a), sin(a)); n_ = (-d[1], d[0])
                b = -.25 * sd
                pts = [(x0 + d[0] * ln * u + n_[0] * (w + b * u * u), y0 + d[1] * ln * u + n_[1] * (w + b * u * u)) for u, w in ((0, -.24), (.5, -.27), (.93, -.12), (1.05, .0), (.93, .12), (.5, .27), (0, .24))]
                k.shape(pts); k.dot(pts[3][0], pts[3][1], .06)
        if layer in ("both", "front"):
            k.shape([(sd * 2.5, .95), (sd * 1.9, 1.0), (sd * 1.2, .72), (sd * .02, .62), (sd * .0, .18), (sd * .9, .02), (sd * 1.9, .10), (sd * 2.55, .40)])
            k.shape([(sd * .95, .62), (sd * .66, .92), (sd * .78, 1.10), (sd * 1.10, .96), (sd * 1.40, .70)])          # thumb
            k.line([(sd * .8, .32), (sd * 1.3, .26), (sd * 1.8, .36)], .8)


@_obj((9., 3.4), dict(eye=(2.35, 1.35), blow=(1.3, 3.0), water=(0, 0.)), "ink whale sea sing sad big animal", ("side", "deep"), "water", "ink")
def ink_whale(p, v, t=0., sing=0., dive=0., mood=-.3):
    """The whale: water = the waterline (y 0); the belly below it is not drawn, view deep shows all of it. sing 0..1 opens the mouth (add fx.music_notes at the blow hole),
    mood -1 sad .. 1 happy. It rocks slowly."""
    k = _Ink(p, t, 4.)
    c = p.c
    b = .10 * sin(tau * t * .18)
    c.save()
    if v == "side":
        c.rectangle(-9, -8, 18, 8); c.clip()
    c.translate(0, -b + dive * 3.4); c.rotate(.02 * sin(tau * t * .18 + 1))
    tl = .22 * sin(tau * t * .3)
    k.shape([(-3.6, .75), (-4.2, 1.75 + tl), (-5.0, 2.25 + tl), (-4.55, 1.55 + tl), (-3.9, 2.55 + tl), (-3.45, 1.9 + tl), (-3.3, .75)])
    k.shape([(-3.9, .55), (-2.6, 1.55), (-.8, 2.35), (1.2, 2.55), (2.9, 2.15), (3.75, 1.2), (3.8, .1), (2.8, -.75), (.6, -1.1), (-1.8, -.7), (-3.3, .1)])
    if sing > .05:                                                # a small round singing mouth
        k.dot(3.32, .42, .20 + .10 * sing, (.12 + .30 * sing) * (1 + .15 * sin(tau * t * .7)), "24212c", 1.)
        k.dot(3.32, .42 - .22 * sing, .15, .08, "b9b4c4")
    else:
        k.line([(2.55, .30 + .22 * mood), (3.0, .42), (3.72, .34 + .1 * mood)], 1.3)
    for i in range(6):
        k.line([(.2 + .4 * i, -.92 + .05 * i), (1.5 + .33 * i, -.30 + .02 * i - .1 * sing)], .7)
    ex, ey = 2.35, 1.35
    k.dot(ex, ey, .30, .30, "fffef8", 1.); k.dot(ex + .06, ey - .05, .16); k.dot(ex + .01, ey + .04, .055, fill_="ffffff")
    k.line([(ex - .42, ey + .42 + .16 * mood), (ex, ey + .55), (ex + .42, ey + .42 - .16 * mood)], 2.4)
    k.shape([(.6, -.2), (.2, -1.0), (-.6, -1.35), (-.2, -.5)])
    k.line([(1.12, 2.55), (1.3, 2.62), (1.5, 2.50)], 1.4)
    u = (t * .4) % 1
    if u < .5:
        for sd in (-1, 0, 1):
            k.line([(1.3, 2.7), (1.3 + sd * .25, 3.1 + .4 * bell(u * 2)), (1.3 + sd * .55, 3.0 + .25 * bell(u * 2))], 1. * bell(u * 2) + .05)
    c.restore()


@_obj((1.9, .72), dict(head=(.72, .24), back=(-.1, .5)), "ink pony horse sleep lie snore lawn", ("side",), "base", "ink")
def ink_pony(p, v, t=0.):
    """The pony that was drawn tired: flat on its side, snoring. base = the grass. Add fx.snore at the head."""
    k = _Ink(p, t, 1.)
    b = .5 + .5 * sin(tau * t * .28)
    k.line([(-.62, .30), (-.82, .22), (-.90, .06), (-.98, .10)], 3.); k.line([(-.62, .27), (-.80, .13), (-.86, .03)], 2.)
    for x0, y0, x1, x2 in ((-.42, .16, -.30, -.02), (-.50, .12, -.52, -.28), (.22, .16, .34, .62), (.14, .12, .10, .34)):
        k.shape([(x0 - .05, y0 + .05), (x1 - .04, .045), (x2, .012), (x2 + .02, .075), (x1 + .06, .10), (x0 + .09, y0 + .03)], w=1.)
        k.shape([(x2 - .01, .006), (x2 + .075, .000), (x2 + .08, .080), (x2 + .01, .080)], INKC, .6, smooth_=False)
    k.shape([(-.66, .20), (-.58, .42), (-.30, .52 + .035 * b), (.05, .53 + .045 * b), (.34, .47), (.44, .30), (.38, .12), (.05, .055), (-.40, .055), (-.62, .10)])
    k.shape([(.28, .46), (.52, .50), (.66, .42), (.70, .28), (.48, .16), (.34, .18)])
    k.shape([(.58, .42), (.62, .54), (.70, .42)], smooth_=False)
    k.shape([(.56, .40), (.72, .44), (.92, .28), (1.00, .14), (.92, .05), (.76, .08), (.60, .18)])
    k.line([(.72, .29), (.78, .265), (.84, .29)], 1.2)
    k.dot(.945, .155, .014, .010); k.line([(.86, .075), (.91, .085 + .01 * b), (.95, .10)], .8)
    for i in range(6):
        x, y = .30 + .055 * i, .50 - .004 * i * i
        k.line([(x, y), (x - .05, y + .07), (x + .02, y + .10 + .02 * (i % 2))], 1.6)


def _bike_hop(g,a,speed):
    # Clear the ground with both tilted, squashing wheels.
    clearance = max(.33*(1+.09*sin(2*g+2*i)*speed-cos(a))-x*sin(a) for i,x in enumerate((-.55,.58)))
    return clearance + .06*max(0.,sin(g+.8))*speed


def _bike_grips(v,t=0.,speed=1.,**kw):
    g = tau*t*2.2
    a = .16*sin(g)*speed
    hop = _bike_hop(g,a,speed)
    points = dict(saddle=(-.28,.86),bars=(.50,1.02),pedal=(-.02,.30),
                  front_wheel=(.58,.33),brake=(.60,.60),near=(.05,.22),far=(-.09,.38))
    return {k:(x*cos(a)-y*sin(a),hop+x*sin(a)+y*cos(a)) for k,(x,y) in points.items()}


@_obj((1.75, 1.2), _bike_grips, "ink bike drawn gallop horse wheels ride brake fast", ("side",), "base", "ink")
def ink_bike(p, v, t=0., speed=1., brake=0., look=0.):
    """The bike Ben drew too fast: gallops like a horse (speed 0 = stands and pants), a lamp for a face, HANDS for handlebars, exclamation marks on the frame.
    brake 0..1 draws the two small strokes on the front wheel: put speed to 0 then."""
    k = _Ink(p, t, 1.1)
    g = tau * t * 2.2
    a = .16 * sin(g) * speed
    hop = _bike_hop(g,a,speed)
    c = p.c
    c.save(); c.translate(0, -hop); c.rotate(-a)
    R = .33
    for i, x in enumerate((-.55, .58)):
        sq = 1 + .09 * sin(g * 2 + i * 2) * speed
        k.shape([(x + R * cos(b) * (2 - sq), R + R * sin(b) * sq) for b in [tau * j / 12 for j in range(12)]], w=1.8)
        for j in range(4):
            b = pi * j / 4 - g * 1.3 * (speed > .02)
            k.line([(x - R * .88 * cos(b), R - R * .88 * sin(b)), (x + R * .88 * cos(b), R + R * .88 * sin(b))], .55)
        k.dot(x, R, .035)
    k.line([(-.55, .33), (-.28, .78), (.42, .80), (.58, .33)], 2.4); k.line([(-.55, .33), (-.02, .30), (.42, .80)], 2.4); k.line([(-.28, .78), (-.02, .30)], 2.2)
    k.shape([(-.45, .82), (-.40, .90), (-.16, .88), (-.12, .82), (-.28, .79)], INKC)
    k.line([(.42, .80), (.46, 1.00)], 2.4); k.hand(.44, 1.05, .055, .9, .8); k.hand(.50, 1.01, .055, .1, .8)
    k.dot(.60, .83, .115, .115, PAPER, 1.2)                       # the lamp is its face
    for sd in (-1, 1):
        k.dot(.60 + sd * .042, .85, .022, .026, "fffef8", .6); k.dot(.605 + sd * .042 + .01 * look, .845 - .012 * brake, .011)
        k.line([(.60 + sd * .02, .885 + (.02 if not brake else .005)), (.60 + sd * .075, .885 + (0 if not brake else .025))], .9)
    k.line([(.565, .775), (.60, .765 if speed > .1 else .785), (.64, .778)], .8)
    k.line([(-.04, .30), (.05, .22)], 1.6); k.line([(.0, .30), (-.09, .38)], 1.6)
    for x in (.02, .14):
        k.line([(x, .70), (x + .01, .58)], 1.3); k.dot(x + .012, .53, .013)
    if brake > 0:
        b = clamp(brake * 2); b2 = clamp(brake * 2 - 1)
        k.line([(.44, .60), (.44 + .13 * b, .665)], 3.)
        if b2:
            k.line([(.62, .675), (.62 + .13 * b2, .62)], 3.)
    c.restore()
    if speed > .4:
        for i in range(3):
            u = (t * 3 + i * .33) % 1
            k.line([(-1.0 - .25 * u, .30 + .28 * i), (-.80 - .1 * u, .30 + .28 * i)], 1.2 * bell(u) + .05)


@_obj((.24, .20), dict(mouth=(.02, .10), top=(0, .18)), "ink sandwich mouth teeth bite food monster", ("front",), "base", "ink")
def ink_sandwich(p, v, t=0., open_=1.):
    """A sandwich with a will: two slices open like a mouth, teeth, a lettuce tongue, two small feet."""
    k = _Ink(p, t, .2)
    o = open_ * (.75 + .25 * sin(tau * t * 2.4))
    for x in (-.05, .05):
        k.line([(x, .03), (x, .008)], 1.); k.line([(x - .003, .006), (x + .022, .006)], 1.6)
    k.shape([(-.105, .03), (.105, .03), (.110, .062), (-.110, .062)], smooth_=False)
    k.shape([(-.09, .062), (-.05, .085), (0, .066), (.05, .088), (.115 + .02 * o, .060 - .015 * o), (.10, .048), (0, .055)], "dfe0dc", .7)
    c = p.c
    c.save(); c.translate(-.10, -.066); c.rotate(-.55 * o); c.translate(.10, .066)
    k.shape([(-.105, .068), (.105, .068), (.112, .105), (.085, .135), (.02, .128), (-.03, .137), (-.09, .130), (-.114, .105)], smooth_=True)
    for i in range(5):
        x = -.07 + .042 * i
        k.shape([(x, .070), (x + .018, .048), (x + .036, .070)], smooth_=False, w=.6)
    for sd in (-1, 1):
        k.dot(.03 + sd * .026, .108, .013, .014, "fffef8", .6); k.dot(.034 + sd * .026, .106, .006)
        k.line([(.03 + sd * .012, .124), (.03 + sd * .044, .134)], 1.)
    c.restore()


@_obj((.95, 1.55), dict(sword=(.42, .95), hip=(0, .7)), "ink knight armour tremble brave fear shield", ("front",), "base", "ink")
def ink_knight(p, v, t=0., fear=1.):
    """The knight drawn by a shaking hand: trembles all over, sword too short, knees together. Draw him BEHIND Ben to let him hide."""
    k = _Ink(p, t, .9)
    s = .014 * fear * sin(tau * t * 9)
    c = p.c
    for sd in (-1, 1):
        k.shape([(sd * .20, .62), (sd * (.10 + s * 2), .34), (sd * .16, .05), (sd * .30, .0), (sd * .05, .0), (sd * .02, .30), (sd * .04, .62)])
        k.line([(sd * .05, .34), (sd * .14, .36)], .8)
    c.save(); c.translate(s, 0)
    k.shape([(-.24, .60), (-.28, .98), (-.15, 1.08), (.15, 1.08), (.28, .98), (.24, .60)])
    k.line([(0, 1.06), (0, .62)], .8); k.line([(-.24, .72), (.24, .72)], .9)
    k.line([(.25, .98), (.38, .82), (.40, .93)], 2.4); k.hand(.41, .95, .045, 1.3, .2)
    k.shape([(.385, .96), (.400, 1.28), (.42, 1.34), (.435, 1.28), (.435, .96)], smooth_=False); k.line([(.33, .99), (.49, .98)], 1.6)
    k.shape([(-.50, .98), (-.24, 1.00), (-.24, .72), (-.36, .56), (-.49, .72)]); k.line([(-.37, .97), (-.37, .60)], .8); k.line([(-.49, .82), (-.25, .83)], .8)
    k.shape([(-.17, 1.10), (-.19, 1.30), (-.10, 1.43), (.10, 1.43), (.19, 1.30), (.17, 1.10), (0, 1.05)])
    k.shape([(-.155, 1.33), (.155, 1.33), (.15, 1.20), (-.15, 1.20)], "24212c", smooth_=False)
    for sd in (-1, 1):
        k.dot(sd * .06, 1.265, .036, .040, "fffef8"); k.dot(sd * .06 + .012 + s, 1.262, .013)
    for i in range(3):
        k.line([(-.06 + .06 * i, 1.16), (-.06 + .06 * i, 1.11)], .7)
    k.shape([(0, 1.43), (-.05, 1.50), (-.16, 1.48), (-.10, 1.56), (.04, 1.55)])
    c.restore()


@_obj((62., 15.), lambda v, proud=0., **q: dict(deck=(0, 9.2 + 1.8 * proud), left=(-27., 0.), right=(27., 0.)), "ink bridge walk step proud peel town bay", ("side",), "base", "ink")
def ink_bridge(p, v, t=0., step=None, proud=0.):
    """The drawn bridge over the bay: an arch with railings that stands on two big feet. step = phase in turns: it walks (the feet lift in turn);
    proud 0..1: pulls itself up straighter for a photo. base = the waterline / ground."""
    k = _Ink(p, t, 22.)
    hi = 8.0 + 1.8 * proud
    f = lambda x: hi - (hi - 4.2) * (x / 27.) ** 2
    lift = lambda i: 0. if step is None else 3.2 * max(0., sin(tau * (step + i * .5)))
    xs = [-27 + 54 * i / 18 for i in range(19)]
    for x in xs[1:-1:2]:
        k.line([(x, f(x)), (x, f(x) * .45 + 1.0 + (2.6 - 2.6 * (x / 27) ** 2))], .8)
    k.shape([(x, f(x) - 1.4 - 3.0 * (abs(x) / 27) ** 2) for x in xs[::-1]] + [(x, f(x)) for x in xs], smooth_=False)
    for x in xs:
        k.line([(x, f(x)), (x, f(x) + 1.3)], .55)
    k.line([(x, f(x) + 1.3) for x in xs], .9)
    for i, sd in enumerate((-1, 1)):
        q = lift(i)
        k.shape([(sd * 25.5, 4.6), (sd * 25.0, 1.4 + q), (sd * 28.6, 1.4 + q), (sd * 28.6, 5.0)], smooth_=False)
        k.shape([(sd * 24.6, 1.5 + q), (sd * 24.4, q), (sd * 32. if sd > 0 else sd * 30.5, q), (sd * 31.6 if sd > 0 else sd * 30.2, 1.0 + q), (sd * 28.6, 1.7 + q)])
        k.line([(sd * 25.4, 1.1 + q), (sd * 28.2, 1.1 + q)], .7)
    for sd in (-1, 1):                                            # a small proud face on the arch
        k.dot(sd * 1.5, f(0) - .72, .42, .42, "fffef8", .8); k.dot(sd * 1.5 + .1, f(0) - .70, .18)
        k.line([(sd * .8, f(0) + .05 + .2 * proud), (sd * 2.2, f(0) + .05 + .1 * proud)], 1.3)


@_obj((9., 9.), dict(centre=(0, 4.5), rim=(4.4, 4.5)), "ink moon second drawn night sky silver", ("front",), "centre", "ink")
def ink_moon(p, v, t=0., fold=0., glow_=0.):
    """The second moon, drawn on tiptoe: not quite round, a thumbprint and a lazy face line. fold 0..1: folds up like paper (half, quarter) and can flutter down.
    Use m = px radius / 4.5; glow_=1 at night."""
    c = p.c
    c.save(); c.translate(0, -4.5)
    if glow_:
        glow(c, 0, 0, 9.5, "e8f0ff", .55 * glow_ * (1 - fold))
    k = _Ink(p, t, 3.2)
    fx1, fy1 = 1 - .5 * ease(fold * 2), 1 - .5 * ease(fold * 2 - 1)
    if fold > 0:
        c.save(); c.rectangle(-6, -6, 12, 6 + 6 * (fy1 * 2 - 1)); c.clip()
    pts = [(4.4 * cos(a) * (1 + .015 * sin(3 * a)), 4.4 * sin(a) * (1 + .02 * cos(2 * a))) for a in [tau * i / 26 for i in range(26)]]
    c.save()
    if fold > 0:
        c.rectangle(-6, -6, 6 + 6 * (fx1 * 2 - 1), 12); c.clip()
    k.shape(pts, "fbfcff")
    for x, y, r in ((-1.7, 1.6, .75), (1.5, -1.9, .9), (-2.3, -1.3, .45), (2.6, .5, .35), (.6, 2.8, .4)):
        k.shape([(x + r * cos(a), y + r * .85 * sin(a)) for a in [tau * i / 9 for i in range(9)]], "e9ecf4", .7)
    for i in range(5):                                            # Ben's thumbprint
        r = .22 + .20 * i
        k.line([(1.3 + r * .7 * cos(a), 1.2 + r * sin(a)) for a in [-.5 + 3.9 * j / 8 for j in range(9)]], .45)
    c.restore()
    if 0 < fold:
        q = ease(fold * 2)
        w = 4.4 * q
        k.shape([(4.4 * (fx1 * 2 - 1), 4.2), (4.4 * (fx1 * 2 - 1) - w * .9, 2.6), (4.4 * (fx1 * 2 - 1) - w, 0), (4.4 * (fx1 * 2 - 1) - w * .9, -2.6), (4.4 * (fx1 * 2 - 1), -4.2)], "dfe3ec")
        c.restore()
    c.restore()


@_fx("loop", 1.8, "length of the drip", "centre", "ink drip drop black wet dragon")
def ink_drip(c, x, y, t, size=80, width=0, n=1, night=0, seed=0):
    """Ink runs from an edge at y (width > 0: n places along it), grows, lets go and falls."""
    for i in range(n):
        u = (t / 1.8 + i * .618) % 1
        px = x + (i / max(1, n - 1) - .5) * width if n > 1 else x
        L = size * (.25 + .55 * ease(clamp(u * 1.7)))
        w = size * .10
        col = "0a0910" if night else INKC
        ln = L if u < .6 else L * (1 - ease((u - .6) / .4) * .7)
        c.new_path(); c.move_to(px - w, y); c.curve_to(px - w * .5, y + ln * .4, px - w * .8, y + ln * .8, px, y + ln); c.curve_to(px + w * .8, y + ln * .8, px + w * .5, y + ln * .4, px + w, y); c.close_path()
        ink(c, col); c.fill()
        if u > .6:
            q = (u - .6) / .4
            I.ell(c, px, y + L + size * 2.2 * q * q, w * .8, w * 1.25); ink(c, col, clamp((1 - q) * 5)); c.fill()


@_fx("loop", 8., "length of the beam", "centre", "light beam lighthouse lamp helicopter search spot rain")
def light_beam(c, x, y, t, size=1500, ang=None, spread=.09, col="fff2c0", k=1., night=0, seed=0):
    """A cone of light from the lamp at (x, y). ang = direction (rad, 0 = right, None = turns once in 8 s like a lighthouse: short and wide when it
    points at us). Helicopter: ang about pi/2, spread .16. Draw it over the sky and under the people, once more with k=.3 over them."""
    w = 1.
    if ang is None:
        a = tau * t / 8.
        ang, w = (0. if cos(a) >= 0 else pi) + .04 * sin(a), abs(cos(a))
    L = size * (.22 + .78 * w)
    sp = spread * (1 + 2.2 * (1 - w))
    for q, al in ((1.5, .16), (1., .24), (.5, .22)):
        p0, p1 = (x + cos(ang - sp * q) * L, y + sin(ang - sp * q) * L), (x + cos(ang + sp * q) * L, y + sin(ang + sp * q) * L)
        g = cairo.RadialGradient(x, y, 0, x, y, L)
        a_ = al * .78 * k * (1 + .5 * night) * w * w * (3 - 2 * w)
        g.add_color_stop_rgba(0, *rgb(col), a_ * 2.2); g.add_color_stop_rgba(.35, *rgb(col), a_ * 1.2); g.add_color_stop_rgba(1, *rgb(col), 0)
        path(c, [(x, y), p0, p1]); c.set_source(g); c.fill()
    glow(c, x, y, size * (.05 + .14 * (1 - w)), "ffffff", .95 * k)


# =================================================================================================== THINGS OF THE HOSPITAL (healer)
@_obj((1.05, .98), lambda v, handle=.93, **kw: dict(seat=(-.05, .50), handles=(-.46, handle), feet=(.42, .13), wheel=(-.12, .30)), "wheelchair hospital push patient chair", ("side",), "base", "stand")
def wheelchair(p, v, handle=.93, roll=0., col="3f8f86", layer="both"):
    """Wheelchair from the side. Sitter: M.draw(c, "sit", who, seat=g["seat"]) between layer="back" and layer="front" (big wheel + armrest).
    roll = turn of the wheel in rad: dx / (.30 * m). Pusher's hands at handles."""
    if layer in ("both", "back"):
        p.line([(-.46, handle), (-.36, handle), (-.30, .50)], "6b7280", .035, edge=True)
        p.box(-.46, handle-.03, -.40, handle+.025, "2b2f3d", .02)
        p.poly([(-.36, .88), (-.30, .88), (-.24, .47), (-.31, .47)], col)
        p.box(-.30, .44, .24, .50, col, .02)
        p.line([(.22, .46), (.34, .16), (.46, .13)], "6b7280", .03, edge=True); p.box(.33, .10, .54, .135, "4a4f5e", .01)
    if layer in ("both", "front"):
        p.line([(-.28, .68), (.12, .68), (.16, .47)], "6b7280", .03, edge=True); p.box(-.24, .66, .10, .71, "2b2f3d", .02)
        for r, w, cc in ((.30, .040, "2b2f3d"), (.262, .012, "aab2c0")):
            p.c.new_path(); p.c.arc(-.12, -.30, r, 0, tau); ink(p.c, p.col(cc)); p.c.set_line_width(w); p.c.stroke()
        for i in range(8):
            a = roll + tau * i / 8
            p.line([(-.12, .30), (-.12 + .27 * cos(a), .30 - .27 * sin(a))], "aab2c0", .008)
        p.oval(-.12, .30, .035, .035, "6b7280")
        p.line([(.24, .44), (.27, .12)], "6b7280", .025, edge=True); p.oval(.27, .075, .072, .072, "2b2f3d"); p.oval(.27, .075, .03, .03, "aab2c0")


@_obj((2.15, 1.2), lambda v, up=0., **q: dict(top=(0., .60), hips=(.10, .60), pillow=(-.78, .70 + .35 * up), left=(-1.05, .78), right=(1.05, .78), stand=(-.55, .60), lamp=(1.02, .8)),
      "hospital bed wheels patient roll kit ride race", ("side",), "base", "stand")
def hospital_bed(p, v, up=0., roll=0., quilt=None, col="8fc9b8", rails=True, layer="both"):
    """Hospital bed on wheels, head at the left end. top .60 m = mattress (floor of M "sleep" / "lie" with d=1). up 0..1 raises the back rest. quilt = colour: a quilt
    from the chest to the feet, drawn in layer front (person between back and front). roll = wheel turn: dx / (.07 * m)."""
    if layer in ("both", "back"):
        for x in (-.86, .86):
            p.line([(x, .36), (x, .12)], "8a93a3", .05, edge=True)
        p.line([(-.86, .22), (.86, .22)], "8a93a3", .04, edge=True); p.line([(-.4, .22), (.3, .38)], "8a93a3", .03, edge=True)
        p.box(-1.0, .36, 1.0, .43, "e9edf2", .02)
        p.box(-1.08, .30, -1.0, 1.05, col, .04); p.box(1.0, .30, 1.07, .86, col, .04)
        a = up * .75
        x0 = -.28
        p.poly([(x0, .43), (1.0, .43), (1.0, .60), (x0, .60)], "fbfcfd")
        p.poly([(x0, .43), (x0 - .72 * cos(a), .43 + .72 * sin(a)), (x0 - .72 * cos(a) + .17 * sin(a), .43 + .72 * sin(a) + .17 * cos(a)), (x0 + .02, .60)], "fbfcfd")
        px, py = x0 - .52 * cos(a) + .20 * sin(a), .43 + .52 * sin(a) + .20 * cos(a)
        c = p.c
        c.save(); c.translate(px, -py); c.rotate(a); I.rrect(c, -.20, -.05, .40, .11, .05); p.fin("ffffff"); c.restore()
        for x in (-.86, .86):
            p.oval(x, .07, .07, .07, "2b2f3d"); p.oval(x + .035 * cos(roll), .07 - .035 * sin(roll), .018, .018, "aab2c0")
    if layer in ("both", "front"):
        if quilt:
            p.poly([(-.30, .615), (-.24, .80), (.10, .82), (.62, .74), (.98, .70), (1.0, .50), (.98, .40), (-.30, .42)], quilt, smooth=True)
            p.poly([(-.32, .60), (-.26, .82), (-.14, .83), (-.17, .43), (-.32, .43)], "ffffff", smooth=True)
            for i in range(3):
                p.line([(.10 + .26 * i, .78 - .02 * i), (.13 + .26 * i, .45)], dk(p.col(quilt), .18), .01)
        if rails:
            p.line([(-.35, .45), (-.35, .80), (.35, .80), (.35, .45)], "aab2c0", .028, edge=True)
            for x in (-.12, .12):
                p.line([(x, .47), (x, .80)], "aab2c0", .018, edge=True)


@_obj((1.05, 1.0), dict(handle=(-.52, .92), top=(0, .85)), "laundry cart hospital sheets push basket", ("side",), "base", "stand")
def laundry_cart(p, v, full=1., roll=0., col="e9edf2"):
    """Canvas laundry cart, heaped with sheets. Pusher's hands at handle."""
    if full > 0:
        for x, y, r, cc in ((-.22, .80, .20, "ffffff"), (.12, .84, .22, "dcefe8"), (.30, .78, .16, "ffffff"), (-.04, .92 * full + .0, .15, "f4f7fa")):
            p.oval(x, y, r, r * .62, cc)
    p.poly([(-.46, .80), (.46, .80), (.40, .20), (-.40, .20)], col); p.box(-.49, .77, .49, .83, "8fc9b8", .02)
    p.line([(-.2, .74), (-.18, .24)], dk(p.col(col), .12), .01); p.line([(.18, .74), (.16, .24)], dk(p.col(col), .12), .01)
    p.line([(-.40, .18), (.40, .18)], "8a93a3", .04, edge=True); p.line([(-.46, .80), (-.53, .92)], "8a93a3", .035, edge=True)
    for x in (-.33, .33):
        p.oval(x, .07, .07, .07, "2b2f3d"); p.oval(x + .035 * cos(roll), .07 - .035 * sin(roll), .018, .018, "aab2c0")


@_obj((.20, .24), dict(grip=(0, .03), palm=(0, .09)), "glove wool mustard six fingers knit warm", ("front",), "grip", "hand")
def wool_glove(p, v, fingers=6, col="e0a92e", flop=1., on=False):
    """Rosie's glove: mustard wool, SIX fingers, the sixth flops. fingers=5 for the right one. grip = the cuff. On a hand: at="palm" on the hand, rot along the forearm."""
    n = fingers - 1
    for i in range(n):
        u = (i - (n - 1) / 2) / max(1, (n - 1) / 2)
        last = i == n - 1 and fingers > 5
        a = pi / 2 - u * .55
        L = .085 * (1 - .22 * u * u)
        x0, y0 = u * .052, .125
        pts = [(x0, y0), (x0 + L * .6 * cos(a), y0 + L * .6 * sin(a)), (x0 + L * cos(a) + (.030 * flop if last else 0), y0 + L * sin(a) - (.055 * flop if last else 0))]
        p.line(pts, col, .029, edge=True)
    p.line([(-.045, .085), (-.085, .115), (-.092, .14)], col, .031, edge=True)
    p.box(-.066, .05, .066, .145, col, .03)
    p.box(-.058, 0, .058, .062, dk(col, .16), .012)
    for i in range(5):
        p.line([(-.044 + .022 * i, .006), (-.044 + .022 * i, .056)], dk(p.col(col), .32), .005)
    for i in range(3):
        for j in range(4):
            x, y = -.042 + .028 * j, .078 + .022 * i
            p.line([(x - .008, y + .007), (x, y), (x + .008, y + .007)], dk(p.col(col), .28), .0045)


@_obj((1.7, 2.0), dict(stage=(0, 1.22), left=(-.35, 1.28), right=(.35, 1.28)), "puppet booth theatre show curtain kids", ("front",), "base", "stand")
def puppet_booth(p, v, t=0., puppets=True, col="d9534a", talk=0):
    """Rosie's puppet theatre: striped front, curtain, two sock puppets that bob (talk 1 / 2 = which one opens its mouth). She stands behind it: draw her first."""
    p.box(-.78, 1.10, .78, 1.92, "4a3560", .02)
    if puppets:
        for i, (x, cc) in enumerate(((-.30, "6fbf73"), (.30, "f0b93a"))):
            y = 1.10 + .05 * abs(sin(tau * t * (1.3 + .3 * i) + i))
            r = .12 * sin(tau * t * .8 + i * 2)
            sock_puppet.__wrapped__(_sub(p, x, y, r, 1 if i == 0 else -1), "front", col=cc, mouth=(.5 + .5 * sin(tau * t * 3.2)) if talk == i + 1 else .15)
    for sd in (-1, 1):
        p.poly([(sd * .80, 1.92), (sd * .42, 1.92), (sd * .52, 1.55), (sd * .60, 1.10), (sd * .80, 1.10)], col, smooth=False)
        for q in (.55, .66, .74):
            p.line([(sd * q, 1.90), (sd * (q + .05 * (1 if q < .7 else 0)), 1.14)], dk(p.col(col), .25), .012)
    p.box(-.85, 1.86, .85, 2.0, "f0b93a", .03)
    for i in range(9):
        p.oval(-.76 + .19 * i, 1.86, .095, .06, "f0b93a", .7)
    for i in range(8):
        p.box(-.85 + .2125 * i, 0, -.85 + .2125 * (i + 1), 1.10, col if i % 2 else "fff4dc", 0, .4)
    p.box(-.90, 1.07, .90, 1.15, "8a5a38", .02); star4(p.c, 0, -.55, .24, p.col("f0b93a"), 1, .45, n=5)


def _sub(p, x, y, rot=0., d=1, s=1.):
    """a Pen at another place of the same picture (used for things inside things); no restore needed: the caller's context is saved by obj()"""
    c = p.c
    q = type(p)(c, p.m * s, p.d * d, p.night)
    q._m = (x, y, rot, d, s)
    return _SubPen(q)


class _SubPen:
    """wraps every drawing call of a Pen in its own transform"""

    def __init__(self, q):
        object.__setattr__(self, "q", q)

    def __getattr__(self, n):
        a = getattr(self.q, n)
        if n not in ("box", "oval", "poly", "line", "text"):
            return a
        x, y, rot, d, s = self.q._m

        def go(*k, **w):
            c = self.q.c
            c.save(); c.translate(x, -y); c.rotate(rot); c.scale(d * s, s)
            try:
                a(*k, **w)
            finally:
                c.restore()
        return go


@_obj((.24, .36), dict(grip=(0, .06), mouth=(.09, .25)), "sock puppet hand toy child mask", ("front",), "grip", "hand")
def sock_puppet(p, v, col="6fbf73", mouth=.3, mask=False):
    """Sock puppet with button eyes; grip = the wrist inside. mouth 0..1, mask=True: a tiny oxygen mask."""
    p.poly([(-.055, 0), (.055, 0), (.06, .16), (.10, .20), (.12, .24 - .02 * mouth), (.02, .235 - .015 * mouth), (-.06, .20), (-.06, .12)], col)
    p.poly([(-.06, .18), (.02, .24 + .01 * mouth), (.125, .255 + .05 * mouth), (.10, .33 + .03 * mouth), (.0, .345), (-.07, .29)], col, smooth=True)
    p.poly([(.015, .238), (.115, .243 - .018 * mouth), (.12, .258 + .045 * mouth)], "8c2f3a", .5)
    for x in (-.012, .045):
        p.oval(x, .318 + .015 * mouth, .019, .019, "ffffff", .7); p.oval(x + .004, .316 + .015 * mouth, .008, .008, "2b2030", 0)
    for i in range(4):
        p.line([(-.05 + .02 * i, .335), (-.065 + .024 * i, .375)], "f0774a", .009)
    p.line([(-.055, .05), (.055, .05)], lt(p.col(col), .45), .014)
    if mask:
        p.oval(.095, .25, .038, .045, "d6f0f2", .8, .85); p.line([(.06, .26), (-.06, .27)], "ffffff", .007)


@_obj((.62, .52), dict(left=(-.33, .30), right=(.33, .30), rim=(0, .42)), "soup pot kitchen bubble green cook", ("front",), "base", "stand")
def soup_pot(p, v, t=0., col="9aa3b1", soup="8dbb3f"):
    """The huge hospital soup pot with green, slowly bubbling soup."""
    p.box(-.28, 0, .28, .42, col, .05); p.box(-.24, .05, -.16, .36, lt(p.col(col), .4), .03, 0)
    p.oval(0, .42, .29, .065, dk(p.col(col), .1)); p.oval(0, .415, .255, .050, soup)
    for i in range(5):
        u = (t * .7 + i * .37) % 1
        r = .012 + .024 * bell(u)
        if u < .85:
            p.oval(-.17 + .085 * i, .415 + .012 * bell(u), r, r * .8, lt(p.col(soup), .35), .6)
    for sd in (-1, 1):
        p.line([(sd * .28, .33), (sd * .34, .33), (sd * .34, .27), (sd * .28, .27)], "5b6272", .022, edge=True)


@_obj((.30, .62), dict(grip=(0, .05), top=(0, .56)), "ladle gold trophy soup prize cook", ("trophy", "bare"), "base", "hand")
def gold_ladle(p, v, text="BEST SOUP"):
    """The golden ladle: on its trophy foot (base), or view bare in a hand (at="grip")."""
    y = .14 if v == "trophy" else 0.
    if y:
        p.box(-.12, 0, .12, .09, "5a3a26", .01); p.box(-.09, .025, .09, .068, "f6d56a", .005, .6); p.text(text, 0, .046, .16, .03, "4a3010"); p.box(-.07, .09, .07, .14, "5a3a26", .01)
    p.line([(0, y), (0, y + .30), (.01, y + .38)], "f3bd2f", .026, edge=True)
    p.poly([(-.085, y + .44), (.105, y + .44), (.085, y + .37), (.01, y + .335), (-.065, y + .37)], "f3bd2f", smooth=True); p.oval(.01, y + .44, .096, .024, "ffe07a")
    p.line([(-.05, y + .40), (-.02, y + .37)], "fff3b8", .012)


@_obj((.37, .67), dict(feet=(0, .02), beak=(.14, .27), tag=(-.04, .06)), "parrot bird green pet squawk", ("side",), "feet", "hand")
def parrot(p, v, t=0., mouth=0., lean=0., col="3fae5a", tag="", yawn=0.):
    """The green parrot; feet on a gate, a lamp, a shoulder. mouth 0..1 talks, lean 0..1 bends to a visitor's face, tag = text on a label, yawn 0..1."""
    c = p.c
    mouth = max(mouth, yawn)
    b = .012 * sin(tau * t * .8)
    p.line([(-.05, .02), (-.17, -.14)], dk(col, .15), .05, edge=True); p.line([(-.05, .03), (-.13, -.16)], "d9443a", .025, edge=True)
    c.save(); c.rotate(lean * .55 + b)
    for x in (-.02, .035):
        p.line([(x, .05), (x, 0), (x + .022, 0)], "e8a03a", .012, edge=True)
    p.poly([(-.10, .06), (-.095, .20), (-.03, .30), (.05, .30), (.085, .20), (.07, .08), (.0, .02)], col, smooth=True)
    p.poly([(.0, .05), (.075, .10), (.08, .20), (.035, .24), (.01, .14)], lt(p.col(col), .45), .0, smooth=True)
    p.poly([(-.10, .22), (-.03, .25), (.0, .14), (-.06, .03), (-.13, -.02), (-.12, .10)], dk(p.col(col), .18), smooth=True)
    p.line([(-.09, .12), (-.03, .14)], "f0c23a", .014); p.line([(-.10, .075), (-.045, .09)], "3f7fae", .014)
    p.oval(.03, .325, .083, .078, col); p.poly([(-.03, .385), (-.09, .43), (-.02, .42), (-.03, .47), (.03, .405)], "f0c23a", smooth=False)
    p.oval(.055, .335, .034, .036, "ffffff", .5)
    if yawn > .4:
        p.line([(.035, .335), (.055, .345), (.075, .335)], "2b2030", .008)
    else:
        p.oval(.060, .337, .014, .015, "2b2030", 0); p.oval(.056, .342, .005, .005, "ffffff", 0)
    o = .035 * mouth
    p.poly([(.095, .300), (.105, .280 - o), (.135, .285 - o), (.105, .262 - o), (.085, .285)], "3a3240", .7)
    p.poly([(.092, .355), (.135, .345), (.152, .30), (.142, .268), (.120, .300), (.092, .302)], "4a4252", .8, smooth=False)
    c.restore()
    if tag:
        p.line([(-.03, .03), (-.06, -.03)], "7a6a50", .006); p.box(-.17, -.11, .05, -.03, "fff4dc", .01); p.text(tag, -.06, -.07, .19, .045)


@_obj((.16, .07), dict(grip=(0, .035), end=(.07, .035)), "plaster band aid dinosaur knee wound child", ("front",), "grip", "hand")
def plaster(p, v, col="8fd08a", dino=True, on=1.):
    """The crooked dinosaur plaster (.16 m, bigger than a real one, so that it reads). on < 1: the right end still sticks up."""
    p.box(-.08, .0, .08, .07, col, .034); p.box(-.030, .006, .030, .064, lt(p.col(col), .4), .006, .5)
    for x in (-.060, -.047, .047, .060):
        for y in (.022, .048):
            p.oval(x, y, .0035, .0035, dk(p.col(col), .35), 0)
    if dino:
        g = "2f8a4a"
        p.poly([(-.026, .018), (-.012, .036), (.004, .038), (.012, .052), (.024, .053), (.025, .044), (.014, .040), (.012, .018), (.006, .018), (.004, .025), (-.004, .025), (-.006, .018), (-.012, .018), (-.014, .025)], g, .4)
        p.oval(.017, .0485, .0016, .0016, "ffffff", 0)
    if on < 1:
        p.poly([(.055, .0), (.055, .07), (.10 - .02 * on, .10 - .03 * on), (.10 - .02 * on, .035 - .035 * on)], lt(p.col(col), .55))


@_obj((.52, 1.5), dict(screen=(0, 1.25), pole=(0, .6)), "heart monitor hospital beep alarm line", ("front",), "base", "stand")
def monitor(p, v, t=0., rate=1., alarm=0., flat=0.):
    """Heart monitor on a stand; the line runs with t. rate = beats per second, alarm 0..1 = red and wild, flat=1 a straight line."""
    p.line([(0, .08), (0, 1.05)], "aab2c0", .035, edge=True)
    for x in (-.18, .18):
        p.line([(0, .12), (x, .05)], "8a93a3", .03, edge=True); p.oval(x, .035, .035, .035, "2b2f3d")
    p.box(-.26, 1.03, .26, 1.45, "e9edf2", .03)

    def scr(c, w, h):
        ink(c, "2a1014" if alarm > .5 else "0f2622"); c.paint()
        col = "ff5a4a" if alarm > .5 else "6dffb0"
        pts = []
        for i in range(90):
            u = i / 89
            q = ((u * 2.6 + t * .0) * (1 + alarm) * rate - t * rate * (1 + 1.2 * alarm)) % 1
            y = (.75 * bell((q - .40) / .07) - .35 * bell((q - .47) / .06) + .13 * bell((q - .62) / .14)) * (1 - flat)
            y *= 1 + alarm * .5 * sin(u * 40 + t * 9)
            pts.append((w * u, h * (.56 - .42 * y)))
        stroke(c, pts, col, max(1.2, h * .028)); u = (t * .8) % 1
        dot(c, w * .88, h * .16, h * .055 * (1 + .4 * bell((t * rate) % 1)), col)
        fx.text(c, f"{int(72 * rate * (1 + 1.2 * alarm)) if not flat else 0}", w * .72, h * .17, h * .19, col)
    p.screen(-.225, 1.09, .225, 1.41, scr, r=.02)
    if alarm > .5:
        p.oval(0, 1.47, .035, .03, "ff3a2f"); glow(p.c, 0, -1.47, .22 * (.5 + .5 * sin(tau * t * 3)), "ff3a2f", .8)


@_obj((.26, 1.25), dict(grip=(.10, .72), pad=(0, 1.22), tip=(0, 0)), "crutch leg broken walk aid", ("front",), "grip", "hand")
def crutch(p, v, h=1.22, col="b98a5a"):
    """Wooden crutch, h = height of the arm pad (.75 of the person's height)."""
    k = h / 1.22
    p.line([(0, .04), (0, .42 * k)], col, .032, edge=True)
    p.line([(0, .40 * k), (-.05, .72 * k), (-.06, 1.17 * k)], col, .026, edge=True); p.line([(0, .40 * k), (.05, .72 * k), (.06, 1.17 * k)], col, .026, edge=True)
    p.line([(-.05, .72 * k), (.05, .72 * k)], "8a5c34", .035, edge=True); p.box(-.09, 1.16 * k, .09, 1.22 * k, "8a5c34", .025); p.box(-.022, 0, .022, .05, "3a3240", .008)


@_fx("shot", 1.1, "length of the cast", "centre", "plaster cast burst halves open healed pop drop fall")
def cast_pop(c, x, y, t, size=130, ang=0., fall=300., text_="", night=0, seed=0):
    """A plaster cast springs open: two halves jump off the arm or leg (ang = its direction) and drop `fall` px, white crumbs. The bare limb is under it."""
    u = t / 1.1
    a0 = min(1, t / .02) * clamp((1.1 - t) / .26)
    for sd in (-1, 1):
        px = x + sd * size * 1.1 * u
        py = y - size * (1.5 * u - 1.0 * u * u) + fall * u * u * 1.15
        with at(c, px, min(py, y + fall), 1, ang + sd * u * 3.2):
            c.scale(1, sd)
            I.rrect(c, -size * .5, 0, size, size * .17, size * .07); fill(c, nt("f8f6ee", night), a0, nt("8f8a7c", night), max(1.2, size * .02))
            for i in range(4):
                stroke(c, [(-size * .34 + i * size * .22, size * .02), (-size * .30 + i * size * .22, size * .14)], nt("cfcabb", night), size * .015, a0)
    rng = Random(2 + seed)
    for i in range(14):
        b, v = rng.uniform(0, tau), rng.uniform(.4, 1.2)
        dot(c, x + cos(b) * size * v * out3(u * 1.4), y + sin(b) * size * .6 * v * out3(u * 1.4) + fall * .6 * u * u, size * rng.uniform(.015, .045) * (1 - u), nt("ffffff", night), a0, 1, nt("b5b0a2", night), 1)
    star4(c, x, y, size * .5 * bell(u * 3.2), "fff3bf", 1, .25, n=6)


@_fx("loop", 2.4, "height of the letters", "centre", "snore sleep zzz tired")
def snore(c, x, y, t, size=60, d=1, night=0, seed=0):
    """Three Z leave the mouth and grow."""
    for i in range(3):
        u = (t / 2.4 + i / 3) % 1
        s = size * (.35 + .75 * u)
        with at(c, x + d * size * (.4 + 1.7 * u) + size * .15 * sin(u * 6), y - size * 2.3 * u, 1, d * .18 * sin(u * 7)):
            fx.text(c, "Z", 0, 0, s, "ffffff" if night else "4a4a72", bell(u) ** .6, halo="2b3160" if night else "ffffff", hw=s * .16)

# Street and race props. Coordinates in metres above the base.
_D, _R, _Y, _W = "353449", "e65b49", "ffc449", "fff6da"


@_obj((.4,.4), dict(centre=(0,.2)), "clock wall time second hall", anchor="centre", group="stand")
def wall_clock(p,v, seconds=32404):
    """Seconds since midnight, including fractions for a moving second hand."""
    p.oval(0,.2,.2,.2,_D)
    p.oval(0,.2,.18,.18,_W)
    def point(t,r):
        return sin(tau*t)*r*p.d, .2+cos(tau*t)*r                  # d=-1 must not mirror the time
    for i in range(12):
        p.line([point(i/12,.16),point(i/12,.125 if i%3==0 else .145)],_D,.009)
    for period,r,w,col in [(43200,.095,.017,_D),(3600,.13,.011,_D),(60,.15,.005,_R)]:
        p.line([(0,.2),point(seconds/period,r)],col,w)
    p.oval(0,.2,.014,.014,_R)


def _wheels(p,r,roll):
    for x in (-.32,.32):
        p.oval(x,r,r,r,_D)
        p.oval(x,r,r*.66,r*.66,"ccd1df")
        p.line([(x,r),(x+r*.55*cos(roll),r-r*.55*sin(roll))],_D,r*.18)


@_obj((1.1,.96),dict(handle=(-.56,.94),basket=(0,.51)), "shopping trolley cart kit push", ("side",),"base","stand")
def trolley(p,v,roll=0.,layer="both"):
    """Place cargo at basket between back and front. roll in radians."""
    if layer != "front":
        _wheels(p,.075,roll)
        p.line([(.36,.15),(-.34,.15),(-.45,.94),(-.56,.94)],"a7afbf",.043,edge=True)
        p.line([(-.56,.94),(-.46,.94)],_R,.05,edge=True)
        p.box(-.4,.46,.39,.51,"a7afbf",.01)
    if layer != "back":
        for i in range(10):
            x=(i-4.5)*.087
            p.line([(x,.49),(x*1.15,.86)],"8994a7",.014)
        for y in (.6,.72,.855):
            p.line([(-.45,y),(.46,y)],_R if y>.8 else "8994a7",.036 if y>.8 else .014)


@_obj((1.1,1.13),dict(handle=(-.56,.96),baby=(.15,.7)), "pram stroller baby", ("side",),"base","stand")
def pram(p,v,roll=0.):
    _wheels(p,.125,roll)
    p.line([(-.32,.16),(.32,.64)],_D,.04)
    p.line([(.32,.16),(-.45,.96),(-.56,.96)],_D,.04)
    p.poly([(-.46,.73),(-.43,.98),(-.24,1.13),(-.06,1.12),(.08,.75)],"b2617d")
    p.line([(-.4,.74),(-.1,1.11)],"f3b1b1",.026)
    p.poly([(-.46,.75),(.47,.75),(.33,.43),(-.32,.43)],"ea8791")
    p.box(-.48,.71,.48,.78,_W,.03)


@_obj((.22,.43),dict(grip=(0,.4),medal=(0,.11)), "cardboard medal last place ribbon")
def card_medal(p,v,label="41"):
    p.line([(-.09,.4),(0,.16),(.09,.4)],_R,.035,edge=True)
    p.oval(0,.11,.11,.11,"b27d50")
    p.oval(0,.115,.098,.095,"e8ba7f")
    p.text(label,0,.115,.14,.105)


@_obj((.046,.30),dict(grip=(0,.065),tip=(0,.27)), "relay baton race pass")
def baton(p,v,col=_R):
    p.box(-.023,0,.023,.30,col,.012)
    for y in (.04,.23):
        p.box(-.023,y,.023,y+.022,_W,0,0)
    p.line([(-.012,.02),(-.012,.28)],"ffffff",.005,.6)


@_obj((.21,.12),dict(grip=(-.06,.05)), "sandwich bite lunch bread")
def sandwich(p,v,bite=0.):
    """bite 0..1 cuts a scallop out of the right edge."""
    for i,col in enumerate(("eab16a","75ae50",_R,_Y,"ffcf87")):
        y=i*.023
        x=.105-.016*clamp(bite)*(1,2,3,2,1)[i]
        p.box(-.105,y,x,y+.029,col,.012)
    p.line([(-.09,.111),(.037,.111)],_W,.006)


@_obj((.24,.14),dict(grip=(-.015,.02)), "banana fruit")
def banana(p,v):
    p.poly([(-.12,.09),(-.065,.04),(.032,.035),(.088,.105),(.09,.14),(.11,.14),(.108,.083),(.067,.01),(-.023,0),(-.09,.024)],_Y,smooth=True)
    p.line([(-.066,.043),(.006,.02),(.063,.044)],"fff29e",.009)
    p.box(.086,.126,.112,.145,"785136",.004)


@_obj((.24,.093),dict(grip=(0,.04)), "hot dog sausage mustard food")
def hot_dog(p,v):
    p.box(-.10,.02,.10,.093,"e7a352",.036)
    p.box(-.12,.023,.12,.078,"bb4633",.026)
    p.line([(-.09+i*.018,.058+.01*(-1)**i) for i in range(11)],_Y,.009)
    p.box(-.105,0,.105,.043,"ffbf73",.02)


@_obj((.25,.26),dict(grip=(0,.067)), "radio music antenna speaker")
def radio(p,v):
    p.line([(-.09,.12),(.065,.26)],_D,.007)
    p.box(-.125,0,.125,.143,"bc5042",.018)
    p.box(-.11,.098,.106,.13,_W,.006)
    p.line([(.045,.101),(.045,.127)],_R,.006)
    for i in range(4):
        p.line([(-.1,.02+i*.019),(.022,.02+i*.019)],_D,.01)
    p.oval(.072,.05,.029,.029,_W)


@_obj((.8,1.65),dict(grip=(0,.87)), "road sign stand arrow warning",anchor="base",group="stand")
def road_sign(p,v):
    p.box(-.28,0,.28,.08,_D,.025)
    p.box(-.032,.08,.032,1.25,"a2acbb")
    for r,col in ((.4,_D),(.37,_Y)):
        p.poly([(-r,1.25),(0,1.25+r),(r,1.25),(0,1.25-r)],col,0)
    p.poly([(-.19,1.21),(.04,1.21),(.04,1.12),(.21,1.25),(.04,1.38),(.04,1.29),(-.19,1.29)],_D)


@_obj((.47,.23),dict(grip=(0,.20)), "spare shoes sneakers lace bow")
def sneakers(p,v):
    for x,y in ((-.1,.06),(.08,0)):
        p.poly([(x-.13,y+.02),(x-.12,y+.12),(x-.03,y+.09),(x+.11,y+.055),(x+.14,y+.01)],_W)
        p.box(x-.14,y,x+.15,y+.032,"b8bbc7",.012)
        p.line([(x,y+.08),(0,.19)],_R,.012)
    for d in (-1,1):
        p.poly([(0,.19),(d*.09,.235),(d*.08,.155)],_R)
    p.oval(0,.19,.025,.024,_R)


@_obj((.35,.16),dict(grip=(-.16,.08),centre=(0,.08)), "sleep mask blindfold eyes", ("front","back"))
def sleep_mask(p,v,eyes=True):
    """Same felt-tip eyes as X.wear_mask."""
    import la_moves_extra as X
    p.c.save()
    p.c.translate(0,-.08)
    tint = "".join("%02x" % round(255*k) for k in p.col(X.MASK_COL))
    X.draw_mask(p.c,.35,.16,eyes,col=tint,back=v=="back")
    p.c.restore()


@_obj((.39,.49),dict(eyes=(0,.34)), "cat chimney pet mask",anchor="base",group="stand")
def cat(p,v,mask=False,col="e5a059",look=0.):
    p.line([(.05,.06),(.18,.10),(.21,.22)],col,.044,edge=True)
    p.oval(0,.15,.111,.15,col)
    p.oval(0,.105,.067,.092,_W,0)
    for d in (-1,1):
        p.oval(d*.065,.022,.043,.022,_W)
        p.poly([(d*.132,.35),(d*.12,.49),(d*.03,.407)],col)
    p.oval(0,.33,.147,.109,col)
    for d in (-1,1):
        p.oval(d*.06,.348,.032,.038,_W)
        p.oval(d*.06+look*.012,.355,.014,.026,_D,0)
        p.line([(d*.069,.292),(d*.17,.285)],_D,.006)
    p.poly([(-.018,.303),(.018,.303),(0,.283)],"ed9388")
    if mask:
        sleep_mask(p.c,0,-.348,.92,at="centre",eyes=False)


@_obj((2.2,1.24),dict(grip=(0,.16),tip=(0,1.24)), "umbrella beach rain crowd open shade")
def big_umbrella(p,v,open_=1.,width=2.2,col="e45950",stripe=_W):
    """width in metres. Animate open_ 0..1 with grip locked."""
    p.line([(-.12,.08),(-.10,.03),(-.03,.03),(0,.08),(0,1.225)],_D,.034)
    r=.055+(.5*width-.055)*clamp(open_)
    bottom=.28+.50*clamp(open_)
    for i in range(6):
        a,b=(i-3)/3,(i-2)/3
        def top(x):
            return bottom+(1.17-bottom)*math.sqrt(max(0,1-x*x))
        pts=[(r*x,top(x)) for x in (a,(a+b)/2,b)]
        pts.extend([(b*r,bottom-.043),((a+b)*r/2,bottom+.02),(a*r,bottom-.043)])
        p.poly(pts,col if i%2==0 else stripe)


@_obj((10,14),dict(basket=(0,.2),tear=(3.9,10),peg=(0,0)), "hot air balloon coral torn rescue basket",anchor="base",group="stand")
def hot_air_balloon(p,v,torn=0.,col="ef725f"):
    """Coral envelope with one turquoise band. torn 0..1 opens a split."""
    for d in (-1,1):
        p.line([(d*.85,.9),(d*1.4,3.5)],_D,.074)
    p.box(-1,0,1,1.1,"bf8150",.16)
    for y in (.25,.5,.75,1):
        p.line([(-.95,y),(.95,y)],"704839",.056)
    def radius(y):
        return 1.4+.62*(y-3.2) if y<9 else math.sqrt(max(0,25-(y-9)**2))
    ys=[3.2,4,5,6,7,8,9,10,11,12,13,13.6,13.9,14]
    for r,c in ((1,col),(.68,"ff9470"),(.28,col)):
        p.poly([(d*r*radius(y),y) for d in (1,-1) for y in (ys if d==1 else ys[::-1])],c)
    p.poly([(-5,9),(5,9),(4.9,8),(-4.9,8)],"33b8af")
    if torn:
        p.poly([(4.45,11),(4.32-2.6*torn,10.4),(4.4-1.8*torn,10),(4.6-2*torn,9.3),(4.95,9.9)],"712e42")
        p.poly([(4.45,11),(4.9,10),(4.9+torn,9.4)],col)


@_obj((.06,2),lambda v,h=2,**kw:dict(top=(0,h),grip=(0,.25*h),end=(0,0)), "rope festival fray threads",anchor="top")
def rope(p,v,h=2,threads=4):
    """threads 4..0 still spanning the damaged section near the lower end."""
    for a,b in ((0,.12*h),(.19*h,h)):
        p.line([(0,a),(0,b)],"d29856",.05,edge=True)
        for i in range(int((b-a)/.05)):
            p.line([(-.02,a+i*.05),(.02,a+i*.05+.025)],"ffe1a0",.009)
    for i in range(4):
        x=(i-1.5)*.012
        if i<threads:
            p.line([(x,.12*h),(-x,.19*h)],"ae7748",.011)
        else:
            for y,d in ((.12,1),(.19,-1)):
                p.line([(x,y*h),(x*2,y*h+d*.025*h)],"be8546",.011)


@_obj((.36,.23),dict(grip=(-.16,.11)), "plate biscuits cookies wind ben")
def plate(p,v,label="FOR THE WIND",count=3,chocolate=False):
    p.oval(0,.115,.18,.115,"a6dad7")
    p.oval(0,.115,.156,.097,_W)
    p.text(label,0,.065,.20,.04)
    for i in range(count):
        x=(i-(count-1)/2)*.074
        p.oval(x,.14,.041,.034,"865039" if chocolate else "eda960")
        for j in range(3):
            p.oval(x+.018*cos(j*2),.14+.015*sin(j*2),.005,.005,"562e24",0)


@_obj((.089,.073),dict(grip=(0,.01),eye=(.015,.039)), "mini camera cam eye hidden")
def mini_cam(p,v,on=True):
    p.box(-.044,0,.044,.073,_D,.01)
    for r,col in ((.026,"9aa4ae"),(.021,"161d32"),(.013,"43637c")):
        p.oval(.015,.039,r,r,col)
    p.oval(.009,.045,.005,.005,_W,0)
    p.oval(-.028,.056,.007,.007,_R if on else "191a23",0)


@_obj((3,.85),dict(top=(0,.8)), "cloud sleep sky",anchor="base",group="stand")
def cloud(p,v):
    for x,y,r in ((0,.32,1.49),(-.82,.47,.52),(.84,.46,.57),(0,.5,.86)):
        p.oval(x,y,r,.31,"c5daec",0)
        p.oval(x,y+.07,r*.98,.28,"fffaf1",0)


@_obj((.023,.18),dict(grip=(0,.055),tip=(0,0)), "ink pen bank nib")
def pen(p,v,col=_D):
    p.poly([(-.01,.033),(0,0),(.01,.033)],"dba44f")
    p.box(-.011,.032,.011,.18,col,.005)
    p.box(-.011,.104,.011,.115,_Y)
    p.line([(.008,.166),(.015,.162),(.015,.127)],_Y,.004)


@_obj((.42,.32),dict(page=(0,.16),grip=(-.18,.14)), "sketchbook crayon family cover drawing ink black", ("clean","black","blank"),"page")
def sketchbook(p,v):
    p.box(-.21,0,.21,.32,"914c39",.01)
    p.box(-.195,.012,.195,.31,_W,.007)
    p.box(-.18,.032,.18,.29,"fffdf1")
    if v!="blank":
        p.text("OUR FAMILY",0,.246,.254,.046,"b94941")
        for i,col in enumerate(("748a41","5189d2","e87892","a37254","d2a031")):
            x=(i-2)*.066
            y=(.176,.157,.14,.176,.155)[i]
            p.oval(x,y,.021,.022,col)
            p.line([(x,y-.02),(x,.097)],col,.01)
            for d in (-1,1):
                p.line([(x,.097),(x+d*.017,.065)],col,.006)
                p.line([(x,y-.026),(x+d*.025,y-.012)],col,.005)
                p.oval(x+d*.025,y-.012,.011,.013,col,0)
                p.line([(x+d*.007,y+.003),(x+d*.007,y+.005)],_D,.005)
        if v=="black":
            for i in range(21):
                x=-.157+i*.014
                p.line([(x,.061+.015*sin(i)),(x+.019,.26+.014*cos(i))],"211d2a",.022)
    for x in (-.14,.14):
        p.box(x-.024,.278,x+.024,.30,"e7ca7d",0,0,.7)


@_obj((.32,4.4),dict(top=(0,4.4)), "tide pole harbour flood depth",anchor="base",group="stand")
def tide_pole(p,v):
    p.box(-.16,0,.16,4.4,_W)
    for i in range(1,44):
        p.line([(-.15,i/10),(-.04 if i%5 else .135,i/10)],_R,.035)
        if i%10==0:
            p.text(str(i//10),.066,i/10+.133,.135,.18)


@_obj((.2,.25),dict(grip=(0,.1)), "cinema popcorn movie snack")
def popcorn(p,v):
    for i in range(17):
        p.oval((i%6-2.5)*.03,.184+.021*(i//6)+.008*sin(i),.021,.022,(_W,"ffdd85")[i%2])
    for i in range(-3,4):
        x=i*.02
        p.poly([(x-.01,0),(x+.01,0),((x+.01)*1.37,.19),((x-.01)*1.37,.19)],_R if i%2 else _W,0)
    p.box(-.10,.18,.10,.196,_R,.004)


@_obj((.35,1.45),dict(grip=(0,1.06),lower=(0,.78),tip=(0,0)), "mop broom floor brush ink",("mop","broom"))
def mop(p,v,head_only=False):
    if not head_only:
        p.box(-.018,.08,.018,1.45,"b48049",.016)
    for i in range(-5,6):
        p.line([(i*.016,.14),(i*.031,.017)],"92bdb6" if v=="mop" else "423442",.032,edge=True)
    p.box(-.11,.117,.11,.166,_R,.014)


@_obj((1.2,.9),dict(centre=(0,.45)), "gold frame picture painting museum",anchor="centre",group="stand")
def gold_frame(p,v):
    """Transparent opening 1.0 x .70 m."""
    for w,col in ((.10,"a86c27"),(.082,_Y),(.046,"d89432"),(.015,"ffed9d")):
        p.line([(-.55,.05),(.55,.05),(.55,.85),(-.55,.85),(-.55,.05)],col,w)
    for x in (-.55,.55):
        for y in (.05,.85):
            p.oval(x,y,.046,.046,_Y)


@_obj((.17,.11),dict(grip=(.078,.062),rim=(0,.105)), "tea cup cocoa mug")
def tea_cup(p,v,col="a9dbd3",drink="784931"):
    p.line([(.054,.083),(.097,.083),(.094,.05),(.057,.03)],col,.013,edge=True)
    p.poly([(-.064,.098),(-.042,.005),(.043,.005),(.064,.098)],col)
    p.oval(0,.098,.064,.014,_W)
    p.oval(0,.098,.052,.01,drink,0)


@_obj((.17,.32),dict(grip=(0,.3)), "ribbon award last race")
def last_ribbon(p,v,label="LAST",col="ac4e6b"):
    for d in (-1,1):
        p.poly([(0,.224),(.055*d,.22),(.08*d,0),(.044*d,.034),(.01*d,.008)],col)
    p.poly([(sin(i*pi/16)*r,.23+cos(i*pi/16)*r) for i in range(32)
            for r in [.084 if i%2 else .073]],col)
    p.oval(0,.23,.056,.056,_W)
    p.text(label,0,.23,.092,.043)


@_obj((1.24,.84),dict(grip=(0,.8)), "race track hurdle jump",anchor="base",group="stand")
def hurdle(p,v):
    for x in (-.54,.54):
        p.box(x-.07,0,x+.07,.048,_D,.01)
        p.box(x-.023,.048,x+.023,.78,"cdd2dc")
    p.box(-.62,.75,.62,.84,_W,.01)
    for i in range(-2,3):
        p.box(i*.24-.062,.75,i*.24+.062,.84,_R,0,0)


@_obj((2,.26),dict(top=(0,.26),grip=(-.97,.13)), "mattress bed rescue",anchor="base",group="stand")
def mattress(p,v,col="e8e6d9"):
    p.box(-1,0,1,.26,col,.083)
    for y in (.043,.212):
        p.line([(-.96,y),(.96,y)],"aba7aa",.016)
    for i in range(-4,5):
        p.oval(i*.21,.127,.019,.019,"c3bdb2")


@_obj((.32,.27),dict(top=(0,.18)), "birthday cake candle icing",anchor="base",group="stand")
def birthday_cake(p,v,dent=0.):
    p.box(-.16,.008,.16,.17,"cc7a65",.018)
    p.box(-.16,.076,.16,.098,_W)
    for i in range(-4,5):
        y=.164-.036*dent*max(0,1-abs(i-2)/2)
        p.oval(.034*i,y,.025,.024,_W)
    p.box(-.009,.184,.009,.242,"c15668")
    p.oval(0,.26,.011,.019,_Y)


@_obj((.54,.96),dict(seat=(0,.47),grip=(-.23,.87)), "chair cafe loose float stool",("chair","stool"),"base","stand")
def cafe_chair(p,v,col="ac6245"):
    for d in (-1,1):
        p.line([(d*.23,.024),(d*.19,.43)],col,.042,edge=True)
    if v=="chair":
        p.line([(-.2,.43),(-.24,.92)],col,.045,edge=True)
        p.box(-.275,.73,-.205,.96,col,.022)
    p.box(-.27,.406,.27,.47,col,.023)


@_obj((1.55,1.2),dict(keys=(0,.75),lid=(0,1.2)), "piano upright music school stage",anchor="base",group="stand")
def piano(p,v,open_=0.):
    p.box(-.74,.04,.74,1.17,"462e31",.025)
    p.box(-.66,.83,.66,1.11,"704539",.026)
    for d in (-1,1):
        p.box(d*.68-.056,0,d*.68+.056,.78,"583634",.017)
        p.box(d*.088-.024,.046,d*.088+.024,.09,_Y)
    p.box(-.77,.58,.77,.78,_D,.012)
    for i in range(35):
        x=-.70+.04*i
        p.box(x,.63,x+.04,.756,_W,0,.35)
        if i%7 in (0,1,3,4,5):
            p.box(x+.028,.68,x+.052,.76,_D,0,0)
    p.box(-.78,1.16,.78,1.2,"674237",.013)
    p.line([(-.75,1.2),(-.75+1.5*cos(.48*open_),1.2+1.5*sin(.48*open_))],"412837",.044,edge=True)


@_obj((.75,1.55),dict(grip=(0,1.03)), "kite diamond wind string")
def kite(p,v):
    p.line([(0,.61),(.09,.36),(-.055,.22),(0,.01)],_D,.016)
    for x,y in ((.09,.36),(-.055,.22)):
        p.poly([(x-.08,y+.05),(x+.08,y-.05),(x+.08,y+.05),(x-.08,y-.05)],_R)
    for d in (-1,1):
        p.poly([(0,1.55),(d*.37,1.21),(0,.61)],_Y if d>0 else _R)
    p.line([(-.37,1.21),(.37,1.21)],_W,.018)


@_obj((2,2.3),lambda v,ang=0.,**kw:dict(seat=(1.75*sin(ang),2.22-1.75*cos(ang))),
      "swing playground garden swing seat",anchor="base",group="stand")
def swing(p,v,ang=0.):
    """Angle in radians, positive towards screen right with d=1. Seat follows the ropes."""
    for d in (-1,1):
        p.line([(d*.95,.034),(d*.8,2.24)],"538577",.068,edge=True)
        p.line([(d*.29,2.22),(d*.29+1.75*sin(ang),2.22-1.75*cos(ang))],"936747",.025,edge=True)
    p.box(-.9,2.19,.9,2.30,"518475",.04)
    x,y=1.75*sin(ang),2.22-1.75*cos(ang)
    p.box(x-.34,y-.06,x+.34,y,"cc7946",.018)


@_obj((.23,.12),dict(grip=(-.096,.08)), "soup bowl dish pudding dessert", ("soup","pudding"))
def bowl(p,v,col="87b6a6"):
    p.poly([(-.114,.10),(-.056,.004),(.056,.004),(.114,.10)],col)
    p.oval(0,.10,.114,.02,_W)
    p.oval(0,.10,.102,.013,"d7a238" if v=="soup" else "8d4629",0)
    if v=="pudding":
        p.oval(0,.121,.072,.047,"96552c")
        p.oval(.014,.17,.017,.017,_R)
    else:
        for x in (-.052,.006,.047):
            p.oval(x,.104,.011,.01,"6f8e37",0)


@_obj((.048,.20),dict(grip=(0,.04)), "spoon soup pudding cutlery")
def spoon(p,v):
    p.box(-.009,0,.009,.166,"b9c0d0",.007)
    p.oval(0,.167,.024,.033,"c8d2db")
    p.line([(-.012,.165),(-.006,.184)],_W,.006)


@_obj((.66,1.34),dict(phone=(0,1.34)), "tripod phone live stream",anchor="base",group="stand")
def tripod(p,v):
    """Mount ob.phone at the phone grip with at='base'."""
    for x in (-.31,0,.31):
        p.line([(x,.02),(0,.89)],_D,.029)
        p.box(x-.022,0,x+.022,.045,"242334",.008)
    p.box(-.021,.83,.021,1.34,"afb4be")
    p.box(-.064,1.302,.064,1.34,_D,.012)


@_obj((.14,.31),dict(mouth=(0,.236),tube=(.07,.01)), "oxygen mask hospital tube",anchor="mouth")
def oxygen_mask(p,v):
    p.line([(0,.19),(0,.12),(.07,.01)],"77bcb5",.012,edge=True)
    p.poly([(-.064,.206),(-.025,.3),(.025,.3),(.064,.206),(0,.168)],"97d4d6",1,.74,True)
    p.line([(-.034,.233),(-.021,.268)],"ffffff",.008)
    p.box(-.022,.167,.022,.208,"528982",.006)


@_obj((.53,.6),dict(eyes=(0,.275)), "paper bag robber disguise mask",anchor="eyes")
def paper_bag(p,v):
    """Two uneven holes cut through to the face. Centre on the eye line."""
    c = p.c
    c.save()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.new_path()
    c.rectangle(-.264,-.6,.528,.6)
    for x,y,r in ((-.095,.275,.061),(.095,.282,.054)):
        c.new_sub_path()
        c.arc(x,-y,r,0,tau)
    p.fin("d6a96f")
    c.restore()
    p.line([(-.225,.02),(-.225,.54),(.24,.54)],"ae7843",.011)
    p.line([(.17,.01),(.216,.101),(.22,.03)],"ae7843",.008)


@_obj((.46,.08),dict(centre=(0,.04),grip=(-.21,.04)), "race sweat headband sport")
def headband(p,v,col=_R):
    p.box(-.23,0,.23,.08,col,.029)
    p.line([(-.218,.043),(.218,.043)],_W,.014)


@_obj((.68,.39),dict(brim=(0,.04)), "nightcap hat sleep",anchor="brim")
def nightcap(p,v):
    p.poly([(-.22,.047),(-.174,.274),(.037,.386),(.248,.331),(.39,.164),(.16,.235),(.215,.04)],"b3627c")
    p.box(-.235,.004,.238,.082,_W,.032)
    p.oval(.392,.161,.056,.056,_W)


@_obj((.10,.104),dict(mouth=(0,.065)), "dummy pacifier baby",anchor="mouth")
def pacifier(p,v):
    p.oval(0,.068,.05,.036,"f3ab96")
    p.oval(0,.034,.031,.031,"f6d781")
    p.oval(0,.065,.024,.021,"cb6159")


@_obj((1.18,1.4),dict(grip=(0,.48)), "roof aerial antenna tv",anchor="base",group="stand")
def aerial(p,v):
    p.box(-.027,0,.027,1.35,"aaaeb8")
    for i in range(5):
        x=(i-2)*.212
        h=.26-.037*i
        p.line([(x-.11,1.12-h),(x+.11,1.12+h)],"a6adbd",.024,edge=True)
    p.line([(-.56,1.12),(.56,1.12)],_D,.037)


@_obj((.17,.08),dict(grip=(-.064,.04)), "cinema ticket movie")
def cinema_ticket(p,v):
    p.box(-.085,0,.085,.08,"f9c26b",.008)
    p.text("ADMIT ONE",-.015,.04,.116,.043)
    for i in range(4):
        p.line([(.056,.006+i*.02),(.056,.016+i*.02)],_D,.003)


@_obj((.12,.11),dict(grip=(0,.055)), "sticky tape paper repair")
def tape_roll(p,v):
    c=p.c
    c.save()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.new_path()
    for r in (.054,.031):
        c.new_sub_path()
        c.arc(0,-.055,r,0,tau)
    p.fin("e5c795")
    c.restore()
    p.poly([(.024,.102),(.089,.066),(.087,.036),(.043,.062)],_W,.5,.8)
