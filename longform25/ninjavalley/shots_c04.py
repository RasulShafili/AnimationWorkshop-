"""c04 BACK HOME — at first it's amazing (garden morning, beard at breakfast, haircut in the snow, the jar, the 100 m,
twenty dodgeballs, girls wave, Maya a bit jealous) → then it gets bigger (window cleaner, wall run, catch,
30 million views, the news). Ben = year 1000 with the beard until the haircut, then the NEW bigger blue hoodie."""
import math
import random

import cairo

import nv_kit as KT
from nv_kit import (A, I, CA, MQ, MV, B, act, ben, hb, H, idle, talk, walking, seg, ease, eout, lerp,
                    box, oval, poly, line, label, halo, gradient)

F = 1120
G, K, MS, TR, GY, HW, DT, TF = ("garden_gate", "kitchen", "main_street", "running_track", "gym", "school_hallway",
                                "downtown_tower", "tower_facade")
GF = 1180                                   # garden lawn

CUTS = [
    ("c04_n1", [B(G, 1300, 760, .95, "garden_morning", "wide"),
                B(G, 1250, 820, 2.2, "ben_breath", "close")], [("on this side", .55)]),
    ("c04_n2", [B(K, 1250, 740, 1.15, "beard_breakfast", "full")], None),
    ("c04_n3", [B(G, 1050, 860, 1.6, "haircut_backyard", "medium"),
                B(G, 1350, 1000, 1.9, "dog_in_bag", "medium")], [("the neighbour's", .55)]),
    ("c04_n4", [B(MS, 1100, 755, 1.3, "at_first", "full")], None),
    ("c04_n5", [B(K, 1300, 740, 1.8, "jar_easy", "medium"),
                B(TR, 1200, 900, 1.0, "sprint_win", "wide")], [("he wins", .38)]),
    ("c04_n6", [B(GY, 1300, 760, 1.25, "dodgeball_catch", "full"),
                B(GY, 1450, 760, 1.25, "dodgeball_handback", "full")], [("then he", .62)]),
    ("c04_y1", [B(GY, 950, 750, 1.8, "maya_who", "medium", True)], None),
    ("c04_b1", [B(GY, 1110, 720, 1.9, "ben_broom", "medium", True)], None),
    ("c04_n7", [B(GY, 1050, 760, 1.6, "maya_laughs", "medium"),
                B(HW, 1200, 760, 1.05, "no_locker", "full")], [("ben doesn't", .42)]),
    ("c04_n8", [B(DT, 1200, 675, .85, "bigger", "wide")], None),
    ("c04_n8b", [B(MS, 1300, 930, 1.0, "truck_stop", "full"),
                 B(MS, 1050, 1000, 1.55, "asphalt_crack", "medium")], [("the asphalt", .6)]),
    ("c04_n9", [B(DT, 800, 300, 1.6, "window_cleaner_slip", "wide"),
                B(TF, 620, 700, 1.0, "wall_run", "full"),
                B(MS, 1150, 700, 1.15, "catch_person", "full")], [("ben runs", .33), ("and catches", .72)]),
    ("c04_n10", [B(K, 1200, 675, 1.0, "phone_film", "close"),
                 B(K, 1200, 675, 1.0, "views_counter", "close"),
                 B(K, 1200, 675, 1.0, "gold_dragon", "close"),
                 B(K, 1200, 675, 1.0, "trending", "close")], [("by dinner", .24), ("on his back", .5), ("the internet", .76)]),
    ("c04_tv", [B(K, 1200, 675, 1.0, "tv_news", "close", True)], None),
]


def strong(k, x, floor, pose, scale=1., **kw):
    return ben(k, "strong", x, floor, pose, scale, **kw)


# ------------------------------------------------------------------ c04_n1 garden morning
def garden_morning(k):
    """Snowy 7 a.m.: the plank gate creaks open; Ben (year 1000: robe, knee-long beard) steps out into the snow,
    petals swirl out behind him."""
    c, p = k.c, k.p
    import shots_c01 as C01
    opn = ease(seg(p, .06, .22))                              # C5: the gate is shut at the start, creaks open
    C01.gate_glow(c, k.t, .6 * opn * (1 - seg(p, .5, 1)))
    # v3 E7: he starts BEHIND the gate plane (feet y 958 < base 975, seen only through the opening: hedge + posts
    # redrawn over him), crosses the threshold inside the opening and walks out diagonally onto the lawn; scale by depth
    t0 = k.dur * .24
    x = KT.walk_from(k, hb("hook") * .55, 1472, -1, .55, t0=t0)
    d_ = 1472 - x
    y = 958 + 17 * I.clamp(d_ / 34) + 135 * I.clamp((d_ - 34) / 366)
    sc = KT.garden_scale("hook", y)
    pose = walking(k, -1, .55, "happy") if k.u > t0 else idle(k, -1, "happy")
    fade = seg(p, .14, .26)                                    # he steps out of the pink light
    gate_leaf(c, opn)
    if fade < 1:
        c.push_group()
    if True:                                               # drawn from frame 0 (alpha 0): QA sees no POP
        ben(k, "hook", x, y, A.merge(pose, look=(-.6, -.2)), sc)
    if fade < 1:
        c.pop_group_to_source(); c.paint_with_alpha(fade)
    if y < 975:
        KT.gate_occlude(k)
    if 0 < opn < 1 or 0 < fade < 1:
        halo(c, 1472, 880, 200, 190, "ffd6e8", .55 * math.sin(math.pi * seg(p, .1, .3)))


