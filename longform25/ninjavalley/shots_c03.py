"""c03 THE VALLEY — 1,000 years of training. The most beautiful part of the film: every valley shot has parallax
(far / mid / near planes), falling petals, warm god rays and a camera that keeps moving. Ben's body grows by year
(nv_kit.BEN looks y1 … y1000), the robe from the dojo on."""
import math
import random

import cairo

import nv_kit as KT
from nv_kit import (A, I, CA, MQ, MV, B, act, ben, hb, H, idle, talk, walking, seg, ease, eout, lerp,
                    box, oval, poly, line, label, halo, gradient)

VW, WF, LK, FS, BM, DJ, MT = "valley_wide", "waterfall", "lake", "floating_steps", "bamboo", "dojo_hut", "mountain_top"
VWN, GN = "valley_wide:night", "garden_gate:night"
VALLEY = {VW, WF, LK, FS, BM, MT, VWN}

HANA_S = .97                                  # Hana scale at a ~430 px mark (marks' hs / 443)

CUTS = [
    ("c03_n1", [B(GN, 1472, 860, 2.0, "gate_step_through", "medium"),
                B(VW, 640, 820, 1.3, "valley_reveal", "wide"),
                B(FS, 900, 760, .95, "steps_reveal", "wide")], [("a valley", .33), ("and stone", .68)]),
    ("c03_n2", [B(VW, 900, 840, 1.0, "valley_walk", "wide"),
                B(VW, 1030, 940, 1.9, "hana_broom", "medium")], [("she doesn't", .55)]),
    ("c03_h1", [B(VW, 960, 930, 1.85, "hana_late", "medium", True)], None),
    ("c03_n3", [B(VW, 950, 900, 1.55, "hana_intro", "full")], None),
    ("c03_h2", [B(VW, 1060, 960, 2.5, "hana_rule", "close", True)], None),
    ("c03_n3b", [B(DJ, 900, 800, 1.5, "robe_handover", "medium"),
                 B(DJ, 560, 560, 1.45, "robe_wall", "medium"),
                 B(DJ, 1200, 675, .85, "only_student", "wide")], [("a hundred", .38), ("ben is", .74)]),
    ("c03_n4", [B(FS, 520, 900, 1.25, "steps_fail", "full"),
                B(WF, 1250, 880, 1.6, "falls_in_pond", "full"),
                B(WF, 1200, 840, 1.1, "falls_in_pond_x3", "full")], [("he falls", .40), ("four", .72)]),
    ("c03_n5", [B(VW, 820, 900, 1.9, "petal_catch", "medium"),
                B(VW, 1080, 920, 2.4, "hana_nod", "close"),
                B(VW, 900, 860, 1.2, "best_day", "full")], [("hana nods", .45), ("best day", .76)]),
    ("c03_n6", [B(DJ, 1200, 675, 1.0, "seed_story", "close"),
                B(BM, 1200, 860, 1.6, "bamboo_plant", "medium")], [("as it grows", .55)]),
    ("c03_n7", [B(BM, 1150, 820, 1.25, "bamboo_jump", "full"),
                B(BM, 1200, 760, 1.05, "bamboo_grow", "full"),
                B(VW, 1900, 640, 1.0, "bamboo_forest_jump", "wide")], [("some bamboo", .3), ("by year fifty", .62)]),
    ("c03_n8", [B(LK, 1100, 880, 1.15, "water_run", "full"),
                B(LK, 620, 880, 1.9, "sock_check", "medium")], [("his socks", .6)]),
    ("c03_n8b", [B(MT, 1150, 840, 1.25, "boulder_lift", "full"),
                 B(MT, 430, 880, 2.3, "hoodie_branch", "close")], [("his old", .28)]),
    ("c03_n9", [B(WF, 1200, 760, 1.2, "waterfall_split", "full"),
                B(WF, 1200, 640, .9, "split_minute", "wide")], [("it stays", .5)]),
    ("c03_n10", [B(VW, 830, 1000, 1.9, "hair_long", "medium"),
                 B(VW, 850, 980, 1.8, "hair_cut", "medium"),
                 B(VW, 880, 940, 1.7, "hair_sweep", "medium")], [("hana cuts", .3), ("now he knows", .6)]),
    ("c03_n11", [B(VWN, 820, 980, 1.6, "meditate", "medium"),
                 B(DJ, 1200, 675, 1.0, "memory_blur", "close"),
                 B(DJ, 1200, 675, 1.0, "bead_glow", "close")], [("ben tries", .22), ("only the bead", .68)]),
    ("c03_n12", [B(VW, 860, 880, 1.6, "hair_grown", "full"),
                 B(VW, 600, 840, 1.25, "gate_points", "full")], [("then she", .55)]),
    ("c03_h3", [B(DJ, 1000, 820, 1.6, "sash_tie", "medium", True)], None),
    ("c03_h4", [B(VWN, 680, 860, 1.35, "gate_farewell", "full", True)], None),
]


def hana(k, x, floor, pose, scale=HANA_S, **kw):
    return act(k, "HANA", x, floor, pose, scale, **kw)


def sweep_pose(k, d=1, emo="neutral", amp=1.):
    s = math.sin(k.t * 2.4)
    n, f = ("r", "l") if d > 0 else ("l", "r")
    return A.merge(idle(k, d, emo), motion_yaw=.35 * d, look=(.5 * d, .7), lean=.04 * d,
                   reach={n: (d * (.30 + .08 * s * amp), -.42), f: (d * (.20 + .08 * s * amp), -.62)},
                   broom=n, broom_ang=(.55 + .15 * s * amp) * d)


