"""island sea sets: ferry (deck wide: day / storm / +mirror), ferry_rail (close at the rail: day / +mirror),
sea_escape (red: island + erupting mountain from the sea, boats as layers), rescue_ship (morning: hull + rope ladder,
boats as layers). Registered into is_sets.
Layers: dolphins (OFF, +withdolphins), jackets = life-jacket box (ON, +nojackets), raft / boat (OFF)."""
import math
import random

import is_sets as S
from is_sets import (F, W, H, PPM, CREAM, INK, P, box, rect, poly, oval, line, grad, halo, label, shadow, lt, dk, mk, rc,
                     stage)
import is_nature as N

NAMES = ["ferry", "ferry:storm", "ferry+mirror", "ferry_rail", "ferry_rail+mirror", "sea_escape:red", "rescue_ship", "ferry_rail+withdolphins", "sea_escape:red+withboat+withraft", "rescue_ship+withboat+withraft"]


# ------------------------------------------------------------------ shared ship bits
def dolphin(c, x, y, ln, ang=-.5, d=1, col="6f8fb0"):
    """Arcing dolphin, centre x,y, length ln px, ang = body pitch. Lead QA 12-22: rounded forehead (melon), blunt beak,
    curved back, hooked dorsal fin, horizontal flukes, smile. The old straight fins read as a shark."""
    c.save()
    c.translate(x, y)
    c.rotate(ang * d)
    c.scale(d * ln, ln)
    lw = max(1.4, ln * .011) / ln
    def fill(cc, w=lw):
        c.set_source_rgb(*S.I.C(cc)); c.fill_preserve()
        c.set_source_rgb(*S.I.C(dk(col, .42))); c.set_line_width(w); c.stroke()
    # flukes: two rounded lobes seen a little from above
    c.move_to(-.45, .075)
    c.curve_to(-.52, .03, -.60, -.02, -.66, .0); c.curve_to(-.62, .05, -.59, .09, -.585, .125)
    c.curve_to(-.61, .16, -.62, .20, -.60, .245); c.curve_to(-.54, .23, -.48, .17, -.44, .115)
    c.close_path(); fill(dk(col, .1))
    # hooked dorsal fin, its base hidden by the back
    c.move_to(.06, -.12); c.curve_to(.02, -.21, -.06, -.265, -.13, -.26)
    c.curve_to(-.095, -.21, -.10, -.15, -.12, -.09); c.close_path(); fill(dk(col, .1))
    # body: tail stock -> back -> melon -> beak -> chin -> belly
    c.move_to(-.47, .10)
    c.curve_to(-.30, -.03, -.16, -.13, .04, -.13)
    c.curve_to(.18, -.13, .31, -.11, .355, -.02)
    c.curve_to(.40, -.015, .46, .005, .485, .03); c.curve_to(.495, .055, .47, .07, .44, .07)
    c.curve_to(.36, .09, .28, .12, .16, .125)
    c.curve_to(-.05, .135, -.25, .09, -.47, .10); c.close_path()
    p = c.copy_path(); fill(col)
    c.save(); c.append_path(p); c.clip()                                     # pale belly inside the outline
    c.move_to(.46, .055); c.curve_to(.30, .03, .16, .045, 0, .07); c.curve_to(-.15, .09, -.3, .1, -.47, .11)
    c.line_to(-.47, .3); c.line_to(.6, .3); c.close_path()
    c.set_source_rgb(*S.I.C("e6eef4")); c.fill(); c.restore()
    c.append_path(p); c.set_source_rgb(*S.I.C(dk(col, .42))); c.set_line_width(lw); c.stroke()
    c.move_to(.475, .045); c.curve_to(.42, .05, .36, .045, .325, .015)      # smile
    c.set_source_rgb(*S.I.C(dk(col, .5))); c.set_line_width(lw * .9); c.stroke()
    c.move_to(.17, .07); c.curve_to(.13, .14, .07, .20, -.005, .215)        # flipper, swept back
    c.curve_to(.01, .16, .03, .11, .07, .065); c.close_path(); fill(dk(col, .1))
    c.arc(.29, -.02, .017, 0, 6.2832); c.set_source_rgb(*S.I.C("1b1820")); c.fill()
    c.arc(.295, -.026, .006, 0, 6.2832); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()


def rail(c, x0, x1, base, s, col="f4f4f0", posts=1.6, bars=3, hm=1.1, lw=2.5):
    top = base - hm * s
    x = x0
    while x <= x1 + 1:
        box(c, x - .04 * s, top, .08 * s, hm * s, col, 2, lw)
        x += posts * s
    for k in range(bars):
        y = top + (hm * s) * k / bars
        box(c, x0, y - .03 * s, x1 - x0, .06 * s if k else .09 * s, col if k else lt(col, .1), 2, lw * .8)
    return top


