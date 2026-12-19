"""c01 HOOK — 7 a.m. kitchen: Ben (year 1000: robe, knee-long white beard, petals falling out of it) walks in,
Rosie drops the cereal, he catches every flake with chopsticks, calls her "Rita". Then the gate (garden, night),
three flash-forwards (TV: Leo's wrist + Ben's photo; Hana sweeping with the faded bracelet; the gate storm)."""
import math
import random

import cairo

import nv_kit as KT
from nv_kit import (A, I, CA, MQ, MV, B, act, ben, hb, H, idle, talk, walking, seg, ease, eout, lerp,
                    box, oval, poly, line, label, halo, gradient)

F = 1120                                   # kitchen floor
TABLE = (945, 1425, 920)                   # x0, x1, top
ROSIE_X, BEN_X, MOM_X = 860, 1520, 1840
BOWL = (1080, 920)
FLASHFWD = {"tv_leo_ff", "hana_sweep_ff", "hana_bracelet_ff", "gate_storm_ff", "ben_choose_ff"}

K, KN, GN, VW = "kitchen", "kitchen:night", "garden_gate:night", "valley_wide"

CUTS = [
    ("c01_n0", [B(K, 1560, 700, .95, "beard_entrance", "wide"),
                B(K, 1190, 790, 1.5, "cereal_drop", "medium")], [("", .48)]),
    ("c01_r1", [B(K, 980, 760, 1.75, "rosie_shout", "medium", True)], None),
    ("c01_m1", [B(K, 1800, 760, 1.85, "mom_sleep", "medium", True)], None),
    ("c01_b1", [B(K, 1480, 720, 1.75, "ben_thousand", "medium", True)], None),
    ("c01_b2", [B(K, 1200, 740, 1.3, "ben_rita", "medium", True)], None),
    ("c01_r2", [B(K, 900, 740, 2.3, "rosie_rosie", "close", True)], None),
    ("c01_n1", [B(K, 1450, 700, 2.4, "ben_blank", "close"),
                B(K, 1200, 675, 1.0, "bracelet_r", "close")], [("sister's", .55)]),
    ("c01_n2", [B(GN, 1250, 700, .85, "gate_glow_wide", "wide"),
                B(GN, 1470, 860, 2.2, "gate_close_petals", "close"),
                B(GN, 1472, 866, 3.4, "gate_timelapse", "close")], [("ben found", .25), ("one night", .55)]),
    ("c01_n3", [B(K, 1200, 675, 1.0, "tv_leo_ff", "close"),
                B(K, 1200, 675, 1.0, "tv_leo_ff", "close")], [("broken", .5)]),
    ("c01_n4", [B(VW, 1060, 980, 1.6, "hana_sweep_ff", "medium"),
                B(K, 1200, 675, 1.0, "hana_bracelet_ff", "close")], [("bracelet", .55)]),
    ("c01_n5", [B(GN, 1300, 700, .9, "gate_storm_ff", "wide"),
                B(GN, 1350, 800, 1.5, "ben_choose_ff", "full")], [("and ben", .5)]),
]


# ------------------------------------------------------------------ kitchen people
def rosie(k, x=ROSIE_X, d=1, pose=None, emo="neutral", look=(.5, .2)):
    p = pose or idle(k, d, emo)
    p = A.merge(p, emo=p.get("emo", emo), look=p.get("look", look))
    return act(k, "ROSIE", x, F, p)


def mom(k, x=MOM_X, d=-1, emo="sad", speak=False, mugk=0.):
    """Mom by the counter holding her mug at the chest."""
    hm = H("MOM")
    base = talk(k, d, emo, .35) if speak else idle(k, d, emo)
    rig = act(k, "MOM", x, F, A.merge(base, motion_yaw=.4 * d, look=(.5 * d, .1),
                                         reach={"l" if d < 0 else "r": (d * .17, -.50 - .04 * mugk)}))
    hx, hy = rig["hands"]["l" if d < 0 else "r"]
    KT.mug(k.c, hx + d * 8, hy + 22, 1.0)
    MQ.prop(k.c, "mug", (hx, hy), held_by=("MOM", "l" if d < 0 else "r"))
    return rig


