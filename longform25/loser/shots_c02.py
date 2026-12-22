"""c02 THE WORST AT EVERYTHING (loC1 2026-12-20) — Lily's party (arm-wrestle pin, face in the cake), memories (egg-and-
spoon race lost to the egg at five, musical chairs lost to a dog at ten, Omar who never leaves early), Mom's glass
bird, the waffle rock-paper-scissors and the FIRST thump, the toothpaste through the wall into the Hendersons' pool
(Lily's family next door: the party yard IS the Hendersons' yard), the fridge door, Rosie's theory, the thumb war
(thump), Dad's car lifted for the keys, Rosie does the math. c08 (Codex) reuses the camera of CUTS c02_n1[0]."""
import math
import random

import lo_kit as KT
import lo_kit_c1 as K1
import lo_fx as FX
import lo_action as AX
import acting as A
import cast as CA
import ifnlib as I
from lo_kit import B, act, idle, talk, walking, walk_to, walk_from, seg, lerp, ease, sc_at, hp, H, PPM, extra
from lo_sets_home import cake as cake_art
from lo_sets import box, oval, line

PY, PYN = "party_yard", "party_yard+nocake"
KI, KIN = "kitchen", "kitchen+nofridge"
BA, BAH = "bathroom", "bathroom+hole"
DR, DRN = "driveway", "driveway+nocar"

INSERTS = {"c02_watch_x100", "c02_watch_x1000", "c02_rps", "c02_thumbwar"}
AIR = {"c02_egg_race"}
WAIVE = {"DEPTH_SCALE": {"c02_egg_race"}}   # 5-year-olds drawn with kid builds (1.0–1.1 m): QA compares them
#                                            with the adult HEIGHTS of the EXTRA/BEN keys, so nearer small kids read "smaller"
NO_NEAR = {"c02_rps", "c02_thumbwar"}

CUTS = [
    ("c02_l1", [B(PY, 1350, 900, 2.1, "c02_pin", "full", True)], None),
    ("c02_n1", [B(PY, 1080, 820, 1.05, "c02_party_wide", "wide"),
                B(PYN, 930, 900, 2.0, "c02_beaten", "full"),
                B(PYN, 850, 890, 2.35, "c02_cake_face", "close"),
                B(PYN, 1125, 900, 1.43, "c02_kids_laugh", "full")],
     [("she", .25), ("the", .55), ("her", .85)]),
    ("c02_n2", [B(PYN, 900, 840, 3.4, "c02_always", "close"),
                B("egg_race", 860, 1080, 1.5, "c02_egg_race", "full"),
                B("egg_race", 2060, 1150, 3.0, "c02_egg_wins", "close")], [("at", .35), ("to", .82)]),
    ("c02_n3", [B("musical_chairs", 1190, 900, 1.02, "c02_chairs", "wide"),
                B("musical_chairs", 1565, 930, 2.0, "c02_dog_sits", "full"),
                B("musical_chairs", 1600, 860, 2.7, "c02_dog_bored", "close")], [("to", .35), ("the", .62)]),
    ("c02_o1", [B(PYN, 960, 870, 2.4, "c02_omar_pro", "medium", True)], None),
    ("c02_n4", [B(PYN, 1000, 900, 1.85, "c02_omar_intro", "full"),
                B("gym", 1300, 880, 1.6, "c02_omar_cheer", "full"),
                B("gym:dusk", 1300, 860, 1.7, "c02_omar_stays", "full")], [("he", .4), ("and", .7)]),
    ("c02_n5", [B(KI, 1150, 800, 1.1, "c02_kitchen", "wide"),
                B(KI, 960, 740, 9.0, "c02_bird", "close"),
                B(KI, 975, 800, 2.2, "c02_nobody", "medium")], [("grandpa", .4), ("nobody", .65)]),
    ("c02_m1", [B(KI, 1120, 820, 2.5, "c02_mom_gives", "medium", True)], None),
    ("c02_n6", [B(KI, 1130, 825, 4.1, "c02_hold_air", "close"),
                B(KI, 1100, 850, 2.2, "c02_put_back", "medium"),
                B(KI, 1300, 830, 1.5, "c02_kettle", "full")], [("you", .45, -.1), ("kettle", .75, -.4)]),
    ("c02_n7", [B(KI, 1500, 880, 2.0, "c02_waffle", "full"),
                B(KI, 1200, 675, .8, "c02_rps", "close"),
                B(KI, 1450, 860, 2.6, "c02_waffle_won", "medium"),
                B(KI, 1690, 950, 3.2, "c02_thump1", "close")], [("rock", .3), ("for", .6), ("something", .78)]),
    ("c02_n8", [B(BA, 1060, 840, 2.0, "c02_bathroom", "full"),
                B(BA, 1120, 780, 2.6, "c02_squeeze", "medium"),
                B(BAH, 1290, 790, 4.2, "c02_hole", "close")], [("you", .4, -.1), ("it", .7, -.3)]),
    ("c02_n9", [B(PY, 1480, 880, 1.9, "c02_pool", "full")], None),
    ("c02_r1", [B(BAH, 900, 800, 1.9, "c02_rosie_shout", "full", True)], None),
    ("c02_n10", [B(KIN, 1900, 800, 2.2, "c02_fridge", "medium"),
                 B(KIN, 1880, 790, 3.0, "c02_door_hand", "medium"),
                 B(KIN, 1300, 830, 3.0, "c02_rosie_door", "medium"),
                 B(KIN, 1200, 675, .8, "c02_watch_x100", "close")], [("the", .3), ("rosie", .55), ("then", .8)]),
    ("c02_r2", [B(KIN, 1660, 830, 1.83, "c02_theory", "full", True)], None),
    ("c02_n11", [B(KI, 1200, 675, .8, "c02_thumbwar", "close"),
                 B(KI, 1560, 960, 2.6, "c02_thump2", "close"),
                 B(DRN, 1300, 900, 1.15, "c02_car_lift", "wide"),
                 B(DRN, 1300, 1010, 1.9, "c02_keys", "medium")], [("thump", .3, -.35), ("ten", .5), ("to", .8)]),
    ("c02_d1", [B(DRN, 1200, 845, .96, "c02_dad_gently", "wide", True)], None),
    ("c02_n12", [B(DRN, 560, 880, 2.6, "c02_math", "medium"),
                 B(KI, 1200, 675, .8, "c02_watch_x1000", "close"),
                 B(DRN, 1200, 850, .98, "c02_grin", "wide")], [("every", .3), ("and", .62)]),
]

