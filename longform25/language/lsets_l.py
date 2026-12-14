"""Language film sets (world 2400x1350, floor 1120) built from sets_kit + the approved asset library."""
import math
import random
from functools import lru_cache

import cairo

from lcast_l import A, I, K, PPM, HEIGHT, draw
import lsets as LS                                   # Luck sets (kitchen, schoolyard, crowds…)
from sets_kit import box, oval, poly, line, label, gradient, halo
from longform25.assetlib.home import window as WIN, sofa as SOFA, rug as RUG, potted_plant as PLANT, \
    floor_lamp as LAMP, bookshelf as SHELF, dining_table as DTABLE, chair as CHAIR, bed as BED, door as DOOR
from longform25.assetlib.school import chalkboard as BOARD, class_desk as CDESK, teacher_desk as TDESK, \
    cafeteria_table as CAF, lockers as LOCK
from longform25.assetlib.nature import fence as FENCE, rocks as ROCKS, grass_patch as GRASS, tree as TREE, \
    bush as BUSH, clouds as CLOUDS
from longform25.assetlib.street import shop_front as SHOP, lamp_post as LPOST, bench as BENCH
from longform25.assetlib.animals import whale as WHALE
from longform25.assetlib.street import harbor as HARBOR
from longform25.assetlib.vehicles import fishing_boat as BOAT

W, H, F = K.W, K.H, K.FLOOR
S = PPM


def A_(mod, c, x, y, d=1, st=None, s=S):
    mod.draw(c, x, y, s, d, st or {})


# ---------------------------------------------------------------- airport
def airport(c):
    try:
        from longform25.assetlib.street import airport_hall as AH   # Codex job 17 (if finished)
        AH.draw_hall(c, W, H, S, F)
        return
    except Exception:
        pass
    gradient(c, 0, 0, W, 900, "dfe9ef", "c9d6de")
    # glass wall with sky + airliner
    K.sky(c, 140, 120, 2120, 560, "day")
    for x in range(140, 2261, 265):
        box(c, x - 7, 110, 14, 590, "8a97a3", 3)
    box(c, 130, 110, 2140, 16, "8a97a3", 3)
    box(c, 130, 680, 2140, 22, "8a97a3", 3)
    gradient(c, 140, 600, 2120, 80, "9aa3a7", "868e93")              # apron
    plane(c, 1350, 560, 1.0)
    # departure board
    box(c, 260, 170, 640, 330, "1f2a3a", 10)
    label(c, "DEPARTURES", 580, 215, 34, "ffd257")
    rows = (("09:40", "TOKYO", "12", "BOARDING"), ("09:55", "PARIS", "7", "ON TIME"),
            ("10:10", "ATHENS", "15", "ON TIME"), ("10:25", "ROME", "3", "DELAYED"),
            ("10:40", "CAIRO", "9", "ON TIME"))
    for i, r in enumerate(rows):
        y = 262 + i * 47
        for xx, t in zip((330, 470, 690, 810), r):
            label(c, t, xx, y, 25, "ffd257" if r[3] == "BOARDING" else "e9eef2")
    # floor
    gradient(c, 0, 900, W, H - 900, "e8e3da", "cfc7ba")
    for x in range(-1200, 3601, 200):
        line(c, ((1200 + (x - 1200) * .42, 900), (x, H)), "c9c0b2", 2)
    for y in (940, 1000, 1080, 1190, 1320):
        line(c, ((0, y), (W, y)), "c9c0b2", 2)
    box(c, -8, 880, W + 16, 24, "b9c2c9", 2)
    # gate 12 sign
    box(c, 2032, 300, 14, 620, "6c7781", 3)
    box(c, 1930, 300, 220, 150, "2a5ea8", 12)
    label(c, "GATE", 2040, 345, 30, "ffffff")
    label(c, "12", 2040, 410, 64, "ffd257")
    # check-in counter + seats
    box(c, 1000, 760, 520, 140, "a9b4bd", 10)
    box(c, 1000, 760, 520, 22, "d7dde2", 6)
    for x in (130, 1700):
        for k in range(5):
            xx = x + k * 70
            box(c, xx, 840, 62, 22, "3d6fa8", 6)
            box(c, xx + 4, 790, 54, 52, "4b7fb8", 8)
        box(c, x, 862, 350, 8, "6c7781", 2)
        for k in (0, 4):
            box(c, x + 25 + k * 70, 868, 8, 30, "6c7781", 2)
    for x in (70, 2330):
        K.plant(c, x, 900, 1.5)


