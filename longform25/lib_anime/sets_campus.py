"""lib_anime outdoor campus sets (ported from rankzero): academy (gate), courtyard, arena, behind_gym. World metres, see sets_engine."""
import math
import random

import sets_engine as R
from sets_engine import (K, N, S, I, Cam, W, H, WHITE, IVORY, GOLD, GOLD2, VIO, VIO2, LAV, LAV2, NAVY, CRIM, ROSE, MINT, SAND, TOPS, SEAT_M,
                     box_floor, register, sky_layer, stage, rect, poly, oval, line, grad, halo, label, lt, dk, hexmix, fin)

NAMES = ["castle_school", "castle_school:dusk", "campus_yard", "campus_yard+withstudents", "campus_yard+withbus", "arena", "arena+withcrowd+withcapes", "arena:night", "gym_backyard"]
LAYERS = dict(castle_school=dict(bus="yellow school bus parked on the forecourt (off)"),
              campus_yard=dict(bus="school bus on the plaza for the selfie gag (off)", students="far standing / walking students (off)"),
              arena=dict(crowd="spectators in the stand; the seat for the VIP guest stays free (off)", capes="pile of clean capes behind the fence (off)"),
              gym_backyard={})
GRASS = ("7cbc68", "5a9c58")
PAVE = "e9e2f0"


# ------------------------------------------------------------------ shared buildings
def arched(c, xm, h0, wm, hm, z, col, rim=GOLD, on=False, L=None):
    x0, y0 = K.pt(xm - wm / 2, h0, z)
    x1, y1 = K.pt(xm + wm / 2, h0 + hm, z)
    r = (x1 - x0) / 2
    for g, cc, lw in ((max(1.5, .09 * K.pz(z)), rim, 1), (0, col, 1.2)):
        c.new_path(); c.move_to(x0 - g, y0 + g); c.line_to(x0 - g, y1 + r)
        c.arc((x0 + x1) / 2, y1 + r, r + g, math.pi, math.tau); c.line_to(x1 + g, y0 + g); c.close_path()
        fin(c, cc, lw)
    line(c, (((x0 + x1) / 2, y1 + 1), ((x0 + x1) / 2, y0)), rim, max(1., .05 * K.pz(z)))
    line(c, ((x0, (y0 + y1) / 2 + r * .3), (x1, (y0 + y1) / 2 + r * .3)), rim, max(1., .05 * K.pz(z)))
    if on and L:
        L.light("far", (x0 + x1) / 2, (y0 + y1) / 2, .9 * K.pz(z), "ffd27a", .7)


def wing(c, x0, x1, z, hm, floors, L, rng, lit=0., step=3.2, roof=2.6, ww=1.3, skip=None):
    """White palace wing: gold string courses, arched windows, violet mansard roof with dormers."""
    K.box3(c, x0, x1, z, z + 10, 0, hm, WHITE, side="d6cdea")
    a, b = K.pt(x0, 0, z), K.pt(x1, hm, z)
    K.quad(c, x0 - .1, x1 + .1, 0, .7, z - .05, LAV2, 1.4)
    fh = hm / floors
    for k in range(1, floors + 1):
        K.quad(c, x0 - .15, x1 + .15, k * fh - .28, k * fh, z - .05, GOLD if k < floors else lt(GOLD, .1), 1.2)
    p0, p1 = K.pt(x0 - .3, hm, z - .1), K.pt(x1 + .3, hm, z - .1)
    q0, q1 = K.pt(x0 + 1.3, hm + roof, z + 2), K.pt(x1 - 1.3, hm + roof, z + 2)
    poly(c, [p0, p1, q1, q0], VIO, 2)
    line(c, (q0, q1), GOLD, max(2, .12 * K.pz(z)))
    for k in (1, 2, 3):
        u = k / 4
        line(c, ((p0[0] + (q0[0] - p0[0]) * u, p0[1] + (q0[1] - p0[1]) * u), (p1[0] + (q1[0] - p1[0]) * u, p1[1] + (q1[1] - p1[1]) * u)),
             lt(VIO, .18), 1.5, .7)
    n = max(1, int((x1 - x0 - .8) / step))
    st = (x1 - x0) / n
    for k in range(n):
        xm = x0 + (k + .5) * st
        for f in range(floors):
            if skip and f == 0 and skip[0] < xm < skip[1]:
                continue
            on = rng.random() < lit
            arched(c, xm, f * fh + 1.0, ww, fh * .58, z - .02, "ffd98a" if on else "9ca6ee", GOLD, on, L)
        if k % 2 == 0:                                                   # dormer sitting on the roof slope
            xx, yy = K.pt(xm, hm + .5, z + .3)
            p = K.pz(z)
            S.box(c, xx - .5 * p, yy - 1.1 * p, 1.0 * p, 1.2 * p, WHITE, 2, 1.4)
            poly(c, [(xx - .7 * p, yy - 1.05 * p), (xx + .7 * p, yy - 1.05 * p), (xx, yy - 1.75 * p)], VIO2, 1.4)
            oval(c, xx, yy - .5 * p, .27 * p, .27 * p, "9ca6ee", 1.2)


