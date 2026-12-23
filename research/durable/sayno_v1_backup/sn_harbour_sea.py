"""Say No, harbour 2/4: the sea (rows of drawn wave shapes), rain, spray, the wall, the rock.

The sea is one function of world place and time: surface(x, d, t). Rows of water stand at fixed distances and are painted far to near, people
and things between them: what is under water is covered by water, nothing is faked per shot. Every shape has a size that is a smooth function of
place and time (ribbons, never "find a crest and put a blob there"), so nothing pops from frame to frame."""
from sn_harbour_town import *
import numpy as np

# water 0..1 -> height of the still sea over the rock top (m). Fitted on OMAR (1.34 m) standing on the rock.
TIDE = ((0., -.55), (.12, -.04), (.20, .08), (.35, .26), (.55, .48), (.80, .71), (1., .87))
NAMED = dict(low=0., dry=.0, shoes=.20, knees=.35, belt=.55, chest=.80, chin=1.)


def tide(water):
    """name or 0..1 -> level in metres over the rock top"""
    w = NAMED[water] if isinstance(water, str) else min(1.05, max(-.3, water))
    if w <= 0:
        return TIDE[0][1] + w
    for (a, u), (b, v) in zip(TIDE, TIDE[1:]):
        if w <= b:
            return u + (v - u) * (w - a) / (b - a)
    return TIDE[-1][1] + .6 * (w - 1)


# (kx, kd, omega, share, phase): long swell toward the wall, then shorter crossing waves
WAVES = ((.42, 1.05, 1.15, .40, .0), (-.95, .62, 1.55, .27, 1.7), (1.75, .55, 2.05, .19, 4.1), (-2.7, 1.3, 2.7, .14, 2.6))


class Sea:
    """wave 0..1 (.12 calm afternoon, .35 a windy day, .85 storm)."""
    def __init__(self, level, wave, t, calm=()):
        self.level, self.wave, self.t = level, wave, t
        self.amp = .022 + .30 * wave
        self.calm = calm                                       # [(x, d, r)]: smaller waves there, so a face stays free

    def shape(self, x, d):
        """-1 .. 1, pointed crests and flat troughs"""
        x = np.asarray(x, float)
        s = np.zeros_like(x + d)
        for kx, kd, om, a, ph in WAVES:
            u = .5 + .5 * np.sin(kx * x + kd * d + om * self.t + ph)     # + om t: the waves run toward the wall (d gets smaller)
            s = s + a * (2 * u ** 1.9 - .80)
        return s

    def damp(self, x, d):
        k = np.ones_like(np.asarray(x, float) + d)
        for cx, cd, r in self.calm:
            k = k * (1 - .62 * np.exp(-(((x - cx) / r) ** 2 + ((d - cd) / r) ** 2)))
        return k

    def h(self, x, d, near=1.):
        return self.level + self.amp * near * self.damp(x, d) * self.shape(x, d)

    def at(self, x, d):
        return float(self.h(np.array([float(x)]), d)[0])

    def slope(self, x, d, w=1.6):
        """angle (rad) of the water under a boat of length w"""
        return math.atan2(self.at(x + w / 2, d) - self.at(x - w / 2, d), w)


