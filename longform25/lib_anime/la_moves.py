"""WhatIfVille shared MOVES (lib_anime, 2026-12-22): every move of island, rankzero and loser + the everyday ones, in one registry.

    import la_cast as K, la_moves as M
    r = M.draw(c, "walk", "OMAR", x, floor, t, d=-1, scale=s)          # pose + travel; NO props unless props=True
    r = M.draw(c, "phone_call", "ROSIE", x, floor, t, props=True)       # the move draws its own phone in the hand
    r = M.draw(c, "table", "BEN", 0, 0, t, seat=(seat_x, seat_top_y))   # hips ON that seat of the set, feet under it
    p = M.pose("talk", t, d=1, who="BEN"); K.draw(c, "BEN", x, floor, p, t, s, outfit="suit")
    M.find("sad sit"), M.find("throw"), M.MOVES[name].tags/.dur/.loop/.travel/.seat/.prop/.air ; two people: la_acting

Units: fractions of the figure's height H from its floor point, y up = negative (head -.85, shoulders -.665, chest -.55,
hips -.36, knees -.20). d = facing (+1 screen right). t = seconds; loops never end, one-shots hold their last pose after .dur.
lead(d) = (leading arm on the side he faces, trailing arm = the one nearer to us).

Rules kept in every move (owner error lists, checked by test_la_cast.py moves on 7 builds and both facings): elbows bend
the natural way, arms are never stretched, no two hands low in front of the body, no arm across the own face, a sitter
keeps the standing torso and has a seat (draw() refuses to seat somebody on nothing), feet on the floor.
"""
import math
from functools import lru_cache

import cairo
import la_cast as K

I = K.I
C, clamp, ease = I.C, I.clamp, I.ease
TAU, SOLE, INK, G = math.tau, .0385, K.INK, 9.8
_rgb, _line, _poly = K._rgb, K._line, K._poly


def ppm(scale=1.):
    return K.PPM * scale


def hm(who):
    return K.CAST[who]["body"]["height"]


# ------------------------------------------------------------------ helpers
def seg(t, t0, t1):
    return clamp((t - t0) / (t1 - t0))


def lerp(a, b, k):
    if isinstance(a, (tuple, list)):
        return tuple(u + (v - u) * k for u, v in zip(a, b))
    return a + (b - a) * k


def kf(t, keys, curve=ease):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(a, b, curve((t - t0) / (t1 - t0)) if t1 > t0 else 1.)
    return keys[-1][1]


def lead(d):
    """(leading, trailing) arm labels for facing d. The leading arm is on the screen side the character faces,
    so it never swaps sides when the facing flips (owner 2026-12-11)."""
    return ("r", "l") if d > 0 else ("l", "r")


def body(who):
    return K.CAST[who]["body"]


def _base(d, yaw=.45, **kw):
    p = {"motion_yaw": yaw * d, "look": (.6 * d, 0.)}
    p.update(kw)
    return p


def _hands_side(d, lo=-.355):
    """relaxed hands at the sides (explicit, so the near arm never sticks forward in 3/4 views)."""
    a, b = lead(d)
    return {a: (d * .135, lo), b: (-d * .125, lo + .006)}


@lru_cache(maxsize=None)
def legs(who):
    """measured standing leg landmarks of this build (fractions of Hs): knee height, hip height, thigh length."""
    r = probe(who, 0., 0., dict(motion_yaw=0.), 0., 1.)
    h = r["h"]
    knee = -r["knees"]["l"][1] / h
    ank = -r["ankles"]["l"][1] / h
    shin = knee - ank
    hip = -r["hip"][1] / h                            # .30 (small child) to .445 (tall thin man): NOT always .36
    hx, hy, hr = r["head"]
    return dict(sh_y=(r["arms"][0][0][1] + r["arms"][1][0][1]) / 2 / h, knee=knee, ankle=ank, shin=shin, hip=hip, thigh=hip - knee, head_y=hy / h, head_r=hr / h)


def front(who, x):
    """forward reach |x| pushed past a big belly (a far-side hand in front of the belly is drawn behind the torso)."""
    return x + .14 * max(0., body(who)["belly"] - .2)


@lru_cache(maxsize=None)
def seat_top(who):
    """seat height (fraction of Hs) that fits this rig sitting with the shins upright: the owner's seated rule —
    hips ON the seat, feet ON the floor, standing torso length."""
    return legs(who)["knee"] - .035


# ------------------------------------------------------------------ walking and running
WALK_YAW, WALK_ARM = .80, .50


def _walk0(t, d=1, who="BEN", speed=1., emo="neutral"):
    b = body(who)
    u = t * speed / (.92 + .13 * b["belly"])
    stride = .68 * b["leg_len_ratio"] / .36
    p = dict(motion_yaw=d * WALK_YAW, face_yaw=d * .70, travel=d * stride * u, emo=emo, ankles={}, look=(.7 * d, 0.),
             root_y=.012 + (.013 + .013 * b["belly"]) * math.cos(4 * math.pi * u))
    planted = []
    for lab, off in zip(("l", "r") if d > 0 else ("r", "l"), (0, .5)):
        a = (u + off) % 1
        v = seg(a, .5, 1.)
        dx = stride * (.25 - a + ease(v))
        dy = -SOLE - .078 * math.sin(math.pi * v)
        p["ankles"][lab] = (dx * d, dy)
        if a < .5:
            planted.append(lab)
        p[lab + "a"] = (d * (-.44 * math.cos(TAU * a) - .18) + (WALK_ARM if lab == "r" else -WALK_ARM), d * .36)
    p["stance"] = tuple(planted)
    return p


def _run0(t, d=1, who="BEN", speed=1., emo="focused", sprint=False):
    """lo_moves run: support phase, heel recovery, knee drive and a flight phase; arms pump."""
    stride, duty, period = (1.27, .235, .46) if sprint else (1.04, .29, .56)
    b = body(who)
    stride *= b["leg_len_ratio"] / .36
    period *= 1 + .14 * b["belly"]
    cycle = t * speed / period
    phase = (cycle + .37) % 1
    bounce = math.sin(TAU * (phase - duty / 2)) ** 2
    ln = .50 if sprint else .225
    p = dict(motion_yaw=d * 1.17, face_yaw=d * .71, lean=d * (ln - .28 * b["posture"]), emo=emo,
             root_y=.057 - (.101 + .024 * b["belly"]) * bounce, ankles={}, face_roll=-d * ln * .72, look=(.8 * d, 0.))
    planted = []
    span = stride * duty / 2
    for lab, offset in zip(("l", "r") if d > 0 else ("r", "l"), (0, .5)):
        u = (phase + offset) % 1
        if u < duty:
            foot = (span - stride * u, -SOLE)
            planted.append(lab)
        else:
            foot = kf((u - duty) / (1 - duty), [(0, (-span, -SOLE)), (.21, (-.251, -.213)),
                                                (.39, (-.162, -.335 if sprint else -.29)),
                                                (.51, (-.050, -.225 if sprint else -.196)), (.63, (.052, -.205 if sprint else -.182)), (.82, (.236, -.179)),
                                                (1, (span, -SOLE))])
            rec = (u - duty) / (1 - duty)
            p.setdefault("foot_roll", {})[lab] = d * kf(rec, [(0, 0), (.29, 1.16), (.5, .73), (.8, -.13), (1, 0)])
            foot = (foot[0], -SOLE + (foot[1] + SOLE) * (b["leg_len_ratio"] / .36))
        p["ankles"][lab] = (foot[0] * d, foot[1])
        drive = math.cos(TAU * (u - .39))
        p[lab + "a"] = (d * ((1.0 if sprint else .95) * drive + (.32 if sprint else .26)), d * 1.84)
    p.update(travel=d * stride * cycle, stance=tuple(planted))
    if not planted:
        p["_mq_air"] = True
    return p


def _vel(fn, t, d, who, **kw):
    """walking speed for the cape (H/s) from the gait's own travel."""
    p = fn(t, d, who, **kw)
    p["_vel"] = ((fn(t + .02, d, who, **kw)["travel"] - p["travel"]) / .02, 0.)
    return p


def walk(t=0., d=1, who="BEN", **kw):
    return _vel(_walk0, t, d, who, **kw)


def run(t=0., d=1, who="BEN", **kw):
    return _vel(_run0, t, d, who, **kw)


def run_scared(t=0., d=1, who="X0:teen"):
    p = run(t, d, who)
    p.update(emo="scared", mouth=.6)
    return p


# ------------------------------------------------------------------ standing, talking, feeling


def _expr0(name):
    """face presets: smile_talk, sparkle, shock, sweat, blush (girls), angry, cry, happy."""
    return {"smile_talk": dict(emo="smile", mouth=.5), "sparkle": dict(emo="smile", mouth=.7, fx={"sparkle"}),
            "shock": dict(emo="shock", mouth=.6, fx={"shockwhite", "sweat"}),
            "sweat": dict(emo="neutral", fx={"sweat"}), "blush": dict(emo="blush", fx={"blush"}),
            "angry": dict(emo="angry", mouth=.35), "cry": dict(emo="cry", mouth=.4),
            "happy": dict(emo="happy", mouth=.8)}[name]


def _wave0(t=0., d=1, who="BEN"):
    """wave from a ship's rail: the leading arm high, the hand waving, the other hand on the rail."""
    a, bk = lead(d)
    w = math.sin(TAU * 2.2 * t)
    return _base(d, .22, emo="happy", mouth=.7, reach={a: (d * (.27 + .06 * w), -1.02 + .02 * abs(w)),
                                                       bk: (-d * .18, -.50)}, look=(.4 * d, -.3))


def expression(name):
    """face presets on top of is_moves.expression."""
    own = {"shame": dict(emo="shame", look=(-.4, .8)), "fear": dict(emo="scared", mouth=.35, fx={"sweat"}),
           "cruel": dict(emo="angry", mouth=.55, look=(.8, -.1)), "regret": dict(emo="sad", look=(-.5, .55), mouth=.1),
           "relief": dict(emo="happy", mouth=.25, fx={"sweat"}), "innocent_blush": dict(emo="blush", fx={"blush"}, look=(.3, .3)),
           "breath": dict(emo="neutral", puff=1., look=(.7, -.1), fx={"sweat"}), "proud": dict(emo="confident"),
           "dazed": dict(emo="sad", mouth=.3, look=(0., -.4)), "scream": dict(emo="scared", mouth=1.)}
    return dict(own[name]) if name in own else _expr0(name)


def idle(t=0., d=1, who="BEN", emo="neutral"):
    br = math.sin(TAU * .35 * t)
    return _base(d, .42, emo=emo, reach=_hands_side(d, -.355 + .004 * br), root_y=.003 * br, shrug=.004 * br,
                 look=(.55 * d, .0))


def talk(t=0., d=1, who="BEN", emo="smile", energy=.6):
    """acting.talk: the leading hand opens and closes in front of the chest, the other hangs relaxed."""
    b = .5 + .5 * math.sin(TAU * 1.3 * t)
    a, bk = lead(d)
    return _base(d, .4, emo=emo, mouth=.35 + .45 * energy * (.5 + .5 * math.sin(TAU * 4.3 * t)),
                 reach={a: (d * front(who, .19 + .07 * energy * b), -.52 - .05 * b), bk: (-d * .125, -.36)},
                 lean=.02 * d * b, look=(.6 * d, -.05))


def point(t=0., d=1, who="BEN", emo="smile", high=False):
    """leading arm straight out at a target (a finger is drawn by the props pass), the other relaxed."""
    a, bk = lead(d)
    w = .006 * math.sin(TAU * 1.5 * t)
    return _base(d, .55, emo=emo, mouth=.35 + .3 * math.sin(TAU * 3.7 * t) ** 2,
                 reach={a: (d * .40, (-.86 if high else -.68) + w), bk: (-d * .11, -.37)}, lean=d * .02,
                 look=(.9 * d, -.35 if high else -.1), _point=a)


def think(t=0., d=1, who="BEN", emo="focused", genius=0.):
    """genius pose: leading hand at the chin (beside the face, never on it), the other arm across the belly under the
    elbow; head tilted up, eyes up-side."""
    a, bk = lead(d)
    w = .004 * math.sin(TAU * .5 * t)
    g = legs(who)
    chin = g["head_y"] + g["head_r"]                           # bottom of the (squarer) jaw
    # the NEAR (trailing) arm comes up across the chest, its hand under the chin (below the face circle); the far arm
    # lies across the belly under that elbow — the classic thinker pose, both hands always in front of the body
    return _base(d, .40, emo=emo, reach={bk: (d * .05, chin + .025 + w), a: (d * front(who, .09), -.47)},
                 look=(.45 * d, -.55), face_roll=-d * .05, genius=genius)


def surprised(t=0., d=1, who="BEN", k=1.):
    """startle: jumps back a little, both hands up beside the shoulders, mouth open, shock-white eyes."""
    u = ease(k)
    a, bk = lead(d)
    s = .006 * math.sin(TAU * 7 * t) * u
    return _base(d, .40, emo="shock", mouth=.75 * u, lean=-d * .10 * u, root_x=-d * .03 * u,
                 reach={a: lerp((d * .135, -.355), (d * .23, -.68 + s), u),
                        bk: lerp((-d * .125, -.35), (d * .10, -.64 - s), u)},     # hands flung up in front, elbows bent
                 look=(.9 * d, -.1), fx={"shockwhite", "sweat"} if u > .5 else set())


def angry_talk(t=0., d=1, who="BLAZE"):
    """angry talk: the leading hand jabs at chest height, the other is a fist at the side; the body pushes forward."""
    b = max(0., math.sin(TAU * 1.5 * t)) ** 2
    a, bk = lead(d)
    return _base(d, .5, emo="angry", mouth=.45 + .4 * abs(math.sin(TAU * 3.6 * t)), lean=d * (.05 + .05 * b), shrug=.006,
                 reach={a: (d * front(who, .22 + .07 * b), -.56 - .03 * b), bk: (-d * .12, -.37)}, look=(.9 * d, -.1))


def cruel_regret(t=0., d=1, who="BEN"):
    """'You just want the spotlight.' 0-.9 s cruel and leaning in; .9-1.5 the face falls; the hand comes half up."""
    u = ease(seg(t, .9, 1.5))
    a, bk = lead(d)
    p = _base(d, .5, lean=d * lerp(.09, -.03, u), shrug=.006 * (1 - u),
              reach={a: lerp((d * .24, -.53), (d * .19, -.50), u), bk: (-d * .12, -.365)})
    p.update(expression("cruel" if u < .4 else "regret"))
    p["look"] = (d * lerp(.9, .5, u), lerp(-.1, .5, u))
    if u < .4:
        p["mouth"] = .3 + .4 * abs(math.sin(TAU * 3.4 * t))
    return p


def shame(t=0., d=1, who="BEN"):
    """guilt: head down, eyes away, still hands at the sides."""
    br = math.sin(TAU * .3 * t)
    p = _base(d, .35, emo="shame", lean=d * .05, reach=_hands_side(d, -.352 + .003 * br), look=(-.4 * d, .85),
              face_roll=d * .10, root_y=.003 * br)
    return p


def relief(t=0., d=1, who="BEN"):
    """a long breath out: the shoulders drop, one hand rests on the chest."""
    u = .5 - .5 * math.cos(TAU * .5 * t)
    a, bk = lead(d)
    return _base(d, .35, emo="happy", mouth=.12 + .15 * u, shrug=.0, root_y=.006 * u, fx={"sweat"},
                 reach={bk: (d * front(who, .07), -.545 + .006 * u), a: (d * .135, -.355)}, face_roll=-d * .05 * u)


def wave(t=0., d=1, who="JUNE"):
    p = _wave0(t, d, who)
    p["reach"][lead(d)[1]] = (-d * .125, -.355)
    return p


def clap(t=0., d=1, who="GOATG"):
    """clap at chest height in front of the body, palms meeting."""
    k = abs(math.sin(TAU * 1.9 * t)) ** 1.4                   # 0 = the palms touch
    a, bk = lead(d)
    w = front(who, 0.)
    return _base(d, .40 + 3. * max(0., body(who)["shoulder_w"] - .27), emo="happy", mouth=.55, reach={a: (d * (.176 + w + .044 * k), -.585), bk: (d * (.134 + w - .054 * k), -.58)},
                 look=(.5 * d, -.1), root_y=.004 * k)


def cheer(t=0., d=1, who="X0:teen"):
    b = abs(math.sin(TAU * 1.6 * t))
    return _base(d, .15, emo="happy", mouth=.9, root_y=.018 * (1 - b), arms_back=True,
                 reach={"l": (-.23, -.93 - .03 * b), "r": (.23, -.93 - .03 * b)}, look=(.2 * d, -.4))


def hands_hips(t=0., d=1, who="BLAZE"):
    """the number one: chin up, fists on the hips."""
    br = math.sin(TAU * .35 * t)
    b = K.CAST[who]["body"]
    h, w = b["hip_w"] * .5 + .035 + .06 * b["belly"], b["shoulder_w"] * .5 + .135
    return _base(d, .18, emo="confident", reach={"l": (-h, -.435), "r": (h, -.435)}, elbows={"l": (-w, -.535), "r": (w, -.535)},
                 look=(.4 * d, -.2), face_roll=-d * .06, shrug=.003 * br)


def toss(t=0., d=1, who="BLAZE"):
    """careless one-hand throw while standing (the cape in Ben's face): back, over, follow through (1.2 s)."""
    a, bk = lead(d)
    q = kf(t % 1.6, [(0, (d * .16, -.42)), (.35, (d * .10, -.52)), (.55, (d * .30, -.70)), (.8, (d * .32, -.60)), (1.3, (d * .15, -.38)), (1.6, (d * .16, -.42))])
    return _base(d, .5, emo="confident", mouth=.4 if .4 < t % 1.6 < 1.1 else 0., reach={a: q, bk: (-d * .13, -.37)}, look=(.9 * d, 0.),
                 lean=d * .05 * seg(t % 1.6, .35, .6) * (1 - seg(t % 1.6, 1., 1.5)))


# ------------------------------------------------------------------ sitting, kneeling
TABLE_Y = .375                       # table top height for a sitter (H): below the chest, above the thighs


def sit(t=0., d=1, who="BEN", emo="neutral", hands="knees", yaw=1.12, slump=0., leg_out=0.):
    """3/4 side sit on a seat seat_top(who)·Hs high: the whole body drops by root_y (standing torso length), thighs
    horizontal at seat height, shins upright, soles on the floor. hands: 'knees' | 'lap' | 'arms' (on armrests) |
    a reach dict. leg_out 0..1 stretches the trailing leg forward (splinted ankle)."""
    L_ = legs(who)
    hip_seat = seat_top(who) + .035
    sy = abs(math.sin(yaw))
    a, bk = lead(d)
    kx = L_["thigh"] * .92 * sy
    p = _base(d, yaw, emo=emo, root_y=L_["hip"] - hip_seat, seat_contact=1., lean=d * (.03 + .20 * slump),
              head_x=d * .02 * slump, look=(.6 * d, .15 + .5 * slump))
    p["ankles"] = {a: (d * kx + d * .012, -SOLE), bk: (d * (kx - .02), -SOLE)}
    if leg_out:
        p["ankles"][bk] = (d * (kx + .13 * leg_out), -SOLE - .02 * leg_out)
    knee_y = -hip_seat
    if hands == "knees":           # one hand ON each knee (forward, at knee height) — never together at the groin
        p["reach"] = {a: (d * (kx + .01 + .03 * slump), knee_y - .03), bk: (d * (kx - .035 + .03 * slump), knee_y - .035)}
    elif hands == "lap":
        p["reach"] = {a: (d * (kx * .55 + .03), knee_y - .05), bk: (d * (kx * .55 - .07), knee_y - .045)}
    elif isinstance(hands, dict):
        p["reach"] = hands
    return p


def sad_sit(t=0., d=1, who="BEN"):
    """sad, slumped on a log/rock: elbows on the knees, head down, a slow breath."""
    br = math.sin(TAU * .25 * t)
    p = sit(t, d, who, emo="sad", hands="knees", slump=.8)
    # isK: both hands on the knees met in front of the lap (owner no-low-hand rule) -> the leading hand stays on the
    # knee, the trailing hand rests flat on the seat beside the hip (a tired lean), far from the other hand
    a, bk = lead(d)
    hs = seat_top(who) + .035
    p["reach"][bk] = (-d * .06, -(hs - .012))
    p.update(root_y=p["root_y"] + .004 * br, look=(.4 * d, .85))
    return p


def kneel(d=1, who="BEN", emo="focused", hands=None):
    """both knees really ON the floor for every build: thighs upright, shins flat behind, toes tucked under."""
    L_ = legs(who)
    yaw, lab_x = .55, .277 * body(who)["hip_w"] * math.cos(.55)
    p = _base(d, yaw, emo=emo, root_y=L_["hip"] - L_["thigh"] - .040, lean=d * .05, look=(.6 * d, .35))
    p["ankles"] = {k: (q * lab_x - d * L_["shin"] * .97, -.050) for k, q in (("l", -1), ("r", 1))}
    p["foot_roll"] = {"l": d * .75, "r": d * .75}
    y = p["root_y"]
    p["reach"] = hands or {lead(d)[0]: (d * .15, y - .405), lead(d)[1]: (-d * .10, y - .44)}      # one on the thigh, one at the side: never both low in front
    return p


def sit_crate(t=0., d=1, who="PARK", splint=True):
    """Ms. Park on a crate, splinted ankle stretched forward, hands on the crate edge / lap, talking."""
    p = sit(t, d, who, emo="smile", hands="lap", leg_out=1. if splint else 0.)
    p.update(mouth=.3 + .3 * math.sin(TAU * 3.1 * t) ** 2, _splint=splint)
    return p


def sofa(t=0., d=1, who="BEN", emo="smile"):
    """sit on a TV sofa, front view (sit=True: foreshortened thighs), hands on the knees, talking."""
    L_ = legs(who)
    hip = SOFA_SEAT(who) + .027
    a, bk = lead(d)
    p = dict(sit=True, motion_yaw=d * .18, seat_contact=1., root_y=(L_["hip"] - hip) - .127, emo=emo,
             mouth=.3 + .35 * math.sin(TAU * 3.2 * t) ** 2, look=(.4 * d, 0.))
    p["ankles"] = {"l": (-.085, -SOLE), "r": (.085, -SOLE)}
    wx = .07 * max(0., body(who)["belly"] - .2)          # big belly (Omar): hands on the knees OUTSIDE the belly
    p["reach"] = {"l": (-.12 - wx, -(hip - .03)), "r": (.13 + wx, -(hip - .03))}
    return p


@lru_cache(maxsize=None)
def SOFA_SEAT(who):
    """front-view seat height (fraction of Hs) for this rig: shin + sole + the foreshortened thigh."""
    L_ = legs(who)
    return L_["knee"] + .035 * .0 - .01


def sofa_sad(t=0., d=1, who="BEN"):
    """low point: front view on the sofa, head down, hands apart on the knees, the ankle band blinking."""
    p = sofa(t, d, who, "sad")
    br = math.sin(TAU * .25 * t)
    p.update(mouth=0., look=(.25 * d, .9), shrug=-.004 + .003 * br, face_roll=d * .05, head_x=.004 * d)
    return p


def table(t=0., d=1, who="BEN", emo="neutral", eat=True):
    """cafeteria / dinner table: 3/4 side sit on a bench, near hand on the table top, the other brings a sandwich up."""
    p = sit(t, d, who, emo=emo, hands="knees")
    a, bk = lead(d)
    k = kf(t % 2.4, [(0, 0.), (.6, 1.), (1.2, 1.), (1.8, 0.), (2.4, 0.)]) if eat else 0.
    p["reach"] = {a: lerp((d * front(who, .27), -TABLE_Y - .03), (d * .235, -.565), k), bk: (d * front(who, .20), -TABLE_Y - .022)}
    p.update(mouth=.18 * abs(math.sin(TAU * 2 * t)) if .6 < t % 2.4 < 1.7 and eat else 0., _eat=a if eat else None, look=(.6 * d, .2 * (1 - k)))
    return p


def table_talk(t=0., d=1, who="ROSIE"):
    p = table(t, d, who, "smile", eat=False)
    a, bk = lead(d)
    b = .5 + .5 * math.sin(TAU * 1.1 * t)
    p["reach"][a] = (d * front(who, .25 + .03 * b), -.44 - .05 * b)
    p.update(mouth=.25 + .4 * abs(math.sin(TAU * 3.3 * t)), look=(.8 * d, -.1), _cape=False)
    return p


# ------------------------------------------------------------------ things in the hands


def fire(t=0., d=1, who="OMAR"):
    """kneel to make fire: both hands hold the glasses out forward over the tinder, tilting them to focus the sun.
    The hands are forward (x ≥ .25) at the kneeling chest line, never in the lap."""
    w = .008 * math.sin(TAU * .7 * t)
    a, bk = lead(d)
    p = kneel(d, who, "focused", {a: (d * (.31 + w), -.285), bk: (d * (.19 + w), -.29)})
    p.update(lean=d * .22, look=(.6 * d, .9), fx={"sweat"} if who == "OMAR" else set())
    return p


