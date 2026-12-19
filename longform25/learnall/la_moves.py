"""learnall moves library (part B2, 2026-12-19) — frame-accurate, foot-locked action clips on the la_cast rig.
Contract copied from ninjavalley nv_moves:

    m = MOVE(t, x, y, h, d=1, **kw)     t seconds since the move started (clamped), (x, y) world floor point where the
                                        main actor starts, h = main actor's height in px (la_cast.height(who) * scale),
                                        d = facing (+1 screen right, -1 left)
    m = {cast: [{who, x, y, pose, scale, rot, key}], under: [fn(c)], over: [fn(c, rigs)],
         planted: {key: {lab: (wx, wy)}}, grip: {key: {lab: (wx, wy)}}, air: {key}}
    play(c, m, rigs, t)                 draws it (under → cast → over), fills rigs[key]

Hands that hold / push / play something get a `grip` point (tests check |hand − point| < .05 h); feet that must
not slide get `planted`. Hands drawn ON a prop are redrawn on top of it (on_top) — never the whole arm.
ifnlib labels: "l" = the character's anatomical RIGHT hand (screen-left in front view); facing right the "l"
limbs are the NEAR ones (ifnlib _limb_order).
Moves: piano, swim, pier_rescue, parkour, karate, kick_catch, juggle, cube, drone_land, guitar, bike, catch_person,
hug, phone_film, buzzer + house set walk, run, talk, idle, wave, point, cheer, clap, sit.
"""
import math
from functools import partial, lru_cache
import random

import cairo

import la_cast as CA
import ifnlib as I

SOLE = .0385
ease = I.ease
clamp = I.clamp
HAND_R = .035


# ------------------------------------------------------------------ helpers (nv_moves patterns)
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


def labs(d):
    """(near, far) labels for facing d."""
    return ("l", "r") if d > 0 else ("r", "l")


def mx(d, pt):
    return (pt[0] * d, pt[1])


def yaw_of(d, f=.65):
    return d * math.asin(min(.999, f))


def wr_(x, y, h, pt):
    """world point → floor-relative reach (Hs units)"""
    return ((pt[0] - x) / h, (pt[1] - y) / h)


def place(hip_w, ankles_w, h, ground_y=None):
    """floor point + ankles + root_y from a world hip point and world ankles (nv_moves.place)."""
    fx = hip_w[0]
    fy = ground_y if ground_y is not None else hip_w[1] + .36 * h
    root_y = (hip_w[1] - (fy - .36 * h)) / h
    ank = {k: ((v[0] - fx) / h, (v[1] - fy) / h) for k, v in ankles_w.items()}
    return fx, fy, {"root_y": root_y, "ankles": ank}


def reach_leg(hip, ankle, h, L=.318):
    """clamp an ankle target to the leg length (no stretched legs)"""
    dx, dy = ankle[0] - hip[0], ankle[1] - hip[1]
    d_ = math.hypot(dx, dy)
    if d_ <= L * h:
        return ankle
    return (hip[0] + dx / d_ * L * h, hip[1] + dy / d_ * L * h)


def ch(who, x, y, pose, scale=1., rot=None, key=None, **kw):
    e = dict(who=who, x=x, y=y, pose=pose, scale=scale, rot=rot, key=key or who)
    e.update(kw)
    return e


def sc(who, h_main, main="BEN"):
    """scale of a partner so that the scene keeps true relative heights (main actor drawn at h_main)"""
    return h_main / CA.height(main)


def move(cast, under=(), over=(), planted=None, grip=None, air=()):
    return dict(cast=list(cast), under=list(under), over=list(over), planted=planted or {}, grip=grip or {},
                air=set(air))


def _rot_pt(pt, ang, px, py):
    dx, dy = pt[0] - px, pt[1] - py
    co, si = math.cos(ang), math.sin(ang)
    return px + dx * co - dy * si, py + dx * si + dy * co


def _rig_to_world(rig, ang, px, py):
    R = lambda q: _rot_pt(q, ang, px, py) if q is not None else None
    out = dict(rig)
    hx, hy, r = rig["head"]
    out["head"] = (*R((hx, hy)), r)
    out["hands"] = {k: R(v) for k, v in rig.get("hands", {}).items()}
    out["ankles"] = {k: R(v) for k, v in rig.get("ankles", {}).items()}
    if rig.get("collar"):
        out["collar"] = R(rig["collar"])
    out["arms"] = [(R(a), R(b), R(w), f) for a, b, w, f in rig.get("arms", [])]
    return out


def play(c, m, rigs, t=0.):
    for fn in m["under"]:
        fn(c)
    for e in m["cast"]:
        p = dict(e["pose"])
        if e["key"] in m["air"]:
            p["_mq_air"] = True
        kw = {k: e[k] for k in ("view", "ch") if k in e}
        if e.get("rot"):
            p["no_shadow"] = True
            ang, px, py = e["rot"]
            c.save(); c.translate(px, py); c.rotate(ang); c.translate(-px, -py)
            rig = CA.draw(c, e["who"], e["x"], e["y"], p, t, e["scale"], **kw)
            c.restore()
            rig = _rig_to_world(rig, ang, px, py)
        else:
            rig = CA.draw(c, e["who"], e["x"], e["y"], p, t, e["scale"], **kw)
        rigs[e["key"]] = rig
    for fn in m["over"]:
        fn(c, rigs)
    return rigs


def on_top(c, rigs, key, labels, who=None):
    """redraw only the mittens of `labels` on top of a prop (contact stays visible, arms keep their order)"""
    rig = rigs[key]
    col = (CA.CAST.get(who or key) or CA.extra(0)).head
    for lab in labels:
        hp = rig["hands"].get(lab)
        if hp is not None:
            I.glossy_ball(c, hp[0], hp[1], HAND_R * rig["h"], col, rim=False)


