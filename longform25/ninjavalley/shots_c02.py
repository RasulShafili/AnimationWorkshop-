"""c02 THE NIGHT BEFORE — ordinary Ben (Day 0, blue hoodie): last in the egg-and-spoon race, the pickle jar, the locker
in front of Maya, his birthday + the red string bracelets (R for him, B for Rosie), the gate glowing at midnight,
Omar refuses on the phone, Ben goes alone."""
import math
import random

import cairo

import nv_kit as KT
from nv_kit import (A, I, CA, MQ, B, act, ben, hb, H, idle, talk, walking, seg, ease, eout, lerp,
                    box, oval, poly, line, label, halo, gradient)

F = 1120
MS, TR, K, HW, KN, BN, GN = "main_street", "running_track", "kitchen", "school_hallway", "kitchen:night", "bedroom:night", "garden_gate:night"
TF = 1135                                   # track floor

CUTS = [
    ("c02_n1", [B(MS, 1000, 760, 1.2, "normal_walk", "full"),
                B(MS, 1300, 760, 1.6, "wave_back_gag", "medium")], [("maybe", .62)]),
    ("c02_n2", [B(TR, 900, 900, 1.0, "egg_race", "wide"),
                B(TR, 1800, 980, 1.6, "egg_rolls", "medium")], [("even", .45)]),
    ("c02_n3", [B(K, 1450, 760, 1.9, "jar_strain", "medium"),
                B(K, 1270, 760, 1.45, "jar_pop", "medium")], [("rosie", .38)]),
    ("c02_r1", [B(K, 1200, 750, 1.6, "rosie_welcome", "medium", True)], None),
    ("c02_n4", [B(HW, 900, 760, 1.05, "maya_hall", "full"),
                B(HW, 1450, 760, 1.3, "locker_bonk", "full")], [("ben says", .45)]),
    ("c02_y1", [B(HW, 1050, 760, 1.8, "maya_okay", "medium", True)], None),
    ("c02_b1", [B(HW, 1560, 720, 1.9, "ben_locker", "medium", True)], None),
    ("c02_o1", [B(HW, 1500, 740, 1.6, "omar_sorry", "medium", True)], None),
    ("c02_n5", [B(KN, 1190, 760, 1.15, "birthday_cake", "full"),
                B(K, 1200, 675, 1.0, "bracelet_tie", "close"),
                B(K, 1200, 675, 1.0, "bracelet_match", "close")], [("rosie ties", .3), ("hers", .72)]),
    ("c02_r2", [B(KN, 950, 740, 1.9, "rosie_never_forget", "medium", True)], None),
    ("c02_n6", [B(KN, 1420, 720, 2.1, "ben_promise", "medium")], None),
    ("c02_n7", [B(BN, 760, 730, 1.25, "midnight_window", "full"),
                B(GN, 1350, 760, 1.05, "gate_glows_window", "wide")], [("the old gate", .4)]),
    ("c02_n8", [B(BN, 700, 660, 2.3, "window_face", "close"),
                B(GN, 1420, 1000, 2.0, "petals_snow", "close")], [("and cherry", .45)]),
    ("c02_o2", [B(K, 1200, 675, 1.0, "omar_phone", "close", True)], None),
    ("c02_n9", [B(GN, 900, 800, 1.15, "ben_sneaks_out", "full")], None),
]


def day0(k, x, floor, pose, scale=1., **kw):
    return ben(k, "day0", x, floor, pose, scale, **kw)


def wave_pose(k, d, emo="smile", amp=1.):
    n = "r" if d > 0 else "l"
    return A.merge(idle(k, d, emo), motion_yaw=.35 * d, look=(.6 * d, -.1),
                   reach={n: (d * (.30 + .05 * amp * math.sin(k.t * 9)), -.92)}, elbow={n: d})


def phone(c, hand, s=1., ang=-.2, glow=True):
    hx, hy = hand
    c.save(); c.translate(hx, hy - 18 * s); c.rotate(ang)
    box(c, -18 * s, -34 * s, 36 * s, 66 * s, "2a2d36", 7 * s)
    if glow:
        box(c, -14 * s, -29 * s, 28 * s, 52 * s, "9fd4ff", 4 * s)
    c.restore()


