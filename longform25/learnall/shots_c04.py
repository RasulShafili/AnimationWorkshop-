"""c04 BIGGER — the storm, the spark, the blackout = TURN 3:11–4:12. School roof in the storm: Kyle and friends dare
him (point at the sky), "Easy.", the bolt hits the antenna → COPY 4 SPARK, Kyle drops his phone, nobody laughs; the
show-off fist → the spark jumps into the power lines → the town goes dark block by block; Main Street: the lights die,
the van slides into Mr. Patel's stand (anticipation → impact → hold), Patel and the last apple; Ben's hands; the news:
"Copy Kid. Hero, or hazard?" """
import math
import random

import cairo

import la_kit as KT
from la_kit import (rect, A, I, CA, FX, MV, B, act, extra, idle, talk, walking, seg, lerp, ease, eout, play_move, mv,
                    box, oval, poly, line, label, halo, gradient, text, sit_at, walk_to, walk_from)

RS, REN, MB, MC, ND = ("school_roof:storm", "school_roof_edge:night", "main_street:dusk+blackout",
                       "main_street:dusk+crash", "news_desk")
INSERTS = set()
AIR = set()

CUTS = [
    ("c04_n1", [B(RS, 1250, 700, .95, "roof_storm_ben", "wide"),
                B(RS, 650, 700, 1.25, "kyle_door", "full")], [("kyle and", .36)]),
    ("c04_n2", [B(RS, 600, 700, 1.4, "kyle_points", "full"),
                B(RS, 1250, 620, 1.7, "ben_looks_sky", "medium")], [("a dare", .74)]),
    ("c04_b1", [B(RS, 1250, 650, 1.8, "ben_easy", "medium", True)], None),
    ("c04_n3", [B(RS, 1600, 560, 1.0, "bolt_mast", "full"),
                B(RS, 1820, 380, 1.9, "mast_glow", "medium")], [("it is about", .4)]),
    ("c04_n4", [B(RS, 1300, 700, 1.7, "copy_spark", "full"),
                B(RS, 620, 720, 1.6, "kyle_drops_phone", "medium")], [("kyle drops", .68)]),
    ("c04_n4b", [B(RS, 620, 700, 1.35, "friends_lower", "full")], None),
    ("c04_n5", [B(RS, 1650, 600, 1.1, "show_off_fist", "full"),
                B(RS, 1900, 520, 1.1, "spark_lines", "full")], [("the spark", .45)]),
    ("c04_n6", [B(REN, 1700, 700, .9, "town_dark", "wide")], None),
    ("c04_n7", [B(MB, 420, 620, 1.3, "lights_die", "medium"),
                B(MB, 1250, 760, .95, "van_slide", "wide")], [("a delivery", .33)]),
    ("c04_n8", [B(MC, 1300, 760, .95, "wreck_wide", "wide"),
                B(MC, 1900, 980, 1.5, "fruit_road", "full"),
                B(MC, 1950, 760, 1.9, "patel_apple", "medium")], [("but forty", .25), ("mr patel", .68)]),
    ("c04_n9", [B(RS, 1300, 790, 2.2, "ben_hands", "medium")], None),
    ("c04_nw1", [B(ND, 1100, 640, 1.0, "news_hazard", "full", True)], None),
]

BX, FLR = 1300, 1005               # Ben's mark on the roof
KX, KF = 560, 990


def sc(y):
    return KT.sc_at(RS, y)


def ben_roof(k, pose, x=BX, y=FLR):
    return act(k, "BEN", x, y, pose, sc(y))


def kyle_gang(k, pose_k, pose_f=None, x=KX, y=KF, phones=True):
    """Kyle + two friends (greys/browns), phones up, at the roof door."""
    c = k.c
    for j, (dx, dy) in enumerate(((-150, -25), (130, 25))):
        pf = pose_f or A.merge(idle(k, 1, "smile"), reach={"l": (.22, -.82)}, look=(.6, -.1))
        rig = extra(k, 40 + j, x + dx, y + dy, pf, sc(y + dy), 1.78)
        if phones and "reach" in pf and pf["reach"].get("l"):
            KT.phone_held(c, rig, "l", CA.M(1.78) * sc(y + dy), "9fd3ff")
    rig = act(k, "KYLE", x, y, pose_k, sc(y))
    return rig


def open_door(k, angle):
    import la_sets_town as LT
    rect(k.c, 196, 517, 212, 403, "141a2e")
    LT.gate(k.c, LT.ROOF_DOOR, angle)


