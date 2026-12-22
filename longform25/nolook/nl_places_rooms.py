"""school_roof (+below = the front from the playground), corridor (library hallway), cafeteria (library), hatch (dinner hatch, close), rosie_room, ben_room (+pillow = insert)."""
from nl_places_core import *
import nl_places_roofs as RF
from nl_places_home import pine

ALIAS["corridor"], ALIAS["cafeteria"] = "hallway", "cafeteria"

# ================================================================== school roof
QS = Cam(560, 1.7, 1250)
ZE = 8.6                                                           # the edge
QW = Cam(980, 1.6, 1100)
ZF, ROOF_H = 11., 5.6                                              # +below: front wall, roof height (m)


@place("school_roof", QS, dict(hero=(-.6, 4.4), other=(1.1, 4.5), edge=(-.9, 7.7), edge_r=(2.2, 7.7), land=(.6, 5.2), left=(-2.9, 4.8), right=(3.1, 4.8), vent=(3.0, 6.4)), [box_floor(5.4, 3.3, 7.95)],
       blocks=[("vent", 3.5, 5.0, 6.0, 7.0), ("skylight", -4.7, -3.0, 5.9, 6.9)], seats=dict(edge_sit=(-1.7, 8.3, 1, .34), edge_sit_r=(.9, 8.3, -1, .34)), bare=("below",),
       views=dict(edge=(1000, 700, 860), full=(1150, 760, 1500), over=(1200, 640, 1200)),
       note="Flat school roof, no stairs. Seats edge_sit / edge_sit_r = on the kerb at the edge. extra ladder=True: ladder top at the kerb (when he is fetched). Town, church and hills behind the edge. "
            "+below = school front from the playground: NP.at edge (standing on the roof), sit_edge (seat), ground marks; extra ladder=3.2 (metres, much too short), 0 = none.")
def school_roof(L, c, tod):
    """Flat roof of the school: vent box, skylight, pipes, kerb at the edge, the town behind."""
    P = QS.pt
    m = L.ctx["mid"]
    rect(m, -5, P(0, .34, ZE)[1], W + 10, H, "b9b3a6")
    for z in (8.0, 7.0, 6.1, 5.3, 4.6, 4.0, 3.5, 3.05, 2.7):
        line(m, ((0, P(0, 0, z)[1]), (W, P(0, 0, z)[1])), "a19a8c", 2.6)
    for x in range(-9, 10):
        line(m, (P(x * 1.6, 0, ZE), P(x * 1.6, 0, 2.6)), "a19a8c", 2.6)
    rng = random.Random(4)
    for _ in range(26):
        x, y = P(rng.uniform(-5, 5), 0, rng.uniform(3, 7.6)); r = rng.uniform(18, 60)
        oval(m, x, y, r, r * .16, "aaa396", 0, .7, out=False)
    y0, y1, y2 = P(0, .34, ZE)[1], P(0, .34, 8.15)[1], P(0, 0, 8.15)[1]
    rect(m, -5, y0, W + 10, y1 - y0, "e9dcc2"); rect(m, -5, y1, W + 10, y2 - y1, "c96f55")
    for v in (y0, y1, y2):
        line(m, ((0, v), (W, v)), "7a4a3c", 3)
    for k in range(-8, 9):
        line(m, (P(k * 1.1, .34, ZE), P(k * 1.1, .34, 8.15)), "b9a888", 2.4)
    K.box3(m, 3.5, 5.0, 6.0, 7.0, 0, 1.15, "9fb4b8", top="c9d8d8")   # vent box
    for k in range(6):
        K.quad(m, 3.65, 4.85, .2 + k * .14, .27 + k * .14, 5.99, "5f7880", 1.6)
    K.box3(m, 4.0, 4.5, 6.3, 6.7, 1.15, 1.6, "8aa2a8", top="b7c9ca")
    K.box3(m, -4.7, -3.0, 5.9, 6.9, 0, .4, "e9e2d0", top="a6d8ec")   # skylight
    line(m, (P(-3.85, .4, 5.9), P(-3.85, .4, 6.9)), CREAM, 9)
    for x, h in ((-2.4, .9), (-2.05, .65)):                        # pipes
        a, b = P(x, 0, 7.3), P(x, h, 7.3)
        rect(m, a[0] - 11, b[1], 22, a[1] - b[1], "8a9aa0"); line(m, ((a[0] - 11, b[1]), (a[0] - 11, a[1])), INK, 2.4); line(m, ((a[0] + 11, b[1]), (a[0] + 11, a[1])), INK, 2.4)
        poly(m, [(b[0] - 24, b[1]), (b[0] + 24, b[1]), (b[0], b[1] - 20)], "6f8088", 2.4)
    x, y = P(-.2, 0, 3.6)                                          # a lost ball: nobody comes up here
    S.shadow(m, x - 560, y + 2, 34, .25); oval(m, x - 560, y - 26, 28, 28, "e0604a", 3); line(m, ((x - 586, y - 30), (x - 534, y - 22)), CREAM, 6)


