"""rankzero HOME sets (rzA): home_dinner, home_hall (upstairs), ben_room (+gap), home_living (+tv), home_street, flashback. See rz_core."""
import math
import random

import cairo
import rz_core as R
from rz_core import (K, S, I, Cam, W, H, WHITE, GOLD, GOLD2, VIO, VIO2, LAV, LAV2, NAVY, CRIM, ROSE, MINT, TABLE_M, SEAT_M, box_floor, register,
                     stage, rect, poly, oval, line, grad, lt, dk, fin)

NAMES = ["home_dinner:night", "home_hall:night", "home_hall:night+norosie_shut+withrosie_open", "ben_room:night", "ben_room:night+gap", "home_living", "home_living+tv",
         "home_street", "home_street:dusk", "home_street:night", "flashback"]
LAYERS = dict(home_dinner={}, home_hall=dict(rosie_shut="Rosie's door leaf, closed (ON; hide it to open the doorway)", rosie_open="the same leaf standing open (off)"),
              ben_room={}, home_living={}, home_street=dict(door_open="front door standing open, warm hall inside (off)"), flashback={})
for _n in ("home_dinner", "home_hall", "ben_room", "home_living"):
    S.NATIVE.add(_n)                                                      # own warm night grade (R.warm_night)
PEACH, CREAM, TERRA, WOOD = "f8dcc4", "fbf0de", "c8714f", "b9804e"


def night_window(L, xm, h0, wm, hm, z, tod, seed=1, curtain="e9a08a"):
    """Square house window with curtains (view after the grade)."""
    f = L.ctx["far"]
    K.quad(f, xm - wm / 2 - .08, xm + wm / 2 + .08, h0 - .08, h0 + hm + .08, z, WHITE, 2)
    x0, y0 = K.pt(xm - wm / 2, h0 + hm, z); x1, y1 = K.pt(xm + wm / 2, h0, z)

    def paint(L_):
        f.save(); f.rectangle(x0, y0, x1 - x0, y1 - y0); f.clip()
        R.academy_view(f, x0, y0, x1, y1, tod, seed, "city")
        f.restore()
        cc = WHITE if tod == "day" else ("8a86b4" if tod == "night" else "e0b8b4")
        rect(f, (x0 + x1) / 2 - 4, y0, 8, y1 - y0, cc); rect(f, x0, (y0 + y1) / 2 - 4, x1 - x0, 8, cc)
    if tod == "day":
        paint(L)
    else:
        L.post.append(paint)
    c2 = f
    return (x0, y0, x1, y1), curtain


def ceiling(L, zw, hw, ceil, step=1.5, lamp=None):
    """Painted wooden beams across a home ceiling (true perspective), optional round lamp at (x, z)."""
    sk = L.ctx["sky"]
    z = zw - .5
    while z > 1.0:
        K.quad(sk, -hw, hw, ceil - .13, ceil, z, "e2bd92", 1.6); K.hquad(sk, -hw, hw, z, z + .2, ceil - .13, "cfa678", 1.4)
        z -= step
    if lamp:
        x, y = K.pt(lamp[0], ceil - .14, lamp[1]); p = K.pz(lamp[1])
        oval(sk, x, y, .34 * p, .09 * p, "fff4d6", 2); oval(sk, x, y - .02 * p, .1 * p, .025 * p, GOLD, 1.3)


def curtains(c, xm, h1, h0, wm, z, col):
    """Two gathered curtains beside a window + gold rod; drawn on mid so the late window view never covers them."""
    p = K.pz(z)
    a, b = K.pt(xm - wm / 2 - .35, h1 + .12, z), K.pt(xm + wm / 2 + .35, h1 + .12, z)
    line(c, (a, b), GOLD2, .04 * p)
    for s in (-1, 1):
        for k in range(4):
            x = xm + s * (wm / 2 + .28 - k * .1)
            u0, v0 = K.pt(x - .06, h1 + .1, z); u1, v1 = K.pt(x + .06, h0, z)
            S.box(c, u0, v0, u1 - u0, v1 - v0, col if k % 2 else lt(col, .15), 6, 1.6)


# ================================================================== DINNER
HD = Cam(560, 1.95, 1080)
HD_Z, HD_HW = 5.8, 5.0
HD_T = (0, 3.7, 4.7)                                                      # long table centre x, z, length


