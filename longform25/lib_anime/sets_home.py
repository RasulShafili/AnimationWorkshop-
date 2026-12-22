"""Home sets: kitchen, living_room (+tv), bedroom (+desk), front_yard (+street). World units, see la_props."""
import math
import random

import la_core as S
import la_props as K
import la_nature as N
from la_core import (W, H, VX, YV, EYE, INK, CREAM, SEAT_M, TABLE_M, COUNTER_M, BED_M, pt, pz, zy, mk, stage,
                     box, rect, poly, oval, line, grad, halo, label, shadow, lt, dk)
from la_props import quad, hquad, sidequad, box3, leg, fshadow
from sets_school import R, P2, fl, floor_poly, blockz, side_window

NAMES = ["kitchen", "kitchen:night", "kitchen+p1+c2", "kitchen:dusk+p2+empty",
         "living_room", "living_room+tv", "living_room:night+p1", "living_room+tv+p2+c2",
         "bedroom", "bedroom+desk", "bedroom:night", "bedroom+p1+c0", "bedroom+desk:dusk+p2",
         "front_yard", "front_yard+street", "front_yard:dusk+p1", "front_yard:night+street+p2"]


def wall_calendar(c, xm, hm, z, wm=.5, hh=.6, month="MAY", col="d9503f", xs=0):
    """Wall calendar (time-jump device): xs = number of red X's already drawn. Returns grid rect for shots."""
    x0, y0, x1, y1 = quad(c, xm - wm / 2, xm + wm / 2, hm, hm + hh, z, "fffdf6", 1.8)
    quad(c, xm - wm / 2, xm + wm / 2, hm + hh * .78, hm + hh, z - .002, col, 1.5)
    label(c, month, (x0 + x1) / 2, y0 + (y1 - y0) * .17, (y1 - y0) * .14, "ffffff")
    gx0, gy0 = x0 + (x1 - x0) * .08, y0 + (y1 - y0) * .28
    cw, ch = (x1 - x0) * .84 / 7, (y1 - y0) * .66 / 5
    for j in range(5):
        for i in range(7):
            c.rectangle(gx0 + i * cw, gy0 + j * ch, cw, ch)
    c.set_source_rgba(*S.I.C("c8c4bc"), 1); c.set_line_width(1); c.stroke()
    for k in range(xs):
        i, j = k % 7, k // 7
        a, b = gx0 + i * cw, gy0 + j * ch
        line(c, ((a + 2, b + 2), (a + cw - 2, b + ch - 2)), "d9503f", 2)
        line(c, ((a + cw - 2, b + 2), (a + 2, b + ch - 2)), "d9503f", 2)
    return (R(gx0), R(gy0), R(cw * 7), R(ch * 5))


def pendant(L, layer, xm, z, ceil, drop=.8, shade="f2c35a"):
    c = L.ctx[layer]
    a = pt(xm, ceil, z)
    b = pt(xm, ceil - drop, z)
    line(c, (a, b), "4a4a56", 2)
    p = pz(z)
    c.new_path(); c.arc(b[0], b[1] + .02 * p, .2 * p, math.pi, math.tau); c.close_path()
    S.fin(c, shade, 2)
    oval(c, b[0], b[1] + .02 * p, .19 * p, .04 * p, "fff6d8", 1, out=False)
    L.light(layer, b[0], b[1] + .08 * p, .7 * p, "ffd89a", .9)
    fx, fy = pt(xm, 0, z)
    L.light("mid", fx, fy - .6 * p, 1.8 * p, "ffd89a", .5)


def fruit_bowl(c, xm, hm, z):
    x, y = pt(xm, hm, z)
    p = pz(z)
    for k, (dx, col) in enumerate(((-.07, "e0402a"), (.06, "f2b733"), (0, "8fc86a"), (-.02, "e0402a"))):
        oval(c, x + dx * p, y - (.09 + (k == 3) * .05) * p, .055 * p, .05 * p, col, 1.2)
    c.new_path(); c.arc(x, y - .07 * p, .16 * p, 0, math.pi); c.close_path()
    S.fin(c, "fdfaf2", 1.5)


def mug(c, xm, hm, z, col="ef8a6b"):
    x, y = pt(xm, hm, z)
    p = pz(z)
    box(c, x - .04 * p, y - .1 * p, .08 * p, .1 * p, col, 2, 1.2)
    c.new_path(); c.arc(x + .05 * p, y - .05 * p, .025 * p, -math.pi / 2, math.pi / 2)
    c.set_source_rgb(*S.I.C(dk(col, .2))); c.set_line_width(max(2, .012 * p)); c.stroke()


