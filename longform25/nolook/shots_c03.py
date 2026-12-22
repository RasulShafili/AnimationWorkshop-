"""Chapter 3: the night belongs to him. Seconds are local to the shot; word cues place the cuts, w(s, "word") gives a word's second."""
import math
import cairo
import nl_kit as q
from nl_kit import Frame, cut, K, M, A, OB, FX, SL, X
import nl_places as NP
from nl_places_street import TCK

CUTS = []
AIR, NEW_TIME = set(), set()
_FLY = {"c03_ridge_run", "c03_train", "c03_cloud", "c03_wet", "c03_patrol", "c03_tile", "c03_hedge", "c03_cat_eye"}
WAIVE = {
    "ARM_DIR": _FLY | {"c03_kit"},                      # Omar points at the case behind him
                                                        # he glides: the arms trail behind like wings, or are spread out
    "ELBOW": _FLY,                                      # his body lies in the air, so "up" for the check is "back" for him
    "EXTRA_TWICE": {"c03_train"},                       # sleeping passengers of the set's train, two windows far apart
    "POP": {"c03_train", "c03_hedge", "c03_cat_eye",                 # he bursts out of the hedge / is mirrored in the cat's eye when she opens it
            "c03_forty"},                               # time lapse of forty minutes: the crowd is gone one by one
    "HEAD_EDGE": {"c03_hedge"},                         # he dives head first into the hedge
    "FEET_OFF_FLOOR": {"c03_forty",                     # the cleaner comes in along the lockers
                       "c03_ladder",                    # Max stands on a ladder
                       "c03_channel"},                  # Max is only the picture on his channel page
    "SLIDE_NO_STEPS": {"c03_forty"},                    # the cleaner's steps are added by hand from the gait's own travel
    "ON_PROP": {"c03_psychic"},                         # Max stands in front of the sofa's arm, at the end of her table
    "LOOKALIKE": {"c03_dentist"},                       # white coat beside white hoodie: half a metre taller, other skin, other face
    "CUT_SIDE": {"c03_not_you"}, "CUT_GONE": {"c03_not_you", "c03_thanks"},   # another group of people in the same street; Ben has crept up behind them
}
PAN = {"c03_ridge_run": (0, -170, 1., "ease"), "c03_hedge": (-125, 95, 1.62, "ease"), "c03_shirts": (-265, -235, 1.32, "ease")}
WRONG = (4, 37)                                                  # the church clock stands since 1974, until c03_n3
R_, S_ = "roofs:night", "street:night"


def ease(u):
    u = min(1., max(0., u))
    return u * u * (3 - 2 * u)


def seg(t, a, b):
    return ease((t - a) / (b - a))


def w(s, word, last=9., nth=0):
    """second in this shot when `word` begins; the voice may change, so nothing is timed by frame numbers"""
    from filmkit import core
    t0 = s.shot.start / core.FPS
    hits = [a - t0 for a, _, x in s.shot.line["words"] if x.lower().strip(".,!?…") == word]
    return hits[min(nth, len(hits) - 1)] if hits else last


def flyer(f, x, y, ppm, key, move="glide", d=1, tilt=0., t=None, who="BEN", leaves=True, after=None, over=None, touch=None, air=True, clip=None, **kw):
    """Ben in the air at a free place and size (x, y = feet, ppm = px a metre). touch = {"r": (px, py)} puts a hand on that point. Depth = key. Frame checks the watchers."""
    s = f.s
    t = s.u if t is None else t
    if air:
        f.flying = x
    h = K.height(who, ppm / K.PPM)

    def add(p):
        o = dict(over(p) if callable(over) else over or {})
        o["_rot"] = p.get("_rot", 0.) + tilt
        return {**o, **q.face(who, None, None, False, d, t)({**p, **o})}

    def go(c):
        c.save()
        if clip:                                                # nothing of him below this line (he stands behind a hedge)
            c.rectangle(-500, -2000, 3500, 2000 + clip); c.clip()
        if leaves and air:
            q.debris(c, x, y - .46 * h, h, t, d)
        if touch:
            p = M.pose(move, t, d, who, **kw)
            p.update(add(p), _long=())
            r = M.draw(c, move, who, x, y, t, d, ppm / K.PPM, p=A.touch(p, who, x, y, ppm / K.PPM, **touch), over=f.s._face(who, None), travel=False)
        else:
            r = M.draw(c, move, who, x, y, t, d, ppm / K.PPM, over=add, travel=False, **kw)
        s.rigs[who] = r
        q.costume(c, r, f.data, t)
        if air:
            q.stream(c, r, d, t)
        if after:
            after(c, r)
        c.restore()
    s.put(key, go)
    return h


# ------------------------------------------------------------------ n1  the town closes its eyes, the sky is his
def c03_town_sleeps(s):
    a = w(s, "town", 1.)
    with Frame(s, live=dict(extra=dict(dark=lambda t: 0, clock=WRONG, plate=None))) as f:
        f.live["extra"]["dark"] = min(1., max(0., (s.u - .25) / (a + 1.6)))
        f.cat((1560, 1032), look=1)


JUMP = .56


def c03_ridge_run(s):
    """three steps on the ridge, then up, across the moon"""
    t = s.u
    h = K.height("BEN", 200 / K.PPM)
    sp = 1.0
    run = lambda u: M.pose("run", u, 1, "BEN", speed=sp)["travel"] * h
    x0 = 90
    xj = x0 + run(JUMP)
    v = (run(JUMP) - run(JUMP - .1)) / .1
    u = max(0., t - JUMP)
    rise = lambda k: 620 * ease((k - JUMP - .1) / 1.7)
    scroll = lambda k: 420 * max(0., k - JUMP) ** 1.6
    with Frame(s, live=dict(extra=dict(rise=rise, scroll=scroll, train=None, clock=WRONG, dark=.75))) as f:
        if t < JUMP:
            f.on("BEN", at=(x0 + run(t), 995), p=M.pose("run", t, 1, "BEN", speed=sp), move="run", travel=False, over=dict(emo="focused"))
        else:
            k = min(1., u / 1.05)
            x = xj + v * .16 * (1 - (1 - k) ** 2) + 430 * ease((u - .75) / 1.6)
            y = 995 - 560 * (1 - (1 - k) ** 2.1) + 30 * ease((u - 1.05) / 1.2)
            flyer(f, x, y, 200, 1000, "glide", tilt=-1.12 * (.8 + .2 * ease(u / .22)) + 1.0 * seg(u, .7, 1.5), over=dict(emo="happy", mouth=.55))


AIR |= {"c03_ridge_run", "c03_train", "c03_cloud", "c03_wet"}
CUTS.append(("c03_n1", [cut(S_, "c03_town_sleeps", (1200, 650, .86), "wide"), cut(R_, "c03_ridge_run", (960, 700, 1.0), "wide")], [("and the", .6)]))


# ------------------------------------------------------------------ n2  train, cloud, wet
def c03_train(s):
    t = s.u
    with Frame(s, live=dict(extra=dict(speed=1500., scroll=700))) as f:
        f.watch("sleeper", 730, 0, True)
        x = 330 + 330 * ease(t / 1.2) + 1000 * max(0., t - 1.0) ** 2
        y = 640 - 70 * seg(t, .9, 1.9) + 9 * math.sin(5 * t)
        flyer(f, x, y, 215, 1000, tilt=.10 * math.sin(3 * t) - .12 * seg(t, 1., 1.6), over=dict(emo="happy", mouth=.5, look=(.9, .1)))


def c03_cloud(s):
    t = s.u
    T = .62
    k = min(1., t / T)
    dip = 26 * math.exp(-3.2 * max(0, t - T)) * math.cos(7 * (t - T)) if t > T else 0
    with Frame(s, live=dict(extra=dict(rise=lambda u: 0.))) as f:
        if t < T:
            flyer(f, 690 + 500 * k, 640 + 255 * k ** 2, 190, 930, tilt=.42 - .5 * k, over=dict(emo="happy", mouth=.4))
        else:
            f.flying = 1190
            f.on("BEN", "lie_back", (1190, 912 + dip * .8), thumb=False, travel=False,
                 over=lambda p: dict(emo="happy", mouth=.25, blink=1. if t > T + .5 else 0., reach={"r": (.10, -.99), "l": (-.13, -.97)}))
            s.q.items[-1] = (930, *s.q.items[-1][1:])
    if t > T:
        u = (t - T) / .85
        if u < 1:                                               # cloud thrown up at his head and at his feet: solid balls
            for d in (-1, 1):
                balls = [(1190 + d * (150 + (36 + 19 * i) * u ** .6), 912 - (24 + 21 * ((i * 3) % 5)) * 2.2 * u * (1.35 - u), (25 - 2.4 * i) * min(1, 7 * u) * (1 - u ** 2)) for i in range(6)]
                s.put(929, lambda c, b=balls: FX.puffs(c, b, "9fcfce", 1., 2.))


def drip(c, r, t, n=9, k=1.):
    """water runs out of his hair, sleeves and hem"""
    hx, hy, R = r["head"]
    src = [(hx - .8 * R, hy - .1 * R), (hx + .1 * R, hy - .75 * R), (hx + .85 * R, hy - .05 * R), *r["hands"].values(), (r["hip"][0] - .35 * R, r["hip"][1]), (hx - .35 * R, hy - .85 * R)]
    for i in range(n):
        x, y = src[i % len(src)]
        u = (t * 1.25 + i * .381) % 1
        g = max(0., u - .35)
        q.oval(c, x, y + 1.15 * R * g * g * 4, max(.01, R * .055 * min(1, u / .3) * k), max(.01, R * .085 * min(1, u / .3) * k), "a9ecf6", "2d7f9a", R * .014)


def c03_wet(s):
    t, a = s.u, w(s, "nobody", 1.2)
    with Frame(s, live=dict(extra=dict(rise=lambda u: 0.))) as f:
        f.flying = 1190
        sh = seg(t, a + .1, a + .4) - seg(t, a + 1.3, a + 1.7)

        def wet(c, r):
            hx, hy, R = r["head"]
            for d in (-.62, -.2, .25, .66):                     # hair hangs flat in his face
                K._poly(c, [(hx + (d - .16) * R, hy - .80 * R), (hx + (d + .16) * R, hy - .80 * R), (hx + d * 1.05 * R, hy - (.30 if abs(d) > .5 else .42) * R)], "4a2a1e", "2c1712", .03 * R)
            drip(c, r, t)
        f.on("BEN", "sit_floor", (1190, 962), after=wet, over=lambda p: dict(
            emo="neutral", blink=1. if .5 < t % 1.6 < .62 else 0., look=(0., 0.) if t > .35 else (.3, .8), face_yaw=0., mouth=.05,
            reach={"r": (.22 + .05 * sh, -.17 - .10 * sh), "l": (-.22 - .05 * sh, -.17 - .10 * sh)}, brow=.4))
        s.q.items[-1] = (930, *s.q.items[-1][1:])