def carry(t=0., d=1, who="BEN", walking=True, speed=.8):
    """carry a box/crate at chest height with both hands on its sides; walks (with travel) unless walking=False."""
    p = walk(t, d, who, speed=speed, emo="focused") if walking else _base(d, .9, emo="focused")
    for lab in ("la", "ra"):
        p.pop(lab, None)
    a, bk = lead(d)
    bob = p.get("root_y", 0.)
    p.update(reach={a: (d * .25, -.52 - bob * .3), bk: (d * .03, -.525 - bob * .3)}, lean=-d * .03, look=(.7 * d, 0.),
             mouth=.15, _carry=True)
    if "travel" not in p:
        p["ankles"] = {k_: (v[0] + d * .01, v[1]) for k_, v in I._rest_ankles(p["motion_yaw"]).items()}
    return p


def pedal(t=0., d=1, who="OMAR", rpm=55):
    """pedal a bike: hips ON the saddle, both feet ON the pedals (crank follows rpm), hands on the handlebar, body
    leaning forward above the frame. The bike geometry is bike_geom(who) (fitted to the rig's legs)."""
    g = bike_geom(who)
    a, bk = lead(d)
    ang = TAU * rpm / 60 * t
    p = _base(d, 1.05, emo="focused", root_y=g["root_y"], root_x=d * g["hip_dx"], seat_contact=.0, lean=d * .20,
              look=(.8 * d, 0.), mouth=.2 + .15 * math.sin(TAU * 2.1 * t), fx={"sweat"})
    p["ankles"] = {}
    for lab, off in ((a, 0.), (bk, math.pi)):
        px = g["crank"][0] + g["crank_r"] * math.cos(ang + off)
        py = g["crank"][1] + g["crank_r"] * math.sin(ang + off)
        p["ankles"][lab] = (d * px, py - SOLE * .8)          # the sole rests ON the pedal
    hb = g["bar"]
    p["reach"] = {a: (d * (hb[0] + .015), hb[1] + .012), bk: (d * (hb[0] - .03), hb[1] + .01)}
    p["_mq_air"] = True                                    # feet on the pedals, above the floor
    p["_pedal"] = ang
    return p


ZIP_DROP = 1.10                      # bar height above the floor point, in H


def zipline(t=0., d=1, who="TANK", k=1., scream=True):
    """hang from the zipline T-bar: both hands on the bar above the head, legs bent forward, swinging a little.
    The floor point is ZIP_DROP·Hs below the bar (zip_floor)."""
    a, bk = lead(d)
    sw = math.sin(TAU * 1.1 * t) * .03 * k
    p = _base(d, .35, emo="scared" if scream else "happy", mouth=.95 if scream else .7, arms_back=True,
              lean=-d * (.05 + sw), look=(.8 * d, -.2), fx={"sweat"} if scream else set())
    p["reach"] = {a: (d * .21, -ZIP_DROP), bk: (-d * .19, -ZIP_DROP)}
    p["ankles"] = {a: (d * (.13 + sw), -.10), bk: (d * (.06 + sw), -.07)}
    p["_mq_air"] = True
    return p


def notebook(t=0., d=1, who="BEN", mode="read"):
    """hold a notebook: 'read' = open in both hands at chest height, looking down; 'show' = held up toward the
    others with the leading hand (page facing the camera), the other hand points at the page."""
    a, bk = lead(d)
    if mode == "show":
        return _base(d, .25, emo="sad", mouth=.3 + .25 * math.sin(TAU * 3 * t) ** 2,
                     reach={a: (d * .24, -.62), bk: (d * .10, -.53)}, look=(.5 * d, 0.), _book="show")
    br = .004 * math.sin(TAU * .4 * t)
    return _base(d, .35, emo="focused", reach={a: (d * .25, -.53 + br), bk: (d * .08, -.525 + br)},
                 look=(.4 * d, .75), _book="read")


def cone(t=0., d=1, who="BEN"):
    """speak into a traffic-cone loudspeaker: the narrow end at the mouth, the cone held out forward by the leading
    hand at its middle and the trailing hand near the tip, elbows down."""
    a, bk = lead(d)
    pump = .006 * math.sin(TAU * 2.4 * t)
    return _base(d, .80, emo="smile", mouth=.6 + .3 * abs(math.sin(TAU * 3.3 * t)),
                 reach={a: (d * .27, -.735 + pump), bk: (d * .17, -.74 + pump)}, look=(.9 * d, -.1), lean=-d * .03,
                 _cone=True)


def hammer(t=0., d=1, who="OMAR", rate=1.4):
    """one-hand hammering a nail into a board on a stump at waist height; the other hand holds the board edge."""
    a, bk = lead(d)
    u = (t * rate) % 1
    k = kf(u, [(0, 0.), (.45, 1.), (.62, 0.), (1, 0.)])           # 0 = struck, 1 = raised
    p = _base(d, .85, emo="focused", lean=d * .10, look=(.7 * d, .7), mouth=.0)
    p["reach"] = {a: (d * (.30 + .06 * k), -.46 - .18 * k), bk: (d * .20, -.415)}
    p["_hammer"] = (a, k)
    p["_hit"] = u < .05
    return p


def steer(t=0., d=1, who="OMAR"):
    """steer the boat with a long steering oar held at chest height in both hands, leaning into it."""
    a, bk = lead(d)
    sw = math.sin(TAU * .5 * t)
    return _base(d, .75, emo="focused", lean=d * (.06 + .04 * sw), root_x=d * .01 * sw,
                 reach={a: (d * (.27 + .03 * sw), -.56), bk: (d * (.06 + .03 * sw), -.44)},
                 look=(.85 * d, -.05), _oar=sw, mouth=.2)


def row(t=0., d=1, who="BEN"):
    """row seated on a boat bench: both hands on one oar, pulling from forward-low to the chest."""
    u = (t * .8) % 1
    k = kf(u, [(0, 0.), (.55, 1.), (1, 0.)], ease)
    a, bk = lead(d)
    p = sit(t, d, who, emo="focused", hands={a: (d * (.33 - .22 * k), -.44 + .06 * k),
                                              bk: (d * (.20 - .22 * k), -.36 + .06 * k)})
    p.update(lean=d * (.18 - .26 * k), _row=k)
    return p


def fold_boat(t=0., d=1, who="ROSIE", k=None):
    """fold a paper boat: both hands together at CHEST height (never low), small alternating folds, looking down."""
    u = (t * .9) % 1 if k is None else k
    a, bk = lead(d)
    f = math.sin(TAU * u)
    return _base(d, .30, emo="smile", reach={a: (d * (.19 + .015 * f), -.575 + .012 * f),
                                            bk: (d * (.06 - .015 * f), -.57 - .012 * f)},
                 look=(.35 * d, .75), elbow={a: -d, bk: -d}, _paper=u)


LADDER_STEP, LADDER_X = .19, .27     # rung spacing; rail line in front of the climber (H)


def climb(t=0., d=1, who="KAI", rate=.7, chair=False):
    """climb a vertical ladder seen from the side (profile, facing the ladder): alternate hand over hand, foot over
    foot on the rungs. The floor point = the rung under the planted foot (climb_y gives the world rise)."""
    u = (t * rate) % 1
    rise = LADDER_STEP
    a, bk = lead(d)
    p = _base(d, 1.40, emo="focused", lean=d * .02, root_x=d * .07, look=(.7 * d, -.5))
    lift_a = kf(u, [(0, 0.), (.5, 1.), (1, 1.)])
    lift_b = kf(u, [(0, 0.), (.5, 0.), (1, 1.)])
    base = -(rise * u)                                          # the body rises continuously
    p["root_y"] = 0.
    p["ankles"] = {a: (d * .19, -SOLE - rise * lift_a - base), bk: (d * .19, -SOLE - rise * lift_b - base)}
    # hands on the rungs 3 and 4 steps up (.57 / .76 Hs): low enough that no arm ever crosses the face
    p["reach"] = {a: (d * LADDER_X, -4 * rise - rise * kf(u, [(0, 0.), (.25, 1.), (1, 1.)]) - base + rise),
                  bk: (d * LADDER_X, -3 * rise - rise * kf(u, [(0, 0.), (.55, 0.), (.8, 1.), (1, 1.)]) - base)}
    p["_climb"] = rise * t * rate                               # total rise (world): the floor point moves up
    p["_mq_air"] = True
    if chair:
        p["_chair_back"] = True
    return p


def raft(t=0., d=1, who="BEN", sea=1.):
    """stand on a raft riding the swell: knees soft, arms out a little for balance, the raft + rider bob together
    (raft_bob gives the shared offset)."""
    a, bk = lead(d)
    sw = math.sin(TAU * .45 * t)
    p = _base(d, .35, emo="focused", lean=d * .03 * sw * sea, root_y=.012,
              reach={a: (d * (.25 + .02 * sw), -.43), bk: (-d * (.20 - .02 * sw), -.44)}, look=(.8 * d, -.05), _long=(bk,))
    p["ankles"] = {k_: (v[0] * 1.6, v[1]) for k_, v in I._rest_ankles(p["motion_yaw"]).items()}
    return p


def fold_cape(t=0., d=1, who="BEN"):
    """fold a cape at chest height: hold it open, bring the hands together, smooth it, open the next one (2.4 s)."""
    k = kf(t % 2.4, [(0, 0.), (.5, 0.), (1.1, 1.), (1.8, 1.), (2.4, 0.)])
    a, bk = lead(d)
    w = front(who, 0.)
    return _base(d, .35, emo="neutral", reach={a: (d * (.285 + w - .06 * k), -.555), bk: (d * (.0 + w + .09 * k), -.55)},
                 look=(.45 * d, .65), _fold=k)


def carry_capes(t=0., d=1, who="BEN", walking=True):
    """an armful of folded capes against the chest, hands under the pile; the chin clears the top."""
    p = carry(t, d, who, walking, .75)
    a, bk = lead(d)
    bob = p.get("root_y", 0.)
    p.update(reach={a: (d * .245, -.445 - bob * .3), bk: (d * .075, -.44 - bob * .3)}, emo="neutral", mouth=0., look=(.8 * d, 0.))
    if walking:
        p["_vel"] = ((carry(t + .02, d, who, True, .75)["travel"] - p["travel"]) / .02, 0.)
    return p


def hold_breath(t=0., d=1, who="BEN"):
    """behind the rack: near hand pressed over the mouth, cheeks full, a tiny shiver, eyes on the door."""
    s = .0025 * math.sin(TAU * 8 * t)
    a, bk = lead(d)
    g = legs(who)
    return _base(d, .35, emo="neutral", puff=1., fx={"sweat"}, shrug=.010, head_x=s, brow="up",
                 reach={bk: (d * .055, g["head_y"] + g["head_r"] * .66), a: (d * .13, -.40)}, look=(.9 * d, -.1))


def shoebox(t=0., d=1, who="ROSIE", emo="sad"):
    """hold the open shoebox at the chest, looking down into it."""
    a, bk = lead(d)
    br = .003 * math.sin(TAU * .4 * t)
    return _base(d, .32, emo=emo, reach={a: (d * .265, -.505 + br), bk: (d * .035, -.50 + br)}, look=(.45 * d, .8), _box=True)


def tiny_cast(t=0., d=1, who="BEN"):
    """look at the tiny cast lying on the open leading hand, the other hand just under it."""
    a, bk = lead(d)
    br = .003 * math.sin(TAU * .4 * t)
    return _base(d, .35, emo="sad", reach={a: (d * .225, -.555 + br), bk: (d * .09, -.515 + br)}, look=(.5 * d, .75), _tiny=a)


def film_phone(t=0., d=1, who="BLAZEDAD", low=0.):
    """film with the phone held up in front of the eyes; low 0..1 lowers it to the side (he stops filming)."""
    a, bk = lead(d)
    s = .004 * math.sin(TAU * .8 * t)
    u = ease(low)
    return _base(d, .5, emo="smile" if u < .5 else "sad", mouth=.25 if u < .5 else 0.,
                 reach={a: lerp((d * front(who, .27), -.775 + s), (d * .15, -.37), u), bk: (-d * .125, -.36)},
                 look=(d * .8, lerp(-.05, .7, u)), _phone=a, _low=u)


def stop_filming(t=0., d=1, who="BLAZEDAD"):
    return film_phone(t, d, who, seg(t, .5, 1.3))


def measure(t=0., d=1, who="OMAR"):
    """kneel and measure the floor with the tape: the case in the near hand, the leading hand flat on the tape."""
    a, bk = lead(d)
    s = .012 * math.sin(TAU * .6 * t)
    p = kneel(d, who, "focused", {a: (d * (.40 + s), -.004), bk: (d * .215, -.10)})
    p.update(lean=d * .72, look=(.8 * d, .6), glow=0., _tape=True)
    return p


def show_tape(t=0., d=1, who="OMAR"):
    """'Three metres. I measured twice.' standing, the tape pulled out between both hands at chest height."""
    a, bk = lead(d)
    k = .5 - .5 * math.cos(TAU * .5 * t)
    return _base(d, .35, emo="confident", mouth=.25 + .35 * abs(math.sin(TAU * 3 * t)),
                 reach={a: (d * (.27 + .06 * k), -.56), bk: (d * .13, -.545)}, look=(.6 * d, 0.), _tape2=True)


def kit_wear(t=0., d=1, who="OMAR"):
    """walk with the kit on the back (stage 0; stage=1 adds the ladder in draw(..., stage=1))."""
    p = walk(t, d, who, speed=.9, emo="smile")
    a, bk = lead(d)
    for lab in ("la", "ra"):
        p.pop(lab, None)
    p["reach"] = {bk: (d * .075, -.555), a: (d * .20, -.545)}               # thumbs under the straps
    p["_kit"] = 0
    return p


def kit_pull(t=0., d=1, who="OMAR"):
    """pull the kit on wheels: the near arm trails back to the handle, the far one swings."""
    p = walk(t, d, who, speed=.85, emo="focused")
    a, bk = lead(d)
    p.pop(bk + "a", None)
    p.pop(a + "a", None)
    p["reach"] = {a: (d * (front(who, .15) + .05 * math.sin(TAU * t * .85 / (.92 + .13 * body(who)["belly"]))), -.405), bk: (-d * .300, -.427 + .8 * p.get("root_y", 0.))}      # rides with the shoulder: the arm stays straight
    p.update(lean=d * .06, _kit=2, _long=(bk,))
    return p


KIT_FACE = .40                       # x of the pushed face of the big kit (H)


def kit_push(t=0., d=1, who="OMAR"):
    """push the fridge-size kit: both palms flat on its side, body leaning in, short steps."""
    p = walk(t, d, who, speed=.65, emo="focused")
    a, bk = lead(d)
    for lab in ("la", "ra"):
        p.pop(lab, None)
    p.update(lean=d * .17, reach={a: (d * KIT_FACE, -.60), bk: (d * KIT_FACE, -.50)}, mouth=.3, fx={"sweat"}, _kit=3)
    return p


def pull_cord(t=0., d=1, who="OMAR"):
    """grab the cord on the big kit and yank it back with the whole body (.7 s in; hold; 1.8 s)."""
    u = kf(t % 1.8, [(0, 0.), (.45, 0.), (.70, 1.), (1.8, 1.)], ease)
    a, bk = lead(d)
    return _base(d, .75, emo="angry" if u < .5 else "happy", mouth=.35 + .6 * u, lean=d * lerp(.12, -.16, u),
                 reach={a: lerp((d * .37, -.57), (d * .20, -.64), u), bk: lerp((d * .29, -.53), (d * .12, -.58), u)},
                 look=(.9 * d, lerp(0., -.5, u)), _cord=u, _kit=3, glow=0.)


def scanner(t=0., d=1, who="VALE", aim=0., beep=0., needle=None):
    """hold the scanner at the chest (aim 0) or point it at the target (aim 1); it sweeps slowly."""
    a, bk = lead(d)
    s = math.sin(TAU * .4 * t)
    u = ease(aim)
    n = (.22 + .08 * s) if needle is None else needle
    return _base(d, lerp(.45, .62, u), emo="focused", reach={a: (d * lerp(.235, .305, u), lerp(-.505, -.635, u) + .008 * s),
                                                          bk: (d * lerp(.09, .17, u), lerp(-.49, -.60, u) + .008 * s)},
                 look=(.8 * d, lerp(.5, 0., u)), lean=d * .03 * u, _scan=dict(needle=n, beep=beep, up=u))


def scanner_aim(t=0., d=1, who="VALE"):
    return scanner(t, d, who, 1., 1., clamp(.55 + .45 * seg(t, 0., 1.2) + .03 * math.sin(40 * t)))


# ------------------------------------------------------------------ powers


def fireball(t=0., d=1, who="BLAZE", mode="fail"):
    """2.6 s: wind-up (0-.9, the orb grows in the cocked near hand), throw (.9-1.1), then mode 'fail': he stares at his
    empty hands; mode 'fire': follow-through. rig['orb'] = (x, y) of the throwing hand, pose['_orb'] = size 0..1."""
    a, bk = lead(d)
    near = [(0, (d * .06, -.52)), (.55, (-d * .135, -.565)), (.88, (-d * .150, -.575)), (1.06, (d * .30, -.655)), (1.3, (d * .29, -.58))]
    far = [(0, (d * .18, -.53)), (.55, (d * .27, -.60)), (.88, (d * .28, -.60)), (1.06, (d * .17, -.47)), (1.3, (d * .17, -.46))]
    if mode == "fail":
        near += [(1.55, (d * .27, -.56)), (1.9, (d * .095, -.52)), (9, (d * .095, -.52))]
        far += [(1.55, (d * .18, -.47)), (1.9, (d * .245, -.535)), (9, (d * .245, -.535))]
    dy = legs(who)["sh_y"] - legs("BLAZE")["sh_y"]                          # a child has low shoulders: no folded arm at the cheek
    near, far = ([(u, (q[0], q[1] + dy)) for u, q in v] for v in (near, far))
    lean = kf(t, [(0, 0.), (.88, -d * .13), (1.06, d * .17), (1.3, d * .13), (1.9, 0.)])
    p = _base(d, kf(t, [(0, .5), (.88, .75), (1.9, .40)]), lean=lean, reach={bk: kf(t, near), a: kf(t, far)}, look=(.9 * d, 0.),
              emo="angry", mouth=.2 + .6 * seg(t, .85, 1.05) * (1 - seg(t, 1.35, 1.5)))
    rest = I._rest_ankles(p["motion_yaw"])
    sp = kf(t, [(0, 0.), (.5, 1.), (1.3, 1.), (1.9, 0.)])                   # wide stance for the throw
    p["ankles"] = {a: (rest[a][0] + d * .055 * sp, -SOLE), bk: (rest[bk][0] - d * .055 * sp, -SOLE)}
    p["root_y"] = .012 * sp
    p["_orb"] = seg(t, .1, .85) * (1 - seg(t, .98, 1.04))
    if mode == "fail" and t > 1.5:
        p.update(emo="shock" if t < 2.0 else "sad", mouth=.15, look=(.5 * d, .75))
    p["_vel"] = (d * 2.2 * seg(t, .88, 1.) * (1 - seg(t, 1.1, 1.6)), 0.)
    return p


def stare_hands(t=0., d=1, who="BLAZE"):
    """confused look at his own smoking hands."""
    p = fireball(2.2, d, who)
    p.update(smoke=1., look=(.5 * d, .75 + .05 * math.sin(t)), root_y=.003 * math.sin(TAU * .4 * t), _orb=0.)
    return p


def sneeze(t=0., d=1, who="PIP", tiny=False):
    """2.0 s: ah... aah... (head back, mouth opens, shoulders rise) CHOO at 1.25 s, sniff. tiny=True: a small achoo."""
    a, bk = lead(d)
    u = kf(t, [(0, 0.), (.45, .45), (.6, .35), (1.15, 1.), (1.25, 1.)])
    v = seg(t, 1.25, 1.35) * (1 - seg(t, 1.55, 1.95))
    k = .45 if tiny else 1.
    p = _base(d, .55, emo="scared" if t < 1.0 else "neutral", blink=seg(t, .9, 1.1) * (1 - seg(t, 1.7, 1.9)), mouth=.25 + .75 * max(u if t < 1.25 else 0, v),
              lean=d * k * (-.13 * u * (t < 1.25) + .30 * v), face_roll=d * k * (-.32 * u * (t < 1.25) + .18 * v), shrug=.012 * u,
              reach={a: lerp((d * .14, -.36), (d * .22, -.56), max(u, v)), bk: (-d * .125 - d * .03 * v, -.36)}, look=(.4 * d, -.5 * u),
              _gust=v * k, _tiny_sneeze=tiny)
    if t < 1.25:
        p["head_x"] = -d * .012 * u * k
    return p


def ice_panic(t=0., d=1, who="ICE"):
    """panicking girl: hands up beside the shoulders, looking at what they do."""
    s = .008 * math.sin(TAU * 6 * t)
    a, bk = lead(d)
    return _base(d, .3, emo="scared", mouth=.6, fx={"sweat"}, reach={a: (d * .245, -.65 + s), bk: (d * .115, -.595 - s)},
                 look=(.6 * d * math.sin(TAU * .7 * t), .3), lean=-d * .04, root_y=.006 + .004 * math.sin(TAU * 3 * t))


def strawberry(t=0., d=1, who="JUNE"):
    """June waves a hand over the capes: a slow circle at chest height, a shy smile."""
    a, bk = lead(d)
    w = TAU * .7 * t
    return _base(d, .42, emo="smile", mouth=.2, reach={a: (d * (.27 + .035 * math.cos(w)), -.56 + .035 * math.sin(w)), bk: (-d * .12, -.355)},
                 look=(.8 * d, .3), _berry=a)


# ------------------------------------------------------------------ in the air


def _air(p, rot=0., off=(0., 0.), vel=(0., 0.)):
    p.update(_rot=rot, _off=off, _vel=vel, _mq_air=True, no_shadow=True)
    return p


def _roll(p, k, d):
    p["foot_roll"] = {"l": d * k, "r": d * k}
    return p


def hover(t=0., d=1, who="ROSIE", emo="smile"):
    """float upright: toes down, one knee bent, slow bob, hands a little out."""
    bob = .022 * math.sin(TAU * .55 * t)
    a, bk = lead(d)
    p = _base(d, .45, emo=emo, reach={a: (d * .215, -.44 + .01 * math.sin(TAU * .55 * t + 1)), bk: (-d * .17, -.42)}, look=(.6 * d, .1))
    p["ankles"] = {a: (d * .055, -.055), bk: (-d * .045, -.095)}
    return _roll(_air(p, 0., (0., bob), (d * .55 + .15 * math.sin(t), -.10)), .55, d)


def hover_low(t=0., d=1, who="ROSIE"):
    """around the corner: hovering low, pale, she heard every word."""
    p = hover(t, d, who, "scared")
    p.update(mouth=.12, reach={lead(d)[0]: (d * .16, -.42), lead(d)[1]: (d * .075, -.545)}, look=(.9 * d, 0.))
    return p


def hover_teach(t=0., d=1, who="TEACHER"):
    """the teacher by the ceiling: hovering with an open book in the leading hand, talking."""
    p = hover(t, d, who)
    a, bk = lead(d)
    p.update(mouth=.2 + .4 * abs(math.sin(TAU * 3 * t)), _book=a)
    p["reach"] = {a: (d * .23, -.545), bk: (-d * .13, -.37)}
    return p


CRUISE, FLY_V = 1.22, 3.4            # body angle from upright (rad), speed (H/s)


def _fly_pose(d, who, t, arms="one"):
    a, bk = lead(d)
    fl = .010 * math.sin(TAU * 1.7 * t)
    p = _base(d, 1.15, emo="smile", mouth=.35, face_roll=-d * .95, look=(.7 * d, -.1),
              reach={a: (d * .205, -.885), bk: (-d * .080, -.335) if arms == "one" else (d * .300, -.700)})
    p["ankles"] = {a: (d * .012 + fl * .6, -SOLE - .004), bk: (-d * .050 - fl * .6, -SOLE - .010)}
    return _roll(p, .75, d)


def cruise(t=0., d=1, who="ROSIE", v=FLY_V):
    """fast level flight, belly down, one fist forward; the face looks ahead, the cape streams along the back."""
    return _air(_fly_pose(d, who, t), d * CRUISE, (d * v * t, .03 * math.sin(TAU * .8 * t)), (d * v, 0.))


def fly_up(t=0., d=1, who="ROSIE", v=2.6):
    """shoot up steeply, one fist up."""
    p = _fly_pose(d, who, t)
    p.update(face_roll=-d * .25, emo="focused", mouth=0.)
    return _air(p, d * .38, (d * v * .37 * t, -v * .93 * t), (d * v * .37, -v * .93))


def dive(t=0., d=1, who="ROSIE", v=3.2, ang=2.35):
    """dive head first (ang = body angle from upright), both fists forward."""
    p = _fly_pose(d, who, t, "both")
    p.update(emo="focused", mouth=0., face_roll=-d * 1.25)
    vx, vy = d * v * math.sin(ang), -v * math.cos(ang)
    q = _air(p, d * ang, (vx * t, vy * t), (vx, vy))
    w = d * .85                                                 # the airflow lifts the cape off her back
    q["_vel"] = (vx * math.cos(w) - vy * math.sin(w), vx * math.sin(w) + vy * math.cos(w))
    return q


