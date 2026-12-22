"""Ranked Zero acting library (rzK, 2026-12-22): every move of lines.py on both facings, on top of island/is_moves.py.

    import rz_cast as K, rz_moves as M
    r = M.draw(c, "carry_capes", "BEN", x, floor, t, d=1, scale=s)          # one person: pose + props + cape
    p = M.pose("talk", t, d=-1, who="OMAR", emo="smile")                    # the pose only; M.draw(..., p=p)
    rigs = M.pair(c, "swoop_grab", x, floor, t, d=1, scale=s)                # two or three people, returns {who: rig}
    M.MOVES[name].who / .dur / .loop ; M.PAIRS[name].dur ; M.expression(name)

Units as in is_moves: fractions of the figure's standing height H from its floor point, y negative = up; d = facing;
t = seconds. scale is the cast scale (1 = K.PPM px per metre); metres(px) helper: M.ppm(scale).
Airborne moves: `floor` is the ground under the figure where the text says so, else the floor point of the unrotated body.
`_off` in a pose is the path of the whole figure in H; draw() adds it unless travel=False.
"""
import math

import rz_cast as K
import is_moves as B
import rz_fx as X

I, L = K.I, K.L
C, clamp, ease = I.C, I.clamp, I.ease
TAU, SOLE, INK = math.tau, B.SOLE, K.INK
seg, lerp, kf, lead, legs, seat_top, front = B.seg, B.lerp, B.kf, B.lead, B.legs, B.seat_top, B.front
_base, _hands_side = B._base, B._hands_side
G = 9.8


def ppm(scale=1.):
    return K.PPM * scale


def hm(who):
    return K.CAST[who]["body"]["height"]


def expression(name):
    """face presets on top of is_moves.expression."""
    own = {"shame": dict(emo="shame", look=(-.4, .8)), "fear": dict(emo="scared", mouth=.35, fx={"sweat"}),
           "cruel": dict(emo="angry", mouth=.55, look=(.8, -.1)), "regret": dict(emo="sad", look=(-.5, .55), mouth=.1),
           "relief": dict(emo="happy", mouth=.25, fx={"sweat"}), "innocent_blush": dict(emo="blush", fx={"blush"}, look=(.3, .3)),
           "breath": dict(emo="neutral", puff=1., look=(.7, -.1), fx={"sweat"}), "proud": dict(emo="confident"),
           "dazed": dict(emo="sad", mouth=.3, look=(0., -.4)), "scream": dict(emo="scared", mouth=1.)}
    return dict(own[name]) if name in own else B.expression(name)


def _vel(fn, t, d, who, **kw):
    """walking speed for the cape (H/s) from the gait's own travel."""
    p = fn(t, d, who, **kw)
    p["_vel"] = ((fn(t + .02, d, who, **kw)["travel"] - p["travel"]) / .02, 0.)
    return p


def walk(t=0., d=1, who="BEN", **kw):
    return _vel(B.walk, t, d, who, **kw)


def run(t=0., d=1, who="BEN", **kw):
    return _vel(B.run, t, d, who, **kw)


def run_scared(t=0., d=1, who="S0"):
    p = run(t, d, who)
    p.update(emo="scared", mouth=.6)
    return p


def run_band(t=0., d=1, who="BEN"):
    """out of the door, the red ankle band beeping on the near leg."""
    p = run(t, d, who, sprint=True)
    p.update(band=lead(d)[1], emo="focused", mouth=.25, fx={"sweat"})
    return p


# ------------------------------------------------------------------ standing acting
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
    p = B.wave(t, d, who)
    p["reach"][lead(d)[1]] = (-d * .125, -.355)
    return p


def clap(t=0., d=1, who="GOATG"):
    """clap at chest height in front of the body, palms meeting."""
    k = abs(math.sin(TAU * 1.9 * t))
    a, bk = lead(d)
    w = front(who, 0.)
    return _base(d, .40, emo="happy", mouth=.55, reach={a: (d * (.185 + w + .035 * k), -.585), bk: (d * (.125 + w - .045 * k), -.58)},
                 look=(.5 * d, -.1), root_y=.004 * k)


def cheer(t=0., d=1, who="S0"):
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


# ------------------------------------------------------------------ sitting
def sofa_sad(t=0., d=1, who="BEN"):
    """low point: front view on the sofa, head down, hands apart on the knees, the ankle band blinking."""
    p = B.sofa(t, d, who, "sad")
    br = math.sin(TAU * .25 * t)
    p.update(mouth=0., look=(.25 * d, .9), band="r", shrug=-.004 + .003 * br, face_roll=d * .05, head_x=.004 * d)
    return p


TABLE_Y = .375                       # table top height for a sitter (H): below the chest, above the thighs


def table(t=0., d=1, who="BEN", emo="neutral", eat=True):
    """cafeteria / dinner table: 3/4 side sit on a bench, near hand on the table top, the other brings a sandwich up."""
    p = B.sit(t, d, who, emo=emo, hands="knees")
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


# ------------------------------------------------------------------ capes, rack, shoebox, phone, tape
def fold_cape(t=0., d=1, who="BEN"):
    """fold a cape at chest height: hold it open, bring the hands together, smooth it, open the next one (2.4 s)."""
    k = kf(t % 2.4, [(0, 0.), (.5, 0.), (1.1, 1.), (1.8, 1.), (2.4, 0.)])
    a, bk = lead(d)
    w = front(who, 0.)
    return _base(d, .35, emo="neutral", reach={a: (d * (.285 + w - .06 * k), -.555), bk: (d * (.0 + w + .09 * k), -.55)},
                 look=(.45 * d, .65), _fold=k)


def carry_capes(t=0., d=1, who="BEN", walking=True):
    """an armful of folded capes against the chest, hands under the pile; the chin clears the top."""
    p = B.carry(t, d, who, walking, .75)
    a, bk = lead(d)
    bob = p.get("root_y", 0.)
    p.update(reach={a: (d * .245, -.445 - bob * .3), bk: (d * .075, -.44 - bob * .3)}, emo="neutral", mouth=0., look=(.8 * d, 0.))
    if walking:
        p["_vel"] = ((B.carry(t + .02, d, who, True, .75)["travel"] - p["travel"]) / .02, 0.)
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


def film_phone(t=0., d=1, who="DAD", low=0.):
    """film with the phone held up in front of the eyes; low 0..1 lowers it to the side (he stops filming)."""
    a, bk = lead(d)
    s = .004 * math.sin(TAU * .8 * t)
    u = ease(low)
    return _base(d, .5, emo="smile" if u < .5 else "sad", mouth=.25 if u < .5 else 0.,
                 reach={a: lerp((d * front(who, .27), -.775 + s), (d * .15, -.37), u), bk: (-d * .125, -.36)},
                 look=(d * .8, lerp(-.05, .7, u)), _phone=a, _low=u)


def stop_filming(t=0., d=1, who="DAD"):
    return film_phone(t, d, who, seg(t, .5, 1.3))


def measure(t=0., d=1, who="OMAR"):
    """kneel and measure the floor with the tape: the case in the near hand, the leading hand flat on the tape."""
    a, bk = lead(d)
    s = .012 * math.sin(TAU * .6 * t)
    p = B.kneel(d, who, "focused", {a: (d * (.40 + s), -.075), bk: (d * .215, -.17)})
    p.update(lean=d * .36, look=(.8 * d, .6), glow=0., _tape=True)
    return p


def show_tape(t=0., d=1, who="OMAR"):
    """'Three metres. I measured twice.' standing, the tape pulled out between both hands at chest height."""
    a, bk = lead(d)
    k = .5 - .5 * math.cos(TAU * .5 * t)
    return _base(d, .35, emo="confident", mouth=.25 + .35 * abs(math.sin(TAU * 3 * t)),
                 reach={a: (d * (.27 + .06 * k), -.56), bk: (d * .13, -.545)}, look=(.6 * d, 0.), _tape2=True)


# ------------------------------------------------------------------ the emergency kit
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
    p["reach"] = {bk: (-d * .300, -.427 + .8 * p.get("root_y", 0.))}      # rides with the shoulder: the arm stays straight
    p.update(lean=d * .06, _kit=2)
    return p


def kit_push(t=0., d=1, who="OMAR"):
    """push the fridge-size kit: both palms flat on its side, body leaning in, short steps."""
    p = walk(t, d, who, speed=.65, emo="focused")
    a, bk = lead(d)
    for lab in ("la", "ra"):
        p.pop(lab, None)
    p.update(lean=d * .17, reach={a: (d * KIT_FACE, -.60), bk: (d * KIT_FACE, -.50)}, mouth=.3, fx={"sweat"}, _kit=3)
    return p


KIT_FACE = .40                      # x of the pushed face of the big kit (H)


def pull_cord(t=0., d=1, who="OMAR"):
    """grab the cord on the big kit and yank it back with the whole body (.7 s in; hold; 1.8 s)."""
    u = kf(t % 1.8, [(0, 0.), (.45, 0.), (.70, 1.), (1.8, 1.)], ease)
    a, bk = lead(d)
    return _base(d, .75, emo="angry" if u < .5 else "happy", mouth=.35 + .6 * u, lean=d * lerp(.12, -.16, u),
                 reach={a: lerp((d * .37, -.57), (d * .20, -.64), u), bk: lerp((d * .29, -.53), (d * .12, -.58), u)},
                 look=(.9 * d, lerp(0., -.5, u)), _cord=u, _kit=3, glow=0.)


# ------------------------------------------------------------------ Dr. Vale's scanner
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


