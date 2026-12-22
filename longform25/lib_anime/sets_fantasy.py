"""lib_anime FANTASY / SPACE sets (sets helper 2026-12-22): castle_hall, space_station. World metres, see sets_engine."""
import math
import random

import sets_engine as R
from sets_engine import (K, S, I, Cam, W, H, WHITE, GOLD, GOLD2, VIO, CRIM, SEAT_M, box_floor, register, stage,
                         rect, poly, oval, line, grad, lt, dk, halo)

NAMES = ["castle_hall", "castle_hall:dusk", "castle_hall:night", "castle_hall+p2", "space_station", "space_station:red"]
LAYERS = dict(castle_hall=dict(flames="torch and fireplace flames (ON): hide / swap for flicker", guards="two suits of armour by the throne (ON)"),
              space_station=dict(clouds="planet outside the window: drifts with paint(t=seconds, wind=3)", crew="floating objects: cup, pen, apple (off)"))
S.NATIVE.update(("castle_hall", "space_station"))


def lz(name, layer, cam, z):
    R.LAYER_Z.setdefault(name, {})[layer] = cam.fl(z)


def flame(c, x, y, s):
    for w, h_, cc in ((.26, .74, "f2702a"), (.18, .52, "f9a63a"), (.09, .3, "ffe58a")):
        c.new_path(); c.move_to(x - w * s, y - .1 * s)
        c.curve_to(x - w * 1.2 * s, y - h_ * .5 * s, x - w * .1 * s, y - h_ * .6 * s, x + w * .15 * s, y - h_ * s)
        c.curve_to(x + w * .4 * s, y - h_ * .6 * s, x + w * 1.3 * s, y - h_ * .4 * s, x + w * s, y - .1 * s)
        c.curve_to(x + w * .8 * s, y + .06 * s, x - w * .8 * s, y + .06 * s, x - w * s, y - .1 * s); c.close_path(); S.fin(c, cc, 2 if w > .1 else 0)


# ================================================================== CASTLE HALL
CH = Cam(590, 1.8, 1080)
CH_Z, CH_HW, CH_C = 10.5, 5.6, 6.2


def armour(c, xm, z, hm=1.95):
    x, y = K.pt(xm, 0, z); p = K.pz(z) * hm / 1.95; m, d = "b4bfcc", "8391a2"
    K.fshadow(c, xm, z, .8, .24)
    S.box(c, x - .36 * p, y - .12 * p, .72 * p, .12 * p, "7a6a5a", 3, 2)
    for s in (-1, 1):
        S.box(c, x + (s * .14 - .09) * p, y - .86 * p, .18 * p, .76 * p, m, 6, 2.2); oval(c, x + s * .14 * p, y - .5 * p, .1 * p, .08 * p, d, 1.8)
        S.box(c, x + (s * .36 - .08) * p, y - 1.42 * p, .16 * p, .62 * p, m, 7, 2.2); oval(c, x + s * .33 * p, y - 1.42 * p, .15 * p, .12 * p, d, 2)
    poly(c, [(x - .28 * p, y - 1.48 * p), (x + .28 * p, y - 1.48 * p), (x + .22 * p, y - .82 * p), (x - .22 * p, y - .82 * p)], m, 2.4); line(c, ((x, y - 1.46 * p), (x, y - .84 * p)), d, 3)
    S.box(c, x - .16 * p, y - 1.86 * p, .32 * p, .36 * p, m, 10, 2.4); rect(c, x - .11 * p, y - 1.72 * p, .22 * p, .05 * p, "2b2430"); line(c, ((x, y - 1.86 * p), (x, y - 1.52 * p)), d, 2.5)
    poly(c, [(x, y - 1.86 * p), (x - .03 * p, y - 2.08 * p), (x + .2 * p, y - 2.0 * p), (x + .22 * p, y - 1.84 * p), (x + .1 * p, y - 1.92 * p)], CRIM, 2)
    hx = x + .46 * p
    line(c, ((hx, y), (hx, y - 2.3 * p)), "7a5638", .045 * p); poly(c, [(hx - .07 * p, y - 2.26 * p), (hx, y - 2.6 * p), (hx + .07 * p, y - 2.26 * p)], "dfe6ee", 2)


