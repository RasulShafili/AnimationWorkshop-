"""lib_anime CITY sets (new, sets helper 2026-12-22): city_street (shops, side street), supermarket, rooftop. World metres, see sets_engine."""
import math
import random

import sets_engine as R
from sets_engine import (K, S, I, Cam, W, H, WHITE, GOLD, GOLD2, VIO, VIO2, LAV, LAV2, NAVY, CRIM, ROSE, MINT, TABLE_M, SEAT_M, COUNTER_M,
                         box_floor, register, sky_layer, stage, rect, poly, oval, line, grad, lt, dk, fin)

NAMES = ["city_street", "city_street:dusk", "city_street:night", "city_street+withtraffic+withpeople", "city_street:storm", "city_street+p4",
         "supermarket", "supermarket:night", "supermarket+p2",
         "rooftop", "rooftop:dusk", "rooftop:night", "rooftop:sunrise"]
LAYERS = dict(city_street=dict(traffic="taxi crossing in the side street (off): move it as a layer", people="far walkers on the shop pavement (off)"),
              supermarket=dict(people="two far shoppers in the aisle (off)"), rooftop=dict(laundry="washing line with clothes (ON)"))
S.NATIVE.add("supermarket")


def late(L, tod, fn):
    """Lit content (shop windows, signs): painted now by day, after the grade otherwise, so it stays bright."""
    fn(L) if tod == "day" else L.post.append(fn)


def on_cam(cam, fn):
    def go(L_):
        with cam.on():
            fn()
    return go


# ================================================================== CITY STREET
CS = Cam(620, 1.75, 1080)
CS_Z = 7.8                                                                # shop fronts
SHOPS = [(-11.6, -7.2, "BOOKS", "d9a05a", "c8614a", "books"), (-7.1, -2.0, "HONEY BAKERY", "f0c9a4", CRIM, "bakery"),
         (2.6, 7.2, "CORNER CAFE", "e8dcc4", VIO, "cafe"), (7.3, 12.0, "TOYS", "e9b7a8", "e9a03a", "toys")]


def goods(c, kind, x0, x1, z, night):
    """Display behind a shop window: two shelves of real goods, warm back wall, hanging lamps."""
    K.quad(c, x0, x1, .55, 2.45, z, "ffe9b4" if night else "f4dcb4", 0, out=False)
    p = K.pz(z)
    for hh in (.62, 1.3):
        K.quad(c, x0, x1, hh - .06, hh, z - .01, "a8744a", 1.2)
    rng = random.Random(int(x0 * 9))
    xm = x0 + .18
    while xm < x1 - .12:
        for hh in (.62, 1.3):
            x, y = K.pt(xm, hh, z - .02)
            if kind == "bakery":
                if hh > 1:
                    for q in (-.05, .05):
                        oval(c, x + q * p, y - .06 * p, .09 * p, .06 * p, ("d99a52", "c98440")[q > 0], 1.4)
                    line(c, ((x - .05 * p, y - .09 * p), (x + .02 * p, y - .05 * p)), "f0c890", 3)
                else:
                    S.box(c, x - .1 * p, y - .09 * p, .2 * p, .09 * p, ("f4a3b4", "fff4dc", "a86a4a")[int(xm * 7) % 3], 5, 1.4); oval(c, x, y - .11 * p, .025 * p, .025 * p, CRIM, 1)
            elif kind == "books":
                for k in range(3):
                    h_ = rng.uniform(.2, .3) * p
                    S.box(c, x - .1 * p + k * .07 * p, y - h_, .06 * p, h_, rng.choice((CRIM, GOLD, MINT, "5aa0c8", ROSE, "8a6a4a")), 1, 1.1)
            elif kind == "cafe":
                S.box(c, x - .055 * p, y - .1 * p, .11 * p, .1 * p, ("fdfbf6", "8fc7a8", "e88aa6")[int(xm * 5) % 3], 3, 1.3)
                c.new_path(); c.arc(x + .065 * p, y - .055 * p, .028 * p, -1.5, 1.5); c.set_source_rgb(*I.C("8a6a5a")); c.set_line_width(2.5); c.stroke()
            else:
                t = int(xm * 5 + hh * 3) % 3
                if t == 0:
                    for q, r in ((0, .075), (.12, .06)):                  # teddy
                        oval(c, x, y - (.07 + q) * p, r * p, r * p, "b9804e", 1.4)
                    for q in (-1, 1):
                        oval(c, x + q * .05 * p, y - .25 * p, .025 * p, .025 * p, "b9804e", 1.2)
                elif t == 1:
                    S.box(c, x - .1 * p, y - .12 * p, .2 * p, .08 * p, CRIM, 4, 1.4); oval(c, x - .05 * p, y - .03 * p, .03 * p, .03 * p, "3a3440", 1); oval(c, x + .05 * p, y - .03 * p, .03 * p, .03 * p, "3a3440", 1)
                else:
                    oval(c, x, y - .09 * p, .09 * p, .09 * p, GOLD, 1.4); line(c, ((x - .09 * p, y - .09 * p), (x + .09 * p, y - .09 * p)), CRIM, 4)
        xm += .33 if kind != "books" else .27
    for k in range(int((x1 - x0) / .9)):
        a, b = K.pt(x0 + .45 + k * .9, 2.45, z - .02), K.pt(x0 + .45 + k * .9, 2.2, z - .02)
        line(c, (a, b), "7a5a48", 2.5); oval(c, b[0], b[1], .07 * p, .05 * p, "fff6d8", 1.4)