# ------------------------------------------------------------------ c02_n1 main street
def normal_walk(k):
    h = hb("day0")
    for j, (x0, d, sp) in enumerate(((1800, -1, .7), (2100, -1, .8))):   # passers-by on the far side of the pavement
        hx = KT.walk_from(k, CA.M(1.72) * .86, x0, d, sp)
        pose = A.merge(walking(k, d, sp), reach={"r": (.14, -.84)} if not j else {"r": (-.16, -.78)})  # phone / cup
        rig = KT.extra(k, j + 2, hx, F - 115, pose, .86)
        px, py = rig["hands"]["r"]
        if not j:
            box(k.c, px - 12, py - 30, 24, 40, "2b2f38", 5)
            box(k.c, px - 9, py - 27, 18, 33, "8fc3ef", 3)
        else:                                             # a paper coffee cup
            box(k.c, px - 14, py - 40, 28, 44, "f3e3c4", 6)
            box(k.c, px - 15, py - 44, 30, 8, "6a4a30", 3)
    import nv_real as R                                   # v2: the fir tubs stand in FRONT of the far pavement
    for tx, tsc in R.FIR_TUBS:
        R.fir_tub(k.c, tx, tsc)
    x, _ = KT.walk_to(k, h, 1150, 1, .8, t_stop=k.dur + .01)
    day0(k, x, F, A.merge(walking(k, 1, .8, "neutral"), slouch=.9))


def wave_back_gag(k):
    """A girl waves; Ben waves back — she was waving at someone behind him; he turns it into a hair scratch."""
    c, p = k.c, k.p
    x_ben = 1150
    if p < .55:
        pose = wave_pose(k, 1, "happy")
    else:
        pose = A.merge(idle(k, 1, "blush"), motion_yaw=.3, look=(.4, -.2),
                       reach={"r": (.16, -.98 + .02 * math.sin(k.t * 12))}, elbow={"r": 1})
    day0(k, x_ben, F, pose)
    KT.extra(k, 5, 1560, F, A.merge(idle(k, -1, "happy"), motion_yaw=-.3,
                                       reach={"l": (-.30 + .05 * math.sin(k.t * 9), -.92)}, elbow={"l": -1}))
    xf = KT.walk_from(k, CA.M(1.72), 380, 1, 1.0)
    KT.extra(k, 0, xf, F - 30, A.merge(walking(k, 1, 1.0, "happy"), reach={"r": (.30, -.92)}), .97)


# ------------------------------------------------------------------ c02_n2 egg-and-spoon
def spoon_egg(c, hand, d, egg=True, s=1.):
    hx, hy = hand
    tip = (hx + d * 70 * s, hy - 6 * s)
    line(c, ((hx, hy), tip), "c9ccd3", 7 * s)
    oval(c, tip[0], tip[1], 16 * s, 8 * s, "c9ccd3")
    if egg:
        oval(c, tip[0], tip[1] - 14 * s, 13 * s, 17 * s, "fbf6ea")


def runner(k, who, x, floor, scale, speed, egg=True, i=0, emo="happy"):
    d = 1
    pose = A.merge(walking(k, d, speed, emo, run=True))
    if who == "BEN":
        pose = A.merge(pose, reach={"r": (.28, -.55)})
        rig = day0(k, x, floor, A.merge(pose, emo=emo), scale)
    else:
        pose = A.merge(pose, reach={"r": (.28, -.55)})
        rig = KT.extra(k, i, x, floor, pose, scale)
    spoon_egg(k.c, rig["hands"]["r"], d, egg, scale)
    return rig


def egg_race(k):
    hs = .81
    h = hb("day0") * hs
    xb = KT.walk_from(k, h, 250, 1, .55, run=True)
    for j, (dx, fl, sc, sp) in enumerate(((560, 1085, .76, .85), (380, 1110, .78, .8), (720, 1060, .74, .9))):
        hx = KT.walk_from(k, CA.M(1.72) * sc, 250 + dx, 1, sp, run=True)
        runner(k, "X", hx, fl, sc, sp, True, j + 1)
    runner(k, "BEN", xb, TF, hs, .55, True, emo="angry")


