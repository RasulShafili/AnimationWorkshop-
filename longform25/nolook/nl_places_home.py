"""garden (Ben's house, tall pine, plain swing; +above, +top) and alder (roof ridge with aerial, bedroom window, lawn, hedge), alder_room."""
from nl_places_core import *

# ================================================================== garden
QG = Cam(690, 1.9, 1250)
PINE = (3.6, 9.0)                                                  # foot of the pine (xm, z)
SWING = (-1.5, 7.2)                                                # middle of the swing frame
G_WIN = []
FIR = ("3f7d5c", "56976a", "2d6049")


def pine(c, x, y, h, s, seed=2, sway=0., tiers=9, trunk=True):
    """tall fir, h metres; y = ground. Returns the top point."""
    rng = random.Random(seed)
    if trunk:
        poly(c, [(x - .24 * s, y), (x + .24 * s, y), (x + .1 * s, y - h * .8 * s), (x - .1 * s, y - h * .8 * s)], "8a5f48", 2.6)
        for k in range(7):
            line(c, ((x - .12 * s, y - (.2 + k * .3) * s), (x + .1 * s, y - (.28 + k * .3) * s)), "6f4938", .03 * s)
    for k in range(tiers):
        u = k / tiers
        yb = y - h * (.16 + .74 * u) * s
        wd = h * .235 * (1 - u) ** .85 * s + .35 * s
        yt = yb - h * .19 * s
        dx = sway * s * u * u
        n = 7
        ax, ay = x + dx + sway * s * .1, yt
        tips = [(x + dx + (1 - 2 * j / n) * wd, yb - (.10 * h * abs(1 - 2 * j / n) ** 2 * .19 * s) + rng.uniform(-.04, .06) * s) for j in range(n + 1)]
        c.new_path(); c.move_to(ax, ay)
        c.curve_to(ax + wd * .22, ay + (yb - yt) * .45, ax + wd * .62, yb - .38 * (yb - yt), *tips[0])
        for (a, b_), (a2, b2) in zip(tips, tips[1:]):               # hanging boughs, round between the tips
            m = (a + a2) / 2
            c.curve_to(a + (m - a) * .3, b_ + .02 * s, a + (m - a) * .7, (b_ + b2) / 2 - .05 * h * .19 * s, m, (b_ + b2) / 2 - .07 * h * .19 * s)
            c.curve_to(a2 - (m - a) * -.7, (b_ + b2) / 2 - .05 * h * .19 * s, a2 + (a - m) * .3, b2 + .02 * s, a2, b2)
        c.curve_to(ax - wd * .62, yb - .38 * (yb - yt), ax - wd * .22, ay + (yb - yt) * .45, ax, ay)
        c.close_path(); S.fin(c, FIR[2] if k % 2 else FIR[0], 2.4)
        c.new_path(); c.move_to(ax, ay + 4); c.curve_to(ax - wd * .2, ay + (yb - yt) * .5, ax - wd * .5, yb - .22 * (yb - yt), ax - wd * .86, yb - .1 * (yb - yt))
        c.curve_to(ax - wd * .5, yb - .12 * (yb - yt), ax - wd * .2, yb - .3 * (yb - yt), ax, ay + 4)
        c.close_path(); c.set_source_rgba(*I.C(FIR[1]), .8); c.fill()
        for j in range(4):
            q = rng.uniform(-.7, .6)
            a, b = x + dx + q * wd * .8, yb - rng.uniform(.15, .5) * s
            line(c, ((a, b), (a + .3 * s, b + .13 * s)), FIR[1], .05 * s, .8)
    return x + sway * s, y - h * 1.0 * s


def swing_frame(c, x, y, s):
    """plain wooden frame, 2.5 m; returns the beam ends of the ropes"""
    for d in (-1, 1):
        S.shadow(c, x + d * 1.25 * s, y, .3 * s, .2)
        line(c, ((x + d * 1.05 * s, y - 2.45 * s), (x + d * 1.5 * s, y + .05 * s)), "6f4938", .17 * s)
        line(c, ((x + d * 1.05 * s, y - 2.45 * s), (x + d * 1.5 * s, y + .05 * s)), "b07a52", .12 * s)
        line(c, ((x + d * 1.05 * s, y - 2.45 * s), (x + d * .86 * s, y - .18 * s)), "6f4938", .15 * s)
        line(c, ((x + d * 1.05 * s, y - 2.45 * s), (x + d * .86 * s, y - .18 * s)), "a06c48", .10 * s)
    box(c, x - 1.3 * s, y - 2.6 * s, 2.6 * s, .2 * s, "b07a52", 6, 3)
    return (x - .3 * s, y - 2.42 * s), (x + .3 * s, y - 2.42 * s)


def swing_seat(c, x, y, s, ang=0.):
    """ropes and seat; returns (x, top y) of the seat for a sitter"""
    ln = 1.98 * s
    sx, sy = x + sin(ang) * ln, y - 2.42 * s + cos(ang) * ln
    for d in (-.3, .3):
        line(c, ((x + d * s, y - 2.42 * s), (sx + d * s, sy)), "e8d5ae", max(3, .035 * s))
        oval(c, x + d * s, y - 2.42 * s, .05 * s, .05 * s, NAVY, 1.5)
    box(c, sx - .42 * s, sy, .84 * s, .09 * s, "c8604a", 5, 2.6)
    return sx, sy


_sg = QG.pz(SWING[1])
_SX, _SY = QG.pt(SWING[0], 0, SWING[1])


