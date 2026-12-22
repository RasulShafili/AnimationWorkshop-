"""lib_anime nature kit (copied from island/is_nature.py 2026-12-21, then extended): anime skies, sea, sand, palms, bushes,
Anime-touch skies (deep gradients, towering painterly cumulus with 3-tone shading, light rays), turquoise sea,
golden sand, palms, jungle masses, rocks, bamboo, thatch, crates. Nothing here animates: no waves/foam/rain/smoke/fire.
All sizes in metres x s (px per metre at the object's floor depth, P(y))."""
import math
import random

import cairo

import la_core as S
from la_core import W, H, INK, CREAM, box, rect, poly, oval, line, grad, halo, label, shadow, lt, dk, hexmix, fin
I = S.I

# ------------------------------------------------------------------ sky
SKYG = dict(day=("2b78d4", "5cb4ee", "d4f1fb"), sunrise=("6a7fc9", "f2a9b8", "ffe1a6"),
            dusk=("3b3f8f", "e0759a", "ffc46e"), night=("0a1233", "1b2a62", "34477e"),
            storm=("27322e", "4a5a52", "7d8c82"), red=("4a100e", "c8361a", "ff9a3a"))
CLOUD = dict(day=("a9c2e3", "eef5fc", "ffffff"), sunrise=("c98aa6", "ffcfc4", "fff2dc"),
             dusk=("8a5a8e", "f59a86", "ffd79a"), night=("18214a", "273566", "45568f"),
             storm=("323c38", "53605a", "727f77"), red=("140c0e", "2a1e20", "ff7a3a"))


def sky_grad(c, y0, y1, tod):
    a, b, d = SKYG[tod]
    g = cairo.LinearGradient(0, y0, 0, y1)
    for t, col in ((0, a), (.55, b), (1, d)):
        g.add_color_stop_rgb(t, *I.C(col))
    c.rectangle(-50, y0, W + 100, y1 - y0)
    c.set_source(g)
    c.fill()


def cumulus(c, cx, base, w, h, tod, seed=0, a=1.):
    """Towering anime cumulus: flat base at `base`, dome of puffs, shadow / body / sunlit top."""
    sh, body, lit = CLOUD[tod]
    rng = random.Random(seed)
    puffs = []
    n = max(6, int(w / 45))
    for i in range(n):
        u = (i + .5) / n
        px = cx - w / 2 + u * w + rng.uniform(-w * .03, w * .03)
        top = base - h * (math.sin(math.pi * u) ** .8) * rng.uniform(.7, 1.05)
        r = rng.uniform(.22, .32) * min(w, h * 2.2) * (.55 + .45 * math.sin(math.pi * u))
        puffs.append((px, max(top + r, base - r * .7), r))
    for k in range(int(n * .6)):                       # inner puffs fill the dome
        u = rng.uniform(.2, .8)
        puffs.append((cx - w / 2 + u * w, base - h * rng.uniform(.25, .65), rng.uniform(.22, .34) * h))
    c.save()
    c.rectangle(cx - w, base - h * 2.5, w * 2, h * 2.5 + 2)    # flat bottom
    c.clip()
    for px, py, r in puffs:
        oval(c, px, py + r * .12, r * 1.04, r * .98, sh, 1, a, out=False)
    for px, py, r in puffs:
        oval(c, px - r * .05, py - r * .06, r * .9, r * .86, body, 1, a, out=False)
    for px, py, r in puffs:
        if tod == "red":
            continue
        oval(c, px - r * .22, py - r * .3, r * .52, r * .46, lit, 1, a * .9, out=False)
    c.restore()
    if tod == "red":                                   # lit from below by the lava glow
        halo(c, cx, base, w * .6, h * .25, "ff7a2a", .35 * a)
    else:
        oval(c, cx, base - 3, w * .52, 7, sh, 1, a * .8, out=False)


def streak(c, x, y, w, tod, a=.85):
    sh, body, lit = CLOUD[tod]
    box(c, x - w / 2, y - 7, w, 14, body, 7, 0, a)
    box(c, x - w * .4, y - 12, w * .55, 9, lit, 5, 0, a * .8)


