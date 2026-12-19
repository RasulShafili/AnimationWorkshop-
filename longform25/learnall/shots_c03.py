"""c03 AT FIRST, IT'S AMAZING 1:56–3:11 — park pigeons → COPY 2 WINGS (scared of the sky), first flight into the duck
pond, second flight all afternoon; biology gecko → COPY 3 WALL, the hallway ceiling, Maya films; the boy slips off the
climbing frame → speed + wings catch; racing the 8 o'clock train (driver waves, faints); Maya's video 12K → 900K → 4M,
"COPY KID"; Kyle hates him; storm clouds — "Then it gets bigger." """
import math
import random

import la_kit as KT
from la_kit import (rect, A, I, CA, FX, MV, B, act, extra, idle, talk, walking, seg, lerp, ease, eout, play_move, mv,
                    box, oval, poly, line, label, halo, gradient, text, sit_at, walk_to, walk_from)

PK, PKN, PKD, CL, HW, TT, RS = ("park", "park+nobirds", "park:dusk", "classroom", "hallway", "train_track+notrain",
                                "school_roof:storm")
INSERTS = {"gecko_close", "views_phone", "copykid_screen"}
AIR = {"first_flight", "pond_splash", "afternoon_flight", "ceiling_walk", "boy_slips", "catch_boy", "speed_wings_in"}
WAIVE = {"FLOATING": {"ceiling_walk"}}          # upside down on the ceiling (gecko hands/feet), not standing on air

CUTS = [
    ("c03_n1", [B(PK, 900, 760, 1.05, "park_stroll", "full"),
                B(PKN, 900, 600, 1.2, "pigeons_up", "full")], [("in the park", .3)]),
    ("c03_n2", [B(PKN, 900, 760, 1.3, "copy_wings", "full"),
                B(PKN, 900, 700, 1.7, "scared_of_sky", "medium")], [("the boy", .5)]),
    ("c03_n3", [B(PKN, 760, 720, 1.1, "first_flight", "full"),
                B(PKN, 520, 760, 1.4, "pond_splash", "full")], [("it ends", .48)]),
    ("c03_n4", [B(PKD, 1200, 560, 1.15, "afternoon_flight", "full")], None),
    ("c03_n5", [B(CL, 880, 690, 1.08, "biology_class", "wide"),
                B(CL, 1200, 675, .8, "gecko_close", "close")], [("its feet", .36)]),
    ("c03_n6", [B(CL, 560, 700, 1.55, "copy_wall", "full"),
                B(CL, 760, 820, 1.7, "sticky_hands", "medium")], [("now his", .55)]),
    ("c03_n7", [B(HW, 1100, 520, .95, "ceiling_walk", "full"),
                B(HW, 1500, 760, 1.6, "maya_films", "medium")], [("maya films", .55)]),
    ("c03_y1", [B(HW, 1420, 700, 2.0, "maya_online", "medium", True)], None),
    ("c03_n8", [B(PK, 1900, 640, 1.7, "boy_slips", "full")], None),
    ("c03_n9", [B(PK, 1300, 800, .95, "speed_wings_in", "wide"),
                B(PK, 1850, 800, 1.25, "catch_boy", "full")], [("ben catches", .38)]),
    ("c03_n9b", [B(TT, 1200, 720, .85, "train_race", "wide"),
                 B(TT, 1650, 720, 1.3, "train_wave", "full"),
                 B(TT, 1720, 560, 2.1, "driver_faints", "medium")], [("he waves", .38), ("then faints", .8)]),
    ("c03_n10", [B(HW, 1200, 675, .8, "views_phone", "close"),
                 B(HW, 1200, 675, .8, "copykid_screen", "close")], [("the internet", .5)]),
    ("c03_n11", [B(HW, 1150, 740, .95, "hallway_fame", "wide"),
                 B(HW, 1700, 720, 1.8, "kyle_can", "medium")], [("hates him", .72)]),
    ("c03_n12", [B(RS, 1200, 560, .85, "storm_rolls", "wide")], None),
]

