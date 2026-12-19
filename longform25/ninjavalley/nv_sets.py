"""ninjavalley — the spring training valley (hero sets of the film), sets_kit style.

    import nv_sets as V
    img = V.bake("valley_wide", "day")          # cached PIL RGB 2400x1350 (treat as read-only)
    lay = V.bake_layers("valley_wide", "night") # dict far (opaque RGB) / mid / near (RGBA) for parallax
    m = V.MARKS["waterfall"]                    # floor_y, stand{key:(x,y)}, hs{key:px}, steps, lake_y, ...

Stand marks are shoe contact points in world pixels; hs = suggested character height (px) at that mark.
Every set is procedural (seeded) so bakes are identical run to run. Night = generic grade + light pass
(lanterns, windows, gate, moon, glowing petals). `python3 nv_sets.py` writes assets/set_<name>.png + sheet.
"""
from functools import lru_cache
import math
import os
import random

import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 2400, 1350
TAU = math.tau
INK = "34334a"
TIMES = ("day", "night")
HERE = os.path.dirname(os.path.abspath(__file__))

PINK = dict(line="c46a8e", shade="ea8db0", mid="f7abc6", light="ffcfde", hi="fff2f6", eye="f2b84f")
PINK_FAR = dict(line="d595b0", shade="efb0c8", mid="f8c4d6", light="ffdbe6", hi="fff4f7", eye="f2c56f")
GRASS = ("6fae6b", "8cc47a", "5c9a63", "a3d28a")
ROCK = "b7adbb"
TRUNK = "7a5157"


# ----------------------------------------------------------------- colour + paint primitives
def rgb(h):
    if not isinstance(h, str):
        return tuple(h)
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))


def mix(a, b, t):
    a, b = rgb(a), rgb(b)
    return tuple(a[i]*(1-t)+b[i]*t for i in range(3))


def dark(col, t=.44):
    return mix(col, INK, t)


def lite(col, t=.4):
    return mix(col, "ffffff", t)


def src(c, col, a=1.):
    c.set_source_rgba(*rgb(col), a)


def fill(c, col, a=1.):
    src(c, col, a)
    c.fill()


def fill_out(c, col, lw=2.5, line=None, a=1.):
    src(c, col, a)
    c.fill_preserve()
    src(c, line or dark(col), a)
    c.set_line_width(lw)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke()


def stroke(c, pts, col, w=3, a=1., smooth_=False):
    c.new_path()
    if smooth_:
        smooth(c, pts, closed=False)
    else:
        c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    src(c, col, a)
    c.set_line_width(w)
    c.stroke()


def poly(c, pts):
    c.new_path()
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()


def smooth(c, pts, closed=True, t=1.):
    """Catmull-Rom through pts (adds to the current path)."""
    n = len(pts)
    if not c.has_current_point() or closed:
        c.move_to(*pts[0])
    else:
        c.line_to(*pts[0])
    rng = range(n if closed else n-1)
    for i in rng:
        p0 = pts[(i-1) % n] if (closed or i > 0) else pts[0]
        p1, p2 = pts[i], pts[(i+1) % n]
        p3 = pts[(i+2) % n] if (closed or i+2 < n) else p2
        c.curve_to(p1[0]+(p2[0]-p0[0])*t/6, p1[1]+(p2[1]-p0[1])*t/6,
                   p2[0]-(p3[0]-p1[0])*t/6, p2[1]-(p3[1]-p1[1])*t/6, *p2)
    if closed:
        c.close_path()


def circle(c, x, y, r, col, a=1.):
    c.new_path()
    c.arc(x, y, max(r, .3), 0, TAU)
    fill(c, col, a)


def ellipse_path(c, x, y, rx, ry, rot=0.):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(max(rx, .01), max(ry, .01))
    c.new_path()
    c.arc(0, 0, 1, 0, TAU)
    c.restore()


def oval(c, x, y, rx, ry, col, a=1., out=None, lw=2.5, rot=0.):
    ellipse_path(c, x, y, rx, ry, rot)
    if out:
        fill_out(c, col, lw, out if isinstance(out, str) else None, a)
    else:
        fill(c, col, a)


def halo(c, x, y, rx, ry, col, a):
    c.save()
    c.translate(x, y)
    c.scale(max(rx, .1), max(ry, .1))
    p = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    p.add_color_stop_rgba(0, *rgb(col), a)
    p.add_color_stop_rgba(.5, *rgb(col), a*.45)
    p.add_color_stop_rgba(1, *rgb(col), 0)
    c.new_path()
    c.arc(0, 0, 1, 0, TAU)
    c.set_source(p)
    c.fill()
    c.restore()


def vgrad(y0, y1, stops):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for t, col, *a in stops:
        g.add_color_stop_rgba(t, *rgb(col), a[0] if a else 1.)
    return g


def hgrad(x0, x1, stops):
    g = cairo.LinearGradient(x0, 0, x1, 0)
    for t, col, *a in stops:
        g.add_color_stop_rgba(t, *rgb(col), a[0] if a else 1.)
    return g


def band(c, y, h, col, a):
    """Edge-less horizontal mist band (vertical alpha ramp, no visible box edges)."""
    c.rectangle(-10, y-h/2, W+20, h)
    c.set_source(vgrad(y-h/2, y+h/2, [(0, col, 0), (.5, col, a), (1, col, 0)]))
    c.fill()


def scatter_in(c, path_fn, rng, n, bbox):
    c.new_path()
    path_fn(c)
    out, tries = [], 0
    x0, y0, x1, y1 = bbox
    while len(out) < n and tries < n*40:
        tries += 1
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if c.in_fill(x, y):
            out.append((x, y))
    c.new_path()
    return out


# ----------------------------------------------------------------- nature props
def mountains(c, peaks, base, top, bot, seed, rough=6., side=1, facet=.26, snow=None, lit=None,
              step=6, outline=.35, rocks=True):
    """Layer of mountains. peaks = [(x, peak_y, half_width)]. side=+1: shadow on the right."""
    rng = random.Random(seed)
    ph = [rng.uniform(0, TAU) for _ in range(4)]
    allp = list(peaks)
    for px, py, pw in peaks:
        for sgn in (-1, 1):
            if rng.random() < .8:
                allp.append((px+sgn*pw*rng.uniform(.3, .55), base-(base-py)*rng.uniform(.5, .78), pw*rng.uniform(.35, .55)))
    pts = []
    for x in range(-30, W+31, step):
        h = 0.
        for px, py, pw in allp:
            d = abs(x-px)/pw
            if d < 1:
                dd = d if d > .06 else .06-(.06-d)*.4
                h = max(h, (base-py)*(1-dd)**1.15)
        n = rough*(math.sin(x*.013+ph[0])+.7*math.sin(x*.037+ph[1])+.45*math.sin(x*.083+ph[2])+.25*math.sin(x*.19+ph[3]))*min(1, h/90)
        pts.append((x, base-h-n))
    ytop = min(p[1] for p in pts)

    def ry(x):
        i = int(min(max((x+30)/step, 0), len(pts)-1))
        return pts[i][1]

    c.new_path()
    c.move_to(-30, H+10)
    for p in pts:
        c.line_to(*p)
    c.line_to(W+30, H+10)
    c.close_path()
    c.set_source(vgrad(ytop, base, [(0, top), (1, bot)]))
    c.fill()
    for (px, py, pw) in peaks:
        ph_ = base-py
        if snow and ph_ > snow:
            ys = py + ph_*.2
            seg = [p for p in pts if abs(p[0]-px) < pw*.6 and p[1] < ys]
            if len(seg) > 2:
                c.new_path()
                c.move_to(*seg[0])
                for p in seg[1:]:
                    c.line_to(*p)
                xs = np.linspace(seg[-1][0], seg[0][0], 9)
                for i, x in enumerate(xs[1:-1]):
                    c.line_to(x, ys + (18 if i % 2 else -6) + rng.uniform(-6, 8))
                c.close_path()
                fill(c, "fbf5f8", .95)
        if facet:
            sh = sorted((p for p in pts if 0 <= (p[0]-px)*side <= pw*.85), key=lambda p: abs(p[0]-px))
            if len(sh) > 2:
                c.new_path()
                c.move_to(px, ry(px))
                for p in sh:
                    c.line_to(*p)
                c.line_to(px+side*pw*.3, base+5)
                k = 7
                for i in range(1, k):
                    t = i/k
                    c.line_to(px+side*pw*.3*(1-t)+rng.uniform(-pw*.05, pw*.05), base+5-(base+5-ry(px))*t)
                c.close_path()
                fill(c, mix(top, "4b4a86", .45), facet)
            if rocks and ph_ > 120:
                for _ in range(int(ph_/70)):
                    t = rng.uniform(.15, .75)
                    x0 = px + side*rng.uniform(.05, .5)*pw*t*2
                    y0 = ry(px) + ph_*t
                    stroke(c, [(x0, y0), (x0+side*rng.uniform(10, 26), y0+rng.uniform(14, 30))],
                           mix(top, "4b4a86", .5), 2.2, .35)
        if lit:
            seg = [p for p in pts if 0 <= (px-p[0])*side <= pw*.6]
            if len(seg) > 2:
                stroke(c, seg, lit, 3, .55)
    if outline:
        stroke(c, pts, dark(top, .3), 2, outline)
    return pts, ry


def tree_band(c, yfun, x0, x1, rng, size, cols, rows=2, dens=.9, base=None):
    """Continuous forest edge: dark mass + overlapping round crowns (varied), pink accents."""
    for row in range(rows):
        crowns = []
        x = x0
        while x < x1:
            r = size*rng.uniform(.4, 1.7)*(1-.15*row)
            y = yfun(x) + row*size*.6 + rng.uniform(-size*.35, size*.25)
            crowns.append((x, y, r, rng.choice(cols)))
            x += r*dens*rng.uniform(.5, 1.1)
        c.new_path()
        c.move_to(x0, yfun(x0)+size*3)
        for (cx, cy, r, _) in crowns:
            c.line_to(cx, cy)
        c.line_to(x1, yfun(x1)+size*3)
        c.close_path()
        fill(c, dark(cols[-1], .3))
        for (cx, cy, r, col) in crowns:
            circle(c, cx+r*.1, cy+r*.12, r, dark(col, .22))
        for (cx, cy, r, col) in crowns:
            circle(c, cx, cy, r*.9, col)
            circle(c, cx-r*.3, cy-r*.32, r*.36, lite(col, .3), .8)


def sky(L, top, mid, hor, y_hor, sun=None, clouds=(), tod="day", moon=(1880, 260)):
    c = L.ctx["sky"]
    if tod == "night":
        c.rectangle(0, 0, W, H)
        c.set_source(vgrad(0, y_hor, [(0, "0d1433"), (.6, "26326a"), (1, "5d5486")]))
        c.fill()
        rng = random.Random(77)
        for _ in range(420):
            x, y = rng.uniform(0, W), rng.uniform(0, y_hor*.85)
            r = rng.choice((1., 1.3, 1.6, 2.2, 3.))
            circle(c, x, y, r, "fff6e6", rng.uniform(.35, .95))
            if r > 2.5:
                halo(c, x, y, 9, 9, "fff0d0", .35)
        mx, my = moon
        halo(c, mx, my, 330, 330, "b9c5ff", .35)
        halo(c, mx, my, 120, 120, "fff1d6", .5)
        circle(c, mx, my, 58, "fff4de")
        for dx, dy, r in ((-18, -10, 11), (14, 16, 8), (20, -20, 6)):
            circle(c, mx+dx, my+dy, r, "eadfca", .8)
        return
    c.rectangle(0, 0, W, H)
    c.set_source(vgrad(0, y_hor, [(0, top), (.55, mid), (1, hor)]))
    c.fill()
    if sun:
        sx, sy, sr = sun
        halo(c, sx, sy, sr*9, sr*7, "ffe7b0", .55)
        halo(c, sx, sy, sr*3.2, sr*3.2, "fff3d0", .75)
        circle(c, sx, sy, sr, "fffaea")
    for (x, y, w, s) in clouds:
        cloud(c, x, y, w, random.Random(int(x+y)))


def cloud(c, x, y, w, rng, col="fff7f4", shade="f0d9e2", lit=None, flat=True):
    """Cartoon cloud: overlapping bumps on a rounded body (flat=False: no cut bottom, for mist seas)."""
    bumps = []
    n = max(4, int(w/45))
    for i in range(n):
        t = i/(n-1)
        r = w*rng.uniform(.13, .2)*(1-abs(t-.5)*1.1)+w*.05
        bumps.append((x-w*.42+w*.84*t, y-r*rng.uniform(.25, .6), r))
    c.save()
    if flat:
        c.rectangle(x-w, y-w, w*2, w+2)
        c.clip()
    for bx, by, r in bumps:
        circle(c, bx+r*.1, by+r*.14, r, shade)
    ellipse_path(c, x+w*.02, y+2, w*.5, w*.09)
    fill(c, shade)
    for bx, by, r in bumps:
        circle(c, bx, by, r*.92, col)
    ellipse_path(c, x, y-2, w*.47, w*.07)
    fill(c, col)
    if lit:
        for bx, by, r in bumps:
            circle(c, bx+r*.25, by-r*.32, r*.45, lit, .8)
    c.restore()


def god_rays(c, sx, sy, angles, spread, length, col="fff2cc", a=.16):
    for ang in angles:
        a0, a1 = math.radians(ang-spread/2), math.radians(ang+spread/2)
        poly(c, [(sx, sy), (sx+math.cos(a0)*length, sy+math.sin(a0)*length),
                 (sx+math.cos(a1)*length, sy+math.sin(a1)*length)])
        g = cairo.RadialGradient(sx, sy, 0, sx, sy, length)
        g.add_color_stop_rgba(0, *rgb(col), a)
        g.add_color_stop_rgba(.55, *rgb(col), a*.5)
        g.add_color_stop_rgba(1, *rgb(col), 0)
        c.set_source(g)
        c.fill()


def mist(c, y, h, rng, col="fdf1f1", a=.7, puffs=14, x0=-100, x1=W+100):
    band(c, y, h, col, a*.8)
    for _ in range(puffs):
        halo(c, rng.uniform(x0, x1), y+rng.uniform(-h*.2, h*.2), rng.uniform(200, 420), h*rng.uniform(.3, .5), col, a*.6)


def petal(c, x, y, s, ang, col, a=1.):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.new_path()
    c.move_to(-s, 0)
    c.curve_to(-s*.5, -s*.78, s*.6, -s*.72, s, -s*.16)
    c.line_to(s*.72, 0)
    c.line_to(s, s*.16)
    c.curve_to(s*.6, s*.72, -s*.5, s*.78, -s, 0)
    c.close_path()
    fill(c, col, a)
    c.restore()


def petals(c, rng, n, box, size=(4, 9), cols=None, flat=False, a=1.):
    cols = cols or (PINK["mid"], PINK["light"], PINK["shade"], PINK["hi"])
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        s = rng.uniform(*size)
        if flat:
            c.save()
            c.translate(x, y)
            c.scale(1, .45)
            petal(c, 0, 0, s, rng.uniform(0, TAU), rng.choice(cols), a)
            c.restore()
        else:
            petal(c, x, y, s, rng.uniform(0, TAU), rng.choice(cols), a)


def petal_stream(c, rng, pts, n, width, size=(4, 10)):
    """Petals blowing along a polyline (gust)."""
    cols = (PINK["mid"], PINK["light"], PINK["shade"], PINK["hi"])
    seg = len(pts)-1
    for _ in range(n):
        t = rng.random()**.8
        i = min(int(t*seg), seg-1)
        u = t*seg-i
        x = pts[i][0]*(1-u)+pts[i+1][0]*u
        y = pts[i][1]*(1-u)+pts[i+1][1]*u
        sp = width*(.35+t)
        petal(c, x+rng.gauss(0, sp*.35), y+rng.gauss(0, sp*.25), rng.uniform(*size)*(1-.35*t),
              rng.uniform(-.6, .6)+math.atan2(pts[i+1][1]-pts[i][1], pts[i+1][0]-pts[i][0]), rng.choice(cols))


def tuft(c, x, y, s, rng, cols=GRASS):
    n = rng.randint(4, 7)
    for i in range(n):
        a = -math.pi/2 + (i-(n-1)/2)*.3 + rng.uniform(-.15, .15)
        ln = s*rng.uniform(14, 28)
        tx, ty = x+math.cos(a)*ln, y+math.sin(a)*ln
        bw = s*rng.uniform(2.2, 3.6)
        c.new_path()
        c.move_to(x-bw, y)
        c.curve_to(x-bw*.4, y-ln*.45, tx-math.cos(a)*ln*.2, ty+ln*.1, tx, ty)
        c.curve_to(tx-math.cos(a)*ln*.1, ty+ln*.25, x+bw*.4, y-ln*.4, x+bw, y)
        c.close_path()
        fill(c, cols[i % len(cols)] if rng.random() < .7 else rng.choice(cols))


def flowers(c, rng, pts, s=1., cols=("fff8f2", "ffe07a", "f7abc6")):
    for x, y in pts:
        col = rng.choice(cols)
        for k in range(5):
            a = k*TAU/5
            circle(c, x+math.cos(a)*2.6*s, y+math.sin(a)*2.6*s, 2.2*s, col)
        circle(c, x, y, 1.5*s, "e9a53a")


def rock(c, x, y, w, h, rng, col=ROCK, moss=.5, snow=0., shadow=True):
    if shadow:
        halo(c, x+w*.08, y, w*.62, max(h*.16, 5), "2f4637", .3)
    n = 8
    pts = [(x+w/2, y)]
    for i in range(1, n):
        a = i*math.pi/n
        pts.append((x+math.cos(a)*w/2*rng.uniform(.85, 1.02), y-math.sin(a)*h*rng.uniform(.78, 1.04)))
    pts.append((x-w/2, y))
    c.new_path()
    smooth(c, pts)
    fill_out(c, col, max(1.5, min(3, w/40)))
    c.save()
    c.new_path()
    smooth(c, pts)
    c.clip()
    oval(c, x+w*.3, y-h*.1, w*.42, h*.6, dark(col, .25), .45)
    oval(c, x-w*.18, y-h*.72, w*.3, h*.25, lite(col, .4), .85)
    if w > 50:
        stroke(c, [(x+w*.05, y-h*.6), (x+w*.12, y-h*.38), (x+w*.06, y-h*.2)], dark(col, .35), 1.6, .6)
    if snow:
        c.new_path()
        top = [p for p in pts if p[1] < y-h*(1-snow*.5)]
        if len(top) >= 2:
            oval(c, x-w*.05, y-h*.95, w*.42, h*snow*.45, "f8f6fc")
            oval(c, x-w*.1, y-h*.98, w*.3, h*snow*.2, "ffffff")
    c.restore()
    if moss:
        for _ in range(int(w*moss*.5)):
            a = rng.uniform(.25, math.pi-.25)
            px = x+math.cos(a)*w/2*.8
            py = y-math.sin(a)*h*.86
            circle(c, px, py, rng.uniform(2, 4.5)*min(1.4, w/60), rng.choice(("7fb46a", "93c47a", "6aa35f")))


def stone_path(c, pts, rng, size=(40, 70), sq=.35, col="cfc6c4"):
    for x, y in pts:
        w = rng.uniform(*size)
        halo(c, x+3, y+4, w*.6, w*sq*.7, "3b5a40", .25)
        oval(c, x, y, w/2, w/2*sq, col, out=True, lw=2, rot=rng.uniform(-.15, .15))
        oval(c, x-w*.1, y-w*sq*.12, w*.3, w*sq*.25, lite(col, .4), .8)


def stone_lantern(L, layer, x, g, s=1., moss=True):
    c = L.ctx[layer]
    rng = random.Random(int(x*7+g))
    halo(c, x+4*s, g, 48*s, 9*s, "2f4637", .35)
    col = "c9c1c3"
    I_box(c, x-36*s, g-18*s, 72*s, 18*s, col, 4*s)
    I_box(c, x-13*s, g-92*s, 26*s, 76*s, col, 5*s)
    for k in range(3):
        stroke(c, [(x-12*s, g-(40+k*16)*s), (x+12*s, g-(40+k*16)*s)], dark(col, .2), 1.4, .5)
    I_box(c, x-32*s, g-106*s, 64*s, 15*s, col, 4*s)
    I_box(c, x-25*s, g-152*s, 50*s, 47*s, col, 4*s)
    I_box(c, x-13*s, g-144*s, 26*s, 31*s, "ffe9b3", 3*s)
    circle(c, x, g-128*s, 7*s, "fff6d8")
    poly(c, [(x-52*s, g-148*s), (x-36*s, g-160*s), (x-10*s, g-180*s), (x+10*s, g-180*s),
             (x+36*s, g-160*s), (x+52*s, g-148*s), (x+44*s, g-152*s), (x, g-158*s), (x-44*s, g-152*s)])
    fill_out(c, "a9a0ad", 2.5)
    oval(c, x, g-186*s, 8*s, 9*s, "a9a0ad", out=True, lw=2)
    if moss:
        for _ in range(9):
            circle(c, x+rng.uniform(-36, 36)*s, g-rng.uniform(158, 172)*s, rng.uniform(2, 4)*s,
                   rng.choice(("7fb46a", "93c47a")))
    L.light(layer, x, g-128*s, 150*s)


