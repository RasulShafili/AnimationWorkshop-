"""City arena with the glass roof (53 shots).  lp_arena = from the grass over eight lanes to the stand; +high = the whole hall from above
(the rows on the grass); +roof = looking up; lp_stand = front rows, aisle and concourse from close, glass low overhead.
Roof: whole by default; +withcrack = one thin line; +withhole = broken like a star. Falling glass is alive: extra=dict(glass=u), u 0 (at the roof)
.. 1 (landed); in a stopped key u is .55 unless given. extra=dict(board=[names]) = lines of the scoreboard, clock= text."""
import math
import random

from lp_kit import *
from lp_kit import LANE, SEAT, BRICK, CREAM, TEAL, TEAL2, TEAL3
import la_acting as A
import la_cast as C
import la_moves as M

CA = Cam(560, 3.2, 1000)                                # grass level
CH = Cam(420, 9.0, 1000)                                # high corner of the hall
CR_ = Cam(1180, 1.6, 900)                               # looking up
CT = Cam(640, 2.35, 1088)                               # in front of the front rows
G = {"": 5.2, "high": 17.0, "roof": 5.2}                   # near edge of lane 8 per camera
ROWS, DEP, RISE, H0 = 14, .85, .50, 1.15
BX, BR = 6.6, 10                                         # the block under the falling roof: |x| < BX, rows 0..BR-1 (200 people)
AIS = (-21.6, -14.4, -7.2, 0., 7.2, 14.4, 21.6)
NAMES8 = ("VEGA", "STONE", "KIM", "ADLER", "ROCA", "DIALLO", "NOVAK", "BEN")


def lane_z(i, var=""):
    return G[var] + (8 - i + .5) * LANE


def s0(var):
    return G[var] + 8 * LANE + 2.0                       # front wall of the stand


def roof_h(z, zb, he=14.5, rise=5.5, span=46.):
    u = min(1., max(0., (zb + 1 - z) / span))
    return he + rise * math.sin(math.pi * u)


def lattice(c, pts0, pts1, col, w):
    """truss: two chords and the zigzag between them"""
    line(c, pts0, col, w); line(c, pts1, col, w * .8)
    for i in range(len(pts0) - 1):
        a, b = (pts0[i], pts1[i + 1]) if i % 2 else (pts1[i], pts0[i + 1])
        line(c, (a, b), col, w * .45)


def hole_pts(cx, cz, rx, rz, hf, seed=5, n=11):
    rng = random.Random(seed); out = []
    for i in range(2 * n):
        a = math.pi * i / n; r = (1.0 if i % 2 == 0 else .52) * rng.uniform(.82, 1.12)
        x, z = cx + rx * r * math.cos(a), cz + rz * r * math.sin(a); out.append(K.pt(x, hf(z), z))
    return out


