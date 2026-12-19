"""c08 RESOLUTION + MIRROR 8:31–9:26. Powers come back one a week — SPEED rebuilds Mr. Patel's stand (oranges thrown);
front row for Omar's second tryout (OMAR'S #1 FAN), Omar scores with his foot; Maya's 9-view video (Ben and Dad lose
the kite in a tree); Sunday: first ring, Ben + Dad rebuild the kite in the garage, Rosie holds the string;
the MIRROR = the hook angle again (school_roof_edge + HOOK_CAM): no wings, cereal, Dad beside him with a coffee, the
red kite flying above, one bar DAD 3 %; Rosie, Omar and Maya wave from the street; the final question, wide."""
import math
import random

import cairo

import la_kit as KT
import shots_c01 as C1
from la_kit import (rect, A, I, CA, FX, MV, B, act, extra, idle, talk, walking, seg, lerp, ease, eout, play_move, mv,
                    box, oval, poly, line, label, halo, gradient, text, sit_at)

MR, ST, FD, PK, KI, GN, RE = ("main_street+rebuilt", "stadium+occupied", "field", "park", "kitchen", "garage+nokite",
                              C1.RE)
INSERTS = {"maya_video"}
AIR = {"speed_rebuild"}
DAD_NOW = 2                    # the DAD bar through c08 until the mirror (3 %)

CUTS = [
    ("c08_n1", [B(MR, 1600, 760, 1.25, "speed_rebuild", "full"),
                B(MR, 1640, 780, 1.6, "patel_oranges", "full")], [("to rebuild", .55)]),
    ("c08_n2", [B(ST, 1200, 700, 1.05, "front_row_sign", "full"),
                B(FD, 1500, 860, 1.25, "omar_scores", "full")], [("omar scores", .5)]),
    ("c08_o1", [B(FD, 1450, 820, 1.9, "omar_funny", "medium", True)], None),
    ("c08_n2b", [B(PK, 1200, 675, .8, "maya_video", "close"),
                 B(PK, 1150, 760, 1.6, "maya_favourite", "medium")], [("it's her", .7)]),
    ("c08_n3", [B(KI, 1200, 760, 1.5, "first_ring", "medium"),
                B(GN, 1150, 760, 1.35, "rebuild_kite", "full")], [("he and dad", .42)]),
    ("c08_n4", [B(RE, *C1.HOOK_CAM, "mirror_roof", "full"),
                B(RE, 1200, 700, .85, "mirror_below", "wide")], [("dad climbed", .66)]),
    ("c08_d1", [B(RE, 1140, 430, 1.9, "dad_scared", "medium", True)], None),
    ("c08_b1", [B(RE, 1100, 440, 2.05, "ben_stay", "medium", True)], None),
    ("c08_n5", [B(RE, 1400, 300, 1.35, "kite_above", "full"),
                B(RE, 990, 330, 1.8, "dad_three", "close")], [("over ben's", .45)]),
    ("c08_n6", [B(RE, 1200, 640, .85, "final_wide", "wide")], None),
]


