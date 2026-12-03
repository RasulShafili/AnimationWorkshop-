"""frozen sets (2026 cryo lab → museum → sea → forest → year 3026 city). World 2400x1350, floor line FLOOR = 1080.
Key story objects (pod 7, seed jar, food printer, robots, trains) are NOT baked here: they live in fprops.py and are drawn sharp per shot."""
from sets import SETS, MID, FLOOR, _wood_floor, _window, _clock, _frame_pic, _plant
from rlib import *


def _grad(c, x, y, w, h, top, bot):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *C(top)); g.add_color_stop_rgb(1, *C(bot)); c.rectangle(x, y, w, h); c.set_source(g); c.fill()


def _tile_floor(c, w, h, y, col, tile=160):
    _grad(c, 0, y, w, h - y, col, "202428")
    for k in range(0, 12):
        yy = y + (k * (k + 3)) * 4
        if yy > h: break
        line(c, [(0, yy), (w, yy)], (0, 0, 0, .18), 2)
    for x in range(-2400, w + 2400, tile): line(c, [(w / 2 + (x - w / 2) * .45, y), (x, h)], (0, 0, 0, .14), 2)


def _sign(c, x, y, w, h, txt, bg="e8c040", fg="1a1a1a", size=34):
    c.new_path(); rrect(c, x, y, w, h, 8); fill(c, C(bg)); font(c, size); text(c, txt, x + (w - tw(c, txt)) / 2, y + h / 2 + size * .36, C(fg))


def pod_shape(c, x, yf, s=1., col="d8dee6", lit=0.):
    """background cryo pod (sharp hero pod is fprops.pod)"""
    w, h = 190 * s, 430 * s
    c.new_path(); rrect(c, x - w / 2, yf - h, w, h, 70 * s); fill(c, C(col))
    c.new_path(); rrect(c, x - w / 2 + 22 * s, yf - h + 40 * s, w - 44 * s, h - 120 * s, 50 * s); fill(c, mix(C("9ad0e8"), (0, 0, 0), .25))
    c.new_path(); rrect(c, x - w / 2 + 30 * s, yf - h + 50 * s, 20 * s, h - 160 * s, 10 * s); fill(c, (1, 1, 1, .25))
    c.rectangle(x - w / 2 - 10 * s, yf - 60 * s, w + 20 * s, 60 * s); fill(c, mix(C(col), (0, 0, 0), .35))
    c.new_path(); c.arc(x + w * .3, yf - 30 * s, 8 * s, 0, 7); fill(c, C("5aff8a") if lit else C("4a5058"))


# ------------------------------------------------------------------ 2026
def lab(c, w, h):
    """2026 cryo lab: row of pods, consoles, storm windows, warning stripes; pod 7 itself is drawn sharp at x 1200"""
    _grad(c, 0, 0, w, FLOOR, "3a4a58", "2a343e")
    for x in range(0, w, 200): line(c, [(x, 0), (x, FLOOR)], (0, 0, 0, .12), 3)
    for k, x in enumerate((140, 2000)):                                   # storm windows
        c.rectangle(x, 150, 300, 380); fill(c, C("1a2030"))
        for j in range(5): line(c, [(x + 30 + j * 60, 170), (x + 10 + j * 60, 510)], (.6, .7, .9, .25), 2)
        line(c, [(x + 200, 170), (x + 160, 300), (x + 210, 330), (x + 150, 500)], (.9, .95, 1, .55 * (k == 0)), 5)
        c.set_line_width(14); c.rectangle(x, 150, 300, 380); c.set_source_rgb(*C("8a96a2")); c.stroke()
    for k, x in enumerate((560, 820, 1580, 1840)): pod_shape(c, x, FLOOR - 10, .82, lit=1)
    for k, x in enumerate((560, 820, 1580, 1840)): font(c, 30); text(c, f"POD {[3, 5, 9, 11][k]}", x - 46, FLOOR - 380, (.85, .9, .95))
    c.rectangle(0, 60, w, 40); fill(c, C("2a323a"))                        # cable tray
    for x in range(0, w, 60): line(c, [(x, 100), (x + 20, 140)], C("1a2026"), 4)
    for x in (380, 2020): c.new_path(); rrect(c, x - 90, 700, 180, 260, 10); fill(c, C("4a5662")); c.rectangle(x - 70, 720, 140, 90); fill(c, C("0c2a34"))
    for x in (380, 2020):
        for j in range(5): line(c, [(x - 60, 740 + j * 14), (x - 60 + 30 + (j * 37) % 90, 740 + j * 14)], (.4, .9, .8, .7), 3)
    _sign(c, 1040, 180, 320, 70, "CRYO LAB B", "dce4ec", "2a3440", 36)
    _sign(c, 1470, 640, 280, 60, "DANGER -196 °C", "e8c040", "1a1a1a", 24)
    _tile_floor(c, w, h, FLOOR, "8a96a0")
    for x in range(0, w, 80): c.new_path(); c.move_to(x, FLOOR + 6); c.line_to(x + 40, FLOOR + 6); c.line_to(x + 20, FLOOR + 26); c.line_to(x - 20, FLOOR + 26); fill(c, (.9, .75, .2, .5))
    for x in (300, 1200, 2100): glow(c, x, 110, 260, "dff4ff", .2)


