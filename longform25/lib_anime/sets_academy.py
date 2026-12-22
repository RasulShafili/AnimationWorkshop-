"""lib_anime SCHOOL / PUBLIC interiors (ported from rankzero): main_hall, hallway, cafeteria, chem_lab, gym, office, assembly. World metres, see sets_engine."""
import math
import random

import sets_engine as R
from sets_engine import (K, S, I, Cam, W, H, WHITE, GOLD, GOLD2, VIO, VIO2, LAV, LAV2, NAVY, CRIM, ROSE, MINT, SAND, SEAT_M, TABLE_M,
                     box_floor, register, stage, rect, poly, oval, line, grad, halo, label, lt, dk, hexmix, fin)

NAMES = ["grand_lobby", "grand_lobby+board", "grand_lobby:night+board", "school_corridor", "school_corridor+withkit", "school_corridor+corridor", "dining_hall", "laboratory", "gym",
         "gym+withvending", "office", "office:dusk", "assembly_hall", "assembly_hall+withaudience", "assembly_hall+stage"]
LAYERS = dict(grand_lobby={}, school_corridor=dict(kit="gold KIT plate + stickers on the friend's extra-wide locker (off)"),
              dining_hall={}, laboratory={}, gym=dict(vending="chocolate vending machine standing on the floor (off; lift / drop it as a layer)"),
              office={}, assembly_hall=dict(audience="seated students, chairs within 3 m of the hero and the heroes' seats free (off)"))
WALL, SIDE = "f7f3fb", "ebe4f5"


def bench_row(c, xm, z, wm, col=VIO):
    return K.bench(c, xm, z, wm, col, GOLD2, back=False, dm=.4)


# ================================================================== MAIN HALL + RANKING BOARD
MH = Cam(620, 2.2, 1040)
MH_Z, MH_HW, MH_C = 13.5, 9.0, 7.6
MH_BOARD = (-3.6, 3.6, 1.55, 6.35)
MHB = Cam(690, 1.75, 1260)                                               # closer board camera
MHB_Z = 8.6


def board_layout(cam, z, brd, rows=8):
    """Exact text rectangles of the board (px): title, rows r1..rN with rank / icon / name / score cells, footer."""
    x0, x1, h0, h1 = brd
    out = dict(board=cam.rect(x0, x1, h0, h1, z), title=cam.rect(x0 + .35, x1 - .35, h1 - .78, h1 - .16, z),
               footer=cam.rect(x0 + .35, x1 - .35, h0 + .12, h0 + .56, z))
    top, bot = h1 - .92, h0 + .68
    rh = (top - bot) / rows
    for k in range(rows):
        a, b = top - (k + 1) * rh + .035, top - k * rh - .035
        n = f"r{k + 1}"
        out[n] = cam.rect(x0 + .35, x1 - .35, a, b, z)
        out[n + "_rank"] = cam.rect(x0 + .4, x0 + 1.35, a, b, z)
        out[n + "_icon"] = cam.rect(x0 + 1.45, x0 + 1.45 + (b - a), a, b, z)
        out[n + "_name"] = cam.rect(x0 + 2.05, x1 - 1.75, a, b, z)
        out[n + "_score"] = cam.rect(x1 - 1.65, x1 - .42, a, b, z)
    return out


def draw_board(L, c, z, brd, rows=8, tod="day"):
    """Ranking board: gold frame with wings and crest, dark blank panel, faint empty row slots (rows are drawn by the shots)."""
    x0, x1, h0, h1 = brd
    K.box3(c, x0 - .42, x1 + .42, z - .28, z, h0 - .42, h1 + .42, WHITE)
    K.quad(c, x0 - .3, x1 + .3, h0 - .3, h1 + .3, z - .29, GOLD, 2.4)
    K.quad(c, x0 - .13, x1 + .13, h0 - .13, h1 + .13, z - .295, GOLD2, 1.8)
    K.quad(c, x0, x1, h0, h1, z - .3, "1d1846", 2)
    R_ = board_layout(R.CAMS_ACTIVE[0], z - .3, brd, rows)
    x, y, w, h = R_["title"]
    rect(c, x, y, w, h, "2f2768")
    for k in range(rows):
        x, y, w, h = R_[f"r{k + 1}"]
        S.box(c, x, y, w, h, "282158" if k % 2 else "2c2562", 5, 0)
        S.box(c, x, y, w, h, "282158" if k % 2 else "2c2562", 5, 1.2, .9)
    x, y, w, h = R_["footer"]
    S.box(c, x, y, w, h, "3a2f78", 5, 1.2)
    # corner studs + lamps on the frame
    p = K.pz(z)
    for xm in (x0 - .21, x1 + .21):
        for k in range(8):
            a, b = K.pt(xm, h0 + (h1 - h0) * (k + .5) / 8, z - .3)
            oval(c, a, b, .06 * p, .06 * p, "fff4cc", 1.2)
    # crest with wings on top
    a, b = K.pt((x0 + x1) / 2, h1 + .5, z - .32)
    for s in (-1, 1):
        for k in range(5):
            an = .1 + k * .2
            tip = (a + s * math.cos(an) * (1.75 - k * .16) * p, b - math.sin(an) * 1.0 * p + .1 * p)
            poly(c, [(a + s * .25 * p, b + (.18 - k * .06) * p), (tip[0], tip[1]), (tip[0] - s * .12 * p, tip[1] + .13 * p), (a + s * .25 * p, b + (.3 - k * .06) * p)],
                 "fff2cf" if k % 2 else WHITE, 1.6)
    R.crest(c, a, b, .5 * p, VIO)
    if tod == "night":
        L.light("far", *K.pt((x0 + x1) / 2, (h0 + h1) / 2, z), 900, "8f7cff", .16)


@stage("grand_lobby")
def _main_hall(L, o):
    """Grand lobby: marble floor, pillars, arched windows, the RANKING BOARD in the middle. +board = closer view."""
    tod, close = o["tod"], o["variant"] == "board"
    L.interior = True
    f, c, sk, n = L.ctx["far"], L.ctx["mid"], L.ctx["sky"], L.ctx["near"]
    cam, zw, hw, ce = (MHB, MHB_Z, 6.6, 6.9) if close else (MH, MH_Z, MH_HW, MH_C)
    brd = (-3.1, 3.1, 1.15, 5.15) if close else MH_BOARD
    R.CAMS_ACTIVE[0] = cam
    if tod == "night":
        L.night_k = .3
    with cam.on():
        R.hall_room(L, zw, hw * 2, ce, WALL, SIDE, ("f3eef8", "ded4ee"), "stone", 1.0, (1.1, LAV), True, None, light_col="fff0cc")
        zs = (4.6, 6.4) if close else (4.4, 7.0, 9.6)
        for z in zs:
            for s in (-1, 1):
                R.side_arch(L, s * hw, z, z + 1.35, 1.5, 4.9 if close else 5.4, tod, "trees" if z == zs[-1] else "sky", int(z * 10 + s))
        for s in (-1, 1):
            R.arch_window(L, "far", s * (5.05 if close else 6.35), 1.3, 1.4 if close else 1.9, 3.3 if close else 4.4, zw, tod, "tower", seed=5 + s)
        draw_board(L, f, zw - .05, brd, 8, tod)
        # carpet, floor star
        K.hquad(c, -1.5, 1.5, .9, zw - .9, .005, VIO, 1.6)
        for s in (-1, 1):
            K.hquad(c, s * 1.38 - .06, s * 1.38 + .06, .9, zw - .9, .006, GOLD, 0, out=False)
        if not close:
            pts = [cam.pt(math.cos(k * math.tau / 60) * 2.1, .007, 7.4 + math.sin(k * math.tau / 60) * 2.1) for k in range(60)]
            poly(c, pts, GOLD, 1.6); poly(c, [((x - 1200) * .92 + 1200, (y - cam.zy(7.6)) * .92 + cam.zy(7.6)) for x, y in pts], "f7f3fc", 1.4)
            q = []
            for i in range(10):
                a = -math.pi / 2 + i * math.pi / 5
                r = 1.6 if i % 2 == 0 else .7
                q.append(cam.pt(math.cos(a) * r, .008, 7.4 - math.sin(a) * r))
            poly(c, q, VIO, 1.6)
        # plinth under the board with trophies, rope posts
        zz = zw - .75
        K.box3(c, -3.4, 3.4, zz, zw - .1, 0, .55 if close else .75, WHITE)
        K.quad(c, -3.5, 3.5, .55 if close else .75, .63 if close else .83, zz - .03, GOLD, 1.4)
        for k in range(7):
            x, y = K.pt(-2.7 + k * .9, .63 if close else .83, zz + .2)
            R.trophy(c, x, y, (1.5 if k % 2 else 1.9) * K.pz(zz), ("f2c330", "d8d4e8", "e0a060")[k % 3])
        px = (3.95, 5.9) if close else (4.35, 8.3)
        for s in (-1, 1):
            for xm in px:
                R.pillar(c, s * xm, zw - .55, ce, .3 if close else .38)
        if not close:
            for s in (-1, 1):
                for z in (10.4, 7.8):
                    R.pillar(c, s * 7.9, z, ce, .36)
        for s in (-1, 1):
            R.hang_banner(c, s * (4.35 if not close else 5.9), ce - (1.5 if not close else 1.9), zw - 1.0, .74 if not close else .6, 2.1 if not close else 1.5, CRIM if s > 0 else VIO)
        R.ceil_lamps(L, [(-2.6, zw - 3.2), (2.6, zw - 3.2)] + ([] if close else [(-2.6, 6.6), (2.6, 6.6)]), ce, 1.2 if not close else .9, .3, tod == "dusk")
        zr = zw - 2.0
        posts = (-3.3, -2.0, 2.0, 3.3)
        fr = L.front(cam.zy(zr))
        for a, b in ((posts[0], posts[1]), (posts[2], posts[3])):
            pa, pb = K.pt(a, .88, zr), K.pt(b, .88, zr)
            line(fr, [(pa[0] + (pb[0] - pa[0]) * u / 12, pa[1] + math.sin(math.pi * u / 12) * .22 * K.pz(zr)) for u in range(13)], CRIM, .06 * K.pz(zr))
        for xm in posts:
            x, y = K.pt(xm, 0, zr)
            p = K.pz(zr)
            oval(fr, x, y, .16 * p, .05 * p, GOLD2, 1.4)
            line(fr, ((x, y), (x, y - .95 * p)), GOLD, .055 * p)
            oval(fr, x, y - .98 * p, .065 * p, .065 * p, GOLD, 1.4)
        if not close:
            for s in (-1, 1):
                bench_row(c, s * 6.6, 9.4, 2.2)
                R.planter(c, s * 5.4, 11.2, 1.5, 4 + s)
            # info desk left, vending-free kiosk right: own depth layer, people on the benches are behind them
            dk = L.front(cam.zy(5.6))
            K.box3(dk, -6.7, -4.5, 5.7, 6.4, 0, .95, WHITE); K.box3(dk, -6.8, -4.4, 5.6, 6.5, .95, 1.03, GOLD)
            R.plate(dk, -5.62, .32, 5.69, 1.5, .34, "INFORMATION", VIO2)
            x, y = K.pt(-6.1, 1.03, 6.0)
            p = K.pz(6.0)
            for k, cc in enumerate((ROSE, MINT, GOLD)):
                poly(dk, [(x + k * .24 * p, y), (x + (.18 + k * .24) * p, y), (x + (.18 + k * .24) * p, y - .26 * p), (x + k * .24 * p, y - .26 * p)], cc, 1.4)
            K.box3(dk, 4.9, 6.5, 5.9, 6.3, 0, .55, WHITE)                        # trophy case right
            K.quad(dk, 4.9, 6.5, .55, 2.05, 5.9, "d6dcfb", 1.8, .6)
            for hh in (.62, 1.3):
                K.quad(dk, 4.95, 6.45, hh - .05, hh, 5.95, GOLD, 1)
                for k in range(3):
                    x, y = K.pt(5.2 + k * .5, hh, 6.0)
                    R.trophy(dk, x, y, 1.7 * K.pz(6), ("f2c330", "d8d4e8", "e0a060")[(k + int(hh * 2)) % 3])
            for xm in (4.9, 6.5):
                K.quad(dk, xm - .03, xm + .03, .55, 2.1, 5.88, GOLD, 1.2)
            K.box3(dk, 4.85, 6.55, 5.85, 6.35, 2.05, 2.17, GOLD)
        else:
            for s in (-1, 1):
                R.planter(c, s * 4.7, 6.4, 1.35, 4 + s)
                bench_row(c, s * 5.3, 5.2, 1.6)


