"""c01 COLD OPEN (isC1 2026-12-21) — the volcano wakes (aerial, impact), the climax beach (31 kids, one raft, the 90
board), every face turns to you; your eyes + the cyan landing arcs; INFINITE (impact frames); flash-forward to Ben City;
day forty's unsolvable problem (the rings glitch red); rewind whoosh → seasick on the ferry.
Fast by owner data (2026-12-21): a new image every ~2 s, the camera always moving, impact frames on the big beats.
The climax frame is is_kit_c1.climax_frame (c07_n1 calls it with the same camera: CLIMAX_CAM)."""
import math

import is_kit as KT
import is_kit_c1 as K1
import is_fx as F
import is_moves as M
import is_cast as K
import is_action as AX
import cast as CA
from is_kit import B, act, mv, seg, lerp, eout, sc_at, cue, since
from is_kit_c1 import CX, ease, clamp

VO, VOR, BR = "volcano", "volcano:red", "bencity"
CLIMAX_CAM = (1200, 690, .86)                      # the cold-open wide; c07_n1 reuses it
BENF = (1250, 1250)                                 # Ben front view (reverse angle) for the close-ups

INSERTS = set()
AIR = set()
# c01_rewind = the spin-back transition (camera rot + zoom-out under streaks and a blue wash): the spin makes the
# whole crowd slide on screen and swaps screen depth order; the crowd is not acting there.
WAIVE = {k: {"c01_rewind"} for k in ("SLIDE_NO_STEPS", "DEPTH_SCALE", "HEAD_EDGE", "EDGE_CUT")}
WAIVE["SLIDE_NO_STEPS"] = {"c01_rewind", "c01_cant"}   # c01_cant: the deliberate glitch jitter of Ben (3 px)
NO_NEAR = {"c01_sleep", "c01_eyes_genius", "c01_twice", "c01_iq_impact", "c01_cant", "c01_board", "c01_day40", "c01_arcs",
           "c01_raft", "c01_seasick", "c01_coconut"}

CUTS = [
    ("c01_n1", [B(CX, 1200, 675, .81, "c01_sleep", "wide"),
                B(VO, 1250, 260, 2.2, "c01_rumble", "medium"),
                B(VOR, 1250, 360, 1.25, "c01_erupt_impact", "wide"),
                B(CX, 1100, 560, 1.0, "c01_beach_look", "wide")], [("six", .3, -.1), ("it", .6, -.1), ("past", .82)]),
    ("c01_n2", [B(CX, 1200, 760, 1.15, "c01_kids_wide", "wide"),
                B(CX, 1650, 760, 1.9, "c01_raft", "full"),
                B(CX, 520, 860, 2.3, "c01_board", "medium"),
                B(CX, *CLIMAX_CAM, "c01_faces", "wide")], [("one", .3), ("ninety", .45), ("and", .65)]),
    ("c01_n3", [B(CX, BENF[0], 870, 3.1, "c01_eyes_genius", "close"),
                B(CX, 1250, 520, .95, "c01_arcs", "wide"),
                B(CX, BENF[0] + 20, 880, 2.6, "c01_twice", "close")], [("every", .2, -.1), ("you", .6, -.1)]),
    ("c01_n4", [B(CX, BENF[0], 880, 2.4, "c01_iq_impact", "close"),
                B(BR, 1200, 640, .9, "c01_city_flash", "wide"),
                B("camp", 1650, 840, 2.4, "c01_coconut", "medium")], [("in", .4, -.05), ("sticks", .75, -.1)]),
    ("c01_n5", [B(CX, 520, 860, 2.6, "c01_day40", "medium"),
                B(CX, BENF[0], 880, 2.8, "c01_cant", "close")], [("you", .3, -.1)]),
    ("c01_n6", [B(CX, 1200, 640, 1.0, "c01_rewind", "wide"),
                B("ferry_rail", 1060, 880, 2.3, "c01_seasick", "medium")], [("you're", .55, -.1)]),
]