K1.THUMPW.update({"c02_thump1": ("thump", 0, 0.), "c02_thump2": ("thump", 0, 0.)})


# ------------------------------------------------------------------ party yard
WX, WF = 1350, 1120                                   # the little arm-wrestling table (lo_moves.wrestle)


def kids(k, spots, emo="happy", cheer=0., laugh=0., point=None, seed=0, stage=PY):
    """party kids (kid builds, greys/browns) at (x, floor, facing)."""
    for j, (x, fl, d) in enumerate(spots):
        sc = sc_at(stage, fl)
        if laugh:
            p = A.merge(idle(k, d, "laugh"), mouth=.6 + .3 * math.sin(k.t * 14 + j), lean=-d * .05 * math.sin(k.t * 7 + j),
                        bob=-3 * abs(math.sin(k.t * 9 + j)))
            if point is not None and j % 2 == 0:
                p["reach"] = {("r" if d > 0 else "l"): (d * .3, -.6)}
        elif cheer:
            p = A.merge(A.cheer(k.t + j * .37, d), emo="happy")
        else:
            p = A.merge(idle(k, d, emo), look=(d * .3, 0.))
        b = dict(CA.BUILD["kid_small"], height=(1.12, 1.2, 1.05, 1.24, 1.15)[j % 5])
        extra(k, j + seed, x, fl, p, sc, build=b)


def wrestle(k, t, ben=None, lily=None):
    h = hp("BEN", PY, WF)
    m = KT.mv("arm_wrestle_lose", t, WX, WF, h, 1)
    add = {}
    if ben:
        add["BEN"] = ben
    if lily:
        add["LILY"] = lily
    return KT.play_move(k, m, add)


def c02_pin(k):
    """'I win! Again!' — Lily (on her riser) slams your hand down; kids behind cheer."""
    kids(k, [(1000, 990, 1), (880, 1030, 1)], cheer=1. if k.u > 1.2 else 0.)
    t = .45 + k.u * .9
    wrestle(k, t, dict(emo="shock" if k.u > 1.1 else "focused"),
            dict(emo="happy" if k.u > 1.1 else "focused"))


def cake_on_table(k, x=765, top=898, s=None, splat=0., smashed=False):
    s = s or sc_at(PY, 1000) * PPM * .9
    cake_art(k.c, x, top, s, tiers=2 if smashed else 3, candles=0 if smashed else 7)
    if smashed:                                       # the face-shaped crater + cream flung about
        oval(k.c, x + 6, top - .2 * s, .13 * s, .07 * s, "fde3ea", 2)
        oval(k.c, x + 6, top - .19 * s, .08 * s, .04 * s, "f4a3b4", 0, out=False)
    if splat:
        rnd = random.Random(2)
        for j in range(9):
            a = rnd.uniform(math.pi, 2 * math.pi)
            r = rnd.uniform(20, 60) * s * splat
            oval(k.c, x + math.cos(a) * r, top - 30 * s + math.sin(a) * r * .6, 9 * s, 7 * s, "fbe1ea", 1.5)


def frosting_face(k, rig, a=1.):
    """white-pink cream + sponge crumbs smeared over your face (after the cake)."""
    hx, hy, r = rig["head"]
    rnd = random.Random(7)
    for j in range(9):
        ang = rnd.uniform(0, math.tau)
        rr = r * rnd.uniform(.05, .5)
        oval(k.c, hx + math.cos(ang) * rr, hy + r * .05 + math.sin(ang) * rr * .8, r * rnd.uniform(.16, .26),
             r * rnd.uniform(.12, .2), ("fff7f2", "fde3ea", "fff7f2")[j % 3], max(1, r * .025), a)
    for j in range(5):
        oval(k.c, hx + rnd.uniform(-.5, .5) * r, hy + rnd.uniform(-.3, .5) * r, r * .05, r * .04, "e8c08a", 1, a)
    oval(k.c, hx + r * .25, hy - r * .62, r * .1, r * .07, "f4a3b4", 1.5, a)


def ben_bench(k, d=-1, over=None, key="picnic_r"):
    p = dict(emo="sad", look=(d * .5, .2))
    if over:
        p.update(over)
    sx,sy=KT.S.marks(PYN)["seats"][key]
    box(k.c,sx+57,sy+8,19,1090-sy-8,"a96139",2,2)
    box(k.c,sx-49,sy,140,16,"de9056",3,2)
    p.update(motion_yaw=d*.83, ankles={"l":(-.069,-I._SOLE),"r":(.071,-I._SOLE)})
    p.setdefault("reach",{"l":(-.084,-.36),"r":(.092,-.36)})
    return KT.sit_at(k, "BEN", PYN, key, d, p)


def c02_party_wide(k):
    """Wide: balloons, bunting, the picnic table with the cake; you on the stool at the little wrestling table, Lily
    on her riser for round four; party kids watch. (c08 mirrors this framing.)"""
    kids(k, [(560, 1010, 1), (1060, 975, 1), (1700, 1020, -1), (1880, 1060, -1)], seed=2)
    wrestle(k, .25, dict(emo="focused"), dict(emo="smile"))


def c02_beaten(k):
    """Four times today: Lily dances around the picnic table, four fingers up; you on the bench, chin in hand."""
    cake_on_table(k)
    ben_bench(k, -1, dict(emo="sad", reach={"l": (-.12, -.52)}))
    x = 1150
    fl = 1110
    p = A.merge(A.dance(k.t, -1), emo="happy", reach={"r": (.24, -.95), "l": (-.2, -.6)})
    act(k, "LILY", x, fl, p, sc_at(PY, fl))


def c02_cake_face(k):
    """CLOSE: the last pin — your whole body follows your hand and your face lands in the birthday cake. Splat."""
    hit = .55
    q = ease(seg(k.u, .1, hit))
    cake_on_table(k, splat=seg(k.u, hit, hit + .25), smashed=k.u >= hit)
    r = ben_bench(k, -1, dict(emo="shock" if k.u < hit else "sad", lean=-.55 * q, look=(-.6, .4)))
    if k.u > hit:
        frosting_face(k, r)