LOOP_T, LOOP_R = 1.8, .95            # one loop: seconds, radius (H)


def loop(t=0., d=1, who="ROSIE"):
    """an inside loop: starts level at the bottom, up, over the top on her back, down; the head always leads."""
    ph = TAU * t / LOOP_T
    v = TAU * LOOP_R / LOOP_T
    p = _fly_pose(d, who, t)
    p["mouth"] = .6
    return _air(p, d * (CRUISE + .25 - ph), (d * LOOP_R * math.sin(ph), -LOOP_R * (1 - math.cos(ph))), (d * v * math.cos(ph), -v * math.sin(ph)))


def _floor_sit(d, who, up=0.):
    """sitting on the bottom on the floor, legs forward; up 0..1 = arms and legs flung up (falling)."""
    leg = K.CAST[who]["body"]["leg_len_ratio"]
    th = K.CAST[who]["body"]["leg_thick"]
    a, bk = lead(d)
    p = _base(d, 1.0, root_y=leg - .045 - th * .5, lean=-d * lerp(.10, .22, up))
    ry = p["root_y"]
    kx = (leg - SOLE) * .93
    p["ankles"] = {a: (d * lerp(kx, kx * .84, up), lerp(-.04, -.21, up)), bk: (d * lerp(kx * .93, kx * .70, up), lerp(-.045, -.14, up))}
    p["foot_roll"] = {"l": -d * 1.1, "r": -d * 1.1}
    p["reach"] = {a: lerp((d * .21, -.17), (d * .22, -.86 + ry), up), bk: lerp((-d * .125, -.055), (d * .215, -.63 + ry), up)}
    p["_no_hem"] = True
    return p


FALL_M = 3.


def fall_land(t=0., d=1, who="X3:teen", h=FALL_M):
    """the power goes out: a beat of shock in the air, a real 3 m free fall, a landing on the bottom, a dazed look.
    `floor` = the ground. Impact at rig time FALL_T(h) = .25 + sqrt(2h/g)."""
    t0, ti = .25, .25 + math.sqrt(2 * h / G)
    H = hm(who)
    if t < ti:
        y = h - .5 * G * max(0., t - t0) ** 2
        k = seg(t, .05, .35)
        p = _floor_sit(d, who, 1.)
        hv = hover(0., d, who, "shock")
        for key in ("reach", "ankles"):
            p[key] = {q: lerp(hv[key][q], p[key][q], k) for q in ("l", "r")}
        for key in ("root_y", "lean"):
            p[key] = lerp(hv.get(key, 0.), p[key], k)
        p["foot_roll"] = {q: lerp(d * .55, -d * 1.1, k) for q in "lr"}
        p.update(emo="shock", mouth=.8, look=(.3 * d, .6), fx={"shockwhite"})
        return _air(p, -d * .16 * math.sin(math.pi * seg(t, t0, ti)), (0., -y / H), (0., G * max(0., t - t0) / H))
    u = t - ti
    p = _floor_sit(d, who, math.exp(-9 * u) * math.cos(14 * u))
    sq = .035 * math.exp(-8 * u) * math.cos(20 * u)
    p["root_y"] = p["root_y"] + max(0., sq) * .4
    p["lean"] += d * .10 * math.exp(-5 * u) * math.sin(14 * u)
    p.update(emo="shock" if u < .35 else "sad", mouth=.5 if u < .35 else .15, look=(.3 * d, -.3), _off=(0., 0.), _impact=u,
             _vel=(0., 3.5 * math.exp(-6 * u)))
    return p


def curl(t=0., d=1, who="BLAZE"):
    """curled up in the eye of the fire: knees to the chest, hands clamped on the head, screaming."""
    s = .005 * math.sin(TAU * 9 * t)
    leg = K.CAST[who]["body"]["leg_len_ratio"]
    a, bk = lead(d)
    # nearly frontal, so both forearms run OUTSIDE the face: elbows out, hands on the sides of the head
    p = _base(d, .19, emo="scared", mouth=1., lean=d * .10, look=(.2 * d, .3), fx={"sweat"}, face_roll=d * .10,
              reach={a: (d * .165, -.90 + s), bk: (-d * .150, -.90 - s)}, elbows={a: (d * .265, -.775), bk: (-d * .255, -.775)}, _no_hem=True)
    p["ankles"] = {a: (d * .085, -leg + .080), bk: (-d * .050, -leg + .090)}
    p["knees"] = {a: (d * .135, -leg - .085), bk: (-d * .100, -leg - .075)}
    p["foot_roll"] = {"l": -.25, "r": .25}
    return _air(p, d * .16 * math.sin(TAU * .35 * t), (0., .03 * math.sin(TAU * .5 * t)), (0., 3.4 + .3 * math.sin(3 * t)))


# ------------------------------------------------------------------ small prop painters (from rankzero/rz_fx, centimetres inside _x_at)


def _x_fin(c, col, lw=0., a=1.):
    c.set_source_rgba(*C(col), a); c.fill_preserve() if lw else c.fill()
    if lw:
        c.set_source_rgba(*C('3a2f3e'), a); c.set_line_width(lw); c.stroke()


def _x_halo(c, x, y, rx, ry, col, a):
    c.save(); c.translate(x, y); c.scale(max(rx, 1), max(ry, 1))
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, *C(col), a); g.add_color_stop_rgba(1, *C(col), 0)
    c.set_source(g); c.new_path(); c.arc(0, 0, 1, 0, TAU); c.fill(); c.restore()


def _x_box(c, x, y, w, h, col, r=8, lw=3., a=1.):
    I.rrect(c, x, y, w, h, max(0, min(r, abs(w) / 2, abs(h) / 2)))
    _x_fin(c, col, lw, a)


def _x_oval(c, x, y, rx, ry, col, lw=3., a=1., out=True):
    I.ell(c, x, y, max(rx, .1), max(ry, .1))
    if out:
        _x_fin(c, col, lw, a)
    else:
        c.set_source_rgba(*I.C(col), a)
        c.fill()


def _x_line(c, pts, col, w=3., a=1.):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(*I.C(col), a)
    c.set_line_width(w)
    c.stroke()


def _x_poly(c, pts, col, lw=3., a=1., out=True):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    if out:
        _x_fin(c, col, lw, a)
    else:
        c.set_source_rgba(*I.C(col), a)
        c.fill()


def _x_text(c, text, x, y, size=32, col='3a2f3e', bold=True, font="Nunito", anchor="c"):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(text)
    dx = {"c": e.x_advance / 2, "l": 0, "r": e.x_advance}[anchor]
    c.move_to(x - dx, y)
    c.set_source_rgb(*I.C(col))
    c.show_text(text)
    return e.x_advance


class _x_at:
    """with _x_at(c, x, y, s): local centimetres, s = px per metre."""
    def __init__(self, c, x=0, y=0, s=100, a=0):
        self.c, self.q = c, (x, y, s, a)

    def __enter__(self):
        x, y, s, a = self.q
        self.c.save(); self.c.translate(x, y); self.c.rotate(a); self.c.scale(s / 100, s / 100)

    def __exit__(self, *_):
        self.c.restore()


def _x_label(c, text, x, y, size, col='3a2f3e'):
    _x_text(c, text, x, y + .35 * size, size, col)


def _x_unit(v):
    return max(0,min(1,v))


def _x_dot(c,x,y,r,col='fffbea',alpha=1,h=1):
    _x_oval(c,x,y,r,r*h,col,0,alpha,False)


def _x_star(c,x,y,r,col='fffbea'):
    _x_poly(c,[(x+math.sin(i*math.pi/4)*r*(.23 if i%2 else .72),
             y+math.cos(i*math.pi/4)*r*(.23 if i%2 else 1)) for i in range(8)],col,0,1,False)


def _x_berries(c,x,y,t,s):
    with _x_at(c,x,y,s):
        for i in range(22):
            p=(i*.618+t*.81)%1
            X,Y=49*p*math.cos(i*9),-p*(49+26*math.sin(i))
            _x_halo(c,X,Y,14,14,'ff609d',.5*(1-p))
            _x_star(c,X,Y,7*math.sin(math.pi*p),'ff609d' if i%3 else 'fffbea')


def _x_wheels(c,w,travel):
    for x in [-w,w]:
        with _x_at(c,x,-5,100,travel/5):
            _x_dot(c,0,0,5,'3a2f3e')
            _x_dot(c,0,0,3,'a3acbf')
            _x_line(c,[(-2,0),(2,0)],'fffbea',1)


def _x_contents(c,x,y,s):
    with _x_at(c,x,y,s):
        _x_box(c,-6,-23,12,23,'ed4143',4,1)
        _x_box(c,-3,-26,6,4,'3a2f3e',1,.7)
        _x_line(c,[(-5,-26),(6,-29)],'3a2f3e',1.6)
        _x_line(c,[(-1,-25),(-8,-23),(-10,-15)],'3a2f3e',1.8)
        _x_box(c,-5,-15,10,8,'fffbea',1,.5)
        _x_label(c,'FIRE',0,-11,3)
        _x_oval(c,14,-4,7,4,'ffcb45',.8)
        _x_oval(c,11,-9,4,4,'ffcb45',.8)
        _x_dot(c,10,-10,.8,'3a2f3e')
        _x_oval(c,7,-8,2.3,1,'ff7a29',.5)
        _x_oval(c,16,-4,3.6,2,'ffad24',.4)
        for j in [-1,1]:
            with _x_at(c,-18,-6,100,j*.66):
                _x_box(c,-2,-7,4,14,'f7be91',2,.6)
                _x_box(c,-1.6,-2,3.2,4,'fffbea',.4,.3)
                for Y in [-4,4]:_x_dot(c,0,Y,.45,'3a2f3e')


def _x_kit(c,x,y,s,stage=0,travel=0,opened=False):
    with _x_at(c,x,y,s):
        if stage>=2:
            _x_wheels(c,28 if stage==3 else 14,travel)
            _x_box(c,-34 if stage==3 else -21,-12,68 if stage==3 else 42,4,'86889b',1,1)
            c.translate(0,-10)
        if stage==3:c.scale(1.72,2.88)
        _x_box(c,-8,-55,16,9,'3a2f3e',4,1)
        _x_box(c,-17,-50,34,50,'9e2342',9,1.7)
        _x_box(c,-17,-49,32,45,'ec4646',8,1)
        _x_line(c,[(-13,-33),(-13,-41),(-9,-45),(8,-45)],'ff9571',1.6)
        if opened:
            _x_oval(c,-1,-39,14,8,'3a2f3e',1)
            _x_contents(c,x=0,y=-36,s=62)
        else:
            _x_box(c,-4,-43,8,17,'fffbea',1,0)
            _x_box(c,-9,-38,18,7,'fffbea',1,0)
        _x_box(c,-16,-23,31,21,'bc2434',5,1)
        _x_line(c,[(-13,-19),(12,-19)],'ffcb45',1.4)
        with _x_at(c,0,-11):
            if stage==3:c.scale(1,.69)
            _x_label(c,'EMERGENCY',-.5,-2,3.5,'fffbea')
            _x_label(c,'KIT',0,4,6,'fffbea')
        if stage:
            for j in range(8):
                _x_line(c,[(16,-j*7-4),(26,-j*7-4)],'bacadb',2.2)
            for X in [16,26]:
                _x_box(c,X-1.5,-57,3,56,'e8e5d2',1,.9)
            for Y in [-36,-14]:_x_box(c,13,Y,16,4,'563751',1,.7)


def _x_tape(c,x,y,s,length=3):
    with _x_at(c,x,y,s):
        w=100*length
        _x_box(c,0,-3,w,3,'ffcb45',.3,.45)
        for i in range(0,int(w)+1,2):
            _x_line(c,[(i,-3),(i,-1 if i%10==0 else -2)],'3a2f3e',.38)
        _x_box(c,-10,-10,11,10,'ff8025',3,1)
        _x_dot(c,-5,-5,3,'3a2f3e')
        _x_box(c,w-1,-5,1,5,'bebec6',0,.4)


