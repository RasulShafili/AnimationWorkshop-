"""c02 TWO MONTHS EARLIER — life in the heavy house. Painters keyed by action (see shots_hh.register for the beats).
The two door-frame shots (frame_marks, frame_words, frame_unpainted) stay placeholders until door_frame_marks lands."""
import math

import cairo

import hh_kit as KT
import hh_sets as S
from hh_kit import (A, A2, I, F, HC, act, idle, talk, walking, wdx, finish, seg, ease, eout, to_reach, sit, extra,
                    dust, impact_lines, floor_crack, steel_spoon, bowl, milk_carton, H, MQ)
from sets_kit import box, oval, poly, line, label, halo, gradient
from longform25.assetlib.home import door as DOOR, armchair as ARMCHAIR

BACK = F - 40                       # people standing behind the kitchen island
ISL = F - 232                       # island top
FLASHBACK = {"omar9_walk", "omar9_flat", "omar9_nope"}
KID = .72                            # age-9 body scale (head kept bigger: headk)
KID_HEADK = 1.28


def island(k):
    S.island(k.c)


def flakes_on_shelf(k):
    S.cereal_box(k.c, *S.FLAKES_SPOT)


# ------------------------------------------------------------------ c02_n1
def cal_ins(k):
    c, p = k.c, k.p
    gradient(c, 0, 0, 2400, 1350, "f6e6bd", "f0d79f")
    for x in range(0, 2400, 46):
        line(c, ((x, 1180), (x, 1350)), "e9cf95", 2)
    box(c, 0, 1160, 2400, 24, "f6efe2", 2)
    cx, cy, w, h = 1200, 640, 900, 1000
    box(c, cx - w / 2 + 14, cy - h / 2 + 18, w, h, "d9c59a", 10)             # shadow
    box(c, cx - w / 2, cy - h / 2, w, h, "fbf6ec", 10)
    oval(c, cx, cy - h / 2 - 20, 16, 16, "8a5a3a")

    def page(title, col, xs):
        box(c, cx - w / 2, cy - h / 2, w, 170, col, 10)
        label(c, title, cx, cy - h / 2 + 88, 86, "ffffff")
        for r in range(5):
            for q in range(7):
                x0, y0 = cx - w / 2 + 40 + q * 118, cy - h / 2 + 210 + r * 150
                box(c, x0, y0, 104, 132, "efe6d4", 6)
                label(c, str(r * 7 + q + 1), x0 + 26, y0 + 24, 26, "8a7a62")
                if (r * 7 + q) in xs:
                    line(c, ((x0 + 18, y0 + 30), (x0 + 86, y0 + 112)), "c63c3c", 9)
                    line(c, ((x0 + 86, y0 + 30), (x0 + 18, y0 + 112)), "c63c3c", 9)
    page("OCTOBER", "e07b39", set(range(0, 3)))
    q = ease(seg(p, .18, .62))                                              # DECEMBER page lifts away
    if q < 1:
        c.save()
        c.translate(cx, cy - h / 2)
        c.scale(1, 1 - 1.9 * q if q < .5 else -(q - .5) * .3)
        c.translate(-cx, -(cy - h / 2))
        if q < .5:
            page("DECEMBER", "c63c3c", set(range(0, 17)))
        c.restore()


def breakfast_wide(k):
    c, t = k.c, k.t
    flakes_on_shelf(k)
    people = (("DAD", 960, 1, "neutral"), ("MOM", 1150, 1, "smile"), ("BEN", 1360, -1, "happy"), ("ROSIE", 1550, -1, "neutral"))
    rigs = {}
    for j, (who, x, d, emo) in enumerate(people):
        h = H(who)
        stir = .015 * math.sin(t * 3 + j)
        pose = A.merge(idle(k, d, emo), motion_yaw=.25 * d, look=(.3 * d, .5),
                       reach={"r" if d > 0 else "l": (d * .16, (ISL - BACK) / h - .02 + stir),
                              "l" if d > 0 else "r": (-d * .05, (ISL - BACK) / h + .01)})
        if who == "BEN" and k.p > .55:
            pose = A.merge(talk(k, d, "happy", .4), reach=pose["reach"], look=(-.5, 0))
        rigs[who] = act(k, who, x, BACK, pose)
    island(k)
    for who, x, d, _ in people:
        hx, hy = rigs[who]["hands"]["r" if d > 0 else "l"]
        bowl(c, hx + d * 6, ISL + 2, .8, "f3f0ea" if who != "ROSIE" else "f6d3e2")
        steel_spoon(c, hx, hy - 4, .7, d * .5)
    # steel jug + bread board on the island
    box(c, 1680 - 30, ISL - 90, 60, 90, "aab1ba", 8)
    box(c, 860, ISL - 14, 120, 14, "c99466", 4)


