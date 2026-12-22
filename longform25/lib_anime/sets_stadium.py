"""lib_anime stadium (ported from rankzero), one real bowl seen by four cameras: stadium (ground, wide), stadium_ground (sneaker level),
stadium_high (20 m up), stadium_landing (castle area). :night = show, :red = lit by the fire. No fire, smoke or people baked."""
import math
import random

import cairo
import sets_engine as R
from sets_engine import (K, S, I, Cam, W, H, WHITE, GOLD, GOLD2, VIO, VIO2, LAV, LAV2, NAVY, CRIM, ROSE, MINT, box_floor, register, stage, rect,
                     poly, oval, line, grad, lt, dk, hexmix)

NAMES = ["stadium:night", "stadium:night+withcrowd", "stadium:red+withfleeing+withrunners", "stadium:red", "stadium_ground:red", "stadium_high:red", "stadium_high:red+withfleeing+withrunners", "stadium_high:night+withcrowd",
         "stadium_landing:red", "stadium_landing:red+withfleeing+withrunners", "stadium_landing:night+withcrowd"]
_C = dict(crowd="50,000 seated people (off)", fleeing="nearly empty stands: queues on the stairs, single people between empty seats (off)", runners="people running over the grass (off)")
LAYERS = dict(stadium=_C, stadium_ground=dict(crowd=_C["crowd"], fleeing=_C["fleeing"], runners=_C["runners"]), stadium_high=_C, stadium_landing=_C)
SW = Cam(900, 2.2, 1088)
SG = Cam(690, .38, 1300)
SH_ = Cam(430, 20.0, 1000)
SL = Cam(640, 2.4, 1000)
ZC, RX0, RZ0, ROWS, STEP, RISE, H0 = 62.0, 58.0, 50.0, 32, 1.05, .82, 2.2       # field ellipse centre / radii, rows
FIRE = (16.0, 60.0)                                                       # tornado foot (x, z) in every view
GAP = 15                                                                  # row index of the LED ribbon between the tiers


def rowgeo(k):
    up = 3.0 if k >= GAP else 0
    return RX0 + k * STEP + (1.2 if k >= GAP else 0), RZ0 + k * STEP + (1.2 if k >= GAP else 0), H0 + k * RISE + up


def pos(an, rx, rz):
    """Point of the U-shaped bowl: half ellipse behind (0..pi), straight side stands toward the camera beyond that."""
    if an < 0:
        return rx, ZC + an * rz
    if an > math.pi:
        return -rx, ZC - (an - math.pi) * rz
    return rx * math.cos(an), ZC + rz * math.sin(an)


def bow(rx, rz, h_, zmin=6.0, n=96):
    """Px points of the bowl curve from left to right (z >= zmin)."""
    e = (ZC - zmin) / rz
    return [K.pt(x, h_, z) for x, z in (pos(math.pi + e - (math.pi + 2 * e) * i / n, rx, rz) for i in range(n + 1))]


def ribbon(c, k, h_lo, h_hi, col, lw=0, dr=0.):
    rx, rz, _ = rowgeo(k)
    a, b = bow(rx + dr, rz + dr, h_lo), bow(rx + dr, rz + dr, h_hi)
    poly(c, a + b[::-1], col, lw, out=lw > 0)


