"""island HOME sets (c08): tv_studio (sofa + "GENIUS KID SAVES CLASS" banner), school_hall (Mia's framed map),
roof_garden (school roof, tomato beds), classroom (board for Ms. Park's rule — the chalk text is drawn by the shot).
Interiors: back-wall base SEAM = 1000, people line F = 1120, yv = 350 (loser convention). Registered into is_sets."""
import math
import random

import is_sets as S
from is_sets import (F, SEAM, W, H, PPM, CREAM, INK, P, box, rect, poly, oval, line, grad, halo, label, shadow, lt, dk, mk, rc,
                     stage, floor_lines, wall_frame, wall_clock, plant, books_row, poster, ROOM_FLOOR)
import is_nature as N

NAMES = ["tv_studio", "school_hall", "roof_garden", "classroom"]


def _tomato(c, x, g, s, seed=0):
    from is_sets_jungle import tomato_plant
    tomato_plant(c, x, g, s, False, seed)


def sofa_front(c, x, g, s, w_m=2.2, col="2fb3a8"):
    """Sofa facing the camera: seat .45 m, back .9 m, arms .62 m."""
    w = w_m * s
    shadow(c, x, g, w * .6, .28)
    box(c, x - w / 2, g - .9 * s, w, .5 * s, dk(col, .08), 16, 2.5)              # back
    for k in range(2):
        box(c, x - w / 2 + .15 * s + k * (w / 2 - .15 * s), g - .85 * s, w / 2 - .15 * s, .42 * s, col, 14, 2)  # back cushions
    box(c, x - w / 2 + .1 * s, g - .5 * s, w - .2 * s, .18 * s, lt(col, .1), 10, 2.5)  # seat cushion top
    box(c, x - w / 2 + .1 * s, g - .34 * s, w - .2 * s, .26 * s, col, 6, 2.5)
    for k in (-1, 1):
        box(c, x + k * (w / 2 - .1 * s) - .12 * s, g - .62 * s, .24 * s, .54 * s, dk(col, .05), 12, 2.5)
        box(c, x + k * (w / 2 - .25 * s) - .03 * s, g - .08 * s, .06 * s, .08 * s, "4a3a30", 2, 1.5)
    return g - .46 * s


# ------------------------------------------------------------------ TV STUDIO
TS_SOFA = (1150, 1040)
TS_CHAIR = (1900, 1060)
TS_TABLE = (1180, 1200)