def egg_rolls(k):
    """Near the finish: the egg falls off Ben's spoon, rolls ahead of him and crosses the line first."""
    c, p = k.c, k.p
    hs = .81
    h = hb("day0") * hs
    xb = KT.walk_from(k, h, 1350, 1, .5, run=True)
    rig = runner(k, "BEN", xb, TF, hs, .5, egg=p < .2, emo="shock" if p > .25 else "angry")
    if p >= .2:
        q = seg(p, .2, 1)
        hx, hy = rig["hands"]["r"]
        ex = 1400 + 900 * q
        ey = TF - 14 if q > .08 else lerp(hy - 20, TF - 14, q / .08)
        c.save(); c.translate(ex, ey); c.rotate(q * 30)
        oval(c, 0, 0, 12, 15, "fbf6ea"); c.restore()
        MQ.prop(c, "egg", (ex, ey), static=False)
    if p > .85:
        KT.sparkle_motes(c, k.t, 10, 2, (2000, 900, 200, 200), (1, .9, .4), 1)


# ------------------------------------------------------------------ c02_n3 pickle jar
BX = 1500


def jar(c, x, y, s=1., lid_off=0.):
    box(c, x - 34 * s, y - 40 * s, 68 * s, 92 * s, "bcd9a0", 12 * s)
    for j in range(3):
        oval(c, x - 14 * s + j * 14 * s, y + 5 * s + (j % 2) * 18 * s, 9 * s, 22 * s, "6f9a46")
    box(c, x - 36 * s, y - 58 * s - lid_off, 72 * s, 22 * s, "d6b24a", 5 * s)


def jar_strain(k):
    c, t = k.c, k.t
    sh = 4 * math.sin(t * 40)
    pose = A.merge(idle(k, -1, "angry"), motion_yaw=-.5, look=(-.3, .3), lean=-.03,
                   reach={"l": (-.26, -.56), "r": (-.20, -.50)})
    rig = day0(k, BX, F, pose)
    jx = (rig["hands"]["l"][0] + rig["hands"]["r"][0]) / 2 + sh
    jy = (rig["hands"]["l"][1] + rig["hands"]["r"][1]) / 2
    jar(c, jx, jy, 1.)
    MQ.prop(c, "jar", (jx, jy), held_by=("BEN", "l"))
    for j in range(3):                                   # strain marks
        line(c, ((rig["head"][0] + 70 + j * 16, rig["head"][1] - 60 - j * 10), (rig["head"][0] + 90 + j * 16, rig["head"][1] - 80 - j * 10)), "e04848", 5)


def jar_pop(k):
    """Rosie walks in texting, takes the jar with one hand, pops it with her thumb, eyes on the phone."""
    c, p = k.c, k.p
    hr = H("ROSIE")
    take, pop = .35, .55
    xr, walking_ = KT.walk_to(k, hr, BX - 330, 1, .8, t_stop=k.dur * take)
    rp = walking(k, 1, .8, "neutral") if walking_ else idle(k, 1, "neutral")
    rp = A.merge(rp, look=(.2, .9), reach={"l": (.15, -.55), "r": (.30, -.58) if p > take - .05 else (.12, -.40)})
    rig_r = act(k, "ROSIE", xr, F, rp)
    phone(c, rig_r["hands"]["l"], 1.)
    MQ.prop(c, "phone", rig_r["hands"]["l"], held_by=("ROSIE", "l"))
    bp = A.merge(idle(k, -1, "angry" if p < take else "shock"), motion_yaw=-.5, look=(-.6, .2),
                 reach={"l": (-.26, -.56), "r": (-.20, -.50)} if p < take else {"l": (-.18, -.46)})
    rig_b = day0(k, BX, F, bp)
    bx = (rig_b["hands"]["l"][0] + rig_b["hands"]["r"][0]) / 2
    by = (rig_b["hands"]["l"][1] + rig_b["hands"]["r"][1]) / 2
    hx, hy = rig_r["hands"]["r"]
    R = rig_r["head"][2]
    rx, ry = hx + .25 * R, hy - .55 * R                       # jar centre in Rosie's hand (hand on its lower side)
    m = ease(seg(p, take - .05, take + .03))                  # hand-over: the jar slides from Ben's hands to hers
    lid = 30 * eout(seg(p, pop, pop + .1))
    jar(c, lerp(bx, rx, m), lerp(by, ry, m), 1., lid)
    if m > .5:
        oval(c, hx, hy, .2 * R, .2 * R, "16161b")              # her fingers over the glass
        oval(c, hx - .05 * R, hy - .06 * R, .07 * R, .05 * R, "3a3a44")
        MQ.prop(c, "jar", (hx, hy), held_by=("ROSIE", "r"))
    if pop < p < pop + .15:
        KT.sparkle_motes(c, k.t, 8, 3, (rx - 60, ry - 140, 140, 90), (1, 1, .8), 1)