@live("school_roof", "under")
def roof_town(c, t, o):
    tod = o["tod"]
    sky(c, tod, 640)
    if tod in ("sunrise", "dusk", "night"):
        moon(c, *((760, 520, 58) if tod == "sunrise" else (1720, 500, 60) if tod == "dusk" else (1700, 210, 60)), tod)
    for k, (x, b, w, h) in enumerate(((300, 330, 620, 170), (1330, 220, 470, 120), (2080, 400, 640, 190))):
        cumulus(c, (x + t * (5 + k)) % (W + 700) - 300, b, w, h, tod, k, .95)
    for fn, dx, dy in ((RF._far, -500, -150), (RF._mid, -200, -262)):
        s = cached(fn, tod)
        s.draw(c, dx, dy)
        if tod != "day":
            _lights(c, s, tod, dx, dy)
    for k in range(5):                                             # morning birds
        x, y = (300 + k * 74 + t * 60) % 2700 - 100, 300 + 30 * sin(k * 2.1) + 8 * sin(t + k)
        f = 9 * sin(t * 9 + k)
        with graded(tod):
            line(c, ((x - 17, y - f), (x, y), (x + 17, y - f)), "4a5a68", 4)


def _lights(c, s, tod, dx, dy):
    for k in (-1, 0, 1):
        if -s.w < dx + k * s.w < W:
            windows(c, s.wins, tod, .30, 0., 3, dx + k * s.w, dy)


def ladder(c, x, y, h, s, lean=.0, col="e8b04a"):
    """x, y = foot, h metres, s px a metre, lean = metres sideways at the top"""
    a = .22 * s
    for d in (-1, 1):
        line(c, ((x + d * a, y), (x + d * a + lean * s, y - h * s)), INK, .085 * s); line(c, ((x + d * a, y), (x + d * a + lean * s, y - h * s)), col, .055 * s)
    n = int(h / .32)
    for k in range(1, n):
        u = k / n
        line(c, ((x - a + lean * s * u, y - h * s * u), (x + a + lean * s * u, y - h * s * u)), S.dk(col, .12), .045 * s)


@live("school_roof", QS.zy(8.14))
def roof_ladder(c, t, o):
    if o.get("ladder"):
        x, y = QS.pt(1.9, .1, 8.7)
        ladder(c, x, y, 1.15, QS.pz(8.7))


