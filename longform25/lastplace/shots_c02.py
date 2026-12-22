"""Chapter 2, the same race twice (0:41-2:02). Rules and helpers: KIT.md, shots_c01.py. World time = f.wt, Ben's time = s.u."""
import math
from contextlib import contextmanager
from functools import lru_cache

import lp_kit as q
from lp_kit import LP, M, Cast as K, Acting as A, Objects as OB, Effects as FX, Frame, cut, frame
import la_fx_extra as XF
import lp_crowd as CR
import lp_sets_track as T
from cast import IDS, wardrobe as dress

TR, ST = "track:day", "track:day+start"
PAIR = ("BEN", (900, 1056)), ("ROSIE", (1290, 1056))
DUSK = "track:dusk"
TABLE = (590, 760, 2.0)
BANG, SNAP_ = 2.2, 3.28

CUTS = [
    ("c02_n1", [cut(TR, "c02_seven_finish", (1330, 730, 1.0), "wide"),
                cut(TR, "c02_ben_and_ant", (1740, 940, 1.9), "full")], [("you finish", .6)]),
    ("c02_c1", [cut(TR, "c02_coach_talks", (1460, 892, 1.88), "medium", dlg=True)]),
    ("c02_o1", [cut(TR, "c02_omar_talks", (1940, 815, 1.68), "full", dlg=True)]),
    ("c02_n2", [cut(TR, "c02_everybody_laughs", (930, 660, 1.3), "wide"),
                cut(TR, "c02_shoes_smoke", (1960, 1035, 1.72), "full")], [("nobody asks", .42)]),
    ("c02_n3", [cut(ST, "c02_gun_and_stop", (1090, 790, 1.15), "wide"),
                cut("track:stop+start", "c02_pokes_smoke", (1660, 820, 2.0), "full")], [("stopped", .68)]),
    ("c02_n4", [cut("aerial:stop", "c02_line_out", (1200, 675, .85), "wide"),
                cut("street:stop", "c02_tram", (1250, 690, .92), "wide"),
                cut("street:stop", "c02_lifts_boy", (1510, 718, 1.94), "full"),
                cut("street:stop", "c02_fixes_hat", (1800, 800, 2.5), "full")], [("a tram", .2), ("you moved", .63), ("you fixed", .8)]),
    ("c02_n5", [cut("aerial:stop", "c02_line_back", (1200, 675, .85), "wide"),
                cut(ST, "c02_second_step", (1050, 790, 1.04), "wide"),
                cut("track:day+down", "c02_far_tape", (1290, 740, 1.12), "medium")], [("the others", .33), ("you had", .6)]),
    ("c02_n6", [cut("cafeteria:day", "c02_only_omar", TABLE, "medium"),
                cut("cafeteria:day", "c02_blink", (570, 790, 2.4), "medium")], [("he blinked", .36)]),
    ("c02_n7", [cut(TR, "c02_omar_marches", (1030, 953, 2.04), "full"),
                cut("track:day+bench", "c02_kit_items", (1290, 725, 2.5), "medium"),
                cut(TR, "c02_banana_up", (960, 640, 2.25), "wide")], [("plasters", .3), ("when he", .68)]),
    ("c02_n9", [cut(TR, "c02_rosie_wins", (1620, 790, 1.35), "wide"),
                cut("hall:day", "c02_memory_medal", (1120, 830, 2.4), "full"),
                cut(TR, "c02_medal_insert", (1010, 890, 2.45), "full")], [("when she", .3), ("for my", .64)]),
    ("c02_r1", [cut(DUSK, "c02_rosie_talks", (1120, 780, 1.49), "full", dlg=True)]),
    ("c02_b1", [cut(DUSK, "c02_ben_talks", (805, 832, 2.55), "medium", dlg=True)]),
    ("c02_r2", [cut(DUSK, "c02_rosie_talks_last", (1425, 840, 2.42), "medium", dlg=True)]),
    ("c02_n10", [cut("hall:night", "c02_dad_leaves", (1200, 720, 1.3), "wide"),
                 cut("hall:night", "c02_mom_window", (1800, 700, 1.75), "medium"),
                 cut("hall:night", "c02_dad_home", (965, 660, 1.35), "wide")], [("when he's", .28), ("until he's", .55)]),
]
# QA limits, each looked at (HANDS_LOW: one frame on the way to his knees): the lanes go on past the walk zone of the set; he runs in from the edge
AIR, WAIVE = set(), {"FEET_OFF_FLOOR": {"c02_seven_finish", "c02_omar_talks", "c02_shoes_smoke", "c02_tram", "c02_second_step"}, "HEAD_EDGE": {"c02_omar_talks", "c02_tram", "c02_second_step"},
         "SLIDE_NO_STEPS": {"c02_lifts_boy"}, "CUT_LEVEL": {"c02_fixes_hat"},      # the carry has its own gait; close shot, the feet are below the picture
         "LOOKALIKE": {"c02_everybody_laughs", "c02_gun_and_stop", "c02_pokes_smoke", "c02_second_step"},
         "TEXT_OUT": {"c02_omar_marches", "c02_kit_items"},                      # the kit's label is inside its panel at full size
         "FACE_COVER": {"c02_second_step"},                                       # the boy of lane 7 passes BEHIND the coach
         "CUT_SIDE": {"c02_lifts_boy"},                                           # the tram is on the left in both shots; only the redrawn driver is counted wrong
         "EXTRA_TWICE": {"c02_tram"},                                              # one driver on the frames; he is counted again when the tram plate is redrawn (POP too)
         "BUBBLE_FLIP": {"c02_omar_talks"},                                       # the bubble stays above his head while he takes his last step
         "ON_PROP": {"c02_dad_leaves"}, "POP": {"c02_dad_leaves", "c02_tram"},                # he stands beside the stairs; he goes out of sight behind the right door post
         "HANDS_LOW": {"c02_second_step"}}    # shoes_smoke: he sits on the grass; tram: the driver stands in the tram; the boy of lane 4 is dark red like the coach, but the coach is a big man in a red cap
NEW_TIME = {"c02_n1_01", "c02_n1_02", "c02_n3_01", "c02_n5_02", "c02_n7_01", "c02_n7_03", "c02_n9_01", "c02_n9_03", "c02_r1_01", "c02_n10_01", "c02_n10_03"}
TRAVEL = {"c02_n1_02": (120, 0, 1.0), "c02_n4_03": (277, 155, .87), "c02_n5_03": (10, 25, 1.0), "c02_n7_01": (160, 0, 1.0), "c02_n4_02": (60, 20, 1.12),
          "c02_n9_01": (120, 0, 1.0), "c02_n6_02": (30, 0, 1.12)}


def ease(u):
    u = min(1., max(0., u)); return u * u * (3 - 2 * u)


def move(k, shot, u):
    q_ = TRAVEL.get(shot.id)
    if q_:
        w = ease(u / shot.duration)
        k = dict(k, cx=k["cx"] + q_[0] * w, cy=k["cy"] + q_[1] * w, z=k["z"] * (1 + (q_[2] - 1) * w))
    return k


@lru_cache(None)
def stand_people(mood):
    return CR.Seated(TR, T.stand_spots(), mood, 1)