@stage("castle_hall")
def _castle(L, o):
    """Throne hall: stone walls and pillars, tall arched windows, red carpet to a dais with throne, banners, torches, fireplace, long table with benches."""
    tod = o["tod"]; f, c = L.ctx["far"], L.ctx["mid"]
    L.interior = True
    zw, hw, ch = CH_Z, CH_HW, CH_C
    lit = tod != "day"
    with CH.on():
        K.room(L, zw, hw * 2, ch, "cdc4b8", "bdb3a7", ("c9bfb2", "aea396"), "tile", .9, "8a6a50", None, base="8f8478")
        rg = random.Random(6)                                            # stone courses on back and side walls
        for j in range(1, 14):
            h_ = j * .45
            line(f, (K.pt(-hw, h_, zw - .01), K.pt(hw, h_, zw - .01)), "b3a99c", 1.8)
            for s in (-1, 1):
                line(f, (K.pt(s * hw, h_, zw), K.pt(s * hw, h_, 1.3)), "a59b8f", 2)
            for k in range(14):
                a = -hw + (k + (j % 2) * .5) * .82
                if a < hw:
                    line(f, (K.pt(a, h_ - .45, zw - .01), K.pt(a, h_, zw - .01)), "b3a99c", 1.6)
        for _ in range(26):
            a, h_ = rg.uniform(-hw + .5, hw - .9), rg.randrange(1, 13) * .45; K.quad(f, a, a + .7, h_ + .03, h_ + .42, zw - .012, rg.choice(("c2b8ab", "d8d0c4")), 0, .7, out=False)
        for k in range(7):                                               # roof beams
            z = 2.2 + k * 1.35; K.quad(f, -hw, hw, ch - .28, ch, z, "7a5638", 2.2)
        for xm in (-3.9, 3.9):
            R.arch_window(L, "far", xm, 2.0, 1.25, 3.2, zw - .02, tod, view="sky", frame="8f8478", seed=3)
        # carpet, dais, throne with canopy
        K.hquad(c, -1.05, 1.05, 1.0, 8.8, .0, CRIM, 2.5)
        for s in (-1, 1):
            K.hquad(c, s * .98 - .05, s * .98 + .05, 1.0, 8.8, .002, GOLD, 0, out=False)
        for k, (w, z0) in enumerate(((2.5, 8.3), (2.15, 8.65), (1.8, 9.0))):
            K.box3(c, -w, w, z0, zw - .05, k * .16, (k + 1) * .16, "b8ada0", top="d4cabd")
        for k, z0 in enumerate((8.3, 8.65, 9.0)):                        # carpet up the steps
            K.quad(c, -.8, .8, k * .16, (k + 1) * .16, z0 - .01, dk(CRIM, .15), 1.6); K.hquad(c, -.8, .8, z0, z0 + .36, (k + 1) * .16 + .002, CRIM, 1.6)
        K.quad(c, -1.75, 1.75, .48, 4.3, zw - .1, "8c2f36", 2.4)          # hanging cloth behind the throne
        for k in range(8):
            a = -1.55 + k * .44; line(c, (K.pt(a, .5, zw - .11), K.pt(a, 4.2, zw - .11)), "742630", 4)
        K.quad(c, -1.9, 1.9, 4.15, 4.5, zw - .2, GOLD, 2.4); R.crest_at(c, 0, 3.5, zw - .15, .36)
        zt = 9.55; hb = .48                                              # throne, seat SEAT_M above the dais
        K.quad(c, -.62, .62, hb, hb + 1.75, zt + .4, GOLD2, 2.4); K.quad(c, -.48, .48, hb + .3, hb + 1.6, zt + .39, CRIM, 2)
        for a in (-.55, 0, .55):
            x, y = K.pt(a, hb + 1.8, zt + .4); poly(c, [(x - 15, y + 6), (x, y - (34 if a == 0 else 20)), (x + 15, y + 6)], GOLD, 2); oval(c, x, y - (34 if a == 0 else 20), 6, 6, CRIM, 1.4)
        K.box3(c, -.5, .5, zt - .25, zt + .35, hb, hb + SEAT_M, GOLD2, top=CRIM)
        for s in (-1, 1):
            K.box3(c, s * .56 - .09, s * .56 + .09, zt - .28, zt + .35, hb, hb + .55, GOLD, top=lt(GOLD, .3))
        g = L.layer("guards"); lz("castle_hall", "guards", CH, 8.1)
        armour(g, -2.75, 8.1); armour(g, 2.75, 8.1)
        # pillars with torches and banners
        fl = L.layer("flames"); lz("castle_hall", "flames", CH, 6.0)
        spots = []
        for s in (-1, 1):
            for z in (8.6, 6.2):
                R.pillar(c, s * 4.25, z, ch, .36, "d8cfc3", "a3988b")
                x, y = K.pt(s * 4.25, 2.35, z - .4); p = K.pz(z - .4)
                poly(c, [(x - .07 * p, y), (x + .07 * p, y), (x + .03 * p, y + .42 * p), (x - .03 * p, y + .42 * p)], "5a4030", 2); S.box(c, x - .1 * p, y - .05 * p, .2 * p, .09 * p, "3f3a44", 3, 1.8)
                spots.append((x, y - .04 * p, .62 * p))
        for s in (-1, 1):
            R.hang_banner(c, s * 2.45, 5.2, zw - .15, .85, 2.4, VIO)
        # fireplace on the left wall, seen as a box; long table with benches on the right
        K.box3(c, -5.6, -4.75, 4.1, 5.7, 0, 1.75, "a79c90", top="c4b9ac", side="b7ac9f"); K.sidequad(c, -4.74, 4.35, 5.45, 0, 1.15, "3a2c30", 2.4)
        K.box3(c, -5.6, -4.65, 3.95, 5.85, 1.75, 1.95, "7a5638", top="946a48")
        x, y = K.pt(-4.72, .1, 4.9); p = K.pz(4.9); spots.append((x - 2, y, .95 * p))
        for q in (-.2, .2):
            line(c, ((x - .22 * p, y + q * .15 * p), (x + .2 * p, y - q * .15 * p + 6)), "6a4630", .1 * p)
        zt0, zt1 = 4.5, 5.2
        for zz in (5.55,):
            K.box3(c, 2.0, 4.4, zz - .16, zz + .16, SEAT_M - .07, SEAT_M, "8a5f3e", top="a87850")
            for a in (2.2, 4.2):
                K.leg(c, a, zz - .12, SEAT_M - .07, .1, "6a4630")
        fr = L.front(CH.fl(zt0))
        K.fshadow(fr, 3.2, 4.8, 2.6, .24)
        for a in (2.15, 4.2):
            K.quad(fr, a - .09, a + .09, 0, S.TABLE_M - .07, zt0 + .12, "6a4630", 2)
        K.box3(fr, 1.95, 4.45, zt0, zt1, S.TABLE_M - .08, S.TABLE_M, "8a5f3e", top="b98a5a")
        K.hquad(fr, 1.95, 4.45, zt0 + .24, zt1 - .24, S.TABLE_M + .002, CRIM, 1.6)
        if not o["empty"]:
            for a, z in ((2.4, 4.65), (3.2, 4.65), (4.0, 4.65)):
                x, y = K.pt(a, S.TABLE_M, z); p = K.pz(z); oval(fr, x, y, .15 * p, .035 * p, "e8c65a", 2); oval(fr, x, y - 2, .1 * p, .022 * p, "f6e0a0", 1.2)
                S.box(fr, x + .2 * p, y - .15 * p, .09 * p, .09 * p, GOLD, 5, 1.8); line(fr, ((x + .245 * p, y - .06 * p), (x + .245 * p, y)), GOLD2, 5); oval(fr, x + .245 * p, y, .05 * p, .014 * p, GOLD, 1.5)
            x, y = K.pt(2.85, S.TABLE_M, 4.9); p = K.pz(4.9); oval(fr, x, y - .03 * p, .2 * p, .06 * p, "d8dde4", 2)
            for q, cc in ((-.1, CRIM), (.1, "7ab55a"), (0, "f2b733")):
                oval(fr, x + q * p, y - (.1 if q else .16) * p, .075 * p, .075 * p, cc, 1.8)
        # chandelier
        x, y = K.pt(0, 4.6, 6.4); p = K.pz(6.4); line(c, ((x, -20), (x, y)), "4a4048", 5); oval(c, x, y, 1.0 * p, .17 * p, "5a4a44", 6); oval(c, x, y - 2, .9 * p, .12 * p, "7a6a60", 2)
        cand = []
        for k in range(8):
            a = k * math.pi / 4 + .2; u, v = x + math.cos(a) * .95 * p, y + math.sin(a) * .15 * p; S.box(c, u - 5, v - 30, 10, 28, "fff4dc", 2, 1.4); cand.append((u, v - 28))
        if tod != "day":
            R.home_grade(L, tod)
            for a, b_, s_ in spots:
                L.light("mid", a, b_ - 20, 430, "ffb45a", .55)
            L.light("mid", x, y, 520, "ffcf86", .4)

        def fire(L_):
            for a, b_, s_ in spots:
                halo(fl, a, b_ - .3 * s_, 1.5 * s_, 1.4 * s_, "ffb45a", .35 if lit else .2); flame(fl, a, b_, s_)
            for a, b_ in cand:
                halo(fl, a, b_ - 10, 34, 34, "ffd27a", .4); flame(fl, a, b_, 26)
        L.post.append(fire)


