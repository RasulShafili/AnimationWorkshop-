"""learnall school sets: classroom (biology board, gecko tank), hallway (lockers, club posters), cafeteria (KARATE CLUB poster),
gym (climbing ropes + mats, hoop), music_room (guitars, Maya's stool), recital_stage (school recital, grand piano),
recital_seats (audience rows seen from the stage; the empty third-row seat), field (soccer tryouts)."""
import math
import random

import la_sets as S
from la_sets import (F, SEAM, W, H, PPM, CREAM, box, rect, poly, oval, line, grad, halo, label, shadow, asset, lt, dk,
                     floor_lines, wall_frame, wall_clock, plant, books_row, poster, sky, city_skyline, tree_round, mk, rc,
                     ROOM_FLOOR, stage)
from la_sets_home import ds, crown, skirting, wood_floor
from longform25.assetlib.school import (lockers as LOCK, bleachers as BLEACH, basketball_hoop as HOOP, chalkboard as CHALK,
                                        class_desk as DESK, teacher_desk as TDESK, cafeteria_table as CTAB,
                                        soccer_goal as GOAL)
from longform25.assetlib.street import trash_bin as TBIN
from longform25.assetlib.nature import bush as BUSH

NAMES = ["classroom", "hallway", "field"]


def high_windows(c, xs, y, w, h, tod="day"):
    for x in xs:
        box(c, x - 14, y - 14, w + 28, h + 28, CREAM, 6)
        c.save(); c.rectangle(x, y, w, h); c.clip()
        sky(c, x, y, w, h, tod, seed=int(x))
        tree_round(c, x + w * .7, y + h + 40, .55, seed=int(x))
        c.restore()
        box(c, x + w / 2 - 6, y, 12, h, CREAM, 2, 2)
        box(c, x, y + h * .5 - 6, w, 12, CREAM, 2, 2)


def fist_icon(c, x, y, r):
    box(c, x - r * .7, y - r * .5, r * 1.4, r, "fff3db", r * .3, 2)
    for k in range(4):
        line(c, ((x - r * .5 + k * r * .33, y - r * .45), (x - r * .5 + k * r * .33, y - r * .1)), "c4543e", 2)


def cube_icon(c, x, y, r):
    cols = ("e0473d", "f2c14e", "3f9fd8", "7fbf5a", "fffdf6", "f08a3c")
    for i in range(3):
        for j in range(3):
            box(c, x - r * .75 + i * r * .5, y - r * .75 + j * r * .5, r * .46, r * .46, cols[(i + 2 * j) % 6], 3, 1.5)


def note_icon(c, x, y, r):
    oval(c, x - r * .3, y + r * .4, r * .3, r * .22, "fffdf6", 2)
    line(c, ((x - r * .02, y + r * .4), (x - r * .02, y - r * .6), (x + r * .5, y - r * .4)), "fffdf6", 4)


# =================================================================== CLASSROOM
RDX = (110, 0)


def _classroom(L, o):
    f, c = L.ctx["far"], L.ctx["mid"]
    grad(f, 0, 0, W, SEAM, "fdf0d6", "f4e0bd")
    crown(f, "fff8e8")
    rect(f, 0, 720, W, SEAM - 720, "e9c99a")
    box(f, -8, 712, W + 16, 14, "d9b27e", 2)
    skirting(f, "c9925a")
    high_windows(f, (80, 420), 250, 260, 380)
    asset(CHALK, f, 1250, SEAM - 120, 1, None, PPM * 1.05)                  # board with the maths
    bx, by = 1250, SEAM - 120 - 1.45 * PPM * 1.05
    for k, t in enumerate(("BIOLOGY", "Gecko feet", "Tiny hairs")):
        label(f, t, bx - 140 + k * 30, by - 40 + k * 70, 44, "f4f1e6", font="Comic Sans MS")
    line(f, ((bx + 160, by + 150), (bx + 330, by + 60)), "f4f1e6", 3, .8)
    oval(f, bx + 250, by + 60, 60, 60, "f4f1e6", 3, .0)
    for k, (t, col) in enumerate((("MATHS", "3e7fc4"), ("READ!", "e0745a"), ("SCIENCE", "4f9a8e"))):
        poster(f, 1820 + k * 190, 300 + (k % 2) * 40, 160, 210, t, col)
    wall_clock(f, 1250, 170, 44)
    box(f, 2050, 640, 300, 14, "a8743f", 3, 2)
    books_row(f, 2066, 640, 10, 3)
    c.save(); wood_floor(c, "e3c08f", "c9a06d", "b88d5c"); c.restore()
    tt = SEAM + 50 - .76 * PPM * ds(SEAM + 50)
    box(c, 650, tt - 150, 90, 120, "3e8f8a", 12, 2.5)                       # laC C0: teacher chair back behind the desk
    box(c, 664, tt - 136, 62, 92, "56aaa4", 9, 1.5)
    asset(TDESK, c, 690, SEAM + 50, 1, None, PPM * ds(SEAM + 50))           # teacher desk + globe + apple
    oval(c, 570, tt - 44, 40, 40, "6bb8e0", 2.5)
    poly(c, [(560, tt - 70), (590, tt - 30), (575, tt - 20)], "7fbf5a", 0, .9, out=False)
    line(c, ((570, tt - 4), (570, tt - 84)), "c9a24a", 3)
    oval(c, 810, tt - 14, 15, 15, "e0473d", 2)
    box(c, 690, tt - 30, 70, 26, "e5987a", 3, 2)
    for row, y in enumerate((1110, 1290)):                                  # student desks, 2 rows
        for k in range(4):
            x = 470 + k * 470 + row * 70 + RDX[row]                          # laC C0: row 0 clear of the teacher desk
            if row == 0 and k == 0:
                continue
            asset(DESK, c, x, y, 1, dict(view="3/4"), PPM * ds(y))
    if o.get("chess", False):                                                # chess club corner on the last desk
        x, y = 470 + 3 * 470 + RDX[0], 1110
        top = y - .72 * PPM * ds(y)
        cx = x + .255 * PPM * ds(y)
        poly(c, [(cx - 80, top - 2), (cx + 80, top - 2), (cx + 64, top - 30), (cx - 64, top - 30)], "f4e6c8", 2)
        for i in range(4):
            poly(c, [(cx - 80 + i * 40, top - 2), (cx - 60 + i * 40, top - 2), (cx - 48 + i * 32, top - 30), (cx - 64 + i * 32, top - 30)],
                 "6b4a3a", 0, .7, out=False)
        for k in range(5):
            oval(c, cx - 60 + k * 30, top - 40, 7, 12, "2b2b33" if k % 2 else "fffdf6", 1.5)
    plant(c, 2320, SEAM + 40, 1.0, 4)
    from la_sets_town import terrarium
    box(c,205,792,284,210,"a77553")
    for x in (219,354):
        box(c,x,806,120,182,"cd9364")
        oval(c,x+60,841,7,7,CREAM)
    terrarium(c,207,622,1,False,o.get("gecko",1))
    asset(TBIN, c, 120, SEAM + 60, 1, None, PPM * .6)