def hook_ben(k, x=BEN_X, d=-1, pose=None, emo="confident", petals=True):
    h = hb("hook")
    p = pose or idle(k, d, emo)
    rig = ben(k, "hook", x, F, A.merge(p, emo=p.get("emo", emo)))
    if petals:                                       # petals drift out of the beard and land on the floor
        hx, hy, R = rig["head"]
        KT.world_petals(k.c, k.t, hx - R * .7, hy + R, hx + R * .7, F - 6, n=6, seed=int(x) % 13, size=9, fall=70)
    return rig


def pile_slots():
    """26 flake spots of a mound INSIDE the bowl (v3 E2): bottom layer just under the rim line, layers narrower and
    higher towards the centre; (dx, dy) from the bowl base point."""
    out, rnd = [], random.Random(2)
    for row, (cnt, half, dy) in enumerate(((7, 58, -40), (6, 48, -50), (5, 38, -60), (4, 28, -69), (3, 17, -77), (1, 0, -84))):
        for j in range(cnt):
            dx = -half + (2 * half * j / (cnt - 1) if cnt > 1 else 0)
            out.append((dx + rnd.uniform(-2, 2), dy + rnd.uniform(-2, 2), rnd.uniform(-.5, .5)))
    return out


PILE = pile_slots()


def table_props(k, stack=0., box_state="held"):
    """Bowl on the table; cereal piled INSIDE it (0..1): back of the bowl → flakes (bottom up) → front wall + front
    lip drawn over the lowest layer, so the pile sits in the bowl, centred, inside the rim."""
    c = k.c
    bx, by = BOWL
    KT.bowl(c, bx, by, 1.0)
    if stack > 0:
        n = int(len(PILE) * stack + .999)
        for dx, dy, a in PILE[:n]:
            KT.flake(c, bx + dx, by + dy, 11, a)
        # front wall of the bowl again (covers the flakes' lower halves below the rim line) + the front lip
        poly(c, ((bx - 80, by - 44), (bx + 80, by - 44), (bx + 52, by), (bx - 52, by)), "f3f0ea")
        line(c, ((bx - 72, by - 30), (bx + 72, by - 30)), "6f9fcf", 4)
        c.save(); c.translate(bx, by - 44); c.scale(1, 13 / 80)
        c.new_path(); c.arc(0, 0, 80, 0, math.pi)
        c.restore(); c.set_source_rgb(*I.C("c9c1b4")); c.set_line_width(3); c.stroke()
    if box_state == "fallen":
        KT.cereal_box(c, BOWL[0] - 170, TABLE[2] - 4, .9, -math.pi / 2 + .05)


# ------------------------------------------------------------------ c01_n0
def kitchen_door_open(c, k):
    """The back door (x 2075–2290) stands open: snowy morning light, a little snow blowing in."""
    x0, x1, y0 = 2075, 2290, 430
    gradient(c, x0, y0, x1 - x0, F - y0, "dfe9f5", "f4f7fb")
    box(c, x0 - 4, y0 - 4, x1 - x0 + 8, 18, "8a5a3a", 3)
    for j in range(16):                              # snowflakes drifting in
        rnd = random.Random(j)
        sx = x0 + (rnd.uniform(0, x1 - x0) - 40 * k.t) % (x1 - x0 + 200) - 100
        sy = y0 + (rnd.uniform(0, F - y0) + 60 * k.t) % (F - y0)
        oval(c, sx, sy, 4, 4, "ffffff")
    poly(c, ((x0, y0), (x0 - 120, y0 - 30), (x0 - 120, F + 40), (x0, F)), "9b6a46")   # door leaf swung in


def beard_entrance(k):
    c = k.c
    kitchen_door_open(c, k)
    h = hb("hook")
    x, walking_ = KT.walk_to(k, h, BEN_X, -1, .8, t_stop=k.dur * .8)
    table_props(k, 0)
    rosie(k, emo="neutral" if k.p < .5 else "shock", look=(.8, -.1))
    rig_r = k.rigs["ROSIE"]
    KT.cereal_box(c, rig_r["hands"]["r"][0], rig_r["hands"]["r"][1] + 40, .9, .5)
    mom(k, emo="neutral")
    p = walking(k, -1, .8, "confident") if walking_ else idle(k, -1, "confident")
    hook_ben(k, x, -1, p)


