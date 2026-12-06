"""parentskid sets (2026 attic → 1996 town, school, quarry, skate hill, radio, war tunnel, dam, flood night). World 2400x1350, FLOOR = 1080.
Story objects (bikes, boxy cars, cassette, capsule, drum kit, fireworks, water) are drawn sharp per shot in fcast.py."""
from sets import SETS, MID, FLOOR, _wood_floor, _window, _clock, _frame_pic, _plant, classroom, street, living_room, field, garage, hallway
from rlib import *


def _grad(c, x, y, w, h, top, bot):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *C(top)); g.add_color_stop_rgb(1, *C(bot)); c.rectangle(x, y, w, h); c.set_source(g); c.fill()


def _sign(c, x, y, w, h, txt, bg="e8c040", fg="1a1a1a", size=34):
    c.new_path(); rrect(c, x, y, w, h, 8); fill(c, C(bg)); font(c, size); text(c, txt, x + (w - tw(c, txt)) / 2, y + h / 2 + size * .36, C(fg))


def _clouds(c, w, pts, col="f6f4ee"):
    for x, y, s_ in pts:
        for dx, dy, r_ in ((0, 0, 50), (55, -20, 60), (115, 0, 48), (60, 18, 50)): c.new_path(); c.arc(x + dx * s_, y + dy * s_, r_ * s_, 0, 7); fill(c, C(col))


def _pine(c, x, y, s=1., col="3a6a44"):
    c.rectangle(x - 8 * s, y - 40 * s, 16 * s, 40 * s); fill(c, C("5a3a24"))
    for k in range(4):
        yy = y - 30 * s - k * 55 * s; ww = (110 - k * 22) * s
        c.new_path(); c.move_to(x - ww, yy); c.line_to(x, yy - 110 * s); c.line_to(x + ww, yy); c.close_path(); fill(c, mix(C(col), (1, 1, 1), k * .04))


def _tree(c, x, y, s=1., col="5a8a4a"):
    c.rectangle(x - 14 * s, y - 160 * s, 28 * s, 160 * s); fill(c, C("6a4a2a"))
    for dx, dy, r_ in ((0, -230, 110), (-80, -180, 80), (80, -180, 85), (0, -310, 80)): c.new_path(); c.arc(x + dx * s, y + dy * s, r_ * s, 0, 7); fill(c, C(col))


def _rain(c, w, h, n=500, seed=4, a=.35):
    r = random.Random(seed)
    for k in range(n):
        x, y = r.uniform(0, w), r.uniform(0, h); line(c, [(x, y), (x - 14, y + 46)], (.75, .82, .95, a), 2)


def _houses(c, y, n=8, seed=3, night=False, sc=1., x0=-40):
    r = random.Random(seed)
    for k in range(n):
        x = x0 + k * 320 * sc; hw = 260 * sc; hh = r.uniform(200, 260) * sc
        col = C(r.choice(("d8a878", "a8b8c8", "e8d0a8", "b8c8a8", "d8b0b0", "c8c0d8")))
        if night: col = mix(col, C("1a2030"), .7)
        roof = mix(C(r.choice(("8a4a3a", "4a5a6a", "6a4a3a", "5a6a4a"))), (0, 0, 0), .5 if night else 0)
        c.rectangle(x, y - hh, hw, hh); fill(c, col)
        c.new_path(); c.move_to(x - 24 * sc, y - hh); c.line_to(x + hw / 2, y - hh - 110 * sc); c.line_to(x + hw + 24 * sc, y - hh); fill(c, roof)
        for wx in (x + 30 * sc, x + 170 * sc):
            c.rectangle(wx, y - hh + 50 * sc, 56 * sc, 64 * sc); fill(c, C("3a3424") if night else C("d8e8f0"))
        c.rectangle(x + 105 * sc, y - 120 * sc, 50 * sc, 120 * sc); fill(c, mix(col, (0, 0, 0), .4))


