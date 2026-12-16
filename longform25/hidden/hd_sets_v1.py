"""Hidden-strength sets (world 2400x1350, floor 1120). New: rainy street, street day (police tape), city night (drones),
cafeteria (filled), news studio, mall atrium with glass elevator, parade by the river with a crane, Maya's room (corkboard),
Kane Robotics lab, flashback bridge (sepia), homecoming football stadium (night lights), stadium stands, VIP box.
Reused: nevermiss hallway / gym / vip / stands / kitchen_night, luck kitchen / bedroom / main street."""
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import cairo

HERE = Path(__file__).resolve().parent
sys.path.insert(sys.path.index(str(HERE)) + 1 if str(HERE) in sys.path else len(sys.path), str(HERE.parent / "nevermiss"))           # nevermiss storyboard/shots helpers win over luck/language
if str(HERE.parent / "language") not in sys.path:
    sys.path.append(str(HERE.parent / "language"))
import hd_cast as HC
import nm_sets as NS
import lsets_l as LL
import longform25.luck.lcast as LC
# nm_sets/lsets_l import their own casts, which patch the shared luck cast: restore ours.
LC.HEIGHT.update(HC.NEW_H); LC.CAST.update(HC.NEW_CAST); LC.head_details = HC.head_details

from hd_cast import A, I, K, PPM, HEIGHT, draw
import lsets as LS
from sets_kit import box, oval, poly, line, label, gradient, halo
from longform25.assetlib.school import cafeteria_table as CTABLE, bleachers as BLEACH
from longform25.assetlib.street import lamp_post as LPOST, bus_stop as BSTOP, traffic_light as TLIGHT, trash_bin as TBIN
from longform25.assetlib.nature import tree as TREE, bush as BUSH
from longform25.assetlib.home import window as WIN

W, H, F = K.W, K.H, K.FLOOR
S = PPM
ROAD = 1265                      # truck / crossing ground line on the street


def A_(mod, c, x, y, d=1, st=None, s=S):
    mod.draw(c, x, y, s, d, st or {})


def tint(c, col, a):
    c.set_source_rgba(*I.C(col), a); c.paint()


# ------------------------------------------------------------------ street
def crosswalk(c, x0=980, x1=1560):
    for k in range(7):
        y = 1150 + k * 30
        poly(c, ((x0 + 20 + k * 6, y), (x1 - 20 - k * 6, y - 3), (x1 - 14 - k * 6, y + 16), (x0 + 14 + k * 6, y + 19)), "e9e4dc")


def street(c, rain=True):
    LS.main_street(c)
    crosswalk(c)
    A_(BSTOP, c, 2050, 1132, -1)
    A_(LPOST, c, 1720, 1128, 1)
    A_(TLIGHT, c, 930, 1128, 1)
    A_(TBIN, c, 380, 1128, 1)
    if rain:
        tint(c, "1b2348", .42)
        for x in (1720,):
            halo(c, x, 560, 160, 120, "ffe1a0", .35)
        for k in range(9):                                    # puddle reflections on the road
            x = 150 + k * 260
            oval(c, x, 1215 + 40 * (k % 3), 90, 9, "6f7aa8")
    else:
        halo(c, 1200, 200, 900, 300, "fff6d8", .25)


# ------------------------------------------------------------------ city at night (drones)
def city_night(c):
    gradient(c, 0, 0, W, H, "0d1433", "2a2f5e")
    rng = random.Random(3)
    for _ in range(120):
        oval(c, rng.uniform(0, W), rng.uniform(0, 600), 1.6, 1.6, "e8ecff")
    oval(c, 1980, 190, 70, 70, "f4f1dc"); halo(c, 1980, 190, 200, 200, "f4f1dc", .25)
    for layer, (base, col, win) in enumerate(((760, "1c2347", "3a4677"), (900, "151a38", "f2c46a"), (1040, "0f1330", "ffd27a"))):
        x = -40
        while x < W:
            w = rng.uniform(140, 260); h = rng.uniform(220, 560) - layer * 60
            box(c, x, base - h, w, H, col, 0)
            for wy in range(int(base - h + 30), int(base + 200), 46):
                for wx in range(int(x + 18), int(x + w - 30), 40):
                    if rng.random() < (.12 if layer == 0 else .35):
                        box(c, wx, wy, 20, 26, win, 2)
            x += w + rng.uniform(6, 30)
    box(c, 0, 1080, W, H, "0b0e22", 0)                       # rooftop ledge in the foreground
    box(c, 0, 1068, W, 22, "2b3156", 0)


