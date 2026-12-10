"""Acting library for the IFNation rig (engine sprint 2026-12-10).

Every function returns a pose dict for ifnlib.draw_char. All poses set motion_yaw so the rig's IK is on
(hand targets `reach`, planted `ankles`, `lean`, `root_y`). Units: fractions of standing height Hs, measured
from the character's floor point; y is negative upward. Body landmarks (standing): head centre -.85, shoulders -.665,
chest -.55, belly -.45, hips -.36, knees -.18.
`d` = facing direction: +1 faces screen right, -1 screen left. `t` = seconds (for loops), `k` = 0..1 (one-shot).
Use with a fixed character height; combine with face params (emo, mouth, look) which callers may override.
"""
import math
from ifnlib import clamp, ease, _rest_ankles

TAU = math.tau


def _base(d, yaw=.35, **kw):
    p = {"motion_yaw": yaw * d, "look": (.6 * d, 0.)}
    p.update(kw)
    return p


def _wob(t, f=1., a=1.):
    return math.sin(TAU * f * t) * a


def merge(*poses, **over):
    """Combine poses left to right (later wins), then apply keyword overrides."""
    out = {}
    for p in poses:
        out.update(p)
    out.update(over)
    return out


# ------------------------------------------------------------ talking & arguing
def talk(t, d=1, energy=.5):
    """Conversational beat gestures: one hand opens and closes in front of the chest."""
    b = .5 + .5 * math.sin(TAU * 1.3 * t)
    return _base(d, .3, emo="smile", mouth=.4 + .4 * energy * b,
                 reach={"r" if d > 0 else "l": (d * (.17 + .07 * energy * b), -.5 - .05 * b)},
                 lean=.02 * d * b, look=(.6 * d, -.05))


def shout(t=0., d=1, at=None):
    """Furious shouting: torso thrown forward, fists pumped down-back, head pushes out, mouth wide."""
    pulse = .5 + .5 * math.sin(TAU * 3.2 * t)
    return _base(d, .45, emo="angry", mouth=.85 + .15 * pulse, lean=d * (.17 + .03 * pulse),
                 shrug=.012, head_x=d * .025,
                 reach={"l": (-.20 - d * .06, -.36), "r": (.20 - d * .06, -.36)} if at is None else
                       {"r" if d > 0 else "l": (d * .34, -.62 - .03 * pulse), "l" if d > 0 else "r": (-d * .08, -.38)},
                 look=(.9 * d, -.15), elbow={"l": 1, "r": -1})


def plead(t=0., d=1):
    """Begging / 'please listen': both hands open toward the other person, head tilted, sad brows."""
    b = .5 + .5 * math.sin(TAU * 1.1 * t)
    return _base(d, .4, emo="sad", mouth=.45, lean=d * .06,
                 reach={"l": (d * .22, -.52 + .02 * b), "r": (d * .30, -.50 + .02 * b)}, look=(.8 * d, -.2))


def offer(d=1, height=-.55, dist=.34):
    """Holding something out at arm's length (money, a cup, a necklace)."""
    return _base(d, .5, emo="smile", lean=d * .04,
                 reach={"r" if d > 0 else "l": (d * dist, height)}, look=(.8 * d, .1))


def refuse(t=0., d=1):
    """Palm up 'stop' / pushing something back: arm straight forward, body leans back."""
    return _base(d, .45, emo="sad", lean=-d * .06,
                 reach={"r" if d > 0 else "l": (d * .36, -.6)}, look=(.8 * d, 0.))


def arms_crossed(d=1, emo="angry"):
    """Cold / stubborn: forearms folded over the chest, chin up."""
    return _base(d, .25, emo=emo, lean=-d * .03,
                 reach={"l": (.07, -.53), "r": (-.07, -.51)}, elbow={"l": -1, "r": 1}, look=(.5 * d, -.25))


def hands_on_hips(d=1, emo="angry"):
    """Bossy / proud stance."""
    return _base(d, .2, emo=emo, reach={"l": (-.15, -.40), "r": (.15, -.40)},
                 elbow={"l": -1, "r": 1}, look=(.4 * d, -.15))


def shrug(d=1):
    return _base(d, .2, emo="neutral", mouth=.2, shrug=.0,
                 reach={"l": (-.24, -.56), "r": (.24, -.56)}, elbow={"l": 1, "r": -1}, look=(.4 * d, -.1))


# ------------------------------------------------------------ feelings in the body
def hands_on_head(t=0., d=1, emo="shock"):
    """Disbelief / panic: both hands grab the sides of the head."""
    s = _wob(t, 2.5, .006)
    return _base(d, .12, emo=emo, mouth=.8, reach={"l": (-.16, -.88 + s), "r": (.16, -.88 - s)},
                 elbow={"l": 1, "r": -1}, look=(0., -.25))