def gate_leaf(c, q):
    """The garden gate's plank leaf from shut (q=0) to the set's baked half-open pose (q=1): a hinge ROTATION
    (gatekit), not a slide/scale (v3 E7)."""
    if q >= 1:
        return
    import nv_sets as NS
    G = NS.GG()
    G.opening(c, lambda cc: (cc.rectangle(G.x0, G.top, G.width, G.base - G.top), cc.set_source_rgb(.36, .33, .44), cc.fill())
              if q <= 0 else None)
    G.leaf(c, NS.GG_OPEN * q, "8a6a55", line_col="5e4a40", snow="f4f7ff")


def ben_breath(k):
    """Close: Ben in the snow, breathes out a little cloud, smiles at the house (it's home)."""
    c, t = k.c, k.t
    rig = ben(k, "hook", 1250, GF, A.merge(idle(k, -1, "happy"), motion_yaw=-.4, look=(-.7, -.3)), .95)
    hx, hy, R = rig["head"]
    q = (t * .7) % 1
    halo(c, hx - R * 1.2 - 80 * q, hy + R * .3 - 30 * q, 40 + 50 * q, 30 + 30 * q, "ffffff", .5 * (1 - q))


# ------------------------------------------------------------------ c04_n2 / n3
def beard_breakfast(k):
    """Breakfast: Ben at the table with the beard down to his knees, petals drifting out of it; Mom, Rosie."""
    import shots_c01 as C01
    c, p = k.c, k.p
    C01.table_props(k, 1)
    C01.mom(k, emo="smile")
    C01.rosie(k, pose=A.merge(idle(k, 1, "neutral"), look=(.8, .3), reach={"r": (.36, -.55 + .05 * math.sin(k.t * 2))}))
    rig = C01.hook_ben(k, C01.BEN_X - 90, -1, A.merge(talk(k, -1, "happy", .2), mouth=0, motion_yaw=-.45, look=(-.6, .2)))


def bag(c, x, y, s=1., open_=False):
    poly(c, ((x - 70 * s, y), (x - 80 * s, y - 90 * s), (x - 40 * s, y - 150 * s), (x + 40 * s, y - 150 * s),
             (x + 80 * s, y - 90 * s), (x + 70 * s, y)), "2a2b33")
    if not open_:
        poly(c, ((x - 14 * s, y - 150 * s), (x, y - 180 * s), (x + 14 * s, y - 150 * s)), "2a2b33")
    for j in range(3):
        line(c, ((x - 40 * s + j * 30 * s, y - 120 * s), (x - 30 * s + j * 30 * s, y - 30 * s)), "4a4b56", 3 * s)


def dog(c, x, y, s=1., t=0., wag=True):
    """Small brown dog (side view, facing right): body, head with ears, legs; tail attached at the rear."""
    a = .5 * math.sin(t * 14) if wag else 0
    c.save(); c.translate(x, y)
    tail = ((-62 * s, -46 * s), (-62 * s - 40 * s * math.cos(1.1 + a), -46 * s - 40 * s * math.sin(1.1 + a)))
    line(c, tail, "8a5a34", 9 * s)
    for lx in (-40, -20, 24, 44):
        line(c, ((lx * s, -30 * s), (lx * s, 0)), "8a5a34", 10 * s)
    oval(c, 0, -48 * s, 66 * s, 30 * s, "a8703e")
    oval(c, 66 * s, -84 * s, 30 * s, 28 * s, "a8703e")
    oval(c, 92 * s, -78 * s, 14 * s, 10 * s, "6a4024")
    oval(c, 52 * s, -104 * s, 9 * s, 22 * s, "6a4024")
    oval(c, 72 * s, -90 * s, 5 * s, 5 * s, "1b1820")
    c.restore()


def haircut_backyard(k):
    """Mom cuts his hair on a stool in the snowy backyard; beard and hair fall into a growing heap."""
    c, p = k.c, k.p
    h = hb("hook") * .95
    m = MV.hair_cut(k.u % 2.4, 1080, GF, h, d=1, stage=5)
    q = ease(seg(p, .05, .95))
    KT.play_move(k, m, pose_add={"beard": .55 * (1 - q), "mane": .55 * (1 - q)})
    rnd = random.Random(5)
    for j in range(int(18 * q)):                           # the heap of white/brown hair on the snow
        x = 1180 + rnd.uniform(-60, 140)
        oval(c, x, GF - 6 - rnd.uniform(0, 26) * q, 26, 12, "eeebe6" if j % 2 else "6a4a32")


def dog_in_bag(k):
    """Four stuffed garbage bags in the snow; the neighbour's dog hops into the open one and pops its head out."""
    c, p = k.c, k.p
    for j in range(3):
        bag(c, 1080 + j * 150, GF, 1.0)
    bx = 1550
    jump = seg(p, .25, .55)
    if jump < 1:
        dx = lerp(880, bx - 60, jump)                       # v2: from the snow left of the bags, a high arc OVER
        dy = GF - 330 * math.sin(math.pi * jump)            # them (v1 started on bag 2 and skimmed the bag tops)
        dog(c, dx, dy, .9, k.t)
        bag(c, bx, GF, 1.0, True)
    else:
        bag(c, bx, GF, 1.0, True)
        dog(c, bx - 40, GF - 110 - 6 * math.sin(k.t * 6), .9, k.t)
        poly(c, ((bx - 82, GF - 90), (bx - 40, GF - 150), (bx + 40, GF - 150), (bx + 82, GF - 90),
                 (bx + 70, GF), (bx - 70, GF)), "2a2b33")    # bag front over the dog's body


