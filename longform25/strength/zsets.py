"""shift sets (registered into SETS / MID). World 2400x1350, baked + blurred by rlib.bake(); sharp story props live in kit.py."""
from rlib import *
from sets import SETS, MID, FLOOR, _window, _clock, _frame_pic, _plant, _wood_floor
from fsets import _grad, _sign, _clouds, _pine, _tree, _houses
from rsets import _road, _apart
import random


# ------------------------------------------------------------------ c01 HILL CITY: steep street (left) → flat crossing (right)
HILL_X = 1350                                  # slope ends here, flat road to the right


def road_y(x):
    """feet line of the road centre at world x (bus wheels, animals)"""
    return 640 + .37 * x if x < HILL_X else 640 + .37 * HILL_X


def road_ang(x): return math.atan(.37) if x < HILL_X else 0.


def hill_city(c, w, h):
    _grad(c, 0, 0, w, h, "8cc4ea", "f4e8cc")
    _clouds(c, w, ((260, 120, 1), (1300, 90, .8), (2050, 160, .9)), "fbfaf4")
    r = random.Random(4)
    for k in range(12):                                                    # far skyline
        x = k * 220 - 40; top = r.randint(140, 380); c.rectangle(x, top, 200, 800); fill(c, mix(C("9ab4cc"), C("c8d4dc"), r.random() * .5))
        for wy in range(top + 30, 760, 50):
            for wx in range(x + 20, x + 190, 44): c.rectangle(wx, wy, 22, 26); fill(c, C("dce8f0"), .6)
    for k in range(9):                                                     # buildings stepping down the hill (far side of the road)
        x = k * 270 - 60; base = road_y(min(x + 135, HILL_X + 200)) - 60; col = ["d8a888", "a8b8c8", "e8d4b0", "b8c8a8", "d8b4b4", "c8b8e0"][k % 6]
        _apart(c, x, 250, base - 420 - (k % 3) * 60, base, col, 4, True, k + 1)
    for x in range(-100, w + 100, 20):                                     # far sidewalk strip
        y = road_y(x) - 70; c.rectangle(x, y - 40, 22, 42); fill(c, C("c8c2b2"))
    c.new_path(); c.move_to(-100, road_y(-100) - 40)
    for x in range(-100, w + 120, 40): c.line_to(x, road_y(x) - 40)
    for x in range(w + 120, -140, -40): c.line_to(x, road_y(x) + 150)
    c.close_path(); fill(c, C("4a4a52"))                                   # asphalt band (follows the slope)
    for x in range(0, w, 180):                                             # centre dashes
        line(c, [(x, road_y(x) + 55), (x + 90, road_y(x + 90) + 55)], C("f0e0a0"), 7)
    for k in range(7): c.rectangle(1760 + k * 64, road_y(1800) - 36, 40, 186); fill(c, C("f0f0e8"))      # zebra crossing
    c.new_path(); c.move_to(-100, road_y(-100) + 150)
    for x in range(-100, w + 120, 40): c.line_to(x, road_y(x) + 150)
    c.line_to(w + 120, h); c.line_to(-100, h); c.close_path(); fill(c, C("bdb6a6"))                      # near sidewalk
    _sign(c, 520, road_y(560) - 330, 230, 64, "STEEP 18%", "e8c040", "1a1a1e", 30)
    line(c, [(635, road_y(560) - 266), (635, road_y(635) - 70)], C("5a5a60"), 8)


SETS["hill_city"] = hill_city