def bench_front(c, x, g, wm, s, col="4f8fb8"):
    """Deck bench seen from the front: seat .45 m, backrest, steel legs."""
    w = wm * s
    shadow(c, x, g, w * .55, .22)
    for k in (-1, 1):
        box(c, x + k * w * .42 - .03 * s, g - .45 * s, .06 * s, .45 * s, "7a8088", 2, 2)
    for k in (-1, 1):                                                          # backrest posts
        box(c, x + k * w * .42 - .025 * s, g - .97 * s, .05 * s, .5 * s, "7a8088", 2, 2)
    for k in range(3):                                                         # backrest slats (behind the sitter)
        box(c, x - w / 2, g - .95 * s + k * .14 * s, w, .1 * s, col if k % 2 == 0 else lt(col, .08), 4, 2)
    box(c, x - w / 2 - .03 * s, g - .5 * s, w + .06 * s, .08 * s, lt(col, .1), 3, 2.5)  # seat front edge
    return g - .46 * s


def jacket_box(c, x, g, s, opened=False):
    w, h = 1.3 * s, .62 * s
    shadow(c, x, g, w * .6, .25)
    box(c, x - w / 2, g - h, w, h, "f08a2c", 4, 2.5)
    box(c, x - w / 2 + 8, g - h * .78, w - 16, h * .36, "fff4dc", 3, 1.5)
    label(c, "LIFE JACKETS", x, g - h * .5, h * .18, "c0451a")
    for k in (-1, 1):
        box(c, x + k * w * .38 - 8, g - h - 4, 16, 12, "6b6b6b", 2, 1.5)
    if opened:
        poly(c, [(x - w / 2, g - h), (x + w / 2, g - h), (x + w / 2 - 10, g - h - .55 * s), (x - w / 2 + 10, g - h - .55 * s)],
             "e07a22", 2.5)
        for k in range(4):
            box(c, x - w * .4 + k * w * .2, g - h - .1 * s, w * .18, .14 * s, "ff9a3a", 4, 1.5)
    else:
        box(c, x - w / 2 - 5, g - h - .1 * s, w + 10, .12 * s, "e07a22", 4, 2.5)


def raft_draw(c, x, g, s, n=11, col="d4bd6e"):
    """Bamboo raft for thirty, seen from the side/front at the water line g (top deck y = g - .35 m)."""
    w = n * .5 * s
    shadow(c, x, g + .05 * s, w * .55, .25)
    for k in range(n):
        xx = x - w / 2 + (k + .5) * w / n
        N.bamboo(c, xx, g - .38 * s, xx, g, w / n * .95, col if k % 2 else S.lt(col, .1), 2)
    for v in (.12, .3):
        N.plank(c, x - w / 2 - .1 * s, g - v * s, x + w / 2 + .1 * s, g - v * s, .1 * s, "9a7048", 2)
        for k in range(n + 1):
            line(c, ((x - w / 2 + k * w / n, g - v * s - .07 * s), (x - w / 2 + k * w / n, g - v * s + .07 * s)), "6b5038", 2)
    # mast with a patched sail (ferry banner cloth)
    mx = x + w * .1
    N.bamboo(c, mx, g - .38 * s, mx, g - 4.2 * s, .14 * s, "c9b070", 2)
    poly(c, [(mx + 5, g - 4.0 * s), (mx + 1.9 * s, g - 1.1 * s), (mx + 5, g - 1.0 * s)], "f4efe2", 2.5)
    poly(c, [(mx + 5, g - 2.6 * s), (mx + 1.0 * s, g - 2.6 * s * .92), (mx + 1.25 * s, g - 1.7 * s), (mx + 5, g - 1.7 * s)],
         "f2b8a8", 1.5)
    return g - .38 * s