_dy = [1110, 1290]
stage("classroom", marks=mk(F, dict(tank=(475,1055),board=(1100, 1050), teacher=(1180, 1060), aisle=(700, 1200), door=(2250, 1040), front=(1250, 1320)),
                            seats={f"desk{r}_{k}": (470 + k * 470 + r * 70 + RDX[r] - round(.31 * PPM * ds(y)), y - round(.42 * PPM * ds(y)))
                                   for r, y in enumerate(_dy) for k in range(4) if not (r == 0 and k == 0)},
                            seat_floors={f"desk{r}_{k}": y for r, y in enumerate(_dy) for k in range(4) if r or k},
                            gecko=(347,692),board_box=(1250 - 380, SEAM - 120 - round(1.45 * PPM * 1.05) - 100, 760, 330),
                            chess=(470 + 3 * 470 + RDX[0] + round(.255 * PPM * ds(1110)), round(1110 - .72 * PPM * ds(1110)))),
      walk=dict(floor=ROOM_FLOOR, block=[(f"desk", 470 + k * 470 + r * 70 + RDX[r] - 140, 470 + k * 470 + r * 70 + RDX[r] + 140, y - 70, y)
                                         for r, y in enumerate(_dy) for k in range(4) if not (r == 0 and k == 0)]
                + [("tank",205,490,986,1003),("teacher_desk", 490, 910, SEAM, SEAM + 50)]))(_classroom)


