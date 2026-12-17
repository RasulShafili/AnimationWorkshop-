"""Heavy-house sets (world 2400×1350, people floor y = K.FLOOR 1120, back-wall furniture on the wall seam).
New palette for this film: butter-yellow kitchen + terracotta tiles, sage upstairs, peach living room, warm brick/
cream exteriors, lemon cafeteria, orange-navy gym. Built from sets_kit primitives + APPROVED assetlib assets only.
Assets being built for this film (pending, research/job_assets_heavy.txt) are NOT drawn here yet: gravity dial
(kitchen wall spot DIAL_XY is kept empty), door-frame marks, basement machine, bendable lamp posts, Ben's street set,
motel, city. The c03 `yard` stage is an interim composition from approved assets until the street set lands.

Scales: SC[stage] = people scale in that stage (1 = 251.7 px/m). Big exteriors (gym, roof) use smaller people.
STAIRS: step geometry for the stairs stage (stair_top(x) = tread y under x)."""
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import cairo

HERE = Path(__file__).resolve().parent
import hh_cast as HC
from hh_cast import I, K, PPM
from sets_kit import box, oval, poly, line, label, gradient, halo
from longform25.assetlib.home import (fridge as FRIDGE, kitchen_counter as COUNTER, stove as STOVE, window as WIN,
                                      door as DOOR, tv_stand as TV, bookshelf as SHELF, floor_lamp as LAMP,
                                      rug as RUG, potted_plant as PLANT, coffee_table as CTABLE, armchair as ARMCHAIR)
from longform25.assetlib.nature import fence as FENCE, flowers as FLOWERS, bush as BUSH, tree as TREE, grass_patch as GRASS
from longform25.assetlib.street import lamp_post as LPOST, mailbox as MAILBOX
from longform25.assetlib.home import gravity_dial as DIAL, bed as BED, nightstand as NSTAND
from longform25.assetlib.school import bleachers as BLEACH, basketball_hoop as HOOP, cafeteria_table as CAFT, lockers as LOCKERS

W, H, F = K.W, K.H, K.FLOOR
SEAM = 1010                         # back-wall furniture ground line
S = PPM
SC = {"gym": .55, "gym_roof": .42}
DIAL_XY = (2150, 540)               # kitchen wall spot reserved for the gravity dial asset
SHELF_TOP = (560, 388)              # (x, y) of the top shelf the cereal sits on (2.9 m up: Ben must jump)


def A_(mod, c, x, y, d=1, st=None, s=S):
    mod.draw(c, x, y, s, d, st or {})


def tint(c, col, a):
    c.set_source_rgba(*I.C(col), a); c.paint()


# ------------------------------------------------------------------ shared pieces
def tiles(c, y0, col1="c9805e", col2="d89a74", size=120, seam=SEAM):
    """Terracotta checker floor in perspective rows (kitchen)."""
    gradient(c, 0, seam, W, H - seam, col2, "b87456")
    rows = [seam, 1050, 1100, 1165, 1245, 1350]
    for r, (ya, yb) in enumerate(zip(rows, rows[1:])):
        n = 22
        for i in range(-4, n + 4):
            xa0 = 1200 + (i * 110 - 1200) * (.62 + .38 * (ya - seam) / 340)
            xa1 = 1200 + ((i + 1) * 110 - 1200) * (.62 + .38 * (ya - seam) / 340)
            xb0 = 1200 + (i * 110 - 1200) * (.62 + .38 * (yb - seam) / 340)
            xb1 = 1200 + ((i + 1) * 110 - 1200) * (.62 + .38 * (yb - seam) / 340)
            if (i + r) % 2:
                poly(c, ((xa0, ya), (xa1, ya), (xb1, yb), (xb0, yb)), col1)
    for y in rows:
        line(c, ((0, y), (W, y)), "a9684c", 2)


def wood_floor(c, col="c79a6c", dark="a97c52", seam=SEAM):
    gradient(c, 0, seam, W, H - seam, col, dark)
    for x in range(-900, 3300, 150):
        line(c, ((1200 + (x - 1200) * .6, seam), (x, H)), I_hex(I.dark(I.C(col), .12)), 2)
    for y in (1060, 1140, 1240):
        line(c, ((0, y), (W, y)), I_hex(I.dark(I.C(col), .08)), 1.5)


def I_hex(rgb):
    return "".join(f"{round(v * 255):02x}" for v in rgb)


def wall(c, top, bottom, seam=SEAM, trim="f6efe2"):
    gradient(c, 0, 0, W, seam, top, bottom)
    box(c, -8, seam - 24, W + 16, 24, trim, 2)          # skirting
    box(c, -8, 70, W + 16, 14, trim, 2)                 # crown moulding


def frame_pic(c, x, y, w, h, kind="land", wood="6d4a33"):
    box(c, x, y, w, h, wood, 4); box(c, x + 8, y + 8, w - 16, h - 16, "f7f1e3", 2)
    if kind == "land":
        gradient(c, x + 14, y + 14, w - 28, h - 28, "9fd0ea", "e8f4ea")
        poly(c, ((x + 14, y + h - 14), (x + w * .35, y + h * .45), (x + w * .55, y + h * .7), (x + w * .75, y + h * .5),
                 (x + w - 14, y + h - 14)), "7fae8a")
    elif kind == "family":                               # tiny family of black-ball heads
        gradient(c, x + 14, y + 14, w - 28, h - 28, "f6e2c8", "eacba6")
        for j, col in enumerate(("77747d", "a8668c", "2879dc", "ee7fb0")):
            cx = x + w * (.22 + .19 * j); hh = h * (.38 if j < 2 else .28)
            box(c, cx - w * .07, y + h - 14 - hh * .9, w * .14, hh * .9, col, 6)
            I.glossy_ball(c, cx, y + h - 14 - hh * .9 - w * .06, w * .065)