@place("garden", QG, dict(hero=(.4, 6.6), other=(1.6, 6.6), frame=(-.05, 7.3), swing_side=(-3.1, 7.1), pine=(2.5, 8.2), left=(-4.4, 6.8), front=(0, 5), poster=(5.9, 9.8), exit_l=(-9, 7), exit_r=(9, 7)),
       [box_floor(12, 3.4, 12)], blocks=[("pine", 3.3, 3.9, 8.8, 9.2)], seats=dict(swing=(SWING[0], SWING[1], 1, .44)),
       bare=("above", "top"), views=dict(swing=(_SX, 890, 960), two=(1240, 870, 1000), pine=(1700, 560, 1350), poster=(1932, 790, 700), window=(480, 520, 760)),
       note="Ben's garden. extra: ang = swing angle in radians (number or function of t; default hangs still at night, light sway by day), front=True paints nothing extra. "
            "Layer poster = SKY FESTIVAL on the fence (off: +withposter). +above = from above, circle flight round the pine; +top = above the pine top.")
def garden(L, c, tod):
    """Ben's garden: brick house, lawn, very tall pine, plain wooden swing."""
    del G_WIN[:]
    sky_to(L, tod, 770, sun=(620, 150, 58) if tod != "dusk" else (1130, 560, 70), clouds=((1500, .5, 560, 170), (2150, .72, 620, 200), (900, .3, 420, 110)))
    P = QG.pt
    for k, col in enumerate(("9cc4b4", "7fb09a")):
        c.new_path(); c.move_to(-10, 900)
        for i in range(41):
            c.line_to(i * 61, 735 - 42 * (1 - k) - 30 * sin(i * .21 + k * 2))
        c.line_to(2450, 900); c.close_path(); c.set_source_rgb(*I.C(col)); c.fill()
    rng = random.Random(4)
    x = 700
    while x < 2400:
        w = rng.uniform(5, 7.5)
        house(c, x, 770, w, rng.choice((1, 2)), 21, rng.randrange(999), G_WIN)
        x += w * 21 + rng.uniform(16, 60)
    G_WIN[:] = [q for q in G_WIN if q[1] + q[3] < 728]                # lower ones are behind the fence
    K.ground_band(c, 1.2, 60, "8ec46a", "79b45a")
    for i, z in enumerate((4.2, 5.2, 6.6, 8.6, 11.5)):               # mown stripes
        poly(c, [P(-30, 0, z), P(30, 0, z), P(30, 0, z * 1.12), P(-30, 0, z * 1.12)], "9bd075", 0, .5, out=False)
    # fence at the back
    for k in range(-20, 34):
        a, b = P(k * .42 + .05, 0, 12.4), P(k * .42 + .37, 1.35 + .05 * (k % 2), 12.4)
        poly(c, [(a[0], a[1]), (b[0], a[1]), (b[0], b[1] + 10), ((a[0] + b[0]) / 2, b[1] - 6), (a[0], b[1] + 10)], ("d9a877", "cf9d6c", "e0b283")[k % 3], 2.2)
    for h in (.35, 1.0):
        line(c, (P(-9, h, 12.3), P(14, h, 12.3)), "a8774e", 7)
    for xm, w_, q in ((-1.0, 1.5, 1), (1.6, 1.8, 2), (6.2, 2.0, 4), (8.3, 1.6, 5)):
        R.bush(c, xm, 11.8, w_, .95, q, ("f7c95e", "ef7f6c", "fffaf0"))
    # the house, left: kitchen door, Rosie's lit window
    s = QG.pz(11)
    a = P(-10.2, 0, 11)[0]
    box(c, a, P(0, 6.0, 11)[1], P(-3.7, 0, 11)[0] - a, 6.0 * s, "e6a583", 1, 3)
    rr = random.Random(2)
    for _ in range(40):
        q = P(rr.uniform(-9.9, -4.2), rr.uniform(.6, 5.6), 11)
        box(c, q[0], q[1], .3 * s, .13 * s, S.dk("e6a583", .1), 2, 0)
    K.sidequad(c, -3.7, 11, 16, 0, 6.0, S.dk("e6a583", .16), 2.6)
    y = P(0, 5.95, 11)[1]
    tiles(c, [(a - 30, y + 8), (P(-3.45, 0, 11)[0], y + 8), (P(-3.9, 0, 11)[0], y - 260), (a, y - 260)], "b4513f", s, 6, 3)
    box(c, a - 30, y, P(-3.45, 0, 11)[0] - a + 32, 17, CREAM, 3, 2.6)
    for xm, h, wd in ((-6.9, 3.5, 1.15), (-4.85, 3.5, 1.15), (-7.6, 1.0, 1.2)):
        q = P(xm - wd / 2, h + 1.4, 11)
        pane(c, *q, wd * s, 1.4 * s, G_WIN, shut="3f8a86" if h > 3 else None, sw=.25)
    K.door(c, -5.2, 10.98, 1.05, 2.15, TEAL, CREAM)
    poly(c, [P(-6.2, .15, 11), P(-4.2, .15, 11), P(-4.2, .15, 10.2), P(-6.2, .15, 10.2)], "eadcc4", 2.2)
    poly(c, [P(-6.2, .15, 10.2), P(-4.2, .15, 10.2), P(-4.2, 0, 10.2), P(-6.2, 0, 10.2)], "cdbb9e", 2.2)
    for k in range(6):                                               # stepping stones
        q = P(-4.6 + k * .75, 0, 9.6 - k * .5)
        oval(c, *q, .3 * QG.pz(9.6 - k * .5), .09 * QG.pz(9.6 - k * .5), "e2d6bf", 2)
    po = L.layer("poster", off=True, under=False)
    R.LAYER_Z.setdefault("nl_garden", {})["poster"] = round(QG.zy(12.2))
    poster(po, P(7.2, .85, 12.3)[0], P(0, .85, 12.3)[1], 150)
    x, y = P(PINE[0], 0, PINE[1])
    S.shadow(c, x, y, 200, .3)
    for i in range(26):
        rr = random.Random(i)
        q = P(PINE[0] + rr.uniform(-1.7, 1.7), 0, PINE[1] + rr.uniform(-1.3, .9))
        oval(c, *q, 10, 4, "a8774e", 0, .7, out=False)
    N.grass_tufts(c, 0, W, 900, 1330, 90, 5, "68a44e")
    for i in range(34):
        rr = random.Random(i + 50)
        q = P(rr.uniform(-7, 7), 0, rr.uniform(4.6, 10.5))
        if q[1] < H:
            oval(c, *q, 6, 5, rr.choice((WHITE, "ffe08a", "f6b7c0")), 1.2)
    f = L.front(QG.zy(SWING[1] + .35))
    swing_frame(f, _SX, _SY, _sg)
    if tod in ("night", "dusk"):
        q = P(-5.2, 2.5, 10.9)
        with lit():
            oval(c, *q, 12, 14, "fff0b8", 2)
        L.light("far", *q, 260, "ffcf7a", .9)


