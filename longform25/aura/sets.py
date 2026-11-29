"""Sets drawn at world size 2400x1350 (floor line FLOOR), muted palette; rlib.bake() blurs them.
Every set is full of small props (owner: never empty backgrounds)."""
from rlib import *
FLOOR = 1080


def _wood_floor(c, w, h, y, col, plank=90, rng=None):
    rng = rng or random.Random(1)
    g = cairo.LinearGradient(0, y, 0, h); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, *mix(col, (0, 0, 0), .35))
    c.rectangle(0, y, w, h - y); c.set_source(g); c.fill()
    for k in range(int((h - y) / 26) + 1):
        yy = y + k * 26 * (1 + k * .08)
        line(c, [(0, yy), (w, yy)], (*mix(col, (0, 0, 0), .25), .5), 2)
        off = rng.random() * plank * 3
        for x in range(int(-off), w, int(plank * 3 + k * 20)): line(c, [(x, yy), (x, yy + 26 * (1 + k * .08))], (*mix(col, (0, 0, 0), .25), .4), 2)


def _window(c, x, y, w, h, sky=("a8c8d8", "e8e0c8"), frame="e8e4da", houses=True, night=False, curtain=None, sill=True):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *C(sky[0])); g.add_color_stop_rgb(1, *C(sky[1]))
    c.rectangle(x, y, w, h); c.set_source(g); c.fill()
    if houses:
        r = random.Random(int(x))
        for k in range(int(w / 110) + 2):
            hx = x - 30 + k * 115 + r.uniform(-10, 10); hh = r.uniform(.25, .42) * h; hw = r.uniform(80, 105)
            col = C("8a9aa8") if not night else C("2a3450")
            c.new_path(); c.move_to(hx, y + h); c.line_to(hx, y + h - hh); c.line_to(hx + hw / 2, y + h - hh - hw * .45); c.line_to(hx + hw, y + h - hh); c.line_to(hx + hw, y + h); fill(c, col)
            for j in range(2):
                wc = C("f0d89a") if night and r.random() < .6 else mix(col, (1, 1, 1), .25)
                c.rectangle(hx + 15 + j * (hw - 45), y + h - hh * .7, 16, 20); fill(c, wc)
        c.rectangle(x, y + h - 30, w, 30); fill(c, C("7a8a7a") if not night else C("1e2638"))
    for k in (1, 2):
        c.rectangle(x + w * k / 3 - 5, y, 10, h); fill(c, C(frame))
    c.rectangle(x, y + h * .42 - 5, w, 10); fill(c, C(frame))
    c.set_line_width(16); c.rectangle(x, y, w, h); c.set_source_rgb(*C(frame)); c.stroke()
    if sill: c.rectangle(x - 30, y + h + 6, w + 60, 22); fill(c, mix(C(frame), (0, 0, 0), .1))
    if curtain:
        for sd in (0, 1):
            cx0 = x - 70 if sd == 0 else x + w + 10
            c.new_path(); c.move_to(cx0, y - 50); c.line_to(cx0 + 60, y - 50)
            c.curve_to(cx0 + 70, y + h * .5, cx0 + 50, y + h * .8, cx0 + 64, y + h + 60); c.line_to(cx0 - 4, y + h + 60); c.close_path(); fill(c, C(curtain))
            for j in range(3): line(c, [(cx0 + 12 + j * 16, y - 40), (cx0 + 14 + j * 16, y + h + 50)], (*mix(C(curtain), (0, 0, 0), .2), .6), 3)
        c.rectangle(x - 90, y - 62, w + 180, 12); fill(c, C("5a4a3a"))


def _clock(c, x, y, r, hm=(7, 0)):
    c.new_path(); c.arc(x, y, r + 6, 0, 7); fill(c, C("3a3a40")); c.new_path(); c.arc(x, y, r, 0, 7); fill(c, C("f4f2ec"))
    for k in range(12):
        a = k / 12 * 2 * math.pi; line(c, [(x + math.sin(a) * r * .8, y - math.cos(a) * r * .8), (x + math.sin(a) * r * .92, y - math.cos(a) * r * .92)], C("3a3a40"), 3)
    ha = (hm[0] % 12 + hm[1] / 60) / 12 * 2 * math.pi; ma = hm[1] / 60 * 2 * math.pi
    line(c, [(x, y), (x + math.sin(ha) * r * .5, y - math.cos(ha) * r * .5)], C("2a2a30"), 6)
    line(c, [(x, y), (x + math.sin(ma) * r * .75, y - math.cos(ma) * r * .75)], C("2a2a30"), 4)


def _frame_pic(c, x, y, w, h, kind=0, frame="c8a060"):
    c.rectangle(x - 8, y - 8, w + 16, h + 16); fill(c, C(frame))
    cols = [("e8a070", "4a6a9a"), ("9ac0a0", "e8e0c0"), ("d8c0e0", "6a5a8a")][kind % 3]
    c.rectangle(x, y, w, h); fill(c, C(cols[1]))
    c.rectangle(x, y + h * .55, w, h * .45); fill(c, C(cols[0]))
    c.new_path(); c.arc(x + w * .7, y + h * .4, h * .12, 0, 7); fill(c, C("f8e8b0"))


