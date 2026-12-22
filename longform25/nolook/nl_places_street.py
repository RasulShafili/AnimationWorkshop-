"""street: the old town street with the church at its end. Variants +tower (up at the clock and the vane), +sill (one window, close)."""
from nl_places_core import *

QS = Cam(640, 2.0, 1250)
ZH = 9.5                                                          # front of the houses
SH = QS.pz(ZH)                                                    # 131.6 px a metre there
CH = (0, 48)                                                      # church (xm, z)
SIDE_Q, FRONT_W, SILLS = [], [], []                               # windows for the lights; sills = plate places (px)


def _win(c, xm, h, w=1.0, hh=1.35, shut=None, wins=None, z=ZH):
    x, y = QS.pt(xm - w / 2, h + hh, z)
    pane(c, x, y, w * QS.pz(z), hh * QS.pz(z), wins, shut=shut, sw=.23)


def _sill(c, xm, h, w=1.3):
    x, y = QS.pt(xm - w / 2, h, ZH)
    box(c, x, y, w * SH, .1 * SH, CREAM, 3, 2.4)
    poly(c, [(x + 6, y + .1 * SH), (x + w * SH - 6, y + .1 * SH), (x + w * SH - 14, y + .15 * SH), (x + 14, y + .15 * SH)], S.dk(CREAM, .2), 1.6)
    SILLS.append((x + w * SH / 2, y))


def _cob(c, z0, z1, xm, step, seed, col, pal):
    """cobbles in rows"""
    rng = random.Random(seed)
    z = z0
    while z < z1:
        dz = step * (.6 + z / 14)
        p = QS.pz(z)
        x = -xm + rng.uniform(0, step)
        while x < xm:
            w = step * rng.uniform(1.1, 1.8)
            a, b = QS.pt(x, 0, z + dz * .5)
            if -80 < a < W + 80:
                oval(c, a + w * p * .5, b, w * p * .46, max(1.4, dz * .44 * QS.foc * QS.eye / z / z), rng.choice(pal), 0, .55, out=False)
            x += w
        z += dz


_V = dict(wide=(1200, 675, 2400), full=(1050, 800, 1400), clock=(1200, 420, 760), shop=(1850, 760, 900), sills=(560, 760, 900), post=(560, 830, 900), upstairs=(640, 300, 900),
          alone=(1200, 720, 1900))


@place("street", QS, dict(hero=(-1.0, 6.9), other=(.6, 6.9), left=(-4.2, 7.4), right=(3.4, 7.4), lamp=(-3.3, 6.5), shop=(3.6, 8.3), seller=(4.9, 8.5), tree=(6.3, 7.2),
                          road_l=(-3, 4.9), road_r=(3, 4.9), front=(0, 4.4), far=(0, 15), dog=(1.7, 7.2), exit_l=(-9.5, 7), exit_r=(9.5, 7)),
       [box_floor(14, 3.6, 9.2), [(-2.3, 30), (2.3, 30), (2.3, 9), (-2.3, 9)]], blocks=[("bench", -6.2, -4.6, 8.2, 8.9)], seats=dict(bench_l=(-5.75, 8.5, 1), bench_r=(-5.05, 8.5, -1)),
       views=_V, bare=("tower", "vane", "sill"), note="Layers: plates (on; +noplates before c03_n6), wind (THANK YOU WIND shirts, off: +withwind from c03_n7), kite (in the tree, off). extra: clock (h, m), "
                      "dark 0..1 = windows close one after another, plate 'full' / 'choc_gone' / 'soup', turn = vane. Lamp post: marks lamp, props lamp_top.")
