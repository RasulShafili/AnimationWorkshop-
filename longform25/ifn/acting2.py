"""Acting library part 2 (WEEK_PLAN item C, first used on heavyhouse 2026-12-17).

Gravity / weight acting for the IFNation rig. Same conventions as acting.py: every function returns a pose dict for
ifnlib.draw_char with motion_yaw set (IK on); units are fractions of the standing height Hs from the floor point,
y negative up; d = facing (+1 screen right, -1 left); t = seconds (loops), k = 0..1 (one-shot).

Travelling poses carry "travel" (+ "stance") exactly like ifnlib.walk, so the walker MUST be moved by
    x = x0 + gait_dx(fn, t, u, Hs, **kw)          (never x0 + N*p, or motionqa flags WALK_IN_PLACE / FOOT_SLIDE)
Poses that leave the floor set "_mq_air" (motionqa reads it: no FLOATING / SLIDE_NO_STEPS while airborne) and move the
body with root_x/root_y, so the floor point stays where the character took off; `end_offset(fn, ...)` gives the
landing offset to use as the next shot's floor point.

    heavy_walk(t, d, speed, strain)    100-G walk: bent knees, forward lean, short dragging steps, arms heavy
    float_walk(t, d, speed, rail=None) outside = feather-light: careful astronaut steps, floaty bob, a hand on a rail
    pinned_sit(t, d, struggle)         face/shake layer for someone pinned to a seat (merge into IT.sit_on(pose=...))
    carry_overhead(t, d, speed, half)  both hands up holding a wide load (a sofa with a person on it); walk or stand
    overhead_grip(rig)                 (x, y) of the load's underside centre between the two hands
    hop(k, d, height, dist, land_h)    a tiny preload, a hop that travels and rises (to a roof: land_h)
    float_over(k, d, height, dist)     slow floating arc over a fence, windmilling arms, lands in a crouch
    crawl(t, d, speed, slope, strain)  hands and knees, hands and knees stepping (travel/stance), slope for stairs
    stair_crawl_down(n, d, run, rise)  head first DOWN a flight on hands and knees, one tread at a time (tread-locked)
    prone(k, d)                        drops flat on the floor, face down (0 standing → 1 flat)
    strain_hold_up(t, d, height)       pushing something up with both hands over the head (stairs, a lever above)
    back_brace(t, d, bend, strain)     bent forward under a load, back + shoulders pressing up, hands on the knees
"""
import math

from ifnlib import clamp, ease, _rest_ankles, _SOLE, walk as _walk

TAU = math.tau


def gait_dx(fn, t, u, h, **kw):
    """Foot-locked distance (px) walked since the shot started, for any gait function here (or ifnlib walk/run)."""
    return h * (fn(t, **kw)["travel"] - fn(t - u, **kw)["travel"])


def _scale_arms(p, k):
    for arm in ("la", "ra"):
        if arm in p:
            up, low = p[arm]
            p[arm] = (up * k, low * k)


# ------------------------------------------------------------ walking under a gravity
def heavy_walk(t, d=1, speed=.45, strain=1.):
    """Walking through 100x gravity: knees bent, chest forward into it, feet barely leave the floor, arms hang."""
    p = _walk(t, speed, facing=d)
    if speed <= 0:
        p = {"motion_yaw": d * .65, "travel": 0., "stance": ("l", "r")}
    s = clamp(strain)
    shake = .004 * s * math.sin(TAU * 9 * t)
    p["root_y"] = p.get("root_y", -.026) + .065 * s
    p["lean"] = d * (.035 + .16 * s) + shake
    p["head_x"] = d * .02 * s
    p["shrug"] = .012 * s
    for lab, (x, y) in list(p.get("ankles", {}).items()):
        p["ankles"][lab] = (x, -_SOLE + (y + _SOLE) * (1 - .6 * s))      # feet drag
    # arms hang heavy beside the body with a small pump; the hands stay apart (a scaled swing crossed them low in
    # front = HANDS_LOW, owner rule) — near hand a little ahead, far hand a little behind, both at hip height
    ph = math.sin(TAU * .5 * speed * t * 2.2)
    near, far = ("r", "l") if d > 0 else ("l", "r")
    p.pop("la", None); p.pop("ra", None)
    p["reach"] = {near: (d * (.12 + .03 * ph), -.42 + .01 * ph), far: (d * (-.06 + .03 * ph), -.43 - .01 * ph)}
    p.update(emo="angry", mouth=.25 * s, look=(.7 * d, .25 * s))
    return p


