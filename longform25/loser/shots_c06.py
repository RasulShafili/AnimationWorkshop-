"""c06 COST WAVE 2 + LOW POINT + THE SOFT LESSON (loC2 2026-12-20).
House made of paper (bent rail, handle comes off, spoon folds), Mom's hug = scarecrow, Dad's daily egg → ceiling,
Rosie's birthday: the glass bird cracks, the steel-beam tent at night + family in the window, the feather in the open
palm, Granny Pim's soap bubbles at the lake (99 pops, bubble 100 stays), the TV promo in the shop window."""
import math

import lo_kit as KT
import lo_kit_c2 as K2
import lo_fx as FX
import acting as A
import cast as CA
from lo_kit import B, act, idle, talk, walking, walk_to, walk_from, seg, lerp, eout, ease, sc_at
from lo_kit_c2 import box, oval, line, rect, gradient

HALL, KIT, YARD, YARDN = "hall+bent", "kitchen", "night_yard", "night_yard+notent"
LAKE, LAKED, SHOP = "lake", "lake:dusk", "shop_window:dusk"
INSERTS = {"c06_bubble_macro"}
AIR = set()
WAIVE = {"EDGE_CUT": {"c06_crack"}}      # c06_crack: macro on the bird in his palm — the body is meant to be cut

CUTS = [
    ("c06_n1", [B(HALL, 1250, 760, .95, "c06_paper_house", "wide"),
                B(HALL, 1290, 800, 3.2, "c06_handle_off", "close"),
                B(KIT, 1540, 800, 3.6, "c06_spoon_fold", "close"),
                B(HALL, 1500, 800, 1.5, "c06_hug_coming", "full")], [("door handles", .32), ("spoons", .53), ("hugs", .71)]),
    ("c06_n2", [B(HALL, 1520, 860, 1.8, "c06_hug", "full"),
                B(HALL, 1490, 790, 3.0, "c06_scarecrow", "medium")], [("arms out", .63)]),
    ("c06_n3", [B(KIT, 1300, 800, 1.6, "c06_dad_egg", "full"),
                B(KIT, 1420, 690, 1.45, "c06_egg_burst", "medium"),
                B(KIT, 1380, 600, 1.9, "c06_ceiling", "close")], [("every morning breakfast", .58, -.05), ("the ceiling", .82)]),
    ("c06_d1", [B(KIT, 1330, 780, 2.3, "c06_dad_tomorrow", "medium", True)], None),
    ("c06_n4", [B(KIT, 1500, 760, 1.15, "c06_bday_wide", "wide"),
                B(KIT, 1500, 780, 2.2, "c06_bird_offer", "medium"),
                B(KIT, 1570, 820, 4.0, "c06_bird_palm", "close")], [("she hands", .28), ("just for", .7)]),
    ("c06_n5", [B(KIT, 1596, 832, 6.0, "c06_crack", "close"),
                B(KIT, 1500, 760, 1.7, "c06_crack_faces", "full")], [("runs", .45)]),
    ("c06_r1", [B(KIT, 1500, 860, 2.2, "c06_rosie_hug", "medium", True)], None),
    ("c06_b1", [B(KIT, 1520, 860, 2.4, "c06_ben_cant", "medium", True)], None),
    ("c06_n6", [B(YARDN, 1250, 780, .95, "c06_yard_wide", "wide"),
                B(YARDN, 1650, 900, 1.7, "c06_tent_beams", "full"),
                B(YARDN, 1100, 760, 1.1, "c06_window_ots", "wide")], [("in a tent", .32), ("through the", .6)]),
    ("c06_n7", [B(YARDN, 1700, 960, 4.0, "c06_feather", "close"),
                B(YARDN, 1660, 920, 3.4, "c06_feather_face", "close")], [("you don't", .55)]),
    ("c06_n8", [B(LAKE, 1150, 760, .95, "c06_lake_walk", "wide"),
                B(LAKE, 980, 800, 1.6, "c06_pim_bubbles", "full")], [("granny pim", .5)]),
    ("c06_p1", [B(LAKE, 1000, 800, 2.2, "c06_pim_catch", "medium", True)], None),
    ("c06_n9", [B(LAKE, 1200, 675, .8, "c06_bubble_macro", "close"),
                B(LAKE, 1250, 800, 2.0, "c06_first_pop", "medium")], [("you pop", .58)]),
    ("c06_n10", [B(LAKE, 1150, 820, 1.4, "c06_pops_day", "full"),
                 B(LAKED, 1150, 780, 1.1, "c06_pops_dusk", "wide")], [("all day", .37)]),
    ("c06_n11", [B(LAKED, 1420, 860, 1.7, "c06_bubble_100", "full"),
                 B(LAKED, 1480, 830, 4.0, "c06_bubble_stays", "close")], [("your fingertip", .37)]),
    ("c06_p2", [B(LAKED, 1320, 800, 1.9, "c06_pim_strong", "medium", True)], None),
    ("c06_n12", [B(SHOP, 1200, 760, .95, "c06_shop_walk", "wide"),
                 B(SHOP, 1200, 600, 2.4, "c06_tv_ben", "close"),
                 B(SHOP, 1200, 600, 2.0, "c06_tv_krusher", "close"),
                 B(SHOP, 1220, 760, 1.7, "c06_ben_sees", "medium")], [("flashes", .3), ("and next", .52), ("the biggest", .64)]),
]