def rosie_welcome(k):
    c = k.c
    rig_r = act(k, "ROSIE", BX - 330, F, A.merge(talk(k, 1, "smile", .3), motion_yaw=.4, look=(.3, .9),
                                                  reach={"l": (.15, -.55), "r": (.34, -.56)}))
    phone(c, rig_r["hands"]["l"])
    hx, hy = rig_r["hands"]["r"]
    jar(c, hx + 12, hy + 10, 1., 0)
    oval(c, hx + 90, F - 200, 36, 10, "d6b24a")                # the lid on the table
    day0(k, BX, F, A.merge(idle(k, -1, "blush"), motion_yaw=-.45, look=(-.6, .1), reach={"l": (-.30, -.56)}))


# ------------------------------------------------------------------ c02_n4 hallway
DOOR_X = 1640                                   # an open locker door sticking out into the hallway (back lane)
BACK = 1040


def locker_door(c, k, bonk=0.):
    x, y0 = DOOR_X, 610
    w = 26 + 6 * bonk * math.sin(k.t * 50)
    poly(c, ((x, y0), (x + 110, y0 + 40), (x + 110, BACK + 20), (x, BACK - 8)), "35a7a6")
    for j in range(5):
        line(c, ((x + 20, y0 + 70 + j * 18), (x + 90, y0 + 96 + j * 18)), "2a8786", 3)
    box(c, x - 6, y0, 12, BACK - 8 - y0, "2c8a89", 3)


def maya(k, x, floor, pose, scale=1.):
    return act(k, "MAYA", x, floor, pose, scale)


def maya_hall(k):
    """Maya walks in with her black-belt bag; Ben, by the lockers with Omar, sees her and waves."""
    hb_ = hb("day0") * .94
    act(k, "OMAR", 960, BACK, idle(k, 1, "neutral"), scale=.94)
    day0(k, 1200, BACK, wave_pose(k, -1, "blush") if k.p > .45 else idle(k, -1, "blush"), .94)
    hm = H("MAYA")
    xm, w_ = KT.walk_to(k, hm, 820, 1, .75)
    maya(k, xm, F, A.merge(walking(k, 1, .75, "neutral") if w_ else idle(k, 1, "neutral"), reach={"l": (.12, -.56)}))


def locker_bonk(k):
    """Ben waves at Maya and keeps walking — straight into the open locker door. BONK, stars."""
    c, p = k.c, k.p
    hit = .48
    sc = .94
    h = hb("day0") * sc
    locker_door(c, k, 0)
    act(k, "OMAR", 960, BACK, A.merge(idle(k, 1, "shock" if p > hit else "neutral"), look=(.8, 0)), scale=sc)
    if p < hit:
        xb, _ = KT.walk_to(k, h, DOOR_X - .16 * h, 1, 1.15, t_stop=k.dur * hit)
        pose = A.merge(walking(k, 1, 1.15, "blush"), face_yaw=-.8,
                       reach={"l": (-.30 + .05 * math.sin(k.t * 9), -.92)}, elbow={"l": -1})
    else:
        q = seg(p, hit, hit + .12)
        xb = DOOR_X - .16 * h
        pose = A.merge(idle(k, 1, "shock"), motion_yaw=.4, lean=-.10 * (1 - seg(p, hit + .2, .9)),
                       reach={"r": (.12, -.95)}, elbow={"r": 1})
    day0(k, xb, BACK, pose, sc)
    if p > hit:                                          # stars + impact
        hx, hy, R = k.rigs["BEN"]["head"]
        for j in range(4):
            a = k.t * 6 + j * math.tau / 4
            KT.label(c, "*", hx + math.cos(a) * R * 1.3, hy - R * 1.1 + math.sin(a) * R * .35, 54, "ffd23a")
    maya(k, 820, F, A.merge(idle(k, 1, "shock" if p > hit else "neutral"), look=(.9, -.2), reach={"l": (.12, -.56)}))


def maya_okay(k):
    maya(k, 820, F, A.merge(talk(k, 1, "shock", .35), motion_yaw=.4, look=(.8, -.2)))
    day0(k, DOOR_X - 120, BACK, A.merge(idle(k, -1, "blush"), reach={"r": (.10, -.95)}, elbow={"r": 1}), .94)