def c02_kids_laugh(k):
    """The kids laugh and point; you sit up with frosting on your face. Lily holds up her arms."""
    cake_on_table(k, splat=1., smashed=True)
    r = ben_bench(k, 1, dict(emo="sad", look=(.4, .1)), key="picnic_r")
    frosting_face(k, r)
    kids(k, [(1150, 1000, -1), (1300, 1040, -1), (1450, 1085, -1), (1600, 1085, -1)], laugh=1., point=True, seed=4)
    act(k, "LILY", 1250, 1150, A.merge(A.cheer(k.t, -1), emo="laugh"), sc_at(PY, 1150))


# ------------------------------------------------------------------ memories
def c02_always(k):
    """It's always been like this: you, frosting on your nose, sigh; the picture starts to warm into a memory."""
    cake_on_table(k, splat=1., smashed=True)
    r = ben_bench(k, 1, dict(emo="sad", look=(.3, .4), mouth=.15 * seg(k.u, .5, .8)))
    frosting_face(k, r)


LANES = (1000, 1090, 1190, 1300)


def spoon_egg(k, rig, lab, d, m, egg=True, rot=0., big=1.5):
    hx, hy = rig["hands"][lab]
    FX.spoon(k.c, hx - d * .01 * m, hy, m * big, rot=(0 if d > 0 else math.pi) + rot)
    if egg:
        FX.egg(k.c, hx + d * .13 * m * big, hy - .03 * m * big, m * big)


def c02_egg_race(k):
    """Sports day, age five: four small kids walk the egg-and-spoon race; you (lane 3, nearest) trip, the egg hops
    off your spoon and rolls on ahead of everybody. (Eggs drawn twice real size so they read.)"""
    st = "egg_race"
    trip = .9
    racers = ((1000, 700, 0), (1090, 620, 1), (1190, 560, None), (1300, 200, 3))
    for fl, x0, i in racers:
        sc = sc_at(st, fl)
        m = sc * PPM
        h = 1.08 * PPM * sc
        if i is None:                                       # you
            x = walk_from(k, h, x0, 1, .7, 0., t1=trip)
            fall = ease(seg(k.u, trip, trip + .35))
            p = walking(k, 1, .7, "focused") if k.u < trip else A.merge(idle(k, 1, "shock"), lean=.22 * fall,
                                                                        root_y=.2 * fall)
            p["reach"] = {"r": (.3, -.5)}
            rig = CA.draw(k.c, "BEN", x, fl, p, k.t, sc, build=K1.kid(1.08))
            k.rigs["BEN"] = rig
            if k.u < trip:
                spoon_egg(k, rig, "r", 1, m, big=2.)
            else:                                           # the egg overtakes you
                age = k.u - trip
                ex = rig["hands"]["r"][0] + 40 + 420 * age
                ey = min(fl - .06 * m, rig["hands"]["r"][1] - 20 + 900 * age * age)
                FX.egg(k.c, ex, ey, m * 2, rot=age * 12)
                spoon_egg(k, rig, "r", 1, m, egg=False)
        else:
            x = walk_from(k, h, x0, 1, .5 + .04 * i)
            p = A.merge(walking(k, 1, .5 + .04 * i, "focused"), reach={"r": (.3, -.5)})
            rig = extra(k, i, x, fl, p, sc, build=K1.kid(1.02 + .04 * i))
            spoon_egg(k, rig, "r", 1, m, big=2.)


def c02_egg_wins(k):
    """Low at the finish line: the egg rolls over it first, alone, wobbles and stops. Nobody else is even close."""
    st = "egg_race"
    fl = LANES[2]
    m = sc_at(st, fl) * PPM
    q = ease(seg(k.u, 0, 1.5))
    ex = lerp(1700, 2240, q)
    wob = .25 * math.sin(k.u * 10) * seg(k.u, 1.5, 1.7) * (1 - seg(k.u, 1.7, 2.6))
    FX.egg(k.c, ex, fl - .06 * m * 2.6, m * 2.6, rot=q * 14 + wob)


CH = ("chair0", "chair1", "chair2", "chair3", "chair4")


def c02_chairs(k):
    """Age ten, musical chairs: you, four kids and a dog walk round the chairs; the boombox bounces."""
    st = "musical_chairs"
    fl = 1250
    sc = sc_at(st, fl)
    h = 1.3 * PPM * sc
    for j in range(5):
        x = walk_from(k, h, 420 + 260 * j, 1, .6)
        p = A.merge(walking(k, 1, .6, "happy"), reach={"l": (-.17, -.44), "r": (.17, -.44)})
        if j == 2:
            act(k, "BEN", x, fl, p, sc, build=K1.kid(1.3, 1.12))
        else:
            extra(k, j, x, fl, p, sc, build=K1.kid(1.25 + .03 * j, 1.12))
    dx = walk_from(k, h * .6, 1810, 1, .7)
    K1.dog(k.c, dx, fl + 6, sc * PPM * .7, 1, k.t, run=.5)
    bx, by = KT.S.marks(st)["props"]["boombox"]
    for j in range(3):
        a = (k.t * 1.3 + j / 3) % 1
        KT.text(k.c, "♪", bx + 40 + 90 * a, by - 70 - 120 * a, 40, "9a6b8f")


def c02_dog_sits(k):
    """The music stops. Everyone dives for a chair — the dog hops onto the last one a moment before you."""
    st = "musical_chairs"
    mk = KT.S.marks(st)
    fl = mk["seat_floors"]["chair0"]
    sc = sc_at(st, fl)
    for j, key in enumerate(CH[:4]):
        sx, sy = mk["seats"][key]
        KT.sit_front(k, f"EXTRA{j}", sx, fl, sc, over=dict(emo="happy"), seat_top=sy, ch=CA.extra(j),
                     build=K1.kid(1.25, 1.12))
    sx, sy = mk["seats"]["chair4"]
    m = sc * PPM * .7
    jump = math.sin(math.pi * seg(k.u, .1, .6))
    on = seg(k.u, .1, .6)
    K1.dog(k.c, lerp(sx - 150, sx, on), lerp(fl, sy + 4, ease(on)) - 30 * jump, m, 1, k.t, sit=ease(seg(k.u, .5, .8)),
           look=1 if k.u > .9 else 0)
    bx = lerp(1850, sx + 235, ease(seg(k.u, 0, .6)))            # stops beside the chair: the dog's head stays clear
    p = A.merge(walking(k, -1, 1.1, "shock", run=True), reach={"l": (-.25, -.55), "r": (.1, -.45)}) if k.u < .6 else A.merge(idle(k, -1, "shock"), lean=-.08)
    act(k, "BEN", bx, 1220, p, sc_at(st, 1220), build=K1.kid(1.3, 1.12))