def poster(c, x, y, w):
    """SKY FESTIVAL poster, centre (x, y), w px wide"""
    h = w * 1.36
    box(c, x - w / 2, y - h / 2, w, h, "fff3d8", 3, 3)
    grad(c, x - w * .45, y - h * .46, w * .9, h * .66, "2b8ea8", "bfe6df")
    for a, b, r, col in ((-.17, -.2, .15, "ef725f"), (.2, -.28, .11, "f7c95e"), (.1, -.02, .09, "4fb6a8")):
        q = x + a * w, y + b * h
        oval(c, *q, r * w, r * w * 1.08, col, 2)
        oval(c, *q, r * w * .4, r * w * 1.08, S.lt(col, .3), 1.4)
        box(c, q[0] - r * w * .22, q[1] + r * w * 1.35, r * w * .44, r * w * .34, "a8774e", 2, 1.6)
        for d in (-1, 1):
            line(c, ((q[0] + d * r * w * .5, q[1] + r * w * .92), (q[0] + d * r * w * .2, q[1] + r * w * 1.36)), NAVY, 1.6)
    R.fit(c, "SKY", x, y + h * .32, w * .5, w * .19, "c8604a"); R.fit(c, "FESTIVAL", x, y + h * .43, w * .82, w * .16, "24344a")
    for d in (-1, 1):
        oval(c, x + d * w * .42, y - h * .45, 4, 4, "c8604a", 1.4)


def g_ang(o, t):
    a = o.get("ang", .05 * sin(t * 1.5) if o["tod"] in ("day", "dusk", "sunrise") else .012 * sin(t * 1.2))
    return a(t) if callable(a) else a


def swing_sit(t=0., ang=None, tod="day"):
    """dict for a sitter who moves with the swing: M.draw(c, "sofa", "ROSIE", t=t, **swing_sit(t, .1)). Sort key 1025; pass the same ang in extra."""
    a = g_ang(dict(tod=tod, **({} if ang is None else dict(ang=ang))), t)
    ln = 1.98 * _sg
    x, y = _SX + sin(a) * ln, _SY - 2.42 * _sg + cos(a) * ln
    return dict(x=x, floor=y + .44 * _sg, scale=_sg / C.PPM, d=1, seat=(x, y))


@live("garden", QG.zy(9.05))
def pine_alive(c, t, o):
    if o["tod"] != "day":
        if not G_WIN:
            _again("nl_garden")
        windows(c, G_WIN, o["tod"], .8, o.get("dark", 0), 2)
    x, y = QG.pt(PINE[0], 0, PINE[1])
    pine(c, x, y, 11.5, QG.pz(PINE[1]), sway=.05 * sin(t * .9) + o.get("gust", 0) * .16 * sin(t * 5))


@live("garden", QG.zy(SWING[1]) - 3)
def swing_alive(c, t, o):
    swing_seat(c, _SX, _SY, _sg, g_ang(o, t))


