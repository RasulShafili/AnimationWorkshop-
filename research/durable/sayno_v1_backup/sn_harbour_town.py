"""Say No, harbour 1/4: the world, the cameras, the light and the baked backdrops (sky, clouds, town, bay).

World in metres: x along the harbour wall (right when you look at the town), d = distance from the wall out to sea, h = height over the TOP
OF THE ROCK. The rock lies at x=0, d=12. The wall top is h=2.4. Edit a view here and its backdrop bakes itself again."""
import math
import random
import sys
from pathlib import Path

import cairo

HERE = Path(__file__).resolve().parent
for _p in (HERE.parent / "ifn", HERE.parent / "lib_anime", HERE):
    if str(_p) not in sys.path:
        sys.path.append(str(_p))
import la_core as S
import la_nature as N
import la_props as P
import sets_engine as R
import sets_lib as SL
from la_core import W, H, rect, poly, oval, line, grad, halo, label, lt, dk, hexmix

I, TAU = S.I, math.tau
WALL_H, WALL_X0, WALL_X1 = 2.4, -34., 13.4                # the wall ends at the right: Rosie's place
STEPS, STEP_D, STEP_H, STEP_X = 6, .85, .40, (-15.2, 11.2)    # harbour steps behind the railing: the rows of the crowd
ROCK_D, ROCK_RX, ROCK_RD = 12., 2.6, 1.45                 # centre and half sizes of the flat rock
LAMPS = (-22., -16., -10., -4., 2., 8., 12.9)

# ------------------------------------------------------------------ light
# mul/add = the light on everything drawn (people too); sea = deep, mid, light, foam, ink
LIGHT = dict(
    day=dict(mul=(1, 1, 1), add=(0, 0, 0), sea=("1d86ad", "33a3c3", "8fdde3", "ffffff", "125a78"), haze="cfe9f5", lamps=0., win=0., rain=0., glint="ffffff",
             sky=("2f86dc", "74bdf0", "dff4fb"), cloud=("a9cbe8", "eef6ff", "ffffff")),
    dusk=dict(mul=(1., .83, .80), add=(.03, .0, .03), sea=("3b4a86", "67659f", "f5a883", "ffe9d8", "2b2657"), haze="e58f8c", lamps=.8, win=.55, rain=0., glint="ffd08a",
              sky=("3a2f78", "d0688e", "ffc078"), cloud=("9a5a8e", "e88a92", "ffcf98")),
    sunrise=dict(mul=(1., .95, .92), add=(.02, .01, .0), sea=("4e93b2", "79b8c8", "ffdcb6", "fffaf0", "2c627f"), haze="fbd6c4", lamps=0., win=.08, rain=0., glint="fff0c4",
                 sky=("6a9fe0", "f7b4b4", "ffe6ac"), cloud=("e2a6b4", "ffd2c6", "fff3dc")),
    night=dict(mul=(.50, .56, .86), add=(.03, .035, .08), sea=("12285a", "1f3f78", "4c78b4", "d6e6fa", "0a1536"), haze="2c3c72", lamps=1., win=.6, rain=0., glint="ffe0a0",
               sky=("0a1030", "1c2a62", "42568e"), cloud=("16204a", "28366e", "465a92")),
    storm=dict(mul=(.50, .56, .80), add=(.03, .04, .075), sea=("10264a", "1c3d66", "3f7198", "dbe9f4", "071126"), haze="26365a", lamps=1., win=.6, rain=1., glint="ffd98a",
               sky=("0c1228", "1a2646", "39496e"), cloud=("0f1730", "212d4e", "3a4a70")))
ALIAS_TOD = dict(morning="sunrise", dawn="sunrise", calm="sunrise", rain="storm", stormnight="storm")


def lc(col, tod, haze=0.):
    """hex colour in the light of `tod`; haze 0..1 = air between us and it"""
    g = LIGHT[tod]
    v = [min(1, max(0, a * m + b)) for a, m, b in zip(I.C(col), g["mul"], g["add"])]
    out = "%02x%02x%02x" % tuple(round(255 * a) for a in v)
    return hexmix(out, g["haze"], haze) if haze else out


