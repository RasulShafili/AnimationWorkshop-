"""v2 C2/C3 fight + training moves (ninjavalley). Same contract as nv_moves: f(t, …) → move dict for MV.play
(cast entries, under/over props, planted feet, air set) + extra keys the painter uses:
  m["hit_pt"]   world point of the impact (burst + speed lines aim there)
  m["splash"]   (x, water_y, age) when Ben hits the water
Action grammar (owner v2): anticipation → 2–4-frame strike → impact → hold. Timings are in MOVE time: the painter
passes the hit time (after the slow-motion remap, KT.mt) so picture, shake and sound meet on the same frame.
Jun = .75 × Ben's film height, staff pose key (cast.staff_line): the shaft always runs through his gripping fist."""
import math

import cairo

import cast as CA
import ifnlib as I
import nv_moves as MV
from nv_moves import (SOLE, labs, mx, yaw_of, body_reach, guard, kf, seg, lerp, ease, move, ben, char, wsf,
                      world_reach, _jun_base, _streak, _splash)


def jun_h(hb, stage):
    return CA.height("JUN") * wsf(hb, stage)


def _jun(x, y, hj, p, rot=None):
    return char("JUN", x, y, p, scale=hj / CA.height("JUN"), rot=rot)


def _feet(who, x, y, h, p):
    return {who: {lab: (x + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}}


_SCRATCH = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 1, 1))


def dry_rig(e, t=0.):
    """Rig of a cast entry without drawing it (1×1 scratch surface): used to aim a block at the real staff."""
    import motionqa as MQ
    saved, MQ._rec = MQ._rec, None
    try:
        return CA.draw(_SCRATCH, e["who"], e["x"], e["y"], dict(e["pose"]), t, e["scale"], e["stage"], e["outfit"])
    finally:
        MQ._rec = saved


def _jun_lean_pose(t, d, emo="smile"):
    n, f = labs(d)
    p = _jun_base(t, d)
    p["root_y"] = .004 * math.sin(t * 2.2)
    p["staff"] = {"hand": n, "ang": d * .10}
    p["emo"] = emo
    return p


# ------------------------------------------------------------------ flip into the water (shared)
def _flip(t, t0, t1, x0, y0, x1, wl, h, d, apex=.45, turns=.85):
    """Ben swept off his feet: hips fly backwards (-d) on a parabola from the floor point (x0, y0) to the water at
    x1, rotating heels-over-head. Returns (floor point, pose extras, rot) or None after the entry."""
    k = seg(t, t0, t1)
    hx = lerp(x0, x1, k)
    hy = lerp(y0 - .36 * h, wl - .10 * h, k * k) - apex * h * math.sin(math.pi * min(1., k * 1.05))
    ang = -d * turns * math.tau * ease(k) * 1.0
    n, f = labs(d)
    tuck = math.sin(math.pi * k)
    p = {"motion_yaw": yaw_of(d, .55), "emo": "shock", "hands": {"l": "open", "r": "open"}, "no_shadow": True,
         "ankles": {n: mx(d, (-.04 + .10 * tuck, -SOLE - .16 * tuck)), f: mx(d, (.08 + .10 * tuck, -SOLE - .12 * tuck))}}
    body_reach(p, {n: mx(d, (.22, -.62)), f: mx(d, (.36, -.80))})      # both arms reach forward (never thrown back)
    return (hx, hy + .36 * h), p, (ang, hx, hy)


def _popup(t, t_in, x, wl, h, d):
    """head + hands above the water after the splash (falls_in_pond end pose), dazed"""
    up = ease(seg(t, t_in + .35, t_in + .7))
    p = {"face": .3 * d, "emo": "sad" if up > .6 else "shock", "mouth": 0., "hands": {"l": "open", "r": "open"},
         "la": (-.4, -.9), "ra": (.4, .9)}
    return (x, wl + .80 * h - .26 * h * up), p