def cereal_drop(k):
    """Rosie tips the box over the bowl, sees Ben, the box slips: flakes burst into the air, hang there (slow
    motion) and Ben's chopsticks dart in and pluck every one into the bowl, which fills with a neat pile."""
    c, p = k.c, k.p
    slip = .16
    q_s = seg(p, slip, slip + .1)
    pose = A.merge(A.offer(1), motion_yaw=.45, emo="shock" if p > .08 else "neutral", look=(.9, -.2),
                   reach={"r": (.27 - .05 * q_s, -.60 + .1 * q_s), "l": (.2, -.50)})
    rig = rosie(k, pose=pose)
    hx, hy = rig["hands"]["r"]
    if p < slip:
        KT.cereal_box(c, hx + 10, hy + 70, .9, 1.6 + .2 * math.sin(k.t * 3))
        MQ.prop(c, "box", (hx, hy), held_by=("ROSIE", "r"))
        table_props(k, 0)
    else:
        q = seg(p, slip, slip + .12)
        if q < 1:
            KT.cereal_box(c, lerp(hx + 10, BOWL[0] - 170, q), lerp(hy + 70, TABLE[2] - 4, q * q), .9,
                          lerp(1.6, -math.pi / 2 + .05 + math.tau, eout(q)))
        table_props(k, ease(seg(p, .42, .95)), "fallen" if q >= 1 else "none")
    n = len(FLAKES)
    cur = None
    if p > slip:
        tt = min(.55, (p - slip) * k.dur * .8) + .2 * seg(p, .5, 1)
        for j in range(n):
            catch = .40 + .52 * j / n
            x, y, a = flake_pos(j, tt)
            if p < catch:
                if y < TABLE[2] - 8:
                    KT.flake(c, x, y, 11, a)
                    if cur is None and p > .36:
                        cur = (x, y)
            else:
                q = seg(p, catch, catch + .05)
                if q < 1:
                    KT.flake(c, lerp(x, BOWL[0] + PILE[j % len(PILE)][0] * .6, ease(q)), lerp(y, BOWL[1] - 62, ease(q)), 11, a)
    h = hb("hook")
    bx_ = BEN_X - 90
    if cur:
        tx, ty = cur
        reach = (max(-.52, (tx + 60 - bx_) / h), max(-.85, min(-.45, (ty - F) / h)))
        rig = hook_ben(k, bx_, -1, A.merge(idle(k, -1, "focused"), motion_yaw=-.55, look=(-.7, .3),
                                           reach={"l": reach}, hands={"l": "pinch"}), petals=False)
        hx, hy = rig["hands"]["l"]
        KT.chopsticks(c, (hx, hy), (min(hx - 30, tx + 6), ty + 4))
        for j in range(3):                               # speed arcs of the chopsticks
            c.save(); c.set_source_rgba(1, 1, 1, .5 - .15 * j)
            c.set_line_width(5); c.arc(hx - 40, hy - 10, 70 + 22 * j, 3.3 + math.sin(k.t * 23) * .3, 4.3 + math.sin(k.t * 23) * .3)
            c.stroke(); c.restore()
    else:
        hook_ben(k, bx_, -1, A.merge(idle(k, -1, "confident"), reach={"l": (-.2, -.5)}, hands={"l": "pinch"}))
        hx, hy = k.rigs["BEN"]["hands"]["l"]
        KT.chopsticks(c, (hx, hy), (hx - 90, hy - 40))


def burst_flakes(n=30):
    rnd = random.Random(11)
    out = []
    for j in range(n):
        a = -math.pi / 2 + rnd.uniform(-1.1, 1.1)
        v = rnd.uniform(260, 520)
        out.append((math.cos(a) * v, math.sin(a) * v, rnd.uniform(0, 6)))
    return out