def float_walk(t, d=1, speed=.5, rail=None):
    """Feather-light careful walk: slow steps, a little floaty rise each step, arms out for balance.
    rail = (x, y) reach target (fraction of Hs) for the near hand, e.g. the fence top beside the walker."""
    p = _walk(t, speed, facing=d)
    phase = (p["travel"] / max(abs(math.sin(p["motion_yaw"])) * .45, 1e-6)) % 1
    p["root_y"] = p.get("root_y", -.026) - .018 * math.sin(math.pi * ((2 * phase) % 1)) ** 2
    for lab, (x, y) in list(p.get("ankles", {}).items()):
        p["ankles"][lab] = (x, -_SOLE + (y + _SOLE) * 1.5)              # high, careful steps
    p["lean"] = -d * .03
    p.pop("la", None); p.pop("ra", None)
    near, far = ("r", "l") if d > 0 else ("l", "r")
    p["reach"] = {far: (-d * .30, -.62 + .02 * math.sin(TAU * .7 * t))}
    p["reach"][near] = rail if rail else (d * .30, -.62 + .02 * math.sin(TAU * .7 * t + 1))
    p.update(emo="scared", look=(.6 * d, .3))
    return p


# ------------------------------------------------------------ pinned / carrying / holding up
def pinned_sit(t=0., d=1, struggle=1.):
    """Layer for a sitter pinned by gravity: strained face, shaking effort pulses, eyes rolling up.
    Merge into IT.sit_on(..., pose=pinned_sit(t, d)) (sit_on keeps the hands on the cushion = pressed down)."""
    s = clamp(struggle)
    pulse = .5 + .5 * math.sin(TAU * 1.6 * t)
    effort = s * pulse ** 3
    p = {"emo": "scared" if pulse < .7 else "shock", "mouth": .15 + .55 * effort,
         "shrug": .018 * effort, "head_x": .006 * s * math.sin(TAU * 11 * t),
         "look": (.4 * d, -.5 * effort)}
    p["reach"] = {"l": (-.21, -.25), "r": (.21, -.25)}                      # pressed on the cushion both sides (no sit_on)
    return p


def carry_overhead(t, d=1, speed=0., half=.17, height=1.10, emo="nervous"):
    """Both hands high holding a wide load over the head (arms_back so they never cover the face).
    speed > 0 walks (travel/stance from ifnlib.walk). half = hand spacing / 2 (fraction of Hs)."""
    p = _walk(t, speed, facing=d) if speed > 0 else {"motion_yaw": d * .45, "travel": 0., "stance": ("l", "r")}
    p.pop("la", None); p.pop("ra", None)
    wob = .006 * math.sin(TAU * 1.3 * t)
    p["reach"] = {"l": (-half + d * .03, -height + wob), "r": (half + d * .03, -height - wob)}
    p["arms_back"] = True
    p["lean"] = -d * .02
    p.update(emo="smile" if emo == "nervous" else emo, look=(.5 * d, -.55))
    return p


def overhead_grip(rig):
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    return (lx + rx) / 2, min(ly, ry) - 4