@stage("home_dinner")
def _dinner(L, o):
    """Dining room: a 4.7 m long table, Ben alone at the left end, Mom and Rosie at the right end."""
    tod = o["tod"]
    L.interior = True
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    zw = HD_Z
    with HD.on():
        K.room(L, zw, HD_HW * 2, 3.0, PEACH, "f0ccb2", ("c99a68", "ab7a4e"), "wood", .5, "fdf3e6", None, (0, 0), "fffaf0", wains=(.95, "f3e3d2"))
        K.quad(f, -HD_HW, HD_HW, .95, 1.02, zw - .01, WHITE, 1.5); K.quad(f, -HD_HW, HD_HW, 2.86, 3.0, zw - .01, WHITE, 1.5)
        night_window(L, -2.7, 1.2, 1.5, 1.25, zw - .01, tod, 5)
        curtains(c, -2.7, 2.45, .95, 1.5, zw - .05, "b78ac8")
        ceiling(L, zw, HD_HW, 3.0)
        # family photos: three frames going down in distance, all without people (stars, house, wings)
        for k, (xm, hm, wm, hh, cc) in enumerate(((-1.15, 1.65, .52, .66, ROSE), (-.45, 1.75, .62, .5, MINT), (-.45, 1.32, .4, .34, GOLD), (.3, 1.6, .56, .7, VIO))):
            K.quad(f, xm - wm / 2 - .05, xm + wm / 2 + .05, hm - .05, hm + hh + .05, zw - .02, WOOD, 1.8); K.quad(f, xm - wm / 2, xm + wm / 2, hm, hm + hh, zw - .03, lt(cc, .55), 1.3)
            x, y = K.pt(xm, hm + hh / 2, zw - .04)
            q = K.pz(zw)
            if k == 1:
                poly(f, [(x - .22 * q, y + .17 * q), (x - .02 * q, y - .1 * q), (x + .1 * q, y + .05 * q), (x + .17 * q, y - .03 * q), (x + .28 * q, y + .17 * q)], cc, 1.3)
            else:
                R.star(f, x, y, .13 * q, cc, 1.4)
        # kitchen opening with counter
        K.quad(f, 1.25, 3.0, 0, 2.25, zw - .005, WHITE, 2); K.quad(f, 1.35, 2.9, 0, 2.15, zw - .01, "f6ead2", 1.6)
        K.quad(f, 1.35, 2.9, 0, .9, zw - .015, "8fb8a8", 1.6)
        for k in range(3):
            K.quad(f, 1.4 + k * .5, 1.85 + k * .5, .08, .8, zw - .02, "a6cbbc", 1.4); x, y = K.pt(1.75 + k * .5, .62, zw - .02); oval(f, x, y, 5, 5, GOLD, 1)
        K.quad(f, 1.35, 2.9, .9, .97, zw - .025, "e8dcc8", 1.4)
        q = K.pz(zw)
        x, y = K.pt(1.75, .97, zw - .02); S.box(f, x - .17 * q, y - .2 * q, .34 * q, .2 * q, CRIM, 6, 1.6); S.box(f, x - .19 * q, y - .23 * q, .38 * q, .05 * q, "8a2c22", 3, 1.3)
        x, y = K.pt(2.45, .97, zw - .02); S.box(f, x - .2 * q, y - .26 * q, .4 * q, .26 * q, "d8d4de", 6, 1.5); rect(f, x - .13 * q, y - .2 * q, .2 * q, .13 * q, "5a5470")
        K.quad(f, 1.4, 2.85, 1.62, 1.67, zw - .03, WOOD, 1.3)
        for k, cc in enumerate((ROSE, GOLD, MINT, "b79cf0", TERRA)):
            x, y = K.pt(1.58 + k * .27, 1.67, zw - .03); S.box(f, x - .07 * q, y - .17 * q, .14 * q, .17 * q, cc, 5, 1.4)
        # sideboard right
        K.box3(c, 3.35, 4.75, zw - .5, zw - .03, .08, .88, WOOD); K.quad(c, 3.42, 4.02, .16, .8, zw - .51, lt(WOOD, .15), 1.4); K.quad(c, 4.08, 4.68, .16, .8, zw - .51, lt(WOOD, .15), 1.4)
        for xm in (3.94, 4.16):
            x, y = K.pt(xm, .5, zw - .52); oval(c, x, y, 6, 6, GOLD, 1.2)
        x, y = K.pt(3.75, .88, zw - .3); R.trophy(c, x, y, 1.9 * q); x, y = K.pt(4.35, .88, zw - .3)
        S.box(c, x - .1 * q, y - .22 * q, .2 * q, .22 * q, WHITE, 8, 1.6)
        for k, cc in enumerate((ROSE, "f7d77a", "ffffff", ROSE, "b79cf0")):
            a = -1.1 + k * .55
            line(c, ((x, y - .2 * q), (x + math.sin(a) * .2 * q, y - .2 * q - math.cos(a) * .26 * q)), "5a9a5e", 4); oval(c, x + math.sin(a) * .2 * q, y - .2 * q - math.cos(a) * .28 * q, .07 * q, .07 * q, cc, 1.4)
        K.quad(f, 3.5, 4.6, 1.45, 2.4, zw - .02, WOOD, 2); K.quad(f, 3.57, 4.53, 1.52, 2.33, zw - .03, "f6e6cc", 1.2)
        x, y = K.pt(4.05, 1.92, zw - .04); R.fit(f, "FAMILY", x, y - 6, 150, 34, TERRA); R.fit(f, "FIRST", x, y + 34, 150, 34, TERRA)
        R.planter(c, -4.3, 5.2, 1.4, 6)
        K.rug(c, 0, 3.7, 6.4, 2.6, "8a4a5a", "a8606e")
        # chairs behind the table and at the ends; table = front layer
        xt, zt, ln = HD_T
        for xm in (-1.0, .1, 1.35):
            K.chair(c, xm, zt + .62, "b78ac8", "front", WOOD)
        K.chair(c, xt - ln / 2 - .35, zt, "b78ac8", "right", WOOD, wd=.46); K.chair(c, xt + ln / 2 + .35, zt, "b78ac8", "left", WOOD, wd=.46)
        fr = L.front(HD.zy(zt - .42))
        K.table(fr, xt, zt, ln, .84, TABLE_M, "c98f5a", cloth=None)
        K.hquad(fr, xt - ln / 2 + .25, xt + ln / 2 - .25, zt - .14, zt + .14, TABLE_M + .003, "f3e3d2", 1.3)
        p = K.pz(zt)

        def dish(xm, z, w=.13, food=None, col=WHITE):
            x, y = K.pt(xm, TABLE_M + .01, z); oval(fr, x, y, w * p, w * .34 * p, col, 1.8); oval(fr, x, y - 2, w * .7 * p, w * .22 * p, food or "efe6da", 1.2)
        dish(xt - ln / 2 + .25, zt, .14, "c8714f"); dish(1.35, zt + .2, .14, "c8714f"); dish(xt + ln / 2 - .25, zt, .14, "c8714f")
        for k in range(9):                                                   # pasta bowl in the middle of the right half
            pass
        x, y = K.pt(1.0, TABLE_M + .01, zt - .05)
        fr.new_path(); fr.arc(x, y - .14 * p, .2 * p, 0, math.pi); fr.close_path(); fin(fr, MINT, 2); oval(fr, x, y - .14 * p, .2 * p, .06 * p, "f2c25a", 1.6)
        for xm, z in ((xt - ln / 2 + .5, zt + .12), (1.65, zt + .15), (xt + ln / 2 - .5, zt + .12)):
            x, y = K.pt(xm, TABLE_M + .01, z); S.box(fr, x - .035 * p, y - .13 * p, .07 * p, .13 * p, "e2e6fb", 3, 1.5, .85)
        for xm in (-.55, .2):                                                 # candles
            x, y = K.pt(xm, TABLE_M + .01, zt); S.box(fr, x - .05 * p, y - .03 * p, .1 * p, .03 * p, GOLD, 2, 1.3); S.box(fr, x - .017 * p, y - .22 * p, .034 * p, .2 * p, "fff6e6", 2, 1.3)
        x, y = K.pt(-.18, TABLE_M + .01, zt); S.box(fr, x - .07 * p, y - .2 * p, .14 * p, .2 * p, "b9c4f4", 8, 1.6, .9); oval(fr, x, y - .2 * p, .05 * p, .015 * p, "e2e6fb", 1.2)
        # pendant lamps
        for xm in (-1.4, 1.4):
            a, b = K.pt(xm, 3.0, zt), K.pt(xm, 2.3, zt)
            line(c, (a, b), "7a5a48", 5)
            poly(c, [(b[0] - .1 * p, b[1]), (b[0] + .1 * p, b[1]), (b[0] + .32 * p, b[1] + .24 * p), (b[0] - .32 * p, b[1] + .24 * p)], "e8a84a", 2.2)
            oval(c, b[0], b[1] + .24 * p, .32 * p, .06 * p, "fff2c8", 1.8)
            L.light("mid", b[0], b[1] + .3 * p, 1.3 * p, "ffc878", .16); L.light("far", b[0], b[1] + .5 * p, 2.4 * p, "ffc070", .16)
        L.light("mid", *K.pt(0, .3, 3.2), 1000, "ffcf90", .12)
    if tod != "day":
        R.warm_night(L)


_xt, _zt, _ln = HD_T
register("home_dinner", HD, dict(ben_side=(-3.5, 3.4), mom_side=(3.4, 3.4), center=(0, 2.6), kitchen=(2.1, 5.3), front=(0, 2.4), behind=(-1.6, 4.9)),
         [box_floor(4.7, 1.3, 5.5)],
         [("table", _xt - _ln / 2, _xt + _ln / 2, _zt - .42, _zt + .42), ("sideboard", 3.35, 4.75, 5.3, 5.8), ("planter", -4.6, -4.0, 4.9, 5.5),
          ("chair_l", -2.95, -2.45, 3.45, 3.95), ("chair_r", 2.45, 2.95, 3.45, 3.95)] + [(f"chair{k}", x - .22, x + .22, _zt + .42, _zt + .84) for k, x in enumerate((-1.0, .1, 1.35))],
         seats=dict(ben=(_xt - _ln / 2 - .35, _zt, "right"), rosie=(1.35, _zt + .62, "front"), mom=(_xt + _ln / 2 + .35, _zt, "left"), empty1=(-1.0, _zt + .62, "front"), empty2=(.1, _zt + .62, "front")),
         tops=dict(table=HD.top(_xt - _ln / 2, _xt + _ln / 2, TABLE_M, _zt - .42)), props=dict(plate_ben=HD.P2(-2.1, TABLE_M, _zt), plate_rosie=HD.P2(1.35, TABLE_M, _zt + .2), plate_mom=HD.P2(2.1, TABLE_M, _zt)),
         z_main=2.8, note="Ben sits at the left end (profile, facing right), Rosie behind the table on the right (4.1 m away), Mom at the right end. Table = depth-sorted front.")

# ================================================================== UPSTAIRS HALL
HH = Cam(585, 1.85, 1150)
HH_Z = 4.8
HH_R, HH_B = 1.15, -1.75                                                  # Rosie's / Ben's door centres
DW, DH = .92, 2.06