def runner(f, name, x0, x1, y, t0, gait="run", stand="idle", first=None, world=True, over=None, **kw):
    """A.Walk with the film's clothes: stands, runs, stands; world=False: he keeps his own time while the world stands"""
    p = LP.on_floor(f.key, 0, y)
    w = A.Walk(IDS.get(name, name), x0, x1, p["scale"], t0, gait, stand, first)
    t = f.wt if world else f.s.u

    def paint(c):
        x, pose, moving = w.at(t)
        mv = gait if moving else (first or stand) if t <= t0 else stand
        r = f.s.rigs[name] = q.actor(c, name, mv, x, y, t, w.d, p["scale"], f.lid, p=pose, over=f.s._face(name, over),
                                     heat=name == "BEN" and moving and gait in ("run", "sprint"), **kw)
        return r
    return w, paint


# ------------------------------------------------------------------ c02_n1 the race
def sock(c, r, side, d, col="fff3dc", stripe="d4483f", flap=0.):
    """a striped sock instead of the shoe of one foot (same as shots_c01)"""
    u, v = r["ankles"][side]; h = r["h"]
    q.poly(c, [(u - .030 * h, v - .055 * h), (u + .026 * h, v - .055 * h), (u + d * .030 * h, v + .002 * h), (u + d * .10 * h, v + .006 * h),
               (u + d * .125 * h, v + (.020 + flap) * h), (u + d * .10 * h, v + (.046 + flap * .5) * h), (u - d * .034 * h, v + .046 * h)], col, max(1.5, .008 * h))
    q.line(c, [(u - .028 * h, v - .035 * h), (u + .026 * h, v - .035 * h)], stripe, .016 * h)
    q.line(c, [(u + d * .052 * h, v + .006 * h), (u + d * .044 * h, v + .036 * h)], stripe, .014 * h)


def c02_seven_finish(s):
    """seven of them over the line in a bunch; the last one has lost a shoe"""
    with Frame(s, extra=dict(bunting=0)) as f:
        f.crowd(stand_people("cheer"))
        for i, tc in zip(range(1, 8), (2.3, 2.65, 2.1, 2.45, 2.2, 2.85, 3.2)):
            x0, y = LP.pt(TR, 0, T.lane_z(i)); m = LP.cam(TR).pz(T.lane_z(i))
            who = f"LANE{i}"; H = K.height(IDS[who], m / K.PPM)
            t = s.u + i * .21
            dx = H * (M.pose("sprint", t, 1, IDS[who])["travel"] - M.pose("sprint", tc + i * .21, 1, IDS[who])["travel"])
            x = LP.pt(TR, T.FX, T.lane_z(i))[0] + dx

            def go(c, who=who, x=x, y=y, m=m, t=t, i=i, tc=tc):
                r = s.rigs[who] = q.actor(c, who, "sprint", x, y, t, 1, m / K.PPM, "c02_n1", over=dict(emo="happy" if s.u > tc else "focused"), wear=dict(shoes="35363f") if i == 7 else None)
                if i == 7:
                    sock(c, r, "r", 1, flap=.02 * math.sin(s.u * 30))
            f.still.append((y, go))


def ant(c, x, y, t, m=1.):
    """an ant in a hurry, side view, about 40 px long"""
    for i, u in enumerate((-9, 0, 9)):
        for k in (0, math.pi):
            a = 5 * math.sin(t * 26 + i * 2 + k)
            q.line(c, [(x + u * m, y - 9 * m), (x + (u + a * .6) * m, y - 14 * m if k else y - 7 * m), (x + (u + a) * m, y)], "3a2430", 2.2 * m)
    for u, r in ((-14, 9), (0, 6), (13, 7.5)):
        q.oval(c, x + u * m, y - 11 * m, r * m, r * .8 * m, "2c192c", 1.6)
    q.oval(c, x + 16 * m, y - 13 * m, 2.2 * m, 2.6 * m, "ffffff", .8)
    for b in (4, 9):
        q.line(c, [(x + 15 * m, y - 17 * m), (x + (18 + b) * m, y - (25 - b * .4) * m)], "3a2430", 1.8 * m)


def c02_ben_and_ant(s):
    """seventy seconds: he walks, and an ant is faster"""
    with low_track(s, 235, ("bored", "bored", "watch", "film"), finish=True) as f:
        f.on("BEN", "tired_walk", (1560, 1056), path=True, state=dict(shoes="smoking"), over=dict(emo="worried"))
        f.still.append((1080, lambda c: ant(c, 1440 + 257 * s.u, 1086, s.u, 1.46)))


# ------------------------------------------------------------------ coach and Omar
COACH_X = 1420


def stopwatch(c, r, side, m):
    x, y = r["hands"][side]
    q.line(c, [(x, y), (x - .02 * m, y - .06 * m)], q.INK, .03 * m)
    q.oval(c, x, y - .125 * m, .085 * m, .085 * m, "e8c24a", 2.4); q.oval(c, x, y - .125 * m, .066 * m, .066 * m, "fffdf4", 1.4)
    q.rect(c, x - .015 * m, y - .232 * m, .03 * m, .026 * m, "e8c24a")
    q.label(c, "70", x, y - .098 * m, .075 * m, "b33443")


def coach(f, mv="talk", d=1, **kw):
    p = LP.on_floor(f.key, COACH_X, 1198); m = p["scale"] * K.PPM

    def paint(c):
        def hold(pose):
            H = K.height("COACH", p["scale"])
            e = f.s._face("COACH", kw.get("over"))(pose)
            tmp = A.touch(dict(pose, **e), "COACH", COACH_X, 1198, p["scale"], **{M.lead(d)[0]: (COACH_X + d * .30 * H, 1198 - .56 * H)})
            return dict(e, reach=tmp["reach"])
        r = f.s.rigs["COACH"] = q.actor(c, "COACH", mv, COACH_X, 1198, f.wt, d, p["scale"], f.lid, over=hold)
        stopwatch(c, r, M.lead(d)[0], m)
    f.still.append((1198, paint))


@contextmanager
def low_track(s, drop, mood="watch", finish=False):
    """Lower the horizon behind the near lane. Keep rigs, grips and bubble anchors in camera coordinates."""
    # Match the slope of the finish line when the foreground feet touch it.
    dx = drop * T.FX / 3 if finish else 0
    def foreground(draw):
        def paint(c):
            c.save()
            c.translate(-dx, -drop)
            draw(c)
            c.restore()
        return paint

    s.c.save()
    try:
        s.c.translate(dx, drop)
        with Frame(s) as f:
            if mood:
                f.crowd(stand_people(mood))
            else:
                # The race is over. Keep the same pupils on their way out across cuts.
                phase = (s.shot.start - 3177) / 30
                for who, x, y, d in (("LANE2", 700, 645, -1), ("LANE5", 1030, 655, -1), ("LANE4", 1090, 644, 1), ("LANE3", 1400, 652, -1)):
                    scale = LP.on_floor(TR, x, y)["scale"]
                    dist = K.height(IDS[who], scale) * M.pose("walk", phase, d, IDS[who])["travel"]
                    f.on(who, "walk", (x + dist, y), d, path=True, phase=phase)
            first = len(f.still)
            if finish:
                def verge(c):
                    c.save()
                    # Compress the eight lanes in depth while keeping lane 8
                    # under Ben, and match the two ends of the finish stripe.
                    far, near = 662, 1056
                    c.rectangle(0, far + drop, 2400, near - far - drop)
                    c.clip()
                    c.translate(dx, far + drop)
                    c.transform(q.cairo.Matrix(1, 0, -dx/(near-far), 1-drop/(near-far), 0, 0))
                    c.translate(0, -far)
                    q._scene(s.stage).blit(c, "mid", False)
                    c.restore()
                    c.save()
                    c.rectangle(0, near, 2400, 1350-near)
                    c.clip()
                    for layer in ("mid", "near"):
                        q._scene(s.stage).blit(c, layer, False)
                    c.restore()
                f.still.append((980, verge))
            yield f
            f.still[first:] = [(y, foreground(fn)) for y, fn in f.still[first:]]
            f.movers[:] = [(y, foreground(fn)) for y, fn in f.movers]
    finally:
        s.c.restore()


