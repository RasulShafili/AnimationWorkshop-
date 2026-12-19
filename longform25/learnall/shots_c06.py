"""c06 COST WAVE 2 — family; fire burns the kite; giant; LOW POINT 5:07–6:41. Invisible at home (the floating spoon,
"Your cereal is loud."), the festival dragon firework → COPY 8 FIRE, the garage: a small flame catches the red kite —
one wing burns (HEART OBJECT burnt), the first lie to Rosie; the zoo elephant → COPY 9 GIANT (true scale), the truck
out of the ditch, the chanting crowd without Rosie; DAD CALLING → 11 missed → decline; the burnt kite at night; the
LOW POINT = the hook shot again (school_roof_edge, HOOK_CAM), nine bars, the shop-window TV, the grey bar."""
import math
import random

import cairo

import la_kit as KT
import shots_c01 as C1
from la_kit import (rect, A, I, CA, FX, MV, B, act, extra, idle, talk, walking, seg, lerp, ease, eout, play_move, mv,
                    box, oval, poly, line, label, halo, gradient, text, sit_at, walk_to, walk_from, touch_copy)

KI, FS, GA, GN, GB, ZO, ZD, BDN, GBN, RE, MS = ("kitchen", "festival_square:night", "garage", "garage+nokite",
                                                "garage+kite_burnt", "zoo", "zoo+ditch+notruck", "bedroom:night",
                                                "garage+kite_burnt", C1.RE, "main_street")
INSERTS = {"missed_calls", "decline_again", "shop_tv"}
AIR = {"copy_giant"}

CUTS = [
    ("c06_n1", [B(KI, 1700, 860, 1.8, "floating_spoon", "medium"),
                B(KI, 1900, 800, 1.35, "mom_empty_chair", "full")], [("mom talks", .48)]),
    ("c06_m1", [B(KI, 1950, 820, 1.5, "mom_loud", "medium", True)], None),
    ("c06_n2", [B(FS, 1200, 560, .9, "dragon_firework", "wide"),
                B(FS, 1200, 760, 1.5, "copy_fire", "full"),
                B(FS, 1300, 760, 1.15, "breathes_fire", "full")], [("chime", .5), ("ben breathes", .74)]),
    ("c06_n3", [B(GN, 900, 720, 1.4, "small_flame", "full")], None),
    ("c06_n4", [B(GN, 700, 640, 1.45, "flame_to_kite", "full"),
                B(GN, 480, 450, 2.6, "kite_burns", "close")], [("one wing", .4)]),
    ("c06_r1", [B(GN, 1000, 740, 1.6, "rosie_burnt_paper", "medium", True)], None),
    ("c06_b1", [B(GN, 900, 740, 1.6, "ben_old_paper", "medium", True)], None),
    ("c06_n5", [B(GN, 985, 700, 1.9, "rosie_can_tell", "close")], None),
    ("c06_n6", [B(ZO, 1300, 760, 1.4, "copy_giant_touch", "full"),
                B(ZO, 1350, 560, .85, "copy_giant", "wide")], [("ben grows", .55)]),
    ("c06_n7", [B(ZO+"+lift", 800, 700, 1.3, "trunk_lifts_keeper", "full"),
                B(ZD, 1150, 600, .85, "truck_out", "wide")], [("ben lifts", .42)]),
    ("c06_n7b", [B(ZD, 1450, 640, .95, "crowd_chants", "full"),
                 B(ZD, 1560, 760, 1.45, "no_rosie", "full")], [("ben looks", .36)]),
    ("c06_n8", [B(BDN, 1150, 800, 1.5, "phone_bed_buzz", "full"),
                B(BDN, 1200, 675, .8, "missed_calls", "close"),
                B(BDN, 1200, 675, .8, "decline_again", "close")], [("eleven", .33), ("ben slides", .66)]),
    ("c06_n9", [B(GBN, 520, 480, 2.1, "burnt_kite_night", "close")], None),
    ("c06_n10", [B(RE, *C1.HOOK_CAM, "low_point_roof", "full"),
                 B(RE, 990, 350, 1.75, "low_point_spoon", "medium")], [("up here", .5)]),
    ("c06_n10c", [B(RE, 990, 330, 1.8, "nine_bars_alone", "close")], None),
    ("c06_n10b", [B(MS, 1200, 675, .8, "shop_tv", "close"),
                  B(RE, 1200, 700, .85, "roof_from_far", "wide")], [("hero or", .6)]),
    ("c06_n11", [B(RE, 990, 330, 1.8, "grey_bar", "close"),
                 B(RE, 990, 350, 1.75, "touch_grey_bar", "medium")], [("he has touched", .4)]),
]


