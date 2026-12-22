"""Chapter 7, the City Final and the six hours. Built by lpD on lp_kit (q) and lp_duo (D). One function per action.
Places of the concourse: Ben works at z 4.6 m (D.st), Omar and the trolley stand at the right aisle (xm 4.45)."""
import math
import random

import cairo
from filmkit.chapters import beat                                    # noqa: F401
from filmkit import core
import lp_kit as q
import lp_duo as D
import lp_world as LP
import lp_sets_arena as B
import la_moves as M
import la_moves_extra as X
import la_cast as C
import la_fx as FX
import la_fx_extra as XF
import la_objects as OB
import camera as CM
from lp_duo import V, act, go, duo, st, tier, lane, ease

NIGHT, HIGH = "arena:night", "arena:stop+high+withhole"
STAND, SNIGHT = "arena_stand:stop+withhole", "arena_stand:night"
GIRLS = ("VEGA", "STONE", "KIM", "ADLER", "ROCA", "DIALLO", "NOVAK", "ROSIE")
CUTS, MOVE, OVER, AIR, WAIVE, NEW_TIME = [], {}, {}, set(), {}, set()


def cuts(lid, *beats, cues=()):
    CUTS.append((lid, [q.cut(k, fn.__name__, cam, size, dlg) for k, fn, cam, size, dlg in beats], list(cues)) if cues else
                (lid, [q.cut(k, fn.__name__, cam, size, dlg) for k, fn, cam, size, dlg in beats]))


def move(camera, shot, u):
    fn = MOVE.get(shot.action)
    return fn(camera, shot, u) if fn else camera


def overlay(c, shot, u, t, camera):
    fn = OVER.get(shot.action)
    if fn:
        fn(c, shot, u, t, camera)


# ------------------------------------------------------------------ n1: Rosie's race
GIRL_IDS = {n: f"X{360 + n}:teen:f" for n in range(1, 9)}
GIRL_TOP = ("949042", "d16a38", "623c67", "8a5a3c", "40837b", "c74854", "785494", "")


def girls_board(clock, live=0.):
    def screen(c, w, h):
        run = [f"{v} m" for v in (94, 95, 93, 96, 95, 97, 96, 100)] if live else ["0 m"] * 8
        B.lane_board(c, 0, 0, w, h, GIRLS, clock, run, "ROSIE", "CITY FINAL  GIRLS")
    return screen


def girls(f, x0, t):
    """eight girls; Rosie runs in lane 8, nearest to us, a metre ahead. x0 = metres of the field at t = 0"""
    for n in range(1, 9):
        lag = (1.7, 1.3, 1.9, 1.2, 1.6, 1.1, 1.4, 0.)[n - 1]
        p = lane(n, x0 - lag)
        if n == 8:
            go(f, "ROSIE", p, 0, t=t, over=dict(emo="focused"))
        else:
            go(f, GIRL_IDS[n], p, 0, t=t, phase=.13 * n, wear=dict(outfit="track", top=GIRL_TOP[n - 1]))


def flashes(c, t, seed, box, n=9):
    """camera flashes in the crowd"""
    x0, y0, x1, y1 = box
    for i in range(n):
        rnd = random.Random(seed * 97 + i)
        T = rnd.uniform(.7, 1.6)
        k = (t + rnd.random() * T) % T
        j = int((t + rnd.random()) / T)
        rnd = random.Random(seed * 31 + i * 7 + j)
        if k < .12:
            x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
            a = 1 - k / .12
            for r, al in ((26, .25), (12, .6), (5, 1.)):
                c.new_path(); c.arc(x, y, r, 0, math.tau); c.set_source_rgba(1, 1, .95, al * a); c.fill()


def c07_city_final_crowd(s):
    with q.Frame(s, extra=dict(bob=2.2, screen=girls_board("8:41:12", 0))) as f:
        girls(f, -9.5, s.u)
        f.still.append((640, lambda c: flashes(c, s.u, 3, (60, 380, 2340, 660))))


def c07_glass_roof_above(s):
    with q.Frame(s, dust=0) as f:
        f.still.append((1, lambda c: flashes(c, s.u, 5, (60, 1010, 2340, 1200))))


def tape(c, key, broken=0., hx=0., hy=0., z4=0.):
    """finish tape across the lanes; broken = seconds since her chest hit it at (hx, hy)"""
    zf = B.G[""] + 8 * B.LANE
    a, b = LP.pt(key, B.FX, B.G[""] - .22, .92), LP.pt(key, B.FX, zf + .22, .92)
    if not broken:
        q.line(c, (a, b), q.INK, 11); q.line(c, (a, b), "fff8e6", 7)
        for i in range(1, 12):
            u = i / 12
            p = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
            q.oval(c, *p, 3.4, 3.4, q.CRIM, 0)
        return
    for e, w, side in ((a, 7, 1), (b, 5, -1)):                               # torn off the posts: two strands stream back from her chest
        pts = []
        k = min(1., broken / .30)
        for i in range(13):
            u = i / 12
            x, y = e[0] + (hx - e[0]) * u, e[1] + (hy - e[1]) * u
            X_, Y_ = hx - 300 * (1 - u), hy + side * 26 * (1 - u) + math.sin((1 - u) * 8 + broken * 16 + side) * 24 * (1 - u) + 40 * (1 - u) * min(1, broken)
            pts.append((x + (X_ - x) * k, y + (Y_ - y) * k))
        q.line(c, pts, q.INK, w + 4); q.line(c, pts, "fff8e6", w)


def c07_rosie_breaks_tape(s):
    hit = .62
    key = NIGHT
    m = lane(8, 0)["scale"] * C.PPM
    x0 = B.FX - D.travel("ROSIE", "run", hit) - .16
    with q.Frame(s, extra=dict(bob=3.2, screen=girls_board("8:41:25", s.u > hit))) as f:
        girls(f, x0, s.u)
        now = D.shift(lane(8, x0), m * D.travel("ROSIE", "run", s.u))
        hx, hy = now["x"] + .10 * m, now["floor"] - .74 * m
        f.still.append((now["floor"] + .5 if s.u > hit else 1012, lambda c: tape(c, key, max(0., s.u - hit), hx, hy)))
        f.still.append((640, lambda c: flashes(c, s.u, 9, (700, 380, 2340, 660), 14)))


SEAT = .265
BEN_SEAT, OMAR_SEAT = 2.31, 3.09


def omar_cart(f, mode="wait"):
    """the trolley waits at the foot of the right aisle, beside Omar's seat"""
    p = st(6.0, 4.45)
    f.still.append((p["floor"], lambda c: q.prop(c, "trolley", p["x"], p["floor"], p["scale"] * C.PPM, "", 0, -1)))


def clapping(t, rate=2.6, wide=.075):
    k = abs(math.sin(math.pi * rate * t))
    return lambda p: dict(reach={"l": (-.135 - wide * k, -.475), "r": (-.105 + wide * k, -.475)}, elbows={"l": (-.19, -.40), "r": (.10, -.375)}, arms_front=True)


def c07_ben_claps_seated(s):
    t = s.u
    with q.Frame(s, dust=0) as f:
        D.stand(f, 0, keep=((0, BEN_SEAT, .3), (0, OMAR_SEAT, .3)), live=True, state=None if t < 0 else "cheer")
        act(f, "BEN", "sofa", tier(0, BEN_SEAT), seat=SEAT, over=lambda p: {**clapping(t)(p), "emo": "happy", "mouth": .5 + .2 * math.sin(9 * t), "look": (-.5, .15), "root_y": p["root_y"] - .012 * abs(math.sin(8 * t))})
        act(f, "OMAR", "sofa", tier(0, OMAR_SEAT), seat=SEAT, d=-1, over=dict(emo="happy", look=(-.7, 0)), hold=("banana", "l", "", -.3))
        omar_cart(f)


cuts("c07_n1", (NIGHT, c07_city_final_crowd, V(1200, 675, 2400), "wide", False), (NIGHT + "+roof", c07_glass_roof_above, V(1200, 700, 2000), "wide", False),
     (NIGHT, c07_rosie_breaks_tape, V(1620, 850, 1200), "full", False), (SNIGHT, c07_ben_claps_seated, V(1690, 865, 800), "medium", False),
     cues=[("under a roof", .35), ("rosie wins", .58, -.25), ("for once", .74)])
MOVE["c07_glass_roof_above"] = lambda k, s, u: dict(k, cy=k["cy"] + 20 - 110 * ease(0, s.duration, u), z=.96 + .02 * u)

# ------------------------------------------------------------------ n2: his turn
RUN0 = dict(clock="9:00:00", metres=["0 m"] * 8)