@live("garden", "over")
def garden_air(c, t, o):
    if o["tod"] in ("night", "dusk"):                                # fireflies
        for i in range(13):
            x, y = (i * 397 + 60 * sin(t * .6 + i)) % W, 760 + (i * 173) % 420 + 24 * sin(t * .9 + i * 2)
            a = max(0, sin(t * 1.7 + i * 1.3))
            if any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in o.get("no_flies", ())):
                continue                                         # extra no_flies=((x0, y0, x1, y1), ..): keep faces free
            lamp(c, x, y, 34, .6 * a, "e8ff9a")
            with lit():
                oval(c, x, y, 3.4, 3.4, "f6ffc0", 0, a, out=False)
    elif o["tod"] == "day":
        for i in range(2):
            x, y = 600 + 420 * i + 300 * sin(t * .5 + i * 3), 940 - 90 * i + 40 * sin(t * 1.7 + i)
            q = abs(sin(t * 9 + i))
            if o.get("wings"):                                   # extra wings=True: real butterflies for closer cameras
                col = ("ffd166", "fffaf0")[i]
                c.save(); c.translate(x, y - 4); c.rotate(.35 * sin(t * 1.3 + i))
                for d in (-1, 1):
                    f = d * (.25 + .75 * q)
                    for pts in (((0, -2), (6, -15), (17, -17), (18, -6), (8, 1)), ((0, 0), (9, 1), (13, 8), (7, 14), (1, 7))):
                        poly(c, [(a * f, b) for a, b in pts], col, 1.6)
                    oval(c, 12 * f, -10, 2.6 * abs(f), 2.6, "ef8a6b", 0, out=False)
                    line(c, ((0, -7), (d * 5, -15)), "4a3a34", 1.4)
                line(c, ((0, -8), (0, 9)), "4a3a34", 3.4); c.restore()
                continue
            for d in (-1, 1):
                oval(c, x + d * 9 * q, y - 4, 10 * q + 1, 13, ("ffd166", "fffaf0")[i], 1.8)


def _again(key):
    """the plate came from the disk cache: run the painter once to collect its window places"""
    keep = {k: dict(v) for k, v in R.LAYER_Z.items()}
    o = dict(pal={}, clutter=1, empty=False, tod="day", variant="")
    S.DRAW[key](S.Layers("day", o), o)
    R.LAYER_Z.clear(); R.LAYER_Z.update(keep)


# ---- +above: straight down on the garden (circle flight)
AX, AY = 1330, 640                                                   # pine, from above
HIGH["nl_garden+above"] = dict(center=(AX, AY, 88), swing=(690, 900, 88))
HIGH["nl_garden+top"] = dict(pair=(1290, 640, 215), left=(1130, 640, 215), right=(1450, 640, 215), small=(1500, 330, 70), top=(1200, 905, 215))
HIGH["nl_garden"] = dict(fly=(1050, 560, 160), high=(1500, 330, 130), hover=(1300, 905, 178))
for _v in ("above", "top"):
    R.CAMS["nl_garden+" + _v] = QG; S.MARKS["nl_garden+" + _v] = S.MARKS["nl_garden"]; S.WALK["nl_garden+" + _v] = S.WALK["nl_garden"]
R.FRAMES["nl_garden+above"] = dict(circle=(AX, AY, 1500), swing=(690, 860, 800))
R.FRAMES["nl_garden+top"] = dict(two=(1290, 560, 1100), moon=(1350, 480, 1900))


def circle(t, period=4.2, r=1.0):
    """flight path round the pine in +above: dict(x, floor, scale, d), front? (True = nearer than the top of the pine)"""
    a = t / period * tau
    x, y = AX + 470 * r * cos(a), AY + 300 * r * sin(a) - 40
    return dict(x=x, floor=y + 80, scale=(100 + 14 * sin(a)) / C.PPM, d=1 if -sin(a) > 0 else -1), sin(a) > 0


def _above(tod):
    def fn(c):
        rng = random.Random(9)
        with graded(tod):
            rect(c, 0, 0, W, H, "86bf64")
            for k in range(0, 14, 2):
                rect(c, 0, k * 100, W, 100, "93ca6e")
            # house roof, lower left corner; neighbours' hedges and lane
            rect(c, 0, 0, W, 86, "bfae98"); rect(c, 0, 80, W, 10, CREAM)
            for x in range(0, 2400, 74):
                oval(c, x + 20, 128 + rng.uniform(-6, 6), 52, 38, rng.choice(("5f9f58", "6fae62", "4f8d4c")), 2.4)
            for y in range(120, 1350, 66):
                oval(c, 2340 + rng.uniform(-6, 6), y, 44, 48, rng.choice(("5f9f58", "6fae62", "4f8d4c")), 2.4)
            tiles(c, [(-60, 1390), (560, 1390), (560, 1130), (-60, 1130)], "b4513f", 78, 3)
            tiles(c, [(560, 872), (-60, 872), (-60, 1130), (560, 1130)], S.dk("b4513f", .16), 78, 4)
            line(c, ((-60, 1130), (560, 1130)), S.lt("b4513f", .2), 16)
            box(c, 250, 1070, 74, 74, "e8a272", 4, 3); box(c, 268, 1088, 38, 38, NAVY, 4, 2)
            for k in range(7):
                oval(c, 640 + k * 82, 1180 - k * 34 + 10 * (k % 2), 33, 26, "e2d6bf", 2.4)
            # beds, table
            for k in range(20):
                oval(c, 900 + k * 56, 1290 + rng.uniform(-14, 14), 32, 28, rng.choice(("5f9f58", "6fae62", "ef7f6c", "f7c95e", "f6b7c0")), 2)
            oval(c, 1960, 1010, 92, 88, "e0b283", 3.4); oval(c, 1960, 1010, 70, 66, "eac295", 2)
            for a in range(4):
                oval(c, 1960 + 132 * cos(a * pi / 2 + .6), 1010 + 126 * sin(a * pi / 2 + .6), 32, 30, "c8604a", 2.6)
            for _ in range(130):
                oval(c, rng.uniform(560, 2290), rng.uniform(190, 1250), 5, 5, rng.choice((WHITE, "ffe08a", "79b45a", "79b45a")), 0, out=False)
            # swing from above: A frame feet, beam
            for d in (-1, 1):
                line(c, ((690 + d * 128, 850), (690 + d * 128, 950)), "6f4938", 15); line(c, ((690 + d * 128, 850), (690 + d * 128, 950)), "b07a52", 9)
            c.save(); c.translate(26, 30); oval(c, 690, 905, 150, 16, NAVY, 0, .18, out=False); c.restore()
    return surf(W, H, fn)