# ------------------------------------------------------------------ invisible at home
def invisible_ben(k, spoon_k):
    """Ben invisible on chair_l (a ripple of glass), the bowl and the spoon floating where his hands are."""
    c = k.c
    rig = sit_at(k, "BEN", KI, "chair_l", 1, dict(form="invisible", blend=1, emo="neutral",
                                                 reach={"l": (.26, -.55), "r": (.12 + .06 * spoon_k, -.62 - .14 * spoon_k)}))
    h = rig["h"]
    hx, hy = rig["hands"]["l"]
    KT.cereal_bowl(c, hx + .02 * h, hy, h)
    a = rig["hands"]["r"]
    KT.spoon(c, (a[0] - .03 * h, a[1] + .02 * h), (a[0] + .06 * h, a[1] - .05 * h), h)
    return rig


def floating_spoon(k):
    sl = .5 + .5 * math.sin(k.t * 2.2)
    invisible_ben(k, sl)


def mom_empty_chair(k):
    """Mom at the table talks to the 'empty' chair across from her; the spoon goes up and down."""
    sl = .5 + .5 * math.sin(k.t * 2.2)
    invisible_ben(k, sl)
    sit_at(k, "MOM", KI, "chair_r", -1, dict(emo="neutral", look=(-.9, .1)))


def mom_loud(k):
    sl = .5 + .5 * math.sin(k.t * 3.2)
    invisible_ben(k, sl)
    sit_at(k, "MOM", KI, "chair_r", -1, dict(emo="smile", look=(-.9, .1), reach={"r": (-.28, -.6)}))


# ------------------------------------------------------------------ festival → COPY 8 (FIRE)
def dragon(c, cx, cy, k_, t):
    """A dragon drawn in firework sparks: a sinuous body of glowing dots, a head with jaws, wings of streaks."""
    if k_ <= 0:
        return
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    n = 34
    pts = [(cx - 520 + 1040 * j / n, cy + 90 * math.sin(j * .45 + t * 2)) for j in range(n + 1)]
    show = int(n * min(1, k_ * 1.6))
    for j, (x, y) in enumerate(pts[:show]):
        r = 12 + 10 * math.sin(math.pi * j / n)
        halo(c, x, y, r * 3, r * 3, "ff8a2a", .45 * k_)
        oval(c, x, y, r * .5, r * .5, "fff1b0", 0, k_, out=False)
    if show >= n:
        hx, hy = pts[-1]
        poly(c, [(hx, hy - 40), (hx + 120, hy - 20), (hx + 140, hy + 10), (hx + 60, hy + 20), (hx, hy + 30)], "ffb347", 0, k_ * .9, out=False)
        oval(c, hx + 60, hy - 16, 10, 10, "ffffff", 0, k_, out=False)
        for s in (-1, 1):
            for i in range(6):
                line(c, [(cx, cy), (cx + s * (120 + 40 * i), cy - 260 + 30 * i)], "ffcf6b", 5, .6 * k_)
    c.restore()


def dragon_firework(k):
    """Night square: BOOM — a dragon of sparks opens over the stalls; faces lit orange, phones up."""
    c = k.c
    e = seg(k.p, .15, .5)
    if k.p < .15:
        line(c, [(1200, 1000 - 4000 * k.p), (1200, 1050 - 4000 * k.p)], "ffd27a", 6)
    k.post.append(lambda: dragon(c, 1200, 300, e * (1 - seg(k.p, .9, 1) * .5), k.t))
    sc = KT.sc_at(FS, 1150)
    KT.crowd(k, (300, 470, 640, 1750, 1920, 2090), 1150, sc, seed=110, phones=.6, emo="happy")
    act(k, "BEN", 1200, 1130, A.merge(idle(k, -1, "shock"), look=(0, -1)), KT.sc_at(FS, 1130))