def I_box(c, x, y, w, h, col, r=6, lw=2.5):
    r = min(r, w/2, h/2)
    c.new_path()
    c.arc(x+w-r, y+r, r, -math.pi/2, 0)
    c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi)
    c.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    c.close_path()
    fill_out(c, col, lw)


# ----------------------------------------------------------------- cherry trees
def cherry(c, x, g, s=1., seed=1, ang=None, lean=0., spread=1., tones=PINK, depth=4, bloom=1., dots=1.,
           trunk=TRUNK, ln0=120, wd0=22, light=(-.3, -.35), florets=True, shadow=True, sparse=0.):
    """Procedural cherry tree: recursive branches, canopy of scalloped blossom clusters (thousands of dots)."""
    rng = random.Random(seed)
    segs, tips = [], []

    def grow(x0, y0, a, ln, wd, d):
        x1, y1 = x0+math.cos(a)*ln, y0-math.sin(a)*ln
        segs.append((x0, y0, x1, y1, wd, max(wd*.64, 1.)))
        if d == 0:
            tips.append((x1, y1, ln))
            return
        k = 2 if rng.random() < .62 else 3
        for i in range(k):
            off = (i-(k-1)/2)*.6*spread + rng.uniform(-.22, .22)
            grow(x1, y1, a+off, ln*rng.uniform(.66, .82), wd*.64, d-1)
        if d <= 2:
            tips.append((x1, y1, ln*.8))

    a0 = ang if ang is not None else math.pi/2+lean
    grow(x, g, a0, ln0*s, wd0*s, depth)
    if shadow:
        halo(c, x, g+2, 150*s, 18*s, "2f4b39", .3)
    _paint_tree(c, rng, segs, tips, s, tones, trunk, bloom, dots, light, florets, sparse,
                roots=(x, g, wd0) if ang is None and wd0*s > 10 and abs(lean) < .3 else None)


def blossom_branch(c, x, y, ang, length, s=1., seed=1, tones=PINK, trunk=TRUNK, bloom=1., wd=26):
    """Framing branch entering from off-frame: zig-zag limb, fanned side twigs, clusters along all twigs."""
    rng = random.Random(seed)
    segs, tips = [], []

    def twig(x0, y0, a, ln, w, d):
        x1, y1 = x0+math.cos(a)*ln, y0-math.sin(a)*ln
        segs.append((x0, y0, x1, y1, w, max(w*.6, 1.)))
        tips.append((x1, y1, ln))
        if rng.random() < .3:
            tips.append(((x0+x1)/2+rng.uniform(-8, 8), (y0+y1)/2+rng.uniform(-8, 8), ln))
        if d > 0:
            for sg in (-1, 1):
                if rng.random() < .85:
                    twig(x1, y1, a+sg*rng.uniform(.35, .8), ln*rng.uniform(.55, .75), w*.6, d-1)
    n = 7
    px, py, a = x, y, ang
    w = wd*s
    for i in range(n):
        ln = length/n*rng.uniform(.8, 1.2)
        a += rng.uniform(-.25, .25)
        nx, ny = px+math.cos(a)*ln, py-math.sin(a)*ln
        segs.append((px, py, nx, ny, w, w*.85))
        if i >= 1:
            sg = 1 if i % 2 else -1
            twig(nx, ny, a+sg*rng.uniform(.6, 1.0), length*rng.uniform(.12, .2), w*.5, 2)
        if i >= 3:
            tips.append((nx, ny, ln))
        px, py, w = nx, ny, w*.85
    twig(px, py, a, length*.2, w*.7, 2)
    _paint_tree(c, rng, segs, tips, s, tones, trunk, bloom*1.15, 1., (-.3, -.35), True, 0., None)


def _paint_tree(c, rng, segs, tips, s, tones, trunk, bloom, dots, light, florets, sparse, roots=None):
    for col, extra in ((dark(trunk, .45), 2.6), (trunk, 0)):
        src(c, col)
        for x0, y0, x1, y1, w0, w1 in segs:
            dx, dy = x1-x0, y1-y0
            dl = math.hypot(dx, dy) or 1
            nx, ny = -dy/dl, dx/dl
            a, b = (w0+extra)/2, (w1+extra)/2
            poly(c, [(x0+nx*a, y0+ny*a), (x1+nx*b, y1+ny*b), (x1-nx*b, y1-ny*b), (x0-nx*a, y0-ny*a)])
            c.fill()
            c.new_path()
            c.arc(x1, y1, b, 0, TAU)
            c.fill()
    for x0, y0, x1, y1, w0, w1 in segs:
        if w0 > 5:
            stroke(c, [(x0-w0*.22, y0), (x1-w1*.22, y1)], lite(trunk, .3), max(1, w0*.16), .7)
    if roots:
        x, g, wd0 = roots
        for side in (-1, 1):
            poly(c, [(x+side*wd0*s*.4, g-20*s), (x+side*wd0*s*1.1, g+2), (x, g+2)])
            fill_out(c, trunk, 2, dark(trunk, .45))
    # Cloud-like canopy (round 3, 2026-12-18): clusters are big and overlap, so the canopy reads as a few soft masses.
    # Shading is done for the WHOLE canopy (one vertical gradient + blurred light/shadow patches clipped to the
    # silhouette), never per blob — per-blob caps made every cluster look like a pink balloon. No outlines; the
    # silhouette edge is scalloped by petal dots in the same gradient.
    cl = []
    for tx, ty, ln in tips:
        if sparse and rng.random() < sparse:
            continue
        R = rng.uniform(.75, 1.15)*31*s*bloom
        for _ in range(rng.randint(2, 3)):
            a, d = rng.uniform(0, TAU), R*.62*math.sqrt(rng.random())
            cl.append((tx+math.cos(a)*d, ty-R*.15+math.sin(a)*d*.7, R*rng.uniform(.58, .82)))
    blobs = [(x, y, r, None) for x, y, r in cl]
    if not cl:
        return blobs
    ys = [y for _, y, _ in cl]
    y0, y1 = min(ys), max(ys)+1e-3
    rmax = max(r for _, _, r in cl)
    deep = mix(tones["shade"], tones["line"], .55)
    dr = max(1.3, 4.2*s**.75)
    lx, ly = light
    tval = lambda y: (y-y0)/(y1-y0)

    def grad(top, bot, a=1.):
        g = cairo.LinearGradient(0, y0-rmax, 0, y1+rmax)
        g.add_color_stop_rgba(0, *rgb(top), a)
        g.add_color_stop_rgba(1, *rgb(bot), a)
        return g

    def union(cc, dx=0., dy=0., k=1., pick=None):
        for x, y, r in cl:
            if pick is None or pick(x, y, r):
                cc.new_sub_path()
                cc.arc(x+dx*r, y+dy*r, r*k, 0, TAU)

    def scallop(cc, dy=0., k=1., n_per=1.):
        for x, y, r in cl:                               # petal dots around each cluster rim (soft edge)
            for _ in range(int((8+18*r/(14*s))*n_per)):
                ang, d = rng.uniform(0, TAU), r*k*rng.uniform(.9, 1.1)
                cc.new_sub_path()
                cc.arc(x+math.cos(ang)*d, y+dy*r+math.sin(ang)*d*.92, dr*rng.uniform(.8, 1.5), 0, TAU)

    # 1 underside mass (dark, a little lower), scalloped
    c.set_source(grad(mix(deep, tones["shade"], .45), deep))
    union(c, 0, .22, 1.0); c.fill()
    scallop(c, .22, 1.0, .6); c.fill()
    for x0_, y0_, x1_, y1_, w0, w1 in segs:              # twigs between the masses
        if w0 < 7*s:
            stroke(c, [(x0_, y0_), (x1_, y1_)], dark(trunk, .15), max(1, w1), .95)
    # 2 body: one gradient over the whole canopy (light top -> shade bottom)
    body_top, body_bot = mix(tones["light"], tones["mid"], .55), mix(tones["mid"], tones["shade"], .55)
    c.set_source(grad(body_top, body_bot))
    union(c, 0, 0, .92); c.fill()
    scallop(c, 0, .92, 1.); c.fill()
    # 3 soft volume: light patches on the upper-left of upper clusters, shade patches low in the canopy; blurred,
    #   clipped to the body silhouette (cheap bbox surface; tiny trees skip the blur)
    bx0, by0 = min(x-r for x, _, r in cl)-20, min(y-r for _, y, r in cl)-20
    bx1, by1 = max(x+r for x, _, r in cl)+20, max(y+r for _, y, r in cl)+20

    def vol(cc):
        for x, y, r in cl:
            t = tval(y)
            if t < .75:
                circle(cc, x+lx*r*.4, y+ly*r*.5, r*.55, mix(tones["hi"], tones["light"], .45+.5*t), .9-.6*t)
        for x, y, r in cl:
            t = tval(y)
            if t > .35:
                circle(cc, x-lx*r*.2, y+r*.6, r*.85, tones["shade"], .1+.3*t)
        for x, y, r in cl:                               # petal texture inside the mass (soft after the blur)
            t = tval(y)
            for _ in range(int(6+10*r/(14*s))):
                ang, d = rng.uniform(0, TAU), r*.9*math.sqrt(rng.random())
                col = tones["light"] if rng.random() > t else tones["shade"]
                circle(cc, x+math.cos(ang)*d, y+math.sin(ang)*d, dr*rng.uniform(.9, 1.6), col, .55)

    c.save()
    union(c, 0, 0, .95)
    c.clip()
    if s >= .3 and (bx1-bx0)*(by1-by0) < 2.5e6:
        _blur_paint(c, bx0, by0, bx1-bx0, by1-by0, vol, max(1.5, 5*s))
    else:
        vol(c)
    c.restore()
    # 4 sparse sparkle: a few highlight specks + florets only in the lit top of the canopy
    for x, y, r in cl:
        t = tval(y)
        if rng.random() < .6-.5*t:
            for _ in range(int(2*dots)+1):
                ang, d = rng.uniform(0, TAU), r*.5*math.sqrt(rng.random())
                circle(c, x+lx*r*.45+math.cos(ang)*d, y+ly*r*.5+math.sin(ang)*d, dr*rng.uniform(.45, .8), tones["hi"], .85)
    if florets:
        for x, y, r in cl:
            if rng.random() < .16*(1.2-tval(y)):
                fx, fy = x+rng.uniform(-r*.6, r*.5), y+rng.uniform(-r*.6, r*.1)
                fr = dr*.65
                for k in range(5):
                    a = k*TAU/5+.3
                    circle(c, fx+math.cos(a)*fr, fy+math.sin(a)*fr, fr*.75, tones["hi"])
                circle(c, fx, fy, fr*.42, tones["eye"])
    return blobs


