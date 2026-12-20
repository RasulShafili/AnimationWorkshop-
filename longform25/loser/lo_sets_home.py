"""loser home sets: party_yard (Lily's birthday, +mirror), kitchen, bathroom (+hole), driveway (car layer), hall (+bent),
night_yard (Ben's backyard at night, steel-beam tent, lit kitchen window). Registered into lo_sets."""
import math
import random

import lo_sets as S
from lo_sets import (F, SEAM, W, H, PPM, CREAM, INK, box, rect, poly, oval, line, grad, halo, label, shadow, asset, lt, dk,
                     floor_lines, wall_frame, wall_clock, plant, books_row, sky, tree_round, house_row, hedge,
                     string_lights, mk, rc, ROOM_FLOOR, stage, M)
from longform25.assetlib.home import fridge as FRIDGE, dining_table as DTAB, chair as CHAIR, window as WIN
from longform25.assetlib.nature import picnic_table as PICNIC, bush as BUSH, flowers as FLOWERS
from longform25.assetlib.vehicles import sedan as SEDAN

NAMES = ["party_yard", "party_yard+mirror", "kitchen", "bathroom", "bathroom+hole", "driveway", "hall", "hall+bent",
         "night_yard", "night_yard+notent"]


def ds(y):
    """Depth scale at floor y (1 at F)."""
    return (y - 350) / (F - 350)


def P(y):
    return PPM * ds(y)


# ------------------------------------------------------------------ shared outdoor bits
def picket_fence(c, x0, x1, base, s, col="f6ead2", hgt=1.5):
    """White-cream picket fence, base on `base`, s = px per metre."""
    h = hgt * s
    pw, gap = .09 * s, .05 * s
    box(c, x0, base - h * .78, x1 - x0, .07 * s, dk(col, .08), 2, 2)
    box(c, x0, base - h * .3, x1 - x0, .07 * s, dk(col, .08), 2, 2)
    x = x0
    while x < x1:
        poly(c, [(x, base), (x, base - h + pw * .6), (x + pw / 2, base - h), (x + pw, base - h + pw * .6), (x + pw, base)], col, 1.8)
        x += pw + gap


def wood_fence(c, x0, x1, base, s, col="d9a66f", hgt=1.8):
    """Tall board fence (backyard privacy fence)."""
    h = hgt * s
    bw = .16 * s
    x = x0
    i = 0
    while x < x1:
        tone = col if i % 2 else lt(col, .06)
        poly(c, [(x, base), (x, base - h + 8), (x + bw / 2, base - h), (x + bw, base - h + 8), (x + bw, base)], tone, 1.8)
        x += bw
        i += 1
    for yy in (.22, .78):
        rect(c, x0, base - h * yy - 3, x1 - x0, 6, dk(col, .18), .35)


def lawn(c, y0, top="a9d16f", bot="7fb455", seed=2, tufts=60):
    grad(c, 0, y0, W, H - y0, top, bot)
    rng = random.Random(seed)
    for _ in range(tufts):
        x, y = rng.uniform(0, W), rng.uniform(y0 + 20, H)
        s = .5 + (y - y0) / (H - y0)
        for k in (-1, 0, 1):
            line(c, ((x + k * 5 * s, y), (x + k * 9 * s, y - 14 * s)), dk(top, .12), 2 * s, .55)


def balloon(c, x, y, col, tie, r=34):
    """Party balloon at (x, y) with a string to the tie point."""
    line(c, ((x, y + r * 1.2), (x + (tie[0] - x) * .5 + 8, (y + tie[1]) / 2), tie), "6a5a60", 1.6)
    oval(c, x, y, r * .86, r, col, 2.2)
    poly(c, [(x - 6, y + r * 1.05), (x + 6, y + r * 1.05), (x, y + r * .95)], dk(col, .1), 1.5)
    oval(c, x - r * .3, y - r * .4, r * .16, r * .26, "ffffff", 1, .55, out=False)


def bunting_letters(c, x0, y0, x1, y1, text, sag=50, cols=("ef8a6b", "f7d77a", "9cbf7a", "c7b2e0", "f4a3b4", "8fd0f0")):
    """Pennant banner with one letter per flag (spaces = plain flag)."""
    n = len(text)
    pts = [(x0 + (x1 - x0) * k / 40, y0 + (y1 - y0) * k / 40 + sag * math.sin(math.pi * k / 40)) for k in range(41)]
    line(c, pts, "6a5a60", 2.2)
    fw = (x1 - x0) / n * .9
    for i, ch in enumerate(text):
        u = (i + .5) / n
        px = x0 + (x1 - x0) * u
        py = y0 + (y1 - y0) * u + sag * math.sin(math.pi * u)
        col = cols[i % len(cols)]
        poly(c, [(px - fw / 2, py), (px + fw / 2, py), (px, py + fw * 1.25)], col, 1.8)
        if ch != " ":
            label(c, ch, px, py + fw * .55, fw * .62, "fffdf6")


def gift(c, x, g, w, h, col, rib="fff4dc"):
    box(c, x - w / 2, g - h, w, h, col, 4, 2)
    rect(c, x - w * .08, g - h, w * .16, h, rib, .95)
    rect(c, x - w / 2 + 2, g - h * .58, w - 4, h * .14, rib, .95)
    oval(c, x - w * .14, g - h - 6, w * .14, 8, rib, 1.5)
    oval(c, x + w * .14, g - h - 6, w * .14, 8, rib, 1.5)


def cloth_table(c, x, g, w, top_h, col="fff4dc", hem="f4a3b4"):
    """Party table covered by a cloth to the floor (no legs visible). Returns top y."""
    top = g - top_h
    poly(c, [(x - w / 2, top), (x + w / 2, top), (x + w / 2 + 10, g), (x - w / 2 - 10, g)], col, 2.5)
    for k in range(9):
        xx = x - w / 2 + 6 + k * (w - 12) / 8
        line(c, ((xx, top + 10), (xx + (xx - x) * .02, g - 4)), dk(col, .06), 1.5, .6)
    rect(c, x - w / 2 - 9, g - 22, w + 18, 14, hem, .9)
    box(c, x - w / 2 - 6, top - 10, w + 12, 16, lt(col, .3), 4, 2)
    return top - 10


def cake(c, x, top, s, tiers=3, col="fbe1ea", icing="f4a3b4", candles=7):
    """Big layered birthday cake standing on (x, top). s = px/m."""
    y = top
    oval(c, x, y, .34 * s, .05 * s, "f2f2f2", 2)                     # cake board
    w = .5 * s
    for i in range(tiers):
        th = .12 * s
        box(c, x - w / 2, y - th, w, th, col if i % 2 == 0 else "fff4dc", 6, 2)
        for k in range(7):
            xx = x - w / 2 + 8 + k * (w - 16) / 6
            oval(c, xx, y - th + 2, w / 16, 7, icing, 1, out=False)
        rect(c, x - w / 2 + 3, y - th, w - 6, 6, icing)
        y -= th
        w *= .74
    for k in range(candles):
        xx = x - w * .45 + k * w * .9 / max(1, candles - 1)
        box(c, xx - 3, y - 28, 6, 26, ("8fd0f0", "f7d77a", "ef8a6b", "9cbf7a")[k % 4], 2, 1)
        oval(c, xx, y - 34, 3.5, 6, "ffcf5a", 1, out=False)
    return y


def cupcake(c, x, top, r=16, col="f4a3b4"):
    poly(c, [(x - r, top - r * 1.1), (x + r, top - r * 1.1), (x + r * .75, top), (x - r * .75, top)], "f2c36b", 1.5)
    for k in range(3):
        oval(c, x, top - r * 1.25 - k * r * .4, r * (1 - k * .25), r * .45, col, 1.5)
    oval(c, x, top - r * 2.3, r * .2, r * .2, "d9503f", 1, out=False)


def house_back(c, x0, x1, base, top, wall="f6d9b0", roof="c8714f", trim=CREAM):
    """Back wall of a house (siding lines) with eave."""
    rect(c, x0, top, x1 - x0, base - top, wall)
    for y in range(int(top) + 18, int(base), 22):
        line(c, ((x0, y), (x1, y)), dk(wall, .07), 1.5, .7)
    box(c, x0 - 30, top - 34, x1 - x0 + 60, 40, roof, 4)
    rect(c, x0, base - 14, x1 - x0, 14, dk(wall, .15))


