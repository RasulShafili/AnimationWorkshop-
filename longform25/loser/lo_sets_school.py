"""loser school sets: cafeteria (hot-dog contest table), gym (limbo stands, bar layer), boxing_club (small ring, front
ropes in near), hallway (+bare: lockers in Codex's locker-move style, window onto the oak), oak (+bare: exterior),
egg_race (flashback field lanes), musical_chairs (party room, row of chairs). Registered into lo_sets."""
import math
import random

import lo_sets as S
from lo_sets import (F, SEAM, W, H, PPM, CREAM, INK, box, rect, poly, oval, line, grad, halo, label, shadow, asset, lt, dk,
                     floor_lines, wall_frame, wall_clock, plant, poster, sky, tree_round, house_row, hedge, string_lights,
                     mk, rc, ROOM_FLOOR, stage)
from lo_sets_home import (ds, P, lawn, ext_window, house_door, cabinets, tiles, tiles_floor, ceiling, wy, SW, balloon,
                          bunting_letters, cupcake, gift, cloth_table)
from lo_sets_town import chair_side
from longform25.assetlib.school import bleachers as BLEACH, basketball_hoop as HOOP
from longform25.assetlib.home import chair as CHAIR, sofa as SOFA
from longform25.assetlib.nature import bush as BUSH, flowers as FLOWERS
from longform25.assetlib.street import bench as BENCH

NAMES = ["cafeteria", "gym", "boxing_club", "hallway", "hallway+bare", "oak", "oak+bare", "oak+notree", "egg_race", "musical_chairs"]


def school_wall(f, top="fbe7c8", bot="f6d8ae", dado="e9a07a"):
    grad(f, 0, 0, W, SEAM, top, bot)
    d0 = wy(1.1)
    rect(f, 0, d0, W, SEAM - d0, dado)
    box(f, -8, d0 - 8, W + 16, 14, lt(dado, .3), 2, 2)
    ceiling(f, wy(3.0), "fff3dc", "f0d9b4")


def high_window(f, x, y, w, h, outside="day"):
    box(f, x - 12, y - 12, w + 24, h + 24, "fff9ee", 4, 2.5)
    grad(f, x, y, w, h, "8fd0f0", "e3f4f6")
    for k in range(1, 3):
        line(f, ((x + w * k / 3, y), (x + w * k / 3, y + h)), "fff9ee", 6)
    line(f, ((x, y + h / 2), (x + w, y + h / 2)), "fff9ee", 6)


def pennant(f, x, y, w, text, col, txt="fff4dc"):
    poly(f, [(x, y), (x + w, y + w * .18), (x, y + w * .36)], col, 2)
    c = f
    c.save(); c.translate(x + w * .36, y + w * .22); c.rotate(.18)
    label(c, text, 0, 0, w * .12, txt)
    c.restore()


# =================================================================== CAFETERIA (hot-dog contest)
CF_TABLE = (1200, 1190)                 # contest table front-centre floor point (long side faces camera)


def stool(c, x, g, s, col="ef8a6b"):
    """Round stool .46 m, (x, g) floor."""
    for k in (-1, 1):
        line(c, ((x + k * .1 * s, g), (x + k * .07 * s, g - .44 * s)), "8a8a96", 5)
    line(c, ((x - .09 * s, g - .15 * s), (x + .09 * s, g - .15 * s)), "8a8a96", 3)
    oval(c, x, g - .45 * s, .17 * s, .04 * s, col, 2)
    box(c, x - .17 * s, g - .46 * s, .34 * s, .03 * s, col, 3, 1.5)


