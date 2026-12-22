"""No Look: festival+aerial (the hill from above), festival+low (low camera in front of the first rows), festival+field (launch meadow with Rosie's basket and the peg)."""
from nl_fest_parts import *
from nl_fest_parts import CR, Z

# =================================================================== aerial: the hill from above
AER = HillCam(-330, 27., 1000)


@view("nl_fest_aerial", AER, dict(center=(0, 26), stage=(0, 17)), floor=[R.box_floor(30, 17, 70)], framings=dict(high=(1200, 560, 1700), row=(1200, 900, 1000)),
      info="the hill from above, closed eyes, string lights; people fly over it (paint them as movers with a feet line of 1400)")
def aerial(L, c, tod):
    """From above."""
    rect(c, -20, -20, W + 40, H + 40, "5f9a4c")
    grad(c, -20, -20, W + 40, H + 40, "548f49", "6faa55")
    rng = random.Random(4)
    for _ in range(500):
        x, y = rng.uniform(0, W), rng.uniform(0, H); r = 10 + 26 * y / H; oval(c, x, y, r * 1.6, r * .5, rng.choice(("679f4f", "7cb55e", "4e8645")), 0, .35, out=False)
    for x in (-9.5, 9.5):                                              # paths between the blocks
        poly(c, [AER.pt(x - .8, 0, 100), AER.pt(x + .8, 0, 100), AER.pt(x + .8, 0, 15), AER.pt(x - .8, 0, 15)], "c9ac7c", 0, out=False)
    ln = [(-27, 24), (-18, 30), (-9.5, 24), (0, 30), (9.5, 24), (18, 30), (27, 24)]
    far = [(-46, 52), (-30, 60), (-15, 50), (0, 60), (15, 50), (30, 60), (46, 52)]
    ground_strings(L, "far_strings", 50, far, tod, hm=5.5, sag=1.2, per=12)
    ground_strings(L, "strings", 24, ln, tod, hm=5.5, sag=1.2, per=12, seed=2)


Z.SEAS["nl_fest_aerial"] = lambda: CR.Sea(AER, (15.5, 78.), seed=14, gap=.34, step=.95, lane=[(-10.4, -8.6), (8.6, 10.4)], focus=(0., 200.), dark=.30)


# =================================================================== low: on the grass before the first row
LOW = HillCam(1010, .85, 1150, g=lambda z: 0. if z < 8 else .13 * (min(z, 60) - 8))


@view("nl_fest_low", LOW, dict(dad=(-.95, 4.3), umbrella=(-.55, 5.4), omar=(.75, 4.9), hero=(1.2, 3.7), max=(0, 3.6)), floor=[R.box_floor(4, 3.2, 6)],
      framings=dict(baby=(980, 560, 900), dad=(980, 720, 1300), up=(1200, 520, 2000)), info="low camera before the first rows: baby on Dad's shoulders, umbrella behind, sky")
def low(L, c, tod):
    """Low camera, faces against the sky."""
    sky(L, tod, 1010, seed=41, sun=(1700, 800, 70), clouds=[(420, 640, 700, 200), (1900, 560, 620, 180), (1200, 860, 560, 130)])
    treeline(c, 60, -70, 70, seed=6, hm=6, step=3.8)
    meadow(c, 1.0, 60, "7fb05a", "5f9f4b", seed=3, n=500)
    ground_strings(L, "far_strings", 16, [(-15, 16), (-5, 15), (5, 15), (15, 16)], tod, hm=7.2, sag=1.2, per=12)
    ground_strings(L, "strings", 7.4, [(-7.6, 7.4), (-2.6, 7.4), (3.4, 7.4), (8.2, 7.4)], tod, hm=4.7, sag=.55, per=10, seed=1)


Z.SEAS["nl_fest_low"] = lambda: CR.Sea(LOW, (5.7, 44.), seed=33, gap=.16, dz=.95, step=.56, focus=(5., -20.))