def strain_hold_up(t=0., d=1, height=1.0, strain=1.):
    """Pushing up with both hands (holding up a sagging staircase / ceiling). Knees bent, shaking."""
    s = clamp(strain)
    sh = .006 * s * math.sin(TAU * 8 * t)
    p = {"motion_yaw": d * .35, "root_y": .05 * s, "lean": -d * .03, "arms_back": True, "shrug": .02 * s,
         "reach": {"l": (-.13 + d * .02, -height + sh), "r": (.13 + d * .02, -height - sh)},
         "emo": "angry", "mouth": .4 + .3 * abs(math.sin(TAU * 1.2 * t)), "look": (.3 * d, -.5)}
    p["ankles"] = {k: (x * 2.2, y) for k, (x, y) in _rest_ankles(p["motion_yaw"]).items()}
    return p


def back_brace(t=0., d=1, bend=1., strain=1.):
    """Bent forward UNDER a load (a sagging staircase): knees bent, hips back, back + shoulders pressing up,
    hands braced on the knees, shaking. bend 0 = upright … 1 = full brace (back ≈ 50° from vertical).
    Draw the load OVER the character so the back meets its underside; `brace_top(pose)` ≈ height of the shoulders."""
    b, s = clamp(bend), clamp(strain)
    sh = .004 * s * math.sin(TAU * 8 * t)
    p = {"motion_yaw": d * math.pi / 2, "root_y": .15 * b + sh, "root_x": -d * .07 * b,
         "lean": d * math.radians(40) * b, "emo": "angry", "mouth": .35 + .3 * abs(math.sin(TAU * 1.1 * t)),
         "look": (.7 * d, -.2), "shrug": .03 * s,
         "ankles": {"l": (-d * .07, -_SOLE), "r": (d * .05, -_SOLE)},
         "elbow": {"l": d, "r": d},
         "reach": {"l": (d * (.04 - .02 * (1 - b)), -.33 + .02 * b + sh),
                   "r": (d * (.08 - .02 * (1 - b)), -.31 + .02 * b - sh)}}
    return p


# ------------------------------------------------------------ leaving the floor
def hop(k, d=1, height=.25, dist=.30, land_h=0.):
    """Small preload, a hop that travels `dist` and peaks `height` above the take-off floor; lands `land_h` higher.
    Body moves by root_x/root_y (floor point stays at take-off). In the air: _mq_air."""
    k = clamp(k)
    crouch = ease(k / .18) * (1 - ease((k - .18) / .08))
    u = clamp((k - .24) / .56)                              # flight
    land = ease((k - .80) / .06) * (1 - ease((k - .86) / .14))
    peak = max(height, land_h + .05)
    y = -(peak * math.sin(math.pi * min(u, .5)) if u <= .5 else
          land_h + (peak - land_h) * math.cos(math.pi * (u - .5)))
    if u <= 0:
        y = 0.
    x = d * dist * ease(u)
    tuck = .05 * math.sin(math.pi * u)
    air = 0 < u < 1
    arm = ease(u * 3) * (1 - ease((u - .7) / .3))
    p = {"motion_yaw": d * .35, "root_x": x, "root_y": y + .10 * crouch + .10 * land,
         "lean": d * (.12 * crouch + .16 * land - .05 * arm),
         "la": (-.10 - 2.2 * arm, -.2 * arm), "ra": (.10 + 2.2 * arm, .2 * arm),
         "emo": "shock" if air else "neutral", "mouth": .5 * arm, "look": (.6 * d, -.3 * arm)}
    p["ankles"] = {s: (ax + x, ay + y - tuck) for s, (ax, ay) in _rest_ankles(p["motion_yaw"]).items()}
    if air:
        p["_mq_air"] = True
    return p


def hop_x(k, dist=.30):
    """Travel of hop(k, dist=…) as a fraction of Hs. Use hop(k, d, h, 0.) and move the floor point by d*hop_x*Hs so the
    drop shadow (drawn at the floor point) follows the body instead of staying at the take-off spot."""
    return dist * ease(clamp((clamp(k) - .24) / .56))