def smooth(a, b, v):
    u = np.clip((v - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


def _path(c, X, Y, X2=None, Y2=None):
    c.new_path()
    for a, b in zip(X.tolist(), Y.tolist()):
        c.line_to(a, b)
    if X2 is not None:
        for a, b in zip(X2[::-1].tolist(), Y2[::-1].tolist()):
            c.line_to(a, b)
        c.close_path()


def _fill(c, col, a=1.):
    c.set_source_rgba(*I.C(col), a); c.fill()


RATIO, Z0 = 1.105, 1.15


def ladder(lens):
    """the fixed distances of the rows, far to near: [(z, d)]"""
    zmax = 60. if lens.v.look == "town" else 420.
    n = int(math.log(zmax / Z0) / math.log(RATIO))
    return [(Z0 * RATIO ** i, lens.d(Z0 * RATIO ** i)) for i in range(n, -1, -1)]


def rows(c, lens, sea, tod):
    """[(z, paint)] for every row of water in the picture"""
    lad = ladder(lens)
    x0, y0, x1, y1 = c.clip_extents()
    out = []
    for i, (z, d) in enumerate(lad):
        m = lens.m(d)
        base = lens.yv + (lens.eye - sea.level) * m
        nz = lad[i + 1] if i + 1 < len(lad) else None
        low = lens.yv + (lens.eye - sea.level + sea.amp) * lens.m(nz[1]) + 6 if nz else H + 60
        if base - 1.3 * sea.amp * m > y1 or low < y0:
            continue
        out.append((z, lambda c, i=i, z=z, d=d, low=low: _row(c, lens, sea, tod, i, len(lad), z, d, low, x0, x1)))
    return out


def _row(c, lens, sea, tod, i, n, z, d, low, x0, x1):
    G = LIGHT[tod]
    deep, mid, light, foam, ink = G["sea"]
    m = lens.m(d)
    near = float(smooth(.1, 2.6, z))                              # right under the lens the waves are lower
    if lens.v.look == "town" and d < 0:                           # behind the wall's line there is water only at the right, past its end
        x0 = max(x0, lens.pt(11.2, 0, 0)[0])
        if x0 >= x1:
            return
    step = max(4., min(16., .06 * m)) / min(2.6, max(.75, abs(c.user_to_device_distance(1, 0)[0]) * 1.1))
    X = np.arange(math.floor(x0 / step) - 1, math.ceil(x1 / step) + 2) * step
    wx = lens.x(X, d)
    s = sea.shape(wx, d)
    amp = sea.amp * near * sea.damp(wx, d)
    Y = lens.yv + (lens.eye - sea.level - amp * s) * m
    air = min(.62, max(0., (z - 9) / 75.)) if lens.v.look == "sea" else min(.35, max(0., (z - 12) / 70.))
    f = 1 - i / n
    q = lambda col, k=1.: hexmix(col, G["haze"], air * k)
    body = q(hexmix(deep, mid, .30 + .42 * f + (.10 if i % 2 else 0.)))
    c.new_path(); c.move_to(X[0], low)
    for a, b in zip(X.tolist(), Y.tolist()):
        c.line_to(a, b)
    c.line_to(X[-1], low); c.close_path(); _fill(c, body)
    crest = smooth(-.05, .75, s)                                 # 0 trough .. 1 crest
    u = m * (.35 + .65 * near) * (.45 + .8 * sea.wave)
    px = min(1., m / 60.)                                         # far away the details become thin
    # light face under the crest: a band that swells with the wave
    th = u * .20 * crest
    _path(c, X, Y, X, Y + th + 1.); _fill(c, q(hexmix(mid, light, .38)), .85)
    # dark hollow in front of the crest
    dip = smooth(.15, .85, 1 - crest) * u * .07
    _path(c, X, Y + u * .20, X, Y + u * .20 + dip); _fill(c, q(deep), .45)
    # foam: only on high crests, its lower edge is scalloped and travels with the wave
    lim = .62 - .62 * sea.wave
    fk = smooth(lim, lim + .55, s) * float(smooth(.10, .55, np.array(sea.wave)))
    if fk.max() > .02:
        sc = .55 + .45 * np.abs(np.sin(wx * 4.3 + 2.1 * d + 1.1 * sea.t)) + .25 * np.sin(wx * 9.1 - 1.7 * sea.t + d)
        tf = u * .115 * fk * sc
        _path(c, X, Y - tf * .30, X, Y + tf + .4); _fill(c, q(foam, .6), .95)
        tl = u * .03 * fk
        _path(c, X, Y + tf + u * .035, X, Y + tf + u * .035 + tl); _fill(c, q(foam, .6), .55)
    # ink line with a living width
    lw = max(1.1, min(5., .018 * m)) * (.35 + .75 * crest) * (.6 + .4 * near)
    _path(c, X, Y - lw * .5, X, Y + lw * .5); _fill(c, q(ink, .8), .45 + .4 * px)
    # short light strokes on the water, fixed in the world, each one swells and goes
    gap = .8 if z < 9 else 1.25 if m > 45 else 2.6
    if m > 13:
        a, b = sorted((lens.x(x0, d), lens.x(x1, d)))
        for k in range(math.floor(a / gap) - 1, math.ceil(b / gap) + 1):
            r = ((k * 7919 + i * 104729) % 1009) / 1009.
            life = (sea.t * (.16 + .10 * r) + r * 7.3) % 1.
            w = math.sin(math.pi * life) ** 2
            if w < .05 or r > .8:
                continue
            x = k * gap + r * 1.1 + .25 * (life - .5)
            y = lens.yv + (lens.eye - sea.at(x, d)) * m + (low - lens.yv - (lens.eye - sea.level) * m) * (.25 + .5 * r) + u * .10
            ln = m * (.16 + .26 * r) * w
            X_ = lens.pt(x, 0, d)[0]
            c.new_path(); c.move_to(X_ - ln, y); c.curve_to(X_ - ln * .3, y - .045 * m * w, X_ + ln * .5, y - .03 * m * w, X_ + ln, y); c.curve_to(X_ + ln * .4, y + .012 * m, X_ - ln * .4, y + .012 * m, X_ - ln, y)
            c.close_path(); _fill(c, q(light), .60)


def glints(c, lens, sea, tod, lights):
    """[(z, paint)]: broken lamp or sun light on the water, short flat dashes. lights = [(x, d, width m)] or a screen column (sx,)"""
    col = LIGHT[tod]["glint"]
    out = []
    lad = ladder(lens)
    for i, (z, d) in enumerate(lad):
        if i + 1 >= len(lad) or (lens.v.look == "town" and d < .3):
            continue
        m = lens.m(d); y = lens.yv + (lens.eye - sea.level) * m
        gapy = lens.yv + (lens.eye - sea.level) * lens.m(lad[i + 1][1]) - y
        if y > H + 60 or gapy < 1:
            continue

        def go(c, i=i, z=z, d=d, m=m, y=y, gapy=gapy):
            for j, L in enumerate(lights):
                if len(L) == 1:
                    sx, w, fade = L[0], 26 + .10 * (y - lens.yv), 1.
                else:
                    sx, ly = lens.pt(L[0], 0, L[1]); p = lens.m(L[1])
                    sx = lens.pt(L[0], 0, L[1])[0]; w = p * L[2]; fade = 1 / (1 + (max(0, d) / 6.) ** 2)
                for k in range(2):
                    ph = i * 2.4 + j * 1.3 + k * 2.9
                    v = .5 + .5 * math.sin(sea.t * (1.5 + .3 * k) + ph)
                    ln = w * (.25 + .85 * v) * (1 + .06 * i * .1)
                    x = sx + w * (.55 + 1.2 * sea.wave) * math.sin(sea.t * .8 + ph * 1.7)
                    yy = y + gapy * (.25 + .45 * k) - sea.amp * m * .5 * math.sin(sea.t * 1.4 + ph)
                    hh = min(gapy * .16, max(1.3, ln * .07)) * (.4 + .6 * v)
                    c.new_path(); c.move_to(x - ln, yy); c.curve_to(x - ln * .4, yy - 1.6 * hh, x + ln * .3, yy - 1.3 * hh, x + ln, yy); c.curve_to(x + ln * .5, yy + 1.2 * hh, x - ln * .5, yy + 1.5 * hh, x - ln, yy); c.close_path()
                    _fill(c, col, .80 * fade * (.35 + .65 * v))
        out.append((z - 1e-3, go))
    return out


# ------------------------------------------------------------------ something in the water
def wet(c, fn, x, d, lens, sea, tod, hw=1.2, foam=1., deep=.55, wl=None):
    """fn(c) paints a person or a thing standing in the water at (x, d): over the water line it is whole, under it only a pale shape in the
    colour of the water that ends after `deep` metres. Foam lies round the body. Returns what fn returns."""
    m = lens.m(d); X0 = lens.pt(x, 0, d)[0]
    X = np.linspace(X0 - hw * m, X0 + hw * m, 33)
    Y = lens.yv + (lens.eye - sea.h(lens.x(X, d), d)) * m
    if wl is not None:
        Y = wl(X, Y)
    c.push_group(); r = fn(c); pat = c.pop_group()
    big = 4000
    c.save(); c.new_path(); c.move_to(X[0] - big, Y[0])
    for a, b in zip(X.tolist(), Y.tolist()):
        c.line_to(a, b)
    c.line_to(X[-1] + big, Y[-1]); c.line_to(X[-1] + big, -big); c.line_to(X[0] - big, -big); c.close_path(); c.clip()
    c.set_source(pat); c.paint(); c.restore()
    ym = float(Y.mean())
    c.save(); c.new_path(); c.move_to(X[0] - big, Y[0])
    for a, b in zip(X.tolist(), Y.tolist()):
        c.line_to(a, b)
    c.line_to(X[-1] + big, Y[-1]); c.line_to(X[-1] + big, big); c.line_to(X[0] - big, big); c.close_path(); c.clip()
    g = cairo.LinearGradient(0, ym, 0, ym + deep * m); g.add_color_stop_rgba(0, 0, 0, 0, .42); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.push_group(); c.set_source(pat); c.paint(); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(*I.C(LIGHT[tod]["sea"][1]), .55); c.paint(); g2 = c.pop_group()
    c.set_source(g2); c.mask(g); c.restore()
    return r


def collar(c, x, d, lens, sea, tod, w=.30, k=1., front=True, drops=7):
    """foam at a body: w = half width of the body (m). Two broken arcs that breathe, and drops that jump when a crest passes."""
    m = lens.m(d); X0, y = lens.pt(x, sea.at(x, d), d)
    foam, ink = LIGHT[tod]["sea"][3], LIGHT[tod]["sea"][4]
    n = 26
    wash = float(smooth(-.2, .8, np.array(float(sea.shape(np.array([x]), d)[0]))))
    for ring in range(2):
        rx = m * (w * (1.12 + .42 * ring) + .05 * wash); ry = rx * .20
        a = np.linspace(-.10 * math.pi, 1.10 * math.pi, n) if front else np.linspace(1.1 * math.pi, 1.9 * math.pi, n)
        th = m * (.030 - .012 * ring) * k * (.45 + .55 * np.abs(np.sin(a * (3.5 + ring) + sea.t * 1.3 + ring))) * (.7 + .6 * wash) * np.sin(np.linspace(.12, math.pi - .12, n)) ** .6
        X, Y = X0 + rx * np.cos(a), y + ry * np.sin(a) - .01 * m
        if not ring:
            _path(c, X, Y - th - max(1., .008 * m), X, Y + th + max(1., .008 * m)); _fill(c, ink, .45)
        _path(c, X, Y - th, X, Y + th); _fill(c, foam, .95 - .4 * ring)
    for j in range(drops):
        u = (sea.t * .9 + j * .37) % 1.
        s = (j % 2) * 2 - 1
        k2 = k * sea.wave * math.sin(math.pi * u)
        if k2 > .08:
            X = X0 + s * m * (w + .05 + .22 * u * (1 + (j % 3) * .5)); Y = y - m * (.55 * u * (1 - u) * (1 + .4 * (j % 3)))
            oval(c, X, Y, .022 * m * k2 + .6, .026 * m * k2 + .6, foam, 0, .95, out=False)


# ------------------------------------------------------------------ rain, spray, lightning
def rain(c, t, k, tod):
    """slanted drops over the part of the picture that is seen; three depths, whole lines"""
    if k <= .01:
        return
    x0, y0, x1, y1 = c.clip_extents(); w, h = x1 - x0, y1 - y0
    for lay, (n, ln, sp, a, lw) in enumerate(((70, .045, 1.25, .30, .0011), (48, .075, 1.75, .42, .0017), (20, .12, 2.4, .5, .0026))):
        c.new_path()
        for j in range(int(n * k)):
            r1, r2 = ((j * 7919 + lay * 31) % 997) / 997., ((j * 5231 + lay * 77) % 991) / 991.
            u = (r2 + t * sp) % 1.
            x = x0 + ((r1 * 1.35 - .33 * u) % 1.35 - .1) * w; y = y0 + (u * 1.25 - .15) * h
            c.move_to(x, y); c.line_to(x - .30 * ln * h, y + ln * h)
        c.set_source_rgba(*I.C("cfe3f5"), a); c.set_line_width(lw * w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def spray(c, lens, sea, tod, x, d, h0, t, per=2.6, size=1., seed=0):
    """one burst that comes again every `per` seconds: a fan of foam tongues with an ink edge, then drops. Starts and ends with nothing."""
    u = ((t + seed * .83) % per) / per / .62
    if not 0 < u < 1 or sea.wave < .3:
        return
    m = lens.m(d); X, Y = lens.pt(x, h0, d)
    foam, ink = LIGHT[tod]["sea"][3], LIGHT[tod]["sea"][4]
    k = size * m * smooth(.25, .9, np.array(sea.wave)).item()
    cyc = int((t + seed * .83) / per)
    rng = random.Random(seed * 13 + cyc)
    up = math.sin(math.pi * min(1, u * 1.06)) ** .75
    lean = rng.uniform(-.25, .25)
    puffs = [((v * .62) * k * (.8 + .4 * u), -.02 * k, (.15 + .07 * rng.random()) * k * (1 - .45 * abs(v)) * up ** .5) for v in ((j + .5) / 7 * 2 - 1 for j in range(7))]
    tong = []                                                       # over the heap of foam: curved tongues, thick at the foot, pointed at the tip
    for j in range(6):
        a_ = (j + .5) / 6 * 2 - 1 + rng.uniform(-.14, .14); hh = (1.25 - .6 * abs(a_)) * rng.uniform(.6, 1.2) * up * k; w_ = k * rng.uniform(.11, .17) * up ** .5
        tong.append([(((a_ * .46 + (a_ * .75 + lean) * v ** 1.7 * (.55 + .5 * u)) * k), -hh * v * (1 - .20 * v), w_ * (1 - v) ** .75 * (1 + .35 * math.sin(3.1 * v))) for v in (q / 10 for q in range(11))])
    c.save(); c.rectangle(-100, -2000, W + 200, Y + 2000 + .06 * k); c.clip()
    lw = max(1.6, .014 * m)
    shade = hexmix(foam, LIGHT[tod]["sea"][2], .5)
    for col, g, dx, dy, kk in ((ink, lw, 0, 0, 1), (shade, 0, 0, 0, 1), (foam, 0, -.012 * k, -.014 * k, .84)):
        for x_, y_, r in puffs:
            r = r * kk + g
            if r > .8:
                c.new_path(); c.arc(X + x_ + dx, Y + y_ + dy, r, 0, TAU); _fill(c, col)
        for T in tong:
            tip = T[-1]; c.new_path(); c.move_to(X + T[0][0] - T[0][2] * kk - g + dx, Y + T[0][1] + .05 * k)
            for x_, y_, w_ in T[:-1]:
                c.line_to(X + x_ - w_ * kk - g + dx, Y + y_ + dy)
            c.line_to(X + tip[0] + dx, Y + tip[1] - 1.6 * g + dy + (1 - kk) * .2 * k)
            for x_, y_, w_ in T[-2::-1]:
                c.line_to(X + x_ + w_ * kk + g + dx, Y + y_ + dy)
            c.close_path(); _fill(c, col)
    c.restore()
    e = 1.05 * k * up ** .5; hh = .075 * k * up                      # flat foam at its foot, so it sits in the water
    for g, col in ((lw * .8, ink), (0, foam)):
        c.new_path(); c.move_to(X - e - g, Y + .05 * k); c.curve_to(X - .4 * e, Y - hh - g, X + .4 * e, Y - hh * .8 - g, X + e + g, Y + .05 * k); c.curve_to(X + .4 * e, Y + .05 * k + hh * 1.2 + g, X - .5 * e, Y + .05 * k + hh + g, X - e - g, Y + .05 * k); c.close_path(); _fill(c, col, .6 if g else 1)
    for j in range(16):
        a, v = rng.uniform(-.8, .8), rng.uniform(1.1, 2.1)
        x_, y_ = X + (a + lean * u) * k * (1 + 1.3 * u), Y - k * (v * 1.9 * u - 2.1 * u * u)
        r = k * .045 * rng.uniform(.5, 1.2) * math.sin(math.pi * u) + .4
        if y_ < Y + 6:
            oval(c, x_, y_, r, r * 1.15, foam, 0, .95, out=False)


# ------------------------------------------------------------------ the wall, the steps, lamps
def wall(c, lens, sea, tod, t):
    """stone face with weed and tyres, coping, harbour steps (the rows of the crowd), street"""
    q = lambda col: lc(col, tod)
    x0, y0, x1, y1 = c.clip_extents()
    m = lens.m(0)
    X = lambda x: lens.pt(x, 0, 0)[0]
    Y = lambda h: lens.pt(0, h, 0)[1]
    xe = X(WALL_X1); xs = max(X(WALL_X0), -60)
    ink, lw = q("3f3a46"), max(1.4, .022 * m)
    # street and steps from the back to the front
    ya = lens.pt(0, WALL_H + STEPS * STEP_H + .05, D_TOWN + .3)[1]
    yb = lens.pt(0, WALL_H, -.2)[1]
    ya = min(ya, lens.pt(0, WALL_H + STEPS * STEP_H + .3, -2.)[1]); rect(c, xs, min(ya, yb) - 2, X(11.6) - xs, abs(yb - ya) + 6, q("cdbb9c"))
    for j in range(6):                                              # stones of the end of the steps
        yy = lens.pt(0, WALL_H + .4 * (j + 1), -2.)[1]; a = X(9.5); b = X(11.6)
        line(c, ((a, yy), (b, yy)), q("a8977a"), lw * .8)
        for k in range(3):
            u = a + (b - a) * (k + (.3 if j % 2 else .75)) / 3; line(c, ((u, yy), (u, yy + .4 * lens.m(-2.))), q("a8977a"), lw * .8)
    line(c, ((X(11.6), min(ya, yb) - 2), (X(11.6), yb)), ink, lw)
    for i in range(STEPS, 0, -1):
        d = -.9 - STEP_D * (i - 1) - STEP_D * .5
        a, b = lens.pt(STEP_X[0] - 1, WALL_H + STEP_H * i, d), lens.pt(STEP_X[1] + .4, WALL_H + STEP_H * (i - 1), d)
        S.box(c, a[0], a[1], b[0] - a[0], b[1] - a[1], q("bda988" if i % 2 else "c8b592"), 1, lw * .7)
        rect(c, a[0], a[1], b[0] - a[0], .07 * lens.m(d), q("efe2c4"))
    # ground behind the open end of the wall, back to the houses and trees
    g_ = [lens.pt(x, WALL_H, d) for x, d in ((9., -1.3), (WALL_X1, -1.3), (17.3, D_TOWN + .2), (9., D_TOWN + .2))]
    if lens.v.look == "town":
        c.save(); c.rectangle(X(11.6), -400, 6000, 4000); c.clip(); poly(c, g_, q("cdbb9c"), lw); c.restore()
    # top slab
    p0, p1 = lens.pt(0, WALL_H, -1.35)[1], lens.pt(0, WALL_H, 0)[1]
    rect(c, xs, p0, xe - xs, p1 - p0, q("e2d3b2"))
    # face
    bot = Y(-3.)
    rect(c, xs, Y(WALL_H), xe - xs, bot - Y(WALL_H), q("a89a86"))
    r = random.Random(7)
    for j in range(9):
        ha, hb = WALL_H - .28 - .42 * j, WALL_H - .28 - .42 * (j + 1)
        x = WALL_X0 + (.4 if j % 2 else 0)
        while x < WALL_X1:
            w = r.uniform(.7, 1.25); k = r.random(); a, b = X(x), X(min(WALL_X1, x + w))
            if b > x0 and a < x1:
                S.box(c, a, Y(ha), b - a, Y(hb) - Y(ha), q(("b3a58f", "a39581", "bdb09a", "998b7a")[int(k * 4)]), .05 * m, lw * .7)
                if k > .55:
                    line(c, ((a + .12 * m, Y(ha) + .09 * m), (a + .4 * m, Y(ha) + .09 * m)), q("d6cab4"), lw * .8, .7)
            x += w
    # weed: how high the water comes in a normal year
    n = 220; xx = np.linspace(xs, xe, n); wx = lens.x(xx, 0)
    ed = Y(1.02) + .10 * m * np.sin(wx * 2.3) + .06 * m * np.sin(wx * 7.1)
    _path(c, xx, ed, xx, np.full(n, bot)); _fill(c, q("4f7a55"), .62)
    _path(c, xx, ed - lw * .5, xx, ed + lw * .5); _fill(c, q("355a3e"), .8)
    for x in range(-30, 13, 6):                                    # tyres on chains
        a, b = X(x + 1.1), Y(1.35)
        if -60 < a < W + 60:
            line(c, ((a, Y(WALL_H - .1)), (a, b - .3 * m)), q("5a5560"), lw * 1.3); oval(c, a, b, .36 * m, .38 * m, q("37343e"), lw); oval(c, a, b, .17 * m, .19 * m, q("857a6e"), lw)
    for x in (-13.2, 5.2):                                         # iron ladders
        for s in (-.2, .2):
            line(c, ((X(x + s), Y(WALL_H + .1)), (X(x + s), bot)), q("6a4a3a"), .05 * m)
        for j in range(12):
            line(c, ((X(x - .2), Y(WALL_H - .15 - .32 * j)), (X(x + .2), Y(WALL_H - .15 - .32 * j))), q("7d5a44"), .045 * m)
    S.box(c, xs, Y(WALL_H), xe - xs + .10 * m, .28 * m, q("efe3c8"), .04 * m, lw)   # coping
    for x in range(int(WALL_X0), int(WALL_X1) + 1, 2):
        line(c, ((X(x), Y(WALL_H) + 2), (X(x), Y(WALL_H - .28))), q("b7a88c"), lw * .7)
    line(c, ((xe, Y(WALL_H - .28)), (xe, bot)), ink, lw * 1.4)


def furniture(c, lens, tod, t, lamps=1.):
    """railing and lamp posts at the edge of the wall (in front of the crowd)"""
    q = lambda col: lc(col, tod)
    m = lens.m(0); lw = max(1.2, .02 * m)
    pt = lambda x, h: lens.pt(x, WALL_H + h, -.12)
    a, b = -20., WALL_X1 - 1.9                                      # Rosie's end is open
    for h, w in ((.36, .035), (.70, .05)):
        line(c, (pt(a, h), pt(b, h)), q("2f3a44"), w * m + 2 * lw * .7); line(c, (pt(a, h), pt(b, h)), q("d9e0de"), w * m)
    x = a
    while x <= b + .01:
        line(c, (pt(x, 0), pt(x, .74)), q("2f3a44"), .06 * m + 2 * lw * .7); line(c, (pt(x, 0), pt(x, .74)), q("d9e0de"), .06 * m); x += 1.5
    for i, x in enumerate(LAMPS):
        u, v = pt(x, 0); 
        if not -300 < u < W + 300:
            continue
        line(c, ((u, v), (u, v - 3.0 * m)), q("1f2a33"), .11 * m); line(c, ((u, v), (u, v - 3.0 * m)), q("3d5560"), .06 * m)
        S.box(c, u - .13 * m, v - .35 * m, .26 * m, .35 * m, q("33474f"), .03 * m, lw)
        on = LIGHT[tod]["lamps"] * lamps
        poly(c, [(u - .15 * m, v - 3.0 * m), (u + .15 * m, v - 3.0 * m), (u + .22 * m, v - 3.42 * m), (u - .22 * m, v - 3.42 * m)], "fff0b8" if on > .3 else q("dce8ea"), lw)
        poly(c, [(u - .28 * m, v - 3.42 * m), (u, v - 3.66 * m), (u + .28 * m, v - 3.42 * m)], q("2b3a42"), lw)
        if on > .02:
            glow(c, u, v - 3.2 * m, 1.9 * m * (1 + .02 * math.sin(7 * t + i)), "ffd070", .62 * on)


# ------------------------------------------------------------------ the rock and the red pole
def _blob(lens, h, k=1., n=40, grow=0., t=0.):
    """outline of the rock top at height h in px, k = size; flat, a little angular"""
    out = []
    for i in range(n):
        a = TAU * i / n
        r = 1 + .055 * math.sin(3 * a + .6) + .035 * math.sin(7 * a + 2) + grow * math.sin(5 * a + 1.7 * t)
        ca, sa = math.cos(a), math.sin(a)
        ex = lambda v: math.copysign(abs(v) ** .72, v)
        out.append(lens.pt(ROCK_RX * k * r * ex(ca), h, ROCK_D + ROCK_RD * k * r * ex(sa)))
    return out


def rock(c, lens, sea, tod):
    """the big flat rock. Dry, its top and its side stand out of the sea; when the sea comes over it, it stays visible as a dark shape"""
    q = lambda col: lc(col, tod)
    m = lens.m(ROCK_D); lw = max(1.5, .016 * m); lev = sea.level
    top = _blob(lens, 0.)
    ink = q("2f2c3a")
    dry = min(1., max(0., (.055 - lev) / .16))                      # how much of the top is still free
    if dry < 1:                                                     # under water
        a = max(0., .62 - .62 * lev)
        poly(c, _blob(lens, min(0., lev) - .02, 1.02), hexmix(LIGHT[tod]["sea"][0], q("6d675f"), .30), 0, a, out=False)
        poly(c, _blob(lens, min(0., lev) - .02, .72), hexmix(LIGHT[tod]["sea"][1], q("8d867a"), .34), 0, a * .7, out=False)
    if dry <= 0:
        return
    c.save()
    if dry < 1:                                                     # the last island of dry stone, its edge breathes with the waves
        isl = _blob(lens, 0., .25 + .78 * dry, grow=.05 * (1 - dry) + .01, t=sea.t)
        c.new_path()
        for p in isl:
            c.line_to(*p)
        c.close_path(); c.clip()
    side = _blob(lens, min(-.02, lev - .03), 1.05)
    hull = [p for p in side if p[1] > lens.pt(0, 0, ROCK_D)[1]]
    poly(c, side, q("6f6a66"), lw)
    # side faces: facets
    for i in range(len(top)):
        a, b, a2, b2 = top[i], top[(i + 1) % 40], side[i], side[(i + 1) % 40]
        if a[1] + b[1] < 2 * lens.pt(0, 0, ROCK_D)[1]:
            continue
        poly(c, [a, b, b2, a2], q(("7d7772", "68635f", "878079", "716b67")[(i // 2 * 7) % 4]), 0, out=False)
        if i % 4 == 1:
            line(c, (a, a2), ink, lw * .7, .7)
    yw = 1.                                                          # weed on the side
    for i in range(len(top)):
        a, a2 = top[i], side[i]
        if a[1] > lens.pt(0, 0, ROCK_D)[1]:
            b, b2 = top[(i + 1) % 40], side[(i + 1) % 40]
            f = .28 + .10 * math.sin(i * 1.9)
            L = lambda p, r, f: (p[0] + (r[0] - p[0]) * f, p[1] + (r[1] - p[1]) * f)
            poly(c, [L(a, a2, f), L(b, b2, .28 + .10 * math.sin((i + 1) * 1.9)), b2, a2], q("4f7355"), 0, .75, out=False)
    poly(c, top, q("aaa39a"), lw)
    poly(c, [(x * .86 + lens.pt(-.25, 0, 0)[0] * 0 + .14 * lens.pt(-.3, 0, ROCK_D + .1)[0], y * .8 + .2 * lens.pt(0, 0, ROCK_D - .25)[1]) for x, y in top], q("bcb5aa"), 0, out=False)
    r = random.Random(3)
    for _ in range(9):                                               # cracks, limpets, puddles
        x, d = r.uniform(-2., 1.9), ROCK_D + r.uniform(-.9, .9)
        a = lens.pt(x, 0, d); b = lens.pt(x + r.uniform(.15, .45), 0, d + r.uniform(-.2, .2)); e = lens.pt(x + r.uniform(.5, .8), 0, d + r.uniform(-.2, .2))
        line(c, (a, b, e), q("857d75"), lw * .8)
    for _ in range(12):
        x, d = r.uniform(-2.2, 2.2), ROCK_D + r.uniform(-1.1, 1.1); a = lens.pt(x, 0, d)
        oval(c, *a, .035 * m, .018 * m, q("e6dfd0"), lw * .5)
    a = lens.pt(1.55, 0, ROCK_D + .35); oval(c, *a, .32 * m, .055 * m, q("8fb4c4"), lw * .6)
    if dry < 1:                                                      # wet, darker edge of the stone
        c.reset_clip() if False else None
    c.restore()
    if dry < 1:
        P_ = isl + isl[:1]
        for w, col, al in ((.05 * m, LIGHT[tod]["sea"][3], .9),):
            c.new_path()
            for p in P_:
                c.line_to(*p)
            c.set_source_rgba(*I.C(col), al * min(1, dry * 4)); c.set_line_width(w * .6); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()


def rock_foam(c, lens, sea, tod):
    """white water at the foot of the rock (it rises and falls with the waves)"""
    lev = sea.level
    k = 1 - float(smooth(-.30, -.06, np.array(lev)))
    if k < .03:
        return
    m = lens.m(ROCK_D); foam, ink = LIGHT[tod]["sea"][3], LIGHT[tod]["sea"][4]
    up = 1. if lens.v.look == "town" else -1.
    a = np.linspace(.0, math.pi, 70) * up
    grow = (1.055 + .008 * np.sin(5 * a + 1.3 * sea.t)) * (1 + .055 * np.sin(3 * a + .6) + .035 * np.sin(7 * a + 2))
    ex = lambda v: np.sign(v) * np.abs(v) ** .72
    wx, wd = ROCK_RX * grow * ex(np.cos(a)), ROCK_D + ROCK_RD * grow * ex(np.sin(a))
    P_ = [lens.pt(x, lev + .35 * sea.amp * float(sea.shape(np.array([x]), d)[0]), d) for x, d in zip(wx, wd)]
    X, Y = np.array([p[0] for p in P_]), np.array([p[1] for p in P_])
    th = m * (.035 + .05 * sea.wave) * k * (.45 + .55 * np.abs(np.sin(a * 9 + 1.6 * sea.t))) * np.sin(np.linspace(.1, math.pi - .1, 70)) ** .5
    _path(c, X, Y - th - 2, X, Y + th * .6 + 2); _fill(c, ink, .5)
    _path(c, X, Y - th, X, Y + th * .6); _fill(c, foam, .96)
    _path(c, X, Y + th + .05 * m, X, Y + th * 1.35 + .05 * m + 1); _fill(c, foam, .5)


POLE_X, POLE_H = .42, 3.3


def pole(c, lens, tod, x=POLE_X, d=ROCK_D - .05):
    """the red pole: iron, three white rings, a small lamp-less cross on top; stands in a socket of concrete"""
    q = lambda col: lc(col, tod)
    m = lens.m(d); (u, v), (_, top) = lens.pt(x, -.05, d), lens.pt(x, POLE_H, d); w = .075 * m; lw = max(1.4, .014 * m)
    poly(c, [(u - .24 * m, v + .03 * m), (u - .17 * m, v - .16 * m), (u + .17 * m, v - .16 * m), (u + .24 * m, v + .03 * m)], q("c9c0ae"), lw)
    S.box(c, u - w, top, 2 * w, v - top - .12 * m, q("d8322c"), .03 * m, lw)
    rect(c, u - w * .55, top + .05 * m, w * .4, v - top - .22 * m, q("f0685a"), .9); rect(c, u + w * .45, top + .03 * m, w * .45, v - top - .20 * m, q("9f1f22"), .8)
    for h in (2.05, 2.75):
        rect(c, u - w, lens.pt(x, h, d)[1], 2 * w, .16 * m, q("fff6ea")); line(c, ((u - w, lens.pt(x, h, d)[1]), (u + w, lens.pt(x, h, d)[1])), q("3a2430"), lw * .7)
    for s in (-1, 1):
        line(c, ((u - .22 * m, top - .04 * m - s * .18 * m), (u + .22 * m, top - .04 * m + s * .18 * m)), q("3a1a20"), .09 * m + 2 * lw); line(c, ((u - .22 * m, top - .04 * m - s * .18 * m), (u + .22 * m, top - .04 * m + s * .18 * m)), q("d8322c"), .09 * m)
    return u, w