FLAKES = burst_flakes()
ORIGIN = (BOWL[0] - 90, TABLE[2] - 120)


def flake_pos(j, tt):
    vx, vy, sp = FLAKES[j]
    g = 520                                          # slow-ish: the hook is a slow-motion moment
    return ORIGIN[0] + vx * tt, ORIGIN[1] + vy * tt + .5 * g * tt * tt, sp + tt * 7


def burst(c, tt):
    for j in range(len(FLAKES)):
        x, y, a = flake_pos(j, min(tt, .9))
        if y < TABLE[2] - 8:
            KT.flake(c, x, y, 11, a)


# ------------------------------------------------------------------ dialogue
def rosie_shout(k):
    table_props(k, 1, "fallen")
    rosie(k, pose=A.merge(A.shout(k.t, 1, at=True), emo="shock", look=(.8, -.1)))
    hook_ben(k, BEN_X - 90, -1, idle(k, -1, "confident"))


def mom_sleep(k):
    hook_ben(k, BEN_X - 90, -1, idle(k, -1, "confident"))
    mom(k, emo="sad", speak=True, mugk=.5 + .5 * math.sin(k.t))


def ben_thousand(k):
    table_props(k, 1, "fallen")
    hook_ben(k, BEN_X - 90, 1, A.merge(talk(k, 1, "confident", .3), motion_yaw=.45, look=(.6, 0)))
    mom(k, emo="shock")


def ben_rita(k):
    """Ben pushes the full bowl across to Rosie with a warm, sure smile."""
    c, p = k.c, k.p
    q = ease(seg(p, .1, .6))
    bx = lerp(BOWL[0] + 160, BOWL[0], q)
    KT.bowl(c, bx, BOWL[1], 1.0)
    rnd = random.Random(2)
    for j in range(20):
        row = j // 6
        KT.flake(c, bx - 45 + (j % 6) * 18 + row * 9, BOWL[1] - 52 - row * 12, 11, rnd.uniform(-.4, .4))
    rosie(k, pose=A.merge(idle(k, 1, "neutral"), look=(.7, -.2)))
    h = hb("hook")
    act_x = BEN_X - 90
    reach = {"l": ((bx + 70 - act_x) / h, (BOWL[1] - 40 - F) / h)} if p < .65 else {}
    hook_ben(k, act_x, -1, A.merge(talk(k, -1, "smile", .3), motion_yaw=-.45, look=(-.7, .2), reach=reach))


def rosie_rosie(k):
    rosie(k, pose=A.merge(talk(k, 1, "shock", .25), motion_yaw=.35, look=(.7, -.25),
                          reach={"l": (.12, -.55)}))


# ------------------------------------------------------------------ c01_n1
def ben_blank(k):
    """Close on Ben: the warm smile freezes, he blinks, looks down at his wrist."""
    p = k.p
    emo = "smile" if p < .35 else "neutral"
    look = (-.5, 0) if p < .5 else (-.3, .8)
    hook_ben(k, BEN_X - 90, -1, A.merge(idle(k, -1, emo), motion_yaw=-.3, look=look,
                                        blink=1. if .38 < p < .46 else 0., reach={"l": (-.12, -.48)}))


def bracelet_r(k):
    """Insert: Ben's black wrist with the red string and the bead R; a petal lands on it."""
    c, t, p = k.c, k.t, k.p
    gradient(c, 0, 0, 2400, 1350, "f4dfcf", "e8c9b0")
    box(c, 200, 880, 2000, 400, "c89a6a", 20)                     # table edge
    c.save(); c.translate(1200, 700); c.rotate(-.12 + .02 * math.sin(t))
    box(c, -900, -120, 720, 240, "f6c6d6", 60)                     # robe sleeve
    box(c, -260, -95, 760, 190, "1f1b25", 90)                      # forearm
    oval(c, 560, 0, 140, 130, "1b1820")                            # hand
    oval(c, 520, -40, 40, 26, "3a3542")
    for j in range(7):                                             # string
        c.save(); c.translate(140 + j * 5, 0)
        c.new_path(); c.move_to(0, -100); c.curve_to(20, -30, 20, 30, 0, 100)
        c.set_source_rgb(*I.C("d6243a")); c.set_line_width(9); c.stroke(); c.restore()
    oval(c, 175, 105, 44, 44, "f0eadc")
    label(c, "R", 175, 120, 48, "a01828")
    c.restore()
    q = seg(p, .3, .9)
    KT._petal(c, lerp(1500, 1330, q), lerp(250, 640, ease(q)), 26, t * 2, KT.PETAL_COLS[0], 1)