# ------------------------------------------------------------------ powers on the ground
def fireball(t=0., d=1, who="BLAZE", mode="fail"):
    """2.6 s: wind-up (0-.9, the orb grows in the cocked near hand), throw (.9-1.1), then mode 'fail': he stares at his
    empty hands; mode 'fire': follow-through. rig['orb'] = (x, y) of the throwing hand, pose['_orb'] = size 0..1."""
    a, bk = lead(d)
    near = [(0, (d * .06, -.52)), (.55, (-d * .135, -.565)), (.88, (-d * .150, -.575)), (1.06, (d * .30, -.655)), (1.3, (d * .29, -.58))]
    far = [(0, (d * .18, -.53)), (.55, (d * .27, -.60)), (.88, (d * .28, -.60)), (1.06, (d * .17, -.47)), (1.3, (d * .17, -.46))]
    if mode == "fail":
        near += [(1.55, (d * .27, -.56)), (1.9, (d * .095, -.52)), (9, (d * .095, -.52))]
        far += [(1.55, (d * .18, -.47)), (1.9, (d * .245, -.535)), (9, (d * .245, -.535))]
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


def fire_loop(t=0., d=1, who="BLAZE"):
    """trains alone at night: throw after throw, the hands smoking."""
    p = fireball((t % 1.5) + .15, d, who, "fire")
    p["smoke"] = 1.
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


# ------------------------------------------------------------------ in the air (single)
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


def fall_land(t=0., d=1, who="S3", h=FALL_M):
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


# ------------------------------------------------------------------ registry
class Move:
    def __init__(self, fn, who, pre=None, post=None, travel=False, dur=2., loop=True, seat=None, air=False):
        self.fn, self.who, self.pre, self.post, self.travel, self.dur, self.loop, self.seat, self.air = \
            fn, who, pre, post, travel, dur, loop, seat, air


ALL = tuple(K.LEADS)
KIDS = ("BEN", "OMAR", "ROSIE", "BLAZE", "JUNE", "PIP", "GOATG", "ICE", "TWINA", "S1", "S4")


def _hand(c, who, r, lab):
    k = 1. if who in ("BEN", "OMAR", "ROSIE") else (K.CAST[who]["body"]["arm_thick"] / .075) ** .62
    I._mitten(c, K.ch_for(who), *r["hands"][lab], r["h"] * k, 0)


def _hands(c, q, labs="lr"):
    for lab in labs:
        _hand(c, q["who"], q["r"], lab)


def _lw(H, k=.006):
    return max(1.2, H * k)


# --- props: each painter gets (c, q) with q = dict(who, x, floor, H, d, t, p, r (post only), m = px per metre)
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
    c.close_path(); K._rgb(c, "c93a52"); c.fill_preserve(); K._rgb(c, "5a1424"); c.set_line_width(_lw(H)); c.stroke()
    for u in (.3, .6):
        K._line(c, [(lerp(x0, x1, u), y0 + .04 * H), (lerp(x0, x1, u) - .004 * H, y0 + h * .92)], "8f2338", _lw(H, .005))
    if k > .5:
        K._line(c, [(x0 + .01 * H, y0 + h * .52), (x1 - .01 * H, y0 + h * .52)], "f07a8c", _lw(H, .006))
    _hands(c, q)


def pr_pile(c, q):
    (ax, ay), (bx, by) = (q["r"]["hands"][s] for s in lead(q["d"]))
    H = q["H"]
    cx, y = (ax + bx) / 2, max(ay, by) + .012 * H
    w = abs(ax - bx) + .075 * H
    for j, col in enumerate(("c93a52", "e2a72e", "7a4a8a", "d8d2c4", "3f9a6a")):
        o = (.012, -.010, .016, -.006, .006)[j] * H
        h = .040 * H
        I.rrect(c, cx - w / 2 + o, y - (j + 1) * h, w, h * 1.06, h * .45); K._rgb(c, col); c.fill_preserve()
        K._rgb(c, I.dark(C(col), .55)); c.set_line_width(_lw(H, .005)); c.stroke()
        K._line(c, [(cx - w * .34 + o, y - (j + .45) * h), (cx + w * .36 + o, y - (j + .45) * h)], I.dark(C(col), .25), _lw(H, .004))
    _hands(c, q)


def pr_rack(c, q):
    """a rolling cape rack IN FRONT of the hider, a gap at the face."""
    H, x, f, d = q["H"], q["x"], q["floor"], q["d"]
    top = f - 1.10 * H
    for sx in (-.62, .62):
        K._line(c, [(x + sx * H, f - .02 * H), (x + sx * H, top)], "3a3a44", _lw(H, .030)); K._line(c, [(x + sx * H, f - .02 * H), (x + sx * H, top)], "9aa1ab", _lw(H, .020))
    K._line(c, [(x - .66 * H, top), (x + .66 * H, top)], "3a3a44", _lw(H, .034)); K._line(c, [(x - .66 * H, top), (x + .66 * H, top)], "b6bcc6", _lw(H, .022))
    cols = ("c93a52", "e2a72e", "7a4a8a", "3f9a6a", "d8d2c4", "a8584a", "c93a52")
    for j, u in enumerate((-.52, -.37, -.24, .27, .40, .54)):
        cx, col, w = x + u * H, C(cols[j]), .085 * H
        sw = .006 * H * math.sin(q["t"] * 1.4 + j)
        c.new_path(); c.move_to(cx - w * .5, top + .06 * H); c.line_to(cx + w * .5, top + .06 * H)
        c.curve_to(cx + w * .9, top + .4 * H, cx + w * .9 + sw, top + .7 * H, cx + w + sw, top + .93 * H)
        c.line_to(cx - w + sw, top + .93 * H); c.curve_to(cx - w * .9 + sw, top + .7 * H, cx - w * .9, top + .4 * H, cx - w * .5, top + .06 * H)
        c.close_path(); K._rgb(c, col); c.fill_preserve(); K._rgb(c, I.dark(col, .55)); c.set_line_width(_lw(H)); c.stroke()
        for v in (-.3, .25):
            K._line(c, [(cx + v * w, top + .16 * H), (cx + v * w * 1.5 + sw, top + .88 * H)], I.dark(col, .22), _lw(H, .005))
        K._line(c, [(cx, top), (cx, top + .035 * H), (cx - w * .5, top + .06 * H), (cx + w * .5, top + .06 * H), (cx, top + .035 * H)], "55555f", _lw(H, .006))


def pr_shoebox(c, q):
    (ax, ay), (bx, by) = (q["r"]["hands"][s] for s in lead(q["d"]))
    X.shoebox(c, (ax + bx) / 2, (ay + by) / 2 + .035 * q["H"], abs(ax - bx) / .38 * 1.0)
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
    X.phone(c, 0, 0, q["m"] * 1.75)
    if u < .3 and (q["t"] * 1.2) % 1 < .6:
        I.ell(c, .040 * q["m"], -.105 * q["m"], .014 * q["m"], .014 * q["m"]); K._rgb(c, "ff3b30"); c.fill()
    c.restore()
    _hand(c, q["who"], q["r"], lab)


def _mirror(c, x, d):
    c.translate(x, 0); c.scale(d, 1); c.translate(-x, 0)


def pr_tape(c, q):
    a, bk = lead(q["d"])
    bx, by = q["r"]["hands"][bk]
    f, d, H = q["floor"], q["d"], q["H"]
    x0 = q["x"] + d * .215 * H
    c.save(); _mirror(c, x0, d); X.tape(c, x0, f - .004 * H, q["m"], q.get("length", 3.)); c.restore()
    K._line(c, [(x0 - d * .02 * H, f - .06 * H), (bx, by)], "ff8025", _lw(H, .030))
    _hands(c, q)


def pr_tape2(c, q):
    a, bk = lead(q["d"])
    (ax, ay), (bx, by) = q["r"]["hands"][a], q["r"]["hands"][bk]
    H, d = q["H"], q["d"]
    K._line(c, [(bx, by - .012 * H), ((ax + bx) / 2, (ay + by) / 2 + .004 * H), (ax, ay)], "7a5a10", _lw(H, .026))
    K._line(c, [(bx, by - .012 * H), ((ax + bx) / 2, (ay + by) / 2 + .004 * H), (ax, ay)], "ffcb45", _lw(H, .019))
    I.rrect(c, bx - .038 * H, by - .040 * H, .076 * H, .068 * H, .016 * H); K._rgb(c, "ff8025"); c.fill_preserve(); K._rgb(c, "6a2a08"); c.set_line_width(_lw(H, .005)); c.stroke()
    _hands(c, q, a)
    _hand(c, q["who"], q["r"], bk)


def _table(c, x, f, H, d, x0=.13, w=.62, col="c9a27a"):
    """a table at the sitter's own height, its near end in front of him."""
    xa, xb = sorted((x + d * x0 * H, x + d * (x0 + w) * H))
    y = f - TABLE_Y * H
    for lx in (xa + .06 * H, xb - .06 * H):
        K._line(c, [(lx, y), (lx, f)], "4a3a36", _lw(H, .030)); K._line(c, [(lx, y), (lx, f)], "8b8f9a", _lw(H, .020))
    I.rrect(c, xa, y, xb - xa, .034 * H, .012 * H); K._rgb(c, col); c.fill_preserve(); K._rgb(c, I.dark(C(col), .55)); c.set_line_width(_lw(H)); c.stroke()
    K._line(c, [(xa + .02 * H, y + .008 * H), (xb - .02 * H, y + .008 * H)], I.mix(C(col), C("ffffff"), .45), _lw(H, .005))


