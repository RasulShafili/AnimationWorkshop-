"""c02 TWO WEEKS EARLIER 0:33–1:56 — normal Ben (no powers, no bars): the trip over Rex's bowl (Rosie catches the
cereal without looking), ladders + the bunk joke, the half red kite in the garage (PLANT: "WE FINISH IT TOGETHER"),
Mom's phone DAD CALLING / "I'm busy", Dad + tow truck in the city, the cheetah on TV → COPY 1 SPEED (chime, bar,
gold legs), the missed bus → at school first, Rosie "Who are you?", Omar refuses the power, the ball in his face."""
import math

import la_kit as KT
from la_kit import (A, I, CA, FX, MV, B, act, extra, idle, talk, walking, seg, lerp, ease, eout, play_move, mv,
                    box, oval, poly, line, label, halo, gradient, text, sit_at, walk_to, walk_from)

KI, GA, GN, BD, LR, MS, SF, SFB, FD = ("kitchen", "garage", "garage+nokite", "bedroom", "living_room", "main_street",
                                       "school_front+nobus", "school_front", "field")
INSERTS = {"kite_letters", "call_log", "tv_cheetah"}
AIR = {"gold_arrive"}

CUTS = [
    ("c02_n1", [B(KI, 900, 760, 1.05, "kitchen_walk_in", "full"),
                B(KI, 1450, 760, 1.0, "trip_bowl", "full")], [("and the most", .45)]),
    ("c02_n2", [B(GA, 1950, 760, 1.6, "ladder_fear", "full"),
                B(BD, 1150, 800, 1.3, "bunk_look", "full")], [("he is scared of the top", .5)]),
    ("c02_r1", [B(KI, 1900, 800, 1.5, "rosie_bunk", "medium", True)], None),
    ("c02_n3", [B(BD, 1150, 760, 1.0, "no_bunk", "wide")], None),
    ("c02_n4", [B(GA, 700, 560, 1.5, "kite_wall", "full"),
                B(GA, 1250, 720, 1.25, "kite_flashback", "full")], [("ben and dad", .42)]),
    ("c02_n5", [B(GA, 1200, 675, .8, "kite_letters", "close"),
                B(GA, 800, 650, 1.35, "ben_kite_alone", "full")], [("they never", .68)]),
    ("c02_m1", [B(KI, 1820, 820, 1.45, "mom_phone", "medium", True)], None),
    ("c02_b1", [B(KI, 1450, 800, 1.3, "ben_busy", "medium", True)], None),
    ("c02_n6", [B(KI, 1880, 860, 1.6, "slow_cereal", "medium")], None),
    ("c02_n6b", [B(MS, 1100, 760, 1.45, "dad_truck_city", "full"),
                 B(KI, 1200, 675, .8, "call_log", "close"),
                 B(KI, 1800, 900, 1.45, "phone_buzz_table", "medium")], [("he calls", .33), ("ben has", .62)]),
    ("c02_n7", [B(LR, 1200, 675, .8, "tv_cheetah", "close"),
                B(LR, 1500, 760, 1.2, "ben_watches", "full")], [("zero to", .42)]),
    ("c02_n8", [B(LR, 1150, 640, 1.6, "ben_stares", "medium"),
                B(LR, 1200, 700, 1.3, "copy_speed", "full"),
                B(LR, 1250, 900, 2.0, "gold_legs", "close")], [("something chimes", .2), ("and his legs", .62)]),
    ("c02_n9", [B(MS, 1200, 740, .95, "bus_leaves", "wide"),
                B(SF, 1100, 720, 1.0, "gold_arrive", "wide")], [("he gets", .45)]),
    ("c02_r2", [B(SFB, 640, 780, 1.75, "rosie_who", "medium", True)], None),
    ("c02_b2", [B(SFB, 700, 780, 1.75, "ben_faster", "medium", True)], None),
    ("c02_n10", [B(FD, 1050, 820, 1.2, "omar_juggle", "full")], None),
    ("c02_b3", [B(FD, 1080, 800, 1.6, "ben_offer_hand", "medium", True)], None),
    ("c02_o1", [B(FD, 1180, 800, 1.6, "omar_refuse", "medium", True)], None),
    ("c02_n11", [B(FD, 1350, 820, 1.25, "omar_kick", "full")], None),
    ("c02_o2", [B(FD, 1180, 790, 1.7, "omar_comedy", "medium", True)], None),
]

