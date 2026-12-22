"""hall: the school hall. hall = from the back rows to the stage; +mic = on the stage, close; +rows = from the stage to 400 pupils; +air = over their heads.
Pupils have states: open shut one laugh flap clap gasp relax bored; extra eyes = a state or cues [(0, "open"), (1.2, "shut")]."""
from collections import OrderedDict

from nl_places_core import *
from nl_places_core import _RAW

STATE = dict(open="watch", shut="eyes_shut", one="one", laugh="laugh", flap="flap", clap="clap", gasp="gasp", relax="smile", bored="bored", cheer="cheer", up="look_up")
RED, WOOD, SEATC = "b63f3c", "c48a5c", "2f7f86"
_SPR, _SPR_MB = OrderedDict(), [0.]


# ------------------------------------------------------------------ pupils
def peek(c, fn, side=1):
    """One eye open: fn(blink) draws the person and returns the rig. side = 1: the eye on the right of the picture is open."""
    r = fn(1.)
    x, y, k = r["head"][:3]
    c.save(); c.rectangle(x if side > 0 else x - 2 * k, y - 1.1 * k, 2 * k, 1.75 * k); c.clip()
    fn(0.)
    c.restore()
    return r


def _pic(who, state, i, back, px):
    key = who, state, i, back, px
    q = _SPR.get(key)
    if q:
        _SPR.move_to_end(key)
        return q
    w, h = int(px * 1.3) + 4, int(px * 1.36) + 4
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(sf)
    st = "watch" if state == "one" else state
    n = A.STATES[st][3]
    p = dict(A._member_pose(who, st, i / n, True), no_shadow=True, _cape=False)
    mq = C._mq()
    rec = getattr(mq, "_rec", None) if mq else None
    if rec is not None:
        mq._rec = None
    try:
        def go(blink=None):
            q = dict(p) if blink is None else dict(p, blink=blink)
            return C.draw(c, who, w / 2, h - .10 * px, q, i / n, px / C.height(who, 1.), view="back" if back else "front")
        if state == "one" and not back:
            peek(c, go)
        else:
            go(1. if st == "watch" and i == n - 1 else None)
    finally:
        if rec is not None:
            mq._rec = rec
    sf.flush()
    q = _SPR[key] = (sf, w / 2, h - .10 * px)
    _SPR_MB[0] += w * h * 4e-6
    while _SPR_MB[0] > 110:
        _, (o, *_r) = _SPR.popitem(last=False)
        _SPR_MB[0] -= o.get_width() * o.get_height() * 4e-6
    return q


POOL = 44