def _front(tod):
    def fn(c):
        P = QW.pt
        with graded(tod):
            g0 = P(0, 0, ZF)[1]
            top = P(0, ROOF_H, ZF)[1]
            for k in range(9):
                tree(c, 40 + k * 300, g0 + 6, 5.2, 74, k)
            x0, x1 = P(-7.6, 0, ZF)[0], P(7.6, 0, ZF)[0]
            box(c, x0, top, x1 - x0, g0 - top, "d98a68", 2, 4)
            rng = random.Random(2)
            for _ in range(190):
                x, y = rng.uniform(x0 + 8, x1 - 40), rng.uniform(top + 30, g0 - 12)
                rect(c, x, y, 26, 9, rng.choice(("cc7a59", "e39c7b")))
            for f in range(2):
                for k in range(9):
                    if f == 0 and 3 <= k <= 5:
                        continue
                    xm = -6.6 + k * 1.65
                    a, b = P(xm - .52, 2.35 + 2.55 * f, ZF), P(xm + .52, .95 + 2.55 * f, ZF)
                    box(c, a[0] - 8, a[1] - 8, b[0] - a[0] + 16, b[1] - a[1] + 16, CREAM, 3, 3)
                    box(c, a[0], a[1], b[0] - a[0], b[1] - a[1], "9fd4e4", 1, 2)
                    poly(c, [(a[0] + 10, b[1]), (a[0] + 50, a[1]), (a[0] + 74, a[1]), (a[0] + 34, b[1])], WHITE, 0, .35, out=False)
                    line(c, (((a[0] + b[0]) / 2, a[1]), ((a[0] + b[0]) / 2, b[1])), CREAM, 7); line(c, ((a[0], (a[1] + b[1]) / 2), (b[0], (a[1] + b[1]) / 2)), CREAM, 6)
            box(c, x0 - 16, top - 12, x1 - x0 + 32, 30, "e9dcc2", 3, 3.4)
            box(c, x0, P(0, 2.95, ZF)[1], x1 - x0, 14, "e9dcc2", 1, 2.4)
            a, b = P(-1.35, 2.35, ZF), P(1.35, 0, ZF)
            box(c, a[0] - 20, a[1] - 20, b[0] - a[0] + 40, b[1] - a[1] + 20, CREAM, 3, 3.4)
            for d in (0, 1):
                w2 = (b[0] - a[0]) / 2
                box(c, a[0] + d * w2, a[1], w2, b[1] - a[1], "2f8088", 2, 3); box(c, a[0] + d * w2 + 28, a[1] + 26, w2 - 56, 90, "bfe4ea", 3, 2.4)
                oval(c, a[0] + w2 + (d * 2 - 1) * 14, (a[1] + b[1]) / 2 + 26, 7, 7, GOLD, 2)
            x, y = P(0, 2.72, ZF)
            box(c, x - 190, y - 26, 380, 46, NAVY, 6, 3); S.label(c, "TOWN SCHOOL", x, y + 9, 34, "ffe6b0")
            rect(c, -5, g0, W + 10, H, "cfc3ad")
            for z in (9.8, 8.6, 7.6, 6.6, 5.6, 4.7, 4.0):
                line(c, ((0, P(0, 0, z)[1]), (W, P(0, 0, z)[1])), "b8ab93", 2.4)
            for k in range(3):                                     # hopscotch
                poly(c, [P(3.6 + k * .7, 0, 7.4), P(4.3 + k * .7, 0, 7.4), P(4.3 + k * .7, 0, 6.8), P(3.6 + k * .7, 0, 6.8)], "f4ecd8", 2.4, .6)
    return surf(W, H, fn)


R.CAMS["nl_school_roof+below"] = QW
_xy = (QW.pt(0, 0, 8.2)[1], QW.pz(8.2))
HIGH["nl_school_roof+below"] = dict(edge=(1420, QW.pt(0, ROOF_H, ZF)[1] - 10, QW.pz(ZF)), sit_edge=(1000, QW.pt(0, ROOF_H, ZF)[1] - 10, QW.pz(ZF), 1), omar=(1330, *_xy),
                                    crowd1=(820, *_xy), crowd2=(960, *_xy), crowd3=(1090, *_xy), crowd4=(1640, *_xy), crowd5=(1780, *_xy), crowd6=(700, *_xy), front=(1200, QW.pt(0, 0, 6.2)[1], QW.pz(6.2)))
R.FRAMES["nl_school_roof+below"] = dict(low=(1300, 760, 1650), edge=(1300, 420, 900), crowd=(1250, 1080, 1000))


@live("school_roof", 5, "below")
def front_plate(c, t, o):
    sky(c, o["tod"], 900)
    for k, (x, b, w, h) in enumerate(((420, 250, 560, 160), (1700, 200, 620, 180))):
        cumulus(c, x + t * (6 + k * 3), b, w, h, o["tod"], k + 2, .95)
    c.set_source_surface(cached(_front, o["tod"]), 0, 0); c.paint()