def plane(c, x, y, s):
    oval(c, x, y, 520 * s, 62 * s, "f3f5f7")
    poly(c, ((x - 520 * s, y - 10 * s), (x - 600 * s, y - 170 * s), (x - 520 * s, y - 170 * s),
             (x - 430 * s, y - 30 * s)), "f3f5f7")
    line(c, ((x - 470 * s, y + 10 * s), (x + 500 * s, y + 10 * s)), "2f63b0", 10 * s)
    poly(c, ((x - 60 * s, y + 20 * s), (x + 120 * s, y + 20 * s), (x - 140 * s, y + 85 * s),
             (x - 230 * s, y + 85 * s)), "d9dee3")
    for k in range(14):
        oval(c, x - 380 * s + k * 55 * s, y - 18 * s, 9 * s, 11 * s, "6e8aa6")
    oval(c, x + 500 * s, y - 14 * s, 20 * s, 15 * s, "556a80")
    for k, xx in enumerate((x - 200 * s, x + 260 * s)):
        box(c, xx, y + 55 * s, 10 * s, 40 * s, "6b6f73", 2)
        oval(c, xx + 5 * s, y + 98 * s, 18 * s, 18 * s, "3a3d40")


def suitcase(c, x, y, col="c0504d", s=1):
    box(c, x - 34 * s, y - 120 * s, 68 * s, 120 * s, col, 10)
    for dx in (-14, 14):
        line(c, ((x + dx * s, y - 112 * s), (x + dx * s, y - 8 * s)), "ffffff", 2)
    line(c, ((x - 14 * s, y - 120 * s), (x - 14 * s, y - 175 * s), (x + 14 * s, y - 175 * s),
             (x + 14 * s, y - 120 * s)), "6c7781", 5 * s)
    oval(c, x - 22 * s, y, 7 * s, 7 * s, "333333")
    oval(c, x + 22 * s, y, 7 * s, 7 * s, "333333")


# ---------------------------------------------------------------- classroom (French test)
def classroom_fr(c, text="TEST DE FRANÇAIS\n1. Je ____ un garçon.\n2. Nous ____ amis."):
    K.room(c, "eadcc2", "c4a891", "d2b596")
    K.window(c, 210, 330, 330, 320, "day")
    A_(BOARD, c, 1200, 1000, 1, {"text": text})
    K.clock(c, 1960, 300)
    K.door(c, 2200, color="ad896e")
    poster_flag(c, 1740, 380)
    A_(LOCK, c, 330, 1000, 1)
    K.plant(c, 640, 1000, 1.2)


def poster_flag(c, x, y):
    box(c, x - 6, y - 6, 192, 132, "f4efe6", 4)
    for k, col in enumerate(("2b5bb3", "f7f7f7", "d84242")):
        box(c, x + k * 60, y, 60, 120, col, 0)
    label(c, "BONJOUR!", x + 90, y + 150, 24, "6a5040")


# ---------------------------------------------------------------- living room
def living(c, tod="day"):
    K.room(c, "e7c9a6" if tod == "day" else "8a7186", "c79c7b" if tod == "day" else "6b566c", "c99a72")
    A_(WIN, c, 760, 1000, 1, {"time": tod, "curtains": .25})
    A_(SHELF, c, 1880, 1000, -1)
    K.frame(c, 1300, 360, 150, 130)
    K.frame(c, 1490, 330, 110, 150)
    A_(LAMP, c, 220, 1000, 1)
    A_(PLANT, c, 2230, 1000, 1)