def c02_dog_bored(k):
    """The dog on the chair yawns, looks at you, hops down and trots off. The chair stands empty. You stand."""
    st = "musical_chairs"
    mk = KT.S.marks(st)
    sx, sy = mk["seats"]["chair4"]
    fl = mk["seat_floors"]["chair4"]
    sc = sc_at(st, fl)
    m = sc * PPM * .7
    off = seg(k.u, 1.4, 2.0)
    if off <= 0:
        K1.dog(k.c, sx, sy + 4, m, -1, k.t, sit=1., look=1, mouth=seg(k.u, .2, .5) * (1 - seg(k.u, .8, 1.)),
               blink=seg(k.u, .2, .4) * (1 - seg(k.u, .8, .9)), wag=0.)
    else:
        K1.dog(k.c, sx + 300 * off, lerp(sy + 4, fl, ease(seg(off, 0, .3))), m, 1, k.t, run=.4)
    act(k, "BEN", sx + 120, 1220, A.merge(idle(k, -1, "sad"), look=(-.6, .3)), sc_at(st, 1220), build=K1.kid(1.3, 1.12))


# ------------------------------------------------------------------ Omar
def c02_omar_pro(k):
    """'You're not unlucky. You're a professional.' Omar (green) hands you a napkin for the frosting."""
    r = ben_bench(k, 1, dict(emo="sad", look=(.6, -.2)))
    frosting_face(k, r)
    fl = 1110
    p = talk(k, -1, "smile", reach={"l": (-.3, -.52)})
    cake_on_table(k, splat=1., smashed=True)
    act(k, "OMAR", 1240, fl, p, sc_at(PYN, fl))
    hx, hy = k.rigs["OMAR"]["hands"]["l"]
    box(k.c, hx - 18, hy - 4, 26, 24, "fbfbf8", 3, 1.5)


def c02_omar_intro(k):
    """That's Omar: best friend since nursery. He stands beside you, one hand on your shoulder, grinning."""
    r = ben_bench(k, 1, dict(emo="smile", look=(.6, -.3)), key="picnic_r")
    frosting_face(k, r, .6)
    cake_on_table(k, splat=1., smashed=True)
    fl = 1150
    h = hp("OMAR", PYN, fl)
    x = r["head"][0] + 129
    sh = r.get("collar", (r["head"][0], r["head"][1] + r["head"][2]))
    p = A.merge(idle(k, -1, "happy"), reach={"l": ((sh[0] + 27 - x) / h, (sh[1] + 15 - fl) / h)}, look=(-.5, .1))
    act(k, "OMAR", x, fl, p, sc_at(PYN, fl))


def gym_bleachers(k, fans, omar_sign=True, dusk=False):
    """small fans standing on the hall floor in front of the bleachers; small Omar with his GO BEN! sign."""
    fl = 1010
    sc = sc_at("gym", fl)
    if fans:
        for j, x in enumerate((1180, 1480, 1620)):
            extra(k, j + 2, x, fl, A.merge(idle(k, -1, "neutral"), look=(-.4, .2)), sc, build=K1.kid(1.2, 1.12))
    jump = abs(math.sin(k.t * 5)) * .02
    over = dict(emo="happy", root_y=-jump, reach={"l": (-.12, -1.02), "r": (.12, -1.02)})
    r = act(k, "OMAR", 1330, fl, A.merge(idle(k, -1, "happy"), **over), sc, build=K1.kid(1.2, 1.12))
    if omar_sign:
        (lx, ly), (rx, ry) = r["hands"]["l"], r["hands"]["r"]
        K1.sign_board(k.c, (lx + rx) / 2, (ly + ry) / 2 - 20, 170, 62, "GO BEN!", "fff4dc", "2879dc")


def c02_omar_cheer(k):
    """Memory: the school sports hall; small Omar on the bleachers with his GO BEN! sign, you (small) knock the
    hurdle over — he cheers anyway."""
    gym_bleachers(k, True)
    fl = 1180
    sc = sc_at("gym", fl)
    x = walk_from(k, 1.2 * PPM * sc, 700, 1, .8, run=True)
    act(k, "BEN", x, fl, A.merge(walking(k, 1, .8, "focused", run=True), reach={"l": (-.1, -.5), "r": (.28, -.55)}),
        sc, build=K1.kid(1.2, 1.12))


def c02_omar_stays(k):
    """Evening, the hall empty: everyone has gone home. Omar is still there, clapping, sign up. Never once left early."""
    gym_bleachers(k, False, dusk=True)
    fl = 1180
    sc = sc_at("gym", fl)
    act(k, "BEN", 1000, fl, A.merge(idle(k, 1, "smile"), look=(.6, -.5)), sc, build=K1.kid(1.2, 1.12))


# ------------------------------------------------------------------ the glass bird (kitchen)
SILL = (960, 762)


def bird_light(k, x, y, a=1.):
    FX.glow(k.c, x, y - 15, 70, "ffe2a0", .35 * a)


def mom_at(k, x, d, emo="smile", over=None, fl=1060):
    p = A.merge(idle(k, d, emo), look=(d * .4, 0))
    if over:
        p.update(over)
    return act(k, "MOM", x, fl, p, sc_at(KI, fl))


def c02_kitchen(k):
    """Golden morning kitchen: the glass bird glints on the windowsill; Mom at the counter with her tea; Rosie at the
    table on her phone."""
    m = sc_at(KI, 1000) * PPM
    bird_light(k, *SILL)
    FX.glass_bird(k.c, *SILL, m, t=k.t)
    mom_at(k, 760, 1, "smile", dict(reach={"r": (.18, -.55)}), fl=1070)
    FX.mug(k.c, k.rigs["MOM"]["hands"]["r"][0] + 4, k.rigs["MOM"]["hands"]["r"][1] + 10, m)
    KT.sit_at(k, "ROSIE", KI, "chair_l", 1, dict(emo="neutral", look=(.4, .3), reach={"l": (.18, -.5)}))


