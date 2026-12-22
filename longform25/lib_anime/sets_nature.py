"""lib_anime NATURE sets (sets helper 2026-12-22): park_lake, forest_path, beach, mountain_cliff, reef. World metres, see sets_engine."""
import math
import random

import sets_engine as R
import la_nature as N
from sets_engine import (K, S, I, Cam, W, H, WHITE, GOLD, VIO, CRIM, ROSE, MINT, SEAT_M, box_floor, register, sky_layer, stage,
                         rect, poly, oval, line, grad, lt, dk, halo, hexmix)

NAMES = ["park_lake", "park_lake:dusk", "park_lake:night", "park_lake+withpeople", "forest_path", "forest_path:dusk", "forest_path:night",
         "beach", "beach:dusk", "beach:night", "mountain_cliff", "mountain_cliff:dusk", "mountain_cliff:night", "mountain_cliff:storm",
         "reef", "reef:night"]
LAYERS = dict(park_lake=dict(ducks="three ducks on the water (ON): slide the layer in x", people="far walkers on the path (off)"),
              forest_path=dict(fireflies="glowing dots (off; good at dusk / night)"),
              beach=dict(sailboat="small sailing boat on the horizon (ON): slide in x", people="far bathers (off)"),
              mountain_cliff=dict(birds="flock in the valley (ON): slide in x", campfire="flames on the fire ring (off)"),
              reef=dict(fish="shoal left (ON): slide in x", fish2="shoal right, swims the other way (ON)", bubbles="bubble columns (ON): slide up"))
LIT = ("dusk", "night", "storm", "red")


def lz(name, layer, cam, z):
    R.LAYER_Z.setdefault(name, {})[layer] = cam.fl(z)


def meadow(c, z0, z1, top, bot, seed, tufts=240, xm=14, flowers=()):
    """Ground from z1 (far) to z0 with grass tufts and small flowers scaled by depth."""
    K.ground_band(c, z0, z1, top, bot)
    rg = random.Random(seed)
    for _ in range(tufts):
        z = z0 + (z1 - z0) * rg.random() ** 1.7
        x, y = K.pt(rg.uniform(-1, 1) * min(xm, z * 1.25), 0, z); p = K.pz(z)
        if flowers and rg.random() < .22:
            line(c, ((x, y), (x, y - .1 * p)), dk(bot, .2), max(1, .012 * p)); oval(c, x, y - .12 * p, .035 * p, .03 * p, rg.choice(flowers), 1, out=False)
        else:
            for k in (-1, 0, 1):
                line(c, ((x + k * .03 * p, y), (x + k * .06 * p, y - (.1 - .02 * abs(k)) * p)), rg.choice((dk(bot, .14), lt(top, .18))), max(1, .014 * p))


def ridge(c, z, h0, amp, col, seed, step=60, snow=None, foot=None):
    """Mountain or hill line on depth z, from h0 +- amp metres; foot = screen y of its base."""
    rg = random.Random(seed)
    ph = [rg.uniform(0, 6.3) for _ in range(4)]
    pts = []
    for x in range(-60, W + 61, step):
        u = x / W * 6.3
        h = h0 + amp * (.55 * math.sin(u * 1.1 + ph[0]) + .3 * math.sin(u * 2.7 + ph[1]) + .15 * math.sin(u * 6.1 + ph[2]))
        pts.append((x, K.pt(0, h, z)[1]))
    poly(c, pts + [(W + 60, foot or K.zy(z)), (-60, foot or K.zy(z))], col, 2)
    return pts


def peak(c, x, base, w, h, col, seed, snow=True):
    """One jagged mountain with a shaded side and a snow cap (screen px)."""
    rg = random.Random(seed)
    L_ = [(x - w / 2 + w / 2 * u + rg.uniform(-.02, .02) * w, base - h * u + rg.uniform(-.03, .03) * h) for u in (0, .22, .45, .7, .88)]
    R_ = [(x + w / 2 * (1 - u) + rg.uniform(-.02, .02) * w, base - h * u + rg.uniform(-.03, .03) * h) for u in (.86, .66, .42, .2, 0)]
    top = (x, base - h)
    poly(c, L_ + [top] + R_, col, 2.5)
    mid = [(x + w * .05, base - h * .7), (x - w * .04, base - h * .45), (x + w * .06, base - h * .2), (x + w * .02, base)]
    poly(c, [top] + R_ + mid[::-1], dk(col, .14), 0, out=False)
    if snow:
        poly(c, [L_[3], L_[4], top, R_[0], R_[1], (x + w * .1, base - h * .6), (x + w * .05, base - h * .72), (x - w * .02, base - h * .58), (x - w * .07, base - h * .7)], "f6faff", 1.8)
        poly(c, [top, R_[0], R_[1], (x + w * .1, base - h * .6), (x + w * .05, base - h * .72)], "cfdcee", 0, out=False)


def log_seat(c, xm, z, ln=1.7, r=.15):
    """Fallen trunk to sit on: top at SEAT_M."""
    p = K.pz(z); x, y = K.pt(xm, SEAT_M - r, z)
    K.fshadow(c, xm, z - .05, ln, .24)
    for s in (-1, 1):
        a, b = K.pt(xm + s * ln * .3, 0, z); oval(c, a, b - .02 * p, .16 * p, .05 * p, "7a5638", 2)
    S.box(c, x - ln / 2 * p, y - r * p, ln * p, 2 * r * p, "9a7048", r * p * .8, 2.5)
    for k in range(3):
        line(c, ((x - ln * .42 * p, y - r * p * (.45 - k * .5)), (x + ln * .36 * p, y - r * p * (.4 - k * .5))), "7a5638", 2, .8)
    oval(c, x + ln / 2 * p, y, r * .6 * p, r * p, "dcb98a", 2.2); oval(c, x + ln / 2 * p, y, r * .3 * p, r * .55 * p, "b98f60", 1.4)


# ================================================================== PARK WITH LAKE
PL = Cam(560, 1.8, 1080)
PL_SHORE = 10.5


def park_lamp(L, layer, xm, z, on):
    c = L.ctx[layer] if isinstance(layer, str) else layer
    p = K.pz(z); x, y = K.pt(xm, 0, z)
    K.fshadow(c, xm, z, .5, .2)
    S.box(c, x - .1 * p, y - .22 * p, .2 * p, .22 * p, "3a5048", 4, 2); line(c, ((x, y - .2 * p), (x, y - 2.7 * p)), "3a5048", .07 * p)
    S.box(c, x - .15 * p, y - 3.05 * p, .3 * p, .36 * p, "ffe9a8" if on else "eef4f0", 6, 2.2)
    poly(c, [(x - .22 * p, y - 3.03 * p), (x + .22 * p, y - 3.03 * p), (x, y - 3.26 * p)], "3a5048", 2)
    line(c, ((x, y - 3.03 * p), (x, y - 2.7 * p)), "3a5048", 2)
    if on and isinstance(layer, str):
        L.light(layer, x, y - 2.87 * p, 1.3 * p, "ffd98a", .9); L.light("mid", x, y, 2.4 * p, "ffd98a", .4)


def duck(c, x, y, s, d=1, col="fdfbf6", head="3f8a5a"):
    line(c, ((x - .5 * s, y + .06 * s), (x + .55 * s, y + .06 * s)), "dff4fa", 2.5, .8)
    oval(c, x, y - .1 * s, .36 * s, .17 * s, col, 2); poly(c, [(x - d * .3 * s, y - .16 * s), (x - d * .5 * s, y - .28 * s), (x - d * .22 * s, y - .02 * s)], col, 1.8)
    oval(c, x - d * .04 * s, y - .12 * s, .19 * s, .09 * s, dk(col, .16), 1.4)
    line(c, ((x + d * .28 * s, y - .16 * s), (x + d * .32 * s, y - .34 * s)), head, .13 * s); oval(c, x + d * .34 * s, y - .4 * s, .12 * s, .11 * s, head, 1.8)
    poly(c, [(x + d * .44 * s, y - .43 * s), (x + d * .6 * s, y - .37 * s), (x + d * .44 * s, y - .35 * s)], "f0a63a", 1.4); oval(c, x + d * .37 * s, y - .42 * s, .022 * s, .025 * s, "1d1d26", 1, out=False)