@live("school_roof", QW.zy(8.3), "below")
def front_ladder(c, t, o):
    h = o.get("ladder", 3.2)
    if h:
        ladder(c, 1420, QW.pt(0, 0, 8.4)[1], h, QW.pz(8.4), .18)


# ================================================================== corridor, cafeteria: small live details on the library sets
@live("lib:hallway", "over")
def corridor_clock(c, t, o):
    """extra clock=(h, m) (floats allowed: it can run): clock hanging from the ceiling"""
    if o.get("clock"):
        line(c, ((985, 190), (985, 262)), "6f7a80", 9)
        clock_face(c, 985, 322, 62, *o["clock"])


@live("lib:cafeteria", 850)
def canteen_steam(c, t, o):
    for k in range(5):
        u = (t * .45 + k * .37) % 1
        oval(c, 880 + k * 130 + 14 * sin(t * 1.4 + k), 700 - 95 * u, 18 + 26 * u, 15 + 20 * u, WHITE, 0, .34 * sin(pi * u), out=False)


# ================================================================== hatch
QT = Cam(560, 1.5, 1250)


@place("hatch", QT, dict(hero=(-1.7, 3.75), next=(1.7, 3.75), lady=(.1, 5.0), lady_l=(-.8, 5.0), queue=(-2.7, 3.75)), [box_floor(3.4, 3.3, 3.95), [(-1.5, 5.3), (1.5, 5.3), (1.5, 4.7), (-1.5, 4.7)]],
       views=dict(lady=(1210, 500, 1000), pudding=(1420, 740, 560), two=(1000, 620, 1450)), room=True,
       note="Dinner hatch of the cafeteria, close (use it for the MED shots of the dinner lady; the library cafeteria is the wide). Mark lady = behind the counter (she is covered up to the waist). extra gravy=True (default) steam, splat=second when gravy hits the tiles.")