def rays(c, sx, sy, tod, n=9, length=1700, seed=0, a=.10, spread=(.35, 2.8)):
    col = dict(day="fffbe8", sunrise="fff0c8", dusk="ffe0a0", night="c8d8ff", storm="d8e6d0", red="ffb070")[tod]
    rng = random.Random(seed)
    c.save()
    c.set_operator(cairo.OPERATOR_ADD)
    for i in range(n):
        ang = spread[0] + (spread[1] - spread[0]) * (i + rng.uniform(.1, .9)) / n
        wid = rng.uniform(.025, .07)
        p1 = (sx + math.cos(ang - wid) * length, sy + math.sin(ang - wid) * length)
        p2 = (sx + math.cos(ang + wid) * length, sy + math.sin(ang + wid) * length)
        g = cairo.RadialGradient(sx, sy, 10, sx, sy, length)
        g.add_color_stop_rgba(0, *I.C(col), a * rng.uniform(.6, 1.3))
        g.add_color_stop_rgba(1, *I.C(col), 0)
        c.move_to(sx, sy); c.line_to(*p1); c.line_to(*p2); c.close_path()
        c.set_source(g)
        c.fill()
    c.restore()


def asky(c, tod, hz, seed=1, sun=None, clouds=None, raysn=9, stars=True):
    """Full sky from y=0 to hz. sun=(x,y,r). clouds=list of (cx, base, w, h) or None for auto."""
    sky_grad(c, -20, hz + 4, tod)
    a_, b_, d_ = SKYG[tod]
    rect(c, -50, hz + 3, W + 100, 160, d_)                # below the horizon: gaps between far props show sky
    rng = random.Random(seed)
    if tod == "night" and stars:
        for _ in range(420):
            x, y = rng.uniform(0, W), rng.uniform(0, hz * .85)
            r = rng.choice((1.2, 1.5, 1.8, 2.6))
            oval(c, x, y, r, r, "ffffff", 1, rng.uniform(.4, 1.), out=False)
        for _ in range(140):                           # soft milky band
            u = rng.random()
            x, y = u * W, hz * .15 + u * hz * .3 + rng.gauss(0, 40)
            halo(c, x, y, 70, 40, "8fa2e0", .05)
    if sun:
        sx, sy, sr = sun
        if tod == "night":
            halo(c, sx, sy, sr * 4, sr * 4, "dfe8ff", .3)
            oval(c, sx, sy, sr, sr, "fff6dc", 1, out=False)
            oval(c, sx + sr * .3, sy - sr * .15, sr * .22, sr * .2, "e8dcc0", 1, .7, out=False)
        elif tod in ("day",):
            halo(c, sx, sy, sr * 7, sr * 6, "fffbe0", .55)
            oval(c, sx, sy, sr, sr, "fffef4", 1, out=False)
        elif tod in ("dusk", "sunrise"):
            halo(c, sx, sy, sr * 9, sr * 5, "ffd27a", .7)
            oval(c, sx, sy, sr, sr, "fff0b0", 1, out=False)
        elif tod == "red":
            halo(c, sx, sy, sr * 6, sr * 4, "ff5a1a", .5)
    if clouds is None:
        clouds = []
        k = 0
        x = rng.uniform(-100, 200)
        while x < W + 200:
            w = rng.uniform(380, 720)
            clouds.append((x + w / 2, hz - rng.uniform(30, 160), w, w * rng.uniform(.38, .62)))
            x += w + rng.uniform(80, 380)
            k += 1
    for i, (cx, base, w, h) in enumerate(clouds):
        cumulus(c, cx, base, w, h, tod, seed * 31 + i)
    for k in range(4):
        streak(c, rng.uniform(0, W), rng.uniform(hz * .12, hz * .45), rng.uniform(160, 380), tod, .35)
    if sun and raysn and tod in ("day", "dusk", "sunrise", "red"):
        rays(c, sun[0], sun[1], tod, raysn, seed=seed, a=.07 if tod == "day" else .11)


# ------------------------------------------------------------------ sea + sand
SEA = dict(day=("2f87c8", "2fb3c8", "5fd8d0"), sunrise=("4a86c0", "54b9c6", "8fdccf"),
           dusk=("33508f", "3f86a8", "6fb3b0"), night=("0d2043", "143461", "1d4a72"),
           storm=("2b3d3c", "3a5550", "4d6c62"), red=("3a1414", "5a2418", "7a3a20"))


