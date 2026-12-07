"""timecoin sets (2400x1350, floor line FLOOR=1080): corner_shop, grandma_flat, bank_lobby, vault, tower_roof, tower_roof_noon,
june_room, school_front, limo_street, dust_street. Registered into SETS by `import tsets` (kit.py). Each set is full of props
(owner: backgrounds simple but full of props, no empty walls)."""
from sets import SETS, MID, FLOOR, _wood_floor, _window, _clock, _frame_pic, _plant
from fsets import _grad, _sign, _clouds, _houses
from rsets import _road, _apart
from rlib import *
import random


def _tiles(c, w, h, y, a="d8d4cc", b="c8c4bc", s=120):
    c.rectangle(0, y, w, h - y); fill(c, C(a))
    for x in range(0, w + s, s): line(c, [(x, y), (x - (x - w / 2) * .35, h)], C(b), 3)
    for k in range(1, 6): yy = y + (h - y) * (k / 6) ** 1.4; line(c, [(0, yy), (w, yy)], C(b), 3)


def price_card(c, x, y, txt, s=1., bg="fff4c8", fg="1a1a1a"):
    """shelf price card in TIME units ("3 MIN")"""
    font(c, 22 * s); w = tw(c, txt) + 22 * s
    c.new_path(); rrect(c, x - w / 2, y, w, 34 * s, 5 * s); fill(c, C(bg)); text(c, txt, x - w / 2 + 11 * s, y + 25 * s, C(fg))


def _shelf_goods(c, x0, x1, y, seed, h=70):
    r = random.Random(seed); x = x0
    while x < x1 - 30:
        bw = r.uniform(26, 52); bh = r.uniform(.5, 1) * h
        col = r.choice(["e84a3a", "3a8ad8", "f2c230", "4ab06a", "f4f4f4", "d86aa8", "e8902a", "6a4ad8"])
        c.new_path(); rrect(c, x, y - bh, bw, bh, 4); fill(c, C(col)); c.rectangle(x + 4, y - bh * .7, bw - 8, bh * .25); fill(c, (1, 1, 1), .55)
        x += bw + r.uniform(4, 10)


def corner_shop(c, w, h):
    """small grocery: shelves of colourful goods with TIME prices, fridge, counter + Tap Gate on the right"""
    _grad(c, 0, 0, w, FLOOR, "f4ead6", "e2d4b8")
    c.rectangle(0, 0, w, 70); fill(c, C("c8402a"))
    for x in range(0, w, 160): c.rectangle(x, 0, 80, 70); fill(c, C("f4f0e4"))                  # awning stripes inside
    for k, y in enumerate((300, 480, 660, 840)):                                                    # shelves left
        c.rectangle(80, y, 1000, 18); fill(c, C("9a7a5a")); _shelf_goods(c, 100, 1060, y, 10 + k)
        for j, (px, pt) in enumerate(((220, "3 MIN"), (480, "2 MIN"), (740, "8 MIN"), (960, "1 MIN"))):
            price_card(c, px + k * 23 - 30, y + 22, ["MILK 3 MIN", "BREAD 2 MIN", "EGGS 4 MIN", "JUICE 6 MIN"][(j + k) % 4] if j == 1 else pt, .9)
    c.rectangle(60, 280, 20, FLOOR - 280); fill(c, C("7a5a3a")); c.rectangle(1080, 280, 20, FLOOR - 280); fill(c, C("7a5a3a"))
    c.new_path(); rrect(c, 1180, 260, 420, 820, 12); fill(c, C("dfe6ee"))                          # drinks fridge
    c.new_path(); rrect(c, 1210, 290, 360, 760, 8); fill(c, C("9ac8e8"), .55)
    for k, y in enumerate((440, 600, 760, 920)):
        c.rectangle(1215, y, 350, 8); fill(c, C("c8d4e0")); _shelf_goods(c, 1225, 1560, y, 30 + k, 110)
    glow(c, 1390, 600, 300, "e8f4ff", .25)
    c.new_path(); rrect(c, 1700, 800, 700, 280, 10); fill(c, C("b8865a")); c.rectangle(1700, 800, 700, 26); fill(c, C("d8a676"))   # counter
    c.new_path(); rrect(c, 1760, 620, 200, 180, 10); fill(c, C("3a3e4a")); c.new_path(); rrect(c, 1780, 640, 160, 110, 6); fill(c, C("1e2a3a"))  # old till
    for k in range(4): c.new_path(); rrect(c, 2040 + k * 80, 700, 60, 100, 6); fill(c, C(["f2c230", "e84a3a", "4ab06a", "d86aa8"][k]))   # candy jars
    _sign(c, 1720, 140, 600, 90, "CORNER SHOP", "2a4a3a", "f4e8c8", 44)
    _clock(c, 2280, 400, 70, (7, 40)); _frame_pic(c, 2000, 330, 170, 130, 2)
    _tiles(c, w, h, FLOOR, "e8e2d6", "d0c8b8", 150)