# ------------------------------------------------------------------ c04_n4 / n5
def at_first(k):
    """Main street, sunny: Ben in his new bigger blue hoodie steps out of the shop door, confident."""
    h = hb("strong")
    x = KT.walk_from(k, h, 950, 1, .8)
    strong(k, x, F, A.merge(walking(k, 1, .8, "confident"), look=(.6, -.2)))


def jar_easy(k):
    """He pops the pickle jar with one finger; the lid flies; Rosie's jaw drops."""
    import shots_c02 as C02
    c, p = k.c, k.p
    rig = strong(k, 1450, F, A.merge(idle(k, -1, "confident"), motion_yaw=-.5, look=(-.3, .3),
                                    reach={"l": (-.26, -.56), "r": (-.24, -.66)}))
    jx, jy = rig["hands"]["l"]
    q = seg(p, .3, .7)
    C02.jar(c, jx - 6, jy + 10, 1., 0)
    lx, ly = jx - 6 + 300 * q, jy - 50 - 500 * q + 700 * q * q
    if p < .3:
        box(c, jx - 42, jy - 58, 72, 22, "d6b24a", 5)
    else:
        c.save(); c.translate(lx, ly); c.rotate(q * 12); box(c, -36, -11, 72, 22, "d6b24a", 5); c.restore()
    act(k, "ROSIE", 1050, F, A.merge(idle(k, 1, "shock" if p > .35 else "neutral"), look=(.8, -.2)))


def sprint_win(k):
    """The 100 m: Ben is across the finish while the starter's smoke is still puffing at the line."""
    c, p = k.c, k.p
    TF_ = 1135
    sc = .81
    for j, (x0, fl, s_) in enumerate(((780, 1040, .70), (420, 1190, .80), (60, 1300, .88))):   # one per lane (v2: spread, no totem)
        x = KT.walk_from(k, CA.M(1.72) * s_, x0, 1, 1.3, run=True)
        sw = math.sin(k.t * 9 + j)                                 # sprinters pump bent arms at chest height
        KT.extra(k, j + 1, x, fl, A.merge(walking(k, 1, 1.3, "shock", run=True), lean=.10,
                                          reach={"l": (.10 + .10 * sw, -.66 + .05 * sw), "r": (.10 - .10 * sw, -.66 - .05 * sw)}), s_)
    q = ease(seg(p, 0, .12))
    bx = lerp(330, 2150, q)
    if q < 1:
        for j in range(6):
            line(c, ((bx - 60 - j * 90, TF_ - 120 - j * 4), (bx - 160 - j * 90, TF_ - 120 - j * 4)), "ffffff", 8)
        strong(k, bx, TF_, A.merge(walking(k, 1, 2.0, "confident", run=True), _mq_air=True), sc)
    else:
        strong(k, 2150, TF_, A.merge(idle(k, -1, "confident"), look=(-.8, 0)), sc)
    halo(c, 300, TF_ - 330, 90 + 60 * p, 60 + 40 * p, "ffffff", .7 * (1 - p))     # starter's gun smoke
    KT.extra(k, 6, 250, TF_, A.merge(idle(k, 1, "shock"), reach={"r": (.10, -1.0)}, elbow={"r": 1}), sc)


# ------------------------------------------------------------------ c04_n6 gym
def dodgeball_catch(k):
    sc = 1.0
    h = hb("strong") * sc
    m = MV.dodgeball_catch((k.u * 1.6) % 1.95, 1000, F, h, d=1, stage=5, outfit="hoodie")
    KT.play_move(k, m)
    for j in range(4):                                      # the other team, throwing (v2: 4, spaced, all in frame)
        x = 1530 + j * 148
        rig = KT.extra(k, j, x, F - 30 + (j % 2) * 20, A.merge(idle(k, -1, "angry"), motion_yaw=-.4,
                                                               reach={"l": (-.30, -.75 + .2 * math.sin(k.t * 8 + j))}), .92)
        hx, hy = rig["hands"]["l"]                          # C5: every thrower has the next ball ready (twenty)
        oval(k.c, hx - 10, hy - 16, 26, 26, ("e34a4a", "f28a3a", "6a5acd", "3aa0e3", "e3c23a")[j])


def dodgeball_handback(k):
    """He walks over and hands the balls back, one by one, with a little bow."""
    c, p = k.c, k.p
    h = hb("strong")
    x = KT.walk_from(k, h, 1000, 1, .7, t1=k.dur * .5)       # starts where the catch ended (no cut jump)
    w_ = k.u < k.dur * .5
    rig = strong(k, x, F, A.merge(walking(k, 1, .7, "smile") if w_ else idle(k, 1, "smile"),
                                 reach={"l": (.26, -.55), "r": (.30, -.50)}, lean=.1 * seg(p, .55, .7)))
    hx, hy = rig["hands"]["r"]
    oval(c, hx + 14, hy - 10, 30, 30, "e34a4a")
    for j in range(4):
        KT.extra(k, j, 1600 + j * 125, F - 20 + (j % 2) * 15, A.merge(idle(k, -1, "shock"), reach={"l": (-.24, -.55)}), .92)
        ex, ey = 1600 + j * 125 - .24 * 440 * .92, F - 20 + (j % 2) * 15 - .55 * 440 * .92
        if j < int(p * 6):
            oval(c, ex, ey, 30, 30, ("e34a4a", "f28a3a", "6a5acd", "3aa0e3")[j])


def maya_who(k):
    act(k, "MAYA", 900, F, A.merge(talk(k, 1, "smile", .4), motion_yaw=.35, look=(.7, -.2),
                                    reach={"r": (.20, -.45)}))
    strong(k, 1300, F, A.merge(idle(k, -1, "neutral"), look=(-.7, -.1)))


