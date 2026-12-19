"""c06 COST — a million comments; Omar says go say sorry, Ben refuses; the second night through the gate; Master Jun won't
look up; another thousand years alone on the mountain (hair + beard grow, nobody says his name); he walks past Omar
and his two hot chocolates; Rosie's 15th birthday, Ben on the roof, the bracelet is gone; the cake freezes."""
import math
import random

import cairo

import nv_action as AX
import nv_fight as NF
import nv_kit as KT
from nv_kit import (A, I, CA, MQ, MV, B, act, ben, hb, H, idle, talk, walking, seg, ease, eout, lerp,
                    box, oval, poly, line, label, halo, gradient)

K, BR, HW, GN, VW, MT, G, RF, BN = ("kitchen", "bedroom", "school_hallway", "garden_gate:night", "valley_wide",
                                    "mountain_top", "garden_gate", "roof_night", "bedroom:night")
F = 1120
GF = 1180
RFF = 1150

CUTS = [
    ("c06_n1", [B(K, 1200, 675, 1.0, "comments_flood", "close"),
                B(BR, 1250, 740, 1.6, "ben_scrolls", "medium")], [("ben stops", .6)]),
    ("c06_o1", [B(HW, 1000, 740, 1.8, "omar_say_sorry", "medium", True)], None),
    ("c06_b1", [B(HW, 1350, 720, 2.0, "ben_not_wrong", "medium", True)], None),
    ("c06_n2", [B(BN, 1150, 900, 1.5, "training_pushup", "full"),
                B(GN, 1472, 880, 1.6, "gate_second_night", "full")], [("so on the second", .4)]),
    ("c06_n3", [B(VW, 900, 900, 1.5, "hana_ignores", "full"),
                B(VW, 850, 960, 1.7, "broom_feet", "medium")], [("he doesn't", .55)]),
    ("c06_n4", [B(MT, 1200, 700, .9, "mountain_alone", "wide"),
                B(MT, 1150, 1100, 1.7, "training_alone", "medium"),
                B(MT, 1150, 760, 2.5, "nobody_name", "close")], [("another", .3), ("nobody says", .72)]),
    ("c06_n4b", [B(MT, 1020, 900, 1.6, "ice_punch", "medium"),
                 B(MT, 1100, 860, 1.15, "peak_run", "full"),
                 B(MT, 1450, 880, 1.35, "storm_fight", "full")], [("he runs", .33), ("he fights", .66)]),
    ("c06_n5", [B(G, 1250, 820, 1.5, "omar_waits", "full"),
                B(G, 1250, 800, 1.25, "walks_past", "full")], [("ben walks", .6)]),
    ("c06_o2", [B(G, 1000, 780, 1.7, "omar_its_me", "medium", True)], None),
    ("c06_b2", [B(G, 880, 760, 1.6, "ben_have_we_met", "medium", True)], None),
    ("c06_n6", [B(G, 1050, 940, 1.8, "omar_cups_down", "medium"),
                B(G, 900, 820, 1.0, "omar_walks_home", "wide")], [("and walks", .5)]),
    ("c06_n7", [B(K, 1150, 760, 1.7, "rosie_bakes", "medium"),
                B(K, 1200, 675, 1.0, "candles_lit", "close")], [("two candles", .58)]),
    ("c06_n8", [B(RF, 1200, 760, .95, "roof_practice", "wide"),
                B(RF, 1200, 760, 2.3, "ben_cant_remember", "close")], [("he can't", .55)]),
    ("c06_n9", [B(RF, 1650, 900, 1.25, "ladder_climb", "full"),
                B(K, 1200, 675, 1.0, "bracelet_gone", "close"),
                B(MT, 1150, 890, 2.4, "bracelet_snaps", "close")], [("she looks", .3), ("it snapped", .72)]),
    ("c06_r1", [B(RF, 1350, 760, 2.2, "rosie_somebody_else", "close", True)], None),
    ("c06_n10", [B(RF, 1400, 920, 1.85, "cake_left", "medium"),
                 B(RF, 1400, 1020, 2.8, "cake_frozen", "close")], [("by morning", .45)]),
]


def strong(k, x, floor, pose, scale=1., **kw):
    return ben(k, "strong", x, floor, pose, scale, **kw)


def phone(c, hand, s=1., ang=-.2):
    import shots_c02 as C02
    C02.phone(c, hand, s, ang)


# ------------------------------------------------------------------ c06_n1 / o1 / b1
COMMENTS = ["DRAGON WARRIOR = LEGEND", "REMATCH!!!", "he cheated", "best video ever", "poor Leo :(",
            "who trained him??", "REMATCH NOW", "GOAT", "that wrist...", "I want his arms", "fake", "hero!!"]


