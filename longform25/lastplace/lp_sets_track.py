"""School track (51 shots). lp_track = finish, side view; +start = blocks and gun; +down = down the lanes, the tape far away;
+bench = coach's bench by the fence. All cameras look at the same field: lane 8 is Ben's, the nearest one."""
import math
import random

from lp_kit import *
from lp_kit import LANE, SEAT, BRICK, CREAM, TEAL
import sets_campus

CS = Cam(430, 3.0, 1088)                                # side view
CD = Cam(470, 1.75, 1000, 1330)                         # down the lanes
CB = Cam(520, 1.75, 1088)                               # bench
Z0 = 4.6                                                # near edge of lane 8 in the side views
FX, SX = 3.6, -3.1                                      # finish line, start line (metres)
STAND = dict(x0=-13.5, x1=2.4, z0=17.4, rows=5, dep=.95, rise=.46, h0=.6, aisles=(-5.6,))
TOPS = dict(p0=TEAL)


def lane_z(i, z0=Z0):
    """middle of lane i (1..8)"""
    return z0 + (8 - i + .5) * LANE


def school(c, x0, z, hm=9.):
    """brick school with cream trim, clock gable"""
    c_ = "d98a68"
    K.facade(c, x0, x0 + 26, z, hm, c_, floors=2, win="cfe8f2", win_w=1.5, win_gap=1.1, trim="fff4dc", depth=8.)
    K.box3(c, x0 + 10, x0 + 16, z - 1, z, 0, hm + 2.2, "e39a76", lw=2)
    poly(c, [K.pt(x0 + 9.6, hm + 2.2, z - 1.05), K.pt(x0 + 16.4, hm + 2.2, z - 1.05), K.pt(x0 + 13, hm + 5, z - 1.05)], TEAL, 2)
    p = K.pz(z - 1.1); q = K.pt(x0 + 13, hm + .9, z - 1.1)
    oval(c, q[0], q[1], .85 * p, .85 * p, "fff8e6", 2); line(c, ((q[0], q[1] - .55 * p), q, (q[0] + .4 * p, q[1] + .1 * p)), INK, 2.5)
    K.door(c, x0 + 13, z - 1.1, 2.0, 2.8, TEAL, "fff4dc")
    for i in range(2):
        for j in range(2):
            K.quad(c, x0 + 11 + i * 2.6, x0 + 12.4 + i * 2.6, 3.8 + j * 2.7, 5.5 + j * 2.7, z - 1.08, "cfe8f2", 1.6)


def backdrop(L, tod, hz, z=46, sx=-2, seed=11):
    f = L.ctx["far"]
    R.sky_layer(L, tod, hz + 8, seed=seed, sun=(lambda t: (1900, 150, 46) if t == "day" else (1980, hz - 60, 62) if t == "dusk" else (1900, 170, 44)))
    skyline(f, hz + 8, 5, lit=.0 if tod == "day" else .45)
    hills(f, hz + 14)
    K.ground_band(f, 16, 400, "a2d486", "8cc866")
    tree_line(f, z + 14, -60, 60, 3, (6, 9), step=3.6)
    school(f, sx, z)
    tree_line(f, z - 4, -48, sx - 3, 5, (5, 7.5)); tree_line(f, z - 4, sx + 29, 60, 8, (5, 7.5))


