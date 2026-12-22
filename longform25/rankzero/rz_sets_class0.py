"""rankzero Class Zero laundry (rzA): cape_room (inside) and cape_door (corridor side, +switch = SAFETY SWITCH). See rz_core."""
import math
import random

import rz_core as R
from rz_core import (K, S, I, Cam, WHITE, GOLD, GOLD2, VIO, VIO2, LAV, LAV2, NAVY, CRIM, ROSE, MINT, TABLE_M, box_floor, register, stage,
                     rect, poly, oval, line, grad, lt, dk, fin)

NAMES = ["cape_room", "cape_room+withrack+withcart+withcapes+withajar", "cape_door", "cape_door+switch"]
LAYERS = dict(cape_room=dict(rack="rail full of hanging capes, depth-sorted at its floor line: people with z > 4.0 hide behind it (off)",
                             cart="laundry cart heaped with capes, movable (off)", capes="folded capes on the wall shelves and table (off)",
                             ajar="door standing ajar: lit corridor slit + leaf (off; the base door is closed)"), cape_door={})
CR = Cam(570, 2.05, 1080)
CR_Z, CR_HW, CR_C = 6.6, 4.7, 3.3
CR_DOOR = (3.35, 1.0, 2.1)
CAPES = (CRIM, GOLD, ROSE, VIO, MINT, "ef8a6b", "c7b2e0", "7a4a9a", "f7d77a")
RACK = (.55, 3.9, 2.0)                                                   # x, z, width


def washer(c, xm, z, k):
    """Frontal washing machine .8 x .95 m with a round glass door."""
    K.box3(c, xm - .4, xm + .4, z, z + .62, .03, .95, WHITE, top="ece6f4")
    p = K.pz(z)
    K.quad(c, xm - .36, xm + .36, .8, .92, z - .01, "e2daf0", 1.3)
    x, y = K.pt(xm + .24, .86, z - .02); oval(c, x, y, .038 * p, .038 * p, GOLD, 1.3)
    K.quad(c, xm - .32, xm - .08, .83, .89, z - .02, NAVY, 1)
    for j in range(3):
        x, y = K.pt(xm + .0 + j * .06, .86, z - .02); oval(c, x, y, .014 * p, .014 * p, (MINT, GOLD, CRIM)[j], .8)
    x, y = K.pt(xm, .43, z - .02)
    oval(c, x, y, .29 * p, .29 * p, "cdc4de", 2); oval(c, x, y, .23 * p, .23 * p, "7c78b8", 1.8)
    c.new_path(); c.arc(x, y, .22 * p, .15, math.pi - .15); c.close_path(); c.set_source_rgb(*I.C(("b9c4f4", "d8ccf4")[k % 2])); c.fill()
    for q in range(5):
        oval(c, x + (-.12 + q * .06) * p, y + (.03 + .02 * (q % 2)) * p, .035 * p, .035 * p, "ffffff", 1, .9, out=False)
    line(c, ((x - .13 * p, y - .1 * p), (x - .02 * p, y - .17 * p)), "ffffff", .03 * p, .6)


def hang_cape(c, x, y, w, h, col, k):
    """One cape on a hanger: collar, folds, scalloped hem (px)."""
    line(c, ((x, y - h * .06), (x, y)), "8a80b0", max(2, w * .05))
    n = 4
    pts = [(x - w * .2, y), (x + w * .2, y), (x + w * .5, y + h * .12)]
    pts += [(x + w * .5 - w * q / n, y + h * (1 if q % 2 == 0 else .965)) for q in range(n + 1)]
    pts += [(x - w * .5, y + h * .12)]
    poly(c, pts, col, 2)
    for q in (-.22, .02, .26):
        line(c, ((x + w * q * .6, y + h * .14), (x + w * q * 1.3, y + h * .93)), dk(col, .18), max(2, w * .05), .8)
    poly(c, [(x - w * .2, y), (x + w * .2, y), (x + w * .13, y + h * .07), (x - w * .13, y + h * .07)], GOLD if col != GOLD else VIO, 1.5)
    if k % 3 == 0:
        R.star(c, x, y + h * .38, w * .19, GOLD if col not in (GOLD, "f7d77a") else VIO, 1.4)