def ben_broom(k):
    strong(k, 1300, F, A.merge(talk(k, -1, "smile", .3), motion_yaw=-.4, look=(-.7, -.1),
                               reach={"l": (-.34, -.45 + .03 * math.sin(k.t * 3)), "r": (.30, -.45)}))
    act(k, "MAYA", 900, F, A.merge(idle(k, 1, "smile"), look=(.7, -.2)))


def maya_laughs(k):
    bounce = abs(math.sin(k.t * 7)) * .01
    act(k, "MAYA", 900, F, A.merge(A.laugh if hasattr(A, "laugh") else idle(k, 1, "happy"), emo="happy", mouth=.6,
                                    lean=.04, bob=-bounce * 440, reach={"l": (.12, -.50), "r": (.20, -.48)}))
    strong(k, 1300, F, A.merge(idle(k, -1, "blush"), look=(-.7, -.1)))


def no_locker(k):
    """Hallway: a locker door swings open in front of him — he sidesteps it without looking."""
    import shots_c02 as C02
    c = k.c
    C02.locker_door(c, k, 0)
    h = hb("strong") * .94
    x = KT.walk_from(k, h, 1100, 1, .8)
    dodge = math.exp(-((x - C02.DOOR_X - 40) / 230) ** 2)      # C5: steps well in front of the door's edge
    strong(k, x, C02.BACK + 170 * dodge, A.merge(walking(k, 1, .8, "confident"), look=(.6, -.2)), .94 + .12 * dodge)


GIRLS = ((2, 1640), (5, 1790), (3, 1940))


def girls_wave(k):
    """Three girls by the trophy case whisper and wave at Ben as he passes; he waves back, a bit shy."""
    c, p = k.c, k.p
    for j, (i, x) in enumerate(GIRLS):
        wv = .5 + .5 * math.sin(k.t * 8 + j)
        pose = A.merge(idle(k, -1, "blush" if j != 1 else "happy"), motion_yaw=-.35, look=(-.7, -.1),
                       reach={"l": (-.28 - .05 * wv, -.90)} if j != 1 else {"l": (-.10, -.70), "r": (.08, -.72)},
                       elbow={"l": -1})
        KT.extra(k, i, x, F - 40, pose, .93, h_m=1.62)
    h = hb("strong") * .97
    x, w_ = KT.walk_to(k, h, 1290, 1, .6, t_stop=k.dur * .78)   # C5: stops short of the girls (no overlap)
    strong(k, x, F, A.merge(walking(k, 1, .6, "blush") if w_ else idle(k, 1, "blush"), face_yaw=.5,
                            reach={"r": (.28, -.88 + .04 * math.sin(k.t * 8))}, elbow={"r": 1}), .97)


def maya_jealous(k):
    """Maya behind them by the lockers: notices the waving, crosses her arms, a small frown — not sure why."""
    p = k.p
    emo = "neutral" if p < .4 else "angry"
    act(k, "MAYA", 700, F, A.merge(A.arms_crossed(1, emo), look=(.8 - .15 * math.sin(k.t * 1.3), -.1),
                                    lean=.018 * math.sin(k.t * 1.7), bob=-3 * abs(math.sin(k.t * 1.1)),
                                    blink=1. if .45 < p < .5 else 0.))
    for j, (i, x) in enumerate(GIRLS[:1]):
        KT.extra(k, i, 1180, F - 40, A.merge(idle(k, 1, "blush"), reach={"r": (.30, -.9)}, elbow={"r": 1}), .93, h_m=1.62)


# ------------------------------------------------------------------ c04_n8 / n9 downtown
GX, GY = 1086, 126                         # the set's gondola platform top (nv_real, floor 20)
CLEANER = I.Ch("CLEANER", "e8823a", pants="4a6fa5", hair="cap", hair_col="f2c14e")   # hi-vis + jeans + yellow helmet: reads as a person when caught


def bigger(k):
    """Downtown, wide: the glass tower; a window cleaner on the gondola way up at floor 20."""
    I.draw_char(k.c, CLEANER, GX + 20, GY, 48, A.merge(idle(k, 1, "neutral"), reach={"r": (.30, -.6 + .1 * math.sin(k.t * 4))}), k.t)


def window_cleaner_slip(k):
    """Floor 20: the cleaner slips off the gondola and drops past the glass; the camera tilts down with him."""
    c, p = k.c, k.p
    if p < .3:
        I.draw_char(c, CLEANER, GX + 20, GY, 48, A.merge(idle(k, 1, "neutral"), reach={"r": (.3, -.6)}), k.t)
    else:
        q = seg(p, .3, 1)
        I.draw_char(c, CLEANER, GX + 20 + 30 * q, GY + 900 * q * q, 48,
                    A.merge(idle(k, 1, "shock"), reach={"l": (-.3, -1.0), "r": (.3, -1.0)}, _mq_air=True), k.t)
        for j in range(3):
            line(c, ((GX + 10 + j * 12, GY - 60 + 900 * q * q), (GX + 10 + j * 12, GY - 140 + 900 * q * q)), "ffffff", 2)


