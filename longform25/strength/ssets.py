"""stats sets: subway station (cold open), festival bridge at dusk (climax). World 2400x1350, people stand at y 1080–1130.
Story objects that move or break (the falling departure board, bridge cables, fireworks) are drawn SHARP in slib.py, not here."""
from sets import SETS, MID, FLOOR, _wood_floor, _window, _clock, _frame_pic, _plant
from fsets import _grad, _sign, _clouds, _tree, _pine, _rain, _houses
from rlib import *


def _tiles(c, x0, y0, x1, y1, col="e8e2d2", tw_=46, th=30, grout=(0, 0, 0, .08)):
    c.rectangle(x0, y0, x1 - x0, y1 - y0); fill(c, C(col))
    y = y0
    while y < y1: line(c, [(x0, y), (x1, y)], grout, 2); y += th
    k = 0; y = y0
    while y < y1:
        x = x0 + (tw_ / 2 if k % 2 else 0)
        while x < x1: line(c, [(x, y), (x, min(y + th, y1))], grout, 2); x += tw_
        y += th; k += 1


def _poster(c, x, y, w, h, bg, title, sub, art=0):
    c.new_path(); rrect(c, x - 8, y - 8, w + 16, h + 16, 6); fill(c, C("2a2a30"))
    _grad(c, x, y, w, h, bg, mix_hex(bg, "000000", .35))
    r = random.Random(art)
    if art % 3 == 0:                                                    # sneaker ad: big shoe
        c.new_path(); ell(c, x + w * .5, y + h * .5, w * .32, h * .14, -.2); fill(c, (1, 1, 1, .9)); c.new_path(); ell(c, x + w * .42, y + h * .44, w * .12, h * .08); fill(c, C("e84a3a"))
    elif art % 3 == 1:                                                  # phone ad
        c.new_path(); rrect(c, x + w * .38, y + h * .18, w * .24, h * .5, 10); fill(c, C("1a1a20")); c.rectangle(x + w * .4, y + h * .22, w * .2, h * .42); fill(c, C("7ad0ff"))
    else:                                                               # city / travel ad
        for k in range(6): c.rectangle(x + w * (.1 + k * .14), y + h * (.7 - r.uniform(.15, .45)), w * .11, h); fill(c, (1, 1, 1, .25))
        c.new_path(); c.arc(x + w * .75, y + h * .25, w * .1, 0, 7); fill(c, C("ffd24a"))
    c.save(); c.rectangle(x, y, w, h); c.clip()
    font(c, w * .11); text(c, title, x + w * .08, y + h * .86, (1, 1, 1)); font(c, w * .055); text(c, sub, x + w * .08, y + h * .94, (1, 1, 1, .8)); c.restore()


def mix_hex(a, b, t):
    ca, cb = C(a), C(b); return "".join(f"{int(255 * (ca[i] * (1 - t) + cb[i] * t)):02x}" for i in range(3))