# ------------------------------------------------------------------ c02_n2
def milk_pour(k):
    c, p, t = k.c, k.p, k.t
    flakes_on_shelf(k)
    bx = 1150
    tilt = 2.0 * ease(seg(p, .05, .3))
    act(k, "ROSIE", 1500, BACK, A.merge(idle(k, -1, "neutral"), look=(-.7, .5),
                                        reach={"l": (-.16, (ISL - BACK) / H("ROSIE")), "r": (.06, (ISL - BACK) / H("ROSIE") + .02)}))
    rig = act(k, "BEN", bx, BACK, A.merge(idle(k, 1, "neutral"), motion_yaw=.55, look=(.7, .6),
                                          reach={"r": (.40, -.74), "l": (.33, -.80)}))
    island(k)
    bowl_x = bx + 250
    clang = seg(p, .38, .42)
    hop = 10 * math.sin(math.pi * seg(p, .40, .5))
    bowl(c, bowl_x, ISL + 2 - hop, 1.0)
    bowl(c, 1500 - 70, ISL + 2, .8, "f6d3e2")
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    mx, my = (lx + rx) / 2, (ly + ry) / 2
    milk_carton(c, mx, my, 1.0, tilt)
    sx, sy = mx + math.cos(tilt - math.pi / 2) * 40 + math.sin(tilt) * 10, my + math.sin(tilt - math.pi / 2) * 40
    if p > .3:                                                              # the milk: one solid white rod
        fall = ease(seg(p, .3, .4))
        top = sy + 4
        bottom = top + (ISL - 30 - top) * fall
        box(c, bowl_x - 14, top, 28, max(4, bottom - top), "fdfdfb", 12)
        line(c, ((bowl_x - 6, top + 6), (bowl_x - 6, bottom - 6)), "e3e7ee", 3)
        if clang > 0:
            impact_lines(c, bowl_x, ISL - 30, seg(p, .4, .62), 120, 10, "ffffff", 6)
    MQ.prop(c, "milk_carton", (mx, my), held_by=("BEN", "r"))


def cereal_ins(k):
    c, p, t = k.c, k.p, k.t
    gradient(c, 0, 0, 2400, 1350, "f2dcac", "e8c88e")
    box(c, 0, 900, 2400, 450, "e9e2d4", 0); line(c, ((0, 900), (2400, 900)), "d6cdb9", 6)
    # tilted box pouring from the top left (blue sleeve hand)
    c.save(); c.translate(760, 250); c.rotate(-2.1)
    box(c, -150, -40, 300, 420, "c63c3c", 18); box(c, -115, 60, 230, 130, "fbf3dc", 12)
    label(c, "FLAKES", 0, 125, 48, "4a3322")
    c.restore()
    box(c, -40, 300, 640, 130, "2879dc", 60); oval(c, 600, 360, 70, 64, "1b1820")          # Ben's sleeve + fist
    # bowl
    poly(c, ((800, 760), (1600, 760), (1480, 1000), (920, 1000)), "f3f0ea")
    oval(c, 1200, 760, 400, 70, "e6e1d6")
    # flakes: round puffs at the top, flat discs well before the bowl
    n = 26
    for j in range(n):
        t0 = .03 * j
        q = (p * 1.4 - t0)
        if q <= 0:
            continue
        fall = min(1, q / .55)
        y = 280 + (735 - 280) * fall ** 1.6
        x = 880 + 80 * math.sin(j * 2.1) + (1200 + 260 * math.sin(j * 1.7) - 880) * min(1, fall * 1.3)
        flat = I.clamp(fall * 2.2)                                          # flat before half way
        if fall >= 1:
            y = 735 - (j % 9) * 6
            x = 1200 + 300 * math.sin(j * 1.7)
        ry = 26 * (1 - .82 * flat)
        rx = 26 * (1 + .9 * flat)
        oval(c, x, y, rx, ry, "e7b45a"); oval(c, x - rx * .3, y - ry * .3, rx * .35, max(2, ry * .3), "f3cf7e")