# ------------------------------------------------------------------ cameras
class View:
    """look "town": we are on the sea; "sea": we are at the wall and look out. dc = distance of the lens from the wall."""
    def __init__(self, look, cx, dc, yv, eye, foc, zm, note=""):
        self.look, self.cx, self.dc, self.yv, self.eye, self.foc, self.zm, self.note = look, cx, dc, yv, eye, foc, zm, note


VIEWS = dict(
    wide=View("town", 0., 30., 500, 4.6, 1500, 18., "wall, town, rock, open water"),
    rock=View("town", 0., 18., 560, 1.9, 1500, 6., "Omar at the pole, the crowd small behind him"),
    boat=View("town", -4.4, 19., 560, 1.8, 1560, 5.4, "the rowing boat, the rock at the right behind it"),
    wall=View("town", 1.2, 11.6, 800, 3.1, 1040, 11.6, "from the rock back to the wall: 300 people, Rosie at the right end"),
    end=View("town", 11.3, 5.2, 600, 3.55, 1330, 5.6, "Rosie at the open end of the wall, big; the last people of the crowd at the left"),
    fishing=View("sea", 0., 5.6, 560, 2.0, 1450, 6.4, "on the rock, looking out to sea: horizon, sun, lighthouse"))


class Lens:
    """projection of one frame. eye = height of the camera over the rock (None = the view's own, rising with the tide)"""
    def __init__(self, view, level=0., eye=None):
        v = self.v = VIEWS[view] if isinstance(view, str) else view
        self.eye = v.eye + .85 * max(0., level) if eye is None else eye
        de = self.eye - v.eye
        self.yv = v.yv - .55 * de * v.foc / v.zm                 # the camera tilts a little, so the rock stays in the picture
        self.de, self.dy = de, self.yv - v.yv

    def z(self, d):
        return self.v.dc - d if self.v.look == "town" else d - self.v.dc

    def d(self, z):
        return self.v.dc - z if self.v.look == "town" else self.v.dc + z

    def m(self, d):
        return self.v.foc / max(.2, self.z(d))

    def pt(self, x, h, d):
        p = self.m(d)
        return W / 2 + (x - self.v.cx) * p * (1 if self.v.look == "town" else -1), self.yv + (self.eye - h) * p

    def x(self, X, d):
        """world x of the screen column X at distance d"""
        return self.v.cx + (X - W / 2) / self.m(d) * (1 if self.v.look == "town" else -1)

    def card(self, d):
        """vertical shift of a baked backdrop that stands at distance d"""
        return self.dy + self.de * self.m(d)


# ------------------------------------------------------------------ sky
for _t, _g in LIGHT.items():                                    # own keys, the library's tables keep their values
    N.SKYG["sn_" + _t], N.CLOUD["sn_" + _t] = _g["sky"], _g["cloud"]
CLOUDS = dict(day=((330, .62, 620, 190), (1240, .40, 420, 120), (1980, .74, 700, 210)), dusk=((420, .66, 820, 150), (1500, .46, 700, 110), (2150, .80, 620, 160)),
              sunrise=((500, .72, 760, 130), (1650, .52, 640, 100)), night=((300, .66, 700, 150), (1700, .5, 620, 120)),
              storm=((150, .52, 980, 260), (900, .34, 900, 210), (1650, .56, 1050, 290), (2250, .30, 760, 200), (640, .86, 900, 190), (1950, .92, 860, 180)))


def sky(L, tod, hz, sun=None, seed=3):
    cs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    L.cloud_surf = cs

    def fn(c, _):
        t = "sn_" + tod
        N.sky_grad(c, -20, hz + 6, t); rect(c, -50, hz + 4, W + 100, H, LIGHT[tod]["sky"][2])
        rng = random.Random(seed)
        if tod == "night":
            for _ in range(320):
                r = rng.choice((1.2, 1.6, 2.4)); oval(c, rng.uniform(0, W), rng.uniform(0, hz * .8), r, r, "ffffff", 0, rng.uniform(.4, 1.), out=False)
        if sun and tod != "storm":
            x, y, r = sun
            col, body = {"day": ("fff3c8", "fffdf0"), "dusk": ("ffc06a", "fff0b8"), "sunrise": ("ffe0a0", "fffbe6"), "night": ("e4dcff", "fff6dc")}[tod]
            halo(c, x, y, r * 6, r * 5, col, .55); oval(c, x, y, r, r, body, 0, out=False)
            if tod != "night":
                N.rays(c, x, y, "day" if tod == "day" else "dusk", 9, seed=seed, a=.06)
        cc = cairo.Context(cs)
        for i, (cx, b, w, h) in enumerate(CLOUDS[tod]):
            for off in (-W, 0, W):
                if -w < cx + off < W + w:
                    N.cumulus(cc, cx + off, b * hz, w, h, t, seed * 31 + i)
    L.sky_fn = fn