BEN_PK = 760                                   # Ben's mark in the park (by the bench)
FL = 1070


# ------------------------------------------------------------------ park / pigeons → COPY 2 (WINGS)
def pigeon(c, x, y, s, flap, d=1):
    """flying pigeon (grey body, dark wing tips), wings up/down with flap -1..1."""
    c.save(); c.translate(x, y); c.scale(d * s, s)
    oval(c, 0, 0, 34, 15, "9aa3b4", 2)
    oval(c, 30, -8, 11, 10, "7d8698", 2)
    poly(c, [(40, -8), (52, -5), (40, -3)], "e8a83a", 1)
    for side, a in ((1, flap), (-1, -flap * .6)):
        poly(c, [(-6, -4), (8, -4), (-10 - 10 * side, -4 - 46 * a), (-30, -6 - 30 * a)], "8790a3", 2)
    poly(c, [(-30, -4), (-52, -12), (-52, 6)], "7d8698", 1.5)
    c.restore()


def park_stroll(k):
    """Ben strolls past the pond, gold sneakers still glowing a little (speed)."""
    h = KT.hb(KT.sc_at(PK, FL))
    x, w = walk_to(k, h, BEN_PK, 1, .9)
    act(k, "BEN", x, FL, A.merge(walking(k, 1, .9, "happy") if w else idle(k, 1, "happy"), look=(.5, -.1)),
        KT.sc_at(PK, FL))


def pigeons_up(k):
    """The flock bursts up from the path; Ben looks up, following them."""
    c, u = k.c, k.u
    sc = KT.sc_at(PK, FL)
    rnd = random.Random(7)
    for j in range(9):
        x0, y0 = 430 + j * 104, 1080 + j * 71 % 151
        e = u + .25 + .06 * j
        pigeon(c, x0 + 200 * e * (1 + rnd.random()), y0 - 140 - 230 * e - 20 * e * e, .9 + .2 * rnd.random(),
               math.sin(k.t * 18 + j), 1 if j % 3 else -1)
    look_up = ease(seg(u, 0, .45))
    act(k, "BEN", BEN_PK, FL, A.merge(idle(k, 1, "shock" if u > .4 else "neutral"), look=(.25, -1.0 * look_up),
                                       face_roll=-.12 * look_up), sc)


def copy_wings(k):
    """COPY #2 — chime: two wings of light unfold from his back; the WINGS bar fills under SPEED."""
    tt = KT.copy_t(k, .1)
    play_move(k, mv("transform_wings", tt, BEN_PK, FL, KT.hb(KT.sc_at(PK, FL)), 1),
              pose_add={"BEN": {"motion_yaw": .3, "face_yaw": .3}})          # near-front: BOTH wings read
    for j in range(4):
        pigeon(k.c, 1300 + j * 120 + 80 * k.u, 300 - 60 * j - 40 * k.u, .8, math.sin(k.t * 18 + j))


def scared_of_sky(k):
    """Wings out, Ben hugs himself and stares up at the huge sky — scared of heights, now with wings."""
    sc = KT.sc_at(PK, FL)
    rig = act(k, "BEN", BEN_PK, FL, A.merge(A.hug_self(k.t, 1, "scared"), form="wings", blend=1,
                                             flap=.15 * math.sin(k.t * 5), look=(.2, -.95)), sc)
    KT.bars(k, rig, 2)


def first_flight(k):
    """He flaps hard, hops, wobbles one second in the air — and drops toward the pond."""
    c, u = k.c, k.u
    sc = KT.sc_at(PK, FL)
    h = KT.hb(sc)
    up = math.sin(math.pi * seg(u, .15, k.dur + .5)) ** .7          # still in the air at the cut (lands in the next)
    x = BEN_PK - 300 * ease(seg(u, .5, k.dur))
    y = FL - 1.1 * h * up
    p = A.merge(idle(k, -1, "scared"), form="wings", blend=1, flap=math.sin(k.t * 22), lean=-.2 * up + .1 * math.sin(k.t * 9),
                reach={"l": (-.3, -.75), "r": (.3, -.75)}, motion_yaw=-.25)
    p["ankles"] = {"l": (-.05, -.04 - .08 * up), "r": (.06, -.06 - .1 * up)}
    act(k, "BEN", x, y, p, sc)