# ------------------------------------------------------------------ c03_n5b / c03_n9b morning spar on the pier
def spar_round(t, x, y, h, d=-1, stage=2, outfit="robe", gap=.92, wl=None, splash_dx=1.45, t_hit=.66,
               jun_first="lean", punch=True, apex=.45):
    """Ben (facing d, toward Jun) on the pier, Jun at x + d·gap·h facing back. Ben: guard → anticipation (rear fist
    pulled back, weight down) → 2-frame straight punch over Jun's head (Jun ducks) → Jun's low staff sweep takes
    his ankles at t_hit → Ben flips backwards into the lake (behind him, -d) → splash → his head pops up.
    jun_first='smile': Jun starts the round already smiling (c03_n9b after the block)."""
    n, f = labs(d)
    wl = y + .01 * h if wl is None else wl
    hj = jun_h(h, stage)
    xj = x + d * gap * h
    dj = -d
    jn, jf = labs(dj)
    t_ant, t_pun = t_hit - .36, t_hit - .14
    t_in = t_hit + .62
    x_in = x - d * splash_dx * h
    # ---- Ben
    p = guard(d, ease(seg(t, 0, .25)), stage)
    p["blink"] = 0.
    ant = ease(seg(t, t_ant, t_pun)); pun = seg(t, t_pun, t_pun + .07) if punch else 0.
    pun = pun * pun * (3 - 2 * pun)
    if punch:
        p["lean"] = p["lean"] - d * .08 * ant * (1 - pun) + d * .09 * pun
        p["root_y"] = p["root_y"] + .05 * ant
        rear = lerp(mx(d, (-.22, -.50)), mx(d, (gap * .36, -.74)), pun)   # v5: stops well short of Jun's face (on his staff)
        body_reach(p, {n: lerp(mx(d, (-.04, -.54)), rear, max(ant, pun)),
                       f: mx(d, (.06, -.64))})   # v5: guard hand at his own chest (not at Jun's eye; −.16 = ARM_DIR backwards)
    air = ()
    rot = None
    bx, by = x, y
    splash_age = None
    if t >= t_hit:
        fl = _flip(t, t_hit, t_in, x, y, x_in, wl, h, d, apex=apex)
        if t < t_in:
            (bx, by), q, rot = fl
            p = q
            air = ("BEN",)
        else:
            (bx, by), p = _popup(t, t_in, x_in, wl, h, d)
            air = ("BEN",)
            splash_age = t - t_in
    # ---- Jun: lean → crouch (ducks the punch) → staff foot skims to Ben's ankles → rises, back to the lean
    q = _jun_lean_pose(t, dj, "smile" if jun_first == "smile" else "neutral")
    duck = ease(seg(t, t_pun - .12, t_pun + .02)) * (1 - ease(seg(t, t_hit + .3, t_hit + .75)))
    sw = seg(t, t_hit - .09, t_hit)
    sw = sw * sw
    blk = ease(seg(t, t_ant, t_pun)) * (1 - ease(seg(t, t_hit + .3, t_hit + .75)))
    if sw <= 0:                                         # v5: block — staff tilted up toward Ben, between fist and face
        q["staff"] = {"hand": jn, "ang": dj * lerp(0., -.50, blk)}
        q["reach"] = {jn: (dj * lerp(.22, .28, blk), -.42 - .10 * blk)}   # hand forward: staff never crosses his face
    if duck > 0:
        q["root_y"] = .17 * duck
        q["ankles"] = {jn: mx(dj, (-.14, -SOLE)), jf: mx(dj, (.15, -SOLE))}
        q["lean"] = .04 * dj * duck                     # v5: ducks straight down (was .14 toward Ben's hands)
        q["emo"] = "focused"
        foot = (xj + dj * lerp(.10, (gap * h / hj) * 1.02, sw) * hj, y - .03 * hj)
        if sw > 0 or blk <= 0:
            q["reach"] = {jn: (dj * lerp(-.02, .30, sw), -.40 + .16 * duck)}
            q["staff"] = {"hand": jn, "foot": foot} if duck > .35 else {"hand": jn, "ang": dj * .10}
    if t > t_hit + .5:
        q["emo"] = "smile"
    hit_pt = (x + d * .02 * h, y - .05 * h)

    def over(c, rigs):
        if t_hit - .09 < t < t_hit + .06 and duck > .35:
            _streak(c, xj, y - .05 * hj, abs(gap * h) * .9, math.pi / 2 - .5, math.pi / 2 + .5, hj, .35)
        if splash_age is not None or (t_in - .05 < t):
            _splash(c, x_in, wl, h * 1.6, t - t_in, seed=int(x) % 7)
            for j in range(3):
                age = t - t_in - .3 - j * .25
                if 0 < age < 1.2:
                    I.ell(c, x_in, wl + .01 * h, (.08 + .3 * age) * h, (.02 + .07 * age) * h)
                    c.set_source_rgba(1, 1, 1, .6 * (1 - age / 1.2)); c.set_line_width(.006 * h); c.stroke()
    cast = [_jun(xj, y, hj, q), ben(h, bx, by, p, stage, outfit, rot=rot)]
    m = move(cast, over=[over], planted={**(_feet("BEN", x, y, h, p) if t < t_hit else {}), **_feet("JUN", xj, y, hj, q)},
             air=air)
    m["hit_pt"] = hit_pt
    m["water"] = (x_in, wl, t_in)
    return m


