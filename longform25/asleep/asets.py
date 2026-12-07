"""asleep sets (2400x1350, FLOOR=1080), all at NIGHT (story runs 7 PM → 9:15 PM; island_dawn + news_morning after).
highway_night, icecream_shop, cockpit, sky_night, main_street, market_night, bus_station, zoo_street, river_night, roofs_night,
island_dawn, living_night. Registered into SETS by `import asets` (kit.py). Sets are full of props (no empty walls)."""
from sets import SETS, MID, FLOOR, _wood_floor, _window, _clock, _frame_pic, _plant
from fsets import _grad, _sign, _clouds, _houses
from rsets import _road, _apart
from rlib import *
import random


def _stars(c, w, y1, n=140, seed=3):
    r = random.Random(seed)
    for _ in range(n):
        c.new_path(); c.arc(r.uniform(0, w), r.uniform(0, y1), r.uniform(1.2, 3.2), 0, 7); fill(c, (1, 1, .95), r.uniform(.3, .9))


def _moon(c, x, y, r=70):
    glow(c, x, y, r * 4, "c8d8ff", .18); c.new_path(); c.arc(x, y, r, 0, 7); fill(c, C("f2f0e0"))
    for dx, dy, rr in ((-20, -10, 14), (18, 22, 10), (25, -25, 8)): c.new_path(); c.arc(x + dx, y + dy, rr, 0, 7); fill(c, C("dcd8c4"))


def _skyline(c, w, y, seed, cols, lit=.8, hmin=120, hmax=520):
    r = random.Random(seed); x = -30
    while x < w:
        bw = r.uniform(110, 230); bh = r.uniform(hmin, hmax); c.rectangle(x, y - bh, bw, bh + 6); fill(c, C(r.choice(cols)))
        for yy in range(int(y - bh + 18), int(y - 10), 30):
            for xx in range(int(x + 12), int(x + bw - 16), 26):
                if r.random() < .5 * lit: c.rectangle(xx, yy, 12, 15); fill(c, C("ffd890"), .75)
        x += bw + r.uniform(6, 24)


def _lamp(c, x, yf, hgt=520, a=.2):
    c.rectangle(x - 7, yf - hgt, 14, hgt); fill(c, C("2a2e38")); c.rectangle(x - 7, yf - hgt, 70, 12); fill(c, C("2a2e38"))
    c.new_path(); ell(c, x + 60, yf - hgt + 16, 26, 12); fill(c, C("ffe8a8")); glow(c, x + 60, yf - hgt + 30, 260, "ffd890", a)


def _night_sky(c, w, y1, top="070a1a", bot="1e2a4a"): _grad(c, 0, 0, w, y1, top, bot); _stars(c, w, y1 * .7)


# ---------------------------------------------------------------- highway at night (bike ride)
def highway_night(c, w, h):
    _night_sky(c, w, 760); _moon(c, 1900, 200)
    _skyline(c, w, 760, 5, ["141a2c", "1a2036", "10141f"], .9)
    c.rectangle(0, 740, w, 60); fill(c, C("2a2e3a"))                                     # far barrier
    for x in range(0, w, 300): _lamp(c, x + 80, 820, 380, .16)
    c.rectangle(0, 800, w, h - 800); fill(c, C("33363f"))
    for y, wd in ((900, 10), (1010, 14), (1160, 18)):
        for x in range(-40, w, 300): c.rectangle(x, y, 150, wd); fill(c, C("e8e0b0"), .8)
    c.rectangle(0, 800, w, 12); fill(c, C("d8d4c8"), .6)
    _sign(c, 1500, 420, 520, 140, "DOWNTOWN  2 km", "1e6a3a", "f4f4f4", 44)
    c.rectangle(1600, 560, 14, 240); fill(c, C("5a5e68")); c.rectangle(1900, 560, 14, 240); fill(c, C("5a5e68"))