def c02_bird(k):
    """CLOSE: the little glass bird in the sun. Grandpa made it. Light runs through its wings."""
    m = sc_at(KI, 1000) * PPM
    bird_light(k, *SILL, 1.4)
    FX.glass_bird(k.c, *SILL, m, t=k.t)
    a = seg(k.u, .3, 1.)
    FX.sparkle(k.c, SILL[0] + 10, SILL[1] - 40, 14 * (1 - abs(2 * a - 1)), 1 - abs(2 * a - 1))


def c02_nobody(k):
    """Rosie reaches for it — Mom, without looking, taps her hand away. Nobody touches the bird."""
    m = sc_at(KI, 1000) * PPM
    bird_light(k, *SILL)
    FX.glass_bird(k.c, *SILL, m, t=k.t)
    reach = ease(seg(k.u, .1, .7)) * (1 - ease(seg(k.u, 1.0, 1.4)))
    rosie = act(k, "ROSIE", 1110, 1040, A.merge(idle(k, -1, "smile"), reach={"r": (-.3 - .12 * reach, -.6 - .25 * reach)} if reach > .05
                                        else {}, look=(-.6, -.3)), sc_at(KI, 1040))
    tap = ease(seg(k.u,.48,.81)) * (1-ease(seg(k.u,1.,1.28)))
    hx,hy = rosie["hands"]["r"]
    h = hp("MOM",KI,1065)
    tip = lerp((.25,-.62),((hx-808)/h-.028,(hy-1065)/h),tap)
    mom_at(k, 808, 1, "neutral", dict(reach={"r": tip}, look=(.6, -.1)), fl=1065)


def c02_mom_gives(k):
    """'You can hold it. You're gentle. That's your strength.' Mom puts the bird into your cupped hands."""
    m = sc_at(KI, 1000) * PPM
    fl = 1065
    sc = sc_at(KI, fl)
    give = ease(seg(k.u, .4, 2.2))
    mom = mom_at(k, 1002, 1, "smile", dict(reach={"r": (.18 + .12 * give, -.6 + .12 * give)}, look=(.6, -.2)), fl=fl)
    br = act(k, "BEN", 1184, fl, A.merge(idle(k, -1, "shock"), reach={"l": (-.26, -.57), "r": (-.2, -.56)},
                                          palms="lr", look=(-.5, .3)), sc)
    a = mom["hands"]["r"]
    b = lerp(br["hands"]["l"], br["hands"]["r"], .5)
    p = lerp(a, b, ease(seg(give, .88, 1.)))
    FX.glass_bird(k.c, p[0], p[1] - .035 * br["h"] * .6, m, t=k.t)


def c02_hold_air(k):
    """CLOSE: you hold the bird like it's made of air — cupped hands, not breathing."""
    m = sc_at(KI, 1065) * PPM
    br = act(k, "BEN", 1130, 1065, A.merge(idle(k, 1, "neutral"), motion_yaw=.28, reach={"l": (.116, -.54), "r": (.216, -.54)}, palms="lr", arms_front=True,
                                            look=(.4, .7), noblink=True, mouth=0.), sc_at(KI, 1065))
    p = lerp(br["hands"]["l"], br["hands"]["r"], .5)
    FX.glass_bird(k.c, p[0], p[1] - .02 * br["h"], m, t=k.t)


def c02_put_back(k, placed=False):
    """You put it back on the sill in tiny slow millimetres."""
    m = sc_at(KI, 1000) * PPM
    fl = 1050
    sc = sc_at(KI, fl)
    q = 1. if placed else ease(seg(k.u, .2, k.dur))
    h = hp("BEN",KI,fl)
    x = SILL[0]+.42*h
    ty = (SILL[1]-fl)/h+.017
    cy = lerp(-.57,ty,q)
    br = act(k,"BEN",x,fl,dict(motion_yaw=-.83,face_yaw=-.7,emo="focused",
             reach={"l":(-.47,cy),"r":(-.37,cy)}, palms="lr",
             elbows={"r":(-.205,-.45-.16*q),"l":(-.352,-.49-.13*q)},
             arms_front=True,look=(-.6,.2),lean=-.02),sc)
    bx,by = lerp(br["hands"]["l"], br["hands"]["r"], .5)
    by -= .017*h
    FX.glass_bird(k.c, bx, by, m, t=k.t)


def c02_kettle(k):
    """The kettle on the stove boils, clicks off... and boils again. Mom and Rosie wait, arms folded."""
    m = sc_at(KI, 1000) * PPM
    boil = abs(math.sin(math.pi * k.p * 2))
    K1.kettle(k.c, 1540, 812, m, k.t, boil)
    K1.steam(k.c, 1540 + .2 * m, 812 - .2 * m, m * 2.2, k.t, boil, 10, 4)
    c02_put_back(k, placed=True)
    act(k, "MOM", 1850, 1080, A.merge(A.arms_crossed(-1, "neutral"), look=(-.6, 0)), sc_at(KI, 1080))
    act(k, "ROSIE", 2020, 1090, A.merge(A.arms_crossed(-1, "neutral"), look=(-.6, 0)), sc_at(KI, 1090))


# ------------------------------------------------------------------ waffle: rock-paper-scissors, the first thump
def table_props(k, waffle=True, rattle=None, src=None):
    m = sc_at(KI, 1000) * PPM * 1.15
    x0, x1, top = KT.S.marks(KI)["tops"]["table"]
    if waffle:
        oval(k.c, 1500, top - 2, 52, 9, "f6f4ef", 2)
        box(k.c, 1470, top - 14, 60, 12, "e9a948", 3, 2)
        for j in range(4):
            line(k.c, [(1476 + j * 14, top - 13), (1476 + j * 14, top - 3)], "b87a2a", 1.5)
    for j, x in enumerate((1360, 1640)):
        off = K1.thump_rattle(k, (x, top), src, seed=j, amp=5, hop=6) if src else (0, 0, 0)
        FX.mug(k.c, x, top, m, off=off, slosh=FX.cup_slosh(K1.thump_age(k) or -1, j * .05) if src else 0)