def _tv_studio(L, o):
    c, f, n = L.ctx["mid"], L.ctx["far"], L.ctx["near"]
    sk = L.ctx["sky"]
    grad(sk, 0, 0, W, SEAM, "2a3f8a", "3f62b8")                    # deep blue studio backdrop
    for k in range(14):                                         # skyline wall graphic (studio set)
        bx = 60 + k * 170
        bh = 120 + (k * 53) % 200
        box(f, bx, SEAM - 380 - bh, 130, bh + 60, "4a72c8", 4, 1.5, .8)
        for j in range(int(bh / 40)):
            box(f, bx + 20, SEAM - 360 - bh + j * 40, 26, 16, "ffd98a", 2, 0, .7)
            box(f, bx + 80, SEAM - 360 - bh + j * 40, 26, 16, "ffd98a", 2, 0, .5)
    box(f, -20, SEAM - 320, W + 40, 320, "e8eef8", 2, 2.5)        # set wall panel
    for k in range(9):
        line(f, ((k * 300, SEAM - 320), (k * 300, SEAM)), "c8d2e4", 2)
    # banner
    box(f, 520, SEAM - 640, 1360, 190, "d9503f", 14, 3)
    box(f, 540, SEAM - 620, 1320, 150, "e8574a", 10, 0)
    label(f, "GENIUS KID SAVES CLASS", 1200, SEAM - 525, 82, "ffffff")
    box(f, 520, SEAM - 640, 220, 60, "f2b733", 10, 2)
    label(f, "LIVE", 630, SEAM - 597, 40, "d9503f")
    # screens on both sides showing the island (static still)
    for sx in (120, 1980):
        box(f, sx, SEAM - 700, 300, 200, "1b1820", 8, 3)
        grad(f, sx + 12, SEAM - 688, 276, 176, "6cc4ef", "d4f1fb")
        poly(f, [(sx + 40, SEAM - 530), (sx + 150, SEAM - 640), (sx + 260, SEAM - 530)], "4f9e48", 1.5)
        rect(f, sx + 12, SEAM - 540, 276, 28, "35c6c9")
    # lighting rig at the top
    line(f, ((-20, 70), (W + 20, 70)), "3a3a44", 12)
    for k in range(7):
        lx = 200 + k * 335
        line(f, ((lx, 70), (lx, 110)), "3a3a44", 6)
        box(f, lx - 40, 110, 80, 70, "2a2a32", 10, 2)
        oval(f, lx, 180, 34, 12, "fff4d0", 1.5)
        halo(f, lx, 200, 120, 60, "fff4d0", .25)
    # floor: glossy studio floor + round platform under the sofa
    grad(c, -20, SEAM, W + 40, H - SEAM + 20, "5a6a9a", "3a4672")
    for k in range(12):
        line(c, ((1200 + (k - 6) * 120, SEAM), (1200 + (k - 6) * 420, H)), "6a7aaa", 1.5, .6)
    oval(c, 1450, 1110, 1000, 120, "8a98c8", 3)
    oval(c, 1450, 1100, 960, 100, "9aa8d4", 0, out=False)
    s = P(TS_SOFA[1])
    if o.get("low"):
        box(c, TS_SOFA[0]-1.15*s, TS_SOFA[1]-.82*s, 2.3*s, .65*s, "258d89", 14, 2.5)
        for side in (-1, 0):
            box(c, TS_SOFA[0]+side*1.08*s, TS_SOFA[1]-.78*s, 1.08*s, .59*s, "2fb3a8", 14, 2)
        c.save(); c.translate(0, TS_SOFA[1] * .57); c.scale(1, .43)
    sofa_front(c, TS_SOFA[0], TS_SOFA[1], s, 2.4, "2fb3a8")
    if o.get("low"): c.restore()
    # host armchair (side-on, facing the sofa)
    hs_ = P(TS_CHAIR[1])
    cx, cg = TS_CHAIR
    shadow(c, cx, cg, .6 * hs_, .28)
    box(c, cx + .15 * hs_, cg - 1.0 * hs_, .25 * hs_, 1.0 * hs_, "f08a5a", 12, 2.5)          # back (right side, faces left)
    box(c, cx - .45 * hs_, cg - .5 * hs_, .75 * hs_, .2 * hs_, lt("f08a5a", .1), 10, 2.5)
    box(c, cx - .45 * hs_, cg - .32 * hs_, .75 * hs_, .24 * hs_, "f08a5a", 6, 2.5)
    box(c, cx - .4 * hs_, cg - .08 * hs_, .06 * hs_, .08 * hs_, "4a3a30", 2, 1.5)
    box(c, cx + .2 * hs_, cg - .08 * hs_, .06 * hs_, .08 * hs_, "4a3a30", 2, 1.5)
    # coffee table with a plate of biscuits + mugs
    tx, tg = TS_TABLE
    ts = P(tg)
    shadow(c, tx, tg, .8 * ts, .25)
    box(c, tx - .7 * ts, tg - .42 * ts, 1.4 * ts, .08 * ts, "e8eef8", 6, 2.5)
    for k in (-1, 1):
        box(c, tx + k * .55 * ts - .03 * ts, tg - .36 * ts, .06 * ts, .36 * ts, "8a8a96", 2, 2)
    oval(c, tx - .2 * ts, tg - .44 * ts, .28 * ts, .06 * ts, "ffffff", 2)
    for k in range(5):
        oval(c, tx - .35 * ts + k * .07 * ts, tg - .47 * ts - (k % 2) * .02 * ts, .05 * ts, .025 * ts, "d9a05a", 1.2)
    for k in range(2):
        box(c, tx + .25 * ts + k * .18 * ts, tg - .56 * ts, .1 * ts, .13 * ts, ("ef8a6b", "f2b733")[k], 3, 1.5)
    plant(c, 300, 1080, P(1080) / PPM * 1.2, 2)
    plant(c, 2250, 1100, P(1100) / PPM * 1.2, 3)
    # near: TV camera on a tripod (left edge) + floor cables
    n_ = n
    box(n_, -40, 560, 260, 170, "2a2a32", 14, 3)
    oval(n_, 230, 645, 50, 70, "1b1820", 3)
    oval(n_, 230, 645, 30, 44, "3a5a9a", 2)
    box(n_, 40, 520, 90, 40, "d9503f", 8, 2)
    for k in (-1, 0, 1):
        line(n_, ((90, 730), (90 + k * 160, 1360)), "3a3a44", 14)
    line(c, ((300, 1300), (700, 1260), (1000, 1340)), "2a2a32", 6, .8)