def _blur_paint(c, x0, y0, w, h, fn, blur):
    """fn(ctx) drawn on a small bbox surface, Gaussian-blurred, painted at (x0, y0) through c's current clip."""
    x0, y0, w, h = int(x0), int(y0), max(1, int(w)), max(1, int(h))
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    tc = cairo.Context(tmp)
    tc.translate(-x0, -y0)
    fn(tc)
    tmp.flush()
    st = tmp.get_stride()
    a = np.ndarray((h, st//4, 4), np.uint8, tmp.get_data())[:, :w]
    b = np.ascontiguousarray(np.array(Image.fromarray(np.ascontiguousarray(a), "RGBA").filter(ImageFilter.GaussianBlur(blur))))
    out = cairo.ImageSurface.create_for_data(bytearray(b.tobytes()), cairo.FORMAT_ARGB32, w, h, w*4)
    c.set_source_surface(out, x0, y0)
    c.paint()


def small_cherries(c, rng, spots, s=(.25, .4), tones=PINK):
    for (x, y) in sorted(spots, key=lambda p: p[1]):
        cherry(c, x, y, rng.uniform(*s), seed=rng.randint(0, 10**6), depth=3, tones=tones, dots=.8,
               lean=rng.uniform(-.15, .15))


# ----------------------------------------------------------------- water
def waterfall(c, x0, x1, top, bottom, rng, spread=1.18, foam=1., streaks=1., fade=None):
    w = x1-x0
    bx0, bx1 = x0-w*(spread-1)/2, x1+w*(spread-1)/2
    pts_l = [(x0+(bx0-x0)*t+math.sin(t*9+1)*w*.015, top+(bottom-top)*t) for t in np.linspace(0, 1, 12)]
    pts_r = [(x1+(bx1-x1)*t+math.sin(t*8+2)*w*.015, top+(bottom-top)*t) for t in np.linspace(1, 0, 12)]

    def body(cc):
        cc.move_to(*pts_l[0])
        for p in pts_l[1:]+pts_r:
            cc.line_to(*p)
        cc.close_path()
    c.new_path()
    body(c)
    c.set_source(hgrad(bx0, bx1, [(0, "86c4dc"), (.2, "c9ecf6"), (.5, "f4fcff"), (.8, "c3e8f4"), (1, "7fbcd6")]))
    if fade:
        c.fill()
    else:
        c.fill_preserve()
        src(c, "5f9fbd")
        c.set_line_width(2.5)
        c.stroke()
    c.save()
    c.new_path()
    body(c)
    c.clip()
    for _ in range(int(w*1.6*streaks)):
        t0 = rng.uniform(-.1, 1)
        ln = rng.uniform(.06, .28)
        u = rng.uniform(.03, .97)
        xa = x0+(x1-x0)*u
        xb_ = bx0+(bx1-bx0)*u
        ya, yb = top+(bottom-top)*t0, top+(bottom-top)*(t0+ln)
        xA, xB = xa+(xb_-xa)*t0, xa+(xb_-xa)*(t0+ln)
        col = rng.choice(("ffffff", "ffffff", "dff4fb", "9fd2e6"))
        stroke(c, [(xA, ya), (xB, yb)], col, rng.uniform(1.5, 4.5)*max(.6, w/300), rng.uniform(.45, .9))
    c.restore()
    if fade:
        fy, fcol = fade
        c.save()
        c.new_path()
        body(c)
        c.clip()
        c.rectangle(bx0-5, fy, bx1-bx0+10, bottom-fy+5)
        c.set_source(vgrad(fy, bottom, [(0, fcol, 0), (1, fcol, 1)]))
        c.fill()
        c.restore()
        for k in range(14):
            halo(c, rng.uniform(bx0-20, bx1+20), rng.uniform(fy, bottom), w*1.5, w*.8, fcol, .5)
    oval(c, (x0+x1)/2, top+4, w*.52, max(6, w*.04), "ffffff", .9)
    fr = max(8, w*.07)*foam
    for k in range(int(26*foam+w/9)):
        fx = rng.uniform(bx0-w*.15, bx1+w*.15)
        r = rng.uniform(.5, 1.25)*fr
        circle(c, fx+r*.1, bottom+rng.uniform(-fr*.4, fr*.6)+r*.15, r, "b8e2ef")
    for k in range(int(30*foam+w/8)):
        fx = rng.uniform(bx0-w*.12, bx1+w*.12)
        circle(c, fx, bottom+rng.uniform(-fr*.6, fr*.4), rng.uniform(.45, 1.1)*fr, "ffffff")
    for k in range(int(10*foam)):
        halo(c, rng.uniform(bx0-w*.2, bx1+w*.2), bottom-rng.uniform(0, fr*3), fr*rng.uniform(2.5, 5), fr*rng.uniform(1.5, 3),
             "ffffff", .55)
    for k in range(int(60*foam)):
        circle(c, rng.uniform(bx0-w*.4, bx1+w*.4), bottom-rng.uniform(-fr, fr*5), rng.uniform(1, 3)*max(.6, fr/14),
               "ffffff", rng.uniform(.5, .95))
    return bx0, bx1


def reflect(L, layer, clip_fn, hy, sources, alpha=.6, wobble=5., tint="7fc3cf", tint_a=(.25, .6), y_end=H):
    """Mirror everything already drawn in `sources` (layer names) about y=hy into the clipped water."""
    arr = None
    for name in sources:
        s = L.surf[name]
        s.flush()
        a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32)
        if arr is None:
            arr = a
        else:
            arr = a + arr*(1-a[..., 3:4]/255)
    out = np.zeros_like(arr)
    hy = int(hy)
    for y in range(hy, min(H, y_end)):
        sy = 2*hy-y
        if sy < 0:
            break
        d = (y-hy)
        shift = int(round(wobble*(1+d/160)*math.sin(y*.21)+wobble*.6*math.sin(y*.07+1)))
        out[y] = np.roll(arr[sy], shift, axis=0)
    out = np.clip(out, 0, 255).astype(np.uint8)
    out = np.array(Image.fromarray(out, "RGBA").filter(ImageFilter.BoxBlur(1.5)))
    tmp = cairo.ImageSurface.create_for_data(bytearray(out.tobytes()), cairo.FORMAT_ARGB32, W, H, W*4)
    c = L.ctx[layer]
    c.save()
    c.new_path()
    clip_fn(c)
    c.clip()
    c.set_source_surface(tmp, 0, 0)
    c.paint_with_alpha(alpha)
    c.rectangle(0, hy-2, W, H-hy+2)
    c.set_source(vgrad(hy, y_end, [(0, tint, tint_a[0]), (1, tint, tint_a[1])]))
    c.fill()
    c.restore()


def ripples(c, rng, n, box, col="ffffff", a=.7, ln=(10, 50), w=2.2, inside=None):
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if inside and not inside(x, y):
            continue
        k = (y-y0)/max(1, y1-y0)
        l_ = rng.uniform(*ln)*(.5+k)
        stroke(c, [(x-l_/2, y), (x+l_/2, y)], col, w*(.6+k*.8), a*rng.uniform(.5, 1))


def lily(c, x, y, r, rng, flower=False):
    ellipse_path(c, x, y, r, r*.38)
    fill_out(c, "79b46d", 1.8, "4f8550")
    a = rng.uniform(0, TAU)
    poly(c, [(x, y), (x+math.cos(a)*r*1.05, y+math.sin(a)*r*.4), (x+math.cos(a+.45)*r*1.05, y+math.sin(a+.45)*r*.4)])
    fill(c, "6fa9a8")
    oval(c, x-r*.25, y-r*.08, r*.4, r*.12, "9fd08a", .8)
    if flower:
        for k in range(6):
            aa = math.pi+k*math.pi/5
            petal(c, x+math.cos(aa)*r*.22, y-r*.18+math.sin(aa)*r*.12, r*.28, aa, PINK["mid"])
        circle(c, x, y-r*.2, r*.12, "ffe08a")


# ----------------------------------------------------------------- floating stones / bamboo / built things
def float_stone(c, x, y, w, rng, depth=None, col="b9b0c0", roots=True, grass=True):
    """Floating island stone; (x, y) = centre of the walkable grassy top. Jagged rock underside, grass lip."""
    d = depth or w*.55
    ry_ = w*.15
    # jagged underside: 2-3 hanging points
    n = rng.choice((2, 3))
    side = [(x-w/2, y)]
    xs = sorted(rng.uniform(-.32, .32) for _ in range(n))
    for i, u in enumerate(xs):
        side += [(x+(u-.12)*w, y+d*rng.uniform(.45, .65)), (x+u*w, y+d*rng.uniform(.8, 1.05)),
                 (x+(u+.1)*w, y+d*rng.uniform(.45, .65))]
    side += [(x+w*.47, y+d*.25), (x+w/2, y)]
    c.new_path()
    c.move_to(*side[0])
    for p in side[1:]:
        c.line_to(*p)
    c.close_path()
    c.set_source(vgrad(y, y+d, [(0, col), (1, dark(col, .35))]))
    c.fill_preserve()
    src(c, dark(col, .5))
    c.set_line_width(max(1.5, w/90))
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke()
    c.save()
    c.new_path()
    c.move_to(*side[0])
    for p in side[1:]:
        c.line_to(*p)
    c.close_path()
    c.clip()
    for i in range(1, len(side)-1, 1):
        if i % 2:
            poly(c, [side[i], side[i+1], (side[i][0]*.5+x*.5, y+ry_)])
            fill(c, lite(col, .3) if i % 4 == 1 else dark(col, .2), .5)
    for k in range(3):
        yy = y+d*(.15+k*.14)
        stroke(c, [(x-w*.42+k*w*.06, yy), (x, yy+d*.03), (x+w*.38-k*w*.05, yy-d*.02)], dark(col, .35), max(1, w/140), .5,
               True)
    c.restore()
    top_pts = [(x+math.cos(a)*w/2*rng.uniform(.95, 1.02), y+math.sin(a)*ry_*rng.uniform(.9, 1.05))
               for a in np.linspace(0, TAU, 16, endpoint=False)]
    c.new_path()
    smooth(c, top_pts, t=.8)
    c.set_source(vgrad(y-ry_, y+ry_, [(0, "b3dc94"), (1, "86bf72")]))
    c.fill_preserve()
    src(c, "4e8452")
    c.set_line_width(max(1.5, w/110))
    c.stroke()
    # grass lip hanging over the front edge
    for a in np.linspace(.12, math.pi-.12, int(w/9)):
        px, py = x+math.cos(a)*w/2*.97, y+math.sin(a)*ry_*.97
        r = rng.uniform(.025, .045)*w
        circle(c, px, py+r*.35, r, rng.choice(("7fb46a", "8cc47a", "6aa35f")))
    for _ in range(int(w*.3)):
        a, dd = rng.uniform(0, TAU), math.sqrt(rng.random())*.8
        px, py = x+math.cos(a)*w*.42*dd, y+math.sin(a)*ry_*.75*dd
        if rng.random() < .6:
            circle(c, px, py, rng.uniform(1.5, 3)*max(.6, w/150), rng.choice(("a3d28a", "93c47a", "c6e8a8")))
        elif w > 120 and rng.random() < .4:
            flowers(c, rng, [(px, py)], w/280)
    if grass and w > 80:
        for k in range(5):
            a = rng.uniform(.3, math.pi-.3)
            tuft(c, x+math.cos(a)*w*.44, y+math.sin(a)*ry_*.8+2, w/300, rng)
    if roots:
        for k in range(rng.randint(2, 4)):
            sx = x+rng.uniform(-w*.35, w*.3)
            sy = y+ry_+rng.uniform(0, d*.25)
            ln = rng.uniform(.3, .7)*d
            pts = [(sx, sy), (sx+rng.uniform(-8, 8), sy+ln*.4), (sx+rng.uniform(-12, 12), sy+ln)]
            stroke(c, pts, "5b8d4f", max(1, w/120), .95, True)
            for t in (.4, .75, 1):
                lx, ly_ = pts[1][0]*(1-t)+pts[2][0]*t, pts[1][1]*(1-t)+pts[2][1]*t
                leaf(c, lx, ly_, max(4, w/22), rng.choice((.6, 2.5)), "86bb6e")
    return y


def bamboo(c, x, y0, y1, w, col, rng, lean=0., leaves=1., outline=True):
    """Stalk from ground y0 up to y1 (< y0)."""
    xt = x+lean
    pts = [(x-w/2, y0), (xt-w/2*.85, y1), (xt+w/2*.85, y1), (x+w/2, y0)]
    poly(c, pts)
    c.set_source(hgrad(x-w/2, x+w/2, [(0, lite(col, .25)), (.35, col), (1, dark(col, .3))]))
    c.fill_preserve()
    if outline:
        src(c, dark(col, .5))
        c.set_line_width(max(1, w/18))
        c.stroke()
    c.new_path()
    seg = w*rng.uniform(5.5, 8)
    y = y0-seg*rng.uniform(.3, 1)
    while y > y1:
        t = (y0-y)/(y0-y1)
        cx = x+lean*t
        stroke(c, [(cx-w/2, y), (cx+w/2, y)], dark(col, .4), max(1, w/10))
        stroke(c, [(cx-w/2+1, y+w*.12), (cx+w/2-1, y+w*.12)], lite(col, .45), max(1, w/16), .8)
        if leaves and rng.random() < .35*leaves and t > .25:
            sgn = rng.choice((-1, 1))
            bx, by = cx+sgn*w/2, y
            ex, ey = bx+sgn*w*rng.uniform(1.5, 3), by-w*rng.uniform(.3, 1)
            stroke(c, [(bx, by), (ex, ey)], dark(col, .2), max(1, w/16))
            for k in range(rng.randint(3, 5)):
                la = (-.3 if sgn > 0 else math.pi+.3) + sgn*rng.uniform(.3, 1.4)
                leaf(c, ex, ey, w*rng.uniform(1.8, 2.8), la, rng.choice(("7fb35d", "93c46a", "6ba154")))
        y -= seg


def leaf(c, x, y, ln, ang, col, wid=.22, a=1.):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.new_path()
    c.move_to(0, 0)
    c.curve_to(ln*.3, -ln*wid, ln*.7, -ln*wid*.8, ln, 0)
    c.curve_to(ln*.7, ln*wid*.5, ln*.3, ln*wid*.6, 0, 0)
    c.close_path()
    fill(c, col, a)
    c.restore()


def hut(L, layer, x, g, s=1.):
    """Small wooden training hut (exterior), ground line g."""
    c = L.ctx[layer]
    halo(c, x, g+3, 170*s, 14*s, "2f4637", .35)
    I_box(c, x-130*s, g-16*s, 260*s, 16*s, "8e5f45", 3*s)
    I_box(c, x-110*s, g-122*s, 220*s, 108*s, "dcab7c", 3*s)
    for px in (-110, -38, 38, 102):
        I_box(c, x+px*s, g-124*s, 9*s, 110*s, "8e5f45", 2*s, 1.5)
    for wx in (-96, 50):
        I_box(c, x+wx*s, g-104*s, 44*s, 46*s, "fff1d6", 2*s, 1.5)
        stroke(c, [(x+(wx+22)*s, g-104*s), (x+(wx+22)*s, g-58*s)], "a77b60", 1.4)
        stroke(c, [(x+wx*s, g-81*s), (x+(wx+44)*s, g-81*s)], "a77b60", 1.4)
        L.light(layer, x+(wx+22)*s, g-81*s, 70*s)
    I_box(c, x-24*s, g-108*s, 48*s, 92*s, "fbe4bd", 2*s, 1.5)
    I_box(c, x-24*s, g-108*s, 16*s, 92*s, "8e5f45", 2*s, 1.2)
    L.light(layer, x+4*s, g-60*s, 80*s)
    roof = [(x-168*s, g-116*s), (x-150*s, g-128*s), (x-86*s, g-186*s), (x+86*s, g-186*s), (x+150*s, g-128*s),
            (x+168*s, g-116*s), (x+150*s, g-120*s), (x-150*s, g-120*s)]
    c.new_path()
    smooth(c, roof, t=.4)
    fill_out(c, "62798a", 2.5)
    for k in range(9):
        xx = x-130*s+k*32*s
        stroke(c, [(xx, g-124*s), (x+(xx-x)*.6, g-178*s)], "4d6272", 1.4, .7)
    I_box(c, x-92*s, g-196*s, 184*s, 14*s, "4d6272", 5*s)
    rng = random.Random(int(x))
    for _ in range(26):
        circle(c, x+rng.uniform(-140, 140)*s, g-rng.uniform(122, 140)*s, rng.uniform(2, 4.5)*s, rng.choice(("7fb46a", "93c47a")))


def gate(L, layer, x, g, s=1.):
    """Ancient stone gate (original design: two rough monoliths + carved capstone). Opening glows."""
    c = L.ctx[layer]
    rng = random.Random(5)
    ow, top = 160*s, g-560*s
    halo(c, x, g-250*s, ow*.42, 250*s, "ffd2e2", .55)
    halo(c, x, g-250*s, ow*.26, 180*s, "fff4e6", .7)
    for k in range(3):
        ellipse_path(c, x, g-250*s, ow*(.16+k*.08), (150+k*45)*s)
        src(c, ("fff1f6", "ffd9e8", "ffe6c4")[k], .55-k*.12)
        c.set_line_width(2.2)
        c.set_dash([18*s, 14*s], k*9)
        c.stroke()
    c.set_dash([])
    for _ in range(40):
        a, d = rng.uniform(0, TAU), rng.uniform(.2, 1)
        circle(c, x+math.cos(a)*ow*.36*d, g-250*s+math.sin(a)*230*s*d, rng.uniform(1.2, 3.2), "fffaf0", .85)
    for yy in (g-420*s, g-260*s, g-110*s):
        L.light(layer, x, yy, 160*s, "ffc9de", .5)
    col = "b5aab8"
    for sgn in (-1, 1):
        px = x+sgn*(ow/2+42*s)
        pts = [(px-44*s, g+4), (px-40*s, top+40*s), (px-30*s, top+6*s), (px+34*s, top+4*s), (px+44*s, top+48*s),
               (px+48*s, g+4)]
        c.new_path()
        smooth(c, pts, t=.3)
        c.set_source(hgrad(px-46*s, px+48*s, [(0, lite(col, .2)), (.5, col), (1, dark(col, .2))]))
        c.fill_preserve()
        src(c, dark(col))
        c.set_line_width(3)
        c.stroke()
        for k in range(4):
            yy = top+90*s+k*110*s
            c.new_path()
            for i in range(30):
                a = i*.38
                rr = 3+i*.55
                pt = (px+math.cos(a)*rr*s, yy+math.sin(a)*rr*s)
                (c.move_to if i == 0 else c.line_to)(*pt)
            src(c, dark(col, .3), .6)
            c.set_line_width(2.2)
            c.stroke()
        for k in range(5):
            yy = rng.uniform(top+60*s, g-40*s)
            stroke(c, [(px+rng.uniform(-30, 0)*s, yy), (px+rng.uniform(5, 30)*s, yy+rng.uniform(-6, 12)*s)],
                   dark(col, .3), 1.6, .5)
        vx = px - sgn*30*s
        vine = [(vx+rng.uniform(-10, 10)*s, top+20*s+t*(g-top-60*s)) for t in np.linspace(0, 1, 8)]
        stroke(c, vine, "5b8d4f", 3*s, 1, True)
        for (vx_, vy) in vine[1:]:
            for k in range(2):
                leaf(c, vx_, vy+k*20*s, 22*s, rng.uniform(-2.5, -.6) if k else rng.uniform(.3, 1.5), "7fb35d")
            if rng.random() < .6:
                circle(c, vx_+8*s, vy-6*s, 5*s, PINK["mid"])
                circle(c, vx_+8*s, vy-6*s, 2*s, "ffe08a")
        rock(c, px, g+6, 120*s, 36*s, rng, col, moss=.8, shadow=False)
    cap = [(x-ow/2-118*s, top+56*s), (x-ow/2-112*s, top-6*s), (x, top-30*s), (x+ow/2+112*s, top-6*s),
           (x+ow/2+122*s, top+52*s), (x, top+30*s)]
    c.new_path()
    smooth(c, cap, t=.35)
    c.set_source(vgrad(top-30*s, top+56*s, [(0, lite(col, .25)), (1, dark(col, .15))]))
    c.fill_preserve()
    src(c, dark(col))
    c.set_line_width(3)
    c.stroke()
    for k in range(7):
        cx = x+(k-3)*52*s
        circle(c, cx, top+12*s-abs(k-3)*4*s, 9*s, dark(col, .2), .55)
        circle(c, cx, top+12*s-abs(k-3)*4*s, 4*s, lite(col, .3), .9)
    for _ in range(80):
        t = rng.uniform(-1, 1)
        circle(c, x+t*(ow/2+105*s), top-24*s+abs(t)*20*s+rng.uniform(-5, 4)*s, rng.uniform(3, 7)*s,
               rng.choice(("7fb46a", "93c47a", "6aa35f", "a8d68a")))
    for _ in range(9):
        t = rng.uniform(-1, 1)
        cx, cy = x+t*(ow/2+100*s), top+40*s+abs(t)*-10*s
        stroke(c, [(cx, cy), (cx+rng.uniform(-5, 5), cy+rng.uniform(20, 60)*s)], "5b8d4f", 2*s, .9)
    return x-ow/2, x+ow/2, top


def robe(c, x, y, w, h, rng, col="f7d5de"):
    col = mix(col, rng.choice(("ffffff", "f1b9c9", "f7d5de")), rng.uniform(0, .3))
    sh = dark(col, .12)
    circle(c, x, y, max(3, w*.07), "6d4a3a")
    pts = [(x-w*.13, y+3), (x-w*.5, y+w*.2), (x-w*.58, y+h*.5), (x-w*.37, y+h*.52), (x-w*.38, y+h),
           (x+w*.38, y+h), (x+w*.37, y+h*.52), (x+w*.58, y+h*.5), (x+w*.5, y+w*.2), (x+w*.13, y+3)]
    c.new_path()
    smooth(c, pts, t=.35)
    fill_out(c, col, max(1.4, w/30), dark(col, .4))
    stroke(c, [(x-w*.36, y+h*.52), (x-w*.32, y+h*.97)], sh, max(1, w/35), .8)
    stroke(c, [(x+w*.1, y+h*.6), (x+w*.12, y+h*.97)], sh, max(1, w/35), .6)
    poly(c, [(x-w*.13, y+3), (x+w*.02, y+h*.42), (x+w*.13, y+3), (x+w*.07, y+3), (x, y+h*.3), (x-w*.07, y+3)])
    fill(c, "fff7ef")
    I_box(c, x-w*.38, y+h*.42, w*.76, h*.09, "e49ab2", 2, max(1, w/40))


def hanging_robe(c, x, y, w, h, rng, col="f7d5de", ang=0., gold=False):
    """Training robe hanging from a peg at (x, y): shoulders, wide sleeves, flared hem, crossed collar."""
    col = mix(col, rng.choice(("ffffff", "f1b9c9", "f7d5de", "fbe3ea")), rng.uniform(0, .35))
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    sl = h*rng.uniform(.4, .46)
    pts = [(-w*.1, 8), (-w*.34, 13), (-w*.5, 22), (-w*.53, sl*.6), (-w*.5, sl), (-w*.38, sl+8), (-w*.29, sl+2),
           (-w*.32, h*.72), (-w*.37, h), (-w*.18, h+rng.uniform(-2, 5)), (0, h+rng.uniform(-3, 4)),
           (w*.18, h+rng.uniform(-2, 5)), (w*.37, h), (w*.32, h*.72), (w*.29, sl+2), (w*.38, sl+8), (w*.5, sl),
           (w*.53, sl*.6), (w*.5, 22), (w*.34, 13), (w*.1, 8)]
    c.save()
    c.translate(5, 7)
    c.new_path()
    smooth(c, pts, t=.4)
    fill(c, "5a3a28", .22)
    c.restore()
    c.new_path()
    smooth(c, pts, t=.4)
    c.set_source(vgrad(0, h, [(0, lite(col, .25)), (.55, col), (1, dark(col, .12))]))
    c.fill_preserve()
    src(c, dark(col, .38))
    c.set_line_width(max(1.3, w/42))
    c.stroke()
    sh = dark(col, .16)
    for sg in (-1, 1):
        stroke(c, [(sg*w*.3, 18), (sg*w*.29, sl*.6), (sg*w*.29, sl+2)], sh, max(1, w/45), .85, True)
        stroke(c, [(sg*w*.47, sl*.75), (sg*w*.42, sl+4)], sh, max(1, w/60), .6)
    for fx in (-w*.12, w*.2):
        stroke(c, [(fx, h*.5), (fx+rng.uniform(-3, 3), h*.97)], sh, max(1, w/55), .55)
    trim = "e7b548" if gold else lite(col, .6)
    stroke(c, [(w*.1, 8), (-w*.05, h*.3), (-w*.16, h*.48)], dark(col, .1), w*.1, 1)
    stroke(c, [(-w*.1, 8), (w*.06, h*.32), (w*.16, h*.48)], trim, w*.1, 1)
    stroke(c, [(-w*.1, 8), (w*.06, h*.32), (w*.16, h*.48)], dark(trim, .3), 1, .6)
    if gold:
        stroke(c, [(-w*.36, h-4), (w*.36, h-4)], "e7b548", max(1.5, w/30), .9)
    c.restore()
    circle(c, x, y-2, max(3, w*.08), "6d4a38")
    circle(c, x-1, y-3, max(1.5, w*.035), "a77a58")


# ----------------------------------------------------------------- layer machinery
class Layers:
    def __init__(self, tod):
        self.tod = tod
        self.surf = {k: cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H) for k in ("sky", "far", "mid", "near")}
        self.ctx = {k: cairo.Context(v) for k, v in self.surf.items()}
        self.lights = []
        self.sparks = []
        self.post = []     # fn(L) run after the night grade (moon rims, glows that must stay bright)

    def light(self, layer, x, y, r, col="ffcf86", a=.7):
        self.lights.append((layer, x, y, r, col, a))

    def spark(self, layer, x, y, r, col="ffd6e6"):
        self.sparks.append((layer, x, y, r, col))


def soft(c, fn, blur):
    """Draw fn(ctx) on a scratch surface, Gaussian-blur it, paint onto c (soft light shafts, no hard edges)."""
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    fn(cairo.Context(tmp))
    tmp.flush()
    a = np.ndarray((H, W, 4), np.uint8, tmp.get_data())
    b = np.array(Image.fromarray(a.copy(), "RGBA").filter(ImageFilter.GaussianBlur(blur)))
    out = cairo.ImageSurface.create_for_data(bytearray(b.tobytes()), cairo.FORMAT_ARGB32, W, H, W*4)
    c.set_source_surface(out, 0, 0)
    c.paint()


def _arr(s):
    s.flush()
    return np.ndarray((H, W, 4), np.uint8, s.get_data())


def _grade_night(L):
    for k in ("far", "mid", "near"):
        a = _arr(L.surf[k])
        f = a.astype(np.float32)
        al = f[..., 3:4]/255
        lum = f[..., :3].mean(axis=2, keepdims=True)
        f[..., :3] = f[..., :3]*.33 + lum*.15
        f[..., 0] = f[..., 0]*1.55 + 22*al[..., 0]   # B
        f[..., 1] = f[..., 1]*1.05 + 6*al[..., 0]    # G
        f[..., 2] = f[..., 2]*1.0 + 4*al[..., 0]     # R
        f[..., :3] = np.minimum(f[..., :3], f[..., 3:4])
        a[:] = np.clip(f, 0, 255).astype(np.uint8)
        L.surf[k].mark_dirty()
    for layer, x, y, r, col, a in L.lights:
        c = L.ctx[layer]
        c.save()
        c.set_operator(cairo.OPERATOR_ADD)
        halo(c, x, y, r, r*.85, col, a*.55)
        halo(c, x, y, r*.3, r*.28, "fff1cf", a*.8)
        c.restore()
    for layer, x, y, r, col in L.sparks:
        c = L.ctx[layer]
        c.save()
        c.set_operator(cairo.OPERATOR_ADD)
        halo(c, x, y, r*4, r*4, col, .45)
        c.restore()
        circle(c, x, y, r, "fff3f8")
    for fn in L.post:
        fn(L)


def _to_rgba(s):
    a = _arr(s).astype(np.float32)
    al = a[..., 3:4]
    rgbv = np.where(al > 0, a[..., :3]*255/np.maximum(al, 1), 0)
    out = np.concatenate([rgbv[..., ::-1], al], axis=2)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")


# ----------------------------------------------------------------- MARKS
PX_PER_METRE = 560/2.1


def _m(floor, stand, hs, **kw):
    d = dict(floor_y=floor, stand=stand, hs=hs, seats=kw.pop("seats", {}), steps=kw.pop("steps", []))
    d.update(kw)
    return d


MARKS = {
    "valley_wide": _m(1175, dict(gate=(380, 1176), ledge=(790, 1182), edge=(950, 1176)),
                      dict(gate=430, ledge=440, edge=430),
                      lake_y=898, waterfall_x=(1176, 1238), hut=(2075, 468), gate_opening=(300, 460, 616),
                      valley_spots=dict(lake_shore=(1210, 1040), step_foot=(1560, 1010)), valley_hs=110),
    "waterfall": _m(1190, dict(rock=(1200, 1046), left_bank=(420, 1196), right_bank=(1990, 1196)),
                    dict(rock=400, left_bank=450, right_bank=450),
                    lake_y=930, waterfall_x=(1005, 1395), seats=dict(left_rock=(250, 1120))),
    "lake": _m(1140, dict(pier=(520, 1134), shore=(255, 1262), run_a=(820, 1140), run_b=(1450, 1140),
                          run_c=(2050, 1140)),
               dict(pier=420, shore=490, run_a=420, run_b=420, run_c=420),
               lake_y=762, run_lane=(700, 2150, 1140)),
    "floating_steps": _m(None, dict(s1=(330, 1162), s4=(1180, 874), s7=(2010, 604)), dict(s1=380, s4=380, s7=380)),
    "bamboo": _m(1150, dict(left=880, right=1520), dict(left=420, right=420), shoot=(1200, 1128)),
    "dojo_hut": _m(1190, dict(left=600, center=1000, robes=760, window=1640), dict(left=440, center=440, robes=440, window=440),
                   seats=dict(hana_cushion=(1800, 1212), guest_cushion=(2140, 1212)), table_top=1112,
                   robe_wall=(110, 1540, 200, 860), window=(1935, 470, 225), broom_hand=(1632, 700)),
    "mountain_top": _m(1140, dict(center=1150, tree=640, boulder_left=1440, edge=1960),
                       dict(center=430, tree=430, boulder_left=430, edge=420),
                       boulder=(1700, 1136, 300, 240), hoodie_branch=(350, 936)),
    "garden_gate": _m(1180, dict(door=(700, 1150), lawn=(1000, 1200), gate=(1472, 990), shed=(1640, 1060)),
                      dict(door=420, lawn=430, gate=255, shed=340),
                      gate_opening=(1388, 1556, 690, 975), kitchen_window=(140, 300, 400, 700), shed=(1700, 790, 2190, 1040)),
}
for _k, _m_ in MARKS.items():
    _m_["stand"] = {k: (v if isinstance(v, tuple) else (v, _m_["floor_y"])) for k, v in _m_["stand"].items()}
STEPS_FLOAT = [(330, 1162), (620, 1064), (900, 968), (1180, 874), (1460, 784), (1740, 694), (2010, 604)]
MARKS["floating_steps"]["steps"] = STEPS_FLOAT