def glass_roof(L, zb, zf, xw, hf, hole, dx=6., dz=2.6, tod="night", lamps=True):
    """arched glass roof: panes, purlins, white trusses running toward us; layers crack and hole. hole = (x, z, rx, rz)"""
    f = L.ctx["far"]
    zs = []; z = zb + 1
    while z > zf:
        zs.append(z); z -= dz
    zs.append(zf)
    n = int(xw / dx)
    # panes
    rng = random.Random(8)
    tint = "bfe0ee" if tod == "day" else "8fb4d8"
    for i in range(-n, n):
        for a, b in zip(zs, zs[1:]):
            q = [K.pt(i * dx, hf(a), a), K.pt((i + 1) * dx, hf(a), a), K.pt((i + 1) * dx, hf(b), b), K.pt(i * dx, hf(b), b)]
            if max(p[1] for p in q) < -30 or min(p[0] for p in q) > W + 40 or max(p[0] for p in q) < -40:
                continue
            poly(f, q, tint, 0, rng.uniform(.10, .20), out=False)
            if rng.random() < .30:                                       # reflections
                m = lambda u, v: (q[0][0] + (q[1][0] - q[0][0]) * u + (q[3][0] - q[0][0]) * v, q[0][1] + (q[3][1] - q[0][1]) * v)
                poly(f, [m(.15, .1), m(.32, .1), m(.55, .9), m(.35, .9)], "ffffff", 0, .10, out=False)
    white, sh = "eef2f4", "9fb0bd"
    for z in zs:
        p = K.pz(z); line(f, (K.pt(-xw, hf(z), z), K.pt(xw, hf(z), z)), sh, max(2, .09 * p)); line(f, (K.pt(-xw, hf(z), z), K.pt(xw, hf(z), z)), white, max(1.2, .05 * p))
    for i in range(-n, n + 1):                                            # glazing bars and big trusses
        pts = [K.pt(i * dx, hf(z), z) for z in zs]
        lo = [K.pt(i * dx, hf(z) - 1.0, z) for z in zs]
        ink_ = dk(sh, .1)
        for (a, b), (la, lb), z in zip(zip(pts, pts[1:]), zip(lo, lo[1:]), zs[1:]):
            w = max(2.5, .15 * K.pz(z)); line(f, (a, b), ink_, w * 1.3); line(f, (a, b), white, w * .8); line(f, (la, lb), ink_, w * 1.2); line(f, (la, lb), white, w * .7)
        for k in range(len(pts) - 1):
            a, b = (pts[k], lo[k + 1]) if k % 2 else (lo[k], pts[k + 1]); line(f, (a, b), white, max(1.5, .06 * K.pz(zs[k + 1])))
        mid = [K.pt((i + .5) * dx, hf(z), z) for z in zs]; line(f, mid, sh, 2.2)
        if lamps:
            for k in range(1, len(zs) - 1, 2):
                q = lo[k]; p = K.pz(zs[k])
                if -60 < q[0] < W + 60 and -20 < q[1] < H:
                    line(f, (q, (q[0], q[1] + .35 * p)), "4a5664", max(2, .05 * p)); S.box(f, q[0] - .42 * p, q[1] + .3 * p, .84 * p, .34 * p, "3c4858", 3, 1.4); oval(f, q[0], q[1] + .64 * p, .34 * p, .10 * p, "fffbe6", 1, out=False)
                    if tod != "day":
                        L.light("far", q[0], q[1] + .66 * p, 2.6 * p, "fff2cc", .6)
    # crack: one thin line through the panes above the front rows
    hx, hz, rx, rz = hole
    cr = L.layer("crack", under=True, off=True)
    rng = random.Random(3); path = []
    for i in range(15):
        u = i / 14; path.append(K.pt(hx - rx * .95 + 1.9 * rx * u, hf(hz + rng.uniform(-.28, .28) * rz), hz + rng.uniform(-.28, .28) * rz))
    line(cr, path, "ffffff", 5); line(cr, path, "cfeaff", 2)
    for i in range(2, 13, 2):
        a = path[i]; an = rng.uniform(0, math.tau); r = rng.uniform(30, 90); line(cr, (a, (a[0] + r * math.cos(an), a[1] + r * .5 * math.sin(an))), "ffffff", 2.5, .9)
    # hole: the night sky without glass, white jagged edge, bent bars, long cracks
    ho = L.layer("hole", under=True, off=True)
    sk = R.SKIES[tod if tod in R.SKIES else "night"]
    pts = hole_pts(hx, hz, rx, rz, hf)
    ys = [q[1] for q in pts]
    g = cairo.LinearGradient(0, min(ys), 0, max(ys)); g.add_color_stop_rgb(0, *I.C(dk(sk[0], .25) if tod != "day" else sk[0])); g.add_color_stop_rgb(1, *I.C(sk[1]))
    ho.new_path()
    for q in pts:
        ho.line_to(*q)
    ho.close_path(); ho.set_source(g); ho.fill_preserve(); ho.set_source_rgba(1, 1, 1, .95); ho.set_line_width(7); ho.set_line_join(cairo.LINE_JOIN_ROUND); ho.stroke()
    clipped(ho, pts)
    for _ in range(46):
        r = rng.choice((1.3, 1.8, 2.6)); oval(ho, rng.uniform(min(q[0] for q in pts), max(q[0] for q in pts)), rng.uniform(min(ys), max(ys)), r, r, "ffffff", 1, rng.uniform(.5, 1) if tod != "day" else 0, out=False)
    ho.restore()
    cxs, cys = sum(q[0] for q in pts) / len(pts), sum(ys) / len(ys)
    for i, q in enumerate(pts):
        if i % 2 == 0:                                                    # cracks run on through the whole panes
            d = (q[0] - cxs, q[1] - cys); e = [q]
            for k in range(1, 4):
                e.append((q[0] + d[0] * .16 * k + rng.uniform(-12, 12), q[1] + d[1] * .16 * k + rng.uniform(-7, 7)))
            line(ho, e, "ffffff", 3.2, .95)
        else:
            nx = pts[(i + 1) % len(pts)]; poly(ho, [q, (q[0] * .9 + nx[0] * .1, q[1] * .9 + nx[1] * .1), ((q[0] * .8 + cxs * .2), (q[1] * .8 + cys * .2))], "d8f0fb", 2, .85)
    for s in (-1, 1):                                                     # snapped purlins hang into the hole
        a = K.pt(hx + s * rx * .9, hf(hz), hz); b = K.pt(hx + s * rx * .42, hf(hz) - .9, hz); p = K.pz(hz)
        line(ho, (a, ((a[0] + b[0]) / 2, a[1] + (b[1] - a[1]) * .25), b), "dfe7ec", max(4, .11 * p))


# ------------------------------------------------------------------ the bowl
def spots(var="", x0=-42, x1=42, r0=0, r1=ROWS, step=.56, cam=None, aisle=.75, seed=0):
    """seats of the big stand: dict(x, y = step, h = 1.40 m in px, row, xm, z, hm)"""
    cam = cam or {"": CA, "high": CH}[var]
    rnd, out, S0 = random.Random(seed), [], s0(var)
    for k in reversed(range(r0, r1)):
        z, h = S0 + .15 + k * DEP, H0 + k * RISE
        n = int((x1 - x0) / step)
        for i in range(n):
            xm = x0 + (i + .5) * (x1 - x0) / n
            if any(abs(xm - a) < aisle for a in AIS):
                continue
            x, y = cam.pt(xm, h, z)
            if -40 < x < W + 40:
                out.append(dict(x=x, y=y, h=1.40 * cam.pz(z), row=ROWS - 1 - k, i=i, xm=xm, z=z, hm=h, k=k))
    return out


def in_block(s):
    return abs(s["xm"]) < BX and s["k"] < BR


def block_spots(var=""):
    """the seats under the falling roof (200 places): CR.Seated(key, block_spots(var), "gasp") with gone=..."""
    return [s for s in spots(var) if in_block(s)]