def suburban_house(c, x, ground, w, wall_col, roof_col, door_col, s=1., garage=False, porch=True, trim="fbf6ec"):
    """Simple 2-storey house front (real scale at s=1: 8 m wide ≈ w). Siding lines, windows, door, roof."""
    h = 6.2 * S * s
    top = ground - h
    box(c, x, top, w, h, wall_col, 0)
    for yy in range(int(top) + 22, int(ground), int(22 * s) or 1):
        line(c, ((x, yy), (x + w, yy)), I_hex(I.dark(I.C(wall_col), .07)), 1.2)
    poly(c, ((x - 40 * s, top + 4), (x + w / 2, top - 2.4 * S * s), (x + w + 40 * s, top + 4)), roof_col)
    line(c, ((x - 40 * s, top + 4), (x + w / 2, top - 2.4 * S * s), (x + w + 40 * s, top + 4)), I_hex(I.dark(I.C(roof_col), .25)), 4 * s)
    box(c, x + w * .72, top - 1.8 * S * s, .5 * S * s, 1.4 * S * s, "a35a44", 2)        # chimney
    win_w, win_h = 1.2 * S * s, 1.3 * S * s
    for fx, fy in ((.18, .18), (.58, .18), (.18, .58)) + (() if garage else ((.78, .58),)):
        wx, wy = x + w * fx, top + h * fy
        box(c, wx - 10 * s, wy - 10 * s, win_w + 20 * s, win_h + 20 * s, trim, 3)
        gradient(c, wx, wy, win_w, win_h, "a9d6ee", "e3f2f4")
        box(c, wx + win_w / 2 - 4 * s, wy, 8 * s, win_h, trim, 1); box(c, wx, wy + win_h * .5, win_w, 8 * s, trim, 1)
    dx = x + w * (.48 if not garage else .40)
    box(c, dx - 12 * s, ground - 2.25 * S * s, 1.05 * S * s + 24 * s, 2.25 * S * s, trim, 3)
    box(c, dx, ground - 2.1 * S * s, 1.05 * S * s, 2.1 * S * s, door_col, 4)
    oval(c, dx + .9 * S * s, ground - 1.0 * S * s, 7 * s, 7 * s, "e8c06a")
    if garage:
        gx = x + w * .62
        box(c, gx, ground - 2.3 * S * s, 2.7 * S * s, 2.3 * S * s, "eef0ee", 4)
        for j in range(1, 5):
            line(c, ((gx, ground - j * .46 * S * s), (gx + 2.7 * S * s, ground - j * .46 * S * s)), "c9ccd0", 2)
    if porch:
        box(c, dx - .5 * S * s, ground - .18 * S * s, 2.05 * S * s, .18 * S * s, "d8cfc0", 3)


def sky_band(c, y1, tod="day"):
    K.sky(c, 0, 0, W, y1, tod)


def lawn(c, y0, y1=H, col="8cc46a", dark="6fa553"):
    gradient(c, 0, y0, W, y1 - y0, col, dark)
    rnd = random.Random(4)
    for _ in range(260):
        x, y = rnd.uniform(0, W), rnd.uniform(y0 + 4, y1)
        line(c, ((x, y), (x + rnd.uniform(-3, 3), y - rnd.uniform(6, 13))), dark, 2)


# ------------------------------------------------------------------ stages
def kitchen(c, night=False, fridge=True, dial=None):
    wall(c, "f6e6bd", "f0d79f")
    tiles(c, SEAM)
    for x in range(0, W, 46):                            # backsplash tiles band behind the counter run
        pass
    A_(WIN, c, 1800, SEAM - 6, 1, {"time": "night" if night else "day", "curtains": .2})
    A_(COUNTER, c, 1000, SEAM)
    A_(STOVE, c, 1420, SEAM)
    if fridge:
        A_(FRIDGE, c, 260, SEAM)
    # high open shelf (cereal lives up here: 2.9 m) on brackets
    sx, sy = SHELF_TOP
    box(c, sx - 190, sy, 380, 22, "a86b44", 4)
    for bx in (sx - 150, sx + 130):
        poly(c, ((bx, sy + 22), (bx + 20, sy + 22), (bx + 20, sy + 70)), "8a5634")
    for j, (col, lab) in enumerate((("e2a23b", "OATS"), ("c63c3c", "FLAKES"), ("4f8fd0", "RICE"))):
        if lab == "FLAKES":
            continue                                     # drawn by shots (Ben grabs it): cereal_box()
        bx = sx - 150 + j * 105
        box(c, bx, sy - 118, 80, 118, col, 4); box(c, bx + 8, sy - 100, 64, 40, "fbf3dc", 3)
        label(c, lab, bx + 40, sy - 80, 15, "4a3322")
    # steel cutlery rail + heavy pans
    line(c, ((1950, 760), (2250, 760)), "8f959e", 6)
    for j in range(5):
        x = 1975 + j * 60
        line(c, ((x, 760), (x, 830 + (j % 2) * 20)), "aab1ba", 7)
        oval(c, x, 838 + (j % 2) * 20, 11, 7, "aab1ba")
    # wall calendar, bright
    box(c, 2280, 420, 96, 120, "fbf6ec", 4); box(c, 2280, 420, 96, 26, "c63c3c", 4)
    label(c, "OCT", 2328, 433, 15, "ffffff")
    for r in range(3):
        for q in range(4):
            box(c, 2290 + q * 21, 455 + r * 24, 16, 16, "eadfcc", 2)
    if night:
        tint(c, "1b2348", .45)
    kitchen_dial(c, dict(value=100, glow=.9 if night else .35), night)