# ------------------------------------------------------------------ the town
WALLS = ("f3c9a0", "f7e1a8", "e9a99a", "d9d29a", "f2efe2", "a9cfc4", "e8b7a0", "c9b7dc")
ROOFS = ("b4573f", "c46a48", "8f4a48", "6d5a6a")
SHUT = ("3f7f78", "8a4a3a", "5b6f9a", "7a9a4a", "c8863a")


def house(c, x, y, w, h, m, tod, seed, haze=.12, L=None, lights=None, gable=None):
    """front of a harbour house in px: x = left edge, y = foot; m = px per metre there"""
    r = random.Random(seed)
    q = lambda col: lc(col, tod, haze)
    wall, roof = r.choice(WALLS), r.choice(ROOFS)
    lw = max(1.2, .035 * m); ink = dk(q(wall), .55)
    gable = r.random() < .5 if gable is None else gable
    rh = (.42 * w if gable else .16 * h)
    cx = x + w * r.uniform(.18, .8); S.box(c, cx, y - h - rh * .95, .55 * m, rh * .8, q("9a5a48"), 2, lw); rect(c, cx - .08 * m, y - h - rh * .95, .71 * m, .16 * m, q("6d4338"))
    if gable:
        poly(c, [(x - .28 * m, y - h + .1 * m), (x + w / 2, y - h - rh), (x + w + .28 * m, y - h + .1 * m)], q(roof), lw)
        poly(c, [(x + .12 * m, y - h + .1 * m), (x + w / 2, y - h - rh + .42 * m), (x + w - .12 * m, y - h + .1 * m)], q(wall), lw * .7)
    else:
        poly(c, [(x - .25 * m, y - h), (x + .25 * m, y - h - rh), (x + w - .25 * m, y - h - rh), (x + w + .25 * m, y - h)], q(roof), lw)
        n = max(3, int(w / (.5 * m)))
        for j in range(1, 3):
            line(c, ((x - .1 * m + .08 * m * j, y - h - rh * j / 3), (x + w + .1 * m - .08 * m * j, y - h - rh * j / 3)), dk(q(roof), .22), lw * .7)
        for j in range(n):
            u = x + w * (j + .5) / n; line(c, ((u, y - h), (u, y - h - rh * .33)), dk(q(roof), .22), lw * .6)
    S.box(c, x, y - h, w, h, q(wall), 1, lw)
    rect(c, x + w * .82, y - h + lw, w * .18 - lw, h - lw, dk(q(wall), .10))
    fl = max(1, int(h / (2.6 * m))); nw = max(1, int(w / (1.75 * m)))
    ww, wh = .82 * m, 1.18 * m
    if gable and w > 4 * m:
        oval(c, x + w / 2, y - h - rh * .36, .34 * m, .34 * m, q("fff1d0"), lw); oval(c, x + w / 2, y - h - rh * .36, .24 * m, .24 * m, q("5f7f92"), lw * .6)
    sh = r.choice(SHUT)
    for f in range(fl):
        for i in range(nw):
            u, v = x + w * (i + .5) / nw - ww / 2, y - h + (f + .5) * h / fl - wh * .55
            for s in (-1, 1):
                S.box(c, u + (ww + .03 * m if s > 0 else -.33 * m), v, .30 * m, wh, q(sh), 1, lw * .7)
            S.box(c, u - .06 * m, v - .06 * m, ww + .12 * m, wh + .12 * m, q("fff6e2"), 1, lw * .7)
            on = r.random() < LIGHT[tod]["win"]
            col = r.choice(("ffd884", "ffcb6e", "ffe3a0")) if on else q(r.choice(("5f8296", "6f93a6", "557488")))
            rect(c, u, v, ww, wh, col)
            if on:
                if r.random() < .5:
                    poly(c, [(u, v), (u + ww * .42, v), (u, v + wh * .7)], "e39a5a", 0, out=False); poly(c, [(u + ww, v), (u + ww * .58, v), (u + ww, v + wh * .7)], "e39a5a", 0, out=False)
                if lights is not None:
                    lights.append((u + ww / 2, v + wh / 2, m * 1.5))
            else:
                poly(c, [(u + ww * .1, v + wh * .5), (u + ww * .5, v), (u + ww * .75, v), (u + ww * .1, v + wh * .8)], lt(col, .22), 0, out=False)
            line(c, ((u + ww / 2, v), (u + ww / 2, v + wh)), q("fff6e2"), lw * 1.1); line(c, ((u, v + wh * .45), (u + ww, v + wh * .45)), q("fff6e2"), lw * 1.1)
            if r.random() < .4 and f:
                S.box(c, u - .1 * m, v + wh + .05 * m, ww + .2 * m, .2 * m, q("a8623f"), 2, lw * .6)
                for k in range(4):
                    oval(c, u + ww * (k + .5) / 4, v + wh + .02 * m, .13 * m, .12 * m, q(r.choice(("e8574f", "f4a3b4", "f4b942", "5f9e48"))), 0, out=False)


