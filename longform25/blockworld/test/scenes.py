import sys; sys.path.insert(0, "/home/rasul/Desktop/Animations/longform25/blockworld")
from bw import *
B = 64
HM = [0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
def gy(x): return 760 - HM[int(x // B)] * B
def terrain(c, rng, dark=1.0, gy0=760):
    hm = [0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
    cols = []
    for i, h in enumerate(hm):
        x = i * B; top = gy0 - h * B; cols.append(top)
        for k, yy in enumerate(range(top, H + B, B)):
            kind = "grass" if k == 0 else ("dirt" if k < 3 else ("ore" if rng.random() < .08 else "stone"))
            if 8 <= i <= 10 and k == 0 and h == 0: kind = "water"
            block(c, x, yy, B, kind, rng, top=(k == 0), dark=dark)
    return cols
def day1(path):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); rng = random.Random(3)
    sky(c, "5fb4f5", "cfeaff")
    rect(c, 1560, 120, 120, 120, C("fff2a0")); rect(c, 1540, 100, 160, 160, C("fff2a0"), a=.25)
    for x, y, s in ((120, 150, 34), (520, 90, 28), (980, 170, 40), (1300, 80, 26)): cloud(c, x, y, s)
    stepped(c, 640, [180, 260, 320, 260, 200, 260, 380, 440, 380, 300, 240, 200, 260, 320, 260, 200], 128, C("9fb6d6"))
    stepped(c, 700, [80, 140, 140, 200, 140, 80, 120, 180, 220, 180, 120, 80, 140, 160, 120, 100, 80], 120, C("7cc07a"))
    rngT = random.Random(9)
    for tx in (2, 22, 28): tree(c, tx * B, 760 - (1 if tx > 25 else 0) * B, B * .85, rngT, 4, dark=.9)
    cols = terrain(c, rng)
    for x in (300, 820, 1700): [rect(c, x + k * 22, 760 - 26, 10, 26, C("57c785")) for k in range(3)]; rect(c, x + 10, 760 - 40, 14, 14, C("e8392e"), 2)
    tree(c, 17 * B, cols[17], B, random.Random(5), 5)
    # Max waking up: sitting in the grass, confused; Lily + Jay come running/waving
    person(c, 760, gy(760) + 74 * 1.0, 74, "f0862a", "3a4a7a", "f3d6b8", "4a2e1c", face="shock", arm=(-30, 150), leg=(-80, -88), facing=1)
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(80); c.set_source_rgb(1, 1, 1); c.move_to(840, 580); c.show_text("?"); c.set_source_rgb(*INK); c.set_line_width(3); c.move_to(840, 580); c.text_path("?"); c.stroke()
    person(c, 1150, gy(1150), 70, "e86a9a", "8a3a6a", "e8b88a", "2a1c14", face="happy", arm=(-150, 20), leg=(-12, 14), girl=True, facing=-1)
    person(c, 1360, gy(1360), 72, "57c785", "2a3a5a", "8f5c3c", "1c1410", face="happy", arm=(30, 40), leg=(18, -20), facing=-1)
    rect(c, 40, 40, 360, 30, C("20242c"), 3); rect(c, 44, 44, 352, 22, C("e8392e")); label(c, W / 2, 110, "DAY 1", 62)
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(24); c.set_source_rgb(1, 1, 1); c.move_to(50, 98); c.show_text("MAX  ·  LV 1")
    sf.write_to_png(path)
def night1(path):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); rng = random.Random(4)
    sky(c, "0c1030", "2a2f60")
    r2 = random.Random(1); [rect(c, r2.random() * W, r2.random() * 520, 4, 4, (1, 1, .9), a=.5 + .5 * r2.random()) for _ in range(160)]
    rect(c, 300, 110, 110, 110, C("f4f0d8")); rect(c, 330, 140, 22, 22, C("d8d4c0")); rect(c, 368, 178, 16, 16, C("d8d4c0"))
    stepped(c, 640, [180, 260, 320, 260, 200, 260, 380, 440, 380, 300, 240, 200, 260, 320, 260, 200], 128, C("2a3458"))
    stepped(c, 700, [80, 140, 140, 200, 140, 80, 120, 180, 220, 180, 120, 80, 140, 160, 120, 100, 80], 120, C("1e3a32"))
    rngT = random.Random(9)
    for tx in (2, 22): tree(c, tx * B, 760, B * .85, rngT, 4, dark=.45)
    cols = terrain(c, rng, dark=.5)
    # small plank hut with a lit doorway (right)
    hx0 = 24 * B; base = cols[24]
    for i in range(5):
        for j in range(4):
            if i == 2 and j < 2: continue
            block(c, hx0 + i * B, base - (j + 1) * B, B, "plank", random.Random(i * 7 + j), dark=.62)
    rect(c, hx0 + 2 * B, base - 2 * B, B, 2 * B, C("ffcc66"), a=.9)
    for i in range(-1, 6): block(c, hx0 + i * B, base - 5 * B, B, "wood", random.Random(i), top=True, dark=.55)
    torch(c, hx0 - 30, base, 60); torch(c, hx0 + 5 * B + 30, base, 60)
    # our monsters: "gloomers" (purple cubes, one glowing eye) + a horned block brute
    def gloomer(x, y, s, hop):
        y -= hop; poly(c, [(x, y - s), (x + s * .22, y - s * 1.22), (x + s * 1.22, y - s * 1.22), (x + s, y - s)], mul(C("6a3aa0"), 1.2), 3)
        rect(c, x, y - s, s, s, C("5a2e8a"), 3); c.arc(x + s * .5, y - s * .55, s * .18, 0, 7); c.set_source_rgb(.7, 1, .4); c.fill()
        g = cairo.RadialGradient(x + s * .5, y - s * .55, 0, x + s * .5, y - s * .55, s * .9); g.add_color_stop_rgba(0, .7, 1, .4, .45); g.add_color_stop_rgba(1, .7, 1, .4, 0); c.set_source(g); c.arc(x + s * .5, y - s * .55, s * .9, 0, 7); c.fill()
    for x, s, hop in ((80, 80, 0), (240, 64, 30), (420, 90, 10), (580, 56, 40)): gloomer(x, 760 - (1 if x > 830 else 0) * B, s, hop)
    bx = 150; by = 760; rect(c, bx, by - 300, 150, 200, C("3a2a3a"), 3); rect(c, bx + 10, by - 100, 50, 100, C("2a1c2a"), 3); rect(c, bx + 90, by - 100, 50, 100, C("2a1c2a"), 3)
    rect(c, bx + 15, by - 400, 120, 110, C("4a3a4a"), 3); poly(c, [(bx + 15, by - 400), (bx - 25, by - 460), (bx + 40, by - 400)], C("d8d0c0"), 3); poly(c, [(bx + 135, by - 400), (bx + 175, by - 460), (bx + 110, by - 400)], C("d8d0c0"), 3)
    for ex in (bx + 45, bx + 95): rect(c, ex, by - 360, 18, 14, C("ff3030"))
    # Max (torch), Lily, Jay running to the hut
    def held_torch(cc, x0, y0): rect(cc, -6, y0 - 10, 12, 70, C("8a5a32"), 2); rect(cc, -9, y0 + 54, 18, 16, C("ffd24a"), 2)
    person(c, 1060, gy(1060), 70, "e86a9a", "8a3a6a", "e8b88a", "2a1c14", face="shock", arm=(-40, 50), leg=(-35, 30), girl=True)
    person(c, 900, gy(900), 72, "57c785", "2a3a5a", "8f5c3c", "1c1410", face="shock", arm=(-45, 45), leg=(32, -30))
    person(c, 1230, gy(1230), 74, "f0862a", "3a4a7a", "f3d6b8", "4a2e1c", face="det", arm=(-120, 40), leg=(-30, 35), held=held_torch)
    g = cairo.RadialGradient(1300, 520, 0, 1300, 520, 260); g.add_color_stop_rgba(0, 1, .8, .4, .35); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.arc(1300, 520, 260, 0, 7); c.fill()
    label(c, W / 2, 110, "NIGHT 1", 62, col=(.6, .85, 1))
    sf.write_to_png(path)
day1("/home/rasul/Desktop/Animations/longform25/blockworld/test/day1.png"); night1("/home/rasul/Desktop/Animations/longform25/blockworld/test/night1.png"); print("ok")