# ------------------------------------------------------------------ c03_n9b staff fight on the floating steps
def _jun_swing(t, xj, yj, hj, dj, kind, k):
    """Jun's attack pose at swing progress k (0 = wind-up, 1 = follow-through); kind high | low | thrust | over."""
    n, f = labs(dj)
    q = _jun_base(t, dj)
    q["emo"] = "focused"
    q["ankles"] = {n: mx(dj, (-.13, -SOLE)), f: mx(dj, (.15, -SOLE))}
    if kind == "high":                      # one-hand horizontal swing at Ben's head height
        a = dj * lerp(-.5, 1.62, k)
        q["reach"] = {n: (dj * lerp(.05, .34, k), -.84)}
        q["staff"] = {"hand": n, "ang": a, "grip": .18}
        q["lean"] = dj * lerp(-.06, .12, k); q["root_y"] = .05
    elif kind == "low":                     # crouching sweep at the ankles
        q["root_y"] = .15
        q["lean"] = dj * .14
        q["reach"] = {n: (dj * lerp(-.02, .30, k), -.30)}
        q["staff"] = {"hand": n, "foot": (xj + dj * lerp(-.6, 1.25, k) * hj, yj - .03 * hj)}
    elif kind == "thrust":                  # two-hand straight thrust at the chest
        q["reach"] = {n: (dj * lerp(.10, .42, k), -.58), f: (dj * lerp(-.04, .26, k), -.54)}
        q["staff"] = {"hand": n, "hand2": f, "grip": .45}
        q["lean"] = dj * lerp(-.05, .16, k); q["root_y"] = .06
    else:                                   # overhead two-hand strike (jun_strike geometry)
        hn = lerp((-.16, -.70), (.42, -.66), k); hf = lerp((-.24, -.60), (.28, -.58), k)
        q["reach"] = {n: (dj * hn[0], hn[1]), f: (dj * hf[0], hf[1])}
        q["staff"] = {"hand": n, "hand2": f, "grip": .60}
        q["lean"] = dj * (.10 * k - .04 * (1 - k)); q["root_y"] = .04 * k
    return q


FIGHT_SEQ = ("high", "low", "thrust", "over", "high", "low")


