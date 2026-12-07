"""strength: new sets (2400x1350, floor YF = 1120). Dam at dawn (front + side), canal, desert base, school parking lot,
mountain peak at night, valley hill in the morning, sky over clouds (the jump), bedroom with the broken bed."""
import cairo
from sets import SETS, MID, FLOOR, _wood_floor, _window, _clock, _frame_pic, _plant
from fsets import _grad, _sign, _clouds, _houses, _pine, _tree
from rsets import _road, _apart
from rlib import *
import random


def _cliff(c, pts, col, shade=.18, seed=1):
    """rock face polygon + horizontal strata cracks"""
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); fill(c, C(col))
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; r = random.Random(seed)
    c.save(); c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.clip()
    for k in range(26):
        y = r.uniform(min(ys), max(ys)); x = r.uniform(min(xs), max(xs)); L_ = r.uniform(80, 260)
        line(c, [(x, y), (x + L_ * .5, y + r.uniform(-14, 14)), (x + L_, y + r.uniform(-10, 10))], mix(C(col), (0, 0, 0), shade), 4)
    for k in range(14):
        x = r.uniform(min(xs), max(xs)); y = r.uniform(min(ys), max(ys)); c.new_path(); ell(c, x, y, r.uniform(20, 60), r.uniform(10, 26))
        fill(c, mix(C(col), (1, 1, 1), .08))
    c.restore()


def _shrubs(c, xs, y, col="5a7a44", s=1.):
    for k, x in enumerate(xs):
        for dx, r_ in ((-22, 26), (0, 34), (24, 24)): c.new_path(); c.arc(x + dx * s, y - r_ * s * .6, r_ * s, 0, 7); fill(c, mix(C(col), (0, 0, 0), .06 * (k % 3)))


def _dawn_sky(c, w, h):
    _grad(c, 0, 0, w, h, "6a8ab8", "f4c89a")
    _clouds(c, w, ((260, 160, .9), (1500, 120, 1.1), (2100, 220, .7)), "fde4cc")


# ---------------------------------------------------------------- the dam, seen from downstream (front)
def dam_face(c, w, h):
    """Clearwater Dam at dawn from the canyon floor: concrete face in the middle (x 560–1840, top y 300), walkway + rail + lamps,
    two spillway gates, canyon cliffs left/right with a LEDGE on the left wall at y ~560 (Owen lands there), river below (y > 1150)."""
    _dawn_sky(c, w, h)
    _cliff(c, [(0, 120), (300, 60), (520, 200), (600, 1350), (0, 1350)], "9a7a5a", seed=1)
    _cliff(c, [(w, 140), (2100, 80), (1880, 220), (1800, 1350), (w, 1350)], "8e7052", seed=2)
    _grad(c, 560, 300, 1280, 860, "c8c4ba", "8e8a82")                                   # dam face (wider at the base)
    c.new_path(); c.move_to(560, 300); c.line_to(1840, 300); c.line_to(1880, 1160); c.line_to(520, 1160); c.close_path()
    g = cairo.LinearGradient(0, 300, 0, 1160); g.add_color_stop_rgb(0, *C("cfcac0")); g.add_color_stop_rgb(1, *C("8a867e")); c.set_source(g); c.fill()
    for k in range(9):                                                                  # block joints
        x0 = 560 + k * 160; line(c, [(x0, 300), (x0 - 4 - k * .5, 1160)], (0, 0, 0, .12), 4)
    for y in range(400, 1160, 130): line(c, [(560 - (y - 300) * .047, y), (1840 + (y - 300) * .047, y)], (0, 0, 0, .08), 3)
    for k in range(40):
        r = random.Random(k); x = r.uniform(600, 1800); y = r.uniform(400, 1100); line(c, [(x, y), (x, y + r.uniform(30, 90))], (.3, .28, .25, .16), 3)  # water stains
    c.rectangle(540, 270, 1320, 40); fill(c, C("dedad2")); c.rectangle(540, 306, 1320, 10); fill(c, C("8a867e"))   # walkway
    for x in range(550, 1860, 40): line(c, [(x, 230), (x, 272)], C("4a4e58"), 4)
    line(c, [(540, 232), (1860, 232)], C("4a4e58"), 6)
    for k in range(7):
        x = 620 + k * 200; line(c, [(x, 270), (x, 170)], C("3a3e48"), 6); c.new_path(); rrect(c, x - 18, 160, 36, 14, 6); fill(c, C("ffe8b0")); glow(c, x, 172, 60, "ffe8b0", .25)
    for gx in (820, 1500):                                                              # spillway gates
        c.new_path(); rrect(c, gx - 90, 330, 180, 260, 10); fill(c, C("6a6e76"))
        for y in range(350, 580, 30): line(c, [(gx - 80, y), (gx + 80, y)], C("50545c"), 4)
        c.new_path(); rrect(c, gx - 70, 590, 140, 30, 6); fill(c, C("4a4e56"))
    _sign(c, 1080, 360, 240, 52, "CLEARWATER", "e8e4da", "3a3e48", 30)
    c.rectangle(0, 1150, w, h - 1150); fill(c, C("5a7a7e"))                              # river at the foot
    for k in range(30): x = (k * 173) % w; line(c, [(x, 1190 + (k * 41) % 140), (x + 90, 1190 + (k * 41) % 140)], (1, 1, 1, .35), 3)
    c.new_path(); c.move_to(0, 560); c.line_to(470, 560); c.line_to(520, 600); c.line_to(0, 610); fill(c, C("7a5e44"))          # left ledge
    _shrubs(c, (60, 220, 380), 562, "6a7a4a", .8)
    _shrubs(c, (2000, 2250), 470, "6a7a4a", .7)