def wall_run(k):
    """Ben runs straight up the tower's corner (feet on the glass edge, body out over the street gap); the camera
    rides up with him, so the facade scrolls down."""
    c = k.c
    h = hb("strong") * .8
    x0 = 300 + 1.5 * h
    m = MV.wall_run(k.u + .55, x0, 1250, h, d=-1, stage=5, outfit="hoodie")
    scratch = {}                                             # where is he this frame? (dry draw, not recorded)
    saved = MQ._rec
    MQ._rec = None
    try:
        sc_ = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))
        MV.play(sc_, dict(m, under=[], over=[]), scratch, k.t)
    finally:
        MQ._rec = saved
    hip_y = scratch["BEN"]["head"][1]
    off = 560 - hip_y
    c.save(); c.translate(0, off)
    n0 = math.floor((-off - 200) / 1350)
    sf = KT._set_surface("tower_facade")
    for n in range(n0, n0 + 3):
        c.set_source_surface(sf, 0, 1350 * n); c.paint()
    KT.play_move(k, m, drop_under=True)
    for j in range(5):                                       # speed lines below him
        line(c, ((330 + j * 50, hip_y + 260 + j * 30), (330 + j * 50, hip_y + 520 + j * 30)), "ffffff", 5)
    c.restore()
    k.rigs = {kk: _shift_rig(v, off) for kk, v in k.rigs.items()}


def _shift_rig(rig, dy):
    out = dict(rig)
    hx, hy, r = rig["head"]
    out["head"] = (hx, hy + dy, r)
    out["hands"] = {kk: (v[0], v[1] + dy) for kk, v in rig.get("hands", {}).items()}
    return out


def catch_person(k):
    """Street level: Ben catches the falling cleaner in both arms, dips with the impact; people gasp and cheer."""
    c, p = k.c, k.p
    for j in range(4):
        KT.extra(k, j, 400 + j * 140, F - 40, A.merge(idle(k, 1, "shock" if p < .5 else "happy"),
                                                      reach={"r": (.2, -1.0)} if p > .5 and j % 2 else {}), .93)
    h = hb("strong")
    m = MV.catch_person(k.u + .2, 1150, F, h, d=1, stage=5, outfit="hoodie", who="CLEANER")
    for e in m["cast"]:
        if e["who"] == "CLEANER":
            e["ch"] = CLEANER
    KT.play_move(k, m)
    KT.impact(k, 1150 + .1 * h, F, h)                         # v2 action: the catch lands (dust + shake)


# ------------------------------------------------------------------ c04_n10 viral
def phone_frame(c, x=860, y=190, w=680, h=960):
    box(c, x - 26, y - 26, w + 52, h + 52, "1e2028", 64)
    return x, y, w, h


def phone_film(k):
    """A bystander's phone films the catch: the video shows Ben holding the cleaner, REC dot blinking."""
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "c9d6e6", "a9b9cf")
    KT.set_picture(c, "main_street", 0, 0, 2400, 1350, (300, 200, 1800, 1012))
    c.save(); c.set_source_rgba(1, 1, 1, .25); c.paint(); c.restore()
    x, y, w, h = phone_frame(c)
    c.save(); I.rrect(c, x, y, w, h, 30); c.clip()
    KT.set_picture(c, "main_street", x, y, w, h, (900, 300, 560, 920))
    m = MV.catch_person(2.4, x + w / 2 - 40, y + h - 120, 600, d=1, stage=5, outfit="hoodie", who="CLEANER")
    for e in m["cast"]:
        if e["who"] == "CLEANER":
            e["ch"] = CLEANER
    KT.play_move(k, m)
    c.restore()
    box(c, x + 30, y + 34, 150, 56, "1d1f26", 28)                  # C5: REC pill readable on the bright street
    if int(t * 2) % 2 == 0:
        oval(c, x + 62, y + 62, 14, 14, "ff2a40")
    label(c, "REC", x + 125, y + 74, 32, "ffffff")
    hx, hy = x + w + 8, y + h - 230                                 # the bystander's hand holding the phone
    poly(c, ((hx + 40, hy + 40), (hx + 330, hy + 200), (hx + 330, hy + 420), (hx + 10, hy + 220)), "7a8494")
    oval(c, hx + 22, hy + 110, 62, 120, "15161b")
    for j in range(3):
        oval(c, hx - 18, hy + 40 + j * 62, 34, 26, "15161b")
    oval(c, x + w - 70, y + h + 16, 80, 28, "15161b")               # thumb on the bottom bezel


def views_counter(k):
    """The video player: view count spinning up to 30,000,000."""
    c, p = k.c, k.p
    gradient(c, 0, 0, 2400, 1350, "eef1f6", "d9dee8")
    box(c, 300, 140, 1800, 1020, "ffffff", 24)
    KT.set_picture(c, "main_street", 340, 180, 1720, 700, (500, 300, 1500, 610))
    c.save(); c.rectangle(340, 180, 1720, 700); c.clip()    # the clip itself: Ben holding the caught cleaner
    m = MV.catch_person(2.4, 1150, 860, 560, d=1, stage=5, outfit="hoodie", who="CLEANER")
    for e in m["cast"]:
        if e["who"] == "CLEANER":
            e["ch"] = CLEANER
    with KT.no_rec():
        MV.play(c, m, {}, k.t)
    c.restore()
    c.new_path(); c.arc(1600, 400, 70, 0, math.tau); c.set_source_rgba(0, 0, 0, .35); c.fill()
    poly(c, ((1575, 360), (1575, 440), (1640, 400)), "ffffff")       # play button, off Ben's face
    box(c, 340, 900, 1720 * min(1, p * 1.2), 12, "e0283c", 4)
    n = int(30_000_000 * ease(seg(p, .05, .9)))
    label(c, "BUFF GUY RUNS UP A SKYSCRAPER?!", 1200, 990, 52, "1d1f26")
    label(c, f"{n:,} views", 1200, 1080, 64, "e0283c" if p > .9 else "5a6070")