def church(c, x, y, m, tod, haze, lights):
    q = lambda col: lc(col, tod, haze)
    w, h, lw = 3.6 * m, 15 * m, max(1.2, .04 * m); ink = lw
    S.box(c, x - w / 2, y - h, w, h, q("f2e6cc"), 1, ink); rect(c, x + w * .22, y - h + lw, w * .28 - lw, h, dk(q("f2e6cc"), .13))
    poly(c, [(x - w * .62, y - h), (x, y - h - 6.5 * m), (x + w * .62, y - h)], q("4f7f78"), ink); poly(c, [(x + w * .1, y - h - .1 * m), (x, y - h - 6.3 * m), (x + w * .56, y - h - .1 * m)], dk(q("4f7f78"), .2), 0, out=False)
    line(c, ((x, y - h - 6.5 * m), (x, y - h - 7.6 * m)), q("e9b949"), lw * 1.6); oval(c, x, y - h - 7.7 * m, .16 * m, .16 * m, q("e9b949"), lw * .6)
    for s in (-.24, .24):
        S.box(c, x + s * w - .35 * m, y - h + 4.6 * m, .7 * m, 1.7 * m, q("4a4a62"), .34 * m, lw)
    r = 1.05 * m; oval(c, x, y - h + 2.1 * m, r * 1.14, r * 1.14, q("e9b949"), lw); oval(c, x, y - h + 2.1 * m, r, r, "fff6dc" if LIGHT[tod]["lamps"] else q("fffdf4"), lw * .6)
    a, b = (9, 0) if tod in ("storm", "night") else (4, 20) if tod == "day" else (8, 15)
    for ang, ln, wd in (((a % 12 + b / 60) * TAU / 12, .5, .13), (b * TAU / 60, .8, .09)):
        line(c, ((x, y - h + 2.1 * m), (x + r * ln * math.sin(ang), y - h + 2.1 * m - r * ln * math.cos(ang))), "2a1f1a", max(1.5, wd * m))
    if LIGHT[tod]["lamps"]:
        lights.append((x, y - h + 2.1 * m, 3 * m))


def tree(c, x, y, r, tod, haze, seed=0):
    rng = random.Random(seed); q = lambda col: lc(col, tod, haze)
    line(c, ((x, y), (x, y - r * 1.3)), q("7a5236"), r * .16)
    col = rng.choice(("5f9e58", "4f8f56", "6fae5a"))
    pts = ((-.55, 1.35, .62), (.55, 1.4, .60), (0, 1.95, .72), (0, 1.3, .7))
    for a, b, k in pts:
        oval(c, x + a * r, y - b * r, r * k, r * k * .92, dk(q(col), .45), 0, out=False)
    for a, b, k in pts:
        oval(c, x + a * r, y - b * r, r * k - 2.2, r * k * .92 - 2.2, q(col), 0, out=False)
    for a, b, k in pts[:3]:
        oval(c, x + (a - .12) * r, y - (b + .16) * r, r * k * .5, r * k * .4, lt(q(col), .2), 0, out=False)


D_TOWN = -11.                                             # the houses stand here (one card)