def hatch(L, c, tod):
    """Dinner hatch: tiled wall, counter with pots and puddings, kitchen behind."""
    P = QT.pt
    m = L.ctx["mid"]
    rect(m, -5, -5, W + 10, H + 10, "dfeee6")                      # kitchen
    for k in range(14):
        for r in range(6):
            x, y = P(-3.1 + k * .48, 2.7 - r * .3, 6.6)
            box(m, x, y, 88, 54, "e9f4ee" if (k + r) % 2 else "d3e8de", 2, 1.6)
    K.box3(m, -2.2, 2.2, 6.1, 6.6, 0, .95, "a9b7bc", top="d3dde0")
    for x, h, col in ((-1.35, .5, "c8604a"), (-.75, .36, "8c98a4"), (1.05, .55, "3f8a86")):
        a, b = P(x, .95, 6.3), P(x, .95 + h, 6.3)
        box(m, a[0] - 46, b[1], 92, a[1] - b[1], col, 8, 3); box(m, a[0] - 52, b[1] - 9, 104, 13, S.lt(col, .15), 5, 2.4); oval(m, a[0], b[1] - 14, 8, 7, INK, 0)
    for k in range(5):
        x, y = P(-1.1 + k * .5, 2.32, 6.5)
        line(m, ((x, y), (x, y + 62)), "8c98a4", 6); oval(m, x, y + 72, 15, 12, "a9b7bc", 2.2)
    line(m, (P(-1.5, 2.33, 6.5), P(1.6, 2.33, 6.5)), "6f7a80", 8)
    f = L.front(QT.zy(4.4))
    z = 4.4
    xl, xr = P(-1.75, 0, z)[0], P(1.75, 0, z)[0]
    yt, yc = P(0, 2.25, z)[1], P(0, .92, z)[1]
    y0 = P(0, 0, z)[1]
    for x, y, w, h in ((-5, -5, W + 10, yt + 5), (-5, yt - 2, xl + 5, y0 - yt + 4), (xr, yt - 2, W - xr + 5, y0 - yt + 4)):
        rect(f, x, y, w, h, "fbeacb")
    for x, w in ((-5, xl + 5), (xr, W - xr + 5)):
        rect(f, x, P(0, 1.1, z)[1], w, y0 - P(0, 1.1, z)[1], "a9d3c6"); rect(f, x, P(0, 1.14, z)[1], w, 12, "5a9a8c")
    f.new_path(); f.rectangle(xl, yt, xr - xl, yc - yt); f.set_source_rgb(*I.C("b97a4c")); f.set_line_width(26); f.stroke()
    n = 12
    for k in range(n):                                             # striped awning
        a, w = xl - 40 + k * (xr - xl + 80) / n, (xr - xl + 80) / n
        poly(f, [(a, yt - 74), (a + w, yt - 74), (a + w, yt + 20), (a + w / 2, yt + 40), (a, yt + 20)], "ef6f5a" if k % 2 else "fff6e2", 2.6)
    box(f, 960, yt - 168, 480, 74, "3b7a68", 6, 4); S.label(f, "TODAY: PUDDING", 1200, yt - 116, 46, "f4f7ea")
    for x, col in ((250, "f7c95e"), (2150, "8fc7a8")):
        box(f, x - 95, 300, 190, 240, "fffaf0", 5, 3.4); oval(f, x, 398, 56, 50, col, 3); line(f, ((x - 60, 490), (x + 60, 490)), "b9ab90", 10)
    K.box3(f, -1.95, 1.95, 4.05, 4.4, 0, .86, "7fb8c8")
    K.box3(f, -2.05, 2.05, 3.98, 4.45, .86, .93, "d3dde0", top="eef3f2")
    for k in range(6):
        K.quad(f, -1.8 + k * .62, -1.3 + k * .62, .12, .72, 4.04, "6fa8b9", 2.4)
    rect(f, -5, y0, W + 10, H, "e2d6bf")
    K.box3(f, -1.95, 1.95, 4.05, 4.4, 0, .1, "4a7f90")
    for q in (3.9, 3.5, 3.15, 2.85):
        line(f, ((0, P(0, 0, q)[1]), (W, P(0, 0, q)[1])), "c9bb9f", 2.4)
    for x in (-1.55, -1.02):                                       # gravy pots
        a, b = P(x, .93, 4.2)
        box(f, a - 62, b - 84, 124, 84, "a9b7bc", 10, 3.2); oval(f, a, b - 84, 62, 15, "7a4526", 3)
    for k in range(4):                                             # puddings
        a, b = P(.35 + k * .4, .93, 4.2)
        oval(f, a, b - 4, 52, 13, WHITE, 2.8)
        poly(f, [(a - 36, b - 8), (a - 27, b - 58), (a + 27, b - 58), (a + 36, b - 8)], "f0c25e", 3); poly(f, [(a - 29, b - 46), (a - 27, b - 60), (a + 27, b - 60), (a + 29, b - 46), (a + 12, b - 38), (a - 4, b - 46), (a - 16, b - 36)], "9a5426", 2.4)


@live("hatch", QT.zy(4.3))
def hatch_steam(c, t, o):
    if o.get("gravy", True):
        for i, x in enumerate((-1.55, -1.02)):
            for k in range(3):
                u = (t * .5 + k / 3 + i * .2) % 1
                a, b = QT.pt(x, 1.25, 4.2)
                oval(c, a + 16 * sin(t * 1.6 + k * 2), b - 130 * u, 20 + 26 * u, 16 + 22 * u, WHITE, 0, .4 * sin(pi * u), out=False)
    s = o.get("splat")
    if s is not None and t >= s:
        u = min(1, (t - s) / .12)
        x, y = 1960, 560
        oval(c, x, y, 62 * u, 48 * u, "8a4f2c", 3)
        for k in range(7):
            a = k * .9
            oval(c, x + cos(a) * 92 * u, y + sin(a) * 74 * u, 14, 12, "8a4f2c", 2)
        rect(c, x - 9, y + 20, 18, min(120, 40 * (t - s)) + 24, "8a4f2c")


