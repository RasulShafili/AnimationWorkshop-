"""reaction sets: rainy hill road, rainy street, storm bus stop, batting cage, city street with balconies, TV studio, Dr Reyes lab,
racing sim / esports hall, theme park (wide, queue, high), control booth. World 2400x1350, FLOOR = 1080 (people stand at y 1080–1120).
Key story objects (bus, coaster train/track, stroller, flower pot, machines) are drawn SHARP per shot in rcast.py, not here."""
from sets import SETS, MID, FLOOR, _wood_floor, _window, _clock, _frame_pic, _plant
from fsets import _grad, _sign, _clouds, _tree, _pine, _rain, _houses
from rlib import *


def _road(c, w, h, y0=1090, wet=False):
    c.rectangle(0, y0, w, 30); fill(c, C("7a766c")); c.rectangle(0, y0 + 30, w, h - y0 - 30); fill(c, C("3a3c44" if wet else "4a4a52"))
    for x in range(40, w, 260): c.rectangle(x, y0 + 140, 140, 14); fill(c, C("e8e0b0"))
    if wet:
        r = random.Random(3)
        for k in range(40):
            x = r.uniform(0, w); y = r.uniform(y0 + 40, h - 10); c.new_path(); ell(c, x, y, r.uniform(40, 120), r.uniform(4, 9)); fill(c, (.6, .7, .85, .18))


def _apart(c, x, wd, top, base, col, floors=5, balc=False, seed=1):
    r = random.Random(seed); c.rectangle(x, top, wd, base - top); fill(c, C(col))
    c.rectangle(x - 10, top - 20, wd + 20, 24); fill(c, mix(C(col), (0, 0, 0), .25))
    fh = (base - top - 60) / floors
    for f_ in range(floors):
        y = top + 30 + f_ * fh
        for k in range(3):
            wx = x + 30 + k * (wd - 60) / 3; ww = (wd - 60) / 3 - 30
            c.rectangle(wx, y + 18, ww, fh * .5); fill(c, C("d8e6ee") if r.random() > .3 else C("f0dca0"))
            line(c, [(wx + ww / 2, y + 18), (wx + ww / 2, y + 18 + fh * .5)], C("f4f4f4"), 4)
        if balc and f_ < floors - 1:
            c.rectangle(x + 20, y + fh * .72, wd - 40, 10); fill(c, C("e8e4dc"))
            for bx in range(int(x + 24), int(x + wd - 20), 18): line(c, [(bx, y + fh * .72 - 46), (bx, y + fh * .72)], C("3a3e48"), 3)
            line(c, [(x + 20, y + fh * .72 - 46), (x + wd - 20, y + fh * .72 - 46)], C("3a3e48"), 5)


# ------------------------------------------------------------------ c01 rainy hill road (wide, bus comes down from the upper left)
def hill_road(c, w, h):
    _grad(c, 0, 0, w, 900, "5a6474", "9aa2ac")
    _clouds(c, w, ((200, 120, 1.4), (900, 90, 1.2), (1700, 140, 1.5)), "7a8290")
    c.new_path(); c.move_to(0, 380); c.curve_to(700, 420, 1300, 760, 2400, 820); c.line_to(2400, h); c.line_to(0, h); fill(c, C("5a6a5a"))
    r = random.Random(7)
    for k in range(9):                                              # houses stepping down the hill
        x = 60 + k * 270; y = 430 + (x / 2400) ** 1.3 * 420
        c.rectangle(x, y - 150, 190, 150); fill(c, mix(C(r.choice(("d8a878", "a8b8c8", "e8d0a8", "b8c8a8"))), C("5a6474"), .35))
        c.new_path(); c.move_to(x - 16, y - 150); c.line_to(x + 95, y - 230); c.line_to(x + 206, y - 150); fill(c, mix(C("6a4a3a"), C("5a6474"), .3))
        for wx in (x + 25, x + 120): c.rectangle(wx, y - 115, 44, 46); fill(c, C("e8d8a0"))
    c.new_path(); c.move_to(0, 520); c.curve_to(700, 560, 1300, 900, 2400, 960); c.line_to(2400, 1180); c.curve_to(1300, 1120, 700, 760, 0, 700); c.close_path(); fill(c, C("3a3c44"))
    c.save(); c.set_dash([60, 50]); c.new_path(); c.move_to(0, 610); c.curve_to(700, 650, 1300, 1000, 2400, 1070); c.set_source_rgb(*C("e8e0b0")); c.set_line_width(8); c.stroke(); c.restore()
    c.new_path(); c.move_to(0, 700); c.curve_to(700, 760, 1300, 1120, 2400, 1180); c.line_to(2400, h); c.line_to(0, h); fill(c, C("8a867c"))
    for x in range(120, w, 300): line(c, [(x, 700 + (x / 2400) ** 1.2 * 480), (x - 30, 1350)], C("7a766c"), 3)
    _sign(c, 380, 470, 200, 120, "12%", "f0c040", size=56); c.rectangle(470, 590, 14, 120); fill(c, C("5a5a60"))
    _rain(c, w, h, 500, 6, .3)