BX = 1250                     # Ben's x in the kitchen trip


def rosie_at_table(k, emo="neutral", catch=0., phone=True, d=-1):
    rig = sit_at(k, "ROSIE", KI, "chair_r", d, A.merge(dict(emo=emo, look=(.4 * d, .6)),
                                                       reach={"r": (-.18, -.52), "l": (-.08 - .3 * catch, -.5 - .25 * catch)}))
    if phone:
        KT.phone_held(k.c, rig, "r", rig["h"], "ffd2e6")
    return rig


# ------------------------------------------------------------------ c02_n1
def kitchen_walk_in(k):
    """Morning: Ben shuffles in from the door with his cereal, yawning; Rosie at the table on her phone."""
    c = k.c
    KT.dog_bowl(c, 905, 1062)
    rosie_at_table(k)
    h = KT.hb()
    x, w = walk_to(k, h, 640, 1, .7)
    pose = walking(k, 1, .7, "neutral") if w else idle(k, 1, "neutral")
    rig = act(k, "BEN", x, 1120, A.merge(pose, reach={"l": (.16, -.5), "r": (.24, -.52)}, look=(.6, .2)))
    hx, hy = rig["hands"]["l"]
    KT.cereal_bowl(c, hx + .04 * h, hy - .01 * h, h)


def trip_bowl(k):
    """Ben's foot catches Rex's bowl: he stumbles, the cereal flies — Rosie's hand shoots out and catches the bowl
    without looking up from her phone."""
    c, u = k.c, k.u
    h = KT.hb()
    t_trip, t_catch = .55, 1.25
    KT.dog_bowl(c, 905 + 60 * ease(seg(u, t_trip, t_trip + .3)), 1062)
    x = walk_from(k, h, 760, 1, .7, 0, t1=t_trip) + 260 * eout(seg(u, t_trip, t_trip + .7))
    stumble = math.sin(math.pi * seg(u, t_trip, t_trip + .9))
    if u < t_trip:
        pose = walking(k, 1, .7, "neutral")
    else:
        pose = A.merge(A.recoil(1), emo="shock", lean=.35 * stumble, reach={"l": (.42, -.75), "r": (.3, -.95)})
    rig = act(k, "BEN", x, 1120, pose)
    # the bowl: in his hand → flies in an arc → into Rosie's hand
    rr = rosie_at_table(k, catch=ease(seg(u, t_catch - .25, t_catch)))
    if u < t_trip:
        hx, hy = rig["hands"]["l"]
        KT.cereal_bowl(c, hx + .04 * h, hy, h)
    else:
        a = seg(u, t_trip, t_catch)
        tx, ty = rr["hands"]["l"]
        bx, by = lerp(x + .2 * h, tx, a), lerp(1120 - .6 * h, ty, a) - 260 * math.sin(math.pi * a)
        c.save(); c.translate(bx, by); c.rotate(6 * a if a < 1 else 0); KT.cereal_bowl(c, 0, 0, h, 1 - .5 * a); c.restore()
        KT.flakes(c, x + .3 * h, 1120 - .62 * h, h * .7, u - t_trip)