def big_boat(c, x, g, s, col="b98a5a"):
    """Omar's boat: big, slow, ugly — planks of ferry wood, patched, a bent mast and a ferry seat as the helm."""
    w = 7.5 * s
    hh = 1.3 * s
    pts = [(x - w / 2, g - hh), (x + w / 2 + .6 * s, g - hh * 1.25), (x + w / 2 - .4 * s, g), (x - w / 2 + .3 * s, g + .1 * s)]
    halo(c, x, g + .1 * s, w * .6, .35 * s, "0a0a14", .35)                      # reflection / shadow on the water
    poly(c, pts, col, 2.5)
    poly(c, [(x - w / 2 + .2 * s, g - .25 * s), (x + w / 2 - .25 * s, g - .3 * s), (x + w / 2 - .4 * s, g), (x - w / 2 + .3 * s, g + .1 * s)],
         dk(col, .35), 1.5)                                                     # wet hull below the water line
    for k in range(1, 4):
        v = k / 4
        line(c, ((x - w / 2 + .1 * s * v, g - hh + hh * v), (x + w / 2 + .6 * s - .9 * s * v, g - hh * 1.25 + hh * 1.25 * v)),
             dk(col, .25), 2)
    for px, py, pc in ((x - w * .2, g - hh * .6, "5b7fa8"), (x + w * .15, g - hh * .45, "e8e4d8"), (x + w * .32, g - hh * .75, "d9503f")):
        box(c, px, py, .9 * s, .45 * s, pc, 3, 2)                           # patches (ferry panels)
        for dx in (.1, .8):
            oval(c, px + dx * s, py + .1 * s, 3, 3, "4a4040", 1, out=False)
    N.plank(c, x - w / 2 - .1 * s, g - hh, x + w / 2 + .7 * s, g - hh * 1.25, .16 * s, dk(col, .1), 2)
    N.bamboo(c, x - .4 * s, g - hh, x - .1 * s, g - hh - 4.6 * s, .16 * s, "c9b070", 2)
    poly(c, [(x - .1 * s, g - hh - 4.4 * s), (x + 2.6 * s, g - hh - 1.4 * s), (x - .25 * s, g - hh - 1.2 * s)], "f4efe2", 2.5)
    label(c, "DUMB", x + .9 * s, g - hh - 2.0 * s, .42 * s, "c0451a")
    return g - hh


def far_island(c, x, hz, w, h, col="6f9ab0", volcano=True):
    pts = [(x - w / 2, hz + 1)]
    for i in range(1, 12):
        u = i / 12
        yy = hz - h * (math.sin(math.pi * u) ** 1.5) * (1.6 if volcano and .4 < u < .6 else 1)
        pts.append((x - w / 2 + w * u, yy))
    pts.append((x + w / 2, hz + 1))
    poly(c, pts, col, 0, .9, out=False)


# ------------------------------------------------------------------ FERRY (wide deck)
FR_RAIL = 860
FR_BENCH_A = (620, 1035, 2.0)        # x, floor y, width m  (in front of the cabin)
FR_BENCH_B = (1250, 880, 2.2)        # at the rail
FR_HATCH = (1680, 990)
FR_JACKETS = (2080, 1190)


def _ferry_far(c, tod, hz, variant, seed=21):
    """Sky + sea (sky layer). Storm tilts the horizon (ship rolls)."""
    c.save()
    if tod == "storm":
        c.translate(1200, hz); c.rotate(-.075); c.translate(-1200, -hz)
        N.asky(c, "storm", hz, seed, clouds=[(x, hz - 40 - (x % 300) * .3, 760, 420) for x in range(-200, 2800, 520)],
               raysn=0)
        N.sea(c, hz, H + 300, "storm", glint=.5, x0=-400, x1=W + 400)
    else:
        sun = (1700, 170, 60) if tod == "day" else ((1500, hz - 40, 70) if tod in ("dusk", "sunrise") else (1800, 160, 40))
        N.asky(c, tod, hz, seed + (7 if variant == "mirror" else 0), sun=sun,
               clouds=[(300, hz - 300, 640, 330), (1180, hz - 120, 760, 420), (2150, hz - 260, 620, 330)] if variant != "mirror"
               else [(900, hz - 150, 820, 440), (1650, hz - 300, 520, 260), (2350, hz - 120, 420, 220)])
        if variant != "mirror":
            far_island(c, 1500, hz, 260, 26, "7aa6b8")
        N.sea(c, hz, H, tod, sun_x=sun[0] if tod != "day" else None, glint=1.)
    c.restore()