def lab_dark(c, w, h):
    """lab during the storm: lights out, red emergency light"""
    lab(c, w, h); c.rectangle(0, 0, w, h); c.set_source_rgba(.02, .02, .06, .62); c.fill()
    for x in (500, 1900): glow(c, x, 120, 420, "ff2a2a", .35)


# ------------------------------------------------------------------ the 1,000 years
def museum_old(c, w, h):
    """2126: the lab is a museum hall; marble, pillars, rope posts, other exhibits"""
    _grad(c, 0, 0, w, FLOOR, "c8bca8", "a89a86")
    for x in (240, 760, 1640, 2160):
        c.rectangle(x - 50, 80, 100, FLOOR - 80); fill(c, C("e0d6c4")); c.rectangle(x - 64, 70, 128, 40); fill(c, C("d0c4b0")); c.rectangle(x - 64, FLOOR - 50, 128, 50); fill(c, C("d0c4b0"))
        for j in range(4): line(c, [(x - 34 + j * 22, 110), (x - 34 + j * 22, FLOOR - 50)], (0, 0, 0, .08), 4)
    _frame_pic(c, 430, 300, 200, 150, 0); _frame_pic(c, 1900, 280, 160, 200, 2)
    _sign(c, 900, 120, 600, 80, "HALL OF THE 21st CENTURY", "3a3028", "f0e0c0", 34)
    for x, kind in ((480, 0), (1920, 1)):                                    # glass exhibit cases
        c.rectangle(x - 90, 760, 180, 320); fill(c, C("8a7a68")); c.rectangle(x - 80, 560, 160, 200); fill(c, (.85, .95, 1, .35))
        if kind == 0: c.new_path(); rrect(c, x - 30, 640, 60, 100, 10); fill(c, C("2a2a30"))           # old phone
        else: c.new_path(); c.arc(x, 690, 40, 0, 7); fill(c, C("c84a3a"))                               # old ball
    for x in (1000, 1400): c.rectangle(x - 6, 960, 12, 120); fill(c, C("c8a040")); c.new_path(); c.arc(x, 958, 14, 0, 7); fill(c, C("c8a040"))
    line(c, [(1000, 975), (1100, 1000), (1200, 1008), (1300, 1000), (1400, 975)], C("8a2a2a"), 10)           # velvet rope in front of pod 7
    _tile_floor(c, w, h, FLOOR, "b8ac98", 220)
    for x in (100, 1200, 2300): glow(c, x, 60, 360, "fff4d8", .25)