@stage("park_lake")
def _park(L, o):
    """City park at a lake: bench, lamps, path, big tree, dock with a rowing boat, far shore with hills and a pavilion."""
    tod = o["tod"]; f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    L.night_k = .36
    on = tod in LIT
    with PL.on():
        hz = PL.yv
        sky_layer(L, tod, hz, seed=71, sun=(1720, 170, 50) if tod == "day" else ((1500, hz - 60, 70) if tod in ("dusk", "sunrise") else ((1720, 150, 48) if tod == "night" else None)))
        ridge(f, 420, 34, 16, "a9cbb8", 3); ridge(f, 260, 13, 7, "8fbd8a", 5)
        ys = K.zy(75)                                                    # far shore
        for k in range(23):
            xm = -78 + k * 7.2 + (k * 37 % 5)
            K.tree3(f, xm, 78, hm=8 + (k * 53 % 5), seed=k, cols=(("6a9f5c", "86b872", "578a4c"), ("7aa860", "98c07c", "648f50"))[k % 2])
        K.box3(f, 22, 30, 76, 80, 0, .5, "e8e0d0")                       # pavilion
        for k in range(5):
            K.quad(f, 22.6 + k * 1.65, 23.0 + k * 1.65, .5, 4, 76, WHITE, 1.2)
        poly(f, [K.pt(21, 4, 76), K.pt(31, 4, 76), K.pt(26, 7.6, 76)], CRIM, 2)
        yb = K.zy(PL_SHORE)
        grad(f, -20, ys, W + 40, yb - ys + 20, "8fd0e6", "3f9cc4")
        line(f, ((-20, ys), (W + 20, ys)), "5f8f5c", 5)
        rg = random.Random(7)
        for k in range(70):
            u = rg.random() ** 1.4; y = ys + 6 + (yb - ys - 10) * u; x = rg.uniform(0, W); w = (20 + 100 * u) * rg.uniform(.5, 1.2)
            line(f, ((x, y), (x + w, y)), "d3f0f8", 1.5 + 2.5 * u, .65)
        if tod in ("dusk", "night", "sunrise"):                          # sun / moon path after the grade
            sx, col = (1500, "ffd99a") if tod != "night" else (1720, "fff3cf")

            def path(L_):
                for k in range(11):
                    y = ys + 6 + k * (yb - ys - 14) / 11; line(L_.ctx["far"], ((sx - 24 - k * 7, y), (sx + 24 + k * 7, y)), col, 2.5 + k * .3, .8)
            L.post.append(path)
        # dock and rowing boat (right)
        K.fshadow(f, 5.2, 10.6, 2.2, .2)
        for xm in (4.3, 6.1):
            for z in (11.2, 13, 15):
                a = K.pt(xm, .32, z); b = K.pt(xm, -.25, z); line(f, (a, b), "7a5638", .14 * K.pz(z))
        K.box3(f, 4.2, 6.2, 10.3, 15.4, .12, .24, "b98a5a", top="d0a06c")
        for k in range(12):
            z = 10.5 + k * .42; line(f, (K.pt(4.2, .24, z), K.pt(6.2, .24, z)), "a87848", 2)
        bx, by = K.pt(1.6, 0, 13.2); p = K.pz(13.2)
        line(f, ((bx + 1.2 * p, by - .3 * p), K.pt(4.3, .3, 13)), "8a6a55", 2.5)
        poly(f, [(bx - 1.35 * p, by - .42 * p), (bx + 1.35 * p, by - .42 * p), (bx + 1.05 * p, by), (bx - 1.05 * p, by)], CRIM, 2.5)
        oval(f, bx, by - .42 * p, 1.34 * p, .13 * p, "8a5236", 2.2)
        for u in (-.5, .3):
            S.box(f, bx + u * p, by - .5 * p, .24 * p, .14 * p, "e0b27a", 2, 1.4)
        line(f, ((bx - 1.2 * p, by - .3 * p), (bx + 1.2 * p, by - .3 * p)), "fff4dc", 4); line(f, ((bx - 1.25 * p, by + 3), (bx + 1.25 * p, by + 3)), "d3f0f8", 4)
        dl = L.layer("ducks", under=True)
        for xm, z, s in ((-3.4, 14.5, 1.0), (-2.2, 13.4, 1.0), (-4.7, 13.0, .8)):
            x, y = K.pt(xm, 0, z); duck(dl, x, y, s * .75 * K.pz(z), 1, *(("d9c4a4", "8a6446") if s < 1 else ("e6ded2", "3f8a5a")))
        # bank, lawn, path
        meadow(c, .8, PL_SHORE, "9ccb68", "74ad4c", 8, 260, flowers=("fff4dc", "f7d77a", "f4a3b4"))
        line(c, ((-20, yb), (W + 20, yb)), "5c8f44", 5)
        K.hquad(c, -60, 60, 4.5, 6.2, .0, "e6d2ac", 2.5)
        for _ in range(120):
            x, y = K.pt(rg.uniform(-7, 7), 0, rg.uniform(4.6, 6.1)); oval(c, x, y, 6, 2.6, rg.choice(("d2ba90", "f2e4c6")), 1, .8, out=False)
        K.hquad(c, 4.3, 6.1, 6.2, PL_SHORE, .0, "e6d2ac", 0, out=False)
        for k in range(26):                                              # reeds along the bank (not in front of the dock)
            xm = -9.5 + k * .5 + (k % 3) * .1
            if xm > 3.7:
                break
            if k % 5 == 4 or -5.2 < xm < -1.2:
                continue
            x, y = K.pt(xm, 0, PL_SHORE - .1); p = K.pz(PL_SHORE)
            for j in range(3):
                hh = (.45 + .13 * ((k * 7 + j * 3) % 4)) * p; tx = x + (j - 1) * .09 * p
                line(c, ((x + (j - 1) * .04 * p, y), (tx, y - hh)), "5f9150", 3)
                if j == 1:
                    oval(c, tx, y - hh, 4.5, 13, "7a4e34", 1, out=False)
        # big tree left, bench, bin, lamps
        K.tree3(c, -4.9, 7.6, hm=6.2, seed=4, cols=("5f9e4c", "84ba62", "4c883e"))
        R.bush(c, 7.9, 8.4, 2.0, 1.0, 5, flowers=("f4a3b4", "fff4dc")); R.bush(c, -8.0, 8.0, 1.8, .9, 6)
        park_lamp(L, "mid", 3.0, 7.0, on)
        K.bench(c, 0, 7.0, 2.0, "b9804e", "3a5048")
        K.bin_(c, 1.75, 7.0, "3f7a5c", .7, .45)
        park_lamp(L, "mid", -7.2, 6.7, on)
        if not o["empty"]:
            K.hquad(c, 2.6, 4.7, 3.35, 4.2, .0, CRIM, 2.2)               # picnic
            for k in range(4):
                line(c, (K.pt(2.9 + k * .5, 0, 3.36), K.pt(2.9 + k * .5, 0, 4.19)), "fff4dc", 7, .85)
            line(c, (K.pt(2.6, 0, 3.75), K.pt(4.7, 0, 3.75)), "fff4dc", 6, .85)
            K.box3(c, 3.9, 4.4, 3.75, 4.05, 0, .27, "c98d5a", top="dba870"); x, y = K.pt(4.15, .27, 3.8); p = K.pz(3.8)
            c.new_path(); c.arc(x, y, .19 * p, math.pi, 0); c.set_source_rgb(*I.C("8a5a36")); c.set_line_width(.035 * p); c.stroke()
            x, y = K.pt(3.2, 0, 3.8); oval(c, x, y - 5, .13 * p, .045 * p, WHITE, 2); oval(c, x, y - 16, .05 * p, .05 * p, CRIM, 1.8)
        # near flowers at the lower left corner
        for k in range(7):
            x = 20 + k * 52; hh = 70 + (k * 37 % 50)
            line(n, ((x, H + 5), (x + 8, H - hh)), "4c883e", 6); oval(n, x + 8, H - hh, 17, 15, ("f4a3b4", "fff4dc", "f7d77a")[k % 3], 2); oval(n, x + 8, H - hh, 6, 5, "e0a03a", 1.2)
        pl = L.layer("people", under=False, off=True); lz("park_lake", "people", PL, 5.9)
        rp = random.Random(3)
        for xm in (-6.4, -5.7, 6.3):
            R.kid(pl, xm, 5.9, rp, "stand", hm=1.7)