def boys(f, t, tgo, ben=True, up=1.):
    """eight on the line; from tgo on they run. Ben is in lane eight"""
    for n in range(1, 9):
        name = "BEN" if n == 8 else f"LANE{n}"
        if n == 8 and not ben:
            continue
        p = lane(n, B.SX - .30)
        lag = 0 if n == 8 else .03 * ((n * 5) % 4)
        if t < tgo + lag:
            act(f, name, "start_block", p, t=t + n * .4, up=ease(tgo - 1.1, tgo - .7, t) * up if tgo < 9 else 0.)
        else:
            go(f, name, p, tgo + lag, t=t, phase=0. if n == 8 else .0)


def c07_lane_eight_crouch(s):
    with q.Frame(s, dust=0, extra=dict(bob=.5, **RUN0)) as f:
        boys(f, s.u, 99)


def starter(f, t, fire):
    p = D.g(NIGHT, -4.05, 4.95)
    up = ease(fire - 1., fire - .6, t)

    def gun(c, r):
        x, y = r["hands"]["r"]
        h = r["h"]
        c.save(); c.translate(x, y); c.rotate(-1.25)
        q.rect(c, -.012 * h, -.016 * h, .10 * h, .030 * h, "3a3f48"); q.rect(c, -.012 * h, -.01 * h, .026 * h, .055 * h, "6a4a34"); c.restore()
        if t > fire:
            FX.smoke_puff(c, x + .01 * h, y - .16 * h, t - fire, .42 * h, seed=2)
            k = max(0., 1 - (t - fire) / .10)
            if k:
                q.oval(c, x, y - .12 * h, .05 * h * k, .07 * h * k, "ffe27a", 0)
    act(f, "X371:adult:m", "idle", p, d=1, over=lambda p: dict(reach={"l": (-.15, -.36), "r": (.27, -.93)}, emo="focused", look=(.8, 0)), after=gun, wear=dict(outfit="blazer", top="8c2f3a", hat="cap", hat_col="f4ead2"))


def c07_gun_and_first_step(s):
    fire = .45
    with q.Frame(s, dust=0, extra=dict(bob=1.5, clock="9:00:0%d" % (1 if s.u > 1.4 else 0), metres=["0 m"] * 8)) as f:
        boys(f, s.u, fire + .06)
        starter(f, s.u, fire)


cuts("c07_n2", (NIGHT, c07_lane_eight_crouch, V(760, 985, 860), "medium", False), (NIGHT, c07_gun_and_first_step, V(790, 930, 1400), "full", False), cues=[("the gun", .7)])

# ------------------------------------------------------------------ n3: the roof
CRACK = [(620, 610), (700, 560), (760, 590), (860, 500), (930, 520), (1040, 430), (1130, 455), (1210, 380), (1320, 410), (1400, 330), (1530, 360), (1640, 270)]
TWIGS = [(3, (900, 610), (980, 660)), (5, (1000, 330), (1050, 250)), (7, (1260, 500), (1240, 590)), (9, (1380, 230), (1300, 170)), (10, (1600, 450), (1690, 480))]


def c07_crack_runs_over_glass(s):
    k = ease(.55, 1.75, s.u) * (len(CRACK) - 1)

    def crack(c):
        n = int(k)
        if k <= 0:
            return
        pts = CRACK[:n + 1]
        if n < len(CRACK) - 1:
            a, b = CRACK[n], CRACK[n + 1]
            pts = pts + [(a[0] + (b[0] - a[0]) * (k - n), a[1] + (b[1] - a[1]) * (k - n))]
        for w, col, al in ((16, "9fd6ff", .25), (7, "eaf8ff", .9), (3, "ffffff", 1)):
            q.line(c, pts, col, w, al)
            for i, p1, p2 in TWIGS:
                if k > i + .4:
                    u = min(1., (k - i - .4) / 1.2)
                    a = CRACK[i]
                    q.line(c, [a, (a[0] + (p1[0] - a[0]) * u, a[1] + (p1[1] - a[1]) * u)] + ([(p1[0] + (p2[0] - p1[0]) * (2 * u - 1), p1[1] + (p2[1] - p1[1]) * (2 * u - 1))] if u > .5 else []), col, w * .7, al)
        x, y = pts[-1]
        if n < len(CRACK) - 1:
            for i in range(7):
                a = i * .9 + s.u * 20
                q.line(c, [(x, y), (x + 34 * math.cos(a), y + 34 * math.sin(a))], "ffffff", 2.5, .8)
        for i in range(14):                                                    # glass dust falls down from the line
            t0 = .75 + i * .08
            v = s.u - t0
            if v > 0:
                a = CRACK[(i * 5) % 11]
                q.oval(c, a[0] + (i % 3 - 1) * 14, a[1] + 40 * v + 330 * v * v, 4, 6, "dff4ff", 0)
    with q.Frame(s, dust=0) as f:
        f.still.append((1, crack))


SNAP = .62


def c07_roof_breaks_snap(s):
    clock = LP.Clock([(SNAP, None)])
    p = lane(8, B.SX - .30 + D.travel("BEN", "run", .35))
    w = min(s.u, SNAP)
    with q.Frame(s, clock, snap_at=(p["x"] + 300, p["floor"] - 180), extra=dict(glass=.55 * ease(-.12, SNAP, w) ** 1.0, bob=3., clock="9:00:04")) as f:
        for n in range(1, 8):
            go(f, f"LANE{n}", lane(n, B.SX - .30), 0, phase=0, t=.35 + .03 * ((n * 5) % 4) + f.wt)
        go(f, "BEN", p, 0, t=s.u, active=True, phase=.35, trail=s.u > SNAP, over=dict(emo="shock" if s.u > .35 else "focused", look=(.4, -1.)))


cuts("c07_n3", (NIGHT + "+roof", c07_crack_runs_over_glass, V(1200, 620, 1700), "wide", False), (NIGHT + "+withhole", c07_roof_breaks_snap, V(1200, 675, 2400), "wide", False), cues=[("cracks", .57)])
MOVE["c07_crack_runs_over_glass"] = lambda k, s, u: CM.shake(k, u, .55, 10, .5)
MOVE["c07_roof_breaks_snap"] = lambda k, s, u: CM.shake(k, u, .02, 26, .5)

# ------------------------------------------------------------------ n4: six hours
def c01(name):
    """an action of chapter 1 (the cold open is THIS moment: same picture, same people)"""
    import importlib.util
    import sys
    from pathlib import Path
    m = sys.modules.get("lastplace_shots_c01")
    if m is None:
        path = Path(__file__).with_name("shots_c01.py")
        spec = importlib.util.spec_from_file_location("lastplace_shots_c01", path)
        m = importlib.util.module_from_spec(spec); sys.modules["lastplace_shots_c01"] = m; spec.loader.exec_module(m)
    return getattr(m, name)


def c07_carry_under_glass_again(s):
    c01("c01_carry_under_glass")(s)


def streak(f, k, n):
    """time-lapse: a blue dash from a seat of the block to the next place on the grass, Ben at its head"""
    i, u = int(k), k - int(k)
    ids = [*range(80)]
    a, b = D.seat_of(ids[(i * 7) % 80]), D.grass_of(min(n, 79))
    A0, A1, A2 = (a["x"], a["y"]), (1200, 745), (b["x"], b["y"])
    way = lambda v: (A0[0] + (A1[0] - A0[0]) * v * 2.5, A0[1] + (A1[1] - A0[1]) * v * 2.5) if v < .4 else (A1[0] + (A2[0] - A1[0]) * (v - .4) / .6, A1[1] + (A2[1] - A1[1]) * (v - .4) / .6)
    x, y = way(u)
    d = 1 if A2[0] > A1[0] else -1

    def line(c):
        pts = [way(max(0., u - .5 + j * .05)) for j in range(11)]
        h = 90
        for w, al in ((26, .16), (13, .35), (5, .8)):
            q.line(c, [(px, py - h * .45) for px, py in pts], "2879dc", w, al)
    f.movers.append((y - 1, line))
    act(f, "BEN", "sprint", LP.on_floor(f.key, x, y), t=f.t * 1.3, d=d, active=True)


def c07_row_grows(s):
    """forty ... seventy: hours in two seconds"""
    t = s.u
    k = 40 * ease(-.25, .35, t) * .75 + 10 + 20 * ease(.75, 1.5, t) if t < .75 else 40 + 30 * ease(.75, 1.5, t)
    k = min(70, k)
    r = int(k * 20 / 70)
    b = int(k) - r
    with q.Frame(s) as f:
        D.rows(f, b, r)
        streak(f, t * 3.4, b)