# ------------------------------------------------------------------ c02 ZOO REPTILE HOUSE (dark, glowing tanks)
def reptile_house(c, w, h):
    c.rectangle(0, 0, w, FLOOR); fill(c, C("1e2a26"))
    for x in range(0, w, 160): line(c, [(x, 0), (x, FLOOR)], (0, 0, 0, .15), 3)
    _sign(c, 860, 90, 680, 96, "REPTILE HOUSE", "3a5a3a", "e8f0c8", 52)
    for k, (x, kind) in enumerate(((90, "snake"), (560, "frog"), (1030, "lizard"), (1500, "turtle"), (1970, "mimic"))):
        y0, ww, hh = 300, 360, 380
        c.new_path(); rrect(c, x - 14, y0 - 14, ww + 28, hh + 28, 10); fill(c, C("3a3a34"))
        g = cairo.LinearGradient(0, y0, 0, y0 + hh); g.add_color_stop_rgb(0, *C("5a8a6a" if kind != "mimic" else "4a6a5a")); g.add_color_stop_rgb(1, *C("2a4a3a"))
        c.new_path(); c.rectangle(x, y0, ww, hh); c.set_source(g); c.fill()
        glow(c, x + ww / 2, y0 + 40, 260, "c8f0a0", .25)
        c.rectangle(x, y0 + hh - 70, ww, 70); fill(c, C("8a7a5a"))                    # sand/bark floor
        line(c, [(x + 30, y0 + hh - 120), (x + ww - 40, y0 + hh - 200)], C("5a4030"), 18)  # branch
        for j in range(4): c.new_path(); ell(c, x + 60 + j * 80, y0 + hh - 80, 30, 50, .4); fill(c, C("3a6a3a"))
        c.rectangle(x + ww / 2 - 70, y0 + hh + 40, 140, 44); fill(c, C("d8d0b0"))     # label plate
        font(c, 22); lb = {"snake": "PYTHON", "frog": "TREE FROG", "lizard": "IGUANA", "turtle": "TORTOISE", "mimic": "GECKO"}[kind]
        text(c, lb, x + ww / 2 - tw(c, lb) / 2, y0 + hh + 70, C("2a2a2a"))
        c.new_path(); c.rectangle(x, y0, ww, hh); c.set_source_rgba(1, 1, 1, .05); c.fill()
        line(c, [(x + 40, y0 + 20), (x + 120, y0 + hh - 100)], (1, 1, 1, .08), 18)   # glass glare
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("2a2a28"))
    for x in range(0, w, 120): line(c, [(x, FLOOR), (x - 80, h)], (0, 0, 0, .2), 3)


SETS["reptile_house"] = reptile_house


# ------------------------------------------------------------------ c04 GYM CLASS (empty, folded bleachers — not a game night)
def gym_class(c, w, h):
    c.rectangle(0, 0, w, h); fill(c, C("c8b89a"))
    c.rectangle(0, 0, w, 260); fill(c, C("8a7a64"))
    for x in range(0, w, 300):
        c.rectangle(x + 40, 60, 220, 130); fill(c, C("b8d0e0")); line(c, [(x + 150, 60), (x + 150, 190)], C("6a5a48"), 8)
    for k in range(5): c.rectangle(0, 300 + k * 20, w, 10); fill(c, C("b0a084"))
    c.rectangle(300, 560, 1100, 500); fill(c, C("9a7a5a"))                          # folded bleachers against the wall
    for k in range(12): c.rectangle(300, 570 + k * 40, 1100, 8); fill(c, C("7a5a40"))
    _sign(c, 1650, 380, 420, 90, "GO TIGERS", "c8302a", "fbf4e0", 44)
    c.rectangle(1900, 520, 260, 170); fill(c, (1, 1, 1)); c.rectangle(1905, 525, 250, 160); fill(c, C("f4f4f4"))  # hoop board
    c.rectangle(1990, 610, 80, 60); c.set_source_rgb(*C("c8302a")); c.set_line_width(5); c.stroke()
    c.new_path(); ell(c, 2030, 700, 60, 12); c.set_source_rgb(*C("e85a2a")); c.set_line_width(6); c.stroke()
    for k in range(6): line(c, [(1975 + k * 22, 702), (1990 + k * 16, 780)], (1, 1, 1, .7), 2)
    for k in range(4): c.new_path(); c.arc(1600 + k * 60, 1040, 28, 0, 7); fill(c, C(["e86a2a", "f4f4f4", "3a6ad8", "e86a2a"][k]))   # balls in a rack
    c.rectangle(1560, 1060, 280, 20); fill(c, C("6a6a70"))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("d8a868"))
    for x in range(0, w, 70): line(c, [(x, FLOOR), (x - 40, h)], (0, 0, 0, .06), 3)
    c.new_path(); ell(c, 1200, FLOOR + 140, 520, 70); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(6); c.stroke()