register("park_lake", PL, dict(center=(0, 3.7), left=(-2.3, 3.7), right=(2.1, 4.4), path_l=(-3.6, 5.2), path_r=(3.8, 5.2), bench_side=(-1.4, 6.6), bank=(-2.2, 9.7), dock=(5.2, 9.6), front=(-.5, 2.9), exit_l=(-8, 5.3), exit_r=(8, 5.3)),
         [box_floor(12, 1.4, 10.2)], [("tree", -5.4, -4.4, 7.2, 8.0), ("bench", -1.0, 1.0, 6.75, 7.25), ("bin", 1.5, 2.0, 6.8, 7.2), ("lamp_r", 2.85, 3.15, 6.9, 7.1), ("lamp_l", -7.35, -7.05, 6.6, 6.8),
                                      ("picnic", 2.6, 4.7, 3.35, 4.2), ("bush_r", 6.9, 8.9, 8.0, 8.8), ("bush_l", -8.9, -7.1, 7.6, 8.4)],
         seats=dict(bench_l=(-.66, 7.0, "front"), bench_c=(0, 7.0, "front"), bench_r=(.66, 7.0, "front")), props=dict(water=PL.P2(-2.5, 0, 14), boat=PL.P2(1.6, .3, 13.2), picnic=PL.P2(3.6, 0, 3.8)),
         framings=dict(bench=(1200, 700, 900), lake=(1500, 580, 1100), dock=(1650, 660, 900)), z_main=3.7, note="Water starts behind z 10.5. ducks layer: move 5-10 px/s. The bench is on the lawn right behind the path.")


# ================================================================== FOREST PATH
FP = Cam(600, 1.75, 1080)


def path_x(z):
    """Centre line of the winding path (world m)."""
    return .9 * math.sin((z - 3.2) * .42) * min(1, z / 6)


def trunk(c, xm, z, wd, col="7d5b42", seed=0, moss=True):
    p = K.pz(z); x, y = K.pt(xm, 0, z); w = wd * p
    K.fshadow(c, xm, z, wd * 2.2, .24)
    poly(c, [(x - w * .95, y + .03 * p), (x - w * .52, y - .35 * p), (x - w * .42, -40), (x + w * .42, -40), (x + w * .52, y - .35 * p), (x + w * .95, y + .03 * p), (x + w * .3, y - .04 * p), (x, y + .05 * p), (x - w * .3, y - .04 * p)], col, 2.5)
    poly(c, [(x + w * .16, -40), (x + w * .42, -40), (x + w * .52, y - .35 * p), (x + w * .8, y), (x + w * .3, y - .06 * p)], dk(col, .16), 0, .75, out=False)
    rg = random.Random(seed)
    for k in range(4):
        a = x + w * (-.32 + k * .17); y0 = rg.uniform(0, y * .5); line(c, ((a, y0), (a + rg.uniform(-4, 4), y0 + rg.uniform(.6, 1.4) * p)), dk(col, .25), 2.5, .7)
    if moss:
        poly(c, [(x - w * .7, y - .12 * p), (x - w * .5, y - .5 * p), (x - w * .42, y - .95 * p), (x - w * .22, y - .6 * p), (x - w * .1, y - .1 * p)], "7db05a", 0, .85, out=False)


@stage("forest_path")
def _forest(L, o):
    """Winding forest path between tall trees: three depth haze layers of trunks, ferns, mushrooms, a fallen trunk seat, a stump, a signpost."""
    tod = o["tod"]; f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    L.night_k = .38
    with FP.on():
        sky_layer(L, tod, 640, seed=23, sun=(1290, 330, 46) if tod != "storm" else None)
        haze = "cfe6c0"
        rg = random.Random(12)
        for z, col, cnt in ((60, "b4d6a4", 26), (34, "93c188", 20), (20, "74a868", 14)):
            for k in range(cnt):
                xm = (k - cnt / 2 + rg.uniform(-.3, .3)) * z * 2.5 / cnt
                if abs(xm - path_x(9)) < z * .055:
                    continue
                x, y = K.pt(xm, 0, z); p = K.pz(z); w = rg.uniform(.35, .6) * p
                poly(f, [(x - w * .7, y), (x - w * .4, 60), (x + w * .4, 60), (x + w * .7, y)], hexmix(col, "7d5b42", .38), 1.6)
            for k in range(26):                                          # leaf mass on top, light gap over the path
                x = k * 100 - 50 + rg.uniform(-30, 30); gap = max(0, 1 - abs(x - 1260) / 420)
                r = rg.uniform(90, 150) * (1.15 if z < 30 else 1)
                oval(f, x, (330 if z > 50 else 230 if z > 25 else 130) - gap * 190 + rg.uniform(-40, 30), r, r * .72, col if k % 2 else lt(col, .1), 1.6)
            rect(f, -10, -10, W + 20, (290 if z > 50 else 190 if z > 25 else 90) - 190, col)
            for k in range(34):                                          # undergrowth
                x = k * 76 - 40 + rg.uniform(-20, 20); y = K.zy(z)
                oval(f, x, y, 62, .8 * K.pz(z) * rg.uniform(.7, 1.3) + 8, dk(col, .08), 1.4)
        meadow(c, .8, 19, "86b85c", "5f9446", 31, 330, 16)
        lft, rgt = [], []
        z = 18.8
        while z > .85:
            w = .62 + .05 * math.sin(z * 3); lft.append(K.pt(path_x(z) - w, 0, z)); rgt.append(K.pt(path_x(z) + w, 0, z)); z *= .94
        poly(c, lft + rgt[::-1], "d9b888", 2.5)
        for _ in range(170):
            z = 1.3 + 15 * rg.random() ** 2; x, y = K.pt(path_x(z) + rg.uniform(-.55, .55), 0, z); p = K.pz(z)
            oval(c, x, y, .035 * p, .013 * p, rg.choice(("c09c6c", "ecd2a6", "a9875c")), 1, .9, out=False)
        for _ in range(150):                                             # fallen leaves
            z = 1.4 + 9 * rg.random() ** 1.6; x, y = K.pt(rg.uniform(-1.1, 1.1) * z, 0, z); p = K.pz(z); oval(c, x, y, .04 * p, .018 * p, rg.choice(("d9a04a", "c8743a", "a8c060")), 1, out=False)
        for xm, z, wd, s in ((-3.6, 14, .5, 1), (3.9, 14.5, .55, 2), (-7.0, 12.5, .6, 3), (7.6, 12, .6, 4), (-2.7, 9.6, .5, 5), (3.6, 9.0, .55, 6), (-5.6, 7.8, .65, 7), (6.0, 7.2, .7, 8)):
            trunk(c, xm, z, wd, hexmix("7d5b42", haze, min(.35, (z - 6) * .035)), s)
        for k, (xm, z, w) in enumerate(((-4.3, 11.5, 1.6), (5.2, 11, 1.8), (-3.9, 8.0, 1.3), (4.7, 7.6, 1.2), (-7.0, 7.0, 1.8), (7.4, 6.4, 1.8))):
            R.bush(c, xm, z, w, .75, 40 + k, flowers=("fff4dc", "f4a3b4") if k % 3 == 1 else None, cols=("5a9448", "78b05a", "488038"))
        top = L.front(FP.fl(5.5))                                        # near crowns: only low branches at the frame top
        for k in range(17):
            x = k * 150 - 30; gap = max(0, 1 - abs(x - 1230) / 520); r = 120 + (k * 41 % 50)
            oval(n, x, 10 - gap * 150 + (k * 29 % 40), r, r * .62, ("5c9a4a", "6cab56", "4e8a40")[k % 3], 2)
        trunk(top, -4.25, 5.5, .8, seed=11); trunk(top, 4.6, 5.2, .85, seed=12)
        for xm, z in ((-3.55, 5.2), (3.9, 4.9)):
            x, y = K.pt(xm, 0, z); N.fern(top, x, y, K.pz(z), int(z * 10))
        log_seat(c, -2.35, 5.9, 1.8)
        x, y = K.pt(2.5, 0, 6.0); p = K.pz(6.0)                          # stump
        K.fshadow(c, 2.5, 6.0, .9, .22)
        poly(c, [(x - .34 * p, y), (x - .25 * p, y - SEAT_M * p), (x + .25 * p, y - SEAT_M * p), (x + .34 * p, y)], "8a6446", 2.5); oval(c, x, y - SEAT_M * p, .25 * p, .075 * p, "dcb98a", 2.2); oval(c, x, y - SEAT_M * p, .13 * p, .038 * p, "b98f60", 1.5)
        # signpost at the fork, mushrooms
        x, y = K.pt(1.55, 0, 7.6); p = K.pz(7.6)
        line(c, ((x, y), (x, y - 1.75 * p)), "7a5638", .09 * p)
        for hh, d, t in ((1.55, 1, "LAKE"), (1.2, -1, "TOWN")):
            a = y - hh * p; e = d * .55 * p
            poly(c, [(x - e * .6, a - .13 * p), (x + e, a - .13 * p), (x + e * 1.3, a), (x + e, a + .13 * p), (x - e * .6, a + .13 * p)], "d0a06c", 2); R.fit(c, t, x + e * .2, a, .8 * p, .17 * p, "4a3424")
        for xm, z in ((-3.25, 5.55), (-3.05, 5.45), (2.95, 5.75), (3.1, 5.6), (-1.55, 7.9)):
            x, y = K.pt(xm, 0, z); p = K.pz(z); S.box(c, x - .03 * p, y - .13 * p, .06 * p, .13 * p, "f6ecd8", 4, 1.6)
            poly(c, [(x - .1 * p, y - .11 * p), (x - .07 * p, y - .19 * p), (x, y - .22 * p), (x + .07 * p, y - .19 * p), (x + .1 * p, y - .11 * p)], CRIM, 1.8); oval(c, x - .03 * p, y - .165 * p, .016 * p, .014 * p, WHITE, 1, out=False); oval(c, x + .035 * p, y - .15 * p, .013 * p, .012 * p, WHITE, 1, out=False)
        for k, (xm, z) in enumerate(((-2.2, 3.0), (2.5, 3.2))):
            x, y = K.pt(xm, 0, z); N.fern(L.front(FP.fl(z)), x, y, K.pz(z) * .8, 60 + k)
        if tod in ("day", "sunrise"):                                    # sun shafts through the gap
            for k in range(5):
                x = 1010 + k * 120; g_ = [(x, -10), (x + 50, -10), (x - 180 + k * 30, 1010), (x - 330 + k * 30, 1010)]; poly(c, g_, "fff6cf", 0, .10, out=False)
        if tod == "night":
            L.light("mid", 1260, 830, 620, "b8ccff", .3)
        fl = L.layer("fireflies", off=True)

        def flies(L_):
            rq = random.Random(5)
            for _ in range(46):
                x, y = rq.uniform(150, 2250), rq.uniform(420, 1180); halo(fl, x, y, 26, 26, "ffe98a", .55); oval(fl, x, y, 4, 4, "fffbd0", 1, out=False)
        L.post.append(flies)


