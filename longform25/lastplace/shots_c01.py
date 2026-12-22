"""Chapter 1, cold open (0:00-0:41). Ben and nobody else moves while the world stands (iron rule); everything else hangs still.
Contract: filmkit/chapters.py. Frame / cut / frame: KIT.md. Path speeds come from the gait, so feet stick to the ground."""
import math
from functools import lru_cache

import lp_kit as q
from lp_kit import LP, M, Cast as K, Acting as A, Objects as OB, Effects as FX, Frame, cut, frame
import la_fx_extra as XF
import lp_crowd as CR
import lp_sets_arena as bowl
import lp_sets_track as T

STAND = "arena_stand:stop+withhole"
HALL = "arena:stop+withhole"
HIGH = "arena:stop+high+withhole"
SCHOOL = dict(medal="under", shoes="normal", kit="pack", sling=False)           # five weeks earlier

CUTS = [
    ("c01_n1", [cut(STAND, "c01_carry_under_glass", (960, 640, 1.02), "wide"),
                cut(HIGH, "c01_blue_dot", (960, 815, 2.02), "wide")], [("you've been", .55)]),
    ("c01_n2", [cut(STAND, "c01_hall_clock", (1540, 430, 2.45), "full")]),
    ("c01_n3", [cut("track:day+start", "c01_blocks", (600, 880, 1.62), "full"),
                cut("track:day+start", "c01_run_stops_world", (860, 790, 1.2), "wide"),
                cut("track:day+start", "c01_rest_starts_world", (1650, 800, 1.3), "wide")], [("when you run", .31), ("when you rest", .68)]),
    ("c01_n4", [cut(HALL, "c01_set_down", (1810, 1020, 1.54), "full"),
                cut(HIGH, "c01_crooked_and_neat", (870, 1020, 2.3), "wide"),
                cut(HALL, "c01_smoking_shoes", (1230, 1180, 2.6), "full")], [("you don't", .45), ("and your legs", .73)]),
    ("c01_n5", [cut(HALL, "c01_scoreboard", (1200, 330, 2.02), "wide"),
                cut(STAND, "c01_sweat_hangs", (1200, 925, 2.7), "full")], [("tonight", .58)]),
    ("c01_n6", [cut(STAND, "c01_eyes_slide", (1235, 905, 4.0), "medium"),
                cut(STAND, "c01_somebody_moves", (1240, 830, 2.3), "full")], [("nobody can", .42)]),
    ("c01_n7", [cut("track:day+start", "c01_after_the_start", (680, 903, 2.38), "full"),
                cut("track:day", "c01_one_shoe", (920, 800, 2.3), "full")], [("to a boy", .48)]),
]
# QA limits, each looked at on the rendered frames: he jogs on the stand stairs / the lanes go on past the zone (hall_clock, one_shoe, rest_starts_world);
# the pair moves have their own gait and travel (carry, set_down); over the shoulder in the foreground (somebody_moves); he runs in from the edge (set_down)
WAIVE = {"FEET_OFF_FLOOR": {"c01_hall_clock", "c01_one_shoe", "c01_rest_starts_world"}, "SLIDE_NO_STEPS": {"c01_carry_under_glass", "c01_blue_dot", "c01_set_down"},
         "CUT_LEVEL": {"c01_somebody_moves"}, "HEAD_EDGE": {"c01_set_down"},
         "EMPTY_EDGE": {"c01_blue_dot"}}                                      # he is the small blue dot, that is the picture
AIR, NEW_TIME = set(), {"c01_n3_01", "c01_n3_02", "c01_n4_01", "c01_n7_01", "c01_n7_02"}


# camera travel in plate px over the shot: id -> (dx, dy, zoom factor at the end)
TRAVEL = {"c01_n7_02": (1010, 0, 1.0), "c01_n6_02": (30, -25, 1.18), "c01_n1_01": (480, 0, 1.0), "c01_n3_02": (760, 0, 1.0), "c01_n5_01": (0, -8, 1.83), "c01_n4_02": (760, 0, 1.0), "c01_n1_02": (185, 145, 1.12), "c01_n3_01": (-90, 55, 1.3)}


def move(k, shot, u):
    if shot.id == "c01_n4_01":
        return dict(k, cx=1830 - 430 * ease(u / 1.18))
    q_ = TRAVEL.get(shot.id)
    if q_:
        e = min(1., u / shot.duration)
        w = e if shot.id in ("c01_n1_01", "c01_n3_02", "c01_n7_02") else ease(e)            # a runner is followed at his own speed
        if shot.id == "c01_n4_02":
            return dict(k, cx=870 + 645 * ease(e / .79))
        k = dict(k, cx=k["cx"] + q_[0] * w, cy=k["cy"] + q_[1] * w, z=k["z"] * (1 + (q_[2] - 1) * w))
    return dict(k, cx=1200) if shot.id == "c01_n5_01" else k