# ================================================================== 5. KITCHEN
KI_PAL = [dict(wall="fbefd8", side="f3e2c4", floor=("e8d6b8", "d4bc98"), cab="f4f0e6", top="b8aa98", upper="f4f0e6",
               tile="e4f2f0", fridge="e8ecf0", table="c99a5e", chair="ef8a6b", accent="2fb3a8", ceil="fbf6ec"),
          dict(wall="e8f0e0", side="dce8d2", floor=("c8a07a", "b08860"), cab="8fb8a8", top="f4f0e6", upper="9cc4b4",
               tile="fffaf0", fridge="f4f4f0", table="e8d8b8", chair="f2b733", accent="ef8a6b", ceil="f6f8f2"),
          dict(wall="f6e6e8", side="eed8da", floor=("d8d0c8", "c0b6aa"), cab="5a6a8a", top="e8e4dc", upper="6a7a9a",
               tile="f8f0f0", fridge="dcdce4", table="a8703e", chair="2fb3a8", accent="f4a3b4", ceil="faf4f4")]
KI_ZW, KI_HW = 6.6, 3.6
KI_TABLE = (1.2, 4.7)


def _kitchen(L, o):
    """Family kitchen: counter run with sink under the window, stove + hood, upper cabinets, fridge, calendar,
    table with chairs (sitters face the camera), pendant lamp."""
    pal, tod, cl = o["pal"], o["tod"], o["clutter"]
    rng = random.Random(51)
    L.interior = True
    g = K.room(L, KI_ZW, KI_HW * 2, 2.7, pal["wall"], pal["side"], pal["floor"], "tile", .45, pal["ceil"], None)
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    zw = KI_ZW
    zc = zw - .62
    # tiled splash band
    quad(f, -3.5, 1.0, COUNTER_M, 1.55, zw, pal["tile"], 1.5)
    for k in range(1, 30):
        line(f, (pt(-3.5 + k * .15, COUNTER_M, zw), pt(-3.5 + k * .15, 1.55, zw)), dk(pal["tile"], .08), 1)
    for hh in (1.03, 1.2, 1.37):
        line(f, (pt(-3.5, hh, zw), pt(1.0, hh, zw)), dk(pal["tile"], .08), 1)
    # window over the sink
    K.window(L, "far", -2.3, -.9, 1.15, 2.15, zw, tod, "suburb", "ffffff", (2, 1), seed=3, curtains=pal["accent"])
    # upper cabinets + hood
    for a, b in ((-3.5, -2.6), (-.6, -.1), (.35, 1.0)):
        K.box3(f, a, b, zw - .35, zw, 1.6, 2.4, pal["upper"])
        quad(f, a + .04, b - .04, 1.64, 2.36, zw - .36, lt(pal["upper"], .15), 1.2)
        x_, y_ = pt(b - .1, 1.7, zw - .36)
        line(f, ((x_, y_), (x_, y_ - .12 * pz(zw))), "8a8a96", 3)
    poly(f, [pt(-.55, 1.62, zw - .5), pt(.3, 1.62, zw - .5), pt(.15, 2.0, zw - .2), pt(-.4, 2.0, zw - .2)], "c8ccd4", 2)
    quad(f, -.4, .15, 2.0, 2.7, zw - .2, "d8dce0", 2)
    # base counter run, sink, stove
    K.counter(c, -3.5, 1.0, zc, .62, COUNTER_M, pal["cab"], pal["top"])
    K.hquad(c, -1.95, -1.25, zc + .1, zc + .45, COUNTER_M + .002, "a8acb4", 1.5)
    x_, y_ = pt(-1.6, COUNTER_M, zc + .5)
    line(c, ((x_, y_), (x_, y_ - .3 * pz(zc))), "a8acb4", max(3, .03 * pz(zc)))
    line(c, ((x_, y_ - .3 * pz(zc)), (x_ + .12 * pz(zc), y_ - .26 * pz(zc))), "a8acb4", max(3, .03 * pz(zc)))
    quad(c, -.6, .15, .1, COUNTER_M - .04, zc - .005, "2a2a34", 1.5)              # oven front
    quad(c, -.5, .05, .25, .6, zc - .01, "4a4a58", 1.5)
    for k in range(4):
        x_, y_ = pt(-.48 + k * .17, .75, zc - .01)
        oval(c, x_, y_, .025 * pz(zc), .025 * pz(zc), "c8ccd4", 1)
    for dx, dz in ((-.4, .15), (-.05, .15), (-.4, .45), (-.05, .45)):
        x_, y_ = pt(dx, COUNTER_M + .002, zc + dz)
        oval(c, x_, y_, .09 * pz(zc + dz), .025 * pz(zc + dz), "2a2a34", 1.2)
    # fridge
    K.box3(c, 1.15, 2.05, zw - .72, zw - .02, 0, 1.9, pal["fridge"])
    quad(c, 1.19, 2.01, 1.22, 1.86, zw - .73, lt(pal["fridge"], .2), 1.2)
    quad(c, 1.19, 2.01, .06, 1.18, zw - .73, lt(pal["fridge"], .2), 1.2)
    for hh in (1.3, .9):
        line(c, (pt(1.27, hh, zw - .74), pt(1.27, hh + .3, zw - .74)), "8a8a96", 4)
    if not o["empty"]:
        for k in range(5):
            quad(c, 1.4 + rng.uniform(0, .45), 1.4 + rng.uniform(0, .45) + .1, 1.2 + rng.uniform(0, .5), 1.32 + rng.uniform(0, .5),
                 zw - .74, rng.choice(("ef8a6b", "f7d77a", "9cbf7a", "fffdf6")), 1)
    # calendar + clock on the right part of the wall, doorway on the right wall
    K.clock(f, 2.6, 2.25, zw, .17)
    wall_calendar(f, 2.75, 1.05, zw, .55, .65, "MAY", pal["accent"], 9)
    K.sidequad(f, KI_HW - .01, 2.6, 3.6, 0, 2.1, dk(pal["side"], .25), 2)
    K.sidequad(f, KI_HW - .02, 2.65, 3.55, 0, 2.05, dk(pal["side"], .45), 1.5)
    # counter-top dressing
    if not o["empty"]:
        fruit_bowl(c, -2.9, COUNTER_M, zc + .3)
        K.box3(c, -3.4, -3.15, zc + .25, zc + .5, COUNTER_M, COUNTER_M + .28, "c8714f")      # bread bin / jar
        mug(c, -.9, COUNTER_M, zc + .25, pal["accent"])
        x_, y_ = pt(.6, COUNTER_M, zc + .3)
        p = pz(zc)
        poly(c, [(x_ - .1 * p, y_), (x_ + .1 * p, y_), (x_ + .08 * p, y_ - .2 * p), (x_ - .08 * p, y_ - .2 * p)], "e8e8ee", 1.5)  # kettle
        c.new_path(); c.arc(x_, y_ - .2 * p, .07 * p, math.pi, math.tau); c.set_source_rgb(*S.I.C("8a8a96"))
        c.set_line_width(3); c.stroke()
        if cl >= 1:
            for k in range(3):
                K.plant3(c, -2.15 + k * .4, zw - .06, .35, k) if False else None
            for k in range(3):                                   # herbs on the window sill
                x_, y_ = pt(-2.1 + k * .4, 1.1, zw - .05)
                p = pz(zw)
                box(f, x_ - .06 * p, y_ - .1 * p, .12 * p, .1 * p, "cb805f", 2, 1)
                for j in range(4):
                    oval(f, x_ + (j - 1.5) * .03 * p, y_ - .16 * p, .035 * p, .05 * p, "7aa35c", 1)
    if cl >= 2:
        K.shelf_books(f, -3.4, -2.7, 2.45, zw, 2)
        K.frame_pic(f, 2.0, 1.95, zw, .45, .35, "family", 7)
        K.bin_(c, 2.6, zw - .5, "8a8a96", .6, .35)
    # table + chairs (two behind facing the camera, one at the right end in side view)
    tx, tz = KI_TABLE
    pendant(L, "far", tx, tz, 2.7, .85, pal["accent"])
    for dx in (-.42, .42):
        K.chair(c, tx + dx, tz + .62, pal["chair"])
    K.chair(c, tx + 1.05, tz, pal["chair"], face="left")
    fr = L.front(zy(tz - .45))
    K.table(fr, tx, tz, 1.5, .85, TABLE_M, pal["table"])
    if not o["empty"]:
        fruit_bowl(fr, tx - .3, TABLE_M, tz)
        mug(fr, tx + .35, TABLE_M, tz - .15, "fffdf6")
    if cl >= 1:
        K.rug(c, tx, tz, 2.4, 1.8, lt(pal["accent"], .5), lt(pal["accent"], .3))


