"""No Look: lawn (grass in front of the stage, crowd behind a rope), lawn+tent (behind a tent, nobody there), lawn+stand (behind the sausage stand)."""
from nl_fest_parts import *
from nl_fest_parts import CR, Z


# =================================================================== lawn
def _g(z):
    return 0. if z < 9 else .20 * (min(z, 60) - 9)


LAWN = HillCam(610, 1.9, 1150, g=_g)


@view("nl_fest_lawn", LAWN, dict(hero=(0, 4.6), left=(-1.5, 4.6), right=(1.5, 4.6), start=(-3.4, 5.0), end=(3.2, 5.0), rope=(0, 7.6), front=(0, 3.4)), floor=[R.box_floor(5, 2.6, 7.65)],
      framings=dict(hero=(1200, 850, 1300), face=(1200, 700, 640), jump=(1200, 700, 1700), low=(1200, 960, 1200)),
      info="open grass between stage and crowd: Ben's jump, the landing in the grass, the two kids at the end")
def lawn(L, c, tod):
    """Grass before the stage, the crowd up the hill behind a rope."""
    hz = LAWN.pt(0, 0, 62)[1]
    sky(L, tod, hz + 40, seed=17, sun=(1500, hz - 60, 60), clouds=[(500, 300, 600, 160), (1720, 270, 520, 130)])
    treeline(c, 61, -80, 80, seed=9, hm=5.5, step=3.6)
    meadow(c, 1.0, 61, "7fb05a", "5f9f4b", seed=7, n=900)
    ground_strings(L, "far_strings", 20, [(-22, 21), (-7.5, 20), (7.5, 20), (22, 21)], tod, hm=6.2, sag=1.4, per=13)
    ground_strings(L, "strings", 7.7, [(-8.8, 7.8), (-3.0, 7.75), (3.0, 7.75), (8.8, 7.8)], tod, hm=4.6, sag=.7, per=10, seed=2)
    f = L.front(LAWN.zy(7.7))
    p = LAWN.pz(7.7)
    for i in range(-4, 5):                                            # posts with a rope
        u, v = LAWN.pt(i * 1.55 + .3, 0, 7.7); line(f, ((u, v), (u, v - .86 * p)), "8a5638", .07 * p); oval(f, u, v - .88 * p, .055 * p, .055 * p, GOLD, 2)
        a = LAWN.pt(i * 1.55 + .3, .78, 7.7); b = LAWN.pt((i + 1) * 1.55 + .3, .78, 7.7)
        line(f, [(a[0] + (b[0] - a[0]) * k / 8, a[1] + .16 * p * 4 * (k / 8) * (1 - k / 8)) for k in range(9)], BERRY, .05 * p)
    def spill():                                                      # warm light of the stage on the grass
        c.save(); c.translate(1200, LAWN.zy(4.4)); c.scale(1, .22); halo(c, 0, 0, 1250, 1250, "ffd9a0", .34 if tod == "night" else .10); c.restore()
    lit(L, spill)
    n = L.ctx["near"]                                                 # blades close to the lens
    rng = random.Random(5)
    for i in range(150):
        x = rng.uniform(-20, W + 20); h = rng.uniform(24, 70) * (1.2 - .5 * math.exp(-((x - 1200) / 700) ** 2))
        if 420 < x < 1980:
            h *= .5
        k = rng.uniform(-14, 14); poly(n, [(x - 5, H + 6), (x + k, H - h), (x + 6, H + 6)], rng.choice(("3f7a40", "4f8f48", "5f9f4b")), 0, out=False)


Z.SEAS["nl_fest_lawn"] = lambda: CR.Sea(LAWN, (8.0, 58.), seed=12, gap=.19, focus=(5., -20.))
FL = [(180, 210, 13, 1), (520, 130, 9, 4), (860, 230, 11, 0), (1460, 180, 14, 2), (1900, 120, 9, 3), (2250, 240, 15, 6), (1180, 110, 7, 5), (2080, 260, 6, 8)]


@live("nl_fest_lawn", "sky")
def lawn_sky(c, t, o):
    fleet(c, t, FL, o["tod"], seed=5)