# ----------------------------------------------------------------- WALK zones (v2 placement QA, 2026-12-18)
# Per set (all tods/options share them): floor = polygons (world px) where a foot may stand; block = props baked into
# the far/mid layers that stand ON that floor, (label, x0, x1, top_y, base_y): a foot inside the box (above the base)
# is BEHIND the prop, but people are drawn over the baked set → the person reads as standing on/in front of it.
# Props in the NEAR layer are drawn after the cast (they occlude correctly) and are not listed.
# Checked by placeqa.py (motionqa cfg.CHECKS: FEET_OFF_FLOOR / ON_PROP). Coordinates read off the baked sets.
def _rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


WALK = {
    "valley_wide": dict(floor=[_rect(-50, 1720, 1085, 1400)],
                        block=[("gate_pillar_l", 185, 330, 640, 1165), ("gate_pillar_r", 425, 555, 640, 1165),
                               ("lantern", 575, 625, 1040, 1122)]),
    "waterfall": dict(floor=[_rect(1030, 1370, 1020, 1075),                       # the flat stone in front of the fall
                             [(-50, 1110), (300, 1100), (640, 1160), (820, 1350), (-50, 1350)],   # left bank
                             [(1600, 1350), (1700, 1150), (2000, 1110), (2450, 1100), (2450, 1350)]],   # right bank
                      block=[("lantern", 2140, 2220, 990, 1180)]),
    "lake": dict(floor=[[(-20, 1150), (600, 1100), (625, 1150), (-20, 1250)],     # pier deck
                        _rect(-50, 520, 1235, 1400)],                             # grassy shore, front left
                 block=[("cherry_trunk", 140, 270, 700, 1135)]),
    "floating_steps": dict(floor=[_rect(x - 120, x + 120, y - 25, y + 25) for x, y in STEPS_FLOAT], block=[]),
    "bamboo": dict(floor=[_rect(-50, 2450, 1080, 1400)],
                   block=[("pole_bundle", 345, 480, 750, 1170), ("lantern", 655, 740, 980, 1140)]),
    "dojo_hut": dict(floor=[_rect(-50, 2450, 920, 1400)],
                     block=[("tea_table", 1854, 2094, 1090, 1195), ("chest", 204, 519, 834, 924)]),
    "mountain_top": dict(floor=[_rect(-50, 2160, 1080, 1400)],
                         block=[("boulder", 1550, 1850, 896, 1136), ("pine_trunk", 355, 425, 760, 1090)]),
    "garden_gate": dict(floor=[[(0, 1305), (450, 1140), (585, 1093), (585, 975), (1360, 975), (1360, 990),
                                (1590, 990), (1590, 975), (2450, 975), (2450, 1400), (0, 1400)],
                               _rect(1405, 1540, 945, 990)],                      # standing in / walking through the gate opening (base 975)
                        block=[("shed", 1700, 2190, 790, 1040), ("bird_table", 1080, 1120, 830, 1015),
                               ("flower_pots", 715, 835, 935, 1010), ("bare_tree", 2235, 2290, 700, 1100),
                               ("gate_post_l", 1355, 1400, 730, 975), ("gate_post_r", 1545, 1590, 730, 975)]),
}


# ----------------------------------------------------------------- sets
def _valley_wide(L, o):
    tod = L.tod
    rng = random.Random(11)
    sky(L, "8ec3e4", "f6d6d8", "ffe6c2", 900, sun=(1420, 440, 52), tod=tod,
        clouds=[(380, 210, 420, 0), (980, 150, 300, 0), (2050, 230, 380, 0)], moon=(1420, 300))
    c = L.ctx["far"]
    ridge_far, _ = mountains(c, [(230, 330, 400), (760, 260, 430), (1150, 420, 300), (1760, 250, 470), (2260, 360, 380)],
                             760, "c4b2d6", "efdde6", 1, rough=7, snow=380, lit="fff0e6")
    mist(c, 742, 110, rng, "fcefee", .8)
    ridge_near, _ = mountains(c, [(40, 520, 320), (430, 470, 330), (820, 560, 300), (1260, 500, 320), (1640, 590, 280),
                                  (2200, 520, 360)], 900, "92b8b0", "d6e8dc", 2, rough=6, facet=.24, lit="e9f6e6")
    tree_band(c, lambda x: 850+12*math.sin(x*.01), -20, W+20, rng, 12, ("dcb5c8", "e6c8d5", "b2cfbb", "a3c4ae"), rows=2)
    if tod == "day":
        god_rays(c, 1420, 440, [70, 84, 97, 112, 126, 141], 5, 900, a=.17)
    mist(c, 885, 70, rng, "fdf3ef", .75)

    c = L.ctx["mid"]
    floor = [(-20, 896), (400, 890), (900, 898), (1400, 892), (1900, 896), (2420, 890), (2420, H+10), (-20, H+10)]
    c.new_path()
    smooth(c, floor[:6], closed=False)
    for p in floor[6:]:
        c.line_to(*p)
    c.close_path()
    c.set_source(vgrad(890, 1200, [(0, "b7dca3"), (.5, "98cb8a"), (1, "86bf7e")]))
    c.fill()
    for _ in range(260):
        x, y = rng.uniform(0, 1800), rng.uniform(905, 1140)
        oval(c, x, y, rng.uniform(4, 10)*(y-850)/200, 1.5*(y-850)/200, rng.choice(("a9d596", "86bf7e")), .8)
    # waterfall mesa
    mesa = [(1000, 902), (1022, 780), (1046, 670), (1080, 616), (1140, 596), (1210, 604), (1290, 590), (1356, 614),
            (1398, 690), (1420, 800), (1440, 902)]
    cliff_face(c, mesa, rng, "a6b6b3", (1000, 586, 1440, 902))
    poly(c, [(1166, 606), (1252, 604), (1264, 900), (1152, 900)])
    c.set_source(vgrad(600, 900, [(0, "4f6664"), (1, "6d8380")]))
    c.fill()
    cap = [(1046, 676), (1080, 612), (1140, 590), (1210, 598), (1290, 584), (1358, 610), (1380, 640), (1290, 612),
           (1210, 618), (1140, 610), (1080, 630)]
    c.new_path()
    smooth(c, cap, t=.5)
    fill(c, "8cc47a")
    for _ in range(70):
        circle(c, rng.uniform(1060, 1370), rng.uniform(592, 625), rng.uniform(3, 6), rng.choice(("7fb46a", "93c47a", "a8d68a")))
    small_cherries(c, rng, [(1090, 622), (1130, 600), (1300, 596), (1345, 616)], s=(.2, .26))
    waterfall(c, 1180, 1238, 600, 900, rng, spread=1.25, foam=.6)
    tree_band(c, lambda x: 884, -20, 1010, rng, 12, ("e3b3c6", "edc5d4", "a9cdb3", "93bfa0"), rows=1, dens=.7)
    tree_band(c, lambda x: 884, 1430, 1840, rng, 12, ("e3b3c6", "edc5d4", "a9cdb3", "93bfa0"), rows=1, dens=.7)

    def lake_path(cc):
        smooth(cc, [(520, 905), (900, 898), (1300, 899), (1700, 902), (1880, 925), (1700, 990), (1250, 1035),
                    (800, 1010), (560, 960)], t=.9)
    reflect(L, "mid", lake_path, 898, ("sky", "far", "mid"), alpha=.75, wobble=3, tint="8cc8d3", tint_a=(.2, .45))
    c.save()
    c.new_path()
    lake_path(c)
    c.clip()
    ripples(c, rng, 160, (520, 905, 1880, 1040), a=.6, ln=(8, 40))
    for _ in range(40):
        x = rng.gauss(1420, 60)
        ripples(c, rng, 1, (x-10, 905, x+10, 1030), col="fff6dc", a=.9, ln=(14, 40))
    c.restore()
    c.new_path()
    lake_path(c)
    src(c, "5f9fae")
    c.set_line_width(3)
    c.stroke()
    for (x, y) in [(640, 960), (720, 985), (1600, 990), (1710, 975), (980, 1022)]:
        lily(c, x, y, 13, rng, rng.random() < .5)
    for x in range(560, 1880, 40):
        t = (x-560)/1320
        y = 960 + 75*math.sin(t*math.pi) + rng.uniform(-4, 6)
        if rng.random() < .5:
            rock(c, x, y+6, rng.uniform(16, 30), rng.uniform(9, 16), rng, moss=.4, shadow=False)
    small_cherries(c, rng, [(560, 930), (640, 915), (470, 950), (380, 1000), (250, 975), (1720, 935), (1800, 950),
                            (1650, 920), (1880, 985), (960, 1085), (1150, 1100), (720, 1070), (1560, 1095)], s=(.3, .42))
    path = [(1240, 1048), (1290, 1068), (1350, 1082), (1410, 1078), (1460, 1060)]
    stone_path(c, path, rng, size=(18, 28))
    for x, y in [(1210, 1056), (1500, 1060), (840, 1060)]:
        stone_lantern(L, "mid", x, y, .3)
    for _ in range(70):
        tuft(c, rng.uniform(0, 1800), rng.uniform(1010, 1130), .5, rng)
    flowers(c, rng, [(rng.uniform(0, 1800), rng.uniform(1000, 1130)) for _ in range(60)], .6)
    mist(c, 1130, 60, rng, "fdf3ef", .35, puffs=6)
    # right cliff + hut
    cliff = [(1800, 1360), (1814, 1000), (1830, 720), (1846, 520), (1868, 468), (2150, 452), (2290, 470), (2330, 600),
             (2350, 820), (2390, 1360)]
    cliff_face(c, cliff, rng, "aea6be", (1800, 450, 2400, 1360))
    for _ in range(9):
        x, y = rng.uniform(1850, 2330), rng.uniform(560, 1000)
        for _k in range(22):
            circle(c, x+rng.gauss(0, 20), y+rng.gauss(0, 5), rng.uniform(2.5, 5), rng.choice(("7fb46a", "93c47a", "6aa35f")))
    small_cherries(c, rng, [(1900, 700), (2250, 640), (2070, 830)], s=(.22, .3))
    cap = [(1846, 520), (1866, 466), (2150, 450), (2292, 468), (2300, 486), (2150, 474), (1870, 488)]
    c.new_path()
    smooth(c, cap, t=.4)
    fill(c, "8cc47a")
    for k in range(10):
        vx = rng.uniform(1870, 2290)
        ln = rng.uniform(40, 140)
        stroke(c, [(vx, 476), (vx+rng.uniform(-6, 6), 476+ln)], "5b8d4f", 2.2, .9)
        for t in (.4, .8):
            leaf(c, vx, 476+ln*t, 12, rng.choice((-2.4, -.7)), "7fb35d")
    hut(L, "mid", 2075, 468, .78)
    cherry(c, 2245, 466, .45, seed=31, lean=-.1)
    cherry(c, 1905, 470, .32, seed=32, lean=.15)
    stone_lantern(L, "mid", 1960, 470, .3)
    steps = []
    for i in range(10):
        t = i/9
        steps.append((1380 + 440*t + 50*math.sin(TAU*t), 1050 - 576*t))
    for i, (x, y) in enumerate(steps):
        float_stone(c, x, y, 96-i*4, random.Random(200+i), grass=False)
    MARKS["valley_wide"]["steps"] = [(round(x), round(y)) for x, y in steps]
    petals(c, rng, 120, (0, 1000, 1800, 1140), size=(2, 3.5), flat=True)

    # v2 (placement): the terrace people STAND on is in the mid layer (v1 had it in near, drawn over the cast → feet and
    # legs sunk in the grass); near keeps only what stands in front: framing tree, gate, lantern, front rocks, bamboo
    c = L.ctx["mid"]
    ter = [(-20, 1122), (300, 1140), (700, 1156), (1100, 1160), (1450, 1150), (1760, 1138), (1780, 1362), (-20, 1362)]
    c.new_path()
    smooth(c, ter[:6], closed=False)
    for p in ter[6:]:
        c.line_to(*p)
    c.close_path()
    c.set_source(vgrad(1120, 1350, [(0, "8fca7f"), (1, "62a062")]))
    c.fill()
    stroke(c, ter[:6], "4e8452", 3.5, .9, True)
    for _ in range(80):
        x = rng.uniform(0, 1760)
        tuft(c, x, 1140+12*math.sin(x/600)+rng.uniform(-2, 8), 1.2, rng)
    cm = c
    c = L.ctx["near"]
    cherry(c, 30, 1140, 1.3, seed=7, lean=-.12, spread=1.1, ln0=190, bloom=1.3, depth=5)
    gate(L, "mid", 380, 1180, 1.)                    # v3 E7: on the GROUND plane (near slid over the lawn in pans)
    petal_stream(c, rng, [(380, 900), (520, 860), (760, 780), (1050, 720), (1400, 690), (1800, 640)], 240, 120,
                 size=(5, 11))
    stone_path(cm, [(380, 1205), (500, 1222), (640, 1240), (800, 1250), (960, 1246), (1120, 1236)], rng, size=(70, 96))
    stone_lantern(L, "near", 600, 1176, .92)
    for x, y, w in [(140, 1250, 110), (1180, 1310, 90), (520, 1330, 70), (1500, 1250, 120), (300, 1340, 80),
                    (1400, 1170, 60)]:
        rock(c if y > 1200 else cm, x, y, w, w*.55, rng, moss=.6)
    for _ in range(150):
        tuft(cm, rng.uniform(0, 1760), rng.uniform(1170, 1350), 1.4, rng)
    flowers(cm, rng, [(rng.uniform(0, 1740), rng.uniform(1175, 1350)) for _ in range(120)], 1.6)
    petals(cm, rng, 160, (0, 1170, 1760, 1350), size=(3, 6), flat=True)
    for k in range(30):
        x = 1700 + k*24 + rng.uniform(-8, 8)
        bamboo(c, x, H+20, rng.uniform(640, 900), rng.uniform(18, 30), rng.choice(("8fbf6a", "7fb35d", "9cc777", "6ea852")),
               rng, lean=rng.uniform(-25, 25))
    blossom_branch(c, 2440, 10, math.radians(186), 420, .75, seed=22)
    petals(c, rng, 90, (0, 0, W, 1100), size=(4, 9))
    if tod == "night":
        for _ in range(70):
            L.spark("near", rng.uniform(300, 1900), rng.uniform(500, 1100), rng.uniform(1.5, 3))
        for _ in range(40):
            L.spark("mid", rng.uniform(500, 1900), rng.uniform(900, 1200), 1.6, "fff0a0")
        L.light("mid", 1420, 960, 200, "c7d4ff", .25)
        stream = [(380, 900), (520, 860), (760, 780), (1050, 720), (1400, 690), (1800, 640)]
        for _ in range(90):                               # glowing petals blowing out of the gate
            i = rng.randrange(len(stream)-1)
            t = rng.random()
            (ax, ay), (bx, by) = stream[i], stream[i+1]
            L.spark("near", ax+(bx-ax)*t+rng.uniform(-60, 60), ay+(by-ay)*t+rng.uniform(-60, 60), rng.uniform(1.6, 3.2),
                    "ff9cc8")

        def moon_pass(L_):
            cf = L_.ctx["far"]
            for pts, a, w in ((ridge_far, .55, 3), (ridge_near, .4, 2.2)):
                lit_ = [p for p in pts if 0 < p[0] < W]
                for k in range(0, len(lit_)-1):
                    (x0, y0), (x1, y1) = lit_[k], lit_[k+1]
                    if (x0 < 1420) == (y1 < y0) or abs(x0-1420) < 200:   # slopes facing the moon
                        stroke(cf, [(x0, y0+1.5), (x1, y1+1.5)], "d9e3ff", w, a)
            cf.save()
            cf.set_operator(cairo.OPERATOR_ADD)
            halo(cf, 1420, 520, 700, 260, "3a4a80", .35)
            cf.restore()
            cn = L_.ctx["near"]
            cn.save()
            cn.set_operator(cairo.OPERATOR_ADD)
            halo(cn, 380, 930, 190, 330, "ff7fb6", .55)       # the gate glows pink
            halo(cn, 380, 930, 90, 230, "ffd0e4", .6)
            halo(cn, 600, 1058, 160, 145, "ffc070", .55)
            cn.restore()
        L.post.append(moon_pass)


def cliff_face(c, pts, rng, col, bbox):
    """Rock wall: gradient, vertical facets (light/dark), crevices, short ledges with moss. Nothing crosses it fully."""
    x0, y0, x1, y1 = bbox
    c.new_path()
    smooth(c, pts, t=.5)
    c.set_source(hgrad(x0, x1, [(0, lite(col, .12)), (.5, col), (1, dark(col, .2))]))
    c.fill()
    c.save()
    c.new_path()
    smooth(c, pts, t=.5)
    c.clip()
    x = x0
    k = 0
    while x < x1:
        w_ = rng.uniform(30, 90)
        top = y0+rng.uniform(0, 60)
        poly(c, [(x, top), (x+w_*.6, top-10), (x+w_, top+20)] +
             [(x+w_+rng.uniform(-10, 10), top+(y1-top)*t) for t in (.3, .6, 1)] +
             [(x+rng.uniform(-10, 10), top+(y1-top)*t) for t in (1, .6, .3)])
        fill(c, lite(col, .25) if k % 2 else dark(col, .25), .32 if k % 2 else .3)
        if rng.random() < .55:
            cx = x+rng.uniform(0, w_)
            ys = rng.uniform(y0+40, y1-200)
            stroke(c, [(cx, ys)] + [(cx+rng.uniform(-8, 8), ys+j*rng.uniform(25, 45)) for j in range(1, 6)],
                   dark(col, .45), 2.2, .55)
        x += w_
        k += 1
    for _ in range(int((x1-x0)*(y1-y0)/9000)):
        lx, ly = rng.uniform(x0, x1), rng.uniform(y0+30, y1)
        lw = rng.uniform(30, 80)
        stroke(c, [(lx, ly), (lx+lw, ly+rng.uniform(-4, 4))], lite(col, .35), 2.5, .7)
        stroke(c, [(lx, ly+3), (lx+lw, ly+3)], dark(col, .4), 1.6, .5)
        if rng.random() < .4:
            for _k in range(int(lw/6)):
                circle(c, lx+rng.uniform(0, lw), ly-rng.uniform(0, 4), rng.uniform(2, 4), rng.choice(("7fb46a", "93c47a")))
    c.restore()
    c.new_path()
    smooth(c, pts, t=.5)
    src(c, dark(col, .5))
    c.set_line_width(3)
    c.stroke()