R.CAMS_ACTIVE = [MH]
register("grand_lobby", MH, dict(hero=(0, 6.6), center=(0, 7.4), left=(-2.4, 6.6), right=(2.4, 6.6), board_l=(-2.6, 10.6), board_r=(2.6, 10.6), front=(0, 4.6),
                               rival=(2.6, 8.6), crowd_a=(-3.6, 8.4), crowd_b=(3.9, 7.6), desk=(-4.9, 7.0)),
         [box_floor(8.6, 1.4, 12.6)],
         [("plinth", -3.5, 3.5, 12.6, 13.5), ("ropes_l", -3.5, -1.8, 11.35, 11.65), ("ropes_r", 1.8, 3.5, 11.35, 11.65), ("info", -6.8, -4.4, 5.6, 6.5),
          ("case", 4.85, 6.55, 5.85, 6.35), ("bench_l", -7.7, -5.5, 9.2, 9.6), ("bench_r", 5.5, 7.7, 9.2, 9.6), ("planter_l", -5.7, -5.1, 10.9, 11.5),
          ("planter_r", 5.1, 5.7, 10.9, 11.5)] + [("pillar", s * 7.9 - .4, s * 7.9 + .4, z - .4, z + .4) for s in (-1, 1) for z in (10.4, 7.8)],
         seats=dict(bench_l1=(-7.0, 9.4, "front"), bench_l2=(-6.2, 9.4, "front"), bench_r1=(6.2, 9.4, "front"), bench_r2=(7.0, 9.4, "front")),
         rects=board_layout(MH, MH_Z - .35, MH_BOARD), z_main=6.6, variants=["board"],
         note="rects: board, title, r1..r8 (+ _rank _icon _name _score), footer: exact px cells for rz_fx board rows. Panel is blank.")
register("grand_lobby+board", MHB, dict(hero=(0, 5.0), left=(-1.9, 5.2), right=(1.9, 5.2), front=(0, 3.6), board_l=(-2.4, 6.3), board_r=(2.4, 6.3)),
         [box_floor(6.2, 1.2, 7.7)],
         [("plinth", -3.5, 3.5, 7.8, 8.6), ("ropes_l", -3.5, -1.8, 6.5, 6.7), ("ropes_r", 1.8, 3.5, 6.5, 6.7), ("bench_l", -6.1, -4.5, 5.0, 5.4),
          ("bench_r", 4.5, 6.1, 5.0, 5.4)],
         rects=board_layout(MHB, MHB_Z - .35, (-3.1, 3.1, 1.15, 5.15)),
         note="Board close view (rows about 60 px high). :night+board = the glowing last line of the cold open.")


# ================================================================== HALLWAY (frontal window wall / +corridor)
HW = Cam(600, 1.95, 1080)
HW_Z = 6.6
HW_WIN = [(-6.25, 1.5), (-4.1, 1.5), (-1.95, 1.5)]                          # window centres, width
HW_WH = (1.15, 3.05)                                                     # sill height, height
HW_SCR = (2.45, 5.15, 2.45, 3.75)
HC = Cam(600, 1.95, 1080)
HC_Z, HC_HW = 17.0, 2.6


@stage("school_corridor")
def _hallway(L, o):
    """Hallway, window wall (three big windows that can bulge), lockers, screen. +corridor = one-point view down the hall."""
    tod = o["tod"]
    L.interior = True
    if o["variant"] == "corridor":
        return _corridor(L, o)
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    with HW.on():
        R.hall_room(L, HW_Z, 30, 4.3, WALL, SIDE, ("efe9f6", "d9cfea"), "tile", .7, (1.0, LAV), True, "panel", (4, 2))
        for k, (xm, wm) in enumerate(HW_WIN):
            R.arch_window(L, "far", xm, HW_WH[0], wm, HW_WH[1] - .1, HW_Z - .01, tod, "tower" if k == 1 else "trees", seed=30 + k, bars=1)
        K.quad(f, -7.6, -.95, .5, .92, HW_Z - .02, "ddd4ec", 1.6)               # radiator under the windows
        for k in range(44):
            xm = -7.5 + k * .15
            line(f, (K.pt(xm, .55, HW_Z - .03), K.pt(xm, .88, HW_Z - .03)), "bfb3d6", 2)
        # lockers right of the windows; the last one is the friend's wide locker (kit plate = layer)
        R.lockers(f, -.55, 5, HW_Z, .48, 2.0)
        wide = (2.05, 3.35)
        K.quad(f, wide[0] - .03, wide[1] + .03, 0, .12, HW_Z - .01, NAVY, 1.5)
        for a, b in ((wide[0], sum(wide) / 2), (sum(wide) / 2, wide[1])):
            K.quad(f, a + .01, b - .01, .12, 2.0, HW_Z - .01, "7a66c4", 1.8)
            for j in range(4):
                line(f, (K.pt(a + .15, 1.82 - j * .06, HW_Z - .02), K.pt(b - .15, 1.82 - j * .06, HW_Z - .02)), dk("7a66c4", .28), 2)
        K.quad(f, wide[0] - .03, wide[1] + .03, 2.0, 2.09, HW_Z - .02, GOLD, 1.5)
        for s in (-1, 1):
            line(f, (K.pt(sum(wide) / 2 + s * .07, .9, HW_Z - .02), K.pt(sum(wide) / 2 + s * .07, 1.12, HW_Z - .02)), "e8e4f4", 5)
        R.lockers(f, 3.6, 4, HW_Z, .48, 2.0)
        R.screen(f, sum(HW_SCR[:2]) / 2, HW_SCR[2], HW_Z - .02, HW_SCR[1] - HW_SCR[0], HW_SCR[3] - HW_SCR[2])
        R.swing_door(f, 6.35, HW_Z, 1.0, 2.15, sign="ROOM 12")
        R.poster_art(f, .62, 2.35, HW_Z - .01, .95, 1.35, "GRAND FINAL", "IN 3 WEEKS", VIO, "mask")
        K.clock(f, 1.75, 3.05, HW_Z - .01, .22, GOLD)
        for xm in (-7.25, -5.17, -3.02, -.8):                             # wall pilasters between the windows
            K.quad(f, xm - .14, xm + .14, 0, 4.05, HW_Z - .03, WHITE, 1.5)
            K.quad(f, xm - .19, xm + .19, 3.85, 4.0, HW_Z - .04, GOLD, 1.2)
            K.quad(f, xm - .19, xm + .19, 0, .3, HW_Z - .04, LAV2, 1.2)
        K.hquad(c, -14, 14, 4.05, 5.35, .004, VIO, 1.5)                        # runner carpet
        for zz in (4.17, 5.23):
            K.hquad(c, -14, 14, zz - .035, zz + .035, .005, GOLD, 0, out=False)
        R.planter(c, -6.0, 5.95, 1.25, 2)
        bench_row(c, -4.1, 5.8, 1.9, VIO)
        K.bin_(c, 1.62, 6.12, GOLD, .75, .4)
        kt = L.layer("kit", off=True)
        p = K.pz(HW_Z)
        R.plate(kt, sum(wide) / 2, 1.3, HW_Z - .03, .82, .32, "KIT", CRIM, "fff2cc", k=.78)
        for (dx, h_, cc) in ((-.45, .62, ROSE), (.4, .45, MINT), (.46, 1.0, GOLD)):
            x, y = K.pt(sum(wide) / 2 + dx, h_, HW_Z - .03)
            R.star(kt, x, y, .1 * p, cc, 1.4)
        x, y = K.pt(sum(wide) / 2 - .3, .95, HW_Z - .03)                     # rubber-duck sticker
        oval(kt, x, y, .1 * p, .075 * p, "ffd94a", 1.4); oval(kt, x + .07 * p, y - .09 * p, .055 * p, .055 * p, "ffd94a", 1.4)
        poly(kt, [(x + .12 * p, y - .1 * p), (x + .18 * p, y - .08 * p), (x + .12 * p, y - .06 * p)], "f28a2a", 1)