def m_at(stage, y):
    return CA.PPM * sc_at(stage, y)


def H(who, stage, y):
    return CA.height(who) * sc_at(stage, y)


# ------------------------------------------------------------------ c06_n1  the house made of paper
HFL = 1150                                   # hall floor line for the front people


def c06_paper_house(k):
    """Wide hall: the bent stair rail, a dent in the wall; Ben tiptoes across, arms held in, every step careful."""
    s = sc_at(HALL, HFL)
    h = CA.height("BEN") * s
    x, w = walk_to(k, h, 1500, 1, .55, t_stop=k.dur * .95)
    p = walking(k, 1, .55, "scared", reach={"l": (-.12, -.5), "r": (.12, -.5)}) if w else idle(k, 1, "scared")
    act(k, "BEN", x, HFL, p, s)
    mk = KT.S.marks(HALL)
    FX.door_handle(k.c, *mk["props"]["handle2"], m_at(HALL, 1040), bend=.6)      # the next door's handle, already bent
    hx, hy = mk["props"]["handle1"]
    FX.door_handle(k.c, hx, hy, m_at(HALL, 1040))


def c06_handle_off(k):
    """Close on door 1: Ben's hand presses the handle — it comes off in his hand, rosette, spindle and all."""
    mk = KT.S.marks(HALL)
    hx, hy = mk["props"]["handle1"]
    fl = 1040
    s = sc_at(HALL, fl)
    hb = CA.height("BEN") * s
    m = m_at(HALL, fl)
    pull = eout(seg(k.p, .35, .7))
    x = hx + 155
    reach = ((hx + 22 - x) / hb, (hy - fl) / hb)
    tgt = (reach[0] + .19 * pull, reach[1] + .02 * pull)
    rig = act(k, "BEN", x, fl, dict(motion_yaw=-1.1, face_yaw=-.4, emo="shock" if pull > .5 else "neutral",
                                    look=(-.6, .2), reach={"l": tgt}, elbows={"l": (-.22 + .08*pull, -.45)}), s)
    gx, gy = rig["hands"]["l"]
    if pull <= 0:
        FX.door_handle(k.c, hx, hy, m)
    else:
        oval(k.c, hx, hy, .018 * m, .018 * m, "3a2a24", 1.5)                 # the empty hole in the door
        FX.door_handle(k.c, gx - 10, gy, m, bend=.15 * pull, rot=-.3 * pull)
    if 0 < pull < 1:
        FX.crack_flash(k.c, hx, hy, m, k.u - .35 * k.dur)


def c06_spoon_fold(k):
    """Close at the kitchen table: Ben lifts his spoon out of the cereal — it folds in half in his fingers like foil."""
    fl = 1170
    s = sc_at(KIT, fl)
    m = m_at(KIT, fl)
    x0, x1, ty = KT.S.marks(KIT)["tops"]["table"]
    x = 1500
    lift = ease(seg(k.p, 0, .25))
    fold = ease(seg(k.p, .3, .65))
    bx, by = 1600, ty                                   # cereal bowl on the table
    rig = act(k, "BEN", x, fl, dict(motion_yaw=.3, face=.15, emo="shock" if fold > .7 else "neutral",
                                    look=(.4, lerp(.6, .1, lift)), reach={"r": (lerp(.3, .17, lift), lerp(-.55, -.8, lift)),
                                                                          "l": (-.16, -.5)}), s)
    hx, hy = rig["hands"]["r"]
    FX.spoon(k.c, hx, hy, m * 2.6, fold=fold, rot=-1.35 + .25 * fold)
    KT.cover_with_set(k.c, KIT, x0, ty - 2, x1, 1180)                       # the table in front of him
    oval(k.c, bx, by - .03 * m, .09 * m, .03 * m, "f4f2ee", 2)
    box(k.c, bx - .08 * m, by - .07 * m, .16 * m, .06 * m, "f7d77a", .03 * m, 2)
    oval(k.c, bx, by - .07 * m, .08 * m, .018 * m, "fff4d6", 1.5)


def c06_hug_coming(k):
    """Mom comes in the front door with open arms; Ben backs off a step, eyes huge."""
    s = sc_at(HALL, HFL)
    hm = CA.height("MOM") * s
    xm, w = walk_to(k, hm, 1830, -1, .4, t_stop=k.dur * .85)
    act(k, "MOM", xm, HFL, walking(k, -1, .4, "smile", reach={"l": (-.42, -.7), "r": (-.2, -.72)}) if w else
        A.merge(idle(k, -1, "smile"), reach={"l": (-.42, -.7), "r": (-.2, -.72)}), s)
    act(k, "BEN", 1380, HFL, dict(motion_yaw=.04, face_yaw=.51, look=(.7,-.3),
        emo="scared", lean=-.07, reach={"l":(-.32,-.81),"r":(.36,-.82)},
        elbows={"l":(-.31,-.56),"r":(.32,-.56)}), s)