def tline(c, pts, col, w, a=1.):
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.set_source_rgba(*col[:3], a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()


def _mq_seat(c, x0, x1, top):
    import sys
    MQ = sys.modules.get("motionqa")
    if MQ is not None and hasattr(MQ, "seat"):
        MQ.seat(c, min(x0, x1), max(x0, x1), top)


def seated(d):
    """ifnlib sit_down(1) mirrored for facing d (profile)."""
    p = I.sit_down(1.)
    if d < 0:
        al, ar = p["ankles"]["l"], p["ankles"]["r"]
        p.update(motion_yaw=-p["motion_yaw"], root_x=-p["root_x"], lean=-p["lean"],
                 ankles={"l": (-ar[0], ar[1]), "r": (-al[0], al[1])})
    p.pop("la", None); p.pop("ra", None)
    return p


def seat_hip(x, y, h, d):
    """world hip point of seated(d) drawn at floor point (x, y)"""
    return (x - d * .133 * h, y - (I.SEAT_HEIGHT + .034) * h)


# ------------------------------------------------------------------ props
def bench(c, x0, x1, y, h):
    top = y - I.SEAT_HEIGHT * h
    a, b = min(x0, x1), max(x0, x1)
    for lx in (a + .03 * h, b - .05 * h):
        I.rrect(c, lx, top, .022 * h, y - top, .004 * h); I.fill_line(c, I.C("2a1c16"), .003 * h, I.C("120a08"))
    I.rrect(c, a, top - .012 * h, b - a, .05 * h, .008 * h); I.fill_line(c, I.C("3b2820"), .003 * h, I.C("140c08"))
    _mq_seat(c, a, b, top)


def piano_prop(c, xk, y, h, d, kind="upright", page=True):
    """xk = front edge of the keyboard (toward the player), d = the player's facing. Keys top at y − .44 h."""
    ky = y - .44 * h
    dk = .11 * h
    wood, dark_ = (I.C("1c1a20"), I.C("08080b")) if kind == "grand" else (I.C("6b4630"), I.C("2e1c12"))
    if kind == "grand":                                        # long curved case going away, lid propped open
        bx0, bx1 = xk + d * dk * .8, xk + d * 1.05 * h
        top = ky - .05 * h
        c.new_path(); c.move_to(bx0, top); c.line_to(bx1 - d * .12 * h, top)
        c.curve_to(bx1, top, bx1, top + .13 * h, bx1 - d * .10 * h, top + .13 * h); c.line_to(bx0, top + .13 * h)
        c.close_path(); I.fill_line(c, wood, .004 * h, dark_)
        tline(c, [(bx0, top + .02 * h), (bx1 - d * .1 * h, top + .02 * h)], I.C("4a4652"), .004 * h, .8)
        c.new_path(); c.move_to(bx0 + d * .10 * h, top); c.line_to(bx1 - d * .05 * h, top - .42 * h)
        c.line_to(bx1 - d * .02 * h, top - .40 * h); c.line_to(bx0 + d * .16 * h, top); c.close_path()
        I.fill_line(c, wood, .004 * h, dark_)                 # lid
        tline(c, [(bx0 + d * .55 * h, top), (bx0 + d * .62 * h, top - .25 * h)], I.C("2a2830"), .006 * h)   # prop stick
        for lx in (bx0 + d * .06 * h, bx1 - d * .22 * h):     # legs
            I.rrect(c, lx - .02 * h, top + .12 * h, .04 * h, y - top - .12 * h, .01 * h); I.fill_line(c, wood, .004 * h, dark_)
            I.ell(c, lx, y - .005 * h, .03 * h, .012 * h); c.set_source_rgb(*I.C("c9a64a")); c.fill()
        stand_x, stand_y = bx0 + d * .03 * h, top
    else:                                                       # upright, seen from its side
        bx0, bx1 = xk + d * dk * .75, xk + d * .40 * h
        a, b = min(bx0, bx1), max(bx0, bx1)
        I.rrect(c, a, y - 1.0 * h, b - a, 1.0 * h, .015 * h); I.fill_line(c, wood, .004 * h, dark_)
        I.rrect(c, a + .02 * h, y - .95 * h, b - a - .04 * h, .35 * h, .01 * h); c.set_source_rgba(*I.mix(wood, (1, 1, 1), .12), .7); c.fill()
        I.rrect(c, a - .01 * h, y - 1.02 * h, b - a + .02 * h, .04 * h, .01 * h); I.fill_line(c, I.dark(wood, .1), .004 * h, dark_)
        stand_x, stand_y = bx0, ky - .10 * h
        I.rrect(c, min(xk, bx0) + (0 if d > 0 else 0), y - .06 * h, abs(bx0 - xk), .06 * h, .005 * h)   # toe block
        I.fill_line(c, wood, .004 * h, dark_)
    # keybed (cheated perspective: key tops seen slightly from above)
    x0, x1 = min(xk, xk + d * dk), max(xk, xk + d * dk)
    I.rrect(c, x0 - .005 * h, ky, x1 - x0 + .01 * h, .07 * h, .006 * h); I.fill_line(c, wood, .004 * h, dark_)
    c.new_path(); c.move_to(xk, ky); c.line_to(xk + d * dk, ky - .018 * h); c.line_to(xk + d * dk, ky - .002 * h)
    c.line_to(xk, ky + .014 * h); c.close_path(); I.fill_line(c, I.C("fbfaf6"), .002 * h, I.C("8a8680"))
    for i in range(1, 6):
        u = i / 6
        tline(c, [(xk + d * dk * u, ky - .018 * h * u), (xk + d * dk * u, ky - .002 * h - .016 * h * u + .012 * h)],
              I.C("1a1a1e"), .007 * h)
    if page:                                                    # Dad's handwritten page on the stand
        px = stand_x + d * .01 * h
        c.save(); c.translate(px, stand_y); c.rotate(-d * .22)
        I.rrect(c, -.006 * h, -.20 * h, .012 * h, .20 * h, .002 * h); c.set_source_rgb(*I.C("f6f1e4")); c.fill()
        c.restore()
    return ky


def water(c, yw, t, x0=-3000, x1=6000, a=.62):
    """translucent river over everything below the water line + surface band + moving glints"""
    g = cairo.LinearGradient(0, yw, 0, yw + 700)
    g.add_color_stop_rgba(0, .22, .52, .62, a); g.add_color_stop_rgba(1, .10, .30, .42, min(1, a + .25))
    c.rectangle(x0, yw, x1 - x0, 3000); c.set_source(g); c.fill()
    tline(c, [(x0, yw), (x1, yw)], (.85, .96, 1.), 5, .8)
    for i in range(-30, 70):
        gx = i * 90 + (t * 40 + i * 37) % 90
        tline(c, [(gx, yw + 10 + (i % 3) * 14), (gx + 28, yw + 10 + (i % 3) * 14)], (1, 1, 1), 3, .35)


def splash(c, x, y, h, age, seed=0, n=7):
    if not 0 <= age <= .6:
        return
    rnd = random.Random(seed)
    for i in range(n):
        a = math.pi * (1.1 + .8 * rnd.random())
        r = (.03 + .09 * age) * h * (0.7 + .6 * rnd.random())
        px, py = x + math.cos(a) * r, y + math.sin(a) * r * 1.4 + .2 * h * age * age
        I.ell(c, px, py, .010 * h * (1 - age), .014 * h * (1 - age)); c.set_source_rgba(.92, .98, 1., .9 * (1 - age)); c.fill()


# ================================================================== MOVES
DUR = dict(piano=2.4, piano_wrong=2.6, swim=2.0, pier_rescue=3.0, parkour=2.4, karate=2.4, kick_catch=2.4,
           juggle=2.6, juggle7=2.6, cube=2.4, cube_behind=2.6, drone_land=2.6, guitar=2.4, bike=2.4, bike_help=2.6,
           catch_person=2.6, hug=2.2, phone_film=2.2, buzzer=2.0, walk=2.0, run=1.6, talk=2.0, idle=2.0, wave=2.0,
           point=1.6, cheer=2.0, clap=2.0, sit=2.0)


# ---- piano ------------------------------------------------------------------------------------------------------
def piano(t, x, y, h, d=1, who="BEN", wrong=False, blind=0., kind="upright", page=True):
    """Seated at the piano (profile), both hands ON the keys. Perfect: quick alternating finger hops, small sway,
    'focused'; blind=1 → blindfold. wrong=True: slow plonks, one slam with a flinch, Mrs. Kim-worthy wince."""
    n, f = labs(d)
    p = seated(d)
    hip = seat_hip(x, y, h, d)
    xk = x + d * .075 * h                                      # keyboard front edge
    ky = y - .44 * h
    p.update(emo="focused" if not wrong else "neutral", blindfold=blind, look=(d * .6, .5))
    hands = {}
    if not wrong:
        sway = .012 * math.sin(t * 2.4)
        p["lean"] = p["lean"] + d * (.04 + sway)
        for lab, ph, dx in ((n, 0., .035), (f, math.pi, .055)):
            hop = max(0., math.sin(t * 15 + ph)) * .022
            hands[lab] = (xk + d * (dx + .012 * math.sin(t * 3.1 + ph)) * h, ky - (.026 + hop) * h)
    else:
        slam = seg(t, 1.30, 1.42) - seg(t, 1.42, 1.9)
        flinch = ease(seg(t, 1.42, 1.6)) - ease(seg(t, 1.9, 2.4))
        for lab, ph, dx in ((n, 0., .035), (f, 1.7, .06)):
            plonk = max(0., math.sin(t * 4.5 + ph)) ** 2 * .05
            lift = .10 * seg(t, 1.0, 1.30) * (1 - seg(t, 1.30, 1.42))
            hands[lab] = (xk + d * dx * h, ky - (.026 + plonk * (1 - slam) + lift - flinch * .03) * h)
        p["lean"] = p["lean"] - d * .07 * flinch
        p["emo"] = "shock" if flinch > .3 else ("sad" if t > 2.0 else "neutral")
        p["mouth"] = .5 * flinch
    p["reach"] = {lab: wr_(x, y, h, q) for lab, q in hands.items()}
    grip = {"BEN" if who == "BEN" else who: {lab: q for lab, q in hands.items()}}
    under = [lambda c: piano_prop(c, xk, y, h, d, kind, page), lambda c: bench(c, hip[0] - d * .14 * h, hip[0] + d * .12 * h, y, h)]

    def over(c, rigs):
        if wrong and 1.40 < t < 1.75:                          # clunk mark
            k = seg(t, 1.40, 1.75)
            for i in range(3):
                a = -math.pi / 2 + (i - 1) * .6
                r0, r1 = .05 * h + .05 * h * k, .09 * h + .05 * h * k
                tline(c, [(xk + d * .05 * h + math.cos(a) * r0, ky + math.sin(a) * r0),
                          (xk + d * .05 * h + math.cos(a) * r1, ky + math.sin(a) * r1)], (.2, .2, .25), .008 * h, 1 - k)
        on_top(c, rigs, who, (n, f), who)
    planted = {who: {lab: (x + a[0] * h, y + a[1] * h) for lab, a in p["ankles"].items()}}
    return move([ch(who, x, y, p, h / CA.height(who))], under, [over], planted, grip)




def piano_wrong(t, x, y, h, d=1, **kw):
    return piano(t, x, y, h, d, wrong=True, **kw)


# ---- swim / rescue ------------------------------------------------------------------------------------------------
def swim(t,x,y,h,d=1,who="BEN",speed=.9):
    """Surface crawl. The waterline crosses the shoulders, with hips and feet below."""
    bx = x+d*speed*h*t
    depth = .119+.012*math.sin(9*t)
    angle = 1.26
    p = dict(motion_yaw=d*1.13,face_yaw=d*.68,lean=d*angle,face_roll=-d*angle,
             head_x=-d*.081,no_shadow=True,emo="focused",ankles={},reach={})
    for lab,s in zip(labs(d),(-1,1)):
        beat = s*math.sin(15*t)
        p["ankles"][lab] = mx(d,(-.284+.031*beat**2,-.35+.115*beat))
        u = (t*1.13+(.5 if s>0 else 0))%1
        p["reach"][lab] = mx(d,kf(u,[(0,(.61,-.404)),(.17,(.50,-.217)),
            (.43,(.292,-.192)),(.58,(.304,-.274)),(.71,(.344,-.334)),
            (.89,(.427,-.358)),(1,(.61,-.404))]))
    def surf(c,rigs):
        water(c,y,t,a=.46)
        for i,lab in enumerate(labs(d)):
            u = (t*1.13+.5*i)%1
            splash(c,rigs[who]["hands"][lab][0],y,h,u/1.13,seed=i,n=5)
        splash(c,bx-d*.26*h,y,h,t%.22,seed=3,n=4)
    return move([ch(who,bx,y+(.36+depth)*h,p,h/CA.height(who))],over=[surf],air=(who,))


def pier_rescue(t, x, y, h, d=1):
    """Ben in the river (chest-deep, treading water) lifts the girl in the yellow raincoat up to the pier; her mom,
    kneeling on the deck, takes her hands; the girl stands on the deck, Mom hugs her. y = water line; the pier deck
    (top at y − .10 h) starts at x + d·.30 h and goes toward d."""
    n, f = labs(d)
    gk = CA.height("GIRL") / CA.height("BEN"); hg = h * gk
    mk = CA.height("GIRL_MOM") / CA.height("BEN"); hm = h * mk
    deck = y - .10 * h
    xp = x + d * .30 * h
    rise = ease(seg(t, .6, 1.4)) - ease(seg(t, 1.9, 2.5)) * .6
    bfloor = y + .56 * h - .14 * h * rise                     # Ben kicks up while lifting
    bob = .01 * h * math.sin(t * 3)
    # girl: held in front of his chest → up onto the deck
    lift = ease(seg(t, .5, 1.6))
    g0 = (x + d * .17 * h, y + .20 * h)                         # her floor point while held (water at her chest)
    g1 = (xp + d * .10 * h, deck)
    gx = lerp(g0[0], g1[0], lift)
    gy = lerp(g0[1], g1[1], ease(seg(t, .5, 1.45))) if t < 1.6 else deck
    on_deck = t >= 1.6
    gp = {"motion_yaw": d * .5, "emo": "cry" if t < 1.2 else ("shock" if t < 1.8 else "laughcry")}
    mpos = (xp + d * .62 * h, deck)
    meet = (gx + d * .14 * hg, gy - .80 * hg)
    mreach_k = ease(seg(t, .9, 1.3))
    if not on_deck:
        gp["reach"] = {"l": wr_(gx, gy, hg, lerp((gx + d * .05 * hg, gy - .95 * hg), meet, mreach_k)),
                       "r": wr_(gx, gy, hg, lerp((gx + d * .10 * hg, gy - .98 * hg), (meet[0], meet[1] + .03 * hg), mreach_k))}
        gp["ankles"] = {"l": (-.04, -SOLE + .02), "r": (.05, -SOLE + .03)}
    else:
        gp["reach"] = {"l": wr_(gx, gy, hg, (gx + d * .14 * hg, gy - .60 * hg)), "r": wr_(gx, gy, hg, (gx + d * .18 * hg, gy - .62 * hg))}
    # Ben: hands at her waist until she stands on the deck, then on the pier edge
    waist = (gx, gy - .40 * hg)
    bp = {"motion_yaw": yaw_of(d, .6), "emo": "focused" if t < 1.6 else "smile", "look": (d * .5, -.6), "root_y": 0.}
    if not on_deck:
        hands = {n: (waist[0] - d * .07 * hg, waist[1]), f: (waist[0] + d * .07 * hg, waist[1] + .02 * hg)}
    else:
        k = ease(seg(t, 1.6, 2.0))
        hands = {n: lerp((waist[0] - d * .07 * hg, waist[1]), (xp - d * .02 * h, deck + .01 * h), k),
                 f: lerp((waist[0] + d * .07 * hg, waist[1]), (xp + d * .02 * h, deck + .005 * h), k)}
    bp["reach"] = {lab: wr_(x, bfloor + bob, h, q) for lab, q in hands.items()}
    # Mom kneeling on the deck, facing -d, hands to the meeting point → onto the girl's shoulders
    mp = {"motion_yaw": -d * .6, "emo": "cry" if t < 1.6 else "laughcry", "root_y": .17, "lean": -d * .08,
          "ankles": {"l": (d * .17, -.02), "r": (d * .12, -.02)}, "look": (-d * .6, .4)}
    if t < .9:
        mh = {"l": (mpos[0] - d * .20 * hm, deck - .25 * hm), "r": (mpos[0] - d * .24 * hm, deck - .28 * hm)}
    elif not on_deck:
        mh = {"l": meet, "r": (meet[0], meet[1] + .03 * hg)}
    else:
        sh_ = (gx, gy - .66 * hg)
        mh = {"l": (sh_[0] + d * .05 * hg, sh_[1]), "r": (sh_[0] + d * .10 * hg, sh_[1] + .02 * hg)}
    mp["reach"] = {lab: wr_(mpos[0], mpos[1], hm, q) for lab, q in mh.items()}
    grip = {"BEN": hands} if t < 1.6 else {}
    if .95 < t < 1.6:
        grip["GIRL_MOM"] = mh
    cast = [ch("GIRL_MOM", mpos[0], mpos[1], mp, h / CA.height("BEN")),
            ch("BEN", x, bfloor + bob, bp, h / CA.height("BEN")),
            ch("GIRL", gx, gy, gp, hg / CA.height("GIRL"))]
    if on_deck:                                                  # she stands on the deck in front of Ben
        cast = [cast[0], cast[2], cast[1]]

    def deck_under(c):
        a, b = sorted((xp, xp + d * 3 * h))
        I.rrect(c, a, deck, b - a, .06 * h, .005 * h); I.fill_line(c, I.C("9a7a56"), .004 * h, I.C("4a3622"))
        for i in range(12):
            lx = xp + d * i * .25 * h
            tline(c, [(lx, deck + .004 * h), (lx, deck + .055 * h)], I.C("5a4430"), .004 * h)
        for i in range(4):
            px = xp + d * (.06 + i * .8) * h
            I.rrect(c, px - .03 * h, deck + .06 * h, .06 * h, .8 * h, .01 * h); I.fill_line(c, I.C("6b5038"), .004 * h, I.C("33241a"))

    def over(c, rigs):
        water(c, y, t)
        splash(c, x + d * .1 * h, y, h, t - .0, seed=3, n=9)
        rigB = rigs["BEN"]
        if not on_deck:
            on_top(c, rigs, "BEN", (n, f))
        else:
            for lab in (n, f):
                hp = rigB["hands"][lab]
                if hp[1] < y:
                    I.glossy_ball(c, hp[0], hp[1], HAND_R * h, CA.CAST["BEN"].head, rim=False)
    planted = {"GIRL_MOM": {lab: (mpos[0] + a[0] * hm, mpos[1] + a[1] * hm) for lab, a in mp["ankles"].items()}}
    return move(cast, [deck_under], [over], planted, grip, air=("BEN",) + (() if on_deck else ("GIRL",)))


# ---- parkour ------------------------------------------------------------------------------------------------------
def parkour(t, x, y, h, d=1, run_t=.8, top=1.30):
    """Run, two steps UP the shed wall, hands grab the roof edge, pull up and land in a crouch on the roof next to
    the cat. Wall face at x + run distance + .30 h; roof at y − top·h."""
    n, f = labs(d)
    g = lambda tt: I.run(tt, 1.1, facing=d)
    xr = lambda tt: x + h * (g(tt)["travel"] - g(0)["travel"])
    xw = xr(run_t) + d * .30 * h
    ytop = y - top * h
    cat_x = xw + d * .70 * h
    if t < run_t:
        p = dict(g(t)); p["emo"] = "focused"
        return move([ch("BEN", xr(t), y, p)], [lambda c: shed(c, xw, y, ytop, h, d)],
                    [lambda c, r: cat(c, cat_x, ytop, h, d, t)])
    # keyed world hip path (x, y) and ankles
    hip_keys = [(run_t, (xr(run_t), y - .40 * h)), (run_t + .18, (xw - d * .24 * h, y - .62 * h)),
                (run_t + .36, (xw - d * .22 * h, y - .95 * h)), (run_t + .55, (xw - d * .20 * h, ytop + .42 * h)),
                (run_t + .95, (xw + d * .02 * h, ytop - .16 * h)), (run_t + 1.25, (xw + d * .30 * h, ytop - .25 * h)),
                (2.4, (xw + d * .30 * h, ytop - .25 * h))]
    hip = kf(t, hip_keys)
    s1 = (xw - d * .045 * h, y - .30 * h); s2 = (xw - d * .045 * h, y - .66 * h)
    land = (xw + d * .26 * h, ytop - SOLE * h); land2 = (xw + d * .40 * h, ytop - SOLE * h)
    u = t - run_t
    if u < .25:
        an = lerp((xr(run_t) - d * .1 * h, y - SOLE * h), s1, ease(seg(u, 0, .12)))
        af = lerp((xr(run_t) + d * .05 * h, y - SOLE * h - .05 * h), s2, ease(seg(u, .08, .25)))
    elif u < .95:
        an = lerp(s1, (xw - d * .045 * h, ytop + .30 * h), ease(seg(u, .4, .9)))
        af = lerp(s2, (xw + d * .10 * h, ytop - SOLE * h), ease(seg(u, .6, .95)))
    else:
        an = lerp((xw - d * .045 * h, ytop + .30 * h), land, ease(seg(u, .95, 1.25)))
        af = lerp((xw + d * .10 * h, ytop - SOLE * h), land2, ease(seg(u, .95, 1.25)))
    an, af = reach_leg(hip, an, h), reach_leg(hip, af, h)
    grounded = u > 1.25
    fx, fy, base = place(hip, {n: an, f: af}, h, ground_y=ytop if grounded else None)
    p = {"motion_yaw": yaw_of(d, .9), "emo": "focused" if u < 1.2 else "confident", "lean": d * (.18 if u < .95 else .25),
         "look": (d * .7, -.4 if u < .6 else .3)}
    p.update(base)
    edge = (xw + d * .01 * h, ytop - .02 * h)
    grip_on = .30 < u < 1.05
    if u < .30:
        k = ease(seg(u, .1, .30))
        hands = {n: lerp((hip[0] - d * .05 * h, hip[1] - .10 * h), edge, k),
                 f: lerp((hip[0] + d * .10 * h, hip[1] - .20 * h), (edge[0] + d * .05 * h, edge[1]), k)}
    elif u < 1.05:
        hands = {n: edge, f: (edge[0] + d * .05 * h, edge[1])}
    else:                                                       # crouch: hands rest on the knees
        k = ease(seg(u, 1.05, 1.3))
        hands = {n: lerp(edge, (hip[0] + d * .16 * h, hip[1] + .04 * h), k),
                 f: lerp((edge[0] + d * .05 * h, edge[1]), (hip[0] + d * .20 * h, hip[1] + .02 * h), k)}
    p["reach"] = {lab: wr_(fx, fy, h, q) for lab, q in hands.items()}
    grip = {"BEN": hands} if grip_on else {}
    planted = {"BEN": {n: s1}} if .12 < u < .30 else ({"BEN": {n: land, f: land2}} if u > 1.27 else {})
    return move([ch("BEN", fx, fy, p)], [lambda c: shed(c, xw, y, ytop, h, d)],
                [lambda c, r: cat(c, cat_x, ytop, h, d, t)], planted, grip, air=() if grounded else ("BEN",))


def shed(c, xw, y, ytop, h, d):
    a, b = sorted((xw, xw + d * 1.4 * h))
    I.rrect(c, a, ytop, b - a, y - ytop, .004 * h); I.fill_line(c, I.C("b85c3c"), .004 * h, I.C("5a2a1a"))
    for i in range(1, 9):
        lx = a + (b - a) * i / 9
        tline(c, [(lx, ytop + .02 * h), (lx, y)], I.C("8e4128"), .004 * h, .6)
    c.new_path(); c.move_to(a - .04 * h, ytop); c.line_to(b + .04 * h, ytop); c.line_to(b + .02 * h, ytop - .035 * h)
    c.line_to(a - .02 * h, ytop - .035 * h); c.close_path(); I.fill_line(c, I.C("5d5a62"), .004 * h, I.C("2a282e"))
    _mq_seat(c, a, b, ytop)


def cat(c, x, y, h, d, t):
    """small grey cat sitting on the roof, facing the hero (-d), tail swish, stares"""
    s = .16 * h; fd = -d
    c.save(); c.translate(x, y)
    I.ell(c, 0, -s * .38, s * .36, s * .40); I.fill_line(c, I.C("6f6a72"), .004 * h, I.C("2a272c"))
    I.ell(c, fd * s * .12, -s * .88, s * .26, s * .23); I.fill_line(c, I.C("6f6a72"), .004 * h, I.C("2a272c"))
    for sd in (-1, 1):
        ex = fd * s * .12 + sd * s * .14
        c.new_path(); c.move_to(ex - s * .07, -s * 1.0); c.line_to(ex, -s * 1.18); c.line_to(ex + s * .07, -s * 1.0)
        c.close_path(); I.fill_line(c, I.C("6f6a72"), .003 * h, I.C("2a272c"))
        I.ell(c, fd * s * .16 + sd * s * .09, -s * .90, s * .05, s * .06); c.set_source_rgb(*I.C("f2e46a")); c.fill()
        I.ell(c, fd * s * .17 + sd * s * .09, -s * .90, s * .015, s * .05); c.set_source_rgb(0, 0, 0); c.fill()
    sw = math.sin(t * 3) * .3
    c.new_path(); c.move_to(-fd * s * .3, -s * .1)
    c.curve_to(-fd * s * .7, -s * .1, -fd * s * (.7 + sw * .3), -s * .6, -fd * s * (.5 + sw * .4), -s * .8)
    c.set_source_rgb(*I.C("2a272c")); c.set_line_width(.022 * h); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve()
    c.set_source_rgb(*I.C("6f6a72")); c.set_line_width(.016 * h); c.stroke()
    c.restore()


# ---- karate --------------------------------------------------------------------------------------------------------
def guard(d=1, k=1.):
    """fighting stance: fists below the chin and outside the face circle, knees bent (nv_moves.guard)."""
    n, f = labs(d)
    p = {"motion_yaw": yaw_of(d, .70), "emo": "focused", "lean": .05 * d * k, "root_y": .06 * k,
         "ankles": {n: mx(d, (-.18 * k - .03 * (1 - k), -SOLE)), f: mx(d, (.19 * k + .03 * (1 - k), -SOLE))}}
    p["reach"] = {f: mx(d, lerp((.20, -.36), (.30, -.58), k)), n: mx(d, lerp((-.10, -.36), (.04, -.52), k))}
    return p


def karate(t, x, y, h, d=1, who="BEN"):
    """guard → high block (lead forearm above the forehead) → front kick with the rear leg → back to guard."""
    n, f = labs(d)
    p = guard(d, ease(seg(t, 0, .35)))
    blk = ease(seg(t, .45, .65)) - ease(seg(t, .95, 1.15))
    p["reach"][f] = lerp(p["reach"][f], mx(d, (.16, -1.07)), blk)
    p["emo"] = "focused" if blk < .5 else "angry"
    kick = ease(seg(t, 1.25, 1.45)) - ease(seg(t, 1.65, 1.95))
    chamber = math.sin(math.pi * seg(t, 1.2, 1.5)) * (1 - seg(t, 1.45, 1.5))
    rest_n = p["ankles"][n]
    ext = mx(d, (.30, -.44))
    cham = mx(d, (.10, -.24))
    an = lerp(lerp(rest_n, cham, chamber), ext, kick)
    hipy = -.36 + p["root_y"]
    an = reach_leg((0, hipy), an, 1.)
    p["ankles"][n] = an
    p["lean"] = p["lean"] - d * .14 * kick
    p["mouth"] = .5 * max(blk, kick)
    planted = {who: {f: (x + p["ankles"][f][0] * h, y + p["ankles"][f][1] * h)}} if t > .36 else {}
    if kick == 0 and chamber == 0 and t > .36:
        planted[who][n] = (x + rest_n[0] * h, y + rest_n[1] * h)
    return move([ch(who, x, y, p, h / CA.height(who))], planted=planted)


def kick_catch(t, x, y, h, d=1):
    """Kyle (facing −d) swings a front kick; Ben's open lead hand CATCHES his shin at full extension and holds it;
    Kyle hops on one leg, Ben lets go, Kyle stumbles back."""
    n, f = labs(d)
    kn, kf_ = labs(-d)
    kk = CA.height("KYLE") / CA.height("BEN"); hk = h * kk
    xk = x + d * .56 * h
    kick = ease(seg(t, .30, .55))
    chamber = math.sin(math.pi * seg(t, .15, .45)) * (1 - kick)
    release = ease(seg(t, 1.8, 2.0))
    kp = {"motion_yaw": yaw_of(-d, .7), "emo": "angry" if t < .6 else "shock", "lean": d * .10 * kick,
          "ankles": {kn: mx(-d, (-.06, -SOLE)), kf_: mx(-d, (.06, -SOLE))}}
    ext = mx(-d, (.30, -.43))
    held = lerp(ext, mx(-d, (.05, -SOLE - .05)), release)
    kp["ankles"][kn] = reach_leg((0, -.36), lerp(lerp(kp["ankles"][kn], mx(-d, (.10, -.22)), chamber), held, kick), 1.)
    hop = abs(math.sin(math.pi * 3.2 * max(0, t - .7))) * .035 * (1 - release) if t > .7 else 0.
    kp["root_y"] = -hop
    kp["ankles"][kf_] = (kp["ankles"][kf_][0], kp["ankles"][kf_][1] - hop)
    kp["reach"] = {kf_: mx(-d, (-.16, -.70 - hop)), kn: mx(-d, (.22, -.76 + .03 * math.sin(t * 9)))} if t > .45 else {kf_: mx(-d, (-.12, -.50)), kn: mx(-d, (.16, -.56))}
    kp["mouth"] = .6 if t > .6 else .2
    shin = (xk + kp["ankles"][kn][0] * hk + d * .035 * hk, y + kp["ankles"][kn][1] * hk - .01 * hk)
    bp = guard(d, 1.)
    catch = ease(seg(t, .42, .58)) * (1 - release)
    bp["reach"][f] = lerp(bp["reach"][f], wr_(x, y, h, (shin[0], shin[1] - .035 * h)), catch)
    bp["emo"] = "focused" if t < 1.0 else "confident"
    grip = {"BEN": {f: (shin[0], shin[1] - .035 * h)}} if .6 < t < 1.75 else {}
    planted = {"BEN": {lab: (x + a[0] * h, y + a[1] * h) for lab, a in bp["ankles"].items()}}
    return move([ch("KYLE", xk, y, kp, hk / CA.height("KYLE")), ch("BEN", x, y, bp)],
                over=[lambda c, r: on_top(c, r, "BEN", (f,)) if catch > .5 else None], planted=planted, grip=grip,
                air=("KYLE",) if hop > .004 else ())


# ---- juggling / cube / drone ----------------------------------------------------------------------------------------
BALLS = ["e8463c", "f5c518", "8a4fd0", "ff8a2a", "e85aa0", "f2f2f2", "3cc0e0"]


def juggle(t, x, y, h, d=1, nballs=3, who="BEN"):
    """Cascade with n (odd) balls. Ball i is thrown at beats i, i+n, …; flight n−1 beats, one beat in the hand.
    Hands scoop from the catch point (outside) to the throw point (inside). Balls in a hand sit ON the mitten."""
    dt = .24 if nballs <= 3 else .16
    apex = .16 if nballs <= 3 else .52
    p = {"motion_yaw": d * .33, "emo": "focused" if nballs > 3 else "smile", "look": (0., -.8 if nballs > 3 else -.5)}
    hy = -.50
    catch = {0: (-.20, hy), 1: (.20, hy)}                      # hand index 0 = screen-left ("l"), 1 = "r"
    throw = {0: (-.07, hy + .02), 1: (.07, hy + .02)}
    lab = {0: "l", 1: "r"}

    def hand_at(H, tt):
        b = tt / dt
        # hand H catches at beats of parity 1-H, throws at parity H
        k = math.floor(b)
        u = b - k
        if k % 2 == 1 - H:                                    # catch → throw (scoop down then in)
            a, bpt = catch[H], throw[H]
            return (lerp(a[0], bpt[0], u), lerp(a[1], bpt[1], u) + .05 * math.sin(math.pi * u))
        a, bpt = throw[H], catch[H]                           # empty: back out, a little higher
        return (lerp(a[0], bpt[0], u), lerp(a[1], bpt[1], u) - .03 * math.sin(math.pi * u))

    hands = {lab[H]: hand_at(H, t + 10 * dt) for H in (0, 1)}
    p["reach"] = {k: v for k, v in hands.items()}
    hw = {k: (x + v[0] * h, y + v[1] * h) for k, v in hands.items()}

    def balls(c, rigs):
        tt = t + 10 * dt
        b = tt / dt
        held = set()
        for i in range(nballs):
            # most recent throw beat of ball i
            k = math.floor((b - i) / nballs) * nballs + i
            u = (b - k)
            H = k % 2
            if u < nballs - 1:                                # in flight from hand H to hand 1-H
                s = u / (nballs - 1)
                a = throw[H]; e = catch[1 - H]
                bx = lerp(a[0], e[0], s); by = lerp(a[1], e[1], s) - 4 * apex * s * (1 - s)
                pos = (x + bx * h, y + by * h - HAND_R * h)
            else:                                             # in the catching hand
                hp = rigs[who]["hands"][lab[1 - H]]
                pos = (hp[0], hp[1] - HAND_R * h * 1.05); held.add(lab[1 - H])
            r = .028 * h
            I.ell(c, *pos, r, r); I.fill_line(c, I.C(BALLS[i % len(BALLS)]), .003 * h, I.dark(I.C(BALLS[i % len(BALLS)]), .45))
            I.ell(c, pos[0] - r * .35, pos[1] - r * .35, r * .3, r * .22); c.set_source_rgba(1, 1, 1, .7); c.fill()
    return move([ch(who, x, y, p, h / CA.height(who))], over=[balls],
                planted={who: {k: (x + a[0] * h, y + a[1] * h) for k, a in I._rest_ankles(p["motion_yaw"]).items()}})


def juggle7(t, x, y, h, d=1, **kw):
    return juggle(t, x, y, h, d, nballs=7, **kw)


CUBE_COLS = ["e8463c", "f5c518", "3cba54", "f2f2f2", "ff8a2a", "3c7ae0"]


def cube_prop(c, cx, cy, s, solved, t, twist=0.):
    """Rubik's cube seen slightly from above: front 3×3 + top 3×3 (parallelogram); scrambled until solved."""
    rnd = random.Random(int(t * 6) if not solved else 1)
    def col(face, i):
        return CUBE_COLS[face] if solved else CUBE_COLS[rnd.randrange(6)]
    c.save(); c.translate(cx, cy)
    I.rrect(c, -s / 2, -s / 2, s, s, s * .1); I.fill_line(c, I.C("15151a"), s * .04)
    for i in range(9):
        r_, q = divmod(i, 3)
        off = twist * s * .12 if r_ == 0 else 0
        I.rrect(c, -s / 2 + s * .04 + q * s * .31 + off, -s / 2 + s * .04 + r_ * s * .31, s * .28, s * .28, s * .05)
        c.set_source_rgb(*I.C(col(0, i))); c.fill()
    c.new_path(); c.move_to(-s / 2, -s / 2); c.line_to(-s / 2 + s * .25, -s * .78); c.line_to(s / 2 + s * .25, -s * .78)
    c.line_to(s / 2, -s / 2); c.close_path(); I.fill_line(c, I.C("15151a"), s * .04)
    for q in range(3):
        c.new_path(); x0 = -s / 2 + s * .05 + q * s * .32
        c.move_to(x0, -s * .52); c.line_to(x0 + s * .2, -s * .74); c.line_to(x0 + s * .46, -s * .74); c.line_to(x0 + s * .26, -s * .52)
        c.close_path(); c.set_source_rgb(*I.C(col(1, q))); c.fill()
    c.restore()


def cube(t, x, y, h, d=1, who="BEN", behind=False):
    """Solve a cube: both hands ON the cube in front of the chest (below the chin), quick layer twists, solved at
    1.8 s with a small lift. behind=True: hands behind his back (cube hidden, colours flicker at his hip), then he
    brings the solved cube to the front."""
    n, f = labs(d)
    s = .075 * h
    p = {"motion_yaw": d * .3, "emo": "confident" if behind else "focused", "look": (d * .2, .6)}
    show = ease(seg(t, 1.8, 2.3)) if behind else 1.
    solved = t > (2.0 if behind else 1.8)
    lift = .05 * ease(seg(t, 1.8, 2.1)) if not behind else 0.
    front = (x + d * .08 * h, y - (.52 + lift) * h)
    back = (x - d * .14 * h, y - .40 * h)
    cpos = lerp(back, front, show) if behind else front
    tw = math.sin(t * 18) if not solved else 0.
    hands = {"l": (cpos[0] - s * .62, cpos[1] + s * .05 + .01 * h * max(0, tw)), "r": (cpos[0] + s * .62, cpos[1] + s * .05 - .01 * h * min(0, tw))}
    p["reach"] = {k: wr_(x, y, h, v) for k, v in hands.items()}
    if behind and show < .5:
        p["arms_back"] = True
    if solved:
        p["emo"] = "confident" if behind else "happy"

    def draw_cube(c, rigs):
        cube_prop(c, cpos[0], cpos[1], s, solved, t, tw)
        on_top(c, rigs, who, ("l", "r"))

    def cube_back(c):
        cube_prop(c, cpos[0], cpos[1], s, solved, t, tw)
    hidden = behind and show < .5
    m = move([ch(who, x, y, p, h / CA.height(who))], under=[cube_back] if hidden else [],
             over=[] if hidden else [draw_cube], grip={} if hidden else {who: hands},
             planted={who: {k: (x + a[0] * h, y + a[1] * h) for k, a in I._rest_ankles(p["motion_yaw"]).items()}})
    return m


def cube_behind(t, x, y, h, d=1, **kw):
    return cube(t, x, y, h, d, behind=True, **kw)


def drone_prop(c, x, y, h, t, spin=1., tilt=0.):
    """quad drone (x, y) = bottom centre of the skids"""
    s = .16 * h
    c.save(); c.translate(x, y); c.rotate(tilt)
    I.rrect(c, -s * .32, -s * .30, s * .64, s * .20, s * .06); I.fill_line(c, I.C("e9e9ee"), .003 * h, I.C("4a4a55"))
    I.ell(c, 0, -s * .12, s * .09, s * .06); I.fill_line(c, I.C("1e1e24"), .002 * h)
    I.ell(c, 0, -s * .12, s * .04, s * .03); c.set_source_rgb(*I.C("3c7ae0")); c.fill()
    for sd in (-1, 1):
        tline(c, [(sd * s * .2, -s * .26), (sd * s * .62, -s * .36)], I.C("4a4a55"), .008 * h)
        tline(c, [(sd * s * .18, -s * .10), (sd * s * .24, 0)], I.C("4a4a55"), .006 * h)
        w = s * (.28 * abs(math.cos(t * 40 * spin + sd)) + .05) if spin > .05 else s * .26
        I.ell(c, sd * s * .62, -s * .40, w, s * .025); c.set_source_rgba(.2, .2, .25, .7); c.fill()
    tline(c, [(-s * .3, 0), (s * .3, 0)], I.C("4a4a55"), .006 * h)
    I.ell(c, s * .28, -s * .22, s * .025, s * .025); c.set_source_rgb(*(I.C("e8463c") if int(t * 4) % 2 else I.C("6af06a"))); c.fill()
    c.restore()


def drone_land(t, x, y, h, d=1, who="BEN"):
    """Controller in both hands at the chest; the wobbling drone steadies, then he holds out his far hand palm up and
    the drone settles ON the palm; rotors stop."""
    n, f = labs(d)
    p = {"motion_yaw": yaw_of(d, .55), "emo": "focused", "look": (d * .6, -.5)}
    ctrl = (x + d * .12 * h, y - .52 * h)
    palm_k = ease(seg(t, 1.0, 1.4))
    palm = (x + d * .30 * h, y - .62 * h)
    hands = {n: (ctrl[0] - d * .03 * h, ctrl[1] + .005 * h),
             f: lerp((ctrl[0] + d * .04 * h, ctrl[1]), palm, palm_k)}
    p["reach"] = {k: wr_(x, y, h, v) for k, v in hands.items()}
    if t > 2.0:
        p["emo"] = "confident"
    # drone: wobbling high-forward → steady → down onto the palm top
    land = ease(seg(t, 1.3, 2.0))
    wob = (1 - ease(seg(t, .2, 1.2)))
    air = (x + d * (.55 + .12 * math.sin(t * 7) * wob) * h, y - (1.25 + .08 * math.sin(t * 9) * wob) * h)
    top = (palm[0], palm[1] - HAND_R * h * .9)
    dpos = lerp(air, top, land)
    tilt = .45 * math.sin(t * 8) * wob

    def over(c, rigs):
        I.rrect(c, ctrl[0] - .05 * h, ctrl[1] - .025 * h, .10 * h, .05 * h, .015 * h); I.fill_line(c, I.C("2a2a30"), .003 * h, I.C("0c0c10"))
        tline(c, [(ctrl[0] - .02 * h, ctrl[1] - .025 * h), (ctrl[0] - .03 * h, ctrl[1] - .07 * h)], I.C("9a9aa4"), .004 * h)
        on_top(c, rigs, who, (n,) if palm_k > .5 else (n, f))
        drone_prop(c, *dpos, h, t, spin=1 - ease(seg(t, 2.0, 2.3)), tilt=tilt * (1 - land))
    grip = {who: {n: hands[n]}}
    if t > 2.0:
        grip[who][f] = palm
    return move([ch(who, x, y, p, h / CA.height(who))], over=[over], grip=grip,
                planted={who: {k: (x + a[0] * h, y + a[1] * h) for k, a in I._rest_ankles(p["motion_yaw"]).items()}})


# ---- guitar ----------------------------------------------------------------------------------------------------------
def guitar(t, x, y, h, d=1, who="MAYA", slow=False):
    """Standing, acoustic guitar across the belly, neck forward-up toward the facing. Fretting hand (anatomical
    left = ifnlib 'r') ON the neck, strumming hand ('l') at the sound hole. Hands redrawn over the guitar."""
    p = {"motion_yaw": yaw_of(d, .55), "emo": "focused" if slow else "smile", "look": (d * .5, .7 if slow else .3)}
    body = (x + d * .04 * h, y - .43 * h)
    ang = -.42                                                  # neck rises 24° toward d
    ux, uy = d * math.cos(ang), math.sin(ang)
    L = .36 * h
    fret_s = .62 + .10 * math.sin(t * (1.2 if slow else 2.6))
    fret = (body[0] + ux * L * fret_s, body[1] + uy * L * fret_s - .01 * h)
    strum = (body[0] + ux * .02 * h, body[1] + (.03 * math.sin(t * (5 if slow else 11))) * h - .005 * h)
    hands = {"r": fret, "l": strum}
    p["reach"] = {k: wr_(x, y, h, v) for k, v in hands.items()}

    def over(c, rigs):
        rig = rigs[who]
        sh = rig["arms"][1][0] if rig["arms"][1][0] else rig["collar"]
        tline(c, [(body[0] - ux * .10 * h, body[1] + .02 * h), (rig["collar"][0] - d * .03 * h, rig["collar"][1] + .02 * h)],
              I.C("6b3a2a"), .012 * h)
        c.save(); c.translate(*body); c.rotate(math.atan2(uy, ux))
        I.rrect(c, 0, -.018 * h, L + .02 * h, .036 * h, .006 * h); I.fill_line(c, I.C("5a3a22"), .003 * h, I.C("24150a"))
        I.rrect(c, L, -.024 * h, .07 * h, .048 * h, .01 * h); I.fill_line(c, I.C("3a2416"), .003 * h, I.C("140a04"))
        for i in range(1, 8):
            tline(c, [(L * (.3 + i * .09), -.018 * h), (L * (.3 + i * .09), .018 * h)], I.C("c9c4b8"), .002 * h)
        for k in (-.008, .0, .008):
            tline(c, [(-.06 * h, k * h), (L + .02 * h, k * h)], I.C("e6e0d4"), .0012 * h, .9)
        c.restore()
        c.save(); c.translate(*body)
        for (cx, cy, rx, ry) in ((-ux * .07 * h, .015 * h, .12 * h, .10 * h), (ux * .04 * h, -.005 * h, .095 * h, .08 * h)):
            I.ell(c, cx, cy, rx, ry); I.fill_line(c, I.C("d99a4a"), .003 * h, I.C("6a3a12"))
        I.ell(c, ux * .02 * h, 0, .035 * h, .035 * h); c.set_source_rgb(*I.C("2a1808")); c.fill()
        c.restore()
        on_top(c, rigs, who, ("l", "r"))
    return move([ch(who, x, y, p, h / CA.height(who))], over=[over], grip={who: hands},
                planted={who: {k: (x + a[0] * h, y + a[1] * h) for k, a in I._rest_ankles(p["motion_yaw"]).items()}})


# ---- bike ------------------------------------------------------------------------------------------------------------
def bike_geom(bx, y, hr, d):
    R = .19 * hr
    rear, front = (bx - d * .30 * hr, y - R), (bx + d * .30 * hr, y - R)
    crank = (bx - d * .02 * hr, y - R * .95)
    saddle = (bx - d * .13 * hr, y - .50 * hr)
    bar = (bx + d * .22 * hr, y - .62 * hr)
    return dict(R=R, rear=rear, front=front, crank=crank, saddle=saddle, bar=bar, crank_r=.075 * hr)


def bike_prop(c, g, hr, d, ang, col="ee7fb0"):
    R = g["R"]
    for w in (g["rear"], g["front"]):
        I.ell(c, *w, R, R); c.set_source_rgb(*I.C("26242a")); c.set_line_width(.024 * hr); c.stroke()
        I.ell(c, *w, R * .86, R * .86); c.set_source_rgb(*I.C("9a9aa4")); c.set_line_width(.004 * hr); c.stroke()
        for i in range(6):
            a = ang + i * math.pi / 3
            tline(c, [w, (w[0] + math.cos(a) * R * .84, w[1] + math.sin(a) * R * .84)], I.C("b4b4bc"), .003 * hr)
        I.ell(c, *w, .02 * hr, .02 * hr); c.set_source_rgb(*I.C("5a5a64")); c.fill()
    fc = I.C(col)
    cr, sd, br = g["crank"], g["saddle"], g["bar"]
    for a, b in ((g["rear"], cr), (cr, (sd[0], sd[1] + .05 * hr)), (g["rear"], (sd[0], sd[1] + .05 * hr)),
                 ((sd[0] + d * .02 * hr, sd[1] + .07 * hr), (br[0] - d * .03 * hr, br[1] + .09 * hr)), (cr, (br[0] - d * .03 * hr, br[1] + .09 * hr)),
                 ((br[0] - d * .03 * hr, br[1] + .09 * hr), g["front"])):
        tline(c, [a, b], I.dark(fc, .4), .026 * hr); tline(c, [a, b], fc, .018 * hr)
    tline(c, [(br[0] - d * .03 * hr, br[1] + .09 * hr), br], I.C("3a3a42"), .014 * hr)
    tline(c, [(br[0] - d * .03 * hr, br[1]), (br[0] + d * .05 * hr, br[1] - .01 * hr)], I.C("2a2a30"), .02 * hr)
    I.rrect(c, sd[0] - .07 * hr, sd[1] - .012 * hr, .14 * hr, .03 * hr, .012 * hr); I.fill_line(c, I.C("2a2a30"), .003 * hr)
    tline(c, [(sd[0], sd[1] + .015 * hr), (sd[0], sd[1] + .06 * hr)], I.C("8a8a94"), .012 * hr)
    I.ell(c, *cr, .035 * hr, .035 * hr); I.fill_line(c, I.C("8a8a94"), .003 * hr, I.C("3a3a42"))


def bike(t, x, y, h, d=1, who="ROSIE", helper=None, let_go=1.4, speed=.75):
    """Ride: rider seated on the saddle, hands on the grips, BOTH feet on the pedals (ankles follow the crank
    circle), wheels turn with the travel. helper='BEN': he runs beside (far side, drawn first) with his near hand ON
    the saddle back until let_go, then slows and stops."""
    hr = h
    bx = x + d * speed * h * t
    g = bike_geom(bx, y, hr, d)
    pa = t * speed * h / g["R"] * d                              # wheel angle
    ca = t * speed * h / (g["R"] * 1.25)                         # crank angle
    pedals = {}
    for lab, ph in (("l", 0.), ("r", math.pi)):
        a = ca + ph
        pedals[lab] = (g["crank"][0] + d * math.cos(a) * g["crank_r"], g["crank"][1] + math.sin(a) * g["crank_r"])
    hip = (g["saddle"][0] + d * .01 * hr, g["saddle"][1] - .035 * hr)
    ankles = {lab: reach_leg(hip, (q[0], q[1] - .022 * hr), hr, .322) for lab, q in pedals.items()}
    fx, fy, base = place(hip, ankles, hr, ground_y=None)
    wob = 0.
    if helper and t > let_go:
        wob = .04 * math.sin((t - let_go) * 7) * math.exp(-(t - let_go) * 1.2)
    p = {"motion_yaw": yaw_of(d, .9), "emo": "happy" if helper and t > let_go + .5 else ("focused" if helper else "smile"),
         "lean": d * .16 + wob, "look": (d * .8, .1)}
    p.update(base)
    grips = {"l": g["bar"], "r": (g["bar"][0] + d * .015 * hr, g["bar"][1] - .005 * hr)}
    p["reach"] = {k: wr_(fx, fy, hr, v) for k, v in grips.items()}
    cast = []
    grip = {who: grips}
    planted = {}
    if helper:
        hb = CA.height(helper) / CA.height(who) * hr
        hold = t < let_go
        gs = speed * h / (.878 * hb)                          # run cadence whose travel = the bike's speed
        g0 = lambda tt: I.run(tt, gs, facing=d)
        hx0 = x - d * .24 * h
        hxt = lambda tt: hx0 + hb * (g0(tt)["travel"] - g0(0)["travel"])
        seat_back = (g["saddle"][0] - d * .07 * hr, g["saddle"][1] + .01 * hr)
        if hold:
            gp = dict(g0(t)); hx = hxt(t)
            gp["emo"] = "focused"
            gp["reach"] = {labs(d)[0]: wr_(hx, y, hb, seat_back)}
            grip[helper] = {labs(d)[0]: seat_back}
            planted[helper] = {lab: (hx + gp["ankles"][lab][0] * hb, y + gp["ankles"][lab][1] * hb) for lab in gp["stance"]}
        else:                                                   # lets go, stops, both arms up
            hx = hxt(let_go)
            k = ease(seg(t, let_go, let_go + .5))
            gp = {"motion_yaw": yaw_of(d, .6), "emo": "happy", "look": (d * .8, -.2), "mouth": .5,
                  "reach": {"l": lerp((-.12, -.50), (-.20, -1.06), k), "r": lerp((.12, -.50), (.20, -1.08), k)}}
        cast.append(ch(helper, hx, y, gp, hb / CA.height(helper)))
    cast.append(ch(who, fx, fy, p, hr / CA.height(who)))

    def under(c):
        bike_prop(c, g, hr, d, pa)

    def over(c, rigs):
        on_top(c, rigs, who, ("l", "r"))
        if helper and t < let_go:
            on_top(c, rigs, helper, (labs(d)[0],))
    return move(cast, [under], [over], planted, grip, air=(who,))


def bike_help(t, x, y, h, d=1, **kw):
    return bike(t, x, y, h, d, helper="BEN", **kw)


# ---- catch a person (cradle) -----------------------------------------------------------------------------------------
CR_HIP, CR_TILT, CR_BACK, CR_HANG = (.06, .56), .80, .14, .10    # nv_moves v4 E8 cradle constants


def catch_person(t, x, y, h, d=1, who="FRESHMAN"):
    """A person falls from above; Ben steps under, catches with both arms under the body (back + knees), dips with
    the impact and holds — CRADLE: body in front of his chest, upper body raised, head beside his near shoulder,
    fully visible, legs over his far forearm; draw order Ben → faller → ONLY Ben's hands (nv_moves.catch_person)."""
    n, f = labs(d)
    hw = CA.height(who) * h / CA.height("BEN")
    tc = .95
    step = ease(seg(t, .15, .55))
    bx = x + d * .18 * h * step
    a_n = (x - d * .12 * h, y - SOLE * h)
    a_f0 = (x + d * .12 * h, y - SOLE * h); a_f1 = (x + d * .32 * h, y - SOLE * h)
    lift = math.sin(math.pi * seg(t, .15, .55)) * .05 * h
    a_f = (lerp(a_f0[0], a_f1[0], step), lerp(a_f0[1], a_f1[1], step) - lift)
    dip = .10 * math.sin(math.pi * seg(t, tc, tc + .45)) if t > tc else 0.
    hip = (bx, y - .36 * h + dip * h + .02 * h)
    fx, fy, base = place(hip, {n: a_n, f: a_f}, h, ground_y=y)
    p = {"motion_yaw": yaw_of(d, .55), "emo": "shock" if t < tc + .3 else "smile", "lean": d * .04}
    p.update(base)
    cx_ = bx + d * CR_HIP[0] * h
    cy_hold = y - CR_HIP[1] * h + dip * h
    k = seg(t, 0, tc)
    fall_y = lerp(y - 2.6 * h, cy_hold, k * k)
    fy_ = fall_y if t < tc else cy_hold
    ang = -d * (math.pi / 2) * (.45 + (CR_TILT - .45) * ease(seg(t, .2, tc)))
    flail = math.sin(t * 14) * .25 * (1 - ease(seg(t, tc - .1, tc + .2)))
    fp = {"motion_yaw": (-d if t < tc - .35 else d) * .5, "emo": "scared" if t < tc + .2 else "blush"}
    up_l, up_r = (-.22 + flail * .2, -1.02), (.22 - flail * .2, -1.05)
    chest_l, chest_r = (-.08, -.50), (.10, -.52)
    ck = ease(seg(t, tc - .05, tc + .3))
    if d < 0:
        up_l, up_r = mx(-1, up_r), mx(-1, up_l)
        chest_l, chest_r = mx(-1, chest_r), mx(-1, chest_l)
    side = lambda c_: (math.copysign(.26, c_[0]), -.66) if c_[0] * d < 0 else (math.copysign(.11, c_[0]), -.78)

    def arm_path(u, c_):
        sd = side(c_)
        return lerp(u, sd, ease(min(1, ck / .55))) if ck < .55 else lerp(sd, c_, ease((ck - .55) / .45))
    fp["reach"] = {"l": arm_path(up_l, chest_l), "r": arm_path(up_r, chest_r)}
    fp["arms_back"] = ck < .5
    lk = ease(seg(t, tc - .4, tc))
    hang = (-math.sin(-ang) * CR_HANG, math.cos(-ang) * CR_HANG)
    fp["ankles"] = {"l": lerp((-.06, -SOLE), (hang[0] - .01 * d, -SOLE - .05 + hang[1]), lk),
                    "r": lerp((.06, -SOLE), (hang[0] + .025 * d, -SOLE - .04 + hang[1]), lk)}
    ffloor = fy_ + .36 * hw
    rot = (ang, cx_, fy_)
    back_w = _rot_pt((cx_, fy_ - CR_BACK * hw), ang, cx_, fy_)
    knee_w = _rot_pt((cx_, fy_ + .20 * hw), ang, cx_, fy_)
    under = lambda q: (q[0], q[1] + .12 * hw)
    rest_n = mx(d, (.12, -.52)); rest_f = mx(d, (.30, -.58))
    reach_k = ease(seg(t, tc - .35, tc - .05))
    tgt_n = wr_(fx, fy, h, under(back_w)); tgt_f = wr_(fx, fy, h, under(knee_w))
    if (d > 0) != (back_w[0] < knee_w[0]):
        tgt_n, tgt_f = tgt_f, tgt_n
    p["reach"] = {n: lerp(rest_n, tgt_n, reach_k), f: lerp(rest_f, tgt_f, reach_k)}
    grip = {}
    if t >= tc:
        grip = {"BEN": {n: (fx + tgt_n[0] * h, fy + tgt_n[1] * h), f: (fx + tgt_f[0] * h, fy + tgt_f[1] * h)}}
    planted = {"BEN": {n: a_n}}
    if t > .56:
        planted["BEN"][f] = a_f1
    look_to = (cx_ - bx, fy_ - (y - .86 * h))
    p["look"] = (clamp(look_to[0] / (.5 * h), -1, 1), clamp(look_to[1] / (.5 * h), -1, 1))

    def hands_top(c, rigs):
        if t >= tc - .1:
            on_top(c, rigs, "BEN", (n, f))
    return move([ch("BEN", fx, fy, p), ch(who, cx_, ffloor, fp, hw / CA.height(who), rot=rot)], over=[hands_top],
                grip=grip, planted=planted, air=(who,))


# ---- hug / phone / buzzer ---------------------------------------------------------------------------------------------
def hug(t, x, y, h, d=1, who="BEN", other="ROSIE"):
    """Two people step in and hug (any heights; acting.hug_pair): arms round each other's back."""
    ho = CA.height(other)*h/CA.height(who)
    k = ease(seg(t,.12,1.08))
    gap = .334*h
    def embrace(sign,H,target):
        start = (.565,.625) if other=="DAD" else (.43,.5)
        p = _stance(sign,None,(.10+.265*k,-lerp(start[0],.61*target/H,k)),
                    (.21+.075*k,-lerp(start[1],.52*target/H,k)),lean=-sign*.052*k)
        p.update(root_x=sign*.036*k,emo="laughcry" if k>.8 else "smile",blink=.92*k)
        return p
    return move([ch(other,x+d*gap,y,embrace(-d,ho,h),ho/CA.height(other)),
                 ch(who,x,y,embrace(d,h,ho),h/CA.height(who))])


def phone_film(t, x, y, h, d=1, who="MAYA"):
    """Phone held up in landscape with BOTH hands, forward of the face (never over it), recording: red dot."""
    p = {"motion_yaw": yaw_of(d, .6), "emo": "shock" if t < 1.0 else "smile", "look": (d * .8, -.2), "mouth": .4 if t < 1 else 0}
    k = ease(seg(t, 0, .45))
    ph = lerp((x + d * .14 * h, y - .45 * h), (x + d * .27 * h, y - .70 * h + .006 * h * math.sin(t * 5)), k)
    w = .10 * h
    hands = {"l": (ph[0] - w * .45, ph[1] + .01 * h), "r": (ph[0] + w * .45, ph[1] + .01 * h)}
    p["reach"] = {k_: wr_(x, y, h, v) for k_, v in hands.items()}

    def over(c, rigs):
        I.rrect(c, ph[0] - w / 2, ph[1] - .028 * h, w, .056 * h, .01 * h); I.fill_line(c, I.C("2a2a33"), .003 * h, I.C("0c0c10"))
        I.ell(c, ph[0] - d * w * .32, ph[1] - .012 * h, .008 * h, .008 * h); c.set_source_rgb(*I.C("5a6a80")); c.fill()
        if int(t * 2.5) % 2 == 0:
            I.ell(c, ph[0] + d * w * .30, ph[1] - .014 * h, .006 * h, .006 * h); c.set_source_rgb(*I.C("ff3b3b")); c.fill()
        on_top(c, rigs, who, ("l", "r"))
    return move([ch(who, x, y, p, h / CA.height(who))], over=[over], grip={who: hands} if k > .99 else {},
                planted={who: {k_: (x + a[0] * h, y + a[1] * h) for k_, a in I._rest_ankles(p["motion_yaw"]).items()}})


def buzzer(t, x, y, h, d=1, who="BEN"):
    """Quiz podium in front of him; his near hand rises and SLAPS the buzzer dome (light + ring), then he grins."""
    n, f = labs(d)
    p = {"motion_yaw": yaw_of(d, .35), "emo": "focused" if t < .8 else "confident", "look": (d * .5, -.2)}
    top = y - .52 * h
    dome = (x + d * .16 * h, top - .022 * h)
    up = ease(seg(t, .3, .7)); hit = ease(seg(t, .7, .82))
    hn = lerp(lerp((dome[0] - d * .02 * h, top - .06 * h), (dome[0] - d * .03 * h, top - .30 * h), up), (dome[0], dome[1] - .035 * h), hit)
    hf = (x - d * .10 * h, top - .012 * h)
    hands = {n: hn, f: hf}
    p["reach"] = {k: wr_(x, y, h, v) for k, v in hands.items()}
    lit = t > .82

    def over(c, rigs):
        a, b = x - .32 * h, x + .32 * h
        c.new_path(); c.move_to(a, top); c.line_to(b, top); c.line_to(b - .03 * h, y); c.line_to(a + .03 * h, y); c.close_path()
        g = cairo.LinearGradient(a, 0, b, 0); g.add_color_stop_rgb(0, *I.C("2a2f4a")); g.add_color_stop_rgb(1, *I.C("3d4670"))
        c.set_source(g); c.fill_preserve(); c.set_source_rgb(*I.C("10131f")); c.set_line_width(.004 * h); c.stroke()
        I.rrect(c, a - .01 * h, top - .015 * h, b - a + .02 * h, .03 * h, .01 * h); I.fill_line(c, I.C("c9ccd6"), .003 * h, I.C("5a5e6c"))
        tline(c, [(a + .05 * h, top + .2 * h), (b - .05 * h, top + .2 * h)], I.C("f5c518") if lit else I.C("6a6f88"), .02 * h)
        I.ell(c, dome[0], dome[1] + .01 * h, .06 * h, .016 * h); c.set_source_rgb(*I.C("2a2a30")); c.fill()
        c.new_path(); c.arc(dome[0], dome[1] + .01 * h, .045 * h, math.pi, 0); c.close_path()
        I.fill_line(c, I.C("ff4040") if lit else I.C("b02020"), .003 * h, I.C("5a0a0a"))
        if lit:
            k = seg(t, .82, 1.3)
            I.ell(c, dome[0], dome[1], (.06 + .25 * k) * h, (.03 + .12 * k) * h)
            c.set_source_rgba(1, .3, .3, .8 * (1 - k)); c.set_line_width(.008 * h); c.stroke()
        on_top(c, rigs, who, (n, f))
    grip = {who: {f: hf}}
    if t > .82:
        grip[who][n] = (dome[0], dome[1] - .035 * h)
    return move([ch(who, x, y, p, h / CA.height(who))], over=[over], grip=grip,
                planted={who: {k: (x + a[0] * h, y + a[1] * h) for k, a in I._rest_ankles(p["motion_yaw"]).items()}})


# ---- house set ---------------------------------------------------------------------------------------------------------
def walk(t, x, y, h, d=1, who="BEN", speed=.9, emo="neutral", run=False):
    """Foot-locked walk/run: x advances by the gait's own travel (never walking in place)."""
    g = I.run if run else I.walk
    p = dict(g(t, speed, facing=d)); p["emo"] = emo
    # Pump the forearms above the belt when striding through neutral.
    for lab in ("la","ra"):
        if lab in p:
            p[lab] = (p[lab][0],d*(1.38 if run else 1.18))
    wx = x + h * (p["travel"] - g(0, speed, facing=d)["travel"])
    planted = {who: {lab: (wx + p["ankles"][lab][0] * h, y + p["ankles"][lab][1] * h) for lab in p.get("stance", ())}}
    return move([ch(who, wx, y, p, h / CA.height(who))], planted=planted, air=(who,) if run else ())


def run(t,x,y,h,d=1,who="BEN",speed=1.,emo="focused",sprint=False):
    # Linear support phase, then heel recovery, knee drive and flight.
    stride, duty, period = (1.27,.235,.46) if sprint else (1.04,.29,.56)
    cycle = t*speed/period
    bx = x+d*h*stride*cycle
    phase = (cycle+.37)%1
    bounce = math.sin(math.tau*(phase-duty/2))**2
    lean = .50 if sprint else .225
    p = dict(motion_yaw=d*1.17,face_yaw=d*.71,lean=d*lean,emo=emo,
             root_y=.057-.101*bounce,ankles={},face_roll=-d*lean*.72)
    planted = {}
    span = stride*duty/2
    for lab,offset in zip(labs(d),(0,.5)):
        u = (phase+offset)%1
        if u<duty:
            foot = (span-stride*u,-SOLE)
            planted[lab] = (bx+d*h*foot[0],y-SOLE*h)
        else:
            foot = kf((u-duty)/(1-duty),[(0,(-span,-SOLE)),
                (.21,(-.251,-.213)),(.39,(-.162,-.335 if sprint else -.29)),
                (.63,(.052,-.286 if sprint else -.218)),(.82,(.236,-.179)),(1,(span,-SOLE))])
        p["ankles"][lab] = mx(d,foot)
        drive = math.cos(math.tau*(u-.39))
        p[lab+"a"] = (d*((1.0 if sprint else .95)*drive+(.32 if sprint else -.11)),d*1.55)
    p.update(travel=d*stride*cycle,stance=tuple(planted))
    if sprint:
        p["form"]="speed"
    return move([ch(who,bx,y,p,h/CA.height(who))],planted={who:planted},air=() if planted else (who,))


def _still(who, x, y, h, p):
    return move([ch(who, x, y, p, h / CA.height(who))],
                planted={who: {k: (x + a[0] * h, y + a[1] * h) for k, a in (p.get("ankles") or I._rest_ankles(p.get("motion_yaw", 0.))).items()}}
                if p.get("motion_yaw") is not None else {})


def talk(t, x, y, h, d=1, who="BEN", emo="smile", energy=.5):
    import acting as A
    p = A.talk(t, d, energy); p["emo"] = emo
    return _still(who, x, y, h, p)


def idle(t, x, y, h, d=1, who="BEN", emo="neutral"):
    p = {"motion_yaw": d * .35, "emo": emo, "bob": -.0015 * h * abs(math.sin(t * 1.1)), "look": (d * .6, 0.),
         "blink": 1. if 1.2 < t < 1.3 else 0.}
    return _still(who, x, y, h, p)


def wave(t, x, y, h, d=1, who="BEN"):
    p = I.wave(t); p["motion_yaw"] = d * .25
    if d < 0:
        p["la"] = (-p.pop("ra")[0], -I.wave(t)["ra"][1])
    return _still(who, x, y, h, p)


def point(t, x, y, h, d=1, who="BEN"):
    p = I.point(d); p["emo"] = "shock"
    return _still(who, x, y, h, p)


def cheer(t, x, y, h, d=1, who="OMAR"):
    """both fists up above the head, little hops (clapping hardest — Omar)."""
    hop = abs(math.sin(t * 6)) * .03
    p = {"motion_yaw": d * .2, "emo": "laugh", "mouth": .7, "root_y": -hop,
         "reach": {"l": (-.20, -1.08 - hop + .03 * math.sin(t * 12)), "r": (.20, -1.08 - hop + .03 * math.sin(t * 12 + 1))},
         "ankles": {"l": (-.05, -SOLE - hop), "r": (.05, -SOLE - hop)}}
    return move([ch(who, x, y, p, h / CA.height(who))], air=(who,) if hop > .005 else ())


def clap(t, x, y, h, d=1, who="MOM"):
    """claps in front of the chest (hands meet, never over the face)."""
    import acting as A
    p = A.clap(t, d); p["emo"] = "laughcry" if who in ("MOM", "DAD") else "happy"
    return _still(who, x, y, h, p)


def sit(t, x, y, h, d=1, who="DAD"):
    """sits down on a bench (seat drawn, registered for motionqa SEAT_MISSING)."""
    k = ease(seg(t, .1, 1.2))
    p = I.sit_down(k)
    if d < 0:
        q = seated(-1)
        p.update(motion_yaw=-p["motion_yaw"], root_x=-p["root_x"], lean=-p["lean"], ankles=q["ankles"])
        p.pop("la", None); p.pop("ra", None)
    p["emo"] = "smile"
    hip = seat_hip(x, y, h, d)
    return move([ch(who, x, y, p, h / CA.height(who))], [lambda c: bench(c, hip[0] - d * .16 * h, hip[0] + d * .14 * h, y, h)])




MOVES = dict(piano=piano, piano_wrong=piano_wrong, swim=swim, pier_rescue=pier_rescue, parkour=parkour, karate=karate,
             kick_catch=kick_catch, juggle=juggle, juggle7=juggle7, cube=cube, cube_behind=cube_behind,
             drone_land=drone_land, guitar=guitar, bike=bike, bike_help=bike_help, catch_person=catch_person, hug=hug,
             phone_film=phone_film, buzzer=buzzer, walk=walk, run=run, talk=talk, idle=idle, wave=wave, point=point,
             cheer=cheer, clap=clap, sit=sit)

# Power clips use the same floor and height contract as walk().
import la_fx as FX


def _ben(x,y,h,p,**kw):
    return move([ch("BEN",x,y,p,h/CA.height("BEN"))],**kw)


def _stance(d,form,near,far,**kw):
    n,f = labs(d)
    return dict(form=form,motion_yaw=d*.88,emo="focused",
                reach={n:mx(d,near),f:mx(d,far)},**kw)


def speed_run(t,x,y,h,d=1):
    return run(t,x,y,h,d,speed=1.18,sprint=True)


def flight(t,x,y,h,d=1):
    u = seg(t,.38,2.65)
    air = math.sin(math.pi*u)
    lift = .95*air**.68
    dip = .073*(math.sin(math.pi*seg(t,0,.38))+math.sin(math.pi*seg(t,2.65,3.1)))
    flap = math.cos(t*10)*(1-.68*air)
    glide = ease(seg(t,.38,.86))*(1-ease(seg(t,2.12,2.65)))
    angle = 1.15*glide
    p = _stance(d,"wings",lerp((.11,-.40),(.625,-.435),glide),
                lerp((.18,-.47),(.69,-.556),glide),root_y=dip,lean=d*angle,
                face_roll=-d*angle*.82,face_yaw=d*.68,flap=flap,no_shadow=lift>.01)
    p["ankles"] = {lab:mx(d,lerp((s*.06,-SOLE),(-.29+s*.034,-.245+s*.058),glide))
                   for s,lab in zip((-1,1),labs(d))}
    bx = x+d*2.25*h*ease(u)
    def shadow(c):
        if lift>.01:
            I.ell(c,bx,y,.18*h,.024*h)
            c.set_source_rgba(0,0,0,.22-.12*air)
            c.fill()
    return _ben(bx,y-h*lift,h,p,under=[shadow],air=("BEN",) if lift else ())


def wall_climb(t,x,y,h,d=1,draw_wall=True):
    """Fixed facade at x+d*.24h. Each contact rests for half a stride."""
    rise = .38*t
    def step(i):
        a = t+i*.5
        return .38*(math.floor(a)+ease(2*(a%1))-.25-i*.5)
    p = dict(form="wall",motion_yaw=d*1.33,emo="focused",climbing=True,no_shadow=True,
             look=(d*.5,-1),reach={},ankles={})
    hands = {}
    for i,lab in enumerate(labs(d)):
        p["reach"][lab] = mx(d,(.212,-.706+rise-step(i)+.065*(1-2*i)))
        p["ankles"][lab] = mx(d,(.205,-.16+rise-step(1-i)+.055*(1-2*i)))
        hands[lab] = (x+d*.212*h,y+(p["reach"][lab][1]-rise)*h)
    def facade(c):
        c.save()
        c.translate(x+d*.24*h,y)
        c.scale(d*h,h)
        c.rectangle(0,-5,6,6)
        c.set_source_rgb(*I.C("92483e"))
        c.fill()
        for j in range(40):
            for i in range(7):
                I.rrect(c,.006+i*.31+(j%2)*.155,-j*.132,.299,.121,.008)
                I.fill_line(c,I.C(("c97555","ce795a","bb644a")[(i+j)%3]),.005,I.C("f1b087"))
        c.restore()
    return _ben(x,y-rise*h,h,p,under=[facade] if draw_wall else [],air=("BEN",),grip={"BEN":hands})


def electric_punch(t,x,y,h,d=1):
    u = kf(t,[(0,.15),(.47,0),(.68,1),(.86,.94),(1.47,.08)])
    p = _stance(d,"spark",(.12,-.54),(.16+.30*u,-.52-.14*u),lean=d*(.25*u-.05))
    p["hands"] = dict(l="fist",r="fist")
    def flash(c,rigs):
        end = rigs["BEN"]["hands"][labs(d)[1]]
        if .64<t<1.12:
            FX.lightning(c,end,(end[0]+d*.82*h,end[1]-.04*h),h,t,1-seg(t,.86,1.12))
        FX.impact(c,*end,h,t-.68,"8befff")
    return _ben(x,y,h,p,over=[flash])


def stone_block(t,x,y,h,d=1):
    age = t-.85
    brace = ease(seg(t,.13,.76))
    p = _stance(d,"stone",(.12+.08*brace,-.45-.2*brace),(.24,-.52-.21*brace),
                root_y=.057*brace,lean=-d*.105*math.sin(math.pi*seg(age,0,.48)))
    def steel(c,rigs):
        # Two sections meet at a seam. The outer half peels away on impact.
        u,v = rigs["BEN"]["hands"][labs(d)[1]]
        c.save()
        c.translate(u+d*.028*h,v)
        c.scale(d*h,h)
        for i in range(2):
            a = max(age,0)
            drop = min((y-v)/h-.067,2.8*a*a-(.38+i*.21)*a)
            c.save()
            c.translate(.19+.38*i+max(-age,0)*2.15+min(a,.65)*(.19+.24*i),drop)
            c.rotate((1-2*i)*.72*math.sin(math.pi*seg(a,0,.58)))
            for sy,ht,col in ((-.058,.116,"647e91"),(-.067,.022,"bed1da"),(.045,.022,"394c61")):
                _panel(c,-.19,sy,.38,ht,col,r=.003)
            for j in range(4):
                I.ell(c,-.14+.093*j,0,.012,.012)
                I.fill_line(c,I.C("dce1db"),.004,I.C("263646"))
            c.restore()
        c.restore()
        FX.impact(c,u,v,h,age)
        if 0<age<.45:
            FX.dust(c,u,v,h,-d,age,.9*(1-age/.45))
    return _ben(x,y,h,p,over=[steel])


def invisibility(t,x,y,h,d=1):
    m = walk(t,x,y,h,d,speed=.66)
    m["cast"][0]["pose"].update(form="invisible",blend=kf(t,[(0,0),(.65,1),(1.55,1),(2.26,0)]))
    return m


def _rescue_dog(c,x,y,h,d,t):
    c.save()
    c.translate(x,y)
    c.scale(d*h,h)
    fur,edge="cf8041","663b32"
    def oval(u,v,a,b,col):
        I.ell(c,u,v,a,b)
        I.fill_line(c,I.C(col),.004,I.C(edge))
    c.move_to(-.083,-.012)
    c.curve_to(-.15,-.017,-.143,-.074+.015*math.sin(t*7),-.185,-.069)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for width,col in ((.032,edge),(.024,fur)):
        c.set_source_rgb(*I.C(col))
        c.set_line_width(width)
        c.stroke_preserve()
    c.new_path()
    for u in (-.082,.072):
        for i in (1,0):
            oval(u+.027*i,.048+.009*i,.019,.046,fur if not i else "9a512f")
            oval(u+.012+.027*i,.086+.009*i,.026,.014,"ffdfaf")
    oval(0,0,.122,.062,fur)
    oval(.08,-.023,.047,.073,"ffe0b3")
    tline(c,[(.052,-.064),(.124,-.034)],I.C("ef4432"),.017)
    oval(.115,-.1,.075,.07,fur)
    oval(.059,-.091,.03,.057,"8f4730")
    oval(.159,-.079,.054,.033,"ffe3b8")
    oval(.203,-.096,.016,.012,"262135")
    oval(.138,-.12,.011,.015,"241c29")
    I.ell(c,.141,-.125,.004,.005)
    c.set_source_rgb(1,1,1)
    c.fill()
    c.restore()


def underwater_swim(t,x,y,h,d=1,dog=False):
    bx = x+d*h*t*(.54 if dog else .76)
    by = y+h*(.36+.016*math.cos(t*6))
    angle = 1.30 if dog else 1.49
    p = dict(form="gills",lean=d*angle,face_roll=-d*angle,head_x=-d*.092,_no_forward=True,
             motion_yaw=d*.96,face_yaw=d*.69,mouth=.54,no_shadow=True,reach={},ankles={})
    u = (t/.94)%1
    tuck = kf(u,[(0,0),(.29,0),(.66,1),(.9,0),(1,0)])
    for lab,s in zip(labs(d),(-1,1)):
        p["ankles"][lab]=mx(d,(-.303+.17*tuck,-.351+s*(.041+.115*tuck)))
        a,b = kf(u,[(0,(.666,-.336)),(.21,(.666,-.336)),(.4,(.49,-.168)),
                    (.57,(.254,-.148)),(.66,(.253,-.201)),(.8,(.391,-.253)),(1,(.666,-.336))])
        p["reach"][lab]=mx(d,(a+.013*s,b-.045*s))
    n,f=labs(d)
    if dog:
        p["reach"][n]=mx(d,(.195,-.214))
    def trail(c,rigs):
        rig=rigs["BEN"]
        hx,hy,r=rig["head"]
        # Mouth centre in ifnlib's upright face projection.
        mx0=hx+d*math.sin(1.11*1.28*math.sin(.69))*.85*r
        my=hy+.46*r
        for i in range(10):
            age=(t*1.24+i*.1)%1
            I.ell(c,mx0+d*h*age*(.82-.93*age+.09*math.sin(i+age*9)),
                  my-h*age*.54,h*(.006+.012*age),h*(.006+.012*age))
            c.set_source_rgba(.83,1,1,1-age)
            c.set_line_width(.003*h)
            c.stroke()
        if dog:
            _rescue_dog(c,bx+d*.178*h,by-.263*h,h,d,t)
            _,el,wr,_=rig["arms"]["lr".index(n)]
            if el:
                tline(c,[el,wr],I.C("16355b"),.069*h)
                tline(c,[el,wr],CA.CAST["BEN"].top,.059*h)
                CA.fin(c,el,wr,h,1,d)
            on_top(c,rigs,"BEN",(n,))
    return _ben(bx,by,h,p,over=[trail],air=("BEN",))


underwater_dog = partial(underwater_swim,dog=True)


def fire_breath(t,x,y,h,d=1):
    k = kf(t,[(0,0),(.48,0),(.7,1),(1.48,1),(1.87,0)])
    p = _stance(d,"fire",(.08,-.37),(.22,-.44),lean=d*(.19*k-.10),mouth=k)
    def fire(c,rigs):
        u,v,r = rigs["BEN"]["head"]
        a = p["lean"]
        dx = .85*math.sin(CA._f(p)*1.11)
        FX.fire_cone(c,u+r*(dx*math.cos(a)-.46*math.sin(a)),v+r*(dx*math.sin(a)+.46*math.cos(a)),h,d,t,k)
    return _ben(x,y,h,p,over=[fire])


def giant_lift(t,x,y,h,d=1,people=True):
    from la_sets_city import pickup
    H = 3*h
    ppm = h/1.76
    k = ease(seg(t,.17,1.98))
    # Grip the underside of the bed on either side of the rear axle.
    u,v = kf(k,[(0,(.245,-.234)),(.41,(.312,-.534)),(.69,(.275,-.856)),
                (.84,(.212,-.984)),(1,(0,-1.048))])
    span=.15
    p = _stance(d,"giant",(u-span,v),(u+span,v),root_y=.179*(1-k)**2,
                lean=d*.513*(1-k)**2,face_roll=-d*.36*(1-k)**2,
                hands=dict(l="palm",r="palm"),look=(d*.55,-.75*k))
    p.update(arms_back=True,motion_yaw=d*(.88-.82*k),face_yaw=d*(.67-.49*k))
    def truck(c,rigs):
        pickup.draw(c,x+d*(u*H+1.71*ppm),y+(v-.019)*H+.24*ppm,ppm,d,{})
        on_top(c,rigs,"BEN","lr")
    actors=[ch("BEN",x,y,p,h/CA.height("BEN"))]
    if people:
        for i,who in enumerate(("OMAR","MAYA")):
            scale=h/CA.height("BEN")
            spectator=dict(motion_yaw=d*.81,look=(d*.5,-1),emo="shock",mouth=.7)
            actors.append(ch(who,x-d*(.79+i*.44)*h,y,spectator,scale))
    goals={lab:(x+a*H,y+b*H) for lab,(a,b) in p["reach"].items()}
    return move(actors,over=[truck],grip={"BEN":goals})


def stop_bus(t,x,y,h,d=1,bridge=False):
    age = t if bridge else t-1
    k = 1. if bridge else ease(seg(t,.25,.88))
    recoil = .044*math.sin(math.pi*seg(age,0,.48))
    reach = .285-recoil
    p = _stance(d,"stone",(.09+(reach-.09)*k,-.48),(.19+(reach-.19)*k,-.64),
                root_y=.067*k,lean=d*(.18*k-recoil),hands=dict(l="palm",r="palm"))
    n,f = labs(d)
    p["ankles"] = {n:mx(d,(-.195,-SOLE)),f:mx(d,(.154,-SOLE))}
    if bridge:
        p.update(form="final",flap=math.sin(t*11),blend=1-ease(seg(t,1.2,1.94)))
        p["emo"] = "scared" if t>1.28 else "focused"
    distance = max(0,-age)*2.1
    front = x+d*h*(reach+.029+distance)
    def bus(c):
        c.save()
        c.translate(front,y)
        c.scale(d*h,h)
        def box(a,b,w,l,col,r=.015):
            I.rrect(c,a,b,w,l,r)
            I.fill_line(c,I.C(col),.009,I.C("263043"))
        box(0,-1.65,5.78,1.40,"ffbd29",.09)
        box(.02,-1.51,.51,.75,"305575",.04)
        box(.60,-1.49,.53,1.19,"29384b")
        for i in range(2):
            box(.622+.254*i,-1.46,.224,.95,"7cbdd3")
        for i in range(8):
            box(1.19+i*.56,-1.49,.51,.62,"315678")
            box(1.21+i*.56,-1.46,.47,.28,"79b4ca")
        for v in (-.79,-.41):
            box(1.14,v,4.62,.044,"30384a")
        box(-.035,-.36,.57,.124,"343948")
        box(.024,-.603,.125,.094,"fff9c1")
        c.save()
        c.translate(2.34,-.54)
        c.scale(d,1)
        FX._label(c,"SCHOOL BUS",-.55,0,.14,"222937")
        c.restore()
        if bridge:
            # Rear emergency window and tail lamps face Ben.
            box(.015,-1.54,1.122,1.27,"ffbd29")
            for i in range(2):
                box(.053+i*.54,-1.47,.503,.67,"45617c")
            box(.014,-.691,.113,.268,"633640")
            for j in range(2):
                box(.033,-.669+.125*j,.077,.089,"fa4329")
            box(0,-.39,1.11,.111,"343948")
        for u in (1.42,4.71):
            c.save()
            c.translate(u,-.284)
            c.rotate(distance/.284)
            for r,col in ((.282,"202331"),(.172,"b7c3c7"),(.088,"556374")):
                I.ell(c,0,0,r,r)
                I.fill_line(c,I.C(col),.009,I.C("152133"))
            for j in range(8):
                c.rotate(math.pi/4)
                I.ell(c,.126,0,.015,.015)
                c.set_source_rgb(*I.C("364559"))
                c.fill()
            c.restore()
        c.restore()
        FX.impact(c,front,y-.56*h,h,age)
    grip = {"BEN":{lab:(front-d*.029*h,y+b*h) for lab,(_,b) in p["reach"].items()}} if age>=0 else {}
    def storm(c,rigs):
        _rain(c,x,y,h,t)
        FX.halo(c,rigs["BEN"],9,shatter=t-.95)
    return _ben(x,y,h,p,under=[bus],over=[storm] if bridge else [],grip=grip)


def catch_kid(t,x,y,h,d=1):
    H = .62*h
    gather = ease(seg(t,.94,1.39))
    dip = .083*math.sin(math.pi*seg(t,.95,1.51))
    bx = x+d*h*(.31-.176*gather)
    by = y-h*(.502+1.23*(1-seg(t,0,.99)**2)-dip)
    tilt = d*(.19+.31*gather)
    p = _stance(d,"wings",(.22,-.52),(.31,-.46),flap=.35*math.cos(6*t),root_y=dip)
    kid = dict(motion_yaw=-d*.93,face_yaw=-d*.48,emo="scared" if t<1.17 else "smile",
               reach={lab:mx(d,pt) for lab,pt in zip(labs(-d),((-.203,-.59),(-.145,-.47)))},
               ankles={lab:mx(d,pt) for lab,pt in zip(labs(-d),((-.241,-.219),(-.158,-.153)))})
    goals={}
    for lab,(a,b) in zip(labs(d),((-.145,.058),(.096,-.145))):
        goals[lab]=_rot_pt((bx+d*a*H,by+b*H),tilt,bx,by)
        p["reach"][lab]=lerp(p["reach"][lab],wr_(x,y,h,goals[lab]),ease(seg(t,.86,.99)))
    def cradle(c,rigs):
        if t>=.99:
            on_top(c,rigs,"BEN","lr")
    return move([ch("BEN",x,y,p,h/CA.height("BEN")),
                 ch("FRESHMAN",bx,by+.36*H,kid,H/CA.height("FRESHMAN"),rot=(tilt,bx,by))],
                over=[cradle],air=("FRESHMAN",),grip={"BEN":goals} if t>=.99 else {})


def phone(t,x,y,h,d=1,who="BEN",action="call"):
    """Portrait handset. 'decline' slides a thumb across the glass, 'answer' raises it immediately."""
    k = 0 if action=="decline" else ease(seg(t,.08 if action=="answer" else .62,1.17))
    done = ease(seg(t,1.01,1.50)) if action=="decline" else 0.
    tx,ty = lerp((.245-.079*done,-.56+.113*done),(-.035,-.695),k)
    n,f = labs(d)
    p = _stance(d,None,(tx,ty),(.173,-.455),look=(d*.55,.95-.9*k),
                face_yaw=d*.72,mouth=k*(.3+.25*math.sin(16*t)))
    p.update(emo="neutral",_no_forward=True)
    def handset(c,rigs):
        u,v=rigs[who]["hands"][n]
        c.save()
        c.translate(u,v)
        c.scale(d*h,h)
        c.rotate(.22-.38*k)
        _panel(c,-.03,-.119,.082,.149,"344862",r=.012)
        _panel(c,-.034,-.115,.072,.141,"101925",r=.009)
        slide = ease(seg(t,.52,.99)) if action=="decline" else 0
        if k>.71:
            # At the ear the glass faces inward. Show the case and camera.
            _panel(c,-.029,-.109,.064,.127,"546987",r=.007)
            for v0 in (-.095,-.073):
                I.ell(c,.018,v0,.009,.009)
                I.fill_line(c,I.C("142238"),.002,I.C("8eb1c2"))
        elif slide>=.99:
            _panel(c,-.028,-.104,.061,.116,"263b50",r=.005)
        else:
            _panel(c,-.028,-.104,.061,.116,"78e7fa",r=.005)
            _panel(c,-.023,-.097,.052,.056,"e5f9ff",edge="b4eefd",r=.005)
            for side,col in ((-1,"ff3844"),(1,"21be7b")):
                I.ell(c,.003+side*.015,-.022,.011,.011)
                I.fill_line(c,I.C(col),.002,I.C("364153"))
        I.ell(c,-.017,.014,.029,.026)
        I.fill_line(c,CA.CAST[who].head,.003,I.C("111221"))
        tline(c,[(-.023,.012),(.014-.033*slide,-.022)],CA.CAST[who].head,.017)
        c.restore()
    return move([ch(who,x,y,p,h/CA.height(who))],over=[handset],
                grip={who:{n:(x+d*tx*h,y+ty*h)}})


@lru_cache(maxsize=1)
def _roof_view():
    # Extend the existing sunrise plate down the school facade for the low camera.
    from pathlib import Path
    src=Path(__file__).parent/"assets"/"sets_school_roof_sunrise.png"
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,2400,2400)
    c=cairo.Context(surface)
    c.set_source_rgb(*I.C("b66d5d"))
    c.paint()
    c.set_source_surface(cairo.ImageSurface.create_from_png(str(src)),0,0)
    c.paint()
    for j in range(3):
        top=1190+353*j
        for i in range(6):
            left=40+415*i
            _panel(c,left,top,330,222,"fff0d9",r=2)
            for inset in (13,171):
                _panel(c,left+inset,top+13,145,191,"6385a3",r=2)
                _panel(c,left+inset,top+13,145,42,"425d7a",r=2)
            _panel(c,left-6,top+222,342,14,"e9bb94",r=2)
        _panel(c,0,top+273,2400,18,"944e48",r=1)
    return surface