def street(L, c, tod):
    """Old town street: brick houses, bakery, shirt shop, biscuit plates on the sills, church clock at the end."""
    del SIDE_Q[:], FRONT_W[:], SILLS[:]
    sky_to(L, tod, 700, sun=(1420, 150, 46))
    K.ground_band(c, 1.2, 400, "b9b9a6", "cdbfa8")
    # the lane behind: hills, church, side houses from far to near
    for k, col in enumerate(("9cc4b4", "7fb09a")):
        oval(c, 1050 + 330 * k, 720, 420, 70 - 12 * k, col, 0, out=False)
    x, y = QS.pt(CH[0], 0, CH[1])
    church(c, x, y, QS.pz(CH[1]), tod)
    for q in (-1.6, 1.9):
        tree(c, *QS.pt(q * 2.2, 0, 44), 4.2, QS.pz(44), 3)
    rng = random.Random(12)
    for z0, z1, h in ((33, 44, 5.4), (24.5, 32.6, 6.2), (17.4, 24.1, 5.6), (ZH, 17, 6.0)):
        for d in (-1, 1):
            xm = d * 2.75
            wall, roof = rng.choice(WALLS), rng.choice(ROOFS)
            P = QS.pt
            poly(c, [P(xm - d * .2, h, z0), P(xm + d * 3.2, h + 2.9, z0), P(xm + d * 3.2, h + 2.9, z1), P(xm - d * .2, h, z1)], roof, 2)
            for j in range(1, 7):
                u = j / 7
                line(c, (P(xm - d * .2 + d * 3.4 * u, h + 2.9 * u, z0), P(xm - d * .2 + d * 3.4 * u, h + 2.9 * u, z1)), S.dk(roof, .25), 1.4, .7)
            K.sidequad(c, xm, z0, z1, 0, h, S.dk(wall, .06 if d > 0 else .12), 2.2)
            K.sidequad(c, xm - d * .02, z0, z1, h - .2, h, CREAM, 1.6)
            K.sidequad(c, xm - d * .02, z0, z1, 0, .45, S.dk(wall, .3), 1.4)
            n = 3
            for f in range(2):
                for j in range(n):
                    a = z0 + (z1 - z0) * (j + .28) / n
                    b = a + (z1 - z0) / n * .42
                    h0 = 1.0 + f * 2.6
                    if f == 0 and j == 1:
                        K.sidequad(c, xm - d * .03, a, b, 0, 2.1, rng.choice((TEAL, "b4513f", "6f9470")), 1.6)
                        continue
                    K.sidequad(c, xm - d * .03, a - .12, b + .12, h0 - .1, h0 + 1.4, CREAM, 1.4)
                    K.sidequad(c, xm - d * .04, a, b, h0, h0 + 1.3, "9fd0da", 1.2)
                    SIDE_Q.append([P(xm - d * .04, h0, a), P(xm - d * .04, h0, b), P(xm - d * .04, h0 + 1.3, b), P(xm - d * .04, h0 + 1.3, a)])
    lane = [QS.pt(-2.75, 0, 46), QS.pt(2.75, 0, 46), QS.pt(2.75, 0, 9.4), QS.pt(-2.75, 0, 9.4)]
    poly(c, lane, "bfae98", 0, out=False)
    c.save(); R.path_of(c, lane); c.clip(); _cob(c, 9.4, 26, 3, .42, 3, None, ("a8967f", "cdbda6", "b3a18b")); c.restore()
    # pavement, kerb, road
    poly(c, [QS.pt(-30, 0, ZH), QS.pt(30, 0, ZH), QS.pt(30, 0, 6.2), QS.pt(-30, 0, 6.2)], "e2d3bb", 0, out=False)
    for z in (6.2, 7.0, 7.85, 8.7):
        line(c, (QS.pt(-12, 0, z), QS.pt(12, 0, z)), "bfae95", 2, .8)
    for k in range(-12, 13):
        line(c, (QS.pt(k * .95, 0, 6.2), QS.pt(k * .95, 0, ZH)), "bfae95", 2, .7)
    poly(c, [QS.pt(-30, 0, 6.2), QS.pt(30, 0, 6.2), QS.pt(30, 0, 1.4), QS.pt(-30, 0, 1.4)], "a9998a", 0, out=False)
    _cob(c, 3.0, 6.0, 9, .34, 6, None, ("978777", "bbab9a", "a39382"))
    poly(c, [QS.pt(-30, .0, 6.2), QS.pt(30, .0, 6.2), QS.pt(30, -.0, 6.0), QS.pt(-30, -.0, 6.0)], "f1e6d2", 2.4)
    # ---- left block: house with sills, bakery
    f = c
    def wall(x0, x1, col, h=5.55):
        K.quad(f, x0, x1, 0, h, ZH, col, 3)
        K.quad(f, x0, x1, 0, .5, ZH - .01, S.dk(col, .28), 2)
        rr = random.Random(int(x0 * 10))
        for _ in range(int((x1 - x0) * 7)):
            a, b = rr.uniform(x0 + .1, x1 - .4), rr.uniform(.7, h - .3)
            q = QS.pt(a, b, ZH)
            box(f, q[0], q[1], .3 * SH, .13 * SH, S.dk(col, .1), 2, 0)
        q = ROOFS[int(abs(x0)) % len(ROOFS)]
        a, b = QS.pt(x0 - .15, h - .02, ZH), QS.pt(x1 + .15, h - .02, ZH)
        tiles(f, [(a[0], a[1]), (b[0], b[1]), (b[0] - 20, a[1] - 260), (a[0] + 20, a[1] - 260)], q, SH, int(x0 * 3) + 9, 3)
        box(f, a[0] - 4, a[1] - .02 * SH, b[0] - a[0] + 8, .2 * SH, CREAM, 3, 2.6)
    shutt = ("3f8a86", "b4513f", "6f9470", "c98a45")

    def flowers(xm, h, seed):
        x, y = QS.pt(xm, h, ZH)
        rr = random.Random(seed)
        box(f, x - .62 * SH, y, 1.24 * SH, .22 * SH, "a86a48", 4, 2.4)
        for j in range(15):
            oval(f, x + (j - 7) * .08 * SH, y - rr.uniform(0, .1) * SH, .09 * SH, .085 * SH, rr.choice(("6fae5c", "5a9850", "ef7f6c", "ffd166", "f6a5b0", "6fae5c")), 1.4)
    wall(-14, -8.7, "d98d6c"); wall(-8.7, -5.4 + 1.25, "fbeed3"); wall(-4.15, -2.75, "e6a583")
    wall(2.75, 6.7, "cfe0d2"); wall(6.7, 9.6, "f4d3a8"); wall(9.6, 14, "d98d6c")
    for k, xm in enumerate((-8.0, -6.5, -4.95, -3.45, -9.6, 3.6, 5.6, 7.4, 8.8)):
        _win(f, xm, 3.35, .95, 1.3, shutt[k % 4], FRONT_W)
        if k % 2 == 0:
            flowers(xm, 3.22, k)
    # ground floor left: two sill windows, a door, the narrow house
    for xm in (-7.95, -6.45):
        _win(f, xm, 1.12, 1.1, 1.25, "3f8a86", FRONT_W); _sill(f, xm, 1.08)
    K.door(f, -5.05, ZH - .02, .95, 2.1, TEAL, CREAM)
    _win(f, -3.45, 1.12, .9, 1.25, None, FRONT_W); _sill(f, -3.45, 1.08, 1.12)
    x, y = QS.pt(-9.5, 0, ZH)                                      # bakery at the left edge
    K.quad(f, -11.6, -8.85, .5, 2.4, ZH - .02, "ffe6b4", 3)
    K.awning(f, -11.8, -8.75, 2.75, ZH - .05, ("d9573f", "fff4dc"), .8)
    # ground floor right: shirt shop with door
    K.quad(f, 3.05, 5.35, .42, 2.35, ZH - .02, CREAM, 3)
    K.quad(f, 3.15, 5.25, .5, 2.27, ZH - .03, "bfe0dc", 2.4)
    K.door(f, 5.95, ZH - .02, .95, 2.15, "b4513f", CREAM)
    K.awning(f, 2.95, 6.55, 2.85, ZH - .05, ("2f7f86", "fff4dc"), .75)
    _win(f, 7.45, 1.12, .95, 1.25, "b4513f", FRONT_W); _sill(f, 7.45, 1.08, 1.12)
    _win(f, 8.85, 1.12, .95, 1.25, "b4513f", FRONT_W); _sill(f, 8.85, 1.08, 1.12)

    def shirt(g, xm, h, col, words=None, s_=1.):
        x, y = QS.pt(xm, h, ZH - .06)
        s = SH * s_
        line(g, ((x - .2 * s, y - .02 * s), (x, y - .1 * s), (x + .2 * s, y - .02 * s)), "8a6a50", 3)
        poly(g, [(x - .16 * s, y), (x - .09 * s, y + .05 * s), (x + .09 * s, y + .05 * s), (x + .16 * s, y), (x + .37 * s, y + .17 * s), (x + .27 * s, y + .3 * s), (x + .2 * s, y + .23 * s),
                 (x + .21 * s, y + .74 * s), (x - .21 * s, y + .74 * s), (x - .2 * s, y + .23 * s), (x - .27 * s, y + .3 * s), (x - .37 * s, y + .17 * s)], col, 2.6)
        if words:
            for j, q in enumerate(("THANK", "YOU", "WIND")):
                R.fit(g, q, x, y + (.29 + j * .15) * s, .35 * s, .14 * s, NAVY)
    for k, (xm, col) in enumerate(((3.65, "f7c95e"), (4.2, "ef8a6b"), (4.75, "8fc7a8"))):
        shirt(f, xm, 1.75, col)
    R.plate(f, 4.75, 2.98, ZH - .06, 2.0, .34, "SHIRTS", "2f7f86")
    w = L.layer("wind", off=True)                                   # c03_n7: the whole shop is about the wind
    K.quad(w, 3.15, 5.25, .5, 2.27, ZH - .03, "bfe0dc", 2.4)
    for xm, col in ((3.52, "fff6e2"), (4.2, "ffd166"), (4.88, "fff6e2")):
        shirt(w, xm, 1.95, col, True, 1.18)
    R.plate(w, 4.75, 2.98, ZH - .06, 2.9, .4, "THANK YOU WIND", "d9573f")
    L.under.add("wind")
    f = L.front(QS.zy(8.05))                                       # rack before the shop is part of the wind layer's depth
    # ---- things on the pavement
    K.bench(c, -5.4, 8.35, 1.7)
    for xm, z in ((-3.3, 6.45), (5.05, 6.45)):
        x, y = QS.pt(xm, 0, z)
        g = L.front(y)
        q = lamp_post(g, x, y, QS.pz(z), on=dark(tod) or tod == "dusk")
        if tod != "day":
            L.light("near", *q, 330, "ffcf7a", .9)
            L.light("far", x, y + 10, 420, "ffcf7a", .4)
    x, y = QS.pt(7.7, 0, 7.5)
    tree(L.front(y), x, y, 5.0, QS.pz(7.5), 6)
    k = L.layer("kite", off=True)
    a, b = x - 165, y - 560
    poly(k, [(a, b - 78), (a + 56, b), (a, b + 92), (a - 56, b)], "ffd166", 3.4); poly(k, [(a, b - 78), (a + 56, b), (a, b)], "ef6f5a", 2.4)
    poly(k, [(a, b + 92), (a - 56, b), (a, b)], "ef6f5a", 2.4)
    line(k, [(a + 14 * sin(j * 1.1), b + 92 + j * 14) for j in range(9)], WHITE, 3)
    R.LAYER_Z.setdefault("nl_street", {})["kite"] = round(y) + 1
    R.planter(L.front(QS.zy(8.9)), 2.6, 8.9, 1.15, 3)
    R.planter(L.front(QS.zy(8.9)), -2.65, 8.9, 1.15, 5)
    K.bicycle(L.front(QS.zy(8.75)), -7.4, 8.75, "ef8a4a")
    if tod == "storm":                                             # wet ground
        g = L.ctx["far"]
        with lit():
            for i in range(24):
                rr = random.Random(i)
                xx, yy = rr.uniform(0, W), rr.uniform(960, 1330)
                oval(g, xx, yy, rr.uniform(70, 210), rr.uniform(7, 20), "a9c4c6", 0, .3, out=False)


