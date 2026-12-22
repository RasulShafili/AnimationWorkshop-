"""School sets: classroom (+board), hallway (+lockers), cafeteria, school_front (+close). World units, see la_props."""
import math
import random

import la_core as S
import la_props as K
from la_core import (W, H, VX, YV, EYE, INK, CREAM, SEAT_M, TABLE_M, DESK_M, COUNTER_M, pt, pz, zy, yz, mk, rc, stage,
                     box, rect, poly, oval, line, grad, halo, label, shadow, lt, dk, hexmix)
from la_props import quad, hquad, sidequad, box3, leg, fshadow

NAMES = ["classroom", "classroom+board", "classroom:dusk+c2", "classroom:night+empty", "classroom+p1+c0", "classroom+board+p2",
         "hallway", "hallway+lockers", "hallway:night+empty", "hallway+p2", "hallway+withpeople",
         "cafeteria", "cafeteria+withpeople", "cafeteria:dusk+p1",
         "school_front", "school_front+close", "school_front+withpeople", "school_front:dusk+withbus", "school_front:night+close"]


LAYERS = {n: dict(people="far background students in the house look (off)") for n in ("hallway", "cafeteria", "school_front")}


def person(L, name, xm, z, rng, pose="stand", face=None, top=None, over=None):
    """Background person on the optional `people` layer (never baked). over = (height m, z) of a counter in front of them."""
    import sets_engine as E
    c = L.layer("people", off=True)
    d = E.LAYER_Z.setdefault(name, {})
    d["people"] = max(d.get("people", 0), round(zy(z)))
    c.save()
    if over:
        c.rectangle(0, 0, W, pt(0, *over)[1]); c.clip()
    E.kid(c, xm, z, rng, pose, None, face, 0., top)
    c.restore()


def R(v):
    return round(v)


def P2(xm, hm, z):
    x, y = pt(xm, hm, z)
    return R(x), R(y)


def seat_pt(xm, z):
    return P2(xm, SEAT_M, z)


def fl(z):
    return R(zy(z))


def floor_poly(hw, zw, z0=1.0):
    a, b, c_, d = pt(-hw, 0, zw), pt(hw, 0, zw), pt(hw, 0, z0), pt(-hw, 0, z0)
    return [tuple(map(R, q)) for q in (a, b, c_, d)]


def blockz(lab, xm0, xm1, z0, z1):
    """WALK block for a floor footprint (screen box of its near and far edges)."""
    xa, ya = pt(xm0, 0, z1)
    xb, yb = pt(xm1, 0, z0)
    xc = pt(xm0, 0, z0)[0]
    xd = pt(xm1, 0, z1)[0]
    return (lab, R(min(xa, xc)), R(max(xb, xd)), R(ya), R(yb))


def side_window(L, xm, z0, z1, h0, h1, tod, view="trees", frame="ffffff"):
    """Window in a side wall (plane x = xm). View painted after the grade."""
    c = L.ctx["far"]
    K.sidequad(c, xm, z0 - .06, z1 + .06, h0 - .06, h1 + .06, frame, 2.5)
    pts = [pt(xm, h0, z0), pt(xm, h1, z0), pt(xm, h1, z1), pt(xm, h0, z1)]
    xs = [q[0] for q in pts]
    ys = [q[1] for q in pts]
    mul = frame if tod == "day" else dict(night="4a5070", dusk="c8a8a0").get(tod, frame)

    def paint(L_):
        c.save()
        c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
        c.close_path(); c.clip()
        K._view(c, min(xs), min(ys), max(xs), max(ys), tod, view, int(z0 * 10))
        c.restore()
        zm = (z0 + z1) / 2
        line(c, (pt(xm, h0, zm), pt(xm, h1, zm)), mul, max(3, .05 * pz(zm)))
        line(c, (pt(xm, (h0 + h1) / 2, z0), pt(xm, (h0 + h1) / 2, z1)), mul, max(3, .04 * pz(zm)))
    if tod == "day":
        paint(L)
    else:
        L.post.append(paint)
    sill = [pt(xm, h0 - .04, z0), pt(xm + (.15 if xm < 0 else -.15), h0 - .04, z0), pt(xm + (.15 if xm < 0 else -.15), h0 - .04, z1),
            pt(xm, h0 - .04, z1)]
    poly(c, sill, "f4f0e8", 2)
    if tod in ("day", "dusk"):
        for zz in (z0 + .3, z1 - .3):
            fx, fy = pt(xm + (1.4 if xm < 0 else -1.4), 0, zz)
            L.light("mid", fx, fy, 1.4 * pz(zz), "fff0c8" if tod == "day" else "ffb070", .3)


# ================================================================== 1. CLASSROOM
CL_PAL = [dict(wall="f3e6cc", side="ead8b8", floor=("d8b88a", "c49f70"), chair="ef8a6b", desk="e8d8b8", board="2f5a48",
               trim="a8703e", accent="35a8c8", ceil="f6f1e8"),
          dict(wall="dff0e4", side="cfe4d6", floor=("c9c3b8", "b0a99c"), chair="f2b733", desk="f0e6d0", board="2d4f5a",
               trim="8a6a4a", accent="ef8a6b", ceil="f4f6f2"),
          dict(wall="e8e2ee", side="dcd4e4", floor=("cdb49a", "b89a7c"), chair="2fb3a8", desk="ece0cc", board="35473f",
               trim="6a5a7a", accent="f4a3b4", ceil="f6f3f8")]
CL_COLS = (-2.7, -.9, .9, 2.7)
CL_ROWS_F = (5.0, 6.2, 7.4)          # desk centres, front view (students face the camera)
CL_ZW_F = 8.6
CL_ROWS_B = (4.9, 6.1)               # board view (camera at the back, students' backs)
CL_ZW_B = 8.2
CL_BOARD = (-1.8, 2.0, .95, 2.15)    # xm0, xm1, h0, h1 on the back wall (board view)


def _student_desk(c, xm, z, col, top_items=None, rng=None):
    """Single student desk .7 x .5 m, top .62 m, centred at (xm, z)."""
    K.table(c, xm, z, .72, .5, DESK_M, col, leg_col="8a8a96", panel=True)
    if top_items and rng:
        x_, y_ = pt(xm + rng.uniform(-.15, .15), DESK_M, z)
        p = pz(z)
        kind = rng.choice(top_items)
        if kind == "book":
            poly(c, [(x_ - .14 * p, y_ - .02 * p), (x_ + .14 * p, y_ - .02 * p), (x_ + .12 * p, y_ - .06 * p), (x_ - .12 * p, y_ - .06 * p)],
                 rng.choice(("ef8a6b", "9cbf7a", "c7b2e0", "f7d77a")), 1.5)
        elif kind == "paper":
            poly(c, [(x_ - .12 * p, y_ - .01 * p), (x_ + .1 * p, y_ - .015 * p), (x_ + .08 * p, y_ - .07 * p), (x_ - .1 * p, y_ - .065 * p)],
                 "fffdf6", 1.2)
        elif kind == "pencil":
            line(c, ((x_ - .1 * p, y_ - .03 * p), (x_ + .08 * p, y_ - .05 * p)), "f2b733", .02 * p)


def _cl_shared(L, o, zw, rng):
    """Ceiling projector + right-wall coat hooks and noticeboard (both angles)."""
    sk, f = L.ctx["sky"], L.ctx["far"]
    zp = zw - 3.2
    x_, y_ = pt(0, 3.0, zp)
    x2, y2 = pt(0, 2.55, zp)
    p = pz(zp)
    line(sk, ((x_, y_), (x2, y2)), "8a8a96", .04 * p)
    K.box3(sk, -.22, .22, zp - .2, zp + .15, 2.38, 2.55, "e8e8ee")
    oval(sk, *pt(0, 2.46, zp - .2), .06 * p, .05 * p, "3a3a48", 1.5)
    # right wall: noticeboard + coat hooks
    K.sidequad(f, 5, zw - 3.4, zw - 1.6, 1.2, 2.1, "d8a86a", 2)
    for k in range(4):
        z0 = zw - 3.3 + k * .42
        K.sidequad(f, 5 - .01, z0, z0 + .3, 1.35 + (k % 2) * .3, 1.75 + (k % 2) * .3,
                   ("fffdf6", "fff4b8", "f4d4e0", "d4ecf8")[k], 1.2)
    line(f, (pt(5, 1.55, zw - 1.3), pt(5, 1.55, zw - .3)), "8a6a40", 4)
    if not o["empty"]:
        for k in range(3):
            zz = zw - 1.15 + k * .32
            x_, y_ = pt(4.97, 1.55, zz)
            q = pz(zz)
            col = ("ef8a6b", "9cbf7a", "c7b2e0")[k]
            poly(f, [(x_ - .04 * q, y_), (x_ + .04 * q, y_), (x_ + .08 * q, y_ + .55 * q), (x_ - .1 * q, y_ + .55 * q)], col, 1.5)