# ------------------------------------------------------------------ c06_n2  scarecrow
def _hug(k, kk):
    """back hug: Mom steps in behind Ben and wraps both arms round his chest (her hands drawn over his hoodie);
    Ben faces us, arms shot straight out to the sides, not breathing."""
    s = sc_at(HALL, HFL)
    hm, hb = CA.height("MOM") * s, CA.height("BEN") * s
    xb = 1480
    xm = xb + .255 * hb                                  # she is already behind him (she walked in, c06_hug_coming)
    chest = HFL - .659 * hb
    tl, tr = (xb - .14 * hb, chest + .02 * hb), (xb + .12 * hb, chest)
    rest = {"l": (-.2, -.5), "r": (.2, -.5)}
    reach = {"l": lerp(rest["l"], ((tl[0] - xm) / hm, (tl[1] - HFL) / hm), kk),
             "r": lerp(rest["r"], ((tr[0] - xm) / hm, (tr[1] - HFL) / hm), kk)}
    act(k, "MOM", xm, HFL - 14, dict(motion_yaw=-.35, face=-.25, emo="laughcry" if kk > .6 else "smile", look=(-.5, .2),
                                     lean=.045 * kk, reach=reach), sc_at(HALL, HFL - 14))
    shake = .004 * math.sin(k.t * 37) * kk
    stiff = dict(motion_yaw=0., face=0., emo="scared", look=(0, -.15), mouth=0, noblink=True, blink=0, lean=shake,
                 reach={"l": (-.56, -.66 + .02 * (1 - kk)), "r": (.56, -.66 + .02 * (1 - kk))})
    act(k, "BEN", xb, HFL, stiff, s)
    if kk > .45:                                         # Mom's forearms wrap round his chest, hands meet in front
        a = min(1, (kk - .45) / .4)
        r = .04 * hm
        y0 = chest
        for side in (-1, 1):
            sx0 = xb + side * .23 * hb
            ex = xb + side * lerp(.2, .098, a) * hb
            line(k.c, [(sx0, y0 + side * 3), (ex, y0 + 4 + side * 3)], "6e3420", r * 1.75)
            line(k.c, [(sx0, y0 + side * 3), (ex, y0 + 4 + side * 3)], "bd5f39", r * 1.45)
            oval(k.c, ex - side * r * .2, y0 + 4 + side * 3, r, r * .9, "2a2430", 2)


def c06_hug(k):
    """Mom hugs him tight; Ben's arms shoot straight out to the sides and stay there — a scarecrow."""
    _hug(k, eout(seg(k.p, 0, .45)))


def c06_scarecrow(k):
    """Medium over Mom's shoulder: Ben's face, cheeks puffed, not breathing, arms rigid; a tiny shake."""
    _hug(k, 1.)


# ------------------------------------------------------------------ c06_n3 / d1  the eggs
KFL = 1130
CEIL = KT.S.marks(KIT)["props"]["ceiling_egg"][1]


def _old_splats(k, n=5):
    m = m_at(KIT, 1000)
    for j in range(n):
        FX.ceiling_egg(k.c, 1180 + j * 85 + 23 * (j % 2), CEIL + 6 * (j % 3), m, 30 + j * 7.3, period=3.1 + j * .4, seed=j)


def _dad(k, x, pose, glasses_egg=0.):
    s = sc_at(KIT, KFL)
    rig = act(k, "DAD", x, KFL, pose, s, head_glasses=not glasses_egg)
    if glasses_egg:
        hx, hy, R = rig["head"]
        FX.egg_glasses(k.c, hx, hy, R, pose.get("face", 0), glasses_egg, age=k.u, on="eyes")
    return rig


def c06_dad_egg(k):
    """Kitchen morning: Dad holds out one egg on his palm, careful as a bomb squad; Ben reaches with two fingers."""
    _old_splats(k)
    s = sc_at(KIT, KFL)
    hb = CA.height("BEN") * s
    give = ease(seg(k.p, .3, .75))
    mx = 1330
    my = KFL - .55 * hb
    xd, xb = 1180, 1480
    hd = CA.height("DAD") * s
    rig = _dad(k, xd, dict(motion_yaw=.9, face=.5, emo="focused", look=(.6, .3),
                           reach={"r": ((mx - 30 - xd) / hd, (my - KFL) / hd)}, palms=("r",)))
    rb = act(k, "BEN", xb, KFL, dict(motion_yaw=-.9, face=-.5, emo="scared", look=(-.6, .4),
                                     reach={"l": ((lerp(mx + 120, mx - 6, give) - xb) / hb, (my - KFL) / hb - .01)}), s)
    m = m_at(KIT, KFL)
    ex, ey = rig["hands"]["r"]
    FX.egg(k.c, ex, ey - .035 * rig["h"], m * 2.4)