_x, _y = QS.pt(CH[0], 0, CH[1])
_s = QS.pz(CH[1])
S.MARKS["nl_street"]["props"].update(clock=(round(_x), round(_y - 13.4 * _s)), vane=(round(_x), round(_y - 24.3 * _s)), lamp_top=QS.P2(-3.3, 3.95, 6.45), kite=(2318, 498),
                                     sills=[QS.P2(xm, 1.08, ZH) for xm in (-7.95, -6.45, -3.45, 7.45, 8.85)])


@live("street", "under")
def far_life(c, t, o):
    """clock, vane, lights in the lane"""
    tod = o["tod"]
    h, m = o.get("clock", (9, 0))
    clock_face(c, _x, _y - 13.4 * _s, 1.55 * _s, h, m, glow=1 if dark(tod) else 0)
    with prop(o["tod"]):                                        # story prop: stays readable at night
        vane(c, _x, _y - 24.3 * _s, _s * 1.1, o.get("turn", .9 * cos(.6 * sin(t * .8))), o.get("bag", False), t)
    if dark(tod):
        lamp(c, _x, _y - 13.4 * _s, 120, .45)
    if tod == "day":
        for i in range(3):
            x, y = (300 + i * 60 + t * 90) % 2500, 130 + i * 34 + 12 * sin(t + i)
            q = 14 * sin(t * 9 + i)
            if 860 < x < 1540:
                line(c, ((x - 20, y - q), (x, y), (x + 20, y - q)), NAVY, 4)