def light_mast(L, layer, x, z, hm=11.):
    c = L.ctx[layer]; p = K.pz(z); a, b = K.pt(x, 0, z), K.pt(x, hm, z)
    line(c, (a, b), "8a94a0", .16 * p); line(c, (a, b), "c6ced6", .07 * p); S.box(c, b[0] - .9 * p, b[1] - .7 * p, 1.8 * p, .8 * p, "4a5664", 3, 1.6)
    for i in range(6):
        oval(c, b[0] + (-.6 + .6 * (i % 3)) * p, b[1] - (.5 - .38 * (i // 3)) * p, .2 * p, .16 * p, "fffbe8", 1)
    if L.tod != "day":
        L.light(layer, b[0], b[1] - .3 * p, 3.2 * p, "fff0c8", .8)


def stand_(L, o):
    """teal and cream school stand with a canopy; seats for bleacher_spots(CS, **STAND)"""
    c = L.ctx["mid"]; s = STAND
    zb = s["z0"] + s["rows"] * s["dep"] + .1; top = s["h0"] + s["rows"] * s["rise"]
    x0, x1 = s["x0"], s["x1"]
    K.quad(c, x0, x1, 0, top + 2.6, zb, "e6d9bf", 2)                          # back wall
    for i in range(int((x1 - x0) / 2) + 1):
        x = x0 + i * 2; K.quad(c, x - .07, x + .07, 0, top + 2.6, zb - .02, TEAL2, 1)
    K.quad(c, x0, x1, top + 1.5, top + 2.0, zb - .03, TEAL, 1.4)
    bleacher(c, s["x0"], s["x1"], s["z0"], s["rows"], s["dep"], s["rise"], s["h0"], TEAL, aisles=s["aisles"])
    hc = top + 3.0                                                            # canopy
    K.hquad(c, x0 - .5, x1 + .5, s["z0"] - .4, zb + .2, hc, "cfe6e0", 2)
    K.quad(c, x0 - .5, x1 + .5, hc, hc + .55, s["z0"] - .4, TEAL, 2.2)
    p = K.pz(s["z0"] - .4)
    n = 22
    for i in range(n):
        a = x0 - .5 + (x1 - x0 + 1) * i / n; b = x0 - .5 + (x1 - x0 + 1) * (i + 1) / n
        q0, q1 = K.pt(a, hc, s["z0"] - .42), K.pt(b, hc, s["z0"] - .42)
        c.new_path(); c.move_to(*q0); c.line_to(*q1); c.arc((q0[0] + q1[0]) / 2, q0[1], (q1[0] - q0[0]) / 2, 0, math.pi); c.close_path(); S.fin(c, (TEAL, "fff4dc")[i % 2], 1.3)
    q = K.pt((x0 + x1) / 2, hc + .13, s["z0"] - .45); R.fit(c, "RIVERSIDE SCHOOL", q[0], q[1], 7 * p, .42 * p, "fff8e6")
    for x in (x0, (x0 + x1) / 2 + 2.2, x1):                                       # canopy posts in front of the first row
        K.quad(c, x - .07, x + .07, 0, hc, s["z0"] - .38, "f4ead2", 1.8)
    K.quad(c, x0, x1, .0, s["h0"] + .1, s["z0"] - .04, TEAL3, 1.8)                    # front wall
    for i in range(12):
        x = x0 + .7 + i * (x1 - x0 - 1.4) / 11; q = K.pt(x, .34, s["z0"] - .05)
        R.star(c, q[0], q[1], .16 * p, "fff8e6", 1) if i % 2 else None
    line(c, (K.pt(x0, 1.0, s["z0"] - .06), K.pt(x1, 1.0, s["z0"] - .06)), "f4ead2", .05 * p)
    for i in range(14):
        x = x0 + i * (x1 - x0) / 13; line(c, (K.pt(x, s["h0"], s["z0"] - .06), K.pt(x, 1.0, s["z0"] - .06)), "f4ead2", .035 * p)


def hurdle(c, xm, z, hm=.76, wd=1.0, side=True, col=TEAL):
    """side=True: seen from the side of the runner (the bar runs into depth)"""
    p = K.pz(z)
    if side:
        for dz in (.42, -.42):
            zz = z + dz; q = K.pz(zz)
            line(c, (K.pt(xm - .45, .03, zz), K.pt(xm + .04, .03, zz), K.pt(xm + .04, hm, zz)), "8a94a0", max(3, .05 * q))
        poly(c, [K.pt(xm + .04, hm + .05, z + .5), K.pt(xm + .04, hm + .05, z - .5), K.pt(xm + .04, hm - .14, z - .5), K.pt(xm + .04, hm - .14, z + .5)], "fdfbf6", 2)
        K.quad(c, xm, xm + .08, hm - .14, hm + .05, z - .5, col, 1.8)
    else:
        for s in (-1, 1):
            K.quad(c, xm + s * wd * .42 - .025, xm + s * wd * .42 + .025, 0, hm, z, "8a94a0", 1.5); K.sidequad(c, xm + s * wd * .42, z - .45, z, 0, .05, "6a7480", 1.4)
        x0, y0, x1, y1 = K.quad(c, xm - wd / 2, xm + wd / 2, hm - .15, hm + .05, z - .01, "fdfbf6", 2)
        for i in range(3):
            rect(c, x0 + (x1 - x0) * (.08 + i * .34), y0 + 2, (x1 - x0) * .16, y1 - y0 - 4, col)
    return p


def field_side(L, o, start):
    """grass, eight lanes, near infield"""
    c, n = L.ctx["mid"], L.ctx["near"]
    zf = Z0 + 8 * LANE
    grass(c, zf, 48, "a2d486", "8fcc6c", 3, 160, 2.4)
    lanes_side(c, Z0)
    for z in (Z0 - .10, zf + .10):                                             # white kerb
        fquad(c, -60, 60, z - .07, z + .07, "f8f2e4")
    grass(c, .5, Z0 - .17, "8cc866", "66ad4e", 7, 260, 1.3)
    if start:
        fquad(c, SX - .05, SX + .05, Z0, zf, WHITE)
        for i in range(1, 9):
            floor_text(c, str(i), SX - 1.5, lane_z(i), .62, WHITE, .95)
    else:
        for i in range(2):                                                     # checkered finish
            for j in range(32):
                z = Z0 + 8 * LANE * j / 32; fquad(c, FX + i * .28, FX + (i + 1) * .28, z, z + 8 * LANE / 32, "fdfbf6" if (i + j) % 2 else "3a3540", .95)
        fquad(c, FX - .07, FX, Z0, zf, WHITE)
        for i in range(1, 9):
            floor_text(c, str(i), FX + 1.5, lane_z(i), .62, WHITE, .95)
    # flat strip of dry air between track and stand: paving
    fquad(c, -60, 60, zf + .2, zf + 1.5, "e6dcc6")
    for k in range(-36, 37):
        line(c, (K.pt(k * 1.2, 0, zf + .2), K.pt(k * 1.2, 0, zf + 1.5)), "cfc4ac", 1.5)


def flowers(n, seed=1):
    rng = random.Random(seed)
    cols = ("66ad4e", "8cc866", "4f9440")
    for k in range(60):                                                       # near blades at the lower edge
        u = k * 41 + rng.uniform(-16, 16); hh = rng.uniform(26, 78)
        poly(n, [(u - 8, H + 5), (u + 8, H + 5), (u + rng.uniform(-24, 24), H - hh)], cols[k % 3], 1.2)
    for k in range(9):
        u = rng.uniform(0, W); v = H - rng.uniform(40, 84)
        line(n, ((u, H + 5), (u, v)), "4f9440", 3)
        for a in range(6):
            oval(n, u + 9 * math.cos(a * math.pi / 3), v + 9 * math.sin(a * math.pi / 3), 6, 6, ("ffffff", "ffd0dc")[k % 2], 1.2)
        oval(n, u, v, 6, 6, "ffcf4a", 1.2)


def side(L, o, start):
    tod = o["tod"]
    with CS.on():
        backdrop(L, tod, 430, 46, 6 if not start else -36)
        c = L.ctx["mid"]
        field_side(L, o, start)
        light_mast(L, "mid", -16.5, 21); light_mast(L, "mid", 12.5 if not start else 14, 21)
        zf = Z0 + 8 * LANE
        if not start:
            mesh_fence(c, 3.4, 40, 18.6, 1.5); mesh_fence(c, -40, -14, 18.6, 1.5)
            stand_(L, o)
            f = L.front(CS.zy(zf + .75))                                          # timing tower behind lane 1 at the finish line
            z, x = zf + .75, FX + .1
            for k, h in enumerate((1.35, .9, .45)):                                   # stairs with judges' steps
                K.box3(f, x + .15 + k * .0, x + 1.3, z - .5 + (2 - k) * -.0 + k * .0, z + .5, h - .45, h, ("f4ead2", TEAL3)[k % 2], lw=1.8) if k else None
            K.box3(f, x + .15, x + 1.3, z - .3, z + .5, 0, 1.35, "f4ead2", lw=2); K.quad(f, x + .25, x + 1.2, .25, 1.05, z - .31, TEAL, 1.6)
            q = K.pt(x + .72, .5, z - .32); R.fit(f, "FINISH", q[0], q[1], .84 * K.pz(z), .3 * K.pz(z), "fff8e6")
            for zz, lay in ((Z0 - .22, L.front(CS.zy(Z0 - .22))), (zf + .22, L.front(CS.zy(zf + .22)))):      # posts of the tape
                K.quad(lay, FX - .05, FX + .05, 0, 1.25, zz, "fdfbf6", 2); K.quad(lay, FX - .05, FX + .05, .8, 1.0, zz - .001, CRIM, 1.4); K.quad(lay, FX - .05, FX + .05, .3, .5, zz - .001, CRIM, 1.4)
                K.quad(lay, FX - .16, FX + .16, 0, .05, zz, "6a7480", 1.4)
            if o["clutter"]:
                f = L.front(CS.zy(15.6))
                for i in range(4):                                                   # stacked hurdles
                    hurdle(f, 7.8 + i * .16, 15.6, side=False)
                K.box3(f, 10.4, 11.6, 15.4, 15.9, 0, .5, "e0a05a", lw=1.8)
                for i in range(4):
                    q = K.pt(10.55 + i * .28, .6, 15.7); oval(f, q[0], q[1], .13 * K.pz(15.6), .13 * K.pz(15.6), ("ef7a3a", "f7d77a", "fdfbf6", "ef7a3a")[i], 1.6)
        else:
            mesh_fence(c, -40, 40, 18.6, 1.5)
            K.box3(c, 5.4, 9.8, 17.2, 19.6, 0, 2.4, "cfe0d2", lw=2)                      # equipment shed
            poly(c, [K.pt(5.1, 2.4, 17), K.pt(10.1, 2.4, 17), K.pt(9.6, 3.3, 18.4), K.pt(5.6, 3.3, 18.4)], TEAL, 2)
            K.quad(c, 6.2, 8.0, 0, 1.95, 17.15, "8fb8a8", 2); K.quad(c, 8.6, 9.4, 1.0, 1.7, 17.15, "cfe8f2", 1.6)
            line(c, (K.pt(7.1, 0, 17.14), K.pt(7.1, 1.95, 17.14)), "6a9a8a", 2.5); q = K.pt(7.1, 2.05, 17.13); R.fit(c, "SPORTS SHED", q[0], q[1], 1.9 * K.pz(17.1), 15, INK)
            f = L.front(CS.zy(zf + .9))                                              # starter's step + high-jump mat
            K.box3(f, SX - 1.0, SX + .2, zf + .5, zf + 1.2, 0, .42, CRIM, lw=2); K.box3(f, SX - 2.6, SX - 1.6, zf + .7, zf + 1.1, 0, .30, "f4ead2", lw=1.6)
            f = L.front(CS.zy(16.6)); K.box3(f, 0.2, 4.0, 16.6, 18.2, 0, .6, "4a90a8", lw=2.2); K.quad(f, .2, 4.0, .22, .34, 16.59, "fff4dc", 1)
            for x in (0.0, 4.2):
                K.quad(f, x - .04, x + .04, 0, 1.9, 16.5, "fdfbf6", 1.8)
            line(f, (K.pt(0, 1.4, 16.5), K.pt(4.2, 1.4, 16.5)), CRIM, 5)
            for i in range(1, 9):                                                    # starting blocks
                z = lane_z(i); lay = L.front(CS.zy(z) - 2)
                p = K.pz(z); a = K.pt(SX - .95, .02, z); b = K.pt(SX - .15, .02, z)
                line(lay, (a, b), "4a5664", .07 * p)
                for dx, dz in ((-.72, .14), (-.42, -.14)):
                    q = [K.pt(SX + dx, .02, z + dz), K.pt(SX + dx + .20, .02, z + dz), K.pt(SX + dx - .02, .22, z + dz)]; poly(lay, q, CRIM if i != 8 else "f2b733", 1.8)
        if o["clutter"]:                                                            # near infield things (in front of the lanes)
            zc = Z0 - .62
            for x in (-7.6, -1.4, 6.0) if not start else (-7.0, 1.4, 6.6):
                f = L.front(CS.zy(zc)); sets_campus.cone(f, x, zc)
        light_l = L.ctx["mid"]
        if tod == "dusk":
            L.light("mid", 1980, 700, 1200, "ffb060", .35)
        flowers(L.ctx["near"], 3 if start else 1)


def down(L, o):
    """Over Ben's shoulder: lane 8 in front of him, the red tape 98 metres away."""
    tod = o["tod"]
    with CD.on():
        f, c = L.ctx["far"], L.ctx["mid"]
        R.sky_layer(L, tod, 480, seed=14, sun=(lambda t: (560, 150, 44) if t == "day" else (700, 400, 60)))
        skyline(f, 478, 7, lit=0 if tod == "day" else .45); hills(f, 484)
        K.ground_band(f, 60, 900, "a2d486", "98d07a")
        school(f, -20, 170, 12)
        tree_line(f, 150, -130, -26, 4, (8, 13), step=5); tree_line(f, 150, 16, 150, 9, (8, 13), step=5)
        grass(c, .5, 160, "a2d486", "66ad4e", 5, 420, 2.2)
        lanes_deep(c, -8 * LANE + LANE / 2, .4, 128)
        xr = LANE / 2
        fquad(c, xr + .03, xr + .17, .4, 128, "f8f2e4"); fquad(c, -8 * LANE + LANE / 2 - .17, -8 * LANE + LANE / 2 - .03, .4, 128, "f8f2e4")
        # start line right in front of him, lane numbers, marks every ten metres at the edge
        fquad(c, -8 * LANE + LANE / 2, xr, 3.0, 3.1, WHITE)
        for i in range(1, 9):
            floor_text(c, str(i), (i - 8) * LANE, 4.3, .75, WHITE, .95)
        zt = 98.
        fquad(c, -8 * LANE + LANE / 2, xr, zt, zt + 1.6, "fdfbf6")
        # stand along the left side
        xs = -13.2
        x = xs - 5 * .95
        K.sidequad(c, x, 16, 60, 0, 5.4, "e6d9bf", 1.6)
        for k in reversed(range(5)):                                                 # rows step away from the track
            x, h = xs - k * .95, .6 + k * .46
            K.sidequad(c, x, 16, 60, 0 if k == 0 else h - .46, h, TEAL3 if k == 0 else "e6d9bf", 1.2)
            poly(c, [K.pt(x, h, 60), K.pt(x - .95, h, 60), K.pt(x - .95, h, 16), K.pt(x, h, 16)], "fff8e6", 1, out=False)
            K.sidequad(c, x - .4, 16.2, 59.8, h + SEAT - .06, h + SEAT + .02, "e9c98a", 1)
        x = xs - 5 * .95
        poly(c, [K.pt(xs + .3, 5.6, 60), K.pt(x - .3, 5.6, 60), K.pt(x - .3, 5.6, 15.6), K.pt(xs + .3, 5.6, 15.6)], "cfe6e0", 1.4)
        K.sidequad(c, xs + .3, 15.6, 60, 5.6, 6.1, TEAL, 1.8)
        for z in (15.8, 26, 37, 48, 59.6):
            K.quad(c, xs + .2, xs + .34, 0, 5.6, z, "f4ead2", 1.4)
        K.quad(c, x - .1, xs + .1, 0, .6, 15.9, TEAL3, 1.4)
        for z, s in ((64, -1), (84, -1), (30, 1), (52, 1), (80, 1)):                     # masts, trees on the right
            if s > 0:
                K.tree3(c, 13 + z * .12, z, 7, z, kind="round")
            else:
                light_mast(L, "mid", -15, z)
        light_mast(L, "mid", 9.5, 40); light_mast(L, "mid", 9.5, 88)
        mesh_fence(c, 7.6, 60, 27, 1.4)
        for z in range(10, 100, 10):                                                 # distance boards
            K.quad(c, xr + .65, xr + 1.25, .25, .72, z, "fdfbf6", 1.4); K.quad(c, xr + .92, xr + .98, 0, .25, z, "6a7480", 1)
            q = K.pt(xr + .95, .33, z - .01); R.fit(c, str(100 - z), q[0], q[1], .5 * K.pz(z), .36 * K.pz(z), CRIM)
        for s in (-8 * LANE + LANE / 2 - .4, xr + .4):                                   # finish arch, tiny
            K.quad(c, s - .12, s + .12, 0, 3.6, zt, "fdfbf6", 1.2)
        K.quad(c, -8 * LANE + LANE / 2 - .5, xr + .5, 2.9, 4.3, zt, CRIM, 1.4)
        q = K.pt(-7 * LANE / 2, 3.2, zt); R.fit(c, "FINISH", q[0], q[1], 7 * K.pz(zt), 1.1 * K.pz(zt), "fff8e6")
        flowers(L.ctx["near"], 6) if False else None


def bench_(L, o):
    """Coach's bench: long team bench under a small roof, fence and trees behind it, track edge in front."""
    tod = o["tod"]
    with CB.on():
        f, c = L.ctx["far"], L.ctx["mid"]
        backdrop(L, tod, 520, 46, -30, 19)
        grass(c, 3.9, 48, "a2d486", "7cc05c", 9, 420, 1.6, zt=12)
        tree_line(c, 13, 5.6, 26, 12, (4.4, 6), step=3.4); tree_line(c, 14, -26, -7, 15, (4.4, 6), step=3.4)
        for x, s in ((-6.6, 1), (3.0, 2), (6.4, 4)):
            K.bush3(c, x, 10.4, 2.2, .95, s, flowers=("ffd0dc", "fff4dc") if s % 2 else None)
        mesh_fence(c, -14, 14, 9.2, 1.9, 2.3)
        K.quad(c, -7.7, -5.3, .75, 1.55, 9.15, TEAL, 2); q = K.pt(-6.5, 1.03, 9.14); R.fit(c, "GO RIVERSIDE!", q[0], q[1], 2.1 * K.pz(9.1), 40, "fff8e6")
        fquad(c, -3.4, 3.4, 5.0, 7.3, "e6dcc6")                                           # paved patch
        for k in range(-4, 5):
            line(c, (K.pt(k * .75, 0, 5.0), K.pt(k * .75, 0, 7.3)), "cfc4ac", 1.8)
        zb = 6.0
        K.quad(c, -2.9, 2.9, 0, 2.15, 7.05, "d4ece6", 2.2, .55)                               # clear back of the shelter
        for x in (-2.9, -.97, .97, 2.9):
            K.quad(c, x - .04, x + .04, 0, 2.25, 7.04, TEAL, 1.8)
        for x in (-2.0, 0, 2.0):
            a, b = K.pt(x - .3, .6, 7.03), K.pt(x + .3, 1.9, 7.03); line(c, (a, b), "ffffff", 9, .5)
        K.box3(c, -3.05, 3.05, 5.75, 7.1, 2.25, 2.42, TEAL, lw=2.4)
        K.bench(c, 0, zb + .22, 4.6, "e9c98a", TEAL2, back=True)
        L.seat_px = None
        if o["clutter"]:
            f2 = L.front(CB.zy(5.5)); K.ball(f2, -3.3, 5.5, .13, "ef7a3a")
            for i, x in enumerate((3.35, 3.6, 3.85)):
                p = K.pz(5.9); q = K.pt(x, 0, 5.9); S.box(c, q[0] - .07 * p, q[1] - .26 * p, .14 * p, .26 * p, ("9ad4ea", "f7d77a", "9ad4ea")[i], 5, 1.8); S.box(c, q[0] - .045 * p, q[1] - .32 * p, .09 * p, .07 * p, CRIM, 2, 1.4)
        c2 = L.ctx["mid"]                                                              # the track: lane 1 side runs along the lower edge
        fquad(c2, -30, 30, .5, 3.9, BRICK); fquad(c2, -30, 30, 3.84, 3.98, "f8f2e4")
        fquad(c2, -30, 30, 2.66, 2.72, WHITE, .95)
        rng = random.Random(3)
        for _ in range(260):
            z = rng.uniform(1.9, 3.8); u, v = K.pt(rng.uniform(-4, 4), 0, z); p = K.pz(z); oval(c2, u, v, rng.uniform(.01, .05) * p, .008 * p, rng.choice((dk(BRICK, .2), lt(BRICK, .2))), 0, .4, out=False)


@stage("lp_track", tod="day")
def _track(L, o):
    """School athletics track: eight brick-red lanes, teal stand, brick school. +start +down +bench = other cameras of the same field."""
    {"start": lambda: side(L, o, True), "down": lambda: down(L, o), "bench": lambda: bench_(L, o)}.get(o["variant"], lambda: side(L, o, False))()


reg_layers("lp_track")
_lanes = {f"lane{i}": lane_z(i) for i in range(1, 9)}
_fl = [[(-9, 18), (9, 18), (4.9, 4.05), (-4.6, 4.05)]]
register("lp_track", CS, dict(center=(-1.2, _lanes["lane8"]), finish=(FX, _lanes["lane8"]), beside=(4.3, 4.3), rail=(-3.2, 4.25), coach=(FX - .9, 4.25), judge=(1.8, 15.2), **{k: (-1.5, z) for k, z in _lanes.items()}),
         _fl, [("tower", FX + .2, FX + 1.5, 14.7, 15.7), ("stand", STAND["x0"], STAND["x1"], 17, 23)], z_main=_lanes["lane8"],
         finish_x=CS.P2(FX, 0, _lanes["lane8"])[0], tape=(CS.P2(FX, .95, Z0 - .22), CS.P2(FX, .95, Z0 + 8 * LANE + .22)), props=dict(tape_near=CS.P2(FX, .95, Z0 - .22), tape_far=CS.P2(FX, .95, Z0 + 8 * LANE + .22)),
         framings=dict(finish=(1700, 860, 1300), stand=(700, 610, 1000), run=(1000, 900, 1100)),
         note="Run left to right. lane1 (far) .. lane8 (near, Ben). Tape between props.tape_near and tape_far. Seats of the stand: lp_sets_track.stand_spots().")
register("lp_track+start", CS, dict(center=(SX - .4, _lanes["lane8"]), starter=(SX - .4, Z0 + 8 * LANE + .8), after=(SX + 1.6, _lanes["lane8"]), beside=(1.0, 4.2), **{k: (SX - .35, z) for k, z in _lanes.items()}),
         _fl, [("mat", 0, 4.2, 16.5, 18.2)], z_main=_lanes["lane8"], start_x=CS.P2(SX, 0, _lanes["lane8"])[0],
         framings=dict(start=(760, 880, 1250), after=(1240, 880, 1300)), note="Hands on the line at start_x (moves with the lane: use LP.pt). Starter stands ON a .42 m box: feet y = LP.pt(key, x, z, .42).")
register("lp_track+down", CD, dict(center=(0, 2.5), lane7=(-LANE, 4.6), lane6=(-2 * LANE, 4.4), lane5=(-3 * LANE, 4.7), lane4=(-4 * LANE, 4.5), lane3=(-5 * LANE, 4.8), far=(0, 40)), [[(-9.1, 120), (.6, 120), (3, 1.9), (-9.1, 1.9)]],
         z_main=2.5, tape=(CD.P2(-9.1, 1.0, 98), CD.P2(.6, 1.0, 98)), rects=dict(arch=CD.rect(-9.6, 1.1, 0, 4.3, 98)), framings=dict(tape=(1230, 480, 760), shoulder=(1330, 800, 1500)),
         note="Seen from behind the start: everybody faces AWAY from us (use back views) or toward us when they come back.")
register("lp_track+bench", CB, dict(center=(-3.5, 5.0), coach=(1.6, 4.7), front=(0, 4.6), left=(-4.4, 5.0), right=(4.3, 5.0), track=(0, 3.3)), [[(-7, 9), (7, 9), (3.4, 3.0), (-3.4, 3.0)]],
         [("bench", -2.95, 2.95, 5.85, 7.1)], z_main=4.8, framings=dict(bench=(1200, 760, 1350), two=(1200, 720, 900)),
         seats=dict(omar=(.2, 6.0, 1), left=(-1.6, 6.0, 1), midl=(-.75, 6.0, 1), right=(1.7, 6.0, -1)), note="Seats are on the long bench. Fence and trees behind Omar are empty on purpose (c05_n1).")


def stand_spots(per=17, seed=0):
    """places in the stand for A.Audience(spots, bench=None) or lp_crowd.Crowd"""
    s = STAND
    return bleacher_spots(CS, s["x0"] + .3, s["x1"] - .3, s["z0"], s["rows"], per, s["dep"], s["rise"], s["h0"], s["aisles"], seed=seed)


# ------------------------------------------------------------------ alive
def _birds(c, wt, o, y=170, n=5):
    for i in range(n):
        x = (300 + i * 74 + 46 * math.sin(i * 2) + wt * 95) % (W + 300) - 150
        bird(c, x, y + 24 * math.sin(i * 1.7) + 10 * math.sin(wt * .8 + i), 17 + 3 * (i % 3), wt, "56627c", i * 1.3)


@LP.live("lp_track", "under")
def _live_track(c, wt, o):
    if o["tod"] != "night" and o["var"] != "bench":
        _birds(c, wt, o, 190 if o["var"] != "down" else 230)
    if o["var"] in ("", "start"):
        with CS.on():
            for i, x in enumerate((13.5, 16.5, 19.5) if o["var"] == "" else (-13.5, -10.5, 11.5)):
                q, g = K.pt(x, 6.2, 24), K.pt(x, 0, 24); p = K.pz(24)
                wave_flag(c, q[0], q[1], 2.1 * p, 1.25 * p, wt, (TEAL, CRIM, "f2b733")[i], "fff8e6", i, pole=g[1])


@LP.live("lp_track", "over")
def _live_bunting(c, wt, o):
    """sports-day bunting: extra=dict(bunting=1)"""
    if not o.get("bunting") or o["var"] not in ("", "start"):
        return
    cols = ("ef8a6b", "f7d77a", "2f8f8a", "fff4dc", "e2646a")
    for j, (x0, y0, x1, y1, sag) in enumerate(((-40, 60, 1230, 34, 70), (1170, 34, 2440, 90, 80))):
        pts = [(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + sag * 4 * u * (1 - u)) for u in (i / 40 for i in range(41))]
        line(c, pts, "6a5a5a", 4)
        for i in range(15):
            u = (i + .5) / 15; x, y = pts[int(u * 40)]; a = .16 * math.sin(wt * 3 + i * .8 + j)
            c.save(); c.translate(x, y); c.rotate(a); poly(c, [(-28, 0), (28, 0), (0, 66)], cols[i % 5], 2.4); c.restore()