# ---------------------------------------------------------------- cafeteria
def cafeteria(c):
    K.room(c, "d9e6d6", "a9c2b0", "cfc4b4")
    for x in (160, 860, 1560):
        K.window(c, x, 300, 420, 300, "day")
    box(c, 0, 690, W, 20, "f2efe6", 2)
    label(c, "CAFETERIA", 1200, 200, 46, "5d7f6c")
    for x, col in ((420, "e6b88a"), (1120, "9cc3d8"), (1820, "e8a0a0")):
        box(c, x, 760, 160, 110, col, 8)


# ---------------------------------------------------------------- zoo
def zoo(c):
    K.sky(c, 0, 0, W, 820, "day")
    A_(CLOUDS, c, 600, 300, 1)
    for x, s in ((180, 1.3), (2150, 1.2), (1700, .9)):
        A_(TREE, c, x, 820, 1, s=S * s * .9)
    gradient(c, 0, 800, W, 120, "a9c97a", "93b968")
    gradient(c, 0, 900, W, H - 900, "d8b98a", "c4a272")             # enclosure dirt
    for x, s in ((260, 1), (980, .8), (1820, 1.1)):
        mound(c, x, 1010, s)
    for x in range(0, W, 220):
        A_(GRASS, c, x + 60, 905, 1)
    A_(ROCKS, c, 2050, 980, -1)
    label(c, "PRAIRIE DOG TOWN", 1200, 720, 38, "5a4630")


def mound(c, x, y, s=1):
    poly(c, ((x - 150 * s, y), (x - 70 * s, y - 45 * s), (x + 70 * s, y - 45 * s), (x + 150 * s, y)), "b99263")
    oval(c, x, y - 40 * s, 42 * s, 14 * s, "5b4330")


def zoo_fence(c):
    A_(FENCE, c, 1200, 1250, 1, {"length": 10.5})


def prairie_dog(c, x, y, s=1, d=1, call=0.):
    """Upright black-tailed prairie dog: tan, short dark-tipped tail, small round ears, paws at chest."""
    k = 1.0 * s
    c.save()
    c.translate(x, y)
    c.scale(d, 1)
    oval(c, -16 * k, -6 * k, 16 * k, 6 * k, "8a6a45")                 # short tail on the ground
    oval(c, -20 * k, -4 * k, 6 * k, 5 * k, "3a2c22")
    oval(c, 0, -55 * k, 30 * k, 52 * k, "c89a62")                     # body
    oval(c, 4 * k, -48 * k, 18 * k, 36 * k, "e6c497")                 # belly
    oval(c, -8 * k, -6 * k, 16 * k, 8 * k, "b88a55")                  # hind feet
    oval(c, 10 * k, -6 * k, 14 * k, 7 * k, "b88a55")
    oval(c, 4 * k, -128 * k, 24 * k, 22 * k, "c89a62")                # head
    oval(c, -10 * k, -146 * k, 6 * k, 5 * k, "a87d4c")                # ear
    oval(c, 22 * k, -122 * k, 7 * k, 6 * k, "e6c497")                 # muzzle
    oval(c, 28 * k, -124 * k, 3 * k, 3 * k, "3a2c22")                 # nose
    oval(c, 10 * k, -133 * k, 4 * k, 4.5 * k, "1d1612")               # eye
    if call:
        oval(c, 22 * k, -114 * k, 5 * k, 4 * k * (1 + call), "6b3a32")
    for dy in (0, 9):                                                   # paws at the chest
        oval(c, 22 * k, (-86 + dy) * k, 7 * k, 5 * k, "a87d4c")
    c.restore()


