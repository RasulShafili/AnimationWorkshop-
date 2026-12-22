"""loser town sets: bus_stop (school bus layer, under the sidewalk), school_front, park (day/night/sunrise), lake
(day/dusk/night), main_street (wedding outside the bakery, cake layer), shop_window (TV promo screen), news_desk,
bingo_hall. Registered into lo_sets."""
import math
import random

import lo_sets as S
from lo_sets import (F, SEAM, W, H, PPM, CREAM, INK, box, rect, poly, oval, line, grad, halo, label, shadow, asset, lt, dk,
                     floor_lines, wall_frame, wall_clock, plant, poster, sky, tree_round, house_row, hedge, string_lights,
                     crowd, mk, rc, ROOM_FLOOR, stage)
from lo_sets_home import (ds, P, lawn, wood_fence, picket_fence, ext_window, house_door, cabinets, tiles_floor, ceiling,
                          wy, cake as _cake_tiers, bunting_letters)
from longform25.assetlib.street import (bus_stop as SHELTER, bench as BENCH, lamp_post as LPOST, trash_bin as TBIN,
                                        shop_front as SHOP)
from longform25.assetlib.vehicles import school_bus as SBUS
from longform25.assetlib.nature import tree as TREE, bush as BUSH, flowers as FLOWERS

NAMES = ["bus_stop", "bus_stop+nobus", "school_front", "park", "park:night", "park:sunrise", "lake", "lake:dusk",
         "lake:night", "main_street", "shop_window:dusk", "news_desk", "bingo_hall"]


def road(c, y0, y1, col="8b8a96", lane=True):
    grad(c, 0, y0, W, y1 - y0, lt(col, .05), col)
    if lane:
        ym = (y0 + y1) / 2
        for x in range(-40, W, 220):
            box(c, x, ym - 5, 120, 10, "f7e9b0", 3, 1)


def sidewalk(c, y0, y1, col="e9dccb", step=170):
    grad(c, 0, y0, W, y1 - y0, col, dk(col, .06))
    for y in range(int(y0) + 40, int(y1), 70):
        line(c, ((0, y), (W, y)), dk(col, .1), 1.5, .6)
    for x in range(-600, 3000, step):
        line(c, ((1200 + (x - 1200) * .7, y0), (x, y1)), dk(col, .1), 1.5, .6)


def kerb(c, y, col="d6cbbb"):
    box(c, -10, y - 8, W + 20, 16, col, 2, 2)


def brick_wall(c, x0, x1, base, top, col="d98a63"):
    box(c, x0, top, x1 - x0, base - top, col, 3, 2.5)
    for i, y in enumerate(range(int(top) + 22, int(base), 22)):
        line(c, ((x0, y), (x1, y)), dk(col, .14), 1.5, .8)
        off = 30 * (i % 2)
        for x in range(int(x0) + off, int(x1), 60):
            line(c, ((x, y - 22), (x, y)), dk(col, .14), 1.5, .8)
    box(c, x0 - 8, top - 14, x1 - x0 + 16, 18, "e9dccb", 3, 2)


def park_lamp(c, x, g, s, on=False):
    """Park lantern post 3.2 m, base (x, g). Returns the lantern centre."""
    box(c, x - .09 * s, g - .25 * s, .18 * s, .25 * s, "3d4a5a", 4, 2)
    box(c, x - .035 * s, g - 3.0 * s, .07 * s, 2.8 * s, "4a5a6c", 3, 2)
    ly = g - 3.0 * s
    poly(c, [(x - .16 * s, ly), (x + .16 * s, ly), (x + .12 * s, ly - .38 * s), (x - .12 * s, ly - .38 * s)],
         "fff3cf" if on else "e9eef2", 2)
    poly(c, [(x - .2 * s, ly - .38 * s), (x + .2 * s, ly - .38 * s), (x, ly - .55 * s)], "3d4a5a", 2)
    box(c, x - .19 * s, ly - 4, .38 * s, 10, "3d4a5a", 3, 1.5)
    return x, ly - .19 * s


# =================================================================== BUS STOP (school bus is a layer UNDER the sidewalk)
BS_BUS = (2700, 955)                    # anchor (middle of near ground line), facing left -> front at x≈1514
BS_WALL = (1520, 2380, 1000)            # low garden wall x0, x1, base (cat sits on top)


