"""island jungle sets: treehouse (giant tree, ladder, crab doorbell; crab layer OFF), treehouse_view:night (smoke spot),
jungle_path (day / :night), windmill (day / :dusk lit bulbs; blades + parrot layers OFF), radio (day / :dusk; cone layer ON),
kai (valley: day / :night / +dry / +flood; chair layer OFF), dam (day / :red+broken). Registered into is_sets.
Outdoor depth: yv = horizon line of the set (see MARKS yv). Elevated floors (treehouse platform) carry their own px_per_m."""
import math
import random

import is_sets as S
from is_sets import (F, W, H, PPM, CREAM, INK, box, rect, poly, oval, line, grad, halo, label, shadow, lt, dk, rc, stage)
import is_nature as N
from is_sets_beach import mkz, Pz, sand_below, coconuts, log_seat

NAMES = ["treehouse", "treehouse_view:night", "jungle_path", "jungle_path:night", "windmill", "windmill:dusk", "radio",
         "radio:dusk", "kai", "kai:night", "kai+dry", "kai+flood", "dam", "dam:red+broken", "treehouse+withcrab", "windmill:dusk+withblades+withparrot", "kai+withchair"]


def jungle_floor(c, y0, tod="day", seed=0):
    grad(c, -50, y0, W + 100, H - y0 + 20, "8fbf5a" if tod != "red" else "6a3a24", "6a9a44" if tod != "red" else "4a2818")
    rng = random.Random(seed)
    for _ in range(90):
        x, y = rng.uniform(0, W), rng.uniform(y0 + 10, H)
        d = .5 + (y - y0) / (H - y0)
        oval(c, x, y, 14 * d, 5 * d, rng.choice(("7aa84a", "5f8f3a", "9a8a50")), 1, .6, out=False)
    N.grass_tufts(c, -40, W + 40, y0 + 10, H, 80, seed + 1, "5aa84a")


def back_jungle(c, base, top, tod="day", seed=0, s=40, palms=4):
    cols = dict(day=("245e34", "2f7a3e", "3f9446"), night=("0f2030", "15303e", "1c3c4a"), dusk=("2a5040", "36644a", "467a50"),
                red=("1e1414", "2a1a18", "3a2018"))[tod]
    N.canopy(c, -60, W + 60, base, top, seed, cols, palms=palms, s=s)


def big_tree(c, x, g, s, seed=0, cols=("2f7a3e", "3f9446", "4fae4a")):
    """Giant jungle tree: buttress roots, 2.4 m trunk, branches into a canopy above the frame."""
    rng = random.Random(seed)
    tw = 2.4 * s
    shadow(c, x, g, 3 * s, .3)
    poly(c, [(x - tw / 2, g), (x - tw * .42, -60), (x + tw * .42, -60), (x + tw / 2, g)], "8a6446", 3)
    for k in range(6):                                          # bark lines
        bx = x - tw * .35 + k * tw * .14
        line(c, ((bx, g - 10), (bx + rng.uniform(-10, 10), 0)), "6e4e36", 2.5, .6)
    for k in (-1, 1):                                           # buttress roots
        for j in range(2):
            ln = (1.2 + j * .7) * s
            poly(c, [(x + k * tw * .3, g - (1.4 - j * .5) * s), (x + k * (tw / 2 + ln), g + 4), (x + k * tw * .35, g + 4)],
                 "7e5a3e" if j else "8a6446", 2.5)
    for a, ln in ((-2.4, 3.5), (-.7, 3.8), (-2.0, 2.4)):        # big branches
        bx, by = x, g - 5.5 * s if a > -1 else g - 6.2 * s
        ex, ey = bx + math.cos(a) * ln * s, by + math.sin(a) * ln * s
        N.plank(c, bx, by, ex, ey, .5 * s, "8a6446", 2.5)
    for k in range(14):                                         # canopy masses at the top (cropped)
        cx_ = x + rng.uniform(-6, 6) * s
        cy_ = rng.uniform(-80, 200)
        r = rng.uniform(1.2, 2.2) * s
        oval(c, cx_, cy_, r, r * .7, rng.choice(cols), 2.5)
        oval(c, cx_ - r * .3, cy_ - r * .3, r * .35, r * .2, lt(cols[1], .2), 1, .7, out=False)
    for k in range(5):
        N.vine(c, x + rng.uniform(-5, 5) * s, 120, 120 + rng.uniform(2, 4.5) * s, seed + k)


# ------------------------------------------------------------------ TREEHOUSE
TH_HZ = 600
TH_G = 900                       # tree base floor y
TH_S = S.P(TH_G, TH_HZ)          # px/m at the tree
TH_X = 1150
TH_PLAT = round(TH_G - 3.0 * TH_S)   # platform floor y (3 m up)
TH_PX0, TH_PX1 = round(TH_X - 3.4 * TH_S), round(TH_X + 3.4 * TH_S)
TH_LADDER = round(TH_X + 2.6 * TH_S)
TH_BELL = (round(TH_X - 2.7 * TH_S), TH_G)   # crab doorbell: string from the platform edge, crab at its foot