def pond_splash(k):
    """SPLASH into the duck pond; three ducks turn and stare at the boy with wings sitting in the water."""
    c, u = k.c, k.u
    sc = KT.sc_at(PK, 980) * .9
    h = KT.hb(sc)
    t_hit = .3
    import la_sets_town as LT
    for x, d in ((150, 1), (760, -1), (860, -1)):
        LT.duck(c, x, 840 + (x % 3) * 8, d)
    if u < t_hit:
        e = u / t_hit
        act(k, "BEN", 430, 900 - 300 * (1 - e), A.merge(idle(k, -1, "scared"), form="wings", blend=1,
                                                        flap=math.sin(k.t * 22)), sc)
    else:
        p = MV.seated(1); p.update(emo="sad", form="wings", blend=.6, flap=0, look=(.6, .1))
        act(k, "BEN", 430, 905, p, sc)
        c.save(); I.ell(c, 297, 817, 619, 101); c.clip()                 # the pond covers him below the chest
        KT.cover_with_set(c, PK, 0, 852, 1000, 1000)
        c.restore()
        age = u - t_hit
        for r_ in range(3):                                              # rings
            rr = 60 + 160 * seg(age, .1 * r_, .8 + .1 * r_)
            oval(c, 430, 856, rr, rr * .18, "e8ffff", 3, .7 * (1 - seg(age, .1 * r_, .9 + .1 * r_)))
        if age < .9:                                                     # the splash column + drops
            col = math.sin(math.pi * seg(age, 0, .9))
            poly(c, [(370, 856), (490, 856), (460, 856 - 230 * col), (400, 856 - 260 * col)], "e8ffff", 2, .8)
            rnd = random.Random(4)
            for j in range(18):
                vx, vy = rnd.uniform(-420, 420), rnd.uniform(-700, -300)
                oval(c, 430 + vx * age, 840 + vy * age + 1400 * age * age, 10, 12, "e8ffff", 2, .9)


def afternoon_flight(k):
    """Dusk light: Ben glides in long, easy arcs over the park trees — all afternoon."""
    import shots_c01 as C1
    x = lerp(400, 2000, k.p)
    y = 560 + 90 * math.sin(k.p * math.pi * 1.5)
    play_move(k, C1.glide_move(x, y, 330, 1, math.cos(k.t * 8) * .4))
    KT.bars(k, k.rigs["BEN"], 2)


