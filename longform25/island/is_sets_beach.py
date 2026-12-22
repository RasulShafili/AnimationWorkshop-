"""island beach sets: beach (morning after the wreck / :dusk waiting), camp (day / :dusk), climax (:red, raft layer ON,
board "90"), volcano (wide island: day / :red erupting / +deck), zipline (day / :red, rider pulley + boat layers OFF).
Outdoor depth: yv = horizon (camera ~2.2 m up), so P(y) = PPM * (y - hz) / (F - hz). Registered into is_sets."""
import math
import random

import is_sets as S
from is_sets import (F, W, H, PPM, CREAM, INK, box, rect, poly, oval, line, grad, halo, label, shadow, lt, dk, rc, stage)
import is_nature as N
from is_sets_sea import raft_draw, big_boat, far_island

NAMES = ["beach", "beach:dusk", "camp", "camp:dusk", "climax:red", "climax:red+noraft", "volcano", "volcano:red",
         "volcano+deck", "zipline", "zipline:red", "zipline+withrider", "zipline:red+withrider+withboat"]


def mkz(hz, stand, **kw):
    return S.mk(F, stand, yv=hz, **kw)


def Pz(y, hz):
    return S.P(y, hz)


def shore(c, pts, sea_rect, tod, hz, seed=4, sun_x=None):
    """Sea down to the shoreline `pts` (left->right), then sand below; returns the polygon for MARKS."""
    x0, x1 = sea_rect
    N.sea(c, hz, max(p[1] for p in pts) + 40, tod, seed=seed, sun_x=sun_x, x0=x0, x1=x1)
    # shallow turquoise band near the line
    sh = [(x, y - 26 - 10 * math.sin(x / 140)) for x, y in pts]
    poly(c, sh + list(reversed(pts)), dict(day="6fe0d4", dusk="8fb6a8", red="7a3a24", storm="5c7a70", night="2a5a74",
                                           sunrise="9fe0d0")[tod], 0, .75, out=False)


def sand_below(c, pts, tod, seed=3):
    top, bot = dict(day=("f6dea6", "ebc27a"), dusk=("f2c890", "d9a46a"), red=("c8784a", "9a5232"),
                    night=("6a7090", "4a5070"), sunrise=("f6d8a8", "e8bc80"), storm=("b8b08a", "9a9270"))[tod]
    c.save()
    c.move_to(pts[0][0], pts[0][1])
    for p in pts[1:]:
        c.line_to(*p)
    c.line_to(W + 60, H + 30); c.line_to(-60, H + 30); c.close_path()
    c.clip()
    N.sand(c, min(p[1] for p in pts) - 5, H + 20, top, bot, seed=seed)
    c.restore()
    N.wet_edge(c, pts, 22, dict(day="d9b478", dusk="c89a68", red="7a4028", night="4a5068", sunrise="d6b07a", storm="8a8468")[tod])


def suitcase(c, x, g, s, col="5b7fa8", ang=0.):
    c.save(); c.translate(x, g); c.rotate(ang)
    box(c, -.35 * s, -.25 * s, .7 * s, .25 * s, col, 6, 2.5)
    box(c, -.1 * s, -.3 * s, .2 * s, .06 * s, dk(col, .3), 3, 2)
    line(c, ((-.35 * s, -.12 * s), (.35 * s, -.12 * s)), dk(col, .25), 2)
    c.restore()
    shadow(c, x, g, .4 * s, .2)


def life_jacket(c, x, g, s, ang=0.):
    c.save(); c.translate(x, g); c.rotate(ang)
    poly(c, [(-.25 * s, 0), (-.27 * s, -.18 * s), (-.12 * s, -.22 * s), (0, -.12 * s), (.12 * s, -.22 * s),
             (.27 * s, -.18 * s), (.25 * s, 0)], "f08a2c", 2.5)
    line(c, ((-.2 * s, -.07 * s), (.2 * s, -.07 * s)), "fff4dc", 3)
    c.restore()


def wreck(c, x, y, w, tod="day"):
    """The ferry on the reef, far out: listing hull, cabin, broken funnel, white surf rocks (static)."""
    s = w / 10
    c.save(); c.translate(x, y); c.rotate(-.18)
    poly(c, [(-5 * s, -1.6 * s), (5.2 * s, -1.9 * s), (4.4 * s, 0), (-4.6 * s, .2 * s)], ("566580" if tod == "night" else "f2efe6"), 2)
    poly(c, [(-4.9 * s, -.5 * s), (5 * s, -.7 * s), (4.4 * s, 0), (-4.6 * s, .2 * s)], "2f6fa8", 2)
    box(c, -3.5 * s, -3.2 * s, 4 * s, 1.6 * s, ("566580" if tod == "night" else "f2efe6"), 2, 2)
    for k in range(4):
        box(c, -3.2 * s + k * .9 * s, -2.8 * s, .55 * s, .45 * s, "6f8aa0", 2, 1.2)
    box(c, 1.6 * s, -3.0 * s, 1.0 * s, 1.2 * s, ("566580" if tod == "night" else "f2efe6"), 2, 2)
    poly(c, [(1.7 * s, -3.0 * s), (2.5 * s, -3.0 * s), (2.3 * s, -3.5 * s), (1.9 * s, -3.3 * s)], "2f6fa8", 1.5)
    c.restore()
    for k in range(6):                                          # reef rocks around the hull
        N.rock(c, x - 5 * s + k * 2.1 * s, y + .4 * s, 1.4 * s, .5 * s, "8a8478" if tod != "red" else "4a2a22", k, 1.2)