DIAL_MOUNT = (SEAM - DIAL_XY[1]) / S           # dial centre height (m) on the kitchen wall


def kitchen_dial(c, state, night=False):
    """Grandpa's gravity dial on the kitchen wall at DIAL_XY (front view). Shots redraw it with other values over
    the baked one (same spot and size)."""
    st = dict(dict(knob="ok", tape=True), **state)
    st["mount_h"] = DIAL_MOUNT
    if night:
        halo(c, DIAL_XY[0], DIAL_XY[1], 300, 300, "ffcf7a", .14 + .2 * st.get("glow", 0))
    DIAL.draw(c, DIAL_XY[0], SEAM, S, 1, st)


def cereal_box(c, x, y, s=1., rot=0.):
    """FLAKES box, bottom-centre at (x, y)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    box(c, -40, -118, 80, 118, "c63c3c", 4); box(c, -32, -100, 64, 40, "fbf3dc", 3)
    label(c, "FLAKES", 0, -80, 15, "4a3322")
    c.restore()


FLAKES_SPOT = (SHELF_TOP[0] - 150 + 105 + 40, SHELF_TOP[1])


def island(c, x0=820, x1=1640, top=F - 232):
    """Front kitchen island the family eats at (drawn by shots in front of standing people)."""
    box(c, x0, top, x1 - x0, 26, "e9e2d4", 6)
    box(c, x0 + 14, top + 26, x1 - x0 - 28, F + 40 - top - 26, "4f8a7a", 4)
    bay = (x1 - x0 - 28) / 4
    for j in range(4):
        box(c, x0 + 24 + j * bay, top + 46, bay - 20, F + 10 - top - 46, "5d9a88", 6)
        box(c, x0 + 14 + j * bay + bay / 2 - 22, top + 64, 44, 8, "c9b07a", 3)
    return top


def upstairs(c):
    """Upstairs landing: sage wall, bathroom door (shots draw it, it opens), runner, frames."""
    wall(c, "dfe8d6", "cbdcc0")
    wood_floor(c, "c29b72", "a47c56")
    box(c, 300, 1060, 1800, 60, "b5585a", 8); box(c, 320, 1068, 1760, 44, "c96d6c", 6)   # runner rug
    frame_pic(c, 300, 470, 220, 170, "land"); frame_pic(c, 1850, 430, 170, 210, "family")
    A_(PLANT, c, 2200, SEAM)
    A_(LAMP, c, 520, SEAM)
    K.window(c, 2380 - 330, 380, 260, 300, "day")
    box(c, 640, 820, 360, 22, "8a5a3a", 4)                                    # console table + vase + basket
    for x in (660, 970):
        box(c, x, 842, 14, SEAM - 842, "6d4a33", 2)
    oval(c, 760, 790, 30, 34, "5f8fb0"); line(c, ((760, 760), (740, 700)), "5c9a5a", 4); oval(c, 738, 694, 16, 12, "f0a6b8")
    K.books(c, 850, 820)
    box(c, 1600, SEAM - 120, 150, 120, "d7c19a", 14)
    for j in range(4):
        line(c, ((1610, SEAM - 100 + j * 25), (1740, SEAM - 100 + j * 25)), "b89d72", 3)
    box(c, 600, 560, 120, 16, "8a5a3a", 3)                                    # towel hook rail
    for j, col in enumerate(("ee7fb0", "2879dc")):
        box(c, 612 + j * 56, 576, 44, 120, col, 10)


BATH_DOOR_X = 1240


STAIR_X0, STAIR_RUN, STAIR_RISE, STAIR_N = 1080, 72, 44, 12
STAIR_TOPY = F - STAIR_N * STAIR_RISE


def stair_top(x):
    """Tread y under world x on the stairs stage (floor F before the flight, landing after)."""
    if x < STAIR_X0:
        return F
    i = int((x - STAIR_X0) // STAIR_RUN)
    return F - min(STAIR_N, i + 1) * STAIR_RISE


def stair_point(i, frac=.5):
    """World (x, y) on tread i (0 = first step)."""
    return STAIR_X0 + (i + frac) * STAIR_RUN, F - (i + 1) * STAIR_RISE


def stairs(c):
    """Front hall with a straight flight up to the right (profile), wedding photo on the wall."""
    wall(c, "f4dcc8", "e8c6ae", seam=F)
    wood_floor(c, "b98d62", "9c714a", seam=F)
    # stringer + treads
    x1 = STAIR_X0 + STAIR_N * STAIR_RUN
    pts = [(STAIR_X0, F)]
    for i in range(STAIR_N):
        pts += [(STAIR_X0 + i * STAIR_RUN, F - (i + 1) * STAIR_RISE), (STAIR_X0 + (i + 1) * STAIR_RUN, F - (i + 1) * STAIR_RISE)]
    pts += [(W + 10, STAIR_TOPY), (W + 10, F + 40), (STAIR_X0, F + 40)]
    poly(c, pts, "8a5c3c")
    for i in range(STAIR_N):
        x, y = STAIR_X0 + i * STAIR_RUN, F - (i + 1) * STAIR_RISE
        box(c, x - 4, y - 8, STAIR_RUN + 8, 14, "c99466", 3)
        box(c, x, y + 6, STAIR_RUN, STAIR_RISE - 6, "f1e3cf", 1)
    box(c, x1, STAIR_TOPY - 8, W - x1 + 10, 14, "c99466", 3)        # upper landing
    box(c, x1, STAIR_TOPY + 6, W - x1 + 10, 30, "8a5c3c", 0)
    # banister: rail + balusters (behind climbers)
    rail = [(STAIR_X0 - 20, F - 250), (x1, STAIR_TOPY - 250), (W, STAIR_TOPY - 250)]
    for i in range(STAIR_N):
        bx = STAIR_X0 + i * STAIR_RUN + 20
        by = F - (i + 1) * STAIR_RISE
        ty = F - 250 - (bx - STAIR_X0 + 20) * STAIR_RISE / STAIR_RUN
        line(c, ((bx, by - 6), (bx, ty)), "f3eadb", 8)
    box(c, STAIR_X0 - 36, F - 300, 34, 300, "6d4a33", 5)               # newel post
    line(c, rail, "6d4a33", 14)
    # wall dressing: wedding photo (shots zoom into it), coat hooks, plant, window
    frame_pic(c, 520, 420, 230, 180, "land")
    box(c, 840, 360, 190, 240, "6d4a33", 5); box(c, 852, 372, 166, 216, "f6efe0", 3)
    gradient(c, 862, 382, 146, 196, "f4e2c6", "e7caa4")                 # WEDDING photo (content drawn by shots)
    K.window(c, 160, 360, 260, 300, "day")
    A_(PLANT, c, 300, F)
    box(c, 2120, 300, 150, 120, "6d4a33", 4); box(c, 2130, 310, 130, 100, "f2e6d4", 2)
    dx = STAIR_X0 + 5 * STAIR_RUN                                               # closet door under the stairs
    box(c, dx, F - 190, 150, 190, "9a6a48", 4); box(c, dx + 14, F - 176, 122, 70, "a8774f", 3)
    box(c, dx + 14, F - 96, 122, 80, "a8774f", 3); oval(c, dx + 128, F - 100, 6, 6, "e8c06a")
    for i in range(7, 12):
        x = STAIR_X0 + i * STAIR_RUN
        box(c, x + 10, F - (i - 2) * STAIR_RISE + 20, STAIR_RUN - 20, 30, "7a4f32", 3)


WEDDING = (862, 382, 146, 196)


def living(c, night=False):
    wall(c, "f7d8c3", "eec1a8")
    gradient(c, 0, SEAM, W, H - SEAM, "c7a58b", "b38f74")                    # wall-to-wall carpet
    rnd = random.Random(9)
    for _ in range(500):
        x, y = rnd.uniform(0, W), rnd.uniform(SEAM + 4, H)
        oval(c, x, y, 2, 1.2, "bb9a80")
    A_(WIN, c, 1700, SEAM - 6, 1, {"time": "night" if night else "day", "curtains": .35})
    A_(SHELF, c, 480, SEAM)
    A_(LAMP, c, 2250, SEAM)
    A_(TV, c, 2000, SEAM)
    A_(PLANT, c, 220, SEAM)
    frame_pic(c, 860, 360, 260, 190, "family"); frame_pic(c, 1170, 400, 150, 120, "land")
    A_(RUG, c, 1230, F + 70)
    if night:
        tint(c, "1b2348", .45)


SOFA_X = 1150                   # where shots put the sofa (side view, facing right)


def porch(c, tod="day"):
    """Dollhouse cut: outside porch on the left, the front hall on the right, door open inward at WALL_X.
    Doormat ('WELCOME') lies just INSIDE the doorstep — the first square of 100 G."""
    wx = WALL_X
    # outside
    K.sky(c, 0, 0, wx, 760, tod)
    for x, kind in ((150, "round"), (820, "pine")):
        A_(TREE, c, x, 860, 1, {"kind": kind}, S * .55)
    lawn(c, 760, F)
    A_(BUSH, c, 420, 880, 1, None, S * .7)
    box(c, 0, F - 30, wx, 30, "c9b8a2", 0)                                     # porch deck
    for x in range(0, wx, 70):
        line(c, ((x, F - 30), (x, F)), "ad9c86", 2)
    gradient(c, 0, F, W, H - F, "b59f86", "9c8670")
    box(c, 860, F - 300, 18, 270, "f4efe6", 2); box(c, 300, F - 300, 18, 270, "f4efe6", 2)
    line(c, ((300, F - 290), (wx - 30, F - 290)), "f4efe6", 10)
    for x in range(330, wx - 40, 45):
        line(c, ((x, F - 285), (x, F - 30)), "f4efe6", 5)
    # inside
    gradient(c, wx, 0, W - wx, F, "f1e0c9", "e6cbab")
    wood_floor_part(c, wx)
    frame_pic(c, 1560, 430, 200, 160, "family")
    box(c, 2000, 470, 220, 14, "6d4a33", 3)                                     # coat hooks with coats
    for j, col in enumerate(("2879dc", "ee7fb0", "77747d")):
        box(c, 2020 + j * 70, 484, 54, 170, col, 14)
    A_(PLANT, c, 2300, F)
    # wall section + header + open door panel (inward) + doorstep
    box(c, wx - 30, 0, 60, F - 540, "d9c5a8", 0)
    box(c, wx - 34, F - 548, 68, 18, "f6efe2", 3)
    poly(c, ((wx - 30, 0), (wx - 120, 0), (wx - 30, 90)), "7a4a3a")
    poly(c, ((wx + 30, F - 530), (wx + 120, F - 500), (wx + 120, F - 20), (wx + 30, F)), "8e5a3e")   # door, open inward
    oval(c, wx + 108, F - 270, 7, 7, "e8c06a")
    box(c, wx - 40, F - 12, 80, 12, "a58a6a", 3)                                 # doorstep
    box(c, MAT[0], F - 6, MAT[1] - MAT[0], 26, "9a5a34", 6)
    box(c, MAT[0] + 8, F - 1, MAT[1] - MAT[0] - 16, 16, "b06a3e", 4)
    label(c, "WELCOME", (MAT[0] + MAT[1]) / 2, F + 7, 18, "f1dcb0")
    poly(c, ((150, F - 650), (wx - 30, F - 650), (wx - 30, F - 610), (120, F - 610)), "7a4a3a")     # porch roof
    for x in (300, 860):
        box(c, x - 4, F - 610, 26, 310, "f4efe6", 3)
    if tod == "night":
        tint(c, "1b2348", .45)


WALL_X = 1180
MAT = (1230, 1470)


def wood_floor_part(c, x0):
    gradient(c, x0, F - 40, W - x0, 40, "c29b72", "a47c56")


def omars(c):
    """Omar's den: green-grey wall, TV with a game on, two armchairs (shots seat the boys), posters."""
    wall(c, "dfe5d3", "c9d3bc")
    wood_floor(c, "b98d62", "9c714a")
    A_(TV, c, 1900, SEAM, 1, {"on": True, "image": "3a7ad0"})
    K.window(c, 1380, 300, 300, 320, "day")
    for j, col in enumerate(("3f9a55", "c97a3a")):
        box(c, 1760 + j * 70, SEAM - 210 - 34, 56, 34, col, 4)
    A_(SHELF, c, 520, SEAM)
    A_(LAMP, c, 300, SEAM)
    K.poster(c, 900, 330, 200, 280, "LEVEL 9", "3f9a55")
    K.poster(c, 1150, 360, 180, 240, "GOAL!", "c97a3a")
    A_(RUG, c, 1300, F + 70)