def underwater(c, w, h):
    """the sunken museum, 2326: blue water, light rays from above, weed, fish, broken pillars"""
    _grad(c, 0, 0, w, h, "2a7a9a", "0a2a40")
    for k in range(7):
        x = 200 + k * 330; c.new_path(); c.move_to(x, 0); c.line_to(x + 140, 0); c.line_to(x + 40, h); c.line_to(x - 120, h); c.set_source_rgba(.7, .95, 1, .06); c.fill()
    for x in (240, 760, 1640, 2160):
        c.save(); c.translate(x, FLOOR); c.rotate(.12 if x < 1200 else -.1); c.rectangle(-50, -620 + (x % 300), 100, 620 - (x % 300)); fill(c, C("5a7a80")); c.restore()
    r = random.Random(3)
    for k in range(40):
        x = r.uniform(0, w); hh = r.uniform(80, 260)
        c.new_path(); c.move_to(x, FLOOR + 20)
        for j in range(6): c.line_to(x + 18 * math.sin(j * 1.3 + k), FLOOR + 20 - hh * j / 5)
        c.set_source_rgba(.2, .5, .35, .8); c.set_line_width(9); c.stroke()
    _grad(c, 0, FLOOR, w, h - FLOOR, "3a5a5a", "1a2a30")
    for k in range(30): c.new_path(); ell(c, r.uniform(0, w), r.uniform(FLOOR + 10, h), r.uniform(30, 90), r.uniform(10, 26)); fill(c, (.25, .35, .35, .8))


def forest_ruins(c, w, h):
    """2626: forest over the ruins, a broken pillar with moss, morning light"""
    _grad(c, 0, 0, w, FLOOR, "a8c8a0", "6a8a5a")
    r = random.Random(8)
    for layer, (col, n, sc) in enumerate((("7a9a70", 14, .6), ("5a7a50", 10, .8), ("3a5a38", 7, 1.))):
        for k in range(n):
            x = r.uniform(-50, w + 50); th = r.uniform(500, 900) * sc
            c.rectangle(x - 18 * sc, FLOOR - th, 36 * sc, th); fill(c, mix(C("4a3a2a"), C(col), .4))
            for j in range(5): c.new_path(); c.arc(x + r.uniform(-90, 90) * sc, FLOOR - th + r.uniform(-60, 120) * sc, r.uniform(90, 150) * sc, 0, 7); fill(c, C(col))
    for x in (700, 1800):
        c.rectangle(x - 50, FLOOR - 300, 100, 300); fill(c, C("9a9a8a")); c.new_path(); ell(c, x, FLOOR - 300, 60, 18); fill(c, C("5a8a4a"))
    for k in range(8):
        x = 300 + k * 270; c.new_path(); c.move_to(x, 0); c.line_to(x + 100, 0); c.line_to(x - 100, FLOOR); c.line_to(x - 220, FLOOR); c.set_source_rgba(1, 1, .85, .07); c.fill()
    _grad(c, 0, FLOOR, w, h - FLOOR, "4a6a3a", "2a3a22")
    for k in range(120): x = r.uniform(0, w); y = r.uniform(FLOOR, h); line(c, [(x, y), (x + r.uniform(-8, 8), y - r.uniform(14, 34))], (.35, .55, .3, .9), 4)


def ruins_dark(c, w, h):
    """3026: deep under the new city — concrete roots, cables, rubble, a dripping pipe; only a weak light from above"""
    _grad(c, 0, 0, w, h, "1a1e26", "0a0c10")
    r = random.Random(4)
    for k in range(9):
        x = r.uniform(0, w); c.new_path(); c.move_to(x - 70, 0); c.line_to(x + 70, 0); c.line_to(x + 40, FLOOR); c.line_to(x - 40, FLOOR); fill(c, C("2a2e36"))
    for k in range(14):
        x0 = r.uniform(0, w); line(c, [(x0, 0), (x0 + r.uniform(-200, 200), r.uniform(200, 700)), (x0 + r.uniform(-300, 300), FLOOR - 40)], C("12141a"), r.uniform(5, 12))
    for k in range(30):
        x = r.uniform(0, w); c.new_path(); c.move_to(x, FLOOR); c.line_to(x + r.uniform(20, 60), FLOOR - r.uniform(30, 120)); c.line_to(x + r.uniform(80, 160), FLOOR); fill(c, C("2a2e34"))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("181a1e"))
    for k in range(20): c.new_path(); ell(c, r.uniform(0, w), r.uniform(FLOOR + 20, h), r.uniform(40, 120), r.uniform(8, 20)); fill(c, (.15, .25, .3, .5))   # puddles
    glow(c, 1200, 0, 700, "8ab0d0", .15)