# ------------------------------------------------------------------ small tools
def ease(u):
    u = min(1., max(0., u)); return u * u * (3 - 2 * u)


@lru_cache(None)
def seats(key, mood="gasp", view=None):
    """view = (x0, y0, x1, y1) of the plate that the camera sees: nobody outside is drawn (close shots were 5x slower without)"""
    g = CR.Seated(key, bowl.near_spots(), mood, seed=8)
    if view:
        x0, y0, x1, y1 = view
        g.people = [p for p in g.people if x0 - .6 * p["h"] < p["x"] < x1 + .6 * p["h"] and y0 < p["y"] and p["y"] - 1.3 * p["h"] < y1]
    return g


GONE = frozenset(i for i in range(200) if (i * 37) % 100 < 26)                   # already carried away: gaps in every row


@lru_cache(None)
def walkers(key):
    """six people on the concourse, caught in the middle of something; Ben's lane (z 5-6) stays free"""
    spots = [dict(zip("xy", LP.pt(key, x, z)), xm=x, z=z, m=LP.cam(key).pz(z), d=d)
             for x, z, d in ((-4.75, 6.5, 1), (-1.95, 6.45, 1), (1.7, 6.5, -1), (4.6, 6.45, -1))]
    return CR.Crowd(key, spots, [("point", .5), ("film_phone", .5), ("look_up", .4), ("hands_on_head", .4)], seed=5)


def hang(f, layer, fn):
    """something of the stopped world (violet) at floor row `layer`"""
    f.still.append((layer, fn))


def carry(f, who, x, floor, t, d=1, gait="run", lid="c01_n1", pace=1., name="carry_heavy", **kw):
    """Ben in full colour carries somebody violet; medal and hot soles like q.actor"""
    p = LP.on_floor(f.key, x, floor)

    def paint(c):
        r = A.pair(c, name, x, floor, t * pace, d, p["scale"], who=("BEN", who), gait=gait, stiff=f.stop, **kw)
        b = f.s.rigs["BEN"] = r["BEN"]
        for j, (u, v) in enumerate(b["ankles"].values()):
            FX.hot_soles(c, u, v, t, .112 * b["h"], d=d, seed=j)
    f.movers.append((floor, paint))


def popcorn(c, x, y, m):
    """a bucket that has just left somebody's hand; the corn hangs in an arc"""
    OB.popcorn(c, x, y, m * 1.2, rot=-.7)
    for i in range(26):
        a = -2.5 + 1.9 * (i / 25) + .3 * math.sin(i * 7.1); d = (.20 + .42 * ((i * 53) % 29) / 29) * m
        u, v = x + math.cos(a) * d * 1.1, y - .12 * m + math.sin(a) * d
        r = m * (.016 + .008 * ((i * 17) % 5) / 5)
        for k in range(3):
            q.oval(c, u + r * .8 * math.cos(k * 2.1 + i), v + r * .7 * math.sin(k * 2.1 + i), r, r * .9, "fff3c4", 1.2)


def clock_on_wall(c):
    OB.wall_clock(c, 1541, 318, 270, seconds=32404)


# ------------------------------------------------------------------ c01_n1
def c01_carry_under_glass(s):
    """one breath: he runs under the hanging glass with a man on his back"""
    with Frame(s) as f:
        f.crowd(seats(STAND), gone=GONE)
        f.crowd(walkers(STAND))
        hang(f, 1040, lambda c: popcorn(c, 1395, 905, 190))
        carry(f, "X33:adult:m", 420, 1130, s.u + .1, pace=.72)

        def near(c):                                                       # big glass right in front of the lens, own parallax
            k = 70 * s.u
            bowl.shard(c, 520 - k, 400, 95, 12, .4)
            bowl.shard(c, 1290 - k, 330, 130, 4, 1.1)
            bowl.shard(c, 2250 - k, 420, 120, 21, .2)
        hang(f, 5000, near)


def c01_blue_dot(s):
    with Frame(s) as f:
        f.saved(130)
        x, y0, y1 = 760, 814, 955
        k = min(1., s.u / 2.9)
        floor = y0 + (y1 - y0) * k
        carry(f, "MIA", x + 140 * k, floor, s.u + .3, name="carry_under", pace=.95)


# ------------------------------------------------------------------ c01_n2
def c01_hall_clock(s):
    """the hall clock hangs still; he looks up at it on the stairs, always jogging"""
    with Frame(s) as f:
        f.crowd(seats(STAND, view=(1090, 170, 2020, 700)), gone=GONE)
        hang(f, 1, clock_on_wall)
        p = LP.high(STAND, "step5r"); p.pop("seat")
        f.on("BEN", "jog", p, -1, upper="look_up")


