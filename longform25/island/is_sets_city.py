"""island BEN CITY on the beach, one angle, progressive states (same camera so time jumps read):
  bencity+camp (day 3) · bencity+village (day 12) · bencity (full, day 19+) · bencity+fun (coaster + giant-shell hot tub)
  bencity:night (lit) · bencity:night+empty (low point: hammocks gone, lit, crown spot on the table) · bencity:dusk.
Layers OFF (animated): bike (Omar pedals the ice cream machine), crown (steering wheel), cart (coaster car).
Cinema picture, ice cream drips, shower water/steam, hot-tub bubbles, fire: per-frame FX at MARKS props. Registered into is_sets."""
import math
import random

import is_sets as S
from is_sets import (F, W, H, PPM, CREAM, INK, box, rect, poly, oval, line, grad, halo, label, shadow, lt, dk, rc, stage)
import is_nature as N
from is_sets_beach import mkz, Pz, shore, sand_below, lean_to, fire_pit, coconuts, log_seat
from is_sets_jungle import back_jungle

NAMES = ["bencity+camp", "bencity+village", "bencity", "bencity:dusk", "bencity+fun", "bencity:night", "bencity:night+empty",
         "bencity+withbike+withcrown", "bencity+fun+withcart"]

BC_HZ = 600
BC_SHORE = [(1150, 700), (1500, 712), (1900, 726), (2460, 744)]
BC_SCREEN = (1760, 790)            # cinema: base centre (mast feet)
BC_BENCHES = [(1560, 870, 2.0), (1960, 870, 2.0), (1560, 945, 2.2), (1960, 945, 2.2)]
BC_HOUSES = [(170, 790, 1), (560, 770, 1), (950, 790, 1)]   # x, floor y, door facing camera
BC_SHOWER = (2240, 1000)
BC_ICE = (1250, 985)               # ice cream machine floor point
BC_TABLE = (520, 1120)
BC_SIGN = (300, 1010)
BC_TUB = (2120, 1170)
BC_FIRE = (960, 1250)
BC_HAMMOCK = ((1380, 1080), (1720, 1100))   # two posts (front-centre, between the square and the benches)


def p(y):
    return Pz(y, BC_HZ)


def bamboo_house(c, x, g, s, door=True, lit=False, L=None, seed=0):
    """Bamboo house on short stilts: 3.6 m wide, floor .4 m up, walls 2.3 m, thatch roof, door 2.0 m, window."""
    w = 3.6 * s
    fl = g - .4 * s
    shadow(c, x, g, 2.2 * s, .28)
    for k in (-1, -.33, .33, 1):
        N.bamboo(c, x + k * w * .45, g, x + k * w * .45, fl, .12 * s, "a98a5a", 2)
    box(c, x - w / 2 - .1 * s, fl - .12 * s, w + .2 * s, .14 * s, "b98a5a", 3, 2)
    box(c, x - w / 2, fl - 2.3 * s, w, 2.2 * s, "d4bd6e", 2, 2.5)
    for k in range(int(w / (.15 * s))):
        xx = x - w / 2 + (k + .5) * .15 * s
        line(c, ((xx, fl - 2.3 * s + 3), (xx, fl - .15 * s)), "b49a52", 1.5, .8)
    if door:                                                    # door opening 2.0 m on the house floor + 2 steps
        box(c, x + .4 * s, fl - 2.12 * s, .9 * s, 2.0 * s, "3a2a1e" if not lit else "ffd890", 4, 2.5)
        for k in range(2):
            box(c, x + .3 * s, g - (k + 1) * .2 * s, 1.1 * s, .08 * s, "b98a5a", 2, 1.5)
    box(c, x - 1.4 * s, fl - 1.7 * s, .9 * s, .7 * s, "3a2a1e" if not lit else "ffd890", 4, 2)
    N.bamboo(c, x - 1.4 * s, fl - 1.35 * s, x - .5 * s, fl - 1.35 * s, .05 * s, "c9b070", 1.2)
    if lit and L is not None:
        L.light("mid", x - .95 * s, fl - 1.35 * s, 1.2 * s, "ffcf86", .45)
        if door:
            L.light("mid", x + .85 * s, fl - 1.1 * s, 1.3 * s, "ffcf86", .4)
    N.thatch(c, [(x - w / 2 - .5 * s, fl - 2.2 * s), (x + w / 2 + .5 * s, fl - 2.2 * s), (x + w * .3, fl - 3.6 * s),
                 (x - w * .3, fl - 3.6 * s)], "d8b36a", seed, 2.5)