# ------------------------------------------------------------------ c01_n2 garden gate
def gate_glow_wide(k):
    """Garden at night: the plank gate behind the shed leaks pink light; Ben (Day 0 hoodie) stands in the snow
    and walks toward it."""
    c = k.c
    gate_glow(c, k.t, 1.0)
    x = 1000.
    for _ in range(2):                               # v3 E7: one garden depth scale (fits the gate at its sill)
        y = 1200 - 210 * I.clamp((x - 1000) / 472)
        x = KT.walk_from(k, CA.height("BEN", 1) * KT.garden_scale("day0", y), 1000, 1, .7)
    y = 1200 - 210 * I.clamp((x - 1000) / 472)
    sc = KT.garden_scale("day0", y)
    act(k, "BEN", x, y, A.merge(walking(k, 1, .7, "shock"), face=.5), scale=sc, stage=1, outfit="hoodie", view="back")


def gate_glow(c, t, a=1.):
    import nv_sets as NS
    x0, x1, y0, y1 = NS.GG_BOX
    halo(c, (x0 + x1) / 2, (y0 + y1) / 2, 260, 230, "ff7ac0", .45 * a * (.85 + .15 * math.sin(t * 2.3)))
    rnd = random.Random(3)
    for j in range(40):
        u = (rnd.random() + t * rnd.uniform(.1, .25)) % 1
        px = (x0 + x1) / 2 + rnd.uniform(-30, 30) - 500 * u * rnd.uniform(.5, 1.2)
        py = (y0 + y1) / 2 + rnd.uniform(-60, 60) + 280 * u + 40 * math.sin(t * 2 + j)
        KT._petal(c, px, py, 7 + 4 * rnd.random(), t * 3 + j, KT.PETAL_COLS[j % 4], .9 * (1 - u * .6))


def gate_close_petals(k):
    c = k.c
    gate_glow(c, k.t, 1.3)
    KT.sparkle_motes(c, k.t, 20, 4, (1300, 720, 340, 300), (1, .8, .92), .9)


def portal(c, t, x0, y0, x1, y1, speed=1.):
    """The valley seen through the gate: spring, sun racing across the sky (1 night here = 1,000 years there)."""
    KT.set_picture(c, "valley_wide", x0, y0, x1 - x0, y1 - y0, (760, 160, 720, 900))
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    ph = (t * speed) % 1
    sx = lerp(x0 - 20, x1 + 20, ph); sy = y0 + 40 + 60 * (2 * ph - 1) ** 2
    halo(c, sx, sy, 60, 60, "fff1b0", .9)
    c.new_path(); c.arc(sx, sy, 13, 0, math.tau); c.set_source_rgb(1, .97, .8); c.fill()
    night = .5 + .5 * math.cos(t * speed * math.tau * 2)
    c.set_source_rgba(.12, .14, .32, .35 * night); c.paint()
    c.restore()


def gate_timelapse(k):
    c = k.c
    import nv_sets as NS
    x0, x1, y0, y1 = NS.GG_BOX
    portal(c, k.t, x0 + 8, y0 + 8, x1 - 8, y1 - 2, 1.6)
    NS.GG().floor_strip(c, "dff2d8", 26, .9)                # v3 E7: the valley's grass floor through the opening
    halo(c, (x0 + x1) / 2, (y0 + y1) / 2, 160, 140, "ff9ad0", .35)
    gate_glow(c, k.t, .7)