def town(L, tod, cam):
    """hill, second row, church, front row: one card at D_TOWN; reaches from the far left to x = 16"""
    c = L.layer("town", under=True)
    lights = []
    far = L.layer("hills", under=True)
    m = cam.m(D_TOWN); g = cam.pt(0, WALL_H + .6, D_TOWN)[1]
    X = lambda x: cam.pt(x, 0, D_TOWN)[0]
    q = lambda col, hz=.45: lc(col, tod, hz)
    hz = cam.v.yv
    # far shore of the bay, right of the wall's end
    for k, (h0, col, hh) in enumerate((("7fa3a8", "7fa3a8", 70), ("5f8f80", "5f8f80", 38))):
        pts = [(-40, hz + 30)] + [(u, hz + 4 - hh * (.5 + .5 * math.sin(u * .0041 + 2 * k)) * (.6 + .4 * math.sin(u * .0113 + k))) for u in range(-40, W + 80, 40)] + [(W + 40, hz + 30)]
        poly(far, pts, lc(col, tod, .62 - .18 * k), 2)
    rng = random.Random(4)
    if LIGHT[tod]["win"] > .3:
        for _ in range(34):
            u = rng.uniform(0, W); oval(far, u, hz - rng.uniform(2, 22), 2.4, 2, "ffd884", 0, .9, out=False)
    # hill behind the houses
    top = lambda x: g - m * (6.5 + 5.0 * math.exp(-((x + 7) / 13.) ** 2) + .8 * math.sin(x * .5)) * min(1, max(0, (17.6 - x) / 7.)) ** .6
    pts = [(X(-60), g + 60)] + [(X(x * .5), top(x * .5)) for x in range(-120, 36)] + [(X(17.7), g + 60)]
    poly(c, pts, q("6f9f68", .34), 2.5)
    for i in range(46):
        x = rng.uniform(-40, 14); tree(c, X(x), top(x) + rng.uniform(.3, 2.4) * m, rng.uniform(.8, 1.5) * m, tod, .34, i)
    x = -44.
    i = 0
    while x < 11:                                          # upper row
        w = rng.uniform(4, 6.4); yy = g - 4.3 * m + rng.uniform(-.8, .8) * m
        if not -9.5 < x + w / 2 < -4:
            house(c, X(x), yy, w * m, rng.uniform(3.2, 5.2) * m, m, tod, 100 + i, .30, lights=lights)
        x += w + rng.uniform(.2, 1.8); i += 1
    church(c, X(-7), g - 1. * m, m, tod, .22, lights)
    x = -46.
    while x < 12.5:                                        # front row on the harbour street
        w = rng.uniform(4.4, 7.4)
        house(c, X(x), g + 2 * m, w * m, rng.uniform(6.6, 9.) * m, m, tod, 300 + i, .10, lights=lights)
        x += w + rng.choice((.1, .1, .25, 1.6)); i += 1
    for x in (13.2, 14.6, 15.9):
        tree(c, X(x), g + 1.2 * m, 1.5 * m, tod, .15, int(x))
    L.post.append(lambda L_, c=c, ls=tuple(lights): [glow(c, u, v, r, "ffcf80", .30) for u, v, r in ls] if LIGHT[tod]["win"] > .2 else None)


def glow(c, x, y, r, col="ffd98a", a=.6):
    c.save(); c.set_operator(cairo.OPERATOR_SCREEN); halo(c, x, y, r, r, col, a); c.restore()