def subway(c, w, h):
    """underground platform seen from the track side: tiled wall with a coloured band and station name, ads, route map, clock,
    columns, benches, bins, vending machine, stairs + escalator on the left, fluorescent strips, yellow edge line, track pit."""
    _grad(c, 0, 0, w, 260, "3a3e46", "4a4e58")                                       # ceiling
    for k in range(9):                                                              # ceiling beams + lamps
        x = 80 + k * 290; c.rectangle(x - 6, 0, 12, 260); fill(c, C("2c3038"))
        c.new_path(); rrect(c, x + 40, 205, 190, 22, 8); fill(c, C("f4f6ff")); glow(c, x + 135, 220, 220, "eef2ff", .25)
    _tiles(c, 0, 260, w, 1000, "e6e0cf")
    c.rectangle(0, 470, w, 70); fill(c, C("2a7ac8")); c.rectangle(0, 540, w, 10); fill(c, C("1e5a98"))      # blue band
    for x0 in (420, 1480):                                                          # station name on the band
        c.new_path(); rrect(c, x0, 478, 420, 54, 8); fill(c, C("f4f4f4")); font(c, 40); text(c, "CENTRAL", x0 + 28, 520, C("1e3a6a"))
        c.new_path(); c.arc(x0 + 372, 505, 20, 0, 7); fill(c, C("e84a3a")); font(c, 24); text(c, "3", x0 + 364, 514, (1, 1, 1))
    _poster(c, 980, 610, 260, 330, "e8603a", "FAST.", "run the city", 0)
    _poster(c, 1960, 610, 260, 330, "4a5ad8", "NEW X9", "see more", 1)
    _poster(c, 140, 640, 230, 300, "2aa88a", "VISIT", "the coast", 2)
    # route map
    c.new_path(); rrect(c, 1290, 640, 520, 250, 10); fill(c, C("f6f6f2")); c.new_path(); rrect(c, 1290, 640, 520, 44, 10); fill(c, C("2a7ac8"))
    font(c, 26); text(c, "LINE 3  ·  ROUTE MAP", 1310, 672, (1, 1, 1))
    for k, (col, dy) in enumerate((("e84a3a", 0), ("2a7ac8", 50), ("3ab06a", 100))):
        pts = [(1320 + j * 60, 730 + dy + (20 if j % 3 == 1 else 0)) for j in range(8)]; line(c, pts, C(col), 9)
        for p in pts: c.new_path(); c.arc(*p, 8, 0, 7); fill(c, (1, 1, 1)); c.new_path(); c.arc(*p, 8, 0, 7); c.set_source_rgb(*C(col)); c.set_line_width(3); c.stroke()
    _clock(c, 1850, 380, 46, (8, 14))
    # columns (riveted steel)
    for x in (360, 900, 1440, 1980):
        c.rectangle(x - 34, 250, 68, 840); fill(c, C("5a6a7a")); c.rectangle(x - 34, 250, 18, 840); fill(c, C("6e8090")); c.rectangle(x + 16, 250, 18, 840); fill(c, C("4a5866"))
        for y in range(300, 1080, 90): c.new_path(); c.arc(x, y, 5, 0, 7); fill(c, C("3a4654"))
    # stairs + escalator on the far left
    for k in range(10):
        c.rectangle(0, 620 + k * 46, 260 - k * 22, 46); fill(c, C("8a8e96") if k % 2 else C("9a9ea6"))
    line(c, [(0, 560), (270, 1000)], C("c8ccd4"), 10); line(c, [(0, 590), (280, 1050)], C("2a2e34"), 8)
    # floor (platform)
    c.rectangle(0, 1000, w, 160); fill(c, C("a8a49c"))
    for x in range(0, w, 120): line(c, [(x, 1000), (x - 40, 1160)], (0, 0, 0, .06), 2)
    c.rectangle(0, 1150, w, 22); fill(c, C("f2c63a"))                                # yellow tactile edge
    for x in range(0, w, 24): c.new_path(); c.arc(x + 12, 1161, 4, 0, 7); fill(c, C("d8aa2a"))
    c.rectangle(0, 1172, w, 14); fill(c, C("e8e4dc"))
    # track pit
    _grad(c, 0, 1186, w, h - 1186, "2a2826", "141312")
    for x in range(0, w, 70): c.rectangle(x, 1250, 44, 22); fill(c, C("4a3e34"))         # sleepers
    for y in (1244, 1300): c.rectangle(0, y, w, 10); fill(c, C("9aa0a8")); c.rectangle(0, y, w, 3); fill(c, C("d8dce4"))
    # benches, bins, vending machine against the wall (behind the walking line)
    for x in (560, 1640):
        c.rectangle(x, 930, 220, 18); fill(c, C("c86a3a")); c.rectangle(x, 900, 220, 14); fill(c, C("c86a3a"))
        for lx in (x + 16, x + 190): c.rectangle(lx, 948, 14, 52); fill(c, C("3a3e46"))
    for x in (800, 2240):
        c.new_path(); rrect(c, x, 900, 70, 100, 10); fill(c, C("3a4a5a")); c.rectangle(x - 4, 892, 78, 14); fill(c, C("2a3440"))
    c.new_path(); rrect(c, 2080, 760, 140, 240, 10); fill(c, C("d83a3a")); c.rectangle(2096, 780, 108, 140); fill(c, C("1e2430"))
    for k in range(4):
        for j in range(3): c.rectangle(2104 + j * 34, 790 + k * 32, 26, 24); fill(c, C(["ffd24a", "7ad0ff", "8aff9a", "ff8a5a"][(k + j) % 4]))
    _sign(c, 1040, 300, 320, 60, "EXIT ↑  STREET", "2a9a5a", "ffffff", 30)