def _ki_marks():
    tx, tz = KI_TABLE
    seats = {"table_l": P2(tx - .42, SEAT_M, tz + .62), "table_r": P2(tx + .42, SEAT_M, tz + .62), "table_end": P2(tx + 1.05, SEAT_M, tz)}
    zc = KI_ZW - .62
    x0, y0, x1, y1 = (0, 0, 0, 0)
    return mk(fl(4.3), dict(sink=P2(-1.6, 0, zc - .45), stove=P2(-.2, 0, zc - .5), fridge=P2(1.6, 0, KI_ZW - 1.15),
                            center=P2(-1.0, 0, 4.4), front=P2(-.5, 0, 3.5), door=P2(3.0, 0, 3.1), table_front=P2(tx, 0, 3.7)),
              seats=seats, seat_floors={k: fl(tz + .62) if k != "table_end" else fl(tz) for k in seats},
              seat_face=dict(table_l="front", table_r="front", table_end="left"),
              tops=dict(counter=(R(pt(-3.5, COUNTER_M, zc)[0]), R(pt(1.0, COUNTER_M, zc)[0]), R(pt(0, COUNTER_M, zc)[1])),
                        table=(R(pt(tx - .75, TABLE_M, tz - .42)[0]), R(pt(tx + .75, TABLE_M, tz - .42)[0]), R(pt(0, TABLE_M, tz - .42)[1]))),
              doors=dict(side=(R(pt(KI_HW, 0, 3.1)[0]), fl(3.1), R(.25 * pz(3.1)), R(2.05 * pz(3.1)), "side")),
              props=dict(calendar=P2(2.75, 1.38, KI_ZW), sink=P2(-1.6, COUNTER_M, zc + .25), stove=P2(-.2, COUNTER_M, zc + .3),
                         fridge_door=P2(1.6, 1.3, KI_ZW - .74), window=P2(-1.6, 1.65, KI_ZW)),
              variants=["p0-p2", "c0-c2", "empty"],
              note="calendar month/X count: redraw it in the shot with sets_home.wall_calendar(...) for time jumps. "
                   "Table is a front layer; sitters on table_l/table_r face the camera behind it.")