@stage("home_hall")
def _home_hall(L, o):
    """Upstairs hallway: BEN's door left, ROSIE's door right (leaf = layer), stairs, window, runner carpet."""
    tod = o["tod"]
    L.interior = True
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    zw = HH_Z
    with HH.on():
        K.room(L, zw, 22, 2.75, "f4e2d2", None, ("c99a68", "ab7a4e"), "wood", .5, "fdf3e6", None, (0, 0), "fffaf0", wains=(.9, "e9cfc4"))
        K.quad(f, -11, 11, .9, .97, zw - .01, WHITE, 1.5); K.quad(f, -11, 11, 2.6, 2.75, zw - .01, WHITE, 1.5); K.quad(f, -11, 11, 0, .14, zw - .01, WHITE, 1.5)
        q = K.pz(zw)
        ceiling(L, zw, 11, 2.75, 1.2, (.2, 2.9))
        # Ben's door
        K.quad(f, HH_B - DW / 2 - .1, HH_B + DW / 2 + .1, 0, DH + .1, zw - .015, WHITE, 2); K.quad(f, HH_B - DW / 2, HH_B + DW / 2, 0, DH, zw - .02, "b48a62", 2)
        for a, b in ((.18, .85), (1.08, DH - .2)):
            K.quad(f, HH_B - .32, HH_B + .32, a, b, zw - .025, dk("b48a62", .1), 1.5)
        K.quad(f, HH_B - DW / 2, HH_B + DW / 2, 0, .025, zw - .026, "3a2a34", 0, out=False)
        x, y = K.pt(HH_B + .36, 1.0, zw - .03); oval(f, x, y, .035 * q, .035 * q, GOLD, 1.5)
        R.plate(f, HH_B, 1.52, zw - .04, .5, .2, "BEN", NAVY)
        # Rosie's doorway: opening with her pink room, leaf on its own layer
        K.quad(f, HH_R - DW / 2 - .1, HH_R + DW / 2 + .1, 0, DH + .1, zw - .015, WHITE, 2)
        x0, y0 = K.pt(HH_R - DW / 2, DH, zw - .02); x1, y1 = K.pt(HH_R + DW / 2, 0, zw - .02)
        f.save(); f.rectangle(x0, y0, x1 - x0, y1 - y0); f.clip()
        zr = zw + 3.0
        K.quad(f, -3, 5, .0, 3.0, zr, "f6c4d2", 0, out=False)
        for k in range(16):
            K.quad(f, -3 + k * .5, -2.75 + k * .5, 0, 3, zr - .01, "f9d3dd", 0, out=False)
        K.hquad(f, -3, 5, zw, zr, 0, "d9a878", 1.4)
        K.hquad(f, .7, 2.2, zw + .5, zw + 2.0, .01, "fbe6ec", 1.3)
        K.bed(f, 1.9, zw + 2.4, 1.9, .9, WHITE, "fff6f0", "e88aa6", "ffffff", "right")
        x, y = K.pt(1.15, 1.75, zr - .02); R.star(f, x, y, .26 * K.pz(zr), GOLD, 1.6)
        for k in range(5):
            a, b = K.pt(.85 + k * .18, 2.25 - .1 * math.sin(math.pi * k / 4), zr - .03); R.star(f, a, b, .05 * K.pz(zr), WHITE, 1)
        f.restore()
        L.light("far", (x0 + x1) / 2, (y0 + y1) / 2 + 60, 330, "ffc8b0", .35)
        dy = HH.fl(zw - .02)
        sh, op = L.layer("rosie_shut"), L.layer("rosie_open", off=True)
        R.LAYER_Z.setdefault("home_hall", {}).update(rosie_shut=dy, rosie_open=dy)
        K.quad(sh, HH_R - DW / 2, HH_R + DW / 2, 0.015, DH, zw - .02, "f0a0b4", 2)
        for a, b in ((.18, .85), (1.08, DH - .2)):
            K.quad(sh, HH_R - .32, HH_R + .32, a, b, zw - .025, dk("f0a0b4", .09), 1.5)
        x, y = K.pt(HH_R - .36, 1.0, zw - .03); oval(sh, x, y, .035 * q, .035 * q, GOLD, 1.5)
        x, y = K.pt(HH_R, 1.62, zw - .04)
        for s in (-1, 1):
            for k in range(3):
                an = .1 + k * .35
                poly(sh, [(x + s * .08 * q, y + .02 * q), (x + s * math.cos(an) * .36 * q, y - math.sin(an) * .24 * q), (x + s * math.cos(an) * .3 * q, y - math.sin(an) * .24 * q + .07 * q)], WHITE, 1.4)
        R.star(sh, x, y, .15 * q, GOLD, 1.8); R.plate(sh, HH_R, 1.2, zw - .04, .62, .2, "ROSIE", "fff6f0", "c8507a", WHITE)
        th = math.radians(68)                                               # leaf swung into the hallway, hinge right
        hx, tx, tz = HH_R + DW / 2, HH_R + DW / 2 - DW * math.cos(th) * -1, zw - .02 - DW * math.sin(th)
        poly(op, [K.pt(hx, .015, zw - .02), K.pt(tx, .015, tz), K.pt(tx, DH, tz), K.pt(hx, DH, zw - .02)], "e892a8", 2.2)

        def lp(u, h_):
            return K.pt(hx + (tx - hx) * u, h_, zw - .02 + (tz - zw + .02) * u)
        for a, b in ((.18, .85), (1.08, DH - .2)):
            poly(op, [lp(.16, a), lp(.84, a), lp(.84, b), lp(.16, b)], dk("e892a8", .09), 1.5)
        x, y = lp(.92, 1.0); oval(op, x, y, 9, 10, GOLD, 1.5)
        # window, pictures, console between the doors
        night_window(L, -.32, 1.2, .95, 1.05, zw - .01, tod, 9)
        curtains(c, -.32, 2.25, 1.0, .95, zw - .05, "b78ac8")
        for xm, hm, cc, s_ in ((-3.1, 1.5, GOLD, .5), (2.35, 1.55, VIO, .46), (3.0, 1.35, MINT, .54), (3.7, 1.6, ROSE, .46)):
            K.quad(f, xm - s_ / 2 - .05, xm + s_ / 2 + .05, hm - .05, hm + s_ * 1.2 + .05, zw - .02, WOOD, 1.8); K.quad(f, xm - s_ / 2, xm + s_ / 2, hm, hm + s_ * 1.2, zw - .03, lt(cc, .55), 1.3)
            x, y = K.pt(xm, hm + s_ * .6, zw - .04); R.star(f, x, y, .13 * q, cc, 1.4)
        K.box3(c, -.8, .12, zw - .36, zw - .03, .58, .64, WOOD)
        for xm in (-.75, .07):
            K.leg(c, xm, zw - .34, .58, .045, dk(WOOD, .1)); K.leg(c, xm, zw - .06, .58, .045, dk(WOOD, .1))
        x, y = K.pt(-.55, .64, zw - .2); S.box(c, x - .07 * q, y - .15 * q, .14 * q, .15 * q, MINT, 6, 1.6)
        for k in range(5):
            a = -1 + k * .5; line(c, ((x, y - .14 * q), (x + math.sin(a) * .16 * q, y - .14 * q - math.cos(a) * .17 * q)), "5a9a5e", 6)
        x, y = K.pt(-.1, .64, zw - .2)                                        # little lamp
        S.box(c, x - .05 * q, y - .03 * q, .1 * q, .03 * q, GOLD, 2, 1.3); line(c, ((x, y), (x, y - .2 * q)), GOLD2, 6); poly(c, [(x - .07 * q, y - .33 * q), (x + .07 * q, y - .33 * q), (x + .12 * q, y - .18 * q), (x - .12 * q, y - .18 * q)], "fff0c8", 1.8)
        L.light("mid", x, y - .2 * q, 240, "ffc878", .3); L.light("far", x, y - .2 * q, 480, "ffc070", .2)
        # stairs going down on the left: railing
        K.hquad(c, -5.4, -2.75, 3.9, zw - .02, .003, "5e4030", 1.6)
        for k in range(5):
            K.hquad(c, -5.4 + k * .1, -2.8 - k * .5, 3.95, zw - .06, .004 - k * .0, dk("8a6040", .1 * k), 1)
        fr = L.front(HH.zy(3.85))
        for k in range(11):
            xm = -5.4 + k * .26
            line(fr, (K.pt(xm, 0, 3.85), K.pt(xm, .9, 3.85)), WHITE, 11); line(fr, (K.pt(xm, 0, 3.85), K.pt(xm, .9, 3.85)), "e9dccb", 3)
        K.box3(fr, -5.5, -2.62, 3.8, 3.92, .88, .96, WOOD); K.box3(fr, -2.82, -2.66, 3.77, 3.95, 0, 1.08, WHITE); x, y = K.pt(-2.74, 1.14, 3.8); oval(fr, x, y, 24, 24, WOOD, 1.8)
        K.rug(c, .9, 3.75, 6.2, 1.0, "8a4a5a", "a8606e")
        R.planter(c, 2.5, 4.5, .95, 8)
        K.box3(c, 3.1, 4.1, zw - .45, zw - .03, 0, .85, WHITE); K.quad(c, 3.17, 4.03, .1, .42, zw - .46, "efe2d2", 1.4); K.quad(c, 3.17, 4.03, .48, .78, zw - .46, "efe2d2", 1.4)
        L.light("mid", *K.pt(0, 0, 3.6), 900, "ffd09a", .14)
    if tod != "day":
        R.warm_night(L)