# ================================================================== bedrooms
QN = Cam(600, 1.65, 1200)
ZN = 5.9
WIN = (-.45, 1.15, .95, 2.45)


def _bedroom(L, c, tod, f, wall, dado, wood, sheet, quilt, rug, art):
    """f = 1: bed left, door right; f = -1: mirrored"""
    P = QN.pt
    X = lambda a, b: sorted((f * a, f * b))
    R.hall_room(L, ZN, 6.6, 2.75, wall, floor=(wood, S.dk(wood, .1)), kind="wood", beams=False, dado=(.8, dado), lights=None, ceil_col="fbf3e2")
    m = L.ctx["mid"]
    a, b = X(2.05, 2.95)                                           # open door: warm light of the landing
    K.quad(m, a - .1, b + .1, 0, 2.15, ZN - .02, CREAM, 3); K.quad(m, a, b, 0, 2.05, ZN - .03, "ffe2a6", 2.4)
    K.quad(m, a, b, 0, .8, ZN - .035, "e8bd84", 0)
    e = f * 3.05
    poly(m, [P(e, 0, ZN), P(e, 2.05, ZN), P(e + f * .12, 2.05, ZN - .85), P(e + f * .12, 0, ZN - .85)], "3f8a86", 3)
    q = P(e + f * .1, .98, ZN - .74); oval(m, *q, 9, 9, GOLD, 2)
    a, b = X(-2.95, -2.82)                                         # bed
    K.box3(m, *X(-2.8, -.95), 4.55, 5.65, 0, .28, "3a3038")          # dark gap under it
    K.box3(m, *X(-2.8, -.95), 4.5, 5.7, .28, .44, wood); K.box3(m, *X(-2.8, -.97), 4.5, 5.7, .44, .56, sheet, top=sheet)
    K.box3(m, *X(-2.2, -.95), 4.47, 5.72, .30, .60, quilt, top=S.lt(quilt, .1))
    for k in range(5):
        for r in range(2):
            x, y = P(f * (-2.05 + k * .24), .51 - r * .13, 4.46); oval(m, x + 12 * (r % 2), y, 8, 8, "fff1c4", 1.2)
    x, y = P(f * -2.5, .64, 5.1); box(m, x - 66, y - 44, 132, 84, WHITE, 28, 3)
    K.box3(m, a, b, 4.45, 5.75, 0, 1.1, S.dk(wood, .16)); K.box3(m, *X(-.95, -.86), 4.45, 5.75, 0, .7, S.dk(wood, .16))
    K.box3(m, *X(-.78, -.30), 5.35, 5.8, 0, .56, wood)               # bedside table, lamp
    for k, (h, cols) in enumerate(((1.75, ("c8604a", "f7c95e", "3f8a86")), (1.3, ("7fb8c8", "ef8a6b", "b08ad0")))):       # shelves
        a, b = X(1.5, 1.97)
        K.quad(m, a, b, h - .05, h, ZN - .05, S.dk(wood, .1), 2.4)
        for j in range(5):
            x, y = P(a + .03 + j * .085, h, ZN - .05); hh = 40 + (j * 7 + k * 5) % 16; box(m, x, y - hh, 15, hh, cols[(j + k) % 3], 2, 2)
    K.rug(m, f * .5, 4.35, 2.5, .95, rug, S.lt(rug, .3), True)
    for k, (col, w2) in enumerate(art):
        x, y = P(f * (-2.35 + k * .75), 1.95, ZN - .02)
        box(m, x - 54, y - 68, 108, 136, CREAM, 3, 3); box(m, x - 44, y - 58, 88, 116, col, 2, 2)
        if w2 == "star":
            R.star(m, x, y, 32, "ffe08a", 2)
        elif w2 == "bird":
            line(m, ((x - 32, y - 10), (x - 12, y - 22), (x, y), (x + 12, y - 22), (x + 32, y - 10)), CREAM, 7)
        else:
            poly(m, [(x - 34, y + 38), (x, y - 36), (x + 34, y + 38)], "eaf4f0", 2)