def _waterfall(L, o):
    rng = random.Random(21)
    sky(L, "93c9e8", "f5dcd8", "ffe9c8", 560, sun=(1900, 150, 46), tod=L.tod)
    c = L.ctx["far"]
    mountains(c, [(300, 200, 380), (900, 250, 360), (1500, 150, 420), (2100, 230, 400)], 560, "c2b3d6", "efe0e8", 3,
              snow=220, lit="fff0e6")
    mist(c, 540, 120, rng, "fcefee", .8)
    mountains(c, [(150, 430, 300), (650, 470, 280), (1800, 450, 320), (2300, 420, 300)], 680, "92b8b0", "d6e8dc", 33,
              rough=5, lit="e9f6e6")
    tree_band(c, lambda x: 620+10*math.sin(x*.012), -20, W+20, rng, 13, ("e8a8c0", "f2bfd0", "a6cfa6", "86ba92"), rows=2)
    c = L.ctx["mid"]
    # dark wet recess behind the fall (only between the two cliff faces)
    poly(c, [(940, 260), (1460, 260), (1480, 1100), (920, 1100)])
    c.set_source(vgrad(260, 1000, [(0, "56677a"), (1, "6f8496")]))
    c.fill()
    for side in (-1, 1):
        if side < 0:
            pts = [(-20, 600), (160, 560), (330, 530), (520, 470), (690, 420), (860, 330), (1000, 230), (1040, 600),
                   (1000, 1000), (900, 1160), (-20, 1160)]
            bb = (-20, 220, 1040, 1160)
        else:
            pts = [(2420, 620), (2250, 580), (2060, 540), (1860, 480), (1680, 430), (1530, 330), (1400, 230),
                   (1362, 600), (1400, 1000), (1500, 1160), (2420, 1160)]
            bb = (1360, 220, 2420, 1160)
        cliff_face(c, pts, rng, "aaa2bc" if side < 0 else "a39cb6", bb)
        c.save()
        c.new_path()
        smooth(c, pts, t=.5)
        c.clip()
        for _ in range(22):
            x = rng.uniform(bb[0]+20, bb[2]-20)
            y = rng.uniform(420, 960)
            for _k in range(20):
                circle(c, x+rng.gauss(0, 22), y+rng.gauss(0, 6), rng.uniform(3, 6), rng.choice(("7fb46a", "93c47a", "6aa35f")))
            if rng.random() < .5:
                for _k in range(5):
                    leaf(c, x, y, rng.uniform(26, 40), rng.uniform(-2.8, -.3), rng.choice(("7fb35d", "93c46a")))
        c.restore()
        for _ in range(7):
            x = rng.uniform(bb[0]+40, bb[2]-60)
            y = rng.uniform(640, 980)
            c.save()
            c.new_path()
            smooth(c, pts, t=.5)
            c.clip()
            c.new_path()
            smooth(c, [(x-70, y), (x-20, y-16), (x+50, y-12), (x+80, y+4), (x+20, y+14), (x-50, y+10)], t=.8)
            fill(c, "86bd72")
            for _k in range(14):
                circle(c, x+rng.uniform(-60, 70), y+rng.uniform(-14, 8), rng.uniform(3, 7), rng.choice(("7fb46a", "a8d68a", "93c47a")))
            c.restore()
            if rng.random() < .5:
                cherry(c, x, y, .32, seed=rng.randint(0, 999), depth=3)
        top = [p for p in pts if p[1] < 640]
        for _ in range(120):
            i = rng.randrange(len(top)-1)
            u = rng.random()
            x = top[i][0]*(1-u)+top[i+1][0]*u
            y = top[i][1]*(1-u)+top[i+1][1]*u
            circle(c, x, y+rng.uniform(-4, 14), rng.uniform(4, 8), rng.choice(("7fb46a", "93c47a", "a8d68a")))
        for k in range(7):
            i = rng.randrange(len(top)-1)
            vx, vy = top[i]
            vx += rng.uniform(-20, 20)
            vy += 10
            ln = rng.uniform(120, 340)
            vine = [(vx, vy), (vx+rng.uniform(-10, 10), vy+ln*.5), (vx+rng.uniform(-14, 14), vy+ln)]
            stroke(c, vine, "5b8d4f", 3, 1, True)
            for t in np.linspace(.1, 1, 6):
                lx = vine[0][0]*(1-t)+vine[2][0]*t
                leaf(c, lx, vy+ln*t, 16, rng.choice((-2.4, -.7)), "7fb35d")
    lip = [(960, 250), (1000, 206), (1200, 196), (1400, 206), (1440, 250), (1400, 232), (1200, 224), (1000, 232)]
    c.new_path()
    smooth(c, lip, t=.5)
    fill_out(c, "9d96b0", 2.5)
    for _ in range(60):
        circle(c, rng.uniform(970, 1430), rng.uniform(196, 214), rng.uniform(3, 6), rng.choice(("7fb46a", "93c47a")))
    waterfall(c, 1005, 1395, 222, 940, rng, spread=1.12, foam=1.0, streaks=1.3)
    cherry(L.ctx["mid"], 330, 538, 1.0, seed=4, lean=-.25)
    cherry(L.ctx["mid"], 2120, 562, .95, seed=6, lean=.3)
    cherry(L.ctx["mid"], 760, 392, .6, seed=8, lean=.1)
    cherry(L.ctx["mid"], 1700, 444, .55, seed=9, lean=-.1)
    for x, y in [(560, 466), (1880, 492)]:
        stone_lantern(L, "mid", x, y, .5)

    def pool_path(cc):
        smooth(cc, [(560, 960), (1200, 925), (1850, 960), (2000, 1100), (1900, 1380), (500, 1380), (420, 1100)], t=.8)
    reflect(L, "mid", pool_path, 935, ("sky", "far", "mid"), alpha=.55, wobble=6, tint="5fb3b4", tint_a=(.45, .7))
    c.save()
    c.new_path()
    pool_path(c)
    c.clip()
    for k in range(9):
        r = 260+k*95
        ellipse_path(c, 1200, 950, r, r*.2)
        src(c, "ffffff", .45-k*.04)
        c.set_line_width(2.5)
        c.stroke()
    ripples(c, rng, 220, (420, 960, 2000, 1350), a=.55, ln=(10, 50))
    c.restore()
    fr = 26
    for _ in range(70):
        circle(c, rng.uniform(960, 1440), 940+rng.uniform(-14, 22), rng.uniform(.4, 1.1)*fr, "ffffff", .95)
    for k, (x, y) in enumerate([(760, 1010), (1640, 1000), (1830, 1060), (600, 1080), (1520, 1180), (880, 1200)]):
        rock(c, x, y, rng.uniform(70, 120), rng.uniform(40, 60), rng, moss=.6)
        for _ in range(10):
            circle(c, x+rng.uniform(-60, 60), y+rng.uniform(-4, 4), rng.uniform(3, 7), "ffffff", .8)
    rx, ry = 1200, 1046
    tr = [(rx-160, ry+80), (rx-170, ry+20), (rx-150, ry-6), (rx+150, ry-6), (rx+172, ry+22), (rx+160, ry+84)]
    c.new_path()
    smooth(c, tr, t=.5)
    c.set_source(vgrad(ry, ry+90, [(0, "a69fb4"), (1, "7d7690")]))
    c.fill_preserve()
    src(c, "5d5774")
    c.set_line_width(3)
    c.stroke()
    oval(c, rx, ry, 158, 24, "cfc7d4", out=True, lw=2.5)
    oval(c, rx-30, ry-5, 90, 10, "e4ddea", .9)
    for _ in range(26):
        circle(c, rx+rng.uniform(-200, 200), ry+rng.uniform(70, 96), rng.uniform(4, 10), "ffffff", .9)
    for _ in range(40):
        a = rng.uniform(.1, math.pi-.1)
        circle(c, rx+math.cos(a)*150, ry+math.sin(a)*20, rng.uniform(2, 4), rng.choice(("7fb46a", "93c47a")))
    for x, y, w in [(470, 1000, 90), (430, 1080, 70), (1960, 1010, 90), (2010, 1090, 80), (900, 950, 60), (1520, 952, 60)]:
        rock(c, x, y, w, w*.5, rng, moss=.8)
    for x in (380, 2050, 1950, 520):
        for j in range(7):
            leaf(c, x, 1000, rng.uniform(50, 80), -math.pi/2+(j-3)*.35, rng.choice(("6ba154", "7fb35d")), .18)
    petals(c, rng, 90, (420, 960, 2000, 1350), size=(3, 6), flat=True)

    # v2 (placement): the banks people stand on are in MID (v1: near → Hana's feet sunk behind the bank, read as
    # standing in the pond); near keeps the front rocks, the lantern, the branch and the falling petals
    cn = L.ctx["near"]
    c = L.ctx["mid"]
    for side in (-1, 1):
        pts = ([(-20, 1110), (300, 1130), (600, 1160), (740, 1220), (790, 1362), (-20, 1362)] if side < 0 else
               [(2420, 1112), (2100, 1132), (1800, 1162), (1680, 1220), (1640, 1362), (2420, 1362)])
        c.new_path()
        smooth(c, pts, t=.5)
        c.set_source(vgrad(1110, 1350, [(0, "8fca7f"), (1, "62a062")]))
        c.fill_preserve()
        src(c, "4e8452")
        c.set_line_width(3)
        c.stroke()
    for x, y, w in [(700, 1300, 150), (620, 1210, 90), (1720, 1300, 160), (1790, 1205, 80), (60, 1330, 90),
                    (2330, 1330, 100)]:
        rock(cn if y >= 1290 else c, x, y, w, w*.55, rng, moss=.7)
    rock(c, 250, 1122, 170, 70, rng, moss=.5)
    stone_lantern(L, "near", 2180, 1180, .95)
    for _ in range(140):
        x = rng.choice((rng.uniform(0, 720), rng.uniform(1680, 2400)))
        tuft(c, x, rng.uniform(1160, 1350), 1.5, rng)
    for k in range(6):
        x = rng.choice((rng.uniform(30, 600), rng.uniform(1800, 2380)))
        y = rng.uniform(1200, 1340)
        for j in range(7):
            leaf(c, x, y, rng.uniform(50, 80), -math.pi/2+(j-3)*.35, rng.choice(("6ba154", "7fb35d")), .18)
    flowers(c, rng, [(rng.choice((rng.uniform(0, 650), rng.uniform(1750, 2400))), rng.uniform(1170, 1350))
                     for _ in range(80)], 1.6)
    blossom_branch(cn, 2440, 30, math.radians(200), 760, 1.0, seed=13)
    petals(cn, rng, 110, (0, 0, W, 1200), size=(4, 10))


def _lake(L, o):
    rng = random.Random(31)
    sky(L, "8cc2e6", "f8d9d6", "ffe8c6", 770, sun=(1650, 380, 50), tod=L.tod,
        clouds=[(500, 200, 380, 0), (1150, 130, 260, 0)], moon=(1650, 300))
    c = L.ctx["far"]
    mountains(c, [(250, 300, 420), (800, 380, 380), (1350, 270, 430), (1980, 330, 420)], 700, "c4b2d6", "efdde6", 4,
              snow=330, lit="fff0e6")
    mist(c, 680, 100, rng, "fcefee", .8)
    mountains(c, [(120, 560, 300), (560, 520, 320), (1000, 600, 260), (1600, 540, 330), (2250, 580, 300)], 770,
              "92b8b0", "d6e8dc", 5, rough=5, lit="e9f6e6")
    if L.tod == "day":
        god_rays(c, 1650, 380, [75, 92, 108, 124], 5, 650, a=.15)
    small_cherries(c, rng, [(rng.uniform(0, W), 752) for _ in range(9)], s=(.14, .22), tones=PINK_FAR)
    tree_band(c, lambda x: 750+5*math.sin(x*.004), -20, W+20, rng, 15, ("e3b3c6", "edc5d4", "a9cdb3", "93bfa0"), rows=2, dens=.7)
    for x, y in [(2060, 640), (2130, 600), (2190, 560)]:
        float_stone(c, x, y, 30, rng, roots=False, grass=False)
    mist(c, 760, 50, rng, "fdf3ef", .7)
    c = L.ctx["mid"]

    def water(cc):
        cc.rectangle(-10, 762, W+20, H-750)
    reflect(L, "mid", water, 762, ("sky", "far"), alpha=.8, wobble=4, tint="86c3d0", tint_a=(.15, .55))
    mist(c, 790, 60, rng, "fdf3ef", .55)
    for _ in range(30):
        x = rng.gauss(1650, 50)
        ripples(c, rng, 1, (x-12, 770, x+12, 1100), col="fff6dc", a=.9, ln=(20, 60))
    ripples(c, rng, 420, (0, 770, W, H), a=.55, ln=(10, 70))
    ripples(c, rng, 200, (0, 800, W, H), col="5d9fb0", a=.35, ln=(20, 80))
    for (cx, cy, n) in [(250, 930, 9), (2100, 900, 10), (1900, 1300, 6), (980, 860, 5), (2280, 1180, 6)]:
        for _ in range(n):
            y = cy+rng.uniform(-40, 40)
            lily(c, cx+rng.uniform(-140, 140), y, 10+(y-760)*.09, rng, rng.random() < .35)
    petals(c, rng, 160, (0, 800, W, H), size=(3, 7), flat=True)
    # pier
    pier = [(-20, 1160), (590, 1112), (612, 1140), (-20, 1240)]
    for px in (80, 250, 420, 570):
        t = px/600
        y = 1160-48*t+(1240-80*t-(1160-48*t))
        I_box(c, px-9, 1150-40*t, 18, 100+40*(1-t), "7a5642", 3, 2)
    poly(c, pier)
    fill_out(c, "c99666", 3, "7a5642")
    for k in range(1, 12):
        t = k/12
        stroke(c, [(-20+610*t, 1160-48*t), (-20+632*t, 1240-100*t)], "9d6e4e", 2, .9)
    stone_lantern(L, "mid", 590, 1128, .55)
    for x in (2140, 2250):
        pass
    c = L.ctx["near"]
    shore = [(-20, 1210), (160, 1240), (360, 1290), (460, 1362), (-20, 1362)]
    c.new_path()
    smooth(c, shore, t=.5)
    c.set_source(vgrad(1200, 1350, [(0, "8fca7f"), (1, "62a062")]))
    c.fill_preserve()
    src(c, "4e8452")
    c.set_line_width(3)
    c.stroke()
    rock(c, 380, 1330, 120, 60, rng, moss=.7)
    rock(c, 60, 1250, 80, 40, rng, moss=.7)
    cherry(c, 110, 1280, 1.3, seed=17, lean=-.18, spread=1.2, ln0=210, bloom=1.35, depth=5)
    for _ in range(50):
        tuft(c, rng.uniform(0, 420), rng.uniform(1230, 1350), 1.5, rng)
    flowers(c, rng, [(rng.uniform(0, 380), rng.uniform(1250, 1350)) for _ in range(30)], 1.6)
    for k in range(40):
        x = rng.uniform(2080, 2420)
        y = H+10
        h_ = rng.uniform(140, 300)
        stroke(c, [(x, y), (x+rng.uniform(-30, 10), y-h_*.5), (x+rng.uniform(-50, 0), y-h_)],
               rng.choice(("6ba154", "7fb35d", "5c9a63")), rng.uniform(4, 7), 1, True)
    for k in range(6):
        x, y = rng.uniform(2120, 2380), rng.uniform(1100, 1200)
        for j in range(3):
            petal(c, x+math.cos(j*2.1)*9, y+math.sin(j*2.1)*6, 11, j*2.1, "b49ae0")
        circle(c, x, y, 4, "ffe08a")
    petals(c, rng, 70, (0, 0, W, 1100), size=(4, 9))


def _floating_steps(L, o):
    rng = random.Random(41)
    sky(L, "9ccbe8", "f8dcd8", "ffe8c8", 700, sun=(560, 300, 48), tod=L.tod, clouds=[(1500, 180, 420, 0), (2150, 280, 300, 0)])
    c = L.ctx["far"]
    mountains(c, [(200, 360, 380), (700, 300, 400), (1300, 380, 400), (1900, 280, 460)], 640, "c6b5d8", "efdfe8", 6,
              snow=280, lit="fff0e6", side=1)
    mist(c, 620, 120, rng, "fcefee", .85)
    for (px, base, w_, h_) in [(120, 900, 260, 300), (2280, 880, 300, 360)]:
        mountains(c, [(px, base-h_, w_)], base, "a3c2bb", "eaf1ec", rng.randint(0, 99), facet=.2, outline=.25)
    for x, y, s in [(1500, 560, 24), (1620, 610, 18), (300, 620, 20), (1960, 520, 30)]:
        float_stone(c, x, y, s*2, rng, roots=False, grass=False)
    c.rectangle(-10, 560, W+20, H)
    c.set_source(vgrad(560, H, [(0, "fdf1f0", 0), (.35, "fdf1f0", .85), (1, "fbe9ee", 1)]))
    c.fill()
    for _ in range(26):
        halo(c, rng.uniform(-100, W+100), rng.uniform(700, 1350), rng.uniform(220, 420), rng.uniform(60, 120), "ffffff", .5)
    for _ in range(10):
        cloud(c, rng.uniform(0, W), rng.uniform(950, 1400), rng.uniform(300, 560), rng, "fff8f8", "f6e6ed", flat=False)
    if L.tod == "day":
        god_rays(c, 560, 300, [20, 38, 55, 72, 88], 5, 1400, a=.14)
    c = L.ctx["mid"]
    # thin waterfall dropping from the right cliff into the mist
    waterfall(c, 2240, 2262, 560, 1040, rng, spread=1.5, foam=0, streaks=1, fade=(820, "fdf1f0"))
    for i, (x, y) in enumerate(STEPS_FLOAT):
        w_ = (300, 250, 280, 240, 270, 230, 260)[i]
        if i == 3:
            waterfall(c, x+w_*.18, x+w_*.18+12, y+w_*.1, y+w_*.5+220, rng, spread=1.8, foam=0, streaks=.6,
                      fade=(y+w_*.5+40, "fdf1f0"))
        float_stone(c, x, y, w_, random.Random(100+i), depth=w_*rng.uniform(.42, .6))
    stone_lantern(L, "mid", 2010+88, 604+14, .62)
    for x, y in STEPS_FLOAT[:6]:
        petals(c, rng, 9, (x-110, y-6, x+110, y+20), size=(3, 6), flat=True)
    c = L.ctx["near"]
    blossom_branch(c, -40, 90, math.radians(-14), 820, 1.05, seed=51)
    blossom_branch(c, 2450, 1330, math.radians(165), 520, .9, seed=52)
    petals(c, rng, 160, (0, 0, W, H), size=(4, 11))