def c02_coach_talks(s):
    with low_track(s, 425) as f:
        coach(f, "talk", 1, over=dict(emo="shock" if s.u < .5 else "worried"))


def c02_omar_talks(s):
    """Omar runs in with a towel and shouts over Ben's back at the stand"""
    with low_track(s, 235, finish=True) as f:
        f.on("BEN", "pant", (1960, 1056), -1, state=dict(shoes="smoking"))
        w, omar = runner(f, "OMAR", 2560, 2250, 1070, -.62, "run", "shout", over=dict(emo="worried"))

        def paint(c):
            r = omar(c); h = r["h"]; x, y = r["hands"][M.lead(-1)[1]]
            sw = 10 * math.sin(s.u * 6)
            q.poly(c, [(x - .05 * h, y - .02 * h), (x + .05 * h, y - .02 * h), (x + .075 * h + sw, y + .27 * h), (x - .06 * h + sw, y + .25 * h)], "fff6e4", 2)
            q.line(c, [(x - .052 * h + sw * .8, y + .21 * h), (x + .068 * h + sw * .8, y + .225 * h)], "e2646a", .016 * h)
            q.oval(c, x, y, .036 * h, .034 * h, "a8714c", 2)
        f.still.append((1070, paint))


# ------------------------------------------------------------------ c02_n2
@lru_cache(None)
def laughers():
    spots = [dict(zip("xy", LP.pt(TR, x, z)), xm=x, z=z, m=LP.cam(TR).pz(z), d=1) for x, z in ((-3.6, 9.4), (-2.75, 8.8), (-1.9, 9.5), (-1.05, 8.9), (-.1, 9.5))]
    return CR.Crowd(TR, spots, [("laugh_at", .1), ("laugh", .4), ("whisper", .3), ("laugh_at", .7), ("laugh", .0)], 21, people=["X501:teen:m", "X512:teen:f", "X503:teen:m", "X514:teen:f", "X505:teen:m"])


def c02_everybody_laughs(s):
    with Frame(s) as f:
        f.crowd(stand_people("laugh"))
        f.crowd(laughers())
        coach(f, "shake_head", 1, over=dict(look=(.5, .5)))


def c02_shoes_smoke(s):
    """the shoes that nobody asks about: two boys walk by, eyes on the phone"""
    with low_track(s, 313, "laugh", finish=True) as f:
        sc = LP.on_floor(TR, 0, 1200)["scale"]
        f.on("BEN", "sit_floor", dict(x=2060, floor=1262, scale=sc * 1.25), -1, state=dict(shoes="smoking"), over=dict(emo="worried"))
        def wisps(c):
            for i, (x, y) in enumerate(s.rigs["BEN"]["ankles"].values()):
                FX.smoke_column(c, x, y, s.u*1.7, 118 + 22*i, width=.112, drift=-.37 - .18*i + .13*math.sin(s.u*4+i), dark=.18, seed=i)
        f.movers.append((1263, wisps))
        f.on("LANE2", "walk", dict(x=2290, floor=1185, scale=sc), -1, path=True, over=dict(emo="happy", look=(-.7, -.4)))
        f.on("LANE5", "walk", dict(x=2470, floor=1178, scale=sc), -1, path=True, phase=.6, over=dict(emo="happy", mouth=.4, look=(-.8, -.2)))


# ------------------------------------------------------------------ c02_n3 / n5: the start
GUN = (1730, 1207)
LAG = (0, .10, .02, .16, .05, .12, .0, .08)


def boys_from_blocks(f, wt):
    """seven boys, seconds of world time since the start of c02_n3_01"""
    for i in range(1, 8):
        p = LP.at(ST, f"lane{i}"); who = IDS[f"LANE{i}"]
        w = A.Walk(who, p["x"] - 40, p["x"] + 2600, p["scale"], BANG + .06 + LAG[i], "sprint", "idle", "start_block")

        def go(c, i=i, w=w, p=p):
            x, pose, moving = w.at(wt)
            f.s.rigs[f"LANE{i}"] = q.actor(c, f"LANE{i}", "sprint" if moving else "start_block", x, p["floor"], wt, 1, p["scale"], f.lid, p=pose)
        f.still.append((p["floor"], go))


def gunsmoke(c, x, y, t, poke=0., m=250.):
    """cotton ball over the starting pistol: t = world seconds since the bang; poke 0..1 = the dent Ben's finger pushes into it"""
    if t < 0:
        return
    k = 1 - math.exp(-t * 5.5); y -= 26 * k * min(1., t)
    balls = [(0, -.02, .15), (-.15, -.06, .11), (.15, -.05, .12), (-.08, -.17, .12), (.09, -.18, .12), (-.02, .08, .10), (.12, .06, .09)]
    for dw, col in ((3., q.INK), (0, "f4efe6")):
        for a, b, r in balls:
            u, v = x + a * m * k, y + b * m * k; R = r * m * k + dw
            c.new_path(); c.arc(u, v, max(.1, R), 0, math.tau); c.set_source_rgb(*q.I.C(col)); c.fill()
    for a, b, r in balls[3:5]:
        q.oval(c, x + (a - .02) * m * k, y + (b - .02) * m * k, r * .5 * m * k, r * .4 * m * k, "ffffff", 0, .8, out=False)
    if t < .09:
        q.R.star(c, x, y + 20, 46, "ffd75a", 2)
    if poke > 0:
        u, v = x - .27 * m + .09 * m * poke, y + .02 * m
        for r, col in ((.075, q.INK), (.066, "cfc6cc"), (.045, "b8aeb8")):
            q.oval(c, u, v, r * m * (.5 + .5 * poke), r * .85 * m * (.5 + .5 * poke), col, 0, out=False)


def starter(f, wt, poke=0.):
    """the coach with the cap pistol, arm up over the grass; returns the place of the smoke"""
    p = LP.on_floor(ST, *GUN); H = K.height("COACH", p["scale"])
    tip = (GUN[0] - .24 * H, GUN[1] - .80 * H)
    smoke = (tip[0] - 6, tip[1] - 78)

    def paint(c):
        pose = M.pose("idle", wt, -1, "COACH")
        a = M.lead(-1)[0]
        kick = .02 * H * math.exp(-max(0., wt - BANG) * 9) if wt > BANG else 0
        pose = A.touch(pose, "COACH", GUN[0], GUN[1], p["scale"], **{a: (tip[0], tip[1] + kick)})
        r = f.s.rigs["COACH"] = q.actor(c, "COACH", "idle", GUN[0], GUN[1], wt, -1, p["scale"], f.lid, p=pose, over=dict(emo="focused", mouth=.5 if wt < BANG - .3 else 0))
        x, y = r["hands"][a]
        q.poly(c, [(x - 9, y + 6), (x + 9, y + 6), (x + 7, y - 26), (x + 4, y - 46), (x - 7, y - 46), (x - 7, y - 26)], "e2646a", 2)
        q.rect(c, x - 8, y - 56, 13, 12, "ffcf40")
        q.oval(c, x, y, .030 * H, .028 * H, "8d5a3c", 2)
        gunsmoke(c, *smoke, wt - BANG, poke)
    f.still.append((GUN[1], paint))
    return smoke