def _corridor(L, o):
    tod = o["tod"]
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    with HC.on():
        R.hall_room(L, HC_Z, HC_HW * 2, 3.6, WALL, SIDE, ("efe9f6", "d9cfea"), "tile", .65, None, True, "panel", (1, 6))
        for xm in (-.62, .62):
            R.swing_door(f, xm, HC_Z - .01, 1.1, 2.3)
        R.plate(f, 0, 2.62, HC_Z - .02, 2.2, .42, "MAIN HALL")
        for s, cols in ((-1, (VIO, "7a66c4")), (1, (VIO, "7a66c4"))):
            xm = s * HC_HW
            dz = 7.4 if s < 0 else 9.9
            for a, b in ((1.1, dz - .8), (dz + .8, 15.8)):
                k = 0
                z = a
                K.sidequad(f, xm * .999, a, b, 0, .12, NAVY, 1.2)
                while z + .48 <= b:
                    K.sidequad(f, xm - s * .01, z, z + .47, .12, 2.0, cols[k % 2], 1.6)
                    for j in range(3):
                        line(f, (K.pt(xm - s * .02, 1.82 - j * .06, z + .1), K.pt(xm - s * .02, 1.82 - j * .06, z + .36)), dk(VIO, .3), 1.6)
                    K.sidequad(f, xm - s * .02, z + .15, z + .32, 1.3, 1.39, GOLD, 1)
                    line(f, (K.pt(xm - s * .02, .95, z + .4), K.pt(xm - s * .02, 1.14, z + .4)), "e8e4f4", max(2, .025 * K.pz(z)))
                    z += .48; k += 1
                K.sidequad(f, xm - s * .02, a, z, 2.0, 2.09, GOLD, 1.2)
            K.sidequad(f, xm - s * .01, dz - .62, dz + .62, 0, 2.3, WHITE, 2)
            K.sidequad(f, xm - s * .02, dz - .5, dz + .5, 0, 2.15, "8a6fc4", 1.8)
            K.sidequad(f, xm - s * .03, dz - .3, dz + .3, 1.2, 1.9, "cfd6ff", 1.4)
            for k, (z0, cc) in enumerate(((2.6, ROSE), (4.6, GOLD), (12.2, MINT))):
                K.side_panel(f, xm - s * .01, z0, z0 + 1.0, 2.3, 3.05, cc, "poster", k)
        for z in (5.6, 9.2, 12.8):
            for s in (-1, 1):
                x, y = K.pt(s * (HC_HW - .32), 0, z)
        K.hquad(c, -.95, .95, .9, HC_Z - .4, .004, VIO, 1.4)
        for s in (-1, 1):
            K.hquad(c, s * .85 - .035, s * .85 + .035, .9, HC_Z - .4, .005, GOLD, 0, out=False)
        for z in (4.4, 8.0, 12.0):                                       # banners across the ceiling
            for s in (-1, 1):
                R.hang_banner(f, s * 1.55, 3.45, z, .62, .95, CRIM if int(z) % 3 else VIO, "star")
        for s, z in ((-1, 14.6), (1, 14.6)):
            R.planter(c, s * 2.15, z, 1.3, int(z))
        K.box3(c, HC_HW - .42, HC_HW - .02, 12.2, 12.8, .7, .88, "d8d4e8")
        K.bin_(c, -HC_HW + .1, 8.45, GOLD, .75, .4)


register("school_corridor", HW, dict(hero=(-1.0, 4.7), kid=(-4.1, 4.9), kid_l=(-4.9, 4.7), friend=(1.2, 4.7), center=(0, 4.7), right=(3.6, 4.7), front=(0, 3.4),
                             kit_locker=(2.7, 5.6), door=(6.1, 5.5), screen=(3.6, 5.5), exit_l=(-6.6, 4.4), exit_r=(6.6, 4.4), goat=(4.6, 5.4)),
         [box_floor(8.5, 1.4, 6.3)],
         [("bench", -5.05, -3.15, 5.55, 6.05), ("planter", -6.3, -5.7, 5.7, 6.3), ("bin", 1.42, 1.82, 6.1, 6.5)],
         seats=dict(bench_l=(-4.55, 5.8, "front"), bench_r=(-3.65, 5.8, "front")),
         doors=dict(room12=HW.door(6.35, HW_Z, 1.0, 2.15)),
         rects=dict(screen=HW.rect(*HW_SCR, HW_Z - .024), kit_locker=HW.rect(2.05, 3.35, .12, 2.0, HW_Z - .01), kit_plate=HW.rect(2.29, 3.11, 1.3, 1.62, HW_Z - .03),
                    **{f"window{k + 1}": HW.rect(xm - wm / 2, xm + wm / 2, HW_WH[0], HW_WH[0] + HW_WH[1] - .1, HW_Z - .01) for k, (xm, wm) in enumerate(HW_WIN)}),
         arch_r={f"window{k + 1}": round(wm / 2 * HW.pz(HW_Z)) for k, (xm, wm) in enumerate(HW_WIN)}, z_main=4.7, variants=["corridor", "withkit"],
         note="window1..3 = glass rectangles with a round top (radius arch_r) for the bulge FX. screen = POWER GLITCHES text by the shot. "
              "kit layer = KIT plate on the friend's double locker .")
register("school_corridor+corridor", HC, dict(hero=(0, 5.2), center=(0, 7), far=(0, 11.5), end=(0, 16), left=(-1.2, 5.0), right=(1.2, 5.6), host=(.4, 9.5), front=(0, 3.4)),
         [box_floor(2.2, 1.3, 16.6)], [("fountain", 2.15, 2.6, 12.2, 12.8), ("bin", -2.5, -2.05, 8.4, 8.9)],
         doors=dict(end_l=HC.door(-.62, HC_Z, 1.1, 2.3), end_r=HC.door(.62, HC_Z, 1.1, 2.3)), note="One-point walk-and-talk corridor.")


# ================================================================== CAFETERIA (the hero's lonely far table)
CF = Cam(560, 2.3, 1000)
CF_Z, CF_HW = 14.0, 9.5
CF_T = dict(a1=(-6.0, 5.4), a2=(-6.0, 8.0), b1=(-2.4, 10.6), b2=(-6.2, 10.8))  # crowded tables (2.4 x .8 m)
CF_BEN = (4.2, 7.0)                                                       # the hero's table centre; nothing within 3 m


def long_table(L, c, xm, z, wm=2.4, name="t"):
    K.bench(c, xm, z + .68, wm - .1, "8a6fc4", GOLD2, back=False, dm=.32)
    fr = L.front(K.zy(z - .4))
    K.table(fr, xm, z, wm, .8, TABLE_M, WHITE, leg_col="b9aed2")
    K.quad(fr, xm - wm / 2, xm + wm / 2, TABLE_M - .05, TABLE_M, z - .405, GOLD, 1.2)
    fb = L.front(K.zy(z - .7))
    K.bench(fb, xm, z - .68, wm - .1, "8a6fc4", GOLD2, back=False, dm=.32)
    return fr


def tray(c, xm, z, k):
    p = K.pz(z)
    K.hquad(c, xm - .22, xm + .22, z - .15, z + .15, TABLE_M + .012, (ROSE, MINT, "f0c86a")[k % 3], 1.4)
    x, y = K.pt(xm - .07, TABLE_M + .02, z)
    oval(c, x, y, .1 * p, .035 * p, "fffdf8", 1.2)
    oval(c, x, y - .012 * p, .065 * p, .026 * p, ("f2a63a", "8fc86a", CRIM)[k % 3], 1)
    x, y = K.pt(xm + .14, TABLE_M + .02, z)
    S.box(c, x - .03 * p, y - .12 * p, .06 * p, .12 * p, "ffffff", 2, 1.2)
    rect(c, x - .03 * p, y - .08 * p, .06 * p, .03 * p, VIO)


@stage("dining_hall")
def _cafeteria(L, o):
    """Big cafeteria: serving bar, crowded side on the left, the hero's lonely table on the right with 3 m of empty floor."""
    tod = o["tod"]
    L.interior = True
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    zw = CF_Z
    with CF.on():
        R.hall_room(L, zw, CF_HW * 2, 5.0, WALL, SIDE, ("f3ecf4", "ddd2ea"), "tile", .9, (1.1, "e9dcf0"), True, None)
        for z in (5.0, 7.6, 10.2):
            for s in (-1, 1):
                R.side_arch(L, s * CF_HW, z, z + 1.6, 1.2, 3.9, tod, "tower" if z == 7.6 else "trees", int(z * 7 + s))
        for xm in (3.3, 5.4, 7.5):
            R.arch_window(L, "far", xm, 1.2, 1.35, 2.9, zw, tod, "tower" if xm == 5.4 else "sky", seed=int(xm * 9))
        # serving bar
        zc = zw - 1.35
        K.quad(f, -7.6, .9, 1.15, 3.2, zw - .01, "f0eaf8", 1.8)
        for hh in (1.75, 2.35):
            K.quad(f, -7.4, .7, hh - .05, hh, zw - .03, GOLD, 1.3)
            for k in range(11):
                xm = -7.1 + k * .74
                x, y = K.pt(xm, hh, zw - .05)
                p = K.pz(zw)
                kd = (k + int(hh * 3)) % 4
                if kd == 0:
                    S.box(f, x - .16 * p, y - .3 * p, .32 * p, .3 * p, "c9c2dc", 3, 1.4); S.box(f, x - .19 * p, y - .33 * p, .38 * p, .05 * p, "a79ec2", 2, 1.2)
                elif kd == 1:
                    for j in range(4):
                        S.box(f, x - .18 * p, y - (.05 + j * .055) * p, .36 * p, .05 * p, ("ffffff", ROSE, "ffffff", MINT)[j], 2, 1)
                elif kd == 2:
                    for j in range(3):
                        S.box(f, x + (-.16 + j * .12) * p, y - .24 * p, .09 * p, .24 * p, ("f2a63a", CRIM, "8fc86a")[j], 3, 1.2)
                else:
                    f.new_path(); f.arc(x, y - .15 * p, .17 * p, 0, math.pi); f.close_path(); fin(f, "ffffff", 1.4)
        R.plate(f, -3.35, 3.32, zw - .02, 5.2, .62, "LUNCH TIME", VIO2)
        for k, t in enumerate(("PIZZA", "SOUP", "PASTA")):
            R.plate(f, -5.7 + k * 2.35, 2.62, zw - .04, 1.5, .36, t, "f7f1fb", VIO2)
        K.box3(c, -7.3, .7, zc, zc + .75, 0, .95, "efe8f8"); K.box3(c, -7.4, .8, zc - .06, zc + .8, .95, 1.03, "cfc8de")
        for k in range(8):
            K.quad(c, -7.2 + k * .99, -6.3 + k * .99, .14, .84, zc - .01, VIO if k % 2 else "8a6fc4", 1.5)
            R.star(c, *K.pt(-6.75 + k * .99, .49, zc - .02), .2 * K.pz(zc), GOLD, 1.2)
        for k in range(7):
            a = -7.0 + k * 1.08
            K.hquad(c, a, a + .85, zc + .12, zc + .6, 1.035, "a79ec2", 1.4)
            K.hquad(c, a + .06, a + .79, zc + .17, zc + .55, 1.04, ("f2a63a", "8fc86a", CRIM, "f6e2b8", "c8714f", "f7d77a", "e88aa6")[k], 0, out=False)
        for xm in (-7.1, -4.4, -1.8, .55):
            line(c, (K.pt(xm, 1.03, zc + .02), K.pt(xm, 1.5, zc + .02)), GOLD, 4)
        K.hquad(c, -7.2, .65, zc, zc + .4, 1.5, "e6ecff", 1.4, .55)
        K.box3(c, -7.3, .7, zc - .42, zc - .12, .84, .88, "d8d2e6")
        for xm in (-7.0, -4.4, -1.8, .4):
            K.leg(c, xm, zc - .27, .84, .05, "a79ec2")
        # tray return + bins + juice machine
        K.box3(c, 1.4, 2.2, zw - .9, zw - .1, 0, 1.0, WHITE); K.box3(c, 1.5, 2.1, zw - .8, zw - .2, 1.0, 1.7, CRIM)
        x, y = K.pt(1.8, 1.42, zw - .81)
        R.fit(c, "JUICE", x, y, .5 * K.pz(zw), .16 * K.pz(zw), "ffffff")
        for k, cc in enumerate((MINT, GOLD)):
            K.bin_(c, 8.4 + k * .55, zw - .7, cc, .95, .45)
        for xm in (2.35, 4.35, 6.45, 8.6):
            K.quad(f, xm - .15, xm + .15, 0, 4.75, zw - .02, WHITE, 1.4); K.quad(f, xm - .2, xm + .2, 4.5, 4.68, zw - .03, GOLD, 1.2)
        R.poster_art(f, -8.55, 1.5, zw - .01, 1.1, 1.6, "EAT WELL", "FEEL WELL", MINT, "wing")
        for xm, cc in ((-7.3, VIO), (-1.0, CRIM), (4.35, VIO), (7.4, CRIM)):
            R.hang_banner(f, xm, 4.85, zw - 2.6, .75, .95, cc, "star")
        R.ceil_lamps(L, [(-5.6, 10.6), (-1.9, 10.6), (1.9, 10.6), (5.6, 10.6), (-5.4, 7.2), (-1.8, 7.2), (1.8, 7.2), (5.4, 7.2)], 5.0, .75, .26, tod != "day")
        # crowded tables left, the hero's table right
        i = 0
        for nme, (xm, z) in sorted(CF_T.items(), key=lambda t: -t[1][1]):
            fr = long_table(L, c, xm, z)
            for k in range(3):
                tray(fr, xm - .75 + k * .75, z + (-.12 if k % 2 else .1), i); i += 1
        xm, z = CF_BEN
        long_table(L, c, xm, z)
        R.planter(c, 8.6, 9.6, 1.5, 3)
        R.planter(c, -8.6, 13.0, 1.5, 4)