register("forest_path", FP, dict(center=(path_x(3.8), 3.8), left=(-1.6, 4.1), right=(1.7, 4.1), path_mid=(path_x(6.2), 6.2), path_far=(path_x(10), 10), path_end=(path_x(15), 15), log_side=(-1.2, 5.6), sign=(.8, 7.3), front=(0, 2.9), behind_tree=(4.5, 6.0), exit_l=(-7, 4.3), exit_r=(7, 4.3)),
         [box_floor(8, 1.4, 11), [(-1.4, 18), (1.4, 18), (1.4, 10.5), (-1.4, 10.5)]], [("log", -3.25, -1.45, 5.75, 6.05), ("stump", 2.2, 2.8, 5.85, 6.15), ("tree_fl", -4.75, -3.75, 5.3, 5.7), ("tree_fr", 4.1, 5.1, 5.0, 5.4), ("post", 1.45, 1.65, 7.5, 7.7),
                                                                                           ("tree_l", -3.0, -2.4, 9.4, 9.8), ("tree_r", 3.3, 3.9, 8.8, 9.2), ("tree_l2", -6.0, -5.2, 7.6, 8.0), ("tree_r2", 5.6, 6.4, 7.0, 7.4)],
         seats=dict(log_l=(-2.75, 5.9, "front"), log_r=(-1.95, 5.9, "front"), stump=(2.5, 6.0, "front")), props=dict(sign=FP.P2(1.55, 1.4, 7.6)),
         framings=dict(log=(880, 830, 850), path=(1240, 640, 1000)), z_main=3.8, note="Walk along sets_nature.path_x(z) from front to path_end (scale from hs_at). Sign text: text={'LAKE': ..., 'TOWN': ...}. behind_tree = hidden behind the right trunk.")


# ================================================================== BEACH
BC = Cam(540, 1.75, 1080)
BC_SHORE = 9.0


def shore_z(xm):
    return BC_SHORE + .5 * math.sin(xm * .45) + .06 * xm