# =================================================================== HALLWAY
def _hallway(L, o):
    rng = random.Random(21)
    f, c = L.ctx["far"], L.ctx["mid"]
    grad(f, 0, 0, W, SEAM, "e3eefb", "cfdff3")                               # cool blue school wall
    rect(f, 0, 0, W, 120, "eef0f6")
    floor_lines(f,0,120,"bdcce0",260,k=1.4,rows=(64,))
    for x in range(120, W, 520):
        box(f, x, 34, 300, 38, "fffbea", 6)
        halo(f, x + 150, 90, 260, 90, "fff6d8", .5)
    box(f, -8, 118, W + 16, 16, "c9d6e6", 2)
    rect(f, 0, 640, W, 360, "a9c3e3")
    box(f, -8, 630, W + 16, 14, "8fb0d6", 2)
    high_windows(f, (150, 1840), 200, 400, 190)
    c.save()
    grad(c, 0, SEAM, W, H - SEAM, "eef0ea", "d6d9cf")
    floor_lines(c, SEAM, H, "cfd3c6", 150, k=.55, rows=(1040, 1095, 1170, 1270))
    c.restore()
    skirting(c, "6f8fb8")
    asset(LOCK, c, 390, SEAM)
    door_x = 900
    from gatekit import Gate
    door = Gate(795,1005,SEAM,455,post_w=15,post_over=8,eye_y=350)
    door.floor_strip(c,CREAM)
    door.posts(c,"6f8fb8",lintel=True)
    door.leaf(c,0,"f0a35e",planks=1,brace=False)
    box(c, door_x - 60, SEAM - 500, 120, 150, "cde6f4", 4)
    oval(c, door_x + 75, SEAM - 270, 12, 12, "e6c35c")
    box(c, door_x - 85, SEAM - 624, 170, 50, "fffdf6", 4)
    label(c, "ROOM 12", door_x, SEAM - 590, 24, "3e4a7a")
    asset(LOCK, c, 1410, SEAM)
    for j in range(6):
        box(c,1138+j*100,555,40,18,CREAM,1,1)
        label(c,str(207+j),1158+j*100,569,14,S.INK)
    box(c, 1030, 290, 320, 230, "b98a5c", 8)                                # club notice board
    box(c, 1044, 304, 292, 202, "d9b483", 4)
    for (px, py, pw, ph, col, txt) in ((1054, 314, 130, 88, "ffd8e4", "KARATE"), (1194, 318, 132, 80, "d9f0e6", "CHESS"),
                                        (1058, 412, 120, 84, "fff6c4", "ROBOTICS"), (1190, 408, 136, 88, "e6e0ff", "DRAMA")):
        box(c, px, py, pw, ph, col, 3)
        label(c, txt, px + pw / 2, py + 30, 15, "4a3a4a")
        line(c, ((px + 14, py + 52), (px + pw - 14, py + 52)), "9a8a9a", 2)
        oval(c, px + pw / 2, py + 4, 5, 5, "d0453d")
    tx = 1780                                                               # trophy case
    box(c, tx, SEAM - 470, 330, 470, "8a5c45", 8)
    box(c, tx + 16, SEAM - 454, 298, 300, "dcecf2", 4)
    for sy in (SEAM - 354, SEAM - 254):
        box(c, tx + 16, sy, 298, 10, "b98a5c", 2)
    for k, (dx, th, col) in enumerate(((50, 80, "e6b84a"), (120, 62, "c9ccd6"), (190, 92, "e6b84a"), (260, 56, "d29b62"),
                                       (70, 70, "c9ccd6"), (150, 84, "e6b84a"), (240, 66, "e6b84a"))):
        by = SEAM - 354 if k < 4 else SEAM - 254
        box(c, tx + dx - 16, by - 18, 32, 18, "6d4a33", 3)
        line(c,[(tx+dx,by-34),(tx+dx,by-18)],col,8)
        poly(c, ((tx + dx - 20, by - th), (tx + dx + 20, by - th), (tx + dx + 8, by - 30), (tx + dx - 8, by - 30)), col)
    halo(c, tx + 165, SEAM - 380, 150, 80, "ffffff", .35)
    box(c, tx + 16, SEAM - 140, 298, 124, "a87355", 4)
    box(c, 2200, SEAM - 280, 40, 280, "aab0bc", 4)                          # drinking fountain
    box(c, 2160, SEAM - 330, 120, 50, "dfe3ea", 18)
    oval(c, 2220, SEAM - 322, 44, 10, "b9c4d0")
    box(c, 1050, 150, 120, 48, "2e7d4f", 6)
    label(c, "EXIT", 1110, 186, 30, "ffffff")
    wall_clock(c, 1600, 250, 50)
    poster(c, 1530, 330, 140, 150, "GO", "c4543e", "HAWKS")
    poster(c, 2300, 300, 90, 150, "", "6b7fd6", icon=cube_icon)


stage("hallway", marks=mk(F, dict(left=500, center=1200, right=1900, at_lockers=(1410, SEAM + 8), door=(900, SEAM + 10),
                                  board=(1190, 1060)),
                          ceiling_y=108,wall_x=68,lockers=((88, 692), (1108, 1712)), notice_board=(1030, 290, 320, 230), door_x=900),
      walk=dict(floor=ROOM_FLOOR, block=[]))(_hallway)


# =================================================================== CAFETERIA
CAF_T = [(700, 1080), (1700, 1080), (1200, 1300)]           # cafeteria tables (x, ground)


