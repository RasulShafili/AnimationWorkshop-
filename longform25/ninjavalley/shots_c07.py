"""c07 THE PULL — festival night, Lantern Festival live on TV; Ben alone at the gate (third night, he wants to stay);
the gate opens and PULLS (garden + 30,000 lanterns slide north); the shed TV: Rosie on a lamp post; he runs — over the
lanterns, stops a cart, pulls a grandpa off the ice — and takes her hand: bead B, "Rosie."; Hana in the gate: it closes
one way, give back every year; her faded bracelet (her brother, forgotten in year 600); "Take them back. All." —
2,000 years pour out as petals, normal Ben can't move the gate; Rosie and Omar grab it; three kids push; it closes;
the lanterns float back up. Ben = warrior_home (hoodie, hair + beard, no bracelet) until c07_b2, then normal."""
import math
import random
from contextlib import nullcontext as _nullctx

import cairo

import nv_kit as KT
from nv_kit import (A, I, CA, MQ, MV, B, act, ben, hb, H, idle, talk, walking, seg, ease, eout, lerp,
                    box, oval, poly, line, label, halo, gradient)

FS, GN, K = "festival_square", "garden_gate:night", "kitchen"
F = 1120                                    # festival floor
GF = 1180                                   # garden lawn
GATE = (1472, 832)                          # gate centre (garden_gate marks gate_opening; v3 taller gate)
POST = (1650, 820)                          # festival lamp post grip
PULL = -1                                   # festival: everything slides LEFT (north, toward Ben's garden)

CUTS = [
    ("c07_n1", [B(FS, 1200, 560, .95, "festival_wide", "wide"),
                B(K, 1200, 675, 1.0, "festival_live", "close")], [("thirty thousand", .55)]),
    ("c07_n2", [B(GN, 1150, 840, 1.25, "ben_alone_garden", "full"),
                B(K, 1200, 675, 1.0, "gate_third_glow", "close")], [("third night", .62)]),
    ("c07_n3", [B(GN, 1150, 720, 2.3, "ben_stranger", "close"),
                B("valley_wide", 900, 840, 1.0, "valley_memory", "wide"),
                B(GN, 1472, 880, 1.6, "ben_to_gate", "full")], [("over there", .33), ("he decides", .68)]),
    ("c07_n4", [B(GN, 1300, 760, .95, "gate_opens_wide", "wide"),
                B(GN, 1250, 860, 1.5, "ben_pulled", "full")], [("it pulls", .82)]),
    ("c07_n5", [B(GN, 1250, 760, .95, "garden_slides", "wide"),
                B(FS, 1200, 560, .95, "lanterns_tilt", "wide")], [("across town", .45)]),
    ("c07_tv", [B(K, 1200, 675, 1.0, "tv_pull_news", "close", True)], None),
    ("c07_n6", [B(K, 1200, 675, 1.0, "shed_tv", "close"),
                B(FS, 1520, 800, 1.6, "rosie_grabs_post", "full")], [("she grabs", .62)]),
    ("c07_n7", [B(K, 1200, 675, 1.0, "ben_doesnt_remember", "close"),
                B(GN, 1000, 1110, 3.4, "feet_running", "close")], [("but his feet", .5)]),
    ("c07_n8", [B(FS, 900, 620, 1.05, "lantern_hop", "full"),
                B(FS, 1150, 800, 1.35, "cart_stop", "full"),
                B(FS, 1150, 800, 1.35, "grandpa_pull", "full"),
                B(FS, 1350, 760, 1.15, "reach_post", "full")],
     [("stops a", .27), ("pulls a", .52), ("and reaches", .8)]),
    ("c07_n9", [B(FS, 1450, 760, 1.7, "rosie_grabs_hand", "medium"),
                B(K, 1200, 675, 1.0, "bead_b", "close")], [("on her wrist", .38)]),
    ("c07_b1", [B(FS, 1250, 720, 2.4, "ben_rosie", "close", True)], None),
    ("c07_n10", [B(FS, 1250, 720, 2.2, "name_back", "close")], None),
    ("c07_r1", [B(FS, 1360, 740, 1.9, "rosie_took_long", "close", True)], None),
    ("c07_n11", [B(GN, 1060, 790, 1.25, "carry_rosie", "full"),
                 B(GN, 1400, 840, 1.45, "hana_in_gate", "full")], [("master jun", .5)]),
    ("c07_h1", [B(K, 1200, 675, 1.0, "hana_one_way", "close", True)], None),
    ("c07_n12", [B(GN, 1150, 720, 2.3, "ben_sees_wrist", "close"),
                 B(K, 1200, 675, 1.0, "hana_wrist", "close")], [("a faded", .3)]),
    ("c07_h2", [B(K, 1200, 675, 1.0, "hana_brother", "close", True)], None),
    ("c07_h3", [B(K, 1200, 675, 1.0, "hana_waited", "close", True)], None),
    ("c07_n13", [B(GN, 1300, 760, .95, "lanterns_rush", "wide")], None),
    ("c07_b2", [B(GN, 1150, 700, 2.3, "ben_take_back", "close", True)], None),
    ("c07_n14", [B(GN, 1150, 820, 1.35, "years_pour", "full"),
                 B(GN, 1150, 760, 2.0, "normal_hands", "medium"),
                 B(K, 1200, 675, 1.0, "gate_too_heavy", "full")], [("now he's", .42), ("and the gate", .76)]),
    ("c07_n15", [B(K, 1200, 675, 1.0, "hands_grab", "close"),
                 B(GN, 1050, 900, 1.3, "omar_arrives", "full")], [("omar ran", .55)]),
    ("c07_o1", [B(K, 1450, 780, 1.55, "omar_weve_met", "medium", True)], None),
    ("c07_n16", [B(K, 1200, 675, 1.0, "hana_smiles", "close"),
                 B(K, 1200, 675, 1.0, "three_push", "full"),
                 B(GN + "+closed", 1300, 760, .95, "gate_shut", "wide")], [("three kids", .38), ("the gate closes", .76)]),
    ("c07_n17", [B(K, 1200, 675, 1.0, "lanterns_back_tv", "close"),
                 B(FS, 1200, 640, .95, "lanterns_back", "wide")], [("thirty thousand", .4)]),
]


# ------------------------------------------------------------------ helpers
def warrior(k, x, floor, pose, scale=1., **kw):
    return ben(k, "warrior_home", x, floor, pose, scale, **kw)


def normal(k, x, floor, pose, scale=1., **kw):
    return ben(k, "normal", x, floor, pose, scale, **kw)


def paper_lantern(c, x, y, s=1., ang=0., glow=1.):
    """Sky lantern: warm paper box, darker ribs, a glow. (x, y) = centre."""
    halo(c, x, y, 60 * s, 60 * s, "ffcf7a", .45 * glow)
    c.save(); c.translate(x, y); c.rotate(ang)
    box(c, -20 * s, -27 * s, 40 * s, 54 * s, "ffb347", 9 * s)
    box(c, -20 * s, -27 * s, 40 * s, 8 * s, "e0812e", 3 * s)
    for dx in (-7, 7):
        line(c, ((dx * s, -22 * s), (dx * s, 24 * s)), "f09a3a", 2 * s)
    oval(c, 0, 18 * s, 7 * s, 4 * s, "fff2c0")
    c.restore()


def sky_lanterns(c, t, n=60, seed=11, tilt=0., drift=0., rise=1., y0=40, y1=620, x0=-100, x1=2500, s=1.):
    """A field of sky lanterns; tilt = lean angle (pull), drift = px/s sideways, rise = up-speed factor."""
    rnd = random.Random(seed)
    for j in range(n):
        bx = rnd.uniform(x0, x1); by = rnd.uniform(y0, y1); sp = rnd.uniform(.6, 1.2)
        sc = rnd.uniform(.5, 1.1) * s
        x = x0 + (bx - x0 + drift * t * sp) % (x1 - x0)
        y = y0 + (by - y0 - 18 * rise * t * sp) % (y1 - y0)
        paper_lantern(c, x, y + 6 * math.sin(t * 1.3 + j), sc, tilt * sp + .06 * math.sin(t * 2 + j), .9)