# ------------------------------------------------------------------ 2026 ATTIC
def attic(c, w, h):
    """dusty attic at dusk: slanted roof beams, round window with orange light, boxes, old lamp; the capsule is drawn sharp"""
    _grad(c, 0, 0, w, FLOOR, "4a3a30", "2e2420")
    for k in range(9):                                                            # roof planks slanting to the ridge
        x = k * 300; line(c, [(x, 0), (w / 2 + (x - w / 2) * .35, FLOOR)], (0, 0, 0, .25), 6)
    c.new_path(); c.move_to(0, 0); c.line_to(w / 2, -200); c.line_to(w, 0); c.line_to(w, 260); c.line_to(w / 2, 40); c.line_to(0, 260); c.close_path(); fill(c, C("3a2a22"))
    for x in (300, 900, 1500, 2100): c.rectangle(x - 22, 0, 44, FLOOR); fill(c, C("5a4030")); c.rectangle(x - 22, 0, 10, FLOOR); fill(c, (1, .8, .6, .08))
    c.rectangle(0, 300, w, 40); fill(c, C("5a4030"))                              # cross beam
    c.new_path(); c.arc(1200, 420, 130, 0, 7); fill(c, C("ffb060"))               # round window (sunset)
    for a in (0, math.pi / 2): line(c, [(1200 + 130 * math.cos(a), 420 + 130 * math.sin(a)), (1200 - 130 * math.cos(a), 420 - 130 * math.sin(a))], C("4a3426"), 14)
    c.new_path(); c.arc(1200, 420, 130, 0, 7); c.set_source_rgb(*C("4a3426")); c.set_line_width(20); c.stroke()
    glow(c, 1200, 420, 520, "ffb060", .3)
    r = random.Random(9)
    for k, (x, bw, bh) in enumerate(((120, 220, 160), (180, 160, 120), (380, 260, 200), (1780, 240, 180), (2020, 280, 240), (1900, 160, 110))):
        y = FLOOR - bh - (120 if k in (1, 5) else 0); c.rectangle(x, y, bw, bh); fill(c, C(r.choice(("a07a50", "8a6a44", "b08858"))))
        line(c, [(x, y + bh * .3), (x + bw, y + bh * .3)], (0, 0, 0, .2), 4); font(c, 22)
        if k == 2: text(c, "XMAS", x + 70, y + 110, C("4a3020"))
        if k == 3: text(c, "DAN - SCHOOL", x + 30, y + 100, C("4a3020"))
    c.new_path(); rrect(c, 620, 820, 120, 260, 10); fill(c, C("6a6a70"))           # old fan / lamp, rolled rug
    c.new_path(); c.arc(680, 790, 70, 0, 7); fill(c, C("8a8a90"))
    c.new_path(); ell(c, 1550, FLOOR - 40, 160, 40); fill(c, C("8a3a3a"))
    _wood_floor(c, w, h, FLOOR, C("6a4a32"))
    for k in range(60): c.new_path(); c.arc(r.uniform(900, 1500), r.uniform(300, 900), r.uniform(1.5, 3.5), 0, 7); fill(c, (1, .85, .6, .4))


# ------------------------------------------------------------------ 2026 HOME (dad's tidy grey living room)
def home26(c, w, h):
    c.rectangle(0, 0, w, FLOOR); fill(c, C("b8bcc2"))
    for x in range(0, w, 90): c.rectangle(x, 0, 3, FLOOR); fill(c, (1, 1, 1, .08))
    _window(c, 1650, 230, 520, 420, sky=("8ab0d0", "e0e4e8"), frame="f4f4f4", curtain="8a96a8")
    c.rectangle(250, 300, 700, 22); fill(c, C("e8e8ec"))                          # very tidy shelf: binders in grey
    for k in range(10): c.rectangle(270 + k * 66, 190, 52, 110); fill(c, C(["7a8290", "9aa0aa", "5a6270"][k % 3]))
    font(c, 22); text(c, "TAXES 2019-2026", 300, 360, C("5a6270"))
    _clock(c, 1200, 220, 60, (9, 0))
    c.new_path(); rrect(c, 300, 760, 820, 220, 30); fill(c, C("6a7080")); c.new_path(); rrect(c, 280, 700, 860, 120, 40); fill(c, C("7a8090"))   # grey sofa
    c.rectangle(1300, 860, 260, 220); fill(c, C("e8e8ec")); c.new_path(); rrect(c, 1340, 740, 180, 120, 8); fill(c, C("2a2e36"))               # TV stand + TV
    _plant(c, 2250, FLOOR, 1.1)
    _wood_floor(c, w, h, FLOOR, C("9a9a9c"))