def _cafeteria(L, o):
    f, c = L.ctx["far"], L.ctx["mid"]
    grad(f, 0, 0, W, SEAM, "fff1dc", "fbe1c0")
    crown(f, "fffaf0")
    rect(f, 0, 680, W, SEAM - 680, "f2b880")
    for x in range(0, W, 60):
        line(f, ((x, 680), (x, SEAM)), "e8a96e", 2)
    box(f, -8, 672, W + 16, 14, "e0a060", 2)
    high_windows(f, (100, 480), 230, 280, 300)
    # serving counter + menu board, centre-right
    box(f, 1050, 230, 560, 200, "2b3a4a", 10)
    label(f, "TODAY", 1330, 290, 40, "ffd36a")
    for k, t in enumerate(("PIZZA  2.50", "PASTA  2.00", "PUDDING  1.00")):
        label(f, t, 1330, 340 + k * 34, 26, "f4f1e6", font="Comic Sans MS")
    box(c, 980, SEAM - 300, 700, 300, "c9ccd6", 6)
    box(c, 960, SEAM - 320, 740, 30, "e6e8ee", 6)
    for k in range(5):
        box(c, 1000 + k * 136, SEAM - 290, 120, 70, "aab0bc", 6, 2)
        oval(c, 1060 + k * 136, SEAM - 296, 46, 10, ("f2c14e", "e0745a", "7fbf5a", "f6e7c8", "c97a52")[k], 2)
    box(c, 990, SEAM - 210, 680, 10, "9aa0ad", 2, 2)
    for k in range(6):                                                      # tray stack
        box(c, 830, SEAM - 120 - k * 14, 120, 12, "e0745a", 4, 1.5)
    box(c, 840, SEAM - 40, 100, 40, "9aa0ad", 4, 2)
    # THE KARATE CLUB poster (big, readable) on the right wall
    poster(f, 1900, 230, 300, 400, "KARATE", "c4543e", "CLUB", icon=fist_icon)
    poster(f, 2240, 300, 130, 180, "EAT", "4f9a8e", "GREEN")
    c.save()
    grad(c, 0, SEAM, W, H - SEAM, "f3ece0", "dcd0bc")
    for i in range(-12, 26):
        for j in range(6):
            if (i + j) % 2:
                y0, y1 = SEAM + j * 60, SEAM + (j + 1) * 60
                k0, k1 = .6 + .4 * (y0 - SEAM) / 350, .6 + .4 * (y1 - SEAM) / 350
                xa, xb = i * 110, (i + 1) * 110
                poly(c, [(1200 + (xa - 1200) * k0, y0), (1200 + (xb - 1200) * k0, y0), (1200 + (xb - 1200) * k1, y1),
                         (1200 + (xa - 1200) * k1, y1)], "e4d8c4", 0, out=False)
    c.restore()
    for x, g in CAF_T:
        asset(CTAB, c, x, g, 1, None, PPM * ds(g))
    for x, g in CAF_T[:2]:                                                  # trays/milk on the back tables
        top = g - .76 * PPM * ds(g)
        for k in range(2):
            box(c, x - 160 + k * 260, top - 12, 110, 12, "7fa8d6", 3, 1.5)
            box(c, x - 120 + k * 260, top - 40, 24, 30, "fffdf6", 3, 1.5)
    asset(TBIN, c, 2300, SEAM + 40, 1, None, PPM * .7)
    plant(c, 120, SEAM + 40, 1.1, 6)


def _caf_seats():
    d, fl = {}, {}
    for n_, (x, g) in enumerate(CAF_T):
        s = PPM * ds(g)
        for k, (dx, up) in enumerate(((-0.92, .44), (-0.37, .44), (0.19, .44), (0.74, .44))):
            d[f"t{n_}_{k}"] = (round(x + dx * s), round(g - up * s))
            fl[f"t{n_}_{k}"] = g
    return d, fl


_cs, _cf = _caf_seats()
stage("cafeteria", marks=mk(F, dict(left=(420, 1150), center=(1200, 1130), counter=(1300, 1030), poster=(2050, 1050),
                                    right=(2050, 1200)),
                            seats=_cs, seat_floors=_cf, tables=CAF_T,
                            table_tops={i: round(g - .76 * PPM * ds(g)) for i, (x, g) in enumerate(CAF_T)},
                            karate_poster=(1900, 230, 300, 400)),
      walk=dict(floor=ROOM_FLOOR, block=[("table", x - round(1.2 * PPM * ds(g)), x + round(1.28 * PPM * ds(g)), g - 60, g)
                                         for x, g in CAF_T] + [("trays", 830, 950, SEAM - 40, SEAM)]))(_cafeteria)


# =================================================================== GYM (climbing ropes for the catch)
ROPES = (1480, 1620)
ROPE_TOP, ROPE_END = 190, 930
MAT = (1300, 1800, 1040, 1140)