SETS["gym_class"] = gym_class


# ------------------------------------------------------------------ c06 SEA DAY (cruise ship + rocks happen sharp in kit)
SEA_Y = 640                    # horizon line


def sea_day(c, w, h):
    _grad(c, 0, 0, w, SEA_Y, "6aa8e0", "d8ecf6")
    _clouds(c, w, ((300, 140, 1.1), (1200, 90, .8), (2000, 170, 1.)), "fbfaf4")
    c.new_path(); c.move_to(1700, SEA_Y); c.curve_to(1850, 470, 2150, 440, 2450, 520); c.line_to(2450, SEA_Y); fill(c, C("8a9aa8"))   # far headland
    g = cairo.LinearGradient(0, SEA_Y, 0, h); g.add_color_stop_rgb(0, *C("4a8ac0")); g.add_color_stop_rgb(1, *C("1e4a7a"))
    c.rectangle(0, SEA_Y, w, h - SEA_Y); c.set_source(g); c.fill()
    r = random.Random(3)
    for k in range(140):
        y = SEA_Y + r.random() ** 1.6 * (h - SEA_Y); x = r.uniform(0, w); L_ = 20 + (y - SEA_Y) * .12
        line(c, [(x, y), (x + L_, y)], (1, 1, 1, .25), 2 + (y - SEA_Y) * .006)


SETS["sea_day"] = sea_day


# ------------------------------------------------------------------ c07 HARBOR at dusk (old brick factory on the docks)
def harbor(c, w, h):
    _grad(c, 0, 0, w, 760, "3a3a6a", "e8946a")
    glow(c, 1900, 700, 500, "ffb070", .5)
    for k, x in enumerate((200, 2050)):                                        # dock cranes
        line(c, [(x, 760), (x, 260)], C("2a2a3a"), 18); line(c, [(x - 60, 300), (x + 360, 280)], C("2a2a3a"), 14)
        line(c, [(x + 300, 284), (x + 300, 470)], C("2a2a3a"), 4)
    c.rectangle(560, 300, 1300, 470); fill(c, C("7a3e2e"))                       # factory block
    for k in range(6): c.rectangle(560 + k * 220, 240, 220, 70); fill(c, C("6a3426")); c.new_path(); c.move_to(560 + k * 220, 240); c.line_to(670 + k * 220, 190); c.line_to(780 + k * 220, 240); fill(c, C("5a2c20"))
    for k in range(5):
        x = 620 + k * 250
        for row in range(2):
            c.rectangle(x, 360 + row * 170, 150, 120); fill(c, C("2a3040"))
            if (k + row) % 3 == 1: line(c, [(x + 20, 370 + row * 170), (x + 120, 470 + row * 170)], C("8a9aaa"), 4)
    c.rectangle(1080, 620, 260, 150); fill(c, C("3a2a24")); _sign(c, 900, 300 - 4, 620, 70, "HARBOR WORKS 1921", "3a2a24", "e8d8b0", 30)
    line(c, [(1500, 240), (1500, 120)], C("4a2a20"), 60)                         # chimney
    c.rectangle(0, 760, w, 120); fill(c, C("5a5a60"))                            # dock
    for x in range(0, w, 160): c.rectangle(x, 760, 6, 120); fill(c, C("4a4a50"))
    g = cairo.LinearGradient(0, 880, 0, h); g.add_color_stop_rgb(0, *C("3a5a7a")); g.add_color_stop_rgb(1, *C("1a2a40"))
    c.rectangle(0, 880, w, h - 880); c.set_source(g); c.fill()
    for k in range(40): r = random.Random(k); x = r.uniform(0, w); y = r.uniform(900, h); line(c, [(x, y), (x + 60, y)], (1, .7, .5, .3), 3)


SETS["harbor"] = harbor