# ------------------------------------------------------------------ c01_n3 flash-forward TV
def tv_leo_ff(k):
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "2a2238", "171320")
    x, y, w, h = 300, 190, 1800, 980
    KT.set_picture(c, "tv_studio", x, y, w, h, (300, 250, 1800, 980))
    c.save(); c.rectangle(x, y, w, h); c.clip()
    hl = CA.height("LEO") * 1.25
    act(k, "LEO", 1000, y + h - 40, A.merge(A.merge(A.hug_self(t, 1, "sad"), emo="sad"), motion_yaw=.25,
                                            look=(-.2, .5)), scale=1.25)
    for j in range(9):                                   # camera flashes in the crowd
        rnd = random.Random(j + int(t * 3))
        if rnd.random() < .35:
            halo(c, x + rnd.uniform(0, w), y + rnd.uniform(60, 400), 40, 40, "ffffff", .7)
    # Ben's photo in the corner box
    px, py, pw, ph = x + w - 470, y + 60, 400, 300
    box(c, px - 8, py - 8, pw + 16, ph + 16, "ffffff", 6)
    gradient(c, px, py, pw, ph, "bcd6f0", "8fb2da")
    c.save(); c.rectangle(px, py, pw, ph); c.clip()
    CA.draw(c, "BEN", px + pw / 2, py + ph + 330, {"emo": "confident", "face": .1}, t, 1.05, 5, "hoodie")
    c.restore()
    c.restore()
    KT.tv_bezel(c, x, y, w, h, True, "CHAMPION OUT: WRIST BROKEN", "WHO IS THE DRAGON WARRIOR?", t)


# ------------------------------------------------------------------ c01_n4 flash-forward Hana
def hana_sweep_ff(k):
    c, t = k.c, k.t
    KT.parallax(k)
    s = math.sin(t * 2.4)
    import shots_c03 as C03                              # v2: Master Jun leans on his staff under the tree
    act(k, "JUN", 980, 1176, C03.jlean(k, 1, "neutral", hand="r", ang=.10 + .03 * s, look=(.5, .2)))
    KT.world_petals(c, t, 700, 700, 1300, 1176, n=8, seed=3)


def hana_bracelet_ff(k):
    c, t, p = k.c, k.t, k.p
    gradient(c, 0, 0, 2400, 1350, "e6d2dc", "c9b3c4")
    c.save(); c.translate(1150, 700); c.rotate(.18 + .015 * math.sin(t))
    box(c, -1000, -150, 700, 300, "8c6a48", 70)                     # Jun's earth-brown sleeve
    box(c, -360, -110, 760, 220, "201b24", 100)                     # thin old wrist
    oval(c, 500, 0, 150, 140, "1b1820")
    box(c, 430, -420, 70, 900, "b98d56", 30)                       # his staff in his hand
    for j in range(6):
        c.save(); c.translate(120 + j * 5, 0)
        c.new_path(); c.move_to(0, -112); c.curve_to(22, -30, 22, 30, 0, 112)
        c.set_source_rgb(*I.C("b97a80")); c.set_line_width(8); c.stroke(); c.restore()
    oval(c, 150, 120, 44, 44, "e6ddcc")                            # bead worn smooth: no letter
    oval(c, 140, 110, 14, 10, "f6f0e4")
    c.restore()
    KT.world_petals(c, t, 300, 0, 2100, 1350, n=10, seed=4, size=22, fall=120)