def table_pair(k, rosie_over=None, ben_over=None):
    r = KT.sit_at(k, "ROSIE", KI, "chair_l", 1, A.merge(dict(emo="smile", look=(.6, 0)), **(rosie_over or {})))
    b = KT.sit_at(k, "BEN", KI, "chair_r", -1, A.merge(dict(emo="smile", look=(-.6, 0)), **(ben_over or {})))
    return r, b


def c02_waffle(k):
    """Breakfast: the LAST waffle on the plate between you and Rosie. Eyes lock."""
    table_pair(k, dict(emo="neutral", look=(.5, .2)), dict(emo="neutral", look=(-.5, .2)))
    table_props(k)


def c02_rps(k):
    """Full-frame close: two black fists pump — rock, paper, scissors… shoot. Rosie: paper. You: rock."""
    c = k.c
    from lo_sets import grad
    grad(c, 0, 0, 2400, 1350, "fbe7c0", "f2c48f")
    oval(c, 1200, 1500, 1500, 420, "c98d5a", 0)
    pump = abs(math.sin(min(k.u, 1.2) * math.pi * 2.5)) if k.u < 1.2 else 0.
    shoot = k.u >= 1.2
    for side, col, kind in ((-1, "ee7fb0", "paper"), (1, "2879dc", "rock")):
        x = 1200 + side * 300
        y = 800 - 140 * pump
        line(c, [(1200 + side * 1400, 1250), (x + side * 150, y + 60)], col, 300)
        K1.hand_shape(c, x, y, 360, kind if shoot else "rock", -side, side * .25)
    if shoot:
        a = seg(k.u, 1.2, 1.5)
        FX.sparkle(c, 1200, 560, 60 * a, a)


def c02_waffle_won(k):
    """Rosie grabs the waffle and takes a huge bite. You shrug — fair is fair."""
    grab = ease(seg(k.u, .1, .5))
    eat = ease(seg(k.u, .5, .9))
    r, b = table_pair(k, dict(emo="happy", mouth=.6 * eat, reach={"r": lerp((lerp(.2, .32, grab), -.55 - .15 * grab), (.12, -.6), eat)}),
                      A.merge(A.shrug(-1), look=(-.6, 0)) if False else dict(emo="neutral", look=(-.6, 0)))
    x0, x1, top = KT.S.marks(KI)["tops"]["table"]
    hx, hy = r["hands"]["r"]
    wx, wy = lerp((1500, top - 8), (hx + 8, hy - 4), grab)
    if k.u > .5:
        wx, wy = hx + 8, hy - 4
    box(k.c, wx - 30, wy - 6, 60, 12, "e9a948", 3, 2)
    table_props(k, waffle=False)


def c02_thump1(k):
    """CLOSE on you: something in your chest goes THUMP — a deep heartbeat, rings from your chest, the cups jump."""
    b = KT.sit_at(k, "BEN", KI, "chair_r", -1, dict(emo="shock" if (K1.thump_age(k) or -1) > .1 else "neutral",
                                                     look=(0, .5)))
    K1.thump(k, b)
    table_props(k, waffle=False, src=KT.chest(b))


# ------------------------------------------------------------------ toothpaste
VAN = (835, 1165, 817)
HOLE = (1290, 792)


def ben_sink(k, over=None, stage=BA):
    fl = 1080
    p = A.merge(idle(k, 1, "neutral"), look=(.4, -.2), reach={"r": (.27, -.62), "l": (.18, -.55)})
    if over:
        p.update(over)
    return act(k, "BEN", 1030, fl, p, sc_at(stage, fl))


def c02_bathroom(k):
    """Next morning: you at the sink in pyjama-hoodie, bed hair, yawning, toothbrush in one hand, tube in the other."""
    y = seg(k.u, .2, 1.0) * (1 - seg(k.u, 1.2, 1.6))
    r = ben_sink(k, dict(mouth=.8 * y, blink=.8 * y))
    m = sc_at(BA, 1080) * PPM
    FX.toothpaste_tube(k.c, *r["hands"]["r"], m, ang=-.3)


def c02_squeeze(k):
    """You squeeze. The paste leaves the tube like a bullet and punches straight through the tiles."""
    r = ben_sink(k, dict(emo="neutral" if k.u < .5 else "shock", look=(.7, -.1)))
    m = sc_at(BA, 1080) * PPM
    sq = ease(seg(k.u, .3, .45))
    noz = FX.toothpaste_tube(k.c, *r["hands"]["r"], m, ang=math.atan2(HOLE[1] - r["hands"]["r"][1],
                                                                      HOLE[0] - r["hands"]["r"][0]), squeeze=sq)
    hit = FX.paste_jet(k.c, noz, HOLE, k.u - .45, m) if k.u > .45 else None
    if hit is not None:
        KT.cover_with_set(k.c, BAH, HOLE[0] - 110, HOLE[1] - 110, HOLE[0] + 110, HOLE[1] + 110, min(1., hit * 6))
        FX.wall_hole(k.c, *HOLE, m, hit)


def c02_hole(k):
    """Close on the tiles: a neat round hole, a beam of daylight through it, tile dust settling."""
    m = sc_at(BA, 1000) * PPM
    a = .6 + .2 * math.sin(k.t * 2)
    FX.glow(k.c, HOLE[0] - 30, HOLE[1] + 30, 90, "fff0c0", .3 * a)