def sit_eating_cereal(t,x,y,h,d=1,wings=True,bars=True,invisible=False,draw_roof=True):
    p = seated(d)
    n,f = labs(d)
    k = kf(t%2,[(0,0),(.34,0),(.94,1),(1.22,1),(1.83,0)])
    p.update(form="wings" if wings else None,flap=.15*math.sin(t*4),emo="smile",mouth=k,
             reach={f:mx(d,(.125,-.45)),n:mx(d,(-.052+.105*k,-.52-.12*k))})
    if invisible:
        p.update(form="invisible")
    if not invisible:
        p.update(no_shadow=True,motion_yaw=d*.94,face_yaw=d*.56,seat_contact=.87)
        for lab,s in zip(labs(d),(-1,1)):
            swing=s*math.sin(3.7*t)
            p["ankles"][lab]=mx(d,(.02+.051*s+.038*swing,-.09+.012*s-.011*swing**2))
    def roof(c):
        hip=seat_hip(x,y,h,d)
        if invisible:
            bench(c,hip[0]-.16*h,hip[0]+.16*h,y,h)
            return
        top=y-I.SEAT_HEIGHT*h
        if draw_roof:
            c.save()
            c.translate(hip[0],top)
            c.scale(h/359,h/359)
            c.set_source_surface(_roof_view(),-1040,-1030)
            c.paint()
            c.restore()
        _mq_seat(c,x-.4*h,x+.4*h,top)
    def meal(c,rigs):
        rig = rigs["BEN"]
        if bars:
            FX.halo(c,rig,9 if wings else 0,dad=0 if wings else 3)
        u,v = rig["hands"][f]
        c.save()
        c.translate(u,v-.01*h)
        c.scale(h,h)
        c.move_to(-.088,-.06)
        c.curve_to(-.084,.022,.084,.022,.088,-.06)
        I.fill_line(c,I.C("ed4957"),.005,I.C("682434"))
        I.ell(c,0,-.06,.088,.023)
        I.fill_line(c,I.C("fff7d9"),.004,I.C("9d3941"))
        for i in range(14):
            I.ell(c,.06*math.cos(i*2.4),-.06+.011*math.sin(i),.008,.006)
            I.fill_line(c,I.C(("faa923","f25160","88c548")[i%3]),.002,I.C("ab5620"))
        c.restore()
        a,b = rig["hands"][n]
        hx,hy,r = rig["head"]
        tip = lerp((u,v-.07*h),(hx+d*.82*r,hy+.46*r),k)
        tline(c,[(a,b),tip],I.C("42546a"),.021*h)
        tline(c,[(a,b),tip],I.C("d8ebfc"),.012*h)
        I.ell(c,*tip,.026*h,.01*h)
        I.fill_line(c,I.C("e8f5ff"),.003*h,I.C("455768"))
        if not invisible:
            on_top(c,rigs,"BEN",(n,f))
    return _ben(x,y,h,p,under=[roof],over=[meal])


