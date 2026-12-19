"""ninjavalley moves library — frame-accurate, foot-locked, eased action clips for Ben (+ partners).

Every move is a pure function of time:   m = MOVE(t, x, y, h, d=1, **kw)
    t  seconds since the move started (any t; values before 0 / after DUR clamp to the first / last pose)
    x, y  world floor point where the move starts (Ben's feet), h = Ben's EFFECTIVE height = cast.height("BEN", stage)
    d  facing (+1 screen right, -1 left)
returns a Move dict:
    cast   [ {who, x, y, pose, stage, outfit, scale, rot} ]   draw order = list order; rot = (angle, px, py) or None
    under  [fn(c)]            props drawn before the cast (water, walls, lanterns, gate, stool …)
    over   [fn(c, rigs)]      props drawn after the cast (petal in the fingers, balls in hands, splashes …)
    planted {who: {"l"/"r": (wx, wy)}}   ankles that must not move this frame (world px) — the test checks them
    grip    {who: {"l"/"r": (wx, wy)}}   hands that must touch a point (prop / partner) — the test checks them
    air     set of names off the ground (jumps, wall run, falling) — motionqa AIR_ACTIONS / FLOATING
Draw a move with  play(c, m, rigs)  (uses cast.draw; rigs[who] get filled).  DUR[name] = clip length in seconds.

Units inside the pose dicts follow ben_body / ifnlib: Hs fractions from the floor point, y up negative.
Rules kept here (owner error classes): feet never slide while planted (world-locked ankles), every travel is
driven by the gait's own `travel` or by world-locked steps, hands sit on the thing they hold, no hands low together
in front of the body, fists/hands never over the face (fight guard below the chin), elbows natural on both facings.
"""
import math
import random

import cairo

import ben_body as BB
import cast as CA
import ifnlib as I

SOLE = .0385
ease = I.ease
clamp = I.clamp

DUR = dict(fight_stance=2.0, petal_catch=2.2, bamboo_jump=2.0, water_run=2.0, waterfall_split=2.4, wall_run=2.2,
           catch_person=2.4, dodgeball_catch=2.2, block_and_fall=2.6, lantern_run=2.4, gate_push=2.4,
           hair_cut=2.4, falls_in_pond=2.4, training_pushup=2.0, meditate=2.0,
           jun_lean=2.0, jun_point=2.0, jun_spin=2.0, jun_strike=1.8, jun_block=1.8, jun_sweep=1.8, jun_haircut=2.6)


# ------------------------------------------------------------------ small helpers
def seg(t, t0, t1):
    return clamp((t - t0) / (t1 - t0))


def lerp(a, b, k):
    if isinstance(a, (tuple, list)):
        return tuple(u + (v - u) * k for u, v in zip(a, b))
    return a + (b - a) * k


def kf(t, keys, curve=ease):
    """Eased keyframes [(t, value), …]; value = number or tuple."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(a, b, curve((t - t0) / (t1 - t0)) if t1 > t0 else 1.)
    return keys[-1][1]


def lin(k):
    return k


def labs(d):
    """(near, far) arm/leg labels for facing d: facing right the screen-left limbs are near (ifnlib _limb_order)."""
    return ("l", "r") if d > 0 else ("r", "l")


def side(d, near, far):
    n, f = labs(d)
    return {n: near, f: far}


def mx(d, pt):
    return (pt[0] * d, pt[1])


def yaw_of(d, f=.65):
    return d * math.asin(min(.999, f))


def body_reach(pose, pts):
    """Hand targets given relative to the hips at rest (body frame) → floor-relative reach (adds root + lean),
    so a guard stays on the chest while the body dips/leans. pts {label: (x, y)}."""
    rx, ry, ln = pose.get("root_x", 0.), pose.get("root_y", 0.), pose.get("lean", 0.)
    out = dict(pose.get("reach", {}))
    for lab, (px, py) in pts.items():
        dx, dy = px, py + .36
        q = (dx * math.cos(ln) - dy * math.sin(ln), dx * math.sin(ln) + dy * math.cos(ln) - .36)
        out[lab] = (q[0] + rx, q[1] + ry)
    pose["reach"] = out
    return pose


def world_reach(x, y, h, pt):
    return ((pt[0] - x) / h, (pt[1] - y) / h)


def place(hip_w, ankles_w, h, ground_y=None):
    """Build floor point + ankles + root_y from a world hip point and world ankle points.
    ground_y: support line when grounded (floor point sits on it, so motionqa FLOATING is meaningful);
    None = airborne (floor point = .36 h under the hips)."""
    fx = hip_w[0]
    fy = ground_y if ground_y is not None else hip_w[1] + .36 * h
    root_y = (hip_w[1] - (fy - .36 * h)) / h
    ank = {k: ((v[0] - fx) / h, (v[1] - fy) / h) for k, v in ankles_w.items()}
    return fx, fy, {"root_y": root_y, "ankles": ank}


def char(who, x, y, pose, stage=1, outfit="hoodie", scale=1., rot=None, **kw):
    e = dict(who=who, x=x, y=y, pose=pose, stage=stage, outfit=outfit, scale=scale, rot=rot)
    e.update(kw)
    return e


def ben(h, x, y, pose, stage=1, outfit="hoodie", rot=None, **kw):
    """Ben's cast entry drawn at effective height h (scale derived from the stage)."""
    return char("BEN", x, y, pose, stage, outfit, h / CA.height("BEN", stage), rot, **kw)


def wsf(h, stage):
    """World scale factor of this move (Ben's h vs his film height) — partners are scaled by the same factor."""
    return h / CA.height("BEN", stage)


def move(cast, under=(), over=(), planted=None, grip=None, air=()):
    return dict(cast=list(cast), under=list(under), over=list(over), planted=planted or {}, grip=grip or {},
                air=set(air))


def _rot_pt(pt, ang, px, py):
    dx, dy = pt[0] - px, pt[1] - py
    co, si = math.cos(ang), math.sin(ang)
    return px + dx * co - dy * si, py + dx * si + dy * co


def _rig_to_world(rig, ang, px, py):
    R = lambda q: _rot_pt(q, ang, px, py)
    out = dict(rig)
    hx, hy, r = rig["head"]
    out["head"] = (*R((hx, hy)), r)
    out["hands"] = {k: R(v) for k, v in rig.get("hands", {}).items()}
    out["ankles"] = {k: R(v) for k, v in rig.get("ankles", {}).items()}
    if rig.get("collar"):
        out["collar"] = R(rig["collar"])
    if rig.get("arms"):
        out["arms"] = [(R(a), R(b), R(w), f) for a, b, w, f in rig["arms"]]
    return out


def play(c, m, rigs, t=0.):
    """Draw a move: under-props, the cast in order (with optional rotation), over-props."""
    for fn in m["under"]:
        fn(c)
    for e in m["cast"]:
        p = dict(e["pose"])
        if e["who"] in m["air"]:
            p["_mq_air"] = True
        kw = {k: e[k] for k in ("bracelet_on", "ch", "view") if k in e}
        if e.get("rot"):
            p["no_shadow"] = True
            ang, px, py = e["rot"]
            c.save(); c.translate(px, py); c.rotate(ang); c.translate(-px, -py)
            rig = CA.draw(c, e["who"], e["x"], e["y"], p, t, e["scale"], e["stage"], e["outfit"], **kw)
            c.restore()
            rig = _rig_to_world(rig, ang, px, py)
        else:
            rig = CA.draw(c, e["who"], e["x"], e["y"], p, t, e["scale"], e["stage"], e["outfit"], **kw)
        rigs[e.get("key", e["who"])] = rig
    for fn in m["over"]:
        fn(c, rigs)
    return rigs


def tip(rig, lab, h, hand_r=.034):
    """Fingertip point of a 'pinch' hand (hand centre + 1.5 hand radii along the forearm)."""
    sh, el, wr, _ = rig["arms"][0 if lab == "l" else 1]
    u = (wr[0] - el[0], wr[1] - el[1]); ul = math.hypot(*u) or 1
    hp = rig["hands"][lab]
    return hp[0] + u[0] / ul * 1.5 * hand_r * h, hp[1] + u[1] / ul * 1.5 * hand_r * h


# ------------------------------------------------------------------ shared poses
def guard(d=1, k=1., stage=5):
    """Fighting stance (chief fix 2026-12-18): BOTH fists below the chin and outside the face circle —
    lead fist forward at shoulder height, rear fist in front of the chest. Knees bent, weight low."""
    n, f = labs(d)
    p = {"motion_yaw": yaw_of(d, .70), "emo": "focused", "lean": .06 * d * k, "root_y": .07 * k,
         "ankles": {n: mx(d, (-.20 * k - .03 * (1 - k), -SOLE)), f: mx(d, (.21 * k + .03 * (1 - k), -SOLE))},
         "hands": {"l": "fist", "r": "fist"}}
    return body_reach(p, {f: mx(d, lerp((.22, -.36), (.34, -.60), k)), n: mx(d, lerp((-.15, -.36), (-.04, -.54), k))})


def fight_stance(t, x, y, h, d=1, stage=5, outfit="robe"):
    """Settle into the guard (0–.5 s), then hold with a small weight shift + blink."""
    k = ease(seg(t, 0, .5))
    p = guard(d, k, stage)
    p["bob"] = .004 * h * math.sin(t * 2.2) * k
    p["blink"] = 1. if 1.45 < t < 1.55 else 0.
    an = p["ankles"]
    return move([ben(h, x, y, p, stage, outfit)],
                planted={"BEN": {lab: (x + a[0] * h, y + a[1] * h) for lab, a in an.items()}} if t > .55 else {})