def home26_new(c, w, h):
    """the same room after the change: warm, drums in the corner, the new photos on the wall"""
    home26(c, w, h); c.rectangle(0, 0, w, FLOOR); c.set_source_rgba(1, .7, .4, .12); c.fill()
    for k, (x, y, col) in enumerate(((420, 420, "6a8a5a"), (620, 440, "c86a3a"), (820, 410, "4a6aa8"))):
        c.rectangle(x, y, 160, 130); fill(c, C("c8a060")); c.rectangle(x + 12, y + 12, 136, 106); fill(c, C(col))
        for j in range(3): c.new_path(); c.arc(x + 40 + j * 40, y + 70, 16, 0, 7); fill(c, C("1a1a1e"))
    font(c, 20); text(c, "VALLEY THREE '96", 470, 600, C("4a3a2a"))


# ------------------------------------------------------------------ 1996 TOWN STREET (burger stand + payphone + newsstand)
def town96(c, w, h):
    street(c, w, h)
    c.rectangle(0, 0, w, h); c.set_source_rgba(1, .85, .55, .1); c.fill()        # warm 90s film tint
    c.new_path(); rrect(c, 1450, 560, 560, 300, 10); fill(c, C("e84a3a"))         # burger stand
    for k in range(8): c.rectangle(1450 + k * 70, 560, 35, 60); fill(c, C("f4f0e4"))
    _sign(c, 1520, 470, 420, 80, "BURGERS $1", "f0c040", "a02a1a", 50)
    c.rectangle(1500, 650, 460, 120); fill(c, C("2a2a30")); c.rectangle(1450, 770, 560, 30); fill(c, C("c8c0b0"))
    c.rectangle(560, 640, 150, 300); fill(c, C("3a5a9a")); c.rectangle(575, 660, 120, 150); fill(c, (.8, .9, 1, .5))   # payphone booth
    _sign(c, 560, 600, 150, 44, "PHONE", "f4f4f4", "2a3a6a", 28)
    c.rectangle(860, 760, 220, 120); fill(c, C("2a6a4a")); font(c, 22); text(c, "DAILY NEWS 25c", 868, 800, (1, 1, 1))   # newspaper box
    _sign(c, 60, 560, 360, 70, "VIDEO RENTAL", "2a3a8a", "f0c040", 30)


# ------------------------------------------------------------------ 1996 CLASSROOM (green chalkboard, 9B)
def class96(c, w, h):
    classroom(c, w, h)
    c.rectangle(560, 170, 1280, 520); fill(c, C("7a5a3a")); c.rectangle(580, 190, 1240, 480); fill(c, C("2e4a3a"))
    font(c, 48, False); text(c, "Mon. Sept 16, 1996", 640, 270, (.92, .94, .9)); text(c, "9B  -  History: Ch. 4", 640, 350, (.92, .94, .9))
    for k in range(3): line(c, [(640, 420 + k * 70), (1500 - k * 200, 420 + k * 70)], (.9, .9, .88, .5), 5)
    c.rectangle(600, 690, 1200, 16); fill(c, C("b8b0a0"))
    for k in range(4): c.new_path(); rrect(c, 700 + k * 90, 676, 50, 14, 4); fill(c, C("f4f4f0"))
    c.new_path(); rrect(c, 1950, 140, 260, 200, 14); fill(c, C("2a2a30")); c.rectangle(1970, 160, 220, 160); fill(c, C("4a6a8a"))   # boxy TV on a wall arm
    line(c, [(2080, 340), (2080, 420)], C("2a2a30"), 12)