def transform(t,x,y,h,d=1,form="speed",bars=True):
    k = ease(seg(t,3.35,4))
    tense = math.sin(math.pi*seg(t,3.2,4))
    p = _stance(d,form,(.11+.055*k,-.39-.16*k),(.19+.13*k,-.46-.16*k),
                blend=k,root_y=.069*tense,flap=.45*math.sin(t*6),lean=d*.04*math.sin(t*4))
    p["emo"] = "confident" if t>=4 else "shock"
    def reveal(c,rigs):
        rig = rigs["BEN"]
        FX.burst(c,rig,form,t)
        if bars:
            count = 9 if form=="final" else CA.POWERS.index(form)+1
            FX.halo(c,rig,count,4 if form=="final" else t,h=h)
    return _ben(x,y,h,p,over=[reveal])


def overload(t,x,y,h,d=1):
    age = t-.63
    k = ease(seg(age,.16,.86))
    p = _stance(d,"final",(.17-.115*k,-.56+.26*k),(.30-.1*k,-.62+.30*k),
                blend=1-k,lean=d*(.043*math.sin(43*t)*(1-k)+.52*k),
                root_y=.078*k,flap=math.sin(t*13))
    p.update(emo="sad" if k>.7 else "shock",blink=k*.68,mouth=.44+.25*math.sin(t*9))
    def collapse(c,rigs):
        FX.halo(c,rigs["BEN"],9,shatter=age)
        FX.impact(c,x,y-.52*h,h,age-.24)
    return _ben(x,y,h,p,over=[collapse])