# ------------------------------------------------------------------ c02_n2 / r1 / n3
def ladder_fear(k):
    """Garage: Ben at the step ladder by the door, one foot lifted to the bottom rung — he freezes, both hands
    clamped on the rail, legs shaking, and puts the foot back down."""
    sc = KT.sc_at(GA, 1010)
    h = CA.height("BEN") * sc
    sh = 3 * math.sin(k.t * 40) * seg(k.p, .15, .8)
    up = math.sin(math.pi * seg(k.p, .1, .85))
    x = 1985 + sh
    rail = lambda y: 2050 + (1000 - y) * 50 / 670              # the ladder's front rail x at height y
    hy1, hy2 = 1010 - .62 * h, 1010 - .5 * h
    p = A.merge(idle(k, 1, "scared"), look=(.5, -.6), motion_yaw=.7,
                reach={"l": ((rail(hy1) - x) / h, (hy1 - 1010) / h), "r": ((rail(hy2) - x + 8) / h, (hy2 - 1010) / h)})
    p["ankles"] = {"l": (.07 + .05 * up, -.04 - .1 * up), "r": (-.03, -.04)}
    act(k, "BEN", x, 1010, p, sc)


def bunk_look(k):
    """Bedroom: Ben in his (single) bed, the blanket up to his nose, eyes on the ceiling."""
    bed_ben(k, "scared", look=(.25 * math.sin(k.t * 1.3), -1))


def bed_ben(k, emo="neutral", look=(0, -.5)):
    """Ben lying in bed under the quilt (pillow under his head at the left end)."""
    c = k.c
    p = dict(emo=emo, look=look, face=.2, motion_yaw=0.)
    rig = None
    c.save(); c.translate(940 + .85 * 376, 935); c.rotate(-math.pi / 2)      # head on the pillow (left end)
    with KT.no_rec():
        rig = CA.draw(c, "BEN", 0, 0, KT.finish(k, "BEN", p), k.t, .85)
    c.restore()
    poly(c, [(1000, 898), (1490, 900), (1494, 985), (995, 990)], "6f8fd8", 3)        # quilt from his neck to the feet
    for x in range(1050, 1480, 70):
        line(c, [(x, 902), (x + 10, 985)], "5b79bf", 3, .6)
    poly(c, [(1000, 898), (1060, 896), (1058, 990), (995, 990)], "e9edf8", 2)        # folded edge at the neck


def rosie_bunk(k):
    rosie_at_table(k, "neutral", phone=True)
    act(k, "MOM", 1700, 1110, A.merge(idle(k, 1, "smile"), look=(.6, .2)), KT.sc_at(KI, 1110))


def no_bunk(k):
    """Wide: one low bed, no bunk above it — just a ceiling. Ben alone in it."""
    bed_ben(k, "neutral", look=(.3 - .4 * ease(seg(k.p, .3, .6)), -.8 - .2 * ease(seg(k.p, .3, .6))))


# ------------------------------------------------------------------ c02_n4 / n5 — the kite (PLANT)
def kite_wall(k):
    """Push-in on the half red kite on its nail (dust motes in the light)."""
    c = k.c
    for j in range(14):
        q = (k.t * .08 + j * .071) % 1
        oval(c, 300 + (j * 137) % 420, 200 + 700 * q, 3, 3, "fff6dc", 0, .6 * math.sin(math.pi * q), out=False)


def kite_flashback(k):
    """Warm memory: Dad and a younger Ben at the workbench, gluing the first red paper onto the frame."""
    c = k.c
    ky = 860 + 6 * math.sin(k.t * 1.3)
    kx = 1215
    hd, hb_ = CA.height("DAD"), CA.height("BEN") * .9
    rd = A.to_reach(1360, 1120, hd, (kx + 92, ky)); rb = A.to_reach(1070, 1120, hb_, (kx - 92, ky))
    act(k, "DAD", 1360, 1120, A.merge(idle(k, -1, "happy"), reach={"l": rd, "r": (rd[0] + .02, rd[1] + .1)}, look=(-.6, .3)))
    act(k, "BEN", 1070, 1120, A.merge(idle(k, 1, "happy"), reach={"l": rb, "r": (rb[0] - .02, rb[1] + .1)}, look=(.6, .3)), .9)
    KT.kite(c, kx, ky, "", .55)
    c.set_source_rgba(1, .82, .55, .16); c.paint()


