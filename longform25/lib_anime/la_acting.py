"""WhatIfVille shared ACTING (lib_anime, 2026-12-22): contact, two people, crowds, walking, carrying, framing, checks.

    import la_cast as K, la_moves as M, la_acting as A
    r = A.pair(c, "hug", x, floor, t, d=1, scale=s, who=("MOM", "ROSIE"))      # x = the middle; {"MOM": rig, "ROSIE": rig, ...}
    p = A.touch(p, "BEN", x, floor, scale, r=(X, Y))                            # right hand ON a world point, arm never stretched
    w = A.Walk("BEN", x0=300, x1=900, scale=s, t0=.5); w.draw(c, floor, t)      # feet locked to the floor, stands before / after
    aud = A.Audience(A.rows(200, 1700, 560, 860, 4, 12, 190, 330), seed=3); aud.draw(c, t, [(0, "watch"), (3.2, "gasp"), (5, "laugh")])
    q = A.Queue(c); q.at(feet_y, fn); q.flush(fronts=[(base_y, fn)])            # nearer feet are painted later, always
    A.check([rig, rig ...])                                                     # every known owner error on this frame; [] = clean

PAIRS (also found by la_moves.find): 16 for any two characters + 7 film scenes. rigs["touch"] = [(name, hand xy, goal xy)] lets
a test see that hands really meet; rigs["order"] = paint order. A pair may be drawn mirrored (d=-1): nothing else changes.
"""
import math
import random
from collections import OrderedDict
from contextlib import contextmanager

import cairo
import la_cast as K
import la_moves as M
from la_moves import (ARM, CRUISE, G, INK, SOLE, TAU, _air, _base, _floor_sit, _fly_pose, _hand, _hands_side, _line, _lw, _mix, _rgb, _roll,
                      _x_castle, _x_vending, arm_of, clamp, curl, ease, front, hm, hover, kf, kneel, lead, lerp, ppm, probe, redraw_arm, run, seg)

I = K.I
_WEAR = {}                                                  # who -> wear dict of the pair being drawn
_OVER = {}                                                  # who -> pose changes (mouth, emo, look) of the pair being drawn


def _d(c, who, x, floor, p, t, scale):
    w = dict(_WEAR.get(who) or {})
    if who in _OVER:
        p = {**p, **(_OVER[who](p) if callable(_OVER[who]) else _OVER[who])}
    p = M.fit(p, who)
    r = K.draw(c, who, x, floor, p, t, scale, outfit=w.pop("outfit", None), **w)
    r.update(pose=p, d=1 if p.get("motion_yaw", 0) >= 0 else -1)
    return r


# ------------------------------------------------------------------ contact with a world point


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


def touch(p, who, x, floor, scale, **targets):
    """set hand targets given in world px: touch(p, ..., l=(X, Y), r=(X, Y)). The arm never stretches: a target
    past ARM·H from the shoulder is pulled in along the same line."""
    H = K.height(who, scale)
    if not p.get("reach"):
        d = 1 if p.get("motion_yaw", 0.) >= 0 else -1
        p = dict(p, reach=_hands_side(d))
    p = dict(p, reach=dict(p["reach"]))
    r = probe(who, x, floor, p, 0., scale)
    for lab, w in targets.items():
        sh = next(a for a in r["arms"] if math.dist(a[2], r["hands"][lab]) < 1e-3)[0]
        dd = math.dist(sh, w)
        if dd > ARM * H:
            w = lerp(sh, w, ARM * H / dd)
        p["reach"][lab] = K.local(w, who, x, floor, H, p)
    return p


reach_to = touch


# ------------------------------------------------------------------ the film scenes (rankzero), staged for their own cast
GRAB_T, GRAB_IN = .95, .95
CATCH_T = .7
CASTLE_TOP = .84                    # resting surface height of the castle's front pillows (m)
CASTLE_KIDS = (("ROSIE", -1.12, .10, 1), ("BEN", .02, .0, 1), ("BLAZE", 1.18, .06, -1))
FIN_CUT, FIN_CATCH = .75, 1.25
HUG_DX, HUG_LIFT = .275, .47         # metres: chest to chest, Rosie's feet above the floor while he holds her
LIT_HUG, LIT_DROP = .85, 1.45
DROP_T = 1.0


def _path(t, p0, v0):
    """ballistic arc in metres: position and velocity t seconds after p0 with velocity v0 (y down)."""
    return (p0[0] + v0[0] * t, p0[1] + v0[1] * t + .5 * G * t * t), (v0[0], v0[1] + G * t)


def _herm(u, a, ma, b, mb):
    h = (2 * u ** 3 - 3 * u * u + 1, u ** 3 - 2 * u * u + u, -2 * u ** 3 + 3 * u * u, u ** 3 - u * u)
    dh = (6 * u * u - 6 * u, 3 * u * u - 4 * u + 1, 6 * u - 6 * u * u, 3 * u * u - 2 * u)
    f = lambda w: tuple(w[0] * a[i] + w[1] * ma[i] + w[2] * b[i] + w[3] * mb[i] for i in (0, 1))
    return f(h), f(dh)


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
    rigs = {"BEN": _d(c, "BEN", bx, bf, bp, t, scale), "ROSIE": _d(c, "ROSIE", rx, rf, rp, t, scale)}
    if u >= 0:                                                 # Ben's near upper arm lies over her hand
        redraw_arm(c, "BEN", rigs["BEN"], bk)
    rigs["glow"] = 1. if u < 0 else 0.
    return rigs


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
    rigs = {"BLAZE": _d(c, "BLAZE", zx, zf, zp, t, scale)}
    if rosie:
        br = probe("BEN", bx, bf, bp, t, scale)
        rx, rf, rp = _hold_rosie(bx, bf, bp, br, t, d, scale, (0., vy))
        if t > 1.5:
            rp.update(emo="scared", mouth=.5)
    rigs["BEN"] = _d(c, "BEN", bx, bf, bp, t, scale)
    if rosie:
        rigs["ROSIE"] = _d(c, "ROSIE", rx, rf, rp, t, scale)
        redraw_arm(c, "BEN", rigs["BEN"], bk)
    hx, hy = rigs["BEN"]["hands"][a]                            # fingers closed round the wrist
    if k > .97:
        w = K._unit(arm[1][0] - arm[2][0], arm[1][1] - arm[2][1])
        H = K.height("BEN", scale)
        c.save(); c.translate(hx, hy); c.rotate(math.atan2(w[1], w[0]))
        for j in range(3):
            I.rrect(c, (-.028 + .019 * j) * H, -.036 * H, .017 * H, .064 * H, .008 * H)
            _rgb(c, K.CAST["BEN"]["skin"]); c.fill_preserve(); _rgb(c, "6b4a3c"); c.set_line_width(_lw(H, .0035)); c.stroke()
        c.restore()
    rigs["grip"] = grip
    return rigs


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


def castle_fall(c, x, floor, t, d, scale, h0=4., props=True):
    """Rosie, Ben and Blaze fall from h0 m, sink into the castle, bounce twice and end sitting on it, facing each other.
    floor = the ground under the castle; the cushion gives under each of them (rigs['squash'] for the set's castle)."""
    m = ppm(scale)
    st = [(w, dx * d, bounce(t - lag, h0) if t > lag else (h0, 0., 0.), f * d) for w, dx, lag, f in CASTLE_KIDS]
    sq = max(s[2][2] for s in st)
    if props:
        _x_castle(c, x, floor, m, 1., sq * .55, "back")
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
        rigs[w] = _d(c, w, x + dx * m, fl, p, t, scale)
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
            I.rrect(c, px - .28 * m, floor - h, .56 * m, h, .20 * m); _rgb(c, cols[i % 6]); c.fill_preserve()
            _rgb(c, INK); c.set_line_width(max(1.2, .03 * m)); c.stroke()
            _line(c, [(px - .11 * m, floor - h + .13 * m), (px + .06 * m, floor - h + .13 * m)], "fffbea", .055 * m, .62)
    return fn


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
    rigs = {"ROSIE": _d(c, "ROSIE", rx, rf, rp, t, scale)}
    rigs["BEN"] = _d(c, "BEN", x, floor, bp, t, scale)
    if arm_in_front and k > .5:                                 # her near arm goes over his shoulder
        redraw_arm(c, "ROSIE", rigs["ROSIE"], lead(e)[1])
    rigs["glow"] = 1. if t < FIN_CUT else 0.
    return rigs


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
        was = {ea: (e * .255, -.52), eb: (e * .235, -.455)}      # her arms leave the hug over .2 s, they do not jump
        rp["reach"] = {k_: lerp(was[k_], rp["reach"][k_], ease(seg(t, LIT_DROP, LIT_DROP + .2))) for k_ in "lr"}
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
    rigs = {"LROSIE": _d(c, "LROSIE", rx, rf, rp, t, scale)}
    rigs["LBEN"] = _d(c, "LBEN", bx, floor, bp, t, scale)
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
    bp = kneel(d, "LBEN", "sad", {a: (d * .2, -.4), bk: (d * .02, -.30)})
    bp.update(lean=d * .12, look=(.7 * d, .5))
    hand = (tip[0] - d * .055 * m, tip[1] - .055 * m)
    bp = reach_to(bp, "LBEN", bx, floor, scale, **{a: hand})
    rigs = {"LROSIE": _d(c, "LROSIE", x, floor, rp, t, scale), "LBEN": _d(c, "LBEN", bx, floor, bp, t, scale)}
    hx, hy = rigs["LBEN"]["hands"][a]
    _line(c, [(hx - d * .02 * m, hy - .02 * m), (hx + d * .055 * m, hy + .055 * m)], "1f6a34", .026 * m)
    _line(c, [(hx - d * .02 * m, hy - .02 * m), (hx + d * .055 * m, hy + .055 * m)], "3fae5c", .017 * m)
    _hand(c, "LBEN", rigs["LBEN"], a)
    return rigs