def dam_side(c, w, h):
    """profile: reservoir HIGH on the left (water top y 420), dam wedge x 980–1240, the valley + town BELOW on the right (y ~1000)"""
    _dawn_sky(c, w, h)
    c.new_path(); c.move_to(0, 620); c.curve_to(700, 520, 1700, 560, w, 600); c.line_to(w, 800); c.line_to(0, 800); fill(c, C("a8a090"))  # far ridge
    c.new_path(); c.move_to(0, 420); c.line_to(1000, 420); c.line_to(1000, h); c.line_to(0, h); fill(c, C("4a7a92"))       # reservoir
    _grad(c, 0, 420, 1000, 930, "5a8aa2", "1e3a52")
    for k in range(18): x = (k * 97) % 960; line(c, [(x, 440 + k * 4), (x + 60, 440 + k * 4)], (1, 1, 1, .3), 3)
    c.new_path(); c.move_to(980, 380); c.line_to(1060, 380); c.line_to(1240, 1180); c.line_to(980, 1180); fill(c, C("bab6ac"))  # dam wedge
    c.rectangle(970, 360, 100, 24); fill(c, C("dedad2"))
    _cliff(c, [(1240, 1180), (1240, 980), (2400, 960), (2400, 1350), (980, 1350), (980, 1180)], "8a7a5a", seed=4)      # valley floor bank
    c.rectangle(1240, 960, w, 30); fill(c, C("6a9a52"))
    rr = random.Random(5)
    for k in range(13):                                                                 # town below the dam
        x = 1320 + k * 82; hh = rr.uniform(46, 70); col = C(rr.choice(("e8d0a8", "d8a878", "a8b8c8", "f0e0c0")))
        c.rectangle(x, 960 - hh, 66, hh); fill(c, col)
        c.new_path(); c.move_to(x - 6, 960 - hh); c.line_to(x + 33, 960 - hh - 30); c.line_to(x + 72, 960 - hh); fill(c, C(rr.choice(("8a4a3a", "4a5a6a", "6a4a3a"))))
        c.rectangle(x + 24, 960 - hh * .5, 16, hh * .3); fill(c, C("ffe2a0"))
    c.rectangle(2120, 830, 22, 130); fill(c, C("e8e4da")); c.new_path(); c.move_to(2110, 830); c.line_to(2131, 790); c.line_to(2152, 830); fill(c, C("c84a3a"))  # church
    _sign(c, 1500, 1040, 300, 50, "CLEARWATER  POP. 12,000", "f2f0e8", "2a3a2a", 22)