def kite_letters(k):
    """Insert: the paper, Dad's four words in marker."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "d9dfd8", "bcc7c2")
    for x in range(0, 2400, 300):
        line(c, [(x, 0), (x, 1350)], "9fadb1", 14, .5)
    KT.kite(c, 1350, 560, "", 3.6)
    line(c, [(1350, 0), (1350, 40)], "7b5a40", 6)


def ben_kite_alone(k):
    """Ben turns away from the kite and switches off the garage light."""
    c = k.c
    h = KT.hb()
    x, w = walk_to(k, h, 1250, 1, .6, t_stop=k.dur * .7)
    pose = walking(k, 1, .6, "sad") if w else A.merge(idle(k, 1, "sad"), reach={"l": (.3, -.8)})
    act(k, "BEN", x, 1120, pose)
    if k.p > .78:                                       # he flicks the switch by the door
        c.set_source_rgba(.06, .08, .18, .45 * seg(k.p, .78, .86)); c.paint()


# ------------------------------------------------------------------ c02_m1 / b1 / n6 / n6b
def mom_phone(k):
    """Mom holds her phone out, screen up: DAD CALLING."""
    c = k.c
    rig = act(k, "MOM", 1720, 1110, A.merge(talk(k, 1, "sad", .3), reach={"l": (.3, -.6)}, look=(.6, .1)),
              KT.sc_at(KI, 1110))
    hx, hy = rig["hands"]["l"]
    box(c, hx - 34, hy - 96, 68, 112, "1d1f26", 9, 2)
    KT.call_screen(c, (hx - 28, hy - 90, 56, 100), k.t)
    rosie_at_table(k)


def ben_busy(k):
    """Ben walks past Mom with his cereal, not looking at the phone: "I'm busy." """
    c = k.c
    sc = KT.sc_at(KI, 1185)
    h = KT.hb(sc)
    act(k, "MOM", 1720, 1110, A.merge(idle(k, -1, "sad"), reach={"l": (-.3, -.6)}, look=(-.6, .1)), KT.sc_at(KI, 1110))
    x = walk_from(k, h, 1540, -1, .7)                   # walks past IN FRONT of Mom (nearer), not through her
    rig = act(k, "BEN", x, 1185, A.merge(walking(k, -1, .7, "neutral"), reach={"r": (-.16, -.5), "l": (-.24, -.52)},
                                         look=(-.7, 0)), sc)
    hx, hy = rig["hands"]["r"]
    KT.cereal_bowl(c, hx - .04 * h, hy - .01 * h, h)


def slow_cereal(k):
    """At the table: Ben eats ONE flake at a time, very slowly; Mom's phone keeps ringing beside him."""
    c = k.c
    sl = .5 + .5 * math.sin(k.t * 1.1)
    rig = sit_at(k, "BEN", KI, "chair_l", 1, dict(emo="neutral", look=(.3, .4), reach={"l": (.26, -.55), "r": (.12 + .06 * sl, -.62 - .14 * sl)}))
    h = rig["h"]
    hx, hy = rig["hands"]["l"]
    KT.cereal_bowl(c, hx + .02 * h, hy, h)
    a = rig["hands"]["r"]
    KT.spoon(c, a, (a[0] + .06 * h, a[1] - .05 * h), h)
    act(k, "MOM", 2250, 1110, A.merge(idle(k, -1, "sad"), look=(-.6, .2)), KT.sc_at(KI, 1110))