def c02_pool(k):
    """Next door (the Hendersons' yard): the paste bursts out over the fence and lands — plop — in the paddling pool.
    Mr Henderson, reading in his deck chair beside it, gets splashed."""
    m = sc_at(PY, 1000) * PPM
    pool = (1565, 928)
    age = k.u - .3
    if age > 0:
        FX.paste_arc(k.c, (1080, 600), pool, 200, age, m, dur=.7)
    FX.pool_splash(k.c, *pool, m, age - .7, scale=.68)
    fl = 1030
    sp = seg(age, .7, 1.)
    sc = sc_at(PY, fl)
    hh = CA.height("EXTRA4") * sc
    sx = 1330
    line(k.c, [(sx - .12 * hh, fl - .26 * hh), (sx - .24 * hh, fl - .75 * hh)], "c98d5a", .03 * hh)
    box(k.c, sx - .18 * hh, fl - .29 * hh, .38 * hh, .05 * hh, "f4a3b4", 4, 2)              # deck chair seat
    line(k.c, [(sx - .18 * hh, fl), (sx + .12 * hh, fl - .26 * hh)], "c98d5a", .02 * hh)
    line(k.c, [(sx + .14 * hh, fl), (sx - .16 * hh, fl - .26 * hh)], "c98d5a", .02 * hh)
    KT._mq_seat(k.c, sx - .16 * hh, sx + .14 * hh, fl - I.SEAT_HEIGHT * hh)
    p = KT.seated(1)
    p.update(seat_contact=1., emo="shock" if sp > 0 else "neutral", look=(.5, .3) if sp > 0 else (0, .8),
             reach={"l": (.2, -.52), "r": (.24, -.5)})
    r = act(k, "EXTRA4", sx + .133 * hh, fl, p, sc, key="HENDERSON")
    hx, hy = lerp(r["hands"]["l"], r["hands"]["r"], .5)
    box(k.c, hx - 22, hy - 30, 44, 34, "3f6fb0", 4, 2)                                       # his book
    if sp > 0:
        for j in range(6):
            oval(k.c, r["head"][0] - 20 + j * 9, r["head"][1] - 10 + (j % 3) * 14, 7, 5, "e9f7f2", 1)


def c02_rosie_shout(k):
    """Rosie in the doorway, pointing at the hole: 'Mom! He shot the Hendersons!' You still hold the tube."""
    m = sc_at(BAH, 1080) * PPM
    r = ben_sink(k, dict(emo="shock", look=(-.6, 0)), stage=BAH)
    FX.toothpaste_tube(k.c, *r["hands"]["r"], m, ang=-.3)
    act(k, "ROSIE", 620, 1110, A.merge(A.shout(k.t, 1), reach={"r": (.4, -.75)}), sc_at(BAH, 1110))


# ------------------------------------------------------------------ the fridge door
FR = KT.S.marks(KI)["fridge_rect"] if "fridge_rect" in KT.S.marks(KI) else (1951, 605, 178, 395)
FM = FR[3] / 1.8                                           # fridge drawn to the plate's rect height (FX FRIDGE_H)


def fridge_scene(k, gone, ben_over=None, door_at=None, fl=1080):
    x, top, w, h = FR
    FX.fridge(k.c, x, top + h, FM, door="gone" if gone else "closed", t=k.t)
    sc = sc_at(KIN, fl)
    p = A.merge(idle(k, 1, "neutral"), look=(.5, 0))
    if ben_over:
        p.update(ben_over)
    if door_at is not None:
        dx,dy=p["reach"]["r"]
        height=hp("BEN",KIN,fl)
        FX.fridge_door(k.c,door_at+dx*height,fl+dy*height,FM,turn=.6,d=-1,rot=.1)
    return act(k, "BEN", door_at or 1700, fl, p, sc)


def c02_fridge(k):
    """You open the fridge. Crack — the hinges let go and the whole door comes away in your hand."""
    x, top, w, h = FR
    pull = seg(k.u, .4, .65)
    if pull <= 0:
        info = FX.fridge(k.c, x, top + h, FM, door="closed", t=k.t)
        hx, hy = info["handle"]
        b = act(k, "BEN", 1890, 1080, A.merge(idle(k, 1, "neutral"), reach={"r": ((hx - 1890) / hp("BEN", KIN, 1080),
                                                                                  (hy - 1080) / hp("BEN", KIN, 1080))},
                                               look=(.6, -.1)), sc_at(KIN, 1080))
        return
    hb = hp("BEN", KIN, 1080)
    info = FX.fridge(k.c, x, top + h, FM, door="gone", t=k.t)
    hx, hy = lerp((x + w * .86, top + h * .42), (1890 + .3 * hb, 1080 - .74 * hb), ease(pull))
    FX.fridge_door(k.c,hx,hy,FM,turn=1-.4*pull,d=-1,rot=.12*pull)
    b = act(k, "BEN", 1890, 1080, A.merge(idle(k, 1, "shock"), reach={"r": ((hx - 1890) / hb, (hy - 1080) / hb)},
                                           lean=-.06 * pull), sc_at(KIN, 1080))
    FX.hinge_snap(k.c, x + 4, top + 30, FM, k.u - .4)
    FX.hinge_snap(k.c, x + 4, top + h * .85, FM, k.u - .45)


def door_hold(k, emo="neutral", look=(-.3, .1), x=1700):
    b = fridge_scene(k, True, dict(emo=emo, look=look, reach={"r": (.3, -.74)}), door_at=x)
    return b


def c02_door_hand(k):
    """You stand there holding a fridge door. The fridge light shines on your face."""
    door_hold(k, "neutral", (.2, .1))


def c02_rosie_door(k):
    """Rosie at the table looks at the door. Then slowly lifts her wrist to her big orange calculator watch."""
    up = ease(seg(k.u, .9, 1.6))
    KT.sit_at(k, "ROSIE", KIN, "chair_l", 1, dict(emo="shock", watch="x10", look=lerp((.7, -.3), (.2, .7), up),
                                                  reach={"l": lerp((-.1, -.42), (.06, -.62), up)}))
    door_hold(k, "neutral", (-.6, .1))


def watch_cut(k, frm, to, bg, start=.25):
    FX.watch_insert(k.c, 2400, 1350, k.u - start, frm, to, t=k.t, bg=bg)


def c02_watch_x100(k):
    watch_cut(k, "x10", "x100", "kitchen")


def c02_theory(k):
    """'Lose something else. I want to check a theory.' Rosie stands, one finger up; you still hold the door."""
    door_hold(k, "neutral", (-.6, 0), x=1830)
    act(k, "ROSIE", 1450, 1090, A.merge(talk(k, 1, "smile"), reach={"r": (.2, -.95)}), sc_at(KIN, 1090))