@stage("beach")
def _beach(L, o):
    """Sunny public beach: sea with a wavy water line, palms, parasol with two loungers, lifeguard tower, sand castle, cooler, surfboards."""
    tod = o["tod"]; f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    L.night_k = .4
    with BC.on():
        hz = BC.yv
        sun = (1560, 170, 54) if tod == "day" else ((1350, hz - 50, 76) if tod in ("dusk", "sunrise") else ((1560, 160, 48) if tod == "night" else None))
        sky_layer(L, tod, hz, seed=61, sun=sun)
        N.sea(f, hz, K.zy(7.8), "day", seed=6)
        poly(f, [(-40, hz + 3), (60, hz - 46), (240, hz - 92), (420, hz - 62), (560, hz - 74), (700, hz - 26), (820, hz + 3)], "7fae8c", 2)   # headland
        for k in range(9):
            oval(f, 40 + k * 82, hz - 20 - 34 * math.sin((k + .5) / 9 * 3.1), 40, 22, ("6a9f6c", "7cb078")[k % 2], 1.4)
        S.box(f, 236, hz - 190, 26, 104, WHITE, 3, 2); rect(f, 237, hz - 160, 24, 20, CRIM); S.box(f, 232, hz - 214, 34, 24, "ffe9a8", 4, 2); poly(f, [(228, hz - 213), (270, hz - 213), (249, hz - 236)], CRIM, 2)   # lighthouse
        if tod in ("dusk", "night", "sunrise"):
            def path(L_):
                for k in range(15):
                    y = hz + 5 + k * 9; line(L_.ctx["far"], ((sun[0] - 22 - k * 8, y), (sun[0] + 22 + k * 8, y)), "ffd99a" if tod != "night" else "fff3cf", 2.5 + k * .25, .8)
            L.post.append(path)
        sb = L.layer("sailboat", under=True); x, y = 1000, hz + 16
        poly(sb, [(x - 46, y - 12), (x + 46, y - 12), (x + 32, y + 4), (x - 34, y + 4)], CRIM, 2); line(sb, ((x, y - 12), (x, y - 104)), "6a4a3a", 4)
        poly(sb, [(x + 5, y - 100), (x + 5, y - 20), (x + 48, y - 20)], WHITE, 2); poly(sb, [(x - 5, y - 92), (x - 5, y - 20), (x - 34, y - 20)], "f7d77a", 2); line(sb, ((x - 50, y + 6), (x + 50, y + 6)), "e8fbff", 3)
        # shallow water, foam, wet sand, dry sand
        xs = [-14 + k * .5 for k in range(57)]
        ln = lambda dz: [K.pt(x_, 0, shore_z(x_) + dz) for x_ in xs]
        poly(f, ln(3.2) + ln(-.3)[::-1], "7fe3d8", 0, .7, out=False)
        for dz, w in ((2.4, 5), (1.2, 7)):
            pts = ln(dz)
            for k in range(0, len(pts) - 5, 7):
                line(f, pts[k:k + 5], "f2ffff", w, .85)
        N.sand(c, K.zy(BC_SHORE - .2) - 40, H + 20, "f6dea6", "ecc57e", seed=3)
        c.save(); c.set_operator(0 + __import__("cairo").OPERATOR_CLEAR)   # cut the sea side out of the sand layer
        top = ln(0); c.move_to(-60, 0); c.line_to(W + 60, 0); c.line_to(W + 60, top[-1][1])
        for q in top[::-1]:
            c.line_to(*q)
        c.line_to(-60, top[0][1]); c.close_path(); c.fill(); c.restore()
        poly(c, ln(0) + ln(-1.0)[::-1], "d9b478", 0, .7, out=False)
        line(c, ln(.04), "ffffff", 9, .95); line(c, ln(-.22), "ffffff", 3, .6)
        # lifeguard tower right at the back
        x, y = K.pt(5.4, 0, 7.6); p = K.pz(7.6)
        for d in (-1, 1):
            line(c, ((x + d * .95 * p, y), (x + d * .62 * p, y - 1.5 * p)), "b9804e", .11 * p); line(c, ((x + d * .8 * p, y - .7 * p), (x - d * .7 * p, y - 1.4 * p)), "a06c40", .06 * p)
        K.fshadow(c, 5.4, 7.6, 2.4, .2)
        S.box(c, x - .95 * p, y - 1.62 * p, 1.9 * p, .14 * p, "d0a06c", 3, 2.4); S.box(c, x - .7 * p, y - 2.75 * p, 1.4 * p, 1.14 * p, "fff4dc", 4, 2.5); S.box(c, x - .45 * p, y - 2.5 * p, .9 * p, .55 * p, "8fc8dc", 3, 2)
        poly(c, [(x - 1.0 * p, y - 2.72 * p), (x + 1.0 * p, y - 2.72 * p), (x + .72 * p, y - 3.15 * p), (x - .72 * p, y - 3.15 * p)], CRIM, 2.5); R.fit(c, "LIFEGUARD", x, y - 1.79 * p, 1.25 * p, .2 * p, CRIM)
        line(c, ((x + .72 * p, y - 3.1 * p), (x + .72 * p, y - 3.9 * p)), "8a8a96", 5); poly(c, [(x + .72 * p, y - 3.88 * p), (x + 1.25 * p, y - 3.74 * p), (x + .72 * p, y - 3.55 * p)], "f2b733", 2)
        for d in (0, 1):
            line(c, ((x - (1.0 + d * .32) * p, y - 1.5 * p * (1 - 0)), (x - (1.55 + d * .32) * p, y + (.03 * p))), "a06c40", .06 * p)
        for k in range(5):
            u = (k + .6) / 5.2; a = x - (1.0 + .55 * u) * p; b = y - 1.5 * p * (1 - u); line(c, ((a, b), (a - .32 * p, b)), "a06c40", .05 * p)
        # palms
        for xm, z, hm, le, s in ((-6.6, 7.8, 6.0, .25, 5), (-5.1, 6.4, 5.2, .32, 6), (8.2, 7.4, 5.8, -.3, 9)):
            x, y = K.pt(xm, 0, z); N.palm(c, x, y, hm, K.pz(z), le, s)
            K.fshadow(c, xm, z, 1.2, .18)
        R.bush(c, -7.2, 7.2, 2.0, .8, 3, flowers=("ef4a5a", "f4a3b4"))
        for xm, z, col in ((7.0, 6.9, "5aa0c8"), (7.5, 6.9, "f2b733")):      # boards stuck in the sand
            x, y = K.pt(xm, 0, z); p = K.pz(z); oval(c, x, y - .85 * p, .22 * p, .92 * p, col, 2.5); line(c, ((x, y - 1.65 * p), (x, y - .1 * p)), WHITE, 4); oval(c, x, y, .32 * p, .06 * p, "e3c084", 1.6)
        # parasol + 2 loungers (seats)
        px, py = K.pt(-2.2, 0, 6.3); p = K.pz(6.3)
        line(c, ((px, py), (px, py - 2.35 * p)), "fff4dc", .07 * p)
        for k in range(6):
            a0, a1 = -1 + k / 3, -1 + (k + 1) / 3
            poly(c, [(px, py - 2.75 * p), (px + a0 * 1.35 * p, py - (2.12 + .1 * (1 - a0 * a0)) * p), (px + a1 * 1.35 * p, py - (2.12 + .1 * (1 - a1 * a1)) * p)], (CRIM, "fff4dc")[k % 2], 2.2)
        oval(c, px, py - 2.77 * p, 9, 9, GOLD, 1.6); K.fshadow(c, -2.2, 6.2, 2.6, .2)
        for xm in (-3.15, -1.25):
            K.fshadow(c, xm, 5.8, .9, .2)
            for q, z in ((-.32, 5.5), (.32, 5.5), (-.32, 6.3), (.32, 6.3)):
                K.leg(c, xm + q, z, SEAT_M - .06, .05, "8a5a36")
            K.quad(c, xm - .36, xm + .36, SEAT_M, .98, 6.35, VIO, 2.4)
            for k in (-.18, 0, .18):
                line(c, (K.pt(xm + k, SEAT_M, 6.34), K.pt(xm + k, .97, 6.34)), "fff4dc", 7)
            K.box3(c, xm - .36, xm + .36, 5.45, 6.35, SEAT_M - .07, SEAT_M, "b9804e", top=VIO)
            for k in (-.18, 0, .18):
                line(c, (K.pt(xm + k, SEAT_M, 5.46), K.pt(xm + k, SEAT_M, 6.34)), "fff4dc", 7)
        if not o["empty"]:
            K.box3(c, -2.45, -1.95, 5.35, 5.65, 0, .3, "5aa0c8", top=WHITE)   # cooler
            x, y = K.pt(1.9, 0, 6.6); p = K.pz(6.6); K.fshadow(c, 1.9, 6.6, 1.3, .16)     # sand castle
            for dx, w, h_ in ((-.4, .26, .42), (.4, .26, .42), (0, .5, .3), (0, .24, .62)):
                S.box(c, x + (dx - w / 2) * p, y - h_ * p, w * p, h_ * p, "e6bd78", 3, 2)
                for k in (-1, 0, 1):
                    rect(c, x + (dx + k * w * .36 - w * .1) * p, y - (h_ + .05) * p, w * .2 * p, .06 * p, "e6bd78")
            line(c, ((x, y - .64 * p), (x, y - .9 * p)), "8a5a36", 3); poly(c, [(x, y - .9 * p), (x + .2 * p, y - .83 * p), (x, y - .76 * p)], CRIM, 1.6); oval(c, x, y - .08 * p, .07 * p, .09 * p, "a87a44", 1.4)
            x, y = K.pt(2.75, 0, 6.4); p = K.pz(6.4); poly(c, [(x - .13 * p, y - .24 * p), (x + .13 * p, y - .24 * p), (x + .1 * p, y), (x - .1 * p, y)], "f2b733", 2); oval(c, x, y - .24 * p, .13 * p, .035 * p, "c98a1c", 1.8)
            x, y = K.pt(3.5, .16, 4.6); p = K.pz(4.6); K.fshadow(c, 3.5, 4.6, .4, .22); oval(c, x, y, .17 * p, .17 * p, WHITE, 2.4)     # beach ball
            for k, cc in enumerate((CRIM, "f2b733", "5aa0c8")):
                a = k * 2.09 - .5; poly(c, [(x, y)] + [(x + math.cos(a + q * .17) * .165 * p, y + math.sin(a + q * .17) * .165 * p) for q in range(7)], cc, 1.6)
        pl = L.layer("people", off=True); lz("beach", "people", BC, 8.3); rp = random.Random(8)
        for xm in (-.3, .5, 3.3):
            R.kid(pl, xm, 8.3, rp, "stand", hm=1.7)


register("beach", BC, dict(center=(0, 3.8), left=(-2.1, 3.8), right=(2.3, 4.0), water=(.6, 8.3), water_l=(-1.6, 8.1), castle=(1.0, 6.2), tower=(3.9, 6.9), front=(0, 2.9), exit_l=(-7, 4.4), exit_r=(7, 4.4)),
         [box_floor(9, 1.3, 8.4)], [("parasol", -3.55, -.85, 5.4, 6.4), ("tower", 3.9, 6.5, 7.3, 7.8), ("castle", 1.35, 2.45, 6.45, 6.75), ("palm", -5.4, -4.8, 6.2, 6.6), ("boards", 6.7, 7.8, 6.8, 7.0), ("bucket", 2.6, 2.9, 6.3, 6.5), ("palm_l", -6.9, -6.3, 7.6, 8.0), ("bush", -8.2, -6.2, 6.9, 7.5), ("ball", 3.3, 3.7, 4.5, 4.7)],
         seats=dict(lounger_l=(-3.15, 5.75, "front"), lounger_r=(-1.25, 5.75, "front")), props=dict(horizon=(1200, 540), castle=BC.P2(1.9, .5, 6.6), waterline=BC.P2(0, 0, 9)),
         framings=dict(loungers=(800, 780, 900), water=(1330, 640, 900), tower=(1950, 560, 900)), z_main=3.8, note="Water line is at z about 9. sailboat layer: slide slowly. For a desert island use text={'LIFEGUARD': ''} framing left only.")