def bridge(c, w, h):
    """old steel suspension bridge over a river at dusk, festival lights, city skyline behind. Deck walking line y 1100."""
    _grad(c, 0, 0, w, 700, "2a2e5a", "e8906a")                                       # dusk sky
    for k in range(40):
        r = random.Random(k); c.new_path(); c.arc(r.uniform(0, w), r.uniform(0, 300), r.uniform(1, 2.5), 0, 7); fill(c, (1, 1, 1, .5))
    r = random.Random(4)
    for k in range(28):                                                             # skyline with lit windows
        bx = k * 90 - 20; bh = r.uniform(140, 420); c.rectangle(bx, 760 - bh, 84, bh); fill(c, C(r.choice(["2a2e48", "343858", "3a3a5e"])))
        for yy in range(int(780 - bh), 740, 26):
            for xx in range(int(bx + 10), int(bx + 76), 20):
                if r.random() < .45: c.rectangle(xx, yy, 10, 14); fill(c, C("ffd88a"), .8)
    _grad(c, 0, 760, w, h - 760, "3a4a7a", "1e2a48")                                 # river
    for k in range(60):
        rr = random.Random(k + 9); x = rr.uniform(0, w); y = rr.uniform(800, 1340); line(c, [(x, y), (x + rr.uniform(30, 90), y)], (1, .8, .6, .25), 3)
    # towers
    for tx in (520, 1880):
        c.rectangle(tx - 50, 240, 100, 860); fill(c, C("7a3a2a")); c.rectangle(tx - 50, 240, 30, 860); fill(c, C("8e4a36"))
        for y in (300, 520, 760): c.rectangle(tx - 62, y, 124, 30); fill(c, C("5a2a1e"))
        c.new_path(); rrect(c, tx - 30, 340, 60, 140, 30); fill(c, C("3a1a12"))
    # main cables + hangers
    def cab(x): return 270 + ((x - 1200) / 680) ** 2 * 0 + (abs(x - 1200) < 680) * (1 - ((x - 1200) / 680) ** 2) * 0
    pts = []
    for k in range(0, 61):
        x = 520 + k * (1360 / 60); q = (x - 1200) / 680; pts.append((x, 250 + 520 * (1 - q * q)))
    line(c, [(0, 900)] + [(520, 250)], C("3a2a2a"), 10); line(c, pts, C("3a2a2a"), 10); line(c, [(1880, 250), (w, 900)], C("3a2a2a"), 10)
    for k, (x, y) in enumerate(pts[1:-1]):
        if k % 3 == 0: line(c, [(x, y), (x, 1010)], C("4a3a3a"), 4)
    # lights along the cable
    for k, (x, y) in enumerate(pts):
        if k % 2 == 0: glow(c, x, y + 10, 30, "ffd88a", .7); c.new_path(); c.arc(x, y + 10, 5, 0, 7); fill(c, C("fff2c0"))
    # deck
    c.rectangle(0, 1010, w, 30); fill(c, C("6a5a52")); c.rectangle(0, 1040, w, 90); fill(c, C("8a8078"))
    for x in range(0, w, 60): c.rectangle(x, 960, 8, 50); fill(c, C("4a3a3a"))           # back railing
    c.rectangle(0, 955, w, 10); fill(c, C("4a3a3a"))
    c.rectangle(0, 1130, w, 46); fill(c, C("5a4a44"))                                # deck edge girder
    for x in range(0, w, 80): line(c, [(x, 1176), (x + 40, 1230), (x + 80, 1176)], C("4a3a34"), 6)
    c.rectangle(0, 1228, w, 14); fill(c, C("4a3a34"))
    # festival bunting + stalls on the back side
    for k in range(24):
        x = k * 100; c.new_path(); c.move_to(x, 930); c.line_to(x + 50, 930); c.line_to(x + 25, 965); c.close_path(); fill(c, C(["e84a3a", "ffd24a", "3ab0e8", "8ae84a"][k % 4]))
    line(c, [(0, 928), (w, 928)], C("2a2a2a"), 3)


