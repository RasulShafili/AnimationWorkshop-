"""lib_anime props + room kit. Everything is placed in WORLD units: xm (metres from the centre line), z (metres from
the camera), heights in metres; la_core.pt() projects. So scale and perspective are always real.
Furniture is cast-fitted (seat .30 m, table .62 m; see la_core docstring)."""
import math
import random

import cairo

import la_core as S
from la_core import (W, H, VX, YV, EYE, FOC, INK, CREAM, SEAT_M, TABLE_M, DESK_M, COUNTER_M, BED_M, pt, pz, zy, yz,
                     box, rect, poly, oval, line, grad, halo, label, shadow, lt, dk, hexmix, fin)
I = S.I


# ------------------------------------------------------------------ 3D primitives
def quad(c, xm0, xm1, h0, h1, z, col, lw=2.5, a=1., out=True):
    """Vertical rectangle facing the camera at distance z."""
    x0, y1 = pt(xm0, h0, z)
    x1, y0 = pt(xm1, h1, z)
    poly(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, lw, a, out)
    return x0, y0, x1, y1


def hquad(c, xm0, xm1, z0, z1, h, col, lw=2.5, a=1., out=True):
    """Horizontal rectangle (floor rug, table top, ceiling panel) at height h between z0 (near) and z1 (far)."""
    pts = [pt(xm0, h, z1), pt(xm1, h, z1), pt(xm1, h, z0), pt(xm0, h, z0)]
    poly(c, pts, col, lw, a, out)
    return pts


def sidequad(c, xm, z0, z1, h0, h1, col, lw=2.5, a=1., out=True):
    """Vertical rectangle in a side-wall plane x = xm between depths z0..z1."""
    pts = [pt(xm, h0, z0), pt(xm, h1, z0), pt(xm, h1, z1), pt(xm, h0, z1)]
    poly(c, pts, col, lw, a, out)
    return pts


def box3(c, xm0, xm1, z0, z1, h0, h1, col, top=None, side=None, lw=2.5, front=True):
    """Solid box: visible side face, top face (if below the eye) and front face. Returns the front rect (x0,y0,x1,y1)."""
    side = side or dk(col, .14)
    top = top or lt(col, .14)
    if xm0 > 0:
        sidequad(c, xm0, z0, z1, h0, h1, side, lw)
    if xm1 < 0:
        sidequad(c, xm1, z0, z1, h0, h1, side, lw)
    if h1 < EYE:
        hquad(c, xm0, xm1, z0, z1, h1, top, lw)
    elif h0 > EYE:
        hquad(c, xm0, xm1, z0, z1, h0, side, lw)
    if front:
        return quad(c, xm0, xm1, h0, h1, z0, col, lw)
    x0, y1 = pt(xm0, h0, z0)
    x1, y0 = pt(xm1, h1, z0)
    return x0, y0, x1, y1


def fshadow(c, xm, z, wm, a=.22, dm=None):
    """Soft contact shadow on the floor (ellipse in perspective)."""
    x, y = pt(xm, 0, z)
    p = pz(z)
    halo(c, x, y, wm * p * .6, max(6, (dm or wm * .5) * p * .22), "3a2a40", a)


def leg(c, xm, z, h, wm, col, lw=1.8):
    quad(c, xm - wm / 2, xm + wm / 2, 0, h, z, col, lw)