@live("nl_fest_lawn", "under")
def cloth(c, t, o):
    """cloth = 0..1: Rosie's empty balloon sinks behind the crowd like a handkerchief (c08_n1)"""
    k = o.get("cloth")
    if k is None:
        return
    x, y, m = 1690 - 260 * k + 60 * math.sin(3 * k * math.pi), 40 + 380 * k, 26.
    n = 20; top = []; bot = []
    for i in range(n + 1):
        u = i / n; w = math.sin(math.pi * u) ** .6
        top.append((x + (u - .5) * 15 * m, y - w * (3.6 - 2.0 * k) * m + 1.15 * m * math.sin(8.5 * u + 2.4 * t) * w))
        bot.append((x + (u - .5) * 15 * m, y + w * (2.0 + 1.5 * math.sin(8.5 * u + 2.4 * t + .7)) * m + (.5 * m if i % 2 else 0)))
    poly(c, top + bot[::-1], gc(CORAL, o["tod"]), 4)
    mix = lambda a: [(p[0], p[1] * (1 - a) + q[1] * a) for p, q in zip(top, bot)]
    poly(c, mix(.35) + mix(.62)[::-1], gc(TURQ, o["tod"]), 2)
    for i in range(3, n - 1, 3):
        line(c, (top[i], bot[i]), gc("b84a40", o["tod"]), 2, .5)


# =================================================================== lawn+tent
TENT = HillCam(560, 1.7, 1150)


def crate(c, xm, z, w, h, col="b98a5a", what=None):
    x, y = K.pt(xm, 0, z); p = K.pz(z); K.fshadow(c, xm, z, w * 1.1)
    S.box(c, x - w * p / 2, y - h * p, w * p, h * p, col, 5, 4)
    for i in range(1, 4):
        line(c, ((x - w * p / 2 + 5, y - h * p * i / 4), (x + w * p / 2 - 5, y - h * p * i / 4)), dk(col, .25), 4)
    for s in (-1, 1):
        rect(c, x + s * w * p * .42 - .03 * p, y - h * p, .06 * p, h * p, dk(col, .12))
    if what:
        label(c, what, x, y - h * p * .5, .15 * p, "5a3a28")


@view("nl_fest_tent", TENT, dict(hero=(-.5, 4.6), left=(-1.9, 4.6), splat=(1.75, 4.3), peek=(3.05, 5.6)), floor=[R.box_floor(4, 3.4, 5.8)], blocks=[("cake", 1.1, 2.4, 4.45, 5.0)],
      framings=dict(hero=(1000, 820, 1250), shoes=(1080, 1130, 620), eye=(1830, 600, 460), cake=(1640, 830, 1100)),
      info="behind a striped tent: he lifts off alone, a little girl peeks, he drops on the cake stand")