@live("nl_fest_low", "sky")
def low_sky(c, t, o):
    fleet(c, t, [(220, 330, 21, 1), (700, 190, 13, 0), (1090, 300, 10, 4), (1480, 210, 17, 2), (1930, 420, 24, 3), (2270, 200, 12, 5), (60, 640, 12, 6), (1330, 560, 9, 8), (1700, 620, 8, 7)], o["tod"], seed=9)


# =================================================================== field: launch meadow
FLD = HillCam(560, 2.1, 1120, g=lambda z: 0. if z < 14 else .10 * (min(z, 70) - 14))
PEG = (2.05, 4.75)                                    # the wooden peg (m)
CORAL_AT = (-1.35, 6.2)                                 # Rosie's basket on the grass


@view("nl_fest_field", FLD, dict(rosie=(.35, 5.6), hero=(.35, 5.6), pilot=(1.35, 4.9), mom=(3.3, 5.6), left=(-3.6, 5.0)), floor=[R.box_floor(5, 3.2, 5.9)], blocks=[("basket", -2.6, -.1, 5.6, 6.9)],
      framings=dict(basket=(1000, 720, 1500), peg=(FLD.pt(*PEG[:1], 0, PEG[1])[0], 960, 480), pilot=(1500, 740, 1100), sky=(1200, 460, 1900)),
      info="launch meadow: Rosie's coral balloon at its rope and peg, other balloons, church tower far away")
def field(L, c, tod):
    """The launch meadow."""
    hz = FLD.pt(0, 0, 70)[1]
    sky(L, tod, hz + 40, seed=51, moon=(330, 180, 56), clouds=[(560, 330, 620, 150), (1900, 300, 560, 150)])
    treeline(c, 69, -90, 90, seed=12, hm=5, step=3.8)
    meadow(c, 1.0, 69, "80b25b", "5f9f4b", seed=15, n=950)
    ground_strings(L, "strings", 17, [(-20, 17), (-10, 18), (0, 17), (10, 18), (20, 17)], tod, hm=5.0, sag=1.1, per=11)
    K.fshadow(L.ctx["mid"], PEG[0] + .06, PEG[1], .5)


def _peg(c, x, y, p, q):
    """thick wooden peg driven into the grass, three turns of rope"""
    poly(c, [(x - .085 * p, y - .46 * p), (x + .065 * p, y - .475 * p), (x + .080 * p, y + .01 * p), (x - .080 * p, y + .01 * p)], q("a9743f"), 4)
    for i in (-1, 0, 1):
        line(c, ((x + i * .035 * p, y - .42 * p), (x + i * .038 * p, y - .06 * p)), q("7c5028"), 2.5)
    oval(c, x - .01 * p, y - .467 * p, .076 * p, .026 * p, q("d2a266"), 3)
    for i in range(3):
        a, b = (x - .090 * p, y - (.20 + .050 * i) * p), (x + .090 * p, y - (.215 + .050 * i) * p); line(c, (a, b), q("7a5230"), .060 * p); line(c, (a, b), q("e0ae6a"), .040 * p)
    rng = random.Random(3)
    for i in range(22):                                                # grass round the foot
        u = x + rng.uniform(-.17, .17) * p; poly(c, [(u - .012 * p, y + .035 * p), (u + rng.uniform(-.03, .03) * p, y - rng.uniform(.04, .11) * p), (u + .012 * p, y + .035 * p)], q(rng.choice(("4f8f48", "5f9f4b", "3f7a40"))), 0, out=False)


Z.SEAS["nl_fest_field"] = lambda: CR.Sea(FLD, (14.5, 64.), seed=44, gap=.20, focus=(0., -5.))


@live("nl_fest_field", "sky")
def field_sky(c, t, o):
    fleet(c, t, [(150, 420, 11, 3), (640, 160, 9, 1), (1330, 130, 10, 4), (1720, 330, 9, 5), (2280, 220, 13, 2), (2050, 110, 7, 0), (980, 90, 6, 7)], o["tod"], seed=4)