def street_rain(c, w, h):
    _grad(c, 0, 0, w, 820, "6a7484", "a8acb4")
    _clouds(c, w, ((250, 120, 1.3), (1100, 90, 1.1), (1900, 130, 1.4)), "848c98")
    r = random.Random(12)
    for k in range(7):
        x = -60 + k * 380; hw = 320; hh = r.uniform(300, 360); col = mix(C(["d8a878", "a8b8c8", "e8d0a8", "b8c8a8", "d8b0b0", "c8c0d8", "e0c890"][k]), C("6a7484"), .3)
        c.rectangle(x, 820 - hh, hw, hh); fill(c, col)
        c.new_path(); c.move_to(x - 30, 820 - hh); c.line_to(x + hw / 2, 820 - hh - 150); c.line_to(x + hw + 30, 820 - hh); fill(c, mix(C("6a4a3a"), C("6a7484"), .3))
        c.rectangle(x + 130, 670, 64, 150); fill(c, C(["3a6ab0", "b04a3a", "2a7a5a", "e0b040", "3a3a4a", "6a3a8a", "3a8a9a"][k]))
        for wx in (x + 30, x + 230): c.rectangle(wx, 820 - hh + 60, 64, 76); fill(c, C("f0dca0"))
        for fx in range(int(x), int(x + hw + 60), 26): c.rectangle(fx, 760, 14, 70); fill(c, C("d8d6ce"))
    c.rectangle(0, 830, w, 260); fill(c, C("9a968c"))
    for x in range(0, w, 160): line(c, [(x, 830), (x - 40, 1090)], C("8a867c"), 3)
    _road(c, w, h, 1090, True)
    for lx in (300, 1500): c.rectangle(lx, 420, 16, 420); fill(c, C("3a3e48")); c.new_path(); rrect(c, lx - 40, 400, 96, 30, 10); fill(c, C("3a3e48")); glow(c, lx + 8, 440, 90, "ffe8a0", .25)
    _rain(c, w, h, 400, 9, .28)