def dad_truck_city(k):
    """Dad in the city beside his orange tow truck, phone at his ear, waiting; it rings out."""
    import la_sets_city as LC
    c = k.c
    LC.tow_truck(c, 1450, 1000, flash=.5 + .5 * math.sin(k.t * 6), shade=0)
    h = CA.height("DAD") * KT.sc_at(MS, 1000)
    play_move(k, mv("phone", min(k.u, 1.6), 900, 1000, h, 1, who="DAD"))


def call_log(k):
    """Insert: Dad's call log — Sunday, Sunday, Sunday… every one 'no answer'."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "3a4a6a", "1e263c")
    r = KT.phone_body(c, 1200, 680, 660, 1260, sleeve=False)
    sx, sy, sw, sh = r
    gradient(c, sx, sy, sw, sh, "f6f7fb", "e6e9f0")
    text(c, "Recents", sx + sw * .08, sy + sh * .07, 40, "1d1f26", "l")
    for j in range(7):
        y = sy + sh * (.16 + .11 * j)
        if j / 7 > k.p * 1.6:
            break
        oval(c, sx + sw * .14, y + 30, 30, 30, "8a6a4a", 2)
        text(c, "Ben", sx + sw * .14, y + 30, 22, "ffffff")
        text(c, "Calling Ben", sx + sw * .26, y + 18, 32, "1d1f26", "l")
        text(c, "Sunday  ·  no answer", sx + sw * .26, y + 56, 24, "d23a3a", "l", bold=False)


def phone_buzz_table(k):
    """Ben's phone buzzes face-down on the table beside his bowl; he keeps eating, eyes on the cereal."""
    c = k.c
    rig = sit_at(k, "BEN", KI, "chair_l", 1, dict(emo="neutral", look=(.3, .5), reach={"l": (.26, -.55), "r": (.14, -.6)}))
    h = rig["h"]
    hx, hy = rig["hands"]["l"]
    KT.cereal_bowl(c, hx + .02 * h, hy, h)
    buzz = 4 * math.sin(k.t * 70) if int(k.t * 1.5) % 2 == 0 else 0
    x, y = 1860 + buzz, 1018
    box(c, x - 60, y - 14, 120, 22, "1d1f26", 6, 2)
    if buzz:
        for d in (-1, 1):
            line(c, [(x + d * 80, y - 20), (x + d * 92, y - 30)], "1d1f26", 3)
            line(c, [(x + d * 86, y - 8), (x + d * 100, y - 12)], "1d1f26", 3)


# ------------------------------------------------------------------ c02_n7 / n8 — the cheetah → COPY 1 (SPEED)
def tv_cheetah(k):
    """Insert: the nature show — a cheetah sprints across the savanna."""
    import la_sets_town as LT
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "f3e3c8", "e9cfa8")
    box(c, 110, 70, 2180, 1230, "23283b", 26)
    x, y, w, h = 160, 120, 2080, 1130
    c.save(); c.rectangle(x, y, w, h); c.clip()
    c.translate(x, y); c.scale(w / 640, h / 360); c.translate(-620, -424)
    LT.wildlife(c, 620, 424, k.t * 3)
    c.restore()
    text(c, "0-100 km/h", 360, 230, 64, "ffffff")


def ben_watches(k):
    """Ben on the sofa, spoon halfway to his mouth, eyes locked on the TV."""
    c = k.c
    sl = .03 * math.sin(k.t * 2.1)                       # spoon drifts, he leans in (no frozen hold)
    rig = sit_at(k, "BEN", LR, "sofa_l", -1, dict(emo="shock", look=(-.8, -.1), lean=-.04 - .03 * k.p,
                                                  reach={"r": (-.22, -.52), "l": (-.14, -.66 + sl)}))
    h = rig["h"]
    hx, hy = rig["hands"]["r"]
    KT.cereal_bowl(c, hx - .02 * h, hy, h)
    a = rig["hands"]["l"]
    KT.spoon(c, a, (a[0] - .05 * h, a[1] - .05 * h), h)
    flick = .5 + .5 * math.sin(k.t * 7)
    halo(c, 940, 730, 500, 260, "ffd27a", .12 + .06 * flick)