@live("garden", 5, "above")
def above_ground(c, t, o):
    c.set_source_surface(cached(_above, o["tod"]), 0, 0); c.paint()
    a = g_ang(o, t)
    y = 900 + 150 * sin(a)
    box(c, 652, y - 14, 76, 28, "c8604a", 5, 2.6)
    for d in (-1, 1):
        line(c, ((690 + d * 32, 900), (690 + d * 32, y)), "e8d5ae", 5)
    box(c, 690 - 142, 891, 284, 18, "b07a52", 6, 3)
    if dark(o["tod"]):
        lamp(c, 560, 1240, 420, .42)
        c.save(); c.translate(70, 80); oval(c, AX, AY, 330, 300, "05121c", 0, .4, out=False); c.restore()
    else:
        c.save(); c.translate(90, 100); oval(c, AX, AY, 330, 300, "2d5a3a", 0, .3, out=False); c.restore()


@live("garden", 640, "above")
def above_pine(c, t, o):
    """the pine seen from the sky: star-shaped rings of branches, the top nearest to us"""
    for k in range(8):
        u = k / 8
        r = 330 * (1 - u) ** .9 + 16
        dx, dy = 14 * u * sin(t * .9), 10 * u * cos(t * .8) - 26 * u
        n = 15 - k
        pts = []
        for j in range(2 * n):
            a = j * pi / n + k * .37
            q = r * (1 + .05 * sin(j * 3 + k)) if j % 2 == 0 else r * .66
            pts.append((AX + dx + q * cos(a), AY + dy + q * .93 * sin(a)))
        poly(c, pts, FIR[2] if k % 2 else FIR[0], 2.6)
        for j in range(0, 2 * n, 2):
            a = pts[j]
            line(c, ((AX + dx, AY + dy), (AX + dx + (a[0] - AX - dx) * .86, AY + dy + (a[1] - AY - dy) * .86)), FIR[1], 4, .55)
    oval(c, AX + 12 * sin(t * .9), AY - 26, 9, 9, "a6d58a", 1.6)


# ---- +top: above the pine, moon, the town below
@live("garden", "under", "top")
def top_view(c, t, o):
    import nl_places_roofs as RF
    tod, r = o["tod"], o.get("rise", 0)
    r = r(t) if callable(r) else r
    sky(c, tod, 960, 6)
    moon(c, 1640, 330 + r * .02, 165 if tod == "night" else 90, tod)
    for i, (x, y, w, h) in enumerate(((330, 470, 720, 170), (2170, 640, 640, 150))):
        cumulus(c, (x + t * 9 + 700) % (W + 1400) - 700, y + r * .05, w, h, tod, 80 + i, .55 if dark(tod) else 1)
    f = cached(RF._far, tod)
    f.draw(c, -760, 130 + r * .1)
    windows(c, RF._near_x(f, -760), tod, .45, o.get("dark", 0), 3, 0, 130 + r * .1)
    for x in f.xs(RF.CHURCH_X, -760):
        y = RF.CHURCH_Y + 130 + r * .1
        clock_face(c, x, y - 13.4 * RF.CHURCH_S, 1.55 * RF.CHURCH_S, *o.get("clock", (9, 0)), glow=1 if dark(tod) else 0)
    RF.haze(c, tod, 945 + r * .1, 120)
    m = cached(RF._mid, tod)
    m.draw(c, -300, 210 + r * .4)
    windows(c, RF._near_x(m, -300), tod, .5, o.get("dark", 0), 5, 0, 210 + r * .4)


@live("garden", 980, "top")
def top_pine(c, t, o):
    r = o.get("rise", 0)
    r = r(t) if callable(r) else r
    pine(c, 1200, 3850 + r, 12.2, 245, sway=.05 * sin(t * .9) + .1 * o.get("gust", 0) * sin(t * 5))


# ================================================================== alder
QA = Cam(760, 2.0, 1250)
ZA, SA = 10.0, QA.pz(10.0)                                           # house front, 125 px a metre
AX0, AX1 = -3.6, 3.0                                                 # house (xm)
A_WIN = []
RIDGE_Y = round(QA.pt(0, 5.15, ZA)[1])                               # ridge line on the plate


@place("alder", QA, dict(hero=(-1.0, 7.0), other=(.5, 7.0), land=(-4.9, 7.4), left=(-6, 7.2), right=(4.6, 7.2), hedge=(-6.6, 8.6), door=(1.9, 9.3), front=(0, 5.6), exit_l=(-10, 7), exit_r=(10, 7)),
       [box_floor(12, 4.2, 9.6)], seats=dict(step=(1.9, 9.45, 1, .3)),
       views=dict(ridge=(1130, 330, 1150), window=(990, 720, 900), lawn=(760, 1010, 1000), hedge=(330, 900, 720), fall=(760, 560, 1500)),
       note="Mr Alder's house. NP.at: ridge / ridge_r = on the ridge by the aerial, slip = on the slope, catch / sink / sink_window = in the air left of the house and in front of the bedroom window. "
            "extra: aerial = rad (tilt, wobble when hammered), lamp False = bedroom dark. hedge_front is a live layer: people with feet above 985 sit in it. props.lens = place of the camera. "
            "His bedroom is the set alder_room.")
