"""roofs: the night town from the air. Everything scrolls. See nl_places for the keys and extras."""
from nl_places_core import *
from nl_places_core import _g                                     # noqa: F401

QR = Cam(560, 2.2, 1250)                                          # ppm(y) = (y - 560) / 2.2: 200 px a metre on the near ridge at y 1000
HZ = 760

# ---- strips (painted in day colours under graded(tod))
FAR_W, MID_W, NEAR_W = 3000, 3200, 4400
CHURCH_X, CHURCH_Y, CHURCH_S = 1780, 860, 17.


def _far(tod):
    wins = []

    def fn(c):
        rng = random.Random(8)
        with graded(tod):
            for k, (y, h, col) in enumerate(((730, 90, "9cc4b4"), (770, 70, "7fb09a"))):
                c.new_path(); c.move_to(-10, 1000)
                for i in range(61):
                    x = i * FAR_W / 60
                    c.line_to(x, y - h * (.5 + .3 * sin(x * tau * (2 + k) / FAR_W + k) + .2 * sin(x * tau * 5 / FAR_W)))
                c.line_to(FAR_W + 10, 1000); c.close_path(); c.set_source_rgb(*I.C(col)); c.fill()
            x = 0
            while x < FAR_W - 40:
                w = rng.uniform(4, 7)
                if not CHURCH_X - 60 < x < CHURCH_X + 250:
                    house(c, x, 835 + rng.uniform(-8, 10), w, rng.choice((1, 2, 2, 3)), 13, rng.randrange(9999), wins)
                x += w * 13 + rng.uniform(-6, 16)
            church(c, CHURCH_X, CHURCH_Y, CHURCH_S, tod)
            x = -10
            while x < FAR_W:
                r = rng.uniform(16, 34)
                oval(c, x, 850 + rng.uniform(0, 10), r, r * .8, rng.choice(("6aa66a", "549058", "7db574")), 1.4)
                x += r * 1.5
            rect(c, -10, 850, FAR_W + 20, 700, "7f9a86")
    s = Strip(FAR_W, 380, 1150, fn)
    s.wins = wins[:len(wins) // 3]
    return s


def _mid(tod):
    wins = []

    def fn(c):
        rng = random.Random(21)
        with graded(tod):
            for row, (y, s) in enumerate(((965, 25), (1075, 34))):
                x = 30 * row
                while x < MID_W - 5 * s:
                    w = min(rng.uniform(5, 8.5), (MID_W - x) / s)
                    house(c, x, y + 100 + rng.uniform(-6, 6), w, rng.choice((2, 2, 3)), s, rng.randrange(9999), wins, slope=2.8)
                    x += w * s + rng.uniform(4, 30)
                    if rng.random() < .3:
                        tree(c, x + 20, y + 105, rng.uniform(4.5, 6), s, rng.randrange(99)); x += 60
            rect(c, -10, 1176, MID_W + 20, 500, "8f8378")
    s = Strip(MID_W, 640, 900, fn)
    s.wins = wins[:len(wins) // 3]
    return s


RIDGES = []                                                      # (x0, x1, y) of the near roofs, strip px


def _near(tod):
    wins, s = [], 92
    del RIDGES[:]

    def fn(c):
        rng = random.Random(5)
        with graded(tod):
            plan = [(0, 9.4, 1002, ROOFS[0], 2.7), (9.6, 7.2, 1060, ROOFS[5], 2.4), (17.2, 10.5, 985, ROOFS[2], 2.9), (28, 6.6, 1090, ROOFS[3], 2.3),
                    (35, 12.4, 1010, ROOFS[1], 2.8)]
            for k, (xm, w, ridge, roof, sl) in enumerate(plan):
                x, pw, rh = xm * s, w * s, sl * s
                y = ridge + rh                                    # eave
                wall = WALLS[(k * 3) % len(WALLS)]
                box(c, x + .25 * s, y, pw - .5 * s, 800, wall, 1, 3)
                n = int(w / 2)
                for f in range(2):
                    for j in range(n):
                        pane(c, x + pw * (j + .5) / n - .5 * s, y + .6 * s + f * 2.7 * s, s, 1.4 * s, wins, shut=("3f8a86", None, "b4513f")[k % 3])
                tiles(c, [(x - .1 * s, y + .2 * s), (x + pw + .1 * s, y + .2 * s), (x + pw - .25 * s, ridge), (x + .25 * s, ridge)], roof, s, 40 + k, 3)
                box(c, x - .2 * s, y + .14 * s, pw + .4 * s, .16 * s, CREAM, 3, 2.4)
                for j in range(int(w / .5)):                      # ridge caps: the line he runs on
                    box(c, x + .25 * s + j * (pw - .5 * s) / int(w / .5), ridge - .1 * s, (pw - .5 * s) / int(w / .5), .22 * s, S.lt(roof, .16), .08 * s, 2.2)
                for q in ((.3, .72) if w > 9 else (.5,)):         # dormers and a skylight
                    dx, dy, a = x + pw * q, ridge + rh * .82, 1.15 * s
                    box(c, dx - a * .62, dy - a * 1.0, a * 1.24, a * 1.05, wall, 2, 2.6)
                    pane(c, dx - a * .34, dy - a * .84, a * .68, a * .76, wins)
                    poly(c, [(dx - a * .86, dy - a * .92), (dx + a * .86, dy - a * .92), (dx, dy - a * 1.6)], S.dk(roof, .14), 2.8)
                if w > 9:
                    a = x + pw * .52
                    poly(c, [(a - .5 * s, ridge + rh * .62), (a + .5 * s, ridge + rh * .62), (a + .46 * s, ridge + rh * .28), (a - .46 * s, ridge + rh * .28)], CREAM, 2.4)
                    poly(c, [(a - .4 * s, ridge + rh * .57), (a + .4 * s, ridge + rh * .57), (a + .36 * s, ridge + rh * .33), (a - .36 * s, ridge + rh * .33)], "9fd0da", 2)
                RIDGES.append((x + .3 * s, x + pw - .3 * s, ridge))
            for x, y, p in ((8.75, 1002, 3), (16.2, 1060, 2), (27.0, 985, 2), (46.3, 1010, 3)):
                chimney(c, x * s, y + .1 * s, s, 1.5, .95, p)
            for x, y in ((13, 1060), (31, 1090)):                 # aerials
                line(c, ((x * s, y), (x * s, y - 1.9 * s)), NAVY, 6)
                for j in range(4):
                    line(c, ((x * s - (.6 - j * .1) * s, y - (1.8 - j * .28) * s), (x * s + (.6 - j * .1) * s, y - (1.8 - j * .28) * s)), NAVY, 4)
    q = Strip(NEAR_W, 780, 1300, fn)
    q.wins = wins[:len(wins) // 3]
    return q


def _viaduct(tod):
    def fn(c):
        with graded(tod):
            c.save()
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            c.rectangle(-30, 892, 2460, 420)
            for k in range(8):
                x = 150 + k * 300
                c.new_sub_path(); c.move_to(x - 118, 1312); c.line_to(x - 118, 1050); c.arc(x, 1050, 118, pi, tau); c.line_to(x + 118, 1312); c.close_path()
            c.set_source_rgb(*I.C("d59a78")); c.fill_preserve()
            c.new_path()
            for k in range(8):
                x = 150 + k * 300
                c.new_sub_path(); c.move_to(x - 118, 1312); c.line_to(x - 118, 1050); c.arc(x, 1050, 118, pi, tau); c.line_to(x + 118, 1312)
            c.set_source_rgb(*I.C("7a4a3c")); c.set_line_width(3); c.stroke(); c.restore()
            for k in range(8):
                x = 150 + k * 300
                for j in range(9):
                    a = pi + (j + .5) * pi / 9
                    line(c, ((x + cos(a) * 120, 1050 + sin(a) * 120), (x + cos(a) * 146, 1050 + sin(a) * 146)), "a8674f", 5)
            rect(c, -30, 878, 2460, 26, CREAM); line(c, ((-30, 878), (2430, 878)), "8a6a50", 3); line(c, ((-30, 904), (2430, 904)), "8a6a50", 3)
            for x in range(20, 2400, 100):
                rect(c, x, 846, 6, 34, NAVY)
            line(c, ((-10, 850), (2410, 850)), NAVY, 5)
    return Strip(2400, 830, 490, fn)


SEA = dict(CLOUD, night=("1a4a5e", "3f7f8c", "b4dcd8"))


def puffs(c, pts, tod, k=1.):
    """soft moonlit cloud heap: pts = [(x, y, r)] back to front; body, then the lit upper side. No outlines, no flat bottoms."""
    sh, body, top = SEA[tod]
    with lit():
        for x, y, r in pts:
            g = cairo.LinearGradient(0, y - r, 0, y + r * .75)
            for u, q in ((0, S.hexmix(body, top, .85 * k)), (.32, S.hexmix(body, top, .35 * k)), (.7, body), (1, S.hexmix(body, sh, .8))):
                g.add_color_stop_rgb(u, *I.C(q))
            c.save(); c.translate(x, y); c.scale(1.25, 1); c.new_path(); c.arc(0, 0, r, 0, tau); c.restore()
            c.set_source(g); c.fill()


def _cloudsea(tod):
    """periodic cloud floor for +clouds: three rows, near = bigger"""
    def fn(c):
        rng = random.Random(3)
        c.rectangle(0, 0, 3000, 3000); c.clip()
        for row, (y, r, n) in enumerate(((850, 62, 26), (930, 100, 17), (1060, 160, 12))):
            pts = [((k + rng.uniform(.1, .9)) * 3000 / n, y + r * .55 + rng.uniform(-.35, .25) * r, r * rng.uniform(.7, 1.15)) for k in range(n)]
            pts += [(x + 3000 * d, a, b) for x, a, b in pts for d in (-1, 1) if -400 < x + 3000 * d < 3400]
            puffs(c, sorted(pts, key=lambda q: q[1]), tod, .55 + .2 * row)
            with lit():
                g = cairo.LinearGradient(0, y + r * .5, 0, y + r * 1.9)
                q = I.C(SEA[tod][0])
                g.add_color_stop_rgba(0, *q, 0); g.add_color_stop_rgba(1, *q, 1)
                c.rectangle(-10, y + r * .5, 3020, 900); c.set_source(g); c.fill()
    return Strip(3000, 640, 980, fn)


def _train(tod):
    """one coach of the last train, 1500 x 330 px (75 px a metre): windows are holes with warm light behind"""
    def fn(c):
        with graded(tod):
            for x in (190, 330, 1170, 1310):
                oval(c, x, 300, 36, 36, INK, 3); oval(c, x, 300, 18, 18, "8c98a4", 2)
            box(c, 120, 262, 290, 32, "33434e", 8, 3); box(c, 1100, 262, 290, 32, "33434e", 8, 3)
            box(c, 6, 20, 1488, 246, "d9573f", 30, 4)
            box(c, 6, 20, 1488, 34, "f3e2c2", 16, 3)
            box(c, 8, 196, 1484, 22, "f7d9a0", 2, 2)
        with lit():
            for k in range(8):
                x = 70 + k * 172
                if k in (2, 5):
                    box(c, x + 10, 60, 112, 200, "b5442f" if tod == "day" else "6b3a3a", 6, 3)
                    box(c, x + 30, 76, 72, 92, "ffe3a0", 8, 3)
                else:
                    box(c, x, 72, 146, 104, "fff0c4", 14, 5)
                    rect(c, x + 6, 134, 134, 38, "e2a05a", .5)
                    line(c, ((x + 73, 74), (x + 73, 92)), "c98a48", 3)
    return surf(1500, 340, fn)


# ---- the set
_views = dict(ridge=(660, 905, 1250), chimney=(805, 900, 760), sky=(1200, 430, 1500), train=(1200, 760, 1900), church=(1780, 640, 1000))


@place("roofs", QR, dict(hero=(-2.6, 6.25), other=(-1.2, 6.25), ridge_end=(-.4, 6.25), start=(-5, 6.25)), [box_floor(9, 5.6, 6.6)], views=_views, tod="night", bare=("clouds", "train"),
       note="Night town from the air. extra: scroll (px), speed (px/s of the near roofs, + = he flies right), rise (px up), dark 0..1 "
            "(windows close), train (px position or True = drives by), clock (h, m). Variants +clouds (above the clouds), +train (beside the last train).")
def roofs(L, c, tod):
    """The town from above: roofs, church, last train, clouds and moon; everything scrolls."""


HIGH["nl_roofs"] = dict(ridge=(640, 995, 200), ridge2=(840, 995, 200), start=(250, 995, 200), cat=(805, 868, 200), above=(1000, 620, 150), fly=(1150, 560, 170), high=(1250, 330, 130),
                        by_train=(1250, 760, 120), small=(1300, 300, 46))
HIGH["nl_roofs+clouds"] = dict(lie=(1190, 905, 190), stand=(1190, 905, 190), fly=(1150, 560, 170), high=(1400, 380, 90), small=(1500, 300, 46))
HIGH["nl_roofs+train"] = dict(fly=(1040, 640, 190), window=(1040, 560, 190), high=(1250, 330, 130))
for _v in ("clouds", "train"):
    S.MARKS["nl_roofs+" + _v] = S.MARKS["nl_roofs"]; S.WALK["nl_roofs+" + _v] = S.WALK["nl_roofs"]; R.CAMS["nl_roofs+" + _v] = QR
R.FRAMES["nl_roofs+clouds"] = dict(cloud=(1190, 850, 1250), sky=(1300, 480, 1700))
R.FRAMES["nl_roofs+train"] = dict(window=(1200, 640, 1150), run=(1200, 675, 2100))


def pan(o, t):
    """(scroll px, rise px) of this moment. extra scroll / rise may be functions of t (a flight path)."""
    s, r = o.get("scroll", 0.), o.get("rise", 0.)
    s = s(t) if callable(s) else s + o.get("speed", 0.) * t
    return s, (r(t) if callable(r) else r)


@live("roofs", "under", "*")
def backdrop(c, t, o):
    tod = o["tod"]
    s, r = pan(o, t)
    sky(c, tod, HZ + 90)
    if tod == "night":
        with lit():
            for k in range(16):                                    # a few stars blink
                a = .5 + .5 * sin(t * 2.3 + k * 1.9)
                oval(c, (k * 487) % W, 40 + (k * 151) % 430, 3.2, 3.2, "f4ffff", 1, .75 * a, out=False)
    big = o["var"] == "clouds"
    moon(c, 1830 if big else 520, (300 if big else 230) + r * .02, 128 if big else 74, tod)
    for i, (x, y, w, h) in enumerate(((300, 520, 700, 150), (1250, 420, 520, 110), (2050, 590, 800, 170))):
        q = (x - s * .05 + t * 9) % (W + 1200) - 600
        cumulus(c, q, y + r * .06, w, h, tod, 60 + i, .5 if tod == "night" else .95)
    if big:
        sea = cached(_cloudsea, tod)
        far = cached(_far, tod)
        # the church spire pokes out of the clouds far away
        c.save(); c.translate(-s * .06 % W * 0 + 520 - CHURCH_X, 150 + r * .06); c.rectangle(CHURCH_X - 60, 380, 120, 490); c.clip(); far.draw(c, 0, 0); c.restore()
        c.save(); c.translate(0, -70 + r * .12); sea.draw(c, -s * .12 + 700, 0); c.restore()
        with lit():
            for x in (760, 1900, 2500, 3100):                     # town light through the holes
                q = (x - s * .12) % 3000
                c.save(); c.set_operator(cairo.OPERATOR_SCREEN); halo(c, q, 1010 + r * .12, 210, 34, "ffc163", .5 if tod == "night" else 0); c.restore()
        return
    f = cached(_far, tod)
    f.draw(c, -s * .10, r * .10)
    windows(c, _near_x(f, -s * .10), tod, .42, o.get("dark", 0), 3, 0, r * .10)
    for x in f.xs(CHURCH_X, -s * .10):
        yy = CHURCH_Y + r * .10
        h, m = o.get("clock", (9, 0))
        clock_face(c, x, yy - 13.4 * CHURCH_S, 1.55 * CHURCH_S, h, m, glow=1 if dark(tod) else 0)
        vane(c, x, yy - 24.3 * CHURCH_S, CHURCH_S, .9 * cos(.5 * sin(t * .7)))
        if dark(tod):
            lamp(c, x, yy - 13.4 * CHURCH_S, 95, .4)
    haze(c, tod, 800 + r * .1, 130)
    m = cached(_mid, tod)
    if o["var"] != "train":
        m.draw(c, -s * .34, r * .34)
        windows(c, _near_x(m, -s * .34), tod, .5, o.get("dark", 0), 5, 0, r * .34)
        haze(c, tod, 1120 + r * .34, 110, .5)


def haze(c, tod, y, h, k=1.):
    col = dict(night="2f7f86", dusk="ffb98a", sunrise="ffe0b0", storm="93a8ac").get(tod, "e6f6f4")
    with lit():
        g = cairo.LinearGradient(0, y - h, 0, y + h)
        q = I.C(col)
        for u, a in ((0, 0), (.5, .34 * k), (1, 0)):
            g.add_color_stop_rgba(u, *q, a)
        c.rectangle(-60, y - h, W + 120, 2 * h); c.set_source(g); c.fill()


def _near_x(strip, dx):
    """windows of a strip moved to the screen (order stays, so each keeps its light)"""
    out = []
    for x, y, w, h in strip.wins:
        q = (x + dx) % strip.w
        out.append((q if q < W + 200 else q - strip.w, y, w, h))
    return out


def coach_line(c, t, o, x0, y, k, n=4, body=None, sleeper=0, tod="night"):
    """train of n coaches, x0 = left end, y = rail, k = size (1 = 75 px a metre). The only passenger sleeps in coach `sleeper`."""
    body = body or cached(_train, tod)
    for i in range(n):
        x = x0 + i * 1512 * k
        if not -1600 * k < x < W + 100:
            continue
        b = 2.2 * k * sin(t * 13 + i)
        c.save(); c.translate(x, y - 336 * k + b); c.scale(k, k)
        c.set_source_surface(body, 0, 0); c.paint()
        if i == sleeper:
            with lit():
                c.save(); I.rrect(c, 762, 74, 142, 100, 12); c.clip()
                rect(c, 755, 70, 160, 110, "ffe9b0")
                box(c, 772, 118, 60, 70, "4f8f88", 10, 3)
                M.draw(c, "eyes_shut", "X61:elder:m", 836, 274, t * .5, 1, .5, over=dict(emo="neutral", mouth=0))
                rect(c, 755, 70, 160, 110, "ffd070", .12)
                c.restore()
                for a, b_ in ((776, 96), (786, 96)):
                    line(c, ((a, 84), (a + 22, 166)), WHITE, 5, .35)
        c.restore()
    if dark(tod):
        for i in range(n):
            x = x0 + i * 1512 * k + 750 * k
            if -900 < x < W + 900:
                lamp(c, x, y - 210 * k, 780 * k, .16)


@live("roofs", 800, "*")
def railway(c, t, o):
    """viaduct with the last train (between the town and the near roofs)"""
    s, r = pan(o, t)
    tod = o["tod"]
    if o["var"] == "clouds" or o.get("train", "") is None:
        return
    v = cached(_viaduct, tod)
    if o["var"] == "train":                                      # close beside it: the train stands in the picture, the world runs
        sp = o.get("speed", 900.) * t + (o.get("scroll", 0) if not callable(o.get("scroll", 0)) else 0)
        m = cached(_mid, tod)
        m.draw(c, -sp * .2, -40)
        windows(c, _near_x(m, -sp * .2), tod, .4, .35, 5, 0, -40)
        haze(c, tod, 1000, 160, .8)
        c.save(); c.translate(-(sp % 2400) * 1.0, 60); v.draw(c, 0, 0); c.restore()
        coach_line(c, t, o, -330 + 12 * sin(t * .7), 945, 1.28, 2, tod=tod)
        with graded(tod):
            for k in range(3):                                   # masts of the line rush by
                x = (k * 1100 - sp * 1.15) % 3300 - 300
                rect(c, x, 150, 22, 860, "3a4a55"); line(c, ((x + 11, 190), (x - 190, 190)), "3a4a55", 13)
            line(c, ((-20, 196), (W + 20, 196)), "2b3942", 4)
        return
    q = -s * .55
    v.draw(c, q, 0 + r * .55 + 30)
    tr = o.get("train", True)
    if tr is not None and tr is not False:
        x = (t * 330 - 1400 if tr is True else tr)
        coach_line(c, t, o, x + (q if tr is True else 0), 910 + r * .55, .42, 4, tod=tod)


@live("roofs", 960, "*")
def near_roofs(c, t, o):
    """near roofs with the ridge he runs on; people with a sort key under 960 fly behind them"""
    if o["var"]:
        return
    s, r = pan(o, t)
    n = cached(_near, o["tod"])
    n.draw(c, -s, r)
    windows(c, _near_x(n, -s), o["tod"], .55, o.get("dark", 0), 9, 0, r)
    for x, y in ((8.75, 1002), (27.0, 985)):                     # chimney smoke
        for q in n.xs(x * 92, -s):
            for k in range(6):
                u = (k / 6 + t * .16) % 1
                with lit():
                    oval(c, q + 14 + 90 * u + 10 * sin(6 * u + t), y - 190 - 170 * u + r, 14 + 34 * u, 12 + 26 * u, CLOUD[o["tod"]][2], 0, .34 * (1 - u) * min(1, 6 * u), out=False)


@live("roofs", 900, "*")
def bed_back(c, t, o):
    """the cloud he lies on (+clouds): back half; he sinks `sink` px"""
    if o["var"] != "clouds":
        return
    s, r = pan(o, t)
    puffs(c, [(x - s, y + r + 3 * sin(t + x), a) for x, y, a in ((760, 960, 84), (1640, 965, 90), (900, 925, 98), (1500, 930, 104), (1040, 915, 92), (1360, 912, 96), (1200, 925, 100))], o["tod"])


@live("roofs", 940, "*")
def bed_front(c, t, o):
    if o["var"] != "clouds":
        return
    s, r = pan(o, t)
    puffs(c, [(x - s, y + r + 5 * sin(t * 1.3 + x), a) for x, y, a in ((700, 1010, 90), (1700, 1015, 96), (840, 1000, 96), (1000, 996, 88), (1150, 1000, 94), (1300, 998, 90),
                                                                 (1450, 1002, 98), (1590, 1008, 100))], o["tod"])
    sea = cached(_cloudsea, o["tod"])
    c.save(); c.translate(0, 175 + r * .9); sea.draw(c, -s * .9, 0); c.restore()


@live("roofs", "over", "*")
def wisps(c, t, o):
    """thin near clouds that rush past when he flies (speed) or rises"""
    s, r = pan(o, t)
    k = min(1., abs(o.get("speed", 0)) / 500 + (.6 if callable(o.get("rise", 0)) else 0))
    if o["var"] == "train" or k < .05:
        return
    with lit():
        for i in range(5):
            x = (i * 811 - s * 1.7) % 3600 - 600
            y = (i * 373 + 140 + r * 1.6) % 1500 - 80
            for a, b, q in ((0, 0, 1), (120, 14, .7), (-130, 10, .75)):
                oval(c, x + a, y + b, 210 * q, 24 * q, CLOUD[o["tod"]][2], 0, .13 * k, out=False)
