"""c03 LOSING ON PURPOSE (loC1 2026-12-20) — staring contest with the neighbour's cat (thump), the school bus carried like
a pizza box, the frisbee to orbit and the dog that waits all night, the hot-dog contest against Tank (one bite, napkin
flag, thump), limbo against Sticks (you walk into the bar, thump), the boxing round against tiny Kip (nose tap, you fall
like a tree, giant Kap catches you, thump), the hold-your-sneeze contest with Maya (thump) and the oak stripped bare,
LOSER BEN, Rosie's watch x1,000,000, and the park where Granny Pim knits with steel bars."""
import math
import random

import lo_kit as KT
import lo_kit_c1 as K1
import lo_fx as FX
import lo_moves as MV
import acting as A
import cast as CA
import ifnlib as I
from lo_kit import B, act, idle, talk, walking, walk_to, walk_from, seg, lerp, ease, sc_at, hp, H, PPM, extra
from lo_sets import box, oval, line

BS, BSN = "bus_stop", "bus_stop+nobus"
SF = "school_front"
PK = "park"
CF, CFN = "cafeteria", "cafeteria+notable"
GY, GYN = "gym", "gym+nobar"
BX = "boxing_club"
HW = "hallway"
OK, OKN, OKB = "oak", "oak+notree", "oak+bare"
LK = "lake"

INSERTS = {"c03_watch_1m"}
AIR = {"c03_fall", "c03_catch", "c03_sunrise", "c03_proud", "c03_tank_cake"}
WAIVE = {}
NO_NEAR = set()

CUTS = [
    ("c03_n1", [B(BSN, 1150, 820, 1.05, "c03_morning", "wide"),
                B(BSN, 1880, 860, 3.0, "c03_stare", "close"),
                B(BSN, 1800, 900, 2.0, "c03_thump3", "medium")], [("you", .4), ("thump", .85, -.35)]),
    ("c03_n2", [B(BSN, 1300, 820, 1.1, "c03_bus_arrive", "wide"),
                B(BSN, 1250, 760, .9, "c03_bus_lift", "wide"),
                B(SF, 1250, 860, .85, "c03_bus_carry", "wide")], [("that", .45), ("like", .78)]),
    ("c03_n3", [B(PK, 1150, 900, 1.3, "c03_throw", "wide"),
                B(PK, 1000, 420, 1.6, "c03_sky", "medium"),
                B("park:night", 1300, 905, 1.4, "c03_dog_night", "full")], [("it", .3), ("the", .62)]),
    ("c03_n4", [B("park:sunrise", 1350, 900, 1.6, "c03_sunrise", "full"),
                B("park:sunrise", 1300, 1000, 2.4, "c03_proud", "medium")], [("the", .5)]),
    ("c03_n5", [B(CF, 1200, 800, 1.0, "c03_purpose", "wide"),
                B(CFN, 1200, 880, 1.9, "c03_contest", "full"),
                B(CFN, 1020, 860, 3.0, "c03_tank_cake", "close")], [("a", .3), ("who", .62)]),
    ("c03_b1", [B(CFN, 1220, 860, 2.4, "c03_surrender", "medium", True)], None),
    ("c03_n6", [B(GYN, 1300, 820, 1.1, "c03_limbo_wide", "wide"),
                B(GYN, 1300, 920, 1.6, "c03_sticks_fold", "full"),
                B(GYN, 1300, 880, 1.5, "c03_bar_hit", "full")], [("the", .25), ("you", .65)]),
    ("c03_n7", [B(BX, 1470, 760, 1.6, "c03_ring", "wide"),
                B(BX, 1545, 680, 3.0, "c03_tap", "close"),
                B(BX, 1450, 700, 1.9, "c03_fall", "full"),
                B(BX, 1380, 700, 2.0, "c03_catch", "full")], [("he", .3), ("you", .5), ("his", .75)]),
    ("c03_n8", [B(HW, 1200, 860, 1.8, "c03_sneeze_hold", "full"),
                B(HW, 1150, 820, 2.8, "c03_thump4", "medium"),
                B(OKN, 1150, 660, .85, "c03_oak", "wide")], [("thump", .35, -.35), ("your", .5)]),
    ("c03_y1", [B(OKB, 1000, 900, 1.9, "c03_maya_again", "full", True)], None),
    ("c03_n9", [B(HW, 1200, 820, 1.2, "c03_chant", "wide"),
                B(HW, 1200, 930, 2.6, "c03_love_it", "close"),
                B(HW, 1200, 675, .8, "c03_watch_1m", "close")], [("you", .45), ("rosie's", .68)]),
    ("c03_n10", [B(LK, 900, 820, 1.2, "c03_park_walk", "wide"),
                 B(LK, 1500, 880, 1.7, "c03_pim_reveal", "full")], [("you", .45)]),
]