# ------------------------------------------------------------------ 3026 city
def _tower(c, x, base, wd, ht, col, win="ffd890", r=None, night=False, crown=True):
    r = r or random.Random(int(x))
    c.new_path(); c.move_to(x - wd / 2, base); c.line_to(x - wd / 2, base - ht + wd * .3); c.curve_to(x - wd / 2, base - ht, x + wd / 2, base - ht, x + wd / 2, base - ht + wd * .3)
    c.line_to(x + wd / 2, base); fill(c, C(col))
    c.rectangle(x + wd * .2, base - ht + wd * .3, wd * .3, ht); fill(c, mix(C(col), (0, 0, 0), .18))
    for yy in range(int(base - ht + wd * .5), int(base), 26):
        for xx in range(int(x - wd / 2 + 8), int(x + wd / 2 - 8), 18):
            if r.random() < (.55 if night else .3): c.rectangle(xx, yy, 9, 12); fill(c, C(win), .85 if night else .5)
    for k in range(int(ht / 260)):                                                 # sky gardens rings (plastic, green-grey)
        yy = base - 200 - k * 260; c.new_path(); ell(c, x, yy, wd * .62, wd * .07); fill(c, mix(C(col), C("9ab0c0"), .4))
    if crown: line(c, [(x, base - ht), (x, base - ht - wd * .5)], mix(C(col), (1, 1, 1), .3), 4); c.new_path(); c.arc(x, base - ht - wd * .5, 6, 0, 7); fill(c, C("ff5a5a"))


def _moon_city(c, x, y, r):
    c.new_path(); c.arc(x, y, r, 0, 7); fill(c, C("e8e4d8"))
    for k in range(6): c.new_path(); c.arc(x - r * .4 + (k * 37 % 90) / 90 * r, y - r * .3 + (k * 53 % 70) / 70 * r * .8, r * .12, 0, 7); fill(c, C("cfcabc"))
    for k in range(70):
        a = k * 2.4; rr = r * (.15 + .7 * ((k * 7) % 10) / 10); px, py = x + math.cos(a) * rr, y + math.sin(a) * rr
        c.new_path(); c.arc(px, py, max(2.2, r * .018), 0, 7); fill(c, C("ffd27a")); glow(c, px, py, r * .06, "ffd27a", .35)   # moon city lights
    for k in range(3):                                                                    # glass domes
        dx, dy = x + (k - 1) * r * .4, y + r * (.15 + .2 * (k % 2)); c.new_path(); c.arc(dx, dy, r * .12, math.pi, 0); c.set_source_rgba(.7, .9, 1, .45); c.fill(); glow(c, dx, dy, r * .2, "fff0c0", .3)
    glow(c, x, y, r * 1.6, "fff4d8", .25)