K1.CAM.update({
    "c01_sleep": dict(z=(1., 1.045), y=(0, 12), curve="lin"),
    "c01_rumble": dict(z=(1., 1.15), curve="lin", shake=14),
    "c01_erupt_impact": dict(z=(1.05, .92), y=(0, 30), curve="whip"),
    "c01_beach_look": dict(z=(1., 1.08), x=(-80, 20), y=(80, 0), curve="ease"),
    "c01_kids_wide": dict(z=(1., 1.09), x=(-200, -150), curve="lin"),
    "c01_raft": dict(z=(1., 1.1), x=(-80, 40)),
    "c01_board": dict(z=(1., 1.18), y=(20, 0), curve="lin"),
    "c01_faces": dict(z=(1.18, 1.0), y=(60, 0), curve="whip"),
    "c01_eyes_genius": dict(z=(1., 1.16), curve="lin"),
    "c01_arcs": dict(z=(1., 1.08), x=(-100, 100), y=(-60, 0), curve="lin"),
    "c01_twice": dict(z=(1.08, 1.0), x=(30, -20)),
    "c01_iq_impact": dict(z=(1.25, 1.0), curve="whip"),
    "c01_city_flash": dict(z=(1.25, .95), curve="whip"),
    "c01_coconut": dict(z=(1., 1.12), x=(-60, 40), curve="lin"),
    "c01_day40": dict(z=(1., 1.25), curve="crash"),
    "c01_cant": dict(z=(1., 1.2), curve="lin"),
    "c01_rewind": dict(z=(1., .7), rot=(0, -.25), curve="lin"),
    "c01_seasick": dict(z=(1.1, 1.0), rot=(.03, -.03), curve="lin"),
})

# action grammar: (fraction or -seconds, power, kind)
AX.HITS.update({
    "c01_erupt_impact": [(-.22, 1.0, "rock")],
    "c01_eyes_genius": [(-.25, .6, "none")],
    "c01_iq_impact": [(-1.0, 1.0, "none")],
    "c01_city_flash": [(-.12, .7, "none")],
    "c01_cant": [(-1.15, .8, "glass")],
    "c01_faces": [(-.35, .5, "none")],
})
AX.THUMPS.update({"c01_board": [.15], "c01_day40": [.2, .62]})


def move(cam, shot, u):
    return K1.move(cam, shot, u, ("c01_",))


def overlay(c, shot, u, t, camera):
    a = shot.action
    if a == "c01_rewind":
        p = u / shot.duration
        KT.screen_lines(c, t, .35 + .6 * p, 70, seed=5)
        c.set_source_rgba(.55, .82, 1., .85 * seg(p, .55, 1.)); c.paint()
    elif a == "c01_seasick":
        q = 1 - seg(u, 0, .35)
        if q > 0:
            c.set_source_rgba(.55, .82, 1., .85 * q); c.paint()
    elif a == "c01_erupt_impact" and 0 <= u < 1.2:
        KT.screen_lines(c, t, .3 * (1 - u / 1.2), 30, seed=9, vertical=True)


# ------------------------------------------------------------------ helpers
def ben_front(k, emo="focused", g=1., look=(0., .1), over=None, x=None, fl=None):
    x = BENF[0] if x is None else x
    fl = BENF[1] if fl is None else fl
    p = M.idle(k.t, 1, "BEN", emo)
    p["look"] = look
    p["motion_yaw"] = .12
    if over:
        p.update(over)
    return act(k, "BEN", x, fl, p, sc_at(CX, fl), genius=g)


def red_bg_fx(k, t=None):
    F.volcano(k.c, *K1.CX_CRATER, k.t if t is None else t, .62)
    F.ash(k.c, k.t, 200)


def turn_time(k, word="every"):
    return k.t - k.lu + cue(k, word)


# ------------------------------------------------------------------ c01_n1
def c01_sleep(k):
    """Flash forward to the calculation before cutting back to the crater."""
    p = M.point(k.t, high=True, emo="focused")
    p["reach"][M.lead(1)[0]] = (.39, -.81 - .11 * math.sin(3 * k.u))
    K1.climax_frame(k, predict=True, ben_pose=p, ben_view="front")
    K1.formula(k, "IQ = ∞", 895, 585, 92, t0=-1, rise=15)


def c01_rumble(k):
    """close on the sleeping crater: pebbles hop, a crack glows, the camera trembles harder (anticipation)."""
    cx, cy = IS_CRATER
    q = seg(k.u, 0, k.dur)
    F.smoke(k.c, cx, cy, k.t, 30 + 20 * q, 240, q > .6)
    KT.halo(k.c, cx, cy + 12, 60 + 140 * q, 25 + 50 * q, "ff5020", .25 + .7 * q)
    for j in range(8):
        hop = abs(math.sin(k.t * (17 + j) + j)) * 14 * q
        KT.oval(k.c, cx - 140 + j * 40, cy + 60 + 8 * (j % 3) - hop, 6, 5, "5a4a44", 1.)