def shop(L, x0, x1, z, name, col, awn, kind, tod, seed):
    """Two storeys of a real shop house: display window, glass door, sign, awning, flats above."""
    f = L.ctx["far"]
    lit = dict(day=0, sunrise=.2, dusk=.55, storm=.5).get(tod, .75)
    K.box3(f, x0, x1, z, z + 7, 0, 9.6, col, side=dk(col, .16))
    rng = random.Random(seed)
    for k in range(26):                                                  # loose bricks
        a, b = rng.uniform(x0 + .2, x1 - .5), rng.uniform(3.8, 6.4)
        K.quad(f, a, a + .3, b, b + .1, z - .005, dk(col, .07), 0, out=False)
    n = 2 if x1 - x0 < 4.8 else 3
    for k in range(n):
        xm = x0 + (x1 - x0) * (k + .5) / n
        K.quad(f, xm - .55, xm + .55, 4.3, 5.9, z - .01, WHITE, 1.6)
        on = rng.random() < lit
        q = (xm - .46, xm + .46, 4.39, 5.81, z - .02)
        K.quad(f, *q, "aab6ee", 1.4)
        a, b = K.pt(xm - .46, 5.81, z), K.pt(xm + .46, 4.39, z)
        if on:
            late(L, tod, on_cam(CS, lambda a=a, b=b: (grad(f, a[0], a[1], b[0] - a[0], b[1] - a[1], "ffc864", "ffe6a2"),
                                                     line(f, (((a[0] + b[0]) / 2, a[1]), ((a[0] + b[0]) / 2, b[1])), "8a6a5a", 5))))
        else:
            line(f, (((a[0] + b[0]) / 2, a[1]), ((a[0] + b[0]) / 2, b[1])), WHITE, 5); line(f, ((a[0], (a[1] + b[1]) / 2), (b[0], (a[1] + b[1]) / 2)), WHITE, 5)
        K.box3(f, xm - .6, xm + .6, z - .25, z - .02, 4.05, 4.25, "b9804e")
        for j in range(7):
            u, v = K.pt(xm - .5 + j * .165, 4.3, z - .2); oval(f, u, v, 13, 11, (ROSE, WHITE, "f7d77a", CRIM)[(j + seed) % 4], 1.2)
    K.quad(f, x0, x1, 3.55, 3.72, z - .03, WHITE, 1.6)
    # shop front: frame, window, door
    trim = awn if awn != "e9a03a" else "b8741c"
    K.quad(f, x0 + .15, x1 - .15, 0, 3.5, z - .03, trim, 2)
    side = 1 if seed % 2 else -1
    xd = x1 - .85 if side > 0 else x0 + .85
    w0, w1 = (x0 + .4, xd - .7) if side > 0 else (xd + .7, x1 - .4)
    K.quad(f, w0 - .08, w1 + .08, .47, 2.5, z - .04, WHITE, 1.8); K.quad(f, w0, w1, .1, .38, z - .04, lt(trim, .14), 1.4)
    K.quad(f, xd - .52, xd + .52, 0, 2.5, z - .04, WHITE, 1.8); K.quad(f, xd - .44, xd + .44, .03, 2.4, z - .05, dk(trim, .12), 1.8); K.quad(f, xd - .32, xd + .32, .55, 2.25, z - .055, "cfe4ee", 1.5)

    def window():
        goods(f, kind, w0, w1, z - .05, tod != "day")
        x, y = K.pt(w0, 2.45, z - .06); u, v = K.pt(w1, .55, z - .06)
        for a, b in ((.12, .10), (.2, .03)):
            f.save(); f.rectangle(x, y, u - x, v - y); f.clip()
            line(f, ((x + (u - x) * a, v), (x + (u - x) * (a + .25), y)), "ffffff", b * 260, .16); f.restore()
        line(f, ((x, y), (u, y), (u, v), (x, v), (x, y)), dk(trim, .2), 3)
        if tod != "day":
            K.quad(f, xd - .32, xd + .32, .55, 2.25, z - .055, "ffe2a0", 1.5)
        K.quad(f, xd - .24, xd + .24, 1.45, 1.68, z - .06, "fffdf6", 1.4); a, b = K.pt(xd, 1.52, z - .06); R.fit(f, "OPEN", a, b, 54, 24, CRIM)
    late(L, tod, on_cam(CS, window))
    q = K.pt(xd + side * -.36, 1.1, z - .06); line(f, (q, (q[0], q[1] - 34)), GOLD, 7)

    def sign():
        x0_, y0, x1_, y1 = K.quad(f, x0 + .3, x1 - .3, 2.92, 3.42, z - .06, dk(trim, .25), 2)
        S.box(f, x0_ + 6, y0 + 6, x1_ - x0_ - 12, y1 - y0 - 12, dk(trim, .25), 6, 1.6)
        R.fit(f, name, (x0_ + x1_) / 2, (y0 + y1) / 2 + 15, (x1_ - x0_) * .84, 44, "fff2cc")
    late(L, tod, on_cam(CS, sign))
    m = L.ctx["mid"]
    K.awning(m, w0 - .15, w1 + .15, 2.86, z - .08, (awn, "fff8ea"), .75)
    if tod != "day":
        L.light("mid", *K.pt((w0 + w1) / 2, 0, z - .9), 420, "ffcf8a", .38)


def cafe_table(c, xm, z, col):
    """Round street table with its pole, plus nothing on it."""
    x, y = K.pt(xm, 0, z); p = K.pz(z)
    S.shadow(c, x, y, .4 * p, .2); oval(c, x, y, .2 * p, .06 * p, "4a4a56", 1.6)
    line(c, ((x, y), (x, y - TABLE_M * p)), "4a4a56", .05 * p); oval(c, x, y - TABLE_M * p, .36 * p, .11 * p, col, 2); oval(c, x, y - TABLE_M * p - 4, .3 * p, .08 * p, lt(col, .3), 1, out=False)