def sea(c, hz, y1, tod, seed=5, sun_x=None, glint=.8, x0=-50, x1=W + 50):
    a, b, d = SEA[tod]
    g = cairo.LinearGradient(0, hz, 0, y1)
    for t, col in ((0, a), (.45, b), (1, d)):
        g.add_color_stop_rgb(t, *I.C(col))
    c.rectangle(x0, hz, x1 - x0, y1 - hz)
    c.set_source(g)
    c.fill()
    line(c, ((x0, hz + 1), (x1, hz + 1)), lt(a, .35), 2, .8)
    rng = random.Random(seed)
    gc = dict(day="e8fbff", sunrise="fff0d8", dusk="ffd9a0", night="c8d6ff", storm="a8bcb0", red="ff9050")[tod]
    for k in range(int(70 * glint)):
        y = hz + 6 + (y1 - hz) * rng.random() ** 1.6
        dep = (y - hz) / max(1, y1 - hz)
        x = rng.uniform(x0, x1)
        ln = (20 + 90 * dep) * rng.uniform(.5, 1.2)
        line(c, ((x, y), (x + ln, y)), gc, 1.5 + 2.5 * dep, .35 + .3 * dep)
    if sun_x is not None:                              # sun / moon path
        for k in range(16):
            y = hz + 5 + k * (y1 - hz) / 17
            hw = 18 + k * 9 + rng.uniform(-6, 6)
            line(c, ((sun_x - hw, y), (sun_x + hw, y)), gc, 3 + k * .25, .75 - k * .03)


def sand(c, y0, y1=H + 20, top="f6dea6", bot="ecc57e", seed=3, x0=-50, x1=W + 50, shells=True):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *I.C(top))
    g.add_color_stop_rgb(1, *I.C(bot))
    c.rectangle(x0, y0, x1 - x0, y1 - y0)
    c.set_source(g)
    c.fill()
    rng = random.Random(seed)
    for _ in range(int((x1 - x0) * (y1 - y0) / 2600)):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        oval(c, x, y, 1.6, 1.2, dk(top, .18), 1, .35, out=False)
    for _ in range(int((x1 - x0) / 60)):               # wind ripples
        x, y = rng.uniform(x0, x1), rng.uniform(y0 + 20, y1)
        dep = (y - y0) / max(1, y1 - y0)
        w = 40 + 90 * dep
        c.move_to(x, y)
        c.curve_to(x + w * .3, y - 6 * (1 + dep), x + w * .7, y - 6 * (1 + dep), x + w, y)
        c.set_source_rgba(*I.C(dk(top, .14)), .4)
        c.set_line_width(1.5 + dep * 1.5)
        c.stroke()
    if shells:
        for _ in range(int((x1 - x0) / 160)):
            x, y = rng.uniform(x0, x1), rng.uniform(y0 + 40, y1)
            dep = .4 + (y - y0) / max(1, y1 - y0)
            shell(c, x, y, 9 * dep, rng.choice(("fbe6e0", "f7c9b4", "fff6ea", "e9b89a")), rng.random() < .25)


def shell(c, x, y, r, col, star=False):
    if star:
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r * (1.3 if i % 2 == 0 else .55)
            pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr * .7))
        poly(c, pts, "f08a5a", 1.2)
        return
    c.move_to(x - r, y)
    c.curve_to(x - r, y - r * 1.2, x + r, y - r * 1.2, x + r, y)
    c.close_path()
    fin(c, col, 1.2)
    for k in (-.5, 0, .5):
        line(c, ((x, y), (x + k * r, y - r * .8)), dk(col, .2), 1, .7)


def wet_edge(c, pts_top, depth, col="d9b478"):
    """Darker wet sand band right under the water line (static; foam is per-frame FX)."""
    pts = list(pts_top) + [(x, y + depth) for x, y in reversed(pts_top)]
    poly(c, pts, col, 0, .55, out=False)