def c01_erupt_impact(k):
    """THE STRIKE: the crater blows (anime impact frames on the hit), lava runs both flanks, rocks fly."""
    cx, cy = IS_CRATER
    age = KT.hit_age(k)
    n = KT.impact_n(k)
    if n:
        KT.impact(k, lambda: F.volcano(k.c, cx, cy, k.t, 1.4), n, (cx, cy))
        return
    F.volcano(k.c, cx, cy, k.t, 1. + .4 * eout(seg(age, 0, .6)))
    fr = eout(seg(age, 0, 2.5))
    F.lava(k.c, [(cx, cy + 10), (1180, 300), (1080, 450), (1000, 620), (900, 820)], k.t, fr, 34)
    F.lava(k.c, [(cx, cy + 10), (1330, 290), (1420, 430), (1520, 600), (1640, 800)], k.t, fr * .9, 30)
    for j in range(5):
        F.bomb(k.c, (cx, cy), (cx + (j - 2) * 420, 900 + 40 * (j % 2)), 300 + 50 * j, age * 1.3 - j * .15, 1.6,
               predict=False, r=14)
    F.ash(k.c, k.t, int(300 * seg(age, 0, 1.)))
    KT.burst(k, cx, cy, 500)
    if age < .5:
        KT.speed(k, cx, cy, 1 - age / .5, 200)


def c01_beach_look(k):
    """low and wide on the climax beach: 31 kids, backs to us, staring up at the eruption; the raft at the water."""
    K1.climax_frame(k, turn_t=math.inf, g=.0, ben=False, count_t=0.)


# ------------------------------------------------------------------ c01_n2
def c01_kids_wide(k):
    K1.climax_frame(k, turn_t=math.inf, g=.0, ben=False, count_t=0.)


def c01_raft(k):
    """one raft at the waterline (static plate prop), Kai checking its lashings, rocks hissing into the sea."""
    K1.climax_frame(k, turn_t=math.inf, g=0., ben=False, only={"KAI", "TANK"}, count_t=0.)


def c01_board(k):
    """the carved board: 90 … 89 … — every tick a heartbeat bump."""
    red_bg_fx(k)
    K1.climax_frame(k, turn_t=math.inf, g=0., ben=False, bombs=False, only={"MIA"},
                    count_t=max(0., k.lu - cue(k, "ninety")))


def c01_faces(k):
    """THE climax frame: on 'every' all 31 faces whip round to you (staggered), Ben's genius rings flare."""
    tt = turn_time(k, "every")
    g = .4 + .6 * eout(seg(k.t - tt, 0, .5))
    K1.climax_frame(k, turn_t=tt, g=g, count_t=1.5 + k.u)
    if 0 <= k.t - tt < .4:
        KT.speed(k, K1.CX_BEN[0], 880, 1 - (k.t - tt) / .4, 330)


# ------------------------------------------------------------------ c01_n3
def c01_eyes_genius(k):
    """close on your face (reverse angle): the genius rings switch ON with a click (pulse + burst)."""
    red_bg_fx(k)
    age = KT.hit_age(k)
    g = eout(seg(age, 0, .3)) if age >= 0 else 0.
    r = ben_front(k, "focused", g, look=(.25, -.4))
    hx, hy, R = r["head"]
    KT.pulse(k, hx, hy, R * 3, age)
    KT.burst(k, hx, hy - R, 3 * R, kind="spark")
    for j, (s, dx, dy) in enumerate((("v₀ = 41 m/s", -2.6, -1.2), ("θ = 52°", 2.3, -.9), ("t = 3.1 s", 2.4, .6))):
        K1.formula(k, s, hx + dx * R, hy + dy * R, .38 * R, t0=.35 + .25 * j)


def c01_arcs(k):
    """wide: every burning rock flying, each with its cyan predicted arc and landing ring — none on the raft."""
    K1.climax_frame(k, turn_t=None, g=1., ben=True, predict=True, count_t=4 + k.u)


def c01_twice(k):
    """you, calm, a little bored: '×2' checks itself off next to your head."""
    red_bg_fx(k)
    r = ben_front(k, "smile", 1., look=(.6, -.1))
    hx, hy, R = r["head"]
    K1.formula(k, "✓ ✓", hx + 2.4 * R, hy - .6 * R, .55 * R, t0=cue(k, "twice"))


# ------------------------------------------------------------------ c01_n4
def c01_iq_impact(k):
    """INFINITE: two anime impact frames on the word (black world + white burst, then red), then the face hard-lit
    with the rings at full."""
    n = KT.impact_n(k)
    if n:
        KT.impact(k, lambda: ben_front(k, "focused", 1., look=(0, 0)), n, (BENF[0], 880))
        return
    red_bg_fx(k)
    r = ben_front(k, "focused", 1., look=(0., 0.))
    hx, hy, R = r["head"]
    age = KT.hit_age(k)
    KT.pulse(k, hx, hy, R * 4, age, dur=.8)
    K1.formula(k, "IQ = ∞", hx - 2.5 * R, hy - 1.2 * R, .6 * R, t0=cue(k, "infinite") + .1)