def _cafeteria(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    school_wall(f, "fff0c9", "fbe0ad", "9cbf7a")
    s = SW
    # serving counter (left back) with sneeze guard, food pans, trays; menu board above
    top = wy(.95)
    box(f, 80, top, 900, SEAM - top, "c9d3dc", 4, 2.5)
    for k in range(5):
        box(f, 100 + k * 175, top + 20, 150, SEAM - top - 40, "dde4ea", 4, 1.5)
    box(f, 70, top - 10, 920, 20, "eef2f5", 4, 2)
    for k, col in enumerate(("f7d77a", "ef8a6b", "9cbf7a")):
        box(f, 120 + k * 210, top - 26, 170, 22, "aab6c2", 3, 1.5)
        oval(f, 205 + k * 210, top - 28, 70, 8, col, 1, out=False)
    line(f, ((80, top - 150), (990, top - 150)), "dff3fa", 6, .9)
    for x in (90, 530, 980):
        line(f, ((x, top - 10), (x, top - 150)), "aab6c2", 4)
    for k in range(6):
        box(f, 800 + k * 3, top - 22 - k * 8, 140, 10, "ef8a6b", 3, 1.5)             # tray stack on the counter
    mb = (240, wy(3.0) + 8, 620, 230)
    box(f, mb[0], mb[1], mb[2], mb[3], "3c4a5a", 8, 3)
    label(f, "TODAY'S LUNCH", mb[0] + mb[2] / 2, mb[1] + 60, 40, "f7d77a")
    for k, t in enumerate(("HOT DOGS", "APPLES", "MILK")):
        label(f, t, mb[0] + mb[2] / 2, mb[1] + 120 + k * 46, 32, "fff4dc")
    # contest banner + posters + windows (right)
    bunting_letters(f, 1150, wy(2.75), 2300, wy(2.75), "HOT DOG CONTEST", 30)
    for k in range(2):
        high_window(f, 1420 + k * 450, wy(2.3), 340, 260)
    poster(f, 1150, wy(2.0), 150, 190, "EAT", "ef8a6b", "GREENS")
    poster(f, 2260, wy(2.0), 120, 170, "MILK", "8fd0f0")
    wall_clock(f, 1010, wy(2.4), 40)
    box(f, 300, wy(3.55), 1800, 110, "2e5e7e", 10, 3)                 # mural banner high on the wall
    label(f, "MAPLE GROVE CAFETERIA", 1200, wy(3.55) + 76, 60, "f7d77a")
    for x in (420, 1000, 1600, 2150):                                 # school pendant lamps (above the mural)
        line(f, ((x, 0), (x, wy(4.25))), "6a5a50", 3)
        poly(f, [(x - 70, wy(4.25) + 40), (x + 70, wy(4.25) + 40), (x + 30, wy(4.25)), (x - 30, wy(4.25))], "f7d77a", 2)
        oval(f, x, wy(4.25) + 42, 26, 8, "fff3cf", 1.5)
    tiles_floor(c, SEAM, "f3e3c4", "e0c9a2", tw=140)
    # background long tables with benches (side view, empty trays)
    for (tx, g) in ((420, 1100), (1960, 1085)):
        st = P(g)
        tw = 2.4 * st
        for k in (-1, 1):
            box(c, tx - tw / 2 + 20, g - .45 * st, tw - 40, .05 * st, "8fd0f0", 3, 1.5)        # bench (behind)
        tt = g - .76 * st
        box(c, tx - tw / 2, tt, tw, .05 * st, "f7d77a", 3, 2)
        for k in (-1, 1):
            line(c, ((tx + k * tw * .4, tt + 8), (tx + k * tw * .4, g)), "8a8a96", 6)
            line(c, ((tx + k * tw * .3, g - .45 * st), (tx + k * tw * .3, g)), "8a8a96", 4)
        for k in range(3):
            box(c, tx - tw * .35 + k * tw * .3, tt - 8, 70, 9, "ef8a6b", 3, 1.2)
    # contest table + 2 stools behind it (contestants sit facing the camera)
    tx, g = CF_TABLE
    st = P(g)
    for dx in (-.55, .55):
        stool(c, tx + dx * st, g - 50, P(g - 50), "ef8a6b")
    tw = 2.2 * st
    tt = g - .76 * st
    tb = L.layer("table")          # occluder: shots seat the contestants on plate "+notable", then paint layers()["table"]
    box(tb, tx - tw / 2, tt, tw, .06 * st, "f7d77a", 4, 2.5)
    rect(tb, tx - tw / 2 + 10, tt + .06 * st, tw - 20, .12 * st, "f2c36b")                         # apron skirt
    for k in (-1, 1):
        box(tb, tx + k * (tw / 2 - .12 * st) - 8, tt + .06 * st, 16, g - tt - .06 * st, "a8a8b4", 3, 2)
    for dx in (-.55, .55):                                             # empty plates (hot dogs are shot props)
        oval(tb, tx + dx * st, tt - 4, .2 * st, .04 * st, "fffdf6", 2)
    box(tb, tx - 40, tt - 70, 80, 66, "f7d77a", 6, 2)                   # napkin holder
    for k in range(5):
        rect(tb, tx - 32 + k * 14, tt - 88, 10, 24, "fffdf6")
    box(tb, tx + .95 * st, tt - 60, 22, 56, "d9503f", 6, 1.8)          # ketchup + mustard
    box(tb, tx + 1.05 * st, tt - 60, 22, 56, "f2b733", 6, 1.8)


_cg = CF_TABLE[1] - 50
stage("cafeteria",
      marks=mk(F, dict(left=(150, 1250), front_l=(650, 1280), right=(2250, 1250), counter=(500, 1040),
                       judge=(1700, 1230), crowd_l=(760, 1080), crowd_r=(1620, 1060)),
               seats=dict(contest_l=(round(CF_TABLE[0] - .55 * P(CF_TABLE[1])), round(_cg - .46 * P(_cg))),
                          contest_r=(round(CF_TABLE[0] + .55 * P(CF_TABLE[1])), round(_cg - .46 * P(_cg)))),
               seat_floors=dict(contest_l=_cg, contest_r=_cg),
               tops=dict(contest=(round(CF_TABLE[0] - 1.1 * P(CF_TABLE[1])), round(CF_TABLE[0] + 1.1 * P(CF_TABLE[1])),
                                  round(CF_TABLE[1] - .76 * P(CF_TABLE[1])))),
               props=dict(plate_l=(round(CF_TABLE[0] - .55 * P(CF_TABLE[1])), round(CF_TABLE[1] - .76 * P(CF_TABLE[1])) - 4),
                          plate_r=(round(CF_TABLE[0] + .55 * P(CF_TABLE[1])), round(CF_TABLE[1] - .76 * P(CF_TABLE[1])) - 4),
                          napkins=(CF_TABLE[0], round(CF_TABLE[1] - .76 * P(CF_TABLE[1])) - 80)),
               occluders=dict(table="contestants sit on plate 'cafeteria+notable'; paint layers('cafeteria')['table'] over them")),
      walk=dict(floor=ROOM_FLOOR, block=[("counter", 70, 1150, 985, 1005),
                                         ("table_l", round(420 - 1.2 * P(1100)), round(420 + 1.2 * P(1100)), 1055, 1102),
                                         ("table_r", round(1960 - 1.2 * P(1085)), round(1960 + 1.2 * P(1085)), 1040, 1087),
                                         ("contest", round(CF_TABLE[0] - 1.1 * P(CF_TABLE[1])),
                                          round(CF_TABLE[0] + 1.1 * P(CF_TABLE[1])), CF_TABLE[1] - 70, CF_TABLE[1] + 2)]))(
    _cafeteria)


# =================================================================== GYM (limbo)
GY_LIMBO = (1300, 1150, 1.05)           # centre x, floor y, bar height (m) — bar is the "bar" layer


def _gym(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    grad(f, 0, 0, W, SEAM, "f6e3c3", "efd3a6")
    rect(f, 0, wy(1.6), W, SEAM - wy(1.6), "ef8a6b")                  # padded wall band
    for k in range(13):
        box(f, k * 190 + 6, wy(1.55), 178, 1.5 * SW, "f29a7c", 6, 1.5)
    rect(f, 0, 0, W, 80, "e9d2a8")
    for k in range(5):
        high_window(f, 120 + k * 470, 120, 300, 170)
    for k, (t, col) in enumerate((("GO", "2e5e7e"), ("TIGERS", "ef8a6b"), ("TEAM", "9cbf7a"))):
        pennant(f, 725 + k * 170, wy(2.85), 165, t, col)
    wall_clock(f, 505, wy(3.0), 36, "2e5e7e")
    # climbing rope + wall bars (left)
    line(f, ((300, 0), (300, wy(.5))), "c98d5a", 10)
    for k in range(6):
        line(f, ((290, wy(.6) - k * 70), (310, wy(.6) - k * 70 - 20)), "a9714a", 3)
    for k in range(9):
        line(f, ((440, wy(.15 + k * .27)), (700, wy(.15 + k * .27))), "c98d5a", 7)
    for x in (440, 700):
        line(f, ((x, SEAM), (x, wy(2.5))), "a9714a", 9)
    # bleachers (back right) + basketball hoop on the right wall
    asset(BLEACH, f, 1500, SEAM, 1, None, SW)
    asset(HOOP, c, 2300, 1060, -1, None, P(1060))
    # wooden court floor with lines
    grad(c, 0, SEAM, W, H - SEAM, "e9b980", "d9a066")
    floor_lines(c, SEAM, H, "d59a5e", step=120, k=.62, rows=(), w=1.5, a=.6)
    line(c, ((0, 1080), (W, 1080)), "fffdf6", 5)
    I_ = S.I
    c.save(); c.scale(1, .18); c.arc(1200, 1180 / .18, 240, 0, math.tau); c.restore()
    c.set_source_rgb(*I_.C("fffdf6")); c.set_line_width(5); c.stroke()
    line(c, ((1200, 1080), (1200, 1350)), "fffdf6", 4)
    # mats + ball cart
    poly(c, [(60, 1300), (600, 1300), (600, 1318), (60, 1318)], "24506e", 2)                     # one gym mat: side
    poly(c, [(60, 1300), (600, 1300), (565, 1236), (95, 1236)], "2e5e7e", 2)                       # top
    for k in range(1, 3):
        line(c, ((60 + 180 * k - 6 * k, 1300), (95 + 157 * k, 1236)), "24506e", 2)
    bcx, bcg = 2030, 1250
    box(c, bcx - 110, bcg - 150, 220, 110, "8a8a96", 6, 2)
    for k in range(4):
        oval(c, bcx - 75 + k * 50, bcg - 160, 26, 26, "ef8a6b", 2)
        line(c, ((bcx - 100 + k * 50, bcg - 160), (bcx - 50 + k * 50, bcg - 160)), "8a4a3a", 1.5)
    for k in (-1, 1):
        oval(c, bcx + k * 90, bcg - 20, 18, 18, "3a3a44", 2)
        line(c, ((bcx + k * 90, bcg - 40), (bcx + k * 90, bcg - 40)), "8a8a96", 4)
    # limbo stands (static) + bar layer
    lx, lg, hb = GY_LIMBO
    st = P(lg)
    for k in (-1, 1):
        sx = lx + k * 1.1 * st
        box(c, sx - 40, lg - 14, 80, 14, "3a3a44", 4, 2)
        box(c, sx - 8, lg - 1.5 * st, 16, 1.5 * st - 12, "f7d77a", 3, 2)
        for j in range(6):
            line(c, ((sx - 8, lg - (.6 + j * .15) * st), (sx + 8, lg - (.6 + j * .15) * st)), "c8714f", 2)
        box(c, sx - k * 18 - 6, lg - hb * st - 6, 12, 12, "3a3a44", 3, 1.5)     # peg
    bar = L.layer("bar")
    box(bar, lx - 1.15 * st, lg - hb * st - 22, 2.3 * st, 16, "ef8a6b", 8, 2)
    for k in range(6):
        rect(bar, lx - 1.1 * st + k * .4 * st, lg - hb * st - 22, .2 * st, 16, "fff4dc", .9)


stage("gym",
      marks=mk(F, dict(limbo_left=(round(GY_LIMBO[0] - 1.9 * P(GY_LIMBO[1])), GY_LIMBO[1]), limbo=(GY_LIMBO[0], GY_LIMBO[1]),
                       limbo_right=(round(GY_LIMBO[0] + 1.9 * P(GY_LIMBO[1])), GY_LIMBO[1]), center=(1200, 1200),
                       bleachers=(1500, 1050), left=(400, 1150)),
               props=dict(bar=(GY_LIMBO[0], round(GY_LIMBO[1] - GY_LIMBO[2] * P(GY_LIMBO[1])) - 14),
                          bar_end_l=(round(GY_LIMBO[0] - 1.15 * P(GY_LIMBO[1])), round(GY_LIMBO[1] - GY_LIMBO[2] * P(GY_LIMBO[1])) - 14),
                          bar_end_r=(round(GY_LIMBO[0] + 1.15 * P(GY_LIMBO[1])), round(GY_LIMBO[1] - GY_LIMBO[2] * P(GY_LIMBO[1])) - 14)),
               seats=dict(bleach_1=(1350, round(SEAM - .63 * SW)), bleach_2=(1500, round(SEAM - 1.26 * SW))),
               seat_floors=dict(bleach_1=SEAM, bleach_2=SEAM)),
      walk=dict(floor=ROOM_FLOOR,
                block=[("bleachers", 1150, 1850, 985, 1005), ("stand_l", round(GY_LIMBO[0] - 1.1 * P(GY_LIMBO[1])) - 40,
                                                              round(GY_LIMBO[0] - 1.1 * P(GY_LIMBO[1])) + 40, GY_LIMBO[1] - 14, GY_LIMBO[1]),
                       ("stand_r", round(GY_LIMBO[0] + 1.1 * P(GY_LIMBO[1])) - 40, round(GY_LIMBO[0] + 1.1 * P(GY_LIMBO[1])) + 40,
                        GY_LIMBO[1] - 14, GY_LIMBO[1]), ("mats", 60, 630, 1214, 1300), ("ball_cart", 1910, 2150, 1100, 1252),
                       ("hoop", 2250, 2350, 1040, 1065)]))(_gym)


# =================================================================== BOXING CLUB (small ring, front ropes over the cast)
BX = dict(x0=900, x1=2250, back=900, front=1060, lift=.5)   # ring canvas: back/front edge floor y, raised 0.5 m


def _boxing_club(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    s = SW
    rect(f, 0, 0, W, SEAM, "c97a55")                                   # brick wall
    for i, y in enumerate(range(0, SEAM, 34)):
        line(f, ((0, y), (W, y)), "b06a48", 2, .7)
        for x in range(30 * (i % 2), W, 90):
            line(f, ((x, y), (x, y + 34)), "b06a48", 2, .7)
    rect(f, 0, 0, W, 60, "3a3a44")
    for x in (900, 1500, 2150):                                       # hanging lamps (clear of the bag chains)
        line(f, ((x, 0), (x, 150)), "3a3a44", 3)
        poly(f, [(x - 60, 190), (x + 60, 190), (x + 30, 150), (x - 30, 150)], "2e5e7e", 2)
        oval(f, x, 192, 24, 8, "fff3cf", 1.5)
    box(f, 700, 230, 1000, 130, "1b2554", 8, 3)
    label(f, "IRON BELL BOXING CLUB", 1200, 318, 64, "f2b733")
    poster(f, 120, 240, 200, 250, "FIGHT", "d9503f", "NIGHT")
    poster(f, 2080, 240, 200, 250, "TRAIN", "2e5e7e", "HARD")
    # punching bags (left) on chains + speed bag platform
    for k, bx in enumerate((450, 700)):
        line(f, ((bx, 60), (bx, wy(1.9))), "8a8a96", 4)
        box(f, bx - 60, wy(1.9), 120, 1.0 * s, ("d9503f", "3a3a44")[k], 30, 3)
        rect(f, bx - 60, wy(1.9) + .2 * s, 120, 14, "f2b733")
    line(f, ((80, wy(1.3)), (330, wy(1.3))), "8a5a3c", 8)                 # glove hooks under the poster
    for k, col in enumerate(("d9503f", "2e5e7e", "d9503f")):           # boxing gloves hanging by their laces
        gx_ = 120 + k * 90
        line(f, ((gx_, wy(1.3)), (gx_, wy(1.3) + 14)), "fff4dc", 3)
        box(f, gx_ - 26, wy(1.3) + 14, 52, 50, col, 20, 2)
        oval(f, gx_ - 24, wy(1.3) + 44, 10, 14, col, 2)
        box(f, gx_ - 20, wy(1.3) + 62, 40, 22, "fff4dc", 4, 1.5)
    # benches + gloves on the floor (left front)
    grad(c, 0, SEAM, W, H - SEAM, "8a7a6e", "6f6258")
    floor_lines(c, SEAM, H, "7a6a5e", step=160, k=.62, rows=(1060, 1150, 1260), w=1.5, a=.7)
    box(c, 120, 1150 - .45 * P(1150), 520, .06 * P(1150), "c98d5a", 4, 2)
    for x in (160, 600):
        box(c, x - 10, 1150 - .4 * P(1150), 20, .4 * P(1150), "8a5a3c", 3, 2)
    for k, col in enumerate(("d9503f", "2e5e7e")):                     # gloves resting on the bench
        box(c, 230 + k * 90, 1150 - .45 * P(1150) - 44, 58, 42, col, 18, 2)
        box(c, 236 + k * 90, 1150 - .45 * P(1150) - 12, 46, 10, "fff4dc", 3, 1)
    box(c, 690, 1080, 50, 76, "fffdf6", 8, 2)                          # water bottle by the bench
    rect(c, 690, 1080, 50, 18, "2e5e7e")
    # ring: apron (front face), canvas, posts, back + side ropes (mid); FRONT ropes go to near (over the fighters)
    x0, x1, back, front = BX["x0"], BX["x1"], BX["back"], BX["front"]
    lift = BX["lift"] * P(front)
    inset = 90
    canvas = [(x0 + inset, back - lift * .75), (x1 - inset, back - lift * .75), (x1, front - lift), (x0, front - lift)]
    poly(c, [(x0, front - lift), (x1, front - lift), (x1, front), (x0, front)], "2e5e7e", 3)       # apron face
    label(c, "IRON BELL", (x0 + x1) / 2, front - lift * .32, 44, "f2b733")
    poly(c, canvas, "e9e2d6", 3)
    for k in range(1, 4):                                                                       # canvas seams
        u = k / 4
        line(c, ((x0 + inset + (x0 - x0 - inset) * u, back - lift * .75 + (front - lift - back + lift * .75) * u),
                 (x1 - inset + inset * u, back - lift * .75 + (front - lift - back + lift * .75) * u)), "d8cfc0", 1.5)
    posts = dict(bl=(x0 + inset, back - lift * .75), br=(x1 - inset, back - lift * .75), fl=(x0, front - lift),
                 fr=(x1, front - lift))
    ph = 1.3 * P(front)
    for key in ("bl", "br"):
        px, py = posts[key]
        box(c, px - 9, py - ph * .85, 18, ph * .85, "c9d3dc", 4, 2)
    cols = ("d9503f", "fffdf6", "2e5e7e")
    for j, hh in enumerate((.35, .62, .9)):                                                    # back + side ropes
        a, b = posts["bl"], posts["br"]
        line(c, ((a[0], a[1] - ph * .85 * hh), (b[0], b[1] - ph * .85 * hh)), cols[j], 6)
        for (p, q) in ((posts["bl"], posts["fl"]), (posts["br"], posts["fr"])):
            line(c, ((p[0], p[1] - ph * .85 * hh), (q[0], q[1] - ph * hh)), cols[j], 6)
    for k, key in enumerate(("bl", "br")):                                                     # corner pads
        px, py = posts[key]
        box(c, px - 14, py - ph * .85 * .95, 28, ph * .85 * .65, ("d9503f", "2e5e7e")[k], 6, 2)
    for key in ("fl", "fr"):
        px, py = posts[key]
        box(n, px - 11, py - ph, 22, ph, "c9d3dc", 4, 2)
        box(n, px - 16, py - ph * .95, 32, ph * .6, "d9503f" if key == "fl" else "2e5e7e", 6, 2)
    for j, hh in enumerate((.35, .62, .9)):
        a, b = posts["fl"], posts["fr"]
        line(n, ((a[0], a[1] - ph * hh), (b[0], b[1] - ph * hh)), cols[j], 7)
    # steps up to the ring (left side)
    for k in range(3):
        box(c, x0 - 160 + k * 40, front - (k + 1) * lift / 3, 160 - k * 40, lift / 3, "8a5a3c", 3, 2)


_ring_floor = round(BX["front"] - BX["lift"] * P(BX["front"]))
_bx_marks = mk(F, dict(ring_l=(1350, _ring_floor - 50), ring_r=(1850, _ring_floor - 50), ring_c=(1580, _ring_floor - 70),
                       floor_l=(500, 1200), bench_front=(380, 1200), steps=(BX["x0"] - 100, BX["front"])),
               seats=dict(bench_l=(260, round(1150 - .51 * P(1150))), bench_r=(500, round(1150 - .51 * P(1150)))),
               seat_floors=dict(bench_l=1150, bench_r=1150),
               ring=dict(canvas_front=_ring_floor, canvas_back=round(BX["back"] - BX["lift"] * P(BX["front"]) * .75),
                         x0=BX["x0"], x1=BX["x1"]))
# fighters stand on the raised canvas: their size follows the ground depth under them (canvas y + lift), not the canvas y
for _k in ("ring_l", "ring_r", "ring_c"):
    _x, _y = _bx_marks["stand"][_k]
    _bx_marks["hs"][_k] = round(S.HREF * (_y + BX["lift"] * P(BX["front"]) - 350) / (F - 350))
stage("boxing_club", marks=_bx_marks,
      walk=dict(floor=[rc(-50, 2450, SEAM - 15, 1400)],
                block=[("ring", BX["x0"], BX["x1"], BX["back"], BX["front"]), ("bench", 120, 640, 1120, 1152),
                       ("bottle", 690, 740, 1140, 1158)],
                ring=[(BX["x0"] + 100, _bx_marks["ring"]["canvas_back"] + 10), (BX["x1"] - 100, _bx_marks["ring"]["canvas_back"] + 10),
                      (BX["x1"] - 20, _ring_floor - 8), (BX["x0"] + 20, _ring_floor - 8)]))(_boxing_club)


# =================================================================== HALLWAY (lockers + window onto the oak)
HW_Y = 1005                              # locker base = the floor line Ben stands on when slammed
HW_H = round(S.HREF * (HW_Y - 350) / (F - 350))      # Ben height there (lo_moves.lockers h)
HW_X0 = 120                              # first locker left edge
HW_SLAM = round(HW_X0 + 1.74 * HW_H)    # lo_moves.lockers(x=HW_SLAM, y=HW_Y, h=HW_H, d=1) overlays lockers 0-3 exactly
HW_WIN = (1560, 280, 680, 420)


def codex_lockers(c, x0, y, h, n):
    """Lockers drawn exactly like lo_moves.lockers' wall (panel sizes in Ben heights) so the move blends in."""
    for i in range(n):
        u = x0 + .305 * h * i
        box(c, u, y - 1.23 * h, .304 * h, 1.23 * h, "48778c", 2, 1.5)
        box(c, u + .017 * h, y - 1.2 * h, .27 * h, 1.172 * h, "6eabb7", 2, 1.2)
        for j in range(4):
            box(c, u + .064 * h, y - 1.12 * h + .036 * h * j, .17 * h, .013 * h, "34596b", 1, 0.8)
        box(c, u + .036 * h, y - .638 * h, .034 * h, .126 * h, "c3d4de", 2, 1)
        label(c, str(201 + i), u + .152 * h, y - 1.128 * h, 19, "e9f3f6")


def oak_view(c, x, y, w, h, bare):
    """Outside the hallway window: lawn, sky and the big oak (bare = every leaf gone)."""
    c.save(); c.rectangle(x, y, w, h); c.clip()
    grad(c, x, y, w, h, "8fd0f0", "e3f4f6")
    rect(c, x, y + h * .72, w, h * .28, "9cc27e")
    big_oak(c, x + w * .25, y + h * 1.05, .55, bare)
    c.restore()


def big_oak(c, x, g, s=1., bare=False, seed=3):
    """Big school-yard oak; s=1 -> ~9 m crown width at the plate's scale for g≈900."""
    rng = random.Random(seed)
    trunk = "8a5a40"
    poly(c, [(x - 60 * s, g), (x - 38 * s, g - 330 * s), (x + 38 * s, g - 330 * s), (x + 60 * s, g)], trunk, 3)
    branches = [(-1.0, 300), (-.55, 340), (-.2, 260), (.2, 280), (.6, 330), (1.0, 300), (-.35, 200), (.4, 210)]
    def limb(x0, y0, x1, y1, w0, w1):
        a_ = math.atan2(y1 - y0, x1 - x0)
        nx, ny = -math.sin(a_), math.cos(a_)
        poly(c, [(x0 + nx * w0, y0 + ny * w0), (x1 + nx * w1, y1 + ny * w1), (x1 - nx * w1, y1 - ny * w1),
                 (x0 - nx * w0, y0 - ny * w0)], trunk, 2)
    for a, ln in branches:
        ang = -math.pi / 2 + a
        bx0, by0 = x + math.sin(a) * 20 * s, g - 310 * s
        ex, ey = x + math.cos(ang) * ln * s, g - 330 * s + math.sin(ang) * ln * s
        limb(bx0, by0, ex, ey, 16 * s, 6 * s)
        for k in (-1, 1):
            tx_, ty_ = ex + math.cos(ang + k * .5) * 95 * s, ey + math.sin(ang + k * .5) * 95 * s
            limb(ex, ey, tx_, ty_, 6 * s, 2 * s)
            limb(tx_, ty_, tx_ + math.cos(ang - k * .3) * 45 * s, ty_ + math.sin(ang - k * .3) * 45 * s, 2.2 * s, 1 * s)
    if bare:
        return
    for _ in range(26):
        a = rng.uniform(0, math.tau)
        r = rng.uniform(.3, 1.0)
        oval(c, x + math.cos(a) * 380 * s * r, g - 560 * s + math.sin(a) * 190 * s * r, rng.uniform(90, 140) * s,
             rng.uniform(70, 110) * s, rng.choice(("6a9a4c", "7aa35c", "86b066", "5f8a45")), 2.5)
    for _ in range(14):
        oval(c, x + rng.uniform(-360, 360) * s, g - rng.uniform(450, 700) * s, 14 * s, 9 * s, "a9cc80", 1, .8, out=False)


def _hallway(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    bare = o.get("variant") == "bare"
    school_wall(f, "fbe7c8", "f6d8ae", "e9a07a")
    codex_lockers(f, HW_X0, HW_Y, HW_H, 8)
    # classroom door + bulletin board + trophy case
    house_door(f, 1290, SEAM, SW, "2e5e7e", glass=True)
    # window onto the oak
    x, y, w, h = HW_WIN
    box(f, x - 18, y - 18, w + 36, h + 36, "fff9ee", 5, 3)
    oak_view(f, x, y, w, h, bare)
    line(f, ((x + w / 2, y), (x + w / 2, y + h)), "fff9ee", 10)
    line(f, ((x, y + h * .5), (x + w, y + h * .5)), "fff9ee", 8)
    box(f, x - 30, y + h + 10, w + 60, 20, "f3e2c6", 4, 2)
    box(f, 1650, wy(1.05), 520, 1.05 * SW, "c98d5a", 6, 2.5)           # trophy cabinet under the window (on the floor)
    box(f, 1670, wy(1.0), 480, .86 * SW, "e3f1f4", 4, 2)               # glass front
    box(f, 1670, wy(.58) + 10, 480, 10, "a9714a", 2, 1.5)              # shelf
    for k in range(5):
        cx_ = 1720 + k * 100
        sc = .8 + .2 * (k % 2)
        for side in (-1, 1):                                          # handles
            oval(f, cx_ + side * 22 * sc, wy(.78), 9 * sc, 12 * sc, "e0a020", 3 * sc, out=True, a=1.)
        poly(f, [(cx_ - 22 * sc, wy(.88)), (cx_ + 22 * sc, wy(.88)), (cx_ + 12 * sc, wy(.68)), (cx_ - 12 * sc, wy(.68))],
             "f2b733", 1.5)
        line(f, ((cx_, wy(.68)), (cx_, wy(.58))), "e0a020", 5)
        box(f, cx_ - 16, wy(.58), 32, 12, "8a5a3c", 2, 1.2)
    box(f, 1650, wy(1.05), 520, 40, "a9714a", 4, 2)
    for k, (t, col, sub) in enumerate((("READ", "ef8a6b", None), ("SCIENCE", "2e5e7e", "FAIR"), ("BE KIND", "9cbf7a", None))):
        poster(f, 1060 + k * 165, wy(2.95), 150, 130, t, col, sub)
    wall_clock(f, 2320, wy(2.4), 36)
    bunting_letters(f, 150, wy(4.15), 1450, wy(4.15), "GO TIGERS GO", 25)
    # floor: speckled lino + shine
    tiles_floor(c, SEAM, "efe0c6", "dcc6a2", tw=160)


_hw = mk(F, dict(locker_slam=(HW_SLAM, HW_Y), lockers=(600, 1060), door=(1290, 1010), window=(1900, 1060),
                 center=(1200, 1180), left=(300, 1150), right=(2150, 1150), tank_push=(HW_SLAM + round(.431 * HW_H), HW_Y)),
         window=HW_WIN, lockers_x0=HW_X0, lockers_h=HW_H, lockers_n=8)
stage("hallway", marks=_hw,
      walk=dict(floor=ROOM_FLOOR, block=[("trophy", 1650, 2170, 985, 1005)]))(_hallway)


# =================================================================== OAK (school yard exterior: full / bare)
OK_TREE = (1300, 930)


def _oak(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    bare = o.get("variant") == "bare"
    sky(sk, 0, 0, W, 900, "day", seed=91)
    rng = random.Random(4)
    house_row(f, 760, rng, hmin=140, hmax=190)
    base = 900
    s = P(base)
    for x in range(620, 2450, 26):
        line(f, ((x, 760), (x + 26, 860)), "b9c2cc", 1.5, .8)
        line(f, ((x + 26, 760), (x, 860)), "b9c2cc", 1.5, .8)
    line(f, ((600, 760), (2450, 760)), "9aa4b0", 4)
    for x in range(640, 2450, 300):
        line(f, ((x, 860), (x, 750)), "9aa4b0", 6)
    lawn(c, 860, "b6d77a", "8cbf5c", seed=21, tufts=40)
    # school wing (left, drawn on the ground layer so the lawn never covers its base) + side door
    box(c, -40, base - 6.6 * s, 640, 6.6 * s, "d98a63", 3, 3)
    for y in range(int(base - 6.6 * s) + 18, base, 18):
        line(c, ((-40, y), (600, y)), "c97a55", 1.2, .5)
    for k in range(2):
        ext_window(c, 60 + k * 270, base - 5.8 * s, 1.3 * s, 1.4 * s)
    ext_window(c, 60, base - 2.6 * s, 1.3 * s, 1.0 * s)
    house_door(c, 470, base, s, "2e5e7e")                             # side door the kids run out of
    poly(c, [(380, 902), (560, 902), (980, 1350), (520, 1350)], "e9dccb", 2)       # path from the school door
    ox, og = OK_TREE
    tr = L.layer("tree")                                              # oak = layer: lo_fx.oak animates it on "oak+notree"
    big_oak(tr, ox, og, 1.35, bare)
    lv = L.layer("leaves")                                            # fallen leaf piles (layer over the tree; keep with +notree)
    if bare:                                                          # the fallen leaves lie in piles under the oak
        for k in range(60):
            a = rng.uniform(0, math.pi)
            r = rng.uniform(80, 520)
            lx_, ly_ = ox + math.cos(a) * r * 1.4, og + 10 + math.sin(a) * r * .18
            rot = rng.uniform(-1, 1)
            lv.save(); lv.translate(lx_, ly_); lv.rotate(rot)
            col = rng.choice(("7aa35c", "86b066", "a9cc80", "d9b44a", "c98d3a"))
            poly(lv, [(-16, 0), (-6, -7), (8, -6), (17, 0), (8, 6), (-6, 7)], col, 1.2)        # leaf shape + midrib
            line(lv, ((-14, 0), (15, 0)), dk(col, .25), 1.2)
            lv.restore()
    asset(BENCH, c, 1800, 1000, -1, None, P(1000))
    asset(BUSH, c, 2250, 1040, 1, None, P(1040) * .9)


stage("oak",
      marks=mk(1150, dict(under_tree=(OK_TREE[0] + 200, 1000), center=(1200, 1180), path=(650, 1100), school_door=(470, 905), left=(350, 1180),
                          right=(2050, 1150), bench_front=(1800, 1060)),
               seats=dict(bench_l=(round(1800 - .45 * P(1000)), round(1000 - .46 * P(1000))),
                          bench_r=(round(1800 + .45 * P(1000)), round(1000 - .46 * P(1000)))),
               seat_floors=dict(bench_l=1000, bench_r=1000),
               props=dict(crown=(OK_TREE[0], OK_TREE[1] - 756), crown_rx=560, crown_ry=300, school_door=(470, 902),
                          oak_base=OK_TREE), oak_scale=1.35),
      walk=dict(floor=[rc(-50, 2450, 880, 1400)],
                block=[("trunk", OK_TREE[0] - 85, OK_TREE[0] + 85, OK_TREE[1] - 20, OK_TREE[1] + 4),
                       ("bench", round(1800 - .95 * P(1000)), round(1800 + .95 * P(1000)), 970, 1004),
                       ("bush", 2050, 2400, 1000, 1045)]))(_oak)


# =================================================================== EGG RACE (flashback: school field lanes)
ER_LANES = (1000, 1090, 1190, 1300)     # lane centre floor y (side-on race, kids run left -> right)
ER_START, ER_FINISH = 220, 2120


def _egg_race(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    sky(sk, 0, 0, W, 900, "day", seed=101)
    rng = random.Random(10)
    for k in range(12):
        tree_round(f, -40 + k * 220 + rng.uniform(-30, 30), 866, rng.uniform(.55, .7), k)
    # sports-day gazebo + prize table + bunting (back)
    gx, gg = 700, 900
    gs = P(gg)
    for k in (-1, 1):
        line(f, ((gx + k * 1.4 * gs, gg), (gx + k * 1.4 * gs, gg - 2.2 * gs)), "fffdf6", 7)
    poly(f, [(gx - 1.6 * gs, gg - 2.2 * gs), (gx + 1.6 * gs, gg - 2.2 * gs), (gx, gg - 3.0 * gs)], "ef8a6b", 2.5)
    for k in range(8):
        poly(f, [(gx - 1.6 * gs + k * .4 * gs, gg - 2.2 * gs), (gx - 1.4 * gs + k * .4 * gs, gg - 2.2 * gs),
                 (gx - 1.5 * gs + k * .4 * gs, gg - 2.05 * gs)], ("ef8a6b", "fff4dc")[k % 2], 1.5)
    tt = cloth_table(f, gx, gg, 2.0 * gs, .74 * gs, "fff4dc", "8fd0f0")
    for k, col in enumerate(("f2b733", "c9d3dc", "c8714f")):                 # cups (gold, silver, bronze)
        cx_ = gx - .6 * gs + k * .6 * gs
        poly(f, [(cx_ - 16, tt - 50), (cx_ + 16, tt - 50), (cx_ + 8, tt - 16), (cx_ - 8, tt - 16)], col, 1.5)
        box(f, cx_ - 14, tt - 16, 28, 14, "8a5a3c", 2, 1.2)
    bs = P(865)                                                       # "SPORTS DAY" banner on two poles (back)
    for x in (1150, 1850):
        line(f, ((x, 865), (x, 865 - 2.6 * bs)), "fffdf6", 7)
    box(f, 1150, 865 - 2.5 * bs, 700, .75 * bs, "2e5e7e", 6, 2.5)
    label(f, "SPORTS DAY", 1500, 865 - 2.5 * bs + .52 * bs, 64, "f7d77a")
    bunting_letters(f, gx + 1.4 * gs, gg - 2.2 * gs, 1150, 865 - 2.6 * bs, "     ", 25)   # gazebo pole -> banner pole
    lawn(c, 860, "b8dc7a", "86c05a", seed=31, tufts=30)
    # lanes: white chalk lines between the lane centres, start + finish lines, finish tape posts
    edges = [ER_LANES[0] - 45] + [(a + b) / 2 for a, b in zip(ER_LANES, ER_LANES[1:])] + [ER_LANES[-1] + 55]
    for y in edges:
        line(c, ((-20, y), (W + 20, y)), "fffdf6", 5, .9)
    for xx in (ER_START, ER_FINISH):
        line(c, ((xx + (edges[0] - 1350) * .05, edges[0]), (xx, edges[-1])), "fffdf6", 9)
    for k, y in enumerate(ER_LANES):
        label(c, str(k + 1), ER_START - 70, y + 14, 34, "fffdf6")
    fg = edges[0] - 12                                                # FINISH sign on two posts behind lane 1
    fs = P(fg)
    for x in (ER_FINISH - 150, ER_FINISH + 150):
        line(c, ((x, fg), (x, fg - 1.9 * fs)), "f7d77a", 8)
    box(c, ER_FINISH - 175, fg - 1.95 * fs, 350, .5 * fs, "d9503f", 6, 2.5)
    label(c, "FINISH", ER_FINISH, fg - 1.95 * fs + .36 * fs, 46, "fff4dc")
    for k in range(8):                                                # checkered strip along the finish line
        y0_ = edges[0] + k * (edges[-1] - edges[0]) / 8
        rect(c, ER_FINISH + 8, y0_, 18, (edges[-1] - edges[0]) / 16, "3a3a44", .8)
    for k in range(5):                                                # cones at the start
        x = ER_START - 140
        poly(c, [(x - 16, edges[k] + 6), (x + 16, edges[k] + 6), (x, edges[k] - 34)], "ef8a6b", 1.5)


stage("egg_race",
      marks=mk(1150, {**{f"lane{k + 1}_start": (ER_START - 40, y) for k, y in enumerate(ER_LANES)},
                      **{f"lane{k + 1}_finish": (ER_FINISH + 60, y) for k, y in enumerate(ER_LANES)},
                      "table": (700, 960)},
               props=dict(finish_x=(ER_FINISH, ER_LANES[0]), start_x=(ER_START, ER_LANES[0])),
               lanes=ER_LANES, start_x=ER_START, finish_x=ER_FINISH),
      walk=dict(floor=[rc(-50, 2450, 900, 1400)], block=[]))(_egg_race)


# =================================================================== MUSICAL CHAIRS (flashback: party room)
MC_CHAIRS = (780, 1000, 1220, 1440, 1660)    # chair centres, alternating facing, floor y 1150
MC_G = 1150


def _musical_chairs(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    grad(f, 0, 0, W, SEAM, "e5dcf2", "d7c8ea")                        # lilac party room (a friend's house)
    for x in range(0, W, 120):
        rect(f, x, 0, 40, SEAM, "efe7f8", .5)
    rect(f, 0, wy(.9), W, SEAM - wy(.9), "c7b2e0")
    box(f, -8, wy(.9) - 8, W + 16, 14, "fff4dc", 2, 2)
    ceiling(f, wy(2.7), "f2ecfa", "e3d8f0")
    S.wall_frame(f, 1790, wy(1.85), 150, 120, "family", 3)
    ext_window(f, 260, wy(2.3), 300, 260)
    bunting_letters(f, 700, wy(2.5), 1900, wy(2.5), "PARTY TIME", 40)
    string_lights(f, 0, wy(2.85), W, wy(2.85), 40, 22)
    balloon(f, 560, wy(1.6), "f4a3b4", (490, wy(.6)))                  # tied to the side table
    for k, (bx, col) in enumerate(((2000, "8fd0f0"), (2090, "f7d77a"))):
        balloon(f, bx, wy(1.75) - k * 40, col, (2040, wy(.88)))       # tied to the sofa back
    # sofa pushed to the wall, side table with a boombox
    asset(SOFA, f, 2050, SEAM, 1, dict(view="3/4"), SW * .95)
    box(f, 200, wy(.6), 300, 14, "c98d5a", 3, 2)
    for x in (220, 480):
        box(f, x - 6, wy(.6), 12, .6 * SW, "a9714a", 2, 1.5)
    box(f, 285, wy(.6) - 56, 130, 56, "3a3a44", 10, 2.5)              # boombox ~0.6 m
    for k in (-1, 1):
        oval(f, 350 + k * 38, wy(.6) - 28, 19, 19, "6b6f80", 2)
        oval(f, 350 + k * 38, wy(.6) - 28, 7, 7, "2c2f45", 1.5)
    line(f, ((298, wy(.6) - 56), (322, wy(.6) - 80), (378, wy(.6) - 80), (402, wy(.6) - 56)), "3a3a44", 5)
    grad(c, 0, SEAM, W, H - SEAM, "dcae80", "c4946c")
    floor_lines(c, SEAM, H, "b88760", step=150, k=.62, rows=(1040, 1100, 1180, 1280))
    oval(c, 1220, 1200, 760, 90, "f4a3b4", 2.5)                       # round rug under the chairs
    oval(c, 1220, 1200, 680, 70, "f7c3cf", 2)
    st = P(MC_G)
    for k, x in enumerate(MC_CHAIRS):
        asset(CHAIR, c, x, MC_G, 1 if k % 2 == 0 else -1, None, st)
    for k in range(6):                                                # confetti on the floor
        oval(c, 300 + k * 330, 1300 - (k % 3) * 30, 7, 4, ("ef8a6b", "f7d77a", "9cbf7a")[k % 3], 1, out=False)


stage("musical_chairs",
      marks=mk(F, dict(circle_back=(1220, 1080), circle_front=(1220, 1290), left=(450, 1200), right=(1950, 1200)),
               seats={f"chair{k}": (round(x + (1 if k % 2 == 0 else -1) * .032 * P(MC_G)), round(MC_G - .45 * P(MC_G)))
                      for k, x in enumerate(MC_CHAIRS)},
               seat_floors={f"chair{k}": MC_G for k in range(len(MC_CHAIRS))},
               props=dict(boombox=(350, round(wy(.6)) - 28))),
      walk=dict(floor=ROOM_FLOOR, block=[("chairs", MC_CHAIRS[0] - 80, MC_CHAIRS[-1] + 80, MC_G - 50, MC_G + 4),
                                         ("sofa", 1700, 2400, 985, 1005), ("side_table", 200, 500, 985, 1005)]))(
    _musical_chairs)