# ------------------------------------------------------------------ plants
def _frond(c, bx, by, ang, ln, s, droop, cols, lw=2.):
    """One palm frond: rachis curve from (bx,by), feather of leaflets."""
    ex = bx + math.cos(ang) * ln
    ey = by + math.sin(ang) * ln * .55 + droop * ln
    mx = bx + math.cos(ang) * ln * .5
    my = by + math.sin(ang) * ln * .5 - ln * .18
    def pt(u):
        return ((1 - u) ** 2 * bx + 2 * (1 - u) * u * mx + u * u * ex, (1 - u) ** 2 * by + 2 * (1 - u) * u * my + u * u * ey)
    up, dn = [], []
    n = 22
    for i in range(n + 1):
        u = i / n
        x, y = pt(u)
        x2, y2 = pt(min(1, u + .02))
        tx, ty = x2 - x, y2 - y
        L_ = math.hypot(tx, ty) or 1
        nx, ny = -ty / L_, tx / L_
        w = ln * .16 * math.sin(math.pi * min(1, u * 1.15)) ** .6
        jag = 1. if i % 2 == 0 else .55
        up.append((x + nx * w * jag + tx / L_ * w * .5, y + ny * w * jag + ty / L_ * w * .5))
        dn.append((x - nx * w * jag + tx / L_ * w * .5, y - ny * w * jag + ty / L_ * w * .5))
    poly(c, up + list(reversed(dn)), cols[0], lw)
    mid = [pt(i / n) for i in range(n + 1)]
    poly(c, up + list(reversed(mid)), cols[1], 0, .9, out=False)
    line(c, mid, dk(cols[0], .25), max(1., lw * .9))


def palm(c, x, g, hm, s, lean=.25, seed=0, nuts=True, cols=("3f9a45", "6cc457"), trunk="a07a52", shade=True, lw=2.5):
    """Coconut palm: base at (x, g), height hm metres, s px/m, lean = top x offset / height."""
    rng = random.Random(seed)
    h = hm * s
    tx, ty = x + lean * h, g - h
    cx_, cy_ = x + lean * h * .1, g - h * .55
    if shade:
        shadow(c, x + h * .05, g, max(30, .9 * s), .22)
    n = 26
    pts = [((1 - u) ** 2 * x + 2 * (1 - u) * u * cx_ + u * u * tx, (1 - u) ** 2 * g + 2 * (1 - u) * u * cy_ + u * u * ty)
           for u in (i / n for i in range(n + 1))]
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        w0 = (.2 - .08 * i / n) * s
        w1 = (.2 - .08 * (i + 1) / n) * s
        poly(c, [(x0 - w0, y0 + 1), (x0 + w0, y0 + 1), (x1 + w1, y1 - 1), (x1 - w1, y1 - 1)],
             trunk if i % 2 else lt(trunk, .08), max(1, lw * .7))
        line(c, ((x1 - w1, y1), (x1 + w1, y1)), dk(trunk, .3), max(1, lw * .6), .8)
    ln = min(3.6 * s, h * .55)
    angs = [-math.pi * .95, -math.pi * .78, -math.pi * .6, -math.pi * .4, -math.pi * .22, -math.pi * .05,
            math.pi * .12 + math.pi, math.pi * .12]
    rng.shuffle(angs)
    dark = (dk(cols[0], .25), dk(cols[1], .2))
    for i, a in enumerate(angs):
        a += rng.uniform(-.12, .12)
        back = i < 3
        _frond(c, tx, ty, a, ln * rng.uniform(.8, 1.05), s, rng.uniform(.2, .45), dark if back else cols, lw)
    if nuts:
        for dx, dy in ((-.18, .12), (.12, .16), (0, .24), (.22, .05)):
            oval(c, tx + dx * s, ty + dy * s, .14 * s, .15 * s, rng.choice(("7a8a3a", "8a6a3a", "6e7d34")), max(1, lw * .6))
    oval(c, tx, ty, .16 * s, .12 * s, dk(cols[0], .1), max(1, lw * .6))
    return tx, ty