def stand_big(L, var):
    c = L.ctx["mid"]; S0 = s0(var); zb = S0 + ROWS * DEP; top = H0 + ROWS * RISE; X = 53
    f = L.ctx["far"]
    K.quad(f, -X - 8, X + 8, 0, roof_h(zb + 1, zb) + .1, zb + 1, "e6dcc6", 1)                   # back wall
    K.quad(f, -X - 8, X + 8, top + 3.2, top + 4.0, zb + .95, TEAL, 1.4)
    for i in range(-14, 15):
        K.quad(f, i * 2.6 - .10, i * 2.6 + .10, top, roof_h(zb + 1, zb), zb + .93, "d3c6aa", 1)
    for i in range(-13, 13):                                                     # doors of the upper walk
        if i % 4 == 0:
            K.quad(f, i * 2.6 + .5, i * 2.6 + 2.1, top - .1, top + 2.2, zb + .92, "4a5a62", 1.4); q = K.pt(i * 2.6 + 1.3, top + 2.35, zb + .9); R.plate(f, i * 2.6 + 1.3, top + 2.3, zb + .9, 1.3, .5, "EXIT", "3aa06a", "2c5a44")
    for k in reversed(range(ROWS)):
        z, h = S0 + k * DEP, H0 + k * RISE
        K.quad(c, -X, X, h - RISE if k else 0, h, z, "d9ccb0" if k % 2 else "d2c4a6", 0, out=False); K.hquad(c, -X, X, z, z + DEP, h, "efe5cf", 0, out=False)
        line(c, (K.pt(-X, h, z), K.pt(X, h, z)), "b9ab8c", 1.4)
        p = K.pz(z + .4)
        for i in range(150):                                          # seats: shell and pan
            xm = -42 + (i + .5) * .56
            if any(abs(xm - a) < .75 for a in AIS):
                continue
            x, y = K.pt(xm, h, z + .42)
            if not -30 < x < W + 30:
                continue
            col = (TEAL, "35988f", "2a827c")[(i * 5 + k * 3) % 3]
            S.box(c, x - .24 * p, y - .66 * p, .48 * p, .46 * p, col, .09 * p, 1.1); S.box(c, x - .25 * p, y - .30 * p, .50 * p, .10 * p, dk(col, .12), .04 * p, 1)
        for a in AIS:                                                              # stairs
            K.quad(c, a - .62, a + .62, h - RISE if k else 0, h - RISE / 2, z - DEP / 2 if k else z, "f1e8d2", 1); K.hquad(c, a - .62, a + .62, z - DEP / 2, z, h - RISE / 2, "fbf4e2", 1) if k else None
            K.quad(c, a - .62, a + .62, h - RISE / 2 if k else 0, h, z, "f1e8d2", 1); K.hquad(c, a - .62, a + .62, z, z + DEP / 2, h, "fbf4e2", 1)
            line(c, (K.pt(a - .62, h, z), K.pt(a + .62, h, z)), "f0c23c", max(1.6, .06 * K.pz(z)))
    # front wall with boards, rail
    z = S0 - .55
    K.hquad(c, -X, X, z, S0, H0, "efe5cf", 1); x0, y0, x1, y1 = K.quad(c, -X, X, 0, H0, z, "f6eeda", 1.6); p = K.pz(z)
    words = ("CITY FINAL", "star", "RUN!", "star", "CITY FINAL", "star", "100 M", "star", "CITY FINAL")
    for i, w_ in enumerate(words):
        a = -22.4 + i * 5.0; K.quad(c, a, a + 4.8, .14, H0 - .22, z - .01, (TEAL, CRIM, "f2b733")[i % 3], 1.4)
        q = K.pt(a + 2.4, .38, z - .02)
        R.star(c, q[0], q[1] - .16 * p, .32 * p, "fff8e6", 1.2) if w_ == "star" else R.fit(c, w_, q[0], q[1], 4.0 * p, .56 * p, "fff8e6")
    f2 = L.front(CA.zy(z) if var == "" else CH.zy(z))
    for h in (H0 + .42, H0 + .86):
        line(f2, (K.pt(-X, h, z), K.pt(X, h, z)), "f4f6f6", max(2, .05 * p))
    for i in range(-26, 27):
        line(f2, (K.pt(i * 1.2, H0, z), K.pt(i * 1.2, H0 + .86, z)), "f4f6f6", max(1.6, .04 * p))
    return zb, top


def spectator(c, who, state, x, y, h, ph, sit, d):
    # Reuse a single sprite size and mirror at paint time across the distant rows.
    c.save(); c.translate(x, y); c.scale(d * h / 96, h / 96)
    A.member(c, who, state, 0, 0, 96, 0, sit, 1); c.restore()


def people_big(L, var):
    """baked spectators in two halves (crowd_a, crowd_b) that breathe against each other, block (the 200), and all on their feet (up_a, up_b)"""
    rnd = random.Random(4); names = C.crowd(40, 5, ("teen", "adult", "elder", "kid"))
    off = {"block": False, "crowd_a": False, "crowd_b": False, "up_a": True, "up_b": True}
    ls = {k: L.layer(k, off=v) for k, v in off.items()}
    zf = (CA if var == "" else CH).zy(s0(var) - .55) - 4
    R.LAYER_Z["lp_arena"] = dict.fromkeys(ls, zf)
    for s in spots(var):
        who = names[rnd.randrange(40)]; H_ = s["h"] * M.SOFA_SEAT("BEN") / M.SOFA_SEAT(who); d = 1 if s["x"] < W / 2 else -1
        lay = "crowd_" + "ab"[(s["i"] + s["row"]) % 2]
        if rnd.random() < .93:
            st = ("watch", "smile", "cheer", "clap", "watch", "film", "laugh", "smile")[names.index(who) % 8]
            spectator(ls["block" if in_block(s) else lay], who, st, s["x"], s["y"], H_, rnd.random() * 3, True, d)
        spectator(ls["up_" + lay[-1]], who, ("cheer", "clap", "cheer", "laugh")[names.index(who) % 4], s["x"], s["y"], 1.40 / 1.45 * s["h"] * C.height(who) / C.height("BEN"), rnd.random() * 3, False, d)