def c07_counts_with_finger(s):
    key = f_key = STAND_GRASS
    t = s.u
    place = LP.on_floor(key, 1200, 1262)
    down = ease(.0, .55, t)
    with q.Frame(s) as f:
        import lp_crowd as CR
        f.still.extend(CR.Grass(f_key, 7, 8, (-4.0, -1.1), (1.15, 4.1), (4.2, 5.0), 5).items(0.))
        v = LP.on_floor(key, 1200 - 128, 1262)
        if t < .5:
            duo(f, "carry_under", ("BEN", "BOY"), place, d=-1, gait="jog", lift=.12 * (1 - down))
        else:
            act(f, "BOY", "chair_pose", v, t=0., d=-1)
            d = -1 if t < 1.05 else 1
            i = int((t - .5) / .19)

            def point(p):
                return dict(emo="focused" if t < 1.45 else "shock", look=(.9 * d, .25), mouth=.25 + .2 * (i % 2), face_roll=d * (.05 * math.sin(t * 16)))
            act(f, "BEN", "jog", D.shift(place, 60 * ease(.5, .9, t)), t=t, d=d, active=True, upper="point", over=point)


STAND_GRASS = "arena:stop+withhole"


def c07_hundred_and_thirty(s):
    with q.Frame(s) as f:
        f.saved(130)
        act(f, "BEN", "jog_look", LP.on_floor(HIGH, 1200, 1010), active=True, over=dict(emo="shock"))


cuts("c07_n4", (STAND, c07_carry_under_glass_again, (850, 760, 1.16), "wide", False), (HIGH, c07_row_grows, V(1200, 800, 1560), "wide", False),
     (STAND_GRASS, c07_counts_with_finger, V(1200, 1110, 850), "full", False), (HIGH, c07_hundred_and_thirty, V(1200, 960, 900), "wide", False),
     cues=[("forty", .38), ("then you", .6), ("a hundred", .82)])
MOVE["c07_carry_under_glass_again"] = lambda k, s, u: dict(k, cx=k["cx"] + 720 * min(1, u / 3.9), cy=k["cy"] - 20 * u / 3.9)
MOVE["c07_hundred_and_thirty"] = lambda k, s, u: dict(k, z=1.75 - .72 * ease(.0, s.duration, u), cy=990 - 40 * ease(0, s.duration, u))
MOVE["c07_row_grows"] = lambda k, s, u: dict(k, z=1.23 - .05 * u)

# ------------------------------------------------------------------ n5: he stops
BEN0 = "center"                                                      # (1200, 1089), the place of the cold open


def cover(k=1., t=0., squeeze=1., shake=1.):
    """knees fold (k), forearms over the head, eyes shut"""
    g = M.legs("BEN")
    r, y0 = g["head_r"], g["head_y"]

    def pose(p):
        w = .003 * shake * math.sin(math.tau * 8 * t)
        root = .055 + .145 * k
        y = y0 + root
        a = ease(.0, .8, k)
        lo, hi = {"l": (-.12, -.36 + root), "r": (.13, -.36 + root)}, {"l": (-r * .42, y - r * 1.04 + w), "r": (r * .52, y - r * 1.04 - w)}
        return dict(root_y=root, head_x=w, blink=squeeze, mouth=.12, emo="scared", look=(0, -.3), fx={"sweat"} if k > .9 else set(), arms_front=True,
                    reach={h: (lo[h][0] + (hi[h][0] - lo[h][0]) * a, lo[h][1] + (hi[h][1] - lo[h][1]) * a) for h in "lr"},
                    elbows={"l": (-.12 - r * 1.15 * a, (-.45 + root) * (1 - a) + (y + r * .10) * a), "r": (.12 + r * 1.15 * a, (-.45 + root) * (1 - a) + (y + r * .10) * a)})
    return pose


def c07_legs_give_up(s):
    with q.Frame(s) as f:
        D.stand(f, 130, walkers=(1, 2))
        act(f, "BEN", "jog_tired", D.shift(LP.at(STAND, BEN0), 5 * math.sin(s.u * 40)), t=s.u * (1 - .10 * s.u), active=True, over=dict(emo="scared" if s.u > 1.2 else "sad"))


def c07_flash_warehouse_dust(s):
    key = "warehouse:night"
    with q.Frame(s, dust=0) as f:
        def cloud(c):                                                   # one wall of dust rolls out of the door toward us
            t = s.u + .15
            grow = 1 - (1 - min(1., t / 1.5)) ** 2
            for ring, col in ((0, "6f5f63"), (1, "8c7a74"), (2, "a99688")):
                balls = []
                for i in range(9):
                    v = (i / 8 - .5) * 2
                    w = (330 + 900 * grow) * (1 - .16 * ring)
                    x = 1655 + (1300 - 1655) * grow + v * w * .5
                    y = 610 + (300 + 95 * ring) * grow - (1 - v * v) * (190 + 260 * grow) * (1 - .25 * ring) + 18 * math.sin(4 * t + i * 1.7 + ring)
                    balls.append((x, y, (62 + 150 * grow) * (.8 + .32 * ((i * 5 + ring * 3) % 4) / 3)))
                FX.puffs(c, balls + [(1655 + (1300 - 1655) * grow, 700 + 330 * grow, 150 + 300 * grow)], col, .97, 0)
        f.still.append((1300, cloud))


def running_reflection(f, phase):
    """The suspended glass shows the second runner's feet before Ben can see her."""
    def glass(c):
        import motionqa as MQ
        pts = [(1305, 790), (1450, 763), (1421, 895), (1326, 878)]
        q.poly(c, [(x,y+5) for x,y in pts], "596487", 2)
        q.poly(c, pts, "b3c4df", 2)
        c.save()
        c.new_path()
        for xy in pts:
            c.line_to(*xy)
        c.close_path()
        c.clip()
        # Reflection only. Avoid registering a second body in the scene.
        rec, MQ._rec = MQ._rec, None
        try:
            c.push_group()
            q.actor(c, "ROSIE", "jog", 1374, 865, phase, 1,
                    191 / C.height("ROSIE", 1.), f.lid,
                    wear=dict(top="62647e", shoes="baa1b9" if f.lid=="c07_n5" else "f979a9"),
                    over=dict(no_shadow=True))
            c.pop_group_to_source()
            c.paint_with_alpha(.75)
        finally:
            MQ._rec = rec
        q.line(c, [(1300,895),(1390,755)], "ffffff", 14, .39)
        q.line(c, [(1360,915),(1460,762)], "ffffff", 5, .62)
        c.restore()
        q.line(c, pts[:2], "ffffff", 3)
    f.movers.append((1150,glass))


def c07_he_stands_still(s):
    t = s.u
    k = ease(1.45, 2.05, t)
    with q.Frame(s) as f:
        D.stand(f, 130, walkers=(1, 2), cull=True)
        running_reflection(f,t)
        p = LP.at(STAND, BEN0)
        if t < .42:
            act(f, "BEN", "jog_tired", p, t=t * (1 - t), active=True)
        elif k <= 0:
            act(f, "BEN", "idle", p, active=True, over=dict(emo="scared", look=(.15, -.9 * ease(.9, 1.2, t)), mouth=.35, fx={"sweat"}, root_y=.012 + .004 * math.sin(t * 34)))
        else:
            act(f, "BEN", "cower", p, active=True, over=cover(k, t, ease(1.75, 1.95, t)))


def c07_eyes_squeezed_shut(s):
    with q.Frame(s) as f:
        D.stand(f, 130, walkers=(1, 2), cull=True)
        running_reflection(f,s.u+2.6)
        act(f, "BEN", "cower", LP.at(STAND, BEN0), active=True, over=cover(1, s.u, 1))


cuts("c07_n5", (STAND, c07_legs_give_up, V(1200, 925, 720), "full", False), ("warehouse:night", c07_flash_warehouse_dust, V(1420, 640, 1700), "wide", False),
     (STAND, c07_he_stands_still, V(1200, 930, 740), "full", False), (STAND, c07_eyes_squeezed_shut, V(1200, 900, 500), "medium", False),
     cues=[("just like", .25), ("you stop", .49), ("and you", .82)])
MOVE["c07_flash_warehouse_dust"] = lambda k, s, u: CM.shake(k, u, .05, 24, .6)

# ------------------------------------------------------------------ n6: nothing falls, somebody runs
def c07_shard_has_not_moved(s):
    t = s.u
    op = ease(.85, 1.05, t)
    p = LP.at(STAND, BEN0)
    with q.Frame(s) as f:
        D.stand(f, 130, walkers=(1, 2), cull=True)
        running_reflection(f,t+4.2)
        f.still.append((p["floor"] + 1, lambda c: B.shard(c, 1232, 712, 62, 12, .5)))

        def ben(c, bl):
            pose = lambda q_: {**cover(1, 0., bl, 0.)(q_), "look": (.25, -1.)}
            r = q.actor(c, "BEN", "cower", p["x"], p["floor"], t, 1, p["scale"], f.lid, over=pose, state=dict(medal="off"))
            D.hang(c, r)
            return r

        def paint(c):
            r = f.s.rigs["BEN"] = ben(c, 1.)
            if op > 0:                                                    # ONE eye: the same picture again, cut to that half of the face
                hx, hy, R = r["head"]
                import motionqa as MQ
                rec, MQ._rec = MQ._rec, None
                c.save(); c.rectangle(hx + .06 * R, hy - .36 * R, 1.0 * R, .62 * R); c.clip()
                ben(c, 1 - op); c.restore()
                MQ._rec = rec
        f.movers.append((p["floor"], paint))