K1.THUMPW.update({"c03_thump3": ("thump", 0, 0.), "c03_surrender": ("surrender", 0, .45),
                  "c03_bar_hit": (None, 0, 1.0), "c03_catch": (None, 0, .9), "c03_thump4": ("thump", 0, 0.)})


# ------------------------------------------------------------------ bus stop: the cat
CAT_XY = (1950, 837)


def neighbour_cat(k, squint=1., look=0, blink=0., yawn=0.):
    m = sc_at(BS, 1000) * PPM
    return K1.cat(k.c, *CAT_XY, m, -1, k.t, sit=1, look=look, squint=squint, blink=blink, kind="ginger", yawn=yawn)


def ben_stop(k, x=1760, fl=1090, over=None, d=1, stage=BSN):
    p = A.merge(idle(k, d, "focused"), look=(d * .6, -.25))
    if over:
        p.update(over)
    return act(k, "BEN", x, fl, p, sc_at(stage, fl))


def c03_morning(k):
    """The best thing ever: you at the bus stop, stretching in the sun, grinning; the neighbour's ginger cat on the wall."""
    st = seg(k.u, .2, 1.4) * (1 - seg(k.u, 1.8, 2.6))
    neighbour_cat(k, 0., look=0)
    ben_stop(k, 1300, 1120, dict(emo="happy", reach={"l": (-.2, -1.05 * st - .4 * (1 - st)), "r": (.2, -1.05 * st - .4 * (1 - st))}
                                 if st > .05 else {}), stage=BSN)


def c03_stare(k):
    """Staring contest: you vs the cat, nose to nose over the wall. Its eyes are slits. Yours water... you blink."""
    neighbour_cat(k, 1., look=0)
    bl = seg(k.u, k.dur - .7, k.dur - .55) * (1 - seg(k.u, k.dur - .35, k.dur - .2))
    ben_stop(k, 1800, 1090, dict(emo="focused", look=(.8, -.35), blink=bl, noblink=True))


def c03_thump3(k):
    """THUMP. The bus-stop sign shivers, the bin lid hops. The cat yawns, unimpressed."""
    b = ben_stop(k, 1760, 1090, dict(emo="shock", look=(.5, -.2)))
    K1.thump(k, b)
    age = K1.thump_age(k) or -1
    neighbour_cat(k, 0., yawn=seg(age, .4, .9) * (1 - seg(age, 1.4, 1.8)), look=1)


# ------------------------------------------------------------------ the school bus
def bus_layer(k, dx):
    x, fl, h = 1430 + dx, 986, hp("BEN", BSN, 1000)
    KT.mv("lift_bus", 0., x, fl, h, 1)["under"][0](k.c)
    kids_in_windows(k, x, fl - .265 * h, h, wave=False)


def c03_bus_arrive(k):
    """The yellow school bus pulls in. Eleven tonnes. You size it up, cracking your knuckles."""
    dx = 1300 * (1 - ease(seg(k.u, 0, 1.6)))
    bus_layer(k, dx)
    KT.cover_with_set(k.c, BSN, 1500, 730, 2400, 1010)          # the planter wall stays in front of the bus
    ben_stop(k, 900, 1130, dict(emo="happy", look=(.6, -.2), reach={"l": (.1, -.55), "r": (.14, -.55)}), stage=BSN)


def kids_in_windows(k, x, Y, h, d=1, wave=True):
    """kids' heads in the bus windows (lift_bus geometry: windows at u = .07 + .517 j, y -1.32 … -.64 h)."""
    rnd = random.Random(3)
    for j in (0, 1, 3, 5, 7, 9, 11):
        cx = x + d * (.229 + .07 + .517 * j + .23) * h
        cy = Y - .865 * h
        r = .104 * h
        coat = ("665049", "9cbf7a", "c7b2e0")[j % 3]
        box(k.c, cx - r, cy + .66 * r, 2 * r, Y - .671 * h - cy - .66 * r, coat, .2 * r, 1)
        oval(k.c, cx, cy, r, r, ("3a2a24", "1b1820", "2b1e18")[j % 3], 2)
        for ex in (-.3, .3):
            oval(k.c, cx + ex * r, cy - .1 * r, r * .2, r * .24, "ffffff", 0, out=False)
            oval(k.c, cx + ex * r, cy - .05 * r, r * .1, r * .12, "1d1a22", 0, out=False)
        if wave and j:
            a = math.sin(k.t * 9 + j) * .4
            hx, hy = cx + r * 1.2 + math.sin(a) * r * .5, cy - r * 1.1
            line(k.c, [(cx + r * .7, cy + r * .5), (hx, hy)], ("ef8a6b", "9cbf7a", "c7b2e0")[j % 3], r * .35)
            oval(k.c, hx, hy, r * .22, r * .22, "1d1a22", 1.5)