# ------------------------------------------------------------------ cafeteria (filled, not empty)
def cafeteria(c):
    LL.cafeteria(c)
    box(c, 1700, 330, 520, 300, "3a4a44", 10)                 # menu board
    label(c, "TODAY", 1960, 380, 40, "f4e7b0")
    for k, t in enumerate(("PIZZA  $3", "TACOS  $3", "SALAD  $2")):
        label(c, t, 1960, 450 + k * 56, 34, "e9efe9")
    box(c, 120, 720, 520, 260, "c9cfd2", 8)                   # serving counter
    for k in range(4):
        box(c, 150 + k * 120, 700, 100, 30, "aeb6bb", 4)
    for x in (820, 1640):
        A_(CTABLE, c, x, F, 1)
    label(c, "FRIDAY ARM-WRESTLING  •  $1", 1200, 640, 30, "7a5a5a")


# ------------------------------------------------------------------ news studio (screen content drawn per shot)
def news(c):
    gradient(c, 0, 0, W, H, "1c1f3d", "3a2347")
    for x in range(0, W, 150):
        line(c, ((x, 0), (x, 1110)), "2a2d55", 2)
    box(c, 360, 150, 1680, 640, "0f1226", 18)
    box(c, 380, 170, 1640, 600, "24305e", 12)
    for x in (140, 2260):
        box(c, x - 55, 260, 110, 850, "3c3f6a", 8)
        halo(c, x, 260, 170, 120, "ffd9f0", .35)
    gradient(c, 0, 1110, W, H - 1110, "2f2b4a", "1d1a31")
    poly(c, ((820, 1120), (1580, 1120), (1520, 900), (880, 900)), "e8e8f2")     # anchor desk
    box(c, 880, 880, 640, 40, "c63c3c", 6)
    label(c, "CITY 7 NEWS", 1200, 1010, 46, "2a2d55")


# ------------------------------------------------------------------ mall atrium with a glass elevator
def mall(c):
    LL.mall(c)
    tint(c, "f6e9ff", .10)
    box(c, 1020, 0, 360, 1120, "d6e3ea", 0)                   # elevator shaft between the shops
    box(c, 1040, 0, 320, 1120, "eef6fa", 0)
    for y in range(80, 1120, 180):
        line(c, ((1040, y), (1360, y)), "b8cad6", 4)
    line(c, ((1200, 0), (1200, 1120)), "8a98a6", 3)
    box(c, 0, 520, W, 26, "e6dcc8", 0)                       # upper-floor balcony
    for x in range(0, W, 70):
        line(c, ((x, 470), (x, 520)), "b9ad98", 4)
    line(c, ((0, 470), (W, 470)), "b9ad98", 6)
    label(c, "CITY MALL", 1200, 40, 40, "6e7f8c")


def elevator(c, y, swing=0.):
    """Glass car (bottom at y). Cut cable above it when swing>0."""
    c.save(); c.translate(1200, y); c.rotate(swing)
    box(c, -150, -330, 300, 330, "9fc6dc", 10)
    box(c, -138, -318, 276, 306, "d9eef8", 6)
    box(c, -150, -20, 300, 20, "6f7d8a", 4)
    box(c, -150, -330, 300, 18, "6f7d8a", 4)
    c.restore()


# ------------------------------------------------------------------ parade by the river (crane + beam)
def parade(c):
    gradient(c, 0, 0, W, 780, "8fc3ee", "dcefff")
    for x, y in ((300, 160), (1500, 110), (2100, 200)):
        for k in range(3):
            oval(c, x + k * 60, y - (k == 1) * 25, 80, 40, "ffffff")
    for x, w, h in ((0, 300, 420), (320, 220, 520), (560, 260, 380), (1700, 240, 500), (1960, 300, 420), (2280, 200, 560)):
        box(c, x, 760 - h, w, h + 40, "b9c4d6", 4)
        for wy in range(800 - h, 760, 60):
            for wx in range(x + 20, x + w - 30, 50):
                box(c, wx, wy, 26, 30, "8ea0bd", 2)
    box(c, 0, 760, W, 120, "6fa9c9", 0)                      # river
    for k in range(14):
        line(c, ((k * 180, 800 + 20 * (k % 3)), (k * 180 + 90, 800 + 20 * (k % 3))), "a7d2ea", 4)
    box(c, 0, 870, W, 30, "b8a58e", 0)                       # embankment wall
    box(c, 0, 900, W, H, "cfc6b8", 0)                        # parade avenue
    for k in range(12):
        line(c, ((k * 220, 1240), (k * 220 + 110, 1240)), "f2ece0", 8)
    # tower crane (left), jib over the avenue
    for y in range(160, 900, 60):
        line(c, ((780, y), (840, y + 60)), "e3a92e", 4); line(c, ((840, y), (780, y + 60)), "e3a92e", 4)
    line(c, ((780, 160), (780, 900)), "c98f1d", 8); line(c, ((840, 160), (840, 900)), "c98f1d", 8)
    box(c, 360, 130, 1300, 34, "e3a92e", 4)
    for x in range(380, 1640, 50):
        line(c, ((x, 134), (x + 25, 160)), "c98f1d", 3)
    box(c, 740, 90, 140, 60, "2f3a52", 6)
    for x in range(60, W, 300):                              # bunting
        for k in range(6):
            poly(c, ((x + k * 45, 940), (x + k * 45 + 40, 940), (x + k * 45 + 20, 975)), ("e34b4b", "f2c84b", "3c8fd8")[k % 3])
        line(c, ((x, 940), (x + 270, 940)), "6f6f6f", 2)