def c02_gun_and_stop(s):
    with Frame(s, LP.Clock([(SNAP_, None)]), snap_at=(760, 900)) as f:
        boys_from_blocks(f, f.wt)
        starter(f, f.wt)
        w, ben = runner(f, "BEN", 440, 3000, 1056, BANG + .06, "sprint", "idle", "start_block", world=False)
        f.movers.append((1056, ben))


def c02_pokes_smoke(s):
    """he jogs round the hanging gun smoke and pushes a dent into it with one finger"""
    with Frame(s) as f:
        boys_from_blocks(f, SNAP_)
        pk = ease((s.u - .45) / .35)
        smoke = starter(f, SNAP_, pk)
        fl = 1045; p = LP.on_floor(ST, 0, fl); x0 = smoke[0] - 112
        aim = (smoke[0] - 74 + 22 * pk - 40 * (1 - ease(s.u / .45)), smoke[1] + 6)
        a = M.lead(1)[0]

        def over(pose):
            return dict(reach=A.touch(pose, "BEN", x0, fl, p["scale"], **{a: aim})["reach"], emo="happy" if pk > .5 else "focused", look=(.7, -.5))
        f.on("BEN", "jog", (x0, fl), 1, over=over)


# ------------------------------------------------------------------ c02_n4
ROUTE = [(70, 1110), (430, 1110), (430, 690), (1640, 690), (1640, 265), (2290, 265)]


def route_line(c, pts, t, dur, a=1., wob=0., head=True):
    """his way through the streets, seen from above: straight streets, round corners, a bright head"""
    fine = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(2, int(math.dist((x0, y0), (x1, y1)) / 12))
        fine += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n)]
    fine.append(pts[-1])
    fine = [(x + wob * 11 * math.sin(i * .33), y + wob * 11 * math.sin(i * .27 + 1)) for i, (x, y) in enumerate(fine)]
    n = max(2, int(len(fine) * min(1., t / dur)))
    q.line(c, fine[:n], "ffffff", 26, .75 * a); q.line(c, fine[:n], "2879dc", 15, a)
    if head:
        x, y = fine[n - 1]
        q.oval(c, x, y, 30, 30, "ffffff", 0, .6, out=False)
        q.oval(c, x, y, 17, 17, "2879dc", 3)


def c02_line_out(s):
    with Frame(s) as f:
        f.movers.append((1340, lambda c: route_line(c, ROUTE, s.u + .1, 1.35)))


BOYP = dict(x=1262, floor=838)


def cap(c, r, d, tilt, col="ffba37"):
    """the boy's cap, own drawing because it moves: tilt in rad, 0 = straight"""
    u, v, z = r["head"]
    c.save(); c.translate(u, v - .52 * z); c.rotate(tilt); c.translate(-u, -v + .52 * z)
    c.translate(0, -.10 * z * min(1., abs(tilt) * 2))
    c.new_path(); c.move_to(u - 1.02 * z, v - .50 * z); c.curve_to(u - 1.05 * z, v - 1.42 * z, u + 1.05 * z, v - 1.42 * z, u + 1.02 * z, v - .50 * z); c.close_path()
    c.set_source_rgb(*q.I.C(col)); c.fill_preserve(); c.set_source_rgb(*q.I.C(q.INK)); c.set_line_width(max(1.6, .06 * z)); c.stroke()
    q.poly(c, [(u + d * .2 * z, v - .66 * z), (u + d * 1.35 * z, v - .58 * z), (u + d * 1.62 * z, v - .42 * z), (u + d * .2 * z, v - .46 * z)], q.dk(col, .16), max(1.4, .05 * z))
    q.oval(c, u, v - 1.20 * z, .09 * z, .07 * z, q.dk(col, .2), 1.4)
    q.line(c, [(u, v - 1.18 * z), (u, v - .68 * z)], q.dk(col, .2), max(1.2, .035 * z))
    c.restore()


BOY_WEAR = dict(hat=None)


def boy_pose(d=1):
    p = M.pose("idle", .3, d, IDS["BOY"])
    p["reach"] = {**(p.get("reach") or M._hands_side(d)), M.lead(d)[0]: (d * .20, -.60)}
    p.update(emo="smile", look=(.4 * d, -.5))
    return p


def boy(f, x, floor, scale, d=1, tilt=-.32, balloon=True, layer=None):
    def paint(c):
        r = f.s.rigs["BOY"] = q.actor(c, "BOY", "idle", x, floor, .3, d, scale, f.lid, p=boy_pose(d), wear=BOY_WEAR)
        cap(c, r, d, tilt)
        if balloon:
            hx, hy = r["hands"][M.lead(d)[0]]; OB.balloon(c, hx, hy, K.PPM * scale * 1.5, col="e0463c")
    f.still.append((layer or floor, paint))


def c02_tram(s):
    """the tram cannot stop, the boy looks at his balloon, Ben comes running from the right"""
    with Frame(s) as f:
        boy(f, BOYP["x"], BOYP["floor"], LP.on_floor(f.key, 0, BOYP["floor"])["scale"])
        w, ben = runner(f, "BEN", 2560, 1140, 830, .48, "run", "jog", world=False, over=dict(emo="shock") if s.u > 2 else None)
        f.movers.append((830, ben))

        def sparks(c):
            for i in range(9):
                a = 3.5 + .13 * i; d = 40 + 23 * (i % 4)
                x, y = (921, 802) if i % 2 else (779, 802)
                q.line(c, [(x + d * math.cos(a), y + d * .5 * math.sin(a)), (x + (d + 26) * math.cos(a), y + (d + 26) * .5 * math.sin(a))], "ffd98a", 4)
        f.still.append((812, sparks))


def c02_lifts_boy(s):
    """under the arms, stiff as he is, and away to the pavement"""
    with Frame(s) as f:
        drop = 1.03
        progress = min(1., s.u / drop)
        floor = BOYP["floor"] + (1080 - BOYP["floor"]) * progress
        scale = LP.on_floor(f.key, 1300, floor)["scale"]
        if s.u >= drop:
            # Run behind him to the other side, then turn in place for the cap.
            boy(f, 1735, 1080, scale, layer=1100)
            w, ben = runner(f, "BEN", 1590, 1968, 1075, drop, "run", "jog", world=False)
            if s.u < w.t1:
                f.movers.append((1075, ben))
            else:
                f.on("BEN", "jog", (1968,1086), -1, phase=-1.6)
            return

        def paint(c):
            # Cancel the pair's horizontal travel, then project the diagonal path.
            travel = M.run(s.u, 1, "BEN", speed=.8)["travel"] * K.height("BEN", scale)
            x = BOYP["x"] + (1735 - BOYP["x"]) * progress * (.78 + .22*progress)
            origin = x - travel - .20 * K.PPM * scale
            lift = .28 * ease(progress/.22) * ease((1-progress)/.22)
            r = A.pair(c, "carry_under", origin, floor, s.u, 1, scale, who=("BEN", IDS["BOY"]),
                       gait="run", stiff=True, pose2=boy_pose(1), lift=lift, wear={IDS["BOY"]: dict(BOY_WEAR)})
            b = s.rigs["BEN"] = r["BEN"]; k = s.rigs["BOY"] = r[IDS["BOY"]]

            def extras(c):
                cap(c, k, 1, -.32)
                hx, hy = k["hands"][M.lead(1)[0]]; OB.balloon(c, hx, hy, K.PPM * scale * 1.5, col="e0463c")
            q.Moves.frozen(c, extras)
            for j, (u, v) in enumerate(b["ankles"].values()):
                FX.hot_soles(c, u, v, s.u, .112 * b["h"], d=1, seed=j)
        f.movers.append((floor, paint))