def copy_fire(k):
    """COPY #8 — chime; flame-light pulls into him; embers at his hands; the FIRE bar fills (8)."""
    tt = KT.copy_t(k, .12)
    play_move(k, mv("transform_fire", tt, 1200, 1130, KT.hb(KT.sc_at(FS, 1130)), 1),
              pose_add={"BEN": {"motion_yaw": .35}})
    k.post.append(lambda: dragon(k.c, 1200, 300, .5, k.t))


def breathes_fire(k):
    """He breathes a cone of fire up into the sky; the crowd ROARS, arms up."""
    play_move(k, mv("fire_breath", .4 + k.u * .7, 1150, 1130, KT.hb(KT.sc_at(FS, 1130)), 1))
    KT.crowd(k, (380, 560, 2080, 2260), 1180, KT.sc_at(FS, 1180), seed=120, cheer=.8)
    KT.bars(k, k.rigs["BEN"], 8)


# ------------------------------------------------------------------ the garage: the kite burns (HEART OBJECT)
KITE = (480, 412)


def rosie_g(k, x=1350, emo="neutral", **over):
    return act(k, "ROSIE", x, 1120, A.merge(idle(k, -1, emo), look=(-.7, 0), **over))


def small_flame(k):
    """'Just a small one': Ben holds his palm up; a little flame dances on it; Rosie leans in, unsure."""
    c = k.c
    rig = act(k, "BEN", 900, 1120, A.merge(idle(k, 1, "confident"), form="fire", blend=.4, reach={"l": (.26, -.6)},
                                          look=(.6, .3)))
    hx, hy = rig["hands"]["l"]
    k.post.append(lambda: flame(c, hx, hy - 20, 1.0, k.t))
    rosie_g(k, 1250, "neutral")


def flame(c, x, y, s, t):
    for j, (col, r) in enumerate((("ff5a1f", 1.0), ("ff9a2a", .75), ("ffe36b", .45))):
        f = 1 + .15 * math.sin(t * 17 + j)
        poly(c, [(x - 26 * s * r, y), (x - 14 * s * r, y - 50 * s * r * f), (x, y - 90 * s * r * f),
                 (x + 14 * s * r, y - 50 * s * r * f), (x + 26 * s * r, y)], col, 0, .95, out=False)
    halo(c, x, y - 40 * s, 110 * s, 110 * s, "ffb347", .4)


def burning_kite(c, k_, t, s=1.):
    """the kite on its nail; the LEFT (paper) wing burning from the lower edge (k_ 0..1), black edge left behind."""
    import la_sets_town as LT
    if k_ < .02:
        LT.kite(c, *KITE, "", s)
        return
    LT.kite(c, *KITE, "kite_burnt" if k_ > .98 else "", s)
    if k_ <= .98:
        x0, y0 = KITE
        ytop = y0 + 212 * s - 340 * s * k_
        c.save(); c.rectangle(x0 - 200 * s, ytop, 200 * s, 400 * s); c.clip()
        poly(c, [(x0, y0 - 144 * s), (x0 - 168 * s, y0), (x0, y0 + 212 * s)], "3a2a2e", 0, .85, out=False)
        c.restore()
        for j in range(5):
            fx = x0 - 30 * s - 25 * j * s
            flame(c, fx, ytop + 10, .7 * s, t + j)


def flame_to_kite(k):
    """The flame flicks off his palm, licks across — the kite's paper catches."""
    c = k.c
    rig = act(k, "BEN", 760, 1120, A.merge(idle(k, -1, "shock" if k.p > .5 else "confident"), form="fire", blend=.4,
                                          reach={"r": (-.3, -.62)}, look=(-.7, -.4)))
    hx, hy = rig["hands"]["r"]
    e = seg(k.p, .2, .55)
    fx, fy = lerp(hx, KITE[0] - 40, e), lerp(hy - 20, KITE[1] + 140, e) - 80 * math.sin(math.pi * e)
    burning_kite(c, .25 * seg(k.p, .55, 1), k.t)
    if e < 1:
        flame(c, fx, fy, .6, k.t)
    rosie_g(k, 1150, "shock" if k.p > .55 else "neutral")