def streaks(c, t, cx, cy, n=60, seed=4, col=(1, 1, 1), a=.55, r0=200, r1=1500):
    """Snow / wind streaks rushing INTO a point (the gate)."""
    rnd = random.Random(seed)
    c.save()
    for j in range(n):
        ang = rnd.uniform(-1.2, 1.2) + math.pi * (rnd.random() < .5)
        u = (rnd.random() - t * rnd.uniform(.6, 1.2)) % 1
        r = r0 + (r1 - r0) * u
        x = cx + math.cos(ang) * r * 1.4; y = cy + math.sin(ang) * r * .5
        L = 30 + 60 * u
        c.move_to(x, y); c.line_to(x - math.cos(ang) * L * 1.4, y - math.sin(ang) * L * .5)
        c.set_source_rgba(*col, a * (1 - u * .3)); c.set_line_width(3 + 2 * rnd.random()); c.stroke()
    c.restore()


def storm(c, t, power=1., cx=GATE[0], cy=GATE[1]):
    import shots_c01 as C01
    C01.storm(c, t, cx, cy, power)
    open_gate(c, t, power)


def open_gate(c, t, power=1.):
    """The plank gate itself, thrown open (strip QA: the storm alone read as a white disc floating over the snow):
    v3 E7 via gatekit — glowing opening standing on the lawn line, posts planted in the snow, the leaf swung OUT
    toward us on its hinge and rattling in the wind (a rotation, not a slide)."""
    import nv_sets as NS
    G = NS.GG()
    x0, x1, y0, y1 = NS.GG_BOX
    def light(cc):
        g = cairo.RadialGradient((x0 + x1) / 2, (y0 + y1) / 2, 10, (x0 + x1) / 2, (y0 + y1) / 2, 160)
        g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(.5, 1, .86, .95); g.add_color_stop_rgb(1, 1, .55, .80)
        cc.rectangle(x0, y0, x1 - x0, y1 - y0); cc.set_source(g); cc.fill()
    G.opening(c, light)
    G.floor_strip(c, "ffe6f0", 24, .9)
    G.posts(c, "4a3426", "2e2018", cap="f4f6ff", mound="dfe6fa")
    rat = .06 * math.sin(t * 17) * power
    G.leaf(c, -2.55 + rat, "7a5a40", line_col="5a3f2c", snow="f4f6ff")      # slammed open toward us, past 90°
    halo(c, x0 - 70, (y0 + y1) / 2, 70, 140, "ffb8e0", .35)                         # pink spill on the planks


def gate_frame_bg(c, t, power=.8, valley=True, night=True):
    """Full-frame close backdrop: the plank gate, wide open, the spring valley behind it, pink light pulling."""
    gradient(c, 0, 0, 2400, 1350, "1b2348", "2e3566")
    for j in range(80):                                    # stars
        rnd = random.Random(j)
        oval(c, rnd.uniform(0, 2400), rnd.uniform(0, 600), 2.5, 2.5, "dfe6ff")
    box(c, 0, 1060, 2400, 300, "c9d2f0", 0)                # snow
    oval(c, 1200, 1060, 1400, 40, "b9c4ea")
    x0, x1, y0, y1 = 760, 1640, 170, 1080
    if valley:
        KT.set_picture(c, "valley_wide", x0, y0, x1 - x0, y1 - y0, (140, 260, 640, 660))
    halo(c, 1200, 640, 900 * power + 200, 700 * power + 150, "ff6fb8", .35 + .25 * power)
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    halo(c, 1200, 620, 420, 360, "ffe0f0", .35 * power)
    c.restore()
    for xx in (x0 - 70, x1):                               # posts + beam
        box(c, xx, y0 - 90, 70, y1 - y0 + 110, "5a4232", 8)
        for q in range(4):
            line(c, ((xx + 16 + q * 14, y0 - 70), (xx + 16 + q * 14, y1 + 10)), "4a3426", 3)
    box(c, x0 - 120, y0 - 140, x1 - x0 + 240, 70, "5a4232", 10)
    box(c, x0 - 120, y0 - 150, x1 - x0 + 240, 22, "eef2ff", 10)         # snow on the beam
    for sg, hx in ((-1, x0 - 70), (1, x1 + 70)):           # open leaves swung toward us
        poly(c, ((hx, y0 - 60), (hx + sg * 300, y0 - 10), (hx + sg * 300, y1 + 60), (hx, y1 + 10)), "6e5240")
        for q in range(1, 5):
            xx = hx + sg * 60 * q
            line(c, ((xx, y0 - 60 + 10 * q), (xx, y1 + 10 + 10 * q)), "4a3426", 4)
    rnd = random.Random(2)
    for j in range(40):                                    # petals blowing out of the valley, snow pulled in
        u = (rnd.random() + t * rnd.uniform(.2, .5)) % 1
        x = 1200 + rnd.uniform(-300, 300) + (rnd.random() - .5) * 1600 * u
        y = 620 + rnd.uniform(-300, 300) + 500 * u
        KT._petal(c, x, y, 9, t * 3 + j, KT.PETAL_COLS[j % 4], .9 * (1 - u))
    streaks(c, t, 1200, 640, int(30 * power), col=(.95, .97, 1), a=.5 * power, r0=380, r1=1500)


def tv_frame_festival(c, k, lower, sub, rosie_slide=None):
    """TV insert showing the festival square (live)."""
    gradient(c, 0, 0, 2400, 1350, "2a2238", "171320")
    x, y, w, h = 300, 190, 1800, 980
    KT.set_picture(c, FS, x, y, w, h, (200, 0, 2000, 1110))
    return x, y, w, h


def festival_people(k, n=6, pull=0., seed=0, floor=F + 40, scale=1.02, xs=None):
    """Foreground festival-goers (front of the baked crowd): cheering, or leaning against the pull."""
    xs = xs or [180, 520, 860, 1540, 1880, 2220][:n]
    for j, x in enumerate(xs):
        if pull > 0:
            w = math.sin(k.t * 3 + j)                     # gusts: they lean and brace, feet stay planted
            pose = A.merge(idle(k, -PULL, "scared"), lean=(-.10 - .04 * w) * pull * PULL, motion_yaw=-.4 * PULL,
                           reach={"l": (-.30 * PULL, -.85 + .06 * w), "r": (-.10 * PULL, -.95 - .04 * w)})
        else:
            pose = A.merge(A.cheer(k.t + j * .4, 1 if j % 2 else -1), emo="happy")
        KT.extra(k, j + seed, x, floor, pose, scale)


def rosie_on_post(k, pull=1., free_hand=None, emo="scared", talking=False, scale=1.):
    """Rosie hangs on to the lamp post, body pulled LEFT (toward the garden); returns her rig."""
    hr = H("ROSIE") * scale
    x = POST[0] - .42 * hr
    sw = math.sin(k.t * 7) * .02 * pull
    gy = POST[1] + (F - POST[1]) * (1 - scale)            # grip height follows a scaled body
    reach = {"r": A.to_reach(x, F, hr, (POST[0] - 6, gy - 20)), "l": A.to_reach(x, F, hr, (POST[0] - 10, gy + 30))}
    if free_hand:
        reach["l"] = free_hand
    base = talk(k, 1, emo, .4) if talking else idle(k, 1, emo)
    yaw = -.15 if talking else (.05 if free_hand else .45)   # holding Ben's hand: torso square to camera (ARM_DIR)
    pose = A.merge(base, motion_yaw=yaw, lean=-.16 * pull + sw, look=(-.7 if talking else -.6, -.1),
                   ankles={"l": (-.24 - .06 * pull, -.0385), "r": (-.10 - .04 * pull, -.0385)}, reach=reach)
    return act(k, "ROSIE", x, F, pose, scale)


def wind_hair(c, rig, t, n=5, d=PULL, col="2b1e18"):
    """A few loose strands flicking in the pull direction (on top of the head ball)."""
    hx, hy, R = rig["head"]
    for j in range(n):                                     # from the crown, flicking up and away (never over the face)
        sx, sy = hx + (j - (n - 1) / 2) * R * .22, hy - R * (.92 - .04 * abs(j - (n - 1) / 2))
        L = R * (.45 + .2 * math.sin(t * 9 + j))
        line(c, ((sx, sy), (sx + d * L, sy - .35 * L + .15 * L * math.sin(t * 11 + j))), col, R * .07)