def c02_fixes_hat(s):
    """on the pavement: one push with a finger, the hat sits straight"""
    with Frame(s) as f:
        floor = 1080; p = LP.on_floor(f.key, 1760, floor); k = ease((s.u - .45) / .4)
        boy(f, 1735, floor, p["scale"], 1, -.32 * (1 - k), balloon=True)
        a = M.lead(-1)[0]; x0 = 1968
        aim = (1812 - 4 * k + 20 * (1 - ease(s.u / .4)), 706 + 10 * k)

        def over(pose):
            return dict(reach=A.touch(pose, "BEN", x0, floor + 6, p["scale"], **{a: aim})["reach"], emo="happy" if k > .6 else "smile", look=(-.7, .3))
        f.on("BEN", "jog", (x0, floor + 6), -1, over=over)


# ------------------------------------------------------------------ c02_n5
def c02_line_back(s):
    with Frame(s) as f:
        f.movers.append((1340, lambda c: (route_line(c, ROUTE, 9, 1, .28, head=False), route_line(c, ROUTE[::-1], s.u + .1, 2.7, wob=1.))))


def c02_second_step(s):
    """seven boys hang in their second step; he comes back behind his block, bends over, and it goes on"""
    go = 1.3
    with Frame(s, LP.Clock([(-1, go)]), snap_at=(440, 950)) as f:
        boys_from_blocks(f, SNAP_ + f.wt)
        starter(f, SNAP_ + f.wt)
        p = LP.on_floor(ST, 0, 1056); v = 1.84 * K.height("BEN", p["scale"])
        w, ben = runner(f, "BEN", 455 - v * go, 455, 1056, 0., "run", "pant", world=False, state=dict(shoes="smoking"))
        f.movers.append((1056, ben))


def rear_stride(p):
    """Project the sprint along the lane. Heel lift and contact come from the running cycle."""
    feet, knees, hands, elbows = {}, {}, {}, {}
    for lab, side in (("l", -1), ("r", 1)):
        fore, height = p["ankles"][lab]
        feet[lab] = (side * .058 + .042 * fore, height)
        knees[lab] = (side * .062, -.194 + .42 * height)
        elbows[lab] = (side * (.20 - .13 * fore), -.415 + .23 * fore)
        hands[lab] = (side * (.165 - .14 * fore), -.48 - .42 * fore)
    return dict(motion_yaw=0., face_yaw=0., lean=.035 * math.sin(p["travel"] * 4),
                face_roll=0., ankles=feet, knees=knees, foot_roll={}, reach=hands, elbows=elbows)


def c02_far_tape(s):
    """The tape is very far away. Ben buckles as the other runners shrink."""
    with Frame(s) as f:
        for i in range(1, 8):
            z = 9.5 + (0, .8, 1.15, .7, 1.7, .95, 2.1, 1.2)[i] + 4.2 * s.u; xm = (i - 8) * T.LANE
            x, y = LP.pt(f.key, xm, z); who = f"LANE{i}"
            f.on(who, "sprint", dict(x=x, floor=y, scale=LP.cam(f.key).pz(z) / K.PPM),
                 phase=i * .13, wear=dict(view="back"), over=rear_stride)
        sag = ease((s.u - 2.05) / .5)
        def exhausted(p):
            dy = p["root_y"] + .043 * sag + .005 * math.sin(s.u * 31) * sag
            return dict(root_y=dy, motion_yaw=0., face_yaw=0., lean=.03 * math.sin(s.u * 4),
                        headk=1.05, face_roll=0., ankles={"l":(-.092,-.035),"r":(.092,-.035)},
                        knees={"l":(-.12,-.18),"r":(.12,-.18)},
                        reach={"l":(-.13,-.24),"r":(.13,-.24)})
        f.on("BEN", "pant", (1330, 1170), wear=dict(view="back"), state=dict(shoes="smoking"), over=exhausted)


# ------------------------------------------------------------------ c02_n6 cafeteria
def table_people(f):
    for name, st, mv, d, ph in (("X401:teen:f", "t3_far1", "table", 1, .4), ("X402:teen:m", "t3_far3", "table_talk", -1, 1.2), ("X403:teen:f", "t4_far1", "table_talk", 1, .2),
                                ("X404:teen:m", "t4_far3", "table", -1, 1.7), ("X405:teen:f", "t2_far1", "table", 1, .9)):
        f.seat(name, mv, st, d, phase=ph)


def tee(col):
    return dict(outfit="tee", top=col)


def bowl(c, x, y, m, col="fff8ec"):
    q.oval(c, x, y - .075 * m, .085 * m, .020 * m, "e88a4a", 2)
    q.poly(c, [(x - .086 * m, y - .072 * m), (x + .086 * m, y - .072 * m), (x + .05 * m, y), (x - .05 * m, y)], col, 2)


def lunch(s, f, blink=0., changed=False, still_spoon=False):
    table_people(f)
    a = M.lead(1)[0]
    seat = LP.seat(f.key, "t1_far1"); m = seat["ppm"]

    def omar_over(p):
        y = -.60 if still_spoon else -.52 - .10 * max(0., math.sin(s.u * 3.1))
        r = dict(p["reach"]); r[a] = (.17, y)
        return dict(reach=r, blink=blink, emo="shock" if still_spoon else "smile", look=(.9, 0) if still_spoon or blink else (.5, 0), mouth=.35 if still_spoon else p.get("mouth", 0))
    f.seat("OMAR", "table_talk", "t1_far1", 1, over=omar_over, wear=dict(pack=False))
    f.seat("BEN", "table", "t1_far3", -1, wear=tee("f4b942") if changed else tee("2879dc"), over=dict(emo="smile" if not changed else "neutral", look=(-.6, 0) if not changed or s.u < 2.2 else (.6, -.5)))

    def things(c):
        r = s.rigs["OMAR"]; hx, hy = r["hands"][a]
        OB.spoon(c, hx, hy, m * 1.5, rot=.5)
        q.oval(c, hx, hy, .030 * m, .028 * m, "a8714c", 2)
        for x in (425, 715):
            bowl(c, x, 914, m * 1.15)
        if changed:
            u, v, z = s.rigs["BEN"]["head"]
            c.save(); c.translate(u + .15 * z, v - 1.02 * z); c.rotate(-.5)
            q.poly(c, [(-.34 * z, 0), (-.10 * z, -.20 * z), (.22 * z, -.12 * z), (.40 * z, .04 * z), (.14 * z, .16 * z), (-.14 * z, .13 * z)], "7cbf4e", 2); q.line(c, [(-.46 * z, .02 * z), (.36 * z, .03 * z)], "4f8a36", 2.4)
            c.restore()
    f.still.append((1300, things))