def cape_stack(c, xm, h0, z, k, n=4, w=.46):
    p = K.pz(z)
    x, y = K.pt(xm, h0, z)
    for j in range(n):
        cc = CAPES[(k * 3 + j) % len(CAPES)]
        S.box(c, x - (w / 2 - (j % 2) * .02) * p, y - (j + 1) * .075 * p, (w - (j % 2) * .04) * p, .075 * p, cc, .03 * p, 1.4)
        line(c, ((x - w * .4 * p, y - (j + .5) * .075 * p), (x + w * .25 * p, y - (j + .5) * .075 * p)), dk(cc, .2), 1.3)


@stage("cape_room")
def _cape_room(L, o):
    """Class Zero laundry: washers, shelves, ironing table, sinks, pipes, door to the corridor. Every cape is a layer."""
    tod = o["tod"]
    L.interior = True
    f, c = L.ctx["far"], L.ctx["mid"]
    zw = CR_Z
    xd, wd, hd = CR_DOOR
    with CR.on():
        R.hall_room(L, zw, CR_HW * 2, CR_C, "fbf1ec", "f1e2e2", ("e6dcec", "cdbfdd"), "tile", .5, (1.25, "ecd8e0"), False, None, (0, 0), "f4eaf0")
        sk = L.ctx["sky"]
        for xm, z in ((-2.6, 3.45), (.8, 3.45)):                               # ceiling lamps
            K.hquad(sk, xm - .6, xm + .6, z - .1, z + .25, CR_C - .01, "fffbe8", 1.6)
        for hh, zz, cc in ((3.1, 5.6, "c9b8d8"), (3.0, 4.2, GOLD), (3.12, 2.8, "c9b8d8")):       # pipes across the ceiling
            a, b = K.pt(-CR_HW, hh, zz), K.pt(CR_HW, hh, zz)
            line(sk, (a, b), dk(cc, .3), .13 * K.pz(zz)); line(sk, (a, b), cc, .105 * K.pz(zz)); line(sk, ((a[0], a[1] - .02 * K.pz(zz)), (b[0], b[1] - .02 * K.pz(zz))), lt(cc, .5), .02 * K.pz(zz))
        R.side_arch(L, -CR_HW, 2.6, 3.7, 1.35, 2.75, tod, "sky", 41)
        R.side_arch(L, -CR_HW, 4.5, 5.6, 1.35, 2.75, tod, "tower", 43)
        R.plate(f, -1.75, 2.72, zw - .02, 3.5, .4, "CLASS ZERO LAUNDRY", VIO2)
        for hh in (1.5, 2.12):                                              # wall shelves over the washers
            K.quad(f, -4.35, .75, hh - .05, hh, zw - .3, GOLD, 1.5)
            for xm in (-4.2, -2.6, -1.0, .6):
                line(f, (K.pt(xm, hh - .05, zw - .28), K.pt(xm, hh - .2, zw - .02)), GOLD2, 5)
        p = K.pz(zw - .3)
        for k, (xm, hh) in enumerate(((-4.1, 1.5), (-3.83, 1.5), (.1, 1.5), (.42, 1.5), (-4.05, 2.12), (.35, 2.12))):   # soap boxes, bottles
            x, y = K.pt(xm, hh, zw - .3)
            if k % 2:
                S.box(f, x - .09 * p, y - .27 * p, .18 * p, .27 * p, (MINT, ROSE, GOLD)[k // 2], 5, 1.6); S.box(f, x - .045 * p, y - .34 * p, .09 * p, .08 * p, WHITE, 3, 1.3)
            else:
                S.box(f, x - .13 * p, y - .33 * p, .26 * p, .33 * p, (CRIM, VIO, MINT)[k // 2], 3, 1.6); R.star(f, x, y - .17 * p, .075 * p, WHITE, 1)
        for k in range(5):
            washer(c, -3.95 + k * .88, zw - .7, k)
            a, b = K.pt(-3.95 + k * .88 + .3, 1.0, zw - .05), K.pt(-3.95 + k * .88 + .3, 1.28, zw - .05)
            line(f, (a, b), "b9aecb", 6)
        K.quad(f, -4.4, .1, 1.27, 1.33, zw - .04, "b9aecb", 1.3)
        # sink with tap between washers and door
        K.box3(c, .72, 1.75, zw - .62, zw - .02, 0, .86, "e9dff2"); K.quad(c, .78, 1.22, .08, .76, zw - .63, LAV2, 1.4); K.quad(c, 1.26, 1.7, .08, .76, zw - .63, LAV2, 1.4)
        K.box3(c, .68, 1.79, zw - .66, zw - .02, .86, .93, WHITE); K.hquad(c, .9, 1.55, zw - .5, zw - .15, .935, "b9aecb", 1.4)
        x, y = K.pt(1.22, .94, zw - .1)
        line(c, ((x, y), (x, y - 50), (x - 24, y - 56), (x - 25, y - 40)), "a79ec2", 8)
        # notice board + rules
        K.quad(f, 1.02, 2.5, 1.5, 2.5, zw - .01, GOLD2, 1.8); K.quad(f, 1.07, 2.45, 1.55, 2.45, zw - .02, "e8cfa6", 1.2)
        q = K.pz(zw)
        for (a, b, w_, h_, cc) in ((1.15, 2.38, .5, .74, WHITE), (1.74, 2.36, .6, .3, "fff1b8"), (1.76, 1.98, .28, .34, "f6d4e0"), (2.1, 1.99, .27, .36, "d9e8d2")):
            x, y = K.pt(a, b, zw - .03)
            S.box(f, x, y, w_ * q, h_ * q, cc, 2, 1.2); oval(f, x + w_ * q / 2, y + 5, 5, 5, CRIM, 1)
        x, y = K.pt(1.4, 2.13, zw - .03); R.fit(f, "WASH", x, y, 66, 20, NAVY); R.fit(f, "DRY", x, y + 30, 60, 20, NAVY); R.fit(f, "FOLD", x, y + 60, 60, 20, NAVY)
        x, y = K.pt(2.04, 2.13, zw - .03); R.fit(f, "NO POWERS", x, y + 4, 84, 18, CRIM)
        # door (closed) with sign
        R.swing_door(f, xd, zw - .01, wd, hd, "8a6fc4", True)
        R.plate(f, xd, hd + .2, zw - .02, 1.15, .28, "EXIT")
        K.clock(f, 4.3, 2.55, zw - .01, .2, GOLD)
        aj = L.layer("ajar", under=True, off=True)
        door_ajar(aj, xd, zw - .02, wd, hd)
        K.rug(c, 3.35, 5.95, 1.1, .45, VIO, "7a66c4")
        # folding table right, ironing board, baskets, stool
        for xm in (3.02, 4.42):
            for z in (4.36, 4.94):
                K.leg(c, xm, z, TABLE_M - .03, .05, "a79ec2")
        for xm, cc in ((3.35, MINT), (4.05, ROSE)):
            K.box3(c, xm - .26, xm + .26, 4.45, 4.85, .02, .36, cc)
            for j in range(4):
                line(c, (K.pt(xm - .2 + j * .13, .08, 4.44), K.pt(xm - .2 + j * .13, .3, 4.44)), dk(cc, .2), 4)
        K.box3(c, 2.95, 4.5, 4.3, 5.0, TABLE_M - .03, TABLE_M + .03, WHITE)
        x, y = K.pt(4.2, TABLE_M + .03, 4.6)                                   # flat iron
        t = K.pz(4.6)
        poly(c, [(x - .16 * t, y), (x + .14 * t, y), (x + .14 * t, y - .09 * t), (x - .02 * t, y - .09 * t)], VIO, 1.6); line(c, ((x, y - .09 * t), (x + .02 * t, y - .15 * t), (x + .13 * t, y - .15 * t), (x + .13 * t, y - .09 * t)), NAVY, 6)
        K.stool(c, 2.55, 5.2, .5, VIO, "8a80a8")
        K.box3(c, -4.55, -3.75, 3.5, 4.2, 0, .5, "e6c9a0"); K.quad(c, -4.45, -3.85, .1, .4, 3.49, "f2dcb8", 1.4)   # soap crates left
        x, y = K.pt(-4.15, .25, 3.48); R.fit(c, "SOAP", x, y + 12, .5 * K.pz(3.5), .16 * K.pz(3.5), "9a6a3a")
        K.box3(c, -4.5, -3.95, 3.6, 4.1, .5, .9, "dfbd92")
        if tod != "day":
            for xm in (-2.6, .8):
                L.light("mid", *K.pt(xm, 0, 4.4), 520, "ffe2a0", .25)
        # ---- layers with capes
        cl = L.layer("capes", off=True)
        for k, (xm, hh) in enumerate(((-3.3, 1.5), (-2.72, 1.5), (-2.05, 1.5), (-1.45, 1.5), (-.75, 1.5), (-3.45, 2.12), (-2.85, 2.12), (-2.1, 2.12), (-1.5, 2.12), (-.8, 2.12), (-.25, 2.12))):
            cape_stack(cl, xm, hh, zw - .3, k, 3 + k % 2, .44)
        for k, xm in enumerate((3.25, 3.75)):
            cape_stack(cl, xm, TABLE_M + .03, 4.6, k + 4, 4 + k)
        rx, rz, rw = RACK
        rk = L.layer("rack", off=True)
        R.LAYER_Z.setdefault("cape_room", {}).update(rack=CR.fl(rz), cart=CR.fl(3.55))
        pr = K.pz(rz)
        for s in (-1, 1):
            x, y = K.pt(rx + s * rw / 2, 0, rz)
            line(rk, ((x, y - .05 * pr), (x, y - 1.72 * pr)), "a79ec2", .05 * pr)
            line(rk, ((x - .2 * pr, y - .06 * pr), (x + .2 * pr, y - .06 * pr)), "8a80b0", .05 * pr)
            for e in (-1, 1):
                oval(rk, x + e * .18 * pr, y - .02 * pr, .035 * pr, .035 * pr, "2a2a34", 1.3)
        a, b = K.pt(rx - rw / 2 - .05, 1.72, rz), K.pt(rx + rw / 2 + .05, 1.72, rz)
        line(rk, (a, b), "8a80b0", .055 * pr); line(rk, (a, b), "cfc6e4", .03 * pr)
        for k in range(10):
            x, y = K.pt(rx - rw / 2 + .15 + k * .189, 1.62, rz)
            hang_cape(rk, x, y, .3 * pr, (1.32 + (k % 3) * .05) * pr, CAPES[(k * 2 + 1) % len(CAPES)], k)
        ct = L.layer("cart", off=True)
        cart(ct, -1.7, 3.6)


def door_ajar(c, xm, z, wd, hd):
    """The door opened inwards by about a third: lit corridor in the opening, leaf in perspective, hinge on the right."""
    K.quad(c, xm - wd / 2, xm + wd / 2, 0, hd, z, "d9d0ec", 1.8)
    K.quad(c, xm - wd / 2, xm + wd / 2, 0, .1, z - .001, "a99fc6", 0, out=False)
    K.quad(c, xm - wd / 2, xm + wd / 2, .1, 1.0, z - .001, LAV, 0, out=False); K.quad(c, xm - wd / 2, xm + wd / 2, 1.0, 1.06, z - .002, GOLD, 0, out=False)
    K.quad(c, xm - wd / 2 + .06, xm - wd / 2 + .24, .1, 1.75, z - .003, "7a66c4", 1.2)       # lockers across the corridor
    th = math.radians(38)
    x0, x1 = xm + wd / 2, xm + wd / 2 - wd * math.cos(th)
    z1 = z - wd * math.sin(th)
    pts = [K.pt(x0, 0, z), K.pt(x1, 0, z1), K.pt(x1, hd, z1), K.pt(x0, hd, z)]
    poly(c, pts, "8a6fc4", 2.2)

    def lp(u, h_):
        return K.pt(x0 + (x1 - x0) * u, h_, z + (z1 - z) * u)
    poly(c, [lp(.15, .16), lp(.85, .16), lp(.85, .86), lp(.15, .86)], dk("8a6fc4", .1), 1.5)
    poly(c, [lp(.18, 1.15), lp(.82, 1.15), lp(.82, hd - .2), lp(.18, hd - .2)], "cfd6ff", 1.6)
    x, y = lp(.92, 1.0)
    oval(c, x, y, 7, 8, GOLD, 1.5)


def cart(c, xm, z):
    """Canvas laundry cart 1.1 m with a heap of capes, .3 m depth-sorted base."""
    p = K.pz(z)
    x, y = K.pt(xm, 0, z)
    S.shadow(c, x, y, .62 * p, .25)
    top = y - .82 * p
    rng = random.Random(6)
    for k in range(13):
        a = math.pi * (k + .5) / 13
        cx, cy = x + math.cos(a) * .42 * p, top - math.sin(a) * .2 * p * (1 + .3 * (k % 2))
        cc = CAPES[(k * 2) % len(CAPES)]
        S.box(c, cx - .17 * p, cy - .1 * p, .34 * p, .26 * p, cc, .1 * p, 1.8)
        line(c, ((cx - .1 * p, cy + .02 * p), (cx + .09 * p, cy - .03 * p)), dk(cc, .2), 3)
    for k in range(6):
        cx, cc = x + (-.38 + k * .15) * p, CAPES[(k * 3 + 1) % len(CAPES)]
        S.box(c, cx - .12 * p, top - .13 * p, .27 * p, .24 * p, cc, .09 * p, 1.8)
        line(c, ((cx - .06 * p, top - .04 * p), (cx + .08 * p, top - .07 * p)), dk(cc, .2), 3)
    poly(c, [(x - .56 * p, top), (x + .56 * p, top), (x + .47 * p, y - .16 * p), (x - .47 * p, y - .16 * p)], "f1e6d2", 2.4)
    poly(c, [(x + .3 * p, top), (x + .56 * p, top), (x + .47 * p, y - .16 * p), (x + .26 * p, y - .16 * p)], "ddcdb2", 0, .8, out=False)
    S.box(c, x - .6 * p, top - .04 * p, 1.2 * p, .07 * p, VIO, .03 * p, 1.8)
    R.star(c, x - .02 * p, y - .46 * p, .14 * p, VIO, 1.6)
    S.box(c, x - .5 * p, y - .17 * p, 1.0 * p, .05 * p, "8a80b0", 3, 1.4)
    for s in (-1, 1):
        line(c, ((x + s * .4 * p, y - .13 * p), (x + s * .4 * p, y - .07 * p)), "6a6090", .04 * p); oval(c, x + s * .4 * p, y - .055 * p, .055 * p, .055 * p, "2a2a34", 1.4)


register("cape_room", CR, dict(ben=(-1.0, 4.6), hide=(.35, 4.5), blaze=(1.9, 3.3), june=(-2.6, 4.6), center=(-.3, 3.6), front=(-.4, 2.9), door=(3.2, 5.7), omar=(1.9, 4.9), sink=(1.2, 5.6), table=(2.6, 4.6)),
         [box_floor(4.4, 1.3, 5.85)],
         [("table", 2.95, 4.5, 4.3, 5.0), ("crates", -4.55, -3.75, 3.5, 4.2), ("stool", 2.38, 2.72, 5.03, 5.37)],
         seats=dict(stool=(2.55, 5.2, "front", .5)), doors=dict(corridor=CR.door(CR_DOOR[0], CR_Z, CR_DOOR[1], CR_DOOR[2])),
         tops=dict(table=CR.top(2.95, 4.5, TABLE_M + .03, 4.3)),
         rects=dict(door=CR.rect(2.85, 3.85, 0, 2.1, CR_Z - .02), slit=CR.rect(2.85, 3.12, 0, 2.1, CR_Z - .02), rack=CR.rect(RACK[0] - 1, RACK[0] + 1, .25, 1.62, RACK[1])),
         props=dict(cart_handle=CR.P2(-1.1, .82, 3.6), rack_rail=CR.P2(RACK[0], 1.72, RACK[1]), fold=CR.P2(3.75, TABLE_M + .4, 4.6)), z_main=4.6, variants=[],
         note="hide = behind the rack layer (paint the cast through RS.paint so the capes cover the body). rack at z 3.9, cart at x -1.7 z 3.6 (cart/rack are blocks only "
              "when switched on). slit = what is visible through the ajar door: clip a passer-by to it (their feet on the corridor floor behind z 6.6).")

# ================================================================== CORRIDOR SIDE OF THE DOOR
CD = Cam(610, 1.75, 1330)
CD_Z = 5.0


@stage("cape_door")
def _cape_door(L, o):
    """The laundry door from the corridor: CLASS ZERO plate; +switch = SAFETY SWITCH sign and a painted red button."""
    tod, sw = o["tod"], o["variant"] == "switch"
    L.interior = True
    f, c = L.ctx["far"], L.ctx["mid"]
    zw = CD_Z
    with CD.on():
        R.hall_room(L, zw, 24, 3.6, "f7f3fb", "ebe4f5", ("efe9f6", "d9cfea"), "tile", .6, (1.0, LAV), True, None)
        q = K.pz(zw)
        R.swing_door(f, 0, zw - .01, 1.25, 2.15, "8a6fc4", not sw)
        if sw:
            K.quad(f, -.51, .51, 1.0, 2.0, zw - .03, "8a6fc4", 0, out=False)
            K.quad(f, -.44, .44, .14, 2.02, zw - .03, "9a80d0", 1.8)
            x, y = K.pt(0, 1.18, zw - .04)
            rng = random.Random(4)                                         # hand-painted red button
            oval(f, x, y, .37 * q, .37 * q, "f7d14a", 2.4); oval(f, x, y, .3 * q, .3 * q, WHITE, 2)
            oval(f, x, y + .015 * q, .245 * q, .245 * q, "9c2320", 2.2); oval(f, x, y - .015 * q, .235 * q, .23 * q, "e8322c", 2.2)
            f.new_path(); f.arc(x, y - .02 * q, .175 * q, math.pi * 1.1, math.pi * 1.55); f.set_source_rgba(1, 1, 1, .75); f.set_line_width(.035 * q); f.stroke()
            for k in range(3):
                dx = (-.13 + k * .15) * q
                line(f, ((x + dx, y + .36 * q), (x + dx, y + (.42 + .05 * (k % 2)) * q)), "f7d14a", .03 * q)
            R.plate(f, 0, 2.31, zw - .03, 1.95, .44, "SAFETY SWITCH", CRIM, "ffffff", k=.62)
        else:
            R.plate(f, 0, 2.31, zw - .03, 1.75, .4, "CLASS ZERO", NAVY)
            R.plate(f, 0, 1.0, zw - .03, .78, .2, "LAUNDRY", "f3f0fa", VIO2)
        # neighbours: lockers left, laundry chute + poster + bench right
        R.lockers(f, -3.95, 5, zw, .48, 2.0)
        R.screen(f, -2.5, 2.35, zw - .02, 1.6, .75)
        K.quad(f, 1.5, 2.12, .78, 1.5, zw - .02, "c9bfe0", 1.8); K.quad(f, 1.56, 2.06, .85, 1.43, zw - .04, "afa4cc", 1.6)
        K.quad(f, 1.7, 1.92, 1.3, 1.36, zw - .05, GOLD, 1.3); R.plate(f, 1.81, 1.58, zw - .03, .68, .2, "CAPES IN", VIO2)
        R.poster_art(f, 2.76, 1.3, zw - .01, .95, 1.4, "SAY THANKS" if sw else "CLEAN CAPE", "TO CLASS ZERO" if sw else "CLEAR MIND", ROSE if sw else VIO, "star")
        K.quad(f, 3.42, 4.3, 1.45, 2.5, zw - .02, GOLD2, 1.8); K.quad(f, 3.47, 4.25, 1.5, 2.45, zw - .03, "e8cfa6", 1.2)
        for k, (a, b, w_, h_, cc) in enumerate(((3.52, 2.38, .3, .38, WHITE), (3.83, 2.37, .34, .26, "fff1b8"), (3.52, 1.9, .34, .3, "f6d4e0"), (3.9, 2.02, .27, .4, "d9e8d2"))):
            x, y = K.pt(a, b, zw - .04)
            S.box(f, x, y, w_ * q, h_ * q, cc, 2, 1.2); oval(f, x + w_ * q / 2, y + 6, 6, 6, CRIM, 1)
            for j in range(3):
                line(f, ((x + 12, y + 24 + j * 14), (x + w_ * q - 14 - 8 * j, y + 24 + j * 14)), "b6a9c8", 3)
        for xm in (-1.27, 1.27):
            K.quad(f, xm - .13, xm + .13, 0, 3.36, zw - .015, WHITE, 1.5); K.quad(f, xm - .18, xm + .18, 3.12, 3.28, zw - .02, GOLD, 1.2); K.quad(f, xm - .18, xm + .18, 0, .3, zw - .02, LAV2, 1.2)
        K.hquad(c, -12, 12, 2.95, 4.0, .004, VIO, 1.5)
        for zz in (3.05, 3.9):
            K.hquad(c, -12, 12, zz - .03, zz + .03, .005, GOLD, 0, out=False)
        K.hquad(c, -.7, .7, 4.35, 4.85, .006, "4a3a8e", 1.5); x, y = K.pt(0, .008, 4.6); R.fit(c, "THANK YOU" if sw else "WIPE FEET", x, y + 12, 250, 34, "e6e0f6")
        K.bench(c, 2.75, 4.5, 1.7, VIO, GOLD2, back=False, dm=.38)
        R.planter(c, 3.95, 4.62, 1.25, 3)
        K.bin_(c, -1.75, 4.62, GOLD, .7, .38)
        if sw:                                                             # small gifts of thanks on the floor
            x, y = K.pt(1.05, 0, 4.4)
            p = K.pz(4.4)
            S.box(c, x - .1 * p, y - .17 * p, .2 * p, .17 * p, ROSE, 4, 1.8); S.box(c, x - .02 * p, y - .17 * p, .04 * p, .17 * p, WHITE, 0, 1)
            oval(c, x - .04 * p, y - .19 * p, .04 * p, .03 * p, WHITE, 1.3); oval(c, x + .04 * p, y - .19 * p, .04 * p, .03 * p, WHITE, 1.3)


for _k in ("cape_door", "cape_door+switch"):
    register(_k, CD, dict(ben=(-.2, 3.7), door=(0, 4.2), left=(-1.9, 3.6), right=(1.7, 3.5), vale=(-1.2, 3.4), front=(0, 2.9), exit_l=(-4.2, 3.4), exit_r=(4.2, 3.4)),
             [box_floor(9, 1.2, 4.75)],
             [("bench", 1.9, 3.6, 4.3, 4.7), ("planter", 3.7, 4.2, 4.4, 4.9), ("bin", -1.95, -1.55, 4.6, 5.0)],
             seats=dict(bench_l=(2.35, 4.5, "front"), bench_r=(3.15, 4.5, "front")), doors=dict(laundry=CD.door(0, CD_Z, 1.25, 2.15)),
             rects=dict(sign=CD.rect(-.97, .97, 2.31, 2.75, CD_Z - .03), door=CD.rect(-.62, .62, 0, 2.15, CD_Z - .02), screen=CD.rect(-3.3, -1.7, 2.35, 3.1, CD_Z - .02)),
             props=dict(button=CD.P2(0, 1.18, CD_Z - .04)), z_main=3.6, note="Corridor side of the laundry door. +switch = c08 (SAFETY SWITCH sign, painted red button at props.button).")