def tent(L, c, tod):
    """Behind the tent."""
    sky(L, tod, 560, seed=23, clouds=[(420, 420, 520, 130), (2050, 380, 460, 120)])
    treeline(c, 26, -30, 30, seed=3, hm=4.8, step=2.2)
    meadow(c, 1.0, 26, "78a956", "568f45", seed=9, n=900)
    m = L.ctx["mid"]
    zt = 6.2; p = TENT.pz(zt); x0, x1 = TENT.pt(-3.9, 0, zt)[0], TENT.pt(3.2, 0, zt)[0]; yb = TENT.zy(zt); ye = yb - 2.35 * p; ya = yb - 3.5 * p
    n = 14                                                            # canvas wall in stripes, roof above with a scalloped edge
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
        poly(m, [(a, ye), (b, ye), (b + 2, yb), (a - 2, yb)], CREAM if i % 2 else CORAL, 0, out=False)
        ra, rb = x0 + 150 + (x1 - x0 - 300) * i / n, x0 + 150 + (x1 - x0 - 300) * (i + 1) / n
        poly(m, [(ra, ya), (rb, ya), (b, ye), (a, ye)], lt(CREAM, .1) if i % 2 else "e0604e", 0, out=False)
        m.new_path(); m.arc((a + b) / 2, ye - 2, (b - a) / 2, 0, math.pi); m.close_path(); m.set_source_rgb(*I.C(CREAM if i % 2 else CORAL)); m.fill_preserve(); m.set_source_rgb(*I.C("8a3a38")); m.set_line_width(3); m.stroke()
    for i in range(1, n):
        a = x0 + (x1 - x0) * i / n; line(m, ((a, ye + 34), (a, yb)), "8a3a38", 2.5, .45)
    line(m, ((x0, ye), (x0 - 2, yb)), "8a3a38", 5); line(m, ((x1, ye), (x1 + 2, yb)), "8a3a38", 5); line(m, ((x0 + 150, ya), (x1 - 150, ya)), "8a3a38", 5)
    line(m, ((x0 + 150, ya), (x0, ye)), "8a3a38", 5); line(m, ((x1 - 150, ya), (x1, ye)), "8a3a38", 5)
    for s, x in ((-1, x0), (1, x1)):                                  # guy ropes and pegs
        for k in (0, 1):
            a = (x + s * (150 + 90 * k), yb + 34 + 26 * k); line(m, ((x, ye + 6), a), "d9c49a", 6); line(m, ((a[0], a[1] + 14), (a[0] - s * 12, a[1] - 26)), "6a4a3a", 10)
    crate(m, -2.95, 5.4, .95, .62, what="BUNS")
    x, y = TENT.pt(-2.95, .62, 5.4); S.box(m, x - 80, y - 84, 160, 86, "a9784a", 5, 4); label(m, "CUPS", x, y - 42, 34, "5a3a28")
    x, y = TENT.pt(2.62, 0, 5.75)
    for i in range(3):                                                # gas bottles for the burners
        u = x + 74 * i; S.box(m, u - 32, y - 190, 64, 190, (TURQ, "d98a3a", TURQ)[i], 26, 4); S.box(m, u - 13, y - 214, 26, 30, "6a7080", 5, 3)

    def lamp():
        u, v = x0 + (x1 - x0) * .5, ye + 96
        line(m, ((u, ye + 30), (u, v - 28)), "3a3440", 5); poly(m, [(u - 44, v + 4), (u - 20, v - 30), (u + 20, v - 30), (u + 44, v + 4)], "3f4660", 4); oval(m, u, v + 6, 28, 13, "fff2c0", 2)
        glow(m, u, v + 20, 470, "ffd08a", .75 if tod == "night" else .35)
        c2 = m; c2.save(); c2.translate(1080, TENT.zy(4.7)); c2.scale(1, .22); halo(c2, 0, 0, 820, 820, "ffd08a", .38 if tod == "night" else .15); c2.restore()
        masts = [(-60, 330), (640, 210), (1330, 300), (2460, 190)]
        for i, (a, b) in enumerate(zip(masts, masts[1:])):
            bulbs(c, a, b, 70, 13, 11, tod, i)
    lit(L, lamp)


@live("nl_fest_tent", "sky")
def tent_sky(c, t, o):
    fleet(c, t, [(210, 330, 13, 5), (760, 190, 9, 3), (1500, 160, 11, 7), (2150, 300, 15, 1), (1180, 90, 7, 4)], o["tod"], seed=6)


@live("nl_fest_tent", round(TENT.zy(5.7)))
def girl(c, t, o):
    """peek = 0..1: a little girl looks round the canvas on the right (EYES OPEN: he drops)"""
    k = o.get("peek", 0.)
    if k <= 0:
        return
    import la_moves as M
    q = at("lawn:night+tent", 3.62 - .24 * min(1, k), 5.75); edge = TENT.pt(3.2, 0, 6.2)[0] + 4
    c.save(); c.rectangle(edge, 0, W, H); c.clip()
    M.draw(c, "idle", "X31:kid:f", t=t, d=-1, over=dict(emo="surprise", look=(-1., -.35), lean=-.10, blink=0.), **q); c.restore()