register("home_hall", HH, dict(rosie=(HH_R - .7, 4.2), rosie_in=(HH_R, 5.15), ben=(-1.6, 3.6), ben_3m=(HH_R - 3.35, 3.7), center=(-.3, 3.6), front=(0, 2.8), right=(2.6, 3.4)),
         [box_floor(5.2, 1.2, 4.55), [(HH_R - DW / 2 + .05, 6.4), (HH_R + DW / 2 - .05, 6.4), (HH_R + DW / 2 - .05, 4.5), (HH_R - DW / 2 + .05, 4.5)]],
         [("stairs", -5.5, -2.62, 3.75, 4.8), ("console", -.8, .12, 4.4, 4.8), ("planter", 2.25, 2.75, 4.25, 4.75), ("chest", 3.1, 4.1, 4.3, 4.8)],
         doors=dict(ben=HH.door(HH_B, HH_Z, DW, DH), rosie=HH.door(HH_R, HH_Z, DW, DH)), rects=dict(rosie_opening=HH.rect(HH_R - DW / 2, HH_R + DW / 2, 0, DH, HH_Z - .02), ben_gap=HH.rect(HH_B - DW / 2, HH_B + DW / 2, 0, .025, HH_Z)),
         z_main=3.7, note="rosie_in = inside her doorway (clip her to rects.rosie_opening): the leaf layers are depth-sorted in front of her. Close = squash rosie_open -> rosie_shut.")

# ================================================================== BEN'S ROOM (+gap insert)
BR = Cam(565, 1.9, 1080)
BR_Z, BR_HW = 5.4, 3.9
BG_ = Cam(170, .62, 1500)                                                 # +gap: floor-level insert at the door
BG_Z = 1.75


@stage("ben_room")
def _ben_room(L, o):
    """Ben's room: bed, desk, window, shelves, door with a gap under it. +gap = floor-level close-up of the gap."""
    tod = o["tod"]
    L.interior = True
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    if o["variant"] == "gap":
        with BG_.on():
            zw = BG_Z
            K.quad(f, -3, 3, 0, 2.6, zw, "cfc6de", 0, out=False)
            K.hquad(c, -4, 4, .7, zw, 0, "b98a5e", 1.8)
            for k in range(-9, 10):                                        # boards run toward the door
                line(c, (K.pt(k * .16, 0, zw), K.pt(k * .16, 0, .7)), "96693f", 3)
            for k in range(-9, 9):
                zz = .85 + ((k * 7) % 5) * .17
                line(c, (K.pt(k * .16, 0, zz), K.pt(k * .16 + .16, 0, zz)), "96693f", 2.5)
            for s in (-1, 1):
                K.quad(f, s * .5 if s > 0 else -3, 3 if s > 0 else -.5, 0, .12, zw - .012, WHITE, 2); K.quad(f, .46 if s > 0 else -.6, .6 if s > 0 else -.46, 0, 2.2, zw - .02, WHITE, 2.4)
            K.quad(f, -.46, .46, 0, .03, zw - .021, "fff0c0", 0, out=False)
            K.quad(f, -.46, .46, .03, 2.05, zw - .022, "b48a62", 2.6); K.quad(f, -.33, .33, .13, .75, zw - .024, dk("b48a62", .09), 2)
            K.quad(f, -.46, .46, .03, .038, zw - .025, dk("b48a62", .35), 0, out=False)
            g = cairo.LinearGradient(0, K.zy(zw), 0, K.zy(1.15))
            g.add_color_stop_rgba(0, 1, .9, .62, .75); g.add_color_stop_rgba(1, 1, .85, .55, 0)
            c.new_path(); [c.line_to(*q) for q in (K.pt(-.46, 0, zw), K.pt(.46, 0, zw), K.pt(.66, 0, 1.15), K.pt(-.66, 0, 1.15))]; c.close_path(); c.set_source(g); c.fill()
            x, y = K.pt(-.78, .02, 1.6)                                     # sock ball, skirting plug, rug edge
            K.hquad(c, .28, 3, .7, 1.02, .008, "6a4a86", 2); K.hquad(c, .33, 3, .7, .98, .009, "8a6aa6", 1.4)
            K.quad(f, .72, .84, .2, .32, zw - .013, "f7f1e6", 2); x, y = K.pt(.78, .26, zw - .02); oval(f, x - 14, y, 6, 6, "5a5470", 1); oval(f, x + 14, y, 6, 6, "5a5470", 1)
            L.light("mid", *K.pt(0, 0, 1.5), 760, "ffd890", .2)
            for q in range(7):                                              # even strip of light along the gap
                L.light("far", *K.pt(-.39 + .13 * q, .015, zw), 150, "ffdf9a", .3)
        R.warm_night(L, (.6, .5, .56))
        return
    zw = BR_Z
    with BR.on():
        K.room(L, zw, BR_HW * 2, 2.75, "d9d0e6", "cbbfdc", ("c99a68", "ab7a4e"), "wood", .5, "f3eef8", None, (0, 0), "fffaf0", wains=None)
        K.quad(f, -BR_HW, BR_HW, 0, .13, zw - .01, WHITE, 1.5); K.quad(f, -BR_HW, BR_HW, 2.62, 2.75, zw - .01, WHITE, 1.5)
        q = K.pz(zw)
        night_window(L, -1.35, 1.15, 1.35, 1.2, zw - .01, tod, 15); curtains(c, -1.35, 2.35, .85, 1.35, zw - .05, "8a6aa6")
        ceiling(L, zw, BR_HW, 2.75, 1.4, (.3, 3.0))
        # posters: no powers, just ordinary things
        R.poster_art(f, .3, 1.3, zw - .01, .72, 1.0, "BE KIND", None, MINT, "star"); K.quad(f, -3.3, -2.5, 1.45, 2.15, zw - .01, "fff6e0", 1.6)
        x, y = K.pt(-2.9, 1.8, zw - .02); R.fit(f, "3 M", x, y + 16, 150, 60, CRIM); line(f, (K.pt(-3.2, 1.56, zw - .02), K.pt(-2.6, 1.56, zw - .02)), CRIM, 5)
        # door, right
        xd = 2.55
        K.quad(f, xd - .56, xd + .56, 0, DH + .1, zw - .015, WHITE, 2); K.quad(f, xd - .46, xd + .46, .03, DH, zw - .02, "b48a62", 2); K.quad(f, xd - .46, xd + .46, 0, .03, zw - .021, "ffe9b0", 0, out=False)
        for a, b in ((.18, .85), (1.08, DH - .2)):
            K.quad(f, xd - .32, xd + .32, a, b, zw - .025, dk("b48a62", .1), 1.5)
        x, y = K.pt(xd - .36, 1.0, zw - .03); oval(f, x, y, .035 * q, .035 * q, GOLD, 1.5)
        L.post.append(lambda L_, r=BR.rect(xd - .46, xd + .46, 0, .03, zw - .02): rect(L_.ctx["far"], *r, "ffe2a0"))
        L.light("mid", *K.pt(xd, 0, zw - .3), 230, "ffd890", .5)
        # shelf + books
        K.quad(f, 1.0, 1.85, 1.72, 1.77, zw - .2, WOOD, 1.4)
        for k in range(8):
            x, y = K.pt(1.06 + k * .09, 1.77, zw - .2); hh = (.24, .3, .27, .22)[k % 4] * q; S.box(f, x, y - hh, .08 * q, hh, (CRIM, GOLD, MINT, VIO, ROSE)[k % 5], 2, 1.3)
        # bed along the back wall left, desk right of it
        K.bed(c, -1.9, 4.55, 2.05, 1.05, WOOD, "f4f0e8", "8a78c0", "ffffff", "left")
        K.box3(c, -.15, 1.35, zw - .75, zw - .05, TABLE_M - .04, TABLE_M + .02, WOOD); K.box3(c, .85, 1.32, zw - .72, zw - .08, 0, TABLE_M - .04, lt(WOOD, .1)); K.leg(c, -.1, zw - .72, TABLE_M - .04, .05, dk(WOOD, .1))
        for k in range(3):
            K.quad(c, .9, 1.27, .06 + k * .18, .2 + k * .18, zw - .73, lt(WOOD, .25), 1.3)
        x, y = K.pt(.0, TABLE_M + .02, zw - .4); p = K.pz(zw - .4)
        S.box(c, x - .06 * p, y - .03 * p, .12 * p, .03 * p, CRIM, 2, 1.3); line(c, ((x, y), (x - .06 * p, y - .25 * p), (x + .1 * p, y - .36 * p)), CRIM, 6); poly(c, [(x + .05 * p, y - .4 * p), (x + .16 * p, y - .36 * p), (x + .18 * p, y - .24 * p), (x + .02 * p, y - .3 * p)], CRIM, 1.6)
        L.light("mid", x + .15 * p, y - .15 * p, 240, "ffc878", .35); L.light("far", x + .1 * p, y - .3 * p, 480, "ffc070", .25)
        for k in range(3):
            K.hquad(c, .3 + k * .02, .62 + k * .02, zw - .55, zw - .25, TABLE_M + .025 + k * .012, "fffdf6", 1.2)
        x, y = K.pt(1.0, TABLE_M + .02, zw - .3)
        for k, cc in enumerate(("5aa05e", CRIM, GOLD, "5aa05e")):                    # crayons in a mug (green ones: the sorry crayon)
            line(c, ((x - 14 + k * 9, y - 20), (x - 20 + k * 13, y - 74)), cc, 8)
        S.box(c, x - 24, y - 46, 48, 46, WHITE, 6, 1.6)
        K.chair(c, .55, zw - 1.05, "8a78c0", "back", WOOD)
        K.rug(c, .3, 3.3, 3.2, 1.3, "6a4a86", "8a6aa6", oval_=True)
        K.bin_(c, 1.75, 4.95, "8a78c0", .42, .34); K.ball(c, -3.3, 3.6, .12, "ef8a4a"); K.box3(c, 3.05, 3.8, 3.5, 4.3, 0, .95, WHITE)
        for k in range(3):
            K.quad(c, 3.12, 3.73, .08 + k * .29, .32 + k * .29, 3.49, "efe6dc", 1.3); K.quad(c, 3.36, 3.49, .18 + k * .29, .22 + k * .29, 3.48, GOLD, 1)
        x, y = K.pt(3.35, .95, 3.8)
        S.box(c, x - 40, y - 60, 80, 60, "e9c9a0", 4, 1.8); line(c, ((x - 40, y - 42), (x + 40, y - 42)), "a8784a", 4)
    if tod != "day":
        R.warm_night(L, (.74, .62, .64))