def board_frame(L, zb, var):
    """the hanging scoreboard; its picture is alive (board)"""
    c = L.ctx["mid"]; z = zb - 1.5; x0, x1, h0, h1 = BOARD[var]
    for x in (x0 + 1, x1 - 1):
        line(c, (K.pt(x, h1, z), K.pt(x, roof_h(z, zb) - .8, z)), "6a7886", max(3, .10 * K.pz(z)))
    K.box3(c, x0 - .35, x1 + .35, z, z + .8, h0 - .35, h1 + .35, "3b4654", lw=2.4); K.quad(c, x0, x1, h0, h1, z - .01, "14202c", 2)


BOARD = {"": (-6.2, 6.2, 9.6, 14.0), "high": (-6.2, 6.2, 9.4, 14.0)}


def grass_in(c, z0, z1):
    grass(c, z0, z1, "7fc466", "5fae52", 4, 420, 1.8)


@stage("lp_arena", tod="night")
def _arena(L, o):
    """City arena under a glass roof: eight red lanes, big teal stand, scoreboard, grass infield. +high = whole hall from above, +roof = looking up."""
    tod, var = o["tod"], o["variant"]
    if var == "roof":
        return look_up(L, o)
    cam = CH if var == "high" else CA
    with cam.on():
        R.sky_layer(L, tod, cam.yv, seed=21, sun=(lambda t: (1650, 110, 40) if t != "dusk" else (1900, 300, 60)), clouds=((500, 260, 520, 150), (1900, 300, 600, 170)))
        zb = s0(var) + ROWS * DEP
        hf = lambda z: roof_h(z, zb)
        glass_roof(L, zb, 6.5 if var == "" else 9, 48, hf, (0, s0(var) + (8.6 if not var else 4.5), 7.4, 4.2), tod=tod)
        c = L.ctx["mid"]
        g0 = G[var]; zf = g0 + 8 * LANE
        K.ground_band(c, 1.6, s0(var) - .5, "d8cdb6", "d8cdb6")
        for k in range(-30, 31):
            line(c, (K.pt(k * 1.5, 0, zf + .2), K.pt(k * 1.5, 0, s0(var) - .55)), "c4b89e", 1.4)
        stand_big(L, var); board_frame(L, zb, var)
        lanes_side(c, g0, -50, 50)
        for z in (g0 - .10, zf + .10):
            fquad(c, -50, 50, z - .07, z + .07, "f8f2e4")
        fquad(c, FX - .07, FX, g0, zf, WHITE)
        for i in range(2):
            for j in range(32):
                z = g0 + 8 * LANE * j / 32; fquad(c, FX + i * .28, FX + (i + 1) * .28, z, z + 8 * LANE / 32, "fdfbf6" if (i + j) % 2 else "3a3540", .95)
        for i in range(1, 9):
            floor_text(c, str(i), FX + 1.5, lane_z(i, var), .62, WHITE, .95); floor_text(c, str(i), SX - 1.4, lane_z(i, var), .62, WHITE, .95)
        fquad(c, SX - .05, SX + .05, g0, zf, WHITE)
        grass_in(c, .5 if var == "" else 1.2, g0 - .17)
        for zz in (g0 - .22, zf + .22):                                             # tape posts
            l_ = L.front(cam.zy(zz)); K.quad(l_, FX - .05, FX + .05, 0, 1.25, zz, "fdfbf6", 2); K.quad(l_, FX - .05, FX + .05, .8, 1.0, zz, CRIM, 1.4); K.quad(l_, FX - .16, FX + .16, 0, .05, zz, "6a7480", 1.4)
        l_ = L.front(cam.zy(zf + .8))                                                # photo-finish camera tower, tunnel box
        K.box3(l_, FX + .2, FX + 1.2, zf + .6, zf + 1.3, 0, 1.5, "f4ead2", lw=2); K.quad(l_, FX + .3, FX + 1.1, .9, 1.35, zf + .59, NAVY, 1.4); q = K.pt(FX + .7, 1.12, zf + .58); p = K.pz(zf + .6)
        oval(l_, q[0], q[1], .15 * p, .15 * p, "9fd0e6", 1.6); oval(l_, q[0], q[1], .07 * p, .07 * p, "1c2430", 1)
        if o["clutter"] and var == "":
            zc = g0 - .8
            for x in (-4.4, 5.0):
                import sets_campus
                sets_campus.cone(L.front(cam.zy(zc)), x, zc)
        people_big(L, var)
        if tod in ("night", "storm"):
            R.warm_night(L, (.80, .80, .93), (3, 5, 14))
            for x in (-14, 0, 14):
                u, v = K.pt(x, 0, g0 + 4); L.light("mid", u, v, 620, "fff0d0", .40)
        else:
            R.home_grade(L, tod)


S.NATIVE |= {"lp_arena", "lp_stand"}
FX, SX = 3.4, -3.6