def city3026(c, w, h, dusk=0.):
    """the 3026 skyline: 2 km towers, light bridges, flying-car lanes, the moon with lights"""
    top, bot = ("6a8ad0", "f0c8a0") if not dusk else ("2a2a5a", "e8885a")
    _grad(c, 0, 0, w, h, top, bot)
    _moon_city(c, 1900, 240, 120)
    r = random.Random(30)
    for layer, (col, n, base, sc) in enumerate((("8a9ac0", 16, 1250, .55), ("6a7aa8", 12, 1300, .8), ("4a5888", 8, 1380, 1.1))):
        if dusk: col = mix(C(col), C("2a2a48"), .5)
        xs = sorted(r.uniform(-60, w + 60) for _ in range(n))
        for x in xs:
            tc = col if isinstance(col, str) else "%02x%02x%02x" % tuple(int(v * 255) for v in col)
            tint = r.choice((None, "7ab0b0", "e8e0d0", "c8a870", "9a8ac0")); tc = "%02x%02x%02x" % tuple(int(v * 255) for v in mix(C(tc), C(tint), .35)) if tint else tc
            _tower(c, x, base, r.uniform(90, 170) * sc, r.uniform(700, 1250) * sc, tc, r=r, night=bool(dusk))
        if layer < 2:                                                              # light bridges between towers
            for k in range(3):
                x0 = r.uniform(0, w - 600); y0 = r.uniform(500, 900) * (1 if layer else .9)
                line(c, [(x0, y0), (x0 + r.uniform(300, 700), y0 + r.uniform(-40, 40))], (.6, .95, 1, .55), 6 * sc); line(c, [(x0, y0), (x0 + 500, y0)], (1, 1, 1, .0), 1)
        for k in range(10):                                                        # car lanes: dotted light streams
            y0 = r.uniform(380, 1000); x0 = r.uniform(-100, w)
            for j in range(8): c.new_path(); ell(c, x0 + j * 46, y0 + j * 2, 9 * sc, 3.5 * sc); fill(c, C("fff0c0") if k % 2 else C("ff7a6a"), .8)
    c.rectangle(0, 0, w, h); c.set_source_rgba(1, .9, .8, .06); c.fill()


def city_dusk(c, w, h): city3026(c, w, h, 1.)


def bridge(c, w, h):
    """the light bridge 200 floors up: clouds below, towers around; the bridge deck itself is MID (sharp, cast stands on it)"""
    city3026(c, w, h, .4)
    r = random.Random(12)
    for k in range(16): c.new_path(); ell(c, r.uniform(0, w), r.uniform(1150, 1350), r.uniform(200, 420), r.uniform(50, 100)); fill(c, (1, .96, .94, .85))


def bridge_mid(c):
    """glowing glass deck at y 1080, from the left edge to x 1820 (where it ENDS); rails"""
    c.new_path(); c.move_to(-100, 1080); c.line_to(1820, 1080); c.line_to(1800, 1112); c.line_to(-100, 1112); c.close_path(); c.set_source_rgba(.6, .95, 1, .75); c.fill()
    line(c, [(-100, 1080), (1820, 1080)], (.9, 1, 1), 5)
    for x in range(-100, 1800, 120): line(c, [(x, 1080), (x, 990)], (.7, .95, 1, .6), 4)
    line(c, [(-100, 990), (1800, 990)], (.8, 1, 1, .8), 5); glow(c, 1820, 1095, 90, "aef4ff", .7)


def plaza(c, w, h):
    """3026 street level: plastic trees (screens), shop fronts with holo signs, a moving walkway floor"""
    city3026(c, w, h)
    c.rectangle(0, 520, w, FLOOR - 520); fill(c, C("c8ccd8"))
    for k, x in enumerate(range(60, w, 400)):
        c.new_path(); rrect(c, x, 600, 320, 360, 14); fill(c, C(["3a4a6a", "4a3a5a", "2a5a5a", "5a4a3a", "3a3a4a", "4a5a3a"][k % 6]))
        c.new_path(); rrect(c, x + 20, 620, 280, 120, 10); fill(c, C(["ff7ac8", "7affe8", "ffd27a", "9a8aff", "ff8a5a", "7ad0ff"][k % 6]), .75)
        font(c, 34); text(c, ["PRINT-A-MEAL", "SKY TAXI", "MEMORY BAR", "AIR+ SHOP", "ROBO PETS", "CHRONOS"][k % 6], x + 30, 694, (1, 1, 1))
        c.rectangle(x + 40, 760, 240, 200); fill(c, C("1a2030")); glow(c, x + 160, 860, 140, "9ad0ff", .25)
    for k, x in enumerate((420, 1260, 2060)):                                     # screen-trees: a pole with a leaf hologram
        c.rectangle(x - 10, 700, 20, FLOOR - 700); fill(c, C("8a8e98"))
        c.new_path(); rrect(c, x - 130, 380, 260, 330, 30); fill(c, C("4ad0a0"), .55)
        for j in range(5): line(c, [(x - 110, 420 + j * 60), (x + 110, 420 + j * 60)], (1, 1, 1, .12), 3)
    _tile_floor(c, w, h, FLOOR, "d8dce6", 200)
    for y in (1150, 1250): line(c, [(0, y), (w, y)], (.4, .9, 1, .5), 4)