def bench(c, x, floor, H, w=.40, h=.2):
    I.rrect(c, x - w * H / 2, floor - h * H, w * H, .036 * H, .012 * H); K._rgb(c, "9a7452"); c.fill_preserve(); K._rgb(c, "4a3424"); c.set_line_width(_lw(H)); c.stroke()
    for sx in (-.36, .36):
        K._line(c, [(x + sx * w * H, floor - (h - .036) * H), (x + sx * w * H, floor)], "4a4a54", _lw(H, .026))


def pr_table(c, q):
    H, d, r = q["H"], q["d"], q["r"]
    _table(c, q["x"], q["floor"], H, d, front(q["who"], .13))
    y = q["floor"] - TABLE_Y * H
    tx = q["x"] + d * front(q["who"], .46) * H
    I.rrect(c, tx - .11 * H, y - .016 * H, .22 * H, .016 * H, .006 * H); K._rgb(c, "e8573f"); c.fill_preserve(); K._rgb(c, "6a1a10"); c.set_line_width(_lw(H, .005)); c.stroke()
    I.rrect(c, tx + d * .05 * H - .022 * H, y - .085 * H, .044 * H, .070 * H, .008 * H); K._rgb(c, "f7f1e2"); c.fill_preserve(); K._rgb(c, "7a6a58"); c.stroke()
    I.ell(c, tx - d * .04 * H, y - .036 * H, .024 * H, .022 * H); K._rgb(c, "5fae4c"); c.fill_preserve(); K._rgb(c, "2a5a22"); c.stroke()
    lab = q["p"].get("_eat")
    if lab:
        hx, hy = r["hands"][lab]
        hx -= d * .026 * H; hy -= .026 * H
        K._poly(c, [(hx - .038 * H, hy + .012 * H), (hx + .038 * H, hy + .012 * H), (hx, hy - .050 * H)], "f0cf94", "7a5424", _lw(H, .005))
        K._line(c, [(hx - .028 * H, hy - .004 * H), (hx + .028 * H, hy - .004 * H)], "5fae4c", _lw(H, .009))
    _hands(c, q)


def _on_back(c, q, stage):
    """the kit as a backpack: behind the body, its strap side against the back."""
    H, d, m = q["H"], q["d"], q["m"]
    b = K.CAST[q["who"]]["body"]
    bx = q["x"] - d * (.150 + .05 * b["belly"]) * H
    by = q["floor"] + q["p"].get("root_y", 0.) * H - .345 * H
    if stage and d > 0:                                       # the ladder always on the outside: a mirrored kit gives the
        c.save(); c.translate(bx, by); c.scale(-1, 1)         # ladder on the left, the plain one on top keeps the text readable
        X.kit(c, 0, 0, m * .92, stage); c.restore()
        stage = 0
    c.save(); X.kit(c, bx, by, m * .92, stage); c.restore()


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
                K._rgb(c, col); c.set_line_width(_lw(H, w)); c.stroke()
            _hand(c, q["who"], r, lab)


def pr_pull_pre(c, q):
    H, d, m = q["H"], q["d"], q["m"]
    kx = q["x"] - d * .56 * H
    q["kit_x"] = kx
    X.kit(c, kx, q["floor"], m, 2, d * q["p"].get("travel", 0.) * d * hm(q["who"]) * 100)


def pr_pull_post(c, q):
    H, d, r, m = q["H"], q["d"], q["r"], q["m"]
    bk = lead(d)[1]
    hx, hy = r["hands"][bk]
    kx = q["kit_x"] + d * .15 * m
    top = q["floor"] - .56 * m
    for col, w in (("2a2a33", .024), ("b6bcc6", .014)):
        K._line(c, [(kx, top + .05 * m), (kx + d * .02 * H, top - .02 * H), (hx - d * .012 * H, hy)], col, _lw(H, w))
    K._line(c, [(hx - d * .004 * H, hy - .035 * H), (hx - d * .012 * H, hy + .035 * H)], "2a2a33", _lw(H, .024))
    _hand(c, q["who"], r, bk)


def big_kit_x(x, d, H, m):
    """centre of the fridge-size kit so that its face meets the palms (the ladder side is .19 m wider)."""
    return x + d * (KIT_FACE + .022) * H + d * (.30 if d > 0 else .475) * m


def pr_push_pre(c, q):
    X.kit(c, big_kit_x(q["x"], q["d"], q["H"], q["m"]), q["floor"], q["m"], 3, q["p"].get("travel", 0.) * hm(q["who"]) * 100)


def pr_cord_pre(c, q):
    X.kit(c, big_kit_x(q["x"] + q["d"] * .10 * q["H"], q["d"], q["H"], q["m"]), q["floor"], q["m"], 3)


def pr_cord_post(c, q):
    H, d, r = q["H"], q["d"], q["r"]
    a, bk = lead(d)
    ax, ay = r["hands"][a]; bx, by = r["hands"][bk]
    fx, fy = q["x"] + d * (KIT_FACE + .13) * H, q["floor"] - .56 * H
    u = q["p"]["_cord"]
    I.ell(c, fx, fy, .024 * H, .024 * H); K._rgb(c, "ffcb45"); c.fill_preserve(); K._rgb(c, "6a4a10"); c.set_line_width(_lw(H, .005)); c.stroke()
    sag = .035 * H * (1 - u)
    pts = [(lerp(fx, ax, i / 8), lerp(fy, ay, i / 8) + sag * math.sin(math.pi * i / 8)) for i in range(9)] + [(bx, by), (bx - d * .03 * H, by + .05 * H)]
    K._line(c, pts, "4a3410", _lw(H, .020)); K._line(c, pts, "ffd76a", _lw(H, .011))
    _hands(c, q)


def pr_scanner(c, q):
    """hair-dryer scanner: grip in the leading hand, other hand under the barrel, dial (rz_fx.scanner) on the side."""
    H, d, r, s = q["H"], q["d"], q["r"], q["p"]["_scan"]
    a, bk = lead(d)
    hx, hy = r["hands"][a]
    lw = _lw(H, .005)
    c.save(); c.translate(hx, hy); c.scale(d, 1); c.rotate(lerp(.22, 0., s["up"]))
    K._poly(c, [(-.022 * H, -.045 * H), (.022 * H, -.045 * H), (.014 * H, .052 * H), (-.030 * H, .052 * H)], "3b3b46", "17171d", lw)
    I.rrect(c, -.125 * H, -.125 * H, .185 * H, .098 * H, .045 * H); K._rgb(c, "f0c84a"); c.fill_preserve(); K._rgb(c, "5a4210"); c.set_line_width(lw); c.stroke()
    K._poly(c, [(.055 * H, -.112 * H), (.135 * H, -.130 * H), (.135 * H, -.022 * H), (.055 * H, -.040 * H)], "e0574a", "5a1410", lw)
    I.ell(c, .135 * H, -.076 * H, .014 * H, .054 * H); K._rgb(c, "3b1a1a"); c.fill_preserve(); K._rgb(c, "5a1410"); c.stroke()
    for j in range(3):
        K._line(c, [(-.108 * H + j * .012 * H, -.100 * H), (-.108 * H + j * .012 * H, -.055 * H)], "8a6a1c", lw)
    c.restore()
    ang = lerp(.22, 0., s["up"])
    dx, dy = -.035 * H, -.080 * H
    px, py = hx + d * (dx * math.cos(ang) - dy * math.sin(ang)), hy + dx * math.sin(ang) + dy * math.cos(ang)
    X.scanner(c, px, py, q["t"], H * .46, s["needle"], 0, d)
    if s["beep"]:
        for j in range(3):
            u = (q["t"] * 2.4 + j / 3) % 1
            c.new_path(); c.arc(hx + d * .14 * H, hy - .078 * H, (.04 + .10 * u) * H, *((-.6, .6) if d > 0 else (math.pi - .6, math.pi + .6)))
            K._rgb(c, "ffcb45", s["beep"] * (1 - u)); c.set_line_width(_lw(H, .010)); c.stroke()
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
            I.ell(c, hx - d * .01 * H, hy - .055 * H, R * rr, R * rr); K._rgb(c, col, a); c.fill()
        K.flame_shape(c, hx - d * .01 * H, hy + .010 * H, .24 * H * k, t)
        I.ell(c, hx - d * .01 * H, hy - .050 * H, R * .75, R * .75); K._rgb(c, "fff3b8"); c.fill()
        _hand(c, q["who"], r, bk)
    elif q["name"] == "fireball" and 1.02 < t < 2.4:          # a sad puff of smoke
        u = (t - 1.02) / 1.38
        ox, oy = q["x"] + d * (.36 + .22 * ease(u)) * H, q["floor"] - (.66 + .22 * u) * H
        for j in range(5):
            I.ell(c, ox + math.cos(j * 1.3) * .05 * H * (.6 + u), oy + math.sin(j * 1.3) * .035 * H, (.03 + .04 * u) * H, (.026 + .035 * u) * H)
            K._rgb(c, "8d8a90", .75 * (1 - u)); c.fill()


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
        K._line(c, [(x0 + d * .03 * H * math.cos(a), y0 + .03 * H * math.sin(a)), (x0 + d * ln * math.cos(a), y0 + ln * math.sin(a))], "ffffff", _lw(H, .013), .9 * min(1, g * 2))
        K._line(c, [(x0 + d * .05 * H * math.cos(a), y0 + .05 * H * math.sin(a)), (x0 + d * ln * .8 * math.cos(a), y0 + ln * .8 * math.sin(a))], "a9c9b9", _lw(H, .005), .9)


def pr_dust(c, q):
    u = q["p"].get("_impact")
    if u is None or u > .7:
        return
    H = q["H"]
    for s in (-1, 1):
        for j in range(3):
            I.ell(c, q["x"] + s * (.12 + .10 * j + .30 * ease(u / .7)) * H, q["floor"] - (.015 + .03 * j * u) * H, (.045 - .008 * j) * H * (1 + u), (.028 - .004 * j) * H * (1 + u))
            K._rgb(c, "d9cdb8", .8 * (1 - u / .7)); c.fill()