def _bus_stop(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    sky(sk, 0, 0, W, 800, "day", seed=41)
    rng = random.Random(4)
    house_row(f, 690, rng, hmin=200, hmax=280)
    for x, sd in ((300, 1), (1100, 2), (1900, 3)):
        asset(TREE, f, x, 700, 1, None, P(700) * .9)
    sidewalk(f, 690, 740, "e9dccb")
    kerb(f, 742)
    road(f, 742, 985)
    kerb(f, 988)
    sidewalk(c, 990, H)
    # the school bus (layer, under the sidewalk props)
    bus = L.layer("bus", under=True)
    asset(SBUS, bus, BS_BUS[0], BS_BUS[1], -1, dict(stop_arm=0), P(BS_BUS[1]))
    # bus shelter (seat .46 m) + bin + lamp post
    s = P(1010)
    asset(SHELTER, c, 700, 1010, 1, None, s)
    asset(TBIN, c, 1230, 1015, 1, None, P(1015))
    asset(LPOST, c, 1400, 1000, -1, None, P(1000))
    # low brick garden wall with a hedge behind it (the neighbour's cat sits on top — drawn by the shot)
    x0, x1, base = BS_WALL
    hedge(c, x0 + 10, x1 - 10, base - .7 * P(base) + 4, .55 * P(base), "7aa35c", 6)
    brick_wall(c, x0, x1, base, base - .7 * P(base), "d98a63")
    for x in (x0 + 140, x1 - 200):
        asset(FLOWERS, c, x, base - .7 * P(base) - 10, 1, None, P(base) * .5)
    # near: sidewalk planter bottom-left corner
    box(n, -40, 1240, 260, 120, "c8714f", 10, 2.5)
    for k in range(5):
        oval(n, 10 + k * 45, 1240, 36, 30, ("7aa35c", "9cbf7a")[k % 2], 2)


_bs = P(1010)
stage("bus_stop",
      marks=mk(1100, dict(shelter=(700, 1060), stop_sign=(1000, 1060), wall=(1800, 1080), center=(1250, 1150),
                          left=(250, 1160), right=(2150, 1150), curb=(1390, 1005)),
               seats=dict(shelter_l=(round(700 - .9 * _bs), round(1010 - .46 * _bs)),
                          shelter_r=(round(700 + .2 * _bs), round(1010 - .46 * _bs))),
               seat_floors=dict(shelter_l=1010, shelter_r=1010),
               tops=dict(wall=(BS_WALL[0], BS_WALL[1], round(BS_WALL[2] - .7 * P(BS_WALL[2])) - 14)),
               props=dict(cat=(1950, round(BS_WALL[2] - .7 * P(BS_WALL[2])) - 14), bus=BS_BUS,
                          bus_front=(round(BS_BUS[0] - 6 * P(BS_BUS[1])), BS_BUS[1]),
                          bus_door=(round(BS_BUS[0] - 3.15 * P(BS_BUS[1])), BS_BUS[1]))),
      walk=dict(floor=[rc(-50, 2450, 1000, 1400)],
                block=[("shelter", 290, 1110, 985, 1012), ("wall", BS_WALL[0], BS_WALL[1], 985, 1002), ("bin", 1180, 1280, 990, 1018),
                       ("planter", -40, 220, 1240, 1360)]))(_bus_stop)


# =================================================================== SCHOOL FRONT
def _school_front(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    sky(sk, 0, 0, W, 900, "day", seed=51)
    base = 800
    s = P(base)
    for x, sd in ((40, 1), (2360, 2)):
        asset(TREE, f, x, 806, 1, None, P(806) * 1.1)
    # two-storey brick school (6.6 m), cream bands, entrance bay with a canopy
    x0, x1 = 200, 2200
    top = base - 6.6 * s
    box(f, x0, top, x1 - x0, base - top, "d98a63", 4, 3)
    for y in range(int(top) + 18, base, 18):
        line(f, ((x0, y), (x1, y)), "c97a55", 1.2, .5)
    box(f, x0 - 10, base - 3.3 * s - 10, x1 - x0 + 20, 18, CREAM, 3, 2)
    for wy_ in (base - 6.0 * s, base - 2.75 * s):
        for k in range(8):
            wx = x0 + 60 + k * 250 + (150 if k >= 4 else 0)
            if k in (3, 4) or wx > x1 - 150:
                continue
            ext_window(f, wx, wy_, 1.1 * s, 1.5 * s)
    ex = 1200
    box(f, ex - 330, top - 40, 660, base - top + 40, "e9a07a", 4, 3)
    for k in (-1, 1):
        box(f, ex + k * .62 * s - .6 * s, base - 2.4 * s, 1.2 * s, 2.4 * s, "2e5e7e", 4, 2.5)         # double doors 2.4 m
        box(f, ex + k * .62 * s - .45 * s, base - 2.2 * s, .9 * s, 1.0 * s, "cfeaf5", 3, 2)
        line(f, ((ex + k * .1 * s, base - 1.25 * s), (ex + k * .25 * s, base - 1.25 * s)), "c9d3dc", 5)
    box(f, ex - 360, base - 3.0 * s, 720, .3 * s, CREAM, 6, 3)                                       # canopy
    for k in (-1, 1):
        box(f, ex + k * 330 - 12, base - 2.7 * s, 24, 2.7 * s, CREAM, 4, 2)
    ext_window(f, ex - .9 * s, base - 6.0 * s, 1.8 * s, 1.5 * s)
    wall_clock(f, ex, base - 3.95 * s, 46)
    for k in range(3):
        box(f, ex - 380 - k * 30, base - (3 - k) * .15 * s, 760 + k * 60, .15 * s, "e9dccb", 3, 2)
    for x in (360, 800, 1620, 2050):
        asset(BUSH, f, x, base + 6, 1, None, s * .75)
    lawn(c, base, "b6d77a", "8cbf5c", seed=11, tufts=30)
    poly(c, [(ex - 400, base), (ex + 400, base), (ex + 520, 990), (ex - 520, 990)], "e9dccb", 2)
    # monument sign on the right lawn + bike rack on the left lawn
    mx, mg = 1990, 930
    ms = P(mg)
    box(c, mx - 1.6 * ms, mg - .9 * ms, 3.2 * ms, .9 * ms, "c8714f", 6, 3)
    box(c, mx - 1.45 * ms, mg - .8 * ms, 2.9 * ms, .55 * ms, "2e5e7e", 4, 2)
    label(c, "MAPLE GROVE", mx, mg - .58 * ms, 40, "fff4dc")
    label(c, "SCHOOL", mx, mg - .36 * ms, 30, "f7d77a")
    asset(FLOWERS, c, mx - 1.0 * ms, mg + 10, 1, None, ms * .45)
    asset(FLOWERS, c, mx + 1.0 * ms, mg + 10, -1, None, ms * .45)
    bx, bg = 250, 930
    bs = P(bg)
    for k in range(4):
        c.save(); c.set_line_width(7); c.set_source_rgb(*S.I.C("8f9aa8"))
        c.move_to(bx + k * .55 * bs, bg); c.line_to(bx + k * .55 * bs, bg - .55 * bs)
        c.arc(bx + k * .55 * bs + .2 * bs, bg - .55 * bs, .2 * bs, math.pi, 0)
        c.line_to(bx + k * .55 * bs + .4 * bs, bg); c.stroke(); c.restore()
    sidewalk(c, 990, 1350, "e9dccb")
    kerb(c, 990)
    for x in (110, 2290):
        asset(LPOST, c, x, 1080, 1 if x < 1200 else -1, None, P(1080))


stage("school_front",
      marks=mk(1100, dict(door=(1200, 810), steps=(1200, 860), plaza=(1200, 1100), left=(500, 1150), right=(1900, 1150),
                          bus_drop=(1200, 1260)),
               props=dict(sign=(1990, 880))),
      walk=dict(floor=[rc(-50, 2450, 810, 1400)],
                block=[("sign", 1680, 2300, 900, 932), ("bike_rack", 230, 700, 905, 932),
                       ("lamp_l", 80, 140, 1060, 1085), ("lamp_r", 2260, 2320, 1060, 1085)]))(
    _school_front)


# =================================================================== PARK (lawn, frisbee + dog) — day / night / sunrise
def path_band(c, pts_top, pts_bot, col="ecd9b8"):
    poly(c, pts_top + pts_bot[::-1], col, 2)


def _park(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod = L.tod
    sky(sk, 0, 0, W, 820, "day", seed=61)
    L.sky_fn = lambda c_, t_: sky(c_, 0, 0, W, 820, t_, seed=61,
                                  sun=(1700, 690, 60) if t_ == "sunrise" else (1450, 130, 40))
    rng = random.Random(6)
    # distant hills + tree line + playground
    poly(f, [(-50, 760), (300, 640), (700, 700), (1100, 620), (1600, 690), (2000, 630), (2450, 700), (2450, 800),
             (-50, 800)], "9cc27e", 2)
    for k in range(16):
        tree_round(f, -60 + k * 165 + rng.uniform(-30, 30), 790, rng.uniform(.45, .6), k, cols=("7aa35c", "8fb86a", "6a9450"))
    lawn(c, 780, "b8dc7a", "86c05a", seed=12, tufts=70)
    # swing set in the distance
    sx, sg = 1700, 830
    ss = P(sg)
    for k in (-1, 1):
        line(c, ((sx + k * 1.2 * ss, sg), (sx + k * .9 * ss, sg - 2.2 * ss)), "ef8a6b", 7)
        line(c, ((sx + k * 1.2 * ss + k * .5 * ss, sg), (sx + k * .9 * ss, sg - 2.2 * ss)), "ef8a6b", 7)
    line(c, ((sx - .95 * ss, sg - 2.2 * ss), (sx + .95 * ss, sg - 2.2 * ss)), "c8714f", 9)
    for k in (-1, 1):
        line(c, ((sx + k * .4 * ss - 18, sg - 2.2 * ss), (sx + k * .4 * ss - 18, sg - .5 * ss)), "8a8a96", 2)
        line(c, ((sx + k * .4 * ss + 18, sg - 2.2 * ss), (sx + k * .4 * ss + 18, sg - .5 * ss)), "8a8a96", 2)
        box(c, sx + k * .4 * ss - 26, sg - .5 * ss, 52, 10, "f7d77a", 2, 1.5)
    # curving footpath across the lawn
    path_band(c, [(-50, 1010), (500, 960), (1100, 930), (1700, 900), (2450, 880)],
              [(-50, 1100), (500, 1045), (1100, 1010), (1700, 975), (2450, 950)])
    # big tree left, bench + bin by the path, lamp posts, flower bed, picnic blanket
    asset(TREE, c, 330, 948, 1, None, P(948))
    asset(BENCH, c, 1050, 960, 1, None, P(960))
    asset(TBIN, c, 1300, 950, 1, None, P(950))
    for x, g in ((780, 990), (2050, 915)):
        lx, ly = park_lamp(c, x, g, P(g), tod == "night")
        if tod == "night":
            L.light("mid", lx, ly, 200, "ffd98a", .9)
            L.light("mid", lx, g + 20, 260, "ffd98a", .35)
    asset(FLOWERS, c, 1520, 1075, 1, None, P(1075))
    poly(c, [(1820, 1180), (2160, 1160), (2230, 1250), (1860, 1275)], "ef8a6b", 2)                 # picnic blanket
    for k in range(4):
        line(c, ((1840 + k * 90, 1180 - k * 5), (1880 + k * 90, 1270 - k * 6)), "fff4dc", 4, .8)
    box(c, 2040, 1170, 90, 56, "c98d5a", 8, 2)                                                    # basket
    # near: grass tufts + flowers bottom corners
    asset(FLOWERS, n, 90, 1370, 1, None, PPM * 1.2)


stage("park",
      marks=mk(1150, dict(center=(1200, 1150), throw=(1000, 1180), dog=(1500, 1170), left=(450, 1150), right=(1950, 1120),
                          path=(1300, 990), bench_front=(1050, 1010)),
               seats=dict(bench_l=(round(1050 - .45 * P(960)), round(960 - .46 * P(960))),
                          bench_r=(round(1050 + .45 * P(960)), round(960 - .46 * P(960)))),
               seat_floors=dict(bench_l=960, bench_r=960),
               props=dict(sky_exit=(1000, -40), blanket=(2020, 1215))),
      walk=dict(floor=[rc(-50, 2450, 820, 1400)],
                block=[("tree", 250, 410, 960, 1005), ("bench", 810, 1290, 930, 965), ("bin", 1260, 1340, 925, 955),
                       ("blanket", 1820, 2230, 1160, 1275)]))(_park)


# =================================================================== LAKE (Granny Pim's bench) — day / dusk / night
LK_BENCH = (980, 1070)


def _lake(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod = L.tod
    hz = 640                                                          # horizon (open water in the middle)
    sky(sk, 0, 0, W, hz + 10, "day", seed=71)
    L.sky_fn = lambda c_, t_: sky(c_, 0, 0, W, hz + 10, t_, seed=71,
                                  sun=(1500, hz - 40, 70) if t_ in ("dusk", "sunrise") else (1950, 150, 44))
    rng = random.Random(7)
    # far shores at both sides only — the middle stays open water to the horizon (the pebble skips over it)
    poly(f, [(-50, hz), (-50, hz - 90), (200, hz - 140), (450, hz - 100), (650, hz - 30), (760, hz)], "86ad6e", 2)
    poly(f, [(1820, hz), (1950, hz - 60), (2150, hz - 130), (2450, hz - 110), (2450, hz)], "86ad6e", 2)
    for k in range(7):
        tree_round(f, 20 + k * 100, hz - 10 - (k % 3) * 20, .32, k, cols=("6f9a5c", "7aa35c", "5f8a4e"))
    for k in range(6):
        tree_round(f, 1930 + k * 90, hz - 20 - (k % 2) * 25, .3, 10 + k, cols=("6f9a5c", "7aa35c", "5f8a4e"))
    wt, wb = "7cc7e6", "4aa6d1"
    grad(f, 0, hz, W, 960 - hz, wt, wb)
    for k in range(40):                                               # water glints
        y = hz + 12 + (k * 37 % 300)
        x = rng.uniform(0, W)
        line(f, ((x, y), (x + rng.uniform(30, 90) * (y - hz) / 300 + 10, y)), lt(wt, .5), 2.5, .7)
    def glints(L_):                                                   # sun / moon path on the water (after the grade)
        fc = L_.ctx["far"]
        cx_, col, a = (1500, "ffd99a", .85) if L_.tod in ("dusk", "sunrise") else (1950, "fff3cf", .6)
        for k in range(12):
            y = hz + 10 + k * 24
            line(fc, ((cx_ - 30 - k * 6, y), (cx_ + 30 + k * 6, y)), col, 5 if a > .7 else 3, a)
    if tod != "day":
        L.post.append(glints)
    # wooden dock + moored rowboat (left)
    dx, dy = 120, 962
    for k in range(3):                                                # posts in the water (behind the deck)
        box(f, dx + 90 + k * 120, dy - 150, 16, 70, "8a5a3c", 3, 2)
    poly(f, [(dx, dy), (dx + 540, dy), (dx + 420, dy - 150), (dx + 70, dy - 150)], "c98d5a", 2.5)
    for k in range(9):
        line(f, ((dx + 40 + k * 58, dy - 4), (dx + 80 + k * 41, dy - 146)), "a9714a", 2)
    bx_, by_ = 1650, 750                                              # moored rowboat (mid layer: over the water glints)
    poly(c, [(bx_, by_ - 40), (bx_ + 300, by_ - 40), (bx_ + 260, by_), (bx_ + 40, by_)], "ef8a6b", 2.5)
    # Gunwale, recessed seats and waterline reflection.
    oval(c,bx_+150,by_-40,148,14,"a45436",2)
    for u in (85,191):
        box(c,bx_+u,by_-52,28,23,"eab87c",2,1)
    rect(c, bx_ + 10, by_ - 33, 280, 7, "fff4dc")
    for i,(dx,w) in enumerate(((26,248),(60,186),(80,96))):
        line(c,((bx_+dx,by_+i*6),(bx_+dx+w,by_+i*6)),("beeaf2","569bad","a0d7e3")[i],4)
    box(c,bx_+363,by_+10,14,51,"916041",3,1.5)
    oval(c,bx_+370,by_+10,7,3,"dab683",1)
    line(c,((bx_+352,by_+61),(bx_+392,by_+61)),"beeaf2",3)
    line(c, ((bx_+300, by_ - 36), (bx_+370, by_ + 40)), "8a6a55", 2)
    # shore: lawn strip with reeds, bench, lamp post, bin, path
    lawn(c, 955, "b2d47a", "8cbf5c", seed=13, tufts=40)
    line(c, ((0, 956), (W, 956)), "8aa860", 3)
    for k in range(30):
        x = 700 + k * 40 if k < 15 else 1500 + (k - 15) * 55
        for j in range(3):
            hh = rng.uniform(45, 80)
            tipx, tipy = x + j * 8 + (j - 1) * 10, 966 - hh
            line(c, ((x + j * 8, 966), (tipx, tipy)), "6f9a5c", 3)
            if j == 1:
                oval(c, tipx, tipy + 10, 4.5, 12, "8a5a3c", 1, out=False)          # cattail head on its stem
    poly(c, [(1300, 1350), (1488, 972), (1598, 972), (1900, 1350)], "ecd9b8", 2)                  # path runs to the bank edge
    rect(c, 1478, 966, 130, 8, "d6c29e")                                                         # flat stone kerb at the water
    bx, bg = LK_BENCH
    asset(BENCH, c, bx, bg, 1, None, P(bg))
    lx, ly = park_lamp(c, 520, 1100, P(1100), tod == "night")
    if tod == "night":
        L.light("mid", lx, ly, 220, "ffd98a", 1.)
        L.light("mid", 520, 1100, 320, "ffd98a", .5)
    asset(TBIN, c, 1310, 1070, 1, None, P(1070))
    asset(BUSH, c, 2200, 1060, 1, None, P(1060) * .9)
    # near: a few tall reeds at the right edge (low, over the cast only at the frame edge)
    for k in range(6):
        x = 2300 + k * 22
        line(n, ((x, 1360), (x + (k - 3) * 8, 1180 - (k % 3) * 40)), "6f9a5c", 5)
        oval(n, x + (k - 3) * 8, 1180 - (k % 3) * 40, 6, 22, "8a5a3c", 1.5)


stage("lake",
      marks=mk(1120, dict(bench_front=(LK_BENCH[0] + 120, 1130), shore=(1550, 990), center=(1300, 1150), left=(380, 1150),
                          right=(1950, 1160), dock=(400, 900)),
               seats=dict(bench_l=(round(LK_BENCH[0] - .45 * P(LK_BENCH[1])), round(LK_BENCH[1] - .46 * P(LK_BENCH[1]))),
                          bench_r=(round(LK_BENCH[0] + .45 * P(LK_BENCH[1])), round(LK_BENCH[1] - .46 * P(LK_BENCH[1])))),
               seat_floors=dict(bench_l=LK_BENCH[1], bench_r=LK_BENCH[1]),
               props=dict(cat=(round(LK_BENCH[0] + .78 * P(LK_BENCH[1])), round(LK_BENCH[1] - .46 * P(LK_BENCH[1]))),
                          pebble_start=(1500, 980), horizon=(1250, 640), bubbles=(LK_BENCH[0], 700)),
               horizon=640, water=(0, 640, W, 960)),
      walk=dict(floor=[rc(-50, 2450, 962, 1400), [(120, 962), (660, 962), (540, 812), (190, 812)]],
                block=[("bench", round(LK_BENCH[0] - .95 * P(LK_BENCH[1])), round(LK_BENCH[0] + .95 * P(LK_BENCH[1])),
                        LK_BENCH[1] - 30, LK_BENCH[1] + 4), ("lamp", 490, 560, 1080, 1105), ("bin", 1270, 1350, 1045, 1075),
                       ("bush", 2000, 2400, 1000, 1065)]))(_lake)


# =================================================================== MAIN STREET (wedding outside the bakery)
MS_CAKE = (1950, 1060)                  # cake table floor point


def white_chair(c, x, g, s, d=1):
    """White wedding chair seen from behind (guests face the arch); seat .45 m, back top .95 m. (x, g) = rear feet mid."""
    w = .42 * s
    dy = .1 * s                                                       # front legs stand a little deeper (higher on screen)
    for k in (-1, 1):
        line(c, ((x + k * w * .42, g - dy), (x + k * w * .42, g - .45 * s)), "d8d0c2", 4)          # front legs
    poly(c, [(x - w / 2, g - .45 * s), (x + w / 2, g - .45 * s), (x + w * .44, g - .45 * s - dy),
             (x - w * .44, g - .45 * s - dy)], "f4efe6", 2)                                        # seat
    for k in (-1, 1):
        box(c, x + k * w / 2 - 5, g - .95 * s, 10, .95 * s, "fffdf6", 3, 1.8)                   # rear legs = back posts
    box(c, x - w / 2, g - .95 * s, w, .09 * s, "fffdf6", 4, 1.8)                               # top rail
    for k in range(3):
        box(c, x - w * .3 + k * w * .3 - 3, g - .87 * s, 6, .38 * s, "fffdf6", 2, 1.2)          # spindles
    box(c, x - w / 2, g - .5 * s, w, .05 * s, "f4efe6", 2, 1.5)


def _main_street(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    sky(sk, 0, 0, W, 900, "day", seed=81)
    base = 880
    s = P(base)
    rect(f, 0, 330, W, base - 330, "e3b48c")                          # party wall behind the shop row (no gaps)
    for y in range(350, base, 22):
        line(f, ((0, y), (W, y)), "d39f78", 1.2, .6)
    asset(SHOP, f, 1200, base, 1, dict(kind="bakery"), s)
    asset(SHOP, f, 1200 - 6.1 * s, base, 1, dict(kind="cafe"), s)
    asset(SHOP, f, 1200 + 6.1 * s, base, 1, dict(kind="market"), s)
    # edge shops are cut by the frame: repaint their fascia signs so a whole word shows ("CAFE", "MARKET")
    u = s / 100
    for cx_, word, trim, edge in ((1200 - 6.1 * s, "CAFE", "246161", "193e48"), (1200 + 6.1 * s, "MARKET", "407549", "275045")):
        x0 = cx_ - 300 * u
        l_, r_ = max(10, x0 + 18 * u), min(W - 10, x0 + 582 * u)
        top = base - 450 * u
        box(f, l_, top + 16 * u, r_ - l_, 98 * u, edge, 6, 2)
        box(f, l_ + 8 * u, top + 25 * u, r_ - l_ - 16 * u, 80 * u, trim, 5, 1.4)
        rect(f, l_ + 8 * u, top + 25 * u, r_ - l_ - 16 * u, 2, "f2b733")
        label(f, word, (l_ + r_) / 2, top + 79 * u, 38 * u, "fff4dc")
    sidewalk(c, base, H, "f1e3cf", 190)
    # wedding: floral arch (back), aisle runner, two blocks of white chairs, cake table (right)
    ax, ag = 1100, 960
    as_ = P(ag)
    ah = 2.25                                                         # arch posts 2.25 m + 1.0 m radius (top below the sign)
    for k in (-1, 1):
        box(c, ax + k * 1.0 * as_ - 10, ag - ah * as_, 20, ah * as_, "fffdf6", 4, 2)
    c.save(); c.set_line_width(22); c.set_source_rgb(*S.I.C("fffdf6"))
    c.arc(ax, ag - ah * as_, 1.0 * as_, math.pi, 0); c.stroke(); c.restore()
    for k in range(22):
        a = math.pi + k * math.pi / 21
        oval(c, ax + math.cos(a) * 1.0 * as_, ag - ah * as_ + math.sin(a) * 1.0 * as_, 16, 14,
             ("f4a3b4", "fffdf6", "f7d77a", "9cbf7a")[k % 4], 1.5)
    for k in (-1, 1):
        for j in range(6):
            oval(c, ax + k * 1.0 * as_, ag - .4 * as_ - j * .33 * as_, 14, 12, ("f4a3b4", "9cbf7a")[j % 2], 1.5)
    poly(c, [(ax - .5 * as_, ag), (ax + .5 * as_, ag), (ax + 150, 1350), (ax - 150, 1350)], "fffdf6", 2)    # aisle runner
    for k in range(8):
        oval(c, ax - 90 + (k % 2) * 180 + (k // 2) * 0, 1000 + k * 40, 8, 5, "f4a3b4", 1, out=False)
    for row, (g, nseat) in enumerate(((1080, 3), (1200, 3))):
        sg = P(g)
        for side in (-1, 1):
            for k in range(nseat):
                x = ax + side * (180 + k * .62 * sg)
                white_chair(c, x, g, sg)
    # cake table (cloth) — the five-level cake is a layer (it jumps in the shot)
    tx, tg = MS_CAKE
    st = P(tg)
    top = tg - .78 * st
    poly(c, [(tx - .7 * st, top), (tx + .7 * st, top), (tx + .75 * st, tg), (tx - .75 * st, tg)], "fffdf6", 2.5)
    rect(c, tx - .75 * st, tg - 24, 1.5 * st, 14, "f4a3b4", .9)
    box(c, tx - .74 * st, top - 10, 1.48 * st, 16, "fffdf6", 4, 2)
    ck = L.layer("cake")
    _cake_tiers(ck, tx, top - 6, st * 1.25, tiers=5, col="fffdf6", icing="f4a3b4", candles=0)
    hy = top - 6 - 5 * .12 * st * 1.25 - 4                            # heart topper on the top tier
    for k in (-1, 1):
        oval(ck, tx + k * 8, hy - 14, 10, 10, "d9503f", 1.5)
    poly(ck, [(tx - 17, hy - 12), (tx + 17, hy - 12), (tx, hy + 8)], "d9503f", 1.5)
    # string lights + bunting across the street front
    string_lights(f, -20, 300, 2420, 320, 80, 26)
    for x in (300, 2150):                                             # flower urns by the arch rows
        box(c, x - 40, 1000, 80, 70, "c8714f", 8, 2)
        for k in range(5):
            oval(c, x - 40 + k * 20, 995 - (k % 2) * 14, 18, 16, ("f4a3b4", "fffdf6", "f7d77a")[k % 3], 1.5)
    asset(LPOST, c, 1200 + 3.05 * s, 1010, -1, None, P(1010))       # lamp in front of the bakery/market pillar


_ms_rows = {}
for _row, (_g, _n) in enumerate(((1080, 3), (1200, 3))):
    for _side in (-1, 1):
        for _k in range(_n):
            _x = 1100 + _side * (180 + _k * .62 * P(_g))
            _ms_rows[f"guest{_row}{'l' if _side < 0 else 'r'}{_k}"] = (round(_x), round(_g - .47 * P(_g)))
stage("main_street",
      marks=mk(1120, dict(arch=(1100, 975), groom=(1030, 990), bride=(1170, 990), cake_side=(MS_CAKE[0] + 260, 1075),
                          left=(250, 1150), dog_start=(-100, 1250), stamp=(700, 1280), bakery_door=(1560, 890)),
               seats=_ms_rows, seat_floors={k: (1080 if k.startswith("guest0") else 1200) for k in _ms_rows},
               tops=dict(cake_table=(round(MS_CAKE[0] - .7 * P(MS_CAKE[1])), round(MS_CAKE[0] + .7 * P(MS_CAKE[1])),
                                     round(MS_CAKE[1] - .78 * P(MS_CAKE[1])) - 10)),
               props=dict(cake=(MS_CAKE[0], round(MS_CAKE[1] - .78 * P(MS_CAKE[1])) - 6))),
      walk=dict(floor=[rc(-50, 2450, 890, 1400)],
                block=[("chairs_l0", 300, 920, 1050, 1085), ("chairs_r0", 1280, 1900, 1050, 1085),
                       ("chairs_l1", 230, 920, 1170, 1205), ("chairs_r1", 1280, 1970, 1170, 1205),
                       ("cake_table", round(MS_CAKE[0] - .75 * P(MS_CAKE[1])), round(MS_CAKE[0] + .75 * P(MS_CAKE[1])),
                        MS_CAKE[1] - 40, MS_CAKE[1] + 2)]))(_main_street)


# =================================================================== SHOP WINDOW (TV promo) — dusk default
SW_SCREEN = (930, 450, 540, 304)        # big TV screen rect (x, y, w, h) — shots draw the promo here


def _shop_window(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    s = P(1000)
    rect(f, 0, 0, W, 1000, "e6a073")                                  # shop facade (terracotta) close-up
    box(f, -10, 40, W + 20, 150, "2e5e7e", 6, 3)
    label(f, "SUNNY TV & RADIO", 1200, 140, 82, "f7d77a")
    # big window frame
    wx0, wy0, wx1, wy1 = 260, 250, 2140, 900
    box(f, wx0 - 24, wy0 - 24, wx1 - wx0 + 48, wy1 - wy0 + 48, "fff4dc", 6, 3)
    grad(f, wx0, wy0, wx1 - wx0, wy1 - wy0, "3b3550", "2a2740")       # dim shop interior
    box(f, wx0, 820, wx1 - wx0, 80, "c98d5a", 2, 2.5)                 # display shelf
    # TVs: big centre (promo by the shot) + two small side TVs (static warm sunset picture)
    x, y, w, h = SW_SCREEN
    box(f, x - 22, y - 22, w + 44, h + 44, "23283b", 12, 3)
    rect(f, x, y, w, h, "101320")
    box(f, x + w / 2 - 50, y + h + 22, 100, 30, "23283b", 4, 2)
    box(f, x + w / 2 - 110, y + h + 48, 220, 14, "23283b", 4, 2)
    for k, sx in enumerate((420, 1660)):
        ty = 606
        box(f, sx - 12, ty - 12, 300 + 24, 170 + 24, "3a3f55", 10, 3)
        grad(f, sx, ty, 300, 170, "ffb36b", "f46e7a")
        oval(f, sx + 150, ty + 130, 40, 40, "ffe08a", 1, out=False)
        rect(f, sx, ty + 130, 300, 40, "6a4a8a")
        box(f, sx + 120, ty + 182, 60, 32, "3a3f55", 4, 2)
    for k, (bx, col) in enumerate(((290, "c8714f"), (770, "9cbf7a"), (1525, "c7b2e0"))):     # radios on the shelf
        box(f, bx, 768, 110, 52, col, 10, 2)
        oval(f, bx + 30, 794, 15, 15, dk(col, .2), 1.5)
        rect(f, bx + 56, 784, 42, 7, "fff4dc")
    poster(f, wx1 - 240, wy0 + 30, 180, 130, "SALE", "ef8a6b", "-30%")
    for k in range(2):                                                # glass reflections (over the interior)
        line(f, ((wx0 + 160 + k * 900, wy1 - 20), (wx0 + 480 + k * 900, wy0 + 20)), "ffffff", 26, .07)
    # pavement + kerb, bench + planter
    sidewalk(c, 1000, H, "e9dccb")
    rect(f, 0, 924, W, 76, "d98a63")
    asset(BENCH, c, 1900, 1180, -1, None, P(1180))
    box(c, 230, 1080, 200, 110, "c8714f", 10, 2.5)
    for k in range(5):
        oval(c, 250 + k * 40, 1080, 30, 26, ("7aa35c", "9cbf7a")[k % 2], 2)


stage("shop_window",
      marks=mk(1150, dict(watch=(1200, 1180), left=(700, 1160), right=(1600, 1160)),
               seats=dict(bench_l=(round(1900 - .45 * P(1180)), round(1180 - .46 * P(1180))),
                          bench_r=(round(1900 + .45 * P(1180)), round(1180 - .46 * P(1180)))),
               seat_floors=dict(bench_l=1180, bench_r=1180),
               screen=SW_SCREEN),
      walk=dict(floor=[rc(-50, 2450, 1010, 1400)], block=[("bench", 1660, 2140, 1150, 1185), ("planter", 230, 430, 1080, 1190)]),
      tod="dusk")(_shop_window)


# =================================================================== NEWS DESK (navy + gold studio)
ND_SCREEN = (1480, 220, 760, 430)       # wall screen behind the anchor (shots may draw the story graphic here)
ND_DESK_TOP = 915


def _news_desk(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    grad(f, 0, 0, W, 1000, "1b2554", "2a3a78")
    for k in range(9):                                                # vertical light slats
        rect(f, 80 + k * 270, 0, 60, 1000, "3a4c94", .5)
    # skyline backdrop (gold windows)
    rng = random.Random(9)
    xx = 0
    while xx < 2400:
        w, h = rng.uniform(90, 160), rng.uniform(180, 460)
        box(f, xx, 820 - h, w, h, "24306a", 3, 2)
        for wy_ in range(int(820 - h + 16), 800, 26):
            for wx in range(int(xx + 10), int(xx + w - 14), 22):
                rect(f, wx, wy_, 10, 13, "f2b733" if rng.random() < .45 else "1c2552", .9)
        xx += w + 6
    x, y, w, h = ND_SCREEN
    for dx in (w * .25, w * .75):                                      # ceiling rods holding the screen
        line(f, ((x + dx, 0), (x + dx, y - 18)), "3a3f5a", 10)
        box(f, x + dx - 22, y - 34, 44, 18, "2c2f45", 4, 2)
    box(f, x - 18, y - 18, w + 36, h + 36, "11173a", 10, 3)
    grad(f, x, y, w, h, "2c4aa8", "182a6e")
    label(f, "CITY NEWS", x + w / 2, y + h / 2 - 10, 92, "f2b733")
    label(f, "LIVE", x + w / 2, y + h / 2 + 70, 52, "ffffff")
    oval(f, x + w / 2 - 92, y + h / 2 + 52, 14, 14, "d9503f", 1.5)
    rect(f, 0, 820, W, 180, "16204a")
    # floor + desk (anchor sits behind: chair back visible)
    grad(c, 0, 1000, W, 350, "202a5e", "141b42")
    floor_lines(c, 1000, H, "2c3a7a", step=200, k=.62, rows=(1060, 1140, 1240))
    halo(c, 1200, 1060, 900, 140, "f2b733", .12)
    chx = 1000
    box(c, chx - 95, 934 - .65 * P(1040), 190, .65 * P(1040), "2c2f45", 30, 3)   # anchor chair back (seat .47 m at floor 1040)
    poly(c, [(500, ND_DESK_TOP), (1900, ND_DESK_TOP), (2000, 1110), (400, 1110)], "f6f1e6", 3)
    box(c, 470, ND_DESK_TOP - 24, 1460, 36, "e9e2d6", 10, 3)
    def dx_at(y):                                                     # desk side x at height y (slanted sides)
        return 500 - 100 * (y - ND_DESK_TOP) / (1110 - ND_DESK_TOP)
    poly(c, [(dx_at(1000), 1000), (2400 - dx_at(1000), 1000), (2400 - dx_at(1040), 1040), (dx_at(1040), 1040)], "f2b733", 1.5)
    label(c, "CITY NEWS", 1200, 1095, 56, "1b2554")
    box(c, 1250, ND_DESK_TOP - 40, 220, 20, "fffdf6", 3, 1.5)          # papers
    box(c, 1600, ND_DESK_TOP - 70, 60, 50, "2e2e3e", 6, 2)              # mug
    line(c, ((1700, ND_DESK_TOP - 24), (1690, ND_DESK_TOP - 120)), "3a3a44", 4)
    oval(c, 1690, ND_DESK_TOP - 126, 12, 16, "3a3a44", 1.5)
    for k in (300, 2100):                                             # studio lights on stands at the edges
        line(c, ((k, 1290), (k, 600)), "3a3a44", 8)
        for dx in (-110, 0, 110):                                     # tripod feet on the floor
            line(c, ((k, 1180), (k + dx, 1300)), "3a3a44", 6)
        box(c, k - 22, 1170, 44, 18, "2c2f45", 4, 1.5)                # leg clamp
        box(c, k - 60, 540, 120, 90, "2c2f45", 12, 2.5)
        oval(c, k, 585, 40, 30, "fff3cf", 2)


stage("news_desk",
      marks=mk(1110, dict(anchor=(1000, 1040), cohost=(1500, 1040), front=(1200, 1250)),
               seats=dict(anchor=(1000, 934)), seat_floors=dict(anchor=1040),
               tops=dict(desk=(470, 1930, ND_DESK_TOP - 24)), screen=ND_SCREEN),
      walk=dict(floor=[rc(-50, 2450, 1000, 1400)], block=[("desk", 400, 2000, ND_DESK_TOP, 1110)]))(_news_desk)


# =================================================================== BINGO HALL
# NOTE: marks["hs"]["caller"] is overridden after registration: the caller stands on the 0.57 m stage (front edge y=1000),
# so his size follows the stage depth, not the raised floor point.
BH_TABLES = ((1030, (800, 1600)), (1180, (400, 1200, 2000)))      # (floor y, table centre xs)


def _bingo_hall(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    grad(f, 0, 0, W, SEAM, "f3dfc0", "eccf9f")
    w0 = wy(1.0)
    rect(f, 0, w0, W, SEAM - w0, "c98d5a")
    box(f, -8, w0 - 8, W + 16, 14, "a9714a", 2, 2)
    ceiling(f, wy(3.2), "f8ead2", "e3cfa8")
    # big number board (1–75) on the back wall
    bx, by, bw, bh = 1180, 170, 1040, 420
    box(f, bx - 16, by - 70, bw + 32, bh + 86, "2e5e7e", 10, 3)
    for i, ch in enumerate("BINGO"):
        box(f, bx, by + i * bh / 5 + 4, 70, bh / 5 - 8, ("ef8a6b", "f7d77a", "9cbf7a", "8fd0f0", "c7b2e0")[i], 6, 2)
        label(f, ch, bx + 35, by + i * bh / 5 + bh / 10 + 14, 40, "1b2554")
        for k in range(15):
            num = i * 15 + k + 1
            cx_, cy_ = bx + 100 + k * 62, by + i * bh / 5 + bh / 10
            lit = (num * 37) % 7 < 2
            oval(f, cx_, cy_, 24, 24, "f7d77a" if lit else "35647f", 1.5)
            label(f, str(num), cx_, cy_ + 9, 22, "1b2554" if lit else "9ec3d6")
    label(f, "BINGO NIGHT", bx + bw / 2, by - 18, 46, "f7d77a")
    # windows left + caller stage with ball cage
    for k in range(3):
        ext_window(f, 90 + k * 330, wy(2.4), 220, 240, glass="cfeaf5")
    wall_clock(f, 1060, wy(2.5), 40)
    stg = 880                                                         # low stage under the board
    box(f, 1000, stg, 1400, SEAM - stg, "a9714a", 4, 2.5)
    rect(f, 1000, stg, 1400, 14, "c98d5a")
    box(f, 1960, stg - 130, 130, 130, "ef8a6b", 8, 2.5)                # caller's podium + mic
    label(f, "CALLER", 2025, stg - 70, 24, "fff4dc")
    line(f, ((2000, stg - 130), (1985, stg - 200)), "3a3a44", 4)
    oval(f, 1983, stg - 208, 10, 13, "3a3a44", 1.5)
    oval(f, 2250, stg - 110, 70, 70, "fff4dc", 3, .5)                   # ball cage
    for k in range(6):
        line(f, ((2250 - 70 * math.cos(k * .52), stg - 110 - 70 * math.sin(k * .52)),
                 (2250 + 70 * math.cos(k * .52), stg - 110 + 70 * math.sin(k * .52))), "c7962f", 3)
    for k in range(7):
        oval(f, 2230 + (k % 3) * 22, stg - 90 - (k // 3) * 20, 10, 10, ("ef8a6b", "f7d77a", "8fd0f0", "fffdf6")[k % 4], 1)
    line(f, ((2250, stg), (2250, stg - 40)), "c7962f", 6)
    box(f, 2190, stg - 40, 120, 14, "c7962f", 3, 2)
    # floor (lino) + rows of tables with folding chairs (back row has chairs behind; front row chairs face the board)
    tiles_floor(c, SEAM, "e2c8a2", "cfae84", tw=130)
    for (g, xs) in BH_TABLES:
        st = P(g)
        for k, tx in enumerate(xs):
            tw = 1.4 * st
            for side in (-1, 1):                                      # chairs at both ends (side view)
                chair_side(c, tx + side * (tw / 2 + .25 * st), g, st, -side)
            top = g - .75 * st
            box(c, tx - tw / 2, top, tw, .05 * st, "fff4dc", 3, 2)
            for side in (-1, 1):
                box(c, tx + side * (tw / 2 - .1 * st) - 6, top + .05 * st, 12, .7 * st, "a8a8b4", 2, 1.5)
            for j in range(4):                                        # bingo cards + daubers
                cx_ = tx - tw / 2 + 30 + j * (tw - 60) / 3.3
                box(c, cx_, top - 6, 60, 8, ("f4a3b4", "f7d77a", "8fd0f0", "9cbf7a")[(j + k) % 4], 2, 1.2)
                if j % 2 == 0:
                    box(c, cx_ + 64, top - 34, 14, 30, "d9503f" if j else "9a6b8f", 4, 1.2)


def chair_side(c, x, g, s, d=1):
    """Folding chair, side view; seat .45 m; d = facing (+1 faces right)."""
    line(c, ((x - .18 * s, g), (x + .18 * s, g - .45 * s)), "8a8a96", 5)
    line(c, ((x + .18 * s, g), (x - .18 * s, g - .45 * s)), "8a8a96", 5)
    box(c, x - .21 * s, g - .48 * s, .42 * s, .05 * s, "ef8a6b", 3, 1.8)
    bx_ = x - d * .19 * s
    line(c, ((bx_, g - .46 * s), (bx_ - d * .03 * s, g - .92 * s)), "8a8a96", 5)
    box(c, bx_ - d * .03 * s - .03 * s, g - .92 * s, .06 * s, .24 * s, "ef8a6b", 3, 1.5)


_bh_seats, _bh_floor = {}, {}
for _g, _xs in BH_TABLES:
    _st = P(_g)
    for _k, _tx in enumerate(_xs):
        for _side, _nm in ((-1, "l"), (1, "r")):
            key = f"t{_g}_{_k}{_nm}"
            _bh_seats[key] = (round(_tx + _side * (.7 * _st + .25 * _st)), round(_g - .48 * _st))
            _bh_floor[key] = _g
stage("bingo_hall",
      marks=mk(F, dict(aisle=(1200, 1110), front=(1200, 1280), caller=(1880, 880), left=(150, 1110)),
               seats=_bh_seats, seat_floors=_bh_floor,
               tops={f"table{_g}_{_k}": (round(_x - .7 * P(_g)), round(_x + .7 * P(_g)), round(_g - .75 * P(_g)))
                     for _g, _xs in BH_TABLES for _k, _x in enumerate(_xs)},
               props=dict(board=(1700, 380), cage=(2250, 770)), stage_top=880, stage_front=1000),
      walk=dict(floor=ROOM_FLOOR, block=[("stage", 1000, 2400, 985, 1005)] +
                [(f"table{_g}_{_k}", round(_x - 1.0 * P(_g)), round(_x + 1.0 * P(_g)), _g - 30, _g + 4)
                 for _g, _xs in BH_TABLES for _k, _x in enumerate(_xs)]))(_bingo_hall)
S.MARKS["bingo_hall"]["hs"]["caller"] = round(S.HREF * (990 - 350) / (F - 350))