def bus_lift(k, x, fl, t, stage, over=None, legs=None):
    h = hp("BEN", stage, fl)
    m = KT.mv("lift_bus", t, x, fl, h, 1)
    if legs:
        e = m["cast"][0]
        e["pose"] = dict(e["pose"])
        for key in ("ankles", "root_y", "travel", "lean", "stance", "foot_roll", "knees", "motion_yaw"):
            if key in legs:
                e["pose"][key] = legs[key]
        if "lean" in legs:
            e["pose"]["lean"] = legs["lean"] * .3

        e["x"] = x
    KT.play_move(k, m, {"BEN": over or {}})
    kk = ease(seg(t, .21, 1.29))
    Y = fl - h * (.265 + .54 * kk)
    kids_in_windows(k, x, Y, h)


def c03_bus_lift(k):
    """That morning: you slide one hand under the bus and lift it. Kids press their faces to the windows and wave."""
    bus_lift(k, 520, 1130, .1 + k.u * .9, BSN, dict(emo="happy"))


def c03_bus_carry(k):
    """You walk it to school like a pizza box: the bus flat on one raised palm above your head, kids waving from the
    windows."""
    fl = 1250
    h = hp("BEN", SF, fl)
    x = walk_from(k, h, 500, 1, .8)
    p = A.merge(walking(k, 1, .8, "happy"), reach={"r": (.05, -1.22), "l": (-.14, -.45)}, palms="r", look=(.2, -.6))
    m = KT.mv("lift_bus", 5., x, fl, h, 1)
    veh = m["under"][0]
    kk = 1.
    Y0 = fl - h * (.265 + .54 * kk)
    hand_y = fl - 1.22 * h - .008 * h                # arm straight up: the bus rides on the flat palm
    dx = -(.229 + 3.16) * h
    dy = hand_y - Y0
    k.c.save(); k.c.translate(dx, dy); veh(k.c)
    kids_in_windows(k, x, Y0, h)
    k.c.restore()
    act(k, "BEN", x, fl, p, sc_at(SF, fl))


# ------------------------------------------------------------------ frisbee
DOG_C = dict(body="f2f0ea", dark="cfc6b8", belly="ffffff", nose="2a2227")      # white dog with patches feel


def c03_throw(k):
    """The park: you flick the frisbee for the neighbour's dog. It goes straight UP — and out of the picture."""
    fl = 1180
    sc = sc_at(PK, fl)
    m = sc * PPM
    thr = seg(k.u, .3, .55)
    b = act(k, "BEN", 1000, fl, A.merge(idle(k, 1, "happy"), reach={"r": lerp((.25, -.5), (.12, -1.08), ease(thr))},
                                         look=(.2, -.9 if thr > .5 else -.1)), sc)
    if thr < 1:
        FX.frisbee(k.c, *b["hands"]["r"], m, tilt=.4)
    else:
        FX.frisbee_up(k.c, *b["hands"]["r"], m, k.u - .55, top=-300)
    K1.dog(k.c, 1320, 1175, m * .75, -1, k.t, look=0, head_up=seg(k.u, .5, .9), wag=1., col=DOG_C)


def c03_sky(k):
    """Tilt up into the blue: a red dot climbing, smaller and smaller, past a plane, past the clouds… gone."""
    m = sc_at(PK, 1150) * PPM
    q = seg(k.u, 0, k.dur)
    y = lerp(700, -120, ease(q))
    s = 1 - .85 * q
    FX.frisbee(k.c, 1000 + 20 * math.sin(k.t * 3), y, m * s, tilt=.35, spin=k.t * 20)
    for j in range(6):
        line(k.c, [(1000, y + 20 + j * 30), (1000, y + 40 + j * 30)], "ffffff", 4 * s, .5 * (1 - j / 6))