def kite_burns(k):
    """Close: one wing of the red paper burns in a second; WE FINISH IT TOGETHER darkens at the edge."""
    burning_kite(k.c, .25 + .75 * ease(seg(k.p, 0, .8)), k.t)


def rosie_burnt_paper(k):
    """Rosie holds the half-burnt kite in both hands: "Dad made that with you." """
    c = k.c
    rig = act(k, "ROSIE", 1150, 1120, A.merge(talk(k, -1, "sad", .3), reach={"l": (-.24, -.62), "r": (-.14, -.6)},
                                             look=(-.7, -.1)))
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    KT.kite(c, (lx + rx) / 2 - 40, (ly + ry) / 2 - 40, "kite_burnt", .62, .15)
    act(k, "BEN", 820, 1120, A.merge(idle(k, 1, "sad"), look=(.7, .3)))


def ben_old_paper(k):
    """Ben shrugs, eyes away from her: "It was just old paper." """
    c = k.c
    act(k, "BEN", 820, 1120, A.merge(A.shrug(1), emo="neutral", look=(-.4, .5)))
    rig = act(k, "ROSIE", 1150, 1120, A.merge(idle(k, -1, "sad"), reach={"l": (-.24, -.62), "r": (-.14, -.6)}, look=(-.7, -.1)))
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    KT.kite(c, (lx + rx) / 2 - 40, (ly + ry) / 2 - 40, "kite_burnt", .62, .15)


def rosie_can_tell(k):
    """Close on Rosie: she looks at him a long moment — she can tell. He looks away."""
    c = k.c
    rig = act(k, "ROSIE", 1150, 1120, A.merge(idle(k, -1, "sad"), reach={"l": (-.24, -.62), "r": (-.14, -.6)},
                                             look=(-.8, -.05)))
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    KT.kite(c, (lx + rx) / 2 - 40, (ly + ry) / 2 - 40, "kite_burnt", .62, .15)
    act(k, "BEN", 820, 1120, A.merge(idle(k, -1, "sad"), look=(-.6, .4)))


# ------------------------------------------------------------------ zoo → COPY 9 (GIANT)
def copy_giant_touch(k):
    """The elephant curls its trunk over the fence and touches Ben's palm — chime, the GIANT bar fills."""
    sc = KT.sc_at(ZO, 1060)
    touch_copy(k, 1480, 1060, sc, -1, (1373, 812), "giant", 9, .62, extra_pose={"blend": 0.})
    KT.crowd(k, (1900, 2050, 2200), 1070, KT.sc_at(ZO, 1070), seed=130, d=-1, phones=.7)


def copy_giant(k):
    """Wide, true scale: he GROWS — three times taller than the people around him; the crowd backs off."""
    sc = KT.sc_at(ZO, 1060)
    g = ease(seg(k.p, .05, .6))
    rig = act(k, "BEN", 1480, 1060, A.merge(idle(k, -1, "shock" if g < .9 else "confident"), form="giant", blend=g,
                                           look=(-.4, .4)), sc)
    KT.bars(k, rig, 9, h=KT.hb(sc))
    KT.crowd(k, (1900, 2050, 2200, 2330), 1070, KT.sc_at(ZO, 1070), seed=130, d=-1, phones=.7, emo="shock")
    act(k, "OMAR", 1760, 1100, A.merge(idle(k, -1, "shock"), look=(-.6, -.9)), KT.sc_at(ZO, 1100))
    act(k, "MAYA", 1860, 1095, A.merge(idle(k, -1, "shock"), look=(-.6, -.9)), KT.sc_at(ZO, 1095))