@live("nl_fest_tent", round(TENT.zy(4.7)))
def cake(c, t, o):
    """cake = seconds since he fell into it (None = whole); splat, plates and cream"""
    u = o.get("cake"); x, y = TENT.pt(1.75, 0, 4.7); p = TENT.pz(4.7); q = lambda col, k=.55: gc(col, o["tod"], k)
    f = 0. if u is None else min(1., u / .12)
    K_ = .62 * p
    for s in (-1, 1):
        line(c, ((x + s * .55 * p, y - K_ + .22 * p * f * (s > 0)), (x + s * .62 * p, y)), q("8a5638"), .06 * p)
    poly(c, [(x - .72 * p, y - K_), (x + .72 * p, y - K_ + .22 * p * f), (x + .70 * p, y - K_ + .34 * p + .2 * p * f), (x - .70 * p, y - K_ + .34 * p)], q(CREAM), 4)
    for i in range(6):
        a = x - .72 * p + i * .24 * p + .02 * p; poly(c, [(a, y - K_ + .02 * p + .036 * p * i * f), (a + .12 * p, y - K_ + .02 * p + .036 * p * i * f), (a + .12 * p, y - K_ + .33 * p + .03 * p * i * f), (a, y - K_ + .33 * p + .03 * p * i * f)], q(BERRY), 0, .85, out=False)
    if u is None:                                                      # three tiers, cherries, a little balloon on top
        yy = y - K_
        for w, h, col in ((.46, .20, "fff4e2"), (.33, .18, "ffc8d4"), (.20, .16, "fff4e2")):
            S.box(c, x - w * p, yy - h * p, 2 * w * p, h * p, q(col), .03 * p, 4)
            for i in range(int(w * 14)):
                oval(c, x - w * p + (i + .5) * 2 * w * p / int(w * 14), yy - h * p + .02 * p, .034 * p, .045 * p, q("ffffff"), 0, out=False)
            for i in range(int(w * 9)):
                oval(c, x - w * p + (i + .5) * 2 * w * p / int(w * 9), yy - h * p - .022 * p, .026 * p, .026 * p, q("d8343f"), 1.5)
            yy -= h * p
        balloon(c, x, yy + 2, .022 * p, 0, "day")
        for s in (-1, 1):                                              # cup cakes beside it
            for k in (0, 1):
                a = x + s * .55 * p + (k - .5) * .16 * p; b = y - K_; poly(c, [(a - .06 * p, b - .08 * p), (a + .06 * p, b - .08 * p), (a + .045 * p, b), (a - .045 * p, b)], q(TURQ), 3); oval(c, a, b - .10 * p, .07 * p, .055 * p, q("fff4e2"), 2.5)
        return
    rng = random.Random(8)                                             # splat
    for i in range(26):
        a = rng.uniform(-math.pi, 0); v = rng.uniform(1.4, 4.2) * p; k = min(u, .9)
        px, py = x + v * math.cos(a) * k * .62, y - K_ + v * math.sin(a) * k + 4.9 * p * k * k
        gy = y + rng.uniform(-.08, .20) * p
        if py > gy:
            py = gy
        r = rng.uniform(.03, .10) * p; oval(c, px, py, r * (1.4 if py == gy else 1), r * (.45 if py == gy else 1), q(rng.choice(("fff4e2", "ffc8d4", "fff4e2", "d8343f"))), 2.5)
    for i in range(9):
        a = i / 8 - .5; oval(c, x + a * 1.2 * p, y - K_ + .10 * p + a * .2 * p * f - .05 * p * math.cos(a * 3), .13 * p, .09 * p, q("fff4e2" if i % 2 else "ffc8d4"), 3)


# =================================================================== lawn+stand
STD = HillCam(585, 1.75, 1150, g=lambda z: 0. if z < 9 else .16 * (min(z, 60) - 9))


@view("nl_fest_stand", STD, dict(hero=(1.35, 4.3), left=(-.2, 4.0), cook=(-1.35, 6.2), pilot=(3.3, 5.4)), floor=[R.box_floor(4, 3.2, 6.8)], blocks=[("stand", -3.2, .4, 5.4, 5.9)],
      framings=dict(hero=(1560, 800, 1050), face=(1560, 640, 620), stand=(900, 720, 1600)), info="beside and behind the sausage stand: Ben with his hood up, everybody else looks up")