# ------------------------------------------------------------------ c04_n1 / n2 / b1
def roof_storm_ben(k):
    """Wide: rain on the school roof; Ben alone by the antenna, hood of clouds over the town."""
    ben_roof(k, A.merge(idle(k, 1, "neutral"), look=(.5, -.6)))


def kyle_door(k):
    """The roof door bangs open: Kyle and two friends step out, phones up, grinning."""
    c, u = k.c, k.u
    open_door(k, 1.25 * ease(seg(u, 0, .4)))
    x = min(KX, KT.walk_from(k, KT.hs(RS, KF) * 1.08, 330, 1, .6, t0=.35))   # foot-locked walk, stops at KX (laC QA)
    e = (x - 330) / (KX - 330)
    y = lerp(928, KF, e)
    pk = A.merge(walking(k, 1, .6, "smile") if x < KX else idle(k, 1, "smile"), reach={"l": (.22, -.82)}, look=(.8, 0))
    a = seg(u, .3, .55)                                  # they step out of the dark doorway (fade in at the threshold)
    if a < 1:
        c.push_group()
    pf = A.merge(walking(k, 1, .6, "smile"), reach={"l": (.22, -.82)}, look=(.6, -.1)) if x < KX else None
    rig = kyle_gang(k, pk, pose_f=pf, x=x, y=y)
    KT.phone_held(c, rig, "l", rig["h"], "9fd3ff")
    if a < 1:
        c.pop_group_to_source(); c.paint_with_alpha(a)


def kyle_points(k):
    """No words: all three point straight up at the black sky — a dare."""
    open_door(k, 1.25)
    up = ease(seg(k.p, 0, .22))
    pk = A.merge(A.reach_up(1, "smile", -1.1 * up - .5 * (1 - up)), look=(.3, -.8))
    pf = A.merge(A.reach_up(1, "smile", -1.05 * up - .5 * (1 - up)), look=(.3, -.7))
    kyle_gang(k, pk, pf, phones=False)


def ben_looks_sky(k):
    ben_roof(k, A.merge(idle(k, 1, "neutral"), look=(.3, -1.)))


def ben_easy(k):
    ben_roof(k, A.merge(talk(k, -1, "confident", .3), look=(-.8, 0)))


# ------------------------------------------------------------------ c04_n3 / n4 — the bolt → COPY 4 (SPARK)
TIP = (1935, 137)


def bolt(c, t, k_=1., x1=1935, y1=137, y0=-60, seed=None):
    rnd = random.Random(seed if seed is not None else int(t * 24))
    pts = [(x1 + rnd.uniform(-160, 160), y0)]
    for j in range(1, 9):
        q = j / 8
        pts.append((lerp(pts[0][0], x1, q) + rnd.uniform(-50, 50) * (1 - q), lerp(y0, y1, q)))
    pts[-1] = (x1, y1)
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    line(c, pts, "6f8fff", 26, .35 * k_)
    line(c, pts, "dff2ff", 9, k_)
    c.restore()
    halo(c, x1, y1, 260, 260, "cfe6ff", .8 * k_)


def bolt_mast(k):
    """CRACK — the bolt hits the antenna next to Ben; the mast glows white, sparks rain down; Ben flinches."""
    c, u = k.c, k.u
    th = AXH(k)
    flinch = math.sin(math.pi * seg(u, th, th + .8))
    ben_roof(k, A.merge(A.recoil(1), emo="shock", look=(.6, -.8), lean=-.08 * flinch), x=1720)
    if th - .05 < u < th + .8:
        k.post.append(lambda: bolt(c, k.t, 1 - seg(u, th + .45, th + .8)))
    if u > th:
        k.post.append(lambda: mast_sparks(c, u - th))
    KT.impact(k, *TIP, 300)


def AXH(k):
    return KT.hit_u(k, 0)


def mast_sparks(c, age):
    rnd = random.Random(9)
    for j in range(26):
        vx, vy = rnd.uniform(-260, 260), rnd.uniform(-120, 80)
        x, y = TIP[0] + vx * age, TIP[1] + vy * age + 900 * age * age
        if y < 1000:
            line(c, [(x, y), (x - vx * .03, y - (vy + 1800 * age) * .03)], "ffe9a8", 4, max(0, 1 - age / 1.4))
    for y in range(160, 960, 40):
        halo(c, 1935, y, 30, 22, "bfe0ff", max(0, .5 - age * .3))