def cinema(c, x, g, s, lit=False, L=None):
    """Sail screen 8 x 4.5 m between two bamboo masts; bottom edge 1.2 m up. Picture per-frame (props.screen)."""
    for k in (-1, 1):
        N.bamboo(c, x + k * 4.3 * s, g, x + k * 4.3 * s, g - 6.2 * s, .2 * s, "c9b070", 2.5)
        line(c, ((x + k * 4.3 * s, g - 6.2 * s), (x + k * 5.6 * s, g)), "8a6a4a", 2)          # guy ropes
    sx0, sx1, sy0, sy1 = x - 4 * s, x + 4 * s, g - 5.7 * s, g - 1.2 * s
    poly(c, [(sx0, sy0), (sx1, sy0), (sx1 + 4, sy1), (sx0 - 4, sy1)], "fbf6e8" if not lit else "fff8e0", 2.5)
    for k in range(3):                                          # sail seams + a patch
        line(c, ((sx0 + (k + 1) * (sx1 - sx0) / 4, sy0), (sx0 + (k + 1) * (sx1 - sx0) / 4, sy1)), "e0d6c0", 1.5, .7)
    for yy in (sy0, sy1):
        N.bamboo(c, sx0 - .2 * s, yy, sx1 + .2 * s, yy, .1 * s, "c9b070", 2)
    if lit and L is not None:
        L.light("mid", x, (sy0 + sy1) / 2, 3.2 * s, "e8f0ff", .45)
    return (sx0, sy0, sx1, sy1)


def shower(c, x, g, s):
    """Hot shower: bamboo stall 2.3 m, black barrel on the roof (sun-heated), coconut shower head, curtain of sail cloth."""
    w = 1.3 * s
    shadow(c, x, g, 1.0 * s, .25)
    for k in (-1, 1):
        N.bamboo(c, x + k * w / 2, g, x + k * w / 2, g - 2.4 * s, .1 * s, "c9b070", 2)
    N.bamboo(c, x - w / 2 - .1 * s, g - 2.4 * s, x + w / 2 + .1 * s, g - 2.4 * s, .1 * s, "c9b070", 2)
    box(c, x - .45 * s, g - 3.2 * s, .9 * s, .8 * s, "3a3a44", 10, 2.5)
    line(c, ((x - .45 * s, g - 2.9 * s), (x + .45 * s, g - 2.9 * s)), "5a5a64", 2)
    label(c, "HOT", x, g - 2.72 * s, .22 * s, "f2b733")
    line(c, ((x + .2 * s, g - 2.4 * s), (x + .2 * s, g - 2.15 * s)), "4a4a4a", 4)
    oval(c, x + .2 * s, g - 2.1 * s, .12 * s, .08 * s, "7a5a3a", 1.5)                         # coconut shower head
    poly(c, [(x - w / 2, g - 2.3 * s), (x + .05 * s, g - 2.3 * s), (x - .05 * s, g - .3 * s), (x - w / 2, g - .3 * s)],
         "8fd0e8", 2)                                                                        # curtain (half open)
    for k in range(4):
        line(c, ((x - w / 2 + k * .15 * s, g - 2.25 * s), (x - w / 2 + k * .15 * s, g - .35 * s)), "6fb0c8", 1.2, .7)
    box(c, x - w / 2, g - .1 * s, w, .1 * s, "b98a5a", 2, 1.5)                               # duckboard