def gold_dragon(k):
    """Zoomed video frame: Ben's back — a little gold dragon patch on the blue hoodie."""
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "dfe6f0", "c4cfdf")
    ben(k, "strong", 1200, 1240, A.merge(idle(k, 1, "neutral"), face=0.), 1.8, view="back")
    cx, cy = 1200, 760
    box(c, cx - 90, cy - 70, 180, 140, "e8b84a", 24)
    c.save(); c.translate(cx, cy)
    c.new_path(); c.move_to(-60, 30)
    for j in range(7):
        c.curve_to(-50 + j * 18, -30 - 8 * (j % 2), -40 + j * 18, 40, -30 + j * 18, 0)
    c.set_source_rgb(*I.C("b8322a")); c.set_line_width(10); c.stroke()
    oval(c, 62, -10, 20, 16, "b8322a")
    c.restore()
    halo(c, cx, cy, 260, 220, "ffe7a0", .3 + .1 * math.sin(t * 3))


def trending(k):
    """Phone feed: #DRAGONWARRIOR trending, posts scrolling with Ben's photo."""
    c, p = k.c, k.p
    gradient(c, 0, 0, 2400, 1350, "232838", "151824")
    x, y, w, h = phone_frame(c)
    box(c, x, y, w, h, "f4f6fa", 30)
    box(c, x, y, w, 120, "1d2a4a", 30)
    label(c, "TRENDING", x + w / 2, y + 80, 44, "ffffff")
    scroll = 600 * ease(p)
    c.save(); c.rectangle(x, y + 120, w, h - 120); c.clip()
    for j in range(6):
        yy = y + 150 + j * 260 - scroll
        box(c, x + 24, yy, w - 48, 230, "ffffff", 18)
        label(c, "#DRAGONWARRIOR", x + w / 2, yy + 60, 40, "e0283c" if j % 2 == 0 else "1d2a4a")
        gradient(c, x + 50, yy + 90, 200, 120, "bcd6f0", "8fb2da")
        c.save(); c.rectangle(x + 50, yy + 90, 200, 120); c.clip()
        with KT.no_rec():                                    # a photo, not a person in the scene
            CA.draw(c, "BEN", x + 150, yy + 330, {"emo": "confident"}, k.t, .55, 5, "hoodie")
        c.restore()
        label(c, f"{(j + 2) * 137}K likes", x + 430, yy + 160, 30, "5a6070")
    c.restore()


def tv_news(k):
    """TV: the anchor at the news desk, LIVE; picture-in-picture: Leo in his white gi, arms crossed."""
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "2a2238", "171320")
    x, y, w, h = 300, 190, 1800, 980
    c.save(); c.rectangle(x, y, w, h); c.clip()
    gradient(c, x, y, w, h, "2c3e78", "18234a")
    for j in range(8):
        line(c, ((x + j * 260, y), (x + j * 260 + 200, y + h)), "33498a", 30)
    act(k, "ANCHOR", 820, y + h + 120, A.merge(talk(k, 1, "neutral", .35), motion_yaw=.15, look=(.2, 0)), scale=1.6)
    box(c, x, y + h - 260, w, 260, "d9dee8", 0)                  # the desk
    box(c, x + 1100, y + 80, 620, 400, "ffffff", 8)
    gradient(c, x + 1110, y + 90, 600, 380, "e8e2d8", "c9c0b0")
    c.save(); c.rectangle(x + 1110, y + 90, 600, 380); c.clip()
    act(k, "LEO", x + 1410, y + 711, A.merge(A.arms_crossed(-1, "neutral"), look=(-.3 + .2 * math.sin(t * .9), 0),
                                              lean=.02 * math.sin(t * 1.4), bob=-3 * abs(math.sin(t * 1.2))), scale=1.3)
    c.restore()
    c.restore()
    KT.tv_bezel(c, x, y, w, h, True, "WHO IS THE DRAGON WARRIOR?", "TONIGHT: NATIONAL CHAMPION LEO GRANT — LIVE", t)


# ------------------------------------------------------------------ c04_n8b runaway truck (v2 C2)
ROAD = 1185                                  # kerb line: the road is drawn in front of the shop pavement
RF_ = 1300                                   # Ben's floor on the road
TRUCK_S = 1.12                               # people on the road are nearer the camera than the pavement


def road(c, cracks=0., cx=0., cy=0., seed=3):
    """asphalt band in front of the pavement: kerb, lane dashes; `cracks` 0..1 grows cracks from (cx, cy)."""
    box(c, -100, ROAD, 2600, 260, "5d6170", 0)
    box(c, -100, ROAD - 8, 2600, 16, "c9ccd6", 0)                                   # kerb stone
    box(c, -100, ROAD + 8, 2600, 6, "474a57", 0)
    for j in range(9):
        box(c, -60 + j * 300, 1345, 160, 12, "eef0f4", 4)                             # lane dashes
    rnd = random.Random(seed)
    for j in range(40):                                                               # grit
        oval(c, rnd.uniform(0, 2400), rnd.uniform(ROAD + 30, 1400), 5, 2, "535766")
    if cracks <= 0:
        return
    rnd = random.Random(seed + 7)
    c.set_source_rgb(*I.C("26272e")); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(9):
        a = math.pi * (j / 8.0) + rnd.uniform(-.15, .15)
        L = (120 + rnd.uniform(0, 220)) * cracks
        x, y = cx, cy
        c.new_path(); c.move_to(x, y)
        n = 5
        for i in range(n):
            x += math.cos(a) * L / n + rnd.uniform(-14, 14); y += abs(math.sin(a)) * L / n * .30 + rnd.uniform(-5, 5)
            c.line_to(x, y)
        c.set_line_width(7 * (1 - .4 * j / 8)); c.stroke()
    c.new_path(); I.ell(c, cx, cy + 4, 70 * cracks, 16 * cracks)
    c.set_source_rgba(.15, .15, .18, .55); c.fill()