# ------------------------------------------------------------------ QUARRY
def quarry(c, w, h):
    """sunny old quarry: stone walls in layers, green water far below, rusty sign; the jump edge is MID"""
    _grad(c, 0, 0, w, 900, "7ab8e0", "e8e8d0"); _clouds(c, w, ((200, 120, 1), (1300, 90, .8), (2000, 150, 1.1)))
    for k in range(6): _pine(c, 80 + k * 420, 470, .9, "3a6a44")
    c.new_path(); c.move_to(0, 420); c.line_to(700, 450); c.line_to(820, 1350); c.line_to(0, 1350); fill(c, C("b89a78"))     # left cliff wall
    c.new_path(); c.move_to(w, 400); c.line_to(1500, 460); c.line_to(1400, 1350); c.line_to(w, 1350); fill(c, C("a88a68"))   # right cliff wall
    for k in range(8):
        y = 520 + k * 100; line(c, [(0, y), (720 + k * 14, y + 30)], (0, 0, 0, .12), 6); line(c, [(w, y - 20), (1490 - k * 12, y + 20)], (0, 0, 0, .12), 6)
    c.new_path(); c.move_to(700, 450); c.line_to(1500, 460); c.line_to(1450, 1200); c.line_to(810, 1200); c.close_path(); fill(c, C("8a7458"))
    for k in range(5): line(c, [(720, 520 + k * 80), (1490, 530 + k * 80)], (0, 0, 0, .12), 5)
    _grad(c, 780, 1200, 700, 150, "3a9a8a", "1a5a5a")                              # green water between the walls
    for k in range(8): line(c, [(820 + k * 75, 1230 + (k % 3) * 35), (870 + k * 75, 1230 + (k % 3) * 35)], (1, 1, 1, .35), 4)
    _sign(c, 1650, 330, 360, 90, "DANGER - DO NOT JUMP", "e8c040", "a02a1a", 28)
    line(c, [(1830, 420), (1830, 480)], C("6a5a4a"), 10)


def quarry_mid(c):
    """the jumping ledge (top of the left wall) at y 1080 → the edge at x 1050"""
    c.new_path(); c.move_to(-50, 1080); c.line_to(1050, 1080); c.line_to(1010, 1140); c.line_to(980, 1350); c.line_to(-50, 1350); fill(c, C("c8a880"))
    line(c, [(-50, 1080), (1050, 1080)], C("e0c8a0"), 6)


def quarry_low(c, w, h):
    """from the water: cliff towers up, two dots of kids at the top"""
    _grad(c, 0, 0, w, h, "7ab8e0", "e8e8d0")
    c.new_path(); c.move_to(300, 0); c.line_to(1100, 0); c.line_to(1250, 1000); c.line_to(150, 1000); fill(c, C("b89a78"))
    for k in range(10): line(c, [(250, 100 * k), (1180, 100 * k + 30)], (0, 0, 0, .12), 6)
    _grad(c, 0, 960, w, h - 960, "4ab0a0", "1a5a5a")
    for k in range(14): line(c, [(k * 180, 1020 + (k % 3) * 70), (k * 180 + 80, 1020 + (k % 3) * 70)], (1, 1, 1, .35), 4)


# ------------------------------------------------------------------ WATER TOWER + FOREST
def watertower(c, w, h):
    _grad(c, 0, 0, w, h, "e89a6a", "f8d8a0")                                        # golden hour
    for k in range(9): _pine(c, k * 290, 1150, 1.3, "2a4a3a")
    x = 1200
    for lx in (x - 220, x + 220): line(c, [(lx, 1150), (x + (lx - x) * .55, 520)], C("4a5a6a"), 22)
    for y in (700, 900): line(c, [(x - 200, y + 120), (x + 200, y - 40)], C("4a5a6a"), 10); line(c, [(x + 200, y + 120), (x - 200, y - 40)], C("4a5a6a"), 10)
    c.new_path(); rrect(c, x - 280, 220, 560, 320, 60); fill(c, C("9aa8b8")); c.new_path(); c.move_to(x - 300, 230); c.line_to(x, 100); c.line_to(x + 300, 230); fill(c, C("6a7888"))
    font(c, 70); text(c, "VALLEY", x - 150, 380, C("3a4a5a")); font(c, 46); text(c, "DANNY + SAM + ROSA", x - 250, 470, C("e84a3a"))
    line(c, [(x - 300, 560), (x + 300, 560)], C("4a5a6a"), 10)
    c.rectangle(0, 1150, w, h); fill(c, C("3a5a3a"))