def stand(L, c, tod):
    """The sausage stand at the edge of the crowd."""
    hz = STD.pt(0, 0, 62)[1]
    sky(L, tod, hz + 40, seed=31, sun=(1900, hz - 70, 60), clouds=[(700, 330, 600, 150), (2000, 300, 500, 130)])
    treeline(c, 61, -80, 80, seed=2, hm=5.5, step=3.6)
    meadow(c, 1.0, 61, "7fb05a", "5f9f4b", seed=5, n=800)
    ground_strings(L, "strings", 15, [(-14, 15), (-1.8, 15.5), (9, 15), (20, 16)], tod, hm=5.8, sag=1.2, per=12, seed=1)
    f = L.front(STD.zy(5.4)); p = STD.pz(5.6); x0, x1 = STD.pt(-3.3, 0, 5.6)[0], STD.pt(.35, 0, 5.6)[0]; y = STD.zy(5.6)
    for x in (x0 + 12, x1 - 12):
        rect(f, x - 11, y - 2.5 * p, 22, 2.5 * p, "8a5638")
    S.box(f, x0, y - 1.02 * p, x1 - x0, 1.02 * p, "d8584a", 6, 5)
    for i in range(12):
        if i % 2:
            rect(f, x0 + (x1 - x0) * i / 12, y - .98 * p, (x1 - x0) / 12, .94 * p, CREAM)
    S.box(f, x0 - 20, y - 1.10 * p, x1 - x0 + 40, .13 * p, "b9774c", 6, 4)
    n = 10
    for i in range(n):                                                 # awning
        a, b = x0 - 40 + (x1 - x0 + 80) * i / n, x0 - 40 + (x1 - x0 + 80) * (i + 1) / n; col = GOLD if i % 2 else CREAM
        poly(f, [(a + 30, y - 3.0 * p), (b + 30, y - 3.0 * p), (b, y - 2.42 * p), (a, y - 2.42 * p)], col, 3)
        f.new_path(); f.arc((a + b) / 2, y - 2.42 * p, (b - a) / 2, 0, math.pi); f.close_path(); f.set_source_rgb(*I.C(col)); f.fill_preserve(); f.set_source_rgb(*I.C("8a5a30")); f.set_line_width(3); f.stroke()
    xm = (x0 + x1) / 2; S.box(f, xm - 250, y - 3.62 * p, 500, .56 * p, "7a3438", 14, 4); label(f, "HOT SAUSAGES", xm, y - 3.34 * p, 62, "fff2d6")
    gy = y - 1.10 * p                                                   # on the counter: grill, buns, bottles
    S.box(f, x0 + 60, gy - 40, 330, 42, "4a4f60", 6, 4)
    for i in range(6):
        S.box(f, x0 + 78 + i * 50, gy - 66, 40, 26, "c8643a", 13, 3); line(f, ((x0 + 88 + i * 50, gy - 60), (x0 + 100 + i * 50, gy - 46)), "7a3420", 3)
    for i in range(4):
        oval(f, x0 + 450 + i * 62, gy - 22, 34, 22, "e8b46a", 3.5); oval(f, x0 + 444 + i * 62, gy - 32, 12, 5, "f8d8a0", 0, out=False)
    for i, col in enumerate(("d8343f", GOLD)):
        S.box(f, x1 - 90 + i * 44, gy - 84, 32, 84, col, 9, 3.5); poly(f, [(x1 - 82 + i * 44, gy - 84), (x1 - 66 + i * 44, gy - 84), (x1 - 74 + i * 44, gy - 110)], col, 3)
    for x in (.95, 3.4):
        K.bin_(L.ctx["mid"], x + 2.6, 6.0, "5a8a7a")

    def lamp():
        for i in range(5):
            u = x0 + 60 + i * (x1 - x0 - 120) / 4; line(f, ((u, y - 2.30 * p), (u, y - 2.12 * p)), "3a3440", 3); oval(f, u, y - 2.08 * p, 15, 18, "fff0c0", 2); glow(f, u, y - 2.06 * p, 190, "ffcf80", .55 if tod == "night" else .3)
        c.save(); c.translate(xm + 420, STD.zy(4.6)); c.scale(1, .2); halo(c, 0, 0, 900, 900, "ffd08a", .30 if tod == "night" else .12); c.restore()
    lit(L, lamp)


Z.SEAS["nl_fest_stand"] = lambda: CR.Sea(STD, (8.6, 56.), seed=21, gap=.20, focus=(6., -20.))


@live("nl_fest_stand", "sky")
def stand_sky(c, t, o):
    fleet(c, t, [(150, 170, 14, 2), (560, 90, 9, 5), (1420, 210, 17, 0), (1770, 90, 9, 3), (2130, 190, 13, 1), (1060, 150, 8, 7), (2330, 60, 8, 4), (900, 260, 6, 6)], o["tod"], seed=8)
    if o["tod"] == "dusk":                                              # the coral one flies still whole, with Rosie in it
        balloon(c, 1905 + 14 * math.sin(.3 * t), 330 + 8 * math.sin(.5 * t), 13, tod="dusk", rosie=True, burn=.3)


@live("nl_fest_stand", round(STD.zy(5.3)))
def smoke(c, t, o):
    x, y = STD.pt(-2.75, 1.45, 5.6)
    for i in range(7):
        u = (t * .22 + i / 7) % 1.; a = math.sin(math.pi * u) * .30
        oval(c, x + 30 * i % 110 + 26 * math.sin(3 * u + i), y - u * 260, 26 + 46 * u, 22 + 36 * u, gc("f4efe6", o["tod"]), 0, a, out=False)
