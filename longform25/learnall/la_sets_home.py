"""learnall home sets: living_room (wildlife TV), kitchen, backyard (Omar's: fence + shed for the parkour beat),
bedroom (Ben's), dad_flat (city flat, mirror ending), park_path (Rosie's bike). Registered into la_sets (import la_sets)."""
import math
import random

import la_sets as S
from la_sets import (F, SEAM, W, H, PPM, CREAM, box, rect, poly, oval, line, grad, halo, label, shadow, asset, lt, dk,
                     floor_lines, wall_frame, wall_clock, plant, books_row, poster, sky, city_skyline, tree_round, mk, rc,
                     ROOM_FLOOR, stage)
from longform25.assetlib.home import (sofa as SOFA, armchair as ARM, bookshelf as SHELF, floor_lamp as LAMP, rug as RUG,
                                      window as WIN, door as DOOR, coffee_table as CTAB, kitchen_counter as KC,
                                      fridge as FRIDGE, sink as SINK, stove as STOVE, dining_table as DTAB, chair as CHAIR,
                                      tv_stand as TV)
from longform25.assetlib.nature import fence as FENCE, bush as BUSH
from longform25.assetlib.street import bench as BENCH, lamp_post as LPOST, trash_bin as TBIN

NAMES = ["living_room","living_room:night","kitchen","kitchen:night","bedroom","bedroom:night"]


def ds(y):
    """Depth scale for furniture standing at floor y in a room (1 at F)."""
    return (y - 350) / (F - 350)


def wallpaper(c, top, bot, stripe, y0=0, y1=SEAM, step=90, a=.35):
    grad(c, 0, y0, W, y1 - y0, top, bot)
    for x in range(0, W, step):
        rect(c, x, y0, step * .32, y1 - y0, stripe, a)


def skirting(c, col=CREAM, y=SEAM):
    box(c, -8, y - 26, W + 16, 26, col, 2)


def crown(c, col=CREAM, y=96):
    box(c, -8, y, W + 16, 18, col, 2)
    rect(c, 0, 0, W, y, S.lt(col, .3))


def wainscot(c, y0, y1, col, n=12):
    rect(c, 0, y0, W, y1 - y0, col)
    box(c, -8, y0 - 10, W + 16, 16, S.lt(col, .25), 2)
    pw = W / n
    for k in range(n):
        box(c, k * pw + 20, y0 + 26, pw - 40, y1 - y0 - 70, S.lt(col, .08), 6, 2)


def wood_floor(c, top="d9ab80", bot="bd8f6c", seam_col="b58463", y0=SEAM):
    grad(c, 0, y0, W, H - y0, top, bot)
    floor_lines(c, y0, H, seam_col, step=150, k=.62)
    rng = random.Random(4)
    for y in (1030, 1065, 1110, 1165, 1230, 1305):
        for x in range(-100, W, 300):
            line(c, ((x + rng.uniform(0, 140), y), (x + rng.uniform(150, 300), y)), seam_col, 1.5, .6)


def door_open_dark(c, x, g, s=1., col="a77b60"):
    """Doorway to a hallway (open), so people can enter/exit by depth."""
    u = PPM * s
    w, h = .95 * u, 2.1 * u
    box(c, x - w / 2 - 16, g - h - 16, w + 32, h + 16, CREAM, 4)
    grad(c, x - w / 2, g - h, w, h, "c9a98a", "a88468")
    rect(c, x - w / 2, g - h * .25, w, h * .25, "9c7a60", .5)
    wall_frame(c, x - w * .2, g - h * .8, w * .4, w * .32, "abstract", 3)
    poly(c, [(x + w / 2, g - h), (x + w / 2 + w * .32, g - h + 30), (x + w / 2 + w * .32, g + 10), (x + w / 2, g)], col, 3)
    oval(c, x + w / 2 + w * .26, g - h * .48, 7, 7, "e6c35c", 2)


# =================================================================== LIVING ROOM