def _bamboo(L, o):
    rng = random.Random(51)
    c = L.ctx["sky"]
    if L.tod == "night":
        sky(L, "", "", "", 1000, tod="night", moon=(1600, 180))
    else:
        c.rectangle(0, 0, W, H)
        c.set_source(vgrad(0, 1000, [(0, "fff4d8"), (.6, "eaf2d2"), (1, "dfeccc")]))
        c.fill()
        halo(c, 1900, -60, 900, 700, "fff6dc", .8)
    c = L.ctx["far"]
    # depth layer 1: faint far grove
    for k in range(130):
        x = rng.uniform(-20, W+20)
        if 1100 < x < 1340 and rng.random() < .8:
            continue
        bamboo(c, x, 990+rng.uniform(-8, 8), -20, rng.uniform(4, 7), rng.choice(("e4ecd4", "dce7cb", "e9efdc")), rng,
               lean=rng.uniform(-14, 14), leaves=.4, outline=False)
    mist(c, 820, 520, rng, "fbf7e6", .75, puffs=18)
    cherry(c, 1230, 1010, .55, seed=61, tones=PINK_FAR, trunk="9b7b80")
    # depth layer 2: middle grove, a little greener
    for k in range(80):
        x = rng.uniform(-20, W+20)
        if 1020 < x < 1420 and rng.random() < .85:
            continue
        bamboo(c, x, 1004+rng.uniform(-8, 8), -20, rng.uniform(8, 13), rng.choice(("c6dbb1", "bdd5a6", "cfe1bd")), rng,
               lean=rng.uniform(-20, 20), leaves=.6, outline=False)
    mist(c, 930, 300, rng, "fbf7e6", .65)
    c = L.ctx["mid"]
    for k in range(50):
        x = rng.uniform(-20, W+20)
        if 900 < x < 1520:
            continue
        bamboo(c, x, 1012+rng.uniform(-6, 6), -20, rng.uniform(12, 20), rng.choice(("a9cc8c", "9ec383", "b3d397")), rng,
               lean=rng.uniform(-25, 25), leaves=.8)
    gpts = [(x, 996+14*math.sin(x*.004+1)+8*math.sin(x*.013)) for x in range(-20, W+40, 40)]
    c.new_path()
    c.move_to(-20, H+10)
    for p in gpts:
        c.line_to(*p)
    c.line_to(W+20, H+10)
    c.close_path()
    c.set_source(vgrad(980, H, [(0, "c3dba6"), (.3, "9cc77f"), (1, "72a660")]))
    c.fill()
    mist(c, 1000, 110, rng, "f6f4dc", .75)
    if L.tod == "day":
        god_rays(c, 1900, -80, [112, 119, 127, 136, 146], 2.0, 1700, "fff6d0", .3)
        halo(c, 1200, 1135, 420, 80, "fff1b8", .6)
        halo(c, 1200, 1128, 170, 40, "fffbe6", .7)
    # stone path: from the front edge, winding into the clearing and on into the grove
    path = [(1222, 1004), (1238, 1016), (1222, 1032), (1246, 1052), (1268, 1078), (1272, 1106),
            (1150, 1172), (1060, 1206), (1080, 1248), (1010, 1290), (960, 1342)]
    for k, (px, py) in enumerate(path):
        t = (py-1000)/350
        w_ = 26+t*120
        halo(c, px+3, py+4, w_*.6, w_*.12, "3b5a40", .25)
        oval(c, px, py, w_/2, w_*.17, "cfc6c4", out=True, lw=1.4+t, rot=rng.uniform(-.12, .12))
        oval(c, px-w_*.1, py-w_*.04, w_*.28, w_*.07, lite("cfc6c4", .45), .85)
        if t > .3:
            for _k in range(int(w_/14)):
                circle(c, px+rng.uniform(-w_*.5, w_*.5), py+w_*.15+rng.uniform(-2, 3), rng.uniform(2, 4), "7fb46a")
    for x, y in [(1150, 1060), (1250, 1080), (1300, 1050)]:
        rock(c, x, y, 24, 12, rng, shadow=False)
    sx, sy = MARKS["bamboo"]["shoot"]
    for k in range(10):
        a = k*TAU/10
        rock(c, sx+math.cos(a)*58, sy+math.sin(a)*14+4, 22, 13, rng, moss=0, shadow=False)
    oval(c, sx, sy+2, 40, 9, "8a6a52", .9)
    sh = [(sx-22, sy), (sx-14, sy-60), (sx-4, sy-104), (sx+3, sy-112), (sx+12, sy-66), (sx+22, sy)]
    c.new_path()
    smooth(c, sh, t=.6)
    c.set_source(hgrad(sx-22, sx+22, [(0, "c7d77e"), (.5, "a7c262"), (1, "7d9b49")]))
    c.fill_preserve()
    src(c, "5b7638")
    c.set_line_width(2.5)
    c.stroke()
    for k, yy in enumerate((sy-12, sy-40, sy-66, sy-88)):
        wk = 24-k*5
        for sg in (-1, 1):
            c.new_path()
            c.move_to(sx+sg*wk, yy+6)
            c.curve_to(sx+sg*wk*.9, yy-14, sx+sg*wk*.3, yy-26, sx-sg*2, yy-30+k*3)
            c.curve_to(sx+sg*wk*.2, yy-12, sx+sg*wk*.5, yy, sx+sg*wk*.2, yy+8)
            c.close_path()
            fill_out(c, ("c9a86a", "b99a5c")[(k+(sg > 0)) % 2], 1.8, "7a6a3e")
    leaf(c, sx+3, sy-110, 26, -1.2, "93c46a")
    leaf(c, sx+2, sy-110, 22, -2.1, "7fb35d")
    for k in range(34):
        x = rng.choice((rng.uniform(-20, 840), rng.uniform(1580, 2420)))
        base = 1060+rng.uniform(0, 70)
        bamboo(c, x, base, -40, rng.uniform(26, 44), rng.choice(("7fb35d", "8fbf6a", "6ea852", "98c36f")), rng,
               lean=rng.uniform(-30, 30))
        halo(c, x, base+2, 40, 8, "2f4637", .35)
    for _ in range(80):
        x = rng.uniform(0, W)
        tuft(c, x, rng.uniform(1060, 1350), 1.2, rng)
    for _ in range(200):
        leaf(c, rng.uniform(0, W), rng.uniform(1060, 1350), rng.uniform(14, 24), rng.uniform(0, TAU),
             rng.choice(("c9b56e", "b6c86e", "a8c070", "d8c27c")), .2, .9)
    for x, y, w in [(560, 1180, 110), (1830, 1200, 130), (420, 1300, 80), (2000, 1310, 70)]:
        rock(c, x, y, w, w*.55, rng, moss=.8)
    # stone basin with a bamboo spout
    bx_, by_ = 1720, 1230
    rock(c, bx_, by_, 150, 80, rng, "b3abbd", moss=.6)
    oval(c, bx_, by_-74, 56, 12, "6fb3c0", out=True, lw=2)
    oval(c, bx_-12, by_-77, 26, 4, "bfe6ee", .9)
    for xx in (bx_+76, bx_+104):
        I_box(c, xx-5, by_-150, 10, 150, "a7c262", 3, 1.6)
    stroke(c, [(bx_+118, by_-130), (bx_+30, by_-104)], "a7c262", 12)
    stroke(c, [(bx_+118, by_-130), (bx_+30, by_-104)], "c7d77e", 4, .8)
    stroke(c, [(bx_+32, by_-100), (bx_+26, by_-80)], "bfe6ee", 4, .9)
    # bundle of cut bamboo poles leaning on a stalk
    for k in range(6):
        stroke(c, [(330+k*12, 1185), (430+k*7, 760+k*6)], ("a7c262", "b8c977", "98b556")[k % 3], 13)
        stroke(c, [(330+k*12, 1185), (430+k*7, 760+k*6)], dark("a7c262", .35), 1.5, .6)
    stroke(c, [(345, 1060), (430, 1040)], "9a6b45", 4)
    halo(c, 380, 1188, 90, 12, "2f4637", .35)
    for x in (560, 1580, 980, 1880, 300):
        for j in range(7):
            leaf(c, x, 1200 if x != 980 else 1300, rng.uniform(50, 80), -math.pi/2+(j-3)*.33, rng.choice(("6ba154", "7fb35d")), .18)
    for _ in range(14):
        x, y = rng.uniform(100, 2300), rng.uniform(1120, 1340)
        c.new_path()
        smooth(c, [(x-60, y), (x-20, y-10), (x+50, y-8), (x+70, y+4), (x, y+10)], t=.8)
        fill(c, "86bd72", .9)
        for _k in range(10):
            circle(c, x+rng.uniform(-50, 60), y+rng.uniform(-8, 6), rng.uniform(2.5, 5), rng.choice(("7fb46a", "a8d68a")))
    stone_lantern(L, "mid", 700, 1150, .9)
    petals(c, rng, 60, (700, 1060, 1700, 1350), size=(3, 6), flat=True)
    c = L.ctx["near"]
    for k in range(420):
        x = rng.uniform(-40, W+40)
        y = rng.uniform(-30, 120+80*math.cos((x-1200)/700))
        leaf(c, x, y, rng.uniform(40, 80), rng.uniform(.6, 2.5), rng.choice(("6ba154", "7fb35d", "93c46a", "5c9a4a")), .2)
    for x, w in [(70, 92), (210, 70), (2220, 84), (2350, 100)]:
        bamboo(c, x, H+20, -60, w, rng.choice(("6ea852", "7fb35d")), rng, lean=rng.uniform(-10, 10), leaves=1.6)
    for k in range(40):
        leaf(c, rng.uniform(300, 2100), rng.uniform(100, 1000), rng.uniform(16, 26), rng.uniform(0, TAU),
             rng.choice(("93c46a", "b6c86e")))
    petals(c, rng, 30, (500, 100, 1900, 1000), size=(4, 8))
    if L.tod == "day":
        sx_, sy_ = MARKS["bamboo"]["shoot"]

        def shaft(cc):
            poly(cc, [(1330, -40), (1480, -40), (sx_+95, sy_+20), (sx_-75, sy_+20)])
            g = cairo.LinearGradient(0, 0, 0, sy_)
            g.add_color_stop_rgba(0, *rgb("fff6d2"), .08)
            g.add_color_stop_rgba(.5, *rgb("fff6d2"), .28)
            g.add_color_stop_rgba(1, *rgb("fff6d2"), .36)
            cc.set_source(g)
            cc.fill()
        soft(c, shaft, 26)
        for _ in range(70):
            t = rng.random()
            x = 1400+(sx_-1400)*t+rng.uniform(-60, 60)*(.4+t)
            y = -40+(sy_+40)*t
            circle(c, x, y, rng.uniform(1, 2.4), "fffbe8", rng.uniform(.4, .9))
    if L.tod == "night":
        for _ in range(50):
            L.spark("mid", rng.uniform(700, 1700), rng.uniform(700, 1150), 1.8, "fff0a0")


def _dojo_hut(L, o):
    rng = random.Random(61)
    c = L.ctx["far"]
    wall_bot = 900
    c.rectangle(0, 0, W, wall_bot)
    c.set_source(vgrad(0, wall_bot, [(0, "a8775a"), (.18, "d6a77b"), (1, "e2b78c")]))
    c.fill()
    for x in range(110, 1550, 46):
        stroke(c, [(x, 160), (x, wall_bot)], "c69568", 2, .7)
        for _ in range(3):
            y = rng.uniform(200, 880)
            stroke(c, [(x+8, y), (x+14, y+rng.uniform(16, 40))], "c08d61", 1.5, .5)
    vp = (1200, 560)
    c.new_path()
    c.rectangle(0, wall_bot, W, H-wall_bot)
    c.set_source(vgrad(wall_bot, H, [(0, "c48a5b"), (1, "a8703f")]))
    c.fill()
    xs = list(range(-3000, 5600, 150))
    for i in range(len(xs)-1):
        def at(xb):
            t = (wall_bot-vp[1])/(H-vp[1])
            return vp[0]+(xb-vp[0])*t
        poly(c, [(at(xs[i]), wall_bot), (at(xs[i+1]), wall_bot), (xs[i+1], H), (xs[i], H)])
        fill(c, ("c48a5b", "bb8152", "c99363")[i % 3], .9)
        stroke(c, [(at(xs[i]), wall_bot), (xs[i], H)], "8e5c38", 2, .7)
    for k in range(5):
        y = wall_bot+(H-wall_bot)*((k+1)/6)**1.4
        for i in range(len(xs)-1):
            if rng.random() < .3:
                t = (y-vp[1])/(H-vp[1])
                xa = vp[0]+(xs[i]-vp[0])*t
                xb = vp[0]+(xs[i+1]-vp[0])*t
                stroke(c, [(xa, y), (xb, y)], "8e5c38", 1.6, .6)
    for i in range(len(xs)-1):
        if rng.random() < .5:
            t = .7
            stroke(c, [(vp[0]+(xs[i]-vp[0])*t+40, vp[1]+(H-vp[1])*t), (vp[0]+(xs[i]-vp[0])*.9+50, vp[1]+(H-vp[1])*.9)],
                   "dba476", 2.5, .5)
    I_box(c, -10, wall_bot-14, W+20, 24, "7d5238", 2)
    # paper panels right
    I_box(c, 1560, 160, 760, 740, "fbefd8", 0)
    for x in range(1560, 2321, 95):
        stroke(c, [(x, 160), (x, wall_bot)], "a77650", 4)
    for y in range(160, wall_bot, 92):
        stroke(c, [(1560, y), (2320, y)], "a77650", 3)
    # open sliding door (left of the round window): bright garden outside
    dx0, dx1, dy0 = 1582, 1700, 330
    c.rectangle(dx0, dy0, dx1-dx0, wall_bot-dy0)
    if L.tod == "day":
        c.set_source(vgrad(dy0, wall_bot, [(0, "a9d4ec"), (.45, "fde3e6"), (.62, "b9dca6"), (1, "8fc283")]))
    else:
        c.set_source(vgrad(dy0, wall_bot, [(0, "1a2452"), (.6, "39457a"), (1, "2f4a52")]))
    c.fill()
    c.save()
    c.rectangle(dx0, dy0, dx1-dx0, wall_bot-dy0)
    c.clip()
    halo(c, 1640, 560, 120, 90, "ffc4d6", .8)
    for k in range(40):
        circle(c, rng.uniform(dx0+10, dx1), rng.uniform(500, 620), rng.uniform(8, 16), rng.choice(("f7abc6", "ffcfde", "ea8db0")))
    stroke(c, [(1650, 760), (1645, 640), (1630, 580)], TRUNK, 9)
    stone_path(c, [(1640, 860), (1615, 820), (1650, 790)], rng, size=(30, 44))
    if L.tod == "day":
        halo(c, 1641, 700, 140, 260, "fff6dc", .55)
    c.restore()
    I_box(c, dx0-10, dy0-16, dx1-dx0+20, 18, "8e5f45", 3)
    I_box(c, dx1-4, dy0, 12, wall_bot-dy0, "8e5f45", 2)
    I_box(c, dx0-14, dy0, 14, wall_bot-dy0, "8e5f45", 2)
    wx, wy, wr = MARKS["dojo_hut"]["window"]
    c.save()
    c.new_path()
    c.arc(wx, wy, wr, 0, TAU)
    c.clip()
    c.rectangle(wx-wr, wy-wr, wr*2, wr*2)
    c.set_source(vgrad(wy-wr, wy+wr, [(0, "8ec3e4"), (.6, "f6d6d8"), (1, "ffe6c2")]) if L.tod == "day" else
                 vgrad(wy-wr, wy+wr, [(0, "151f4a"), (1, "3c4578")]))
    c.fill()
    vr = random.Random(5)
    if L.tod == "day":
        halo(c, wx+90, wy-60, 160, 140, "fff3d0", .7)
    c.save()
    c.translate(wx-wr, wy-wr)
    c.scale(wr*2/W, wr*2/W)
    mountains(c, [(500, 300, 520), (1350, 160, 620), (2100, 360, 520)], 1150, "c4b2d6", "efdde6", 9, snow=500,
              outline=0, rocks=False)
    mist(c, 1120, 200, vr, "fcefee", .9)
    mountains(c, [(250, 950, 520), (1050, 1050, 480), (1900, 900, 560)], 1500, "92b8b0", "d6e8dc", 10, outline=0,
              rocks=False)
    tree_band(c, lambda x: 1460, -20, W+20, vr, 40, ("e8a8c0", "f2bfd0", "a6cfa6", "86ba92"), rows=2)
    c.rectangle(-10, 1560, W+20, 900)
    c.set_source(vgrad(1560, 2400, [(0, "9fd3dc"), (1, "7fbccb")]))
    c.fill()
    for _ in range(80):
        x, y = vr.uniform(0, W), vr.uniform(1600, 2400)
        stroke(c, [(x-40, y), (x+40, y)], "ffffff", 8, .6)
    c.restore()
    blossom_branch(c, wx+wr+30, wy-wr*.75, math.radians(196), wr*1.1, .6, seed=73)
    c.restore()
    c.new_path()
    c.arc(wx, wy, wr+14, 0, TAU)
    c.arc_negative(wx, wy, wr, TAU, 0)
    fill_out(c, "8e5f45", 2.5)
    L.light("far", wx, wy, 420, "ffe9b8", .5)
    # posts and beams
    for x, w in [(60, 56), (1530, 50), (2310, 56)]:
        I_box(c, x, 120, w, wall_bot-110, "8e5f45", 3)
    I_box(c, -10, 120, W+20, 48, "8e5f45", 3)
    c.rectangle(0, 0, W, 120)
    c.set_source(vgrad(0, 120, [(0, "5d3f30"), (1, "7a5440")]))
    c.fill()
    for x in range(-40, W, 200):
        I_box(c, x, 0, 70, 120, "6d4a38", 3)
        stroke(c, [(x+6, 100), (x+64, 100)], "4e3428", 3, .6)
    for k in range(9):
        y_ = 128+k*4.5
        stroke(c, [(rng.uniform(-10, 600), y_), (rng.uniform(800, 2400), y_+rng.uniform(-1, 1))], "7a5040", 1.4, .45)
    for px_, sg in [(88, 1), (1555, -1), (1555, 1), (2338, -1)]:     # knee braces post -> beam
        poly(c, [(px_+sg*20, 168), (px_+sg*120, 168), (px_+sg*20, 268)])
        c.new_path()
        poly(c, [(px_+sg*20, 168), (px_+sg*120, 168), (px_+sg*110, 180), (px_+sg*20, 255)])
        fill_out(c, "8e5f45", 2.5)
    # robe wall: 4 peg rails x 26 pegs, 100 pale-pink robes hanging (4 empty pegs)
    x0, x1 = 140, 1500
    count = 0
    golds = {(0, 6), (1, 19), (2, 3), (3, 14), (1, 9)}
    for r_i, ry_ in enumerate((200, 368, 536, 704)):
        I_box(c, x0-30, ry_-34, x1-x0+60, 16, "7d5238", 3)
        stroke(c, [(x0-26, ry_-30), (x1+26, ry_-30)], "a8775a", 2, .7)
        order = list(range(26))
        for k in order:
            px = x0+10+k*(x1-x0-20)/25+(r_i % 2)*8
            if count < 100 and not (r_i == 2 and k in (11, 17)) and not (r_i == 3 and k in (4, 20)):
                hanging_robe(c, px, ry_-20, 66, 152+rng.uniform(-6, 6), rng, ang=rng.uniform(-.05, .05),
                             gold=(r_i, k) in golds)
                count += 1
            else:
                stroke(c, [(px, ry_-30), (px, ry_-20)], "6d4a38", 5)
                circle(c, px, ry_-20, 6, "6d4a38")
                circle(c, px-1, ry_-21, 2.5, "a77a58")
    MARKS["dojo_hut"]["robe_count"] = count
    # shelf + bonsai + scroll
    halo(c, 1430, 900, 80, 10, "3b2a20", .35)
    I_box(c, 1370, 820, 120, 80, "8e5f45", 4)
    I_box(c, 1390, 795, 80, 28, "5f7a8a", 6)
    cherry(c, 1430, 798, .34, seed=72, lean=.25, depth=3)
    c = L.ctx["mid"]
    # window light on floor
    # woven training mat
    mat = [(641, 1090), (1429, 1090), (1520, 1300), (420, 1300)]
    halo(c, 970, 1300, 600, 30, "3b2a20", .25)
    poly(c, mat)
    fill_out(c, "dcc58e", 3, "9a7a3a")
    for k in range(1, 14):
        t = k/14
        stroke(c, [(641+788*t, 1090), (420+1100*t, 1300)], "c4ab70", 2, .8)
    for t in (.33, .66):
        stroke(c, [(641-221*t, 1090+210*t), (1429+91*t, 1090+210*t)], "c4ab70", 2, .8)
    I_box(c, 410, 1296, 1120, 12, "b89a5c", 3, 2)
    shaft_polys = [[(wx-wr*.7+k*90, wy+wr*.5), (wx-wr*.45+k*90, wy+wr*.8), (wx-620+k*170, H), (wx-900+k*170, H)]
                   for k in range(4)] + [[(1590, 400), (1700, 420), (1500, H), (1180, H)]]
    if L.tod == "day":
        def shafts(cc):
            for k, sp in enumerate(shaft_polys):
                poly(cc, sp)
                g = cairo.LinearGradient(sp[0][0], sp[0][1], sp[3][0], H)
                g.add_color_stop_rgba(0, *rgb("fff0c4"), .5 if k < 4 else .4)
                g.add_color_stop_rgba(.75, *rgb("fff0c4"), .22)
                g.add_color_stop_rgba(1, *rgb("fff0c4"), .05)
                cc.set_source(g)
                cc.fill()
            halo(cc, 1350, 1200, 460, 100, "fff0c0", .4)
            for k in range(4):
                halo(cc, wx-760+k*170, 1290, 170, 40, "fff4cf", .45)
            halo(cc, 1340, 1300, 170, 40, "fff4cf", .4)
        soft(c, shafts, 20)
    petals(c, rng, 30, (1300, 920, 2300, 1340), size=(4, 7), flat=True)
    # broom
    bx, by = 1630, 1150
    stroke(c, [(bx-5, by-330), (bx+40, by-20)], "9a6b45", 9)
    poly(c, [(bx+18, by-60), (bx+62, by-62), (bx+100, by+4), (bx+10, by+6)])
    fill_out(c, "e3c071", 2.5, "9a7a3a")
    for k in range(9):
        stroke(c, [(bx+25+k*6, by-50), (bx+18+k*10, by+4)], "b8913f", 1.6)
    stroke(c, [(bx+14, by-54), (bx+66, by-54)], "c0504d", 5)
    # bucket
    I_box(c, 1720, 1100, 70, 70, "b98a5e", 10)
    stroke(c, [(1722, 1125), (1788, 1125)], "5d3f30", 3)
    stroke(c, [(1722, 1155), (1788, 1155)], "5d3f30", 3)
    # chest with folded robes + sash
    I_box(c, 200, 840, 320, 90, "a46e48", 6)
    stroke(c, [(200, 870), (520, 870)], "6d4a38", 2.5)
    I_box(c, 240, 806, 120, 36, "f7d5de", 6)
    I_box(c, 250, 778, 110, 30, "f3c6d4", 6)
    I_box(c, 380, 814, 110, 20, "e9b44c", 6)
    # low table + tea set + cushions
    for sx_ in (MARKS["dojo_hut"]["seats"]["hana_cushion"][0], MARKS["dojo_hut"]["seats"]["guest_cushion"][0]):
        halo(c, sx_, 1228, 110, 16, "3b2a20", .35)
        oval(c, sx_, 1212, 96, 24, "6f8fa3", out=True)
        oval(c, sx_, 1206, 80, 16, "86a6b9")
        circle(c, sx_, 1206, 5, "4f6a7d")
    halo(c, 1970, 1220, 150, 14, "3b2a20", .4)
    for lx in (1880, 2060):
        I_box(c, lx-8, 1120, 16, 100, "7a5040", 3)
    I_box(c, 1850, 1100, 240, 24, "a46e48", 6)
    oval(c, 1940, 1080, 34, 24, "6c9a8b", out=True)
    I_box(c, 1925, 1048, 30, 10, "6c9a8b", 3)
    stroke(c, [(1906, 1070), (1885, 1056)], "6c9a8b", 6)
    stroke(c, [(1915, 1052), (1940, 1036), (1965, 1052)], "5a3a2a", 3, 1, True)
    for cx_ in (2000, 2040):
        I_box(c, cx_-11, 1082, 22, 18, "f3efe6", 5, 2)
    # stand lantern (andon)
    I_box(c, 2210, 1000, 90, 150, "fff0d2", 4)
    for xx in (2210, 2300):
        stroke(c, [(xx, 990), (xx, 1176)], "6d4a38", 6)
    stroke(c, [(2210, 1075), (2300, 1075)], "6d4a38", 3)
    L.light("mid", 2255, 1075, 260)
    # practice staff rack
    for k in range(3):
        stroke(c, [(1520+k*18, 1150), (1500+k*22, 820)], "b07a4c", 7)
    I_box(c, 1490, 1135, 90, 18, "6d4a38", 4)
    c = L.ctx["near"]
    lx, ly = 1200, 120
    stroke(c, [(lx, 0), (lx, ly)], "3b2a20", 3)
    I_box(c, lx-22, ly, 44, 12, "5d3f30", 3)
    ellipse_path(c, lx, ly+70, 50, 62)
    fill_out(c, "f6e2bc", 2.5, "a77650")
    for k in range(-2, 3):
        ellipse_path(c, lx, ly+70, abs(k)*20+.5, 62)
        src(c, "d8b78c", .8)
        c.set_line_width(1.5)
        c.stroke()
    I_box(c, lx-22, ly+128, 44, 12, "5d3f30", 3)
    L.light("near", lx, ly+70, 330)
    I_box(c, -40, 0, W+80, 40, "4e3428", 0)
    petals(c, rng, 14, (1600, 900, 2300, 1300), size=(4, 7), flat=True)
    if L.tod == "day":                                   # dust specks drifting in the light shafts
        for _ in range(260):
            sp = rng.choice(shaft_polys)
            t, u = rng.random()**.8, rng.random()
            top = (sp[0][0]*(1-u)+sp[1][0]*u, sp[0][1]*(1-u)+sp[1][1]*u)
            bot = (sp[3][0]*(1-u)+sp[2][0]*u, H)
            x, y = top[0]+(bot[0]-top[0])*t, top[1]+(bot[1]-top[1])*t
            r = rng.uniform(1, 2.8)
            halo(c, x, y, r*3, r*3, "fff6dc", .35)
            circle(c, x, y, r*.6, "fffaee", rng.uniform(.5, .95))


