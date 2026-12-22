"""Island acting library (isK, 2026-12-21) — every move the script needs, on both facings, for the is_cast rig.

Built on the house acting library (ifn/acting.py) and the loser move clips (loser/lo_moves.py walk/run), with the
island cast (is_cast: anime head, own builds). Units: fractions of the character's standing height Hs from its floor
point, y negative = up (head centre -.85, shoulders -.665, chest -.55, belly -.45, hips -.36, knees ~-.20).
d = facing: +1 screen right, -1 screen left. t = seconds (loops), k = 0..1 (one-shots).

    import is_moves as M
    p   = M.pose("think", t, d=1, who="BEN")                    # a pose dict for is_cast.draw
    rig = M.draw(c, "carry", "TANK", x, floor, t, d=-1, scale=s) # pose + its props, returns the rig (+ rig["move"])
    M.MOVES                                                       # name -> Move(fn, props, kind, air, seat, ...)

Rules kept in every move (owner error lists): elbows bend the natural way on both facings (the reach IK picks the
bend side from the facing), the arm on the leading side stays on the leading side when the facing flips, no two hands
together low in front of the groin (hands meet only at chest height or forward on an object), a sitter keeps the
standing torso (only root_y drops the whole body) and sits on a seat fitted to the rig's own knee height, feet
planted on the floor / pedals / rungs, hands ON the props they hold.
"""
import math
from functools import lru_cache

import cairo
import is_cast as K

I = K.I
C, clamp, ease = I.C, I.clamp, I.ease
TAU = math.tau
SOLE = .0385
INK = K.INK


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
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 4, 4)
    c = cairo.Context(sf)
    r = K.draw(c, who, 0., 0., dict(motion_yaw=0.), 0.)
    h = r["h"]
    knee = -r["knees"]["l"][1] / h
    ank = -r["ankles"]["l"][1] / h
    shin = knee - ank
    hip = .36                                         # ifnlib: the hip line is always .36 Hs above the root
    hx, hy, hr = r["head"]
    return dict(knee=knee, ankle=ank, shin=shin, hip=hip, thigh=hip - knee, head_y=hy / h, head_r=hr / h)


def front(who, x):
    """forward reach |x| pushed past a big belly (a far-side hand in front of the belly is drawn behind the torso)."""
    return x + .14 * max(0., body(who)["belly"] - .2)


def seat_top(who):
    """seat height (fraction of Hs) that fits this rig sitting with the shins upright: the owner's seated rule —
    hips ON the seat, feet ON the floor, standing torso length."""
    return legs(who)["knee"] - .035


# ------------------------------------------------------------------ locomotion (loser/lo_moves ported to builds)
WALK_YAW, WALK_ARM = .80, .50


def walk(t, d=1, who="BEN", speed=1., emo="neutral"):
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


def run(t, d=1, who="BEN", speed=1., emo="focused", sprint=False):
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
                                                (.63, (.052, -.286 if sprint else -.218)), (.82, (.236, -.179)),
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


# ------------------------------------------------------------------ single poses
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
    """acting.kneel (both knees down, shins flat behind)."""
    p = _base(d, .55, emo=emo, root_y=.17, lean=d * .05, look=(.6 * d, .35))
    p["ankles"] = {"l": (-d * .17, -.02), "r": (-d * .12, -.02)}
    p["reach"] = hands or {"l": (d * .06, -.22), "r": (d * .12, -.22)}
    return p


def fire(t=0., d=1, who="OMAR"):
    """kneel to make fire: both hands hold the glasses out forward over the tinder, tilting them to focus the sun.
    The hands are forward (x ≥ .25) at the kneeling chest line, never in the lap."""
    w = .008 * math.sin(TAU * .7 * t)
    a, bk = lead(d)
    p = kneel(d, who, "focused", {a: (d * (.31 + w), -.31), bk: (d * (.19 + w), -.315)})
    p.update(lean=d * .22, look=(.6 * d, .9), fx={"sweat"} if who == "OMAR" else set())
    return p