def look_up(L, o):
    """LOW: the roof above the front rows, floodlit edge of the stand at the bottom"""
    tod = o["tod"]
    with CR_.on():
        R.sky_layer(L, tod, 1180, seed=23, sun=(lambda t: (700, 260, 52)), clouds=((520, 760, 620, 190), (1900, 640, 640, 200)))
        zb = 21.; hf = lambda z: roof_h(z, zb, 11.5, 5.0, 34.)
        glass_roof(L, zb, 5.2, 30, hf, (0, 14.2, 5.2, 3.6), 3.4, 2.2, tod)
        f, c = L.ctx["far"], L.ctx["mid"]
        K.quad(f, -40, 40, 0, hf(zb + 1), zb + 1, "e6dcc6", 1); K.quad(f, -40, 40, 8.6, 9.4, zb + .95, TEAL, 1.6)
        for i in range(-12, 13):
            K.quad(f, i * 2.6 - .1, i * 2.6 + .1, 0, hf(zb + 1), zb + .94, "d3c6aa", 1)
        for k in reversed(range(9)):
            z, h = 14.0 + k * .7, 2.4 + k * .55
            K.quad(c, -40, 40, 0, h, z, "d9ccb0", 1); p = K.pz(z + .3)
            for i in range(-48, 48):
                x, y = K.pt((i + .5) * .62, h, z + .3)
                if -30 < x < W + 30 and abs((i + .5) * .62) > .7:
                    S.box(c, x - .24 * p, y - .66 * p, .48 * p, .46 * p, (TEAL, "35988f", "2a827c")[(i * 5 + k * 3) % 3], .09 * p, 1.2)
        rnd = random.Random(2); names = C.crowd(40, 5, ("teen", "adult", "elder", "kid")); cr = L.layer("crowd_a")
        for k in reversed(range(9)):
            z, h = 14.0 + k * .7, 2.4 + k * .55
            for i in range(-30, 30):
                x, y = K.pt((i + .5) * .66, h, z)
                if -30 < x < W + 30 and abs((i + .5) * .66) > .7 and rnd.random() < .9:
                    who = names[rnd.randrange(40)]; spectator(cr, who, rnd.choice(("gasp", "watch", "gasp", "cheer")), x, y, 1.40 * K.pz(z), rnd.random() * 3, True, rnd.choice((1, -1)))
        if tod in ("night", "storm"):
            R.warm_night(L, (.80, .80, .93), (3, 5, 14))
        else:
            R.home_grade(L, tod)


# ------------------------------------------------------------------ close: front rows
TR, TD, TRISE, TH0, TZ = 8, .98, .44, .42, 7.2            # rows, depth, rise, height of row 0, z of row 0
TA = (-3.55, 4.45)                                       # aisles
TSTEP = .78                                             # seat pitch


def t_row(k):
    return TZ + k * TD, TH0 + k * TRISE


def near_spots(r0=0, r1=TR, x0=-9.0 - 10 * TSTEP, x1=9.0 + 10 * TSTEP):
    """seats of lp_stand: CR.Seated("arena_stand", near_spots(), "gasp")"""
    out = []
    for k in reversed(range(r0, r1)):
        z, h = t_row(k); n = int((x1 - x0) / TSTEP)
        for i in range(n):
            xm = x0 + (i + .5) * TSTEP
            if any(abs(xm - a) < .98 for a in TA):
                continue
            x, y = CT.pt(xm, h, z + .12)
            if -120 < x < W + 120:
                out.append(dict(x=x, y=y, h=1.40 * CT.pz(z + .12), row=TR - 1 - k, i=i, xm=xm, z=z + .12, hm=h, k=k))
    return out