def cover_face(t=0., d=1):
    """Shame / sobbing: both hands over the face, head bowed, shoulders shaking."""
    pulse = _wob(t, 3.8, 1.)
    return _base(d, .15, emo="cry", lean=d * .05, shrug=.006 * pulse, head_x=d * .01,
                 reach={"l": (-.05 + d * .03, -.82), "r": (.06 + d * .03, -.82)},
                 elbow={"l": -1, "r": 1}, look=(0., .9))


def wipe_tears(t=0., d=1):
    """One fist rubs an eye, the other hangs; sniffing bob."""
    rub = _wob(t, 2.2, .02)
    return _base(d, .25, emo="cry", mouth=.4, lean=d * .03,
                 reach={"r" if d > 0 else "l": (d * .06 + rub, -.86)}, look=(.4 * d, .6))


def hug_self(t=0., d=1, emo="scared"):
    """Cold / scared / lonely: arms wrapped around the body, small shiver."""
    s = _wob(t, 9., .004)
    return _base(d, .15, emo=emo, root_y=.0, shrug=.01, head_x=s,
                 reach={"l": (.09, -.52), "r": (-.09, -.50)}, elbow={"l": -1, "r": 1}, look=(.2 * d, .3))


def fists_clenched(t=0., d=1):
    """Holding in anger: arms rigid at the sides, fists balled, shoulders up, trembling."""
    s = _wob(t, 11., .003)
    return _base(d, .2, emo="angry", shrug=.015, head_x=s,
                 reach={"l": (-.17, -.36), "r": (.17, -.36)}, elbow={"l": -1, "r": 1}, look=(.6 * d, 0.))


def slump(d=1):
    """Defeated: shoulders down, head hangs, arms dead."""
    return _base(d, .2, emo="sad", lean=d * .07, head_x=d * .015,
                 reach={"l": (-.14 + d * .02, -.34), "r": (.14 + d * .02, -.34)}, look=(.2 * d, 1.))


def look_down_shame(d=1):
    """Guilt: hands behind the back, head down, eyes away."""
    return _base(d, .3, emo="shame", lean=d * .04,
                 shrug=.012, reach={"l": (-.13, -.33), "r": (.13, -.335)}, look=(-.5 * d, .9))


def nervous(t=0., d=1):
    """Crush / awkward: hands fiddle together at CHEST height (never low in front — owner: low moving hands read as
    obscene), shy smile, eyes drop, slow weight shift."""
    sway = _wob(t, .6, .01); f = _wob(t, 1.2, .006)
    return _base(d, .3, emo="blush", root_x=sway, lean=-d * .02,
                 reach={"l": (d * .03 - .03, -.51 + f), "r": (d * .03 + .03, -.515 - f)},
                 elbow={"l": -1, "r": 1}, look=(.5 * d, .55))


# ------------------------------------------------------------ joy
def cheer(t=0., d=1):
    """Victory: both arms thrown up in a V, bounce."""
    b = abs(math.sin(TAU * 2. * t))
    return _base(d, .1, emo="happy", mouth=.9, root_y=-.03 * b,
                 reach={"l": (-.24, -1.02 - .03 * b), "r": (.24, -1.02 - .03 * b)}, look=(0., -.4))


def dance(t=0., d=1):
    """Happy bouncing dance: hips sway, arms pump alternately."""
    a = math.sin(TAU * 1.6 * t)
    b = abs(math.sin(TAU * 1.6 * t))
    return _base(d, .25 * a, emo="happy", mouth=.6, root_y=-.025 * b, root_x=.03 * a, lean=.06 * a,
                 reach={"l": (-.2, -.75 - .2 * max(0, a)), "r": (.2, -.75 - .2 * max(0, -a))}, look=(.3 * a, -.2))


def fist_pump(t=0., d=1):
    p = .5 + .5 * math.sin(TAU * 2.4 * t)
    return _base(d, .25, emo="happy", mouth=.8, lean=-d * .03,
                 reach={"r" if d > 0 else "l": (d * .27, -.98 + .12 * p)}, look=(.4 * d, -.3))


def clap(t=0., d=1):
    k = abs(math.sin(TAU * 2.2 * t))
    return _base(d, .2, emo="happy", mouth=.6,
                 reach={"l": (-.025 - .03 * k, -.58), "r": (.025 + .03 * k, -.58)}, elbow={"l": -1, "r": 1},
                 look=(.5 * d, -.1))


def throw_money(t=0., d=1):
    """Tossing cash in the air: both arms fling up and out, laughing."""
    k = .5 + .5 * math.sin(TAU * 1.5 * t)
    return _base(d, .2, emo="laugh", mouth=.9, lean=-d * .04,
                 reach={"l": (-.15 - .12 * k, -.80 - .2 * k), "r": (.15 + .12 * k, -.80 - .2 * k)}, look=(0., -.5))