def c06_egg_burst(k):
    """Ben's fingers close the tiniest bit — the egg bursts and shoots straight up to the ceiling. Splat."""
    _old_splats(k)
    s = sc_at(KIT, KFL)
    hb = CA.height("BEN") * s
    xb = 1420
    m = m_at(KIT, KFL)
    hit = .3
    age = k.u - hit * k.dur
    rb = act(k, "BEN", xb, KFL, dict(motion_yaw=-.2, face=-.1, emo="shock" if age > 0 else "focused",
                                     look=(0, -.9 if age > .1 else .5), reach={"r": (.08, -.6)}), s)
    hx, hy = rb["hands"]["r"]
    if age < 0:
        FX.egg(k.c, hx, hy - .035 * rb["h"], m * 2.4)
    else:
        FX.egg_burst(k.c, hx, hy - .035 * rb["h"], m, age, ceil_y=CEIL)
        FX.ceiling_egg(k.c, hx, CEIL, m, age - .15, floor_y=KFL)


def c06_ceiling(k):
    """Low angle up: the ceiling is a gallery of egg splats, slow drips; one lands on Dad's glasses."""
    _old_splats(k, 7)
    s = sc_at(KIT, KFL)
    m = m_at(KIT, KFL)
    FX.ceiling_egg(k.c, 1420, CEIL, m, k.u + 1.2, floor_y=KFL)
    _dad(k, 1330, dict(motion_yaw=.2, face=.1, emo="neutral", look=(0, -.9)), glasses_egg=ease(seg(k.p, .5, .7)))


def c06_dad_tomorrow(k):
    """Dad, egg on his glasses, calmly holds out the next egg: 'Tomorrow. We try again.'"""
    _old_splats(k, 7)
    s = sc_at(KIT, KFL)
    hd = CA.height("DAD") * s
    rig = _dad(k, 1240, A.merge(talk(k, 1, "smile", .3), face=.5, reach={"r": (.25, -.5)}, palms=("r",)), glasses_egg=1.)
    ex, ey = rig["hands"]["r"]
    FX.egg(k.c, ex, ey - .035 * rig["h"], m_at(KIT, KFL) * 2.4)
    act(k, "BEN", 1520, KFL, A.merge(idle(k, -1, "sad"), face=-.5, look=(-.5, .2)), s)


# ------------------------------------------------------------------ c06_n4 / n5 / r1 / b1  Rosie's birthday, the glass bird
TBL = KT.S.marks(KIT)["tops"]["table"]           # (x0, x1, top_y)


def _party(k, show_ben=True, rosie_pose=None, ben_pose=None, bird=None, mom_emo="smile", rosie_front=False):
    """kitchen table with the birthday cake, balloons tied to the chair backs, family behind the table."""
    c = k.c
    x0, x1, ty = TBL
    fl = 1060                                    # behind the table
    s = sc_at(KIT, fl)
    for j, (bx, col) in enumerate(((1250, "ee7fb0"), (1300, "f7d77a"), (1760, "9cd3e8"), (1710, "c7b2e0"))):
        tie = KT.S.marks(KIT)["seats"]["chair_l" if bx < 1500 else "chair_r"]
        K2.balloon(c, bx, 640 + 30 * (j % 2), 46, col, k.t, tie=(tie[0], tie[1] - 120), seed=j)
    act(k, "MOM", 1340, fl, A.merge(idle(k, 1, mom_emo), look=(.6, .1)), s)
    dad = A.merge(idle(k, -1, "smile"), look=(-.6, .1))
    if k.a == "c06_bird_offer":
        dad.update(arms_back=True, reach={"l":(-.10,-.43),"r":(.12,-.44)})
    _dad(k, 1660, dad)
    def rosie():
        return act(k, "ROSIE", 1410, fl + 30, rosie_pose or A.merge(idle(k, 1, "happy"), look=(.6, 0)), sc_at(KIT, fl + 30))
    rb = None
    if not rosie_front:
        rr = rosie()
    if show_ben:
        rb = act(k, "BEN", 1605, fl + 40, ben_pose or A.merge(idle(k, -1, "neutral"), look=(-.6, 0)), sc_at(KIT, fl + 40))
    KT.cover_with_set(c, KIT, x0 - 4, ty - 4, x1 + 4, 1180)             # the table in front of everyone
    from lo_sets_home import cloth_table
    cloth_table(c, 1500, 1170, x1 - x0, 1170 - ty - 10)
    K2.birthday_cake(c, 1500, ty, 1.15, k.t)
    if rosie_front:                                    # her arm reaches OVER the cake; the table still hides her legs
        c.save(); c.rectangle(0, 0, 2400, ty - 4); c.clip()
        rr = rosie()
        c.restore()
    return rr, rb


def c06_bday_wide(k):
    """Rosie's 15th: cake with candles, balloons on the chairs, the family round the kitchen table."""
    _party(k)


def _bird_hand(k, rig, lab, m, crack=0., state="intact", d=None):
    hx, hy = rig["hands"][lab]
    d = d if d is not None else (1 if lab == "r" else -1)
    top = K2.open_palm(k.c, hx, hy, .04 * rig["h"], d)
    FX.glass_bird(k.c, hx + d * .01 * rig["h"], top + 2, m, state, crack, k.t, size=.11)