def _x_vending(c,x,y,s,u=0):
    with _x_at(c,x,y,s):
        _x_box(c,-47,-187,94,187,'932842',6,3)
        _x_box(c,-46,-186,89,181,'dd4344',6,1)
        _x_label(c,'COCOA',-2,-169,14,'fffbea')
        _x_box(c,-39,-154,62,99,'392a40',3,2)
        for j in range(4):
            for i in range(4):
                X,Y=-36+i*14,-149+j*23
                _x_box(c,X,Y,11,17,['ff609d','ffcb45','62cfbe'][i%3],1,1)
                _x_box(c,X,Y+3,11,9,'814238',1,.5)
                _x_star(c,X+5,Y+7,4)
            _x_line(c,[(-37,Y+19),(21,Y+19)],'fffbea',1)
        _x_box(c,26,-129,14,39,'3a2f3e',2,1)
        for i in range(9):_x_dot(c,29+4*(i%3),-109+5*(i//3),1,'fffbea')
        _x_box(c,28,-124,10,6,'80faff',1,0)
        _x_box(c,-33,-43,58,27,'3a2f3e',4,1)
        if u:
            for j in range(6):
                X=-25+j*8
                p=_x_unit(u*3-.14*j)
                _x_line(c,[(X,-27),(X+math.sin(j)*4,-27+27*p)],'713623',7)
                _x_line(c,[(X-2,-27),(X-2+math.sin(j)*4,-27+26*p)],'c47942',1)
            if u>1/3:
                for j in range(6):
                    _x_dot(c,-20+j*9,3*math.sin(j*5),(.5+u)*(u-1/3)*(34+j*4),'713623',1,.18)
                _x_line(c,[(-14,-2),(4,1),(29,0)],'db8953',1.6)


def _x_scanner(c,x,y,t,s,u,beep=0,d=1):
    with _x_at(c,x,y,s):
        _x_oval(c,0,0,10,10,'fffbea',1)
        for i in range(9):
            a=(i-4)*.31
            _x_line(c,[(7*math.sin(a),3-7*math.cos(a)),(9*math.sin(a),3-9*math.cos(a))],'ed4143' if i>=7 else '3a2f3e',.7)
        a=(u-.5)*2.48
        _x_line(c,[(0,3),(8*math.sin(a),3-8*math.cos(a))],'ed4143',1)
        _x_dot(c,0,3,1,'3a2f3e')
        _x_label(c,'NULL',0,6,2.8,'ed4143' if u>.94 else '3a2f3e')
        if beep:
            for j in range(3):
                p=(t*3+j/3)%1
                _x_line(c,[(d*(12+15*p)*math.cos(i*.06),(12+15*p)*math.sin(i*.06)) for i in range(-10,11)],'ffcb45',1,beep*(1-p))


def _x_band(c,x,y,t,s,cut=False):
    with _x_at(c,x,y,s):
        _x_box(c,-8,-3,16,6,'af2037',1,.55)
        if cut:
            _x_poly(c,[(7,-3),(13,-5),(14,0),(8,3)],'ed4143',.5)
            for X in [9,11,13]:_x_dot(c,X,-1,.5,'3a2f3e')
        _x_box(c,-4,-4,8,8,'ed4143',1,.5)
        _x_dot(c,0,0,2,'3a2f3e')
        if not cut:
            k=.5+.5*math.cos(12*t)
            _x_halo(c,0,0,11,11,'ed4143',k)
            _x_dot(c,0,0,1.7,'ff9079',k)


def _x_arm_cast(c,x,y,s):
    with _x_at(c,x,y,s):
        _x_poly(c,[(-13,0),(-14,-10),(-10,-13),(-5,-12),(9,-12),(13,-9),(12,-1),(8,0)],'ffefd8',.65)
        for i in range(-10,10,4):
            _x_line(c,[(i,-11),(i+2,-1)],'dacabb',.43)
        _x_oval(c,11,-6,2.6,5.4,'fffbea',.5)
        _x_oval(c,11.5,-6,1.46,3.53,'b69482',.3)
        glyphs=[[(3,0),(0,0),(0,2),(3,2),(3,4),(0,4)],
                [(0,0),(3,0),(3,4),(0,4),(0,0)],
                [(0,4),(0,0),(3,0),(3,2),(0,2),(3,4)],
                [(0,0),(1.5,2),(3,0),(1.5,2),(1.5,4)]]
        for j,i in enumerate([0,1,2,2,3]):
            for n in range(4):
                _x_line(c,[(-11+j*4+X+.13*math.sin(n*8+m),-8+Y+.16*math.cos(j+n+m)) for m,(X,Y) in enumerate(glyphs[i])],'17853e',.53,.78)


def _x_shoebox(c,x,y,s,opened=True,kept=False):
    with _x_at(c,x,y,s):
        _x_box(c,-19,-19,38,19,'c9784d',1,.6)
        if opened:
            _x_box(c,-19,-36,38,18,'efbe84',1,.6)
            _x_box(c,-17,-34,34,14,'f8dba9',1,.4)
            _x_box(c,-18,-18,36,13,'945340',.5,.4)
            _x_arm_cast(c,-5,-6,86)
            if kept:
                with _x_at(c,12,-12,55,-1.42):_x_band(c,0,0,0,100,True)
        else:_x_box(c,-20,-20,40,16,'f6b370',1,.7)
        _x_box(c,-19,-6,38,6,'c87e54',.4,.42)


def _x_phone(c,x,y,s,draw=None,a=0):
    with _x_at(c,x,y,s,a):
        _x_box(c,-4,-8,8,16,'38314b',1,.5)
        if draw:
            draw(c,-3.5,-7,7,14)
        else:
            for Y in [-6,-4]:
                _x_oval(c,-2.3,Y,.84,.84,'181a29',.25)
                _x_dot(c,-2.5,Y-.2,.26,'80faff')
            _x_dot(c,-.52,-5,.48,'fffbea')


def _x_castle(c,x,y,s,u,squash=0,layer='all'):
    if not u:return
    with _x_at(c,x,y,s):
        c.scale(.09+.91*_x_unit(2*u),.04+.96*_x_unit((u-.31)/.69))
        cols=['ed4143','ff912c','ffcb45','68d37e','4bcde4','ac75da']
        if layer!='front':
            for i,col in enumerate(cols):
                _x_box(c,-348+116*i,-225,118,193,col,28,4)
                _x_line(c,[(-327+116*i,-178),(-327+116*i,-102)],'fffbea',8,.35)
            for X in [-345,345]:
                _x_box(c,X-55,-304,110,273,'ff5678',34,5)
                for j in range(3):_x_box(c,X-55+39*j,-340,34,67,'ffcb45',15,4)
                _x_box(c,X-63,-290,126,39,'9759cb',17,4)
                _x_line(c,[(X-33,-232),(X-33,-102)],'fffbea',11,.46)
            _x_box(c,-323,-140,646,122,'624096',42,4)
        if layer!='back':
            for i in range(15):
                X=(i-7)*52
                h=97-51*squash*(1-(X/390)**2)**3
                _x_box(c,X-28,-h,56,h,cols[i%6],22,3)
                _x_line(c,[(X-11,-h+13),(X+6,-h+13)],'fffbea',6,.62)


# ------------------------------------------------------------------ props of the island moves


@lru_cache(maxsize=None)
def bike_geom(who):
    """kid's bike sized to the rider's legs (Hs units, x forward of the floor point, y up negative):
    saddle top, crank centre + radius, handlebar grip, wheel radius, axles."""
    L_ = legs(who)
    leg = L_["thigh"] + L_["shin"]                   # hip -> ankle
    wr = .13                                         # wheel radius (a kid's bike, sized to the rig's short legs)
    crank_r = .055
    crank = (.03, -(wr + .015))                      # bottom bracket just above the axles
    hip_dx = -.05
    # the low pedal sits .88 leg below the hips (knee still a little bent)
    hip_on = (-crank[1] - crank_r + SOLE * .8) + math.sqrt(max(.01, (leg * .92) ** 2 - (crank[0] - hip_dx) ** 2))
    return dict(saddle=(hip_dx, -(hip_on - .028)), root_y=L_["hip"] - hip_on, hip_dx=hip_dx, crank=crank,
                crank_r=crank_r, bar=(.25, -(hip_on + .13)), wheel_r=wr, rear=(-.33, -wr), front=(.34, -wr))


def _box(c, x, y, w, h, fill, line=INK, lw=2., r=0.):
    I.rrect(c, x, y, w, h, r) if r else c.rectangle(x, y, w, h)
    _rgb(c, fill); c.fill_preserve(); _rgb(c, line); c.set_line_width(lw); c.stroke()


def _wood(c, x, y, w, h, col="b07a45", lw=2., grain=3):
    _box(c, x, y, w, h, col, I.dark(C(col), .55), lw, min(w, h) * .12)
    for j in range(grain):
        yy = y + h * (j + 1) / (grain + 1)
        _line(c, [(x + w * .08, yy), (x + w * .92, yy + h * .03)], I.dark(C(col), .3), lw * .5, .6)


def stump_board(c, x, floor, H, d=1):
    """a stump with a plank on it (hammer target), plank top at .385 Hs."""
    lw = max(1.5, H * .006)
    sx = x + d * .38 * H
    _box(c, sx - .09 * H, floor - .38 * H, .18 * H, .38 * H, "8a5a33", "4a2e18", lw, .02 * H)
    I.ell(c, sx, floor - .38 * H, .09 * H, .025 * H); _rgb(c, "c89a62"); c.fill_preserve(); _rgb(c, "4a2e18"); c.stroke()
    _wood(c, sx - .22 * H, floor - .415 * H, .44 * H, .035 * H, "c7924f", lw, 1)


def sofa_prop(c, x, floor, H, layer="back", w=1.2, seat=None):
    """studio sofa, front view. layer 'back' = back cushions + seat (before the sitters), 'front' = armrests."""
    s = seat or .22
    col, dk = C("e26d5a"), C("8e3428")
    lw = max(1.5, H * .006)
    x0, x1 = x - w * H / 2, x + w * H / 2
    if layer == "back":
        _box(c, x0, floor - (s + .40) * H, x1 - x0, .44 * H, I.dark(col, .08), dk, lw, .06 * H)
        n = 2
        for j in range(n):
            cx0 = x0 + .08 * H + j * (x1 - x0 - .16 * H) / n
            _box(c, cx0 + .01 * H, floor - (s + .33) * H, (x1 - x0 - .16 * H) / n - .02 * H, .30 * H, col, dk, lw, .05 * H)
        _box(c, x0 + .05 * H, floor - (s + .03) * H, x1 - x0 - .1 * H, s * H - .02 * H, I.mix(col, C("ffffff"), .1), dk, lw, .03 * H)
        for xx in (x0 + .1 * H, x1 - .1 * H):
            _box(c, xx - .02 * H, floor - .05 * H, .04 * H, .05 * H, "4a3a36", "2a1d1a", lw)
    else:
        for xx in (x0, x1 - .12 * H):
            _box(c, xx, floor - (s + .16) * H, .12 * H, (s + .12) * H, I.dark(col, .05), dk, lw, .04 * H)


def bike_prop(c, x, floor, H, who, d=1, ang=0., layer="back"):
    """bike fitted to the rider (bike_geom). layer 'back' = wheels, frame, saddle, far pedal (before the rider);
    'front' = near crank arm + pedal + handlebar grip (after the rider)."""
    g = bike_geom(who)
    P = lambda q: (x + d * q[0] * H, floor + q[1] * H)
    lw = max(1.5, H * .007)
    red, dk = C("d9503f"), C("7a2018")
    cr = P(g["crank"])
    if layer == "back":
        for wq in (g["rear"], g["front"]):
            wx, wy = P(wq); r = g["wheel_r"] * H
            c.new_path(); c.arc(wx, wy, r, 0, TAU); _rgb(c, "2f2f38"); c.set_line_width(lw * 3); c.stroke()
            c.new_path(); c.arc(wx, wy, r * .86, 0, TAU); _rgb(c, "cfd2d8"); c.set_line_width(lw * .6); c.stroke()
            for k_ in range(8):
                a_ = k_ * TAU / 8 + ang * .5
                _line(c, [(wx, wy), (wx + r * .84 * math.cos(a_), wy + r * .84 * math.sin(a_))], "b8bcc4", lw * .4)
            I.ell(c, wx, wy, lw * 1.4, lw * 1.4); _rgb(c, "8a8a96"); c.fill()
        rear, front = P(g["rear"]), P(g["front"])
        sad = P(g["saddle"]); bar = P(g["bar"])
        head = P((g["front"][0] - .07, g["bar"][1] + .12))
        tube = [rear, cr, (sad[0], sad[1] + .03 * H), rear]
        for col, ww in ((dk, lw * 3.2), (red, lw * 2.2)):
            _line(c, tube, col, ww)
            _line(c, [cr, head, (sad[0] + d * .02 * H, sad[1] + .04 * H)], col, ww)
            _line(c, [head, front], col, ww)
        _line(c, [head, bar], "6a6a74", lw * 1.8)
        _line(c, [(sad[0], sad[1] + .045 * H), (sad[0], sad[1])], "6a6a74", lw * 1.6)
        I.rrect(c, sad[0] - .06 * H, sad[1] - .018 * H, .12 * H, .03 * H, .012 * H)
        _rgb(c, "2a2a2a"); c.fill()
        # far crank + pedal
        far = (cr[0] - g["crank_r"] * H * math.cos(ang) * d, cr[1] - g["crank_r"] * H * math.sin(ang))
        _line(c, [cr, far], "55555f", lw * 1.6)
        _box(c, far[0] - .03 * H, far[1] - .006 * H, .06 * H, .012 * H, "3a3a44", "1a1a20", lw * .5)
        I.ell(c, cr[0], cr[1], .028 * H, .028 * H); _rgb(c, "8a8a96"); c.fill_preserve(); _rgb(c, "3a3a44")
        c.set_line_width(lw * .6); c.stroke()
    else:
        near = (cr[0] + g["crank_r"] * H * math.cos(ang) * d, cr[1] + g["crank_r"] * H * math.sin(ang))
        _line(c, [cr, near], "77777f", lw * 1.8)
        bar = P(g["bar"])
        _line(c, [(bar[0] - d * .02 * H, bar[1] - .01 * H), (bar[0] + d * .05 * H, bar[1] + .005 * H)], "2a2a30", lw * 2.6)


def ladder(c, x, floor, H, top=1.6, w=.30, d=1):
    """ship ladder seen from the side: two rails and round rungs every LADDER_STEP·Hs, x = the rail line."""
    lw = max(1.5, H * .006)
    for k_, a_ in ((-1, .55), (1, 1.)):
        _line(c, [(x + k_ * .012 * H, floor + .02 * H), (x + k_ * .012 * H, floor - top * H)], I.mix(C("6b7280"), C("ffffff"), .2 * (k_ > 0)), lw * 2.4, a_)
    n = int(top / LADDER_STEP) + 1
    for j in range(n):
        yy = floor - j * LADDER_STEP * H
        I.ell(c, x, yy, .02 * H, .012 * H); _rgb(c, "9aa1ab"); c.fill_preserve(); _rgb(c, "3d434d"); c.set_line_width(lw * .6); c.stroke()


def raft_prop(c, x, floor, H, layer="back", w=1.4):
    """bamboo raft: 'back' = deck (before the rider), 'front' = the near log + lashings + water lap (after)."""
    lw = max(1.5, H * .006)
    x0, x1 = x - w * H / 2, x + w * H / 2
    if layer == "back":
        for j in range(4):
            yy = floor + j * .022 * H
            sh = j * .03 * H
            _line(c, [(x0 + sh, yy), (x1 - sh, yy)], "6e5a2a", lw * 6)
            _line(c, [(x0 + sh, yy - lw), (x1 - sh, yy - lw)], "c9b06a", lw * 4)
    else:
        yy = floor + .09 * H
        _line(c, [(x0 - .02 * H, yy), (x1 + .02 * H, yy)], "5a4620", lw * 9)
        _line(c, [(x0 - .02 * H, yy - lw), (x1 + .02 * H, yy - lw)], "bfa25a", lw * 6)
        for k_ in range(5):
            xx = x0 + (k_ + .5) * (x1 - x0) / 5
            _line(c, [(xx - .015 * H, yy - .03 * H), (xx + .015 * H, yy + .03 * H)], "8a6a3a", lw * 1.5)
        c.new_path(); c.move_to(x0 - .1 * H, yy + .03 * H)
        for k_ in range(13):
            xx = x0 - .1 * H + k_ * (w + .2) * H / 12
            c.line_to(xx, yy + .03 * H + math.sin(k_ * 1.7) * .008 * H)
        c.line_to(x1 + .1 * H, yy + .08 * H); c.line_to(x0 - .1 * H, yy + .08 * H); c.close_path()
        _rgb(c, "4fb7d6", .85); c.fill()
        _line(c, [(x0 - .08 * H, yy + .035 * H), (x1 + .08 * H, yy + .035 * H)], "e9fbff", lw * 1.2, .8)


def _hand(c, who, r, lab):
    k = 1. if who in ("BEN", "OMAR", "ROSIE") else K.hand_size(who)
    I._mitten(c, K.ch_for(who), *r["hands"][lab], r["h"] * k, 0)


def _hands(c, q, labs="lr"):
    for lab in labs:
        _hand(c, q["who"], q["r"], lab)


def _lw(H, k=.006):
    return max(1.2, H * k)


def _forearm_dir(r, lab):
    """unit vector elbow -> wrist of arm `lab` (rig arms are listed l, r in draw order; match by wrist)."""
    w = r["hands"][lab]
    for sh, el, wr, _f in r.get("arms", ()):
        if math.dist(wr, w) < 1e-3:
            dx, dy = wr[0] - el[0], wr[1] - el[1]
            n = math.hypot(dx, dy) or 1
            return dx / n, dy / n
    return 1., 0.


def finger(c, who, r, lab):
    ux, uy = _forearm_dir(r, lab)
    hx, hy = r["hands"][lab]
    H = r["h"]
    ch = K.ch_for(who)
    tip = (hx + ux * .05 * H, hy + uy * .05 * H)
    I.tube(c, (hx, hy), tip, .019 * H, ch.head, max(.6, H * .0025))


def box_prop(c, r, who, d):
    a, bk = lead(d)
    (ax, ay), (bx, by) = r["hands"][a], r["hands"][bk]
    H = r["h"]
    cx, cy = (ax + bx) / 2, (ay + by) / 2
    w = abs(ax - bx) - .015 * H
    h = .20 * H
    _wood(c, cx - w / 2, cy - h * .55, w, h, "c08a52", max(1.5, H * .006), 3)
    _line(c, [(cx - w * .45, cy - h * .45), (cx + w * .45, cy + h * .35)], "7a5028", max(1.2, H * .005), .8)
    _hand(c, who, r, a); _hand(c, who, r, bk)


def glasses_prop(c, r, who, d, t, sun=True):
    """Omar's glasses held out over a tinder pile: a sun beam focused to a bright dot + smoke."""
    a, bk = lead(d)
    (ax, ay), (bx, by) = r["hands"][a], r["hands"][bk]
    H = r["h"]
    cx, cy = (ax + bx) / 2, (ay + by) / 2 + .01 * H
    floor = r["floor"]
    tx = cx + d * .05 * H
    # tinder pile on the sand
    c.new_path(); c.move_to(tx - .09 * H, floor); c.curve_to(tx - .05 * H, floor - .07 * H, tx + .05 * H, floor - .07 * H,
                                                         tx + .09 * H, floor); c.close_path()
    _rgb(c, "c9a86a"); c.fill_preserve(); _rgb(c, "7a5f30"); c.set_line_width(max(1., H * .004)); c.stroke()
    for j in range(7):
        a_ = -2.6 + j * .35
        _line(c, [(tx, floor - .03 * H), (tx + math.cos(a_) * .08 * H, floor - .03 * H + math.sin(a_) * .05 * H)], "8f6d38",
              max(1., H * .003))
    if sun:
        g = cairo.LinearGradient(cx, cy, tx, floor - .05 * H)
        g.add_color_stop_rgba(0, 1, .97, .7, .0); g.add_color_stop_rgba(1, 1, .95, .55, .55)
        c.new_path(); c.move_to(cx - .045 * H, cy); c.line_to(cx + .045 * H, cy); c.line_to(tx, floor - .05 * H); c.close_path()
        c.set_source(g); c.fill()
        I.ell(c, tx, floor - .05 * H, .014 * H, .01 * H); c.set_source_rgba(1, 1, .85, .95); c.fill()
        for j in range(3):
            u = (t * .6 + j / 3) % 1
            I.ell(c, tx + math.sin(u * 7 + j) * .02 * H, floor - .07 * H - u * .3 * H, (.015 + .03 * u) * H,
                  (.012 + .02 * u) * H)
            c.set_source_rgba(.85, .85, .85, .55 * (1 - u)); c.fill()
    # the glasses (frame + 2 lenses), held by both hands at the temples
    lw = max(1.2, H * .005)
    _line(c, [(cx - .052 * H, cy), (cx + .052 * H, cy)], "2b2b30", lw * 1.2)
    for k_ in (-1, 1):
        lx = cx + k_ * .027 * H
        I.rrect(c, lx - .025 * H, cy - .019 * H, .05 * H, .038 * H, .012 * H)
        c.set_source_rgba(.85, .95, 1., .55); c.fill_preserve(); _rgb(c, "2b2b30"); c.set_line_width(lw); c.stroke()
    _hand(c, who, r, a); _hand(c, who, r, bk)


def notebook_prop(c, r, who, d, mode="read", page="60 DAYS"):
    a, bk = lead(d)
    H = r["h"]
    lw = max(1.2, H * .005)
    if mode == "show":
        hx, hy = r["hands"][a]
        w, h = .17 * H, .22 * H
        x0, y0 = hx - w / 2, hy - h * .75
        _box(c, x0, y0, w, h, "fbf8ef", "5a4a3a", lw, .01 * H)
        for j in range(6):
            _line(c, [(x0 + .015 * H, y0 + .05 * H + j * .028 * H), (x0 + w - .015 * H, y0 + .05 * H + j * .028 * H)], "a9c4e0", lw * .5)
        c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(.030 * H)
        e = c.text_extents(page)
        c.move_to(x0 + w / 2 - e.x_advance / 2, y0 + h * .48); _rgb(c, "c0392b"); c.show_text(page)
        _hand(c, who, r, a)
        return
    (ax, ay), (bx, by) = r["hands"][a], r["hands"][bk]
    cx, cy = (ax + bx) / 2, (ay + by) / 2
    w = abs(ax - bx) + .03 * H
    h = .11 * H
    c.save(); c.translate(cx, cy); c.rotate(d * -.08)
    _box(c, -w / 2, -h * .7, w, h, "2f6e8f", "16384a", lw, .008 * H)
    for k_ in (-1, 1):
        I.rrect(c, (-.48 * w if k_ < 0 else .02 * w), -h * .64, .46 * w, h * .86, .004 * H)
        _rgb(c, "fbf8ef"); c.fill()
        for j in range(4):
            xx0 = -.44 * w if k_ < 0 else .06 * w
            _line(c, [(xx0, -h * .45 + j * h * .17), (xx0 + .36 * w, -h * .45 + j * h * .17)], "7a8aa0", lw * .45)
    _line(c, [(0, -h * .66), (0, h * .2)], "16384a", lw * .8)
    c.restore()
    _hand(c, who, r, a); _hand(c, who, r, bk)


def cone_prop(c, r, who, d):
    """orange traffic cone used as a loudspeaker: narrow end at the mouth, wide end forward."""
    a, bk = lead(d)
    H = r["h"]
    hx, hy, R = r["head"]
    mouth = (hx + d * R * .55, hy + R * .45)
    tip = (mouth[0] + d * .015 * H, mouth[1])
    end = (tip[0] + d * .25 * H, tip[1] - .02 * H)
    ux, uy = end[0] - tip[0], end[1] - tip[1]
    n = math.hypot(ux, uy); ux, uy = ux / n, uy / n
    nx, ny = -uy, ux
    r0, r1 = .022 * H, .075 * H
    c.new_path()
    c.move_to(tip[0] + nx * r0, tip[1] + ny * r0); c.line_to(end[0] + nx * r1, end[1] + ny * r1)
    c.line_to(end[0] - nx * r1, end[1] - ny * r1); c.line_to(tip[0] - nx * r0, tip[1] - ny * r0); c.close_path()
    _rgb(c, "f07a22"); c.fill_preserve(); _rgb(c, "8a3a0a"); c.set_line_width(max(1.2, H * .005)); c.stroke()
    for u in (.35, .62):
        rr = r0 + (r1 - r0) * u
        px, py = tip[0] + ux * n * u, tip[1] + uy * n * u
        _line(c, [(px + nx * rr * .95, py + ny * rr * .95), (px - nx * rr * .95, py - ny * rr * .95)], "ffffff", .028 * H)
    c.save(); c.translate(*end); c.rotate(math.atan2(uy, ux)); c.scale(.25, 1)
    c.new_path(); c.arc(0, 0, r1, 0, TAU); _rgb(c, "d9621a"); c.fill_preserve(); _rgb(c, "8a3a0a"); c.stroke(); c.restore()
    _hand(c, who, r, a); _hand(c, who, r, bk)


def hammer_prop(c, r, who, d, p):
    a, k = p["_hammer"]
    H = r["h"]
    hx, hy = r["hands"][a]
    th = lerp(0., -1.45, k)                                  # shaft angle: 0 = forward (struck), -1.45 = up
    ux, uy = d * math.cos(th), math.sin(th)
    hl = .16 * H
    tip = (hx + ux * hl, hy + uy * hl)
    _line(c, [(hx - ux * .02 * H, hy - uy * .02 * H), tip], "4a2e18", .03 * H)
    _line(c, [(hx - ux * .02 * H, hy - uy * .02 * H), tip], "a8743e", .018 * H)
    nx, ny = -uy, ux
    c.save(); c.translate(*tip); c.rotate(math.atan2(ny, nx))
    _box(c, -.045 * H, -.02 * H, .09 * H, .04 * H, "6a6f78", "2a2d33", max(1., H * .004), .006 * H)
    c.restore()
    _hand(c, who, r, a)
    if p.get("_hit"):
        bx, by = tip[0], tip[1] + .03 * H
        for j in range(5):
            a_ = -math.pi / 2 + (j - 2) * .45
            _line(c, [(bx + math.cos(a_) * .04 * H, by - .03 * H + math.sin(a_) * .04 * H),
                      (bx + math.cos(a_) * .08 * H, by - .03 * H + math.sin(a_) * .08 * H)], "ffd34a", max(1.5, H * .006))


def oar_prop(c, r, who, d, layer="front"):
    """long steering oar: shaft through both hands, blade down-back into the water behind."""
    a, bk = lead(d)
    H = r["h"]
    (ax, ay), (bx, by) = r["hands"][a], r["hands"][bk]
    ux, uy = bx - ax, by - ay
    n = math.hypot(ux, uy) or 1
    ux, uy = ux / n, uy / n
    # shaft runs from in front of the leading hand, back-down past the trailing hand
    top = (ax - ux * .06 * H, ay - uy * .06 * H)
    dirx, diry = (ux, uy) if n > .05 * H and uy > .25 else (-d * .80, .60)      # through BOTH hands
    blade = (bx + dirx * .55 * H, by + diry * .55 * H)
    _line(c, [top, blade], "5a3a1e", .03 * H)
    _line(c, [top, blade], "b5834c", .018 * H)
    c.save(); c.translate(*blade); c.rotate(math.atan2(diry, dirx))
    _box(c, -.02 * H, -.045 * H, .2 * H, .09 * H, "b5834c", "5a3a1e", max(1., H * .004), .03 * H)
    c.restore()
    _hand(c, who, r, a); _hand(c, who, r, bk)


def paper_boat_prop(c, r, who, d, u):
    a, bk = lead(d)
    H = r["h"]
    (ax, ay), (bx, by) = r["hands"][a], r["hands"][bk]
    cx, cy = (ax + bx) / 2, (ay + by) / 2 - .01 * H
    w = .10 * H * (1 - .25 * math.sin(math.pi * u))
    c.new_path()
    c.move_to(cx - w, cy - .005 * H); c.line_to(cx + w, cy - .005 * H); c.line_to(cx + w * .65, cy + .035 * H)
    c.line_to(cx - w * .65, cy + .035 * H); c.close_path()
    _rgb(c, "fdfbf4"); c.fill_preserve(); _rgb(c, "8a8f99"); c.set_line_width(max(1., H * .004)); c.stroke()
    c.new_path(); c.move_to(cx - w * .5, cy - .005 * H); c.line_to(cx, cy - .07 * H); c.line_to(cx + w * .5, cy - .005 * H)
    c.close_path(); _rgb(c, "f1ede2"); c.fill_preserve(); _rgb(c, "8a8f99"); c.stroke()
    _line(c, [(cx - w * .9, cy + .002 * H), (cx + w * .9, cy + .002 * H)], "a9c4e0", max(.8, H * .002))
    _hand(c, who, r, a); _hand(c, who, r, bk)


def crown_prop(c, r, tilt=0.):
    """the ferry's steering wheel worn as a crown: a wooden ring seen from slightly above, resting on the hair,
    8 spoke handles. Never below the brow line."""
    hx, hy, R = r["head"]
    cx, cy = hx + R * .03, hy - R * .84
    rx, ry = R * .92, R * .27
    lw = max(1.5, R * .045)
    c.save(); c.translate(cx, cy); c.rotate(tilt)
    for k_ in range(8):
        a_ = k_ * math.pi / 4 + .2
        if math.sin(a_) < 0:
            ex, ey = math.cos(a_) * rx * 1.32, math.sin(a_) * ry * 1.32
            _line(c, [(math.cos(a_) * rx, math.sin(a_) * ry), (ex, ey)], "6e4422", lw * 2.6)
            _line(c, [(math.cos(a_) * rx, math.sin(a_) * ry), (ex, ey)], "c08a4a", lw * 1.6)
            I.ell(c, ex, ey, lw * 1.6, lw * 1.6); _rgb(c, "e0a850"); c.fill_preserve(); _rgb(c, "6e4422"); c.set_line_width(lw * .6); c.stroke()
    I.ell(c, 0, 0, rx, ry); _rgb(c, "6e4422"); c.set_line_width(lw * 4.2); c.stroke()
    I.ell(c, 0, 0, rx, ry); _rgb(c, "c08a4a"); c.set_line_width(lw * 2.8); c.stroke()
    I.ell(c, -rx * .1, -ry * .25, rx * .8, ry * .75); _rgb(c, "f0c27a", .7); c.set_line_width(lw * .8); c.stroke()
    for k_ in range(8):
        a_ = k_ * math.pi / 4 + .2
        if math.sin(a_) >= 0:
            ex, ey = math.cos(a_) * rx * 1.32, math.sin(a_) * ry * 1.32
            _line(c, [(math.cos(a_) * rx, math.sin(a_) * ry), (ex, ey)], "6e4422", lw * 2.6)
            _line(c, [(math.cos(a_) * rx, math.sin(a_) * ry), (ex, ey)], "c08a4a", lw * 1.6)
            I.ell(c, ex, ey, lw * 1.6, lw * 1.6); _rgb(c, "e0a850"); c.fill_preserve(); _rgb(c, "6e4422"); c.set_line_width(lw * .6); c.stroke()
    c.restore()


def pr_zip_pre(c, q):
    x, floor, H = q["x"], q["floor"], q["H"]
    hb = q["bar_y"] = sum(v[1] for v in q["r0"]["hands"].values()) / 2          # the bar is where this build can hold it
    ty = hb - .32 * H
    _line(c, [(x - 1.2 * H, ty - .12 * H * q["d"]), (x + 1.2 * H, ty + .12 * H * q["d"])], "4a4a4a", max(1.5, H * .006))
    I.ell(c, x, ty, .03 * H, .03 * H); _rgb(c, "8a8a96"); c.fill()
    _box(c, x - .02 * H, ty, .04 * H, .06 * H, "f2b733", INK, max(1., H * .004), .005 * H)
    _line(c, [(x, ty + .06 * H), (x, hb)], "4a4a4a", max(1.5, H * .006))


def pr_zip_post(c, q):
    x, H, hb = q["x"], q["H"], q["bar_y"]
    _line(c, [(x - .27 * H, hb), (x + .27 * H, hb)], "3a1a0a", .045 * H)
    _line(c, [(x - .27 * H, hb), (x + .27 * H, hb)], "c0451a", .03 * H)
    _hands(c, q)


# ------------------------------------------------------------------ props of the rankzero moves


def pr_cloth(c, q):
    (ax, ay), (bx, by) = (q["r"]["hands"][s] for s in lead(q["d"]))
    H, k = q["H"], q["p"]["_fold"]
    x0, x1 = sorted((ax, bx))
    y0 = (ay + by) / 2 - .012 * H
    h = H * lerp(.30, .15, k)
    c.new_path(); c.move_to(x0, y0); c.curve_to(lerp(x0, x1, .3), y0 + .03 * H, lerp(x0, x1, .7), y0 + .03 * H, x1, y0)
    c.line_to(x1 + .015 * H, y0 + h)
    for j in range(5):
        u = (j + 1) / 5
        c.line_to(lerp(x1 + .015 * H, x0 - .015 * H, u), y0 + h + (.010 * H if j % 2 else -.004 * H))
    c.close_path(); _rgb(c, "c93a52"); c.fill_preserve(); _rgb(c, "5a1424"); c.set_line_width(_lw(H)); c.stroke()
    for u in (.3, .6):
        _line(c, [(lerp(x0, x1, u), y0 + .04 * H), (lerp(x0, x1, u) - .004 * H, y0 + h * .92)], "8f2338", _lw(H, .005))
    if k > .5:
        _line(c, [(x0 + .01 * H, y0 + h * .52), (x1 - .01 * H, y0 + h * .52)], "f07a8c", _lw(H, .006))
    _hands(c, q)


def pr_pile(c, q):
    (ax, ay), (bx, by) = (q["r"]["hands"][s] for s in lead(q["d"]))
    H = q["H"]
    cx, y = (ax + bx) / 2, max(ay, by) + .012 * H
    w = abs(ax - bx) + .075 * H
    for j, col in enumerate(("c93a52", "e2a72e", "7a4a8a", "d8d2c4", "3f9a6a")):
        o = (.012, -.010, .016, -.006, .006)[j] * H
        h = .040 * H
        I.rrect(c, cx - w / 2 + o, y - (j + 1) * h, w, h * 1.06, h * .45); _rgb(c, col); c.fill_preserve()
        _rgb(c, I.dark(C(col), .55)); c.set_line_width(_lw(H, .005)); c.stroke()
        _line(c, [(cx - w * .34 + o, y - (j + .45) * h), (cx + w * .36 + o, y - (j + .45) * h)], I.dark(C(col), .25), _lw(H, .004))
    _hands(c, q)


def pr_rack(c, q):
    """a rolling cape rack IN FRONT of the hider, a gap at the face."""
    H, x, f, d = q["H"], q["x"], q["floor"], q["d"]
    top = f - 1.10 * H
    for sx in (-.62, .62):
        _line(c, [(x + sx * H, f - .02 * H), (x + sx * H, top)], "3a3a44", _lw(H, .030)); _line(c, [(x + sx * H, f - .02 * H), (x + sx * H, top)], "9aa1ab", _lw(H, .020))
    _line(c, [(x - .66 * H, top), (x + .66 * H, top)], "3a3a44", _lw(H, .034)); _line(c, [(x - .66 * H, top), (x + .66 * H, top)], "b6bcc6", _lw(H, .022))
    cols = ("c93a52", "e2a72e", "7a4a8a", "3f9a6a", "d8d2c4", "a8584a", "c93a52")
    for j, u in enumerate((-.52, -.37, -.24, .27, .40, .54)):
        cx, col, w = x + u * H, C(cols[j]), .085 * H
        sw = .006 * H * math.sin(q["t"] * 1.4 + j)
        c.new_path(); c.move_to(cx - w * .5, top + .06 * H); c.line_to(cx + w * .5, top + .06 * H)
        c.curve_to(cx + w * .9, top + .4 * H, cx + w * .9 + sw, top + .7 * H, cx + w + sw, top + .93 * H)
        c.line_to(cx - w + sw, top + .93 * H); c.curve_to(cx - w * .9 + sw, top + .7 * H, cx - w * .9, top + .4 * H, cx - w * .5, top + .06 * H)
        c.close_path(); _rgb(c, col); c.fill_preserve(); _rgb(c, I.dark(col, .55)); c.set_line_width(_lw(H)); c.stroke()
        for v in (-.3, .25):
            _line(c, [(cx + v * w, top + .16 * H), (cx + v * w * 1.5 + sw, top + .88 * H)], I.dark(col, .22), _lw(H, .005))
        _line(c, [(cx, top), (cx, top + .035 * H), (cx - w * .5, top + .06 * H), (cx + w * .5, top + .06 * H), (cx, top + .035 * H)], "55555f", _lw(H, .006))


def pr_shoebox(c, q):
    (ax, ay), (bx, by) = (q["r"]["hands"][s] for s in lead(q["d"]))
    _x_shoebox(c, (ax + bx) / 2, (ay + by) / 2 + .035 * q["H"], abs(ax - bx) / .38 * 1.0)
    _hands(c, q)


def pr_tiny(c, q):
    hx, hy = q["r"]["hands"][q["p"]["_tiny"]]
    _hands(c, q)
    H = q["H"]
    c.save(); c.translate(hx, hy - .045 * H); c.rotate(-.10 * q["d"])
    K.tiny_cast(c, -.075 * H, 0, .15 * H, .032 * H); c.restore()


def pr_phone(c, q):
    lab, d, H = q["p"]["_phone"], q["d"], q["H"]
    hx, hy = q["r"]["hands"][lab]
    u = q["p"]["_low"]
    c.save(); c.translate(hx + d * .004 * H, hy - .050 * H * (1 - u)); c.rotate(d * lerp(.06, .5, u)); c.scale(.74, 1)
    _x_phone(c, 0, 0, q["m"] * 1.75)
    if u < .3 and (q["t"] * 1.2) % 1 < .6:
        I.ell(c, .040 * q["m"], -.105 * q["m"], .014 * q["m"], .014 * q["m"]); _rgb(c, "ff3b30"); c.fill()
    c.restore()
    _hand(c, q["who"], q["r"], lab)


def _mirror(c, x, d):
    c.translate(x, 0); c.scale(d, 1); c.translate(-x, 0)


def pr_tape(c, q):
    a, bk = lead(q["d"])
    bx, by = q["r"]["hands"][bk]
    f, d, H = q["floor"], q["d"], q["H"]
    x0 = q["x"] + d * .215 * H
    c.save(); _mirror(c, x0, d); _x_tape(c, x0, f - .004 * H, q["m"], q.get("length", 3.)); c.restore()
    _line(c, [(x0 - d * .02 * H, f - .06 * H), (bx, by)], "ff8025", _lw(H, .030))
    _hands(c, q)


def pr_tape2(c, q):
    a, bk = lead(q["d"])
    (ax, ay), (bx, by) = q["r"]["hands"][a], q["r"]["hands"][bk]
    H, d = q["H"], q["d"]
    _line(c, [(bx, by - .012 * H), ((ax + bx) / 2, (ay + by) / 2 + .004 * H), (ax, ay)], "7a5a10", _lw(H, .026))
    _line(c, [(bx, by - .012 * H), ((ax + bx) / 2, (ay + by) / 2 + .004 * H), (ax, ay)], "ffcb45", _lw(H, .019))
    I.rrect(c, bx - .038 * H, by - .040 * H, .076 * H, .068 * H, .016 * H); _rgb(c, "ff8025"); c.fill_preserve(); _rgb(c, "6a2a08"); c.set_line_width(_lw(H, .005)); c.stroke()
    _hands(c, q, a)
    _hand(c, q["who"], q["r"], bk)


def _table(c, x, f, H, d, x0=.13, w=.62, col="c9a27a"):
    """a table at the sitter's own height, its near end in front of him."""
    xa, xb = sorted((x + d * x0 * H, x + d * (x0 + w) * H))
    y = f - TABLE_Y * H
    for lx in (xa + .06 * H, xb - .06 * H):
        _line(c, [(lx, y), (lx, f)], "4a3a36", _lw(H, .030)); _line(c, [(lx, y), (lx, f)], "8b8f9a", _lw(H, .020))
    I.rrect(c, xa, y, xb - xa, .034 * H, .012 * H); _rgb(c, col); c.fill_preserve(); _rgb(c, I.dark(C(col), .55)); c.set_line_width(_lw(H)); c.stroke()
    _line(c, [(xa + .02 * H, y + .008 * H), (xb - .02 * H, y + .008 * H)], I.mix(C(col), C("ffffff"), .45), _lw(H, .005))


def bench(c, x, floor, H, w=.40, h=.2):
    I.rrect(c, x - w * H / 2, floor - h * H, w * H, .036 * H, .012 * H); _rgb(c, "9a7452"); c.fill_preserve(); _rgb(c, "4a3424"); c.set_line_width(_lw(H)); c.stroke()
    for sx in (-.36, .36):
        _line(c, [(x + sx * w * H, floor - (h - .036) * H), (x + sx * w * H, floor)], "4a4a54", _lw(H, .026))


def pr_table(c, q):
    H, d, r = q["H"], q["d"], q["r"]
    _table(c, q["x"], q["floor"], H, d, front(q["who"], .13))
    y = q["floor"] - TABLE_Y * H
    tx = q["x"] + d * front(q["who"], .46) * H
    I.rrect(c, tx - .11 * H, y - .016 * H, .22 * H, .016 * H, .006 * H); _rgb(c, "e8573f"); c.fill_preserve(); _rgb(c, "6a1a10"); c.set_line_width(_lw(H, .005)); c.stroke()
    I.rrect(c, tx + d * .05 * H - .022 * H, y - .085 * H, .044 * H, .070 * H, .008 * H); _rgb(c, "f7f1e2"); c.fill_preserve(); _rgb(c, "7a6a58"); c.stroke()
    I.ell(c, tx - d * .04 * H, y - .036 * H, .024 * H, .022 * H); _rgb(c, "5fae4c"); c.fill_preserve(); _rgb(c, "2a5a22"); c.stroke()
    lab = q["p"].get("_eat")
    if lab:
        hx, hy = r["hands"][lab]
        hx -= d * .026 * H; hy -= .026 * H
        _poly(c, [(hx - .038 * H, hy + .012 * H), (hx + .038 * H, hy + .012 * H), (hx, hy - .050 * H)], "f0cf94", "7a5424", _lw(H, .005))
        _line(c, [(hx - .028 * H, hy - .004 * H), (hx + .028 * H, hy - .004 * H)], "5fae4c", _lw(H, .009))
    _hands(c, q)


def _on_back(c, q, stage):
    """the kit as a backpack: behind the body, its strap side against the back."""
    H, d, m = q["H"], q["d"], q["m"]
    b = K.CAST[q["who"]]["body"]
    bx = q["x"] - d * (.150 + .05 * b["belly"]) * H
    by = q["floor"] + q["p"].get("root_y", 0.) * H - .345 * H
    if stage and d > 0:                                       # the ladder always on the outside: a mirrored kit gives the
        c.save(); c.translate(bx, by); c.scale(-1, 1)         # ladder on the left, the plain one on top keeps the text readable
        _x_kit(c, 0, 0, m * .92, stage); c.restore()
        stage = 0
    c.save(); _x_kit(c, bx, by, m * .92, stage); c.restore()


def pr_wear_pre(c, q):
    _on_back(c, q, q.get("stage", 0))


def pr_wear_post(c, q):
    H, r = q["H"], q["r"]
    for lab in "lr":                                          # shoulder straps over the hoodie, through the hands
        sh = next(a for a in r["arms"] if math.dist(a[2], r["hands"][lab]) < 1e-3)[0]
        hx, hy = r["hands"][lab]
        if lab == lead(q["d"])[1]:
            x0, y0 = sh[0] + q["d"] * .010 * H, sh[1] - .050 * H
            for col, w in (("6a1018", .034), ("ec4646", .023)):
                c.new_path(); c.move_to(x0, y0); c.curve_to(x0 + q["d"] * .05 * H, y0, hx + q["d"] * .012 * H, lerp(y0, hy, .4), hx, hy)
                _rgb(c, col); c.set_line_width(_lw(H, w)); c.stroke()
            _hand(c, q["who"], r, lab)


def pr_pull_pre(c, q):
    H, d, m = q["H"], q["d"], q["m"]
    kx = q["x"] - d * .56 * H
    q["kit_x"] = kx
    _x_kit(c, kx, q["floor"], m, 2, d * q["p"].get("travel", 0.) * d * hm(q["who"]) * 100)


def pr_pull_post(c, q):
    H, d, r, m = q["H"], q["d"], q["r"], q["m"]
    bk = lead(d)[1]
    hx, hy = r["hands"][bk]
    kx = q["kit_x"] + d * .15 * m
    top = q["floor"] - .56 * m
    for col, w in (("2a2a33", .024), ("b6bcc6", .014)):
        _line(c, [(kx, top + .05 * m), (kx + d * .02 * H, top - .02 * H), (hx - d * .012 * H, hy)], col, _lw(H, w))
    _line(c, [(hx - d * .004 * H, hy - .035 * H), (hx - d * .012 * H, hy + .035 * H)], "2a2a33", _lw(H, .024))
    _hand(c, q["who"], r, bk)


def big_kit_x(x, d, H, m):
    """centre of the fridge-size kit so that its face meets the palms (the ladder side is .19 m wider)."""
    return x + d * (KIT_FACE + .022) * H + d * (.30 if d > 0 else .475) * m


def pr_push_pre(c, q):
    face = max(q["d"] * (v[0] - q["x"]) for v in q["r0"]["hands"].values()) / q["H"]      # its side is at the palms
    _x_kit(c, big_kit_x(q["x"] + q["d"] * (face - KIT_FACE) * q["H"], q["d"], q["H"], q["m"]), q["floor"], q["m"], 3, q["p"].get("travel", 0.) * hm(q["who"]) * 100)


def pr_cord_pre(c, q):
    _x_kit(c, big_kit_x(q["x"] + q["d"] * .10 * q["H"], q["d"], q["H"], q["m"]), q["floor"], q["m"], 3)


def pr_cord_post(c, q):
    H, d, r = q["H"], q["d"], q["r"]
    a, bk = lead(d)
    ax, ay = r["hands"][a]; bx, by = r["hands"][bk]
    fx, fy = q["x"] + d * (KIT_FACE + .13) * H, q["floor"] - .56 * H
    u = q["p"]["_cord"]
    I.ell(c, fx, fy, .024 * H, .024 * H); _rgb(c, "ffcb45"); c.fill_preserve(); _rgb(c, "6a4a10"); c.set_line_width(_lw(H, .005)); c.stroke()
    sag = .035 * H * (1 - u)
    pts = [(lerp(fx, ax, i / 8), lerp(fy, ay, i / 8) + sag * math.sin(math.pi * i / 8)) for i in range(9)] + [(bx, by), (bx - d * .03 * H, by + .05 * H)]
    _line(c, pts, "4a3410", _lw(H, .020)); _line(c, pts, "ffd76a", _lw(H, .011))
    _hands(c, q)


def pr_scanner(c, q):
    """hair-dryer scanner: grip in the leading hand, other hand under the barrel, dial (rz_fx.scanner) on the side."""
    H, d, r, s = q["H"], q["d"], q["r"], q["p"]["_scan"]
    a, bk = lead(d)
    hx, hy = r["hands"][a]
    lw = _lw(H, .005)
    c.save(); c.translate(hx, hy); c.scale(d, 1); c.rotate(lerp(.22, 0., s["up"]))
    _poly(c, [(-.022 * H, -.045 * H), (.022 * H, -.045 * H), (.014 * H, .052 * H), (-.030 * H, .052 * H)], "3b3b46", "17171d", lw)
    I.rrect(c, -.125 * H, -.125 * H, .185 * H, .098 * H, .045 * H); _rgb(c, "f0c84a"); c.fill_preserve(); _rgb(c, "5a4210"); c.set_line_width(lw); c.stroke()
    _poly(c, [(.055 * H, -.112 * H), (.135 * H, -.130 * H), (.135 * H, -.022 * H), (.055 * H, -.040 * H)], "e0574a", "5a1410", lw)
    I.ell(c, .135 * H, -.076 * H, .014 * H, .054 * H); _rgb(c, "3b1a1a"); c.fill_preserve(); _rgb(c, "5a1410"); c.stroke()
    for j in range(3):
        _line(c, [(-.108 * H + j * .012 * H, -.100 * H), (-.108 * H + j * .012 * H, -.055 * H)], "8a6a1c", lw)
    c.restore()
    ang = lerp(.22, 0., s["up"])
    dx, dy = -.035 * H, -.080 * H
    px, py = hx + d * (dx * math.cos(ang) - dy * math.sin(ang)), hy + dx * math.sin(ang) + dy * math.cos(ang)
    _x_scanner(c, px, py, q["t"], H * .46, s["needle"], 0, d)
    if s["beep"]:
        for j in range(3):
            u = (q["t"] * 2.4 + j / 3) % 1
            c.new_path(); c.arc(hx + d * .14 * H, hy - .078 * H, (.04 + .10 * u) * H, *((-.6, .6) if d > 0 else (math.pi - .6, math.pi + .6)))
            _rgb(c, "ffcb45", s["beep"] * (1 - u)); c.set_line_width(_lw(H, .010)); c.stroke()
    q["r"]["muzzle"] = (hx + d * .14 * H, hy - .078 * H)
    _hand(c, q["who"], r, a); _hand(c, q["who"], r, bk)


def pr_fire(c, q):
    p, r, H, d, t = q["p"], q["r"], q["H"], q["d"], q["t"]
    bk = lead(d)[1]
    hx, hy = r["hands"][bk]
    r["orb"] = (hx, hy)
    if p.get("_orb", 0) > .02:
        k = p["_orb"]
        R = .075 * H * k
        for rr, col, a in ((2.6, "ff7332", .22), (1.7, "ff8a2a", .35)):
            I.ell(c, hx - d * .01 * H, hy - .055 * H, R * rr, R * rr); _rgb(c, col, a); c.fill()
        K.flame_shape(c, hx - d * .01 * H, hy + .010 * H, .24 * H * k, t)
        I.ell(c, hx - d * .01 * H, hy - .050 * H, R * .75, R * .75); _rgb(c, "fff3b8"); c.fill()
        _hand(c, q["who"], r, bk)
    elif q["name"] == "fireball" and 1.02 < t < 2.4:          # a sad puff of smoke
        u = (t - 1.02) / 1.38
        ox, oy = q["x"] + d * (.36 + .22 * ease(u)) * H, q["floor"] - (.66 + .22 * u) * H
        for j in range(5):
            I.ell(c, ox + math.cos(j * 1.3) * .05 * H * (.6 + u), oy + math.sin(j * 1.3) * .035 * H, (.03 + .04 * u) * H, (.026 + .035 * u) * H)
            _rgb(c, "8d8a90", .75 * (1 - u)); c.fill()


def pr_sneeze(c, q):
    g = q["p"].get("_gust", 0.)
    if g < .03:
        return
    H, d, r = q["H"], q["d"], q["r"]
    hx, hy, R = r["head"]
    x0, y0 = hx + d * R * 1.15, hy + R * .45
    for j in range(3 if q["p"].get("_tiny_sneeze") else 6):
        a = (j - 2.5) * .16 if not q["p"].get("_tiny_sneeze") else (j - 1) * .2
        ln = (.10 if q["p"].get("_tiny_sneeze") else .34) * H * (.7 + .3 * math.sin(j * 9))
        _line(c, [(x0 + d * .03 * H * math.cos(a), y0 + .03 * H * math.sin(a)), (x0 + d * ln * math.cos(a), y0 + ln * math.sin(a))], "ffffff", _lw(H, .013), .9 * min(1, g * 2))
        _line(c, [(x0 + d * .05 * H * math.cos(a), y0 + .05 * H * math.sin(a)), (x0 + d * ln * .8 * math.cos(a), y0 + ln * .8 * math.sin(a))], "a9c9b9", _lw(H, .005), .9)


def pr_dust(c, q):
    u = q["p"].get("_impact")
    if u is None or u > .7:
        return
    H = q["H"]
    for s in (-1, 1):
        for j in range(3):
            I.ell(c, q["x"] + s * (.12 + .10 * j + .30 * ease(u / .7)) * H, q["floor"] - (.015 + .03 * j * u) * H, (.045 - .008 * j) * H * (1 + u), (.028 - .004 * j) * H * (1 + u))
            _rgb(c, "d9cdb8", .8 * (1 - u / .7)); c.fill()


def pr_book(c, q):
    lab, H, d = q["p"]["_book"], q["H"], q["d"]
    hx, hy = q["r"]["hands"][lab]
    for s in (-1, 1):
        _poly(c, [(hx, hy - .015 * H), (hx + s * .075 * H, hy - .045 * H), (hx + s * .075 * H, hy + .025 * H), (hx, hy + .045 * H)], "fbf6e6", "6a3a24", _lw(H, .006))
    _hand(c, q["who"], q["r"], lab)


def pr_berry(c, q):
    hx, hy = q["r"]["hands"][q["p"]["_berry"]]
    _x_berries(c, hx + q["d"] * .10 * q["H"], hy + .02 * q["H"], q["t"], q["m"] * .55)


def pr_finger(c, q):
    if q["p"].get("_point"):
        finger(c, q["who"], q["r"], q["p"]["_point"])


# ------------------------------------------------------------------ everyday and dramatic moves (new in the library)
def _feet(d, spread=1., yaw=.42):
    return {k: (v[0] * spread, v[1]) for k, v in I._rest_ankles(yaw * d).items()}


def _elb(who, out=.05, y=-.53):
    w = K.CAST[who]["body"]["shoulder_w"] * .5
    return w + out, y


def shout(t=0., d=1, who="BEN"):
    """furious shouting: torso thrown forward, one fist jabs out, mouth wide."""
    u = .5 + .5 * math.sin(TAU * 3.2 * t)
    a, bk = lead(d)
    return _base(d, .5, emo="angry", mouth=.85 + .15 * u, lean=d * (.15 + .03 * u), shrug=.008, head_x=d * .012,
                 reach={a: (d * front(who, .29 + .02 * u), -.62 - .02 * u), bk: (-d * .12, -.37)}, look=(.9 * d, -.15))


def plead(t=0., d=1, who="BEN"):
    """please listen: both open hands toward the other person at chest height, sad brows."""
    b = .5 + .5 * math.sin(TAU * 1.1 * t)
    a, bk = lead(d)
    return _base(d, .55, emo="sad", mouth=.25 + .3 * abs(math.sin(TAU * 3 * t)), lean=d * .06, look=(.8 * d, -.2),
                 reach={a: (d * front(who, .28), -.53 + .02 * b), bk: (d * front(who, .18), -.50 + .02 * b)})


def offer(t=0., d=1, who="BEN"):
    """hold something out at arm's length (contact: leading hand)."""
    a, bk = lead(d)
    s = .005 * math.sin(TAU * .5 * t)
    return _base(d, .6, emo="smile", lean=d * .04, reach={a: (d * front(who, .31), -.56 + s), bk: (-d * .12, -.36)}, look=(.8 * d, .1), _offer=a)


def stop_hand(t=0., d=1, who="BEN"):
    """'stop!' - palm out in front, body leaning back."""
    a, bk = lead(d)
    s = .006 * math.sin(TAU * 1.4 * t)
    return _base(d, .55, emo="angry", mouth=.35, lean=-d * .05, reach={a: (d * front(who, .31), -.66 + s), bk: (-d * .13, -.37)}, look=(.9 * d, 0.))


def arms_crossed(t=0., d=1, who="BLAZE", emo="angry"):
    """stubborn: forearms folded over the chest, chin up."""
    w = K.CAST[who]["body"]["shoulder_w"] * .5
    ex, y0, br = w + .008, legs(who)["sh_y"], .003 * math.sin(TAU * .35 * t)
    n = ex - .158                                            # how far the hand gets past the middle (a wide chest: not at all)
    return _base(d, .15, emo=emo, lean=-d * .03, look=(.6 * d, -.2), face_roll=-d * .04, root_y=br, arms_front=True,
                 reach={"l": (-n, y0 + .105 + br), "r": (n, min(y0 + .128, -.478) + br)}, elbows={"l": (-ex, y0 + .148 + br), "r": (ex, y0 + .150 + br)})


def shrug(t=0., d=1, who="OMAR"):
    """'no idea': shoulders up, open hands out at the sides (1.6 s, repeats)."""
    k = kf(t % 1.6, [(0, 0.), (.3, 1.), (1., 1.), (1.5, 0.), (1.6, 0.)])
    w = .05 * K.CAST[who]["body"]["belly"]
    return _base(d, .15, emo="neutral", mouth=.2 * k, look=(.4 * d, -.2 * k), face_roll=d * .10 * k, root_y=-.004 * k,
                 reach={"l": lerp((-.135, -.36), (-.255 - w, -.54), k), "r": lerp((.135, -.36), (.255 + w, -.54), k)})


def nod(t=0., d=1, who="BEN"):
    """yes: the head dips twice a second, small smile."""
    u = math.sin(TAU * 1.5 * t)
    p = idle(t, d, who, "smile")
    p.update(face_roll=d * (.05 + .06 * u), look=(.6 * d, .15 + .25 * u))
    return p


def shake_head(t=0., d=1, who="BEN"):
    """no: the face turns left and right, the body stays."""
    p = idle(t, d, who, "sad")
    p.update(face_yaw=d * .42 + .42 * math.sin(TAU * 1.1 * t), look=(.5 * d, .1))
    return p


def look_around(t=0., d=1, who="BEN"):
    """searching: the head turns slowly from side to side, the body follows a little."""
    u = math.sin(TAU * .28 * t)
    p = idle(t, d, who, "neutral")
    p.update(face_yaw=.95 * u * d, motion_yaw=d * (.42 + .12 * u), look=(.9 * u * d, -.1), fx={"sweat"})
    return p


def hands_on_head(t=0., d=1, who="BEN"):
    """disbelief: both hands on the sides of the head, elbows out (forearms never cross the face)."""
    s = .005 * math.sin(TAU * 2.5 * t)
    g = legs(who)
    r = g["head_r"]
    ex = K.CAST[who]["body"]["shoulder_w"] * .5 + .125
    return _base(d, .12, emo="shock", mouth=.7, look=(0., -.25), arms_front=True,
                 reach={"l": (-r * .98, g["head_y"] + r * .28 + s), "r": (r * .98, g["head_y"] + r * .28 - s)},
                 elbows={"l": (-max(ex, r * 1.45), g["head_y"] + r * 1.05), "r": (max(ex, r * 1.45), g["head_y"] + r * 1.05)})


def facepalm(t=0., d=1, who="OMAR"):
    """the trailing hand on the forehead, eyes shut, a slow shake."""
    g = legs(who)
    a, bk = lead(d)
    u = math.sin(TAU * .7 * t)
    return _base(d, .20, face_yaw=d * .32, emo="sad", blink=1., look=(0., .5), face_roll=d * (.10 + .02 * u), lean=d * .03,
                 reach={bk: (-d * g["head_r"] * .10, g["head_y"] - g["head_r"] * .40), a: (d * .135, -.36)},
                 elbows={bk: (-d * (g["head_r"] * 1.30), g["head_y"] + g["head_r"] * .55)})


def cry(t=0., d=1, who="ROSIE"):
    """standing and crying: shoulders shake, one fist wipes the cheek from below, the other hand holds the elbow."""
    s = math.sin(TAU * 3.2 * t)
    g = legs(who)
    a, bk = lead(d)
    R = g["head_r"]
    return _base(d, .20, face_yaw=d * .55, emo="cry", mouth=.35 + .2 * abs(s), shrug=.005 * s, lean=d * .05, look=(.2 * d, .6), face_roll=d * .06,
                 reach={bk: (d * (R * .10 + .004 * s), g["head_y"] + R * .98), a: (d * front(who, .10), -.47)})


def hug_self(t=0., d=1, who="ROSIE"):
    """cold, scared or lonely: arms wrapped round the body, a small shiver."""
    s = .003 * math.sin(TAU * 8 * t)
    p = arms_crossed(t, d, who, "scared")
    p.update(lean=d * .04, head_x=s, look=(.2 * d, .4), shrug=.008, face_roll=d * .04, mouth=.1)
    return p


def slump(t=0., d=1, who="BEN"):
    """defeated: shoulders down, head hangs, arms dead at the sides."""
    br = math.sin(TAU * .25 * t)
    return _base(d, .3, emo="sad", lean=d * .08, head_x=d * .012, face_roll=d * .12, look=(.2 * d, 1.), root_y=.004 + .003 * br,
                 reach=_hands_side(d, -.35))


def nervous(t=0., d=1, who="BEN"):
    """awkward: one hand rubs the back of the neck, eyes drop, slow weight shift (hands stay away from the groin)."""
    g = legs(who)
    a, bk = lead(d)
    s = .010 * math.sin(TAU * 1.1 * t)
    r = g["head_r"]
    return _base(d, .20, face_yaw=d * .45, emo="blush", mouth=.15, look=(.5 * d, .6), root_x=.008 * math.sin(TAU * .5 * t), face_roll=d * .05, fx={"sweat"},
                 reach={bk: (-d * (r * .98), g["head_y"] + r * .62 + s), a: (d * .135, -.36)},
                 elbows={} if body(who)["shoulder_w"] > .33 else {bk: (-d * (r * 1.42), g["head_y"] + r * 1.45)})


def dance(t=0., d=1, who="OMAR"):
    """happy bouncing dance: hips sway, arms pump in turn."""
    a, b = math.sin(TAU * 1.4 * t), abs(math.sin(TAU * 1.4 * t))
    w = .11 * body(who)["belly"] + .7 * max(0., body(who)["shoulder_w"] - .25)
    p = _base(1, .19 * a, emo="happy", mouth=.6, root_y=.022 * (1 - b), root_x=.018 * a, lean=.06 * a, look=(.3 * a, -.2), arms_front=True)
    p["reach"] = {"l": (-.235 - w, -.60 - .13 * max(0, a)), "r": (.235 + w, -.60 - .13 * max(0, -a))}
    p["elbows"] = {k: (q * (.215 + w), p["reach"][k][1] + .15) for k, q in (("l", -1), ("r", 1))}      # elbows out and low: no sleeve over the cheek
    up = max(0., math.sin(TAU * 1.4 * t + .6)), max(0., -math.sin(TAU * 1.4 * t + .6))
    p["ankles"] = {"l": (-.085, -SOLE - .045 * up[0]), "r": (.085, -SOLE - .045 * up[1])}
    return p


def fist_pump(t=0., d=1, who="BEN"):
    """yes! - one fist pumps down beside the head."""
    k = .5 + .5 * math.sin(TAU * 2.2 * t)
    a, bk = lead(d)
    return _base(d, .35, emo="happy", mouth=.8, lean=-d * .03, look=(.4 * d, -.3), root_y=.012 * k,
                 reach={a: (d * front(who, .275), -.74 - .13 * k), bk: (-d * .125, -.37)})


def cower(t=0., d=1, who="BEN"):
    """terror: knees bent, body small, forearms up beside the head as a shield, looking up."""
    s = .004 * math.sin(TAU * 9 * t)
    g = legs(who)
    r, y = g["head_r"], g["head_y"] + .07
    p = _base(d, .18, emo="scared", mouth=.6, root_y=.07, lean=-d * .05, head_x=s, look=(.5 * d, -.6), fx={"sweat"}, arms_front=True,
              reach={"l": (-r * 1.12, y - r * .15 + s), "r": (r * 1.12, y - r * .15 - s)},
              elbows={"l": (-r * 1.52, y + r * .80), "r": (r * 1.52, y + r * .80)})
    p["ankles"] = _feet(d, 1.45, .18)
    return p


def crouch(t=0., d=1, who="BEN", emo="neutral"):
    """squat to a child's height or to look at something on the floor; the leading hand reaches down."""
    a, bk = lead(d)
    p = _base(d, .75, emo=emo, root_y=.13, lean=d * .20, look=(.7 * d, .6))
    p["ankles"] = {a: (d * .085, -SOLE), bk: (-d * .055, -SOLE)}
    p["reach"] = {a: (d * front(who, .27), -.30), bk: (d * front(who, .13), -.33)}
    return p


def pick_up(t=0., d=1, who="BEN"):
    """1.5 s: bend, close the leading hand at the floor in front (t = .65), come up with it at the chest."""
    k = kf(t, [(0, 0.), (.6, 1.), (.75, 1.), (1.35, 0.)])
    got = t > .65
    a, bk = lead(d)
    p = _base(d, .8, emo="focused", root_y=.17 * k, lean=d * .78 * k, look=(.7 * d, .8 * k))
    p["ankles"] = {a: (d * .085, -SOLE), bk: (-d * .055, -SOLE)}
    low, rest = (d * front(who, .34), -.05), ((d * front(who, .24), -.55) if got else (d * .135, -.36))
    p["reach"] = {a: lerp(rest, low, k), bk: lerp((-d * .12, -.36), (d * .05, -.24), k)}
    p["_grab"] = got
    return p


def reach_up(t=0., d=1, who="ROSIE"):
    """one arm stretched up to something high (a shelf, a ledge, a hand), on the toes."""
    a, bk = lead(d)
    s = .012 * math.sin(TAU * 1.6 * t)
    p = _base(d, .55, emo="focused", lean=d * .06, look=(.7 * d, -.7), root_y=-.018,
              reach={a: (d * .20, -.965 + s), bk: (-d * .115, -.40)})
    p["ankles"] = {k: (v[0], v[1] - .016) for k, v in _feet(d, 1., .55).items()}
    p["foot_roll"] = {"l": d * .30, "r": d * .30}
    return p


def pull(t=0., d=1, who="BEN"):
    """tug of war / pulling a rope or a person: both hands on it, weight thrown back, feet braced."""
    s = math.sin(TAU * 1.3 * t)
    a, bk = lead(d)
    p = _base(d, .9, emo="angry", mouth=.5 + .2 * s, lean=-d * (.20 + .03 * s), look=(.8 * d, 0.), root_y=.035, fx={"sweat"},
              reach={a: (d * (.225 - .02 * s), -.555), bk: (d * (.105 - .02 * s), -.535)})
    p["ankles"] = {a: (d * .17, -SOLE), bk: (d * .015, -SOLE)}
    return p


def push(t=0., d=1, who="BEN"):
    """push a heavy thing without steps: both palms flat in front, body leaning in, the back leg drives."""
    s = math.sin(TAU * 1.1 * t)
    a, bk = lead(d)
    p = _base(d, 1.0, emo="focused", mouth=.3, lean=d * (.24 + .02 * s), look=(.8 * d, .1), fx={"sweat"}, root_y=.030,
              reach={a: (d * front(who, .36), -.60), bk: (d * front(who, .34), -.50)})
    p["ankles"] = {a: (d * .06, -SOLE), bk: (-d * .16, -SOLE)}
    return p


def laugh(t=0., d=1, who="OMAR", at=False):
    """laughing: eyes shut, mouth wide, the body bounces back, one hand on the belly; at=True points at somebody."""
    b = abs(math.sin(TAU * 2.1 * t))
    a, bk = lead(d)
    p = _base(d, .42, emo="happy", mouth=.55 + .4 * b, lean=-d * (.05 + .06 * b), root_y=.010 * b, shrug=.006 * b, face_roll=-d * (.06 + .05 * b),
              reach={bk: (d * front(who, .06), -.47 + .01 * b), a: (d * .19, -.42 - .04 * b)})
    if at:
        p["reach"][a] = (d * front(who, .33), -.60 + .02 * b)
        p["_point"] = a
    return p


def laugh_at(t=0., d=1, who="BLAZE"):
    return laugh(t, d, who, True)


def whisper(t=0., d=1, who="OMAR"):
    """leans in with the trailing hand cupped beside the mouth."""
    g = legs(who)
    a, bk = lead(d)
    r = g["head_r"]
    m = abs(math.sin(TAU * 2.6 * t))
    return _base(d, .22, face_yaw=d * .75, emo="smile", mouth=.12 + .22 * m, lean=d * .10, look=(.9 * d, 0.), face_roll=d * .05,
                 reach={bk: (d * (r * .62), g["head_y"] + r * 1.02), a: (d * .13, -.36)})


def listen(t=0., d=1, who="ROSIE"):
    """trying to hear something: the trailing hand behind the ear, leaning forward, very still."""
    g = legs(who)
    r = g["head_r"]
    a, bk = lead(d)
    return _base(d, .20, face_yaw=d * .60, emo="focused", lean=d * .10, look=(.9 * d, -.1), face_roll=d * .10,
                 reach={bk: (-d * r * .98, g["head_y"] + r * .30), a: (d * .14, -.37)}, elbows={bk: (-d * r * 1.50, g["head_y"] + r * 1.15)})


def sneak(t=0., d=1, who="BEN"):
    """tiptoe: slow long steps, body low, hands held up in front of the chest."""
    p = walk(t, d, who, speed=.55, emo="focused")
    a, bk = lead(d)
    for lab in ("la", "ra"):
        p.pop(lab, None)
    s = .010 * math.sin(TAU * .8 * t)
    p.update(root_y=p["root_y"] + .035, lean=d * .13, reach={a: (d * front(who, .26), -.57 + s), bk: (d * front(who, .13), -.54 - s)}, look=(.9 * d, -.1), fx={"sweat"})
    p["ankles"] = {k: (v[0], v[1] - .9 * max(0., -SOLE - v[1])) for k, v in p["ankles"].items()}
    return p


def march(t=0., d=1, who="BLAZE"):
    """angry walk-away: walk with the head forward and the fists down."""
    p = walk(t, d, who, speed=1.25, emo="angry")
    p.update(lean=d * .07, look=(.9 * d, .1), mouth=.0)
    return p


def sad_walk(t=0., d=1, who="BEN"):
    """slow walk, head down, short arm swing."""
    p = walk(t, d, who, speed=.62, emo="sad")
    p.update(lean=d * .05, look=(.4 * d, .9), face_roll=d * .10)
    for lab in ("la", "ra"):
        u, v = p[lab]
        p[lab] = ((u + d * .18) * .45, v * .6)
    return p


# --- hands: phone, food, writing
def phone_text(t=0., d=1, who="BEN"):
    """looking down at the phone in the leading hand at chest height, the thumb of the other hand taps."""
    a, bk = lead(d)
    tap = .008 * abs(math.sin(TAU * 2.4 * t))
    return _base(d, .38, emo="neutral", look=(.45 * d, .75), face_roll=d * .05, _phone=a, _low=.0, _ph=(0., -.03, .15),
                 reach={a: (d * front(who, .20), -.55), bk: (d * front(who, .115), -.505 - tap)})


def phone_call(t=0., d=1, who="BEN"):
    """phone at the ear (trailing side, never over the face), talking; the other hand gestures."""
    g = legs(who)
    r = g["head_r"]
    a, bk = lead(d)
    b = .5 + .5 * math.sin(TAU * .9 * t)
    return _base(d, .20, face_yaw=d * .55, emo="neutral", mouth=.15 + .45 * abs(math.sin(TAU * 3.1 * t)), look=(.7 * d, -.1), _phone=bk, _low=0., _ph=(d * .010, -.045, -.12),
                 reach={bk: (-d * r * .93, g["head_y"] + r * .58), a: (d * front(who, .20 + .03 * b), -.50 - .04 * b)},
                 elbows={bk: (-d * r * 1.40, g["head_y"] + r * 1.55)})


def eat(t=0., d=1, who="OMAR"):
    """standing snack: the leading hand brings it from the chest to just below the mouth, chewing (2.4 s)."""
    g = legs(who)
    a, bk = lead(d)
    k = kf(t % 2.4, [(0, 0.), (.55, 1.), (1.0, 1.), (1.5, 0.), (2.4, 0.)])
    chew = .22 * abs(math.sin(TAU * 1.9 * t)) if t % 2.4 > .9 else .5 * k
    return _base(d, .22, face_yaw=d * .5, emo="smile", mouth=chew, look=(.5 * d, .3 * (1 - k)), _eat=a, elbows={a: (d * _elb(who, .05)[0], -.53)},
                 reach={a: lerp((d * (front(who, .23) + .07 * math.sin(math.pi * k)), -.52), (d * (g["head_r"] + .02), g["head_y"] + g["head_r"] * 1.05), k), bk: (-d * .125, -.36)})


def drink(t=0., d=1, who="BEN"):
    """a cup in the leading hand: up to the mouth, head tips back a little, down again (3 s)."""
    g = legs(who)
    a, bk = lead(d)
    k = kf(t % 3., [(0, 0.), (.7, 1.), (1.7, 1.), (2.4, 0.), (3., 0.)])
    return _base(d, .22, face_yaw=d * .5, emo="neutral", blink=.0 if k < .9 else .9, look=(.5 * d, .2), face_roll=-d * .10 * k, _cup=(a, k), elbows={a: (d * _elb(who, .05)[0], -.53)},
                 reach={a: lerp((d * (front(who, .23) + .07 * math.sin(math.pi * k)), -.50), (d * (g["head_r"] + .02), g["head_y"] + g["head_r"] * 1.0), k), bk: (-d * .125, -.36)})


def write(t=0., d=1, who="BEN", emo="focused"):
    """sitting at a table: the leading hand writes in small strokes on the table top, the other holds the paper."""
    p = sit(t, d, who, emo=emo, hands="knees")
    a, bk = lead(d)
    u = (t * .45) % 1
    p.update(lean=d * .10, look=(.55 * d, .8), _pen=a,
             reach={a: (d * (front(who, .25) + .05 * u + .006 * math.sin(TAU * 4 * t)), -TABLE_Y - .028 + .006 * math.sin(TAU * 5.3 * t)),
                    bk: (d * front(who, .19), -TABLE_Y - .022)})
    return p


def type_(t=0., d=1, who="BEN"):
    """sitting at a table with a laptop: both hands on the keys, fingers alternating."""
    p = sit(t, d, who, emo="focused", hands="knees")
    a, bk = lead(d)
    s = math.sin(TAU * 4.6 * t)
    p.update(look=(.7 * d, .25), lean=d * .06, _laptop=True,
             reach={a: (d * front(who, .27), -TABLE_Y - .034 - .007 * max(0, s)), bk: (d * front(who, .20), -TABLE_Y - .034 - .007 * max(0, -s))})
    return p


def drive(t=0., d=1, who="DAD"):
    """sitting at a steering wheel (side view): both hands on the wheel, small corrections. The car hides the legs."""
    p = sit(t, d, who, emo="neutral", hands="knees")
    a, bk = lead(d)
    s = .010 * math.sin(TAU * .6 * t)
    p.update(look=(.9 * d, 0.), _wheel=s, reach={a: (d * front(who, .29), -.50 + s), bk: (d * front(who, .27), -.46 - s)})
    return p


def paint(t=0., d=1, who="MIA"):
    """painting or drawing on something upright: the brush hand makes strokes at shoulder height, the other holds the palette."""
    a, bk = lead(d)
    w = TAU * .55 * t
    return _base(d, .75, emo="focused", look=(.8 * d, -.1), _brush=a,
                 reach={a: (d * (front(who, .29) + .015 * math.sin(2 * w)), -.64 + .055 * math.sin(w)), bk: (d * front(who, .13), -.49)})


def knock(t=0., d=1, who="BEN"):
    """knock on a door at arm's length: three quick knocks, a pause (1.8 s). Door face at .36 H in front."""
    a, bk = lead(d)
    u = t % 1.8
    k = max(0., math.sin(TAU * 3.2 * u)) if u < .94 else 0.
    return _base(d, .8, emo="neutral", look=(.9 * d, 0.), lean=d * .03, reach={a: (d * front(who, .27 + .06 * k), -.66), bk: (-d * .115, -.36)})


def open_door(t=0., d=1, who="BEN"):
    """1.4 s: the leading hand takes the handle (.42 H high, .33 H in front) and pulls it back toward him."""
    a, bk = lead(d)
    k = kf(t, [(0, 0.), (.4, 1.), (.6, 1.), (1.3, 1.)])
    q = ease(seg(t, .6, 1.3))
    return _base(d, .75, emo="neutral", look=(.8 * d, .2 * (1 - q)), lean=d * (.06 * k - .08 * q), _handle=q,
                 reach={a: lerp((d * .135, -.36), (d * (front(who, .32) - .10 * q), -.45), k), bk: (-d * .115, -.36)})


def throw(t=0., d=1, who="BEN"):
    """overhand throw: wind-up to .5 s, release at .62 s (rig['release'] = the hand), follow-through (1.3 s)."""
    p = fireball(kf(t, [(0, 0.), (.5, .88), (.62, 1.06), (1.3, 1.45)], lambda x: x), d, who, "fire")
    for k in ("_orb", "smoke"):
        p.pop(k, None)
    p.update(emo="focused", mouth=.4 if .45 < t < .8 else 0., _ball=lead(d)[1] if t < .62 else None)
    return p


def catch(t=0., d=1, who="BEN"):
    """both hands come up and close on something at chest height at .45 s, the arms give, a proud smile (1.2 s)."""
    a, bk = lead(d)
    k, g = ease(seg(t, .05, .40)), ease(seg(t, .45, .70))
    far = {a: (d * front(who, .315), -.62), bk: (d * front(who, .285), -.545)}
    near = {a: (d * front(who, .235), -.545), bk: (d * front(who, .115), -.50)}
    rest = _hands_side(d)
    return _base(d, .75, emo="focused" if t < .55 else "happy", mouth=.5 * g, lean=d * (.05 * k - .09 * g), look=(.9 * d, -.2 * (1 - g)),
                 root_y=.018 * k, reach={q: lerp(lerp(rest[q], far[q], k), near[q], g) for q in "lr"}, _held=t > .45)


def combat(t=0., d=1, who="BLAZE", kind="punch"):
    """loser's fight clips on this rig (contact at .42 s): punch, block, shove, kick."""
    k = kf(t, [(0, 0), (.22, .09), (.42, 1), (.54, 1), (.95, 0)])
    n, f = lead(d)[::-1]
    a, b, ln = (.163, -.625), (.225, -.60), .09 * k
    if kind == "block":
        a, b = lerp(a, (.235, -.70), k), lerp(b, (.275, -.64), k)
    elif kind == "shove":
        a, b, ln = lerp(a, (.345, -.57), k), lerp(b, (.35, -.48), k), .20 * k
    elif kind == "punch":
        a = lerp(a, (.365, -.655), k)
    x0 = front(who, 0.)
    p = _base(d, 1.10, emo="angry" if kind != "block" else "focused", mouth=.4 * k, lean=d * ln, root_y=.025 * (1 - k),
              reach={n: (d * (a[0] + x0), a[1]), f: (d * (b[0] + x0), b[1])}, look=(.9 * d, 0.))
    p["ankles"] = {n: (-d * .115, -SOLE), f: (d * .115, -SOLE)}
    if kind == "kick":                                       # low soccer-style kick with the near leg, arms out for balance
        c_ = kf(t, [(0, 0.), (.22, -1.), (.42, 1.), (.60, .8), (.95, 0.)])
        p["ankles"][n] = (d * (-.03 + .22 * c_), -SOLE - .10 * abs(c_) ** 1.5)
        p["ankles"][f] = (d * .01, -SOLE)
        p["foot_roll"] = {n: -d * .45 * max(0., c_)}
        p.update(root_y=.0, lean=-d * .10 * max(0., c_), emo="focused", reach={f: (d * (.20 + x0), -.50), n: (-d * .17, -.44)}, _long=(n,))
    return p


def punch(t=0., d=1, who="BLAZE"):
    return combat(t, d, who, "punch")


def block(t=0., d=1, who="BEN"):
    return combat(t, d, who, "block")


def shove(t=0., d=1, who="TANK"):
    return combat(t, d, who, "shove")


def kick(t=0., d=1, who="BEN"):
    return combat(t, d, who, "kick")


def flex(t=0., d=1, who="TANK"):
    """bodybuilder pose: both upper arms level, fists up beside the head, a small pump."""
    s = .006 * math.sin(TAU * 1.4 * t)
    w = K.CAST[who]["body"]["shoulder_w"] * .5
    return _base(d, .10, emo="confident", mouth=.15, look=(.4 * d, -.1), arms_front=True, root_y=.004,
                 reach={"l": (-w - .165, -.82 - s), "r": (w + .165, -.82 - s)}, elbows={"l": (-w - .150, -.672), "r": (w + .150, -.672)})


def lift_over(t=0., d=1, who="TANK"):
    """1.6 s: squat, take the thing at knee height, and press it over the head; rig['grip'] = the two hands."""
    k = kf(t, [(0, 0.), (.35, 0.), (.85, .5), (1.05, .5), (1.5, 1.)])
    sq = kf(t, [(0, 0.), (.3, 1.), (.85, .1), (1.05, .35), (1.5, 0.)])
    w = K.CAST[who]["body"]["shoulder_w"] * .5
    y = kf(k, [(0, -.27), (.5, -.60), (1., -.945)], lambda v: v)
    x = kf(k, [(0, w + .10), (.5, w + .055), (1., w + .075)], lambda v: v)
    p = _base(d, .10, emo="angry" if k < 1 else "happy", mouth=.3 + .5 * k, root_y=.10 * sq, look=(0., .5 - 1.1 * k), fx={"sweat"},
              arms_front=k < .95, arms_back=k >= .95, reach={"l": (-x, y + .06 * sq * (k < .3)), "r": (x, y + .06 * sq * (k < .3))})
    p["ankles"] = {"l": (-.13, -SOLE), "r": (.13, -SOLE)}
    return p


# --- whole-body changes
def _full(p, q, who):
    """p with the ankles / knees that only q names (taken from its own drawn rig), so that a blend has both ends."""
    miss = [k for k in ("ankles", "knees", "reach") if q.get(k) and not (p.get(k) and set(p[k]) >= set("lr"))]
    if not miss:
        return p
    r = probe(who, 0., 0., {k: v for k, v in p.items() if k != "_rot"}, 0., 1.)
    src = {"reach": "hands"}
    p = {k: v for k, v in p.items() if not ("reach" in miss and k in ("la", "ra"))}
    return dict(p, **{k: {**{s: (r[src.get(k, k)][s][0] / r["h"], r[src.get(k, k)][s][1] / r["h"]) for s in "lr"}, **(p.get(k) or {})} for k in miss})


def _mix(p, q, k, who):
    """pose p -> q, numbers and points only; the rest switches at the half."""
    p, q = _full(p, q, who), _full(q, p, who)
    out = dict(q if k >= .5 else p)
    for key in set(p) | set(q):
        a, b = p.get(key), q.get(key)
        if key in ("ankles", "reach", "knees", "foot_roll", "elbows"):
            if key in ("ankles", "reach", "knees") and a and b:
                out[key] = {s: lerp(a[s], b[s], k) for s in "lr"}
            elif key == "foot_roll":
                out[key] = {s: lerp((a or {}).get(s, 0.), (b or {}).get(s, 0.), k) for s in "lr"}
        elif key in ("motion_yaw", "face_yaw", "root_x", "root_y", "lean", "face_roll", "head_x", "shrug", "_rot"):
            if key == "face_yaw":
                a, b = p.get(key, p["motion_yaw"]), q.get(key, q["motion_yaw"])
            out[key] = lerp(a or 0., b or 0., k)
        elif key in ("look", "_off"):
            out[key] = lerp(a or (0., 0.), b or (0., 0.), k)
    return out


def sit_down(t=0., d=1, who="BEN", rev=False):
    """1.1 s: from standing to `sit` on the seat behind him: the body folds forward, the hips travel back and down."""
    k = seg(t, .08, 1.0)
    if rev:
        k = 1 - k
    e = ease(k)
    s, q = idle(t, d, who), sit(t, d, who)
    kx = q["ankles"][lead(d)[0]][0]
    s["ankles"] = dict(q["ankles"])                          # the feet are planted where the sitter's feet are
    s["root_x"] = kx - d * .02                               # standing over the feet, sitting behind them
    s["reach"] = {k_: (v[0] + s["root_x"], v[1]) for k_, v in s["reach"].items()}
    p = _mix(s, q, e, who)
    p["lean"] = p.get("lean", 0.) + d * .30 * math.sin(math.pi * k) ** 1.4
    p["seat_contact"] = 1. if e > .98 else 0.
    p["motion_yaw"] = q["motion_yaw"]
    p["emo"] = "neutral"
    return p


def stand_up(t=0., d=1, who="BEN"):
    """1.1 s: `sit_down` backwards: leans forward first, then the legs push up; ends standing over the same feet."""
    return sit_down(t, d, who, True)


def sit_floor(t=0., d=1, who="ROSIE", emo="neutral"):
    """sitting on the ground, legs forward, hands on the floor beside the hips."""
    p = _floor_sit(d, who, 0.)
    p.update(emo=emo, look=(.6 * d, .1), root_y=p["root_y"] + .003 * math.sin(TAU * .3 * t))
    return p


def fall_back(t=0., d=1, who="BEN"):
    """1.1 s: slips or is pushed: feet fly forward, lands on the bottom at .55 s, a dazed look."""
    k = ease(seg(t, .05, .55)) if t < .55 else 1.
    q = _floor_sit(d, who, 1. - ease(seg(t, .55, .95)))
    s = idle(0., d, who, "shock")
    s["reach"] = {lead(d)[0]: (d * .25, -.70), lead(d)[1]: (-d * .27, -.43)}
    p = _mix(s, q, k, who)
    p["_long"] = (lead(d)[1],) if t < .3 else ()
    p.update(emo="shock" if t < .9 else "sad", mouth=.7 if t < .8 else .1, look=(.5 * d, -.3), _impact=t - .55 if t >= .55 else None,
             _mq_air=.08 < t < .95, root_x=-d * .16 * k)
    return p


def get_up(t=0., d=1, who="BEN"):
    """1.2 s from sitting on the floor: over one knee to standing."""
    f, m, s = _floor_sit(d, who, 0.), kneel(d, who, "focused"), idle(0., d, who)
    f["root_x"] = m["root_x"] = -d * .0
    k = seg(t, .05, 1.15)
    p = _mix(f, m, ease(k * 2), who) if k < .5 else _mix(m, s, ease(k * 2 - 1), who)
    p["lean"] = p.get("lean", 0.) + d * .25 * math.sin(math.pi * k)
    p.update(emo="focused", look=(.6 * d, .3))
    return p


def jump(t=0., d=1, who="ROSIE"):
    """1.15 s: crouch, jump straight up (feet .29 H high at .55 s), land softly."""
    q = I.jump(seg(t, 0., 1.15))
    p = _base(d, .20, face_yaw=d * .35, emo="happy", mouth=.7, look=(.3 * d, -.3))
    p.update({k: v for k, v in q.items() if k not in ("motion_yaw", "lean")})
    p["lean"] = d * q.get("lean", 0.)
    a = clamp((-q["la"][0] - .09) / 2.37)
    p.pop("la"), p.pop("ra")
    dy = q["root_y"]
    p["reach"] = {"l": lerp((-.17, -.36), (-.24, -.90), a), "r": lerp((.17, -.36), (.24, -.90), a)}
    p["reach"] = {k: (v[0], v[1] + dy) for k, v in p["reach"].items()}
    if min(v[1] for v in p["ankles"].values()) < -SOLE - .012:
        p.update(_mq_air=True)
    p["_vel"] = (0., 0.)
    return p


def swim(t=0., d=1, who="BEN"):
    """breaststroke at the surface: body level, both arms reach forward together and sweep back, legs kick between.
    Floor point = below the body (draw the water over it)."""
    a, bk = lead(d)
    u = (t * .8) % 1
    q = kf(u, [(0, (.15, -.60)), (.28, (legs(who)["head_r"] + .07, -.90)), (.48, (legs(who)["head_r"] + .075, -.90)), (.78, (.275, -.66)), (1., (.15, -.60))])
    k = kf(u, [(0, 0.), (.12, 1.), (.32, 0.), (1., 0.)])
    st = .20 * K.CAST[who]["body"]["posture"]                 # a stooped head sits further forward
    p = _base(d, 1.05, emo="focused", mouth=.3 * (u > .7), face_roll=-d * .75, look=(.8 * d, 0.),
              reach={a: (d * (q[0] + .02 + st), q[1] - .015), bk: (d * (q[0] + st), q[1])})
    p["ankles"] = {a: (d * (.03 + .05 * k), -SOLE - .08 * k), bk: (-d * (.02 - .02 * k), -SOLE - .06 * k)}
    return _roll(_air(p, d * 1.30, (d * .55 * t, .012 * math.sin(TAU * .8 * t)), (d * .5, 0.)), .7, d)


# --- bed: `floor` = the TOP of the mattress, x = the hips. Head to the -d side, face up.
def lie(t=0., d=1, who="BEN", emo="sad", awake=True):
    """lying on the back in bed, eyes open; the head rests on the pillow, arms on top of the quilt."""
    a, bk = lead(d)
    leg = K.CAST[who]["body"]["leg_len_ratio"]
    br = .5 + .5 * math.sin(TAU * .22 * t)
    p = _base(d, 1.25, emo=emo, look=(.3 * d, -.3), face_roll=d * .16, blink=0. if awake else 1., upright=True,
              reach={a: (d * .115, -.47 - .004 * br), bk: (d * .125, -.43 - .004 * br)})
    p["ankles"] = {a: (d * .02, -SOLE), bk: (-d * .012, -SOLE)}
    p.update(_rot=-d * 1.44, _off=(0., leg - .125 - .002 * br), _bed=True, no_shadow=True, _mq_air=True, _cape=False, _breath=br)
    return p


def sleep(t=0., d=1, who="BEN"):
    """asleep in bed: eyes shut, slow breathing (the quilt rises)."""
    return lie(t, d, who, "neutral", False)


def wake_up(t=0., d=1, who="BEN"):
    """1.3 s: from sleeping to sitting up in bed with a start; the legs stay under the quilt."""
    k = ease(seg(t, .35, .95))
    s = sleep(t, d, who)
    q = _floor_sit(d, who, 0.)
    leg = K.CAST[who]["body"]["leg_len_ratio"]
    q.update(emo="shock", _off=(0., 0.), _rot=0., lean=d * .06)
    q["reach"] = {lead(d)[0]: (d * .22, -.26), lead(d)[1]: (d * .14, -.30)}
    p = _mix(s, q, k, who)
    p["knees"] = {}
    p.update(_bed=True, no_shadow=True, _mq_air=True, _cape=False, blink=1. if t < .3 else 0., emo="neutral" if t < .3 else "shock",
             mouth=.6 * k, _breath=0., look=(.6 * d, 0.), fx={"sweat"} if k > .6 else set(), _sat=k)
    return p


# --- floating
def levitate(t=0., d=1, who="BEN"):
    """rises slowly off the floor, surprised, arms out (0-1.5 s up to .35 H, then hovers)."""
    p = hover(t, d, who, "shock" if t < 1.5 else "happy")
    p["_off"] = (0., -.35 * ease(seg(t, 0., 1.5)) + p["_off"][1] * seg(t, 1., 2.))
    p["mouth"] = .5
    p["_long"] = (lead(d)[1],)
    a, bk = lead(d)
    p["reach"] = {a: (d * .25, -.50), bk: (-d * .21, -.47)}
    return p


def tumble(t=0., d=1, who="BEN"):
    """weightless or thrown: turning slowly, arms and legs spread. Floor point = the middle of the turn + legs."""
    p = _base(d, .5, emo="scared", mouth=.8, _long="lr", look=(.5 * d, -.3), reach={lead(d)[0]: (d * .25, -.70), lead(d)[1]: (-d * .20, -.52)})
    s = .02 * math.sin(TAU * .9 * t)
    p["ankles"] = {lead(d)[0]: (d * (.14 + s), -.09), lead(d)[1]: (-d * (.12 + s), -.07)}
    return _air(p, d * TAU * .22 * t, (0., 0.), (0., 0.))


# ------------------------------------------------------------------ props of the new moves
def pr_phone2(c, q):
    p, H, d = q["p"], q["H"], q["d"]
    lab = p["_phone"]
    hx, hy = q["r"]["hands"][lab]
    dx, dy, a = p["_ph"]
    c.save(); c.translate(hx + dx * H, hy + dy * H); c.rotate(d * a); c.scale(.62, 1)
    _x_phone(c, 0, 0, q["m"] * 1.05); c.restore()
    _hand(c, q["who"], q["r"], lab)


def pr_snack(c, q):
    lab = q["p"]["_eat"]
    hx, hy = q["r"]["hands"][lab]
    H, d = q["H"], q["d"]
    I.ell(c, hx - d * .010 * H, hy - .034 * H, .034 * H, .032 * H); _rgb(c, "d99a4e"); c.fill_preserve(); _rgb(c, "6a4018"); c.set_line_width(_lw(H, .005)); c.stroke()
    for j, (x, y) in enumerate(((-.014, -.040), (.008, -.046), (.0, -.028), (-.022, -.026))):
        I.ell(c, hx + (x - .004 * d) * H, hy + y * H, .005 * H, .005 * H); _rgb(c, "5a3018"); c.fill()
    _hand(c, q["who"], q["r"], lab)


def pr_cup(c, q):
    lab, k = q["p"]["_cup"]
    hx, hy = q["r"]["hands"][lab]
    H, d = q["H"], q["d"]
    c.save(); c.translate(hx - d * .004 * H, hy - .012 * H); c.rotate(-d * .75 * k)
    c.scale(1.45, 1.45)
    I.rrect(c, -.026 * H, -.050 * H, .052 * H, .068 * H, .010 * H); _rgb(c, "f3efe4"); c.fill_preserve(); _rgb(c, "6a5a4a"); c.set_line_width(_lw(H, .005)); c.stroke()
    c.rectangle(-.026 * H, -.022 * H, .052 * H, .014 * H); _rgb(c, "e0574a"); c.fill()
    c.restore()
    _hand(c, q["who"], q["r"], lab)


def _desk(c, q):
    _table(c, q["x"], q["floor"], q["H"], q["d"], front(q["who"], .13))
    return q["floor"] - TABLE_Y * q["H"]


def pr_write(c, q):
    H, d = q["H"], q["d"]
    y = _desk(c, q)
    x0 = q["x"] + d * front(q["who"], .17) * H
    _poly(c, [(x0, y + .004 * H), (x0 + d * .20 * H, y + .004 * H), (x0 + d * .22 * H, y - .010 * H), (x0 + d * .02 * H, y - .010 * H)], "fdfbf4", "8a8f99", _lw(H, .004))
    _hands(c, q)
    hx, hy = q["r"]["hands"][q["p"]["_pen"]]
    _line(c, [(hx + d * .012 * H, y - .010 * H), (hx - d * .012 * H, hy - .055 * H)], "3a2a20", _lw(H, .016))
    _line(c, [(hx + d * .010 * H, y - .014 * H), (hx - d * .012 * H, hy - .053 * H)], "f0b43a", _lw(H, .010))


def pr_laptop(c, q):
    H, d = q["H"], q["d"]
    y = _desk(c, q)
    x0 = q["x"] + d * front(q["who"], .18) * H
    _line(c, [(x0, y - .008 * H), (x0 + d * .17 * H, y - .008 * H)], "3a3a44", _lw(H, .018)); _line(c, [(x0, y - .009 * H), (x0 + d * .17 * H, y - .009 * H)], "b6bcc6", _lw(H, .011))
    _line(c, [(x0 + d * .17 * H, y - .010 * H), (x0 + d * .22 * H, y - .150 * H)], "3a3a44", _lw(H, .020)); _line(c, [(x0 + d * .17 * H, y - .010 * H), (x0 + d * .22 * H, y - .150 * H)], "cfd4dc", _lw(H, .012))
    _hands(c, q)


def pr_wheel(c, q):
    H, d, r = q["H"], q["d"], q["r"]
    a, bk = lead(d)
    (ax, ay), (bx, by) = r["hands"][a], r["hands"][bk]
    c.save(); c.translate((ax + bx) / 2, (ay + by) / 2); c.rotate(d * .35 + q["p"]["_wheel"]); c.scale(.30, 1)
    c.new_path(); c.arc(0, 0, .095 * H, 0, TAU); c.restore()
    _rgb(c, "1f1f25"); c.set_line_width(_lw(H, .022)); c.stroke_preserve(); _rgb(c, "4a4a55"); c.set_line_width(_lw(H, .010)); c.stroke()
    _hands(c, q)


def pr_brush(c, q):
    H, d, r = q["H"], q["d"], q["r"]
    a, bk = lead(d)
    hx, hy = r["hands"][bk]
    I.ell(c, hx + d * .02 * H, hy - .018 * H, .070 * H, .030 * H); _rgb(c, "c79a62"); c.fill_preserve(); _rgb(c, "5a3a1e"); c.set_line_width(_lw(H, .005)); c.stroke()
    for j, col in enumerate(("e2504a", "f0b43a", "5fae4c", "8b63c8")):
        I.ell(c, hx + d * (-.022 + .026 * j) * H, hy - .024 * H, .011 * H, .008 * H); _rgb(c, col); c.fill()
    hx, hy = r["hands"][a]
    _line(c, [(hx - d * .035 * H, hy + .012 * H), (hx + d * .060 * H, hy - .020 * H)], "5a3a1e", _lw(H, .013))
    _line(c, [(hx + d * .060 * H, hy - .020 * H), (hx + d * .078 * H, hy - .026 * H)], "e2504a", _lw(H, .018))
    _hands(c, q)


def pr_ball(c, q):
    p, H = q["p"], q["H"]
    if p.get("_ball"):
        hx, hy = q["r"]["hands"][p["_ball"]]
    elif p.get("_held"):
        (ax, ay), (bx, by) = q["r"]["hands"]["l"], q["r"]["hands"]["r"]
        hx, hy = (ax + bx) / 2, (ay + by) / 2 + .02 * H
    else:
        return
    I.ell(c, hx, hy - .035 * H, .048 * H, .048 * H); _rgb(c, "f2eee4"); c.fill_preserve(); _rgb(c, "3a3238"); c.set_line_width(_lw(H, .006)); c.stroke()
    for sd in (-1, 1):
        c.new_path(); c.arc(hx + sd * .058 * H, hy - .035 * H, .036 * H, *((-.9, .9) if sd < 0 else (math.pi - .9, math.pi + .9))); _rgb(c, "d9443a"); c.set_line_width(_lw(H, .005)); c.stroke()
    _hands(c, q, "lr" if p.get("_held") else p["_ball"])


BED_L = 1.32                         # bed length (H of the sleeper)


def pr_bed(c, q):
    """bed in side view, `floor` = mattress top: headboard on the head side, mattress, frame, pillow under the head."""
    x, y, H, d = q["x"], q["bed_y"], q["H"], q["d"]
    lw = _lw(H, .007)
    hd, ft = x - d * .74 * H, x + d * .58 * H
    a, b = sorted((hd, ft))
    I.rrect(c, *((hd - .05 * H, y - .30 * H) if d > 0 else (hd - .01 * H, y - .30 * H)), .06 * H, .62 * H, .02 * H); _rgb(c, "8a5a3a"); c.fill_preserve(); _rgb(c, "4a2c1a"); c.set_line_width(lw); c.stroke()
    I.rrect(c, *((ft - .01 * H, y - .06 * H) if d > 0 else (ft - .05 * H, y - .06 * H)), .06 * H, .38 * H, .02 * H); _rgb(c, "8a5a3a"); c.fill_preserve(); _rgb(c, "4a2c1a"); c.stroke()
    I.rrect(c, a, y + .11 * H, b - a, .09 * H, .01 * H); _rgb(c, "a06a44"); c.fill_preserve(); _rgb(c, "4a2c1a"); c.stroke()
    I.rrect(c, a, y, b - a, .13 * H, .03 * H); _rgb(c, "f4f0e6"); c.fill_preserve(); _rgb(c, "8a8478"); c.stroke()
    hx, hy, R = q["r0"]["head"]
    px = hx - d * .02 * H
    c.new_path(); c.move_to(px - .19 * H, y + .004 * H)
    c.curve_to(px - .23 * H, y - .05 * H, px - .19 * H, y - .10 * H, px - .10 * H, y - .085 * H)
    c.curve_to(px - .03 * H, y - .070 * H, px + .04 * H, y - .070 * H, px + .10 * H, y - .085 * H)
    c.curve_to(px + .19 * H, y - .10 * H, px + .23 * H, y - .05 * H, px + .19 * H, y + .004 * H); c.close_path()
    _rgb(c, "fdfcf8"); c.fill_preserve(); _rgb(c, "8a8478"); c.stroke()


def pr_quilt(c, q, col="7d5aa6"):
    """one quilt from the feet to the armpits, over the body and a big belly; the arms are drawn again on top of it."""
    x, y, H, d, r, p = q["x"], q["bed_y"], q["H"], q["d"], q["r"], q["p"]
    lw, br = _lw(H, .007), p.get("_breath", 0.)
    sat = p.get("_sat", 0.)
    x0 = lerp(r["collar"][0] + d * .028 * H, r["hip"][0] + d * .02 * H, sat)
    x1 = max((v[0] for v in r["ankles"].values()), key=lambda v: v * d) + d * .10 * H
    top = lerp(min(r["collar"][1], y - .16 * H) - .020 * H - .006 * H * br, y - .16 * H, sat)
    b = body(q["who"])
    mx, my = (r["collar"][0] + r["hip"][0]) / 2 + d * .05 * H, (r["collar"][1] + r["hip"][1]) / 2
    belly = lerp(min(top, my - (.36 * b["shoulder_w"] + .17 * b["belly"]) * H - .006 * H * br), top, sat)       # the cloth lies on the belly
    knee = min(y - .15 * H, min(v[1] for v in r["knees"].values()) - .055 * H)      # the cloth lies ON the knees and toes
    toe = min(y - .135 * H, min(v[1] for v in r["ankles"].values()) - .085 * H)
    c.new_path(); c.move_to(x0, y + .10 * H); c.line_to(x0 - d * .01 * H, top + .03 * H)
    c.curve_to(x0, top - .012 * H, lerp(x0, mx, .35), belly, mx, belly)
    c.curve_to(lerp(mx, x1, .38), belly, lerp(mx, x1, .42), knee + .01 * H, x1 - d * .06 * H, toe)
    c.curve_to(x1 + d * .01 * H, toe + .005 * H, x1 + d * .015 * H, y - .02 * H, x1, y + .10 * H); c.close_path()
    _rgb(c, col); c.fill_preserve(); _rgb(c, I.dark(C(col), .5)); c.set_line_width(lw); c.stroke_preserve()
    c.save(); c.clip()
    for j in range(1, 9):
        u = lerp(x0, x1, j / 8.)
        _line(c, [(u, y - .3 * H), (u - d * .02 * H, y + .12 * H)], I.dark(C(col), .16), lw * .8, .8)
    for v in (-.07, .02):
        _line(c, [(min(x0, x1) - .1 * H, y + v * H), (max(x0, x1) + .1 * H, y + v * H)], I.dark(C(col), .16), lw * .8, .8)
    _line(c, [(x0 + d * .012 * H, top - .05 * H), (x0 + d * .012 * H, y + .12 * H)], "f4eef8", .05 * H)       # folded edge
    c.restore()
    for lab in "lr":
        redraw_arm(c, q["who"], r, lab)


def pr_handle(c, q):
    pass


# ------------------------------------------------------------------ registry
class Move:
    """fn(t, d, who) -> pose. tags: words for find(). dur: seconds of one cycle / the one-shot. seat: None | 'chair'
    (3/4 side sit) | 'sofa' (front view) | 'floor' | 'bed'. prop: what the move draws with props=True (None = nothing).
    hands: where the hands are, for props of your own. best: characters it was made for (anybody can do every move)."""
    def __init__(self, fn, tags, hands="", loop=True, dur=2., travel=False, air=False, seat=None, prop=None, pre=None, post=None, best=()):
        self.fn, self.tags, self.hands, self.loop, self.dur, self.travel, self.air, self.seat, self.prop, self.pre, self.post, self.best = \
            fn, tags, hands, loop, dur, travel, air, seat, prop, pre, post, best


def _seatprop(kind):
    return {"chair": "a bench", "sofa": "a sofa", "bed": "a bed with pillow and quilt"}.get(kind)


def _old(fn):
    """island prop painter (c, rig, who, d, ...) -> (c, q)."""
    return lambda c, q: fn(c, q)


m = Move
MOVES = {
    # --- moving
    "walk": m(walk, "walk go move step locomotion calm", "swinging", travel=True),
    "sad_walk": m(sad_walk, "walk sad slow move alone tired", "hanging", travel=True, dur=3.),
    "march": m(march, "walk angry stomp leave move fast", "swinging", travel=True, dur=1.6),
    "sneak": m(sneak, "walk sneak tiptoe quiet hide move steal", "up in front of the chest", travel=True, dur=3.),
    "run": m(run, "run fast move chase hurry locomotion", "pumping", travel=True, dur=1.2),
    "run_scared": m(run_scared, "run flee panic scared escape crowd", "pumping", travel=True, dur=1.2),
    "sprint": m(lambda t=0., d=1, who="BEN": run(t, d, who, sprint=True), "run sprint very fast race dash", "pumping", travel=True, dur=1.),
    # --- standing, talking
    "idle": m(idle, "stand wait calm neutral breathe", "at the sides"),
    "talk": m(talk, "talk speak explain chat dialogue", "leading hand gestures at the chest"),
    "angry_talk": m(angry_talk, "talk argue angry accuse dialogue", "leading hand jabs at the chest", best=("BLAZE", "VALE")),
    "shout": m(shout, "shout yell scream angry argue", "leading fist forward"),
    "whisper": m(whisper, "whisper secret talk quiet lean", "trailing hand beside the mouth"),
    "plead": m(plead, "beg please sad talk ask sorry", "both open, forward"),
    "point": m(point, "point show there accuse look", "leading arm straight out, finger", prop="finger", post=pr_finger),
    "wave": m(wave, "wave hello goodbye greet happy", "leading hand high"),
    "stop_hand": m(stop_hand, "stop refuse no halt", "leading palm out at .31 H"),
    "offer": m(offer, "give offer hold out show hand over", "leading hand open at (.31, -.56)"),
    "shrug": m(shrug, "shrug dont know unsure", "open at both sides", dur=1.6),
    "nod": m(nod, "nod yes agree", "at the sides"),
    "shake_head": m(shake_head, "no refuse disagree sad", "at the sides"),
    "look_around": m(look_around, "search look lost confused around", "at the sides", dur=3.6),
    "listen": m(listen, "listen hear ear eavesdrop", "trailing hand behind the ear"),
    "think": m(think, "think wonder plan idea chin", "trailing hand under the chin"),
    "arms_crossed": m(arms_crossed, "stubborn angry cold wait crossed arms", "folded on the chest"),
    "proud": m(hands_hips, "proud confident hero hips bossy win", "fists on the hips"),
    # --- feelings
    "surprised": m(surprised, "surprise shock gasp startle", "up in front"),
    "hands_on_head": m(hands_on_head, "disbelief panic shock oh no", "on the sides of the head"),
    "facepalm": m(facepalm, "embarrassed annoyed fail oh no", "trailing hand on the forehead"),
    "laugh": m(laugh, "laugh happy fun joke", "one on the belly", dur=.95),
    "laugh_at": m(laugh_at, "laugh mock point bully tease", "leading hand points", dur=.95, prop="finger", post=pr_finger, best=("BLAZE",)),
    "clap": m(clap, "clap applause happy praise", "meeting at the chest", dur=1.05),
    "cheer": m(cheer, "cheer win celebrate happy arms up", "both up", dur=1.25),
    "fist_pump": m(fist_pump, "yes win celebrate success", "leading fist beside the head", dur=.9),
    "dance": m(dance, "dance happy party celebrate", "pumping in turn", dur=1.43),
    "shame": m(shame, "guilt shame sorry sad", "still at the sides"),
    "slump": m(slump, "sad defeated tired hopeless", "hanging", dur=4.),
    "cry": m(cry, "cry tears sad sob", "trailing fist at the cheek"),
    "hug_self": m(hug_self, "cold scared lonely shiver", "round the body"),
    "nervous": m(nervous, "nervous shy awkward embarrassed crush", "trailing hand on the neck"),
    "relief": m(relief, "relief breathe calm saved", "one hand on the chest"),
    "cower": m(cower, "terror scared hide protect fear", "beside the head as a shield"),
    "cruel_regret": m(cruel_regret, "cruel regret sorry argue", "leading hand half up", loop=False),
    # --- low to the ground
    "kneel": m(lambda t=0., d=1, who="BEN": kneel(d, who), "kneel down ground pray", "in front at .22 H"),
    "crouch": m(crouch, "crouch squat child ground look", "leading hand low forward"),
    "pick_up": m(pick_up, "pick up take grab ground bend", "leading hand to the floor at (.34, 0), t = .65", loop=False, dur=1.5),
    "curl": m(curl, "curl fear ball scream float", "on the head", air=True),
    # --- hands on things
    "phone_text": m(phone_text, "phone text read message scroll", "phone in the leading hand", prop="phone", post=pr_phone2),
    "phone_call": m(phone_call, "phone call talk ear", "phone at the ear, trailing hand", prop="phone", post=pr_phone2),
    "film_phone": m(film_phone, "phone film record video watch", "phone up in the leading hand", prop="phone", post=pr_phone),
    "stop_filming": m(stop_filming, "phone film stop lower sad", "phone sinks", loop=False, prop="phone", post=pr_phone),
    "eat": m(eat, "eat food snack hungry chew", "snack in the leading hand", dur=2.4, prop="a cookie", post=pr_snack, best=("OMAR",)),
    "drink": m(drink, "drink cup water coffee", "cup in the leading hand", dur=3., prop="a cup", post=pr_cup),
    "read": m(notebook, "read book notebook study look", "both on the open book at the chest", prop="an open notebook", post=lambda c, q: notebook_prop(c, q["r"], q["who"], q["d"], "read")),
    "show_page": m(lambda t=0., d=1, who="BEN": notebook(t, d, who, "show"), "show page paper letter note", "page in the leading hand", prop="a page", post=lambda c, q: notebook_prop(c, q["r"], q["who"], q["d"], "show", q.get("page") or "?")),
    "paint": m(paint, "paint draw art brush write wall", "brush at (.29, -.64), palette in the other", dur=1.82, prop="brush + palette", post=pr_brush, best=("MIA",)),
    "carry": m(carry, "carry box walk hold heavy", "on both sides of the box at the chest", travel=True, prop="a crate", post=lambda c, q: box_prop(c, q["r"], q["who"], q["d"])),
    "hold_box": m(lambda t=0., d=1, who="BEN": carry(t, d, who, False), "hold box stand wait", "on both sides of the box at the chest", prop="a crate", post=lambda c, q: box_prop(c, q["r"], q["who"], q["d"])),
    "carry_pile": m(carry_capes, "carry clothes laundry pile walk", "under the pile at the chest", travel=True, prop="folded cloths", post=pr_pile),
    "fold_cloth": m(fold_cape, "fold cloth laundry work", "on both corners at the chest", dur=2.4, prop="a red cloth", post=pr_cloth),
    "fold_paper": m(fold_boat, "fold paper boat craft gift", "together at the chest", dur=1.11, prop="a paper boat", post=lambda c, q: paper_boat_prop(c, q["r"], q["who"], q["d"], q["p"].get("_paper", 0.))),
    "shoebox": m(shoebox, "box memory open look sad gift", "on both sides of the box", prop="an open shoebox with a tiny cast", post=pr_shoebox),
    "look_in_hand": m(tiny_cast, "look small thing hand memory sad", "leading hand open under it", prop="a tiny arm cast", post=pr_tiny),
    "knock": m(knock, "knock door visit wait", "leading fist on the door at (.33, -.66)", dur=1.8),
    "open_door": m(open_door, "door open handle enter leave", "leading hand on the handle at (.32, -.45)", loop=False, dur=1.4),
    "reach_up": m(reach_up, "reach high shelf stretch toes", "leading hand at (.20, -.965)"),
    "push": m(push, "push heavy move wall", "both palms at .35 H", dur=.91),
    "pull": m(pull, "pull rope tug rescue drag", "both on the rope at (.22, -.55)", dur=.77),
    "lift_over": m(lift_over, "lift heavy strong overhead power", "both under the thing overhead", loop=False, dur=1.6, best=("TANK",)),
    "flex": m(flex, "flex strong muscles show off", "fists beside the head", best=("TANK",)),
    "hammer": m(hammer, "hammer build work nail repair", "hammer in the leading hand", dur=.714, prop="hammer + stump", pre=lambda c, q: stump_board(c, q["x"], q["floor"], q["H"], q["d"]), post=lambda c, q: hammer_prop(c, q["r"], q["who"], q["d"], q["p"])),
    "cone": m(cone, "loud speaker shout announce megaphone", "both on the cone", prop="a traffic cone", post=lambda c, q: cone_prop(c, q["r"], q["who"], q["d"])),
    "steer_oar": m(steer, "steer boat oar sail", "both on the oar at the chest", prop="an oar", post=lambda c, q: oar_prop(c, q["r"], q["who"], q["d"])),
    "make_fire": m(fire, "fire glasses camp survive kneel", "both on the glasses, low forward", prop="glasses, sun beam, tinder", post=lambda c, q: glasses_prop(c, q["r"], q["who"], q["d"], q["t"]), best=("OMAR",)),
    "measure": m(measure, "measure tape floor kneel", "leading hand on the tape on the floor", prop="a tape measure", post=pr_tape, best=("OMAR",)),
    "show_tape": m(show_tape, "measure tape show number", "tape between both hands", prop="a tape measure", post=pr_tape2, best=("OMAR",)),
    "wear_pack": m(kit_wear, "backpack walk kit carry", "thumbs under the straps", travel=True, prop="Omar's EMERGENCY KIT backpack", pre=pr_wear_pre, post=pr_wear_post, best=("OMAR",)),
    "pull_cart": m(kit_pull, "pull cart wheels suitcase kit walk", "trailing hand back on the handle", travel=True, prop="the kit on wheels", pre=pr_pull_pre, post=pr_pull_post, best=("OMAR",)),
    "push_cart": m(kit_push, "push cart fridge heavy kit walk", "both palms at .40 H", travel=True, prop="the fridge-size kit", pre=pr_push_pre, best=("OMAR",)),
    "pull_cord": m(pull_cord, "pull cord open start surprise", "both on the cord", loop=False, dur=1.8, prop="the big kit with a cord", pre=pr_cord_pre, post=pr_cord_post, best=("OMAR",)),
    "scanner": m(scanner, "scan search device detect hunt", "leading hand on the grip", prop="the scanner", post=pr_scanner, best=("VALE", "INSPECTOR")),
    "scanner_aim": m(scanner_aim, "scan aim device accuse hunt", "leading hand on the grip", prop="the scanner", post=pr_scanner, best=("VALE", "INSPECTOR")),
    "hide_breath": m(hold_breath, "hide breath quiet scared silent", "trailing hand over the mouth", prop="a clothes rack in front", post=pr_rack),
    # --- throwing and fighting
    "throw": m(throw, "throw ball toss sport", "trailing hand, release at t = .62", loop=False, dur=1.3, prop="a ball until the release", post=pr_ball),
    "toss": m(toss, "throw careless toss give", "leading hand, release at t = .6", dur=1.6),
    "catch": m(catch, "catch ball receive save", "both close at t = .45", loop=False, dur=1.2, prop="a ball after the catch", post=pr_ball),
    "punch": m(punch, "punch fight hit attack", "trailing fist, contact at t = .42", loop=False, dur=.95),
    "block": m(block, "block defend fight guard", "both up in front", loop=False, dur=.95),
    "shove": m(shove, "push shove fight bully", "both palms, contact at t = .42", loop=False, dur=.95, best=("TANK",)),
    "kick": m(kick, "kick ball football fight", "out for balance; near foot hits at t = .42", loop=False, dur=.95),
    "fireball": m(fireball, "fire throw power attack fail", "orb in the trailing hand", loop=False, dur=2.6, prop="a flame orb / a puff", post=pr_fire, best=("BLAZE",)),
    "stare_hands": m(stare_hands, "confused power gone hands smoke", "both in front, smoking", best=("BLAZE",)),
    "ice_panic": m(ice_panic, "panic scared hands power", "up beside the shoulders", best=("ICE",)),
    "magic_hand": m(strawberry, "magic power gentle wave spell", "leading hand circles at the chest", dur=1.43, prop="pink sparkles", post=pr_berry, best=("JUNE",)),
    "sneeze": m(sneeze, "sneeze wind sick allergy", "leading hand comes up", loop=False, dur=2., prop="a gust", post=pr_sneeze, best=("PIP",)),
    # --- sitting (need a seat)
    "sit": m(sit, "sit chair calm", "one on each knee", seat="chair"),
    "sit_talk": m(lambda t=0., d=1, who="BEN": dict(sit_crate(t, d, who, False)), "sit talk chair chat dialogue", "in the lap", seat="chair"),
    "sad_sit": m(sad_sit, "sit sad tired alone slump", "one on a knee, one on the seat", seat="chair", dur=4.),
    "table": m(table, "sit eat lunch table food cafeteria", "trailing hand on the table, sandwich in the other", seat="chair", dur=2.4, prop="table + lunch", post=pr_table),
    "table_talk": m(table_talk, "sit talk dinner table family dialogue", "one on the table, one gestures", seat="chair", prop="table + lunch", post=pr_table),
    "write": m(write, "write sit desk homework school letter", "pen in the leading hand on the table", seat="chair", dur=2.2, prop="table, paper, pencil", post=pr_write),
    "type": m(type_, "type computer laptop sit desk work", "both on the keys", seat="chair", prop="table + laptop", post=pr_laptop),
    "drive": m(drive, "drive car steer sit bus", "both on the wheel at (.28, -.48)", seat="chair", dur=1.67, prop="a steering wheel", post=pr_wheel),
    "row": m(row, "row boat oar sit sea", "both on the oar", seat="chair", dur=1.25, prop="an oar", post=lambda c, q: oar_prop(c, q["r"], q["who"], q["d"])),
    "sit_down": m(sit_down, "sit down chair change", "to the knees", loop=False, dur=1.1, seat="chair"),
    "stand_up": m(stand_up, "stand up rise get up chair change", "from the knees", loop=False, dur=1.1, seat="chair"),
    "sofa": m(sofa, "sit sofa talk front couch", "on the knees", seat="sofa"),
    "sad_sofa": m(sofa_sad, "sit sofa sad front lonely", "on the knees", seat="sofa", dur=4.),
    "sit_floor": m(sit_floor, "sit floor ground rest", "on the floor beside the hips", seat="floor"),
    # --- falling, lying, bed
    "fall_back": m(fall_back, "fall slip pushed trip land floor", "flung up, then on the floor", loop=False, dur=1.1, prop="dust", post=pr_dust, seat="floor"),
    "get_up": m(get_up, "get up rise floor stand recover", "push off", loop=False, dur=1.2),
    "jump": m(jump, "jump happy hop up", "swing up", loop=False, dur=1.15, air=True),
    "fall_land": m(fall_land, "fall sky drop land power gone", "flung up", loop=False, dur=2.2, travel=True, air=True, prop="dust", post=pr_dust, seat="floor"),
    "lie": m(lie, "bed lie awake sad think night", "on the quilt", seat="bed", dur=4.5),
    "sleep": m(sleep, "sleep bed night dream rest", "on the quilt", seat="bed", dur=4.5),
    "wake_up": m(wake_up, "wake bed nightmare sit up morning shock", "in front", seat="bed", loop=False, dur=1.3),
    # --- vehicles and climbing
    "bike": m(pedal, "bike ride pedal cycle", "on the handlebar", air=True, dur=1.1, prop="a bike fitted to the rider", pre=lambda c, q: bike_prop(c, q["x"], q["floor"], q["H"], q["who"], q["d"], q["p"].get("_pedal", 0.), "back"), post=lambda c, q: bike_prop(c, q["x"], q["floor"], q["H"], q["who"], q["d"], q["p"].get("_pedal", 0.), "front")),
    "climb": m(climb, "climb ladder up wall", "on the rungs at .27 H", air=True, dur=1.43, travel=True, prop="a ladder", pre=lambda c, q: ladder(c, q["x"] + q["d"] * LADDER_X * q["H"], q["floor0"], q["H"], 2.2 + q["p"].get("_climb", 0.), d=q["d"])),
    "zipline": m(zipline, "hang zipline bar slide scream", "both on the bar 1.10 H up", air=True, prop="cable + bar", pre=pr_zip_pre, post=pr_zip_post),
    "raft": m(raft, "raft boat balance stand sea surf", "out for balance", prop="a raft", pre=lambda c, q: raft_prop(c, q["x"], q["floor"], q["H"], "back"), post=lambda c, q: raft_prop(c, q["x"], q["floor"], q["H"], "front")),
    "swim": m(swim, "swim water sea crawl", "reach forward and sweep together", air=True, travel=True, dur=1.25),
    # --- flying
    "levitate": m(levitate, "float rise fly power first time", "out at the sides", air=True, dur=2.),
    "hover": m(hover, "fly float hover hero power", "a little out", air=True),
    "hover_low": m(hover_low, "fly float listen sad low", "one on the chest", air=True),
    "hover_teach": m(hover_teach, "fly float teacher book talk", "book in the leading hand", air=True, prop="a book", post=pr_book, best=("TEACHER",)),
    "cruise": m(cruise, "fly fast hero cape sky", "one fist forward", air=True, travel=True, dur=1., best=("ROSIE",)),
    "fly_up": m(fly_up, "fly up rise launch hero sky", "one fist up", air=True, travel=True, dur=1., best=("ROSIE",)),
    "dive": m(dive, "fly dive down fast rescue", "both fists forward", air=True, travel=True, dur=.8, best=("ROSIE",)),
    "loop": m(loop, "fly loop circle trick happy", "one fist forward", air=True, travel=True, dur=LOOP_T, best=("ROSIE",)),
    "tumble": m(tumble, "spin weightless thrown space fall", "spread", air=True, dur=4.5),
}
del m
PAIRS = {}                                                  # filled by la_acting: two- and three-person actions


def _pairs():
    import la_acting                                         # noqa: F401  (registers PAIRS)
    return PAIRS


def find(words="", loop=None, seat=None, pairs=True):
    """names of moves whose name/tags match, best first: find("sad sit") -> ["sad_sit", "sad_sofa", ...]; [] = nothing fits."""
    ws = words.lower().replace("_", " ").split()
    out = []
    for name, mv in list(MOVES.items()) + (list(_pairs().items()) if pairs else []):
        if loop is not None and mv.loop != loop or seat is not None and mv.seat != seat:
            continue
        nm, tg = name.split("_"), mv.tags.split()
        sc = sum(3 * (w in nm) + 2 * (w in tg) + (w not in nm and w not in tg and any(len(w) > 2 and x.startswith(w[:4]) and len(x) > 2 for x in nm + tg)) for w in ws)
        hit = sum(any(w == x or len(w) > 3 and x.startswith(w[:4]) for x in nm + tg) for w in ws)
        if not ws or hit:
            out.append((-hit, -sc, len(out), name))
    import la_status
    return la_status.keep(lambda n: "move" if n in MOVES else "pair", [n for *_, n in sorted(out)])      # broken never, weak last


ARM, BONE = .322, .168                                       # longest shoulder-hand distance / arm segment (H)


def fit(p, who):
    """No stretched arms: a reach longer than the arm of THIS build is pulled back along its own line, an explicit elbow
    is put where both bones have their length. p["_long"] = arms kept nearly straight (a free arm held out behind)."""
    if not p.get("reach"):
        return p
    r = probe(who, 0., 0., {k: v for k, v in p.items() if k not in ("_rot", "smoke", "puff", "soot", "cast", "band")}, 0., 1.)
    H = r["h"]
    root, hip = p.get("root_x", 0.), r["hip"][1] / H
    p = dict(p, reach=dict(p["reach"]))
    sh = {}
    for i, lab in enumerate("lr"):
        a = min(r["arms"], key=lambda q: math.dist(q[2], r["hands"][lab]))
        sh[lab] = a[0][0] / H, a[0][1] / H
    for lab, q in p["reach"].items():
        (sx, sy), L = sh[lab], math.dist(sh[lab], q)
        want = .307 if lab in p.get("_long", ()) else min(L, ARM)
        if L > 1e-6 and abs(want - L) > 1e-6:
            q = p["reach"][lab] = (sx + (q[0] - sx) * want / L, sy + (q[1] - sy) * want / L)
        if lab in p.get("_long", ()):                        # a soft natural bend: the forearm turns toward the face side
            f = math.copysign(1, math.sin(p["motion_yaw"]))
            ux, uy = (q[0] - sx) / want, (q[1] - sy) / want
            p["elbows"] = {**p.get("elbows", {}), lab: (sx + ux * want / 2 - f * .02 * uy, sy + uy * want / 2 + f * .02 * ux)}
            continue
        el = (p.get("elbows") or {}).get(lab)
        if el and max(math.dist(el, sh[lab]), math.dist(el, q)) > BONE:
            L = max(math.dist(sh[lab], q), 1e-6)
            b = max(.157, L * .51)
            ux, uy = (q[0] - sx) / L, (q[1] - sy) / L
            side = math.copysign(1, (el[0] - sx) * -uy + (el[1] - sy) * ux)
            h = math.sqrt(max(0., b * b - L * L / 4))
            p["elbows"] = {**p["elbows"], lab: (sx + ux * L / 2 - side * uy * h, sy + uy * L / 2 + side * ux * h)}
    return p


def pose(name, t=0., d=1, who="BEN", **kw):
    mv = MOVES[name]
    if d not in (1, -1):
        raise ValueError("d is the facing: +1 (right) or -1 (left)")
    return fit(mv.fn(t, d=d, who=who, **kw), who)


def seated_at(name, who, seat_x, seat_top_y, d=1, scale=1.):
    """(x, floor) that puts the hips of a sitting move on a seat of the set: seat centre x, y of the seat top in px."""
    mv, H = MOVES[name], K.height(who, scale)
    if mv.seat == "sofa":
        return seat_x, seat_top_y + SOFA_SEAT(who) * H
    if mv.seat in ("bed", "floor"):
        return seat_x, seat_top_y
    return seat_x + d * .07 * H, seat_top_y + seat_top(who) * H


def draw(c, name, who, x=0., floor=0., t=0., d=1, scale=1., props=False, seat=None, p=None, over=None, travel=None, stage=0,
         length=3., page=None, wear=None, outfit=None, **kw):
    """Draw one move; returns the rig + dict(x, floor, move, seat=(x0, x1, top), release/grip).
    props   False: only the person (default). True: also the thing in the hands and the seat.
    seat    (x, top_y): hips ON that seat of the plate. A sitting move with props=False needs it (or seat="fitted" when the
            set really has a seat of rig height under `x`).
    over    dict of pose changes (emo, mouth, look ...) or fn(pose) -> dict. travel=False keeps x (the camera moves).
    wear    dict for la_cast (cape, hat, pack ...), outfit = la_cast.OUTFITS name."""
    mv = MOVES[name]
    p = dict(p if p is not None else pose(name, t, d, who, **kw))
    if over:
        p.update(over(p) if callable(over) else over)
    if mv.seat in ("chair", "sofa", "bed") and not props and seat is None:
        raise ValueError(f"{name}: {who} would sit on nothing. Pass seat=(x, seat_top_y) of the set, or props=True")
    H, rise = K.height(who, scale), 0.
    if isinstance(seat, (tuple, list)):
        x, floor = seated_at(name, who, seat[0], seat[1], d, scale)
        low = (getattr(seat, "floor", floor) - floor) / H         # short legs on a seat of the set (A.on_seat knows its floor line): the soles go
        if low > .12:
            p["no_shadow"] = True                                     # dangling feet: no shadow on the front of the bed
        if mv.seat == "chair" and .004 < low < .09:               # down to the real floor, the shins take most of it, the hips sink a little
            floor += low * H
            up = rise = low * .75
            p["root_y"] = p.get("root_y", 0.) - up
            if p.get("reach"):
                p["reach"] = {k: (v[0], v[1] - up) for k, v in p["reach"].items()}
    x0, fl = x, floor
    if mv.travel if travel is None else travel:
        x = x + H * p.get("travel", 0.)
        ox, oy = p.get("_off", (0., 0.))
        x, fl = x + H * ox, floor + H * oy - H * p.get("_climb", 0.)
    elif p.get("_off"):
        fl = floor + H * (p["_off"][1] if not mv.travel else 0.)
    q = dict(name=name, who=who, x=x, floor=fl, floor0=floor, bed_y=floor, H=H, d=d, t=t, p=p, m=ppm(scale), stage=stage, length=length, page=page)
    if name == "fall_land":
        p["_cape_floor"] = floor
    span = None
    if mv.seat == "sofa":
        top = SOFA_SEAT(who)
        if props:
            sofa_prop(c, x, floor, H, "back", seat=top)
        span = (x - .5 * H, x + .5 * H, floor - top * H)
    elif mv.seat == "chair":
        top = seat_top(who)
        if props:
            bench(c, x - d * .07 * H, floor, H, .40, top)
        span = (x - d * .07 * H - .2 * H, x - d * .07 * H + .2 * H, floor - (top + rise) * H)
    elif mv.seat == "bed":
        span = (x - .74 * H, x + .74 * H, floor)
        if props:
            q["r0"] = probe(who, x, fl, p, t, scale)
            pr_bed(c, q)
    if span:
        mq = K._mq()
        if mq is not None and hasattr(mq, "seat"):
            mq.seat(c, *span)
    if mv.pre and props:
        q["r0"] = probe(who, x, fl, p, t, scale)
        mv.pre(c, q)
    if (wear or {}).get("view") == "back" and mv.seat == "sofa" and "_away" not in p:      # a sitter from behind: legs under the table, hands before him
        hy = SOFA_SEAT(who)
        p.update(_away=True, arms_back=True, ankles={k: (v[0] * .9, v[1] - .022) for k, v in p.get("ankles", {}).items()},
                 reach={"l": (-.10, -(hy + .17)), "r": (.10, -(hy + .17))})
    r = q["r"] = dict(K.draw(c, who, x, fl, p, t, scale, outfit=outfit, **(wear or {})), floor=floor, x=x, move=name, seat=span, d=d, pose=p)
    if mv.post and props:
        mv.post(c, q)
    if props and mv.seat == "bed":
        pr_quilt(c, q)
    if mv.seat == "sofa" and props:
        sofa_prop(c, x, floor, H, "front", seat=SOFA_SEAT(who))
    return r


# ------------------------------------------------------------------ tools for contact
def probe(who, x, floor, p, t, scale):
    """the rig without drawing (and without motion QA seeing a second figure)."""
    mq = K._mq()
    rec = getattr(mq, "_rec", None) if mq else None
    if rec is not None:
        mq._rec = None
    hair, face, K._draw_hair, K._anime_face = K._draw_hair, K._anime_face, _nothing, _nothing      # geometry only: 4x faster
    try:
        c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 2, 2))
        c.rectangle(0, 0, 0, 0); c.clip()
        return K.draw(c, who, x, floor, dict(p, _cape=False), t, scale)
    finally:
        K._draw_hair, K._anime_face = hair, face
        if rec is not None:
            mq._rec = rec