def ben_stares(k):
    """Standing now, close to the TV glow: Ben watches the cheetah ONCE. Its light flickers on his face."""
    rig = act(k, "BEN", 1180, 1120, A.merge(idle(k, -1, "focused"), look=(-.9, -.1), motion_yaw=-.5))
    flick = .5 + .5 * math.sin(k.t * 9)
    hx, hy, r = rig["head"]
    halo(k.c, hx - r, hy, r * 2.4, r * 2.2, "ffd27a", .18 * flick)


def copy_speed(k):
    """COPY #1 — chime: the first bar fills (SPEED), light pulls in, burst; his legs turn gold."""
    tt = KT.copy_t(k, .18)
    play_move(k, mv("transform_speed", tt, 1180, 1120, KT.hb(), -1))


def gold_legs(k):
    """Close on his legs: gold light runs down the trousers, sparks at the sneakers, dust stirs on the rug."""
    rig = act(k, "BEN", 1130, 1120, A.merge(idle(k, -1, "shock"), form="speed", blend=1, look=(-.2, .9)))   # clear of the table
    k.post.append(lambda: FX.dust(k.c, 1130, 1120, KT.hb(), -1, k.t, .7))


# ------------------------------------------------------------------ c02_n9 / r2 / b2
def bus_leaves(k):
    """Main Street: the school bus pulls away; Ben runs out of the bakery doorway with his bowl, too late."""
    from la_sets import asset
    from longform25.assetlib.vehicles import school_bus
    c = k.c
    bx = 1500 + 1400 * ease(seg(k.p, .05, 1)) ** 1.6
    h = CA.height("BEN") * KT.sc_at(MS, 1000)
    x, w = walk_to(k, h, 1050, 1, 1.0, t_stop=k.dur * .75, run=True)
    pose = walking(k, 1, 1.0, "shock", run=True) if w else A.merge(idle(k, 1, "sad"), reach={"l": (.16, -.5)})
    rig = act(k, "BEN", x, 1000, pose, KT.sc_at(MS, 1000))
    hx, hy = rig["hands"]["l"]
    KT.cereal_bowl(c, hx + .04 * h, hy, h)
    asset(school_bus, c, bx, 1150, st=dict(kids=True, wheel_angle=-bx / 60), s=KT.hs(MS, 1150) / 1.76)   # nearer: after Ben


def gold_arrive(k):
    """A gold streak across the frame — Ben is standing at the school gate, spoon in his mouth; the bus pulls in
    AFTER him (from the left) and stops."""
    from la_sets import asset
    from longform25.assetlib.vehicles import school_bus
    c = k.c
    sc = KT.sc_at(SF, 930)
    h = CA.height("BEN") * sc
    t_arr = .35
    bx = lerp(-700, 1580, ease(seg(k.p, .25, .9)))
    if k.u < t_arr:
        e = k.u / t_arr
        for j in range(5):
            line(c, [(lerp(-200, 700, e) - 300 - j * 40, 900 - j * 30), (lerp(-200, 700, e), 900 - j * 30)], "ffd23f", 14 - 2 * j, .8)
    else:
        rig = act(k, "BEN", 600, 930, A.merge(idle(k, -1, "confident"), form="speed", blend=1,
                                              look=(-.5, 0)), sc)
        hx, hy, r = rig["head"]
        KT.spoon(c, (hx - r * .5, hy + r * .5), (hx - r * 1.4, hy + r * .55), h)
        if k.u < t_arr + .5:
            FX.impact(c, 600, 930 - .5 * h, h, k.u - t_arr)
    asset(school_bus, c, bx, 1050, st=dict(kids=True, wheel_angle=-bx / 50), s=225 / 1.72)   # on the road, nearer