# ------------------------------------------------------------------ c03 storm bus stop (the metal sign itself is drawn sharp per shot)
def busstop_storm(c, w, h):
    _grad(c, 0, 0, w, 900, "1e2230", "3a4050")
    for x, y, s_ in ((200, 140, 1.6), (900, 100, 1.4), (1600, 160, 1.7), (2200, 110, 1.3)):
        for dx, dy, r_ in ((0, 0, 70), (75, -30, 85), (160, 0, 66), (80, 25, 70)): c.new_path(); c.arc(x + dx * s_, y + dy * s_, r_ * s_, 0, 7); fill(c, C("2a2e3c"))
    _houses(c, 840, 8, 5, True, 1.1)
    c.rectangle(0, 840, w, 250); fill(c, C("4a4c52"))
    _road(c, w, h, 1090, True)
    c.rectangle(1500, 520, 520, 18); fill(c, C("5a6070"))                    # shelter roof + glass + bench
    for px in (1510, 2000): c.rectangle(px, 538, 14, 552); fill(c, C("5a6070"))
    c.rectangle(1524, 560, 476, 360); c.set_source_rgba(.6, .75, .9, .12); c.fill()
    c.rectangle(1600, 940, 320, 16); fill(c, C("6a5040")); c.rectangle(1620, 956, 12, 90); fill(c, C("3a3e48")); c.rectangle(1888, 956, 12, 90); fill(c, C("3a3e48"))
    c.rectangle(1560, 600, 160, 220); fill(c, C("e8d8a0")); font(c, 26); text(c, "ROUTE 9", 1580, 650, C("3a3a40"))
    _rain(c, w, h, 700, 11, .32)


# ------------------------------------------------------------------ c06 batting cage
def batting_cage(c, w, h):
    _grad(c, 0, 0, w, 760, "1a2440", "2e3a5a")
    for lx in (300, 2100):
        c.rectangle(lx, 80, 20, 700); fill(c, C("3a3e48")); c.new_path(); rrect(c, lx - 80, 60, 180, 70, 8); fill(c, C("e8e8e0")); glow(c, lx + 10, 100, 260, "fff4c8", .35)
    c.rectangle(0, 760, w, h - 760); fill(c, C("3a6a44"))
    c.rectangle(0, 1000, w, h - 1000); fill(c, C("b08a5a"))                    # dirt lane
    for k in range(0, w, 6):
        if k % 120 == 0: line(c, [(k, 200), (k, 1080)], (.85, .88, .9, .35), 2)
    for y in range(200, 1080, 60): line(c, [(0, y), (w, y)], (.85, .88, .9, .25), 2)
    c.rectangle(0, 190, w, 14); fill(c, C("5a5e68"))
    for px in range(0, w, 600): c.rectangle(px, 190, 18, 890); fill(c, C("5a5e68"))
    _sign(c, 1000, 260, 400, 80, "LANE 4 - 160 KM/H", "c83a3a", "ffffff", 34)
    c.new_path(); c.move_to(1150, 1050); c.line_to(1250, 1050); c.line_to(1230, 1080); c.line_to(1170, 1080); c.close_path(); fill(c, C("f4f4f4"))   # home plate


# ------------------------------------------------------------------ c07 city street with balconies
def city_street(c, w, h):
    _grad(c, 0, 0, w, 820, "a8cce4", "f0e6d0")
    _clouds(c, w, ((300, 110, 1), (1500, 80, .9)), "fbfaf4")
    _apart(c, -40, 520, 120, 830, "d8a888", 5, True, 1)
    _apart(c, 520, 460, 220, 830, "a8b8c8", 4, True, 2)
    _apart(c, 1020, 560, 60, 830, "e8d4b0", 5, True, 3)
    _apart(c, 1620, 480, 180, 830, "b8c8a8", 4, True, 4)
    _apart(c, 2140, 320, 100, 830, "d8b4b4", 5, True, 5)
    for x, wd, col, name in ((20, 380, "c84a3a", "BAKERY"), (1060, 420, "3a6ab0", "BOOKS"), (1660, 380, "2a8a5a", "FLOWERS")):
        c.rectangle(x, 680, wd, 150); fill(c, C("e8f0f4")); c.new_path(); c.move_to(x - 10, 680); c.line_to(x + wd + 10, 680); c.line_to(x + wd - 10, 630); c.line_to(x + 10, 630); fill(c, C(col))
        for k in range(int(wd / 40)): c.rectangle(x + k * 40, 680, 20, 12); fill(c, (1, 1, 1))
        font(c, 30); text(c, name, x + wd / 2 - tw(c, name) / 2, 666, (1, 1, 1))
    c.rectangle(0, 830, w, 260); fill(c, C("c4beb0"))
    for x in range(0, w, 140): line(c, [(x, 830), (x - 40, 1090)], C("aaa496"), 3)
    _road(c, w, h, 1090)
    for k in range(6): c.rectangle(1900 + k * 70, 1150, 44, 160); fill(c, C("f0f0e8"))     # zebra crossing (far right)
    for tx in (480, 1600): _tree(c, tx, 860, .9, "5a8a4a")
    c.rectangle(980, 600, 14, 240); fill(c, C("3a3e48")); c.new_path(); rrect(c, 960, 520, 54, 110, 10); fill(c, C("2a2e36"))
    for k, col in enumerate(("e84a3a", "e8c040", "4ac860")): c.new_path(); c.arc(987, 545 + k * 32, 11, 0, 7); fill(c, C(col) if k == 0 else mix(C(col), (0, 0, 0), .6))