# ------------------------------------------------------------------ RIVER (raft)
def river(c, w, h):
    _grad(c, 0, 0, w, 850, "8ac0e0", "e8e8d0"); _clouds(c, w, ((300, 120, 1), (1500, 160, 1.2)))
    for k in range(10): _tree(c, 80 + k * 250, 760, .9, ["5a8a4a", "4a7a44", "6a9a52"][k % 3])
    c.rectangle(0, 760, w, 80); fill(c, C("8a7a52"))
    _grad(c, 0, 830, w, h - 830, "5a9ab0", "2a5a7a")
    for k in range(26): x = (k * 197) % w; y = 880 + (k * 53) % 460; line(c, [(x, y), (x + 90, y)], (1, 1, 1, .35), 4)
    c.rectangle(1700, 640, 30, 200); fill(c, C("6a4a2a")); c.new_path(); c.move_to(1700, 640); c.line_to(1700, 560); c.line_to(1820, 600); fill(c, C("d84a3a"))


# ------------------------------------------------------------------ SKATE HILL (Hill Kids' spot) + DEAD MAN'S HILL
def skatehill(c, w, h):
    _grad(c, 0, 0, w, 800, "9ac8e8", "f0e8d0"); _clouds(c, w, ((400, 120, 1), (1800, 100, .9)))
    _houses(c, 760, 9, 5, sc=.7)
    c.rectangle(0, 760, w, h); fill(c, C("b8b4ac"))                                # concrete lot
    for x in range(0, w, 200): line(c, [(x, 760), (x - 80, h)], (0, 0, 0, .08), 3)
    c.new_path(); c.move_to(1500, FLOOR); c.curve_to(1750, FLOOR, 1950, 900, 2050, 700); c.line_to(2400, 700); c.line_to(2400, FLOOR); fill(c, C("c8a878"))   # quarter pipe
    line(c, [(2050, 700), (2400, 700)], C("8a8e98"), 12)
    for x in range(1550, 2400, 80): line(c, [(x, 700 + max(0, 2050 - x) * .2), (x, FLOOR)], (0, 0, 0, .1), 3)
    c.new_path(); c.move_to(200, FLOOR); c.line_to(600, 880); c.line_to(900, 880); c.line_to(900, FLOOR); fill(c, C("a8885e"))      # fun box
    line(c, [(600, 880), (900, 880)], C("8a8e98"), 10)
    for k, (x, t_) in enumerate(((1000, "HILL KIDS ONLY"), (1300, "NO VALLEY RATS"))):
        c.save(); c.translate(x, 600); c.rotate(-.06 + k * .1); _sign(c, -180, -40, 360, 80, t_, "1a1a1e", "e84a3a", 34); c.restore()
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("a8a49c"))


def deadmans(c, w, h):
    """the steep road down Dead Man's Hill: road falls from top-left to bottom-right, crowd fence, valley far below"""
    _grad(c, 0, 0, w, h, "8ac0e8", "f0e8d0")
    _houses(c, 1150, 12, 8, sc=.35, x0=900)
    c.new_path(); c.move_to(-100, 380); c.line_to(2500, 1250); c.line_to(2500, 1500); c.line_to(-100, 700); fill(c, C("4a4a52"))     # road
    for k in range(10): x = k * 260; line(c, [(x, 540 + x * .335), (x + 120, 540 + (x + 120) * .335)], C("f0e0a0"), 8)
    c.new_path(); c.move_to(-100, 380); c.line_to(2500, 1250); c.line_to(2500, 1150); c.line_to(-100, 260); fill(c, C("6a9a52"))
    for k in range(18): x = k * 140; line(c, [(x, 360 + x * .335), (x, 290 + x * .335)], C("f4f2ea"), 6)
    line(c, [(0, 300), (2400, 1105)], C("f4f2ea"), 5)
    _sign(c, 200, 120, 420, 90, "DEAD MAN'S HILL", "e8c040", "1a1a1e", 38)
    c.save(); c.translate(1900, 820); _sign(c, 0, 0, 200, 70, "18%", "f4f4f4", "1a1a1e", 40); c.restore()