def ben_locker(k):
    """'Locker's fine.' Ben pats the dented locker door, one hand on his forehead."""
    c = k.c
    locker_door(c, k, 0)
    sc = .94
    day0(k, DOOR_X - 120, BACK, A.merge(talk(k, -1, "blush", .3), motion_yaw=-.3, look=(-.7, -.1),
                                         reach={"r": (.26, -.62 + .02 * math.sin(k.t * 6)), "l": (-.08, -.95)},
                                         elbow={"l": -1}), sc)
    act(k, "OMAR", 1300, BACK, idle(k, 1, "neutral"), scale=sc)


def omar_sorry(k):
    c = k.c
    sc = .94
    locker_door(c, k, 0)
    day0(k, DOOR_X - 120, BACK, A.merge(idle(k, -1, "blush"), look=(-.6, 0)), sc)
    act(k, "OMAR", 1300, BACK, A.merge(talk(k, 1, "smile", .4), motion_yaw=.3, look=(-.5, 0)), scale=sc)


# ------------------------------------------------------------------ c02_n5 birthday
def cake(c, x, y, s=1., lit=True, t=0., n=17, label_=""):
    box(c, x - 120 * s, y - 110 * s, 240 * s, 110 * s, "f6e3c4", 14 * s)
    box(c, x - 120 * s, y - 116 * s, 240 * s, 26 * s, "f7a6c4", 10 * s)
    for j in range(7):
        oval(c, x - 100 * s + j * 33 * s, y - 92 * s, 9 * s, 12 * s, "f7a6c4")
    oval(c, x, y, 150 * s, 18 * s, "eef0f4")
    for j in range(n):
        cx = x - 100 * s + j * (200 * s / max(1, n - 1))
        box(c, cx - 4 * s, y - 160 * s, 8 * s, 44 * s, "8fc7ff" if j % 2 else "ffd36a", 2 * s)
        if lit:
            fl = 1 + .15 * math.sin(t * 17 + j)
            oval(c, cx, y - 170 * s, 6 * s, 11 * s * fl, "ffb347")
            halo(c, cx, y - 170 * s, 24 * s, 24 * s, "ffd36a", .5)


KX = (1190, 920)


def birthday_cake(k):
    c, t = k.c, k.t
    cake(c, KX[0], KX[1], 1., True, t)
    act(k, "MOM", 1720, F, A.merge(A.clap(t, -1), emo="happy"))
    act(k, "ROSIE", 860, F, A.merge(idle(k, 1, "happy"), motion_yaw=.4, look=(.6, -.1),
                                     reach={"r": (.40, -.55)}))
    rr = k.rigs["ROSIE"]["hands"]["r"]
    for j in range(5):                                   # string dangling from her hand
        line(c, ((rr[0], rr[1]), (rr[0] + 10 + 6 * math.sin(t * 3), rr[1] + 50)), "d6243a", 4)
    oval(c, rr[0] + 12, rr[1] + 56, 9, 9, "f0eadc")
    day0(k, 1440, F, A.merge(idle(k, -1, "happy"), motion_yaw=-.45, look=(-.6, .2), reach={"l": (-.32, -.56)}))


def wrist(c, x, y, ang, sleeve, skin="1f1b25", bead="R", tie=0., t=0.):
    c.save(); c.translate(x, y); c.rotate(ang)
    box(c, -900, -125, 720, 250, sleeve, 60)
    box(c, -260, -95, 760, 190, skin, 90)
    oval(c, 560, 0, 140, 130, "1b1820")
    oval(c, 520, -40, 40, 26, "3a3542")
    for j in range(7):
        c.save(); c.translate(140 + j * 5, 0)
        c.new_path(); c.move_to(0, -100); c.curve_to(20, -30, 20, 30, 0, 100)
        c.set_source_rgb(*I.C("d6243a")); c.set_line_width(9); c.stroke(); c.restore()
    if bead:
        oval(c, 175, 105, 44, 44, "f0eadc")
        label(c, bead, 175, 121, 48, "a01828")
    c.restore()