BIG = "X429:adult:m"


def rosie_carries(f, p, d, gait="jog", face=None, t=None):
    """Lock his shoulders to her back. Fold the knees, with the boots trailing clear of her stride."""
    import la_acting as A
    t = f.t if t is None else t
    sc, floor = p["scale"], p["floor"]
    h = C.height("ROSIE", sc)
    legs, bounce, travel = X._legs_on(gait, t, d, "ROSIE", 1.)
    x = p["x"] + travel*h
    girl = X._base(d, 1., lean=.47*d, root_y=.032+bounce, face_roll=-.27*d,
                   reach=X._hands_side(d), _holding=True, **legs)
    front, back = X.lead(d)
    rig = X.probe("ROSIE", x, floor, girl, t, sc)
    sx, sy = rig["collar"]
    man = X._base(d, .95, emo="shock", mouth=.38, face_yaw=.65*d, face_roll=-.54*d,
                  look=(.7*d, -.15), reach=X._hands_side(d))
    man.update(_rot=.66*d, _mq_air=True, no_shadow=True,
               ankles={front:(-.135*d,-.085), back:(-.165*d,-.142)})
    xx, yy = X.at_shoulder(BIG, sx-.261*d*h, sy-.257*h, man, sc)
    grips = {front:(sx+.098*d*h,sy+.10*h), back:(sx+.04*d*h,sy+.15*h)}
    man = X.touch(man, BIG, xx, yy, sc, **grips)
    hands = X.probe(BIG, xx, yy, man, 0, sc)["hands"]
    girl = X.touch(girl, "ROSIE", x, floor, sc, **{
        side:(u+.045*d*h,v+.035*h) for side,(u,v) in hands.items()})
    girl["elbows"] = {label:(u-.09*d,v+.095) for label,(u,v) in girl["reach"].items()}

    def paint(c):
        outfit = dict(D.wear("ROSIE", f.lid)[1], emo="focused", fx={"sweat"})
        outfit.update(face or {})
        if f.s.shot.line["who"] == "ROSIE":
            outfit["mouth"] = core.speaking(f.s.shot, f.s.t)
        old = A._WEAR.copy()
        try:
            A._WEAR.update({BIG:D.SUIT, "ROSIE":outfit})
            rigs = X._duo(c,t,sc,[(BIG,xx,yy,man),("ROSIE",x,floor,girl)],
                          (BIG,), [(BIG,back),("ROSIE",back)])
        finally:
            A._WEAR.clear()
            A._WEAR.update(old)
        for name in (BIG,"ROSIE"):
            f.s.rigs[name] = rigs[name]
            D.LAST[name] = rigs[name]["head"]
        a,b = rigs[BIG]["hands"][front]
        XF.tint(c,lambda c: XF.ob.hot_dog(c,a+.085*d*h,b-.012*h,h*.59))
    f.movers.append((floor,paint))


def c07_somebody_is_running(s):
    """from behind his shoulder: something pink between the rows"""
    t = s.u
    with q.Frame(s) as f:
        D.stand(f, 130, cull=True, keep=((4, 4.45, .1),))
        t0, v = .35, 2.0
        xm = 2.3 + v * max(0., t - t0)
        if xm < 4.45:                                                   # along row 4, half hidden: something pink
            rosie_carries(f, D.tier(4, xm), 1, t=t)
        else:
            k = (xm - 4.45) / v / .42                                       # down the aisle, then toward him
            if k < 4.6:
                rosie_carries(f, D.g(STAND, 4.45, B.t_row(4)[0] - k * B.TD, max(0., B.t_row(4)[1] - k * B.TRISE)), 1, t=t)
            else:
                rosie_carries(f, st(6.05, 4.45 - (k - 4.6) * .42 * v), -1, t=t)
        near = D.g(STAND, -.10, 3.35)
        turn = ease(1.6, 2.2, t)
        if t > 2.45:
            act(f, "BEN", "jog", near, active=True, over=dict(emo="shock", mouth=.6, look=(.96,-.28), face_yaw=1.))
            return
        D.back(f, "BEN", near, pose=dict(root_y=.10 * (1 - ease(.2, .9, t)), look=(0, 0), face_roll=.10 * turn, head_x=.012 * turn))


cuts("c07_n6", (STAND, c07_shard_has_not_moved, V(1210, 850, 560), "medium", False), (STAND, c07_somebody_is_running, V(1530, 900, 1210), "full", False), cues=[("and behind", .28)])
MOVE["c07_shard_has_not_moved"] = lambda k, s, u: dict(k, cy=k["cy"] - 40 * (1 - ease(.3, .9, u)))

# ------------------------------------------------------------------ r1, n7, r1b
ROSE = st(5.7, 1.75)


def ben_listens(f, d=1, emo="shock", x=0., jog=True, **kw):
    act(f, "BEN", "jog" if jog else "idle", D.shift(LP.at(STAND, BEN0), x), d=d, active=True, over=dict(emo=emo, look=(.9 * d, 0), **kw))


def c07_rosie_talks(s):
    with q.Frame(s) as f:
        D.stand(f, 130, cull=True)
        rosie_carries(f, ROSE, -1, face=dict(emo="smile", fx={"sweat", "blush"}))


def c07_very_large_man(s):
    with q.Frame(s) as f:
        D.stand(f, 130, cull=True)
        ben_listens(f, x=-85, mouth=.5 if s.u < 2.6 else .1)
        rosie_carries(f, ROSE, -1, face=dict(emo="focused", fx={"sweat", "blush"}, mouth=.35))


cuts("c07_r1", (STAND, c07_rosie_talks, V(1530, 923, 765), "medium", False))


# the memory: the night on the stairs, from HER side (same places as c03_n8)
HALLS = "hall:stop"


def on_step(i, dx=0.):
    p = LP.high(HALLS, f"step{i}")
    p.pop("seat")
    return D.shift(p, dx)


def c07_memory_his_face(s):
    """she stands above him, he talks and talks"""
    t = s.u
    with q.Frame(s) as f:
        act(f, "BEN", "jog", LP.on_floor(HALLS, 1010, 996), d=-1, active=True, upper="talk", state=dict(medal="under", shoes="normal"),
            over=dict(emo="sad" if t > 1.1 else "worried", mouth=.15 + .5 * abs(math.sin(t * 9.5)) * (.6 + .4 * math.sin(t * 2.3)), look=(-.8, -.35)))
        near = dict(x=560, floor=1085, scale=on_step(1)["scale"] * 1.6)
        D.back(f, "ROSIE", near, t=0., active=False, outfit="pyjama")


def yawner(c, f, p, tear=0.):
    """frozen in the yawn of c03_n8; only her eyes have their colour"""
    who, w, _ = D.wear("ROSIE", f.lid, outfit="pyjama")

    def girl(c):
        return q.actor(c, "ROSIE", "yawn", p["x"], p["floor"], 2.30, 1, p["scale"], f.lid, wear=dict(outfit="pyjama"), over=dict(blink=.05, look=(.84, .21), emo="sad"))
    f.s.rigs["ROSIE"] = r = XF.tint(c, girl)
    import ifnlib as I
    import motionqa as MQ
    eyes = [(*c.device_to_user(a, b), abs(c.device_to_user_distance(e, 0)[0])) for _, a, b, e in I.LAST_EYES]
    c.save(); c.new_path()
    for x, y, e in eyes:
        c.save(); c.translate(x, y); c.scale(1.12 * e, 1.5 * e); c.new_sub_path(); c.arc(0, 0, 1, 0, math.tau); c.restore()
    c.clip()
    rec, MQ._rec = MQ._rec, None
    girl(c)
    MQ._rec = rec
    c.restore()
    for i, (x, y, e) in enumerate(eyes):
        q.oval(c, x, y + 1.15 * e, .55 * e, .20 * e, "c9efff", 0, .9)
        u = min(1., max(0., tear - .3 * i))
        if u:
            q.oval(c, x + (.25 - .3 * i) * e, y + (1.35 + 1.5 * u) * e, .20 * e, .32 * e, "bfe9ff", 1.4)


def c07_memory_wet_eyes(s):
    with q.Frame(s) as f:
        p = on_step(3)
        f.movers.append((p["floor"], lambda c: yawner(c, f, p, ease(.5, 1.7, s.u))))