# ------------------------------------------------------------------ c02_n3
def steel_spoons(k):
    c, p, t = k.c, k.p, k.t
    flakes_on_shelf(k)
    hd = H("DAD")
    lift = ease(seg(p, .1, .4)) - ease(seg(p, .7, .95))
    drig = act(k, "DAD", 1180, BACK, A.merge(idle(k, 1, "neutral"), look=(.4, .3 - .6 * lift),
                                             reach={"r": (.20, (ISL - BACK) / hd - .03 - .20 * lift), "l": (.02, (ISL - BACK) / hd)}))
    snap = p > .62
    hr = H("ROSIE")
    rrig = act(k, "ROSIE", 1560, BACK, A.merge(idle(k, -1, "angry" if snap else "neutral"), look=(-.5, .6),
                                               reach={"l": (-.20, (ISL - BACK) / hr - .10), "r": (.05, (ISL - BACK) / hr)}))
    island(k)
    bowl(c, 1340, ISL + 2, .8)
    bowl(c, 1440, ISL + 2, .8, "f6d3e2")
    hx, hy = drig["hands"]["r"]
    steel_spoon(c, hx, hy - 6, 1.0, .6)
    MQ.prop(c, "steel_spoon", (hx, hy), held_by=("DAD", "r"))
    rx, ry = rrig["hands"]["l"]
    if not snap:
        c.save(); c.translate(rx, ry); c.rotate(-.5 - .25 * seg(p, .4, .62))
        box(c, -5, -100, 10, 100, "fbfbfb", 4); oval(c, 0, -110, 15, 20, "fbfbfb"); c.restore()
    else:                                                                   # broken: handle in hand, head falls
        c.save(); c.translate(rx, ry); c.rotate(-.5); box(c, -5, -50, 10, 50, "fbfbfb", 4); c.restore()
        q = seg(p, .62, .8)
        fy = ry - 80 + (ISL - 10 - (ry - 80)) * q ** 2
        c.save(); c.translate(rx - 60, fy); c.rotate(2 * q); box(c, -5, -40, 10, 40, "fbfbfb", 4); oval(c, 0, -50, 15, 20, "fbfbfb"); c.restore()
        impact_lines(c, rx - 30, ry - 60, seg(p, .62, .75), 50, 6, "ffffff", 4)


def plastic_snap(k):
    c, p = k.c, k.p
    gradient(c, 0, 0, 2400, 1350, "f2dcac", "e8c88e")
    box(c, 0, 1000, 2400, 350, "e9e2d4", 0)
    box(c, 1500, 560, 1000, 230, "ee7fb0", 100)                             # pink sleeve from the right
    box(c, 1500, 560, 40, 230, "d9649a", 10)
    oval(c, 1420, 670, 120, 105, "1b1820"); oval(c, 1390, 630, 30, 18, "4a4555")
    bend = .45 * ease(seg(p, .1, .55))
    snap = p > .55
    hx, hy = 1330, 690                                                      # handle from the fist to the left
    mid = (hx - 200, hy + 40 * bend)
    line(c, ((hx, hy), mid), "fbfbfb", 34)
    if not snap:
        tip = (mid[0] - 200 * math.cos(bend), mid[1] + 200 * math.sin(bend))
        line(c, (mid, tip), "fbfbfb", 34)
        hx2, hy2, rot = tip[0] - 60, tip[1] + 10, bend
    else:
        q = seg(p, .55, .85)
        tip = (mid[0] - 40 - 80 * q, mid[1] + 600 * q * q)
        line(c, ((tip[0] + 150, tip[1] - 20), tip), "fbfbfb", 34)
        hx2, hy2, rot = tip[0] - 60, tip[1] + 10, bend + 2.5 * q
    c.save(); c.translate(hx2, hy2); c.rotate(rot)
    oval(c, 0, 0, 80, 50, "fbfbfb"); oval(c, 0, -4, 62, 32, "eeeeee")
    oval(c, 0, -14, 40, 12, "e7b45a")                                       # the one (flat) cornflake
    c.restore()
    if snap:
        impact_lines(c, mid[0], mid[1], seg(p, .55, .72), 120, 9, "ffffff", 7)