def bracelet_tie(k):
    """Insert: Rosie's pink sleeves + hands tie the knot on Ben's wrist (blue sleeve)."""
    c, t, p = k.c, k.t, k.p
    gradient(c, 0, 0, 2400, 1350, "4a3a5a", "2e2440")
    halo(c, 1200, 500, 900, 600, "ffcf8a", .35)
    wrist(c, 1000, 760, -.05, "3f86de", bead="R")
    tg = ease(seg(p, .1, .8))
    for sd in (-1, 1):                                   # Rosie's two hands pulling the string ends
        hx = 1180 + sd * (90 + 110 * tg) + 6 * math.sin(t * 8)
        hy = 600 - 40 * tg
        c.save(); c.translate(hx, hy)
        box(c, sd * 40 - (330 if sd < 0 else -10), -60, 330, 120, "ee7fb0", 55)
        oval(c, 0, 0, 62, 58, "1b1820")
        c.restore()
        line(c, ((1170, 690), (hx, hy + 30)), "d6243a", 8)


def bracelet_match(k):
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "4a3a5a", "2e2440")
    halo(c, 1200, 600, 1000, 600, "ffcf8a", .35)
    wrist(c, 1150, 520, -.06 + .02 * math.sin(t), "3f86de", bead="R")
    wrist(c, 1150, 900, .05 - .02 * math.sin(t), "ee7fb0", bead="B")


def rosie_never_forget(k):
    cake(k.c, KX[0], KX[1], 1., True, k.t)
    act(k, "ROSIE", 860, F, A.merge(talk(k, 1, "happy", .35), motion_yaw=.4, look=(.6, -.2),
                                     reach={"r": (.36, -.70 + .02 * math.sin(k.t * 3))}))


def ben_promise(k):
    cake(k.c, KX[0], KX[1], 1., True, k.t)
    nod = .5 + .5 * math.sin(k.t * 4)
    day0(k, 1440, F, A.merge(idle(k, -1, "happy"), motion_yaw=-.4, look=(-.4, .5 * nod),
                             reach={"r": (-.05, -.58), "l": (-.14, -.60)}))


# ------------------------------------------------------------------ c02_n7–n9 midnight
def midnight_window(k):
    """Bedroom at midnight: Ben (back view) at the window; the garden outside glows pink."""
    c, t = k.c, k.t
    halo(c, 700, 540, 300, 220, "ff7ac0", .35 + .1 * math.sin(t * 2))
    h = hb("day0")
    xb, w_ = KT.walk_to(k, h, 700, -1, .6, t_stop=k.dur * .55)
    pose = walking(k, -1, .6, "shock") if w_ else idle(k, -1, "shock")
    day0(k, xb, F, A.merge(pose, face=0.), view="back")


def gate_glows_window(k):
    import shots_c01 as C01
    C01.gate_glow(k.c, k.t, 1.2)


def window_face(k):
    """Close on Ben at the window, his face lit pink from outside."""
    c, t = k.c, k.t
    day0(k, 700, F, A.merge(idle(k, -1, "shock"), motion_yaw=-.2, look=(-.6, .1)))
    hx, hy, R = k.rigs["BEN"]["head"]
    halo(c, hx - R * .6, hy, R * 1.6, R * 1.5, "ff8ac8", .35 + .08 * math.sin(t * 2.3))


def petals_snow(k):
    c, t = k.c, k.t
    import shots_c01 as C01
    C01.gate_glow(c, t, 1.4)
    rnd = random.Random(8)
    for j in range(26):                                  # petals settling on the snow
        x = 1250 + rnd.uniform(-200, 320)
        land = rnd.uniform(0, 2.5)
        y = 1020 + rnd.uniform(0, 140)
        if t % 6 > land:
            KT._petal(c, x, y, 9, j, KT.PETAL_COLS[j % 4], .95)