def sidewalk(c):
    """Quiet suburban street: houses behind front lawns, a white picket fence along the sidewalk (Ben's rail)."""
    K.sky(c, 0, 0, W, 760, "day")
    lawn(c, 700, 900)
    suburban_house(c, -120, 760, 900, "e6d0b6", "7a5a6a", "6b8f71", .62)
    suburban_house(c, 900, 760, 820, "cfe0e6", "5f6b84", "b5585a", .62)
    suburban_house(c, 1850, 760, 760, "f1dfb0", "8a5a46", "3f6b8f", .62)
    for x in (820, 1780):
        A_(TREE, c, x, 790, 1, {"kind": "round"}, S * .75)
    gradient(c, 0, 900, W, 120, "d9d4cc", "cbc5bc")                              # sidewalk
    for x in range(0, W, 200):
        line(c, ((x, 900), (x - 40, 1020)), "b8b2a8", 2)
    box(c, 0, 1015, W, 18, "a9a39a", 0)                                         # curb
    gradient(c, 0, 1033, W, H - 1033, "6f7480", "5b606b")                       # road
    for x in range(60, W, 300):
        box(c, x, 1190, 160, 14, "e9e4dc", 3)
    A_(LPOST, c, 1500, 905)
    A_(MAILBOX, c, 380, 905)