# ---------------------------------------------------------------- ice cream shop (owner asleep on the counter)
def icecream_shop(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "f6d8e4", "eac2d4")
    for x in range(0, w, 120): c.rectangle(x, 0, 60, 90); fill(c, C("f4f0f4"))
    c.rectangle(0, 90, w, 14); fill(c, C("d86a9a"))
    flav = [("VANILLA", "f8f0d8"), ("CHOCO", "7a4a30"), ("MINT", "9ae8c8"), ("BERRY", "e86a8a"), ("MANGO", "f8b840"), ("COOKIE", "d8c8b0")]
    for k, (nm, col) in enumerate(flav):                                                     # menu boards
        x = 180 + k * 340; c.new_path(); rrect(c, x, 170, 300, 200, 14); fill(c, C("3a2a3a"))
        c.new_path(); c.arc(x + 150, 245, 50, 0, 7); fill(c, C(col)); c.new_path(); c.move_to(x + 112, 270); c.line_to(x + 188, 270); c.line_to(x + 150, 350); fill(c, C("d8a050"))
        font(c, 30); text(c, nm, x + 150 - tw(c, nm) / 2, 205, C("fff4c8"))
    c.new_path(); rrect(c, 120, 600, 2160, 480, 16); fill(c, C("f4f4f8"))                    # freezer counter
    c.new_path(); rrect(c, 160, 620, 2080, 150, 10); fill(c, C("bfe4f2"), .7)
    for k in range(10):
        x = 200 + k * 205; c.new_path(); rrect(c, x, 650, 180, 100, 10); fill(c, C(["f8f0d8", "7a4a30", "9ae8c8", "e86a8a", "f8b840", "d8c8b0", "c8a0e8", "f4e070", "e8a8c8", "a8d8f8"][k]))
    c.rectangle(120, 790, 2160, 26); fill(c, C("d86a9a"))
    for x in range(140, 2280, 90): c.rectangle(x, 840, 40, 220); fill(c, C("f4c8d8"))
    for k in range(5): c.new_path(); rrect(c, 300 + k * 60, 520, 40, 80, 8); fill(c, C(["e86a8a", "f8b840", "9ae8c8", "c8a0e8", "f8f0d8"][k]))   # sprinkles jars
    c.new_path(); rrect(c, 1900, 470, 240, 130, 10); fill(c, C("3a3e4a")); c.new_path(); rrect(c, 1920, 490, 200, 70, 6); fill(c, C("9ac8a8"))  # till
    _clock(c, 2250, 300, 60, (7, 55)); _sign(c, 900, 30, 600, 50, "SCOOP CITY", "d86a9a", "ffffff", 34)
    _tiles(c, w, h, FLOOR)


def _tiles(c, w, h, y, a="f4e8f0", b="e0c8d8", s=150):
    c.rectangle(0, y, w, h - y); fill(c, C(a))
    for x in range(0, w + s, s): line(c, [(x, y), (x - (x - w / 2) * .35, h)], C(b), 3)
    for k in range(1, 6): yy = y + (h - y) * (k / 6) ** 1.4; line(c, [(0, yy), (w, yy)], C(b), 3)