def staff_fight(t, x, y, h, xj, yj, d=1, stage=4, outfit="robe", hit_ts=(.5, 1.1, 1.7, 2.3)):
    """Full-speed exchange: Jun attacks (high swing / low sweep / thrust / overhead) on every hit time, Ben
    dodges each one at the last instant (duck / hop / lean back + slap the staff aside / sidestep), guard in
    between. Ben on (x, y) facing d, Jun on (xj, yj) facing -d (a different floating step)."""
    n, f = labs(d)
    hj = jun_h(h, stage)
    dj = -d
    # which exchange is active
    i = min(range(len(hit_ts)), key=lambda j: abs(t - hit_ts[j]))
    th = hit_ts[i]
    kind = FIGHT_SEQ[i % len(FIGHT_SEQ)]
    k = ease(seg(t, th - .20, th - .02)) if t < th else 1.
    k = k if t < th + .18 else 1 - ease(seg(t, th + .18, th + .30)) * .0 + 0
    sw = seg(t, th - .09, th + .02)                              # the fast part: 3 frames
    kk = .25 * ease(seg(t, th - .30, th - .09)) + .75 * sw * sw * (3 - 2 * sw)
    if t > th + .22:
        kk = 1 - .8 * ease(seg(t, th + .22, th + .42))
    q = _jun_swing(t, xj, yj, hj, dj, kind, kk)
    # Ben's dodge: in from th-.16, held through the follow-through (th+.22), out by th+.40
    p = guard(d, 1., stage)
    dodge = ease(seg(t, th - .16, th - .03)) * (1 - ease(seg(t, th + .24, th + .40)))
    air = ()
    if kind == "high":
        p["root_y"] += .12 * dodge; p["lean"] += d * .40 * dodge
        body_reach(p, {f: mx(d, (.30, -.50)), n: mx(d, (-.02, -.46))})
    elif kind == "low":
        hop = math.sin(math.pi * seg(t, th - .18, th + .18))
        p["root_y"] -= .30 * hop
        p["ankles"] = {lab: (a[0] * (1 - .4 * hop), a[1] - .16 * hop) for lab, a in p["ankles"].items()}
        if hop > .03:
            air = ("BEN",)
    elif kind in ("thrust", "over"):
        p["lean"] -= d * .30 * dodge; p["root_x"] = -d * (.10 if kind == "thrust" else .18) * dodge
        body_reach(p, {f: mx(d, (.30 - .16 * dodge, -.62 + .06 * dodge)), n: mx(d, (-.06, -.52))})
        p["hands"] = {n: "fist", f: "open"}
    p["emo"] = "shock" if dodge > .6 and i < 2 else "focused"
    hit_pt = (lerp(x, xj, .45), lerp(y, yj, .5) - .5 * h)

    def arcs(c, rigs):
        if th - .10 < t < th + .08 and "JUN" in rigs and rigs["JUN"].get("staff"):
            bot, top = rigs["JUN"]["staff"]
            hx, hy = rigs["JUN"]["hands"][labs(dj)[0]]
            tip = top if kind != "low" else bot
            r = math.hypot(tip[0] - hx, tip[1] - hy)
            a1 = math.atan2(tip[1] - hy, tip[0] - hx)
            _streak(c, hx, hy, r, a1 - dj * 1.2, a1, hj, .5)
    cast = [_jun(xj, yj, hj, q), ben(h, x, y, p, stage, outfit)]
    m = move(cast, over=[arcs], planted={**(_feet("BEN", x, y, h, p) if not air else {}), **_feet("JUN", xj, yj, hj, q)},
             air=air)
    m["hit_pt"] = hit_pt
    return m