def c06_bird_offer(k):
    """Rosie holds Mom's glass bird out on both palms to Ben; he puts out one huge open hand."""
    fl = 1060
    s = sc_at(KIT, fl + 40)
    hb = CA.height("BEN") * s
    give = ease(seg(k.p, .2, .7))
    rpose = dict(motion_yaw=.9, face=.5, emo="smile", look=(.6, .2), reach={"r": (lerp(.22, .31, give), lerp(-.87, -.75, give))}, palms=("r",))
    bpose = dict(motion_yaw=-.9, face=-.5, emo="scared", look=(-.6, .3), reach={"l": (-.24, -.74)}, palms=("l",))
    rr, rb = _party(k, rosie_pose=rpose, ben_pose=bpose, rosie_front=False)
    m = m_at(KIT, fl)
    _bird_hand(k, rr, "r", m * 1.6)


def c06_bird_palm(k):
    """Close: the tiny glass bird in the middle of Ben's giant open palm; his fingers hover, trembling."""
    fl = 1100
    s = sc_at(KIT, fl)
    rb = act(k, "BEN", 1520, fl, dict(motion_yaw=.3, face=.35, emo="scared", look=(.2, .8), reach={"r": (.22, -.7)},
                                      palms=("r",), noblink=True, blink=0), s)
    _bird_hand(k, rb, "r", m_at(KIT, fl) * 1.6)


def c06_crack(k):
    """Macro on the bird: CRACK — a thin white line runs through one glass wing (flash, sparkle, slow push)."""
    fl = 1100
    s = sc_at(KIT, fl)
    rb = act(k, "BEN", 1520, fl, dict(motion_yaw=.3, face=.35, emo="shock", look=(.2, .8), reach={"r": (.22, -.7)},
                                      palms=("r",)), s)
    hx, hy = rb["hands"]["r"]
    m = m_at(KIT, fl) * 1.6
    cr = eout(seg(k.p, .02, .7))
    top = K2.open_palm(k.c, hx, hy, .04 * rb["h"], 1)
    FX.glass_bird(k.c, hx + .01 * rb["h"], top + 2, m, "cracked" if cr > 0 else "intact", cr, k.t, size=.11)
    FX.crack_flash(k.c, hx + .02 * m, top - .06 * m, m, k.u - .05)


def c06_crack_faces(k):
    """The whole table frozen: Mom's hand to her mouth, Dad still, Rosie stares at the cracked wing."""
    fl = 1060
    rpose = A.merge(idle(k, 1, "sad"), look=(.6, .2))
    bpose = dict(motion_yaw=-.9, face=-.5, emo="shock", look=(-.3, .5), reach={"l": (-.24, -.74)}, palms=("l",))
    rr, rb = _party(k, rosie_pose=rpose, ben_pose=bpose, mom_emo="shock")
    _bird_hand(k, rb, "l", m_at(KIT, fl) * 1.6, 1., "cracked")


def _two_bday(k, rpose, bpose, lab):
    """Rosie and Ben face to face in front of the birthday table (cake + balloons behind), the cracked bird in his hand."""
    fl = 1210
    s = sc_at(KIT, fl)
    for j, (bx, col) in enumerate(((1250, "ee7fb0"), (1300, "f7d77a"), (1760, "9cd3e8"), (1710, "c7b2e0"))):
        tie = KT.S.marks(KIT)["seats"]["chair_l" if bx < 1500 else "chair_r"]
        K2.balloon(k.c, bx, 640 + 30 * (j % 2), 46, col, k.t, tie=(tie[0], tie[1] - 120), seed=j)
    from lo_sets_home import cloth_table
    cloth_table(k.c, 1500, 1170, TBL[1] - TBL[0], 1160 - TBL[2])
    K2.birthday_cake(k.c, 1500, TBL[2], 1.15, k.t)
    act(k, "ROSIE", 1320, fl, rpose, s)
    rb = act(k, "BEN", 1680, fl, bpose, s)
    _bird_hand(k, rb, lab, m_at(KIT, fl) * 1.6, 1., "cracked")


def c06_rosie_hug(k):
    """Rosie, quietly: 'You don't even hug me anymore.'"""
    _two_bday(k, talk(k, 1, "sad", .3, face=.5, look=(.6, -.1)),
              dict(motion_yaw=-.9, face=-.5, emo="sad", look=(-.6, .1), reach={"l": (-.2, -.62)}, palms=("l",)), "l")


def c06_ben_cant(k):
    """Ben pulls the cracked bird back to his chest, away from her: 'I can't. I'll break you.'"""
    _two_bday(k, A.merge(idle(k, 1, "sad"), face=.5, look=(.6, -.1)),
              A.merge(talk(k, -1, "sad", .35), face=-.5, look=(-.6, 0), reach={"l": (-.12, -.62)}, palms=("l",)), "l")


# ------------------------------------------------------------------ c06_n6 / n7  the steel tent, the feather
TENT_X, TENT_G = 1675, 1130


def _tent(k, part, lamp=1.):
    return FX.steel_tent(k.c, TENT_X, TENT_G, m_at(YARDN, TENT_G), part, lamp, k.t)