def bowl(L, tod, seats=True):
    """Stands: outer wall, roof ring with floodlights, two tiers of violet seats, LED ribbon, front wall, stairs."""
    f = L.ctx["far"]
    kt = ROWS - 1
    rx, rz, ht = rowgeo(kt)
    a, b = bow(rx + 1.5, rz + 1.5, ht), bow(rx + 1.5, rz + 1.5, ht + 7.3)          # back wall under the roof
    poly(f, a + b[::-1], "b9aede", 2)
    for i in range(3, 94, 3):                                             # wall ribs
        line(f, (a[i], b[i]), "a094cc", 2)
    for k in reversed(range(ROWS)):
        r0, z0, h0 = rowgeo(k)
        r1, z1, h1 = r0 + STEP, z0 + STEP, h0 + RISE
        p0, p1 = bow(r0, z0, h0), bow(r1, z1, h1)
        poly(f, p0 + p1[::-1], "d9d2ee" if k % 2 else "cfc6e8", 0, out=False)
        if seats:
            m0, m1 = bow(r0 + .3, z0 + .3, h0 + .28), bow(r0 + .3, z0 + .3, h0 + .8)
            poly(f, m0 + m1[::-1], (VIO, "7a66c4", "6250ae")[k % 3], 0, out=False)
    if seats:                                                               # single seat backs where they are big enough to read
        for k in reversed(range(ROWS)):
            r0, z0, h0 = rowgeo(k)
            n = int(math.pi * (r0 + z0) / 2 / .62)
            for i in range(-n // 3, n + n // 3):
                an = i * math.pi / n
                xw, z = pos(an, r0, z0)
                if z < 7:
                    continue
                p = K.pz(z)
                x, y = K.pt(xw, h0, z)
                if p > 14 and -20 < x < W + 20:
                    S.box(f, x - .23 * p, y - .8 * p, .46 * p, .5 * p, ("8d7ad0", VIO, "7a66c4", VIO)[(i * 7 + k * 3) % 4], min(4, .06 * p), .8 if p < 30 else 1.4)
                elif p > 8.5 and i % 2 == 0 and -5 < x < W + 5:
                    rect(f, x - .05 * p, y - .8 * p, .1 * p, .5 * p, "4e4096")
    for i in range(1, 16):                                                  # stairs (light radial lines)
        an = i * math.pi / 16
        for lo, hi in ((0, GAP - 1), (GAP, ROWS - 1)):
            pa, pb = [], []
            for k in (lo, hi):
                r0, z0, h0 = rowgeo(k)
                z = ZC + z0 * math.sin(an)
                w = .75
                pa.append(K.pt(r0 * math.cos(an) - w * math.sin(an), h0 + (.8 if k == hi else 0), z)); pb.append(K.pt(r0 * math.cos(an) + w * math.sin(an), h0 + (.8 if k == hi else 0), z))
            poly(f, [pa[0], pb[0], pb[1], pa[1]], "f1ecf8", 1, .9)
    # LED ribbon between the tiers + front wall panels
    r0, z0, h0 = rowgeo(GAP - 1)
    ribbon(f, GAP - 1, h0 + 1.0, h0 + 3.6, NAVY, 1.5, 1.6)
    ribbon(f, GAP - 1, h0 + 3.5, h0 + 3.85, GOLD, 1, 1.55); ribbon(f, GAP - 1, h0 + .8, h0 + 1.1, GOLD, 1, 1.55)
    led = []
    for i in range(1, 12):
        an = math.pi * (i + .5) / 12.5 - .02
        x, y = K.pt((r0 + 1.6) * math.cos(an), h0 + 1.65, ZC + (z0 + 1.6) * math.sin(an))
        p = K.pz(ZC + (z0 + 1.6) * math.sin(an))
        if i % 2:
            led.append(lambda x=x, y=y, p=p: R.star(f, x, y - .6 * p, .95 * p, GOLD, 1))
        else:
            led.append(lambda x=x, y=y, p=p, an=an: R.fit(f, "GRAND FINAL", x, y, 9.5 * p * abs(math.sin(an)) ** .8 + 6, 1.65 * p, "fff2cc"))
    ribbon(f, 0, 0, H0 - .15, WHITE, 1.6, -.8); ribbon(f, 0, .35, H0 - .6, VIO, 0, -.85); ribbon(f, 0, H0 - .25, H0 + .1, GOLD, 1.2, -.9)
    for i in range(2, 40):
        an = math.pi * i / 41
        z = ZC + (RZ0 - .9) * math.sin(an); x = (RX0 - .9) * math.cos(an)
        if i % 4 == 0:
            q = K.pt(x, 1.05, z); R.star(f, q[0], q[1], .5 * K.pz(z), GOLD, .8)
    L.post.append(lambda L_: [q() for q in led])
    # exits (tunnel mouths)
    for an in (math.pi * .5, math.pi * .23, math.pi * .77):
        x, z = (RX0 - .95) * math.cos(an), ZC + (RZ0 - .95) * math.sin(an)
        w = 2.6 * abs(math.sin(an))
        poly(f, [K.pt(x - w, 0, z), K.pt(x + w, 0, z), K.pt(x + w, 2.9, z), K.pt(x - w, 2.9, z)], WHITE, 1.4); poly(f, [K.pt(x - w * .84, 0, z), K.pt(x + w * .84, 0, z), K.pt(x + w * .84, 2.6, z), K.pt(x - w * .84, 2.6, z)], "3a2f6a", 1)
        q = K.pt(x, 3.15, z); R.plate(f, x, 2.95, z - .1, 2.6, .8, "EXIT", MINT, NAVY)
    # roof ring: white canopy + floodlight racks
    ro, ri = bow(rx + 3.5, rz + 3.5, ht + 7.2), bow(rx - 11, rz - 11, ht + 6.0)
    poly(f, ro + ri[::-1], "f3effa", 2)
    for i in range(0, 97, 4):
        line(f, (ro[i], ri[i]), "c9c0e4", 2)
    e0 = bow(rx - 11, rz - 11, ht + 5.1)
    poly(f, ri + e0[::-1], VIO, 1.4)
    line(f, ri, GOLD, 4)
    for i in range(1, 14):
        an = math.pi * i / 14
        x, z = (rx - 11.2) * math.cos(an), ZC + (rz - 11.2) * math.sin(an)
        p = K.pz(z)
        q = K.pt(x, ht + 5.3, z)
        if -100 < q[0] < W + 100:
            S.box(f, q[0] - 1.9 * p, q[1] - .2 * p, 3.8 * p, 1.0 * p, "3a3266", 2, 1)
            for j in range(4):
                oval(f, q[0] + (-1.35 + j * .9) * p, q[1] + .3 * p, .36 * p, .36 * p, "fff8e0", .8)
            if tod == "night" or i % 3 == 0:
                L.light("far", q[0], q[1] + .3 * p, 7 * p, "e6e0ff", .55 if tod == "night" else .25)


def field(L, tod, near_blades=False):
    """Mown grass with stripes, white track oval, centre emblem, stage, scorched ring under the fire."""
    c = L.ctx["mid"]
    g = cairo.LinearGradient(0, K.zy(112), 0, K.zy(12))
    a, b = ("5fa862", "79c26e")
    g.add_color_stop_rgb(0, *I.C(a)); g.add_color_stop_rgb(1, *I.C(b))
    out = [K.pt(x, 0, z) for x, z in (pos(-1.05 + (math.pi + 2.1) * i / 90, RX0 - .8, RZ0 - .8) for i in range(91))]
    c.new_path()
    for q in out[::-1]:
        c.line_to(*q)
    c.line_to(W + 900, max(H + 60, out[0][1])); c.line_to(W + 900, H + 60); c.line_to(-900, H + 60); c.close_path(); c.set_source(g); c.fill()
    c.save(); c.new_path()
    for q in out[::-1]:
        c.line_to(*q)
    c.line_to(W + 900, H + 60); c.line_to(-900, H + 60); c.close_path(); c.clip()
    edges = [1.0, 1.6, 2.4, 3.4, 4.7, 6.3, 8.3, 11, 14.5, 19, 24, 30, 37, 45, 54, 64, 75, 87, 100, 113]
    for k in range(0, len(edges) - 1, 2):
        poly(c, [K.pt(-90, 0, edges[k]), K.pt(90, 0, edges[k]), K.pt(90, 0, edges[k + 1]), K.pt(-90, 0, edges[k + 1])], "6db566", 0, .55, out=False)

    def ell(rx, rz, xc=0., zc=ZC, n=90):
        return [K.pt(xc + rx * math.cos(i * math.tau / n), 0, max(1.2, zc + rz * math.sin(i * math.tau / n))) for i in range(n)]
    for r in (53.5, 49.5):                                                # running track
        line(c, ell(r, r - 8) + ell(r, r - 8)[:1], WHITE, 4 if r > 50 else 3, .85)
    poly(c, ell(9, 9, -16, 66), GOLD, 1.4, .95); poly(c, ell(8.3, 8.3, -16, 66), "f3effa", 1.2)
    q = [K.pt(-16 + (7.2 if i % 2 == 0 else 3.1) * math.cos(-math.pi / 2 + i * math.pi / 5), 0, 66 - (7.2 if i % 2 == 0 else 3.1) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    poly(c, q, VIO, 1.4)
    if tod == "red":                                                        # scorched ground (static), no flames
        rng = random.Random(3)
        poly(c, ell(15, 13, *FIRE), "3a2a2a", 0, .55, out=False); poly(c, ell(10.5, 9, *FIRE), "1f1618", 0, .75, out=False)
        for _ in range(150):
            z = 3 + 70 * rng.random() ** 1.7
            x = rng.uniform(-1.1, 1.1) * z
            w = rng.uniform(.4, 1.5)
            poly(c, ell(w, w * rng.uniform(.5, 1), x, z, 30), rng.choice(("3a2c28", "4a3a2c", "2c2224")), 0, rng.uniform(.35, .7), out=False)
    rng = random.Random(8)
    for _ in range(700):                                                     # grass tufts
        z = 2.2 + 32 * rng.random() ** 2
        x = rng.uniform(-1.25, 1.25) * z
        p = K.pz(z)
        u, v = K.pt(x, 0, z)
        for d in (-1, 0, 1):
            line(c, ((u + d * .025 * p, v), (u + d * .06 * p, v - rng.uniform(.04, .09) * p)), rng.choice(("4c8f50", "8fd07c", "5da35a") if tod != "red" else ("4c6a44", "7a6a3c", "3a3a30")), max(1, .012 * p))
    c.restore()


def props(L, tod, skip=()):
    """Show stage with LED star, speaker towers, flags, barriers, camera crane, cones, first-aid tent; true scale."""
    c = L.ctx["mid"]
    if "stage" not in skip:
        z, xm = 84, -16                                                       # round show stage in front of the far stand
        K.box3(c, xm - 9, xm + 9, z - 4, z + 4, 0, 1.4, WHITE); K.quad(c, xm - 9, xm + 9, 1.15, 1.4, z - 4.05, GOLD, 1); K.quad(c, xm - 8.6, xm + 8.6, .2, 1.0, z - 4.05, VIO, 1)
        for s in (-1, 1):
            K.box3(c, xm + s * 8 - .5, xm + s * 8 + .5, z + 2, z + 3, 1.4, 11, "b9aede")
            for k in range(5):
                a, b = K.pt(xm + s * 8 - .5, 1.6 + k * 1.9, z + 2), K.pt(xm + s * 8 + .5, 3.3 + k * 1.9, z + 2); line(c, (a, b), "8a80b0", 2)
        K.box3(c, xm - 9, xm + 9, z + 2, z + 3, 10.4, 11.4, "b9aede"); K.quad(c, xm - 6.6, xm + 6.6, 3.0, 9.8, z + 2.2, NAVY, 1.4)
        q = K.pt(xm, 6.3, z + 2.1); R.crest(c, q[0], q[1], 2.5 * K.pz(z + 2), VIO)
    # first-aid tent (right), behind the flags
    z, xm = 41, 33
    K.box3(c, xm - 2.5, xm + 2.5, z, z + 3.5, 0, 2.3, WHITE)
    A, B, C_ = [K.pt(xm + d, h, z - .2) for d, h in ((-2.8, 2.3), (2.8, 2.3), (0, 4.1))]
    A2, B2, C2 = [K.pt(xm + d, h, z + 3.7) for d, h in ((-2.8, 2.3), (2.8, 2.3), (0, 4.1))]
    poly(c, [A, A2, C2, C_], dk(CRIM, .12), 1.6)
    poly(c, [B, B2, C2, C_], dk(CRIM, .2), 1.6) if B2[0] > B[0] else None
    poly(c, [A, B, C_], CRIM, 1.6)
    p = K.pz(z); q = K.pt(xm, 1.3, z - .05); rect(c, q[0] - .55 * p, q[1] - .17 * p, 1.1 * p, .34 * p, CRIM); rect(c, q[0] - .17 * p, q[1] - .55 * p, .34 * p, 1.1 * p, CRIM)
    for s in (-1, 1):
        for xm, z, hh in ((s * 27, 47, 7.0), (s * 41, 70, 7.0)):                # speaker towers
            K.box3(c, xm - .7, xm + .7, z, z + 1.4, 0, hh, "4a4078"); p = K.pz(z)
            for k in range(4):
                q = K.pt(xm, 1 + k * 1.7, z - .02); oval(c, q[0], q[1], .5 * p, .5 * p, "7a70a8", 1); oval(c, q[0], q[1], .2 * p, .2 * p, "2a2450", .8)
        for k, (z, cc) in enumerate(((27, CRIM), (36, VIO), (56, GOLD))):          # feather flags
            xm = s * (19 + k * 7.5)
            q, t = K.pt(xm, 0, z), K.pt(xm, 5.2, z); p = K.pz(z)
            oval(c, q[0], q[1], .45 * p, .1 * p, "6a6090", 1)
            line(c, (q, t), "d8d2ea", max(2, .07 * p))
            poly(c, [t, (t[0] - s * 1.0 * p, t[1] + .5 * p), (t[0] - s * 1.05 * p, t[1] + 3.3 * p), (t[0], t[1] + 3.8 * p)], cc, 1.5); R.star(c, t[0] - s * .5 * p, t[1] + 1.7 * p, .36 * p, WHITE if cc != GOLD else VIO, 1)
        for k in range(5):                                                 # crowd barriers
            xm = s * (12.5 + k * 2.6); z = 31 + k * 1.0; p = K.pz(z)
            a, b = K.pt(xm - 1.15, 1.05, z), K.pt(xm + 1.15, .12, z)
            for j in range(9):
                xx = a[0] + (b[0] - a[0]) * j / 8; line(c, ((xx, a[1]), (xx, b[1])), "cfc8e4", max(1.4, .035 * p))
            for yy in (a[1], b[1]):
                line(c, ((a[0], yy), (b[0], yy)), "e6e0f6", max(2, .06 * p))
            for e in (-1, 1):
                q = K.pt(xm + e * .9, 0, z); line(c, ((q[0], q[1] - .15 * p), (q[0], q[1])), "8a80b0", max(2, .06 * p))
    # broadcast camera (left)
    z, xm = 26, -14.5
    p = K.pz(z); q = K.pt(xm, 0, z); t = K.pt(xm, 1.5, z)
    for d in (-.5, 0, .5):
        line(c, ((q[0] + d * p, q[1]), t), "3a3266", max(2, .07 * p))
    S.box(c, t[0] - .45 * p, t[1] - .5 * p, .8 * p, .5 * p, "5a5288", 3, 1.4); S.box(c, t[0] + .3 * p, t[1] - .4 * p, .4 * p, .3 * p, "2a2450", 2, 1.2)


def hero_banner(L, xc=-17., z=74., wm=46., h0=32., hh=7.5):
    cam, a = CAM_NOW[0], (xc, z, wm, h0, hh)
    POLES[:] = [(K.pt(xc + s * (wm / 2 + 1), 0, z)[0], .62 * K.pz(z), z) for s in (-1, 1)]      # nobody is painted over a mast that stands in front

    def late(L_):
        with cam.on():
            _banner(L_, *a)
    L.post.append(late)


CAM_NOW = [SW]
POLES = []
SOLID = [(e * q, b, w) for e in (-1, 1) for q, b, w in ((27, 47, .8), (41, 70, .8), (19, 27, .6), (26.5, 36, .6), (34, 56, .6))] + [(33, 41, 2.8), (-14.5, 26, .4)]


def _banner(L, xc, z, wm, h0, hh):
    """Giant GRAND FINAL banner between two masts."""
    c = L.ctx["far"]
    p = K.pz(z)
    for s in (-1, 1):
        a, b = K.pt(xc + s * (wm / 2 + 1), 0, z), K.pt(xc + s * (wm / 2 + 1), h0 + hh + 1.5, z)
        line(c, (a, b), "8a80b0", .75 * p); line(c, (a, b), "e6e0f6", .4 * p); oval(c, b[0], b[1], .8 * p, .8 * p, GOLD, 1.5)
    n = 24
    top = [K.pt(xc - wm / 2 + wm * i / n, h0 + hh - .9 * math.sin(math.pi * i / n), z) for i in range(n + 1)]
    bot = [K.pt(xc - wm / 2 + wm * i / n, h0 - .9 * math.sin(math.pi * i / n), z) for i in range(n + 1)]
    for s, e in ((0, -1), (-1, 1)):
        line(c, (K.pt(xc + e * (wm / 2 + 1), h0 + hh + .4, z), top[s]), GOLD2, 3); line(c, (K.pt(xc + e * (wm / 2 + 1), h0 - .4, z), bot[s]), GOLD2, 3)
    poly(c, top + bot[::-1], CRIM, 2.4)
    line(c, [(x, y + .55 * p) for x, y in top], GOLD, .4 * p); line(c, [(x, y - .55 * p) for x, y in bot], GOLD, .4 * p)
    x, y = K.pt(xc, h0 + .75, z)
    R.fit(c, "GRAND FINAL", x, y, wm * .66 * p, 4.9 * p, "fff6dc")
    for s in (-1, 1):
        q = K.pt(xc + s * wm * .42, h0 + hh / 2 - .5, z); R.star(c, q[0], q[1], 1.8 * p, GOLD, 2)


def people(L, tod):
    """crowd + fleeing layers (people keep their own colours; heads have skin tones)."""
    rng = random.Random(50)
    cr, fl = L.layer("crowd", under=True, off=True), L.layer("fleeing", under=True, off=True)
    for k in reversed(range(ROWS)):
        r0, z0, h0 = rowgeo(k)
        n = int(math.pi * (r0 + z0) / 2 / .72)
        for i in range(-n // 3, n + n // 3):
            an = i * math.pi / n
            xw, z = pos(an, r0 + .1, z0 + .1)
            if z < 7 or abs((an * 16 / math.pi) - round(an * 16 / math.pi)) < .1:
                continue
            x, y = K.pt(xw, h0 + .62, z)
            if not -10 < x < W + 10:
                continue
            p = K.pz(z)
            if rng.random() < .93:
                spot(cr, x + rng.uniform(-.08, .08) * p, y, p, rng)
            if rng.random() < .05:
                spot(fl, x + rng.uniform(-.3, .3) * p, y - .45 * p, p, rng)
    for i in range(1, 16):                                                 # queues on the stairs
        an = i * math.pi / 16
        for k in range(ROWS - 1, -1, -1):
            r0, z0, h0 = rowgeo(k)
            z = ZC + z0 * math.sin(an)
            if z < 7 or rng.random() < .15:
                continue
            x, y = K.pt(r0 * math.cos(an), h0 + 1.05, z)
            spot(fl, x + rng.uniform(-.3, .3) * K.pz(z), y, K.pz(z), rng)


def spot(c, x, y, p, rng):
    """One small spectator: shirt, skin-coloured head, hair (px anchor = chest)."""
    r = .27 * p
    if any(abs(x - a) < w + .25 * p and p < K.pz(z) for a, w, z in POLES):
        return
    top, skin, hair = rng.choice(R.KID_TOPS), rng.choice(R.SKINS), rng.choice(R.HAIRS)
    if p < 13:
        rect(c, x - .24 * p, y - .1 * p, .48 * p, .55 * p, top)
    else:
        S.box(c, x - .24 * p, y - .1 * p, .48 * p, .58 * p, top, .1 * p, max(.7, .02 * p))
    cy = y - .32 * p
    if p >= 13:
        oval(c, x, cy, r, r, skin, max(.7, .02 * p))
    else:
        c.new_path(); c.arc(x, cy, r, 0, math.tau); c.set_source_rgb(*I.C(skin)); c.fill()
    c.new_path(); c.arc(x, cy - .03 * p, r, math.pi * 1.02, math.pi * 1.98); c.close_path(); c.set_source_rgb(*I.C(hair)); c.fill()
    if p >= 13:
        for s in (-1, 1):
            oval(c, x + s * .09 * p, cy + .04 * p, .035 * p, .05 * p, "2a2430", 1, out=False)


def runners(L, zs, half, n, avoid=()):
    """People running over the grass toward the camera and to both sides (part of the fleeing layer, drawn on the field)."""
    c = L.layer("runners", off=True)
    rng = random.Random(77)
    pts = sorted(((rng.uniform(*zs), rng.uniform(-half, half)) for _ in range(n)), reverse=True)
    for z, x in pts:
        if any(math.hypot(x - a, z - b) < r for a, b, r in avoid) or abs(x) > z * 1.15:
            continue
        u = K.pt(x, 0, z)[0]
        if any(z > b and abs(u - K.pt(q, 0, b)[0]) < (w + .5) * K.pz(b) for q, b, w in SOLID):      # hidden by a speaker tower, flag or the tent
            continue
        R.kid(c, x, z, rng, "run", face=(.7 if x > 0 else -.7) * rng.uniform(.6, 1))


def sky(L, tod, hz, seed):
    L.night_k = .5 if tod == "night" else None
    R.sky_layer(L, tod, hz, seed=seed)


def outside(L, tod, pts):
    for x, z, h0 in pts:
        R.tower(L.ctx["far"], x, z, h0, 9, 22, 12, None, .8 if tod != "day" else 0, int(x), 5, True, CRIM if x < 0 else ROSE)


def dim(L, tod):
    if tod == "red":
        R.warm_night(L, (.70, .60, .74), (0, 0, 6))                        # the lights are out: only the fire is left


def firelight(L, tod, boost=1.):
    if tod != "red":
        for x, z in ((-25, 50), (25, 50)):
            L.light("mid", *K.pt(x, 0, z), 700, "cfc8ff", .16)
        return
    x, y = K.pt(FIRE[0], 0, FIRE[1])
    L.light("mid", x, y, 1500, "ff6a22", .55 * boost); L.light("far", x, y - 250, 1500, "ff5a1c", .5 * boost)


@stage("stadium", tod="night")
def _stadium(L, o):
    """GRAND FINAL stadium from the grass: two-tier bowl, roof lights, GRAND FINAL banner, show stage. :red = fire-lit."""
    tod = o["tod"]
    CAM_NOW[0] = SW
    with SW.on():
        sky(L, tod, 720, 71)
        outside(L, tod, ((-140, 190, 62), (74, 200, 70), (112, 210, 50)))
        bowl(L, tod); hero_banner(L); field(L, tod); props(L, tod)
        people(L, tod); runners(L, (17, 60), 45, 150, ((0, 14, 5), (FIRE[0], FIRE[1], 14)))
        firelight(L, tod)
        dim(L, tod)


@stage("stadium_ground", tod="red")
def _ground(L, o):
    """Sneaker-level view over the scorched grass; stands far and low (close-up of the hero's feet and the dying flames)."""
    tod = o["tod"]
    CAM_NOW[0] = SG
    with SG.on():
        sky(L, tod, 560, 72)
        bowl(L, tod); hero_banner(L, -20, 74, 44, 24, 7); field(L, tod); props(L, tod, ("stage",))
        people(L, tod); runners(L, (24, 60), 40, 60, ((FIRE[0], FIRE[1], 14),))
        c, n = L.ctx["mid"], L.ctx["near"]
        rng = random.Random(5)
        cols = ("4a6a44", "6a5a34", "332a28", "5f8a50") if tod == "red" else ("4c8f50", "8fd07c", "5da35a", "3f7a48")
        for k in range(1500):                                             # single blades, denser and taller toward us
            z = .82 + 7.5 * rng.random() ** 2.2
            x = rng.uniform(-1.05, 1.05) * z
            p = K.pz(z); u, v = K.pt(x, 0, z)
            hh = rng.uniform(.03, .075) * p; b = rng.uniform(-.4, .4) * hh
            poly(c, [(u - .005 * p, v), (u + .005 * p, v), (u + b, v - hh)], rng.choice(cols), 0, 1, out=False)
        if tod == "red":
            for _ in range(26):                                             # burnt flakes and ash
                z = rng.uniform(1.0, 5); x = rng.uniform(-1, 1) * z; p = K.pz(z); u, v = K.pt(x, .004, z)
                oval(c, u, v, .05 * p, .014 * p, rng.choice(("1d1516", "2c2022", "8a7a70")), 1, .85, out=False)
        for k in range(46):
            u = k * 54 + rng.uniform(-20, 20); hh = rng.uniform(50, 135)
            poly(n, [(u - 9, H + 5), (u + 9, H + 5), (u + rng.uniform(-40, 40), H - hh)], cols[k % 4], 1.4)
        firelight(L, tod)
        dim(L, tod)


@stage("stadium_high", tod="red")
def _high(L, o):
    """The stadium from 20 m up (height of the tornado's eye): whole field below, bowl all around."""
    tod = o["tod"]
    CAM_NOW[0] = SH_
    with SH_.on():
        sky(L, tod, 430, 73)
        outside(L, tod, ((-95, 190, 34), (88, 200, 40), (30, 230, 44)))
        bowl(L, tod); hero_banner(L, -18, 104, 44, 33, 8); field(L, tod); props(L, tod)
        people(L, tod); runners(L, (26, 80), 46, 260, ((0, 34, 6), (FIRE[0], FIRE[1], 14)))
        firelight(L, tod)
        dim(L, tod)


@stage("stadium_landing", tod="red")
def _landing(L, o):
    """Landing area: open grass with a chalk circle for the bouncy castle, the friend's side with the ambulance bay."""
    tod = o["tod"]
    CAM_NOW[0] = SL
    with SL.on():
        sky(L, tod, 520, 74)
        bowl(L, tod); hero_banner(L, -13, 74, 38, 21, 6.5); field(L, tod); props(L, tod, ("stage",))
        people(L, tod); runners(L, (22, 60), 40, 80, ((0, 12, 9), (FIRE[0], FIRE[1], 12)))
        c = L.ctx["mid"]
        ring = [K.pt(5.2 * math.cos(i * math.tau / 60), .003, 12 + 2.6 * math.sin(i * math.tau / 60)) for i in range(61)]
        line(c, ring, WHITE, 6, .8)
        for xm, z in ((-6.3, 11.2), (6.3, 11.2), (-6.0, 13.4), (6.0, 13.4)):
            from sets_campus import cone
            cone(c, xm, z)
        firelight(L, tod, .8)
        dim(L, tod)


_fl = [[(-60, 100), (60, 100), (42, 34), (8.5, 7), (1.2, 1.5), (-1.2, 1.5), (-8.5, 7), (-42, 34)]]
_blk = [("barriers_l", -24, -11.3, 30.5, 35.5), ("barriers_r", 11.3, 24, 30.5, 35.5), ("camera", -15.2, -13.8, 25.5, 26.5), ("tent", 30.5, 35.5, 41, 44.5)]

_blk += [(f"tower{i}", x - w, x + w, z - .3, z + 1.4) for i, (x, z, w) in enumerate(SOLID[:10]) if w >= .6] + [("stage", -25, -7, 80, 88)]

def fire_marks(cam):
    x, z = FIRE
    return dict(foot=cam.P2(x, 0, z), top=cam.P2(x, 40, z), eye=cam.P2(x, 20, z), ppm=round(cam.pz(z), 1), eye_hs=round(1.71 * cam.pz(z)))


register("stadium", SW, dict(hero=(0, 9.0), hero_far=(3.0, 26.0), hero_mid=(1.0, 14.0), walk_in=(-3.5, 7.6), friend=(-5.0, 9.6), girl=(4.1, 9.0), hero_l=(-8.0, 14.0), hero_r=(8.4, 15.0), hero_l2=(-11.0, 19.0), crowd_l=(-6.5, 11.5), crowd_r=(7.0, 11.0), front=(0, 6.4)),
         _fl, _blk, fire=fire_marks(SW), rects=dict(banner=SW.rect(-40, 6, 32, 39.5, 74)), air=dict(hover_l=SW.P2(-14, 9, 34), hover_r=SW.P2(-4, 12, 40), hover_hs=round(1.71 * SW.pz(34))), z_main=9.0,
         note="fire = tornado: foot / eye (20 m) / top (40 m) px, ppm = px per metre there, eye_hs = person height at that depth. rosie stands 4.1 m from ben (outside his circle). circle_pts(key, x, y) = his 3 m ring.")
register("stadium_ground", SG, dict(center=(0, 2.1), hero=(0, 1.35), hero_l=(-.35, 1.7), step=(.25, 1.2), far=(1.0, 6.0)), [[(-30, 60), (30, 60), (.75, .8), (-.75, .8)]], fire=fire_marks(SG), z_main=1.35,
         note="Feet close-up: hs is about 1650 px, only shoes and shins are in frame. The 3 m ring runs behind him at z 4.35 (and out of frame in front).")
register("stadium_high", SH_, dict(hero=(0, 34), walk=(4, 42), friend=(-7, 33), castle=(0, 32.5)), [[(-54, 80), (54, 80), (30, 23), (-30, 23)]], _blk, fire=fire_marks(SH_),
         air=dict(rival=SH_.P2(0, 20, 9), blaze_hs=round(1.71 * SH_.pz(9)), girl=SH_.P2(-3.4, 19.6, 9.5), catch=SH_.P2(.5, 19.6, 8), catch_hs=round(1.71 * SH_.pz(8))), z_main=34,
         note="Camera 20 m up. air.blaze / air.rosie / air.catch = mid-air spots at eye height near the camera (hs beside them). castle = its footprint seen from above.")
register("stadium_landing", SL, dict(castle=(0, 12.0), friend=(-6.9, 9.4), rival=(2.2, 8.4), hero=(0, 8.4), girl=(-2.2, 8.4), host=(7.2, 10.0), goat=(-8.0, 11.8), crowd_l=(-9.6, 13.0), crowd_r=(9.4, 13.0), front=(0, 5.6)),
         _fl, _blk, fire=fire_marks(SL), castle=dict(x=SL.P2(0, 0, 12)[0], y=SL.P2(0, 0, 12)[1], s=round(SL.pz(12) / 100, 4), w=round(8 * SL.pz(12)), h=round(3.4 * SL.pz(12))), z_main=8.4,
         note="castle = arguments for rz_fx.castle(c, x, y, s, u): 8 x 3.4 m at true scale inside the chalk ring. Kids fall from above the frame onto it.")