def staff_block(t, x, y, h, xj, yj, d=1, stage=5, outfit="robe", t_hit=.8):
    """THE block: Jun leaps (anticipation crouch → jump, staff raised up-back) and brings the staff down on Ben's
    head; Ben's lead forearm snaps up above his forehead and STOPS it at t_hit (sparks); Jun hangs a moment, drops
    back to his spot, smiles. Jun's jump is solved so the shaft meets Ben's forearm exactly (dry rig)."""
    n, f = labs(d)
    hj = jun_h(h, stage)
    dj = -d
    jn, jf = labs(dj)
    contact = (x + d * .30 * h, y - .97 * h)

    def jpose(tt):
        q = _jun_base(tt, dj)
        q["ankles"] = {jn: mx(dj, (-.10, -SOLE)), jf: mx(dj, (.12, -SOLE))}
        cr = ease(seg(tt, .05, .30)) * (1 - ease(seg(tt, .30, .40)))          # crouch before the leap
        up = ease(seg(tt, .30, t_hit - .12))
        sw = seg(tt, t_hit - .12, t_hit); sw = sw * sw * (3 - 2 * sw)
        q["root_y"] = .14 * cr
        q["emo"] = "focused"
        q["reach"] = {jn: (dj * lerp(lerp(.20, -.04, up), .34, sw), lerp(lerp(-.60, -1.02, up), -.80, sw))}
        q["staff"] = {"hand": jn, "ang": dj * lerp(lerp(.10, -.55, up), 1.20, sw), "grip": .40 if up > .02 else None}
        if up <= .02:
            q["staff"] = {"hand": jn, "ang": dj * .10}
        if tt > t_hit + .2:
            back = ease(seg(tt, t_hit + .2, t_hit + .7))
            q["reach"] = {jn: (dj * lerp(.34, .20, back), lerp(-.80, -.60, back))}
            q["staff"] = {"hand": jn, "ang": dj * lerp(1.20, .10, back), "grip": lerp(.40, .45, back)}
            if back > .98:
                q["staff"] = {"hand": jn, "ang": dj * .10}
        if tt > t_hit + .45:
            q["emo"] = "smile"
        return q
    # where must Jun be at the hit so that the shaft (80 % of its length) meets the contact point?
    qh = jpose(t_hit)
    rig = dry_rig(_jun(xj, yj, hj, qh), t_hit)
    bot, top = rig["staff"]
    sp = (lerp(bot[0], top[0], .80), lerp(bot[1], top[1], .80))
    xh, yh = xj + contact[0] - sp[0], yj + contact[1] - sp[1]
    # jump path: start → hit position (rising) → hang → land back on the start spot
    q = jpose(t)
    air = ()
    if t < .32:
        jx, jy = xj, yj
    elif t < t_hit:
        k = seg(t, .32, t_hit)
        jx = lerp(xj, xh, ease(k)); jy = lerp(yj, yh, 1 - (1 - k) ** 2)
        air = ("JUN",)
    else:
        k = seg(t, t_hit + .12, t_hit + .55)
        jx = lerp(xh, xj, ease(k)); jy = lerp(yh, yj, k * k)
        if k < 1:
            air = ("JUN",)
            q["ankles"] = {jn: mx(dj, (-.06, -SOLE - .05)), jf: mx(dj, (.10, -SOLE - .08))}
    if air and t < t_hit:
        q["ankles"] = {jn: mx(dj, (-.06, -SOLE - .06)), jf: mx(dj, (.12, -SOLE - .10))}
    je = _jun(jx, jy, hj, q)
    p = guard(d, 1., stage)
    up = ease(seg(t, t_hit - .14, t_hit - .02))
    tgt = (contact[0] - d * .02 * h, contact[1] + .035 * h)
    rest = p["reach"][f]
    p["reach"][f] = lerp(rest, world_reach(x, y, h, tgt), up)
    if t > t_hit + .9:
        dn = ease(seg(t, t_hit + .9, t_hit + 1.3))
        p["reach"][f] = lerp(p["reach"][f], rest, dn)
    p["root_y"] += .05 * math.exp(-((t - t_hit) / .1) ** 2)
    p["emo"] = "focused" if t < t_hit + .5 else "confident"
    p["hands"] = {n: "fist", f: "fist"}

    def sparks(c, rigs):
        contact_ = rigs["BEN"]["hands"][f] if "BEN" in rigs else contact
        contact = (contact_[0], contact_[1] - .03 * h)
        if t_hit - .03 < t < t_hit + .45:
            a = 1 - seg(t, t_hit, t_hit + .45)
            for i in range(12):
                ang = i / 12 * math.tau + .3
                c.new_path(); c.move_to(contact[0] + math.cos(ang) * .03 * h, contact[1] + math.sin(ang) * .03 * h)
                c.line_to(contact[0] + math.cos(ang) * .16 * h, contact[1] + math.sin(ang) * .16 * h)
                c.set_source_rgba(1, .92, .6, a); c.set_line_width(.008 * h); c.stroke()
    cast = [ben(h, x, y, p, stage, outfit), je]
    m = move(cast, over=[sparks], planted={**_feet("BEN", x, y, h, p), **({} if air else _feet("JUN", jx, jy, hj, q))},
             air=air)
    m["hit_pt"] = contact
    return m