def pr_book(c, q):
    lab, H, d = q["p"]["_book"], q["H"], q["d"]
    hx, hy = q["r"]["hands"][lab]
    for s in (-1, 1):
        K._poly(c, [(hx, hy - .015 * H), (hx + s * .075 * H, hy - .045 * H), (hx + s * .075 * H, hy + .025 * H), (hx, hy + .045 * H)], "fbf6e6", "6a3a24", _lw(H, .006))
    _hand(c, q["who"], q["r"], lab)


def pr_berry(c, q):
    hx, hy = q["r"]["hands"][q["p"]["_berry"]]
    X.berries(c, hx + q["d"] * .10 * q["H"], hy + .02 * q["H"], q["t"], q["m"] * .55)


def pr_finger(c, q):
    if q["p"].get("_point"):
        B.finger(c, q["who"], q["r"], q["p"]["_point"])


MOVES = {
    "walk": Move(walk, ALL, travel=True), "run": Move(run, ALL, travel=True, dur=1.2),
    "idle": Move(B.idle, ALL + tuple(K.EXTRAS)), "talk": Move(B.talk, ALL),
    "point": Move(B.point, ALL, post=pr_finger), "surprised": Move(B.surprised, ALL), "angry_talk": Move(angry_talk, KIDS + ("VALE", "DAD")),
    "think": Move(B.think, ("BEN", "OMAR", "ROSIE", "JUNE")), "cruel_regret": Move(cruel_regret, ("BEN",), loop=False),
    "shame": Move(shame, ("BEN", "BLAZE", "OMAR", "ROSIE")), "relief": Move(relief, ("BEN", "OMAR", "BLAZE", "ROSIE", "PIP")),
    "wave": Move(wave, ("JUNE", "ROSIE", "OMAR", "S1", "S3")), "clap": Move(clap, KIDS + ("MOM", "DAD", "VALE", "TEACHER")),
    "cheer": Move(cheer, ("S0", "S1", "S2", "S3", "ROSIE", "OMAR", "JUNE")), "proud": Move(hands_hips, ("BLAZE", "ROSIE", "TWINB")),
    "toss": Move(toss, ("BLAZE",), dur=1.6), "sad_sofa": Move(sofa_sad, ("BEN", "ROSIE"), seat="sofa"),
    "table": Move(table, ("BEN", "OMAR", "JUNE", "S2", "S5"), post=pr_table, seat="bench", dur=2.4),
    "table_talk": Move(table_talk, ("ROSIE", "MOM", "OMAR", "BEN"), post=pr_table, seat="bench"),
    "fold_cape": Move(fold_cape, ("BEN", "JUNE"), post=pr_cloth, dur=2.4),
    "carry_capes": Move(carry_capes, ("BEN", "JUNE"), post=pr_pile, travel=True),
    "hold_breath": Move(hold_breath, ("BEN",), post=pr_rack), "shoebox": Move(shoebox, ("ROSIE", "BEN"), post=pr_shoebox),
    "tiny_cast": Move(tiny_cast, ("BEN", "ROSIE"), post=pr_tiny), "film_phone": Move(film_phone, ("DAD", "S6", "S3"), post=pr_phone),
    "stop_filming": Move(stop_filming, ("DAD",), post=pr_phone, loop=False),
    "measure": Move(measure, ("OMAR",), post=pr_tape), "show_tape": Move(show_tape, ("OMAR",), post=pr_tape2),
    "kit_wear": Move(kit_wear, ("OMAR",), pre=pr_wear_pre, post=pr_wear_post, travel=True),
    "kit_pull": Move(kit_pull, ("OMAR",), pre=pr_pull_pre, post=pr_pull_post, travel=True),
    "kit_push": Move(kit_push, ("OMAR",), pre=pr_push_pre, travel=True),
    "pull_cord": Move(pull_cord, ("OMAR",), pre=pr_cord_pre, post=pr_cord_post, dur=1.8, loop=False),
    "scanner": Move(scanner, ("VALE",), post=pr_scanner), "scanner_aim": Move(scanner_aim, ("VALE",), post=pr_scanner),
    "fireball": Move(fireball, ("BLAZE",), post=pr_fire, dur=2.6, loop=False), "fire_loop": Move(fire_loop, ("BLAZE",), post=pr_fire, dur=1.5),
    "stare_hands": Move(stare_hands, ("BLAZE",)), "sneeze": Move(sneeze, ("PIP",), post=pr_sneeze, loop=False),
    "ice_panic": Move(ice_panic, ("ICE",)), "strawberry": Move(strawberry, ("JUNE",), post=pr_berry),
    "run_scared": Move(run_scared, ("S0", "S1", "S4", "S7", "S9", "DAD"), travel=True, dur=1.2),
    "run_band": Move(run_band, ("BEN",), travel=True, dur=1.2),
    "hover": Move(hover, ("ROSIE", "LROSIE", "S1", "S3", "S9", "BLAZE"), air=True), "hover_low": Move(hover_low, ("ROSIE",), air=True),
    "hover_teach": Move(hover_teach, ("TEACHER",), post=pr_book, air=True),
    "cruise": Move(cruise, ("ROSIE", "S1", "S3", "S9"), travel=True, air=True, dur=1.), "fly_up": Move(fly_up, ("ROSIE", "S3"), travel=True, air=True, dur=1.),
    "dive": Move(dive, ("ROSIE", "S1"), travel=True, air=True, dur=.8), "loop": Move(loop, ("ROSIE",), travel=True, air=True, dur=LOOP_T),
    "fall_land": Move(fall_land, ("S3", "S1", "S9", "TEACHER", "ROSIE"), post=pr_dust, travel=True, loop=False, dur=2.2),
    "curl": Move(curl, ("BLAZE",), air=True),
}


def pose(name, t=0., d=1, who=None, **kw):
    mv = MOVES[name]
    return mv.fn(t, d=d, who=who or mv.who[0], **kw)


def draw(c, name, who, x, floor, t=0., d=1, scale=1., props=True, p=None, travel=None, cape=None, stage=0, length=3., face=None, **kw):
    """Draw one move with its props. travel=False keeps x fixed (then the camera moves). props=False: no props or seats
    (the set draws them; seat height = rig['seat'][2]). face = dict of face overrides. Returns the rig."""
    mv = MOVES[name]
    p = dict(p if p is not None else mv.fn(t, d=d, who=who, **kw))
    if face:
        p.update(face)
    H = K.height(who, scale)
    fl = floor
    if mv.travel if travel is None else travel:
        x += H * p.get("travel", 0.)
        ox, oy = p.get("_off", (0., 0.))
        x, fl = x + H * ox, floor + H * oy
    elif p.get("_off"):
        fl = floor + H * (p["_off"][1] if not mv.travel else 0.)
    q = dict(name=name, who=who, x=x, floor=fl, H=H, d=d, t=t, p=p, m=ppm(scale), stage=stage, length=length)
    if p.get("_rot") or p.get("_mq_air"):
        p["_cape_floor"] = floor if name in ("fall_land",) else None
    seat = None
    if mv.seat == "sofa":
        top = B.SOFA_SEAT(who)
        if props:
            B.sofa_prop(c, x, floor, H, "back", seat=top)
        seat = (x - .5 * H, x + .5 * H, floor - top * H)
    elif mv.seat == "bench":
        top = seat_top(who)
        if props:
            bench(c, x - d * .07 * H, floor, H, .40, top)
        seat = (x - d * .07 * H - .2 * H, x - d * .07 * H + .2 * H, floor - top * H)
    if mv.pre and props:
        mv.pre(c, q)
    r = q["r"] = dict(K.draw(c, who, x, fl, p, t, scale, cape=False if mv.seat else cape), floor=floor, x=x, move=name, seat=seat)
    if mv.post and props:
        mv.post(c, q)
        if p.get("band") or p.get("smoke"):
            pass
    if mv.seat == "sofa" and props:
        B.sofa_prop(c, x, floor, H, "front", seat=B.SOFA_SEAT(who))
    return q["r"]


# ================================================================== two- and three-person actions
def probe(who, x, floor, p, t, scale):
    """the rig without drawing (and without motion QA seeing a second figure)."""
    import cairo
    mq = L._mq()
    rec = getattr(mq, "_rec", None) if mq else None
    if rec is not None:
        mq._rec = None
    try:
        sf = cairo.ImageSurface(cairo.FORMAT_A8, 2, 2)
        return K.draw(cairo.Context(sf), who, x, floor, dict(p, _cape=False), t, scale)
    finally:
        if rec is not None:
            mq._rec = rec


def on_body(r, d, down, fwd):
    """a point on the torso: `down` H below the collar along the spine, `fwd` H toward the facing side."""
    ux, uy = K._unit(r["hip"][0] - r["collar"][0], r["hip"][1] - r["collar"][1])
    H = r["h"]
    return r["collar"][0] + ux * down * H + d * uy * fwd * H, r["collar"][1] + uy * down * H - d * ux * fwd * H


def at_shoulder(who, sx, sy, p, scale):
    """x, floor so that the middle of the shoulders of (rotated) pose p lands on (sx, sy)."""
    r = probe(who, 0., 0., p, 0., scale)
    mx = sum(a[0][0] for a in r["arms"]) / 2
    my = sum(a[0][1] for a in r["arms"]) / 2
    return sx - mx, sy - my