def twins_lift(c, x, floor, t, d, scale, props=True, floor_spill=False):
    """the twins hold a vending machine lying across one raised hand each, other fist on the hip, glaring at each other; at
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
                  root_y=.012 * (1 - jolt), root_x=-e * .025 * jolt, lean=-e * .09 * jolt, arms_back=jolt < .8)      # the falling arms pass behind the face
        up = {a: (e * .235, -.945), bk: (-e * .185, -.435)}            # one hand each, the other fist on the hip: a second raised arm is too short and ends on the eye
        off = {a: (e * .24, -.62), bk: (e * .11, -.585)}
        p["reach"] = {q: lerp(up[q], off[q], jolt) for q in "lr"}
        p["reach"] = {q: (v[0], v[1] + sh / H) for q, v in p["reach"].items()}
        rigs[w] = _d(c, w, px, floor, p, t, scale)
    if props:
        c.save()                                                 # upright machine turned on its side
        shake = .02 * m * math.exp(-7 * (t - ti)) * math.sin(50 * (t - ti)) if down else 0.
        c.translate(x - half, floor - hold_y + y + sh + shake); c.rotate(math.pi / 2)
        c.translate(-.47 * m, 0)
        _x_vending(c, 0, 0, m, 0)
        c.restore()
        if t < DROP_T + .10:
            for w, sd in (("TWINA", -d), ("TWINB", d)):
                _hand(c, w, rigs[w], lead(-sd)[0])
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
                    I.rrect(c, -.07 * m, -.022 * m, .14 * m, .044 * m, .008 * m); _rgb(c, ("713623", "c03a4a", "d9a03a")[j % 3]); c.fill_preserve()
                    _rgb(c, INK); c.set_line_width(max(1, .007 * m)); c.stroke(); c.restore()
    rigs["impact"] = ti
    return rigs


# ------------------------------------------------------------------ two people, any two characters
def half(who):
    """half depth of the body (m): two people touch chest to chest at half(a) + half(b)."""
    b = K.CAST[who]["body"]
    return b["height"] * (.148 + .10 * b["belly"] + .05 * max(0., b["shoulder_w"] - .25))


def shoulder_y(who, scale):
    return M.legs(who)["sh_y"] * K.height(who, scale)


def _two(x, d, gap, scale):
    """floor x of the left-of-facing person (faces d) and of the other one (faces -d), gap in metres, x = the middle"""
    m = ppm(scale)
    return x - d * gap * m / 2, x + d * gap * m / 2


def _out(c, t, scale, people, over=(), touch=()):
    """draw [(who, x, floor, pose)] in this order, then single arms again on top: over = [(who, arm)]"""
    rigs = {}
    for who, x, f, p in people:
        rigs[who] = _d(c, who, x, f, p, t, scale)
    for who, lab in over:
        redraw_arm(c, who, rigs[who], lab)
    rigs["order"], rigs["over"] = [q[0] for q in people], list(over)
    rigs["touch"] = [(n, rigs[w]["hands"][lab], goal(rigs) if callable(goal) else goal) for n, w, lab, goal in touch]
    return rigs


def _back(r, e, y, off=-.052, lo=.05, hi=.27):
    """a point on the back of a person facing e at world height y (between the shoulders and the waist)"""
    return on_body(r, e, clamp((y - r["collar"][1]) / r["h"], lo, hi), off)


def hug(c, x, floor, t, d, scale, who=("BEN", "ROSIE"), k=None, emo="happy"):
    """standing hug: a step together, arms round the back; the taller one stands behind, both faces free (1.6 s, holds)."""
    if hm(who[0]) < hm(who[1]):                              # one staging for both role orders: the taller one is p1
        who, d = who[::-1], -d
    p1, p2 = who
    k = ease(seg(t, .1, .9)) if k is None else k
    tiny = min(hm(p1), hm(p2)) < .74 * max(hm(p1), hm(p2))
    e, m = -d, ppm(scale)
    H1, H2 = K.height(p1, scale), K.height(p2, scale)
    gap = lerp((half(p1) + half(p2)) * 1.5, (half(p1) + half(p2)) * (.62 if min(hm(p1), hm(p2)) < .6 * max(hm(p1), hm(p2)) else .80 if tiny else .72 if min(hm(p1), hm(p2)) < .86 * max(hm(p1), hm(p2)) else .90 if max(K.CAST[w]["body"]["shoulder_w"] for w in who) > .33 else .97), k)
    x1, x2 = _two(x, d, gap, scale)
    dh = (hm(p1) - hm(p2)) / max(hm(p1), hm(p2))
    s = .004 * math.sin(TAU * .4 * t)
    def body(f, w, up):
        return _base(f, 1.0, emo=emo, lean=f * (.07 + .10 * max(0., up) + s) * k, face_yaw=f * lerp(.9, .38, k), look=(.4 * f, .35 * up * 3 - .1), mouth=.3 if emo == "happy" else 0.,
                     face_roll=f * (.02 + .10 * clamp(up * 3, -1, 1)) * k)
    def low(f, w):                                           # the grown-up goes down on one knee to a child
        q = kneel(f, w, emo)
        return {**q, "lean": f * .10 * k, "face_yaw": f * lerp(.9, .42, k), "look": (.4 * f, .4), "mouth": .3, "face_roll": f * .05 * k, "reach": _hands_side(f)}
    b1 = low(d, p1) if tiny and dh > 0 else body(d, p1, 0. if tiny else dh)
    b2 = low(e, p2) if tiny and dh < 0 else body(e, p2, 0. if tiny else -dh)
    r1, r2 = probe(p1, x1, floor, b1, t, scale), probe(p2, x2, floor, b2, t, scale)
    (a1, k1), (a2, k2) = lead(d), lead(e)
    y1, y2 = r1["collar"][1], r2["collar"][1]
    g1 = {k1: _back(r2, e, y1 + .175 * H1, lo=.13), a1: _back(r2, e, y1 + .245 * H1, lo=.17)}
    chest = .02 if tiny else -.052                           # a child's arms do not get round a grown-up: they hold the sides
    g2 = {a2: _back(r1, d, y2 + .06 * H2, chest, .03), k2: _back(r1, d, y2 + .12 * H2, chest, .06)}
    if tiny and dh < 0:
        g1 = {k1: _back(r2, e, y1 + .12 * H1, .02, .06), a1: _back(r2, e, y1 + .06 * H1, .02, .03)}
        g2 = {a2: _back(r1, d, y2 + .245 * H2, lo=.22), k2: _back(r1, d, y2 + .175 * H2, lo=.19)}
    f1, f2 = touch(b1, p1, x1, floor, scale, **g1), touch(b2, p2, x2, floor, scale, **g2)
    opened = lambda f, w: {lead(f)[0]: (f * front(w, .27), -.62), lead(f)[1]: (f * front(w, .24), -.56)}
    rest = lambda f, w: _hands_side(f)
    for p, full, f, w in ((b1, f1, d, p1), (b2, f2, e, p2)):
        o, r0 = opened(f, w), rest(f, w)
        p["reach"] = {q: lerp(lerp(r0[q], o[q], min(1., k * 2)), full["reach"][q], ease(seg(k, .5, 1.))) for q in "lr"}
    ppl = [(p2, x2, floor, b2), (p1, x1, floor, b1)]
    over = [(p2, k2)] if k > .5 else []
    q1, q2 = probe(p1, x1, floor, b1, t, scale)["head"], probe(p2, x2, floor, b2, t, scale)["head"]
    if q2[1] - q2[2] > q1[1] + .25 * q1[2]:                  # the child's head ends under his mouth: child in front, his near arm goes round it.
        ppl, over = ppl[::-1], [(p1, k1)] if k > .5 else []
    # otherwise the taller one (p1) is in front: both faces stay free
    def on_her(r):                                           # anywhere on the visible width of the body counts as touching
        h = r[p1]["hands"][k1]
        g = on_body(r[p2], e, clamp((h[1] - r[p2]["collar"][1]) / r[p2]["h"], .03, .3), 0.)
        return clamp(h[0], g[0] - .5 * half(p2) * m, g[0] + .5 * half(p2) * m), g[1]
    return _out(c, t, scale, ppl, over, [("arm round the body", p1, k1, on_her)] if k >= 1 else ())


def comfort(c, x, floor, t, d, scale, who=("ROSIE", "BEN")):
    """one stands beside a sad one and lays a hand on the near shoulder (from .6 s), a slow pat."""
    p1, p2 = who
    x1, x2 = _two(x, d, (half(p1) + half(p2)) * 1.25, scale)
    k = ease(seg(t, .15, .6))
    b2 = M.pose("slump", t, d, p2)
    b2["face_yaw"] = d * .25
    r2 = probe(p2, x2, floor, b2, t, scale)
    H2 = r2["h"]
    near = min((a[0] for a in r2["arms"]), key=lambda q: q[0] * d)
    goal = (near[0] + d * .012 * H2, near[1] - .036 * H2 - .010 * H2 * max(0., math.sin(TAU * 1.1 * t)) * (t > .9))
    small = hm(p2) < .78 * hm(p1)                              # to a child one goes down on a knee
    b1 = _base(d, .75, emo="sad", look=(.8 * d, .1), mouth=.15 + .2 * abs(math.sin(TAU * 2.6 * t)), lean=d * .05 * k)
    a, _ = lead(d)
    if small:
        b1 = {**kneel(d, p1, "sad"), "look": (.7 * d, .1), "mouth": b1["mouth"], "reach": _hands_side(d)}
        x1 = x2 - d * (half(p1) + half(p2)) * 1.15 * ppm(scale)
    s1 = max((q[0] for q in probe(p1, x1, floor, b1, t, scale)["arms"]), key=lambda q: q[0] * d)
    H1 = K.height(p1, scale)
    if goal[1] < s1[1] - .12 * H1:                             # a taller one: the hand goes to the upper arm
        goal = (goal[0], s1[1] - .12 * H1)
    need = math.sqrt(max(0., (.300 * H1) ** 2 - (goal[1] - s1[1]) ** 2))
    x1 += d * max(0., (goal[0] - s1[0]) * d - need)
    f = touch(b1, p1, x1, floor, scale, **{a: goal})
    b1["reach"] = {**_hands_side(d), a: lerp(_hands_side(d)[a], f["reach"][a], k)}
    return _out(c, t, scale, [(p2, x2, floor, b2), (p1, x1, floor, b1)], touch=[("hand on shoulder", p1, a, goal)] if k >= 1 else ())


def hold_hands(c, x, floor, t, d, scale, who=("BEN", "ROSIE"), walk=False):
    """side by side, inner hands together; walk=True: both walk at the same speed (rigs['travel'] px: add it to x)."""
    p1, p2 = who
    x1, x2 = _two(x, d, (half(p1) + half(p2)) * 1.18, scale)
    H1, H2 = K.height(p1, scale), K.height(p2, scale)
    if walk:
        v = lambda w: M.pose("walk", 1., d, w)["travel"] * K.height(w, 1.)
        b1 = M.walk(t, d, p1, emo="smile")
        b2 = M.walk(t * v(p1) / v(p2), d, p2, emo="smile")
        tr = b1["travel"] * H1
        x1, x2 = x1 + tr, x2 + tr
    else:
        b1, b2, tr = M.pose("idle", t, d, p1), M.pose("idle", t + .4, d, p2), 0.
        b1.update(emo="smile", face_yaw=d * .6, look=(.8 * d, 0)), b2.update(emo="smile", face_yaw=-d * .35, look=(-.8 * d, 0))
    yw = .45 if walk and min(H1, H2) > .8 * max(H1, H2) else .22
    b1.update(motion_yaw=d * yw), b2.update(motion_yaw=d * yw)
    r1, r2 = probe(p1, x1, floor, b1, t, scale), probe(p2, x2, floor, b2, t, scale)
    s1 = max((q[0] for q in r1["arms"]), key=lambda q: q[0] * d)
    s2 = min((q[0] for q in r2["arms"]), key=lambda q: q[0] * d)
    y = max(s1[1], s2[1]) + .255 * min(H1, H2)
    y = min(y, s1[1] + .30 * H1, s2[1] + .30 * H2)
    g = ((s1[0] + s2[0]) / 2 + (.02 * H1 * math.sin(TAU * t * .9) if walk else 0.), y)
    if min(H1, H2) < .74 * max(H1, H2):                      # a child reaches out to the side and up, the grown-up's arm hangs straight down
        tall, st, ss = (1, s1, s2) if H1 > H2 else (2, s2, s1)
        f = d if tall == 1 else -d                           # from the tall one to the child
        gx, gy = st[0] + f * .05 * max(H1, H2), min(st[1] + .306 * max(H1, H2), ss[1] + .10 * min(H1, H2))
        move = gx + f * .20 * min(H1, H2) - ss[0]
        x1, x2 = (x1, x2 + move) if tall == 1 else (x1 + move, x2)
        g = (gx, gy)
    l1, l2 = lead(d)[0], lead(d)[1]
    b1, b2 = touch(b1, p1, x1, floor, scale, **{l1: g}), touch(b2, p2, x2, floor, scale, **{l2: g})
    rg = _out(c, t, scale, [(p2, x2, floor, b2), (p1, x1, floor, b1)], touch=[("hands", p1, l1, g), ("hands", p2, l2, g)])
    _hand(c, p1, rg[p1], l1)
    rg["travel"] = tr
    return rg


def _meet(c, x, floor, t, d, scale, who, gap, y, k, emo, extra=None, over_first=False, name="hands", both=None, lean=.03):
    """two people facing each other whose leading hands meet at the middle at height y (px above the floor); k 0..1"""
    p1, p2 = who
    x1, x2 = _two(x, d, _near(who, scale, y, gap), scale)
    out = []
    g = (x, floor - y)
    for w, xx, f, em in ((p1, x1, d, emo[0]), (p2, x2, -d, emo[1])):
        a, _ = lead(f)
        b = _base(f, .85, emo=em, look=(.9 * f, 0.), lean=f * lean * k, face_yaw=f * .75)
        if extra:
            b.update(extra(w, f))
        off = (g[0] - f * .010 * K.height(w, scale), g[1])
        full = touch(b, w, xx, floor, scale, **{a: off})
        base = b.get("reach") or _hands_side(f)
        b["reach"] = {**base, a: lerp(base[a], full["reach"][a], k)}
        out.append((w, xx, floor, b, a, off))
    r = _out(c, t, scale, [q[:4] for q in out[::-1]], touch=[(name, q[0], q[4], q[5]) for q in out] if k >= .999 else ())
    if k > .85:                                              # both hands stay visible at the meeting point
        for q in out[::-1]:
            _hand(c, q[0], r[q[0]], q[4])
    return r


def _y(who, scale, want):
    """height above the floor (px) near `want` that BOTH arms reach from their own shoulders"""
    lo = max(-shoulder_y(w, scale) - .25 * K.height(w, scale) for w in who)
    hi = min(-shoulder_y(w, scale) + .25 * K.height(w, scale) for w in who)
    return clamp(want, lo, hi) if lo <= hi else (lo + hi) / 2


def _near(who, scale, y, gap):
    """`gap` (m), made smaller until both leading hands really reach the middle at height y (px)"""
    m, out = ppm(scale), []
    for w in who:
        dy = abs(-shoulder_y(w, scale) - y)
        out.append(math.sqrt(max(0., (.300 * K.height(w, scale)) ** 2 - dy * dy)) / m + .30 * K.CAST[w]["body"]["shoulder_w"] * hm(w))
    return min(gap, 2 * min(out))


def _gap(who, arm=.50):
    """distance (m) at which both reach the middle with a natural bend"""
    return sum(half(w) * .35 + arm * .5 * .62 * hm(w) for w in who)


def high_five(c, x, floor, t, d, scale, who=("BEN", "OMAR")):
    """hands swing up and meet above the shoulders at t = .45, bounce apart by 1.1 s. rigs['hit'] = the point."""
    k = kf(t, [(0, 0.), (.45, 1.), (.55, 1.), (1.1, 0.)])
    m = ppm(scale)
    y = _y(who, scale, min(hm(w) * .82 for w in who) * m)
    r = _meet(c, x, floor, t, d, scale, who, _gap(who, .95), y, k, ("happy", "happy"), lambda w, f: dict(mouth=.6), name="palms")
    r["hit"] = (x, floor - y)
    return r


def fist_bump(c, x, floor, t, d, scale, who=("BEN", "OMAR")):
    """fists meet at chest height at t = .4 and stay till .7."""
    k = kf(t, [(0, 0.), (.4, 1.), (.7, 1.), (1.1, 0.)])
    y = _y(who, scale, min(-shoulder_y(w, scale) for w in who) * .90)
    return _meet(c, x, floor, t, d, scale, who, _gap(who, .56), y, k, ("smile", "smile"), name="fists")


def handshake(c, x, floor, t, d, scale, who=("DAD", "TEACHER")):
    """hands together at the waist-chest line from .4 s, three pumps, apart after 1.7 s."""
    k = kf(t, [(0, 0.), (.4, 1.), (1.7, 1.), (2.1, 0.)])
    m = ppm(scale)
    y = _y(who, scale, min(-shoulder_y(w, scale) for w in who) * .80) + .018 * m * math.sin(TAU * 1.9 * t) * (.45 < t < 1.65)
    r = _meet(c, x, floor, t, d, scale, who, _gap(who, .52), y, k, ("smile", "smile"))
    if k > .95:
        _hand(c, who[0], r[who[0]], lead(d)[0])
    return r


def hand_over(c, x, floor, t, d, scale, who=("ROSIE", "BEN"), obj=None, props=False):
    """the first gives, the second takes: both hold it .5-.8 s, then it goes to the second one's chest (1.5 s).
    rigs['object'] = (x, y, owner); obj(c, x, y, H) paints it (props=True without obj: a small gift)."""
    p1, p2 = who
    out, k_in, k_out = [], ease(seg(t, .0, .45)), ease(seg(t, .85, 1.35))
    y = _y(who, scale, min(-shoulder_y(w, scale) for w in who) * .86)
    x1, x2 = _two(x, d, _near(who, scale, y, _gap(who, .60)), scale)
    pt = (x, floor - y)
    give = (x1 + d * front(p1, .19) * K.height(p1, scale), floor + shoulder_y(p1, scale) * .84)
    take = (x2 - d * front(p2, .17) * K.height(p2, scale), floor + shoulder_y(p2, scale) * .84)
    ob = lerp(give, pt, k_in) if t < .85 else lerp(pt, take, k_out)
    for w, xx, f in ((p1, x1, d), (p2, x2, -d)):
        a, bk = lead(f)
        first = w == p1
        b = _base(f, .85, emo="smile" if first else ("surprise" if t < .5 else "happy"), look=(.9 * f, .3 if first else .5), lean=f * .03 * (k_in - k_out), mouth=.2, reach=_hands_side(f))
        grip = (ob[0] - f * .038 * K.height(w, scale), ob[1] + .010 * K.height(w, scale))
        on = 1 - ease(seg(t, .80, 1.15)) if first else ease(seg(t, .12, .5))
        full = touch(b, w, xx, floor, scale, **{a: grip})
        b["reach"] = {**b["reach"], a: lerp(b["reach"][a], full["reach"][a], on)}
        out.append((w, xx, floor, b, a, grip, on))
    r = _out(c, t, scale, [q[:4] for q in out[::-1]], touch=[("object", q[0], q[4], q[5]) for q in out if q[6] >= .999])
    r["object"] = (*ob, p1 if t < .8 else p2)
    if props or obj:
        (obj or gift)(c, ob[0], ob[1], K.height(p1, scale))
        for q in out:
            if q[6] > .9:
                _hand(c, q[0], r[q[0]], q[4])
    return r


def gift(c, x, y, H, col="e2504a"):
    s = .085 * H
    I.rrect(c, x - s / 2, y - s * .62, s, s * .78, .006 * H); _rgb(c, col); c.fill_preserve(); _rgb(c, "4a1c1c"); c.set_line_width(_lw(H, .005)); c.stroke()
    c.rectangle(x - .008 * H, y - s * .62, .016 * H, s * .78); _rgb(c, "ffd35a"); c.fill()
    for sd in (-1, 1):
        I.ell(c, x + sd * .014 * H, y - s * .70, .014 * H, .009 * H); _rgb(c, "ffd35a"); c.fill_preserve(); _rgb(c, "7a5a10"); c.set_line_width(_lw(H, .003)); c.stroke()


def help_up(c, x, floor, t, d, scale, who=("ROSIE", "BEN")):
    """the second sits on the floor; hands close at .5 s, he is pulled to his feet by 1.6 s. The helper stands a step further back."""
    p1, p2 = who
    if hm(p2) < .74 * hm(p1):
        raise ValueError(f"help_up: {p2} is too small for {p1}; use comfort or carry_arms")
    _strong(p1, p2, "help_up", .74)
    H1, H2 = K.height(p1, scale), K.height(p2, scale)
    e, up = -d, ease(seg(t, .6, 1.6))
    y0 = [probe(w, 0., 0., q, 0., scale)["arms"][0][0][1] for w, q in ((p1, _base(d, .85, lean=d * .2, root_y=.055, reach=_hands_side(d))), (p2, _floor_sit(e, p2, 0.)))]
    far = math.sqrt(max(0., (.245 * (H1 + H2)) ** 2 - (y0[0] - y0[1]) ** 2)) / ppm(scale)
    x1, x2 = _two(x, d, min(.46 * hm(p1) + .24 * hm(p2) + .1, far + .12 * hm(p1) + .06 * hm(p2)), scale)
    b2 = M.pose("get_up", .05 + 1.10 * seg(t, .6, 1.6), e, p2)
    r2 = probe(p2, x2, floor, b2, t, scale)
    s2 = max((q[0] for q in r2["arms"]), key=lambda q: q[0] * e)
    b1 = _base(d, .85, emo="focused" if t < 1.5 else "smile", look=(.8 * d, .5 * (1 - up)), root_y=.055 * (1 - .7 * up), lean=d * (.20 * (1 - up) - .09 * math.sin(math.pi * up)), reach=_hands_side(d))
    f1 = floor - .012 * H1
    r1 = probe(p1, x1, f1, b1, t, scale)
    s1 = max((q[0] for q in r1["arms"]), key=lambda q: q[0] * d)
    L = math.dist(s1, s2)
    g = lerp(s1, s2, H1 / (H1 + H2))
    sag = max((v for v in (j * .02 * (H1 + H2) for j in range(11)) if math.dist(s1, (g[0], g[1] + v)) <= .305 * H1 and math.dist(s2, (g[0], g[1] + v)) <= .305 * H2), default=0.)
    g = (g[0], g[1] + sag)
    k = ease(seg(t, .1, .5)) * (1 - ease(seg(t, 1.6, 1.9)))
    (a1, _), (a2, _) = lead(d), lead(e)
    f1_, f2_ = touch(b1, p1, x1, f1, scale, **{a1: g}), touch(b2, p2, x2, floor, scale, **{a2: g})
    b1["reach"] = {**b1["reach"], a1: lerp(b1["reach"][a1], f1_["reach"][a1], k)}
    b2["reach"] = {**b2["reach"], a2: lerp(b2["reach"][a2], f2_["reach"][a2], k)}
    return _out(c, t, scale, [(p1, x1, f1, b1), (p2, x2, floor, b2)], touch=[("hands", p1, a1, g), ("hands", p2, a2, g)] if k >= .999 else ())


def _strong(p1, p2, what, k=.85):
    if hm(p1) < k * hm(p2):
        raise ValueError(f"{what}: {p1} is too small for {p2}; swap them or take another pair")


def piggyback(c, x, floor, t, d, scale, who=("DAD", "LROSIE"), walk=True):
    """the first carries the second on the back; walk=False stands. x = the carrier; rigs['travel'] in px."""
    p1, p2 = who
    _strong(p1, p2, "piggyback")
    H1, H2 = K.height(p1, scale), K.height(p2, scale)
    b1 = M.walk(t, d, p1, speed=.8, emo="smile") if walk else M.pose("idle", t, d, p1)
    b1["_holding"] = True
    tr = b1.pop("travel", 0.) * H1 if walk else 0.
    b1.pop("la", None), b1.pop("ra", None)
    b1.update(lean=d * .13, motion_yaw=d * .95, face_yaw=d * .55)
    x1 = x + tr
    b1["reach"] = _hands_side(d)
    r1 = probe(p1, x1, floor, b1, t, scale)
    b2 = _base(d, .85, emo="happy", mouth=.5, look=(.7 * d, -.1), face_yaw=d * .45, lean=d * .10, reach=_hands_side(d))
    a, bk = lead(d)
    leg = K.CAST[p2]["body"]["leg_len_ratio"]
    g2 = M.legs(p2)
    kx, ky = d * (g2["thigh"] * .97), -leg + .028             # the thighs go forward round his waist, the shins hang down
    b2["ankles"] = {a: (kx + d * .01, ky + g2["shin"] * .95), bk: (kx - d * .035, ky + g2["shin"] * .97)}
    b2["knees"] = {a: (kx, ky), bk: (kx, ky)}
    b2.update(_mq_air=True, no_shadow=True, _cape=False, _vel=(0., 0.))
    x2, f2 = at_shoulder(p2, r1["collar"][0] - d * (.98 * half(p2) + .62 * half(p1)) * ppm(scale), r1["collar"][1] + .115 * H1 - .03 * H2, b2, scale)
    chest = {a: on_body(r1, d, .07, .035), bk: on_body(r1, d, .085, -.005)}
    b2 = touch(b2, p2, x2, f2, scale, **chest)
    q2 = probe(p2, x2, f2, b2, t, scale)                     # his hands hold her under the knees
    (kx, ky), H = q2["knees"][bk], H2
    b1 = touch(b1, p1, x1, floor, scale, **{bk: (kx - d * .03 * H, ky + .065 * H), a: (kx + d * .10 * H, ky + .07 * H)})
    r = _out(c, t, scale, [(p2, x2, f2, b2), (p1, x1, floor, b1)])
    redraw_arm(c, p1, r[p1], bk)
    M.redraw_leg(c, p2, r[p2], bk, d * .9)                   # her leg comes forward over his sleeve, his hand is under the knee
    redraw_arm(c, p2, r[p2], bk)
    r["over"] = [(p1, bk), (p2, bk)]
    r["travel"] = tr
    return r


def carry_arms(c, x, floor, t, d, scale, who=("ROSIE", "LBEN"), walk=False, emo="scared"):
    """rescue carry: the second lies across the first one's arms, face to us, head on the trailing side."""
    p1, p2 = who
    _strong(p1, p2, "carry_arms")
    H1, H2, m = K.height(p1, scale), K.height(p2, scale), ppm(scale)
    b1 = M.walk(t, d, p1, speed=.75, emo="focused") if walk else M.pose("idle", t, d, p1)
    tr = b1.pop("travel", 0.) * H1 if walk else 0.
    b1.pop("la", None), b1.pop("ra", None)
    b1.update(lean=-d * .06, motion_yaw=d * .7, face_yaw=d * .5, reach=_hands_side(d))
    x1 = x + tr
    r1 = probe(p1, x1, floor, b1, t, scale)
    a, bk = lead(d)
    b2 = _base(d, .75, emo=emo, look=(-.2 * d, -.4), face_yaw=d * .35, face_roll=d * .30, reach={a: (d * .16, -.52), bk: (d * .07, -.50)})
    leg = K.CAST[p2]["body"]["leg_len_ratio"]
    b2["ankles"] = {a: (d * .165, -.125), bk: (d * .150, -.110)}
    b2["knees"] = {a: (d * .115, -leg * .72), bk: (d * .100, -leg * .70)}
    b2.update(_rot=-d * 1.12, _mq_air=True, no_shadow=True, _cape=False)
    hx, hy = r1["collar"][0] + d * .06 * H1, r1["collar"][1] + .205 * H1
    ox, oy = K.hip_of(p2, 0., 0., H2, b2)
    x2, f2 = hx + d * .02 * H1 - ox, hy - oy
    r2 = probe(p2, x2, f2, b2, t, scale)
    under = lambda q: (q[0], q[1] + .060 * H2)
    back, kn = under(lerp(r2["collar"], r2["hip"], .45)), under(r2["knees"][bk])
    b1 = touch(b1, p1, x1, floor, scale, **{bk: back, a: kn})
    r = _out(c, t, scale, [(p1, x1, floor, b1), (p2, x2, f2, b2)])
    _hand(c, p1, r[p1], bk), _hand(c, p1, r[p1], a)
    r["travel"] = tr
    return r