register("castle_hall", CH, dict(center=(0, 3.9), left=(-2.4, 4.0), right=(1.5, 3.6), throne_front=(0, 7.6), aisle=(0, 5.8), fire=(-3.7, 5.0), front=(0, 2.9), pillar_l=(-3.3, 6.6), pillar_r=(3.3, 6.8), exit_l=(-5, 3.6)),
         [box_floor(5.2, 1.3, 8.2)], [("fireplace", -5.6, -4.65, 3.95, 5.85), ("table", 1.95, 4.45, 4.5, 5.72), ("pillar_l", -4.6, -3.9, 5.8, 6.6), ("pillar_r", 3.9, 4.6, 5.8, 6.6), ("armour_l", -3.2, -2.3, 7.9, 8.2), ("armour_r", 2.3, 3.2, 7.9, 8.2)],
         seats=dict(throne=(0, 9.4, "front", .48 + SEAT_M), table_l=(2.5, 5.55, "front"), table_c=(3.2, 5.55, "front"), table_r=(3.9, 5.55, "front")), tops=dict(table=CH.top(1.95, 4.45, S.TABLE_M, 4.5)), props=dict(fire=CH.P2(-4.7, .3, 4.9), throne=CH.P2(0, 1.4, 9.5)),
         framings=dict(throne=(1200, 560, 800), table=(1800, 760, 1000), fire=(500, 820, 900)), z_main=3.9, note="Throne feet stand on the dais (.48 m). flames layer: alternate hide / show or offset for flicker. People on the table bench are drawn behind the table.")