def _ben_in_tent(k, over=None):
    mk = _tent(k, "back")
    s = sc_at(YARDN, TENT_G)
    p = FX.mat_pose()
    p["lean"] = .012 * math.sin(k.t * 1.4)              # slow breathing (never a frozen rig)
    if over:
        p.update(over)
    if k.shot.id.startswith("c06_n6"):
        fold = ease(seg(k.p, .55, .82)) if k.a == "c06_yard_wide" else 1.
        seated = fold >= .995
        p.update(sit=seated, motion_yaw=0., face_yaw=-.35*fold, root_y=.24*fold-.127*seated, palms=(),
                 knees={side:lerp((d*.11,-.195),(d*.255,-.125),fold) for side,d in zip("lr",(-1,1))},
                 ankles={side:lerp((d*.12,-.04),(-d*.145,-.04),fold) for side,d in zip("lr",(-1,1))},
                 reach={side:(d*.235,-.42+.22*fold) for side,d in zip("lr",(-1,1))})
    rig = act(k, "BEN", TENT_X - .13 * m_at(YARDN, TENT_G), mk["mat_y"], p, s)
    return rig, mk


def c06_yard_wide(k):
    """Night backyard: the lit kitchen window on the left, the steel-beam tent on the right; Ben ducks into it."""
    K2.window_family(k, YARDN, k.t)
    s = sc_at(YARDN, TENT_G)
    if k.p < .55:
        mk = _tent(k, "back")
        h = CA.height("BEN") * s
        x, w = walk_to(k, h, TENT_X - .13*m_at(YARDN,TENT_G), 1, .93, t_stop=k.dur * .55)
        _tent(k, "front")
        ground = lerp(TENT_G+18, mk["mat_y"], ease(seg(k.p,.34,.55)))
        act(k, "BEN", x, ground, walking(k, 1, .93, "sad"), s)
    else:
        rig, mk = _ben_in_tent(k, dict(face=-.6, look=(-.7, -.1)))
        _tent(k, "front")


def c06_tent_beams(k):
    """Closer on the tent: riveted I-beams, the little lantern, Ben sitting on the mat, knees up."""
    rig, mk = _ben_in_tent(k, dict(face=-.4, look=(-.6, .1)))
    _tent(k, "front")


def c06_window_ots(k):
    """Over Ben's shoulder from the tent mouth: through the window Mom, Dad and Rosie eat; his plate is empty."""
    K2.window_family(k, YARDN, k.t)
    rig, mk = _ben_in_tent(k, dict(face=-.8, look=(-.9, -.2)))
    _tent(k, "front")


def c06_feather(k):
    """Close: a white feather on Ben's open palm; it lifts a hair in the breeze. He doesn't close his fingers."""
    rig, mk = _ben_in_tent(k, dict(feather_hand="r", face=.1, look=(.5, .7), noblink=True, blink=0))
    hx, hy = rig["hands"]["r"]
    FX.palm_feather(k.c, hx + .024 * rig["h"], hy - .024 * rig["h"], .035 * rig["h"], m_at(YARDN, TENT_G), k.t, tremble=.35, size=.2)
    _tent(k, "front")


def c06_feather_face(k):
    """His face over the feather: eyes wet, breathing very slowly, the lantern glow on one side."""
    rig, mk = _ben_in_tent(k, dict(feather_hand="r", face=.1, look=(.4, .6), emo="cry" if k.p > .4 else "sad"))
    hx, hy = rig["hands"]["r"]
    FX.palm_feather(k.c, hx + .024 * rig["h"], hy - .024 * rig["h"], .035 * rig["h"], m_at(YARDN, TENT_G), k.t, tremble=.2, size=.2)
    _tent(k, "front")


# ------------------------------------------------------------------ c06_n8 … p2  Granny Pim's bubbles
LFL = 1130
PIM_X = 900


def _pim(k, stage, wand_up=1., talk_k=None):
    """Granny Pim on the path by the bench, bubble wand up in her right hand (cane in the left)."""
    s = sc_at(stage, LFL)
    p = dict(motion_yaw=.8, face=.4, emo="smile", look=(.6, -.2), reach={"r": (.31, lerp(-.5, -.64, wand_up))})
    if talk_k:
        p = A.merge(talk(k, 1, "smile", .4), reach=p["reach"], face=.4)
    rig = act(k, "PIM", PIM_X, LFL, p, s)
    hx, hy = rig["hands"]["r"]
    m = m_at(stage, LFL)
    ring = FX.bubble_wand(k.c, hx, hy, m, ang=-1.1, t=k.t)
    return rig, ring, m


def _field(k, ring, m, warm=0., rate=5.):
    FX.bubble_field(k.c, ring, m, k.t, rate=rate, seed=3, d=1, warm=warm, bounds=(0, 0, 2400, 1350))