# ------------------------------------------------------------------ c08 TV studio
def tv_studio(c, w, h):
    _grad(c, 0, 0, w, h, "141a2e", "26304e")
    for k in range(14): x = 80 + k * 170; line(c, [(x, 0), (x + 60, 60)], (1, 1, 1, .05), 3)
    c.new_path(); rrect(c, 500, 120, 1400, 620, 20); fill(c, C("0e1424"))
    g = cairo.LinearGradient(500, 120, 1900, 740); g.add_color_stop_rgb(0, *C("2a5ad0")); g.add_color_stop_rgb(1, *C("8a3ad0")); c.new_path(); rrect(c, 520, 140, 1360, 580, 14); c.set_source(g); c.fill()
    font(c, 90); text(c, "MORNING LIVE", 1200 - tw(c, "MORNING LIVE") / 2, 470, (1, 1, 1))
    for x in (160, 2080):
        c.rectangle(x, 160, 160, 600); fill(c, C("1e2640"))
        for k in range(8): c.rectangle(x + 20, 190 + k * 70, 120, 40); fill(c, C(["3a8af0", "c6ff4a", "f05a8a"][k % 3]), .5)
    c.rectangle(0, 1000, w, h - 1000); fill(c, C("1a1e2c"))
    c.new_path(); ell(c, 1200, 1060, 1000, 70); fill(c, C("2a3048"))
    c.new_path(); ell(c, 1200, 1052, 940, 56); fill(c, C("34405e"))