# ------------------------------------------------------------------ main street: the stand, rebuilt with SPEED
def speed_rebuild(k):
    """Gold blur: Ben (SPEED back, gold legs) zips between the lumber pile and the stand — crates stack themselves,
    the awning snaps open; Mr. Patel turns his head left-right-left; Omar paints the sign, unhurried."""
    c = k.c
    sc = KT.sc_at(MR, 1000)
    h = KT.hb(sc)
    act(k, "PATEL", 2150, 1010, A.merge(idle(k, -1, "shock"), look=(-.6 * math.cos(k.t * 4), 0)), KT.sc_at(MR, 1010))
    act(k, "OMAR", 1230, 1000, A.merge(idle(k, 1, "happy"), reach={"l": (.2, -.95)}, look=(.5, -.6)), sc)
    om = k.rigs["OMAR"]["hands"]["l"]
    line(c, [om, (om[0] + 18, om[1] - 40)], "8a5a3a", 6)                 # brush on the sign's lower edge
    box(c, om[0] + 10, om[1] - 52, 18, 16, "268567", 3, 0)
    rnd = random.Random(5)
    for j in range(9):                                                  # crates appear one by one
        if k.p > .1 + .08 * j:
            x = 1330 + (j % 3) * 175
            y = 1000 - (j // 3) * 70
            box(c, x - 80, y - 66, 160, 66, "c98a4c", 6, 3)
            line(c, [(x - 70, y - 33), (x + 70, y - 33)], "a46a34", 3)
    ph = (k.u * 1.7) % 2
    d = 1 if ph < 1 else -1
    x = lerp(1380, 2050, ease(ph if ph < 1 else 2 - ph))
    p = A.merge(walking(k, d, 1.6, "confident", run=True), form="speed", blend=1)
    rig = act(k, "BEN", x, 1015, p, sc)
    for j in range(5):                                                  # speed streaks behind him
        yy = 1015 - (.2 + .14 * j) * h
        line(c, [(x - d * (60 + 70 * j), yy), (x - d * (360 + 60 * j), yy)], "ffd23f", 10 - j, .7)
    KT.bars(k, rig, 1, dad=DAD_NOW)


def patel_oranges(k):
    """Done: the new PATEL'S stand; Mr. Patel tosses oranges — Ben catches one, Omar's bonks his head (comedy)."""
    c = k.c
    sc = KT.sc_at(MR, 1000)
    u = k.u
    rp = act(k, "PATEL", 2000, 1005, A.merge(talk(k, -1, "happy", .3), reach={"r": (-.3, -.62 - .25 * math.sin(
        math.pi * seg(u, .2, .6)))}, look=(-.7, -.1)), KT.sc_at(MR, 1005))
    rb = act(k, "BEN", 1560, 1000, A.merge(idle(k, 1, "happy"), reach={"l": (.26, -.7)}, look=(.7, -.3)), sc)
    ro = act(k, "OMAR", 1380, 1000, A.merge(idle(k, 1, "happy" if u < 1.6 else "shock"), look=(.7, -.5)), sc)
    import la_sets_town as LT
    a = rp["hands"]["r"]
    for j, (tgt, t0) in enumerate(((rb["hands"]["l"], .4), (ro["head"][:2], 1.0))):
        e = seg(u, t0, t0 + .7)
        if 0 < e < 1:
            x = lerp(a[0], tgt[0], e)
            y = lerp(a[1], tgt[1], e) - 160 * math.sin(math.pi * e)
            c.save(); c.translate(x, y); c.scale(1.6, 1.6); LT.fruit(c, 0, 0); c.restore()
        elif e >= 1 and j == 0:
            hx, hy = rb["hands"]["l"]
            c.save(); c.translate(hx, hy - 12); c.scale(1.6, 1.6); LT.fruit(c, 0, 0); c.restore()
        elif e >= 1 and j == 1:
            fx = ro["head"][0] - 60 * seg(u, t0 + .7, t0 + 1.4)
            fy = lerp(ro["head"][1], 1000 - 10, ease(seg(u, t0 + .7, t0 + 1.2)))
            c.save(); c.translate(fx, fy); c.scale(1.6, 1.6); LT.fruit(c, 0, 0); c.restore()
            if seg(u, t0 + .7, t0 + .9) < 1:
                KT.impact(k, ro["head"][0], ro["head"][1] - ro["head"][2], 300, kind="fruit")
    KT.bars(k, rb, 1, dad=DAD_NOW)


# ------------------------------------------------------------------ Omar's second tryout
def seat_extra(k, key, i, d, pose):
    import la_sets as LS
    sx, sy = LS.MARKS["stadium"]["seats"][key]
    h = (1080 - sy) / (I.SEAT_HEIGHT + .034)
    p = MV.seated(d)
    p.update(seat_contact=1.)
    p.update(pose)
    MV._mq_seat(k.c, sx - .16 * h, sx + .14 * h, 1080 - I.SEAT_HEIGHT * h)
    with KT.no_rec():
        I.draw_char(k.c, CA.extra(i), sx + d * .133 * h, 1080, h, KT.finish(k, "S%d" % i, p), k.t)


def front_row_sign(k):
    """Front row, seat 4: Ben (no powers showing) holds up OMAR'S #1 FAN with both hands; fans around him clap."""
    import la_sets_city as LC
    for j, (key, d) in enumerate((("seat1", 1), ("seat2", 1), ("seat7", -1), ("seat8", -1))):
        seat_extra(k, key, 120 + j, d, dict(emo="happy", look=(d * .3, -.2), mouth=.5 * abs(math.sin(k.t * 6 + j)),
                                             reach={"l": (d * .1, -.6 - .05 * abs(math.sin(k.t * 7 + j))),
                                                    "r": (d * .16, -.6 - .05 * abs(math.sin(k.t * 7 + j)))}))
    bob = .03 * abs(math.sin(k.t * 5))
    rig = sit_at(k, "BEN", ST, "seat4", 1, dict(emo="happy", look=(.25, -.1), mouth=.6 * abs(math.sin(k.t * 6)),
                                                reach={"l": (.08, -.6 - bob), "r": (.34, -.6 - bob)}))
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    cx, cy = (lx + rx) / 2, max(ly, ry) + 40
    s = .55 * rig["h"] / 354
    c = k.c
    c.save(); c.translate(cx, cy); c.scale(s, s); LC.fan_sign(c, 0, 0); c.restore()
    KT.bars(k, rig, 1, dad=DAD_NOW)


def omar_scores(k):
    """Field: Omar runs up and strikes it — with his FOOT — low into the corner; the net balloons; arms up."""
    c, u = k.c, k.u
    sc = KT.sc_at(FD, 1100)
    h = CA.height("OMAR") * sc
    tk = k.dur * .3
    if u < tk + .5:
        p = A.merge(idle(k, 1, "focused"), look=(.8, -.1), motion_yaw=.95)
        kk = math.sin(math.pi * seg(u, tk - .2, tk + .25))
        p["ankles"] = {"l": (.06 + .2 * kk, -.04 - .08 * kk), "r": (-.05, -.04)}
    else:
        p = A.merge(A.cheer(k.t, 1), look=(.5, -.4))
    act(k, "OMAR", 1300, 1100, p, sc)
    gx, gy = 2120, 960
    e = seg(u, tk, tk + .55)
    if e <= 0:
        KT.ball(c, 1300 + .14 * h, 1100 - .05 * h, .06 * h, 0)
    elif e < 1:
        KT.ball(c, lerp(1300 + .14 * h, gx, e), lerp(1100 - .05 * h, gy, e) - 60 * math.sin(math.pi * e), .06 * h, u * 12)
    else:
        bulge = math.exp(-(u - tk - .55) * 4)
        KT.ball(c, gx + 40 * (1 - bulge), gy + 30, .06 * h, 0)
        for j in range(6):
            line(c, [(gx - 20 + 12 * j, gy - 110), (gx + 30 + 40 * bulge + 10 * j, gy - 20), (gx - 20 + 12 * j, gy + 70)],
                 "ffffff", 3, .7)
        if u - tk - .55 < .3:
            KT.impact(k, gx, gy, 300, kind="dust")


def omar_funny(k):
    """Omar, grinning at us, ball under his arm: "Still funny. Slightly less bad." """
    sc = KT.sc_at(FD, 1100)
    rig = act(k, "OMAR", 1450, 1100, A.merge(talk(k, -1, "happy", .5), reach={"r": (-.2, -.5)}, look=(-.3, 0)), sc)
    hx, hy = rig["hands"]["r"]
    KT.ball(k.c, hx - 20, hy - 10, .06 * CA.height("OMAR") * sc, 0)


# ------------------------------------------------------------------ Maya's 9-view video
def tree_scene(c, bx, t):
    vx, vy, vw, vh = bx
    gradient(c, vx, vy, vw, vh, "9fd3ff", "e7f5ff")
    rect(c, vx, vy + vh * .78, vw, vh * .22, "8cc66b")
    tx, ty = vx + vw * .58, vy + vh * .78
    line(c, [(tx, ty), (tx, ty - vh * .35)], "8a5a3a", vw * .04)
    for dx, dy, r in ((0, -.5, .2), (-.13, -.4, .15), (.14, -.42, .16), (0, -.33, .17)):
        oval(c, tx + dx * vw, ty + dy * vh, r * vw * .5, r * vw * .45, "5fae4f", 3)
    KT.kite(c, tx + .06 * vw, ty - .5 * vh, "kite_new", vw / 2400 * 1.3, .6 + .05 * math.sin(t * 3))
    for j, (who, x0) in enumerate((("BEN", .3), ("DAD", .4))):
        hh = vh * (.36 if who == "BEN" else .4)
        p = A.merge(A.pull(t + j, 1, "happy"), look=(.6, -.7))
        p["mouth"] = .7 * abs(math.sin(t * 8 + j))
        with KT.no_rec():
            r = I.draw_char(c, CA.CAST[who], vx + x0 * vw, ty, hh, p, t)
    line(c, [(vx + .33 * vw, ty - .2 * vh), (tx + .06 * vw, ty - .45 * vh)], "f4efe6", 2)


def maya_video(k):
    """Insert: Maya's phone — the video of Ben and Dad tugging the red kite out of a tree, laughing. 9 views."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "fff0f5", "e6f0ff")
    r = KT.phone_body(c, 1200, 690, 700, 1240, sleeve=False)
    KT.video_screen(c, r, "9", "ME AND DAD vs. TREE", k.t, lambda cc, bx: tree_scene(cc, bx, k.t))
    sx, sy, sw, sh = r
    if k.p > .5:                                                          # Maya's heart reaction
        e = seg(k.p, .5, .7)
        oval(c, sx + sw * .86, sy + sh * .8 - 60 * e, 34 * e, 30 * e, "e0283c", 0, 1, out=False)


def maya_favourite(k):
    """Park bench: Maya watches it again, laughing, the phone close to her face."""
    c = k.c
    rig = sit_at(k, "MAYA", PK, "omar", 1, dict(emo="happy", look=(.4, .5), mouth=.6 * abs(math.sin(k.t * 7)),
                                                reach={"r": (.24, -.62), "l": (.18, -.56)}))
    KT.phone_held(c, rig, "r", rig["h"], screen="9fd3ff")


# ------------------------------------------------------------------ Sunday: first ring, the kite rebuilt
def first_ring(k):
    """Kitchen, Sunday: the phone rings once — Ben answers before the second ring, smiling."""
    sc = KT.sc_at(KI, 1180)
    m = mv("phone", min(k.u * .9, 1.6), 1150, 1180, KT.hb(sc), 1, action="answer")
    play_move(k, m, pose_add={"BEN": {"emo": "happy"}})
    if k.u < .5:
        hx, hy = k.rigs["BEN"]["hands"]["r"] if "r" in k.rigs["BEN"]["hands"] else k.rigs["BEN"]["hands"]["l"]
        for j in range(3):
            line(k.c, [(hx + 40 + 16 * j, hy - 60 - 10 * j), (hx + 52 + 16 * j, hy - 90 - 10 * j)], "ffd23f", 4)
    KT.bars(k, k.rigs["BEN"], 1, dad=DAD_NOW)


def rebuild_kite(k):
    """Garage: Ben and Dad at the bench, gluing new red paper onto the burnt wing; Rosie holds the string, bored-happy."""
    c = k.c
    sc = KT.sc_at(GN, 1120)
    kx, ky = 1090, 790
    rb = act(k, "BEN", 960, 1120, A.merge(idle(k, 1, "focused"), reach=dict(l=A.to_reach(960, 1120, KT.hb(sc),
                                                                                          (kx - 70, ky + 20))),
                                          look=(.6, .5)), sc)
    hd = CA.height("DAD") * sc
    rd = act(k, "DAD", 1290, 1120, A.merge(talk(k, -1, "smile", .25), reach=dict(r=A.to_reach(1290, 1120, hd,
                                                                                        (kx + 40, ky + 10 + 8 * math.sin(k.t * 2)))),
                                         look=(-.6, .5)), sc)
    KT.kite(c, kx, ky, "kite_new" if k.p > .55 else "kite_burnt", .55, -1.35)
    if k.p <= .55:                                                       # the new sheet, pressed down
        e = ease(seg(k.p, .1, .55))
        hx, hy = rd["hands"]["r"]
        poly(c, [(hx - 60, hy - 10), (hx + 30, hy - 40 + 20 * e), (hx + 40, hy + 30), (hx - 40, hy + 40)], "f33b46", 2)
    rr = act(k, "ROSIE", 1560, 1120, A.merge(idle(k, -1, "smile"), reach={"r": (-.22, -.55)}, look=(-.6, .3)), sc)
    sx, sy = rr["hands"]["r"]
    line(c, [(sx, sy), ((sx + kx) / 2, (sy + ky) / 2 + 80), (kx, ky + 60)], "f4efe6", 2, .9)
    KT.bars(k, rb, 1, dad=DAD_NOW)


# ------------------------------------------------------------------ THE MIRROR (= the hook angle)
DAD_X = 1265


def dad_sit(k, emo="smile", look=(-.7, .1), talk_=False, mug=True):
    """Dad on the cornice beside Ben, legs over the edge like his son, a coffee mug in his near hand."""
    s = C1.HB / CA.height("BEN")
    h = CA.height("DAD") * s
    fl = C1.HOOK_SEAT[1] + I.SEAT_HEIGHT * h
    p = MV.seated(-1)
    sip = .02 * math.sin(k.t * 1.2)
    p.update(seat_contact=1., emo=emo, look=look, reach={"r": (-.2, -.56 - sip), "l": (-.14, -.6)}, lean=-.02 + sip)
    if talk_:
        p["mouth"] = KT.mouth_of(k, "DAD") or .4 * abs(math.sin(k.t * 8))
    MV._mq_seat(k.c, DAD_X - .14 * h, DAD_X + .16 * h, C1.HOOK_SEAT[1])
    rig = act(k, "DAD", DAD_X - .133 * h, fl, p, s)
    if mug:
        hx, hy = rig["hands"]["r"]
        box(k.c, hx - 20, hy - 46, 40, 46, "f4efe6", 6, 3)
        line(k.c, [(hx - 22, hy - 36), (hx - 34, hy - 26), (hx - 22, hy - 14)], "f4efe6", 5)
        for j in range(2):
            line(k.c, [(hx - 6 + 12 * j, hy - 56), (hx - 2 + 12 * j + 6 * math.sin(k.t * 3 + j), hy - 90)],
                 "ffffff", 3, .45)
    return rig


def sky_kite(k, x=1560, y=150, s=.33, string_to=(1900, 1400)):
    k.post.append(lambda: KT.kite_sky(k.c, x + 30 * math.sin(k.t * .7), y + 14 * math.sin(k.t * 1.1), s, k.t, string_to))


def mirror_roof(k, dad=3):
    """THE HOOK ANGLE again: Ben on the cornice, NO wings, cereal; Dad beside him with a coffee; the red kite above;
    one bar over his head: DAD 3 %."""
    sky_kite(k)
    C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, wings=False, bars=False)
    KT.bars(k, k.rigs["BEN"], 0, dad=dad)
    dad_sit(k)


def friends_below(k, wave=1.):
    """Rosie (kite string), Omar and Maya on the street far below, waving up."""
    s = 58 / CA.height("BEN")                 # street people on this plate are ~45 px (3 floors down, far)
    for j, (who, x) in enumerate((("ROSIE", 1872), ("OMAR", 1822), ("MAYA", 1925))):
        w = abs(math.sin(k.t * 5 + j))
        p = A.merge(idle(k, -1, "happy"), look=(-.3, -.95),
                    reach={"l": (-.1 - .08 * w * wave, -1.0)} if who != "ROSIE" else {"r": (-.16, -.7)})
        act(k, who, x, 1252, p, s)


def mirror_below(k):
    """Wide: the school from the street side — two small figures on the roof edge, the kite string running down to
    Rosie's hand; Omar and Maya wave up."""
    friends_below(k)
    rr = k.rigs["ROSIE"]["hands"]["r"]
    sky_kite(k, 1500, 160, .4, rr)
    C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, wings=False, bars=False, tt=k.t * .5)
    dad_sit(k)
    KT.bars(k, k.rigs["BEN"], 0, dad=3)