# ------------------------------------------------------------------ c01_n3
def c01_blocks(s):
    k = s.stage
    with Frame(s) as f:
        for i in range(1, 8):
            f.on(f"LANE{i}", "start_block", (LP.at(k, f"lane{i}")["x"] - 40, LP.at(k, f"lane{i}")["floor"]), phase=i * .37)
        f.on("BEN", "start_block", (430, 1056), over=dict(emo="smile" if s.u > 1.35 else "focused", look=(.7 - .8 * ease((s.u - 1.3) / .25), -.1)), state=SCHOOL)


GRID = (0, 60, -20, 90, 30, -40, 70, 10)                                       # the others are not in one straight line


def pack_run(f, since, **kw):
    """everybody out of his own block; the same places in both shots of the race (since = seconds run before this shot)"""
    for i in range(1, 8):
        m = LP.at("track:day+start", f"lane{i}")
        who = q.wardrobe.IDS.get(f"LANE{i}", f"LANE{i}")
        gone = M.pose("run", since, 1, who)["travel"] * K.height(who, m["scale"]) if since else 0.
        f.on(f"LANE{i}", "run", (m["x"] - 60 + .6 * GRID[i] + gone, m["floor"]), path=True, phase=since, **kw)


def c01_run_stops_world(s):
    """he runs, and at "stops" the whole race hangs in mid-step; only he goes on"""
    clk = LP.Clock([(1.25, None)])
    with Frame(s, clk, snap_at=(1000, 900)) as f:
        pack_run(f, 0.)
        f.on("BEN", "run", (380, 1056), path=True, trail=s.u > 1.4, state=SCHOOL)


@lru_cache(None)
def stand_people(mood="race"):
    return CR.Seated("track:day", T.stand_spots(), mood, 1)


def c01_rest_starts_world(s):
    """he stops, hands on his knees, and the world goes on"""
    go = .5; x1 = 2170
    with Frame(s, LP.Clock([(-1, go)]), snap_at=(x1, 900)) as f:
        pack_run(f, 1.25)
        p = LP.on_floor(f.key, 900, 1056)
        w = A.Walk("BEN", x1 - 1.84 * K.height("BEN", p["scale"]) * (go + .3), x1, p["scale"], -.3, "run", "pant")

        def ben(c):
            x, pose, moving = w.at(s.u)
            s.rigs["BEN"] = q.actor(c, "BEN", "run" if moving else "pant", x, 1056, s.u, 1, p["scale"], "c01_n3", state=SCHOOL, p=pose, heat=s.u < 1.9)
        f.movers.append((1056, ben))


# ------------------------------------------------------------------ c01_n4
@lru_cache(None)
def grass_rows():
    return CR.Grass(HALL, 9, 0, xb=(-3.9, 1.0), zs=(3.95, 4.75), seed=4)


def c01_set_down(s):
    """he brings a woman, sets her down at the end of the row, looks along the row"""
    t1 = .72                                                              # stops running
    t2 = 1.42                                                              # she stands on the grass
    with Frame(s) as f:
        f.still.extend(grass_rows().items(0))
        floor = 1290
        p = LP.on_floor(f.key, 1500, floor)
        v = abs(M.run(t1, -1, "BEN", speed=.8)["travel"]) / t1 * K.height("BEN", p["scale"])
        x1 = 1640
        if s.u < t1:
            carry(f, "JUNE", x1 + v * t1, floor, s.u, -1, "run", "c01_n4", name="carry_under")
        elif s.u < t2:
            carry(f, "JUNE", x1, floor, s.u, -1, "jog", "c01_n4", name="carry_under", lift=.24 * (1 - ease((s.u - t1) / (t2 - t1 - .1))))
        else:
            vx = x1 - .20 * K.PPM * p["scale"]
            hang(f, floor - 1, lambda c: M.draw(c, "chair_pose", "JUNE", vx, floor, 0., -1, p["scale"], emo="shock", props=False))
            back = 60 * ease((s.u - t2) / .7)
            f.on("BEN", "jog", (x1 + 95 + back, floor), -1, over=dict(emo="worried" if s.u > 2.0 else "focused", look=(-.9, .1), face_yaw=-.75))


def c01_crooked_and_neat(s):
    """the clue: his half stands crooked, the other half in neat pairs"""
    with Frame(s) as f:
        f.saved(130)
        f.on("BEN", "jog_look", (1200, 1010))


def c01_smoking_shoes(s):
    """low camera on the grass: smoking soles, legs that shake in mid-jog"""
    with Frame(s) as f:
        f.on("BEN", "jog_tired", dict(x=1230 + 1.6 * math.sin(s.u * 47), floor=1322, scale=LP.on_floor(f.key, 1200, 1300)["scale"] * 2.1), state=dict(shoes="smoking"))