def trunk_lifts_keeper(k):
    """(Fact) The elephant lifts its keeper up in its trunk, easy, and sets him down."""
    c = k.c
    lift = math.sin(math.pi * seg(k.p, .05, .95))
    fy = 1000 - 180 * lift
    wx, wy = 1310, fy - 130
    import la_sets_city as LC
    LC.zoo_fence(c)
    LC.elephant(c,810,1020,waist=(wx,wy))
    # Front rails cover the feet, the trunk reaches over the side fence.
    c.save()
    c.rectangle(0,880,1100,200)
    c.clip()
    LC.zoo_fence(c)
    c.restore()
    with KT.no_rec():
        I.draw_char(c, CA.extra(7), wx, fy, 300, dict(emo="happy", motion_yaw=0., face_yaw=-.4, elbow={"r":-1},
                    reach={"l": (-.3, -.7), "r": (.36, -.69)}), k.t)
    # Return from the far side across the belly, narrowing to the raised tip.
    c.save()
    c.translate(wx,wy)
    c.move_to(64,-4)
    c.curve_to(71,42,-46,51,-58,2)
    c.curve_to(-64,-19,-44,-25,-36,-12)
    c.curve_to(-27,2,18,0,26,-9)
    c.curve_to(35,-19,55,-22,64,-4)
    LC.fin(c,"a9adc3")
    for j in (-18,-4,10):
        line(c,[(j,7),(j+2,20)],"797e9b",3)
    line(c,[(-55,-7),(-43,-13)],"797e9b",4)
    c.restore()


def truck_out(k):
    """Giant Ben lifts the orange pickup out of the ditch — the people below are knee-high to him."""
    m = mv("giant_lift", min(k.u * .8, 2.2), 667, 1060, 258, 1)
    play_move(k, m)
    KT.crowd(k, (1900, 2050, 2200), 1070, KT.sc_at(ZD, 1070), seed=140, d=-1, phones=.8, emo="shock")


def crowd_chants(k):
    """The crowd chants COPY KID, phones and fists in the air; behind them, giant Ben's legs."""
    sc = KT.sc_at(ZD, 1100)
    act(k, "BEN", 900, 1060, A.merge(idle(k, 1, "happy"), form="giant", blend=1, look=(.5, .6)), KT.sc_at(ZD, 1060))
    KT.crowd(k, (1150, 1290, 1430, 1570, 1710, 1850, 1990), 978, KT.sc_at(ZD, 978), seed=150, phones=.4, cheer=.9, d=-1)


def no_rosie(k):
    """Over the heads: Ben searches the crowd from up high — grey and brown hoodies, no pink one."""
    sc = KT.sc_at(ZD, 1110)
    KT.crowd(k, (1100, 1230, 1360, 1490, 1620, 1750, 1880, 2010), 978, KT.sc_at(ZD, 978), seed=160, phones=.5, cheer=.5, d=-1)
    k.post.append(lambda: halo(k.c, 1600 + 300 * math.sin(k.t), 860, 220, 150, "ffffff", .12))


# ------------------------------------------------------------------ Dad calls again
def phone_bed_buzz(k):
    """Night, his room: the phone buzzes on the bed, lighting his face blue; he doesn't pick it up."""
    import shots_c02 as C2
    C2.bed_ben(k, "sad", look=(.4, .2))
    buzz = 4 * math.sin(k.t * 70) if int(k.t * 1.5) % 2 == 0 else 0
    x, y = 1250 + buzz, 905
    box(k.c, x - 40, y - 14, 80, 20, "1d1f26", 5, 2)
    k.post.append(lambda: halo(k.c, x, y, 160, 90, "9fc4ff", .45))


def missed_calls(k):
    """Insert: DAD CALLING over a red banner: 11 missed calls."""
    c = k.c
    C1.duvet(c, k.t)
    bz = 5 * math.sin(k.t * 70) if int(k.t * 1.6) % 2 == 0 else 0     # it keeps buzzing
    r = KT.phone_body(c, 1200 + bz, 690, 560, 1040, sleeve=False)
    KT.call_screen(c, r, k.t, missed="11 missed calls")


def decline_again(k):
    C1.ff_decline(k)


def burnt_kite_night(k):
    """The garage at night: moonlight through the door crack on the burnt kite."""
    c = k.c
    rect(c, 0, 0, 2400, 1350, "0a1030", .55)
    halo(c, 480, 420, 260, 300, "9fb6ff", .35)


# ------------------------------------------------------------------ LOW POINT (= the hook angle)
def low_point_roof(k):
    C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1)


def low_point_spoon(k):
    C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, tt=k.t * .6)


def nine_bars_alone(k):
    C1.hook_bars(k)