@lru_cache(maxsize=2)
def pool(seed=3):
    """Seeded 2:1:1 skin mix, with independent hair and clothing colours."""
    n = POOL
    rng = random.Random(seed)
    bases = C.crowd(n, seed + 5, ("teen", "teen", "kid"))
    def deck(palette):
        cards = (list(palette) * (n // len(palette) + 1))[:n]
        rng.shuffle(cards)
        return cards

    tones = deck(("ffe4cb", "ffdab8", "df9e70", "a46547"))
    hair = deck(("201925", "f1c66b", "ad4027", "42302b", "17151e", "bcb6bb", "dc773b", "72432a"))
    tops = deck(("be4b48", "e9aa38", "699447", "92538b", "308267", "e27344",
                 "793a55", "a8b846", "604368", "e58b97", "85613d", "c74667"))
    people = []
    for i, base in enumerate(bases):
        name = f"NLHALL_{seed}_{n}_{i}"
        people.append(C.add(name, base, top=tops[i], skin=tones[i], hair_col=hair[i]))
    return people


def cue(state, t, lag):
    """state now: a name, or cues [(second, name)], everybody with his own reaction time"""
    if isinstance(state, str):
        return state
    s = state[0][1]
    for a, n in state:
        if t >= a + lag:
            s = n
    return s


def pupil(c, who, state, x, y, h, clock, back=False, lean=0.):
    """one seated pupil: feet at (x, y), h = px height standing. lean = shear of the upper body (wind)."""
    st = STATE.get(state, state)
    hz, n = A.STATES["watch" if st == "one" else st][2:]
    if back and st in ("eyes_shut", "one", "smile", "watch"):
        st, i = "watch", 0
    else:
        i = int(clock * hz * n) % n
        if st in ("watch", "eyes_shut", "smile", "bored", "look_up", "one") and i != n - 1:
            i -= i % 3                                             # calm states: three pictures are enough, the first frame builds faster
    px = 260 if h > 150 else 130
    sf, ax, ay = _pic(who, st, i, back, px)
    s = h / px
    c.save(); c.translate(x, y)
    if lean:
        c.transform(cairo.Matrix(1, 0, -lean, 1, 0, 0))
    c.scale(s, s); c.set_source_surface(sf, -ax, -ay); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()


class Rows:
    """seats of the hall through a camera: z0.. step dz, n rows, aisle in the middle"""
    def __init__(self, cam, z0, dz, n, half, step=.68, aisle=.95, seed=3, back=False, skip=(), hm=1.55):
        rng = random.Random(seed)
        self.cam, self.dz, self.back, self.rows = cam, dz, back, []

        def deal():                                                # a shuffled deck: nobody sits beside his double
            if not deck:
                deck.extend(range(POOL)); rng.shuffle(deck)
            return deck.pop()
        deck = []
        for r in range(n):
            q, x = [], aisle + step / 2
            while x < half:
                q += [x, -x]
                x += step
            self.rows.append((z0 + r * dz, [dict(x=a, who=deal(), off=rng.random() * 9, lag=.05 + .75 * rng.random(), k=rng.uniform(.95, 1.05), rare=rng.random(),
                                                 id=(r, j)) for j, a in enumerate(q)]))
        self.skip, self.hm = set(skip), hm
        self.count = sum(len(q) for _, q in self.rows)

    def spot(self, r, j):
        z, q = self.rows[r]
        x, y = self.cam.pt(q[j]["x"], 0, z)
        return x, y, self.cam.pz(z)

    def draw(self, c, t, eyes="open", chairs=None, travel=0., wind=None, few=None, behind=(), z_min=.0):
        """far to near. few = (state, share): that share of the pupils does something else (smiles, laughs first).
        wind = (x, strength): hair and shoulders lean away under Ben. behind = [(z, fn)] painted between the rows."""
        names, cam = pool(), self.cam
        n, span = len(self.rows), len(self.rows) * self.dz
        order = []
        for r, (z, q) in enumerate(self.rows):
            zz = z - travel % span
            if zz < self.rows[0][0] - .5 * self.dz:
                zz += span
            if zz > z_min:
                order.append((zz, r, q))
        items = [(z, 0, r, q) for z, r, q in order] + [(z, 1, 0, fn) for z, fn in behind]
        for z, kind, r, q in sorted(items, key=lambda a: -a[0]):
            if kind:
                q(c)
                continue
            p, y = cam.pz(z), cam.zy(z)
            if y - 1.4 * p > H + 60:
                continue
            for s in q:
                x = cam.vx + s["x"] * p
                if not -160 < x < W + 160:
                    continue
                if chairs and not self.back:
                    chairs(c, x, y, p, False)
                if s["id"] not in self.skip:
                    st = cue(eyes, t, s["lag"])
                    if few and s["rare"] < few[1] and not (st == "shut" and few[0] != "one"):       # shut stays shut: Ben may be in the air
                        st = few[0]
                    elif st in ("laugh", "clap", "flap") and s["rare"] < .12:
                        st = "relax" if st != "laugh" else "open"
                    lean = 0.
                    if wind:
                        d = math.exp(-((x - wind[0]) / 330) ** 2)
                        lean = wind[1] * d * (.10 + .05 * sin(t * 11 + s["off"] * 3)) * (1 if x > wind[0] else -1)
                    lean += .008 * sin(t * 1.3 + s["off"])
                    pupil(c, names[s["who"]], st, x, y, self.hm * s["k"] * p, t + s["off"], self.back, lean)
                if chairs and self.back:
                    chairs(c, x, y, p, True)


@lru_cache(maxsize=4)
def _chair_pic(tod, back):
    """chair 160 px a metre; back=True: we see the back of the backrest"""
    def fn(c):
        with graded(hour("nl_hall", tod)):
            for d in (-1, 1):
                line(c, ((60 + d * 34, 130 - 40), (60 + d * 40, 128)), "5a6a72", 7)
            if back:
                box(c, 18, 18, 84, 62, SEATC, 12, 3); box(c, 34, 30, 52, 9, S.lt(SEATC, .25), 4, 0)
                for d in (-1, 1):
                    line(c, ((60 + d * 32, 78), (60 + d * 34, 128)), "5a6a72", 7)
            else:
                box(c, 20, 10, 80, 58, SEATC, 12, 3)
                poly(c, [(20, 74), (100, 74), (108, 94), (12, 94)], S.lt(SEATC, .14), 3)
                box(c, 12, 92, 96, 9, S.dk(SEATC, .2), 3, 2)
    return surf(120, 134, fn)


def chairs_of(tod):
    def put(c, x, y, p, back):
        s = p / 160
        c.save(); c.translate(x - 60 * s, y - 130 * s); c.scale(s, s); c.set_source_surface(_chair_pic(tod, back), 0, 0); c.paint(); c.restore()
    return put


# ------------------------------------------------------------------ the room
QH = Cam(500, 2.7, 1250)                                           # from the back
QM = Cam(620, 1.7, 1250)                                           # on the stage, metres above the stage floor
QW = Cam(400, 2.9, 1150)                                           # from the stage to the seats
QO = Cam(-260, 6.6, 1250)                                          # over the heads
BACKS = Rows(QH, 3.55, 1.0, 6, 8, back=True, seed=8)
FACES = Rows(QW, 5.0, .82, 15, 9.2, seed=3, skip=[(0, 2), (1, 1)])                 # (0, 2) = Max's chair in row one, (1, 1) free for a lead
OVER = Rows(QO, 5.2, .95, 15, 11, step=.74, seed=3)
ZS = 11.0                                                          # stage front in QH


def curtain(c, x0, x1, y0, y1, n, col=RED, gather=0.):
    """velvet folds; gather > 0: tied back to the left (1) or right (-1)"""
    w = (x1 - x0) / n
    rect(c, x0, y0, x1 - x0, y1 - y0, col)
    for k in range(n):
        x = x0 + k * w
        g = cairo.LinearGradient(x, 0, x + w, 0)
        for u, q in ((0, S.dk(col, .30)), (.35, S.lt(col, .10)), (.65, col), (1, S.dk(col, .30))):
            g.add_color_stop_rgb(u, *I.C(q))
        c.rectangle(x, y0, w + .6, y1 - y0); c.set_source(g); c.fill()
    rect(c, x0, y1 - 26, x1 - x0, 14, GOLD, .9)
    line(c, ((x0, y0), (x0, y1)), S.dk(col, .45), 3); line(c, ((x1, y0), (x1, y1)), S.dk(col, .45), 3)


def valance(c, x0, x1, y, h, n):
    for k in range(n):
        a, b = x0 + (x1 - x0) * k / n, x0 + (x1 - x0) * (k + 1) / n
        c.new_path(); c.move_to(a, y); c.line_to(b, y); c.line_to(b, y + h * .55); c.curve_to(b - (b - a) * .2, y + h * 1.12, a + (b - a) * .2, y + h * 1.12, a, y + h * .55); c.close_path()
        S.fin(c, S.lt(RED, .05), 3)
        c.new_path(); c.move_to(b, y + h * .55); c.curve_to(b - (b - a) * .2, y + h * 1.12, a + (b - a) * .2, y + h * 1.12, a, y + h * .55)
        c.set_source_rgb(*I.C(GOLD)); c.set_line_width(max(4, h * .07)); c.stroke()


def banner(c, x, y, w, h, words="TEST"):
    for d in (-1, 1):
        line(c, ((x + d * w / 2, y), (x + d * w * .56, y - h * .8)), "e8d5ae", 4)
    poly(c, [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x, y + h * 1.07), (x - w / 2, y + h)], "fff6dc", 4)
    line(c, ((x - w * .47, y + h * .1), (x + w * .47, y + h * .1)), TEAL, 5); line(c, ((x - w * .47, y + h * .88), (x + w * .47, y + h * .88)), TEAL, 5)
    R.fit(c, words, x, y + h * .72, w * .84, h * .66, "c8604a")


def mic(c, x, y, m, h=1.18):
    line(c, ((x - .2 * m, y), (x + .2 * m, y)), NAVY, .05 * m); oval(c, x, y - .01 * m, .2 * m, .05 * m, NAVY, 2)
    line(c, ((x, y - .02 * m), (x, y - h * m)), "5a6a72", max(3, .03 * m))
    c.save(); c.translate(x, y - h * m); c.rotate(-.35); box(c, -.028 * m, -.12 * m, .056 * m, .16 * m, NAVY, .02 * m, 2)
    oval(c, 0, -.14 * m, .046 * m, .055 * m, "aab6bb", 2); c.restore()


_V = dict(stage=(1200, 600, 1300), hall=(1200, 700, 2300))


@place("hall", QH, dict(hero=(0, 9.6), aisle=(0, 7), aisle_near=(0, 4.2), left=(-5.4, 10.1), right=(5.4, 10.1), stairs=(-3.2, 10.2)), [box_floor(7.4, 3, 10.6)], room=True, bare=("mic", "rows", "air"),
       views=_V, note="From the back rows. NP.at: mic, piano, stage_l, stage_r (on the stage), fly, fly2 (in the air). Layers banner (TEST, on), mic (on). "
                      "extra: eyes (only laugh / flap / clap show from behind), audience=False empties the chairs. +mic +rows +air = the other three views.")
def hall(L, c, tod):
    """School hall: stage with red curtains and piano, banner TEST, 400 seats, pupils with eyes open / shut / one eye / laughing / flapping."""
    P = QH.pt
    R.hall_room(L, 17, 17, 7.2, "f6e6c6", floor=("cf9a69", "bd8657"), kind="wood", dado=(1.1, "b9d2c2"), beams=False, lights="panel", nl=(3, 3), ceil_col="fbf4e4")
    m = L.ctx["mid"]
    for xs in (-1, 1):                                             # tall windows in the side walls
        for z in (6.2, 9.4, 12.6):
            K.sidequad(m, xs * 8.48, z - .1, z + 1.9, 1.5, 5.5, CREAM, 3)
            K.sidequad(m, xs * 8.47, z, z + 1.8, 1.6, 5.4, "a6d8ec" if tod in ("day", "sunrise") else ("ffb98a" if tod == "dusk" else "1a3a50"), 2.4)
            K.sidequad(m, xs * 8.46, z + .86, z + .94, 1.6, 5.4, CREAM, 0); K.sidequad(m, xs * 8.46, z, z + 1.8, 3.4, 3.5, CREAM, 0)
            for u in (.2, .5):
                poly(m, [P(xs * 8.45, 1.8 + u * 5, z + .15), P(xs * 8.45, 2.3 + u * 5, z + .15), P(xs * 8.45, 1.75 + u * 5, z + .75), P(xs * 8.45, 1.65 + u * 5, z + .75)], WHITE, 0, .4, out=False)
    # wall round the stage
    K.quad(m, -8.5, 8.5, 0, 7.2, 11.6, "f3dfb9", 3)
    K.quad(m, -5.9, 5.9, 1.0, 5.95, 11.58, "8a5236", 4)
    K.quad(m, -5.65, 5.65, 1.0, 5.7, 11.57, "5a2a36", 3)
    x0, y0 = P(-5.65, 5.7, 11.55); x1, y1 = P(5.65, 1.0, 11.55)
    curtain(m, x0, x1, y0, y1, 26, S.dk(RED, .28))
    for d in (-1, 1):                                              # wall lamps, crest
        x, y = P(d * 7.1, 3.6, 11.5)
        box(m, x - 34, y - 46, 68, 92, "8a5236", 8, 3); box(m, x - 24, y - 36, 48, 72, "3f8a86", 6, 2); R.star(m, x, y, 18, GOLD)
        K.door(m, d * 7.1, 11.56, 1.15, 2.15, TEAL, CREAM)
    K.box3(m, -6.2, 6.2, ZS, 11.6, 0, 1.0, "a8673f", top="d9a577")
    for k in range(13):
        K.quad(m, -6.1 + k * .95, -5.25 + k * .95, .12, .84, ZS - .01, "b97a4c", 2)
    for k in range(4):                                             # steps to the stage
        K.box3(m, -4.2 + 0, -2.6, ZS - .28 * (4 - k), ZS - .28 * (3 - k), 0, .25 * (k + 1) - .02, "b97a4c", top="e2b184")
    f = L.layer("drapes")
    a, b = P(-5.75, 5.75, 11.0), P(-4.15, 1.0, 11.0)
    curtain(f, a[0], b[0], a[1], b[1], 7)
    a2, b2 = P(4.15, 5.75, 11.0), P(5.75, 1.0, 11.0)
    curtain(f, a2[0], b2[0], a2[1], b2[1], 7)
    valance(f, a[0], b2[0], a[1] - 12, 92, 9)
    R.LAYER_Z.setdefault("nl_hall", {})["drapes"] = 800
    g = L.layer("banner")
    x, y = P(0, 5.0, 11.4)
    banner(g, x, y, 560, 112)
    R.LAYER_Z["nl_hall"]["banner"] = 640
    g = L.layer("mic")
    x, y = P(0, 1.0, 11.15)
    mic(g, x, y, QH.pz(11.15))
    R.LAYER_Z["nl_hall"]["mic"] = 700
    poly(m, [P(-.9, 0, 10.9), P(.9, 0, 10.9), P(.9, 0, 2.4), P(-.9, 0, 2.4)], RED, 2.4)
    for d in (-.78, .78):
        line(m, (P(d, 0, 10.9), P(d, 0, 2.4)), GOLD, 5)


def _stage_at(xm, z):
    x, y = QH.pt(xm, 1.0, z)
    return x, y, QH.pz(z)


HIGH["nl_hall"] = dict(mic=_stage_at(-.42, 11.3), mic_r=_stage_at(.6, 11.3), piano=_stage_at(2.75, 11.35), stage_l=_stage_at(-3, 11.3), stage_r=_stage_at(3.9, 11.3), fly=(1240, 520, 190),
                       fly2=(1500, 430, 230))


@live("hall", 690)
def stage_piano(c, t, o):
    x, y, p = _stage_at(2.75, 11.45)
    OB.piano(c, x, y, p * 1.1, open_=o.get("lid", 0.))


@live("hall", 805)
def back_rows(c, t, o):
    if o.get("audience", True):
        BACKS.draw(c, t, o.get("eyes", "open"), chairs_of(o["tod"]), few=o.get("few"))
    else:
        put = chairs_of(o["tod"])
        for z, q in BACKS.rows[::-1]:
            for s in q:
                put(c, QH.vx + s["x"] * QH.pz(z), QH.zy(z), QH.pz(z), True)


# ------------------------------------------------------------------ +mic
R.register("nl_hall+mic", QM, dict(hero=(-.55, 6.0), other=(.75, 6.0), rosie=(-1.75, 6.1), left=(-3.3, 6.2), piano=(2.2, 6.1), right=(4.3, 6.0), front=(0, 5.0), exit_l=(-8, 6), exit_r=(8, 6)),
           [box_floor(5.8, 4.4, 8)], [("piano", 2.0, 3.8, 6.7, 7.3)], dict(stool=(2.9, 6.25, 1, .46)),
           framings=dict(mic=(1130, 800, 900), two=(1200, 800, 1250), piano=(1790, 820, 1000), knees=(1090, 930, 520), full=(1200, 700, 2000)),
           note="On the stage. Mic stand at x 1200, y 985; props.mic = the head of the microphone. extra: lid 0..1 = piano lid, heads=False hides the front row. land = on the piano.")
S.MARKS["nl_hall+mic"]["props"].update(mic=(1213, round(QM.zy(6.15) - 1.32 * QM.pz(6.15))), keys=(QM.P2(2.9, .7, 6.7)))
HIGH["nl_hall+mic"] = dict(land=(QM.pt(2.9, 1.16, 6.9)[0], QM.pt(2.9, 1.16, 6.9)[1], QM.pz(6.8)), fly=(1200, 560, 190), hover=(1090, QM.zy(6.0) - 70, QM.pz(6.0)))


def _mic_plate(tod):
    def fn(c):
        P = QM.pt
        with graded(hour("nl_hall", tod)):
            x0, y0 = P(-9, 4.6, 8.4); x1, y1 = P(9, 0, 8.4)
            curtain(c, x0, x1, -10, y1, 22, S.dk(RED, .22))
            rect(c, -5, y1, W + 10, H, "c98f62")
            for z in (8.2, 7.6, 7.0, 6.4, 5.9, 5.4, 4.95, 4.55):
                line(c, ((0, QM.zy(z)), (W, QM.zy(z))), "a8714a", 2.4)
            rng = random.Random(2)
            zz = [8.4, 8.2, 7.6, 7.0, 6.4, 5.9, 5.4, 4.95, 4.55, 4.3]
            for a, b in zip(zz, zz[1:]):
                for _ in range(7):
                    x = rng.uniform(-6, 6)
                    line(c, (P(x, 0, a), P(x, 0, b)), "a8714a", 2.2)
                if rng.random() < .8:
                    x = rng.uniform(-5, 4)
                    poly(c, [P(x, 0, a), P(x + 1.7, 0, a), P(x + 1.7, 0, b), P(x, 0, b)], "d39d70", 0, .8, out=False)
            with lit():
                c.save(); c.translate(1200, QM.zy(6.0)); c.scale(1, .2); g = cairo.RadialGradient(0, 0, 40, 0, 0, 560)
                g.add_color_stop_rgba(0, 1, .95, .75, .5); g.add_color_stop_rgba(.8, 1, .95, .75, .26); g.add_color_stop_rgba(1, 1, .95, .75, 0)
                c.arc(0, 0, 560, 0, tau); c.set_source(g); c.fill(); c.restore()
            for d in (-1, 1):
                q = P(d * 5.9, 0, 5.3)
                curtain(c, min(q[0], q[0] - d * 330), max(q[0], q[0] - d * 330), -10, q[1], 6)
            valance(c, -40, 2440, -20, 150, 8)
    return surf(W, H, fn)


def _mic_edge(tod):
    """edge of the stage and the dark hall floor before it"""
    def fn(c):
        with graded(hour("nl_hall", tod)):
            y = QM.zy(4.3)
            rect(c, -5, y, W + 10, H - y + 10, "8a5236"); rect(c, -5, y, W + 10, 16, "e2b184"); line(c, ((0, y), (W, y)), "6f4028", 3)
            for k in range(13):
                box(c, -40 + k * 200, y + 38, 170, 240, "9c6240", 6, 3)
    return surf(W, H, fn)


@live("hall", 5, "mic")
def mic_plate(c, t, o):
    c.set_source_surface(cached(_mic_plate, o["tod"]), 0, 0); c.paint()
    if o["flags"].get("banner", True) and "banner" not in o.get("hide", ()):
        banner(c, 1200, 250 + 3 * sin(t * 1.1), 760, 150, o.get("words", "TEST"))


@live("hall", QM.zy(6.9), "mic")
def mic_piano(c, t, o):
    x, y = QM.pt(2.9, 0, 6.9)
    S.shadow(c, x, y, 190, .3)
    OB.piano(c, x, y, QM.pz(6.9) * 1.05, open_=o.get("lid", 0.))
    x, y = QM.pt(2.9, 0, 6.35)
    p = QM.pz(6.35)
    S.shadow(c, x, y, .4 * p, .25)
    for d in (-1, 1):
        line(c, ((x + d * .14 * p, y - .42 * p), (x + d * .2 * p, y)), "462e31", .06 * p)
    box(c, x - .27 * p, y - .46 * p, .54 * p, .1 * p, "3f8a86", 6, 2.6)


@live("hall", QM.zy(6.2), "mic")
def mic_stand(c, t, o):
    if o["flags"].get("mic", True):
        x, y = 1200, QM.zy(6.15)
        shake = o.get("shake", 0) * 5 * sin(t * 31)
        c.new_path(); c.move_to(x + 20, y); c.curve_to(x + 160, y + 26 + shake, x + 330, y - 22 - shake, x + 560, y + 14); c.set_source_rgb(*I.C(NAVY)); c.set_line_width(7); c.stroke()
        mic(c, x, y, QM.pz(6.15), o.get("mic_h", 1.18))      # extra mic_h: height of the stand in metres


@live("hall", QM.zy(4.3), "mic")
def mic_front(c, t, o):
    c.set_source_surface(cached(_mic_edge, o["tod"]), 0, 0); c.paint()
    if o.get("heads", True):                                       # heads of the first row
        for k in range(9):
            s = random.Random(k)
            pupil(c, pool()[(k * 5 + 2) % POOL], cue(o.get("eyes", "open"), t, .1 + .5 * s.random()), 90 + k * 280 + s.uniform(-30, 30), 1530 + s.uniform(-14, 14), 520, t + k, True, .01 * sin(t + k))


# ------------------------------------------------------------------ +rows and +air
R.register("nl_hall+rows", QW, dict(hero=(0, 4.2), aisle=(0, 7), aisle_far=(0, 13), left=(-3, 4.1), right=(3, 4.1), door=(0, 17)), [box_floor(8.5, 3.6, 4.5), [(-.7, 17.5), (.7, 17.5), (.7, 4), (-.7, 4)]],
           seats=dict(max=(FACES.rows[0][1][2]["x"], 5.0, 1), lead=(FACES.rows[1][1][1]["x"], 5.82, 1)),
           framings=dict(front=(1500, 820, 1000), max=(QW.pt(FACES.rows[0][1][2]["x"], 0, 5)[0], 860, 700), crowd=(1200, 760, 1700)),
           note="From the stage to the pupils. Chairs free for leads: NP.sit seat max (row one) and lead (row two). extra: eyes = state or cues, few = (state, share); while eyes is shut only few=(\"one\", share) can break it. "
                "tea lady: mark door. The portrait she covers: extra covered=0..1.")
R.register("nl_hall+air", QO, dict(hero=(0, 8)), [box_floor(9, 5, 17)], framings=dict(follow=(1200, 640, 1500), low=(1200, 760, 1100)),
           note="Over the heads. extra: travel = metres flown towards us (number or function of t), wind = (x, strength) under Ben, eyes, few. NP.at fly = Ben; paint his shadow with NP.hall_shadow.")
HIGH["nl_hall+rows"] = dict(fly=(1200, 420, 170), fly_far=(1000, 330, 110), fly_near=(1420, 560, 260))
HIGH["nl_hall+air"] = dict(fly=(1200, 560, 230), fly_l=(850, 620, 230), fly_r=(1560, 500, 230))


def hall_shadow(c, x, y, w=150):
    with lit():
        c.save(); c.translate(x, y); c.scale(1, .3); halo(c, 0, 0, w, w, "1a2230", .5); c.restore()


def _rows_plate(tod):
    def fn(c):
        P = QW.pt
        with graded(hour("nl_hall", tod)):
            hw, zb, top = 9.6, 18.6, 7.0
            a, b = P(-hw, top, zb), P(hw, 0, zb)
            rect(c, -5, -5, W + 10, H + 10, "fbf4e4")
            for k in range(-4, 5):
                line(c, (P(k * 2.3, top, zb), P(k * 2.3, top, 3)), "e6d9bd", 3)
            for z in (16, 13, 10.5, 8.4, 6.8, 5.6):
                line(c, (P(-hw, top, z), P(hw, top, z)), "e6d9bd", 3)
            for d in (-1, 1):                                      # side walls with tall windows
                poly(c, [P(d * hw, top, zb), P(d * hw, 0, zb), P(d * hw, 0, 3), P(d * hw, top, 3)], "f0dcb4" if d < 0 else "f4e2be", 3)
                poly(c, [P(d * hw, 1.1, zb), P(d * hw, 0, zb), P(d * hw, 0, 3), P(d * hw, 1.1, 3)], "a9c6b6", 2)
                for z in (15.6, 12.7, 9.8, 6.9):
                    q = lambda h0, h1, z0, z1, off=0.: [P(d * (hw - off), h0, z0), P(d * (hw - off), h1, z0), P(d * (hw - off), h1, z1), P(d * (hw - off), h0, z1)]
                    poly(c, q(1.5, 5.8, z - .12, z + 1.9), CREAM, 3)
                    glass = "a6d8ec" if tod in ("day", "sunrise") else ("ffb98a" if tod == "dusk" else "1a3a50")
                    poly(c, q(1.6, 5.7, z, z + 1.78), glass, 2)
                    poly(c, q(1.6, 2.5, z, z + 1.78), "7fb86a" if tod == "day" else S.dk(glass, .3), 0, out=False)
                    line(c, (P(d * hw, 1.6, z + .9), P(d * hw, 5.7, z + .9)), CREAM, 6); line(c, (P(d * hw, 3.7, z), P(d * hw, 3.7, z + 1.78)), CREAM, 6)
            rect(c, a[0], a[1], b[0] - a[0], b[1] - a[1], "f6e6c6")
            rect(c, a[0], P(0, 1.1, zb)[1], b[0] - a[0], b[1] - P(0, 1.1, zb)[1], "b9d2c2")
            box(c, a[0], P(0, 3.9, zb)[1], b[0] - a[0], 30, "c99a63", 2, 2.6)     # gallery
            for k in range(47):
                x = a[0] + (b[0] - a[0]) * k / 46
                rect(c, x, P(0, 4.75, zb)[1], 5, P(0, 3.9, zb)[1] - P(0, 4.75, zb)[1], CREAM)
            line(c, ((a[0], P(0, 4.75, zb)[1]), (b[0], P(0, 4.75, zb)[1])), "a8673f", 9)
            for d in (-1, 1):
                x, y = P(d * 1.0, 0, zb - .02); x2 = P(0, 0, zb)[0]; y2 = P(0, 2.5, zb)[1]
                box(c, min(x, x2), y2, abs(x - x2), y - y2, TEAL, 2, 3); box(c, min(x, x2) + 14, y2 + 14, abs(x - x2) - 28, 56, "bfe0e4", 3, 2)
            with lit():
                q = P(0, 2.62, zb)
                box(c, q[0] - 34, q[1] - 22, 68, 22, "4aa36a", 3, 2); R.fit(c, "EXIT", q[0], q[1] - 6, 54, 16, WHITE)
            for x, col in ((-5.6, "c8604a"), (-3.4, "efb94a"), (3.0, "4f8f88")):
                q = P(x, 2.9, zb)
                box(c, q[0] - 40, q[1] - 10, 80, 104, "fff6dc", 3, 2.4); box(c, q[0] - 32, q[1], 64, 56, col, 3, 1.6)
                for k in range(3):
                    line(c, ((q[0] - 28, q[1] + 66 + k * 9), (q[0] + 28 - 12 * (k == 2), q[1] + 66 + k * 9)), "8a7a66", 3)
            floor = [P(-hw, 0, zb), P(hw, 0, zb), P(hw, 0, 2.9), P(-hw, 0, 2.9)]
            poly(c, floor, "cf9a69", 2)
            for k in range(-9, 10):
                line(c, (P(k * 1.05, 0, zb), P(k * 1.05, 0, 3)), "b98456", 2, .7)
            poly(c, [P(-.8, 0, zb), P(.8, 0, zb), P(.8, 0, 3), P(-.8, 0, 3)], RED, 2.4)
            for d in (-.7, .7):
                line(c, (P(d, 0, zb), P(d, 0, 3)), GOLD, 5)
    return surf(W, H, fn)


def _air_plate(tod):
    def fn(c):
        P = QO.pt
        with graded(hour("nl_hall", tod)):
            rect(c, -5, -5, W + 10, H + 10, "c08a5c")
            for k in range(-16, 17):
                line(c, (P(k * .8, 0, 26), P(k * .8, 0, 4)), "a87448", 3, .7)
            poly(c, [P(-.8, 0, 26), P(.8, 0, 26), P(.8, 0, 4), P(-.8, 0, 4)], RED, 2.4)
            for d in (-.7, .7):
                line(c, (P(d, 0, 26), P(d, 0, 4)), GOLD, 8)
    return surf(W, H, fn)


@live("hall", 5, "rows")
def rows_plate(c, t, o):
    c.set_source_surface(cached(_rows_plate, o["tod"]), 0, 0); c.paint()
    x, y = QW.pt(6.0, 3.3, 18.6)                                   # framed portrait: closed eyes are not enough for a portrait
    box(c, x - 48, y - 20, 96, 122, GOLD, 4, 3); box(c, x - 38, y - 10, 76, 102, "6a8f86", 3, 2)
    oval(c, x, y + 36, 21, 25, "f2cba6", 2); box(c, x - 26, y + 62, 52, 30, "4a3550", 8, 2)
    oval(c, x, y + 18, 23, 13, "8a8a90", 2)
    for d in (-1, 1):
        oval(c, x + d * 8, y + 36, 5, 5, WHITE, 1); oval(c, x + d * 8, y + 36, 2.4, 2.6, INK, 0, out=False)
    k = o.get("covered", 0.)
    if k > 0:
        box(c, x - 54, y - 26, 108, 134 * k, "ef8a6b", 5, 2.6)
        for j in range(3):
            line(c, ((x - 54, y - 12 + j * 40), (x + 54, y - 12 + j * 40)) if (j * 40 + 14) < 134 * k else ((x, y - 26), (x, y - 26)), "fff0d8", 6)


def _row_items(c, t, o, rows, lo, hi):
    """pupils of rows lo..hi (so that leads can sit between them)"""
    q = Rows.__new__(Rows)
    q.__dict__.update(rows.__dict__); q.rows = rows.rows[lo:hi]
    q.draw(c, t, o.get("eyes", "open"), chairs_of(o["tod"]), few=o.get("few"))


@live("hall", QW.zy(FACES.rows[2][0]), "rows")
def rows_far(c, t, o):
    if o.get("audience", True):
        _row_items(c, t, o, FACES, 2, 15)


@live("hall", QW.zy(FACES.rows[1][0]) - 14, "rows")
def rows_two(c, t, o):
    if o.get("audience", True):
        _row_items(c, t, o, FACES, 1, 2)


@live("hall", QW.zy(FACES.rows[0][0]) - 14, "rows")
def rows_one(c, t, o):
    if o.get("audience", True):
        _row_items(c, t, o, FACES, 0, 1)


@live("hall", 5, "air")
def air_all(c, t, o):
    c.set_source_surface(cached(_air_plate, o["tod"]), 0, 0); c.paint()
    tr = o.get("travel", 0.)
    OVER.draw(c, t, o.get("eyes", "shut"), chairs_of(o["tod"]), travel=tr(t) if callable(tr) else tr, wind=o.get("wind"), few=o.get("few"))