# ------------------------------------------------------------------ B2 moves
def petal_catch(t, x, y, h, d=1, stage=2, outfit="robe"):
    """Year 10: a petal drifts down in front of Ben; his lead hand snaps out and catches it between two fingers."""
    n, f = labs(d)
    tc = 1.15                                                   # catch frame
    def petal_path(u):
        return (x + d * (.42 - .05 * u) * h + .07 * h * math.sin(2.4 * u + .5), y - (1.32 - .40 * u) * h)
    pc = petal_path(tc)
    p = {"motion_yaw": yaw_of(d, .62), "emo": "focused", "root_y": .03, "lean": .02 * d,
         "ankles": {n: mx(d, (-.13, -SOLE)), f: mx(d, (.12, -SOLE))}, "hands": {n: "fist", f: "open"}}
    body_reach(p, {n: mx(d, (.10, -.50))})
    rest = mx(d, (.20, -.50))
    rest_w = (x + rest[0] * h, y + rest[1] * h)
    hold_w = (x + d * .30 * h, y - .74 * h)
    # hand centre so the two fingertips (≈ .05 h further along the forearm) meet the petal
    catch_w = (pc[0] - d * .035 * h, pc[1] + .035 * h)
    hw = kf(t, [(0, rest_w), (tc - .20, rest_w), (tc, catch_w), (tc + .15, catch_w), (tc + .65, hold_w)])
    p["reach"][f] = world_reach(x, y, h, hw)
    if t > tc - .12:
        p["hands"][f] = "pinch"
    look_w = petal_path(min(t, tc)) if t < tc + .1 else hw
    hx, hy = x + d * .02 * h, y - .86 * h
    p["look"] = (clamp((look_w[0] - hx) / (.35 * h), -1, 1), clamp((look_w[1] - hy) / (.35 * h), -1, 1))
    if t > tc + .5:
        p["emo"] = "confident"
    p["blink"] = 1. if 1.92 < t < 2.0 else 0.

    def draw_petal(c, rigs):
        if t < tc - .03:
            px, py = petal_path(t); ang = .6 * math.sin(3.1 * t)
        else:
            px, py = tip(rigs["BEN"], f, h); ang = .3 * d
        _petal(c, px, py, .028 * h, ang)
    return move([ben(h, x, y, p, stage, outfit)], over=[draw_petal],
                planted={"BEN": {lab: (x + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}})


def _petal(c, x, y, s, ang):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.new_path(); c.move_to(0, -s); c.curve_to(s * .9, -s * .6, s * .7, s * .7, 0, s)
    c.curve_to(-s * .7, s * .7, -s * .9, -s * .6, 0, -s); c.close_path()
    I.fill_line(c, I.C("f7b6c8"), s * .08, I.C("d77d9a"))
    c.new_path(); c.move_to(0, -s * .55); c.line_to(0, s * .5); c.set_source_rgba(*I.C("e78fac"), .7)
    c.set_line_width(s * .07); c.stroke()
    c.restore()


def LAUNCH(d):
    """Jump launch arms: forward-up IN FRONT of the face (never across it), near hand lower."""
    n, f = labs(d)
    return {n: mx(d, (.27, -.68)), f: mx(d, (.36, -.84))}


def bamboo_jump(t, x, y, h, d=1, stage=3, outfit="robe", dist=1.0, apex=.62):
    """Crouch – launch – tuck – land over a bamboo shoot at x + d·dist/2·h. Feet are world-locked on both ends."""
    n, f = labs(d)
    x1 = x + d * dist * h
    t_crouch, t_off, t_land, t_rec = .40, .52, 1.10, 1.30
    sp = {n: -.10, f: .10}
    if t < t_off:                                               # stand → crouch → extend (feet planted at x)
        k = ease(seg(t, .05, t_crouch)); ext = ease(seg(t, t_crouch, t_off))
        crouch = .16 * k * (1 - ext)
        p = {"motion_yaw": yaw_of(d, .75), "emo": "focused", "root_y": crouch - .03 * ext,
             "lean": d * (.10 + .25 * k - .15 * ext),
             "ankles": {lab: (d * v, -SOLE) for lab, v in sp.items()}}
        sw = k * (1 - ext)
        hang = {n: mx(d, (-.14, -.36)), f: mx(d, (.18, -.36))}
        back = {n: mx(d, (-.24, -.42)), f: mx(d, (-.04, -.42))}       # wind-up: arms swing back
        body_reach(p, {lab: lerp(lerp(hang[lab], back[lab], sw), LAUNCH(d)[lab], ext) for lab in (n, f)})
        bx, by = x, y
        planted = {"BEN": {lab: (x + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}}
        air = ()
    elif t < t_land:                                            # flight: parabola, knees tucked at the apex
        k = (t - t_off) / (t_land - t_off)
        bx = x + (x1 - x) * (k * .92 + .08 * ease(k))
        hgt = apex * 4 * k * (1 - k)
        tuck = math.sin(math.pi * k) ** 1.2
        by = y
        p = {"motion_yaw": yaw_of(d, .75), "emo": "focused", "root_y": -hgt - .03 * (1 - k),
             "lean": d * (.15 + .1 * tuck),
             "ankles": {lab: (d * (v * (1 - tuck) + .02 * tuck), -SOLE - hgt - .17 * tuck) for lab, v in sp.items()},
             "knees": None}
        tuck_h = {n: mx(d, (.16, -.56)), f: mx(d, (.32, -.58))}       # forward at chest height, not together low
        land_h = {n: mx(d, (.14, -.62)), f: mx(d, (.30, -.62))}
        body_reach(p, {lab: lerp(lerp(LAUNCH(d)[lab], tuck_h[lab], ease(seg(k, 0, .4))), land_h[lab],
                                 ease(seg(k, .6, 1))) for lab in (n, f)})
        planted = {}
        air = ("BEN",)
    else:                                                       # land: compress then recover (feet planted at x1)
        k = ease(seg(t, t_land, t_land + .12)); r = ease(seg(t, t_land + .12, t_rec + .35))
        comp = .17 * k * (1 - r)
        p = {"motion_yaw": yaw_of(d, .75), "emo": "focused" if t < 1.6 else "confident", "root_y": comp,
             "lean": d * (.12 + .2 * k * (1 - r)),
             "ankles": {lab: (d * v, -SOLE) for lab, v in sp.items()}}
        body_reach(p, {n: lerp(mx(d, (.14, -.62)), mx(d, (-.14, -.37)), r),
                       f: lerp(mx(d, (.30, -.62)), mx(d, (.20, -.38)), r)})
        bx, by = x1, y
        planted = {"BEN": {lab: (x1 + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}}
        air = ()
    p.pop("knees", None)

    def shoot(c):
        _bamboo_shoot(c, x + d * dist / 2 * h, y, h)
    return move([ben(h, bx, by, p, stage, outfit)], under=[shoot], planted=planted, air=air)


def _bamboo_shoot(c, x, y, h):
    for i, (dx, hh) in enumerate(((-.03, .42), (.025, .34))):
        bx = x + dx * h
        c.new_path(); c.rectangle(bx - .018 * h, y - hh * h, .036 * h, hh * h)
        I.fill_line(c, I.C("8fbf5a"), .003 * h, I.C("4f7a2c"))
        for j in range(1, 4):
            yy = y - hh * h * j / 4
            c.new_path(); c.move_to(bx - .02 * h, yy); c.line_to(bx + .02 * h, yy)
            c.set_source_rgb(*I.C("5d8c34")); c.set_line_width(.004 * h); c.stroke()
        c.save(); c.translate(bx, y - hh * h); c.rotate(.5 - i)
        I.ell(c, .05 * h, 0, .055 * h, .016 * h); I.fill_line(c, I.C("9fd067"), .003 * h, I.C("4f7a2c")); c.restore()
    for k in range(-3, 4):                                       # ring of stones
        I.ell(c, x + k * .045 * h, y + .004 * h, .026 * h, .013 * h)
        I.fill_line(c, I.C("a7a29b"), .003 * h, I.C("6d6861"))


def water_run(t, x, y, h, d=1, stage=4, outfit="robe", speed=2.1):
    """Fast run across the water surface (y = water line). Travel = gait travel (no slide). A splash at every
    foot strike: the ring + droplets stay where the foot hit (world-locked)."""
    g = I.run(t, speed, facing=d)
    bx = x + h * g["travel"]
    p = dict(g); p.update(emo="focused", hands={"l": "fist", "r": "fist"})
    cyc = 12 / 30 / speed
    # sprint arms (strip QA: gait arms hung low): bigger shoulder swing, forearm bent up (fists at chest height)
    for lab in ("l", "r"):
        up, lo = g[lab + "a"]
        p[lab + "a"] = (up * 1.9, lo * 1.65)
    hits = []                                                   # (world x, time of strike)
    for k in range(int(t / cyc) + 2):
        for shift in (0., .5):
            ts = (k + shift) * cyc
            if 0 <= ts <= t:
                gs = I.run(ts, speed, facing=d)
                lab = "l" if shift == 0 else "r"
                hits.append((x + h * (gs["travel"] + gs["ankles"][lab][0]), ts))

    def water(c):
        _water_band(c, y, h, t)

    def splashes(c, rigs):
        for wx, ts in hits:
            _splash(c, wx, y, h, t - ts, seed=int(ts * 100))
    planted = {"BEN": {lab: (bx + g["ankles"][lab][0] * h, y + g["ankles"][lab][1] * h) for lab in g["stance"]}}
    return move([ben(h, bx, y, p, stage, outfit)], under=[water], over=[splashes], planted=planted)


def _water_band(c, y, h, t, x0=-4000, x1=8000):
    c.new_path(); c.rectangle(x0, y - .01 * h, x1 - x0, 4 * h)
    c.set_source_rgba(*I.C("7cc6d8"), .9); c.fill()
    c.new_path(); c.rectangle(x0, y - .012 * h, x1 - x0, .02 * h)
    c.set_source_rgba(1, 1, 1, .55); c.fill()
    for i in range(-40, 80):
        xx = i * .35 * h + (t * 20) % (.35 * h)
        c.new_path(); c.move_to(xx, y + .06 * h + (i % 3) * .05 * h); c.line_to(xx + .14 * h, y + .06 * h + (i % 3) * .05 * h)
        c.set_source_rgba(1, 1, 1, .35); c.set_line_width(.006 * h); c.stroke()


def _splash(c, x, y, h, age, seed=0):
    if age < 0 or age > .8:
        return
    a = 1 - age / .8
    r = (.07 + .50 * age) * h
    I.ell(c, x, y + .005 * h, r, r * .22)
    c.set_source_rgba(1, 1, 1, .8 * a); c.set_line_width(.008 * h * a + 1); c.stroke()
    rnd = random.Random(seed)
    # crown sheet: a white fan thrown up at the strike (first .25 s)
    if age < .25:
        k = age / .25; hh = .22 * h * math.sin(math.pi * k)
        c.new_path(); c.move_to(x - .10 * h, y); c.curve_to(x - .12 * h, y - hh, x - .02 * h, y - hh * 1.1, x, y - hh * .6)
        c.curve_to(x + .02 * h, y - hh * 1.1, x + .12 * h, y - hh, x + .10 * h, y); c.close_path()
        c.set_source_rgba(*I.C("e9f8fc"), .85 * (1 - k)); c.fill()
    for _ in range(11):
        vx = rnd.uniform(-.7, .7) * h; vy = -rnd.uniform(1.4, 2.6) * h
        px = x + vx * age; py = y + vy * age + 4.5 * h * age * age
        if py < y:
            c.new_path(); c.arc(px, py, .016 * h * (.5 + a), 0, math.tau)
            c.set_source_rgba(*I.C("e9f8fc"), .9 * a); c.fill()


def waterfall_split(t, x, y, h, d=1, stage=5, outfit="robe"):
    """Wind-up (0–.8), palm strike (.8–.95), hold. The waterfall in front of him splits open from the strike."""
    n, f = labs(d)
    wx = x + d * .78 * h                                       # waterfall centre
    t_hit = .95
    wind = ease(seg(t, .1, .8)); hit = ease(seg(t, .8, t_hit))
    p = {"motion_yaw": yaw_of(d, .80), "emo": "focused", "root_y": .05 + .03 * wind - .01 * hit,
         "root_x": d * (-.03 * wind + .07 * hit), "lean": d * (-.06 * wind + .12 * hit),
         "ankles": {n: mx(d, (-.22, -SOLE)), f: mx(d, (.20, -SOLE))},
         "hands": {n: "fist", f: "palm" if hit > .3 else "open"}}
    wind_f = mx(d, (-.06, -.55)); strike_f = mx(d, (.52, -.54))
    wind_n = mx(d, (-.10, -.50)); hip_n = mx(d, (-.14, -.42))
    lead = lerp(lerp(mx(d, (.18, -.52)), wind_f, wind), strike_f, hit)
    rear = lerp(lerp(mx(d, (.06, -.50)), wind_n, wind), hip_n, hit)
    body_reach(p, {f: lead, n: rear})
    split = ease(seg(t, t_hit, t_hit + .45))
    if t > t_hit + .6:
        p["emo"] = "confident"

    def fall(c):
        _waterfall(c, wx, y, h, t, split, d)

    def mist(c, rigs):
        if t > t_hit:
            a = 1 - seg(t, t_hit, t_hit + 1.2)
            for i in range(10):
                ang = i / 10 * math.tau
                r = (.05 + .45 * seg(t, t_hit, t_hit + .6)) * h
                c.new_path(); c.arc(wx + math.cos(ang) * r * .7, y - .55 * h + math.sin(ang) * r, .03 * h, 0, math.tau)
                c.set_source_rgba(1, 1, 1, .55 * a); c.fill()
    return move([ben(h, x, y, p, stage, outfit)], under=[fall], over=[mist],
                planted={"BEN": {lab: (x + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}})


def _waterfall(c, wx, y, h, t, split, d):
    top = y - 3 * h; w = .55 * h; gap = .55 * h * split
    for sgn in (-1, 1):
        x0 = wx + sgn * gap / 2
        xa, xb = (x0, x0 + sgn * w / 2) if sgn > 0 else (x0 + sgn * w / 2, x0)
        c.new_path(); c.rectangle(xa, top, xb - xa, y - top)
        c.set_source_rgba(*I.C("bfe9f2"), .92); c.fill()
        for i in range(6):
            sx = xa + (xb - xa) * (i + .5) / 6
            off = (t * 1.8 * h + i * .37 * h) % (.6 * h)
            for j in range(-1, 7):
                yy = top + off + j * .6 * h
                if top < yy < y:
                    c.new_path(); c.move_to(sx, yy); c.line_to(sx, min(y, yy + .25 * h))
                    c.set_source_rgba(1, 1, 1, .6); c.set_line_width(.008 * h); c.stroke()
    I.ell(c, wx, y + .01 * h, .5 * h, .05 * h); c.set_source_rgba(1, 1, 1, .7); c.fill()


def wall_run(t, x, y, h, d=1, stage=5, outfit="robe", wall_dx=1.5, speed=1.4, jump=.24):
    """Ninja wall-run (rewritten 2026-12-18 after strip QA: the upright version read as floating beside the wall).
    Sprint at the building (run gait), jump-turn (.24 s: body rotates 90° about the hip, hip arcs up), then keep
    the SAME run gait in a frame rotated -d·90°: the wall is his floor, body perpendicular to it, head away from
    the wall, running straight up. Wall-phase stance feet are world-locked on the wall (x = wall_x)."""
    wall_x = x + d * wall_dx * h
    HIPH = .40                                                 # pivot height above the local floor (≈ hip)
    # take-off when the hip is .80 h from the wall (jump covers .40 h, lands with the hip .40 h off the wall)
    t1 = None
    for i in range(1, 400):
        tt = i / 120
        if abs(I.run(tt, speed, facing=d)["travel"]) * h >= (wall_dx - .80) * h:
            t1 = tt; break
    t1 = t1 or 0.
    g = I.run(t, speed, facing=d)
    p = dict(g); p.update(emo="focused", hands={"l": "fist", "r": "fist"})
    under = [lambda c: _building(c, wall_x, y, h, d)]
    if t < t1:                                                 # ground sprint
        bx = x + h * g["travel"]
        planted = {"BEN": {lab: (bx + g["ankles"][lab][0] * h, y + g["ankles"][lab][1] * h) for lab in g["stance"]}}
        return move([ben(h, bx, y, p, stage, outfit)], under=under, planted=planted)
    u = t - t1
    trav0 = I.run(t1, speed, facing=d)["travel"]
    a0 = .50 * h                                               # hip height on the wall at landing
    P0 = (wall_x - d * HIPH * h, y - a0)                       # hip (pivot) when the wall run starts
    if u < jump:                                               # jump-turn: hip arcs from the ground to the wall
        k = ease(u / jump)
        g0 = (x + h * trav0, y - HIPH * h)
        hip = (lerp(g0[0], P0[0], k), lerp(g0[1], P0[1], k) - .18 * h * math.sin(math.pi * u / jump))
        ang = -d * (math.pi / 2) * k
        p["stance"] = ()
        return move([ben(h, hip[0], hip[1] + HIPH * h, p, stage, outfit, rot=(ang, hip[0], hip[1]))],
                    under=under, planted={"BEN": {}}, air=("BEN",))
    # wall phase: gait continues; local forward (d·x) = world up
    gj = I.run(t1 + jump, speed, facing=d)["travel"]
    lx = P0[0] + h * (g["travel"] - gj)
    ang = -d * math.pi / 2
    planted = {}
    for lab in g["stance"]:
        loc = (lx + g["ankles"][lab][0] * h, P0[1] + HIPH * h + g["ankles"][lab][1] * h)
        planted[lab] = _rot_pt(loc, ang, P0[0], P0[1])
    return move([ben(h, lx, P0[1] + HIPH * h, p, stage, outfit, rot=(ang, P0[0], P0[1]))],
                under=under, planted={"BEN": planted}, air=("BEN",))


def _building(c, wall_x, y, h, d):
    x0 = wall_x if d > 0 else wall_x - 4 * h
    c.new_path(); c.rectangle(x0, y - 6 * h, 4 * h, 6 * h)
    I.fill_line(c, I.C("e8d9c4"), .004 * h, I.C("9c8a74"))
    for i in range(12):
        for j in range(3):
            wx = (wall_x + d * (.35 + j * .9) * h) - (0 if d > 0 else .45 * h)
            wy = y - (.9 + i * .55) * h
            c.new_path(); c.rectangle(wx, wy, .45 * h, .32 * h)
            I.fill_line(c, I.C("9fc3d6"), .004 * h, I.C("6f8796"))


CR_HIP, CR_TILT, CR_BACK, CR_HANG = (.06, .56), .80, .14, .10           # v4 E8 cradle: hips (x fwd, y up in h), lie angle, back grip


def catch_person(t, x, y, h, d=1, stage=5, outfit="robe", who="MAYA"):
    """A person falls from above; Ben steps under, catches with both arms under the body (back + knees), dips
    with the impact and holds. Faller = ifnlib character drawn rotated (lying across his arms)."""
    n, f = labs(d)
    hw = CA.height(who) * wsf(h, stage)
    tc = .95
    step = ease(seg(t, .15, .55))
    bx = x + d * .18 * h * step                                # one small step forward under the faller
    # feet: far foot steps forward (.15 – .55), near foot stays
    a_n = (x - d * .12 * h, y - SOLE * h)
    a_f0 = (x + d * .12 * h, y - SOLE * h); a_f1 = (x + d * .32 * h, y - SOLE * h)
    lift = math.sin(math.pi * seg(t, .15, .55)) * .05 * h
    a_f = (lerp(a_f0[0], a_f1[0], step), lerp(a_f0[1], a_f1[1], step) - lift)
    dip = .10 * math.sin(math.pi * seg(t, tc, tc + .45)) if t > tc else 0.
    hip = (bx, y - .36 * h + dip * h + .02 * h)
    fx, fy, base = place(hip, {n: a_n, f: a_f}, h, ground_y=y)
    p = {"motion_yaw": yaw_of(d, .55), "emo": "shock" if t < tc + .3 else "smile", "lean": d * .04,
         "hands": {"l": "open", "r": "open"}, "travel": (bx - x) / h,
         "stance": (n,) if .15 < t < .56 else (n, f)}
    p.update(base)
    # faller: lying on her back across his arms (v4 E8 cradle: body IN FRONT of his chest, upper body raised so
    # her head sits beside/above his near shoulder, clear of his arm; knees over his far forearm)
    cx_ = bx + d * CR_HIP[0] * h                                # her hips in front of his belly
    cy_hold = y - CR_HIP[1] * h + dip * h
    y_top = y - 2.6 * h
    k = seg(t, 0, tc)
    fall_y = lerp(y_top, cy_hold, k * k)                       # gravity: accelerating
    fy_ = fall_y if t < tc else cy_hold
    ang = -d * (math.pi / 2) * (.45 + (CR_TILT - .45) * ease(seg(t, .2, tc)))   # rotates to lying, upper body raised
    flail = math.sin(t * 14) * .25 * (1 - ease(seg(t, tc - .1, tc + .2)))
    fp = {"motion_yaw": (-d if t < tc - .35 else d) * .5, "emo": "scared" if t < tc + .2 else "blush"}   # v4: lands ON HER BACK (front up)
    # her arms: up over her head while falling (local frame), then hands on her chest once caught
    up_l, up_r = (-.22 + flail * .2, -1.02), (.22 - flail * .2, -1.05)
    chest_l, chest_r = (-.08, -.50), (.10, -.52)          # hands on her tummy: forearm less folded (ELBOW rule both facings)
    ck = ease(seg(t, tc - .05, tc + .3))
    if d < 0:                                                   # her local frame mirrors with the facing
        up_l, up_r = mx(-1, up_r), mx(-1, up_l)
        chest_l, chest_r = mx(-1, chest_r), mx(-1, chest_l)
    # arms come down OUTSIDE the body (via the sides), then fold onto the tummy — a straight fold passes an
    # up-pointing elbow for a few frames
    # v4 E8: the arm on her FRONT side (local +d·x = toward his face) stays close to her body (was swinging out
    # across his face at t≈1.1); the back-side arm swings out as before
    side = lambda u, c_: (math.copysign(.26, c_[0]), -.66) if c_[0] * d < 0 else (math.copysign(.11, c_[0]), -.78)
    def arm_path(u, c_):
        sd = side(u, c_)
        return lerp(u, sd, ease(min(1, ck / .55))) if ck < .55 else lerp(sd, c_, ease((ck - .55) / .45))
    fp["reach"] = {"l": arm_path(up_l, chest_l), "r": arm_path(up_r, chest_r)}
    fp["arms_back"] = ck < .5
    # legs: bent at the knee, shins hanging over his far arm (local frame: world-right = her 'down')
    lk = ease(seg(t, tc - .4, tc))
    # v4 E8: thighs continue the body line, shins hang straight down over his far forearm (local = world down)
    # (the short ifnlib legs barely bend: knees stay near-straight along the body line, the feet drop a little)
    hang = (-math.sin(-ang) * CR_HANG, math.cos(-ang) * CR_HANG)
    fp["ankles"] = {"l": lerp((-.06, -SOLE), (hang[0] - .01 * d, -SOLE - .05 + hang[1]), lk),
                    "r": lerp((.06, -SOLE), (hang[0] + .025 * d, -SOLE - .04 + hang[1]), lk)}
    # place the faller so her hips (.36 hw above her floor point) sit at the carry centre
    fx_ = cx_
    ffloor = fy_ + .36 * hw
    rot = (ang, cx_, fy_)
    # Ben's hands: under her back (near hand) and under her knees (far hand), world points under the body
    back_w = _rot_pt((fx_, fy_ - CR_BACK * hw), ang, cx_, fy_)
    knee_w = _rot_pt((fx_, fy_ + .20 * hw), ang, cx_, fy_)
    under = lambda q: (q[0], q[1] + .12 * hw)
    rest_n = mx(d, (.12, -.52)); rest_f = mx(d, (.30, -.58))
    reach_k = ease(seg(t, tc - .35, tc - .05))
    body_reach(p, {n: rest_n, f: rest_f})
    tgt_n = world_reach(fx, fy, h, under(back_w)); tgt_f = world_reach(fx, fy, h, under(knee_w))
    if d > 0:
        tgt_n, tgt_f = (tgt_n, tgt_f) if back_w[0] < knee_w[0] else (tgt_f, tgt_n)
    else:
        tgt_n, tgt_f = (tgt_n, tgt_f) if back_w[0] > knee_w[0] else (tgt_f, tgt_n)
    p["reach"][n] = lerp(p["reach"][n], tgt_n, reach_k)
    p["reach"][f] = lerp(p["reach"][f], tgt_f, reach_k)
    grip = {}
    if t >= tc:
        grip = {"BEN": {n: (fx + tgt_n[0] * h, fy + tgt_n[1] * h), f: (fx + tgt_f[0] * h, fy + tgt_f[1] * h)}}
    planted = {"BEN": {n: a_n}}
    if t > .56:
        planted["BEN"][f] = a_f1
    look_to = (fx_ - bx, fy_ - (y - .86 * h))
    p["look"] = (clamp(look_to[0] / (.5 * h), -1, 1), clamp(look_to[1] / (.5 * h), -1, 1))

    def hands_on_top(c, rigs):                                  # v4 E8: draw order Ben → her → ONLY his hands
        if t >= tc - .1:                                        # where they hold (under her back / knees)
            rig = rigs["BEN"]
            Hs = rig["h"]
            for lab in (n, f):
                sh, el, wr, _ = rig["arms"][0 if lab == "l" else 1]
                hp = rig["hands"][lab]
                I.glossy_ball(c, hp[0], hp[1], .036 * h, I.C("1b1820"), rim=False)
                if lab == "l":
                    CA.bracelet(c, el, wr, Hs, "R")
    return move([ben(h, fx, fy, p, stage, outfit),
                 char(who, fx_, ffloor, fp, scale=wsf(h, stage), rot=rot)], over=[hands_on_top], grip=grip,
                planted=planted, air=(who,))


def dodgeball_catch(t, x, y, h, d=1, stage=4, outfit="robe"):
    """Four balls fly in fast at different heights; Ben catches each (alternating hands), holds it a beat and
    flicks it straight back where it came from (strip QA: dropping them at his feet read as fumbling)."""
    n, f = labs(d)
    balls = [(.30, f, (.30, -.66)), (.70, n, (.22, -.48)), (1.05, f, (.34, -.80)), (1.40, n, (.24, -.58))]
    hold, flight = .22, .30
    r = .057 * h
    p = {"motion_yaw": yaw_of(d, .70), "emo": "focused", "root_y": .05, "lean": .04 * d,
         "ankles": {n: mx(d, (-.18, -SOLE)), f: mx(d, (.18, -SOLE))}, "hands": {"l": "open", "r": "open"}}
    guard_pt = {f: mx(d, (.36, -.62)), n: mx(d, (.20, -.58))}       # ready hands at chest height, apart
    body_reach(p, guard_pt)
    rest = dict(p["reach"])
    state = []
    for i, (tc, lab, cp) in enumerate(balls):
        cw = (x + d * cp[0] * h, y + cp[1] * h)
        # this hand: rest → catch point (arrives at tc) → hold → drop point at the side → rest
        drop = (cw[0] + d * .12 * h, cw[1] - .04 * h)          # throw-back release point (arm pushes forward)
        if tc - .18 <= t <= tc + hold + .25:
            give = (cw[0] - d * .07 * h, cw[1] + .01 * h)        # hand gives with the impact, then throws
            hp = kf(t, [(tc - .18, (x + rest[lab][0] * h, y + rest[lab][1] * h)), (tc, cw), (tc + .08, give),
                        (tc + hold - .06, give), (tc + hold, drop), (tc + hold + .25, (x + rest[lab][0] * h, y + rest[lab][1] * h))])
            p["reach"][lab] = world_reach(x, y, h, hp)
        state.append((tc, lab, cw, drop))

    def draw_balls(c, rigs):
        rig = rigs["BEN"]
        for i, (tc, lab, cw, drop) in enumerate(state):
            if t < tc - flight:
                continue
            if t < tc:                                          # in flight, straight fast line toward the catch point
                k = (t - (tc - flight)) / flight
                st = (cw[0] + d * 2.4 * h, cw[1] - .25 * h)
                bp = lerp(st, cw, k); bp = (bp[0], bp[1] - .08 * h * math.sin(math.pi * k))
            elif t < tc + hold:                                 # held: centred just in front of the palm
                hp = rig["hands"][lab]; bp = (hp[0] + d * r * .75, hp[1] - r * .1)
            else:                                               # thrown back: fast, slight upward arc, off screen
                u = t - (tc + hold)
                x0, y0 = drop[0] + d * r * .75, drop[1] - r * .1
                bp = (x0 + d * 3.6 * h * u, y0 - 1.1 * h * u + 2.2 * h * u * u)
                if u > .9:
                    continue
            _ball(c, bp[0], bp[1], r, i)
    return move([ben(h, x, y, p, stage, outfit)], over=[draw_balls],
                planted={"BEN": {lab: (x + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}})


def _ball(c, x, y, r, i):
    col = [I.C("e2533f"), I.C("f0a43a"), I.C("8e5bd0"), I.C("e2533f")][i % 4]
    I.glossy_ball(c, x, y, r, col, lw=r * .08)
    c.new_path(); c.arc(x, y, r * .98, -.5, 1.2); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(r * .1); c.stroke()


def block_and_fall(t, x, y, h, d=1, stage=5, outfit="robe", gap=.62):
    """Leo (white gi) throws a straight punch; Ben's forearm block meets his wrist; the speed sends Leo over
    backwards onto the mat; he lands on his back and holds his wrist. Ben = left/right of Leo by d."""
    n, f = labs(d)
    hl = CA.height("LEO") * wsf(h, stage)
    lx = x + d * gap * h                                      # Leo's floor point (faces -d)
    ln, lf = labs(-d)
    t_hit = .72
    # Ben guard → block (lead forearm sweeps up across the punch line) → shocked hold
    p = guard(d, 1., stage)
    blk = ease(seg(t, .52, t_hit))
    contact = (x + d * gap * h * .5, y - .62 * h)              # where wrist meets forearm
    p["reach"][f] = lerp(p["reach"][f], world_reach(x, y, h, (contact[0] - d * .03 * h, contact[1] - .08 * h)), blk)
    if t > t_hit + .15:
        p["emo"] = "shock"
        back = ease(seg(t, t_hit + .15, t_hit + .6))
        p["reach"][f] = lerp(p["reach"][f], body_reach({"lean": p["lean"], "root_y": p["root_y"]},
                                                         {f: mx(d, (.22, -.62))})["reach"][f], back)
    # Leo: guard → punch (arm drives to the contact point) → knocked back and down
    q = {"motion_yaw": yaw_of(-d, .70), "emo": "angry", "lean": -d * .06, "root_y": .06,
         "ankles": {ln: mx(-d, (-.19, -SOLE)), lf: mx(-d, (.19, -SOLE))}}
    body_reach(q, {lf: mx(-d, (.28, -.60)), ln: mx(-d, (.12, -.56))})
    pun = ease(seg(t, .45, t_hit))
    q["reach"][lf] = lerp(q["reach"][lf], world_reach(lx, y, hl, contact), pun)
    fall = seg(t, t_hit, t_hit + .55)
    rot = None
    lfloor = (lx, y)
    if t > t_hit:
        q["emo"] = "shock"
        ang = d * (math.pi / 2) * (fall ** 2)                  # tips over backwards (away from Ben), accelerating
        bounce = .04 * hl * math.sin(math.pi * seg(t, t_hit + .55, t_hit + .75)) if t > t_hit + .55 else 0.
        # pivot on the heels; lift by the body half-thickness as he lies down so the back rests ON the mat
        # pivot on the BACK edge of his heels (body half-thickness behind the floor point): at 90° his back lies
        # on the mat and the feet stay down (a centre pivot put half the body under the mat / lifted the legs)
        tog = ease(seg(t, t_hit, t_hit + .45))                 # feet come together as he goes over
        q["ankles"] = {ln: lerp(q["ankles"][ln], mx(-d, (-.035, -SOLE)), tog),
                       lf: lerp(q["ankles"][lf], mx(-d, (.035, -SOLE)), tog)}
        piv = (lx + d * .11 * hl, y)
        rot = (ang, piv[0], piv[1] - bounce)
        lfloor = (lx, y - bounce)
        q["reach"][lf] = lerp(q["reach"][lf], mx(-d, (.20, -.90)), ease(seg(t, t_hit, t_hit + .4)))
        q["reach"][ln] = lerp(q["reach"][ln], mx(-d, (.05, -.80)), ease(seg(t, t_hit, t_hit + .4)))
        if t > t_hit + .9:                                     # lying: near hand holds the hurt wrist on his chest
            hk = ease(seg(t, t_hit + .9, t_hit + 1.3))
            q["reach"][lf] = lerp(q["reach"][lf], mx(-d, (.10, -.56)), hk)
            q["reach"][ln] = lerp(q["reach"][ln], mx(-d, (.13, -.53)), hk)
            q["emo"] = "sad"
    planted = {"BEN": {lab: (x + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}}

    def mat(c):
        c.new_path(); c.rectangle(x - 1.0 * h, y - .01 * h, 2.6 * h * 1, .05 * h)
        c.rectangle(min(x, lx) - 1.2 * h, y - .012 * h, abs(lx - x) + 2.4 * h + 1.2 * h, .06 * h)
        I.fill_line(c, I.C("c9584a"), .004 * h, I.C("7d2f27"))

    def impact(c, rigs):
        if t_hit - .02 < t < t_hit + .2:
            a = 1 - seg(t, t_hit, t_hit + .2)
            for i in range(8):
                ang = i / 8 * math.tau
                c.new_path(); c.move_to(contact[0] + math.cos(ang) * .04 * h, contact[1] + math.sin(ang) * .04 * h)
                c.line_to(contact[0] + math.cos(ang) * .12 * h, contact[1] + math.sin(ang) * .12 * h)
                c.set_source_rgba(1, 1, 1, a); c.set_line_width(.008 * h); c.stroke()
        tl = t_hit + .55
        if tl < t < tl + .5:                                   # dust where his back hits the mat
            a = 1 - seg(t, tl, tl + .5)
            cx_ = lx + d * .55 * hl
            for i in range(6):
                c.new_path(); c.arc(cx_ + (i - 2.5) * .12 * hl, y - .03 * hl - .06 * hl * seg(t, tl, tl + .5),
                                    .04 * hl, 0, math.tau)
                c.set_source_rgba(1, .96, .9, .6 * a); c.fill()
    cast = [ben(h, x, y, p, stage, outfit), char("LEO", lfloor[0], lfloor[1], q, scale=wsf(h, stage), rot=rot)]
    return move(cast, under=[mat], over=[impact], planted=planted, air=("LEO",) if t > t_hit + .05 else ())


def lantern_run(t, x, y, h, d=1, stage=5, outfit="robe", top=.80, spacing=.62, period=.42):
    """Alternating one-foot hops across stone-lantern tops (x = first lantern centre, top = cap height in h).
    Each foot plants on a cap (world-locked) for ~1/3 of a beat, the body flies between caps."""
    n, f = labs(d)
    cap_y = y - top * h
    caps = [(x + d * i * spacing * h, cap_y) for i in range(8)]
    duty = .34
    v = spacing * h / period
    beat = t / period
    hip_x = x + d * v * t
    # body height: low (compressed) during contact, arc between caps
    ph = beat % 1
    if ph < duty:
        lift = -.04 * math.sin(math.pi * ph / duty)
    else:
        q = (ph - duty) / (1 - duty)
        lift = .16 * math.sin(math.pi * q)
    hip_y = cap_y - .36 * h - lift * h + .03 * h
    ank = {}
    planted = {}
    for lab, off in ((f, 0), (n, 1)):
        # this foot plants on caps off, off+2, off+4 … at beats off, off+2 …
        k = (beat - off) / 2
        i = math.floor(k); fr = (k - i) * 2                    # 0..2 within its own two-beat cycle
        ci = off + 2 * i
        if 0 <= fr < duty and ci >= 0:
            ank[lab] = (caps[ci][0], cap_y - SOLE * h)
            planted[lab] = ank[lab]
        else:
            a_i = ci if fr >= duty else ci - 2
            b_i = a_i + 2
            s = ease(clamp((fr - duty) / (2 - duty))) if fr >= duty else 0.
            if a_i < 0:                                        # before its first plant: tucked under the body
                a = (hip_x - d * .10 * h, cap_y - .10 * h)
                s = ease(clamp(beat / max(off, 1e-3)))
            else:
                a = (caps[a_i][0], cap_y - SOLE * h)
            b = (caps[min(b_i, 7)][0], cap_y - SOLE * h)
            pos = lerp(a, b, s)
            ank[lab] = (pos[0], pos[1] - .20 * h * math.sin(math.pi * s))
    # keep every ankle within leg reach of the hip
    for lab, a in ank.items():
        dx, dy = a[0] - hip_x, a[1] - hip_y
        L = math.hypot(dx, dy); mx_ = .318 * h
        if L > mx_ and lab not in planted:
            ank[lab] = (hip_x + dx / L * mx_, hip_y + dy / L * mx_)
    grounded = any(lab in planted for lab in ank)
    fx, fy, base = place((hip_x, hip_y), ank, h, ground_y=cap_y if grounded else None)
    p = {"motion_yaw": yaw_of(d, .80), "emo": "focused", "lean": d * .18, "hands": {"l": "fist", "r": "fist"}}
    p.update(base)
    sw = math.sin(math.pi * beat)
    body_reach(p, {f: mx(d, (.16 + .10 * sw, -.60 - .06 * sw)), n: mx(d, (.04 - .12 * sw, -.54 + .06 * sw))})

    def lanterns(c):
        for cx_, cy_ in caps:
            _stone_lantern(c, cx_, y, cap_y, h)
    return move([ben(h, fx, fy, p, stage, outfit)], under=[lanterns], planted={"BEN": planted},
                air=() if grounded else ("BEN",))


def _stone_lantern(c, x, y, cap_y, h):
    g = I.C("b4ada3"); gd = I.C("6f6962")
    c.new_path(); c.rectangle(x - .05 * h, cap_y + .20 * h, .10 * h, y - cap_y - .20 * h); I.fill_line(c, g, .004 * h, gd)
    c.new_path(); c.rectangle(x - .10 * h, y - .05 * h, .20 * h, .05 * h); I.fill_line(c, g, .004 * h, gd)
    c.new_path(); c.rectangle(x - .08 * h, cap_y + .07 * h, .16 * h, .13 * h); I.fill_line(c, g, .004 * h, gd)
    c.new_path(); c.rectangle(x - .045 * h, cap_y + .10 * h, .09 * h, .07 * h)
    c.set_source_rgba(*I.C("ffd98a"), .9); c.fill()
    c.new_path(); c.move_to(x - .14 * h, cap_y + .07 * h); c.line_to(x - .06 * h, cap_y + .005 * h)
    c.line_to(x + .06 * h, cap_y + .005 * h); c.line_to(x + .14 * h, cap_y + .07 * h); c.close_path()
    I.fill_line(c, g, .004 * h, gd)
    c.new_path(); c.rectangle(x - .065 * h, cap_y, .13 * h, .012 * h); I.fill_line(c, I.C("c9c3ba"), .003 * h, gd)


def gate_push(t, x, y, h, d=1, stage=5, outfit="robe", crew=("MAYA", "OMAR"), close=False, alone=False, power=1.):
    """Three people push a heavy two-leaf gate, seen FROM BEHIND (side view is impossible for Ben: his wide near
    shoulder cannot reach a flat door in 3/4). Hands stay on the leaves (world-locked to the door surface as it
    swings away), feet take two short world-locked steps forward (up the screen), knees bent. x, y = Ben's feet;
    the crew stands left/right of him on the same depth line. A warm light opens in the seam."""
    gy = y - .10 * h                                           # door base line (a little behind them)
    W_ = 1.05 * h                                              # leaf width
    if close:                                                  # c07: leaves start swung TOWARD us, pushed shut
        a_at = lambda tt: -.42 * (1 - power * ease(seg(tt, .35, 2.3)))
    else:
        a_at = lambda tt: .42 * power * ease(seg(tt, .35, 2.3))   # leaf swing angle
    a = a_at(t)
    depth = .24                                                # screen-y per unit depth (perspective squash)

    def leaf_pt(sgn, r, hgt, aa):
        """point on a leaf: sgn -1 left leaf / +1 right, r = distance from its hinge (h units), hgt above base."""
        hx = x + sgn * W_                                      # hinge
        px = hx - sgn * r * h * math.cos(aa)
        py = gy - hgt * h - r * h * math.sin(aa) * depth
        return px, py
    people = [("BEN", 0., 0.)] if alone else [(crew[0], -.60, .30), ("BEN", 0., 0.), (crew[1], .60, .60)]
    cast, planted, grip = [], {}, {}
    for who, dxk, phase in people:
        sc = 1.
        hh = h if who == "BEN" else CA.height(who) * wsf(h, stage)
        px0 = x + dxk * h
        # contact points: Ben on both leaves at the seam, crew on their own leaf
        if who == "BEN":
            # palms wider than his shoulders, just below shoulder height (strip QA: hands at the shoulders read as flexing)
            # closing (seen from behind): palms just outside his shoulders at shoulder height, so the arms point
            # straight forward (foreshortened) — wider/lower palms read as a shrug or "hands up" (c07 strip QA)
            rs = .72 if close else .66                         # v3 E4: like pushing a wall from behind —
            hg = .72 if close else .52                         # near-straight arms up-and-out, palms ON the plank
            spots = {"l": (-1, rs, hg * hh / h), "r": (1, rs, hg * hh / h)}
        else:
            sg = -1 if dxk < 0 else 1
            rr = W_ / h - abs(dxk) + .0
            hgc = .60 if close else .62
            wc = .33 * hh / h if close else .10
            near_hinge, far_hinge = (sg, rr - wc, hgc * hh / h), (sg, rr + wc, hgc * hh / h)
            spots = {"l": near_hinge, "r": far_hinge} if sg < 0 else {"l": far_hinge, "r": near_hinge}
        hands_w = {lab: leaf_pt(sg_, r_, hg_, a) for lab, (sg_, r_, hg_) in spots.items()}
        # step plan: the body follows the mean hand depth; two steps per foot, world-locked between
        push_up0 = lambda tt: (sum(leaf_pt(sg_, r_, 0, a_at(tt))[1] for sg_, r_, _ in spots.values()) / 2 - gy)
        push_up = lambda tt: push_up0(tt) - push_up0(0.)       # relative: feet start where they stand
        feet, stance = {}, []
        step_T = .9
        for lab, ph, sx in (("l", phase, -.11), ("r", phase + .5, .11)):
            def P(j):
                return (px0 + sx * hh, y - SOLE * hh + (push_up(.35 + (j + ph) * step_T) if j >= 1 else 0.))
            kk = (t - .35) / step_T - ph
            i = math.floor(kk); fr = kk - i
            if kk < 0 or fr < .65:
                feet[lab] = P(i if kk >= 0 else 0)
                planted.setdefault(who, {})[lab] = feet[lab]
                stance.append(lab)
            else:
                s_ = ease((fr - .65) / .35)
                a0, b0 = P(i), P(i + 1)
                feet[lab] = (a0[0], lerp(a0[1], b0[1], s_) - .035 * hh * math.sin(math.pi * s_))
        fy_ = y + push_up(t)
        hip = (px0, fy_ - .30 * hh)
        fx, fy, base = place(hip, feet, hh, ground_y=fy_)
        p = {"motion_yaw": 0., "emo": "angry", "hands": {"l": "open", "r": "open"}, "stance": tuple(stance)}
        p.update(base)
        p["reach"] = {lab: world_reach(fx, fy, hh, w) for lab, w in hands_w.items()}
        grip[who] = hands_w
        if who == "BEN":
            ent = ben(hh, fx, fy, p, stage, outfit, view="back")
        else:
            ent = char(who, fx, fy, p, 1, "hoodie", wsf(h, stage), view="back")
        cast.append(ent)

    def gate(c):
        _gate_pair(c, x, gy, h, W_, a, depth)
        for hw in grip.values():                               # v3 E4: contact shadow on the plank under each palm
            for (gx_, gy_) in hw.values():
                rg = cairo.RadialGradient(gx_, gy_, 0, gx_, gy_, .06 * h)
                rg.add_color_stop_rgba(0, 0, 0, 0, .35); rg.add_color_stop_rgba(1, 0, 0, 0, 0)
                c.new_path(); c.arc(gx_, gy_, .06 * h, 0, math.tau); c.set_source(rg); c.fill()
    return move(cast, under=[gate], planted=planted, grip=grip)


def _gate_pair(c, x, gy, h, W_, a, depth):
    """Two heavy plank leaves on stone posts, swinging away from the viewer; warm light through the seam."""
    H_ = 2.3 * h
    gap = W_ * (1 - math.cos(a))
    if gap > 1:
        g = cairo.LinearGradient(x - gap, 0, x + gap, 0)
        g.add_color_stop_rgba(0, 1, .85, .9, 0); g.add_color_stop_rgba(.5, 1, .95, .85, 1); g.add_color_stop_rgba(1, 1, .85, .9, 0)
        c.new_path(); c.rectangle(x - gap * 1.2, gy - H_, gap * 2.4, H_); c.set_source(g); c.fill()
    for sg in (-1, 1):
        hx = x + sg * W_
        ix = hx - sg * W_ * math.cos(a)
        lift = W_ * math.sin(a) * depth
        shrink = 1 - .12 * math.sin(a)                         # the far edge looks a bit shorter
        c.new_path(); c.move_to(hx, gy); c.line_to(hx, gy - H_)
        c.line_to(ix, gy - lift - H_ * shrink); c.line_to(ix, gy - lift); c.close_path()
        I.fill_line(c, I.C("8a6a4e"), .005 * h, I.C("4a3524"))
        for k in range(1, 6):                                  # planks
            u = k / 6
            xx = hx + (ix - hx) * u
            c.new_path(); c.move_to(xx, gy - lift * u); c.line_to(xx, gy - lift * u - H_ * (1 - (1 - shrink) * u))
            c.set_source_rgba(*I.C("4a3524"), .45); c.set_line_width(.004 * h); c.stroke()
        for v in (.25, .75):                                   # iron bands
            c.new_path(); c.move_to(hx, gy - H_ * v); c.line_to(ix, gy - lift - H_ * shrink * v)
            c.set_source_rgb(*I.C("3a3a40")); c.set_line_width(.03 * h); c.stroke()
        c.new_path(); c.rectangle(hx - (.16 * h if sg < 0 else 0), gy - H_ - .2 * h, .16 * h, H_ + .2 * h)
        I.fill_line(c, I.C("b4ada3"), .005 * h, I.C("6f6962"))


def hair_cut(t, x, y, h, d=1, stage=3, outfit="robe"):
    """Ben sits on a stool (3/4 profile, facing d); Mom stands behind him, comb hand on his hair, scissors hand
    snipping around the back of his head; curls fall to the floor and stay there."""
    n, f = labs(d)
    seat_top = y - .21 * h                                     # low stool: Mom's hands work below her face
    hip = (x, seat_top - .02 * h)
    ank = {n: (x + d * .20 * h, y - SOLE * h), f: (x + d * .26 * h, y - SOLE * h)}
    fx, fy, base = place(hip, ank, h, ground_y=y)
    p = {"motion_yaw": yaw_of(d, .90), "emo": "neutral", "lean": d * .04, "hands": {"l": "ball", "r": "ball"},
         "blink": 1. if (t % 1.3) < .08 else 0.}
    p.update(base)
    body_reach(p, {n: mx(d, (-.11, -.27)), f: mx(d, (.31, -.37))})    # near hand on the stool edge, far hand on the
                                                                       # knee (strip QA: both on the thighs = hands low together)
    # head point (approx; the rig head is used for the scissors)
    hm = CA.height("MOM") * .97 * wsf(h, stage)
    mxp = x - d * .34 * h
    my = y - 14
    snip = .5 + .5 * math.sin(t * math.tau * 3.2)
    m_n, m_f = labs(d)
    mp = {"motion_yaw": yaw_of(d, .55), "emo": "smile", "ankles": {m_n: mx(d, (-.08, -SOLE)), m_f: mx(d, (.08, -SOLE))}}
    head_w = (x - d * .02 * h, seat_top - .53 * h)
    path = kf(t, [(0, 3.25), (.8, 3.50), (1.6, 3.10), (2.4, 3.25)])   # back of his head, above mid-height: Mom's
                                                                       # scissors arm stays below her face (was crossing it)
    R = .16 * h
    sc_w = (head_w[0] + math.cos(path) * R * 1.02 * d, head_w[1] + math.sin(path) * R * 1.02)
    comb_w = (head_w[0] - d * .12 * h, head_w[1] - .07 * h)
    mp["reach"] = {m_f: world_reach(mxp, my, hm, comb_w), m_n: world_reach(mxp, my, hm, (sc_w[0] - d * .05 * h, sc_w[1] + .02 * h))}
    cuts = [k * .4 + .2 for k in range(6)]

    def stool(c):
        c.new_path(); c.rectangle(x - .16 * h, seat_top, .32 * h, .035 * h); I.fill_line(c, I.C("a9774b"), .004 * h, I.C("5e3d22"))
        for k in (-.12, .12):
            c.new_path(); c.move_to(x + k * h, seat_top + .03 * h); c.line_to(x + k * 1.2 * h, y)
            c.set_source_rgb(*I.C("7a5232")); c.set_line_width(.025 * h); c.stroke()

    def scissors_and_curls(c, rigs):
        mh = rigs["MOM"]["hands"][m_n]
        _scissors(c, mh[0] + d * .04 * h, mh[1] - .01 * h, .09 * h, (-.4 if d > 0 else math.pi + .4), snip)
        rnd = random.Random(7)
        for tc in cuts:
            if t < tc:
                continue
            u = t - tc
            ox, oy = sc_w[0] if False else head_w[0] - d * .14 * h + rnd.uniform(-.05, .05) * h, head_w[1] + rnd.uniform(-.08, .06) * h
            fall_s = math.sqrt(max(0, y - oy) / (1.4 * h))
            if u < fall_s:
                px = ox + .05 * h * math.sin(u * 7); py = oy + 1.4 * h * u * u
            else:
                px = ox + .05 * h * math.sin(fall_s * 7); py = y - .006 * h
            _curl(c, px, py, .025 * h, u * 3)
    cast = [char("MOM", mxp, my, mp, scale=.97 * wsf(h, stage)), ben(h, fx, fy, p, stage, outfit)]
    return move(cast, under=[stool], over=[scissors_and_curls],
                planted={"BEN": {lab: a for lab, a in ank.items()}},
                grip={"MOM": {m_f: comb_w}})


def _scissors(c, x, y, s, ang, k):
    c.save(); c.translate(x, y); c.rotate(ang)
    for sg in (-1, 1):
        c.save(); c.rotate(sg * .25 * k)
        c.new_path(); c.move_to(0, 0); c.line_to(s, sg * s * .06); c.line_to(s * .95, sg * s * .12); c.close_path()
        I.fill_line(c, I.C("d8dde3"), s * .03, I.C("6d7680"))
        c.new_path(); c.arc(-s * .25, sg * s * .14, s * .12, 0, math.tau)
        c.set_source_rgb(*I.C("e0533f")); c.set_line_width(s * .07); c.stroke()
        c.restore()
    c.restore()


def _curl(c, x, y, s, ang):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.new_path(); c.arc(0, 0, s * .6, 0, math.pi * 1.6)
    c.set_source_rgb(*I.C("583727")); c.set_line_width(s * .45); c.stroke()
    c.restore()


def falls_in_pond(t, x, y, h, d=1, stage=1, outfit="robe", water_dy=.18):
    """Year one: Ben balances on a stepping stone (top = y), wobbles with windmilling arms, tips over backwards
    into the pond (water line = y + water_dy·h), big splash, pops up wet and sad."""
    n, f = labs(d)
    wl = y + water_dy * h
    wob = seg(t, .25, 1.05)
    sway = math.sin(t * 9) * (.05 + .22 * wob ** 2)
    p = {"motion_yaw": yaw_of(d, .55), "emo": "scared", "lean": sway * d,
         "ankles": {n: mx(d, (-.06, -SOLE)), f: mx(d, (.06, -SOLE))}, "hands": {"l": "open", "r": "open"}}
    a1 = t * 13; a2 = t * 13 + math.pi
    body_reach(p, {n: (-.24 * d + .08 * math.cos(a1), -.70 + .11 * math.sin(a1)),      # circles kept outside the
                   f: (.38 * d + .09 * math.cos(a2), -.70 + .11 * math.sin(a2))})     # face (strip QA: fist on cheek)
    t_tip, t_in = 1.05, 1.45
    land_x = x - d * .50 * h                                   # where his back hits the water (body centre at the end of the tip)
    x_up = x
    rot = None
    yy = y
    air = ()
    if t > t_tip:
        k = seg(t, t_tip, t_in)
        ang = -d * 1.45 * k * k                                # backwards, accelerating
        drop = .6 * h * max(0., k - .5) * 2 if t < t_in else .6 * h + 1.0 * h * seg(t, t_in, t_in + .25)
        rot = (ang, x, y + drop)                               # pivot drops WITH him (a fixed pivot slid the body sideways)
        yy = y + drop
        p["emo"] = "shock"
        air = ("BEN",)
        grab = ease(seg(t, t_tip, t_tip + .2))                 # falling backwards: both arms reach forward
        body_reach(p, {n: lerp(p["reach"][n], mx(d, (.22, -.62)), grab), f: lerp(p["reach"][f], mx(d, (.36, -.82)), grab)})
    under_ = []
    if t > t_in + .25:                                         # only the head + hands above water, then sad
        up = ease(seg(t, t_in + .45, t_in + .8))
        rot = None
        yy = wl + .80 * h - .26 * h * up
        x_up = land_x
        p = {"face": .3 * d, "emo": "sad" if up > .5 else "shock", "mouth": 0., "hands": {"l": "open", "r": "open"},
             "la": (-.4, -.9), "ra": (.4, .9)}
        air = ("BEN",)
    planted = {"BEN": {lab: (x + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}} if t < t_tip and "ankles" in p else {}

    def stone(c):
        c.new_path(); c.move_to(x - .16 * h, y + .005 * h); c.curve_to(x - .15 * h, y - .03 * h, x + .15 * h, y - .03 * h, x + .16 * h, y + .005 * h)
        c.line_to(x + .19 * h, wl + .03 * h); c.line_to(x - .19 * h, wl + .03 * h); c.close_path()
        I.fill_line(c, I.C("9c968e"), .004 * h, I.C("5e5953"))

    def water(c, rigs):
        c.new_path(); c.rectangle(x - 4 * h, wl, 8 * h, 2 * h); c.set_source_rgba(*I.C("6fb9cf"), .93); c.fill()
        c.new_path(); c.rectangle(x - 4 * h, wl - .006 * h, 8 * h, .014 * h); c.set_source_rgba(1, 1, 1, .6); c.fill()
        if t > t_in - .05:
            sx = land_x
            _splash(c, sx, wl, h * 1.6, t - t_in, seed=3)
            if t > t_in + .3:
                for k in range(3):
                    age = (t - t_in - .3 - k * .25)
                    if 0 < age < 1.2:
                        I.ell(c, land_x, wl + .01 * h, (.08 + .3 * age) * h, (.02 + .07 * age) * h)
                        c.set_source_rgba(1, 1, 1, .6 * (1 - age / 1.2)); c.set_line_width(.006 * h); c.stroke()
    return move([ben(h, x_up, yy, p, stage, outfit, rot=rot)], under=[stone] + under_, over=[water],
                planted=planted, air=air)


def training_pushup(t, x, y, h, d=1, stage=3, outfit="robe", reps=2):
    """Profile push-ups: body is a straight plank pivoting on the toes (x, y = toes), hands world-locked on the
    floor under the shoulders, arms bend/straighten (eased) `reps` times in the clip."""
    n, f = labs(d)
    cyc = DUR["training_pushup"] / reps
    ph = (t % cyc) / cyc
    down = (1 - math.cos(math.tau * ph)) / 2                   # 0 up → 1 down → 0 up
    L_sh = .70 * h                                             # toes → shoulder along the body
    hand_x = x + d * .64 * h                                   # world hands (under the shoulders, mid-rep)
    sh_hgt = (.345 - .09 * down) * h                           # shoulder height: arms straight at the top; the
                                                               # big head needs this much room (.27 put the face on the board)
    ang_up = math.asin(sh_hgt / L_sh)                          # body angle above the floor
    rot = d * (math.pi / 2 - ang_up)                           # rotate the standing body into the plank
    piv = (x, y - .03 * h)
    p = {"motion_yaw": yaw_of(d, .97), "emo": "focused", "hands": {"l": "open", "r": "open"},
         "ankles": {n: (0., -SOLE), f: (d * .01, -SOLE)}, "look": (d * .6, .15),
         "torso_k": .45}                                        # narrow profile torso: both shoulders on the body line
    # v2 (owner 2026-12-18 "one arm bends wrong in the push-up"): each hand is planted on the floor directly under
    # ITS OWN shoulder (dry pass finds the shoulders), so both arms are straight at the top and bend together
    # (elbows back toward the feet) at the bottom. v1 used one hand_x for both + offsets → the far arm folded
    # while the near one was straight.
    import cairo as _cairo
    _c = _cairo.Context(_cairo.ImageSurface(_cairo.FORMAT_RGB24, 1, 1))
    _c.translate(piv[0], piv[1]); _c.rotate(rot); _c.translate(-piv[0], -piv[1])
    dry = CA.BB.draw_ben(_c, x, y, h / CA.BB.S[stage]["tall"], dict(p), stage, outfit, 0.)   # not recorded by QA
    dry = _rig_to_world(dry, rot, piv[0], piv[1])
    shw = {"l": dry["arms"][0][0], "r": dry["arms"][1][0]}
    grip = {}
    for lab in (n, f):
        w = (shw[lab][0] + d * .02 * h, y - .03 * h)
        loc = _rot_pt(w, -rot, piv[0], piv[1])
        p.setdefault("reach", {})[lab] = world_reach(x, y, h, loc)
        grip[lab] = w
    p["elbow"] = {n: -d, f: -d}                                # elbows tucked back toward the feet

    def mat(c):
        c.new_path(); c.rectangle(x - .3 * h, y - .01 * h, 1.3 * h * d if d > 0 else -1.3 * h, .03 * h)
        I.fill_line(c, I.C("c9a77a"), .003 * h, I.C("8a6a44"))
    return move([ben(h, x, y, p, stage, outfit, rot=(rot, piv[0], piv[1]))], under=[mat],
                planted={"BEN": {}}, grip={"BEN": grip}, air=("BEN",))


def meditate(t, x, y, h, d=1, stage=5, outfit="robe"):
    """Cross-legged on the floor (front view), eyes closed, hands resting on the knees, slow breath; petals
    circle him once."""
    br = math.sin(t * math.pi) * .006
    p = {"face": 0., "emo": "calm" if False else "smile", "blink": 1., "root_y": .30 - br,
         "ankles": {"l": (-.05, -.045), "r": (.05, -.045)}, "knees": "out", "hands": {"l": "open", "r": "open"},
         "motion_yaw": 0.}
    body_reach(p, {"l": (-.20, -.16), "r": (.20, -.16)})

    def petals(c, rigs):
        for i in range(7):
            a = t * 1.2 + i / 7 * math.tau
            px = x + math.cos(a) * .45 * h; py = y - .45 * h + math.sin(a) * .12 * h - .25 * h * math.sin(a * .5) ** 2
            _petal(c, px, py, .022 * h, a)
    return move([ben(h, x, y, p, stage, outfit)], over=[petals],
                planted={"BEN": {lab: (x + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}})


# ------------------------------------------------------------------ Master Jun + staff (v2 2026-12-18)
# For the jun_* moves h = JUN's height in px (cast.height("JUN") × world scale); Ben (haircut) is scaled from it.
# The staff is the pose key "staff" (cast.staff_line): hand = the NEAR hand (drawn over the body), hand2 = second
# hand on the shaft, grip = fraction from the foot, foot = world point of the shaft foot (sweeps).
def _jun(x, y, h, p):
    return char("JUN", x, y, p, scale=h / CA.height("JUN"))


def _jun_base(t, d, k_breath=1.):
    n, f = labs(d)
    return {"motion_yaw": yaw_of(d, .55), "emo": "neutral", "look": (d * .5, 0),
            "ankles": {n: mx(d, (-.06, -SOLE)), f: mx(d, (.06, -SOLE))},
            "bob": 0., "blink": 1. if (t % 2.6) < .1 else 0., "hands": {"l": "fist", "r": "fist"}}


def _planted(x, y, h, p):
    return {"JUN": {lab: (x + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}}


def _streak(c, cx, cy, r, a0, a1, h, alpha=.35):
    """motion arc of a fast staff end (pale, tapering)"""
    for i in range(5):
        k = i / 5
        c.new_path(); c.arc(cx, cy, r, min(a0, a1) + abs(a1 - a0) * k * .2, max(a0, a1))
        c.set_source_rgba(1, .97, .9, alpha * (1 - k)); c.set_line_width(.03 * h * (1 - k * .8)); c.stroke()


def jun_lean(t, x, y, h, d=1, stage=1, outfit="robe"):
    """Idle: leans on the staff (foot on the floor, near hand at chest height), slow breath, a blink."""
    n, f = labs(d)
    p = _jun_base(t, d)
    p["root_y"] = .004 * math.sin(t * 2.2)
    p["reach"] = {n: (mx(d, (.20, 0))[0], -.60 + p["root_y"])}
    p["staff"] = {"hand": n, "ang": d * .10}
    p["emo"] = "smile"
    return move([_jun(x, y, h, p)], planted=_planted(x, y, h, p))


def jun_point(t, x, y, h, d=1, stage=1, outfit="robe"):
    """From the lean, lifts the staff and points it straight ahead (arm out, staff level), holds, lowers a bit."""
    n, f = labs(d)
    p = _jun_base(t, d)
    k = ease(seg(t, .25, .75))
    p["reach"] = {n: (d * lerp(.20, .40, k), lerp(-.60, -.64, k))}
    p["staff"] = {"hand": n, "ang": d * lerp(.10, 1.48, k), "grip": None if k < .02 else lerp(.62, .22, k)}
    if k < .02:
        p["staff"] = {"hand": n, "ang": d * .10}
    p["lean"] = .03 * d * k
    p["emo"] = "focused" if k > .5 else "neutral"
    return move([_jun(x, y, h, p)], planted=_planted(x, y, h, p))


def jun_spin(t, x, y, h, d=1, stage=1, outfit="robe"):
    """Twirls the staff held at its middle in front of the chest — two turns a second, motion arcs."""
    n, f = labs(d)
    p = _jun_base(t, d)
    sp = ease(seg(t, 0, .3)) * (1 - ease(seg(t, 1.6, 2.0)))
    a = d * (t * 2 * math.tau * sp + .1)
    p["reach"] = {n: (d * .26, -.56)}
    p["staff"] = {"hand": n, "ang": a, "grip": .5}
    p["emo"] = "smile"; p["root_y"] = .03

    def arcs(c, rigs):
        if sp > .5:
            hx, hy = rigs["JUN"]["hands"][n]
            _streak(c, hx, hy, .59 * h, a - d * 1.2, a, h)
    return move([_jun(x, y, h, p)], over=[arcs], planted=_planted(x, y, h, p))


def jun_strike(t, x, y, h, d=1, stage=1, outfit="robe"):
    """Two-hand overhead strike: guard (0–.3) → wind up over the head (.3–.7) → fast strike down-forward (.7–.85)
    → hold, staff stopping level at head height of a tall opponent."""
    n, f = labs(d)
    p = _jun_base(t, d)
    # wind-up goes to the BACK shoulder (bat-ready, staff up-back) so the arms never cross the face
    keys_n = [(0, (.22, -.55)), (.3, (.22, -.55)), (.7, (-.16, -.70)), (.85, (.42, -.66)), (1.8, (.42, -.66))]
    keys_f = [(0, (.10, -.42)), (.3, (.10, -.42)), (.7, (-.24, -.60)), (.85, (.28, -.58)), (1.8, (.28, -.58))]
    hn, hf = kf(t, keys_n), kf(t, keys_f)
    p["reach"] = {n: (d * hn[0], hn[1]), f: (d * hf[0], hf[1])}
    p["staff"] = {"hand": n, "hand2": f, "grip": .60}
    st = seg(t, .7, .85)
    p["lean"] = d * (.10 * ease(st) - .04 * ease(seg(t, .3, .7)) * (1 - st))
    p["root_y"] = .04 * ease(st)
    p["emo"] = "focused"
    n_, f_ = n, f

    def arcs(c, rigs):
        if .7 < t < .95:
            hx, hy = rigs["JUN"]["hands"][n_]
            a0 = -math.pi / 2 - d * .9; a1 = -math.pi / 2 + d * 1.1
            _streak(c, hx, hy, .55 * h, a0, a1, h, .45)
    return move([_jun(x, y, h, p)], over=[arcs], planted=_planted(x, y, h, p))


def jun_block(t, x, y, h, d=1, stage=1, outfit="robe"):
    """High block: the staff snaps up level over the head in both hands (.2–.4), a small knee dip on the impact
    (.6), holds, eases back to the guard."""
    n, f = labs(d)
    p = _jun_base(t, d)
    k = ease(seg(t, .2, .4)) * (1 - ease(seg(t, 1.3, 1.7)))
    kx = ease(seg(t, .2, .3)) * (1 - ease(seg(t, 1.6, 1.7)))           # sideways first (below the face) …
    ky = ease(seg(t, .26, .4)) * (1 - ease(seg(t, 1.3, 1.6)))          # … then up beside the head
    hit = math.exp(-((t - .62) / .08) ** 2)
    # each hand rises on ITS OWN side of the head (near hand to the back side, far hand to the front): no arm
    # crosses the face; the staff sits level above the head
    p["reach"] = {n: (d * lerp(.22, -.20, kx), lerp(-.55, -1.06, ky) + .03 * hit),
                  f: (d * lerp(.10, .30, kx), lerp(-.42, -1.08, ky) + .03 * hit)}
    p["staff"] = {"hand": n, "hand2": f, "grip": lerp(.62, .70, k)}
    p["root_y"] = .05 * hit + .02 * k
    p["emo"] = "focused"
    return move([_jun(x, y, h, p)], planted=_planted(x, y, h, p))


def jun_sweep(t, x, y, h, d=1, stage=1, outfit="robe"):
    """Low sweep: drops into a crouch, the staff foot skims along the floor from behind to in front of him
    (.35–.75, motion streak), then rises."""
    n, f = labs(d)
    p = _jun_base(t, d)
    cr = ease(seg(t, 0, .3)) * (1 - ease(seg(t, 1.2, 1.7)))
    k = ease(seg(t, .35, .75))
    p["root_y"] = .14 * cr
    p["ankles"] = {n: mx(d, (-.13, -SOLE)), f: mx(d, (.14, -SOLE))}          # wide stance from the start (feet locked)
    p["lean"] = .10 * d * cr
    hand = (d * lerp(-.05, .30, k), -.42 + .14 * cr)
    p["reach"] = {n: hand}
    foot = (x + d * lerp(-.75, .95, k) * h, y - .03 * h)
    p["staff"] = {"hand": n, "foot": foot} if cr > .3 else {"hand": n, "ang": d * .10}
    p["emo"] = "focused"

    def dust(c, rigs):
        if .35 < t < .85:
            _streak(c, foot[0] - d * .35 * h, y - .03 * h, .35 * h, math.pi / 2 - .3, math.pi / 2 + .3, h, .25)
    return move([_jun(x, y, h, p)], over=[dust], planted=_planted(x, y, h, p))


def jun_haircut(t, x, y, h, d=1, stage=5, outfit="robe"):
    """'Every spring, Jun cuts it with one swing of his staff': Ben (stage `stage`, long hair) sits cross-legged
    facing the camera; Jun beside him winds up (.4–.9) and swings the staff once level behind Ben's neck
    (.9–1.05, streak); the long hair is gone at the swing and the cut locks fall to the ground (1.05–2.0)."""
    n, f = labs(d)
    hb = CA.height("BEN", stage) * h / CA.height("JUN")            # Ben at the same world scale as Jun
    bx = x + d * .75 * h
    cut = t >= 1.0
    pb = {"face": 0., "emo": "shock" if 1.0 <= t < 1.6 else "smile", "blink": 1. if not cut else 0.,
          "root_y": .30, "ankles": {"l": (-.05, -.045), "r": (.05, -.045)}, "knees": "out",
          "hands": {"l": "open", "r": "open"}, "motion_yaw": 0., "mane": 0. if cut else .50, "beard": 0.}
    body_reach(pb, {"l": (-.20, -.16), "r": (.20, -.16)})
    p = _jun_base(t, d)
    wind = ease(seg(t, .4, .9)); sw = seg(t, .9, 1.05); back = ease(seg(t, 1.5, 2.1))
    a = d * (lerp(.10, -1.2, wind) + 2.6 * ease(sw) - 1.3 * back) if t >= .4 else d * .10
    p["reach"] = {n: (d * lerp(lerp(.20, .34, wind), .20, back), lerp(lerp(-.60, -.64, wind), -.60, back))}
    p["staff"] = ({"hand": n, "ang": d * .10} if t < .4 or t >= 2.1 else {"hand": n, "ang": a, "grip": lerp(.12, .62, back)})
    p["emo"] = "focused" if .4 < t < 1.3 else "smile"
    rnd = random.Random(7)
    locks = [((1 if i % 2 else -1) * rnd.uniform(.24, .40), rnd.uniform(-.05, .15), rnd.uniform(0, 6.28))
             for i in range(10)]                                   # cut locks fall beside the shoulders, not the face

    def falling(c, rigs):
        if not cut:
            return
        k = seg(t, 1.0, 2.0)
        hx, hy, R = rigs["BEN"]["head"]
        for i, (dx, dy, a0) in enumerate(locks):
            px = hx + dx * hb + .05 * hb * math.sin(t * 3 + a0)
            py = min(hy + R + dy * hb * .3 + (y - hy) * k ** 1.6, y - .01 * hb)
            BB._curl_mass(c, BB._curl_lock(px, py - .09 * hb, px + .02 * hb, py, px, .026 * hb, 4), BB.HAIR, R)
        if t < 1.15:
            _streak(c, rigs["JUN"]["hands"][n][0], rigs["JUN"]["hands"][n][1], STAFF_R * h, -math.pi / 2 - d * 1.3,
                    -math.pi / 2 + d * 1.5, h, .5)
    # Jun is drawn FIRST (a step behind Ben): the staff passes behind Ben's neck, never across his face
    return move([_jun(x, y - .02 * h, h, p), ben(hb, bx, y, pb, stage, outfit)], over=[falling],
                planted={"BEN": {lab: (bx + v[0] * hb, y + v[1] * hb) for lab, v in pb["ankles"].items()},
                         **_planted(x, y - .02 * h, h, p)})


STAFF_R = CA.STAFF_LEN * .88


MOVES = dict(fight_stance=fight_stance, petal_catch=petal_catch, bamboo_jump=bamboo_jump, water_run=water_run,
             waterfall_split=waterfall_split, wall_run=wall_run, catch_person=catch_person,
             dodgeball_catch=dodgeball_catch, block_and_fall=block_and_fall, lantern_run=lantern_run,
             gate_push=gate_push, hair_cut=hair_cut, falls_in_pond=falls_in_pond, training_pushup=training_pushup,
             meditate=meditate, jun_lean=jun_lean, jun_point=jun_point, jun_spin=jun_spin, jun_strike=jun_strike,
             jun_block=jun_block, jun_sweep=jun_sweep, jun_haircut=jun_haircut)