# ------------------------------------------------------------------ c03_n8c boulder up the floating steps
def boulder_hop(t, path, h, stage=4, outfit="robe", hop=.55, rest=.25, apex=.30, two=False, wide=1.):
    """Ben holds a boulder over his head (or one in each raised hand: two=True) and hops from step to step:
    path = [(x, y) step tops]; each hop = crouch (anticipation) → launch → land (dust). Returns the move +
    m['lands'] = [(t_land, x, y)]."""
    seg_t = hop + rest
    i = min(int(t / seg_t), len(path) - 2)
    u = t - i * seg_t
    (x0, y0), (x1, y1) = path[i], path[i + 1]
    crouch_t = rest * .6
    if u < crouch_t:                                          # settling / crouch before the hop
        k = 0.; cr = ease(seg(u, 0, crouch_t))
        land = math.exp(-(u / .08) ** 2) if i > 0 else 0.
        cr = max(cr * .6, land)
    else:
        k = seg(u, crouch_t, crouch_t + hop); cr = 0.
    d = 1 if x1 >= x0 else -1
    fx = lerp(x0, x1, k)
    fy = lerp(y0, y1, k) - apex * h * math.sin(math.pi * k)
    inair = 0 < k < 1
    if k >= 1:
        fx, fy = x1, y1
    strain = .5 + .5 * math.sin(t * 9)
    p = {"motion_yaw": 0., "emo": "focused", "root_y": .09 * cr, "hands": {"l": "open", "r": "open"},
         "ankles": {"l": (-.10 * wide, -SOLE - (.07 if inair else 0)), "r": (.10 * wide, -SOLE - (.07 if inair else 0))},
         "elbow": {"l": -1, "r": 1}, "_mq_air": inair}
    if two:
        p["reach"] = {"l": (-.42, -.98 + .09 * cr + .01 * strain), "r": (.42, -.98 + .09 * cr + .01 * strain)}
    else:
        p["reach"] = {"l": (-.22, -1.10 + .09 * cr), "r": (.22, -1.10 + .09 * cr)}
    lands = [((j + 1) * seg_t + 0., path[j + 1][0], path[j + 1][1]) for j in range(len(path) - 1)]
    lands = [((j) * seg_t + crouch_t + hop, path[j + 1][0], path[j + 1][1]) for j in range(len(path) - 1)]
    m = move([ben(h, fx, fy, p, stage, outfit)], planted={} if inair else _feet("BEN", fx, fy, h, p),
             air=("BEN",) if inair else ())
    m["lands"] = lands
    m["d"] = d
    return m


# ------------------------------------------------------------------ c04_n8b the truck
def palm_stop(t, x, y, h, d=1, stage=5, outfit="hoodie", t_hit=1.0):
    """Ben steps into the lane (facing d, toward the truck), drops into a deep front stance and pushes ONE palm
    out (rear fist at the hip); at t_hit the truck's bumper meets the palm; his back foot slides back a little
    on the impact and the asphalt cracks under the front foot."""
    n, f = labs(d)
    st = ease(seg(t, .1, t_hit - .25))
    p = {"motion_yaw": yaw_of(d, .72), "emo": "focused", "lean": d * .10 * st, "root_y": .10 * st,
         "hands": {n: "fist", f: "palm"},
         "ankles": {n: mx(d, (-.06 - .22 * st, -SOLE)), f: mx(d, (.06 + .17 * st, -SOLE))}}
    push = ease(seg(t, t_hit - .25, t_hit - .05))
    slide = .05 * ease(seg(t, t_hit, t_hit + .25))
    p["ankles"][n] = (p["ankles"][n][0] - d * slide, p["ankles"][n][1])
    body_reach(p, {f: lerp(mx(d, (.22, -.56)), mx(d, (.58, -.60)), push), n: mx(d, (-.10, -.40))})
    if t > t_hit + .9:
        p["emo"] = "confident"
    m = move([ben(h, x, y, p, stage, outfit)], planted={"BEN": {f: (x + p["ankles"][f][0] * h, y + p["ankles"][f][1] * h)}})
    # v3 E4: the contact point is the REAL palm of the drawn rig at full extension (was a guess .12 h past the hand,
    # so the truck stopped in the air in front of him)
    if t >= t_hit - .05:
        palm = dry_rig(m["cast"][0], t)["hands"][f]
    else:
        palm = palm_stop(t_hit, x, y, h, d, stage, outfit, t_hit)["hit_pt"]
    m["hit_pt"] = palm
    m["front_foot"] = (x + p["ankles"][f][0] * h, y)
    return m