@live("street", QS.zy(9.2))
def fronts_life(c, t, o):
    tod = o["tod"]
    if not FRONT_W:                                                # plate came from the cache: collect the window places once
        _collect()
    d = o.get("dark", 0)
    quad_lights(c, SIDE_Q, tod, .5, d, 4)
    windows(c, FRONT_W, tod, .72 if tod != "sunrise" else .3, d, 11)
    if tod != "day" and d < .97:                                   # the bakery window
        with lit():
            x, y, w, h = QS.rect(-11.5, -8.95, .6, 2.3, ZH)
            rect(c, x, y, w, h, "ffd98a", .75)
    if o["flags"].get("plates", True):
        st = o.get("plate", "soup" if tod == "storm" else "full")
        for i, (x, y) in enumerate(SILLS):
            with prop(tod):
                if o.get("plate", "full"):                                  # plate=None: bare sill (before the biscuits start)
                    biscuit_plate(c, x, y, SH * 1.5, st if i == o.get("which", 1) or st == "soup" else "full", t)


def _collect():
    keep = {k: dict(v) if isinstance(v, dict) else v for k, v in R.LAYER_Z.items()}
    L = S.Layers("day", dict(pal={}, clutter=1, empty=False))
    S.DRAW["nl_street"](L, dict(pal={}, clutter=1, empty=False, tod="day", variant=""))
    R.LAYER_Z.update(keep)


