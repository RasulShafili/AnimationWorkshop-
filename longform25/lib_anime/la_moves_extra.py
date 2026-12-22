"""la_moves_extra — moves, pair actions and group tools for lastplace / nolook / drawn / healer (helper moves2, 2026-12-22).

    import la_moves as M, la_acting as A, la_moves_extra as X       # the import adds everything to M.MOVES, A.PAIRS, find() and A.STATES
    M.draw(c, "jog_talk", "BEN", x, floor, t)                        # called exactly like the moves of la_moves
    A.pair(c, "carry_under", x, floor, t, who=("BEN", "MOM"))        # called exactly like the pairs of la_acting
    X.jog_with("point", t, d, "BEN")                                 # any standing move while the feet keep jogging
    X.frozen(c, lambda c: M.draw(c, "run", "OMAR", x, floor, .3))    # a person of the stopped world

Same units and rules as la_moves (fractions of the height H, up is negative, d = facing). README_EXTRA.md lists everything."""
import math
import random
from collections import OrderedDict

import cairo
import la_acting as A
import la_cast as K
import la_fx_extra as XF
import la_moves as M
from la_acting import _d, _out, _two, at_shoulder, half, on_body, shoulder_y, touch
from la_moves import INK, SOLE, TAU, _air, _base, _floor_sit, _hand, _hands_side, _line, _mix, _rgb, _roll, arm_of, clamp, ease, front, hm, idle, kf, lead, legs, lerp, ppm, probe, redraw_arm, seg

I = K.I
NEW, NEW_PAIRS = [], []


def move(tags, hands="", **kw):
    """register fn(t, d, who) -> pose under its own name in la_moves"""
    def wrap(fn):
        n = fn.__name__
        if n in M.MOVES:
            raise NameError(f"la_moves already has {n}")
        M.MOVES[n] = M.Move(fn, tags, hands, **kw)
        NEW.append(n)
        return fn
    return wrap


def pair(tags, who, dur=2., loop=False, **kw):
    def wrap(fn):
        n = fn.__name__
        if n in A.PAIRS:
            raise NameError(f"la_acting already has {n}")
        A.PAIRS[n] = M.PAIRS[n] = A.Pair(fn, tags, who, dur, loop, **kw)
        NEW_PAIRS.append(n)
        return fn
    return wrap


# =================================================================================================== jogging on the spot
JOG_T = .56


def _jog_legs(t, d, who, yaw, k=1., tempo=1.):
    """feet that run in place: one plants while the other swings up behind; k = how high. -> pose keys + the bounce"""
    u = t * tempo / JOG_T
    rest = I._rest_ankles(yaw)
    lg = K.CAST[who]["body"]["leg_len_ratio"] / .36
    out, planted, roll = {}, [], {}
    for lab, off in zip(lead(d), (0., .5)):
        a = (u + off) % 1
        v = seg(a, .42, 1.)
        s = math.sin(math.pi * v)
        fwd = d * (.035 * math.sin(TAU * v) - .050 * s) * k * abs(math.sin(yaw)) * 1.3
        out[lab] = (rest[lab][0] + fwd, -SOLE - .150 * s * k * lg)
        roll[lab] = d * .75 * s * k * abs(math.sin(yaw))
        if a < .42:
            planted.append(lab)
    w = .014 - .014 * math.cos(2 * TAU * (u - .21) + math.pi)   # deepest in the middle of a support, light at the change of feet
    p = dict(ankles=out, foot_roll=roll, stance=tuple(planted))
    if not planted:
        p["_mq_air"] = True
    return p, w * (.55 + .45 * k)


def jog_with(name, t=0., d=1, who="BEN", k=.85, tempo=1., **kw):
    """the upper body of any standing move of la_moves on feet that jog on the spot (iron rule of the stopped world)"""
    p = dict(M.pose(name, t, d, who, **kw)) if isinstance(name, str) else dict(name)
    leg, dy = _jog_legs(t, d, who, p["motion_yaw"], k, tempo)
    for q in ("stance", "travel", "_mq_air", "knees"):
        p.pop(q, None)
    dy0 = p.get("root_y", 0.)
    p.update(leg)
    p["root_y"] = dy0 + dy
    p["reach"] = {a: (x, y + dy) for a, (x, y) in (p.get("reach") or {}).items()}
    if p.get("elbows"):
        p["elbows"] = {a: (x, y + dy) for a, (x, y) in p["elbows"].items()}
    p["_spot"] = True                                            # motion QA: WALK_IN_PLACE is meant here (waive it in the film's cfg)
    return p


@move("jog run spot place wait stop time runner", "pumping", dur=JOG_T * 2)
def jog(t=0., d=1, who="BEN", emo="focused", k=1.):
    """jogs on the spot, arms pumping; the basic state of a mover in the stopped world."""
    p = _base(d, .62, emo=emo, lean=d * .045, look=(.7 * d, 0.))
    leg, dy = _jog_legs(t, d, who, p["motion_yaw"], k)
    p.update(leg, root_y=dy, _spot=True)
    b = K.CAST[who]["body"]
    for lab, off in zip(lead(d), (.5, 0.)):                      # arm against leg, elbows bent
        s = math.sin(TAU * (t / JOG_T + off - .21))
        w = b["shoulder_w"] * .5 * (1 if lab == "r" else -1) * .8
        y = legs(who)["sh_y"]
        p.setdefault("reach", {})[lab] = (w + d * (.150 + .055 * s), y + .185 - .075 * s + dy)
    return p


@move("jog talk explain gesture spot stop time dialogue", "both gesture at the chest", dur=JOG_T * 4)
def jog_talk(t=0., d=1, who="BEN", emo="neutral"):
    """jogs on the spot and talks with both hands (to a frozen friend, a pigeon)."""
    p = jog_with("talk", t, d, who, emo=emo)
    b = .5 + .5 * math.sin(TAU * t / (JOG_T * 2) + 2.)
    a, bk = lead(d)
    p["reach"][bk] = (d * front(who, .10 + .03 * b), -.47 - .05 * b + p["root_y"])
    return p


@move("jog look search around face lost lonely spot stop time", "pumping low", dur=JOG_T * 6)
def jog_look(t=0., d=1, who="BEN"):
    """jogs on the spot and turns the head from side to side: is anybody awake?"""
    p = jog(t, d, who, "neutral", .85)
    s = math.sin(TAU * t / (JOG_T * 6))
    p.update(face_yaw=d * .62 - .85 * max(0., s) * d, look=(.9 * math.copysign(1, s) * -d * min(1, abs(s) * 2), 0.), emo="sad" if s > 0 else "neutral")
    return p


@move("jog eat sandwich bite food chew spot stop time", "food in the leading hand", dur=JOG_T * 5)
def jog_eat(t=0., d=1, who="BEN"):
    """jogs on the spot, bored, and bites into something: the food is in the leading hand (ob.hold('sandwich', ...))."""
    p = jog_with(_base(d, .45, emo="neutral", look=(.3 * d, .2)), t, d, who, .8)
    T = JOG_T * 5
    k = kf(t % T, [(0, 0.), (.7, 1.), (1.25, 1.), (1.9, 0.), (T, 0.)])
    a, bk = lead(d)
    dy, g = p["root_y"], legs(who)
    p["reach"] = {a: lerp((d * front(who, .20), -.50 + dy), (d * (.165 + .05 * (K.CAST[who]["body"]["shoulder_w"] > .33)), g["head_y"] + g["head_r"] * .92 + dy), k), bk: (-d * .13, -.40 + dy)}
    p.update(mouth=.55 * bell_(seg(t % T, .55, 1.)) + .18 * abs(math.sin(TAU * 2.4 * t)) * (1.2 < t % T < 2.6), blink=1. if .95 < t % T < 1.15 else 0.)
    return p


def bell_(u):
    return math.sin(math.pi * clamp(u))


@move("jog reach touch wave poke face check spot stop time", "leading hand forward at (.33, -.72), waving", dur=JOG_T * 4)
def jog_reach(t=0., d=1, who="BEN"):
    """jogs on the spot and waves a hand before a frozen face / pokes something hanging in the air."""
    p = jog_with(_base(d, .7, emo="neutral", look=(.9 * d, -.1), reach=_hands_side(d)), t, d, who, .8)
    a, bk = lead(d)
    s = math.sin(TAU * t / JOG_T)
    dy = p["root_y"]
    p["reach"] = {a: (d * (.325 + .012 * s), -.72 + .055 * s + dy), bk: (-d * .10, -.42 + dy)}
    return p


@move("jog bend low tie laces set down pick spot stop time", "both hands low forward at (.30, -.16)", dur=JOG_T * 2)
def jog_low(t=0., d=1, who="BEN"):
    """bent double, still jogging: ties laces, sets something down, picks something up."""
    p = _base(d, 1.0, emo="focused", look=(.6 * d, .9), lean=d * .78, root_y=.075, face_roll=-d * .15)
    s = math.sin(TAU * t / JOG_T)
    p["reach"] = {lead(d)[0]: (d * (.41 + .008 * s), -.215), lead(d)[1]: (d * (.33 - .008 * s), -.20)}
    p = jog_with(p, t, d, who, .55)
    p["reach"] = {a: (x, y - .5 * (p["root_y"] - .075)) for a, (x, y) in p["reach"].items()}
    return p


@move("jog tired exhausted weak sweat wheeze spot stop time", "hanging", dur=JOG_T * 3)
def jog_tired(t=0., d=1, who="BEN"):
    """the legs hardly lift any more: heavy slow jog, arms hang, head down, sweat."""
    p = _base(d, .55, emo="sad", mouth=.45 + .25 * math.sin(TAU * t / (JOG_T * 1.5)), lean=d * .15, look=(.3 * d, .6), fx={"sweat"}, face_roll=d * .08,
              root_y=.012, reach={lead(d)[0]: (d * .20, -.365), lead(d)[1]: (-d * .03, -.355)})
    return jog_with(p, t, d, who, .45, 2 / 3)


# =================================================================================================== the stopped world
def frozen(c, fn, k=1.):
    """fn(c) paints a person or a thing of the stopped world: violet-grey. Give fn a CONSTANT time. k 0..1 = colour coming back."""
    return XF.tint(c, fn, k)


def after_images(c, fn, t, n=3, dt=.07, a=.34, k=1.):
    """pale copies where the runner was: fn(c, time) draws him at that time (path included). Call it before the runner himself."""
    mq = K._mq()
    rec = getattr(mq, "_rec", None) if mq else None
    if rec is not None:
        mq._rec = None                                           # ghosts are not people for motion QA
    try:
        for i in range(n, 0, -1):
            c.push_group()
            fn(c, t - i * dt)
            c.pop_group_to_source()
            c.paint_with_alpha(clamp(a * k * (1 - (i - 1) / (n + .5))))
    finally:
        if rec is not None:
            mq._rec = rec


@move("chair pose sit air frozen stiff grass seat stop time rescued", "on the knees", loop=False, dur=1.3, prop="dust", post=M.pr_dust)
def chair_pose(t=0., d=1, who="MOM", emo="shock"):
    """somebody who was lifted off a seat and set down on the grass, still in the shape of a sitter (t = 0). Let t run at the snap:
    hangs .12 s, falls on the bottom at .42 s, looks around. t < 0 = still stopped."""
    s = M.sit(0., d, who, emo=emo)
    s.update(seat_contact=0., _holding=True, mouth=.5, look=(.5 * d, -.3))
    if t <= 0:
        return s
    q = _floor_sit(d, who, 1. - ease(seg(t, .40, .75)))
    p = _mix(s, q, ease(seg(t, .12, .42)) ** 1.4, who)
    p.update(emo="shock" if t < .8 else "neutral", mouth=.7 if t < .7 else .15, look=(.5 * d * math.cos(3 * max(0., t - .7)), -.2), _impact=t - .42 if t >= .42 else None, _mq_air=.12 < t < .75)
    return p


# what people were doing when the world stopped: (move, time) ; sitters use the crowd states of la_acting
FREEZE = {
    "panic": [("run_scared", .10), ("run_scared", .24), ("cower", .3), ("surprised", .6), ("run_scared", .38), ("hands_on_head", .4), ("point", .2), ("run_scared", .47)],
    "street": [("walk", .12), ("walk", .36), ("talk", .3), ("phone_text", .2), ("wave", .1), ("laugh", .3), ("walk", .6), ("phone_call", .4), ("walk", .84), ("drink", 1.2)],
    "race": [("sprint", .08), ("sprint", .19), ("sprint", .30), ("sprint", .02), ("sprint", .25), ("sprint", .14), ("sprint", .36)],
    "cheer": [("cheer", .1), ("clap", .2), ("cheer", .5), ("laugh", .3), ("fist_pump", .3), ("cheer", .9), ("point", .1)],
    "seat_gasp": ["gasp", "gasp", "watch", "gasp", "scared", "film", "gasp"],
    "seat_cheer": ["cheer", "clap", "laugh", "cheer", "film", "smile", "clap"],
}
_SPR, _SPR_B, SPR_MB = OrderedDict(), [0], 60


def _still(who, what, h, d, sit, k):
    """cached picture of one frozen person, h px high"""
    q = 1.10 ** round(math.log(max(h, 30), 1.10))
    key = who, what, round(q, 1), d, sit, round(k, 2)
    if key in _SPR:
        _SPR.move_to_end(key)
        return _SPR[key]
    w_, h_ = int(q * 1.5) + 4, int(q * 1.36) + 4
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w_, h_)
    c = cairo.Context(sf)
    mq = K._mq()
    rec = getattr(mq, "_rec", None) if mq else None
    if rec is not None:
        mq._rec = None
    try:
        def fn(c):
            if sit:
                c.save()
                if d < 0:
                    c.translate(w_, 0), c.scale(-1, 1)
                p = dict(A._member_pose(who, what, .3, True), no_shadow=True, _cape=False)
                K.draw(c, who, w_ / 2, h_ - .09 * q, p, 0., q / K.height(who, 1.))
                c.restore()
            else:
                name, t = what
                M.draw(c, name, who, w_ / 2, h_ - .09 * q, t, d, q / K.height(who, 1.), props=M.MOVES[name].prop == "phone", travel=False)
        frozen(c, fn, k)
    finally:
        if rec is not None:
            mq._rec = rec
    out = _SPR[key] = (sf, w_ / 2, h_ - .09 * q, q)
    _SPR_B[0] += w_ * h_ * 4
    while _SPR_B[0] > SPR_MB * 1e6 and len(_SPR) > 1:
        _, (old, *_) = _SPR.popitem(last=False)
        _SPR_B[0] -= old.get_width() * old.get_height() * 4
    return out