# ------------------------------------------------------------ fear & action
def cower(t=0., d=1):
    """Terror: knees bent, body shrinks, arms up over the head, looking up."""
    s = _wob(t, 10., .004)
    p = _base(d, .25, emo="scared", mouth=.6, root_y=.07, lean=-d * .05, head_x=s,
              reach={"l": (-.10 - d * .03, -.86 + .07), "r": (.10 - d * .03, -.88 + .07)},
              elbow={"l": -1, "r": 1}, look=(.5 * d, -.6))
    p["ankles"] = {k: (x * 1.5, y) for k, (x, y) in _rest_ankles(p["motion_yaw"]).items()}
    return p


def recoil(d=1):
    """Startled jump-back: leaning away, hands up in front, mouth open."""
    return _base(d, .4, emo="shock", mouth=.8, lean=-d * .12, root_x=-d * .03,
                 reach={"l": (d * .14, -.70), "r": (d * .22, -.68)}, look=(.9 * d, -.1))


def kneel(d=1, emo="sad", hands=None):
    """Down on both knees, shins flat behind. `hands` optional reach dict."""
    p = _base(d, .55, emo=emo, root_y=.17, lean=d * .03, look=(.6 * d, .3))
    p["ankles"] = {"l": (-d * .17, -.02), "r": (-d * .12, -.02)}
    p["elbow"] = {"l": 1, "r": -1}
    if hands:
        p["reach"] = hands
    else:
        p["reach"] = {"l": (d * .06, -.22), "r": (d * .12, -.22)}
    return p


def kneel_cry(t=0., d=1):
    """Collapsed on the knees, face in the hands, shaking."""
    pulse = _wob(t, 3.6, 1.)
    p = kneel(d, "cry")
    p.update(lean=d * .17, shrug=.006 * pulse, head_x=d * .02, look=(0., .9),
             reach={"l": (d * .17 - .04, -.62), "r": (d * .17 + .05, -.62)})
    return p


def dig(t=0., d=1):
    """Frantic digging on the knees: hands alternate scooping at the ground in front and throwing back."""
    a = (t * 2.6) % 1.
    b = (a + .5) % 1.
    def hand(ph):
        if ph < .5:   # reach down-forward and scoop
            u = ease(ph * 2)
            return (d * (.36 - .14 * u), -.04 - .05 * u)
        u = ease((ph - .5) * 2)
        return (d * (.22 + .14 * u), -.09 - .18 * math.sin(math.pi * u))
    p = kneel(d, "scared")
    p.update(lean=d * (.42 + .03 * math.sin(TAU * 5.2 * t)), mouth=.6, look=(.6 * d, .9),
             reach={"l": hand(a), "r": hand(b)})
    return p


def crouch(d=1, emo="neutral", hands=None):
    """Squatting down to a child's height or to pick something up."""
    p = _base(d, .5, emo=emo, root_y=.15, lean=d * .12, look=(.6 * d, .3))
    p["ankles"] = {k: (x + d * .02, y) for k, (x, y) in _rest_ankles(p["motion_yaw"]).items()}
    p["reach"] = hands or {"l": (d * .17, -.30), "r": (d * .23, -.30)}
    return p


def reach_up(d=1, emo="angry", height=-1.05):
    """One arm stretched up-forward to grab something high (a hoodie, a hand, a ledge)."""
    return _base(d, .5, emo=emo, lean=d * .1,
                 reach={"r" if d > 0 else "l": (d * .26, height), "l" if d > 0 else "r": (-d * .05, -.42)},
                 look=(.7 * d, -.6))


def pull(t=0., d=1, emo="angry"):
    """Leaning back hard, both hands gripping something in front (tug of war, rescuing a friend)."""
    s = _wob(t, 6., .01)
    return _base(d, .6, emo=emo, mouth=.7, lean=-d * (.2 + s),
                 reach={"l": (d * .30, -.55), "r": (d * .34, -.57)}, look=(.8 * d, 0.))


def hammer_overhead(k=0., d=1):
    """Two-handed swing: k 0 = raised high behind the head, 1 = struck down in front."""
    u = ease(k)
    hy = -1.10 + .75 * u
    hx = d * (-.04 + .34 * u)
    return _base(d, .45, emo="angry", mouth=.3 + .5 * u, lean=d * (-.06 + .18 * u), arms_back=u < .45,
                 reach={"l": (hx - d * .02, hy), "r": (hx + d * .02, hy + .02)}, look=(.8 * d, -.2 + .6 * u))


def stomp_off(t=0., d=1):
    """Angry walk-away pose layer (combine with ifnlib.walk): fists down, head forward."""
    return {"emo": "angry", "lean": d * .06, "head_x": d * .015, "look": (.9 * d, .1)}