def comments_flood(k):
    """Insert: his phone — comments pouring in, hearts and red flags; the counter rolls past one million."""
    c, p, t = k.c, k.p, k.t
    gradient(c, 0, 0, 2400, 1350, "232838", "151824")
    x, y, w, h = 860, 190, 680, 990                    # C5: whole phone in frame (counter was cut)
    box(c, x - 26, y - 26, w + 52, h + 52, "1e2028", 64)
    box(c, x, y, w, h, "f4f6fa", 30)
    box(c, x, y, w, 130, "1d2a4a", 30)
    n = int(1_000_000 * ease(seg(p, 0, .85)))
    label(c, f"{n:,} comments", x + w / 2, y + 85, 44, "ffffff")
    c.save(); c.rectangle(x, y + 130, w, h - 130); c.clip()
    off = (t * 420) % 150
    for j in range(10):
        yy = y + 150 + j * 150 - off
        txt = COMMENTS[(j + int(t * 420 / 150)) % len(COMMENTS)]
        box(c, x + 24, yy, w - 48, 128, "ffffff", 16)
        oval(c, x + 80, yy + 64, 36, 36, "1b1820")
        label(c, txt, x + 380, yy + 76, 34, "e0283c" if "REMATCH" in txt else "1d1f26")
    c.restore()
    for j in range(6):                                   # hearts floating up the right side
        hy = y + h - ((t * 300 + j * 180) % h)
        oval(c, x + w + 60 + 20 * math.sin(t * 3 + j), hy, 18, 16, "ff5f8a")


def ben_scrolls(k):
    """His bedroom: Ben scrolling, thumb flicking, face lit by the phone; he drops it onto the bed."""
    c, p = k.c, k.p
    drop = seg(p, .7, .85)
    rig = strong(k, 1250, F, A.merge(idle(k, -1, "neutral" if p < .5 else "angry"), motion_yaw=-.3, look=(-.2, .8),
                                    reach={"l": (lerp(-.18, -.14, drop), lerp(-.62, -.47, drop)),     # hands go down
                                           "r": (lerp(-.08, .14, drop), lerp(-.66, -.47, drop))}))     # to his sides
    if drop < 1:
        hx, hy = rig["hands"]["l"]
        phone(c, (hx, hy), 1.0)
        halo(c, rig["head"][0] - 30, rig["head"][1], 120, 120, "bfe0ff", .25)
    else:
        box(c, 1060, 965, 60, 30, "2a2d36", 6)            # the phone on the bed


def omar_say_sorry(k):
    act(k, "OMAR", 900, F, A.merge(talk(k, 1, "sad", .45), motion_yaw=.35, look=(.7, -.2),
                                    reach={"r": (.28, -.62)}))
    strong(k, 1350, F, A.merge(A.arms_crossed(-1, "neutral"), look=(-.5, 0)))


def ben_not_wrong(k):
    strong(k, 1400, F, A.merge(A.arms_crossed(1, "angry"), motion_yaw=.3, look=(.6, -.1)))
    act(k, "OMAR", 1070, F, A.merge(idle(k, 1, "sad"), look=(.7, -.2)))       # v2: whole head in frame


# ------------------------------------------------------------------ c06_n2 / n3 / n4 second trip
def training_pushup(k):
    """Night, his bedroom: push-ups on the rug, faster and faster — he wants to be untouchable."""
    m = MV.training_pushup((k.u * 1.4) % 2.0, 1000, F, hb("strong"), d=1, stage=5, outfit="hoodie")
    KT.play_move(k, m, drop_under=True)


def gate_second_night(k):
    """The gate glows again; Ben in the hoodie walks into the light without looking back."""
    import shots_c01 as C01
    c, p = k.c, k.p
    C01.gate_glow(c, k.t, 1.3)
    # C5: depth scale (horizon ~868) so he fits the 192 px gate when his feet reach its sill; fades into the light
    # v3 E7: feet reach the threshold (base 975) inside the opening, then he walks on THROUGH it (y → 952, behind
    # the gate plane: hedge + posts redrawn over him) and fades into the light
    x, w_ = KT.walk_to(k, hb("strong") * .58, 1472, 1, .55, t_stop=k.dur * .66)
    q = I.clamp((x - 1180) / (1472 - 1180))
    y = lerp(1075, 975, q) - 23 * ease(seg(p, .66, .92))
    inside = p > .66
    sc = KT.garden_scale("strong", y)
    a = 1 - seg(p, .84, .97)
    if a < 1:
        c.push_group()
    ben(k, "strong", x, y, A.merge(walking(k, 1, .55, "neutral") if (w_ or inside) else idle(k, 1, "neutral"), face=0.),
        sc, view="back")
    if a < 1:
        c.pop_group_to_source(); c.paint_with_alpha(a)
    if y < 975:
        KT.gate_occlude(k)
        halo(c, 1472, 880, 160, 170, "ffd6e8", .6 * math.sin(math.pi * seg(p, .75, 1)))


