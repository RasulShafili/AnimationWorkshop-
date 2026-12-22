"""No Look, festival family: shared pieces drawn in metres (meadow, trees, fence, crane, camera ...). Used by the nl_fest_<view>.py files."""
import math
import random

import cairo

import nl_fest_core as Z
import nl_fest_crowd as CR
from nl_fest_core import (CORAL, TURQ, GOLD, CREAM, NAVY, BERRY, LEAF, PLUM, SAND, WOOD, STONE, TAU, W, H, K, S, N, R, SL, I, INK, HillCam, Fest, at, balloon, bake,
                          bulbs, cam, dk, fleet, gc, get, glow, grad, halo, hexmix, label, line, lit, live, lt, oval, picture, pic, poly, rect, resolve, stamp, strings, view)



def sky(L, tod, hz, seed=3, moon=None, sun=None, clouds=None):
    """moon = (x, y, r) at night: only in views toward the church tower. sun = the same at dusk: only behind the hill (views toward the crowd)."""
    R.sky_layer(L, tod, hz, seed=seed, sun={"night": moon, "dusk": sun}.get(tod), clouds=clouds, streaks=4)


def meadow(c, z0, z1, top="86b85e", bot="5f9a4c", seed=2, n=420, xw=1.15, cm=None):
    """grass of a hill: bands of colour that follow the slope, tufts, small flowers"""
    zs = [z1 * (z0 / z1) ** (i / 26) for i in range(27)]
    for i, (a, b) in enumerate(zip(zs, zs[1:])):
        ya, yb = K.pt(0, 0, a)[1], K.pt(0, 0, b)[1]
        rect(c, -20, min(ya, yb) - 1, W + 40, H + 30 - min(ya, yb), hexmix(top, bot, (i / 26) ** .8))
    rng = random.Random(seed)
    for _ in range(n):
        z = z0 + (min(z1, 40) - z0) * rng.random() ** 1.8
        x = rng.uniform(-xw, xw) * z * W / 2 / K.pz(1); u, v = K.pt(x, 0, z); p = K.pz(z)
        for d in (-1, 0, 1):
            line(c, ((u + d * .02 * p, v), (u + d * .05 * p, v - rng.uniform(.05, .11) * p)), rng.choice((dk(bot, .22), lt(top, .22), dk(bot, .1))), max(1.1, .012 * p))
        if rng.random() < .08 and z < 12:
            oval(c, u, v - .08 * p, .022 * p, .022 * p, rng.choice(("ffffff", "ffe27a", "ffc8d4")), 1, out=False)


def treeline(c, z, x0, x1, seed=1, hm=5., cols=("4f8a56", "5f9e62", "3f7a4c"), step=2.4):
    """soft trees along the crest of the hill"""
    rng = random.Random(seed); x = x0
    while x < x1:
        u, v = K.pt(x, 0, z); p = K.pz(z); r = hm * p * rng.uniform(.28, .44)
        col = rng.choice(cols)
        rect(c, u - .10 * p, v - r * 1.1, .2 * p, r * 1.2, "5a4636")
        for a, b, k in ((-.6, .9, .7), (.6, .95, .7), (0, 1.45, .85), (0, .9, 1.)):
            oval(c, u + a * r, v - b * r - .1 * r, r * k, r * k, col, 0, out=False)
        oval(c, u - .3 * r, v - 1.7 * r, r * .4, r * .3, lt(col, .2), 0, .7, out=False)
        x += step * rng.uniform(.6, 1.3)


def ground_strings(L, key, z, masts, tod, **kw):
    """strings() on an own layer that sorts at distance z: nearer rows of people hide the masts"""
    L.layer(key); R.LAYER_Z.setdefault(L.name_, {})[key] = round(K.pt(0, 0, z)[1])
    strings(L, key, masts, tod, **kw)