def c02_only_omar(s):
    with Frame(s) as f:
        lunch(s, f)


def c02_blink(s):
    """one blink of Omar: a different T-shirt, a leaf in the hair; the spoon stops in the air"""
    k = 1. if .14 < s.u < .34 else 0.
    with Frame(s) as f:
        lunch(s, f, k, s.u > .24, s.u > .42)


# ------------------------------------------------------------------ c02_n7 the kit
def c02_omar_marches(s):
    with low_track(s, 422) as f:
        p = LP.on_floor(f.key, 900, 1160); m = p["scale"] * K.PPM
        w = A.Walk("OMAR", 860, 1700, p["scale"], -.3, "carry", "idle")

        def omar(c):
            x, pose, moving = w.at(s.u)
            r = s.rigs["OMAR"] = q.actor(c, "OMAR", "carry", x, 1160, s.u, 1, p["scale"], f.lid, over=dict(emo="smile"), wear=dict(pack=False), p=pose)
            (a, b), (g, h) = r["hands"]["l"], r["hands"]["r"]
            px, py = (a + g) / 2, max(b, h) + .27 * m
            for j in range(2):
                q.prop(c, "banana", px + (.02 + .06 * j) * m, py - .43 * m, m * 1.1, angle=.1 + .25 * j)
            q.prop(c, "pack", px, py, m * 1.12, "")
            for u, v in ((a, b), (g, h)):
                q.oval(c, u, v, .042 * m, .040 * m, "a8714c", 2)
        f.still.append((1160, omar))


def plaster_box(c, x, y, m):
    q.rect(c, x - .11 * m, y - .17 * m, .22 * m, .17 * m, "fff8ec"); q._bar(c, [(x - .11 * m, y - .17 * m), (x + .11 * m, y - .17 * m), (x + .11 * m, y), (x - .11 * m, y), (x - .11 * m, y - .17 * m)], .012 * m, "e2646a")
    q.rect(c, x - .018 * m, y - .145 * m, .036 * m, .07 * m, "d4312e"); q.rect(c, x - .035 * m, y - .128 * m, .07 * m, .036 * m, "d4312e")
    q.label(c, "PLASTERS", x, y - .025 * m, .042 * m, q.INK)


def bananas(c, x, y, m):
    for i in range(4):
        q.prop(c, "banana", x + (i - 1.5) * .035 * m, y - .02 * m, m * 1.25, angle=-.45 + .30 * i)
    q.oval(c, x + .02 * m, y - .27 * m, .03 * m, .022 * m, "674636", 1.6)


ITEMS = ((.0, plaster_box), (.72, "radio"), (1.88, bananas))                 # seconds in the shot = the words


def c02_kit_items(s):
    """plasters, a police radio, bananas: each comes out of the rucksack on its word"""
    k = s.stage
    with Frame(s) as f:
        seat = LP.seat(f.key, "omar"); m = seat["ppm"]; a, b = M.lead(1)
        i = max(j for j, (t0, _) in enumerate(ITEMS) if s.u >= t0)
        nxt = ITEMS[i + 1][0] if i + 1 < len(ITEMS) else 99
        up = ease((s.u - ITEMS[i][0]) / .26) * (1 - ease((s.u - nxt + .22) / .2))
        if i == 0:
            up = 1 - ease((s.u - nxt + .22) / .2)
        px, py = seat["x"] + .56 * m, seat["y"]
        show = (seat["x"] + .36 * m, seat["y"] - .60 * m); dip = (px - .04 * m, py - .42 * m)
        aim = tuple(dip[j] + (show[j] - dip[j]) * up for j in (0, 1))
        what = ITEMS[i][1]
        hand = {}

        def pack(c):
            q.prop(c, "pack", px, py + 3, m * 1.12, "")
            q.oval(c, px, py - .44 * m, .15 * m, .045 * m, "552e31", 2)
            for j in range(2):
                q.prop(c, "banana", px + (.02 + .06 * j) * m, py - .43 * m, m * 1.1, angle=.1 + .25 * j)
        f.still.append((seat["floor"] - 2, pack))

        def over(p):
            H = K.height("OMAR", m / K.PPM)
            t = A.touch(p, "OMAR", seat["x"], seat["floor"], m / K.PPM, **{a: aim})
            return dict(reach=t["reach"], emo="happy", look=(.8, -.1 if up > .6 else .5), mouth=.3)
        f.seat("OMAR", "sofa", "omar", 1, over=over, wear=dict(pack=False))

        def item(c):
            x, y = s.rigs["OMAR"]["hands"][a]
            if up > .25:
                if what == "radio":
                    q.prop(c, "radio", x, y - .05 * m, m * 1.7, "on", s.u)
                else:
                    what(c, x, y - .01 * m, m * 1.15)
            q.oval(c, x, y, .042 * m, .040 * m, "a8714c", 2)
        f.still.append((seat["floor"] + 60, item))


@lru_cache(None)
def fans():
    spots = [dict(zip("xy", LP.pt(TR, x, z)), xm=x, z=z, m=LP.cam(TR).pz(z), d=1) for x, z in
             ((-6.2, 13.2), (-5.1, 12.7), (-4.05, 13.3), (-3.0, 12.7), (-.55, 12.8), (.45, 13.3), (1.5, 12.7), (-4.6, 11.7), (-2.6, 11.6), (.0, 11.7), (1.1, 11.6))]
    return CR.Crowd(TR, spots, "cheer", 33, ages=("teen",))


def c02_banana_up(s):
    """one arm goes up in the cheering row, with a banana"""
    with Frame(s) as f:
        f.crowd(stand_people("race"))
        f.crowd(fans())
        x, y = LP.pt(TR, -1.65, 12.2); up = ease((s.u - .25) / .3); a, b = M.lead(1)
        sc = LP.on_floor(TR, 0, y)["scale"]; H = K.height("OMAR", sc)

        def over(p):
            r = dict(p.get("reach") or M._hands_side(1))
            r[a] = (.17 + .02 * math.sin(s.u * 9) * up, -.40 - .58 * up)
            return dict(reach=r, emo="worried", look=(.6, 0))
        f.on("OMAR", "idle", (x, y), 1, over=over)

        def ban(c):
            hx, hy = s.rigs["OMAR"]["hands"][a]
            q.prop(c, "banana", hx, hy, K.PPM * sc * 2.1, angle=.1 * math.sin(s.u * 9))
            q.oval(c, hx, hy, .032 * H, .030 * H, "a8714c", 1.6)
        f.still.append((y + 1, ban))
        f.on("BEN", "idle", (1255, 857), -1, over=dict(emo="focused" if s.u > 1.0 else "smile", look=(-.8, -.35)), state=dict(shoes="normal"))