def house_door(c, x, base, s, col="ef8a6b", glass=True, knob=True, glass_col="cfeaf5"):
    """Exterior door 0.95 x 2.1 m, bottom centre (x, base)."""
    w, h = .95 * s, 2.1 * s
    box(c, x - w / 2 - .08 * s, base - h - .08 * s, w + .16 * s, h + .08 * s, CREAM, 3, 2)
    box(c, x - w / 2, base - h, w, h, col, 4, 2.5)
    if glass:
        box(c, x - w * .3, base - h * .88, w * .6, h * .3, glass_col, 3, 2)
    box(c, x - w * .3, base - h * .45, w * .6, h * .35, lt(col, .1), 3, 1.8)
    if knob:
        oval(c, x + w * .36, base - h * .48, .035 * s, .035 * s, "f2b733", 1.5)


def ext_window(c, x, y, w, h, frame=CREAM, glass="cfeaf5", lit=False, shutters=None):
    if shutters:
        for k in (-1, 1):
            box(c, x + w / 2 + k * (w / 2 + w * .14) - w * .12, y, w * .24, h, shutters, 3, 2)
    box(c, x - 8, y - 8, w + 16, h + 16, frame, 3, 2)
    grad(c, x, y, w, h, "ffe6a6" if lit else glass, "ffcf86" if lit else lt(glass, .4))
    line(c, ((x + w / 2, y), (x + w / 2, y + h)), frame, 6)
    line(c, ((x, y + h / 2), (x + w, y + h / 2)), frame, 6)
    if not lit:
        line(c, ((x + w * .15, y + h * .35), (x + w * .35, y + h * .12)), "ffffff", 4, .6)
    box(c, x - 16, y + h + 6, w + 32, 14, frame, 3, 2)


# =================================================================== PARTY YARD (Lily's backyard birthday)
PY_TABLE = (720, 1090)          # picnic table near feet midpoint
PY_TOP = round(1090 - .76 * P(1090))