def c03_dog_night(k):
    """Night, stars, moon: the dog sits on the same spot, head up, waiting. Its tail still wags now and then."""
    fl = 1170
    m = sc_at(PK, fl) * PPM * .75
    K1.dog(k.c, 1350, fl, m, -1, k.t, sit=1., head_up=1., wag=.3 * (math.sin(k.t * .8) > .6), col=DOG_C,
           blink=seg(math.sin(k.t * 1.1), .95, 1.))


def c03_sunrise(k):
    """Sunrise: the frisbee comes back down glowing from re-entry — straight into the dog's mouth."""
    fl = 1170
    m = sc_at(PK, fl) * PPM * .75
    age = k.u - .1
    catch = 1.23
    if age < catch:
        FX.frisbee_down(k.c, 1350 - 95, fl - 145, m / .75, age, dur=catch, top=-200)
        K1.dog(k.c, 1350, fl, m, -1, k.t, sit=1., head_up=1., mouth=seg(age, 1.0, 1.4), col=DOG_C)
    else:
        jump = math.sin(math.pi * seg(age, catch, catch + .6)) * .25
        K1.dog(k.c, 1350, fl, m, -1, k.t, sit=1 - seg(age, catch, catch + .2), jump=jump, frisbee="ff5a3c", col=DOG_C,
               wag=2.)


def c03_proud(k):
    """The dog trots to you, frisbee in its mouth, tail going like a propeller. You kneel. Proudest dog alive."""
    fl = 1180
    sc = sc_at("park:sunrise", fl)
    m = sc * PPM * .75
    x = lerp(1700, 1400, ease(seg(k.u, 0, 1.)))
    K1.dog(k.c, x, fl, m, -1, k.t, run=.6 * (1 - seg(k.u, .9, 1.1)), frisbee="ff5a3c", col=DOG_C, wag=2., look=k.u > 1.2)
    p = A.merge(A.crouch(1, "happy"), look=(.6, .4), reach={"r": (.29, -.51 + .015 * math.sin(k.t * 6))})
    act(k, "BEN", 1180, fl, p, sc)


# ------------------------------------------------------------------ hot dogs vs Tank
def contestants(k, tank_over=None, ben_over=None, ben=True):
    t = KT.sit_at(k, "TANK", CFN, "contest_l", 1, A.merge(dict(emo="happy", look=(.6, .2)), **(tank_over or {})))
    b = KT.sit_at(k, "BEN", CFN, "contest_r", -1, A.merge(dict(emo="smile", look=(-.6, .2)), **(ben_over or {}))) if ben \
        else None
    KT.paint_layer(k.c, CF, "table")
    return t, b


def plates(k, tank_eaten=0, ben_bite=0.):
    mk = KT.S.marks(CF)
    m = sc_at(CF, 1000) * PPM * 1.3
    K1.plate_of_dogs(k.c, *mk["props"]["plate_l"], m, 9, tank_eaten)
    K1.plate_of_dogs(k.c, *mk["props"]["plate_r"], m, 9, 0)


def crowd_cf(k, cheer=1.):
    for j, (x, fl, d) in enumerate([(560, 1020, 1), (700, 1040, 1), (1700, 1030, -1), (1850, 1010, -1)]):
        p = A.merge(A.cheer(k.t + j * .37, d), emo="happy") if cheer and j % 2 == 0 else A.merge(idle(k, d, "happy"),
                                                                                                 look=(d * .4, 0))
        extra(k, j + 3, x, fl, p, sc_at(CF, fl), build=dict(CA.BUILD["teen_girl" if j % 2 else "average"],
                                                             height=1.45 + .05 * j))


def c03_purpose(k):
    """So you start losing on purpose: you march into the cafeteria under the HOT DOG CONTEST bunting, rubbing your
    hands. Tank is already seated, napkin tucked in."""
    crowd_cf(k, .5)
    KT.sit_at(k, "TANK", CF, "contest_l", 1, dict(emo="happy", look=(.6, 0)))
    fl = 1240
    h = hp("BEN", CF, fl)
    x, w = walk_to(k, h, 1500, -1, .85, t_stop=k.dur * .8)
    act(k, "BEN", x, fl, walking(k, -1, .85, "happy") if w else A.merge(idle(k, -1, "happy"),
                                                                     reach={"l": (-.06, -.55), "r": (.0, -.55)}),
        sc_at(CF, fl))


def tank_eat(k, rate=3.):
    a = (k.t * rate) % 1
    return dict(reach={"r": lerp((.25, -.45), (.12, -.68), abs(math.sin(a * math.pi))),
                       "l": lerp((.25, -.45), (.12, -.66), abs(math.cos(a * math.pi)))},
                mouth=.5 + .4 * math.sin(k.t * 18), emo="happy")