# ================================================================== MOUNTAIN CLIFF
MC = Cam(500, 1.8, 1080)
MC_EDGE = [(-14, 8.6), (-6, 8.6), (-3.2, 8.2), (-1.2, 7.5), (.4, 7.7), (1.8, 6.9), (2.7, 5.9), (3.3, 4.8), (3.55, 3.6), (4.0, 2.3), (4.4, .9)]


@stage("mountain_cliff")
def _cliff(L, o):
    """High mountain ledge: the ground ends in a rocky edge (right and back), valley with river and snowy peaks behind, tent, campfire, log seat, bent pine."""
    tod = o["tod"]; f, c = L.ctx["far"], L.ctx["mid"]
    L.night_k = .38
    with MC.on():
        hz = MC.yv
        sky_layer(L, tod, hz + 40, seed=33, sun=(1330, 150, 50) if tod == "day" else ((1430, hz - 90, 74) if tod in ("dusk", "sunrise") else ((1330, 140, 46) if tod == "night" else None)))
        for x, w, h_, cc, s in ((300, 900, 300, "b3c6de", 1), (1050, 820, 260, "bccde2", 2), (1750, 1000, 350, "aec2dc", 3), (2350, 800, 290, "b8cae0", 4)):
            peak(f, x, hz + 70, w, h_, cc, s)
        for x, w, h_, cc, s in ((60, 900, 250, "8ea6bc", 5), (820, 700, 170, "97aec2", 6), (2180, 900, 270, "8ba4ba", 7)):
            peak(f, x, hz + 110, w, h_, cc, s, snow=s != 6)
        grad(f, -20, hz + 60, W + 40, H - hz, "a9cdd0", "6fa3a0")          # valley far below
        rg = random.Random(4)
        for j, (y, cc) in enumerate(((hz + 80, "a3c8cc"), (hz + 150, "8fbabd"), (hz + 260, "7dabac"), (hz + 420, "6a9b9b"))):
            pts = [(x, y + 16 * math.sin(x / (170 + j * 60) + j)) for x in range(-60, W + 80, 40)]
            poly(f, pts + [(W + 60, H + 20), (-60, H + 20)], cc, 1.8)
            for k in range(90 - j * 14):
                x = rg.uniform(-20, W + 20); b = y + 16 * math.sin(x / (170 + j * 60) + j) + rg.uniform(0, 40 + 20 * j); t = 10 + j * 7
                poly(f, [(x - t * .45, b), (x + t * .45, b), (x, b - t * 1.5)], dk(cc, .12 + .1 * rg.random()), 1)
        riv = [(1560 + 90 * math.sin(k * .55) * (k + 3) / 12 + k * k * 1.6, hz + 72 + k * k * 3.6) for k in range(17)]
        poly(f, [(x - 4 - k * 2.6, y) for k, (x, y) in enumerate(riv)] + [(x + 4 + k * 2.6, y) for k, (x, y) in list(enumerate(riv))[::-1]], "c4eaf6", 2)
        # opposite rock wall with a waterfall: shows how deep the drop is
        wl = [(2010, 700), (2040, 640), (2120, 610), (2230, 622), (2330, 585), (2470, 575)]
        poly(f, wl + [(2470, H + 20), (2130, H + 20), (2110, 1120), (2060, 980), (2075, 860), (2025, 770)], "a08f8a", 2.5)
        poly(f, wl + [(2470, 640), (2330, 652), (2230, 676), (2120, 662), (2050, 690)], "8fb888", 2)
        for a, b_, c_ in ((2100, 700, 1000), (2170, 690, 1240), (2370, 670, 1180), (2430, 660, 1330)):
            line(f, ((a, b_), (a + 14, (b_ + c_) / 2), (a - 4, c_)), "7e6f6c", 4, .8)
        for k in range(6):
            y = 780 + k * 95; line(f, ((2095 + k * 12, y), (2230, y + 18), (2470, y - 6)), "b7a7a0", 4, .55)
        poly(f, [(2262, 632), (2312, 622), (2330, 1000), (2345, H + 20), (2240, H + 20), (2256, 1000)], "d9f2fa", 1.8)
        for k in range(4):
            line(f, ((2272 + k * 13, 650 + k * 20), (2262 + k * 20, H)), WHITE, 5, .8)
        for k in range(5):
            x = 2060 + k * 95 + (90 if k == 2 else 0); y = 650 - k * 12; poly(f, [(x - 20, y), (x + 20, y), (x, y - 70)], "5f9080", 2)
        for k in range(3):                                               # mist bands
            oval(f, 700 + k * 600, hz + 100 + k * 45, 620, 16, "ffffff", 1, .28, out=False)
        b = L.layer("birds", under=True)
        for k, (x, y) in enumerate(((1250, 400), (1330, 372), (1395, 415), (1480, 385), (1170, 430))):
            N.bird_v(b, x, y, 17 + k % 3 * 3, "3a4656")
        # rock wall under the edge, then the ledge
        e = [K.pt(x, 0, z) for x, z in MC_EDGE]
        wall = [(x + 26 + 10 * math.sin(k * 2.2), y + 70 + 26 * (k % 3)) for k, (x, y) in enumerate(e)]
        poly(c, e + [(e[-1][0] + 90, H + 30), (e[-1][0] - 300, H + 30)] + [], "8a7f78", 0, out=False)
        poly(c, [e[2]] + e[3:] + [(q[0] + 60, q[1] + 40) for q in e[:3:-1]] + [wall[3]], "9a8d84", 2.5)
        for k in range(3, len(e) - 1):
            x, y = e[k]; line(c, ((x + 8, y + 6), (x + 40, y + 44)), "6f645e", 4)
        ground = e + [(e[-1][0], H + 20), (-60, H + 20)]
        c.save(); c.move_to(*ground[0]); [c.line_to(*q) for q in ground[1:]]; c.close_path(); c.clip()
        meadow(c, .8, 9.2, "a9b978", "8a9a5c", 51, 300, 9, flowers=("fff4dc", "c7b2e0"))
        for k in range(9):                                               # bare rock along the edge
            x, y = e[min(k + 2, len(e) - 1)]; oval(c, x - 30, y + 14, 95 + k * 9, 24 + k * 4, "b5aca2", 0, .95, out=False)
        c.restore()
        line(c, e, "4a423e", 4)
        for xm, z, w, h_ in ((-.6, 7.45, 1.0, .42), (1.5, 6.75, .7, .3), (3.0, 5.1, .55, .28), (-4.3, 8.1, 1.4, .6)):
            x, y = K.pt(xm, 0, z); p = K.pz(z); N.rock(c, x, y, w * p, h_ * p, "a39a92", int(w * 10))
        # wind-bent pine at the back left, tent, log, fire ring, sign
        x, y = K.pt(-6.4, 0, 7.8); K.tree3(c, -6.4, 7.8, hm=5.4, seed=3, kind="pine", cols=("4f8a5c", "68a470", "3f7450"), trunk="7a5638")
        K.tree3(c, -8.6, 8.2, hm=6.2, seed=5, kind="pine", cols=("4f8a5c", "68a470", "3f7450"), trunk="7a5638")
        K.fshadow(c, -3.9, 6.2, 3.0, .2)
        A = K.pt(-5.1, 0, 5.9); B = K.pt(-2.9, 0, 5.9); T = K.pt(-4.0, 1.75, 5.9); T2 = K.pt(-3.3, 1.6, 7.6); B2 = K.pt(-2.1, 0, 7.6)
        poly(c, [B, T, T2, B2], dk("e8785a", .16), 2.5); poly(c, [A, B, T], "e8785a", 2.5); M_ = K.pt(-4.0, 0, 5.89)
        poly(c, [(M_[0] - 62, M_[1]), (M_[0] + 62, M_[1]), (T[0], T[1] + 74)], "4a2c34", 2); poly(c, [(M_[0] + 62, M_[1]), (M_[0] + 104, M_[1]), (T[0], T[1] + 74)], "f4a184", 2)
        for q in (A, B2):
            line(c, (q, (q[0] + (-46 if q is A else 40), q[1] + 10)), "f4efe4", 2.5)
        log_seat(c, -1.0, 5.6, 1.7)
        x, y = K.pt(-.9, 0, 4.75); p = K.pz(4.75)
        oval(c, x, y, .4 * p, .11 * p, "4a403c", 0, .8, out=False)
        for k in range(11):
            a = k * 2 * math.pi / 11; oval(c, x + math.cos(a) * .38 * p, y + math.sin(a) * .1 * p - .03 * p, .075 * p, .055 * p, ("a39a92", "8f867e")[k % 2], 1.8)
        for d in (-1, 1):
            N.plank(c, x - d * .24 * p, y + .02 * p, x + d * .2 * p, y - .13 * p, .07 * p, "7a5638")
        fr = L.layer("campfire", off=True); lz("mountain_cliff", "campfire", MC, 4.7)

        def flames(L_, x=x, y=y, p=p):
            if tod != "day":
                halo(fr, x, y - .2 * p, 420, 260, "ff9a3a", .42)
            for w, h_, cc in ((.24, .62, "f2702a"), (.17, .44, "f9a63a"), (.09, .26, "ffe58a")):
                fr.new_path(); fr.move_to(x - w * p, y - .02 * p); fr.curve_to(x - w * 1.3 * p, y - h_ * .5 * p, x - w * .2 * p, y - h_ * .6 * p, x + w * .1 * p, y - h_ * p)
                fr.curve_to(x + w * .3 * p, y - h_ * .6 * p, x + w * 1.4 * p, y - h_ * .45 * p, x + w * p, y - .02 * p); fr.close_path(); S.fin(fr, cc, 2)
        L.post.append(flames)
        if not o["empty"]:
            K.backpack(c, -2.35, 5.5, "5aa0c8")
        x, y = K.pt(.75, 0, 7.0); p = K.pz(7.0)
        line(c, ((x, y), (x, y - 1.25 * p)), "7a5638", .09 * p); S.box(c, x - .55 * p, y - 1.45 * p, 1.1 * p, .5 * p, "f2b733", 5, 2.5); R.fit(c, "DANGER", x, y - 1.28 * p, .9 * p, .17 * p, "2b2430"); R.fit(c, "CLIFF EDGE", x, y - 1.07 * p, .95 * p, .13 * p, "2b2430")