def ice_machine(c, x, g, s):
    """Ice cream machine: wooden tub-churn on a bamboo frame, crank wheel on its left (the bike's chain drives it),
    a coconut-milk funnel on top, a spout and a stack of coconut cups. The bike is a separate layer."""
    shadow(c, x, g, 1.2 * s, .28)
    for k in (-1, 1):
        N.bamboo(c, x + k * .55 * s, g, x + k * .55 * s, g - 1.0 * s, .08 * s, "c9b070", 2)
    box(c, x - .7 * s, g - 1.05 * s, 1.4 * s, .12 * s, "b98a5a", 3, 2)
    box(c, x - .45 * s, g - 1.75 * s, .9 * s, .7 * s, "c99a5e", 12, 2.5)                     # churn tub
    for v in (.2, .55):
        line(c, ((x - .45 * s, g - 1.05 * s - v * .7 * s), (x + .45 * s, g - 1.05 * s - v * .7 * s)), "6a6a6a", 3)
    poly(c, [(x - .3 * s, g - 2.35 * s), (x + .3 * s, g - 2.35 * s), (x + .08 * s, g - 1.8 * s), (x - .08 * s, g - 1.8 * s)],
         "e8e0d0", 2)                                                                        # funnel
    oval(c, x, g - 2.35 * s, .3 * s, .06 * s, "fffaf0", 1.5)
    box(c, x + .45 * s, g - 1.35 * s, .3 * s, .1 * s, "8a8a96", 3, 1.5)                       # spout
    for k in range(4):
        oval(c, x + .95 * s, g - 1.07 * s - k * .09 * s, .12 * s, .05 * s, "7a5a3a", 1.2)     # coconut cups
    cx_, cy_ = x - .75 * s, g - 1.4 * s                                                      # crank wheel
    oval(c, cx_, cy_, .3 * s, .3 * s, "5a6268", 2.5)
    oval(c, cx_, cy_, .22 * s, .22 * s, "8a8a96", 1.5)
    for k in range(6):
        a = k * math.pi / 3
        line(c, ((cx_, cy_), (cx_ + math.cos(a) * .22 * s, cy_ + math.sin(a) * .22 * s)), "5a6268", 2)
    box(c, x - .5 * s, g - 2.0 * s, 1.0 * s, .2 * s, "f4a3b4", 6, 2)
    label(c, "ICE CREAM", x, g - 1.86 * s, .13 * s, "ffffff")
    return (cx_, cy_)


def bike(c, x, g, s, d=-1):
    """Bike on a stand facing left (d=-1); rear wheel lifted .05 m; its chain runs to the machine's crank wheel."""
    r = .34 * s
    rx, fx = x - d * .55 * s, x + d * .55 * s
    for wx in (rx, fx):
        oval(c, wx, g - r, r, r, "3a3a44", 4, out=True)
        oval(c, wx, g - r, r * .82, r * .82, "000000", 0, 0, out=False)
        c.new_path(); c.arc(wx, g - r, r * .85, 0, math.tau); c.set_source_rgb(*S.I.C("cfd2d8")); c.set_line_width(1); c.stroke()
    bx = x
    line(c, ((rx, g - r), (bx, g - r), (bx - d * .15 * s, g - .85 * s), (fx - d * .05 * s, g - .9 * s), (fx, g - r)), "d9503f", 5)
    line(c, ((rx, g - r), (bx - d * .15 * s, g - .85 * s)), "d9503f", 5)
    box(c, bx - d * .15 * s - .14 * s, g - .92 * s, .28 * s, .06 * s, "2a2a2a", 3, 1.5)      # saddle
    line(c, ((fx - d * .05 * s, g - .9 * s), (fx - d * .02 * s, g - 1.05 * s)), "8a8a96", 4)
    line(c, ((fx - d * .02 * s - .12 * s, g - 1.05 * s), (fx - d * .02 * s + .12 * s, g - 1.05 * s)), "3a3a44", 5)
    oval(c, bx, g - r, .07 * s, .07 * s, "8a8a96", 1.5)
    line(c, ((rx, g - r), (rx - .05 * s, g), (rx + .15 * s, g)), "8a8a96", 3)                # stand


def crown(c, x, y, s):
    """The ferry's steering wheel as a crown, lying flat-ish on a table top (x, y = contact centre). 0.55 m wide."""
    r = .27 * s
    oval(c, x, y - r * .35, r, r * .35, "a8703e", 3)
    oval(c, x, y - r * .35, r * .72, r * .25, "000000", 0, 0, out=False)
    c.new_path(); I_ = S.I
    for k in range(8):
        a = k * math.pi / 4
        ex, ey = x + math.cos(a) * r * 1.25, y - r * .35 + math.sin(a) * r * .44
        line(c, ((x + math.cos(a) * r * .95, y - r * .35 + math.sin(a) * r * .33), (ex, ey)), "8a5a30", 4)
        oval(c, ex, ey, .03 * s, .03 * s, "c8963a", 1)
    oval(c, x, y - r * .35, r * .2, r * .08, "c8963a", 2)