# ------------------------------------------------------------------ biology → COPY 3 (WALL)
def gecko(c, x, y, s, t, ang=-math.pi / 2):
    """green gecko climbing (head up), legs alternating."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for j, (dx, sd) in enumerate(((14, 1), (14, -1), (-14, 1), (-14, -1))):
        ph = math.sin(t * 6 + j * math.pi / 2)
        line(c, [(dx, 0), (dx + 6 * ph, sd * 16), (dx + 10 * ph, sd * 20)], "4f9a3c", 4)
        oval(c, dx + 10 * ph, sd * 21, 4, 4, "7cc55a", 1)
    oval(c, 0, 0, 24, 8, "7cc55a", 2)
    oval(c, 28, 0, 10, 7, "7cc55a", 2)
    line(c, [(-22, 0), (-38, 4 * math.sin(t * 4)), (-50, 0)], "7cc55a", 5)
    oval(c, 31, -4, 2.2, 2.2, "1d1f26", 0, 1, out=False); oval(c, 31, 4, 2.2, 2.2, "1d1f26", 0, 1, out=False)
    c.restore()


def biology_class(k):
    """Biology: the teacher points at GECKO FEET on the board; kids at desks; Ben by the tank."""
    sc = KT.sc_at(CL, 1060)
    act(k, "TEACHER", 1180, 1060, A.merge(talk(k, -1, "smile", .5), reach={"r": (-.3, -1.05)}), sc)
    for key, i in (("desk0_1", 0), ("desk0_2", 1)):
        import la_sets as LS
        sx, sy = LS.MARKS["classroom"]["seats"][key]
        fl = LS.MARKS["classroom"]["seat_floors"][key]
        h = KT.hs(CL, fl)
        p = MV.seated(1); p.update(emo="neutral", look=(-.4, -.3), seat_contact=1., reach={"l": (.14, -.42), "r": (.2, -.44)})
        MV._mq_seat(k.c, sx - .16 * h, sx + .14 * h, fl - I.SEAT_HEIGHT * h)
        I.draw_char(k.c, CA.extra(i + 11), sx + .133 * h, fl, h * (1.7 / 1.76), KT.finish(k, "X%d" % i, p), k.t)
    act(k, "BEN", 600, 1060, A.merge(idle(k, -1, "focused"), look=(-.9, -.5)), KT.sc_at(CL, 1060))
    gecko(k.c, 330, 740 - 22 * k.u, 2.4, k.t)


def gecko_close(k):
    """Insert: the gecko walks up the glass; a magnifier circle shows the millions of tiny hairs on its toes."""
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "dff1f4", "b9dfe6")
    for j in range(6):
        line(c, [(300 + j * 380, 0), (180 + j * 380, 1350)], "ffffff", 20, .25)
    poly(c, [(0, 1180), (2400, 1180), (2400, 1350), (0, 1350)], "c9a46a", 0)
    for x in (300, 700, 1900, 2200):
        line(c, [(x, 1200), (x + 40, 700), (x + 90, 600)], "5f9a4a", 14)
    gecko(c, 1000, 900 - 160 * k.p, 7.5, t)
    cx, cy, r = 1760, 520, 320
    oval(c, cx, cy, r + 18, r + 18, "2b3245", 6)
    oval(c, cx, cy, r, r, "f3fbf2", 2)
    c.save(); I.ell(c, cx, cy, r, r); c.clip()
    for i in range(46):
        for j in range(5):
            x0 = cx - r + i * 15
            y0 = cy - r * .4 + j * 70
            line(c, [(x0, y0), (x0 + 6, y0 + 40), (x0 + 12, y0 + 46)], "6aa85a", 3)
    c.restore()
    line(c, [(1240, 760), (cx - r * .9, cy + r * .5)], "2b3245", 6)
    text(c, "MILLIONS OF TINY HAIRS", cx, cy + r + 80, 52, "2b3245")


def copy_wall(k):
    """COPY #3 — Ben touches the tank glass; chime; his palms glow green, the WALL bar fills."""
    tt = KT.copy_t(k, .3)
    sc = KT.sc_at(CL, 1060)
    h = KT.hb(sc)
    x = 590
    gecko(k.c, 330, 720 - 10 * k.u, 1.7, k.t)
    kk = ease(seg(tt, 3.35, 4))
    reach = A.to_reach(x, 1060, h, (470, 720))
    p = A.merge(idle(k, -1, "focused" if tt < 4 else "shock"), reach={"r": reach}, look=(-.9, -.3), motion_yaw=-.7,
                form="wall", blend=kk)
    rig = act(k, "BEN", x, 1060, p, sc)
    KT.burst(k, rig, "wall", tt)
    KT.bars(k, rig, 3, age=tt)


def sticky_hands(k):
    """Green palms: Ben lifts his hand and the whole chair comes with it, stuck to his palm."""
    c = k.c
    sc = KT.sc_at(CL, 1100)
    lift = ease(seg(k.p, .15, .6))
    rig = act(k, "BEN", 700, 1100, A.merge(idle(k, 1, "shock" if lift > .5 else "focused"), form="wall", blend=1,
                                          reach={"l": (.3, -.45 - .35 * lift)}, look=(.6, -.2 * lift)), sc)
    hx, hy = rig["hands"]["l"]
    h = rig["h"]
    c.save(); c.translate(hx + .01 * h, hy + .01 * h); c.rotate(.25 * lift)      # the chair's backrest stuck to the palm
    box(c, -50, -20, 100, 70, "3e8f8a", 10, 3)                                   # backrest
    for dx in (-40, 34):
        line(c, [(dx, 50), (dx, 120)], "9aa3a8", 8)                              # back posts
    poly(c, [(-60, 120), (60, 120), (80, 150), (-40, 150)], "3e8f8a", 3)         # seat
    for dx in (-50, 70):
        line(c, [(dx, 150), (dx - 6, 270)], "9aa3a8", 8)
    line(c, [(-20, 150), (-28, 250)], "9aa3a8", 7); line(c, [(40, 150), (48, 250)], "9aa3a8", 7)
    c.restore()
    KT.bars(k, rig, 3)