# ------------------------------------------------------------------ c08 Dr Reyes lab
def lab(c, w, h):
    _grad(c, 0, 0, w, 1080, "dce4ea", "c4ccd6")
    for x in range(0, w, 300): c.rectangle(x, 0, 6, 1080); fill(c, C("b8c0ca"))
    c.rectangle(0, 1080, w, h - 1080); fill(c, C("9aa4b0"))
    for x in range(0, w, 120): line(c, [(x, 1080), (x - 60, h)], C("8a94a0"), 2)
    for x in (120, 1880):                                              # shelves with flasks
        for y in (260, 420):
            c.rectangle(x, y, 380, 12); fill(c, C("8a929e"))
            for k in range(6):
                col = C(["4ac8b0", "e8a040", "8a6ae0", "e85a7a", "5a9ae8", "c6e04a"][k]); fx = x + 30 + k * 58
                c.new_path(); c.move_to(fx, y); c.line_to(fx + 34, y); c.line_to(fx + 24, y - 60); c.line_to(fx + 10, y - 60); c.close_path(); fill(c, mix(col, (1, 1, 1), .3))
    c.new_path(); rrect(c, 760, 140, 880, 420, 16); fill(c, C("1a2030"))
    for k in range(6):                                                 # brain scan on the wall screen
        c.new_path(); ell(c, 1000 + (k % 3) * 200, 300 + (k // 3) * 160, 70, 56); c.set_source_rgba(.4, .9, 1, .5); c.set_line_width(4); c.stroke()
    font(c, 32); text(c, "REACTION LAB", 1200 - tw(c, "REACTION LAB") / 2, 520, C("8af0ff"))
    c.rectangle(0, 860, w, 20); fill(c, C("e8ecf0")); c.rectangle(0, 880, w, 200); fill(c, C("b4bcc8"))
    for x in range(100, w, 400): c.rectangle(x, 900, 300, 150); fill(c, C("c4ccd6")); c.rectangle(x + 140, 960, 20, 6); fill(c, C("6a7480"))


# ------------------------------------------------------------------ c08 racing simulator / esports hall
def esports(c, w, h):
    _grad(c, 0, 0, w, h, "0c0e1a", "1c1e34")
    for k in range(30): x = (k * 211) % w; glow(c, x, 80 + (k * 53) % 300, 30, ["3a8af0", "f05a8a", "c6ff4a"][k % 3], .25)
    c.new_path(); rrect(c, 300, 120, 1800, 560, 18); fill(c, C("06080e"))
    g = cairo.LinearGradient(0, 140, 0, 660); g.add_color_stop_rgb(0, *C("1a3a7a")); g.add_color_stop_rgb(1, *C("0a1a3a")); c.new_path(); rrect(c, 320, 140, 1760, 520, 12); c.set_source(g); c.fill()
    font(c, 80); text(c, "WORLD FINALS", 1200 - tw(c, "WORLD FINALS") / 2, 330, C("c6ff4a"))
    font(c, 40); text(c, "TEAM NOVA  vs  RED FOX", 1200 - tw(c, "TEAM NOVA  vs  RED FOX") / 2, 420, (1, 1, 1))
    for k in range(3):
        line(c, [(0, 720 + k * 22), (w, 720 + k * 22)], (.3, .55, 1, .25), 3)
    c.rectangle(0, 1000, w, h - 1000); fill(c, C("14182a"))
    for x in range(0, w, 70):                                          # audience silhouettes far back
        c.new_path(); c.arc(x + 20, 830 + (x % 3) * 8, 24, 0, 7); fill(c, C("070910"))
        c.rectangle(x, 850 + (x % 3) * 8, 40, 160); fill(c, C("070910"))
    c.rectangle(0, 960, w, 40); fill(c, C("2a3a6a"))


# ------------------------------------------------------------------ c10/c11 theme park
def _ferris(c, x, y, r, col="e8e4dc"):
    c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*C(col)); c.set_line_width(8); c.stroke()
    for k in range(12):
        a = k * math.pi / 6; line(c, [(x, y), (x + math.cos(a) * r, y + math.sin(a) * r)], C(col), 3)
        c.new_path(); rrect(c, x + math.cos(a) * r - 18, y + math.sin(a) * r, 36, 30, 6); fill(c, C(["e84a5a", "4a8ae8", "e8c040", "4ac88a"][k % 4]))
    line(c, [(x, y), (x - r * .5, y + r * 1.25)], C(col), 10); line(c, [(x, y), (x + r * .5, y + r * 1.25)], C(col), 10)


def park(c, w, h):
    _grad(c, 0, 0, w, 900, "8ec4ec", "f4e4c8")
    _clouds(c, w, ((250, 130, 1), (1300, 90, .8), (2000, 150, 1.1)), "fdfcf6")
    _ferris(c, 2050, 420, 280)
    for k in range(4):                                                 # striped tents
        x = 80 + k * 300; c.new_path(); c.move_to(x, 820); c.line_to(x + 120, 640); c.line_to(x + 240, 820); fill(c, C(["e84a5a", "4a8ae8", "e8c040", "8a5ae8"][k]))
        for s_ in range(3): c.new_path(); c.move_to(x + 40 + s_ * 70, 820); c.line_to(x + 120, 640); c.line_to(x + 70 + s_ * 70, 820); fill(c, (1, 1, 1), .6)
    for tx in (1320, 1520, 1720): _tree(c, tx, 860, .8, "5a9a4a")
    c.rectangle(0, 860, w, h - 860); fill(c, C("d8c8a8"))
    for x in range(0, w, 180): line(c, [(x, 860), (x - 60, h)], C("c8b898"), 3)
    for k in range(10): c.new_path(); c.arc(80 + k * 240, 300 + (k % 3) * 40, 22, 0, 7); fill(c, C(["e84a5a", "4a8ae8", "e8c040"][k % 3]))  # balloons
    for k in range(10): line(c, [(80 + k * 240, 322 + (k % 3) * 40), (90 + k * 240, 470)], (1, 1, 1, .6), 2)


def park_queue(c, w, h):
    _grad(c, 0, 0, w, 900, "8ec4ec", "f4e4c8")
    _clouds(c, w, ((400, 120, 1), (1700, 90, .9)), "fdfcf6")
    c.rectangle(1300, 260, 1100, 40); fill(c, C("c83a4a"))             # station roof
    for px in (1340, 1800, 2300): c.rectangle(px, 300, 24, 600); fill(c, C("8a2a34"))
    c.rectangle(1300, 860, 1100, 40); fill(c, C("6a6e78"))             # platform
    _sign(c, 1500, 160, 600, 100, "SKY LOOP", "1a1e2c", "ffd24a", 64)
    c.rectangle(0, 900, w, h - 900); fill(c, C("d8c8a8"))
    for y in (960, 1010):
        line(c, [(0, y), (1300, y)], C("c0c4cc"), 8)
    for x in range(0, 1300, 160): c.rectangle(x, 950, 10, 130); fill(c, C("9aa0aa"))
    _sign(c, 200, 600, 360, 140, "WAIT 15 MIN", "f4f0e8", "3a3a40", 40); c.rectangle(370, 740, 14, 200); fill(c, C("5a5e68"))


def sky_high(c, w, h):
    _grad(c, 0, 0, w, h, "6ab0e8", "dceaf4")
    _clouds(c, w, ((200, 200, 1.4), (1100, 120, 1.1), (1900, 260, 1.5), (600, 900, 1.2), (1700, 1000, 1.3)), "fdfcf6")
    c.new_path(); c.move_to(0, 1240); c.curve_to(800, 1220, 1600, 1260, 2400, 1230); c.line_to(2400, h); c.line_to(0, h); fill(c, C("8aa878"))
    for k in range(18): c.rectangle(k * 140, 1235 - (k % 3) * 6, 50, 20); fill(c, C(["e84a5a", "4a8ae8", "e8c040"][k % 3]), .6)


def booth(c, w, h):
    _grad(c, 0, 0, w, 1080, "4a5060", "3a404e")
    c.new_path(); rrect(c, 300, 120, 1800, 520, 10); fill(c, C("2a2e3a"))
    _grad(c, 320, 140, 1760, 480, "8ec4ec", "f0e4c8")                 # window onto the park
    c.rectangle(320, 520, 1760, 100); fill(c, C("d8c8a8"))
    for px in (900, 1500): c.rectangle(px, 140, 16, 480); fill(c, C("2a2e3a"))
    c.rectangle(0, 700, w, 380); fill(c, C("5a6070"))                  # control desk
    c.rectangle(0, 680, w, 30); fill(c, C("6a7080"))
    for k in range(22):
        c.new_path(); c.arc(140 + k * 100, 760, 14, 0, 7); fill(c, C(["4ac860", "e8c040", "3a8af0"][k % 3]))
    for k in range(5): c.new_path(); rrect(c, 200 + k * 420, 800, 300, 160, 10); fill(c, C("1a2030")); line(c, [(220 + k * 420, 900), (480 + k * 420, 860)], C("4ac860"), 3)
    c.rectangle(0, 1080, w, h - 1080); fill(c, C("2a2c34"))


SETS.update({"hill_road": hill_road, "street_rain": street_rain, "busstop_storm": busstop_storm, "batting_cage": batting_cage,
             "city_street": city_street, "tv_studio": tv_studio, "lab": lab, "esports": esports, "park": park, "park_queue": park_queue,
             "sky_high": sky_high, "booth": booth})