def alder(L, c, tod):
    """Mr Alder's small house: roof ridge with TV aerial, lit bedroom window, lawn, thick hedge."""
    del A_WIN[:]
    P = QA.pt
    sky_to(L, tod, 850, sun=(1560, 190, 120 if tod == "night" else 62), clouds=((420, .42, 560, 150), (2060, .62, 640, 180), (1250, .2, 360, 80)), seed=8)
    for k, col in enumerate(("9cc4b4", "7fb09a")):
        c.new_path(); c.move_to(-10, 960)
        for i in range(41):
            c.line_to(i * 61, 800 - 40 * (1 - k) - 26 * sin(i * .19 + k * 2 + 1))
        c.line_to(2450, 960); c.close_path(); c.set_source_rgb(*I.C(col)); c.fill()
    rng = random.Random(14)
    for x in (-60, 130, 330, 1660, 1850, 2060, 2270):
        house(c, x, 836, rng.uniform(5, 7), rng.choice((1, 2)), 25, rng.randrange(999), A_WIN)
    for x, h in ((60, 5), (610, 5.6), (1690, 6.2), (2200, 5)):
        tree(c, x, 850, h, 40, int(x))
        A_WIN[:] = [q for q in A_WIN if abs(q[0] + q[2] / 2 - x) > .36 * h * 40]
    K.ground_band(c, 1.2, 40, "86bf64", "74ad56")
    for z in (4.6, 5.8, 7.4):
        poly(c, [P(-30, 0, z), P(30, 0, z), P(30, 0, z * 1.1), P(-30, 0, z * 1.1)], "93ca6e", 0, .5, out=False)
    # house
    x0, x1 = P(AX0, 0, ZA)[0], P(AX1, 0, ZA)[0]
    y0, top = P(0, 0, ZA)[1], P(0, 2.95, ZA)[1]
    box(c, x0, top, x1 - x0, y0 - top, "f8e6c8", 1, 3)
    rect(c, x0, y0 - .45 * SA, x1 - x0, .45 * SA, "b9876a")
    line(c, ((x0, y0 - .45 * SA), (x1, y0 - .45 * SA)), "8a5f48", 3)
    chimney(c, x1 - 120, RIDGE_Y + 14, SA, 1.1, .8, 2)
    tiles(c, [(x0 - 50, top + 26), (x1 + 50, top + 26), (x1 - 10, RIDGE_Y), (x0 + 10, RIDGE_Y)], "b4513f", SA * .92, 8, 3)
    n = 22
    for j in range(n):
        a = x0 + 10 + (x1 - x0 - 20) * j / n
        box(c, a, RIDGE_Y - 12, (x1 - x0 - 20) / n, 25, S.lt("b4513f", .18), 8, 2.4)
    box(c, x0 - 56, top + 18, x1 - x0 + 112, 20, CREAM, 4, 3)
    for d in (x0 - 40, x1 + 28):
        box(c, d, top + 36, 13, y0 - top - 40, "d8c8aa", 3, 2.2)
    for xm, wd, h, hh in ((-1.7, 1.9, .85, 1.5), (.35, 1.0, 1.0, 1.3)):
        q = P(xm - wd / 2, h + hh, ZA)
        pane(c, *q, wd * SA, hh * SA, A_WIN if xm > 0 else None, shut="3f8a86", sw=.22 if wd > 1.5 else .3)
        box(c, q[0] - 14, q[1] + hh * SA + 6, wd * SA + 28, 14, CREAM, 3, 2.4)
    for j in range(13):                                              # flower box under the bedroom window
        q = P(-2.6 + j * .15, .84, ZA - .05)
        if j == 0:
            a = P(-2.7, .82, ZA)
            box(c, a[0], a[1], 2.0 * SA, .24 * SA, "a86a48", 4, 2.6)
        oval(c, q[0], q[1] - 6 * (j % 2), 13, 12, ("6fae5c", "ef7f6c", "5a9850", "f7c95e")[j % 4], 1.6)
    K.door(c, 1.9, ZA - .02, 1.0, 2.05, "b4513f", CREAM)
    poly(c, [P(1.15, .3, ZA), P(2.65, .3, ZA), P(2.65, .3, 9.45), P(1.15, .3, 9.45)], "eadcc4", 2.4)
    poly(c, [P(1.15, .3, 9.45), P(2.65, .3, 9.45), P(2.65, 0, 9.45), P(1.15, 0, 9.45)], "cdbb9e", 2.4)
    for k in range(6):
        q = P(1.9 + .15 * k, 0, 9.0 - k * .75)
        oval(c, *q, .42 * QA.pz(9 - k * .75), .11 * QA.pz(9 - k * .75), "e2d6bf", 2.2)
    x, y = P(4.6, 0, 9.4)
    tree(L.front(y), x, y, 4.6, QA.pz(9.4), 21)
    R.bush(c, 3.35, 9.7, 1.3, .8, 3, ("f7c95e", "ef7f6c"))
    N.grass_tufts(c, 0, W, 985, 1330, 80, 3, "5f9c48")
    for i in range(24):
        rr = random.Random(i + 90)
        q = P(rr.uniform(-7, 7), 0, rr.uniform(5, 9))
        oval(c, *q, 6, 5, rr.choice((WHITE, "ffe08a")), 1.2)
    if tod in ("night", "dusk"):
        q = P(2.62, 2.0, ZA)
        with lit():
            box(c, q[0] - 11, q[1] - 16, 22, 32, "fff0b8", 5, 2)
        L.light("far", *q, 230, "ffcf7a", .8)
        L.light("far", *P(-1.7, .02, 9.1), 330, "ffcf7a", .5)
    hedge(c, 0, 1)                                                   # its back half