def biscuit_plate(c, x, y, m, state="full", t=0., label="FOR THE WIND", settle=0.):
    """plate standing on y with 5 biscuits. state full / choc_gone / raisin (only one left) / soup (rain) / empty. m = px a metre.
    settle 0..1: the two biscuits on top sink into the hole of the chocolate one."""
    r = .19 * m
    S.shadow(c, x, y, r * 1.1, .2)
    oval(c, x, y - .02 * m, r, r * .26, "8fcac6", max(1.6, .009 * m)); oval(c, x, y - .034 * m, r * .86, r * .19, WHITE, max(1.2, .006 * m))
    if state == "soup":
        oval(c, x, y - .036 * m, r * .8, r * .165, "c29a68", 1.6)
        for j in range(5):
            a = j * 1.3 + .2
            oval(c, x + cos(a) * r * .45, y - .04 * m + sin(a) * r * .08 + .003 * m * sin(t * 3 + j), r * .2, r * .055, "e0b67e", 1.4)
        with lit():
            u = t * 1.6 % 1
            oval(c, x + r * .2, y - .04 * m, r * .5 * u, r * .12 * u, WHITE, 0, .5 * (1 - u), out=False)
    elif state != "empty":
        cook = [(-.46, .02, 0), (.46, .02, 0), (0, .045, 1), (-.2 + .03 * settle, .10 - .055 * settle, 0), (.24 - .05 * settle, .10 - .045 * settle, 0)]
        for j, (a, b, choc) in enumerate(cook):
            if (choc and state in ("choc_gone", "raisin")) or (state == "raisin" and j != 1):
                continue
            q = r * .30
            yy = y - .036 * m - b * m
            col = "7a4632" if choc else "e8b068"
            oval(c, x + a * r, yy, q, q * .62, S.dk(col, .22), max(1.4, .007 * m)); oval(c, x + a * r, yy - .009 * m, q * .96, q * .55, col, 0, out=False)
            for e in range(5):
                k = e * 1.7 + j
                oval(c, x + a * r + cos(k) * q * .55, yy - .010 * m + sin(k) * q * .28, q * .11, q * .09, "4a2a22" if not choc else "f3dfc0", 0, out=False)
    if label and m > 150:
        w = r * 1.5
        box(c, x - w / 2, y - .012 * m, w, .085 * m, "fff6dc", 3, max(1.4, .007 * m))
        R.fit(c, label, x, y + .048 * m, w * .9, .05 * m, "b4513f")