def factory_in(c, w, h):
    c.rectangle(0, 0, w, h); fill(c, C("3a3634"))
    for x in range(0, w, 300):                                                  # high dirty windows with light shafts
        c.rectangle(x + 60, 80, 180, 220); fill(c, C("8a9aa0"))
        for k in range(3): line(c, [(x + 60 + k * 60, 80), (x + 60 + k * 60, 300)], C("2a2624"), 6)
        g = cairo.LinearGradient(x + 60, 300, x + 260, 1080); g.add_color_stop_rgba(0, 1, .95, .8, .14); g.add_color_stop_rgba(1, 1, .95, .8, 0)
        c.new_path(); c.move_to(x + 60, 300); c.line_to(x + 240, 300); c.line_to(x + 420, FLOOR); c.line_to(x + 160, FLOOR); c.close_path(); c.set_source(g); c.fill()
    for x in (0, 800, 1600, 2400): c.rectangle(x - 30, 0, 60, FLOOR); fill(c, C("2a2624"))   # steel pillars
    line(c, [(0, 60), (w, 60)], C("2a2624"), 30)
    for k in range(4): c.rectangle(200 + k * 520, 760, 300, 320); fill(c, C("4a4440")); c.rectangle(220 + k * 520, 780, 260, 30); fill(c, C("5a524c"))  # old machines
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("2a2826"))
    for x in range(0, w, 140): line(c, [(x, FLOOR), (x - 90, h)], (0, 0, 0, .25), 3)


SETS["factory_in"] = factory_in


# ------------------------------------------------------------------ c06 OLD TOWN for the flood (water is sharp in the shot)
def old_town(c, w, h):
    _grad(c, 0, 0, w, h, "8a96a4", "c8ccd0")
    for k in range(10):
        x = k * 250 - 60; top = 380 + (k % 3) * 60; col = ["c8a888", "a8b4a0", "d8c4a0", "b8a4b4"][k % 4]
        c.rectangle(x, top, 230, 900); fill(c, C(col))
        c.new_path(); c.move_to(x - 10, top); c.line_to(x + 115, top - 100); c.line_to(x + 240, top); fill(c, C("7a5a4a"))
        for row in range(3):
            for j in range(2): c.rectangle(x + 40 + j * 100, top + 50 + row * 130, 60, 80); fill(c, C("3a4a5a"))
    _sign(c, 1100, 300, 300, 60, "OLD TOWN", "4a3a2a", "e8d8b0", 30)
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("6a6a6a"))


SETS["old_town"] = old_town


# ------------------------------------------------------------------ CRANE'S LAB (dark, green specimen tanks, desk)
def crane_lab(c, w, h):
    c.rectangle(0, 0, w, FLOOR); fill(c, C("1a2226"))
    for x in range(0, w, 200): line(c, [(x, 0), (x, FLOOR)], (0, 0, 0, .25), 4)
    for k, x in enumerate((150, 450, 1850, 2150)):                               # glowing specimen tanks
        c.new_path(); rrect(c, x, 300, 200, 640, 90); fill(c, C("2e5a4a")); glow(c, x + 100, 600, 300, "6af0b0", .25)
        for j in range(6): c.new_path(); c.arc(x + 60 + (j * 37) % 90, 880 - j * 90, 8 + j % 3 * 3, 0, 7); fill(c, (1, 1, 1, .25))
        c.rectangle(x - 10, 940, 220, 140); fill(c, C("2a2e32")); c.rectangle(x - 10, 260, 220, 50); fill(c, C("2a2e32"))
    c.new_path(); rrect(c, 820, 160, 760, 420, 16); fill(c, C("0c1418"))           # wall screen: DNA + lizard scan
    for k in range(40):
        a = k * .35; line(c, [(900 + k * 15, 370 + 80 * math.sin(a)), (900 + k * 15, 370 - 80 * math.sin(a))], (.4, 1, .6, .5), 3)
    font(c, 34); text(c, "SUBJECT: MIMIC", 1050, 540, C("6af0b0"))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("20262a"))
    for x in range(0, w, 120): line(c, [(x, FLOOR), (x - 70, h)], (0, 0, 0, .3), 3)