def carry(t=0., d=1, who="BEN", walking=True, speed=.8):
    """carry a box/crate at chest height with both hands on its sides; walks (with travel) unless walking=False."""
    p = walk(t, d, who, speed, "focused") if walking else _base(d, .9, emo="focused")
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


ZIP_DROP = 1.10                    # bar height above the floor point, in Hs


def sit_crate(t=0., d=1, who="PARK", splint=True):
    """Ms. Park on a crate, splinted ankle stretched forward, hands on the crate edge / lap, talking."""
    p = sit(t, d, who, emo="smile", hands="lap", leg_out=1. if splint else 0.)
    p.update(mouth=.3 + .3 * math.sin(TAU * 3.1 * t) ** 2, _splint=splint)
    return p


def sit_chair(t=0., d=1, who="KAI"):
    """Kai on his carved chair: upright, forearms on the armrests, a slow nod."""
    p = sit(t, d, who, emo="smile", hands="knees")
    nod = .5 + .5 * math.sin(TAU * .4 * t)
    a, bk = lead(d)
    kx = legs(who)["thigh"] * .92 * abs(math.sin(.62))
    ky = -(seat_top(who) + .035)
    p["reach"] = {a: (d * (kx * .62), ky - .07), bk: (d * (kx * .62 - .10), ky - .07)}
    p.update(look=(.6 * d, .1 + .1 * nod), mouth=.2 * nod)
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
                 reach={a: (d * (.27 + .03 * sw), -.56), bk: (d * (.06 + .03 * sw), -.58)},
                 look=(.85 * d, -.05), _oar=sw, mouth=.2)


def row(t=0., d=1, who="BEN"):
    """row seated on a boat bench: both hands on one oar, pulling from forward-low to the chest."""
    u = (t * .8) % 1
    k = kf(u, [(0, 0.), (.55, 1.), (1, 0.)], ease)
    a, bk = lead(d)
    p = sit(t, d, who, emo="focused", hands={a: (d * (.33 - .22 * k), -.44 + .06 * k),
                                              bk: (d * (.22 - .22 * k), -.46 + .06 * k)})
    p.update(lean=d * (.18 - .26 * k), _row=k)
    return p


def bail(t=0., d=1, who="KAI", rate=.9):
    """bail water with a chair held upside-down by two legs: scoop forward-down, swing up and throw over the side."""
    a, bk = lead(d)
    u = (t * rate) % 1
    k = kf(u, [(0, 0.), (.40, 0.), (.75, 1.), (1, 0.)])           # 0 = scoop low forward, 1 = thrown up-forward
    p = _base(d, .80, emo="focused", root_y=.06 * (1 - k), lean=d * (.30 - .28 * k), look=(.7 * d, .6 - 1.0 * k),
              mouth=.3 * k, fx={"sweat"})
    p["reach"] = {a: (d * (.32 + .04 * k), -.30 - .48 * k), bk: (d * (.20 + .06 * k), -.33 - .46 * k)}
    p["ankles"] = {k_: (v[0] + d * .01, v[1]) for k_, v in I._rest_ankles(p["motion_yaw"]).items()}
    p["_bail"] = k
    return p


def fold_boat(t=0., d=1, who="ROSIE", k=None):
    """fold a paper boat: both hands together at CHEST height (never low), small alternating folds, looking down."""
    u = (t * .9) % 1 if k is None else k
    a, bk = lead(d)
    f = math.sin(TAU * u)
    return _base(d, .30, emo="smile", reach={a: (d * (.19 + .015 * f), -.575 + .012 * f),
                                            bk: (d * (.06 - .015 * f), -.57 - .012 * f)},
                 look=(.35 * d, .75), elbow={a: -d, bk: -d}, _paper=u)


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


THINK_ELBOW = -1
LADDER_STEP = .19                 # rung spacing (Hs)
LADDER_X = .27                    # rail line in front of the climber (Hs)