def c06_lake_walk(k):
    """Morning at the lake: Ben walks down the path; far ahead Granny Pim on the bench path, bubbles rising."""
    rig, ring, m = _pim(k, LAKE)
    _field(k, ring, m)
    s = sc_at(LAKE, 1250)
    h = CA.height("BEN") * s
    x, w = walk_to(k, h, 1500, -1, .7)
    act(k, "BEN", x, 1250, walking(k, -1, .7, "sad") if w else idle(k, -1, "sad"), s)


def c06_pim_bubbles(k):
    """Granny Pim blows a long stream of bubbles from her wand; they drift over the water glittering."""
    rig, ring, m = _pim(k, LAKE)
    _field(k, ring, m, rate=7.)


def c06_pim_catch(k):
    """Granny Pim, wand up: 'Catch one. Don't pop it.' Ben enters frame right, nervous."""
    rig, ring, m = _pim(k, LAKE, talk_k=True)
    _field(k, ring, m, rate=4.)
    act(k, "BEN", 1330, LFL, A.merge(idle(k, -1, "scared"), look=(-.4, -.3)), sc_at(LAKE, LFL))


def c06_bubble_macro(k):
    """Insert: one huge soap bubble on a soft gold-blue blur; a single hair crosses the frame for scale."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "9fd3ef", "f3e2b8")
    c.set_source_surface(K2.park_blur(), 0, 0)
    c.paint_with_alpha(.46)
    for j in range(9):
        oval(c, 200 + j * 260, 300 + 400 * ((j * 7) % 3) / 2, 120, 120, "ffffff", 0, .08, out=False)
    r = 470 + 12 * math.sin(k.t * 1.3)
    FX.soap_bubble(c, 1250, 650 + 10 * math.sin(k.t), r, k.t, seed=2)


def _reach_pop(k, stage, x, pops_at, warm=0., d=-1):
    """Ben reaches for a drifting bubble; it pops before his fingers arrive (pops_at = shot progress)."""
    s = sc_at(stage, LFL)
    h = CA.height("BEN") * s
    rr = ease(seg(k.p, pops_at - .35, pops_at))
    lab = "l" if d < 0 else "r"
    rig = act(k, "BEN", x, LFL, dict(motion_yaw=d * .9, face=d * .4, emo="focused" if k.p < pops_at else "sad",
                                     look=(d * .5, -.4), reach={lab: (d * lerp(.15, .42, rr), lerp(-.5, -.82, rr))}), s)
    hx, hy = rig["hands"][lab]
    bx, by = hx + d * 70, hy - 50 - 30 * (1 - rr)
    r = 30
    if k.p < pops_at:
        FX.soap_bubble(k.c, bx, by + 8 * math.sin(k.t * 2), r, k.t, seed=7, warm=warm)
    else:
        FX.bubble_pop(k.c, bx, by, r, (k.p - pops_at) * k.dur, warm)
    return rig


def c06_first_pop(k):
    """Ben reaches for his first bubble, slow as he can — POP, before it even touches him."""
    rig, ring, m = _pim(k, LAKE)
    _field(k, ring, m, rate=3.)
    _reach_pop(k, LAKE, 1480, .62)


def c06_pops_day(k):
    """Pop after pop: Ben tries again and again, bubbles burst around his hands; Granny keeps blowing."""
    rig, ring, m = _pim(k, LAKE)
    _field(k, ring, m, rate=6.)
    ph = (k.p * 3) % 1
    _reach_pop(k, LAKE, 1300, .99 if ph > .9 else .6, d=-1) if False else _reach_cycle(k, LAKE, 1480, 3, 0.)


def _reach_cycle(k, stage, x, n, warm):
    """n reach→pop cycles across the shot."""
    s = sc_at(stage, LFL)
    ph = (k.p * n) % 1
    rr = ease(seg(ph, .1, .6))
    rig = act(k, "BEN", x, LFL, dict(motion_yaw=-.9, face=-.4, emo="focused" if ph < .6 else "sad", look=(-.5, -.4),
                                     reach={"l": (-lerp(.15, .42, rr), lerp(-.5, -.82, rr))}), s)
    hx, hy = rig["hands"]["l"]
    bx, by = hx - 70, hy - 50 - 30 * (1 - rr)
    if ph < .6:
        FX.soap_bubble(k.c, bx, by, 30, k.t, seed=int(k.p * n), warm=warm)
    else:
        FX.bubble_pop(k.c, bx, by, 30, (ph - .6) * k.dur / n, warm)


def c06_pops_dusk(k):
    """All day: the sun sinks over the lake, pop, pop, pop; Granny sits on the bench now, still blowing."""
    mk = KT.S.marks(LAKED)
    sx, sy = mk["seats"]["bench_l"]
    rig = KT.sit_at(k, "PIM", LAKED, "bench_l", d=1, over=dict(emo="smile", look=(.6, -.2), reach={"r": (.25, -.62)}))
    hx, hy = rig["hands"]["r"]
    m = m_at(LAKED, 1070)
    ring = FX.bubble_wand(k.c, hx, hy, m, ang=-1.1, t=k.t)
    FX.bubble_field(k.c, ring, m, k.t, rate=6., seed=5, warm=.7, bounds=(0, 0, 2400, 1350))
    _reach_cycle(k, LAKED, 1500, 3, .7)


def c06_bubble_100(k):
    """Sunset: Ben holds one finger up, perfectly still. Bubble one hundred drifts down toward it."""
    s = sc_at(LAKED, LFL)
    rig = act(k, "BEN", 1420, LFL, dict(motion_yaw=.2, face=.3, emo="focused", look=(.3, -.7), reach={"r": (.26, -.74)},
                                       noblink=True, blink=0), s)
    tx, ty, fr = K2.index_finger(k.c, *rig["hands"]["r"], .035 * rig["h"])
    FX.fingertip_bubble(k.c, tx, ty + fr, fr, 26, k.t, age=k.u - .3, warm=.7)


def c06_bubble_stays(k):
    """Close on the fingertip: the bubble lands, wobbles… and stays. Gold light through it. (soft hold)"""
    s = sc_at(LAKED, LFL)
    rig = act(k, "BEN", 1420, LFL, dict(motion_yaw=.2, face=.3, emo="smile" if k.p > .5 else "focused", look=(.3, -.7),
                                       reach={"r": (.26, -.74)}, noblink=True, blink=0), s)
    tx, ty, fr = K2.index_finger(k.c, *rig["hands"]["r"], .035 * rig["h"])
    FX.fingertip_bubble(k.c, tx, ty + fr, fr, 26, k.t, age=1.6 + k.u, warm=.7)


def c06_pim_strong(k):
    """Granny Pim beside him, the bubble still on his finger: 'There. Now you're strong.'"""
    s = sc_at(LAKED, LFL)
    act(k, "PIM", 1180, LFL, A.merge(talk(k, 1, "smile", .3), face=.5, look=(.6, -.3)), s)
    rig = act(k, "BEN", 1420, LFL, dict(motion_yaw=-.2, face=-.2, emo="smile", look=(-.3, -.5), reach={"r": (.26, -.74)}), s)
    tx, ty, fr = K2.index_finger(k.c, *rig["hands"]["r"], .035 * rig["h"])
    FX.fingertip_bubble(k.c, tx, ty + fr, fr, 26, k.t, age=8 + k.u, warm=.7)