# ------------------------------------------------------------------ c02_n4 / c02_r1 (upstairs)
def bath_door(k, open_):
    c = k.c
    x = S.BATH_DOOR_X
    box(c, x - 132, S.SEAM - 540, 264, 540, "3d5f79", 4)                    # bathroom behind the door: tiles
    for yy in range(int(S.SEAM - 520), S.SEAM, 40):
        line(c, ((x - 128, yy), (x + 128, yy)), "5a7f9a", 2)
    if open_ > .05:                                                         # hail-like shower streaks inside
        for j in range(18):
            sx = x - 110 + (j * 37) % 220
            sy = S.SEAM - 500 + ((k.t * 2400 + j * 97) % 420)
            line(c, ((sx, sy), (sx - 4, sy + 34)), "dceaf5", 5)
    DOOR.draw(c, x, S.SEAM, S.S, 1, {"open": open_})


def steam(c, x, y, k, t, n=6):
    for j in range(n):
        q = ((t * .35 + j / n) % 1)
        c.set_source_rgba(1, 1, 1, .35 * (1 - q) * k)
        c.arc(x + 60 * math.sin(j * 2.3 + t) + q * 40, y - q * 260, 40 + 50 * q, 0, math.tau); c.fill()


def shower_door(k):
    c, p, t = k.c, k.p, k.t
    open_ = ease(seg(p, .42, .58))
    shake = 3 * math.sin(t * 60) * (1 - open_)
    c.save(); c.translate(shake, 0)
    bath_door(k, open_)
    c.restore()
    steam(c, S.BATH_DOOR_X + 40, S.SEAM - 30, 1 - .5 * open_, t)
    if open_ > .3:
        steam(c, S.BATH_DOOR_X, S.SEAM - 350, open_, t + 1.3, 8)
    q = seg(p, .55, 1.)
    if q > 0:                                                               # Rosie steps out, wet hair, walks left
        u = k.u - .55 * k.shot.duration
        h = H("ROSIE")
        x = S.BATH_DOOR_X - 40 + h * (I.walk(k.t, .8, facing=-1)["travel"] - I.walk(k.t - u, .8, facing=-1)["travel"])
        fl = S.SEAM + 25 + (F - 20 - S.SEAM - 25) * ease(q)
        act(k, "ROSIE", x, fl, walking(k, -1, .8, "angry", look=(-.6, .2)), buns="wet")


def rosie_ties(k):
    c, p, t = k.c, k.p, k.t
    bath_door(k, 1.)
    tied = p > .55
    q = math.sin(t * 9)
    rig = act(k, "ROSIE", 1350, F - 20, A.merge(idle(k, 1, "angry" if not tied else "neutral"), motion_yaw=.15, look=(.2, -.6),
                                              arms_back=True, reach={"l": (-.19, -1.0 - .02 * q), "r": (.19, -1.0 + .02 * q)}),
              buns="puff" if tied else "wet")
    if .53 < p < .75:
        hx, hy, r = rig["head"]
        I.sparkles(c, hx, hy - r, seg(p, .53, .75), 7, r * 1.6)


def rosie_glare(k):
    c, p, t = k.c, k.p, k.t
    bath_door(k, 1.)
    hr = H("ROSIE")
    act(k, "ROSIE", 1180, F - 20, A.merge(talk(k, 1, "angry", .6), look=(.8, -.1),
                                          reach={"r": (.36, -.62 + .02 * math.sin(t * 7)), "l": (-.05, -.42)}))
    act(k, "BEN", 1520, F - 20, A.merge(idle(k, -1, "smile"), look=(-.8, 0), arms_back=True,
                                        reach={"l": (-.14, -.86), "r": (.14, -.86)}))


# ------------------------------------------------------------------ c02_n5 / c02_d1 (jump + landing)
JUMP_X = 520