def reach_to(p, who, x, floor, scale, **targets):
    """set hand targets given in world px: reach_to(p, ..., l=(X, Y), r=(X, Y)). The arm never stretches: a target
    past MAXR·H from the shoulder is pulled in along the same line."""
    H = K.height(who, scale)
    p = dict(p, reach=dict(p.get("reach", {})))
    r = probe(who, x, floor, p, 0., scale)
    for lab, w in targets.items():
        sh = next(a for a in r["arms"] if math.dist(a[2], r["hands"][lab]) < 1e-3)[0]
        dd = math.dist(sh, w)
        if dd > MAXR * H:
            w = lerp(sh, w, MAXR * H / dd)
        p["reach"][lab] = K.local(w, who, x, floor, H, p)
    return p


MAXR = .345


def redraw_arm(c, who, r, lab):
    """draw one arm of a finished figure again, on top (hugs: one arm in front of the partner)."""
    ch, b = K.ch_for(who), K.CAST[who]["body"]
    sh, el, wr, _ = next(a for a in r["arms"] if math.dist(a[2], r["hands"][lab]) < 1e-3)
    H = r["h"]
    c.save(); c.scale(H, H)
    n = lambda q: (q[0] / H, q[1] / H)
    if who == "BEN":
        L._ben_arm(c, ch, n(sh), n(el), n(wr), b["arm_thick"], True, 0)
        I._mitten(c, ch, *n(wr), .54, 0)
    else:
        I._sleeve(c, ch, n(sh), n(el), I._between(n(wr), n(el), .11), b["arm_thick"] / .075, .004, True)
        I._mitten(c, ch, *n(wr), (b["arm_thick"] / .075) ** .62, 0)
    c.restore()


def _path(t, p0, v0):
    """ballistic arc in metres: position and velocity t seconds after p0 with velocity v0 (y down)."""
    return (p0[0] + v0[0] * t, p0[1] + v0[1] * t + .5 * G * t * t), (v0[0], v0[1] + G * t)


def _herm(u, a, ma, b, mb):
    h = (2 * u ** 3 - 3 * u * u + 1, u ** 3 - 2 * u * u + u, -2 * u ** 3 + 3 * u * u, u ** 3 - u * u)
    dh = (6 * u * u - 6 * u, 3 * u * u - 4 * u + 1, 6 * u - 6 * u * u, 3 * u * u - 2 * u)
    f = lambda w: tuple(w[0] * a[i] + w[1] * ma[i] + w[2] * b[i] + w[3] * mb[i] for i in (0, 1))
    return f(h), f(dh)


# ---- (1) Rosie grabs Ben under the arms on the upswing
GRAB_T, GRAB_IN = .95, .95


def _held_ben(t, d, air=1.):
    """Ben hanging: held under the arms from behind, both arms up and forward, legs trailing."""
    a, bk = lead(d)
    s = math.sin(TAU * .9 * t) * .012
    p = _base(d, .85, emo="scared" if air < 1 else "focused", mouth=.35, look=(.7 * d, -.5), face_roll=-d * .10,
              reach={a: (d * .285, -.79 + s), bk: (d * .235, -.86 - s)})
    p["ankles"] = {a: (-d * .015 + s, -.045), bk: (-d * .085 + s, -.070)}
    return _roll(p, .5, d)


def _hold_rosie(bx, bf, bp, br, t, d, scale, vel):
    """Rosie behind Ben, her hands IN his armpits. Returns x, floor, pose."""
    m = ppm(scale)
    pit = on_body(br, d, .115, .005)
    p = _base(d, .95, emo="focused", mouth=0., look=(.8 * d, -.4), face_roll=-d * .14, reach={"l": (0, -.6), "r": (0, -.6)})
    p["ankles"] = {lead(d)[0]: (-d * .03, -.05), lead(d)[1]: (-d * .11, -.085)}
    _roll(p, .6, d)
    _air(p, d * .30, (0, 0), vel)
    x, f = at_shoulder("ROSIE", pit[0] - d * .385 * m, pit[1] - .035 * m, p, scale)
    a, bk = lead(d)
    p = reach_to(p, "ROSIE", x, f, scale, **{bk: (pit[0] + d * .015 * m, pit[1] + .02 * m), a: (pit[0] - d * .02 * m, pit[1] - .045 * m)})
    return x, f, p


def swoop_grab(c, x, floor, t, d, scale, v0=(1.3, -6.6), draw=True):
    """Ben braces on the ground at x; Rosie dives in from behind (-d side), bottoms out low, and takes him under the
    arms on the UPswing at t = GRAB_T. From then on both follow one ballistic arc with launch speed v0 (m/s; use about
    (3, -20) for the 20 m rise). Her power is off after the grab: nothing pushes, the arc only decelerates."""
    m, H = ppm(scale), K.height("BEN", scale)
    u = t - GRAB_T
    v0 = (d * v0[0], v0[1])
    if u < 0:
        k = ease(seg(t, .15, .8))
        a, bk = lead(d)
        bp = _base(d, .85, emo="focused", look=(-.3 * d * (1 - k) + .6 * d * k, -.7), root_y=.030 * k, lean=d * .03 * k)
        bp["ankles"] = {a: (d * (.05 + .03 * k), -SOLE), bk: (-d * (.05 + .02 * k), -SOLE)}
        held = _held_ben(0., d, 0.)
        rest = {a: (d * .135, -.355), bk: (-d * .125, -.35)}
        bp["reach"] = {q: lerp(rest[q], held["reach"][q], k) for q in "lr"}
        bx, bf, vel = x, floor, (0., 0.)
    else:
        (ox, oy), (vx, vy) = _path(u, (0., 0.), v0)
        k = ease(seg(u, 0., .25))
        bp = _held_ben(u, d)
        if k < 1:
            pre = swoop_grab(c, 0, 0, GRAB_T - 1e-4, d, scale, draw=False)["bp"]
            for key in ("reach", "ankles"):
                bp[key] = {q: lerp(pre[key][q], bp[key][q], k) for q in "lr"}
            bp["root_y"] = pre["root_y"] * (1 - k); bp["lean"] = pre["lean"] * (1 - k)
        _air(bp, d * .10 * k)
        bx, bf, vel = x + ox * m, floor + oy * m, (vx / hm("ROSIE"), vy / hm("ROSIE"))
    if not draw:
        return dict(bp=bp)
    br = probe("BEN", bx, bf, bp, t, scale)
    rx, rf, rp = _hold_rosie(bx, bf, bp, br, t, d, scale, vel)
    if u < 0:                                                  # the swoop: a curve that ends in the hold, moving at v0
        w = clamp(1 + u / GRAB_IN)
        hp = K.hip_of("ROSIE", rx, rf, K.height("ROSIE", scale), rp)
        T = GRAB_IN
        (px, py), (dx, dy) = _herm(w, (hp[0] - d * 3.6 * m, hp[1] - 2.0 * m), (d * 5.2 * m * T, 3.0 * m * T), hp, (d * 2.6 * m * T, -3.6 * m * T))
        def low(yy):                                           # soft floor: her hips never get lower than .46 m
            return .46 + .10 * math.log1p(math.exp(min(40., ((floor - yy) / m - .46) / .10)))
        off1 = low(hp[1]) - (floor - hp[1]) / m
        path = lambda ww: (lambda P: (P[0][0], floor - (low(P[0][1]) - off1 * ww ** 6) * m))(
            _herm(ww, (hp[0] - d * 3.6 * m, hp[1] - 2.0 * m), (d * 5.2 * m * T, 3.0 * m * T), hp, (d * 2.6 * m * T, -3.6 * m * T)))
        px, py = path(w)
        qa, qb = path(max(0., w - .01)), path(min(1., w + .01))
        dx, dy = (qb[0] - qa[0]) / .02, (qb[1] - qa[1]) / .02
        ang = math.atan2(d * dx, -dy) * d                      # body angle from upright along the path
        k = ease(seg(w, .74, 1.))
        fp = _fly_pose(d, "ROSIE", t, "both")
        q = dict(rp)
        for key in ("reach", "ankles"):
            q[key] = {s: lerp(fp[key][s], rp[key][s], k) for s in "lr"}
        q.update(emo="focused", mouth=0., face_roll=lerp(-d * 1.05, rp["face_roll"], k), motion_yaw=lerp(fp["motion_yaw"], rp["motion_yaw"], k),
                 _rot=lerp(ang, rp["_rot"], k), _vel=(dx / T / m / hm("ROSIE"), dy / T / m / hm("ROSIE")))
        rp = q
        ox, oy = K.hip_of("ROSIE", 0., 0., K.height("ROSIE", scale), rp)
        rx, rf = px - ox, py - oy
        rp["_cape_floor"] = floor
    a, bk = lead(d)
    rigs = {"BEN": K.draw(c, "BEN", bx, bf, bp, t, scale), "ROSIE": K.draw(c, "ROSIE", rx, rf, rp, t, scale)}
    if u >= 0:                                                 # Ben's near upper arm lies over her hand
        redraw_arm(c, "BEN", rigs["BEN"], bk)
    rigs["glow"] = 1. if u < 0 else 0.
    return rigs


# ---- (2) Ben catches Blaze's wrist
CATCH_T = .7