S.MARKS["kitchen"] = _ki_marks()
S.WALK["kitchen"] = dict(floor=[floor_poly(KI_HW - .1, KI_ZW - .7, 1.0)],
                         block=[blockz("table", KI_TABLE[0] - .8, KI_TABLE[0] + 1.3, KI_TABLE[1] - .5, KI_TABLE[1] + .9),
                                blockz("fridge", 1.15, 2.05, KI_ZW - .72, KI_ZW)])
stage("kitchen", pals=KI_PAL)(_kitchen)


# ================================================================== 6. LIVING ROOM
LR_PAL = [dict(wall="f6ead8", side="eedcc4", floor=("c99a6a", "b0804f"), sofa="2fb3a8", arm="e0a05a", rug=("e8c8a0", "f4dcb8"),
               curtain="ef8a6b", shelf="a8703e", ceil="fbf6ec", pillows=("f7d77a", "ef8a6b", "fffdf6")),
          dict(wall="e6eef4", side="d8e2ea", floor=("d4b48c", "bc9a70"), sofa="c75a5a", arm="8fb86a", rug=("c8d8e0", "dce8ee"),
               curtain="f2b733", shelf="6a5a4a", ceil="f6f8fa", pillows=("fffdf6", "f2b733", "8fb86a")),
          dict(wall="f4e8ee", side="eadae2", floor=("b88a62", "a07048"), sofa="8b63c8", arm="f2b733", rug=("f4d4dc", "fbe4ea"),
               curtain="2fb3a8", shelf="8a5a3a", ceil="fbf5f8", pillows=("f4a3b4", "fffdf6", "2fb3a8"))]
LR_ZW, LR_HW = 6.8, 4.0
LR_SOFA = (-.4, 6.15)