def rosie_who(k):
    """Rosie steps off the bus, buns blown flat by the wind of his arrival: "Who are you?" """
    sc = KT.sc_at(SFB, 990)
    act(k, "ROSIE", 520, 990, A.merge(talk(k, 1, "shock", .4), look=(.7, 0), lean=-.04), sc)
    act(k, "BEN", 740, 990, A.merge(idle(k, -1, "confident"), form="speed", blend=.6, look=(-.6, 0)), sc)


def ben_faster(k):
    sc = KT.sc_at(SFB, 990)
    rig = act(k, "BEN", 740, 990, A.merge(talk(k, -1, "confident", .3), form="speed", blend=.6, look=(-.6, 0)), sc)
    act(k, "ROSIE", 520, 990, A.merge(idle(k, 1, "shock"), look=(.7, 0)), sc)
    hx, hy, r = rig["head"]
    KT.spoon(k.c, (hx - r * .4, hy + r * .55), (hx - r * 1.3, hy + r * .6), rig["h"])


# ------------------------------------------------------------------ c02_n10 … o2 — Omar
OX, BXF = 1150, 880


def omar_juggle(k):
    """Field: Omar juggles the ball on his knee… misses, it bonks him on the head; Ben jogs over."""
    c, u = k.c, k.u
    sc = KT.sc_at(FD, 1150)
    h = CA.height("OMAR") * sc
    bonk = k.dur * .55
    knee = abs(math.sin(u * 4.2)) if u < bonk - .5 else 0
    p = A.merge(idle(k, -1, "happy" if u < bonk else "shock"), look=(-.2, .6 if u < bonk - .5 else -.9))
    p["ankles"] = {"r": (-.05, -.04 - .12 * knee), "l": (.06, -.04)}
    rig = act(k, "OMAR", OX, 1150, p, sc)
    hx, hy, r = rig["head"]
    if u < bonk - .5:
        by = 1150 - .3 * h - .25 * h * abs(math.sin(u * 4.2 + .8))
        KT.ball(c, OX - .1 * h, by, .06 * h, u * 6)
    elif u < bonk:
        a = seg(u, bonk - .5, bonk)
        KT.ball(c, OX - .1 * h + .1 * h * a, lerp(1150 - .6 * h, hy - r - .06 * h, a) - .5 * h * math.sin(math.pi * a), .06 * h, u * 6)
    else:
        a = seg(u, bonk, bonk + .9)
        KT.ball(c, OX + .4 * h * a, hy - r - .06 * h - .3 * h * math.sin(math.pi * a) + .6 * h * a * a, .06 * h, u * 6)
    x, w = walk_to(k, h, BXF, 1, .8, t_stop=k.dur * .9)
    act(k, "BEN", x, 1150, walking(k, 1, .8, "smile") if w else idle(k, 1, "smile"), sc)


def ben_offer_hand(k):
    sc = KT.sc_at(FD, 1150)
    act(k, "BEN", BXF, 1150, A.merge(talk(k, 1, "confident", .3), reach={"l": (.34, -.55)}, look=(.6, 0)), sc)
    act(k, "OMAR", OX, 1150, A.merge(idle(k, -1, "neutral"), look=(-.6, .1)), sc)


def omar_refuse(k):
    sc = KT.sc_at(FD, 1150)
    act(k, "BEN", BXF, 1150, A.merge(idle(k, 1, "neutral"), reach={"l": (.26 - .04 * ease(seg(k.p, .3, .6)), -.55)}, look=(.6, 0)), sc)
    act(k, "OMAR", OX, 1150, A.merge(A.shrug(-1), emo="happy"), sc)
    KT.ball(k.c, OX + 120, 1150 - 30, 28, 0)