def wrist_catch(c, x, floor, t, d, scale, rosie=True, fall=True):
    """In the eye: Ben comes up from below (with Rosie holding him), reaches, and closes his hand ON Blaze's wrist at
    t = CATCH_T; the flames in Blaze's hands die, his face opens. After 1.5 s the three start to fall together.
    x, floor = Ben's floor point at the catch."""
    m = ppm(scale)
    rise = (1 - ease(seg(t, 0., CATCH_T))) ** 1.4
    drop = .5 * G * max(0., t - 1.5) ** 2 if fall else 0.
    bx, bf = x - d * .35 * rise * m, floor + (1.15 * rise + drop) * m
    vy = -2.2 * rise + (G * max(0., t - 1.5) / 1.3 if fall else 0.)
    a, bk = lead(d)
    k = ease(seg(t, .25, CATCH_T))
    bp = _held_ben(t, d)
    bp.update(emo="focused" if t < 1.5 else "scared", mouth=.4)
    _air(bp, d * .10)
    br = probe("BEN", bx, bf, bp, t, scale)
    sh = [q[0] for q in br["arms"]]
    sx, sy = (sh[0][0] + sh[1][0]) / 2, (sh[0][1] + sh[1][1]) / 2
    wrist = (x + d * .43 * m + (sx - bx), floor + drop * m + (sy - bf) - .20 * m)      # fixed in the air until the fall
    # Blaze: opens from the curl, the arm on Ben's side comes down to him
    o = ease(seg(t, .15, CATCH_T))
    e = -d
    za, zb = lead(e)
    cu = curl(t, e, "BLAZE")
    zp = _base(e, .75, emo="scared" if t < CATCH_T + .15 else "shock", mouth=.9 - .5 * o, look=(.8 * e, .5), lean=e * .10)
    leg = K.CAST["BLAZE"]["body"]["leg_len_ratio"]
    zp["ankles"] = {q: lerp(cu["ankles"][q], (e * (.06 if q == za else -.02), -.10 if q == za else -.06), o) for q in "lr"}
    if o < .6:
        zp["knees"] = {q: lerp(cu["knees"][q], (e * .09, -leg * .55), o / .6) for q in "lr"}
    zp["reach"] = {za: (e * .28, -.55), zb: cu["reach"][zb]}      # the other hand stays clamped on his head
    _air(zp, cu["_rot"] * (1 - o), (0, 0), (0., 1.4 * (1 - o) + vy))
    zp["smoke"] = seg(t, CATCH_T, CATCH_T + .2)
    zx, zf = at_shoulder("BLAZE", wrist[0] + d * .33 * m, wrist[1] - .30 * m, zp, scale)
    away = (1 - o) * .10 * m
    hand = (wrist[0] - d * .045 * m, wrist[1] + .050 * m)
    zp = reach_to(zp, "BLAZE", zx, zf, scale, **{za: lerp((hand[0], hand[1] - .25 * m), hand, o)})
    zr0 = probe("BLAZE", zx, zf, zp, t, scale)
    arm = next(q for q in zr0["arms"] if math.dist(q[2], zr0["hands"][za]) < 1e-3)
    grip = lerp(arm[2], arm[1], .24)
    bp = reach_to(bp, "BEN", bx, bf, scale, **{a: lerp((bx + (sx - bx) + d * .36 * m, sy - .10 * m), grip, k)})
    rigs = {"BLAZE": K.draw(c, "BLAZE", zx, zf, zp, t, scale)}
    if rosie:
        br = probe("BEN", bx, bf, bp, t, scale)
        rx, rf, rp = _hold_rosie(bx, bf, bp, br, t, d, scale, (0., vy))
        if t > 1.5:
            rp.update(emo="scared", mouth=.5)
    rigs["BEN"] = K.draw(c, "BEN", bx, bf, bp, t, scale)
    if rosie:
        rigs["ROSIE"] = K.draw(c, "ROSIE", rx, rf, rp, t, scale)
        redraw_arm(c, "BEN", rigs["BEN"], bk)
    hx, hy = rigs["BEN"]["hands"][a]                            # fingers closed round the wrist
    if k > .97:
        w = K._unit(arm[1][0] - arm[2][0], arm[1][1] - arm[2][1])
        H = K.height("BEN", scale)
        c.save(); c.translate(hx, hy); c.rotate(math.atan2(w[1], w[0]))
        for j in range(3):
            I.rrect(c, (-.028 + .019 * j) * H, -.036 * H, .017 * H, .064 * H, .008 * H)
            K._rgb(c, K.CAST["BEN"]["skin"]); c.fill_preserve(); K._rgb(c, "6b4a3c"); c.set_line_width(_lw(H, .0035)); c.stroke()
        c.restore()
    rigs["grip"] = grip
    return rigs


# ---- (3) three kids land on the bouncy castle
CASTLE_TOP = .84                    # resting surface height of rz_fx.castle's front pillows (m)


def bounce(t, h0, hs=(1.5, .55)):
    """height above the resting surface, vertical speed (down +) and squash 0..1 of a body dropped from h0 metres:
    first impact, two bounces, rest. DIP = how far the cushion gives."""
    DIP, tt = .34, math.sqrt(2 * h0 / G)
    if t < tt:
        return h0 - .5 * G * t * t, G * t, 0.
    t -= tt
    for i, h in enumerate(tuple(hs) + (0.,)):
        td = .34 - .05 * i
        amp = DIP * (1., .62, .34)[i]
        if h == 0.:
            q = math.exp(-5 * t) * math.cos(11 * t)
            return -amp * .55 * abs(math.sin(min(t * 9, math.pi / 2))) * (.45 + .55 * q), 0., .5 * math.exp(-3 * t)
        if t < td:
            return -amp * math.sin(math.pi * t / td), G * .2 * math.cos(math.pi * t / td), math.sin(math.pi * t / td)
        t -= td
        v = math.sqrt(2 * G * h)
        if t < 2 * v / G:
            return v * t - .5 * G * t * t, -v + G * t, 0.
        t -= 2 * v / G
    return 0., 0., 0.


CASTLE_KIDS = (("ROSIE", -1.12, .10, 1), ("BEN", .02, .0, 1), ("BLAZE", 1.18, .06, -1))


def castle_fall(c, x, floor, t, d, scale, h0=4., props=True):
    """Rosie, Ben and Blaze fall from h0 m, sink into the castle, bounce twice and end sitting on it, facing each other.
    floor = the ground under the castle; the cushion gives under each of them (rigs['squash'] for the set's castle)."""
    m = ppm(scale)
    st = [(w, dx * d, bounce(t - lag, h0) if t > lag else (h0, 0., 0.), f * d) for w, dx, lag, f in CASTLE_KIDS]
    sq = max(s[2][2] for s in st)
    if props:
        X.castle(c, x, floor, m, 1., sq * .55, "back")
    rigs = {}
    for w, dx, (h, v, s), e in st:
        H = K.height(w, scale)
        rest = t > 3.6
        up = clamp((h - .05) / .5) if h > 0 else 0.
        p = _floor_sit(e, w, up)
        a, bk = lead(e)
        if up < 1:                                             # on the cushion: hands sink in beside the hips
            p["reach"][a] = lerp((e * .19, -.115), p["reach"][a], up)
        rot = e * (-.34 * up * math.sin(t * 2.3 + dx) - .06)
        p.update(emo="scared" if t < 1.6 else ("shock" if w == "BLAZE" else "happy"), mouth=.8 if h > .1 else .35, look=(.6 * e, -.2))
        if w == "BLAZE":
            p["soot"] = 1.
        _air(p, rot if up else e * -.06, (0, 0), (0., v / hm(w)))
        bottom = floor - CASTLE_TOP * m - h * m
        fl = bottom + .010 * H
        p["_cape_floor"] = floor - (CASTLE_TOP - .28 * s) * m if h < .6 else None
        rigs[w] = K.draw(c, w, x + dx * m, fl, p, t, scale)
    if props:
        front = _castle_front(x, floor, m, [(x + s[1] * m, -min(0., s[2][0])) for s in st])
        front(c)
    rigs["squash"] = sq
    return rigs


def _castle_front(x, floor, m, loads):
    """front pillows that dip exactly under each body (same colours as rz_fx.castle)."""
    cols = ("ed4143", "ff912c", "ffcb45", "68d37e", "4bcde4", "ac75da")

    def fn(c):
        for i in range(15):
            px = x + (i - 7) * .52 * m
            dip = max([dp * math.exp(-((px - lx) / (.62 * m)) ** 2) for lx, dp in loads] + [0.])
            h = (.97 - .10 - .75 * dip) * m
            I.rrect(c, px - .28 * m, floor - h, .56 * m, h, .20 * m); K._rgb(c, cols[i % 6]); c.fill_preserve()
            K._rgb(c, INK); c.set_line_width(max(1.2, .03 * m)); c.stroke()
            K._line(c, [(px - .11 * m, floor - h + .13 * m), (px + .06 * m, floor - h + .13 * m)], "fffbea", .055 * m, .62)
    return fn


# ---- (4) the finale: she stops flying 3 m out and he catches her
FIN_CUT, FIN_CATCH = .75, 1.25
HUG_DX, HUG_LIFT = .275, .47         # metres: chest to chest, Rosie's feet above the floor while he holds her