def jump_pose(k_, d=1):
    p = A2.hop(k_, d, height=.86, dist=0.)
    grab = seg(k_, .38, .52)
    if .3 < k_:
        near = "r" if d > 0 else "l"
        bx, by = S.FLAKES_SPOT
        h = H("BEN")
        p.pop("ra", None) if near == "r" else p.pop("la", None)
        body = (.10, p["root_y"] - 1.12)                                    # arm straight up from the body
        box_t = ((bx - JUMP_X) / h, (by - 60 - F) / h)
        q = grab if k_ < .52 else 1 - ease(seg(k_, .52, .8)) * .6
        tgt = (body[0] + (box_t[0] - body[0]) * q, max(box_t[1], body[1]) if k_ < .52 else body[1] + .45 * (1 - q))
        p["reach"] = {near: tgt}
        p["look"] = (.2, -.9)
    return p


def shelf_jump(k):
    c, p = k.c, k.p
    kk = .8 * seg(p, .04, 1.)
    has_box = kk >= .45
    if not has_box:
        flakes_on_shelf(k)
    rig = act(k, "BEN", JUMP_X, F, jump_pose(kk))
    if has_box:
        hx, hy = rig["hands"]["r"]
        S.cereal_box(c, hx, hy + 60, 1.0, .1)
        MQ.prop(c, "cereal", (hx, hy + 30), held_by=("BEN", "r"))
    act(k, "ROSIE", 1250, BACK, A.merge(idle(k, -1, "neutral"), look=(-.8, -.4)))
    island(k)


def land_crack(k):
    c, p = k.c, k.p
    kk = .8 + .2 * seg(p, 0, .4)
    amount = ease(seg(p, .08, .3))
    floor_crack(c, JUMP_X, F + 6, amount, 1.3)
    rig = act(k, "BEN", JUMP_X, F, A.merge(A2.hop(kk, 1, .86, 0.), emo="shock" if p < .6 else "blush",
                                           reach={"r": (.24, -.55)}, look=(.3, .8)))
    hx, hy = rig["hands"]["r"]
    S.cereal_box(c, hx + 20, hy + 70, 1.0, .25)
    dust(c, JUMP_X, F + 6, seg(p, .06, .7), 260, 9, "e2b28a")
    impact_lines(c, JUMP_X, F, seg(p, .06, .3), 200, 10, "fff4e0", 8)


def dad_calm(k):
    c, t = k.c, k.t
    flakes_on_shelf(k)
    hb = H("BEN")
    brig = act(k, "BEN", 1180, BACK, A.merge(idle(k, 1, "blush"), look=(.8, -.1), reach={"r": (.20, -.55)}))
    hx, hy = brig["hands"]["r"]
    S.cereal_box(c, hx, hy + 60, 1.0, .1)
    hd = H("DAD")
    drig = act(k, "DAD", 1540, BACK, A.merge(talk(k, -1, "neutral", .3), look=(-.8, -.1),
                                            reach={"r": (.02, -.62), "l": (-.18, -.52)}))
    island(k)
    floor_crack(c, 520, F + 6, 1.0, 1.3)
    mx, my = drig["hands"]["r"]
    box(c, mx - 22, my - 46, 44, 52, "e9e2d4", 8)                           # coffee mug (steel handle)
    c.set_source_rgb(*I.C("aab1ba")); c.set_line_width(6); c.arc(mx + 26, my - 22, 14, -1.4, 1.4); c.stroke()
    MQ.prop(c, "mug", (mx, my), held_by=("DAD", "r"))


# ------------------------------------------------------------------ c02_n6 / m1 (stairs)
def wedding_ins(k):
    c, p, t = k.c, k.p, k.t
    gradient(c, 0, 0, 2400, 1350, "f4dcc8", "e8c6ae")
    fx, fy, fw, fh = 560, 170, 1280, 900
    box(c, fx - 60, fy - 60, fw + 120, fh + 120, "6d4a33", 14)
    box(c, fx - 26, fy - 26, fw + 52, fh + 52, "f6efe0", 6)
    c.save(); c.rectangle(fx, fy, fw, fh); c.clip()
    sc = min(fw / 1450, fh / 1030)
    c.translate(fx - 950 * sc, fy - 120 * sc); c.scale(sc, sc)
    c.set_source_surface(_stairs_surface(), 0, 0); c.paint()
    # young Mom crawling up (laughing), young Dad cheering at the top
    i = 4 + 1.2 * seg(p, 0, 1)
    x, y = S.stair_point(int(i), i % 1)
    h = H("MOM")
    mpose = A.merge(A2.crawl(k.t, 1, .4, .55, .3), emo="laugh", mouth=.5 + .3 * abs(math.sin(t * 6)))
    act(k, "MOM", x, y, mpose)
    dx, dy = S.stair_point(10, .6)
    act(k, "DAD", dx, dy, A.merge(A.cheer(t, -1), emo="happy"))
    c.restore()
    c.set_source_rgba(.62, .45, .25, .35); c.rectangle(fx, fy, fw, fh); c.fill()