def truck(c, xf, g, U, t, pitch=0., brake=False, dent=0., dent_y=0., scared=False):
    """Original delivery truck heading LEFT: front bumper at xf, wheels on g, U = box height unit."""
    c.save()
    c.translate(xf, g - .13 * U); c.rotate(pitch); c.translate(-xf, -(g - .13 * U))
    # cargo box
    box(c, xf + .74 * U, g - 1.18 * U, 1.95 * U, 1.0 * U, "f3efe6", .04 * U)
    box(c, xf + .74 * U, g - .40 * U, 1.95 * U, .10 * U, "2f8f86", 0)
    label(c, "QUICKCRATE", xf + 1.72 * U, g - .66 * U, .17 * U, "2f8f86")
    label(c, "fresh to your door", xf + 1.72 * U, g - .50 * U, .07 * U, "7a8a8a")
    # cab
    poly(c, [(xf + .04 * U, g - .22 * U), (xf + .04 * U, g - .60 * U), (xf + .22 * U, g - .86 * U),
             (xf + .76 * U, g - .86 * U), (xf + .76 * U, g - .22 * U)], "e2553b")
    poly(c, [(xf + .10 * U, g - .60 * U), (xf + .26 * U, g - .80 * U), (xf + .50 * U, g - .80 * U),
             (xf + .50 * U, g - .60 * U)], "bfe3f2")                                   # windshield / side window
    hx, hy = xf + .36 * U, g - .66 * U                                                 # driver (black ball head)
    oval(c, hx, hy, .085 * U, .085 * U, "1b1820")
    er = (.026 if scared else .018) * U
    for sx in (-1, 1):
        oval(c, hx - .025 * U + sx * .028 * U, hy - .01 * U, er, er * 1.1, "ffffff")
    if scared:
        oval(c, hx - .03 * U, hy + .045 * U, .018 * U, .022 * U, "ffffff")
    poly(c, [(xf + .10 * U, g - .60 * U), (xf + .26 * U, g - .80 * U), (xf + .30 * U, g - .80 * U),
             (xf + .14 * U, g - .60 * U)], "ffffff")                                   # glass glint
    box(c, xf + .56 * U, g - .55 * U, .14 * U, .03 * U, "a8402e", 4)                   # door handle
    # bumper + headlight
    box(c, xf - .02 * U, g - .30 * U, .30 * U, .10 * U, "c9ccd6", .03 * U)
    oval(c, xf + .07 * U, g - .40 * U, .035 * U, .03 * U, "fff2a8")
    if dent > 0:                                                                       # crumple where the palm is
        c.new_path(); I.ell(c, xf + .03 * U, dent_y, .06 * U * dent, .05 * U * dent)
        c.set_source_rgba(.25, .26, .3, .7); c.fill()
        for sd in (-1, 1):
            line(c, ((xf + .01 * U, dent_y + sd * .05 * U * dent), (xf + .12 * U, dent_y + sd * .09 * U * dent)),
                 "6b6f7c", 4)
    # wheels
    for wx in (.24, 1.95, 2.35):
        cx_, cy_ = xf + wx * U, g - .13 * U
        oval(c, cx_, cy_, .13 * U, .13 * U, "1e1f25")
        oval(c, cx_, cy_, .06 * U, .06 * U, "a7abb8")
        a = -t * 22 if not brake else 0
        line(c, ((cx_ + math.cos(a) * .02 * U, cy_ + math.sin(a) * .02 * U),
                 (cx_ + math.cos(a) * .055 * U, cy_ + math.sin(a) * .055 * U)), "5d6170", 5)
    if brake:
        oval(c, xf + 2.66 * U, g - .34 * U, .03 * U, .05 * U, "ff3b30")                # brake light
        halo(c, xf + 2.66 * U, g - .34 * U, .12 * U, .12 * U, "ff6a5c", .5)
    c.restore()


def _skid(c, t, xf, g, U, strength):
    """brake smoke + sparks streaming back from the locked wheels"""
    rnd = random.Random(5)
    for wx in (.24, 1.95, 2.35):
        for j in range(6):
            age = (t * 1.6 + j / 6) % 1
            px = xf + wx * U + age * .9 * U
            r = (.04 + .12 * age) * U
            c.new_path(); c.arc(px, g - r * .7, r, 0, math.tau)
            c.set_source_rgba(.92, .92, .95, .45 * (1 - age) * strength); c.fill()
        for j in range(5):
            a = rnd.uniform(-.5, -.1)
            L = rnd.uniform(.05, .16) * U
            sx = xf + wx * U - .1 * U
            line(c, ((sx, g - 4), (sx + math.cos(a) * L * -1, g - 4 + math.sin(a) * L)), "ffd66b", 3)


def _truck_scene(k, tm, close=False):
    """shared state: Ben (palm_stop at move time tm), truck front = palm until the hit, then stopped."""
    c = k.c
    h = hb("strong") * TRUCK_S
    x = 860
    import nv_fight as NF
    m = NF.palm_stop(min(tm, 2.6), x, RF_, h, d=1, stage=5, outfit="hoodie")
    U = h * 1.18
    px, py = m["hit_pt"]
    px = px + .6 * .028 * h - .04 * U            # v3 E4: cab front face touches the palm (palm ON the hood front)
    v = 1700.
    if tm < 1.0:
        xf = px + v * (1.0 - tm)
    else:
        xf = px
    age = tm - 1.0
    pitch = -.05 * math.exp(-max(age, 0) * 4.5) * math.sin(max(age, 0) * 9) if age > 0 else 0.
    return m, h, x, U, xf, pitch, age