# ------------------------------------------------------------------ c07_n1 festival
def festival_wide(k):
    """Festival night: the square full of people, lanterns going up, Rosie + Mom + Maya + Omar in the front row."""
    c, t = k.c, k.t
    sky_lanterns(c, t, 50, rise=1.4, y1=700)
    festival_people(k, 4, xs=[160, 560, 1900, 2260])
    # C5: the four leads stand nearer + bigger in a warm light pool (in the crowd they read as extras in lead colours)
    halo(c, 1310, F - 160, 520, 300, "ffd28a", .28)
    fs = 1.14
    act(k, "MOM", 990, F + 95, A.merge(idle(k, 1, "smile"), look=(.3, -.9)), fs)
    r = act(k, "ROSIE", 1170, F + 95, A.merge(A.offer(1, -.95, .18), emo="happy", look=(.2, -.9)), fs)
    paper_lantern(c, r["hands"]["r"][0], r["hands"]["r"][1] - 40 - 60 * ease(seg(k.p, .4, 1)), 1.3)
    act(k, "OMAR", 1430, F + 95, A.merge(A.cheer(t, -1), emo="happy"), fs)
    act(k, "MAYA", 1640, F + 95, A.merge(idle(k, -1, "smile"), look=(-.2, -.9)), fs)


def festival_live(k):
    """TV: the festival LIVE — lanterns rising over the square."""
    c, t = k.c, k.t
    x, y, w, h = tv_frame_festival(c, k, "", "")
    c.save(); c.rectangle(x, y, w, h); c.clip()
    sky_lanterns(c, t, 45, seed=3, rise=1.6, y0=y, y1=y + 600, x0=x, x1=x + w, s=1.3)
    c.restore()
    KT.tv_bezel(c, x, y, w, h, True, "LANTERN FESTIVAL: 30,000 PEOPLE", "LIVE FROM THE TOWN SQUARE · LANTERN FESTIVAL", t)


# ------------------------------------------------------------------ c07_n2 / n3 alone at the gate
def gate_glow(c, t, a=1.):
    import shots_c01 as C01
    C01.gate_glow(c, t, a)


def ben_alone_garden(k):
    """Ben (2,000 years, blue hoodie, hair + beard) alone in the snowy garden; the gate glows behind the shed."""
    c = k.c
    gate_glow(c, k.t, .8)
    h = hb("warrior_home") * .97
    x = KT.walk_from(k, h, 940, 1, .45, t1=k.dur * .45)       # a few slow steps toward the glow, then stands
    pose = walking(k, 1, .45, "sad") if k.u < k.dur * .45 else idle(k, 1, "sad")
    warrior(k, x, GF + 10, A.merge(pose, motion_yaw=.5, look=(.8, -.2)), .97)
    for j in range(3):                                     # breath puffs
        u = (k.t * .5 + j / 3) % 1
        rig = k.rigs["BEN"]
        hx, hy, R = rig["head"]
        halo(c, hx + R * (1.1 + .8 * u), hy + R * .3 - 30 * u, 26 + 30 * u, 20 + 20 * u, "ffffff", .35 * (1 - u))


def gate_third_glow(k):
    """Insert: the plank gate glowing again — the third time, petals drifting out into the snow."""
    gate_frame_bg(k.c, k.t, .85)                           # C5: it GLOWS (was .35 = dull)
    import shots_c01 as C01
    c = k.c
    c.save(); c.translate(1200 - 1472 * 3.2, 640 - 866 * 3.2); c.scale(3.2, 3.2)
    C01.gate_glow(c, k.t, 1.0)
    c.restore()


def ben_stranger(k):
    """Close: his face in the snow, lit pink from the side; nobody here knows him."""
    c = k.c
    gate_glow(c, k.t, .7)
    warrior(k, 1150, GF, A.merge(idle(k, 1, "sad"), motion_yaw=.35, look=(.7, .1)), 1.)


def valley_memory(k):
    """Over there: the valley in spring — cherry trees moving, petals; warm, like a memory."""
    KT.parallax(k)
    import shots_c03 as C03
    C03.hana(k, 1090, 1176, C03.sweep_pose(k, -1, "neutral"), .55)


def ben_to_gate(k):
    """From behind: he walks into the pink light, one hand up against it."""
    c = k.c
    gate_glow(c, k.t, 1.3)
    h = hb("warrior_home") * .58
    x, w_ = KT.walk_to(k, h, 1460, 1, .5)
    y = 990 + 80 * I.clamp((1460 - x) / 300)
    warrior(k, x, y, A.merge(walking(k, 1, .5, "neutral") if w_ else idle(k, 1, "neutral"), face=0.),
            KT.garden_scale("warrior_home", y), view="back")          # v3 E7: fits the gate he walks up to


# ------------------------------------------------------------------ c07_n4 / n5 the pull
def gate_opens_wide(k):
    """Midnight: the gate throws itself open — a pink storm; Ben's back, small against it."""
    c, p = k.c, k.p
    storm(c, k.t, .25 + .75 * ease(seg(p, .1, .7)))
    warrior(k, 1230, GF, A.merge(idle(k, 1, "shock"), face=0., lean=-.04 * p), .97, view="back")


def ben_pulled(k):
    """It pulls: snow streams past him into the gate; he leans back, heels dug in, sliding a little."""
    c, p, t = k.c, k.p, k.t
    storm(c, t, 1.)
    streaks(c, t, GATE[0], GATE[1], 70)
    slide = 30 * math.sin(t * 5)
    rig = warrior(k, 1100 + 40 * p + slide * .2, GF, A.merge(idle(k, 1, "shock"), motion_yaw=.5, lean=-.42,   # C5: hard lean back
                                                           ankles={"l": (-.10, -.0385), "r": (.24, -.0385)},
                                                           look=(.8, -.1), reach={"l": (-.30, -.70), "r": (-.10, -.92)}),
                  1.)
    wind_hair(c, rig, t, d=1, col="5b3a26")


def garden_slides(k):
    """Everything slides toward the pink light: buckets, plant pots, fence planks, snow; the shed door bangs."""
    c, p, t = k.c, k.p, k.t
    storm(c, t, .9)
    rnd = random.Random(8)
    for j in range(22):                                    # C5: more, bigger debris
        u = (rnd.random() * .6 + t * rnd.uniform(.12, .25)) % 1
        x0 = rnd.choice((rnd.uniform(-100, 700), rnd.uniform(2000, 2500)))
        y0 = rnd.uniform(1050, 1300)
        x = lerp(x0, GATE[0], u); y = lerp(y0, GATE[1] + 60, u); s = 2.3 * (1 - .6 * u)
        c.save(); c.translate(x, y); c.rotate(t * rnd.uniform(-3, 3))
        kind = j % 3
        if kind == 0:
            box(c, -40 * s, -12 * s, 80 * s, 24 * s, "8a6a4e", 4)            # fence plank
        elif kind == 1:
            box(c, -18 * s, -20 * s, 36 * s, 40 * s, "b0603a", 6)            # plant pot
        else:
            oval(c, 0, 0, 16 * s, 12 * s, "eef2ff")                           # snow lump
        c.restore()
    streaks(c, t, GATE[0], GATE[1], 80)
    w = math.sin(t * 6)                                    # bracing against the gusts
    warrior(k, 1000, GF + 30, A.merge(idle(k, 1, "shock"), face=.2, lean=-.12 - .03 * w, motion_yaw=.3,
                                      reach={"l": (-.25, -.7 + .05 * w), "r": (-.05, -.95 - .04 * w)}), .97)


def lanterns_tilt(k):
    """Across town: thirty thousand lanterns tilt north; people grab their hats; the crowd leans."""
    c, t, p = k.c, k.t, k.p
    pull = ease(seg(p, 0, .6))
    sky_lanterns(c, t, 70, tilt=-.5 * pull, drift=-260 * pull, rise=1 - pull, y1=700)
    streaks(c, t, -400, 500, int(40 * pull), a=.45)
    festival_people(k, 6, pull=max(pull, .05))