# ---------------------------------------------------------------- canal + desert banks (the ship is drawn in the shot)
def canal(c, w, h):
    _grad(c, 0, 0, w, 700, "8ab8dc", "f4e4c4")
    c.new_path(); c.move_to(0, 640); c.curve_to(600, 600, 1500, 620, w, 610); c.line_to(w, 760); c.line_to(0, 760); fill(c, C("e0c898"))   # far bank
    for k in range(5): x = 300 + k * 480; c.new_path(); c.move_to(x - 120, 650); c.line_to(x, 560); c.line_to(x + 140, 650); fill(c, C("d8bc88"))
    _grad(c, 0, 740, w, 300, "3a8aa8", "1e5a7a")                                          # water
    for k in range(40): x = (k * 131) % w; y = 760 + (k * 23) % 260; line(c, [(x, y), (x + 80, y)], (1, 1, 1, .3), 3)
    c.new_path(); c.move_to(0, 1040); c.curve_to(800, 1020, 1600, 1060, w, 1040); c.line_to(w, h); c.line_to(0, h); fill(c, C("e8d0a0"))  # near bank
    c.rectangle(0, 1030, w, 16); fill(c, C("c8b080"))
    for x in (180, 1100, 2150): c.rectangle(x, 1060, 60, 50); fill(c, C("8a8478")); _sign(c, x - 50, 1000, 160, 40, "KM 101", "f2f0e8", "1a1a1a", 22)
    rr = random.Random(9)
    for _ in range(80): x = rr.uniform(0, w); y = rr.uniform(1080, h); c.new_path(); ell(c, x, y, rr.uniform(4, 12), 3); fill(c, C("c8ac7a"))


# ---------------------------------------------------------------- desert army base (exterior)
def base_ext(c, w, h):
    _grad(c, 0, 0, w, 760, "7aa8d8", "f8e2bc")
    for k in range(4): x = 200 + k * 640; c.new_path(); c.move_to(x - 260, 760); c.curve_to(x - 100, 600, x + 100, 600, x + 260, 760); fill(c, C("e2be8a"))
    c.rectangle(0, 740, w, h - 740); fill(c, C("e6c894"))
    c.new_path(); c.move_to(520, 1120); c.line_to(560, 660); c.curve_to(820, 560, 1180, 560, 1440, 660); c.line_to(1480, 1120); fill(c, C("9a9a92"))  # bunker dome
    c.new_path(); c.move_to(520, 1120); c.line_to(560, 660); c.curve_to(820, 560, 1180, 560, 1440, 660); c.line_to(1480, 1120); c.set_source_rgba(0, 0, 0, .2); c.set_line_width(6); c.stroke()
    c.new_path(); rrect(c, 860, 840, 280, 280, 8); fill(c, C("5a5e64")); line(c, [(1000, 840), (1000, 1120)], C("3a3e44"), 6)          # blast door
    _sign(c, 840, 780, 320, 44, "BASE 7 · NO ENTRY", "e8c040", "1a1a1a", 22)
    for k, x in enumerate(range(0, w + 1, 120)):                                          # fence
        line(c, [(x, 1000), (x, 1120)], C("6a6a6a"), 5)
    for y in (1010, 1050, 1090): line(c, [(0, y), (w, y)], (.35, .35, .35, .6), 2)
    c.new_path(); c.arc(1880, 760, 110, math.pi, 0); fill(c, C("e8e8e8")); line(c, [(1880, 760), (1880, 1000)], C("8a8a8a"), 14)        # radar dish
    line(c, [(1880, 700), (1960, 640)], C("8a8a8a"), 6)
    c.new_path(); ell(c, 2200, 1080, 160, 40); fill(c, C("b8b0a0")); font(c, 60); text(c, "H", 2180, 1100, C("f4f4f4"))                 # helipad
    for x in (160, 340): c.new_path(); rrect(c, x - 70, 980, 160, 90, 10); fill(c, C("6a7048")); c.new_path(); c.arc(x - 30, 1072, 22, 0, 7); fill(c, C("1a1a1a")); c.new_path(); c.arc(x + 60, 1072, 22, 0, 7); fill(c, C("1a1a1a"))
    rr = random.Random(2)
    for _ in range(70): x = rr.uniform(0, w); y = rr.uniform(1130, h); line(c, [(x, y), (x + 30, y)], C("d8b880"), 3)