def _cl_marks_front():
    seats, floors, tops, face = {}, {}, {}, {}
    for r, z in enumerate(CL_ROWS_F):
        for ci, xm in enumerate(CL_COLS):
            k = f"r{r + 1}c{ci + 1}"
            seats[k] = seat_pt(xm, z + .5)
            floors[k] = fl(z + .5)
            x0, y0 = pt(xm - .36, DESK_M, z - .25)
            x1, _ = pt(xm + .36, DESK_M, z - .25)
            tops["desk_" + k] = (R(x0), R(x1), R(y0))
    tops["teacher_desk"] = tuple(map(R, (pt(-4.1 + .1, TABLE_M, 4.2)[0], pt(-2.5, TABLE_M, 4.2)[0], pt(0, TABLE_M, 4.2)[1])))
    stand = dict(front=(1200, fl(3.6)), teacher=P2(-1.8, 0, 3.9), aisle1=P2(-1.8, 0, 5.6), aisle2=P2(0, 0, 6.8),
                 aisle3=P2(1.8, 0, 5.6), back=P2(0, 0, 8.1), door=P2(3.9, 0, 8.0), window=P2(-4.0, 0, 6.0))
    return mk(fl(5.0), stand, seats=seats, seat_floors=floors, tops=tops, seat_face={k: "front" for k in seats},
              doors=dict(back_door=(R(pt(3.9, 0, CL_ZW_F)[0]), fl(CL_ZW_F), R(.95 * pz(CL_ZW_F)), R(2.05 * pz(CL_ZW_F)))),
              props=dict(clock=P2(0, 2.55, CL_ZW_F), noticeboard=P2(-1.2, 1.7, CL_ZW_F)),
              variants=["board", "p0-p2", "c0-c2", "empty"],
              note="Students face the camera: chairs in mid, desks in fronts (drawn after a sitter whose feet are on "
                   "seat_floors). The board is behind the camera; use +board for the reverse angle.")


def _cl_marks_board():
    seats, floors, tops = {}, {}, {}
    for r, z in enumerate(CL_ROWS_B):
        for ci, xm in enumerate(CL_COLS):
            k = f"r{r + 1}c{ci + 1}"
            seats[k] = seat_pt(xm, z - .5)
            floors[k] = fl(z - .5)
            x0, y0 = pt(xm - .36, DESK_M, z - .25)
            x1, _ = pt(xm + .36, DESK_M, z - .25)
            tops["desk_" + k] = (R(x0), R(x1), R(y0))
    x0, y0 = pt(CL_BOARD[0], CL_BOARD[3], CL_ZW_B)
    x1, y1 = pt(CL_BOARD[1], CL_BOARD[2], CL_ZW_B)
    tops["teacher_desk"] = (R(pt(-4.0, TABLE_M, 7.0)[0]), R(pt(-2.6, TABLE_M, 7.0)[0]), R(pt(0, TABLE_M, 7.0)[1]))
    stand = dict(board=P2(.4, 0, 7.6), board_left=P2(-1.2, 0, 7.7), teacher=P2(-3.3, 0, 7.75), aisle=P2(-1.8, 0, 5.3),
                 aisle_r=P2(1.8, 0, 5.3), front=P2(0, 0, 3.9), door=P2(3.9, 0, 7.9))
    return mk(fl(5.0), stand, seats=seats, seat_floors=floors, tops=tops, seat_face={k: "back" for k in seats},
              board_rect=(R(x0), R(y0), R(x1 - x0), R(y1 - y0)),
              doors=dict(back_door=(R(pt(3.9, 0, CL_ZW_B)[0]), fl(CL_ZW_B), R(.95 * pz(CL_ZW_B)), R(2.05 * pz(CL_ZW_B)))),
              props=dict(board=(R((x0 + x1) / 2), R((y0 + y1) / 2)), chalk=P2(-1.2, .93, CL_ZW_B - .05)),
              note="Camera at the back: students sit with their BACKS to the camera (rig view='back'); chair backs "
                   "are fronts drawn after the sitter. board_rect = x0, y0, w, h for chalk text drawn by the shot.")