# ------------------------------------------------------------------ room shell
def room(L, zw, wid=None, ceil=3.0, wall="f3e6cc", side=None, floor=("d8b88a", "c49f70"), kind="wood", tile=.6,
         ceil_col="f6f1e8", lights="panel", nlights=(3, 2), base="b89a78", wains=None, zf=1.2, light_col="ffe8b0"):
    """Back wall at distance zw, side walls at +-wid/2 (None = no side walls), ceiling height `ceil`.
    kind: wood | tile | lino | carpet | stone | metal. wains = (height m, colour) dado band. Returns geometry dict."""
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    hw = (wid or 40) / 2
    # ceiling (everything above the back-wall top between the side walls)
    poly(sk, [pt(-hw, ceil, zw), pt(hw, ceil, zw), pt(hw, ceil, .3), pt(-hw, ceil, .3)], ceil_col, 0, out=False)
    rect(sk, -10, -10, W + 20, 2, ceil_col)
    for k in range(-int(hw), int(hw) + 1, 2):
        line(sk, (pt(k, ceil, zw), pt(k, ceil, .6)), dk(ceil_col, .06), 1.5, .6)
    zz = zw
    while zz > zf:
        line(sk, (pt(-hw, ceil, zz), pt(hw, ceil, zz)), dk(ceil_col, .06), 1.5, .6)
        zz -= 1.2
    seam_y = pt(0, 0, zw)[1]
    top_y = pt(0, ceil, zw)[1]
    # back wall
    x0, _ = pt(-hw, 0, zw)
    x1, _ = pt(hw, 0, zw)
    rect(f, x0, top_y, x1 - x0, seam_y - top_y, wall)
    g = cairo.LinearGradient(0, top_y, 0, seam_y)
    g.add_color_stop_rgba(0, *I.C(dk(wall, .1)), .25)
    g.add_color_stop_rgba(.35, *I.C(wall), 0)
    f.rectangle(x0, top_y, x1 - x0, seam_y - top_y); f.set_source(g); f.fill()
    if wains:
        quad(f, -hw, hw, 0, wains[0], zw, wains[1], 2)
        line(f, (pt(-hw, wains[0], zw), pt(hw, wains[0], zw)), dk(wains[1], .25), 4)
    quad(f, -hw, hw, 0, .12, zw, base, 2)
    line(f, (pt(-hw, ceil, zw), pt(hw, ceil, zw)), dk(wall, .18), 3)
    # side walls
    sidec = side or dk(wall, .07)
    if wid:
        for sx in (-hw, hw):
            sidequad(f, sx, .3, zw, 0, ceil, sidec, 2)
            if wains:
                sidequad(f, sx, .3, zw, 0, wains[0], dk(wains[1], .05), 2)
            sidequad(f, sx, .3, zw, 0, .12, dk(base, .05), 1.5)
            line(f, (pt(sx, ceil, zw), pt(sx, ceil, .3)), dk(wall, .2), 3)
            line(f, (pt(sx, 0, zw), pt(sx, ceil, zw)), dk(wall, .2), 3)
    # floor
    fl = [pt(-hw, 0, zw), pt(hw, 0, zw), pt(hw, 0, .4), pt(-hw, 0, .4)]
    c.save(); poly(c, fl, floor[0], 0, out=False); c.restore()
    gy = cairo.LinearGradient(0, seam_y, 0, H)
    gy.add_color_stop_rgb(0, *I.C(floor[1])); gy.add_color_stop_rgb(1, *I.C(floor[0]))
    c.save()
    c.move_to(*fl[0])
    for q in fl[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    c.rectangle(0, seam_y, W, H); c.set_source(gy); c.fill()
    fcol = dk(floor[0], .14)
    if kind in ("tile", "lino", "stone", "metal"):
        k = -hw
        while k <= hw + .01:
            line(c, (pt(k, 0, zw), pt(k, 0, .5)), fcol, 2, .7)
            k += tile
        zz = zw
        while zz > .6:
            line(c, (pt(-hw, 0, zz), pt(hw, 0, zz)), fcol, 2, .7)
            zz -= tile
        if kind == "lino":
            rng = random.Random(4)
            for _ in range(40):
                xm, zq = rng.uniform(-hw, hw), rng.uniform(zf, zw)
                x_, y_ = pt(xm, 0, zq)
                oval(c, x_, y_, 3, 1.5, "ffffff", 1, .25, out=False)
    elif kind == "wood":
        rng = random.Random(7)
        k = -hw
        while k <= hw:
            line(c, (pt(k, 0, zw), pt(k, 0, .5)), fcol, 1.6, .6)
            zz = zw - rng.uniform(0, 1.6)
            while zz > .8:
                line(c, (pt(k, 0, zz), pt(k + .18, 0, zz)), fcol, 1.4, .6)
                zz -= rng.uniform(1.2, 2.2)
            k += .18
    # sheen streak from the windows / lights
    for k in range(5):
        x_, y_ = pt(-3 + k * 1.6, 0, zw - .8)
        halo(c, x_, y_ + 40, 120, 16, "ffffff", .12)
    c.restore()
    # ceiling lights
    lamps = []
    if lights:
        nx, nz = nlights
        span = min(hw * 1.6, 8)
        for i in range(nx):
            xm = -span / 2 + span * (i + .5) / nx
            for j in range(nz):
                zz = zw - .9 - j * (zw - 1.6) / max(1, nz)
                if zz < 1.4:
                    continue
                if lights == "panel":
                    hquad(sk, xm - .55, xm + .55, zz - .3, zz + .3, ceil - .005, "fffbea", 1.5)
                    hquad(sk, xm - .48, xm + .48, zz - .25, zz + .25, ceil - .005, "ffffff", 0, out=False)
                else:
                    x_, y_ = pt(xm, ceil, zz)
                    line(sk, ((x_, y_), pt(xm, ceil - .5, zz)), "6a6070", 2)
                    lx, ly = pt(xm, ceil - .5, zz)
                    r = .22 * pz(zz)
                    c2 = sk
                    c2.new_path(); c2.arc(lx, ly + r * .1, r, math.pi, math.tau); c2.close_path()
                    fin(c2, "f2e6c8", 2)
                    oval(c2, lx, ly + r * .12, r * .8, r * .2, "fff6d8", 1, out=False)
                lamps.append((xm, zz))
                fx, fy = pt(xm, 0, zz)
                L.light("mid", fx, fy, 3.2 * pz(zz), light_col, .55)
                lx, ly = pt(xm, ceil, zz)
                L.light("sky", lx, ly + 10, 1.0 * pz(zz), light_col, .8)
    return dict(zw=zw, hw=hw, ceil=ceil, seam=seam_y, top=top_y, lamps=lamps)


# ------------------------------------------------------------------ windows (view painted per time of day)
VIEW_SKY = dict(day=("5cb4ee", "d4f1fb"), dusk=("6a5aa8", "ffb46e"), night=("0c1636", "26386e"),
                sunrise=("e7a0b5", "ffe2a8"), storm=("4a5a52", "7d8c82"), red=("6a1a10", "ff8a3a"))


def _view(c, x0, y0, x1, y1, tod, kind, seed):
    rng = random.Random(seed)
    top, bot = VIEW_SKY.get(tod, VIEW_SKY["day"])
    grad(c, x0, y0, x1 - x0, y1 - y0, top, bot)
    w, h = x1 - x0, y1 - y0
    night = tod == "night"
    if tod == "day":
        for k in range(2):
            cx, cy = x0 + w * rng.uniform(.15, .85), y0 + h * rng.uniform(.15, .4)
            for dx, dy, r in ((-.6, .1, .4), (-.15, -.12, .55), (.4, -.02, .45), (.8, .12, .3)):
                oval(c, cx + dx * w * .12, cy + dy * w * .12, r * w * .14, r * w * .11, "ffffff", 1, .9, out=False)
    if tod == "dusk":
        halo(c, x0 + w * .7, y0 + h * .62, w * .5, h * .3, "ffd27a", .5)
    if night:
        for _ in range(int(w * h / 1500)):
            oval(c, x0 + rng.uniform(0, w), y0 + rng.uniform(0, h * .5), 1.3, 1.3, "ffffff", 1, rng.uniform(.4, .9), out=False)
    gy = y0 + h * (.62 if kind != "sky" else 1.2)
    if kind in ("city", "school", "suburb"):
        x = x0 - 10
        while x < x1:
            bw = rng.uniform(.12, .26) * w
            bh = rng.uniform(.18, .5) * h if kind == "city" else rng.uniform(.12, .24) * h
            col = rng.choice(("c8d0dc", "d8c8b8", "b8c8d8", "e0d0c0")) if not night else rng.choice(("1c2648", "222c52"))
            if tod == "dusk":
                col = hexmix(col, "c07a8a", .35)
            box(c, x, gy - bh, bw, bh + h, col, 2, 1.2)
            for j in range(int(bh / 18)):
                for i in range(int(bw / 16)):
                    if rng.random() < (.35 if night else .6):
                        wc = ("ffd98a" if rng.random() < .7 else "cfe8f2") if night else lt(col, .35)
                        rect(c, x + 5 + i * 16, gy - bh + 6 + j * 18, 8, 9, wc)
            x += bw + rng.uniform(4, 20)
    if kind in ("trees", "school", "suburb", "city", "park"):
        tc = ("2c4a3a", "35583f") if night else (("6a9a50", "8fb86a") if tod != "dusk" else ("5a7a48", "8a8a5a"))
        x = x0 - 20
        while x < x1 + 20:
            r = rng.uniform(.06, .12) * w
            oval(c, x, gy + r * .3, r, r * .9, rng.choice(tc), 1, out=False)
            x += r * 1.3
        rect(c, x0, gy + h * .08, w, h, tc[0])
    if kind == "sea":
        rect(c, x0, gy, w, h, "2f87c8" if not night else "13234a")
        line(c, ((x0, gy), (x1, gy)), "8fdccf" if not night else "2a3c6a", 2)


def window(L, layer, xm0, xm1, h0, h1, z, tod, view="trees", frame="ffffff", panes=(2, 2), seed=1, sill=True,
           curtains=None, blinds=False):
    """Window in a camera-facing wall at distance z. The view is painted after the grade with tod colours."""
    c = L.ctx[layer]
    x0, y0, x1, y1 = quad(c, xm0 - .06, xm1 + .06, h0 - .06, h1 + .06, z, frame, 2.5)
    gx0, gy0 = pt(xm0, h1, z)
    gx1, gy1 = pt(xm1, h0, z)
    mul = frame if tod == "day" else dict(night="4a5070", dusk="c8a8a0").get(tod, frame)

    def paint(L_, c=c):
        c.save(); c.rectangle(gx0, gy0, gx1 - gx0, gy1 - gy0); c.clip()
        _view(c, gx0, gy0, gx1, gy1, tod, view, seed)
        halo(c, gx0 + (gx1 - gx0) * .3, gy0 + (gy1 - gy0) * .3, (gx1 - gx0) * .5, (gy1 - gy0) * .5, "ffffff",
             .12 if tod == "day" else .04)
        if blinds:
            for k in range(int((gy1 - gy0) / 14)):
                line(c, ((gx0, gy0 + 7 + k * 14), (gx1, gy0 + 7 + k * 14)), "f4f0e6" if tod == "day" else "8a8aa0", 3, .55)
        c.restore()
        nx, ny = panes
        for i in range(1, nx):
            xx = gx0 + (gx1 - gx0) * i / nx
            line(c, ((xx, gy0), (xx, gy1)), mul, max(4, (gx1 - gx0) * .025))
        for j in range(1, ny):
            yy = gy0 + (gy1 - gy0) * j / ny
            line(c, ((gx0, yy), (gx1, yy)), mul, max(4, (gx1 - gx0) * .025))
        c.rectangle(gx0, gy0, gx1 - gx0, gy1 - gy0)
        c.set_source_rgb(*I.C(dk(mul, .3))); c.set_line_width(2); c.stroke()
    if tod == "day":
        paint(L)
    else:
        L.post.append(paint)
    if sill:
        quad(c, xm0 - .12, xm1 + .12, h0 - .1, h0 - .04, z, lt(frame, .0) if frame != "ffffff" else "f4f0e8", 2)
    if curtains:
        p = pz(z)
        for sgn, xe in ((-1, xm0), (1, xm1)):
            cx0 = xe - (.28 if sgn < 0 else -.02) - .04 * sgn
            xa, ya = pt(xe - .25 if sgn < 0 else xe - .05, h1 + .12, z)
            xb, yb = pt(xe + .05 if sgn < 0 else xe + .25, h0 - .25, z)
            poly(c, [(xa, ya), (xb, ya), (xb + sgn * 6, yb), (xa - sgn * 6, yb)], curtains, 2)
            for k in range(1, 3):
                xx = xa + (xb - xa) * k / 3
                line(c, ((xx, ya + 6), (xx + sgn * 3, yb - 4)), dk(curtains, .18), 1.6, .7)
        line(c, (pt(xm0 - .35, h1 + .14, z), pt(xm1 + .35, h1 + .14, z)), "7a6a5a", 5)
    if tod in ("day", "dusk"):
        fx, fy = pt((xm0 + xm1) / 2, 0, z - 1.2)
        L.light("mid", fx, fy, (xm1 - xm0) * pz(z) * 1.1, "fff0c8" if tod == "day" else "ffb070", .35)
    return gx0, gy0, gx1, gy1


def door(c, xm, z, wd=.9, hd=2.05, col="c99a5e", frame=None, glass=True, knob="d8d8e0", sign=None, open_=False):
    """Door in a camera-facing wall. Returns door mark (x centre, floor y, width px, height px)."""
    frame = frame or dk(col, .12)
    quad(c, xm - wd / 2 - .08, xm + wd / 2 + .08, 0, hd + .08, z, frame, 2.5)
    if open_:
        quad(c, xm - wd / 2, xm + wd / 2, 0, hd, z, "3a3040", 2)
    else:
        quad(c, xm - wd / 2, xm + wd / 2, 0, hd, z, col, 2.5)
        quad(c, xm - wd / 2 + .1, xm + wd / 2 - .1, .15, .85, z, dk(col, .06), 1.5)
        if glass:
            quad(c, xm - wd / 2 + .15, xm + wd / 2 - .15, 1.2, 1.85, z, "bfe3f2", 2)
            x_, y_ = pt(xm - .1, 1.75, z)
            line(c, ((x_, y_), pt(xm + .05, 1.35, z)), "ffffff", 3, .6)
        else:
            quad(c, xm - wd / 2 + .1, xm + wd / 2 - .1, 1.0, 1.9, z, dk(col, .06), 1.5)
        kx, ky = pt(xm + wd / 2 - .12, 1.0, z)
        oval(c, kx, ky, .035 * pz(z), .035 * pz(z), knob, 1.5)
    if sign:
        x_, y_ = pt(xm, hd + .25, z)
        p = pz(z)
        box(c, x_ - .35 * p, y_ - .1 * p, .7 * p, .2 * p, "2f6a8a", 4, 2)
        label(c, sign, x_, y_ + .06 * p, .12 * p, "ffffff")
    x_, y_ = pt(xm, 0, z)
    return (round(x_), round(y_), round(wd * pz(z)), round(hd * pz(z)))


# ------------------------------------------------------------------ wall decor (camera-facing wall at z)
def frame_pic(c, xm, hm, z, wm, hh, kind="landscape", seed=0, col="9a6a48"):
    x0, y0 = pt(xm - wm / 2, hm + hh, z)
    S.wall_frame(c, x0, y0, wm * pz(z), hh * pz(z), kind, seed, col)


def clock(c, xm, hm, z, r=.17, rim="c8714f"):
    x, y = pt(xm, hm, z)
    S.wall_clock(c, x, y, r * pz(z), rim)


def poster(c, xm, hm, z, wm, hh, title, col, sub=None):
    x0, y0 = pt(xm - wm / 2, hm + hh, z)
    S.poster(c, x0, y0, wm * pz(z), hh * pz(z), title, col, sub)


def shelf_books(c, xm0, xm1, hm, z, seed=0, col="8a5a30"):
    p = pz(z)
    quad(c, xm0, xm1, hm - .04, hm, z, col, 2)
    x_, y_ = pt(xm0 + .05, hm, z)
    x2 = pt(xm1, 0, z)[0]
    rng = random.Random(seed)
    while x_ < x2 - .12 * p:
        hb = rng.uniform(.16, .26) * p
        wb = rng.uniform(.035, .06) * p
        box(c, x_, y_ - .04 * p - hb, wb, hb, rng.choice(("ef8a6b", "9cbf7a", "f7d77a", "c7b2e0", "c8714f", "f4a3b4",
                                                           "8fd0f0")), 2, 1.5)
        x_ += wb + 1.5
        if rng.random() < .12:
            x_ += .1 * p


def plant3(c, xm, z, s=1., kind=0, pot="cb805f"):
    """Potted plant on the floor at (xm, z); s = 1 -> ~.9 m."""
    x, y = pt(xm, 0, z)
    S.plant(c, x, y, pz(z) / 160 * s, kind, pot)


def bigplant(c, xm, z, hm=1.5, seed=0, pot="e8e2d6", cols=("3f9a45", "57b34d", "2f7f3e")):
    import la_nature as N
    x, y = pt(xm, 0, z)
    p = pz(z)
    box(c, x - .2 * p, y - .42 * p, .4 * p, .42 * p, pot, 6, 2)
    rng = random.Random(seed)
    for i in range(9):
        a = -math.pi / 2 + rng.uniform(-1.0, 1.0)
        N.leaf(c, x + rng.uniform(-.05, .05) * p, y - .4 * p, rng.uniform(.5, .8) * hm / 1.5 * p, a, rng.choice(cols), 2,
               slits=rng.random() < .4)


def rug(c, xm, z, wm, dm, col, col2=None, oval_=False):
    z0, z1 = z - dm / 2, z + dm / 2
    if oval_:
        x, y = pt(xm, 0, z)
        x0 = pt(xm - wm / 2, 0, z)[0]
        y0, y1 = pt(xm, 0, z1)[1], pt(xm, 0, z0)[1]
        oval(c, x, (y0 + y1) / 2, (x - x0), (y1 - y0) / 2, col, 2)
        if col2:
            oval(c, x, (y0 + y1) / 2, (x - x0) * .8, (y1 - y0) / 2 * .78, col2, 1.5)
        return
    hquad(c, xm - wm / 2, xm + wm / 2, z0, z1, .005, col, 2)
    if col2:
        hquad(c, xm - wm / 2 + .12, xm + wm / 2 - .12, z0 + .1, z1 - .1, .006, col2, 1.5)


# ------------------------------------------------------------------ seats and tables (cast-fitted)
def chair(c, xm, z, col="ef8a6b", face="front", leg_col="8a8a96", back=True, wd=.42):
    """Chair; face=front: sitter faces the camera (back rest behind the seat). Seat .30 m.
    Returns the seat point (x, y) on the seat top, and the seat floor y."""
    d = .40
    if face == "front":
        zb = z + d / 2
        if back:
            quad(c, xm - wd / 2 + .02, xm + wd / 2 - .02, SEAT_M + .12, SEAT_M + .5, zb, col, 2)
            for s in (-1, 1):
                leg(c, xm + s * (wd / 2 - .04), zb, SEAT_M + .14, .035, leg_col)
        for s in (-1, 1):
            leg(c, xm + s * (wd / 2 - .04), zb - .02, SEAT_M, .035, leg_col)
        box3(c, xm - wd / 2, xm + wd / 2, z - d / 2, zb, SEAT_M - .045, SEAT_M, dk(col, .05), top=col)
        for s in (-1, 1):
            leg(c, xm + s * (wd / 2 - .04), z - d / 2 + .02, SEAT_M - .045, .035, leg_col)
    elif face == "back":                               # sitter's back to the camera: rest in FRONT (draw after the sitter)
        for s in (-1, 1):
            leg(c, xm + s * (wd / 2 - .04), z + d / 2 - .02, SEAT_M, .035, leg_col)
        box3(c, xm - wd / 2, xm + wd / 2, z - d / 2, z + d / 2, SEAT_M - .045, SEAT_M, dk(col, .05), top=col)
        for s in (-1, 1):
            leg(c, xm + s * (wd / 2 - .04), z - d / 2 + .02, SEAT_M + .5, .035, leg_col)
        quad(c, xm - wd / 2 + .02, xm + wd / 2 - .02, SEAT_M + .12, SEAT_M + .5, z - d / 2, col, 2)
    else:                                              # side view: left/right = direction the sitter faces
        sg = 1 if face == "right" else -1
        x, y = pt(xm, 0, z)
        p = pz(z)
        bx = x - sg * wd / 2 * p
        line(c, ((bx, y - SEAT_M * p), (bx - sg * .03 * p, y - (SEAT_M + .5) * p)), dk(col, .1), .06 * p)
        for e in (-1, 1):
            line(c, ((x + e * (wd / 2 - .03) * p, y - SEAT_M * p), (x + e * (wd / 2 - .03) * p, y)), leg_col, .035 * p)
        box(c, x - wd / 2 * p, y - SEAT_M * p - .05 * p, wd * p, .06 * p, col, 3, 2)
    sx, sy = pt(xm, SEAT_M, z)
    return (round(sx), round(sy)), round(pt(xm, 0, z)[1])


def stool(c, xm, z, hm=.62, col="ef8a6b", leg_col="6a6a74"):
    x, y = pt(xm, 0, z)
    p = pz(z)
    for s in (-1, 1):
        line(c, ((x + s * .06 * p, y - hm * p), (x + s * .16 * p, y)), leg_col, .03 * p)
    line(c, ((x - .12 * p, y - .25 * p), (x + .12 * p, y - .25 * p)), leg_col, .02 * p)
    oval(c, x, y - hm * p, .2 * p, .05 * p, col, 2)
    rect(c, x - .2 * p, y - hm * p, .4 * p, .04 * p, dk(col, .1))
    return (round(x), round(y - hm * p)), round(y)


def table(c, xm, z, wm=1.4, dm=.8, hm=TABLE_M, col="c99a5e", leg_col=None, cloth=None, legs=4, panel=False):
    """Table centred at (xm, z). Returns top (x0, x1, y_front_edge) and its floor base y (front legs)."""
    leg_col = leg_col or dk(col, .2)
    z0, z1 = z - dm / 2, z + dm / 2
    for s in (-1, 1):
        leg(c, xm + s * (wm / 2 - .07), z1 - .05, hm, .05, dk(leg_col, .1))
    if cloth:
        box3(c, xm - wm / 2, xm + wm / 2, z0, z1, hm - .05, hm, cloth)
        quad(c, xm - wm / 2 - .02, xm + wm / 2 + .02, hm - .3, hm, z0, cloth, 2)
        for k in range(1, 6):
            x_, y_ = pt(xm - wm / 2 + wm * k / 6, hm - .02, z0)
            line(c, ((x_, y_), (x_, y_ + .26 * pz(z0))), dk(cloth, .1), 1.5, .7)
    else:
        box3(c, xm - wm / 2, xm + wm / 2, z0, z1, hm - .05, hm, col)
    if panel:
        quad(c, xm - wm / 2 + .04, xm + wm / 2 - .04, hm * .45, hm - .05, z0 + .02, dk(col, .08), 2)
    for s in (-1, 1):
        leg(c, xm + s * (wm / 2 - .07), z0 + .05, hm - .05, .055, leg_col)
    x0, y0 = pt(xm - wm / 2, hm, z0)
    x1, _ = pt(xm + wm / 2, hm, z0)
    xb, yb = pt(xm - wm / 2, hm, z1)
    return (round(x0), round(x1), round(y0)), round(pt(xm, 0, z0 + .05)[1]), (round(xb), round(pt(xm + wm / 2, hm, z1)[0]),
                                                                            round(yb))


def sofa(c, xm, z, wm=2.1, col="2fb3a8", dm=.85, cushions=2, pillows=None):
    """Sofa facing the camera, seat .30 m (cushion top), back to .78 m, arms .52 m. Returns seat points list + floor y."""
    z0, z1 = z - dm / 2, z + dm / 2
    fshadow(c, xm, z0 + .1, wm, .25)
    box3(c, xm - wm / 2, xm + wm / 2, z1 - .22, z1, .2, .8, dk(col, .1), top=dk(col, .02))       # back
    n = cushions
    for k in range(n):
        a0 = xm - wm / 2 + .2 + k * (wm - .4) / n
        box3(c, a0 + .02, a0 + (wm - .4) / n - .02, z1 - .3, z1 - .2, .32, .76, col, top=lt(col, .1))
    box3(c, xm - wm / 2 + .16, xm + wm / 2 - .16, z0, z1 - .22, .05, SEAT_M - .08, dk(col, .06), top=col)   # base
    for k in range(n):
        a0 = xm - wm / 2 + .2 + k * (wm - .4) / n
        box3(c, a0 + .01, a0 + (wm - .4) / n - .01, z0 + .02, z1 - .26, SEAT_M - .1, SEAT_M, col, top=lt(col, .12))
    for s in (-1, 1):
        ax0 = xm + s * wm / 2 - (.2 if s > 0 else 0)
        box3(c, ax0, ax0 + .2, z0, z1 - .05, .05, .52, dk(col, .03), top=lt(col, .08))
        for e in (z0 + .05, z1 - .1):
            leg(c, ax0 + .1, e, .06, .05, "4a3a30")
    if pillows:
        for k, pc in enumerate(pillows):
            px = xm - wm / 2 + .45 + k * (wm - .9) / max(1, len(pillows) - 1)
            x_, y_ = pt(px, SEAT_M + .22, z1 - .3)
            p = pz(z1 - .3)
            c.save(); c.translate(x_, y_); c.rotate(.12 * (1 if k % 2 else -1))
            box(c, -.2 * p, -.2 * p, .4 * p, .38 * p, pc, .1 * p, 2)
            c.restore()
    seats = []
    for k in range(n):
        a0 = xm - wm / 2 + .2 + (k + .5) * (wm - .4) / n
        sx, sy = pt(a0, SEAT_M, z)
        seats.append((round(sx), round(sy)))
    return seats, round(pt(xm, 0, z)[1])


def armchair(c, xm, z, col="e0a05a", wm=.95, dm=.85):
    z0, z1 = z - dm / 2, z + dm / 2
    fshadow(c, xm, z0 + .1, wm, .25)
    box3(c, xm - wm / 2 + .1, xm + wm / 2 - .1, z1 - .2, z1, .2, .85, dk(col, .1), top=dk(col, .02))
    box3(c, xm - wm / 2 + .17, xm + wm / 2 - .17, z0, z1 - .2, .05, SEAT_M, col, top=lt(col, .12))
    for s in (-1, 1):
        ax0 = xm + s * wm / 2 - (.18 if s > 0 else 0)
        box3(c, ax0, ax0 + .18, z0, z1 - .05, .05, .5, dk(col, .03), top=lt(col, .08))
    sx, sy = pt(xm, SEAT_M, z)
    return (round(sx), round(sy)), round(pt(xm, 0, z)[1])


def bench(c, xm, z, wm=1.6, col="b98a5a", metal="4a4a56", back=True, dm=.45):
    """Park/bus bench facing the camera, seat .30 m. Returns list of seat points (2-3) + floor y."""
    z0, z1 = z - dm / 2, z + dm / 2
    fshadow(c, xm, z0 + .1, wm, .22)
    for s in (-1, 1):                      # side frames: rear post (to the back top), seat rail, front leg
        xs = xm + s * (wm / 2 - .12)
        if back:
            line(c, (pt(xs, 0, z1), pt(xs, SEAT_M + .5, z1 + .06)), metal, max(3, .05 * pz(z1)))
        line(c, (pt(xs, SEAT_M - .03, z0), pt(xs, SEAT_M - .03, z1)), metal, max(3, .04 * pz(z1)))
    if back:
        for k in range(3):
            zb = z1 + .02 * k
            quad(c, xm - wm / 2, xm + wm / 2, SEAT_M + .08 + k * .12, SEAT_M + .18 + k * .12, zb, col, 2)
    box3(c, xm - wm / 2, xm + wm / 2, z0, z1, SEAT_M - .05, SEAT_M, col, top=lt(col, .12))
    for k in range(1, 3):
        line(c, (pt(xm - wm / 2 + .02, SEAT_M, z0 + dm * k / 3), pt(xm + wm / 2 - .02, SEAT_M, z0 + dm * k / 3)), dk(col, .2), 1.5)
    for s in (-1, 1):
        leg(c, xm + s * (wm / 2 - .12), z0 + .03, SEAT_M - .05, .05, metal)
    n = 3 if wm >= 1.5 else 2
    seats = [tuple(map(round, pt(xm - wm / 2 + wm * (k + .5) / n, SEAT_M, z))) for k in range(n)]
    return seats, round(pt(xm, 0, z)[1])


def bed(c, xm, z, lm=2.0, wm=1.0, frame="c99a5e", sheet="f4f0e8", quilt="7fb0e0", pillow="ffffff", head="left"):
    """Bed lying ALONG x (head end at `head`), mattress top .34 m. Returns sit point on the near edge (x, y), the
    pillow point (head of a lying person) and floor y."""
    z0, z1 = z - wm / 2, z + wm / 2
    hs = -1 if head == "left" else 1
    fshadow(c, xm, z0 + .1, lm, .25)
    hx = xm + hs * lm / 2
    box3(c, min(hx, hx - hs * .06), max(hx, hx - hs * .06), z0 - .02, z1 + .02, 0, .95, frame)      # headboard
    box3(c, xm - lm / 2 + (.06 if hs < 0 else 0), xm + lm / 2 - (.06 if hs > 0 else 0), z0, z1, .08, .22, dk(frame, .05),
         top=frame)
    box3(c, xm - lm / 2 + .08, xm + lm / 2 - .08, z0 + .02, z1 - .02, .22, BED_M, sheet)
    # quilt from the foot to 60 % of the length, folded edge
    qa, qb = (xm - lm / 2 + .55, xm + lm / 2 - .04) if hs < 0 else (xm - lm / 2 + .04, xm + lm / 2 - .55)
    box3(c, qa, qb, z0 - .01, z1 - .01, .16, BED_M + .04, quilt, top=lt(quilt, .1))
    fx = qa if hs < 0 else qb
    hquad(c, fx - .05 if hs < 0 else fx - .12, fx + .12 if hs < 0 else fx + .05, z0, z1 - .02, BED_M + .05, lt(quilt, .3), 1.5)
    px = xm + hs * (lm / 2 - .3)
    x_, y_ = pt(px, BED_M + .08, z + .1)
    p = pz(z)
    box(c, x_ - .25 * p, y_ - .1 * p, .5 * p, .2 * p, pillow, .08 * p, 2)
    if hs < 0:
        box3(c, xm + lm / 2 - .06, xm + lm / 2, z0 - .02, z1 + .02, 0, .5, frame)                   # footboard
    else:
        box3(c, xm - lm / 2, xm - lm / 2 + .06, z0 - .02, z1 + .02, 0, .5, frame)
    sit = tuple(map(round, pt(xm - hs * .1, BED_M, z0 + .12)))
    return sit, (round(x_), round(y_)), round(pt(xm, 0, z0 + .12)[1])


def tv(c, xm, hm, z, wm=1.3, on=False, col="1d1d26"):
    """Flat TV on a wall / stand at height hm (bottom). Returns the screen rect (x0, y0, x1, y1) for shot content."""
    hh = wm * .58
    quad(c, xm - wm / 2, xm + wm / 2, hm, hm + hh, z, col, 2)
    x0, y0 = pt(xm - wm / 2 + .04, hm + hh - .04, z)
    x1, y1 = pt(xm + wm / 2 - .04, hm + .04, z)
    if on:
        grad(c, x0, y0, x1 - x0, y1 - y0, "5ab4e8", "c8e8f8")
    else:
        grad(c, x0, y0, x1 - x0, y1 - y0, "2a2c3a", "1a1b24")
        line(c, ((x0 + (x1 - x0) * .1, y0 + (y1 - y0) * .9), (x0 + (x1 - x0) * .4, y0 + (y1 - y0) * .1)), "ffffff", 3, .12)
    return round(x0), round(y0), round(x1), round(y1)


def counter(c, xm0, xm1, z, dm=.6, hm=COUNTER_M, body="f4f0e6", top="c8c0b4", doors=True, handle="8a8a96", drawers=True):
    """Kitchen base cabinets with a worktop, front at z. Returns the top (x0, x1, y_front)."""
    z0, z1 = z, z + dm
    box3(c, xm0, xm1, z0 + .05, z1, 0, .1, dk(body, .35))
    box3(c, xm0, xm1, z0 + .03, z1, .1, hm - .04, body)
    box3(c, xm0 - .02, xm1 + .02, z0, z1, hm - .04, hm, top, top=lt(top, .15))
    if doors:
        n = max(1, round((xm1 - xm0) / .6))
        wd = (xm1 - xm0) / n
        for k in range(n):
            a = xm0 + k * wd
            if drawers:
                quad(c, a + .03, a + wd - .03, hm - .24, hm - .08, z0 + .03, lt(body, .2), 1.5)
                x_, y_ = pt(a + wd / 2, hm - .16, z0 + .03)
                line(c, ((x_ - .08 * pz(z0), y_), (x_ + .08 * pz(z0), y_)), handle, 3)
            quad(c, a + .03, a + wd - .03, .14, hm - .28, z0 + .03, lt(body, .2), 1.5)
            x_, y_ = pt(a + wd - .1 if k % 2 == 0 else a + .1, hm - .4, z0 + .03)
            line(c, ((x_, y_), (x_, y_ + .14 * pz(z0))), handle, 3)
    x0, y0 = pt(xm0, hm, z0)
    x1, _ = pt(xm1, hm, z0)
    return round(x0), round(x1), round(y0)


def shelf_unit(c, xm, z, wm=1.0, hm=1.9, dm=.35, col="c99a5e", seed=0, fill="books"):
    """Bookcase / shelving against a wall, front at z."""
    box3(c, xm - wm / 2, xm + wm / 2, z, z + dm, 0, hm, col)
    x0, y0 = pt(xm - wm / 2 + .04, hm - .04, z)
    x1, y1 = pt(xm + wm / 2 - .04, .06, z)
    rect(c, x0, y0, x1 - x0, y1 - y0, dk(col, .35))
    n = max(2, int(hm / .38))
    rng = random.Random(seed)
    for k in range(n):
        h0 = .06 + k * (hm - .1) / n
        quad(c, xm - wm / 2 + .04, xm + wm / 2 - .04, h0, h0 + .03, z, col, 1.5)
        if fill == "books":
            shelf_books(c, xm - wm / 2 + .06, xm + wm / 2 - .06, h0 + .03 + .001, z - .001, seed * 10 + k, col)
        elif fill == "boxes":
            a = xm - wm / 2 + .08
            while a < xm + wm / 2 - .3:
                bw = rng.uniform(.2, .35)
                quad(c, a, a + bw, h0 + .03, h0 + .03 + rng.uniform(.15, .28), z, rng.choice(("e8d0a8", "c8a878", "f4e4c8")), 1.5)
                a += bw + .04


def plant_floor(c, xm, z, hm=1.2, seed=0, pot="d88a5a"):
    bigplant(c, xm, z, hm, seed, pot)


def lamp_floor(L, layer, xm, z, hm=1.6, shade="f7e6c0", on=True):
    c = L.ctx[layer]
    x, y = pt(xm, 0, z)
    p = pz(z)
    oval(c, x, y, .16 * p, .04 * p, "4a4a56", 1.5)
    line(c, ((x, y), (x, y - hm * p)), "4a4a56", .025 * p)
    poly(c, [(x - .14 * p, y - hm * p - .05 * p), (x + .14 * p, y - hm * p - .05 * p), (x + .2 * p, y - (hm - .25) * p),
             (x - .2 * p, y - (hm - .25) * p)], shade, 2)
    if on:
        L.light(layer, x, y - (hm - .1) * p, .9 * p, "ffd89a", .8)
        L.light("mid", x, y, 1.6 * p, "ffd89a", .4)


def bin_(c, xm, z, col="8a8a96", hm=.6, wm=.4):
    box3(c, xm - wm / 2, xm + wm / 2, z, z + wm, 0, hm, col)
    quad(c, xm - wm / 2 - .02, xm + wm / 2 + .02, hm - .06, hm, z - .01, dk(col, .15), 1.5)


def backpack(c, xm, z, col="ef8a6b"):
    x, y = pt(xm, 0, z)
    p = pz(z)
    box(c, x - .15 * p, y - .4 * p, .3 * p, .4 * p, col, .08 * p, 2)
    box(c, x - .11 * p, y - .2 * p, .22 * p, .14 * p, dk(col, .1), .04 * p, 1.5)
    c.new_path(); c.arc(x, y - .4 * p, .07 * p, math.pi, math.tau)
    c.set_source_rgb(*I.C(dk(col, .2))); c.set_line_width(.025 * p); c.stroke()


def ball(c, xm, z, r=.11, col="ef7a3a"):
    x, y = pt(xm, r, z)
    p = pz(z)
    fshadow(c, xm, z, r * 2, .25)
    oval(c, x, y, r * p, r * p, col, 2)
    line(c, ((x - r * p, y), (x + r * p, y)), dk(col, .4), 1.5)
    line(c, ((x, y - r * p), (x, y + r * p)), dk(col, .4), 1.5)


# ------------------------------------------------------------------ exterior kit
def ground_band(c, z0, z1, top, bot, xm0=-200, xm1=200):
    """Flat ground strip between distances z1 (far) and z0 (near)."""
    y_far = pt(0, 0, z1)[1]
    y_near = pt(0, 0, z0)[1] if z0 > .3 else H + 10
    grad(c, -20, y_far, W + 40, y_near - y_far + 1, top, bot)


def road(c, z0, z1, col="6a6a78", lines="f4f0e0", lane_z=None, dashes=True):
    """Road running across the frame between z1 (far kerb) and z0 (near kerb), centre dashes."""
    y1 = pt(0, 0, z1)[1]
    y0 = pt(0, 0, z0)[1]
    grad(c, -20, y1, W + 40, y0 - y1, dk(col, .05), col)
    zm = lane_z or (z0 + z1) / 2
    if dashes:
        xm = -60
        while xm < 60:
            hquad(c, xm, xm + 2.0, zm - .06, zm + .06, 0, lines, 0, out=False)
            xm += 4.5


def kerb(c, z, col="c8c4bc", hm=.14, dz=.2):
    y_top = pt(0, hm, z + dz)[1]
    y_b = pt(0, 0, z)[1]
    y_f = pt(0, hm, z)[1]
    rect(c, -20, y_top, W + 40, y_f - y_top, lt(col, .1))
    rect(c, -20, y_f, W + 40, y_b - y_f, dk(col, .08))
    line(c, ((-20, y_f), (W + 20, y_f)), dk(col, .25), 2)


def sidewalk(c, z0, z1, col="d8d2c8", slab=1.2):
    y1 = pt(0, 0, z1)[1]
    y0 = pt(0, 0, z0)[1] if z0 > .3 else H + 10
    grad(c, -20, y1, W + 40, y0 - y1, dk(col, .03), col)
    xm = -80
    while xm < 80:
        line(c, (pt(xm, 0, z1), pt(xm, 0, max(z0, .5))), dk(col, .12), 1.6, .8)
        xm += slab
    zz = z1
    while zz > max(z0, .6):
        line(c, (pt(-80, 0, zz), pt(80, 0, zz)), dk(col, .12), 1.6, .8)
        zz -= slab


def streetlamp(L, layer, xm, z, hm=4.2, col="3a4050", on=None):
    c = L.ctx[layer]
    x, y = pt(xm, 0, z)
    p = pz(z)
    fshadow(c, xm, z, .5, .2)
    box(c, x - .08 * p, y - .3 * p, .16 * p, .3 * p, col, 3, 1.5)
    line(c, ((x, y - .3 * p), (x, y - hm * p)), col, .07 * p)
    line(c, ((x, y - hm * p), (x + .5 * p, y - (hm + .1) * p)), col, .05 * p)
    lx, ly = x + .55 * p, y - (hm + .02) * p
    poly(c, [(lx - .22 * p, ly - .05 * p), (lx + .22 * p, ly - .05 * p), (lx + .12 * p, ly + .1 * p), (lx - .12 * p, ly + .1 * p)],
         col, 1.5)
    oval(c, lx, ly + .1 * p, .1 * p, .03 * p, "fff2c0", 1, out=False)
    if on is None:
        on = L.tod in ("night", "dusk")
    if on:
        L.light(layer, lx, ly + .12 * p, 1.2 * p, "ffd27a", .9)
        L.light("mid", lx, y, 2.2 * p, "ffd27a", .45)


def tree3(c, xm, z, hm=5., seed=0, cols=("6aa04e", "8cc066", "4f8a42"), trunk="8a6450", kind="round"):
    """Tree standing at (xm, z), hm metres tall. kind: round | pine | birch."""
    x, y = pt(xm, 0, z)
    p = pz(z)
    rng = random.Random(seed)
    shadow(c, x, y, hm * .3 * p, .18)
    if kind == "pine":
        line(c, ((x, y), (x, y - hm * .25 * p)), trunk, .22 * p)
        n = 5
        for k in range(n):
            u = k / n
            w = hm * .32 * (1 - u * .8) * p
            yb = y - hm * (.15 + u * .7) * p
            poly(c, [(x - w, yb), (x + w, yb), (x + w * .1, yb - hm * .3 * p), (x - w * .1, yb - hm * .3 * p)],
                 cols[k % len(cols)], 2)
            poly(c, [(x - w * .5, yb - 4), (x, yb - hm * .26 * p), (x - w * .05, yb - 4)], lt(cols[k % len(cols)], .15), 0, .6,
                 out=False)
        poly(c, [(x - hm * .06 * p, y - hm * .8 * p), (x + hm * .06 * p, y - hm * .8 * p), (x, y - hm * p)], cols[0], 2)
        return
    tw = hm * .045 * p
    poly(c, [(x - tw, y), (x - tw * .6, y - hm * .5 * p), (x + tw * .6, y - hm * .5 * p), (x + tw, y)],
         "e8e4dc" if kind == "birch" else trunk, 2)
    if kind == "birch":
        for k in range(5):
            line(c, ((x - tw * .5, y - hm * (.08 + k * .09) * p), (x + tw * .2, y - hm * (.08 + k * .09) * p)), "3a3a3a", 2)
    for a in (-.9, .9):
        line(c, ((x, y - hm * .4 * p), (x + a * hm * .12 * p, y - hm * .58 * p)), trunk, tw * .5)
    cr = hm * .24 * p
    cy = y - hm * .68 * p
    for _ in range(10):
        a = rng.uniform(0, math.tau)
        r = rng.uniform(.5, .75) * cr
        oval(c, x + math.cos(a) * cr * .7, cy + math.sin(a) * cr * .55, r, r * .9, rng.choice(cols), 2)
    oval(c, x, cy - cr * .15, cr * .8, cr * .7, cols[1], 2)
    for _ in range(7):
        oval(c, x + rng.uniform(-.7, .4) * cr, cy - rng.uniform(.1, .8) * cr, cr * .14, cr * .1, lt(cols[1], .3), 1, .8,
             out=False)


def bush3(c, xm, z, wm=1.2, hm=.8, seed=0, cols=("5f9e48", "7ab85a", "4c8a3e"), flowers=None):
    x, y = pt(xm, 0, z)
    p = pz(z)
    rng = random.Random(seed)
    shadow(c, x, y, wm * .55 * p, .2)
    for k in range(7):
        u = (k + .5) / 7
        r = rng.uniform(.25, .38) * wm * p
        oval(c, x - wm / 2 * p + u * wm * p, y - hm * p * (.35 + .3 * math.sin(math.pi * u)), r, r * .85, rng.choice(cols), 2)
    rect(c, x - wm * .45 * p, y - hm * .35 * p, wm * .9 * p, hm * .35 * p, cols[2])
    if flowers:
        for _ in range(int(wm * 6)):
            oval(c, x + rng.uniform(-.4, .4) * wm * p, y - rng.uniform(.25, .85) * hm * p, .045 * p, .045 * p,
                 rng.choice(flowers), 1)


def fence_picket(c, xm0, xm1, z, hm=1.0, col="ffffff"):
    xm = xm0
    rail = dk(col, .1)
    quad(c, xm0, xm1, hm * .25, hm * .32, z + .03, rail, 1.5)
    quad(c, xm0, xm1, hm * .68, hm * .75, z + .03, rail, 1.5)
    while xm < xm1:
        x0, y1 = pt(xm, 0, z)
        x1, _ = pt(xm + .09, 0, z)
        p = pz(z)
        poly(c, [(x0, y1), (x0, y1 - hm * p * .9), ((x0 + x1) / 2, y1 - hm * p), (x1, y1 - hm * p * .9), (x1, y1)], col, 1.5)
        xm += .16


def car_side(c, xm, z, col="d9503f", d=1, lm=4.2, kind="hatch"):
    """Parked car seen from the side (real size: 4.2 m long, 1.5 m tall), wheels on floor point z. d = facing."""
    x, y = pt(xm, 0, z)
    p = pz(z)
    L_ = lm * p
    hb = 1.45 * p
    halo(c, x, y, L_ * .55, .12 * p, "2a2030", .3)
    s = d
    # body lower
    pts = [(x - s * L_ * .5, y - .3 * p), (x - s * L_ * .5, y - .8 * p), (x - s * L_ * .38, y - .9 * p),
           (x + s * L_ * .3, y - .95 * p), (x + s * L_ * .5, y - .75 * p), (x + s * L_ * .5, y - .3 * p)]
    poly(c, pts, col, 2.5)
    # cabin
    cab = [(x - s * L_ * .42, y - .9 * p), (x - s * L_ * .3, y - hb), (x + s * L_ * .08, y - hb), (x + s * L_ * .26, y - .95 * p)]
    poly(c, cab, col, 2.5)
    win = [(x - s * L_ * .38, y - .95 * p), (x - s * L_ * .28, y - (hb - .07 * p)), (x + s * L_ * .07, y - (hb - .07 * p)),
           (x + s * L_ * .21, y - .97 * p)]
    poly(c, win, "34405a", 2)
    line(c, ((x - s * L_ * .1, y - .96 * p), (x - s * L_ * .1, y - (hb - .07 * p))), "1d1d26", .05 * p)
    line(c, ((x - s * L_ * .25, y - 1.0 * p), (x - s * L_ * .18, y - 1.3 * p)), "ffffff", 3, .4)
    line(c, ((x - s * L_ * .48, y - .7 * p), (x + s * L_ * .48, y - .72 * p)), dk(col, .25), 2)
    rect(c, min(x - s * L_ * .5, x + s * L_ * .5), y - .38 * p, L_, .1 * p, "2a2a34")
    box(c, x + s * L_ * .44 - .08 * p, y - .78 * p, .16 * p, .1 * p, "fff2c0", 3, 1.5)
    box(c, x - s * L_ * .5 - .03 * p * s, y - .8 * p, .1 * p, .14 * p, "e03a2a", 3, 1.5)
    box(c, x - s * L_ * .02, y - .78 * p, .14 * p, .04 * p, "c8c8d0", 2, 1)
    for wx in (-.31, .31):
        cx = x + s * L_ * wx
        c.new_path(); c.arc(cx, y - .32 * p, .4 * p, math.pi, math.tau)
        c.set_source_rgb(*I.C("1d1d26")); c.fill()
        oval(c, cx, y - .32 * p, .32 * p, .32 * p, "2a2a30", 2)
        oval(c, cx, y - .32 * p, .19 * p, .19 * p, "c8ccd4", 2)
        for k in range(5):
            a = k * math.tau / 5
            line(c, ((cx, y - .32 * p), (cx + math.cos(a) * .17 * p, y - .32 * p + math.sin(a) * .17 * p)), "8a8e98", 2)
        oval(c, cx, y - .32 * p, .05 * p, .05 * p, "6a6e78", 1)


def hydrant(c, xm, z, col="d9503f"):
    x, y = pt(xm, 0, z)
    p = pz(z)
    box(c, x - .12 * p, y - .55 * p, .24 * p, .55 * p, col, 4, 2)
    oval(c, x, y - .58 * p, .13 * p, .08 * p, dk(col, .1), 2)
    box(c, x - .2 * p, y - .38 * p, .4 * p, .1 * p, dk(col, .05), 3, 2)
    box(c, x - .16 * p, y - .06 * p, .32 * p, .06 * p, dk(col, .1), 2, 1.5)


def mailbox(c, xm, z, col="2f6aa8"):
    x, y = pt(xm, 0, z)
    p = pz(z)
    line(c, ((x, y), (x, y - .95 * p)), "6a5040", .07 * p)
    box(c, x - .25 * p, y - 1.2 * p, .5 * p, .26 * p, col, .1 * p, 2)
    line(c, ((x + .2 * p, y - 1.18 * p), (x + .2 * p, y - 1.38 * p)), "d9503f", .03 * p)
    box(c, x + .2 * p, y - 1.4 * p, .1 * p, .07 * p, "d9503f", 2, 1)


def sign_post(c, xm, z, text, col="2f8a5a", hm=2.4, wm=1.1, txt="ffffff"):
    x, y = pt(xm, 0, z)
    p = pz(z)
    line(c, ((x, y), (x, y - hm * p)), "7a7e88", .06 * p)
    box(c, x - wm / 2 * p, y - (hm + .1) * p, wm * p, .36 * p, col, 4, 2)
    label(c, text, x, y - (hm - .1) * p, .17 * p, txt)


def traffic_light(L, layer, xm, z, hm=3.0, lit="g"):
    c = L.ctx[layer]
    x, y = pt(xm, 0, z)
    p = pz(z)
    line(c, ((x, y), (x, y - hm * p)), "3a4050", .08 * p)
    box(c, x - .17 * p, y - (hm + .85) * p, .34 * p, .9 * p, "2a2e3a", 5, 2)
    for k, (cl, key) in enumerate((("e03a2a", "r"), ("f2b733", "y"), ("3ac060", "g"))):
        on = key == lit
        oval(c, x, y - (hm + .7 - k * .28) * p, .1 * p, .1 * p, cl if on else dk(cl, .6), 1.5)
        if on:
            L.light(layer, x, y - (hm + .7 - k * .28) * p, .4 * p, cl, .9)


def awning(c, xm0, xm1, hm, z, cols=("d9503f", "fff4dc"), depth=.9):
    n = max(4, int((xm1 - xm0) / .4))
    for k in range(n):
        a, b = xm0 + (xm1 - xm0) * k / n, xm0 + (xm1 - xm0) * (k + 1) / n
        pts = [pt(a, hm, z), pt(b, hm, z), pt(b, hm - .45, z - depth), pt(a, hm - .45, z - depth)]
        poly(c, pts, cols[k % 2], 1.5)
    for k in range(n):
        a = xm0 + (xm1 - xm0) * (k + .5) / n
        x_, y_ = pt(a, hm - .45, z - depth)
        c.new_path(); c.arc(x_, y_, (xm1 - xm0) / n / 2 * pz(z - depth), 0, math.pi)
        c.set_source_rgb(*I.C(cols[k % 2])); c.fill_preserve()
        c.set_source_rgb(*I.C(dk(cols[k % 2], .3))); c.set_line_width(1.5); c.stroke()


EXTRA_TOPS = ("ef8a6b", "f7d77a", "9cbf7a", "c7b2e0", "f4a3b4", "e9e2d0", "c8714f", "9a6b8f", "8a8a96", "6a8a6a", "d9a05a",
              "b05a5a")
EXTRA_HAIR = (None, None, "bun", "cap", "beanie", "long", "curly", "braids")


def extra(c, xm, z, rng, face=None, pose=None, hm=None, top=None):
    """One background person (ifnlib rig, standing) at (xm, z). Never hero blue."""
    x, y = pt(xm, 0, z)
    p = pz(z)
    hair = rng.choice(EXTRA_HAIR)
    ch = I.Ch("X", top or rng.choice(EXTRA_TOPS), pants=rng.choice(("2b2b41", "3a3a4a", "4a3a30", "5a5a6a")),
              hair=hair, hair_col=rng.choice(("3a2418", "1a1410", "6a4a2a", "c8a060")),
              head=rng.choice(("1b1820", "1b1820", "3a2a24")))
    q = dict(face=rng.uniform(-.8, .8) if face is None else face, emo=rng.choice(("neutral", "smile", "happy")))
    q.update(pose or {})
    I.draw_char(c, ch, x, y, (hm or rng.uniform(1.55, 1.78)) * p, q)


def people_row(c, z, xm0, xm1, rng, dense=1., gap=None, face=None):
    """A loose row of standing background extras at distance z."""
    xm = xm0 + rng.uniform(0, .8)
    while xm < xm1:
        if not (gap and gap[0] < xm < gap[1]):
            extra(c, xm, z + rng.uniform(-.3, .3), rng, face)
        xm += rng.uniform(1.2, 2.6) / dense


def crowd_rows(c, z, xm0, xm1, rng, dense=1., arms=0., gap=None, cols=None):
    """Seated spectators (stands): torso + ball head only; rows must sit behind a stand/railing edge."""
    p = pz(z)
    x0 = pt(xm0, 0, z)[0]
    x1 = pt(xm1, 0, z)[0]
    yb = pt(0, 0, z)[1]
    S.crowd(c, x0, x1, yb - .55 * p, .2 * p, rng, cols or EXTRA_TOPS, dense, arms, gap=gap)


# ------------------------------------------------------------------ signage + ceiling dressing
def banner(c, xm, hm, z, wm, hh, text, col, txt="ffffff", font_k=.62):
    """Camera-facing banner/sign with text fitted inside (hm = bottom)."""
    x0, y0, x1, y1 = quad(c, xm - wm / 2, xm + wm / 2, hm, hm + hh, z, col, 2)
    w, h = x1 - x0, y1 - y0
    size = min(h * font_k, w / max(1, len(text)) * 1.42)
    label(c, text, (x0 + x1) / 2, y0 + h / 2 + size * .36, size, txt)
    return x0, y0, x1, y1


def pennants(c, xm0, xm1, z, hm, cols=("ef8a6b", "f7d77a", "9cbf7a", "c7b2e0", "f4a3b4"), sag=.25, n=None, size=.22):
    """String of triangle flags hanging between two points at height hm, distance z."""
    p = pz(z)
    n = n or max(4, int((xm1 - xm0) / (size * 1.3)))
    pts = []
    for k in range(41):
        u = k / 40
        pts.append(pt(xm0 + (xm1 - xm0) * u, hm - sag * math.sin(math.pi * u), z))
    line(c, pts, "6a5a5a", max(1.5, .012 * p))
    for i in range(n):
        u = (i + .5) / n
        x_, y_ = pt(xm0 + (xm1 - xm0) * u, hm - sag * math.sin(math.pi * u), z)
        poly(c, [(x_ - size * .45 * p, y_), (x_ + size * .45 * p, y_), (x_, y_ + size * p)], cols[i % len(cols)], 1.2)


def vent(c, xm, z, ceil, wm=.6, dm=.6):
    hquad(c, xm - wm / 2, xm + wm / 2, z - dm / 2, z + dm / 2, ceil - .005, "e4e2dc", 1.5)
    for k in range(1, 5):
        zz = z - dm / 2 + dm * k / 5
        line(c, (pt(xm - wm / 2 + .04, ceil - .006, zz), pt(xm + wm / 2 - .04, ceil - .006, zz)), "b8b6b0", 1.2)


def side_panel(c, xm, z0, z1, h0, h1, col, kind="poster", seed=0):
    """Poster / notice board / framed picture in a side-wall plane x = xm, with simple content."""
    rng = random.Random(seed)
    sg = 1 if xm < 0 else -1
    sidequad(c, xm + sg * .005, z0, z1, h0, h1, "fffdf6" if kind == "poster" else dk(col, .3), 1.8)
    sidequad(c, xm + sg * .01, z0 + .05, z1 - .05, h0 + .05, h1 - .05, col, 1.2)
    if kind == "poster":
        zm = (z0 + z1) / 2
        x_, y_ = pt(xm + sg * .012, h0 + (h1 - h0) * .62, zm)
        q = pz(zm)
        oval(c, x_, y_, .05 * q, (h1 - h0) * .18 * q, lt(col, .45), 1.2)
        for j in range(3):
            hh = h0 + (h1 - h0) * (.32 - j * .08)
            line(c, (pt(xm + sg * .012, hh, z0 + .12), pt(xm + sg * .012, hh, z1 - .15 - .1 * j)), lt(col, .55), 2)
    else:                                   # notice board with papers
        for k in range(5):
            za = z0 + .1 + rng.uniform(0, max(.01, z1 - z0 - .45))
            ha = h0 + .08 + rng.uniform(0, max(.01, h1 - h0 - .4))
            sidequad(c, xm + sg * .015, za, za + .28, ha, ha + .26, rng.choice(("fffdf6", "fff4b8", "f4d4e0", "d4ecf8")), 1)


def side_clock(c, xm, hm, z, r=.17):
    sg = 1 if xm < 0 else -1
    x_, y_ = pt(xm + sg * .01, hm, z)
    q = pz(z)
    rx = r * q * .35
    oval(c, x_, y_, rx * 1.15, r * q * 1.1, "c8714f", 2)
    oval(c, x_, y_, rx, r * q * .95, "fffdf6", 1.5)
    line(c, ((x_, y_), (x_, y_ - r * q * .6)), INK, 2.5)
    line(c, ((x_, y_), (x_ + rx * .5, y_ + r * q * .15)), INK, 2.5)


# ------------------------------------------------------------------ buildings + street furniture
def facade(c, xm0, xm1, z, hm, col, floors=2, win="cfe8f2", win_w=1.2, win_gap=.9, trim=None, depth=8., roof=None,
           tod="day", rng=None, lit=.0, ground_h=0., skip=None):
    """Building front at distance z (box `depth` deep, side face visible), window grid per floor, cornice."""
    trim = trim or lt(col, .35)
    box3(c, xm0, xm1, z, z + depth, 0, hm, col)
    quad(c, xm0 - .15, xm1 + .15, hm - .35, hm, z - .05, trim, 2)
    if roof:
        box3(c, xm0 - .1, xm1 + .1, z - .1, z + depth, hm, hm + .15, roof)
    fh = (hm - .6 - ground_h) / floors
    rng = rng or random.Random(int(xm0 * 7 + z))
    for fl_ in range(floors):
        h0 = ground_h + .9 + fl_ * fh
        xm = xm0 + win_gap
        while xm + win_w <= xm1 - win_gap + .01:
            if not (skip and skip[0] - .1 < xm + win_w / 2 < skip[1] + .1):
                on = rng.random() < lit
                quad(c, xm - .06, xm + win_w + .06, h0 - .06, h0 + fh * .55 + .06, z - .01, trim, 1.5)
                quad(c, xm, xm + win_w, h0, h0 + fh * .55, z - .02, "ffd98a" if on else win, 1.5)
                line(c, (pt(xm + win_w / 2, h0, z - .02), pt(xm + win_w / 2, h0 + fh * .55, z - .02)), trim, 2)
                if not on:
                    line(c, (pt(xm + .15, h0 + fh * .45, z - .02), pt(xm + .4, h0 + fh * .12, z - .02)), "ffffff", 2, .5)
            xm += win_w + win_gap
    return fh


def bus_shelter(c, xm, z, wm=2.6, frame="5a6a7a", glass="d4ecf8", roof="4a5a6a", bench_col="b98a5a", ad=None):
    """Bus shelter open to the camera: back glass + side glass, roof at 2.4 m, bench inside. Returns seats, floor y."""
    zb = z + .55
    fshadow(c, xm, z, wm + .4, .25)
    for s in (-1, 1):
        leg(c, xm + s * wm / 2, zb, 2.4, .07, frame)
    quad(c, xm - wm / 2, xm + wm / 2, .15, 2.2, zb, glass, 2, a=.55)
    if ad:
        quad(c, xm + wm / 2 - .95, xm + wm / 2 - .1, .5, 1.9, zb - .01, ad[0], 2)
        x_, y_ = pt(xm + wm / 2 - .52, 1.45, zb - .02)
        label(c, ad[1], x_, y_, .13 * pz(zb), "ffffff")
    seats, fy = bench(c, xm, z + .3, wm - .6, bench_col, "4a4a56", back=False, dm=.38)
    for s in (-1, 1):
        sidequad(c, xm + s * wm / 2, z - .2, zb, .15, 2.2, glass, 2, a=.45)
        line(c, (pt(xm + s * wm / 2, 0, z - .2), pt(xm + s * wm / 2, 2.4, z - .2)), frame, max(3, .07 * pz(z)))
    box3(c, xm - wm / 2 - .15, xm + wm / 2 + .15, z - .3, zb + .05, 2.4, 2.52, roof)
    return seats, fy


def bus_stop_sign(c, xm, z, text="BUS", col="2f6aa8"):
    x, y = pt(xm, 0, z)
    p = pz(z)
    line(c, ((x, y), (x, y - 2.5 * p)), "7a7e88", .06 * p)
    oval(c, x, y - 2.65 * p, .28 * p, .28 * p, col, 2)
    oval(c, x, y - 2.65 * p, .22 * p, .22 * p, "ffffff", 1.2)
    label(c, text, x, y - 2.58 * p, .17 * p, col)
    box(c, x - .14 * p, y - 2.15 * p, .28 * p, .4 * p, "ffffff", 2, 1.5)
    for k in range(3):
        line(c, ((x - .09 * p, y - (2.05 - k * .1) * p), (x + .09 * p, y - (2.05 - k * .1) * p)), "8a8a96", 1.5)


def school_bus(c, xm, z, d=1, col="f2b733", lm=10.0):
    """School bus side view, 10 m x 2.9 m, wheels on floor depth z, front toward d. Text never mirrored."""
    x, y = pt(xm, 0, z)
    p = pz(z)
    L_ = lm * p
    rear, front = x - d * L_ / 2, x + d * L_ / 2
    hood = 1.3 * p
    halo(c, x, y, L_ * .55, .14 * p, "2a2030", .3)
    body_end = front - d * hood

    def X_(u):          # u in metres from the rear
        return rear + d * u * p
    poly(c, [(rear, y - .45 * p), (rear, y - 2.75 * p), (X_(.15), y - 2.9 * p), (body_end - d * .1 * p, y - 2.9 * p),
             (body_end, y - 2.75 * p), (body_end, y - .45 * p)], col, 2.5)
    poly(c, [(body_end, y - .45 * p), (body_end, y - 1.55 * p), (front - d * .25 * p, y - 1.5 * p), (front, y - 1.2 * p),
             (front, y - .45 * p)], col, 2.5)
    # windows row
    for k in range(7):
        u = .5 + k * 1.15
        a, b = sorted((X_(u), X_(u + .95)))
        box(c, a, y - 2.45 * p, b - a, .75 * p, "34405a", 3, 1.5)
        line(c, ((a + 6, y - 2.35 * p), (a + (b - a) * .4, y - 1.8 * p)), "ffffff", 2, .35)
    a, b = sorted((X_(lm - 1.3 - .95), X_(lm - 1.3 - .1)))
    box(c, a, y - 2.6 * p, b - a, 2.1 * p, "34405a", 3, 1.5)                    # front door
    line(c, (((a + b) / 2, y - 2.6 * p), ((a + b) / 2, y - .5 * p)), dk(col, .3), 2)
    for hh in (1.55, 1.05, .7):
        line(c, ((rear, y - hh * p), (body_end, y - hh * p)), "2a2a30", .05 * p)
    tx = (X_(.5) + X_(7.5)) / 2
    label(c, "SCHOOL BUS", tx, y - 1.18 * p, .3 * p, "1a1a20")
    # stop arm (octagon) folded on the side, mirrors, lights
    sx = X_(lm - 3.0)
    c.save(); c.translate(sx, y - 1.95 * p)
    c.new_path()
    for i in range(8):
        a = math.pi / 8 + i * math.tau / 8
        c.line_to(math.cos(a) * .22 * p, math.sin(a) * .22 * p)
    c.close_path(); fin(c, "d9503f", 1.5)
    c.restore()
    label(c, "STOP", sx, y - 1.91 * p, .1 * p, "ffffff")
    for u in (.3, lm - 1.45):
        oval(c, X_(u), y - 2.78 * p, .08 * p, .06 * p, "e03a2a" if u < 1 else "f28a2a", 1.2)
    box(c, min(front, front - d * .12 * p), y - 1.05 * p, .12 * p, .16 * p, "fff2c0", 2, 1.2)
    rect(c, min(rear, front), y - .5 * p, L_, .1 * p, "2a2a30")
    for u in (1.9, lm - 2.2):
        cx = X_(u)
        c.new_path(); c.arc(cx, y - .5 * p, .58 * p, math.pi, math.tau)
        c.set_source_rgb(*I.C("1d1d26")); c.fill()
        oval(c, cx, y - .48 * p, .48 * p, .48 * p, "2a2a30", 2)
        oval(c, cx, y - .48 * p, .26 * p, .26 * p, "c8ccd4", 2)
        oval(c, cx, y - .48 * p, .08 * p, .08 * p, "6a6e78", 1)
    return dict(door=(round((a + b) / 2), round(y)), front=round(front), rear=round(rear))


def flagpole(c, xm, z, hm=8., flag=("d9503f", "fff4dc", "2f6aa8")):
    x, y = pt(xm, 0, z)
    p = pz(z)
    box(c, x - .3 * p, y - .25 * p, .6 * p, .25 * p, "c8c4bc", 3, 1.5)
    line(c, ((x, y - .2 * p), (x, y - hm * p)), "c8ccd4", .08 * p)
    oval(c, x, y - hm * p, .1 * p, .1 * p, "f2c330", 1)
    fw, fh = 1.8 * p, 1.1 * p
    yt = y - (hm - .25) * p
    # school / club flag (never a real national flag): field + border stripe + round emblem
    pts = [(x, yt)]
    for k in range(9):
        u = (k + 1) / 9
        pts.append((x + fw * u, yt + .1 * p * u + math.sin(u * 5) * .05 * p))
    pts += [(x + fw, yt + fh + .1 * p), (x, yt + fh)]
    poly(c, pts, flag[0], 1.5)
    poly(c, [(x, yt + fh * .78), (x + fw, yt + fh * .88), (x + fw, yt + fh + .1 * p), (x, yt + fh)], flag[1], 1)
    oval(c, x + fw * .45, yt + fh * .42, .26 * p, .26 * p, flag[1], 1.5)
    oval(c, x + fw * .45, yt + fh * .42, .14 * p, .14 * p, flag[2], 1.2)


def path_strip(c, xm0, xm1, z0, z1, col, joints=1.0):
    """Paved path on the ground going into the distance (z0 near .. z1 far)."""
    hquad(c, xm0, xm1, z0, z1, .002, col, 1.5)
    zz = z1
    while zz > z0:
        line(c, (pt(xm0, .003, zz), pt(xm1, .003, zz)), dk(col, .12), 1.5)
        zz -= joints


def hedge3(c, xm0, xm1, z, hm=.9, col="6aa04e", depth=.6):
    box3(c, xm0, xm1, z, z + depth, 0, hm, col, top=lt(col, .12))
    rng = random.Random(int(xm0 * 3 + z))
    xm = xm0 + .2
    while xm < xm1 - .1:
        x_, y_ = pt(xm, hm, z + .1)
        q = pz(z)
        oval(c, x_, y_, .22 * q, .1 * q, lt(col, .18), 1, .8, out=False)
        xm += rng.uniform(.35, .6)


def bicycle(c, xm, z, col="d9503f", d=1, r=.34):
    """Bicycle side view (1.7 m long), wheels on floor depth z."""
    x, y = pt(xm, 0, z)
    p = pz(z)
    R_ = r * p
    bx, fx = x - d * .55 * p, x + d * .55 * p
    for wx in (bx, fx):
        oval(c, wx, y - R_, R_, R_, "2a2a30", 2, out=True)
        oval(c, wx, y - R_, R_ * .82, R_ * .82, lt(col, .85), 1, out=True)
        for k in range(8):
            a = k * math.pi / 8
            line(c, ((wx - math.cos(a) * R_ * .8, y - R_ - math.sin(a) * R_ * .8), (wx + math.cos(a) * R_ * .8, y - R_ + math.sin(a) * R_ * .8)),
                 "b8bcc4", 1)
    cx, cy = x - d * .05 * p, y - R_                      # crank
    sx, sy = x - d * .2 * p, y - .85 * p                  # seat post top
    hx, hy = x + d * .42 * p, y - .92 * p                 # head tube top
    w = max(3, .035 * p)
    line(c, ((bx, y - R_), (cx, cy)), col, w)
    line(c, ((bx, y - R_), (sx, sy)), col, w)
    line(c, ((cx, cy), (sx, sy)), col, w)
    line(c, ((cx, cy), (hx, hy + .12 * p)), col, w)
    line(c, ((sx, sy + .05 * p), (hx, hy + .05 * p)), col, w)
    line(c, ((hx, hy), (fx, y - R_)), col, w)
    line(c, ((hx, hy), (hx - d * .05 * p, hy - .1 * p)), "4a4a56", w)
    line(c, ((hx - d * .1 * p, hy - .1 * p), (hx + d * .05 * p, hy - .12 * p)), "2a2a30", w * 1.2)
    box(c, sx - .12 * p, sy - .05 * p, .24 * p, .06 * p, "2a2a30", 3, 1)
    oval(c, cx, cy, .06 * p, .06 * p, "4a4a56", 1)
    return dict(seat=(round(sx), round(sy - .05 * p)), bars=(round(hx), round(hy - .11 * p)))


def bike_rack(c, xm, z, n=4, bikes=(("d9503f", 1), ("5aa0c8", -1)), metal="8a8e98"):
    p = pz(z)
    for k in range(n):
        xa = xm - n * .35 + k * .7
        x0, y0 = pt(xa - .25, 0, z)
        x1, _ = pt(xa + .25, 0, z)
        c.new_path(); c.move_to(x0, y0); c.line_to(x0, y0 - .6 * p)
        c.arc((x0 + x1) / 2, y0 - .6 * p, (x1 - x0) / 2, math.pi, math.tau)
        c.line_to(x1, y0)
        c.set_source_rgb(*I.C(metal)); c.set_line_width(max(3, .045 * p)); c.stroke()
    for k, (col, d) in enumerate(bikes):
        bicycle(c, xm - n * .35 + (k * 2 + .5) * .7, z - .15, col, d)