# ------------------------------------------------------------------ c02_n9 Rosie
def c02_rosie_wins(s):
    """she breaks the tape and is not even out of breath"""
    with Frame(s) as f:
        f.crowd(stand_people("cheer"))
        tc = 1.25; lane = 6
        x0, y = LP.pt(TR, T.FX, T.lane_z(lane)); p = LP.on_floor(TR, 0, y); H = K.height("ROSIE", p["scale"])
        v = 2.74 * H
        w, rosie = runner(f, "ROSIE", x0 - v * (tc + .1), x0 + 330, y, -.1, "sprint", "proud", over=dict(emo="smile"))
        for i, name in ((4, "X411:teen:f"), (5, "X412:teen:f"), (7, "X413:teen:f")):
            xx, yy = LP.pt(TR, T.FX, T.lane_z(i)); pp = LP.on_floor(TR, 0, yy); h = K.height(name, pp["scale"])
            t = s.u + i * .17
            dx = h * (M.pose("run", t, 1, name)["travel"] - M.pose("run", tc + 1.25 + .25 * (i % 3) + i * .17, 1, name)["travel"])
            f.on(name, "run", (xx + dx, yy), phase=i * .17, wear=dict(outfit="track", top=("a8584a", "7c8264", "d0a03e", "9a6b86")[i - 4]))
        mk = LP.marks(TR)["props"]; near, far = mk["tape_near"], mk["tape_far"]

        def tape(c):
            r = s.rigs.get("ROSIE")
            u = s.u - tc
            chest = (x0 - 4, y - .60 * H)
            if u < 0:
                q.line(c, [far, near], q.INK, 12); q.line(c, [far, near], "ef4d4a", 8.5)
                return
            bx, by = (r["collar"][0] + .06 * H, r["collar"][1] + .11 * H) if r else chest
            let = ease((u - .07) / .28); sink = ease((u - 1.0) / .7)               # the posts let go, the ribbon flies behind her and sinks
            for (ex, ey), sgn in ((far, 1), (near, -1)):
                pts = []
                for n_ in range(15):
                    w_ = n_ / 14
                    straight = (bx + (ex - bx) * w_, by + (ey - by) * w_)
                    fly = (bx - 1.35 * H * w_ * (1 - .55 * sink), by + w_ * (sgn * -.10 * H + .10 * H * math.sin(6 * w_ - s.u * 13 + sgn)) * (1 - sink) + sink * w_ ** .6 * .56 * H)
                    pts.append(tuple(straight[a_] + (fly[a_] - straight[a_]) * let for a_ in (0, 1)))
                q.line(c, pts, q.INK, 11); q.line(c, pts, "ef4d4a", 7.5)
        f.still.append((y - 1, rosie)); f.still.append((y, tape))


def c02_memory_medal(s):
    """years ago: she hangs the cardboard medal round his neck and hugs his middle"""
    with Frame(s) as f:
        floor = 1012; p = LP.on_floor(f.key, 0, floor); sc = p["scale"]
        xb = 1215
        th = 1.55
        step = A.Walk("LROSIE", 1062, 1112, sc, 1.22, "walk", "idle")

        def both(c):
            if s.u < th:
                rb = s.rigs["LBEN"] = q.actor(c, "LBEN", "idle", xb, floor, s.u, -1, sc, "c02_n9", state=dict(medal="under", shoes="normal"), over=dict(emo="happy", look=(-.6, .3)))
                cx, cy = rb["collar"]
                xr, pose, moving = step.at(s.u)                                # one step into the hug
                k = ease(s.u / .75); back = ease((s.u - 1.05) / .4)
                tgt = (cx - 34 - 50 * back, cy + 4 + 60 * (1 - k) + 40 * back)

                def over(pose):
                    t = A.touch(pose, "LROSIE", xr, floor, sc, l=(tgt[0], tgt[1] - 6), r=(tgt[0] + 10, tgt[1] + 8))
                    return dict(reach=t["reach"], emo="happy", mouth=.4, look=(.6, -.5))
                r = s.rigs["LROSIE"] = q.actor(c, "LROSIE", "walk" if moving else "idle", xr, floor, s.u, 1, sc, "c02_n9", over=over, p=pose)
                hx, hy = (sum(v) / 2 for v in zip(*r["hands"].values()))
                # Settle onto the chest, then let the disc turn toward the free shoulder.
                k = ease((s.u - .6) / .37)
                h = rb["h"]
                mx = (hx + 4) * (1-k) + (cx + .045*h*ease((s.u-1.15)/.4)) * k
                my = (hy + 46) * (1-k) + (cy + .145*h) * k
                for d in (-1,1):
                    q.line(c, [(((hx + d*14))*(1-k)+(cx+d*.065*h)*k, hy*(1-k)+cy*k),
                               (mx, my-.04*h)], "91432b", .011*h)
                q.medal(c, mx, my, .126*h)
            else:
                r = A.pair(c, "hug", 1158.5, floor, s.u - th + .62, 1, sc, who=("LROSIE", "LBEN"))
                s.rigs.update(LBEN=r["LBEN"], LROSIE=r["LROSIE"])
                b = r["LBEN"]
                cx, cy = b["collar"]; h = b["h"]
                mx, my = cx + .061*h, cy + .148*h
                q.line(c, [(cx+.044*h,cy+.018*h),(mx,my-.04*h),(cx+.076*h,cy)], "91432b", .011*h)
                q.medal(c, mx, my, .126*h)
                for who, arm in r["over"]:
                    A.redraw_arm(c, who, r[who], arm)
        f.still.append((floor, both))

        def warm(c):
            g = q.cairo.RadialGradient(1130, 830, 250, 1130, 830, 620)
            g.add_color_stop_rgba(0, 1, .88, .62, .10); g.add_color_stop_rgba(.6, 1, .85, .58, .28); g.add_color_stop_rgba(1, 1, .95, .82, .95)
            c.set_source(g); c.paint()
        f.still.append((5000, warm))


def c02_medal_insert(s):
    """out from under the hoodie: FOR MY SLOW BROTHER; then back again"""
    with low_track(s, 274, "watch") as f:
        x, floor = 985, 1240; sc = LP.on_floor(TR, 0, 1056)["scale"] * 1.75
        out = ease(s.u / .42) * (1 - ease((s.u - 2.15) / .5)); a = M.lead(1)[0]
        H = K.height("BEN", sc)

        def paint(c):
            pose = M.pose("idle", s.u, 1, "BEN"); pr = M.probe("BEN", x, floor, pose, s.u, sc)
            cx, cy = pr["collar"]
            hand = (cx + (.075 + .035 * out) * H, cy + (.105 - .03 * out) * H)       # on his chest, elbow down; he pats the hidden medal
            pose = A.touch(pose, "BEN", x, floor, sc, **{a: hand})
            r = s.rigs["BEN"] = q.actor(c, "BEN", "idle", x, floor, s.u, 1, sc, "c02_n9", state=dict(medal="under"), p=pose, over=dict(emo="smile", look=(.35, .75)))
            hx, hy = r["hands"][a]
            if out > .02:
                c.save()
                c.rectangle(cx - H, cy + .012 * H, 2 * H, H); c.clip()
                my = cy - .06 * H + (hy - cy + .145 * H) * out
                mx = cx + (hx - cx - .02 * H) * out
                q.line(c, [(cx - .05 * H, cy), (mx, my - .07 * H), (cx + .05 * H, cy)], "91432b", .011 * H)
                q.medal(c, mx, my, .205 * H)
                c.restore()
            q.oval(c, hx, hy, .030 * H, .028 * H, "f2c9a4", 2.4)
        f.still.append((floor, paint))


# ------------------------------------------------------------------ evening, hurdles
def hurdle(c, x, y, m, lift=0.):
    OB.hurdle(c, x, y - lift * m, m * .62)