register("ben_room", BR, dict(ben=(1.6, 3.9), door=(2.45, 4.7), center=(.2, 3.5), window=(-.6, 3.7), front=(0, 2.5)),
         [box_floor(3.6, 1.2, 5.1)], [("bed", -2.95, -.85, 4.0, 5.1), ("desk", -.15, 1.35, 4.65, 5.4), ("chair", .33, .77, 4.12, 4.58), ("dresser", 3.05, 3.8, 3.5, 4.3), ("bin", 1.58, 1.92, 4.9, 5.3)],
         seats=dict(bed=(-1.7, 4.15, "front", .34), desk=(.55, BR_Z - 1.05, "back")), doors=dict(door=BR.door(2.55, BR_Z, .92, DH)), tops=dict(desk=BR.top(-.15, 1.35, TABLE_M + .02, BR_Z - .75)),
         rects=dict(gap=BR.rect(2.09, 3.01, 0, .03, BR_Z - .02)), props=dict(note_from=BR.P2(2.55, 0, BR_Z - .05), note_to=BR.P2(2.4, 0, 4.75), shoebox=BR.P2(3.35, .95, 3.8), pillow=BR.P2(-2.6, .42, 4.6)),
         z_main=3.9, variants=["gap"], note="The note slides from note_from to note_to. +gap = floor-level insert (no people).")
register("ben_room+gap", BG_, dict(note=(0, 1.35)), [box_floor(1.2, .8, 1.7)], rects=dict(gap=BG_.rect(-.46, .46, 0, .03, BG_Z - .02)),
         props=dict(note_from=BG_.P2(0, 0, BG_Z), note_to=BG_.P2(.05, 0, 1.25)), z_main=1.35, note="Insert: a 15 cm note = .15 x ppm px. Feet shadows may block the light in rects.gap.")

# ================================================================== LIVING ROOM (sofa view / +tv)
HL = Cam(565, 1.9, 1080)
HL_Z, HL_HW = 5.8, 4.7
HL_S = (0, 4.0)                                                           # sofa centre
HT = Cam(560, 1.65, 1080)                                                 # +tv: behind the sofa
HT_Z = 5.2
HT_TV = (-1.45, 1.45, .92, 2.55)


@stage("home_living")
def _living(L, o):
    """Living room: long sofa facing us with the coffee table in front; +tv = over the sofa back to the big TV."""
    tod = o["tod"]
    L.interior = True
    if o["variant"] == "tv":
        return _living_tv(L, o)
    f, c = L.ctx["far"], L.ctx["mid"]
    zw = HL_Z
    with HL.on():
        K.room(L, zw, HL_HW * 2, 2.9, PEACH, "f0ccb2", ("c99a68", "ab7a4e"), "wood", .5, "fdf3e6", None, (0, 0), "fffaf0", wains=None)
        K.quad(f, -HL_HW, HL_HW, 0, .14, zw - .01, WHITE, 1.5); K.quad(f, -HL_HW, HL_HW, 2.76, 2.9, zw - .01, WHITE, 1.5)
        q = K.pz(zw)
        night_window(L, -2.75, 1.05, 1.7, 1.4, zw - .01, tod, 21); curtains(c, -2.75, 2.45, .3, 1.7, zw - .05, "b78ac8")
        for xm, hm, wm, hh, cc in ((-.75, 1.5, .8, .6, MINT), (.15, 1.7, .5, .62, ROSE), (.15, 1.35, .5, .24, GOLD), (.85, 1.5, .6, .78, VIO)):
            K.quad(f, xm - wm / 2 - .05, xm + wm / 2 + .05, hm - .05, hm + hh + .05, zw - .02, WOOD, 1.8); K.quad(f, xm - wm / 2, xm + wm / 2, hm, hm + hh, zw - .03, lt(cc, .55), 1.3)
            x, y = K.pt(xm, hm + hh / 2, zw - .04); R.star(f, x, y, min(wm, hh) * .27 * q, cc, 1.4)
        ceiling(L, zw, HL_HW, 2.9, 1.45, (0, 3.2))
        # hallway door right (to the front door) + shelf unit
        K.quad(f, 1.65, 2.8, 0, 2.2, zw - .01, WHITE, 2); K.quad(f, 1.77, 2.68, 0, 2.08, zw - .02, "8a6fc4", 2)
        K.quad(f, 1.9, 2.55, .16, .86, zw - .03, dk("8a6fc4", .1), 1.4); K.quad(f, 1.9, 2.55, 1.1, 1.92, zw - .03, "e2e6fb", 1.5); x, y = K.pt(2.6, 1.0, zw - .03); oval(f, x, y, 8, 8, GOLD, 1.4)
        K.shelf_unit(c, 3.75, zw - .4, 1.3, 2.0, .35, WOOD, 4)
        K.rug(c, 0, 3.35, 5.0, 2.0, "8a4a5a", "a8606e")
        K.lamp_floor(L, "mid", -2.0, 4.6, 1.65, "fff0c8", tod != "day")
        R.planter(c, -4.0, 5.3, 1.25, 5)
        K.sofa(c, *HL_S, 2.9, "5fae9a", .9, 3, ("f2c25a", "b78ac8"))
        for s in (-1, 1):                                                   # arms once more: hides the lib's see-through rear legs
            a = HL_S[0] + s * 1.45 - (.2 if s > 0 else 0)
            K.box3(c, a, a + .2, 3.55, 4.4, .05, .52, "5cab97", top="6fb8a6")
        fr = L.front(HL.zy(2.72))                                            # coffee table (shoebox top)
        K.table(fr, 0, 3.0, 1.5, .55, .36, "c98f5a")
        p = K.pz(3.0)
        x, y = K.pt(-.5, .37, 3.0); S.box(fr, x - .05 * p, y - .11 * p, .1 * p, .11 * p, WHITE, 4, 1.6); oval(fr, x, y - .11 * p, .05 * p, .015 * p, "8a5a3a", 1.2)
        K.hquad(fr, .38, .68, 2.85, 3.1, .372, VIO, 1.4); K.hquad(fr, .4, .66, 2.87, 3.08, .39, "fff6e0", 1.2)
        K.box3(c, -4.4, -3.6, 3.7, 4.4, 0, .5, WOOD); x, y = K.pt(-4.0, .5, 4.0); r = K.pz(4)
        S.box(c, x - .1 * r, y - .2 * r, .2 * r, .2 * r, ROSE, 8, 1.6)
        for k in range(7):
            a = -1.2 + k * .4; line(c, ((x, y - .18 * r), (x + math.sin(a) * .25 * r, y - .18 * r - math.cos(a) * .3 * r)), ("5a9a5e", "74b46a")[k % 2], 9)
        K.armchair(c, 2.75, 3.9, "e0a05a", .95)
    if tod != "day":
        R.warm_night(L)