def grandma_flat(c, w, h):
    """warm small flat: floral wallpaper, window with plants, armchair, old TV, photos, empty-ish kitchen corner with fridge"""
    _grad(c, 0, 0, w, FLOOR, "e8d0b8", "d8b898")
    r = random.Random(7)
    for x in range(40, w, 120):
        for y in range(40, FLOOR - 200, 120):
            xx = x + (60 if (y // 120) % 2 else 0)
            for a in range(5): c.new_path(); c.arc(xx + 10 * math.cos(a * 1.26), y + 10 * math.sin(a * 1.26), 7, 0, 7); fill(c, C("c89a8a"), .5)
    c.rectangle(0, FLOOR - 200, w, 200); fill(c, C("a87a5a")); c.rectangle(0, FLOOR - 205, w, 12); fill(c, C("8a5a3a"))   # wood panel
    _window(c, 860, 180, 560, 460, sky=("9ac0e0", "f4e4c8"), curtain="c86a6a")
    for k in range(4): _plant(c, 920 + k * 140, 655, .8, ["c8704a", "4a8ab0", "d8a040", "8a5ab0"][k])
    c.rectangle(860, 650, 560, 20); fill(c, C("f4ece0"))
    for k, (x, y) in enumerate(((180, 260), (360, 300), (220, 470), (420, 500), (1600, 280))):     # family photos
        _frame_pic(c, x, y, 140, 110, k % 3)
    c.new_path(); rrect(c, 1700, 300, 330, 760, 14); fill(c, C("e8ece8"))                          # fridge (open door shows almost nothing)
    line(c, [(1720, 560), (2010, 560)], C("b8c0c0"), 4); c.rectangle(1990, 380, 12, 120); fill(c, C("9aa0a0"))
    for k in range(6): c.new_path(); rrect(c, 1740 + (k % 3) * 80, 330 + (k // 3) * 80, 60, 50, 6); fill(c, C(["f2c230", "4ab06a", "e84a3a"][k % 3]), .8)   # fridge magnets/drawings
    c.new_path(); rrect(c, 2080, 640, 300, 440, 8); fill(c, C("b8865a")); c.new_path(); rrect(c, 2100, 600, 260, 40, 8); fill(c, C("d8c8b0"))   # cupboard
    c.new_path(); c.arc(2180, 585, 26, math.pi, 0); fill(c, C("c84a3a"))                            # kettle
    c.new_path(); rrect(c, 140, 760, 420, 120, 12); fill(c, C("5a3a2a")); c.new_path(); rrect(c, 190, 610, 320, 160, 12); fill(c, C("2a2a30"))   # TV stand + old TV
    c.new_path(); rrect(c, 210, 628, 280, 124, 8); fill(c, C("4a5a6a")); line(c, [(300, 610), (260, 540)], C("3a3a40"), 4); line(c, [(400, 610), (440, 540)], C("3a3a40"), 4)
    c.new_path(); rrect(c, 600, 620, 220, 30, 6); fill(c, C("8a5a3a"))                               # side table + lamp + knitting
    c.new_path(); c.move_to(660, 620); c.line_to(760, 620); c.line_to(735, 520); c.line_to(685, 520); c.close_path(); fill(c, C("f4d8a0")); glow(c, 710, 560, 160, "ffd890", .35)
    c.new_path(); c.arc(640, 610, 22, 0, 7); fill(c, C("a84a6a")); line(c, [(630, 590), (600, 560)], C("d8d8d8"), 3)
    _wood_floor(c, w, h, FLOOR, C("9a6a4a"))
    c.new_path(); ell(c, 1200, 1200, 600, 90); fill(c, C("b84a4a"), .55)                           # rug


def grandma_flat_mid(c):
    """armchair stays sharp (Rose sits in it)"""
    c.new_path(); rrect(c, 1450, 760, 330, 320, 40); fill(c, C("6a8a6a")); c.new_path(); rrect(c, 1420, 820, 80, 200, 30); fill(c, C("5a7a5a"))
    c.new_path(); rrect(c, 1730, 820, 80, 200, 30); fill(c, C("5a7a5a")); c.new_path(); rrect(c, 1480, 900, 270, 70, 20); fill(c, C("7a9a7a"))


def bank_lobby(c, w, h):
    """Minute Bank: cold white marble, gold hourglass logo, glowing gold pipes in the walls, counters with Tap Gates, ad screens"""
    _grad(c, 0, 0, w, FLOOR, "f4f2ee", "dcd8d0")
    for x in range(100, w, 400):
        c.rectangle(x, 0, 70, FLOOR); fill(c, C("e8e4dc")); line(c, [(x + 35, 0), (x + 35, FLOOR)], C("ffd060"), 6); glow(c, x + 35, 500, 60, "ffc84a", .15)
    _hourglass_logo(c, 1200, 230, 1.6)
    font(c, 64); txt = "MINUTE BANK"; text(c, txt, 1200 - tw(c, txt) / 2, 430, C("2a2a30"))
    font(c, 26); txt = "TIME IS A PRODUCT"; text(c, txt, 1200 - tw(c, txt) / 2, 480, C("b08a30"))
    for k, (x, ad) in enumerate(((300, "1 YEAR = GAME CONSOLE"), (1720, "10 YEARS = SCOOTER"))):
        c.new_path(); rrect(c, x, 190, 420, 240, 12); fill(c, C("1a1e2a")); c.new_path(); rrect(c, x + 14, 204, 392, 212, 8); fill(c, C("2a2a50"))
        font(c, 26); text(c, ad, x + 210 - tw(c, ad) / 2, 330, C("ffd060"))
    for k, x in enumerate((420, 1000, 1580)):                                                         # counters
        c.new_path(); rrect(c, x, 780, 420, 300, 10); fill(c, C("e8e2d8")); c.rectangle(x, 780, 420, 24); fill(c, C("c8a24a"))
        c.new_path(); rrect(c, x + 160, 690, 100, 90, 10); fill(c, C("2a2a30")); c.new_path(); c.arc(x + 210, 730, 26, 0, 7); fill(c, C("ffc84a"), .8)
    _plant(c, 220, FLOOR, 1.5, "e8e2d8"); _plant(c, 2200, FLOOR, 1.5, "e8e2d8")
    _tiles(c, w, h, FLOOR, "f0ece6", "d8d2c8", 200)


def _hourglass_logo(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.arc(0, 0, 70, 0, 7); c.set_source_rgb(*C("c8a24a")); c.set_line_width(8); c.stroke()
    c.new_path(); c.move_to(-30, -45); c.line_to(30, -45); c.line_to(4, 0); c.line_to(30, 45); c.line_to(-30, 45); c.line_to(-4, 0); c.close_path(); fill(c, C("c8a24a"))
    c.restore()


def vault(c, w, h):
    """100th floor: dark steel room around the giant glass hourglass (its gold storm is drawn live in shots)"""
    _grad(c, 0, 0, w, FLOOR, "14161e", "2a2c38")
    for x in range(0, w, 200): c.rectangle(x, 0, 6, FLOOR); fill(c, C("3a3c48"))
    for k in range(6): line(c, [(0, 150 + k * 160), (w, 150 + k * 160)], C("23252e"), 4)
    for x in (300, 2100):                                                                             # gold pipes into the floor
        line(c, [(x, 0), (x, FLOOR)], C("6a5a2a"), 40); line(c, [(x, 0), (x, FLOOR)], C("ffc84a"), 10); glow(c, x, 540, 120, "ffc84a", .25)
    c.new_path(); rrect(c, 760, 960, 880, 120, 10); fill(c, C("3a3a44"))                              # hourglass base + top caps
    c.new_path(); rrect(c, 760, 60, 880, 80, 10); fill(c, C("3a3a44"))
    for x in (790, 1610): c.rectangle(x - 14, 140, 28, 820); fill(c, C("4a4a56"))
    c.new_path(); rrect(c, 1820, 500, 360, 240, 10); fill(c, C("0e1424"))                              # control panel
    for k in range(5): line(c, [(1850, 540 + k * 36), (1850 + 120 + 40 * (k % 3), 540 + k * 36)], C("ffc84a"), 6)
    font(c, 24); text(c, "STORED: 41,882 YEARS", 1850, 720, C("ffd060"))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("1e2028"))
    for x in range(0, w, 160): line(c, [(x, FLOOR), (x - (x - w / 2) * .4, h)], C("2c2e38"), 3)


def _skyline(c, w, y, seed, cols, a=1., lit=0.):
    r = random.Random(seed); x = -30
    while x < w:
        bw = r.uniform(70, 170); bh = r.uniform(60, 320); c.rectangle(x, y - bh, bw, bh + 400); c.set_source_rgba(*C(r.choice(cols)), a); c.fill()
        if lit:
            for yy in range(int(y - bh + 14), int(y), 26):
                for xx in range(int(x + 10), int(x + bw - 10), 22):
                    if r.random() < .45: c.rectangle(xx, yy, 10, 12); c.set_source_rgba(1, .88, .55, .5 * lit); c.fill()
        x += bw + r.uniform(4, 18)


def tower_roof(c, w, h, noon=True):
    """glass tower roof, 100 floors up: city far below, wind, the master gate pedestal in the middle-right"""
    if noon: _grad(c, 0, 0, w, 1000, "6aa8e0", "d8ecf8")
    else: _grad(c, 0, 0, w, 1000, "2a2a5a", "e88a5a")
    _clouds(c, w, [(300, 200, 1.), (1100, 140, 1.3), (1900, 240, .9)])
    _skyline(c, w, 980, 3, ["8aa4c0", "9ab0c8", "7a94b0"], .7)
    _skyline(c, w, 1010, 9, ["5a7090", "6a80a0", "4a6080"], .9)
    c.rectangle(0, 940, w, 40); fill(c, C("b8c4d0")); c.rectangle(0, 980, w, h); fill(c, C("8a96a4"))     # parapet glass + roof deck
    for x in range(0, w, 240): c.rectangle(x, 900, 12, 80); fill(c, C("dfe6ee"))
    for x in range(0, w, 180): line(c, [(x, 980), (x - (x - w / 2) * .4, h)], C("7a8694"), 3)
    c.new_path(); rrect(c, 120, 700, 360, 280, 10); fill(c, C("9aa4b0")); c.rectangle(160, 740, 280, 30); fill(c, C("7a848e"))   # AC unit
    line(c, [(2200, 980), (2200, 300)], C("c8ccd4"), 14); c.new_path(); c.arc(2200, 290, 16, 0, 7); fill(c, C("ff4a4a"))         # antenna
    c.new_path(); rrect(c, 380, 820, 160, 160, 6); fill(c, C("6a7480")); c.new_path(); rrect(c, 400, 840, 120, 140, 4); fill(c, C("3a4250"))  # roof door


def tower_roof_noon(c, w, h): tower_roof(c, w, h, True)


def june_room(c, w, h):
    """June's room: a whole wall of the city map with red string between Tap Gates → all strings meet at the tower"""
    _grad(c, 0, 0, w, FLOOR, "3a4a6a", "2a3650")
    c.new_path(); rrect(c, 300, 120, 1400, 820, 8); fill(c, C("e8dcc0"))                              # city map
    r = random.Random(5)
    for k in range(14): line(c, [(300, 160 + k * 60), (1700, 180 + k * 58)], C("d0c4a4"), 4)
    for k in range(10): line(c, [(340 + k * 140, 120), (360 + k * 136, 940)], C("d0c4a4"), 4)
    tx, ty = 1180, 470
    c.new_path(); rrect(c, tx - 26, ty - 70, 52, 90, 6); fill(c, C("c8a24a"))                         # tower marker
    for k in range(26):
        px, py = r.uniform(360, 1650), r.uniform(170, 900)
        if abs(px - tx) < 90 and abs(py - ty) < 90: continue
        line(c, [(px, py), (tx, ty - 20)], C("d83a2a"), 3)
        c.new_path(); c.arc(px, py, 10, 0, 7); fill(c, C("e84a3a")); c.new_path(); c.arc(px - 3, py - 3, 3, 0, 7); fill(c, (1, 1, 1), .7)
    for k in range(6): c.new_path(); rrect(c, 1760 + (k % 2) * 160, 160 + (k // 2) * 170, 130, 130, 4); fill(c, C(["f2e26a", "8ad8a8", "f2a8c8"][k % 3]))   # sticky notes
    c.new_path(); rrect(c, 1800, 720, 520, 360, 10); fill(c, C("6a5038")); c.rectangle(1800, 720, 520, 22); fill(c, C("8a6a48"))  # desk
    c.new_path(); c.arc(2160, 700, 40, math.pi, 0); fill(c, C("e8e0d0")); line(c, [(2160, 660), (2120, 560)], C("4a4a54"), 6)       # desk lamp
    glow(c, 2110, 560, 200, "fff0c0", .35)
    for k in range(5): c.new_path(); rrect(c, 1860 + k * 36, 600, 28, 120, 3); fill(c, C(["3a6ad8", "e84a3a", "4ab06a", "f2c230", "8a5ab0"][k]))  # books
    _wood_floor(c, w, h, FLOOR, C("5a4a3a"))


def school_front(c, w, h):
    """school entrance at morning: limos at the kerb, adults queueing at the gate"""
    _grad(c, 0, 0, w, 900, "8ac0e8", "e8f2f8")
    c.rectangle(0, 880, w, 220); fill(c, C("8a8478"))                                                   # schoolyard pavement up to the kerb
    for x in range(0, w, 160): line(c, [(x, 880), (x - 40, 1090)], C("7a7468"), 3)
    c.rectangle(300, 220, 1800, 760); fill(c, C("c86a4a"))
    for x in range(360, 2060, 180):
        for y in (300, 560): c.new_path(); rrect(c, x, y, 120, 150, 6); fill(c, C("cfe4f0")); line(c, [(x + 60, y), (x + 60, y + 150)], C("f4f4f4"), 5)
    c.new_path(); rrect(c, 1050, 700, 300, 280, 8); fill(c, C("5a3a2a")); _sign(c, 900, 170, 600, 90, "WESTBROOK MIDDLE SCHOOL", "1e3a6a", "f4f4f4", 34)
    for x in range(0, w, 70): line(c, [(x, 1000), (x, 870)], C("3a3e48"), 7)                           # fence
    line(c, [(0, 880), (w, 880)], C("3a3e48"), 9); line(c, [(0, 960), (w, 960)], C("3a3e48"), 7)
    for x in (120, 2280): _tree_simple(c, x, 1000)
    _road(c, w, h, 1090)


def _tree_simple(c, x, y):
    c.rectangle(x - 18, y - 260, 36, 260); fill(c, C("6a4a2a"))
    for dx, dy, r in ((-60, -300, 120), (60, -320, 120), (0, -400, 140)): c.new_path(); c.arc(x + dx, y + dy, r, 0, 7); fill(c, C("4a8a4a"))


def dust_street(c, w, h):
    """morning street after the money died: grey dust drifts on the pavement, an ATM with a 'NO MONEY' screen"""
    _grad(c, 0, 0, w, 900, "c8d8e8", "f4e8d8")
    _skyline(c, w, 700, 21, ["c8b8a8", "b8a898", "d0c0b0"], .9)
    for k, (x, col) in enumerate(((60, "a86a4a"), (720, "6a7a9a"), (1380, "b88a5a"), (1980, "7a6a8a"))):
        _apart(c, x, 560, 200, FLOOR, col, floors=6, seed=k + 3)
    c.new_path(); rrect(c, 1560, 640, 220, 440, 12); fill(c, C("4a5060")); c.new_path(); rrect(c, 1590, 680, 160, 110, 6); fill(c, C("1e2a3a"))  # ATM
    font(c, 22); text(c, "NO MONEY", 1612, 744, C("ff5a4a")); _sign(c, 1590, 600, 160, 34, "ATM", "2a6a3a", "f4f4f4", 22)
    _road(c, w, h, 1090)
    r = random.Random(3)
    for k in range(120): c.new_path(); ell(c, r.uniform(0, w), r.uniform(1085, 1130), r.uniform(10, 40), r.uniform(3, 7)); fill(c, C("9a9a9a"), .55)


def limo_street(c, w, h):
    """city avenue at sunset, wide pavement (limos and kids drawn in shots)"""
    _grad(c, 0, 0, w, 900, "f4a86a", "fbe0b8")
    _skyline(c, w, 760, 33, ["8a6a7a", "9a7a7a", "7a5a6a"], .9, lit=.5)
    for k, (x, col, sg) in enumerate(((80, "5a6a8a", "PIZZA"), (800, "8a5a4a", "TOYS"), (1520, "4a6a5a", "PHONES"))):
        _apart(c, x, 640, 260, FLOOR, col, floors=6, seed=k + 9); c.new_path(); rrect(c, x + 80, 860, 480, 220, 8); fill(c, C("f4e0b0"), .8)
        _sign(c, x + 160, 790, 320, 60, sg, "e84a3a", "f4f4f4", 34)
    _road(c, w, h, 1090)


SETS.update(corner_shop=corner_shop, grandma_flat=grandma_flat, bank_lobby=bank_lobby, vault=vault, tower_roof=tower_roof_noon,
            june_room=june_room, school_front=school_front, dust_street=dust_street, limo_street=limo_street,
            tower_dusk=lambda c, w, h: tower_roof(c, w, h, False))
MID["grandma_flat"] = grandma_flat_mid