def mast_glow(k):
    """Close on the white-hot mast top crackling in the rain (five times hotter than the Sun's surface)."""
    c = k.c
    fl = .6 + .4 * math.sin(k.t * 40)
    k.post.append(lambda: halo(c, *TIP, 240, 240, "e6f2ff", .7 * fl))
    k.post.append(lambda: halo(c, 1935, 320, 60, 220, "bfe0ff", .6 * fl))
    for j in range(6):
        k.post.append(lambda j=j: bolt(c, k.t + j, .35, 1935 + 120 * math.sin(j * 2 + k.t * 3), 360 + 60 * j, 140, seed=int(k.t * 20) + j))


def copy_spark(k):
    """COPY #4 — he looks straight into the light; chime; blue sparks crawl up his arms, the SPARK bar fills."""
    tt = KT.copy_t(k, .26)
    play_move(k, mv("transform_spark", tt, BX, FLR, KT.hb(sc(FLR)), 1))
    if tt < 4.2:
        k.post.append(lambda: halo(k.c, *TIP, 200, 200, "cfe6ff", .35 + .2 * math.sin(k.t * 30)))


def kyle_drops_phone(k):
    """Kyle's mouth falls open; the phone slips out of his hand and cracks on the wet roof."""
    c, u = k.c, k.u
    open_door(k, 1.25)
    rig = kyle_gang(k, A.merge(idle(k, 1, "shock"), reach={"l": (.2, -.6 + .2 * seg(k.p, .2, .4))}, look=(.8, -.2)),
                    A.merge(idle(k, 1, "shock"), reach={"l": (.22, -.8)}, look=(.8, -.2)))
    hx, hy = rig["hands"]["l"]
    e = seg(k.p, .3, .55)
    py = lerp(hy, KF - 8, e * e)
    c.save(); c.translate(hx + 30 * e, py); c.rotate(2.5 * e)
    box(c, -18, -30, 36, 60, "1d1f26", 6, 2); box(c, -14, -26, 28, 50, "9fd3ff" if e < 1 else "5a7a9a", 4, 0)
    if e >= 1:
        for a, b in (((-10, -20), (6, 4)), ((6, 4), (-4, 22)), ((6, 4), (12, -12))):
            line(c, [a, b], "ffffff", 2)
    c.restore()


def friends_lower(k):
    """Kyle's friends slowly lower their phones; no one laughs. Rain."""
    open_door(k, 1.25)
    lo = ease(seg(k.p, .1, .7))
    pf = A.merge(idle(k, 1, "shock"), reach={"l": (.22, -.82 + .35 * lo)}, look=(.8, -.1))
    c = k.c
    c.save(); c.translate(KX + 40, KF - 6); c.rotate(2.5)                 # his dropped phone, cracked, on the roof
    box(c, -18, -30, 36, 60, "1d1f26", 6, 2); box(c, -14, -26, 28, 50, "5a7a9a", 4, 0)
    for a, b in (((-10, -20), (6, 4)), ((6, 4), (-4, 22)), ((6, 4), (12, -12))):
        line(c, [a, b], "ffffff", 2)
    c.restore()
    kyle_gang(k, A.merge(idle(k, 1, "shock"), look=(.8, -.2), reach={}), pf)


# ------------------------------------------------------------------ c04_n5 / n6 — the spark → the power lines → dark
def show_off_fist(k):
    """Grinning, he lifts one crackling fist to show off (electric_punch)."""
    c = k.c
    up = ease(seg(k.p, .1, .45))
    rig = ben_roof(k, A.merge(idle(k, 1, "confident"), form="spark", blend=1, hands=dict(l="fist", r="fist"),
                              reach={"l": (.12, -.6 - .5 * up)}, look=(.4, -.6 * up)), x=1550)
    hx, hy = rig["hands"]["l"]
    k.post.append(lambda: FX.lightning(c, (hx, hy), (hx + 60 * math.sin(k.t * 7), hy - 120), 300, k.t, .7 * up))
    k.post.append(lambda: halo(c, hx, hy, 60, 60, "8befff", .6 * up))
    KT.bars(k, rig, 4)