stage("tv_studio",
      marks=mk(F, dict(left=(500, 1130), host=(TS_CHAIR[0] - 300, 1120), front=(1200, 1270), sofa_front=(TS_SOFA[0], 1150)),
               seats={k: (round(TS_SOFA[0] + dx * P(TS_SOFA[1])), round(TS_SOFA[1] - .46 * P(TS_SOFA[1])))
                      for k, dx in (("sofa_l", -.6), ("sofa_r", .6))} | {"host": (round(TS_CHAIR[0] - .1 * P(TS_CHAIR[1])),
                                                                                  round(TS_CHAIR[1] - .5 * P(TS_CHAIR[1])))},
               seat_floors=dict(sofa_l=TS_SOFA[1], sofa_r=TS_SOFA[1], host=TS_CHAIR[1]),
               seat_h=dict(sofa_l=.46, sofa_r=.46, host=.5),
               tops=dict(coffee_table=(round(TS_TABLE[0] - .7 * P(TS_TABLE[1])), round(TS_TABLE[0] + .7 * P(TS_TABLE[1])),
                                       round(TS_TABLE[1] - .42 * P(TS_TABLE[1])))),
               props=dict(biscuits=(round(TS_TABLE[0] - .2 * P(TS_TABLE[1])), round(TS_TABLE[1] - .46 * P(TS_TABLE[1]))),
                          banner=(1200, SEAM - 545))),
      walk=dict(floor=ROOM_FLOOR,
                block=[("sofa", round(TS_SOFA[0] - 1.3 * P(TS_SOFA[1])), round(TS_SOFA[0] + 1.3 * P(TS_SOFA[1])), TS_SOFA[1] - 40, TS_SOFA[1] + 4),
                       ("chair", round(TS_CHAIR[0] - .5 * P(TS_CHAIR[1])), round(TS_CHAIR[0] + .45 * P(TS_CHAIR[1])), TS_CHAIR[1] - 40, TS_CHAIR[1] + 4),
                       ("table", round(TS_TABLE[0] - .75 * P(TS_TABLE[1])), round(TS_TABLE[0] + .75 * P(TS_TABLE[1])), TS_TABLE[1] - 30, TS_TABLE[1] + 4),
                       ("camera", -60, 300, 1000, 1400)]))(_tv_studio)


# ------------------------------------------------------------------ SCHOOL HALLWAY (Mia's framed map)
SH_MAP = (1200, 430, 480, 330)       # x centre, top y, w, h