def _window(c, t, o, f, curtain):
    P = QN.pt
    x0, x1 = sorted((f * WIN[0], f * WIN[1]))
    a, b = P(x0, WIN[3], ZN), P(x1, WIN[2], ZN)
    w, h = b[0] - a[0], b[1] - a[1]
    tod = o["tod"]
    box(c, a[0] - 17, a[1] - 17, w + 34, h + 34, CREAM, 4, 3.4)
    c.save(); c.rectangle(a[0], a[1], w, h); c.clip()
    with graded(tod):
        sky(c, tod, b[1] + 40)
        px = a[0] + w * (.60 if f > 0 else .42)
        if tod != "day":
            moon(c, px - 26 * f, a[1] + h * .40, 52 if tod == "night" else 44, tod)
        else:
            cumulus(c, a[0] + w * .35 + 4 * t, a[1] + h * .5, 170, 60, tod, 3)
        for k in range(7):
            oval(c, a[0] + k * w / 6, b[1] + 6, 44, 34 + 9 * (k % 3), ("5f9f58", "6aa66a", "549058")[k % 3], 2)
        pine(c, px, a[1] + h * .22 + 660, 11, 60, 2, .10 * sin(t * .9))
    c.restore()
    cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    line(c, ((cx, a[1]), (cx, b[1])), CREAM, 11); line(c, ((a[0], cy), (b[0], cy)), CREAM, 9)
    box(c, a[0] - 30, b[1] + 12, w + 60, 18, CREAM, 4, 3)
    line(c, ((a[0] - 70, a[1] - 34), (b[0] + 70, a[1] - 34)), "8a5236", 10)
    for d, x in ((-1, a[0]), (1, b[0])):
        s = 5 * sin(t * 1.1 + d)
        poly(c, [(x + d * 62, a[1] - 30), (x - d * 34, a[1] - 30), (x - d * 12 + s, b[1] - 50), (x - d * 22 + s, b[1] + 46), (x + d * 58, b[1] + 46)], curtain, 3)
        for k in range(3):
            line(c, ((x + d * (40 - 24 * k), a[1] - 24), (x + d * (40 - 20 * k) + s * .5, b[1] + 38)), S.dk(curtain, .14), 3)


def _box(c, o, f):
    """box under the bed, extra box 0..1 = pulled out"""
    u = o.get("box", 0.)
    z = 4.6 - .75 * u
    with QN.on():
        a, b = sorted((f * -1.95, f * -1.35))
        K.box3(c, a, b, z, z + .4, 0, .24, "c99a5e", top="e0b67c"); K.quad(c, a + .2, b - .2, .07, .17, z - .01, CREAM, 2)


def _tablelamp(c, f):
    """after the window: its curtain hangs behind the lamp"""
    P, m = QN.pt, c
    x, y = P(f * -.56, .56, 5.5)
    line(m, ((x, y), (x - 14, y - 44), (x + 16, y - 86)), "c8604a", 8); box(m, x - 26, y - 8, 52, 10, "c8604a", 4, 2)
    poly(m, [(x - 4, y - 106), (x + 40, y - 92), (x + 34, y - 58), (x - 30, y - 74)], "ffd98a", 2.6)


def _bedlamp(c, o, f):
    if o["tod"] != "day" and o.get("lamp", True):
        x, y = QN.pt(f * -.56, .9, 5.5)
        lamp(c, x, y + 20, 420, .42); lamp(c, *QN.pt(f * 2.5, 1.0, ZN), 330, .22)


_BV = lambda f: dict(bed=(1200 - f * 420, 720, 1150), window=(1200 + f * 60, 520, 820), door=(1200 + f * 520, 640, 950), two=(1200 + f * 220, 700, 1450))
_BM = lambda f: dict(hero=(f * .5, 4.3), other=(f * 1.45, 4.4), window=(f * .35, 5.1), door=(f * 2.45, 5.65), bedside=(f * -.6, 4.2), left=(-2.2 if f < 0 else -2.4, 3.9))
_BS = lambda f: dict(bed=(f * -1.45, 4.62, f, .58), bed_l=(f * -2.15, 4.62, f, .58))
_BN = "Seats bed, bed_l = edge of the bed, facing us. Mark door = in the open door (warm landing light). Window: moon and the moving pine top (night, dusk; day too). extra lamp=False, "