def _living_tv(L, o):
    tod = o["tod"]
    f, c = L.ctx["far"], L.ctx["mid"]
    zw = HT_Z
    with HT.on():
        K.room(L, zw, 9.0, 2.9, "f4d2b8", "eac2a6", ("c99a68", "ab7a4e"), "wood", .5, "fdf3e6", None, (0, 0), "fffaf0", wains=None)
        K.quad(f, -4.5, 4.5, 0, .14, zw - .01, WHITE, 1.5); K.quad(f, -4.5, 4.5, 2.76, 2.9, zw - .01, WHITE, 1.5)
        ceiling(L, zw, 4.5, 2.9, 1.4)
        a, b, h0, h1 = HT_TV
        K.quad(f, a - .06, b + .06, h0 - .06, h1 + .06, zw - .06, "26223c", 2.4); K.quad(f, a, b, h0, h1, zw - .07, "14122a", 1.6)
        line(f, (K.pt(a + .3, h0 + .2, zw - .08), K.pt(a + .8, h1 - .2, zw - .08)), "ffffff", 6, .1)
        K.box3(c, -2.1, 2.1, zw - .5, zw - .04, .12, .62, WOOD)
        for k in range(4):
            K.quad(c, -2.02 + k * 1.02, -1.06 + k * 1.02, .18, .56, zw - .51, lt(WOOD, .15), 1.4); x, y = K.pt(-1.54 + k * 1.02, .37, zw - .52); oval(c, x, y, 7, 7, GOLD, 1.2)
        q = K.pz(zw)
        x, y = K.pt(-1.85, .62, zw - .25); R.trophy(c, x, y, 1.5 * q); x, y = K.pt(1.85, .62, zw - .25); S.box(c, x - .09 * q, y - .17 * q, .18 * q, .17 * q, MINT, 6, 1.6)
        for k in range(5):
            t = -1 + k * .5; line(c, ((x, y - .16 * q), (x + math.sin(t) * .16 * q, y - .16 * q - math.cos(t) * .2 * q)), "5a9a5e", 7)
        night_window(L, -3.3, 1.05, .95, 1.35, zw - .01, tod, 27); curtains(c, -3.3, 2.4, .3, .95, zw - .05, "b78ac8")
        for xm, hm, cc in ((2.25, 1.95, ROSE), (2.25, 1.3, GOLD), (2.95, 1.6, VIO)):
            K.quad(f, xm - .29, xm + .29, hm - .05, hm + .5, zw - .02, WOOD, 1.8); K.quad(f, xm - .24, xm + .24, hm, hm + .45, zw - .03, lt(cc, .55), 1.3); x, y = K.pt(xm, hm + .22, zw - .04); R.star(f, x, y, .12 * q, cc, 1.4)
        K.rug(c, 0, 3.5, 4.4, 1.6, "8a4a5a", "a8606e"); K.table(c, 0, 3.6, 1.4, .55, .36, "c98f5a")
        R.planter(c, 3.45, 4.7, 1.3, 5); K.box3(c, -4.3, -3.6, 3.9, 4.5, 0, .5, WOOD)
        z = 2.35                                                            # sofa from behind: seat in mid, back = front layer
        K.box3(c, -1.45, 1.45, z, z + .85, .05, SEAT_M, "549c8a", top="6fbca8")
        for s in (-1, 1):
            K.box3(c, s * 1.38 - .1, s * 1.38 + .1, z, z + .85, .05, .52, "5fae9a", top="7cc4b2")
        fr = L.front(HT.zy(z - .1))
        K.box3(fr, -1.5, 1.5, z - .1, z + .12, .06, .78, "5fae9a", top="86ccba")
        for k in (-.5, .5):
            line(fr, (K.pt(k, .1, z - .11), K.pt(k, .74, z - .11)), "4a8c7a", 4)
        for s in (-1, 1):
            K.leg(fr, s * 1.4, z - .08, .07, .07, "4a3a30")
        L.light("mid", *K.pt(0, .2, 3.8), 620, "cfd8ff", .2)
    if tod != "day":
        R.warm_night(L)


register("home_living", HL, dict(door=(2.2, 5.3), center=(1.9, 3.1), mom=(-2.4, 3.6), front=(1.3, 2.4), run=(1.85, 4.7)),
         [box_floor(4.4, 1.2, 5.5)], [("sofa", -1.45, 1.45, 3.55, 4.45), ("coffee", -.75, .75, 2.72, 3.28), ("lamp", -2.2, -1.8, 4.4, 4.8), ("planter", -4.3, -3.7, 5.0, 5.6), ("side", -4.4, -3.6, 3.7, 4.4),
                                     ("armchair", 2.27, 3.23, 3.45, 4.35), ("shelf", 3.1, 4.4, 5.2, 5.8)],
         seats=dict(ben=(0, 3.95, "front"), left=(-.85, 3.95, "front"), right=(.85, 3.95, "front"), armchair=(2.75, 3.9, "front")), tops=dict(coffee=HL.top(-.75, .75, .36, 2.72)),
         doors=dict(hall=HL.door(2.225, HL_Z, .91, 2.08)), props=dict(shoebox=HL.P2(0, .37, 2.95), remote=HL.P2(.5, .4, 2.95)), z_main=3.3, variants=["tv"],
         note="Ben alone on the sofa facing us (the TV is behind the camera: light him with flicker). Shoebox stands on the coffee table at props.shoebox.")
register("home_living+tv", HT, dict(stand=(2.2, 3.4), left=(-2.3, 3.2), door=(2.5, 2.5)), [box_floor(4.2, 1.2, 4.6)],
         [("sofa", -1.5, 1.5, 2.25, 3.2), ("coffee", -.7, .7, 3.32, 3.88), ("side", -4.3, -3.6, 3.9, 4.5), ("planter", 3.15, 3.75, 4.4, 5.0)],
         seats=dict(ben=(0, 2.7, "back"), left=(-.8, 2.7, "back"), right=(.8, 2.7, "back")), rects=dict(tv=HT.rect(*HT_TV, HT_Z - .07)), props=dict(shoebox=HT.P2(0, .36, 3.5)), z_main=3.3,
         note="rects.tv = the live HERO DAY picture (about 602 x 338 px = 16:9). Ben is seen from behind over the sofa back.")

# ================================================================== STREET WITH THE FRONT DOOR
HS = Cam(690, 1.9, 1000)
HS_Z, HS_D = 11.0, (0.4, 1.05, 2.15)


@stage("home_street")
def _street(L, o):
    """Ben's house: front door with steps, garden, pavement and road, neighbours, far Academy towers."""
    tod = o["tod"]
    lit = 0 if tod == "day" else (.4 if tod == "dusk" else .75)
    L.night_k = .34
    f, c = L.ctx["far"], L.ctx["mid"]
    with HS.on():
        R.sky_layer(L, tod, 690, seed=12, sun=(1950, 210, 56) if tod == "day" else ((2050, 560, 70) if tod == "dusk" else None))
        for xm, z, h0, cc in ((-82, 170, 56, ROSE), (91, 160, 50, VIO)):
            R.tower(f, xm, z, h0, 7, 17, 9, L, lit, int(xm), 4, True, cc)
        rng = random.Random(8)
        for k in range(22):                                                 # far trees and roofs
            xm = -60 + k * 5.6 + rng.uniform(-1, 1)
            if k % 3 == 0:
                K.facade(f, xm - 3, xm + 3, 46, rng.uniform(5, 7), rng.choice(("e9d2c0", "d8cbe6", "f0e2c8", "e6c4c4")), 2, "aab6ee", 1.1, 1.0, WHITE, 6, "b0607a" if k % 2 else "7a66a8", tod, rng, lit)
            else:
                R.tree_round(f, xm, 44, rng.uniform(5, 7.5), k)
        K.ground_band(c, .8, 46, "8cc070", "74ae5e")
        # neighbours
        house(L, c, c, -11.5, 13.5, 7.2, "d8cbe6", "7a66a8", tod, lit, 3, False); house(L, c, c, 13.2, 13.5, 7.0, "f3dcc0", "b0607a", tod, lit, 5, False)
        house(L, c, c, .4, HS_Z, 8.6, "fbeede", "c8614a", tod, lit, 1, True)
        # path, lawn, hedge/fence, pavement, road
        K.path_strip(c, -.35, 1.15, 7.3, HS_Z - 1.1, "e6dccf", 1.0)
        for xm, z, s in ((-3.3, 10.2, .9), (-2.2, 10.3, .75), (3.2, 10.3, .8), (4.3, 10.2, .95)):
            K.bush3(c, xm, z, 1.3, s, int(xm * 5), flowers=(ROSE, WHITE, "f7d77a"))
        R.tree_round(c, -5.9, 8.8, 5.0, 4); K.tree3(c, 7.2, 9.4, 5.6, 9)
        for x0, x1 in ((-9.6, -.75), (1.55, 9.6)):
            K.fence_picket(c, x0, x1, 7.6, .75, WHITE)
        K.sidewalk(c, 5.7, 7.3, "d9d2de", 1.2); K.kerb(c, 5.55, "c0b8c8", .13, .18); K.road(c, 1.0, 5.45, "75708a", "f4f0e0", 3.4)
        K.mailbox(c, 1.75, 7.15, VIO); K.streetlamp(L, "mid", -4.3, 6.0, 4.2, "4a4468", tod != "day"); K.bin_(c, 5.2, 7.15, MINT, .9, .5); K.bicycle(c, 3.6, 7.35, CRIM, 1)
        K.hydrant(c, -2.6, 6.1, CRIM)
        dl = L.layer("door_open", off=True)
        xd, wd, hd = HS_D
        z = HS_Z - .06
        K.quad(dl, xd - wd / 2, xd + wd / 2, .3, .3 + hd, z, "ffdf9e", 2); K.quad(dl, xd - wd / 2, xd + wd / 2, .3, .95, z - .001, "e8b878", 0, out=False); K.quad(dl, xd - .2, xd + .25, 1.6, 2.0, z - .002, "c98f5a", 1.3)
        a, b, d, e = K.pt(xd - wd / 2, .3, z), K.pt(xd - wd / 2, .3 + hd, z), K.pt(xd - wd / 2 - .42, .3 + hd, z - .85), K.pt(xd - wd / 2 - .42, .3, z - .85)
        poly(dl, [a, b, d, e], VIO, 2)
        if tod != "day":
            L.light("mid", *K.pt(xd, .3, z - 1), 190, "ffcf8a", .45)