def c03_contest(k):
    """A hot-dog contest against Tank: his hands are a blur, his plate empties; the crowd chants."""
    # Keep tight two-shot clear of spectators.
    contestants(k, tank_eat(k), dict(emo="shock", look=(-.7, 0)))
    plates(k, int(min(8, k.u * 3)))


def c03_tank_cake(k):
    """Tank — who once ate a wedding cake as a snack: a whole five-tier cake on his palms above his head… then gone,
    one gulp, crumbs on his cheeks."""
    gone = ease(seg(k.u, k.dur * .55, k.dur * .75))
    t, _ = contestants(k, dict(emo="happy", reach={"l": (.31, -.83 + .19 * gone), "r": (.44, -.81 + .17 * gone)}, look=(.3, -.7),
                               mouth=.9 * seg(k.u, k.dur * .45, k.dur * .6)), dict(emo="shock"), ben=False)
    m = sc_at(CF, 1000) * PPM * .5
    hx, hy = lerp(t["hands"]["l"], t["hands"]["r"], .5)
    hd = t["head"]
    if gone < 1:
        x, y = lerp((hx, hy - 4), (hd[0] + hd[2] * .3, hd[1] + hd[2] * .4), gone)
        FX.wedding_cake(k.c, x, y, m * (1 - .9 * gone), stand=False)
    else:
        for j in range(5):
            oval(k.c, hd[0] + hd[2] * (.1 + .12 * j), hd[1] + hd[2] * (.45 + .05 * (j % 2)), 4, 3, "fff4dc", 1)


def c03_surrender(k):
    """'One bite. I surrender.' You take ONE bite and raise your napkin like a white flag. Thump. Tank keeps eating."""
    up = ease(seg(k.u, .4, .9))
    t, b = contestants(k, tank_eat(k), dict(emo="smile", reach={"l": (-.2 - .05 * up, -.55 - .62 * up)}))
    plates(k, 6)
    b = k.rigs["BEN"]
    if up > 0:
        K1.napkin_flag(k.c, *b["hands"]["l"], sc_at(CF, 1140) * PPM, k.t, min(1, up * 3))
    K1.thump(k, b)


# ------------------------------------------------------------------ limbo vs Sticks
BAR_Y = 861
BAR_L, BAR_R = 999, 1601
BAR_D = 1165                                     # depth (floor y) of the limbo stands' feet: walkers pass it in depth


def bar(k, drop=0., y=BAR_Y):
    m = sc_at(GY, 1000) * PPM
    yr = y + drop * (1100 - y)
    K1.limbo_bar(k.c, BAR_L, y, BAR_R, yr, m)


def kids_gym(k, laugh=0., seed=6):
    sp = [(530, 1080, 1), (1920, 1090, -1)]
    for j, (x, fl, d) in enumerate(sp):
        p = A.merge(idle(k, d, "laugh"), mouth=.7, bob=-3 * abs(math.sin(k.t * 9 + j))) if laugh else \
            A.merge(A.clap(k.t + j * .3, d), emo="happy")
        extra(k, j + seed, x, fl, p, sc_at(GY, fl), build=dict(CA.BUILD["teen_girl"], height=1.45))


def c03_limbo_wide(k):
    """Limbo in the gym: kids clap, the bar between its yellow stands, Sticks (tallest boy in school) warming up."""
    kids_gym(k)
    bar(k)
    act(k, "STICKS", 1750, 1150, A.merge(idle(k, -1, "confident"), lean=-.1 * math.sin(k.t * 3)), sc_at(GY, 1150))
    act(k, "BEN", 760, 1150, A.merge(idle(k, 1, "happy"), look=(.6, -.1)), sc_at(GY, 1150))


def depth_walk(k, y0, y1, t0, t1):
    q = seg(k.u, t0, t1)
    return lerp(y0, y1, q), 0 < q < 1


def c03_sticks_fold(k):
    """Sticks folds like a beach chair — knees forward, back flat — and shuffles under the bar toward us."""
    q = ease(seg(k.u, 0, .4))
    fl, moving = depth_walk(k, 1060, 1300, .3, k.dur - .3)
    sc = sc_at(GYN, fl)
    sh = .015 * math.sin(k.t * 9) if moving else 0.
    p = dict(root_y=.3 * q, lean=.7 * q, motion_yaw=-1.1, emo="confident", look=(.3, -.8), root_x=sh)
    if fl < BAR_D:
        act(k, "STICKS", 1300, fl, p, sc)
        bar(k)
    else:
        bar(k)
        act(k, "STICKS", 1300, fl, p, sc)