# ---------------------------------------------------------------- hospital ER
def hospital(c):
    K.room(c, "dbeeed", "a9cfcc", "c8d3d1")
    box(c, 1580, 260, 520, 330, "f7fbfb", 8)
    for k in range(3):
        box(c, 1600 + k * 165, 280, 150, 290, "eaf4f4", 6)
    box(c, 200, 300, 260, 180, "2b3440", 10)                            # heart monitor
    for k in range(4):
        x0 = 220 + k * 60
        line(c, ((x0, 400), (x0 + 15, 400), (x0 + 22, 350), (x0 + 30, 440), (x0 + 38, 400), (x0 + 60, 400)), "62e08a", 4)
    box(c, 325, 480, 10, 520, "9aa6a8", 3)
    label(c, "EMERGENCY", 1200, 210, 44, "c44c4c")
    K.door(c, 2240, color="7fa3b3", glass=True)


def iv_stand(c, x, y):
    box(c, x - 5, y - 620, 10, 620, "a9b4b8", 3)
    line(c, ((x - 50, y - 610), (x + 50, y - 610)), "a9b4b8", 6)
    box(c, x - 40, y - 600, 50, 80, "d6eef5", 10)
    for dx in (-45, 45):
        line(c, ((x, y - 20), (x + dx, y)), "a9b4b8", 6)


# ---------------------------------------------------------------- mall / Italian restaurant
def mall(c):
    gradient(c, 0, 0, W, 1000, "efe4d4", "e0cfb8")
    box(c, 0, 90, W, 30, "cdb89c", 2)
    for x in (0, 1200):
        A_(SHOP, c, x + 600, 1000, 1, {"kind": "cafe"}, s=S * .95)
    box(c, 1210, 330, 1040, 120, "7c3b33", 8)
    label(c, "TRATTORIA ROMA", 1730, 395, 52, "fbe7c6")
    for k, col in enumerate(("2f8a4b", "f4f1ea", "c63c3c")):
        box(c, 1290 + k * 30, 470, 30, 18, col, 0)
    gradient(c, 0, 1000, W, H - 1000, "e7dccb", "cbbba3")
    for y in (1040, 1110, 1210, 1330):
        line(c, ((0, y), (W, y)), "c7b79f", 2)


def round_table(c, x, y=F, s=1):
    box(c, x - 8 * s, y - 180 * s, 16 * s, 180 * s, "5f4636", 3)
    oval(c, x, y - 4, 70 * s, 12 * s, "5f4636")
    oval(c, x, y - 186 * s, 150 * s, 22 * s, "f4f0e6")
    box(c, x - 150 * s, y - 188 * s, 300 * s, 40 * s, "f4f0e6", 6)
    for k in range(6):
        box(c, x - 150 * s + k * 50 * s, y - 160 * s, 25 * s, 12 * s, "d64b4b", 0)


def tiramisu(c, x, y, s=1, ring=True):
    oval(c, x, y, 46 * s, 9 * s, "f2efe8")
    box(c, x - 34 * s, y - 40 * s, 68 * s, 38 * s, "e8d2b0", 4)
    for k in range(3):
        box(c, x - 34 * s, y - 34 * s + k * 12 * s, 68 * s, 5 * s, "7a4e33", 1)
    box(c, x - 34 * s, y - 44 * s, 68 * s, 8 * s, "6b4128", 3)
    if ring:
        c.new_path(); c.arc(x + 8 * s, y - 52 * s, 9 * s, 0, 7)
        c.set_source_rgb(*I.C("f2c94c")); c.set_line_width(4 * s); c.stroke()
        oval(c, x + 8 * s, y - 62 * s, 5 * s, 5 * s, "dff6ff")