# ------------------------------------------------------------------ hallway: the ceiling, Maya films
def ceiling_walk(k):
    """Upside-down, gecko palms and soles on the ceiling, Ben strolls to his locker; students below stare up."""
    c = k.c
    sc = KT.sc_at(HW, 1010)
    h = KT.hb(sc)
    x = walk_from(k, h, 850, 1, .7)
    for j, sx in enumerate((520, 1000)):
        extra(k, j * 2 + 20, sx, 1100, A.merge(idle(k, 1 if sx < x else -1, "shock"), look=(0, -1)), KT.sc_at(HW, 1100))
    film_up(k, 1700, 1100)
    c.save(); c.translate(0, 130); c.scale(1, -1); c.translate(0, -130)      # mirror about the ceiling line y 130
    with KT.no_rec():
        rig = CA.draw(c, "BEN", x, 130, KT.finish(k, "BEN", A.merge(walking(k, 1, .7, "happy"), form="wall", blend=1)),
                      k.t, sc)
    c.restore()


def film_up(k, x, y, emo="shock"):
    """Maya films UP at the ceiling: phone in both hands above her face (landscape), red REC dot."""
    c = k.c
    sc = KT.sc_at(HW, y)
    h = CA.height("MAYA") * sc
    ph = (x - .25 * h, y - 1.0 * h + .006 * h * math.sin(k.t * 5))    # laC QA: arms bent, not a pole
    w = .11 * h
    rl = A.to_reach(x, y, h, (ph[0] + w * .45, ph[1] + .02 * h)); ll = A.to_reach(x, y, h, (ph[0] - w * .45, ph[1] + .02 * h))
    rig = act(k, "MAYA", x, y, dict(motion_yaw=-.6, emo=emo, look=(-.5, -.9), reach={"l": ll, "r": rl}), sc)
    box(c, ph[0] - w / 2, ph[1] - .03 * h, w, .06 * h, "2a2a33", .01 * h, 2)
    if int(k.t * 2.5) % 2 == 0:
        oval(c, ph[0] + w * .3, ph[1] - .012 * h, .007 * h, .007 * h, "ff3b3b", 0, 1, out=False)
    return rig


def maya_films(k):
    """Maya at the lockers, phone up over her head, mouth open, recording Ben on the ceiling."""
    film_up(k, 1500, 1110)


def maya_online(k):
    sc = KT.sc_at(HW, 1110)
    film_up(k, 1500, 1110, "happy")


# ------------------------------------------------------------------ the boy on the climbing frame → catch
KID_X = 1960


def kid_h():
    return .62 * KT.hb(KT.sc_at(PK, FL))


def boy_slips(k):
    """A small boy on the frame's top deck leans over the rail — his foot slips; his mom by the sand gasps."""
    c, u = k.c, k.u
    h = kid_h()
    slip = ease(seg(k.p, .45, .7))
    fall = seg(k.p, .7, 1)
    p = A.merge(idle(k, -1, "happy" if slip < .3 else "scared"), lean=-.3 * slip - .4 * fall,
                reach={"l": (-.3, -.7 - .2 * slip), "r": (.3, -.8 - .2 * slip)}, elbow={"l": 1, "r": -1})
    with KT.no_rec() if fall > 0 else _null():
        act(k, "FRESHMAN", KID_X - 110 * slip - 60 * fall, 604 + h * 1.4 * fall * fall, p, .62 * KT.sc_at(PK, FL))



class _null:
    def __enter__(self): return self
    def __exit__(self, *a): return False