def spark_lines(k):
    """The spark leaps from his fist to the power lines on the mast; blue fire races along the wires; a transformer
    pops."""
    c, u = k.c, k.u
    rig = ben_roof(k, A.merge(idle(k, 1, "shock"), form="spark", blend=1, reach={"l": (.3, -.95)}, look=(.6, -.8)), x=1650)
    hx, hy = rig["hands"]["l"]
    e = seg(u, 0, .35)
    if e < 1:
        FX.lightning(c, (hx, hy), (lerp(hx, 1935, e), lerp(hy, 530, e)), 300, k.t, 1)
    run = seg(u, .3, 1.6)
    for j in range(3):
        y0 = 505 + 24 * j
        x = lerp(1935, 2410, run)
        y = y0 + 55 * math.sin(math.pi * (x - 1935) / 475)
        k.post.append(lambda x=x, y=y: halo(c, x, y, 70, 50, "8befff", .8 * (1 - seg(u, 1.6, 2))))
    KT.impact(k, 2300, 560, 280)


def town_dark(k):
    """From the roof edge: the lit town below goes dark block by block, left to right."""
    c = k.c
    e = ease(seg(k.p, .1, .9))
    xcut = lerp(-300, 2700, e)
    g = cairo.LinearGradient(xcut - 260, 0, xcut + 60, 0)               # soft edge: blocks fade out, no hard mask line
    g.add_color_stop_rgba(0, .02, .03, .06, .62); g.add_color_stop_rgba(1, .02, .03, .06, 0)
    c.rectangle(-10, 420, 2420, 840); c.set_source(g); c.fill()
    for j in range(5):                                    # blocks popping out (flash at the edge)
        x = xcut - j * 90
        if 0 < x < 2400:
            halo(c, x, 700 + 60 * math.sin(j * 3), 50, 30, "ffe7a8", .25)


# ------------------------------------------------------------------ c04_n7 / n8 — Main Street
def lights_die(k):
    """The traffic light flickers green… and dies. Dusk, no light in any window."""
    from la_sets import asset
    from longform25.assetlib.street import traffic_light
    fl = k.p < .45 and int(k.t * 12) % 3 != 0
    if fl:
        asset(traffic_light, k.c, 100, 955, st=dict(color="green"), s=169)


VAN_STOP = 1190


def van_x(k):
    th = KT.hit_u(k, 0)
    if k.u >= th:
        return VAN_STOP
    e = k.u / th
    return lerp(-700, VAN_STOP, 1 - (1 - e) ** 1.6)


def van_slide(k):
    """The delivery van comes in fast, brakes too late (skid, tyre smoke), slides and SMASHES into PATEL'S stand:
    crates burst, fruit flies; Mr. Patel jumps back, unhurt."""
    import la_sets_town as LT
    from la_sets import asset
    from longform25.assetlib.vehicles import van
    c, u = k.c, k.u
    th = KT.hit_u(k, 0)
    x = van_x(k)
    hit = u >= th
    pr = A.merge(A.recoil(-1) if hit else idle(k, -1, "neutral"), emo="shock" if hit else "neutral", look=(-.7, 0))
    act(k, "PATEL", 1990 + (60 * ease(seg(u, th, th + .4)) if hit else 0), 1000, pr, KT.sc_at(MB, 1000))
    if hit:
        LT.crash_props(c, under=True)
    ang = -.03 * math.sin(math.pi * seg(u, th - .8, th)) if not hit else .0
    c.save(); c.translate(x, 986); c.rotate(ang); c.translate(-x, -986)
    asset(van, c, x, 986, st=dict(wheel_angle=-x / 40), s=177)
    if hit:
        LT.van_damage(c, x)
    LT.van_lights(c, x, 986, hazard=1 if int(k.t * 2.4) % 2 else .2)
    c.restore()
    if not hit and u > th - .9:                          # skid marks + tyre smoke
        line(c, [(x - 420, 992), (x - 120, 990)], "2a2a33", 7, .6)
        for j in range(4):
            halo(c, x - 300 - 60 * j, 960, 70, 40, "d9d4cc", .35)
    if hit:
        LT.crash_props(c)
    KT.impact(k, VAN_STOP + 450, 900, 380, kind="fruit")


def wreck_wide(k):
    """After: the van's nose in the stand, fruit everywhere; the driver climbs out, fine, hands up — nobody hurt."""
    from la_sets import asset
    sc_ = KT.sc_at(MC, 1040)
    x = max(1100, KT.walk_from(k, CA.M(1.75) * sc_, 1250, -1, .6, t0=.1 * k.dur))    # foot-locked (laC QA)
    extra(k, 50, x, 1040, A.merge(walking(k, -1, .6, "shock") if x > 1100 else A.shrug(-1), emo="shock"), sc_, 1.75)
    act(k, "PATEL", 2050, 1000, A.merge(A.hands_on_head(k.t, -1, "shock"), look=(-.6, .4)), KT.sc_at(MC, 1000))