POWER_MOVES = {fn.__name__:fn for fn in (speed_run,flight,wall_climb,electric_punch,stone_block,
    invisibility,underwater_swim,fire_breath,giant_lift,stop_bus,catch_kid,phone,sit_eating_cereal,overload)}
POWER_MOVES.update({"transform_"+name:partial(transform,form=name) for name in CA.FORMS})
MOVES.update(POWER_MOVES)
DUR.update({name:5. if name.startswith("transform_") else 2.4 for name in POWER_MOVES})
DUR.update(speed_run=1.3,flight=3.2,wall_climb=2.6,overload=2.6)


def _panel(c,x,y,w,h,col,edge="263343",r=0.01):
    I.rrect(c,x,y,w,h,r)
    I.fill_line(c,I.C(col),.005,I.C(edge))


def _rain(c,x,y,h,t):
    for i in range(46):
        u = (i*.731+t*.17)%2.6-1.3
        v = (i*.187+t*1.8)%1.55-1.45
        tline(c,[(x+u*h,y+v*h),(x+(u+.019)*h,y+(v+.064)*h)],I.C("d0edff"),.003*h,.59)


def kneel_phone(t,x,y,h,d=1):
    k = ease(seg(t,.16,1.04))
    p = _stance(d,None,(.13,-.17-.2*k),(.225,-.2-.21*k),
                kneel=True,root_y=.171,lean=d*(.26-.16*k+.017*math.sin(8*t)),
                look=(d*.45,.85),ankles={lab:mx(d,(a,-SOLE)) for lab,a in zip(labs(d),(-.132,-.094))})
    p.update(emo="sad",blink=ease(1-abs(t-1.31)*12))
    def road(c):
        c.save()
        c.translate(x,y)
        c.scale(h,h)
        _panel(c,-4,-.12,8,3,"34465a")
        for i in range(22):
            u = i*.291%2.41-1.2
            v = i*.13% .46-.076
            I.ell(c,u,v,.052+.01*math.sin(i+8*t),.008)
            c.set_source_rgba(.65,.84,.98,.45)
            c.set_line_width(.004)
            c.stroke()
        c.restore()
    def call(c,rigs):
        pts = list(rigs["BEN"]["hands"].values())
        a,b = lerp(*pts,.5)
        c.save()
        c.translate(a,b-.036*h)
        c.scale(h,h)
        _panel(c,-.06,-.091,.12,.156,"172332")
        _panel(c,-.05,-.079,.1,.132,"355479")
        FX._label(c,"DAD",-.033,-.041,.027)
        FX._label(c,"11 missed",-.044,-.012,.016)
        _panel(c,-.017,.009,.034,.018,"62d998",r=.007)
        c.restore()
        on_top(c,rigs,"BEN","lr")
        _rain(c,x,y,h,t)
    return _ben(x,y,h,p,under=[road],over=[call])