def bay(L, tod, cam):
    """looking out to sea: headland with the lighthouse at the left, islands, horizon"""
    c = L.layer("hills", under=True)
    hz = cam.v.yv; q = lambda col, h=.4: lc(col, tod, h)
    for x0, x1, hh, col, h in ((1500, 2100, 46, "7f9fb0", .66), (1880, 2500, 74, "6f94a0", .56)):
        pts = [(x0, hz + 12)] + [(x0 + (x1 - x0) * i / 24, hz + 4 - hh * math.sin(math.pi * i / 24) ** .7 * (.75 + .25 * math.sin(i * 1.7))) for i in range(25)] + [(x1, hz + 12)]
        poly(c, pts, q(col, h), 2)
    pts = [(-60, hz + 14), (-60, hz - 150), (60, hz - 168), (190, hz - 150), (300, hz - 118), (400, hz - 96), (470, hz - 60), (520, hz - 22), (590, hz + 14)]
    poly(c, pts, q("8a8f8a", .3), 2.5)
    poly(c, [(-60, hz - 150), (60, hz - 168), (190, hz - 150), (300, hz - 118), (400, hz - 96), (440, hz - 78), (330, hz - 92), (200, hz - 118), (60, hz - 132), (-60, hz - 118)], q("6fa565", .25), 2)
    for u, v, h in ((40, -110, 60), (150, -100, 60), (260, -76, 50), (360, -60, 38), (440, -44, 30)):
        line(c, ((u, hz + v), (u + 14, hz + v + h * .5), (u + 4, hz + v + h)), dk(q("8a8f8a", .3), .3), 3)
    x, y = 330, hz - 104                                   # lighthouse
    for i in range(5):
        a, b = 24 - 2.4 * i, 24 - 2.4 * (i + 1)
        poly(c, [(x - a, y - 26 * i), (x + a, y - 26 * i), (x + b, y - 26 * (i + 1)), (x - b, y - 26 * (i + 1))], q("d2453c" if i % 2 == 0 else "f6f1e6", .15), 2)
    S.box(c, x - 18, y - 137, 36, 8, q("4a4f5e", .1), 2, 2); S.box(c, x - 10, y - 158, 20, 22, "ffe9a0" if LIGHT[tod]["lamps"] else q("cfe3ea", .1), 2, 2)
    poly(c, [(x - 14, y - 158), (x, y - 174), (x + 14, y - 158)], q("d2453c", .1), 2)


# ------------------------------------------------------------------ register with the library (marks, framings, bake cache)
def _register(name, v):
    key = "sn_harbour_" + name
    cam = R.Cam(v.yv, v.eye - (WALL_H if name in ("wall", "end") else 0), v.foc)     # wall, end: the floor is the top of the wall
    sg = 1 if v.look == "town" else -1
    P2 = lambda x, d: (sg * (x - v.cx), (v.dc - d) * sg)      # world -> camera metres
    stand = dict(rock=P2(-.5, ROCK_D), rock_r=P2(.9, ROCK_D), rock_l=P2(-1.6, ROCK_D))
    if name == "boat":
        stand = dict(boat=P2(-4.4, 13.6))
    if name == "wall":
        stand = dict(center=P2(0., -.55), rosie=P2(12.35, -.45))
    if name == "end":
        stand = dict(rosie=P2(12.35, -.45), crowd=P2(9., -.55))
    xs = [P2(x, d) for x, d in ((-ROCK_RX, ROCK_D + ROCK_RD), (ROCK_RX, ROCK_D + ROCK_RD), (ROCK_RX, ROCK_D - ROCK_RD), (-ROCK_RX, ROCK_D - ROCK_RD))]
    floor = [xs] if name in ("wide", "rock", "fishing") else [R.box_floor(16, 3, 22)]
    fr = dict(wide=dict(rock=(1200, 800, 900), wall=(1200, 560, 1500), full=(1200, 675, 2400)),
              rock=dict(omar=(1130, 860, 1000), head=(1110, 830, 620), low=(1150, 860, 1300), crowd=(1200, 420, 1300)),
              boat=dict(boat=(1200, 790, 1250), ben=(1250, 800, 880)),
              wall=dict(rows=(900, 620, 1300), rosie=(2060, 830, 680), rosie_wide=(1880, 780, 1040), faces=(820, 690, 760)),
              end=dict(rosie=(1400, 760, 1000), face=(1440, 680, 640)),
              fishing=dict(two=(1200, 780, 1300), sun=(1400, 560, 1700)))[name]
    R.register(key, cam, stand, floor, framings=fr, note=v.note)

    @R.stage(key, tod="storm", info="harbour: " + v.note)
    def paint(L, o, v=v):
        """harbour backdrop"""
        lens = Lens(v)
        sun = {"day": (1750, 150, 46), "dusk": (1500, v.yv - 74, 58), "sunrise": (1560, v.yv - 120, 44), "night": (1800, 170, 44)}.get(L.tod)
        sky(L, L.tod, v.yv, sun if v.look == "sea" or L.tod in ("day", "night") else None)
        (town if v.look == "town" else bay)(L, L.tod, lens)
    R.MODULE[key] = __file__
    S.NATIVE.add(key)                                      # colours are final here, the library does not grade them again


for _n, _v in VIEWS.items():
    _register(_n, _v)