HX0, HX1, HY = -40, 720, round(QA.zy(8.2))                           # hedge left of the house


def hedge(c, t, back=0):
    rng = random.Random(5)
    for i in range(34 if back else 46):
        x = HX0 + (HX1 - HX0) * rng.random()
        u = rng.random()
        y = HY - (150 - 40 * u if back else 105 * u)
        r = rng.uniform(34, 54)
        col = rng.choice(("4f8d4c", "5f9f58", "437c44")) if back else rng.choice(("5f9f58", "6fae62", "539450"))
        oval(c, x + 2 * sin(t * 1.4 + i), y, r, r * .82, col, 2)
        oval(c, x - r * .25 + 2 * sin(t * 1.4 + i), y - r * .3, r * .4, r * .26, S.lt(col, .2), 0, .8, out=False)


S.MARKS["nl_alder"]["props"].update(lens=(600, HY - 118), aerial=(1210, RIDGE_Y), bed_window=(990, 720), hedge_top=HY - 150)
_g = SA / C.PPM
HIGH["nl_alder"] = dict(ridge=(1075, RIDGE_Y - 2, SA), ridge_r=(1330, RIDGE_Y - 2, SA), ridge_l=(900, RIDGE_Y - 2, SA), slip=(840, RIDGE_Y + 90, SA), catch=(540, 560, SA * 1.1),
                        sink=(620, 760, SA * 1.15), sink_window=(975, 935, SA * 1.15), hedge_sit=(300, HY - 40, 140), hedge_sit2=(470, HY - 40, 140))


@live("alder", QA.zy(9.95))
def alder_house(c, t, o):
    """bedroom window (lamp, wardrobe, bed head), far windows, aerial on the ridge"""
    tod = o["tod"]
    if not A_WIN:
        _again("nl_alder")
    if tod != "day":
        windows(c, A_WIN[:-1], tod, .35, o.get("dark", 0), 7)
    x, y = QA.pt(-2.65, 2.35, ZA)
    w, h = 1.9 * SA, 1.5 * SA
    if o.get("lamp", tod != "day"):
        with lit():
            rect(c, x, y, w, h, "ffd98a"); rect(c, x, y + h * .72, w, h * .28, "e8a860")
            box(c, x + w * .72, y + h * .2, w * .2, h * .8, "a8673f", 3, 2)
            box(c, x + w * .10, y + h * .62, w * .5, h * .38, "f8f0dc", 8, 2); box(c, x + w * .08, y + h * .42, w * .08, h * .58, "8a5236", 4, 2)
            poly(c, [(x + w * .62, y + h * .5), (x + w * .72, y + h * .5), (x + w * .69, y + h * .34), (x + w * .65, y + h * .34)], "fff6d0", 1.6)
            for d in (0, 1):
                poly(c, [(x + d * w, y), (x + w * (.17 if d == 0 else .83), y), (x + w * (.06 if d == 0 else .94), y + h), (x + d * w, y + h)], "3f8a86", 2)
            line(c, ((x + w / 2, y), (x + w / 2, y + h)), "a8672f", 7); line(c, ((x, y + h * .4), (x + w, y + h * .4)), "a8672f", 5)
        lamp(c, x + w / 2, y + h / 2, 300, .3)
    a, ax, ay, s = o.get("aerial", .03 * sin(t * 2.2)), 1210, RIDGE_Y - 6, SA
    a = a(t) if callable(a) else a
    c.save(); c.translate(ax, ay); c.rotate(a)
    for q in (-.35, .35):
        line(c, ((q * s, .32 * s), (0, -.5 * s)), o.get("aerial_col", "5a6a72"), 5)
    line(c, ((0, 0), (0, -2.15 * s)), o.get("aerial_col", "5a6a72"), 9)
    line(c, ((-.75 * s, -1.95 * s), (.75 * s, -1.95 * s)), o.get("aerial_col", "8c9aa2"), 7)
    for k in range(7):
        q = (-.7 + k * .235) * s
        line(c, ((q, (-1.95 - .3 + .025 * k) * s), (q, (-1.95 + .3 - .025 * k) * s)), o.get("aerial_col", "8c9aa2"), 5)
    c.restore()


@live("alder", HY)
def hedge_front(c, t, o):
    hedge(c, t)


@live("alder", "over")
def alder_air(c, t, o):
    if o["tod"] == "night":
        for i in range(7):
            a = max(0, sin(t * 1.5 + i * 1.7))
            lamp(c, (i * 353 + 200) % W, 900 + (i * 97) % 300 + 16 * sin(t + i), 32, .55 * a, "e8ff9a")


# ================================================================== alder_room
QAR = Cam(600, 1.75, 1200)