CUTS.append(("c03_n2", [cut(R_ + "+train", "c03_train", (1200, 650, .98), "wide"), cut(R_ + "+clouds", "c03_cloud", (1140, 750, 1.85), "full"),
                        cut(R_ + "+clouds", "c03_wet", (1190, 790, 3.0), "medium")], [("you lie", .33), ("it's", .56)]))


# ------------------------------------------------------------------ n3  he fixes things: over the town, kite, tile, clock
def c03_patrol(s):
    """past the big moon, looking down for something to fix"""
    t = s.u
    with Frame(s, live=dict(extra=dict(speed=430., scroll=500, rise=420, train=None, clock=WRONG, dark=.8))) as f:
        k = min(1., t / 2.6)
        x, y = 230 + 640 * k, 700 - 250 * math.sin(math.pi * (.12 + .62 * k))
        flyer(f, x, y, 300, 1000, tilt=-.30 * math.cos(math.pi * (.12 + .62 * k)) + .10 * math.sin(3 * t),
              over=dict(emo="smile", mouth=.12, blink=0., look=(.5, .9)))


KITE = (2318, 498)
DEEP = 26                                                       # this far to the right it hangs in the crown


def kite(c, x, y, rot=0., t=0.):
    """the kite of the set, but in his hands"""
    c.save(); c.translate(x, y); c.rotate(rot)
    K._poly(c, [(0, -78), (56, 0), (0, 92), (-56, 0)], "ffd166", "4a2f2a", 3.4)
    K._poly(c, [(0, -78), (56, 0), (0, 0)], "ef6f5a"); K._poly(c, [(0, 92), (-56, 0), (0, 0)], "ef6f5a")
    q.line(c, [(0, -78), (0, 92)], "4a2f2a", 2.4); q.line(c, [(-56, 0), (56, 0)], "4a2f2a", 2.4)
    q.line(c, [(14 * math.sin(j * 1.1 + 5 * t), 92 + j * 13) for j in range(9)], "ffffff", 3)
    c.restore()


def c03_kite(s):
    """he hovers at the tree, pulls once, twice, and it comes out with a handful of leaves"""
    t = s.u
    out = .85
    with Frame(s, live=dict(on=(), extra=dict(clock=WRONG, dark=.92, plate=None))) as f:
        tug = 10 * abs(math.sin(t * 12)) * (t < out) * seg(t, .15, .4)
        free = seg(t, out, out + .25)
        x, y = 2152 + DEEP - tug - 190 * free, 690 + 7 * math.sin(3 * t)
        kx, ky = KITE[0] - 40 + DEEP - tug - 225 * free, KITE[1] + 40 + 12 * free

        def held(c, r):
            kite(c, kx, ky, -.25 * free + .05 * math.sin(20 * t) * (t < out), t)
            for lab in "lr":
                q.oval(c, *r["hands"][lab], .030 * r["h"], .030 * r["h"], K.spec("BEN")["skin"], "865949", 2.4)
        h = K.height("BEN", 172 / K.PPM)
        aim = lambda dy: ((kx - 52 - x) / h, (ky + dy - y) / h)
        flyer(f, x, y, 172, 1090, "hover", leaves=False, after=held,
              over=dict(emo="focused" if t < out else "happy", blink=0., mouth=.05 if t < out else .5, look=(.8, -.4), face_yaw=.6, reach={"r": aim(-6), "l": aim(26)}))

        def leaves(c):
            for i in range(18):                                 # they sit on the kite, tremble with it, and fly when it comes out
                u = max(0., (t - out) / 1.5 - .015 * (i % 4))
                a, rr = i * 2.4, 34 + 78 * ((i * .618) % 1)
                x0, y0 = KITE[0] + 18 + DEEP + rr * math.cos(a) * .9 - tug * .6, KITE[1] + 40 + rr * math.sin(a) * 1.15
                if u < 1:
                    v = .25 + 1.1 * ((i * .37) % 1)
                    leaf(c, x0 + 170 * v * math.cos(a) * u ** .7 - 90 * u, y0 + 110 * v * math.sin(a) * u + (300 + 260 * v) * u * u, 21, a + 7 * u + .1 * math.sin(20 * t + i) * (t < out), ("3f8f6a", "4c9c6a", "2f7a62")[i % 3])
        s.put(1200, leaves)


def c03_tile(s):
    """a loose tile hangs askew on the slope: he pats it flat"""
    t = s.u
    hit = .62
    k = seg(t, hit - .16, hit)
    tx, ty = 478, 1004
    with Frame(s, live=dict(extra=dict(train=None, clock=WRONG, dark=.9))) as f:
        def tile(c):
            a = .55 * (1 - k)
            c.save(); c.translate(tx, ty); K._poly(c, [(-37, 3), (37, 3), (37, 62), (-37, 62)], "1b1c2c"); c.translate(-34, 0); c.rotate(a); c.translate(34, 0)
            K._poly(c, [(-36, 0), (36, 0), (36, 60), (-36, 60)], "8a4a48", "2a1a26", 4); q.line(c, [(-30, 50), (30, 50)], "c9705a", 5); c.restore()
            if hit < t < hit + .35:
                u = (t - hit) / .35
                for d in (-1, 1):
                    for j in (0, 1):
                        q.line(c, [(tx + d * (52 + 40 * u), ty + 10 + 34 * j), (tx + d * (74 + 48 * u), ty + 2 + 44 * j)], "ffe9b0", 6 * (1 - u))
        s.put(999, tile)
        flyer(f, 322, 1062 + 5 * math.sin(4 * t) - 26 * (1 - k), 200, 1001, tilt=.16, touch=dict(r=(tx - 14, ty + 14 - 62 * (1 - k))),
              over=dict(emo="focused" if t < hit + .12 else "happy", blink=0. if t < hit + .12 else 1., mouth=.05 if t < hit else .4, look=(.6, .9)), leaves=False)


def c03_clock(s):
    """his hand pushes the big hand round to the right time; then it ticks"""
    t = s.u
    a = min(w(s, "wrong", 1.0), 1.9)
    k = seg(t, .55, a + .75)
    m = 37 + (110 - 37) * k                                     # the long hand goes from 37 to 50 past, one turn on
    hh = 4 + (13 - 4) * k
    done = t - (a + .75)
    if done > 0:
        m = 50 + .5 * math.floor(done / .5) * 1.
        hh = 1
        k = 1.
    cx, cy, r = TCK
    ang = math.tau * (m % 60) / 60 - math.pi / 2
    L = r * .80
    px, py = cx + L * math.cos(ang), cy + L * math.sin(ang)
    with Frame(s, live=dict(extra=dict(clock=(hh % 12, m % 60), plate=None))) as f:
        # he holds the tip while it turns, then floats back and looks
        away = seg(t, a + .8, a + 1.2)
        x, y = px - 105 - 60 * away, py + 120 + 5 * math.sin(3 * t)
        h = K.height("BEN", 130 / K.PPM)
        flyer(f, x, y, 130, 1000, "hover", leaves=False, over=lambda p: dict(
            emo="focused" if away < .5 else "happy", blink=0., look=(.8, -.1), face_yaw=.7, mouth=.05 + .4 * away,
            reach={**p["reach"], "r": ((px - 14 - x) / h * (1 - away) + .2 * away, (py + 4 - y) / h * (1 - away) - .42 * away)}))
        s.q.items[-1] = (1000, *s.q.items[-1][1:])


AIR |= {"c03_patrol", "c03_kite", "c03_tile", "c03_clock"}
CUTS.append(("c03_n3", [cut(R_, "c03_patrol", (800, 540, 1.26), "wide"), cut(S_, "c03_kite", (2100, 640, 1.9), "full"),
                        cut(R_, "c03_tile", (470, 930, 2.1), "full"), cut(S_ + "+tower", "c03_clock", (1180, 505, 2.0), "medium")],
             [("a kite", .28), ("a loose", .46), ("the church", .57)]))


# ------------------------------------------------------------------ n4  a cat, one look, the fast way down
FUR, FUR2 = "e5a059", "c27f3e"