def evening(s, down=0., lean=0.):
    """same two marks in all three shots: Ben left, Rosie right, both behind a hurdle"""
    with low_track(s, 307, None) as f:
        m = LP.on_floor(DUSK, 0, 1056)["scale"] * K.PPM
        for i, x in enumerate((1660, 1690, 1720)):
            f.still.append((985 + i * 6, lambda c, x=x, i=i: hurdle(c, x, 985 + i * 6, m)))
        top = .84 * .62 * m
        for (name, (x, y)), d in zip(PAIR, (1, -1)):
            lift = .20 * (1 - down) if name == "ROSIE" else 0.
            hx = x + d * 34; hy = y + 16 - top - lift * m

            def over(p, name=name, x=x, y=y, hx=hx, hy=hy):
                sc = m / K.PPM
                t = A.touch(p, name, x, y, sc, l=(hx - 36, hy + 3), r=(hx + 36, hy + 3))
                return dict(reach=t["reach"], emo=("sad" if name == "BEN" else "worried") if down else "smile" if name == "ROSIE" else "neutral")
            f.on(name, "talk" if s.shot.line["who"] == name else "idle", (x, y), d, over=over, bubble=d if s.shot.line["who"] == name else None, active=name == "BEN")
            def rail(c, name=name, hx=hx, y=y, lift=lift):
                hurdle(c, hx, y + 16, m, lift)
                for xh, yh in s.rigs[name]["hands"].values():
                    q.oval(c, xh, yh, .044*m, .041*m, "f2c9a4", 1.5)
            f.still.append((y + 16, rail))
        if 0 < down < 1:
            f.still.append((1075, lambda c: FX.dust(c, 1228, 1073, down * .4, 70)))


def c02_rosie_talks(s):
    evening(s)


def c02_ben_talks(s):
    evening(s)


def c02_rosie_talks_last(s):
    evening(s, ease((s.u - 1.35) / .22) if s.u > 1.35 else 0.)


# ------------------------------------------------------------------ c02_n10 the window
def siren_wash(c, t, a=.20):
    k = max(0., math.sin(t * 5.2)) ** 2
    g = q.cairo.RadialGradient(1860, 520, 60, 1860, 520, 1150)
    g.add_color_stop_rgba(0, 1, .22, .16, a * 1.6 * k); g.add_color_stop_rgba(1, 1, .22, .16, 0)
    c.set_source(g); c.paint()


def tea(c, r, side, m):
    x, y = r["hands"][side]
    OB.tea_cup(c, x, y - .02 * m, m * 1.5)


def mom(f, x, y, mv, d, over=None, t=None):
    p = LP.on_floor(f.key, x, y); m = p["scale"] * K.PPM; a = M.lead(d)[0]

    def paint(c):
        H = K.height("MOM", p["scale"])

        def hold(pose):
            e = dict(over or {}); r = dict(pose.get("reach") or M._hands_side(d)); r[a] = (d * .17, -.53 + e.pop("cup", 0.))
            return dict(e, reach=r)
        r = f.s.rigs["MOM"] = q.actor(c, "MOM", mv, x, y, f.wt, d, p["scale"], f.lid, over=hold)
        tea(c, r, a, m)
    f.still.append((y, paint))


def c02_dad_leaves(s):
    """the red light is already outside; the door flies open and he runs out, behind the right post"""
    with Frame(s, extra=dict(siren=True)) as f:
        mom(f, 1640, 985, "idle", -1, dict(emo="worried"))
        p = LP.on_floor(f.key, 960, 930)
        w = A.Walk("DAD", 960, 1640, p["scale"], .5, "run", "idle")

        def dad(c):
            x, pose, moving = w.at(s.u)
            if x > 1560:
                return
            y = 930 - 58 * min(1., max(0., (x - 1040) / 200))                   # over the doorstep, then he is outside
            c.save()
            if x > 1130:
                c.rectangle(0, 0, 1350, 1350); c.clip()
            s.rigs["DAD"] = q.actor(c, "DAD", "run" if moving else "idle", x, y, s.u, 1, p["scale"], f.lid, over=dict(emo="focused"), p=pose)
            c.restore()
        f.still.append((700, lambda c: open_door(c, ease((s.u - .25) / .35))))
        f.still.append((930, dad))
        f.still.append((5000, lambda c: siren_wash(c, s.u)))


def c02_mom_window(s):
    with Frame(s, extra=dict(siren=True)) as f:
        mom(f, 1730, 985, "idle", 1, dict(emo="worried", look=(.7, -.35), face_yaw=.9))
        f.still.append((5000, lambda c: siren_wash(c, s.u + .4, .26)))


def open_door(c, k):
    """the front door swings into the room: night behind it, k 0..1"""
    x0, y0, x1, y1 = 1050, 297, 1350, 865
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    q.grad(c, x0, y0, x1 - x0, y1 - y0, "141c40", "2c3a66")
    for i in range(22):
        q.oval(c, x0 + (i * 83) % 300, y0 + (i * 47) % 260, 1.8, 1.8, "fff6d8", 0, .8, out=False)
    q.poly(c, [(x0, y1), (x1, y1), (x1, y1 - 60), (x0, y1 - 60)], "4a4e6a", 0, out=False)
    q.oval(c, 1312, 345, 15, 15, "ffe7a8", 0, out=False)
    c.restore()
    w = 300 * math.cos(k * 1.25)
    e = 60 * math.sin(k * 1.25)
    q.poly(c, [(x0, y0), (x0 + w, y0 - e * .55), (x0 + w, y1 + e), (x0, y1)], "245f70", 3)
    q.poly(c, [(x0 + w * .15, y0 + 160), (x0 + w * .85, y0 + 150), (x0 + w * .85, y0 + 290), (x0 + w * .15, y0 + 290)], "5f78a8", 2)
    q.oval(c, x0 + w * .88, y0 + 345, 8, 10, "e8e4d8", 2)


def c02_dad_home(s):
    """keys in the door, soot on his nose; her shoulders drop. Ben has seen it all from the stairs"""
    with Frame(s, extra=dict(siren=False)) as f:
        k = ease(s.u / .45)
        f.still.append((700, lambda c: open_door(c, k)))
        w, dad = runner(f, "DAD", 1200, 1290, 965, .35, "walk", "idle", over=dict(emo="smile"))

        def sooty(c):
            c.save()
            if s.u < .45:                                                      # still behind the opening door
                x = 1050 + 300 * math.cos(k * 1.25); c.rectangle(x, 0, 1350 - x, 1350); c.clip()
            r = dad(c); u, v, z = r["head"]
            for a, b, g in ((.42, .18, .15), (-.25, .40, .12), (.10, -.42, .10)):
                q.oval(c, u + a * z, v + b * z, g * z, g * .6 * z, "4a4448", 0, .55, out=False)
            c.restore()
        f.still.append((965, sooty))
        mom(f, 1560, 985, "relief" if s.u > 1.2 else "idle", -1, dict(emo="happy") if s.u > 1.2 else dict(emo="worried"))
        p = LP.high("hall:night", "step4")
        f.on("BEN", "sofa", dict(x=p["x"], floor=p["floor"], scale=p["scale"]), 1, seat=p["seat"], state=dict(medal="under", shoes="normal"), over=dict(emo="sad" if s.u > 1.6 else "neutral", look=(.8, .2), face_yaw=.8))