def bus_roof(t,x,y,h,d=1,draw_bus=True):
    """Four-point scramble. Alternating diagonal pairs lock to the roof."""
    from la_sets_city import school_bus
    cycle=t/.78
    bx=x+d*h*.46*cycle
    p=dict(travel=d*.46*cycle,motion_yaw=d*1.22,lean=d*1.37,face_roll=-d*1.16,face_yaw=d*.76,
           root_y=.167+.014*math.sin(2*math.tau*cycle),emo="scared",no_shadow=True,
           look=(d*.77,.61),ankles={},reach={})
    feet,hands={},{}
    for i,lab in enumerate(labs(d)):
        for arm in (True,False):
            u=(cycle+.5*(i+arm))%1
            swing=seg(u,.58,1)
            a=(.383 if arm else -.133)+.46*(.29-u+ease(swing))
            b=-(.034 if arm else SOLE)-(.067 if arm else .089)*math.sin(math.pi*swing)**2
            p["reach" if arm else "ankles"][lab]=mx(d,(a,b))
            if u<=.58:
                (hands if arm else feet)[lab]=(bx+d*h*a,y+b*h)
    p["stance"]=tuple(feet)
    def roof(c):
        if draw_bus:
            school_bus.draw(c,x+d*.68*h,y+3.25*h/1.76,h/1.76,d,
                            dict(kids=True,lights_on=True))
        _rain(c,bx,y,h,t)
    return _ben(bx,y,h,p,under=[roof],planted={"BEN":feet},grip={"BEN":hands})