def omar_kick(k):
    """Omar kicks: the ball smacks the goal post — and rebounds straight into his face."""
    c, u = k.c, k.u
    sc = KT.sc_at(FD, 1150)
    h = CA.height("OMAR") * sc
    tk, tp, tf = k.dur * .22, k.dur * .45, k.dur * .68
    wind = math.sin(math.pi * seg(u, tk - .35, tk + .2))
    p = A.merge(idle(k, 1, "happy" if u < tf else "shock"), lean=-.06 * wind, look=(.8, 0))
    p["ankles"] = {"l": (.05 - .14 * wind + .3 * ease(seg(u, tk, tk + .12)) * (1 - seg(u, tk + .3, tk + .6)), -.04 - .1 * seg(u, tk, tk + .12) * (1 - seg(u, tk + .3, tk + .6))),
                   "r": (-.05, -.04)}
    if u > tf:
        p = A.merge(A.recoil(1), emo="shock", look=(.5, -.2))
    rig = act(k, "OMAR", 1100, 1150, p, sc)
    hx, hy, r = rig["head"]
    post = (1760, 990)
    if u < tk:
        bx, by = 1100 + .14 * h, 1150 - .06 * h
    elif u < tp:
        a = seg(u, tk, tp); bx, by = lerp(1100 + .14 * h, post[0], a), lerp(1150 - .06 * h, post[1], a) - 120 * math.sin(math.pi * a)
    elif u < tf:
        a = seg(u, tp, tf); bx, by = lerp(post[0], hx + r, a), lerp(post[1], hy, a) - 60 * math.sin(math.pi * a)
    else:
        a = seg(u, tf, tf + .8); bx, by = hx + r + 150 * a, hy - 100 * math.sin(math.pi * a) + 300 * a * a
    KT.ball(c, bx, by, .06 * h, u * 12)
    KT.impact(k, post[0], post[1], h, 0)
    KT.impact(k, hx + r * .6, hy, h, 1)


def omar_comedy(k):
    sc = KT.sc_at(FD, 1150)
    rig = act(k, "OMAR", OX, 1150, A.merge(talk(k, -1, "happy", .5), reach={"r": (-.3, -.7)}, look=(-.6, 0)), sc)
    hx, hy, r = rig["head"]
    oval(k.c, hx + r * .3, hy + r * .1, r * .32, r * .32, "e0473d", 0, .35, out=False)     # the ball's red mark
    act(k, "BEN", BXF, 1150, A.merge(idle(k, 1, "smile"), look=(.6, 0)), sc)


def overlay(c, shot, u, t, camera):
    if shot.action == "kite_flashback":
        c.set_source_rgba(1, .86, .6, .12); c.paint()


def move(cam, shot, u):
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "kite_wall":
        cam = dict(cam); cam["z"] = lerp(1.5, 2.3, ease(p)); cam["cx"] = lerp(760, 560, ease(p)); cam["cy"] = lerp(600, 480, ease(p))
    if a == "bus_leaves":
        cam = dict(cam); cam["cx"] = lerp(1100, 1400, ease(p))
    return cam


ACT = dict(kitchen_walk_in=kitchen_walk_in, trip_bowl=trip_bowl, ladder_fear=ladder_fear, bunk_look=bunk_look,
           rosie_bunk=rosie_bunk, no_bunk=no_bunk, kite_wall=kite_wall, kite_flashback=kite_flashback,
           kite_letters=kite_letters, ben_kite_alone=ben_kite_alone, mom_phone=mom_phone, ben_busy=ben_busy,
           slow_cereal=slow_cereal, dad_truck_city=dad_truck_city, call_log=call_log, phone_buzz_table=phone_buzz_table,
           tv_cheetah=tv_cheetah, ben_watches=ben_watches, ben_stares=ben_stares, copy_speed=copy_speed,
           gold_legs=gold_legs, bus_leaves=bus_leaves, gold_arrive=gold_arrive, rosie_who=rosie_who,
           ben_faster=ben_faster, omar_juggle=omar_juggle, ben_offer_hand=ben_offer_hand, omar_refuse=omar_refuse,
           omar_kick=omar_kick, omar_comedy=omar_comedy)