# ------------------------------------------------------------------ c03_n1
def gate_step_through(k):
    """Ben (Day 0, back view) pushes the plank gate and steps into the pink light; white-out."""
    c, p = k.c, k.p
    import shots_c01 as C01
    C01.gate_glow(c, k.t, 1.2 + seg(p, .4, 1))
    # v2 (placement): he walks INTO the opening (depth: y 1040 → the sill 964, scale by depth, horizon ~868) instead of
    # sideways past it — v1 slid right onto the gate's right post. Fades into the light at the sill.
    x, w_ = KT.walk_to(k, hb("day0") * .62, 1472, 1, .45, t_stop=k.dur * .85)
    q = I.clamp((x - 1300) / (1472 - 1300))
    y = lerp(1040, 964, q)
    sc = .78 * (y - 868) / (1040 - 868)
    a = 1 - seg(p, .82, .98)
    if a < 1:
        c.push_group()
    ben(k, "day0", x, y, A.merge(walking(k, 1, .45, "shock") if w_ else idle(k, 1, "shock"), face=0.,
                                 reach={"r": (.25, -.62)}), sc, view="back")
    if a < 1:
        c.pop_group_to_source(); c.paint_with_alpha(a)
        halo(c, 1472, 880, 160, 170, "ffd6e8", .6 * math.sin(math.pi * seg(p, .78, 1)))


def valley_reveal(k):
    """Ben steps out of the stone gate into the valley (back view, tiny on the left); the camera cranes out and
    pans right across the lake, the waterfall and the floating steps."""
    KT.parallax(k)
    p = k.p
    sc = .95
    h = hb("day0") * sc
    x = KT.walk_from(k, h, 380, 1, .45, t1=k.dur * .6)
    pose = walking(k, 1, .45, "shock") if p < .6 else idle(k, 1, "shock")
    ben(k, "day0", x, 1176, A.merge(pose, face=0., look=(.3, -.3)), sc, view="back")


def steps_reveal(k):
    KT.parallax(k)


# ------------------------------------------------------------------ c03_n2 / h1 / n3 / h2 Hana on her rock (valley)
WF_FLOOR = 1196                            # waterfall set: banks
VF = 1182                                  # valley_wide floor around the ledge
ROCK = (1090, 1104)                        # Hana's sitting rock: centre x, seat top
BEN_STOP = 780


def hana_rock(c):
    import nv_sets as V
    V.rock(c, ROCK[0], VF, 190, 86, random.Random(4), moss=.6)


def hana_sit(k, pose, x=ROCK[0]):
    hana_rock(k.c)
    MQ.seat(k.c, x - 70, x + 70, ROCK[1], "rock")
    return hana(k, x, VF, A.merge(pose, sit=True), .97)


def hana_sit_sweep(k, emo="neutral", speak=False):
    s = math.sin(k.t * 2.0)
    base = talk(k, -1, emo, .3) if speak else idle(k, -1, emo)
    return hana_sit(k, A.merge(base, motion_yaw=-.35, look=(-.6, 0), reach={"l": (-.34 - .06 * s, -.30)},
                               broom="l", broom_ang=-.9 - .15 * s))


def valley_walk(k):
    """Ben walks from the gate along the lake shore; on a mossy rock ahead sits a tiny old woman, sweeping."""
    KT.parallax(k)
    hana_sit_sweep(k)
    h = hb("day0") * .97
    x, w_ = KT.walk_to(k, h, BEN_STOP - 120, 1, .6)
    k.fg()                                   # he has just stepped OUT of the stone gate: gate pillars behind him
    ben(k, "day0", x, VF, A.merge(walking(k, 1, .6, "shock"), look=(.6, -.2)), .97)


def hana_broom(k):
    KT.parallax(k)
    hana_sit_sweep(k, "neutral")
    h = hb("day0") * .97
    x, w_ = KT.walk_to(k, h, BEN_STOP, 1, .5)
    k.fg()
    ben(k, "day0", x, VF, A.merge(walking(k, 1, .5, "shock") if w_ else idle(k, 1, "shock"), look=(.7, .1)), .97)


def hana_late(k):
    KT.parallax(k)
    hana_sit_sweep(k, "confident", speak=True)
    ben(k, "day0", BEN_STOP, VF, A.merge(idle(k, 1, "shock"), look=(.7, .1)), .97)


def hana_intro(k):
    """Hana slides off the rock and stands; Ben bows — too low, too fast."""
    p = k.p
    KT.parallax(k)
    if p < .3:
        hana_sit_sweep(k, "neutral")
    else:
        hana_rock(k.c)
        hana(k, ROCK[0] - 50, VF, A.merge(idle(k, -1, "neutral"), motion_yaw=-.3, look=(-.7, -.2),
                                           reach={"l": (-.25, -.50)}, broom="l", broom_ang=-.12))
    bow = ease(seg(p, .45, .6)) * (1 - ease(seg(p, .85, 1)))
    ben(k, "day0", BEN_STOP, VF, A.merge(idle(k, 1, "blush"), motion_yaw=.45, lean=.30 * bow, look=(.5, .6 * bow)), .97)


def hana_rule(k):
    """Close: Hana raises one finger. 'Train for strength. Never fight for pride.'"""
    KT.parallax(k)
    hana_rock(k.c)
    hana(k, ROCK[0] - 50, VF, A.merge(talk(k, -1, "neutral", .25), motion_yaw=-.3, look=(-.6, -.3),
                                        reach={"l": (-.36, -.86 + .02 * math.sin(k.t * 3)), "r": (-.18, -.50)},
                                        broom="r", broom_ang=-.15, hands={"l": "point"}))
    ben(k, "day0", BEN_STOP, VF, A.merge(idle(k, 1, "neutral"), look=(.7, .1)), .97)


# ------------------------------------------------------------------ c03_n3b dojo
DF = 1190