def rosie_hook(t,x,y,h,d=1):
    """x at window centre, y at the cabin floor. A frame eye stands proud of the sill."""
    k = ease(seg(t,.19,1.43))
    latched = ease(seg(t,1.43,1.64))
    n,f = labs(d)
    p = _stance(d,None,(.128,-.454),(.185+.213*k,-.64+.22*k),
                lean=d*(.04+.46*k),look=(d*.65,.62))
    p.update(emo="smile" if latched else "scared")
    def window(c):
        c.save()
        c.translate(x,y)
        c.scale(d*h,h)
        _panel(c,-2,-1.24,4,2.3,"ffb825")
        for i in range(-2,3):
            u = -.35+i*.84
            _panel(c,u,-1.13,.787,.72,"283b4d")
            _panel(c,u+.023,-1.105,.74,.67,"344d60" if not i else "82acc8")
        c.restore()
    def clip(c,rigs):
        a,b = rigs["ROSIE"]["hands"][f]
        c.save()
        c.translate(x,y)
        c.scale(d*h,h)
        _panel(c,-2,-.433,4,1.4,"f8b72e")
        _panel(c,-2,-.452,4,.042,"283747")
        _panel(c,.433,-.467,.075,.22,"455369")
        for v in (-.43,-.345,-.283):
            I.ell(c,.47,v,.015,.015)
            I.fill_line(c,I.C("bfccd3"),.003,I.C("1a2839"))
        u,v = d*(a-x)/h,(b-y)/h
        for width,col in ((.022,"263242"),(.012,"bcc9d5")):
            c.move_to(u,v)
            c.curve_to(u-.35,v+.07,-.48,-.1-.29*latched,-1.9,-.13)
            c.set_line_width(width)
            c.set_source_rgb(*I.C(col))
            c.stroke()
        for width,col in ((.034,"493322"),(.021,"ff6e30")):
            c.move_to(u,v)
            c.line_to(u+.055,v+.034)
            c.arc(u+.066,v+.075,.041,-math.pi/2,math.pi*.92)
            c.set_line_width(width)
            c.set_source_rgb(*I.C(col))
            c.stroke()
        tline(c,[(u+.014,v+.084),(u+.014+.024*latched,v+.026)],I.C("e7f2ff"),.009)
        c.restore()
        on_top(c,rigs,"ROSIE","lr")
        _rain(c,x,y,h,t)
    return move([ch("ROSIE",x,y,p,h/CA.height("ROSIE"))],under=[window],over=[clip],
                grip={"ROSIE":{f:(x+d*(.185+.213*k)*h,y+(-.64+.22*k)*h)}})