@live("street", "over", "*")
def weather(c, t, o):
    if o["tod"] == "storm":
        c.save()
        if o.get("dry"):                                           # extra dry = polygon (plate pixels) where no rain falls: under an umbrella
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            c.rectangle(-200, -200, W + 400, H + 400)
            c.move_to(*o["dry"][0])
            for q in o["dry"][1:]:
                c.line_to(*q)
            c.close_path()
            c.clip()
            c.set_fill_rule(cairo.FILL_RULE_WINDING)
        rain(c, t, o.get("rain", 1), floor=(930, 1340) if not o["var"] else None)
        c.restore()
    elif o["var"] == "":
        with graded(o["tod"]):
            for i in range(5):                                     # leaves the wind carries
                u = (t * .11 + i * .21) % 1
                x, y = -80 + 2560 * u, 620 + 330 * sin(i * 2.1) * .5 + 60 * sin(u * 17 + i) + 200 * u
                c.save(); c.translate(x, y); c.rotate(t * 3 + i); oval(c, 0, 0, 13, 6, ("e8a24a", "d9703f", "8fae55")[i % 3], 1.6); c.restore()


# ------------------------------------------------------------------ +tower
QT = Cam(1900, 2.0, 1250)
TX, TS, TB = 1200, 92., 1200 + 5.8 * 92                           # tower axis, px a metre, y of its foot (far below the frame)
TCK = (TX, TB - 13.4 * TS, 1.55 * TS)
UP = 760                                                          # +vane = the same tower seen 8 m higher
for _v in ("tower", "vane"):
    R.CAMS["nl_street+" + _v] = QS; S.MARKS["nl_street+" + _v] = S.MARKS["nl_street"]; S.WALK["nl_street+" + _v] = S.WALK["nl_street"]
R.FRAMES["nl_street+vane"] = dict(vane=(1200, 330, 900), low=(1200, 620, 2100))
HIGH["nl_street+vane"] = dict(fly=(1420, 420, TS), beside=(1010, 390, TS), spire=(1330, 760, TS))
R.FRAMES["nl_street+tower"] = dict(clock=(1200, TCK[1] + 6, 620), hands=(1200, TCK[1] + 60, 480), tower=(1200, 675, 2100))
HIGH["nl_street+tower"] = dict(fly=(1420, TCK[1] + 210, TS * 1.0), ledge=(1200, TB - 11.27 * TS, TS), beside=(960, TCK[1] + 150, TS))


def _tower_near(tod):
    def fn(c):
        with graded(tod):
            for d in (-1, 1):                                      # houses below the tower, seen from the air
                for k in range(3):
                    house(c, TX + (d * (420 + k * 420)) - 190, 1480 + 40 * k, 6.5, 2, 58, 7 + k + 10 * d, _TW, "eave", slope=3.2)
            church(c, TX, TB, TS, tod, body=False)
    return surf(W, H + UP, fn, 0, -UP)


_TW = []


@live("street", "under", "vane")
def vane_view(c, t, o):
    tower_view(c, t, o)


@live("street", "under", "tower")
def tower_view(c, t, o):
    """the church tower at 92 px a metre: clock 285 px wide, vane, sky (LOW and INSERT shots)"""
    tod = o["tod"]
    sky(c, tod, 1250, 9)
    if tod != "storm":
        moon(c, 1930, 210, 84 if tod == "night" else 60, tod)
    for i, (x, y, w, h) in enumerate(((330, 560, 760, 190), (2050, 700, 760, 200), (1300, 330, 460, 110))):
        cumulus(c, (x + t * 14 + 700) % (W + 1400) - 700, y, w, h, tod, 20 + i, .6 if dark(tod) else 1)
    up = UP if o["var"] == "vane" else 0
    c.save(); c.translate(0, up)
    f = cached(_far_for_tower, tod)
    f.draw(c, -500, 330)
    c.set_source_surface(cached(_tower_near, tod), 0, -UP); c.paint()
    windows(c, _TW, tod, .5, o.get("dark", 0), 6)
    h, m = o.get("clock", (9, 0))
    clock_face(c, *TCK, h, m, o.get("sec"), glow=1 if dark(tod) else 0)
    if dark(tod):
        lamp(c, *TCK[:2], 420, .3)
    with prop(o["tod"]):                                        # story prop: stays readable at night
        vane(c, TX, TB - 24.3 * TS + .0, TS * .95, o.get("turn", .92 * cos(.5 * sin(t * .8))), o.get("bag", False), t)
    c.restore()