# ------------------------------------------------------------------ c01_n5
def c01_scoreboard(s):
    with Frame(s, extra=dict(clock="9:00:04", glass=.40)) as f:
        pass


def c01_sweat_hangs(s):
    with Frame(s) as f:
        f.crowd(seats(STAND, view=(820, 690, 1620, 1160)), gone=GONE)
        f.on("BEN", "jog_tired", "center")

        def drops(c):
            FX.hang_drops(c, 1205, 900, 0., 330, 16, seed=4)
        f.movers.append((1100, drops))


# ------------------------------------------------------------------ c01_n6
def c01_eyes_slide(s):
    with Frame(s) as f:
        f.crowd(seats(STAND, view=(970, 740, 1530, 1070)), gone=GONE)
        f.movers.append((1100, lambda c: FX.hang_drops(c, 1205, 900, 0., 330, 16, seed=4)))
        k = ease((s.u - 1.05) / .3)
        f.on("BEN", "jog", "center", over=dict(look=(.3 + .7 * k, 0.), emo="focused" if s.u < 1.05 else "worried"))


def c01_somebody_moves(s):
    """past his shoulder: rows of violet people. On "somebody moves" a warm hand comes over the back of the empty seat"""
    with Frame(s) as f:
        f.crowd(seats(STAND, view=(780, 550, 1740, 1090)), gone=GONE)
        up = ease((s.u - 1.62) / .30)                                      # comes up, then the fingers close one after the other
        def hand(c):
            if up <= 0:
                return
            x, y = SEAT12
            c.save(); c.rectangle(x - 80, y - 110, 160, 113); c.clip()
            q.oval(c, x, y - 6 + 34 * (1 - up), 25, 19, "f1c7a3", 2.6)                # the back of the hand, still behind the seat
            c.restore()
            tips = [(x + (i - 1.5) * 11, y - 7, 15 * ease((s.u - 1.86 - .08 * i) / .14)) for i in range(4)]
            if s.u > 1.86:
                for col, w in (("2b2028", 15.5), ("f1c7a3", 11)):
                    for a, b, g in tips:
                        q.line(c, [(a, b), (a, b + g + .1)], col, w)
                for a, b, g in tips[1:]:
                    q.line(c, [(a - 5.5, b - 2), (a - 5.5, b + g)], "c9936c", 1.6)
        f.movers.append((960, hand))
        sc = LP.on_floor(f.key, 1200, 1089)["scale"]
        f.on("BEN", "jog", dict(x=985, floor=1425, scale=sc * 2.6), wear=dict(view="back"))


SEAT12 = (1190, 806)


# ------------------------------------------------------------------ c01_n7
def sock(c, r, side, d, col="fff3dc", stripe="d4483f"):
    """a striped sock over the shoe of one foot"""
    u, v = r["ankles"][side]; h = r["h"]
    q.poly(c, [(u - .030 * h, v - .055 * h), (u + .026 * h, v - .055 * h), (u + d * .030 * h, v + .002 * h), (u + d * .10 * h, v + .006 * h), (u + d * .125 * h, v + .020 * h), (u + d * .10 * h, v + .046 * h), (u - d * .034 * h, v + .046 * h)], col, max(1.5, .008 * h))
    q.line(c, [(u - .028 * h, v - .035 * h), (u + .026 * h, v - .035 * h)], stripe, .016 * h)
    q.line(c, [(u + d * .052 * h, v + .006 * h), (u + d * .044 * h, v + .036 * h)], stripe, .014 * h)


def c01_after_the_start(s):
    """five weeks earlier: he has come two metres"""
    with Frame(s) as f:
        f.on("BEN", "tired_walk", (590, 1056), path=True, over=dict(emo="worried", mouth=.36, look=(.5,.55), sweat=True), state=dict(SCHOOL, shoes="smoking"))


def c01_one_shoe(s):
    """seventh of seven, and still a minute before Ben"""
    with Frame(s) as f:
        f.crowd(stand_people("laugh"))
        p = LP.at(f.key, "lane7"); t = s.u + .1
        x = 720 + K.height("LANE7" if "LANE7" in K.CAST else q.wardrobe.IDS["LANE7"], p["scale"]) * M.pose("run", t, 1, "X357:teen:m")["travel"]

        def boy(c):
            r = s.rigs["LANE7"] = q.actor(c, "LANE7", "run", x, p["floor"], t, 1, p["scale"], "c01_n7", over=dict(emo="happy", mouth=.6), wear=dict(shoes="35363f"))
            sock(c, r, "r", 1)
        f.still.append((p["floor"], boy))