def float_over(k, d=1, height=.9, dist=1.6):
    """Slow floating arc (waved too hard, outside = feather-light): up, drift over, windmilling arms, cycling legs,
    lands in a crouch at root_x = d*dist."""
    k = clamp(k)
    u = clamp((k - .06) / .80)
    land = ease((k - .86) / .05) * (1 - ease((k - .91) / .09))
    x = d * dist * (u - math.sin(TAU * u) / TAU)            # slow start and end over the top
    y = -height * math.sin(math.pi * u) ** 1.3
    air = 0 < u < 1
    w = TAU * 1.4 * k * 5
    cyc = math.sin(w)
    p = {"motion_yaw": d * .5, "root_x": x, "root_y": y + .10 * land,
         "lean": d * (-.08 * math.sin(math.pi * u) + .14 * land),
         "la": (-1.3 - .9 * cyc, -.5) if air else (-.1, 0), "ra": (1.3 - .9 * cyc, .5) if air else (.1, 0),
         "emo": "shock" if air else "scared", "mouth": .7 if air else .2, "look": (.5 * d, .5 if air else 0)}
    ank = _rest_ankles(p["motion_yaw"])
    p["ankles"] = {s: (ax + x + (d * .05 * math.sin(w + i * math.pi) if air else 0),
                       ay + y - (.06 + .04 * math.cos(w + i * math.pi) if air else 0))
                   for i, (s, (ax, ay)) in enumerate(ank.items())}
    if air:
        p["_mq_air"] = True
        p["arms_back"] = True
    return p


def end_offset(pose):
    """Floor offset (fraction of Hs) where a hop/float pose leaves the character: use for the next shot."""
    return pose.get("root_x", 0.)


# ------------------------------------------------------------ on the floor
def crawl(t, d=1, speed=.5, slope=0., strain=0.):
    """Hands and knees, profile. Knees (ankles) and hands step with travel/stance like a gait.
    slope > 0: crawling UP stairs (hands land higher ahead), e.g. .55 for a 30° flight."""
    s = clamp(strain)
    yaw = d * 1.45
    cycle = 1.1                                             # seconds per full crawl cycle at speed 1
    stride = .13 * math.sin(yaw)
    duty = .7
    travel = t * max(0., speed) / cycle
    phase = travel % 1
    p = {"motion_yaw": yaw, "root_y": .15 - .02 * slope, "lean": d * (1.22 - .45 * slope),
         "travel": stride * travel, "stance": [], "ankles": {}, "reach": {}, "elbow": {"l": -d, "r": -d},
         "emo": "angry" if s > .3 else "neutral", "mouth": .3 * s, "look": (.8 * d, .1 - .5 * slope),
         "shrug": .01 * s * math.sin(TAU * 7 * t)}
    for side, lab, shift in ((-1, "l", 0.), (1, "r", .5)):
        uk = (phase + shift) % 1                            # knee (ankle) of this side
        uh = (phase + shift + .25) % 1                      # hand of this side leads by a quarter
        for u, kind in ((uk, "k"), (uh, "h")):
            sw = clamp((u - duty) / (1 - duty))
            step = stride * (duty / 2 - u + ease(sw))
            lift = .035 * math.sin(math.pi * sw) ** 2
            if kind == "k":
                p["ankles"][lab] = (-d * .19 + side * .02 + step, -.02 - lift + .10 * slope * 0)
                if u < duty:
                    p["stance"].append(lab)
            else:
                p["reach"][lab] = (d * (.30 + .05 * slope) + side * .015 + step,
                                   -.015 - lift - .20 * slope)
    if speed <= 0:
        p["travel"], p["stance"] = 0., ["l", "r"]
    return p