register("mountain_cliff", MC, dict(center=(-.2, 3.7), left=(-2.5, 3.7), right=(1.7, 4.0), edge=(2.35, 5.0), edge_back=(-2.2, 7.2), fire=(-1.9, 4.7), tent=(-3.3, 5.3), front=(-.6, 2.9), exit_l=(-7, 4.6)),
         [[(-9, 8.2), (-3.2, 7.8), (-1.2, 7.1), (.4, 7.3), (1.7, 6.5), (2.55, 5.6), (3.1, 4.6), (3.3, 3.6), (3.4, 2.3), (3.4, 1.4), (-9, 1.4)]],
         [("tent", -5.1, -2.4, 5.9, 7.6), ("log", -1.85, -.15, 5.45, 5.75), ("fire", -1.3, -.5, 4.63, 4.87), ("sign", .6, .9, 6.9, 7.1), ("pine", -6.7, -6.1, 7.6, 8.0), ("bag", -2.6, -2.1, 5.35, 5.65)],
         seats=dict(log_l=(-1.4, 5.6, "front"), log_r=(-.6, 5.6, "front")), props=dict(fire=MC.P2(-.9, .2, 4.75), fall=MC.P2(3.9, 0, 4.6), river=(1860, 820)),
         framings=dict(camp=(850, 700, 950), edge=(1750, 700, 950), view=(1500, 480, 1300)), z_main=3.7, note="The ground ends right of x 3.3 m: a figure at `edge` stands at the drop; falling = move down from props.fall. +campfire flames: on=('campfire',).")


# ================================================================== REEF (under water)
RF = Cam(640, 1.7, 1080)