@stage("lp_stand", tod="night")
def _stand(L, o):
    """Front rows of the arena stand from the concourse: single teal seats, two aisles with steps, glass roof low above. People separate (near_spots)."""
    tod = o["tod"]
    with CT.on():
        f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
        R.sky_layer(L, tod, 640, seed=25, sun=(lambda t: (420, 90, 40)), clouds=((400, 250, 520, 150), (1800, 230, 560, 160)))
        zb = TZ + TR * TD + 1.0; top = t_row(TR - 1)[1]
        hf = lambda z: roof_h(z, zb, 7.6, 3.2, 22.)
        glass_roof(L, zb, 4.2, 22, hf, (.4, 14.3, 4.6, 2.6), 3.4, 1.9, tod)
        K.quad(f, -24, 24, 0, hf(zb + 1), zb + 1, "e6dcc6", 1); K.quad(f, -24, 24, top + 2.4, top + 2.9, zb + .95, TEAL, 1.6)
        for i in range(-9, 10):
            K.quad(f, i * 2.4 - .08, i * 2.4 + .08, top, hf(zb + 1), zb + .94, "d3c6aa", 1)
        for x in (-6.8, 1.0, 8.2):
            K.quad(f, x - .75, x + .75, top, top + 1.95, zb + .92, "46565e", 2); K.quad(f, x - .02, x + .02, top, top + 1.95, zb + .91, "2c3a42", 1); R.plate(f, x, top + 2.0, zb + .9, .9, .32, "EXIT", "3aa06a", "2c5a44")
        for x, w_ in ((-3.4, "CITY FINAL"), (4.6, "CITY FINAL")):
            K.quad(f, x - 1.7, x + 1.7, top + 1.15, top + 1.95, zb + .9, CRIM, 2); q = K.pt(x, top + 1.38, zb + .89); R.fit(f, w_, q[0], q[1], 3 * K.pz(zb), .5 * K.pz(zb), "fff8e6")
        for k in reversed(range(TR)):
            z, h = t_row(k)
            lay = L.front(CT.pt(0, h, z + .12)[1] - 3) if k < TR - 1 else c        # seats of row k cover the shins of row k+1
            X = 14
            K.quad(lay, -X, X, h - TRISE if k else 0, h, z - .10, "dccfb2" if k % 2 else "d5c7a8", 0, out=False); K.hquad(lay, -X, X, z - .10, z + TD - .1, h, "f0e6d0", 0, out=False)
            line(lay, (K.pt(-X, h, z - .10), K.pt(X, h, z - .10)), "b3a584", 2)
            p = K.pz(z + .44)
            for i in range(-10, int(18 / TSTEP) + 10):
                xm = -9.0 + (i + .5) * TSTEP
                if any(abs(xm - a) < .98 for a in TA):
                    continue
                x, y = K.pt(xm, h, z + .44)
                col = (TEAL, "35988f", "2a827c")[(i * 5 + k * 3) % 3]
                for s in (-1, 1):
                    line(lay, ((x + s * .16 * p, y), (x + s * .16 * p, y - .22 * p)), "5a6672", max(3, .035 * p))
                S.box(lay, x - .33 * p, y - .74 * p, .66 * p, .54 * p, col, .12 * p, 2.2); S.box(lay, x - .26 * p, y - .66 * p, .52 * p, .10 * p, lt(col, .16), .05 * p, .1)
                pf = K.pz(z + .16); xf, yf = K.pt(xm, h + SEAT, z + .16); xr, yr = K.pt(xm, h + SEAT, z + .42)
                poly(lay, [(xr - .30 * p, yr), (xr + .30 * p, yr), (xf + .30 * pf, yf), (xf - .30 * pf, yf)], lt(col, .10), 2); S.box(lay, xf - .30 * pf, yf, .60 * pf, .07 * pf, dk(col, .18), 3, 1.8)
                if k < 3 and 0 <= i < 23:
                    S.box(lay, x - .07 * p, y - .60 * p, .14 * p, .09 * p, "fff8e6", 3, .8); R.fit(lay, str(i + 1), x, y - .525 * p, .12 * p, .075 * p, INK)
            for a in TA:                                                          # aisle steps + yellow edges + handrail
                zz, hh = z - .10, h
                K.quad(lay, a - .68, a + .68, hh - TRISE if k else 0, hh - TRISE / 2, zz - TD / 2 if k else zz - .4, "e9dec5", 1.8); K.hquad(lay, a - .68, a + .68, zz - TD / 2 if k else zz - .4, zz, hh - TRISE / 2, "fbf4e2", 1.6)
                K.quad(lay, a - .68, a + .68, hh - TRISE / 2, hh, zz, "e9dec5", 1.8); K.hquad(lay, a - .68, a + .68, zz, zz + TD / 2, hh, "fbf4e2", 1.6)
                for zq, hq in ((zz - TD / 2 if k else zz - .4, hh - TRISE / 2), (zz, hh)):
                    line(lay, (K.pt(a - .68, hq, zq), K.pt(a + .68, hq, zq)), "f0c23c", max(3, .05 * K.pz(zq)))
        # concourse
        z1 = TZ - .50
        K.ground_band(c, .5, TZ, "e2d6bd", "d2c4a8")
        for k in range(-8, 9):
            line(c, (K.pt(k * 1.4, 0, z1), K.pt(k * 1.4, 0, 1.5)), "bfb193", 2)
        for z in (3.6, 5.2):
            line(c, (K.pt(-14, 0, z), K.pt(14, 0, z)), "bfb193", 2)
        fquad(c, -14, 14, 4.55, 4.75, TEAL); fquad(c, -14, 14, 4.85, 4.90, TEAL)
        if o["clutter"]:                                                          # dropped things, bin (never in Ben's running lane z 5..6)
            K.bin_(L.front(CT.zy(6.5)), -8.0, 6.5, "e0a05a", .7, .5)
            for x, z in ((-5.4, 6.3), (2.2, 6.35), (6.7, 6.25)):
                u, v = K.pt(x, 0, z); p = K.pz(z); S.box(c, u - .06 * p, v - .17 * p, .12 * p, .17 * p, CRIM, 3, 1.6); rect(c, u - .055 * p, v - .12 * p, .11 * p, .03 * p, "fff8e6")
        # rail in front of the camera
        zr = 2.55
        for h in (.98,):
            line(n, (K.pt(-4, h, zr), K.pt(4, h, zr)), "8fa3a8", 26); line(n, (K.pt(-4, h, zr), K.pt(4, h, zr)), "eef4f4", 15)
        if tod in ("night", "storm"):
            R.warm_night(L, (.80, .80, .93), (3, 5, 14))
            for x in (-5, 1, 7):
                u, v = K.pt(x, 0, 5.4); L.light("mid", u, v, 640, "fff0d0", .42)
        else:
            R.home_grade(L, tod)