def _ferry(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod, var = L.tod, o.get("variant")
    hz = 600
    _ferry_far(sk, "day" if tod != "storm" else "storm", hz, var)
    L.sky_fn = lambda c_, t_: _ferry_far(c_, t_, hz, var)
    storm = tod == "storm"
    s0 = P(FR_RAIL)
    # deck (teak planks converging)
    deck_t, deck_b = ("e2c99a", "cfae78") if not storm else ("b9a888", "a89470")
    grad(c, -50, FR_RAIL, W + 100, H - FR_RAIL + 10, deck_t, deck_b)
    for x in range(-1600, 4200, 120):
        line(c, ((1200 + (x - 1200) * .62, FR_RAIL), (x, H)), dk(deck_t, .14), 2, .7)
    for y in (930, 1010, 1110, 1240):
        line(c, ((0, y), (W, y)), dk(deck_t, .1), 1.5, .5)
    if storm:                                                   # wet sheen streaks (static), rain is per-frame
        for k in range(14):
            x = 200 + k * 160
            line(c, ((x, 1000 + (k % 3) * 60), (x + 90, 1000 + (k % 3) * 60)), "e8f0ec", 3, .35)
    # gunwale under the rail + rail
    box(c, -50, FR_RAIL - .16 * s0, W + 100, .2 * s0, "e8e4dc" if not storm else "c8ccc4", 2, 2.5)
    rail(c, 640, W + 60, FR_RAIL - .14 * s0, s0, "ffffff")
    # cabin (left): wall 2.6 m, door 2 m, portholes, lifeboat on the roof, life ring, banner
    wt = FR_RAIL - 2.7 * s0
    box(c, -60, wt, 700, FR_RAIL - wt + 4, "f2efe6", 4, 3)
    box(c, -60, wt - .22 * s0, 730, .26 * s0, "2f6fa8", 4, 3)              # roof edge (navy-blue band)
    box(c, -60, FR_RAIL - .35 * s0, 700, .35 * s0, "2f6fa8", 2, 2.5)      # blue skirting
    dx_ = 400
    box(c, dx_, FR_RAIL - 2.0 * s0, .9 * s0, 2.0 * s0, "c9d6e0", 6, 3)    # steel door 2 m
    box(c, dx_ + .15 * s0, FR_RAIL - 1.8 * s0, .6 * s0, .5 * s0, "9fd3ea", 30, 2)
    oval(c, dx_ + .78 * s0, FR_RAIL - 1.0 * s0, 6, 6, "8a8a8a", 1.5)
    for px in (90, 260):
        oval(c, px, wt + .9 * s0, .28 * s0, .28 * s0, "c9d6e0", 3)
        oval(c, px, wt + .9 * s0, .2 * s0, .2 * s0, "8fd0ef" if not storm else "6f8a90", 2)
        oval(c, px - 6, wt + .82 * s0, 8, 5, "ffffff", 1, .7, out=False)
    N.life_ring(c, 180, wt + 1.75 * s0, .32 * s0)
    line(c, ((180, wt + 1.43 * s0), (180, wt + 1.3 * s0)), "6b5038", 3)
    # lifeboat on davits on the cabin roof
    lb = wt - .22 * s0
    for k in (60, 540):
        line(c, ((k, lb), (k, lb - 1.0 * s0), (k + 40, lb - 1.3 * s0)), "c9ccd0", 6)
    poly(c, [(40, lb - 1.05 * s0), (580, lb - 1.05 * s0), (520, lb - .35 * s0), (90, lb - .35 * s0)], "f08a2c", 2.5)
    box(c, 60, lb - 1.15 * s0, 500, .14 * s0, "ffffff", 4, 2)
    # banner "CLASS TRIP" from the cabin roof to the funnel mast
    bx0, by0, bx1, by1 = 720, wt + 40, 1880, wt + 30
    line(c, ((620, wt - 10), (bx0, by0)), "6b5038", 2)
    line(c, ((bx1, by1), (1965, wt + 15)), "6b5038", 2)
    poly(c, [(bx0, by0), (bx1, by1), (bx1 - 6, by1 + .55 * s0), (bx0 + 6, by0 + .6 * s0)], "fff4dc", 2.5)
    c.save(); c.translate((bx0 + bx1) / 2, (by0 + by1) / 2 + .3 * s0); c.rotate(math.atan2(by1 - by0, bx1 - bx0))
    label(c, "CLASS TRIP" if var != "mirror" else "CLASS TRIP 2", 0, 16, .42 * s0, "2f6fa8")
    c.restore()
    for k in range(9):                                          # bunting under the banner
        u = (k + .5) / 9
        x, y = bx0 + (bx1 - bx0) * u, by0 + (by1 - by0) * u + .62 * s0
        poly(c, [(x - 16, y), (x + 16, y), (x, y + 30)], ("ef8a6b", "f2b733", "35c6c9", "f4a3b4")[k % 4], 1.5)
    # wheelhouse (right back) with windows, funnel + radar mast on its roof
    hx0_ = 1960
    box(c, hx0_, wt + 40, W + 80 - hx0_, FR_RAIL - wt - 36, "f2efe6", 4, 3)
    box(c, hx0_ - 10, wt + 10, W + 100 - hx0_, .2 * s0, "2f6fa8", 4, 3)
    box(c, hx0_, FR_RAIL - .35 * s0, W + 80 - hx0_, .35 * s0, "2f6fa8", 2, 2.5)
    for k in range(3):
        box(c, hx0_ + 40 + k * 150, wt + 90, 120, 90, "9fd3ea" if not storm else "6f8a90", 6, 2.5)
        line(c, ((hx0_ + 60 + k * 150, wt + 100), (hx0_ + 90 + k * 150, wt + 170)), "ffffff", 3, .6)
    box(c, hx0_ + 60, wt + 230, .9 * s0, FR_RAIL - .35 * s0 - wt - 230, "c9d6e0", 6, 2.5)   # side door
    label(c, "BRIDGE", hx0_ + 330, wt + 270, 30, "2f6fa8")
    fx = 2260
    poly(c, [(fx - 80, wt + 10), (fx + 90, wt + 10), (fx + 70, wt - 1.6 * s0), (fx - 60, wt - 1.6 * s0)], "f2efe6", 3)
    box(c, fx - 70, wt - 1.75 * s0, 150, .4 * s0, "2f6fa8", 5, 3)
    box(c, fx - 70, wt - 1.45 * s0, 150, 16, "f2b733", 2, 2)
    line(c, ((2050, wt + 10), (2050, wt - 2.0 * s0)), "8a8a8a", 5)
    line(c, ((2000, wt - 1.7 * s0), (2100, wt - 1.7 * s0)), "8a8a8a", 5)
    poly(c, [(2050, wt - 2.0 * s0), (2050, wt - 2.45 * s0), (2120, wt - 2.3 * s0)], "d9503f", 1.5)
    # deck props: rope coil + cleat, backpacks pile, cooler, cowl vent, deck lamp, bucket
    for k, rr in enumerate((62, 48, 34)):
        oval(c, 980, 1290 - k * 6, rr * 1.6, rr * .55, "d8b878", 2.5)
    oval(c, 980, 1278, 22, 9, "a8885a", 1.5)
    box(c, 1080, 1262, 110, 30, "7a8088", 10, 2.5)
    for bx_, by_, bc in ((150, 1200, "ef8a6b"), (250, 1215, "35c6c9"), (200, 1255, "f2b733")):
        sb = P(by_)
        shadow(c, bx_, by_, .3 * sb, .3)
        box(c, bx_ - .2 * sb, by_ - .45 * sb, .4 * sb, .45 * sb, bc, 14, 2.5)
        box(c, bx_ - .14 * sb, by_ - .22 * sb, .28 * sb, .16 * sb, lt(bc, .2), 8, 2)
        line(c, ((bx_ - .1 * sb, by_ - .45 * sb), (bx_, by_ - .55 * sb), (bx_ + .1 * sb, by_ - .45 * sb)), dk(bc, .3), 4)
    sv = P(1180)
    box(c, 1500, 1180 - .45 * sv, .7 * sv, .45 * sv, "ffffff", 8, 2.5)                 # cooler
    box(c, 1500, 1180 - .45 * sv, .7 * sv, .1 * sv, "2fb3c8", 6, 2.5)
    shadow(c, 1500 + .35 * sv, 1180, .45 * sv)
    box(c, 2290, 1110 - .5 * P(1110), .45 * P(1110), .5 * P(1110), "5b7fa8", 8, 2.5)     # bucket
    oval(c, 2290 + .225 * P(1110), 1110 - .5 * P(1110), .225 * P(1110), 10, lt("5b7fa8", .2), 2)
    # benches (seat .45 m)
    for bx, by, bw in (FR_BENCH_A, FR_BENCH_B):
        bench_front(c, bx, by, bw, P(by))
    # engine hatch (raised box with vents, "ENGINE 2" stencil) — smoke from it is per-frame FX
    hx, hy = FR_HATCH
    sh = P(hy)
    shadow(c, hx, hy, 1.0 * sh, .25)
    box(c, hx - .9 * sh, hy - .7 * sh, 1.8 * sh, .7 * sh, "9aa6ae" if not storm else "7f8a90", 6, 3)
    box(c, hx - .95 * sh, hy - .78 * sh, 1.9 * sh, .12 * sh, "b8c2c8", 4, 2.5)
    for k in range(5):
        box(c, hx - .7 * sh + k * .3 * sh, hy - .52 * sh, .18 * sh, .3 * sh, "5a6268", 3, 1.5)
    label(c, "ENGINE  L", hx, hy - .1 * sh, .12 * sh, "3a4248")
    # life-jacket box (layer, static, opened in the storm)
    jx, jy = FR_JACKETS
    jacket_box(L.layer("jackets"), jx, jy, P(jy), opened=storm)
    # dolphins (OFF: shots animate them)
    dc = L.layer("dolphins", under=True, off=True)
    dolphin(dc, 1150, 712, 150, -.45, 1)
    dolphin(dc, 1330, 735, 130, -.3, 1)
    if storm:
        L.light("mid", 520, wt + .5 * s0, 120, "fff1c0", .6)


stage("ferry",
      marks=S.mk(F, dict(left=(420, 1130), center=(1100, 1100), right=(1900, 1110), rail=(1500, 900), door=(480, 880),
                         hatch_front=(FR_HATCH[0] - 60, 1060), jackets_front=(FR_JACKETS[0] - 40, 1230),
                         bench_a_front=(FR_BENCH_A[0], 1120)),
                 seats={**{f"bench_a{i}": (round(FR_BENCH_A[0] + dx * P(FR_BENCH_A[1])), round(FR_BENCH_A[1] - .46 * P(FR_BENCH_A[1])))
                           for i, dx in enumerate((-.6, 0, .6))},
                        **{f"bench_b{i}": (round(FR_BENCH_B[0] + dx * P(FR_BENCH_B[1])), round(FR_BENCH_B[1] - .46 * P(FR_BENCH_B[1])))
                           for i, dx in enumerate((-.7, 0, .7))}},
                 seat_floors={**{f"bench_a{i}": FR_BENCH_A[1] for i in range(3)}, **{f"bench_b{i}": FR_BENCH_B[1] for i in range(3)}},
                 seat_h={f"bench_{k}{i}": .46 for k in "ab" for i in range(3)},
                 tops=dict(hatch=(round(FR_HATCH[0] - .9 * P(FR_HATCH[1])), round(FR_HATCH[0] + .9 * P(FR_HATCH[1])),
                                  round(FR_HATCH[1] - .78 * P(FR_HATCH[1]))),
                           jackets=(round(FR_JACKETS[0] - .65 * P(FR_JACKETS[1])), round(FR_JACKETS[0] + .65 * P(FR_JACKETS[1])),
                                    round(FR_JACKETS[1] - .62 * P(FR_JACKETS[1])))),
                 props=dict(engine_smoke=(FR_HATCH[0], round(FR_HATCH[1] - .78 * P(FR_HATCH[1]))), dolphins=(1240, 720),
                            life_ring=(180, round(FR_RAIL - 2.7 * P(FR_RAIL) + 1.75 * P(FR_RAIL))),
                            banner=(1225, round(FR_RAIL - 2.7 * P(FR_RAIL) + 70)), horizon=(1200, 600),
                            manual_on_bench=(round(FR_BENCH_A[0] + .3 * P(FR_BENCH_A[1])), round(FR_BENCH_A[1] - .5 * P(FR_BENCH_A[1])))),
                 water=dict(horizon=600, sea=(0, 600, W, FR_RAIL - 180)), horizon=600, storm_tilt_deg=-4.3),
      walk=dict(floor=[rc(640, 2450, FR_RAIL + 6, 1400), rc(-50, 640, FR_RAIL + 6, 1400)],
                block=[("bench_a", round(FR_BENCH_A[0] - 1.05 * P(FR_BENCH_A[1])), round(FR_BENCH_A[0] + 1.05 * P(FR_BENCH_A[1])),
                        FR_BENCH_A[1] - 40, FR_BENCH_A[1] + 4),
                       ("bench_b", round(FR_BENCH_B[0] - 1.15 * P(FR_BENCH_B[1])), round(FR_BENCH_B[0] + 1.15 * P(FR_BENCH_B[1])),
                        FR_BENCH_B[1] - 30, FR_BENCH_B[1] + 4),
                       ("hatch", round(FR_HATCH[0] - .95 * P(FR_HATCH[1])), round(FR_HATCH[0] + .95 * P(FR_HATCH[1])),
                        FR_HATCH[1] - 40, FR_HATCH[1] + 4),
                       ("jackets", round(FR_JACKETS[0] - .7 * P(FR_JACKETS[1])), round(FR_JACKETS[0] + .7 * P(FR_JACKETS[1])),
                        FR_JACKETS[1] - 40, FR_JACKETS[1] + 4),
                       ("rope", 870, 1200, 1250, 1300), ("bags", 80, 320, 1180, 1262), ("cooler", 1490, 1680, 1160, 1185),
("bucket", 2280, 2400, 1095, 1112)]))(_ferry)


# ------------------------------------------------------------------ FERRY RAIL (close: people stand at the rail)
FRR_RAIL = 1000


def _ferry_rail(L, o):
    sk, c, n = L.ctx["sky"], L.ctx["mid"], L.ctx["near"]
    var = o.get("variant")
    hz = 540
    def far(c_, t_):
        sun = (600, 150, 60)
        N.asky(c_, t_, hz, 44 + (5 if var == "mirror" else 0), sun=sun,
               clouds=[(1700, hz - 60, 900, 420), (400, hz - 30, 520, 240), (2300, hz - 10, 360, 150)])
        if var != "mirror":
            far_island(c_, 900, hz, 300, 30, "7aa6b8")
        N.sea(c_, hz, H, t_, glint=1.2, seed=9)
    far(sk, "day")
    L.sky_fn = far
    s0 = P(FRR_RAIL)
    grad(c, -50, FRR_RAIL, W + 100, H - FRR_RAIL + 10, "e2c99a", "cfae78")
    for x in range(-1600, 4200, 150):
        line(c, ((1200 + (x - 1200) * .7, FRR_RAIL), (x, H)), dk("e2c99a", .14), 2, .7)
    box(c, -50, FRR_RAIL - .18 * s0, W + 100, .22 * s0, "e8e4dc", 2, 2.5)
    rail(c, -60, W + 60, FRR_RAIL - .16 * s0, s0, "ffffff", posts=1.4)
    N.life_ring(c, 2150, FRR_RAIL - .7 * s0, .33 * s0)
    line(c, ((2150, FRR_RAIL - 1.03 * s0), (2150, FRR_RAIL - 1.25 * s0)), "6b5038", 3)
    for k, rr in enumerate((38, 28, 18)):                       # rope coil + cleat
        oval(c, 260, 1290 - k * 4, rr * 1.6, rr * .55, "d8b878", 2)
    box(c, 1880, 1010, 120, 26, "7a8088", 8, 2)
    sb = P(1180)                                                # bench (left) + deck lamp + cooler (right)
    bench_front(c, 330, 1180, 1.8, sb, "4f8fb8")
    lx_ = 2330
    box(c, lx_ - 8, 1240 - 2.6 * P(1240), 16, 2.6 * P(1240), "5a6268", 4, 2)
    oval(c, lx_, 1240 - 2.6 * P(1240), 34, 26, "fff4dc", 2.5)
    shadow(c, lx_, 1240, 50)
    box(c, 1950, 1215 - .45 * P(1215), .7 * P(1215), .45 * P(1215), "ffffff", 8, 2.5)
    box(c, 1950, 1215 - .45 * P(1215), .7 * P(1215), .1 * P(1215), "2fb3c8", 6, 2.5)
    shadow(c, 1950 + .35 * P(1215), 1215, .45 * P(1215))
    dc = L.layer("dolphins", under=True, off=True)
    dolphin(dc, 1250, 690, 210, -.45, 1)
    dolphin(dc, 1520, 720, 180, -.25, 1)
    dolphin(dc, 1760, 760, 150, -.55, 1)


stage("ferry_rail",
      marks=S.mk(F, dict(rail_l=(800, 1110), rail_c=(1200, 1110), rail_r=(1650, 1110), front=(1000, 1250)),
                 seats={f"bench{i}": (round(330 + dx * P(1180)), round(1180 - .46 * P(1180))) for i, dx in enumerate((-.5, .5))},
                 seat_floors=dict(bench0=1180, bench1=1180), seat_h=dict(bench0=.46, bench1=.46),
                 props=dict(dolphins=(1500, 720), horizon=(1200, 540), life_ring=(2150, round(FRR_RAIL - .7 * P(FRR_RAIL)))),
                 tops=dict(rail_top=(-60, W + 60, round(FRR_RAIL - 1.26 * P(FRR_RAIL)))),
                 water=dict(horizon=540, sea=(0, 540, W, FRR_RAIL - 220)), horizon=540),
      walk=dict(floor=[rc(-50, 2450, FRR_RAIL + 8, 1400)], block=[("rope", 180, 340, 1270, 1300), ("cleat", 1880, 2000, 1000, 1036),
                ("bench", 100, 560, 1150, 1184), ("cooler", 1940, 2140, 1195, 1218), ("lamp", 2300, 2360, 1225, 1245)]))(_ferry_rail)


# ------------------------------------------------------------------ SEA ESCAPE (red: island behind, boats as layers)
SE_WL = 1080           # boats' water line


def _island_back(c, tod, hz, seed=3):
    """Island seen from the sea: volcano, jungle, beach strip (no lava/smoke: per-frame)."""
    crater = N.volcano(c, 1500, hz + 40, 1500, 520, tod, seed)
    N.canopy(c, -50, 2450, hz + 70, hz - 120, seed=seed, cols=("1e1414", "2a1a18", "3a2018") if tod == "red" else
             ("2f7a3e", "3f9446", "4fae4a"), palms=6, s=26, rim="ff7a3a" if tod == "red" else None)
    N.ground_band(c, hz + 60, hz + 92, "8a5a3a" if tod == "red" else "f3d79a", "6a4430" if tod == "red" else "e6bf78")
    return crater


def _sea_escape(L, o):
    sk, f, c = L.ctx["sky"], L.ctx["far"], L.ctx["mid"]
    hz = 560
    N.asky(sk, "red", hz + 40, 77, sun=(1500, 60, 80),
           clouds=[(400, 300, 900, 300), (1400, 230, 1100, 280), (2300, 320, 800, 260)], raysn=6)
    _island_back(f, "red", hz)
    N.sea(f, hz + 92, H, "red", seed=12, sun_x=1500, glint=1.1)
    for k in range(5):                                          # glow of the mountain on the water (static reflection)
        N.halo(f, 1500, hz + 150 + k * 60, 300 - k * 30, 20, "ff7a2a", .18)
    b = L.layer("boat", off=True)
    big_boat(b, 1550, SE_WL - 60, P(SE_WL - 60) * .42)
    r = L.layer("raft", off=True)
    raft_draw(r, 750, SE_WL, P(SE_WL) * .45)


stage("sea_escape", tod="red", native=True,
      marks=S.mk(F, {}, props=dict(crater=(1500, 80), boat=(1550, SE_WL - 60), raft=(750, SE_WL), horizon=(1200, 652)),
                 water=dict(line=SE_WL, sea=(0, 652, W, H)), boat_scale=.42, raft_scale=.45,
                 note="layer scales: boat px/m = P(1020)*.42, raft px/m = P(1080)*.45 (is_sets.P, yv 350)"),
      walk=dict(floor=[], block=[]))(_sea_escape)


# ------------------------------------------------------------------ RESCUE SHIP (morning, hull + ladder, boats as layers)
RS_WL = 1130


def _rescue_ship(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    hz = 640
    N.asky(sk, "sunrise", hz, 52, sun=(420, hz - 90, 70),
           clouds=[(300, hz - 260, 600, 300), (820, hz - 60, 420, 200)])
    N.sea(f, hz, H, "day", seed=8, sun_x=420)
    far_island(f, 300, hz, 380, 40, "9a7ab0")                   # the island, far, quiet
    # hull: white upper, red lower, portholes, name; bow on the right goes off-frame
    hx0, top = 1000, 180
    poly(c, [(hx0, top), (W + 80, top - 40), (W + 80, RS_WL + 40), (hx0 + 120, RS_WL + 40)], "f4f2ec", 3)
    poly(c, [(hx0 + 70, RS_WL - 230), (W + 80, RS_WL - 250), (W + 80, RS_WL + 40), (hx0 + 120, RS_WL + 40)], "c8443a", 3)
    line(c, ((hx0 + 60, RS_WL - 260), (W + 80, RS_WL - 282)), "2f6fa8", 14)
    for k in range(9):
        px = hx0 + 160 + k * 140
        py = top + 210 - k * 2.5
        oval(c, px, py, 26, 26, "c9d6e0", 2.5)
        oval(c, px, py, 18, 18, "ffe6a8" if k % 3 == 0 else "9fd3ea", 2)
    label(c, "MV  NORTHERN  STAR", 1750, top + 360, 64, "2f6fa8")
    line(c, ((hx0, top), (W + 80, top - 40)), "8a8a8a", 4)       # rail on top of the hull
    for k in range(12):
        x = hx0 + 20 + k * 120
        line(c, ((x, top - 2 - k * 3.3), (x, top - 60 - k * 3.3)), "c9ccd0", 4)
    line(c, ((hx0, top - 60), (W + 80, top - 100)), "c9ccd0", 5)
    for k in range(3):                                          # life rings on the hull
        N.life_ring(c, 1500 + k * 300, top + 110 - k * 7, 34)
    # rope ladder down the hull to the water (static; Kai climbs it)
    lx = 1330
    for side in (-1, 1):
        line(c, ((lx + side * 45, top - 10), (lx + side * 48, RS_WL - 30)), "c9a46a", 6)
    for k in range(18):
        y = top + 20 + k * (RS_WL - 60 - top) / 18
        box(c, lx - 52, y - 7, 104, 14, "b98a5a", 3, 2)
    # superstructure above the deck (bridge windows), orange lifeboat, mast
    box(c, 1650, -40, 900, top - 150, "f4f2ec", 4, 3)
    for k in range(6):
        box(c, 1690 + k * 130, -10, 100, 60, "2f4a6a", 4, 2)
    poly(c, [(1150, top - 75), (1550, top - 85), (1510, top - 20), (1190, top - 15)], "f08a2c", 2.5)
    for k in (1200, 1500):
        line(c, ((k, top - 60), (k, top - 120), (k - 30, top - 140)), "c9ccd0", 5)
    # hawse hole + anchor chain (bow side)
    oval(c, 2250, top + 470, 60, 44, "b8bcc4", 4)
    oval(c, 2250, top + 470, 44, 30, "2a2a32", 2)
    # boats (OFF: they arrive / are tied up by the shot)
    b = L.layer("boat", off=True)
    big_boat(b, 760, RS_WL + 30, P(RS_WL + 30) * .45)
    r = L.layer("raft", off=True)
    raft_draw(r, 1800, RS_WL + 100, P(RS_WL + 100) * .42)


stage("rescue_ship",
      marks=S.mk(F, {}, props=dict(ladder_top=(1330, 170), ladder_bottom=(1330, RS_WL - 30), boat=(760, RS_WL + 30),
                                   raft=(1800, RS_WL + 100), ship_rail=(1600, 120)),
                 tops=dict(ship_deck=(1000, 2480, 180)),
                 water=dict(line=RS_WL, sea=(0, 640, W, H)), boat_scale=.45, raft_scale=.42,
                 ladder=dict(x=1330, top=170, bottom=RS_WL - 30, rungs=18)),
      walk=dict(floor=[], block=[]))(_rescue_ship)