SETS.update(subway=subway, bridge=bridge)


def gym_empty(c, w, h):
    """the school gym after hours: empty folded bleachers, basketball hoop, banners, ball cart, stacked mats, dim light"""
    c.rectangle(0, 0, w, h); fill(c, C("5a5048"))
    for x in range(0, w, 300):
        c.rectangle(x + 40, 60, 220, 120); fill(c, C("e0a86a")); line(c, [(x + 150, 60), (x + 150, 180)], C("4a4038"), 8)   # sunset light
    for k in range(5):                                                     # folded bleachers (empty)
        y = 420 + k * 100; c.rectangle(200, y, 2000, 90); fill(c, C("7a6a58") if k % 2 else C("6a5a4a")); c.rectangle(200, y, 2000, 10); fill(c, C("8a7a66"))
    for k, (bx, col, t) in enumerate(((180, "c83a3a", "GO TIGERS"), (2000, "3a6ac8", "CITY CHAMPS 1985"))):
        c.rectangle(bx, 220, 300, 90); fill(c, C(col)); font(c, 30); e = c.text_extents(t); c.set_source_rgb(1, 1, 1); c.move_to(bx + 150 - e.x_advance / 2, 278); c.show_text(t)
    c.rectangle(1000, 140, 400, 140); fill(c, C("1a1a1e")); font(c, 56); text(c, "HOME 00", 1060, 230, C("ff5a3a"))
    c.rectangle(0, 930, w, 160); fill(c, C("3a3a40"))
    c.rectangle(80, 860, 300, 70); fill(c, C("3a6ac8")); c.rectangle(80, 800, 300, 60); fill(c, C("c83a3a"))     # stacked mats
    c.new_path(); rrect(c, 1900, 840, 220, 120, 10); c.set_source_rgb(.3, .3, .35); c.set_line_width(6); c.stroke()  # ball cart
    for k in range(5): c.new_path(); c.arc(1930 + k * 40, 850, 22, 0, 7); fill(c, C("e8803a"))
    _wood_floor(c, w, h, FLOOR, C("c8964e"), plank=140)
    line(c, [(0, FLOOR + 60), (w, FLOOR + 60)], C("e8e0d0"), 5)
    for gx in (110, 2290): glow(c, gx, 360, 380, "ffd8a8", .2)


SETS["gym_empty"] = gym_empty


def _hills(c, w, y, col, amp=80, seed=1, n=6):
    r = random.Random(seed); c.new_path(); c.move_to(0, y)
    for k in range(n + 1): c.curve_to(k * w / n - w / n / 2, y - amp * r.uniform(.5, 1.2), k * w / n - w / n / 4, y - amp * r.uniform(.6, 1.3), k * w / n, y)
    c.line_to(w, 1350); c.line_to(0, 1350); c.close_path(); fill(c, C(col))