@stage("city_street")
def _street(L, o):
    """City shopping street: bakery, cafe, books, toys, a side street with cars and skyline, crossing, lamps, bench, cafe tables."""
    tod = o["tod"]
    lit = dict(day=0, dusk=.4, storm=.4, sunrise=.1).get(tod, .6)
    f, c = L.ctx["far"], L.ctx["mid"]
    L.night_k = .34
    with CS.on():
        sky_layer(L, tod, 620, seed=31, sun=(1330, 215, 46) if tod in ("day", "sunrise") else ((1320, 470, 60) if tod == "dusk" else ((1330, 170, 40) if tod == "night" else None)), clouds=[(500, 420, 700, 240), (1300, 460, 520, 170), (2050, 400, 700, 230)])
        rng = random.Random(6)
        for z, n, cols in ((90, 13, ("b8c6da", "c6d0e0", "aebdd2")), (52, 9, ("d4c2b8", "c8b4a8", "d8ccbe"))):         # skyline seen down the side street
            for k in range(n):
                xm = (k - n / 2) * z * .085 + rng.uniform(-1, 1); wm = z * .07; hm = z * rng.uniform(.18, .42)
                K.box3(f, xm - wm / 2, xm + wm / 2, z, z + 4, 0, hm, cols[k % 3])
                p = K.pz(z)
                for j in range(int(hm / 3.2)):
                    for i in range(max(2, int(wm / 1.7))):
                        x, y = K.pt(xm - wm / 2 + .8 + i * 1.6, 2 + j * 3.1, z - .1)
                        rect(f, x, y - 1.5 * p, .8 * p, 1.4 * p, "ffd98a" if rng.random() < lit else lt(cols[k % 3], .35), .95)
        # side street in the gap
        grad(f, -20, CS.zy(60), W + 40, CS.zy(CS_Z) - CS.zy(60) + 60, "8a8c98", "767884")
        for s, x0 in ((-1, -2.0), (1, 2.6)):
            K.hquad(f, x0 - (0 if s < 0 else -.0), x0 - s * 1.0, CS_Z, 50, .02, "d2ccc2", 1.6)
        for k in range(14):
            K.hquad(f, .22, .36, 11 + k * 2.6, 12.3 + k * 2.6, .02, "f4f0e0", 0, out=False)
        for x0, x1, z0, hm, cc in ((-9, -2.0, 15.2, 8.5, "d9b48c"), (-9, -2.0, 24, 11, "b98a7a"), (2.6, 9, 15.2, 9.5, "c9a890"), (2.6, 9, 25, 7.5, "e0c8a4")):
            K.box3(f, x0, x1, z0, z0 + 7, 0, hm, cc, side=dk(cc, .12))
            xs = x1 if x1 < 0 else x0
            for j in range(3):
                for i in range(3):
                    K.sidequad(f, xs, z0 + .8 + i * 2, z0 + 2 + i * 2, 1.4 + j * 2.6, 2.9 + j * 2.6, "ffd98a" if rng.random() < lit else "c4dcea", 1.2)
        tl = L.layer("traffic", under=True, off=True)
        K.car_side(tl, .3, 12.2, "f2b733", 1)
        for k, (x0, x1, name, col, awn, kind) in sorted(enumerate(SHOPS), key=lambda q: -abs(q[1][0] + q[1][1])):   # outer houses first
            shop(L, x0, x1, CS_Z, name, col, awn, kind, tod, k + 1 if k != 2 else 2)
        # wide pavement, tactile kerb and road edge at the bottom
        K.sidewalk(c, 2.35, CS_Z, "dcd5c8", 1.1)
        K.hquad(c, -1.9, 2.5, 6.9, CS_Z, .004, "8a8c98", 0, out=False)
        for k in range(6):                                               # zebra into the side street
            K.hquad(c, -1.7 + k * .72, -1.32 + k * .72, 6.95, CS_Z - .05, .006, "f7f4ea", 0, out=False)
        K.hquad(c, -1.95, 2.55, 6.75, 6.9, .005, "e9c86a", 1.2)
        K.sidewalk(c, .8, 2.36, "dcd5c8", 1.1)
        # street furniture
        ppl = L.layer("people", off=True); R.LAYER_Z.setdefault("city_street", {})["people"] = CS.fl(6.6)
        r2 = random.Random(12)
        for xm, z, ps in ((-9.4, 6.9, "walk"), (-2.0, 6.9, "stand"), (2.5, 7.0, "walk"), (9.9, 6.9, "stand"), (-.6, 9.5, "walk")):
            R.kid(ppl, xm, z, r2, ps)
        for xm, z in ((-6.4, 5.7), (6.9, 5.7)):                          # trees in square planters
            K.box3(c, xm - .5, xm + .5, z - .5, z + .5, 0, .42, "b9804e", top="6b4a38"); 
            with_z = z
            x, y = K.pt(xm, .4, with_z); p = K.pz(z)
            line(c, ((x, y), (x, y - 1.7 * p)), "8a6450", .13 * p)
            rg = random.Random(int(xm * 3))
            for _ in range(22):
                a, q = rg.uniform(0, math.tau), rg.uniform(.1, .8)
                oval(c, x + math.cos(a) * q * .95 * p, y - 2.35 * p + math.sin(a) * q * .8 * p, .36 * p, .32 * p, rg.choice(("6aa858", "8cc870", "548e50")), 2)
            for _ in range(8):
                oval(c, x + rg.uniform(-.6, .4) * p, y - rg.uniform(2.3, 3.1) * p, .1 * p, .06 * p, "b4dc94", 1, .8, out=False)
        for xm in (-2.55, 3.15):
            K.streetlamp(L, "mid", xm, 5.6, 3.9, "3a4454", tod not in ("day", "sunrise"))
        K.traffic_light(L, "mid", 2.9, 7.2, 2.5, "g")
        K.bench(c, -4.4, 5.3, 1.7); K.bin_(c, -3.15, 5.35, MINT, .8, .42); K.hydrant(c, -3.1, 2.75, CRIM)
        K.chair(c, 3.85, 5.05, CRIM, "right", "4a4a56", wd=.42); K.chair(c, 5.35, 5.05, CRIM, "left", "4a4a56", wd=.42)
        fr = L.front(CS.zy(5.0)); cafe_table(fr, 4.6, 5.0, "fdfbf6")
        if not o["empty"]:
            p = K.pz(5.0); x, y = K.pt(4.6, TABLE_M + .02, 5.0)
            S.box(fr, x - .16 * p, y - .1 * p, .09 * p, .1 * p, CRIM, 3, 1.4); S.box(fr, x + .08 * p, y - .1 * p, .09 * p, .1 * p, MINT, 3, 1.4)
        x, y = K.pt(1.95, 0, 5.3); p = K.pz(5.3)                          # cafe chalk board
        poly(c, [(x - .3 * p, y), (x + .3 * p, y), (x + .25 * p, y - .95 * p), (x - .25 * p, y - .95 * p)], "b9804e", 2); poly(c, [(x - .24 * p, y - .1 * p), (x + .24 * p, y - .1 * p), (x + .2 * p, y - .88 * p), (x - .2 * p, y - .88 * p)], "2f4a44", 1.5)
        for k, t in enumerate(("TODAY", "CAKE", "TEA")):
            R.fit(c, t, x, y - (.66 - k * .2) * p, .34 * p, .13 * p, ("fff2cc", ROSE, MINT)[k])