def hana_ignores(k):
    """Valley: Ben (robe) bows and speaks; Hana keeps sweeping past him and doesn't look up."""
    KT.parallax(k)
    import shots_panda as PN
    PN.hana_ignores(k)                                # PANDA: the old panda eats beside Jun
    p = k.p
    bow = ease(seg(p, .1, .3)) * (1 - ease(seg(p, .6, .8)))
    ben(k, "strong_robe", 760, 1182, A.merge(talk(k, 1, "sad", .3), motion_yaw=.45, lean=.25 * bow, look=(.6, .4)), .99)
    import shots_c03 as C03
    hx = 1200 - 45 * ease(p)                              # small shuffle while sweeping (no foot slide)
    act(k, "JUN", hx, 1182, C03.sweep_pose(k, -1, "neutral"), .97)


def broom_feet(k):
    """Close: her broom sweeps the petals right over his feet; she never looks up."""
    KT.parallax(k)
    ben(k, "strong_robe", 700, 1182, A.merge(idle(k, 1, "sad"), look=(.5, .8)), .99)
    import shots_c03 as C03
    act(k, "JUN", 1000 - 60 * k.p, 1182, A.merge(C03.sweep_pose(k, -1, "neutral", 1.4), look=(-.3, .95)), .97)  # eyes on the floor


def mountain_alone(k):
    """Wide, cold dawn: a tiny figure on the summit, punching the wind. Nobody else for miles."""
    KT.parallax(k)
    m = MV.fight_stance(k.u % 2.0, 1150, 1140, hb("y1000") * .97, d=1, stage=5)
    KT.play_move(k, m, pose_add={"beard": .2, "mane": .25})


def training_alone(k):
    """Punch drills alone in the snow; with each cut his hair and beard are longer. (v3 E6: was push-ups - with the
    knee-long beard the arms bunched under the chest and read as tangled; a standing punch drill keeps the arms clear.)"""
    p = k.p
    KT.parallax(k)
    # on the plateau in front of the summit edge (at 1140 he sat on the horizon line against the clouds = floating)
    m = NF.ice_punch((k.u * 1.1) % 1.8, 880, 1270, hb("y1000") * 1.04, d=1, stage=5)
    KT.play_move(k, m, drop_under=True, pose_add={"beard": .25 + .15 * p, "mane": .3 + .15 * p})   # C5: keeps growing


def nobody_name(k):
    """Close: Ben, long hair and beard, snow on his shoulders, says nothing. The wind."""
    KT.parallax(k)
    ben(k, "warrior", 1150, 1140, A.merge(idle(k, 1, "neutral"), look=(.3, .1), blink=0., noblink=True), .97)


# ------------------------------------------------------------------ c06_n5 – n6 Omar at the gate
OX = 1050


def cups(c, rig, steam_t, lab=("l", "r")):
    for j, s_ in enumerate(lab):
        hx, hy = rig["hands"][s_]
        box(c, hx - 22, hy - 50, 44, 56, "f3e3c4", 8)
        box(c, hx - 22, hy - 36, 44, 16, "8a5a34", 3)
        for q in range(2):
            u = (steam_t * .8 + q * .5 + j * .3) % 1
            halo(c, hx + 10 * math.sin(u * 6), hy - 70 - 60 * u, 14, 18, "ffffff", .5 * (1 - u))


def omar_waits(k):
    """Morning snow: Omar by the gate with two hot chocolates, stamping his feet."""
    c = k.c
    stamp = abs(math.sin(k.t * 3)) * 4
    rig = act(k, "OMAR", OX, GF, A.merge(idle(k, 1, "smile"), look=(.6, -.2), bob=-stamp,
                                         reach={"l": (.10, -.55), "r": (.30, -.55)}))
    cups(c, rig, k.t)
    MQ.prop(c, "cup", rig["hands"]["r"], held_by=("OMAR", "r"))


BSTOP = 700


def walks_past(k):
    """The gate opens; Ben (2,000 years: robe, hair and beard to his knees) walks out and straight past Omar."""
    import shots_c01 as C01
    c, p = k.c, k.p
    C01.gate_glow(c, k.t, .5 * (1 - p))
    h = hb("warrior") * .95
    x, w_ = KT.walk_to(k, h, BSTOP, -1, .6)
    dp = math.exp(-((x - OX) / 230) ** 2)                 # C5: passes BEHIND Omar on a farther lane (no overlap)
    ben(k, "warrior", x, GF - 20 - 75 * dp, A.merge(walking(k, -1, .6, "neutral") if w_ else idle(k, -1, "neutral"),
                                                    look=(-.6, 0)), .95 - .08 * dp)
    rig = act(k, "OMAR", OX, GF, A.merge(idle(k, 1, "happy" if p < .5 else "shock"), look=(.6, -.2) if p < .5 else (-.6, -.1),
                                         reach={"l": (.10, -.55), "r": (.30, -.55)}))
    cups(c, rig, k.t)


def omar_its_me(k):
    ben(k, "warrior", BSTOP, GF - 20, A.merge(idle(k, -1, "neutral"), face=0.), .95, view="back")
    rig = act(k, "OMAR", OX, GF, A.merge(talk(k, -1, "smile", .3), motion_yaw=-.4, look=(-.7, -.1),
                                         reach={"l": (-.30, -.55), "r": (-.12, -.55)}))
    cups(k.c, rig, k.t)