def island_map(c, x0, y0, w, h, route=True):
    """Mia's hand-drawn map: paper, sea, the island with the volcano, Ben City dot, the way home in red."""
    box(c, x0, y0, w, h, "f6ecd2", 4, 2)
    grad(c, x0 + 10, y0 + 10, w - 20, h - 20, "cfeaf0", "b8e0ea")
    ix, iy = x0 + w * .28, y0 + h * .58
    poly(c, [(ix - w * .14, iy), (ix - w * .08, iy - h * .14), (ix + w * .04, iy - h * .18), (ix + w * .14, iy - h * .06),
             (ix + w * .12, iy + h * .1), (ix - w * .04, iy + h * .14)], "e8d49a", 2)
    poly(c, [(ix - w * .03, iy - h * .02), (ix + w * .02, iy - h * .14), (ix + w * .07, iy - h * .02)], "8d7f78", 1.5)
    oval(c, ix + w * .1, iy + h * .06, 4, 4, "d9503f", 1, out=False)
    for k in range(6):
        line(c, ((x0 + w * .55 + k * 14, y0 + h * .3 + k * 6), (x0 + w * .55 + k * 14 + 8, y0 + h * .3 + k * 6)), "8ab4c8", 1.5)
    if route:
        pts = [(ix + w * .14, iy - h * .02), (x0 + w * .45, y0 + h * .48), (x0 + w * .62, y0 + h * .36), (x0 + w * .8, y0 + h * .22)]
        for i in range(len(pts) - 1):
            for k in range(6):
                u0, u1 = k / 6, (k + .55) / 6
                a, b = pts[i], pts[i + 1]
                line(c, ((a[0] + (b[0] - a[0]) * u0, a[1] + (b[1] - a[1]) * u0), (a[0] + (b[0] - a[0]) * u1, a[1] + (b[1] - a[1]) * u1)),
                     "d9503f", 3.5)
        line(c, ((x0 + w * .78, y0 + h * .17), (x0 + w * .86, y0 + h * .17), (x0 + w * .86, y0 + h * .27), (x0 + w * .78, y0 + h * .27),
                 (x0 + w * .78, y0 + h * .17)), "d9503f", 3)
        label(c, "HOME", x0 + w * .82, y0 + h * .13, h * .06, "d9503f")
    oval(c, x0 + w * .88, y0 + h * .82, w * .05, w * .05, "f6ecd2", 1.5)                         # compass rose
    line(c, ((x0 + w * .88, y0 + h * .74), (x0 + w * .88, y0 + h * .9)), "6a5a40", 1.5)
    label(c, "N", x0 + w * .88, y0 + h * .72, h * .05, "6a5a40")


def lockers(c, x0, n, top, base, cols=("4f8fb8", "ef8a6b")):
    w = 110
    for k in range(n):
        x = x0 + k * w
        box(c, x, top, w - 6, base - top, cols[k % 2], 4, 2.5)
        for j in range(3):
            line(c, ((x + 20, top + 30 + j * 14), (x + w - 26, top + 30 + j * 14)), dk(cols[k % 2], .25), 2)
        box(c, x + w - 30, top + (base - top) * .45, 10, 40, "d8d8e0", 2, 1.5)