# ------------------------------------------------------------------ Maya's room (corkboard)
def maya_room(c):
    LS.bedroom(c, night=True)
    tint(c, "2a1f4a", .15)
    box(c, 140, 250, 760, 520, "8a5a36", 12)                  # corkboard frame
    box(c, 160, 270, 720, 480, "c99c6a", 6)
    rng = random.Random(5)
    for k in range(14):
        x, y = 200 + (k % 5) * 135, 300 + (k // 5) * 150
        c.save(); c.translate(x + 55, y + 55); c.rotate(rng.uniform(-.15, .15))
        box(c, -55, -50, 110, 95, "f3f1ea", 3)
        box(c, -47, -42, 94, 66, ("5d7aa8", "6a6f88", "4f6c99")[k % 3], 2)
        oval(c, 0, -46, 6, 6, "d83b3b")
        c.restore()
    label(c, "WHO IS THE HOODIE?", 520, 230, 36, "fff3c4")
    halo(c, 1460, 700, 420, 300, "ffd49a", .25)               # desk lamp pool


def corkboard_strings(c, t=0):
    pts = [(255, 304), (390, 454), (525, 304), (660, 604), (795, 454), (390, 604), (255, 604)]
    for a, b in zip(pts, pts[1:]):
        line(c, (a, b), "d83b3b", 2)


# ------------------------------------------------------------------ Kane Robotics lab
def lab(c):
    K.room(c, "c9d3df", "8f9bb0", "aeb4bf")
    box(c, 0, 0, W, 120, "39404f", 0)
    for x in range(100, W, 300):
        box(c, x, 100, 180, 16, "f2f8ff", 4); halo(c, x + 90, 120, 200, 70, "eaf4ff", .35)
    box(c, 700, 200, 1000, 120, "1f2430", 12)
    label(c, "KANE  ROBOTICS", 1200, 262, 64, "e6e9ef")
    oval(c, 640, 260, 46, 46, "d7dae0"); label(c, "K", 640, 264, 50, "2a2d35")
    for x in (120, 1960):                                     # server racks with lights
        box(c, x, 420, 300, 700, "2a2f3b", 8)
        for y in range(450, 1100, 40):
            for k in range(6):
                oval(c, x + 30 + k * 44, y, 5, 5, ("3ee07a", "f2c84b", "e34b4b")[(x + y + k) % 3])
    for x, w in ((560, 260), (1600, 260)):                    # robot arms on pedestals
        box(c, x, 980, w, 140, "565e6e", 8)
        line(c, ((x + w / 2, 980), (x + w / 2 + 40, 760), (x + w / 2 + 170, 700)), "e3a92e", 34)
        oval(c, x + w / 2 + 40, 760, 26, 26, "3a3f4c")
        box(c, x + w / 2 + 160, 680, 60, 40, "3a3f4c", 6)
    box(c, 0, 1120, W, 10, "6f7788", 0)


def test_machine(c, x=1200, y=F, glow=0.):
    """Strength-test rig: frame + fridge on a press plate."""
    box(c, x - 300, y - 620, 40, 620, "4a5160", 6); box(c, x + 260, y - 620, 40, 620, "4a5160", 6)
    box(c, x - 300, y - 650, 600, 50, "e3a92e", 8)
    box(c, x - 120, y - 470, 240, 300, "eef2f6", 14); box(c, x - 120, y - 330, 240, 6, "c3cad3", 0)
    line(c, ((x + 80, y - 450), (x + 80, y - 360)), "c3cad3", 8)
    box(c, x - 280, y - 40, 560, 40, "3a3f4c", 6)
    if glow:
        halo(c, x, y - 300, 380, 360, "ff5a5a", .25 * glow)


# ------------------------------------------------------------------ flashback bridge (sepia applied by overlay)
def bridge(c):
    gradient(c, 0, 0, W, 760, "c9b89a", "efe3c8")
    for x, y in ((400, 180), (1700, 140)):
        oval(c, x, y, 130, 45, "f6efdf"); oval(c, x + 90, y + 10, 100, 40, "f6efdf")
    box(c, 0, 640, W, 120, "9fae8e", 0)                       # far bank trees
    rng = random.Random(9)
    for k in range(24):
        oval(c, k * 105 + rng.uniform(-20, 20), 640, 70, 55, "7f9070")
    box(c, 0, 760, W, H, "6f8fa0", 0)                         # river
    for k in range(20):
        line(c, ((k * 130, 840 + 30 * (k % 4)), (k * 130 + 70, 840 + 30 * (k % 4))), "9fb7c2", 4)
    # bridge deck + railing (broken gap)
    box(c, 0, 520, W, 46, "8c8074", 0)
    for x in list(range(0, 1000, 60)) + list(range(1400, W, 60)):
        line(c, ((x, 470), (x, 520)), "6e655c", 6)
    line(c, ((0, 470), (1000, 470)), "6e655c", 8); line(c, ((1400, 470), (W, 470)), "6e655c", 8)
    for x in (300, 900, 1500, 2100):
        box(c, x - 40, 566, 80, 200, "8c8074", 0)


# ------------------------------------------------------------------ homecoming football stadium (night)
FIELD_Y = 840               # far touchline (world y); players stand on 1120


def stadium(c):
    gradient(c, 0, 0, W, 420, "0b1230", "1c2754")
    NS.tiers(c, 140, 640, seed=11, density=1.1, tint="141b3c", lit=.25)
    for x in (260, 2140):                                    # floodlight towers
        line(c, ((x, 40), (x, 640)), "4a5270", 14)
        box(c, x - 110, 20, 220, 90, "2a3152", 8)
        for k in range(8):
            oval(c, x - 85 + (k % 4) * 56, 45 + (k // 4) * 40, 18, 14, "fffbe8")
        halo(c, x, 60, 420, 260, "fff6d6", .35)
    box(c, 900, 30, 600, 170, "11152a", 10)                   # scoreboard
    box(c, 912, 42, 576, 146, "1d2448", 6)
    label(c, "HOMECOMING", 1200, 80, 38, "ffd257")
    label(c, "HAWKS 14   •   21 TIGERS", 1200, 148, 40, "ffffff")
    box(c, 0, 640, W, 60, "1d2a5a", 0)                        # ad wall
    for k, t in enumerate(("GO HAWKS", "KANE ROBOTICS", "HOMECOMING", "KANE ROBOTICS", "GO HAWKS")):
        label(c, t, 240 + k * 480, 672, 30, "e6e9ff" if "KANE" not in t else "ff7d7d")
    gradient(c, 0, 700, W, H - 700, "2f8a46", "3fa356")       # field
    for k in range(12):
        x0 = -400 + k * 300
        poly(c, ((x0 + 60, 700), (x0 + 66, 700), (x0 - 60 + 8, H), (x0 - 60, H)), "e8f3e8")
    for k in range(0, 12, 2):
        label(c, str(10 * (k // 2 + 1) if k < 10 else 50), -320 + k * 300 + 40, 1060, 48, "e8f3e8")
    halo(c, 1200, 900, 1300, 400, "fff6d6", .12)


def stands_hd(c):
    NS.stands(c)
    tint(c, "0d1330", .15)


@lru_cache(maxsize=40)
def bake(name):
    sf = I.surf(W, H)
    c = cairo.Context(sf)
    {"street_rain": street, "street_day": lambda c: street(c, False), "city_night": city_night,
     "cafeteria": cafeteria, "news": news, "mall": mall, "parade": parade, "maya_room": maya_room, "lab": lab,
     "bridge": bridge, "stadium": stadium, "stands": stands_hd, "vip": NS.vip, "hallway": NS.hallway, "gym": NS.gym,
     "kitchen": LS.kitchen, "kitchen_night": NS.kitchen_night, "bedroom": lambda c: LS.bedroom(c),
     "bedroom_night": lambda c: LS.bedroom(c, night=True), "porch": LL.porch, "porch_day": lambda c: LL.porch(c, "day")}[name](c)
    return I.to_pil(sf).convert("RGB")


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    names = sys.argv[1:] or ["street_rain", "street_day", "city_night", "cafeteria", "news", "mall", "parade", "maya_room",
                             "lab", "bridge", "stadium", "stands", "porch", "bedroom", "kitchen", "gym"]
    w, h = 400, 225
    out = Image.new("RGB", (w * 4, (h + 14) * math.ceil(len(names) / 4)), "#222")
    d = ImageDraw.Draw(out)
    for i, n in enumerate(names):
        x, y = (i % 4) * w, (i // 4) * (h + 14)
        out.paste(bake(n).resize((w, h)), (x, y)); d.text((x + 4, y + h), n, fill="white")
    out.save(HERE / "out" / "sets_sheet.jpg", quality=85)
    print("ok")