SETS["crane_lab"] = crane_lab


# ------------------------------------------------------------------ c09–c12 FOREST + CAMP
def _forest(c, w, h, sky_top, sky_bot, ground, tree_far, tree_near, glow_col=None, dense=1.):
    _grad(c, 0, 0, w, h, sky_top, sky_bot)
    if glow_col: glow(c, 1200, 760, 1100, glow_col, .5)
    r = random.Random(12)
    for layer, (col, n, sc, yb) in enumerate(((tree_far, int(26 * dense), .7, 900), (tree_near, int(14 * dense), 1.1, 1000))):
        for k in range(n):
            x = r.uniform(-100, w + 100); hh = r.uniform(380, 620) * sc; ww = hh * .32
            line(c, [(x, yb), (x, yb - hh * .3)], mix(C(col), (0, 0, 0), .3), 14 * sc)
            for j in range(4):
                ty = yb - hh * .25 - j * hh * .2; tw_ = ww * (1 - j * .2)
                c.new_path(); c.move_to(x - tw_, ty); c.line_to(x, ty - hh * .32); c.line_to(x + tw_, ty); c.close_path(); fill(c, C(col))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C(ground))
    for k in range(80): x = r.uniform(0, w); y = r.uniform(FLOOR, h); line(c, [(x, y), (x + 4, y - 18)], mix(C(ground), (0, 0, 0), .2), 3)


def forest_edge(c, w, h): _forest(c, w, h, "f4b884", "fbe4c4", "6a7a4a", "4a5a4a", "2e3e32", "ffc890", .8)
def forest(c, w, h): _forest(c, w, h, "8ab0a0", "c8dcc8", "5a6a3a", "4a6a4a", "2e4a34")
def forest_fire(c, w, h): _forest(c, w, h, "3a1a10", "d8602a", "3a2a1a", "2a1a14", "1a100c", "ff8a3a")


def camp_lake(c, w, h):
    """summer camp at night: lake in front, cabins + tents on the far shore, hills behind"""
    _grad(c, 0, 0, w, 760, "1a1430", "6a3a4a")
    c.new_path(); c.move_to(0, 700); c.curve_to(500, 520, 900, 560, 1300, 640); c.curve_to(1700, 560, 2100, 520, 2400, 620); c.line_to(2400, 760); c.line_to(0, 760); fill(c, C("1e1e2a"))
    c.rectangle(0, 740, w, 120); fill(c, C("2a2a22"))
    for k in range(5):
        x = 300 + k * 420; c.rectangle(x, 650, 180, 100); fill(c, C("4a3a2a")); c.new_path(); c.move_to(x - 20, 650); c.line_to(x + 90, 590); c.line_to(x + 200, 650); fill(c, C("3a2a1e"))
        c.rectangle(x + 60, 680, 40, 40); fill(c, C("ffd27a"))
    for k in range(6):
        x = 220 + k * 380; c.new_path(); c.move_to(x, 760); c.line_to(x + 60, 690); c.line_to(x + 120, 760); fill(c, C(["e8604a", "4a8ac8", "f0c040"][k % 3]))
    _sign(c, 1000, 520, 400, 60, "CAMP PINE LAKE", "3a2a1a", "e8d8b0", 30)
    g = cairo.LinearGradient(0, 860, 0, 950); g.add_color_stop_rgb(0, *C("2a3048")); g.add_color_stop_rgb(1, *C("1a2038"))
    c.rectangle(0, 860, w, 90); c.set_source(g); c.fill()                         # the lake (middle band)
    c.rectangle(0, 950, w, h - 950); fill(c, C("5a5040"))                         # near beach (cast stands here)
    for k in range(60): r = random.Random(k); x = r.uniform(0, w); y = r.uniform(960, h); c.new_path(); c.arc(x, y, r.uniform(2, 5), 0, 7); fill(c, C("6a6050"))
    line(c, [(0, 950), (w, 950)], (1, 1, 1, .25), 4)


SETS.update(forest_edge=forest_edge, forest=forest, forest_fire=forest_fire, camp_lake=camp_lake)