cuts("c07_n7", (STAND, c07_very_large_man, V(1420, 930, 860), "full", False), (HALLS, c07_memory_his_face, V(850, 690, 760), "medium", False),
     (HALLS, c07_memory_wet_eyes, V(680, 505, 430), "medium", False), cues=[("it started", .48), ("she heard", .77)])
NEW_TIME |= {"c07_n5_02", "c07_n5_03", "c07_n7_02", "c07_r1b_01"}


def c07_far_half_is_hers(s):
    with q.Frame(s) as f:
        f.saved(130)
        a, b = LP.on_floor(HIGH, 1165, 1012), LP.on_floor(HIGH, 1262, 1012)
        act(f, "BEN", "jog", a, active=True, over=dict(emo="shock", look=(.9, 0)))
        look = ease(1.5, 1.8, s.u)
        act(f, "ROSIE", "jog", b, active=True, d=-1, upper="idle" if look < .5 else "point", bubble=-1)


cuts("c07_r1b", (HIGH, c07_far_half_is_hers, V(1340, 955, 900), "wide", False))


def c07_ben_asks_why(s):
    with q.Frame(s) as f:
        D.stand(f, 130, cull=True)
        ben_listens(f, x=-85, jog=True, emo="sad")
        act(f, "ROSIE", "jog", ROSE, active=True, d=-1)


cuts("c07_b1", (STAND, c07_ben_asks_why, V(1175, 905, 500), "medium", True))


# r2: the bow. The insert lies inside her line, so both shots are "no dialogue" and the bubble is drawn here
def c07_shoes_tied_with_bow(s):
    with q.Frame(s) as f:
        D.stand(f, 130, cull=True)
        act(f, "BEN", "jog", D.shift(LP.at(STAND, BEN0), -85), active=True, after=lambda c, r: D.bow(c, r))
        act(f, "ROSIE", "jog", ROSE, active=True, d=-1)


def c07_rosie_laughs_and_cries(s):
    m = core.speaking(s.shot, s.t)
    with q.Frame(s) as f:
        D.stand(f, 130, cull=True)
        ben_listens(f, x=-85, jog=True)
        act(f, "ROSIE", "jog", ROSE, active=True, d=-1, over=dict(emo="laughcry" if s.u < 1.3 else "cry", mouth=max(.06, m), fx={"sweat", "blush"}))




def _r2_bubble(c, shot, u, t, camera):
    if shot.action == "c07_shoes_tied_with_bow":
        return D.bubble(c, shot, t, camera, at=(1510, 210), tip=(1900, 40))
    head = D.LAST.get("ROSIE")
    if head:
        x, y = CM.world_to_screen(camera, head[0] - 1.06 * head[2], head[1] + .62 * head[2])
        D.bubble(c, shot, t, camera, at=(380, 190), tip=(x, y))


OVER["c07_shoes_tied_with_bow"] = OVER["c07_rosie_laughs_and_cries"] = _r2_bubble
cuts("c07_r2", (STAND, c07_shoes_tied_with_bow, V(1328, 1078, 485), "medium", False), (STAND, c07_rosie_laughs_and_cries, V(1530, 930, 600), "medium", False), cues=[("i was", .54)])


def c07_wipes_nose_on_shoulder(s):
    t = s.u
    k = ease(1.05, 1.3, t) * (1 - ease(2.0, 2.3, t))
    with q.Frame(s) as f:
        D.stand(f, 130, cull=True)
        ben_listens(f, x=-85, jog=True, emo="smile")
        act(f, "ROSIE", "jog", ROSE, active=True, d=-1, over=dict(emo="shame" if t < 1.4 else "smile", fx={"sweat", "blush"}, blink=k))


cuts("c07_r3", (STAND, c07_wipes_nose_on_shoulder, V(1385, 940, 760), "medium", True))
MOVE["c07_wipes_nose_on_shoulder"] = lambda k, s, u: dict(k, cx=1385 + 1.5 * u, cy=940 - 3 * math.sin(u * 17), z=V(1385, 940, 760)[2] * (1 + .003 * u))   # Ben stays in the picture


def c07_run_with_me(s):
    k = ease(.0, .3, s.u)
    with q.Frame(s) as f:
        D.stand(f, 130, cull=True)

        def hand(p):
            dy = p.get("root_y", 0.)
            return dict(emo="smile", look=(.9, 0), reach={**p["reach"], "r": (.10 + .25 * k, -.40 - .24 * k + dy)})
        act(f, "BEN", "jog", D.shift(LP.at(STAND, BEN0), -20), active=True, over=lambda p: hand(p) if "reach" in p else dict(emo="smile"), upper="idle")
        act(f, "ROSIE", "jog", ROSE, active=True, d=-1, over=dict(emo="happy", fx={"sweat", "blush"}))


cuts("c07_b2", (STAND, c07_run_with_me, V(1390, 935, 800), "medium", True))


# ------------------------------------------------------------------ n9: as long as she runs
HALL = STAND_GRASS


def grass_rows(f, wt=0.):
    import lp_crowd as CR
    f.still.extend(CR.Grass(HALL, 10, 10, (-6.2, -2.3), (2.4, 6.3), (4.35, 5.0), 5).items(wt))


def orbit(f, t, r=1.15, x=1200, z=4.75, w=1.75):
    """Rosie runs a circle round him, feet at the speed of her stride"""
    a = w * t + 2.2
    xm = (x - 1200) * z / 1000 + r * math.cos(a)
    zz = z + .42 * r * math.sin(a)
    vx = -math.sin(a)
    d = 1 if vx >= 0 else -1
    act(f, "ROSIE", "run", D.g(HALL, xm, zz), t=t * .85, d=d, active=True, over=lambda p: dict(emo="happy", motion_yaw=d * (.35 + .95 * abs(vx)) if abs(vx) < .9 else p["motion_yaw"]))


def c07_circle_round_him(s):
    with q.Frame(s) as f:
        D.block(f, 150)
        grass_rows(f)
        act(f, "BEN", "idle", D.g(HALL, 0, 4.75), active=True, over=dict(emo="shock" if s.u < 2.2 else "smile", look=(math.cos(1.75 * s.u + 2.2), -.1 if s.u < 2.2 else -.9)))
        orbit(f, s.u)


def c07_quiet_feet(s):
    t = s.u
    k = ease(.3, .7, t)
    with q.Frame(s) as f:
        grass_rows(f)
        act(f, "BEN", "idle", D.g(HALL, 0, 4.75), active=True, over=dict(emo="neutral" if t < 1.6 else "smile", look=(.25, .95 * k), face_roll=.10 * k, face_yaw=.25))
        orbit(f, t + 1.4)


cuts("c07_n9", (HALL, c07_circle_round_him, V(1200, 745, 2130), "wide", False), (HALL, c07_quiet_feet, V(1200, 1120, 760), "full", False), cues=[("but as", .52)])

# ------------------------------------------------------------------ n10: he sits, she runs, a relay
SIT0 = -.03                                                          # seat 12, row 0
FREE = ((0, SIT0, .3), (0, SIT0 + .78, .3), (0, SIT0 + 1.56, .3))


def seated_ben(f, t, **over):
    br = math.sin(math.tau * .32 * t)
    act(f, "BEN", "sofa", D.tier(0, SIT0), seat=SEAT, active=True, t=0., layer=2,
        over=lambda p: {"emo": "relief", "blink": 1., "mouth": .22 + .12 * br, "look": (0, 0), "root_y": p["root_y"] + .003 * br, "fx": {"sweat"}, "ankles": {"l": (-.125, -.012), "r": (.125, -.012)}, "face_roll": .07, **over})


REST_PASSENGER = "X41:adult:f"


def rest_relay(f, t):
    # Keep a clear strip between the runner and the sleeping boy.
    duo(f, "carry_under", ("ROSIE", REST_PASSENGER), st(5.8, 1.01),
        t=t, d=-1, gait="jog", faces={"ROSIE": dict(emo="focused", fx={"sweat"})})


def c07_ben_sits_down(s):
    t = s.u
    k = ease(1.45, 1.95, t)
    with q.Frame(s) as f:
        D.stand(f, 150, keep=FREE, cull=True)
        if k <= 0:                                                       # one step back to the seat
            act(f, "BEN", "idle", D.tier(0, SIT0), active=True, layer=2, over=dict(emo="sad", look=(.4, .5), fx={"sweat"}, root_y=.01 + .004 * math.sin(30 * t)))
        else:
            seated_ben(f, t, blink=ease(1.9, 2.2, t), root_y=M.pose("sofa", 0, 1, "BEN")["root_y"] * 1. - .12 * (1 - k))
        rest_relay(f, t)