def c01_city_flash(k):
    """flash-forward: Ben City from the beach — crash zoom out of a white flash, the kids cheering below the screen."""
    age = KT.hit_age(k)
    K1.flash(k, age + .05, .3)
    for j, (x, y) in enumerate(((620, 1180), (820, 1210), (1500, 1160), (1700, 1200), (1900, 1170), (2080, 1220),
                                (380, 1230))):
        p = K1.cheer_pose(k, CA.extra(j + 2), 1 if x < 1200 else -1, j)
        KT.extra(k, j + 2, x, y, p, sc_at("bencity", y))
    p = M.crown_pose(k.t, 1, "BEN")
    mv(k, "crown", "BEN", 1180, 1150, 1, sc_at("bencity", 1150), genius=.6)


def c01_coconut(k):
    """sticks + coconuts at camp, the cyan blueprint of a bamboo house drawing itself over them."""
    c = k.c
    x0, y0 = 1650, 940
    q = eout(seg(k.u, 0, k.dur * .8))
    pts = [(x0 - 160, y0 + 10), (x0 - 160, y0 - 110), (x0, y0 - 210), (x0 + 160, y0 - 110), (x0 + 160, y0 + 10)]
    n = max(2, int(2 + q * (len(pts) - 2) + .999))
    K1.glow_arc(c, pts[:n], a=.9, w=4)
    if q > .5:
        K1.glow_arc(c, [(x0 - 160, y0 - 110), (x0 + 160, y0 - 110)], a=(q - .5) * 2, w=3)
        K1.glow_arc(c, [(x0 - 45, y0 + 10), (x0 - 45, y0 - 65), (x0 + 45, y0 - 65), (x0 + 45, y0 + 10)], a=(q - .5) * 2, w=3)
    K1.formula(k, "12 sticks + 4 coconuts = 1 house", x0, y0 - 245, 26, rise=4, t0=k.lu - k.u + .2)


# ------------------------------------------------------------------ c01_n5
def c01_day40(k):
    """the board again — the number drops fast (89, 88 …), the heartbeat louder: crash zoom on it."""
    red_bg_fx(k)
    K1.climax_frame(k, turn_t=None, g=0., ben=False, bombs=False, only={"MIA"}, count_t=8 + 6 * k.u)


def c01_cant(k):
    """'the one problem you can't solve': your rings glitch, crack and drop red (shatter on 'can't'), the face drops."""
    red_bg_fx(k)
    age = KT.hit_age(k)
    g = 1. if age < 0 else max(0., 1 - age * 1.6)
    emo = "focused" if age < 0 else "shock"
    jit = (3 * math.sin(k.t * 90), 2 * math.cos(k.t * 77)) if age < 0 and k.u > .3 else (0, 0)
    r = ben_front(k, emo, g, look=(0., .3), x=BENF[0] + jit[0])
    hx, hy, R = r["head"]
    KT.burst(k, hx, hy - 1.6 * R, 3 * R)
    if age >= 0:
        K1.formula(k, "ERROR", hx + 2.2 * R, hy - 1.0 * R, .5 * R, t0=k.lu - age)


# ------------------------------------------------------------------ c01_n6
def c01_rewind(k):
    """rewind whoosh: everything spins back (the overlay carries the streaks + the wash to blue)."""
    K1.climax_frame(k, turn_t=None, g=1., count_t=20.)


def c01_seasick(k):
    """40 days earlier: you on the ferry rail, green-faced, sweating, the sea rolling (camera rolls with it)."""
    mk = KT.S.marks("ferry_rail")
    x, fl = 1000, mk["stand"]["rail_c"][1]
    p = M.idle(k.t, 1, "BEN", "sad")
    p["fx"] = {"sweat"}
    p["look"] = (.7, .4)
    p["lean"] = .08 + .03 * math.sin(k.t * 2.2)
    a, b = M.lead(1)
    p["reach"] = {a: (.12, -.47)}                          # near hand flat on the queasy belly
    act(k, "BEN", x, fl, p, sc_at("ferry_rail", fl))


IS_CRATER = KT.S.marks(VOR)["props"]["crater"]

ACT = {n: f for n, f in globals().items() if n.startswith("c01_") and callable(f)}