def leaf(c, x, y, ln, ang, col, lw=2., slits=False):
    """Broad tropical leaf (banana / monstera) from stem point x,y."""
    ex, ey = x + math.cos(ang) * ln, y + math.sin(ang) * ln
    nx, ny = -math.sin(ang), math.cos(ang)
    w = ln * .32
    c.move_to(x, y)
    c.curve_to(x + math.cos(ang) * ln * .3 + nx * w, y + math.sin(ang) * ln * .3 + ny * w,
               x + math.cos(ang) * ln * .8 + nx * w * .8, y + math.sin(ang) * ln * .8 + ny * w * .8, ex, ey)
    c.curve_to(x + math.cos(ang) * ln * .8 - nx * w * .8, y + math.sin(ang) * ln * .8 - ny * w * .8,
               x + math.cos(ang) * ln * .3 - nx * w, y + math.sin(ang) * ln * .3 - ny * w, x, y)
    fin(c, col, lw)
    c.move_to(x, y)
    c.curve_to(x + math.cos(ang) * ln * .3 + nx * w * .9, y + math.sin(ang) * ln * .3 + ny * w * .9,
               x + math.cos(ang) * ln * .8 + nx * w * .7, y + math.sin(ang) * ln * .8 + ny * w * .7, ex, ey)
    c.line_to(x, y)
    c.set_source_rgba(*I.C(lt(col, .15)), .8)
    c.fill()
    line(c, ((x, y), (ex, ey)), dk(col, .25), max(1, lw * .7))
    if slits:
        for u in (.3, .48, .66):
            px, py = x + math.cos(ang) * ln * u, y + math.sin(ang) * ln * u
            for sg in (-1, 1):
                line(c, ((px + sg * nx * w * .25, py + sg * ny * w * .25), (px + sg * nx * w * .8 + math.cos(ang) * 8,
                                                                            py + sg * ny * w * .8 + math.sin(ang) * 8)),
                     dk(col, .3), max(1, lw * .6), .8)


def bush(c, x, g, wm, s, seed=0, cols=("3f9a45", "57b34d", "2f7f3e"), flowers=None, lw=2.):
    """Tropical bush of broad leaves, base on g, width wm metres."""
    rng = random.Random(seed)
    w = wm * s
    shadow(c, x, g, w * .55, .2)
    n = max(7, int(wm * 7))
    for i in range(n):
        a = -math.pi + math.pi * (i + rng.uniform(.1, .9)) / n
        leaf(c, x + rng.uniform(-w * .15, w * .15), g - .05 * s, w * rng.uniform(.42, .62), a, rng.choice(cols[2:] + cols[:1]), lw)
    for i in range(int(n * .7)):
        a = -math.pi * rng.uniform(.18, .82)
        leaf(c, x + rng.uniform(-w * .2, w * .2), g - .08 * s, w * rng.uniform(.3, .48), a, rng.choice(cols[:2]), lw,
             slits=rng.random() < .3)
    if flowers:
        for i in range(int(wm * 4)):
            fx, fy = x + rng.uniform(-w * .4, w * .4), g - rng.uniform(.15, .5) * w * .8
            hibiscus(c, fx, fy, .1 * s, rng.choice(flowers))


def hibiscus(c, x, y, r, col="ef4a5a"):
    for i in range(5):
        a = i * math.tau / 5 - math.pi / 2
        oval(c, x + math.cos(a) * r * .55, y + math.sin(a) * r * .55, r * .55, r * .5, col, 1.2)
    oval(c, x, y, r * .2, r * .2, "ffd34a", 1)


def fern(c, x, g, s, seed=0, col="4aa64a"):
    rng = random.Random(seed)
    for i in range(7):
        a = -math.pi * (.12 + .76 * i / 6) + rng.uniform(-.1, .1)
        _frond(c, x, g, a, s * rng.uniform(.7, 1.0), s, .25, (col, lt(col, .2)), 1.5)


def grass_tufts(c, x0, x1, y0, y1, n, seed=0, col="5aa84a", hpx=(14, 30)):
    rng = random.Random(seed)
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        dep = .5 + (y - y0) / max(1, (y1 - y0))
        for k in (-1, 0, 1):
            hh = rng.uniform(*hpx) * dep
            line(c, ((x + k * 4 * dep, y), (x + k * 10 * dep, y - hh)), rng.choice((col, lt(col, .15), dk(col, .15))),
                 2 * dep)