def c07_first_rest_in_six_hours(s):
    t = s.u
    with q.Frame(s) as f:
        D.stand(f, 150, keep=FREE, cull=True)
        seated_ben(f, t)
        rest_relay(f, t + 3.1)


def c07_relay_hands_slap(s):
    t = s.u
    with q.Frame(s) as f:
        D.stand(f, 150, keep=FREE, cull=True)
        act(f, REST_PASSENGER, "sofa", D.tier(0, SIT0 + 1.56), seat=SEAT, t=0., layer=3)
        duo(f, "hand_slap", ("ROSIE", "BEN"), st(5.7, -.3), t=t, d=1, medal=True, after=None)


cuts("c07_n10", (STAND, c07_ben_sits_down, V(1190, 910, 800), "full", False), (STAND, c07_first_rest_in_six_hours, V(1196, 860, 520), "medium", False),
     (STAND, c07_relay_hands_slap, V(1200, 930, 900), "full", False), cues=[("for the", .38), ("then you", .72, -.2)])

# ------------------------------------------------------------------ n11: Omar on the stairs
def omar_pushes(f, live=False):
    """Omar on the lowest step of the right aisle, both hands on the trolley, on his way to Ben. Violet, mid-push."""
    cart = st(5.95, 3.35)
    om = st(5.95, 4.22)
    m = cart["scale"] * C.PPM
    f.still.append((cart["floor"], lambda c: q.prop(c, "trolley", cart["x"], cart["floor"], m, "", 0, -1)))
    grip = cart["x"] + .52 * m, cart["floor"] - .93 * m

    def reach(p):
        H = C.height("OMAR", om["scale"])
        u, v = (grip[0] - om["x"]) / H, (grip[1] - om["floor"]) / H
        return dict(reach={"l": (u, v), "r": (u + .012, v + .006)}, emo="scared", mouth=.85, look=(-.95, .05), blink=0.)
    act(f, "OMAR", "walk", om, t=.22, d=-1, over=reach, mouth=False)


def c07_omar_frozen_mid_push(s):
    with q.Frame(s) as f:
        D.stand(f, 180, keep=FREE, cull=True)
        omar_pushes(f)
        act(f, "BEN", "jog", D.shift(LP.at(STAND, BEN0), 60 + 60 * ease(1.4, 2.2, s.u)), active=True, over=dict(emo="shock" if s.u > 1.5 else "neutral", look=(.9, 0)))


def c07_straight_at_him(s):
    t = s.u
    soft = ease(1.0, 1.5, t)
    with q.Frame(s) as f:
        D.stand(f, 180, keep=FREE, cull=True)
        omar_pushes(f)
        act(f, "BEN", "jog", st(5.7, 2.25), d=1, active=True, over=dict(emo="shock" if t < .9 else "sad" if t < 1.7 else "smile", look=(.9 - 1.7 * ease(.8, 1.0, t) * (1 - ease(1.5, 1.7, t)), .1), mouth=.1, fx={"blush"} if soft > .5 else set()))


cuts("c07_n11", (STAND, c07_omar_frozen_mid_push, V(1640, 900, 1060), "full", False), (STAND, c07_straight_at_him, V(1760, 930, 620), "medium", False), cues=[("he was", .58)])

# ------------------------------------------------------------------ n12: six in a trolley
SIX = ("X33:adult:m", "X41:adult:f", "X55:elder:m", "X62:teen:f", "X78:kid:m", "X83:adult:m")


def passenger_cart(c, x, y, m, d=1, layer="back", roll=0.):
    return q.prop(c, "trolley", x, y, m, "passenger_" + layer, d=d)


def cargo(who, m):
    """stiff people stacked in the basket, all still sitting on chairs that are not there"""
    def paint(c, g):
        x0, y0 = g["handle"]
        spots = ((.30, -.02, 1), (.62, .06, -1), (.88, -.04, 1), (.42, -.42, -1), (.74, -.40, 1), (.58, -.66, 1))
        for w, (dx, dy, d) in zip(who, spots):
            sc = m / C.PPM
            XF.tint(c, lambda c: M.draw(c, "chair_pose", w, x0 + dx * m, y0 + (.52 + dy) * m, 0., d, sc * .92, emo="shock", props=False))
    return paint


def push(f, who_in, x, floor, t, gait="run", d=1, key=None, face=None):
    p = LP.on_floor(key or f.key, x, floor)

    def paint(c):
        reg = XF.ob.REG["trolley"]
        fn = reg["fn"]
        try:                                                             # the trolley belongs to the stopped world: violet
            reg["fn"] = lambda c, *a, **k: XF.tint(c, lambda c: passenger_cart(c, *a, **k))
            r, g = X.push_rolling(c, "trolley", "BEN", x, floor, t, d, p["scale"], gait, cargo=cargo(who_in, p["scale"] * C.PPM) if who_in else None)
        finally:
            reg["fn"] = fn
        D.hang(c, r)
        f.s.rigs["BEN"] = r
    f.movers.append((floor, paint))


def c07_six_in_the_trolley(s):
    with q.Frame(s) as f:
        grass_rows(f)
        push(f, SIX, 420, 1225, s.u)


def c07_omar_goes_on_top(s):
    t = s.u
    k = ease(.35, 1.1, t)
    with q.Frame(s) as f:
        D.stand(f, 180, keep=FREE, cull=True)
        cart = st(5.75, 3.25)
        m = cart["scale"] * C.PPM

        def trolley(c):
            g = passenger_cart(c, cart["x"], cart["floor"], m)
            cargo(SIX[:5], m * .96)(c, g)
            passenger_cart(c, cart["x"], cart["floor"], m, layer="front")
        f.still.append((cart["floor"] - 1, trolley))
        duo(f, "carry_under", ("BEN", "OMAR"), st(5.7, 1.85 + .48 * k), t=t, d=1, gait="jog", pose2=M.pose("walk", .22, -1, "OMAR"), lift=.05 + .40 * k, faces={"BEN": dict(emo="smile"), "OMAR": dict(emo="shout", mouth=.8)}, layer=2, medal=True)


cuts("c07_n12", (HALL, c07_six_in_the_trolley, V(950, 1000, 1240), "full", False), (STAND, c07_omar_goes_on_top, V(1720, 900, 760), "full", False), cues=[("even", .48)])
MOVE["c07_six_in_the_trolley"] = lambda k, s, u: dict(k, cx=k["cx"] + 330 * u / s.duration)


# ------------------------------------------------------------------ n13: two hundred, two hands, four feet
def c07_two_hundred_rows_full(s):
    with q.Frame(s) as f:
        f.saved(200)
        act(f, "BEN", "jog_look", LP.on_floor(HIGH, 1166, 1012), active=True, over=dict(emo="smile"))
        act(f, "ROSIE", "jog", LP.on_floor(HIGH, 1240, 1012), active=True, d=-1, over=dict(emo="happy"))


HANDS = 4.62                                                         # metres from the lens; both stand here from n13 to n15


def holding(f, t, calm=0., look_=0., grip=1., clock_live=True):
    """hand in hand; calm 0 = both jog, 1 = both stand"""
    b, r = D.g(HALL, -.31, HANDS), D.g(HALL, .31, HANDS)
    mb, mr = C.height("BEN", b["scale"]), C.height("ROSIE", r["scale"])
    y = b["floor"] - .60 * b["scale"] * C.PPM
    for name, p, H, d, hand, phase in (("BEN", b, mb, 1, "r", 0.), ("ROSIE", r, mr, -1, "l", .24)):
        aim = (1200 - p["x"]) / H, (y - p["floor"]) / H
        k = 1. - calm

        def over(p_, aim=aim, hand=hand, d=d):
            base = dict(p_.get("reach") or {})
            other = "l" if hand == "r" else "r"
            h0 = base.get(hand, ((.13 if hand == "r" else -.13), -.40))
            base[hand] = (h0[0] + (aim[0] - h0[0]) * grip, h0[1] + (aim[1] - h0[1]) * grip)
            base.setdefault(other, ((-.14 if hand == "r" else .14), -.385))
            return dict(reach=base, emo="smile" if calm < .5 else "focused", look=(.8 * d * (1 - look_), -.8 * look_), motion_yaw=d * .22, elbows={})
        pose = X.jog_with(M.pose("idle", 0, d, name), t * 1. + phase, d, name, .85 * max(.001, k)) if k > .02 else M.pose("idle", 0, d, name)
        act(f, name, "idle", p, t=t, d=d, active=True, p=pose, over=over)


def c07_takes_her_hand(s):
    with q.Frame(s) as f:
        grass_rows(f)
        holding(f, s.u, 0., 0., ease(.15, .55, s.u))


def c07_four_feet_slow_down(s):
    with q.Frame(s) as f:
        grass_rows(f)
        holding(f, s.u * (1 - .18 * s.u), ease(.35, 1.15, s.u), 0.)