def tug_of_war(c, x, floor, t, d, scale, who=("OMAR", "TANK"), win=0., props=False):
    """both lean back on one rope; it saws to and fro, win -1..1 drags it to the first / second one. rigs['rope'] = points."""
    p1, p2 = who
    m = ppm(scale)
    s = (.07 * math.sin(TAU * .35 * t) + .55 * win * ease(seg(t, .8, 2.2))) * m * d
    x1, x2 = _two(x + s, d, 1.35 + half(p1) + half(p2), scale)
    ps, pts = [], []
    for w, xx, f, q in ((p1, x1, d, 0.), (p2, x2, -d, .4)):
        b = M.pose("pull", t + q, f, w)
        ps.append((w, xx, floor, b))
    r = _out(c, t, scale, ps)
    (a1, k1), (a2, k2) = lead(d), lead(-d)
    pts = [r[p1]["hands"][k1], r[p1]["hands"][a1], r[p2]["hands"][a2], r[p2]["hands"][k2]]
    tail = lambda q, f: (q[0] - f * .16 * m, q[1] + .22 * m)
    r["rope"] = [tail(pts[0], d)] + pts + [tail(pts[3], -d)]
    if props:
        _line(c, r["rope"], "5a4026", .048 * m), _line(c, r["rope"], "c9a063", .030 * m)
        for w, lab in ((p1, k1), (p1, a1), (p2, a2), (p2, k2)):
            _hand(c, w, r[w], lab)
    return r