def speed_wings_in(k):
    """A gold streak crosses the park — wings snap open mid-stride (speed + wings)."""
    c = k.c
    h = KT.hb(KT.sc_at(PK, FL))
    m = MV.run(k.u, -300, FL, h, 1, speed=.95, sprint=True)
    x = m["cast"][0]["x"]
    m = play_move(k, m, pose_add={"BEN": {"form": "wings", "blend": seg(k.p, .3, .7)}})
    for j in range(6):
        line(c, [(x - 200 - j * 60, FL - .3 * h - j * 22), (x - 40, FL - .3 * h - j * 22)], "ffd23f", 10 - j, .7)
    import shots_c03 as _s
    _s.boy_falling(k, .3 + .35 * k.p)


def boy_falling(k, e):
    """the boy in the air (spread, scared) between the deck and the sand (e 0..1 of the fall)."""
    h = kid_h()
    with KT.no_rec():
        I.draw_char(k.c, CA.CAST["FRESHMAN"], KID_X - 60, 604 + h * (1.6 * e * e + .05),
                    h, dict(emo="scared", reach={"l": (-.35, -.85), "r": (.35, -.85)}, lean=.2 * e), k.t)


def catch_boy(k):
    """The catch: wings beating, Ben cradles the boy one metre above the sand (impact puff); the mom runs in."""
    c = k.c
    sc = KT.sc_at(PK, FL)
    h = KT.hb(sc)
    tt = .45 + k.u * .9
    play_move(k, mv("catch_kid", tt, KID_X - .31 * h, FL, h, 1))
    KT.impact(k, KID_X - 40, FL - .5 * h, h)
    mx_ = lerp(2240, 2120, ease(seg(k.p, .4, 1)))
    act(k, "GIRL_MOM", mx_, FL, A.merge(walking(k, -1, .9, "shock", run=True) if k.p < .95 else idle(k, -1, "happy"),
                                        look=(-.5, -.2)), sc)
    KT.bars(k, k.rigs["BEN"], 3)


# ------------------------------------------------------------------ the 8 o'clock train
def train_x(k, t0=0.):
    return -1100 + 900 * (k.t - t0)


def train_race(k):
    """Wide: the METRO train rushes along; a gold streak beside it on the path — Ben, keeping pace."""
    import la_sets_town as LT
    c = k.c
    sc = KT.sc_at(TT, 1070)
    h = KT.hb(sc)
    m = MV.run(k.u, 450, 1070, h, 1, speed=.55, sprint=True)
    x = m["cast"][0]["x"]
    LT.commuter(c, x - 2160)                               # the cab stays level with him: same speed
    play_move(k, m, pose_add={"BEN": {"emo": "happy"}})
    for j in range(5):
        line(c, [(x - 260 - j * 40, 1070 - .3 * h - j * 18), (x - 60, 1070 - .3 * h - j * 18)], "ffd23f", 9 - j, .7)


def driver(k, x, y, s, wave=0., faint=0.):
    """the train driver in the cab window (grey uniform, cap); waves; then slumps out of view."""
    with KT.no_rec():
        I.draw_char(k.c, CA.extra(1), x, y + faint * 150, 300 * s,
                    dict(emo="shock" if faint else "happy", face=-.6, blink=faint, motion_yaw=-.5,
                         reach={"l": (-.3, -.78 + .08 * math.sin(k.t * 14))} if wave > .5 and not faint else {}), k.t)


def train_wave(k):
    """Running alongside the cab, Ben waves at the driver; the driver waves back."""
    import la_sets_town as LT
    c = k.c
    sc = KT.sc_at(TT, 1070)
    h = KT.hb(sc)
    m = MV.run(k.u, 1050, 1070, h, 1, speed=.4, sprint=True)
    x = m["cast"][0]["x"]
    LT.commuter(c, x - 1890)                            # the train keeps pace (same speed as Ben)
    cab(k, 1, dx=x - 1890)
    play_move(k, m, pose_add={"BEN": {"emo": "happy", "reach": {"r": (.12, -1.0 + .06 * math.sin(k.t * 12))}}})