FENCE_TOP = F - 255               # sidewalk stage: Ben's hand height on the fence rail (fence drawn by shots in front)


def gym(c):
    """School gym, people at SC['gym']: high roof with trusses and a skylight, bleachers, hoop, banner."""
    s = S * SC["gym"]
    gradient(c, 0, 0, W, 160, "5d6a84", "77839c")                               # ceiling
    for x in range(0, W, 240):
        line(c, ((x, 0), (x + 120, 150), (x + 240, 0)), "4a5470", 6)
    line(c, ((0, 150), (W, 150)), "4a5470", 8)
    sx = SKY_X
    box(c, sx - 160, 0, 320, 150, "3e4760", 0); gradient(c, sx - 140, 0, 280, 140, "8fd0f2", "d7f0f7")  # skylight
    line(c, ((sx, 0), (sx, 140)), "3e4760", 6)
    wall(c, "f2e6cf", "e8d4b0", seam=SEAM)
    gradient(c, 0, 0, W, 160, "5d6a84", "77839c")
    for x in range(0, W, 240):
        line(c, ((x, 0), (x + 120, 150), (x + 240, 0)), "4a5470", 6)
    line(c, ((0, 150), (W, 150)), "4a5470", 8)
    box(c, sx - 160, 0, 320, 150, "3e4760", 0); gradient(c, sx - 140, 0, 280, 140, "8fd0f2", "d7f0f7")
    line(c, ((sx, 0), (sx, 140)), "3e4760", 6)
    for x in range(140, W, 330):                                                 # high windows
        box(c, x, 210, 220, 110, "f6efe0", 4); gradient(c, x + 10, 220, 200, 90, "9fd6f0", "e3f4f8")
    box(c, 0, 470, W, 40, "e07b39", 0); box(c, 0, 510, W, 16, "26365c", 0)     # orange/navy band
    box(c, 820, 360, 760, 90, "26365c", 8); label(c, "PINEVIEW PANTHERS", 1200, 405, 46, "ffb25a")
    gradient(c, 0, SEAM, W, H - SEAM, "e3b77a", "cf9c5e")                       # maple floor
    for x in range(-900, 3300, 120):
        line(c, ((1200 + (x - 1200) * .6, SEAM), (x, H)), "c58f55", 2)
    oval(c, 1200, 1150, 330, 60, "e3b77a"); line(c, ((1200, SEAM), (1200, H)), "f7f2ea", 4)
    c.new_path(); c.arc(1200, 1150, 1, 0, 1); c.new_path()
    c.save(); c.translate(1200, 1150); c.scale(1, .18); c.arc(0, 0, 330, 0, math.tau); c.restore()
    c.set_source_rgb(*I.C("f7f2ea")); c.set_line_width(4); c.stroke()
    A_(BLEACH, c, 380, SEAM, 1, None, s)
    A_(HOOP, c, 2230, SEAM + 10, -1, None, s)
    A_(LOCKERS, c, 1700, SEAM, 1, None, s)