def _palm(c, x, y, s=1.):
    c.new_path(); c.move_to(x - 10 * s, y); c.curve_to(x - 20 * s, y - 200 * s, x + 20 * s, y - 300 * s, x + 30 * s, y - 380 * s); c.set_source_rgb(*C("8a6a44")); c.set_line_width(22 * s); c.stroke()
    for k in range(7):
        a = -math.pi / 2 + (k - 3) * .45; tx, ty = x + 30 * s, y - 380 * s
        c.new_path(); c.move_to(tx, ty); c.curve_to(tx + math.cos(a) * 80 * s, ty + math.sin(a) * 80 * s - 30 * s, tx + math.cos(a) * 150 * s, ty + math.sin(a) * 120 * s, tx + math.cos(a) * 180 * s, ty + math.sin(a) * 150 * s + 60 * s)
        c.set_source_rgb(*C("3a8a4a")); c.set_line_width(16 * s); c.stroke()


def village(c, w, h):
    """Brazilian village football pitch: red-dirt field, colourful small houses on a hill, palms, goal made of sticks, washing line"""
    _grad(c, 0, 0, w, 700, "6ab8e8", "e8f0e0"); _clouds(c, w, [(300, 160, 1.), (1300, 120, .8), (2000, 200, 1.1)])
    _hills(c, w, 700, "5aa05a", 120, 3); _hills(c, w, 820, "4a8a4a", 90, 5)
    r = random.Random(8)
    for k in range(14):
        x = 60 + k * 170 + r.uniform(-20, 20); y = 760 + r.uniform(-90, 30); hw = r.uniform(110, 150); hh = r.uniform(90, 130)
        c.rectangle(x, y - hh, hw, hh); fill(c, C(r.choice(["e8604a", "f2c63a", "4ab0d0", "e88ab0", "8ad06a", "f0f0e8", "a06ad0"])))
        c.new_path(); c.move_to(x - 10, y - hh); c.line_to(x + hw / 2, y - hh - 40); c.line_to(x + hw + 10, y - hh); c.close_path(); fill(c, C("b85a3a"))
        c.rectangle(x + hw * .35, y - hh * .55, hw * .3, hh * .55); fill(c, C("5a3a2a"))
    for x in (120, 760, 1650, 2250): _palm(c, x, 980, 1.0)
    c.rectangle(0, 960, w, h - 960); fill(c, C("c8784a"))                              # red-dirt pitch
    for k in range(80): rr = random.Random(k); c.new_path(); c.arc(rr.uniform(0, w), rr.uniform(980, h), rr.uniform(2, 6), 0, 7); fill(c, C("a8603a"))
    for gx in (300, 2100):                                                             # stick goals
        line(c, [(gx, 1080), (gx, 880), (gx + 180, 880), (gx + 180, 1080)], C("e8e0d0"), 10)
    line(c, [(1000, 900), (1400, 920)], C("4a4a4a"), 2)
    for k in range(5): c.rectangle(1040 + k * 70, 905 + k * 3, 40, 50); fill(c, C(["e84a3a", "f2f2f2", "3a6ad8", "f2c63a", "6ac84a"][k]))