_cs, _cb = {}, []
for _n, (_x, _z) in dict(CF_T, ben=CF_BEN).items():
    for _k, _dx in enumerate((-.75, 0, .75)):
        _cs[f"{_n}_far{_k + 1}"] = (_x + _dx, _z + .68, "front")
        _cs[f"{_n}_near{_k + 1}"] = (_x + _dx, _z - .68, "back")
    _cb.append((f"table_{_n}", _x - 1.25, _x + 1.25, _z - .9, _z + .9))
_bx, _bz = CF_BEN
_cs = {k: v for k, v in _cs.items() if 60 < CF.P2(v[0], SEAT_M, v[1])[0] < 2340}
register("dining_hall", CF, dict(center=(-1.6, 6.6), friend=(_bx - 3.0, _bz + .68), friend_near=(_bx - 3.0, 6.0), aisle=(-2.6, 5.0), front=(0, 4.2), line=(-2.0, 11.9), line2=(-3.2, 11.9),
                               girl2=(1.6, 8.6), girl_start=(-2.6, 8.2), girl_stop=(1.4, 5.8), hero_stand=(_bx - 1.7, 5.9), catch=(2.3, 5.2), back=(1.0, 12.4)),
         [box_floor(9.1, 1.4, 13.6)], _cb + [("bar", -7.4, .8, 12.2, 13.5), ("juice", 1.4, 2.2, 13.1, 13.9), ("planter", 8.3, 8.9, 9.3, 9.9)],
         seats=_cs, seat_hint="ben_far2 = the hero's own seat (faces the camera)",
         tops={f"table_{n}": CF.top(x - 1.2, x + 1.2, TABLE_M, z - .4) for n, (x, z) in dict(CF_T, ben=CF_BEN).items()},
         rects=dict(windows=CF.rect(2.6, 8.2, 1.2, 4.1, CF_Z)), props=dict(hero_tray=CF.P2(_bx, TABLE_M, _bz)), z_main=6.6,
         note="friend = exactly 3.0 m left of the hero's seat ben_far2 (same depth): the tape measure spans stand omar -> seat. the second girl sits on ben_far1 or ben_far3. "
              "the girl flies girl_start -> girl_stop (3 m) -> catch.")


# ================================================================== CHEMISTRY LAB
CL = Cam(570, 2.1, 1040)
CL_Z, CL_HW = 8.4, 6.0
CL_B = [(-2.9, 5.2), (2.9, 5.2), (-2.9, 7.0), (2.9, 7.0)]


def glassware(c, xm, h_, z, k):
    x, y = K.pt(xm, h_, z)
    p = K.pz(z)
    col = ("7fd8c0", "f2a63a", "e88aa6", "b79cf0", "8fc86a")[k % 5]
    kind = k % 4
    if kind == 0:                                                         # conical flask
        poly(c, [(x - .1 * p, y), (x + .1 * p, y), (x + .03 * p, y - .16 * p), (x + .03 * p, y - .25 * p), (x - .03 * p, y - .25 * p), (x - .03 * p, y - .16 * p)], "f1f4ff", 1.6, .85)
        poly(c, [(x - .095 * p, y - .01 * p), (x + .095 * p, y - .01 * p), (x + .055 * p, y - .1 * p), (x - .055 * p, y - .1 * p)], col, 1, .9)
    elif kind == 1:                                                       # rack of test tubes
        for q in range(4):
            tx = x + (-.12 + q * .08) * p
            S.box(c, tx - .02 * p, y - .22 * p, .04 * p, .2 * p, "f1f4ff", 4, 1.3, .9)
            rect(c, tx - .016 * p, y - .12 * p, .032 * p, .09 * p, ("e88aa6", "7fd8c0", "f2c330", "b79cf0")[q])
        S.box(c, x - .17 * p, y - .13 * p, .34 * p, .035 * p, "c99a5e", 2, 1.3); S.box(c, x - .17 * p, y - .03 * p, .34 * p, .035 * p, "c99a5e", 2, 1.3)
    elif kind == 2:                                                       # round flask on a tripod
        line(c, ((x - .09 * p, y), (x - .05 * p, y - .12 * p)), "6a6480", .018 * p); line(c, ((x + .09 * p, y), (x + .05 * p, y - .12 * p)), "6a6480", .018 * p)
        line(c, ((x - .08 * p, y - .12 * p), (x + .08 * p, y - .12 * p)), "6a6480", .02 * p)
        oval(c, x, y - .2 * p, .085 * p, .085 * p, "f1f4ff", 1.5, .9); S.box(c, x - .022 * p, y - .36 * p, .044 * p, .1 * p, "f1f4ff", 2, 1.3)
        c.new_path(); c.arc(x, y - .2 * p, .078 * p, .1, math.pi - .1); c.close_path(); c.set_source_rgb(*I.C(col)); c.fill()
    else:                                                                 # beaker
        S.box(c, x - .07 * p, y - .17 * p, .14 * p, .17 * p, "f1f4ff", 3, 1.5, .9); rect(c, x - .062 * p, y - .1 * p, .124 * p, .092 * p, col)