_SURF = {}


def _stairs_surface():
    if "s" not in _SURF:
        im = S.bake("stairs")
        _SURF["s"] = I.from_pil(im)
    return _SURF["s"]


def stair_walker(k, who, x, d, speed=.8, emo="smile", hold=None, **over):
    """Walk on the stairs: x travels with the gait, the floor point snaps to the tread under it."""
    xx = x + wdx(k, who, speed, d)
    fl = S.stair_top(xx)
    pose = walking(k, d, speed, emo, **over)
    if hold:
        pose = A.merge(pose, hold=hold)
        pose.pop("la", None); pose.pop("ra", None)
    return act(k, who, xx, fl, pose)


def mom_stairs(k):
    stair_walker(k, "MOM", 1860, -1, .95, "happy", hold="box", look=(-.6, .1))


def mom_mostly(k):
    c, t = k.c, k.t
    act(k, "DAD", 720, F, A.merge(idle(k, 1, "happy"), look=(.8, 0)))
    act(k, "MOM", 1000, F, A.merge(talk(k, -1, "smile", .3), look=(-.8, 0), hold="box"))


# ------------------------------------------------------------------ c02_n8 (grandpa photo insert)
def grandpa_photo(k):
    c, p, t = k.c, k.p, k.t
    gradient(c, 0, 0, 2400, 1350, "f4dcc8", "e8c6ae")
    box(c, 0, 1080, 2400, 50, "8a5a3a", 6); box(c, 0, 1130, 2400, 220, "6d4a33", 0)     # shelf
    fx, fy, fw, fh = 760, 140, 880, 940
    box(c, fx - 40, fy - 40, fw + 80, fh + 80, "6d4a33", 12); box(c, fx - 14, fy - 14, fw + 28, fh + 28, "f6efe0", 4)
    c.save(); c.rectangle(fx, fy, fw, fh); c.clip()
    gradient(c, fx, fy, fw, fh, "e9d6b8", "d8bf98")
    frame_pose = A.merge(idle(k, 1, "smile"), motion_yaw=.12, look=(.1, 0), mouth=0)
    act(k, "GRANDPA", fx + fw / 2, fy + fh + 620, frame_pose, scale=2.6, key="GRANDPA_PHOTO")
    c.restore()
    c.set_source_rgba(.75, .55, .3, .18); c.rectangle(fx, fy, fw, fh); c.fill()
    # dried flower in a small vase
    box(c, 1840, 900, 110, 180, "7d9bb0", 30)
    for j, (dx, col) in enumerate(((-30, "d48a8a"), (10, "e0b060"), (40, "c97a9a"))):
        line(c, ((1895, 905), (1895 + dx, 640 + j * 30)), "7a8a5a", 6)
        oval(c, 1895 + dx, 630 + j * 30, 30, 24, col)


# ------------------------------------------------------------------ c02_n9 / o1 (flashback: Omar age 9)
def kid(k, who, x, floor, pose):
    return act(k, who, x, floor, pose, scale=KID, headk=KID_HEADK)


def little_ben(k, x, pose):
    return kid(k, "BEN", x, F, pose)


def omar9_walk(k):
    c, p, t = k.c, k.p, k.t
    h = H("OMAR", KID)
    x = 260 + h * (I.walk(k.t, .9, facing=1)["travel"] - I.walk(k.t - k.u, .9, facing=1)["travel"])
    kid(k, "OMAR", x, F, walking(k, 1, .9, "happy", look=(.7, 0)))
    little_ben(k, 1720, A.merge(I.wave(t), motion_yaw=-.3, emo="happy", look=(-.7, 0)))