def palace(c, z, L, rng, lit=0., half=34, name=None):
    """Academy main building: wings + colonnaded centre with pediment, crest, gold dome."""
    wing(c, -half, -8.5, z + 2, 11, 3, L, rng, lit)
    wing(c, 8.5, half, z + 2, 11, 3, L, rng, lit)
    # dome (behind the pediment)
    p = K.pz(z + 3)
    K.box3(c, -6.4, 6.4, z + 2.5, z + 10, 13, 23.4, WHITE, side="d6cdea")
    K.quad(c, -6.7, 6.7, 23.0, 23.6, z + 2.4, GOLD, 1.4)
    for k in range(4):
        arched(c, -4.5 + k * 3.0, 18.6, 1.4, 3.4, z + 2.45, "ffd98a" if lit and k % 2 else "9ca6ee", GOLD, bool(lit and k % 2), L)
    x, y = K.pt(0, 25.4, z + 3)
    S.box(c, x - 4.6 * p, y - .4 * p, 9.2 * p, 3.4 * p, WHITE, 2, 1.6)
    for k in range(7):
        rect(c, x - 4.0 * p + k * 1.23 * p, y + .5 * p, .6 * p, 1.7 * p, "ffd98a" if lit and k % 2 else "a9b2f0")
    S.box(c, x - 4.9 * p, y - .7 * p, 9.8 * p, .5 * p, GOLD, 2, 1.4)
    c.new_path(); c.save(); c.translate(x, y - .7 * p); c.scale(4.4 * p, 5.0 * p); c.arc(0, 0, 1, math.pi, math.tau); c.restore(); c.close_path()
    fin(c, GOLD, 2)
    for k in (-.6, -.2, .25, .65):
        c.new_path(); c.save(); c.translate(x, y - .7 * p); c.scale(4.4 * p * abs(k), 5.0 * p)
        if k < 0:
            c.arc(0, 0, 1, math.pi, 1.5 * math.pi)
        else:
            c.arc(0, 0, 1, 1.5 * math.pi, math.tau)
        c.restore(); c.set_source_rgb(*I.C(GOLD2)); c.set_line_width(1.8); c.stroke()
    halo(c, x - 1.6 * p, y - 3.6 * p, 1.6 * p, 1.4 * p, "ffffff", .55)
    S.box(c, x - .8 * p, y - 7.0 * p, 1.6 * p, 1.5 * p, WHITE, 2, 1.4)
    poly(c, [(x - 1.0 * p, y - 7.0 * p), (x + 1.0 * p, y - 7.0 * p), (x, y - 9.2 * p)], VIO, 1.5)
    R.star(c, x, y - 9.8 * p, .6 * p, GOLD, 1.3)
    K.box3(c, -9, 9, z, z + 12, 0, 14.5, WHITE, side="d6cdea")
    K.quad(c, -9.1, 9.1, 0, .8, z - .05, LAV2, 1.4)
    # facade: upper windows, columns, pediment, doors
    for k in range(5):
        on = rng.random() < lit
        arched(c, -6.4 + k * 3.2, 9.2, 1.5, 3.6, z - .03, "ffd98a" if on else "9ca6ee", GOLD, on, L)
    K.quad(c, -9.2, 9.2, 8.0, 8.5, z - .06, GOLD, 1.3)
    for k in range(3):
        xm = -4.6 + k * 4.6
        x0, y0, x1, y1 = K.quad(c, xm - 1.25, xm + 1.25, .9, 5.6, z - .03, "8a6fc4" if k == 1 else "9ca6ee", 1.6)
        c.new_path(); c.arc((x0 + x1) / 2, y0, (x1 - x0) / 2, math.pi, math.tau); c.close_path()
        fin(c, "ffd98a" if lit else "c3caf8", 1.6)
        line(c, (((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)), GOLD, 2.5)
    for xm in (-8.2, -6.6, -2.6, 2.6, 6.6, 8.2):
        R.pillar(c, xm, z - 1.2, 8.0, .42, WHITE, GOLD, .5)
    K.quad(c, -9.4, 9.4, 7.9, 8.6, z - 1.7, WHITE, 1.6)
    K.quad(c, -9.5, 9.5, 8.5, 8.75, z - 1.72, GOLD, 1.3)
    poly(c, [K.pt(-9.6, 14.4, z - .1), K.pt(9.6, 14.4, z - .1), K.pt(0, 18.6, z - .1)], WHITE, 2)
    poly(c, [K.pt(-8.2, 14.75, z - .12), K.pt(8.2, 14.75, z - .12), K.pt(0, 18.2, z - .12)], LAV, 1.6)
    K.quad(c, -9.6, 9.6, 14.2, 14.6, z - .13, GOLD, 1.4)
    xx, yy = K.pt(0, 16.0, z - .2)
    R.crest(c, xx, yy, 1.15 * K.pz(z), VIO)
    if name:
        R.plate(c, 0, 6.9, z - 1.8, 12.5, .95, name, VIO2)
    for k in range(4):
        K.box3(c, -10 + k * .4, 10 - k * .4, z - 4.2 + k * .55, z - .2, k * .22, (k + 1) * .22, "f1ecf8")


def lamp_post(L, layer, xm, z, hm=3.6, on=False):
    c = L.ctx[layer]
    x, y = K.pt(xm, 0, z)
    p = K.pz(z)
    S.shadow(c, x, y, .4 * p, .2)
    S.box(c, x - .14 * p, y - .35 * p, .28 * p, .35 * p, GOLD, 3, 1.5)
    line(c, ((x, y - .3 * p), (x, y - hm * p)), "f3eefb", .1 * p)
    line(c, ((x + .03 * p, y - .3 * p), (x + .03 * p, y - hm * p)), "bfb4dc", .03 * p)
    oval(c, x, y - (hm + .2) * p, .24 * p, .24 * p, "fff6dc", 1.8)
    S.box(c, x - .13 * p, y - hm * p, .26 * p, .09 * p, GOLD, 2, 1.2)
    poly(c, [(x - .12 * p, y - (hm + .4) * p), (x + .12 * p, y - (hm + .4) * p), (x, y - (hm + .62) * p)], GOLD, 1.2)
    if on:
        L.light(layer, x, y - (hm + .2) * p, 1.2 * p, "ffd98a", .95)
        L.light("mid", x, y, 2.4 * p, "ffd98a", .45)


def flowerbed(c, xm, z, wm, dm, seed, cols=(ROSE, "f7e08a", WHITE)):
    rng = random.Random(seed)
    K.box3(c, xm - wm / 2, xm + wm / 2, z, z + dm, 0, .22, "f1ecf8", top="6a5648")
    for _ in range(int(wm * 13)):
        x, y = K.pt(xm + rng.uniform(-.46, .46) * wm, .2, z + rng.uniform(.08, dm - .05))
        p = K.pz(z)
        hh = rng.uniform(.12, .3)
        line(c, ((x, y), (x, y - hh * p)), "4f8f52", max(1.4, .025 * p))
        oval(c, x + .05 * p, y - .06 * p, .07 * p, .035 * p, "6db061", 1, out=False)
        oval(c, x, y - hh * p, .075 * p, .065 * p, rng.choice(cols), 1.1)
        oval(c, x, y - hh * p, .025 * p, .022 * p, GOLD, .6, out=False)


def plaza(c, cam, z0, z1, col=PAVE, tile=2.0, half=60, star_at=None):
    """Pale lavender paving in true perspective with gold inlay lines."""
    y1, y0 = cam.zy(z1), min(H + 20, cam.zy(max(z0, .4)))
    grad(c, -20, y1, W + 40, y0 - y1, dk(col, .08), col)
    zz = math.floor(z1 / tile) * tile
    while zz > max(z0, .8):
        line(c, (cam.pt(-half, 0, zz), cam.pt(half, 0, zz)), dk(col, .14), 1.6, .8)
        zz -= tile
    x = -half
    while x <= half:
        line(c, (cam.pt(x, 0, z1), cam.pt(x, 0, max(z0, .8))), dk(col, .14), 1.6, .8)
        x += tile
    if star_at:
        xm, zc, r = star_at
        for rr, cc, lw in ((r, GOLD, 2), (r * .93, LAV2, 1.5), (r * .84, "f7f3fc", 1.5)):
            poly(c, [cam.pt(xm + math.cos(k * math.tau / 60) * rr, 0, zc + math.sin(k * math.tau / 60) * rr) for k in range(60)], cc, lw)
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            q = r * (.78 if i % 2 == 0 else .34)
            pts.append(cam.pt(xm + math.cos(a) * q, 0, zc - math.sin(a) * q))
        poly(c, pts, GOLD, 2)


def lawn(c, cam, z0, z1, x0=-120, x1=120, seed=1, tufts=60):
    pts = [cam.pt(x0, 0, z1), cam.pt(x1, 0, z1), cam.pt(x1, 0, z0), cam.pt(x0, 0, z0)]
    ys = [q[1] for q in pts]
    c.save(); R.path_of(c, pts); c.clip()
    grad(c, -20, min(ys), W + 40, max(ys) - min(ys) + 1, GRASS[1], GRASS[0])
    # mown stripes
    n = 0
    zz = z1
    while zz > max(z0, 1):
        if n % 2 == 0:
            K.hquad(c, x0, x1, max(zz - 2.2, z0), zz, 0, lt(GRASS[0], .14), 0, .35, out=False)
        zz -= 2.2; n += 1
    rng = random.Random(seed)
    for _ in range(tufts):
        xm, z = rng.uniform(max(x0, -22), min(x1, 22)), rng.uniform(max(z0, 1.2), z1)
        x, y = cam.pt(xm, 0, z)
        p = cam.pz(z)
        for d in (-.05, 0, .05):
            line(c, ((x + d * p, y), (x + d * 1.8 * p, y - .12 * p)), dk(GRASS[0], .18), max(1.2, .015 * p))
    c.restore()
    line(c, (pts[0], pts[1]), dk(GRASS[1], .15), 2)


def low_wall(c, x0, x1, z, step=2.4, bars=1.7):
    """White wall with gold-tipped railing (campus fence), base on the ground."""
    K.box3(c, x0, x1, z, z + .3, 0, .55, WHITE, top="ffffff")
    K.quad(c, x0, x1, .5, .58, z - .01, GOLD, 1.2)
    p = K.pz(z)
    xm = x0 + .15
    while xm < x1:
        a, b = K.pt(xm, .55, z + .15), K.pt(xm, bars, z + .15)
        line(c, (a, b), VIO2, max(1.6, .035 * p))
        poly(c, [(b[0] - .05 * p, b[1]), (b[0] + .05 * p, b[1]), (b[0], b[1] - .16 * p)], GOLD, .8)
        xm += .28
    K.quad(c, x0, x1, bars - .16, bars - .1, z + .14, VIO2, 1)
    xm = x0
    while xm <= x1 + .01:
        K.box3(c, xm - .2, xm + .2, z - .05, z + .35, 0, bars + .1, WHITE)
        K.quad(c, xm - .26, xm + .26, bars + .1, bars + .24, z - .07, GOLD, 1.2)
        xm += step * 1.5


# ================================================================== ACADEMY (gate + floating towers)
AC = Cam(860, 2.2, 1000)
AC_GATE = 13.0


@stage("castle_school")
def _academy(L, o):
    """The grand school from outside: white-gold gate, forecourt, path, palace and floating towers."""
    tod = o["tod"]
    lit = .0 if tod == "day" else .55
    rng = random.Random(3)
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    with AC.on():
        sky_layer(L, tod, AC.yv, seed=4, sun=lambda t: (420, 210, 58) if t == "day" else (330, 640, 80),
                  clouds=[(330, 800, 820, 330), (1180, 760, 700, 240), (1960, 810, 900, 380), (2350, 560, 420, 130)])
        # Heroville skyline + hills
        x = -40
        while x < W + 40:
            bw, bh = rng.uniform(50, 110), rng.uniform(30, 120)
            S.box(f, x, 842 - bh, bw, bh + 40, rng.choice(("cbc4ee", "b9b2e4", "dcd4f4")), 2, 1)
            for j in range(int(bh / 18)):
                for i in range(int(bw / 16)):
                    if rng.random() < .4:
                        rect(f, x + 6 + i * 16, 850 - bh + j * 18, 6, 8, "ffd98a" if lit else "f6f3ff")
            x += bw + rng.uniform(4, 26)
        N.canopy(f, -60, W + 60, 872, 806, 5, cols=("5a9a6a", "6fae72", "4a8662"), trunks=False)
        lawn(f, AC, 40, 160, seed=2, tufts=0)
        # floating towers, biggest at the sides so the centre keeps the palace dome free
        for xm, z, h0, wm, hm, rf, sd in ((-19, 88, 34, 6, 13, 7, 8), (21, 92, 37, 6, 12, 7, 9), (-52, 70, 25, 8, 15, 8, 1), (48, 66, 22, 8.5, 15, 8, 2),
                                         (-26.5, 52, 20, 5, 9, 5, 3), (25.5, 50, 23, 4.6, 8, 4.6, 4)):
            R.tower(f, xm, z, h0, wm, hm, rf, L, lit, sd, rock=True, banner=(VIO, CRIM, ROSE)[sd % 3])
        palace(f, 58, L, rng, lit)
        # lawn, path, trees
        lawn(c, AC, AC_GATE, 53.6, seed=3)
        K.hquad(c, -3.4, 3.4, AC_GATE, 53.7, .01, PAVE, 1.6)
        for s in (-1, 1):
            K.hquad(c, s * 3.4 - .12, s * 3.4 + .12, AC_GATE, 53.7, .02, GOLD, 1)
        zz = 52
        while zz > AC_GATE:
            line(c, (AC.pt(-3.4, .01, zz), AC.pt(3.4, .01, zz)), dk(PAVE, .12), 1.4); zz -= 2
        for z in (46, 38, 31, 25, 20):
            for s in (-1, 1):
                if z in (38, 25):
                    lamp_post(L, "mid", s * 4.6, z, 3.6, lit > 0)
                else:
                    R.tree_round(c, s * (8.5 if z != 20 else 10), z, 6.5, int(z * s))
        for s in (-1, 1):
            flowerbed(c, s * 6.0, 17.0, 3.4, 1.0, 5 + s)
            K.bench(c, s * 7.4, 22, 1.8, WHITE, GOLD2)
        # fence + gate
        low_wall(c, -40, -3.6, AC_GATE, 2.4)
        low_wall(c, 3.6, 40, AC_GATE, 2.4)
        gate_posts(L, c, AC_GATE, lit)
        # forecourt
        plaza(c, AC, .5, AC_GATE - .1, star_at=(0, 7.6, 2.4))
        for s in (-1, 1):
            R.planter(c, s * 4.6, 11.8, 1.7, 3 + s)
            lamp_post(L, "mid", s * 5.9, 10.2, 3.8, lit > 0)
        sign_stone(c, -8.4, 11.4)
        K.bike_rack(c, 11.9, 12.0, 4, ((CRIM, 1), ("8fc7a8", -1)), GOLD2)
        K.bench(c, 7.9, 11.2, 2.0, WHITE, GOLD2)
        K.bin_(c, 9.5, 11.3, VIO, .8, .45)
        # near dressing: blossom tree + hedge at the frame edges
        R.blossom(n, -6.6, 6.0, 5.6, 12)
        flowerbed(n, 5.4, 4.2, 2.2, .8, 9)
        bc = L.layer("bus", off=True)
        K.school_bus(bc, -4.4, 10.4, 1)


def gate_posts(L, c, z, lit):
    """Two marble piers, an arch with the academy name, crest, and both leaves thrown open (rotated on their hinges)."""
    p = K.pz(z)
    # leaves: hinged at the inner pier faces, opened inwards by ~75 degrees
    for s in (-1, 1):
        hx, a = s * 2.55, math.radians(74)
        pts = []
        for u in (0, 1):
            xm, zz = hx - s * math.cos(a) * 2.4 * u, z + .2 + math.sin(a) * 2.4 * u
            pts.append((xm, zz))
        for k in range(9):
            u = k / 8
            xm, zz = pts[0][0] + (pts[1][0] - pts[0][0]) * u, pts[0][1] + (pts[1][1] - pts[0][1]) * u
            top = 2.7 + .5 * u
            line(c, (K.pt(xm, .08, zz), K.pt(xm, top, zz)), VIO2, max(2.5, .06 * K.pz(zz)))
            b = K.pt(xm, top, zz)
            poly(c, [(b[0] - 4, b[1]), (b[0] + 4, b[1]), (b[0], b[1] - 11)], GOLD, 1)
        for hh in (.12, 1.2, 2.5):
            line(c, (K.pt(pts[0][0], hh, pts[0][1]), K.pt(pts[1][0], hh, pts[1][1])), GOLD, 4)
    for s in (-1, 1):
        K.box3(c, s * 3.15 - .6, s * 3.15 + .6, z - .4, z + .7, 0, 4.6, WHITE, side="d6cdea")
        K.box3(c, s * 3.15 - .75, s * 3.15 + .75, z - .55, z + .85, 0, .5, "f6f2fb")
        K.quad(c, s * 3.15 - .7, s * 3.15 + .7, 4.35, 4.6, z - .5, GOLD, 1.4)
        x, y = K.pt(s * 3.15, 3.0, z - .41)
        R.crest(c, x, y, .42 * p, VIO)
        lx, ly = K.pt(s * 3.15, 1.5, z - .42)
        S.box(c, lx - .12 * p, ly - .3 * p, .24 * p, .5 * p, "fff2c8", 4, 1.6)
        S.box(c, lx - .16 * p, ly - .36 * p, .32 * p, .08 * p, GOLD, 2, 1.2)
        if lit:
            L.light("mid", lx, ly, 1.3 * p, "ffd98a", .9)
    # arch beam with name
    pts_o, pts_i = [], []
    for k in range(31):
        a = math.pi - math.pi * k / 30
        pts_o.append(K.pt(math.cos(a) * 3.75, 4.6 + math.sin(a) * 2.6, z - .1))
        pts_i.append(K.pt(math.cos(a) * 2.55, 4.6 + math.sin(a) * 1.35, z - .1))
    poly(c, pts_o + pts_i[::-1], WHITE, 2.4)
    R.outline(c, pts_i, GOLD, .12 * p)
    R.outline(c, pts_o, GOLD, .12 * p)
    # name along the arch
    arc_text(c, "WHATIFVILLE SCHOOL", [K.pt(math.cos(a) * 3.13, 4.6 + math.sin(a) * 1.9, z - .12) for a in
                                     (math.pi - math.pi * k / 200 for k in range(201))], .6 * p, VIO2)
    x, y = K.pt(0, 7.6, z - .15)
    R.star(c, x, y, .5 * p, VIO, 2.4)


def arc_text(c, text, pts, size, col, track=.05):
    """Text centred on a polyline, letter by letter by arc length."""
    d = [0.]
    for q0, q1 in zip(pts, pts[1:]):
        d.append(d[-1] + math.hypot(q1[0] - q0[0], q1[1] - q0[1]))
    adv = [R.tw(c, ch, size) + track * size for ch in text]
    s0 = (d[-1] - sum(adv)) / 2
    for ch, w in zip(text, adv):
        m = s0 + w / 2
        k = max(1, next((i for i, v in enumerate(d) if v >= m), len(d) - 1))
        (xa, ya), (xb, yb) = pts[max(0, k - 3)], pts[min(len(pts) - 1, k + 3)]
        x, y = pts[k]
        c.save(); c.translate(x, y); c.rotate(math.atan2(yb - ya, xb - xa))
        c.select_font_face("Nunito", 0, 1); c.set_font_size(size)
        c.move_to(-w / 2, size * .35); c.set_source_rgb(*I.C(col)); c.show_text(ch); c.restore()
        s0 += w


def sign_stone(c, xm, z):
    K.box3(c, xm - 1.5, xm + 1.5, z, z + .5, 0, 1.25, WHITE)
    K.quad(c, xm - 1.6, xm + 1.6, 1.25, 1.38, z - .05, GOLD, 1.4)
    p = K.pz(z)
    R.plate(c, xm, .2, z - .02, 2.7, .9, "", VIO2)
    x, y = K.pt(xm, .78, z - .03)
    R.fit(c, "WELCOME TO", x, y, 2.4 * p, .3 * p, "fff2cc")
    x, y = K.pt(xm, .42, z - .03)
    R.fit(c, "OUR SCHOOL", x, y, 2.4 * p, .3 * p, WHITE)


register("castle_school", AC, dict(gate_front=(0, 10.4), gate=(0, 13.0), host=(1.3, 11.0), hero=(-1.8, 7.0), front_l=(-3.0, 6.4), front_c=(0, 6.0),
                             front_r=(3.0, 6.4), path=(0, 19), path_far=(0, 36), door=(0, 52.5), bench_side=(6.6, 10.5), kid_l=(-4.9, 9.0)),
         [[(-10.4, 12.7), (10.2, 12.7), (5, 4.9), (4.0, 4.9), (4.0, 1.4), (-3.4, 1.4), (-4, 5.4)], [(-2.4, 14.2), (2.4, 14.2), (2.4, 12.4), (-2.4, 12.4)],
          [(-3.4, 53.4), (3.4, 53.4), (3.4, 13.8), (2.4, 13.8), (-2.4, 13.8), (-3.4, 13.8)]],
         [("planter_l", -4.9, -4.3, 11.5, 12.1), ("planter_r", 4.3, 4.9, 11.5, 12.1), ("bench", 6.8, 9.0, 10.9, 11.6), ("bin", 9.2, 9.8, 11.2, 11.8), ("sign", -10.0, -6.8, 11.3, 11.9),
          ("lamp_l", -6.1, -5.7, 10.0, 10.4), ("lamp_r", 5.7, 6.1, 10.0, 10.4)],
         seats=dict(bench_l=(7.35, 11.2, "front"), bench_r=(8.45, 11.2, "front")),
         doors=dict(gate=AC.door(0, AC_GATE, 5.1, 5.9), palace=AC.door(0, 57.9, 2.5, 5.6)),
         rects=dict(sky=(520, 0, 1360, 420), name_arch=AC.rect(-3.75, 3.75, 4.6, 7.2, AC_GATE)),
         props=dict(crest_l=AC.P2(-3.15, 3.0, 12.6), bus_door=AC.P2(-4.4 + 3.2, 0, 10.4)),
         note="Gate leaves are baked wide open (hinged, on the ground). Walk through the gate on x = 0. bus layer: school bus, wheels at z 10.4.")


# ================================================================== COURTYARD (sky room, the girl's poster)
CY = Cam(900, 2.0, 1000)
CY_POSTER = (-5.2, 9.4)                                                  # centre xm, z of the poster stand
CY_PR = (-5.2 - 1.25, -5.2 + 1.25, 1.05, 4.55)                            # poster rectangle, world


def rosie_poster(c):
    """Big festival poster on a two-leg stand: ROSIE / YOUNGEST FLIER / GRAND FINAL OPENING SHOW (icon: winged pink star)."""
    xm, z = CY_POSTER
    x0_, x1_, h0, h1 = CY_PR
    p = K.pz(z)
    for s in (-1, 1):
        K.box3(c, xm + s * 1.2 - .08, xm + s * 1.2 + .08, z, z + .12, 0, 4.75, GOLD)
        K.box3(c, xm + s * 1.2 - .3, xm + s * 1.2 + .3, z - .25, z + .35, 0, .14, WHITE)
    S.shadow(c, *K.pt(xm, 0, z), 1.6 * p, .2)
    K.quad(c, x0_ - .09, x1_ + .09, h0 - .09, h1 + .09, z - .02, GOLD, 2.2)
    x0, y0, x1, y1 = K.quad(c, x0_, x1_, h0, h1, z - .03, "f7b6cf", 1.6)
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, y0 + h * .36
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    grad(c, x0, y0, w, h * .66, "7c6fe0", "f9b9d0")
    for k in range(14):
        a = k * math.tau / 14
        poly(c, [(cx, cy), (cx + math.cos(a) * h, cy + math.sin(a) * h), (cx + math.cos(a + .2) * h, cy + math.sin(a + .2) * h)], "ffffff", 0, .16,
             out=False)
    for dx, dy, r in ((-.36, .2, .1), (-.24, .23, .13), (.3, .22, .12), (.42, .2, .1), (.12, .25, .1), (-.06, .25, .1)):
        oval(c, cx + dx * w, cy + dy * h + h * .04, r * w, r * w * .7, "fff4fa", 1, out=False)
    c.restore()
    r = w * .2
    for s in (-1, 1):
        for k in range(4):
            a = .55 - k * .3
            tip = (cx + s * math.cos(a) * r * (2.0 - k * .22), cy - math.sin(a) * r * 1.7)
            poly(c, [(cx + s * r * .3, cy - r * .1 + k * r * .16), (tip[0], tip[1] - r * .1), (tip[0] - s * r * .1, tip[1] + r * .16),
                     (cx + s * r * .3, cy + r * .2 + k * r * .16)], WHITE, 1.4)
    R.star(c, cx, cy, r * 1.0, "f0508c", 2)
    R.star(c, cx, cy, r * .55, "ffd0e2", 1)
    R.fit(c, "GRAND FINAL", cx, y0 + h * .095, w * .8, h * .07, "fff2cc")
    rect(c, x0 + 1, y0 + h * .62, w - 2, h * .38 - 1, "4a2a78")
    line(c, ((x0, y0 + h * .62), (x1, y0 + h * .62)), GOLD, 4)
    R.fit(c, "ROSIE", cx, y0 + h * .755, w * .86, h * .15, "ffd0e2")
    R.fit(c, "YOUNGEST CHAMPION", cx, y0 + h * .845, w * .86, h * .075, WHITE)
    R.fit(c, "GRAND FINAL SHOW", cx, y0 + h * .93, w * .88, h * .062, "fff2cc")


@stage("campus_yard")
def _courtyard(L, o):
    """Inner courtyard: arcade palace, two near towers, star plaza, winged fountain, poster stand; clear sky for flight loops."""
    tod = o["tod"]
    lit = 0. if tod == "day" else .5
    rng = random.Random(12)
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    with CY.on():
        sky_layer(L, tod, CY.yv, seed=9, sun=lambda t: (1880, 170, 54) if t == "day" else (2020, 650, 80),
                  clouds=[(420, 800, 700, 300), (1220, 840, 980, 260), (2100, 790, 720, 330)], streaks=3)
        for xm, z, h0, wm, hm, rf, sd in ((-30, 95, 46, 6, 12, 7, 5), (39, 90, 40, 6.5, 13, 7, 6), (24, 120, 44, 6, 12, 7, 7)):
            R.tower(f, xm, z, h0, wm, hm, rf, L, lit, sd, rock=True, banner=(VIO, ROSE, CRIM)[sd % 3])
        lawn(f, CY, 40, 160, tufts=0)
        wing(f, -48, -16, 44, 10.5, 3, L, rng, lit, 3.2)
        wing(f, 16, 48, 44, 10.5, 3, L, rng, lit, 3.2)
        wing(f, -16.5, 16.5, 42, 9.0, 2, L, rng, lit, 3.3, 2.2, 1.7)
        # arcade walk in front of the middle wing
        for k in range(11):
            R.pillar(f, -15 + k * 3, 39.5, 3.6, .3, WHITE, GOLD, .4)
        K.box3(f, -16.5, 16.5, 39, 42, 3.6, 4.3, WHITE)
        K.quad(f, -16.6, 16.6, 4.2, 4.45, 38.95, GOLD, 1.2)
        R.plate(f, 0, 3.65, 38.9, 9.5, .52, "WHATIFVILLE SCHOOL", VIO2)
        lawn(c, CY, 14, 39, seed=5)
        K.hquad(c, -3, 3, 14, 39, .01, PAVE, 1.4)
        for s in (-1, 1):                                                # tall ground towers framing the sky
            R.tower(c, s * 25.5, 30, 0, 6.4, 19, 8, L, lit, 20 + s, rows=5, banner=(VIO if s < 0 else CRIM))
            for z, x in ((34, 9), (27, 11.5), (21, 8.2)):
                R.tree_round(c, s * x, z, 5.6, int(z + s * 3))
            K.hedge3(c, min(s * 3.6, s * 16), max(s * 3.6, s * 16), 15.2, .7, "5fa263")
            flowerbed(c, s * 8.4, 13.9, 5.0, .9, 30 + s)
            lamp_post(L, "mid", s * 3.9, 14.4, 3.6, lit > 0)
        plaza(c, CY, .5, 13.8, star_at=(0, 7.4, 3.0))
        fountain(c, 5.9, 11.6)
        K.bench(c, -10.4, 11.9, 2.0, WHITE, GOLD2)
        K.bench(c, 10.2, 11.0, 2.0, WHITE, GOLD2)
        rosie_poster(c)
        R.planter(c, -8.3, 10.2, 1.5, 6)
        R.planter(c, 8.3, 10.4, 1.5, 7)
        K.bin_(c, 11.9, 11.4, VIO, .8, .45)
        # pennant line between the lamp posts (low, never in the flight sky)
        K.pennants(c, -3.9, 3.9, 14.3, 3.75, (ROSE, GOLD, VIO, WHITE), .4, 16, .3)
        # near edge planter boxes
        flowerbed(n, -4.9, 3.6, 2.0, .7, 40)
        flowerbed(n, 4.95, 3.6, 2.0, .7, 41)
        st = L.layer("students", off=True)
        r2 = random.Random(8)
        for xm, z, ps, fc in ((1.9, 33, "walk", -.4), (-1.4, 31, "stand", .5), (1.2, 26, "walk", .4), (-2.4, 20, "stand", .4), (-1.5, 19.6, "stand", -.5),
                              (2.3, 13.3, "stand", .6), (3.0, 13.1, "stand", -.6)):
            R.kid(st, xm, z, r2, ps, face=fc)
        bc = L.layer("bus", off=True)
        K.school_bus(bc, 2.2, 9.0, -1)


def fountain(c, xm, z):
    """Dry-drawn stone fountain (water still, jets are FX): basin, stem, gold winged star."""
    p = K.pz(z)
    x, y = K.pt(xm, 0, z)
    S.shadow(c, x, y + .1 * p, 2.0 * p, .22)
    for r, h0, h1, col in ((1.75, 0, .5, WHITE), (.8, 1.0, 1.28, WHITE)):
        yb, yt = K.pt(xm, h0, z)[1], K.pt(xm, h1, z)[1]
        rr, ry = r * p, r * p * (K.EYE - h1) / z * 1.2
        ry = max(4, ry)
        if h0:
            S.box(c, x - .16 * p, yb - .75 * p, .32 * p, .8 * p, "e6dff2", 3, 1.6)
        poly(c, [(x - rr, yt), (x + rr, yt), (x + rr * (.97 if not h0 else .35), yb), (x - rr * (.97 if not h0 else .35), yb)], col, 2)
        oval(c, x, yt, rr, ry, "ffffff", 2)
        oval(c, x, yt + 1, rr * .9, ry * .8, "8fa6f0", 1.4)
        oval(c, x - rr * .3, yt, rr * .3, ry * .25, "ffffff", 1, .5, out=False)
        line(c, ((x - rr, yt + 7), (x + rr, yt + 7)), GOLD, 3)
    yy = K.pt(xm, 1.28, z)[1]
    line(c, ((x, yy), (x, yy - .7 * p)), GOLD2, .07 * p)
    for s in (-1, 1):
        for k in range(3):
            poly(c, [(x + s * .1 * p, yy - (.8 - k * .08) * p), (x + s * (.75 - k * .12) * p, yy - (1.35 - k * .22) * p),
                     (x + s * (.6 - k * .1) * p, yy - (.95 - k * .16) * p)], "fff4d0", 1.4)
    R.star(c, x, yy - .9 * p, .36 * p, GOLD, 1.8)


register("campus_yard", CY, dict(center=(0, 7.4), hero=(-1.2, 6.2), left=(-3.2, 7.0), right=(3.0, 6.8), front=(0, 4.9), poster=(-3.5, 8.6),
                               kid_a=(1.8, 9.6), kid_b=(3.2, 10.0), kid_c=(-1.8, 11.4), back=(0, 13.0), path=(0, 24), arcade=(0, 38),
                               goat=(4.0, 8.3)),
         [[(-11, 13.6), (11.6, 13.6), (5.2, 4.4), (3.9, 4.4), (3.9, 1.4), (-3.9, 1.4), (-3.9, 4.4), (-5.2, 4.4)],
          [(-3, 38.6), (3, 38.6), (3, 13.2), (-3, 13.2)]],
         [("poster", -6.8, -3.7, 9.1, 9.8), ("fountain", 4.1, 7.7, 9.8, 13.4), ("bench_l", -11.5, -9.3, 11.6, 12.2), ("bench_r", 9.1, 11.3, 10.7, 11.3),
          ("planter_l", -8.6, -8.0, 9.9, 10.5), ("planter_r", 8.0, 8.6, 10.1, 10.7)],
         seats=dict(bench_l1=(-10.9, 11.9, "front"), bench_l2=(-9.9, 11.9, "front"), bench_r1=(9.7, 11.0, "front"), bench_r2=(10.7, 11.0, "front")),
         rects=dict(poster=CY.rect(*CY_PR, CY_POSTER[1] - .03), flight_sky=(420, 40, 1560, 640)),
         props=dict(fountain_top=CY.P2(5.9, 1.25, 11.6), bus_grip=CY.P2(2.2, .45, 9.0)), z_main=7.4,
         note="flight_sky = free sky for loops. bus layer = 10 m bus on z 9.0 (lift it as a layer). Poster text is baked; rects.poster for inserts.")


# ================================================================== TRAINING ARENA (side view of the test lanes)
AR = Cam(600, 2.6, 1040)
AR_FENCE = 7.9
AR_WALL = 5.6                                                            # x of the target wall (its left face is hit)
AR_ROWS = 7
AR_SCREEN = (-3.2, 3.2, 6.55, 9.0, 20.4)                                    # live screen rectangle, world


def row_zh(k):
    return 12.4 + k * .95, .35 + k * .48


@stage("arena")
def _arena(L, o):
    """Training arena: two test lanes running left to right, target wall, lane fence, stand with a front row, live screen."""
    tod, night = o["tod"], o["tod"] == "night"
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    rng = random.Random(31)
    L.night_k = .3
    with AR.on():
        sky_layer(L, tod, AR.yv, seed=14, sun=lambda t: (330, 120, 46) if t == "day" else (300, 130, 40),
                  clouds=[(250, 420, 700, 260), (1400, 330, 760, 200), (2250, 430, 700, 300)], streaks=3)
        for xm, z, h0, wm, hm, rf, sd in ((-52, 100, 18.5, 4.4, 7.5, 4, 1), (44, 100, 18, 4.4, 7.5, 4, 2)):
            R.tower(f, xm, z, h0, wm, hm, rf, L, .5 if night else 0, sd, rock=True, banner=(CRIM, VIO)[sd % 2])
        # stand: back wall, stepped rows with seats, side walls
        zt, ht = row_zh(AR_ROWS - 1)
        K.quad(f, -26, 26, 0, ht + 2.0, zt + 1.0, "ded6f0", 2)
        K.quad(f, -26, 26, ht + 1.85, ht + 2.1, zt + .98, GOLD, 1.4)
        for k in range(14):                                              # wall panels behind the last row
            xm = -24 + k * 3.7
            K.quad(f, xm - .75, xm + .75, ht + .5, ht + 1.65, zt + .97, VIO if k % 2 else VIO2, 1.4)
            R.star(f, *K.pt(xm, ht + 1.08, zt + .96), .38 * K.pz(zt), GOLD, 1.2)
        for k in reversed(range(AR_ROWS)):
            z, h_ = row_zh(k)
            K.box3(f, -26, 26, z - .35, z + .6, h_ - .48 if k else 0, h_, "efe9f6", top="e2daf0", side="cfc6e4")
            seat_row(f, z, h_, k)
        # aisles (stairs) over the rows
        for xa in (-8.3, 8.3):
            for k in range(AR_ROWS):
                z, h_ = row_zh(k)
                K.box3(f, xa - .55, xa + .55, z - .37, z + .6, h_ - .48 if k else 0, h_, "fff6dc", top="f4e4b8")
        cr = L.layer("crowd", under=True, off=True)
        r2 = random.Random(5)
        for k in reversed(range(AR_ROWS)):
            z, h_ = row_zh(k)
            sit_crowd(cr, z, h_, r2, k)
        # roof on gold masts with flood lights
        for xm in (-17, -9.6, 9.6, 17):
            line(f, (K.pt(xm, ht + 1.6, zt + .9), K.pt(xm, 9.4, zt + .9)), "cfc6e4", 9)
        poly(f, [K.pt(-26, 9.1, zt + 1.4), K.pt(26, 9.1, zt + 1.4), K.pt(24, 10.3, 14.5), K.pt(-24, 10.3, 14.5)], "f6f2fb", 2)
        poly(f, [K.pt(-24, 10.3, 14.5), K.pt(24, 10.3, 14.5), K.pt(24, 10.75, 14.5), K.pt(-24, 10.75, 14.5)], VIO, 2)
        for k in range(24):
            xm = -23.5 + k * 2.04
            R.star(f, *K.pt(xm, 10.52, 14.45), .16 * K.pz(14.5), GOLD, .8)
        for xm in (-13, -4.6, 4.6, 13):
            x, y = K.pt(xm, 10.1, 14.6)
            S.box(f, x - 46, y, 92, 20, "3a3266", 4, 1.6)
            for q in range(4):
                oval(f, x - 33 + q * 22, y + 11, 8, 7, "fff8dc", 1)
            if night and abs(xm) < 5:
                L.light("far", x, y + 14, 170, "cfc4ff", .45)
        for k in range(-13, 14):                                         # roof ribs, violet stripes and hanging pennant banners
            line(f, (K.pt(k * 2, 9.1, zt + 1.4), K.pt(k * 1.9, 10.3, 14.5)), "d8cfe8", 3)
        for u in (.33, .66):
            zz, hh = zt + 1.4 + (14.5 - zt - 1.4) * u, 9.1 + 1.2 * u
            K.quad(f, -26, 26, hh - .05, hh + .05, zz, GOLD if u < .5 else VIO, 1)
        for xm in (-11.6, -6.6, 6.6, 11.6):
            R.hang_banner(f, xm, 9.6, 16.5, 1.1, 2.2, VIO if abs(xm) > 9 else CRIM, "star")
        if night:                                                        # one warm work light on lane 1
            L.light("mid", *AR.pt(-1.6, 0, 6.3), 620, "ffcf8a", .3)
            L.light("mid", *AR.pt(AR_WALL, 1.5, 6.3), 330, "ffb070", .32)
        # live screen in the middle, hung from the roof front
        x0, x1, h0, h1, zs = AR_SCREEN
        for xm in (x0 + .7, x1 - .7):
            line(f, (K.pt(xm, h1, zs), K.pt(xm, 9.9, zs)), "8a80b0", 6)
        R.screen(f, 0, h0, zs, x1 - x0, h1 - h0, .1)
        # track + lanes
        grad(c, -20, AR.zy(11.7), W + 40, 60, "b7a8d8", "c9bce4")
        poly(c, [AR.pt(-60, 0, 11.9), AR.pt(60, 0, 11.9), AR.pt(60, 0, AR_FENCE), AR.pt(-60, 0, AR_FENCE)], "d9cfec", 0, out=False)
        for q in range(-30, 30):
            line(c, (AR.pt(q * 1.2, 0, 11.9), AR.pt(q * 1.2, 0, AR_FENCE)), "c4b8de", 1.6)
        for z in (9.0, 10.2, 11.2):
            line(c, (AR.pt(-60, 0, z), AR.pt(60, 0, z)), "c4b8de", 1.6)
        K.box3(c, -60, 60, 11.75, 11.95, 0, .75, WHITE)                          # wall in front of the stand
        K.quad(c, -60, 60, .7, .78, 11.74, GOLD, 1.2)
        for k in range(-9, 10):
            K.quad(c, k * 2.6 - 1.0, k * 2.6 + 1.0, .14, .6, 11.73, VIO if k % 2 else "7d6ac8", 1.2)
        # lanes: far lane 5.4-7.6, near lane 2.9-5.1 (rubber red-clay violet), white lines, numbers
        for z0, z1, cc in ((5.35, 7.75, "c98a78"), (2.75, 5.15, "cf9482"), (.5, 2.55, "c98a78")):
            poly(c, [AR.pt(-60, 0, z1), AR.pt(60, 0, z1), AR.pt(60, 0, z0), AR.pt(-60, 0, z0)], cc, 0, out=False)
            rr = random.Random(int(z0 * 10))
            for _ in range(260):
                x, y = AR.pt(rr.uniform(-9, 9), 0, rr.uniform(z0, z1))
                oval(c, x, y, 3.2, 1.5, dk(cc, .14) if rr.random() < .6 else lt(cc, .2), 1, .6, out=False)
        for z in (7.75, 5.25, 2.65):
            K.hquad(c, -60, 60, z - .06, z + .06, .005, WHITE, 0, out=False)
        for z0, z1, num in ((5.35, 7.65, "1"), (2.75, 5.1, "2")):
            K.hquad(c, -3.15, -3.0, z0, z1, .006, GOLD, 0, out=False)                 # throw line
            for q in range(1, 5):
                K.hquad(c, -3 + q * 1.9, -2.95 + q * 1.9, z0 + .1, z1 - .1, .006, WHITE, 0, .7, out=False)
            x, y = AR.pt(-4.4, 0, (z0 + z1) / 2)
            c.save(); c.translate(x, y); c.scale(1, .42)
            label(c, num, 0, 30, 150, WHITE); c.restore()
        for q in range(1, 5):                                            # distance numbers beside the throw line grid
            x, y = AR.pt(-2.98 + q * 1.9, 0, 5.62)
            c.save(); c.translate(x + 26, y); c.scale(1, .42); label(c, str(q * 2), 0, 0, 62, WHITE); c.restore()
        for q in range(3):                                               # gold chevrons = throwing direction
            pts = [AR.pt(-1.9 + q * .5 + dx, .01, 4.0 + dz) for dx, dz in ((0, -.55), (.22, -.55), (.62, 0), (.22, .55), (0, .55), (.4, 0))]
            poly(c, pts, GOLD, 1.4, .9)
        # target wall on the right, thick block with rings on its left face
        target_wall(c, night)
        # left end: equipment (weights rack, cones, hydrant-style extinguishers) on the far side
        K.box3(c, -7.2, -5.6, 8.7, 9.3, 0, .9, "e6dff2")
        for k in range(4):
            x, y = K.pt(-6.95 + k * .38, .9, 8.9)
            p = K.pz(8.9)
            oval(c, x, y - .13 * p, .13 * p, .13 * p, (CRIM, GOLD, VIO, MINT)[k], 1.6)
        for xm in (-8.6, 4.6):
            fire_ext(c, xm, 11.2 if xm > 0 else 9.0)
        for xm in (-.1, 1.85, 3.75):
            cone(c, xm, 5.2)
        # fence between lane 1 and the walkway (people with feet behind it are drawn before this front)
        fr = L.front(AR.zy(AR_FENCE))
        fence(fr, -13, 5.2, AR_FENCE)
        cp = L.layer("capes", under=False, off=True)
        cape_pile(cp, -.35, 8.35)
        R.LAYER_Z.setdefault("arena", {})["capes"] = AR.fl(8.35)


def seat_row(c, z, h_, k):
    """Folding seats of one row (empty, .30 m high)."""
    xm = -25.6
    p = K.pz(z)
    while xm < 25.6:
        if not (abs(abs(xm) - 8.3) < .85):
            x, y = K.pt(xm, h_, z + .2)
            if -60 < x < W + 60:
                S.box(c, x - .23 * p, y - .8 * p, .46 * p, .46 * p, VIO if (int(xm * 2) + k) % 7 else "8d7ad0", 4, 1.3)
                S.box(c, x - .22 * p, y - .34 * p, .44 * p, .09 * p, dk(VIO, .15), 2, 1)
                rect(c, x - .03 * p, y - .27 * p, .06 * p, .27 * p, "b6abd6")
        xm += .62


def sit_crowd(c, z, h_, rng, k):
    """Seated spectators of one row (R.kid sit); row 0 keeps the seat at x = 2.2 free for the VIP guest."""
    xm = -25.6
    while xm < 25.6:
        if not (abs(abs(xm) - 8.3) < .85) and rng.random() < .88 and not (k == 0 and abs(xm - 2.2) < .9):
            if -60 < K.pt(xm, h_, z)[0] < W + 60:
                R.kid(c, xm, z, rng, "sit", face=rng.uniform(-.25, .25), h0=h_)
        xm += .62


def fence(c, x0, x1, z):
    p = K.pz(z)
    for hh in (.35, .7, 1.0):
        K.quad(c, x0, x1, hh - .025, hh + .025, z, GOLD if hh == 1.0 else WHITE, 1.4)
    xm = x0
    while xm <= x1 + .01:
        K.quad(c, xm - .045, xm + .045, 0, 1.06, z - .01, WHITE, 1.6)
        K.quad(c, xm - .13, xm + .13, 0, .05, z - .02, "cfc6e4", 1.2)
        xm += 1.3


def cone(c, xm, z):
    x, y = K.pt(xm, 0, z)
    p = K.pz(z)
    S.shadow(c, x, y, .22 * p, .2)
    S.box(c, x - .17 * p, y - .05 * p, .34 * p, .06 * p, "e0602a", 2, 1.4)
    poly(c, [(x - .12 * p, y - .05 * p), (x + .12 * p, y - .05 * p), (x + .03 * p, y - .42 * p), (x - .03 * p, y - .42 * p)], "f0733a", 1.6)
    poly(c, [(x - .085 * p, y - .18 * p), (x + .085 * p, y - .18 * p), (x + .06 * p, y - .28 * p), (x - .06 * p, y - .28 * p)], WHITE, 1)


def fire_ext(c, xm, z):
    x, y = K.pt(xm, 0, z)
    p = K.pz(z)
    K.quad(c, xm - .22, xm + .22, 0, 1.35, z + .05, WHITE, 1.6)
    S.box(c, x - .1 * p, y - .62 * p, .2 * p, .56 * p, CRIM, .07 * p, 1.6)
    line(c, ((x, y - .62 * p), (x, y - .7 * p)), "2a2a34", .05 * p)
    line(c, ((x, y - .7 * p), (x + .12 * p, y - .6 * p), (x + .12 * p, y - .35 * p)), "2a2a34", .03 * p)
    x2, y2 = K.pt(xm, 1.1, z + .04)
    R.fit(c, "FIRE", x2, y2, .36 * p, .16 * p, CRIM)


def target_wall(c, night):
    x0, z0, z1, hh = AR_WALL, 4.2, 7.6, 3.4
    K.box3(c, x0, x0 + 1.2, z0, z1, 0, hh, "cbbfe2", top="efe9f8", side="e8e0f4")
    for k in range(1, 5):
        K.sidequad(c, x0 - .01, z0, z1, k * .68 - .02, k * .68 + .02, "cfc4e4", 0, out=False)
    for z in (z0 + 1.15, z0 + 2.3, z0 + 3.45):
        line(c, (K.pt(x0 - .01, 0, z), K.pt(x0 - .01, hh, z)), "cfc4e4", 2)
    K.sidequad(c, x0 - .02, z0, z1, hh - .16, hh, GOLD, 1.4)
    for zc in (6.35,):
        for r, cc in ((.95, "3a3266"), (.86, WHITE), (.64, CRIM), (.42, WHITE), (.2, GOLD)):
            pts = [K.pt(x0 - .03, 1.5 + math.sin(a * math.tau / 36) * r, zc + math.cos(a * math.tau / 36) * r) for a in range(36)]
            poly(c, pts, cc, 1.5)
        rng = random.Random(int(zc * 10))
        for _ in range(9 if night else 4):                                # old scorch marks
            a, q = rng.uniform(0, math.tau), rng.uniform(.2, 1.2)
            x, y = K.pt(x0 - .04, 1.5 + math.sin(a) * q, zc + math.cos(a) * q * .8)
            halo(c, x, y, rng.uniform(14, 34), rng.uniform(26, 60), "2a1a20", .4)


def cape_pile(c, xm, z):
    """Folded clean capes on a small trolley behind the fence."""
    K.box3(c, xm - .45, xm + .45, z - .25, z + .25, .3, .36, "cfc6e4")
    p = K.pz(z)
    for s in (-1, 1):
        x, y = K.pt(xm + s * .36, .08, z - .2)
        line(c, (K.pt(xm + s * .4, .1, z - .2), K.pt(xm + s * .4, .32, z - .2)), "8a80b0", .04 * p)
        oval(c, x + s * .03 * p, y, .07 * p, .07 * p, "2a2a34", 1.4)
    for k, cc in enumerate((CRIM, GOLD, ROSE, VIO, MINT, "ef8a6b")):
        x, y = K.pt(xm, .36 + k * .085, z - .2)
        w = (.4 - (k % 2) * .03) * p
        S.box(c, x - w, y - .085 * p, 2 * w, .09 * p, cc, .04 * p, 1.6)
        line(c, ((x - w * .8, y - .04 * p), (x + w * .6, y - .04 * p)), dk(cc, .2), 1.4)


register("arena", AR, dict(rival=(-2.2, 6.5), rival_near=(-2.2, 4.0), hero=(-.9, 8.4), hero_safe=(-5.0, 10.6), friend=(1.6, 9.2), host=(3.6, 9.6),
                           lane2=(0, 4.0), train_ben=(-.2, 6.6), wait_l=(-4.6, 6.6), judge=(3.0, 10.6), front=(0, 3.2)),
         [[(-13, 11.6), (13, 11.6), (10, 8.05), (-10, 8.05)], [(-9.6, 7.75), (5.4, 7.75), (5.4, 4.7), (3.3, 2.6), (-3.3, 2.6)]],
         [("fence", -13, 5.2, 7.88, 7.93), ("wall", 5.6, 6.8, 4.2, 7.6), ("rack", -7.2, -5.6, 8.7, 9.3), ("ext_l", -8.85, -8.35, 8.9, 9.1),
          ("ext_r", 4.35, 4.85, 11.1, 11.3)],
         rects=dict(screen=AR.rect(*AR_SCREEN), target=(AR.P2(5.57, 0, 7.3)[0], AR.P2(5.57, 2.45, 5.4)[1],
                                                       AR.P2(5.57, 0, 5.4)[0] - AR.P2(5.57, 0, 7.3)[0], AR.P2(5.57, .55, 5.4)[1] - AR.P2(5.57, 2.45, 5.4)[1])),
         props=dict(target=AR.P2(5.57, 1.5, 6.35), capes=AR.P2(-.35, .87, 8.15), throw_line=AR.P2(-3.07, 0, 6.5)),
         front_row=dict(dad=AR.P2(2.2, row_zh(0)[1] + SEAT_M, row_zh(0)[0]) + (AR.P2(2.2, row_zh(0)[1], row_zh(0)[0])[1], round(1.71 * AR.pz(row_zh(0)[0])))),
         z_main=6.5,
         note="the rival stands on lane 1 (z 6.5), the hero behind the fence (z 8.4): true distance 2.3 m, inside the 3 m rule. front_row.dad = "
              "(x, seat y, feet y, hs): his seat stays free in the crowd layer. rects.screen = live picture. crowd and capes are layers (OFF).")


# ================================================================== BEHIND THE GYM (corner view: vanishing point on the right)
BG = Cam(600, 2.0, 1000, vx=1900)
BG_X, BG_Z = -2.6, 7.6                                                   # building corner


@stage("gym_backyard")
def _behind_gym(L, o):
    """Back wall of the gym with a corner on the right: talk in front of the wall, listener hidden around the corner."""
    tod = o["tod"]
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    rng = random.Random(77)
    pt = BG.pt
    with BG.on():
        sky_layer(L, tod, BG.yv, seed=21, sun=lambda t: (2150, 150, 48), clouds=[(1750, 500, 620, 300), (2330, 540, 520, 240)], streaks=2)
        R.tower(f, 9, 62, 15, 5, 9, 5, L, 0, 3, rock=True, banner=VIO)
        N.canopy(f, 1500, W + 60, 640, 540, 6, cols=("5a9a6a", "6fae72", "4a8662"), trunks=False)
        lawn(f, BG, 18, 90, tufts=0)
        wing(f, 1.5, 24, 34, 9, 2, L, rng, 0, 3.2)
        for xm, z in ((3.2, 25), (7.6, 22), (-.2, 28)):
            R.tree_round(f, xm, z, 5.5, int(z))
        K.box3(f, -4, 40, 19, 19.3, 0, 1.0, WHITE)
        K.quad(f, -4, 40, 1.0, 1.12, 18.95, GOLD, 1.2)
        # ground: paved yard, grass strip along the side
        plaza(c, BG, .5, 18, "ddd4e8", 1.6)
        poly(c, [pt(3.0, .01, 18), pt(14, .01, 18), pt(14, .01, .8), pt(3.0, .01, .8)], GRASS[0], 2)
        for z in (15.5, 12, 9.0):
            K.bush3(c, 4.2, z, 1.6, .95, int(z), ("5fa263", "79b96c", "4c8a56"), (ROSE, WHITE))
        # the gym: front wall x -20..BG_X at BG_Z, side wall going back
        K.sidequad(c, BG_X, BG_Z, 17.5, 0, 6.2, "cabfdf", 2.2)
        for z in (9.3, 11.6, 13.9):
            K.sidequad(c, BG_X + .01, z, z + 1.3, 3.2, 4.7, GOLD, 1.6)
            K.sidequad(c, BG_X + .02, z + .08, z + 1.22, 3.28, 4.62, "8d97e6", 1.2)
        K.sidequad(c, BG_X + .01, BG_Z, 17.5, 0, .5, "a698c6", 1.6)
        K.sidequad(c, BG_X + .01, BG_Z, 17.5, 5.7, 6.2, GOLD, 1.6)
        K.quad(c, -20, BG_X, 0, 6.2, BG_Z, "efe9f5", 2.4)
        brick(c, -16, BG_X, 0.5, 5.7, BG_Z, rng)
        K.quad(c, -20, BG_X, 0, .5, BG_Z - .01, "b8abd6", 1.6)
        K.quad(c, -20, BG_X + .12, 5.7, 6.3, BG_Z - .03, GOLD, 2)
        K.quad(c, BG_X - .35, BG_X + .01, 0, 5.7, BG_Z - .02, WHITE, 1.8)          # corner stone strip
        for k in range(9):
            K.quad(c, BG_X - (.55 if k % 2 else .35), BG_X + .01, .5 + k * .58, 1.04 + k * .58, BG_Z - .025, WHITE, 1.4)
        # wall furniture
        for xm in (-13.6, -10.6, -4.6):
            K.quad(c, xm - .75, xm + .75, 3.1, 4.6, BG_Z - .02, GOLD, 1.8)
            K.quad(c, xm - .67, xm + .67, 3.18, 4.52, BG_Z - .03, "9ca6ee", 1.4)
            for q in (-.22, .22):
                line(c, (pt(xm + q, 3.18, BG_Z - .03), pt(xm + q, 4.52, BG_Z - .03)), GOLD, 4)
        R.swing_door(c, -8.4, BG_Z - .03, 1.7, 2.35, "8a6fc4", glass=False)
        line(c, (pt(-8.4, 0, BG_Z - .05), pt(-8.4, 2.35, BG_Z - .05)), dk("8a6fc4", .3), 3)
        R.plate(c, -8.4, 2.68, BG_Z - .05, 1.7, .4, "GYM", NAVY)
        x, y = pt(-8.4, 3.12, BG_Z - .1)
        p = K.pz(BG_Z)
        poly(c, [(x - .3 * p, y), (x + .3 * p, y), (x + .2 * p, y - .22 * p), (x - .2 * p, y - .22 * p)], GOLD, 1.6)
        # drain pipe, vents, tap with bucket
        xx, _ = pt(-6.4, 0, BG_Z)
        rect(c, xx - 8, pt(0, 5.7, BG_Z)[1], 16, pt(0, .1, BG_Z)[1] - pt(0, 5.7, BG_Z)[1], "bdb1d8")
        for hh in (1.2, 2.8, 4.4):
            K.quad(c, -6.52, -6.28, hh, hh + .1, BG_Z - .04, "9a8cbc", 1.2)
        for xm in (-12.1,):
            K.quad(c, xm - .5, xm + .5, 1.6, 2.2, BG_Z - .02, "a89ac8", 1.6)
            for k in range(5):
                line(c, (pt(xm - .42, 1.68 + k * .11, BG_Z - .03), pt(xm + .42, 1.68 + k * .11, BG_Z - .03)), "8678ac", 3)
        # recycling bins, ball cage, bench, mats, planters
        ball_cage(c, -11.5, 6.8)
        seats, _ = K.bench(c, -4.7, 7.0, 1.9, WHITE, GOLD2)
        K.box3(c, -7.1, -6.0, 6.9, 7.5, 0, .5, CRIM); K.box3(c, -7.05, -6.05, 6.92, 7.5, .5, .85, VIO)
        R.planter(c, -10.0, 7.1, 1.4, 3)
        chalk(c)
        # hopscotch-like painted court lines
        K.hquad(c, -12, 2.6, 4.05, 4.15, .01, WHITE, 0, .8, out=False)
        K.hquad(c, -8.0, -7.9, 2, 4.1, .01, WHITE, 0, .8, out=False)
        # near: hedge corner left, basketball post foot right
        flowerbed(n, -8.15, 3.75, 1.6, .7, 71)


def brick(c, x0, x1, h0, h1, z, rng):
    seen = set()
    for _ in range(80):
        r_ = rng.randint(0, int((h1 - h0) / .26) - 1)
        q = rng.randint(0, int((x1 - x0) / .56) - 2)
        if {(r_, q), (r_, q - 1), (r_, q + 1)} & seen:
            continue
        seen.add((r_, q))
        xm, hh = x0 + q * .56 + (.28 if r_ % 2 else 0), h0 + .26 * r_
        if xm + .5 < x1 - .6:
            K.quad(c, xm, xm + .5, hh + .03, hh + .22, z - .005, "e2d9ee", 1, .9)


def chalk(c):
    """Chalk hopscotch on the paving (flat on the ground)."""
    sq = [(0, 0), (0, 1), (-.5, 2), (.5, 2), (0, 3), (-.5, 4), (.5, 4)]
    for n_, (dx, k) in enumerate(sq):
        xm, z0 = 1.2 + dx * .62, 3.6 + k * .55
        pts = [K.pt(xm + a, .01, z0 + b) for a, b in ((-.3, 0), (.3, 0), (.3, .52), (-.3, .52))]
        R.outline(c, pts, ("ffffff", "f7b6cf", "fff0b0")[n_ % 3], 4, True)
        x, y = K.pt(xm, .01, z0 + .1)
        c.save(); c.translate(x, y); c.scale(1, .45); label(c, str(n_ + 1), 0, 0, .27 * K.pz(z0), "ffffff"); c.restore()


def ball_cage(c, xm, z):
    p = K.pz(z)
    rng = random.Random(4)
    K.box3(c, xm - .6, xm + .6, z - .35, z + .35, 0, .12, "b6abd6")
    for _ in range(11):
        x, y = K.pt(xm + rng.uniform(-.44, .44), .12 + rng.uniform(.13, .8), z - .3)
        oval(c, x, y, .13 * p, .13 * p, rng.choice(("ef8a4a", WHITE, CRIM, GOLD)), 1.6)
    for k in range(7):
        a = xm - .6 + k * .2
        line(c, (K.pt(a, .1, z - .35), K.pt(a, 1.05, z - .35)), "8a80b0", 3)
    for k in range(5):
        zz = z - .35 + k * .175
        line(c, (K.pt(xm + .6, .1, zz), K.pt(xm + .6, 1.05, zz)), "8a80b0", 3)
    for hh in (.12, .58, 1.05):
        line(c, (K.pt(xm - .6, hh, z - .35), K.pt(xm + .6, hh, z - .35), K.pt(xm + .6, hh, z + .35)), "8a80b0", 4)
    for s in (-1, 1):
        x, y = K.pt(xm + s * .5, .06, z - .33)
        oval(c, x, y, .06 * p, .06 * p, "2a2a34", 1.2)


register("gym_backyard", BG, dict(friend=(-8.2, 5.7), hero=(-5.2, 5.7), girl_hidden=(-1.55, 9.6), girl_step=(-1.2, 7.4), friend_exit=(-.6, 5.6), front=(-5.6, 4.6),
                                door=(-8.4, 7.1), far_side=(-1.2, 13)),
         [[(-13.6, 6.3), (-10.8, 6.0), (-9.4, 7.45), (-2.6, 7.45), (2.8, 7.45), (2.8, 2.2), (-3.9, 2.2), (-6.5, 4.0)],
          [(-2.4, 17), (2.8, 17), (2.8, 7.3), (-2.4, 7.3)]],
         [("bench", -5.75, -3.65, 6.75, 7.4), ("mats", -7.1, -6.0, 6.9, 7.5), ("cage", -12.1, -10.9, 6.45, 7.15), ("planter", -10.3, -9.7, 6.8, 7.4),
          ],
         seats=dict(bench_l=(-5.2, 7.0, "front"), bench_r=(-4.2, 7.0, "front")), doors=dict(gym=BG.door(-8.4, BG_Z, 1.7, 2.35)),
         rects=dict(corner=(BG.P2(BG_X, 0, BG_Z)[0], BG.P2(0, 6.2, BG_Z)[1], BG.P2(BG_X, 0, 17.5)[0] - BG.P2(BG_X, 0, BG_Z)[0], 700)),
         note="the friend and the hero are exactly 3.0 m apart (z 5.7). girl_hidden is around the corner: out of their sight, seen by the camera; hover her .5 m up. "
              "Vanishing point x = 1900, so use RS.ppm / circle_pts, never x-symmetry.")