@stage("laboratory")
def _chem_lab(L, o):
    """Chemistry lab: four lab benches with sinks and glassware, blackboard, fume hood, shelves, periodic poster (ice = FX)."""
    tod = o["tod"]
    L.interior = True
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    zw = CL_Z
    with CL.on():
        R.hall_room(L, zw, CL_HW * 2, 3.5, "eef6f4", "dcebe8", ("e9eef0", "cfd8de"), "tile", .6, (1.0, "cfe4e0"), True, "panel", (3, 3), "f4f8f8")
        for z in (3.4, 5.2, 7.0):
            R.side_arch(L, -CL_HW, z, z + 1.1, 1.15, 3.0, tod, "tower" if z == 5.2 else "sky", int(z * 10))
        # board
        K.quad(f, -2.6, 2.6, 1.15, 2.9, zw - .01, GOLD, 2.2); K.quad(f, -2.5, 2.5, 1.25, 2.8, zw - .02, "2d4f52", 2)
        p = K.pz(zw)
        x, y = K.pt(-1.2, 2.42, zw - .03)
        R.fit(f, "TODAY: ICE + SALT", x, y, 2.3 * p, .23 * p, "e8f4f0")
        x0, y0 = K.pt(-2.1, 1.75, zw - .03)
        for k, t in enumerate(("H2O", "NaCl", "0 °C")):
            label(f, t, x0 + k * .78 * p, y0, .2 * p, ("e8f4f0", "ffe08a", "f7b6cf")[k])
        x, y = K.pt(1.55, 2.0, zw - .03)                                    # chalk drawing: snow crystal
        for k in range(6):
            a = k * math.pi / 3
            line(f, ((x, y), (x + math.cos(a) * .42 * p, y + math.sin(a) * .42 * p)), "e8f4f0", 3)
            for q in (-.5, .5):
                b = (x + math.cos(a) * .27 * p, y + math.sin(a) * .27 * p)
                line(f, (b, (b[0] + math.cos(a + q) * .13 * p, b[1] + math.sin(a + q) * .13 * p)), "e8f4f0", 2.4)
        K.quad(f, -2.5, 2.5, 1.08, 1.15, zw - .08, GOLD2, 1.4)
        for k, cc in enumerate(("ffffff", "ffe08a", "f7b6cf")):
            K.quad(f, -2.2 + k * .2, -2.06 + k * .2, 1.15, 1.18, zw - .08, cc, 1)
        # periodic poster (coloured cells only)
        K.quad(f, 2.95, 4.35, 1.5, 2.65, zw - .01, WHITE, 1.8)
        cols = (ROSE, MINT, "f7d77a", "c7b2e0", "9ad0e8")
        for i in range(9):
            for j in range(6):
                if j > 1 or i in (0, 8) or (j == 1 and i > 5):
                    K.quad(f, 3.03 + i * .14, 3.15 + i * .14, 2.38 - j * .15, 2.5 - j * .15, zw - .02, cols[(i * 2 + j) % 5], .8)
        R.swing_door(f, 5.2, zw, 1.0, 2.15, sign="LAB 3")
        K.clock(f, 3.65, 2.95, zw - .01, .18, GOLD)
        # cupboards on the left of the board with bottles
        K.box3(f, -5.5, -3.0, zw - .45, zw, 0, .95, WHITE); K.quad(f, -5.55, -2.95, .95, 1.03, zw - .48, "5f6a74", 1.5)
        for k in range(4):
            K.quad(f, -5.42 + k * .62, -4.88 + k * .62, .1, .88, zw - .46, "bfe0da", 1.4)
            x, y = K.pt(-5.0 + k * .62, .55, zw - .47); oval(f, x, y, 5, 5, GOLD, 1)
        for hh in (1.75, 2.3):
            K.quad(f, -5.5, -3.0, hh - .05, hh, zw - .2, GOLD, 1.4)
            for k in range(8):
                x, y = K.pt(-5.32 + k * .3, hh, zw - .2)
                cc = ("8fc86a", "f2a63a", "e88aa6", "b79cf0", "7fd8c0")[(k + int(hh * 4)) % 5]
                S.box(f, x - .08 * p, y - .25 * p, .16 * p, .25 * p, cc, 4, 1.4, .95); S.box(f, x - .04 * p, y - .32 * p, .08 * p, .08 * p, "5a5470", 2, 1.2)
                rect(f, x - .06 * p, y - .17 * p, .12 * p, .09 * p, "ffffff")
        for k in range(5):
            glassware(f, -5.2 + k * .5, 1.03, zw - .3, k)
        # right wall: fume hood, shower, safety signs
        K.box3(c, 5.0, 5.95, 5.3, 6.9, 0, .9, WHITE)
        K.sidequad(c, 5.0, 5.4, 6.8, 1.0, 2.4, "5a6478", 2); K.sidequad(c, 4.99, 5.45, 6.75, 1.3, 2.35, "bcd8e4", 1.6, .8)
        K.box3(c, 5.0, 5.95, 5.3, 6.9, 2.4, 3.1, WHITE)
        K.sidequad(c, 4.99, 5.6, 6.6, 2.6, 2.85, CRIM, 1.4)
        for k in range(5):
            K.sidequad(c, 4.98, 5.68 + k * .19, 5.76 + k * .19, 2.62, 2.83, "ffe9c0", 0, out=False)
        K.quad(c, 5.1, 5.85, 2.52, 2.98, 5.29, "d5ebe6", 1.5); K.quad(c, 5.1, 5.85, .1, .8, 5.29, "bfe0da", 1.6)
        x, y = K.pt(5.22, .5, 5.28); oval(c, x, y, 6, 6, GOLD, 1)
        for k in range(3):
            K.side_panel(f, 5.99, 3.3 + k * .6, 3.8 + k * .6, 1.5, 2.1, (GOLD, MINT, CRIM)[k], "poster", k)
        # lab benches (fronts): people can stand behind them; stools in front
        i = 0
        for xm, z in sorted(CL_B, key=lambda t: -t[1]):
            for q in (-.7, .7):
                K.stool(c, xm + q, z + .75, .5, VIO, "8a80a8")
            fr = L.front(K.zy(z - .45))
            K.box3(fr, xm - 1.35, xm + 1.35, z - .45, z + .4, 0, .82, WHITE)
            for q in range(4):
                K.quad(fr, xm - 1.28 + q * .66, xm - .7 + q * .66, .08, .74, z - .46, "bfe0da", 1.4)
                x, y = K.pt(xm - .8 + q * .66, .45, z - .47); oval(fr, x, y, 5, 5, GOLD, 1)
            K.box3(fr, xm - 1.42, xm + 1.42, z - .5, z + .45, .82, .9, "5f6a74", top="7b8792")
            K.hquad(fr, xm - .25, xm + .25, z - .2, z + .2, .902, "c8d2da", 1.5); K.hquad(fr, xm - .2, xm + .2, z - .15, z + .15, .903, "8e9aa6", 1)
            x, y = K.pt(xm, .9, z + .22)
            q_ = K.pz(z)
            line(fr, ((x, y), (x, y - .3 * q_), (x + .12 * q_, y - .33 * q_), (x + .13 * q_, y - .24 * q_)), "b9c2cc", .03 * q_)
            for q in (-1.12, -.62, .62, 1.12):
                glassware(fr, xm + q, .9, z - .05, i); i += 1
        x, y = K.pt(-2.35, .905, 4.95)                                        # the hero's forgotten pencil on the front bench
        line(L.front(K.zy(5.2 - .45)), ((x, y), (x + 40, y - 5)), "f2b733", 6)
        K.bin_(c, .55, 7.8, "8fb8b0", .7, .4)


register("laboratory", CL, dict(hero=(-.3, 4.6), door=(4.6, 7.7), aisle=(0, 6.0), ice_girl=(.2, 7.4), friend=(4.3, 4.0), front=(0, 3.4), pencil=(-1.2, 4.1), left=(-4.4, 4.1)),
         [box_floor(5.6, 1.4, 7.9)], [(f"bench{k + 1}", x - 1.42, x + 1.42, z - .5, z + .45) for k, (x, z) in enumerate(CL_B)] +
         [("hood", 5.0, 6.0, 5.3, 6.9), ("bin", .35, .75, 7.8, 8.2)],
         seats={f"stool{k + 1}{s}": (x + q, z + .75, "front", .5) for k, (x, z) in enumerate(CL_B) for s, q in (("a", -.7), ("b", .7))},
         tops={f"bench{k + 1}": CL.top(x - 1.42, x + 1.42, .9, z - .5) for k, (x, z) in enumerate(CL_B)},
         doors=dict(lab=CL.door(5.2, CL_Z, 1.0, 2.15)), props=dict(pencil=CL.P2(-2.25, .91, 4.95), board=CL.P2(0, 2.0, CL_Z)),
         rects=dict(wall_back=CL.rect(-6, 6, 0, 3.3, CL_Z), board=CL.rect(-2.5, 2.5, 1.25, 2.8, CL_Z - .02)),
         note="Ice (walls, floor, benches) is per-frame FX: use rects.wall_back and the floor polygon; it stops at circle_pts around the hero. Stools .50 m.")


# ================================================================== GYM
GY = Cam(540, 2.2, 1000)
GY_Z, GY_HW = 13.0, 9.0
GY_VM = (.0, 7.6)                                                         # vending machine floor centre


def vending(c, xm, z, h0=0.):
    """HERO CHOC vending machine 1.0 x .8 x 1.9 m, bottom h0 m above the floor."""
    p = K.pz(z)
    if h0 == 0:
        K.fshadow(c, xm, z, 1.3, .3)
    x0, y0, x1, y1 = K.box3(c, xm - .5, xm + .5, z, z + .8, h0, h0 + 1.9, CRIM)
    K.quad(c, xm - .43, xm + .2, h0 + .55, h0 + 1.55, z - .01, "2a2450", 1.8)
    for j in range(4):
        K.quad(c, xm - .41, xm + .18, h0 + .6 + j * .24, h0 + .625 + j * .24, z - .02, "8a80b0", 0, out=False)
        for i in range(4):
            K.quad(c, xm - .38 + i * .14, xm - .28 + i * .14, h0 + .625 + j * .24, h0 + .79 + j * .24, z - .02,
                   ("7a4a2a", "e9b949", "8a5a34", "b79cf0", "5a3420")[(i * 2 + j) % 5], 1)
    line(c, (K.pt(xm - .36, h0 + 1.5, z - .02), K.pt(xm - .16, h0 + .62, z - .02)), "ffffff", 4, .2)
    K.quad(c, xm + .26, xm + .43, h0 + .95, h0 + 1.5, z - .01, "e8e2f2", 1.5)
    for j in range(3):
        for i in range(2):
            x, y = K.pt(xm + .31 + i * .07, h0 + 1.12 + j * .08, z - .02)
            oval(c, x, y, .02 * p, .02 * p, NAVY, .8)
    K.quad(c, xm + .3, xm + .4, h0 + 1.0, h0 + 1.04, z - .02, NAVY, .8)
    K.quad(c, xm - .38, xm + .15, h0 + .14, h0 + .4, z - .01, "1c1838", 1.6)
    x, y = K.pt(xm, h0 + 1.68, z - .02)
    R.fit(c, "CHOCO", x, y + .04 * p, .84 * p, .17 * p, "fff2cc")