# ------------------------------------------------------------------ alive: glass, board, tape
def shard(c, x, y, r, seed, turn=0., a=1.):
    """one piece of roof glass: long irregular plate, pale, bright edge, thickness, a reflection"""
    rng = random.Random(seed)
    n = rng.choice((3, 4, 4, 5)); an0 = rng.uniform(0, math.tau) + turn; k = rng.uniform(.45, .85)
    pts = []
    for i in range(n):
        an = an0 + math.tau * (i + rng.uniform(-.22, .22)) / n; q = r * rng.uniform(.75, 1.25)
        px, py = math.cos(an) * q, math.sin(an) * q * k; ca, sa = math.cos(an0 * 1.7), math.sin(an0 * 1.7); pts.append((x + px * ca - py * sa, y + px * sa + py * ca))
    th = max(3, r * .07)
    poly(c, [(u, v + th) for u, v in pts], "5f97ba", 0, .85 * a, out=False)
    c.new_path()
    for q in pts:
        c.line_to(*q)
    c.close_path()
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    g = cairo.LinearGradient(min(xs), min(ys), max(xs), max(ys)); g.add_color_stop_rgba(0, *I.C("f4fcff"), .92 * a); g.add_color_stop_rgba(.5, *I.C("bfe3f2"), .70 * a); g.add_color_stop_rgba(1, *I.C("8fc4de"), .82 * a)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*I.C("3f6c8a"), a); c.set_line_width(max(2, r * .035)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    clipped(c, pts)
    cx, cy = sum(xs) / n, sum(ys) / n
    for o_, w_ in ((-.35, .16), (.0, .07)):
        poly(c, [(cx + (o_ - .5) * r, cy + r), (cx + (o_ - .5 + w_) * r, cy + r), (cx + (o_ + .5 + w_) * r, cy - r), (cx + (o_ + .5) * r, cy - r)], "ffffff", 0, .75 * a, out=False)
    c.restore()
    line(c, (pts[0], pts[1]), "ffffff", max(2, r * .04), a)


def _plates(var):
    """pieces: dict(x, z, r m, end height, speed, seed), far to near"""
    rng = random.Random(77); out = []
    if var == "stand":
        for i in range(34):
            z = rng.uniform(5.0, 14.2); xm = rng.uniform(-.62, .62) * z * 1.15 + .3
            k = max(0, min(TR - 1, int((z - TZ) / TD))); out.append(dict(x=xm, z=z, r=rng.choice((.16, .22, .3, .45, .7)), end=t_row(k)[1] + .3 if z > TZ else .03, v=rng.uniform(.72, 1.25), seed=i))
    else:
        S0 = s0(var)
        for i in range(46):
            k = rng.uniform(0, BR + 1.5); z = S0 + k * DEP + rng.uniform(-.6, .4); out.append(dict(x=rng.uniform(-BX - .6, BX + .6), z=z, r=rng.choice((.25, .35, .5, .8, 1.1)), end=H0 + max(0, k) * RISE + .3, v=rng.uniform(.7, 1.25), seed=i))
    return sorted(out, key=lambda q: -q["z"])


_P = {}


def glass_u(o):
    u = o.get("glass")
    return u


def _glass(c, o, var, cam, hf, z0, z1):
    u = glass_u(o)
    if u is None:
        return
    if var not in _P:
        _P[var] = _plates(var)
    for q in _P[var]:
        if not z0 <= q["z"] < z1:
            continue
        uu = min(1., u + u * (1 - u) * (q["v"] - 1) * 2); h0 = hf(q["z"]) - .4; p = cam.pz(q["z"])
        h = h0 + (q["end"] - h0) * uu ** 1.6
        if var == "stand" and u < .98:                                        # hanging low, but nobody is touched: 2.35 m above the step at least
            h = max(h, q["end"] + 2.1 * min(1., (.98 - u) / .2))
        x, y = cam.pt(q["x"], h, q["z"])
        if uu >= 1 and u >= .98:                                             # landed: flat pieces on the seats
            c.save(); c.translate(x, y); c.scale(1, .34); shard(c, 0, 0, q["r"] * p, q["seed"]); c.restore()
            continue
        shard(c, x, y, q["r"] * p, q["seed"], uu * (2.2 if q["seed"] % 2 else -1.8))
        if q["seed"] % 3 == 0:                                               # splinters around the big ones
            rng = random.Random(q["seed"])
            for _ in range(5):
                a, d = rng.uniform(0, math.tau), rng.uniform(1.2, 2.1) * q["r"] * p; r = rng.uniform(.03, .07) * p
                sx, sy = x + d * math.cos(a), y + d * math.sin(a) * .8; poly(c, [(sx, sy - r), (sx + r * .7, sy + r * .4), (sx - r * .5, sy + r * .6)], "e6f7ff", max(1, r * .12))


def lane_board(c, x, y, w, h, names=NAMES8, clock="9:00:04", marks_=None, hi="BEN", title="CITY FINAL  100 M"):
    """1-7 with names and metres, 8 BEN 2 m; marks_ = list of texts on the right"""
    c.save(); c.rectangle(x, y, w, h); c.clip()
    grad(c, x, y, w, h, "1c2c3c", "101a26")
    rect(c, x, y, w, h * .15, TEAL2); S.label(c, title, x + w * .03, y + h * .112, h * .10, "fff8e6", anchor="l"); S.label(c, clock, x + w * .97, y + h * .115, h * .115, "ffd75a", anchor="r")
    marks_ = marks_ or [f"{q} m" for q in (31, 30, 32, 29, 31, 30, 28)] + ["2 m"]
    rh = h * .81 / 8
    for i, n in enumerate(names):
        yy = y + h * .17 + i * rh; me = n == hi
        rect(c, x + w * .02, yy + rh * .06, w * .96, rh * .88, "2a7fd8" if me else ("27394b" if i % 2 else "22323f"))
        S.label(c, str(i + 1), x + w * .06, yy + rh * .77, rh * .74, "ffd75a"); S.label(c, n, x + w * .13, yy + rh * .77, rh * .74, "ffffff", anchor="l"); S.label(c, marks_[i], x + w * .95, yy + rh * .77, rh * .74, "ffffff" if me else "cfe3ee", anchor="r")
    c.restore()


@LP.live("lp_arena", "under")
def _none(c, wt, o):
    pass


def _board(c, wt, o):
    var = o["var"]
    if var == "roof":
        return
    cam = CH if var == "high" else CA; zb = s0(var) + ROWS * DEP; x0, x1, h0, h1 = BOARD[var]
    x, y, w, h = cam.rect(x0, x1, h0, h1, zb - 1.52)
    fn = o.get("screen")
    if fn:
        c.save(); c.translate(x, y); fn(c, w, h); c.restore()
    else:
        lane_board(c, x, y, w, h, o.get("board", NAMES8), o.get("clock", "9:00:04"), o.get("metres"))


LP.LIVE["lp_arena"] = [(1, _board)]


def _g_arena(c, wt, o):
    var = o["var"]
    if var == "roof":
        u = glass_u(o)
        if u is not None:
            rng = random.Random(9); hf = lambda z: roof_h(z, 21., 11.5, 5.0, 34.)
            for i in range(30):
                z = rng.uniform(6, 14); xm = rng.uniform(-6, 6) * (1 + .5 * u); h = hf(z) - .3 - u * rng.uniform(1.5, 7); x, y = CR_.pt(xm, max(h, 3.2), z); shard(c, x, y, rng.choice((.2, .3, .45, .7)) * CR_.pz(z), 100 + i, u * 2)
        return
    zb = s0(var) + ROWS * DEP
    _glass(c, o, var, CH if var == "high" else CA, lambda z: roof_h(z, zb), 0, 99)


LP.LIVE["lp_arena"].append((max(CA.zy(s0("") - .5), 0) + 1, lambda c, wt, o: _g_arena(c, wt, o) if o["var"] != "high" else None))
LP.LIVE["lp_arena"].append((CH.zy(s0("high") - .5) + 1, lambda c, wt, o: _g_arena(c, wt, o) if o["var"] == "high" else None))


def _g_stand(z0, z1):
    zb = TZ + TR * TD + 1.0
    return lambda c, wt, o: _glass(c, o, "stand", CT, lambda z: roof_h(z, zb, 7.6, 3.2, 22.), z0, z1)


LP.LIVE["lp_stand"] = [(CT.pt(0, t_row(5)[1], t_row(5)[0])[1], _g_stand(11.6, 99)), (CT.pt(0, t_row(1)[1], t_row(1)[0])[1], _g_stand(TZ + .6, 11.6)), ("over", _g_stand(0, TZ + .6))]
LP.BOB["lp_arena"] = dict(crowd_a=(3.5, 1.1, 0.), crowd_b=(3.5, 1.3, .5), block=(3., 1.2, .25), up_a=(9, 1.7, 0.), up_b=(9, 1.9, .5))

reg_layers("lp_arena", crowd_a="spectators, half A", crowd_b="spectators, half B", block="the 200 under the roof (hide it, use block_spots)", up_a="everybody on their feet A (off)", up_b="B (off)",
           crack="one thin line in the glass (off)", hole="roof broken like a star (off)")
reg_layers("lp_stand", crack="thin line in the glass (off)", hole="roof broken like a star (off)")
for var, cam in (("", CA), ("high", CH)):
    g0 = G[var]; zf = g0 + 8 * LANE
    near = 3.1 if var == "" else 8.6
    st = {f"lane{i}": (-1.2, lane_z(i, var)) for i in range(1, 9)}
    st.update(center=(-1.2, lane_z(8, var)), finish=(FX, lane_z(8, var)), start=(SX - .4, lane_z(8, var)), grass=(0, g0 - .9), grass_l=(-2.6, g0 - 1.2), grass_r=(2.6, g0 - 1.2), coach=(FX + .6, g0 - .7), wall=(-3, zf + .9))
    w = g0 * .95
    register("lp_arena" + ("+" + var if var else ""), cam, st, [[(-14, s0(var) - .6), (14, s0(var) - .6), (near * 1.1, near), (-near * 1.1, near)]], [("camera", FX + .2, FX + 1.2, zf + .5, zf + 1.3)], z_main=lane_z(8, var),
             rects=dict(board=cam.rect(*BOARD[var], s0(var) + ROWS * DEP - 1.52)), props=dict(tape_near=cam.P2(FX, .95, g0 - .22), tape_far=cam.P2(FX, .95, zf + .22)), start_x=cam.P2(SX, 0, lane_z(8, var))[0], finish_x=cam.P2(FX, 0, lane_z(8, var))[0],
             framings=dict(board=(1200, 330, 1000), lanes=(1200, 900, 1500), front_rows=(1200, 700, 1100)) if var == "" else dict(rows=(1200, 900, 1700), block=(1200, 560, 1000)),
             note="lane8 = Ben, nearest. Start line x -3.6 m, finish x 3.4 m. Rows on the grass: CR.Grass(key, zs=...). Seats under the roof: lp_sets_arena.block_spots(var), hide=('block',).")
register("lp_arena+roof", CR_, dict(center=(0, 6.)), [[(-6, 13), (6, 13), (3, 4), (-3, 4)]], z_main=6., note="Looking up: no people except at the lower edge.")
_st = dict(center=(0, 5.7), left=(-3.2, 5.7), right=(3.4, 5.7), far_l=(-5.6, 6.0), far_r=(5.8, 6.0), front=(.6, 4.1), aisle_foot=(TA[0], 6.05), omar=(TA[1], 6.05), near_l=(-1.9, 4.0), near_r=(2.1, 4.0))
register("lp_stand", CT, _st, [[(-9, 6.35), (9, 6.35), (3.4, 3.1), (-3.4, 3.1)]], z_main=5.7, seats={},
         framings=dict(low=(1200, 620, 1500), ben=(1200, 900, 900), over=(1200, 700, 1200), aisle=(1770, 720, 800)),
         note="Concourse z 3.1..6.3 m: Ben runs at z 5.0-5.9, frozen people stand at z 4.0 (in front of him) and 6.3 (behind). Raised places: LP.high(key, 'seat_ben' | 'step3' | ...).")
_h = {}
for a, nm in ((TA[0], "l"), (TA[1], "r")):
    for k in range(TR):
        z, h = t_row(k); _h[f"step{k}{nm}"] = (a, z + .1, h, 1)
for nm, k, i in (("seat_ben", 0, 11), ("seat_rosie", 0, 12), ("seat_mid", 1, 9), ("seat_l", 1, 4), ("seat_r", 2, 19)):
    z, h = t_row(k); _h[nm] = (-9 + (i + .5) * TSTEP, z + .12, h, 1)
LP.HIGH["lp_stand"] = _h