def tv_pull_news(k):
    """TV: the anchor outdoors at the festival, hair flying, lanterns streaking past behind her."""
    c, t = k.c, k.t
    x, y, w, h = tv_frame_festival(c, k, "", "")
    c.save(); c.rectangle(x, y, w, h); c.clip()
    sky_lanterns(c, t, 40, tilt=-.6, drift=-500, rise=0, y0=y, y1=y + 700, x0=x - 200, x1=x + w + 200, s=1.3)
    streaks(c, t, x - 600, y + 500, 50, a=.5)
    rig = act(k, "ANCHOR", 950, y + h + 260, A.merge(talk(k, 1, "shock", .8), motion_yaw=.2, lean=-.08,
                                                     look=(.2, 0), reach={"r": (.18, -.80), "l": (-.30, -.95)}),
              scale=1.7)
    hx, hy = rig["hands"]["r"]
    box(c, hx - 10, hy - 70, 20, 80, "2b2f38", 6); oval(c, hx, hy - 80, 22, 22, "3a3d48")    # microphone
    wind_hair(c, rig, t, 7)
    c.restore()
    KT.tv_bezel(c, x, y, w, h, True, "BREAKING: FESTIVAL PULLED NORTH", "STAY AWAY FROM THE NORTH SIDE OF TOWN", t)


# ------------------------------------------------------------------ c07_n6 / n7 the shed TV
def shed_tv(k):
    """Inside the dark shed: a little old TV on the workbench; on it a girl in a pink hoodie sliding across the
    square. Ben's shoulder and long hair in the foreground (over the shoulder)."""
    c, t, p = k.c, k.t, k.p
    gradient(c, 0, 0, 2400, 1350, "2a2230", "18141e")
    for j in range(9):                                     # planks
        line(c, ((j * 300, 0), (j * 300, 1350)), "221a26", 6)
    for j, (x, y) in enumerate(((300, 300), (420, 280), (2000, 320))):   # tools on the wall
        line(c, ((x, y), (x + 40, y + 260)), "5a4a3a", 12)
    box(c, 600, 960, 1500, 60, "5a4232", 6)                 # workbench
    box(c, 640, 1020, 40, 330, "4a3426", 4); box(c, 2020, 1020, 40, 330, "4a3426", 4)
    tx, ty, tw, th = 980, 470, 720, 470                     # the TV
    halo(c, tx + tw / 2, ty + th / 2, 700, 500, "9ab8ff", .25)
    box(c, tx - 50, ty - 50, tw + 100, th + 100, "7a6a58", 30)
    box(c, tx + tw - 10, ty + th + 50, 60, 20, "3a3d48", 4)
    line(c, ((tx + 200, ty - 50), (tx + 120, ty - 200)), "3a3d48", 6); line(c, ((tx + 500, ty - 50), (tx + 600, ty - 210)), "3a3d48", 6)
    KT.set_picture(c, FS, tx, ty, tw, th, (300, 200, 1900, 1050))
    c.save(); c.rectangle(tx, ty, tw, th); c.clip()
    sky_lanterns(c, t, 18, tilt=-.6, drift=-300, rise=0, y0=ty, y1=ty + 200, x0=tx, x1=tx + tw, s=.5)
    rx = lerp(tx + tw * .85, tx + tw * .45, ease(seg(p, 0, .8)))       # Rosie slides left across the square
    fl = math.sin(t * 9)                                   # C5: she flails + wobbles while sliding (was static)
    with KT.no_rec():                                      # Rosie on the TV picture (sliding on the ice)
        act(k, "ROSIE", rx, ty + th - 30, A.merge(idle(k, 1, "scared"), lean=-.12 + .06 * math.sin(t * 5), motion_yaw=.4,
                                                  mouth=.6, reach={"l": (-.3 - .08 * fl, -.9 + .12 * fl), "r": (.25 + .06 * fl, -.7 - .15 * fl)}),
            .5, key="ROSIE_TV")
    c.restore()
    c.save(); c.set_source_rgba(1, 1, 1, .05 + .03 * math.sin(t * 20)); c.rectangle(tx, ty, tw, th); c.fill(); c.restore()
    for j in range(0, th, 8):                              # scan lines
        line(c, ((tx, ty + j), (tx + tw, ty + j)), "000000", 1)
    warrior(k, 640, 1420, A.merge(idle(k, 1, "neutral"), face=0.), 1.45, view="back")   # v5: 430 → 640, back of his head inside the frame


def rosie_grabs_post(k):
    """The square: Rosie slides across the ice toward the left and grabs the lamp post with both hands."""
    c, t, p = k.c, k.t, k.p
    sky_lanterns(c, t, 30, tilt=-.6, drift=-420, rise=0, y1=500)
    streaks(c, t, -400, 700, 40, a=.45)
    grab = seg(p, 0, .35)
    if grab < 1:
        hr = H("ROSIE")
        x = lerp(2150, POST[0] - .42 * hr, ease(grab))
        act(k, "ROSIE", x, F, A.merge(idle(k, 1, "scared"), lean=-.12, motion_yaw=.4,
                                      reach={"l": (-.3, -.9), "r": (.30, -.75)}))
    else:
        rig = rosie_on_post(k, 1.)
        wind_hair(c, rig, t)


def ben_doesnt_remember(k):
    """Close in the shed, TV light on his face: he doesn't know her name — but he is already turning to run."""
    c, p, t = k.c, k.p, k.t
    gradient(c, 0, 0, 2400, 1350, "2a2230", "18141e")
    for j in range(9):                                     # the shed planks, tools, a shelf with paint tins
        line(c, ((j * 300 + 40, 0), (j * 300 + 40, 1350)), "221a26", 8)
    for x in (260, 380):
        line(c, ((x, 260), (x + 50, 560)), "5a4a3a", 14); box(c, x + 30, 540, 50, 40, "6a6a74", 6)
    box(c, 1950, 420, 380, 24, "4a3426", 4)
    for j, col in enumerate(("8a3a3a", "3a5a8a", "6a7a3a")):
        box(c, 1990 + j * 110, 340, 80, 80, col, 8)
    box(c, 0, 1060, 2400, 50, "4a3426", 4)                  # workbench edge in front of him
    fl = .30 + .06 * math.sin(t * 20) + .04 * math.sin(t * 7.3)
    halo(c, 1750, 640, 700, 600, "9ab8ff", fl)              # the TV off-screen right flickers on him
    rig = warrior(k, 1150, 1330, A.merge(idle(k, 1, "neutral" if p < .5 else "shock"),
                                         motion_yaw=.4 - .9 * ease(seg(p, .55, 1)), look=(.8, -.1)), 1.65)
    hx, hy, R = rig["head"]
    halo(c, hx + R * .6, hy, R * 1.3, R * 1.3, "b8cfff", .22 * (1 - ease(seg(p, .55, 1))))   # blue light on his face


def feet_x(ts, u):
    """Ben's x in feet_running: runs left from x=1700 (gait travel, no slide)."""
    h = hb("warrior_home")
    tr = lambda tt: I.run(tt, 1.6, facing=-1)["travel"]
    return 1700 - abs(h * (tr(ts + u) - tr(ts)))


def feet_running(k):
    """Close on his feet: sneakers pounding through the snow, snow kicked up (the camera runs with him)."""
    c = k.c
    gate_glow(c, k.t, .5)
    h = hb("warrior_home")
    x = feet_x(k.t - k.u, k.u)
    warrior(k, x, GF, A.merge(walking(k, -1, 1.6, "angry", run=True)), 1.)
    rnd = random.Random(int(k.t * 6))
    for j in range(6):
        halo(c, x + rnd.uniform(-80, 120), GF - rnd.uniform(0, 60), 30, 20, "ffffff", .6)


# ------------------------------------------------------------------ c07_n8 the run
def lantern_hop(k):
    """He runs over the lanterns: low sky lanterns blown into a line over the square; he hops from top to top."""
    c, t = k.c, k.t
    sky_lanterns(c, t, 30, tilt=-.6, drift=-420, rise=0, y1=500)
    h = hb("warrior_home")
    x0 = 470                                            # v2c: start clear of the cocoa cart (read as standing on it)
    u = KT.mt(k) * MV.DUR["lantern_run"] / max(k.dur, 1e-3)      # v2: slow-motion moment mid-run
    m = MV.lantern_run(u, x0, F, h, d=1, stage=5, outfit="hoodie")
    KT.trail(k, lambda q: MV.lantern_run(max(q, 0.), x0, F, h, d=1, stage=5, outfit="hoodie"), u, 3, .035, .22,
             "warrior_home")
    cap_y = F - .80 * h
    for i in range(8):
        cx = x0 + i * .62 * h
        bob = 4 * math.sin(t * 3 + i)                       # big lanterns: their tops are the stepping stones
        paper_lantern(c, cx, cap_y + 27 * 2.6 + bob, 2.6, .03 * math.sin(t * 2 + i))
    KT.play_move(k, m, "warrior_home", drop_under=True)
    import nv_real as R                                 # v2: the lamp posts stand on the front floor → in front of him
    for lx in R.LAMPS_X:
        R.festival_lamp(c, lx)