def truck_stop(k):
    """Wide, low: the delivery truck screams down Main Street, smoke from the locked wheels, people jump back; Ben
    steps into the lane, drops into his stance, ONE palm out — slow motion on the impact: the truck stops dead,
    its back end lifts, the shock ring rolls along the road."""
    c, t = k.c, k.t
    uh = KT.hit_u(k)
    tm = KT.mt(k) - KT.mt(k, uh) + 1.0
    m, h, x, U, xf, pitch, age = _truck_scene(k, tm)
    for j, jx in enumerate((190, 290, 1120, 1250)):                       # pavement people flinch (clear of the
        fl = ease(seg(tm, .3 + .1 * j, .5 + .1 * j))                       # bench / fir tub, no sliding)
        KT.extra(k, j + 2, jx, F - 50, A.merge(idle(k, 1 if jx < 1000 else -1, "shock" if tm > .3 else "neutral"),
                 lean=-.06 * fl * (1 if jx < 1000 else -1),
                 reach={"r": (.18, -.98)} if j % 2 and tm > .5 else {}), .90)
    road(c, ease(seg(age, 0, .5)) if age > 0 else 0., m["front_foot"][0], RF_)
    if age < .1:
        KT.ghost_char(k, lambda i: truck(c, xf + i * 60, RF_ + 40, U, t - i / 30), 3, .25)
    truck(c, xf, RF_ + 40, U, t, pitch, brake=True, dent=ease(seg(age, 0, .15)) if age > 0 else 0, dent_y=m["hit_pt"][1],
          scared=True)
    if age < .2:
        _skid(c, t, xf, RF_ + 40, U, 1 - seg(age, 0, .2))
    KT.play_move(k, m)
    KT.land_dust(c, x - .3 * h, RF_, h, age, 1.)
    KT.impact(k, m["hit_pt"][0], m["hit_pt"][1], h * 1.2)


def asphalt_crack(k):
    """Closer: the palm flat on the crumpled bumper, the driver's eyes huge; the cracks run out from Ben's front foot;
    steam from the hood. Ben glances down at his hoodie — not a scratch — and grins."""
    c, t, p = k.c, k.t, k.p
    tm = 2.0 + k.u * .3
    m, h, x, U, xf, pitch, age = _truck_scene(k, tm)
    uh = KT.hit_u(k)
    road(c, .6 + .4 * ease(seg(k.u, uh - .05, uh + .4)), m["front_foot"][0], RF_)
    truck(c, xf, RF_ + 40, U, t, 0., brake=True, dent=1., dent_y=m["hit_pt"][1], scared=True)
    for j in range(5):                                                       # steam from under the hood
        a_ = (t * .7 + j / 5) % 1
        oval(c, xf + .3 * U + 30 * math.sin(j + t), RF_ + 40 - .9 * U - a_ * .5 * U, (.05 + .1 * a_) * U,
             (.04 + .08 * a_) * U, "f4f6fa")
    look_down = ease(seg(p, .55, .7))
    m = dict(m)
    m["cast"] = [dict(e, pose=dict(e["pose"], look=(.3, .2 + .7 * look_down), emo="happy" if p > .7 else "focused",
                                   root_y=e["pose"]["root_y"] + .006 * math.sin(t * 3)))
                 for e in m["cast"]]
    KT.play_move(k, m)
    KT.impact(k, m["front_foot"][0], RF_, h)


ACT = dict(garden_morning=garden_morning, ben_breath=ben_breath, beard_breakfast=beard_breakfast,
           haircut_backyard=haircut_backyard, dog_in_bag=dog_in_bag, at_first=at_first, jar_easy=jar_easy,
           sprint_win=sprint_win, dodgeball_catch=dodgeball_catch, dodgeball_handback=dodgeball_handback,
           maya_who=maya_who, ben_broom=ben_broom, maya_laughs=maya_laughs, no_locker=no_locker,
           girls_wave=girls_wave, maya_jealous=maya_jealous, bigger=bigger, window_cleaner_slip=window_cleaner_slip,
           wall_run=wall_run, catch_person=catch_person, phone_film=phone_film, views_counter=views_counter,
           gold_dragon=gold_dragon, trending=trending, tv_news=tv_news, truck_stop=truck_stop,
           asphalt_crack=asphalt_crack)


def overlay(c, shot, u, t, camera):
    if shot.stage == G:
        KT.snow_screen(c, t, camera, 45, alpha=.8)


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    e = ease(p)
    if a == "bigger":
        cam = dict(cam); cam["z"] = lerp(.85, 1.6, e); cam["cx"] = lerp(1200, GX, e); cam["cy"] = lerp(675, 340, e)
    if a == "window_cleaner_slip":
        cam = dict(cam); cam["cx"] = GX; cam["cy"] = lerp(200, 700, ease(seg(p, .3, 1))); cam["z"] = lerp(3.0, 1.3, ease(seg(p, .3, 1)))
    if a == "sprint_win":
        cam = dict(cam); cam["cx"] = lerp(500, 1900, ease(seg(p, 0, .2)))
    if a == "dodgeball_catch":
        cam = CM.handheld(cam, u, 3)
    if a in ("views_counter", "gold_dragon", "ben_breath"):
        cam = dict(cam); cam["z"] *= 1 + .08 * e
    if a == "catch_person":
        cam = CM.shake(cam, u, .25 * shot.duration + .35, 10, .3)
    return cam