def _plant(c, x, y, s=1., pot="c8704a"):
    c.new_path(); c.move_to(x - 28 * s, y - 50 * s); c.line_to(x + 28 * s, y - 50 * s); c.line_to(x + 20 * s, y); c.line_to(x - 20 * s, y); fill(c, C(pot))
    r = random.Random(int(x))
    for k in range(9):
        a = -math.pi / 2 + r.uniform(-1.1, 1.1); L = r.uniform(50, 90) * s
        ex, ey = x + math.cos(a) * L, y - 50 * s + math.sin(a) * L
        ell(c, (x + ex) / 2, (y - 50 * s + ey) / 2, L * .5, 9 * s, a); fill(c, C("4a8a5a") if k % 2 else C("3a7048"))


# ------------------------------------------------------------------ KITCHEN (morning)
def kitchen(c, w, h):
    g = cairo.LinearGradient(0, 0, 0, FLOOR); g.add_color_stop_rgb(0, *C("5f8a86")); g.add_color_stop_rgb(1, *C("4d7470"))
    c.rectangle(0, 0, w, FLOOR); c.set_source(g); c.fill()
    for y in range(560, 820, 36):                          # backsplash tiles
        for x in range(0 + (18 if (y // 36) % 2 else 0), w, 36): c.rectangle(x + 1, y + 1, 34, 34); fill(c, C("d8dcd4") if (x // 36 + y // 36) % 5 else C("c8d0cc"))
    _window(c, 980, 250, 470, 330, curtain="c8704a")
    _clock(c, 700, 230, 58, (7, 2))
    for x in range(150, 900, 190):                         # upper cabinets
        c.rectangle(x, 160, 180, 330); fill(c, C("e6e0d2")); c.rectangle(x + 14, 174, 152, 302); fill(c, C("dcd4c4"))
        c.rectangle(x + 150, 300, 8, 60); fill(c, C("8a8478"))
    for x in range(1560, 2300, 190):
        c.rectangle(x, 160, 180, 330); fill(c, C("e6e0d2")); c.rectangle(x + 14, 174, 152, 302); fill(c, C("dcd4c4")); c.rectangle(x + 20, 300, 8, 60); fill(c, C("8a8478"))
    c.rectangle(0, 820, w, 30); fill(c, C("b8b0a0"))               # counter
    for x in range(0, w, 210):
        if 300 < x < 520: continue
        c.rectangle(x + 6, 850, 198, FLOOR - 850); fill(c, C("e2dccd")); c.rectangle(x + 20, 866, 170, 80); fill(c, C("d6cfbe"))
        c.rectangle(x + 90, 900, 40, 8); fill(c, C("8a8478")); c.rectangle(x + 20, 960, 170, FLOOR - 980); fill(c, C("d6cfbe"))
    # fridge
    c.new_path(); rrect(c, 300, 360, 230, FLOOR - 360, 18); fill(c, C("d8dde0"))
    line(c, [(305, 620), (525, 620)], C("aab0b4"), 4); c.rectangle(500, 420, 10, 150); fill(c, C("9aa0a4")); c.rectangle(500, 660, 10, 150); fill(c, C("9aa0a4"))
    for k, (dx, dy, col) in enumerate(((40, 420, "f0c050"), (120, 450, "e86a6a"), (70, 520, "6a9ae0"), (160, 700, "6ac08a"))):
        c.rectangle(300 + dx, dy, 70, 56); fill(c, C("f8f6f0")); line(c, [(310 + dx, dy + 20), (350 + dx, dy + 30), (340 + dx, dy + 44)], C(col), 4)
        c.new_path(); c.arc(335 + dx, dy - 2, 7, 0, 7); fill(c, C(col))
    # stove + kettle + pans + toaster + bowls + plant
    c.rectangle(1650, 790, 260, 30); fill(c, C("3a3a40"))
    for k in range(2): c.new_path(); ell(c, 1710 + k * 140, 805, 50, 10); c.set_source_rgb(.15, .15, .17); c.fill()
    c.new_path(); rrect(c, 1690, 720, 90, 76, 30); fill(c, C("c85a3a")); line(c, [(1700, 720), (1735, 690), (1770, 720)], C("3a3a40"), 6)
    c.new_path(); c.move_to(1780, 750); c.line_to(1815, 735); line(c, [(1780, 750), (1818, 732)], C("c85a3a"), 10)
    for k, (x, r_) in enumerate(((1590, 46), (1700, 56), (1830, 40))):
        line(c, [(x, 520), (x, 560)], C("5a5a60"), 3); c.new_path(); c.arc(x, 590, r_, 0, 7); fill(c, C("3a3e46")); line(c, [(x, 590 - r_), (x, 590 - r_ - 50)], C("2a2a30"), 8)
    line(c, [(1540, 520), (1880, 520)], C("6a6a70"), 6)
    c.new_path(); rrect(c, 640, 740, 120, 80, 14); fill(c, C("b8bcc4")); c.rectangle(665, 728, 26, 14); fill(c, C("2a2a30")); c.rectangle(705, 728, 26, 14); fill(c, C("2a2a30"))
    for k in range(3): c.new_path(); ell(c, 860 + k * 70, 806, 32, 14); fill(c, C(["e8d8a8", "a8c8e8", "e8b0a0"][k]))
    c.rectangle(940, 690, 90, 130); fill(c, C("e8e2d6")); c.rectangle(950, 705, 70, 30); fill(c, C("c86a4a"))       # cereal box
    _plant(c, 1240, 820, 1.0); _plant(c, 2150, 820, .8, "6a8ac8")
    for k in range(6): c.rectangle(1080 + k * 22, 720, 16, 100 - k * 6); fill(c, C(["c84a3a", "e8c04a", "4a8ac8", "6ab07a", "d87aa0", "8a6ad8"][k]))   # spice jars / cookbooks
    _frame_pic(c, 2120, 230, 130, 100, 1)
    c.rectangle(2000, 560, 160, 200); fill(c, C("f2eee4")); font(c, 22)
    for k in range(5): line(c, [(2020, 600 + k * 30), (2140 - (k % 2) * 40, 600 + k * 30)], C("8a8478"), 3)              # family calendar
    _wood_floor(c, w, h, FLOOR, C("8a6a4a"))
    g = cairo.LinearGradient(1000, 250, 1500, 1350); g.add_color_stop_rgba(0, 1, .95, .8, .22); g.add_color_stop_rgba(1, 1, .95, .8, 0)
    c.new_path(); c.move_to(980, 250); c.line_to(1450, 250); c.line_to(1900, 1350); c.line_to(1100, 1350); c.close_path(); c.set_source(g); c.fill()   # light shaft


# ------------------------------------------------------------------ SCHOOL HALLWAY
def hallway(c, w, h):
    c.rectangle(0, 0, w, FLOOR); fill(c, C("c9c3b0"))
    c.rectangle(0, 0, w, 120); fill(c, C("e8e4da"))
    for x in range(100, w, 400):                           # ceiling lights
        c.rectangle(x, 100, 240, 22); fill(c, C("fffbe8")); glow(c, x + 120, 130, 260, "fff6d8", .25)
    c.rectangle(0, 470, w, 16); fill(c, C("3a6a8a"))       # stripe
    r = random.Random(4)
    x = 40
    while x < w - 80:
        if 900 < x < 1200:                                 # classroom door with window + notice board
            c.rectangle(930, 360, 220, FLOOR - 360); fill(c, C("8a5a3a")); c.rectangle(960, 400, 80, 150); fill(c, C("b8d0d8"))
            c.new_path(); c.arc(1120, 720, 10, 0, 7); fill(c, C("d8c060")); c.rectangle(940, 300, 200, 44); fill(c, C("f4f0e6"))
            font(c, 30); c.set_source_rgb(*C("3a3a40")); c.move_to(975, 333); c.show_text("ROOM 12"); x = 1200; continue
        if 1700 < x < 2050:                                # trophy case + posters
            c.rectangle(1720, 520, 300, 360); fill(c, C("6a4a32")); c.rectangle(1735, 535, 270, 330); fill(c, C("a8c0c8"))
            for k in range(5):
                tx = 1760 + k * 52; c.new_path(); c.move_to(tx, 700 - k % 2 * 30); c.line_to(tx + 30, 700 - k % 2 * 30); c.line_to(tx + 22, 740 - k % 2 * 30); c.line_to(tx + 8, 740 - k % 2 * 30); fill(c, C("e0b840"))
                c.rectangle(tx + 10, 740 - k % 2 * 30, 10, 30); fill(c, C("e0b840")); c.rectangle(tx, 770 - k % 2 * 30, 30, 10); fill(c, C("5a4030"))
            line(c, [(1735, 790), (2005, 790)], C("6a4a32"), 6); line(c, [(1735, 650), (2005, 650)], C("6a4a32"), 6)
            for k, col in enumerate(("e86a4a", "4a9ae0", "f0c040")):
                c.rectangle(1760 + k * 90, 250 + (k % 2) * 30, 70, 100); fill(c, C(col)); c.rectangle(1768 + k * 90, 260 + (k % 2) * 30, 54, 40); fill(c, C("f8f4ea"))
            x = 2060; continue
        col = C(["4a7aa8", "4a7aa8", "5a8ab4"][r.randrange(3)])              # lockers
        c.rectangle(x, 500, 92, FLOOR - 510); fill(c, col)
        c.rectangle(x + 2, 500, 88, FLOOR - 510); c.set_source_rgba(0, 0, 0, .08); c.fill()
        for k in range(4): line(c, [(x + 22, 530 + k * 14), (x + 70, 530 + k * 14)], (*mix(col, (0, 0, 0), .35), 1), 4)
        c.rectangle(x + 72, 700, 8, 40); fill(c, C("c8ccd0"))
        line(c, [(x, 500), (x, FLOOR - 10)], (*mix(col, (0, 0, 0), .4), 1), 4)
        if r.random() < .3:                                 # stickers / notes
            c.rectangle(x + 20, 600 + r.uniform(0, 60), 40, 36); fill(c, C(r.choice(["f0e070", "f0a0c0", "a0e0b0"])))
        x += 96
    for k, (px, col, t) in enumerate(((300, "e86a4a", "TALENT SHOW"), (1350, "6a5ad8", "BE KIND"), (2200, "3aa86a", "MATH CLUB"))):
        c.save(); c.translate(px, 330); c.rotate((k - 1) * .03); c.rectangle(-90, -70, 180, 130); fill(c, C(col))
        font(c, 24); e = c.text_extents(t); c.set_source_rgb(1, 1, 1); c.move_to(-e.x_advance / 2, 5); c.show_text(t); c.restore()
    c.rectangle(0, FLOOR - 12, w, 12); fill(c, C("6a6458"))
    g = cairo.LinearGradient(0, FLOOR, 0, h); g.add_color_stop_rgb(0, *C("b8b2a0")); g.add_color_stop_rgb(1, *C("8a8474")); c.rectangle(0, FLOOR, w, h - FLOOR); c.set_source(g); c.fill()
    for x in range(0, w, 120):
        for y in range(FLOOR, h, 60): c.rectangle(x + 2, y + 2, 116, 56); c.set_source_rgba(1, 1, 1, .05 if (x // 120 + y // 60) % 2 else 0); c.fill()
    for x in range(100, w, 400): glow(c, x + 120, FLOOR + 120, 200, "ffffff", .12)       # floor reflections


# ------------------------------------------------------------------ GYM (aura duel)
def gym(c, w, h):
    c.rectangle(0, 0, w, h); fill(c, C("5a5048"))
    for x in range(0, w, 300):                              # high windows
        c.rectangle(x + 40, 60, 220, 120); fill(c, C("9ab0c0")); line(c, [(x + 150, 60), (x + 150, 180)], C("4a4038"), 8)
    for k in range(4):                                      # bleachers with a painted crowd (blurred later)
        y = 330 + k * 150; c.rectangle(0, y + 110, w, 40); fill(c, C("7a6a58") if k % 2 else C("6a5a4a"))
    r = random.Random(9)
    for k in range(4):
        y = 330 + k * 150; s_ = .62 + k * .06
        for x in range(20 + (k % 2) * 45, w, int(95 * s_)):
            if r.random() < .12: continue
            xx = x + r.uniform(-8, 8); ch = extra(r.randrange(40), 300 * s_)
            up = r.random() < .2
            draw_char(c, ch, xx, y + 145 + 0.0, None, dict(face=r.choice((-1, 0, 0, 1)), expr=r.choice(("neutral", "shock", "happy")),
                      la=WAVE if up else DOWN, ra=(.4, 2.2) if r.random() < .25 else DOWN, noshadow=1), None)
        c.rectangle(0, y + 120, w, 30); fill(c, C("5a4a3a"))
    c.rectangle(1000, 120, 400, 160); fill(c, C("1a1a1e")); font(c, 60); c.set_source_rgb(*C("ff5a3a")); c.move_to(1040, 220); c.show_text("HOME 00"); c.set_source_rgb(*C("ffd040")); c.move_to(1250, 260)
    for k, (bx, col, t) in enumerate(((180, "c83a3a", "GO TIGERS"), (2000, "3a6ac8", "STATE CHAMPS 2019"))):
        c.rectangle(bx, 200, 300, 90); fill(c, C(col)); font(c, 30); e = c.text_extents(t); c.set_source_rgb(1, 1, 1); c.move_to(bx + 150 - e.x_advance / 2, 258); c.show_text(t)
    c.rectangle(0, 930, w, 160); fill(c, C("3a3a40")); line(c, [(0, 930), (w, 930)], C("2a2a2e"), 6)   # wall pads
    _wood_floor(c, w, h, FLOOR, C("c8964e"), plank=140)
    line(c, [(0, FLOOR + 60), (w, FLOOR + 60)], C("e8e0d0"), 5); c.save(); c.translate(1200, FLOOR + 140); c.scale(1, .22); c.new_path(); c.arc(0, 0, 420, 0, 7); c.restore()
    c.set_source_rgb(*C("e8e0d0")); c.set_line_width(5); c.stroke()
    for gx in (110, 2290): glow(c, gx, 360, 380, "fff0c8", .2)


SETS = {"kitchen": kitchen, "hallway": hallway, "gym": gym}


# ------------------------------------------------------------------ BEDROOM (day / night)
def _bedroom(c, w, h, night):
    wall = C("5a6a8a") if not night else C("2a3048")
    c.rectangle(0, 0, w, FLOOR); fill(c, wall)
    for x in range(0, w, 60): c.rectangle(x, 0, 30, FLOOR); fill(c, (*mix(wall, (1, 1, 1), .04), 1))     # wallpaper stripes
    _window(c, 1350, 240, 420, 360, sky=("2a3a6a", "4a5a8a") if night else ("a8c8e0", "f0e0c0"), houses=True, night=night, curtain="3a5a9a")
    if night: c.new_path(); c.arc(1660, 320, 30, 0, 7); fill(c, C("f4f0d8"))
    # posters / shelf / guitar / desk
    for k, (px, col) in enumerate(((180, "e8604a"), (420, "4ab0d0"), (2150, "f0c040"))):
        c.save(); c.translate(px, 330); c.rotate((k - 1) * .04); c.rectangle(-80, -110, 160, 220); fill(c, C(col))
        c.new_path(); c.arc(0, -10, 45, 0, 7); fill(c, (1, 1, 1, .5)); c.rectangle(-60, 60, 120, 20); fill(c, (1, 1, 1, .7)); c.restore()
    c.rectangle(650, 470, 360, 16); fill(c, C("8a6a4a"))
    for k in range(7): c.rectangle(660 + k * 30, 380 + (k % 3) * 10, 24, 90 - (k % 3) * 10); fill(c, C(["c84a3a", "e8c04a", "4a8ac8", "6ab07a", "d87aa0", "8a6ad8", "e8e0d0"][k]))
    c.new_path(); c.arc(900, 440, 30, 0, 7); fill(c, C("e8c04a")); c.rectangle(940, 410, 50, 60); fill(c, C("4a4a5a"))     # trophy + speaker
    c.rectangle(1900, 760, 360, 24); fill(c, C("7a5a3a")); c.rectangle(1910, 784, 20, FLOOR - 784); fill(c, C("6a4a2a")); c.rectangle(2230, 784, 20, FLOOR - 784); fill(c, C("6a4a2a"))
    c.new_path(); rrect(c, 1960, 600, 220, 150, 10); fill(c, C("1e2028")); c.rectangle(1975, 612, 190, 124); fill(c, C("3a5a9a") if not night else C("5a7ad0"))
    c.rectangle(2055, 750, 30, 12); fill(c, C("2a2a30"))
    glow(c, 2070, 670, 220, "7aa0ff", .25 if night else .08)
    c.new_path(); c.move_to(1750, FLOOR); c.line_to(1770, 700); c.line_to(1830, 700); c.line_to(1850, FLOOR); fill(c, C("3a3a44")) if False else None
    # bed (low, cast-scaled: mattress top = seat height ≈ .2 h above the floor line) with pillow at the right end, nightstand, alarm, lamp
    c.new_path(); rrect(c, 1040, 870, 40, FLOOR - 870, 10); fill(c, C("7a5236"))             # headboard
    c.rectangle(150, 1045, 900, 30); fill(c, C("8a5e3e"))
    c.new_path(); rrect(c, 150, 1000, 900, 55, 22); fill(c, C("e8e8f0"))                      # mattress
    c.new_path(); rrect(c, 825, 955, 200, 60, 28); fill(c, C("f4f4fa"))                       # pillow
    c.rectangle(1080, 1000, 170, 80); fill(c, C("7a5a3a")); c.rectangle(1095, 1035, 140, 7); fill(c, C("5a4028"))
    c.new_path(); rrect(c, 1110, 952, 100, 48, 12); fill(c, C("2a2a30"))
    line(c, [(1225, 1000), (1225, 890)], C("4a4a50"), 6); c.new_path(); c.move_to(1185, 890); c.line_to(1265, 890); c.line_to(1245, 830); c.line_to(1205, 830); fill(c, C("f0d8a0"))
    if night: glow(c, 1225, 880, 260, "ffcf80", .35)
    # rug + floor
    _wood_floor(c, w, h, FLOOR, C("7a5a42"))
    c.save(); c.translate(1500, FLOOR + 120); c.scale(1, .2); c.new_path(); c.arc(0, 0, 520, 0, 7); c.restore(); fill(c, C("b85a5a") if not night else C("6a3a4a"))
    if not night:
        g = cairo.LinearGradient(1350, 240, 1700, 1350); g.add_color_stop_rgba(0, 1, .95, .8, .22); g.add_color_stop_rgba(1, 1, .95, .8, 0)
        c.new_path(); c.move_to(1350, 240); c.line_to(1770, 240); c.line_to(2000, 1350); c.line_to(1250, 1350); c.close_path(); c.set_source(g); c.fill()
    else:
        c.rectangle(0, 0, w, h); c.set_source_rgba(.05, .08, .2, .25); c.fill()


def bedroom(c, w, h): _bedroom(c, w, h, False)
def bedroom_night(c, w, h): _bedroom(c, w, h, True)


# ------------------------------------------------------------------ STREET (walk to school)
def street(c, w, h):
    g = cairo.LinearGradient(0, 0, 0, 700); g.add_color_stop_rgb(0, *C("9ec4dc")); g.add_color_stop_rgb(1, *C("e8e0c8")); c.rectangle(0, 0, w, 800); c.set_source(g); c.fill()
    for k, (x, y, s_) in enumerate(((250, 150, 1), (900, 110, .8), (1700, 170, 1.1), (2200, 90, .7))):
        for dx, dy, r_ in ((0, 0, 50), (55, -20, 60), (115, 0, 48), (60, 18, 50)): c.new_path(); c.arc(x + dx * s_, y + dy * s_, r_ * s_, 0, 7); fill(c, C("f6f4ee"))
    r = random.Random(12)
    for k in range(7):                                       # houses with porches, fences, trees
        x = -60 + k * 380; hw = 320; hh = r.uniform(300, 360); col = C(["d8a878", "a8b8c8", "e8d0a8", "b8c8a8", "d8b0b0", "c8c0d8", "e0c890"][k])
        roof = C(["8a4a3a", "4a5a6a", "6a4a3a", "5a6a4a", "7a3a3a", "4a4a6a", "8a5a2a"][k])
        c.rectangle(x, 820 - hh, hw, hh); fill(c, col)
        c.new_path(); c.move_to(x - 30, 820 - hh); c.line_to(x + hw / 2, 820 - hh - 150); c.line_to(x + hw + 30, 820 - hh); fill(c, roof)
        c.rectangle(x + 130, 820 - 150, 64, 150); fill(c, C(["3a6ab0", "b04a3a", "2a7a5a", "e0b040", "3a3a4a", "6a3a8a", "3a8a9a"][k]))
        c.new_path(); c.arc(x + 182, 820 - 75, 5, 0, 7); fill(c, C("e8c860"))
        for wx in (x + 30, x + 230):
            c.rectangle(wx, 820 - hh + 60, 64, 76); fill(c, C("d8e8f0")); line(c, [(wx + 32, 820 - hh + 60), (wx + 32, 820 - hh + 136)], C("f4f4f4"), 5)
            c.rectangle(wx - 6, 820 - hh + 136, 76, 8); fill(c, C("f4f4f4"))
        c.rectangle(x + 230, 820 - hh - 120, 34, 70); fill(c, mix(roof, (0, 0, 0), .2))
        for fx in range(int(x), int(x + hw + 60), 26): c.rectangle(fx, 760, 14, 70); fill(c, C("f4f2ea"))      # picket fence
        line(c, [(x, 780), (x + hw + 60, 780)], C("f4f2ea"), 8)
        if k % 2: c.new_path(); c.arc(x + hw + 40, 640, 90, 0, 7); fill(c, C("5a8a4a")); c.rectangle(x + hw + 30, 700, 22, 130); fill(c, C("6a4a2a"))
    c.rectangle(0, 830, w, 260); fill(c, C("b8b4a8"))                         # sidewalk
    for x in range(0, w, 160): line(c, [(x, 830), (x - 40, 1090)], C("9a968a"), 3)
    c.rectangle(0, 1090, w, 30); fill(c, C("8a8478")); c.rectangle(0, 1120, w, h - 1120); fill(c, C("4a4a52"))   # kerb + road
    for x in range(40, w, 260): c.rectangle(x, 1230, 140, 14); fill(c, C("e8e0b0"))
    for x, col in ((420, "e8c84a"), (1900, "c84a3a")):                          # mailbox, hydrant
        c.rectangle(x, 860, 14, 110); fill(c, C("5a5a60")); c.new_path(); rrect(c, x - 30, 820, 74, 50, 18); fill(c, C(col))
    c.new_path(); rrect(c, 1300, 900, 44, 80, 12); fill(c, C("c83a3a")); c.rectangle(1290, 925, 64, 14); fill(c, C("a82a2a"))      # hydrant
    for bx in (760, 2120):                                                       # bushes
        for dx, r_ in ((-60, 60), (0, 80), (70, 62)): c.new_path(); c.arc(bx + dx, 830 - r_ * .5, r_, 0, 7); fill(c, C("4a7a44"))


# ------------------------------------------------------------------ SCHOOL GATE (exterior)
def school_gate(c, w, h):
    g = cairo.LinearGradient(0, 0, 0, 700); g.add_color_stop_rgb(0, *C("a8c8dc")); g.add_color_stop_rgb(1, *C("f0e4c8")); c.rectangle(0, 0, w, 900); c.set_source(g); c.fill()
    c.rectangle(250, 260, 1900, 560); fill(c, C("b85a48"))                       # brick school
    for y in range(260, 820, 22):
        for x in range(250 + (11 if (y // 22) % 2 else 0), 2150, 44): c.rectangle(x, y, 42, 20); c.set_source_rgba(0, 0, 0, .06 if (x + y) % 3 else .12); c.fill()
    c.rectangle(230, 230, 1940, 40); fill(c, C("e8e0d0"))
    c.rectangle(950, 120, 500, 140); fill(c, C("e8e0d0")); font(c, 54); text(c, "MAPLE HIGH", 1050, 210, C("3a4a6a"))
    _clock(c, 1200, 70 + 120, 0, (8, 0)) if False else None
    for x in range(330, 2100, 240):
        if 1080 < x < 1320: continue
        for y in (330, 560): c.rectangle(x, y, 140, 160); fill(c, C("c8dce8")); line(c, [(x + 70, y), (x + 70, y + 160)], C("f4f4f4"), 6); c.rectangle(x - 8, y + 160, 156, 10); fill(c, C("e8e0d0"))
    c.rectangle(1100, 500, 200, 320); fill(c, C("3a5a8a")); line(c, [(1200, 500), (1200, 820)], C("2a3a5a"), 6)
    c.rectangle(0, 820, w, h); fill(c, C("9a9a90"))
    for x in range(0, w, 150): line(c, [(x, 820), (x - 60, h)], C("8a8a80"), 3)
    for x in range(0, w, 70):                                                    # iron fence + gate posts
        if 1020 < x < 1380: continue
        line(c, [(x, 700), (x, 900)], C("2a2e36"), 9); c.new_path(); c.move_to(x - 10, 700); c.line_to(x, 676); c.line_to(x + 10, 700); fill(c, C("2a2e36"))
    for y in (720, 880): line(c, [(0, y), (1020, y)], C("2a2e36"), 8); line(c, [(1380, y), (w, y)], C("2a2e36"), 8)
    for px in (1000, 1380): c.rectangle(px - 20, 620, 60, 300); fill(c, C("a85040")); c.rectangle(px - 28, 600, 76, 30); fill(c, C("e8e0d0"))
    for tx in (120, 2280): c.new_path(); c.arc(tx, 420, 170, 0, 7); fill(c, C("5a8a4a")); c.rectangle(tx - 20, 520, 40, 300); fill(c, C("6a4a2a"))
    c.rectangle(1480, 780, 200, 70); fill(c, C("f0c040")); font(c, 26); text(c, "BUS STOP", 1515, 825, C("3a3a40"))


# ------------------------------------------------------------------ CLASSROOM
def classroom(c, w, h):
    c.rectangle(0, 0, w, FLOOR); fill(c, C("6a7a5a"))
    c.rectangle(0, 700, w, FLOOR - 700); fill(c, C("5a6a4c"))
    c.rectangle(560, 170, 1280, 520); fill(c, C("8a7a6a")); c.rectangle(580, 190, 1240, 480); fill(c, C("f4f4f0"))       # whiteboard
    line(c, [(620, 640), (1780, 640)], (.85, .4, .4, .6), 5)
    c.rectangle(600, 690, 1200, 16); fill(c, C("b8b0a0"))
    for k, col in enumerate(("2a2a30", "3a6ad0", "d83a3a", "3aa85a")): c.new_path(); rrect(c, 700 + k * 90, 676, 60, 14, 6); fill(c, C(col))
    for k, (x, col) in enumerate(((120, "e86a4a"), (300, "f0c040"), (1950, "4a9ae0"), (2140, "a06ad0"))):
        c.rectangle(x, 230 + (k % 2) * 40, 130, 170); fill(c, C(col)); c.rectangle(x + 15, 250 + (k % 2) * 40, 100, 60); fill(c, C("f8f4ea"))
    c.rectangle(80, 520, 420, 26); fill(c, C("e8e0d0"))                       # alphabet strip / shelf with books
    for k in range(12): c.rectangle(100 + k * 32, 440, 26, 80 - (k % 3) * 12); fill(c, C(["c84a3a", "e8c04a", "4a8ac8", "6ab07a"][k % 4]))
    c.new_path(); c.arc(2050, 560, 70, 0, 7); fill(c, C("4a8ac8")); c.new_path(); c.arc(2050, 560, 70, 0, 7); c.set_source_rgb(*C("6ab07a")); c.set_line_width(6); c.stroke()  # globe
    c.rectangle(2045, 630, 10, 90); fill(c, C("5a4a3a"))
    _clock(c, 1200, 110, 44, (10, 15))
    _wood_floor(c, w, h, FLOOR, C("9a7a52"))


# ------------------------------------------------------------------ CAFETERIA
def cafeteria(c, w, h):
    c.rectangle(0, 0, w, FLOOR); fill(c, C("d8c8a8"))
    c.rectangle(0, 560, w, FLOOR - 560); fill(c, C("c8b898"))
    for x in range(60, w, 500): _window(c, x, 160, 360, 300, houses=False, sill=False)
    c.rectangle(0, 740, w, 34); fill(c, C("a8a090"))                           # serving counter with trays
    c.rectangle(0, 774, w, FLOOR - 774); fill(c, C("b8b4ac"))
    for x in range(40, w, 170):
        c.new_path(); rrect(c, x, 712, 130, 28, 6); fill(c, C("d8dce0"))
        c.new_path(); c.arc(x + 40, 712, 22, math.pi, 0); fill(c, C(["e8a040", "6aa05a", "e86a5a", "f0d870"][(x // 170) % 4]))
    for k, t in enumerate(("PIZZA", "SALAD", "DESSERT")):
        c.rectangle(300 + k * 700, 520, 260, 70); fill(c, C("3a4a5a")); font(c, 36); text(c, t, 330 + k * 700, 570, C("f0e0a0"))
    _wood_floor(c, w, h, FLOOR, C("9a8a6a"))


# ------------------------------------------------------------------ AUDITORIUM STAGE (talent show)
def stage(c, w, h):
    c.rectangle(0, 0, w, h); fill(c, C("2a2030"))
    for sd in (0, 1):                                                          # red curtains
        x0 = 0 if sd == 0 else w - 520
        c.rectangle(x0, 0, 520, 1000); fill(c, C("8a2a34"))
        for k in range(9): line(c, [(x0 + 30 + k * 58, 0), (x0 + 30 + k * 58, 1000)], (*C("6a1a24"), 1), 18)
    c.rectangle(0, 0, w, 130); fill(c, C("7a2230"))
    for k in range(12): c.new_path(); c.arc(100 + k * 200, 130, 100, 0, math.pi); fill(c, C("7a2230"))
    c.rectangle(520, 130, w - 1040, 870); fill(c, C("3a2e3a"))
    c.rectangle(700, 210, 1000, 160); fill(c, C("f0d070")); font(c, 90); text(c, "TALENT SHOW", 860, 325, C("6a2a2a"))
    for k in range(14): c.new_path(); c.arc(720 + k * 70, 210, 10, 0, 7); fill(c, C("fff0b0"))
    c.rectangle(0, 1000, w, 90); fill(c, C("8a6040")); c.rectangle(0, 1000, w, 10); fill(c, C("b08050"))    # stage floor front edge
    c.rectangle(0, 1090, w, h - 1090); fill(c, C("1a1418"))
    line(c, [(1200, 980), (1200, 700)], C("2a2a30"), 8); c.new_path(); c.arc(1200, 690, 18, 0, 7); fill(c, C("3a3a40"))    # mic stand
    for k in range(5): c.new_path(); c.arc(300 + k * 450, 1000, 14, math.pi, 0); fill(c, C("ffd080"))                    # footlights


# ------------------------------------------------------------------ FOOTBALL FIELD + parking lot
def field(c, w, h):
    g = cairo.LinearGradient(0, 0, 0, 600); g.add_color_stop_rgb(0, *C("8ab8d8")); g.add_color_stop_rgb(1, *C("e8e0c8")); c.rectangle(0, 0, w, 700); c.set_source(g); c.fill()
    for k in range(10): c.new_path(); c.arc(100 + k * 260, 640, 130, 0, 7); fill(c, C("5a7a4a"))
    c.rectangle(0, 640, w, h); fill(c, C("5a9a4a"))
    for k in range(0, w, 160): c.rectangle(k, 640, 80, h); fill(c, C("62a252"))
    line(c, [(0, 900), (w, 900)], C("f4f4f4"), 6)
    c.rectangle(1850, 560, 10, 340); fill(c, C("f4f4f4")); c.rectangle(2250, 560, 10, 340); fill(c, C("f4f4f4")); c.rectangle(1850, 560, 410, 10); fill(c, C("f4f4f4"))
    for x in range(1860, 2250, 24): line(c, [(x, 570), (x + 30, 900)], (1, 1, 1, .35), 2)
    for y in range(580, 900, 24): line(c, [(1860, y), (2250, y)], (1, 1, 1, .3), 2)
    c.rectangle(0, 680, 700, 300); fill(c, C("6a6a70"))                                                  # parking lot
    for x in range(40, 700, 160): line(c, [(x, 700), (x, 960)], C("f4f0d0"), 5)
    for k, col in enumerate(("c84a3a", "3a6ab0", "e8e0d0")):
        x = 60 + k * 200; c.new_path(); rrect(c, x, 780, 140, 70, 18); fill(c, C(col)); c.new_path(); rrect(c, x + 22, 745, 96, 50, 14); fill(c, mix(C(col), (1, 1, 1), .3))
        for wx in (x + 25, x + 115): c.new_path(); c.arc(wx, 852, 18, 0, 7); fill(c, C("2a2a30"))


def bathroom(c, w, h):
    c.rectangle(0, 0, w, FLOOR); fill(c, C("8ab0b4"))
    for y in range(500, FLOOR, 50):
        for x in range(0, w, 50): c.rectangle(x + 1, y + 1, 48, 48); fill(c, C("e4ece8") if (x // 50 + y // 50) % 7 else C("b8d0d0"))
    c.rectangle(0, 490, w, 12); fill(c, C("5a8088"))
    c.new_path(); rrect(c, 950, 180, 500, 380, 20); fill(c, C("c8d8dc")); c.new_path(); rrect(c, 965, 195, 470, 350, 14); fill(c, C("dceaf0"))   # mirror
    line(c, [(1000, 230), (1080, 300)], (1, 1, 1, .7), 10); line(c, [(1010, 290), (1040, 320)], (1, 1, 1, .6), 8)
    c.new_path(); rrect(c, 980, 700, 440, 70, 30); fill(c, C("f4f6f8")); c.rectangle(1050, 770, 300, 310); fill(c, C("c8a878"))     # sink + cabinet
    line(c, [(1200, 700), (1200, 650), (1240, 650)], C("b8bcc4"), 12)
    for k, col in enumerate(("6ac0e8", "e86a8a", "f0d050")): c.new_path(); rrect(c, 1300 + k * 34, 640 + k * 4, 26, 60 - k * 4, 8); fill(c, C(col))
    c.new_path(); rrect(c, 1010, 650, 40, 50, 6); fill(c, C("6ac0a0"))     # toothbrush cup
    _window(c, 1700, 230, 300, 260, houses=False, frame="f4f4f4")
    c.rectangle(250, 560, 500, 520); fill(c, C("f4f6f8")); c.rectangle(270, 520, 20, 520); fill(c, C("c8ccd4"))   # shower curtain
    for k in range(8): line(c, [(290 + k * 60, 560), (290 + k * 60, 1080)], C("d8e4ea"), 10)
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("c8d4d4"))
    for x in range(0, w, 90): line(c, [(x, FLOOR), (x - 50, h)], C("b0bcbc"), 3)


SETS.update({"bathroom": bathroom, "bedroom": bedroom, "bedroom_night": bedroom_night, "street": street, "school_gate": school_gate, "classroom": classroom,
             "cafeteria": cafeteria, "stage": stage, "field": field})