def N_inside(pts, x, y):
    ins = False
    j = len(pts) - 1
    for i in range(len(pts)):
        xi, yi = pts[i]; xj, yj = pts[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi:
            ins = not ins
        j = i
    return ins


def board90(c, x, g, s, txt="90"):
    """Carved countdown board on two stakes (static)."""
    for k in (-1, 1):
        N.plank(c, x + k * .45 * s, g, x + k * .42 * s, g - 1.5 * s, .1 * s, "8a6040", 2)
    shadow(c, x, g, .6 * s, .25)
    box(c, x - .65 * s, g - 1.55 * s, 1.3 * s, .8 * s, "c99a5e", 6, 2.5)
    for k in range(1, 4):
        line(c, ((x - .62 * s, g - 1.55 * s + k * .2 * s), (x + .62 * s, g - 1.55 * s + k * .2 * s)), dk("c99a5e", .18), 1.5, .7)
    label(c, txt, x + 3, g - 1.0 * s + 3, .58 * s, "3a2414")
    label(c, txt, x, g - 1.0 * s, .58 * s, "5a3a22")
    return (x, g - 1.15 * s)


def fire_pit(c, x, g, s, burnt=True):
    shadow(c, x, g, .7 * s, .2)
    oval(c, x, g, .55 * s, .16 * s, "4a3a34", 2)
    if burnt:
        for a, ln in ((.3, .9), (-.4, .8), (2.8, .7)):
            N.log(c, x - math.cos(a) * .35 * s, g - .05 * s, x + math.cos(a) * .35 * s, g - .05 * s - math.sin(a) * .1 * s,
                  .06 * s, "3a2a24", 1.5)
    for k in range(11):
        a = k * math.tau / 11
        N.rock(c, x + math.cos(a) * .6 * s, g + math.sin(a) * .18 * s + .02 * s, .22 * s, .14 * s,
               ("9a9590", "8a8580", "a8a29a")[k % 3], k, 1.5)


def solar_still(c, x, g, s):
    """Pit in the sand + plastic sheet held by stones + pebble in the middle + coconut cup under it."""
    oval(c, x, g, .9 * s, .28 * s, "c8a064", 2)
    oval(c, x, g + .02 * s, .78 * s, .22 * s, "9a7444", 0, out=False)
    oval(c, x, g + .05 * s, .16 * s, .07 * s, "7a5a3a", 1.5)                    # coconut cup (under the sheet)
    oval(c, x, g + .03 * s, .12 * s, .04 * s, "bfe8ff", 1, .9, out=False)
    c.move_to(x - .82 * s, g - .02 * s)                                         # sagging sheet
    c.curve_to(x - .4 * s, g + .12 * s, x + .4 * s, g + .12 * s, x + .82 * s, g - .02 * s)
    c.curve_to(x + .4 * s, g - .22 * s, x - .4 * s, g - .22 * s, x - .82 * s, g - .02 * s)
    c.set_source_rgba(*S.I.C("dff4ff"), .45); c.fill_preserve()
    c.set_source_rgba(*S.I.C("8ab4c8"), .8); c.set_line_width(2); c.stroke()
    for k in range(5):
        line(c, ((x - .5 * s + k * .22 * s, g - .1 * s), (x - .45 * s + k * .22 * s, g - .08 * s)), "ffffff", 2, .8)
    N.rock(c, x + .02 * s, g + .02 * s, .1 * s, .07 * s, "8a8580", 3, 1.2)       # pebble at the low point
    for k in range(10):
        a = k * math.tau / 10
        N.rock(c, x + math.cos(a) * .88 * s, g + math.sin(a) * .27 * s + .03 * s, .2 * s, .12 * s, "a8a29a", k + 3, 1.5)


def lean_to(c, x, g, s, seed=0):
    """A-frame palm-frond shelter, 3 m wide, ridge 2.1 m; open front shows the dark inside + a sleeping mat."""
    for k in (-1, 1):
        N.bamboo(c, x + k * 1.5 * s, g, x, g - 2.2 * s, .09 * s, "a98a5a", 2)
    poly(c, [(x - 1.2 * s, g), (x, g - 1.75 * s), (x + 1.2 * s, g)], "2a3a24", 2)
    poly(c, [(x - .9 * s, g - .02 * s), (x + .9 * s, g - .02 * s), (x + .8 * s, g - .14 * s), (x - .8 * s, g - .14 * s)], "e8c07a", 1.5)
    for k in (-1, 1):                                           # thatched roof sides (fronds) framing the opening
        N.thatch(c, [(x, g - 2.1 * s), (x + k * .25 * s, g - 2.15 * s), (x + k * 1.75 * s, g + .02 * s),
                     (x + k * 1.2 * s, g + .02 * s)], "7ab84e", seed + k, 2)
    for k in range(5):
        N.leaf(c, x + (k - 2) * .35 * s, g - 1.9 * s + abs(k - 2) * .35 * s, .7 * s, -math.pi / 2 + (k - 2) * .5, "5a9e42", 1.5)
    shadow(c, x, g, 1.8 * s, .25)


def coconuts(c, x, g, s, n=5, seed=0):
    rng = random.Random(seed)
    for k in range(n):
        oval(c, x + (k - n / 2) * .2 * s + rng.uniform(-.04, .04) * s, g - .1 * s - (k % 2) * .12 * s, .12 * s, .11 * s,
             rng.choice(("7a5a3a", "6e7d34", "8a6a3a")), 2)


def log_seat(c, x, g, s, ln=1.6):
    shadow(c, x, g, ln * .55 * s, .22)
    N.log(c, x - ln / 2 * s, g - .2 * s, x + ln / 2 * s, g - .2 * s, .2 * s, "9a7048", 2.5)
    return g - .4 * s


def jungle_edge(c, x0, x1, base, hz, tod, seed=0, palms=(), s_at=None):
    cols = dict(day=("2f7a3e", "3f9446", "4fae4a"), dusk=("2a5a44", "3a7048", "4a8450"), red=("1e1414", "2a1a18", "3a2018"),
                night=("12263a", "1a3446", "224252"), sunrise=("2f7a3e", "3f9446", "4fae4a"), storm=("2a443a", "3a5a48", "4a6a52"))[tod]
    N.canopy(c, x0, x1, base, base - 260, seed, cols, rim="ff7a3a" if tod == "red" else None)
    for k, (px, pb, hm, lean) in enumerate(palms):
        N.palm(c, px, pb, hm, s_at(pb), lean, seed * 7 + k, cols=(cols[1], lt(cols[2], .1)), lw=2, shade=False)


# ------------------------------------------------------------------ BEACH (morning after the wreck / dusk waiting)
BH_HZ = 560
BH_SHORE = [(600, 700), (900, 728), (1200, 752), (1500, 776), (1800, 800), (2100, 822), (2460, 846)]
BH_CRATE = (1520, 1090)


def _beach(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod = L.tod
    hz = BH_HZ
    def far(c_, t_):
        sun = (1900, 170, 55) if t_ == "day" else (1700, hz - 30, 70)
        N.asky(c_, t_, hz, 61, sun=sun, clouds=[(1100, hz - 160, 700, 360), (2000, hz - 280, 560, 300), (2450, hz - 60, 500, 200)])
        shore(c_, BH_SHORE, (500, W + 50), t_, hz, sun_x=sun[0] if t_ != "day" else None)
        wreck(c_, 1850, 612, 330, t_)
        far_island(c_, 1350, hz, 200, 14, "86a8c0" if t_ == "day" else "8a7090")
    far(sk, "day")
    L.sky_fn = far
    p = lambda y: Pz(y, hz)
    # jungle headland on the left, reaching the shore
    jungle_edge(f, -60, 700, 720, hz, "day", 2, palms=[(120, 760, 8, .15), (420, 730, 7, -.2), (650, 715, 6, .25)], s_at=p)
    for k in range(4):
        N.rock(f, 560 + k * 70, 712 + k * 4, 90 - k * 10, 40, "8f8a84", k, 2, moss=True)
    sand_below(c, [(-60, 715)] + BH_SHORE, "day")
    # foreground palms (left, big, crowns cropped by the frame) + bushes
    N.bush(c, 70, 1060, 2.6, p(1060), 3, flowers=("ef4a5a", "f4a3b4"))
    N.palm(c, 260, 1240, 9, p(1240), .32, 5, lw=3)
    N.palm(c, 2310, 990, 7.5, p(990), -.35, 9)
    N.bush(c, 2330, 1010, 2.0, p(1010), 7, flowers=("ef4a5a",))
    N.grass_tufts(c, -40, 520, 780, 1000, 40, 2)
    rng = random.Random(4)
    if tod == "day":                                            # debris from the wreck
        sc = p(1000)
        suitcase(c, 900, 1000, p(1000), "5b7fa8", -.1)
        life_jacket(c, 1210, 940, p(940), .3)
        life_jacket(c, 2050, 1180, p(1180), -.2)
        N.plank(c, 1700, 920, 1960, 900, .14 * p(910), "c9d6e0", 2)        # broken ferry panel
        N.plank(c, 640, 1170, 900, 1200, .16 * p(1185), "b98a5a", 2)
        box(c, 1050, 1260 - .12 * p(1260), .8 * p(1260), .12 * p(1260), "4f8fb8", 8, 2.5)  # ferry seat cushion
        for k in range(3):                                      # bottles / cans
            oval(c, 760 + k * 520, 870 + k * 50, 12, 6, ("7fc7a0", "d9503f", "f2efe6")[k], 1.5)
    else:                                                       # dusk: a line of footprints to the water, a hammock rope
        for k in range(14):
            x, y = 1250 + k * 22 + (k % 2) * 16, 1240 - k * 34
            oval(c, x, y, 9 - k * .3, 4 - k * .1, "c89a68", 1, .6, out=False)
    for k in range(3):
        N.rock(c, 1900 + k * 120, 1040 + k * 12, 100 - k * 20, 45, "a8a29a", k + 8, 2.5)
    # the crate (Ms. Park's seat)
    cx, cg = BH_CRATE
    N.crate(c, cx, cg, .75, .5, p(cg), txt="FERRY")
    # near: palm leaf tips at the top right corner
    for k in range(4):
        N.leaf(n, 2460, -40 + k * 60, 260 + k * 20, math.pi * (.72 + k * .05), "3f9a45", 2.5)


stage("beach",
      marks=mkz(BH_HZ, dict(left=(700, 1150), center=(1150, 1120), right=(1850, 1130), crate_front=(BH_CRATE[0] - 140, 1130),
                            waterline=(1500, 800), far=(1200, 860), front=(1200, 1280)),
                seats=dict(crate=(BH_CRATE[0], round(BH_CRATE[1] - .5 * Pz(BH_CRATE[1], BH_HZ)))),
                seat_floors=dict(crate=BH_CRATE[1]), seat_h=dict(crate=.5),
                props=dict(wreck=(1850, 600), horizon=(1500, BH_HZ), suitcase=(900, 1000)),
                water=dict(horizon=BH_HZ, line=BH_SHORE, note="foam/waves per-frame along water.line"), horizon=BH_HZ),
      walk=dict(floor=[[(-60, 760), (600, 715)] + BH_SHORE + [(2460, 1400), (-60, 1400)]],
                block=[("crate", BH_CRATE[0] - 110, BH_CRATE[0] + 110, BH_CRATE[1] - 40, BH_CRATE[1] + 4),
                       ("palm", 200, 330, 1210, 1245), ("bush_l", -60, 260, 1000, 1065), ("bush_r", 2180, 2460, 960, 1015),
                       ("rocks", 1830, 2200, 1010, 1070)]))(_beach)


# ------------------------------------------------------------------ CAMP (day / dusk)
CP_HZ = 600
CP_SHORE = [(-60, 760), (500, 742), (1000, 728), (1500, 724), (2000, 736), (2460, 752)]
CP_FIRE = (1080, 1060)
CP_STILL = (1820, 1150)
CP_LOGS = [(760, 1010, 1.7), (1400, 1000, 1.7)]
CP_CRATE = (420, 1150)


def _camp(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    hz = CP_HZ
    def far(c_, t_):
        sun = (700, 140, 55) if t_ == "day" else (1500, hz - 25, 80)
        N.asky(c_, t_, hz, 83, sun=sun, clouds=[(300, hz - 220, 620, 340), (1200, hz - 60, 900, 300), (2200, hz - 250, 640, 360)])
        shore(c_, CP_SHORE, (-60, W + 60), t_, hz, seed=6, sun_x=None if t_ == "day" else sun[0])
        far_island(c_, 2100, hz, 160, 12, "86a8c0" if t_ == "day" else "8a6a90")
    far(sk, "day")
    L.sky_fn = far
    p = lambda y: Pz(y, hz)
    sand_below(c, CP_SHORE, "day", seed=8)
    # palms framing both sides, lean-to under the left palms, coconut pile
    N.palm(c, 170, 1300, 9, p(1300), .25, 21, lw=3)
    N.palm(c, 2280, 1260, 8.5, p(1260), -.3, 22, lw=3)
    N.palm(c, 520, 880, 7, p(880), .18, 23)
    N.palm(c, 1980, 860, 6.5, p(860), -.2, 24)
    lean_to(c, 640, 900, p(900), 3)
    N.bush(c, 340, 890, 1.6, p(890), 11, flowers=("ef4a5a",))
    N.bush(c, 2180, 900, 1.8, p(900), 12)
    coconuts(c, 1650, 940, p(940), 6, 2)
    # clothes line between the two mid palms (shirts hang still; no wind animation)
    x0_, y0_, x1_, y1_ = 560, 880 - 2.2 * p(880), 1960, 860 - 2.2 * p(860)
    line(c, [(x0_ + (x1_ - x0_) * k / 30, y0_ + (y1_ - y0_) * k / 30 + 60 * math.sin(math.pi * k / 30)) for k in range(31)],
         "8a6a4a", 2.5)
    for k, col in enumerate(("ef8a6b", "f2b733", "fff4dc", "35c6c9", "f4a3b4")):
        u = .18 + k * .15
        hx, hy = x0_ + (x1_ - x0_) * u, y0_ + (y1_ - y0_) * u + 60 * math.sin(math.pi * u)
        poly(c, [(hx - 32, hy), (hx + 32, hy), (hx + 40, hy + 22), (hx + 24, hy + 18), (hx + 24, hy + 70), (hx - 24, hy + 70),
                 (hx - 24, hy + 18), (hx - 40, hy + 22)], col, 2)
    # fire pit (flames per-frame), two log seats, solar still with coconut cup, crate, water bottles
    fire_pit(c, CP_FIRE[0], CP_FIRE[1], p(CP_FIRE[1]))
    for lx, lg, ln in CP_LOGS:
        log_seat(c, lx, lg, p(lg), ln)
    solar_still(c, CP_STILL[0], CP_STILL[1], p(CP_STILL[1]))
    N.crate(c, CP_CRATE[0], CP_CRATE[1], .75, .5, p(CP_CRATE[1]), txt="FERRY")
    for k in range(3):                                          # plastic water bottles from the ferry, standing
        bx_, bs = 1290 + k * 40, p(1250)
        shadow(c, bx_, 1250, .06 * bs, .3)
        box(c, bx_ - .035 * bs, 1250 - .24 * bs, .07 * bs, .24 * bs, "bfe8ff", 6, 2)
        box(c, bx_ - .02 * bs, 1250 - .28 * bs, .04 * bs, .04 * bs, "2f6fa8", 2, 1.5)
        rect(c, bx_ - .035 * bs, 1250 - .16 * bs, .07 * bs, .05 * bs, "35c6c9")
    N.rock(c, 2100, 1100, 160, 70, "a8a29a", 31, 2.5)
    N.grass_tufts(c, -40, 2460, 780, 900, 30, 5)
    for k in range(4):
        N.leaf(n, -40, 1200 + k * 50, 260 + k * 25, -math.pi * (.08 + k * .07), "3f9a45", 2.5)


stage("camp",
      marks=mkz(CP_HZ, dict(left=(620, 1150), center=(1200, 1130), right=(1450, 1160), fire_front=(CP_FIRE[0], 1180),
                            still_side=(CP_STILL[0] - 300, 1160), shore=(1200, 760), front=(1200, 1290)),
                seats={**{f"log{i}{s_}": (round(lx + dx * Pz(lg, CP_HZ)), round(lg - .4 * Pz(lg, CP_HZ)))
                          for i, (lx, lg, ln) in enumerate(CP_LOGS) for s_, dx in (("l", -.45), ("r", .45))},
                       "crate": (CP_CRATE[0], round(CP_CRATE[1] - .5 * Pz(CP_CRATE[1], CP_HZ)))},
                seat_floors={**{f"log{i}{s_}": lg for i, (lx, lg, ln) in enumerate(CP_LOGS) for s_ in "lr"}, "crate": CP_CRATE[1]},
                seat_h={**{f"log{i}{s_}": .4 for i in range(2) for s_ in "lr"}, "crate": .5},
                props=dict(fire=CP_FIRE, still=CP_STILL, coconut_cup=(CP_STILL[0], round(CP_STILL[1] + .05 * Pz(CP_STILL[1], CP_HZ))),
                           drip=(CP_STILL[0], round(CP_STILL[1] - .02 * Pz(CP_STILL[1], CP_HZ))), coconuts=(1650, 940),
                           lean_to=(640, 900)),
                water=dict(horizon=CP_HZ, line=CP_SHORE), horizon=CP_HZ),
      walk=dict(floor=[CP_SHORE + [(2460, 1400), (-60, 1400)]],
                block=[("fire", CP_FIRE[0] - 160, CP_FIRE[0] + 160, CP_FIRE[1] - 45, CP_FIRE[1] + 45),
                       ("still", CP_STILL[0] - 230, CP_STILL[0] + 230, CP_STILL[1] - 60, CP_STILL[1] + 70),
                       ("crate", CP_CRATE[0] - 100, CP_CRATE[0] + 100, CP_CRATE[1] - 40, CP_CRATE[1] + 4),
                       ("lean_to", 350, 930, 880, 905)] +
                      [(f"log{i}", round(lx - ln / 2 * Pz(lg, CP_HZ)), round(lx + ln / 2 * Pz(lg, CP_HZ)), lg - 40, lg + 4)
                       for i, (lx, lg, ln) in enumerate(CP_LOGS)]))(_camp)


# ------------------------------------------------------------------ CLIMAX (red sky, volcano behind, raft, board "90")
CX_HZ = 640
CX_SHORE = [(-60, 820), (500, 838), (1000, 856), (1500, 872), (2000, 890), (2460, 906)]
CX_RAFT = (1500, 905)
CX_BOARD = (520, 1080)
CX_CRATE = (2050, 1130)
CX_CRATER = (900, 150)


def _climax(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    hz = CX_HZ
    p = lambda y: Pz(y, hz)
    N.asky(sk, "red", 700, 91, sun=(1900, 260, 70), clouds=[(300, 330, 900, 300), (1500, 250, 1000, 260), (2350, 330, 700, 240)],
           raysn=7)
    # the island bends round: volcano behind a jungle ridge on the left, sea on the right
    N.volcano(f, CX_CRATER[0], 700, 1400, 700 - CX_CRATER[1], "red", 4)
    N.sea(f, hz, 1000, "red", seed=14, sun_x=1900, x0=1100)
    jungle_edge(f, -60, 1250, 840, hz, "red", 9, palms=[(110, 860, 7, -.15), (380, 852, 6, -.25), (1350, 848, 6.5, .25)], s_at=p)
    c.save()
    sand_below(c, [(-60, 834), (1100, 846), (1300, 870), (1500, 872), (2000, 890), (2460, 906)], "red", seed=13)
    c.restore()
    for k in range(5):                                          # glow of the mountain on the water (static reflection)
        halo(f, 1900, 700 + k * 40, 260 - k * 30, 14, "ff8a3a", .25)
    N.palm(c, 2330, 1300, 9, p(1300), -.3, 41, cols=("2a3a22", "3a4a26"), trunk="5a3a2a", lw=3)
    N.bush(c, 120, 1000, 2.2, p(1000), 17, cols=("2a3a22", "34482a", "1e2a1a"))
    board90(c, CX_BOARD[0], CX_BOARD[1], p(CX_BOARD[1]))
    N.crate(c, CX_CRATE[0], CX_CRATE[1], .75, .5, p(CX_CRATE[1]), "7a5038", txt="FERRY")
    for k in range(3):
        N.rock(c, 1100 + k * 140, 1230 + k * 8, 120 - k * 25, 50, "5a3a30", k + 20, 2.5)
    N.log(c, 1450, 1040, 1720, 1030, .1 * p(1035), "6a4430", 2)            # spare log / oars on the sand
    N.bamboo(c, 1020, 1000, 1320, 985, .07 * p(990), "a88a50", 2)
    rf = L.layer("raft")                                        # ON by default (static), +noraft when a shot moves it
    raft_draw(rf, CX_RAFT[0], CX_RAFT[1], p(CX_RAFT[1]), n=13, col="c8a060")


stage("climax", tod="red", native=True,
      marks=mkz(CX_HZ, dict(left=(700, 1150), center=(1200, 1120), right=(1750, 1130), raft_front=(CX_RAFT[0], 1010),
                            board_side=(CX_BOARD[0] + 230, 1110), crate_front=(CX_CRATE[0] - 150, 1150), front=(1200, 1290)),
                seats=dict(crate=(CX_CRATE[0], round(CX_CRATE[1] - .5 * Pz(CX_CRATE[1], CX_HZ)))),
                seat_floors=dict(crate=CX_CRATE[1]), seat_h=dict(crate=.5),
                tops=dict(raft_deck=(round(CX_RAFT[0] - 3.25 * Pz(CX_RAFT[1], CX_HZ)), round(CX_RAFT[0] + 3.25 * Pz(CX_RAFT[1], CX_HZ)),
                                     round(CX_RAFT[1] - .38 * Pz(CX_RAFT[1], CX_HZ)))),
                props=dict(crater=CX_CRATER, board=(CX_BOARD[0], round(CX_BOARD[1] - 1.15 * Pz(CX_BOARD[1], CX_HZ))),
                           raft=CX_RAFT, horizon=(1800, CX_HZ)),
                water=dict(horizon=CX_HZ, line=[(1100, 862), (1300, 870), (1500, 872), (2000, 890), (2460, 906)]),
                horizon=CX_HZ, raft_scale=1., note="raft deck = tops.raft_deck; people ON the raft stand on that line"),
      walk=dict(floor=[[(-60, 862), (1100, 862), (1500, 872), (2000, 890), (2460, 906), (2460, 1400), (-60, 1400)],
                       rc(round(CX_RAFT[0] - 3.2 * Pz(CX_RAFT[1], CX_HZ)), round(CX_RAFT[0] + 3.2 * Pz(CX_RAFT[1], CX_HZ)),
                          round(CX_RAFT[1] - .38 * Pz(CX_RAFT[1], CX_HZ)) - 4, round(CX_RAFT[1] - .38 * Pz(CX_RAFT[1], CX_HZ)) + 4)],
                block=[("board", CX_BOARD[0] - 170, CX_BOARD[0] + 170, CX_BOARD[1] - 30, CX_BOARD[1] + 4),
                       ("crate", CX_CRATE[0] - 110, CX_CRATE[0] + 110, CX_CRATE[1] - 40, CX_CRATE[1] + 4),
                       ("palm", 2250, 2420, 1270, 1305), ("bush", -60, 300, 950, 1005)]))(_climax)


# ------------------------------------------------------------------ VOLCANO (wide island view: day / red / +deck)
VO_HZ = 700
VO_CRATER = (1250, 170)


def _volcano(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod = L.tod
    hz = VO_HZ
    red = tod == "red"
    if red:
        N.asky(sk, "red", hz, 95, sun=(2100, 300, 60), clouds=[(400, 360, 900, 300), (2000, 300, 1000, 280)], raysn=6)
    else:
        def far(c_, t_):
            N.asky(c_, t_, hz, 95, sun=(2050, 160, 55), clouds=[(350, 420, 700, 380), (2150, 480, 600, 330), (1700, 140, 380, 140)])
        far(sk, "day")
        L.sky_fn = far
    t_ = "red" if red else "day"
    N.sea(f, hz, H, t_, seed=17, glint=1.3)
    # island body: beach ring, jungle, volcano centre, river from the slope to the sea (Kai's valley), Ben City on the right beach
    isl = [(120, 1180), (300, 1000), (520, 880), (800, 800), (1250, 760), (1700, 790), (2050, 880), (2280, 1020), (2380, 1180),
           (2300, 1300), (1900, 1360), (600, 1360), (220, 1300)]
    poly(f, [(x, y + 18) for x, y in isl], "6fe0d4" if not red else "7a3a24", 0, .8, out=False)
    poly(f, isl, "f3d79a" if not red else "9a5a3a", 2)
    inner = [(x + (1250 - x) * .08, y + (1100 - y) * .1) for x, y in isl]
    poly(f, inner, "4fae4a" if not red else "5a3422", 2)
    rng = random.Random(70)
    for row in range(6):                                        # jungle crowns over the whole island plain
        y = 860 + row * 70
        for k in range(26):
            x = 260 + k * 75 + rng.uniform(-20, 20)
            if not N_inside(inner, x, y + 20):
                continue
            col = rng.choice(("3f9446", "4fae4a", "2f7a3e", "5cbc52") if not red else ("4a2a1c", "5a3422", "3a2016"))
            oval(f, x, y, rng.uniform(34, 52), rng.uniform(22, 32), col, 1.5)
            oval(f, x - 10, y - 10, 14, 8, lt(col, .2), 1, .8, out=False)
    crater = N.volcano(f, VO_CRATER[0], 900, 1500, 900 - VO_CRATER[1], t_, 6, deck=o.get("variant") == "deck", ppm=9)
    for k in range(14):                                         # palms along the beach ring
        x = 330 + k * 135
        N.palm(f, x, 1250 + 40 * math.sin(k), 8, 13, .2 * math.sin(k * 2.1), 80 + k, nuts=False, lw=1.2,
               cols=("3f9a45", "6cc457") if not red else ("3a2016", "5a3422"), trunk="9a7650" if not red else "4a2a1c", shade=False)
    # river: from the slope down through Kai's valley (left) to the sea
    rv = [(980, 860), (900, 960), (760, 1040), (640, 1150), (520, 1260), (440, 1360)]
    line(f, rv, "5fc8e0" if not red else "8a4a3a", 16)
    line(f, rv, "8fe0f0" if not red else "a05a40", 6, .8)
    # Kai's hut + garden (tiny) and Ben City (tiny bamboo roofs + sail screen) on the right beach
    box(f, 560, 1070, 40, 26, "c9a46a", 2, 1.2)
    poly(f, [(552, 1072), (580, 1050), (608, 1072)], "d8b36a", 1.2)
    for k in range(4):
        line(f, ((620 + k * 12, 1100), (650 + k * 12, 1100)), "e0503a", 3)
    for k in range(6):
        bx = 1780 + k * 55
        by = 1230 + (k % 2) * 25
        box(f, bx, by - 22, 40, 22, "d4bd6e", 2, 1.2)
        poly(f, [(bx - 6, by - 20), (bx + 20, by - 40), (bx + 46, by - 20)], "d8b36a", 1.2)
    box(f, 2130, 1170, 70, 40, "fff4dc", 2, 1.2)
    # dam on the river (logs) just below the slope
    for k in range(5):
        oval(f, 900 + k * 9 - 18, 958, 8, 5, "8a6040", 1, out=False)
    # near: a few big palm leaves framing the corners (the camera is on a hill)
    for k in range(4):
        N.leaf(n, -60, 1300 - k * 70, 320 + k * 30, -math.pi * (.1 + k * .08), "2f7a3e" if not red else "1e2a1a", 2.5)
        N.leaf(n, W + 60, 1320 - k * 70, 300 + k * 30, -math.pi * (.9 - k * .08), "3f9446" if not red else "1e2a1a", 2.5)


stage("volcano", native=True,
      marks=S.mk(F, {}, props=dict(crater=VO_CRATER, lava_left=(1100, 300), lava_right=(1400, 300), kai_valley=(600, 1080),
                                   bencity=(1900, 1220), dam=(900, 958), river_mouth=(440, 1360), deck=(1010, 535)),
                 water=dict(horizon=VO_HZ), horizon=VO_HZ, note="wide aerial view: no people stand here"),
      walk=dict(floor=[], block=[]))(_volcano)


# ------------------------------------------------------------------ ZIPLINE (hill top -> beach post)
ZP_HZ = 640
ZP_HILL = 560                  # hill-top ground y under the tower (above the horizon: NOT on the ground plane)
ZP_S = S.P(850, 640)           # px/m on the hill top (the hill is ~as far as floor y 850)
ZP_PLAT = round(ZP_HILL - 1.2 * ZP_S)          # platform floor y
ZP_TOP = (430, round(ZP_PLAT - 1.9 * ZP_S))   # cable anchor on the tower
ZP_END = (2180, 880)           # cable anchor on the beach post


def cable_y(x, sag=70):
    u = (x - ZP_TOP[0]) / (ZP_END[0] - ZP_TOP[0])
    return ZP_TOP[1] + (ZP_END[1] - ZP_TOP[1]) * u + sag * math.sin(math.pi * u)


def rider_scale(x):
    """px/m for a rider at cable x (hill scale -> beach-post scale)."""
    u = max(0., min(1., (x - ZP_TOP[0]) / (ZP_END[0] - ZP_TOP[0])))
    return ZP_S + (S.P(1000, ZP_HZ) - ZP_S) * u


def pulley(c, x, y, s):
    """Trolley on the cable + T-bar handle hanging .55 m below (the rider's hands hold the bar)."""
    oval(c, x, y, .09 * s, .09 * s, "8a8a96", 2)
    box(c, x - .05 * s, y, .1 * s, .14 * s, "f2b733", 3, 2)
    line(c, ((x, y + .14 * s), (x, y + .5 * s)), "4a4a4a", 3)
    N.plank(c, x - .3 * s, y + .55 * s, x + .3 * s, y + .55 * s, .06 * s, "c0451a", 2)


def _zipline(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod = L.tod
    hz = ZP_HZ
    red = tod == "red"
    t_ = "red" if red else "day"
    p = lambda y: Pz(y, hz)
    if red:
        N.asky(sk, "red", hz, 33, sun=(1500, 200, 60), clouds=[(800, 300, 900, 280), (2000, 260, 900, 260)], raysn=6)
        N.volcano(f, 1150, hz + 20, 1200, 520, "red", 8)
    else:
        def far(c_, tt):
            N.asky(c_, tt, hz, 33, sun=(1650, 150, 55), clouds=[(1100, hz - 210, 800, 380), (2200, hz - 120, 600, 300)])
        far(sk, "day")
        L.sky_fn = far
    N.sea(f, hz, 980, t_, seed=21, x0=900)
    shore_pts = [(900, 900), (1300, 915), (1700, 930), (2100, 945), (2460, 960)]
    sand_below(f, [(-60, 980)] + shore_pts, t_, seed=22)
    # the hill (left): grassy slope with rocks, jungle on its back, bamboo tower platform at the top
    hill = [(-60, 1400), (-60, 600), (150, 565), (430, 558), (700, 590), (950, 690), (1150, 830), (1300, 960), (1420, 1400)]
    poly(c, hill, "5fb34a" if not red else "6a3a24", 3)
    poly(c, [(-60, 640), (150, 610), (430, 604), (700, 630), (950, 730), (1150, 870), (1280, 1000), (1300, 1400), (-60, 1400)],
         "4f9e40" if not red else "5a3020", 0, .8, out=False)
    for k, (bx, bg, bw) in enumerate(((120, 760, 1.4), (760, 720, 1.1), (300, 1060, 1.1), (980, 1000, .9), (640, 1250, 1.0))):
        N.bush(c, bx, bg, bw, S.P(max(bg, 760), 640), 90 + k, flowers=("ef4a5a",) if not red else None,
               cols=("3f9a45", "57b34d", "2f7f3e") if not red else ("4a3020", "5a3a26", "3a2418"))
    N.palm(c, 120, 610, 6, ZP_S, -.2, 95, cols=("3f9a45", "6cc457") if not red else ("3a2a1a", "4a3422"),
           trunk="9a7650" if not red else "4a2a1c")
    N.canopy(f, -60, 820, 640, 380, 18, ("2f7a3e", "3f9446", "4fae4a") if not red else ("1e1414", "2a1a18", "3a2018"),
             rim="ff7a3a" if red else None)
    for k, (rx, ry, rw) in enumerate(((820, 660, 120), (1040, 790, 90), (180, 700, 140), (1180, 920, 80), (600, 900, 160))):
        N.rock(c, rx, ry, rw, rw * .5, "9a9590" if not red else "4a2a22", 50 + k, 2.5, moss=not red)
    N.grass_tufts(c, -40, 1200, 640, 1300, 70, 9, "6fc050" if not red else "7a4a2a")
    s0 = ZP_S
    tx = ZP_TOP[0]
    for k in (-1, 1):                                           # tower legs from the hill top up to the roof
        N.bamboo(c, tx + k * 1.3 * s0, ZP_HILL + 4, tx + k * 1.3 * s0, ZP_PLAT - 2.3 * s0, .14 * s0, "c9b070", 2)
    for k in range(4):                                          # ladder up to the platform
        N.bamboo(c, tx + .5 * s0, ZP_HILL - k * .3 * s0, tx + 1.0 * s0, ZP_HILL - k * .3 * s0, .05 * s0, "d4bd6e", 1.2)
    box(c, tx - 1.5 * s0, ZP_PLAT - .02 * s0, 3.0 * s0, .16 * s0, "b98a5a", 3, 2)
    N.bamboo(c, tx - 1.4 * s0, ZP_TOP[1], tx + 1.4 * s0, ZP_TOP[1], .12 * s0, "b49a52", 2)       # cable beam
    oval(c, ZP_TOP[0], ZP_TOP[1], .1 * s0, .1 * s0, "8a8a96", 2)
    N.bamboo(c, tx - 1.4 * s0, ZP_PLAT - 1.0 * s0, tx - .2 * s0, ZP_PLAT - 1.0 * s0, .08 * s0, "d4bd6e", 1.5)
    N.thatch(c, [(tx - 1.7 * s0, ZP_PLAT - 2.3 * s0), (tx + 1.7 * s0, ZP_PLAT - 2.3 * s0), (tx, ZP_PLAT - 3.1 * s0)], "d8b36a", 3, 2)
    shadow(c, tx, ZP_HILL, 1.6 * s0)
    # beach post (right): two crossed bamboo poles with a stop buffer (tyre = life ring)
    ex, ey = ZP_END
    pg = 1000
    sp = p(pg)
    N.bamboo(c, ex - .3 * sp, pg, ex, ey - .1 * sp, .18 * sp, "c9b070", 2)
    N.bamboo(c, ex + .5 * sp, pg, ex, ey - .1 * sp, .18 * sp, "c9b070", 2)
    line(c, ((ex, ey), (ex + 1.6 * sp, pg)), "6b5038", 3)                    # guy rope
    N.life_ring(c, ex - .25 * sp, ey + .25 * sp, .25 * sp)
    shadow(c, ex, pg, .6 * sp)
    # the cable (sagging), drawn in mid so it is over the hill
    line(c, [(x, cable_y(x)) for x in range(ZP_TOP[0], ZP_END[0] + 1, 20)], "3a3a40", 3.5)
    N.bush(c, 2380, 1300, 1.6, p(1300), 62, flowers=("ef4a5a",) if not red else None,
           cols=("3f9a45", "57b34d", "2f7f3e") if not red else ("2a3a22", "34482a", "1e2a1a"))
    N.bush(c, 1500, 1120, 1.6, p(1120), 61, flowers=("ef4a5a",) if not red else None,
           cols=("3f9a45", "57b34d", "2f7f3e") if not red else ("2a3a22", "34482a", "1e2a1a"))
    pl = L.layer("rider", off=True)                             # pulley + handle (rider drawn by the cast)
    pulley(pl, 1300, cable_y(1300), p(1100))
    if red:
        b = L.layer("boat", off=True)
        big_boat(b, 2000, 1010, p(1010) * .9)


stage("zipline", native=True,
      marks=mkz(ZP_HZ, dict(beach=(1900, 1100), post_front=(2050, 1060),
                            front=(1700, 1250)),
                props=dict(cable_top=ZP_TOP, cable_end=ZP_END, horizon=(1800, ZP_HZ), boat=(2000, 1010)), boat_scale_note="boat layer px/m = P(1010, hz 640) * .9",
                water=dict(horizon=ZP_HZ, line=[(900, 900), (1300, 915), (1700, 930), (2100, 945), (2460, 960)]),
                cable=dict(p0=ZP_TOP, p1=ZP_END, sag=70, fn="is_sets_beach.cable_y(x)"),
                rider_note="layer 'rider' = pulley; rider scale = is_sets_beach.rider_scale(x) px/m; hands at cable_y(x) + .55 m*scale; feet hang free (AIR)",
                platform=dict(floor_y=ZP_PLAT, x0=round(430 - 1.4 * ZP_S), x1=round(430 + 1.4 * ZP_S), px_per_m=round(ZP_S, 1),
                              ben_h=round(1.71 * ZP_S), note="elevated: use px_per_m, NOT hs_at()"),
                horizon=ZP_HZ),
      walk=dict(floor=[rc(round(430 - 1.4 * ZP_S), round(430 + 1.4 * ZP_S), ZP_PLAT - 4, ZP_PLAT + 4),
                       [(1280, 1000), (1300, 960), (2460, 960), (2460, 1400), (1300, 1400)]],
                block=[("post", ZP_END[0] - 120, ZP_END[0] + 200, 980, 1004), ("bush", 2200, 2460, 1250, 1305)]))(_zipline)
S.MARKS["zipline"]["stand"]["platform"] = (430 - 40, ZP_PLAT)
S.MARKS["zipline"]["hs"]["platform"] = round(1.71 * ZP_S)