def _school_hall(L, o):
    c, f, sk = L.ctx["mid"], L.ctx["far"], L.ctx["sky"]
    grad(sk, 0, 0, W, SEAM, "f3e6cc", "ead8b8")
    rect(f, 0, SEAM - 220, W, 220, "d8c0a0")
    line(f, ((0, SEAM - 220), (W, SEAM - 220)), "b89a78", 4)
    rect(f, 0, 0, W, 60, "e0ccaa")
    for k in range(5):
        box(f, 120 + k * 520, 10, 260, 34, "fffbe8", 8, 1.5)
    lockers(f, 40, 5, SEAM - 560, SEAM, ("4f8fb8", "5aa0c8"))
    lockers(f, 1860, 5, SEAM - 560, SEAM, ("ef8a6b", "f29a7a"))
    # Mia's framed map, centred, with a small brass plate + spot light
    mx, my, mw, mh = SH_MAP
    halo(f, mx, my + mh / 2, mw * .8, mh * .8, "fff4d0", .35)
    box(f, mx - mw / 2 - 26, my - 26, mw + 52, mh + 52, "6a4224", 6, 3)
    box(f, mx - mw / 2 - 12, my - 12, mw + 24, mh + 24, "f4efe2", 3, 2)
    island_map(f, mx - mw / 2, my, mw, mh)
    box(f, mx - 120, my + mh + 50, 240, 44, "c8a050", 6, 2)
    label(f, "THE WAY HOME — MIA", mx, my + mh + 80, 17 if o.get("inset") else 22, "4a3420")
    box(f, mx - 30, my - 120, 60, 26, "3a3a44", 6, 2)
    line(f, ((mx, my - 94), (mx, my - 70)), "3a3a44", 4)
    # doors (2 m) between the locker banks + a bulletin board, clock, fire extinguisher
    sd = P(SEAM)
    for dx in (720, 1680):
        box(f, dx - .5 * sd, SEAM - 2.05 * sd, 1.0 * sd, 2.05 * sd, "c99a5e", 6, 3)
        box(f, dx - .3 * sd, SEAM - 1.8 * sd, .6 * sd, .5 * sd, "bfe3f2", 4, 2)
        oval(f, dx + .35 * sd, SEAM - 1.0 * sd, 7, 7, "d8d8e0", 1.5)
    wall_clock(f, 1200, 150, 46)
    box(f, 2300, SEAM - 380, 50, 110, "d9503f", 14, 2.5)
    # floor: polished tiles
    grad(c, -20, SEAM, W + 40, H - SEAM + 20, "e9dfcc", "d6c8ae")
    floor_lines(c, SEAM, H, "c8b89a", step=200)
    for k in range(6):
        line(c, ((300 + k * 360, SEAM + 40), (420 + k * 360, SEAM + 40)), "ffffff", 3, .4)
    box(c, 2050, 1060 - .9 * P(1060), .5 * P(1060), .9 * P(1060), "8a8a96", 8, 2.5)          # bin
    plant(c, 2290, 1110, P(1110) / PPM * 1.3, 4)