@place("rosie_room", QN, _BM(1), [box_floor(3.1, 3.2, 4.4), [(-.2, 5.7), (2.95, 5.7), (2.95, 4.4), (-.2, 4.4)]], blocks=[("bed", -2.95, -.86, 4.5, 5.75), ("table", -.78, -.3, 5.35, 5.8)],
       seats=_BS(1), tod="night", room=True, views=_BV(1), note=_BN + "box = 0..1 (the box under the bed, pulled out).")
def rosie_room(L, c, tod):
    """Rosie's bedroom: bed with the box under it, desk lamp, window with the pine top, open door."""
    _bedroom(L, c, tod, 1, "f6d5c4", "f2b8a6", "c98f5e", "fbf4e4", "e886a4", "f0b458", (("8fc7a8", "star"), ("7fb8c8", "bird")))


@place("ben_room", QN, _BM(-1), [box_floor(3.1, 3.2, 4.4), [(-2.95, 5.7), (.2, 5.7), (.2, 4.4), (-2.95, 4.4)]], blocks=[("bed", .86, 2.95, 4.5, 5.75), ("table", .3, .78, 5.35, 5.8)],
       seats=_BS(-1), tod="night", room=True, bare=("pillow",), views=_BV(-1),
       note=_BN + "+pillow = insert of his pillow: extra mask=True / False (gone), needles=True.")
def ben_room(L, c, tod):
    """Ben's bedroom (mirrored): blue quilt, bird pictures, window with the pine top, open door."""
    _bedroom(L, c, tod, -1, "cfe0dc", "9cc7c0", "b07c52", "fbf4e4", "4f8fc8", "e07a58", (("ef8a6b", "bird"), ("5f9fb8", "peak")))


for _n, _f, _cu in (("rosie_room", 1, "f7c95e"), ("ben_room", -1, "e07a58")):
    live(_n, 6)(lambda c, t, o, f=_f, cu=_cu: _window(c, t, o, f, cu))
    live(_n, QN.zy(4.5))(lambda c, t, o, f=_f: _box(c, o, f) if f > 0 else None)
    live(_n, 7)(lambda c, t, o, f=_f: _tablelamp(c, f))
    live(_n, "over")(lambda c, t, o, f=_f: _bedlamp(c, o, f))


@live("ben_room", 5, "pillow")
def pillow(c, t, o):
    rect(c, -5, -5, W + 10, H + 10, "4f8fc8")
    for k in range(12):
        for r in range(6):
            oval(c, 100 + k * 215 + 107 * (r % 2), 70 + r * 240, 34, 34, "fff1c4", 4)
    poly(c, [(-10, -10), (W + 10, -10), (W + 10, 960), (1700, 1010), (900, 985), (-10, 1020)], "dcc9ac", 5)
    c.new_path(); c.move_to(420, 250); c.curve_to(800, 170, 1600, 170, 1980, 250); c.curve_to(2060, 480, 2060, 700, 1990, 900); c.curve_to(1600, 850, 800, 850, 410, 900); c.curve_to(340, 700, 340, 480, 420, 250); c.close_path()
    S.fin(c, "ffffff", 6)
    for a in (((470, 300), (640, 390)), ((1930, 300), (1770, 400)), ((470, 840), (650, 760)), ((1930, 840), (1760, 750))):
        line(c, a, "d6dde2", 8)
    oval(c, 1200, 560, 520, 190, "eef2f4", 0, out=False)
    if o.get("mask", True):
        for q in (str(HERE.parent / "pipeline"), str(HERE)):        # nl_kit needs filmkit
            if q not in sys.path:
                sys.path.append(q)
        import nl_kit
        nl_kit.mask(c, 1200, 560, o.get("mask_size", 2500), needles=o.get("needles", False))
    if o["tod"] == "night":
        lamp(c, 2050, 200, 1100, .3)