def omar9_flat(k):
    c, p, t = k.c, k.p, k.t
    h = H("OMAR", KID)
    walk_end = .32
    u = min(k.u, walk_end * k.shot.duration)
    x = 1100 + h * (I.walk(k.t - k.u + u, .9, facing=1)["travel"] - I.walk(k.t - k.u, .9, facing=1)["travel"])
    if p < walk_end:
        kid(k, "OMAR", x, F, walking(k, 1, .9, "happy", look=(.7, 0)))
    else:
        q = seg(p, walk_end, walk_end + .16)
        sq = .42 * ease(seg(p, walk_end + .1, walk_end + .2))
        c.save(); c.translate(x, F); c.scale(1, 1 - sq); c.translate(-x, -F)
        kid(k, "OMAR", x, F, A2.prone(q, 1))
        c.restore()
        dust(c, x + h * .3, F, seg(p, walk_end + .1, walk_end + .5), 220, 9, "d9c5a0")
        impact_lines(c, x + h * .3, F - 20, seg(p, walk_end + .1, walk_end + .3), 160, 10, "fff4e0", 7)
    shock = p > walk_end + .1
    little_ben(k, 1640, A.merge(A.hands_on_head(t, -1) if shock else idle(k, -1, "happy"), look=(-.8, .4)))


def omar9_nope(k):
    c, p, t = k.c, k.p, k.t
    h = H("OMAR", KID)
    x = 1100 + h * (I.walk(.32 * 8, .9)["travel"] - 0) * 0 + 150
    c.save(); c.translate(x, F); c.scale(1, .58); c.translate(-x, -F)
    pose = A.merge(A2.prone(1., 1), emo="sad", look=(.6, -.6))
    kid(k, "OMAR", x, F, pose)
    c.restore()
    r = k.rigs["OMAR"]
    hx, hy, rr = r["head"]                                                  # rig head in squashed space → world
    k.rigs["OMAR"] = dict(r, head=(hx, F - (F - hy) * .58, rr * .8))
    little_ben(k, 1600, A.merge(A.crouch(-1, "scared"), look=(-.8, .6)))


# ------------------------------------------------------------------ c02_n10 (Omar's)
def gaming(k):
    c, p, t = k.c, k.p, k.t
    for who, x, j in (("BEN", 860, 0), ("OMAR", 1250, 1)):
        laugh = (math.sin(t * 2 + j) > .4)
        pose = A.merge({"emo": "laugh" if laugh else "happy", "mouth": .5 if laugh else 0, "look": (.8, .1)})
        rig = sit(k, ARMCHAIR, who, x, F, 1, pose)
        hands = list(rig.get("hands", {}).values())
        if hands:
            mx = sum(h[0] for h in hands) / len(hands); my = sum(h[1] for h in hands) / len(hands)
            box(c, mx - 30, my - 16, 60, 26, "2b2a31", 10)
            oval(c, mx - 14, my - 4, 5, 5, "e23b3b"); oval(c, mx + 14, my - 4, 5, 5, "3fae6a")
    # game on the TV: two little karts racing
    tx, ty = 1900, S.SEAM - 330
    for j, col in enumerate(("2879dc", "3f9a55")):
        q = (t * .4 + j * .3) % 1
        box(c, tx - 230 + 440 * q, ty + 40 + j * 50, 40, 22, col, 6)


ACT = {
    "cal_ins": cal_ins, "breakfast_wide": breakfast_wide, "milk_pour": milk_pour, "cereal_ins": cereal_ins,
    "steel_spoons": steel_spoons, "plastic_snap": plastic_snap, "shower_door": shower_door, "rosie_ties": rosie_ties,
    "rosie_glare": rosie_glare, "shelf_jump": shelf_jump, "land_crack": land_crack, "dad_calm": dad_calm,
    "wedding_ins": wedding_ins, "mom_stairs": mom_stairs, "mom_mostly": mom_mostly, "grandpa_photo": grandpa_photo,
    "omar9_walk": omar9_walk, "omar9_flat": omar9_flat, "omar9_nope": omar9_nope, "gaming": gaming,
}


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "land_crack":
        cam = CM.shake(cam, u, .08 * shot.duration, 20, .35)
    if a == "milk_pour":
        cam = CM.shake(cam, u, .40 * shot.duration, 10, .3)
    if a == "omar9_flat":
        cam = CM.shake(cam, u, .42 * shot.duration, 14, .3)
    if a == "shelf_jump":
        cam = dict(cam); cam["cy"] -= 120 * math.sin(math.pi * min(1, p))
    if a == "omar9_walk":
        cam = dict(cam); cam["cx"] += 260 * p
    return cam