# ---------------------------------------------------------------- embassy / stage split
def embassy(c):
    gradient(c, 0, 0, W, 1000, "6f2f3a", "4a1f2a")
    for x in range(120, W, 340):
        box(c, x, 150, 60, 850, "8a4250", 6)
        box(c, x - 10, 140, 80, 26, "c9a45c", 4)
    chandelier(c, 1200, 120)
    gradient(c, 0, 1000, W, H - 1000, "5a3a30", "3e2822")
    for x in (500, 1900):
        box(c, x, 330, 160, 240, "c9a45c", 6)
        box(c, x + 10, 340, 140, 220, "2f4f8f", 4)


def chandelier(c, x, y):
    line(c, ((x, 0), (x, y)), "c9a45c", 5)
    halo(c, x, y + 60, 300, 140, "ffe0a0", .45)
    oval(c, x, y + 40, 120, 26, "e9c46a")
    for k in range(-3, 4):
        oval(c, x + k * 34, y + 70, 9, 16, "fff3c4")


def stage(c):
    gradient(c, 0, 0, W, 1000, "2b2142", "1d1730")
    halo(c, 1200, 520, 700, 420, "ffe9b0", .35)
    box(c, 0, 0, 360, 940, "9c2b3a", 0)
    box(c, W - 360, 0, 360, 940, "9c2b3a", 0)
    for x in list(range(20, 360, 60)) + list(range(W - 340, W, 60)):
        line(c, ((x, 0), (x + 8, 940)), "7c2030", 6)
    box(c, 0, 0, W, 110, "7c2030", 0)
    box(c, 300, 890, 1800, 60, "8b5e3c", 4)                            # stage front edge
    gradient(c, 300, 760, 1800, 135, "b07a4f", "9a6741")               # stage boards
    for x in (300, 2100):
        line(c, ((x, 760), (x, 950)), "6d4a30", 4)
    stars(c)
    gradient(c, 0, 950, W, H - 950, "2a2536", "1d1a28")                # audience floor


def stars(c):
    rng = random.Random(4)
    for _ in range(26):
        x, y = rng.uniform(420, 1980), rng.uniform(150, 520)
        r = rng.uniform(6, 12)
        poly(c, [(x + r * math.cos(a) * (1 if k % 2 == 0 else .45), y + r * math.sin(a) * (1 if k % 2 == 0 else .45))
                 for k, a in enumerate([i * math.pi / 5 - math.pi / 2 for i in range(10)])], "ffe68a")


def moon_costume(c, rig, h):
    """A big cardboard crescent moon worn around Mia's body (held at chest by both hands)."""
    cx, cy = rig["collar"]
    x, y = cx, cy + .33 * h
    R = .25 * h
    c.save()
    c.new_path(); c.arc(x, y, R, 0, 7)
    c.new_sub_path(); c.arc_negative(x + .38 * R, y - .18 * R, R * .78, 7, 0)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.set_source_rgb(*I.C("f7dc6f")); c.fill_preserve()
    c.set_source_rgb(*I.C("c9a53a")); c.set_line_width(4); c.stroke()
    c.restore()
    for dx, dy, r in ((-.55, .10, .08), (-.35, .45, .06), (-.70, -.25, .05)):
        oval(c, x + dx * R, y + dy * R, r * R, r * R, "dcbc4e")