def _nothing(*_, **__):
    return None


FACE_OK = {"cry", "facepalm", "phone_call", "hide_breath", "whisper"}      # a hand at the face is the move itself


def rig_issues(r, p=None, face_ok=False):
    """what the owner would call an error on ONE figure, as a list of words ([] = clean). Same rules and thresholds as
    ifn/motionqa (copied, so that it also runs without a film): elbows, stretched arms, own arm across the face, both
    hands low in front, feet off the floor, cape standing up."""
    p = p if p is not None else r.get("pose") or {}
    H, (hx, hy, R), out = r["h"], r["head"], []
    face = math.sin(r["yaw"])
    arms = r["arms"]
    mid = [(arms[0][0][i] + arms[1][0][i]) / 2 for i in (0, 1)]
    dx, dy = r["hip"][0] - mid[0], r["hip"][1] - mid[1]
    dl = math.hypot(dx, dy) or 1.
    cx, sy, f = dy / dl, dx / dl, math.copysign(1, face)
    tilt = abs(math.degrees(math.atan2(dx, dy)))
    for i, (sh, el, wr, front_) in enumerate(arms):
        ux, uy, vx, vy = el[0] - sh[0], el[1] - sh[1], wr[0] - el[0], wr[1] - el[1]
        lu, lv = math.hypot(ux, uy), math.hypot(vx, vy)
        if max(lu, lv) > .176 * H or math.dist(sh, wr) > .335 * H:
            out.append(f"RUBBER_ARM {max(lu, lv) / H:.2f}")
        if min(lu, lv) > .03 * H and not p.get("_mq_back"):
            ang = math.degrees(math.atan2(ux * vy - uy * vx, ux * vx + uy * vy))
            if abs(face) > .25:
                a_, b_ = ux * cx - uy * sy, ux * sy + uy * cx
                th = math.degrees(math.atan2(a_ * f, b_))
                if -f * ang < -12:
                    out.append(f"ELBOW_BACKWARD {-f * ang:.0f}")
                elif -155 < th < -80 and b_ < 0:
                    out.append(f"ARM_THROWN_BACK {th:.0f}")
                elif -f * ang > 155:
                    out.append("ELBOW_FOLDED")
                if tilt < 40 and wr[1] > hy:                 # autoqa: elbow toward the face side / pointing up
                    wx, wy = wr[0] - sh[0], wr[1] - sh[1]
                    L = math.hypot(wx, wy) or 1.
                    pr = (ux * wx + uy * wy) / L
                    bx, by = ux - pr * wx / L, uy - pr * wy / L
                    bm = math.hypot(bx, by)
                    if bm > .03 * H and (bx * f > .6 * bm and by < .2 * bm or by < -.6 * bm and wr[1] > sh[1] - .05 * H):
                        out.append("ELBOW")
            else:
                sd = 1 if sh[0] >= arms[1 - i][0][0] else -1
                if abs(ang) > 155 or wr[1] > sh[1] and (el[0] - sh[0]) * sd < -.05 * H and (el[0] - wr[0]) * sd < -.05 * H:
                    out.append("ELBOW_INWARD")
        if front_ and not face_ok:
            L = vx * vx + vy * vy
            s_ = ((hx - el[0]) * vx + (hy - el[1]) * vy) / L if L > 1e-9 else 0
            if .15 < s_ < .85 and math.hypot(hx - el[0] - s_ * vx, hy - el[1] - s_ * vy) < .6 * R:
                out.append("FACE_COVER")
    a, b = ((q[0] - r["x"], q[1] - r["floor"]) for q in r["hands"].values())
    sit = p.get("sit") or p.get("seat_contact", 0) >= .5
    if not sit and not p.get("_holding") and tilt < 40 and abs(p.get("root_y", 0.)) < .05 and abs(a[0] - b[0]) < .13 * H \
            and all(-.47 * H < q[1] < -.22 * H and abs(q[0]) < .16 * H for q in (a, b)):
        out.append("HANDS_LOW")
    if not (p.get("_mq_air") or 0 <= (p.get("_impact") or -1) < .3 or p.get("_rot") or p.get("_bed")):
        low = max(q[1] for q in r["ankles"].values()) - r["floor"]
        if abs(low / H + SOLE) > .02:
            out.append(f"FEET_OFF_FLOOR {low / H + SOLE:+.3f}")
    return sorted(set(out))