def collar_grab(c, x, floor, t, d, scale, who=("BLAZE", "BEN")):
    """a bully takes the other one by the front of the shirt (from .35 s) and shouts; the other leans back, hands up."""
    p1, p2 = who
    _strong(p1, p2, "collar_grab", .75), _strong(p2, p1, "collar_grab", .75)
    x1, x2 = _two(x, d, _near(who, scale, -shoulder_y(p2, scale) * .93, _gap(who, .52)) * (.92 if hm(p1) > .95 * hm(p2) else .66), scale)
    k, e = ease(seg(t, .1, .35)), -d
    sh = .012 * math.sin(TAU * 3 * t) * k
    b2 = _base(e, .75, emo="scared", mouth=.3, lean=-e * (.09 * k + sh), look=(.8 * e, -.1), fx={"sweat"},
               reach={lead(e)[0]: (e * front(p2, .10), -.60), lead(e)[1]: (-e * .20, -.47)}, _long=(lead(e)[1],))
    r2 = probe(p2, x2, floor, b2, t, scale)
    g = on_body(r2, e, .055, .055)
    b1 = _base(d, .9, emo="angry", mouth=.4 + .4 * abs(math.sin(TAU * 2.7 * t)), lean=d * .09 * k, look=(.9 * d, 0.), reach=_hands_side(d))
    a, _ = lead(d)
    full = touch(b1, p1, x1, floor, scale, **{a: g})
    b1["reach"][a] = lerp(b1["reach"][a], full["reach"][a], k)
    return _out(c, t, scale, [(p2, x2, floor, b2), (p1, x1, floor, b1)], touch=[("shirt", p1, a, g)] if k >= 1 else ())