def ben_have_we_met(k):
    ben(k, "warrior", BSTOP, GF - 20, A.merge(talk(k, 1, "neutral", .25), motion_yaw=.4, look=(.7, -.1)), .95)
    rig = act(k, "OMAR", OX, GF, A.merge(idle(k, -1, "shock"), look=(-.7, -.1), reach={"l": (-.30, -.55), "r": (-.12, -.55)}))
    cups(k.c, rig, k.t)


def omar_cups_down(k):
    """Omar crouches and sets both cups down in the snow, slowly."""
    c, p = k.c, k.p
    q = ease(seg(p, .1, .6))
    rig = act(k, "OMAR", OX, GF, A.merge(idle(k, -1, "sad"), root_y=.22 * q, lean=-.15 * q, look=(-.3, .9),
                                         reach={"l": (-.26, -.55 + .45 * q), "r": (-.10, -.55 + .45 * q)}))
    if q < .98:
        cups(c, rig, k.t)
    else:
        for dx in (-.26, -.10):
            x = OX + dx * H("OMAR")
            box(c, x - 22, GF - 56, 44, 56, "f3e3c4", 8); box(c, x - 22, GF - 42, 44, 16, "8a5a34", 3)


def omar_walks_home(k):
    """Wide: Omar walks away through the snow; the two cups steam on, side by side."""
    c, t = k.c, k.t
    for j, dx in enumerate((-.26, -.10)):
        x = OX + dx * H("OMAR")
        box(c, x - 22, GF - 56, 44, 56, "f3e3c4", 8); box(c, x - 22, GF - 42, 44, 16, "8a5a34", 3)
        u = (t * .6 + j * .4) % 1
        halo(c, x + 8 * math.sin(u * 6), GF - 80 - 50 * u, 12, 16, "ffffff", .5 * (1 - u))
    h = H("OMAR") * .9                                    # C5: side walk toward home (back view barely travelled)
    x = KT.walk_from(k, h, OX - 200, -1, .8)
    act(k, "OMAR", x, GF + 10, A.merge(walking(k, -1, .8, "sad"), look=(-.7, .3)), .9)


# ------------------------------------------------------------------ c06_n7 Rosie's birthday
def rosie_bakes(k):
    """Kitchen: Rosie, flour on her hoodie, pipes icing rosettes on the cake she baked herself (v3 E1: a gentle
    decorating motion — piping bag held upright over the cake top with both hands, tip touching the top, small slow
    press-and-lift moves that step along the top; no striking arcs)."""
    import shots_c02 as C02
    c, p, t = k.c, k.p, k.t
    cx, cy, cs = 1190, 920, .95
    C02.cake(c, cx, cy, cs, False, t, 0)
    top = cy - 116 * cs + 3                               # cake top surface (frosting band top)
    x0, step, per = 1100, 10, .62                         # rosettes from the left part of the top, one per ~.6 s
    lt = p * k.dur                                        # shot-local time
    n_done = int(lt / per)
    ph = (lt / per) % 1.0                                  # 0..1 inside one rosette: press (0–.55), lift + step (.55–1)
    for j in range(min(n_done, 12)):                      # finished rosettes on the top edge
        rx = x0 + j * step
        oval(c, rx, top - 4, 9, 7, "f78fb8"); oval(c, rx - 2, top - 7, 4, 3, "fbc3d8")
    j = min(n_done, 12)
    press = 1 - abs(ph - .3) / .3 if ph < .6 else 0.      # tip goes down 6 px and back, slowly
    tipx = x0 + j * step + (step * (ph - .6) / .4 if ph > .6 and n_done < 12 else 0)
    tipy = top - 6 + 6 * max(0., press)
    if ph < .6 and n_done < 12:                           # the rosette being piped grows under the tip
        g = min(1, ph / .5)
        oval(c, x0 + j * step, top - 4, 9 * g, 7 * g, "f78fb8")
    L = 96                                                # piping bag: upright cone, tip down on the cake top
    tilt = .10
    bx, by = tipx - L * math.sin(tilt), tipy - L * math.cos(tilt)
    nx, ny = math.cos(tilt) * 24, -math.sin(tilt) * 24
    poly(c, ((bx - nx, by - ny), (bx + nx, by + ny), (tipx, tipy)), "f4f4f8")
    line(c, ((bx - nx, by - ny), (bx + nx, by + ny), (tipx, tipy), (bx - nx, by - ny)), "b9b2c4", 2)
    line(c, ((bx - nx * .8, by - ny * .8 + 6), (bx + nx * .8, by + ny * .8 + 6)), "f7a6c4", 7)
    oval(c, tipx, tipy - 2, 4, 4, "f78fb8")
    h, rx_, fy = H("ROSIE"), 985, F - 74                 # she stands on a little kitchen step stool (cake at head height)
    box(c, rx_ - 70, fy - 2, 140, 22, "b98a5c", 6)
    for lx in (rx_ - 58, rx_ + 46):
        box(c, lx, fy + 16, 12, F - fy - 14, "8a5c45", 3)
    line(c, ((rx_ - 52, fy + 46), (rx_ + 52, fy + 46)), "8a5c45", 6)
    g1 = (lerp(bx, tipx, .45), lerp(by, tipy, .45))       # squeezing hand round the middle of the bag
    g2 = (bx - 2, by + 6)                                 # guiding hand on top, twisting the end closed
    act(k, "ROSIE", rx_, fy, A.merge(idle(k, 1, "happy"), motion_yaw=.45, look=(.75, .75),
                                     reach={"r": ((g1[0] - rx_) / h, (g1[1] - fy) / h),
                                            "l": ((g2[0] - rx_) / h, (g2[1] - fy) / h)}))
    MQ.prop(c, "piping_bag", g1, held_by=("ROSIE", "r"))
    oval(c, rx_ + 4, fy - 120, 12, 8, "ffffff"); oval(c, rx_ - 18, fy - 160, 8, 6, "ffffff")   # flour dots on her hoodie