def coaster(c, s, L, sparse=False):
    """Bamboo roller coaster at the back left: lift hill + dip + loop-less hump, X-braced bamboo trestles."""
    track = [(60, 740), (260, 330), (380, 290), (520, 420), (660, 600), (780, 640), (930, 420), (1050, 380), (1160, 520), (1240, 740)]
    pts = []
    for i in range(len(track) - 1):
        (x0, y0), (x1, y1) = track[i], track[i + 1]
        for k in range(8):
            u = k / 8
            pts.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u))
    pts.append(track[-1])
    sm = [pts[0]] + [((pts[i - 1][0] + pts[i][0] + pts[i + 1][0]) / 3, (pts[i - 1][1] + pts[i][1] + pts[i + 1][1]) / 3)
                     for i in range(1, len(pts) - 1)] + [pts[-1]]
    for i in range(0, len(sm), 6 if sparse else 3):                              # trestles down to the sand
        x, y = sm[i]
        if y < 740:
            N.bamboo(c, x, 760, x, y, 6 if sparse else 10, "b49a52", 1.5)
    for i in range(0, len(sm) - 6, 6):
        (x0, y0), (x1, y1) = sm[i], sm[i + 6]
        if y0 < 740 and y1 < 740:
            line(c, ((x0, 760), (x1, y1 + 10)), "c9b070", 3, .8)
    line(c, sm, "8a6040", 14)
    line(c, [(x, y - 7) for x, y in sm], "d4bd6e", 5)
    for i in range(0, len(sm), 2):
        x, y = sm[i]
        line(c, ((x - 4, y - 9), (x + 4, y + 7)), "6a4a30", 3)
    c.save()
    if sparse: c.translate(-480, 0)
    box(c, 1180, 700, 140, 60, "d4bd6e", 4, 2)                  # station
    N.thatch(c, [(1160, 705), (1340, 705), (1250, 650)], "d8b36a", 9, 2)
    label(c, "COASTER", 1250, 742, 20, "6a4a30")
    c.restore()
    return sm


def giant_shell(c, x, g, s):
    """Hot tub in a giant clam shell (1.8 m), water surface flat (bubbles + steam per-frame), stone fire ring under it."""
    shadow(c, x, g, 1.3 * s, .3)
    for k in range(7):
        a = math.pi + k * math.pi / 6
        N.rock(c, x + math.cos(a) * .95 * s, g + .02 * s, .3 * s, .18 * s, "8a8580", k + 50, 2)
    poly(c, [(x - 1.0 * s, g - .55 * s), (x + 1.0 * s, g - .55 * s), (x + .7 * s, g - .1 * s), (x - .7 * s, g - .1 * s)], "f7d0c0", 2.5)
    for k in range(7):                                          # ribs
        u = (k + .5) / 7
        line(c, ((x - 1.0 * s + 2 * u * s, g - .55 * s), (x - .7 * s + 1.4 * u * s, g - .1 * s)), "e8a890", 2)
    oval(c, x, g - .55 * s, 1.0 * s, .18 * s, "f2c0b0", 2.5)
    oval(c, x, g - .55 * s, .88 * s, .13 * s, "7fd8e8", 1.5)
    c.new_path()                                                # upper shell half, open behind
    c.move_to(x - 1.0 * s, g - .6 * s)
    c.curve_to(x - 1.0 * s, g - 2.1 * s, x + 1.0 * s, g - 2.1 * s, x + 1.0 * s, g - .6 * s)
    S.fin(c, "f7d8c8", 2.5)
    for k in range(7):
        a = math.pi + (k + .5) * math.pi / 7
        line(c, ((x, g - .62 * s), (x + math.cos(a) * .95 * s, g - .62 * s + math.sin(a) * 1.05 * s)), "e8b8a0", 2)
    oval(c, x, g - .55 * s, .88 * s, .13 * s, "7fd8e8", 1.5)