def shop_tv(k):
    """Insert: the TV in the shop window on Main Street — COPY KID: HERO OR HAZARD? (rain on the glass)."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "3a3346", "241f2e")                  # the dark shop behind the glass
    X, Y, W, H = 380, 250, 1640, 892
    KT.set_picture(c, "school_roof_edge:sunrise", X, Y, W, H, (400, 100, 1600, 870))
    s = W / 1600
    c.save(); c.rectangle(X, Y, W, H); c.clip()
    c.translate(X - 400 * s, Y - 100 * s); c.scale(s, s)
    with KT.no_rec():
        C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, tt=k.t * .4, bars=False)
    c.restore()
    KT.tv_frame(c, X, Y, W, H, True, k.t, "COPY KID: HERO OR HAZARD?",
                ticker="MAIN STREET STAND STILL CLOSED  •  BLACKOUT REPAIRS CONTINUE")
    for x0 in (0, 2310):                                               # shop-window frame + mullion
        rect(c, x0, 0, 90, 1350, "4a3428")
    rect(c, 0, 0, 2400, 80, "4a3428"); rect(c, 0, 1270, 2400, 80, "4a3428")
    label(c, "MAIN ST. TV & RADIO", 1200, 40, 40, "f6d888")
    for j in range(5):                                                 # reflections on the glass
        x = 300 + 480 * j
        poly(c, [(x, 80), (x + 140, 80), (x - 260, 1270), (x - 400, 1270)], "ffffff", 0, .05, out=False)
    rect(c, 0, 0, 2400, 1350, "b8d6f0", .06)


def roof_from_far(k):
    """Wide: the school roof edge, a tiny boy with wings of light sitting alone above the town."""
    C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, tt=k.t * .4)


def grey_bar(k):
    C1.hook_bars(k)


def touch_grey_bar(k):
    """He reaches up and touches the grey bar — nothing. No chime. It stays empty."""
    up = math.sin(math.pi * seg(k.p, .1, .9))
    kk = KT.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 2, 2)), k.shot, k.u, k.t, {})
    with KT.no_rec():                                    # dry run: where is his head this frame?
        hx, hy, r = C1.roof_ben(kk, *C1.HOOK_SEAT, C1.HB, 1, tt=2.0, bars=False)["head"]
    y = hy - r - .104 * C1.HB + .033 * C1.HB
    rig = C1.roof_ben(k, *C1.HOOK_SEAT, C1.HB, 1, tt=2.0, reach={"r": (hx + .17 * C1.HB, y + .03 * C1.HB)}, mix=up)
    k.post.append(lambda: halo(k.c, hx, y, 60, 22, "ffffff", .2 * up))


def overlay(c, shot, u, t, camera):
    if shot.action == "dragon_firework":
        e = (u / max(shot.duration, 1e-3) - .15) / .2
        if 0 < e < 1:
            c.set_source_rgba(1, .7, .4, .25 * (1 - e)); c.paint()


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "copy_giant":
        cam = dict(cam); cam["z"] = lerp(1.3, .85, ease(seg(p, .05, .6))); cam["cy"] = lerp(760, 560, ease(seg(p, .05, .6)))
    if a == "kite_burns":
        cam = CM.handheld(cam, u, 3)
    return cam


ACT = dict(floating_spoon=floating_spoon, mom_empty_chair=mom_empty_chair, mom_loud=mom_loud,
           dragon_firework=dragon_firework, copy_fire=copy_fire, breathes_fire=breathes_fire, small_flame=small_flame,
           flame_to_kite=flame_to_kite, kite_burns=kite_burns, rosie_burnt_paper=rosie_burnt_paper,
           ben_old_paper=ben_old_paper, rosie_can_tell=rosie_can_tell, copy_giant_touch=copy_giant_touch,
           copy_giant=copy_giant, trunk_lifts_keeper=trunk_lifts_keeper, truck_out=truck_out,
           crowd_chants=crowd_chants, no_rosie=no_rosie, phone_bed_buzz=phone_bed_buzz, missed_calls=missed_calls,
           decline_again=decline_again, burnt_kite_night=burnt_kite_night, low_point_roof=low_point_roof,
           low_point_spoon=low_point_spoon, nine_bars_alone=nine_bars_alone, shop_tv=shop_tv,
           roof_from_far=roof_from_far, grey_bar=grey_bar, touch_grey_bar=touch_grey_bar)