def candles_lit(k):
    """Insert: two candles on the cake — a 1 and a 5 — flames lighting up."""
    c, p, t = k.c, k.p, k.t
    gradient(c, 0, 0, 2400, 1350, "3b2c3e", "241a28")
    halo(c, 1200, 700, 800, 500, "ffcf8a", .35)
    box(c, 600, 700, 1200, 520, "f6e3c4", 40)
    box(c, 600, 700, 1200, 90, "f7a6c4", 30)
    for j, (x, dig) in enumerate(((1060, "1"), (1340, "5"))):
        box(c, x - 60, 440, 120, 260, "8fc7ff" if j else "ffd36a", 18)
        label(c, dig, x, 640, 190, "ffffff")
        lit = seg(p, .3 + .2 * j, .4 + .2 * j)
        if lit > 0:
            fl = 1 + .15 * math.sin(t * 17 + j)
            halo(c, x, 380, 120 * lit, 120 * lit, "ffd36a", .6)
            oval(c, x, 390, 22 * lit, 46 * lit * fl, "ffb347")


# ------------------------------------------------------------------ c06_n8 – n10 the roof
CAKE = (1360, 1150)


def roof_practice(k):
    """Night, the snowy roof: Ben (hoodie, long hair, beard) practises strikes alone under the moon."""
    m = MV.fight_stance(k.u % 2.0, 1150, RFF, hb("warrior_home"), d=1, stage=5, outfit="hoodie")
    KT.play_move(k, m, "warrior_home")


def ben_cant_remember(k):
    """Close: he stops mid-strike and looks down at the kitchen light; nothing. He turns back to the moon."""
    ben(k, "warrior_home", 1150, RFF, A.merge(MV.guard(1, 1., 5), emo="neutral", look=(.4, .7) if k.p < .5 else (.6, -.3)))


def ladder_climb(k):
    """Rosie climbs up the ladder at the eave with a plate of cake in one hand."""
    c, p = k.c, k.p
    ben(k, "warrior_home", 1150, RFF, A.merge(MV.guard(1, 1., 5), emo="neutral", look=(.4, -.2)))
    # C5: a whole ladder (rails + rungs) and a rung-by-rung climb: rise per step, free hand grips the rail above
    for j in range(2):                                     # wide ladder, rails stick up above the eave
        line(c, ((1975 + j * 210, 1420), (1975 + j * 210, 1040)), "8a5a34", 14)
    for yy in range(1070, 1420, 48):
        line(c, ((1975, yy), (2185, yy)), "7a4e2c", 10)
    hr = H("ROSIE")
    steps = 6
    qq = seg(p, 0, .8) * steps
    q = (min(int(qq), steps) + (ease(qq - int(qq)) if qq < steps else 0)) / steps
    ry = 1250 + 300 * (1 - q)
    st = (qq - int(qq)) if qq < steps else 1.
    rig = act(k, "ROSIE", 2080, ry, A.merge(idle(k, -1, "sad"), motion_yaw=-.3, look=(-.8, -.1),
                                            reach={"l": (-.30, -.62), "r": A.to_reach(2080, ry, hr, (2185, ry - .80 * hr + 40 * st))},
                                            hands={"r": "fist"}, _mq_air=q < 1), )
    hx, hy = rig["hands"]["l"]
    oval(c, hx - 10, hy + 4, 50, 10, "f3f0ea")
    box(c, hx - 34, hy - 36, 50, 36, "f6e3c4", 6); box(c, hx - 34, hy - 40, 50, 12, "f7a6c4", 5)


def bracelet_gone(k):
    """Insert: Ben's wrist — no bracelet; only a pale line where the string used to be."""
    import shots_c02 as C02
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "1a1d33", "0f1122")
    halo(c, 1200, 700, 700, 400, "8fa8ff", .15)
    c.save(); c.translate(1100, 700); c.rotate(-.08 + .02 * math.sin(t * .8))
    box(c, -900, -125, 720, 250, "3f86de", 60)
    box(c, -260, -95, 760, 190, "1f1b25", 90)
    oval(c, 560, 0, 140, 130, "1b1820")
    oval(c, 520, -40, 40, 26, "3a3542")
    for j in range(5):
        c.save(); c.translate(170 + j * 4, 0)
        c.new_path(); c.move_to(0, -96); c.curve_to(20, -30, 20, 30, 0, 96)
        c.set_source_rgba(.5, .48, .6, .35); c.set_line_width(4); c.stroke(); c.restore()
    c.restore()