def fence(c, z, x0, x1, hm=.95, words=None, cols=(TURQ, GOLD, BERRY)):
    """metal crowd barrier, thin bars, a small cloth sign on every third part (words)"""
    n = int(round((x1 - x0) / 2.4)); p = K.pz(z)
    for i in range(n):
        a, b = x0 + i * 2.4, x0 + (i + 1) * 2.4
        for k in range(1, 12):
            x = a + 2.4 * k / 12; line(c, (K.pt(x, .16, z), K.pt(x, hm, z)), "9a948e", max(1., .022 * p))
        for h in (.16, hm):
            line(c, (K.pt(a + .04, h, z), K.pt(b - .04, h, z)), "d2c9bd", .045 * p)
        for x in (a + .05, b - .05):
            line(c, (K.pt(x, 0, z), K.pt(x, hm, z)), "d2c9bd", .05 * p)
        if words and i % 3 == 1:
            x, y = K.pt(a + .45, hm - .14, z); w, h = 1.5 * p, .52 * p
            S.box(c, x, y, w, h, cols[(i // 3) % len(cols)], .03 * p, max(1.5, .015 * p)); label(c, words[(i // 3) % len(words)], x + w / 2, y + h / 2, .20 * p, CREAM)


def crane(c, xm, z, tip, tod, d=1, op=True):
    """camera crane: tripod base, long white arm, camera at the tip (xm, h, z). Its lens can look up, at the stage or to the ground: live()"""
    u, v = K.pt(xm, 0, z); p = K.pz(z)
    for dx in (-.7, 0, .7):
        line(c, ((u, v - 1.5 * p), (u + dx * p, v)), "3a4152", .09 * p)
    S.box(c, u - .22 * p, v - 1.75 * p, .44 * p, .4 * p, "4a5268", .05 * p, 2.5)
    q = K.pt(*tip); a = math.atan2(q[1] - (v - 1.6 * p), q[0] - u); ln = math.hypot(q[0] - u, q[1] - v + 1.6 * p)
    for s, w in ((1, .15), (-1, .10)):
        off = (.13 * p * s * math.sin(a), -.13 * p * s * math.cos(a))
        line(c, ((u - .24 * ln * math.cos(a) + off[0], v - 1.6 * p - .24 * ln * math.sin(a) + off[1]), (q[0] + off[0], q[1] + off[1])), "dfe5ec", w * p)
    for i in range(12):
        k0, k1 = -.2 + 1.18 * i / 12, -.2 + 1.18 * (i + 1) / 12
        s = 1 if i % 2 else -1
        line(c, ((u + ln * k0 * math.cos(a) + s * .13 * p * math.sin(a), v - 1.6 * p + ln * k0 * math.sin(a) - s * .13 * p * math.cos(a)),
                 (u + ln * k1 * math.cos(a) - s * .13 * p * math.sin(a), v - 1.6 * p + ln * k1 * math.sin(a) + s * .13 * p * math.cos(a))), "a9b4c2", .045 * p)
    S.box(c, u - .24 * ln * math.cos(a) - .26 * p, v - 1.6 * p - .24 * ln * math.sin(a) - .1 * p, .52 * p, .5 * p, "3a4152", .05 * p, 2.5)


def tv_camera(c, x, y, p, ang=0., on=True):
    """the camera head on the crane; ang = where the lens points (0 = right, + = down). Red light when it films."""
    c.save(); c.translate(x, y); line(c, ((0, -.1 * p), (0, .16 * p)), "3a4152", .09 * p); c.translate(0, .28 * p); c.rotate(ang)
    S.box(c, -.36 * p, -.18 * p, .62 * p, .36 * p, "39425a", .05 * p, 2.5)
    S.box(c, .24 * p, -.13 * p, .22 * p, .26 * p, "20263a", .03 * p, 2.5); oval(c, .46 * p, 0, .05 * p, .12 * p, "7fb8e0", 2)
    S.box(c, -.20 * p, -.30 * p, .30 * p, .12 * p, "4a5570", .03 * p, 2)
    oval(c, -.27 * p, -.09 * p, .035 * p, .035 * p, "ff4a3a" if on else "2a2f3f", 1.5)
    if on:
        glow(c, -.27 * p, -.09 * p, .22 * p, "ff5a4a", .8)
    c.restore()




def church(c, x, y, p, tod, hm=40., clock=(21, 8), lights=True, spire=True):
    """church tower seen from far: x, y = foot in px, p = px per metre. Brick, belfry with a balcony of stone, green copper spire, gold cock.
    Returns dict(belfry=(x, y), vane=(x, y), edge=(x, y))."""
    w = 3.4 * p
    q = lambda col, k=1.: gc(col, tod, k)
    ytop = y - hm * .62 * p                                       # stone edge of the balcony
    lw = max(1., .07 * p); ink = q("5a4636")
    rect(c, x - w, ytop, 2 * w, y - ytop, q("d98d6c", .66)); rect(c, x + w * .45, ytop, w * .55, y - ytop, q("a95b47", .66), .8)
    rng = random.Random(5)
    for i in range(46):
        a, b = rng.uniform(-.92, .7) * w, rng.uniform(.03, .97) * (y - ytop); rect(c, x + a, ytop + b, .8 * p, .3 * p, q("ae523e", .65), .8)
    for s in (-1, 1):
        rect(c, x + s * w - .42 * p, ytop, .84 * p, y - ytop, q("d98d6c", .66)); line(c, ((x + s * (w + .42 * p), ytop), (x + s * (w + .42 * p), y)), ink, lw)
        for j in range(10):
            width = (1.15 if j % 2 else .87) * p
            edge = x + s * (w + .42 * p)
            rect(c, edge - (width if s > 0 else 0), ytop + j * (y - ytop) / 10,
                 width, (y - ytop) * .056, q("fff0cb", .57))
    for k in (.30, .62):
        rect(c, x - w - .5 * p, ytop + (y - ytop) * k, 2 * w + p, .55 * p, q("ead9b8")); line(c, ((x - w - .5 * p, ytop + (y - ytop) * k + .55 * p), (x + w + .5 * p, ytop + (y - ytop) * k + .55 * p)), ink, lw * .7)
    cy, r = ytop + (y - ytop) * .155, 1.75 * p                     # clock
    if tod == "night":
        glow(c, x, cy, r * 2.2, "ffe6a8", .6)
    oval(c, x, cy, r * 1.12, r * 1.12, q("efb743", .22), lw); oval(c, x, cy, r, r, "fffdf4", 0, out=False)
    for i in range(12):
        a = i * math.pi / 6; line(c, ((x + r * .78 * math.sin(a), cy - r * .78 * math.cos(a)), (x + r * .92 * math.sin(a), cy - r * .92 * math.cos(a))), "3a2c22", max(1., .09 * p))
    hh, mm = clock
    for a, l, wd in (((hh % 12 + mm / 60) * math.pi / 6, .5, .24), (mm * math.pi / 30, .78, .16)):
        line(c, ((x, cy), (x + r * l * math.sin(a), cy - r * l * math.cos(a))), "2a1f1a", max(1.4, wd * p))
    by = ytop                                                        # belfry
    bh, bw = 5.2 * p, 2.5 * p
    rect(c, x - bw, by - bh, 2 * bw, bh, q("d98d6c", .66)); rect(c, x + bw * .5, by - bh, bw * .5, bh, q("a95b47", .66), .8)
    for s in (-.5, .5):
        ax, aw = x + s * bw, .30 * bw
        c.new_path(); c.move_to(ax - aw, by - .4 * p); c.line_to(ax - aw, by - bh * .62); c.arc(ax, by - bh * .62, aw, math.pi, 0); c.line_to(ax + aw, by - .4 * p); c.close_path()
        c.set_source_rgb(*I.C("ffd27a" if tod == "night" and lights else q("4a3a36"))); c.fill_preserve(); c.set_source_rgb(*I.C(ink)); c.set_line_width(lw); c.stroke()
        poly(c, [(ax - .5 * p, by - bh * .30), (ax - .34 * p, by - bh * .58), (ax + .34 * p, by - bh * .58), (ax + .5 * p, by - bh * .30)], q("a8843a"), lw * .6)
    rect(c, x - w - .75 * p, by - .9 * p, 2 * w + 1.5 * p, .95 * p, q("ead9b8")); line(c, ((x - w - .75 * p, by - .9 * p), (x + w + .75 * p, by - .9 * p)), ink, lw)
    for i in range(9):
        rect(c, x - w - .5 * p + i * (2 * w + p) / 8.6, by - .7 * p, .4 * p, .55 * p, q("a08a68"))
    out = dict(belfry=(x, by - bh), edge=(x - w - .75 * p, by - .9 * p))
    if spire:
        sy, sh = by - bh, hm * .27 * p
        poly(c, [(x - bw - .5 * p, sy), (x + bw + .5 * p, sy), (x + .15 * p, sy - sh), (x - .15 * p, sy - sh)], q("4f9a92"), lw)
        poly(c, [(x + bw * .25, sy), (x + bw + .5 * p, sy), (x + .15 * p, sy - sh)], q("34746e"), 0, .75, out=False)
        for k in (.25, .5, .75):
            hw = (bw + .5 * p) * (1 - k); line(c, ((x - hw, sy - sh * k), (x + hw, sy - sh * k)), q("34746e"), lw * .8)
        vy = sy - sh
        line(c, ((x, vy), (x, vy - 2.6 * p)), q("d9a441", .5), max(1.4, .16 * p)); oval(c, x, vy - .2 * p, .32 * p, .32 * p, q(GOLD, .5), lw * .6)
        line(c, ((x - 1.1 * p, vy - 1.2 * p), (x + 1.1 * p, vy - 1.2 * p)), q("d9a441", .5), max(1.2, .12 * p))
        cock = ((-1.05,.95),(-1.,.35),(-.6,0),(-.2,-.18),(.25,-.15),(.52,.15),
                (.55,.55),(.88,.68),(.62,.82),(.60,1.02),(.42,1.12),(.26,.95),
                (.18,.55),(-.18,.32),(-.45,.55),(-.62,1.12),(-.8,.75))
        poly(c, [(x + dx*p, vy - (2.05 + dy)*p) for dx,dy in cock], q(GOLD, .5), lw*.6)
        out["vane"] = (x, vy - 1.4 * p)
    return out


def caught(c, x, y, m, t, tod, rip=1., burn=0., lean=.30):
    """Rosie's torn balloon hanging on the spire: (x, y) = where the cloth is caught (upper right part of the envelope), basket tipped and swinging"""
    a = lean + .020 * math.sin(.9 * t)
    c.save(); c.translate(x, y); c.rotate(a)
    balloon(c, -2.4 * m, 10.3 * m, m, tod=tod, rip=rip, t=t, rosie=True, sag=.55, burn=burn)
    c.restore()
    pt = lambda u, v: (x + u * m * math.cos(a) - v * m * math.sin(a), y + u * m * math.sin(a) + v * m * math.cos(a))
    return dict(basket=pt(-2.4, 10.3), rim=pt(-1.5, 9.2))


def town(c, hz, tod, seed=4, x0=-60, x1=2460, k=1.):
    """little town with lit windows on the horizon line hz"""
    rng = random.Random(seed); x = x0
    while x < x1:
        w, h = rng.uniform(46, 100) * k, rng.uniform(34, 76) * k
        col = rng.choice(("d98a6a", "e6b98a", "c9776a", "e8cfa0", "b88a94"))
        rect(c, x, hz - h, w, h + 6, gc(col, tod)); poly(c, [(x - 5 * k, hz - h), (x + w / 2, hz - h - rng.uniform(24, 44) * k), (x + w + 5 * k, hz - h)], gc(rng.choice(("8a4a48", "7a5560", "9a5a44")), tod), 1.5)
        for i in range(int(w // (22 * k))):
            for j in range(int(h // (26 * k))):
                on = rng.random() < (.7 if tod == "night" else .35 if tod == "dusk" else 0)
                rect(c, x + (7 + 22 * i) * k, hz - h + (8 + 25 * j) * k, 9 * k, 12 * k, "ffd27a" if on else gc("5a6a86", tod))
        x += w * rng.uniform(.92, 1.15)


def monitor(c, x, y, w, tod, show="torn", t=0.):
    """TV monitor: (x, y) = middle of the screen, w px wide. show = torn (the live picture after 9:08) / sky (before) / grass (camera looks at the ground) / black / fn(c, x0, y0, w, h)"""
    h = w * .60
    S.box(c, x - w * .54, y - h * .57, w * 1.08, h * 1.14, "2c3144", .03 * w, max(2, .012 * w))
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    if callable(show):
        show(c, x - w / 2, y - h / 2, w, h)
    elif show == "black":
        rect(c, x - w / 2, y - h / 2, w, h, "0c0f1a")
    elif show == "grass":
        grad(c, x - w / 2, y - h / 2, w, h, "4f8a52", "77b45e")
        rng = random.Random(3)
        for _ in range(150):
            u, v = x + rng.uniform(-.55, .55) * w, y + rng.uniform(-.5, .62) * h; k = .4 + (v - y + h / 2) / h
            for d in (-1, 0, 1):
                line(c, ((u, v), (u + d * .016 * w * k + .003 * w * math.sin(2 * t + u), v - .075 * w * k)), rng.choice(("3f7846", "8cc86a", "62a254")), max(1.4, .006 * w * k))
        for i in range(5):
            u, v = x + (-.42 + .21 * i) * w, y + (.10 + .28 * (i % 2)) * h
            for j in range(5):
                a = j * TAU / 5; oval(c, u + .014 * w * math.cos(a), v + .014 * w * math.sin(a), .010 * w, .010 * w, "ffffff", 0, out=False)
            oval(c, u, v, .009 * w, .009 * w, GOLD, 0, out=False)
    else:
        grad(c, x - w / 2, y - h / 2, w, h, *(("16244e", "3a5288") if tod == "night" else ("b0689a", "ffc488")))
        k = w / 24.
        church(c, x + .16 * w, y + .99 * h, k * .664, "night" if show == "torn" else tod, hm=26)
        if show == "torn":
            caught(c, x + .08 * w, y - .20 * h, k * .62, t, "night")
        else:
            fleet(c, t, [(x - .24 * w, y + .16 * h, k * .75, 0), (x + .36 * w, y - .02 * h, k * .5, 1), (x - .04 * w, y - .10 * h, k * .4, 2)], tod)
        if int(t * 1.6) % 2 == 0:
            oval(c, x - .43 * w, y - .39 * h, .016 * w, .016 * w, "ff4a3a", 0, out=False)
        label(c, "LIVE", x - .355 * w, y - .39 * h, .055 * w, "ffffff")
    poly(c, [(x - w * .5, y - h * .5), (x - w * .22, y - h * .5), (x - w * .42, y + h * .5), (x - w * .5, y + h * .5)], "ffffff", 0, .07, out=False)
    c.restore()


def mic_stand(c, x, y, p, hm=.84, mic=True):
    """microphone on a stand: foot at (x, y), p = px per metre, head at hm metres. Returns the grip point (just under the head)."""
    oval(c, x, y, .17 * p, .045 * p, "3a3f50", 2.5); line(c, ((x, y - .02 * p), (x, y - (hm - .16) * p)), "4a5166", .030 * p)
    line(c, ((x, y - .40 * p), (x, y - (hm - .17) * p)), "9aa4b8", .017 * p)
    if mic:
        S.box(c, x - .024 * p, y - (hm - .02) * p, .048 * p, .20 * p, "2f3444", .02 * p, max(2, .008 * p))
        rect(c, x - .028 * p, y - (hm - .02) * p, .056 * p, .022 * p, GOLD)
        oval(c, x, y - (hm + .045) * p, .052 * p, .064 * p, "8d96a8", max(2, .009 * p))
        for i in (-1, 0, 1):
            line(c, ((x - .044 * p, y - (hm + .045 + i * .025) * p), (x + .044 * p, y - (hm + .045 + i * .025) * p)), "6a7388", max(1, .005 * p))
        oval(c, x - .016 * p, y - (hm + .07) * p, .012 * p, .016 * p, "e8edf6", 0, .8, out=False)
    return x, y - (hm - .08) * p


def treeline_px(c, y, tod, seed=8, r=34, x0=-40, x1=2440):
    rng = random.Random(seed); x = x0
    while x < x1:
        k = r * rng.uniform(.6, 1.2); oval(c, x, y - k * .3, k, k, gc(rng.choice(("4f8a56", "3f7a4c", "5b9660")), tod), 0, out=False); x += k * .9
    for i in range(8):
        rect(c, -20, y + i * 30, W + 40, 400, gc(hexmix("5a9450", "7fb05a", i / 7), tod))


def tiny_rosie(c, rim, k, t, tod, rope=88):
    """Rosie seen from far: a few pixels of girl on a rope under the tipped basket. rim = from caught()"""
    x, y = rim; s = 9 * k * math.sin(1.1 * t); u, v = x + s, y + rope * k
    line(c, ((x, y), (x + s * .5, y + rope * k * .45), (u, v)), "d9b078", 3 * k)
    q = lambda col, a=.5: gc(col, tod, a)
    for d in (-1, 1):
        line(c, ((u + d * 3 * k, v + 25 * k), (u + d * (5 + 2 * math.sin(5 * t + d)) * k, v + 41 * k)), q("4a4a6a", 1), 4 * k)
    rect(c, u - 6 * k, v + 11 * k, 12 * k, 16 * k, q("f08aa8"))
    line(c, ((u + 4 * k, v + 14 * k), (u, v - 9 * k)), q("f08aa8"), 3.4 * k); line(c, ((u - 5 * k, v + 14 * k), (u - 10 * k, v + 23 * k)), q("f08aa8"), 3.4 * k)
    oval(c, u, v + 5 * k, 7.5 * k, 7.5 * k, q("f1c7a3"), 1.2 * k); c.save(); c.rectangle(u - 10 * k, v - 5 * k, 20 * k, 8 * k); c.clip(); oval(c, u, v + 4 * k, 8.2 * k, 7.6 * k, q("6a3a2a"), 0, out=False); c.restore()