@stage("gym")
def _gym(L, o):
    """Gym: parquet court, hoop, climbing wall, wall bars, bleachers, vault box. vending = movable layer."""
    tod = o["tod"]
    L.interior = True
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    zw = GY_Z
    with GY.on():
        R.hall_room(L, zw, GY_HW * 2, 6.4, WALL, SIDE, ("e2b98a", "cfa174"), "wood", .5, None, False, None, (0, 0), "ece6f6")
        for k in range(-4, 5):                                               # steel trusses on the ceiling
            line(sk, (K.pt(k * 2.2, 6.4, zw), K.pt(k * 2.2, 6.4, .8)), "cfc6e4", 5)
        for z in (11.6, 9.2, 6.8, 4.6):
            K.quad(sk, -GY_HW, GY_HW, 6.05, 6.4, z, "d8cfea", 2)
            K.quad(sk, -GY_HW, GY_HW, 6.03, 6.1, z - .02, GOLD, 1.2)
            for xm in (-5.4, -1.8, 1.8, 5.4):
                K.hquad(sk, xm - .8, xm + .8, z - 1.3, z - .9, 6.35, "fffbe8", 1.6)
        # wall: violet padding, windows high
        K.quad(f, -GY_HW, GY_HW, 0, 1.7, zw - .01, "7a66c4", 1.6)
        for k in range(16):
            K.quad(f, -8.9 + k * 1.12, -7.84 + k * 1.12, .08, 1.62, zw - .02, VIO if k % 2 else "7a66c4", 1.6)
        K.quad(f, -GY_HW, GY_HW, 1.7, 1.8, zw - .02, GOLD, 1.3)
        for xm in (-7.0, -4.6, 4.6, 7.0):
            R.arch_window(L, "far", xm, 2.9, 1.7, 2.4, zw, tod, "sky" if xm < 0 else "tower", seed=int(60 + xm))
        for z in (5.0, 7.4, 9.8):
            for s in (-1, 1):
                R.side_arch(L, s * GY_HW, z, z + 1.6, 2.9, 5.2, tod, "trees", int(z * 11 + s))
        x, y = K.pt(0, 5.35, zw - .02)
        R.crest(f, x, y, .62 * K.pz(zw), VIO)
        # hoop in the middle of the back wall, rim toward the camera
        K.quad(f, -1.05, 1.05, 2.95, 4.25, zw - .5, "ffffff", 2.4); K.quad(f, -.3, .3, 3.1, 3.55, zw - .51, "ffffff", 3)
        R.outline(f, [K.pt(-1.05, 2.95, zw - .5), K.pt(1.05, 2.95, zw - .5), K.pt(1.05, 4.25, zw - .5), K.pt(-1.05, 4.25, zw - .5)], CRIM, 5, True)
        R.outline(f, [K.pt(-.3, 3.1, zw - .51), K.pt(.3, 3.1, zw - .51), K.pt(.3, 3.55, zw - .51), K.pt(-.3, 3.55, zw - .51)], CRIM, 4, True)
        x, y = K.pt(0, 3.05, zw - .85)
        p = K.pz(zw - .85)
        for k in range(7):
            u = -1 + k / 3
            line(f, ((x + u * .23 * p, y + 2), (x + u * .14 * p, y + .42 * p)), "ffffff", 2)
        for q in (.14, .28, .42):
            line(f, ((x - (.23 - q * .2) * p, y + q * p), (x + (.23 - q * .2) * p, y + q * p)), "ffffff", 1.6)
        oval(f, x, y, .24 * p, .06 * p, "e8642a", 4, 0.0); f.save(); f.translate(x, y); f.scale(.24 * p, .06 * p); f.new_path(); f.arc(0, 0, 1, 0, math.tau); f.restore()
        f.set_source_rgb(*I.C("e8642a")); f.set_line_width(5); f.stroke()
        # climbing wall left, wall bars right
        K.box3(f, -8.6, -5.6, zw - .35, zw - .03, 0, 2.7, "d8cbb8")
        rng = random.Random(3)
        for i in range(8):
            for j in range(6):
                x, y = K.pt(-8.35 + i * .36 + rng.uniform(-.08, .08), .3 + j * .4 + rng.uniform(-.08, .08), zw - .36)
                oval(f, x, y, rng.uniform(6, 11), rng.uniform(5, 9), rng.choice((CRIM, GOLD, MINT, ROSE, VIO)), 1.4)
        for a in (2.6, 3.9, 5.2):
            for e in (a, a + 1.15):
                K.quad(f, e - .05, e + .05, 0, 2.6, zw - .2, "a8784a", 1.4)
            for j in range(12):
                line(f, (K.pt(a, .2 + j * .2, zw - .2), K.pt(a + 1.15, .2 + j * .2, zw - .2)), "c99a5e", 5)
        R.swing_door(f, 7.6, zw - .03, 1.5, 2.2); R.plate(f, 7.6, 2.36, zw - .06, 1.0, .3, "EXIT")
        # court lines
        def arc(xc, zc, r, a0, a1, n=40):
            return [GY.pt(xc + math.cos(a0 + (a1 - a0) * k / n) * r, .005, zc + math.sin(a0 + (a1 - a0) * k / n) * r) for k in range(n + 1)]
        poly(c, [GY.pt(-1.8, .003, 12.2), GY.pt(1.8, .003, 12.2), GY.pt(1.8, .003, 8.6), GY.pt(-1.8, .003, 8.6)], "a998dc", 0, .75, out=False)
        for seg in ([GY.pt(-1.8, .004, 12.2), GY.pt(-1.8, .004, 8.6), GY.pt(1.8, .004, 8.6), GY.pt(1.8, .004, 12.2)], arc(0, 8.6, 1.8, 0, -math.pi), arc(0, 12.0, 6.3, 0, -math.pi),
                    [GY.pt(-8.2, .004, 12.2), GY.pt(8.2, .004, 12.2)], [GY.pt(-8.2, .004, 12.2), GY.pt(-8.2, .004, 1)], [GY.pt(8.2, .004, 12.2), GY.pt(8.2, .004, 1)]):
            line(c, seg, WHITE, 5)
        pts = arc(0, 3.4, 1.6, 0, math.tau)
        line(c, pts, WHITE, 6)
        # bleachers right, equipment left
        for k in range(3):
            K.box3(c, 6.7 + k * .7, 8.95, 6.6, 10.6, k * .42, (k + 1) * .42 - .05, WHITE, top="b08be0", side="cfc4e4")
        K.box3(c, -7.6, -6.2, 8.0, 8.7, 0, .28, "b98a5a"); K.box3(c, -7.52, -6.28, 8.03, 8.67, .28, .56, "c99a5e")  # vault box
        K.box3(c, -7.45, -6.35, 8.06, 8.64, .56, .82, "b98a5a"); K.box3(c, -7.5, -6.3, 8.0, 8.7, .82, .98, "e8dcc8")
        K.box3(c, -8.4, -6.0, 5.6, 6.9, 0, .22, "5fae9a"); K.box3(c, -8.35, -6.05, 5.65, 6.9, .22, .42, CRIM)      # crash mats
        from sets_campus import ball_cage, cone
        ball_cage(c, -4.6, 11.6)
        for xm, z in ((-3.4, 9.4), (-4.3, 8.2)):
            cone(c, xm, z)
        # climbing ropes tied to the ceiling, ends coiled on hooks (hang inside the room)
        for xm in (-3.2, 3.2):
            a, b = K.pt(xm, 6.05, 11.6), K.pt(xm, .5, 11.6)
            line(c, (a, b), "c9a878", 8); line(c, (a, b), "a88858", 2)
            oval(c, b[0], b[1], 10, 12, "a88858", 1.5)
        K.ball(c, 4.9, 10.2, .13, "ef8a4a")
        # empty wall socket + scuffs where the vending machine lives (right of the lane)
        v = L.layer("vending", off=True)
        R.LAYER_Z.setdefault("gym", {})["vending"] = GY.fl(GY_VM[1])
        vending(v, *GY_VM)


register("gym", GY, dict(twin_l=(-1.0, 7.4), twin_r=(1.0, 7.4), hero=(0, 6.2), hero_from=(-3.6, 6.2), hero_to=(3.6, 6.2), friend=(-4.2, 5.4), kids_l=(-3.0, 8.6), kids_r=(3.8, 8.6),
                         front=(0, 4.2), far=(0, 11), door=(7.2, 12.2)),
         [box_floor(8.6, 1.4, 12.5)],
         [("vending", -.5, .5, 7.6, 8.4), ("bleachers", 6.7, 9.0, 6.6, 10.6), ("vault", -7.6, -6.2, 8.0, 8.7), ("mats", -8.4, -6.0, 5.6, 6.9), ("cage", -5.2, -4.0, 11.25, 11.95)],
         seats=dict(bleach1=(7.05, 6.9, "front", .37), bleach2=(7.05, 8.0, "front", .37)), doors=dict(exit=GY.door(7.6, GY_Z, 1.5, 2.2)),
         rects=dict(vending=GY.rect(-.5, .5, 0, 1.9, 7.6)), props=dict(vending_grip_l=GY.P2(-.5, .5, 7.6), vending_grip_r=GY.P2(.5, .5, 7.6), choc_slot=GY.P2(-.11, .25, 7.59)), z_main=6.2,
         note="vending layer: 1.0 x 1.9 m, bottom on z 7.6; translate it up by RS.ppm(key, y) x metres to lift. rz_sets_school.vending(c, xm, z, h0) draws it too "
              "(inside `with GY.on():`). Chocolate = FX from choc_slot.")


# ================================================================== DR. VALE'S OFFICE
OF = Cam(560, 1.9, 1060)
OF_Z, OF_HW = 6.2, 4.6
OF_MAP = (-2.35, 1.55, 1.25, 3.35)


def map_layout():
    """Map rectangle + 14 glitch dots with their photo rectangles (px)."""
    x0, x1, h0, h1 = OF_MAP
    out = dict(map=OF.rect(x0, x1, h0, h1, OF_Z - .05))
    pts = [(.12, .75), (.3, .84), (.52, .8), (.72, .86), (.9, .72), (.18, .5), (.4, .56), (.6, .5), (.84, .46), (.1, .22), (.3, .28), (.5, .2), (.7, .26), (.9, .18)]
    dots = [OF.P2(x0 + u * (x1 - x0), h0 + v * (h1 - h0), OF_Z - .06) for u, v in pts]
    ph = {}
    for k, (u, v) in enumerate(pts):
        a, b = x0 + u * (x1 - x0), h0 + v * (h1 - h0)
        ph[f"photo{k + 1}"] = OF.rect(a - .17 + (.0 if u < .8 else -.05), a + .17 + (.0 if u < .8 else -.05), b - .36, b - .08, OF_Z - .06)
    return out, dots, ph


def city_map(c):
    x0, x1, h0, h1 = OF_MAP
    z = OF_Z - .05
    K.quad(c, x0 - .09, x1 + .09, h0 - .09, h1 + .09, z + .01, GOLD, 2.4)
    X0, Y0, X1, Y1 = K.quad(c, x0, x1, h0, h1, z, "f4ecd8", 1.8)
    w, h = X1 - X0, Y1 - Y0
    c.save(); c.rectangle(X0, Y0, w, h); c.clip()
    rng = random.Random(9)
    # river, parks, street grid with blocks
    for j in range(9):
        for i in range(15):
            a, b = X0 + (i + .12) * w / 15, Y0 + (j + .14) * h / 9
            cc = rng.choice(("e6dabd", "ddd0b4", "eadfc6", "d9cbe4"))
            S.box(c, a, b, w / 15 * .78, h / 9 * .74, cc, 2, .8)
    for (u, v, a, b) in ((.08, .1, .16, .2), (.62, .58, .2, .2)):
        S.box(c, X0 + u * w, Y0 + v * h, a * w, b * h, "a9cf94", 8, 1.2)
    riv = [(X0 + u * w, Y0 + (.62 + .16 * math.sin(u * 5.2)) * h) for u in [k / 30 for k in range(31)]]
    line(c, riv, "9fb4ee", h * .075); line(c, riv, "c3d0f8", h * .03)
    for u in (.24, .52, .8):
        line(c, ((X0 + u * w, Y0), (X0 + (u + .05) * w, Y1)), "ffffff", 7)
    for v in (.33, .82):
        line(c, ((X0, Y0 + v * h), (X1, Y0 + (v - .06) * h)), "ffffff", 7)
    a, b = X0 + .44 * w, Y0 + .36 * h                                       # Academy symbol
    oval(c, a, b, h * .075, h * .075, VIO, 1.8); R.star(c, a, b, h * .05, GOLD, 1)
    c.restore()
    rect(c, X0 + w * .3, Y0, w * .4, h * .102, "f4ecd8")
    R.fit(c, "WHATIFVILLE", (X0 + X1) / 2, Y0 + h * .078, w * .36, h * .075, NAVY)
    for u in (.02, .98):
        for v in (.03, .97):
            oval(c, X0 + u * w, Y0 + v * h, 6, 6, GOLD, 1.2)