def _party_yard(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    mirror = o.get("variant") == "mirror"
    sky(sk, 0, 0, W, 900, "day", seed=11)
    rng = random.Random(5)
    house_row(f, 640, rng, hmin=130, hmax=190)
    for x, s, sd in ((900, .9, 1), (1500, 1.05, 2), (2150, .95, 3), (1180, .7, 4)):
        tree_round(f, x, 700, s, sd)
    # Lily's house (left), back wall 3 m + eave, back door + window
    s = P(860)
    poly(f, [(-80, 860 - 3.0 * s), (600, 860 - 3.0 * s), (440, 860 - 4.3 * s), (-80, 860 - 4.3 * s)], "c8714f", 3)
    house_back(f, -40, 560, 860, 860 - 3.0 * s, "ffe0b8", "c8714f")
    house_door(f, 380, 860, s, "ef8a6b")
    ext_window(f, 60, 860 - 2.15 * s, 1.2 * s, 1.1 * s, shutters="9cbf7a")
    box(f, 250, 846, 260, 18, "d8c2a2", 3, 2)                          # step
    wood_fence(f, 560, 2440, 860, P(860), "e0a974", 1.8)
    lawn(c, 845, seed=4)
    grad(c, 0, 845, 560, 30, "e6d3b8", "d8c2a2")                      # patio strip by the house
    # hedge + flower beds along the fence
    for x in (760, 1260, 1990):
        asset(BUSH, c, x, 880, 1, None, P(880) * .8)
    asset(FLOWERS, c, 1620, 885, 1, None, P(885))
    asset(FLOWERS, c, 2280, 885, -1, None, P(885))
    # bunting banner across the fence + string lights from the house to the tree
    text = "HAPPY 8TH BIRTHDAY LILY" if mirror else "HAPPY 7TH BIRTHDAY LILY"
    bunting_letters(f, 620, 430, 2330, 440, text, 40)
    string_lights(f, 560, 330, 1460, 360, 32, 12)                      # house eave -> into the tree crown
    # gift table (right) with presents
    gt = cloth_table(c, 1990, 1010, 380, .74 * P(1010), "fff4dc", "8fd0f0")
    for dx, w, h, col in ((-130, 80, 70, "ef8a6b"), (-50, 60, 100, "9cbf7a"), (30, 90, 60, "c7b2e0"), (115, 64, 84, "f7d77a"),
                          (-90, 50, 40, "8fd0f0")):
        gift(c, 1990 + dx, gt + (0 if dx != -90 else -70), w, h, col)
    # balloons: bunch tied to the gift table, bunch on the fence post
    for i, (bx, by, col) in enumerate(((2190, 650, "ef8a6b"), (2250, 610, "f7d77a"), (2310, 660, "c7b2e0"),
                                      (2260, 700, "9cbf7a"))):
        balloon(c, bx, by, col, (2160, gt))
    for i, (bx, by, col) in enumerate(((1100, 640, "f4a3b4"), (1160, 610, "8fd0f0"), (1220, 650, "f7d77a"))):
        balloon(f, bx, by, col, (1160, 815))
    # picnic table (end view) with the food spread
    x, g = PY_TABLE
    asset(PICNIC, c, x, g, 1, None, P(g))
    top = PY_TOP
    # the top is an end-view parallelogram: front edge x-95..x+80 at PY_TOP, back edge ~45 px up and 120 px right
    oval(c, x - 50, top - 3, 34, 8, "fffdf6", 1.8)                      # plate of chips (front left)
    oval(c, x - 50, top - 9, 22, 6, "f2b733", 1.2)
    box(c, x + 118, top - 82, 28, 40, "ef8a6b", 4, 2)                  # juice jug (back right)
    for dx, dy in ((40, -6), (85, -24)):
        box(c, x + dx - 10, top + dy - 26, 20, 26, "fffdf6", 3, 1.5)    # paper cups
        rect(c, x + dx - 8, top + dy - 19, 16, 5, "f4a3b4")
    ck = L.layer("cake")
    if mirror:
        for k, (dx, dy) in enumerate(((-70, -4), (-30, -14), (10, -4), (50, -18), (95, -30))):
            cupcake(c, x + dx, top + dy, 14, ("f4a3b4", "c7b2e0", "f7d77a", "9cbf7a", "8fd0f0")[k])
    else:
        cake(ck, x - 5, top - 8, P(g) * .9, candles=7)
    # cooler box + party-hat stack by the table, kiddie slide by the fence
    box(c, x + 330, 1040, 120, 70, "8fd0f0", 8, 2)
    box(c, x + 326, 1030, 128, 18, "fffdf6", 6, 2)
    px_, pg = 1560, 945                                                 # kiddie paddling pool by the fence
    oval(c, px_, pg, 170, 34, "8fd0f0", 2.5)
    oval(c, px_, pg - 4, 146, 24, "5bc0ea", 2)
    for k in range(3):
        line(c, ((px_ - 80 + k * 50, pg - 6), (px_ - 50 + k * 50, pg - 6)), "d4f2fb", 2.5)
    oval(c, px_ + 60, pg - 14, 18, 12, "f7d77a", 1.5)                    # rubber duck toy
    # near: corner flowers (low, below the action)
    asset(FLOWERS, n, 120, 1365, 1, None, PPM * 1.2)
    asset(FLOWERS, n, 2300, 1365, -1, None, PPM * 1.2)


stage("party_yard",
      marks=mk(1120, dict(wrestle=(1350, 1120), left=(420, 1150), center=(1200, 1150), right=(1700, 1140),
                          table_l=(PY_TABLE[0] - 260, 1110), table_r=(PY_TABLE[0] + 260, 1110), gifts=(1800, 1060),
                          door=(380, 880), kids_back=(1000, 960), kids_back2=(1560, 1000)),
               seats=dict(picnic_l=(PY_TABLE[0] - round(.70 * P(1090)), 1090 - round(.46 * P(1090))),
                          picnic_r=(PY_TABLE[0] + round(.70 * P(1090)), 1090 - round(.46 * P(1090)))),
               seat_floors=dict(picnic_l=1090, picnic_r=1090),
               tops=dict(picnic=(PY_TABLE[0] - 95, PY_TABLE[0] + 80, PY_TOP), gifts=(1810, 2170, 862)),
               props=dict(cake=(PY_TABLE[0] - 5, PY_TOP - 8), cupcake=(PY_TABLE[0] + 10, PY_TOP - 4))),
      walk=dict(floor=[rc(-50, 2450, 880, 1400)],
                block=[("picnic", PY_TABLE[0] - 280, PY_TABLE[0] + 280, 1000, 1095), ("gift_table", 1800, 2180, 960, 1012),
                       ("cooler", PY_TABLE[0] + 326, PY_TABLE[0] + 454, 1040, 1110), ("pool", 1390, 1730, 911, 979)]))(
    _party_yard)


# =================================================================== KITCHEN (Ben's)
def tiles(c, x0, y0, x1, y1, col, tw=56, th=28):
    rect(c, x0, y0, x1 - x0, y1 - y0, col)
    for i, y in enumerate(range(int(y0), int(y1), th)):
        line(c, ((x0, y), (x1, y)), dk(col, .1), 1.5, .8)
        off = (tw / 2) * (i % 2)
        for x in range(int(x0 - tw + off), int(x1), tw):
            if x > x0:
                line(c, ((x, y), (x, min(y + th, y1))), dk(col, .1), 1.5, .8)


def cabinets(c, x0, x1, top, base, col, handle="c8714f", doors=None):
    """Run of cabinets between x0..x1; top..base. Returns nothing."""
    box(c, x0, top, x1 - x0, base - top, col, 4, 2.5)
    n = doors or max(1, round((x1 - x0) / 120))
    dw = (x1 - x0) / n
    for k in range(n):
        box(c, x0 + k * dw + 8, top + 10, dw - 16, base - top - 20, lt(col, .1), 4, 1.8)
        hx = x0 + k * dw + (dw - 26 if k % 2 == 0 else 26)
        box(c, hx - 3, top + (base - top) * .4, 6, 34, handle, 3, 1)


def lower_run(c, x0, x1, base, s, col="fff1dc", top_col="e7d2b4"):
    """Base cabinets 0.9 m tall with a counter top. Returns counter top y."""
    h = .9 * s
    rect(c, x0 + 6, base - 14, x1 - x0 - 12, 14, dk(col, .25))
    cabinets(c, x0, x1, base - h + .05 * s, base - 14, col)
    box(c, x0 - 10, base - h, x1 - x0 + 20, .05 * s, top_col, 3, 2)
    return base - h


SW = P(SEAM)                                         # px per metre on the back wall (212)


def wy(m):
    """Screen y of a point m metres above the floor on the back wall."""
    return SEAM - m * SW


def ceiling(c, y, col="fff6e6", crown_col="f3e2c6", lamp_xs=()):
    """Tall-room convention (learnall look): picture rail at the 2.7 m line, lighter upper wall, crown at the top."""
    rect(c, 0, 0, W, y, col, .55)
    box(c, -8, y - 6, W + 16, 14, crown_col, 2, 2)
    rect(c, 0, 0, W, 70, lt(col, .2))
    box(c, -8, 64, W + 16, 16, crown_col, 2, 2)


KI_WIN = (870, round(wy(2.15)), round(1.6 * SW), round(1.05 * SW))      # window x, y, w, h (sill at 1.1 m)
KI_SILL = KI_WIN[1] + KI_WIN[3] + 10


def _kitchen(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    s = SW
    grad(f, 0, 0, W, SEAM, "ffe7a8", "fbd98e")                        # butter-yellow wall
    ceiling(f, wy(2.7))
    ctop = wy(.9)
    tiles(f, 110, wy(1.45), 1710, ctop, "fff6e8")                     # backsplash
    # window over the sink (golden morning light) + sill (glass bird spot)
    wx, wy_, ww, wh = KI_WIN
    box(f, wx - 16, wy_ - 16, ww + 32, wh + 32, "fff9ee", 4, 2.5)
    grad(f, wx, wy_, ww, wh, "9fd8f3", "ffe9b8")
    f.save(); f.rectangle(wx, wy_, ww, wh); f.clip()
    for k in range(4):                                                # garden + fence outside (clipped to the glass)
        oval(f, wx + 40 + k * 95, wy_ + wh - 30, 70, 46, ("8fb86a", "7aa35c")[k % 2], 1.5)
    rect(f, wx, wy_ + wh - 56, ww, 5, "f6ead2")
    oval(f, wx + ww * .78, wy_ + 40, 26, 26, "fff3b0", 1, out=False)
    f.restore()
    line(f, ((wx + ww / 2, wy_), (wx + ww / 2, wy_ + wh)), "fff9ee", 9)
    line(f, ((wx, wy_ + wh * .45), (wx + ww, wy_ + wh * .45)), "fff9ee", 7)
    halo(f, wx + ww / 2, wy_ + wh / 2, ww * .9, wh * 1.2, "fff0c0", .35)
    box(f, wx - 30, KI_SILL - 14, ww + 60, 18, "f3e2c6", 4, 2.5)      # windowsill (glass bird spot = props.bird_sill)
    for dx in (34, ww - 34):                                          # herb pots on the sill ends
        box(f, wx + dx - 17, KI_SILL - 44, 34, 30, "c8714f", 5, 2)
        for j in range(5):
            oval(f, wx + dx - 12 + j * 6, KI_SILL - 50 - (j % 2) * 7, 7, 10, "7aa35c", 1.2)
    for k in (0, 1):                                                  # café valance
        x0 = wx - 6 + k * (ww / 2 + 6)
        poly(f, [(x0, wy_ - 8), (x0 + ww / 2, wy_ - 8), (x0 + ww / 2, wy_ + 44), (x0, wy_ + 56)], "ef8a6b", 2)
    line(f, ((wx - 26, wy_ - 10), (wx + ww + 26, wy_ - 10)), "a9714a", 5)
    # upper cabinets (1.45–2.25 m) left + right of the window
    cabinets(f, 110, wx - 60, wy(2.25), wy(1.45), "fff1dc", doors=4)
    cabinets(f, wx + ww + 60, 1710, wy(2.25), wy(1.45), "fff1dc", doors=2)
    # wall: spice shelf, clock, family frame, calendar
    line(f, ((1745, wy(1.75)), (1925, wy(1.75))), "a9714a", 6)
    for k, col in enumerate(("c8714f", "f7d77a", "9cbf7a", "ef8a6b")):
        box(f, 1757 + k * 42, wy(1.75) - 40, 32, 38, col, 6, 2)
    wall_clock(f, KI_FRIDGE, wy(2.25), 36)
    wall_frame(f, 1770, wy(1.5) + 6, 130, 100, "family", 2)
    box(f, 2165, wy(1.6), 90, 120, "fffdf6", 3, 2)
    rect(f, 2165, wy(1.6), 90, 26, "ef8a6b")
    for r in range(3):
        for q in range(4):
            rect(f, 2175 + q * 20, wy(1.6) + 36 + r * 26, 12, 14, "e2d3c0")
    oval(f, 1500, wy(2.7) + 2, 10, 6, "6a5a50", 1, out=False)
    # lower run + sink + hob/oven
    top = lower_run(c, 110, 1710, SEAM, s)
    sx = wx + ww / 2
    box(c, sx - 130, top - 4, 260, 16, "c9d3dc", 6, 2)
    line(c, ((sx, top - 4), (sx, top - 62), (sx + 40, top - 62), (sx + 40, top - 46)), "aab6c2", 7)
    ox0 = 1400
    box(c, ox0, top - 5, 240, 12, "3a3a44", 3, 2)
    for k in range(2):
        oval(c, ox0 + 60 + k * 120, top - 3, 34, 6, "55555f", 1.5)
    box(c, ox0 - 6, top + 10, 252, SEAM - top - 24, "dfe2e8", 4, 2.5)  # oven front panel (replaces a cabinet)
    box(c, ox0 + 14, top + 46, 212, SEAM - top - 84, "3a3a44", 6, 2)
    box(c, ox0 + 30, top + 60, 180, SEAM - top - 118, "6b6f80", 4, 1.5)
    line(c, ((ox0 + 40, top + 36), (ox0 + 200, top + 36)), "aab6c2", 5)
    # counter props: toaster, fruit bowl, cutting board, kettle
    box(c, 200, top - 58, 104, 56, "ef8a6b", 12, 2)
    rect(c, 222, top - 60, 60, 5, INK)
    oval(c, 470, top - 14, 60, 15, "f3e2c6", 2)
    for k, col in enumerate(("ef8a6b", "f7d77a", "9cbf7a", "d9503f")):
        oval(c, 436 + k * 22, top - 27 - (k % 2) * 8, 14, 13, col, 1.5)
    box(c, 1180, top - 9, 130, 9, "c98d5a", 4, 1.5)
    oval(c, 1290, top - 40, 28, 32, "c7b2e0", 2)
    line(c, ((1268, top - 60), (1310, top - 60)), "8a6a8f", 4)
    # fridge (separate layer: its door comes off in a shot)
    fl = L.layer("fridge")
    fx = KI_FRIDGE
    asset(FRIDGE, fl, fx, SEAM, 1, None, s)
    for k, col in enumerate(("ef8a6b", "f7d77a", "9cbf7a")):
        oval(fl, fx - 60 + k * 36, wy(1.5), 8, 8, col, 1.5)
    box(fl, fx - 45, wy(1.4), 80, 62, "fffdf6", 2, 1.5)
    line(fl, ((fx - 32, wy(1.4) + 44), (fx - 5, wy(1.4) + 18), (fx + 20, wy(1.4) + 40)), "ef8a6b", 3)
    plant(c, 2330, SEAM + 10, 1.0, 3, "ef8a6b")
    tiles_floor(c, SEAM, "f2c9a0", "e2b086")
    # breakfast table + 2 chairs (front right) + pendant lamp over it
    tx, tg = KI_TABLE
    st = P(tg)
    ly = tg - 1.95 * st                                               # pendant lamp 1.95 m above the table
    line(c, ((tx, 0), (tx, ly - 40)), "6a5a50", 3)
    poly(c, [(tx - 64, ly), (tx + 64, ly), (tx + 30, ly - 44), (tx - 30, ly - 44)], "ef8a6b", 2)
    oval(c, tx, ly + 2, 22, 8, "fff3cf", 1.5)
    # lemon-sprig wallpaper above the picture rail + plate rack over the window
    for r in range(3):
        for k in range(16):
            lx, ly2 = 70 + k * 150 + (r % 2) * 75, 140 + r * 95
            oval(f, lx, ly2, 13, 10, "f7d77a", 1.5, .8)
            oval(f, lx + 12, ly2 - 9, 7, 4, "9cbf7a", 1, .8)
    pr = wy(2.45)
    box(f, wx - 40, pr, ww + 80, 12, "c98d5a", 3, 2)
    for k in range(7):
        oval(f, wx - 10 + k * (ww + 20) / 6, pr - 32, 26, 32, ("fffdf6", "8fd0f0", "fffdf6", "ef8a6b")[k % 4], 2)
    # on top of the upper cabinets: baskets + jars
    for k, (xx, col) in enumerate(((180, "c98d5a"), (330, "9cbf7a"), (450, "ef8a6b"), (1350, "c98d5a"), (1560, "f7d77a"))):
        box(f, xx, wy(2.25) - 46, 80 if k % 2 == 0 else 46, 46, col, 8, 2)
    asset(CHAIR, c, tx - .95 * st, tg, 1, None, st)
    asset(CHAIR, c, tx + .95 * st, tg, -1, None, st)
    asset(DTAB, c, tx, tg, 1, None, st)
    ttop = tg - .75 * st
    box(c, tx - .6 * st, ttop - 5, 1.2 * st, 8, "fff4dc", 3, 1.5)     # runner
    oval(c, tx, ttop - 6, 56, 11, "fffdf6", 2)                        # empty waffle plate (the waffle is a shot prop)
    for dx in (-150, 150):                                            # juice glasses
        box(c, tx + dx - 14, ttop - 44, 28, 40, "e9f6fb", 5, 1.8)
        rect(c, tx + dx - 11, ttop - 30, 22, 25, "f7b733")
    box(c, tx + 70, ttop - 52, 28, 46, "c8714f", 6, 2)               # syrup bottle
    oval(c, tx - 80, ttop - 18, 22, 16, "fff4dc", 2)                  # sugar bowl


KI_TABLE = (1500, 1170)
KI_FRIDGE = 2040


def tiles_floor(c, y0, a, b, tw=150):
    grad(c, 0, y0, W, H - y0, a, b)
    floor_lines(c, y0, H, dk(a, .1), step=tw, k=.62, rows=(1030, 1075, 1135, 1210, 1300), w=2, a=.8)


stage("kitchen",
      marks=mk(F, dict(sink=(KI_WIN[0] + KI_WIN[2] // 2, 1060), window=(KI_WIN[0] + KI_WIN[2] // 2, 1030), counter=(400, 1060),
                       stove=(1500, 1050), fridge=(KI_FRIDGE, 1060), fridge_side=(KI_FRIDGE - 190, 1060), center=(1000, 1130),
                       table_front=(1500, 1250), door_l=(40, 1100)),
               seats=dict(chair_l=(round(1500 - .95 * P(1170) + .032 * P(1170)), round(1170 - .45 * P(1170))),
                          chair_r=(round(1500 + .95 * P(1170) - .032 * P(1170)), round(1170 - .45 * P(1170)))),
               seat_floors=dict(chair_l=1170, chair_r=1170),
               tops=dict(counter=(110, 1710, round(SEAM - .9 * P(SEAM))), table=(round(1500 - .8 * P(1170)),
                         round(1500 + .8 * P(1170)), round(1170 - .75 * P(1170))),
                         sill=(KI_WIN[0] - 30, KI_WIN[0] + KI_WIN[2] + 30, KI_SILL - 14)),
               props=dict(bird_sill=(KI_WIN[0] + KI_WIN[2] // 2, KI_SILL - 14), waffle=(1500, round(1170 - .75 * P(1170)) - 8),
                          ceiling_egg=(1450, round(wy(2.7)) - 30)),
               fridge_rect=(KI_FRIDGE - round(.42 * P(SEAM)), round(SEAM - 1.86 * P(SEAM)), round(.84 * P(SEAM)),
                            round(1.86 * P(SEAM)))),
      walk=dict(floor=ROOM_FLOOR, block=[("counter", 110, 1710, 985, 1005), ("fridge", KI_FRIDGE - 95, KI_FRIDGE + 95, 985, 1005),
                                         ("table", round(1500 - 1.1 * P(1170)), round(1500 + 1.1 * P(1170)), 1100, 1175)]))(
    _kitchen)


# =================================================================== BATHROOM
BA_MIRROR = (900, round(wy(1.95)), 200, 170)
BA_HOLE = (1290, round(wy(.98)), 48)              # x, y, r — toothpaste hole in the tiles (+hole)


def _bathroom(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    s = P(SEAM)
    hole = o.get("variant") == "hole"
    rect(f, 0, 0, W, SEAM, "fdf2e4")
    ceiling(f, wy(2.6))
    t0 = wy(1.3)
    tiles(f, 0, t0, W, SEAM, "d6efe6", tw=48, th=48)                   # mint tiled wall to 1.3 m
    for x in range(0, W, 48):
        line(f, ((x, t0), (x, SEAM)), "b5d8cb", 1.5, .8)
    box(f, -8, t0 - 10, W + 16, 14, "ef8a6b", 2, 2)                    # coral tile border
    for j in range(int((t0 - 110) / 70)):                             # wallpaper: dots + tiny bubbles above the tiles
        for k in range(13):
            xx, yy = 40 + k * 190 + (j % 2) * 95, 120 + j * 70
            if j % 2:
                oval(f, xx, yy, 9, 9, "8fd0f0", 1.5, .5)
            else:
                oval(f, xx, yy, 7, 7, "f7d77a", 1, .7, out=False)
    box(f, 1300, wy(2.25), 260, 12, "c98d5a", 3, 2)                   # towel shelf high on the wall
    for k, col in enumerate(("ef8a6b", "fff4dc", "9cbf7a", "f7d77a")):
        box(f, 1310 + k * 62, wy(2.25) - 44, 56, 44, col, 8, 2)
    plant(f, 2230, wy(2.5), .7, 5, "f4a3b4")                          # plant on a wall bracket
    box(f, 2180, wy(2.5), 100, 10, "c98d5a", 3, 2)
    # mirror cabinet over the sink
    mx, my, mw, mh = BA_MIRROR
    box(f, mx - 16, my - 16, mw + 32, mh + 32, "f3e2c6", 10, 2.5)
    grad(f, mx, my, mw, mh, "d9eef5", "b6dbe9")
    for k in range(2):
        line(f, ((mx + 30 + k * 40, my + mh - 24), (mx + 90 + k * 40, my + 24)), "ffffff", 7, .45)
    for k in (-1, 1):                                                 # vanity lights
        oval(f, mx + mw / 2 + k * (mw / 2 + 40), my + 10, 16, 22, "fff3cf", 2)
        L.light("far", mx + mw / 2 + k * (mw / 2 + 40), my + 10, 90, "fff1cf", .5)
    # sink vanity
    vx = mx + mw / 2
    top = SEAM - .86 * s
    cabinets(f, vx - 150, vx + 150, top + 14, SEAM - 6, "fff1dc", doors=2)
    box(f, vx - 165, top, 330, 18, "f4f1ec", 6, 2)
    oval(f, vx, top + 3, 80, 10, "dfe6ea", 2)
    line(f, ((vx, top), (vx, top - 36), (vx + 24, top - 36)), "aab6c2", 6)
    # cup with toothbrushes + soap + towel ring
    box(f, vx - 128, top - 36, 28, 34, "8fd0f0", 5, 2)
    for k, col in enumerate(("ef8a6b", "f7d77a", "9cbf7a")):
        line(f, ((vx - 120 + k * 7, top - 34), (vx - 124 + k * 9, top - 70)), col, 4)
    oval(f, vx + 120, top - 8, 20, 9, "f4a3b4", 2)
    oval(f, 640, wy(1.55), 26, 26, "c9d3dc", 4, out=True)
    box(f, 610, wy(1.55), 60, 120, "ef8a6b", 8, 2)                   # towel
    rect(f, 610, wy(1.55) + 96, 60, 8, "fff4dc")
    # bathtub + shower curtain (right)
    tx0 = 1640
    box(f, tx0, SEAM - .55 * s, 760, .55 * s, "fffdf6", 20, 2.5)
    box(f, tx0 - 10, SEAM - .58 * s, 780, 22, "f4f1ec", 10, 2)
    rod = wy(2.05)
    line(f, ((tx0 - 20, rod), (W + 20, rod)), "aab6c2", 6)
    box(f, tx0 - 30, rod - 14, 16, 28, "aab6c2", 4, 1.5)                # rod wall bracket
    for k in range(9):
        x0 = tx0 + k * 44
        poly(f, [(x0, rod + 2), (x0 + 44, rod + 2), (x0 + 40 + 6 * (k % 2), SEAM - .58 * s - 10), (x0 + 2, SEAM - .58 * s - 10)],
             ("f7d77a" if k % 2 else "ffe9a8"), 1.5)
    for k in range(5):
        oval(f, tx0 + 40 + k * 80, rod + 50 + (k % 2) * 160, 12, 12, "ef8a6b", 1, .7, out=False)
    # small frosted window high left + shelf with bottles + toilet
    box(f, 150, wy(2.3), 200, 130, "fff9ee", 6, 2)
    grad(f, 162, wy(2.3) + 12, 176, 106, "e9f3f6", "cfe4ec")
    box(f, 120, wy(1.35), 260, 12, "c98d5a", 3, 2)
    for k, col in enumerate(("c7b2e0", "8fd0f0", "f4a3b4", "9cbf7a")):
        box(f, 140 + k * 60, wy(1.35) - 40 - (k % 2) * 12, 32, 40 + (k % 2) * 12, col, 6, 1.8)
    tx_ = 250                                                         # toilet (side-ish front view)
    box(f, tx_ - 70, wy(.78), 140, .36 * s, "fffdf6", 8, 2)
    poly(f, [(tx_ - 85, wy(.42)), (tx_ + 85, wy(.42)), (tx_ + 60, SEAM), (tx_ - 60, SEAM)], "fffdf6", 2.5)
    oval(f, tx_, wy(.43), 95, 20, "f4f1ec", 2.5)                      # bowl rim
    oval(f, tx_, wy(.43), 70, 12, "dfe6ea", 1.5)                      # bowl
    box(f, tx_ + 40, wy(.7), 26, 10, "c9d3dc", 3, 1.2)                # flush lever
    box(f, tx_ - 160, wy(.9), 60, 70, "fff4dc", 6, 1.5)               # paper roll on the wall
    oval(f, tx_ - 130, wy(.9) + 35, 22, 22, "fffdf6", 1.5)
    # floor: small hex-ish tiles
    tiles_floor(c, SEAM, "f2e8dc", "e5d6c4", tw=110)
    oval(c, vx, 1150, 260, 50, "c7b2e0", 2)                           # bath mat
    oval(c, vx, 1150, 220, 38, "d6c6ec", 1.5)
    if hole:
        hx, hy, hr = BA_HOLE
        rng = random.Random(9)
        pts = [(hx + math.cos(a) * hr * rng.uniform(.8, 1.15), hy + math.sin(a) * hr * rng.uniform(.8, 1.15))
               for a in [k / 14 * math.tau for k in range(14)]]
        c2 = f
        c2.save(); c2.move_to(*pts[0])
        for p in pts[1:]:
            c2.line_to(*p)
        c2.close_path(); c2.clip()
        grad(c2, hx - hr * 1.3, hy - hr * 1.3, hr * 2.6, hr * 1.0, "7fcdf2", "d9f2f5")      # sky next door
        rect(c2, hx - hr * 1.3, hy - hr * .35, hr * 2.6, hr * .3, "f4a3b4")                 # neighbours' house wall
        grad(c2, hx - hr * 1.3, hy - .05 * hr, hr * 2.6, hr * 1.4, "4fb7e6", "2f9fd6")      # pool water
        rect(c2, hx - hr * 1.3, hy - .1 * hr, hr * 2.6, 9, "fffdf6")                       # white pool coping
        for k in range(4):                                                                 # coping tiles
            line(c2, ((hx - hr + k * 26, hy - .1 * hr), (hx - hr + k * 26, hy - .1 * hr + 9)), "c9d3dc", 1.5)
        for k in range(2):                                                                 # pool ladder rails
            line(c2, ((hx + 14 + k * 18, hy - .1 * hr - 18), (hx + 14 + k * 18, hy + hr * .6)), "c9d3dc", 3)
        for k in range(3):
            line(c2, ((hx - hr + 6 + k * 22, hy + hr * .45 + k * 7), (hx - hr + 26 + k * 22, hy + hr * .45 + k * 7)), "bfeefc", 3)
        c2.restore()
        poly(f, pts, "000000", 3, a=0.0)
        c2.move_to(*pts[0])
        for p in pts[1:]:
            c2.line_to(*p)
        c2.close_path()
        c2.set_source_rgba(*S.I.C("8a7a6a"), 1); c2.set_line_width(5); c2.stroke()
        for a in (.3, 1.4, 2.6, 3.7, 4.9, 5.8):                       # cracks in the tiles
            x1, y1 = hx + math.cos(a) * hr, hy + math.sin(a) * hr
            line(f, ((x1, y1), (x1 + math.cos(a + .3) * 50, y1 + math.sin(a + .3) * 50),
                     (x1 + math.cos(a - .2) * 90, y1 + math.sin(a - .2) * 90)), "8a9a94", 2.5)
        for k in range(7):                                            # tile chips on the vanity + floor
            oval(c, hx - 60 + k * 22, SEAM + 20 + (k % 3) * 9, 8, 5, "d6efe6", 1.5)


stage("bathroom",
      marks=mk(F, dict(sink=(BA_MIRROR[0] + BA_MIRROR[2] // 2, 1080), mirror_side=(BA_MIRROR[0] + BA_MIRROR[2] + 120, 1090),
                       center=(1350, 1120), tub=(1900, 1080), left=(480, 1120)),
               tops=dict(vanity=(BA_MIRROR[0] + BA_MIRROR[2] // 2 - 165, BA_MIRROR[0] + BA_MIRROR[2] // 2 + 165,
                                 round(SEAM - .86 * P(SEAM)))),
               props=dict(toothpaste=(BA_MIRROR[0] + BA_MIRROR[2] // 2 - 60, round(SEAM - .86 * P(SEAM))),
                          hole=BA_HOLE[:2]),
               mirror=BA_MIRROR, hole=BA_HOLE),
      walk=dict(floor=ROOM_FLOOR, block=[("vanity", BA_MIRROR[0] - 65, BA_MIRROR[0] + BA_MIRROR[2] + 65, 985, 1005),
                                         ("toilet", 160, 340, 985, 1005),
                                         ("tub", 1640, 2400, 985, 1005)]))(_bathroom)


# =================================================================== DRIVEWAY (Ben's house front, Dad's car layer)
DW_CAR = (1250, 1150)                              # car ground point (anchor = middle of near ground line)


def _driveway(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    sky(sk, 0, 0, W, 800, "day", seed=21)
    rng = random.Random(8)
    for x, sd in ((-40, 1), (2350, 2)):
        tree_round(f, x, 760, 1.3, sd)
    # Ben's house facade (base 900): porch + front door left, garage right
    base = 900
    s = P(base)
    wall = "f9e2bb"
    rect(f, -40, base - 3.3 * s, 2480, 3.3 * s, wall)
    for y in range(int(base - 3.3 * s) + 20, base, 24):
        line(f, ((-40, y), (2440, y)), dk(wall, .07), 1.5, .7)
    roof_y = base - 3.3 * s
    poly(f, [(-80, roof_y + 10), (2480, roof_y + 10), (2480, roof_y - 230), (1700, roof_y - 380), (900, roof_y - 380),
             (-80, roof_y - 230)], "c8714f", 3)
    for k in range(9):
        line(f, ((-80 + k * 10, roof_y - 230 + k * 26), (2480 - k * 10, roof_y - 230 + k * 26)), dk("c8714f", .1), 1.5, .6)
    box(f, -80, roof_y - 4, 2560, 22, CREAM, 3, 2)
    for dx in (1000, 1480):                                            # two dormers with gable roofs
        box(f, dx - 50, roof_y - 330, 320, 330, wall, 3, 2.5)
        poly(f, [(dx - 80, roof_y - 320), (dx + 110, roof_y - 440), (dx + 300, roof_y - 320)], "b0574a", 3)
        ext_window(f, dx + 20, roof_y - 280, 180, 170, shutters="9cbf7a")
    # porch + door
    house_door(f, 360, base - .35 * s, s, "ef8a6b")
    for k in range(3):
        box(f, 220 - k * 18, base - .35 * s + k * .117 * s, 280 + k * 36, .117 * s + 2, "e6d3b8", 3, 2)
    box(f, 140, base - .35 * s, 440, .35 * s, "e6d3b8", 3, 2)          # porch deck the columns stand on
    for xx in (170, 550):
        box(f, xx - 10, base - 3.2 * s, 20, 2.85 * s, CREAM, 3, 2)
    ext_window(f, 640, base - 2.3 * s, 1.3 * s, 1.15 * s, shutters="9cbf7a")
    # garage door (2.4 m tall) behind the car
    gx0, gx1 = 1000, 1000 + 4.6 * s
    box(f, gx0 - 14, base - 2.4 * s - 14, gx1 - gx0 + 28, 2.4 * s + 14, CREAM, 3, 2)
    for k in range(5):
        box(f, gx0, base - 2.4 * s + k * .48 * s, gx1 - gx0, .48 * s, "f3ece0", 2, 2)
    for k in range(4):
        box(f, gx0 + 30 + k * (gx1 - gx0 - 60) / 4, base - 2.4 * s + 20, (gx1 - gx0 - 60) / 4 - 16, .48 * s - 40, "cfe8f2",
            3, 1.5)
    oval(f, gx1 + 60, base - 2.0 * s, 16, 20, "fff3cf", 2)             # porch lamp
    ext_window(f, 2050, base - 2.3 * s, 1.3 * s, 1.15 * s, shutters="9cbf7a")
    hedge(f, 560, 980, base + 6, .7 * s, "7aa35c", 3)
    hedge(f, 1950, 2440, base + 6, .7 * s, "7aa35c", 4)
    asset(FLOWERS, f, 760, base + 4, 1, None, s * .9)
    # ground: lawn + driveway concrete toward the camera + sidewalk + kerb
    lawn(c, base, "b6d77a", "8cbf5c", seed=6, tufts=40)
    poly(c, [(gx0 - 20, base), (gx1 + 20, base), (gx1 + 380, 1350), (gx0 - 380, 1350)], "e6e0d6", 2.5)
    for k in range(1, 4):
        yy = base + (1350 - base) * k / 4
        u = (yy - base) / (1350 - base)
        line(c, ((gx0 - 20 - 360 * u, yy), (gx1 + 20 + 360 * u, yy)), "cbc3b8", 2)
    poly(c, [(130, base), (590, base), (540, 1350), (80, 1350)], "e6d3b8", 2)          # path to the porch
    rect(c, 0, 1270, W, 80, "d9d2c6")                                                  # sidewalk
    line(c, ((0, 1270), (W, 1270)), "bdb4a6", 3)
    mx_, mg = 2260, 1262                                               # house mailbox on a wooden post (1.1 m)
    ms = P(mg)
    box(c, mx_ - .05 * ms, mg - 1.0 * ms, .1 * ms, 1.0 * ms, "a9714a", 3, 2)
    box(c, mx_ - .26 * ms, mg - 1.22 * ms, .52 * ms, .24 * ms, "fff4dc", 18, 2.5)
    box(c, mx_ + .2 * ms, mg - 1.3 * ms, .04 * ms, .2 * ms, "d9503f", 2, 1.5)
    label(c, "12", mx_ - .02 * ms, mg - 1.06 * ms, 26, "a9714a")
    plant(c, 140, base + 40, 1.1, 4, "c8714f")
    # Dad's car (separate layer — it is lifted in a shot)
    car = L.layer("car")
    asset(SEDAN, car, DW_CAR[0], DW_CAR[1], -1, dict(colour="red"), P(DW_CAR[1]))


stage("driveway",
      marks=mk(1150, dict(car_side=(1250, 1180), porch=(360, 912), path=(330, 1120), lawn_l=(470, 1160), lawn_r=(2100, 1170),
                          garage=(1500, 960), behind_car=(900, 1066), sidewalk=(1800, 1310)),
               props=dict(car=DW_CAR, car_door=(DW_CAR[0] - 120, DW_CAR[1] - 150)),
               car_len=round(4.7 * P(DW_CAR[1]))),
      walk=dict(floor=[rc(-50, 2450, 905, 1400)], block=[("car", 640, 1860, 1080, 1152)]))(_driveway)


# =================================================================== HALL + STAIRS
HA_DOORS = (1200, 1720)                         # interior doors on the back wall (centres)


def handle(c, x, y, bent=False, missing=False):
    if missing:
        oval(c, x, y, 9, 9, "6a5446", 1.5)
        line(c, ((x - 8, y + 8), (x + 10, y - 10)), "8a6a55", 1.5, .6)
        return
    oval(c, x, y, 12, 12, "c7962f", 2)
    line(c, ((x, y), (x - 34, y + (14 if bent else 0))), "e0b448", 8)


def _hall(L, o):
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    s = P(SEAM)
    bent = o.get("variant") == "bent"
    grad(f, 0, 0, W, SEAM, "f9e1c8", "f3d3b2")
    w0 = wy(.9)
    rect(f, 0, w0, W, SEAM - w0, "f2c9a0")                             # wainscot to 0.9 m
    box(f, -8, w0 - 8, W + 16, 14, CREAM, 2, 2)
    for k in range(14):
        box(f, k * 175 + 20, w0 + 22, 135, SEAM - w0 - 60, lt("f2c9a0", .12), 5, 1.5)
    ceiling(f, wy(2.7))
    # staircase rising to the upper left: treads + stringer + banister
    n_st = 12
    rise, run = .18 * s, .26 * s
    x0, y0 = 980, SEAM
    pts = [(x0 - k * run, y0 - k * rise) for k in range(n_st + 1)]
    poly(f, [(x0 + 30, y0), *[(px, py) for px, py in pts], (-10, pts[-1][1]), (-10, y0)], "e9c59c", 2.5)
    for k in range(3):                                                # panelling on the stair wall
        box(f, 40 + k * 150, pts[-1][1] + 120, 110, SEAM - pts[-1][1] - 170, lt("e9c59c", .12), 5, 1.5)
    lx = pts[-1][0]                                                   # upper landing: slab + balusters + rail
    box(f, -10, pts[-1][1] - 4, lx + 20, 30, "c98d5a", 3, 2)
    for bx in range(10, int(lx), 46):
        line(f, ((bx, pts[-1][1] - 4), (bx, pts[-1][1] - .9 * s)), "fffaf0", 7)
    line(f, ((-10, pts[-1][1] - .9 * s), (lx + 20, pts[-1][1] - .9 * s)), "a9714a", 14)
    line(f, ((-10, pts[-1][1] - .9 * s), (lx + 20, pts[-1][1] - .9 * s)), "c98d5a", 8)
    for k in range(n_st):
        px, py = pts[k]
        box(f, px - run - 4, py - rise, run + 34, 14, "c98d5a", 2, 2)            # tread nose
        rect(f, px - run, py - rise + 14, run + 30, rise - 14, "fff1dc")           # riser
    # banister: posts + rail (bent variant: rail kinked)
    rail = [(x0 + 40, y0 - .9 * s - 30), (pts[-1][0] + 20, pts[-1][1] - .9 * s)]
    rl = [rail[0], ((rail[0][0] + rail[1][0]) / 2 + 30, (rail[0][1] + rail[1][1]) / 2 + 170), rail[1]] if bent else rail

    def rail_y(x):
        for (ax_, ay_), (bx_, by_) in zip(rl, rl[1:]):
            if bx_ <= x <= ax_:
                return ay_ + (x - ax_) * (by_ - ay_) / (bx_ - ax_)
        return rl[-1][1]
    for k in range(0, n_st + 1, 1):
        px, py = pts[k]
        line(f, ((px + 10, py - rise * .2), (px + 10, rail_y(px + 10) - 4)), "fffaf0", 7)
    box(f, x0 + 22, y0 - 1.05 * s, 40, 1.05 * s, "a9714a", 5, 2.5)                  # newel post
    oval(f, x0 + 42, y0 - 1.07 * s, 26, 14, "c98d5a", 2)
    if bent:
        line(f, rl, "a9714a", 16)
        line(f, rl, "c98d5a", 9)
    else:
        line(f, rail, "a9714a", 16)
        line(f, rail, "c98d5a", 9)
    # interior doors with handles (bent variant: handles gone)
    for i, dxc in enumerate(HA_DOORS):
        w, h = .9 * s, 2.1 * s
        box(f, dxc - w / 2 - 14, SEAM - h - 14, w + 28, h + 14, CREAM, 3, 2)
        box(f, dxc - w / 2, SEAM - h, w, h, "ffffff" if i else "fdf6ea", 3, 2.5)
        for r in range(2):
            box(f, dxc - w / 2 + 22, SEAM - h + 24 + r * h * .48, w - 44, h * .42, "f7efe2", 4, 1.5)
        handle(f, dxc + w / 2 - 34, SEAM - h * .47, missing=bent)
    # photos up the stair wall + coat hooks + shoe rack + front door (right)
    for k, fx in enumerate((470, 660, 850)):                          # photos up the stair wall, above the rail
        ry = rail[0][1] + (fx + 55 - rail[0][0]) * (rail[1][1] - rail[0][1]) / (rail[1][0] - rail[0][0])
        wall_frame(f, fx, ry - 200, 110, 90, ("family", "landscape", "abstract")[k], k)
    wall_frame(f, 1390, wy(1.75), 120, 96, "family", 5)
    ax, aw = 1460, 300                                                # tall stairwell window (arched top)
    box(f, ax - aw / 2 - 14, wy(3.55) - 14, aw + 28, wy(2.35) - wy(3.55) + 28, CREAM, aw / 2, 2.5)
    I_ = S.I
    I_.rrect(f, ax - aw / 2, wy(3.55), aw, wy(2.35) - wy(3.55), aw / 2 - 8)
    f.save(); f.clip()
    grad(f, ax - aw / 2, wy(3.55), aw, wy(2.35) - wy(3.55), "8fd0f0", "e3f4f6")
    tree_round(f, ax + 60, wy(2.35) + 40, .9, 3)
    f.restore()
    line(f, ((ax, wy(3.55)), (ax, wy(2.35))), CREAM, 8)
    line(f, ((ax - aw / 2, wy(2.95)), (ax + aw / 2, wy(2.95))), CREAM, 7)

    hk = wy(1.7)
    line(f, ((1880, hk), (2050, hk)), "a9714a", 8)
    for k, col in enumerate(("ef8a6b", "f7d77a", "c7b2e0")):
        oval(f, 1900 + k * 60, hk + 6, 7, 7, "c7962f", 1.5)
        poly(f, [(1890 + k * 60, hk + 14), (1912 + k * 60, hk + 14), (1930 + k * 60, hk + 190), (1875 + k * 60, hk + 190)],
             col, 2)
    box(f, 1870, SEAM - .45 * s, 200, .45 * s, "c98d5a", 4, 2)
    for k in range(3):
        oval(f, 1900 + k * 60, SEAM - .45 * s - 8, 22, 10, ("fffdf6", "ef8a6b", "9cbf7a")[k], 1.5)
    house_door(f, 2250, SEAM, s * .98, "ef8a6b", knob=False)
    handle(f, 2250 + .36 * .95 * s * .98, SEAM - 1.0 * s, missing=bent)
    for xx in (1960,):                                                # wall sconce
        box(f, xx - 8, wy(2.2), 16, 30, "c7962f", 4, 1.5)
        oval(f, xx, wy(2.2) - 12, 22, 18, "fff3cf", 2)
    # floor + runner rug
    grad(c, 0, SEAM, W, H - SEAM, "dcae80", "c4946c")
    floor_lines(c, SEAM, H, "b88760", step=150, k=.62, rows=(1040, 1100, 1180, 1280))
    def fx(X, y):                                                     # floor_lines perspective: X = x at the bottom edge
        u = (y - SEAM) / (H - SEAM)
        return 1200 + (X - 1200) * (.62 + .38 * u)
    for (X0, X1, y0, y1, col) in ((1250, 2250, SEAM + 20, 1300, "ef8a6b"), (1300, 2200, SEAM + 40, 1270, "f7c3a0")):
        poly(c, [(fx(X0, y0), y0), (fx(X1, y0), y0), (fx(X1, y1), y1), (fx(X0, y1), y1)], col, 2.5)


stage("hall",
      marks=mk(F, dict(stairs_foot=(1060, 1060), door1=(HA_DOORS[0], 1040), door2=(HA_DOORS[1], 1040), center=(1500, 1150),
                       front_door=(2250, 1050), left=(500, 1150)),
               props=dict(handle1=(round(HA_DOORS[0] + .45 * P(SEAM) - 34), round(SEAM - 2.1 * P(SEAM) * .47)),
                          handle2=(round(HA_DOORS[1] + .45 * P(SEAM) - 34), round(SEAM - 2.1 * P(SEAM) * .47)),
                          rail_mid=(640, 560), shoe_rack=(1970, round(SEAM - .45 * P(SEAM))))),
      walk=dict(floor=ROOM_FLOOR, block=[("stairs", 0, 1020, 985, 1005), ("shoe_rack", 1870, 2070, 985, 1005)]))(_hall)


# =================================================================== NIGHT YARD (Ben's backyard: steel-beam tent)
NY_WIN = (300, 380, 480, 320)                    # lit kitchen window (x, y, w, h) — family drawn by shots, clip here
NY_TENT = (1560, 1130)                           # tent front centre on the lawn


def window_frame(c, rect_=NY_WIN):
    """Redraw the kitchen window mullions + sill over people drawn inside it."""
    x, y, w, h = rect_
    line(c, ((x + w / 2, y), (x + w / 2, y + h)), "c9b8a0", 12)
    line(c, ((x, y + h * .4), (x + w, y + h * .4)), "c9b8a0", 10)
    box(c, x - 12, y - 12, w + 24, h + 24, "c9b8a0", 4, 3, a=0)
    c.rectangle(x - 6, y - 6, w + 12, h + 12)
    c.set_source_rgba(*S.I.C("b8a68e"), 1); c.set_line_width(12); c.stroke()
    box(c, x - 30, y + h + 6, w + 60, 22, "b8a68e", 3, 2.5)


def ibeam(c, x0, y0, x1, y1, w=26, col="8f9aa8"):
    """Steel I-beam seen from the side between two points."""
    a = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(a) * w / 2, math.cos(a) * w / 2
    poly(c, [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], col, 2.5)
    line(c, ((x0 + nx * .45, y0 + ny * .45), (x1 + nx * .45, y1 + ny * .45)), dk(col, .2), 2)
    line(c, ((x0 - nx * .45, y0 - ny * .45), (x1 - nx * .45, y1 - ny * .45)), dk(col, .2), 2)
    for k in range(1, 6):
        u = k / 6
        oval(c, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, 3, 3, dk(col, .3), 1, out=False)


def _night_yard(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    sky(sk, 0, 0, W, 900, "night", seed=31, sun=(1900, 170, 44))
    rng = random.Random(12)
    house_row(f, 690, rng, hmin=120, hmax=170, lit=.35, cols=("4a5684", "56608e", "3f4a78"), roofs=("2c3462", "34306a"))
    for x, sd in ((1250, 1), (2250, 2)):
        tree_round(f, x, 760, 1.1, sd, cols=("2f4a52", "3a5a5e", "28424c"))
    # Ben's house back wall (left) with the lit kitchen window
    s = P(880)
    house_back(f, -40, 1080, 880, 880 - 3.1 * s, "4e5784", "2c3462", "6a6f98")
    wx, wy, ww, wh = NY_WIN
    grad(f, wx, wy, ww, wh, "ffe1a0", "ffc27a")                        # warm kitchen inside
    rect(f, wx, wy + wh * .55, ww, wh * .45, "f6b06a")
    oval(f, wx + ww / 2, wy + 30, 60, 18, "fff3cf", 2)                  # pendant lamp
    line(f, ((wx + ww / 2, wy), (wx + ww / 2, wy + 14)), "6a5a50", 3)
    box(f, wx + 40, wy + wh * .74, ww - 80, 20, "c98d5a", 3, 2)        # kitchen table edge (family sits behind it)
    window_frame(f)
    f.save(); f.set_operator(S.cairo.OPERATOR_ADD)
    halo(f, wx + ww / 2, wy + wh / 2, ww * .85, wh * .9, "8a5a20", .5)    # soft warm glow round the window
    f.restore()
    house_door(f, 960, 880, s, "5a4a6a", glass=True, glass_col="3a3f6a")
    oval(f, 960 - .75 * s, 880 - 2.0 * s, 14, 18, "ffe7a8", 2)          # porch lamp (lit), on the wall left of the door
    halo(f, 960 - .75 * s, 880 - 2.0 * s, 90, 80, "ffd27a", .35)
    wood_fence(f, 1080, 2440, 860, P(860), "4a4a6e", 1.8)
    lawn(c, 860, "2f5a4e", "1f4040", seed=9, tufts=50)
    # light pool on the grass under the window
    halo(c, wx + ww / 2 + 60, 1010, 420, 110, "ffc879", .22)
    # steel-beam A-frame tent, 3/4 view: front triangle opening (dark, sleeping bag inside), right side = riveted steel
    # sheets on I-beam rafters running back to a rear A-frame, ridge beam on top
    tx, tg = NY_TENT
    c_mid, c = c, L.layer("tent")                                    # tent = layer: lo_fx.steel_tent on "night_yard+notent"
    st = P(tg)
    hw, ht = 1.15 * st, 1.6 * st                                     # half width, height of the front A
    dx_, dy_ = .9 * st, -.32 * st                                    # depth offset to the rear frame (back-right)
    fl_, fr_, fa = (tx - hw, tg), (tx + hw, tg), (tx, tg - ht)
    rl, rr, ra = (fl_[0] + dx_, tg + dy_), (fr_[0] + dx_, tg + dy_), (fa[0] + dx_, fa[1] + dy_)
    poly(c, [fa, ra, rr, fr_], "7a8496", 2.5)                         # right roof: steel sheets
    for k in range(1, 6):
        u = k / 6
        line(c, ((fa[0] + (fr_[0] - fa[0]) * u, fa[1] + (fr_[1] - fa[1]) * u),
                 (ra[0] + (rr[0] - ra[0]) * u, ra[1] + (rr[1] - ra[1]) * u)), "5e687c", 2)
    for k in range(1, 4):                                            # sheet seams + rivets
        u = k / 4
        p0 = (fa[0] + (ra[0] - fa[0]) * u, fa[1] + (ra[1] - fa[1]) * u)
        p1 = (fr_[0] + (rr[0] - fr_[0]) * u, fr_[1] + (rr[1] - fr_[1]) * u)
        line(c, (p0, p1), "4e586c", 3)
    poly(c, [fl_, fa, fr_], "1a2038", 2)                              # dark opening
    poly(c, [(fl_[0] + 30, tg - 4), (fr_[0] - 30, tg - 4), (fr_[0] - 10 + dx_ * .6, tg + dy_ * .6),
             (fl_[0] + 40 + dx_ * .6, tg + dy_ * .6)], "2a3050", 0, 1, out=False)             # tent floor inside
    oval(c, tx + .25 * st, tg - 26, .85 * st, .13 * st, "c8714f", 2)                          # sleeping bag
    oval(c, tx - .55 * st, tg - 40, .2 * st, .1 * st, "fff4dc", 2)                            # pillow
    ibeam(c, fa[0], fa[1], ra[0], ra[1], 26, "8f9aa8")                                        # ridge beam
    for p_, q_ in ((fa, fl_), (fa, fr_)):                                                    # front A-frame
        ibeam(c, p_[0], p_[1], q_[0], q_[1], 30, "8f9aa8")
    ibeam(c, ra[0], ra[1], rr[0], rr[1], 24, "7f8a9a")                                       # rear rafter (visible one)
    for xx, yy in (fl_, fr_, rr):
        box(c, xx - 24, yy - 12, 48, 14, "5e687c", 2, 2)                                     # bolt plates
    c = c_mid
    # lantern beside the tent + bucket + toolbox
    box(c, tx - 1.6 * st, tg - 60, 34, 50, "c7962f", 6, 2)
    oval(c, tx - 1.6 * st + 17, tg - 40, 12, 14, "fff3cf", 1.5)
    halo(c, tx - 1.6 * st + 17, tg - 40, 110, 90, "ffd27a", .35)
    for k, (bx, by, r) in enumerate(((2280, 1190, 90), (2370, 1170, 70), (2190, 1200, 60))):   # dark night bushes
        oval(c, bx, by - r * .6, r, r * .75, ("2c4a48", "35524e", "28423f")[k], 2)
    for k in range(3):                                               # watering can + two flower pots by the wall
        box(c, 1110 + k * 70, 900 - (k % 2) * 6, 50, 44, ("6a4a5a", "5a5a7a", "6a4a5a")[k], 6, 2)
        for j in range(3):
            oval(c, 1122 + k * 70 + j * 13, 894 - (k % 2) * 6, 9, 12, "35524e", 1.5)


stage("night_yard",
      marks=mk(1130, dict(tent=(NY_TENT[0] - 40, 1150), tent_lie=(NY_TENT[0], NY_TENT[1] - 22), yard=(900, 1180),
                          window_look=(700, 1060), fence=(1700, 900)),
               props=dict(lantern=(round(NY_TENT[0] - 1.6 * P(1130) + 17), 1090), palm=(NY_TENT[0] - 60, 1100)),
               window=NY_WIN, window_family_floor=NY_WIN[1] + NY_WIN[3] + 60,
               sleep=dict(head=(round(NY_TENT[0] - .55 * P(1130)), NY_TENT[1] - 40),
                          feet=(round(NY_TENT[0] + 1.05 * P(1130)), NY_TENT[1] - 26))),
      walk=dict(floor=[rc(-50, 2450, 880, 1400)], block=[("tent", round(NY_TENT[0] - 1.15 * P(1130)), round(NY_TENT[0] + 2.05 * P(1130)),
                                                             round(NY_TENT[1] - .32 * P(1130)), NY_TENT[1] + 2)]),
      tod="night", native=True)(_night_yard)