def _hug_poses(x, floor, d, scale, lift, k, t, emo="happy", stand=0., dx=None, partner="ROSIE"):
    """Ben (at x, facing d) holding Rosie (facing -d) against his chest, her feet `lift` m up. k closes the arms.
    stand 0..1 = she is on her own feet: heads side by side, both faces turned a little to us.
    Returns ben pose, (rosie x, floor, pose)."""
    m = ppm(scale)
    a, bk = lead(d)
    e = -d
    ea, eb = lead(e)
    bp = _base(d, 1.0, emo=emo, lean=-d * .05 * k, look=(.4 * d, -.3), mouth=.3 if emo == "happy" else 0., face_roll=-d * .06 * k)
    bp["ankles"] = {a: (d * .045, -SOLE), bk: (-d * .085, -SOLE)}
    bp["root_y"] = .012 * k
    rp = _base(e, 1.0, emo=emo, mouth=.35 if emo == "happy" else 0., look=(.4 * e, .2), face_roll=e * .08, lean=e * .06)
    rp["ankles"] = {ea: (-e * .055, -.070), eb: (-e * .125, -.115)}          # legs swing back
    _roll(rp, .65, e)
    rx, rf = x + d * lerp(HUG_DX, .43, stand) * m if dx is None else x + d * dx * m, floor - lift * m
    if stand > 0:
        sa = I._rest_ankles(rp["motion_yaw"])
        rp["ankles"] = {q: lerp(rp["ankles"][q], (sa[q][0], -SOLE), stand) for q in "lr"}
        rp["foot_roll"] = {q: rp["foot_roll"][q] * (1 - stand) for q in "lr"}
        rp["face_yaw"], bp["face_yaw"] = lerp(e * 1.0, e * .30, stand), lerp(d * 1.0, d * .45, stand)
        rp["lean"] = e * lerp(.06, .10, stand); bp["lean"] = lerp(bp["lean"], d * .07, stand * k)
        rp["face_roll"], bp["face_roll"] = e * lerp(.08, -.02, stand), d * lerp(-.06, .02, stand)
    rp.update(_mq_air=True, no_shadow=True)
    br, rr = probe("BEN", x, floor, bp, t, scale), probe("ROSIE", rx, rf, rp, t, scale)
    back = on_body(rr, e, .175, -.055)
    back2 = on_body(rr, e, .245, -.050)
    ho = {a: (d * .30, -.62), bk: (d * .27, -.55)}                           # his arms held out, waiting
    full = reach_to(bp, "BEN", x, floor, scale, **{bk: back, a: back2})
    bp["reach"] = {q: lerp(ho[q], full["reach"][q], k) for q in "lr"}
    nape = on_body(br, d, .020, -.060)
    sh = on_body(br, d, .055, .010)
    fr = reach_to(rp, "ROSIE", rx, rf, scale, **{ea: nape, eb: sh})
    rp["reach"] = {q: lerp((e * (.27 if q == ea else .24), -.70 if q == ea else -.62), fr["reach"][q], k) for q in "lr"}
    return bp, (rx, rf, rp)


def finale(c, x, floor, t, d, scale, h=1.0, clearance=0., arm_in_front=True):
    """Ben stands at x facing d with open arms; Rosie flies straight at him from the d side, switches off on purpose 3 m
    out (t = FIN_CUT) and falls the rest of the way into his arms (t = FIN_CATCH); he takes the swing back, they hug
    with her feet off the floor, and from 2.6 s he sets her down."""
    m = ppm(scale)
    e = -d
    hr = hm("ROSIE")
    k = ease(seg(t, FIN_CATCH - .10, FIN_CATCH + .22))
    down = ease(seg(t, 2.6, 3.1))
    lift = HUG_LIFT * (1 - down) + .012 * math.sin(6 * (t - FIN_CATCH)) * math.exp(-3 * max(0, t - FIN_CATCH)) * (t > FIN_CATCH)
    sway = d * -.05 * m * math.sin(math.pi * seg(t, FIN_CATCH, FIN_CATCH + .6))      # one small lean back, feet planted
    bp, (rx, rf, rp) = _hug_poses(x, floor, d, scale, max(lift, .0), k, t, stand=down)
    bp["lean"] = bp.get("lean", 0.) - d * .09 * math.sin(math.pi * seg(t, FIN_CATCH, FIN_CATCH + .6))
    if t < FIN_CATCH:
        bp.update(emo="smile" if t < .5 else "shock", mouth=.2 if t < .5 else .4, look=(.9 * d, -.35))
        w = ease(seg(t, .2, .9))
        a, bk = lead(d)
        bp["reach"] = {q: lerp({a: (d * .135, -.355), bk: (-d * .125, -.35)}[q], bp["reach"][q], w) for q in "lr"}
        T = FIN_CATCH - FIN_CUT
        v = (3. - HUG_DX) / T                                   # she keeps her speed: 3 m in T seconds
        y0 = -(HUG_LIFT + .5 * G * T * T * .62 + clearance)
        hp = K.hip_of("ROSIE", rx, rf, K.height("ROSIE", scale), rp)
        if t < FIN_CUT:
            dx, dy, vy = v * (FIN_CATCH - t), (y0 + HUG_LIFT), 0.
        else:
            q = t - FIN_CUT
            dx, dy = v * (T - q), (y0 + HUG_LIFT) * (1 - (q / T) ** 2)
            vy = G * q
        fp = _fly_pose(e, "ROSIE", t, "both")
        b = ease(seg(t, FIN_CUT, FIN_CATCH))
        tr = lambda kk: {s: lerp(fp[kk][s], rp[kk][s], b) for s in "lr"}
        q = dict(rp, reach=tr("reach"), ankles=tr("ankles"), foot_roll=tr("foot_roll"), motion_yaw=lerp(fp["motion_yaw"], rp["motion_yaw"], b),
                 face_roll=lerp(fp["face_roll"], rp["face_roll"], b), lean=lerp(0., rp["lean"], b), emo="happy", mouth=.6)
        _air(q, e * CRUISE * (1 - b), (0, 0), (e * v / hr, vy / hr))
        ox, oy = K.hip_of("ROSIE", 0, 0, K.height("ROSIE", scale), q)
        rp, rx, rf = q, hp[0] + d * dx * m - ox, hp[1] + dy * m - oy
    elif t < FIN_CATCH + .7:
        u = t - FIN_CATCH
        rp["_vel"] = (e * 4 * math.exp(-5 * u), 1.5 * math.exp(-4 * u))
    if down >= 1:
        rp.pop("_mq_air", None); rp.pop("no_shadow", None)
    rigs = {"ROSIE": K.draw(c, "ROSIE", rx, rf, rp, t, scale)}
    rigs["BEN"] = K.draw(c, "BEN", x, floor, bp, t, scale)
    if arm_in_front and k > .5:                                 # her near arm goes over his shoulder
        redraw_arm(c, "ROSIE", rigs["ROSIE"], lead(e)[1])
    rigs["glow"] = 1. if t < FIN_CUT else 0.
    return rigs


# ---- (5) little Ben hugs floating little Rosie
LIT_HUG, LIT_DROP = .85, 1.45


def little_hug(c, x, floor, t, d, scale, lift=.42):
    """Little Rosie floats at x (feet `lift` m up) in her towel cape; little Ben runs at her from the -d side and hugs her
    (t = LIT_HUG); her power goes out (LIT_DROP), she slips through his arms onto the floor and holds her arm, crying;
    he stands frozen with his hands up."""
    m = ppm(scale)
    e = -d
    a, bk = lead(d)
    ea, eb = lead(e)
    stop = x - d * .31 * m                                       # where Ben ends up
    Hb = K.height("LBEN", scale)
    fall = seg(t, LIT_DROP, LIT_DROP + math.sqrt(2 * lift / G) + .02)
    # Rosie
    if t < LIT_DROP:
        rp = hover(t, e, "LROSIE", "happy")
        rp.update(mouth=.5, motion_yaw=e * .85)
        k = ease(seg(t, LIT_HUG - .05, LIT_HUG + .2))
        rx, rf = x, floor - (lift + rp["_off"][1] * .5 * (1 - k)) * m
        rp["reach"] = {ea: lerp((e * .24, -.60), (e * .255, -.52), k), eb: lerp((e * .20, -.52), (e * .235, -.455), k)}
        rp["_vel"] = (e * .4, -.1)
    else:
        rp = _floor_sit(e, "LROSIE", .55 * (1 - fall))
        hv = hover(LIT_DROP, e, "LROSIE")
        q = ease(min(1., fall * 1.6))
        for key in ("ankles",):
            rp[key] = {s: lerp(hv[key][s], rp[key][s], q) for s in "lr"}
        rp["root_y"] = rp["root_y"] * q
        rx = x + d * .20 * m * ease(fall)
        rf = floor - lift * (1 - fall ** 2) * m
        s = .004 * math.sin(TAU * 4 * t)
        hold = {ea: (e * .125, -.40 + rp["root_y"] * 1. - .02), eb: (e * .015, -.455 + rp["root_y"] - .02 + s)}  # one hand on the other forearm
        rp["reach"] = {k_: lerp(rp["reach"][k_], hold[k_], ease(seg(t, LIT_DROP + .35, LIT_DROP + .7))) for k_ in "lr"}
        rp.update(emo="shock" if t < LIT_DROP + .45 else "cry", mouth=.6, look=(.4 * e, .3))
        if fall < 1:
            rp.update(_mq_air=True, no_shadow=True)
        rp["_vel"] = (0., 2.6 * fall * (1 - seg(t, LIT_DROP + .3, LIT_DROP + .7)))
        rp["_cape_floor"] = floor
    # Ben: runs with the real gait and stops at the hug distance
    if t < LIT_HUG - .12:
        T = LIT_HUG - .12
        bp = run(t, d, "LBEN", emo="happy")
        bp["mouth"] = .7
        bx = stop - (run(T, d, "LBEN")["travel"] - bp["travel"]) * Hb
        ka = seg(t, T - .22, T)
        if ka > 0:
            bp["reach"] = {a: (d * lerp(.20, .28, ka), -.58), bk: (d * lerp(.12, .25, ka), -.55)}
            bp.pop("la", None); bp.pop("ra", None)
    else:
        bx = stop
        k = ease(seg(t, LIT_HUG - .12, LIT_HUG + .1)) * (1 - ease(seg(t, LIT_DROP, LIT_DROP + .15)))
        bp = _base(d, .95, emo="happy", mouth=.4, lean=d * .05 * k, look=(.5 * d, -.4), face_yaw=d * lerp(.95, .45, k))
        o = ease(seg(t, LIT_DROP + .05, LIT_DROP + .3))
        if t < LIT_DROP:
            rr = probe("LROSIE", rx, rf, rp, t, scale)
            full = reach_to(bp, "LBEN", bx, floor, scale, **{bk: on_body(rr, e, .21, -.075), a: on_body(rr, e, .29, -.07)})
            bp["reach"] = {q: lerp({a: (d * .28, -.58), bk: (d * .25, -.55)}[q], full["reach"][q], k) for q in "lr"}
        else:                                                    # his arms are suddenly empty
            bp["reach"] = {a: lerp((d * .27, -.55), (d * .225, -.62), o), bk: lerp((d * .25, -.52), (d * .10, -.60), o)}
            bp.update(emo="shock", mouth=.5, look=(.6 * d, .8), lean=-d * .06 * o, fx={"shockwhite"} if t < LIT_DROP + .6 else {"sweat"})
    rigs = {"LROSIE": K.draw(c, "LROSIE", rx, rf, rp, t, scale)}
    rigs["LBEN"] = K.draw(c, "LBEN", bx, floor, bp, t, scale)
    return rigs                                                  # her arms go round BEHIND his head: his face stays free