def winch_pull(t,x,y,h,d=1):
    n,f = labs(d)
    k = ease(seg(t,.34,1.27))
    a = .73-1.46*k
    u,v = .31+.158*math.sin(a),-.418-.158*math.cos(a)
    p = _stance(d,None,(.196,-.42),(u,v),lean=d*(.19-.21*k),look=(d*.9,.45))
    p["emo"] = "smile" if k==1 else "focused"
    def winch(c):
        c.save()
        c.translate(x,y)
        c.scale(d*h,h)
        _panel(c,.169,-.42,.65,.418,"b84b28")
        _panel(c,.189,-.38,.605,.336,"303b50")
        _panel(c,.245,-.335,.483,.228,"617a89")
        for i in range(18):
            _panel(c,.26+.025*i,-.312,.022,.184,"b9c9d6",r=.006)
        for j in (-1,1):
            _panel(c,.48+.246*j,-.355,.033,.27,"fcaa20")
        for w,col in ((.032,"172133"),(.016,"e1e6eb")):
            c.move_to(.61,-.18)
            c.curve_to(.93,.06-.23*k,1.3,-.09-.16*k,2.3,-.36)
            c.set_line_width(w)
            c.set_source_rgb(*I.C(col))
            c.stroke()
        tline(c,[(.31,-.418),(u,v)],I.C("243747"),.028)
        I.ell(c,u,v,.049,.049)
        I.fill_line(c,I.C("e33821"),.006,I.C("493131"))
        c.restore()
    return move([ch("DAD",x,y,p,h/CA.height("DAD"))],under=[winch],
                grip={"DAD":{f:(x+d*u*h,y+v*h)}})


roof_plain = partial(sit_eating_cereal,wings=False)
invisible_spoon = partial(sit_eating_cereal,wings=False,bars=False,invisible=True)
bridge_hold = partial(stop_bus,bridge=True)
dad_hug = partial(hug,other="DAD")
RESCUE_MOVES = dict(phone_decline=partial(phone,action="decline"),
                    dad_answer=partial(phone,who="DAD",action="answer"),underwater_dog=underwater_dog,bridge_hold=bridge_hold,dad_hug=dad_hug,kneel_phone=kneel_phone,bus_roof=bus_roof,rosie_hook=rosie_hook,
                    winch_pull=winch_pull,roof_plain=roof_plain,invisible_spoon=invisible_spoon)
POWER_MOVES.update(RESCUE_MOVES)
MOVES.update(RESCUE_MOVES)
DUR.update({name:2.4 for name in RESCUE_MOVES})