def _classroom(L, o):
    """School classroom: 12 desks + chairs, board / bulletin wall, windows on the left wall, door, ceiling panels."""
    pal, tod, cl = o["pal"], o["tod"], o["clutter"]
    rng = random.Random(11)
    boardview = o["variant"] == "board"
    zw = CL_ZW_B if boardview else CL_ZW_F
    L.interior = True
    g = K.room(L, zw, 10, 3.0, pal["wall"], pal["side"], pal["floor"], "lino", .5, pal["ceil"], "panel", (3, 3),
               dk(pal["wall"], .25), wains=(.95, dk(pal["wall"], .07)))
    f, c = L.ctx["far"], L.ctx["mid"]
    # left wall: three tall windows; right wall: door to the hallway area + cubbies
    for z0 in (3.2, 4.8, 6.4):
        side_window(L, -5, z0, z0 + 1.1, 1.0, 2.45, tod, "school")
    _cl_shared(L, o, zw, rng)
    if boardview:
        bx0, bx1, h0, h1 = CL_BOARD
        quad(f, bx0 - .12, bx1 + .12, h0 - .12, h1 + .12, zw, pal["trim"], 3)
        quad(f, bx0, bx1, h0, h1, zw, pal["board"], 2.5)
        for k in range(5):
            x_, y_ = pt(bx0 + .5 + k * .8, h0 + .4 + (k % 2) * .5, zw)
            halo(f, x_, y_, 70, 22, "ffffff", .07)
        quad(f, bx0 - .05, bx1 + .05, h0 - .1, h0 - .04, zw - .06, dk(pal["trim"], .1), 2)
        for k, col in enumerate(("ffffff", "f2b733", "f4a3b4")):
            quad(f, bx0 + .2 + k * .14, bx0 + .3 + k * .14, h0 - .04, h0 - .01, zw - .06, col, 1)
        quad(f, bx1 - .5, bx1 - .25, h0 - .04, h0 + .02, zw - .06, "6a6a74", 1.5)
        K.clock(f, .4, 2.6, zw, .16, pal["trim"])
        K.poster(f, -4.15, 1.2, zw, .8, 1.0, "READ", pal["accent"], "EVERY DAY")
        if cl >= 1:
            K.poster(f, 2.75, 1.3, zw, .6, .8, "MATH", "9cbf7a", "IS FUN")
            K.frame_pic(f, -2.85, 1.5, zw, .6, .45, "landscape", 2)
        K.door(f, 3.9, zw, .95, 2.05, "c99a5e", sign="ROOM 12")
        # teacher desk (front-left of the board, side table) + chair behind it
        K.chair(c, -3.3, 7.45, "4f6a8a")
        K.table(c, -3.3, 7.0, 1.4, .7, TABLE_M, "b98a5a", panel=True)
        x_, y_ = pt(-3.7, TABLE_M, 6.9)
        p = pz(7.0)
        if not o["empty"]:
            for k in range(3):
                box(c, x_ + k * .1 * p, y_ - .18 * p, .08 * p, .18 * p, ("ef8a6b", "f7d77a", "9cbf7a")[k], 2, 1.2)
            oval(c, x_ + .6 * p, y_ - .06 * p, .07 * p, .06 * p, "e0402a", 1.5)
        if cl >= 1:
            # globe on a cabinet at the right wall
            K.box3(c, 4.45, 4.95, 5.2, 6.6, 0, .9, "c99a5e")
            for k in range(3):
                K.sidequad(c, 4.45, 5.3 + k * .45, 5.7 + k * .45, .12, .8, lt("c99a5e", .15), 1.5)
            x_, y_ = pt(4.7, .9, 5.9)
            p = pz(5.9)
            line(c, ((x_, y_), (x_, y_ - .12 * p)), "8a6a40", .03 * p)
            oval(c, x_, y_ - .3 * p, .18 * p, .18 * p, "5ab4e8", 2)
            poly(c, [(x_ - .1 * p, y_ - .38 * p), (x_ + .05 * p, y_ - .42 * p), (x_ + .02 * p, y_ - .28 * p), (x_ - .08 * p, y_ - .24 * p)],
                 "8fc86a", 1.2, out=True)
        # desks (far) then chairs with their backs to the camera (near the camera, drawn as fronts)
        for r, z in enumerate(CL_ROWS_B):
            for xm in CL_COLS:
                items = ("book", "paper", "pencil") if (not o["empty"] and cl >= 1) else None
                _student_desk(c, xm, z, pal["desk"], items, rng)
        for r, z in enumerate(CL_ROWS_B):
            for xm in CL_COLS:
                zc = z - .5
                wd = .42
                for s in (-1, 1):
                    leg(c, xm + s * (wd / 2 - .04), zc + .18, SEAT_M, .035, "8a8a96")
                box3(c, xm - wd / 2, xm + wd / 2, zc - .2, zc + .2, SEAT_M - .045, SEAT_M, dk(pal["chair"], .05),
                     top=pal["chair"])
                fr = L.front(zy(zc - .2))
                for s in (-1, 1):
                    leg(fr, xm + s * (wd / 2 - .04), zc - .18, SEAT_M + .5, .035, "8a8a96")
                quad(fr, xm - wd / 2 + .02, xm + wd / 2 - .02, SEAT_M + .14, SEAT_M + .5, zc - .2, pal["chair"], 2)
                if not o["empty"] and cl >= 2 and rng.random() < .4:
                    K.backpack(fr, xm + .32, zc - .1, rng.choice(("ef8a6b", "9cbf7a", "c7b2e0", "f7d77a")))
        return
    # ---- front view: back wall = bulletin board, cubbies, clock, door; students face the camera
    nb = (-2.4, .4, 1.15, 2.2)
    quad(f, nb[0] - .06, nb[1] + .06, nb[2] - .06, nb[3] + .06, zw, pal["trim"], 2.5)
    quad(f, nb[0], nb[1], nb[2], nb[3], zw, "d8a86a", 2)
    for k in range(6 + 3 * cl):
        xm = nb[0] + .2 + rng.uniform(0, nb[1] - nb[0] - .6)
        hm = nb[2] + .1 + rng.uniform(0, nb[3] - nb[2] - .5)
        quad(f, xm, xm + .4, hm, hm + .32, zw - .01, rng.choice(("fffdf6", "fff4b8", "f4d4e0", "d4ecf8")), 1.2)
        x_, y_ = pt(xm + .2, hm + .3, zw)
        oval(f, x_, y_, 3, 3, "d0453d", 1)
        for j in range(3):
            line(f, (pt(xm + .05, hm + .22 - j * .06, zw - .01), pt(xm + .3, hm + .22 - j * .06, zw - .01)), "8a8a96", 1.2, .8)
    K.clock(f, .9, 2.6, zw, .16, pal["trim"])
    # cubbies along the back wall
    K.box3(f, -4.8, -2.8, zw - .4, zw, 0, .9, "c99a5e")
    for i in range(5):
        for j in range(2):
            quad(f, -4.75 + i * .4, -4.45 + i * .4, .08 + j * .42, .42 + j * .42, zw - .4, dk("c99a5e", .35), 1.2)
            if not o["empty"] and rng.random() < .6:
                quad(f, -4.72 + i * .4, -4.48 + i * .4, .1 + j * .42, .3 + j * .42, zw - .41,
                     rng.choice(("ef8a6b", "9cbf7a", "c7b2e0", "f7d77a", "f4a3b4")), 1.2)
    K.poster(f, 1.6, 1.2, zw, .75, 1.0, "SCIENCE", pal["accent"], "IS FUN")
    if cl >= 1:
        K.poster(f, 2.6, 1.3, zw, .6, .8, "BE KIND", "9cbf7a")
        K.frame_pic(f, -4.0, 1.5, zw, .7, .5, "landscape", 4)
    K.door(f, 3.9, zw, .95, 2.05, "c99a5e", sign="ROOM 12")
    if cl >= 1:
        K.plant3(c, -4.4, 7.9, 1.2, 2)
        K.bin_(c, 3.0, 8.0, "6a9a7a")
    if cl >= 2:
        K.shelf_unit(c, 4.5, 7.6, .8, 1.5, .35, "c99a5e", 3)
    # teacher's desk near the camera on the left (side of the board, which is behind the camera)
    K.chair(c, -3.3, 4.65, "4f6a8a")
    td = L.front(zy(4.2 - .35))
    K.table(td, -3.3, 4.2, 1.5, .7, TABLE_M, "b98a5a", panel=True)
    x_, y_ = pt(-3.8, TABLE_M, 4.1)
    p = pz(4.2)
    if not o["empty"]:
        for k in range(3):
            box(td, x_ + k * .1 * p, y_ - .18 * p, .08 * p, .18 * p, ("ef8a6b", "f7d77a", "9cbf7a")[k], 2, 1.2)
        oval(td, x_ + .7 * p, y_ - .06 * p, .07 * p, .06 * p, "e0402a", 1.5)
    # student rows (far first). chairs in mid (under the sitter), desks in fronts
    for r in reversed(range(len(CL_ROWS_F))):
        z = CL_ROWS_F[r]
        for xm in CL_COLS:
            K.chair(c, xm, z + .5, pal["chair"])
            if not o["empty"] and cl >= 1 and rng.random() < .35:
                K.backpack(c, xm + .38, z + .55, rng.choice(("ef8a6b", "9cbf7a", "c7b2e0", "f7d77a")))
        for xm in CL_COLS:
            fr = L.front(zy(z - .25))
            items = ("book", "paper", "pencil") if (not o["empty"] and cl >= 1) else None
            _student_desk(fr, xm, z, pal["desk"], items, rng)


_FLOOR_CL_F = floor_poly(5, CL_ZW_F - .15, 1.0)
_FLOOR_CL_B = floor_poly(5, CL_ZW_B - .15, 1.0)
stage("classroom", pals=CL_PAL, marks=None,
      walk=None)(_classroom)
S.MARKS["classroom"] = _cl_marks_front()
S.MARKS["classroom+board"] = _cl_marks_board()
S.WALK["classroom"] = dict(floor=[_FLOOR_CL_F],
                           block=[blockz(f"desk_r{r + 1}c{i + 1}", xm - .4, xm + .4, z - .3, z + .75)
                                  for r, z in enumerate(CL_ROWS_F) for i, xm in enumerate(CL_COLS)] +
                                 [blockz("teacher_desk", -4.1, -2.5, 3.85, 4.9), blockz("cubbies", -4.8, -2.8, CL_ZW_F - .4, CL_ZW_F)])
S.WALK["classroom+board"] = dict(floor=[_FLOOR_CL_B],
                                 block=[blockz(f"desk_r{r + 1}c{i + 1}", xm - .4, xm + .4, z - .75, z + .3)
                                        for r, z in enumerate(CL_ROWS_B) for i, xm in enumerate(CL_COLS)] +
                                       [blockz("teacher_desk", -4.05, -2.55, 6.65, 7.7), blockz("cabinet", 4.45, 4.95, 5.2, 6.6)])


# ================================================================== 2. HALLWAY (one-point corridor) / +lockers (frontal)
HW_PAL = [dict(wall="f1e6d0", side="eadcc4", floor=("e9dfcc", "d6c8ae"), lock=("4f8fb8", "5aa0c8"), lock2=("ef8a6b", "f29a7a"),
               door="c99a5e", trim="b89a78", ceil="f6f1e8"),
          dict(wall="e4eef0", side="d6e4e8", floor=("dcdcd4", "c4c4bc"), lock=("8fb86a", "9cc47a"), lock2=("f2b733", "f4c35a"),
               door="a8703e", trim="8a9a9a", ceil="f4f6f6"),
          dict(wall="f4e4e0", side="ecd6d0", floor=("d8ccc0", "c4b4a4"), lock=("c75a5a", "d46a6a"), lock2=("6a7fa8", "7a8fb8"),
               door="8a6a5a", trim="9a7a70", ceil="f8f2f0")]