def canopy(c, x0, x1, base, top, seed=0, cols=("2f7a3e", "3f9446", "4fae4a"), trunks=True, lw=1.8, palms=0, s=40, rim=None):
    """Background jungle mass between base and top: rows of rounded crowns + a few palm heads, dark at the back."""
    rng = random.Random(seed)
    for row, col in enumerate(cols):
        y = top + (base - top) * (.15 + row * .28)
        x = x0 - 40
        while x < x1 + 40:
            r = rng.uniform(.55, 1.0) * (base - top) * .3
            if trunks and row == len(cols) - 1 and rng.random() < .5:
                line(c, ((x, y), (x + rng.uniform(-6, 6), base)), "6b5038", max(2, r * .09))
            for k in range(3):
                oval(c, x + rng.uniform(-r * .6, r * .6), y + rng.uniform(-r * .4, r * .2), r * rng.uniform(.6, .9),
                     r * rng.uniform(.5, .75), col, lw)
            if not rim:
                oval(c, x - r * .2, y - r * .35, r * .35, r * .22, lt(col, .12), 1, .35, out=False)
            elif row == 0:
                c.new_path(); c.arc(x, y, r * .8, math.pi * 1.15, math.pi * 1.85)
                c.set_source_rgba(*I.C(rim), .7); c.set_line_width(4); c.stroke()
            x += r * rng.uniform(1.0, 1.5)
    rect(c, x0 - 40, top + (base - top) * .7, x1 - x0 + 80, (base - top) * .3 + 2, cols[-1])
    for k in range(palms):
        px = rng.uniform(x0, x1)
        palm(c, px, base, rng.uniform(7, 11), s, rng.uniform(-.25, .25), seed * 13 + k, nuts=False,
             cols=(dk(cols[1], .05), cols[2]), trunk="8a6e50", shade=False, lw=1.3)


def vine(c, x, y0, y1, seed=0, col="3f8a3c"):
    rng = random.Random(seed)
    pts = [(x + math.sin(k * .8 + seed) * 10, y0 + (y1 - y0) * k / 12) for k in range(13)]
    line(c, pts, dk(col, .15), 3)
    for px, py in pts[1::2]:
        leaf(c, px, py, rng.uniform(18, 30), rng.choice((.6, 2.5)), col, 1.2)


# ------------------------------------------------------------------ rocks, wood, bamboo, thatch
def rock(c, x, g, w, h, col="9a9590", seed=0, lw=2.5, moss=False):
    rng = random.Random(seed)
    n = 9
    pts = []
    for i in range(n + 1):
        a = math.pi + math.pi * i / n
        rr = rng.uniform(.85, 1.08)
        pts.append((x + math.cos(a) * w / 2 * rr, g + math.sin(a) * h * rr))
    pts[0] = (x - w / 2, g)
    pts[-1] = (x + w / 2, g)
    shadow(c, x, g, w * .55, .2)
    poly(c, pts, col, lw)
    poly(c, pts[:5] + [(x, g - h * .25), (x - w * .3, g - h * .1)], lt(col, .18), 0, .8, out=False)
    if moss:
        oval(c, x - w * .1, g - h * .85, w * .25, h * .14, "6fae4a", 1, .9, out=False)


def plank(c, x0, y0, x1, y1, wd, col="b98a5a", lw=2.):
    ang = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(ang) * wd / 2, math.cos(ang) * wd / 2
    poly(c, [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], col, lw)
    line(c, ((x0 + nx * .2, y0 + ny * .2), (x1 + nx * .2, y1 + ny * .2)), dk(col, .15), 1, .6)


def log(c, x0, y0, x1, y1, r, col="9a7048", lw=2.):
    plank(c, x0, y0, x1, y1, r * 2, col, lw)
    oval(c, x1, y1, r * .55, r, lt(col, .25), lw)
    oval(c, x1, y1, r * .25, r * .45, dk(col, .1), 1, .8, out=False)


def bamboo(c, x0, y0, x1, y1, wd, col="d4bd6e", lw=1.8, nodes=None):
    plank(c, x0, y0, x1, y1, wd, col, lw)
    L_ = math.hypot(x1 - x0, y1 - y0)
    n = nodes or max(1, int(L_ / (wd * 5)))
    for k in range(1, n + 1):
        u = k / (n + 1)
        px, py = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        ang = math.atan2(y1 - y0, x1 - x0)
        nx, ny = -math.sin(ang) * wd / 2, math.cos(ang) * wd / 2
        line(c, ((px + nx, py + ny), (px - nx, py - ny)), dk(col, .3), max(1, lw), .9)
    line(c, ((x0 - math.sin(math.atan2(y1 - y0, x1 - x0)) * wd * .2, y0),
             (x1 - math.sin(math.atan2(y1 - y0, x1 - x0)) * wd * .2, y1)), lt(col, .3), max(1, wd * .18), .6)