@place("alder_room", QAR, dict(hero=(1.55, 4.3), other=(2.6, 4.6), left=(-2.6, 4.2), window=(1.05, 4.3)), [box_floor(3.4, 3.4, 5.9)], blocks=[("bed", -2.2, .75, 4.55, 5.75)],
       seats=dict(bed=(-1.3, 5.1, 1, .52), chair=(1.9, 5.2, -1)),
       room=True, views=dict(bed=(950, 760, 1150), two=(1280, 740, 1350), leg=(1180, 800, 620)),
       note="Mr Alder sits up in bed (seat bed, move bed / wake_up / sofa with sort key 1010 so the quilt covers him), leg in plaster on the pillow: extra leg=True. Policeman at hero or on the chair.")
def alder_room(L, c, tod):
    """Mr Alder's bedroom: bed by the window, bedside table, wardrobe, clock, the old television."""
    P = QAR.pt
    R.hall_room(L, 6.2, 7.4, 2.9, "f6e2bd", floor=("c98f62", "b87e54"), kind="wood", beams=False, dado=(.8, "b9d2c2"), lights=None, ceil_col="fbf3e2")
    K.window(L, "far", -1.95, .15, 1.0, 2.45, 6.15, tod, curtains="3f8a86")
    x, y = P(1.0, 2.0, 6.15)
    S.wall_frame(c, x, y - 60, 120, 150, "portrait", 3)
    S.wall_clock(c, *P(2.0, 2.25, 6.15), 40)
    K.box3(c, 2.45, 3.5, 5.6, 6.15, 0, 2.15, "a8673f"); K.quad(c, 2.95, 2.97, .1, 2.05, 5.59, "6f4028")
    K.rug(c, .9, 4.35, 2.6, 1.0, "c8604a", "f0c29c", True)
    K.chair(c, 1.9, 5.2, "3f8a86")
    K.box3(c, 1.0, 1.5, 5.5, 5.9, 0, .55, "b9794c")
    x, y = P(1.25, .55, 5.6)
    box(c, x - 6, y - 60, 12, 60, "8a5236", 2, 2); poly(c, [(x - 40, y - 54), (x + 40, y - 54), (x + 24, y - 112), (x - 24, y - 112)], "ffe6b4", 2.6)
    bed_(c, P, back=True)
    f = L.front(QAR.zy(4.55))
    bed_(f, P, back=False)
    K.box3(c, -3.55, -2.75, 5.2, 5.9, 0, .6, "b9794c")               # old television
    x, y = P(-3.15, .6, 5.3)
    box(c, x - 76, y - 112, 152, 112, "8a5236", 10, 3); box(c, x - 62, y - 100, 96, 84, "4d6a70", 14, 3)
    for k in range(3):
        oval(c, x + 54, y - 84 + k * 26, 8, 8, GOLD, 1.6)
    line(c, ((x, y - 112), (x - 44, y - 178)), NAVY, 4); line(c, ((x, y - 112), (x + 40, y - 172)), NAVY, 4)


def bed_(c, P, back):
    if back:
        K.box3(c, -2.3, -2.15, 4.6, 5.8, 0, 1.25, "8a5236")
        K.box3(c, -2.15, .7, 4.6, 5.8, .1, .5, "a8673f", top="fbf4e4")
        for k, z in enumerate((5.5, 5.0)):
            x, y = P(-1.85, .74, z)
            box(c, x - 62, y - 52, 124, 100, WHITE, 30, 3)
    else:
        poly(c, [P(-2.15, .5, 4.6), P(-1.4, .5, 4.6), P(-1.4, .1, 4.6), P(-2.15, .1, 4.6)], "a8673f", 3)
        poly(c, [P(-2.15, .54, 4.6), P(-1.4, .54, 4.6), P(-1.4, .3, 4.6), P(-2.15, .3, 4.6)], "fbf4e4", 2.6)
        a, b = P(-1.72, .62, 4.6), P(.66, .60, 4.6)                     # quilt: over his lap, hanging down in front
        t0, t1 = P(-1.66, .92, 5.12), P(.66, .74, 5.6)
        poly(c, [a, b, t1, P(-.5, .88, 5.2), t0], "6fae9f", 3)
        poly(c, [a, b, P(.66, .14, 4.58), P(-1.72, .14, 4.58)], "5b9a8c", 3)
        for k in range(8):
            for r in range(3):
                q = P(-1.5 + k * .28, .5 - r * .13, 4.58)
                oval(c, q[0] + 16 * (r % 2), q[1], 11, 9, "f7e0a8", 1.6)
        poly(c, [a, P(-1.46, .62, 4.6), P(-1.42, .92, 5.12), t0], "fbf4e4", 2.6)
        K.box3(c, .68, .82, 4.56, 5.82, 0, .85, "8a5236")


@live("alder_room", QAR.zy(4.5))
def plaster(c, t, o):
    """leg in plaster on a cushion, over the quilt (extra leg=True)"""
    if not o.get("leg", True):
        return
    P = QAR.pt
    a, b = P(-.55, .84, 5.0), P(.42, .98, 5.0)
    x, y = P(.2, .74, 5.0)
    box(c, x - 80, y - 26, 160, 62, "ffd9a0", 26, 3)
    line(c, (a, b), "b9b2a4", 84); line(c, (a, b), "fdfbf4", 76)
    box(c, b[0] - 14, b[1] - 82, 60, 100, "fdfbf4", 24, 3)
    for k in range(4):
        q = a[0] + (b[0] - a[0]) * (k + .6) / 4.4
        line(c, ((q, a[1] - 40 - k * 5), (q + 12, a[1] + 28 - k * 5)), "d9d3c4", 3)
    oval(c, b[0] + 42, b[1] - 62, 15, 17, "e8b48c", 2)