def noodle_shop(c, w, h):
    """small noodle bar: wooden counter, stools, red paper lanterns, menu boards, steaming pots, wooden wall"""
    c.rectangle(0, 0, w, h); fill(c, C("7a4a2e"))
    for x in range(0, w, 70): c.rectangle(x, 0, 6, 1000); fill(c, C("6a3e26"))
    c.rectangle(0, 120, w, 150); fill(c, C("2a1e1a"))
    for k in range(8):
        c.new_path(); rrect(c, 60 + k * 290, 140, 240, 110, 8); fill(c, C("f4ead8")); font(c, 30); text(c, ["RAMEN", "UDON", "SOBA", "GYOZA", "TEA", "RICE", "MISO", "TEMPURA"][k], 90 + k * 290, 200, C("2a1e1a"))
        font(c, 24); text(c, f"{6 + k}.50", 90 + k * 290, 235, C("c83a2a"))
    for k in range(7):
        x = 200 + k * 340; line(c, [(x, 270), (x, 330)], C("2a2a2a"), 3); c.new_path(); ell(c, x, 390, 46, 60); fill(c, C("d83a2a")); glow(c, x, 390, 140, "ffb06a", .35)
        c.rectangle(x - 30, 328, 60, 8); fill(c, C("2a2a2a")); c.rectangle(x - 30, 446, 60, 8); fill(c, C("2a2a2a"))
    c.rectangle(0, 600, w, 40); fill(c, C("c8a070")); c.rectangle(0, 640, w, 300); fill(c, C("9a6a40"))       # back counter + pots
    for k in range(5):
        x = 300 + k * 420; c.new_path(); rrect(c, x, 500, 160, 100, 12); fill(c, C("8a8e96"))
        for j in range(3): c.new_path(); c.move_to(x + 40 + j * 40, 490); c.curve_to(x + 20 + j * 40, 440, x + 60 + j * 40, 420, x + 40 + j * 40, 370); c.set_source_rgba(1, 1, 1, .3); c.set_line_width(8); c.stroke()
    c.rectangle(0, 940, w, 150); fill(c, C("5a3a22"))
    _wood_floor(c, w, h, FLOOR, C("8a5a36"))


def desert(c, w, h):
    """desert farm: dunes, date palms, a small mud-brick farmhouse, a well, a donkey cart, fence, hot sky"""
    _grad(c, 0, 0, w, 800, "e8a85a", "f8e0a8"); c.new_path(); c.arc(1900, 220, 90, 0, 7); fill(c, C("fff2c0")); glow(c, 1900, 220, 320, "fff2c0", .4)
    _hills(c, w, 820, "e8c07a", 160, 2, 4); _hills(c, w, 920, "d8a860", 110, 6, 5)
    c.rectangle(1300, 700, 420, 260); fill(c, C("c8905a")); c.rectangle(1300, 700, 420, 30); fill(c, C("a8703a"))
    c.rectangle(1460, 820, 90, 140); fill(c, C("5a3a22")); c.rectangle(1360, 770, 70, 60); fill(c, C("3a2a1a")); c.rectangle(1600, 770, 70, 60); fill(c, C("3a2a1a"))
    for x in (300, 900, 2100): _palm(c, x, 980, 1.1)
    c.new_path(); c.arc(700, 960, 70, math.pi, 0); fill(c, C("9a8a7a")); line(c, [(640, 960), (640, 820), (760, 820), (760, 960)], C("6a4a2a"), 10)
    for k in range(22): c.rectangle(k * 110, 930, 10, 60); fill(c, C("8a6a44"))
    c.rectangle(0, 940, w, 12); fill(c, C("8a6a44"))
    c.rectangle(0, 980, w, h - 980); fill(c, C("e0b878"))
    for k in range(40): rr = random.Random(k); line(c, [(rr.uniform(0, w), rr.uniform(1000, h)), (rr.uniform(0, w), rr.uniform(1000, h))], (0, 0, 0, 0), 1)