def cart(c, x, floor, s=1., shake=0., name="HOT COCOA"):
    """Food cart (left edge x): box, striped awning, two wheels."""
    y = floor
    x += shake
    box(c, x, y - 300 * s, 360 * s, 200 * s, "f2c14e", 14)
    for j in range(6):
        box(c, x + j * 60 * s, y - 380 * s, 60 * s, 50 * s, "e0283c" if j % 2 else "fff4e0", 4)
    line(c, ((x + 20 * s, y - 330 * s), (x + 20 * s, y - 300 * s)), "6a4a30", 8)
    line(c, ((x + 340 * s, y - 330 * s), (x + 340 * s, y - 300 * s)), "6a4a30", 8)
    box(c, x + 60 * s, y - 280 * s, 240 * s, 50 * s, "3a2a24", 6)
    label(c, name, x + 180 * s, y - 252 * s, 28 * s, "ffffff")
    for wx in (x + 70 * s, x + 290 * s):
        oval(c, wx, y - 50 * s, 50 * s, 50 * s, "3a3d48"); oval(c, wx, y - 50 * s, 18 * s, 18 * s, "c9ccd3")


def cart_stop(k):
    """A runaway food cart rolls at him; he plants his feet and stops it with one straight palm (v3 E4: the cart's
    back face stops exactly at his REAL palm — dry rig first — and the cart is drawn BEHIND him so the palm sits on it)."""
    c, t, p = k.c, k.t, k.p
    streaks(c, t, -400, 700, 40, a=.45)
    h = hb("warrior_home")
    bx = 1000
    hit = .32                                              # C5: cart already rolling in frame at the cut
    shake = 8 * math.sin(t * 40) * (1 - seg(p, hit, hit + .2)) if p >= hit else 0
    braced = seg(p, hit - .15, hit)
    # ONE straight palm on the cart like the truck stop (the near arm's shoulder sits behind the torso in this 3/4
    # view and cannot reach past his chest — two hands made the cart touch his body); rear fist at the hip
    pose = A.merge(idle(k, 1, "angry"), motion_yaw=.72, lean=.10 * braced, root_y=.08 * braced,
                   ankles={"l": (-.24, -.0385), "r": (.16, -.0385)}, hands={"l": "fist", "r": "palm"},
                   reach={"r": A.to_reach(bx, F, h, (bx + .62 * h + shake, F - .53 * h)),
                          "l": A.to_reach(bx, F, h, (bx - .06 * h, F - .44 * h))})
    rig = KT.dry(k, warrior, bx, F, pose)
    contact = rig["hands"]["r"][0] - 12 - shake           # the palm overlaps the cart's back face
    cx = lerp(1900, contact, seg(p, 0, hit)) if p < hit else contact
    cart(c, cx, F + 20, 1.1, shake)
    warrior(k, bx, F, pose)
    KT.impact(k, contact, rig["hands"]["r"][1], h)            # v2 action: impact on the palm


GRANDPA = I.Ch("GRANDPA", "6b5a4e", pants="3a3530", hair="cap", hair_col="b9b9c2", head="2a2420")


def grandpa_pull(k):
    """A grandpa slides past on the ice, arms out; Ben catches his hand and pulls him up onto his feet."""
    c, t, p = k.c, k.t, k.p
    streaks(c, t, -400, 700, 40, a=.45)
    h = hb("warrior_home")
    bx = 950
    hit = .35                                              # C5: in frame from the start, sliding low + tipping back
    gx = lerp(1800, bx + .62 * h, seg(p, 0, hit)) if p < hit else bx + .62 * h
    up = ease(seg(p, hit, hit + .3))
    fl = math.sin(t * 10) * (1 - up)
    g_pose = A.merge(idle(k, -1, "scared" if up < .5 else "happy"), motion_yaw=-.4, lean=-.40 * (1 - up) + .05 * fl,
                     root_y=.16 * (1 - up), ankles={"l": (-.30 * (1 - up) - .08, -.0385), "r": (-.10 * (1 - up) + .08, -.0385)},
                     reach={"r": (-.36, -.42 - .20 * up), "l": (.30 + .04 * fl, -.40 * (1 - up) - .3 * up)}, _mq_air=False)
    g = act(k, "GRANDPA", gx, F, g_pose, .95, ch=GRANDPA)
    box(c, g["head"][0] - 60, g["head"][1] + g["head"][2] * .8, 120, 26, "b8322a", 10)      # scarf
    target = g["hands"]["r"] if p > hit - .1 else (bx + .45 * h, F - .55 * h)
    warrior(k, bx, F, A.merge(idle(k, 1, "angry"), motion_yaw=.5, lean=-.04 * up,
                              reach={"r": A.to_reach(bx, F, h, target)}))


def reach_post(k):
    """He reaches the lamp post: Rosie hanging on with both hands, her feet off the ground in the pull."""
    c, t = k.c, k.t
    sky_lanterns(c, t, 30, tilt=-.6, drift=-420, rise=0, y1=450)
    streaks(c, t, -400, 700, 40, a=.45)
    rig = rosie_on_post(k, 1.)
    wind_hair(c, rig, t)
    h = hb("warrior_home")
    x, w_ = KT.walk_to(k, h, POST[0] - .42 * H("ROSIE") - .70 * h, 1, 1.4, run=True)
    warrior(k, x, F, A.merge(walking(k, 1, 1.4, "angry", run=True) if w_ else idle(k, 1, "shock")))


# ------------------------------------------------------------------ c07_n9 – r1 her hand
def two_at_post(k, ben_emo="shock", rosie_emo="scared", rosie_talk=False, ben_pose=None):
    c, t = k.c, k.t
    h = hb("warrior_home")
    hr = H("ROSIE")
    rx = POST[0] - .42 * hr
    bx = rx - .62 * h
    meet = ((rx + bx) / 2 - 10, F - .52 * h)                # the clasp sits clearly between the two bodies
    rig_r = rosie_on_post(k, .7, free_hand=A.to_reach(rx, F, hr, meet), emo=rosie_emo, talking=rosie_talk)
    wind_hair(c, rig_r, t)
    pose = ben_pose or idle(k, 1, ben_emo)
    pose = A.merge(pose, motion_yaw=.5, look=(.7, -.1), reach={"r": A.to_reach(bx, F, h, meet)})
    rig = warrior(k, bx, F, pose)
    hx, hy = rig["hands"]["r"]
    oval(c, hx, hy, rig["head"][2] * .2, rig["head"][2] * .2, "16161b")      # his hand closed over hers
    return rig, rig_r


def rosie_grabs_hand(k):
    c, t = k.c, k.t
    sky_lanterns(c, t, 25, tilt=-.6, drift=-420, rise=0, y1=450)
    streaks(c, t, -400, 700, 30, a=.4)
    two_at_post(k)


def bead_b(k):
    """Insert: their hands locked; on her wrist the red string — one bead: B."""
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "2b2a4a", "171629")
    halo(c, 1200, 700, 800, 500, "ffcf7a", .18)
    c.save(); c.translate(1200, 680); c.rotate(-.06 + .02 * math.sin(t * 1.4))
    box(c, 220, -110, 900, 220, "ec7fb0", 70)                  # her pink sleeve (right)
    box(c, -80, -80, 420, 160, "1f1b25", 80)                   # her forearm
    c.new_path(); c.move_to(160, -84); c.curve_to(180, -30, 180, 30, 160, 84)
    c.set_source_rgb(*I.C("d6243a")); c.set_line_width(18); c.stroke()
    oval(c, 172, 92, 30, 30, "f5efe2"); label(c, "B", 172, 100, 36, "b8322a")
    box(c, -1200, -140, 760, 280, "3f86de", 80)                # his blue sleeve (left)
    box(c, -520, -110, 420, 220, "1f1b25", 100)                # his forearm
    oval(c, -110, 0, 150, 140, "1b1820")                       # his fist around her hand
    oval(c, -150, -50, 40, 26, "3a3542")
    c.restore()
    KT.sparkle_motes(c, t, 10, 7, (900, 600, 500, 200), (1, .9, .8), .7)