def plastic_park(c, w, h):
    """the biggest 'park' in the city: plastic grass, screen trees, fake birds on poles, towers behind"""
    city3026(c, w, h)
    for k, x in enumerate(range(120, w, 330)):
        c.rectangle(x - 9, 560, 18, FLOOR - 560); fill(c, C("9a9ea8"))
        c.new_path(); c.arc(x, 520, 150, 0, 7); fill(c, C("5ad08a"), .5); c.new_path(); c.arc(x, 520, 150, 0, 7); c.set_source_rgba(1, 1, 1, .25); c.set_line_width(4); c.stroke()
        font(c, 22); text(c, "TREE v9", x - 46, 530, (1, 1, 1))
    for k, x in enumerate((300, 1500, 2100)): _sign(c, x, 860, 240, 56, "DO NOT WATER", "dfe4ee", "3a4a5a", 26)
    _grad(c, 0, FLOOR - 20, w, h - FLOOR + 20, "5ae07a", "3ab05a")
    for x in range(0, w, 24): line(c, [(x, FLOOR - 20), (x, h)], (1, 1, 1, .08), 2)


def museum_2026(c, w, h):
    """3026 museum about the 21st century: white hall, glass cases are drawn sharp in shots (fprops.case)"""
    _grad(c, 0, 0, w, FLOOR, "eef0f4", "d4d8e0")
    for x in range(0, w, 300): c.rectangle(x, 0, 6, FLOOR); fill(c, (0, 0, 0, .05))
    c.new_path(); rrect(c, 760, 110, 880, 110, 14); fill(c, C("1a2030")); font(c, 50); text(c, "THE ANCIENT 21st CENTURY", 800, 185, C("9ae8ff"))
    for x in (200, 2200): c.new_path(); rrect(c, x - 110, 300, 220, 300, 14); fill(c, C("c8ccd8")); glow(c, x, 450, 120, "9ad0ff", .2)
    font(c, 26); text(c, "THEY ATE PLANTS!", 108, 460, C("3a4a6a")); text(c, "THEY TYPED!", 2128, 460, C("3a4a6a"))
    for x in (520, 1880):                                                         # ancient dinosaur-like exhibit: a giant old car on a plinth
        c.new_path(); rrect(c, x - 220, 880, 440, 60, 8); fill(c, C("c8ccd8"))
        c.new_path(); c.move_to(x - 190, 880); c.line_to(x - 170, 800); c.line_to(x - 80, 760); c.line_to(x + 90, 760); c.line_to(x + 170, 810); c.line_to(x + 190, 880); fill(c, C("c84a3a") if x < 1200 else C("3a6ad8"))
        for wx in (x - 110, x + 110): c.new_path(); c.arc(wx, 880, 34, 0, 7); fill(c, C("2a2a30"))
        c.new_path(); rrect(c, x - 70, 770, 140, 40, 6); fill(c, C("9ad0e8"))
    font(c, 24); text(c, "\"CAR\" (ran on fire)", 400, 990, C("3a4a6a")); text(c, "\"CAR\" (also fire)", 1770, 990, C("3a4a6a"))
    for x in (900, 1500): c.new_path(); rrect(c, x - 120, 1020, 240, 30, 8); fill(c, C("b8bcc8"))
    _tile_floor(c, w, h, FLOOR, "f0f2f6", 240)
    for x in (400, 1200, 2000): glow(c, x, 40, 360, "ffffff", .3)