# ------------------------------------------------------------------ thumb war, thump, Dad's car
def c02_thumbwar(k):
    """Full-frame close: a thumb war on the kitchen table. Rosie's thumb hops, feints — and pins yours. One, two, three."""
    c = k.c
    from lo_sets import grad
    grad(c, 0, 0, 2400, 1350, "f8d9a8", "e8b47a")
    box(c, -100, 980, 2600, 500, "c98d5a", 0, 3)
    line(c, [(-300, 1250), (760, 1000)], "2879dc", 330)          # your sleeve (left), Rosie's (right)
    line(c, [(2700, 1250), (1640, 1000)], "ee7fb0", 330)
    K1.hand_shape(c, 1000, 960, 420, "rock", 1, .05)
    K1.hand_shape(c, 1400, 960, 420, "rock", -1, -.05)
    pin = ease(seg(k.u, .9, 1.15))
    for side, ph in ((-1, 0.), (1, 1.3)):
        wob = math.sin(k.t * 8 + ph) * (1 - pin)
        base = (1060, 780) if side < 0 else (1340, 780)
        if side > 0:
            tip = (1290 - 150 * pin + 50 * wob, 640 + 90 * pin)
        else:
            tip = (1100 + 50 * wob, 640 + 140 * pin)
        line(c, [base, tip], "000000", 118)
        line(c, [base, tip], "1e1c24", 100)
        oval(c, tip[0] - 14, tip[1] - 16, 16, 10, "4a4652", 0, .8, out=False)
    if pin > .5:
        FX.sparkle(c, 1150, 600, 60 * pin, pin)


def c02_thump2(k):
    """THUMP. Rings from your chest; the window and the cups rattle. Rosie's eyes narrow."""
    b = KT.sit_at(k, "BEN", KI, "chair_r", -1, dict(emo="shock", look=(0, .5), palms="lr", reach={"l":(-.22,-.437),"r":(.06,-.365)}))
    K1.thump(k, b)
    table_props(k, waffle=False, src=KT.chest(b))
    KT.sit_at(k, "ROSIE", KI, "chair_l", 1, dict(emo="happy", look=(.6, 0)))


CAR_X, CAR_F = 980, 1180


def lift_car(k, t, over=None, show_keys=True):
    if show_keys:
        keys(k.c, 1450, CAR_F - 12, sc_at(DRN, CAR_F) * PPM * 2.2)
    h = hp("BEN", DRN, CAR_F)
    m = KT.mv("lift_car", t, CAR_X, CAR_F, h, 1)
    return KT.play_move(k, m, {"BEN": over or {}})


def c02_car_lift(k):
    """Ten minutes later, the driveway: you lift the nose of Dad's red car to look under it for his keys."""
    lift_car(k, .2 + k.u * .8, dict(emo="focused"))


def keys(c, x, y, m, glint=0.):
    oval(c, x, y, .025 * m, .025 * m, "d9b54a", 2)
    box(c, x + .01 * m, y - .006 * m, .06 * m, .012 * m, "cfd4d8", 2, 1.5)
    if glint:
        FX.sparkle(c, x + .02 * m, y - .03 * m, .05 * m * glint, glint)


def c02_keys(k):
    """There they are — the keys glint on the concrete under the car. Both palms brace the bumper."""
    lift_car(k, 3., dict(emo="happy", look=(.5, .8)), show_keys=False)
    m = sc_at(DRN, CAR_F) * PPM
    keys(k.c, 1450, CAR_F - 12, m * 2.2, .6 + .4 * math.sin(k.t * 5))


def c02_dad_gently(k):
    """'Put it down. Gently. Gently!' Dad on the porch path in his dressing gown, coffee very, very still."""
    lift_car(k, 3., dict(emo="smile", look=(-.6, 0)))
    fl = 1050
    sc = sc_at(DRN, fl)
    d = act(k, "DAD", 580, fl, A.merge(talk(k, 1, "shock", energy=.2), reach={"r": (.26, -.55), "l": (-.19, -.35)}), sc)
    FX.mug(k.c, d["hands"]["r"][0] + 4, d["hands"]["r"][1] + 8, sc * PPM)


def c02_math(k):
    """Rosie on the lawn, notepad on her knee: 1 loss = x10, 2 = x100, 3 = x1,000 …  She underlines it twice."""
    fl = 1140
    sc = sc_at(DRN, fl)
    r = act(k, "ROSIE", 470, fl, A.merge(idle(k, 1, "focused"), reach={"l": (.2, -.5), "r": (.3, -.52)},
                                         look=(.4, .6), watch="x1,000"), sc)
    hx, hy = lerp(r["hands"]["l"], r["hands"]["r"], .5)
    K1.math_pad(k.c, hx + 52, hy + 10, 130, seg(k.u, .1, k.dur * .9), k.t)


def c02_watch_x1000(k):
    FX.watch_insert(k.c, 2400, 1350, k.u, "x100" if k.u < .36 else "x1,000", t=k.t, bg="park")


def c02_grin(k):
    """You set the car down soft as a feather and grin. Behind you, Dad finally breathes; Rosie grins too."""
    q = ease(seg(k.u, 0, 1.0))
    lift_car(k, 1.29 - 1.08*q, dict(emo="happy", look=(-.3, -.1)))
    fl = 1050
    sc = sc_at(DRN, fl)
    d = act(k, "DAD", 600, fl, A.merge(idle(k, 1, "smile"), reach={"r": (.2, -.55)}), sc)
    FX.mug(k.c, d["hands"]["r"][0] + 4, d["hands"]["r"][1] + 8, sc * PPM)
    act(k, "ROSIE", 760, 1140, A.merge(idle(k, 1, "happy"), watch="x1,000"), sc_at(DRN, 1140))


def overlay(c, shot, u, t, camera):
    if shot.action in ("c02_egg_race", "c02_egg_wins", "c02_chairs", "c02_dog_sits", "c02_dog_bored",
                       "c02_omar_cheer", "c02_omar_stays"):
        K1.memory_frame(c)


CAM = {
    "c02_cake_face": lambda cam, u, d: dict(cam, cy=cam["cy"] + 20 * ease(seg(u, .1, .6))),
    "c02_egg_race": lambda cam, u, d: dict(cam, cx=cam["cx"] + 50 * u),
    "c02_chairs": lambda cam, u, d: dict(cam, cx=cam["cx"] + 30 * u),
    "c02_hold_air": lambda cam, u, d: dict(cam, z=cam["z"] * (1 + .04 * u)),
    "c02_car_lift": lambda cam, u, d: dict(cam, cy=cam["cy"] - 30 * ease(seg(u, 0, d)), rot=-.01),
}


def move(cam, shot, u):
    f = CAM.get(shot.action)
    if f:
        cam = f(cam, u, shot.duration)
    return K1.thump_cam(cam, shot, u)


ACT = {n: f for n, f in globals().items() if n.startswith("c02_") and callable(f)}