def c03_bar_hit(k):
    """Your turn: you walk straight at the bar — and into it. Bonk. It clatters to the floor. The kids howl. Thump."""
    hit = .9
    fl = lerp(1030, BAR_D - 4, seg(k.u, 0, hit))
    sc = sc_at(GYN, fl)
    p = A.merge(I.walk(k.t, .8, facing=0), emo="happy") if k.u < hit else A.merge(idle(k, 1, "shock"), motion_yaw=0.,
                                                                                    look=(0, -.4))
    b = act(k, "BEN", 1300, fl, p, sc)
    drop = ease(seg(k.u, hit, hit + .35))
    bar(k, drop)
    # Tight angle excludes the sideline.
    K1.thump(k, b)


# ------------------------------------------------------------------ boxing: Kip, the tap, the tree, Kap
RING_F = 900                                      # ring canvas floor (depth between canvas_back 813 and front 944)
BENX, KIPX, KAPX = 1480, 1610, 1275


def ring_sc():
    return sc_at(BX, RING_F) * .93


def kip(k, over=None, jab_t=None):
    s = ring_sc()
    if jab_t is not None:
        m = KT.mv("jab", jab_t, KIPX, RING_F, hp("KIP", BX, RING_F) * .93, -1, who="KIP")
        if over:
            m["cast"][0]["pose"].update(over)
        return KT.play_move(k, m)
    p = A.merge(idle(k, -1, "confident"), reach={"l": (-.16, -.72), "r": (-.1, -.62)})
    if over:
        p.update(over)
    return act(k, "KIP", KIPX, RING_F, p, s)


def kap(k, over=None, x=KAPX - 40):
    p = A.merge(A.arms_crossed(1, "smile"), look=(.6, 0))
    if over:
        p.update(over)
    return act(k, "KAP", x, RING_F, p, ring_sc())


def ben_ring(k, over=None):
    p = A.merge(idle(k, 1, "happy"), reach={"l": (.2, -.7), "r": (.14, -.62)}, look=(.6, .3))
    if over:
        p.update(over)
    return act(k, "BEN", BENX, RING_F, p, ring_sc())


def c03_ring(k):
    """The boxing club: tiny Kip in purple, gloves up, bouncing; you in your blue fight kit, gloves on; his giant twin
    Kap leaning on the ropes behind you."""
    kap(k)
    ben_ring(k)
    kip(k, dict(root_y=-.02 * abs(math.sin(k.t * 7))))


def c03_tap(k):
    """Close: Kip reaches way up and TAPS your nose with one glove. Tap."""
    b = ben_ring(k, dict(emo="smile" if k.u < .7 else "shock", look=(.5, .8), lean=.16,   # guard down, you lean
                         reach={"l": (.1, -.5), "r": (.16, -.52)}))                       # in to the tiny kid
    hx, hy, r = b["head"]
    h = hp("KIP", BX, RING_F) * .93
    ext = math.sin(math.pi * seg(k.u, .25, 1.35))
    guard = (-.16, -.72)
    nose = ((hx + r * .95 - KIPX) / h, (hy + r * .15 - RING_F) / h)
    kip(k, dict(emo="confident", reach={"l": lerp(guard, nose, ext), "r": (-.1, -.62)}, look=(-.5, -.7)))
    if .65 < k.u < .95:
        FX.sparkle(k.c, hx + r * 1.02, hy + r * .1, r * .35, 1 - abs(k.u - .8) / .15)


def tree_fall(k, ang):
    """you fall backwards stiff as a tree, rotating round your heels (rot about the feet)."""
    s = ring_sc()
    p = A.merge(idle(k, 1, "shock"), reach={"l": (.18, -.55), "r": (.2, -.5)}, noblink=True)
    m = MV.move([MV.ch("BEN", BENX, RING_F, p, s, rot=(-ang, BENX, RING_F))], air={"BEN"})
    KT.play_move(k, m)
    return k.rigs["BEN"]


def c03_fall(k):
    """You fall like a tree — straight, slow, timber — backwards toward the ropes."""
    kap(k, dict(emo="shock"))
    q = seg(k.u, .1, k.dur)
    tree_fall(k, .62 * q * q)
    kip(k, dict(emo="shock", reach={"l": (-.16, -.72), "r": (-.1, -.62)}))