HW_ZW, HW_HW = 16.0, 2.3
HW_DOORS = ((-1, 7.0), (1, 10.5))          # side, z of classroom doors


def _locker_side(c, xm, z0, z1, cols, hm=1.85, wd=.4):
    """Bank of lockers in a side wall plane x = xm from z0 to z1."""
    sgn = 1 if xm < 0 else -1
    K.sidequad(c, xm, z0, z1, 0, .12, "6a6a74", 1.5)
    n = int((z1 - z0) / wd)
    for k in range(n):
        za, zb = z0 + k * wd, z0 + (k + 1) * wd - .02
        col = cols[k % 2]
        K.sidequad(c, xm + sgn * .01, za, zb, .12, hm, col, 1.6)
        for j in range(3):
            line(c, (pt(xm + sgn * .02, hm - .15 - j * .06, za + .08), pt(xm + sgn * .02, hm - .15 - j * .06, zb - .1)),
                 dk(col, .25), 1.5)
        line(c, (pt(xm + sgn * .02, 1.0, zb - .08), pt(xm + sgn * .02, 1.15, zb - .08)), "d8d8e0", max(2, .03 * pz(zb)))
    pts = [pt(xm, hm, z0), pt(xm + sgn * .3, hm + .25, z0), pt(xm + sgn * .3, hm + .25, z1), pt(xm, hm, z1)]
    poly(c, pts, dk(cols[0], .1), 1.5)


def _side_door(c, xm, z, col, wd=.95, hd=2.1, label_=None):
    sgn = 1 if xm < 0 else -1
    K.sidequad(c, xm + sgn * .01, z - wd / 2 - .08, z + wd / 2 + .08, 0, hd + .08, dk(col, .15), 2)
    K.sidequad(c, xm + sgn * .02, z - wd / 2, z + wd / 2, 0, hd, col, 2)
    K.sidequad(c, xm + sgn * .03, z - .2, z + .2, 1.2, 1.85, "bfe3f2", 1.5)
    x_, y_ = pt(xm + sgn * .03, 1.0, z + wd / 2 - .12)
    oval(c, x_, y_, .03 * pz(z), .04 * pz(z), "d8d8e0", 1.2)
    if label_:
        K.sidequad(c, xm + sgn * .03, z - .3, z + .3, hd + .18, hd + .38, "2f6a8a", 1.5)


def _hallway(L, o):
    """School hallway: one-point corridor lined with lockers, classroom doors, trophy case, exit doors at the end."""
    pal, tod, cl = o["pal"], o["tod"], o["clutter"]
    rng = random.Random(21)
    L.interior = True
    if o["variant"] == "lockers":
        return _hallway_lockers(L, o)
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    K.room(L, HW_ZW, HW_HW * 2, 3.0, pal["wall"], pal["side"], pal["floor"], "tile", .6, pal["ceil"], "panel", (1, 6),
           dk(pal["trim"], .1))
    # end wall: double exit doors with windows + exit sign + windows beside
    zw = HW_ZW
    for xm in (-.55, .55):
        K.door(f, xm, zw, 1.0, 2.2, pal["door"], glass=True)
    K.quad(f, -.45, .45, 2.45, 2.7, zw, "2f8a5a", 1.5)
    x_, y_ = pt(0, 2.52, zw)
    label(f, "EXIT", x_, y_, .17 * pz(zw), "ffffff")
    for xm in (-1.75, 1.75):
        K.window(L, "far", xm - .4, xm + .4, 1.0, 2.4, zw, tod, "school", "ffffff", (1, 2), seed=int(xm * 10))
    # lockers along both walls, broken by the classroom doors
    for sd, cols in ((-1, pal["lock"]), (1, pal["lock2"])):
        xm = sd * HW_HW
        dz = [z for s_, z in HW_DOORS if s_ == sd][0]
        _locker_side(f, xm, 1.2, dz - .8, cols)
        _locker_side(f, xm, dz + .8, 14.4, cols)
        _side_door(f, xm, dz, pal["door"], label_=True)
    # posters / notice boards / clock above the lockers
    for sd in (-1, 1):
        for k, z0 in enumerate((2.4, 4.4, 12.0)):
            if cl >= 1 or k != 1:
                K.side_panel(f, sd * HW_HW, z0, z0 + (1.2 if k != 1 else .7), 2.2, 2.8,
                             ("ef8a6b", "9cbf7a", "c7b2e0", "f7d77a", "d8a86a")[(k + (sd > 0) * 2) % 5],
                             "board" if k == 2 else "poster", k + (sd > 0) * 3)
    K.side_clock(f, -HW_HW, 2.5, 5.6)
    # ceiling: vents + school pennants across the corridor
    for zz in (3.5, 6.2, 9.4):
        K.vent(sk, 0, zz, 3.0, .5, .5)
    if cl >= 1:
        K.pennants(f, -HW_HW, HW_HW, 5.0, 2.85, sag=.3)
        K.pennants(f, -HW_HW, HW_HW, 11.0, 2.85, sag=.3, cols=("d9503f", "fff4dc"))
    # floor props: fountain, bin, wet-floor sign, bench (c2)
    x_, y_ = pt(HW_HW, .85, 12.6)
    K.box3(c, HW_HW - .4, HW_HW - .02, 12.4, 12.9, .75, .9, "c8ccd4")
    K.box3(c, HW_HW - .25, HW_HW - .02, 12.5, 12.8, .1, .75, "a8acb4")
    K.bin_(c, -HW_HW + .25, 9.2, pal["lock"][0], .7, .4)
    if cl >= 1:
        K.plant3(c, HW_HW - .35, 14.9, 1.2, 1)
        K.plant3(c, -HW_HW + .35, 14.9, 1.2, 3)
    if cl >= 2:
        x_, y_ = pt(.8, 0, 6.0)
        p = pz(6.0)
        poly(c, [(x_ - .2 * p, y_), (x_, y_ - .62 * p), (x_ + .2 * p, y_)], "f2c330", 2)
        label(c, "!", x_, y_ - .12 * p, .22 * p, "3a3a3a")
    if not o["empty"]:
        people_far = random.Random(5)
        for z, xm in ((13.2, -.9), (12.6, 1.4), (14.2, .5)):
            person(L, "hallway", xm, z, people_far, "walk")
        if cl >= 1:
            K.backpack(c, -HW_HW + .3, 4.2, "9cbf7a")
    # trophy case on the right wall, front part (camera side)
    zc0, zc1 = 1.4, 2.6
    K.sidequad(f, HW_HW - .01, zc0, zc1, .8, 2.1, "8a5a30", 2)
    K.sidequad(f, HW_HW - .02, zc0 + .06, zc1 - .06, .86, 2.04, "d4ecf8", 1.5)
    for j, hh in enumerate((1.25, 1.65)):
        K.sidequad(f, HW_HW - .03, zc0 + .06, zc1 - .06, hh - .02, hh, "a8703e", 1)
        for k in range(3):
            zz = zc0 + .25 + k * .35
            x_, y_ = pt(HW_HW - .05, hh, zz)
            q = pz(zz)
            poly(f, [(x_ - .02 * q, y_), (x_ + .02 * q, y_), (x_ + .01 * q, y_ - .1 * q), (x_ - .01 * q, y_ - .1 * q)], "c8a040", 1.2)
            oval(f, x_, y_ - .16 * q, .03 * q, .07 * q, ("f2c330", "c8ccd4", "d08a4a")[(k + j) % 3], 1.2)