def _bencity(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod, var = L.tod, o.get("variant") or "full"
    hz = BC_HZ
    lit = tod in ("night", "dusk")
    camp, village = var == "camp", var == "village"
    full = not camp and not village
    empty, fun = var == "empty", var == "fun"
    def far(c_, t_):
        sun = (2050, 160, 55) if t_ == "day" else ((2150, hz - 40, 75) if t_ in ("dusk", "sunrise") else (2050, 170, 40))
        N.asky(c_, t_, hz, 171, sun=sun, clouds=[(600, hz - 260, 760, 400), (1500, hz - 120, 700, 300), (2300, hz - 280, 500, 260)])
        shore(c_, BC_SHORE, (1100, W + 60), t_, hz, seed=40, sun_x=None if t_ == "day" else sun[0])
    far(sk, "day")
    L.sky_fn = far
    N.canopy(f, -60, 1180, 760, 480, 41, palms=4, s=p(700))
    if village or full:                                         # the windmill on the hill, far left
        N.bamboo(f, 160, 520, 175, 400, 6, "c9b070", 1.5)
        for k in range(4):
            a = .4 + k * math.pi / 2
            line(f, ((175, 400), (175 + math.cos(a) * 40, 400 + math.sin(a) * 40)), "3f86c8", 6)
    sand_below(c, [(-60, 760), (1150, 760)] + BC_SHORE, "day", seed=42)
    # palms + hammocks
    palms = [(1280, 765, 7, -.1), (2400, 860, 8, -.25), (60, 1300, 9, .25)]
    tops = [N.palm(c, x_, g_, hm, p(g_), ln, 170 + i, lw=2.5) for i, (x_, g_, hm, ln) in enumerate(palms)]
    if camp:
        lean_to(c, 600, 820, p(820), 4)
        fire_pit(c, BC_FIRE[0], BC_FIRE[1], p(BC_FIRE[1]))
        log_seat(c, 700, 1060, p(1060), 1.6)
        N.crate(c, 420, 1080, .75, .5, p(1080), txt="FERRY")
        coconuts(c, 1500, 960, p(960), 6, 3)
        from is_sets_beach import solar_still
        solar_still(c, 1750, 1150, p(1150))
    if fun:
        coaster(c, p(760), L)
    if village or full:
        for hx, hg, dr in (BC_HOUSES if full else BC_HOUSES[:2]):
            bamboo_house(c, hx, hg, p(hg), door=bool(dr), lit=lit, L=L, seed=hx)
        fire_pit(c, BC_FIRE[0], BC_FIRE[1], p(BC_FIRE[1]))
    if village:
        lean_to(c, 1000, 800, p(800), 6)
        log_seat(c, 700, 1060, p(1060), 1.6)
        coconuts(c, 1500, 960, p(960), 6, 3)
        N.crate(c, 420, 1080, .75, .5, p(1080), txt="FERRY")
    if village or full:                                         # bulb strings over the square
        N.string_bulbs(c, 170, 790 - 3.5 * p(790), 950, 790 - 3.5 * p(790), 40, 9, lit, L=L if lit else None)
    if full:
        cx0 = BC_SCREEN
        cinema(c, cx0[0], cx0[1], p(cx0[1]), lit=lit, L=L)
        for bx, bg, bl in BC_BENCHES:
            low = .52 if o.get("low") else 1.
            log_seat(c, bx, bg, p(bg) * low, bl / low)
        shower(c, BC_SHOWER[0], BC_SHOWER[1], p(BC_SHOWER[1]))
        N.string_bulbs(c, 950, 790 - 3.5 * p(790), BC_SCREEN[0] - 4.3 * p(BC_SCREEN[1]), BC_SCREEN[1] - 5.8 * p(BC_SCREEN[1]),
                       40, 8, lit, L=L if lit else None)
        ice_machine(c, BC_ICE[0], BC_ICE[1], p(BC_ICE[1]))
        # table (crown spot) with two stools
        tx, tg = BC_TABLE
        st = p(tg)
        shadow(c, tx, tg, .9 * st, .25)
        for k in (-1, 1):
            N.bamboo(c, tx + k * .6 * st, tg, tx + k * .6 * st, tg - .75 * st, .07 * st, "c9b070", 2)
        box(c, tx - .8 * st, tg - .8 * st, 1.6 * st, .1 * st, "b98a5a", 3, 2.5)
        for k in range(6):
            line(c, ((tx - .78 * st + k * .3 * st, tg - .79 * st), (tx - .78 * st + k * .3 * st, tg - .71 * st)), "8a6040", 1.2)
        for k in (-1, 1):
            sx = tx + k * 1.15 * st
            shadow(c, sx, tg + .1 * st, .25 * st)
            box(c, sx - .2 * st, tg + .1 * st - .45 * st, .4 * st, .45 * st, "9a7048", 6, 2)
            oval(c, sx, tg + .1 * st - .45 * st, .2 * st, .06 * st, "d9b87a", 1.5)
        # carved sign "BEN CITY"
        sx, sg = BC_SIGN
        if o.get("offset"): sx -= 172
        ss = p(sg)
        for k in (-1, 1):
            N.plank(c, sx + k * .7 * ss, sg, sx + k * .7 * ss, sg - 1.7 * ss, .12 * ss, "8a6040", 2)
        shadow(c, sx, sg, 1.0 * ss, .25)
        poly(c, [(sx - 1.0 * ss, sg - 1.9 * ss), (sx + 1.0 * ss, sg - 1.95 * ss), (sx + .95 * ss, sg - 1.25 * ss), (sx - 1.0 * ss, sg - 1.2 * ss)],
             "c99a5e", 2.5)
        label(c, "BEN CITY", sx + 2, sg - 1.48 * ss + 2, .34 * ss, "4a2a14")
        label(c, "BEN CITY", sx, sg - 1.48 * ss, .34 * ss, "6a4224")
        coconuts(c, 1850, 1080, p(1080), 5, 8)
        if fun:
            giant_shell(c, BC_TUB[0], BC_TUB[1], p(BC_TUB[1]))
        else:
            N.bush(c, BC_TUB[0] + 100, BC_TUB[1], 1.4, p(BC_TUB[1]), 177, flowers=("ef4a5a",))
        (h0x, h0g), (h1x, h1g) = BC_HAMMOCK                     # hammock posts stay; the hammocks go in +empty
        for hx_, hg_ in BC_HAMMOCK:
            N.bamboo(c, hx_, hg_, hx_, hg_ - 1.7 * p(hg_), .1 * p(hg_), "a98a5a", 2)
            shadow(c, hx_, hg_, .3 * p(hg_))
        if not empty:
            ya, yb = h0g - 1.5 * p(h0g), h1g - 1.5 * p(h1g)
            c.move_to(h0x, ya)
            c.curve_to(h0x + 90, ya + .8 * p(h0g), h1x - 90, yb + .8 * p(h1g), h1x, yb)
            c.curve_to(h1x - 90, yb + .55 * p(h1g), h0x + 90, ya + .55 * p(h0g), h0x, ya)
            S.fin(c, "ef8a6b", 2.5)
            for k, col in enumerate(("35c6c9", "f4a3b4", "fff4dc")):
                box(c, 1500 + k * 90, 1250, 70, 22, col, 6, 2)
        if lit:
            L.light("mid", BC_ICE[0], BC_ICE[1] - 1.9 * p(BC_ICE[1]), 140, "ffb0d0", .6)
    bk = L.layer("bike", off=True)
    bike(bk, BC_ICE[0] - 1.65 * p(BC_ICE[1]), BC_ICE[1], p(BC_ICE[1]), -1)
    line(bk, ((BC_ICE[0] - 1.1 * p(BC_ICE[1]), BC_ICE[1] - .34 * p(BC_ICE[1])),
              (BC_ICE[0] - .75 * p(BC_ICE[1]), BC_ICE[1] - 1.4 * p(BC_ICE[1]))), "3a3a44", 3)      # chain to the crank
    cr = L.layer("crown", off=True)
    crown(cr, BC_TABLE[0] + .25 * p(BC_TABLE[1]), BC_TABLE[1] - .8 * p(BC_TABLE[1]), p(BC_TABLE[1]))
    if fun:
        cart = L.layer("cart", off=True)
        box(cart, 345, 262, 80, 36, "d9503f", 8, 2)
        oval(cart, 362, 300, 9, 9, "3a3a44", 1.5); oval(cart, 408, 300, 9, 9, "3a3a44", 1.5)
    for k in range(4):
        N.leaf(n, W + 60, 1350 - k * 90, 360 + k * 25, -math.pi * (.88 - k * .07), "3f9446", 2.5)


def _bc_marks():
    seats = {}
    floors = {}
    for i, (bx, bg, bl) in enumerate(BC_BENCHES):
        for sd, dx in (("l", -.5), ("r", .5)):
            seats[f"bench{i}{sd}"] = (round(bx + dx * p(bg)), round(bg - .4 * p(bg)))
            floors[f"bench{i}{sd}"] = bg
    tx, tg = BC_TABLE
    for sd, k in (("l", -1), ("r", 1)):
        seats[f"stool_{sd}"] = (round(tx + k * 1.15 * p(tg)), round(tg + .1 * p(tg) - .45 * p(tg)))
        floors[f"stool_{sd}"] = round(tg + .1 * p(tg))
    sh = {k: (.4 if k.startswith("bench") else .45) for k in seats}
    st = BC_SCREEN
    return mkz(BC_HZ, dict(square=(1000, 1100), table_front=(BC_TABLE[0], 1250), ice_front=(BC_ICE[0] + 120, 1200),
                           cinema_front=(1900, 1100),
                           shower_front=(BC_SHOWER[0] - 230, 1030), house_door=(round(560 + .85 * p(770)), 775),
                           sign_side=(BC_SIGN[0] - 300, 1260), front=(1200, 1300)),
               seats=seats, seat_floors=floors, seat_h=sh,
               tops=dict(table=(round(tx - .8 * p(tg)), round(tx + .8 * p(tg)), round(tg - .8 * p(tg))),
                         ice_cups=(round(BC_ICE[0] + .8 * p(BC_ICE[1])), round(BC_ICE[0] + 1.1 * p(BC_ICE[1])), round(BC_ICE[1] - 1.05 * p(BC_ICE[1])))),
               screen_rect=(round(BC_SCREEN[0] - 4 * p(BC_SCREEN[1])), round(BC_SCREEN[1] - 5.7 * p(BC_SCREEN[1])),
                            round(BC_SCREEN[0] + 4 * p(BC_SCREEN[1])), round(BC_SCREEN[1] - 1.2 * p(BC_SCREEN[1]))),
               props=dict(crown=(round(tx + .25 * p(tg)), round(tg - .8 * p(tg))),
                          screen=(st[0], round(st[1] - 3.45 * p(st[1]))),
                          spout=(round(BC_ICE[0] + .75 * p(BC_ICE[1])), round(BC_ICE[1] - 1.3 * p(BC_ICE[1]))),
                          crank=(round(BC_ICE[0] - .75 * p(BC_ICE[1])), round(BC_ICE[1] - 1.4 * p(BC_ICE[1]))),
                          shower_head=(round(BC_SHOWER[0] + .2 * p(BC_SHOWER[1])), round(BC_SHOWER[1] - 2.1 * p(BC_SHOWER[1]))),
                          tub=(BC_TUB[0], round(BC_TUB[1] - .55 * p(BC_TUB[1]))), fire=BC_FIRE, sign=BC_SIGN, still_camp=(1750, 1150),
                          hammock=(round((BC_HAMMOCK[0][0] + BC_HAMMOCK[1][0]) / 2), round(BC_HAMMOCK[0][1] - .9 * p(BC_HAMMOCK[0][1]))),
                          bike_saddle=(round(BC_ICE[0] - 1.65 * p(BC_ICE[1]) + .15 * p(BC_ICE[1])), round(BC_ICE[1] - .92 * p(BC_ICE[1]))),
                          bike_pedal=(round(BC_ICE[0] - 1.65 * p(BC_ICE[1])), round(BC_ICE[1] - .34 * p(BC_ICE[1]))),
                          bike_bar=(round(BC_ICE[0] - 1.65 * p(BC_ICE[1]) - .57 * p(BC_ICE[1])), round(BC_ICE[1] - 1.05 * p(BC_ICE[1])))),
               water=dict(horizon=BC_HZ, line=BC_SHORE), horizon=BC_HZ,
               note="+camp/+village have no cinema/benches/table/machine: use stand marks only; bike saddle .92 m (rider hips there)")


stage("bencity", marks=_bc_marks(),
      walk=dict(floor=[[(-60, 760), (1150, 760)] + BC_SHORE + [(2460, 1400), (-60, 1400)]],
                block=[(f"house{i}", round(hx - 2.0 * p(hg)), round(hx + 2.0 * p(hg)), hg - 30, hg + 4) for i, (hx, hg, d) in enumerate(BC_HOUSES)] +
                      [(f"bench{i}", round(bx - bl / 2 * p(bg)), round(bx + bl / 2 * p(bg)), bg - 30, bg + 4) for i, (bx, bg, bl) in enumerate(BC_BENCHES)] +
                      [("ice", round(BC_ICE[0] - 2.2 * p(BC_ICE[1])), round(BC_ICE[0] + 1.2 * p(BC_ICE[1])), BC_ICE[1] - 40, BC_ICE[1] + 4),
                       ("table", round(BC_TABLE[0] - 1.4 * p(BC_TABLE[1])), round(BC_TABLE[0] + 1.4 * p(BC_TABLE[1])), BC_TABLE[1] - 40, BC_TABLE[1] + 30),
                       ("shower", round(BC_SHOWER[0] - .8 * p(BC_SHOWER[1])), round(BC_SHOWER[0] + .8 * p(BC_SHOWER[1])), BC_SHOWER[1] - 30, BC_SHOWER[1] + 4),
                       ("sign", round(BC_SIGN[0] - 1.0 * p(BC_SIGN[1])), round(BC_SIGN[0] + 1.0 * p(BC_SIGN[1])), BC_SIGN[1] - 30, BC_SIGN[1] + 4),
                       ("tub", round(BC_TUB[0] - 1.3 * p(BC_TUB[1])), round(BC_TUB[0] + 1.3 * p(BC_TUB[1])), BC_TUB[1] - 40, BC_TUB[1] + 6),
                       ("fire", BC_FIRE[0] - 150, BC_FIRE[0] + 150, BC_FIRE[1] - 40, BC_FIRE[1] + 40),
                       ("hammock_posts", BC_HAMMOCK[0][0] - 30, BC_HAMMOCK[1][0] + 30, BC_HAMMOCK[0][1] - 20, BC_HAMMOCK[1][1] + 6),
                       ("palm_front", 0, 160, 1270, 1305), ("cinema_masts", 1300, 2200, 770, 800)]))(_bencity)


# per-variant MARKS / WALK for the early states (fewer objects)
_floor = [[(-60, 760), (1150, 760)] + BC_SHORE + [(2460, 1400), (-60, 1400)]]
_camp_common = dict(seats=dict(log_l=(round(700 - .45 * p(1060)), round(1060 - .4 * p(1060))), log_r=(round(700 + .45 * p(1060)), round(1060 - .4 * p(1060))),
                               crate=(420, round(1080 - .5 * p(1080)))),
                    seat_floors=dict(log_l=1060, log_r=1060, crate=1080), seat_h=dict(log_l=.4, log_r=.4, crate=.5),
                    props=dict(fire=BC_FIRE, coconuts=(1500, 960), still_camp=(1750, 1150)),
                    water=dict(horizon=BC_HZ, line=BC_SHORE), horizon=BC_HZ)
_camp_blocks = [("fire", BC_FIRE[0] - 150, BC_FIRE[0] + 150, BC_FIRE[1] - 40, BC_FIRE[1] + 40),
                ("log", round(700 - .8 * p(1060)), round(700 + .8 * p(1060)), 1030, 1064),
                ("crate", round(420 - .4 * p(1080)), round(420 + .4 * p(1080)), 1050, 1084), ("palm_front", 0, 160, 1270, 1305)]
S.MARKS["bencity+camp"] = mkz(BC_HZ, dict(lean_to=(600, 840), square=(1100, 1120), shore=(1500, 760), front=(1200, 1300)), **_camp_common)
S.WALK["bencity+camp"] = dict(floor=_floor, block=_camp_blocks + [("lean_to", round(600 - 1.6 * p(820)), round(600 + 1.6 * p(820)), 800, 824),
                                                                  ("still", 1550, 1950, 1110, 1190)])
S.MARKS["bencity+village"] = mkz(BC_HZ, dict(square=(1100, 1120), house_door=(round(560 + .85 * p(770)), 775), shore=(1500, 760), front=(1200, 1300)),
                                 **_camp_common)
S.WALK["bencity+village"] = dict(floor=_floor, block=_camp_blocks + [("lean_to", round(1000 - 1.6 * p(800)), round(1000 + 1.6 * p(800)), 780, 804)] +
                                 [(f"house{i}", round(hx - 2.0 * p(hg)), round(hx + 2.0 * p(hg)), hg - 30, hg + 4) for i, (hx, hg, d) in enumerate(BC_HOUSES[:2])])
S.MARKS["bencity+village"]["props"] = dict(fire=BC_FIRE, coconuts=(1500, 960))