def c03_catch(k):
    """…and Kap, his giant brother, catches you with one arm without looking up. Thump."""
    with KT.no_rec():                                  # dry run: where does your head land?
        k.c.push_group(); hb = tree_fall(k, .62); k.c.pop_group()
    hx, hy, r = hb["head"]
    h = hp("KAP", BX, RING_F) * .93
    kx = KAPX - 40
    kap(k, dict(emo="smile", reach={"r": ((hx + r * .4 - kx) / h, (hy + r * 1.4 - RING_F) / h), "l": (-.15, -.5)},
                look=(.6, .2)))
    b = tree_fall(k, .62)
    kip(k, dict(emo="happy"))
    K1.thump(k, b)


# ------------------------------------------------------------------ sneeze contest, the oak
def maya(k, x=1380, fl=1180, d=-1, over=None, stage=HW):
    p = A.merge(idle(k, d, "focused"), look=(d * .6, 0))
    if over:
        p.update(over)
    return act(k, "MAYA", x, fl, p, sc_at(stage, fl))


def c03_sneeze_hold(k):
    """Hold-your-sneeze contest with Maya: both noses twitch, eyes water. Your nostrils flare… ah… AH…"""
    q = seg(k.u, .2, k.dur)
    maya(k, over=dict(emo="focused", mouth=0., reach={"l": (-.1, -.62)}))
    act(k, "BEN", 1020, 1180, A.merge(idle(k, 1, "focused"), lean=-.12 * q, look=(.4, -.5 * q), mouth=.4 * q,
                                      blink=.5 * q), sc_at(HW, 1180))


def c03_thump4(k):
    """ACHOO — you lose. Thump. Maya smiles."""
    age = K1.thump_age(k) or -1
    sn = seg(age, -.5, -.2)
    b = act(k, "BEN", 1020, 1180, A.merge(idle(k, 1, "shock" if age > 0 else "focused"), lean=.18 * sn - .12 * (1 - sn),
                                          mouth=.8 * sn), sc_at(HW, 1180))
    hx, hy, r = b["head"]
    if 0 > age > -.6:
        FX.sneeze_gust(k.c, hx + r, hy + r * .2, sc_at(HW, 1180) * PPM, age + .5, 1)
    maya(k, over=dict(emo="happy"))
    K1.thump(k, b)


def c03_oak(k):
    """Your next sneeze, from the school door: a gust that strips EVERY leaf off the old oak in one go."""
    mk = KT.S.marks(OKN)
    ox, oy = mk["props"]["oak_base"]
    m = sc_at(OKN, oy) * PPM
    age = k.u - .6
    fl = 1100
    b = act(k, "BEN", 650, fl, A.merge(idle(k, 1, "focused"), lean=.18 * seg(age, -.25, 0) if age < .2 else 0.,
                                       mouth=.8 * seg(age, -.25, 0) * (1 - seg(age, .5, .8))), sc_at(OKN, fl))
    hx, hy, r = b["head"]
    FX.oak(k.c, ox, oy, m, k.t, gust=(age - .1, hx, 1) if age > .1 else None, height_m=(oy + 126) / m)
    if age > 0:
        FX.sneeze_gust(k.c, hx + r, hy + r * .2, sc_at(OKN, fl) * PPM, age, 1)


def c03_maya_again(k):
    """'Again. I wasn't recording.' Maya with her camera up under the bare oak; the last leaves spin down."""
    fl = 1150
    act(k, "BEN", 800, fl, A.merge(idle(k, 1, "shock"), look=(.6, -.6)), sc_at(OKB, fl))
    maya(k, 1150, fl, -1, dict(emo="neutral", reach={"l": (-.12, -.7), "r": (-.05, -.68)}), OKB)
    m = sc_at(OKB, 900) * PPM
    rnd = random.Random(9)
    for j in range(14):
        ph = (k.t * .25 + j / 14) % 1
        x = rnd.uniform(700, 1500) + 60 * math.sin(k.t * 2 + j)
        y = lerp(100, 1100, ph)
        FX.leaf(k.c, x, y, m * .06, k.t * 3 + j, col=("73bd55", "9cbf7a", "c8a04a")[j % 3])