cuts("c07_n13", (HIGH, c07_two_hundred_rows_full, V(1200, 940, 1500), "wide", False), (HALL, c07_takes_her_hand, V(1200, 1085, 520), "medium", False),
     (HALL, c07_four_feet_slow_down, V(1200, 1190, 430), "medium", False), cues=[("you take", .32), ("and you", .69)])

# ------------------------------------------------------------------ n14: the roof comes down on empty chairs
LAND = .28


def c07_roof_lands_on_empty_chairs(s):
    clock = LP.Clock([(-1, LAND)])
    t = s.u - LAND
    glass = .55 + .45 * min(1., max(0., t) / .42) ** 1.6
    with q.Frame(s, clock, snap_at=(1200, 1200), extra=dict(glass=glass)) as f:
        D.stand(f, 200)
        hat = D.tier(1, 1.55)
        f.still.append((hat["floor"] - 1, lambda c: (q.oval(c, hat["x"], hat["floor"] - .30 * 130, 34, 9, "c9a45c", 2), q.poly(c, [(hat["x"] - 18, hat["floor"] - 41), (hat["x"] - 15, hat["floor"] - 62), (hat["x"] + 15, hat["floor"] - 62), (hat["x"] + 18, hat["floor"] - 41)], "c9a45c", 2), q.rect(c, hat["x"] - 18, hat["floor"] - 47, 36, 6, q.CRIM))))

        def rain(c):                                                     # thousands of splinters, bounce and lie
            rnd = random.Random(5)
            for i in range(420):
                xm, z = rnd.uniform(-7.5, 8), rnd.uniform(5.2, 14.)
                k = max(0, min(B.TR - 1, int((z - B.TZ) / B.TD)))
                end = B.t_row(k)[1] + .05 if z > B.TZ else .02
                t0 = .26 + rnd.random() * .75
                v = t - t0
                h0 = 5.5
                fall = .42
                if t < t0 - fall:
                    continue
                if v < 0:
                    h = end + h0 * (1 - ((v + fall) / fall) ** 2); st_ = 1
                else:
                    b = max(0., v * (3.2 * (.4 + rnd.random() * .6)) - 4.9 * v * v)
                    h, st_ = end + b, 0
                    xm += (rnd.random() - .5) * 1.2 * min(v, .5)
                x, y = LP.pt(SNIGHT, xm, z, h)
                r = 110 / z * (.35 + .6 * ((i * 7) % 5) / 5)
                a = i * 1.3 + (v * 9 if h > end + .02 else 0)
                if st_:
                    q.line(c, [(x, y - 46), (x, y)], "eaf8ff", 2.2, .55)
                q.poly(c, [(x + r * math.cos(a), y + r * .8 * math.sin(a)), (x + r * .7 * math.cos(a + 2.2), y + r * .6 * math.sin(a + 2.2)), (x + r * .8 * math.cos(a + 4), y + r * .7 * math.sin(a + 4))], "dff4ff" if i % 3 else "a9d6ea", .8)
        if t > 0:
            f.still.append((1340, rain))


cuts("c07_n14", (SNIGHT + "+withhole", c07_roof_lands_on_empty_chairs, V(1200, 700, 2060), "wide", False))
MOVE["c07_roof_lands_on_empty_chairs"] = lambda k, s, u: CM.shake(CM.shake(k, u, LAND + .34, 34, .55, 2), u, LAND + .75, 16, .5, 5)

# ------------------------------------------------------------------ n15: everybody sits
DONE = dict(glass=1., metres=["100 m"] * 7 + ["2 m"])
HNIGHT, HIGHN = "arena:night+withhole", "arena:night+high+withhole"


def c07_two_hundred_sit_down(s):
    with q.Frame(s, dust=0, extra=dict(bob=1.2, clock="9:00:05", **DONE)) as f:
        D.rows(f, 100, 100, max(.001, s.u - .28), None)
        act(f, "BEN", "pant", LP.on_floor(HIGHN, 1166, 1012), t=s.u, active=True)
        act(f, "ROSIE", "idle", LP.on_floor(HIGHN, 1240, 1012), t=s.u, d=-1, active=True, over=dict(emo="happy"))


def c07_hot_dog_bite(s):
    """he looks at it. he looks up. he bites."""
    t = s.u
    k = ease(1.15, 1.45, t) * (1 - ease(1.75, 1.95, t))
    chew = t > 1.8
    p = D.g(HNIGHT, -.1, 4.75)
    with q.Frame(s, dust=0, extra=dict(clock="9:00:09", **DONE)) as f:
        import lp_crowd as CR
        f.still.extend(CR.Grass(HALL, 5, 6, (-3.2, -.85), (.95, 3.3), (4.5, 5.6), 12).items(2.4 + t))

        def over(p_):
            hx, hy = M.legs(BIG)["head_r"], 0
            top = p_["root_y"]
            mouth = M.legs(BIG)["head_y"] + top + .055
            a = (.17, -.36 + top * .45)
            b = (.14, mouth + .055)
            return dict(emo="shock" if t < .5 else "neutral", look=((.35, .8) if t < .75 or t > 1.0 else (-.6, -.7)), blink=1. if .9 < t < 1.0 or (chew and int(t * 3) % 3 == 0) else 0., mouth=.75 * k * (t < 1.55) + (.28 * abs(math.sin(t * 13)) if chew else .1),
                        elbows={"r": (.045, -.21)}, reach={"l": (-.17, -.12), "r": (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)}, arms_front=True)

        def dog(c, r):
            x, y = r["hands"]["r"]
            m = r["h"] / 1.75
            c.save()
            if t > 1.6:                                                  # a bite is gone
                c.rectangle(x - m, y - m, 2 * m, 2 * m)
                for i in range(3):
                    c.new_sub_path(); c.arc(x - .115 * m, y - .06 * m + .045 * m * i, .036 * m, 0, math.tau)
                c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
            XF.ob.hot_dog(c, x-.105*m*k, y-.035*m*k, m * 1.25)
            c.restore()
        w = dict(outfit="suit", top=D.SUIT["top"])
        act(f, BIG, "sit_floor", p, t=t, d=1, over=over, after=dog, wear=w)


def c07_ben_lies_in_lane_eight(s):
    t = s.u
    with q.Frame(s, dust=0, extra=dict(bob=1.5, clock="9:00:14", **DONE)) as f:
        def fire(c, r):
            pass
        act(f, "BEN", "lie_back", lane(8, .2), t=t, active=True, thumb=t > .9, over=dict(emo="smile" if t > .9 else "sad"))


cuts("c07_n15", (HIGHN, c07_two_hundred_sit_down, V(1200, 960, 1100), "wide", False), (HNIGHT, c07_hot_dog_bite, V(1190, 1080, 760), "medium", False),
     (HNIGHT, c07_ben_lies_in_lane_eight, V(1210, 1040, 640), "full", False), cues=[("one man", .37), ("you're lying", .7)])

# ------------------------------------------------------------------ o1: Omar
CART_X = 1720


def omar_in_cart(f, t, move_="cheer", over=None):
    p = LP.on_floor(HNIGHT, CART_X, 1262)
    m = p["scale"] * C.PPM
    f.still.append((p["floor"] - .6 * m, lambda c: passenger_cart(c, p["x"], p["floor"], m, d=-1)))
    act(f, "OMAR", move_, dict(p, x=p["x"] - .02 * m, floor=p["floor"] - .47 * m), t=t, d=-1, over=over)
    f.still.append((p["floor"], lambda c: passenger_cart(c, p["x"], p["floor"], m, d=-1, layer="front")))


def c07_omar_shouts(s):
    with q.Frame(s, dust=0, extra=dict(bob=1.5, clock="9:00:16", **DONE)) as f:
        omar_in_cart(f, s.u, "point", over=dict(emo="happy"))


cuts("c07_o1", (HNIGHT, c07_omar_shouts, V(1600, 1030, 885), "medium", True))

# ------------------------------------------------------------------ n16: he walks, he comes last, they stand up
def friends_walk(f, t, x0):
    """Rosie and Omar on the grass beside the lane, a little ahead"""
    go(f, "ROSIE", D.g(HNIGHT, x0 + .55, 5.02), t=t, gait="walk", active=False, over=dict(emo="happy", look=(-.7, 0), face_yaw=.1))
    go(f, "OMAR", D.g(HNIGHT, x0 - .75, 4.92), t=t + .3, gait="walk", active=False, over=dict(emo="happy", look=(.6, -.1)))