# ================================================================== SPACE STATION
SS = Cam(600, 1.75, 1080)
SS_Z, SS_HW = 8.6, 4.6


def panel(c, xm0, xm1, h0, h1, z, col="e4e9ee"):
    K.quad(c, xm0, xm1, h0, h1, z, col, 2.2)
    for a in (xm0 + .08, xm1 - .08):
        for b in (h0 + .08, h1 - .08):
            x, y = K.pt(a, b, z - .01); oval(c, x, y, 4, 4, "9aa6b2", 1.2)


@stage("space_station")
def _station(L, o):
    """Station module: glass roof and huge window with Earth and stars, control desk with screens, two pilot chairs, sleeping pods left, hatch right, plant tubes, floor grid."""
    tod = o["tod"]; f, c = L.ctx["far"], L.ctx["mid"]
    L.interior = True
    zw, hw, ch = SS_Z, SS_HW, 3.6
    with SS.on():
        def space(c_, t_):
            grad(c_, -20, -20, W + 40, H + 40, "070a22", "141a44"); rq = random.Random(9)
            for _ in range(120):
                u = rq.random(); halo(c_, u * W, 250 + u * 380 + rq.gauss(0, 60), 110, 60, "6a70d0", .05)
            for _ in range(520):
                r = rq.choice((1.2, 1.6, 2.2, 3)); oval(c_, rq.uniform(0, W), rq.uniform(0, H), r, r, "ffffff", 1, rq.uniform(.4, 1), out=False)
        L.sky_fn = space
        import cairo
        L.cloud_surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)      # keeps sky_fn used for every tod
        ex, ey, er = 1330, 820, 430
        K.room(L, zw, hw * 2, ch, "dfe5eb", "cfd7df", ("bcc6d0", "9fabb8"), "tile", .8, "eef2f5", None, base="8a96a4")
        # chamfer beams and light strips along the ceiling
        for s in (-1, 1):
            K.hquad(f, s * 1.9 - .16, s * 1.9 + .16, 1.6, zw, ch - .001, "fffdf0", 2.2)
        for z in (3.2, 5.0, 6.8):
            K.quad(f, -hw, hw, ch - .2, ch, z, "c3ccd6", 2.2)
            for s in (-1, 1):
                K.sidequad(f, s * hw, z - .12, z + .12, 0, ch, "c3ccd6", 2.2)
        # window opening: cut through far so sky + earth show
        x0, y0 = K.pt(-3.0, 3.05, zw); x1, y1 = K.pt(3.0, 1.02, zw); r = 60

        def rr(cc, g):
            cc.new_path(); a, b, u, v, q = x0 - g, y0 - g, x1 + g, y1 + g, r + g
            cc.arc(u - q, b + q, q, -math.pi / 2, 0); cc.arc(u - q, v - q, q, 0, math.pi / 2); cc.arc(a + q, v - q, q, math.pi / 2, math.pi); cc.arc(a + q, b + q, q, math.pi, 1.5 * math.pi); cc.close_path()
        rr(f, 30); S.fin(f, "aeb9c5", 3); rr(f, 14); S.fin(f, "7c8896", 2)
        f.save(); f.set_operator(cairo.OPERATOR_CLEAR); rr(f, 0); f.fill(); f.restore()
        for k in (-1, 1):                                                 # window bars
            x, _ = K.pt(k * 1.0, 0, zw); S.box(f, x - 9, y0 - 6, 18, y1 - y0 + 12, "aeb9c5", 2, 2.2)
        poly(f, [(x0 + 90, y0), (x0 + 170, y0), (x0 + 60, y1), (x0 + 10, y1)], WHITE, 0, .10, out=False)

        def earth(L_):                                                    # in the "clouds" layer: turns slowly with paint(t=)
            e = cairo.Context(L_.cloud_surf)
            halo(e, ex, ey, er * 1.25, er * 1.25, "7ac8ff", .5); oval(e, ex, ey, er, er, "3f9be0", 0, out=False)
            e.save(); e.new_path(); e.arc(ex, ey, er, 0, 7); e.clip()
            for pts in ([(-250, -300), (-190, -345), (-120, -350), (-60, -330), (0, -310), (-20, -230), (-70, -215), (-110, -190), (-130, -140), (-160, -90), (-200, -125), (-240, -130), (-270, -170), (-300, -200)],
                        [(60, -390), (130, -385), (200, -350), (260, -290), (300, -230), (290, -170), (260, -120), (210, -150), (160, -160), (150, -210), (120, -250), (70, -255), (40, -280)], [(-60, -120), (0, -150), (60, -140), (120, -40), (90, 20), (40, 60), (-40, 0)]):
                poly(e, [(ex + a, ey + b) for a, b in pts], "6fc07a", 2)
            for a, b, w in ((-180, -330, 130), (90, -290, 160), (-60, -200, 180), (230, -190, 120), (-270, -170, 120)):
                oval(e, ex + a, ey + b, w, 13, WHITE, 1, .85, out=False); oval(e, ex + a + 40, ey + b - 11, w * .5, 12, WHITE, 1, .85, out=False)
            e.restore()
        L.post.append(earth)
        # wall panels and pipes left and right of the window; hatch right
        panel(f, -4.5, -3.35, 1.9, 3.1, zw - .02); panel(f, 3.35, 4.5, 2.5, 3.1, zw - .02)
        for k in range(4):
            line(f, (K.pt(-4.4, 2.05 + k * .12, zw - .03), K.pt(-3.45, 2.05 + k * .12, zw - .03)), "9aa6b2", 4)
        x, y = K.pt(3.93, 2.8, zw - .03); R.fit(f, "AIR LOCK", x, y, 120, 26, CRIM)
        x, y = K.pt(3.93, 1.2, zw - .03); p = K.pz(zw)
        S.box(f, x - .52 * p, y - 1.12 * p, 1.04 * p, 2.3 * p, "8a96a4", 40, 2.6); S.box(f, x - .43 * p, y - 1.02 * p, .86 * p, 2.1 * p, "d4dbe2", 34, 2.4); oval(f, x, y - .45 * p, .24 * p, .24 * p, "22305c", 3.5); oval(f, x, y + .35 * p, .2 * p, .2 * p, "e2574c", 2.2); oval(f, x, y + .35 * p, .12 * p, .12 * p, "d4dbe2", 1.8)
        for k in range(3):
            a = k * 2.09; line(f, ((x, y + .35 * p), (x + math.cos(a) * .18 * p, y + (.35 + math.sin(a) * .18) * p)), "e2574c", 6)
        # control desk under the window with lit screens
        K.box3(c, -3.0, 3.0, 7.7, 8.5, 0, .72, "c3ccd6", top="8391a2"); K.quad(c, -3.0, 3.0, .6, .72, 7.68, VIO, 1.8)
        for k in range(6):
            K.quad(c, -2.85 + k * .97, -2.0 + k * .97, .08, .52, 7.69, "d8dfe6", 1.8)
        for k, xm in enumerate((-2.3, -.78, .78, 2.3)):
            K.quad(c, xm - .55, xm + .55, .76, 1.22, 8.1, "39424f", 2.4)
        for k in range(26):
            x, y = K.pt(-2.8 + k * .22, .725, 7.85 + (k % 2) * .1); oval(c, x, y, 7, 4, (CRIM, "f2b733", "5fc08a", "5fb4f0")[k * 5 % 4], 1.2)

        def screens(L_):
            c_ = L_.ctx["mid"]
            for k, xm in enumerate((-2.3, -.78, .78, 2.3)):
                K_ = SS.pt(xm - .5, 1.18, 8.09); q = SS.pt(xm + .5, .8, 8.09); w, h_ = q[0] - K_[0], q[1] - K_[1]
                alarm = tod == "red"
                rect(c_, K_[0], K_[1], w, h_, "4a1018" if alarm else "0f2f4a"); cx, cy = K_[0] + w / 2, K_[1] + h_ / 2
                if alarm:
                    poly(c_, [(cx, cy - 16), (cx + 19, cy + 14), (cx - 19, cy + 14)], "ff6a4a", 0, out=False); R.fit(c_, "!", cx, cy + 4, 20, 20, "4a1018")
                elif k == 0:
                    line(c_, [(K_[0] + 8 + i * (w - 16) / 20, cy + 12 * math.sin(i * .9) * (1 - i / 34)) for i in range(21)], "5fe0a0", 3)
                elif k == 1:
                    oval(c_, cx, cy, 17, 17, "3f9be0", 1.5); c_.new_path(); c_.save(); c_.translate(cx, cy); c_.rotate(-.4); c_.scale(1, .3); c_.arc(0, 0, 36, 0, 7); c_.restore(); c_.set_source_rgb(*I.C("ffd86b")); c_.set_line_width(2); c_.stroke()
                elif k == 2:
                    for i in range(7):
                        hh = 8 + (i * 13 % 26); rect(c_, K_[0] + 12 + i * (w - 24) / 7, q[1] - 5 - hh, (w - 24) / 7 - 4, hh, "5fb4f0")
                else:
                    for i in range(4):
                        line(c_, ((K_[0] + 10, K_[1] + 9 + i * 11), (K_[0] + w * (.9 - .17 * (i * 2 % 3)), K_[1] + 9 + i * 11)), "bfe6ff", 3.5)
        L.post.append(screens)
        # pilot chairs seen from the front are turned to the viewer (seats), on short columns
        for xm in (-1.15, 1.15):
            z = 6.3; K.fshadow(c, xm, z, .8, .24)
            x, y = K.pt(xm, 0, z); p = K.pz(z); oval(c, x, y, .32 * p, .08 * p, "7c8896", 2.2); S.box(c, x - .07 * p, y - .28 * p, .14 * p, .28 * p, "8a96a4", 2, 2)
            K.quad(c, xm - .38, xm + .38, SEAT_M, 1.32, z + .3, "f4f6f8", 2.6); K.quad(c, xm - .27, xm + .27, SEAT_M + .06, 1.22, z + .29, VIO, 1.8)
            K.box3(c, xm - .38, xm + .38, z - .28, z + .3, SEAT_M - .1, SEAT_M, "e4e9ee", top=VIO)
            for s in (-1, 1):
                K.box3(c, xm + s * .43 - .05, xm + s * .43 + .05, z - .22, z + .3, SEAT_M + .16, SEAT_M + .22, "8a96a4")
        # left: two sleeping pods in the wall; right: plant tubes
        for h_ in (.35, 1.65):
            K.sidequad(c, -hw + .02, 4.0, 6.5, h_, h_ + 1.0, "8a96a4", 2.6); K.sidequad(c, -hw + .03, 4.15, 6.35, h_ + .1, h_ + .9, "2c3a5c", 2.2)
            K.sidequad(c, -hw + .04, 4.15, 6.35, h_ + .1, h_ + .3, "f4f6f8", 1.8); K.sidequad(c, -hw + .04, 4.85, 6.35, h_ + .18, h_ + .4, VIO, 1.8)
            K.sidequad(c, -hw + .05, 4.22, 4.7, h_ + .28, h_ + .44, "ffffff", 1.8); K.sidequad(c, -hw + .05, 4.4, 5.0, h_ + .78, h_ + .84, "ffe9a8", 1.4)
        for z in (4.3, 5.3, 6.3):
            x, y = K.pt(3.95, 0, z); p = K.pz(z); K.fshadow(c, 3.95, z, .6, .2)
            S.box(c, x - .27 * p, y - .3 * p, .54 * p, .3 * p, "8a96a4", 6, 2.3); S.box(c, x - .24 * p, y - 1.5 * p, .48 * p, 1.2 * p, "d8f2ee", 8, 2.2, .75)
            for k in range(5):
                a = (k - 2) * .35; ln = (.75 - .08 * abs(k - 2)) * p; line(c, ((x, y - .32 * p), (x + math.sin(a) * ln * .5, y - .32 * p - ln)), "4a9a5a", .03 * p); oval(c, x + math.sin(a) * ln * .5, y - .32 * p - ln, .08 * p, .06 * p, "6cc070", 1.5)
            S.box(c, x - .28 * p, y - 1.62 * p, .56 * p, .14 * p, "aeb9c5", 5, 2.2); line(c, ((x - .15 * p, y - 1.4 * p), (x - .15 * p, y - .5 * p)), WHITE, 5, .7)
        # floor markings
        for s in (-1, 1):
            K.hquad(c, s * 2.6 - .05, s * 2.6 + .05, 1.4, 7.4, .002, "f2c84a", 1.4)
        if not o["empty"]:
            K.box3(c, -3.75, -3.0, 5.9, 6.4, 0, .45, "e8a03a", top="f2b95a"); x, y = K.pt(-3.38, .22, 5.89); R.fit(c, "CARGO", x, y, 90, 24, WHITE)
        if tod != "day":
            R.home_grade(L, tod)
        if tod == "red":
            L.light("mid", 1200, 260, 1500, "ff3a3a", .5)
        cr = L.layer("crew", off=True)                                   # floating things
        for k, (x, y) in enumerate(((820, 560), (1520, 500), (1120, 420))):
            if k == 0:
                S.box(cr, x, y, 40, 44, WHITE, 6, 2.2); oval(cr, x + 20, y, 20, 6, "8a5a3a", 1.8); oval(cr, x + 60, y - 30, 9, 8, "8a5a3a", 1.4)
            elif k == 1:
                oval(cr, x, y, 24, 23, CRIM, 2.2); line(cr, ((x, y - 20), (x + 6, y - 34)), "6a4630", 4)
            else:
                line(cr, ((x, y), (x + 54, y - 26)), "f2b733", 9); poly(cr, [(x + 54, y - 31), (x + 68, y - 33), (x + 57, y - 21)], "2b2430", 1)


register("space_station", SS, dict(center=(0, 3.8), left=(-2.2, 3.8), right=(2.1, 4.0), desk=(0, 7.2), desk_l=(-2.2, 7.2), window=(2.3, 7.2), hatch=(3.4, 7.6), pods=(-3.6, 5.1), front=(0, 2.9)),
         [box_floor(4.2, 1.3, 7.65)], [("chair_l", -1.6, -.7, 6.0, 6.65), ("chair_r", .7, 1.6, 6.0, 6.65), ("plants", 3.6, 4.3, 4.1, 6.5), ("cargo", -3.75, -3.0, 5.9, 6.4)],
         seats=dict(pilot_l=(-1.15, 6.25, "front"), pilot_r=(1.15, 6.25, "front")), rects=dict(window=SS.rect(-3.0, 3.0, 1.02, 3.05, SS_Z)), props=dict(float_l=(800, 640), float_r=(1600, 640), earth=(1330, 560)),
         framings=dict(window=(1200, 480, 1000), pilots=(1200, 700, 850), pods=(480, 660, 900)), z_main=3.8, note=":red = alarm (screens show warnings). Weightless figures: props.float_*. on=('crew',) = floating cup, apple, pen.")