def house(L, f, c, xc, z, wm, col, roof, tod, lit, seed, hero):
    """Two-floor gabled house front at z (centre xc). hero = Ben's: front door with porch at HS_D (floor .3 m above the path)."""
    p = K.pz(z)
    x0, x1 = xc - wm / 2, xc + wm / 2
    K.box3(f, x0, x1, z, z + 7, 0, 5.4, col, side=dk(col, .12))
    K.quad(f, x0, x1, 0, .35, z - .02, "b9aec4", 1.6)
    a, b, t = K.pt(x0 - .45, 5.3, z - .3), K.pt(x1 + .45, 5.3, z - .3), K.pt(xc, 8.1, z - .3)
    poly(f, [a, b, t], lt(col, .3), 0, out=False)
    poly(f, [K.pt(x0, 5.4, z), K.pt(x1, 5.4, z), K.pt(xc, 7.9, z)], lt(col, .3), 2)
    for s, q in ((-1, a), (1, b)):
        poly(f, [q, t, (t[0], t[1] + .42 * p), (q[0] + s * -.5 * p, q[1] + .1 * p), (q[0], q[1] + .2 * p)], roof, 2.2)
    x, y = K.pt(xc, 6.5, z - .02)
    oval(f, x, y, .42 * p, .42 * p, WHITE, 1.8); oval(f, x, y, .33 * p, .33 * p, "ffd98a" if lit else "aab6ee", 1.5); line(f, ((x - .33 * p, y), (x + .33 * p, y)), WHITE, 4); line(f, ((x, y - .33 * p), (x, y + .33 * p)), WHITE, 4)
    rng = random.Random(seed)
    K.quad(f, x0, x1, 2.85, 3.0, z - .03, WHITE, 1.5)

    def win(xm, h0, wd, hh):
        on = rng.random() < lit
        K.quad(f, xm - wd / 2 - .1, xm + wd / 2 + .1, h0 - .1, h0 + hh + .1, z - .04, WHITE, 1.8); K.quad(f, xm - wd / 2, xm + wd / 2, h0, h0 + hh, z - .05, "ffd98a" if on else "aab6ee", 1.5)
        rect(f, K.pt(xm, 0, z)[0] - 3, K.pt(0, h0 + hh, z)[1], 6, hh * p, WHITE); rect(f, K.pt(xm - wd / 2, 0, z)[0], K.pt(0, h0 + hh / 2, z)[1] - 3, wd * p, 6, WHITE)
        for s in (-1, 1):
            K.quad(f, xm + s * (wd / 2 + .3) - .17, xm + s * (wd / 2 + .3) + .17, h0 - .05, h0 + hh + .05, z - .05, roof, 1.5)
        K.box3(f, xm - wd / 2 - .1, xm + wd / 2 + .1, z - .3, z - .05, h0 - .32, h0 - .1, "b9804e")
        for k in range(6):
            q = K.pt(xm - wd / 2 + k * wd / 5, h0 - .06, z - .2); oval(f, q[0], q[1], .1 * p, .09 * p, (ROSE, WHITE, "f7d77a")[k % 3], 1.2)
        u, v = K.pt(xm, h0 + hh / 2, z)
        if on and min(math.hypot(u - 530, v - 530), math.hypot(u - 1965, v - 500)) > 175:      # no glow through the tree crowns
            L.light("mid" if f is c else "far", *K.pt(xm, h0 + hh / 2, z), 1.5 * p, "ffcf8a", .4)
    for xm in (xc - wm * .3, xc + wm * .3):
        win(xm, 1.15, 1.35, 1.25); win(xm, 3.55, 1.25, 1.2)
    if not hero:
        K.quad(f, xc - .5, xc + .5, 0, 2.15, z - .04, WHITE, 1.8); K.quad(f, xc - .42, xc + .42, 0, 2.05, z - .05, roof, 1.6)
        return
    win(xc, 3.55, 1.0, 1.2)
    xd, wd, hd = HS_D
    K.quad(f, xd - wd / 2 - .14, xd + wd / 2 + .14, .3, .44 + hd, z - .04, WHITE, 2); K.quad(f, xd - wd / 2, xd + wd / 2, .3, .3 + hd, z - .05, VIO, 2)
    K.quad(f, xd - .36, xd + .36, .45, 1.15, z - .055, dk(VIO, .12), 1.4); K.quad(f, xd - .3, xd + .3, 1.55, 2.2, z - .055, "ffd98a" if lit else "cfd6ff", 1.5)
    q = K.pt(xd + .4, 1.3, z - .06); oval(f, q[0], q[1], 6, 6, GOLD, 1.3); q = K.pt(xd, 1.36, z - .06); R.star(f, q[0], q[1], .1 * p, GOLD, 1.2)
    K.box3(f, xd - 1.3, xd + 1.3, z - 1.1, z, .15, .3, "d9cfe0"); K.box3(f, xd - 1.0, xd + 1.0, z - 1.45, z - 1.1, 0, .15, "d9cfe0")
    for s in (-1, 1):
        K.box3(f, xd + s * 1.15 - .07, xd + s * 1.15 + .07, z - 1.05, z - .91, .3, 2.7, WHITE)
    K.box3(f, xd - 1.45, xd + 1.45, z - 1.25, z, 2.7, 2.86, WHITE)
    poly(f, [K.pt(xd - 1.6, 2.84, z - 1.25), K.pt(xd + 1.6, 2.84, z - 1.25), K.pt(xd, 3.5, z - 1.25)], roof, 2)
    q = K.pt(xd - .85, 2.1, z - .06); S.box(f, q[0] - 9, q[1] - 16, 18, 32, "ffe9b0", 4, 1.4)
    if lit:
        L.light("mid", q[0], q[1], 170, "ffd890", .6)
    q = K.pt(xd + .86, 1.75, z - .06); S.box(f, q[0] - 20, q[1] - 14, 40, 28, NAVY, 3, 1.3); R.fit(f, "12", q[0], q[1] + 9, 30, 24, "fff2cc")