# ---------------------------------------------------------------- school parking lot (day)
def parking(c, w, h):
    _grad(c, 0, 0, w, 700, "9cc4e4", "e8eef0"); _clouds(c, w, ((300, 150, .9), (1700, 120, 1.)))
    c.rectangle(0, 360, 1300, 420); fill(c, C("b8604a"))                                  # school building (brick)
    for y in (420, 580):
        for x in range(60, 1260, 150): c.rectangle(x, y, 100, 110); fill(c, C("cfe2ea")); line(c, [(x + 50, y), (x + 50, y + 110)], C("f4f4f4"), 5)
    c.rectangle(0, 340, 1300, 30); fill(c, C("8a4a3a")); _sign(c, 420, 372, 460, 40, "MAPLE MIDDLE SCHOOL", "f2f0e8", "8a3a2a", 24)
    c.new_path(); rrect(c, 1080, 640, 140, 140, 4); fill(c, C("3a4a6a"))
    _tree(c, 1500, 790, 1.1); _tree(c, 2200, 790, .9, "4a7a44")
    c.rectangle(1300, 740, 1100, 50); fill(c, C("7a9a5a"))
    c.rectangle(0, 780, w, 30); fill(c, C("9a968c"))
    c.rectangle(0, 810, w, h - 810); fill(c, C("5a5a62"))                                  # asphalt
    for x in range(100, w, 300): line(c, [(x, 830), (x - 60, 1000)], C("f0f0e8"), 6)
    for x in range(40, w, 330): line(c, [(x, 1180), (x - 40, 1350)], C("f0f0e8"), 6)
    rr = random.Random(4)
    for _ in range(30): x = rr.uniform(0, w); y = rr.uniform(850, h); c.new_path(); ell(c, x, y, rr.uniform(20, 70), 6); fill(c, (0, 0, 0, .08))