def write_sorry(c, x, floor, t, d, scale):
    """little Ben kneels beside sitting little Rosie and writes SORRY on her arm cast in green crayon (the crayon tip
    stays on the plaster). x = Rosie."""
    m = ppm(scale)
    e = -d
    a, bk = lead(d)
    ea, eb = lead(e)
    rp = _floor_sit(e, "LROSIE", 0.)
    ry = rp["root_y"]
    rp.update(emo="sad", look=(.6 * e, .6), lean=0.)
    rp["reach"] = {ea: (e * .30, -.50 + ry), eb: (-e * .10, -.07)}
    rp["elbows"] = {ea: (e * .135, -.50 + ry)}
    rp["ankles"] = {q: (v[0] * .55, v[1]) for q, v in rp["ankles"].items()}       # knees up a little, feet clear of Ben
    rp["cast"] = ea
    rp["_cape_floor"] = floor
    rr = probe("LROSIE", x, floor, rp, t, scale)
    arm = next(q for q in rr["arms"] if math.dist(q[2], rr["hands"][ea]) < 1e-3)
    u = (t * .5) % 1
    tip = lerp(arm[2], arm[1], .20 + .5 * u)
    tip = (tip[0], tip[1] - (.018 + .010 * math.sin(TAU * 5 * t)) * m)
    bx = x - d * .60 * m
    bp = B.kneel(d, "LBEN", "sad", {a: (d * .2, -.4), bk: (d * .02, -.30)})
    bp.update(lean=d * .12, look=(.7 * d, .5))
    hand = (tip[0] - d * .055 * m, tip[1] - .055 * m)
    bp = reach_to(bp, "LBEN", bx, floor, scale, **{a: hand})
    rigs = {"LROSIE": K.draw(c, "LROSIE", x, floor, rp, t, scale), "LBEN": K.draw(c, "LBEN", bx, floor, bp, t, scale)}
    hx, hy = rigs["LBEN"]["hands"][a]
    K._line(c, [(hx - d * .02 * m, hy - .02 * m), (hx + d * .055 * m, hy + .055 * m)], "1f6a34", .026 * m)
    K._line(c, [(hx - d * .02 * m, hy - .02 * m), (hx + d * .055 * m, hy + .055 * m)], "3fae5c", .017 * m)
    _hand(c, "LBEN", rigs["LBEN"], a)
    return rigs


# ---- the strength twins
DROP_T = 1.0


def twins_lift(c, x, floor, t, d, scale, props=True, floor_spill=False):
    """the twins hold a vending machine lying across their raised hands, one at each end, glaring at each other; at
    DROP_T their strength goes out: it slams down between them and they jump back. x = its middle."""
    m = ppm(scale)
    H = K.height("TWINA", scale)
    half = .935 * m                                              # the machine is 1.87 m long
    fallm = .5 * G * max(0., t - DROP_T) ** 2
    hold_y = .945 * H
    y = min(hold_y - 0., fallm * m)
    down = y >= hold_y
    ti = DROP_T + math.sqrt(2 * hold_y / m / G)
    jolt = ease(seg(t, DROP_T + .10, DROP_T + .35))
    sh = .004 * H * math.sin(t * 40) * (t < DROP_T)
    rigs = {}
    for w, sd in (("TWINA", -d), ("TWINB", d)):
        e = -sd
        a, bk = lead(e)
        px = x + sd * (half + .150 * H)
        p = _base(e, .55, emo="angry" if t < DROP_T else "shock", mouth=.45 if t < DROP_T else .6, look=(.9 * e, -.1 if t < DROP_T else .6),
                  root_y=.012 * (1 - jolt), root_x=-e * .025 * jolt, lean=-e * .09 * jolt, arms_back=jolt < .3)
        up = {a: (e * .235, -.945), bk: (e * .165, -.940)}
        off = {a: (e * .24, -.62), bk: (e * .11, -.585)}
        p["reach"] = {q: lerp(up[q], off[q], jolt) for q in "lr"}
        p["reach"] = {q: (v[0], v[1] + sh / H) for q, v in p["reach"].items()}
        rigs[w] = K.draw(c, w, px, floor, p, t, scale)
    if props:
        c.save()                                                 # upright machine turned on its side
        shake = .02 * m * math.exp(-7 * (t - ti)) * math.sin(50 * (t - ti)) if down else 0.
        c.translate(x - half, floor - hold_y + y + sh + shake); c.rotate(math.pi / 2)
        c.translate(-.47 * m, 0)
        X.vending(c, 0, 0, m, 0)
        c.restore()
        if t < DROP_T + .10:
            for w, sd in (("TWINA", -d), ("TWINB", d)):
                _hand(c, w, rigs[w], "l"); _hand(c, w, rigs[w], "r")
        if down:
            u = t - ti
            for j in range(9):                                   # free chocolate
                q = clamp(u * 1.8 - j * .06)
                if q > 0:
                    sx = x + (j - 4) * .17 * m + math.sin(j * 5) * .1 * m * q
                    sy = floor + (.05 + .022 * (j % 3)) * m * q - .30 * m * math.sin(math.pi * q)
                    if floor_spill:
                        sy = floor + m * (.045 + (.05 + .026 * (j % 3)) * q)
                    c.save(); c.translate(sx, sy); c.rotate(math.sin(j * 7) * .5 + 3 * (1 - q))
                    I.rrect(c, -.07 * m, -.022 * m, .14 * m, .044 * m, .008 * m); K._rgb(c, ("713623", "c03a4a", "d9a03a")[j % 3]); c.fill_preserve()
                    K._rgb(c, INK); c.set_line_width(max(1, .007 * m)); c.stroke(); c.restore()
    rigs["impact"] = ti
    return rigs


def hug(c, x, floor, t, d, scale, k=None, emo="happy"):
    """standing hug of Ben and Rosie: both on their feet, a step together, heads side by side. x = the middle."""
    m = ppm(scale)
    k = ease(seg(t, .1, .9)) if k is None else k
    gap = lerp(.66, .43, k)
    e = -d
    bx = x - d * gap * .5 * m
    bp, (rx, rf, rp) = _hug_poses(bx, floor, d, scale, 0., 1., t, emo, 1., gap)
    a, bk = lead(d)
    ea, eb = lead(e)
    rest = lambda f: {lead(f)[0]: (f * .20, -.50), lead(f)[1]: (f * .10, -.47)}
    open_ = lambda f: {lead(f)[0]: (f * .27, -.62), lead(f)[1]: (f * .24, -.56)}
    for p, f in ((bp, d), (rp, e)):
        o, r0 = open_(f), rest(f)
        p["reach"] = {q: lerp(lerp(r0[q], o[q], min(1., k * 2)), p["reach"][q], ease(seg(k, .5, 1.))) for q in "lr"}
    rp.pop("_mq_air", None); rp.pop("no_shadow", None)
    rigs = {"ROSIE": K.draw(c, "ROSIE", rx, rf, rp, t, scale), "BEN": K.draw(c, "BEN", bx, floor, bp, t, scale)}
    return rigs


class Pair:
    def __init__(self, fn, dur, who, key=(), note=""):
        self.fn, self.dur, self.who, self.key, self.note = fn, dur, who, key, note


PAIRS = {
    "swoop_grab": Pair(swoop_grab, 2.0, ("BEN", "ROSIE"), (.35, .75, .95, 1.5)),
    "wrist_catch": Pair(wrist_catch, 2.0, ("BEN", "BLAZE", "ROSIE"), (.0, .45, .8, 1.8)),
    "castle_fall": Pair(castle_fall, 4.0, ("ROSIE", "BEN", "BLAZE"), (.6, 1.08, 1.6, 3.9)),
    "finale": Pair(finale, 3.3, ("BEN", "ROSIE"), (.45, 1.0, 1.7, 3.2)),
    "little_hug": Pair(little_hug, 2.8, ("LBEN", "LROSIE"), (.4, 1.2, 1.65, 2.6)),
    "write_sorry": Pair(write_sorry, 2.0, ("LBEN", "LROSIE"), (.3, 1.4)),
    "twins_lift": Pair(twins_lift, 2.4, ("TWINA", "TWINB"), (.4, 2.1)),
    "hug": Pair(hug, 1.6, ("BEN", "ROSIE"), (.3, 1.4)),
}


def pair(c, name, x, floor, t=0., d=1, scale=1., **kw):
    """Draw a two/three-person action. Returns {who: rig, ...}."""
    return PAIRS[name].fn(c, x, floor, t, d, scale, **kw)