# ---------------------------------------------------------------- airliner cockpit at night over the ocean
def cockpit(c, w, h):
    _grad(c, 0, 0, w, h, "1a1e28", "0e1016")
    # windscreen: 4 panes, night sky + moonlit ocean
    panes = [(160, 140, 520, 400), (720, 120, 460, 380), (1220, 120, 460, 380), (1720, 140, 520, 400)]
    for x, y, pw, ph in panes:
        c.save(); c.new_path(); rrect(c, x, y, pw, ph, 30); c.clip()
        _grad(c, x, y, pw, ph * .62, "0a1030", "2a3a6a"); _stars(c, w, y + ph * .5, 200, 7)
        _grad(c, x, y + ph * .62, pw, ph * .38, "1a2a48", "0a1424")
        for k in range(8): line(c, [(x + 40 + k * 60, y + ph * .7 + k % 3 * 20), (x + 70 + k * 60, y + ph * .7 + k % 3 * 20)], (.8, .85, 1, .35), 3)
        c.restore(); c.new_path(); rrect(c, x, y, pw, ph, 30); c.set_source_rgb(*C("2a2e38")); c.set_line_width(22); c.stroke()
    _moon(c, 1450, 220, 46)
    c.new_path(); c.move_to(0, 560); c.curve_to(600, 520, 1800, 520, w, 560); c.line_to(w, h); c.line_to(0, h); fill(c, C("2a2e38"))   # glareshield + panel
    r = random.Random(4)
    for k in range(6):                                                                        # screens
        x = 260 + k * 320; c.new_path(); rrect(c, x, 640, 260, 200, 10); fill(c, C("0a0e14"))
        if k in (1, 4):
            c.new_path(); c.arc(x + 130, 740, 70, 0, 7); fill(c, C("3a7ad8")); c.rectangle(x + 60, 740, 140, 70); fill(c, C("8a5a2a")); line(c, [(x + 60, 740), (x + 200, 740)], (1, 1, 1), 3)
        else:
            for j in range(5): c.rectangle(x + 20, 670 + j * 32, r.uniform(60, 220), 12); fill(c, C(r.choice(["4ae88a", "e8e84a", "4ac8e8", "f4f4f4"])), .8)
    for k in range(40):
        c.new_path(); c.arc(240 + (k % 20) * 100, 900 + (k // 20) * 70, 14, 0, 7); fill(c, C(r.choice(["3a3e48", "e8c040", "4ae88a", "e84a3a"])))
    c.new_path(); rrect(c, 1080, 900, 240, 300, 20); fill(c, C("3a3e48"))                       # throttle block
    for k in range(2): c.new_path(); rrect(c, 1130 + k * 90, 860, 50, 120, 10); fill(c, C("c8ccd4"))


# ---------------------------------------------------------------- night sky over clouds (plane exterior)
def sky_night(c, w, h):
    _grad(c, 0, 0, w, h, "050818", "26345e"); _stars(c, w, 900, 260, 11); _moon(c, 400, 260, 80)
    r = random.Random(8)
    for k in range(22):
        x = r.uniform(-200, w); y = r.uniform(900, 1300); s_ = r.uniform(1.5, 3)
        for dx, dy, rr in ((0, 0, 60), (70, -25, 70), (140, 0, 56), (70, 20, 60)): c.new_path(); c.arc(x + dx * s_, y + dy * s_, rr * s_, 0, 7); fill(c, C("3a4a72"), .85)
    _grad(c, 0, 1180, w, 170, "1a2648", "0a1428")


# ---------------------------------------------------------------- Main Street at night with the CITY BANK
def main_street(c, w, h):
    _night_sky(c, w, 500)
    _skyline(c, w, 520, 9, ["141a2c", "1a2036"], .7, 200, 420)
    _apart(c, 0, 520, 260, 1000, "5a4a5a", floors=6, seed=3)
    c.rectangle(560, 300, 1180, 700); fill(c, C("d8d0c0"))                                     # bank facade
    c.new_path(); c.move_to(520, 310); c.line_to(1150, 130); c.line_to(1780, 310); fill(c, C("e4dccc"))
    c.rectangle(520, 300, 1260, 30); fill(c, C("c8c0b0")); _sign(c, 860, 340, 580, 76, "CITY BANK", "2a3a5a", "f4e8c8", 48)
    for k in range(6): c.rectangle(620 + k * 200, 440, 60, 560); fill(c, C("f0e8d8")); c.rectangle(610 + k * 200, 430, 80, 24); fill(c, C("c8c0b0"))
    c.rectangle(1040, 640, 220, 360); fill(c, C("2a2420")); glow(c, 1150, 820, 260, "ffd890", .25)       # open door, light inside
    c.rectangle(560, 990, 1180, 30); fill(c, C("b8b0a0")); c.rectangle(600, 1020, 1100, 30); fill(c, C("a8a090"))   # steps
    _apart(c, 1800, 620, 220, 1000, "4a5a6a", floors=6, seed=5)
    for x, nm, col in ((1850, "PHONES", "3a8ad8"), (2120, "CAFE", "d86a3a")): _sign(c, x, 820, 240, 60, nm, col, "ffffff", 30)
    _road(c, w, h, 1080)
    for x in (300, 1900): _lamp(c, x, 1090, 560, .22)


# ---------------------------------------------------------------- night market (chase)
def market_night(c, w, h):
    _night_sky(c, w, 600); _skyline(c, w, 700, 12, ["161a28", "1c2232"], .8)
    for k in range(40):                                                                       # string lights
        x = k * 62; y = 260 + 40 * math.sin(k * .5) ** 2
        c.new_path(); c.arc(x, y, 9, 0, 7); fill(c, C(["ffd24a", "ff8a5a", "8ad8ff", "ff6aa8"][k % 4])); glow(c, x, y, 40, "ffd890", .2)
    line(c, [(k * 62, 260 + 40 * math.sin(k * .5) ** 2) for k in range(41)], C("2a2a30"), 3)
    r = random.Random(6)
    for k in range(5):                                                                        # stalls
        x = 40 + k * 480; col = ["d83a3a", "3a8ad8", "f2a030", "4ab06a", "c84ad8"][k]
        for j in range(6): c.rectangle(x + j * 70, 520, 70, 80); fill(c, C(col) if j % 2 == 0 else C("f4f0e4"))
        c.rectangle(x + 10, 600, 12, 480); fill(c, C("5a4030")); c.rectangle(x + 400, 600, 12, 480); fill(c, C("5a4030"))
        c.new_path(); rrect(c, x, 820, 420, 260, 8); fill(c, C("8a6040"))
        for j in range(16):
            c.new_path(); c.arc(x + 40 + (j % 8) * 46, 800 - (j // 8) * 36, 20, 0, 7); fill(c, C(r.choice(["e84a3a", "f2c230", "4ab06a", "f2902a", "8a3ad8"])))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("3a3640"))
    for x in range(0, w, 180): line(c, [(x, FLOOR), (x - (x - w / 2) * .4, h)], C("2e2a34"), 3)


# ---------------------------------------------------------------- bus station interior at night
def bus_station(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "c8ccd4", "aeb4be")
    for k in range(4):                                                                        # big windows to the night bays
        x = 120 + k * 560; c.new_path(); rrect(c, x, 140, 480, 520, 8); fill(c, C("0e1424"))
        _grad(c, x + 10, 150, 460, 500, "0a1020", "1e2a40")
        c.new_path(); rrect(c, x + 40, 420, 400, 190, 20); fill(c, C("3a6ad8"))                 # parked bus
        for j in range(5): c.rectangle(x + 60 + j * 74, 440, 60, 60); fill(c, C("a8d0e8"), .6)
        c.rectangle(x, 400, 480, 10); fill(c, C("8a909a"))
    c.new_path(); rrect(c, 860, 40, 680, 90, 8); fill(c, C("1a1e26"))                            # departures board
    font(c, 34); text(c, "DEPARTURES  19:05  19:20  19:40", 890, 98, C("ffb84a"))
    for k in range(3):                                                                        # benches
        x = 200 + k * 760; c.new_path(); rrect(c, x, 880, 520, 40, 10); fill(c, C("3a6ad8")); c.new_path(); rrect(c, x, 790, 520, 70, 10); fill(c, C("2e58b8"))
        for lx in (30, 470): c.rectangle(x + lx, 920, 20, 160); fill(c, C("5a5e68"))
    c.new_path(); rrect(c, 2180, 620, 180, 460, 10); fill(c, C("d83a3a")); c.new_path(); rrect(c, 2205, 650, 130, 250, 6); fill(c, C("f4e8c8"), .8)   # vending
    _clock(c, 600, 90, 50, (7, 40)); _plant(c, 1950, FLOOR, 1.2)
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("8a8e96"))
    for x in range(0, w + 150, 150): line(c, [(x, FLOOR), (x - (x - w / 2) * .35, h)], C("7a7e86"), 3)


# ---------------------------------------------------------------- zoo street at night (gate open)
def zoo_street(c, w, h):
    _night_sky(c, w, 700); _moon(c, 2050, 180, 60)
    r = random.Random(2)
    for k in range(9):
        x = k * 290 + 40
        c.rectangle(x - 14, 600, 28, 300); fill(c, C("3a2a1e"))
        for dx, dy, rr in ((0, -40, 110), (-80, 20, 90), (80, 20, 90), (0, 60, 90)): c.new_path(); c.arc(x + dx, 560 + dy, rr, 0, 7); fill(c, C(r.choice(["1e3a2a", "24442e", "1a3424"])))
    c.rectangle(0, 860, w, 20); fill(c, C("5a5e68"))                                          # fence
    for x in range(0, w, 40): c.rectangle(x, 700, 8, 180); fill(c, C("5a5e68"))
    c.rectangle(860, 440, 30, 640); fill(c, C("6a5a4a")); c.rectangle(1510, 440, 30, 640); fill(c, C("6a5a4a"))   # gate posts
    c.new_path(); rrect(c, 820, 360, 760, 110, 16); fill(c, C("2a6a3a")); font(c, 64); text(c, "CITY ZOO", 1200 - tw(c, "CITY ZOO") / 2, 440, C("f4e8a8"))
    c.save(); c.translate(890, 1080); c.rotate(-.6); c.rectangle(0, -360, 300, 360); fill(c, C("5a5e68"), .9); c.restore()  # gate swung open
    c.rectangle(890, 700, 620, 380); fill(c, C("0e1a14"))
    c.rectangle(1960, 640, 300, 30); fill(c, C("3a6ad8")); c.rectangle(1980, 670, 14, 410); fill(c, C("3a3e48")); c.rectangle(2230, 670, 14, 410); fill(c, C("3a3e48"))   # bus stop
    _sign(c, 1990, 560, 230, 60, "BUS 7", "3a6ad8", "ffffff", 32)
    for x in (300, 1750): _lamp(c, x, 1090, 520, .22)
    _road(c, w, h, 1080)


# ---------------------------------------------------------------- river at night (train stopped on the bridge)
def river_night(c, w, h):
    _night_sky(c, w, 700); _skyline(c, w, 700, 14, ["141a2c", "1a2036"], .9, 150, 480)
    _grad(c, 0, 700, w, h - 700, "1a2a48", "0a1424")
    r = random.Random(5)
    for _ in range(90): x = r.uniform(0, w); y = r.uniform(720, h); line(c, [(x, y), (x + r.uniform(30, 90), y)], C("ffd890"), 3); c.set_source_rgba(0, 0, 0, 0)
    c.rectangle(0, 520, w, 50); fill(c, C("5a4a3a"))                                          # rail bridge deck
    for x in range(0, w, 200):
        c.rectangle(x + 80, 570, 40, 600); fill(c, C("4a3e30"))
        line(c, [(x, 520), (x + 100, 380), (x + 200, 520)], C("6a5a48"), 14)
    line(c, [(0, 380), (w, 380)], C("6a5a48"), 14)


# ---------------------------------------------------------------- rooftops at night (ladder crossing)
def roofs_night(c, w, h):
    _night_sky(c, w, 800); _moon(c, 300, 200, 60)
    _skyline(c, w, 900, 16, ["141a2c", "1a2036", "10141f"], .8, 200, 600)
    for x, top, col in ((0, 820, "4a3e48"), (1500, 860, "3e4a52")):
        c.rectangle(x, top, 900, h - top); fill(c, C(col)); c.rectangle(x, top, 900, 22); fill(c, C("6a5e64"))
        c.new_path(); rrect(c, x + 200, top - 140, 160, 140, 8); fill(c, C("5a5e68"))              # vents
        c.new_path(); c.arc(x + 600, top - 50, 50, 0, 7); fill(c, C("8a8e96"))
        c.rectangle(x + 700, top - 260, 14, 260); fill(c, C("3a3e48")); line(c, [(x + 640, top - 260), (x + 780, top - 260)], C("3a3e48"), 8)   # antenna
    c.rectangle(900, 1000, 600, 350); fill(c, C("0a0c14"))                                    # the gap (alley below)
    for y in range(1060, h, 60):
        for x in range(940, 1460, 70): c.rectangle(x, y, 22, 26); fill(c, C("ffd890"), .3)


# ---------------------------------------------------------------- small island runway at dawn
def island_dawn(c, w, h):
    _grad(c, 0, 0, w, 760, "3a4a7a", "f4b07a"); glow(c, 1700, 760, 600, "ffd890", .5)
    c.new_path(); c.arc(1700, 770, 90, 0, 7); fill(c, C("ffe0a0"))
    _grad(c, 0, 760, w, h - 760, "4a6a8a", "1e3a58")
    c.new_path(); c.move_to(200, 900); c.curve_to(500, 760, 1900, 760, 2300, 900); c.line_to(2300, h); c.line_to(200, h); fill(c, C("c8b888"))
    c.new_path(); c.move_to(300, 940); c.line_to(2200, 940); c.line_to(2300, 1150); c.line_to(200, 1150); fill(c, C("4a4c54"))   # runway
    for x in range(400, 2200, 220): c.rectangle(x, 1035, 120, 14); fill(c, C("f4f4f4"))
    for k in range(6):                                                                        # palm trees
        x = 260 + k * 400; c.rectangle(x, 640, 20, 280); fill(c, C("6a4a2a"))
        for a in range(6): line(c, [(x + 10, 640), (x + 10 + 130 * math.cos(a * 1.05 + .3), 640 + 60 * math.sin(a * 1.05 + .3) - 30)], C("2a6a3a"), 22)
    c.new_path(); rrect(c, 1900, 760, 200, 160, 8); fill(c, C("e8e0d0")); c.rectangle(1960, 640, 80, 120); fill(c, C("d8d0c0"))   # tiny tower
    c.new_path(); rrect(c, 1940, 600, 120, 50, 8); fill(c, C("8ad0e8"))


# ---------------------------------------------------------------- living room at night (TV humming)
def living_night(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "3a3450", "2e2a42")
    _window(c, 1500, 220, 420, 360, sky=("0a1030", "1e2a4a"), night=True, curtain="6a4a7a")
    c.new_path(); rrect(c, 300, 420, 760, 440, 12); fill(c, C("1a1a20")); c.new_path(); rrect(c, 330, 450, 700, 380, 6); fill(c, C("8a8e9a"))   # TV (grey)
    c.rectangle(560, 860, 240, 40); fill(c, C("1a1a20")); c.new_path(); rrect(c, 200, 900, 960, 180, 10); fill(c, C("6a4a3a"))
    for k in range(4): _frame_pic(c, 1250 + k * 260, 300 if k % 2 else 640, 150, 110, k)
    _plant(c, 2200, FLOOR, 1.4)
    _wood_floor(c, w, h, FLOOR, C("6a4a3a"))


SETS.update({k: v for k, v in dict(highway_night=highway_night, icecream_shop=icecream_shop, cockpit=cockpit, sky_night=sky_night,
                                    main_street=main_street, market_night=market_night, bus_station=bus_station, zoo_street=zoo_street,
                                    river_night=river_night, roofs_night=roofs_night, island_dawn=island_dawn, living_night=living_night).items()})


def hilltop(c, w, h):
    """grassy hilltop at night, the city lights far below, no rain (tower drawn in the shot)"""
    _night_sky(c, w, 800); _moon(c, 1900, 180, 60)
    _skyline(c, w, 900, 21, ["141a2c", "1a2036"], .9, 60, 220)
    c.new_path(); c.move_to(0, 880); c.curve_to(600, 760, 1800, 760, w, 880); c.line_to(w, h); c.line_to(0, h); fill(c, C("1e3424"))
    r = random.Random(3)
    for _ in range(140): x = r.uniform(0, w); y = r.uniform(900, h); line(c, [(x, y), (x + r.uniform(-6, 6), y - r.uniform(14, 30))], C("2e4a34"), 3)
    c.new_path(); c.move_to(900, 1350); c.curve_to(1000, 1100, 1100, 1050, 1110, 1000); c.line_to(1170, 1000); c.curve_to(1200, 1100, 1350, 1200, 1500, 1350); fill(c, C("5a5448"))


SETS["hilltop"] = hilltop