def _living_room(L, o):
    """Living room: sofa against the back wall with pictures above, big curtained window, floor lamp, side table,
    bookshelf, armchair, rug and coffee table (front layer). +tv = reverse angle: TV wall, sofa back in the foreground."""
    pal, tod, cl = o["pal"], o["tod"], o["clutter"]
    rng = random.Random(61)
    L.interior = True
    tvview = o["variant"] == "tv"
    K.room(L, LR_ZW, LR_HW * 2, 2.7, pal["wall"], pal["side"], pal["floor"], "wood", .5, pal["ceil"], None)
    f, c, sk, n = L.ctx["far"], L.ctx["mid"], L.ctx["sky"], L.ctx["near"]
    zw = LR_ZW
    quad(f, -LR_HW, LR_HW, 2.55, 2.62, zw - .01, lt(pal["wall"], .4), 1.5)          # crown moulding
    side_window(L, -LR_HW, 3.0, 4.6, .8, 2.3, tod, "suburb")
    if tvview:
        # TV wall: low unit, big TV, plants, shelves, window right
        K.box3(c, -1.4, 1.4, zw - .45, zw - .02, 0, .5, pal["shelf"])
        for k in range(3):
            quad(c, -1.35 + k * .92, -.5 + k * .92, .06, .44, zw - .46, lt(pal["shelf"], .12), 1.2)
        scr = K.tv(f, 0, 1.0, zw - .02, 1.7, on=False)
        K.window(L, "far", 2.0, 3.4, .8, 2.25, zw, tod, "suburb", "ffffff", (2, 2), seed=8, curtains=pal["curtain"])
        K.shelf_unit(c, -2.6, zw - .36, 1.0, 2.0, .34, pal["shelf"], 4)
        K.plant_floor(c, 1.75, zw - .35, 1.3, 2)
        if cl >= 1:
            K.frame_pic(f, -1.3, 1.95, zw, .5, .38, "family", 3)
            K.frame_pic(f, 1.2, 1.95, zw, .5, .38, "landscape", 4)
            K.box3(c, -.9, -.6, zw - .35, zw - .1, .5, .62, "2a2a34")                    # speaker / console
            K.box3(c, .5, .95, zw - .35, zw - .08, .5, .58, "f4f0e6")
        if cl >= 2:
            K.lamp_floor(L, "mid", 3.6, zw - .6, 1.6, on=tod != "day")
        # armchair right, facing left (side), coffee table, rug; sofa BACK in the foreground (near layer)
        K.rug(c, 0, 4.9, 3.2, 2.0, pal["rug"][0], pal["rug"][1])
        K.table(c, 0, 4.9, 1.1, .6, .42, pal["shelf"])
        if not o["empty"]:
            x_, y_ = pt(.25, .42, 4.85)
            p = pz(4.85)
            box(c, x_ - .1 * p, y_ - .03 * p, .2 * p, .03 * p, "2a2a34", 2, 1)              # remote
            mug(c, -.2, .42, 4.85, pal["curtain"])
        K.armchair(c, 2.9, 4.6, pal["arm"], .95, .85)
        sofa_back(n, -.3, 3.3, 2.4, pal["sofa"])
        L.post.append(lambda L_: None)
        return scr
    # default: sofa facing the camera
    sx, sz = LR_SOFA
    K.window(L, "far", 1.6, 3.4, .75, 2.3, zw, tod, "suburb", "ffffff", (2, 2), seed=6, curtains=pal["curtain"])
    K.frame_pic(f, sx - .65, 1.35, zw, .6, .45, "family", 1)
    K.frame_pic(f, sx + .2, 1.45, zw, .45, .35, "landscape", 2)
    if cl >= 1:
        K.frame_pic(f, sx + .85, 1.3, zw, .4, .5, "dots", 3)
        K.clock(f, -2.4, 2.1, zw, .16)
    K.shelf_unit(c, -3.3, zw - .36, 1.0, 2.0, .34, pal["shelf"], 9)
    seats, sfy = K.sofa(c, sx, sz, 2.2, pal["sofa"], .85, 3, pillows=pal["pillows"][:2])
    K.table(c, sx - 1.5, sz + .05, .45, .45, .5, pal["shelf"])                          # side table + lamp
    x_, y_ = pt(sx - 1.5, .5, sz)
    p = pz(sz)
    box(c, x_ - .06 * p, y_ - .3 * p, .12 * p, .3 * p, "e8d8c0", 4, 1.5)
    poly(c, [(x_ - .14 * p, y_ - .3 * p), (x_ + .14 * p, y_ - .3 * p), (x_ + .1 * p, y_ - .52 * p), (x_ - .1 * p, y_ - .52 * p)],
         "fff4dc", 1.5)
    if tod != "day":
        L.light("mid", x_, y_ - .4 * p, .9 * p, "ffd89a", .9)
    K.lamp_floor(L, "mid", sx + 1.55, sz + .1, 1.6, on=tod != "day")
    K.armchair(c, 2.5, 4.9, pal["arm"])
    K.rug(c, sx, 4.75, 3.4, 2.0, pal["rug"][0], pal["rug"][1])
    fr = L.front(zy(4.75 - .32))
    K.table(fr, sx, 4.75, 1.2, .62, .42, pal["shelf"])
    if not o["empty"]:
        mug(fr, sx - .3, .42, 4.7, "fffdf6")
        x_, y_ = pt(sx + .25, .42, 4.7)
        p = pz(4.75)
        poly(fr, [(x_ - .15 * p, y_), (x_ + .15 * p, y_), (x_ + .13 * p, y_ - .03 * p), (x_ - .13 * p, y_ - .03 * p)], "c7b2e0", 1.2)
    if cl >= 1:
        K.plant_floor(c, -2.1, zw - .3, 1.3, 5)
        K.plant3(c, 3.6, 5.6, 1.0, 2)
    if cl >= 2:
        K.backpack(c, 1.4, 4.2, "ef8a6b")
        K.ball(c, -1.6, 4.0)


def sofa_back(c, xm, z, wm, col):
    """Sofa seen from behind (its back toward the camera), for over-the-sofa shots of a TV."""
    fshadow(c, xm, z + .2, wm, .25)
    box3(c, xm - wm / 2, xm + wm / 2, z, z + .3, 0, .8, dk(col, .08), top=col)
    quad(c, xm - wm / 2 + .05, xm + wm / 2 - .05, .1, .74, z - .005, dk(col, .14), 1.5)
    for s in (-1, 1):
        box3(c, xm + s * (wm / 2 + .02) - .12, xm + s * (wm / 2 + .02) + .12, z - .02, z + .8, 0, .55, col)