# ---------------------------------------------------------------- porch at night
def porch(c, tod="night"):
    K.sky(c, 0, 0, W, 980, tod)
    rng = random.Random(9)
    for _ in range(60 if tod == "night" else 0):
        oval(c, rng.uniform(0, W), rng.uniform(20, 500), 2, 2, "e6ecff")
    # Ben's house (left, close)
    box(c, 0, 250, 1500, 760, "6f6a8a", 0)
    for y in range(290, 1000, 46):
        line(c, ((0, y), (1500, y)), "5f5a78", 3)
    poly(c, ((-40, 270), (760, 60), (1560, 270)), "4a3f5c")
    K.door(c, 1000, 1000, "6d4d55")
    if tod == "night": halo(c, 1210, 470, 240, 200, "ffd98a", .55)
    oval(c, 1210, 470, 26, 34, "ffe3a0")                                # porch lamp
    K.window(c, 300, 470, 300, 230, "night", trim="cfc7de", lit=False)
    if tod == "night": halo(c, 450, 585, 170, 130, "ffd27a", .25)
    gradient(c, 0, 1000, 1500, 160, "5a5670", "4a4760")                 # porch floor / lawn edge
    # steps
    for k, (y, w) in enumerate(((1000, 560), (1050, 640), (1100, 720))):
        box(c, 1000 - w / 2, y, w, 52, ("9f8f9c", "8f7f8c", "7f707d")[k], 4)
    # Leo's house across the street with boxes in every window
    box(c, 1700, 520, 640, 440, "7a7690", 0)
    poly(c, ((1660, 530), (2020, 380), (2380, 530)), "4f4560")
    for x in (1760, 2060):
        box(c, x, 620, 200, 170, "ffd892", 4)
        for k in range(3):
            box(c, x + 15 + k * 60, 700 - (k % 2) * 40, 55, 90 + (k % 2) * 40, "b98a55", 3)
            line(c, ((x + 15 + k * 60, 730 - (k % 2) * 40), (x + 70 + k * 60, 730 - (k % 2) * 40)), "8d6a40", 3)
    gradient(c, 0, 1150, W, H - 1150, "3d3a4f", "2e2c3c")
    gradient(c, 1500, 960, 900, 190, "4a4760", "3f3c54")


def cake(c, x, y, s=1, lit=True, n=13):
    box(c, x - 90 * s, y - 70 * s, 180 * s, 70 * s, "f3e2d6", 10)
    box(c, x - 90 * s, y - 78 * s, 180 * s, 18 * s, "f08bb0", 8)
    for k in range(6):
        oval(c, x - 75 * s + k * 30 * s, y - 60 * s, 8 * s, 10 * s, "f08bb0")
    for k in range(n):
        xx = x - 80 * s + k * (160 * s / (n - 1))
        box(c, xx - 3 * s, y - 112 * s, 6 * s, 34 * s, ("7cc4f0", "f5d76e", "f08bb0")[k % 3], 1)
        if lit:
            halo(c, xx, y - 122 * s, 16 * s, 20 * s, "ffcf6a", .55)
            oval(c, xx, y - 120 * s, 4 * s, 7 * s, "ffd76a")
    oval(c, x, y + 2 * s, 110 * s, 12 * s, "e8e8f0")


# ---------------------------------------------------------------- harbor
HARBOR_WATER = 900


def harbor(c, tide=.35):
    K.sky(c, 0, 0, W, HARBOR_WATER + 10, "day")
    A_(CLOUDS, c, 1700, 260, -1)
    base = HARBOR_WATER - 30
    import random as _r
    rnd = _r.Random(5)
    for x0, x1 in ((40, 620), (1980, 2400)):                               # far hillside town
        oval(c, (x0 + x1) / 2, base + 10, (x1 - x0) * .62, 90, "a9c3a4")
        x = x0
        while x < x1 - 60:
            w = rnd.randint(70, 110); h = rnd.randint(70, 130)
            col = rnd.choice(("e8d9c4", "d9c9e0", "f0e2b8", "cfe0e6", "eccbbd"))
            box(c, x, base - h, w, h, col, 2)
            poly(c, ((x - 6, base - h), (x + w / 2, base - h - 38), (x + w + 6, base - h)), rnd.choice(("c96a55", "9a6a5a", "6f8fb0")))
            for wy_ in range(int(base - h + 18), int(base - 22), 34):
                for wx in range(int(x + 14), int(x + w - 20), 30):
                    box(c, wx, wy_, 14, 16, "8aa6c0", 1)
            x += w + rnd.randint(4, 22)
    HARBOR.draw_sea(c, 0, W, HARBOR_WATER, S * .5, tide)