def arm_of(r, lab):
    """(shoulder, elbow, wrist) of arm 'l' / 'r' of a rig."""
    return next(a for a in r["arms"] if math.dist(a[2], r["hands"][lab]) < 1e-3)[:3]


def redraw_arm(c, who, r, lab):
    """draw one arm of a finished figure again, on top (over a quilt, a partner's shoulder ...)."""
    s = K.spec(who, r.get("outfit"), **(r.get("wear") or {}))
    ch, b = s["_ch"], s["body"]
    if s.get("sleeve"):
        ch = K.copy.copy(ch)
        ch.top = C(s["sleeve"])
    sh, el, wr = arm_of(r, lab)
    H = r["h"]
    n = lambda q: (q[0] / H, q[1] / H)
    c.save(); c.scale(H, H)
    if who == "BEN":
        K._ben_sleeve(c, ch, n(sh), n(el), n(wr), b["arm_thick"], True)
    else:
        I._sleeve(c, ch, n(sh), n(el), I._between(n(wr), n(el), .11), b["arm_thick"] / .075, .004, True)
    I._mitten(c, ch, *n(wr), K.hand_size(who), 0)
    c.restore()


def redraw_leg(c, who, r, lab, f, hip=None):
    """draw one leg of a finished figure again, on top (a child's leg round the waist of its carrier). f = signed facing."""
    s = K.spec(who, r.get("outfit"), **(r.get("wear") or {}))
    H = r["h"]
    foot = r["ankles"][lab]
    n = lambda q: ((q[0] - foot[0]) / H, (q[1] - foot[1]) / H)
    c.save(); c.translate(*foot); c.scale(H, H)
    K._leg_shape(c, s["body"]["leg_thick"], s["_ch"], n(hip or r["hip"]), n(r["knees"][lab]), (0, 0), 1, .004, f, shade=0.)
    c.restore()