def _lr_marks():
    sx, sz = LR_SOFA
    names = ("sofa_l", "sofa_c", "sofa_r")
    seats = {k: P2(sx - .65 + i * .65, SEAT_M, sz) for i, k in enumerate(names)}
    seats["armchair"] = P2(2.5, SEAT_M, 4.9)
    floors = {k: fl(sz) for k in names}
    floors["armchair"] = fl(4.9)
    return mk(fl(4.3), dict(center=P2(-.2, 0, 4.0), left=P2(-2.3, 0, 4.3), right=P2(1.6, 0, 4.0), window=P2(2.5, 0, 6.0),
                            shelf=P2(-3.3, 0, 5.9), front=P2(0, 0, 3.4)),
              seats=seats, seat_floors=floors,
              tops=dict(coffee=(R(pt(sx - .6, .42, 4.44)[0]), R(pt(sx + .6, .42, 4.44)[0]), R(pt(0, .42, 4.44)[1])),
                        side_table=(R(pt(sx - 1.72, .5, sz - .17)[0]), R(pt(sx - 1.28, .5, sz - .17)[0]), R(pt(0, .5, sz - .17)[1]))),
              props=dict(window=P2(2.5, 1.5, LR_ZW), lamp=P2(sx + 1.55, 1.5, sz + .1)),
              variants=["tv", "p0-p2", "c0-c2", "empty"],
              note="Sofa faces the camera (the TV is behind the camera; +tv is the reverse angle).")


def _lr_tv_marks():
    x0, y0 = pt(-.81, 1.94, LR_ZW - .03)
    x1, y1 = pt(.81, 1.04, LR_ZW - .03)
    return mk(fl(4.3), dict(tv=P2(0, 0, 5.9), coffee=P2(-1.3, 0, 4.6), left=P2(-2.0, 0, 4.2), window=P2(2.7, 0, 6.1),
                            behind_sofa=P2(-2.1, 0, 3.4)),
              seats={"armchair": P2(2.9, SEAT_M, 4.6)}, seat_floors={"armchair": fl(4.6)},
              tv_screen=(R(x0), R(y0), R(x1 - x0), R(y1 - y0)),
              tops=dict(coffee=(R(pt(-.55, .42, 4.6)[0]), R(pt(.55, .42, 4.6)[0]), R(pt(0, .42, 4.6)[1]))),
              note="tv_screen = x0, y0, w, h: draw the TV picture in the shot. The sofa back in the near layer frames "
                   "the bottom (people sitting on it = heads over its top, draw them before the near layer).")


S.MARKS["living_room"] = _lr_marks()
S.MARKS["living_room+tv"] = _lr_tv_marks()
S.WALK["living_room"] = dict(floor=[floor_poly(LR_HW - .1, LR_ZW - .3, 1.0)],
                             block=[blockz("sofa", LR_SOFA[0] - 1.15, LR_SOFA[0] + 1.15, LR_SOFA[1] - .45, LR_ZW),
                                    blockz("coffee", LR_SOFA[0] - .65, LR_SOFA[0] + .65, 4.4, 5.1),
                                    blockz("armchair", 2.0, 3.0, 4.45, 5.35), blockz("shelf", -3.8, -2.8, LR_ZW - .4, LR_ZW)])
S.WALK["living_room+tv"] = dict(floor=[floor_poly(LR_HW - .1, LR_ZW - .5, 1.0)],
                                block=[blockz("coffee", -.6, .6, 4.55, 5.25), blockz("armchair", 2.4, 3.4, 4.15, 5.05),
                                       blockz("tv_unit", -1.4, 1.4, LR_ZW - .5, LR_ZW), blockz("sofa", -1.6, 1.0, 3.1, 3.7)])
stage("living_room", pals=LR_PAL)(_living_room)


# ================================================================== 7. BEDROOM
BR_PAL = [dict(wall="dfeaf4", side="d0dfec", floor=("c99a6a", "b0804f"), bed="c99a5e", quilt="ef8a6b", sheet="fffdf6",
               desk="e8d8b8", chair="2fb3a8", rug=("f4dcb8", "fbe8cc"), poster=("8b63c8", "2fb3a8", "f2b733"), ceil="f6f9fc"),
          dict(wall="f6e8d4", side="eedcc0", floor=("d4b48c", "bc9a70"), bed="8a5a3a", quilt="5aa0c8", sheet="f4f0e8",
               desk="c99a5e", chair="ef8a6b", rug=("c8e0d0", "dcece2"), poster=("d9503f", "2f8a5a", "f4a3b4"), ceil="fbf6ee"),
          dict(wall="eee4f4", side="e2d6ec", floor=("b8956e", "a07a52"), bed="f4f0e8", quilt="f4a3b4", sheet="ffffff",
               desk="fdf8ec", chair="8b63c8", rug=("fbe4ea", "fff2f4"), poster=("2fb3a8", "f2b733", "ef8a6b"), ceil="faf6fc")]