def _living_room(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    night = L.tod == "night"
    wallpaper(f, "e3ead2", "d5dfc4", "eef2e2")
    crown(f, "fbf3e2")
    wainscot(f, 700, SEAM, "c9d6bd")
    skirting(f, "fbf3e2")
    asset(WIN, f, 330, SEAM - 40, 1, dict(time="night" if night else "day", curtains=.25), PPM * .95)   # window, left
    wall_frame(f, 1500, 300, 170, 140, "landscape", 1)
    wall_frame(f, 1700, 330, 120, 150, "family", 2)
    wall_frame(f, 1850, 290, 150, 120, "abstract", 3)
    wall_clock(f, 1190, 330, 40)
    for x in (1340, 2100):                                                   # wall sconces
        box(f, x - 10, 470, 20, 40, "c79a3e", 4, 2)
        oval(f, x, 456, 30, 22, "fff1cf", 2)
        L.light("far", x, 470, 160, "ffcf86", .6)
    c.save(); wood_floor(c); c.restore()
    asset(RUG, c, 1500, 1290, 1, dict(view="3/4"), PPM * 1.3)
    from la_sets_town import wildlife
    # laC C0: TV 1.8 m wide (453 px) standing on a LOW console on the floor (was a 2.7 m wall screen)
    box(c,700,880,480,120,"8a5a3c",8,3)                                      # console, 0.48 m high
    for x in (712,948):
        box(c,x,896,222,88,"a06c49",5,2); box(c,x+96,936,30,8,"5d3b27",3,1)
    rect(c,700,880,480,8,"b98a5f")
    box(c,920,852,40,30,"30344a",4,2); box(c,880,872,120,10,"30344a",4,2)     # TV foot
    box(c,710,598,460,262,"23283b",12)
    c.save(); c.translate(722,610); c.scale(436/640,436/640); c.translate(-620,-424)
    wildlife(c,620,424,o.get("phase",0))
    c.restore()
    oval(c,940,850,3,3,"93ffaa")
    asset(SHELF, c, 1330, SEAM + 2, 1, None, PPM * .92)
    asset(LAMP, c, 1490, SEAM + 30, 1, dict(on=night), PPM * .95)
    if night:
        L.light("mid", 1490, SEAM - 360, 260, "ffcf86", .9)
    asset(SOFA, c, 1830, 1060, 1, dict(view="3/4"), PPM * ds(1060))        # ≥ 60 px of wall before the door
    for k, col in enumerate(("e0745a", "f2c14e")):                          # cushions
        oval(c, 1670 + k * 300, 1060 - 175 * ds(1060), 46, 40, col, 2.5)
    asset(CTAB, c, 1530, 1210, 1, dict(view="3/4"), PPM * ds(1210))
    S.box(c, 1470, 1210 - 120 * ds(1210) - 18, 70, 18, "e5987a", 3, 2)        # book + mug on the table
    oval(c,1605,1059,12,10,"408785")
    oval(c,1605,1059,7,6,"eed2aa")
    box(c,1567,1041,35,36,"4f9a8e")
    oval(c,1584,1043,16,4,"724639")
    plant(c, 120, SEAM + 40, 1.2, 1)
    plant(c, 2320, 1300, 1.35, 2, "6a8fc0")
    oval(c, 520, 1080, 90, 26, "c7a07a", 2.5)                                # cat basket under the window
    oval(c, 520, 1070, 72, 16, "efd9b5", 2)
    from gatekit import Gate
    door = Gate(2200,2390,SEAM,509,post_w=14,post_over=9,eye_y=350)
    door.floor_strip(c,CREAM)
    door.posts(c,"956749",lintel=True)
    door.leaf(c,0,"b88860",planks=1,brace=False)
    oval(c,2356,760,12,12,"f6c459")
    if night:
        L.light("mid",940,730,300,"bddbff",.12)


stage("living_room", marks=mk(F,dict(tv=560,watch=1180,center=1300,sofa_front=(1830,1170),
                                      door=(2295,1020),window=(330,1100)),
                              screen=(722,610,436,245),
                              seats=dict(sofa_l=(1710,954),sofa_r=(1990,954)),
                              seat_floors=dict(sofa_l=1060,sofa_r=1060)),
      walk=dict(floor=ROOM_FLOOR,block=[("basket",430,610,1050,1106),("sofa",1540,2120,990,1060),("tv_console",700,1180,990,1000),
                                         ("coffee_table", 1530 - 180, 1530 + 150, 1150, 1210), ("plant", 2260, 2390, 1240, 1300),
                                         ("lamp", 1450, 1530, 990, 1030)]))(_living_room)


# =================================================================== KITCHEN
def tiles(c, x0, y0, x1, y1, col, tw=60, th=30):
    rect(c, x0, y0, x1 - x0, y1 - y0, col)
    for k, y in enumerate(range(int(y0), int(y1), th)):
        line(c, ((x0, y), (x1, y)), S.dk(col, .1), 1.5)
        off = tw / 2 if k % 2 else 0
        for x in range(int(x0 - off), int(x1), tw):
            line(c, ((x, y), (x, min(y + th, y1))), S.dk(col, .1), 1.5)


def upper_cab(c, x, y, w, h, col):
    box(c, x, y, w, h, col, 6)
    n = max(1, round(w / 160))
    for k in range(n):
        box(c, x + 10 + k * (w - 20) / n, y + 10, (w - 20) / n - 8, h - 20, S.lt(col, .06), 6, 2)
        oval(c, x + 10 + (k + .5) * (w - 20) / n + (18 if k % 2 else -18), y + h - 30, 6, 6, "c9a24a", 1.5)


def _kitchen(L, o):
    f, c = L.ctx["far"], L.ctx["mid"]
    night = L.tod == "night"
    grad(f, 0, 0, W, SEAM, "fbe9d2", "f3dcc0")
    crown(f, "fff6e6")
    tiles(f, 260, 560, 1960, SEAM - 230, "e6f1ee")
    S.K.window(f, 980, 250, 440, 229, "night" if night else "day")           # window over the sink
    for k in range(2):                                                      # cafe curtains
        poly(f, [(966 + k * 250, 236), (1206 + k * 210, 236), (1180 + k * 210, 340), (990 + k * 250, 340)], "f7b9a8", 2)
    for k, (dx, r, col) in enumerate(((330, 44, "c9774f"), (450, 36, "b5b9c4"), (570, 52, "c9774f"))):   # pans on hooks
        line(f, ((dx, 300), (dx, 340)), "6b5a50", 3)
        oval(f, dx, 340 + r, r, r, col, 3)
    box(f, 1540, 300, 300, 14, "c79a6a", 3, 2)                               # spice shelf
    for k in range(7):
        box(f, 1556 + k * 40, 264, 28, 36, ("e0745a", "f2c14e", "7fbf8f", "fffdf6")[k % 4], 4, 2)
    poster(f, 2050, 250, 170, 210, "MENU", "e8896a", "SUN-SAT")             # family menu board
    wall_clock(f, 1700, 160, 38)
    c.save()
    grad(c, 0, SEAM, W, H - SEAM, "eadbc4", "d3bf9f")                        # checker floor
    for i in range(-10, 26):
        for j in range(6):
            if (i + j) % 2:
                y0, y1 = SEAM + j * 60, SEAM + (j + 1) * 60
                k0, k1 = .62 + .38 * (y0 - SEAM) / 350, .62 + .38 * (y1 - SEAM) / 350
                xa, xb = i * 120, (i + 1) * 120
                poly(c, [(1200 + (xa - 1200) * k0, y0), (1200 + (xb - 1200) * k0, y0), (1200 + (xb - 1200) * k1, y1),
                         (1200 + (xa - 1200) * k1, y1)], "dccab0", 0, out=False)
    c.restore()
    for x in (335, 798):                                                     # counter run on the back wall
        asset(KC, c, x, SEAM + 6, 1, dict(length=2.04), PPM * .9)
    asset(SINK, c, 1170, SEAM + 6, 1, None, PPM * .9)
    asset(KC, c, 1464, SEAM + 6, 1, dict(length=1.33), PPM * .9)
    asset(STOVE, c, 1700, SEAM + 6, 1, None, PPM * .9)
    asset(FRIDGE, c, 2030, SEAM + 6, -1, None, PPM * .95)
    top = SEAM + 6 - .9 * PPM * .9
    S.KITCHEN_TOP = top
    for a in (1029,1283):
        rect(c,a,782,30,29,"f0e6d6")
        rect(c,a,811,30,178,"80bba0")
    from la_sets_town import goldfish
    goldfish(c,802,top)
    box(c, 2150 - 130, SEAM + 6 - 1.84 * PPM * .95 - 70, 74, 70, "f6d38a", 14, 2.5)   # cookie jar ON TOP of the fridge
    oval(c, 2150 - 93, SEAM + 6 - 1.84 * PPM * .95 - 74, 30, 9, "e0a95a", 2)
    S.label(c, "COOKIES", 2150 - 93, SEAM + 6 - 1.84 * PPM * .95 - 30, 13, "8a5a2a")
    for k, (dx, col) in enumerate(((330, "e0745a"), (362, "4f9a8e"), (390, "f2c14e"))):   # cookbooks on the counter
        box(c, dx, top - 74, 28, 74, col, 3, 2)
    S.label(c, "COOK", 344, top - 30, 10, "fffdf6")
    oval(c, 640, top - 18, 70, 20, "c97a52", 2.5)                            # fruit bowl
    for k, col in enumerate(("e0473d", "f2c14e", "7fbf5a", "e0473d")):
        oval(c, 600 + k * 26, top - 36 - (k % 2) * 10, 17, 17, col, 2)
    box(c, 1430, top - 70, 50, 70, "fffdf6", 6, 2)                           # kettle-ish canister + toaster
    box(c, 1500, top - 52, 90, 52, "c9ccd6", 12, 2.5)
    if o.get("leak"):
        for k in range(4):
            oval(c, 1190, SEAM - 120 + k * 32, 5, 8, "8fd0f0", 1.5, .9)
        oval(c, 1200, SEAM + 40, 140, 22, "a8dcf2", 2, .7)                 # puddle
        box(c, 1290, SEAM - 30, 70, 76, "e0745a", 8, 2.5)                    # bucket
    # kitchen table + chairs, front right (Mom and Ben, c06 mugs)
    asset(CHAIR, c, 1620, 1250, 1, None, PPM * ds(1250))
    asset(CHAIR, c, 2100, 1250, -1, None, PPM * ds(1250))
    asset(DTAB, L.ctx["near"], 1860, 1255, 1, None, PPM * ds(1255))
    oval(L.ctx["near"], 1860, 1255 - .75 * PPM * ds(1255) - 4, 60, 10, "f2e6cc", 2, .9)   # placemat
    plant(c, 2320, SEAM + 50, 1.1, 3)
    for x in (900, 1500):
        line(f, [(x,0),(x,193)], "674e46", 5)
        oval(f,x,225,25,22,"fff4cc",2)
        poly(f,[(x-20,186),(x+20,186),(x+53,225),(x-53,225)],"dc8060",3)
        if night:
            L.light("far", x, 240, 177, "ffd59a", .35)


_kseat = round(.45 * PPM * ds(1250))
stage("kitchen", marks=mk(F, dict(bowl=(905,1050),sink=(1200, 1090), stove=(1700, 1090), fridge=(1930, 1090), counter_left=(520, 1090),
                                  center=(1150, 1180), table_l=(1560, 1290), table_r=(2160, 1290), door=(120, 1100)),
                          seats=dict(chair_l=(1622, 1250 - _kseat), chair_r=(2098, 1250 - _kseat)),
                          seat_floors=dict(chair_l=1250, chair_r=1250),
                          tops=dict(counter=round(SEAM + 6 - .9 * PPM * .9), table=round(1255 - .75 * PPM * ds(1255))),
                          goldfish=(802,754),cookie_jar=(2057, round(SEAM + 6 - 1.84 * PPM * .95 - 35)), sink_tap=(1190,750),
                          cookbook=(362, round(SEAM + 6 - .9 * PPM * .9 - 40))),
      walk=dict(floor=ROOM_FLOOR, block=[("table", 1860 - 220, 1860 + 220, 1190, 1255), ("chair", 1560, 1680, 1200, 1250),
                                         ("chair", 2040, 2160, 1200, 1250), ("plant", 2260, 2380, 990, 1050)]))(_kitchen)


# =================================================================== BACKYARD (Omar's) — parkour: fence -> shed roof
BY_LAWN = 880            # back edge of the lawn = fence base line
SHED = (1660, 2140, 1010)  # shed x0, x1, base (front wall base on the lawn)
SHED_H = round(2.15 * PPM * ((1010 - 300) / (F - 300)))   # roof height at the shed's depth
FENCE_H = round(1.16 * PPM * ((BY_LAWN - 300) / (F - 300)))


def house_back(c, x, g, w, h, wall, roof, rng):
    box(c, x, g - h, w, h, wall, 4)
    poly(c, [(x - 30, g - h), (x + w / 2, g - h - h * .45), (x + w + 30, g - h)], roof, 3)
    for k in range(int(w / 140)):
        wx = x + 40 + k * 140
        box(c, wx, g - h + 50, 80, 90, "fffaf0", 4, 2)
        rect(c, wx + 6, g - h + 56, 68, 78, "b7d7ee")
        line(c, ((wx + 40, g - h + 56), (wx + 40, g - h + 134)), "fffaf0", 4)


def _backyard(L, o):
    rng = random.Random(11)
    s_, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    sky(s_, 0, 0, W, 900, L.tod, seed=7)
    for x, w_, h_, wall, roof in ((-60, 520, 300, "f2d7b6", "c96a5a"), (560, 600, 340, "dfe7f0", "6b7fa8"),
                                  (1300, 480, 280, "f4e3c3", "a0705a"), (1880, 620, 330, "e8d3d8", "7a8f6a")):
        house_back(f, x, BY_LAWN - 120, w_, h_, wall, roof, rng)
    for x in range(-100, W + 200, 240):                                     # hedge + trees behind the fence
        tree_round(f, x + rng.uniform(-40, 40), BY_LAWN - 60, rng.uniform(.8, 1.1), seed=x)
    grad(f, 0, BY_LAWN - 140, W, 160, "8cc47a", "7fb86c")
    c.save()
    grad(c, 0, BY_LAWN - 10, W, H - BY_LAWN + 10, "93cc79", "6fae6b")        # lawn
    for k in range(320):
        x, y = rng.uniform(0, W), rng.uniform(BY_LAWN + 10, H)
        line(c, ((x, y), (x + rng.uniform(-4, 4), y - rng.uniform(8, 16) * (y / 1000))), rng.choice(("7fbf6a", "5c9a63", "a3d28a")), 2)
    for k in range(9):                                                      # mowing stripes
        poly(c, [(k * 300, H), (k * 300 + 150, H), (1200 + (k * 300 + 150 - 1200) * .45, BY_LAWN),
                 (1200 + (k * 300 - 1200) * .45, BY_LAWN)], "ffffff", 0, .05, out=False)
    c.restore()
    sf = (BY_LAWN - 300) / (F - 300)
    for x in (380, 1150):                                                    # fence across the back (2 runs + post)
        asset(FENCE, c, x, BY_LAWN, 1, dict(length=6.2), PPM * sf)
    asset(FENCE, c, 1850, BY_LAWN, 1, dict(length=6.2), PPM * sf)
    # patio slabs + grill + chairs, left
    for k in range(5):
        for j in range(2):
            poly(c, [(80 + k * 150 + j * 20, 1150 + j * 70), (210 + k * 150 + j * 20, 1150 + j * 70),
                     (225 + k * 150 + j * 20, 1210 + j * 70), (95 + k * 150 + j * 20, 1210 + j * 70)], "d8cfc2", 2.5)
    gx, gy = 260, 1140                                                       # kettle grill
    shadow(c, gx, gy, 70)
    for dx in (-30, 0, 30):
        line(c, ((gx, gy - 90), (gx + dx * 1.4, gy)), "3a3a44", 5)
    oval(c, gx, gy - 110, 62, 46, "2b2b33", 3)
    poly(c, [(gx - 62, gy - 112), (gx + 62, gy - 112), (gx + 50, gy - 150), (gx - 50, gy - 150)], "2b2b33", 3)
    oval(c, gx, gy - 152, 10, 6, "9aa0ad", 2)
    # flower bed along the fence
    for x in range(40, 1500, 46):
        oval(c, x, BY_LAWN + 18, 26, 14, "5c9a63", 2)
        oval(c, x + 8, BY_LAWN + 6, 8, 8, rng.choice(("f7abc6", "ffe07a", "fff8f2", "e0745a")), 1.5)
    # the SHED (flat roof, roof = landing surface): front wall base SHED[2]
    x0, x1, g = SHED
    top = g - SHED_H
    shadow(c, (x0 + x1) / 2, g, (x1 - x0) * .6, .3)
    box(c, x0, top, x1 - x0, SHED_H, "c98c5a", 6)
    for x in range(int(x0) + 30, int(x1), 40):
        line(c, ((x, top + 18), (x, g - 4)), "b27a4c", 2)
    poly(c, [(x0 - 26, top + 6), (x1 + 26, top + 6), (x1 + 10, top - 34), (x0 - 10, top - 34)], "8a6a5a", 3)   # roof slab top
    box(c, x0 - 30, top - 2, x1 - x0 + 60, 22, "6e5448", 4)                 # roof edge
    box(c, x0 + 60, top + 70, 170, 260, "a8744a", 6)                         # door
    oval(c, x0 + 210, top + 200, 8, 8, "e6c35c", 2)
    box(c, x1 - 200, top + 80, 130, 100, "fffaf0", 4)                        # window
    rect(c, x1 - 192, top + 88, 114, 84, "b7d7ee")
    line(c, ((x1 - 135, top + 88), (x1 - 135, top + 172)), "fffaf0", 4)
    for k, col in enumerate(("e0745a", "7fbf6a")):                           # watering can + pots
        oval(c, x1 - 60 + k * 50, g + 10, 22, 10, "8a5c45", 2)
        plant(c, x1 - 60 + k * 50, g + 10, .55, k + 5)
    # small goal + ball + tree, right front
    tree_round(c, 2330, 1180, 1.25, seed=4)
    line(c, ((1250, 1120), (1250, 1010), (1530, 1010), (1530, 1120)), "f5f5f5", 9)   # mini goal frame
    for x in range(1262, 1530, 24):
        line(c, ((x, 1012), (x + 8, 1112)), "e6e6e6", 1.5, .7)
    oval(c, 1460, 1205, 26, 26, "fffdf6", 2.5)
    for a in range(5):
        oval(c, 1460 + 13 * math.cos(a * 1.26), 1205 + 13 * math.sin(a * 1.26), 6, 6, "2b2b33", 1, out=False)
    asset(BUSH, n, -40, H + 30, 1, None, PPM * 1.15)                         # blurred-looking corner bush (near layer)


stage("backyard", marks=mk(1120, dict(left=(520, 1120), center=(1100, 1120), shed_front=(1900, 1040), fence_run=(900, 905),
                                      goal=(1390, 1130), patio=(420, 1200)), yv=300,
                           fence=dict(base=BY_LAWN, top=BY_LAWN - FENCE_H, x0=-50, x1=2450),
                           shed_roof=dict(x0=SHED[0] - 10, x1=SHED[1] + 10, y=SHED[2] - SHED_H - 30,
                                          hs=round(443 * ((SHED[2] - 300) / (1120 - 300)))),
                           cat_on_fence=(1500, BY_LAWN - FENCE_H)),
      walk=dict(floor=[rc(-50, 2450, BY_LAWN + 5, 1400),
                       rc(SHED[0] - 10, SHED[1] + 10, SHED[2] - SHED_H - 40, SHED[2] - SHED_H - 4)],   # shed roof = landing
                block=[("shed", SHED[0], SHED[1], SHED[2] - SHED_H, SHED[2]), ("grill", 190, 330, 1080, 1140),
                       ("goal_post_l", 1238, 1262, 1010, 1120), ("goal_post_r", 1518, 1542, 1010, 1120),
                       ("tree", 2300, 2360, 1100, 1180)]))(_backyard)


# =================================================================== BEDROOM (Ben's) — sets_kit bedroom + Ben's things
def _bedroom(L, o):
    c = L.ctx["mid"]
    S.K.draw_set(c, "bedroom", L.tod)
    night = L.tod == "night"
    poster(c, 1580, 260, 170, 230, "SPACE", "3e4a7a", "CAMP")
    poster(c, 1780, 280, 150, 200, "HAWKS", "2879dc")
    if night:
        rect(c, 1570, 250, 380, 260, "1c2654", .55)
        halo(c, 1050, 520, 420, 300, "9fb6ff", .18)          # moonlight from the window
        halo(c, 1760, 1000, 260, 200, "ffcf86", .25)         # phone/desk glow


stage("bedroom", marks=dict(S.K.MARKS["bedroom"], yv=350, yref=F, href=443,
                            hs={k: 443 for k in S.K.MARKS["bedroom"]["stand"]}), native=True,
      walk=dict(floor=ROOM_FLOOR, block=[("bed", 804, 1494, 795, 1108), ("desk", 1614, 1944, 900, 1108)]))(_bedroom)


# =================================================================== DAD'S CITY FLAT (mirror ending)
DF_PIANO_X = 1200


def _dad_flat(L, o):
    rng = random.Random(21)
    f, c = L.ctx["far"], L.ctx["mid"]
    dusk = L.tod != "day"
    grad(f, 0, 0, W, SEAM, "f1e6f4", "e3d4e6")                               # soft lilac walls
    for x in range(0, W, 260):                                               # exposed-brick feature wall right
        if x > 1700:
            for y in range(130, SEAM - 30, 34):
                off = 40 if (y // 34) % 2 else 0
                for bx in range(x + off - 40, x + 260, 80):
                    box(f, bx, y, 76, 30, "d9a08a", 3, 1.5)
    crown(f, "fbf3fb")
    skirting(f, "fbf3fb")
    c.save(); wood_floor(c, "cfa47e", "b08460", "a67a58"); c.restore()
    # big window with the city (left)
    wx, wy, ww, wh = 140, 210, 640, 560
    box(f, wx - 18, wy - 18, ww + 36, wh + 36, "fbf3fb", 6)
    f.save(); f.rectangle(wx, wy, ww, wh); f.clip()
    sky(f, wx, wy, ww, wh, "dusk" if dusk else "day", clouds=True, seed=5)
    city_skyline(f, wx - 40, wx + ww + 40, wy + wh, rng, "dusk" if dusk else "day", 150, 420, lit=.5 if dusk else 0)
    f.restore()
    for k in (1, 2):
        box(f, wx + ww * k / 3 - 5, wy, 10, wh, "fbf3fb", 2, 2)
    box(f, wx, wy + wh * .55, ww, 10, "fbf3fb", 2, 2)
    box(f, wx - 34, wy + wh + 10, ww + 68, 22, "fbf3fb", 4)
    plant(f, wx + 90, wy + wh + 10, .7, 8)
    plant(f, wx + ww - 90, wy + wh + 10, .6, 9, "6a8fc0")
    # the piano (light oak, smaller), page/frame by option
    S.DF_PIANO = S.upright_piano(c, DF_PIANO_X, SEAM + 4, .88, col="a8743f", page=False, extras=False)
    fr = o.get("framed", False)
    if fr:
        S.dad_page(f, DF_PIANO_X, 400, 150, "framed")
    else:
        wall_frame(f, DF_PIANO_X - 90, 300, 180, 150, "landscape", 7)
    if o.get("page"):
        P = S.DF_PIANO
        S.dad_page(c, P["stand"][0], P["stand"][1], P["page_w"], o["page"])
    S.piano_bench(c, DF_PIANO_X, 1085, ds(1085), "a8743f", 1.15)              # wide bench: two can sit (Dad + Ben)
    wall_clock(f, 1560, 300, 36)
    # kitchenette on the right wall
    asset(KC, c, 2020, SEAM + 6, 1, None, PPM * .88)
    S.box(c, 1900, SEAM + 6 - .9 * PPM * .88 - 60, 60, 60, "e0745a", 12, 2.5)     # kettle
    for k in range(3):
        S.oval(c, 2080 + k * 40, SEAM + 6 - .9 * PPM * .88 - 12, 16, 12, ("fffdf6", "4f9a8e", "f2c14e")[k], 2)
    box(f, 1880, 380, 330, 14, "a8743f", 3, 2)                               # shelf with records + plant
    for k in range(6):
        box(f, 1896 + k * 30, 316, 24, 64, ("2b2b33", "e0745a", "3e4a7a", "f2c14e")[k % 4], 3, 2)
    plant(f, 2130, 380, .55, 4)
    # small sofa + side table + moving boxes
    asset(ARM, c, 520, 1150, 1, dict(view="3/4"), PPM * ds(1150))
    for k, (bx, by, bw, bh) in enumerate(((1500, 1040, 150, 110), (1520, 930, 120, 110), (1660, 1060, 120, 90))):
        box(c, bx, by, bw, bh, "d7b07a", 4)
        line(c, ((bx + 10, by + bh * .35), (bx + bw - 10, by + bh * .35)), "b8925e", 6)
        S.label(c, ("BOOKS", "MUSIC", "MISC")[k], bx + bw / 2, by + bh * .75, 18, "8a6a3a")
    asset(RUG, c, 1150, 1260, 1, dict(view="3/4"), PPM * 1.05)
    box(f, 900, 140, 600, 10, "a8743f", 2, 1.5)                              # string of photos above (Dad + kids)
    for k in range(4):
        wall_frame(f, 930 + k * 140, 160, 100, 80, "family" if k % 2 else "landscape", 30 + k)
    if dusk:
        L.light("far", wx + ww / 2, wy + wh * .8, 420, "ffb070", .6)
        L.light("mid", DF_PIANO_X + 300, SEAM - 300, 260, "ffd59a", .55)


stage("dad_flat", marks=mk(F, dict(piano_left=(950, 1110), piano_right=(1450, 1110), center=1200, window=(460, 1110),
                                   boxes=(1750, 1180), kitchen=(2000, 1090), clap_l=(700, 1210), clap_r=(1700, 1230)),
                           seats=dict(bench_l=(DF_PIANO_X - 70, 1085 - round(.5 * PPM * ds(1085)) - 34),
                                      bench_r=(DF_PIANO_X + 70, 1085 - round(.5 * PPM * ds(1085)) - 34),
                                      armchair=(520 + 30, 1150 - round(.45 * PPM * ds(1150)))),
                           seat_floors=dict(bench_l=1085, bench_r=1085, armchair=1150),
                           piano=dict(x=DF_PIANO_X, g=SEAM + 4, s=.88), frame=(DF_PIANO_X, 400, 150)),
      walk=dict(floor=ROOM_FLOOR, block=[("bench", DF_PIANO_X - 150, DF_PIANO_X + 150, 1040, 1085),
                                         ("armchair", 360, 690, 1080, 1150), ("boxes", 1500, 1780, 1000, 1150)]))(_dad_flat)


# =================================================================== PARK PATH (Rosie's bike)
def path_poly():
    """Curving path from the front (wide) to the back right (narrow): list of (x_left, x_right, y)."""
    rows = []
    for k in range(29):
        y = 880 + k * 17 + k * k * .0
        t = (y - 880) / (1350 - 880)
        cx = 1650 - 700 * t + 140 * math.sin(t * 3)
        half = 70 + 560 * t
        rows.append((cx - half, cx + half, y))
    return rows


def _park_path(L, o):
    rng = random.Random(31)
    s_, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    sky(s_, 0, 0, W, 880, L.tod, seed=12)
    city_skyline(f, -40, W + 40, 820, rng, L.tod, 80, 220, cols=("c9d4e6", "bcc8de", "d3dbea"), lit=.3 if L.tod != "day" else 0)
    grad(f, 0, 760, W, 140, "9fd08a", "8cc47a")
    for k in range(16):                                                     # far tree line
        tree_round(f, k * 160 + rng.uniform(-30, 30), 860, rng.uniform(.55, .75), seed=k + 40)
    grad(c, 0, 860, W, H - 860, "98cf7c", "6fae6b")
    rows = path_poly()
    S.PARK_ROWS = rows
    poly(c, [(a, y) for a, b, y in rows] + [(b, y) for a, b, y in reversed(rows)], "e9d7b6", 3)
    for a, b, y in rows[::3]:
        line(c, ((a + 10, y), (b - 10, y)), "dcc7a2", 1.5, .6)
    for a, b, y in rows[::2]:                                                # path edging
        oval(c, a, y, 6 + (y - 860) * .02, 3 + (y - 860) * .01, "c9b28a", 1.5)
        oval(c, b, y, 6 + (y - 860) * .02, 3 + (y - 860) * .01, "c9b28a", 1.5)
    for k in range(400):
        x, y = rng.uniform(0, W), rng.uniform(880, H)
        line(c, ((x, y), (x, y - (y - 800) * .03)), rng.choice(("7fbf6a", "5c9a63", "a3d28a")), 2)
    # pond back left with ducks
    oval(c, 520, 930, 330, 50, "8fd0e6", 3)
    oval(c, 480, 925, 220, 24, "b5e2ef", 0, .7, out=False)
    for dx in (420, 600):
        oval(c, dx, 920, 16, 9, "fffdf6", 1.5); oval(c, dx + 12, 912, 7, 7, "4f8a5c", 1.5)
    # flower beds, benches, lamps, trees
    for x0, y0 in ((150, 1010), (2050, 960)):
        oval(c, x0 + 120, y0, 150, 34, "6d9e5a", 2.5)
        for k in range(18):
            oval(c, x0 + rng.uniform(10, 230), y0 + rng.uniform(-24, 14), 9, 9, rng.choice(("f7abc6", "ffe07a", "e0745a", "fff8f2")), 1.5)
    asset(BENCH, c, 2010, 1040, -1, None, PPM * .75)
    for k in range(5):                                                       # playground far right
        pass
    px_ = 1500
    line(c, ((px_, 900), (px_ + 40, 820), (px_ + 80, 900)), "e0745a", 6)          # swing frame
    line(c, ((px_ + 20, 862), (px_ + 60, 862)), "e0745a", 5)
    poly(c, [(px_ + 120, 900), (px_ + 150, 830), (px_ + 165, 830), (px_ + 230, 900)], "f2c14e", 2)   # slide
    for x_, y_, s_ in ((880, 1000, .5), (1330, 960, .4), (2200, 1010, .55), (300, 1120, .7)):
        asset(BUSH, c, x_, y_, 1, None, PPM * s_)
    asset(LPOST, c, 1960, 980, 1, dict(on=1. if L.tod != "day" else 0.), PPM * .45)
    asset(LPOST, c, 700, 1180, 1, dict(on=1. if L.tod != "day" else 0.), PPM * .6)
    asset(TBIN, c, 830, 1150, 1, None, PPM * .8)
    tree_round(c, 1050, 940, .9, seed=2)
    tree_round(c, 2280, 1120, 1.3, seed=3)
    tree_round(c, 110, 1300, 1.45, seed=5)
    if L.tod != "day":
        L.light("mid", 1960 + 1.58 * PPM * .45, 980 - 4.96 * PPM * .45, 200, "ffd98a", .9)
        L.light("mid", 700 + 1.58 * PPM * .6, 1180 - 4.96 * PPM * .6, 240, "ffd98a", .9)


def _path_floor():
    rows = path_poly()
    return [[(a, y) for a, b, y in rows] + [(b, y) for a, b, y in reversed(rows)], rc(-50, 2450, 960, 1400)]


stage("park_path", marks=mk(1200, dict(near=(1150, 1260), mid=(1350, 1080), far=(1560, 940), lawn=(500, 1230), bench=(1900, 1060)),
                            yv=600, yref=1260, href=470, path_rows="la_sets.PARK_ROWS"),
      walk=dict(floor=_path_floor(), block=[("bench", 1780, 2240, 990, 1040), ("lamp", 1940, 1980, 800, 980),
                                            ("lamp", 680, 720, 900, 1180), ("bin", 780, 880, 1090, 1150),
                                            ("tree", 1030, 1070, 880, 940), ("tree", 2250, 2310, 1040, 1120),
                                            ("flower_bed", 2050, 2350, 930, 994), ("flower_bed", 150, 420, 976, 1044),
                                            ("pond", 190, 850, 880, 980)]))(_park_path)


S.painter_ready(__name__)