stage("school_hall",
      marks=mk(F, dict(map_front=(SH_MAP[0] - 260, 1110), map_right=(SH_MAP[0] + 300, 1110), left=(400, 1130), right=(1900, 1130),
                       front=(1200, 1270)),
               map_rect=SH_MAP, props=dict(map=(SH_MAP[0], SH_MAP[1] + SH_MAP[3] // 2), door_l=(720, SEAM), door_r=(1680, SEAM))),
      walk=dict(floor=ROOM_FLOOR, block=[("bin", 2040, 2190, 1040, 1064), ("plant", 2200, 2400, 1080, 1114)]))(_school_hall)


# ------------------------------------------------------------------ SCHOOL ROOF GARDEN
RG_HZ = 760
RG_BEDS = [(600, 1040), (1250, 1040), (1900, 1040)]


def _roof_garden(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    def far(c_, t_):
        N.asky(c_, t_, RG_HZ, 181, sun=(2000, 150, 55), clouds=[(600, 420, 800, 380), (1700, 520, 700, 300)])
    far(sk, "day")
    L.sky_fn = far
    rng = random.Random(5)
    rect(f, -20, RG_HZ - 10, W + 40, 200, "9cc08a")
    for k in range(30):
        S.tree_round(f, 40 + k * 82, RG_HZ + 120 + (k % 3) * 10, .35, k)
    S.house_row(f, RG_HZ + 40, rng, hmin=160, hmax=300)
    for k in range(6):                                          # far city blocks + trees
        bx = 100 + k * 420
        box(f, bx, RG_HZ - 200 - (k * 70) % 160, 160, 260 + (k * 70) % 160, "c8d0dc", 4, 2)
        for j in range(5):
            box(f, bx + 20, RG_HZ - 180 - (k * 70) % 160 + j * 46, 120, 22, "e8f0fa", 2, 0)
    # the roof: parapet wall + rail at the back, tar-paper floor
    box(c, -20, 860, W + 40, 90, "c8714f", 3, 3)
    for k in range(25):
        line(c, ((k * 100, 860), (k * 100, 950)), "b0604a", 2, .7)
    for k in range(13):
        line(c, ((k * 200, 860), (k * 200, 700)), "8a8a96", 5)
    line(c, ((-20, 700), (W + 20, 700)), "8a8a96", 7)
    line(c, ((-20, 780), (W + 20, 780)), "8a8a96", 4)
    grad(c, -20, 950, W + 40, H - 930, "b8b8c0", "9a9aa6")
    for k in range(9):
        line(c, ((-20, 990 + k * 45), (W + 20, 990 + k * 45)), "a8a8b4", 1.5, .6)
    # raised wooden beds with staked tomato plants (red, healthy)
    for bx, bg in RG_BEDS:
        s = P(bg)
        shadow(c, bx, bg, 1.4 * s, .28)
        box(c, bx - 1.2 * s, bg - .5 * s, 2.4 * s, .5 * s, "b98a5a", 4, 2.5)
        for k in range(1, 4):
            line(c, ((bx - 1.2 * s, bg - .5 * s + k * .125 * s), (bx + 1.2 * s, bg - .5 * s + k * .125 * s)), "8a6040", 1.5, .7)
        rect(c, bx - 1.15 * s, bg - .5 * s, 2.3 * s, .06 * s, "6a4a30")
        for k in range(4):
            _tomato(c, bx - .85 * s + k * .57 * s, bg - .48 * s, s * .85, int(bx) + k)
    # watering can, sign, bench, water tank
    ws = P(1180)
    box(c, 1550, 1180 - .3 * ws, .35 * ws, .3 * ws, "35a8c8", 8, 2.5)
    line(c, ((1550 + .35 * ws, 1180 - .25 * ws), (1550 + .6 * ws, 1180 - .45 * ws)), "35a8c8", 6)
    c.new_path(); c.arc(1550 + .17 * ws, 1180 - .3 * ws, .14 * ws, math.pi, math.tau)
    c.set_source_rgb(*S.I.C("2a88a8")); c.set_line_width(5); c.stroke()
    box(c, 2250, 860 - 1.6 * P(860), 1.4 * P(860), 1.6 * P(860), "d8d8e0", 30, 2.5)
    sg = P(1100)
    N.plank(c, 300, 1100, 300, 1100 - 1.2 * sg, .07 * sg, "8a6040", 2)
    box(c, 300 - .5 * sg, 1100 - 1.35 * sg, 1.0 * sg, .45 * sg, "f6ecd2", 4, 2)
    label(c, "KAI'S GARDEN", 300, 1100 - 1.08 * sg, (.108 if o.get("inset") else .14) * sg, "4a7a3a")


stage("roof_garden",
      marks=mk(F, dict(left=(300, 1180), bed0_front=(RG_BEDS[0][0], 1150), bed1_front=(RG_BEDS[1][0], 1150), bed2_front=(RG_BEDS[2][0], 1150),
                       between=(925, 1120), front=(1200, 1280)),
               tops={f"bed{i}": (round(bx - 1.2 * P(bg)), round(bx + 1.2 * P(bg)), round(bg - .5 * P(bg))) for i, (bx, bg) in enumerate(RG_BEDS)},
               props=dict(watering_can=(1550, 1180), sign=(300, 1100))),
      walk=dict(floor=[rc(-50, 2450, 955, 1400)],
                block=[(f"bed{i}", round(bx - 1.25 * P(bg)), round(bx + 1.25 * P(bg)), bg - 40, bg + 4) for i, (bx, bg) in enumerate(RG_BEDS)] +
                      [("can", 1540, 1650, 1165, 1184), ("sign", 280, 320, 1090, 1104)]))(_roof_garden)


# ------------------------------------------------------------------ CLASSROOM (board for Ms. Park)
CR_BOARD = (560, 250, 1280, 520)     # x0, y0, w, h of the writing area
CR_DESK = (1960, 1060)
CR_ROWS = [(1080, (420, 900)), (1250, (300, 960))]   # floor y, desk xs (front rows; backs to the camera? no: side rows)


def _classroom(L, o):
    c, f, sk = L.ctx["mid"], L.ctx["far"], L.ctx["sky"]
    grad(sk, 0, 0, W, SEAM, "f4ead2", "eadcbc")
    rect(f, 0, SEAM - 160, W, 160, "c9a77e")
    line(f, ((0, SEAM - 160), (W, SEAM - 160)), "a98a62", 4)
    bx, by, bw, bh = CR_BOARD
    box(f, bx - 30, by - 30, bw + 60, bh + 60, "a8703e", 8, 3)
    box(f, bx, by, bw, bh, "2f5a48", 4, 2.5)
    for k in range(5):                                          # erased chalk smudges
        halo(f, bx + 200 + k * 230, by + 140 + (k % 2) * 160, 120, 40, "ffffff", .07)
    box(f, bx - 20, by + bh + 20, bw + 40, 24, "8a5a30", 4, 2)
    for k in range(3):
        box(f, bx + 80 + k * 60, by + bh + 8, 36, 12, ("ffffff", "f2b733", "f4a3b4")[k], 3, 1)
    box(f, bx + bw - 140, by + bh + 4, 90, 20, "6a6a74", 4, 1.5)                               # eraser
    # windows on the right wall, posters left, clock, flag of world map
    for k in range(2):
        wx = 1960 + k * 220
        box(f, wx, 220, 190, 360, "ffffff", 6, 3)
        grad(f, wx + 12, 232, 166, 336, "7fc8f0", "d4f1fb")
        line(f, ((wx + 95, 232), (wx + 95, 568)), "ffffff", 6)
        line(f, ((wx + 12, 400), (wx + 178, 400)), "ffffff", 6)
    poster(f, 110, 260, 300, 380, "SCIENCE", "35a8c8", "IS FUN")
    wall_frame(f, 160, 700, 200, 130, "landscape", 1)
    wall_clock(f, 1200, 130, 48)
    books_row(f, 1980, SEAM - 170, 9, 3)
    box(f, 1970, SEAM - 170, 400, 14, "8a5a30", 3, 2)
    grad(c, -20, SEAM, W + 40, H - SEAM + 20, "d8b88a", "c49f70")
    floor_lines(c, SEAM, H, "b8946a", step=180)
    # teacher desk (right) with a chair behind it
    dx, dg = CR_DESK
    s = P(dg)
    box(c, dx - .3 * s, dg - .95 * s, .6 * s, .5 * s, "4f6a8a", 6, 2.5)                       # chair back (behind desk)
    shadow(c, dx, dg, 1.0 * s, .28)
    box(c, dx - .8 * s, dg - .76 * s, 1.6 * s, .08 * s, "c99a5e", 3, 2.5)
    box(c, dx - .75 * s, dg - .7 * s, 1.5 * s, .7 * s, "b98a5a", 4, 2.5)
    for k in range(3):
        box(c, dx - .5 * s + k * .12 * s, dg - .95 * s, .1 * s, .18 * s, ("ef8a6b", "f7d77a", "9cbf7a")[k], 2, 1.5)
    oval(c, dx + .4 * s, dg - .82 * s, .1 * s, .06 * s, "e0402a", 1.5)                         # a red tomato on the desk
    # student desks: two rows of side-by-side tables with chairs (front-facing, seats .45 m).
    # Chairs in mid (behind the sitter); desks in NEAR (drawn after the sitter, owner rule).
    dn = L.ctx["near"]
    for g, xs in CR_ROWS:
        s = P(g)
        for x in xs:
            for side in (-1, 1):                                # chairs behind the desk (people sit facing camera)
                cx = x + side * .35 * s
                box(c, cx - .2 * s, g - .95 * s - .3 * s, .4 * s, .45 * s, "ef8a6b", 6, 2)
            for side in (-1, 1):
                cx = x + side * .35 * s
                box(c, cx - .2 * s, g - .3 * s - .46 * s, .4 * s, .06 * s, "e07a5a", 3, 2)      # chair seat
                for k in (-1, 1):
                    box(c, cx + k * .17 * s - .02 * s, g - .3 * s - .42 * s, .04 * s, .42 * s, "8a8a96", 2, 1.5)
            shadow(c, x, g, .8 * s, .25)
            box(dn, x - .75 * s, g - .76 * s, 1.5 * s, .07 * s, "e8d8b8", 3, 2.5)
            box(dn, x - .72 * s, g - .69 * s, 1.44 * s, .3 * s, "d8c8a8", 3, 2)                  # modesty panel
            for k in (-1, 1):
                box(dn, x + k * .68 * s - .025 * s, g - .7 * s, .05 * s, .7 * s, "8a8a96", 2, 2)
            box(dn, x - .3 * s, g - .8 * s, .26 * s, .05 * s, "f7d77a", 2, 1.2)


_cr_seats, _cr_floors, _cr_tops = {}, {}, {}
for _g, _xs in CR_ROWS:
    _s = P(_g)
    for _i, _x in enumerate(_xs):
        _cr_tops[f"desk{_g}_{_i}"] = (round(_x - .75 * _s), round(_x + .75 * _s), round(_g - .76 * _s))
        for _sd, _k in (("l", -1), ("r", 1)):
            key = f"desk{_g}_{_i}{_sd}"
            _cr_seats[key] = (round(_x + _k * .35 * _s), round(_g - .3 * _s - .46 * _s))
            _cr_floors[key] = round(_g - .3 * _s)
_cr_tops["teacher_desk"] = (round(CR_DESK[0] - .8 * P(CR_DESK[1])), round(CR_DESK[0] + .8 * P(CR_DESK[1])), round(CR_DESK[1] - .76 * P(CR_DESK[1])))
stage("classroom",
      marks=mk(F, dict(board=(CR_BOARD[0] + CR_BOARD[2] - 100, 1040), board_left=(640, 1005), teacher=(CR_DESK[0] - 380, 1060),
                       aisle=(1500, 1150), front=(1500, 1290)),
               seats=_cr_seats, seat_floors=_cr_floors, seat_h={k: .46 for k in _cr_seats}, tops=_cr_tops,
               board_rect=CR_BOARD, props=dict(board=(CR_BOARD[0] + CR_BOARD[2] // 2, CR_BOARD[1] + CR_BOARD[3] // 2), chalk=(CR_BOARD[0] + 80, CR_BOARD[1] + CR_BOARD[3] + 14), tomato=(round(CR_DESK[0] + .4 * P(CR_DESK[1])),
                          round(CR_DESK[1] - .82 * P(CR_DESK[1])))),
               note="board text (BEN IS NOT IN CHARGE...) is chalk drawn by the shot inside board_rect (x0, y0, w, h); sitters sit BEHIND the desks "
                    "(chair seat floor = seat_floors, the desk is drawn after the sitter)"),
      walk=dict(floor=ROOM_FLOOR,
                block=[(f"desk{_g}_{_i}", round(_x - .8 * P(_g)), round(_x + .8 * P(_g)), _g - 60, _g + 4) for _g, _xs in CR_ROWS for _i, _x in enumerate(_xs)] +
                      [("teacher_desk", round(CR_DESK[0] - .85 * P(CR_DESK[1])), round(CR_DESK[0] + .85 * P(CR_DESK[1])), CR_DESK[1] - 60, CR_DESK[1] + 4)]))(_classroom)