def thatch(c, pts, col="d8b36a", seed=0, lw=2.):
    """Thatched roof polygon with straw strands + ragged bottom edge."""
    rng = random.Random(seed)
    poly(c, pts, col, lw)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    c.save()
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.clip()
    for _ in range(int((max(xs) - min(xs)) / 4)):
        x = rng.uniform(min(xs), max(xs))
        y = rng.uniform(min(ys), max(ys))
        line(c, ((x, y), (x + rng.uniform(-4, 4), y + rng.uniform(16, 40))), rng.choice((dk(col, .15), lt(col, .2))), 1.5, .8)
    c.restore()


def crate(c, x, g, wm, hm, s, col="c99a5e", lw=2.5, txt=None):
    w, h = wm * s, hm * s
    shadow(c, x, g, w * .6, .25)
    box(c, x - w / 2, g - h, w, h, col, 3, lw)
    for k in range(1, 3):
        line(c, ((x - w / 2 + 3, g - h * k / 3), (x + w / 2 - 3, g - h * k / 3)), dk(col, .25), max(1, lw * .7))
    line(c, ((x - w / 2 + 4, g - 4), (x + w / 2 - 4, g - h + 4)), dk(col, .2), max(1, lw * .8))
    box(c, x - w / 2, g - h, w, h * .08, lt(col, .15), 2, max(1, lw * .7))
    if txt:
        label(c, txt, x, g - h * .42, h * .18, dk(col, .5))


def barrel(c, x, g, s, col="5b7fa8"):
    w, h = .58 * s, .85 * s
    shadow(c, x, g, w * .6, .22)
    box(c, x - w / 2, g - h, w, h, col, w * .18, 2.5)
    for v in (.18, .82):
        line(c, ((x - w / 2 + 2, g - h * v), (x + w / 2 - 2, g - h * v)), dk(col, .35), 3)
    oval(c, x, g - h, w / 2, w * .12, lt(col, .15), 2)


def life_ring(c, x, y, r, lw=2.):
    oval(c, x, y, r, r, "f06a3a", lw)
    oval(c, x, y, r * .52, r * .52, "000000", 0, 0, out=False)
    for k in range(4):
        a0 = k * math.pi / 2 + math.pi / 4 - .28
        c.new_path()
        c.arc(x, y, r * .76, a0, a0 + .56)
        c.set_line_width(r * .44)
        c.set_source_rgb(*I.C("fff6ea"))
        c.stroke()
    c.new_path()
    c.arc(x, y, r * .52, 0, math.tau)
    c.set_source_rgb(*I.C(dk("f06a3a", .4)))
    c.set_line_width(lw)
    c.stroke()


def string_bulbs(c, x0, y0, x1, y1, sag, n, lit=False, wire="4a4040", glass="fff2c0", L=None, layer="mid"):
    """Hanging light bulbs (cable from the windmill). lit=True -> warm glow (+ L.light for graded sets)."""
    pts = [(x0 + (x1 - x0) * k / 40, y0 + (y1 - y0) * k / 40 + sag * math.sin(math.pi * k / 40)) for k in range(41)]
    line(c, pts, wire, 2)
    for i in range(n):
        u = (i + .5) / n
        px = x0 + (x1 - x0) * u
        py = y0 + (y1 - y0) * u + sag * math.sin(math.pi * u)
        line(c, ((px, py), (px, py + 10)), wire, 2)
        if lit:
            halo(c, px, py + 18, 30, 30, "ffd36b", .5)
            if L is not None:
                L.light(layer, px, py + 18, 95, "ffd36b", .7)
        oval(c, px, py + 18, 7, 9, "fff3b0" if lit else glass, 1.4)
        box(c, px - 4, py + 8, 8, 5, "8a8a8a", 1, 1)


def ground_band(c, y0, y1, top, bot):
    grad(c, -50, y0, W + 100, y1 - y0, top, bot)