def driver_faints(k):
    """Close on the cab window: the driver's smile freezes — he faints and slides down out of the window."""
    import la_sets_town as LT
    LT.commuter(k.c, 0)
    cab(k, 1 - seg(k.p, .3, .4), ease(seg(k.p, .45, .85)))


def cab(k, wave, faint=0., dx=0.):
    """driver inside the cab window (clipped) + the glass tint over him."""
    c = k.c
    c.save(); c.rectangle(1680 + dx, 465, 221, 160); c.clip()
    rect(c, 1680 + dx, 465, 221, 160, "2b3c58")
    driver(k, 1790 + dx, 800, 1, wave=wave, faint=faint)
    rect(c, 1680 + dx, 465, 221, 160, "9fd3ff", .18)
    c.restore()


# ------------------------------------------------------------------ the video, COPY KID, Kyle
def ceiling_scene(c, box_, t):
    """tiny picture for a phone video: the hallway, Ben upside down on the ceiling."""
    vx, vy, vw, vh = box_
    KT.set_picture(c, "hallway", vx, vy, vw, vh, (300, 0, 1800, 1012))
    s = vh / 1012
    with KT.no_rec():
        c.save(); c.translate(vx + (900 + 120 * (t % 3) - 300) * s, vy + 140 * s); c.scale(1, -1)
        I.draw_char(c, CA.CAST["BEN"], 0, 0, 400 * s, I.walk(t, .7, facing=1), t)
        c.restore()


def views_phone(k):
    """Insert: Maya's video — the views counter runs 12K → 900K → 4M."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "f2e9ff", "d9e6ff")
    r = KT.phone_body(c, 1200, 690, 700, 1240, sleeve=False)
    p = k.p
    n = 12 if p < .25 else (12 + (900 - 12) * seg(p, .25, .6) if p < .6 else 900 + 3100 * seg(p, .6, .95))
    views = f"{n:.0f}K" if n < 1000 else f"{n / 1000:.1f}M".replace(".0M", "M")
    KT.video_screen(c, r, views, "CEILING BOY??", k.t, lambda cc, bx: ceiling_scene(cc, bx, k.t))


def copykid_screen(k):
    """Insert: the internet names him — COPY KID in a trending banner and the comments."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "1d2a4a", "101828")
    r = KT.phone_body(c, 1200, 690, 700, 1240, sleeve=False)
    sx, sy, sw, sh = r
    gradient(c, sx, sy, sw, sh, "f6f7fb", "e6e9f0")
    box(c, sx + 30, sy + 60, sw - 60, 120, "e0283c", 14)
    text(c, "TRENDING #1", sx + sw / 2, sy + 120, 54, "ffffff")
    pop = ease(seg(k.p, .2, .45))
    c.save(); c.translate(sx + sw / 2, sy + 330); c.scale(.6 + .4 * pop, .6 + .4 * pop)
    text(c, "COPY KID", 0, 0, 110, "1d1f26")
    c.restore()
    for j, cm in enumerate(("he copied a GECKO", "copy kid copy kid copy kid", "how is this real", "my brother can't even swim")):
        if k.p > .3 + .13 * j:
            box(c, sx + 40, sy + 470 + j * 150, sw - 80, 120, "ffffff", 16)
            text(c, cm, sx + 80, sy + 530 + j * 150, 38, "1d1f26", "l", bold=False)


def hallway_fame(k):
    """Students crowd Ben at the lockers for selfies; behind them, Kyle (grey letterman jacket) watches, jaw tight."""
    c = k.c
    sc = KT.sc_at(HW, 1100)
    act(k, "KYLE", 1830, 1110, A.merge(A.arms_crossed(-1, "angry"), look=(-.8, 0)), KT.sc_at(HW, 1110))
    KT.crowd(k, (620, 1420), 1060, KT.sc_at(HW, 1060), seed=30, phones=1.)
    act(k, "BEN", 1050, 1100, A.merge(idle(k, 1, "happy"), reach={"l": (.36, -.72 + .04 * math.sin(k.t * 6))}), sc)
    KT.crowd(k, (700, 1400), 1170, KT.sc_at(HW, 1170), seed=34, phones=1.)