SKY_X = 1250                       # skylight centre (gym ceiling) — Ben's hop goes out through it


def gym_roof(c):
    """Outside the gym (people at SC['gym_roof']): brick wall, flat roof edge with the skylight, lawn in front."""
    s = S * SC["gym_roof"]
    K.sky(c, 0, 0, W, F, "day")
    for x in (150, 2250):
        A_(TREE, c, x, F - 40, 1, {"kind": "round"}, s * 1.1)
    roof = ROOF_Y
    box(c, 380, roof, 1640, F - 40 - roof, "c9774f", 0)
    for y in range(int(roof) + 24, F - 40, 24):
        off = 0 if (y // 24) % 2 else 30
        line(c, ((380, y), (2020, y)), "b5653f", 2)
        for x in range(380 + off, 2020, 60):
            line(c, ((x, y - 24), (x, y)), "b5653f", 1.5)
    box(c, 360, roof - 26, 1680, 30, "8b8f99", 4)                               # roof parapet (Ben sits on it)
    poly(c, ((1180, roof - 26), (1260, roof - 80), (1420, roof - 80), (1500, roof - 26)), "6f7c93")   # skylight dome
    gradient(c, 1270, roof - 74, 140, 44, "9fd6f0", "e3f4f8")
    for x in range(520, 1900, 300):                                             # high windows
        box(c, x, roof + 90, 200, 120, "f6efe0", 4); gradient(c, x + 10, roof + 100, 180, 100, "9fd6f0", "e3f4f8")
    box(c, 980, F - 40 - 2.3 * s, 2.0 * s, 2.3 * s, "26365c", 3)                # double doors
    line(c, ((980 + s, F - 40 - 2.3 * s), (980 + s, F - 40)), "1a2440", 3)
    box(c, 1500, roof + 260, 420, 70, "26365c", 6); label(c, "PINEVIEW HIGH GYM", 1710, roof + 295, 30, "ffb25a")
    lawn(c, F - 40, H)


ROOF_Y = 330


def cafeteria(c):
    """Lemon cafeteria: serving hatch, menu board, long tables; chair stacks are drawn by shots."""
    wall(c, "fbeeb0", "f3dd8a")
    gradient(c, 0, SEAM, W, H - SEAM, "d7d0c2", "c3bba9")
    for x in range(-900, 3300, 160):
        line(c, ((1200 + (x - 1200) * .6, SEAM), (x, H)), "b6ae9c", 2)
    box(c, 200, 520, 900, 260, "d8d2c6", 6); box(c, 230, 550, 840, 200, "b9c6c9", 4)   # serving hatch
    box(c, 180, 760, 940, 40, "aab1ba", 4)
    box(c, 1300, 380, 420, 260, "2f4a3c", 8); label(c, "MONDAY", 1510, 420, 34, "f6f2e6")
    for j, t in enumerate(("PASTA  $3", "SOUP  $2", "APPLE  $1")):
        label(c, t, 1510, 480 + j * 50, 28, "f6f2e6")
    K.clock(c, 1960, 330)
    for x in (1800, 2120):
        box(c, x, 420, 220, 200, "f6efe0", 4); gradient(c, x + 10, 430, 200, 180, "9fd6f0", "e3f4f8")
    for x, sc in ((900, .8), (1700, .9)):
        A_(CAFT, c, x, F - 40, 1, None, S * sc)
    K.poster(c, 1150, 380, 120, 160, "READ!", "4f8fd0")
    for x in (2280,):
        box(c, x, SEAM - 150, 90, 150, "5d8a6a", 10); box(c, x - 6, SEAM - 160, 102, 20, "4a7357", 6)


def driveway(c):
    """Ben's house front from the street: garage + driveway; sedan drawn by shots."""
    K.sky(c, 0, 0, W, 800, "day")
    lawn(c, 700, F)
    suburban_house(c, 360, 1000, 1500, "e9d6bd", "7a4a3a", "6b8f71", 1.0, garage=True, porch=False)
    gradient(c, 1180, 1000, 1100, 120, "cfc9c0", "bdb6ab")                     # driveway
    A_(BUSH, c, 250, 1010, 1, None, S * .8)
    A_(FLOWERS, c, 760, 1005, 1, None, S * .8)
    gradient(c, 0, F, W, H - F, "d9d4cc", "c3bdb3")
    box(c, 0, F + 120, W, 16, "a9a39a", 0)


def yard(c, truck=True):
    """INTERIM (until the street asset set lands): Ben's front yard (left) and Maya's (right), low fence between,
    Maya's flower bed by the fence, street with the moving truck in front of Maya's house."""
    K.sky(c, 0, 0, W, 760, "day")
    lawn(c, 640, F + 10)
    from longform25.assetlib.city import suburban_house as HOUSE_A                # one design per house, as on the street
    HOUSE_A.draw(c, 415, 760, 160, 1, dict(number="12", time="day"))              # Ben's (side gable, green door)
    HOUSE_A.draw(c, 1965, 760, 160, 1, dict(style="front_gable", number="14", time="day"))   # Maya's (teal, red door)
    A_(TREE, c, 1250, 800, 1, {"kind": "round"}, S * .7)
    gradient(c, 0, F + 10, W, 60, "d9d4cc", "cbc5bc")
    box(c, 0, F + 70, W, 14, "a9a39a", 0)
    gradient(c, 0, F + 84, W, H - F - 84, "6f7480", "5b606b")


YARD_FENCE = (1080, 1330)          # yard stage: fence span drawn by shots in the middle ground
FLOWER_BED = (1380, 1700)


def placeholder(c):
    gradient(c, 0, 0, W, H, "cfd6e0", "aab5c4")
    for x in range(0, W, 120):
        line(c, ((x, 0), (x, H)), "bcc5d2", 1)
    for y in range(0, H, 120):
        line(c, ((0, y), (W, y)), "bcc5d2", 1)


# ------------------------------------------------------------------ phase 2 stages (new heavy assets, 2026-12-17)
from longform25.assetlib.home import door_frame_marks as DFM, gravity_dial as DIAL
from longform25.assetlib.machines import basement_room as BROOM
from longform25.assetlib.city import ben_street as STREET, motel_room as MOTEL, city_night_tv as CITY

HALL_DOOR_X = 1200                  # hallway stage: centre of the door-frame threshold
FILM_BEN = [(h * 1.20, t, y, "L") for h, t, y in DFM.BEN]                 # marks at this film's heights
FILM_ROSIE = [(h * 1.19, t, y, "R") for h, t, y in DFM.ROSIE]               # (BEN 17 = 1.74 m, ROSIE 14 = 1.57 m)
FRAME_MARKS = FILM_BEN + FILM_ROSIE


def hallway(c, night=False):
    """Front hall: lilac wall + wainscot, oak floor, the marked door frame in the middle, hall table with
    Grandpa's photo + dried flower on the left, coat stand + shoe rack on the right."""
    wall(c, "e6dcef", "d8cbe6")
    wood_floor(c, "c49a6a", "a77d50")
    box(c, 0, SEAM - 330, W, 330, "cbbcd9", 0)                               # wainscot panels
    for x in range(40, W, 260):
        box(c, x, SEAM - 300, 210, 260, "d6c9e2", 8)
    box(c, 0, SEAM - 342, W, 16, "f6efe2", 4)
    DFM.draw(c, HALL_DOOR_X, SEAM, S, 1, {"marks": FRAME_MARKS, "wear": .7})
    # hall table + Grandpa's photo + flower
    box(c, 360, SEAM - 300, 380, 26, "8a5a3a", 6)
    for lx in (380, 700):
        box(c, lx, SEAM - 276, 20, 276, "6d4a33", 4)
    frame_pic(c, 450, SEAM - 470, 130, 160, "family")
    box(c, 640, SEAM - 390, 50, 90, "7d9bb0", 18)
    for j, (dx, col) in enumerate(((-14, "d48a8a"), (8, "e0b060"))):
        line(c, ((665, SEAM - 386), (665 + dx, SEAM - 460 - j * 16)), "7a8a5a", 4)
        oval(c, 665 + dx, SEAM - 466 - j * 16, 14, 11, col)
    frame_pic(c, 1700, 330, 230, 170, "land")
    # coat stand + shoe rack
    line(c, ((2050, SEAM + 10), (2050, SEAM - 560)), "6d4a33", 12)
    for sd in (-1, 1):
        line(c, ((2050, SEAM - 540), (2050 + sd * 50, SEAM - 580)), "6d4a33", 8)
    poly(c, ((2010, SEAM - 530), (2050, SEAM - 530), (2060, SEAM - 300), (2000, SEAM - 300)), "2879dc")   # Ben's spare hoodie
    poly(c, ((2060, SEAM - 530), (2100, SEAM - 530), (2110, SEAM - 340), (2050, SEAM - 340)), "c08a3e")
    box(c, 2160, SEAM - 120, 200, 120, "a77d50", 6)
    for j, col in enumerate(("ffffff", "ee7fb0", "e8e4dc")):
        oval(c, 2200 + j * 60, SEAM - 128, 24, 12, col)
    if night:
        tint(c, "141a3a", .55)
        halo(c, 150, 600, 700, 600, "ff9a3c", .30)                           # dial glow from the kitchen


def street_state(stage):
    return dict(STREET_STATES[stage])


STREET_STATES = {
    "street_morning": dict(time="day", pull=0., car_depth=1.15),                # c04: car sunk, posts still straight
    "street_day": dict(time="day", pull=.6),                                   # c05 day three, 200
    "street_dusk": dict(time="dusk", pull=.75, tape=True, dial_glow=.6),       # c05 day five + sunset
    "street_night": dict(time="night", pull=1., tape=True, dial_glow=1.),      # c06/c07 600–1000
    "street_calm": dict(time="night", pull=0., park_car=True, lights=1),       # c08: everything back
    "street_day5": dict(time="day", pull=.7, tape=False, van=False),           # c05 day five: van + tape drawn by shots
}


def basement(c):
    BROOM.draw_set(c, dict(fold=0, bulb=1, top_light=.6, machine=dict(glow=1, pulse=.2, recorder=True, photo=True)))


def bedroom(c):
    """Ben's room at night: blue wall, posters, window with the moon, bed (shots lay Ben in it), nightstand + lamp."""
    wall(c, "4a5a86", "3c4a72")
    wood_floor(c, "8a6a52", "735641")
    K.window(c, 1500, 330, 360, 360, "night")
    for j, (x, col) in enumerate(((420, "e0a33a"), (640, "3f9a55"))):
        box(c, x, 330, 170, 230, "f6efe2", 4); box(c, x + 14, 344, 142, 202, col, 3)
    label(c, "SPACE", 505, 445, 26, "ffffff"); label(c, "GO!", 725, 445, 30, "ffffff")
    A_(SHELF, c, 2150, SEAM)
    NSTAND.draw(c, 1000, F - 40, S, 1, {"clock": True, "minutes": 2 * 60 + 47})
    tint(c, "141a3a", .35)
    halo(c, 1680, 510, 420, 420, "dfe8ff", .16)


BED_X = 1380                      # bedroom: bed centre (headboard left), floor F - 40


def motel_out(c):
    """Outside the motel at night: two-storey row of doors, pink neon MOTEL sign, parking lot, a low concrete step."""
    K.sky(c, 0, 0, W, 700, "night")
    box(c, 0, 300, W, F - 300, "b98f7a", 0)
    box(c, 0, 290, W, 24, "8a5a4a", 0); box(c, 0, 660, W, 18, "8a5a4a", 0)
    for j in range(7):
        x = 120 + j * 330
        for y0 in (360, 760):
            box(c, x, y0, 120, F - 40 - y0 if y0 > 700 else 260, "5d7a8a", 4)
            label(c, str(100 * (2 if y0 < 700 else 1) + j + 1), x + 60, y0 + 40, 22, "f6efe2")
            box(c, x + 160, y0 + 40, 120, 100, "ffe2a8", 4)
    box(c, 0, 640, W, 10, "e8e4dc", 0)
    for x in range(40, W, 90):
        line(c, ((x, 650), (x, 700)), "e8e4dc", 4)
    halo(c, 1900, 200, 380, 180, "ff5fa8", .35)
    box(c, 1700, 140, 420, 120, "2b1e2e", 12); label(c, "MOTEL", 1910, 200, 80, "ff7fbf")
    gradient(c, 0, F - 40, W, H - F + 40, "4a4a55", "3a3a44")
    for x in range(200, W, 420):
        line(c, ((x, F + 60), (x + 200, F + 200)), "e8e4dc", 6)
    tint(c, "141a3a", .30)


def yard_night(c):
    yard(c, False)
    tint(c, "141a3a", .5)
    halo(c, 300, 600, 600, 500, "ffb060", .25)               # Ben's house glowing (left)


STAGES_PHASE2 = {
    "hallway": hallway, "hallway_night": lambda c: hallway(c, True), "basement": basement,
    "motel": lambda c: MOTEL.draw_set(c, dict(suitcases=0)),       # the family's 4 cases are drawn by the shots (colours)
    "city": lambda c: CITY.draw_set(c, dict(t=.2)),
    "kitchen_crush": lambda c: kitchen(c, True, fridge=False), "bedroom_night": bedroom, "motel_out": motel_out,
    "porch_night": lambda c: porch(c, "night"), "yard_night": yard_night,
}
STAGES_PHASE2.update({n: (lambda st: (lambda c: STREET.draw_set(c, dict(st))))(st) for n, st in STREET_STATES.items()})


STAGES = {
    "kitchen": kitchen, "kitchen_night": lambda c: kitchen(c, True), "upstairs": upstairs, "stairs": stairs,
    "living": living, "porch": porch, "omars": omars, "sidewalk": sidewalk, "gym": gym, "gym_roof": gym_roof,
    "cafeteria": cafeteria, "driveway": driveway, "yard": yard, "placeholder": placeholder,
}
STAGES.update(STAGES_PHASE2)


@lru_cache(maxsize=40)
def bake(name):
    sf = I.surf(W, H)
    STAGES.get(name, placeholder)(cairo.Context(sf))          # stages waiting for new assets → plate
    return I.to_pil(sf).convert("RGB")


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    names = sys.argv[1:] or [n for n in STAGES if n != "placeholder"]
    w, h = 533, 300
    cols = 3
    out = Image.new("RGB", (w * cols, (h + 16) * math.ceil(len(names) / cols)), "#222")
    d = ImageDraw.Draw(out)
    for i, n in enumerate(names):
        x, y = (i % cols) * w, (i // cols) * (h + 16)
        out.paste(bake(n).resize((w, h)), (x, y)); d.text((x + 4, y + h + 2), n, fill="white")
    out.save(HERE / "out" / "sets_sheet.jpg", quality=86)
    print("ok")