@stage("office")
def _office(L, o):
    """The director's office: big city map on the wall (dots, photos and strings by the shot), desk, instruments, filing cabinets."""
    tod = o["tod"]
    L.interior = True
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    zw = OF_Z
    with OF.on():
        R.hall_room(L, zw, OF_HW * 2, 3.7, "e8ece9", "d6dedb", ("b99a84", "9c7c6a"), "wood", .5, (.95, "c4d0cc"), True, None, (2, 1), "f0f2f0")
        R.side_arch(L, OF_HW, 3.0, 4.6, .9, 3.0, tod, "tower", 8)
        R.arch_window(L, "far", 3.35, .95, 1.35, 2.2, zw, tod, "tower", seed=12)
        city_map(f)
        # picture lamp over the map
        for xm in (-1.4, .6):
            x, y = K.pt(xm, 3.52, zw - .2)
            S.box(f, x - 60, y - 8, 120, 16, GOLD, 6, 1.6); line(f, ((x, y), (x, y - 26)), GOLD2, 6)
            L.light("far", x, y + 30, 300, "ffe2a0", .35 if tod == "day" else .7)
        # filing cabinets left
        for k in range(2):
            a = -4.35 + k * .82
            K.box3(c, a, a + .75, zw - .62, zw - .05, 0, 1.55, "8fa8a2")
            for j in range(4):
                K.quad(c, a + .05, a + .7, .1 + j * .36, .4 + j * .36, zw - .63, "a7bdb7", 1.5)
                K.quad(c, a + .26, a + .49, .22 + j * .36, .27 + j * .36, zw - .64, GOLD, 1)
        x, y = K.pt(-3.95, 1.55, zw - .4)                                      # skull-free: brass scale + box files
        p = K.pz(zw)
        for k, cc in enumerate((CRIM, VIO, GOLD)):
            S.box(c, x + (-.2 + k * .13) * p, y - .32 * p, .12 * p, .32 * p, cc, 2, 1.4); oval(c, x + (-.14 + k * .13) * p, y - .1 * p, 4, 4, "ffffff", 1)
        R.trophy(c, x + .55 * p, y, 1.5 * p)
        R.plate(f, -3.55, 2.5, zw - .02, 1.75, .34, "DIRECTOR", NAVY)
        R.plate(f, -3.55, 2.05, zw - .02, 1.75, .27, "MAIN OFFICE", "f3f0ea", NAVY)
        # instrument trolley right under the window: dials, coil, spare scanner dock (no scanner)
        K.box3(c, 2.45, 4.25, zw - .75, zw - .15, .72, .8, "cfd8d6"); K.box3(c, 2.5, 4.2, zw - .72, zw - .18, .2, .26, "cfd8d6")
        for xm in (2.52, 4.18):
            K.leg(c, xm, zw - .73, .74, .05, "7f918c")
        for k, xm in enumerate((2.75, 3.3, 3.9)):
            K.box3(c, xm - .22, xm + .22, zw - .6, zw - .3, .8, 1.14, (WHITE, "e6dcc4", WHITE)[k])
            x, y = K.pt(xm, .98, zw - .61)
            if k != 1:
                c.new_path(); c.arc(x, y + .06 * p, .13 * p, math.pi, math.tau); c.close_path(); fin(c, "fdf6df", 1.5)
                line(c, ((x, y + .05 * p), (x + (.07 if k else -.06) * p, y - .04 * p)), CRIM, 3)
            else:
                for q in range(3):
                    oval(c, x + (-.12 + q * .12) * p, y, .035 * p, .035 * p, (CRIM, GOLD, MINT)[q], 1.3)
        # rug, desk in front (front layer), chair, armchair
        K.rug(c, -.3, 4.6, 5.0, 2.2, "8a4a5a", "a8606e")
        K.chair(c, -.4, 4.95, "4a4468", wd=.5)
        fr = L.front(OF.zy(4.0))
        K.table(fr, -.4, 4.35, 2.2, .75, TABLE_M + .05, "a8704a", panel=True)
        p2 = K.pz(4.3)
        x, y = K.pt(-1.2, TABLE_M + .05, 4.3)
        S.box(fr, x - .05 * p2, y - .03 * p2, .1 * p2, .03 * p2, GOLD, 2, 1.3); line(fr, ((x, y - .02 * p2), (x - .03 * p2, y - .3 * p2), (x + .13 * p2, y - .38 * p2)), GOLD2, .022 * p2)
        poly(fr, [(x + .06 * p2, y - .39 * p2), (x + .22 * p2, y - .44 * p2), (x + .26 * p2, y - .32 * p2), (x + .1 * p2, y - .3 * p2)], MINT, 1.6)
        L.light("mid", x + .15 * p2, y - .25 * p2, .8 * p2, "ffe2a0", .2 if tod == "day" else .8)
        for k in range(4):
            K.hquad(fr, -.75 + k * .02, -.35 + k * .02, 4.1, 4.4, TABLE_M + .055 + k * .012, "fffdf6" if k % 2 else "efe6d2", 1.2)
        x, y = K.pt(.32, TABLE_M + .05, 4.3)
        S.box(fr, x - .06 * p2, y - .13 * p2, .12 * p2, .13 * p2, WHITE, 4, 1.5); oval(fr, x, y - .13 * p2, .06 * p2, .018 * p2, "6a4a3a", 1.2)
        K.armchair(c, 2.55, 4.05, "6f8f88")
        R.planter(c, 1.95, 5.75, 1.25, 4)
        K.bin_(c, 1.05, 4.5, "7f918c", .5, .34)


_om, _od, _op = map_layout()
register("office", OF, dict(host=(-1.6, 5.4), host_map=(.9, 5.4), friend=(2.2, 5.0), front=(-.4, 3.1), left=(-3.1, 4.6), door=(3.0, 3.1)),
         [box_floor(4.3, 1.3, 5.9)], [("desk", -1.5, .7, 3.95, 4.75), ("chair", -.65, -.15, 4.75, 5.2), ("armchair", 2.05, 3.05, 3.6, 4.5), ("cabinets", -4.35, -2.78, 5.55, 6.2),
                                     ("trolley", 2.45, 4.25, 5.4, 6.1), ("planter", 1.65, 2.25, 5.45, 6.05), ("bin", .85, 1.25, 4.45, 4.9)],
         seats=dict(host_chair=(-.4, 4.95, "front"), armchair=(2.55, 4.05, "front")), tops=dict(desk=OF.top(-1.5, .7, TABLE_M + .05, 3.98)),
         rects=dict(_om, **_op), dots=_od, z_main=5.4,
         note="dots = 14 glitch dot centres (px), rects.photo1..14 = the photo under each dot (the friend + kit). All drawn by the shot; the map itself is baked.")


# ================================================================== ASSEMBLY HALL (audience view / +stage view)
AH = Cam(520, 2.7, 1000)                                                  # camera on the stage side, looking at the audience
AH_Z, AH_HW = 19.0, 9.6
AH_ROWS = [5.4 + k * 1.15 for k in range(9)]
AH_BEN = (1.55, 6.55)                                                     # the hero's chair (row 2)
AS = Cam(560, 2.5, 1000)                                                  # +stage: camera behind the rows looking at the stage
AS_Z, AS_HW = 14.5, 9.6
AS_H = 1.0
AS_ROWS = [3.6, 4.9, 6.2, 7.5]


def ah_cols():
    return [(-1 if s < 0 else 1) * (1.25 + k * .6) if s else 0 for s in (-1, 1) for k in range(12)]


@stage("assembly_hall")
def _assembly(L, o):
    """Assembly hall seen from the stage: rows of chairs facing us, balcony, doors, very high ceiling. +stage = from the seats."""
    tod = o["tod"]
    L.interior = True
    if o["variant"] == "stage":
        return _assembly_stage(L, o)
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    zw = AH_Z
    with AH.on():
        R.hall_room(L, zw, AH_HW * 2, 9.0, WALL, SIDE, ("d9b58c", "bf9468"), "wood", .5, (1.2, LAV), True, None)
        for z in (6.0, 9.4, 12.8, 16.0):
            for s in (-1, 1):
                R.side_arch(L, s * AH_HW, z, z + 1.7, 2.0, 6.8, tod, "sky" if int(z) % 2 else "trees", int(z * 5 + s))
        # balcony with railing over the doors
        K.box3(f, -AH_HW, AH_HW, zw - 2.6, zw, 3.5, 3.9, WHITE)
        K.quad(f, -AH_HW, AH_HW, 3.8, 3.95, zw - 2.62, GOLD, 1.4)
        for k in range(48):
            xm = -9.4 + k * .4
            line(f, (K.pt(xm, 3.95, zw - 2.55), K.pt(xm, 4.8, zw - 2.55)), "d8cfea", 5)
        K.quad(f, -AH_HW, AH_HW, 4.78, 4.92, zw - 2.6, GOLD, 1.4)
        for xm in (-6.6, -3.3, 3.3, 6.6):
            R.arch_window(L, "far", xm, 5.2, 1.7, 2.9, zw - .02, tod, "sky", seed=int(80 + xm))
        x, y = K.pt(0, 6.7, zw - .05)
        R.crest(f, x, y, 1.15 * K.pz(zw), VIO)
        for xm in (-.75, .75):
            R.swing_door(f, xm, zw - .03, 1.4, 2.6)
        R.plate(f, 0, 2.86, zw - .06, 2.6, .42, "ASSEMBLY HALL")
        for xm in (-7.6, -5.0, 5.0, 7.6):
            R.pillar(f, xm, zw - 2.4, 3.5, .28)
        for j, xm in enumerate((-7.2, -2.6, 2.6, 7.2)):
            R.poster_art(f, xm, .95, zw - .02, 1.1, 1.65, ("COURAGE", "KINDNESS", "TRUTH", "TEAMWORK")[j], None,
                         (VIO, ROSE, MINT, CRIM)[j], ("bolt", "star", "crest", "wing")[j])
        for s in (-1, 1):
            for z in (8.0, 11.4, 14.6):
                R.hang_banner(f, s * 8.7, 8.4, z, 1.0, 2.6, VIO if int(z) % 2 else CRIM)
        R.ceil_lamps(L, [(-4.6, 13.0), (4.6, 13.0), (0, 13.0), (-4.6, 8.6), (4.6, 8.6), (0, 8.6)], 9.0, 1.5, .42, tod != "day")
        # aisle carpet
        K.hquad(c, -.85, .85, 1.2, zw - .4, .004, CRIM, 1.5)
        for s in (-1, 1):
            K.hquad(c, s * .77 - .04, s * .77 + .04, 1.2, zw - .4, .005, GOLD, 0, out=False)
        cols = sorted(ah_cols())
        au = L.layer("audience", off=True)
        r2 = random.Random(44)
        for k in reversed(range(len(AH_ROWS))):
            z = AH_ROWS[k]
            for xm in cols:
                if abs(xm) < AH_HW - .7:
                    hall_chair(c, xm, z)
        for k in reversed(range(len(AH_ROWS))):
            z = AH_ROWS[k]
            for xm in cols:
                if abs(xm) < AH_HW - .7 and math.hypot(xm - AH_BEN[0], z - AH_BEN[1]) > 3.05 and not (k == 2 and -2.2 < xm < -1.0) and r2.random() < .97:
                    R.kid(au, xm, z - .02, r2, "sit", face=max(-.9, min(.9, (AH_BEN[0] - xm) * .3)))