def ben_rosie(k):
    """Close: he looks at her — 'Rosie.' Wind, lanterns streaking behind."""
    c, t = k.c, k.t
    sky_lanterns(c, t, 25, tilt=-.6, drift=-420, rise=0, y1=500)
    rig, _ = two_at_post(k, "shock")
    wind_hair(c, rig, t, d=-1, col="5b3a26")


def name_back(k):
    """Two thousand years, her name back in one second: a warm memory of the kitchen blooms behind his head."""
    c, t, p = k.c, k.t, k.p
    a = ease(seg(p, .1, .6))
    rig, _ = two_at_post(k, "happy")
    hx, hy, R = rig["head"]
    c.save(); c.push_group()
    box(c, hx - 6.2 * R, hy - 3.3 * R, 5.6 * R + 16, 3.1 * R + 16, "fff4e0", 14)
    KT.set_picture(c, K, hx - 6.2 * R + 8, hy - 3.3 * R + 8, 5.6 * R, 3.1 * R, (300, 300, 1800, 1000))
    c.pop_group_to_source(); c.paint_with_alpha(.85 * a); c.restore()
    KT.sparkle_motes(c, t, 20, 9, (hx - 600, hy - 400, 1200, 500), (1, .9, .7), a)


def rosie_took_long(k):
    c, t = k.c, k.t
    sky_lanterns(c, t, 20, tilt=-.6, drift=-420, rise=0, y1=500)
    two_at_post(k, "happy", "smile", rosie_talk=True)


# ------------------------------------------------------------------ c07_n11 – h3 back at the gate, Hana
def carry_rosie(k):
    """He carries her back through the snowy garden toward the pink gate — v4 E8 (owner: carries must read): side
    view, the same clean cradle as catch_person (her body IN FRONT of his chest, head raised on his near side and fully
    visible, legs over his far forearm, only his hands drawn over her), walking right toward the gate.
    (v2/v3: from behind with only her head over his shoulder = a floating head / head behind his arm.)"""
    c, t, p = k.c, k.t, k.p
    storm(c, t, .7)
    streaks(c, t, GATE[0], GATE[1], 40)
    h = hb("warrior_home")
    x = 900 + KT.wdx(k, h, .55)                            # foot-locked walk to the gate; ends ≈1230 = his x in c07_n11_02
    y = GF + 40
    m = MV.catch_person(2.4, x, y, h, d=1, stage=5, outfit="hoodie", who="ROSIE")
    w = I.walk(t, .55, facing=1)
    for e in m["cast"]:
        if e["who"] == "BEN":
            q = dict(e["pose"]); q.update(ankles=w["ankles"], travel=w["travel"], emo="sad" if p < .6 else "neutral",
                                          stance=w.get("stance", ("l", "r")))
            q["root_y"] = w.get("root_y", 0.)
            e["pose"] = q
        else:
            e["pose"] = dict(e["pose"], emo="scared" if p < .5 else "sad")
    m["planted"] = {}
    KT.play_move(k, m, "warrior_home")


def hana_small(k, x, floor, pose, scale):
    import shots_c03 as C03
    return C03.hana(k, x, floor, pose, scale)


def hana_in_gate(k):
    """The gate wide open; in the light, on the valley side, stands Master Jun with his staff."""
    c, t = k.c, k.t
    storm(c, t, .55)
    import shots_c03 as C03
    hana_small(k, GATE[0] + 10, 975, C03.jlean(k, -1, "neutral", hand="l", ang=.08), .62)
    warrior(k, 1230, GF, A.merge(idle(k, 1, "shock"), face=0.), .97, view="back")     # where the carry ended
    act(k, "ROSIE", 1010, GF + 10, A.merge(idle(k, 1, "scared"), face=0.), .9, view="back")


HANA_C = 1.55                               # Jun scale in the gate close-ups


def hana_gate_close(k, pose, ben_back=True, smile=False):
    c, t = k.c, k.t
    gate_frame_bg(c, t, .8)
    rig = act(k, "JUN", 1260, 1090, pose, HANA_C)
    if ben_back:
        warrior(k, 560, 1460, A.merge(idle(k, 1, "neutral"), face=0.), 1.45, view="back")
    return rig


def hana_one_way(k):
    import shots_c03 as C03
    hana_gate_close(k, C03.jlean(k, -1, "neutral", True, hand="l", ang=.08, motion_yaw=-.3, look=(-.6, .1)))


def ben_sees_wrist(k):
    """Close: Ben's eyes drop to Jun's wrist."""
    c = k.c
    storm(c, k.t, .5)
    warrior(k, 1150, GF, A.merge(idle(k, 1, "shock"), motion_yaw=.4, look=(.6, .8)), 1.)


def hana_wrist(k):
    """Insert: Jun's old wrist — a faded red string, one bead worn smooth, no letter."""
    import shots_c01 as C01
    C01.hana_bracelet_ff(k)


def hana_brother(k):
    """Close: Jun remembers — a small boy's silhouette fades in beside him in the light, then fades away."""
    c, t, p = k.c, k.t, k.p
    gate_frame_bg(c, t, .6)
    a = ease(seg(p, .15, .45)) * (1 - ease(seg(p, .75, .95)))
    if a > 0:
        c.save(); c.push_group()
        boy = I.Ch("BROTHER", "c9a86a", pants="6a5060", hair="short", hair_col="1a1414", head="2a2420")
        with KT.no_rec():                                  # a faded memory, not a person in the scene
            I.draw_char(c, boy, 1560, 1090, CA.M(1.10) * HANA_C, A.merge(idle(k, -1, "happy"), look=(-.5, -.3)), t)
        c.pop_group_to_source(); c.paint_with_alpha(.45 * a); c.restore()
        halo(c, 1560, 800, 260, 380, "ffe6c0", .25 * a)
    import shots_c03 as C03
    act(k, "JUN", 1260, 1090, C03.jlean(k, -1, "sad", True, hand="l", ang=.08, motion_yaw=-.2, look=(-.4, .2)), HANA_C)
    warrior(k, 800, 1460, A.merge(idle(k, 1, "sad"), face=0.), 1.45, view="back")   # v5: 560 → 800, back of his head inside the frame


def hana_waited(k):
    import shots_c03 as C03
    hana_gate_close(k, C03.jlean(k, -1, "smile", True, hand="l", ang=.08, motion_yaw=-.3, look=(-.6, .1)))


# ------------------------------------------------------------------ c07_n13 – n14
def lanterns_rush(k):
    """The pull gets stronger: lanterns rush past them over the snow into the gate (wide, handheld)."""
    c, t = k.c, k.t
    storm(c, t, 1.)
    rnd = random.Random(21)
    for j in range(26):
        u = (rnd.random() + t * rnd.uniform(.25, .45)) % 1
        x = lerp(-150, GATE[0], u); y = lerp(rnd.uniform(200, 900), GATE[1], u)
        paper_lantern(c, x, y, 1.4 * (1 - .6 * u), .6, 1)
    streaks(c, t, GATE[0], GATE[1], 80)
    w = math.sin(t * 5)                                    # gusts: both brace against the pull
    act(k, "ROSIE", 880, GF + 20, A.merge(idle(k, 1, "scared"), face=0., lean=.06 + .04 * w,
                                          reach={"l": (-.22, -.80 - .05 * w), "r": (.22, -.78 + .05 * w)}),
        .92, view="back")
    warrior(k, 1100, GF + 10, A.merge(idle(k, 1, "neutral"), face=0., lean=.05 + .03 * math.sin(t * 5 + 1),
                                      reach={"l": (-.30, -.62)}), .97, view="back")      # an arm out in front of her