def bracelet_snaps(k):
    """Flash-back, the mountain: mid-strike the red string snaps; the bead R drops into the snow and is gone."""
    c, p = k.c, k.p
    KT.parallax(k)
    m = MV.fight_stance(k.u % 2.0, 1150, 1140, hb("y1000") * .97, d=1, stage=5)
    snap = seg(p, .3, .4)
    if snap > 0:
        for e in m["cast"]:
            e["bracelet_on"] = False
    KT.play_move(k, m, pose_add={"beard": .5, "mane": .5})
    q = 0.
    if snap > 0:
        q = seg(p, .35, .9)
        bx, by = 1120 + 60 * q, 900 + 240 * q * q
        oval(c, bx, by, 9, 9, "f0eadc")
        line(c, ((bx - 30, by - 20 + 30 * q), (bx, by)), "d6243a", 4)
        line(c, ((bx + 34, by - 26 + 20 * q), (bx + 6, by)), "d6243a", 4)
    if q_snow := seg(p, .85, 1):
        oval(c, 1180, 1138, 20 * q_snow, 6, "ffffff")


def rosie_somebody_else(k):
    """Close: Rosie on the roof with the plate, eyes wet: 'You came back as somebody else.'"""
    c = k.c
    rig = act(k, "ROSIE", 1500, 1170, A.merge(talk(k, -1, "sad", .3), motion_yaw=-.35, look=(-.7, -.25),
                                              reach={"l": (-.26, -.62), "r": (-.12, -.60)}))   # v2c: both hands
    hx, hy = rig["hands"]["l"]                                                              # under the plate
    hx = (hx + rig["hands"]["r"][0]) / 2 + 20
    oval(c, hx - 10, hy + 4, 50, 10, "f3f0ea")
    box(c, hx - 34, hy - 36, 50, 36, "f6e3c4", 6); box(c, hx - 34, hy - 40, 50, 12, "f7a6c4", 5)
    ben(k, "warrior_home", 1150, RFF, A.merge(idle(k, 1, "neutral"), look=(.6, -.1)), bracelet_on=False)


def plate_cake(c, x, y, frost=0.):
    oval(c, x, y, 70, 14, "f3f0ea")
    box(c, x - 46, y - 52, 92, 52, "f6e3c4", 8); box(c, x - 46, y - 58, 92, 16, "f7a6c4", 6)
    if frost > 0:
        c.save(); c.set_source_rgba(.85, .92, 1, .6 * frost)
        c.rectangle(x - 50, y - 62, 100, 66); c.fill(); c.restore()
        for j in range(4):
            poly(c, ((x - 40 + j * 24, y - 6), (x - 34 + j * 24, y + 20 * frost), (x - 28 + j * 24, y - 6)), "dbe9ff")


def cake_left(k):
    """She sets the plate down on the snow by him and climbs down; he keeps practising."""
    c, p = k.c, k.p
    plate_cake(c, CAKE[0], CAKE[1])
    hr = H("ROSIE")
    x = KT.walk_from(k, hr, 1500, 1, .55)
    act(k, "ROSIE", x, 1170, A.merge(walking(k, 1, .55, "sad"), face=0.), view="back")
    m = MV.fight_stance(k.u % 2.0, 1150, RFF, hb("warrior_home"), d=1, stage=5, outfit="hoodie")
    KT.play_move(k, m, "warrior_home")


def cake_frozen(k):
    """Morning: the slice is frozen solid — frost and little icicles; the sky goes from navy to grey dawn."""
    c, p = k.c, k.p
    plate_cake(c, CAKE[0], CAKE[1], ease(seg(p, 0, .7)))
    c.save(); c.set_source_rgba(.75, .8, .9, .25 * p); c.paint(); c.restore()