register("home_street", HS, dict(door=(.4, 9.2), path=(.4, 8.4), ben=(.3, 6.5), rosie=(-3.2, 6.6), walk_l=(-5.2, 6.5), walk_r=(5.0, 6.5), road=(0, 4.2), exit_l=(-9, 6.5), exit_r=(9, 6.5), front=(1.6, 3.4)),
         [box_floor(12, 5.75, 7.25), box_floor(12, 1.2, 5.4), [(-.3, 9.5), (1.1, 9.5), (1.1, 7.2), (-.3, 7.2)]],
         [("mailbox", 1.55, 1.95, 7.0, 7.3), ("lamp", -4.45, -4.15, 5.85, 6.15), ("bin", 4.95, 5.45, 7.1, 7.6), ("hydrant", -2.8, -2.4, 5.9, 6.3), ("bike", 2.6, 4.5, 7.2, 7.5)],
         doors={},
         porch=dict(x=HS.P2(.4, .3, 10.4)[0], y=HS.P2(.4, .3, 10.4)[1], hs=round(1.71 * HS.pz(10.4))), rects=dict(front_door=HS.rect(-.125, .925, .3, 2.45, HS_Z - .05)), z_main=6.5,
         note="Front door sits on a .3 m porch: porch = feet spot in front of it (x, y, hs). Ben runs porch -> path -> ben -> exit. Rosie walks home on the pavement (walk_l -> ben).")

# ================================================================== FLASHBACK BEDROOM
FB = Cam(570, 1.55, 1080)
FB_Z, FB_HW = 4.9, 3.6
FB_BED = (.75, 3.75)


@stage("flashback")
def _flashback(L, o):
    """Little Rosie's bedroom ten years ago: warm light, star quilt, toys, soft cream edges."""
    L.interior = True
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    zw = FB_Z
    with FB.on():
        K.room(L, zw, FB_HW * 2, 2.6, "ffe3b8", "f8d3a4", ("dcae78", "c4925c"), "wood", .5, "fff4dc", None, (0, 0), "fffaf0", wains=(.8, "ffd2c0"))
        K.quad(f, -FB_HW, FB_HW, .8, .87, zw - .01, WHITE, 1.5); K.quad(f, -FB_HW, FB_HW, 0, .13, zw - .01, WHITE, 1.5)
        ceiling(L, zw, FB_HW, 2.6, 1.3)
        q = K.pz(zw)
        for k in range(13):                                                  # star wallpaper
            for j in range(4):
                x, y = K.pt(-3.4 + k * .55 + (j % 2) * .27, 1.1 + j * .38, zw - .005); R.star(f, x, y, .045 * q, "fff2d0", 0.1)
        K.quad(f, -2.55, -1.15, 1.0, 2.1, zw - .02, WHITE, 2)
        x0, y0 = K.pt(-2.47, 2.02, zw - .03); x1, y1 = K.pt(-1.23, 1.08, zw - .03)
        f.save(); f.rectangle(x0, y0, x1 - x0, y1 - y0); f.clip(); grad(f, x0, y0, x1 - x0, y1 - y0, "ffc46a", "ffefc4"); oval(f, x1 - 80, y0 + 90, 44, 44, "fffbe4", 1, out=False)
        for k in range(6):
            oval(f, x0 + k * 60, y1 + 6, 48, 34, "d9b86a", 1, out=False)
        f.restore(); rect(f, (x0 + x1) / 2 - 4, y0, 8, y1 - y0, WHITE); rect(f, x0, (y0 + y1) / 2 - 4, x1 - x0, 8, WHITE)
        curtains(c, -1.85, 2.12, .85, 1.4, zw - .05, "f4a08a")
        for k, cc in enumerate((ROSE, MINT, GOLD, "c7b2e0")):                       # child drawings
            xm = -.55 + k * .5
            K.quad(f, xm - .19, xm + .19, 1.45 + (k % 2) * .1, 1.9 + (k % 2) * .1, zw - .02, "fffdf4", 1.4); x, y = K.pt(xm, 1.68 + (k % 2) * .1, zw - .03)
            [oval, R.star, oval, R.star][k](f, x, y, *(((.09 * q,) * 2 + (cc, 1.4)) if k % 2 == 0 else (.11 * q, cc, 1.4)))
        K.pennants(f, -.9, 3.3, zw - .02, 2.45, (ROSE, "f7d77a", MINT, "c7b2e0", "ef8a6b"), .22, None, .2)
        # wardrobe-free right side: toy shelf, night lamp
        K.box3(c, 2.55, 3.5, zw - .45, zw - .04, 0, 1.1, WHITE)
        for hh in (.12, .62):
            K.quad(c, 2.62, 3.43, hh, hh + .4, zw - .46, "f6d9b0", 1.4)
        for k, cc in enumerate((CRIM, GOLD, MINT, "c7b2e0", ROSE, "ef8a6b")):
            x, y = K.pt(2.74 + (k % 3) * .27, .12 + .5 * (k // 3), zw - .47)
            if k % 2: oval(c, x, y - .11 * q, .11 * q, .11 * q, cc, 1.5)
            else: S.box(c, x - .1 * q, y - .2 * q, .2 * q, .2 * q, cc, 4, 1.5)
        x, y = K.pt(3.0, 1.1, zw - .25); oval(c, x, y - .13 * q, .13 * q, .13 * q, "fff2b8", 1.6); R.star(c, x, y - .13 * q, .08 * q, GOLD, 1)
        K.rug(c, -.9, 3.0, 2.8, 1.3, "f4a08a", "ffc9a8", oval_=True)
        bx, bz = FB_BED
        K.bed(c, bx, bz, 1.9, 1.0, WHITE, "fff8ec", "f7c84a", "ffffff", "right")
        p = K.pz(bz - .5)
        for k in range(5):
            x, y = K.pt(bx - .75 + k * .27, .24 + .03 * (k % 2), bz - .52); R.star(c, x, y, .055 * p, WHITE, 1)
        x, y = K.pt(-1.75, 0, 4.4); r = K.pz(4.4)                                 # crayon box on the floor
        K.box3(c, -3.3, -2.7, 4.1, 4.6, 0, .42, "ef8a6b"); x, y = K.pt(-3.0, .21, 4.09); R.star(c, x, y, .12 * r, WHITE, 1.4)
        for k, (xm, z, cc) in enumerate(((-2.4, 3.5, CRIM), (-2.13, 3.5, GOLD), (-2.27, 3.5, MINT))):     # blocks
            h0 = .2 if k == 2 else 0
            K.box3(c, xm - .1, xm + .1, z - .1, z + .1, h0, h0 + .2, cc)
            x, y = K.pt(xm, h0 + .1, z - .11); R.fit(c, "ABC"[k], x, y + 13, 40, 40, WHITE)
        K.ball(c, -2.7, 2.75, .13, ROSE)
        x, y = K.pt(.3, 0, 2.7); r = K.pz(2.7)
        for k, cc in enumerate(("5aa05e", CRIM, GOLD, VIO)):
            line(c, ((x + k * 44, y - 8 + (k % 2) * 14), (x + 56 + k * 44, y - 18 + (k * 7) % 20)), cc, 13); line(c, ((x + 56 + k * 44, y - 18 + (k * 7) % 20), (x + 68 + k * 44, y - 20 + (k * 7) % 20)), dk(cc, .2), 7)
        L.light("mid", *K.pt(-1.4, 0, 3.2), 700, "ffe2a0", .5); L.light("far", x0 + 150, y0 + 120, 900, "ffe9b0", .35)
    for k, (x, y, r) in enumerate(((W / 2, H / 2, 0),)):                       # soft memory edges
        g = cairo.RadialGradient(W / 2, H / 2, 640, W / 2, H / 2, 1430)
        g.add_color_stop_rgba(0, 1, .95, .82, 0); g.add_color_stop_rgba(.55, 1, .94, .8, .35); g.add_color_stop_rgba(1, 1, .95, .84, 1)
        n.rectangle(0, 0, W, H); n.set_source(g); n.fill()


register("flashback", FB, dict(ben=(-1.9, 3.1), ben_hug=(-.35, 3.15), rosie_fall=(-.1, 3.05), ben_sit=(-.9, 2.9), rosie_sit=(-.2, 2.9), door=(-3.1, 3.2)),
         [box_floor(3.4, 1.2, 4.6)], [("bed", -.2, 1.7, 3.25, 4.25), ("shelf", 2.55, 3.5, 4.45, 4.9), ("blocks", -2.5, -2.03, 3.4, 3.6), ("chest", -3.3, -2.7, 4.1, 4.6)],
         seats=dict(bed_edge=(.3, 3.4, "front", .34)), props=dict(crayon=FB.P2(.35, .02, 2.7), pillow=FB.P2(1.4, .42, 3.8)),
         air=dict(rosie=FB.P2(.6, 1.35, 3.75), rosie_ppm=round(FB.pz(3.75), 1)), kids=dict(ben7=1.2, rosie4=1.02), z_main=3.1,
         note="Kids: Ben 1.20 m, Rosie 1.02 m (kids = heights in m; px = m x ppm). air.rosie = floating spot over the bed. The cream edge is the near layer, over everybody.")