def india_street(c, w, h):
    """busy market street: colourful 3-storey buildings with balconies, awnings, a tea stall, hanging lights, scooters parked"""
    _grad(c, 0, 0, w, 500, "8ac8e8", "f0e8d0")
    r = random.Random(12); x = 0
    while x < w:
        bw = r.uniform(240, 360); bh = r.uniform(560, 760); col = r.choice(["e8a04a", "e86a8a", "4ab0a8", "f2d24a", "8a7ad8", "e8e0d0"])
        c.rectangle(x, 980 - bh, bw, bh); fill(c, C(col))
        for fl in range(3):
            yy = 980 - bh + 60 + fl * 170
            for k in range(2): c.rectangle(x + 30 + k * bw * .45, yy, bw * .3, 100); fill(c, C("3a2e2a"))
            c.rectangle(x + 10, yy + 100, bw - 20, 12); fill(c, C("f4f0e8"))
        aw = r.choice(["e84a3a", "3a8ad8", "f2c63a", "6ac84a"])
        for k in range(int(bw // 40)): c.rectangle(x + k * 40, 800, 40, 50); fill(c, C(aw) if k % 2 else C("f4f0e8"))
        x += bw + 6
    for k in range(40): rr = random.Random(k); c.new_path(); c.arc(k * 62, 520 + 30 * math.sin(k * .5), 8, 0, 7); fill(c, C(["ffd24a", "ff6a6a", "6ad8ff"][k % 3]))
    line(c, [(0, 520), (w, 540)], C("2a2a2a"), 2)
    c.rectangle(0, 980, w, h - 980); fill(c, C("b8a890")); c.rectangle(0, 980, w, 18); fill(c, C("8a7a64"))
    _sign(c, 1500, 640, 300, 70, "CHAI · TEA", "c83a2a", "ffffff", 36)


def airport(c, w, h):
    """airport terminal: huge window wall with planes outside, departure board, gate signs, security scanner arch, seats"""
    c.rectangle(0, 0, w, h); fill(c, C("d8dce4"))
    _grad(c, 0, 120, w, 640, "8ac0e8", "e8f0f8")
    for x in range(0, w, 240): c.rectangle(x, 120, 14, 640); fill(c, C("8a929e"))
    c.rectangle(0, 110, w, 20); fill(c, C("8a929e")); c.rectangle(0, 750, w, 20); fill(c, C("8a929e"))
    for (px, py, s) in ((500, 640, 1.0), (1700, 600, .7)):                      # planes on the apron
        c.new_path(); rrect(c, px - 300 * s, py - 40 * s, 600 * s, 80 * s, 40 * s); fill(c, C("f4f6f8"))
        c.new_path(); c.move_to(px - 60 * s, py); c.line_to(px - 200 * s, py + 120 * s); c.line_to(px - 120 * s, py + 120 * s); c.line_to(px + 60 * s, py); fill(c, C("c8ccd4"))
        c.new_path(); c.move_to(px + 230 * s, py - 30 * s); c.line_to(px + 300 * s, py - 150 * s); c.line_to(px + 330 * s, py - 150 * s); c.line_to(px + 300 * s, py - 20 * s); fill(c, C("3a6ad8"))
        for k in range(10): c.new_path(); c.arc(px - 200 * s + k * 40 * s, py - 10 * s, 7 * s, 0, 7); fill(c, C("3a4a5a"))
    c.new_path(); rrect(c, 900, 170, 620, 200, 10); fill(c, C("1a1e26"))
    for k, row in enumerate(("FLIGHT  TO        GATE", "WL 210  LONDON     A3", "WL 455  TOKYO      B7", "WL 902  SAO PAULO  C1")):
        font(c, 30); text(c, row, 930, 220 + k * 44, C("ffd24a") if k else (1, 1, 1))
    for k, g in enumerate(("A1", "A2", "A3")): _sign(c, 200 + k * 800, 800, 160, 60, "GATE " + g, "2a4a8a", "ffffff", 28)
    c.rectangle(0, 860, w, 220); fill(c, C("c8ccd4"))
    for k in range(10):
        x = 120 + k * 230
        for j in range(3): c.new_path(); rrect(c, x + j * 60, 930, 52, 50, 8); fill(c, C("3a4a6a"))
    c.rectangle(0, 1080, w, 270); fill(c, C("e8ecf0"))
    for x in range(0, w, 160): line(c, [(x, 1080), (x - 60, 1350)], (0, 0, 0, .05), 2)


SETS.update(village=village, noodle_shop=noodle_shop, desert=desert, india_street=india_street, airport=airport)