def whisper_to(c, x, floor, t, d, scale, who=("OMAR", "BEN")):
    """the first leans to the other one's ear behind a cupped hand; the listener looks to us, eyes to the side."""
    p1, p2 = who
    x1, x2 = _two(x, d, (half(p1) + half(p2)) * 1.12, scale)
    b1, b2 = M.pose("whisper", t, d, p1), M.pose("idle", t, d, p2)
    b2.update(motion_yaw=d * .3, face_yaw=d * .15, look=(-.9 * d, 0.), emo="surprise" if t > 1. else "neutral", face_roll=-d * .05)
    return _out(c, t, scale, [(p2, x2, floor, b2), (p1, x1, floor, b1)])


def argue(c, x, floor, t, d, scale, who=("BEN", "BLAZE"), turn=1.6):
    """two people shouting in turns; the one who listens glares with crossed arms."""
    p1, p2 = who
    x1, x2 = _two(x, d, _gap(who, .95), scale)
    first = (t % (2 * turn)) < turn
    ps = []
    for w, xx, f, on, q in ((p2, x2, -d, not first, .5), (p1, x1, d, first, 0.)):
        z, y = M.pose("angry_talk", t + q, f, w), _base(f, .6, emo="angry", look=(.9 * f, 0.), lean=-f * .03, reach=_hands_side(f))
        y["reach"] = {lead(f)[0]: (f * front(w, .06), -.50), lead(f)[1]: (-f * .13, -.36)}
        u = (t % turn) / turn
        h = ease(seg(u, 0., .14))
        ps.append((w, xx, floor, M.fit(_mix(y, z, h if on else 1 - h, w), w)))
    return _out(c, t, scale, ps)


def arm_wrestle(c, x, floor, t, d, scale, who=("OMAR", "TANK"), win=0., props=False, table=.60):
    """at a table (its top `table` m high), elbows on it, hands locked; win -1..1 = the first / second goes down (after 1 s).
    Both SIT: props=True draws stools and table, else put them on seats of the set."""
    p1, p2 = who
    _strong(p1, p2, "arm_wrestle", .75), _strong(p2, p1, "arm_wrestle", .75)
    m = ppm(scale)
    e = -d
    top = floor - table * m
    k = win * ease(seg(t, 1., 1.8)) + .10 * math.sin(TAU * .7 * t) * (1 - abs(win) * seg(t, 1., 1.8))
    g = (x + d * k * .17 * m, top - (.235 - .13 * abs(k)) * m)
    x1, x2 = _two(x, d, _gap(who, .60) + .10, scale)          # room for the fists between the faces
    ps, th = [], []
    for w, xx, f, em in ((p1, x1, d, "angry"), (p2, x2, e, "angry")):
        H = K.height(w, scale)
        fl = floor
        b = M.sit(t, f, w, emo=em, hands="knees")
        b.update(lean=f * .16, look=(.8 * f, .2), mouth=.4 + .2 * math.sin(TAU * 5 * t), fx={"sweat"})
        a, bk = lead(f)
        b = touch(b, w, xx, fl, scale, **{a: g, bk: (xx + f * front(w, .20) * H, top - .025 * H)})
        ps.append((w, xx, fl, b)), th.append((w, a))
        if props:
            M.bench(c, xx - f * .07 * H, floor, H, .26, M.seat_top(w))
    r = _out(c, t, scale, ps, touch=[("hands", w, lab, g) for w, lab in th])
    if props:
        for w, xx, *_ in ps:                                 # the stools above are real seats for A.check
            r[w]["seat"] = (xx - .3 * m, xx + .3 * m, r[w]["hip"][1])
        w_ = .30 * m
        for sx in (-1, 1):
            _line(c, [(x + sx * w_ * .78, top), (x + sx * w_ * .78, floor + .02 * m)], "4a2c1a", .050 * m), _line(c, [(x + sx * w_ * .78, top), (x + sx * w_ * .78, floor + .02 * m)], "8a5a3a", .032 * m)
        I.rrect(c, x - w_, top, 2 * w_, .055 * m, .012 * m); _rgb(c, "b07a4c"); c.fill_preserve(); _rgb(c, "4a2c1a"); c.set_line_width(.010 * m); c.stroke()
        for w, lab in th:
            redraw_arm(c, w, r[w], lab)
        for w, f in ((p1, d), (p2, e)):
            _hand(c, w, r[w], lead(f)[1])
    r["win"] = k
    return r


class Pair(M.Move):
    """a two- or three-person action: same fields as la_moves.Move plus who = its default cast; anyone=True: any names fit."""
    def __init__(self, fn, tags, who, dur=2., loop=False, anyone=True, hands="", prop=None, travel=False, note=""):
        super().__init__(fn, tags, hands, loop, dur, travel, False, None, prop)
        self.who, self.anyone, self.note = who, anyone, note


PAIRS = {
    "hug": Pair(hug, "hug love friend family sorry reunion happy two", ("BEN", "ROSIE"), 1.6, hands="round the back"),
    "comfort": Pair(comfort, "comfort sad friend shoulder hand support two", ("ROSIE", "BEN"), 2.4, True, hands="on the near shoulder"),
    "hold_hands": Pair(hold_hands, "hold hands love friend side two", ("BEN", "ROSIE"), 2., True, hands="inner hands", note="walk=True"),
    "high_five": Pair(high_five, "high five win friend celebrate two", ("BEN", "OMAR"), 1.1, hands="palms at t = .45"),
    "fist_bump": Pair(fist_bump, "fist bump friend hello two", ("BEN", "OMAR"), 1.1, hands="fists at t = .4"),
    "handshake": Pair(handshake, "handshake shake hello deal agree two", ("DAD", "TEACHER"), 2.1, hands="leading hands .4-1.7 s"),
    "hand_over": Pair(hand_over, "give take hand over object gift pass two", ("ROSIE", "BEN"), 1.5, hands="on the object", prop="a gift, or obj=fn(c, x, y, H)"),
    "help_up": Pair(help_up, "help up pull floor stand rescue friend two", ("ROSIE", "BEN"), 1.9, hands="leading hands .5-1.6 s"),
    "piggyback": Pair(piggyback, "carry back ride child family walk two", ("DAD", "LROSIE"), 2., True, travel=True, hands="under the legs / on the chest"),
    "carry_arms": Pair(carry_arms, "carry rescue arms hurt save hero two", ("ROSIE", "LBEN"), 2., True, travel=True, hands="under back and knees", note="walk=True"),
    "tug_of_war": Pair(tug_of_war, "tug rope pull contest fight two", ("OMAR", "TANK"), 2.9, True, hands="on the rope", prop="a rope"),
    "collar_grab": Pair(collar_grab, "bully grab shirt threat angry fight two", ("BLAZE", "BEN"), 2., True, hands="on the shirt"),
    "whisper_to": Pair(whisper_to, "whisper secret ear tell two", ("OMAR", "BEN"), 2., True, hands="beside the mouth"),
    "argue": Pair(argue, "argue shout angry fight talk two", ("BEN", "BLAZE"), 3.2, True, hands="free"),
    "arm_wrestle": Pair(arm_wrestle, "arm wrestle strong contest table sit two", ("OMAR", "TANK"), 2.4, True, hands="locked above the table", prop="table + stools"),
    "swoop_grab": Pair(swoop_grab, "fly rescue grab lift hero two", ("BEN", "ROSIE"), 2., anyone=False, note="Rosie flies in and takes Ben up, grab at .95 s"),
    "wrist_catch": Pair(wrist_catch, "catch wrist rescue fall save air three", ("BEN", "BLAZE", "ROSIE"), 2., anyone=False, note="grip at .7 s, fall after 1.5 s"),
    "castle_fall": Pair(castle_fall, "fall land bounce castle safe three", ("ROSIE", "BEN", "BLAZE"), 4., anyone=False, prop="a bouncy castle"),
    "catch_hug": Pair(finale, "fly catch hug spin love finale two", ("BEN", "ROSIE"), 3.3, anyone=False, note="she flies into his arms at 1.25 s, set down 2.6-3.1 s"),
    "little_hug": Pair(little_hug, "hug child float fall cry memory two", ("LBEN", "LROSIE"), 2.8, anyone=False),
    "write_sorry": Pair(write_sorry, "write arm cast sorry child kneel two", ("LBEN", "LROSIE"), 2., True, anyone=False, prop="a crayon"),
    "twins_lift": Pair(twins_lift, "lift strong heavy drop twins two", ("TWINA", "TWINB"), 2.4, anyone=False, prop="a vending machine"),
}
M.PAIRS.update(PAIRS)


def pair(c, name, x, floor, t=0., d=1, scale=1., who=None, wear=None, over=None, **kw):
    """Draw a pair action. who = names in the role order of PAIRS[name].who; wear = {name: dict(outfit=, cape=, hat= ...)},
    over = {name: dict(emo=, mouth=, look= ...) or fn(pose)} = changes on top of the acting (voice -> mouth goes here).
    Returns {name: rig, "order": paint order, "touch": [...], ...}."""
    pr = PAIRS[name]
    if who is not None and tuple(who) != tuple(pr.who):
        if not pr.anyone:
            raise ValueError(f"{name} is staged for {pr.who} only")
        if len(set(who)) != 2:
            raise ValueError("a pair needs two different people")
        kw["who"] = tuple(who)
    if "props" in kw and "props" not in pr.fn.__code__.co_varnames:
        kw.pop("props")
    _WEAR.clear(), _WEAR.update(wear or {}), _OVER.clear(), _OVER.update(over or {})
    try:
        r = pr.fn(c, x, floor, t, d, scale, **kw)
    finally:
        _WEAR.clear(), _OVER.clear()
    r.setdefault("order", [w for w in r if w in pr.who])
    r.setdefault("over", []), r.setdefault("touch", [])
    return r