def fruit_road(k):
    """Slow pan along forty years of fruit stand rolling across the road (oranges still rolling)."""
    c = k.c
    rnd = random.Random(3)
    for j in range(6):
        x = 1900 + j * 90 + 140 * k.u * (1 + j % 2)
        y = 1120 + j * 22
        import la_sets_town as LT
        LT.fruit(c, x, y, j % 3 == 0)


def patel_apple(k):
    """Mr. Patel stands in the middle of the mess holding the last apple, very still."""
    c = k.c
    s_ = KT.sc_at(MC, 1010)
    rig = act(k, "PATEL", 1950, 1010, A.merge(idle(k, -1, "sad"), reach={"l": (-.12, -.55)}, look=(-.2, .4)), s_)
    hx, hy = rig["hands"]["l"]
    import la_sets_town as LT
    c.save(); c.translate(hx, hy - 16); c.scale(1.6, 1.6); LT.fruit(c, 0, 0, True); c.restore()


# ------------------------------------------------------------------ c04_n9 / nw1
def ben_hands(k):
    """Rain on the roof: Ben's blue aura flickers out; he stares at his own hands."""
    c = k.c
    fade = 1 - seg(k.p, 0, .7)
    flick = (.6 + .4 * math.sin(k.t * 37)) * fade
    rig = ben_roof(k, A.merge(idle(k, 1, "sad"), form="spark", blend=flick, reach={"l": (.22, -.62), "r": (.3, -.6)},
                              look=(.5, .9)))
    KT.bars(k, rig, 4)


def news_hazard(k):
    """News desk: the anchor (a man, voice NEWS); behind him the dark town; lower third HERO OR HAZARD?"""
    c = k.c
    x, y, w, h = 1070, 227, 688, 387
    KT.set_picture(c, "school_roof_edge:night", x, y, w, h, (300, 300, 2000, 1125))
    rect(c, x, y, w, h, "05070f", .55)
    sit_at(k, "ANCHOR_M", ND, "anchor", 1, dict(emo="neutral", look=(-.3, 0)))
    def lower():
        box(c, 360, 990, 1500, 110, "ffffff", 8)
        box(c, 360, 990, 30, 110, "e0283c", 3)
        text(c, "COPY KID: HERO OR HAZARD?", 1110, 1045, 64, "1d1f26")
        box(c, 360, 920, 230, 62, "e0283c", 6)
        text(c, "LIVE", 475, 951, 40, "ffffff")
    k.post.append(lower)


def overlay(c, shot, u, t, camera):
    a = shot.action
    if shot.stage == RS:
        import la_sets_city as LC
        LC.rain(c, t)
        KT.rain_screen(c, t, 200, .30)
        if a in ("roof_storm_ben", "kyle_points", "ben_looks_sky"):
            KT.lightning_flash(c, u, (1.2,), .3)
    if a == "bolt_mast":
        import la_action as AX
        th = AX.hits(a, shot.duration)[0][0]
        KT.lightning_flash(c, u, (th - .03,), .7)


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "van_slide":
        cam = dict(cam); cam["cx"] = lerp(700, 1350, ease(seg(p, 0, .6)))
    if a == "fruit_road":
        cam = dict(cam); cam["cx"] = lerp(1700, 2050, ease(p))
    if a in ("mast_glow", "ben_hands"):
        cam = CM.handheld(cam, u, 3)
    return cam


ACT = dict(roof_storm_ben=roof_storm_ben, kyle_door=kyle_door, kyle_points=kyle_points, ben_looks_sky=ben_looks_sky,
           ben_easy=ben_easy, bolt_mast=bolt_mast, mast_glow=mast_glow, copy_spark=copy_spark,
           kyle_drops_phone=kyle_drops_phone, friends_lower=friends_lower, show_off_fist=show_off_fist,
           spark_lines=spark_lines, town_dark=town_dark, lights_die=lights_die, van_slide=van_slide,
           wreck_wide=wreck_wide, fruit_road=fruit_road, patel_apple=patel_apple, ben_hands=ben_hands,
           news_hazard=news_hazard)