def letter(c, x, y, s=1, open_=False, ang=0.):
    try:
        from longform25.assetlib.props import letter as LETTER
        LETTER.draw(c, x, y, S * s, 1, {"open": open_} if not open_ else {"state": "open", "open": True})
        return
    except Exception:
        pass
    c.save(); c.translate(x, y); c.rotate(ang)
    if open_:
        box(c, -60 * s, -80 * s, 120 * s, 160 * s, "fbf3df", 4)
        for k in range(7):
            line(c, ((-46 * s, (-60 + k * 20) * s), (40 * s, (-60 + k * 20) * s)), "3b5a9a", 2)
    else:
        box(c, -70 * s, -44 * s, 140 * s, 88 * s, "f5ead0", 4)
        poly(c, ((-70 * s, -44 * s), (0, 6 * s), (70 * s, -44 * s)), "eadcbc")
        box(c, 38 * s, -36 * s, 24 * s, 28 * s, "3b6fc4", 2)
        for k in range(5):
            box(c, (-70 + k * 28) * s, 38 * s, 14 * s, 6 * s, ("d24b4b", "3b6fc4")[k % 2], 0)
    c.restore()


def fact_bg(c):
    gradient(c, 0, 0, W, H, "23305a", "3b2a5c")
    rng = random.Random(2)
    for _ in range(40):
        oval(c, rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5), rng.uniform(2, 5), "6d7bb0")


def lab(c):
    K.room(c, "e3e8ef", "b8c3d3", "c9cfd6")
    for x in (260, 760):
        box(c, x, 300, 380, 260, "f7fafc", 8)
        for k in range(4):
            line(c, ((x + 30, 340 + k * 50), (x + 330 - k * 40, 340 + k * 50)), "7a8db0", 5)
    label(c, "LANGUAGE INSTITUTE", 1500, 220, 40, "5f6f8c")
    A_(SHELF, c, 2050, 1000, -1)
    K.plant(c, 1700, 1000, 1.3)


def news(c):
    gradient(c, 0, 0, W, H, "1f3057", "2b4a7a")
    for x in range(0, W, 160):
        line(c, ((x, 0), (x, 1110)), "2a4170", 2)
    box(c, 500, 200, 1400, 560, "17223f", 18)
    box(c, 520, 220, 1360, 520, "2f5fa8", 12)
    label(c, "BREAKING NEWS", 1200, 330, 70, "ffffff")
    label(c, "KID SPEAKS EVERY LANGUAGE", 1200, 430, 54, "ffd257")
    for k, w in enumerate(("HELLO", "BONJOUR", "HOLA", "CIAO", "MERHABA", "SALAM")):
        label(c, w, 640 + k * 225, 600, 34, "cfe0ff")
    for x in (150, 2250):
        box(c, x - 60, 300, 120, 810, "394d7a", 8)
        halo(c, x, 300, 160, 120, "fff2c0", .35)
    gradient(c, 0, 1110, W, H - 1110, "3a3f5c", "2a2e45")
    box(c, 0, 1100, W, 14, "8aa0d0", 0)


@lru_cache(maxsize=24)
def bake(name):
    sf = I.surf(W, H)
    c = cairo.Context(sf)
    {"airport": airport, "classroom_fr": classroom_fr, "classroom": lambda c: classroom_fr(c, "HISTORY\nThe Roman Empire"),
     "living": living, "living_dusk": lambda c: living(c, "night"), "cafeteria": cafeteria, "zoo": zoo,
     "hospital": hospital, "mall": mall, "embassy": embassy, "stage": stage, "porch": porch, "porch_day": lambda c: porch(c, "day"), "harbor": harbor,
     "kitchen": LS.kitchen, "schoolyard": LS.schoolyard, "bedroom_night": lambda c: LS.bedroom(c, night=True),
     "studio": news, "street": LS.main_street, "fact": fact_bg, "lab": lab}[name](c)
    return I.to_pil(sf).convert("RGB")