register("city_street", CS, dict(center=(0, 4.0), left=(-2.3, 4.0), right=(2.3, 4.0), bakery=(-3.0, 6.6), cafe=(3.6, 6.4), crossing=(.3, 7.3), front=(0, 3.0), walk_l=(-3.9, 4.3), walk_r=(3.9, 4.3), exit_l=(-7, 4.0), exit_r=(7, 4.0)),
         [box_floor(12, 2.5, 7.6), [(-1.9, 40), (2.5, 40), (2.5, 7.5), (-1.9, 7.5)]],
         [("bench", -5.3, -3.5, 5.05, 5.55), ("bin", -3.38, -2.92, 5.35, 5.8), ("lamp_l", -2.65, -2.45, 5.5, 5.7), ("lamp_r", 3.05, 3.25, 5.5, 5.7), ("tree_l", -6.95, -5.9, 5.2, 6.2),
          ("tree_r", 6.4, 7.45, 5.2, 6.2), ("tables", 3.6, 5.6, 4.7, 5.35), ("board", 1.65, 2.25, 5.2, 5.5), ("light", 2.8, 3.0, 7.1, 7.3), ("hydrant", -3.3, -2.9, 2.6, 2.9)],
         seats=dict(bench_l=(-4.85, 5.25, "front"), bench_r=(-3.95, 5.25, "front"), cafe_l=(3.85, 5.05, "right"), cafe_r=(5.35, 5.05, "left")),
         doors=dict(bakery=CS.door(-2.85, CS_Z, .88, 2.4), cafe=CS.door(3.45, CS_Z, .88, 2.4)), framings=dict(bench=(660, 850, 950), cafe=(2150, 850, 950), street=(1260, 560, 1100)), z_main=4.0,
         note="People stand on the wide pavement. +withtraffic = taxi in the side street (shift the layer in x). rename shops with text={'HONEY BAKERY': ...}.")

# ================================================================== SUPERMARKET
SM = Cam(560, 1.9, 1080)
SM_Z, SM_HW = 9.2, 5.6


def product_shelf(c, xm, z0, z1, side, rng, hm=2.0):
    """Gondola along the aisle (plane x = xm, goods face the aisle): 4 shelves of boxes, bottles, tins in rows."""
    g = -1 if side == "l" else 1
    back = xm + g * .55
    a, b = min(xm, back), max(xm, back)
    K.box3(c, a, b, z0, z1, 0, hm, "e9e6dc", top="f7f5ee")
    K.sidequad(c, xm, z0, z1, .0, .14, dk(VIO, .1), 1.5)
    hs = [.16, .62, 1.08, 1.54]
    for hh in hs:
        K.sidequad(c, xm, z0, z1, hh, hh + .4, "b9b4a8", 0, out=False)
    pal = (CRIM, "f2b733", "5aa86a", "5aa0c8", ROSE, "fdfbf6", "e8785a", "8a6fb4", "8fc7a8")
    for hh in hs:
        z = z1 - .05
        while z > z0 + .1:                                               # far to near
            wd = rng.choice((.16, .2, .26)); n = rng.randint(2, 4); cc = rng.choice(pal); kind = rng.randint(0, 2); hh_ = rng.uniform(.22, .34)
            for _ in range(n):
                if z - wd < z0 + .04:
                    z = z0; break
                q = [K.pt(xm, hh + .03, z), K.pt(xm, hh + .03 + hh_, z), K.pt(xm, hh + .03 + hh_, z - wd * .88), K.pt(xm, hh + .03, z - wd * .88)]
                poly(c, q, cc, 1.2)
                m = [K.pt(xm, hh + .03 + hh_ * u, z - wd * v) for u, v in ((.3, .1), (.68, .1), (.68, .78), (.3, .78))]
                poly(c, m, lt(cc, .6) if cc != "fdfbf6" else MINT, 0, .9, out=False)
                if kind == 1:
                    poly(c, [K.pt(xm, hh + .03 + hh_, z - wd * .25), K.pt(xm, hh + .09 + hh_, z - wd * .3), K.pt(xm, hh + .09 + hh_, z - wd * .55), K.pt(xm, hh + .03 + hh_, z - wd * .6)], dk(cc, .3), 1)
                z -= wd
            z -= .04
        K.sidequad(c, xm - g * .012, z0, z1, hh - .03, hh + .035, WHITE, 1.4)
        for k in range(int((z1 - z0) / .5)):
            zz = z0 + .2 + k * .5
            K.sidequad(c, xm - g * .016, zz, zz + .16, hh - .022, hh + .03, "f7d048", 0, out=False)