# ---------------------------------------------------------------- mountain peak at night (c12)
def peak_night(c, w, h):
    _grad(c, 0, 0, w, h, "0a0e22", "2a2e52")
    rr = random.Random(1)
    for _ in range(260): x, y = rr.uniform(0, w), rr.uniform(0, 900); s_ = rr.uniform(1, 3); c.new_path(); c.arc(x, y, s_, 0, 7); c.set_source_rgba(1, 1, 1, rr.uniform(.3, .9)); c.fill()
    c.new_path(); c.arc(1900, 220, 70, 0, 7); fill(c, C("f4f0dc")); glow(c, 1900, 220, 260, "f4f0dc", .2)
    for k, (y, col) in enumerate(((820, "1a2038"), (900, "222a46"))):
        c.new_path(); c.move_to(0, y + 80)
        for x in range(0, w + 200, 200): c.line_to(x, y - (90 if (x // 200 + k) % 2 else 10))
        c.line_to(w, h); c.line_to(0, h); fill(c, C(col))
    for _ in range(60): x = rr.uniform(1300, 2300); y = rr.uniform(930, 990); c.new_path(); c.arc(x, y, 3, 0, 7); fill(c, C("ffd890"))  # town lights far away
    _cliff(c, [(500, 1350), (800, 1010), (1050, 960), (1350, 980), (1700, 1350)], "3a3a4a", .3, seed=7)                         # summit rock
    c.new_path(); c.move_to(860, 1000); c.line_to(1050, 958); c.line_to(1330, 978); c.line_to(1320, 1000); c.line_to(870, 1020); fill(c, C("4a4a5c"))


# ---------------------------------------------------------------- valley hill in the morning (everyone safe, the dam in the distance)
def valley_hill(c, w, h):
    _grad(c, 0, 0, w, 760, "8ab4e0", "fae0bc"); _clouds(c, w, ((400, 140, .8), (1800, 170, 1.)), "fff2e2")
    _cliff(c, [(1400, 760), (1500, 380), (1700, 330), (1720, 760)], "9a7a5a", seed=3)
    _cliff(c, [(2300, 760), (2200, 370), (2050, 330), (2030, 760)], "8e7052", seed=4)
    c.new_path(); c.move_to(1710, 420); c.line_to(2040, 420); c.line_to(2050, 760); c.line_to(1700, 760); fill(c, C("c8c4ba"))     # dam far away
    c.rectangle(1700, 410, 350, 14); fill(c, C("dedad2"))
    c.rectangle(1820, 420, 100, 340); fill(c, (1, 1, 1, .5))                                                                           # open spillway water
    c.new_path(); c.move_to(0, 760); c.curve_to(800, 720, 1600, 780, w, 750); c.line_to(w, 1000); c.line_to(0, 1000); fill(c, C("9ab888"))
    rr = random.Random(6)
    for k in range(16):                                                                   # the town, dry and safe
        x = 200 + k * 130; hh = rr.uniform(50, 80); c.rectangle(x, 860 - hh, 90, hh); fill(c, C(rr.choice(("e8d0a8", "d8a878", "a8b8c8", "f0e0c0"))))
        c.new_path(); c.move_to(x - 8, 860 - hh); c.line_to(x + 45, 860 - hh - 36); c.line_to(x + 98, 860 - hh); fill(c, C(rr.choice(("8a4a3a", "4a5a6a", "6a4a3a"))))
    c.new_path(); c.move_to(0, 960); c.curve_to(800, 880, 1600, 960, w, 930); c.line_to(w, h); c.line_to(0, h); fill(c, C("6a9a52"))  # hill (cast stands)
    for _ in range(160): x = rr.uniform(0, w); y = rr.uniform(980, h); line(c, [(x, y), (x + rr.uniform(-5, 5), y - rr.uniform(12, 26))], C("5a8a44"), 3)


# ---------------------------------------------------------------- above the clouds (the jump)
def sky_jump(c, w, h):
    _grad(c, 0, 0, w, h, "1e3a78", "f2b88a")
    rr = random.Random(3)
    for _ in range(90): x, y = rr.uniform(0, w), rr.uniform(0, 500); c.new_path(); c.arc(x, y, rr.uniform(1, 2.5), 0, 7); c.set_source_rgba(1, 1, 1, .6); c.fill()
    for row, (y, col) in enumerate(((980, "f6dcc8"), (1120, "fbe8da"), (1260, "fff4ea"))):
        for k in range(14):
            x = k * 200 + (row * 90) % 200; s_ = 1.4 + .4 * row
            for dx, dy, r_ in ((0, 0, 70), (70, -30, 80), (150, 0, 70)): c.new_path(); c.arc(x + dx * s_, y + dy * s_, r_ * s_, 0, 7); fill(c, C(col))
    for x, y in ((300, 900), (2000, 870)): c.new_path(); c.move_to(x - 260, y + 60); c.line_to(x, y - 160); c.line_to(x + 260, y + 60); fill(c, C("8a7a9a"))  # peaks above clouds
    for x, y in ((300, 900), (2000, 870)): c.new_path(); c.move_to(x - 70, y - 100); c.line_to(x, y - 160); c.line_to(x + 70, y - 100); fill(c, C("f4f4f8"))


# ---------------------------------------------------------------- canyon flood view for the cold-open wide (valley town below the dam, dawn)
def town_dawn(c, w, h):
    """the town at dawn, asleep (lights off), the dam high above on the horizon between two cliffs"""
    _dawn_sky(c, w, h)
    _cliff(c, [(0, 300), (700, 260), (900, 860), (0, 860)], "8e7052", seed=5)
    _cliff(c, [(w, 280), (1700, 240), (1500, 860), (w, 860)], "9a7a5a", seed=6)
    c.new_path(); c.move_to(860, 330); c.line_to(1540, 330); c.line_to(1520, 720); c.line_to(880, 720); fill(c, C("c8c4ba"))
    c.rectangle(850, 316, 700, 20); fill(c, C("dedad2"))
    c.rectangle(0, 700, w, 220); fill(c, C("8aa880"))
    _houses(c, 1080, 9, seed=8, sc=1.0, x0=-60)
    _road(c, w, h, 1090)


SETS.update(dam_face=dam_face, dam_side=dam_side, canal=canal, base_ext=base_ext, parking=parking, peak_night=peak_night,
            valley_hill=valley_hill, sky_jump=sky_jump, town_dawn=town_dawn)