# ------------------------------------------------------------------ c06_n12  the TV promo
SCREEN = KT.S.marks(SHOP)["screen"]


def _portraits(reveal_l=1.):
    def faces(c, L, R):
        with KT.no_rec():
            for (rx, ry, rw, rh), who, a in ((R, "BEN", 1.), (L, "KRUSHER", reveal_l)):
                if a <= 0:
                    continue
                c.save(); c.rectangle(rx, ry, rw, rh); c.clip()
                if a < 1:
                    c.push_group()
                h = rh * 1.88
                sc = h / CA.height(who)
                CA.draw(c, who, rx + rw / 2, ry + h * 1.06, dict(emo="confident" if who == "KRUSHER" else "neutral",
                                                                 face=.25 if who == "KRUSHER" else -.2, blink=0), 0., sc)
                if a < 1:
                    c.pop_group_to_source(); c.paint_with_alpha(a)
                c.restore()
    return faces


def _tv(k, reveal_l):
    x, y, w, h = SCREEN
    FX.tv_promo(k.c, x, y, w, h, k.t, faces=_portraits(reveal_l), live=True)


def c06_shop_walk(k):
    """Dusk, the high street: Granny Pim and Ben walk past the TV shop; on the big screen a promo starts."""
    _tv(k, 0.)
    s = sc_at(SHOP, 1200)
    h = CA.height("PIM") * s
    xp = walk_from(k, h, 790, 1, .5)
    sw = .03 * math.sin(k.t * 4)
    act(k, "PIM", xp, 1200, walking(k, 1, .5, "smile", reach={"l": (-.22 + sw, -.34), "r": (.22 + sw, -.34)}), s)
    hb = CA.height("BEN") * s
    xb = walk_from(k, hb, 520, 1, .5)
    act(k, "BEN", xb, 1210, A.merge(walking(k, 1, .5, "neutral"), look=(.5, -.4) if k.p > .6 else (.5, 0)), sc_at(SHOP, 1210))


def c06_tv_ben(k):
    """Close on the TV: Ben's face in the right slot, LOSER BEN in gold, the lower third sliding in."""
    _tv(k, 0.)


def c06_tv_krusher(k):
    """The left slot fills: KRUSHER, the biggest man you have ever seen. VS."""
    _tv(k, ease(seg(k.p, .05, .3)))


def c06_ben_sees(k):
    """Ben in front of the window, the promo light on his face; Granny's hand on his arm."""
    _tv(k, 1.)
    s = sc_at(SHOP, 1200)
    act(k, "BEN", 1250, 1200, dict(motion_yaw=0., face=-.05, emo="shock", look=(0, -.5), reach={"l": (-.16, -.4), "r": (.16, -.4)}),
        s, view="back" if False else "front")
    act(k, "PIM", 1010, 1200, A.merge(idle(k, 1, "neutral"), look=(.6, -.3)), s)


ACT = {name: fn for name, fn in globals().items() if name.startswith("c06_") and callable(fn)}