def snow_rock(c, x, y, w, h, rng, col="a39dbd", snow=.35, lit="ffc6a0", shadow=True, sun=1):
    """Angular summit rock: lit face toward the sun (sun=+1 right), cold shadow face, long shadow, snow cap on top."""
    if shadow:
        c.new_path()
        smooth(c, [(x+w*.3, y+2), (x-w*.2, y+h*.12), (x-w*(1.1+.4*rng.random())*sun, y+h*.1), (x-w*.9*sun, y-h*.02)], t=.6)
        fill(c, "39356a", .3)
    n = 9
    pts = [(x+w/2, y)]
    for i in range(1, n):
        a = i*math.pi/n
        pts.append((x+math.cos(a)*w/2*rng.uniform(.82, 1.04), y-math.sin(a)**.75*h*rng.uniform(.8, 1.05)))
    pts.append((x-w/2, y))
    poly(c, pts)
    fill_out(c, col, max(1.5, min(3, w/45)), dark(col, .5))
    top = min(pts, key=lambda p: p[1])
    c.save()
    poly(c, pts)
    c.clip()
    poly(c, [top, (top[0]-w*.08*sun, y+2), (x-w*sun, y+2), (x-w*sun, y-h*1.2)])
    fill(c, dark(col, .32), .55)
    poly(c, [top, (top[0]+w*.06*sun, y-h*.45), (x+w*sun, y-h*.3), (x+w*sun, y-h*1.2)])
    fill(c, mix(col, lit, .35), .55)
    for _ in range(max(1, int(w/70))):
        cx_, cy_ = x+rng.uniform(-w*.3, w*.3), y-rng.uniform(h*.15, h*.6)
        stroke(c, [(cx_, cy_), (cx_+rng.uniform(-10, 10), cy_+rng.uniform(12, 30)), (cx_+rng.uniform(-14, 14), cy_+rng.uniform(30, 50))],
               dark(col, .5), 1.6, .5)
    c.restore()
    rim = [p for p in pts if (p[0]-top[0])*sun >= 0 and p[1] < y-h*.08]
    if len(rim) > 1:
        stroke(c, rim, lit, max(2.5, w/40), .95)
    capd = [p for p in pts if p[1] < y-h*(1-snow)]
    if len(capd) >= 2:
        capd.sort()
        m = len(capd)
        up = [(px, py-3) for px, py in capd]
        lo = []
        for i, (px, py) in enumerate(reversed(capd)):
            t = math.sin(math.pi*(i+.5)/m)
            lo.append((px, py+h*snow*t*rng.uniform(.35, .7)))
        lo = [(up[-1][0]+2, up[-1][1]+5)] + lo + [(up[0][0]-2, up[0][1]+5)]
        c.new_path()
        smooth(c, up+lo, t=.5)
        c.set_source(vgrad(top[1], top[1]+h*snow, [(0, "fbfbff"), (1, "c9d0ee")]))
        c.fill_preserve()
        src(c, "aab2d8", .8)
        c.set_line_width(1.4)
        c.stroke()
        stroke(c, [p for p in up if (p[0]-top[0])*sun >= -2], "ffe4d2", max(2, w/70), .95)


def snow_drift(c, x, y, w, h, rng, lit="ffe0cc"):
    pts = [(x-w/2, y), (x-w*.32, y-h*rng.uniform(.4, .7)), (x-w*.05, y-h), (x+w*.22, y-h*rng.uniform(.6, .9)),
           (x+w*.45, y-h*.25), (x+w/2, y), (x, y+h*.12)]
    c.new_path()
    smooth(c, pts, t=.7)
    c.set_source(vgrad(y-h, y+h*.1, [(0, "f6f7ff"), (.6, "dfe3f6"), (1, "b9c0e2")]))
    c.fill_preserve()
    src(c, "a7aed4", .7)
    c.set_line_width(1.4)
    c.stroke()
    stroke(c, [(x-w*.05, y-h+1), (x+w*.22, y-h*.8), (x+w*.42, y-h*.3)], lit, 2.5, .9, True)


def _summit_pine(c, rng, x, g, lit="ffcfa0"):
    """Single wind-bent pine: trunk bends right, flat foliage pads stream downwind."""
    trunk = "5e4a52"
    spine = [(x, g+4), (x+8, g-60), (x+22, g-120), (x+52, g-178), (x+110, g-228), (x+200, g-262), (x+300, g-276)]
    segs = []
    for i in range(len(spine)-1):
        w0 = 34-i*4.6
        segs.append((*spine[i], *spine[i+1], w0, w0-4.6))
    for bx, by, ang, ln in [(x+40, g-160, .3, 110), (x+150, g-248, -.05, 90), (x+90, g-212, .9, 90),
                            (x+230, g-268, .35, 120)]:
        ex, ey = bx+math.cos(ang)*ln, by-math.sin(ang)*ln
        segs.append((bx, by, ex, ey, 10, 5))
    for col, extra in ((dark(trunk, .45), 3), (trunk, 0)):
        src(c, col)
        for x0, y0, x1, y1, w0, w1 in segs:
            dx, dy = x1-x0, y1-y0
            dl = math.hypot(dx, dy) or 1
            nx, ny = -dy/dl, dx/dl
            a, b = (w0+extra)/2, (w1+extra)/2
            poly(c, [(x0+nx*a, y0+ny*a), (x1+nx*b, y1+ny*b), (x1-nx*b, y1-ny*b), (x0-nx*a, y0-ny*a)])
            c.fill()
            c.new_path()
            c.arc(x1, y1, b, 0, TAU)
            c.fill()
    stroke(c, [(p[0]+6, p[1]) for p in spine[:5]], lit, 3, .75, True)
    for side in (-1, 1):
        poly(c, [(x+side*12, g-24), (x+side*36, g+4), (x, g+4)])
        fill_out(c, trunk, 2, dark(trunk, .45))
    pads = [(x+300, g-286, 150, 46), (x+215, g-282, 120, 40), (x+130, g-252, 100, 34), (x+165, g-330, 95, 30),
            (x+105, g-292, 70, 26), (x+330, g-322, 90, 28), (x+60, g-200, 60, 22), (x+390, g-280, 70, 24),
            (x+140, g-222, 90, 28), (x+245, g-278+20, 70, 24), (x+250, g-238, 80, 24), (x+150, g-194, 60, 22)]
    for px, py, pw, ph_ in pads:
        for k in range(int(pw/8)):
            t = k/(pw/8)
            circle(c, px-pw/2+pw*t+rng.uniform(-6, 6), py+ph_*.25+rng.uniform(-4, 6), ph_*rng.uniform(.35, .55), "34514f")
    for px, py, pw, ph_ in pads:
        for k in range(int(pw/6)):
            t = k/(pw/6)
            dy = -math.sin(math.pi*t)*ph_*.45
            circle(c, px-pw/2+pw*t+rng.uniform(-5, 5), py+dy+rng.uniform(-3, 4), ph_*rng.uniform(.3, .46), "4f6f68")
    for px, py, pw, ph_ in pads:
        for k in range(int(pw/9)):
            t = k/(pw/9)
            dy = -math.sin(math.pi*t)*ph_*.55
            circle(c, px-pw/2+pw*(.2+.75*t)+rng.uniform(-4, 4), py+dy-ph_*.15, ph_*rng.uniform(.16, .28), "7b9884")
        stroke(c, [(px, py-ph_*.55), (px+pw*.3, py-ph_*.4), (px+pw*.48, py-ph_*.05)], lit, 2.5, .8, True)
        sn = [(px-pw*.35+pw*.5*t, py-ph_*.5-math.sin(math.pi*t)*ph_*.12+rng.uniform(-2, 2)) for t in np.linspace(0, 1, 6)]
        stroke(c, sn, "f3f5ff", ph_*.16, .95, True)


def _mountain_top(L, o):
    rng = random.Random(71)
    sky(L, "33457c", "8d88bd", "ffb592", 780, sun=(1760, 640, 64), tod=L.tod, moon=(1760, 260))
    c = L.ctx["sky"]
    if L.tod == "day":
        soft(c, lambda cc: god_rays(cc, 1760, 640, [-170, -150, -128, -100, -72, -48, -24, -8], 4, 1500, "ffdcb8", .18), 10)
    c = L.ctx["far"]
    mountains(c, [(260, 470, 340), (820, 560, 300), (1290, 520, 300), (2190, 450, 340)], 960, "7d82b8", "b8b4d8", 7,
              snow=150, side=-1, facet=.38, lit="ffc8b4")
    for row, (y, col, shade, litc) in enumerate([(830, "c9c1e2", "a9a2cc", "ffc9b0"), (900, "d8d1ea", "b8b0d6", "ffd5c0"),
                                                 (975, "e4def1", "c6bfe0", "ffdfcf"), (1050, "eeeaf7", "d2cce8", "ffe8dc"),
                                                 (1120, "f6f3fa", "ddd8ee", "fff0e6"), (1200, "f8f6fb", "e1dcf0", "fff1e8"),
                                                 (1280, "fbf9fd", "e6e2f2", "fff3ec")]):
        x = -200+row*90
        band(c, y+70, 120, shade, .5)
        while x < W+200:
            w_ = rng.uniform(380, 640)
            cloud(c, x, y+rng.uniform(-14, 14), w_, rng, col, shade, None, flat=False)
            if 1200 < x < 2400:
                halo(c, x+w_*.1, y-w_*.12, w_*.35, w_*.08, litc, .55)
            x += w_*.6
    for _ in range(18):
        halo(c, rng.uniform(1300, 2300), rng.uniform(700, 900), 160, 30, "ffe0c4", .5)
    halo(c, 1760, 740, 620, 130, "ffd4ac", .45)
    c = L.ctx["mid"]
    # rocky summit plateau, sheer drop on the right
    ctrl_x = [-20, 300, 700, 1100, 1500, 1900, 2140]
    ctrl_y = [1048, 1066, 1100, 1120, 1116, 1104, 1112]
    edge = []
    for xx in range(-20, 2141, 10):
        yy = float(np.interp(xx, ctrl_x, ctrl_y)) + 4*math.sin(xx*.05) + rng.uniform(-3, 3)
        if rng.random() < .06:
            yy -= rng.uniform(6, 14)
        edge.append((xx, yy))
    drop = [(2160, 1130), (2178, 1180), (2186, 1240), (2198, 1300), (2204, 1362)]
    ground = edge + drop + [(-20, 1362)]
    poly(c, ground)
    c.set_source(vgrad(1040, H, [(0, "aaa3c3"), (.3, "8e87ad"), (1, "625c86")]))
    c.fill()
    c.save()
    poly(c, ground)
    c.clip()
    halo(c, 1800, 1130, 900, 160, "ffb890", .28)
    for _ in range(26):                                   # rock slabs (lit top face)
        sx, sy = rng.uniform(-50, 2200), rng.uniform(1130, 1340)
        sw = rng.uniform(140, 380)*(sy-950)/300
        sh_ = sw*rng.uniform(.08, .14)
        poly(c, [(sx-sw/2, sy), (sx-sw*.38, sy-sh_), (sx+sw*.3, sy-sh_*1.1), (sx+sw/2, sy-sh_*.2), (sx+sw*.46, sy+sh_*.5),
                 (sx-sw*.45, sy+sh_*.4)])
        fill(c, rng.choice(("9c95b8", "b2abc9", "8a83a9")), .8)
        stroke(c, [(sx-sw*.38, sy-sh_), (sx+sw*.3, sy-sh_*1.1)], "d8d0e6", 2, .6)
        stroke(c, [(sx-sw*.45, sy+sh_*.4), (sx+sw*.46, sy+sh_*.5)], "514c74", 2, .55)
    for _ in range(70):                                   # cracks
        x0_, y0_ = rng.uniform(0, 2200), rng.uniform(1120, 1350)
        pts = [(x0_, y0_)]
        for _k in range(rng.randint(2, 4)):
            pts.append((pts[-1][0]+rng.uniform(14, 40), pts[-1][1]+rng.uniform(-6, 8)))
        stroke(c, [(px, py-2) for px, py in pts], "c9c2dc", 1.6, .35)
        stroke(c, pts, "4f4a72", 2, .5)
    # sheer side of the drop: dark face with vertical facets
    face = [(2080, 1112)] + drop + [(2060, 1362)]
    poly(c, face)
    c.set_source(hgrad(2060, 2205, [(0, "6c6690"), (1, "4a4570")]))
    c.fill()
    for k in range(8):
        fx = 2090+k*15+rng.uniform(-4, 4)
        stroke(c, [(fx, 1122+k*4), (fx+rng.uniform(-6, 6), 1220), (fx+rng.uniform(-8, 8), 1362)], "3c3860", 2, .5)
    c.restore()
    for xx, yy in drop[:3]:
        stroke(c, [(xx-6, yy-14), (xx+1, yy)], "ffc8a2", 3, .8)
    stroke(c, drop, "3e3962", 3, .9)
    # snow cornice along the rim (with gaps of bare rock)
    i = 0
    while i < len(edge)-3:
        n = rng.randint(6, 18)
        seg = edge[i:i+n]
        if len(seg) > 2 and rng.random() < .75:
            up = [(px, py-3) for px, py in seg]
            lo = [(px, py+rng.uniform(8, 22)*math.sin(math.pi*(j+.5)/len(seg))) for j, (px, py) in enumerate(reversed(seg))]
            c.new_path()
            smooth(c, up+lo, t=.4)
            c.set_source(vgrad(seg[0][1]-6, seg[0][1]+24, [(0, "fbfbff"), (1, "cdd3ee")]))
            c.fill()
            stroke(c, up, "ffe2cf" if seg[0][0] > 900 else "f1eefc", 2.5, .9)
        i += n+rng.randint(2, 6)
    # skyline rocks breaking the rim
    for x, y, w in [(1010, 1118, 120), (1330, 1122, 80), (1840, 1108, 100), (230, 1062, 90)]:
        snow_rock(c, x, y+6, w, w*.62, rng, "9d97b8", snow=.4)
    bx, by, bw, bh = MARKS["mountain_top"]["boulder"]
    snow_drift(c, bx-bw*.55, by+4, bw*.55, bh*.22, rng)
    snow_rock(c, bx, by, bw, bh, random.Random(4), "a39dbd", snow=.32)
    _summit_pine(c, random.Random(81), 380, 1084)
    if o.get("hoodie", True):
        hx, hy = MARKS["mountain_top"]["hoodie_branch"]
        stroke(c, [(398, 994), (hx+20, hy+8), (hx-26, hy-10)], "5e4a52", 6, 1, True)
        hy += 4
        poly(c, [(hx-18, hy), (hx+18, hy+2), (hx+22, hy+48), (hx-20, hy+46)])
        fill_out(c, "3d7fd9", 2.2)
        poly(c, [(hx-18, hy), (hx-34, hy+30), (hx-24, hy+36), (hx-14, hy+16)])
        fill_out(c, "3d7fd9", 2)
        poly(c, [(hx+18, hy+2), (hx+30, hy+32), (hx+21, hy+37), (hx+14, hy+18)])
        fill_out(c, "3d7fd9", 2)
        oval(c, hx, hy+5, 10, 6, "2c5fa8")
        stroke(c, [(hx-16, hy+44), (hx+18, hy+46)], "2c5fa8", 3)
    for x, y, n, s_ in [(2000, 1112, 5, 1.), (2085, 1112, 3, .9), (1300, 1124, 4, .6)]:
        for k in range(n):
            w_ = (62-k*9+rng.uniform(-6, 6))*s_
            snow_rock(c, x+rng.uniform(-7, 7)*s_, y, w_, w_*.5, rng, "aaa4c2", snow=.45 if k == n-1 else 0,
                      shadow=k == 0)
            y -= w_*.42
    for x, y, w in [(120, 1190, 180), (560, 1262, 120), (900, 1236, 90), (1250, 1322, 160), (1520, 1210, 70),
                    (2060, 1262, 130), (760, 1345, 210)]:
        snow_drift(c, x-w*.62, y+4, w*.7, w*.2, rng)
        snow_rock(c, x, y, w, w*.6, rng, "a39dbd", snow=.38)
    for _ in range(26):
        tuft(c, rng.uniform(0, 2100), rng.uniform(1130, 1350), .9, rng, ("8d9a86", "a9b19a", "6f7f70"))
    L.light("mid", 1760, 1080, 260, "ffbf8f", .4)
    c = L.ctx["near"]
    for _ in range(80):                                   # wind-blown snow
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        ln = rng.uniform(6, 22)
        stroke(c, [(x, y), (x+ln, y+ln*.18)], "ffffff", rng.uniform(1.4, 3), rng.uniform(.35, .8))
    for _ in range(60):
        circle(c, rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.2, 2.6), "ffffff", rng.uniform(.4, .9))
    petals(c, rng, 8, (200, 600, 1200, 1100), size=(4, 7))


def _bare_tree(c, rng, x, g, ln, wd, col, depth=5, snow=True):
    def grow(x0, y0, a, l, w, d):
        x1, y1 = x0+math.cos(a)*l, y0-math.sin(a)*l
        stroke(c, [(x0, y0), (x1, y1)], col, w)
        if snow and w > 2.5 and abs(math.cos(a)) > .35:
            stroke(c, [(x0, y0-w*.5), (x1, y1-w*.5)], "f4f7ff", max(1.2, w*.45), .9)
        if d:
            for sg in (-1, 1):
                grow(x1, y1, a+sg*rng.uniform(.25, .7), l*rng.uniform(.62, .8), w*.68, d-1)
    grow(x, g, math.pi/2+rng.uniform(-.08, .08), ln, wd, depth)


GG_BOX = (1388, 1556, 690, 975)                     # garden gate opening x0, x1, top, base (v3: base = lawn back line,
                                                    # 285 px tall: people up to ~260 px walk through upright)
GG_OPEN = .95                                       # the baked leaf: hinge left, swung AWAY into the other side


def GG():
    """The garden plank gate as a gatekit.Gate (shared by the set and every painter that animates it)."""
    import sys as _s, os as _o
    _p = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "ifn")
    if _p not in _s.path:
        _s.path.insert(0, _p)
    import gatekit
    x0, x1, top, base = GG_BOX
    return gatekit.Gate(x0, x1, base, top, hinge="left", post_w=26, post_over=30, plant=10, eye_y=868)