def office(c, w, h):
    """Vance's office at the top of the Chronos tower: glass wall with the city, desk is MID"""
    city3026(c, w, h, .2)
    for x in range(0, w, 400): c.rectangle(x - 8, 0, 16, FLOOR); fill(c, C("1a1e28"))
    c.rectangle(0, 0, w, 70); fill(c, C("1a1e28")); font(c, 60); text(c, "CHRONOS", 960, 52, C("ffd27a"))
    _grad(c, 0, FLOOR, w, h - FLOOR, "2a2e3a", "14161c")
    for x in range(0, w, 200): line(c, [(x, FLOOR), (x * 1.3 - 360, h)], (1, 1, 1, .05), 3)


def office_mid(c):
    c.new_path(); rrect(c, 1450, 870, 700, 40, 10); fill(c, C("e8e4da")); c.rectangle(1500, 910, 600, 170); fill(c, C("3a3a44"))
    c.new_path(); rrect(c, 1700, 790, 200, 80, 8); fill(c, C("0c1420")); glow(c, 1800, 830, 80, "ffd27a", .2)


def hideout(c, w, h):
    """Mia's old lab at the city edge, 900 years later: dust, broken pods, vines? no — no plants (blight). Old metal sign, projector."""
    _grad(c, 0, 0, w, FLOOR, "4a4038", "2a2622")
    for x in range(0, w, 180): line(c, [(x, 0), (x + 30, FLOOR)], (0, 0, 0, .15), 3)
    for x in (420, 1980): pod_shape(c, x, FLOOR - 10, .8, col="9a948a")
    c.new_path(); rrect(c, 760, 260, 880, 360, 10); fill(c, C("2a2a2e"))                 # dead big screen
    for k in range(6): line(c, [(800 + k * 140, 280), (760 + k * 140 + 60, 600)], (1, 1, 1, .04), 3)
    _sign(c, 900, 120, 600, 90, "DR. MIA HART - CRYO LAB", "8a8478", "2a2622", 36)
    for k in range(5): c.rectangle(80 + k * 30, 200, 20, 600); fill(c, (0, 0, 0, .1))
    glow(c, 1200, 100, 500, "c8b090", .2)
    _tile_floor(c, w, h, FLOOR, "6a6058", 200)
    r = random.Random(9)
    for k in range(40): c.new_path(); ell(c, r.uniform(0, w), r.uniform(FLOOR + 10, h), r.uniform(20, 60), r.uniform(5, 12)); fill(c, (.75, .7, .62, .25))


def elevator(c, w, h):
    """glass elevator shaft view: city rushing down past it (camera y moves in shots)"""
    city3026(c, w, h)
    for x in (560, 1840): c.rectangle(x - 14, 0, 28, h); fill(c, C("3a4050"))


def elevator_mid(c):
    c.rectangle(700, 1080, 1000, 26); fill(c, C("9aa0b0")); c.rectangle(700, 1106, 1000, 60); fill(c, C("5a6070"))
    for x in (700, 1700): c.rectangle(x - 8, 380, 16, 700); fill(c, C("c8ccd8"))
    c.rectangle(700, 372, 1000, 16); fill(c, C("c8ccd8")); line(c, [(700, 760), (1700, 760)], (.85, .9, 1, .6), 5)


SETS.update({"lab": lab, "lab_dark": lab_dark, "museum_old": museum_old, "underwater": underwater, "forest_ruins": forest_ruins, "ruins_dark": ruins_dark,
             "city3026": city3026, "city_dusk": city_dusk, "bridge": bridge, "plaza": plaza, "plastic_park": plastic_park, "museum_2026": museum_2026,
             "office": office, "hideout": hideout, "elevator": elevator})
MID.update({"bridge": bridge_mid, "office": office_mid, "elevator": elevator_mid})