def raft(t=0., d=1, who="BEN", sea=1.):
    """stand on a raft riding the swell: knees soft, arms out a little for balance, the raft + rider bob together
    (raft_bob gives the shared offset)."""
    a, bk = lead(d)
    sw = math.sin(TAU * .45 * t)
    p = _base(d, .35, emo="focused", lean=d * .03 * sw * sea, root_y=.012,
              reach={a: (d * (.25 + .02 * sw), -.43), bk: (-d * (.20 - .02 * sw), -.44)}, look=(.8 * d, -.05))
    p["ankles"] = {k_: (v[0] * 1.6, v[1]) for k_, v in I._rest_ankles(p["motion_yaw"]).items()}
    return p


def wave(t=0., d=1, who="BEN"):
    """wave from a ship's rail: the leading arm high, the hand waving, the other hand on the rail."""
    a, bk = lead(d)
    w = math.sin(TAU * 2.2 * t)
    return _base(d, .22, emo="happy", mouth=.7, reach={a: (d * (.27 + .06 * w), -1.02 + .02 * abs(w)),
                                                       bk: (-d * .18, -.50)}, look=(.4 * d, -.3))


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


def SOFA_SEAT(who):
    """front-view seat height (fraction of Hs) for this rig: shin + sole + the foreshortened thigh."""
    L_ = legs(who)
    return L_["knee"] + .035 * .0 - .01


def crown_pose(t=0., d=1, who="BEN"):
    """Ben wearing the steering-wheel crown: a proud, slightly embarrassed smile, hands on the hips."""
    a, bk = lead(d)
    return _base(d, .25, emo="smile", mouth=.25, reach={a: (d * .19, -.40), bk: (-d * .17, -.41)},
                 elbow={a: d, bk: -d}, look=(.3 * d, -.05), fx={"blush"} if who != "BEN" else set(), _crown=True)


def hug_pair(xa, xb, floor, Ha, Hb, k=1.):
    """hug between two characters of any height (acting.hug_pair at k=1 = the embrace). The two stand at the hug
    distance the whole time (feet never slide); k 0..1 only closes the arms from relaxed to the wrap and leans in.
    xa/xb = where they would stand apart; returns (ax, pose_a), (bx, pose_b) with the FINAL hug positions."""
    import acting as A
    (ax, fa), (bx, fb) = A.hug_pair(xa, xb, floor, Ha, Hb, 1.)
    u = ease(clamp(k))
    out = []
    for x_, fp, dd in ((ax, fa, 1 if xb > xa else -1), (bx, fb, -1 if xb > xa else 1)):
        p = dict(fp)
        rest = _hands_side(dd)
        p["reach"] = {lab: lerp(rest[lab], fp["reach"][lab], u) for lab in ("l", "r")}
        p["lean"] = fp.get("lean", 0.) * u
        p["root_y"] = fp.get("root_y", 0.) * u
        p["emo"] = "happy" if k > .6 else "smile"
        p["blink"] = .0
        p["book"] = False                                 # Mia's sketchbook would hang behind the partner's back
        out.append((x_, p))
    return out[0], out[1]


def expression(name):
    """face presets: smile_talk, sparkle, shock, sweat, blush (girls), angry, cry, happy."""
    return {"smile_talk": dict(emo="smile", mouth=.5), "sparkle": dict(emo="smile", mouth=.7, fx={"sparkle"}),
            "shock": dict(emo="shock", mouth=.6, fx={"shockwhite", "sweat"}),
            "sweat": dict(emo="neutral", fx={"sweat"}), "blush": dict(emo="blush", fx={"blush"}),
            "angry": dict(emo="angry", mouth=.35), "cry": dict(emo="cry", mouth=.4),
            "happy": dict(emo="happy", mouth=.8)}[name]


# ------------------------------------------------------------------ prop geometry fitted to the rig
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


def _rgb(c, col, a=1.):
    c.set_source_rgba(*(C(col) if isinstance(col, str) else col), a)