def _garden_gate(L, o):
    """Ben's real back garden, December snow: house wall + lit kitchen window, footprints, shed, old gate in a hedge
    leaking pink light and cherry petals into the snow."""
    rng = random.Random(91)
    night = L.tod == "night"
    sky(L, "9fb3d3", "d9dfec", "f6e6e4", 760, tod=L.tod, moon=(2080, 190))
    c = L.ctx["sky"]
    if not night:
        halo(c, 1900, 520, 700, 260, "fff1e0", .6)
    # far: neighbours' roofs + bare trees
    c = L.ctx["far"]
    for x, w, h, roof in [(-60, 420, 170, 90), (600, 360, 150, 80), (1180, 300, 140, 70), (1700, 420, 180, 95),
                          (2140, 340, 150, 80)]:
        y = 760
        I_box(c, x, y-h, w, h+40, "a9a6bb", 0, 1.5)
        poly(c, [(x-14, y-h), (x+w*.2, y-h-roof), (x+w*.8, y-h-roof), (x+w+14, y-h)])
        fill_out(c, "7f7a96", 1.5)
        poly(c, [(x+w*.2, y-h-roof), (x+w*.8, y-h-roof), (x+w*.86, y-h-roof*.55), (x+w*.14, y-h-roof*.55)])
        fill(c, "f2f4fb")
        I_box(c, x+w*.68, y-h-roof-40, 28, 50, "8d7f8f", 2, 1.5)
        oval(c, x+w*.68+14, y-h-roof-40, 18, 6, "f2f4fb")
        for k in range(2):
            wx_ = x+w*(.25+k*.35)
            I_box(c, wx_, y-h+40, 46, 54, "e9d7b8" if (night and (x+k) % 3 == 0) else "8f9ab4", 2, 1.4)
            if night and (x+k) % 3 == 0:
                L.light("far", wx_+23, y-h+67, 60, "ffd08a", .5)
    for x in (480, 1060, 1640, 2300):
        _bare_tree(c, rng, x, 800, 120, 10, "6f6680", depth=5)
    mist(c, 760, 120, rng, "e9edf7", .5)
    # mid: snowy lawn
    c = L.ctx["mid"]
    c.rectangle(0, 930, W, H-930)
    c.set_source(vgrad(930, H, [(0, "e3e9f6"), (.35, "f1f4fb"), (1, "e6ecf8")]))
    c.fill()
    for _ in range(18):
        y = rng.uniform(960, 1330)
        x = rng.uniform(300, 2400)
        ellipse_path(c, x, y, rng.uniform(160, 400), rng.uniform(8, 18))
        fill(c, "cfd8ee", .5)
        ellipse_path(c, x-20, y-8, rng.uniform(120, 300), rng.uniform(5, 10))
        fill(c, "ffffff", .7)
    # hedge with an arch over the old gate
    gx0, gx1, gtop, gbase = GG_BOX
    top = []
    for x in range(560, W+41, 16):
        y = 700+10*math.sin(x*.02)+rng.uniform(-6, 6)
        if 1290 < x < 1654:                             # v3: arch raised over the taller gate
            y = min(y, 590+((x-1472)/182)**2*80)
        top.append((x, y))
    hedge = top + [(W+40, 975), (560, 975)]
    poly(c, hedge)
    c.set_source(vgrad(640, 975, [(0, "4d7a5c"), (1, "2f5242")]))
    c.fill()
    c.save()
    poly(c, hedge)
    c.clip()
    for _ in range(900):
        x, y = rng.uniform(560, W), rng.uniform(640, 975)
        circle(c, x, y, rng.uniform(5, 11), rng.choice(("3f6a4e", "5b8a66", "335a45", "6a9872")), .9)
    for _ in range(45):
        x, y = rng.uniform(560, W), rng.uniform(720, 950)
        oval(c, x, y, rng.uniform(5, 11), rng.uniform(2.5, 4), "f1f4fc", .8)
    c.restore()
    # snow cap on the hedge
    cap = [(x, y-8) for x, y in top]
    lo = [(x, y+rng.uniform(14, 30)) for x, y in reversed(top)]
    c.new_path()
    smooth(c, cap+lo, t=.4)
    c.set_source(vgrad(630, 740, [(0, "ffffff"), (1, "d3dbef")]))
    c.fill()
    closed = o.get("closed", False)                      # c07 end / c08: the gate is just a gate (shut, no light)
    # v3 E7: the gate stands ON the lawn's back line (gbase 975 = hedge foot), posts planted in the snow, the leaf
    # swings on its hinge (gatekit) — v2 had the opening 13 px above the ground and the posts ending in the hedge
    G = GG()
    def _inner(cc):
        cc.rectangle(gx0, gtop, gx1-gx0, gbase-gtop)
        cc.set_source(vgrad(gtop, gbase, [(0, "ffd3e4"), (.6, "fff0f5"), (1, "ffc2d8")]) if not closed else
                      vgrad(gtop, gbase, [(0, "3c3a52"), (1, "2e2c40")]))
        cc.fill()
        for _ in range(30 if not closed else 0):
            circle(cc, rng.uniform(gx0, gx1), rng.uniform(gtop, gtop+90), rng.uniform(8, 18), rng.choice(("f7abc6", "ffcfde")), .8)
        if not closed:
            halo(cc, gx1-30, 880, 120, 140, "ffffff", .8)
    G.opening(c, _inner)
    G.floor_strip(c, "ffe6f0" if not closed else "c9d2ee", 22, .9)   # ground on the other side of the threshold
    G.posts(c, "6e5446", "4b3a33", cap="f4f7ff", mound="eef2fb")
    G.leaf(c, 0. if closed else GG_OPEN, "8a6a55", line_col="5e4a40", snow="f4f7ff")
    # pink light spilling onto the snow
    def _spill(cc):
        poly(cc, [(gx0+80, gbase), (gx1+10, gbase), (gx1+300, H), (gx0-150, H)])
        cc.set_source(vgrad(gbase, H, [(0, "ffc6dc", .6), (.6, "ffc6dc", .15), (1, "ffc6dc", 0)]))
        cc.fill()
    if not closed:
        soft(c, _spill, 34)
    # shed (right of the gate, in front of the hedge)
    sx0, sx1, sx2, sy0, sy1 = 1700, 2060, 2190, 790, 1040
    halo(c, 1950, 1044, 300, 24, "6b7497", .35)
    poly(c, [(sx1, sy0), (sx2, sy0-24), (sx2, sy1-22), (sx1, sy1)])
    fill_out(c, "6f5848", 2.5, "3e3230")
    I_box(c, sx0, sy0, sx1-sx0, sy1-sy0, "8a6c58", 2)
    for x in range(sx0+24, sx1, 24):
        stroke(c, [(x, sy0+4), (x, sy1-2)], "6f5848", 2, .8)
    for x in range(sx1+22, sx2, 22):
        stroke(c, [(x, sy0-(x-sx1)*24/130+4), (x, sy1-(x-sx1)*22/130-2)], "5a473b", 2, .8)
    I_box(c, 1810, 860, 120, 180, "755a4a", 3)
    I_box(c, 1830, 880, 80, 56, "9fb1cf" if not night else "34405f", 3, 2)
    stroke(c, [(1870, 880), (1870, 936)], "755a4a", 3)
    circle(c, 1912, 960, 5, "c9b27a")
    I_box(c, 2096, 840, 60, 50, "9fb1cf" if not night else "34405f", 3, 2)
    poly(c, [(sx0-26, sy0+6), (sx1+14, sy0+6), (sx2+18, sy0-22), (sx2+6, sy0-42), (sx1+4, sy0-18), (sx0-18, sy0-18)])
    fill_out(c, "5a4a52", 2.5)
    snow_roof = [(sx0-34, sy0-16), (sx0-10, sy0-40), (sx0+120, sy0-46), (sx1-40, sy0-44), (sx1+10, sy0-40),
                 (sx2+20, sy0-66), (sx2+24, sy0-40), (sx2+12, sy0-24), (sx1+12, sy0+8), (sx1-60, sy0+14),
                 (sx0+200, sy0+10), (sx0+90, sy0+16), (sx0-8, sy0+8)]
    c.new_path()
    smooth(c, snow_roof, t=.5)
    c.set_source(vgrad(sy0-60, sy0+16, [(0, "ffffff"), (1, "d0d8ee")]))
    c.fill_preserve()
    src(c, "aab3d6")
    c.set_line_width(1.6)
    c.stroke()
    for x in (sx0+30, sx0+150, sx0+260, sx1-10):
        stroke(c, [(x, sy0+10), (x+1, sy0+24+rng.uniform(0, 14))], "e9eefb", 5)
    snow_drift(c, sx0+40, sy1+4, 160, 26, rng, "ffffff")
    snow_drift(c, sx2-30, sy1-18, 120, 20, rng, "ffffff")
    # snow-buried path slabs + Ben's footprints from the back door to the gate
    for k, (px, py) in enumerate([(660, 1250), (840, 1180), (1010, 1120), (1160, 1068), (1290, 1024), (1400, 992)]):
        w_ = 150-k*16
        poly(c, [(px-w_/2, py), (px-w_*.4, py-w_*.18), (px+w_*.5, py-w_*.18), (px+w_*.5, py+w_*.04)])
        fill(c, "c9d2ea", .55)
    fp = [(560, 1300), (700, 1240), (840, 1186), (980, 1136), (1110, 1094), (1230, 1056), (1340, 1020), (1440, 990)]
    for i in range(len(fp)-1):
        (ax, ay), (bx, by) = fp[i], fp[i+1]
        for t, sg in ((.25, -1), (.75, 1)):
            x, y = ax+(bx-ax)*t, ay+(by-ay)*t
            sc = .4+(y-980)/320*.6
            oval(c, x+sg*10*sc, y+sg*6*sc, 15*sc, 7*sc, "8794c0", .9, rot=-.35)
            oval(c, x+sg*10*sc+2, y+sg*6*sc-2, 12*sc, 4*sc, "c2cbe6", .9, rot=-.35)
    # garden bits: bird table, pots, a small bare apple tree
    bt = 1100
    stroke(c, [(bt, 1030), (bt, 880)], "6e5446", 8)
    I_box(c, bt-50, 872, 100, 12, "6e5446", 2)
    poly(c, [(bt-60, 872), (bt, 830), (bt+60, 872)])
    fill_out(c, "5a4a52", 2)
    oval(c, bt, 838, 46, 12, "ffffff")
    snow_drift(c, bt, 1034, 70, 14, rng, "ffffff")
    _bare_tree(c, rng, 2260, 1100, 150, 16, "5e5266", depth=5)
    for x, y, s_ in [(760, 1010, 1.), (820, 1020, .8)]:
        poly(c, [(x-30*s_, y-50*s_), (x+30*s_, y-50*s_), (x+22*s_, y), (x-22*s_, y)])
        fill_out(c, "b5694a", 2)
        oval(c, x, y-52*s_, 32*s_, 9*s_, "ffffff")
    # house back wall (left, in perspective) with the lit kitchen window and back door
    TL, TR, BR, BL = (-10, -80), (580, 120), (580, 1110), (-10, 1380)

    def wq(u, v):
        tx, ty = TL[0]+(TR[0]-TL[0])*u, TL[1]+(TR[1]-TL[1])*u
        bx_, by_ = BL[0]+(BR[0]-BL[0])*u, BL[1]+(BR[1]-BL[1])*u
        return (tx+(bx_-tx)*v, ty+(by_-ty)*v)

    def quad(u0, u1, v0, v1, cc=None):
        poly(cc or c, [wq(u0, v0), wq(u1, v0), wq(u1, v1), wq(u0, v1)])
    halo(c, 600, 1120, 160, 30, "6b7497", .35)
    quad(0, 1, 0, 1)
    c.set_source(hgrad(0, 580, [(0, "b98d74"), (1, "d0a88c")]))
    c.fill()
    for k in range(1, 60):
        v = k/60
        stroke(c, [wq(0, v), wq(1, v)], "a47a64", 1.4, .6)
        for j in range(8):
            u = (j+(k % 2)*.5)/8
            a_, b_ = wq(u, v), wq(u, v+1/60)
            stroke(c, [a_, b_], "a47a64", 1.2, .5)
    quad(0, 1, .965, 1)
    fill(c, "8f8a9e")
    quad(.9, .93, .05, .97)
    fill_out(c, "5b5866", 1.5)
    quad(0, 1, .03, .06)
    fill_out(c, "5b5866", 1.5)
    # kitchen window
    quad(.16, .68, .36, .6)
    fill_out(c, "f4f1ea", 3, "8a8090")
    quad(.2, .64, .385, .575)
    if night:
        c.set_source(vgrad(wq(.4, .385)[1], wq(.4, .575)[1], [(0, "ffe2a6"), (1, "ffc77a")]))
    else:
        c.set_source(vgrad(wq(.4, .385)[1], wq(.4, .575)[1], [(0, "d6e2f0"), (1, "f2dcc0")]))
    c.fill()
    quad(.2, .27, .385, .575)
    fill(c, "e9a9b9", .9)
    quad(.57, .64, .385, .575)
    fill(c, "e9a9b9", .9)
    quad(.29, .55, .52, .575)
    fill(c, "c98f6a", .8)
    lx_, ly_ = wq(.42, .43)
    stroke(c, [wq(.42, .385), (lx_, ly_)], "6d5a55", 2)
    oval(c, lx_, ly_+6, 22, 12, "fff3cf" if night else "e8d8b8")
    p0, p1 = wq(.36, .565), wq(.46, .565)
    poly(c, [(p0[0], p0[1]-30), (p1[0], p1[1]-30), (p1[0]-6, p1[1]), (p0[0]+6, p0[1])])
    fill_out(c, "7c9a7c", 1.5)
    stroke(c, [wq(.42, .385), wq(.42, .575)], "f4f1ea", 5)
    quad(.14, .7, .6, .63)
    fill_out(c, "efece6", 2, "8a8090")
    sill = [wq(.14, .6), wq(.7, .6)]
    stroke(c, [(sill[0][0], sill[0][1]-5), (sill[1][0], sill[1][1]-5)], "ffffff", 10)
    # back door + step + outside lamp
    quad(.72, .88, .62, .965)
    fill_out(c, "4f6b8a", 2.5, "2f3f55")
    quad(.745, .855, .65, .76)
    fill(c, "ffe2a6" if night else "b9c9de", .95)
    dk = wq(.86, .8)
    circle(c, dk[0], dk[1], 5, "d7b56a")
    poly(c, [wq(.69, .965), wq(.92, .965), (wq(.92, .965)[0]+40, wq(.92, .965)[1]+24), (wq(.69, .965)[0]+40, wq(.69, .965)[1]+34)])
    fill_out(c, "9a96a8", 2)
    lp = wq(.8, .58)
    I_box(c, lp[0]-14, lp[1]-30, 28, 36, "3c3a48", 4, 1.5)
    I_box(c, lp[0]-9, lp[1]-24, 18, 22, "ffe7b0" if night else "e8e2d2", 3, 1)
    if night:
        wc = wq(.42, .48)
        L.light("mid", wc[0], wc[1]+20, 220, "ffc77a", .5)
        L.light("mid", lp[0], lp[1]-12, 170, "ffd08a", .7)

    def glows(L_):
        cm = L_.ctx["mid"]

        def spill(cc):
            if not closed:                                     # shut gate: no pink light on the snow
                poly(cc, [(gx0+80, gbase), (gx1+10, gbase), (gx1+340, H), (gx0-180, H)])
                g = cairo.LinearGradient(0, gbase, 0, H)
                g.add_color_stop_rgba(0, *rgb("ff8cbc"), .55)
                g.add_color_stop_rgba(.6, *rgb("ff8cbc"), .18)
                g.add_color_stop_rgba(1, *rgb("ff8cbc"), 0)
                cc.set_source(g)
                cc.fill()
            halo(cc, 790, 1190, 330, 110, "ffbf73", .7)       # kitchen light on the snow
        soft(cm, spill, 40)
        quad(.2, .64, .385, .575, cm)                          # warm kitchen glass stays warm after the grade
        cm.set_source(vgrad(wq(.4, .385)[1], wq(.4, .575)[1], [(0, "ffe6b0", .92), (1, "ffc27a", .92)]))
        cm.fill()
        for u0, u1 in ((.2, .27), (.57, .64)):
            quad(u0, u1, .385, .575, cm)
            fill(cm, "f0a8a8", .85)
        quad(.29, .55, .52, .575, cm)
        fill(cm, "a8704f", .9)
        p0, p1 = wq(.36, .565), wq(.46, .565)
        poly(cm, [(p0[0], p0[1]-30), (p1[0], p1[1]-30), (p1[0]-6, p1[1]), (p0[0]+6, p0[1])])
        fill_out(cm, "6f8f6a", 1.5)
        stroke(cm, [wq(.42, .385), wq(.42, .575)], "d9d4e4", 5)
        halo(cm, lx_, ly_+10, 70, 50, "fff4d8", .8)
        oval(cm, lx_, ly_+6, 22, 12, "fff3cf")
        quad(.745, .855, .65, .76, cm)
        fill(cm, "ffd99a", .9)
        for _ in range(70 if not closed else 0):             # pink petals on the snow keep their colour
            t = rng.random()**1.4
            x = gx1-40-t*1000+rng.uniform(-110, 110)*(.3+t)
            y = 975+t*330+rng.uniform(-20, 30)
            petal(cm, x, y, rng.uniform(3, 6)*(.5+t), rng.uniform(0, TAU), rng.choice(("f7abc6", "ff8fbd", "ffcfde")), .9)
        if not closed:
            cm.save()
            cm.set_operator(cairo.OPERATOR_ADD)
            halo(cm, (gx0+gx1)/2+30, 880, 260, 220, "ff7fb6", .55)
            halo(cm, gx1-30, 880, 80, 120, "ffe6f0", .85)
            cm.restore()
    if night:
        L.post.append(glows)
    elif not closed:
        halo(c, (gx0+gx1)/2+30, 880, 220, 180, "ffb3d1", .35)
    # petals blowing out of the gate across the snow (and lying on it)
    stream = [(gx1-30, 880), (1400, 930), (1220, 990), (1000, 1060), (760, 1150), (480, 1250)]
    if not closed:
        petal_stream(c, rng, stream, 160, 110, size=(4, 10))
    for _ in range(120 if not closed else 0):
        t = rng.random()**1.6
        x = gx1-40-t*1000+rng.uniform(-120, 120)*(.3+t)
        y = 975+t*330+rng.uniform(-20, 30)
        petal(c, x, y, rng.uniform(3, 6)*(.5+t), rng.uniform(0, TAU), rng.choice(("f7abc6", "ea8db0", "ffcfde")))
    if night and not closed:                             # closed gate: no pink motes (c08 "it never glows")
        for _ in range(60):
            i = rng.randrange(len(stream)-1)
            t = rng.random()
            (ax, ay), (bx, by) = stream[i], stream[i+1]
            L.spark("near", ax+(bx-ax)*t+rng.uniform(-50, 50), ay+(by-ay)*t+rng.uniform(-50, 50), rng.uniform(1.6, 3), "ff9cc8")
    # near: falling snow + snowy shrubs in the corners
    c = L.ctx["near"]
    for x, y, w in [(2300, 1330, 300), (760, 1365, 200)]:
        for _ in range(40):
            circle(c, x+rng.uniform(-w/2, w/2), y-rng.uniform(0, w*.3), rng.uniform(14, 24),
                   rng.choice(("2f5242", "3f6a4e", "4d7a5c")))
        c.new_path()
        smooth(c, [(x-w*.56, y-w*.12), (x-w*.3, y-w*.42), (x, y-w*.5), (x+w*.32, y-w*.4), (x+w*.56, y-w*.1),
                   (x+w*.3, y-w*.2), (x, y-w*.16), (x-w*.3, y-w*.22)], t=.7)
        c.set_source(vgrad(y-w*.5, y-w*.1, [(0, "ffffff"), (1, "cfd7ee")]))
        c.fill()
    for _ in range(320):
        r = rng.uniform(1.4, 4.4)
        circle(c, rng.uniform(0, W), rng.uniform(0, H), r, "ffffff", rng.uniform(.5, .95))


_DRAW = dict(valley_wide=_valley_wide, waterfall=_waterfall, lake=_lake, floating_steps=_floating_steps,
             bamboo=_bamboo, dojo_hut=_dojo_hut, mountain_top=_mountain_top,
             garden_gate=_garden_gate)
SETS = list(_DRAW)
VALLEY_SETS = list(_DRAW)
import sys as _sys
import nv_real as _R                       # real-world town sets (kitchen, school, gym, track, tower, studio, roof, festival, dojo)
_RD, _RM, NATIVE_NIGHT = _R.attach(_sys.modules[__name__])
_DRAW.update(_RD)
MARKS.update(_RM)
WALK.update(_R.WALK)
SETS = list(_DRAW)


@lru_cache(maxsize=16)
def _layers(name, tod, options):
    if tod not in TIMES:
        raise ValueError(tod)
    L = Layers(tod)
    _DRAW[name](L, dict(options))
    if tod == "night" and name not in NATIVE_NIGHT:      # native-night sets paint their own night
        _grade_night(L)
    far = _to_rgba(L.surf["sky"])
    far.alpha_composite(_to_rgba(L.surf["far"]))
    mid, near = _to_rgba(L.surf["mid"]), _to_rgba(L.surf["near"])
    comp = far.copy()
    comp.alpha_composite(mid)
    comp.alpha_composite(near)
    vig = Image.radial_gradient("L").resize((W, H))
    dark_ = Image.new("RGBA", (W, H), (18, 20, 40, 0))
    dark_.putalpha(vig.point(lambda v: int(max(0, v-150)*(.35 if tod == "day" else .6))))
    comp.alpha_composite(dark_)
    return dict(far=far.convert("RGB"), mid=mid, near=near, comp=comp.convert("RGB"))


def bake_layers(name, tod="day", **opts):
    """far = opaque RGB (sky + distance), mid/near = RGBA. Parallax: move near most, far least."""
    d = _layers(name, tod, tuple(sorted(opts.items())))
    return dict(far=d["far"], mid=d["mid"], near=d["near"])


@lru_cache(maxsize=24)
def _bake(name, tod, blur, options):
    im = _layers(name, tod, options)["comp"]
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im


def bake(name, tod="day", blur=0, **opts):
    """Cached PIL RGB 2400x1350 (vignette included). Read-only."""
    return _bake(name, tod, blur, tuple(sorted(opts.items())))


def sheet(items, path, cols=2, cw=1190):
    ch = round(cw*H/W)
    rows = math.ceil(len(items)/cols)
    out = Image.new("RGB", (cols*cw+(cols+1)*6, rows*(ch+6)+6), "white")
    d = ImageDraw.Draw(out)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 26)
    except OSError:
        font = ImageFont.load_default()
    for i, (label_, im) in enumerate(items):
        x, y = 6+(i % cols)*(cw+6), 6+(i//cols)*(ch+6)
        out.paste(im.resize((cw, ch), Image.LANCZOS), (x, y))
        d.rectangle((x, y, x+len(label_)*16+20, y+38), fill=(20, 20, 30))
        d.text((x+10, y+5), label_, fill="white", font=font)
    out.save(path)


if __name__ == "__main__":
    import sys
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    want = sys.argv[1:] or [k for k in VALLEY_SETS if k != "garden_gate"] + ["valley_wide:night", "garden_gate:night", "garden_gate"]
    items = []
    for key in want:
        name, _, tod = key.partition(":")
        tod = tod or "day"
        im = bake(name, tod)
        fn = f"set_{name}.png" if tod == "day" else f"set_{name}_{tod}.png"
        im.save(os.path.join(HERE, "assets", fn))
        items.append((key, im))
        print("wrote", fn, flush=True)
    if not sys.argv[1:]:
        sheet(items, os.path.join(HERE, "assets", "valley_sets_sheet.png"))
        print("wrote valley_sets_sheet.png")