# ------------------------------------------------------------------ c06_n4b mountain montage
def ice_punch(t, x, y, h, d=1, stage=5, outfit="robe", t_hit=.9):
    """Deep stance in front of the frozen fall, rear fist chambered at the hip (anticipation) → 3-frame straight
    punch → the ice bursts at the knuckles (painter draws the shards) → hold the extended punch, hair flying."""
    n, f = labs(d)
    ch = ease(seg(t, .1, t_hit - .2))
    pu = seg(t, t_hit - .1, t_hit)
    pu = pu * pu * (3 - 2 * pu)
    p = {"motion_yaw": yaw_of(d, .72), "emo": "angry" if t < t_hit + .3 else "focused",
         "lean": d * (.02 - .05 * ch * (1 - pu) + .12 * pu), "root_y": .08 + .04 * ch,
         "hands": {"l": "fist", "r": "fist"},
         "ankles": {n: mx(d, (-.24, -SOLE)), f: mx(d, (.20, -SOLE))}}
    # the LEAD (far) arm punches — a near-arm cross punch reads as crossed arms in 3/4 view
    lead = lerp(lerp(mx(d, (.30, -.58)), mx(d, (.0, -.62)), ch), mx(d, (.64, -.62)), pu)
    body_reach(p, {f: lead, n: mx(d, (-.10, -.40))})
    m = move([ben(h, x, y, p, stage, outfit)], planted=_feet("BEN", x, y, h, p))
    m["hit_pt"] = (x + d * .66 * h, y - .64 * h)
    return m


def storm_fight(t, x, y, h, d=1, stage=5, outfit="robe", hit_ts=(.5, 1.0, 1.6)):
    """Ben fights the blizzard: a palm strike, a rising knee-high kick (shown as a stomp + strike), a double
    palm push — each at a hit time; leaning into the wind between them."""
    n, f = labs(d)
    i = min(range(len(hit_ts)), key=lambda j: abs(t - hit_ts[j]))
    th = hit_ts[i]
    pu = seg(t, th - .1, th); pu = pu * pu * (3 - 2 * pu)
    back = ease(seg(t, th + .2, th + .4))
    k = pu * (1 - back * .6)
    ant = ease(seg(t, th - .35, th - .1)) * (1 - pu)
    p = {"motion_yaw": yaw_of(d, .70), "emo": "angry", "lean": d * (.08 + .10 * k - .05 * ant),
         "root_y": .09 + .03 * ant, "hands": {"l": "fist", "r": "fist"},
         "ankles": {n: mx(d, (-.22, -SOLE)), f: mx(d, (.19, -SOLE))}}
    if i % 3 == 0:                                            # palm strike (lead hand, rear fist at the hip)
        p["hands"][f] = "palm"
        body_reach(p, {f: lerp(mx(d, (.02, -.62)), mx(d, (.62, -.62)), k), n: mx(d, (-.12, -.38))})
    elif i % 3 == 1:                                          # lead uppercut / rising forearm
        body_reach(p, {f: lerp(mx(d, (.18, -.40)), mx(d, (.40, -.86)), k), n: mx(d, (-.06, -.48))})
    else:                                                     # double palm push
        p["hands"] = {"l": "palm", "r": "palm"}
        body_reach(p, {f: lerp(mx(d, (.16, -.52)), mx(d, (.62, -.70)), k),
                       n: lerp(mx(d, (-.06, -.46)), mx(d, (.20, -.50)), k)})
    m = move([ben(h, x, y, p, stage, outfit)], planted=_feet("BEN", x, y, h, p))
    m["hit_pt"] = (x + d * .70 * h, y - .66 * h)
    return m