def _line(c, pts, col, w, a=1.):
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    _rgb(c, col, a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke()


def _box(c, x, y, w, h, fill, line=INK, lw=2., r=0.):
    I.rrect(c, x, y, w, h, r) if r else c.rectangle(x, y, w, h)
    _rgb(c, fill); c.fill_preserve(); _rgb(c, line); c.set_line_width(lw); c.stroke()


def _wood(c, x, y, w, h, col="b07a45", lw=2., grain=3):
    _box(c, x, y, w, h, col, I.dark(C(col), .55), lw, min(w, h) * .12)
    for j in range(grain):
        yy = y + h * (j + 1) / (grain + 1)
        _line(c, [(x + w * .08, yy), (x + w * .92, yy + h * .03)], I.dark(C(col), .3), lw * .5, .6)


def crate(c, x, floor, H, w=.42, h=None, col="b07a45"):
    """a wooden crate (seat): x = centre, top at h·Hs."""
    h = h or .2
    x0, y0, W_, H_ = x - w * H / 2, floor - h * H, w * H, h * H
    _wood(c, x0, y0, W_, H_, col, max(1.5, H * .006), 3)
    _line(c, [(x0 + W_ * .05, y0 + H_ * .1), (x0 + W_ * .95, y0 + H_ * .9)], I.dark(C(col), .35), max(1.2, H * .006))
    _line(c, [(x0, y0 + 1), (x0 + W_, y0 + 1)], I.mix(C(col), C("ffffff"), .3), max(1., H * .004))


def log_seat(c, x, floor, H, w=.55, h=None):
    """a fallen log lying across the frame (bark side + one cut end), top at h·Hs."""
    h = h or .2
    lw = max(1.5, H * .006)
    x0, x1 = x - w * H / 2, x + w * H / 2
    I.rrect(c, x0, floor - h * H, x1 - x0, h * H, h * H * .45)
    _rgb(c, "7a4e2c"); c.fill_preserve(); _rgb(c, "3e2514"); c.set_line_width(lw); c.stroke()
    for j in range(4):
        yy = floor - h * H * (.22 + .2 * j)
        _line(c, [(x0 + h * H * .3, yy), (x1 - h * H * .2, yy + (1 if j % 2 else -1) * h * H * .04)], "5a3820", lw * .8, .7)
    I.ell(c, x1 - h * H * .12, floor - h * H / 2, h * H * .22, h * H * .48)
    _rgb(c, "d9b27a"); c.fill_preserve(); _rgb(c, "3e2514"); c.stroke()
    for rr in (.3, .6):
        I.ell(c, x1 - h * H * .12, floor - h * H / 2, h * H * .22 * rr, h * H * .48 * rr); _rgb(c, "a87d4a"); c.set_line_width(lw * .6); c.stroke()


def carved_chair(c, x, floor, H, d=1, seat=None, back=True):
    """Kai's carved chair (3/4, its back behind the sitter): carved wavy crest, spindles, seat at seat·Hs."""
    s = seat or .2
    col, dk = C("9b6a3c"), C("5a3a1e")
    lw = max(1.5, H * .006)
    bx = x - d * .10 * H                                  # back post line just behind the sitter's back
    sx0, sx1 = (x - .17 * H, x + .10 * H) if d > 0 else (x - .10 * H, x + .17 * H)
    if back:
        for k_ in (-1, 1):
            _line(c, [(bx + k_ * .09 * H, floor), (bx + k_ * .09 * H, floor - (s + .52) * H)], dk, lw * 4.2)
            _line(c, [(bx + k_ * .09 * H, floor), (bx + k_ * .09 * H, floor - (s + .52) * H)], col, lw * 2.6)
        for j in range(4):
            xx = bx - .06 * H + j * .04 * H
            _line(c, [(xx, floor - s * H), (xx, floor - (s + .42) * H)], dk, lw * 2.2)
            _line(c, [(xx, floor - s * H), (xx, floor - (s + .42) * H)], col, lw * 1.2)
        c.new_path()
        c.move_to(bx - .12 * H, floor - (s + .44) * H)
        for j in range(9):
            xx = bx - .12 * H + j * .03 * H
            c.line_to(xx, floor - (s + .50 + .035 * (1 if j % 2 else 0)) * H)
        c.line_to(bx + .12 * H, floor - (s + .44) * H); c.close_path()
        _rgb(c, col); c.fill_preserve(); _rgb(c, dk); c.set_line_width(lw); c.stroke()
        I.ell(c, bx, floor - (s + .48) * H, .025 * H, .02 * H); _rgb(c, "e8b04a"); c.fill()   # carved sun
    for xx in (sx0 + .02 * H, sx1 - .02 * H):
        _line(c, [(xx, floor - s * H), (xx, floor)], dk, lw * 3.4)
        _line(c, [(xx, floor - s * H), (xx, floor)], col, lw * 2)
    _box(c, sx0, floor - (s + .02) * H, sx1 - sx0, .045 * H, col, dk, lw, .01 * H)
    for k_ in range(3):
        _line(c, [(sx0 + .02 * H + k_ * .1 * H, floor - (s - .01) * H), (sx0 + .06 * H + k_ * .1 * H, floor - (s - .03) * H)],
              dk, lw * .6, .6)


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


def ship_rail(c, x, floor, H, w=1.2):
    """white ship rail in front of the waver (top at .48 Hs)."""
    lw = max(1.5, H * .006)
    x0, x1 = x - w * H / 2, x + w * H / 2
    _box(c, x0, floor - .10 * H, x1 - x0, .12 * H, "f4f6f8", "8a929c", lw)
    for yy in (.48, .30):
        _line(c, [(x0, floor - yy * H), (x1, floor - yy * H)], "8a929c", lw * 3)
        _line(c, [(x0, floor - yy * H - lw * .3), (x1, floor - yy * H - lw * .3)], "ffffff", lw * 1.6)
    for k_ in range(6):
        xx = x0 + k_ * (x1 - x0) / 5
        _line(c, [(xx, floor - .48 * H), (xx, floor - .10 * H)], "8a929c", lw * 2.2)


def stump_board(c, x, floor, H, d=1):
    """a stump with a plank on it (hammer target), plank top at .385 Hs."""
    lw = max(1.5, H * .006)
    sx = x + d * .38 * H
    _box(c, sx - .09 * H, floor - .38 * H, .18 * H, .38 * H, "8a5a33", "4a2e18", lw, .02 * H)
    I.ell(c, sx, floor - .38 * H, .09 * H, .025 * H); _rgb(c, "c89a62"); c.fill_preserve(); _rgb(c, "4a2e18"); c.stroke()
    _wood(c, sx - .22 * H, floor - .415 * H, .44 * H, .035 * H, "c7924f", lw, 1)


def _hand(c, who, r, lab):
    hx, hy = r["hands"][lab]
    I._mitten(c, K.ch_for(who), hx, hy, r["h"], 0)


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
    dirx, diry = -d * .80, .60
    blade = (bx + dirx * .55 * H, by + diry * .55 * H)
    _line(c, [top, blade], "5a3a1e", .03 * H)
    _line(c, [top, blade], "b5834c", .018 * H)
    c.save(); c.translate(*blade); c.rotate(math.atan2(diry, dirx))
    _box(c, -.02 * H, -.045 * H, .2 * H, .09 * H, "b5834c", "5a3a1e", max(1., H * .004), .03 * H)
    c.restore()
    _hand(c, who, r, a); _hand(c, who, r, bk)


def chair_bail_prop(c, r, who, d, k):
    """Kai's carved chair held upside-down by two legs; water pours out at the top of the swing."""
    a, bk = lead(d)
    H = r["h"]
    (ax, ay), (bx, by) = r["hands"][a], r["hands"][bk]
    cx, cy = (ax + bx) / 2, (ay + by) / 2
    ang = d * (-.2 - 1.2 * k)
    c.save(); c.translate(cx, cy); c.rotate(ang)
    lw = max(1.5, H * .006)
    col, dk = C("9b6a3c"), C("5a3a1e")
    for xx in (-.07 * H, .07 * H):                             # two legs held in the hands
        _line(c, [(xx, -.02 * H), (xx, .16 * H)], dk, lw * 3.2); _line(c, [(xx, -.02 * H), (xx, .16 * H)], col, lw * 2)
    _box(c, -.12 * H, .15 * H, .24 * H, .05 * H, col, dk, lw, .01 * H)          # seat (upside down = a scoop)
    _box(c, -.12 * H, .19 * H, .24 * H, .16 * H, I.dark(col, .1), dk, lw, .02 * H)  # back, hanging down
    if k < .35:
        I.ell(c, 0, .17 * H, .10 * H, .02 * H); _rgb(c, "6fc3df", .9); c.fill()
    c.restore()
    if .55 < k < .98:
        for j in range(8):
            u = (k - .55) / .43
            sx = cx + d * (.05 + .25 * u + .02 * j) * H
            sy = cy - .1 * H + (j * .03 - .1 * u) * H
            I.ell(c, sx, sy, .014 * H, .02 * H); _rgb(c, "8fd3ea", .8); c.fill()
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


def splint_prop(c, r, who, d):
    """Ms. Park's splint: two sticks + white bandage around the stretched (trailing) lower leg."""
    a, bk = lead(d)
    H = r["h"]
    ax_, ay_ = r["ankles"][bk]
    kx_, ky_ = r["knees"][bk]
    lw = max(1.2, H * .005)
    for o in (-.022, .022):
        _line(c, [(kx_ + (ax_ - kx_) * .15, ky_ + (ay_ - ky_) * .15 + o * H), (ax_, ay_ + o * H * .6)], "6e4a26", .012 * H)
    for u in (.3, .55, .8):
        px, py = kx_ + (ax_ - kx_) * u, ky_ + (ay_ - ky_) * u
        I.rrect(c, px - .016 * H, py - .032 * H, .032 * H, .064 * H, .01 * H)
        _rgb(c, "f6f4ee"); c.fill_preserve(); _rgb(c, "a9a39a"); c.set_line_width(lw * .6); c.stroke()


def chair_on_back(c, r, who, d):
    """Kai's chair strapped to his back while he climbs (a rope over the shoulder)."""
    H = r["h"]
    sx, sy = r["collar"]
    bx = sx - d * .13 * H
    carved_chair_small(c, bx, sy + .30 * H, H * .55, -d)
    _line(c, [(sx, sy + .02 * H), (bx + d * .02 * H, sy + .12 * H)], "c9a76a", .012 * H)


def carved_chair_small(c, x, y, H, d):
    lw = max(1.2, H * .008)
    col, dk = C("9b6a3c"), C("5a3a1e")
    _box(c, x - .14 * H, y - .62 * H, .28 * H, .40 * H, col, dk, lw, .03 * H)
    for j in range(3):
        _line(c, [(x - .08 * H + j * .08 * H, y - .58 * H), (x - .08 * H + j * .08 * H, y - .3 * H)], dk, lw * .8)
    _box(c, x - .16 * H, y - .24 * H, .32 * H, .06 * H, col, dk, lw, .01 * H)
    for xx in (-.12, .12):
        _line(c, [(x + xx * H, y - .18 * H), (x + xx * H, y)], dk, lw * 2.4)


# ------------------------------------------------------------------ registry
class Move:
    def __init__(self, fn, who=("BEN",), props=None, travel=False, air=False, seat=None, cyc=2., note=""):
        self.fn, self.who, self.props, self.travel, self.air, self.seat, self.cyc, self.note = \
            fn, who, props, travel, air, seat, cyc, note


ALL = ("BEN", "OMAR", "ROSIE", "MIA", "TANK", "KAI", "PARK")
MOVES = {
    "walk": Move(walk, ALL, travel=True, cyc=2.),
    "run": Move(run, ALL, travel=True, cyc=1.2),
    "idle": Move(idle, ALL),
    "talk": Move(talk, ALL),
    "point": Move(point, ALL, props="finger"),
    "think": Move(think, ("BEN", "OMAR", "MIA")),
    "genius": Move(lambda t, d=1, who="BEN": think(t, d, who, "focused", genius=1.), ("BEN",), props="genius"),
    "surprised": Move(surprised, ALL),
    "sad_sit": Move(sad_sit, ALL, seat="log"),
    "fire": Move(fire, ("OMAR", "BEN"), props="glasses"),
    "carry": Move(carry, ("BEN", "TANK", "ROSIE", "OMAR"), props="box", travel=True),
    "pedal": Move(pedal, ("OMAR",), props="bike", air=True, cyc=1.1),
    "zipline": Move(zipline, ("TANK", "BEN", "ROSIE", "MIA"), props="zip", air=True),
    "sit_crate": Move(sit_crate, ("PARK",), seat="crate", props="splint"),
    "sit_chair": Move(sit_chair, ("KAI",), seat="carved"),
    "notebook": Move(notebook, ("BEN",), props="book"),
    "notebook_show": Move(lambda t, d=1, who="TANK": notebook(t, d, who, "show"), ("TANK", "BEN"), props="book"),
    "cone": Move(cone, ("BEN", "TANK"), props="cone"),
    "hammer": Move(hammer, ("OMAR", "KAI", "BEN"), props="hammer", cyc=.714),
    "steer": Move(steer, ("OMAR",), props="oar"),
    "bail": Move(bail, ("KAI",), props="chair_bail", cyc=1.06),
    "fold_boat": Move(fold_boat, ("ROSIE", "BEN"), props="paper"),
    "climb": Move(climb, ("KAI", "BEN"), props="ladder", air=True, cyc=1.43),
    "raft": Move(raft, ("BEN", "TANK"), props="raft"),
    "wave": Move(wave, ALL, props="rail"),
    "sofa": Move(sofa, ("BEN", "OMAR"), seat="sofa"),
    "crown": Move(crown_pose, ("BEN",), props="crown"),
}


BOOK_OK = {"walk", "run", "idle", "talk", "point"}          # think: the near hand is at the chin


def pose(name, t=0., d=1, who=None, **kw):
    mv = MOVES[name]
    return mv.fn(t, d=d, who=who or mv.who[0], **kw)


def draw(c, name, who, x, floor, t=0., d=1, scale=1., props=True, p=None, travel=None, genius=None, **kw):
    """Draw move `name` for `who` with its props. Walk/run/carry add H·travel to x unless travel=False (then move
    the camera by that much instead). Returns the rig (+ 'floor', 'x', 'move', 'seat' = (x0, x1, top) if seated)."""
    mv = MOVES[name]
    p = dict(p if p is not None else mv.fn(t, d=d, who=who, **kw))
    p.setdefault("book", name in BOOK_OK)                 # Mia's sketchbook only where her near hand is free
    H = K.height(who, scale)
    if (mv.travel if travel is None else travel) and "travel" in p:
        x = x + H * p["travel"]
    seat = None
    pr = mv.props if props else None
    sk = mv.seat if props else None
    if sk:
        if sk == "sofa":
            top = SOFA_SEAT(who)
            sofa_prop(c, x, floor, H, "back", seat=top)
            seat = (x - .5 * H, x + .5 * H, floor - top * H)
        else:
            top = seat_top(who)
            sx = x - d * .07 * H                          # seat under the hips, its front edge behind the knees
            if sk == "crate":
                crate(c, sx, floor, H, .36, top)
            elif sk == "log":
                log_seat(c, sx, floor, H, .50, top)
            elif sk == "carved":
                carved_chair(c, x, floor, H, d, top)
            seat = (sx - .19 * H, sx + .19 * H, floor - top * H)
    if pr == "bike":
        bike_prop(c, x, floor, H, who, d, p.get("_pedal", 0.), "back")
    elif pr == "ladder":
        ladder(c, x + d * LADDER_X * H, floor, H, 2.2 + p.get("_climb", 0.), d=d)
    elif pr == "raft":
        raft_prop(c, x, floor, H, "back")
    elif pr == "hammer":
        stump_board(c, x, floor, H, d)
    elif pr == "zip":
        _line(c, [(x - 1.2 * H, floor - (ZIP_DROP + .32) * H - .12 * H), (x + 1.2 * H, floor - (ZIP_DROP + .32) * H + .12 * H)],
              "4a4a4a", max(1.5, H * .006))
        tx, ty = x, floor - (ZIP_DROP + .32) * H
        I.ell(c, tx, ty, .03 * H, .03 * H); _rgb(c, "8a8a96"); c.fill()
        _box(c, tx - .02 * H, ty, .04 * H, .06 * H, "f2b733", INK, max(1., H * .004), .005 * H)
        _line(c, [(tx, ty + .06 * H), (tx, floor - ZIP_DROP * H)], "4a4a4a", max(1.5, H * .006))
    if pr == "genius" or genius:
        pass
    climb_off = p.get("_climb", 0.) * H if pr == "ladder" else 0.
    gk = p.get("genius", 0.) if genius is None else genius
    if gk:
        p["genius"] = gk
        c.push_group()
        r = K.draw(c, who, x, floor - climb_off, p, t, scale=scale)
        char = c.pop_group()
        K.genius_mode(c, r["head"], t, gk, layer="back")
        c.set_source(char); c.paint()
        K.genius_mode(c, r["head"], t, gk, layer="front")
    else:
        r = K.draw(c, who, x, floor - climb_off, p, t, scale=scale)
    r = dict(r, floor=floor, x=x, move=name, seat=seat)
    if pr == "zip":
        hb = floor - ZIP_DROP * H
        _line(c, [(x - .27 * H, hb), (x + .27 * H, hb)], "3a1a0a", .045 * H)
        _line(c, [(x - .27 * H, hb), (x + .27 * H, hb)], "c0451a", .03 * H)
        a, bk = lead(d)
        _hand(c, who, r, a); _hand(c, who, r, bk)
    elif pr == "finger" and p.get("_point"):
        finger(c, who, r, p["_point"])
    elif pr == "box":
        box_prop(c, r, who, d)
    elif pr == "glasses":
        glasses_prop(c, r, who, d, t)
    elif pr == "book":
        notebook_prop(c, r, who, d, p.get("_book", "read"))
    elif pr == "cone":
        cone_prop(c, r, who, d)
    elif pr == "hammer":
        hammer_prop(c, r, who, d, p)
    elif pr == "oar":
        oar_prop(c, r, who, d)
    elif pr == "oar_row":
        oar_prop(c, r, who, d)
    elif pr == "chair_bail":
        chair_bail_prop(c, r, who, d, p.get("_bail", 0.))
    elif pr == "paper":
        paper_boat_prop(c, r, who, d, p.get("_paper", 0.))
    elif pr == "bike":
        bike_prop(c, x, floor, H, who, d, p.get("_pedal", 0.), "front")
    elif pr == "raft":
        raft_prop(c, x, floor, H, "front")
    elif pr == "rail":
        ship_rail(c, x, floor, H)
    elif pr == "splint" and p.get("_splint"):
        splint_prop(c, r, who, d)
    elif pr == "crown" or p.get("_crown"):
        crown_prop(c, r)
    if sk == "sofa":
        sofa_prop(c, x, floor, H, "front", seat=SOFA_SEAT(who))
    if pr == "ladder" and p.get("_chair_back"):
        chair_on_back(c, r, who, d)
    return r