def dad_scared(k):
    """Two-shot on the edge: Dad, a little pale, mug in both hands: "Still scared of heights?" """
    sky_kite(k, 1500, 120, .3)
    C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, wings=False, bars=False, tt=2.0 + .05 * math.sin(k.t))
    KT.bars(k, k.rigs["BEN"], 0, dad=3)
    dad_sit(k, "neutral", (-.8, .2), talk_=True)


def ben_stay(k):
    """Ben, looking down at the street, then at Dad: "Terrified. Stay." """
    C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, wings=False, bars=False, tt=2.0 + .06 * math.sin(k.t * 1.3))
    KT.bars(k, k.rigs["BEN"], 0, dad=3)
    dad_sit(k, "smile", (-.8, .05 * math.sin(k.t)))


def kite_above(k):
    """Tilt up: the red kite, both halves red, tail fluttering, high over the roof."""
    sky_kite(k, 1450, 200, .5, (1900, 1400))
    C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, wings=False, bars=False, tt=k.t * .5)
    dad_sit(k, "happy", (.3, -.9))


def dad_three(k):
    """Close on the halo: one bar — DAD — ticks from 2 to 3 %, a soft chime."""
    C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, wings=False, bars=False, tt=2.0 + .05 * math.sin(k.t))
    rig = k.rigs["BEN"]
    up = k.p > .35
    KT.bars(k, rig, 0, dad=3 if up else 2)
    if up:
        e = seg(k.p, .35, .6)
        hx, hy, r = rig["head"]
        y = hy - r - .104 * C1.HB + .033 * C1.HB
        k.post.append(lambda: halo(k.c, hx, y, 140 + 80 * e, 30 + 20 * e, "fff2b0", .45 * (1 - e)))
    dad_sit(k, mug=True)