def volcano(c, cx, base, w, h, tod="day", seed=0, lw=2.5, deck=False, ppm=20):
    """Cone volcano: green lower slopes, bare rock top, crater at (cx, base-h). Lava/smoke are per-frame FX."""
    rng = random.Random(seed)
    top_w = w * .12
    L_ = [(cx - w / 2, base)]
    for i in range(1, 9):
        u = i / 9
        L_.append((cx - w / 2 + (w / 2 - top_w) * u ** .9 + rng.uniform(-8, 8), base - h * (u ** 1.5)))
    R_ = []
    for i in range(8, 0, -1):
        u = i / 9
        R_.append((cx + w / 2 - (w / 2 - top_w) * u ** .9 + rng.uniform(-8, 8), base - h * (u ** 1.5)))
    pts = L_ + [(cx - top_w, base - h), (cx - top_w * .4, base - h + 14), (cx + top_w * .4, base - h + 12),
                (cx + top_w, base - h)] + R_ + [(cx + w / 2, base)]
    rockc = dict(day="8d7f78", sunrise="8d7f78", dusk="6f5a68", night="38364a", storm="5a5c58", red="4a2a26")[tod]
    poly(c, pts, rockc, lw)
    c.save()
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.clip()
    poly(c, [(cx, base - h), (cx + w / 2 + 20, base + 5), (cx + w * .08, base + 5)], dk(rockc, .18), 0, .55, out=False)
    for k in range(9):                                  # ravines
        x0 = cx + rng.uniform(-top_w, top_w)
        line(c, ((x0, base - h + 10), (x0 + (x0 - cx) * 6 + rng.uniform(-60, 60), base - h * rng.uniform(.25, .55))),
             dk(rockc, .25), 2, .7)
    green = dict(day="4f9e48", sunrise="5a9a52", dusk="4a7a56", night="1e3a3a", storm="3c5a46", red="3a2a1c")[tod]
    gpts = [(cx - w / 2 - 10, base + 4)]
    for i in range(25):
        u = i / 24
        x = cx - w / 2 + w * u
        gpts.append((x, base - h * (.33 + .12 * math.sin(u * 9 + seed)) * (1 - abs(u - .5) * 1.2) - 10))
    gpts.append((cx + w / 2 + 10, base + 4))
    poly(c, gpts, green, lw * .8)
    for i in range(int(w / 26)):
        x = cx - w / 2 + rng.uniform(0, w)
        yb = base - rng.uniform(0, h * .22)
        oval(c, x, yb, rng.uniform(10, 22), rng.uniform(8, 15), lt(green, rng.uniform(.0, .15)), 1, out=False)
    c.restore()
    if tod == "red":
        for i in range(len(pts) - 1):                      # orange rim light along the cone edge
            if pts[i][1] < base - h * .2 and pts[i + 1][1] < base - h * .2:
                line(c, (pts[i], pts[i + 1]), "ff8a3a", 4, .8)
        halo(c, cx, base - h, top_w * 2.2, top_w * 1.3, "ff6a1a", .8)
        line(c, ((cx - top_w * .9, base - h + 4), (cx + top_w * .9, base - h + 4)), "ffb040", 5)
    if deck:                                            # viewing deck on the slope: bamboo platform + rail
        dx, dy = cx - w * .16, base - h * .5
        for k in (-1, 1):
            bamboo(c, dx + k * 3.2 * ppm, dy + 1.6 * ppm, dx + k * 3.2 * ppm, dy, .18 * ppm, "c9b070", 1.2)
        box(c, dx - 3.6 * ppm, dy - .25 * ppm, 7.2 * ppm, .25 * ppm, "b98a5a", 1, 1.2)
        for k in range(9):
            bamboo(c, dx - 3.5 * ppm + k * .87 * ppm, dy - .25 * ppm, dx - 3.5 * ppm + k * .87 * ppm, dy - 1.2 * ppm,
                   .08 * ppm, "d4bd6e", 1)
        bamboo(c, dx - 3.6 * ppm, dy - 1.2 * ppm, dx + 3.6 * ppm, dy - 1.2 * ppm, .1 * ppm, "d4bd6e", 1)
    return (cx, base - h)


def bird_v(c, x, y, s, col="2b2b3a"):
    line(c, ((x - s, y - s * .3), (x - s * .4, y - s * .45), (x, y)), col, max(1.5, s * .18))
    line(c, ((x, y), (x + s * .4, y - s * .45), (x + s, y - s * .3)), col, max(1.5, s * .18))