# ------------------------------------------------------------------ SCHOOL RADIO STUDIO
def radio(c, w, h, night=False):
    c.rectangle(0, 0, w, FLOOR); fill(c, C("3a3450"))
    for y in range(60, 700, 80):                                                   # foam panels
        for x in range(0, w, 80): c.new_path(); c.move_to(x, y); c.line_to(x + 40, y + 40); c.line_to(x + 80, y); c.line_to(x + 40, y - 40); fill(c, C("4a4262") if (x // 80 + y // 80) % 2 else C("443c5a"))
    _sign(c, 900, 120, 600, 100, "ON AIR", "d83a3a" if not night else "ff3a3a", "fff4e0", 70)
    glow(c, 1200, 170, 360, "ff4a4a", .35)
    c.rectangle(0, 760, w, 60); fill(c, C("5a4a3a"))                               # desk with the mixing board
    c.new_path(); rrect(c, 700, 640, 1000, 140, 12); fill(c, C("2a2a30"))
    for k in range(16): c.rectangle(740 + k * 58, 670, 12, 80); fill(c, C("5a5a64")); c.rectangle(733 + k * 58, 700 - (k * 37) % 40, 26, 16); fill(c, C("e8e8ec"))
    for k in range(10): c.new_path(); c.arc(760 + k * 95, 660, 9, 0, 7); fill(c, C(["5aff8a", "ffd24a", "ff5a5a"][k % 3]))
    for k, x in enumerate((180, 2050)):                                            # cassette decks / record shelves
        c.rectangle(x, 300, 220, 420); fill(c, C("2a2a30"))
        for j in range(10): c.rectangle(x + 15, 315 + j * 40, 190, 30); fill(c, C(["c84a3a", "e8c040", "4a7ab0", "f4f4f4"][j % 4]))
    for k, t_ in enumerate(("WVHS 88.1", "MORNINGS WITH ROSA")): _sign(c, 420 + k * 1150, 350, 420, 80, t_, "f0c040" if k else "4ad0c8", "2a2030", 30)
    if night: _window(c, 1180, 250, 240, 260, sky=("0a0e1a", "1a2030"), houses=False, night=True)
    _wood_floor(c, w, h, FLOOR, C("5a4a3e"))
    if night: c.rectangle(0, 0, w, h); c.set_source_rgba(.05, .05, .15, .35); c.fill()


def radio_night(c, w, h): radio(c, w, h, True)


# ------------------------------------------------------------------ WAR TUNNEL
def tunnel(c, w, h):
    c.rectangle(0, 0, w, h); fill(c, C("0e1014"))
    for k in range(9):                                                             # arch ribs fading into the dark
        s = 1 - k * .1; cx, cy = 1200, 560; rx, ry = 1250 * s, 720 * s
        c.new_path(); c.save(); c.translate(cx, cy + 200 * s); c.scale(rx, ry); c.arc(0, 0, 1, math.pi, 0); c.restore()
        c.set_source_rgba(*mix(C("6a6458"), C("0e1014"), k / 9), 1); c.set_line_width(40 * s); c.stroke()
    for k in range(9): s = 1 - k * .1; line(c, [(1200 - 1250 * s, 760 + 200 * s), (1200 + 1250 * s, 760 + 200 * s)], mix(C("4a4438"), C("0e1014"), k / 9), 30 * s)
    for k in range(14): s = 1 - k * .065; line(c, [(1200 - 300 * s, 960 + 120 * s), (1200 + 300 * s, 960 + 120 * s)], mix(C("5a4a3a"), C("0e1014"), k / 14), 14 * s)   # rail sleepers
    for sd in (-1, 1): line(c, [(1200 + sd * 260, 1100), (1200 + sd * 20, 640)], C("5a5a60"), 8)
    for k, (x, y) in enumerate(((300, 720), (2050, 700))): c.new_path(); c.arc(x, y, 34, math.pi, 0); fill(c, C("6a7a5a")); c.rectangle(x - 40, y, 80, 10); fill(c, C("4a5a3a"))   # old helmets on hooks
    c.rectangle(1900, 340, 300, 210); fill(c, C("c8b890")); font(c, 24); text(c, "SECTOR 4 - DAM", 1925, 380, C("4a3a2a"))
    for j in range(5): line(c, [(1920, 410 + j * 26), (2170 - j * 30, 410 + j * 26)], C("6a5a4a"), 3)


# ------------------------------------------------------------------ INSIDE THE DAM (the crack)
def dam_inside(c, w, h):
    c.rectangle(0, 0, w, h); fill(c, C("3e4448"))
    for y in range(0, FLOOR, 140):
        for x in range(-70 if (y // 140) % 2 else 0, w, 280): c.rectangle(x + 4, y + 4, 272, 132); fill(c, C("4a5054") if (x + y) % 3 else C("464c50"))
    for k, x in enumerate((180, 2220)): c.rectangle(x - 40, 0, 80, FLOOR); fill(c, C("343a3e"))
    c.rectangle(0, 150, w, 60); fill(c, C("2e3438")); _sign(c, 160, 240, 380, 70, "NO ENTRY - 1952", "c8b060", "2a2a2a", 30)
    for k in range(8): c.new_path(); c.arc(260 + k * 280, 120, 10, 0, 7); fill(c, C("6a6a50"))
    pts = [(1180, 60), (1230, 200), (1170, 330), (1260, 470), (1200, 600), (1290, 760), (1230, 900), (1300, 1080)]
    line(c, pts, C("101416"), 26); line(c, [(x + 6, y) for x, y in pts], (.3, .5, .6, .6), 6)
    for k in range(3):
        bx = 1230 + k * 40; line(c, [(bx, 470 + k * 140), (bx + 160 + k * 40, 420 + k * 160)], C("101416"), 10)
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("2a3034"))
    c.new_path(); ell(c, 1300, FLOOR + 60, 520, 60); fill(c, (.35, .55, .65, .6))   # puddle under the crack


# ------------------------------------------------------------------ MAYOR'S OFFICE 1996
def mayor_office(c, w, h):
    c.rectangle(0, 0, w, FLOOR); fill(c, C("6a4a38"))
    for x in range(0, w, 160): c.rectangle(x, 0, 6, FLOOR); fill(c, (0, 0, 0, .12))
    _window(c, 1550, 200, 600, 480, sky=("8ab8d8", "e8e0c8"), frame="e8dcc8", curtain="8a2a2a")
    c.rectangle(250, 180, 260, 340); fill(c, C("c8a060")); c.rectangle(270, 200, 220, 300); fill(c, C("e8dcc0"))
    font(c, 22); text(c, "VALLEY DAM", 300, 240, C("4a3a2a")); text(c, "OPENED 1916", 300, 270, C("4a3a2a"))
    c.new_path(); c.move_to(290, 470); c.line_to(380, 330); c.line_to(470, 470); fill(c, C("8a9aa8"))
    c.rectangle(900, 300, 30, 380); fill(c, C("5a4a3a")); c.rectangle(930, 300, 200, 130); fill(c, C("3a5aa8"))   # flag
    c.rectangle(930, 300, 80, 60); fill(c, C("f4f4f4"))
    _wood_floor(c, w, h, FLOOR, C("7a5236"))


# ------------------------------------------------------------------ NIGHT: TOWN IN THE RAIN, THE HILL ROAD, THE DAM
def town_night(c, w, h):
    _grad(c, 0, 0, w, h, "0a0e1c", "1e2a3a")
    _houses(c, 960, 9, 11, night=True)
    c.rectangle(0, 960, w, h); fill(c, C("1a1e26"))
    for k in range(5): x = 150 + k * 520; line(c, [(x, 960), (x, 520)], C("2a2e36"), 12); glow(c, x + 40, 520, 160, "ffd890", .35); c.new_path(); ell(c, x + 40, 525, 40, 14); fill(c, C("ffe8b0"))
    for k in range(14): x = (k * 173) % w; line(c, [(x, 1100), (x + 120, 1100)], (.5, .6, .8, .25), 4)   # wet road reflections
    _rain(c, w, h, 600, 3)


def town_night_lit(c, w, h):
    """same street after the alarm: every window lit"""
    town_night(c, w, h)
    r = random.Random(11)
    for k in range(9):
        x = -40 + k * 320; hh = r.uniform(200, 260); [r.random() for _ in range(3)]
        for wx in (x + 30, x + 170): c.rectangle(wx, 960 - 230 + 50, 56, 64); fill(c, C("ffd890")); glow(c, wx + 28, 960 - 230 + 80, 90, "ffd890", .3)


def hill_night(c, w, h):
    """the hill road at night, dam glowing white far behind, town lights below right"""
    _grad(c, 0, 0, w, h, "0a0e1c", "26324a")
    c.new_path(); c.move_to(0, 700); c.line_to(700, 520); c.line_to(1100, 560); c.line_to(1100, 760); c.line_to(0, 820); fill(c, C("1a2230"))   # far hills
    c.new_path(); rrect(c, 120, 470, 760, 120, 10); fill(c, C("8a909a")); [line(c, [(160 + k * 70, 480), (160 + k * 70, 580)], C("6a7078"), 4) for k in range(11)]   # dam wall
    c.new_path(); c.move_to(-100, 1000); c.curve_to(800, 900, 1400, 1150, 2500, 1100); c.line_to(2500, 1400); c.line_to(-100, 1400); fill(c, C("2a2a32"))   # road
    c.new_path(); c.move_to(-100, 1000); c.curve_to(800, 900, 1400, 1150, 2500, 1100); c.line_to(2500, 900); c.line_to(-100, 800); fill(c, C("1e2a24"))
    for k in range(30): r = random.Random(k); c.new_path(); c.arc(1400 + r.uniform(0, 1000), 860 + r.uniform(0, 100), 4, 0, 7); fill(c, C("ffd890"))
    _rain(c, w, h, 550, 7)


def dam_night(c, w, h):
    _grad(c, 0, 0, w, h, "0a0e1c", "1a2436")
    c.new_path(); c.move_to(0, 300); c.line_to(400, 220); c.line_to(400, 1350); c.line_to(0, 1350); fill(c, C("1a2028"))
    c.new_path(); c.move_to(w, 300); c.line_to(2000, 220); c.line_to(2000, 1350); c.line_to(w, 1350); fill(c, C("1a2028"))
    _grad(c, 400, 250, 1600, 900, "7a8088", "4a5058")                              # dam face
    for x in range(400, 2000, 120): line(c, [(x, 250), (x, 1150)], (0, 0, 0, .15), 4)
    c.rectangle(380, 220, 1640, 40); fill(c, C("9aa0a8"))
    for k in range(10): c.new_path(); c.arc(480 + k * 160, 240, 8, 0, 7); fill(c, C("ffe8b0")); glow(c, 480 + k * 160, 240, 60, "ffe8b0", .3)
    c.rectangle(0, 1150, w, h); fill(c, C("1a2a3a"))
    _rain(c, w, h, 500, 9)


def valley_lake(c, w, h):
    """morning after: the valley is a lake, roofs stick out, crowd stands on the green hill (foreground)"""
    _grad(c, 0, 0, w, 760, "f0c8a0", "f8ecd8"); _clouds(c, w, ((300, 140, 1), (1600, 110, .9)), "fff4ea")
    c.new_path(); c.move_to(0, 600); c.curve_to(600, 520, 1600, 560, 2400, 540); c.line_to(2400, 760); c.line_to(0, 760); fill(c, C("8a9a8a"))
    _grad(c, 0, 720, w, 400, "8ab0b8", "5a8a98")
    for k, x in enumerate((300, 650, 1050, 1450, 1850, 2150)):                     # roofs sticking out of the water
        c.new_path(); c.move_to(x - 90, 840 + (k % 2) * 30); c.line_to(x, 770 + (k % 2) * 30); c.line_to(x + 90, 840 + (k % 2) * 30); fill(c, C(["8a4a3a", "4a5a6a", "6a4a3a"][k % 3]))
    c.rectangle(1600, 760, 30, 120); fill(c, C("4a4a52"))                          # half-sunk sign
    for k in range(20): x = (k * 151) % w; line(c, [(x, 900 + (k * 37) % 200), (x + 70, 900 + (k * 37) % 200)], (1, 1, 1, .4), 3)
    c.new_path(); c.move_to(0, 1000); c.curve_to(800, 960, 1600, 1020, 2400, 990); c.line_to(2400, h); c.line_to(0, h); fill(c, C("6a9a52"))


SETS.update({"attic": attic, "home26": home26, "home26_new": home26_new, "town96": town96, "class96": class96, "quarry": quarry, "quarry_low": quarry_low,
             "watertower": watertower, "river": river, "skatehill": skatehill, "deadmans": deadmans, "radio": radio, "radio_night": radio_night,
             "tunnel": tunnel, "dam_inside": dam_inside, "mayor_office": mayor_office, "town_night": town_night, "town_night_lit": town_night_lit,
             "hill_night": hill_night, "dam_night": dam_night, "valley_lake": valley_lake})
MID.update({"quarry": quarry_mid})