# ------------------------------------------------------------------ walking
class Walk:
    """A walker whose feet stick to the floor: x follows the gait's own stride, so the length of the path sets the time.
    Walk("BEN", 300, 900, scale, t0=.5) -> starts at 300 at t0 and ARRIVES at exactly 900 at .t1 (one stand pose before and after).
    gait = walk, run, sad_walk, march, sneak, sprint, run_scared, carry, wear_pack ...; stand = any standing move."""
    BLEND = .22

    def __init__(self, who, x0, x1, scale=1., t0=0., gait="walk", stand="idle", stand_from=None, **kw):
        self.who, self.x0, self.x1, self.scale, self.t0, self.gait, self.stand, self.kw = who, x0, x1, scale, t0, gait, stand, kw
        self.first = stand_from or stand
        for q in {self.stand, self.first}:
            if M.MOVES[q].travel:
                raise ValueError(f"Walk: '{q}' is a gait, {who} would walk on the spot after he arrives; stand= needs a standing move ({'hold_box' if q == 'carry' else 'idle'})")
        self.d = 1 if x1 >= x0 else -1
        self.H = K.height(who, scale)
        self.v = abs(M.pose(gait, 1., self.d, who, **kw)["travel"] - M.pose(gait, 0., self.d, who, **kw)["travel"]) * self.H
        if self.v < 1e-6:
            raise ValueError(f"{gait} does not travel")
        self.t1 = t0 + abs(x1 - x0) / self.v

    def at(self, t):
        """(x, pose, moving)"""
        if t <= self.t0 or t >= self.t1:
            return (self.x0, M.pose(self.first, t, self.d, self.who), False) if t <= self.t0 else (self.x1, M.pose(self.stand, t, self.d, self.who), False)
        u = t - self.t0
        p = M.pose(self.gait, u, self.d, self.who, **self.kw)
        x = self.x0 + (p["travel"] - M.pose(self.gait, 0., self.d, self.who, **self.kw)["travel"]) * self.H
        q = self.first if u < self.BLEND else self.stand if self.t1 - t < self.BLEND else None
        if q:
            k = u / self.BLEND if u < self.BLEND else (self.t1 - t) / self.BLEND
            p = M.fit(_mix(M.pose(q, t, self.d, self.who), p, ease(k), self.who), self.who)
        p["travel"] = abs(x - self.x0) * self.d / self.H              # motion QA compares it with the real path
        return x, p, True

    def draw(self, c, floor, t, props=False, over=None, wear=None, outfit=None):
        x, p, moving = self.at(t)
        if over:
            p.update(over(p) if callable(over) else over)
        return M.draw(c, self.gait if moving else (self.first if t <= self.t0 else self.stand), self.who, x, floor, t, self.d, self.scale, props=props, p=p, travel=False, wear=wear, outfit=outfit)


# ------------------------------------------------------------------ carrying the same thing the same way in every shot
class Rise:
    """Gets up from a seat and walks off, one movement: Rise("PIKE", (seat_x, seat_top_y), 2200, floor, scale, t0=.4).draw(c, t).
    Sits until t0, stands at t0 + 1.1, then walks along `floor` and arrives at x1 at .t1. High seats (wheelchair, stool): the feet come down
    from the foot rest while he rises."""
    UP = 1.1

    def __init__(self, who, seat, x1, floor, scale=1., t0=.4, gait="walk", stand="idle"):
        self.who, self.floor, self.scale, self.t0, H = who, floor, scale, t0, K.height(who, scale)
        self.d = d = 1 if x1 >= seat[0] else -1
        self.x, self.low = M.seated_at("stand_up", who, *seat[:2], d, scale)
        self.walk = Walk(who, self.x + M.pose("stand_up", self.UP, d, who).get("root_x", 0.) * H, x1, scale, t0 + self.UP, gait, stand)
        self.t1 = self.walk.t1

    def draw(self, c, floor=None, t=0., **kw):
        u = t - self.t0
        if u >= self.UP:
            return self.walk.draw(c, self.floor, t, **kw)
        return M.draw(c, "stand_up", self.who, self.x, lerp(self.low, self.floor, ease(seg(u, .1, .7))), max(0., u), self.d, self.scale, seat="fitted", **kw)


class Hold:
    """How a person holds an object, in metres, kept across cuts: h = height of its middle above the floor, w x tall = its size,
    out = its middle in front of the body axis. Hold.of(who) gives the natural one; use ONE Hold object for all shots of a scene."""
    def __init__(self, w=.34, tall=.26, h=None, out=None, hands="sides"):
        self.w, self.tall, self.h, self.out, self.hands = w, tall, h, out, hands

    @classmethod
    def of(cls, who, w=.34, tall=.26, hands="sides"):
        return cls(w, tall, .55 * hm(who), front(who, .10) * hm(who) + w * .42, hands)

    def pose(self, p, who, x, floor, scale, d=1):
        """-> (pose with both hands on the object, (cx, cy) of the object in px). The object rides with the walk bounce."""
        m = ppm(scale)
        cx, cy = x + d * self.out * m, floor - self.h * m + .7 * p.get("root_y", 0.) * K.height(who, scale)
        a, bk = lead(d)
        far, near = (cx + d * self.w * .40 * m, cy + self.tall * .30 * m), (cx - d * self.w * .40 * m, cy + self.tall * .34 * m)
        if self.hands == "under":
            far, near = (cx + d * self.w * .22 * m, cy + self.tall * .5 * m), (cx - d * self.w * .22 * m, cy + self.tall * .5 * m)
        p = dict(p)
        p.pop("la", None), p.pop("ra", None), p.pop("elbows", None)
        return touch(p, who, x, floor, scale, **{a: far, bk: near}), (cx, cy)


# ------------------------------------------------------------------ crowds
STATES = {                                                  # state -> (move for standers, arm pose for sitters, cycles per second, frames per cycle)
    "watch": ("idle", "calm", .35, 10), "smile": ("idle", "calm", .35, 10), "laugh": ("laugh", "laugh", 1.05, 8), "cheer": ("cheer", "up", .8, 8),
    "clap": ("clap", "clap", 1.9, 6), "gasp": ("surprised", "gasp", .5, 6), "point": ("laugh_at", "point", 1.05, 8), "scared": ("cower", "gasp", 1.2, 6),
    "bored": ("slump", "calm", .25, 8), "film": ("film_phone", "film", .4, 6), "run": ("run_scared", None, 1 / .56, 10)}
CACHE_MB = 80
_cache, _bytes = OrderedDict(), [0]


def _member_pose(who, state, ph, sit):
    """one looping pose of a crowd member; ph = 0..1 of its cycle"""
    move, arms, hz, _ = STATES[state]
    s, b = math.sin(TAU * ph), abs(math.sin(TAU * ph))
    if not sit:
        if state == "run":
            per = 1. / (M.pose("run", 1., 1, who)["travel"] / (1.04 * K.CAST[who]["body"]["leg_len_ratio"] / .36))
            return M.pose("run_scared", ph * per, 1, who)
        t = ph / {"laugh": 2.1, "point": 2.1, "cheer": M.MOVES["cheer"].dur ** -1, "clap": 1.9, "gasp": .8, "watch": .35, "smile": .35, "scared": 2.}.get(state, hz)
        p = M.pose(move, t + (1. if state == "gasp" else 0.), 1, who)
        if state in ("watch", "smile"):
            p.update(emo="neutral" if state == "watch" else "smile", look=(.4, -.2))
        return p
    p = M.pose("sofa", 0., 1, who)
    w = K.CAST[who]["body"]["shoulder_w"] * .5
    y = M.legs(who)["sh_y"]
    lap = p["reach"]
    p.update(root_y=p.get("root_y", 0.) + .003 * s, look=(.25, -.3), mouth=0., emo="neutral", arms_front=True)
    if state == "smile":
        p.update(emo="smile")
    elif state == "bored":
        p.update(emo="sad", face_roll=.10, look=(.1, .6), lean=.02 * s)
    elif arms == "laugh":
        p.update(emo="happy", mouth=.4 + .5 * b, lean=.05 * s, face_roll=.07 * s, root_y=p["root_y"] - .010 * b)
        p["reach"] = {**lap, "r": (.05, y + .15 + .01 * b)}
    elif arms == "point":
        p.update(emo="happy", mouth=.4 + .5 * b, lean=.03 * s)
        p["reach"] = {**lap, "r": (w + .20, y + .02 - .02 * b)}
    elif arms == "up":
        p.update(emo="happy", mouth=.8, root_y=p["root_y"] - .015 * b)
        p["reach"] = {"l": (-w - .10, y - .27 - .03 * s), "r": (w + .10, y - .27 + .03 * s)}
    elif arms == "clap":
        g = .018 + .055 * b
        p.update(emo="happy", mouth=.4)
        p["reach"] = {"l": (-g, y + .10), "r": (g, y + .10)}
    elif arms == "gasp":
        p.update(emo="shock" if state == "gasp" else "scared", mouth=.75, lean=.004 * s, look=(.2, -.4))
        p["reach"] = {"l": (-w - .035, y + .04), "r": (w + .035, y + .04)}
    elif arms == "film":
        p.update(emo="smile")
        p["reach"] = {**lap, "r": (w + .06, y - .02 + .004 * s)}
    return M.fit(p, who)


def member_sprite(who, state, i, h, sit, d=1, lit=0.):
    """cached picture of one crowd member: frame i of the state's cycle, h = its px height (rounded to 12 %)."""
    n = STATES[state][3]
    q = 1.12 ** round(math.log(max(h, 24), 1.12))
    key = who, state, i % n, round(q, 1), sit, d
    if key in _cache:
        _cache.move_to_end(key)
        return _cache[key]
    H = q
    w_, h_ = int(H * 1.25) + 4, int(H * 1.32) + 4
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w_, h_)
    c = cairo.Context(sf)
    if d < 0:
        c.translate(w_, 0), c.scale(-1, 1)
    p = dict(_member_pose(who, state, (i % n) / n, sit), no_shadow=True, _cape=False)
    if state in ("watch", "smile") and i % n == n - 1:
        p["blink"] = 1.
    mq = K._mq()
    rec = getattr(mq, "_rec", None) if mq else None
    if rec is not None:
        mq._rec = None
    try:
        r = K.draw(c, who, w_ / 2, h_ - .09 * H, p, i / n, H / K.height(who, 1.))
        if state == "film":
            hx, hy = r["hands"]["r"]
            I.rrect(c, hx - .022 * H, hy - .085 * H, .044 * H, .082 * H, .008 * H); _rgb(c, "23222c"); c.fill()
            _hand(c, who, r, "r")
    finally:
        if rec is not None:
            mq._rec = rec
    out = _cache[key] = (sf, w_ / 2, h_ - .09 * H, H)
    _bytes[0] += w_ * h_ * 4
    while _bytes[0] > CACHE_MB * 1e6 and len(_cache) > 1:
        _, (old, *_) = _cache.popitem(last=False)
        _bytes[0] -= old.get_width() * old.get_height() * 4
    return out


def member(c, who, state, x, y, h, ph=0., sit=False, d=1, alpha=1.):
    """draw one crowd member: feet at (x, y), h = px height, ph = seconds of its own clock."""
    hz, n = STATES[state][2:]
    u = ph * hz
    sf, ax, ay, H = member_sprite(who, state, int(u * n) % n, h, sit, 1 if d >= 0 else -1)
    s = h / H
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_surface(sf, -ax, -ay); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(alpha); c.restore()