def _far_for_tower(tod):
    import nl_places_roofs as RF
    return RF._far(tod)


# ------------------------------------------------------------------ +sill
SX, SY, SM = 1200, 1010, 760.                                      # plate place and px a metre
R.CAMS["nl_street+sill"] = R.CAMS["nl_street"]; S.MARKS["nl_street+sill"] = S.MARKS["nl_street"]; S.WALK["nl_street+sill"] = S.WALK["nl_street"]
R.FRAMES["nl_street+sill"] = dict(plate=(SX, SY - 80, 900), window=(SX, 640, 1700), eye=(SX, 560, 620))
HIGH["nl_street+sill"] = dict(plate=(SX, SY, SM), cat=(SX + 330, SY - 8, SM), inside=(SX, 1240, 560))


def _sill_wall(tod):
    def fn(c):
        with graded(tod):
            rect(c, -5, -5, W + 10, H + 10, "e6a583")
            for r in range(16):
                for k in range(-1, 14):
                    x = k * 190 + (95 if r % 2 else 0)
                    box(c, x + 5, r * 88 + 5, 180, 78, random.Random(r * 40 + k).choice(("e6a583", "e09c7a", "ebae8d", "dc9472")), 6, 1.6)
            box(c, 560, 130, 1280, 900, CREAM, 10, 6)
            for d in (-1, 1):
                x = 330 if d < 0 else 1850
                box(c, x, 150, 220, 860, "3f8a86", 8, 5)
                for j in range(15):
                    box(c, x + 24, 176 + j * 54, 172, 40, S.dk("3f8a86", .12), 4, 2.4)
    return surf(W, H, fn)


@live("street", 10, "sill")
def sill_back(c, t, o):
    """close window: extra open 0..1 (curtains), inside 'light' / 'dark'. People inside: movers with a sort key under 500."""
    c.set_source_surface(cached(_sill_wall, o["tod"]), 0, 0); c.paint()
    light = o.get("inside", "light" if o["tod"] not in ("day", "sunrise") else "dark") == "light"
    with lit() if light else contextlib.nullcontext():
        rect(c, 600, 170, 1200, 820, "ffd27c" if light else "5f8f98")
        rect(c, 600, 700, 1200, 290, "f0b860" if light else "4d7a84")
        box(c, 700, 420, 220, 290, "e79a5a" if light else "557f88", 8, 3); box(c, 1450, 380, 240, 170, "d98a52" if light else "557f88", 6, 3)
        for k in range(4):
            box(c, 1470 + k * 50, 410, 34, 110, ("c8604a", "3f8a86", "f7e0a8", "8a5a9a")[k], 3, 2)


@live("street", 500, "sill")
def sill_front(c, t, o):
    u = 1 - .78 * min(1, max(0, o.get("open", 1.)))
    light = o.get("inside", "light" if o["tod"] not in ("day", "sunrise") else "dark") == "light"
    for d in (-1, 1):                                              # curtains
        w = 600 * u
        x0 = 600 if d < 0 else 1800 - w
        with lit() if light else contextlib.nullcontext():
            rect(c, x0, 170, w, 820, "ef8a6b")
            for k in range(6):
                x = x0 + w * (k + .5) / 6
                rect(c, x - w * .03, 170, w * .06 + 2, 820, "cf6c50", .7)
            rect(c, x0, 940, w, 24, "ffe2b0")
    for x in (600, 1200, 1800):
        if x != 1200 or not o.get("open_sash", True):
            box(c, x - 16, 160, 32, 840, CREAM, 3, 3)
    box(c, 580, 150, 1240, 34, CREAM, 3, 3)
    y = SY
    poly(c, [(520, y - 26), (1880, y - 26), (1930, y + 26), (470, y + 26)], "fff6e4", 4)
    box(c, 470, y + 26, 1460, 58, CREAM, 6, 4)
    rect(c, 500, y + 84, 1400, 26, "8a5a44", .5)
    if o.get("plate", "full"):
        with prop(o["tod"]):
            biscuit_plate(c, SX, y + 12, SM * 1.35, o.get("plate", "soup" if o["tod"] == "storm" else "full"), t, o.get("label", "FOR THE WIND"), o.get("settle", 0.))