def _gym(L, o):
    rng = random.Random(31)
    f, c = L.ctx["far"], L.ctx["mid"]
    grad(f, 0, 0, W, 190, "6b5f86", "877ba0")
    for x in range(-120, W + 120, 240):
        line(f, ((x, 0), (x + 120, 172), (x + 240, 0)), "564c72", 7)
    line(f, ((0, 176), (W, 176)), "564c72", 9)
    for x in range(160, W, 480):
        halo(f, x + 120, 200, 160, 70, "fff4cf", .55)
        box(f, x + 70, 180, 100, 22, "fff8de", 6)
    grad(f, 0, 190, W, SEAM - 190, "f3ead8", "eadbc0")
    for y in range(230, SEAM, 46):
        line(f, ((0, y), (W, y)), "e2d2b5", 2)
        for x in range(60, W, 300):
            xx = x + (150 if (y // 46) % 2 else 0)
            line(f, ((xx, y), (xx, y + 46)), "e2d2b5", 2)
    for x in range(100, W, 400):
        box(f, x, 220, 260, 120, "fbf6ea", 4)
        grad(f, x + 10, 230, 240, 100, "9fcdf0", "e8f4fb")
        line(f, ((x + 130, 230), (x + 130, 330)), "fbf6ea", 6)
    rect(f, 0, 520, W, 44, "2879dc"); rect(f, 0, 564, W, 16, "f2c14e")      # blue / gold band
    c.save()
    grad(c, 0, SEAM, W, H - SEAM, "eec27f", "d7a160")
    for x in range(-900, 3300, 120):
        line(c, ((1200 + (x - 1200) * .6, SEAM), (x, H)), "cf9a5b", 2)
    c.restore()
    line(c, ((0, 1060), (W, 1060)), "e0745a", 5)
    c.save(); c.translate(900, 1170); c.scale(1, .17); c.arc(0, 0, 300, 0, math.tau); c.restore()
    c.set_source_rgb(*S.I.C("3e4a7a")); c.set_line_width(5); c.stroke()
    box(c, -8, SEAM - 26, W + 16, 26, "3e4a7a", 2)
    box(c, 700, 380, 800, 100, "3e4a7a", 10)
    label(c, "MAPLE HIGH HAWKS", 1100, 448, 52, "ffc46a")
    box(c, 920, 214, 360, 140, "2b2f45", 10)
    for t, x in (("HOME", 1010), ("GUEST", 1190)):
        label(c, t, x, 252, 24, "fff3db")
        box(c, x - 52, 266, 104, 64, "141726", 6)
        label(c, "0", x, 318, 52, "ff6a4a")
    asset(BLEACH, c, 380, SEAM, 1, None, PPM * .8)
    # climbing ropes from a beam + the blue landing mat
    box(c, ROPES[0] - 120, ROPE_TOP - 20, ROPES[1] - ROPES[0] + 240, 26, "7a6a5a", 4)
    for rx in ROPES:
        for k in range(0, ROPE_END - ROPE_TOP, 18):
            oval(c, rx + (2 if (k // 18) % 2 else -2), ROPE_TOP + k + 9, 9, 10, "c9a26b", 1.5)
        oval(c, rx, ROPE_END, 14, 18, "b08a55", 2)
        oval(c, rx, ROPE_TOP + 6, 16, 10, "8a8a99", 2)
    x0, x1, y0, y1 = MAT
    poly(c, [(x0 + 60, y0), (x1 - 60, y0), (x1, y1), (x0, y1)], "3f7fd0", 3)
    poly(c, [(x0, y1), (x1, y1), (x1, y1 + 30), (x0, y1 + 30)], "2c62a8", 3)
    for k in range(1, 4):
        xa = x0 + 60 + (x1 - x0 - 120) * k / 4
        line(c, ((xa, y0), (x0 + (x1 - x0) * k / 4, y1)), "2c62a8", 2)
    asset(HOOP, c, 2240, SEAM + 6, -1, None, PPM * .92)
    cx = 2000
    box(c, cx - 130, SEAM - 150, 260, 120, "9aa0ad", 10)
    for k in range(9):
        oval(c, cx - 100 + (k % 5) * 50, SEAM - 170 - (k // 5) * 38, 26, 26, "e07a3a", 2)
    for wx in (cx - 110, cx + 110):
        oval(c, wx, SEAM - 22, 18, 18, "40404f")
    for x in range(100, W, 400):
        halo(c, x + 260, 1150, 180, 40, "fff3cf", .35)


stage("gym", marks=mk(F, dict(left=600, center=1100, mat=(1550, 1100), mat_front=(1550, 1180), hoop_lane=(1900, 1150),
                              half_court=(900, 1170), bleachers=(380, 1060)),
                      ropes=ROPES, rope_top=ROPE_TOP, rope_end=ROPE_END, mat=MAT, hoop_x=2240,
                      rim=(round(2240 - 1.59 * PPM * .92), round(SEAM + 6 - 3.05 * PPM * .92))),
      walk=dict(floor=ROOM_FLOOR, block=[("ball_cart", 1870, 2130, SEAM - 20, SEAM + 2)]))(_gym)


# =================================================================== MUSIC ROOM
def guitar(c, x, g, h, col="d98a3a", ang=0.):
    c.save(); c.translate(x, g); c.rotate(ang)
    line(c, ((0, -h * .55), (0, -h)), "5a3a2a", h * .05)
    box(c, -h * .05, -h * 1.04, h * .1, h * .08, "3a2a24", 4, 2)
    oval(c, 0, -h * .38, h * .2, h * .17, col, 2.5)
    oval(c, 0, -h * .18, h * .25, h * .2, col, 2.5)
    oval(c, 0, -h * .32, h * .06, h * .06, "3a2a24", 1.5)
    c.restore()


def music_stand(c, x, g, h=300):
    line(c, ((x, g), (x, g - h * .7)), "3a3a44", 5)
    for dx in (-40, 0, 40):
        line(c, ((x, g - 30), (x + dx, g)), "3a3a44", 4)
    poly(c, [(x - 70, g - h * .7), (x + 70, g - h * .7), (x + 60, g - h), (x - 60, g - h)], "3a3a44", 2)
    box(c, x - 50, g - h * .97, 100, h * .25, "fffaf0", 2, 1.5)


def _music_room(L, o):
    f, c = L.ctx["far"], L.ctx["mid"]
    grad(f, 0, 0, W, SEAM, "efe4fb", "ddd0f0")
    crown(f, "f8f2ff")
    for k in range(7):                                                      # acoustic panels
        box(f, 120 + k * 330, 240, 240, 300, ("b9a6e0", "a8c8e8", "f0b8c8")[k % 3], 14, 2.5)
        for j in range(3):
            line(f, ((140 + k * 330, 300 + j * 80), (340 + k * 330, 300 + j * 80)), "ffffff", 2, .4)
    skirting(f, "8f7fb8")
    high_windows(f, (2080,), 600, 240, 260)
    label(f, "MUSIC", 1200, 180, 70, "6b4fa8")
    for k in range(5):
        note_icon(f, 300 + k * 140 + (1100 if k > 2 else 0), 150 + (k % 2) * 40, 26)
    c.save(); wood_floor(c, "d9b08a", "bf9068", "b08058"); c.restore()
    S.upright_piano(c, 600, SEAM + 4, .85, "3a2a3a", extras=False)
    for k, (x, col) in enumerate(((1000, "d98a3a"), (1080, "c4543e"), (1160, "2b2b33"))):   # guitars on stands
        line(c, ((x - 30, SEAM + 10), (x, SEAM - 60), (x + 30, SEAM + 10)), "3a3a44", 4)
        guitar(c, x, SEAM - 10, 300, col)
    dx = 1700                                                               # drum kit
    oval(c, dx, SEAM + 40, 120, 90, "e0473d", 3)
    oval(c, dx, SEAM + 40, 90, 66, "fffdf6", 2)
    for k, (ox, oy, r) in enumerate(((-150, -40, 50), (150, -50, 46), (-40, -110, 40), (60, -115, 40))):
        oval(c, dx + ox, SEAM + oy, r, r * .45, "e0473d", 2.5)
        oval(c, dx + ox, SEAM + oy - r * .2, r * .92, r * .35, "fffdf6", 2)
    for ox in (-230, 240):
        line(c, ((dx + ox, SEAM + 60), (dx + ox, SEAM - 200)), "8a8a99", 4)
        oval(c, dx + ox, SEAM - 200, 70, 12, "e6c35c", 2)
    music_stand(c, 1340, 1120, 330)
    music_stand(c, 860, 1160, 340)
    for k, x in enumerate((1460, 2140)):                                    # stools (Maya sits on the left one)
        g = 1150
        h_ = .62 * PPM * ds(g)
        for dxx in (-34, 34):
            line(c, ((x + dxx, g), (x + dxx * .6, g - h_)), "8a8a99", 5)
        oval(c, x, g - h_, 56, 16, "2879dc" if k else "4fb0a8", 2.5)
    poster(c, 2250, 330, 120, 170, "JAZZ", "f2c14e", txt="3a2a3a")
    plant(c, 120, SEAM + 60, 1.1, 7)


_sh = 1150 - round(.62 * PPM * ds(1150))
stage("music_room", marks=mk(F, dict(piano=(600, 1100), center=1200, guitars=(1080, 1060), drums=(1700, 1160), door=(2250, 1060)),
                             seats=dict(stool_l=(1460, _sh), stool_r=(2140, _sh), piano_bench=(600, 1000)),
                             seat_floors=dict(stool_l=1150, stool_r=1150), music_stand=(1340, 1120)),
      walk=dict(floor=ROOM_FLOOR, block=[("drums", 1500, 1950, SEAM - 40, SEAM + 130), ("stand", 1300, 1380, 1080, 1120),
                                         ("stand", 820, 900, 1120, 1160)]))(_music_room)


# =================================================================== RECITAL (school hall): stage view + audience view
ST_BACK, ST_FRONT = 860, 1110           # stage deck depth range (y)
ST_LIP = 1180                           # front face bottom


def curtains(c, x0, x1, top, bottom, col="b8283a", folds=9):
    w = (x1 - x0) / folds
    for k in range(folds):
        grad(c, x0 + k * w, top, w, bottom - top, S.lt(col, .1) if k % 2 else col, S.dk(col, .2) if k % 2 else S.dk(col, .3), )
    for k in range(folds + 1):
        line(c, ((x0 + k * w, top), (x0 + k * w, bottom)), S.dk(col, .4), 3, .7)


def _recital_stage(L, o):
    s_, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    grad(s_, 0, 0, W, H, "2a1f3a", "3a2a4a")
    grad(f, 300, 120, 1800, ST_BACK - 120, "4a3a5e", "2e2440")             # dark stage back wall
    curtains(f, 300, 2100, 120, ST_BACK, "7a2a3a", 14)
    halo(f, 1200, 500, 700, 350, "ffd9a0", .25)
    c.save()
    grad(c, 230, ST_BACK, 1940, ST_FRONT - ST_BACK, "b88358", "9c6a44")      # stage deck (wood)
    for k in range(-6, 16):
        line(c, ((1200 + (k * 150 - 1200) * .8, ST_BACK), (k * 150, ST_FRONT)), "8a5a3a", 2, .6)
    c.restore()
    poly(c, [(150, ST_FRONT), (2250, ST_FRONT), (2250, ST_LIP), (150, ST_LIP)], "5a3a2a", 3)   # stage front face
    for k in range(10):
        oval(c, 300 + k * 200, ST_FRONT + 6, 30, 7, "ffe9b0", 1.5)            # footlights
    # proscenium + side curtains + valance (mid so they frame the deck)
    poly(c, [(0, 0), (W, 0), (W, H), (2220, H), (2160, 120), (240, 120), (180, H), (0, H)], "6b2030", 3)
    curtains(c, 160, 420, 120, ST_FRONT, "b8283a", 4)
    curtains(c, 1980, 2240, 120, ST_FRONT, "b8283a", 4)
    box(c, 140, 80, 2120, 110, "c9283a", 8)
    for k in range(18):
        oval(c, 200 + k * 118, 190, 59, 26, "a81e30", 2)
    box(c, 820, 60, 760, 70, "e6c35c", 10)
    label(c, "MAPLE HIGH  RECITAL", 1200, 110, 44, "6b2030")
    # grand piano centre, bench
    P = S.grand_front(c, 1250, 1000, 1.0)
    S.RECITAL_P = P
    S.piano_bench(c, P["bench_x"], 1060, ds(1060) * .95, "1d1b24", .9)
    if o.get("spot", True):
        c.save(); c.set_operator(S.cairo.OPERATOR_ADD)
        poly(c, [(1150, 0), (1330, 0), (1600, 1080), (880, 1080)], "fff1c8", 0, .08, out=False)
        c.restore()
        halo(c, 1240, 1040, 420, 70, "fff1c8", .4)
    # audience heads in the foreground (near layer, silhouettes)
    for k in range(13):
        x = 60 + k * 190 + (k % 2) * 30
        S.oval(n, x, 1330, 80, 80, "1b1820", 2)
        S.oval(n, x - 20, 1300, 22, 14, "4a4458", 0, .5, out=False)
        S.box(n, x - 110, 1380, 220, 60, "2a2436", 20, 2)


stage("recital_stage", marks=mk(ST_FRONT - 20, dict(center=(1200, 1080), left=(700, 1040), right=(1750, 1040), wings_l=(330, 1000),
                                                   wings_r=(2100, 1000)), yv=350,
                                seats=dict(bench=(1250 - round(1.6 * PPM * .25), 1060 - round(.5 * PPM * ds(1060) * .95) - 34)),
                                seat_floors=dict(bench=1060), piano=dict(x=1250, g=1000, s=1.0), stage_front=ST_FRONT),
      walk=dict(floor=[rc(200, 2200, ST_BACK, ST_FRONT)], block=[("piano", 1250 - 640, 1250 + 610, 920, 1000)]))(_recital_stage)


ROWS = [(1250, 1.0), (1080, .8), (950, .64), (850, .52), (770, .42)]       # audience rows (seat floor y, scale)


def seat_row(c, y, s, n0, empty=None, col="b8283a"):
    sw = 150 * s
    xs = []
    for k in range(n0):
        x = W / 2 + (k - (n0 - 1) / 2) * sw * 1.02
        xs.append(x)
        box(c, x - sw * .46, y - 230 * s, sw * .92, 170 * s, col, 14 * s, 2.5)
        box(c, x - sw * .5, y - 80 * s, sw, 50 * s, S.dk(col, .1), 10 * s, 2.5)
        line(c, ((x - sw * .4, y - 30 * s), (x - sw * .4, y)), "3a3a44", 4 * s)
        line(c, ((x + sw * .4, y - 30 * s), (x + sw * .4, y)), "3a3a44", 4 * s)
    return xs


def _recital_seats(L, o):
    f, c = L.ctx["far"], L.ctx["mid"]
    grad(f, 0, 0, W, 760, "3a2f52", "5a4a72")                                # back wall of the hall
    for x in range(100, W, 400):
        box(f, x, 300, 120, 220, "e6c35c", 8, 2)                            # wall lamps
        halo(f, x + 60, 360, 200, 160, "ffd9a0", .35)
    box(f, 900, 140, 600, 90, "2e7d4f", 8)
    label(f, "EXIT", 1200, 200, 50, "ffffff")
    grad(c, 0, 760, W, H - 760, "6a3a4a", "4a2a3a")                          # carpeted rake
    S.SEAT_XS = {}
    for r, (y, s) in reversed(list(enumerate(ROWS))):
        S.SEAT_XS[r] = seat_row(c, y, s, int(15 / s ** .6) if r else 13)
    halo(c, 1200, 1300, 1300, 200, "ffd9a0", .15)


def _row_seats():
    d, fl = {}, {}
    for r, (y, s) in enumerate(ROWS):
        n0 = int(15 / s ** .6) if r else 13
        sw = 150 * s
        for k in range(n0):
            x = W / 2 + (k - (n0 - 1) / 2) * sw * 1.02
            d[f"r{r + 1}_{k}"] = (round(x), round(y - 80 * s))
            fl[f"r{r + 1}_{k}"] = y
    return d, fl


_rs, _rf = _row_seats()
stage("recital_seats", marks=dict(floor_y=1250, stand={}, hs={}, yv=None, yref=1250, href=443, seats=_rs, seat_floors=_rf,
                                  rows=ROWS, row_hs=[round(443 * s) for y, s in ROWS],
                                  empty_third_row=("r3_" + str((int(15 / .64 ** .6)) // 2 + 2)),
                                  note="seated people: hips at seats[key], height = row_hs[row]; leave empty_third_row empty"),
      walk=dict(floor=[], block=[]))(_recital_seats)


# =================================================================== SOCCER FIELD (tryouts)
FIELD_TOP = 820


def _field(L, o):
    rng = random.Random(41)
    s_, f, c = L.ctx["sky"], L.ctx["far"], L.ctx["mid"]
    sky(s_, 0, 0, W, FIELD_TOP, L.tod, seed=21)
    box(f, 200, FIELD_TOP - 300, 1200, 300, "e8c9a8", 4)                    # school building
    poly(f, [(170, FIELD_TOP - 300), (1430, FIELD_TOP - 300), (1380, FIELD_TOP - 350), (220, FIELD_TOP - 350)], "a0705a", 3)
    for r in range(2):
        for k in range(10):
            box(f, 250 + k * 115, FIELD_TOP - 270 + r * 120, 80, 80, "fffaf0", 3, 2)
            rect(f, 256 + k * 115, FIELD_TOP - 264 + r * 120, 68, 68, "b7d7ee")
    box(f, 720, FIELD_TOP - 90, 160, 90, "6b7fa8", 4)
    label(f, "MAPLE HIGH", 800, FIELD_TOP - 315, 34, "fff3db")
    for k in range(8):
        tree_round(f, 1500 + k * 130, FIELD_TOP + 10, rng.uniform(.6, .8), seed=k + 70)
    for k in range(4):
        tree_round(f, -40 + k * 80, FIELD_TOP + 10, .7, seed=k + 90)
    c.save()
    grad(c, 0, FIELD_TOP, W, H - FIELD_TOP, "8fd070", "5fa95a")
    for k in range(-4, 14):
        poly(c, [(k * 240, H), (k * 240 + 120, H), (1200 + (k * 240 + 120 - 1200) * .35, FIELD_TOP),
                 (1200 + (k * 240 - 1200) * .35, FIELD_TOP)], "ffffff", 0, .06, out=False)
    c.restore()
    line(c, ((0, 900), (W, 900)), "ffffff", 5, .85)                          # touch line
    line(c, ((1200, 900), (1200, H)), "ffffff", 5, .7)
    c.save(); c.translate(1200, 1110); c.scale(1, .22); c.arc(0, 0, 420, 0, math.tau); c.restore()
    c.set_source_rgba(1, 1, 1, .7); c.set_line_width(5); c.stroke()
    for x in (1400,1920):
        box(c,x,350,32,470,"495369")
    box(c,1330,120,680,400,"272b41")
    grad(c,1350,140,640,360,"2f4672","678eac")
    label(c,"HAWKS",1670,342,85,CREAM)
    for row in range(5):
        y = 560+row*52
        box(c,-5,y+39,2410,62,"8391a1")
        for j in range(44):
            if j%11:
                box(c,j*55,y,51,54,("b63b54","f2755e")[row%2],10,2)
                box(c,j*55,y+41,51,12,"892c48",4,2)
    box(c,-5,820,2410,28,"455373")
    asset(GOAL, c, 2120, 960, -1, dict(view="3/4"), PPM * .55)
    for k in range(6):                                                      # training cones
        x = 1250 + k * 120
        poly(c, [(x - 14, 1180), (x + 14, 1180), (x, 1140)], "f08a3c", 2)
    box(c, 840, 1030, 230, 16, "a8743f", 3, 2)                               # coach table: water cooler + oranges
    for dx in (860, 1050):
        line(c, ((dx, 1046), (dx, 1110)), "6b5a50", 5)
    box(c, 860, 960, 70, 70, "2879dc", 10, 2)
    box(c, 878, 940, 34, 22, "fffdf6", 4, 2)
    oval(c, 1000, 1024, 46, 12, "e6e8ee", 2)
    for k in range(5):
        oval(c, 975 + k * 13, 1014 - (k % 2) * 6, 10, 10, "f08a3c", 1.5)
    for k in range(3):
        x=1600+k*70
        shadow(c,x,1285,38)
        oval(c,x,1260,24,24,"fffdf6",2)
        for j in range(6):
            a=j*math.tau/6
            oval(c,x+16*math.cos(a),1260+16*math.sin(a),4,4,"454663",1)
        oval(c,x,1260,7,7,"454663",1)
    asset(BUSH, c, 60, 940, 1, None, PPM * .7)


stage("field", marks=mk(1150, dict(left=(500, 1120), center=(1200, 1150), coach=(1000, 1120), cones=(1500, 1200),
                                    goal=(1900, 1060), front=(900, 1290)), yv=520, yref=1150, href=430,
                        screen=(1350,140,640,360),goal_mouth=(2120, 960)),
      walk=dict(floor=[rc(-50, 2450, 905, 1400)], block=[("coach_table", 830, 1080, 1030, 1110),
                                                        ("stands",0,2400,820,848)]))(_field)


S.painter_ready(__name__)