def folded_robe(c, x, y, s=1.):
    box(c, x - 90 * s, y - 34 * s, 180 * s, 50 * s, "f7d5de", 10 * s)
    line(c, ((x - 70 * s, y - 20 * s), (x + 30 * s, y - 20 * s)), "e8b4c4", 4 * s)
    poly(c, ((x + 10 * s, y - 34 * s), (x + 50 * s, y - 34 * s), (x + 30 * s, y)), "f0c2d0")


def robe_handover(k):
    c, p = k.c, k.p
    give = .5
    hx_ = 700
    rig = hana(k, hx_, DF, A.merge(idle(k, 1, "neutral"), motion_yaw=.4, look=(.7, -.4),
                                    reach={"r": (.40 if p < give else .30, -.55), "l": (.30, -.55)} if p < give + .1 else {}),
               1.0)
    bx = 1060
    take = p > give
    brig = ben(k, "day0", bx, DF, A.merge(idle(k, -1, "shock" if not take else "happy"), motion_yaw=-.45, look=(-.7, .3),
                                          reach={"l": (-.30, -.55), "r": (-.24, -.52)} if take else {}))
    if not take:
        hr, hl = rig["hands"]["r"], rig["hands"]["l"]
        folded_robe(c, (hr[0] + hl[0]) / 2 + 20, (hr[1] + hl[1]) / 2 + 8)
    else:
        hl, hr = brig["hands"]["l"], brig["hands"]["r"]
        folded_robe(c, (hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2 + 8)
        MQ.prop(c, "robe", hl, held_by=("BEN", "l"))


def robe_wall(k):
    """Slow pan along the wall: a hundred pale-pink robes on pegs, gently swaying."""
    KT.sparkle_motes(k.c, k.t, 26, 7, (100, 200, 1500, 700), (1, .95, .85), .6)


def only_student(k):
    """Wide: the big empty dojo; Ben alone in his new robe in the middle; Hana sweeps by the door."""
    ben(k, "y1", 1000, DF, A.merge(idle(k, 1, "neutral"), look=(-.4, -.3)))
    hx = 1600 + 40 * math.sin(k.t * .6)
    hana(k, hx, DF, sweep_pose(k, -1), 1.0)


# ------------------------------------------------------------------ c03_n4 year one
STEPS = [(330, 1162), (620, 1064), (900, 968), (1180, 874)]


def steps_fail(k):
    """Ben (year 1) crouches on step 1 and leaps for step 2 — too short: his feet find only air below its lip,
    his arms windmill and he drops into the clouds."""
    c, p = k.c, k.p
    KT.parallax(k)
    sc = .86
    h = hb("y1") * sc
    x0, y0 = STEPS[0][0] - 20, STEPS[0][1]
    u = k.u * .9
    t_miss = 1.0
    m = MV.bamboo_jump(min(u, t_miss), x0, y0, h, d=1, stage=1, dist=.95, apex=.42)
    m["under"] = []
    if u > t_miss:
        q = u - t_miss
        fall = 900 * q * q + 120 * q
        for e in m["cast"]:
            e["y"] += fall
            e["pose"] = dict(e["pose"], emo="shock", _mq_air=True, arms_back=True,
                             reach={"l": (.12 + .16 * math.sin(k.t * 20), -.95), "r": (.38, -.92 - .1 * math.sin(k.t * 20))})
        m["air"] = {"BEN"}
    KT.play_move(k, m, "y1")


def falls_in_pond(k):
    """Year 1: Ben wobbles on the flat stone in front of the waterfall and tips backwards into the pool."""
    c = k.c
    KT.parallax(k)
    sc = .9
    h = hb("y1") * sc
    x, y = 1200, 1046
    m = MV.falls_in_pond(k.u, x, y, h, d=1, stage=1)
    wl = y + .18 * h
    m = dict(m)
    m["under"] = []
    m["over"] = []
    KT.play_move(k, m, "y1")
    KT.cover_with_set(c, k.shot.stage, x - 3 * h, wl, x + 3 * h, wl + 1.3 * h, .88, "comp")
    _splash_only(c, k.u, x - .5 * h, wl, h)


def _splash_only(c, u, sx, wl, h, t_in=1.25):
    if u > t_in - .05:
        MV._splash(c, sx, wl, h * 1.6, u - t_in, seed=3)
        for j in range(3):
            age = (u - t_in - .3 - j * .25)
            if 0 < age < 1.2:
                I.ell(c, sx, wl + .01 * h, (.08 + .3 * age) * h, (.02 + .07 * age) * h)
                c.set_source_rgba(1, 1, 1, .6 * (1 - age / 1.2)); c.set_line_width(.006 * h); c.stroke()


def tally(c, x, y, n, s=1.):
    box(c, x - 150 * s, y - 110 * s, 300 * s, 220 * s, "b98d56", 10 * s)
    box(c, x - 136 * s, y - 96 * s, 272 * s, 192 * s, "d8b27e", 8 * s)
    for g in range(min(n // 5 + 1, 8)):
        cnt = 5 if g < n // 5 else n % 5
        gx = x - 120 * s + (g % 4) * 66 * s
        gy = y - 70 * s + (g // 4) * 90 * s
        for j in range(min(cnt, 4)):
            line(c, ((gx + j * 12 * s, gy), (gx + j * 12 * s, gy + 60 * s)), "4a2e1a", 5 * s)
        if cnt == 5:
            line(c, ((gx - 6 * s, gy + 50 * s), (gx + 46 * s, gy + 10 * s)), "4a2e1a", 5 * s)


def falls_in_pond_x3(k):
    """The same stone, again and again: three splashes; Hana on the bank adds tally marks to a board (…397)."""
    c, p = k.c, k.p
    KT.parallax(k)
    sc = .9
    h = hb("y1") * sc
    x, y = 1200, 1046
    wl = y + .18 * h
    per = k.dur / 3
    u = k.u % per
    m = MV.falls_in_pond(u * 2.4 / per + .2, x, y, h, d=1 if int(k.u / per) % 2 == 0 else -1, stage=1)
    m["under"] = []; m["over"] = []
    KT.play_move(k, m, "y1")
    KT.cover_with_set(c, k.shot.stage, x - 3 * h, wl, x + 3 * h, wl + 1.3 * h, .88, "comp")
    d = 1 if int(k.u / per) % 2 == 0 else -1
    _splash_only(c, u * 2.4 / per + .2, x - d * .5 * h, wl, h)
    rig = hana(k, 1990, WF_FLOOR + 40, A.merge(idle(k, -1, "neutral"), motion_yaw=-.3, look=(-.7, 0),  # v2: on the bank
                                           reach={"l": (-.30, -.55), "r": (-.22, -.60)}), 1.0)
    hr = rig["hands"]["l"]
    tally(c, hr[0] - 60, hr[1] - 40, 12 + int(p * 9), .8)


# ------------------------------------------------------------------ c03_n5 year ten
LEDGE = (790, 1182)


def petal_catch(k):
    KT.parallax(k)
    sc = .99
    h = hb("y10") * sc
    m = MV.petal_catch(k.u + .2, LEDGE[0], LEDGE[1], h, d=1, stage=2)
    KT.play_move(k, m, "y10")
    hana(k, 1180, LEDGE[1] - 4, A.merge(idle(k, -1, "neutral"), look=(-.7, 0), reach={"l": (-.25, -.48)},
                                        broom="l", broom_ang=-.15), .97)


def hana_nod(k):
    KT.parallax(k)
    nod = ease(seg(k.p, .35, .5)) * (1 - ease(seg(k.p, .5, .7)))
    hana(k, 1180, LEDGE[1] - 4, A.merge(idle(k, -1, "neutral"), look=(-.7, .2 + .6 * nod), lean=-.05 * nod,
                                        reach={"l": (-.25, -.48)}, broom="l", broom_ang=-.15,
                                        blink=1. if .4 < k.p < .48 else 0., noblink=True), .97)


def best_day(k):
    """Ben bounces with joy, the petal held up high; the valley behind."""
    KT.parallax(k)
    hop = abs(math.sin(k.t * 5)) * .06
    ben(k, "y10", LEDGE[0] + 60, LEDGE[1], A.merge(A.fist_pump(k.t, 1), emo="happy", root_y=-hop, _mq_air=hop > .01), .99)
    hana(k, 1180, LEDGE[1] - 4, A.merge(idle(k, -1, "neutral"), look=(-.7, 0), reach={"l": (-.25, -.48)},
                                        broom="l", broom_ang=-.15), .97)


# ------------------------------------------------------------------ c03_n6 old stories
def seed_story(k):
    """Insert: an old paper scroll unrolls — ink pictures: a seed, a sprout with a boy jumping it, a tall stalk with a
    man jumping it."""
    c, t, p = k.c, k.t, k.p
    gradient(c, 0, 0, 2400, 1350, "5a3a2c", "3a241a")
    w = 1700 * ease(seg(p, 0, .35)) + 60
    x0 = 1200 - w / 2
    box(c, x0, 330, w, 700, "f3e3c4", 12)
    c.save(); c.rectangle(x0, 330, w, 700); c.clip()
    for j in range(40):
        rnd = random.Random(j)
        oval(c, x0 + rnd.uniform(0, w), 330 + rnd.uniform(0, 700), 30, 8, "ecd8b4")
    ink = "3a2a24"
    gx = (620, 1200, 1780)
    for i, x in enumerate(gx):
        ground = 880
        line(c, ((x - 180, ground), (x + 180, ground)), ink, 6)
        stalk = (20, 120, 330)[i]
        if i == 0:
            oval(c, x, ground - 10, 18, 12, ink)
        else:
            line(c, ((x, ground), (x, ground - stalk)), "5a7a3a", 10)
            for j in range(stalk // 70):
                line(c, ((x, ground - 40 - j * 70), (x + 40, ground - 70 - j * 70)), "5a7a3a", 6)
        if i > 0:                                        # a little ink figure jumping over it
            jy = ground - stalk - 90 - 30 * math.sin(t * 4 + i)
            oval(c, x, jy - 70, 30, 30, ink)
            line(c, ((x, jy - 40), (x, jy + 20)), ink, 8)
            line(c, ((x, jy + 20), (x - 40, jy + 60)), ink, 8)
            line(c, ((x, jy + 20), (x + 40, jy + 50)), ink, 8)
            line(c, ((x, jy - 20), (x - 50, jy - 50)), ink, 8)
            line(c, ((x, jy - 20), (x + 50, jy - 50)), ink, 8)
    c.restore()
    for ex in (x0, x0 + w):
        box(c, ex - 26, 300, 52, 760, "8a5a34", 20)


SHOOT = (1200, 1128)
BF = 1150


def bamboo_plant(k):
    """Ben (year 10) kneels in the clearing and pushes a seed into the soil; Hana watches with the broom."""
    c, p = k.c, k.p
    KT.parallax(k)
    push = ease(seg(p, .3, .6))
    rig = ben(k, "y10", SHOOT[0] - 150, BF, A.merge(A.kneel(1, "focused"), look=(.5, .9),
                                                    reach={"r": (.34, -.04 - .06 * (1 - push))}), .95)
    sx, sy = SHOOT
    if p > .6:
        line(c, ((sx, sy), (sx, sy - 30 * seg(p, .6, 1))), "6aa84a", 7)
    hana(k, 1560, BF, A.merge(idle(k, -1, "neutral"), look=(-.7, .5), reach={"l": (-.25, -.48)}, broom="l",
                              broom_ang=-.15), .95)


def bamboo_jump(k):
    KT.parallax(k)
    sc = .95
    h = hb("y50") * sc
    x = SHOOT[0] - .5 * h
    m = MV.bamboo_jump(k.u % 2.0, x, BF, h, d=1, stage=3)
    _shoot(k.c, SHOOT[0], BF, h * .30)
    KT.play_move(k, m, "y50", drop_under=True)


def _shoot(c, x, y, ht):
    """The bamboo shoot in its ring of stones, height ht."""
    for j in range(int(ht // 40) + 1):
        y0 = y - j * 40
        y1 = max(y - ht, y0 - 40)
        if y1 >= y0:
            break
        box(c, x - 9, y1, 18, y0 - y1, "7cbf4a", 4)
        line(c, ((x - 10, y1), (x + 10, y1)), "4f8a2e", 4)
    for j in range(int(ht // 90)):
        yy = y - 60 - j * 90
        line(c, ((x, yy), (x + 44, yy - 30)), "5aa83a", 6)
        line(c, ((x, yy - 20), (x - 40, yy - 46)), "5aa83a", 6)


def bamboo_grow(k):
    """Time-lapse: the shoot climbs, Ben (growing stage 2 → 3) jumps it again and again; sun and shadows race."""
    c, p = k.c, k.p
    KT.parallax(k)
    sc = .95
    stage_look = "y10" if p < .5 else "y50"
    h = hb(stage_look) * sc
    ht = h * (.3 + 1.4 * p)
    _shoot(c, SHOOT[0], BF, ht)
    m = MV.bamboo_jump((k.u * 1.6) % 2.0, SHOOT[0] - .5 * h, BF, h, d=1 if int(k.u * 1.6 / 2) % 2 == 0 else -1,
                       stage=2 if p < .5 else 3, apex=.62 + .9 * p)
    if int(k.u * 1.6 / 2) % 2 == 1:
        m = MV.bamboo_jump((k.u * 1.6) % 2.0, SHOOT[0] + .5 * h, BF, h, d=-1, stage=2 if p < .5 else 3, apex=.62 + .9 * p)
    KT.play_move(k, m, stage_look, drop_under=True)
    flick = .5 + .5 * math.sin(k.t * 9)
    c.save(); c.set_source_rgba(.1, .1, .3, .10 * flick); c.paint(); c.restore()


def bamboo_forest_jump(k):
    """Year 50: Ben sails over the whole bamboo grove in one leap — a small figure against the sky."""
    KT.parallax(k)
    p = k.p
    q = ease(seg(p, .08, .92))
    sc = lerp(.75, .30, eout(I.clamp(q * 1.3)))                              # v2: he lands on the FAR cliff top → small there (house scale)
    x = 1640 + 500 * q
    y = lerp(1176, 530, q) - 420 * math.sin(math.pi * q)
    k.fg()                                              # over the bamboo (he sails above the grove)
    ben(k, "y50", x, y, A.merge(idle(k, 1, "happy"), motion_yaw=.6, root_y=.12, _mq_air=True,
                                reach={"l": (-.30, -.95), "r": (.40, -.85)}, elbow={"l": -1, "r": 1}), sc)


# ------------------------------------------------------------------ c03_n8 lake
def water_run(k):
    KT.parallax(k)
    sc = .95
    h = hb("y200") * sc
    m = MV.water_run(k.u, 420, 1140, h, d=1, stage=4, speed=1.3)   # v2: head clear of the blossom
    KT.play_move(k, m, "y200", drop_under=True)


def sock_check(k):
    """On the pier: Ben lifts a foot, pats the sock — dry. A proud grin at Hana's broom on the shore."""
    KT.parallax(k)
    sc = .95
    lift = ease(seg(k.p, .2, .45))
    # v2: on the pier deck (v1 stood on the open water at x 840 = FEET_OFF_FLOOR)
    ben(k, "y200", 470, 1140, A.merge(idle(k, 1, "happy"), motion_yaw=.5, look=(.4, .8 * lift),
                                     ankles={"r": (.14, -.0385 - .22 * lift), "l": (-.06, -.0385)},
                                     reach={"r": (.20, -.25 - .1 * lift)}), sc)


# ------------------------------------------------------------------ c03_n8b mountain
MF = 1140


def boulder(c, x, y, w, ht):
    pts = [(x - w * .5, y), (x - w * .52, y - ht * .5), (x - w * .3, y - ht), (x + w * .25, y - ht * .95),
           (x + w * .5, y - ht * .45), (x + w * .45, y)]
    poly(c, pts, "a39dbd")
    poly(c, [(x - w * .3, y - ht), (x + w * .25, y - ht * .95), (x + w * .1, y - ht * .78), (x - w * .2, y - ht * .82)], "f4f6fb")


def boulder_lift(k):
    """Year 300: Ben (stage 4) lifts a boulder over his head and holds it; snow dust falls off it."""
    c, p = k.c, k.p
    KT.parallax(k)
    sc = .97
    h = hb("y300") * sc
    x = 1150
    up = ease(seg(p, .15, .55))
    shake = 3 * math.sin(k.t * 30) * up
    pose = A.merge(idle(k, 1, "focused"), motion_yaw=.0, root_y=.06 * (1 - up),
                   reach={"l": (-.24, -.30 - .85 * up), "r": (.24, -.30 - .85 * up)}, elbow={"l": -1, "r": 1})
    rig = ben(k, "y300", x, MF, pose, sc)
    hl, hr = rig["hands"]["l"], rig["hands"]["r"]
    bx = (hl[0] + hr[0]) / 2 + shake
    by = min(hl[1], hr[1]) + 10
    boulder(c, bx, by, .62 * h, .42 * h)
    MQ.prop(c, "boulder", hl, held_by=("BEN", "l"))
    if up > .2:
        KT.world_petals(c, k.t, bx - 100, by, bx + 100, MF, n=0)
        for j in range(12):
            rnd = random.Random(j)
            yy = by + ((k.t * 120 + rnd.uniform(0, 300)) % (MF - by))
            oval(c, bx + rnd.uniform(-.3, .3) * h, yy, 4, 4, "ffffff")


def hoodie_branch(k):
    """Close: the old blue hoodie hanging on the pine branch — tiny now; Ben's big hand reaches in, it doesn't fit."""
    c, p = k.c, k.p
    KT.parallax(k)
    h = hb("y300") * .97
    bx = 575
    reach = ((362 - bx) / h, (948 - MF) / h + .01 * math.sin(k.t * 2))
    ben(k, "y300", bx, MF, A.merge(idle(k, -1, "sad"), motion_yaw=-.5, look=(-.7, -.2), reach={"l": reach}), .97)


# ------------------------------------------------------------------ c03_n9 waterfall split
WFX = 1200


def split_gap(c, t, k_split, top=140, bottom=980, cx=WFX, w=160):
    """Split the set's waterfall: a V gap of wet rock opens from the bottom up; foam edges."""
    if k_split <= 0:
        return
    hw = w * k_split
    c.save()
    c.new_path()
    c.move_to(cx - hw * .25, top); c.line_to(cx + hw * .25, top)
    c.line_to(cx + hw, bottom); c.line_to(cx - hw, bottom); c.close_path()
    g = cairo.LinearGradient(0, top, 0, bottom)
    g.add_color_stop_rgb(0, *I.C("8f86a8")); g.add_color_stop_rgb(1, *I.C("6a6286"))
    c.set_source(g); c.fill()
    for j in range(9):                                    # wet stripes on the rock
        yy = top + (bottom - top) * j / 9
        line(c, ((cx - hw * .2, yy), (cx + hw * .15, yy + 30)), "7a7298", 3)
    for sd in (-1, 1):                                    # foam edges
        for j in range(16):
            yy = top + (bottom - top) * j / 15
            ww = hw * (.25 + .75 * j / 15)
            oval(c, cx + sd * ww, yy, 10 + 6 * math.sin(t * 8 + j), 16, "ffffff")
    c.restore()


def waterfall_split(k):
    """Year 500: Ben (back view) on the stone in front of the fall raises his hand and chops down: the waterfall
    splits in two from top to bottom and stays open."""
    c, p = k.c, k.p
    KT.parallax(k)
    chop = ease(seg(p, .35, .45))
    split_gap(c, k.t, eout(seg(p, .42, .75)))
    sc = .9
    raise_ = ease(seg(p, .1, .35))
    hand_y = -.62 - .5 * raise_ + .55 * chop
    ben(k, "y500", WFX, 1046, A.merge(idle(k, 1, "focused"), face=0., root_y=.04 * chop,
                                      reach={"r": (.22 - .1 * chop, hand_y), "l": (-.25, -.40)}, elbow={"r": 1}),
        sc, view="back")
    if .42 < p < .7:
        halo(c, WFX, 600, 260, 500, "ffffff", .4 * (1 - seg(p, .42, .7)))


def split_minute(k):
    """Wide: the fall stays split; Hana turns her little sand-timer; a minute of open rock."""
    c, p = k.c, k.p
    KT.parallax(k)
    split_gap(c, k.t, 1. - ease(seg(p, .9, 1)))
    ben(k, "y500", WFX, 1046, A.merge(idle(k, -1, "confident"), crossed=True, motion_yaw=-.2), .9)
    rig = hana(k, 300, WF_FLOOR, A.merge(idle(k, 1, "shock"), motion_yaw=.3, look=(.7, -.4),
                                          reach={"r": (.28, -.62)}), 1.0)
    hx, hy = rig["hands"]["r"]
    sand = seg(p, 0, 1)
    box(c, hx - 18, hy - 70, 36, 8, "8a5a34", 3); box(c, hx - 18, hy + 4, 36, 8, "8a5a34", 3)
    poly(c, ((hx - 14, hy - 62), (hx + 14, hy - 62), (hx, hy - 32), (hx + 14, hy + 4), (hx - 14, hy + 4), (hx, hy - 32)), "e8f2fa")
    poly(c, ((hx - 10 * (1 - sand), hy - 58 + 22 * sand), (hx + 10 * (1 - sand), hy - 58 + 22 * sand), (hx, hy - 34)), "e6c27a")
    poly(c, ((hx - 12, hy + 2), (hx + 12, hy + 2), (hx, hy + 2 - 26 * sand)), "e6c27a")


# ------------------------------------------------------------------ c03_n10 hair
VF = 1182


def hair_long(k):
    """Ben (year 500) meditating under a tree, hair down to his waist, petals stuck in it."""
    KT.parallax(k)
    m = MV.meditate(k.u, 820, VF, hb("y500") * .99, d=1, stage=5)
    KT.play_move(k, m, "y500", pose_add={"mane": .48})


def scissors(c, x, y, s, k):
    a = .35 * k
    for sd in (-1, 1):
        c.save(); c.translate(x, y); c.rotate(sd * a)
        line(c, ((0, 0), (70 * s, 0)), "c9ccd3", 9 * s)
        c.new_path(); c.arc(-14 * s, sd * 10 * s, 11 * s, 0, math.tau); c.set_source_rgb(*I.C("d6243a")); c.set_line_width(5 * s); c.stroke()
        c.restore()


def hair_cut(k):
    """Spring: Ben sits cross-legged; Hana stands behind him and snips; long locks drop onto the grass."""
    c, p = k.c, k.p
    KT.parallax(k)
    mane = .48 * (1 - .8 * ease(seg(p, .1, .8)))
    bx = 900
    h = hb("y500") * .99
    hx, hy = bx, VF - .57 * h                     # head centre of the meditate pose (root_y .30)
    R = .14 * h
    hsx = bx - .40 * h
    hs = 327 * .97
    snip = .5 + .5 * math.sin(k.t * 20)
    tgt = (hx - R * .75, hy - R * .85 + .03 * h * math.sin(k.t * 3))
    rig = hana(k, hsx, VF, A.merge(idle(k, 1, "focused"), motion_yaw=.45, look=(.8, -.2),
                                   reach={"r": ((tgt[0] - hsx) / hs, (tgt[1] - VF) / hs),
                                          "l": ((tgt[0] - 30 - hsx) / hs, (tgt[1] + 60 - VF) / hs)}))
    m = MV.meditate(k.u, bx, VF, h, d=1, stage=5)
    KT.play_move(k, m, "y500", pose_add={"mane": mane, "blink": 1.})
    scissors(c, tgt[0] - 10, tgt[1], .9, snip)
    rnd = random.Random(3)
    for j in range(int(14 * seg(p, .1, 1))):              # locks on the grass
        _lock(c, bx - 170 + rnd.uniform(-60, 90), VF - 4, rnd.uniform(-.5, .5))


def _lock(c, x, y, ang, s=1.):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.new_path(); c.move_to(-40 * s, 0); c.curve_to(-20 * s, -18 * s, 10 * s, 14 * s, 40 * s, -4 * s)
    c.set_source_rgb(*I.C("583727")); c.set_line_width(9 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()


def hair_sweep(k):
    """...and Hana sweeps the pile of hair away with the broom. That's what the broom is for."""
    c, p = k.c, k.p
    KT.parallax(k)
    ben(k, "y500", 1060, VF, A.merge(idle(k, -1, "smile"), look=(-.7, .5)), .99)
    hx = 760 + 90 * ease(p)
    hana(k, hx, VF, sweep_pose(k, 1), .97)
    rnd = random.Random(3)
    for j in range(14):
        lx = hx + 120 + rnd.uniform(-40, 90) + 40 * math.sin(k.t * 2.4)
        _lock(c, lx, VF - 4 - rnd.uniform(0, 10), rnd.uniform(-.5, .5))


# ------------------------------------------------------------------ c03_n11 year 900
def meditate(k):
    KT.parallax(k)
    m = MV.meditate(k.u, 820, VF, hb("y900") * .99, d=1, stage=5)
    KT.play_move(k, m, "y900")


def memory_blur(k):
    """Ben's memory of home: the breakfast kitchen, soft and blurred; the family's faces fade to blank."""
    c, t, p = k.c, k.t, k.p
    gradient(c, 0, 0, 2400, 1350, "20243a", "121426")
    rx, ry, rw, rh = 360, 210, 1680, 945
    c.save(); I.ell(c, 1200, 680, rw / 2, rh / 2); c.clip()
    KT.set_picture(c, "kitchen", rx, ry, rw, rh, (300, 200, 1800, 1012))
    fade = ease(seg(p, .2, .9))
    for j, (who, x) in enumerate((("MOM", 1500), ("ROSIE", 850))):
        ch = CA.CAST[who]
        I.draw_char(c, ch, x + 20 * math.sin(t * 1.3 + j), 1100, 330, {"emo": "smile", "face": .2 * (1 - 2 * j) + .15 * math.sin(t + j),
                                                                       "blink": 1. if fade > .5 else 0., "bob": -6 * abs(math.sin(t * 2 + j))}, t)
    c.set_source_rgba(.95, .9, .95, .55 * fade); c.paint()
    c.restore()
    for j in range(5):
        c.save(); c.set_line_width(14 - j * 2); c.set_source_rgba(1, .8, .9, .25)
        I.ell(c, 1200, 680, rw / 2 + j * 12, rh / 2 + j * 12); c.stroke(); c.restore()


def bead_glow(k):
    """Insert: the bead R on the red string glows softly in the dark."""
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "1a1d33", "0f1122")
    halo(c, 1220, 760, 420, 420, "ff8ab0", .25 + .1 * math.sin(t * 2))
    import shots_c02 as C02
    C02.wrist(c, 1100, 700, -.08 + .02 * math.sin(t * .8), "f6c6d6", bead="R")


# ------------------------------------------------------------------ c03_n12 year 1000
def hair_grown(k):
    """Year 1000: Hana forgot — Ben's beard reaches his knees, hair down his back; she looks him up and down."""
    KT.parallax(k)
    ben(k, "y1000", 960, VF, A.merge(idle(k, -1, "confident"), look=(-.6, .2)), .99)
    up = .5 + .5 * math.sin(k.t * 1.3)
    hana(k, 690, VF, A.merge(idle(k, 1, "shock"), motion_yaw=.35, look=(.6, -.8 + .9 * up),
                             reach={"l": (.12, -.50)}, broom="l", broom_ang=.15), .97)


def gate_points(k):
    """Hana points with the broom at the stone gate (left); Ben turns to look."""
    KT.parallax(k)
    ben(k, "y1000", 1000, VF, A.merge(idle(k, -1, "neutral"), motion_yaw=-.5, look=(-.8, -.1)), .99)
    hana(k, 720, VF, A.merge(idle(k, -1, "neutral"), motion_yaw=-.5, look=(-.7, -.2),
                             reach={"l": (-.44, -.70)}, hands={"l": "point"}), .97)


def sash_tie(k):
    """In the dojo: Ben holds his arms out; Hana stands on a crate and ties the gold sash (a tiny embroidered dragon)."""
    c, p = k.c, k.p
    bx = 1080
    rig = ben(k, "y1000", bx, DF, A.merge(idle(k, -1, "blush"), motion_yaw=-.2, look=(-.5, .6),
                                          reach={"l": (-.44, -.66), "r": (.44, -.66)}, elbow={"l": -1, "r": 1}))
    box(c, 800, DF - 70, 170, 70, "a9774b", 6)                 # the crate
    hip = rig["hip"]
    hs = 327 * .97
    pull = .5 + .5 * math.sin(k.t * 3)
    hxs = 890
    hana(k, hxs, DF - 70, A.merge(talk(k, 1, "smile", .3), motion_yaw=.45, look=(.6, -.3),
                                  reach={"r": ((hip[0] - 30 - hxs) / hs, (hip[1] - 10 - (DF - 70)) / hs + .02 * pull),
                                         "l": ((hip[0] - 70 - hxs) / hs, (hip[1] + 4 - (DF - 70)) / hs)}))
    box(c, hip[0] - 34, hip[1] - 22, 46, 34, "e8b84a", 6)       # the knot + embroidered dragon patch
    poly(c, ((hip[0] - 22, hip[1] - 6), (hip[0] - 6, hip[1] - 16), (hip[0], hip[1] + 2)), "b8322a")


def gate_farewell(k):
    """Night, valley: the stone gate glows; Hana by it, broom in hand; Ben (year 1000) in front of the gate."""
    c = k.c
    KT.parallax(k)
    halo(c, 380, 1000, 300, 360, "ff6fb8", .45)
    ben(k, "y1000", 880, 1176, A.merge(idle(k, -1, "sad"), motion_yaw=-.45, look=(-.7, -.1)), .97)
    hana(k, 640, 1176, A.merge(talk(k, 1, "neutral", .3), motion_yaw=.4, look=(.7, -.4),
                               reach={"l": (.10, -.50)}, broom="l", broom_ang=.12), .97)


ACT = dict(gate_step_through=gate_step_through, valley_reveal=valley_reveal, steps_reveal=steps_reveal,
           valley_walk=valley_walk, hana_broom=hana_broom, hana_late=hana_late, hana_intro=hana_intro,
           hana_rule=hana_rule, robe_handover=robe_handover, robe_wall=robe_wall, only_student=only_student,
           steps_fail=steps_fail, falls_in_pond=falls_in_pond, falls_in_pond_x3=falls_in_pond_x3,
           petal_catch=petal_catch, hana_nod=hana_nod, best_day=best_day, seed_story=seed_story,
           bamboo_plant=bamboo_plant, bamboo_jump=bamboo_jump, bamboo_grow=bamboo_grow,
           bamboo_forest_jump=bamboo_forest_jump, water_run=water_run, sock_check=sock_check,
           boulder_lift=boulder_lift, hoodie_branch=hoodie_branch, waterfall_split=waterfall_split,
           split_minute=split_minute, hair_long=hair_long, hair_cut=hair_cut, hair_sweep=hair_sweep,
           meditate=meditate, memory_blur=memory_blur, bead_glow=bead_glow, hair_grown=hair_grown,
           gate_points=gate_points, sash_tie=sash_tie, gate_farewell=gate_farewell)


def overlay(c, shot, u, t, camera):
    st = shot.stage
    if shot.action == "gate_step_through":
        c.save(); c.set_source_rgba(1, .96, .98, ease(seg(u / shot.duration, .72, 1))); c.paint(); c.restore()
    if shot.action == "valley_reveal":
        c.save(); c.set_source_rgba(1, .96, .98, 1 - ease(seg(u, 0, .5))); c.paint(); c.restore()
    if st in VALLEY:
        night = st.endswith(":night")
        if not night and st != MT:
            KT.god_rays(c, t, 1500, -120, 7, a=.09)
        KT.petals_screen(c, t, camera, 40 if shot.size in ("wide", "full") else 26, night=night)
    if st == DJ and shot.action in ("robe_handover", "only_student", "sash_tie"):
        KT.sparkle_motes(c, t, 22, 5, (900, 100, 900, 900), (1, .95, .8), .55)
    if st == MT:
        KT.snow_screen(c, t, camera, 40, alpha=.7)


def move(cam, shot, u):
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    e = ease(p)
    if a == "valley_reveal":                             # crane out + pan right over the lake to the steps
        cam = dict(cam); cam["z"] = lerp(1.35, .86, e); cam["cx"] = lerp(620, 1250, e); cam["cy"] = lerp(860, 690, e)
    if a == "steps_reveal":
        cam = dict(cam); cam["cx"] = lerp(820, 1580, e); cam["cy"] = lerp(820, 620, e)
    if a == "valley_walk":
        cam = dict(cam); cam["z"] = lerp(.95, 1.1, e); cam["cx"] = lerp(760, 960, e)
    if a == "robe_wall":
        cam = dict(cam); cam["cx"] = lerp(520, 1300, e)
    if a == "water_run":                                 # follow the runner
        h = KT.hb("y200") * .95
        t0 = shot.start / KT.FPS
        g = I.run(u, 1.3, facing=1)["travel"]
        cam = dict(cam); cam["cx"] = 300 + h * abs(g) + 200
    if a == "bamboo_forest_jump":
        cam = dict(cam); cam["cx"] = lerp(1550, 2000, e); cam["cy"] = lerp(820, 480, e)
    if a == "split_minute":
        cam = dict(cam); cam["z"] = lerp(.86, .95, e)
    if a == "gate_step_through":
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .5 * ease(seg(p, .4, 1)))
    if a in ("hoodie_branch", "bead_glow", "memory_blur", "hana_nod"):
        cam = dict(cam); cam["z"] *= 1 + .08 * e
    if a == "seed_story":
        cam = dict(cam); cam["cx"] = lerp(900, 1500, e)
    return cam