def ice_fall(c, x, top, floor, w, t, hole=0., hy=0., seed=2, hx=None):
    """A frozen waterfall: a wavy column of blue ice from the cliff edge to the snow; `hole` 0..1 = the punched
    hole at height hy with cracks running out of it (the fall behind shows through as dark water)."""
    rnd = random.Random(seed)
    L, R = [], []
    n = 14
    for i in range(n + 1):
        y = lerp(top, floor, i / n)
        sw = 1 + .25 * (i / n) ** 2                                          # wider at the foot
        L.append((x - w * .5 * sw + 18 * math.sin(i * 1.7 + seed), y))
        R.append((x + w * .5 * sw + 18 * math.sin(i * 1.3 + 2 + seed), y))
    poly(c, L + R[::-1], "bfe2f2")
    for j in range(9):                                                         # frozen streaks
        sx = x + (j / 8 - .5) * w * .85
        line(c, [(sx + 10 * math.sin(i + j), lerp(top, floor, i / 6)) for i in range(7)],
             "9fcde6" if j % 2 else "e6f5fc", 8 if j % 2 else 5)
    poly(c, [(x - w * .75, floor + 6), (x - w * .55, floor - 40), (x - w * .2, floor - 62), (x + w * .15, floor - 50),
             (x + w * .5, floor - 70), (x + w * .78, floor + 6)], "d6eef8")              # ice mound at the foot
    if hole <= 0:
        return
    r = w * .22 * hole
    hx = x - w * .1 if hx is None else hx
    oval(c, hx, hy, r, r * 1.15, "2f6f95")                             # running water inside
    for j in range(5):
        yy = hy - r * .9 + ((t * 300 + j * 60) % (r * 1.8))
        line(c, ((hx - r * .5 + j * r * .25, yy), (hx - r * .5 + j * r * .25, yy + 30)), "8fd0f0", 5)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(10):
        a = j / 10 * math.tau + rnd.uniform(-.2, .2)
        px, py = hx + math.cos(a) * r, hy + math.sin(a) * r * 1.15
        pts = [(px, py)]
        for i in range(3):
            px += math.cos(a) * w * .09 * hole + rnd.uniform(-8, 8); py += math.sin(a) * w * .09 * hole + rnd.uniform(-8, 8)
            pts.append((px, py))
        line(c, pts, "ffffff", 5)


def ice_shards(c, x, y, h, age, seed=4):
    if not 0 <= age < 1.2:
        return
    rnd = random.Random(seed)
    for j in range(16):
        a = rnd.uniform(-1.1, 1.1)
        sp = rnd.uniform(.4, 1.1) * h
        px = x + math.cos(a) * sp * age
        py = y + math.sin(a) * sp * age * .6 + 1.2 * h * age * age
        s = rnd.uniform(.02, .05) * h
        rot = age * rnd.uniform(4, 9)
        pts = [(px + math.cos(rot + q * 2.1) * s * (1 if q else 1.6), py + math.sin(rot + q * 2.1) * s) for q in range(3)]
        poly(c, pts, "e8f7ff")


def ice_punch(k):
    """Low and close: Ben (2,000 years: hair + beard) in a deep stance at the frozen waterfall, the fist chambered
    at the hip — a 3-frame punch — slow motion: the ice bursts, shards fly, the water starts to run out of the hole."""
    c, t = k.c, k.t
    KT.parallax(k)
    h = hb("y1000") * 1.0
    x = 880
    uh = KT.hit_u(k)
    tm = KT.mt(k) - KT.mt(k, uh) + .9
    m = NF.ice_punch(tm, x, 1180, h, d=1, stage=5)
    hx, hy = m["hit_pt"]
    age = tm - .9
    ice_fall(c, hx + .20 * h, -200, 1190, .55 * h, t, ease(seg(age, 0, .12)) if age > 0 else 0., hy, hx=hx + .03 * h)
    if .5 < tm < .9:
        KT.trail(k, lambda q: NF.ice_punch(q, x, 1180, h, d=1, stage=5), tm, 2, .03, .22, "y1000")
    KT.play_move(k, m, look="y1000")
    ice_shards(c, hx + .05 * h, hy, h, age)
    KT.impact(k, hx, hy, h)


def peak_run(k):
    """Running up the summit ridge with a boulder on his shoulders (snow kicks up from every step, the camera
    tilts with the slope); at the top he plants his feet and the boulder drops into the snow: boom."""
    c, t = k.c, k.t
    KT.parallax(k)
    h = hb("y1000") * .97
    uh = KT.hit_u(k)
    x, running = KT.walk_to(k, h, 1500, 1, 1.25, t_stop=uh - .15, run=True)
    MF_ = 1180
    import shots_c03 as C03
    if running:
        pose = A.merge(walking(k, 1, 1.25, "angry", run=True, look=(.6, -.1)), lean=.10)
        bob = .02 * h * abs(math.sin(k.t * 1.25 * math.pi * 2))
        C03.boulder(c, x - .16 * h, MF_ - .50 * h - bob, .50 * h, .62 * h, "8f8079", "4a3f45")       # tied on his back, sticks up over
        #                                                                          his shoulders (reads as carried)
        rig = ben(k, "y1000", x, MF_, pose, .97)
        for sx in (-.02, .07):                                                   # the rope over his chest
            line(c, ((x - .12 * h, MF_ - .80 * h - bob), (x + sx * h, MF_ - .48 * h - bob)), "9a7548", 9)
        ph = (I.run(k.t, 1.25, facing=1).get("phase", k.t * 2.5))
        for j in range(3):                                           # snow kicked up behind the feet
            a_ = ((k.t * 2.5 + j / 3) % 1)
            oval(c, x - (.2 + .6 * a_) * h, MF_ - 10 - 60 * a_, (.03 + .06 * a_) * h, (.02 + .04 * a_) * h, "ffffff")
    else:
        age = k.u - (uh - .15)
        drop = ease(seg(age, .05, .15))
        pose = A.merge(idle(k, 1, "angry" if age < .6 else "confident"), motion_yaw=.45, look=(.6, -.1),
                       root_y=.06 * math.exp(-((age - .15) / .12) ** 2),
                       ankles={"l": (-.14, -.0385), "r": (.14, -.0385)})
        bx = x - .16 * h - .45 * h * drop                                     # the rope slips: it rolls off behind
        by = lerp(MF_ - .50 * h, MF_ + 4, drop * drop)
        C03.boulder(c, bx, by, .50 * h, .62 * h, "8f8079", "4a3f45")
        rig = ben(k, "y1000", x, MF_, pose, .97)
        KT.impact(k, bx, MF_, h)
        KT.land_dust(c, bx, MF_, h, age - .15, 1.2)