# ------------------------------------------------------------ contact between two people
def to_reach(me_x, me_floor, Hs, target_xy):
    """Convert a world point (px) to a reach target for a character standing at (me_x, me_floor)."""
    return ((target_xy[0] - me_x) / Hs, (target_xy[1] - me_floor) / Hs)


def hug_pair(xa, xb, floor, Ha, Hb, k=1.):
    """Hug two characters of ANY height (parent + child). Returns (pose_a, pose_b) and the x positions to draw them at.
    The taller one bends down; the shorter one reaches up around the waist/chest. k: 0 apart -> 1 tight."""
    d = 1 if xb > xa else -1
    gap = abs(xb - xa)
    close = ease(k)
    meet = (xa + xb) / 2
    ax = xa + (meet - xa - d * .09 * Ha) * close
    bx = xb + (meet - xb + d * .09 * Hb) * close
    tall, short = (Ha, Hb) if Ha >= Hb else (Hb, Ha)
    ratio = short / tall
    # contact heights in world px
    back_short = floor - Hb * .58 if Ha >= Hb else floor - Ha * .58
    pa = _base(d, 1.05, emo="laughcry" if k > .6 else "smile", lean=d * (.12 + .25 * (1 - ratio)) * close,
               root_y=.1 * (1 - ratio) * close, look=(.6 * d, .4))
    pb = _base(-d, 1.05, emo="laughcry" if k > .6 else "smile", lean=-d * .05 * close, look=(-.6 * d, -.2))
    if Ha < Hb:
        pa, pb = pb, pa
        pa["motion_yaw"], pb["motion_yaw"] = 1.05 * d, -1.05 * d
        pa["lean"], pb["lean"] = d * .05 * close, -d * (.12 + .25 * (1 - ratio)) * close
        pb["root_y"], pa["root_y"] = .1 * (1 - ratio) * close, 0
    # arms wrap around the partner's back at partner chest height
    ya = (floor - Hb * .56 - floor) / Ha
    yb = (floor - Ha * .56 - floor) / Hb
    pa["reach"] = {"l": ((bx - ax) / Ha - d * .02 + d * .12 * close, ya - .02), "r": ((bx - ax) / Ha + d * .10 * close, ya + .04)}
    pb["reach"] = {"l": ((ax - bx) / Hb - d * .10 * close, yb + .04), "r": ((ax - bx) / Hb - d * .02 - d * .12 * close, yb - .02)}
    if Ha >= Hb:
        pb["look"] = (-.6 * d, -.5)
    return (ax, pa), (bx, pb)


def hold_hands(xa, xb, floor, Ha, Hb):
    """Two characters side by side holding the near hands."""
    d = 1 if xb > xa else -1
    mid = ((xa + xb) / 2, floor - min(Ha, Hb) * .38)
    pa = _base(d, .2, emo="smile", reach={"r" if d > 0 else "l": to_reach(xa, floor, Ha, mid)})
    pb = _base(-d, .2, emo="smile", reach={"l" if d > 0 else "r": to_reach(xb, floor, Hb, mid)})
    return pa, pb


def grab_collar(xa, xb, floor, Ha, Hb, d=None):
    """A grabs the hood/collar of B (rescue or threat)."""
    d = d or (1 if xb > xa else -1)
    collar = (xb - d * .03 * Hb, floor - Hb * .70)
    return _base(d, .6, emo="angry", lean=d * .14, mouth=.6,
                 reach={"r" if d > 0 else "l": to_reach(xa, floor, Ha, collar)}, look=(.8 * d, -.2))


def hand_on_shoulder(xa, xb, floor, Ha, Hb):
    """Comfort: A puts a hand on B's near shoulder."""
    d = 1 if xb > xa else -1
    sh = (xb - d * .10 * Hb, floor - Hb * .66)
    return _base(d, .5, emo="sad", lean=d * .05,
                 reach={"r" if d > 0 else "l": to_reach(xa, floor, Ha, sh)}, look=(.7 * d, .2))


LIBRARY = {
    "talk": talk, "shout": shout, "plead": plead, "offer": offer, "refuse": refuse, "arms_crossed": arms_crossed,
    "hands_on_hips": hands_on_hips, "shrug": shrug, "hands_on_head": hands_on_head, "cover_face": cover_face,
    "wipe_tears": wipe_tears, "hug_self": hug_self, "fists_clenched": fists_clenched, "slump": slump,
    "look_down_shame": look_down_shame, "nervous": nervous, "cheer": cheer, "dance": dance, "fist_pump": fist_pump,
    "clap": clap, "throw_money": throw_money, "cower": cower, "recoil": recoil, "kneel": kneel, "kneel_cry": kneel_cry,
    "dig": dig, "crouch": crouch, "reach_up": reach_up, "pull": pull, "hammer_overhead": hammer_overhead,
}