def _treehouse(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    hz = TH_HZ
    p = lambda y: Pz(y, hz)
    def far(c_, t_):
        N.asky(c_, t_, hz, 101, sun=(400, 120, 50), clouds=[(500, 330, 700, 300), (2100, 260, 600, 280)])
    far(sk, "day")
    L.sky_fn = far
    back_jungle(f, 760, 380, "day", 3, s=p(700), palms=5)
    jungle_floor(c, 740, seed=4)
    poly(c, [(1500, H + 10), (1700, 900), (1760, 800), (1800, 740), (1900, 740), (1950, 800), (2100, 900), (2400, H + 10)],
         "d9c08a", 0, .9, out=False)                            # sandy path out to the beach (right)
    s = TH_S
    big_tree(c, TH_X, TH_G, s, 7)
    # platform (planks) + hut on it
    box(c, TH_PX0, TH_PLAT, TH_PX1 - TH_PX0, .22 * s, "b98a5a", 3, 2.5)
    for k in range(12):
        line(c, ((TH_PX0 + k * (TH_PX1 - TH_PX0) / 12, TH_PLAT + 2), (TH_PX0 + k * (TH_PX1 - TH_PX0) / 12, TH_PLAT + .2 * s)),
             "8a6040", 1.5)
    for k in (-1, 1):                                           # diagonal braces into the trunk
        N.plank(c, TH_X + k * 3.0 * s, TH_PLAT + .2 * s, TH_X + k * 1.0 * s, TH_PLAT + 1.8 * s, .16 * s, "9a7048", 2)
    hx0, hx1 = TH_X - 2.2 * s, TH_X + 1.4 * s
    wt = TH_PLAT - 2.1 * s
    box(c, hx0, wt, hx1 - hx0, 2.1 * s, "d4bd6e", 2, 2.5)
    for k in range(int((hx1 - hx0) / (.16 * s))):
        x = hx0 + (k + .5) * .16 * s
        line(c, ((x, wt + 3), (x, TH_PLAT - 3)), "b49a52", 2, .8)
    box(c, TH_X - .1 * s, TH_PLAT - 1.95 * s, .85 * s, 1.95 * s, "3a2a1e", 4, 2.5)            # door opening 1.95 m
    box(c, hx0 + .4 * s, wt + .5 * s, .9 * s, .7 * s, "3a2a1e", 4, 2)                         # window
    N.bamboo(c, hx0 + .4 * s, wt + .85 * s, hx0 + 1.3 * s, wt + .85 * s, .06 * s, "c9b070", 1.5)
    N.thatch(c, [(hx0 - .6 * s, wt + .1 * s), (hx1 + .6 * s, wt + .1 * s), (TH_X - .4 * s, wt - 1.5 * s)], "d8b36a", 5, 2.5)
    for k in range(7):                                          # rail posts on the open part of the platform
        x = hx1 + .3 * s + k * .27 * s
        if x < TH_PX1 - 5:
            N.bamboo(c, x, TH_PLAT, x, TH_PLAT - 1.0 * s, .07 * s, "c9b070", 1.5)
    N.bamboo(c, hx1 + .2 * s, TH_PLAT - 1.0 * s, TH_PX1, TH_PLAT - 1.0 * s, .08 * s, "c9b070", 1.5)
    # ladder (ground -> platform edge)
    for k in (-1, 1):
        N.bamboo(c, TH_LADDER + k * .3 * s, TH_G + 4, TH_LADDER + k * .3 * s, TH_PLAT - .9 * s, .09 * s, "c9b070", 2)
    for k in range(10):
        y = TH_G - (k + .5) * (TH_G - TH_PLAT) / 10
        N.bamboo(c, TH_LADDER - .3 * s, y, TH_LADDER + .3 * s, y, .06 * s, "d4bd6e", 1.5)
    # crab doorbell: shell bell under the platform edge + string down to the ground
    bx, bg = TH_BELL
    line(c, ((bx, TH_PLAT + .2 * s), (bx, bg - .15 * s)), "e8dcc0", 2)
    oval(c, bx, TH_PLAT + .45 * s, .2 * s, .22 * s, "f7c9b4", 2)
    line(c, ((bx - .15 * s, TH_PLAT + .5 * s), (bx + .15 * s, TH_PLAT + .5 * s)), dk("f7c9b4", .3), 1.5)
    crab = L.layer("crab", off=True)
    crab_draw(crab, bx + .05 * s, bg, s)
    # ground props: ferns, flowers, coconuts, a fallen log, rocks
    for k, (fx, fg) in enumerate(((150, 1200), (520, 980), (1900, 1250), (2250, 1000), (820, 1300))):
        N.fern(c, fx, fg, p(fg) * 1.1, k)
    N.bush(c, 380, 1050, 1.8, p(1050), 21, flowers=("ef4a5a", "f2b733"))
    N.bush(c, 2150, 1150, 2.0, p(1150), 22, flowers=("f4a3b4",))
    coconuts(c, 1650, 1040, p(1040), 4, 3)
    N.log(c, 600, 1180, 1000, 1170, .15 * p(1175), "8a6446", 2)
    for k in range(4):
        N.leaf(n, -40, 260 + k * 90, 300 + k * 20, -math.pi * (.02 + k * .1), "2f7a3e", 2.5)
        N.leaf(n, W + 40, 1300 - k * 80, 260 + k * 30, -math.pi * (.9 - k * .1), "3f9446", 2.5)


def crab_draw(c, x, g, s, d=1, col="e0503a"):
    """Small red crab (layer; animated by the shot), body .25 m."""
    shadow(c, x, g, .18 * s, .25)
    for k in (-1, 1):
        for j in range(3):
            line(c, ((x + k * .06 * s, g - .06 * s), (x + k * (.14 + j * .03) * s, g - .02 * s + j * .01 * s)), dk(col, .2), 2)
        line(c, ((x + k * .08 * s, g - .1 * s), (x + k * .16 * s, g - .2 * s)), dk(col, .2), 2.5)
        oval(c, x + k * .17 * s, g - .23 * s, .05 * s, .04 * s, col, 1.5)
    oval(c, x, g - .09 * s, .12 * s, .07 * s, col, 2)
    for k in (-1, 1):
        oval(c, x + k * .035 * s, g - .17 * s, .015 * s, .015 * s, "1b1820", 1, out=False)


stage("treehouse",
      marks=mkz(TH_HZ, dict(left=(500, 1130), center=(900, 1120), ladder_foot=(TH_LADDER, TH_G + 10), bell=(TH_BELL[0] + 60, TH_G + 20),
                            right=(1800, 1150), path=(1850, 900), front=(1200, 1290)),
                props=dict(bell=(TH_BELL[0], round(TH_PLAT + .45 * TH_S)), crab=TH_BELL,
                           door=(round(TH_X + .32 * TH_S), TH_PLAT), string_top=(TH_BELL[0], round(TH_PLAT + .2 * TH_S))),
                platform=dict(floor_y=TH_PLAT, x0=round(TH_X + 1.5 * TH_S), x1=TH_PX1 - 10, px_per_m=round(TH_S, 1),
                              ben_h=round(1.71 * TH_S), door_x=round(TH_X + .32 * TH_S),
                              note="platform 3 m up at the tree's depth: use px_per_m, NOT hs_at()"),
                ladder=dict(x=TH_LADDER, bottom=TH_G, top=TH_PLAT, rungs=10), horizon=TH_HZ),
      walk=dict(floor=[[(-60, 760), (2460, 760), (2460, 1400), (-60, 1400)],
                       rc(round(TH_X + 1.5 * TH_S), TH_PX1 - 10, TH_PLAT - 4, TH_PLAT + 4)],
                block=[("trunk", round(TH_X - 2.6 * TH_S), round(TH_X + 2.6 * TH_S), TH_G - 30, TH_G + 10),
                       ("bush_l", 200, 560, 1010, 1055), ("bush_r", 1950, 2350, 1100, 1155), ("log", 590, 1010, 1150, 1190)]))(_treehouse)
S.MARKS["treehouse"]["stand"]["platform"] = (round(TH_X + 2.2 * TH_S), TH_PLAT)
S.MARKS["treehouse"]["hs"]["platform"] = round(1.71 * TH_S)


# ------------------------------------------------------------------ TREEHOUSE VIEW (night: over the island, smoke spot far)
TV_RAIL = 1080


def _treehouse_view(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    hz = 640
    N.asky(sk, "night", hz, 111, sun=(1900, 200, 46), clouds=[(500, 420, 600, 200), (1500, 500, 500, 160)])
    N.sea(f, hz, 760, "night", seed=31, sun_x=1900)
    N.volcano(f, 700, 760, 1100, 380, "night", 9)
    # moonlit jungle canopy rolling to the far side
    N.canopy(f, -60, W + 60, 900, 640, 12, ("0f2030", "15303e", "1c3c4a"), palms=8, s=22)
    N.canopy(f, -60, W + 60, 1100, 860, 13, ("0c1a28", "112634", "17303e"), palms=4, s=34)
    halo(f, 1720, 760, 40, 20, "ffb060", .5)                    # a tiny warm dot = Kai's fire (smoke per-frame above it)
    oval(f, 1720, 762, 5, 4, "ffcf86", 1, out=False)
    # treehouse platform floor + bamboo rail (foreground)
    grad(c, -50, TV_RAIL, W + 100, H - TV_RAIL + 20, "6a5a48", "4a3e32")
    for k in range(18):
        line(c, ((k * 150 - 50, TV_RAIL + 4), (k * 170 - 300, H)), "3a3028", 2, .7)
    for k in range(10):
        x = 60 + k * 260
        N.bamboo(c, x, TV_RAIL + 10, x, TV_RAIL - 250, 26, "8a7a5a", 2)
    N.bamboo(c, -60, TV_RAIL - 240, W + 60, TV_RAIL - 240, 30, "9a8a62", 2)
    N.bamboo(c, -60, TV_RAIL - 120, W + 60, TV_RAIL - 120, 22, "8a7a5a", 2)
    L.light("mid", -150, TV_RAIL + 150, 700, "ffcf86", .25)     # glow of the hut lamp behind the camera
    for k in range(4):
        N.leaf(n, W + 40, 200 + k * 90, 380 + k * 20, math.pi * (1.05 - k * .08), "13283a", 2.5)


stage("treehouse_view", tod="night", native=True,
      marks=S.mk(F, dict(rail_l=(700, 1240), rail_c=(1200, 1240), rail_r=(1700, 1240)),
                 props=dict(smoke=(1720, 755), kai_fire=(1720, 762), moon=(1900, 200), crater=(700, 380)),
                 tops=dict(rail=(-60, W + 60, TV_RAIL - 255)), rail_h_m=1.0, note="smoke line rises from props.smoke (per-frame)"),
      walk=dict(floor=[rc(-50, 2450, TV_RAIL + 20, 1400)], block=[]))(_treehouse_view)


# ------------------------------------------------------------------ JUNGLE PATH (day / night)
JP_HZ = 620


def _jungle_path(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    hz = JP_HZ
    p = lambda y: Pz(y, hz)
    def far(c_, t_):
        N.asky(c_, t_, hz, 121, sun=(1250, 300, 50) if t_ == "day" else (1250, 200, 40), clouds=[(1250, 560, 500, 200)])
    far(sk, "day")
    L.sky_fn = far
    back_jungle(f, 740, 120, "day", 21, s=p(720), palms=3)
    jungle_floor(c, 700, seed=22)
    path = [(860, H + 10), (1020, 1100), (1200, 950), (1180, 820), (1240, 730), (1290, 700), (1340, 730), (1320, 820),
            (1420, 950), (1560, 1100), (1700, H + 10)]
    poly(c, path, "cfb07a", 2)
    rng = random.Random(23)
    for k in range(30):
        x, y = rng.uniform(950, 1600), rng.uniform(760, 1340)
        if N_in(path, x, y):
            oval(c, x, y, 10 * p(y) / 200, 4 * p(y) / 200, "b8955e", 1, .7, out=False)
    # trees both sides (trunks with vines), big leaves, ferns, flowers, roots across the path edge
    for k, (tx, tg, tw) in enumerate(((330, 1000, 1.0), (760, 820, .7), (1700, 830, .7), (2120, 1010, 1.1), (1520, 740, .45),
                                      (1050, 740, .45))):
        s = p(tg)
        poly(c, [(tx - tw / 2 * s, tg), (tx - tw * .4 * s, -40), (tx + tw * .4 * s, -40), (tx + tw / 2 * s, tg)], "7a5a40", 2.5)
        line(c, ((tx - tw * .2 * s, tg - 5), (tx - tw * .15 * s, 0)), "5e4430", 2, .6)
        N.vine(c, tx + tw * .3 * s, 0, tg * .7, k)
        shadow(c, tx, tg, tw * s, .25)
    for k, (bx, bg, bw) in enumerate(((150, 1150, 2.2), (620, 900, 1.6), (1850, 900, 1.6), (2300, 1180, 2.4), (980, 780, .9),
                                      (1520, 790, .9))):
        N.bush(c, bx, bg, bw, p(bg), 30 + k, flowers=("ef4a5a", "f4a3b4") if k % 2 else None)
    for k, (fx, fg) in enumerate(((800, 1060), (1650, 1060), (480, 1300), (2000, 1320))):
        N.fern(c, fx, fg, p(fg), 40 + k)
    for k in range(5):
        N.leaf(n, -60, 1350 - k * 120, 420 + k * 30, -math.pi * (.15 + k * .07), ("2f7a3e", "3f9446")[k % 2], 3)
        N.leaf(n, W + 60, 1350 - k * 120, 420 + k * 30, -math.pi * (.85 - k * .07), ("3f9446", "2f7a3e")[k % 2], 3)
    if L.tod == "night":
        L.light("mid", 1290, 500, 400, "b8c8ff", .35)


def N_in(pts, x, y):
    from is_sets_beach import N_inside
    return N_inside(pts, x, y)


stage("jungle_path",
      marks=mkz(JP_HZ, dict(near=(1280, 1250), mid=(1250, 1000), far=(1290, 760), front=(1300, 1300)),
                path=[(860, 1350), (1020, 1100), (1200, 950), (1180, 820), (1240, 730), (1290, 700), (1340, 730), (1320, 820),
                      (1420, 950), (1560, 1100), (1700, 1350)], horizon=JP_HZ,
                note="walk along the path centre line: (1280,1300) -> (1250,1000) -> (1290,740), scale from hs_at()"),
      walk=dict(floor=[[(860, 1360), (1020, 1100), (1200, 950), (1180, 820), (1240, 730), (1290, 700), (1340, 730), (1320, 820),
                        (1420, 950), (1560, 1100), (1700, 1360)]], block=[]))(_jungle_path)


# ------------------------------------------------------------------ WINDMILL hill (blades + parrot layers OFF)
WM_HZ = 700
WM_G = 860
WM_X = 1250
WM_S = S.P(WM_G, WM_HZ)
WM_HUB = (WM_X, round(WM_G - 6.0 * WM_S))
WM_R = 2.5                       # blade radius, metres


def blades(c, hx, hy, s, ang=0.):
    """Rotor: 4 blades cut from blue ferry seat backs on the brass ferry propeller hub. Draw rotated by `ang`."""
    for k in range(4):
        a = ang + k * math.pi / 2
        c.save(); c.translate(hx, hy); c.rotate(a)
        N.plank(c, 0, 0, WM_R * s, 0, .1 * s, "8a8a96", 2)
        box(c, .7 * s, -.32 * s, (WM_R - .75) * s, .55 * s, "3f86c8", 8, 2.5)
        box(c, .85 * s, -.24 * s, (WM_R - 1.05) * s, .16 * s, lt("3f86c8", .25), 6, 1.5)
        for j in range(3):
            oval(c, (1.0 + j * .7) * s, .12 * s, .04 * s, .04 * s, "4a4a4a", 1, out=False)
        c.restore()
    for k in range(3):                                          # bronze propeller blades = the hub
        a = ang + k * math.tau / 3 + .3
        c.save(); c.translate(hx, hy); c.rotate(a)
        oval(c, .32 * s, 0, .3 * s, .13 * s, "c8963a", 2)
        c.restore()
    oval(c, hx, hy, .17 * s, .17 * s, "d9a84a", 2.5)
    oval(c, hx - .04 * s, hy - .04 * s, .06 * s, .06 * s, "ffe2a0", 1, out=False)


def parrot(c, x, y, s, d=1):
    """Parrot perched with its feet at (x, y). ~.4 m."""
    c.save(); c.translate(x, y); c.scale(d, 1)
    poly(c, [(-.04 * s, -.12 * s), (-.12 * s, .08 * s), (-.02 * s, .02 * s)], "2f6fd0", 1.5)            # tail
    oval(c, 0, -.2 * s, .08 * s, .13 * s, "e0402a", 2)
    oval(c, -.02 * s, -.17 * s, .05 * s, .09 * s, "f2b733", 1.5)                                       # wing
    oval(c, .02 * s, -.33 * s, .065 * s, .065 * s, "e0402a", 2)
    oval(c, .04 * s, -.34 * s, .03 * s, .03 * s, "ffffff", 1)
    oval(c, .045 * s, -.34 * s, .012 * s, .012 * s, "1b1820", 1, out=False)
    poly(c, [(.07 * s, -.34 * s), (.12 * s, -.3 * s), (.07 * s, -.28 * s)], "3a3a3a", 1)
    for k in (-1, 1):
        line(c, ((k * .02 * s, -.08 * s), (k * .02 * s, 0)), "6a6a6a", 2)
    c.restore()


def _windmill(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod = L.tod
    hz = WM_HZ
    p = lambda y: Pz(y, hz)
    def far(c_, t_):
        sun = (1900, 200, 55) if t_ == "day" else (2000, hz - 60, 75)
        N.asky(c_, t_, hz, 131, sun=sun, clouds=[(500, hz - 280, 800, 420), (1800, hz - 200, 700, 360), (1150, hz - 40, 500, 180)])
        N.sea(c_, hz, H, t_, seed=33, sun_x=None if t_ == "day" else sun[0])
    far(sk, "day")
    L.sky_fn = far
    # far island edge + the hill
    N.canopy(f, -60, 700, 800, 650, 41, palms=2, s=20)
    N.canopy(f, 1900, W + 60, 800, 660, 42, palms=2, s=20)
    hill = [(-60, H + 10), (-60, 800), (400, 790), (900, 780), (1500, 785), (2000, 795), (2460, 810), (2460, H + 10)]
    poly(c, hill, "6cbf52", 3)
    poly(c, [(-60, H + 10), (-60, 960), (500, 900), (1300, 880), (2100, 900), (2460, 950), (2460, H + 10)], "5aaa45", 0, .8, out=False)
    N.grass_tufts(c, -40, W + 40, 820, H, 120, 43, "4f9e40")
    for k, (fx, fy) in enumerate(((300, 1100), (700, 1250), (1900, 1180), (2200, 1050), (1050, 1300))):
        for j in range(5):
            N.hibiscus(c, fx + j * 22 - 40, fy - (j % 2) * 12, 9, ("f2b733", "ffffff", "f4a3b4")[k % 3])
    s = WM_S
    # tower: 4 bamboo legs tapering to the nacelle, cross braces, a ladder
    hx, hy = WM_HUB
    for k in (-1, 1):
        N.bamboo(c, WM_X + k * 1.6 * s, WM_G + 4, WM_X + k * .35 * s, hy + .6 * s, .16 * s, "c9b070", 2.5)
        N.bamboo(c, WM_X + k * .9 * s, WM_G - .2 * s + 4, WM_X + k * .2 * s, hy + .6 * s, .12 * s, "b49a52", 2)
    for j in range(4):
        y0 = WM_G - (j + .5) * 1.3 * s
        w0 = 1.6 - (j + .5) * 1.3 / 5.4 * 1.25
        N.bamboo(c, WM_X - w0 * s, y0, WM_X + w0 * s, y0 - .7 * s, .08 * s, "d4bd6e", 1.5)
        N.bamboo(c, WM_X - w0 * s, y0 - .7 * s, WM_X + w0 * s, y0, .08 * s, "d4bd6e", 1.5)
    shadow(c, WM_X, WM_G, 2.2 * s, .3)
    # nacelle = a blue ferry seat (seat + back) bolted on a platform, tail vane of a ferry sign behind
    box(c, hx - .9 * s, hy + .35 * s, 1.8 * s, .25 * s, "b98a5a", 3, 2)
    box(c, hx - .6 * s, hy - .05 * s, 1.2 * s, .42 * s, "3f86c8", 8, 2.5)
    box(c, hx + .3 * s, hy - .75 * s, .35 * s, .9 * s, "3f86c8", 8, 2.5)
    N.plank(c, hx + .5 * s, hy - .2 * s, hx + 2.2 * s, hy - .3 * s, .08 * s, "8a8a96", 2)
    poly(c, [(hx + 1.8 * s, hy - .9 * s), (hx + 2.8 * s, hy - .8 * s), (hx + 2.8 * s, hy + .2 * s), (hx + 1.8 * s, hy + .1 * s)],
         "f2efe6", 2.5)
    label(c, "EXIT", hx + 2.3 * s, hy - .25 * s, .28 * s, "2f9a4a")
    box(c, WM_X - .5 * s, WM_G - .7 * s, 1.0 * s, .7 * s, "5a6268", 4, 2.5)      # battery box at the foot
    label(c, "+  -", WM_X, WM_G - .3 * s, .25 * s, "f2b733")
    # bulb strings from the tower to two bamboo posts
    lit = tod in ("dusk", "night")
    posts = [(300, 1080), (2150, 1060)]
    for px, pg in posts:
        sp = p(pg)
        N.bamboo(c, px, pg, px, pg - 2.6 * sp, .1 * sp, "c9b070", 2)
        shadow(c, px, pg, .4 * sp)
    N.string_bulbs(c, WM_X - .3 * s, WM_G - 3.2 * s, posts[0][0], posts[0][1] - 2.6 * p(posts[0][1]), 70, 9, lit, L=L if lit else None)
    N.string_bulbs(c, WM_X + .3 * s, WM_G - 3.2 * s, posts[1][0], posts[1][1] - 2.6 * p(posts[1][1]), 70, 9, lit, L=L if lit else None)
    if lit:
        L.light("mid", WM_X, WM_G - .4 * s, 160, "ffd36b", .5)
    for k, (bx, bg, bw) in enumerate(((620, 940, 1.4), (1850, 920, 1.3), (180, 1230, 1.8), (2250, 1250, 1.8))):
        N.bush(c, bx, bg, bw, p(bg), 140 + k, flowers=("ef4a5a", "f2b733")[k % 2:k % 2 + 1])
    coconuts(c, 1560, 900, p(900), 5, 7)
    N.rock(c, 900, 1000, 150, 60, "a8a29a", 141, 2.5, moss=True)
    bl = L.layer("blades", off=True)
    blades(bl, hx, hy, s, .3)
    pr = L.layer("parrot", off=True)
    parrot(pr, 1880, round(1060 - 2.6 * p(1060) + 80), p(1060) * 1.3, -1)
    for k in range(4):
        N.leaf(n, -60, 1350 - k * 80, 360 + k * 20, -math.pi * (.2 + k * .06), "3f9446", 2.5)


stage("windmill",
      marks=mkz(WM_HZ, dict(left=(600, 1130), center=(1000, 1110), tower_front=(WM_X + 420, 1100), right=(1800, 1140),
                            front=(1200, 1280)),
                props=dict(hub=WM_HUB, battery=(WM_X, round(WM_G - .7 * WM_S)), parrot=(1880, round(1060 - 2.6 * S.P(1060, WM_HZ) + 80)),
                           post_l=(300, round(1080 - 2.6 * S.P(1080, WM_HZ))), post_r=(2150, round(1060 - 2.6 * S.P(1060, WM_HZ)))),
                blades=dict(hub=WM_HUB, radius_px=round(WM_R * WM_S), px_per_m=round(WM_S, 1), fn="is_sets_jungle.blades(c, hx, hy, s, ang)"),
                water=dict(horizon=WM_HZ), horizon=WM_HZ,
                note="parrot perch = a bulb on the right string near props.parrot (feet there)"),
      walk=dict(floor=[[(-60, 800), (400, 790), (900, 780), (1500, 785), (2000, 795), (2460, 810), (2460, 1400), (-60, 1400)]],
                block=[("tower", round(WM_X - 1.7 * WM_S), round(WM_X + 1.7 * WM_S), WM_G - 30, WM_G + 6),
                       ("post_l", 280, 320, 1070, 1086), ("post_r", 2130, 2170, 1050, 1066), ("bush_a", 480, 760, 900, 945), ("bush_b", 1720, 1980, 885, 925), ("bush_c", -60, 380, 1180, 1235), ("bush_d", 2050, 2460, 1200, 1255), ("rock", 820, 980, 980, 1004), ("coconuts", 1480, 1640, 880, 905)]))(_windmill)


# ------------------------------------------------------------------ RADIO (hill top over the beach; cone layer ON)
RD_HZ = 560
RD_PALM = (640, 770)
RD_ENGINE = (1250, 1060)
RD_TABLE = (1700, 1080)


def _radio(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod = L.tod
    hz = RD_HZ
    p = lambda y: Pz(y, hz)
    def far(c_, t_):
        sun = (2000, 170, 50) if t_ == "day" else (2100, hz - 40, 70)
        N.asky(c_, t_, hz, 141, sun=sun, clouds=[(800, hz - 230, 700, 380), (1700, hz - 80, 600, 260)])
        N.sea(c_, hz, H, t_, seed=35, sun_x=None if t_ == "day" else sun[0])
    far(sk, "day")
    L.sky_fn = far
    # the beach far below on the right: Ben City (small), the cinema sail glowing at dusk
    sand_pts = [(1300, 760), (1700, 720), (2100, 700), (2460, 690)]
    poly(f, sand_pts + [(2460, 900), (1300, 900)], "f3d79a", 0, out=False)
    for k in range(7):
        bx, by = 1650 + k * 110, 740 - k * 5
        box(f, bx, by - 30, 50, 30, "d4bd6e", 2, 1.2)
        poly(f, [(bx - 8, by - 28), (bx + 25, by - 52), (bx + 58, by - 28)], "d8b36a", 1.2)
    box(f, 2280, 650, 110, 70, "fff4dc", 2, 1.5)                # cinema sail
    line(f, [(2270, 720), (2270, 640)], "8a6a4a", 3)
    if tod != "day":
        L.light("far", 2335, 685, 160, "ffe6a8", .9)
        for k in range(7):
            L.light("far", 1675 + k * 110, 725, 40, "ffcf86", .6)
    # the hill top (left/near): grass, rocks
    hill = [(-60, 800), (600, 760), (1100, 780), (1500, 900), (1800, 1000), (2460, 1080), (2460, H + 10), (-60, H + 10)]
    poly(c, hill, "6cbf52", 3)
    N.grass_tufts(c, -40, W + 40, 800, H, 100, 51, "4f9e40")
    for k, (rx, rg, rw) in enumerate(((300, 900, 160), (2000, 1200, 200), (1050, 1250, 120))):
        N.rock(c, rx, rg, rw, rw * .45, "9a9590", 60 + k, 2.5, moss=True)
    # the tallest palm with the aerial wire up its trunk to a bamboo mast at the crown
    px, pg = RD_PALM
    sp = p(pg)
    tx, ty = N.palm(c, px, pg, 8, sp, .12, 71, lw=3)
    N.bamboo(c, tx, ty + 20, tx + 10, ty - 1.8 * sp, .07 * sp, "c9b070", 1.5)
    line(c, ((tx - .4 * sp, ty - 1.4 * sp), (tx + .45 * sp, ty - 1.5 * sp)), "c87a3a", 3)
    pts = [(px + (tx - px) * u + 14 * math.sin(u * 30), pg + (ty - pg) * u) for u in (k / 40 for k in range(41))]
    line(c, pts, "d08a3a", 3)                                   # copper wire spiralling up the trunk
    line(c, ((px + 10, pg - 6), (RD_ENGINE[0] - 1.0 * p(RD_ENGINE[1]), RD_ENGINE[1] - .6 * p(RD_ENGINE[1]))), "d08a3a", 3)
    # the ferry engine block: grey block with cylinders, pipes, a crank
    ex, eg = RD_ENGINE
    se = p(eg)
    shadow(c, ex, eg, 1.4 * se, .3)
    box(c, ex - 1.1 * se, eg - .9 * se, 2.2 * se, .9 * se, "7f8a90", 8, 3)
    for k in range(4):
        box(c, ex - .9 * se + k * .48 * se, eg - 1.25 * se, .36 * se, .4 * se, "9aa6ae", 6, 2.5)
        oval(c, ex - .72 * se + k * .48 * se, eg - 1.25 * se, .18 * se, .05 * se, "b8c2c8", 1.5)
    line(c, ((ex + 1.0 * se, eg - .6 * se), (ex + 1.4 * se, eg - .6 * se), (ex + 1.4 * se, eg - .2 * se)), "5a6268", 8)
    oval(c, ex - 1.1 * se, eg - .45 * se, .22 * se, .22 * se, "5a6268", 2.5)
    label(c, "L", ex, eg - .35 * se, .3 * se, "c0451a")
    # the bamboo table with the coconut radio (coconut full of copper wire, a dial) + wires to the engine
    tx_, tg = RD_TABLE
    st = p(tg)
    for k in (-1, 1):
        N.bamboo(c, tx_ + k * .55 * st, tg, tx_ + k * .55 * st, tg - .75 * st, .07 * st, "c9b070", 2)
    box(c, tx_ - .7 * st, tg - .8 * st, 1.4 * st, .1 * st, "b98a5a", 3, 2)
    cx_, cy_ = tx_ - .2 * st, tg - .8 * st - .17 * st
    oval(c, cx_, cy_, .2 * st, .18 * st, "7a5a3a", 2.5)
    oval(c, cx_, cy_ - .1 * st, .14 * st, .05 * st, "4a3020", 1.5)
    for k in range(5):
        c.new_path(); c.arc(cx_, cy_ - .1 * st, .02 * st + k * .02 * st, math.pi, math.tau)
        c.set_source_rgb(*S.I.C("d08a3a")); c.set_line_width(2); c.stroke()
    oval(c, cx_ + .08 * st, cy_ + .05 * st, .05 * st, .05 * st, "f2efe6", 1.5)
    line(c, ((cx_ - .2 * st, cy_), (ex + 1.1 * se, eg - .5 * se)), "c0451a", 2.5)
    cone = L.layer("cone")                                      # traffic-cone loudspeaker lying on the table (ON; +nocone)
    ccx, ccy = tx_ + .35 * st, tg - .8 * st
    poly(cone, [(ccx - .25 * st, ccy - .03 * st), (ccx + .3 * st, ccy - .12 * st), (ccx + .3 * st, ccy - .0 * st),
                (ccx - .25 * st, ccy - .0 * st)], "f08a2c", 2)
    poly(cone, [(ccx - .25 * st, ccy - .03 * st), (ccx - .25 * st, ccy - .0 * st), (ccx - .38 * st, ccy + .0 * st),
                (ccx - .38 * st, ccy - .3 * st), (ccx - .25 * st, ccy - .03 * st)], "f08a2c", 2)
    line(cone, ((ccx - .05 * st, ccy - .07 * st), (ccx + .1 * st, ccy - .1 * st)), "ffffff", 4)
    N.bush(c, 2300, 1200, 2.0, p(1200), 72, flowers=("ef4a5a",))
    for k in range(4):
        N.leaf(n, -60, 1350 - k * 90, 380 + k * 20, -math.pi * (.15 + k * .07), "3f9446", 2.5)


stage("radio",
      marks=mkz(RD_HZ, dict(table_front=(RD_TABLE[0] - 260, 1130), engine_side=(RD_ENGINE[0] - 380, 1110), palm_foot=(RD_PALM[0] + 200, 1050),
                            lookout=(1500, 1000), front=(1200, 1280)),
                tops=dict(table=(round(RD_TABLE[0] - .7 * S.P(RD_TABLE[1], RD_HZ)), round(RD_TABLE[0] + .7 * S.P(RD_TABLE[1], RD_HZ)),
                                 round(RD_TABLE[1] - .8 * S.P(RD_TABLE[1], RD_HZ))),
                          engine=(round(RD_ENGINE[0] - 1.1 * S.P(RD_ENGINE[1], RD_HZ)), round(RD_ENGINE[0] + 1.1 * S.P(RD_ENGINE[1], RD_HZ)),
                                  round(RD_ENGINE[1] - 1.25 * S.P(RD_ENGINE[1], RD_HZ)))),
                props=dict(coconut=(round(RD_TABLE[0] - .2 * S.P(RD_TABLE[1], RD_HZ)), round(RD_TABLE[1] - .97 * S.P(RD_TABLE[1], RD_HZ))),
                           cone=(round(RD_TABLE[0] + .35 * S.P(RD_TABLE[1], RD_HZ)), round(RD_TABLE[1] - .8 * S.P(RD_TABLE[1], RD_HZ))),
                           aerial_top=RD_PALM, cinema=(2335, 685), bencity=(2000, 730)),
                water=dict(horizon=RD_HZ), horizon=RD_HZ),
      walk=dict(floor=[[(-60, 800), (600, 760), (1100, 780), (1500, 900), (1800, 1000), (2460, 1080), (2460, 1400), (-60, 1400)]],
                block=[("engine", round(RD_ENGINE[0] - 1.2 * S.P(RD_ENGINE[1], RD_HZ)), round(RD_ENGINE[0] + 1.5 * S.P(RD_ENGINE[1], RD_HZ)),
                        RD_ENGINE[1] - 40, RD_ENGINE[1] + 6),
                       ("table", round(RD_TABLE[0] - .7 * S.P(RD_TABLE[1], RD_HZ)), round(RD_TABLE[0] + .7 * S.P(RD_TABLE[1], RD_HZ)),
                        RD_TABLE[1] - 30, RD_TABLE[1] + 6), ("palm", RD_PALM[0] - 60, RD_PALM[0] + 60, RD_PALM[1] - 20, RD_PALM[1] + 6)]))(_radio)
S.MARKS["radio"]["props"]["aerial_top"] = (round(RD_PALM[0] + .12 * 8 * S.P(RD_PALM[1], RD_HZ)),
                                          round(RD_PALM[1] - 8 * S.P(RD_PALM[1], RD_HZ)))


# ------------------------------------------------------------------ KAI'S VALLEY (day / night / +dry / +flood)
KV_HZ = 560
KV_HUT = (520, 930)
KV_CHAIR = (900, 1090)
KV_RIVER_L = [(1500, 700), (1560, 800), (1640, 920), (1760, 1060), (1900, 1200), (2050, H + 20)]
KV_RIVER_R = [(1580, 700), (1680, 800), (1820, 920), (2000, 1060), (2200, 1200), (2400, H + 20)]


def river_poly(widen=0.):
    l = [(x - widen * (y - 700) * .3, y) for x, y in KV_RIVER_L]
    r = [(x + widen * (y - 700) * .4, y) for x, y in KV_RIVER_R]
    return l + list(reversed(r))


def tomato_plant(c, x, g, s, dead=False, seed=0):
    rng = random.Random(seed)
    N.bamboo(c, x, g, x, g - 1.2 * s, .04 * s, "b49a52", 1.2)
    leafc = "4f9e40" if not dead else "a08a50"
    for k in range(6):
        y = g - (.2 + k * .16) * s
        for sd in (-1, 1):
            a = -math.pi / 2 + sd * (1.0 if not dead else 1.9) + rng.uniform(-.2, .2)
            N.leaf(c, x, y, .25 * s, a, leafc, 1.2)
    for k in range(4 if not dead else 1):
        oval(c, x + rng.uniform(-.15, .15) * s, g - rng.uniform(.3, .9) * s, .06 * s, .06 * s,
             "e0402a" if not dead else "8a5a3a", 1.5)


def _kai(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod, var = L.tod, o.get("variant")
    hz = KV_HZ
    p = lambda y: Pz(y, hz)
    def far(c_, t_):
        N.asky(c_, t_, hz, 151, sun=(1900, 160, 50) if t_ == "day" else (1900, 180, 40),
               clouds=[(500, hz - 250, 760, 380), (1500, hz - 120, 600, 300)])
    far(sk, "day")
    L.sky_fn = far
    rect(f, -60, hz, W + 120, H - hz + 20, "6aa84a")
    # valley walls: green hills both sides, a waterfall cleft at the back (river source)
    poly(f, [(-60, 760), (-60, 380), (300, 330), (700, 420), (1100, 560), (1400, 640), (1540, 700), (1540, 780)], "4f9e48", 2.5)
    poly(f, [(2460, 760), (2460, 300), (2100, 340), (1800, 520), (1640, 660), (1580, 700), (1580, 780)], "5aa850", 2.5)
    N.canopy(f, -60, 1200, 560, 360, 61, palms=3, s=24)
    N.canopy(f, 1700, W + 60, 600, 360, 62, palms=3, s=24)
    dry, flood = var in ("dry", "dryflood"), var in ("flood", "dryflood")
    ground_t, ground_b = ("a8cf6a", "7fb455") if not dry else ("c8b07a", "a8905a")
    grad(c, -50, 700, W + 100, H - 680, ground_t, ground_b)
    N.grass_tufts(c, -40, W + 40, 720, H, 90, 63, "6aa84a" if not dry else "a8905a")
    # the river (bed always; water baked only on the normal variant: calm, no waves)
    rp = river_poly(.35 if flood else 0.)
    poly(c, rp, "8a7a5a" if not flood else "6a5a44", 2.5)
    rng = random.Random(64)
    for k in range(40):
        y = rng.uniform(720, 1340)
        u = (y - 700) / 650
        x = 1540 + u * 500 + rng.uniform(-40, 40) * (1 + u)
        N.rock(c, x, y, (14 + 30 * u) * rng.uniform(.7, 1.2), (8 + 14 * u), "9a9590" if not dry else "b0a898", k, 1.2)
    if not dry and not flood:
        wt = [(x + 10, y) for x, y in KV_RIVER_L]
        wb = [(x - 10, y) for x, y in KV_RIVER_R]
        poly(c, wt + list(reversed(wb)), "5fc8e0", 0, .92, out=False)
        for k in range(26):
            y = 720 + k * 24
            u = (y - 700) / 650
            x = 1580 + u * 520 + rng.uniform(-30, 30)
            line(c, ((x - 20 * (1 + u), y), (x + 20 * (1 + u), y)), "c8f0ff", 2 + 2 * u, .7)
    if dry:                                                     # cracked bed
        for k in range(30):
            y = rng.uniform(740, 1330)
            u = (y - 700) / 650
            x = 1600 + u * 520 + rng.uniform(-60, 60) * (1 + u)
            line(c, ((x, y), (x + rng.uniform(-30, 30), y + rng.uniform(5, 20)), (x + rng.uniform(-40, 40), y + 25)), "6a5a40", 1.5, .8)
    if flood:                                                   # banks torn wet; flood water is per-frame
        poly(c, rp, "5a4a3a", 0, .35, out=False)
    for k in range(10):                                         # bank reeds / ferns
        y = 760 + k * 60
        u = (y - 700) / 650
        N.fern(c, 1480 + u * 380 - 40, y, p(y) * .5, 70 + k, "4aa64a" if not dry else "9a8a50")
    # the hut: bamboo walls, thatched roof, door opening 2 m, a bench, drying rack
    hx, hg = KV_HUT
    s = p(hg)
    shadow(c, hx, hg, 2.6 * s, .3)
    box(c, hx - 2.0 * s, hg - 2.3 * s, 4.0 * s, 2.3 * s, "d4bd6e", 2, 2.5)
    for k in range(25):
        x = hx - 2.0 * s + (k + .5) * 4.0 * s / 25
        line(c, ((x, hg - 2.3 * s + 3), (x, hg - 3)), "b49a52", 1.5, .8)
    box(c, hx - .2 * s, hg - 2.0 * s, .9 * s, 2.0 * s, "3a2a1e", 4, 2.5)
    box(c, hx - 1.6 * s, hg - 1.7 * s, .9 * s, .7 * s, "3a2a1e", 4, 2)
    N.thatch(c, [(hx - 2.6 * s, hg - 2.2 * s), (hx + 2.6 * s, hg - 2.2 * s), (hx + 1.6 * s, hg - 3.6 * s), (hx - 1.6 * s, hg - 3.6 * s)],
             "d8b36a" if not dry else "c8a060", 7, 2.5)
    for k in range(3):                                          # carved day-marks on the door post? -> lines on the wall
        line(c, ((hx + .9 * s + k * 8, hg - 1.6 * s), (hx + .9 * s + k * 8, hg - 1.2 * s)), "6a4a30", 2)
    N.plank(c, hx + 2.2 * s, hg, hx + 2.3 * s, hg - 1.6 * s, .08 * s, "8a6040", 2)            # drying rack
    N.plank(c, hx + 3.6 * s, hg, hx + 3.5 * s, hg - 1.6 * s, .08 * s, "8a6040", 2)
    N.bamboo(c, hx + 2.1 * s, hg - 1.5 * s, hx + 3.7 * s, hg - 1.5 * s, .06 * s, "c9b070", 1.5)
    for k in range(4):
        oval(c, hx + 2.4 * s + k * .35 * s, hg - 1.35 * s, .08 * s, .14 * s, "c8a050", 1.5)
    # tomato garden: 3 rows of staked plants between the hut and the river
    for r_, gy in enumerate((960, 1040, 1130)):
        for k in range(6):
            gx = 1000 + k * 95 + r_ * 25
            tomato_plant(c, gx, gy, p(gy), dead=dry, seed=r_ * 10 + k)
        poly(c, [(980 + r_ * 25, gy + 6), (1560 + r_ * 25, gy + 6), (1560 + r_ * 25, gy - 4), (980 + r_ * 25, gy - 4)],
             "7a5a3a" if not dry else "a08860", 0, .6, out=False)
    N.crate(c, 830, 960, .5, .35, p(960), "a98a5a")             # basket-crate of tomatoes
    if not dry:
        for k in range(5):
            oval(c, 810 + k * 12, 960 - .36 * p(960), 7, 7, "e0402a", 1)
    # stump (spare seat) + water pots
    st = p(1180)
    shadow(c, 420, 1180, .4 * st)
    box(c, 420 - .3 * st, 1180 - .45 * st, .6 * st, .45 * st, "9a7048", 6, 2.5)
    oval(c, 420, 1180 - .45 * st, .3 * st, .09 * st, "d9b87a", 2)
    for k in range(2):
        oval(c, 160 + k * 90, 1080, .2 * p(1080), .25 * p(1080), "c8714f", 2.5)
    ch = L.layer("chair", off=True)                             # Kai's carved chair (moves in c07: he bails with it)
    carved_chair(ch, KV_CHAIR[0], KV_CHAIR[1], p(KV_CHAIR[1]))
    for k in range(4):
        N.leaf(n, -60, 1350 - k * 90, 380 + k * 25, -math.pi * (.12 + k * .07), "3f9446" if not dry else "a8905a", 2.5)
    if L.tod == "night":
        L.light("mid", hx - 1.15 * s, hg - 1.35 * s, 140, "ffcf86", .8)


def carved_chair(c, x, g, s, d=1, ticks=True):
    """Kai's carved wooden chair, front-3/4 view; seat .45 m, back 1.1 m with tally scratches."""
    col = "a8703e"
    shadow(c, x, g, .45 * s, .3)
    for k in (-1, 1):
        N.plank(c, x + k * .24 * s, g, x + k * .24 * s, g - .45 * s, .06 * s, dk(col, .1), 2)
    for k in (-1, 1):
        N.plank(c, x + k * .22 * s, g - .45 * s, x + k * .24 * s, g - 1.15 * s, .07 * s, col, 2)
    box(c, x - .22 * s, g - 1.12 * s, .44 * s, .55 * s, lt(col, .08), 6, 2.5)
    c.new_path(); c.arc(x, g - 1.1 * s, .22 * s, math.pi, math.tau)
    S.fin(c, col, 2.5)
    oval(c, x, g - 1.12 * s, .07 * s, .05 * s, "e0402a", 1.5)                                 # carved sun/tomato
    if ticks:
        for k in range(18):
            line(c, ((x - .18 * s + k * .021 * s, g - .95 * s), (x - .18 * s + k * .021 * s, g - .65 * s)), dk(col, .35), 1.2, .8)
    box(c, x - .3 * s, g - .5 * s, .6 * s, .08 * s, col, 4, 2.5)
    for k in (-1, 1):                                           # arms
        N.plank(c, x + k * .27 * s, g - .75 * s, x + k * .3 * s, g - .5 * s, .05 * s, col, 2)
        box(c, x + k * .3 * s - .05 * s, g - .78 * s, .1 * s, .05 * s, col, 2, 2)


stage("kai",
      marks=mkz(KV_HZ, dict(door=(KV_HUT[0] + 40, KV_HUT[1] + 15), chair_side=(KV_CHAIR[0] - 220, 1110), garden=(1200, 1180),
                            river_bank=(1550, 1220), left=(300, 1150), front=(1100, 1290)),
                seats=dict(chair=(KV_CHAIR[0], round(KV_CHAIR[1] - .45 * S.P(KV_CHAIR[1], KV_HZ))),
                           stump=(420, round(1180 - .45 * S.P(1180, KV_HZ)))),
                seat_floors=dict(chair=KV_CHAIR[1], stump=1180), seat_h=dict(chair=.45, stump=.45),
                props=dict(tomato_basket=(830, round(960 - .36 * S.P(960, KV_HZ))), dry_tomato=(1100, 1120), river_head=(1540, 700),
                           hut_window=(round(KV_HUT[0] - 1.15 * S.P(KV_HUT[1], KV_HZ)), round(KV_HUT[1] - 1.35 * S.P(KV_HUT[1], KV_HZ)))),
                water=dict(river=river_poly(0.), flood=river_poly(.35), note="+flood: water per-frame inside water.flood"),
                horizon=KV_HZ),
      walk=dict(floor=[[(-60, 760), (1500, 760), (1500, 700), (1540, 780), (1640, 920), (1760, 1060), (1900, 1200), (2050, 1400),
                        (-60, 1400)], [(1700, 780), (2460, 760), (2460, 1400), (2400, 1400), (2200, 1200), (2000, 1060), (1820, 920)]],
                block=[("hut", round(KV_HUT[0] - 2.1 * S.P(KV_HUT[1], KV_HZ)), round(KV_HUT[0] + 2.1 * S.P(KV_HUT[1], KV_HZ)),
                        KV_HUT[1] - 40, KV_HUT[1] + 6),
                       ("garden", 980, 1620, 950, 1140), ("basket", 760, 900, 940, 965), ("stump", 360, 480, 1165, 1185),
                       ("pots", 100, 300, 1060, 1085)]))(_kai)


# ------------------------------------------------------------------ DAM (river valley: logs + stones, lake behind)
DM_HZ = 520
DM_Y = 860                      # dam crest base line (downstream foot)


def _dam(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    tod, var = L.tod, o.get("variant")
    hz = DM_HZ
    red = tod == "red"
    broken = var == "broken"
    p = lambda y: Pz(y, hz)
    t_ = "red" if red else "day"
    if red:
        N.asky(sk, "red", hz, 161, sun=(600, 160, 60), clouds=[(500, 260, 800, 260), (1800, 220, 900, 260)], raysn=6)
        N.volcano(f, 700, hz + 20, 1000, 420, "red", 11)
    else:
        def far(c_, tt):
            N.asky(c_, tt, hz, 161, sun=(1900, 150, 50), clouds=[(600, hz - 220, 700, 360), (1800, hz - 100, 600, 280)])
        far(sk, "day")
        L.sky_fn = far
        N.volcano(f, 700, hz + 20, 1000, 420, "day", 11)
    gcols = ("4f9e48", "5aa850") if not red else ("4a2a1c", "5a3422")
    rect(f, -60, hz + 20, W + 120, H - hz, "6aa84a" if not red else "5a3020")
    poly(f, [(-60, 800), (-60, 520), (500, 560), (900, 640), (1000, 700), (1000, 800)], gcols[0], 2.5)
    poly(f, [(2460, 800), (2460, 500), (1900, 540), (1500, 640), (1400, 700), (1400, 800)], gcols[1], 2.5)
    N.canopy(f, -60, 900, 640, 480, 81, ("2f7a3e", "3f9446", "4fae4a") if not red else ("1e1414", "2a1a18", "3a2018"),
             palms=2, s=20, rim="ff7a3a" if red else None)
    N.canopy(f, 1500, W + 60, 640, 470, 82, ("2f7a3e", "3f9446", "4fae4a") if not red else ("1e1414", "2a1a18", "3a2018"),
             palms=2, s=20, rim="ff7a3a" if red else None)
    # the lake behind the dam (calm; static glints only on the intact day dam)
    lake = [(900, 650), (1500, 650), (1700, 760), (1720, 840), (680, 840), (700, 760)]
    if not broken:
        poly(f, lake, "4aaed8", 2)
        for k in range(14):
            y = 680 + k * 11
            line(f, ((900 + (k * 53) % 500, y), (960 + (k * 53) % 500, y)), "c8f0ff", 2, .7)
    else:
        poly(f, lake, "6a5040", 2)                              # drained, muddy bed (rushing water per-frame)
    # valley floor downstream + the riverbed through it
    grad(c, -50, 840, W + 100, H - 820, "8fbf5a" if not red else "7a4428", "6a9a44" if not red else "5a3020")
    bed = [(1080, 860), (1340, 860), (1520, 1000), (1700, H + 20), (900, H + 20), (1000, 1000)]
    poly(c, bed, "8a7a5a" if not red else "5a3a28", 2.5)
    if not broken and not red:
        poly(c, [(1180, 860), (1240, 860), (1300, 1000), (1340, H + 20), (1200, H + 20), (1170, 1000)], "6fc8e0", 0, .6, out=False)
    N.grass_tufts(c, -40, W + 40, 860, H, 80, 83, "6aa84a" if not red else "7a4a2a")
    # the dam: stacked logs + stones across the gap, 2.2 m high at the crest
    s = p(DM_Y)
    x0, x1 = 640, 1760
    for row in range(4):
        y = DM_Y - row * .5 * s
        k = 0
        x = x0 + row * 40
        while x < x1 - row * 40:
            ln = random.Random(row * 40 + k).uniform(1.4, 2.4) * s
            if broken and 1060 < x + ln / 2 < 1360:
                x += ln
                k += 1
                continue
            N.log(c, x, y - .25 * s, min(x + ln, x1 - row * 40), y - .25 * s, .25 * s, ("9a7048", "8a6040", "a87a50")[k % 3], 2)
            x += ln
            k += 1
    for k in range(18):                                         # stones packed at the foot
        x = x0 + k * (x1 - x0) / 18
        if broken and 1060 < x < 1360:
            continue
        N.rock(c, x, DM_Y + 10 + (k % 3) * 6, .7 * s, .4 * s, ("9a9590", "8a8580", "a8a29a")[k % 3] if not red else "4a2a22", k, 2)
    if broken:                                                  # logs thrown downstream, charred ends
        for k, (lx, ly, a) in enumerate(((1000, 1100, .3), (1400, 1180, -.4), (1250, 1280, .1), (900, 1250, -.2))):
            N.log(c, lx, ly, lx + math.cos(a) * 1.8 * p(ly), ly + math.sin(a) * .5 * p(ly), .22 * p(ly), "6a4430", 2)
            oval(c, lx, ly, .1 * p(ly), .12 * p(ly), "2a1a14", 1.5)
    for k, (bx, bg) in enumerate(((250, 1000), (2150, 1020), (500, 1250), (1950, 1260)) if not red else ()):
        N.bush(c, bx, bg, 1.8, p(bg), 90 + k, cols=("3f9a45", "57b34d", "2f7f3e") if not red else ("4a3020", "5a3a26", "3a2418"))
    for k in range(4):
        N.leaf(n, W + 60, 1350 - k * 90, 380 + k * 20, -math.pi * (.88 - k * .07), "3f9446" if not red else "2a1a14", 2.5)


stage("dam", native=True,
      marks=mkz(DM_HZ, dict(left=(500, 1150), crest_l=(800, 905), crest_r=(1600, 905), bed=(1200, 1200), right=(1900, 1150),
                            front=(1200, 1290)),
                tops=dict(crest=(660, 1740, round(DM_Y - 2.0 * S.P(DM_Y, DM_HZ)))),
                props=dict(breach=(1210, round(DM_Y - 1.0 * S.P(DM_Y, DM_HZ))), lake=(1200, 740), lava_arrival=(1000, 650)),
                water=dict(lake=[(900, 650), (1500, 650), (1700, 760), (1720, 840), (680, 840), (700, 760)],
                           bed=[(1080, 860), (1340, 860), (1520, 1000), (1700, 1370), (900, 1370), (1000, 1000)],
                           note="+broken: rushing water per-frame from props.breach down water.bed"),
                horizon=DM_HZ),
      walk=dict(floor=[[(-60, 870), (2460, 870), (2460, 1400), (-60, 1400)]],
                block=[("dam", 640, 1760, DM_Y - 30, DM_Y + 20)]))(_dam)
