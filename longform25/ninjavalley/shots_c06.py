"""c06 COST — a million comments; Omar says go say sorry, Ben refuses; the second night through the gate; Hana won't
look up; another thousand years alone on the mountain (hair + beard grow, nobody says his name); he walks past Omar
and his two hot chocolates; Rosie's 15th birthday, Ben on the roof, the bracelet is gone; the cake freezes."""
import math
import random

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
                B(VW, 820, 1120, 2.6, "broom_feet", "close")], [("she doesn't", .55)]),
    ("c06_n4", [B(MT, 1200, 700, .9, "mountain_alone", "wide"),
                B(MT, 1150, 1100, 1.7, "training_alone", "medium"),
                B(MT, 1150, 760, 2.5, "nobody_name", "close")], [("another", .3), ("nobody says", .72)]),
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
    x, w_ = KT.walk_to(k, hb("strong") * .58, 1472, 1, .55, t_stop=k.dur * .8)
    q = I.clamp((x - 1180) / (1472 - 1180))
    y = lerp(1075, 964, q)
    sc = .82 * (y - 868) / (1075 - 868)
    a = 1 - seg(p, .8, .97)
    if a < 1:
        c.push_group()
    ben(k, "strong", x, y, A.merge(walking(k, 1, .55, "neutral") if w_ else idle(k, 1, "neutral"), face=0.),
        sc, view="back")
    if a < 1:
        c.pop_group_to_source(); c.paint_with_alpha(a)
        halo(c, 1472, 880, 160, 170, "ffd6e8", .6 * math.sin(math.pi * seg(p, .75, 1)))


def hana_ignores(k):
    """Valley: Ben (robe) bows and speaks; Hana keeps sweeping past him and doesn't look up."""
    KT.parallax(k)
    p = k.p
    bow = ease(seg(p, .1, .3)) * (1 - ease(seg(p, .6, .8)))
    ben(k, "strong_robe", 760, 1182, A.merge(talk(k, 1, "sad", .3), motion_yaw=.45, lean=.25 * bow, look=(.6, .4)), .99)
    import shots_c03 as C03
    hx = 1200 - 45 * ease(p)                              # small shuffle while sweeping (no foot slide)
    act(k, "HANA", hx, 1182, C03.sweep_pose(k, -1, "neutral"), .97)


def broom_feet(k):
    """Close: her broom sweeps the petals right over his feet; she never looks up."""
    KT.parallax(k)
    ben(k, "strong_robe", 700, 1182, A.merge(idle(k, 1, "sad"), look=(.5, .8)), .99)
    import shots_c03 as C03
    act(k, "HANA", 1000 - 60 * k.p, 1182, A.merge(C03.sweep_pose(k, -1, "neutral", 1.4), look=(-.3, .95)), .97)  # eyes on the floor


def mountain_alone(k):
    """Wide, cold dawn: a tiny figure on the summit, punching the wind. Nobody else for miles."""
    KT.parallax(k)
    m = MV.fight_stance(k.u % 2.0, 1150, 1140, hb("y1000") * .97, d=1, stage=5)
    KT.play_move(k, m, pose_add={"beard": .2, "mane": .25})


def training_alone(k):
    """Push-ups in the snow; with each cut his hair and beard are longer."""
    p = k.p
    KT.parallax(k)
    # on the plateau in front of the summit edge (at 1140 he sat on the horizon line against the clouds = floating)
    m = MV.training_pushup((k.u * 1.2) % 2.0, 880, 1270, hb("y1000") * 1.04, d=1, stage=5)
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
    """Kitchen: Rosie, flour on her hoodie, pipes icing on the cake she baked herself."""
    import shots_c02 as C02
    c = k.c
    C02.cake(c, 1190, 920, .95, False, k.t, 0)
    rig = act(k, "ROSIE", 960, F, A.merge(idle(k, 1, "happy"), motion_yaw=.45, look=(.6, .6),
                                           reach={"r": (.44 + .03 * math.sin(k.t * 5), -.55), "l": (.30, -.50)}))
    hx, hy = rig["hands"]["r"]
    tx, ty = hx + 44, hy + 46                             # C5: a real piping bag (cone, tip down) + pink icing dots
    poly(c, ((hx - 26, hy - 26), (hx + 22, hy - 40), (tx, ty)), "f4f4f8")
    line(c, ((hx - 26, hy - 26), (hx + 22, hy - 40)), "f7a6c4", 8)
    oval(c, tx, ty, 6, 6, "f7a6c4")
    n = int(14 * seg(k.p, .05, .95))
    for j in range(n):
        oval(c, tx - 16 * (n - j), ty + 10, 8, 6, "f78fb8")
    if int(k.t * 6) % 2:
        oval(c, tx, ty + 7, 5, 5, "f78fb8")
    oval(c, 1000, 800, 12, 8, "ffffff"); oval(c, 960, 760, 8, 6, "ffffff")   # flour dots on her sleeve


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
                                              reach={"l": (-.22, -.55)}))
    hx, hy = rig["hands"]["l"]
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


ACT = dict(comments_flood=comments_flood, ben_scrolls=ben_scrolls, omar_say_sorry=omar_say_sorry,
           ben_not_wrong=ben_not_wrong, training_pushup=training_pushup, gate_second_night=gate_second_night,
           hana_ignores=hana_ignores, broom_feet=broom_feet, mountain_alone=mountain_alone,
           training_alone=training_alone, nobody_name=nobody_name, omar_waits=omar_waits, walks_past=walks_past,
           omar_its_me=omar_its_me, ben_have_we_met=ben_have_we_met, omar_cups_down=omar_cups_down,
           omar_walks_home=omar_walks_home, rosie_bakes=rosie_bakes, candles_lit=candles_lit,
           roof_practice=roof_practice, ben_cant_remember=ben_cant_remember, ladder_climb=ladder_climb,
           bracelet_gone=bracelet_gone, bracelet_snaps=bracelet_snaps, rosie_somebody_else=rosie_somebody_else,
           cake_left=cake_left, cake_frozen=cake_frozen)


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
    return cam