def ben_take_back(k):
    """Close: he lets go of all of it — 'Take them back. All.'"""
    c, t = k.c, k.t
    storm(c, t, .8)
    streaks(c, t, GATE[0], GATE[1], 50)
    rig = warrior(k, 1150, GF, A.merge(talk(k, 1, "focused", .3), motion_yaw=.35, look=(.8, -.1)), 1.)
    wind_hair(c, rig, t, d=1, col="5b3a26")


def years_pour(k):
    """Two thousand years pour out of him like petals: the beard, the hair, the muscle stream into the gate as
    pink petals until a skinny boy in a hoodie is left."""
    c, t, p = k.c, k.t, k.p
    storm(c, t, .8)
    m = ease(seg(p, .2, .85))
    x = 1100
    if m < 1:
        c.save(); c.push_group()
        st, outfit, beard, mane = KT.BEN["warrior_home"]
        with (KT.no_rec() if m >= .5 else _nullctx()):     # QA follows the brighter of the two cross-fade copies
            ben(k, "warrior_home", x, GF, A.merge(idle(k, 1, "focused"), motion_yaw=.3, look=(.8, -.1),
                                                 beard=beard * (1 - m), mane=mane * (1 - m)))
        c.pop_group_to_source(); c.paint_with_alpha(1 - m); c.restore()
    if m > 0:
        c.save(); c.push_group()
        with (KT.no_rec() if m < .5 else _nullctx()):
            normal(k, x, GF, A.merge(idle(k, 1, "shock"), motion_yaw=.3, look=(.8, -.1)))
        c.pop_group_to_source(); c.paint_with_alpha(m); c.restore()
    rnd = random.Random(31)
    hb_ = hb("warrior_home")
    n = int(160 * math.sin(math.pi * I.clamp(p * 1.2)))
    for j in range(n):                                     # petals leaving his body toward the gate
        u = (rnd.random() + t * rnd.uniform(.3, .6)) % 1
        sx = x + rnd.uniform(-.25, .25) * hb_; sy = GF - rnd.uniform(.05, .95) * hb_
        px = lerp(sx, GATE[0], u); py = lerp(sy, GATE[1], u) - 120 * math.sin(math.pi * u)
        KT._petal(c, px, py, 10, t * 4 + j, KT.PETAL_COLS[j % 4], .95 * (1 - u * .5))


def normal_hands(k):
    """Now he's just Ben: skinny arms, hoodie too big — he looks at his hands."""
    c, t = k.c, k.t
    storm(c, t, .7)
    normal(k, 1150, GF, A.merge(idle(k, 1, "shock"), motion_yaw=.3, look=(.30, .45),       # C5: hands raised to look at
                                reach={"l": (.24, -.70 + .02 * math.sin(t * 2)), "r": (.34, -.67)},
                                hands={"l": "open", "r": "open"}))


def gate_back_bg(c, t, power=.8):
    """Full-frame: the open plank gate seen from behind the pushers; snow; pink light through the opening."""
    gradient(c, 0, 0, 2400, 1350, "1b2348", "2e3566")
    box(c, 0, 880, 2400, 470, "c9d2f0", 0)
    halo(c, 1200, 600, 900, 600, "ff6fb8", .35 + .3 * power)
    KT.set_picture(c, "valley_wide", 860, 240, 680, 640, (160, 300, 620, 600))
    halo(c, 1200, 560, 360, 300, "ffe0f0", .4 * power)
    streaks(c, t, 1200, 560, int(40 * power), col=(.95, .97, 1), a=.5 * power, r0=300, r1=1400)


def push_scene(k, crew, close_k, alone=False, mt=None):
    c, t = k.c, k.t
    gate_back_bg(c, t, .9 - .7 * close_k)
    h = hb("normal") * 1.35
    tt = mt if mt is not None else 0.
    m = MV.gate_push(tt, 1200, 1300, h, d=1, stage=1, outfit="hoodie", crew=crew, close=True, alone=alone,
                     power=0. if alone else 1.)
    KT.play_move(k, m, "normal")
    return m


def gate_too_heavy(k):
    """From behind: Ben alone pushes the leaf with all he has; it doesn't move an inch."""
    shake = .03 * math.sin(k.t * 30)
    push_scene(k, ("ROSIE", "OMAR"), 0., alone=True, mt=.3 + shake)


def hands_grab(k):
    """Insert on the plank: his small hands slipping — then a pair of pink sleeves slaps on, then green ones."""
    c, t, p = k.c, k.t, k.p
    gradient(c, 0, 0, 2400, 1350, "6e5240", "5a4232")
    for j in range(7):
        line(c, ((j * 360 + 80, 0), (j * 360 + 80, 1350)), "4a3426", 10)
    box(c, 0, 420, 2400, 60, "3a3a40", 0); box(c, 0, 960, 2400, 60, "3a3a40", 0)
    halo(c, 1200, 680, 1300, 800, "ff6fb8", .15)

    def arm(x, y, ang, col, s=1.):
        c.save(); c.translate(x, y); c.rotate(ang)
        box(c, -1100 * s, -70 * s, 900 * s, 140 * s, col, 60 * s)
        box(c, -260 * s, -52 * s, 230 * s, 104 * s, "1f1b25", 50 * s)
        oval(c, 0, 0, 74 * s, 80 * s, "1b1820"); oval(c, -16 * s, -30 * s, 22 * s, 14 * s, "3a3542")
        c.restore()
    slip = 10 * math.sin(t * 25)
    arm(900, 520 + slip, .35, "3f86de", .9)                 # his (blue hoodie, small)
    arm(940, 820 - slip, .25, "3f86de", .9)
    a1 = eout(seg(p, .25, .35))
    if a1 > 0:
        arm(1500 + 900 * (1 - a1), 600, -.2 + math.pi, "ec7fb0", 1.)     # pink sleeve from the right
    a2 = eout(seg(p, .45, .55))
    if a2 > 0:
        arm(1250, 780 + 700 * (1 - a2), -1.25, "4caf6a", 1.)            # green sleeve from below


def omar_arrives(k):
    """Omar bursts in through the snow from the festival, panting; Rosie already at the gate."""
    c, t, p = k.c, k.t, k.p
    storm(c, t, .7)
    hr = H("OMAR")
    x, w_ = KT.walk_to(k, hr, 1120, 1, 1.5, run=True, t_stop=k.dur * .75)
    normal(k, 1300, GF - 30, A.merge(idle(k, 1, "angry"), face=0., lean=.08), .9, view="back")
    act(k, "ROSIE", 1500, GF - 30, A.merge(idle(k, 1, "angry"), face=0., lean=.08), .85, view="back")
    if w_:
        act(k, "OMAR", x, GF + 30, A.merge(walking(k, 1, 1.5, "angry", run=True)), 1.02)   # v2c: on the lawn slope
    else:                                                  # C5: arrives and grabs the gate with them (back view)
        act(k, "OMAR", x, GF + 30, A.merge(idle(k, 1, "angry"), face=0., lean=.08), 1.02, view="back")


def omar_weve_met(k):
    """Side by side at the leaf, both pushing; Omar turns his head, grins: 'Hi. I'm Omar. We've met.'"""
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "1b2348", "2e3566")
    box(c, 0, 1120, 2400, 230, "c9d2f0", 0)
    halo(c, 2300, 600, 700, 900, "ff6fb8", .5)
    lx = 1950                                               # the leaf surface they push (right)
    ho, hb_ = H("OMAR"), hb("normal")
    # C5: both push the leaf (Omar's hand was on Ben's back): Ben a step farther, Omar nearer the camera
    # v2c: Ben pushes the leaf alone (crouched, straining); Omar has just run up and stands a step to his left,
    # panting, and introduces himself — the three push in c07_n16. (v1/C5: both pushed at the same x → Omar's head
    # sat on Ben's chest, a "totem".)
    h = hb_ * 1.05
    xx = lx - .52 * h
    reach = {"l": A.to_reach(xx, 1250, h, (lx, 1250 - .40 * h)), "r": A.to_reach(xx, 1250, h, (lx, 1250 - .48 * h))}
    hO = ho * .97
    act(k, "OMAR", xx - .95 * h, 1200, A.merge(talk(k, 1, "smile", .4), motion_yaw=.45, look=(.6, .2),
                                                 lean=.06 + .02 * math.sin(t * 5), root_y=.01 * math.sin(t * 5)), .97)
    normal(k, xx, 1250, A.merge(idle(k, 1, "angry"), motion_yaw=.7, lean=.28 + .03 * math.sin(t * 4), root_y=.13,
                                reach=reach, ankles={"l": (-.34, -.0385), "r": (-.05, -.0385)}), 1.05)
    rb = k.rigs["BEN"]
    lx = max(rb["hands"]["l"][0], rb["hands"]["r"][0]) + .25 * rb["head"][2] * .2   # the leaf sits AT his palms
    box(c, lx, 0, 600, 1350, "6e5240", 0)
    for j in range(3):
        line(c, ((lx + 80 + j * 150, 0), (lx + 80 + j * 150, 1350)), "4a3426", 8)