@stage("supermarket")
def _market(L, o):
    """Supermarket: main aisle between full shelves, fruit stand, fridge wall at the back, checkout with belt in front right."""
    tod = o["tod"]
    L.interior = True
    f, c, sk = L.ctx["far"], L.ctx["mid"], L.ctx["sky"]
    rng = random.Random(77)
    zw = SM_Z
    with SM.on():
        K.room(L, zw, SM_HW * 2, 3.4, "f4f1e6", "eae6d8", ("eee9dc", "dcd6c6"), "tile", .7, "f7f6f0", "panel", (3, 4), "c8c2b4", wains=(.18, VIO), light_col="fff6dc")
        # back wall: glass fridges with milk and juice, sign band
        K.quad(f, -SM_HW, SM_HW, 2.6, 3.2, zw - .02, VIO, 1.8)
        x, y = K.pt(0, 2.79, zw - .03); R.fit(f, "FRESH MARKET", x, y, 420, 42, "fff6dc")
        for xm, t in ((-4.0, "DAIRY"), (4.0, "DRINKS")):
            x, y = K.pt(xm, 2.8, zw - .03); R.fit(f, t, x, y, 200, 30, "f7e7a8")
        for k in range(7):
            x0 = -4.55 + k * 1.3
            K.quad(f, x0, x0 + 1.24, .1, 2.45, zw - .05, "8a96a4", 1.8); K.quad(f, x0 + .06, x0 + 1.18, .22, 2.38, zw - .06, "dcf0f8", 1.4)
            for j in range(4):
                hh = .3 + j * .53
                K.quad(f, x0 + .06, x0 + 1.18, hh - .04, hh, zw - .065, "a9b4c0", 1)
                for i in range(6):
                    u = x0 + .1 + i * .18; cc = ((WHITE, "8fd0f0", ROSE), (CRIM, "f2b733", "5aa86a"))[k > 3][(i // 2 + j + k) % 3]
                    K.quad(f, u, u + .13, hh, hh + .26, zw - .07, cc, 1); K.quad(f, u + .03, u + .1, hh + .26, hh + .33, zw - .07, dk(cc, .2), .8)
            line(f, (K.pt(x0 + 1.12, .9, zw - .08), K.pt(x0 + 1.12, 1.5, zw - .08)), "5a6470", 5)
            line(f, (K.pt(x0 + .2, .4, zw - .08), K.pt(x0 + .55, 2.2, zw - .08)), "ffffff", 12, .22)
        ppl = L.layer("people", under=False, off=True); R.LAYER_Z.setdefault("supermarket", {})["people"] = SM.fl(7.2)
        r2 = random.Random(3); R.kid(ppl, -.9, 7.8, r2, "stand", face=-.6); R.kid(ppl, .8, 7.2, r2, "walk")
        # side aisles far, then the two main gondolas
        for xm, sd in ((-4.7, "l"), (4.7, "r")):
            product_shelf(c, xm, 4.6, 8.4, sd, rng)
        product_shelf(c, -2.3, 5.0, 8.2, "l", rng); product_shelf(c, 2.3, 5.0, 8.2, "r", rng)
        for g, xm in ((-1, -2.57), (1, 2.57)):                            # end caps facing us
            K.quad(c, xm - .27, xm + .27, 0, 2.0, 4.99, "f4f1e6", 1.6); K.quad(c, xm - .27, xm + .27, 1.72, 2.25, 4.98, CRIM if g < 0 else "f2b733", 1.6)
            x, y = K.pt(xm, 1.9, 4.97); R.fit(c, "SALE" if g < 0 else "NEW", x, y, 100, 44, WHITE if g < 0 else NAVY)
            for j in range(3):
                K.quad(c, xm - .27, xm + .27, .2 + j * .5, .25 + j * .5, 4.97, "a9b4a8", 1)
                for i in range(3):
                    cc = (("e8785a", GOLD, MINT), ("5aa0c8", ROSE, WHITE))[g > 0][(i + j) % 3]
                    K.quad(c, xm - .24 + i * .165, xm - .1 + i * .165, .25 + j * .5, .56 + j * .5, 4.96, cc, 1.2); K.quad(c, xm - .22 + i * .165, xm - .12 + i * .165, .33 + j * .5, .47 + j * .5, 4.955, lt(cc, .6), 0, out=False)
        # hanging aisle signs
        for xm, t in ((0, "2"),):
            for s in (-.5, .5):
                line(c, (K.pt(xm + s, 3.4, 4.9), K.pt(xm + s, 3.2, 4.9)), "8a96a4", 3)
            K.quad(c, xm - .75, xm + .75, 2.82, 3.22, 4.9, "3a4a5c", 1.8); x, y = K.pt(xm, 2.95, 4.89); R.fit(c, "AISLE " + t, x, y, 210, 40, "fff6dc")
        # fruit stand left front: three sloped crates on a wooden table
        fr = L.front(SM.zy(3.65))
        K.box3(fr, -4.3, -2.0, 3.65, 4.5, 0, .55, "b9804e", top="a06c40")
        for k, cc in enumerate((("d8402f", "e8604a"), ("f2a62e", "f7bd52"), ("7ab648", "9ccb6a"))):
            x0 = -4.24 + k * .76
            poly(fr, [K.pt(x0, .55, 3.68), K.pt(x0 + .7, .55, 3.68), K.pt(x0 + .7, .86, 4.45), K.pt(x0, .86, 4.45)], "8a5a38", 1.8)
            for j in (3, 2, 1, 0):
                for i in range(5):
                    x, y = K.pt(x0 + .09 + i * .13 + (j % 2) * .03, .62 + j * .085, 3.76 + j * .2); q = K.pz(3.76 + j * .2)
                    oval(fr, x, y, .068 * q, .064 * q, cc[(i + j) % 2], 1.5); oval(fr, x - .02 * q, y - .025 * q, .018 * q, .012 * q, "ffffff", 1, .5, out=False)
            K.quad(fr, x0 + .02, x0 + .68, .36, .56, 3.63, "c98f5a", 1.6); K.quad(fr, x0 + .22, x0 + .48, .38, .53, 3.62, "fff6dc", 1.2)
            x, y = K.pt(x0 + .35, .42, 3.61); R.fit(fr, ("1.20", "0.90", "1.50")[k], x, y, 60, 26, CRIM)
        # checkout right front
        ck = L.front(SM.zy(3.3))
        K.box3(ck, 1.9, 4.5, 3.3, 3.95, 0, .82, VIO, top="5a6470"); K.hquad(ck, 2.0, 3.55, 3.4, 3.85, .825, "3a4250", 1.6)
        for k in range(8):
            line(ck, (K.pt(2.1 + k * .2, .827, 3.4), K.pt(2.1 + k * .2, .827, 3.85)), "525c6c", 2)
        K.quad(ck, 1.95, 4.45, .58, .66, 3.29, GOLD, 1.3)
        x, y = K.pt(3.95, .82, 3.6); p = K.pz(3.6)
        S.box(ck, x - .2 * p, y - .16 * p, .4 * p, .16 * p, "e9e6dc", 5, 1.8); poly(ck, [(x - .17 * p, y - .16 * p), (x + .13 * p, y - .16 * p), (x + .17 * p, y - .42 * p), (x - .13 * p, y - .42 * p)], "4a5464", 1.8); poly(ck, [(x - .12 * p, y - .2 * p), (x + .1 * p, y - .2 * p), (x + .13 * p, y - .38 * p), (x - .09 * p, y - .38 * p)], "9fd8c0", 1.2)
        if not o["empty"]:
            for k, (dx, w_, h_, cc) in enumerate(((2.3, .14, .22, "f2b733"), (2.62, .1, .26, WHITE), (2.95, .2, .12, CRIM))):
                x, y = K.pt(dx, .83, 3.6); S.box(ck, x - w_ / 2 * p, y - h_ * p, w_ * p, h_ * p, cc, 4, 1.6); rect(ck, x - w_ * .35 * p, y - h_ * .65 * p, w_ * .7 * p, h_ * .3 * p, lt(cc, .55) if cc != WHITE else "8fd0f0")
        x, y = K.pt(4.35, .82, 3.5); line(ck, ((x, y), (x, y - .9 * p)), "8a96a4", 7); S.box(ck, x - .17 * p, y - 1.15 * p, .34 * p, .3 * p, "f7d048", 6, 1.8); R.fit(ck, "2", x, y - .92 * p, 70, .25 * p, NAVY)
        # shopping trolley standing in the aisle's mouth
        tr = L.front(SM.zy(4.35)); trolley(tr, -1.35, 4.4)
    if tod != "day":
        R.tame_lights(L, .22)
        R.warm_night(L, (.66, .70, .80), (4, 6, 12)) if tod in ("night", "storm") else R.home_grade(L, tod)


def trolley(c, xm, z):
    x, y = K.pt(xm, 0, z); p = K.pz(z)
    S.shadow(c, x, y, .45 * p, .2)
    for dx in (-.26, .26):
        oval(c, x + dx * p, y - .06 * p, .06 * p, .06 * p, "3a4250", 1.6)
    line(c, ((x - .28 * p, y - .12 * p), (x + .3 * p, y - .12 * p)), "8a96a4", 7); line(c, ((x - .24 * p, y - .12 * p), (x - .3 * p, y - .45 * p)), "8a96a4", 7)
    pts = [(x - .36 * p, y - .45 * p), (x + .34 * p, y - .5 * p), (x + .42 * p, y - .86 * p), (x - .44 * p, y - .9 * p)]
    poly(c, pts, "dfe6ec", 2, .55)
    for k in range(1, 9):
        u = k / 9
        a = (pts[0][0] + (pts[1][0] - pts[0][0]) * u, pts[0][1] + (pts[1][1] - pts[0][1]) * u); b = (pts[3][0] + (pts[2][0] - pts[3][0]) * u, pts[3][1] + (pts[2][1] - pts[3][1]) * u)
        line(c, (a, b), "8a96a4", 3)
    for v in (.33, .66):
        line(c, ((pts[0][0] + (pts[3][0] - pts[0][0]) * v, pts[0][1] + (pts[3][1] - pts[0][1]) * v), (pts[1][0] + (pts[2][0] - pts[1][0]) * v, pts[1][1] + (pts[2][1] - pts[1][1]) * v)), "8a96a4", 3)
    line(c, (pts[3], pts[2]), "6a7684", 6); line(c, (pts[3], (pts[3][0] - .14 * p, pts[3][1] - .07 * p)), CRIM, 12)


register("supermarket", SM, dict(center=(0, 4.3), left=(-1.9, 3.2), right=(1.35, 4.6), aisle=(0, 6.6), aisle_far=(0, 8.4), fruit=(-3.1, 3.2), customer=(1.5, 3.4), cashier=(3.3, 4.35), front=(0, 2.7)),
         [box_floor(5.4, 1.2, 8.9)], [("shelf_l", -2.85, -2.3, 5.0, 8.2), ("shelf_r", 2.3, 2.85, 5.0, 8.2), ("fruit", -4.3, -2.0, 3.65, 4.5), ("checkout", 1.9, 4.5, 3.3, 3.95), ("trolley", -1.8, -.9, 4.3, 4.55),
                                      ("shelf_l2", -5.25, -4.7, 4.6, 8.4), ("shelf_r2", 4.7, 5.25, 4.6, 8.4)],
         tops=dict(belt=SM.top(2.0, 3.55, .82, 3.4)), props=dict(till=SM.P2(3.95, 1.1, 3.6), belt=SM.P2(2.7, .83, 3.6), trolley=SM.P2(-1.35, .9, 4.4)), framings=dict(checkout=(2050, 860, 1000), aisle=(1200, 700, 1000)), z_main=4.3,
         note="cashier stands behind the checkout front (feet y above its base). People between the gondolas use aisle / aisle_far.")

# ================================================================== ROOFTOP
RT = Cam(600, 1.8, 1080)


def skyline(L, f, tod, seed, base_h=-26, layers=((150, 60, ("b9c8dc", "c8d4e4", "aabdd4")), (90, 44, ("9fb2c8", "b4c0d0", "8fa4bc")), (52, 26, ("c4a494", "a88a80", "d0b8a4")))):
    """City below and behind a roof: three depth layers of towers whose feet are far under the camera."""
    rng = random.Random(seed)
    lit = dict(day=0, sunrise=.12, dusk=.4, storm=.35).get(tod, .5)
    for z, top, cols in layers:
        p = K.pz(z)
        xm = -z * 1.2
        while xm < z * 1.2:
            wm = rng.uniform(.09, .15) * z; hm = top * rng.uniform(-.25, .5)
            cc = rng.choice(cols)
            K.box3(f, xm, xm + wm, z, z + 6, base_h, hm, cc)
            if rng.random() < .35:
                a = K.pt(xm + wm / 2, hm, z); line(f, (a, (a[0], a[1] - rng.uniform(3, 7) * p)), dk(cc, .3), 3)
            elif rng.random() < .3:
                K.box3(f, xm + wm * .3, xm + wm * .7, z + .5, z + 3, hm, hm + 2.2, dk(cc, .08))
            st = max(2.2, 11 / p)
            for j in range(int((hm - base_h) / st)):
                for i in range(int(wm / st)):
                    x, y = K.pt(xm + st * (.3 + i), hm - st * (.8 + j), z - .05)
                    if y > H:
                        break
                    rect(f, x, y - .45 * st * p, .42 * st * p, .5 * st * p, "ffd98a" if rng.random() < lit else lt(cc, .3))
            xm += wm + rng.uniform(.0, .03) * z


@stage("rooftop")
def _roof(L, o):
    """City rooftop: parapet with a skyline behind it, water tower, stair house with door, vents, string lights, sofa on pallets, plants."""
    tod = o["tod"]
    f, c = L.ctx["far"], L.ctx["mid"]
    L.night_k = .36
    lit = tod not in ("day", "sunrise")
    with RT.on():
        sky_layer(L, tod, 600, seed=44, sun=(1650, 180, 52) if tod in ("day",) else ((1500, 500, 74) if tod in ("dusk", "sunrise") else ((1700, 170, 50) if tod == "night" else None)),
                  clouds=[(420, 430, 760, 270), (1420, 330, 520, 160), (2080, 470, 700, 240)])
        skyline(L, f, tod, 9)
        # roof slab, gravel seams, parapet at the back
        K.ground_band(c, .8, 7.6, "b9b0a8", "c9c0b6")
        for z in (2.0, 3.1, 4.2, 5.3, 6.4):
            line(c, (K.pt(-20, 0, z), K.pt(20, 0, z)), "a89e96", 2.5)
        for k in range(-9, 10):
            line(c, (K.pt(k * 1.5, 0, 7.5), K.pt(k * 1.5, 0, .9)), "a89e96", 2.5)
        rg = random.Random(2)
        for _ in range(260):
            x, y = K.pt(rg.uniform(-8, 8), 0, rg.uniform(1.6, 7.4)); oval(c, x, y, 3.4, 1.6, rg.choice(("a59b93", "d6cec4")), 1, .8, out=False)
        K.box3(c, -16, 16, 7.4, 7.75, 0, .85, "b56a50", top="d8d0c6"); K.box3(c, -16, 16, 7.32, 7.8, .85, .97, "ddd6cc", top="eee8de")
        for j in range(4):
            line(c, (K.pt(-16, .17 + j * .2, 7.39), K.pt(16, .17 + j * .2, 7.39)), "9a5642", 2)
            for k in range(-24, 25):
                a = k * .62 + (j % 2) * .31; line(c, (K.pt(a, .17 + j * .2, 7.39), K.pt(a, min(.85, .37 + j * .2), 7.39)), "9a5642", 2)
        # stair house left
        K.box3(c, -7.6, -3.9, 5.6, 7.3, 0, 2.75, "e4d3bc", top="d0c4b4", side="c4b29c"); K.box3(c, -7.75, -3.75, 5.45, 7.4, 2.75, 2.93, "8a7a70")
        K.quad(c, -5.55, -4.45, 0, 2.15, 5.59, WHITE, 2); K.quad(c, -5.46, -4.54, .02, 2.07, 5.58, VIO, 2); K.quad(c, -5.3, -4.7, 1.15, 1.85, 5.57, "cfe4ee", 1.5)
        x, y = K.pt(-4.66, 1.0, 5.57); oval(c, x, y, 9, 9, GOLD, 1.4)
        x, y = K.pt(-5.0, 2.36, 5.5); S.box(c, x - 26, y - 14, 52, 20, "4a4a56", 6, 1.6)
        if lit:
            L.light("mid", x, y + 12, 360, "ffd890", .6)
        x, y = K.pt(-6.6, 1.75, 5.58); S.box(c, x - 60, y - 40, 120, 74, "c9c4ba", 4, 1.8)
        for k in range(5):
            line(c, ((x - 48, y - 28 + k * 13), (x + 48, y - 28 + k * 13)), "8d8880", 4)
        # water tower right behind the parapet line
        zt = 6.7
        for dx, dz in ((-.75, .5), (.75, .5), (-.75, -.4), (.75, -.4)):
            line(c, (K.pt(5.9 + dx, 0, zt + dz), K.pt(5.9 + dx * .85, 2.2, zt + dz)), "6a4a3a", 13)
        line(c, (K.pt(5.15, .5, zt - .4), K.pt(6.6, 1.9, zt - .4)), "6a4a3a", 7); line(c, (K.pt(6.65, .5, zt - .4), K.pt(5.2, 1.9, zt - .4)), "6a4a3a", 7)
        x, y = K.pt(5.9, 2.2, zt); p = K.pz(zt)
        S.box(c, x - 1.05 * p, y - 1.75 * p, 2.1 * p, 1.75 * p, "a8744a", 6, 2.5)
        for k in range(1, 9):
            line(c, ((x + (-1.05 + k * .233) * p, y - 1.74 * p), (x + (-1.05 + k * .233) * p, y)), "8a5a38", 2.5)
        for h_ in (.35, .95, 1.5):
            line(c, ((x - 1.06 * p, y - h_ * p), (x + 1.06 * p, y - h_ * p)), "5a4a44", 6)
        poly(c, [(x - 1.2 * p, y - 1.72 * p), (x + 1.2 * p, y - 1.72 * p), (x, y - 2.5 * p)], "7a5648", 2.5)
        # air unit and vent pipes
        K.box3(c, 2.6, 3.9, 6.3, 7.0, .08, .85, "c8ced4"); x, y = K.pt(3.25, .46, 6.29); p = K.pz(6.3)
        oval(c, x, y, .3 * p, .3 * p, "8a949e", 2)
        for k in range(6):
            a = k * math.pi / 6; line(c, ((x - math.cos(a) * .28 * p, y - math.sin(a) * .28 * p), (x + math.cos(a) * .28 * p, y + math.sin(a) * .28 * p)), "c8ced4", 3)
        for xm, h_ in ((-2.9, .9), (-2.5, .65)):
            x, y = K.pt(xm, 0, 6.8); p = K.pz(6.8); S.box(c, x - .08 * p, y - h_ * p, .16 * p, h_ * p, "aeb4ba", 3, 1.8); poly(c, [(x - .17 * p, y - h_ * p), (x + .17 * p, y - h_ * p), (x, y - (h_ + .16) * p)], "8a949e", 1.8)
        # hangout: pallet sofa with cushions, crate table, rug, planters, lights on poles
        K.rug(c, .3, 4.7, 3.4, 1.5, "c8614a", "e08a6c")
        K.box3(c, -.95, 1.55, 5.0, 5.85, .06, .2, "b98a5a", top="a87848")
        for k in range(6):
            K.quad(c, -.9 + k * .42, -.62 + k * .42, .0, .07, 5.02, "8a6238", 1.2)
        K.box3(c, -.95, 1.55, 5.62, 5.85, .2, .82, "5fae9a"); K.box3(c, -.95, 1.55, 5.0, 5.62, .2, .30, "6fbca8", top="86ccba")
        for k in (-.12, .72):
            line(c, (K.pt(k, .3, 5.0), K.pt(k, .3, 5.6)), "4a8c7a", 4)
        for xm, cc in ((-.62, "f2c25a"), (1.2, ROSE)):
            x, y = K.pt(xm, .32, 5.5); p = K.pz(5.5); S.box(c, x - .19 * p, y - .33 * p, .38 * p, .33 * p, cc, .09 * p, 2)
        for xm, z in ((-1.75, 5.5), (2.25, 5.5)):
            K.box3(c, xm - .3, xm + .3, z - .25, z + .25, 0, .4, "b9804e", top="6b4a38"); x, y = K.pt(xm, .4, z); p = K.pz(z)
            for k in range(11):
                a = -1.25 + k * .25; ln = (.5 + .22 * ((k * 3) % 4) / 3) * p
                line(c, ((x + (k - 5) * .035 * p, y), (x + math.sin(a) * ln * .8, y - math.cos(a) * ln)), ("5a9a5e", "74b46a", "4a8656")[k % 3], .05 * p)
        lx = L.layer("laundry"); R.LAYER_Z.setdefault("rooftop", {})["laundry"] = RT.fl(6.55)
        a, b = K.pt(-3.7, 2.35, 6.55), K.pt(4.4, 2.35, 6.55)
        for q in (a, b):
            g = K.pt(-3.7 if q is a else 4.4, 0, 6.55); line(lx, (g, (q[0], q[1] - 12)), "6a5a50", 11)
        pts = [(a[0] + (b[0] - a[0]) * k / 40, a[1] + 26 * math.sin(math.pi * k / 40)) for k in range(41)]
        line(lx, pts, "f4efe4", 3)
        p = K.pz(6.55)
        for k, (u, cc, kind) in enumerate(((.13, "f2c25a", 0), (.2, WHITE, 1), (.29, ROSE, 0), (.72, MINT, 1), (.81, "e8785a", 0), (.9, WHITE, 0))):
            x, y = a[0] + (b[0] - a[0]) * u, a[1] + 26 * math.sin(math.pi * u)
            if kind:
                S.box(lx, x - .3 * p, y, .6 * p, .8 * p, cc, 4, 2); line(lx, ((x - .3 * p, y + .62 * p), (x + .3 * p, y + .62 * p)), dk(cc, .2), 4)
            else:
                poly(lx, [(x - .18 * p, y), (x - .38 * p, y + .16 * p), (x - .28 * p, y + .3 * p), (x - .19 * p, y + .24 * p), (x - .19 * p, y + .66 * p), (x + .19 * p, y + .66 * p), (x + .19 * p, y + .24 * p), (x + .28 * p, y + .3 * p), (x + .38 * p, y + .16 * p), (x + .18 * p, y), (x, y + .06 * p)], cc, 2)
        fr = L.front(RT.zy(4.35)); K.box3(fr, -.05, .75, 4.35, 4.85, 0, .4, "c99a5e", top="d8ac72")
        for k in range(3):
            K.quad(fr, -.03, .73, .03 + k * .13, .13 + k * .13, 4.34, "b98a5a", 1.5)
        if not o["empty"]:
            x, y = K.pt(.2, .41, 4.55); p = K.pz(4.55); S.box(fr, x - .05 * p, y - .11 * p, .1 * p, .11 * p, WHITE, 4, 1.6); S.box(fr, x + .22 * p, y - .13 * p, .09 * p, .13 * p, CRIM, 3, 1.6)
        for x0, x1 in ((-3.7, 1.9), (1.9, 7.6)):                          # bulbs from the stair house over the sofa
            n = 9
            A, B = K.pt(x0, 2.9, 5.6), K.pt(x1, 2.9, 5.6)
            bl = [(A[0] + (B[0] - A[0]) * k / 40, A[1] + 70 * math.sin(math.pi * k / 40)) for k in range(41)]
            line(c, bl, "4a4048", 3)
            for k in range(n):
                u = (k + .5) / n; x, y = A[0] + (B[0] - A[0]) * u, A[1] + 70 * math.sin(math.pi * u) + 11
                oval(c, x, y, 9, 12, "fff0b8", 1.6)
                if lit:
                    L.light("mid", x, y, 60, "ffd27a", .9)
        g, t = K.pt(1.9, 0, 5.95), K.pt(1.9, 2.95, 5.6); line(c, (g, t), "6a5a50", 11)
        if lit:
            L.light("mid", *K.pt(.3, 0, 4.9), 760, "ffc878", .34)


register("rooftop", RT, dict(center=(-.6, 3.7), left=(-2.6, 4.0), right=(2.6, 4.0), edge=(-1.6, 6.9), edge_r=(1.0, 6.9), door=(-5.0, 5.1), front=(.2, 2.8), exit_r=(6, 4.2)),
         [box_floor(7, 1.3, 7.2)], [("stair_house", -7.75, -3.75, 5.45, 7.4), ("sofa", -.95, 1.55, 5.0, 5.85), ("table", -.05, .75, 4.35, 4.85), ("plant_l", -2.05, -1.45, 5.25, 5.75), ("plant_r", 1.95, 2.55, 5.25, 5.75),
                                    ("air", 2.6, 3.9, 6.3, 7.0), ("tower", 5.0, 6.8, 6.2, 7.3), ("pipes", -3.1, -2.35, 6.7, 6.95)],
         seats=dict(sofa_l=(-.5, 5.3, "front"), sofa_c=(.3, 5.3, "front"), sofa_r=(1.1, 5.3, "front")), doors=dict(stairs=RT.door(-5.0, 5.6, .92, 2.07)), framings=dict(edge=(1000, 620, 900), sofa=(1260, 800, 950)), z_main=3.7,
         note="edge / edge_r = at the parapet (.97 m high): the skyline is behind them. laundry layer sits just in front of the parapet: hide it for clean skyline shots.")