BR_ZW, BR_HW = 6.0, 3.4
BR_BED = (-1.9, 5.3)          # centre xm, z (bed along x, head at the left wall side)


def _bedroom(L, o):
    """Teen bedroom: bed along the back wall (head left), window above, posters, nightstand + lamp, desk with laptop
    and chair, shelf with trophies, wardrobe on the right wall, rug. +desk = closer angle on the desk corner."""
    pal, tod, cl = o["pal"], o["tod"], o["clutter"]
    rng = random.Random(71)
    L.interior = True
    deskview = o["variant"] == "desk"
    K.room(L, BR_ZW, BR_HW * 2, 2.6, pal["wall"], pal["side"], pal["floor"], "wood", .5, pal["ceil"], "round", (1, 1))
    f, c, sk, n = L.ctx["far"], L.ctx["mid"], L.ctx["sky"], L.ctx["near"]
    zw = BR_ZW
    bx, bz = BR_BED
    K.window(L, "far", bx - .6, bx + .6, 1.1, 2.1, zw, tod, "suburb", "ffffff", (2, 1), seed=9, curtains=pal["poster"][1])
    pc = pal["poster"]
    K.banner(f, .35, 1.35, zw, .7, .95, "SPACE", pc[0], "ffffff", .3)
    K.poster(f, -3.15 + .0, 1.4, zw, .3, .0001, "", "ffffff") if False else None
    K.banner(f, 3.0, 1.45, zw, .55, .7, "GO!", pc[2], "3a2a20", .4)
    if cl >= 1:
        K.pennants(f, -.3, 1.6, zw - .01, 2.35, pc, .08, 5, .16)
        K.frame_pic(f, -.6, 1.55, zw, .4, .32, "family", 5)
    # shelf with trophies + books above the desk
    K.shelf_books(f, 1.1, 2.3, 1.85, zw, 4, "8a5a3a")
    for k in range(2):
        x_, y_ = pt(2.0 + k * .18, 1.89, zw - .05)
        p = pz(zw)
        poly(f, [(x_ - .03 * p, y_), (x_ + .03 * p, y_), (x_ + .02 * p, y_ - .1 * p), (x_ - .02 * p, y_ - .1 * p)], "c8a040", 1.2)
        oval(f, x_, y_ - .15 * p, .045 * p, .06 * p, "f2c330", 1.2)
    # desk against the back wall (right) with laptop, lamp, chair facing the desk (sitter's back to the camera)
    dx = 1.7
    K.table(c, dx, zw - .35, 1.3, .6, TABLE_M + .1, pal["desk"], panel=False)
    if not o["empty"]:
        x_, y_ = pt(dx - .1, TABLE_M + .1, zw - .4)
        p = pz(zw - .4)
        poly(c, [(x_ - .22 * p, y_), (x_ + .22 * p, y_), (x_ + .2 * p, y_ - .26 * p), (x_ - .2 * p, y_ - .26 * p)], "4a4a58", 1.5)
        poly(c, [(x_ - .18 * p, y_ - .03 * p), (x_ + .18 * p, y_ - .03 * p), (x_ + .17 * p, y_ - .23 * p), (x_ - .17 * p, y_ - .23 * p)],
             "5ab4e8", 1)
        line(c, ((x_ - .25 * p, y_ + .01 * p), (x_ + .25 * p, y_ + .01 * p)), "8a8a96", .03 * p)
        x2, y2 = pt(dx + .45, TABLE_M + .1, zw - .45)
        line(c, ((x2, y2), (x2 + .05 * p, y2 - .35 * p)), "4a4a56", .025 * p)
        poly(c, [(x2 - .04 * p, y2 - .35 * p), (x2 + .16 * p, y2 - .42 * p), (x2 + .2 * p, y2 - .32 * p), (x2 + .04 * p, y2 - .28 * p)],
             pc[2], 1.5)
        if tod != "day":
            L.light("mid", x2 + .12 * p, y2 - .3 * p, .8 * p, "ffd89a", .9)
        mug(c, dx - .5, TABLE_M + .1, zw - .5, pc[0])
    chz = zw - .95
    for s_ in (-1, 1):
        leg(c, dx + s_ * .17, chz + .15, SEAT_M, .035, "6a6a74")
    box3(c, dx - .22, dx + .22, chz - .2, chz + .2, SEAT_M - .05, SEAT_M, dk(pal["chair"], .05), top=pal["chair"])
    frc = L.front(zy(chz - .2))
    leg(frc, dx, chz - .05, SEAT_M, .05, "4a4a56")
    quad(frc, dx - .2, dx + .2, SEAT_M + .15, SEAT_M + .62, chz - .2, pal["chair"], 2)
    # bed + nightstand + lamp
    K.box3(c, bx - 1.45, bx - 1.0, zw - .45, zw - .05, 0, .5, pal["bed"])
    x_, y_ = pt(bx - 1.22, .5, zw - .25)
    p = pz(zw)
    box(c, x_ - .05 * p, y_ - .22 * p, .1 * p, .22 * p, "e8d8c0", 4, 1.2)
    poly(c, [(x_ - .12 * p, y_ - .22 * p), (x_ + .12 * p, y_ - .22 * p), (x_ + .09 * p, y_ - .4 * p), (x_ - .09 * p, y_ - .4 * p)],
         "fff4dc", 1.2)
    if tod != "day":
        L.light("mid", x_, y_ - .3 * p, .8 * p, "ffd89a", 1.)
    sit, pillow, bfy = K.bed(c, bx, bz, 2.0, 1.0, pal["bed"], pal["sheet"], pal["quilt"], "ffffff", "left")
    # wardrobe on the right wall + rug + floor clutter
    K.box3(f, BR_HW - .6, BR_HW, 2.6, 4.2, 0, 2.1, pal["bed"])
    K.sidequad(f, BR_HW - .6, 2.7, 3.4, .1, 2.0, lt(pal["bed"], .12), 1.5)
    K.sidequad(f, BR_HW - .6, 3.45, 4.1, .1, 2.0, lt(pal["bed"], .12), 1.5)
    K.rug(c, -.3, 4.3, 2.6, 1.4, pal["rug"][0], pal["rug"][1], oval_=True)
    if not o["empty"] and cl >= 1:
        K.backpack(c, .5, zw - .5, "ef8a6b")
        K.ball(c, -.2, 4.1, .11, "f2b733")
    if cl >= 2:
        K.box3(c, -3.2, -2.7, 3.4, 3.9, 0, .45, "e8d8c0")                                 # laundry basket
        for k in range(3):
            oval(c, *pt(-2.95 + (k - 1) * .12, .45, 3.65), .08 * pz(3.65), .04 * pz(3.65), pc[k % 3], 1.2)
        K.plant3(c, 3.0, zw - .3, .8, 4)
    if deskview:
        pass