def state_at(state, t, lag=0.):
    """state may be a name or a cue list [(0, "watch"), (3.2, "gasp")]; lag = this person's reaction time"""
    if isinstance(state, str):
        return state, t
    name, t0 = state[0][1], state[0][0]
    for a, s in state:
        if t >= a + (lag if a > state[0][0] else 0.):
            name, t0 = s, a
    return name, t - t0


def rows(x0, x1, y0, y1, n_rows, per_row, h0, h1, jitter=.16, seed=0, taper=0.):
    """seats of a stand in depth: row 0 = farthest (feet at y0, people h0 px high) ... last = nearest (y1, h1). Rows are staggered.
    taper = how much narrower the far row is (0..1). -> [dict(x, y, h, row, i)], far to near"""
    rnd, out = random.Random(seed), []
    for r in range(n_rows):
        u = r / max(1, n_rows - 1)
        y, h = lerp(y0, y1, u), lerp(h0, h1, u)
        cx, hw = (x0 + x1) / 2, (x1 - x0) / 2 * (1 - taper * (1 - u))
        n = per_row if isinstance(per_row, int) else per_row[r]
        st = 2 * hw / max(1, n)
        for i in range(n):
            out.append(dict(x=cx - hw + (i + .5 + (.22 if r % 2 else -.22)) * st + rnd.uniform(-1, 1) * jitter * .4 * st, y=y, h=h, row=r, i=i))
    return out


class Audience:
    """Seated (or standing) people in depth rows, every one with an own clock, reaction time and small sway.
    Sizes follow the bench: everybody's hips are ON it and the shoes on the step in front, never on its front face.
    seats from rows(); state = name of STATES or cue list; fill < 1 leaves empty seats; people = names, else distinct extras.
    bench = colour: each row gets its bench drawn BEHIND the legs (hips on it, shoes on the step in front), None = the set has
    seats (then rows' y must be the step the feet stand on). "run" makes everybody get up and leave to the nearer side."""
    def __init__(self, seats, seed=0, people=None, sit=True, bench="9a6a45", fill=1., d=None, ages=("kid", "teen"), avoid=("blue",)):
        rnd = random.Random(seed * 7919 + 13)
        self.seats = [s for s in seats if rnd.random() <= fill]
        n = len(self.seats)
        self.sit, self.bench, self.all = sit, bench, seats
        self.step = I.mix(K.C(bench), (1., .95, .86), .42) if bench else None
        if people:
            names = [people[i % len(people)] for i in range(n)]
        else:
            pool = K.crowd(min(n, 40), seed, ages) if n else []
            names = [pool[i % len(pool)] for i in range(n)]
        self.people = [dict(s, who=w, off=rnd.random() * 9., lag=.08 + .38 * rnd.random(), sway=rnd.random() * TAU, d=d or (1 if rnd.random() < .5 else -1), quiet=rnd.random(),
                            k=M.SOFA_SEAT("BEN") / M.SOFA_SEAT(w) if sit else hm(w) / 1.45) for s, w in zip(self.seats, names)]

    def row_items(self, c, t, state="watch", alpha=1.):
        """[(feet_y, paint function)] far to near, for a Queue"""
        out = []
        for r in sorted({s["row"] for s in self.all}):
            seats = [s for s in self.all if s["row"] == r]
            ppl = [q for q in self.people if q["row"] == r]
            out.append((seats[0]["y"], lambda seats=seats, ppl=ppl: self._row(c, t, state, seats, ppl, alpha)))
        return out

    def draw(self, c, t, state="watch", alpha=1.):
        for _, fn in self.row_items(c, t, state, alpha):
            fn()

    def _row(self, c, t, state, seats, ppl, alpha):
        h, y = seats[0]["h"], seats[0]["y"]
        if self.sit and self.bench:
            top = y - M.SOFA_SEAT("BEN") * h
            a, b = min(s["x"] for s in seats) - .32 * h, max(s["x"] for s in seats) + .32 * h
            foot = y - .085 * h                                 # the bench front ends here; the shoes stand on the lighter step before it
            c.rectangle(a, top + .045 * h, b - a, foot - top - .045 * h); _rgb(c, I.dark(K.C(self.bench), .50)); c.fill()
            c.rectangle(a, foot, b - a, .125 * h); _rgb(c, self.step); c.fill()
            c.rectangle(a, foot + .125 * h, b - a, .030 * h); _rgb(c, I.dark(K.C(self.bench), .55)); c.fill()
            I.rrect(c, a, top - .020 * h, b - a, .075 * h, .015 * h); _rgb(c, self.bench); c.fill_preserve(); _rgb(c, I.dark(K.C(self.bench), .55)); c.set_line_width(max(1., .010 * h)); c.stroke()
            mq = K._mq()
            if mq is not None and hasattr(mq, "seat"):
                mq.seat(c, a, b, top)
        late = []
        for q in ppl:
            s, u = state_at(state, t, q["lag"])
            if s in ("cheer", "clap", "laugh") and q["quiet"] < .15:
                s = "smile"                                     # a few do not join in: a crowd is never one machine
            H = q["h"] * q["k"]
            if s == "run":
                if not self.sit or u > q["lag"] + .25:
                    late.append((q, u - q["lag"] - .25))
                    continue
                s = "gasp"
            sway = .006 * H * math.sin(TAU * .23 * t + q["sway"])
            member(c, q["who"], s, q["x"] + sway, y, H, t + q["off"], self.sit, q["d"], alpha)
        mid = sum(s["x"] for s in seats) / len(seats)
        for q, u in late:                                       # on their feet on the step in front of the bench, foot-true speed
            H = q["h"] * q["k"]
            d = 1 if q["x"] >= mid else -1
            v = abs(M.pose("run", 1., 1, q["who"])["travel"]) * H
            member(c, q["who"], "run", q["x"] + d * v * max(0., u), y + .02 * H, H, max(0., u) + q["off"], False, d, alpha)


def group(c, people, x0, x1, y0, y1, scale, t, states=None, face_to=None, seed=0):
    """standing people between x0 and x1, feet between y0 (far) and y1 (near), no heads on heads, each with own timing.
    scale = number or fn(y); face_to = x they all look at. -> [(feet_y, paint)] for a Queue; each paint() returns the rig."""
    rnd = random.Random(seed)
    n, out = len(people), []
    sc = scale if callable(scale) else (lambda y: scale)
    for i, w in enumerate(people):
        x = lerp(x0, x1, (i + .5) / n) + rnd.uniform(-.1, .1) * (x1 - x0) / n
        y = lerp(y0, y1, (.15, .85, .45, 1., 0.)[i % 5])
        st = (states[i % len(states)] if isinstance(states, (list, tuple)) else states) or "idle"
        d = 1 if (face_to if face_to is not None else (x0 + x1) / 2) >= x else -1
        lag = rnd.random() * 3
        out.append((y, lambda w=w, x=x, y=y, st=st, d=d, lag=lag: M.draw(c, st, w, x, y, t + (lag if M.MOVES[st].loop else 0.), d, sc(y), travel=False)))
    return sorted(out, key=lambda q: q[0])


# ------------------------------------------------------------------ paint order and power effects
class Queue:
    """Everything that stands on the floor goes through one queue: smaller feet y = farther = painted first. fronts = pieces of
    the set that stand in front (their base y). `at(y, fn, layer)`: layer -1 / +1 = forced behind / in front at the same y."""
    def __init__(self, c):
        self.c, self.items, self.rigs = c, [], []

    def at(self, y, fn, layer=0):
        self.items.append((y, layer, len(self.items), fn))

    def add(self, items):
        for y, fn in items:
            self.at(y, fn)

    def flush(self, fronts=()):
        for y, fn in fronts:
            self.at(y, fn, 1)
        for y, layer, _, fn in sorted(self.items, key=lambda q: q[:3]):
            r = fn()
            if isinstance(r, dict) and "head" in r:
                self.rigs.append(r)
        self.items = []
        return self.rigs


@contextmanager
def inside(c, cx, cy, r, soft=0.):
    """a power effect can never leave its radius: with A.inside(c, cx, cy, radius): draw flames ..."""
    c.save(); c.new_path(); c.arc(cx, cy, r, 0, TAU); c.clip()
    c.push_group()
    try:
        yield
    finally:
        c.pop_group_to_source()
        if soft:
            g = cairo.RadialGradient(cx, cy, r * (1 - soft), cx, cy, r)
            g.add_color_stop_rgba(0, 0, 0, 0, 1), g.add_color_stop_rgba(1, 0, 0, 0, 0)
            c.mask(g)
        else:
            c.paint()
        c.restore()


@contextmanager
def outside(c, cx, cy, r, big=1e5):
    """the opposite: nothing is painted inside the radius (Ben's quiet circle that switches powers off)"""
    c.save(); c.new_path(); c.rectangle(-big, -big, 2 * big, 2 * big); c.new_sub_path(); c.arc(cx, cy, r, 0, TAU)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    try:
        yield
    finally:
        c.restore()


# ------------------------------------------------------------------ dialogue
def look_at(p, who, x, floor, scale, target):
    """turn the face and the eyes to a world point (px): eyelines meet when both people look_at each other's head."""
    H = K.height(who, scale)
    hx, hy = x, floor + M.legs(who)["head_y"] * H
    dx, dy = target[0] - hx, target[1] - hy
    a = math.atan2(-dy, abs(dx) + 1e-6)
    side = clamp(dx / (.45 * H), -1, 1)
    body = p.get("motion_yaw", 0.)
    return dict(p, face_yaw=clamp(.95 * side, body - 1.2, body + 1.2), look=(.85 * side, clamp(-1.3 * a, -.9, .9)))


SIZES = {"wide": .42, "medium": .78, "mcu": 1.15, "close": 1.7}      # person height / frame height