def omar_phone(k):
    """Insert: Ben's hand (blue sleeve) holds the phone; video call with Omar sitting up in bed in the dark."""
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "232a4a", "151a30")
    halo(c, 1200, 680, 800, 600, "ff7ac0", .16)
    x, y, w, h = 920, 150, 560, 1050
    box(c, x - 26, y - 26, w + 52, h + 52, "1e2028", 64)
    c.save(); I.rrect(c, x, y, w, h, 30); c.clip()
    gradient(c, x, y, w, h, "2f3a66", "1d2444")
    box(c, x + 330, y + 120, 180, 150, "3c4a7c", 8)            # his window, a poster
    box(c, x + 40, y + 160, 140, 190, "5a4a7a", 6)
    oval(c, x + 280, y + 760, 330, 90, "e8ecf6")               # pillow behind him
    act(k, "OMAR", x + w / 2, y + 1180, A.merge(talk(k, -1, "neutral", .35), motion_yaw=-.12, look=(-.2, -.1),
                                                 reach={"l": (-.30, -.62), "r": (.30, -.62)}), scale=2.0)
    for j in range(5):                                         # blanket pulled up to his chest
        box(c, x - 40, y + 850 + j * 4, w + 80, 300, "6d7fb8" if j == 4 else "5d6fa8", 50)
    c.restore()
    oval(c, x + w / 2, y + 26, 40, 8, "0e0f14")
    c.save(); c.translate(1480, 1080); c.rotate(-.5)
    box(c, 0, -80, 700, 170, "3f86de", 80)                     # Ben's sleeve from the lower right
    c.restore()
    oval(c, 1450, 1040, 110, 100, "1b1820")                    # his hand gripping the phone edge
    oval(c, 1420, 960, 40, 60, "26222c")


def ben_sneaks_out(k):
    """The back door opens; Ben in pyjama pants + blue hoodie tiptoes out into the snow toward the gate."""
    c, t, p = k.c, k.t, k.p
    import shots_c01 as C01
    C01.gate_glow(c, t, 1.0)
    dx = 700
    halo(c, dx, 960, 160, 260, "ffd27a", .5 * seg(p, 0, .15))
    h = hb("day0") * .97
    xb = KT.walk_from(k, h, dx + 20, 1, .55, t0=k.dur * .12)
    yb = 1150 + 50 * I.clamp((xb - dx) / 300)
    ben(k, "day0", xb, yb, A.merge(walking(k, 1, .55, "neutral") if p > .12 else idle(k, 1, "neutral"),
                                    look=(.8, -.1)), .97)


ACT = dict(normal_walk=normal_walk, wave_back_gag=wave_back_gag, egg_race=egg_race, egg_rolls=egg_rolls,
           jar_strain=jar_strain, jar_pop=jar_pop, rosie_welcome=rosie_welcome, maya_hall=maya_hall,
           locker_bonk=locker_bonk, maya_okay=maya_okay, ben_locker=ben_locker, omar_sorry=omar_sorry,
           birthday_cake=birthday_cake, bracelet_tie=bracelet_tie, bracelet_match=bracelet_match,
           rosie_never_forget=rosie_never_forget, ben_promise=ben_promise, midnight_window=midnight_window,
           gate_glows_window=gate_glows_window, window_face=window_face, petals_snow=petals_snow,
           omar_phone=omar_phone, ben_sneaks_out=ben_sneaks_out)


def overlay(c, shot, u, t, camera):
    if shot.action in ("gate_glows_window", "petals_snow", "ben_sneaks_out"):
        KT.snow_screen(c, t, camera, 50)


FOLLOW = {"egg_race": (250, .55, 1, True, 650), "egg_rolls": (1350, .5, 1, True, 450)}


def move(cam, shot, u):
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "normal_walk":
        h = KT.hb("day0")
        t0 = shot.start / KT.FPS
        tot = abs(h * (I.walk(t0 + shot.duration + .01, .8)["travel"] - I.walk(t0, .8)["travel"]))
        cam = dict(cam); cam["cx"] = 1150 - tot * (1 - p) + 260 - 60 * shot.drift * u / cam["z"]
    if a in FOLLOW:                                      # follow the walker/runner (same travel as the painter)
        x0, sp, d, run, lead = FOLLOW[a]
        h = KT.hb("day0") * (.81 if a != "normal_walk" else 1.)
        g = I.run if run else I.walk
        t = shot.start / KT.FPS + u
        dx = h * (g(t, sp, facing=d)["travel"] - g(shot.start / KT.FPS, sp, facing=d)["travel"])
        cam = dict(cam); cam["cx"] = x0 + abs(dx) + lead - 60 * shot.drift * u / cam["z"]
    if a == "locker_bonk":
        import camera as CM
        cam = CM.shake(cam, u, .48 * shot.duration, 14, .3)
    if a in ("window_face", "bracelet_match", "ben_promise"):
        cam = dict(cam); cam["z"] *= 1 + .07 * ease(p)
    return cam