def _hallway_lockers(L, o):
    pal, tod, cl = o["pal"], o["tod"], o["clutter"]
    rng = random.Random(23)
    f, c = L.ctx["far"], L.ctx["mid"]
    zw = 5.8
    K.room(L, zw, None, 3.0, pal["wall"], None, pal["floor"], "tile", .6, pal["ceil"], "panel", (4, 2), dk(pal["trim"], .1))
    # locker bank left of a classroom door, notice board + second bank right
    def bank(xm0, n, cols):
        quad(f, xm0, xm0 + n * .42, 0, .12, zw - .01, "6a6a74", 1.5)
        for k in range(n):
            a = xm0 + k * .42
            col = cols[k % 2]
            quad(f, a + .01, a + .41, .12, 1.85, zw - .01, col, 1.8)
            for j in range(4):
                line(f, (pt(a + .1, 1.65 - j * .06, zw - .02), pt(a + .32, 1.65 - j * .06, zw - .02)), dk(col, .25), 2)
            line(f, (pt(a + .34, .95, zw - .02), pt(a + .34, 1.15, zw - .02)), "d8d8e0", 4)
            quad(f, a + .1, a + .3, .3, .42, zw - .02, dk(col, .08), 1)
        quad(f, xm0 - .02, xm0 + n * .42 + .02, 1.85, 1.95, zw - .02, dk(cols[0], .15), 1.5)
    bank(-5.6, 9, pal["lock"])
    d = K.door(f, -1.1, zw, .95, 2.1, pal["door"], sign="ROOM 7")
    bank(-.25, 7, pal["lock2"])
    quad(f, 3.0, 4.6, 1.0, 2.0, zw, "d8a86a", 2)
    for k in range(5):
        xm = 3.1 + (k % 3) * .48
        hm = 1.15 + (k // 3) * .42
        quad(f, xm, xm + .38, hm, hm + .32, zw - .01, ("fffdf6", "fff4b8", "f4d4e0", "d4ecf8", "e4f4d4")[k], 1.2)
    K.poster(f, 5.3, 1.1, zw, .7, .9, "GO TEAM", "d9503f")
    K.clock(f, 3.8, 2.5, zw, .16)
    K.banner(f, -3.1, 2.25, zw, 2.6, .42, "SPRING DANCE FRIDAY", "8b63c8" if pal["lock"][0] != "8b63c8" else "d9503f")
    if cl >= 1:
        K.pennants(f, -6, 6, zw - 1.0, 2.9, sag=.25)
        K.vent(L.ctx["sky"], -2.5, zw - 2.2, 3.0)
        K.vent(L.ctx["sky"], 2.5, zw - 2.2, 3.0)
        K.banner(f, 2.6, 2.3, zw, 1.3, .36, "GO TIGERS", "f2b733", "3a2a20")
    seats, fl_ = K.bench(c, 3.8, zw - .5, 1.6, "b98a5a")
    K.bin_(c, 5.2, zw - .45, "8a8a96", .7, .4)
    if not o["empty"]:
        K.backpack(c, 3.2, zw - .9, "ef8a6b")
    if cl >= 2:
        K.plant3(c, -5.9, zw - .4, 1.3, 2)
    L.post.append(lambda L_: None)


S.MARKS["hallway"] = mk(fl(4.4), dict(center=P2(0, 0, 4.4), center_far=P2(0, 0, 7.5), end=P2(0, 0, 13.5), left_locker=P2(-1.6, 0, 4.0),
                                     right_locker=P2(1.6, 0, 4.8), left_door=P2(-1.5, 0, 7.0), right_door=P2(1.5, 0, 10.5),
                                     mid_left=P2(-.8, 0, 6.0), mid_right=P2(.8, 0, 6.4)),
                        doors=dict(exit_l=(R(pt(-.55, 0, HW_ZW)[0]), fl(HW_ZW), R(1.0 * pz(HW_ZW)), R(2.2 * pz(HW_ZW))),
                                   exit_r=(R(pt(.55, 0, HW_ZW)[0]), fl(HW_ZW), R(1.0 * pz(HW_ZW)), R(2.2 * pz(HW_ZW))),
                                   class_l=(R(pt(-HW_HW, 0, 7.0)[0]), fl(7.0), R(.4 * pz(7.0)), R(2.1 * pz(7.0)), "side"),
                                   class_r=(R(pt(HW_HW, 0, 10.5)[0]), fl(10.5), R(.3 * pz(10.5)), R(2.1 * pz(10.5)), "side")),
                        props=dict(fountain=P2(HW_HW - .2, .9, 12.6), trophy_case=P2(HW_HW, 1.4, 2.0)),
                        variants=["lockers"],
                        note="One-point corridor. Walk along the centre line; depth scale from hs_at(). Side doors are in the wall plane.")
S.WALK["hallway"] = dict(floor=[floor_poly(HW_HW - .35, HW_ZW - .2, 1.2)],
                         block=[blockz("fountain", HW_HW - .45, HW_HW, 12.4, 12.9), blockz("bin", -HW_HW, -HW_HW + .5, 9.0, 9.5)])
_lk = {f"locker_{k + 1}": P2(-5.6 + k * .42 + .21, 0, 5.5) for k in range(9)}
_lk.update({f"locker_{k + 10}": P2(-.25 + k * .42 + .21, 0, 5.5) for k in range(7)})
S.MARKS["hallway+lockers"] = mk(fl(4.6), dict(at_lockers=P2(-3.2, 0, 4.9), at_lockers_r=P2(1.0, 0, 4.9), door=P2(-1.1, 0, 5.4),
                                             board=P2(3.8, 0, 4.6), front=P2(0, 0, 3.6), left=P2(-4.6, 0, 4.3)),
                                seats={"bench_l": tuple(map(R, pt(3.8 - .53, SEAT_M, 5.3))), "bench_r": tuple(map(R, pt(3.8 + .53, SEAT_M, 5.3)))},
                                seat_floors={"bench_l": fl(5.3), "bench_r": fl(5.3)},
                                doors=dict(room7=(R(pt(-1.1, 0, 5.8)[0]), fl(5.8), R(.95 * pz(5.8)), R(2.1 * pz(5.8)))),
                                props=dict(**{k: (x, R(pt(0, 1.4, 5.78)[1])) for k, (x, y) in _lk.items()}),
                                note="Frontal locker wall. props locker_N = door centre (x, y at 1.4 m) for a shot that opens one.")
S.WALK["hallway+lockers"] = dict(floor=[floor_poly(6.5, 5.6, 1.0)], block=[blockz("bench", 2.95, 4.65, 5.05, 5.6), blockz("bin", 5.0, 5.4, 5.3, 5.8)])
stage("hallway", pals=HW_PAL)(_hallway)


# ================================================================== 3. CAFETERIA
CF_PAL = [dict(wall="f6ead6", side="eedcc0", floor=("e2d6c2", "cbbca2"), table="f2f0ea", bench="ef8a6b", counter="c8ccd4",
               menu="2f5a48", tile="ffffff", ceil="f6f1e8"),
          dict(wall="e6f2ea", side="d6e8dc", floor=("d8d8d0", "c0c0b6"), table="fdf8ec", bench="2fb3a8", counter="d4d0c8",
               menu="5a3a2a", tile="e8f4ee", ceil="f4f6f2"),
          dict(wall="fdf0d8", side="f4e2c0", floor=("e0c8a8", "c8ac88"), table="f6efe2", bench="f2b733", counter="c4c8d0",
               menu="2a3a5a", tile="fff8e8", ceil="fbf5ea")]
CF_ZW = 10.0
CF_TABLES = [(-3.3, 5.0), (3.3, 5.0), (-3.3, 7.3), (3.3, 7.3)]   # centre (xm, z); 2.6 x .8 m


def _tray(c, xm, z, rng):
    p = pz(z)
    pts = K.hquad(c, xm - .22, xm + .22, z - .15, z + .15, TABLE_M + .01, "ef8a6b" if rng.random() < .5 else "9cbf7a", 1.5)
    x_, y_ = pt(xm - .08, TABLE_M + .03, z)
    oval(c, x_, y_, .08 * p, .03 * p, "fffdf6", 1.2)
    oval(c, x_, y_ - .01 * p, .05 * p, .02 * p, rng.choice(("f2b733", "d9503f", "8fc86a")), 1, out=False)
    xb, yb = pt(.1 + xm, TABLE_M + .01, z)
    box(c, xb - .03 * p, yb - .12 * p, .06 * p, .12 * p, "ffffff", 2, 1.2)
    rect(c, xb - .03 * p, yb - .08 * p, .06 * p, .03 * p, "5ab4e8")


def _cafeteria(L, o):
    """School cafeteria: serving counter with food + menu board, 4 long tables with benches, vending machines."""
    pal, tod, cl = o["pal"], o["tod"], o["clutter"]
    rng = random.Random(31)
    L.interior = True
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    K.room(L, CF_ZW, 14, 3.4, pal["wall"], pal["side"], pal["floor"], "tile", .5, pal["ceil"], "round", (4, 2),
           dk(pal["wall"], .25), wains=(1.2, pal["tile"]))
    zw = CF_ZW
    # tile pattern on the dado
    for k in range(-28, 29):
        line(f, (pt(k * .25, 0, zw), pt(k * .25, 1.2, zw)), dk(pal["tile"], .08), 1, .7)
    # high windows on the left wall
    for z0 in (3.6, 5.4, 7.2):
        side_window(L, -7, z0, z0 + 1.3, 1.6, 2.9, tod, "trees")
    # serving counter along the back wall (xm -4.6 .. 1.4)
    quad(f, -4.8, 1.6, 1.25, 2.6, zw, "e8eef0", 2)                  # stainless back splash
    for k in range(1, 8):
        line(f, (pt(-4.8 + k * .8, 1.25, zw), pt(-4.8 + k * .8, 2.6, zw)), "c8d0d4", 1.5)
    for hh in (1.75, 2.25):                                           # shelves with pots, bowls, tray stacks
        quad(f, -4.6, 1.4, hh - .04, hh, zw - .01, "a8acb4", 1.5)
        for k in range(7):
            xm = -4.4 + k * .82
            kind = (k + int(hh * 4)) % 3
            if kind == 0:
                quad(f, xm, xm + .4, hh, hh + .28, zw - .02, "c8ccd4", 1.5)
                quad(f, xm - .04, xm + .44, hh + .26, hh + .3, zw - .02, "8a8e98", 1.2)
            elif kind == 1:
                for j in range(3):
                    quad(f, xm, xm + .45, hh + j * .05, hh + j * .05 + .04, zw - .02, ("ef8a6b", "9cbf7a", "f7d77a")[j], 1)
            else:
                x_, y_ = pt(xm + .2, hh, zw - .02)
                q = pz(zw)
                c_ = f
                c_.new_path(); c_.arc(x_, y_ - .12 * q, .17 * q, 0, math.pi); c_.close_path()
                S.fin(c_, "fdfaf2", 1.5)
    zc = zw - 1.0
    if not o["empty"]:
        person(L, "cafeteria", -3.4, zc + .5, random.Random(4), face=0., top="fdfbf6", over=(COUNTER_M, zc))   # server behind the counter
    K.counter(c, -4.6, 1.4, zc, .7, .95, pal["counter"], "a8acb4", doors=True, drawers=False)
    # food pans + sneeze guard
    for k in range(6):
        xm = -4.3 + k * .95
        K.hquad(c, xm, xm + .75, zc + .12, zc + .5, .96, "8a8e98", 1.5)
        K.hquad(c, xm + .04, xm + .71, zc + .16, zc + .46, .965, ("f2b733", "8fc86a", "d9503f", "f4e4c8", "c8714f", "f7d77a")[k], 0,
                out=False)
    for xm in (-4.5, -1.6, 1.3):
        line(c, (pt(xm, .96, zc + .1), pt(xm, 1.45, zc + .1)), "a8acb4", 3)
    K.hquad(c, -4.6, 1.4, zc, zc + .35, 1.45, "e4f4fa", 1.5, a=.55)
    # tray rail in front of the counter
    K.box3(c, -4.6, 1.4, zc - .35, zc - .05, .82, .86, "c8ccd4")
    for xm in (-4.4, -1.6, 1.2):
        leg(c, xm, zc - .2, .82, .04, "8a8e98")
    # menu board
    quad(f, -3.3, .1, 2.62, 3.3, zw, pal["menu"], 2.5)
    x_, y_ = pt(-1.6, 3.04, zw)
    label(f, "TODAY'S LUNCH", x_, y_, .2 * pz(zw), "fff4dc")
    for k, t in enumerate(("PIZZA", "SALAD", "SOUP")):
        x_, y_ = pt(-2.8 + k * 1.2, 2.7, zw)
        label(f, t, x_, y_, .11 * pz(zw), "f2b733", bold=False)
    # vending machines (right of the counter) + exit door
    for k, col in enumerate(("d9503f", "2f8a5a")):
        xm = 2.6 + k * 1.05
        K.box3(c, xm, xm + .95, zw - .85, zw - .05, 0, 1.85, col)
        quad(c, xm + .08, xm + .62, .7, 1.75, zw - .86, "d4ecf8", 1.5)
        for j in range(4):
            for i in range(3):
                quad(c, xm + .12 + i * .17, xm + .25 + i * .17, .8 + j * .24, .95 + j * .24, zw - .87,
                     rng.choice(("f2b733", "ef8a6b", "8fc86a", "c7b2e0", "5ab4e8")), 1)
        quad(c, xm + .68, xm + .88, 1.1, 1.5, zw - .86, dk(col, .2), 1.2)
        quad(c, xm + .1, xm + .6, .2, .4, zw - .86, "2a2a34", 1.2)
    K.door(f, 5.6, zw, 1.0, 2.1, "c99a5e", sign="EXIT")
    K.clock(f, 4.0, 2.75, zw, .2)
    if cl >= 1:
        K.poster(f, -6.0, 1.4, zw, .8, 1.0, "EAT YOUR", "9cbf7a", "GREENS")
        for k, col in enumerate(("2f6aa8", "2f8a5a", "d9a03a")):
            K.bin_(c, -6.6 + k * .5, CF_ZW - .5, col, .9, .42)
        K.pennants(f, -7, 7, 6.0, 3.42, sag=.12)
        K.vent(sk, -3, 4.0, 3.4)
        K.vent(sk, 3, 4.0, 3.4)
    if cl >= 2:
        K.plant3(c, 6.5, 8.0, 1.3, 1)
        K.poster(f, 2.6, 2.2, zw, 1.6, .5, "SCIENCE FAIR FRIDAY", "c7b2e0")
    # tables with benches. far benches (sitters face the camera) in mid; tables in fronts; near benches in mid too
    for xm, z in sorted(CF_TABLES, key=lambda t: -t[1]):
        K.bench(c, xm, z + .65, 2.5, pal["bench"], "6a6a74", back=False, dm=.32)
        fr = L.front(zy(z - .4))
        K.table(fr, xm, z, 2.6, .8, TABLE_M, pal["table"], leg_col="8a8a96")
        if not o["empty"] and cl >= 1:
            for k in range(rng.randint(1, 3)):
                _tray(fr, xm - .9 + k * .9 + rng.uniform(-.1, .1), z + rng.uniform(-.15, .1), rng)
        K.bench(c, xm, z - .65, 2.5, pal["bench"], "6a6a74", back=False, dm=.32)
    if not o["empty"]:
        r2 = random.Random(9)
        for k, xm in enumerate((-1.5, -.6, .4)):               # lunch line in the aisle at the counter
            person(L, "cafeteria", xm, zc - .75 - .05 * k, r2, face=-.5)


def _cf_marks():
    seats, floors, face, tops = {}, {}, {}, {}
    for i, (xm, z) in enumerate(CF_TABLES):
        t = f"t{i + 1}"
        for k, dx in enumerate((-.85, 0, .85)):
            seats[f"{t}_far{k + 1}"] = P2(xm + dx, SEAT_M, z + .65)
            floors[f"{t}_far{k + 1}"] = fl(z + .65)
            face[f"{t}_far{k + 1}"] = "front"
            seats[f"{t}_near{k + 1}"] = P2(xm + dx, SEAT_M, z - .65)
            floors[f"{t}_near{k + 1}"] = fl(z - .65)
            face[f"{t}_near{k + 1}"] = "back"
        tops[t] = (R(pt(xm - 1.3, TABLE_M, z - .4)[0]), R(pt(xm + 1.3, TABLE_M, z - .4)[0]), R(pt(0, TABLE_M, z - .4)[1]))
    zc = CF_ZW - 1.0
    tops["counter"] = (R(pt(-4.6, .95, zc)[0]), R(pt(1.4, .95, zc)[0]), R(pt(0, .95, zc)[1]))
    return mk(fl(4.4), dict(center=P2(0, 0, 4.4), aisle=P2(0, 0, 6.2), aisle_far=P2(0, 0, 8.0), line=P2(-.6, 0, zc - .8),
                            vending=P2(3.1, 0, CF_ZW - 1.4), front_l=P2(-2.0, 0, 3.6), front_r=P2(2.0, 0, 3.6)),
              seats=seats, seat_floors=floors, seat_face=face, tops=tops,
              doors=dict(exit=(R(pt(5.6, 0, CF_ZW)[0]), fl(CF_ZW), R(1.0 * pz(CF_ZW)), R(2.1 * pz(CF_ZW)))),
              props=dict(menu=P2(-1.6, 3.0, CF_ZW), vending1=P2(3.07, 1.2, CF_ZW - .86), vending2=P2(4.12, 1.2, CF_ZW - .86)),
              note="far-bench sitters face the camera (behind the table front layer); near-bench sitters face away (rig view='back').")


S.MARKS["cafeteria"] = _cf_marks()
S.WALK["cafeteria"] = dict(floor=[floor_poly(7, CF_ZW - .3, 1.0)],
                           block=[blockz(f"t{i + 1}", xm - 1.3, xm + 1.3, z - .85, z + .85) for i, (xm, z) in enumerate(CF_TABLES)] +
                                 [blockz("counter", -4.6, 1.4, CF_ZW - 1.4, CF_ZW), blockz("vending", 2.6, 4.7, CF_ZW - .9, CF_ZW),
                                  blockz("bins", -6.9, -5.4, CF_ZW - .55, CF_ZW)])
stage("cafeteria", pals=CF_PAL)(_cafeteria)


# ================================================================== 4. SCHOOL FRONT + BUS STOP
import la_nature as N

SF_PAL = [dict(brick="c8714f", brick2="b0604a", trim="f4ead6", roof="6a5a6a", grass=("8fc86a", "6aa04e"), road="6a6a78",
               walk="d8d2c8", shelter="5a6a7a", sign="2f6a8a", flag=("d9503f", "fff4dc", "2f6aa8")),
          dict(brick="e8d0a8", brick2="d4b888", trim="ffffff", roof="4a6a8a", grass=("9cd07a", "74ac58"), road="5f6470",
               walk="dcd8ce", shelter="3a7a6a", sign="8a3a3a", flag=("2f8a5a", "ffffff", "f2b733")),
          dict(brick="a8b8c8", brick2="8aa0b4", trim="f8f4ec", roof="5a4a5a", grass=("86c070", "62a050"), road="666672",
               walk="d4d0c8", shelter="7a5a8a", sign="2f8a5a", flag=("f2b733", "2a2a3a", "ffffff"))]
SF_SCHOOL_Z = 26.0
SF_STOP = (-6.0, 10.6)
SF_CLOSE_SCHOOL_Z = 21.0
SF_CLOSE_STOP = (-3.4, 5.3)


def _school_building(L, c, zs, pal, tod, rng, wide=16.):
    """Two-storey school: wings + taller entrance block with sign, clock, steps and doors."""
    lit = .45 if tod == "night" else (.2 if tod == "dusk" else 0)
    for a, b in ((-wide, -3.2), (3.2, wide)):
        K.facade(c, a, b, zs + 1.0, 7.5, pal["brick"], 2, trim=pal["trim"], roof=pal["roof"], rng=rng, lit=lit, win_w=1.6,
                 win_gap=1.0)
    K.facade(c, -3.4, 3.4, zs, 10.0, pal["brick2"], 2, trim=pal["trim"], roof=pal["roof"], rng=rng, lit=lit, win_w=1.3,
             win_gap=.8, ground_h=3.2)
    # pediment + sign + clock
    poly(c, [pt(-3.6, 10.0, zs - .05), pt(3.6, 10.0, zs - .05), pt(0, 11.6, zs - .05)], pal["trim"], 2)
    K.clock(c, 0, 10.6, zs - .06, .45, pal["brick2"])
    K.banner(c, 0, 3.4, zs - .1, 6.4, .7, "MAPLE HILL HIGH SCHOOL", pal["sign"], "ffffff")
    # columns + entrance doors + steps
    for xm in (-2.6, -1.0, 1.0, 2.6):
        K.box3(c, xm - .22, xm + .22, zs - 1.6, zs - 1.2, .6, 3.3, pal["trim"])
    K.box3(c, -3.0, 3.0, zs - 1.7, zs - .1, 3.3, 3.45, pal["trim"])
    for xm in (-.6, .6):
        K.door(c, xm, zs - .02, 1.1, 2.4, "8a5a3a", glass=True)
    for k in range(3):
        K.box3(c, -3.2 + k * .2, 3.2 - k * .2, zs - 2.4 + k * .3, zs - .1, k * .2, (k + 1) * .2, "e0dcd4")
    if tod in ("night", "dusk"):
        for xm in (-1.8, 1.8):
            x_, y_ = pt(xm, 2.9, zs - 1.65)
            L.light("far", x_, y_, 2.5 * pz(zs), "ffd27a", .9)
        for k in range(14):
            xm = rng.uniform(-wide + 1, wide - 1)
            hh = rng.choice((1.6, 4.4))
            x_, y_ = pt(xm, hh, zs + 1)
            if abs(xm) > 3.6 and tod == "night":
                L.light("far", x_, y_, .9 * pz(zs), "ffd98a", .7)


def _school_front(L, o):
    """School front across the road: 2-storey brick school, lawn, flagpole, far sidewalk with bus stop shelter, road,
    near sidewalk. +close = on the school-side sidewalk at the shelter. Movable layer 'bus' (school bus, OFF: +withbus)."""
    pal, tod, cl = o["pal"], o["tod"], o["clutter"]
    rng = random.Random(41)
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    close = o["variant"] == "close"

    def skyf(c_, t_):
        N.asky(c_, t_, YV, 7, sun=(1900, 150, 55) if t_ != "dusk" else (1950, 470, 70),
               clouds=[(500, 470, 760, 330), (1450, 420, 620, 260), (2250, 500, 600, 300)])
    skyf(sk, "day")
    L.sky_fn = skyf
    zs = SF_CLOSE_SCHOOL_Z if close else SF_SCHOOL_Z
    # distant trees + houses behind the school
    N.canopy(f, -60, W + 60, R(zy(60)), R(zy(60)) - 150, 3, cols=("4f8a42", "5f9e48", "6aa04e"), trunks=False)
    K.ground_band(f, zs, 200, pal["grass"][1], pal["grass"][0])
    _school_building(L, f, zs, pal, tod, rng)
    for xm, zz in ((-13, zs - 4), (12.5, zs - 4), (-7.5, zs - 3), (8, zs - 3)):
        K.tree3(f, xm, zz, 6.5, int(xm * 3), kind="round")
    K.flagpole(f, -5.5, zs - 4.5, 8.5, pal["flag"])
    if close:
        zw0, zw1 = 2.6, 6.4                                  # sidewalk
        K.ground_band(c, 6.9, zs, pal["grass"][1], pal["grass"][0])
        K.path_strip(c, -1.2, 1.2, 6.8, zs - 2.4, "e4ddd0")
        K.hedge3(c, -40, -1.4, 6.5, .8)
        K.hedge3(c, 1.4, 40, 6.5, .8)
        for xm in (-1.55, 1.55):                              # brick gate piers (no gate leaf)
            K.box3(c, xm - .2, xm + .2, 6.4, 6.8, 0, 1.3, pal["brick"])
            K.box3(c, xm - .25, xm + .25, 6.35, 6.85, 1.3, 1.4, pal["trim"])
        K.sidewalk(c, 0.5, 6.45, pal["walk"], 1.0)
        K.kerb(c, 6.45, "c8c4bc", .12, .05)
        if cl >= 1:
            K.bush3(c, -5.8, 8.0, 1.6, .9, 3, flowers=("ef8a6b", "f4a3b4", "ffffff"))
            K.bush3(c, 5.9, 8.4, 1.6, .9, 4, flowers=("f2c330", "ffffff"))
            K.bike_rack(c, 4.2, 7.4)
        sx, sz = SF_CLOSE_STOP
        K.bus_stop_sign(c, sx + 1.75, sz - .45)
        K.bus_shelter(c, sx, sz, 2.6, pal["shelter"], ad=("ef8a6b", "READ!"))
        K.streetlamp(L, "mid", 3.6, 6.0, 4.4)
        K.bin_(c, 2.2, 6.0, "4a6a5a", .8, .45)
        K.tree3(c, 6.2, 5.8, 5.5, 9, kind="round")
        if cl >= 2:
            K.hydrant(c, 4.6, 5.6)
        if not o["empty"]:
            r2 = random.Random(3)
            person(L, "school_front", -.4, 14.0, r2)
            person(L, "school_front", .7, 15.0, r2)
            person(L, "school_front", .9, 9.2, r2)
        return
    # wide: lawn, hedges, far sidewalk with the shelter, road, near sidewalk
    K.ground_band(c, 12.2, zs, pal["grass"][1], pal["grass"][0])
    K.path_strip(c, -1.4, 1.4, 12.2, zs - 2.4, "e4ddd0", 1.5)
    K.hedge3(c, -60, -1.7, 12.3, .8)
    K.hedge3(c, 1.7, 60, 12.3, .8)
    K.sidewalk(c, 9.4, 12.2, pal["walk"], 1.2)
    K.kerb(c, 9.4, "c8c4bc", .12, .05)
    K.road(c, 4.7, 9.4, pal["road"], lane_z=7.0)
    for zz in (5.3, 8.8):                                     # bus-stop zigzag / edge lines
        line(c, (pt(-60, 0, zz), pt(60, 0, zz)), "f4f0e0", 3, .7)
    K.kerb(c, 4.7, "c8c4bc", .12, .05)
    K.sidewalk(c, .5, 4.7, pal["walk"], 1.2)
    sx, sz = SF_STOP
    K.bus_stop_sign(c, sx - 2.0, sz - .6)
    K.bus_shelter(c, sx, sz, 2.6, pal["shelter"], ad=("ef8a6b", "READ!"))
    for xm in (-14, -.0 + 9, 20):
        K.streetlamp(L, "mid", xm, 10.0, 4.4)
    for xm in (-10.5, 4.5, 13.5):
        K.tree3(c, xm, 11.2, 5.5, int(xm), kind="round")
    K.bin_(c, -3.0, 10.2, "4a6a5a", .8, .45)
    if cl >= 1:
        K.hydrant(c, 2.6, 9.9)
        K.sign_post(c, 6.5, 9.9, "SCHOOL ZONE", "f2c330", 2.2, 1.6, "2a2a30")
    if cl >= 2:
        K.car_side(c, 9.5, 8.6, "5aa0c8", -1)
        K.bush3(c, -16, 12.8, 2, .9, 5, flowers=("ef8a6b", "ffffff"))
    # near sidewalk dressing (frame edges)
    K.streetlamp(L, "near", -3.5, 3.4, 4.4)
    if cl >= 1:
        K.tree3(n, 3.7, 3.25, 6.5, 2)
    if not o["empty"]:
        r2 = random.Random(5)
        person(L, "school_front", sx + .9, sz - .2, r2)
        person(L, "school_front", -.5, 16.0, r2)
        person(L, "school_front", 1.0, 18.5, r2)
    bc = L.layer("bus", off=True)
    K.school_bus(bc, -3.2, 8.0, 1)


def _sf_marks():
    sx, sz = SF_STOP
    seats = {f"stop_{k + 1}": P2(sx - .65 + k * .65, SEAT_M, sz + .3) for k in range(3)}
    m = mk(fl(4.0), dict(near_l=P2(-3.0, 0, 4.0), near_c=P2(0, 0, 3.8), near_r=P2(3.0, 0, 4.0), stop=P2(sx + 1.6, 0, sz - .4),
                         stop_l=P2(sx - 1.4, 0, sz - .5), path=P2(0, 0, 11.0), school_door=P2(0, 0, SF_SCHOOL_Z - 2.6),
                         lawn=P2(4.0, 0, 15.0)),
           seats=seats, seat_floors={k: fl(sz + .3) for k in seats},
           doors=dict(school=(R(pt(0, 0, SF_SCHOOL_Z)[0]), fl(SF_SCHOOL_Z), R(2.2 * pz(SF_SCHOOL_Z)), R(2.4 * pz(SF_SCHOOL_Z)))),
           props=dict(bus_door=(R(pt(-3.2 + 5.0 - 1.3 - .52, 0, 8.0)[0]), fl(8.0)), flag=P2(-5.5, 8.5, SF_SCHOOL_Z - 4.5)),
           road=(fl(9.4), fl(4.7)), bus_lane_z=8.0,
           variants=["close", "withbus"],
           note="Movable 'bus' layer = school bus stopped at the shelter (OFF by default: +withbus, or animate "
                "K.school_bus yourself on floor y = zy(8.0)). road = (far kerb y, near kerb y).")
    return m


def _sf_close_marks():
    sx, sz = SF_CLOSE_STOP
    seats = {f"stop_{k + 1}": P2(sx - .65 + k * .65, SEAT_M, sz + .3) for k in range(3)}
    return mk(fl(4.3), dict(center=P2(0, 0, 4.3), left=P2(-1.6, 0, 4.0), right=P2(2.0, 0, 4.2), stop=P2(sx + 2.4, 0, sz - .6),
                            gate=P2(0, 0, 6.6), path=P2(0, 0, 9.5), front=P2(.5, 0, 3.3), school_door=P2(0, 0, SF_CLOSE_SCHOOL_Z - 2.6)),
              seats=seats, seat_floors={k: fl(sz + .3) for k in seats},
              doors=dict(school=(R(pt(0, 0, SF_CLOSE_SCHOOL_Z)[0]), fl(SF_CLOSE_SCHOOL_Z), R(2.2 * pz(SF_CLOSE_SCHOOL_Z)),
                                 R(2.4 * pz(SF_CLOSE_SCHOOL_Z))),
                         gate=(R(pt(0, 0, 6.6)[0]), fl(6.6), R(2.7 * pz(6.6)), R(1.3 * pz(6.6)))),
              note="School-side sidewalk. The gap between the brick piers is an open path (no gate leaf).")


S.MARKS["school_front"] = _sf_marks()
S.MARKS["school_front+close"] = _sf_close_marks()
S.WALK["school_front"] = dict(floor=[[(-50, fl(4.75)), (2450, fl(4.75)), (2450, 1400), (-50, 1400)],
                                     [(-50, fl(12.2)), (2450, fl(12.2)), (2450, fl(9.45)), (-50, fl(9.45))],
                                     [(R(pt(-1.4, 0, 22)[0]), fl(22)), (R(pt(1.4, 0, 22)[0]), fl(22)), (R(pt(1.4, 0, 12.2)[0]), fl(12.2)),
                                      (R(pt(-1.4, 0, 12.2)[0]), fl(12.2))]],
                              road=[[(-50, fl(9.4)), (2450, fl(9.4)), (2450, fl(4.7)), (-50, fl(4.7))]],
                              block=[blockz("shelter", SF_STOP[0] - 1.4, SF_STOP[0] + 1.4, SF_STOP[1] - .3, SF_STOP[1] + .6)])
S.WALK["school_front+close"] = dict(floor=[[(-50, fl(6.4)), (2450, fl(6.4)), (2450, 1400), (-50, 1400)],
                                           [(R(pt(-1.2, 0, 15)[0]), fl(15)), (R(pt(1.2, 0, 15)[0]), fl(15)), (R(pt(1.3, 0, 6.4)[0]), fl(6.4)),
                                            (R(pt(-1.3, 0, 6.4)[0]), fl(6.4))]],
                                    block=[blockz("shelter", SF_CLOSE_STOP[0] - 1.4, SF_CLOSE_STOP[0] + 1.4, SF_CLOSE_STOP[1] - .3,
                                                  SF_CLOSE_STOP[1] + .6), blockz("bin", 2.0, 2.45, 6.0, 6.45)])
stage("school_front", pals=SF_PAL)(_school_front)