# ------------------------------------------------------------------ LOSER BEN
def chant_kids(k, seed=10):
    sp = [(300, 1150, 1), (480, 1100, 1), (650, 1170, 1), (1750, 1160, -1), (1930, 1110, -1), (2120, 1170, -1)]
    for j, (x, fl, d) in enumerate(sp):
        r = extra(k, j + seed, x, fl, A.merge(A.cheer(k.t + j * .4, d), emo="happy"), sc_at(HW, fl),
                  build=dict(CA.BUILD["teen_girl" if j % 2 else "average"], height=1.45 + .05 * (j % 3)))
        if j in (1, 4):
            (lx, ly), (rx, ry) = r["hands"]["l"], r["hands"]["r"]
            K1.sign_board(k.c, (lx + rx) / 2, min(ly, ry) - 30, 230, 70, "LOSER BEN", "fff4dc", "2879dc",
                          rot=.06 * math.sin(k.t * 4 + j))


def c03_chant(k):
    """The hallway chants LOSER BEN! Signs go up. You walk through it like a parade."""
    chant_kids(k)
    fl = 1200
    h = hp("BEN", HW, fl)
    x = walk_from(k, h, 900, 1, .8)
    act(k, "BEN", x, fl, walking(k, 1, .8, "happy"), sc_at(HW, fl))


def c03_love_it(k):
    """You love it: big grin, two thumbs up."""
    fl = 1200
    b = act(k, "BEN", 1200, fl, A.merge(idle(k, 1, "happy"), reach={"l": (-.26, -.6), "r": (.26, -.6)}, face=.2),
            sc_at(HW, fl))
    r = .055 * b["h"]
    for lab, d in (("l", -1), ("r", 1)):
        K1.hand_shape(k.c, *b["hands"][lab], r * 1.6, "thumb", d)


def c03_watch_1m(k):
    FX.watch_insert(k.c, 2400, 1350, k.u - .25, "x100,000", "x1,000,000", t=k.t, bg="kitchen")


# ------------------------------------------------------------------ the park by the lake, Granny Pim
PIM_BENCH = (1650, 1090)


def pim_bench(k, crack=0.):
    m = sc_at(LK, PIM_BENCH[1]) * PPM
    return K1.bench(k.c, *PIM_BENCH, m, crack=crack, t=k.t, seat_h=.21)


def pim_knit(k, over=None, crack=0., cat_kw=None):
    """Granny Pim on her low bench knitting with two steel bars; her grey cat beside her."""
    pim_bench(k, crack)
    fl = PIM_BENCH[1]
    sc = sc_at(LK, fl)
    m = sc * PPM
    p = FX.knitting_pose(k.t)
    if over:
        p.update(over)
    r = act(k, "PIM", PIM_BENCH[0] - 40, fl, p, sc)
    FX.steel_knitting(k.c, r["hands"]["l"], r["hands"]["r"], m, k.t)
    ckw = dict(sit=1, kind="grey", look=1)
    if cat_kw:
        ckw.update(cat_kw)
    K1.cat(k.c, PIM_BENCH[0] + 190, fl - .21 * m, m * .8, ckw.pop("d", -1), k.t, **ckw)
    return r


def c03_park_walk(k):
    """Later, the lake: you stroll along the path, still grinning."""
    fl = 1230
    h = hp("BEN", LK, fl)
    x = walk_from(k, h, 500, 1, .8)
    act(k, "BEN", x, fl, walking(k, 1, .8, "happy"), sc_at(LK, fl))


def c03_pim_reveal(k):
    """…and there she is: tiny, ancient, on a low bench, knitting a scarf with two steel bars. She doesn't look up."""
    pim_knit(k)
    fl = 1240
    x, w = walk_to(k, hp("BEN", LK, fl), 1200, 1, .8, t_stop=1.2)
    act(k, "BEN", x, fl, walking(k, 1, .8, "smile") if w else A.merge(idle(k, 1, "neutral"), look=(.6, .2)),
        sc_at(LK, fl))


CAM = {
    "c03_bus_carry": lambda cam, u, d: dict(cam, cx=cam["cx"] + 120 * u),
    "c03_sky": lambda cam, u, d: dict(cam, cy=cam["cy"] - 140 * ease(u / d)),
    "c03_fall": lambda cam, u, d: dict(cam, rot=-.02 * u),
    "c03_chant": lambda cam, u, d: dict(cam, cx=cam["cx"] + 60 * u),
    "c03_oak": lambda cam, u, d: dict(cam, z=cam["z"] * (1 + .03 * u)),
}


def move(cam, shot, u):
    f = CAM.get(shot.action)
    if f:
        cam = f(cam, u, shot.duration)
    return K1.thump_cam(cam, shot, u)


ACT = {n: f for n, f in globals().items() if n.startswith("c03_") and callable(f)}