def kitty(c, x, y, m, view="back", look=0., twig=False, sway=0., rot=0., grumpy=False):
    """the fat ginger cat; y = its paws, m = px a metre. back = we see its back and ears."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(m * 1.30, m)
    e, lw = "6e4120", .012
    K._poly
    q.line(c, [(.06, -.05), (.20 + .02 * sway, -.09), (.25 + .05 * sway, -.24)], e, .062); q.line(c, [(.06, -.05), (.20 + .02 * sway, -.09), (.25 + .05 * sway, -.24)], FUR, .044)
    q.oval(c, 0, -.15, .125, .155, FUR, e, lw)
    if view == "back":
        for k in range(3):
            q.line(c, [(-.05, -.22 + .05 * k), (0, -.205 + .05 * k), (.05, -.22 + .05 * k)], FUR2, .017)
    else:
        q.oval(c, 0, -.105, .075, .094, "fff3dc")
        for d in (-1, 1):
            q.oval(c, d * .065, -.02, .043, .022, "fff3dc", e, lw * .7)
    hx = .012 * look
    for d in (-1, 1):
        K._poly(c, [(hx + d * .132, -.35), (hx + d * .12, -.49), (hx + d * .03, -.407)], FUR, e, lw)
        if view != "back":
            K._poly(c, [(hx + d * .117, -.37), (hx + d * .110, -.45), (hx + d * .055, -.40)], "f3b79c")
    q.oval(c, hx, -.33, .147, .109, FUR, e, lw)
    for k in (-1, 0, 1):
        q.line(c, [(hx + k * .032, -.432 + .008 * abs(k)), (hx + k * .028, -.385)], FUR2, .015)
    if view != "back":
        q.oval(c, hx + .02 * look, -.292, .058, .040, "fff3dc")
        for d in (-1, 1):
            a = hx + d * .062
            q.oval(c, a, -.350, .040, .044, "ffd23a", "2c1c12", .009)
            q.oval(c, a + look * .016, -.350, .012, .032, "1b1420"); q.oval(c, a + look * .016 - .006, -.364, .006, .007, "ffffff")
            if grumpy:
                q.line(c, [(a - d * .040, -.385), (a + d * .044, -.408)], "2c1c12", .011)
            q.line(c, [(hx + d * .06, -.295), (hx + d * .18, -.305)], "3c2a20", .005); q.line(c, [(hx + d * .06, -.285), (hx + d * .175, -.275)], "3c2a20", .005)
        K._poly(c, [(hx - .015 + .02 * look, -.312), (hx + .015 + .02 * look, -.312), (hx + .02 * look, -.297)], "e07a72")
        q.line(c, [(hx - .022 + .02 * look, -.272), (hx + .02 * look, -.284), (hx + .022 + .02 * look, -.272)], "3c2a20", .006)
    if twig:
        leaf(c, .05, -.44, .05, .5); leaf(c, -.08, -.42, .042, -.7)
    c.restore()


def leaf(c, x, y, r, a, col="5aa56c"):
    c.save(); c.translate(x, y); c.rotate(a); q.oval(c, 0, 0, r, r * .5, col, "245a40", r * .13); q.line(c, [(-r * .8, 0), (r * .8, 0)], "245a40", r * .09); c.restore()


def c03_cat_help(s):
    """the cat sits on the chimney, its back to him; he floats up and takes it under the arms"""
    t = s.u
    grab = 1.25
    k, up = seg(t, .1, grab), seg(t, grab + .15, grab + 1.0)
    bx, by = 560 + 98 * k, 1050 - 62 * k - 52 * up + 5 * math.sin(3 * t)
    cx, cy = 805 - 22 * up, 868 - 52 * up + 5 * math.sin(3 * t) * up
    with Frame(s, live=dict(extra=dict(train=None, clock=(1, 55), dark=.85))) as f:
        f.watch("cat", cx, 1)                                    # it looks the other way
        s.put(970, lambda c: kitty(c, cx, cy, 270, "back", sway=math.sin(3 * t)))
        near = (cx - 34, cy - 58)
        rest = (bx + 62, by - 150)
        g = lambda a, b: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        flyer(f, bx, by, 200, 1001, "hover", leaves=False, touch=dict(r=g(rest, near), l=g((rest[0] - 20, rest[1] + 12), (cx - 38, cy - 26))),
              over=dict(emo="smile" if up < .5 else "happy", blink=0., look=(.8, -.3), face_yaw=.7, mouth=.08 + .2 * up))


def c03_cat_eye(s):
    pass


FALL = .46


def c03_hedge(s):
    """down the fast way: both into the hedge; two heads come up and look at each other"""
    t = s.u
    hx, top = 330, 935
    with Frame(s, live=dict(extra=dict(lamp=False, dark=.9))) as f:
        y0 = top - 330 * (1 - (t / FALL) ** 1.7) if t < FALL else top
        up = seg(t, FALL + .42, FALL + .78)
        ucat = seg(t, FALL + .62, FALL + .95)
        if t < FALL:
            def both(c, r):
                x, y = r["head"][0] + 118, r["head"][1] + 40
                kitty(c, x, y, 190, "front", look=-1, rot=.25)
            flyer(f, hx, y0 + 60, 165, HEDGE - 6, "drop", t=.1 + t, after=both, air=False)
        elif up > .01:
            def twigs(c, r):
                x, y, R = r["head"]
                for a, b, e in ((-.45, -.78, -.6), (.12, -.98, .3), (.62, -.70, .9)):
                    leaf(c, x + a * R, y + b * R, .24 * R, e)
            flyer(f, hx, HEDGE + 30 + 170 * (1 - up), 165, HEDGE - 6, "idle", after=twigs, air=False, clip=HEDGE - 20, over=dict(
                emo="neutral", blink=1. if FALL + 1.15 < t < FALL + 1.27 else 0., look=(.95, .1), face_yaw=.8, mouth=.04))
        if ucat > .01:
            
            def puss(c):
                c.save(); c.rectangle(0, 0, 2400, 992); c.clip()    # never out in front of the hedge while it climbs up
                kitty(c, 565, 985 + 120 * (1 - ucat), 225, "front", look=-1, twig=True, grumpy=True); c.restore()
            s.put(HEDGE - 5, puss)

        def leaves(c):
            u = t - FALL
            for i in range(26):
                a, v = math.pi * (.08 + .84 * ((i * .618) % 1)), 420 + 330 * ((i * .37) % 1)
                x, y = 420 + v * .8 * math.cos(a) * u, 930 - v * 1.35 * math.sin(a) * u + 620 * u * u
                if 0 < u and y < 1120:
                    leaf(c, x, y, 15 + 5 * (i % 3), i + 6 * u, ("3f8f6a", "5aa56c", "2f7a62")[i % 3])
        s.put(1300, leaves)


from nl_places_home import HY as HEDGE                            # noqa: E402

AIR |= {"c03_cat_help", "c03_hedge"}
CUTS.append(("c03_n4", [cut(R_, "c03_cat_help", (760, 830, 1.95), "full"), cut(R_, "c03_cat_eye", (805, 800, 2.4), "close"),
                        cut("alder:night", "c03_hedge", (565, 800, 1.62), "full")], [("the cat", .42), ("you both", .65)]))


# ------------------------------------------------------------------ n5  the morning after: thank you, wind
def st(xm, z):
    """a place on the street in metres: xm from the middle, z = distance"""
    return 1200 + xm * 1250 / z, 640 + 2500 / z


T_ = q.cast.TOWN
KID, WOMAN, OLD, MAN, TEEN, GRAN = "TOWN2", "TOWN12", "TOWN9", "TOWN5", "TOWN7", "TOWN15"


def c03_found(s):
    """the kite is back; a gust goes over the street and all heads go up after it"""
    t = s.u
    see = max(.5, w(s, "people", 1.) - .15)
    with Frame(s, live=dict(extra=dict(clock=(8, 0), plate=None))) as f:
        def got(c, r):
            x, y = r["hands"]["l"]
            kite(c, x - 50, y - 20, .12 * math.sin(6 * t), t)
            q.oval(c, x, y, .034 * r["h"], .034 * r["h"], K.spec(KID)["skin"], "865949", 2.2)
        k = [seg(t, see + d, see + d + .28) for d in (0., .12, .2, .3)]
        up = lambda j, d, **more: (lambda p: dict(emo="surprise" if k[j] > .3 else "smile", look=(.3 * d, -1.) if k[j] > .3 else (.5 * d, .2), face_roll=-d * .30 * k[j], lean=-d * .05 * k[j],
                                                   reach={**p["reach"], **{h: (p["reach"][h][0] + (v[0] - p["reach"][h][0]) * k[j], p["reach"][h][1] + (v[1] - p["reach"][h][1]) * k[j]) for h, v in more.items()}}))
        f.on(KID, "idle", st(-1.5, 6.6), 1, after=got, over=lambda p: {**up(0, 1, r=(.25, -.93))(p), "emo": "happy", "reach": {**up(0, 1, r=(.25, -.93))(p)["reach"], "l": (-.24, -.42)}})
        f.on(WOMAN, "idle", st(-2.7, 7.6), 1, over=up(1, 1, r=(.16, -.80)))
        f.on(OLD, "idle", st(1.0, 7.9), -1, over=up(2, -1, l=(-.17, -.78)))
        f.on(MAN, "idle", st(2.3, 7.0), -1, over=up(3, -1, l=(-.30, -.93)))
        s.put(1400, lambda c: FX.wind_trail(c, 560 + 560 * t, 430 - 40 * t, t, 420, kind="leaves"))


def c03_thanks(s):
    """they wave at nothing. Behind them: Ben, twigs in his hair"""
    t = s.u
    with Frame(s, live=dict(extra=dict(clock=(8, 0), plate=None))) as f:
        def kept(c, r):
            x, y = r["hands"]["l"]
            kite(c, x - 50, y - 20, .12 * math.sin(6 * t), t)
            q.oval(c, x, y, .034 * r["h"], .034 * r["h"], K.spec(KID)["skin"], "865949", 2.2)
        for i, (n, x, z, d) in enumerate(((KID, -1.55, 6.3, 1), (WOMAN, -2.5, 7.3, 1), (OLD, .55, 7.6, -1), (MAN, 1.55, 6.9, -1))):
            f.on(n, "wave", st(x, z), d, t=t + i * .37, after=kept if n == KID else None, over=dict(emo="happy", look=(.2 * d, -.9), mouth=.45 + .15 * math.sin(8 * t + i)))

        def twigs(c, r):
            x, y, R = r["head"]
            for a, b, e in ((-.45, -.78, -.6), (.12, -.98, .3), (.62, -.70, .9)):
                leaf(c, x + a * R, y + b * R, .24 * R, e)
        k = seg(t, .35, .6) - seg(t, 1.0, 1.35)
        f.on("BEN", "idle", st(-.42, 8.9), 1, after=twigs, over=lambda p: dict(emo="neutral" if t < 1. else "sad", blink=0., mouth=.25 if .4 < t < .95 else .03, look=(0., .1), face_yaw=.1,
             reach={**p["reach"], "r": (.135 + .06 * k, -.355 - .47 * k)}))


CUTS.append(("c03_n5", [cut("street:day+noplates", "c03_found", (1030, 725, 1.22), "full"), cut("street:day+noplates", "c03_thanks", (1130, 800, 1.55), "full")], [("and thank", .55)]))


# ------------------------------------------------------------------ n6  biscuits for the wind
from nl_places_street import biscuit_plate                         # noqa: E402
PM = 760 * 1.35                                                   # px a metre of the plate on the sill


def c03_plate_out(s):
    """an old lady puts a plate on her sill and nods to the sky"""
    t = s.u
    put = 1.05
    k = seg(t, .15, put)
    px, py = 1200, 950 + 72 * k
    with Frame(s, live=dict(extra=dict(plate=None, open=1.))) as f:
        nod = seg(t, 1.35, 1.6)
        flyer(f, 1200, 1430, 560, 400, "idle", who="TOWN15", air=False, clip=1050, touch=dict(r=(px + 178, py - 26), l=(px - 178, py - 26)),
              over=dict(emo="smile" if t < 1.3 else "happy", face_yaw=.0 + .25 * nod, motion_yaw=.02, look=(0., .8) if t < 1.3 else (.5, -.9), mouth=.1))
        s.put(600, lambda c: (biscuit_plate(c, px, py, PM, "full", t), c.new_path()))

        def fingers(c):
            r = s.rigs["TOWN15"]
            for lab in "lr":
                x, y = r["hands"][lab]
                if t < 1.45:
                    q.oval(c, x, y, 24, 19, K.spec("TOWN15")["skin"], "865949", 3)
        s.put(601, fingers)


def c03_choc(s):
    """a blue sleeve from above: not the raisin one. The chocolate one."""
    t = s.u
    grab = 1.02
    rx, cx_, y = SILL[0] - .46 * .19 * PM, SILL[0], SILL[1] - .036 * PM - .045 * PM
    a, b, c_ = seg(t, .0, .36), seg(t, .50, grab - .1), seg(t, grab + .12, grab + .62)
    hx = 1330 + (rx - 1330) * a + (cx_ - rx) * b + 120 * c_
    hy = 300 + (y - 78 - 300) * a + (52 if t > .5 else 0) * b - 700 * c_ + (8 * math.sin(26 * t) if .36 < t < .55 else 0)
    with Frame(s, live=dict(extra=dict(plate="full" if t < grab else "choc_gone", settle=seg(t, grab + .16, grab + .34) ** 2, inside="dark", open=.35, dark=1.))) as f:
        def arm(c):
            c.new_path()                                         # the plate leaves an open path behind
            skin, edge = K.spec("BEN")["skin"], "865949"
            if t >= grab:
                q.oval(c, hx - 2, hy + 44, 56, 36, "4d2a20", "2c1712", 5); q.oval(c, hx - 2, hy + 39, 52, 31, "7a4632")
                for e in range(5):
                    q.oval(c, hx - 2 + 30 * math.cos(1.7 * e), hy + 38 + 15 * math.sin(1.7 * e), 6, 5, "f3dfc0")
            sh, el = (hx + 210, hy - 760), (hx + 118, hy - 300)
            for w_, col in ((132, "164787"), (118, "2469c0")):
                q.line(c, [sh, el, (hx + 6, hy - 62)], col, w_)
            q.line(c, [(hx - 38, hy - 66), (hx + 58, hy - 52)], "164787", 40); q.line(c, [(hx - 38, hy - 66), (hx + 58, hy - 52)], "3a82dc", 30)
            q.oval(c, hx + 4, hy - 10, 44, 42, skin, edge, 4)
            for d in (-1, 0, 1):
                q.line(c, [(hx + 4 + d * 24, hy + 8), (hx + d * (30 if t < grab else 34), hy + 44)], edge, 27); q.line(c, [(hx + 4 + d * 24, hy + 8), (hx + d * (30 if t < grab else 34), hy + 44)], skin, 20)
        s.put(700, arm)

        def crumbs(c):
            c.new_path()                                         # else a hair line runs from the plate to the first crumb
            for i in range(10):
                u = t - grab - .62 - .05 * i
                if 0 < u < .5:
                    q.oval(c, 1270 + 90 * math.sin(i * 2.4), 470 + 1150 * u * u + 60 * u, 6, 5, "7a4632", "2c1712", 1.5)
        s.put(690, crumbs)


SILL = (1200, 1022)
CUTS.append(("c03_n6", [cut("street:dusk+sill", "c03_plate_out", (1200, 745, 1.45), "medium"), cut("street:night+sill", "c03_choc", (1200, 850, 1.95), "close")], [("the wind", .53)]))


# ------------------------------------------------------------------ n7  they believe in the wind, not in him
def shop_people(f, t, flap):
    s = f.s
    f.on("TOWN5", "flap" if flap else "offer", st(3.05, 7.9), -1, t=t, over=dict(emo="happy", blink=0., look=(-.8, .1)))
    f.on("TOWN12", "cheer" if not flap else "laugh", st(1.75, 7.5) if not flap else st(4.5, 7.6), 1 if not flap else -1, t=.6 * t + .2, over=dict(emo="happy"))


def wind_shirt(c, x, y, t, m=118):
    """THANK YOU WIND, held up by the collar"""
    c.save(); c.translate(x, y); c.rotate(.05 * math.sin(4 * t))
    K._poly(c, [(-.16 * m, 0), (-.09 * m, .05 * m), (.09 * m, .05 * m), (.16 * m, 0), (.37 * m, .17 * m), (.27 * m, .30 * m), (.2 * m, .23 * m), (.21 * m, .74 * m), (-.21 * m, .74 * m), (-.2 * m, .23 * m), (-.27 * m, .30 * m), (-.37 * m, .17 * m)], "ffd166", "5a3a24", 3)
    for j, z in enumerate(("THANK", "YOU", "WIND")):
        q.label(c, 0, (.29 + j * .15) * m, .35 * m, .13 * m, z, "24304a")
    c.restore()


def c03_shirts(s):
    """THANK YOU WIND shirts sell well; the clock over the lane is right"""
    t = s.u
    with Frame(s, live=dict(on=("wind",), extra=dict(clock=(10, 15)))) as f:
        def shirt(c, r):
            x, y = r["hands"]["l"]
            wind_shirt(c, x - 12, y - 8, t)
            q.oval(c, x, y, .028 * r["h"], .028 * r["h"], K.spec("TOWN5")["skin"], "5b3a26", 2.4)
        f.on("TOWN5", "offer", st(3.0, 7.7), -1, after=shirt, over=lambda p: dict(emo="happy", blink=0., mouth=.3 + .2 * math.sin(10 * t), reach={**p["reach"], "l": (-.27, -.60)}))
        f.on("TOWN12", "clap", st(1.72, 7.5), 1, over=dict(emo="happy"))
        f.on("TOWN9", "look_up", st(-.6, 8.2), 1, over=dict(emo="happy", mouth=.3))
        f.on("TOWN16", "wave", st(4.65, 7.3), -1, over=dict(emo="happy", look=(-.2, -.9)))


def c03_not_you(s):
    """the seller sees him and flaps. Ben walks on."""
    t = s.u
    with Frame(s, live=dict(on=("wind",), extra=dict(clock=(10, 16)))) as f:
        f.on("TOWN5", "flap" if t > .30 else "idle", st(3.0, 7.7), -1, t=max(0., t - .3), over=dict(emo="laugh" if t > .3 else "smile"))
        def bought(c, r):
            (a, b), (u, v) = r["hands"]["l"], r["hands"]["r"]
            wind_shirt(c, a - 2, b - 10, t, 122)
            q.oval(c, a, b, .028 * r["h"], .028 * r["h"], K.spec("TOWN12")["skin"], "865949", 2.4)
        f.on("TOWN12", "idle", st(4.35, 7.5), -1, after=bought, over=lambda p: dict(emo="laugh" if t > .55 else "smile", mouth=.3 + .2 * math.sin(12 * t) if t > .55 else .05, lean=-.04 * seg(t, .5, .7), reach={**p["reach"], "l": (-.20, -.50)}))
        f.walk("BEN", st(.55, 6.7), st(1.55, 6.7), t0=-.5, over=dict(emo="smile" if t < .55 else "sad", look=(.6, 0.) if t < .6 else (.1, .8)))


CUTS.append(("c03_n7", [cut("street:day", "c03_shirts", (1490, 735, 1.22), "full"), cut("street:day", "c03_not_you", (1580, 860, 1.75), "medium")], [("but", .68)]))


# ------------------------------------------------------------------ n8  the emergency kit
G_ = "garden:day"
OX, BX, GY = 1382, 1535, 1030


def patch(c, x, y, L, rot=-.35):
    """dinosaur-green plaster, L px long"""
    c.save(); c.translate(x, y); c.rotate(rot)
    q.line(c, [(-L * .32, 0), (L * .32, 0)], "3f6b45", L * .40); q.line(c, [(-L * .32, 0), (L * .32, 0)], "8fd08a", L * .33)
    K._poly(c, [(-L * .13, -L * .16), (L * .13, -L * .16), (L * .13, L * .16), (-L * .13, L * .16)], "f6f0d8"); c.restore()


def helmet(c, r, drop=0.):
    x, y, R = r["head"]
    c.save(); c.translate(x, y - .30 * R - drop); c.rotate(.04)
    c.new_path(); c.arc(0, 0, 1.10 * R, math.pi, math.tau); c.close_path(); K._rgb(c, "ffcf3f"); c.fill_preserve(); K._rgb(c, "6b4a18"); c.set_line_width(.05 * R); c.stroke()
    q.line(c, [(-1.16 * R, .02 * R), (1.16 * R, .02 * R)], "6b4a18", .20 * R); q.line(c, [(-1.16 * R, .02 * R), (1.16 * R, .02 * R)], "ffb52e", .13 * R)
    q.line(c, [(-.02 * R, -1.06 * R), (-.02 * R, -.12 * R)], "ffe48a", .16 * R)
    c.restore()


def kit_case(c, x, y, m, opened):
    """red case with a white cross on the grass; opened 0..1"""
    w_, h_ = .62 * m, .20 * m
    if opened > .02:
        a = h_ * 1.9 * opened
        K._poly(c, [(x - w_ / 2, y - h_), (x + w_ / 2, y - h_), (x + w_ / 2 - 8, y - h_ - a), (x - w_ / 2 + 8, y - h_ - a)], "c33f3a", "4a2020", 4)
        K._poly(c, [(x - w_ / 2 + 9, y - h_ - 4), (x + w_ / 2 - 9, y - h_ - 4), (x + w_ / 2 - 16, y - h_ - a + 9), (x - w_ / 2 + 16, y - h_ - a + 9)], "f3dfc0")
        q.oval(c, x - .16 * m, y - h_ - 2, .07 * m, .05 * m, "fff6e4", "4a2020", 2.5); q.oval(c, x + .02 * m, y - h_ - 2, .09 * m, .06 * m, "8fc7a8", "4a2020", 2.5)
    K._poly(c, [(x - w_ / 2, y - h_), (x + w_ / 2, y - h_), (x + w_ / 2, y), (x - w_ / 2, y)], "e0503c", "4a2020", 4)
    q.line(c, [(x, y - h_ * .82), (x, y - h_ * .18)], "ffffff", .055 * m); q.line(c, [(x - h_ * .32, y - h_ * .5), (x + h_ * .32, y - h_ * .5)], "ffffff", .055 * m)


def c03_kit(s):
    """he opens the case, sticks a plaster on Ben before anything happened, and puts a helmet on him"""
    t = s.u
    op = 1.
    a, b = w(s, "plasters", 2.2), w(s, "helmet", 2.8)
    pl = seg(t, a - .15, a + .25)
    he = seg(t, b - .10, b + .22)
    with Frame(s) as f:
        m = SL.ppm(s.stage, GY)
        s.put(GY + 34, lambda c: kit_case(c, 1205, GY + 34, m, op))

        def on_ben(c, r):
            x, y, R = r["head"]
            if pl > .98:
                patch(c, x - .55 * R, y + .42 * R, .62 * R)
            if he > 0:
                helmet(c, r, 44 * (1 - he) ** 2)
        f.on("BEN", "idle", (BX, GY), -1, after=on_ben, over=dict(emo="neutral" if t < a else "surprise" if t < b + .5 else "neutral", look=(-.7, .3), blink=1. if b + .12 < t < b + .24 else 0.))
        r_ = M.probe("BEN", BX, GY, M.pose("idle", t, -1, "BEN"), t, s.scale(GY))
        hx, hy, R = r_["head"]
        rest = (OX + 60, GY - 128)
        tgt = (hx - .62 * R, hy + .42 * R) if t < b - .42 else (hx - .98 * R, hy - .62 * R - 44 * (1 - he) ** 2)
        k = pl * (1 - seg(t, a + .30, a + .45)) if t < b - .42 else seg(t, b - .42, b - .10) * (1 - seg(t, b + .35, b + .7))

        def in_hand(c, r):
            x, y = r["hands"]["r"]
            if b - .42 < t and he <= 0:                          # the helmet travels in his hand
                helmet(c, dict(r_, head=(x + .98 * R, y + .62 * R, R)), 0)
            if a - .7 < t and pl < .98:
                patch(c, x + 14, y - 12, 46)
        show = 1 - seg(t, a - 1.0, a - .7)                       # "here it is": the free hand points at the case
        flyer(f, OX, GY, m, GY - 1, "idle", who="OMAR", d=1, air=False, after=in_hand,
              touch=dict(l=(OX - 52 - 48 * show, GY - 116 - 14 * show), r=(rest[0] + (tgt[0] - rest[0]) * k, rest[1] + (tgt[1] - rest[1]) * k)),
              over=dict(emo="happy" if t > a else "smile", blink=0., mouth=.25 + .15 * math.sin(9 * t), look=(-.8, .7) if show > .5 else (.8, 0.), face_yaw=.5 - 1.0 * show))


def under(s, size, begin, emo, wobble=0.):
    """Omar holds the umbrella over Ben; the helmet and the plaster stay on"""
    t = s.u
    with Frame(s) as f:
        m = SL.ppm(s.stage, GY)
        s.put(GY + 34, lambda c: kit_case(c, 1205, GY + 34, m, 1.))
        ux, uy = BX - 74, GY - (215 if size == 1 else 176)

        def on_ben(c, r):
            x, y, R = r["head"]
            patch(c, x - .55 * R, y + .42 * R, .62 * R)
            helmet(c, r)
        out = min(1., max(0., t / .3)) if size == 1 else 1.
        f.on("BEN", "idle", (BX, GY), -1, after=on_ben, over=lambda p: dict(emo=emo, look=(-.2, -.9) if t < begin + .9 else (0., .1), face_yaw=-.1, blink=0.,
             reach={"l": (-.27, -.40), "r": (.27, -.40)} if size == 1 else p["reach"]))

        def open_it(c, r):
            x, y = r["hands"]["r"]
            c.save(); c.translate(x, y); c.rotate(wobble + (.20 if size == 1 else 0.))
            if size == 1:
                q.umbrella(c, 0, 0, m * .74, 1, t - begin)
            else:
                q.umbrella(c, 0, 0, m * 1.06, 3, t - begin)
            c.restore()
            q.oval(c, x, y, .030 * r["h"], .030 * r["h"], K.spec("OMAR")["skin"], "4a2c1c", 2.6)
        if size == 1:                                            # he tries it more to the left, more to the right: still too small
            ux += 11 * (1 - math.cos(2.6 * max(0., t - 1.5)))
        flyer(f, OX, GY, m, GY + 1, "idle", who="OMAR", d=1, air=False, after=open_it, touch=dict(r=(ux, uy)),
              over=dict(emo="happy" if size > 1 or t < 1.9 else "neutral", blink=0., mouth=.35 if size > 1 else .12, look=(.7, -.4)))


def c03_small_umbrella(s):
    under(s, 1, .22, "neutral", .03 * math.sin(3 * s.u))


def c03_big_umbrella(s):
    under(s, 3, .30, "shock" if .3 < s.u < 1. else "neutral")


CUTS.append(("c03_n8", [cut(G_, "c03_kit", (1385, 885, 2.35), "medium"), cut(G_, "c03_small_umbrella", (1420, 850, 2.2), "medium"), cut(G_, "c03_big_umbrella", (1440, 745, 1.42), "full")],
             [("and an", .40), ("he buys", .75)]))


# ------------------------------------------------------------------ n9  Max
H_ = "corridor:day"
WHISPER = [("TOWN7", 895, 965, 1), ("TOWN12", 975, 915, 1), ("TOWN16", 1470, 960, -1), ("TOWN1", 1600, 1030, -1)]


def c03_max_comes(s):
    """he walks in: white shirt, neat hair, a small camera on his chest. Heads turn."""
    t = s.u
    with Frame(s, live=dict(extra=dict(clock=(8, 5)))) as f:
        wk = f.walk("MAX", (640, 1125), (1235, 1125), t0=-.35, over=dict(emo="neutral", look=(.5, 0.)))
        mx = wk.at(t)[0]
        for i, (n, x, y, d) in enumerate(WHISPER):
            seen = mx > x - 260 if d > 0 else mx > 700
            talk = i in (1, 3)
            f.on(n, "whisper" if talk and seen else "idle", (x, y), d if not seen or d < 0 else (1 if mx > x else -1), t=t + i * .4,
                 over=dict(emo="surprise" if seen else "neutral", look=(.8 * (1 if mx > x else -1), 0.), mouth=.15 + .15 * math.sin(11 * t + i) if talk and seen else .05))


def c03_max_close(s):
    t = s.u
    with Frame(s, live=dict(extra=dict(clock=(8, 5)))) as f:
        for i, (n, x, y, d) in enumerate((("TOWN7", 1040, 1088, 1), ("TOWN16", 1432, 1092, -1))):    # they whisper behind his back
            f.on(n, "whisper", (x, y), d, t=t + i * .7, over=dict(emo="surprise", look=(.8 * d, .1), mouth=.15 + .15 * math.sin(11 * t + i)))
        f.on("MAX", "idle", (1235, 1125), 1, over=dict(emo="smile", face_yaw=.15, motion_yaw=.2, look=(0., 0.), mouth=.05, blink=1. if .5 < t < .62 else 0.))


def tile_pic(c, k, w_, h_, t):
    """thumbnail of one of his videos: what it was, and the stamp FAKE"""
    cols = ("3a4a78", "6a4a86", "2f7f86", "a8584a", "4f7a4a", "7a5a34")
    c.rectangle(0, 0, w_, h_); K._rgb(c, cols[k]); c.fill()
    x, y = w_ / 2, h_ * .56
    if k == 0:
        c.move_to(x - 48, y + 62); c.curve_to(x - 56, y - 92, x + 56, y - 92, x + 48, y + 62); c.close_path(); K._rgb(c, "f6f2e8"); c.fill()
        q.oval(c, x - 15, y - 18, 8, 12, "24304a"); q.oval(c, x + 15, y - 18, 8, 12, "24304a")
    elif k == 1:
        q.oval(c, x, y - 6, 48, 48, "c9b8ec", "2c2140", 3); q.oval(c, x - 16, y - 24, 13, 10, "ffffff"); q.line(c, [(x - 38, y + 52), (x + 38, y + 52)], "e8b54a", 18)
    elif k == 2:
        K._poly(c, [(x - 44, y - 46), (x + 44, y - 46), (x + 38, y + 14), (x + 24, y + 54), (x + 8, y + 16), (x - 8, y + 16), (x - 24, y + 54), (x - 38, y + 14)], "fffaf0", "2c3a40", 3)
    elif k == 3:                                                 # flying saucer = two plates
        q.oval(c, x, y, 78, 20, "c8d0d6", "2c3a40", 3); q.oval(c, x, y - 14, 36, 24, "e8eef2", "2c3a40", 3); q.line(c, [(x, y - 40), (x, y - 90)], "ffffff", 2)
    elif k == 4:                                                 # big foot = a slipper
        q.oval(c, x, y + 8, 34, 52, "6a4630", "2c1a12", 3)
        for j in range(5):
            q.oval(c, x - 30 + 15 * j, y - 50 + 5 * abs(j - 1), 9, 11, "6a4630", "2c1a12", 2)
    else:                                                        # magic wand
        q.line(c, [(x - 50, y + 46), (x + 26, y - 26)], "241c2c", 13); q.line(c, [(x + 12, y - 13), (x + 26, y - 26)], "ffffff", 13)
        FX.star4(c, x + 44, y - 46, 26, "ffd86a")
    c.save(); c.translate(w_ - 74, 36); c.rotate(.14); K._poly(c, [(-56, -22), (56, -22), (56, 22), (-56, 22)], "e8443a", "ffffff", 3); q.label(c, 0, 0, 96, 28, "FAKE"); c.restore()


def c03_channel(s):
    """his page fills the picture; the number runs up to two million"""
    t = s.u
    two = w(s, "two", 2.1)

    def page(c):
        W, H = 1500, 844
        c.save(); c.translate(1200 - W / 2, 675 - H / 2); c.rectangle(0, 0, W, H); c.clip()
        K._rgb(c, "f4f1ea"); c.paint()
        c.rectangle(0, 0, W, 330); K._rgb(c, "18283c"); c.fill()
        for i in range(7):
            q.oval(c, 160 + 230 * i, 40 + 30 * math.sin(i * 2.), 120, 120, "20344e")
        c.save(); c.arc(170, 185, 104, 0, math.tau); K._rgb(c, "ffd98a"); c.fill(); c.arc(170, 185, 94, 0, math.tau); K._rgb(c, "8fc0d0"); c.fill_preserve(); c.clip()
        h = 540
        r = M.draw(c, "idle", "MAX", 170, 185 + h * .82, t, 1, h / K.height("MAX"), travel=False, over=dict(emo="smile", look=(0., 0.), face_yaw=.1, motion_yaw=.12, no_shadow=True))
        c.restore()
        q.label(c, 545, 118, 480, 104, "PROVE IT", "ffd98a")
        k = seg(t, .35, two + .75)
        n = int(2_000_000 * k)
        pop = 1 + .10 * math.exp(-5 * max(0, t - two - .75)) * (t > two + .75)
        q.label(c, 520, 228, 430, 58 * pop, f"{n:,}", "ffffff"); q.label(c, 520, 288, 250, 27, "PEOPLE WATCH THIS", "9fb8c8")
        q.line(c, [(1180, 180), (1360, 180)], "e8443a", 92); q.label(c, 1270, 180, 200, 34, "WATCH")
        for j in range(6):
            a = seg(t, .15 + .12 * j, .5 + .12 * j)
            x, y = 62 + 470 * (j % 3), 372 + 262 * (j // 3) + 60 * (1 - a) - 26 * seg(t, two + .2, two + 1.6)
            c.save(); c.translate(x, y); c.rectangle(-5, -5, 446, 238); K._rgb(c, "18283c"); c.fill(); c.rectangle(0, 0, 436, 228); c.clip(); tile_pic(c, j, 436, 228, t); c.restore()
        c.restore()
    s.put(1400, page)


CUTS.append(("c03_n9", [cut(H_, "c03_max_comes", (1190, 905, 1.62), "wide"), cut(H_, "c03_max_close", (1235, 890, 3.5), "close"), cut("max_room:night", "c03_channel", (1200, 675, 1.30), "close")],
             [("max", .30), ("he has", .38)]))


# ------------------------------------------------------------------ n10  he has never been wrong
def spook(c, x, y, h, up, t, hand):
    """a bed sheet with three holes; up = 0 over a man .. 1 it hangs from the hand that pulled it off"""
    mix = lambda a, b: a + (b - a) * up
    ax, ay = mix(x, hand[0]), mix(y - 1.12 * h, hand[1] - 8) - 70 * math.sin(math.pi * up)
    H = mix(1.06 * h, .47 * h)
    wt, wb = mix(.22 * h, .035 * h), mix(.27 * h, .15 * h)
    lag = 60 * math.sin(math.pi * up)                            # the hem follows later
    c.new_path(); c.move_to(ax - wb + lag, ay + H)
    c.curve_to(ax - wb * 1.1 + .6 * lag, ay + .35 * H, ax - wt * 1.1, ay, ax, ay); c.curve_to(ax + wt * 1.1, ay, ax + wb * 1.1 + .6 * lag, ay + .35 * H, ax + wb + lag, ay + H)
    for j in range(5):
        a = wb - 2 * wb * (j + 1) / 5
        dy = (.07 + .012 * math.sin(6 * t + j)) * h * mix(1., .6)
        c.curve_to(ax + lag + a + wb * .3, ay + H + dy, ax + lag + a + wb * .1, ay + H + dy, ax + lag + a, ay + H)
    c.close_path(); K._rgb(c, "f3f0e6"); c.fill_preserve(); K._rgb(c, "4a4a5c"); c.set_line_width(4); c.stroke()
    for e, v, a, b in ((-.28, .24, .032, .048), (.28, .24, .032, .048), (0, .35, .04, .055)):
        q.oval(c, ax + e * wb + .3 * lag, ay + v * H * mix(1., 1.35), a * h * mix(1., .55), b * h * mix(1., .8), "1c1c2a")
    if up > .2:                                                  # folds
        for e in (-.35, .3):
            q.line(c, [(ax + e * wt, ay + .10 * H), (ax + e * wb + lag, ay + .92 * H)], "c9c4b6", 3)


K.add("SPOOKMAN", "X57:adult:m", dict(costume="jacket", hat=None), top="4f7a6a")
K.add("PSYCHIC", "X84:adult:f", dict(hat=None, glasses=False), top="8a4a7a")


def c03_ghost(s):
    """the sheet comes off: a man with a vacuum cleaner"""
    t = s.u
    pull = w(s, "ghosts", .9) - .12
    k = seg(t, pull, pull + .34)
    with Frame(s) as f:
        gx, gy = 1330, 1060
        h = K.height("SPOOKMAN", s.scale(gy))

        def hoover(c, r):
            x, y = r["hands"]["r"]
            u = x + 62
            q.line(c, [(x, y), (u, gy - 16)], "2c3440", 15); q.line(c, [(x, y), (u, gy - 16)], "aab4bc", 9)
            q.oval(c, x + 26, y + .46 * (gy - y), 17, 34, "d9573f", "2c3440", 4)
            q.line(c, [(u - 22, gy - 6), (u + 44, gy - 6)], "2c3440", 26); q.line(c, [(u - 22, gy - 6), (u + 44, gy - 6)], "d9573f", 18)
            q.oval(c, x, y, .028 * h, .028 * h, K.spec("SPOOKMAN")["skin"], "5b3a26", 3)
        near = 1 - seg(k, .3, 1.)
        f.on("SPOOKMAN", "idle", (gx, gy), -1, after=hoover if k > .15 else None, over=lambda p: dict(emo="shock", blink=0., look=(-.8, 0.),
             reach={"r": (.20 - .07 * near, -.42), "l": (-.27 + .15 * near, -.72 + .32 * near)}))
        hand = (1205 - 38 * k, 905 - 62 * k - 45 * math.sin(math.pi * k))
        s.put(gy + 16, lambda c: spook(c, gx, gy, h * 1.04, k, t, hand))
        flyer(f, 1085, 1078, SL.ppm(s.stage, 1075), 1078, "idle", who="MAX", air=False, touch=dict(r=hand), over=dict(emo="neutral" if k < 1 else "smile", look=(.8, 0.), blink=0.))


def c03_psychic(s):
    """the crystal ball has a cable: he pulls the plug and it goes dark"""
    t = s.u
    out = .50
    with Frame(s) as f:
        x, y = 1200, 1010
        m = SL.ppm(s.stage, y)
        k = seg(t, out - .12, out + .10)
        plug = (x + (.86 + .10 * k) * m, y - (.34 + .40 * k) * m)

        def turban(c, r):
            hx, hy, R = r["head"]
            c.save(); c.translate(hx, hy - .30 * R); c.new_path(); c.move_to(-1.08 * R, .02 * R)
            c.curve_to(-1.30 * R, -1.15 * R, 1.30 * R, -1.15 * R, 1.08 * R, .02 * R); c.curve_to(.5 * R, -.28 * R, -.5 * R, -.28 * R, -1.08 * R, .02 * R); c.close_path()
            K._rgb(c, "7a3f9a"); c.fill_preserve(); K._rgb(c, "33194a"); c.set_line_width(.05 * R); c.stroke()
            for a_, b_ in ((-.85, .35), (-.35, .80), (.85, -.35)):
                q.line(c, [(a_ * R, -.18 * R), ((a_ + b_) / 2 * R, -.62 * R), (b_ * R * .8, -.80 * R)], "5a2c78", .05 * R)
            q.oval(c, 0, -.40 * R, .15 * R, .19 * R, "ffd166", "6b4a18", .04 * R); q.oval(c, 0, -.40 * R, .07 * R, .10 * R, "e8443a"); c.restore()
            for d in (-1, 1):
                q.oval(c, hx + d * .98 * R, hy + .55 * R, .12 * R, .12 * R, "ffd166", "6b4a18", .04 * R)
        f.on("PSYCHIC", "idle", (x, y - 12), 1, after=turban, over=lambda p: dict(emo="shock" if t > out + .06 else "focused", blink=0., look=(-.1, .7) if t < out + .06 else (.7, .2), face_yaw=0.,
             reach={"r": (.25, -.44 + .015 * math.sin(9 * t)), "l": (-.25, -.44 - .015 * math.sin(9 * t))}))

        def table(c):
            top, rx, ry = y - .44 * m, .66 * m, .13 * m
            c.new_path(); c.move_to(x - rx, top); c.curve_to(x - rx - .02 * m, top + .2 * m, x - rx - .10 * m, y - .02 * m, x - rx - .10 * m, y + .10 * m)
            n = 7
            for j in range(n):
                a_ = x - rx - .10 * m + (2 * rx + .20 * m) * (j + .5) / n; b_ = x - rx - .10 * m + (2 * rx + .20 * m) * (j + 1) / n
                c.curve_to(a_ - .03 * m, y + .17 * m, a_ + .03 * m, y + .17 * m, b_, y + .10 * m)
            c.curve_to(x + rx + .10 * m, y - .02 * m, x + rx + .02 * m, top + .2 * m, x + rx, top); c.close_path()
            K._rgb(c, "6d3f8a"); c.fill_preserve(); K._rgb(c, "2c1c3c"); c.set_line_width(5); c.stroke()
            for j in range(1, n):                                 # folds from the edge to the floor
                u = -1 + 2 * j / n
                q.line(c, [(x + u * rx, top + ry * math.sqrt(1 - u * u) + 6), (x + u * (rx + .10 * m), y + .09 * m)], "53306c", 4)
            q.oval(c, x, top, rx, ry, "8250a2", "2c1c3c", 5)
            for j in range(5):
                FX.star4(c, x + (-.46 + .23 * j) * m, y - .10 * m + .06 * m * (j % 2), .055 * m, "ffd166")
            on = t < out + .04 or math.sin(40 * t) > .4 and t < out + .25
            if on:
                g = cairo.RadialGradient(x, top - .24 * m, .05 * m, x, top - .24 * m, .55 * m)
                g.add_color_stop_rgba(0, .80, .72, 1, .75); g.add_color_stop_rgba(1, .7, .6, 1, 0)
                c.save(); c.set_operator(cairo.OPERATOR_SCREEN); c.set_source(g); c.arc(x, top - .24 * m, .55 * m, 0, math.tau); c.fill(); c.restore()
            q.line(c, [(x - .14 * m, top - .01 * m), (x + .14 * m, top - .01 * m)], "e8b54a", .08 * m)
            q.oval(c, x, top - .23 * m, .20 * m, .20 * m, "d3c4ff" if on else "4c4860", "2c2140", 5); q.oval(c, x - .07 * m, top - .30 * m, .05 * m, .04 * m, "ffffff")
            # one cable: out of the foot of the ball, over the edge, up to the plug in his hand
            sag = (.16 - .10 * k) * m
            c.new_path(); c.move_to(x + .16 * m, top); c.curve_to(x + .45 * m, top + .02 * m, x + .62 * m, top + .06 * m, x + .70 * m, top + .16 * m + sag * .5)
            c.curve_to(x + .76 * m, top + .30 * m + sag * .3, plug[0] - .14 * m, plug[1] + sag, plug[0] - .02 * m, plug[1] + .06 * m)
            K._rgb(c, "17171f"); c.set_line_width(.040 * m); c.set_line_cap(1); c.stroke()
        s.put(y + 40, table)

        def in_hand(c, r):
            a_, b_ = r["hands"]["l"]
            q.line(c, [(a_ - .01 * m, b_ + .02 * m), (a_ - .01 * m, b_ - .13 * m)], "7a1f1a", .125 * m); q.line(c, [(a_ - .01 * m, b_ + .02 * m), (a_ - .01 * m, b_ - .13 * m)], "e8443a", .098 * m)
            for d in (-1, 1):
                q.line(c, [(a_ + (-.01 + .028 * d) * m, b_ - .19 * m), (a_ + (-.01 + .028 * d) * m, b_ - .27 * m)], "d8dde2", .022 * m)
            q.oval(c, a_, b_, .05 * m, .05 * m, K.spec("MAX")["skin"], "865949", 3)
        flyer(f, 1500, 1125, SL.ppm(s.stage, 1125), 1125, "idle", who="MAX", d=-1, air=False, after=in_hand, touch=dict(l=plug), over=dict(emo="neutral", look=(-.8, .3), blink=0.))


def c03_dentist(s):
    """white coat, big smile, and a power drill"""
    t = s.u
    with Frame(s) as f:
        x, y = 1330, 1090

        def drill(c, r):
            a, b = r["hands"]["l"]
            h = r["h"]
            c.save(); c.translate(a, b); c.rotate(.55 + .04 * math.sin(60 * t) * (t < .7))
            q.line(c, [(0, .07 * h), (0, -.05 * h)], "1f2a30", .075 * h); q.line(c, [(0, .07 * h), (0, -.05 * h)], "3a464e", .058 * h)
            q.line(c, [(.06 * h, -.075 * h), (-.10 * h, -.075 * h)], "5a2a14", .098 * h); q.line(c, [(.06 * h, -.075 * h), (-.10 * h, -.075 * h)], "f08a2c", .080 * h)
            q.line(c, [(-.15 * h, -.075 * h), (-.27 * h, -.075 * h)], "2c343a", .026 * h); q.line(c, [(-.15 * h, -.075 * h), (-.27 * h, -.075 * h)], "c8d0d6", .015 * h)
            c.restore()
            q.oval(c, a, b, .03 * h, .03 * h, K.spec("DENTIST")["skin"], "865949", 3)
        f.on("DENTIST", "idle", (x, y), -1, after=drill, over=lambda p: dict(emo="happy" if t < .7 else "scared", blink=0., fx=set() if t < .7 else {"sweat"}, mouth=.6 if t < .7 else .12, look=(-.7, 0.), reach={"l": (-.25, -.56), "r": (.12, -.36)}))
        f.on("MAX", "arms_crossed", (925, 1152), 1, over=dict(emo="neutral", look=(.8, 0.), blink=1. if .55 < t < .68 else 0.))


K.add("DENTIST", "X61:adult:m", dict(costume="labcoat"), top="f4f8f8")


def c03_never_wrong(s):
    """honest eyes, straight into the lens"""
    t = s.u
    a = w(s, "and", 2.3, 1)                                      # the second "and" of the line
    k = seg(t, a + .1, a + .5) - seg(t, a + 1.5, a + 1.9)
    with Frame(s, live=dict(extra=dict(on=99.))) as f:
        f.on("MAX", "idle", "hero", 1, over=lambda p: dict(emo="neutral" if t < a + .4 else "smile", look=(0., 0.), face_yaw=.04, motion_yaw=.10, mouth=.04,
             blink=1. if any(b < t < b + .13 for b in (1.0, a + 2.0)) else 0., reach={**p["reach"], "r": (.135 - .085 * k, -.36 - .155 * k)}))


CUTS.append(("c03_n10", [cut("castle_hall:night", "c03_ghost", (1230, 800, 1.62), "medium"), cut("living_room:night", "c03_psychic", (1290, 846, 2.05), "medium"),
                         cut("hospital_room:day", "c03_dentist", (1165, 850, 1.62), "medium"), cut("max_room:night", "c03_never_wrong", (1220, 700, 2.5), "close")],
             [("fake psychics", .22), ("and one", .35), ("he has", .50)]))


def episode(c, u):
    """frame of a PROVE IT video round the picture"""
    c.save()
    for x, y, a, b in ((60, 60, 1, 1), (1860, 60, -1, 1), (60, 1020, 1, -1), (1860, 1020, -1, -1)):
        q.line(c, [(x + 80 * a, y), (x, y), (x, y + 80 * b)], "ffffff", 9)
    q.oval(c, 118, 118, 17, 17, "ff3b30" if u % 1. < .6 else "6a2a2a")
    q.line(c, [(1560, 118), (1778, 118)], "18283c", 78); q.label(c, 1669, 118, 230, 44, "PROVE IT", "ffd98a")
    c.restore()


# ------------------------------------------------------------------ m1, n11  Fly. I'll wait.
MX, BNX, FY = 1085, 1345, 1110
CROWD9 = [("TOWN12", 845, 965, 1), ("TOWN7", 925, 905, 1), ("TOWN16", 1470, 940, -1), ("TOWN1", 1585, 1005, -1)]


def stool(c, x, y, m):
    top = y - .30 * m
    for a, b in ((-.15, -.20), (.15, .20), (-.07, -.08), (.07, .08)):
        q.line(c, [(x + a * m, top), (x + b * m, y)], "5a3520", .050 * m); q.line(c, [(x + a * m, top), (x + b * m, y)], "b9793f", .034 * m)
    q.line(c, [(x - .17 * m, y - .11 * m), (x + .17 * m, y - .11 * m)], "8a5a34", .022 * m)
    q.oval(c, x, top, .22 * m, .055 * m, "d9994f", "5a3520", .014 * m)


def max_sits(f, t, t0, side=None, over=None, lift=0.):
    """Max sits down on his stool from t0 on (big number: he stands); the seat is registered for the motion check"""
    s = f.s
    m = SL.ppm(s.stage, FY)
    top = FY - .30 * m
    f.watch("MAX", MX, 1)

    def go(c):
        import motionqa as mq
        stool(c, MX - 26, FY - lift, m)
        if t < t0:
            r = M.draw(c, "idle", "MAX", MX + 26, FY, t, 1, m / K.PPM, over=s._face("MAX", over))
        else:
            mq.seat(c, MX - 26 - .22 * m, MX - 26 + .22 * m, top)
            r = M.draw(c, "sit_down", "MAX", MX, FY, t - t0, 1, m / K.PPM, seat=(MX - 26, top), over=s._face("MAX", over))
        s.rigs["MAX"] = r
        q.costume(c, r, f.data, t)
        r["d"] = side or 1
    s.put(FY, go)


def watchers9(f, t, bored=False, gone=0):
    for i, (n, x, y, d) in enumerate(CROWD9):
        left = min(1., max(0., (2, 0, 3, 1).index(i) + 1 - gone * 1.) * 2.2)      # time lapse: one after the other melts away
        if left <= 0:
            continue
        f.on(n, ("yawn" if i == 1 else "idle") if bored else "idle", (x, y), d, t=t + .7 * i, over=dict(look=(.7 * d, .1), blink=0. if (t + i) % 2.7 > .13 else 1.) if not (bored and i == 1) else {})
        if left < 1:
            key, fn, *rest = f.s.q.items[-1]

            def faded(c, fn=fn, left=left):
                c.push_group(); fn(c); c.pop_group_to_source(); c.paint_with_alpha(left)
            f.s.q.items[-1] = (key, faded, *rest)


def c03_i_wait(s):
    """he puts a stool down: Fly. And sits."""
    t = s.u
    sit = min(w(s, "i'll", 2.6) - .30, s.length - 1.05)          # a short line: he must still be sitting at the end
    fly = w(s, "fly", 1.8)
    k = seg(t, fly - .12, fly + .10) * (1 - seg(t, sit - .25, sit))
    m = SL.ppm(s.stage, FY)
    h = K.height("MAX", m / K.PPM)
    down = seg(t, .12, .55)
    lift = .34 * m * (1 - down) * (t < .6)
    hold = 1 - seg(t, .55, .75)

    def acting(p):
        out = dict(emo="smile", look=(.8, 0.) if t > .5 else (-.4, .6), blink=0.)
        if t < sit:
            rr = {**p["reach"], "r": (.135 + .17 * k, -.36 - .30 * k)}
            if hold > 0:
                a_, b_ = p["reach"]["l"]
                aim = (-(52 + .14 * m) / h, max(-.62, min(-.30, -(.30 * m + lift) / h)))
                rr["l"] = (a_ + (aim[0] - a_) * hold, b_ + (aim[1] - b_) * hold)
            out["reach"] = rr
        return out
    with Frame(s, live=dict(extra=dict(clock=(8, 20)))) as f:
        watchers9(f, t)
        f.on("BEN", "idle", (BNX, FY), -1, over=dict(emo="surprise" if t > fly else "neutral", look=(-.7, 0.), blink=1. if fly + .5 < t < fly + .62 else 0.))
        max_sits(f, t, sit, lift=lift, over=acting)


def c03_forty(s):
    """forty minutes: only the clock and the mop move"""
    t = s.u
    run = seg(t, .15, 2.6)
    mins = 20 + 40 * run
    with Frame(s, live=dict(extra=dict(clock=(8 + mins / 60, mins % 60)))) as f:
        watchers9(f, t, run > .15, run / .16)
        f.on("BEN", "idle", (BNX, FY), -1, t=t, over=dict(emo="neutral" if run < .5 else "sad", look=(-.6, .1) if run < .4 else (0., .7)))
        max_sits(f, 9., 0., over=dict(emo="smile", look=(.7, 0.), blink=1. if t % 1.3 < .12 else 0.))

        def mop_(c, r):
            h = r["h"]
            (a, b), (u, v) = r["hands"]["r"], r["hands"]["l"]
            bx, by = r["x"] - .42 * h, CY - 3
            tx, ty = a + .12 * h, b - .28 * h
            q.line(c, [(tx, ty), (bx, by)], "5a3a20", .030 * h); q.line(c, [(tx, ty), (bx, by)], "e0b46a", .020 * h)
            for j in range(7):
                q.line(c, [(bx, by - 8), (bx + (j - 3) * .035 * h, by + 12)], "8f98a0", .020 * h); q.line(c, [(bx, by - 8), (bx + (j - 3) * .035 * h, by + 12)], "f0ece0", .014 * h)
            for x, y in ((a, b), (u, v)):
                q.oval(c, x, y, .028 * h, .028 * h, K.spec("CARETAKER")["skin"], "5b3a26", .004 * h)
        x0, CY = 1735, 1040
        m = SL.ppm(s.stage, CY)
        hh = K.height("CARETAKER", m / K.PPM)
        g = M.pose("walk", t, -1, "CARETAKER")
        x = x0 + g["travel"] * hh

        def cleaner(c):
            p = dict(g); p.pop("elbows", None)
            sw = .03 * math.sin(6 * t)
            p["reach"] = {"l": (-.20 + sw, -.43), "r": (-.05 + sw, -.56)}
            r = M.draw(c, "walk", "CARETAKER", x, CY, t, -1, m / K.PPM, p={**p, "travel": 0.}, travel=False, over=dict(emo="neutral", look=(-.5, .6)))
            r["x"] = x
            s.rigs["CARETAKER"] = r
            mop_(c, r)
        s.put(CY, cleaner)


def c03_on_the_ground(s):
    """he tries: a small hop. And he is down again."""
    t = s.u
    up, air = .22, .34
    k = min(1., max(0., (t - up) / air))
    hop = 14 * 4 * k * (1 - k)
    dip = 9 * (seg(t, .06, up) - seg(t, up, up + .06)) + 9 * (seg(t, up + air, up + air + .05) - seg(t, up + air + .08, up + air + .3))
    with Frame(s, live=dict(extra=dict(clock=(9, 0)))) as f:
        max_sits(f, 9., 0., over=dict(emo="smile"))

        def floor(c):
            c.save(); c.translate(BNX, FY - 1); c.scale(1, .13); c.set_source_rgba(.28, .20, .16, .24); c.arc(0, 0, 50 - .7 * hop, 0, math.tau); c.fill(); c.restore()
            v = (t - up - air) / .28
            if 0 < v < 1:
                for d in (-1, 1):
                    for j in (0, 1):
                        a = .25 + .55 * j
                        q.line(c, [(BNX + d * (44 + 16 * v) * math.cos(a), FY - 2 - 22 * j - 8 * v), (BNX + d * (56 + 26 * v) * math.cos(a), FY - 7 - 30 * j - 13 * v)], "8a7660", 4 * (1 - v))
        s.put(FY - 1, floor)
        f.on("BEN", "idle", (BNX, FY - hop), -1, over=lambda p: dict(emo="sad", no_shadow=True, root_y=.0016 * dip * 2))


CUTS.append(("c03_m1", [cut(H_, "c03_i_wait", (1215, 925, 2.05), "medium", True)]))
CUTS.append(("c03_n11", [cut(H_, "c03_forty", (1205, 712, 1.17), "wide"), cut(H_, "c03_on_the_ground", (1300, 1062, 5.4), "close")], [("on the", .75)]))


# ------------------------------------------------------------------ n12  six small eyes
def c03_ladder(s):
    """Max screws a small black eye to a lamp post. The town sleeps."""
    t = s.u
    a = w(s, "he", 3.1)
    px, zz = -3.3, 6.45
    x, y = st(px, zz)
    near = 27                                                    # he stands this much closer to the post
    m = 1250 / zz
    foot = y - .95 * m
    with Frame(s, live=dict(extra=dict(clock=(23 % 12, 40), dark=.93))) as f:
        ex, ey = x + 20, foot - 1.22 * m

        def ladder(c):
            for d in (-1, 1):
                for ww, col in ((.075, "5a3a20"), (.052, "d9a441")):
                    q.line(c, [(x - near + 126 + d * 34 + 46, y + 20), (x - near + 108 + d * 30 - 24, foot - 1.0 * m)], col, ww * m)
            for j in range(8):
                u = j / 7.5
                xx, yy = x - near + 172 - 88 * u, y + 20 - (y + 20 - foot + 1.0 * m) * u - 14
                q.line(c, [(xx - 34, yy), (xx + 34, yy)], "5a3a20", .055 * m); q.line(c, [(xx - 34, yy), (xx + 34, yy)], "d9a441", .036 * m)
        s.put(1030, ladder)
        lit = t > a - .5

        def eye(c):
            q.line(c, [(x - 13, ey + 17), (x + 20, ey + 17)], "1b222b", 17)
            OB.mini_cam(c, ex + 14, ey + 17, m * 1.35, on=lit)
        s.put(1032, eye)
        t0 = w(s, "cameras", 1.6)

        def others(c):                                           # all over town: one red light after the other
            for j, (a_, b_, k_) in enumerate(((1118, 640, .85), (834, 556, 1.2), (985, 560, .95), (600, 520, 1.25), (330, 742, 1.35))):
                v = t - t0 - .30 * j
                if v > 0:
                    OB.mini_cam(c, a_, b_, m * k_ * 1.15 * (1 + .5 * max(0., 1 - v / .18)), on=True)
                    g = cairo.RadialGradient(a_ - 6, b_ - 10, 1, a_ - 6, b_ - 10, 58)
                    al = .75 * min(1., v / .1) * (.75 + .25 * math.sin(5 * t + j))
                    g.add_color_stop_rgba(0, 1, .2, .14, al); g.add_color_stop_rgba(.3, 1, .14, .10, .3 * al); g.add_color_stop_rgba(1, 1, .1, .05, 0)
                    c.save(); c.set_operator(cairo.OPERATOR_SCREEN); c.set_source(g); c.arc(a_ - 6, b_ - 10, 58, 0, math.tau); c.fill(); c.restore()
        s.put(990, others)
        turn = 0. if t < a else 1.

        def driver(c, r):
            u, v = r["hands"]["l"]
            wob = 3 * math.sin(22 * t) * (t < a - .7)
            q.line(c, [(u, v), (u - 36, v - 2 + wob)], "20242e", 6); q.line(c, [(u, v), (u - 36, v - 2 + wob)], "c8d0d6", 3); q.line(c, [(u + 14, v), (u - 6, v)], "e0503c", 13)
        flyer(f, x - near + 158, foot + .22 * m, m, 1034, "idle", who="MAX", d=-1, air=False, after=driver, touch=dict(l=(ex + 56 + 5 * math.sin(9 * t) * (t < a - .5), ey + 8 + 6 * math.cos(9 * t) * (t < a - .5)), r=(x - near + 104, foot - .42 * m)),
              over=dict(emo="focused" if t < a else "neutral", blink=0., look=(-.8, -.1) if t < a else (.5, .5), face_yaw=-.6 if t < a else .35, no_shadow=True))


def c03_six(s):
    """six dark screens wake up one by one"""
    t = s.u
    n = max(.16, (s.length - .5) / 6.5)
    with Frame(s, live=dict(extra=dict(on=[.12 + n * j for j in range(6)], rec=(1, 2, 3, 4, 5, 6)))) as f:
        s.seat("MAX", "sofa", "desk", d=1, wear=dict(view="back"), over=dict(face_yaw=.30 * math.sin(2 * t)))


CUTS.append(("c03_n12", [cut(S_, "c03_ladder", (720, 670, 2.0), "full"), cut("max_room:night", "c03_six", (1080, 600, 1.55), "wide")], [("he doesn't", .64)]))


def ginger_eye(c, u):
    """the eye of the ginger cat; in it Ben, caught"""
    u += .045                                                    # at 0 the insert is still see-through: the set behind it flashed for one frame
    def caught(ctx, r):
        M.draw(ctx, "hover", "BEN", 0, .80 * r, u, 1, 1.6 * r / K.height("BEN"), travel=False, over=q.face("BEN", dict(emo="shock", blink=0., look=(0., 0.), face_yaw=0., motion_yaw=0., reach={"l": (-.27, -.62), "r": (.27, -.62)})))
    c.save(); FX.eye_insert(c, 0, 0, u, kind="cat", inside=caught); c.restore()
    k = min(1., max(0., u / .28)); k = k * k * (3 - 2 * k)       # same lid as in FX.eye_insert: everything outside it is fur
    cx, cy, R = 960, 1080 * .53, 1080 * .34
    W, H = R * 1.75, R * 1.05
    up, lo = H * k, H * (.55 + .45 * k) * (.25 + .75 * k)
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.rectangle(0, 0, 1920, 1080)
    c.move_to(cx - W, cy + H * .12); c.curve_to(cx - W * .55, cy - up * 1.28, cx + W * .45, cy - up * 1.38, cx + W, cy - H * .02)
    c.curve_to(cx + W * .5, cy + lo * 1.12, cx - W * .45, cy + lo * 1.18, cx - W, cy + H * .12); c.close_path(); c.clip()
    c.set_operator(cairo.OPERATOR_HSL_COLOR); K._rgb(c, "e8953f"); c.paint()
    c.restore()


def overlay(c, shot, u, t, camera):
    q.overlay(c, shot, u, t, camera)
    if shot.action == "c03_cat_eye":
        ginger_eye(c, u)
    if shot.action in ("c03_ghost", "c03_psychic", "c03_dentist"):
        episode(c, u)


STILL = {"c03_i_wait", "c03_forty", "c03_on_the_ground", "c03_ladder", "c03_kit", "c03_small_umbrella", "c03_big_umbrella", "c03_choc", "c03_plate_out", "c03_channel", "c03_ghost", "c03_psychic", "c03_dentist", "c03_not_you"}


def move(k, shot, u):
    """no sideways drift where the drift would push somebody out of the picture"""
    if shot.action == "c03_channel":                             # the page stays whole
        return dict(k, cx=shot.camera[0], cy=shot.camera[1], z=shot.camera[2] * (1 + .006 * u))
    return dict(k, cx=shot.camera[0]) if shot.action in STILL else k