def stair_crawl_down(n, d=1, run=.11, rise=.14, strain=1., t=0., lead=2, alpha=.6):
    """Crawling DOWN a flight head first on hands and knees (heavy, one tread at a time), facing down the flight (d).
    n = treads descended (float; drive it with time, e.g. n = u / seconds_per_tread). Per tread: near hand, far hand
    step one tread down, the hips slide down one tread, then near knee, far knee. Hands are `lead` treads below the
    knees (on the LOWER tread), knees on the UPPER tread, toes on the tread above the knees; every contact sits on a
    tread top (tread-locked, lifted only while it moves). run/rise = tread size (fraction of Hs); alpha = torso angle
    below horizontal (head down the flight).
    Floor point to draw at (tread j's top runs x_top+d*run*j .. +d*run*(j+1), top y_top+rise*j):
        b = p["body_n"];  x = x_top + d*run_px*(b + .5);  y = y_top + rise_px*b
    p["_contacts"] = {side: (hand tread, knee tread)} for checks."""
    s = clamp(strain)
    i = math.floor(n)
    q = n - i
    near, far = ("r", "l") if d > 0 else ("l", "r")
    hand_j = {near: i + ease(seg_(q, .0, .22)), far: i + ease(seg_(q, .18, .4))}
    knee_j = {near: i + ease(seg_(q, .58, .78)), far: i + ease(seg_(q, .76, .96))}
    b = i + ease(seg_(q, .3, .72))                            # hips slide down one tread between hand and knee steps

    def at(j, f=.5):
        """offset of tread j (fractional = moving between two treads) from the floor point, lifted mid-move."""
        jj = math.floor(j); fr = j - jj
        hop = .045 * math.sin(math.pi * fr)
        return d * run * (j + f - .5 - b), rise * (jj - b) + rise * ease(fr) - hop
    sh = .006 * s * math.sin(TAU * 7 * t)                     # strain tremble
    p = {"motion_yaw": d * 1.45, "root_y": .17 + .01 * s, "lean": d * (math.pi / 2 + alpha) + sh,
         "emo": "scared" if s < .5 else "angry", "mouth": .15 + .2 * s * abs(math.sin(TAU * .8 * t)),
         "look": (.8 * d, .6), "shrug": .012 * s, "elbow": {"l": -d, "r": -d},
         "travel": run * b, "stance": [], "ankles": {}, "reach": {}, "body_n": b, "_contacts": {}}
    for lab in ("l", "r"):
        side = .012 if lab == near else -.012
        hx, hy = at(hand_j[lab] + lead, .45 if lab == near else .6)
        p["reach"][lab] = (hx + d * side, hy - .012)
        kx, ky = at(knee_j[lab], .5)
        p["ankles"][lab] = (kx - d * .075 + d * side, ky - rise - .012)   # toes on the tread above the knee
        if knee_j[lab] == math.floor(knee_j[lab]):
            p["stance"].append(lab)
        p["_contacts"][lab] = (hand_j[lab] + lead, knee_j[lab])
    return p


def seg_(q, a, b):
    return clamp((q - a) / (b - a))


def prone(k=1., d=1):
    """Drop flat on the floor face down, legs behind (k 0 standing → 1 flat). The 'pancake' gag squashes it in the shot."""
    k = clamp(k)
    fall = ease(k / .7)
    bounce = .025 * math.sin(math.pi * clamp((k - .7) / .3))
    p = {"motion_yaw": d * (.4 + 1.1 * fall), "root_y": .31 * fall - bounce, "lean": d * 1.48 * fall,
         "emo": "shock" if k < .7 else "sad", "mouth": .6 * (1 - fall) + .2, "look": (.7 * d, .4)}
    rest = _rest_ankles(p["motion_yaw"])
    p["ankles"] = {s: (ax * (1 - fall) - d * .40 * fall + i * .03 * fall * d, ay - .01 * fall)
                   for i, (s, (ax, ay)) in enumerate(rest.items())}
    # arms flat along the body, hands by the hips ("pinned like a sticker"); arms stretched past the head crossed the
    # face (FACE_COVER), palms under the shoulders pointed the elbows up (ELBOW); hands start apart (HANDS_LOW)
    p["reach"] = {"l": (d * (-.06 + .08 * fall), -.40 * (1 - fall) - .03 * fall),
                  "r": (d * (.16 - .10 * fall), -.40 * (1 - fall) - .03 * fall)}
    return p