@live("nl_fest_field", "under")
def standing(c, t, o):
    """other balloons still on the grass, far away; church tower"""
    church(c, 2120, FLD.pt(0, 0, 60)[1] + 10, 10.5, o["tod"], hm=40, clock=o.get("clock", (21, 8) if o["tod"] == "night" else (20, 10)))
    for x, z, d in ((-13, 27, 0), (9.5, 30, 6), (17, 26, 8)):
        u, v = FLD.pt(x, 0, z); balloon(c, u, v, FLD.pz(z) * .9, d, o["tod"], burn=.25 + .25 * max(0, math.sin(.9 * t + x)), t=t, lean=.012 * math.sin(.7 * t + x))


@live("nl_fest_field", round(FLD.zy(6.2)))
def coral(c, t, o):
    """up = metres the coral balloon has risen (0 = on the grass, None = gone); burn 0..1; threads 3..0 of its rope at the peg (0 or up > 0 = snapped)"""
    up = o.get("up", 0.)
    x, y = FLD.pt(PEG[0], 0, PEG[1]); p = FLD.pz(PEG[1]); th = 0 if up is None or up > .02 else o.get("threads", 3); tod = o["tod"]
    knot = (x + .06 * p, y - .30 * p)
    q = lambda col: gc(col, tod, .6)
    _peg(c, x, y, p, q)
    if up is not None:
        bx, by = FLD.pt(CORAL_AT[0], up, CORAL_AT[1]); m = FLD.pz(CORAL_AT[1])
        bx += .10 * m * math.sin(.8 * t) * min(1, up); a = .012 * math.sin(.7 * t) + .03 * min(1, up)
        if up < .05:
            K_ = .9 * m; oval(c, bx, by, K_, .12 * m, "10202a", 0, .28, out=False)
        balloon(c, bx, by, m, tod=tod, rosie=True, burn=o.get("burn", .45), t=t, lean=a)
        e = (bx + .8 * m, by - .75 * m)
        if th > 0:                                                    # taut rope with its worn piece in the middle
            _taut(c, e, knot, .045 * p, th, t, q)
        else:                                                         # the loose end whips under the basket
            pts = [(e[0] + .5 * m * u + .22 * m * u * math.sin(7 * t - 5 * u), e[1] + 1.9 * m * u) for u in (i / 10 for i in range(11))]
            line(c, pts, q("7a5230"), .045 * p * 1.5); line(c, pts, q("e0ae6a"), .045 * p)
    if th == 0:
        pts = [(knot[0] + .34 * p * u, y - .28 * p + .30 * p * u ** .7 + .02 * p * math.sin(9 * u)) for u in (i / 8 for i in range(9))]
        line(c, pts, q("7a5230"), .045 * p * 1.5); line(c, pts, q("e0ae6a"), .045 * p)
        for i in range(5):
            line(c, (pts[-1], (pts[-1][0] + .07 * p, pts[-1][1] + (i - 2) * .03 * p)), q("e0ae6a"), .009 * p)


def _taut(c, a, b, w, th, t, q):
    dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy); ux, uy = dx / ln, dy / ln
    P = lambda d, s=0.: (a[0] + ux * d - uy * s, a[1] + uy * d + ux * s)
    g0, g1 = ln - 9.5 * w, ln - 4.0 * w                               # the worn piece sits just above the peg
    for u, v in ((0, g0), (g1, ln)):
        line(c, (P(u), P(v)), q("7a5230"), w * 1.5); line(c, (P(u), P(v)), q("e0ae6a"), w)
        for i in range(int((v - u) / (1.2 * w))):
            line(c, (P(u + i * 1.2 * w, -.4 * w), P(u + (i + .5) * 1.2 * w, .4 * w)), q("a87844"), w * .2)
    for i in range(3):
        s = (i - 1) * w * .4
        if i < th:
            line(c, (P(g0, s), P((g0 + g1) / 2, s * 1.5 + 1.5 * math.sin(19 * t + i)), P(g1, s)), q("f0c888"), w * .32)
    for i in range(5):
        if i >= th:
            for g, d in ((g0, 1), (g1, -1)):
                line(c, (P(g, (i - 2) * w * .25), P(g + d * (1.3 + .3 * (i % 3)) * w, (i - 2) * w * .9)), q("d9a560"), w * .16)