def c07_gets_up_and_walks(s):
    t = s.u
    with q.Frame(s, dust=0, extra=dict(bob=2., clock="9:01:02", **DONE)) as f:
        if t < 1.25:
            act(f, "BEN", "get_up", lane(8, -1.7), t=t, active=True)
        else:
            go(f, "BEN", lane(8, -1.7), 1.25, t=t, gait="tired_walk", active=True)
        for name, x, z, mv in (("ROSIE", -.55, 5.02, "clap"), ("OMAR", -3.0, 4.92, "cheer")):
            if t < 1.25:
                act(f, name, mv, D.g(HNIGHT, x, z), t=t, d=-1 if x > -1.7 else 1)
            else:
                go(f, name, D.g(HNIGHT, x, z), 1.25, t=t, gait="walk", over=dict(emo="happy", look=(-.7 if x > -1.7 else .7, 0)))


def coach_at_line(f, t, **over):
    act(f, "COACH", "idle", D.g(HNIGHT, 4.35, 5.0), t=t, d=-1, over=lambda p: {**dict(emo="cry", reach={"l": (-.17, -.60), "r": (.13, -.37)}, look=(-.8, .1)), **over}, after=stopwatch)


def stopwatch(c, r):
    x, y = r["hands"]["l"]
    h = r["h"]
    q.rect(c, x - .010 * h, y - .058 * h, .02 * h, .02 * h, "8a8f98")
    q.oval(c, x, y - .012 * h, .036 * h, .036 * h, "f4f6f8", 2); q.line(c, [(x, y - .012 * h), (x + .016 * h, y - .030 * h)], q.CRIM, 2.4)


def c07_crosses_the_line_last(s):
    t = s.u
    with q.Frame(s, dust=0, extra=dict(bob=2.2, clock="9:01:10", glass=1., metres=["100 m"] * 7 + [f"{min(100, 98 + int(t * 2))} m"])) as f:
        now = go(f, "BEN", lane(8, B.FX - .62), t=t, gait="tired_walk", active=True)
        go(f, "ROSIE", D.g(HNIGHT, B.FX - 2.75, 5.02), t=t, gait="walk", over=dict(emo="happy", look=(.7, 0)))
        coach_at_line(f, t)


def ovation(f, t, ta=0., tb=0.):
    """the hall gets up half by half. The block under the broken roof stays empty: its people sit on the grass."""
    f.options["hide"] = ("block",) + (("crowd_a",) if t > ta else ()) + (("crowd_b",) if t > tb else ())
    scene = q._scene(f.key)

    def paint(c):
        z0, z9 = B.s0(""), B.s0("") + 9 * B.DEP
        hole = [LP.pt(HNIGHT, x, z, h) for x, z, h in ((-7.0, z0, 0), (-7.0, z0 + .15, B.H0 + .1), (-7.0, z9 + .6, B.H0 + 9 * B.RISE + .62), (7.0, z9 + .6, B.H0 + 9 * B.RISE + .62), (7.0, z0 + .15, B.H0 + .1), (7.0, z0, 0))]
        c.save(); c.new_path(); c.rectangle(-50, -50, 2500, 1450)
        for i, p in enumerate(hole):
            (c.line_to if i else c.move_to)(*p)
        c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
        for k, t0, hz, ph in (("up_a", ta, 1.7, 0.), ("up_b", tb, 1.9, .5)):
            if t > t0:
                rise = 26 * (1 - ease(0, .22, t - t0))
                scene.blit(c, k, False, 0, rise - 9 * abs(math.sin(math.pi * (hz * t + ph))))
        c.restore()
    f.still.append((2, paint))


def c07_nine_thousand_stand_up(s):
    t = s.u
    up = ease(.9, 1.5, t)
    with q.Frame(s, dust=0, extra=dict(bob=1. + 1.2 * up, clock="9:01:12", glass=1., metres=["100 m"] * 8)) as f:
        ovation(f, t, 1.0, 1.4)
        act(f, "BEN", "idle", lane(8, B.FX + .05), t=t, d=-1, active=True, over=dict(emo="shock" if t > 1.2 else "sad", look=(-.4, -.9 if t > 1.2 else .5), fx={"sweat"}))
        act(f, "ROSIE", "cheer", D.g(HNIGHT, B.FX - 1.3, 5.02), t=t)
        act(f, "OMAR", "cheer", D.g(HNIGHT, B.FX - 2.6, 4.92), t=t + .4)
        coach_at_line(f, t)
        f.still.append((640, lambda c: flashes(c, t, 21, (60, 380, 2340, 660), 22)))


cuts("c07_n16", (HNIGHT, c07_gets_up_and_walks, V(1000, 960, 1100), "full", False), (HNIGHT, c07_crosses_the_line_last, V(1840, 1010, 820), "full", False),
     (HNIGHT, c07_nine_thousand_stand_up, V(1240, 700, 2060), "wide", False), cues=[("you come", .38), ("and nine", .59)])


def c07_coach_wet_eyes(s):
    with q.Frame(s, dust=0, extra=dict(bob=2.2, clock="9:01:14", glass=1., metres=["100 m"] * 8)) as f:
        coach_at_line(f, s.u)
        act(f, "ROSIE", "cheer", D.g(HNIGHT, B.FX - 1.3, 5.02), t=s.u+2.77)
        act(f, "BEN", "idle", lane(8, B.FX + .05), t=s.u, d=1, active=True, over=dict(emo="smile" if s.u > 1.6 else "sad", look=(.8, -.6), fx={"sweat"}))


cuts("c07_c1", (HNIGHT, c07_coach_wet_eyes, V(1905, 950, 800), "medium", True))

# ------------------------------------------------------------------ meant like this (motion QA)
WAIVE["POP"] = {"c07_n15_01"}                 # the still crowd becomes the living crowd at the snap: same people, now counted one by one
WAIVE["FEET_OFF_FLOOR"] = {"c07_n10_01",      # the step in front of the seat row
                           "c07_n12_02",      # stiff passengers of the trolley
                           "c07_n1_01",       # seven rivals and Rosie come out of the tunnel at the edge of the grass
                           "c07_n6_02"}       # Rosie runs down the aisle steps
WAIVE["HEAD_EDGE"] = {"c07_n10_03", "c07_n12_01", "c07_n16_02", "c07_n1_01", "c07_n6_02"}   # they run in or out of the picture
WAIVE["SEAT_MISSING"] = WAIVE["SEAT_TORSO"] = {"c07_n10_01"}       # half a second of sitting down
WAIVE["ARM_DIR"] = {"c07_n10_03"}             # hand stretched back for the slap
WAIVE["SLIDE_NO_STEPS"] = {"c07_n11_01", "c07_n12_01", "c07_n12_02", "c07_n4_01", "c07_n4_03", "c07_n5_01", "c07_n6_02"}   # carried, on wheels, or runs with a load (small steps)
WAIVE["FROZEN"] = {"c07_n2_01"}               # on your marks: nobody moves before the gun
WAIVE["CUT_JUMP"] = {"c07_n16_02"}            # seventy seconds of walking are cut
WAIVE["CUT_LEVEL"] = {"c07_n9_02"}            # she is somewhere else on her circle
NEW_TIME |= {"c07_n16_02"}


def _held(cx, cy, w, push=.006):
    """a held picture: the automatic push goes to the speaker and would leave Ben (or the shoes) outside"""
    x, y, z = V(cx, cy, w)
    return lambda k, s, u: dict(k, cx=x, cy=y, z=z * (1 + push * u))


MOVE["c07_shoes_tied_with_bow"] = _held(1165, 1022, 340, .02)
MOVE["c07_very_large_man"] = _held(1415, 919, 945)
MOVE["c07_omar_frozen_mid_push"] = _held(1590, 890, 1100)

MOVE["c07_rosie_laughs_and_cries"] = _held(1420, 920, 425, .035)
MOVE["c07_run_with_me"] = _held(1200, 932, 460, .035)
OVER["c07_rosie_talks"] = _r2_bubble
MOVE["c07_rosie_talks"] = _held(1495, 930, 750, .018)
MOVE["c07_ben_sits_down"] = _held(1265, 895, 890, .018)
MOVE["c07_first_rest_in_six_hours"] = _held(1260, 902, 708, .018)
MOVE["c07_somebody_is_running"] = lambda k,s,u: dict(k, cx=k["cx"]+104*ease(1.1,2.6,u)*(1-ease(3.6,4.6,u)), cy=k["cy"] - 143*(1-ease(1.65,3.25,u)))
MOVE["c07_straight_at_him"] = _held(1775, 935, 720, .02)
MOVE["c07_coach_wet_eyes"] = _held(1840, 981, 900, .014)
OVER["c07_far_half_is_hers"] = _r2_bubble
WAIVE["FEET_OFF_FLOOR"].add("c07_n4_02")  # 12616, last stride onto grass outside the track polygon
WAIVE["TEXT_OUT"] = {"c07_n9_02"}  # 14279, both words inside the medal. Detector pairs them with Rosie passing behind.