def kyle_can(k):
    """Kyle watches the video on his phone; his other fist crushes a soda can — CRUNCH."""
    c = k.c
    sc = KT.sc_at(HW, 1080)
    sq = ease(seg(k.p, .35, .55))
    rig = act(k, "KYLE", 1700, 1080, A.merge(idle(k, -1, "angry"), reach={"r": (-.28, -.6), "l": (-.2, -.55)},
                                            look=(-.6, .5)), sc)
    KT.phone_held(c, rig, "l", rig["h"], "9fd3ff")
    hx, hy = rig["hands"]["r"]
    w = 30 * (1 - .15 * sq)
    hh = 58 * (1 - .55 * sq)
    poly(c, [(hx - w / 2, hy - hh), (hx + w / 2, hy - hh), (hx + w / 2 - 8 * sq, hy - hh / 2), (hx + w / 2, hy),
             (hx - w / 2, hy), (hx - w / 2 + 10 * sq, hy - hh / 2)], "d23a3a", 3)
    box(c, hx - w / 2, hy - hh - 6, w, 10, "c9ccd4", 3, 2)
    if sq > 0:
        for j in range(4):
            line(c, [(hx - w / 2, hy - hh + j * hh / 4), (hx + w / 2, hy - hh + 10 + j * hh / 4)], "8a1f1f", 4)
    KT.impact(k, hx, hy - 30, rig["h"] * .5)


def storm_rolls(k):
    """Dark clouds roll over the school roof and the town; a distant flicker."""
    c = k.c
    for j in range(7):
        x = (j * 420 - 300 + 140 * k.u) % 2900 - 300
        halo(c, x, 120 + 50 * (j % 3), 520, 200, "4a5680", .7)
        halo(c, x + 80, 200 + 40 * (j % 2), 380, 140, "2a3358", .6)


def overlay(c, shot, u, t, camera):
    if shot.action == "storm_rolls":
        KT.lightning_flash(c, u, (.6,), .6)
    if shot.action in ("train_race", "speed_wings_in"):
        KT.speed_lines(c, t, .35)


def move(cam, shot, u):
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "afternoon_flight":
        cam = dict(cam); cam["cx"] = lerp(500, 2000, p) + 60; cam["cy"] = 470 + 90 * math.sin(p * math.pi * 1.5)
    if a == "speed_wings_in":
        cam = dict(cam); cam["cx"] = lerp(700, 1600, ease(p))
    if a == "ceiling_walk":
        cam = dict(cam); cam["cx"] = lerp(1000, 1350, ease(p)); cam["cy"] = 0
    if a == "train_wave":
        v = KT.hb(KT.sc_at(TT, 1070)) * 1.27 * .4 / .46
        cam = dict(cam); cam["cx"] = 1050 + v * u - 60; cam["cy"] = 760
    if a == "train_race":
        v = KT.hb(KT.sc_at(TT, 1070)) * 1.27 * .55 / .46
        cam = dict(cam); cam["z"] = 1.15; cam["cx"] = 450 + v * u + 150; cam["cy"] = 745
    return cam


ACT = dict(park_stroll=park_stroll, pigeons_up=pigeons_up, copy_wings=copy_wings, scared_of_sky=scared_of_sky,
           first_flight=first_flight, pond_splash=pond_splash, afternoon_flight=afternoon_flight,
           biology_class=biology_class, gecko_close=gecko_close, copy_wall=copy_wall, sticky_hands=sticky_hands,
           ceiling_walk=ceiling_walk, maya_films=maya_films, maya_online=maya_online, boy_slips=boy_slips,
           speed_wings_in=speed_wings_in, catch_boy=catch_boy, train_race=train_race, train_wave=train_wave,
           driver_faints=driver_faints, views_phone=views_phone, copykid_screen=copykid_screen,
           hallway_fame=hallway_fame, kyle_can=kyle_can, storm_rolls=storm_rolls)