def storm_fight(k):
    """The blizzard: snow streaks sideways across the frame; Ben strikes the wind — palm, rising forearm, double
    push — and each strike blows a clear hole in the snow (a ring of calm), then the storm closes again."""
    c, t = k.c, k.t
    KT.parallax(k)
    h = hb("y1000") * 1.0
    x = 1420                                        # where peak_run ended (no cut jump)
    hs = tuple(u for u, _, _ in AX.hits(k.a, k.dur))
    m = NF.storm_fight(k.u, x, 1180, h, d=1, stage=5, hit_ts=hs)
    i = min(range(len(hs)), key=lambda j: abs(k.u - hs[j]))
    if -.12 < k.u - hs[i] < .02:
        KT.trail(k, lambda q: NF.storm_fight(q, x, 1180, h, d=1, stage=5, hit_ts=hs), k.u, 2, .03, .22, "y1000")
    KT.play_move(k, m, look="y1000", pose_add={"mane": .62})
    KT.impact(k, *m["hit_pt"], h)
    rnd = random.Random(8)                                          # sideways blizzard (hole after each strike)
    hx, hy = m["hit_pt"]
    calm = max([math.exp(-max(k.u - u, 0) * 4) if k.u >= u else 0 for u in hs] + [0])
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(90):
        y = rnd.uniform(100, 1300)
        xx = (rnd.uniform(0, 2600) - t * rnd.uniform(1100, 1700)) % 2600 - 100
        d_ = math.hypot(xx - hx, (y - hy) * 1.4)
        a = .75 * (1 - calm * math.exp(-(d_ / 420) ** 2))
        c.set_source_rgba(1, 1, 1, a)
        c.set_line_width(rnd.uniform(3, 7)); c.new_path(); c.move_to(xx, y); c.line_to(xx + rnd.uniform(60, 140), y + 8); c.stroke()


ACT = dict(comments_flood=comments_flood, ben_scrolls=ben_scrolls, omar_say_sorry=omar_say_sorry,
           ben_not_wrong=ben_not_wrong, training_pushup=training_pushup, gate_second_night=gate_second_night,
           hana_ignores=hana_ignores, broom_feet=broom_feet, mountain_alone=mountain_alone,
           training_alone=training_alone, nobody_name=nobody_name, omar_waits=omar_waits, walks_past=walks_past,
           omar_its_me=omar_its_me, ben_have_we_met=ben_have_we_met, omar_cups_down=omar_cups_down,
           omar_walks_home=omar_walks_home, rosie_bakes=rosie_bakes, candles_lit=candles_lit,
           roof_practice=roof_practice, ben_cant_remember=ben_cant_remember, ladder_climb=ladder_climb,
           bracelet_gone=bracelet_gone, bracelet_snaps=bracelet_snaps, rosie_somebody_else=rosie_somebody_else,
           cake_left=cake_left, cake_frozen=cake_frozen, ice_punch=ice_punch, peak_run=peak_run,
           storm_fight=storm_fight)


def overlay(c, shot, u, t, camera):
    st = shot.stage
    if st.startswith("garden_gate") or st == RF:
        KT.snow_screen(c, t, camera, 45, alpha=.75)
    if st == MT:
        KT.snow_screen(c, t, camera, 60, alpha=.8)
    if st == VW:
        KT.petals_screen(c, t, camera, 30)
    if shot.action == "bracelet_snaps":
        KT.cold_flashfwd(c, t)


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    e = ease(p)
    if a == "mountain_alone":
        cam = dict(cam); cam["z"] = lerp(.86, .95, e)
    if a in ("nobody_name", "bracelet_gone", "candles_lit", "rosie_somebody_else", "cake_frozen", "ben_cant_remember"):
        cam = dict(cam); cam["z"] *= 1 + .08 * e
    if a == "comments_flood":
        cam = CM.handheld(cam, u, 3)
    if a == "peak_run":                                  # follow the runner up the ridge, tilted with the slope
        uh = AX.hits(a, shot.duration)[0][0]
        cam = dict(cam); cam["cx"] = lerp(700, 1400, ease(seg(u, 0, uh))); cam["rot"] = cam.get("rot", 0.) - .06
    if a == "ice_punch":
        cam = dict(cam); cam["z"] *= 1 + .06 * e
    return cam