def coral(c, xm, z, h, col, kind, seed=0):
    x, y = K.pt(xm, 0, z); p = K.pz(z); rg = random.Random(seed)
    K.fshadow(c, xm, z, h * 1.1, .18)
    if kind == "branch":
        def br(a, b, ang, ln, w, d):
            q = (a + math.sin(ang) * ln, b - math.cos(ang) * ln); line(c, ((a, b), q), "3a3048", w + 4); segs.append(((a, b), q, w))
            if d:
                for s in (-1, 1):
                    br(*q, ang + s * rg.uniform(.35, .6), ln * .72, w * .74, d - 1)
        segs = []
        for s in (-.5, 0, .5):
            br(x + s * .2 * h * p, y, s, h * .4 * p, .09 * h * p, 3)
        for a, b, w in segs:
            line(c, (a, b), col, w); oval(c, b[0], b[1], w * .55, w * .55, lt(col, .25), 1, out=False)
    elif kind == "brain":
        oval(c, x, y - h * .38 * p, h * .62 * p, h * .45 * p, col, 2.5)
        for k in range(5):
            line(c, [(x + (-.5 + u * .1) * h * p, y - h * (.12 + k * .14) * p + 7 * math.sin(u * 1.5 + k)) for u in range(1 + k // 3, 10 - k // 3)], dk(col, .2), 3.5)
    elif kind == "fan":
        for k in range(13):
            a = -1.05 + k * .175; ln = h * (1 - .16 * abs(a)) * p; line(c, ((x, y), (x + math.sin(a) * ln, y - math.cos(a) * ln)), col, .035 * p)
        for r in (.35, .55, .75, .93):
            line(c, [(x + math.sin(-1.05 + k * .175) * h * r * p, y - math.cos(-1.05 + k * .175) * h * r * p) for k in range(13)], dk(col, .1), .025 * p)
    elif kind == "tube":
        for k, (d, q) in enumerate(((-.24, .75), (.24, .62), (0, 1.))):
            S.box(c, x + (d - .11) * h * p, y - q * h * p, .22 * h * p, q * h * p, col, 6, 2.3); oval(c, x + d * h * p, y - q * h * p, .11 * h * p, .045 * h * p, dk(col, .35), 2)
    else:                                                                # sea grass
        for k in range(9):
            a = (k - 4) * .06 * p; hh = h * (.6 + .4 * ((k * 5) % 7) / 6) * p
            line(c, [(x + a + math.sin(u * .8 + k) * .05 * p * u / 3, y - hh * u / 6) for u in range(7)], (col, dk(col, .15), lt(col, .12))[k % 3], .055 * p)


def fish(c, x, y, s, col, stripe, d=1):
    poly(c, [(x - d * .42 * s, y), (x - d * .78 * s, y - .28 * s), (x - d * .7 * s, y), (x - d * .78 * s, y + .28 * s)], stripe, 2)
    poly(c, [(x - d * .1 * s, y - .24 * s), (x - d * .22 * s, y - .46 * s), (x + d * .2 * s, y - .24 * s)], stripe, 1.8)
    oval(c, x, y, .5 * s, .28 * s, col, 2.2)
    for q in (-.12, .12):
        line(c, ((x + d * q * s, y - .24 * s), (x + d * (q + .03) * s, y), (x + d * q * s, y + .24 * s)), stripe, .07 * s)
    oval(c, x + d * .3 * s, y - .06 * s, .07 * s, .08 * s, WHITE, 1.3); oval(c, x + d * .32 * s, y - .06 * s, .035 * s, .045 * s, "1d1d26", 1, out=False)


@stage("reef")
def _reef(L, o):
    """Coral reef under water: light rays from the surface, sandy floor, corals, rock arch, sunken ship far behind, treasure chest."""
    tod = o["tod"]; f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    L.night_k = .42
    with RF.on():
        cols = dict(night=("123a6a", "0a1c40"), dusk=("4a7ab0", "1f3f78"), storm=("3f7480", "16343f"), red=("6a3048", "24101f")).get(tod, ("6fd6ea", "1a78b4"))

        def water(c_, t_):
            grad(c_, -20, -20, W + 40, H + 40, *cols)
            for k in range(12):                                          # bright surface ripples
                x = k * 220 - 60; oval(c_, x, 6 + (k % 3) * 10, 130, 10, "ffffff", 1, .35 if t_ != "night" else .12, out=False)
            for k in range(8):
                x = 260 + k * 270; w = 60 + (k * 37 % 60)
                poly(c_, [(x, -10), (x + w, -10), (x + w * 2.6 - 420, 1000), (x - w - 420, 1000)], "f2ffff", 0, .10 if t_ != "night" else .05, out=False)
        L.sky_fn = water
        import cairo
        L.cloud_surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)      # keeps sky_fn used by day too (no clouds)
        ridge(f, 60, 3, 6, "3f9cc6", 3, foot=K.zy(20)); ridge(f, 34, .5, 3.2, "3389b4", 8, foot=K.zy(15))
        # sunken ship (hazy), standing on the sand
        bx, by = K.pt(-7.0, -.2, 22); p = K.pz(22); hc = "2f7296"
        poly(f, [(bx - 5.2 * p, by - 3.4 * p), (bx - 4.2 * p, by), (bx + 4.4 * p, by), (bx + 6.6 * p, by - 4.4 * p), (bx + 3.4 * p, by - 2.6 * p), (bx - 2.6 * p, by - 2.3 * p)], hc, 2.5)
        for k in range(5):
            oval(f, bx + (-2.8 + k * 1.6) * p, by - 1.4 * p, .3 * p, .3 * p, dk(hc, .3), 1.6)
        line(f, ((bx - 1.4 * p, by - 2.3 * p), (bx - 2.4 * p, by - 8 * p)), hc, .28 * p); line(f, ((bx - 3.9 * p, by - 6.2 * p), (bx - .4 * p, by - 5.7 * p)), hc, .2 * p); poly(f, [(bx - 3.6 * p, by - 6.1 * p), (bx - .7 * p, by - 5.7 * p), (bx - 1.4 * p, by - 3.7 * p), (bx - 2.3 * p, by - 4.4 * p), (bx - 2.9 * p, by - 3.6 * p)], lt(hc, .18), 1.8)
        K.ground_band(c, .8, 24, "8fc7c4", "ecd9a8")
        rg = random.Random(3)
        for _ in range(80):
            z = 1.6 + 15 * rg.random() ** 1.7; x, y = K.pt(rg.uniform(-1.1, 1.1) * z, 0, z); w = .5 * K.pz(z)
            c.move_to(x, y); c.curve_to(x + w * .3, y - .03 * w, x + w * .7, y - .03 * w, x + w, y); c.set_source_rgba(*I.C("b9a878"), .6); c.set_line_width(2.5); c.stroke()
        # rock arch right
        def P_(pts, z):
            return [K.pt(a, b, z) for a, b in pts]
        K.fshadow(c, 4.4, 9.2, 5, .2)
        poly(c, P_([(2.2, 0), (2.4, 1.6), (3.0, 3.0), (4.3, 3.8), (5.8, 3.6), (7.0, 2.4), (7.6, 0), (5.9, 0), (5.8, 1.5), (5.0, 2.4), (4.2, 2.3), (3.6, 1.4), (3.5, 0)], 9.2), "6d7f98", 2.8)
        poly(c, P_([(2.4, 1.6), (3.0, 3.0), (4.3, 3.8), (5.8, 3.6), (5.2, 3.2), (4.1, 3.2), (3.1, 2.5)], 9.19), "8a9db4", 0, .8, out=False)
        coral(c, 2.7, 9.0, .9, "f4788a", "branch", 2)
        N.rock(c, *K.pt(-5.2, 0, 8.6), 3.4 * K.pz(8.6), 1.5 * K.pz(8.6), "6d7f98", 4); N.rock(c, *K.pt(-3.0, 0, 9.4), 1.7 * K.pz(9.4), .8 * K.pz(9.4), "7a8ca4", 6)
        for k, (xm, z, h_, cc, kd) in enumerate(((-6.6, 7.6, 1.5, "f2a03a", "branch"), (-4.2, 7.9, 1.2, "e8609a", "fan"), (-2.9, 8.6, .7, "f2c84a", "brain"), (-5.4, 6.4, .7, "7ac48a", "grass"), (-3.6, 6.7, .8, "b07ae0", "tube"), (6.6, 7.4, 1.5, "f2665a", "fan"), (5.5, 7.9, .8, "8ad0a0", "brain"),
                                                 (4.6, 6.6, .9, "f0a4c0", "tube"), (7.3, 6.2, 1.1, "5fb88a", "grass"), (.7, 11, .8, "6fbf90", "grass"), (-.9, 12, .9, "e88a5a", "branch"), (3.3, 6.9, .5, "f7d060", "brain"))):
            coral(c, xm, z, h_, cc, kd, k)
        # flat rock seat and treasure chest
        K.fshadow(c, -1.9, 5.7, 1.6, .22); K.box3(c, -2.6, -1.2, 5.45, 6.0, 0, SEAT_M, "7a8ca4", top="9fb0c4")
        K.box3(c, 1.5, 2.3, 5.8, 6.3, 0, .36, "a86c3c", top="c98d5a")
        if not o["empty"]:
            for k in range(13):
                x, y = K.pt(1.58 + k * .054, .38 + .03 * (k % 3), 6.0); oval(c, x, y, 11, 7, "f7cf4a", 1.6)
        poly(c, [K.pt(1.5, .36, 6.3), K.pt(2.3, .36, 6.3), K.pt(2.36, .78, 6.45), K.pt(1.44, .78, 6.45)], "8a5630", 2.4)
        for a in (1.62, 2.18):
            K.quad(c, a - .035, a + .035, 0, .36, 5.79, GOLD, 1.5)
        x, y = K.pt(1.9, .24, 5.78); S.box(c, x - 13, y - 13, 26, 28, GOLD, 4, 1.8); oval(c, x, y - 1, 4, 5, "4a3424", 1, out=False)
        for xm, z, cc in ((.6, 5.2, "f2803a"), (-3.4, 4.6, "e8609a")):          # starfish
            x, y = K.pt(xm, 0, z); q = .13 * K.pz(z); poly(c, [(x + math.cos(i * math.pi / 5 - 1.57) * q * (1 if i % 2 == 0 else .42), y - .1 * q + math.sin(i * math.pi / 5 - 1.57) * q * .5 * (1 if i % 2 == 0 else .42)) for i in range(10)], cc, 2)
        a = L.layer("fish", under=False); lz("reef", "fish", RF, 9.5)
        for k, (x, y, s) in enumerate(((560, 420, 76), (690, 350, 66), (700, 480, 70), (440, 340, 60), (830, 420, 62))):
            fish(a, x, y, s, "f7b13a", WHITE if k % 2 else "f2703a", 1)
        a = L.layer("fish2"); lz("reef", "fish2", RF, 9.4)
        for k, (x, y, s) in enumerate(((1660, 300, 64), (1770, 370, 72), (1560, 380, 56), (1890, 290, 60))):
            fish(a, x, y, s, "5fb4f0", "2c5aa8", -1)
        a = L.layer("bubbles"); lz("reef", "bubbles", RF, 7)
        for k in range(26):
            x, y = (900, 1330, 2070)[k % 3] + 26 * math.sin(k * 1.9), 860 - k * 32; r = 5 + (k * 7 % 9)
            if y > 20:
                oval(a, x, y, r, r, "e4fbff", 1.6, .6); oval(a, x - r * .3, y - r * .3, r * .25, r * .25, WHITE, 1, .95, out=False)
        for x, s, cc in ((-30, 1, "2f8a78"), (W + 20, -1, "2a7f86")):              # dark kelp in the corners
            for k in range(5):
                pts = [(x + s * (k * 46 + 24 * math.sin(u * .9 + k)), H + 10 - u * (62 + k % 3 * 16)) for u in range(9 - k)]
                line(n, pts, "1c4a54", 25 - k); line(n, pts, cc, 19 - k)


register("reef", RF, dict(center=(0, 3.9), left=(-2.0, 3.9), right=(2.0, 4.0), chest=(1.0, 5.5), arch=(4.9, 9.0), back=(0, 8.6), front=(0, 3.0), exit_l=(-7, 4.4), exit_r=(7, 4.4)),
         [box_floor(8, 1.4, 10)], [("rock_seat", -2.6, -1.2, 5.45, 6.0), ("chest", 1.45, 2.35, 5.75, 6.45), ("rocks", -7, -3.9, 8.2, 9), ("corals_l", -7, -3.1, 6.2, 8), ("corals_r", 4.2, 7.6, 6.0, 8.0), ("arch_l", 2.2, 3.5, 8.8, 9.3), ("arch_r", 5.9, 7.6, 8.8, 9.3), ("brain", 3.0, 3.6, 6.7, 7.1)],
         seats=dict(rock_l=(-2.25, 5.7, "front"), rock_r=(-1.55, 5.7, "front")), props=dict(swim_l=(800, 560), swim_c=(1200, 480), swim_r=(1650, 560), chest=RF.P2(1.9, .4, 6.0), wreck=(700, 560)),
         framings=dict(chest=(1480, 820, 900), arch=(1750, 620, 1000), wreck=(700, 560, 1100)), z_main=3.9, note="Swimmers: place at props.swim_* (no floor). Walk on the sand for diver suits. fish / fish2 slide in opposite directions; bubbles slide up.")