class FrozenCrowd:
    """People of the stopped world, everybody caught in an own moment; cheap (cached pictures, no motion).
    spots = A.rows(...) or [dict(x, y, h)], kind = key of FREEZE ("seat_..." = sitters, pass the benches of the set), d = +1 / -1 / None (mixed).
    draw(c, k=1, gone=set of indices already carried away). row_items(c) gives [(feet_y, fn)] for an A.Queue, so that movers run BETWEEN the rows.
    k = 1 stopped .. 0 full colour (for the snap)."""
    def __init__(self, spots, kind="panic", seed=0, people=None, d=None, ages=("teen", "adult", "elder", "kid")):
        rnd = random.Random(seed * 101 + 7)
        n = len(spots)
        names = [people[i % len(people)] for i in range(n)] if people else [w for j in range(-(-n // 40)) for w in K.crowd(min(40, n), seed + j, ages)][:n]
        self.sit = kind.startswith("seat")
        do = FREEZE[kind]
        st = rnd.randrange(len(do))
        self.people = [dict(s, who=w, i=i, what=do[(st + i * 3 + s.get("row", 0)) % len(do)], d=d or rnd.choice((1, -1)),
                            H=s["h"] * (M.SOFA_SEAT("BEN") / M.SOFA_SEAT(w) if self.sit else hm(w) / 1.45)) for i, (s, w) in enumerate(zip(spots, names))]

    def one(self, c, q, k=1., shadow=True):
        sf, ax, ay, H = _still(q["who"], q["what"], q["H"], q["d"], self.sit, k)
        s = q["H"] / H
        c.save(); c.translate(q["x"], q["y"]); c.scale(s, s)
        c.set_source_surface(sf, -ax, -ay); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()

    def row_items(self, c, k=1., gone=()):
        return [(q["y"], lambda q=q: self.one(c, q, k)) for q in sorted(self.people, key=lambda q: q["y"]) if q["i"] not in gone]

    def draw(self, c, k=1., gone=()):
        for _, fn in self.row_items(c, k, gone):
            fn()


def overlay(p, fn):
    """fn(c, th) draws on the head in head units (head centre 0,0, radius 1, y down), th = how far the face is turned; keeps older overlays"""
    old, th = p.get("head_overlay"), K._theta(p)
    p["head_overlay"] = (lambda c: (old(c), fn(c, th))) if old else (lambda c: fn(c, th))
    return p


def big_mouth(p, k):
    """a really wide mouth (yawn, roar, snore): k 0..1"""
    if k <= .03:
        return p
    p["mouth"] = min(p.get("mouth", 0.), .3)

    def fn(c, th):
        x, y, z = K._sph(0., math.radians(-27), 1., th)
        if z < .05:
            return
        rx, ry = (.085 + .06 * k) * (.45 + .55 * z), .05 + .19 * k
        c.save(); c.translate(x, y + .03 + .05 * k)
        I.ell(c, 0, 0, rx, ry); _rgb(c, "6b1a28"); c.fill_preserve(); c.save(); c.clip()
        I.ell(c, 0, ry * .78, rx * .85, ry * .55); _rgb(c, "e2707a"); c.fill()
        c.rectangle(-rx, -ry * 1.05, 2 * rx, ry * .32); _rgb(c, "fffdf6"); c.fill()
        c.restore(); I.ell(c, 0, 0, rx, ry); _rgb(c, "3a1a22"); c.set_line_width(.028); c.stroke(); c.restore()
    return overlay(p, fn)


# =================================================================================================== healing, chains of hands
@move("yawn tired sleepy bored morning", "trailing fist under the mouth", loop=True, dur=3.2)
def yawn(t=0., d=1, who="BEN"):
    """one big yawn in a 3.2 s cycle: breath in, head back, mouth wide, eyes shut; a fist under the mouth."""
    u = (t % 3.2) / 3.2
    k = kf(u, [(0, 0.), (.12, 0.), (.38, 1.), (.62, 1.), (.80, 0.), (1, 0.)])
    a, bk = lead(d)
    p = _base(d, .42, emo="neutral", mouth=1. * k, blink=1. if k > .35 else k, face_roll=-d * .17 * k, lean=-d * .06 * k, shrug=.016 * k, look=(.3 * d, .2))
    r0, g = _hands_side(d), legs(who)
    p["reach"] = {a: r0[a], bk: lerp(r0[bk], (d * .05, g["head_y"] + g["head_r"] + .02), k)}
    return big_mouth(p, k)


def _cross(d, who):
    b = K.CAST[who]["body"]
    lg, w, th = b["leg_len_ratio"], b["hip_w"] * .5, b["leg_thick"]
    p = _base(d, .20, root_y=lg - .055 - .4 * th, _no_hem=True)
    kx = w * .55 + lg * .40
    p["knees"] = {"l": (-kx, -.085), "r": (kx, -.085)}
    p["ankles"] = {"l": (.045 + .1 * w, -.034), "r": (-.045 - .1 * w, -.030)}
    p["foot_roll"] = {"l": .25, "r": -.25}
    p["reach"] = {"l": (-kx * .95, -.135), "r": (kx * .95, -.135)}
    return p


@move("sit floor ground grass cross legged rest child wait", "one on each knee", seat="floor", dur=3.)
def sit_cross(t=0., d=1, who="ROSIE", emo="neutral"):
    """sits cross-legged on the ground, facing us, a hand on each knee."""
    p = _cross(d, who)
    p.update(emo=emo, look=(.4 * d, -.1), root_y=p["root_y"] + .003 * math.sin(TAU * t / 3.), _mq_air=True)
    return p


def yawn_at(t, lag=0., dur=3.2):
    """clock for ONE yawn of a person in a mass yawn: M.draw(c, 'yawn', who, ..., X.yawn_at(t - t0, lag))"""
    return clamp(t - lag, 0., dur - 1e-3)


def _arm_path(r, lab, out=True):
    """hand -> elbow -> shoulder (out=False: the other way)"""
    sh, el, wr = arm_of(r, lab)
    return [wr, el, sh] if out else [sh, el, wr]


def hand_chain(c, who, x0, floor, t=0., scale=1., d=1, stance="stand", floors=None, emo="neutral", over=None, wear=None, gap=1., draw=True):
    """People side by side, every hand in the next one's hand (the whole healing chain, or three on the stairs).
    who     names from left to right; x0 = the first one's x. floors = list of feet y (stairs, river bank), scale = number or list
    stance  "stand" | "sit" (cross-legged on the grass) | "kneel" | "walk", or a list, one for each; emo, over (dict) may be lists too
    Returns dict(rigs=[...], joints=[(x, y) of the closed hands], path=[points hand to hand through the chests], x=[...], width=px).
    A child cannot reach the hand of a grown-up who also stands much higher: look at "touch" (name, hand, goal) if the floors differ a lot.
    Light: fx.heal_run(c, 0, 0, t - t0, 14 * scale, path_=chain["path"], dur=1.6). The one the light passes: X.chain_glow(...)."""
    n = len(who)
    li = lambda v: list(v) if isinstance(v, (list, tuple)) else [v] * n
    fl, sc, st, em, ov = li(floors if floors is not None else floor), li(scale), li(stance), li(emo), li(over)
    ld, tr = lead(1), 0.
    P = []
    for i, w in enumerate(who):
        if st[i] == "walk":
            v = lambda q: M.pose("walk", 1., d, q)["travel"] * K.height(q, 1.)
            p = M.walk(t * v(who[0]) / v(w), d, w, emo=em[i])
            tr = max(tr, abs(p.pop("travel") * K.height(w, sc[i]))) if i == 0 else tr
            p.pop("travel", None), p.pop("la", None), p.pop("ra", None)
            p["motion_yaw"] = d * .24
        elif st[i] == "sit":
            p = _cross(d, w)
            p.update(emo=em[i], look=(.4 * d, -.2), root_y=p["root_y"] + .003 * math.sin(TAU * .3 * t + i), _mq_air=True)
        elif st[i] == "kneel":
            p = {**M.kneel(d, w, em[i]), "motion_yaw": .22 * d, "lean": 0.}
        else:
            p = _base(d, .20, emo=em[i], look=(.4 * d, -.1), root_y=.004 * math.sin(TAU * .32 * t + i * 1.7), lean=.012 * math.sin(TAU * .27 * t + i * 2.3))
        if ov[i]:
            p.update(ov[i](p) if callable(ov[i]) else ov[i])
        p["reach"] = _hands_side(d)
        p.pop("elbows", None)
        P.append(p)
    H = [K.height(w, s) for w, s in zip(who, sc)]
    # shoulders of everybody at x = 0, then the spacing at which both arms reach the middle with a soft bend
    sh = []
    for i, w in enumerate(who):
        r = probe(w, 0., fl[i], P[i], t, sc[i])
        a = sorted((q[0] for q in r["arms"]), key=lambda q: q[0])
        sh.append((a[0], a[1]))
    xs, joints = [x0], []
    for i in range(n - 1):
        (lx, ly), (rx, ry) = sh[i][1], sh[i + 1][0]
        ya = max(ly + .10 * H[i], ry + .10 * H[i + 1], min(ly + .21 * H[i], ry + .21 * H[i + 1]))
        ya = min(ya, ly + .295 * H[i], ry + .295 * H[i + 1])
        ya = max(ya, ly - .27 * H[i], ry - .27 * H[i + 1])
        g1 = math.sqrt(max((.05 * H[i]) ** 2, (.292 * H[i]) ** 2 - (ya - ly) ** 2))
        g2 = math.sqrt(max((.05 * H[i + 1]) ** 2, (.292 * H[i + 1]) ** 2 - (ya - ry) ** 2))
        g1, g2 = g1 * min(1., gap), g2 * min(1., gap)
        # bodies must not overlap even when the arms hang down
        need = (half(who[i]) * ppm(sc[i]) + half(who[i + 1]) * ppm(sc[i + 1])) * 1.05
        mid = xs[i] + lx + g1
        x = mid + g2 - rx
        if x - xs[i] < need:
            x = xs[i] + need
            mid = (xs[i] + lx + x + rx) / 2
        xs.append(x)
        joints.append((mid + .004 * H[i] * math.sin(TAU * .5 * t + i), ya))
    if tr:
        xs, joints = [x + d * tr for x in xs], [(x + d * tr, y) for x, y in joints]
    rigs, order = [None] * n, sorted(range(n), key=lambda i: (fl[i], i % 2))
    for i in range(n):
        tg = {}
        if i > 0:
            tg["l"] = joints[i - 1]
        if i < n - 1:
            tg["r"] = joints[i]
        P[i] = touch(P[i], who[i], xs[i], fl[i], sc[i], **tg)
        P[i]["arms_front"] = True
    if draw:
        A._WEAR.clear(), A._WEAR.update(wear or {})
        try:
            for i in order:
                rigs[i] = _d(c, who[i], xs[i], fl[i], P[i], t, sc[i])
        finally:
            A._WEAR.clear()
        for i in range(n - 1):                                    # both hands stay visible: closed over each other
            _hand(c, who[i], rigs[i], "r")
            _hand(c, who[i + 1], rigs[i + 1], "l")
    else:
        rigs = [probe(who[i], xs[i], fl[i], P[i], t, sc[i]) for i in range(n)]
    path = []
    for i, r in enumerate(rigs):
        a = _arm_path(r, "l") if i else []
        b = _arm_path(r, "r", False) if i < n - 1 else []
        path += [*a, r["collar"][:2], *b]
    return dict(rigs=rigs, joints=joints, path=[tuple(p[:2]) for p in path], x=xs, width=xs[-1] - xs[0], travel=d * tr, order=order,
                touch=[(f"hands {who[i]}+{who[i + 1]}", rigs[j]["hands"][lab], joints[i]) for i in range(n - 1) for j, lab in ((i, "r"), (i + 1, "l"))])


def chain_glow(c, chain, k, size=None, col=None):
    """light on the faces while the light runs through a hand_chain: k = head position 0..1 (t / dur * 1.35 of heal_run). Draw it after the chain."""
    cum, L = [0.], 0.
    for a, b in zip(chain["path"], chain["path"][1:]):
        L += math.dist(a, b); cum.append(L)
    for r in chain["rigs"]:
        j = min(range(len(cum)), key=lambda q: math.dist(chain["path"][q], r["collar"][:2]))
        v = k - cum[j] / max(L, 1.)
        a = math.exp(-(v / .05) ** 2) if v < 0 else math.exp(-v / .28)
        if a > .03:
            hx, hy, R = r["head"]
            XF.glow(c, hx, hy + R * .9, (size or R * 2.6), col or XF.HEAL[1], .55 * a)


def _heal_out(rigs, w, lab, point):
    """what the painter of the light needs: hit = contact, path = from there through the healed one's body"""
    rigs["hit"] = point
    rigs["path"] = [point, *_arm_path(rigs[w], lab)[1:], rigs[w]["collar"][:2]] if lab in ("l", "r") else [point, rigs[w]["knees"][lab[0]][:2], rigs[w]["hip"], rigs[w]["collar"][:2]]
    return rigs


@pair("heal touch hand gold power take hold wrist help two", ("BEN", "OMAR"), 2.4, True, hands="the healer's leading hand on the other one's hand (from .5 s)")
def heal_hand(c, x, floor, t, d, scale, who=("BEN", "OMAR"), emo=("focused", "surprise")):
    """the first takes the other one's hand (contact from .5 s, stays). rigs['hit'] = the contact, rigs['path'] = up the other one's arm:
    fx.heal_pulse(c, *r['hit'], t, 90 * scale); fx.heal_run(c, 0, 0, t - .6, 14 * scale, path_=r['path'])."""
    k = ease(seg(t, 0., .5))
    y = A._y(who, scale, min(-shoulder_y(w, scale) for w in who) * .88)
    r = A._meet(c, x, floor, t, d, scale, who, max(A._gap(who, .62), .33 * sum(hm(w) for w in who)), y, k, emo, name="hands", lean=-.03)
    return _heal_out(r, who[1], lead(-d)[0], (x, floor - y))


@pair("heal kneel shin leg ankle splint ground runner gold touch plaster knee two", ("BEN", "X4:adult"), 2.4, True, hands="the healer's leading hand on the other one's shin (from .5 s)")
def heal_shin(c, x, floor, t, d, scale, who=("BEN", "X4:adult"), emo=("focused", "sad"), up=.18):
    """the second sits on the ground with stretched legs, the first kneels at the feet and lays a hand on the shin (contact from .5 s).
    up 0 = ankle .. 1 = knee (.95 for a plaster on the knee). rigs['hit'], rigs['path'] as in heal_hand."""
    p1, p2 = who
    if hm(p2) < .74 * hm(p1):
        raise ValueError(f"heal_shin: {p2} is too small, the heads would meet; use heal_hand")
    H1, H2 = K.height(p1, scale), K.height(p2, scale)
    e = -d
    x2 = x + d * .30 * H2
    b2 = _floor_sit(e, p2, 0.)
    b2.update(emo=emo[1], look=(.8 * e, .3), lean=-e * .28, root_y=b2["root_y"] + .003 * math.sin(TAU * .4 * t))
    r2 = probe(p2, x2, floor, b2, t, scale)
    a2 = lead(e)[1]                                              # the leg nearer to us
    an, kn = r2["ankles"][a2], r2["knees"][a2]
    goal = (lerp(an[0], kn[0], up), lerp(an[1], kn[1], up) - .035 * H2)
    a, bk = lead(d)
    k = ease(seg(t, 0., .5))
    b1 = {**M.kneel(d, p1, emo[0]), "lean": d * .92, "look": (.7 * d, .6), "motion_yaw": d * .95, "face_roll": -d * .45}
    b1["reach"] = {a: (d * .36, -.17), bk: (d * .22, -.055)}
    s = max((q[0] for q in probe(p1, 0., floor, b1, t, scale)["arms"]), key=lambda q: q[0] * d)
    x1 = goal[0] - s[0] - d * math.sqrt(max(0., (.295 * H1) ** 2 - (goal[1] - s[1]) ** 2))
    f = touch(b1, p1, x1, floor, scale, **{a: goal})
    b1["reach"] = {**b1["reach"], a: lerp(b1["reach"][a], f["reach"][a], k)}
    r = _out(c, t, scale, [(p2, x2, floor, b2), (p1, x1, floor, b1)], touch=[("hand on the shin", p1, a, goal)] if k >= .999 else ())
    _hand(c, p1, r[p1], a)
    r["leg"] = a2                                               # the hurt leg: X.leg_cast(c, r[p2], r["leg"], splint=True)
    return _heal_out(r, p2, a2 + "leg", goal)


# crowd states for A.Audience / A.group / A.member: (move of standers, arms of sitters, cycles per second, frames)
_member_pose0 = A._member_pose
SIT = {}                                                         # state -> fn(pose, who, phase) for sitters


def _member_pose(who, state, ph, sit):
    if state in SIT and sit:
        p = _member_pose0(who, "watch", ph, True)
        return M.fit(SIT[state](p, who, ph) or p, who)
    return _member_pose0(who, state, ph, sit)


A._member_pose = _member_pose


def add_state(name, stander, hz, frames, sitter):
    """new crowd state: stander = move name (its .dur must be 1 / hz), sitter = fn(pose, who, phase 0..1) that changes the seated pose"""
    A.STATES[name] = (stander, "calm", hz, frames)
    SIT[name] = sitter


def _sit_yawn(p, who, ph):
    k = kf(ph, [(0, 0.), (.12, 0.), (.38, 1.), (.62, 1.), (.80, 0.), (1, 0.)])
    p.update(mouth=k, blink=1. if k > .35 else k, face_roll=-.14 * k, shrug=.014 * k)
    big_mouth(p, k)


add_state("yawn", "yawn", 1 / 3.2, 12, _sit_yawn)


# =================================================================================================== drawn people
K._add("OMAR2", "OMAR TWO (drawn)", XF.PAPER, XF.PAPER, "ben", "24222c", K._b("average", height=1.62, shoulder_w=.235, hip_w=.20, arm_thick=.066, leg_thick=.058, leg_len_ratio=.375),
       iris="24222c", male=True, group="ink", costume="jacket", pants=XF.PAPER, shoes=XF.PAPER)


def banana_hands(c, who, r, k=1., open_=1., t=0., labs="lr", fill=XF.PAPER, line=XF.INKC):
    """the hands Ben cannot draw: bunches of four fat bananas over the hands of a drawn rig, turned with the forearms.
    k = size, open_ 1 spread .. 0 closed grip."""
    H = r["h"]
    for lab in labs:
        sh, el, wr = arm_of(r, lab)
        ang = math.atan2(wr[1] - el[1], wr[0] - el[0])
        s = H * .060 * k
        flip = 1 if math.cos(ang) >= 0 else -1
        c.save(); c.translate(*wr[:2]); c.rotate(ang); c.scale(s, s * flip)
        lw = max(1.3, H * .0085) / s
        w = .05 * math.sin(TAU * 1.1 * t + (1.5 if lab == "l" else 0))
        g = .30 + .28 * open_
        for a, ln, bend in ((.95 + .5 * open_, 1.30, .30), (-1.45 * g, 1.75, -.40), (-.50 * g, 2.05, -.34), (.45 * g, 1.95, -.28)):      # thumb, three fingers
            c.save(); c.rotate(a + w); c.translate(.30, 0)
            c.new_path(); c.move_to(0, -.34); c.curve_to(ln * .35, -.48, ln * .75, -.42 + bend * .5, ln, -.16 + bend)
            c.curve_to(ln * 1.10, -.04 + bend, ln * 1.04, .14 + bend, ln * .90, .14 + bend)
            c.curve_to(ln * .70, .32 + bend * .3, ln * .35, .40, 0, .34); c.close_path()
            c.set_line_join(cairo.LINE_JOIN_ROUND); _rgb(c, fill); c.fill_preserve(); _rgb(c, line); c.set_line_width(lw); c.stroke()
            if H > 150:                                           # the ridge of a banana
                c.new_path(); c.move_to(ln * .22, -.10); c.curve_to(ln * .45, -.18, ln * .70, -.12 + bend * .6, ln * .84, -.04 + bend); _rgb(c, line, .8); c.set_line_width(lw * .45); c.stroke()
            I.ell(c, ln * 1.02, bend, .10, .10); _rgb(c, line); c.fill()
            c.restore()
        I.ell(c, .10, 0, .58, .52); _rgb(c, fill); c.fill_preserve(); _rgb(c, line); c.set_line_width(lw); c.stroke()
        c.restore()


def omar_two(c, name, x, floor, t=0., d=1, scale=1., lw=3.4, tape=0., hands=True, **kw):
    """Omar Two, the drawn best friend: any move of la_moves in ink on paper, a head taller than Omar, leather jacket without a colour,
    banana hands, never blinks. tape 0..1 = the line of sticky tape down his middle (after the rip). Same arguments as M.draw; returns the rig."""
    box = {}
    over = kw.pop("over", None)

    def still(p):
        q = dict(over(p) if callable(over) else over or {})
        q["blink"] = 0.
        return q

    def person(q):
        box["r"] = M.draw(q, name, "OMAR2", x, floor, t, d, scale, over=still, **kw)
    XF.inked(c, person, t, lw * scale)
    r = box["r"]
    if hands:
        banana_hands(c, "OMAR2", r, 1.15, t=t)
    if tape > 0:
        H = r["h"]
        hx, hy, R = r["head"]
        cx, cy = r["collar"][:2]
        px, py = r["hip"]
        top, bot = hy - R * 1.02, py + .02 * H
        n = 9
        for i in range(n):
            if i / n < tape:
                y = lerp(top, bot, (i + .5) / n)
                xx = hx if y < cy else lerp(cx, px, clamp((y - cy) / max(1., py - cy)))
                c.save(); c.translate(xx + d * .01 * H, y); c.rotate((-.10, .08, -.04)[i % 3])
                I.rrect(c, -.030 * H, -.021 * H, .060 * H, .042 * H, .004 * H); c.set_source_rgba(.93, .88, .66, .82); c.fill_preserve()
                c.set_source_rgba(.62, .55, .34, .8); c.set_line_width(max(1., .0035 * H)); c.stroke(); c.restore()
    return r


def ink_draw(c, name, who, x, floor, t=0., d=1, scale=1., lw=3.4, bananas=True, **kw):
    """anybody as a drawn person (the trembling knight, a drawn mayor): M.draw in ink. Returns the rig."""
    box = {}

    def f(q):
        box["r"] = M.draw(q, name, who, x, floor, t, d, scale, **kw)
    XF.inked(c, f, t, lw * scale)
    if bananas:
        banana_hands(c, who, box["r"], t=t)
    return box["r"]


# =================================================================================================== flight without a cape, eyes
def _wind(p, d, who, t, k=1.):
    """legs trail like in a stream of air"""
    a, bk = lead(d)
    f = .012 * math.sin(TAU * 1.5 * t) * k
    p["ankles"] = {a: (d * .010 + f, -SOLE - .006), bk: (-d * .055 - f, -SOLE - .030)}
    return _roll(p, .85, d)


@move("fly glide float wind sky soft happy bird no cape", "spread a little behind the body", air=True, travel=True, dur=4.)
def glide(t=0., d=1, who="BEN", v=1.5, emo="happy"):
    """flies like the wind: body almost level, arms swept back and open, legs trail, slow rise and fall. No cape, no fist. travel=False = the camera flies along."""
    p = _base(d, 1.05, emo=emo, mouth=.35, face_roll=-d * .85, look=(.8 * d, -.1))
    s = math.sin(TAU * t / 4.)
    a, bk = lead(d)
    p["reach"] = {a: (d * (.155 + .01 * s), -.40), bk: (-d * .155, -.45 + .01 * s)}
    p["_long"] = (bk,)
    return _air(_wind(p, d, who, t), d * (1.16 + .05 * math.cos(TAU * t / 4.)), (d * v * t, -.05 * s), (d * v, 0.))


@move("fly lift off rise start float ground launch secret", "sink, then open", loop=False, dur=1.9, air=True)
def lift_off(t=0., d=1, who="BEN", h=.9):
    """1.9 s: looks round, bends the knees (.25-.55 s), leaves the ground on his toes without a sound and rises h (H)."""
    k = bell_(seg(t, .20, .72))
    up = ease(seg(t, .62, 1.9))
    p = _base(d, .42, emo="focused" if t < .7 else "happy", mouth=.3 * up, root_y=.055 * k, look=(-.8 * d if t < .22 else .4 * d, -.5 * seg(t, .3, .6)), lean=d * .05 * k)
    a, bk = lead(d)
    r0 = _hands_side(d)
    p["reach"] = {a: lerp(r0[a], (d * (.205 + .02 * (hm(who) > 1)), -.41), ease(seg(t, .5, 1.1))), bk: lerp(r0[bk], (-d * .195, -.44), ease(seg(t, .5, 1.1)))}
    rest = I._rest_ankles(p["motion_yaw"])
    toe = ease(seg(t, .60, .95))
    p["ankles"] = {a: (rest[a][0], rest[a][1] - .015 * toe), bk: (rest[bk][0], rest[bk][1] - .050 * toe)}
    p["foot_roll"] = {q: d * .75 * toe for q in "lr"}
    p.update(_off=(0., -h * up), _vel=(0., 0.))
    if t > .62:
        p.update(_mq_air=True, no_shadow=True)
    return p


@move("fall drop tink power off straight down seen watched air", "flung up beside the head", loop=False, dur=1.1, air=True)
def drop(t=0., d=1, who="BEN", stop=.14):
    """tink: somebody looks. He hangs .14 s with big eyes, then falls STRAIGHT down (real gravity). `floor` = where his feet are when it happens;
    cut or let him leave the frame, then use face_down, fall_land, or land by hand at time X.drop_time(metres)."""
    f = max(0., t - stop)
    k = ease(seg(t, stop, stop + .22))
    a, bk = lead(d)
    p = _base(d, .16, emo="shock", mouth=.75, face_yaw=d * .35, arms_front=True, look=(.2 * d, .9 if t < stop + .1 else .3), fx={"shockwhite"})
    s = .010 * math.sin(TAU * 6 * t) * k
    w = K.CAST[who]["body"]["shoulder_w"] * .5
    up = {a: (d * (w + .16), -.84 + s), bk: (-d * (w + .16), -.82 - s)}
    p["reach"] = {q: lerp({a: (d * .215, -.44), bk: (-d * .17, -.42)}[q], up[q], k) for q in "lr"}
    p["ankles"] = {a: (d * (.055 + .03 * k), -.055 - .10 * k), bk: (-d * .045, -.095 - .02 * k)}
    return _roll(_air(p, 0., (0., .5 * M.G * f * f / hm(who)), (0., M.G * f / hm(who))), .55 - .3 * k, d)


def drop_time(metres, stop=.14):
    """time at which drop() has fallen that far"""
    return stop + math.sqrt(2 * metres / M.G)


def _flat(who, p, front_, d):
    """turn a standing pose into one that lies on the ground: front_=True on the belly (head to the facing side), else on the back"""
    b = K.CAST[who]["body"]
    leg = b["leg_len_ratio"]
    thick = (.125 + .07 * b["belly"]) if front_ else .105
    p.update(_rot=d * 1.52 if front_ else -d * 1.50, _off=(0., leg - thick), _mq_air=True, no_shadow=True, _cape=False, upright=True, _bed=True)
    return p


@move("lie face down fall flop grass cake ground fail", "thrown forward past the head", loop=False, dur=.9, air=True)
def face_down(t=0., d=1, who="BEN"):
    """flat on the face, arms ahead: lands at t = 0 with a small bounce and a last twitch of one foot. x = the hips."""
    b = math.exp(-7 * t) * abs(math.sin(13 * t))
    a, bk = lead(d)
    p = _base(d, 1.25, emo="sad", face_yaw=d * .95, look=(.5 * d, .4), face_roll=-d * .55, blink=1. if t < .5 else 0.)
    g = legs(who)
    p["reach"] = {a: (d * .075, -.98), bk: (d * .095, -.44)}
    w = .05 * bell_(seg(t, .45, .8))
    p["ankles"] = {a: (d * .010, -SOLE), bk: (-d * (.03 + .8 * b * .1 + w), -SOLE - .02 - w)}
    _roll(p, 1.2, d)
    _flat(who, p, True, d)
    p["_off"] = (0., p["_off"][1] - .06 * b)
    p["_rot"] -= d * .10 * b
    return p


@move("lie back ground tired thumb up sky cloud hurt grass exhausted wheeze", "one thumb up, one on the belly", dur=2.4, air=True)
def lie_back(t=0., d=1, who="BEN", thumb=True, emo="sad"):
    """flat on the back on the ground (or a cloud), one knee up, the chest heaves, a thumb up. x = the hips, head to the -d side."""
    br = math.sin(TAU * t / 1.2)
    a, bk = lead(d)
    p = _base(d, 1.0, emo=emo, face_yaw=d * .55, look=(.2 * d, -.3), mouth=.3 + .15 * br, face_roll=d * .10)
    leg = K.CAST[who]["body"]["leg_len_ratio"]
    p["ankles"] = {a: (d * .02, -SOLE), bk: (-d * .015, -leg * .42)}
    p["knees"] = {a: (d * .025, -leg * .52), bk: (d * .155, -leg * .80)}
    p["reach"] = {a: (d * (.335 if thumb else .13), -.63 if thumb else -.45), bk: (d * (.10 + .004 * br), -.46)}
    _flat(who, p, False, d)
    p["_thumb"] = a if thumb else None
    return p


@move("fall fly calm small mask slow moon trust let go", "open, upward", air=True, dur=3.)
def fall_calm(t=0., d=1, who="ROSIE", mask=True):
    """lets go and falls, small and calm: on her back in the air, arms and legs softly open, hair up. Move her yourself (y grows); mask=False: open eyes."""
    s = math.sin(TAU * t / 3.)
    a, bk = lead(d)
    w = K.CAST[who]["body"]["shoulder_w"] * .5
    p = _base(d, .75, emo="smile", face_yaw=d * .45, look=(0., -.4), face_roll=d * .12,
              reach={a: (d * (w + .23), -.76 + .012 * s), bk: (-d * (w + .15), -.60)}, _long=(a,))
    p["ankles"] = {a: (d * (.12 + .01 * s), -.10), bk: (-d * .03, -.06)}
    _roll(_air(p, -d * (1.02 + .05 * s), (0., 0.), (0., 2.)), .5, d)
    return wear_mask(p) if mask else p


@move("fall away backwards reach up tink rescue miss air", "both stretched up to somebody", loop=False, air=True, dur=1.2)
def fall_away(t=0., d=1, who="BEN"):
    """hangs one second at the top, then tips over backwards and falls with both arms stretched up to her (from t = .15 s)."""
    f = max(0., t - .15)
    k = ease(seg(t, .15, .8))
    g = legs(who)
    a, bk = lead(d)
    p = _base(d, .85, emo="shock" if t < .5 else "scared", mouth=.7, look=(.7 * d, -.8), face_yaw=d * .55,
              reach={a: (d * .315, -.74), bk: (d * .290, -.69)})
    p["ankles"] = {a: (d * (.06 + .10 * k), -.06 - .07 * k), bk: (-d * .03, -.08)}
    return _roll(_air(p, -d * (.12 + .75 * k), (-d * .15 * f, .5 * M.G * f * f / hm(who)), (0., M.G * f / hm(who))), .5, d)


@move("flap arms bird chicken wings mock tease laugh bully", "fists at the ribs, elbows out", dur=.70)
def flap(t=0., d=1, who="OMAR", emo="happy"):
    """the mean version: elbows out, fists at the ribs, flaps like a chicken and grins."""
    s = .5 + .5 * math.sin(TAU * t / .35)
    return _flap(t, d, who, s, emo, .5, .012 * s)


def _flap(t, d, who, s, emo, mouth, hop):
    b = K.CAST[who]["body"]
    w, y = b["shoulder_w"] * .5 * .985, legs(who)["sh_y"]
    p = _base(d, .16, emo=emo, mouth=mouth * (.5 + .5 * s), look=(.6 * d, 0.), face_yaw=d * .5, arms_front=True, root_y=.012 - hop, lean=.02 * d * s)
    th = lerp(-.60, .42, s)                                       # elbow below .. above the shoulder
    p["reach"], p["elbows"] = {}, {}
    for lab, q in (("l", -1), ("r", 1)):
        ex, ey = w + .158 * math.cos(th), y - .158 * math.sin(th)
        hx = w + .035 + .05 * b["belly"]
        p["elbows"][lab] = (q * ex, ey - hop)
        p["reach"][lab] = (q * hx, ey + math.sqrt(max(1e-4, .155 ** 2 - (ex - hx) ** 2)) - hop)
    return p


@move("flap arms bird wings slow thank you gentle respect love", "straight out to both sides", dur=2.6)
def flap_slow(t=0., d=1, who="GRANNY"):
    """the thank-you version: both arms rise straight out to the sides, slowly, and sink like the wings of a big bird."""
    s = .5 - .5 * math.cos(TAU * t / 2.6)
    b = K.CAST[who]["body"]
    w, y = b["shoulder_w"] * .5 * .985, legs(who)["sh_y"]
    p = _base(d, .12, emo="smile", look=(.2 * d, -.5), face_yaw=d * .25, arms_front=True, root_y=.004 - .006 * s)
    p["reach"], p["elbows"] = {}, {}
    for lab, q in (("l", -1), ("r", 1)):
        up, lo = lerp(1.02, -.30, s), lerp(1.12, -.04, s)          # angle below the horizontal, the hands lag behind
        ex, ey = w + .160 * math.cos(up), y + .160 * math.sin(up)
        p["elbows"][lab] = (q * ex, ey)
        p["reach"][lab] = (q * (ex + .150 * math.cos(lo)), ey + .150 * math.sin(lo))
    return p


@move("eyes closed shut trust wait listen smile calm help", "at the sides", dur=3.)
def eyes_shut(t=0., d=1, who="GRANNY", emo="smile"):
    """stands with closed eyes and a small smile, face a little up."""
    s = math.sin(TAU * t / 3.)
    return _base(d, .30, emo=emo, blink=1., face_roll=-d * (.07 + .01 * s), reach=_hands_side(d, -.355 + .003 * s), root_y=.003 * s, look=(0., -.2))


@move("hide eyes cover hands dont look scared peek", "both palms over the eyes", dur=2.)
def hide_eyes(t=0., d=1, who="BEN", peek=0.):
    """both hands over the own eyes. peek 0..1: one hand slides down and an eye looks out."""
    g = legs(who)
    s = .003 * math.sin(TAU * t)
    R, y = g["head_r"], g["head_y"]
    p = _base(d, .10, emo="neutral", blink=1. if peek < .3 else 0., arms_front=True, look=(.5 * d, 0.), shrug=.010)
    p["reach"] = {"l": (-R * .40 + d * .015, y + R * .16 + s), "r": (R * .40 + d * .015, y + R * .16 + s)}
    if peek:
        a = lead(d)[0]
        p["reach"][a] = (p["reach"][a][0] + d * .02 * peek, p["reach"][a][1] + R * .75 * peek)
    w = K.CAST[who]["body"]["shoulder_w"] * .5
    ey = g["sh_y"] + .085
    p["elbows"] = {"l": (-w - .075, ey), "r": (w + .075, ey)}
    if w > .115:                                                  # wide builds: elbow where both bones have their length, pointing out
        sh = {q[0]: q for q in _shoulders(who, p)}
        for lab, sd in (("l", -1), ("r", 1)):
            _, sx, sy = sh[lab]; hx, hy = p["reach"][lab]
            L = math.hypot(hx - sx, hy - sy); q = math.sqrt(max(0., .168 ** 2 - L * L / 4))
            nx, ny = -(hy - sy) / L, (hx - sx) / L
            q = q if nx * sd > 0 else -q
            p["elbows"][lab] = ((sx + hx) / 2 + nx * q, (sy + hy) / 2 + ny * q)
    return p


def _shoulders(who, p):
    """(label, x, y) of both shoulder joints of a pose, in H from the floor point"""
    r = M.probe(who, 0., 0., {k: v for k, v in p.items() if k not in ("elbows", "_rot")}, 0., 1.)
    out = []
    for lab in "lr":
        a = min(r["arms"], key=lambda q: math.dist(q[2], r["hands"][lab]))
        out.append((lab, a[0][0] / r["h"], a[0][1] / r["h"]))
    return out


ROPE_Y = -.985                                                    # the gripping hand above the floor point (H)


@move("hang rope one hand danger dangle kick cliff balloon", "one hand on the rope above the head", dur=1.8, air=True, best=("ROSIE",))
def hang_rope(t=0., d=1, who="ROSIE", both=False):
    """hangs on a rope by one hand, the other arm out for balance, legs kick. Put her there with x, floor = X.hang_at(who, rope_x, rope_y, d, scale)."""
    s, z = math.sin(TAU * t / 1.8), math.sin(TAU * t / .9)
    a, bk = lead(d)
    p = _base(d, .40, emo="scared", mouth=.55, look=(.3 * d, .7), arms_back=False, lean=-d * .05 + .03 * s)
    p["reach"] = {a: (d * .155, ROPE_Y), bk: (d * .165, ROPE_Y + .10) if both else (-d * (.27 + .012 * s), -.58)}
    p["_long"] = () if both else (bk,)
    p["ankles"] = {a: (d * (.10 + .05 * z), -.12 - .05 * max(0., z)), bk: (-d * (.02 + .05 * z), -.10 - .05 * max(0., -z))}
    return _roll(_air(p, 0., (0., 0.)), .5, d)


def hang_at(who, gx, gy, d=1, scale=1., t=0., both=False):
    """(x, floor) that puts the gripping hand of hang_rope on the rope point (gx, gy)"""
    r = probe(who, 0., 0., M.pose("hang_rope", t, d, who, both=both), t, scale)
    hx, hy = r["hands"][lead(d)[0]][:2]
    return gx - hx, gy - hy


# --------------------------------------------------------------------------------- the sleep mask with the drawn-on eyes
MASK_COL = "f3e3b5"


def draw_mask(c, w, h, eyes=True, col=MASK_COL, back=False):
    """the mask itself round (0, 0), w x h: used by the worn one and by ob.sleep_mask"""
    c.new_path(); c.move_to(-w * .5, -h * .10)
    c.curve_to(-w * .5, -h * .62, -w * .12, -h * .50, 0, -h * .40); c.curve_to(w * .12, -h * .50, w * .5, -h * .62, w * .5, -h * .10)
    c.curve_to(w * .5, h * .62, w * .14, h * .60, 0, h * .18); c.curve_to(-w * .14, h * .60, -w * .5, h * .62, -w * .5, -h * .10); c.close_path()
    _rgb(c, I.dark(K.C(col), .12) if back else col); c.fill_preserve(); _rgb(c, "6a5638"); c.set_line_width(w * .022); c.stroke()
    c.save(); c.scale(.88, .84); c.new_path(); c.move_to(-w * .5, -h * .10)
    c.curve_to(-w * .5, -h * .62, -w * .12, -h * .50, 0, -h * .40); c.curve_to(w * .12, -h * .50, w * .5, -h * .62, w * .5, -h * .10)
    c.curve_to(w * .5, h * .62, w * .14, h * .60, 0, h * .18); c.curve_to(-w * .14, h * .60, -w * .5, h * .62, -w * .5, -h * .10)
    c.restore(); _rgb(c, "a88c58", .8); c.set_line_width(w * .010); c.set_dash([w * .03, w * .025]); c.stroke(); c.set_dash([])
    if not eyes or back:
        return
    for x, k in ((-.255, 1.18), (.245, .86)):                     # felt-tip eyes, one bigger, both a little wrong
        ex, ey, r = x * w, -h * .03, h * .25 * k
        I.ell(c, ex, ey, r * 1.12, r); _rgb(c, "fffdf4"); c.fill_preserve(); _rgb(c, "1d1b26"); c.set_line_width(w * .026); c.stroke()
        I.ell(c, ex + r * .15, ey - r * .05, r * .46, r * .50); _rgb(c, "1d1b26"); c.fill()
        I.ell(c, ex + r * .02, ey - r * .24, r * .15, r * .15); _rgb(c, "ffffff"); c.fill()
        for j in (-1, 0, 1):
            a = -math.pi / 2 + j * .45
            _line(c, [(ex + r * 1.15 * math.cos(a), ey + r * 1.02 * math.sin(a)), (ex + r * 1.55 * math.cos(a), ey + r * 1.42 * math.sin(a))], "1d1b26", w * .018)


def wear_mask(p, k=1., up=0.):
    """sleep mask on the face of pose p (or over=lambda p: X.wear_mask(p)): up 0 on the eyes .. 1 pushed up on the forehead, k = 0..1 slides on from below"""
    if k <= 0:
        return p

    def fn(c, th):
        phi = math.radians(lerp(-2, 40, up) - 60 * (1 - k))
        x, y, z = K._sph(0., phi, 1.02, th)
        co = max(.25, abs(z) if z > 0 else .25)
        c.save(); c.new_path(); c.arc(0, 0, 1.13, 0, TAU); c.clip()
        for sd in (-1, 1):                                        # elastic round the head
            pts = [K._sph(sd * math.radians(a), phi, 1.03, th) for a in range(40, 100, 6)]
            pts = [(a_, b_) for a_, b_, z_ in pts if z_ > -.02]
            if len(pts) > 1:
                _line(c, pts, "7a6440", .115); _line(c, pts, "f7efdc", .075)
        c.translate(x, y); c.scale(co, 1)
        draw_mask(c, 1.62, .78)
        c.restore()
    q = overlay(dict(p), fn)
    if up < .5 and k > .6:
        q["blink"] = 1.
    return q


@move("mask put on eyes one hand trust close pocket", "leading hand brings the mask to the eyes", loop=False, dur=1.1, best=("ROSIE",))
def mask_on(t=0., d=1, who="ROSIE", base=None):
    """1.1 s: the leading hand comes up from the pocket with the mask and pulls it over the eyes (on at .75 s). base = another pose (hanging)
    whose free arm does it: X.mask_on(t, d, who, base=M.pose('hang_rope', t, d, who), arm='l')."""
    return mask_arm(base or _base(d, .30, emo="focused" if t < .6 else "smile", look=(.3 * d, .3), reach=_hands_side(d)), t, d, who, lead(d)[0])


def mask_arm(p, t, d, who, arm):
    """the arm `arm` of ANY pose puts the mask on during t 0..1.1 (hang_rope: arm = lead(d)[1])"""
    p = dict(p, reach=dict(p["reach"]))
    g = legs(who)
    sd = 1 if arm == "r" else -1
    dy = p.get("root_y", 0.)
    on = ease(seg(t, .42, .75))                                     # the fist holds the outer edge of the mask all the way up
    low, face_ = (sd * .13, -.36 + dy), (sd * g["head_r"] * lerp(.52, .86, on), g["head_y"] + g["head_r"] * lerp(.92, .10, on) + dy)
    k, back = ease(seg(t, .16, .42)), ease(seg(t, .85, 1.1))
    p["arms_front"] = .16 < t < .98
    p["reach"][arm] = lerp(lerp(lerp(p["reach"][arm], low, ease(seg(t, 0., .18))), face_, k), p["reach"][arm], back)
    p["_long"] = tuple(q for q in p.get("_long", ()) if q != arm)
    p.pop("elbows", None)
    return wear_mask(p, on)


# --------------------------------------------------------------------------------- crowds
def _sit_shut(p, who, ph):
    p.update(blink=1., emo="smile", face_roll=-.05)


def _sit_up(p, who, ph):
    p.update(look=(.1, -1.), emo="surprise", mouth=.35, face_roll=-.10)


def _sit_flap(p, who, ph):
    q = _flap(0., 1, who, .5 + .5 * math.sin(TAU * ph * 2), "happy", .5, 0.)
    dy = p.get("root_y", 0.) + (.127 if p.get("sit") else 0.)
    for key in ("reach", "elbows"):
        p[key] = {a: (x, y + dy) for a, (x, y) in q[key].items()}
    p.update(emo="happy", mouth=.5)


def _sit_flap_slow(p, who, ph):
    q = flap_slow(ph * 2.6, 1, who)
    dy = p.get("root_y", 0.) + (.127 if p.get("sit") else 0.)
    for key in ("reach", "elbows"):
        p[key] = {a: (x, y + dy) for a, (x, y) in q[key].items()}
    p.update(emo="smile", look=(.1, -.6))


@move("look up sky wonder surprise crowd watch ship", "at the sides", dur=3.)
def look_up(t=0., d=1, who="BEN", emo="surprise"):
    """head back, mouth a little open: something is up there."""
    s = math.sin(TAU * t / 3.)
    return _base(d, .42, emo=emo, mouth=.30 + .05 * s, look=(.25 * d, -1.), face_roll=-d * (.20 + .01 * s), lean=-d * .03, reach=_hands_side(d, -.355 + .003 * s))


def add_states():
    """the crowd states of this module: yawn, eyes_shut, look_up, flap, flap_slow (A.Audience, A.member, A.group take moves). Already done on import."""
    add_state("eyes_shut", "eyes_shut", 1 / 3., 6, _sit_shut)
    add_state("look_up", "look_up", 1 / 3., 6, _sit_up)
    add_state("flap", "flap", 1 / .70, 10, _sit_flap)
    add_state("flap_slow", "flap_slow", 1 / 2.6, 12, _sit_flap_slow)


add_states()


# --------------------------------------------------------------------------------- two in the air (x, floor = under the first one's feet, as if upright)
@pair("fly hand in hand together sky sister friend love happy two", ("BEN", "ROSIE"), 4., True, hands="inner hands", travel=True)
def fly_hands(c, x, floor, t, d, scale, who=("BEN", "ROSIE"), mask=False, emo=("happy", "happy"), rise=0.):
    """hand in hand through the air: the first flies ahead and pulls the second one behind; both float up and down a little out of step.
    mask=True: the second wears the sleep mask. rise = radians nose up. The pair stays at x: move it yourself."""
    p1, p2 = who
    H1, H2 = K.height(p1, scale), K.height(p2, scale)
    s, z = math.sin(TAU * t / 4.), math.sin(TAU * t / 4. - .9)
    a, bk = lead(d)
    b1, b2 = (glide(t, d, w, emo=e) for w, e in zip(who, emo))
    b1["_rot"], b2["_rot"] = d * (1.02 - rise), d * (.98 - rise)
    b1.pop("_off"), b2.pop("_off")
    b1["face_roll"], b1["face_yaw"] = -d * .60, d * .55
    b2["face_roll"] = -d * .70
    f1 = floor - .05 * H1 * s
    b1["reach"] = {a: (d * .165, -.41), bk: (-d * .135, -.44)}
    b1.pop("_long", None)
    r1 = probe(p1, x, f1, b1, t, scale)
    g = tuple(r1["hands"][bk][:2])                               # his trailing hand holds her leading hand
    b2["reach"] = {a: (d * .285, -.735), bk: (-d * .135, -.43)}
    b2.pop("_long", None)
    r2 = probe(p2, 0., 0., b2, t, scale)
    hx, hy = r2["hands"][a][:2]
    x2, f2 = g[0] - hx, g[1] - hy
    if mask:
        b2 = wear_mask(b2)
    r = _out(c, t, scale, [(p2, x2, f2, b2), (p1, x, f1, b1)], touch=[("hands", p2, a, g), ("hands", p1, bk, g)])
    _hand(c, p2, r[p2], a)
    return r


@pair("fly carry under arms air rescue child old man lift two", ("BEN", "LROSIE"), 3., True, hands="under the arms", travel=True)
def fly_carry(c, x, floor, t, d, scale, who=("BEN", "LROSIE"), emo=("focused", "happy"), shut=False, mask=False):
    """the first flies above and behind and holds the second under the arms; the legs of the second dangle. shut=True: closed eyes (Alder)."""
    p1, p2 = who
    A._strong(p1, p2, "fly_carry", .70)
    H1, H2 = K.height(p1, scale), K.height(p2, scale)
    a, bk = lead(d)
    s = math.sin(TAU * t / 3.)
    b2 = _base(d, .18, emo=emo[1], mouth=.35, face_yaw=d * .4, arms_front=True, look=(.4 * d, .2), blink=1. if shut else 0., lean=.02 * s)
    w = K.CAST[p2]["body"]["shoulder_w"] * .5
    sh = legs(p2)["sh_y"]
    b2["reach"] = {a: (d * (w + .16), sh + .06), bk: (-d * (w + .14), sh + .09)}
    b2["ankles"] = {a: (d * (.075 + .02 * s), -.075), bk: (-d * (.02 - .015 * s), -.055)}
    _roll(_air(b2, d * .10, (0., 0.)), .5, d)
    if mask:
        b2 = wear_mask(b2)
    f2 = floor - .03 * H2 * s
    r2 = probe(p2, x, f2, b2, t, scale)
    pits = {a: on_body(r2, d, .075, .060), bk: on_body(r2, d, .075, -.075)}
    b1 = _base(d, .95, emo=emo[0], look=(.7 * d, .4), face_roll=-d * .40, reach={a: (d * .22, -.42), bk: (d * .12, -.40)})
    big = hm(p2) > .85 * hm(p1)                                  # a grown-up: he hangs beside the head, not behind it
    _air(_wind(b1, d, p1, t), d * (.30 if big else .82), (0., 0.))
    if big:
        b1["face_roll"] = -d * .05
    mid = ((pits[a][0] + pits[bk][0]) / 2, (pits[a][1] + pits[bk][1]) / 2)
    hx, hy, R2 = r2["head"]
    x1, f1 = at_shoulder(p1, mid[0] - d * (.290 if big else .150) * H1, mid[1] - .10 * H1 if big else min(mid[1] - .235 * H1, hy - R2 * .2), b1, scale)
    b1 = touch(b1, p1, x1, f1, scale, **pits)
    r = _out(c, t, scale, [(p1, x1, f1, b1), (p2, x, f2, b2)], touch=[("under the arm", p1, bk, pits[bk])])
    redraw_arm(c, p1, r[p1], bk)
    r["over"] = [(p1, bk)]
    return r


@pair("catch air fall rescue save fly arms sister hero two", ("BEN", "ROSIE"), 2.4, False, hands="under back and knees from .8 s", travel=True)
def air_catch(c, x, floor, t, d, scale, who=("BEN", "ROSIE"), mask=True, drop_m=2.6):
    """she falls, he comes up from below and has her at t = .8 s; the catch gives way softly, then they rise. x, floor = where he is at the catch."""
    p1, p2 = who
    A._strong(p1, p2, "air_catch")
    H1, H2, m = K.height(p1, scale), K.height(p2, scale), ppm(scale)
    a, bk = lead(d)
    T = .8
    u = t - T
    # his way: up from below, dips at the catch, rises again (metres)
    y1 = lerp(3.4, 0., math.sin(clamp(t / T) * math.pi / 2)) if u < 0 else .30 * math.exp(-3.2 * u) * math.sin(5.2 * u) - 1.1 * ease(seg(u, .35, 1.6)) * u
    x1 = x - d * .9 * m * (1 - ease(clamp(t / T))) if u < 0 else x + d * .35 * m * ease(seg(u, .2, 1.6))
    f1 = floor + y1 * m
    b1 = _base(d, .70, emo="focused" if u < .5 else "happy", face_yaw=d * .5, look=(.3 * d, -.9 if u < 0 else .3), lean=-d * .06, reach={a: (d * .28, -.60), bk: (d * .10, -.52)})
    _wind(b1, d, p1, t)
    _air(b1, d * lerp(.34, .10, ease(seg(u, -.2, .4))), (0., 0.))
    r1 = probe(p1, x1, f1, b1, t, scale)
    b2 = _base(d, .75, emo="smile", face_yaw=d * .35, face_roll=d * .28, look=(-.2 * d, -.4), reach={a: (d * .16, -.52), bk: (d * .07, -.50)})
    leg = K.CAST[p2]["body"]["leg_len_ratio"]
    b2["ankles"] = {a: (d * .165, -.125), bk: (d * .150, -.110)}
    b2["knees"] = {a: (d * .115, -leg * .72), bk: (d * .100, -leg * .70)}
    b2.update(_rot=-d * 1.12, _mq_air=True, no_shadow=True, _cape=False)
    free = fall_calm(t, d, p2, False)
    k = ease(seg(u, -.12, .16))
    for key in ("reach", "ankles"):
        b2[key] = {q: lerp(free[key][q], b2[key][q], k) for q in "lr"}
    if k < 1:
        b2.pop("knees")
    ox, oy = K.hip_of(p2, 0., 0., H2, b2)
    hold = (r1["collar"][0] + d * .10 * H1, r1["collar"][1] + .215 * H1)
    if u < 0:                                                     # she reaches the hold point exactly at T with her own falling speed
        r0 = probe(p1, x, floor, dict(b1, _rot=d * lerp(.34, .10, ease(seg(0., -.2, .4)))), T, scale)
        hold0 = (r0["collar"][0] + d * .10 * H1, r0["collar"][1] + .215 * H1)
        w_ = ease(seg(u, -.10, 0.))
        fall = (hold0[0], hold0[1] - (drop_m * (1 - (t / T) ** 1.35)) * m)
        hold = lerp(fall, hold, w_)
    x2, f2 = hold[0] - ox, hold[1] - oy
    b2p = wear_mask(b2) if mask else b2
    if u >= -.001:
        r2 = probe(p2, x2, f2, b2, t, scale)
        under = lambda q: (q[0], q[1] + .060 * H2)
        kn = r2["knees"][bk]
        full = touch(b1, p1, x1, f1, scale, **{bk: under(lerp(r2["collar"], r2["hip"], .45)), a: under(kn)})
        g = ease(seg(u, 0., .14))
        b1["reach"] = {q: lerp(b1["reach"][q], full["reach"][q], g) for q in "lr"}
    r = _out(c, t, scale, [(p1, x1, f1, b1), (p2, x2, f2, b2p)])
    if u >= .1:
        _hand(c, p1, r[p1], bk), _hand(c, p1, r[p1], a)
    r["caught"] = u >= 0
    return r


# =================================================================================================== running, falling, carrying
def arm_to(p, who, x, floor, scale, lab, goal, k=1., soft=False):
    """bring ONE arm of any pose (also a running one) k of the way to a world point; the other arm keeps its own swing"""
    if k <= 0:
        return p
    H = K.height(who, scale)
    r = probe(who, x, floor, p, 0., scale)
    cur = K.local(r["hands"][lab][:2], who, x, floor, H, p)
    q = touch(dict(p, reach={**(p.get("reach") or {}), lab: cur}), who, x, floor, scale, **{lab: goal})
    out = dict(p, reach={**(p.get("reach") or {}), lab: lerp(cur, q["reach"][lab], k)})
    if out.get("elbows"):
        out["elbows"] = {a: v for a, v in out["elbows"].items() if a != lab}
    if soft and k > .8:                                          # an arm held out BEHIND the body: a soft bend toward the back of the head side
        sh = K.local(arm_of(r, lab)[0][:2], who, x, floor, H, p)
        q = out["reach"][lab]
        L = max(math.dist(sh, q), 1e-6)
        f, ux, uy = math.copysign(1, math.sin(p["motion_yaw"])), (q[0] - sh[0]) / L, (q[1] - sh[1]) / L
        out["elbows"] = {**(out.get("elbows") or {}), lab: (sh[0] + ux * L / 2 - f * .02 * uy, sh[1] + uy * L / 2 + f * .02 * ux)}
    return out


def _sack_prop(c, q):
    r, H, d = q["r"], q["H"], q["d"]
    (lx, ly), (rx, ry) = sorted(tuple(h[:2]) for h in r["hands"].values())
    fy = max(a[1] for a in r["ankles"].values()) + .050 * H
    w = (rx - lx) * .5 + .02 * H
    cx, ty = (lx + rx) / 2, (ly + ry) / 2 - .02 * H
    c.new_path(); c.move_to(cx - w, ty)
    c.curve_to(cx - w * 1.20, (ty + fy) / 2, cx - w * 1.15, fy, cx - w * .75, fy); c.curve_to(cx - w * .3, fy + .012 * H, cx + w * .3, fy + .012 * H, cx + w * .75, fy)
    c.curve_to(cx + w * 1.15, fy, cx + w * 1.20, (ty + fy) / 2, cx + w, ty); c.curve_to(cx + w * .4, ty + .03 * H, cx - w * .4, ty + .03 * H, cx - w, ty); c.close_path()
    _rgb(c, "c9a26b"); c.fill_preserve(); _rgb(c, "5f4526"); c.set_line_width(max(1.4, .0065 * H)); c.stroke()
    for u in (-.55, -.1, .4):
        c.new_path(); c.move_to(cx + u * w, ty + .06 * H); c.curve_to(cx + u * w * 1.3, (ty + fy) / 2, cx + u * w * 1.2, fy - .06 * H, cx + u * w * .9, fy - .03 * H); _rgb(c, "9c7743"); c.set_line_width(max(1., .004 * H)); c.stroke()
    _hand(c, q["who"], r, "l"), _hand(c, q["who"], r, "r")


HOP = .62


@move("hop sack jump race sports fun bag", "both hold the sack at the hips", travel=True, dur=HOP, prop="a sack over the legs", post=_sack_prop)
def sack_hop(t=0., d=1, who="BEN", stride=.52):
    """hops in a sack: squash, both feet off the ground together, land. props=True draws the sack. travel=False hops on the spot (also a mover in the stopped world)."""
    u = (t / HOP) % 1
    n = math.floor(t / HOP)
    f = seg(u, .30, .82)                                          # flight
    h = .15 * 4 * f * (1 - f)
    k = .055 * bell_(seg(u, .05, .30)) + .045 * bell_(seg(u, .82, 1.))
    p = _base(d, .50, emo="focused", mouth=.35 if f in (0., 1.) else .6, look=(.7 * d, 0.), lean=d * (.06 + 1.1 * k), travel=d * stride * (n + f))
    w = K.CAST[who]["body"]["shoulder_w"] * .5
    dy = k - h
    p["root_y"] = dy
    p["ankles"] = {q: (x, y - h) for q, (x, y) in I._rest_ankles(p["motion_yaw"]).items()}
    p["foot_roll"] = {q: d * .35 * bell_(f) for q in "lr"}
    p["reach"] = {"l": (-w - .055 + d * .02, -.415 + dy), "r": (w + .055 + d * .02, -.415 + dy)}
    p["_holding"] = True
    if 0 < f < 1:
        p.update(_mq_air=True)
    else:
        p["stance"] = ("l", "r")
    return p


@move("pant tired breathless hands knees exhausted run bend wheeze", "one on each knee", dur=1.1)
def pant(t=0., d=1, who="BEN"):
    """bent over with the hands on the knees, gasping for air."""
    s = math.sin(TAU * t / 1.1)
    a, bk = lead(d)
    p = _base(d, .95, emo="sad", mouth=.45 + .3 * s, lean=d * (.70 + .035 * s), root_y=.045 + .004 * s, face_roll=-d * .30, look=(.5 * d, .3), fx={"sweat"}, _holding=True)
    kn = legs(who)["knee"]
    p["ankles"] = {a: (d * .085, -SOLE), bk: (-d * .045, -SOLE)}
    p["reach"] = {a: (d * front(who, .175), -kn - .045), bk: (d * front(who, .085), -kn - .040)}
    return p


@move("walk tired noodle legs weak slow finish line stagger exhausted", "hanging, swaying", travel=True, dur=2.4)
def tired_walk(t=0., d=1, who="BEN"):
    """the walk over the line: knees like noodles, body sways, head hangs, arms dangle; slow."""
    p = M.walk(t * .56, d, who, emo="sad")
    v = .56
    s = math.sin(TAU * t / 2.4)
    p["_vel"] = (p.get("_vel", (0., 0.))[0] * v, 0.)
    p.pop("la", None), p.pop("ra", None)
    a, bk = lead(d)
    p.update(lean=d * .16 + .05 * s, root_y=p["root_y"] + .022, face_roll=d * .10 + .06 * s, mouth=.4 + .15 * s, look=(.3 * d, .6), fx={"sweat"},
             reach={a: (d * (.21 + .03 * s), -.375), bk: (-d * (.02 - .03 * s), -.36)})
    return p


@move("start block crouch race ready gun track sprint low", "both on the ground before the line", dur=3.)
def start_block(t=0., d=1, who="BEN", up=0.):
    """on the marks: hands on the ground, one knee down. up 0..1 = "set": the hips rise. Then cut or blend into sprint."""
    s = .004 * math.sin(TAU * t / 3.)
    a, bk = lead(d)
    leg = K.CAST[who]["body"]["leg_len_ratio"]
    p = _base(d, 1.15, emo="focused", look=(.8 * d, .1), lean=d * lerp(1.08, 1.32, up), root_y=lerp(leg - .215, leg - .30, up) + s, face_roll=-d * .55, _holding=True)
    p["ankles"] = {a: (d * .02, -SOLE - .02), bk: (-d * .20, -SOLE - .035)}
    p["foot_roll"] = {a: d * .5, bk: d * .8}
    p["reach"] = {a: (d * .345, -.045), bk: (d * .285, -.040)}
    p["_mq_air"] = True                                           # on the balls of the feet
    return p


@move("trip fall stumble forward laces run face down", "thrown forward", loop=False, dur=1.1, travel=True, air=True)
def trip(t=0., d=1, who="OMAR"):
    """runs, the foot catches (t = .18 s), flies forward and lands flat on the face at .62 s. Path included: ends .75 H further on."""
    v = M.pose("run", .2, d, who)
    v0 = abs(v["_vel"][0])
    r0 = M.pose("run", max(0., t if t < .18 else .18), d, who)
    base = M.pose("run", 0., d, who)["travel"]
    if t < .18:
        r0["travel"] -= base
        r0["_off"] = (0., 0.)
        return r0
    x0 = r0["travel"] - base
    k = seg(t, .18, .62)
    f = face_down(max(0., t - .62), d, who)
    leg = K.CAST[who]["body"]["leg_len_ratio"]
    q = dict(r0, travel=0., _off=(0., 0.), _rot=0.)
    r = probe(who, 0., 0., {z: w for z, w in q.items()}, 0., 1.)
    q["reach"] = {z: (r["hands"][z][0] / r["h"], r["hands"][z][1] / r["h"]) for z in "lr"}
    q.pop("la", None), q.pop("ra", None)
    p = _mix(q, f, ease(k), who)
    p["_rot"] = lerp(0., f["_rot"], ease(k))
    p["travel"] = x0 + d * (.70 * math.sin(k * math.pi / 2) + .05 * ease(seg(t, .62, 1.)))
    p.pop("stance", None)
    p["_off"] = (0., lerp(0., f["_off"][1], k * k))
    p.update(emo="shock" if t < .7 else "sad", mouth=.7 if t < .7 else 0., _mq_air=True, no_shadow=True, _cape=False, blink=0. if t < .55 else f.get("blink", 0.))
    return p


@move("lie face pavement legs pedal run funny exhausted stop time", "flat beside the head", dur=JOG_T, air=True)
def floor_run(t=0., d=1, who="BEN"):
    """face on the pavement, but the legs still run, so the world stays stopped."""
    p = face_down(2., d, who)
    u = t / JOG_T
    p.pop("knees", None)
    for lab, off in zip(lead(d), (0., .5)):
        s = .5 + .5 * math.sin(TAU * (u + off))
        p["ankles"][lab] = (-d * (.02 + .17 * s), -SOLE - .015 - .14 * s)
        p["foot_roll"][lab] = d * (1.2 + .8 * s)
    p.update(blink=1., mouth=.25, _off=(0., p["_off"][1] - .006 * abs(math.sin(TAU * u))))
    return p


@move("crawl hands knees ground weak move slow", "on the ground in turn", travel=True, dur=1.6)
def crawl(t=0., d=1, who="BEN", emo="sad"):
    """on hands and knees, slowly forward."""
    u = t / 1.6
    a, bk = lead(d)
    leg = K.CAST[who]["body"]["leg_len_ratio"]
    v = .30
    p = _base(d, 1.15, emo=emo, lean=d * 1.18, root_y=leg - .205, face_roll=-d * .62, look=(.6 * d, .2), travel=d * v * u, _holding=True, _mq_air=True)
    p["reach"], p["ankles"], p["knees"] = {}, {}, {}
    for lab, off in ((a, 0.), (bk, .5)):
        w = (u + off) % 1
        x = v * (.25 - w * .5) if False else v * ((.5 - w / .6) if w < .6 else (-.5 + (w - .6) / .4)) * .6
        lift = .035 * bell_(seg(w, .6, 1.))
        near = 0. if lab == a else -.035
        p["reach"][lab] = (d * (.315 + near + x), -.045 - lift)
        z = (w + .5) % 1
        xk = v * ((.5 - z / .6) if z < .6 else (-.5 + (z - .6) / .4)) * .6
        p["knees"][lab] = (d * (.03 + xk), -.055 - .4 * lift)
        p["ankles"][lab] = (d * (-.135 + xk), -.030)
    p["foot_roll"] = {q: d * 1.2 for q in "lr"}
    return p


def _duo(c, t, scale, people, frozen_=(), over=(), touch_=()):
    """like la_acting._out, but the people named in frozen_ are painted violet (they belong to the stopped world)"""
    rigs = {}
    for who, x, f, p in people:
        if who in frozen_:
            box = {}
            frozen(c, lambda q: box.update(r=_d(q, who, x, f, p, t, scale)))
            rigs[who] = box["r"]
        else:
            rigs[who] = _d(c, who, x, f, p, t, scale)
    for who, lab in over:
        if who in frozen_:
            frozen(c, lambda q: redraw_arm(q, who, rigs[who], lab))
        else:
            redraw_arm(c, who, rigs[who], lab)
    rigs["order"], rigs["over"] = [q[0] for q in people], list(over)
    rigs["touch"] = [(n, rigs[w]["hands"][lab], goal) for n, w, lab, goal in touch_]
    return rigs


def _legs_on(gait, t, d, who, yaw):
    """leg keys, bounce and travel (H) of a carrier: jog (on the spot) | run | walk | stand"""
    if gait == "jog":
        leg, dy = _jog_legs(t, d, who, yaw, .7)
        return dict(leg), dy, 0.
    if gait == "stand":
        return {}, 0., 0.
    q = M.walk(t, d, who, speed=1.) if gait == "walk" else M.run(t, d, who, speed=.8)
    keep = {k: q[k] for k in ("ankles", "foot_roll", "stance", "_mq_air") if k in q}
    return keep, q.get("root_y", 0.) * (1. if gait == "walk" else .6), q["travel"]


@pair("carry back heavy big man drag shoes rescue piggyback strong stop time two", ("ROSIE", "X21:adult:m"), JOG_T * 4, True, hands="hold his arms on the chest", travel=True)
def carry_heavy(c, x, floor, t, d, scale, who=("ROSIE", "X21:adult:m"), gait="jog", stiff=True, emo=("focused", "shock")):
    """a big one lies on the back of a small one, arms over the shoulders, his shoes drag on the ground. gait jog (on the spot) | walk | run | stand;
    stiff=True: he belongs to the stopped world and is violet. rigs['travel'] in px. The other way round (big carries small): piggyback."""
    p1, p2 = who
    if hm(p1) < .55 * hm(p2):
        raise ValueError(f"carry_heavy: {p1} is too small for {p2}")
    if hm(p2) < .80 * hm(p1):
        raise ValueError(f"carry_heavy: {p2} is too small to drag the shoes; use piggyback")
    H1, H2 = K.height(p1, scale), K.height(p2, scale)
    a, bk = lead(d)
    leg, dy, tr = _legs_on(gait, t, d, p1, 1.0)
    x1 = x + tr * H1
    b1 = _base(d, 1.0, emo=emo[0], mouth=.3 + .2 * math.sin(TAU * t / JOG_T / 2) ** 2, lean=d * .50, root_y=.030 + dy, face_roll=-d * .28, look=(.7 * d, .1), fx={"sweat"}, _holding=True, **leg)
    b1["reach"] = _hands_side(d)
    r1 = probe(p1, x1, floor, b1, t, scale)
    b2 = _base(d, 1.0, emo=emo[1], mouth=.4, look=(.5 * d, -.2), face_roll=-d * .30, face_yaw=d * .7, reach={a: (d * .20, -.62), bk: (d * .18, -.60)})
    b2["ankles"] = {a: (d * .012, -SOLE), bk: (-d * .030, -SOLE - .012)}
    _roll(b2, .75, d)
    b2.update(_mq_air=True, no_shadow=True, _cape=False)
    n = (half(p1) * .55 + half(p2) * .62) * ppm(scale)            # chest on the back
    ux, uy = K._unit(r1["hip"][0] - r1["collar"][0], r1["hip"][1] - r1["collar"][1])
    sx, sy = r1["collar"][0] + ux * .045 * H1 - d * uy * n, r1["collar"][1] + uy * .045 * H1 - abs(ux) * n * 1.0
    L = (-legs(p2)["sh_y"] + .035) * H2
    ang = math.acos(clamp((floor - sy) / L, -1, 1)) if floor - sy < L else .12
    b2["_rot"] = d * min(1.25, ang)
    x2, f2 = at_shoulder(p2, sx, sy, b2, scale)
    chest = {a: on_body(r1, d, .10, .085), bk: on_body(r1, d, .125, .060)}
    b2 = touch(b2, p2, x2, f2, scale, **chest)
    b1 = touch(b1, p1, x1, floor, scale, **{a: on_body(r1, d, .125, .10), bk: on_body(r1, d, .155, .075)})
    r = _duo(c, t, scale, [(p2, x2, f2, b2), (p1, x1, floor, b1)], (p2,) if stiff else (), [(p2, bk), (p1, bk)])
    r["travel"] = tr * H1
    return r


@pair("carry under arms lift stiff frozen rescue set down stop time child two", ("BEN", "MOM"), JOG_T * 4, True, hands="under the arms", travel=True)
def carry_under(c, x, floor, t, d, scale, who=("BEN", "MOM"), gait="jog", stiff=True, pose2=None, emo=("focused", "shock"), lift=None):
    """holds somebody stiff under the arms from behind and runs; the other one keeps the shape he had when the world stopped (default: a sitter).
    pose2 = any other pose, e.g. M.pose('walk', .3, d, 'LBEN'). lift = feet above the floor (m): 0 when he sets them down, None = as high as is natural for him (a child hangs before his chest). rigs['travel'] in px."""
    p1, p2 = who
    if hm(p1) < .62 * hm(p2):
        raise ValueError(f"carry_under: {p1} is too small for {p2}; use carry_heavy")
    H1, H2, m = K.height(p1, scale), K.height(p2, scale), ppm(scale)
    a, bk = lead(d)
    leg, dy, tr = _legs_on(gait, t, d, p1, .95)
    x2 = x + tr * H1 + d * .20 * m
    b2 = dict(pose2 or chair_pose(0., d, p2, emo[1]))
    for q in ("travel", "stance", "_vel"):
        b2.pop(q, None)
    b2.update(_mq_air=True, no_shadow=True, _cape=False, _rot=-d * .10)
    if lift is None:
        y2 = -on_body(probe(p2, 0., 0., b2, t, scale), d, .08, 0.)[1]      # height of the armpits when the feet stand on the floor
        lift = max(.05, (-legs(p1)["sh_y"] * H1 - .20 * H1 - y2) / m)
    f2 = floor - lift * m + dy * H1 * .8
    r2 = probe(p2, x2, f2, b2, t, scale)
    pit = {a: on_body(r2, d, .070, .070), bk: on_body(r2, d, .080, -.045)}
    b1 = _base(d, .95, emo=emo[0], mouth=.2, look=(.6 * d, -.1), root_y=dy, face_yaw=d * .30, face_roll=-d * .10, _holding=True, **leg)      # his face looks past the head before him
    # he bends the knees or the back until his shoulders are at the height of the armpits + .1 H
    sh = -legs(p1)["sh_y"]
    want = (floor - pit[bk][1]) / H1 + .10
    drop_ = clamp(sh - want, -.02, .42)
    b1["root_y"] += min(.12, max(0., drop_))
    rest = max(0., drop_ - .12)
    b1["lean"] = d * (-.07 if rest <= 0 else min(.95, math.acos(clamp(1 - rest / .305, -1, 1))))
    b1["reach"] = _hands_side(d)
    s = probe(p1, 0., floor, b1, t, scale)["arms"]
    sx = sum(q[0][0] for q in s) / 2
    x1 = pit[bk][0] - d * max((.25 if hm(p2) < .74 * hm(p1) else .26) * H1, (half(p1) * .75 + half(p2) * .62) * m) - sx
    b1 = touch(b1, p1, x1, floor, scale, **pit)
    r = _duo(c, t, scale, [(p1, x1, floor, b1), (p2, x2, f2, b2)], (p2,) if stiff else (), [(p1, bk)])
    r["travel"] = tr * H1
    return r


SLAP_T = .75


def _relay(c, x, floor, t, d, scale, who, emo, obj=None, after="jog"):
    p1, p2 = who
    if not .72 < hm(p1) / hm(p2) < 1.4:
        raise ValueError(f"relay: one of {who} is too small for the other")
    H1, H2, m = K.height(p1, scale), K.height(p2, scale), ppm(scale)
    a, bk = lead(d)
    T, D = SLAP_T, .55                                            # contact, braking time of the first
    u = t - T
    tr = lambda w, tau: M.pose("run", tau, d, w)["travel"]
    # the first: full speed until T, then brakes; the second: jogs, leaves at T - .12 with growing speed
    tau1 = t if u < 0 else T + D * .5 * (1 - (1 - clamp(u / D)) ** 2)
    acc = max(0., u + .12)
    tau2 = .55 * acc * acc / .5 if acc < .5 else .275 + (acc - .5) * 1.1 + .0
    b1 = M.pose("run", tau1, d, p1)
    b1.update(emo=emo[0])
    if u > .30:
        b1 = M.fit(_mix(M.fit(_free(b1, p1), p1), jog(t, d, p1, "smile", .7) if after == "jog" else M.pose(after, t, d, p1), ease(seg(u, .30, .62)), p1), p1)
        b1["_mq_air"] = True
    b2 = jog(t, d, p2, emo[1], .8)
    if acc > 0:
        b2 = _mix(b2, _free(M.pose("run", tau2, d, p2), p2), ease(acc / .30), p2)
        b2["_mq_air"] = True
    b2.update(emo=emo[1], face_yaw=d * lerp(-.35, .9, ease(seg(u, -.15, .15))), look=(-.6 * d if u < 0 else .8 * d, 0.))
    for q in (b1, b2):
        q.pop("travel", None)
    y = floor + max(shoulder_y(p1, scale) + .13 * H1, shoulder_y(p2, scale) + .13 * H2)
    y = min(y, floor + shoulder_y(p1, scale) + .22 * H1, floor + shoulder_y(p2, scale) + .22 * H2)
    g = (x, y)
    # places at the contact: both arms well stretched
    s1 = max((q[0] for q in probe(p1, 0., floor, dict(M.pose("run", T, d, p1), travel=0.), t, scale)["arms"]), key=lambda q: q[0] * d)
    s2 = min((q[0] for q in probe(p2, 0., floor, jog(T, d, p2), t, scale)["arms"]), key=lambda q: q[0] * d)
    x1T = g[0] - s1[0] - d * math.sqrt(max(0., (.285 * H1) ** 2 - (g[1] - s1[1]) ** 2))
    x2T = g[0] - s2[0] + d * math.sqrt(max(0., (.308 * H2) ** 2 - (g[1] - s2[1]) ** 2))
    x1 = x1T + (tr(p1, tau1) - tr(p1, T)) * H1
    x2T0 = x2T - (tr(p2, .55 * .12 ** 2 / .5) - tr(p2, 0.)) * H2
    x2 = x2T0 + (tr(p2, tau2) - tr(p2, 0.)) * H2
    ahead = (g[0] + d * 0. , g[1])
    k = kf(u, [(-.32, 0.), (-.03, 1.), (.05, 1.), (.26, 0.)])
    aim = (g[0] + (0. if abs(u) < .05 else 0.), g[1])
    k1, k2 = k, kf(u, [(-.45, 0.), (-.15, 1.), (.05, 1.), (.26, 0.)])
    goal1 = goal2 = aim
    if u < -.0:                                                   # before the contact each hand is still ahead of / behind the point
        goal1 = (min(aim[0] * d, (x1 + s1[0]) * d + .285 * H1) * d, aim[1])
    if u > 0:
        goal1 = (aim[0] + (x1 - x1T) * .5, aim[1]); goal2 = (max(aim[0] * d, (x2 + s2[0]) * d - .308 * H2) * d, aim[1])
    b1, b2 = arm_to(b1, p1, x1, floor, scale, a, goal1, k1), arm_to(b2, p2, x2, floor, scale, bk, goal2, k2, True)
    hit = abs(u) < 1 / 60 + 1e-6
    r = _out(c, t, scale, [(p2, x2, floor, b2), (p1, x1, floor, b1)], touch=[("palms", p1, a, g), ("palms", p2, bk, g)] if hit else ())
    if abs(u) < .06:
        _hand(c, p2, r[p2], bk)
    r["hit"], r["hit_t"] = g, T
    if obj:
        o = r[p1]["hands"][a] if u < .02 else r[p2]["hands"][bk]
        H, w = (H1, p1) if u < .02 else (H2, p2)
        obj(c, o[0], o[1], m, d)
        _hand(c, w, r[w], a if u < .02 else bk)
        r["object"] = (o[0], o[1], w)
    return r


def _free(p, who):
    """a running pose whose swinging arms are written as hand points, so that it can be blended"""
    if not ("la" in p or "ra" in p):
        return p
    r = probe(who, 0., 0., dict(p, travel=0.), 0., 1.)
    q = {k: v for k, v in p.items() if k not in ("la", "ra")}
    q["reach"] = {z: (r["hands"][z][0] / r["h"], r["hands"][z][1] / r["h"]) for z in "lr"}
    return q


@pair("relay slap hands swap race change run hand high five stop time two", ("BEN", "ROSIE"), 1.6, False, hands="palms at t = .75", travel=True)
def hand_slap(c, x, floor, t, d, scale, who=("BEN", "ROSIE"), emo=("smile", "focused"), after="jog"):
    """relay change: the first comes running, slaps the hand of the second (who jogs and looks back) at X.SLAP_T = .75 s; the second shoots off, the first
    brakes and goes on jogging on the spot (after='pant' / 'idle': a world that runs)."""
    return _relay(c, x, floor, t, d, scale, who, emo, None, after)


def baton(c, x, y, m, d=1, col="e8503f"):
    """a relay baton in the hand at (x, y)"""
    c.save(); c.translate(x, y); c.rotate(-d * .45)
    I.rrect(c, -.15 * m, -.019 * m, .30 * m, .038 * m, .016 * m); _rgb(c, col); c.fill_preserve(); _rgb(c, "4a1a18"); c.set_line_width(max(1.1, .007 * m)); c.stroke()
    for u in (-.115, .095):
        c.rectangle(u * m, -.019 * m, .02 * m, .038 * m); _rgb(c, "fff4dc"); c.fill()
    c.restore()


@pair("relay baton pass race run team give change two", ("OMAR", "BEN"), 1.6, False, hands="on the baton at t = .75", travel=True, prop="a baton")
def baton_pass(c, x, floor, t, d, scale, who=("OMAR", "BEN"), emo=("happy", "focused"), after="pant"):
    """relay race: the baton goes from hand to hand at .75 s. rigs['object'] = (x, y, owner). For "two centimetres from the hand" stop the clock at t = .70."""
    return _relay(c, x, floor, t, d, scale, who, emo, baton, after)


# =================================================================================================== hospital: moves, pairs, things worn
@move("slide down wall asleep tired sit floor exhausted sleep", "fall into the lap", loop=False, dur=1.6, prop="dust", seat="floor")
def slide_down(t=0., d=1, who="BEN"):
    """back against a wall (behind him, on the -d side): the eyes shut, he slides down to the floor and sleeps there (from 1.1 s). Also the sleeper on the stairs."""
    k = ease(seg(t, .15, 1.05))
    s = _base(d, .85, emo="neutral", reach=_hands_side(d), lean=-d * .03)
    q = _floor_sit(d, who, 0.)
    a, bk = lead(d)
    q["lean"] = -d * .04
    q["reach"] = {a: (d * .135, -.155), bk: (d * .02, -.125)}
    p = _mix(s, q, k, who)
    br = math.sin(TAU * .3 * t)
    p.update(emo="neutral", blink=ease(seg(t, .0, .25)), face_roll=d * .26 * ease(seg(t, .8, 1.3)), mouth=.12 * k, look=(0., .5), _mq_air=True, _holding=True, root_y=p["root_y"] + .003 * br * k)
    return p


@move("faint fall sideways collapse stiff knees fold unconscious", "limp", loop=False, dur=1.2, travel=True, air=True)
def faint(t=0., d=1, who="TEACHER"):
    """the eyes shut, the knees give a little, then the body tips over to the facing side and lies there (floor at .85 s). Path included."""
    k = seg(t, .22, .85)
    g = k * k
    f = face_down(max(0., t - .85) * .8, d, who)
    s = _base(d, .85, emo="shock" if t < .18 else "neutral", blink=ease(seg(t, .10, .22)), root_y=.05 * ease(seg(t, .1, .4)), reach=_hands_side(d))
    p = _mix(s, f, ease(k), who)
    ang = f["_rot"] * g
    leg = K.CAST[who]["body"]["leg_len_ratio"]
    p.update(_rot=ang, _off=(0., lerp(0., f["_off"][1], g)), travel=d * leg * math.sin(abs(min(1.5, abs(ang)))), _mq_air=True, no_shadow=True, _cape=False, blink=p.get("blink", 0.) if t < .22 else 1., mouth=0.)
    p["emo"] = s["emo"]
    return p


@move("hiccup hop jump funny waiting", "at the sides, thrown up", dur=1.3)
def hiccup(t=0., d=1, who="X9:adult:m"):
    """every 1.3 s a hiccup throws him up a little, eyes wide; in between he waits for the next one."""
    u = t % 1.3
    k = bell_(seg(u, .10, .34))
    p = _base(d, .30, emo="shock" if u < .5 else "sad", mouth=.7 * k, root_y=-.040 * k, shrug=.022 * k, look=(.3 * d, -.3 if u > .5 else 0.), face_roll=-d * .06 * k)
    p["ankles"] = {q: (x, y - .040 * k) for q, (x, y) in I._rest_ankles(p["motion_yaw"]).items()}
    h = _hands_side(d)
    p["reach"] = {q: (x * (1 + .25 * k), y - .07 * k) for q, (x, y) in h.items()}
    if k > .02:
        p["_mq_air"] = True
    return p


@move("drum play spoons music rhythm happy bang", "a stick in each hand, hits at (.27, -.44)", dur=.60)
def drum(t=0., d=1, who="X11:kid:m"):
    """drums with both hands on whatever stands before him (bed rail, bedpans): spoons or sticks go into the hands."""
    u = t / .60
    a, bk = lead(d)
    f = lambda ph: abs(math.sin(math.pi * (u + ph)))
    p = _base(d, .60, emo="happy", mouth=.6, lean=d * (.05 + .02 * math.sin(TAU * u)), face_roll=d * .07 * math.sin(TAU * u), root_y=.006 * math.sin(TAU * 2 * u))
    p["reach"] = {a: (d * front(who, .275), -.44 - .15 * f(0.)), bk: (d * front(who, .165), -.44 - .15 * f(.5))}
    return p


@move("glove teeth pull off hand hurry bite wool", "the leading hand at the mouth, the glove comes off", loop=False, dur=1.0)
def glove_teeth(t=0., d=1, who="BEN"):
    """the teeth pull the glove off: the hand goes to the mouth (.25 s), the head jerks back at .5 s, the bare hand is free. The glove: on the hand until .5 s, then
    in the teeth (p["_teeth"]) and falls."""
    g = legs(who)
    a, bk = lead(d)
    k, j = ease(seg(t, 0., .25)), ease(seg(t, .45, .62))
    p = _base(d, .55, emo="focused", mouth=.25, face_roll=d * (.08 * k - .24 * j * (1 - ease(seg(t, .75, 1.)))), look=(.7 * d, .3))
    r0 = _hands_side(d)
    top = (d * front(who, .175), g["head_y"] + g["head_r"] * 1.08)
    p["reach"] = {a: lerp(lerp(r0[a], top, k), (d * front(who, .27), -.52), j), bk: r0[bk]}
    p["_teeth"] = t > .48
    return p


@move("knit needles wool sit wait patient sister", "both before the chest, needles cross", seat="chair", dur=1.2)
def knit(t=0., d=1, who="ROSIE"):
    """sits and knits: X.knitting(c, rig, d, t) draws the needles and the mustard wool into the hands."""
    p = M.sit(t, d, who, emo="focused", hands="lap")
    s = math.sin(TAU * t / 1.2)
    a, bk = lead(d)
    p["reach"] = {a: (d * front(who, .245), -.475 + .012 * s), bk: (d * front(who, .145), -.465 - .012 * s)}
    p.update(look=(.6 * d, .7), face_roll=d * .05)
    return p


def knitting(c, r, d=1, t=0., done=.6, col="e0a92e", fingers=3):
    """needles, wool and a growing crooked glove between the hands of a rig (move knit)"""
    a, bk = lead(d)
    (x0, y0), (x1, y1), H = r["hands"][bk][:2], r["hands"][a][:2], r["h"]
    s = math.sin(TAU * t / 1.2)
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    c.new_path(); c.move_to(mx - .045 * H, my - .01 * H); c.line_to(mx + .045 * H, my - .01 * H); c.line_to(mx + .04 * H, my + (.03 + .10 * done) * H)
    c.curve_to(mx + .01 * H, my + (.05 + .10 * done) * H, mx - .02 * H, my + (.02 + .10 * done) * H, mx - .042 * H, my + (.03 + .10 * done) * H); c.close_path()
    _rgb(c, col); c.fill_preserve(); _rgb(c, "6f4d10"); c.set_line_width(max(1., .005 * H)); c.stroke()
    for i in range(3):
        yy = my + (.015 + .025 * i) * H
        _line(c, [(mx - .035 * H, yy), (mx + .035 * H, yy)], "b9841e", .004 * H)
    for sd, (hx, hy) in ((-1, (x0, y0)), (1, (x1, y1))):
        ang = -.62 * sd * d + .12 * s * sd
        dx, dy = math.sin(ang) * .13 * H, -math.cos(ang) * .13 * H
        _line(c, [(hx - dx * .3, hy - dy * .3), (hx + dx, hy + dy)], "4a4f5e", .012 * H); _line(c, [(hx - dx * .3, hy - dy * .3), (hx + dx, hy + dy)], "d9dfe8", .007 * H)
        I.ell(c, hx - dx * .36, hy - dy * .36, .011 * H, .011 * H); _rgb(c, "d9443a"); c.fill()
    _hand(c, r["who"], r, a), _hand(c, r["who"], r, bk)


@move("sway weak dizzy stand sick wobble get up", "out for balance", dur=2.)
def sway(t=0., d=1, who="BEN"):
    """on his feet again but the room turns: the whole body sways, one hand looks for something to hold."""
    s, z = math.sin(TAU * t / 2.), math.sin(TAU * t / 1. + .6)
    a, bk = lead(d)
    p = _base(d, .40, emo="sad", mouth=.15, lean=.085 * s, root_x=.018 * s, root_y=.022 + .006 * z, face_roll=.09 * s, look=(.3 * d, .4), blink=.25)
    p["reach"] = {a: (d * (.27 + .02 * s), -.50 - .02 * z), bk: (-d * .16 + .02 * s, -.40)}
    return p


@move("conduct both arms orchestra lead wave command happy", "swing in the air", dur=1.4)
def conduct(t=0., d=1, who="OMAR"):
    """leads a crowd with both arms like an orchestra."""
    s, z = math.sin(TAU * t / 1.4), math.sin(TAU * t / .7)
    w = K.CAST[who]["body"]["shoulder_w"] * .5
    p = _base(d, .14, emo="happy", mouth=.4 + .4 * abs(z), face_yaw=d * .4, arms_front=True, lean=.03 * s, look=(.4 * d, -.2), root_y=.008 + .006 * z)
    p["reach"] = {"l": (-w - .13 - .05 * s, -.74 + .11 * z), "r": (w + .13 - .05 * s, -.74 + .11 * z)}
    return p


@move("limp walk hurt crutch cast leg slow", "leading hand on the crutch at (.15, -.42)", travel=True, dur=2.2)
def limp(t=0., d=1, who="KAI"):
    """walks with a stiff leg and a crutch: X.with_crutch(c, rig, d) puts the crutch under the arm (draw it after the person)."""
    p = M.walk(t * .62, d, who, emo="neutral")
    p.pop("la", None), p.pop("ra", None)
    a, bk = lead(d)
    s = math.sin(TAU * t / 1.1)
    p["_vel"] = (p.get("_vel", (0., 0.))[0] * .62, 0.)
    p.update(lean=d * (.07 + .035 * s), reach={a: (d * front(who, .165), -.40), bk: (-d * .09, -.365 + .01 * s)})
    return p


def with_crutch(c, r, d=1, side=None):
    """a crutch from the arm pit to the floor through the hand"""
    lab = side or lead(d)[0]
    sh, _, wr = arm_of(r, lab)
    H, fl = r["h"], r["floor"]
    top = (sh[0] + d * .005 * H, sh[1] + .055 * H)
    h = math.hypot(top[0] - wr[0], top[1] - fl)
    m = h / 1.22
    XF.ob.crutch(c, wr[0], wr[1], m, at="grip", rot=math.atan2(top[0] - wr[0], fl - top[1]) * .6)
    _hand(c, r["who"], r, lab)


def leg_cast(c, r, lab, text="", col="f8f6ee", splint=False):
    """plaster cast (or a splint with two straps) round the lower leg of a drawn rig, foot included; lab "l" / "r" """
    H = r["h"]
    (kx, ky), (ax, ay) = r["knees"][lab][:2], r["ankles"][lab][:2]
    th = K.CAST[r["who"]]["body"]["leg_thick"]
    x0, y0 = lerp((kx, ky), (ax, ay), .12)
    if splint:
        ux, uy = K._unit(ax - x0, ay - y0)
        for sd in (-1, 1):
            o = sd * (th * .55 + .008) * H
            _line(c, [(x0 - uy * o, y0 + ux * o), (ax - uy * o, ay + ux * o)], "5f4526", .034 * H); _line(c, [(x0 - uy * o, y0 + ux * o), (ax - uy * o, ay + ux * o)], "d8ab6e", .024 * H)
        for u in (.2, .55, .88):
            q = lerp((x0, y0), (ax, ay), u); o = (th * .55 + .02) * H
            _line(c, [(q[0] - uy * o, q[1] + ux * o), (q[0] + uy * o, q[1] - ux * o)], "9b948a", .030 * H); _line(c, [(q[0] - uy * o, q[1] + ux * o), (q[0] + uy * o, q[1] - ux * o)], "f4f1ea", .022 * H)
        return
    w = (th * 1.28 + .012) * H
    for ww, cc in ((w + .010 * H, "8f8a7c"), (w, col)):
        c.new_path(); c.move_to(x0, y0); c.line_to(ax, ay); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(ww); _rgb(c, cc); c.stroke()
    ux, uy = K._unit(ax - x0, ay - y0)
    for u in (.25, .5, .75):
        q = lerp((x0, y0), (ax, ay), u)
        _line(c, [(q[0] - uy * w * .42, q[1] + ux * w * .42), (q[0] + uy * w * .42, q[1] - ux * w * .42 + .006 * H)], "d5d0c2", .005 * H)
    if text:
        q = lerp((x0, y0), (ax, ay), .5)
        c.save(); c.translate(*q); c.rotate(math.atan2(uy, ux) if ux >= 0 else math.atan2(-uy, -ux)); XF.ob.say(c, text, 0, 0, .15 * H, w * .5, "3f7fae"); c.restore()


def foil_blanket(c, r, d=1, t=0., col="d9dde6"):
    """rescue blanket round the shoulders of a drawn rig (stands, sits, kneels): silver outside, a gold edge; the head and the hands stay free"""
    H = r["h"]
    a = [q[0] for q in r["arms"]]
    l, rr = sorted(a, key=lambda q: q[0])
    cx, cy = r["collar"][:2]
    hx, hy = r["hip"]
    w = .055 * H
    f = .006 * H * math.sin(TAU * .6 * t)
    by = min(hy + .03 * H, r["floor"] - .02 * H)
    pts = [(cx - .06 * H, cy + .015 * H), (l[0] - w, l[1] + .01 * H), (l[0] - w * 1.7, (l[1] + by) / 2), (hx - .20 * H + f, by), (hx - .10 * H, by + .025 * H), (cx - .045 * H, (cy + by) / 2), (cx - .012 * H, cy + .10 * H)]
    pt2 = [(cx + .06 * H, cy + .015 * H), (rr[0] + w, rr[1] + .01 * H), (rr[0] + w * 1.7, (rr[1] + by) / 2), (hx + .20 * H + f, by), (hx + .10 * H, by + .025 * H), (cx + .045 * H, (cy + by) / 2), (cx + .012 * H, cy + .10 * H)]
    for k, q in enumerate((pts, pt2)):
        XF.smooth(c, q); _rgb(c, col if k == 0 else I.mix(K.C(col), (1, 1, 1), .25)); c.fill_preserve(); _rgb(c, "6f7686"); c.set_line_width(max(1.2, .006 * H)); c.stroke()
        c.save(); XF.smooth(c, q); c.clip()
        for i in range(5):                                       # crinkles that glitter
            u = (i + .5) / 5
            x0, y0 = lerp(q[1], q[3], u); x1, y1 = lerp(q[0], q[5], u)
            _line(c, [(x0, y0), lerp((x0, y0), (x1, y1), .5 + .1 * math.sin(i * 2 + t * 2)), (x1, y1 + .02 * H)], "ffffff" if i % 2 else "aab0be", .007 * H)
        c.restore()
        _line(c, q[3:7], "e9b84a", .010 * H)
    XF.star4(c, pts[2][0] + .03 * H, pts[2][1], .03 * H * max(0., math.sin(t * 2.2)) ** 3, "ffffff", 1)


def race_number(c, r, number, d=1):
    """start number on the chest of a drawn rig"""
    H = r["h"]
    x, y = on_body(r, d, .135, .012)
    ux, uy = K._unit(r["hip"][0] - r["collar"][0], r["hip"][1] - r["collar"][1])
    c.save(); c.translate(x, y); c.rotate(math.atan2(uy, ux) - math.pi / 2); c.scale(max(.55, abs(math.cos(r["yaw"]))), 1)
    I.rrect(c, -.062 * H, -.042 * H, .124 * H, .084 * H, .006 * H); _rgb(c, "fdfcf6"); c.fill_preserve(); _rgb(c, "6a6472"); c.set_line_width(max(1., .004 * H)); c.stroke()
    c.rectangle(-.060 * H, -.040 * H, .120 * H, .018 * H); _rgb(c, "e8663a"); c.fill()
    XF.ob.say(c, str(number), 0, .010 * H, .108 * H, .056 * H, "2b2636"); c.restore()


def _in_chair(who, g, t, d, scale, emo):
    """pose, x and floor of somebody who sits in ob.wheelchair (g = its grips): hips on the seat, soles on the foot rest"""
    m, H = ppm(scale), K.height(who, scale)
    a, bk = lead(d)
    b = M.sit(t, d, who, emo=emo, hands="lap")
    (sx, sy), foot = g["seat"], g["feet"]
    x, f = sx + d * .03 * m, sy + M.seat_top(who) * H
    fy = (foot[1] - .02 * m - f) / H
    b["ankles"] = {a: ((foot[0] - x) / H, fy - SOLE), bk: ((foot[0] - x) / H - d * .02, fy - SOLE)}
    b["_mq_air"] = True
    return b, x, f


@pair("wheelchair push hospital patient ride run two", ("BEN", "KAI"), 2., True, hands="on the handles", travel=True, prop="the wheelchair", note="gait=walk|run|stand")
def push_wheelchair(c, x, floor, t, d, scale, who=("BEN", "KAI"), gait="walk", tilt=0., col="3f8f86", emo=("focused", "happy"), over2=None):
    """the first pushes the second in a wheelchair (drawn with it). tilt = slope of a ramp (rad): turn the context yourself, tilt only leans the pusher into it.
    over2 = pose changes of the sitter (a waving stick: dict(reach=...)). rigs['travel'] in px, rigs['chair'] = grips."""
    p1, p2 = who
    H1, H2, m = K.height(p1, scale), K.height(p2, scale), ppm(scale)
    a, bk = lead(d)
    leg, dy, tr = _legs_on(gait, t, d, p1, .95)
    cx = x + d * .35 * m + tr * H1
    handle = min(.93, .59 * H1 / m)
    g = XF.ob.where("wheelchair", cx, floor, m, d=d, handle=handle)
    b1 = _base(d, .95, emo=emo[0], lean=d * (.16 + .5 * tilt), root_y=dy, look=(.7 * d, 0.), _holding=True, **leg)
    b1["travel"] = tr                                            # motion QA compares the steps with the path
    b1["reach"] = _hands_side(d)
    hx, hy = g["handles"]
    s = sum(q[0][0] for q in probe(p1, 0., floor, b1, t, scale)["arms"]) / 2
    sy = sum(q[0][1] for q in probe(p1, 0., floor, b1, t, scale)["arms"]) / 2
    x1 = hx - s - d * math.sqrt(max((.12 * H1) ** 2, (.285 * H1) ** 2 - (hy - sy) ** 2))
    b1 = touch(b1, p1, x1, floor, scale, **{a: (hx, hy), bk: (hx, hy + .01 * m)})
    roll = d * tr * H1 / (.30 * m)
    XF.ob.wheelchair(c, cx, floor, m, d=d, handle=handle, layer="back", roll=roll, col=col)
    b2, x2, f2 = _in_chair(p2, g, t, d, scale, emo[1])
    sx, sy2 = g["seat"]
    b2.update(mouth=.35, look=(.7 * d, -.1))
    if over2:
        b2.update(over2(b2) if callable(over2) else over2)
    b2["_mq_air"] = True
    mq = K._mq()
    if mq is not None and hasattr(mq, "seat"):
        mq.seat(c, sx - .3 * m, sx + .3 * m, sy2)
    r2 = _d(c, p2, x2, f2, b2, t, scale)
    r2["seat"] = (sx - .3 * m, sx + .3 * m, sy2)
    XF.ob.wheelchair(c, cx, floor, m, d=d, handle=handle, layer="front", roll=roll, col=col)
    r1 = _d(c, p1, x1, floor, b1, t, scale)
    return {p1: r1, p2: r2, "order": [p2, p1], "over": [], "touch": [("handles", p1, a, g["handles"])] and [("handles", r1["hands"][a], (hx, hy))], "travel": tr * H1, "chair": g}


@pair("wheelchair grab wrist angry patient grandpa hold stop heal hospital two", ("BEN", "KAI"), 2.4, True, hands="the sitter's leading hand round the other one's wrist (from .45 s)", prop="the wheelchair")
def chair_grab(c, x, floor, t, d, scale, who=("BEN", "KAI"), emo=("shock", "angry"), col="3f8f86"):
    """The second sits in a wheelchair at x that faces d (the same place and side as in push_wheelchair) and grabs the wrist of the first, who
    stands in front of him. rigs['hit'], rigs['path'] (up the SITTER's arm) as in heal_hand, rigs['chair'] = grips."""
    p1, p2 = who
    H1, H2, m = K.height(p1, scale), K.height(p2, scale), ppm(scale)
    a, bk = lead(d)
    e = -d
    a1, bk1 = lead(e)
    k = ease(seg(t, .08, .45))
    cx = x + d * .35 * m
    g = XF.ob.where("wheelchair", cx, floor, m, d=d)
    b2, x2, f2 = _in_chair(p2, g, t, d, scale, emo[1])
    b2.update(lean=d * (.10 + .10 * k), look=(.8 * d, -.35))
    s2 = max((q[0] for q in probe(p2, x2, f2, b2, t, scale)["arms"]), key=lambda q: q[0] * d)
    tug = .008 * H2 * math.sin(TAU * 1.25 * t) * k                      # he shakes the arm while he shouts
    gx, gy = s2[0] + d * .27 * H2, s2[1] + .02 * H2 + tug
    b2 = touch(b2, p2, x2, f2, scale, **{a: (gx, gy)})
    rest = M.sit(t, d, p2, hands="lap")["reach"]
    b2["reach"] = {a: lerp(rest[a], b2["reach"][a], k), bk: rest[bk]}
    b1 = _base(e, .85, emo=emo[0], look=(.8 * e, .3), lean=-e * .05 * k, reach=_hands_side(e))
    x1 = max((g["feet"][0] + d * .16 * m) * d, (gx + d * .20 * H1) * d) * d
    hand = (gx - d * .035 * H1, gy + .012 * H1)                         # his hand sticks out behind the grip: the grip is on the wrist
    f1 = touch(b1, p1, x1, floor, scale, **{a1: hand})
    b1["reach"] = {**b1["reach"], a1: lerp(b1["reach"][a1], f1["reach"][a1], ease(seg(t, .0, .40)))}
    XF.ob.wheelchair(c, cx, floor, m, d=d, layer="back", col=col)
    sx, sy = g["seat"]
    seat = (sx - .3 * m, sx + .3 * m, sy)
    mq = K._mq()
    if mq is not None and hasattr(mq, "seat"):
        mq.seat(c, *seat)
    r1 = _d(c, p1, x1, floor, b1, t, scale)
    r2 = _d(c, p2, x2, f2, b2, t, scale)
    r2["seat"] = seat
    XF.ob.wheelchair(c, cx, floor, m, d=d, layer="front", col=col)
    return _heal_out({p1: r1, p2: r2, "order": [p1, p2], "over": [], "chair": g,
                      "touch": [("grip", r2["hands"][a], (gx, gy)), ("wrist", r1["hands"][a1], hand)] if k >= .999 else []}, p2, a, (gx, gy))


@pair("collapse catch head fall faint sister save knees two", ("ROSIE", "BEN"), 1.8, False, hands="under the head and on the shoulder from .9 s")
def catch_head(c, x, floor, t, d, scale, who=("ROSIE", "BEN"), emo=("scared", "neutral")):
    """the second folds: knees, then sideways to the ground; the first is down on her knees in time and his head comes to rest in her hands (.9 s). Then she holds him."""
    p1, p2 = who
    H1, H2, m = K.height(p1, scale), K.height(p2, scale), ppm(scale)
    a, bk = lead(d)
    k = seg(t, .05, .45)
    g = ease(seg(t, .35, .90))
    s = _base(d, .80, emo="sad", reach=_hands_side(d), blink=ease(seg(t, .15, .4)))
    kn = {**M.kneel(d, p2, "neutral"), "reach": _hands_side(d)}
    lie = lie_back(t, -d, p2, False, "neutral")                   # head to the +d side
    lie["ankles"] = {q: (x_ * .5, -SOLE) for q, (x_, _) in lie["ankles"].items()}
    lie.pop("knees")
    b2 = _mix(s, kn, ease(k), p2)
    if g > 0:
        q = dict(kn, motion_yaw=-d * .55)
        b2 = _mix(q, lie, g, p2)
        b2["_rot"] = lie["_rot"] * g
    b2.update(emo=emo[1], blink=ease(seg(t, .15, .4)), mouth=0., _mq_air=True, no_shadow=g > .3, _cape=False)
    x2 = x - d * .30 * H2 + d * .10 * H2 * g
    f2 = floor + H2 * lie["_off"][1] * g - .055 * H2 * g
    r2 = probe(p2, x2, f2, b2, t, scale)
    hx, hy, R = r2["head"]
    q0 = _base(-d, .75, emo=emo[0], mouth=.5, reach=_hands_side(-d), look=(-.6 * d, .3))
    q1 = {**M.kneel(-d, p1, emo[0]), "lean": -d * .22, "look": (-.6 * d, .8), "reach": _hands_side(-d), "mouth": .4}
    w = ease(seg(t, .20, .62))
    b1 = _mix(q0, q1, w, p1)
    a1, b_ = lead(-d)
    # her place is fixed: where his head will be
    xl = x - d * .20 * H2
    rl = probe(p2, xl, floor + H2 * lie["_off"][1] - .055 * H2, dict(lie, _mq_air=True), t, scale)
    x1 = rl["head"][0] + d * (.42 * H1 + 0.) + d * .35 * m * (1 - ease(seg(t, 0., .5)))
    under = lambda r: {a1: (r["head"][0] - d * r["head"][2] * .15, r["head"][1] + r["head"][2] * .86), b_: (r["head"][0] + d * r["head"][2] * .80, r["head"][1] + r["head"][2] * .55)}
    full = touch(b1, p1, x1, floor, scale, **under(r2))
    h = ease(seg(t, .55, .90))
    b1["reach"] = {q: lerp(b1["reach"][q], full["reach"][q], h) for q in "lr"}
    b1["_mq_air"] = 0 < w < 1
    r = _out(c, t, scale, [(p1, x1, floor, b1), (p2, x2, f2, b2)])
    if h > .5:
        _hand(c, p1, r[p1], b_)
    return r


def hold_up(c, x, floor, t=0., scale=1., d=1, who=("ROSIE", "BEN", "OMAR"), emo=("sad", "neutral", "sad"), wear=None):
    """a weak one hangs between two friends, his arms over their shoulders, their arms round his back. who = left, middle, right. Returns {name: rig}."""
    l, mid, rr = who
    H = {w: K.height(w, scale) for w in who}
    m = ppm(scale)
    s = math.sin(TAU * .3 * t)
    b = _base(d, .15, emo=emo[1], lean=.03 * s, root_y=.045 + .004 * s, face_roll=d * .16, look=(0., .8), blink=.55, arms_back=False)
    b["ankles"] = {"l": (-.045, -SOLE), "r": (.055, -SOLE)}
    b["reach"] = _hands_side(d)
    ppl, rigs = {}, {}
    r0 = probe(mid, x, floor, b, t, scale)
    sh = sorted((q[0] for q in r0["arms"]), key=lambda q: q[0])
    goal = {}
    for w, sd, lab, i in ((l, -1, "l", 0), (rr, 1, "r", 1)):
        q = _base(-sd, .32, emo=emo[0 if sd < 0 else 2], look=(-.8 * sd, .2), face_yaw=-sd * .55, lean=-sd * .04, reach=_hands_side(-sd))
        xx = x + sd * (half(mid) + half(w)) * .98 * m
        rs = probe(w, xx, floor, q, t, scale)
        far = max((v[0] for v in rs["arms"]), key=lambda v: v[0] * sd)
        near = min((v[0] for v in rs["arms"]), key=lambda v: v[0] * sd)
        goal[lab] = (lerp(near[0], far[0], .62), near[1] + .015 * H[w])
        q = touch(q, w, xx, floor, scale, **{("r" if sd < 0 else "l"): (x - sd * .02 * H[mid], r0["collar"][1] + .20 * H[mid]), ("l" if sd < 0 else "r"): (xx - sd * .02 * H[w], rs["collar"][1] + .15 * H[w])})
        ppl[w] = (xx, q)
    b = touch(b, mid, x, floor, scale, **goal)
    b["arms_front"] = True
    A._WEAR.clear(), A._WEAR.update(wear or {})
    try:
        for w in (l, rr):
            rigs[w] = _d(c, w, ppl[w][0], floor, ppl[w][1], t, scale)
        rigs[mid] = _d(c, mid, x, floor, b, t, scale)
    finally:
        A._WEAR.clear()
    rigs["order"], rigs["over"], rigs["touch"] = [l, rr, mid], [], [("over the shoulder", rigs[mid]["hands"][q], goal[q]) for q in "lr"]
    return rigs


# =================================================================================================== notes for the test and the sheets
FACE_OK = {"jog_eat", "yawn", "hide_eyes", "mask_on", "glove_teeth"}
FREE_LOOP = set()                                                # loops whose cycle is longer than .dur on purpose
FAST = {"trip": .30, "hand_slap": .30, "baton_pass": .30, "flap": .24, "drop": .34, "fall_away": .34, "air_catch": .60}                                                        # allowed joint speed per frame (H) where a real fall or throw is faster
WAIVE = {"hang_rope": ("MISSES_REACH",),                      # short arms of a child: hang_at measures the real hand
         "mask_on": ("ELBOW",), "lift_off": ("ELBOW",)}                                                       # rig rules a move breaks on purpose
PATH = {"trip", "faint"}                                       # moves whose own path must be drawn even on a sheet
LIFT, AT, ALT = {**dict.fromkeys(("glide", "fall_calm", "fall_away", "drop", "lift_off", "hang_rope", "fly_hands", "fly_carry", "air_catch"), 110), "face_down": 0, "trip": 0, "floor_run": 0, "lie_back": 0, "drop": 230, "lift_off": 10}, {}, {}                                       # sheet: px above the floor line, moment, second cast
def _m_ink(ok):
    """nothing coloured is left, four drawings take turns, peel ends as the standing drawing"""
    import numpy as np

    def pic(fn):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 260, 300)
        c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint(); fn(c); s.flush()
        return np.ndarray((300, 260, 4), np.uint8, s.get_data())[..., :3].astype(int)
    a = pic(lambda c: ink_draw(c, "idle", "ROSIE", 130, 280, 0., 1, .8))
    ok((a.max(2) - a.min(2)).max() < 40, f"ink keeps colour {(a.max(2) - a.min(2)).max()}")
    b, d = (pic(lambda c: ink_draw(c, "idle", "ROSIE", 130, 280, 0., 1, .8, over=dict(blink=q))) for q in (0., 0.))
    ok((b == d).all(), "ink is not deterministic")
    man = lambda c: ink_draw(c, "wave", "ROSIE", 0, 0, .3, 1, .8)
    e1, e2 = pic(lambda c: XF.peel(c, man, 1.6, 130, 280, ghost=False)), pic(lambda c: (c.translate(130, 280), man(c)))
    ok(abs(e1 - e2).mean() < 6, f"peel does not end as the drawing ({abs(e1 - e2).mean():.1f})")


def _m_chain(ok):
    """every hand meets its neighbour's; heads apart; stairs and mixed stances too"""
    s, c = cairo.ImageSurface(cairo.FORMAT_A8, 8, 8), None
    c = cairo.Context(s)
    c.rectangle(0, 0, 0, 0); c.clip()
    ppl = ["BEN", "ROSIE", "OMAR", "GRANNY", "TANK", "MIA", "DAD", "LROSIE"]
    for nm, kw in dict(stand={}, sit=dict(stance=["stand", "sit", "kneel", "stand", "sit", "stand", "sit", "kneel"]), stairs=dict(floors=[0, 16, 32, 48, 64, 80, 96, 112], stance="walk"),
                       bank=dict(floors=[0, 20, -14, 6, 30, 0, 14, -10])).items():
        for d in (1, -1):
            for t in (0., .4, .9):
                ch = hand_chain(c, ppl, 0, 0, t, .5, d, **kw)
                for n, a, b in ch["touch"]:
                    ok(math.dist(a, b) < 12, f"chain {nm} {d} t={t}: {n} apart {math.dist(a, b):.0f} px")
                for r in ch["rigs"]:
                    bad = [q for q in M.rig_issues(r, r["pose"]) if q.split()[0] not in ("HANDS_LOW",)]
                    ok(not bad, f"chain {nm} {d} t={t} {r['who']}: {bad}")


MISC = [_m_chain, _m_ink]                                                        # extra checks fn(ok) of test_la_extra misc


# Drawn. Ink bike dimensions are fitted to the rider in H units.
def _buck_prop(c, q):
    XF.ob.ink_bike(c, q["x"], q["floor"], .46*q["H"], d=q["d"], t=q["t"], speed=q["p"]["_speed"])


@move("bike ride gallop ink horse buck", "on the drawn bars", air=True, dur=1/2.2,
      prop="ink bike", pre=_buck_prop)
def ride_bucking(t=0., d=1, who="BEN", speed=1.):
    """Track the bucking ink bike. props=True draws it. Move x in the shot."""
    g = XF.ob.where("ink_bike", 0, 0, .46, d=d, t=t, speed=speed)
    a, b = lead(d)
    x, y = g["saddle"]
    lean = .46 - .16*math.sin(TAU*2.2*t)*speed
    p = _base(d, 1.22, lean=d*lean, emo="shock", mouth=.45, _speed=speed, _mq_air=True,
              root_x=x, root_y=y+M.body(who)["leg_len_ratio"], face_roll=-d*.3)
    p["reach"] = {a:g["bars"], b:(g["bars"][0]-.03*d,g["bars"][1]-.01)}
    p["ankles"] = {lab:(xx,yy-SOLE) for lab,(xx,yy) in ((a,g["near"]),(b,g["far"]))}
    return p


@move("walk wade water flood high knees", "balancing", travel=True, dur=1.4)
def wade(t=0., d=1, who="BEN"):
    """Slow high steps. Composite the foreground water over the shins."""
    p = M.walk(t,d,who,speed=.65,emo="focused")
    for lab,(x,y) in p["ankles"].items():
        p["ankles"][lab] = (x,y+.92*(y+SOLE))
    p.pop("la")
    p.pop("ra")
    a,b = lead(d)
    s = .035*math.sin(TAU*t/1.4)
    p.update(reach={a:(d*.205,-.55+s), b:(d*.095,-.48-s)}, lean=d*.09)
    return p


def _sweep(t,d,dur):
    a,b = lead(d)
    k = math.sin(TAU*t/dur)
    x = d*(.235+.069*k)
    return _base(d,1.,emo="focused",look=(.5*d,.65),lean=d*(.14+.06*k),
                 reach={a:(x,-.45),b:(x-d*.07,-.61)},_holding=True)


def _brush(c,q):
    a,b = lead(q["d"])
    x,y = q["r"]["hands"][a]
    u,v = q["r"]["hands"][b]
    slope = (x-u)/(y-v)
    end = x + slope*(q["floor"]-y)
    H = q["H"]
    tip = (end-slope*.064*H,q["floor"]-.064*H)
    top = (u-slope*.025*H,v-.025*H)
    _line(c,[tip,top],"614331",.026*H)
    _line(c,[tip,top],"b48049",.017*H)
    XF.ob.mop(c,tip[0],q["floor"],.55*H,at="tip",head_only=True,
              view="broom" if q["name"]=="broom_draw" else "mop")
    for lab in (a,b):
        _hand(c,q["who"],q["r"],lab)


@move("mop water push floor", "both on shaft", dur=1.4, prop="mop", post=_brush)
def mop(t=0.,d=1,who="BEN"):
    return _sweep(t,d,1.4)


@move("broom draw ink paint floor", "both on shaft", dur=.92, prop="ink broom", post=_brush)
def broom_draw(t=0.,d=1,who="BEN"):
    p = _sweep(t,d,.92)
    a = lead(d)[0]
    x,y = p["reach"][a]
    p["reach"][a] = x+d*.035*math.cos(TAU*t/.92),y
    return p


@pair("ladder hold climb helper two", ("BEN","OMAR"), 3., hands="helper braces the rail", prop="ladder")
def hold_ladder(c,x,floor,t,d,scale,who=("BEN","OMAR")):
    """x is the fixed rail. First person climbs for three seconds, second braces it."""
    w,h = who
    H,L = K.height(w,scale),K.height(h,scale)
    M.ladder(c,x,floor,H,top=1.68,d=d)
    p = M.climb(min(t,3.),d,w)
    a,b = lead(-d)
    q = _base(-d,1.,lean=-d*.08,look=(-d*.6,-.6),emo="focused",
              reach={a:(-d*.245,-.54), b:(-d*.245,-.65)})
    return _out(c,t,scale,[(w,x-d*M.LADDER_X*H,floor-H*p["_climb"],p),(h,x+d*.245*L,floor,q)],
                touch=[("rail",h,lab,(x,floor+q["reach"][lab][1]*L)) for lab in (a,b)])


def umbrella_crowd(c,people,t,scale=1.,d=1):
    """people in depth order, (who,x,floor,col). Stagger the turn to camera. Returns rigs."""
    rigs = []
    for i,(w,x,y,col) in enumerate(people):
        k = ease(clamp((t-i*.12)/.56))
        p = _base(d,1.-k,face_yaw=d*(1.-k),look=(d*(1.-k),0.),emo="shock")
        a = lead(d)[0]
        p["reach"] = _hands_side(d)
        p["reach"][a] = (d*.21,-.59)
        r = _d(c,w,x,y,p,t,scale)
        XF.ob.big_umbrella(c,*r["hands"][a],r["h"]*.84,col=col,width=1.12)
        _hand(c,w,r,a)
        rigs.append(r)
    return rigs


def push_rolling(c, name, who, x, floor, t, d=1, scale=1., gait="walk", cargo=None):
    """Push a trolley, laundry_cart or hospital_bed. x is the initial object centre.
    cargo(c, grips) paints inside trolley or bed. Returns pusher rig, object grips.
    Use teen/adult pushers. Walk or run owns horizontal travel."""
    grip, radius = {"trolley":("handle",.075),"laundry_cart":("handle",.07),
                    "hospital_bed":("left",.07)}[name]
    m,H = ppm(scale), K.height(who,scale)
    leg,dy,tr = _legs_on(gait,t,d,who,.95)
    cx = x+tr*H
    kw = dict(d=d,roll=d*tr*H/(radius*m))
    draw = XF.ob.REG[name]["fn"]
    if name=="laundry_cart":
        if cargo:
            raise ValueError("laundry_cart already contains sheets")
        g = draw(c,cx,floor,m,**kw)
    else:
        g = draw(c,cx,floor,m,layer="back",**kw)
        if cargo:
            cargo(c,g)
        draw(c,cx,floor,m,layer="front",**kw)
    hx,hy = g[grip]
    p = _base(d,.95,lean=d*.19,emo="focused",root_y=dy,reach=_hands_side(d),**leg)
    shoulders = [arm[0] for arm in probe(who,0,floor,dict(p,root_y=0.),0.,scale)["arms"]]
    sx,sy = [sum(q)/2 for q in zip(*shoulders)]
    dx = math.sqrt(max((.12*H)**2,(.251*H)**2-(sy-hy)**2))
    px = hx-sx-d*dx
    p = touch(p,who,px,floor,scale,l=(hx,hy),r=(hx,hy))
    return _d(c,who,px,floor,p,t,scale),g


@pair("hospital ride bed roll sit push cart patient",("OMAR","BEN"),2.,True,
      hands="on the headboard",travel=True,prop="hospital bed",anyone=False)
def bed_ride(c,x,floor,t,d,scale,who=("OMAR","BEN"),gait="walk"):
    """First pushes, second sits cross-legged on the mattress. x is initial bed centre."""
    w,b = who
    rigs = {}
    def rider(c,g):
        rigs[b] = _d(c,b,g["hips"][0],g["hips"][1]+.015*K.height(b,scale),sit_cross(t,d,b,emo="happy"),t,scale)
    rigs[w],g = push_rolling(c,"hospital_bed",w,x,floor,t,d,scale,gait,rider)
    rigs.update(order=[b,w],over=[],bed=g,travel=g["top"][0]-x,
                touch=[("headboard",rigs[w]["hands"][s],g["left"]) for s in "lr"])
    return rigs