# ------------------------------------------------------------------ c01_n5 flash-forward gate storm
def storm(c, t, cx=1472, cy=866, power=1.):
    """The gate thrown wide open: a hot-pink vortex with a white core, light rays, petals + lanterns spiralling."""
    halo(c, cx, cy, 1300 * power, 900 * power, "ff4fa8", .65)
    halo(c, cx, cy, 420 * power, 380 * power, "ffd0ec", .9)
    c.save()
    for j in range(14):                                  # rotating light rays
        a = j / 14 * math.tau + t * .5
        g = cairo.RadialGradient(cx, cy, 40, cx, cy, 1500 * power)
        g.add_color_stop_rgba(0, 1, .85, .95, .45); g.add_color_stop_rgba(1, 1, .5, .8, 0)
        c.new_path(); c.move_to(cx, cy)
        c.line_to(cx + math.cos(a - .05) * 2000, cy + math.sin(a - .05) * 1300)
        c.line_to(cx + math.cos(a + .05) * 2000, cy + math.sin(a + .05) * 1300)
        c.close_path(); c.set_source(g); c.fill()
    c.restore()
    c.new_path(); c.arc(cx, cy, 70 * power, 0, math.tau); c.set_source_rgba(1, 1, 1, .95); c.fill()
    rnd = random.Random(5)
    for j in range(170):                                 # petals and lanterns spiral into the gate
        a = rnd.uniform(0, math.tau) + t * rnd.uniform(.8, 1.6)
        r = (rnd.uniform(80, 1500) - 380 * t) % 1500 + 50
        x = cx + math.cos(a) * r * 1.3
        y = cy + math.sin(a) * r * .55 - 100
        if j % 9 == 0:
            box(c, x - 14, y - 18, 28, 36, "ffb347", 10)
            halo(c, x, y, 44, 44, "ffd080", .55)
        else:
            KT._petal(c, x, y, 8 + 6 * rnd.random(), t * 4 + j, KT.PETAL_COLS[j % 4], .95)


def gate_storm_ff(k):
    c = k.c
    storm(c, k.t, power=1.0)
    for j in range(30):                                  # lanterns over the town tilting toward the garden
        rnd = random.Random(j)
        x = rnd.uniform(0, 2400) + 40 * k.t
        y = rnd.uniform(60, 500) + 10 * math.sin(k.t + j)
        c.save(); c.translate(x, y); c.rotate(.5)
        box(c, -12, -16, 24, 32, "ffb347", 8)
        c.restore()
        halo(c, x, y, 34, 34, "ffd080", .4)


def ben_choose_ff(k):
    c, t = k.c, k.t
    storm(c, t, power=.8)
    h = hb("strong")
    lean = .06 * math.sin(t * 3)
    ben(k, "strong", 1300, 1180, A.merge(idle(k, 1, "neutral"), lean=-.08 + lean, face=0.), view="back")


# ------------------------------------------------------------------
ACT = dict(beard_entrance=beard_entrance, cereal_drop=cereal_drop,
           rosie_shout=rosie_shout, mom_sleep=mom_sleep, ben_thousand=ben_thousand, ben_rita=ben_rita,
           rosie_rosie=rosie_rosie, ben_blank=ben_blank, bracelet_r=bracelet_r, gate_glow_wide=gate_glow_wide,
           gate_close_petals=gate_close_petals, gate_timelapse=gate_timelapse, tv_leo_ff=tv_leo_ff,
           hana_sweep_ff=hana_sweep_ff, hana_bracelet_ff=hana_bracelet_ff, gate_storm_ff=gate_storm_ff,
           ben_choose_ff=ben_choose_ff)


def overlay(c, shot, u, t, camera):
    a = shot.action
    if a == "hana_sweep_ff":
        KT.petals_screen(c, t, camera, 30)
    if a in FLASHFWD:
        KT.cold_flashfwd(c, t)
    if shot.stage.startswith("garden_gate") and a not in ("gate_timelapse",):
        KT.snow_screen(c, t, camera, 50)


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "cereal_drop":
        cam = dict(cam); cam["z"] *= 1 + .08 * ease(p)
    if a == "tv_leo_ff" and shot.id.endswith("_02"):
        cam = dict(cam); cam["z"] = 1.0 + 1.3 * ease(p); cam["cx"] = lerp(1200, 1830, ease(p)); cam["cy"] = lerp(675, 420, ease(p))
    if a in ("gate_storm_ff", "ben_choose_ff"):
        cam = CM.handheld(cam, u, 5)
    if a == "gate_glow_wide":
        cam = dict(cam); cam["z"] *= 1 + .10 * ease(p); cam["cx"] += 120 * ease(p)
    if a == "gate_timelapse":
        cam = dict(cam); cam["z"] *= 1 + .25 * ease(p)
    if a == "ben_blank":
        cam = dict(cam); cam["z"] *= 1 + .08 * ease(p)
    return cam