def hall_chair(c, xm, z):
    """Gold-framed violet chair facing the camera, seat .30 m."""
    K.chair(c, xm, z, VIO, "front", GOLD2, wd=.44)
    x, y = K.pt(xm, SEAT_M + .33, z + .195)
    R.star(c, x, y, .07 * K.pz(z), GOLD, .8)


def _assembly_stage(L, o):
    tod = o["tod"]
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    zw = AS_Z
    with AS.on():
        R.hall_room(L, zw, AS_HW * 2, 8.0, WALL, SIDE, ("d9b58c", "bf9468"), "wood", .5, (1.2, LAV), True, None)
        for z in (4.6, 7.4):
            for s in (-1, 1):
                R.side_arch(L, s * AS_HW, z, z + 1.7, 2.0, 6.2, tod, "sky", int(z * 5 + s))
        f = c                                                             # the stage stands ON the floor: painted after it
        # proscenium: back curtain, side curtains, gold arch
        zs = 9.6                                                          # stage front
        K.quad(f, -9.4, 9.4, AS_H, 7.7, zw - .3, "5a2a58", 2)
        for k in range(37):
            xm = -9.3 + k * .5
            g = K.pt(xm, AS_H, zw - .31), K.pt(xm + .25, 7.7, zw - .31)
            rect(f, g[0][0], g[1][1], g[1][0] - g[0][0], g[0][1] - g[1][1], "6a3468")
        x, y = K.pt(0, 4.75, zw - .35)
        R.crest(f, x, y, 1.05 * K.pz(zw), VIO)
        R.plate(f, 0, 2.55, zw - .4, 6.2, .75, "WELCOME EVERYONE", VIO2)
        K.box3(f, -8.2, 8.2, zs, zw - .2, 0, AS_H, "b98052", top="d9a878", side="a06c44")
        K.quad(f, -8.2, 8.2, AS_H - .1, AS_H, zs - .02, GOLD, 1.6)
        for k in range(17):
            K.quad(f, -8.05 + k * .96, -7.25 + k * .96, .1, AS_H - .2, zs - .01, "c8905e" if k % 2 else "c08656", 1.4)
        for s in (-1, 1):
            for k in range(5):
                a = s * (8.2 - k * .42)
                p0, p1 = K.pt(a, 7.0, zs + .4), K.pt(a - s * .42, AS_H, zs + .4)
                poly(f, [(p0[0], p0[1]), (K.pt(a - s * .42, 7.0, zs + .4)[0], p0[1]), (p1[0] + s * 4, p1[1]), (K.pt(a, 0, zs + .4)[0], p1[1])], CRIM if k % 2 else "b03434", 1.8)
            K.quad(f, s * 6.35 - .16, s * 6.35 + .16, 2.7, 2.86, zs + .36, GOLD, 1.4)
        K.quad(f, -8.4, 8.4, 5.9, 7.2, zs + .32, "5a2a58", 0, out=False)
        K.quad(f, -8.6, 8.6, 6.4, 7.2, zs + .3, CRIM, 2)
        for k in range(17):
            x, y = K.pt(-8.1 + k * 1.01, 6.42, zs + .28)
            f.new_path(); f.arc(x, y, .5 * K.pz(zs), 0, math.pi); f.close_path(); fin(f, CRIM if k % 2 else "b03434", 1.6)
        K.quad(f, -8.8, 8.8, 7.1, 7.45, zs + .25, GOLD, 1.6)
        for s in (-1, 1):
            R.pillar(f, s * 8.75, zs - .1, 7.4, .38)
        for xm in (-4.4, 0, 4.4):                                          # spotlights on a bar
            x, y = K.pt(xm, 7.0, zs - .6)
            S.box(f, x - 22, y - 10, 44, 46, "3a3266", 6, 1.8); oval(f, x, y + 38, 20, 7, "fff6d0", 1.4)
            L.light("mid", *K.pt(xm * .55, AS_H, zs + 1.6), 260, "ffe9b0", .3 if tod == "day" else .7)
        # lectern left, chair row for teachers right, screen, steps
        K.box3(f, -3.6, -2.7, zs + 1.0, zs + 1.55, AS_H, AS_H + 1.05, "a8704a"); K.box3(f, -3.72, -2.58, zs + .9, zs + 1.6, AS_H + 1.05, AS_H + 1.13, GOLD)
        x, y = K.pt(-3.15, AS_H + .6, zs + .98)
        R.crest(f, x, y, .26 * K.pz(zs + 1), VIO)
        x, y = K.pt(-3.15, AS_H + 1.13, zs + 1.2)
        line(f, ((x, y), (x + 8, y - 34)), "3a3658", 4); oval(f, x + 9, y - 38, 7, 9, "3a3658", 1)
        for k in range(4):
            xm = 3.0 + k * .8
            z = zs + 2.6
            K.quad(f, xm - .22, xm + .22, AS_H + .42, AS_H + .8, z + .2, VIO, 1.6)
            for e in (-1, 1):
                K.quad(f, xm + e * .18 - .02, xm + e * .18 + .02, AS_H, AS_H + .3, z - .18, GOLD2, 1)
            K.box3(f, xm - .22, xm + .22, z - .2, z + .2, AS_H + .26, AS_H + .3, VIO)
        for k in range(4):
            K.box3(f, 5.4, 7.2, zs - 1.0 + k * .25, zs, 0 if k == 0 else k * .25, (k + 1) * .25, "d8a878")
        for s in (-1, 1):
            K.box3(f, s * 7.7 - .35, s * 7.7 + .35, zs - .8, zs - .2, 0, 1.7, "3a3266")      # loudspeakers
            for hh in (.45, 1.15):
                x, y = K.pt(s * 7.7, hh, zs - .81); oval(f, x, y, 23, 23, "5a5288", 1.6); oval(f, x, y, 9, 9, "2a2450", 1)
        # rows seen from behind: backs in fronts, seats in mid
        K.hquad(c, -.85, .85, 1.0, zs - .1, .004, CRIM, 1.5)
        for s in (-1, 1):
            K.hquad(c, s * .77 - .04, s * .77 + .04, 1.0, zs - .1, .005, GOLD, 0, out=False)
        for z in reversed(AS_ROWS):
            fr = L.front(AS.zy(z - .2))
            for xm in sorted(ah_cols()):
                if abs(xm) > 7.6 or (abs(xm) > 4.8 and z > 8):
                    continue
                for e in (-1, 1):
                    K.leg(c, xm + e * .18, z + .18, SEAT_M, .035, GOLD2)
                K.box3(c, xm - .22, xm + .22, z - .2, z + .2, SEAT_M - .045, SEAT_M, dk(VIO, .08), top=VIO)
                for e in (-1, 1):
                    K.leg(fr, xm + e * .18, z - .18, SEAT_M + .5, .035, GOLD2)
                K.quad(fr, xm - .21, xm + .21, SEAT_M + .1, SEAT_M + .52, z - .2, VIO, 2)
                K.quad(fr, xm - .16, xm + .16, SEAT_M + .15, SEAT_M + .47, z - .205, "7a66c4", 1.2)


_ahs = {f"r{k + 1}c{i + 1}": (x, z, "front") for k, z in enumerate(AH_ROWS[:5]) for i, x in enumerate(sorted(ah_cols())) if abs(x) < 6.4}
_ahs["ben"] = (AH_BEN[0] + .3, AH_BEN[1], "front")
_ahs["ben"] = min(((x, AH_ROWS[1], "front") for x in ah_cols()), key=lambda t: abs(t[0] - 1.85))
_ahs["rosie"] = min(((x, AH_ROWS[2], "front") for x in ah_cols()), key=lambda t: abs(t[0] + 1.85))
AH_BEN = _ahs["ben"][:2]
register("assembly_hall", AH, dict(aisle=(0, 6.0), aisle_far=(0, 12), front=(0, 3.6), front_l=(-2.6, 3.8), front_r=(2.6, 3.8), host_walk=(0, 9.0), host_3m=(-.2, 4.4), door=(0, 17.6),
                              teacher_land=(-2.5, 4.6)),
         [box_floor(9.2, 1.4, 18.6)], [(f"row{k + 1}{'lr'[i]}", *(sorted((s * .98, s * 8.95))), z - .3, z + .3) for k, z in enumerate(AH_ROWS) for i, s in enumerate((-1, 1))],
         seats=_ahs, doors=dict(hall=AH.door(0, AH_Z, 2.8, 2.6)), air=dict(teacher=AH.P2(-3.4, 7.4, 8.0), teacher_hs=round(1.71 * AH.pz(8.0))),
         props=dict(front_row_landing=AH.P2(-2.45, SEAT_M, AH_ROWS[0])), z_main=5.4, variants=["stage"],
         note="Seen from the stage. seats.ben (row 2) has every chair within 3 m empty in the audience layer; seats.rosie = row 3. air.teacher = hover point 7.4 m "
              "up under the ceiling; he drops into seat r1c4 / front_row_landing.")
register("assembly_hall+stage", AS, dict(aisle=(0, 6.0), front=(0, 8.7), front_l=(-3.0, 8.7), aisle_near=(0, 3.4), steps=(6.2, 8.2)),
         [box_floor(9.0, 1.4, 9.3)], [(f"row{k + 1}{'lr'[i]}", *(sorted((s * .98, s * 7.95))), z - .3, z + .3) for k, z in enumerate(AS_ROWS) for i, s in enumerate((-1, 1))] +
         [("steps", 5.4, 7.2, 8.55, 9.6), ("speaker_l", -8.05, -7.35, 8.7, 9.5), ("speaker_r", 7.35, 8.05, 8.7, 9.5)],
         seats={f"r{k + 1}c{i + 1}": (x, z, "back") for k, z in enumerate(AS_ROWS) for i, x in enumerate(sorted(ah_cols())) if 60 < AS.P2(x, SEAT_M, z)[0] < 2340},
         stage_stand={k: dict(zip(("x", "y"), AS.P2(x, AS_H, z)), hs=round(1.71 * AS.pz(z)), ppm=round(AS.pz(z), 1)) for k, (x, z) in
                      dict(host=(-1.6, 10.6), friend=(.4, 10.6), lectern=(-3.15, 11.6), kit=(1.8, 10.7), right=(3.4, 10.6)).items()},
         rects=dict(stage=AS.rect(-6.2, 6.2, AS_H, 6.2, 10.0)), z_main=6.0,
         note="Seen from the audience. stage_stand = spots ON the 1 m stage: dict(x, y feet, hs, ppm). Sitters show their backs (chair backs are fronts).")