def final_wide(k):
    """The question, wide: the school, the two on the edge, the kite, the friends below; the camera rises slowly."""
    friends_below(k, .6)
    rr = k.rigs["ROSIE"]["hands"]["r"]
    sky_kite(k, 1500, 150, .4, rr)
    C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, wings=False, bars=False, tt=k.t * .5)
    dad_sit(k)
    KT.bars(k, k.rigs["BEN"], 0, dad=3)


def move(cam, shot, u):
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "kite_above":                                # tilt up from the two of them to the kite
        cam = dict(cam); cam["cy"] = lerp(420, 260, ease(p)); cam["cx"] = lerp(1200, 1420, ease(p))
    if a == "final_wide":                                # slow rise and pull back
        cam = dict(cam); cam["cy"] = lerp(700, 560, ease(p)); cam["z"] = lerp(.92, .82, ease(p))
    if a == "speed_rebuild":
        cam = dict(cam); cam["cx"] = 1560 + 30 * math.sin(u * 3)
    return cam


ACT = dict(speed_rebuild=speed_rebuild, patel_oranges=patel_oranges, front_row_sign=front_row_sign,
           omar_scores=omar_scores, omar_funny=omar_funny, maya_video=maya_video, maya_favourite=maya_favourite,
           first_ring=first_ring, rebuild_kite=rebuild_kite, mirror_roof=mirror_roof, mirror_below=mirror_below,
           dad_scared=dad_scared, ben_stay=ben_stay, kite_above=kite_above, dad_three=dad_three, final_wide=final_wide)