def frame(rigs, size="medium", W=1920, H=1080, world=None):
    """camera dict(cx, cy, z) (ifn/camera convention: world point in the frame centre, zoom) that shows the heads of all rigs:
    heads on the upper third, looking room on the side a single person faces, never past `world` = (w, h) of the plate."""
    rigs = [r for r in rigs if r and "head" in r]
    top, bot = min(r["head"][1] - r["head"][2] * 1.25 for r in rigs), max(r["floor"] for r in rigs)
    lo, hi = min(r["head"][0] - r["head"][2] for r in rigs), max(r["head"][0] + r["head"][2] for r in rigs)
    z = SIZES[size] * H / (sum(r["h"] for r in rigs) / len(rigs))
    z = min(z, W * .80 / (hi - lo + .55 * rigs[0]["h"]))        # both people (and the talking hand) fit
    ey = sum(r["head"][1] for r in rigs) / len(rigs)
    cx = (lo + hi) / 2
    if len(rigs) == 1:
        cx += (1 if rigs[0]["yaw"] >= 0 else -1) * .09 * W / z
    cy = ey + (.5 - .36) * H / z
    cy = min(cy, top + .5 * H / z - .055 * H / z)               # headroom
    if size == "wide":
        cy = min(cy, bot + .10 * H / z - .5 * H / z) if bot - top < H / z else cy
    if world:
        z = max(z, W / world[0], H / world[1])
        cx, cy = clamp(cx, W / 2 / z, world[0] - W / 2 / z), clamp(cy, H / 2 / z, world[1] - H / 2 / z)
    return dict(cx=cx, cy=cy, z=z)


def to_screen(cam, q, W=1920, H=1080):
    return (q[0] - cam["cx"]) * cam["z"] + W / 2, (q[1] - cam["cy"]) * cam["z"] + H / 2


def bubble_spot(cam, speaker, others=(), w=520, h=130, W=1920, H=1080, margin=36):
    """screen place (centre x, centre y, tail xy) for a speech bubble: beside or above the speaker, on no face, inside the frame.
    None = this framing has no free place (use a wider shot)."""
    heads = [(*to_screen(cam, r["head"][:2]), r["head"][2] * cam["z"]) for r in (speaker, *others)]
    sx, sy, R = heads[0]
    s = 1 if speaker["yaw"] >= 0 else -1
    cand = [(sx - s * (R + w * .42), sy - R * 1.25), (sx, sy - R * 1.35 - h * .5), (sx - s * (R * 1.2 + w / 2), sy - R * .3), (sx + s * (R + w * .42), sy - R * 1.35),
            (sx + s * (R * 1.2 + w / 2), sy - R * .2), (sx - s * (R * 1.2 + w / 2), sy + R * .6)]
    def free(x, y):
        return all(math.hypot(hx - clamp(hx, x - w / 2, x + w / 2), hy - clamp(hy, y - h / 2, y + h / 2)) > r * 1.06 for hx, hy, r in heads)
    for x, y in cand:
        x, y = clamp(x, margin + w / 2, W - margin - w / 2), clamp(y, margin + h / 2, H - margin - h / 2)
        if free(x, y) and all(math.hypot(x - sx, y - sy) < math.hypot(x - q[0], y - q[1]) for q in heads[1:]):
            u = math.hypot(x - sx, y - sy) or 1.
            return x, y, (sx + (x - sx) / u * R * 1.12, sy + (y - sy) / u * R * 1.12)
    return None


# ------------------------------------------------------------------ the checker
def cape_angle(r):
    """degrees of the cape's tip above the horizontal (90 = a board straight up); -90 = hangs down; None = no cape"""
    if not r.get("cape"):
        return None
    tip = r["cape"][-1]
    x, y = tip[len(tip) // 2][:2]
    return math.degrees(math.atan2(r["collar"][1] - y, abs(x - r["collar"][0])))


def _over_face(arm, head, rad=.6):
    hx, hy, R = head
    sh, el, wr = arm[:3]
    for (ax, ay), (bx, by) in ((sh, el), (el, wr)):
        vx, vy = bx - ax, by - ay
        L = vx * vx + vy * vy
        s = ((hx - ax) * vx + (hy - ay) * vy) / L if L > 1e-9 else 0.
        if .15 < s < .85 and math.hypot(hx - ax - s * vx, hy - ay - s * vy) < rad * R:
            return True
    return False


def check(rigs, seats=(), radius=None, effects=(), strict=False, close=False):
    """Known owner errors on one frame. rigs = list in PAINT ORDER, or the dict of pair(). -> ["who: what", ...] ([] = clean).
    seats   [(x0, x1, top_y)] of the set for sitters drawn without a seat of their own
    radius  (cx, cy, r) + effects = [(x, y, own radius)]: power effects must stay inside
    close   True: the people touch on purpose (heads may overlap, as in a hug). strict=True raises AssertionError."""
    out, over = [], []
    if isinstance(rigs, dict) and "order" in rigs:
        over = [(rigs[w], lab) for w, lab in rigs["over"]]
        for n, a, b in rigs["touch"]:
            if math.dist(a, b) > .045 * max(rigs[w]["h"] for w in rigs["order"]):
                out.append(f"pair: {n} do not meet ({math.dist(a, b):.0f} px)")
        rigs, close = [rigs[w] for w in rigs["order"]], True
    for i, r in enumerate(rigs):
        w, p, H = r["who"], r.get("pose") or {}, r["h"]
        out += [f"{w}: {b}" for b in M.rig_issues(r, p, r.get("move") in M.FACE_OK)]
        a = cape_angle(r)
        if a is not None and not r.get("rot") and a > 62:
            out.append(f"{w}: CAPE_BOARD stands up {a:.0f} deg")
        if p.get("seat_contact", 0) >= .5 or p.get("sit"):
            spans = [r["seat"]] if r.get("seat") else list(seats)
            hx, hy = r["hip"]
            hit = [s for s in sorted(spans, key=lambda s: abs(hy - s[2])) if s[0] - .05 * H <= hx <= s[1] + .05 * H and abs(hy - s[2]) < .09 * H]
            if not hit:
                out.append(f"{w}: SEAT_MISSING hips at ({hx:.0f}, {hy:.0f}) are on no seat")
            elif max(q[1] for q in r["ankles"].values()) < hit[0][2] + .08 * H and not p.get("_bed"):
                out.append(f"{w}: SHOES_ON_SEAT feet are on the seat or its front face")
        for z in rigs[i + 1:]:
            if any(_over_face(arm, r["head"]) for arm in z["arms"]):
                out.append(f"{z['who']}->{w}: ARM_OVER_FACE")
            if not close and math.hypot(z["head"][0] - r["head"][0], z["head"][1] - r["head"][1]) < .92 * (z["head"][2] + r["head"][2]):
                out.append(f"{z['who']}+{w}: HEADS_OVERLAP")
            air = p.get("_mq_air") or (z.get("pose") or {}).get("_mq_air")
            if not close and not air and z["floor"] < r["floor"] - 4 and abs(z["x"] - r["x"]) < .35 * H:
                out.append(f"{z['who']}: WRONG_LAYER painted over {w} but stands farther away")
    for z, lab in over:
        for r in rigs:
            if r is not z and _over_face(arm_of(z, lab), r["head"]):
                out.append(f"{z['who']}->{r['who']}: ARM_OVER_FACE")
    if radius:
        cx, cy, R = radius
        out += [f"effect {j}: OUTSIDE_RADIUS by {math.hypot(x - cx, y - cy) + q - R:.0f} px" for j, (x, y, q) in enumerate(effects) if math.hypot(x - cx, y - cy) + q > R + 2]
    if strict and out:
        raise AssertionError("; ".join(out))
    return out


# ------------------------------------------------------------------ on the plates of sets_lib
class Seat(tuple):
    """(x, top_y) of a seat that also knows the floor row it stands on (paint order of a high stool or a riser)"""
    floor = 0


def _seat(x, y, floor):
    s = Seat((x, y))
    s.floor = floor
    return s


def on_seat(SL, key, seat, who, d=None):
    """arguments for M.draw on a named seat of a set: M.draw(c, "sofa", who, t=t, **A.on_seat(SL, "living_room", "sofa_l", who)).
    Front seats want sofa / sad_sofa, side seats sit / table / write. On a front seat he sits on the front EDGE, so that his
    shoes stand on the floor before the furniture: the seat_floor of the plate is under the middle of the seat, and a rig put
    there has its shoes on the front face (owner error list). Paint order: A.seat_y(...) as his feet y."""
    import sets_engine as R
    q = SL.seat(key, seat)
    name = SL.parse(key)[0]
    cam, y0, edge = R.CAMS.get(name), q["floor"], None
    if cam and q["face"] == "front":                         # the 4 old school sets have no Cam: chair seats, floor from the marks
        for _, a, b, z0, z1 in R.BLOCKS.get(name, ()):
            (xa, ya), (xb, _y), (_x, yb) = cam.P2(a, 0, min(z0, z1)), cam.P2(b, 0, min(z0, z1)), cam.P2(a, 0, max(z0, z1))
            if min(xa, xb) < q["x"] < max(xa, xb) and yb - 3 <= y0 <= ya and cam.yz(y0) - min(z0, z1) < .75:      # not a desk he sits BEHIND
                edge = max(edge or 0, ya)
    if edge is None:
        return dict(seat=_seat(q["x"], q["y"], y0), scale=q["ppm"] / K.PPM, d=d or {"left": -1}.get(q["face"], 1))
    scale = SL.ppm(key, edge) / K.PPM
    top = edge - q.get("h_m", 0.) * SL.ppm(key, edge)
    if edge - top > (M.SOFA_SEAT(who) + .10) * K.height(who, scale):      # a high bed: hips on the mattress, the feet dangle
        return dict(seat=_seat(q["x"], top, edge), scale=scale, d=d or 1)
    return dict(seat=_seat(q["x"], edge - M.SOFA_SEAT(who) * K.height(who, scale), edge), scale=scale, d=d or 1)


def seat_y(who, kw):
    """feet y of a sitter placed with on_seat, for Queue / sets_lib.paint"""
    return max(getattr(kw["seat"], "floor", 0), kw["seat"][1] + M.SOFA_SEAT(who) * K.height(who, kw["scale"]))


def on_floor(SL, key, x, y):
    """x, floor and scale of somebody standing at (x, y) of a set: M.draw(c, "talk", who, t=t, **A.on_floor(SL, key, x, y))"""
    return dict(x=x, floor=y, scale=SL.ppm(key, y) / K.PPM)


def layer(fn):
    """cairo painter fn(c) -> the fn(im_rgba) that sets_lib.paint(cast=[(feet_y, fn)]) wants"""
    def put(im):
        from PIL import Image
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, *im.size)
        fn(cairo.Context(s))
        s.flush()
        a = Image.frombuffer("RGBa", im.size, bytes(s.get_data()), "raw", "BGRa", s.get_stride(), 1).convert("RGBA")
        im.alpha_composite(a)
        return im
    return put