def _br_marks():
    bx, bz = BR_BED
    sit1 = P2(bx + .2, BED_M, bz - .38)
    sit2 = P2(bx + .75, BED_M, bz - .38)
    chz = BR_ZW - .95
    return mk(fl(4.3), dict(center=P2(0, 0, 4.2), bedside=P2(bx + 1.4, 0, 4.3), desk=P2(1.0, 0, 4.6), window=P2(bx, 0, 4.55),
                            door=P2(2.6, 0, 3.2), front=P2(-.3, 0, 3.4)),
              seats=dict(bed_edge=sit1, bed_foot=sit2, desk_chair=P2(1.7, SEAT_M, chz)),
              seat_floors=dict(bed_edge=fl(bz - .38), bed_foot=fl(bz - .38), desk_chair=fl(chz)),
              seat_h=dict(bed_edge=BED_M, bed_foot=BED_M, desk_chair=SEAT_M),
              seat_face=dict(bed_edge="front", bed_foot="front", desk_chair="back"),
              tops=dict(desk=(R(pt(1.05, TABLE_M + .1, BR_ZW - .65)[0]), R(pt(2.35, TABLE_M + .1, BR_ZW - .65)[0]),
                              R(pt(0, TABLE_M + .1, BR_ZW - .65)[1])),
                        nightstand=(R(pt(bx - 1.45, .5, BR_ZW - .45)[0]), R(pt(bx - 1.0, .5, BR_ZW - .45)[0]), R(pt(0, .5, BR_ZW - .45)[1]))),
              props=dict(pillow=P2(bx - .7, BED_M + .1, bz + .1), laptop=P2(1.6, TABLE_M + .25, BR_ZW - .4), window=P2(bx, 1.6, BR_ZW)),
              lying=dict(head=P2(bx - .7, BED_M + .12, bz + .1), feet=P2(bx + .8, BED_M + .1, bz + .1), floor=fl(bz)),
              variants=["p0-p2", "c0-c2", "empty"],
              note="Bed lies along x, head at the left. lying = head/feet points for a sleeper under the quilt (draw the "
                   "sleeper before re-drawing the quilt top). desk_chair sitter faces the desk (back to the camera).")


S.MARKS["bedroom"] = _br_marks()
S.WALK["bedroom"] = dict(floor=[floor_poly(BR_HW - .1, BR_ZW - .3, 1.0)],
                         block=[blockz("bed", BR_BED[0] - 1.0, BR_BED[0] + 1.0, BR_BED[1] - .5, BR_ZW),
                                blockz("desk", 1.05, 2.35, BR_ZW - .9, BR_ZW), blockz("wardrobe", BR_HW - .6, BR_HW, 2.6, 4.2)])
stage("bedroom", pals=BR_PAL)(_bedroom)