def hana_smiles(k):
    """Close: Jun in the light, leaning on the staff — he smiles, for the first time in a thousand years."""
    import shots_c03 as C03
    hana_gate_close(k, C03.jlean(k, -1, "neutral" if k.p < .3 else "happy", hand="l", ang=.08, motion_yaw=-.2,
                                 look=(-.5, .1)), ben_back=False)


def three_push(k):
    """From behind: Rosie, Ben, Omar push; the leaves swing shut; the pink light narrows."""
    u = k.u * MV.DUR["gate_push"] / max(k.dur, 1e-3)
    push_scene(k, ("ROSIE", "OMAR"), ease(seg(k.p, .1, 1)), mt=u)


def gate_shut(k):
    """Wide: the gate shut, a last puff of petals; the snow falls straight down again. Three kids in the snow."""
    c, t, p = k.c, k.t, k.p
    a = 1 - ease(seg(p, 0, .35))
    if a > 0:
        halo(c, GATE[0], GATE[1], 400 * a + 50, 300 * a + 40, "ff6fb8", .6 * a)
        rnd = random.Random(5)
        for j in range(50):
            u = seg(p, 0, .6)
            x = GATE[0] + rnd.uniform(-1, 1) * 600 * u; y = GATE[1] + rnd.uniform(-1, .3) * 300 * u + 300 * u * u
            KT._petal(c, x, y, 9, t * 3 + j, KT.PETAL_COLS[j % 4], a)
    act(k, "ROSIE", 960, GF, A.merge(idle(k, 1, "happy"), face=0.), .92, view="back")     # C5: kids beside the gate,
    normal(k, 1150, GF, A.merge(idle(k, 1, "neutral"), face=0.), .97, view="back")         # not in front of it
    act(k, "OMAR", 1760, GF, A.merge(idle(k, -1, "happy"), face=0.), .97, view="back")


def lanterns_back(k):
    """On live TV, thirty thousand lanterns float back up into the sky; the square cheers (camera tilts up)."""
    c, t = k.c, k.t
    sky_lanterns(c, t, 80, rise=2.2, y0=-400, y1=800)
    festival_people(k, 6)


def lanterns_back_tv(k):
    """On live TV: the lanterns lift off the square and float back up (the news ticker says so)."""
    c, t = k.c, k.t
    x, y, w, h = tv_frame_festival(c, k, "", "")
    c.save(); c.rectangle(x, y, w, h); c.clip()
    sky_lanterns(c, t, 55, seed=7, rise=2.0, y0=y - 200, y1=y + 700, x0=x, x1=x + w, s=1.3)
    c.restore()
    KT.tv_bezel(c, x, y, w, h, True, "THE LANTERNS ARE BACK", "LIVE FROM THE TOWN SQUARE · LANTERN FESTIVAL", t)


ACT = dict(lanterns_back_tv=lanterns_back_tv, festival_wide=festival_wide, festival_live=festival_live, ben_alone_garden=ben_alone_garden,
           gate_third_glow=gate_third_glow, ben_stranger=ben_stranger, valley_memory=valley_memory,
           ben_to_gate=ben_to_gate, gate_opens_wide=gate_opens_wide, ben_pulled=ben_pulled,
           garden_slides=garden_slides, lanterns_tilt=lanterns_tilt, tv_pull_news=tv_pull_news, shed_tv=shed_tv,
           rosie_grabs_post=rosie_grabs_post, ben_doesnt_remember=ben_doesnt_remember, feet_running=feet_running,
           lantern_hop=lantern_hop, cart_stop=cart_stop, grandpa_pull=grandpa_pull, reach_post=reach_post,
           rosie_grabs_hand=rosie_grabs_hand, bead_b=bead_b, ben_rosie=ben_rosie, name_back=name_back,
           rosie_took_long=rosie_took_long, carry_rosie=carry_rosie, hana_in_gate=hana_in_gate,
           hana_one_way=hana_one_way, ben_sees_wrist=ben_sees_wrist, hana_wrist=hana_wrist,
           hana_brother=hana_brother, hana_waited=hana_waited, lanterns_rush=lanterns_rush,
           ben_take_back=ben_take_back, years_pour=years_pour, normal_hands=normal_hands,
           gate_too_heavy=gate_too_heavy, hands_grab=hands_grab, omar_arrives=omar_arrives,
           omar_weve_met=omar_weve_met, hana_smiles=hana_smiles, three_push=three_push, gate_shut=gate_shut,
           lanterns_back=lanterns_back)

STORMY = {"gate_opens_wide", "ben_pulled", "garden_slides", "lanterns_rush", "ben_take_back", "years_pour",
          "carry_rosie", "hana_in_gate", "ben_sees_wrist", "normal_hands", "omar_arrives", "lanterns_tilt",
          "rosie_grabs_post", "cart_stop", "grandpa_pull", "reach_post"}


def overlay(c, shot, u, t, camera):
    a = shot.action
    if shot.stage.startswith("garden_gate") and a not in STORMY:
        KT.snow_screen(c, t, camera, 50, alpha=.8)
    if shot.stage == FS and a in ("festival_wide", "lanterns_back"):
        KT.snow_screen(c, t, camera, 35, alpha=.6)
    if a == "valley_memory":
        KT.petals_screen(c, t, camera, 40)
        KT.warm_flashback(c, .22)
    if a in ("hana_one_way", "hana_brother", "hana_waited", "hana_smiles"):
        KT.petals_screen(c, t, camera, 24)
    if a == "name_back":
        KT.warm_flashback(c, .12 * ease(seg(u / max(shot.duration, 1e-3), .1, .6)))


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    e = ease(p)
    if a in ("festival_wide",):
        cam = dict(cam); cam["cy"] = lerp(420, 600, e); cam["z"] = lerp(.95, 1.02, e)
    if a == "lanterns_back":
        cam = dict(cam); cam["cy"] = lerp(700, 470, e)
    if a in ("gate_opens_wide", "ben_pulled", "garden_slides", "lanterns_rush", "years_pour", "lanterns_tilt",
             "cart_stop", "grandpa_pull", "ben_take_back", "tv_pull_news"):
        cam = CM.handheld(cam, u, 4)
    if a in ("festival_live", "gate_third_glow", "shed_tv", "bead_b", "hana_one_way", "hana_brother", "hana_waited",
             "hana_smiles", "hana_wrist", "ben_stranger", "ben_rosie", "name_back", "rosie_took_long",
             "ben_sees_wrist", "ben_doesnt_remember", "hands_grab", "omar_weve_met", "normal_hands"):
        cam = dict(cam); cam["z"] *= 1 + .07 * e
    if a == "lantern_hop":                              # follow the runner
        h = KT.hb("warrior_home")
        u_ = u * MV.DUR["lantern_run"] / max(shot.duration, 1e-3)
        cam = dict(cam); cam["cx"] = 300 + .62 * h / .42 * u_ + 250
    if a == "feet_running":
        cam = dict(cam); cam["cx"] = feet_x(shot.start / KT.FPS, u) - 150
    if a == "carry_rosie":
        cam = dict(cam); cam["cx"] = 700 + 120 * u + 150
    if a == "valley_memory":
        cam = dict(cam); cam["z"] = lerp(1.0, 1.08, e); cam["cx"] = lerp(860, 980, e)
    if a == "ben_to_gate":
        cam = dict(cam); cam["z"] *= 1 + .12 * e
    if a in ("gate_too_heavy", "three_push"):
        cam = dict(cam); cam["z"] *= 1 + .05 * e
    return cam
