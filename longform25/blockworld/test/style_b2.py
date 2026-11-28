import sys; sys.path.insert(0, "/home/rasul/Desktop/Animations/longform25/blockworld")
from bw2 import *
OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/blockworld/test_sekiller/"
B = 72
def day(path):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); rng = random.Random(11)
    sky(c, "6ec2f7", "dff3ff"); c.arc(1340, 150, 70, 0, 7); c.set_source_rgb(*C("ffe066")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for x, y, s in ((140, 170, 60), (620, 110, 46), (1080, 200, 66)): cloud(c, x, y, s)
    far_layer(c, 560, 230, 140, C("a9bfdc"), 1); far_layer(c, 640, 130, 110, C("88c77c"), 2)
    hm = [3, 3, 2, 2, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 3, 3, 3, 3]
    base = 880; x0 = -20
    tree(c, x0 + 2 * B, base - 2 * B, B, random.Random(3), 4, "apple"); tree(c, x0 + 22 * B, base - 2 * B, B, random.Random(8), 5)
    terrain(c, x0, B, hm, base, rng)
    person(c, 760, base, 92, "f0862a", "3a4a7a", "f6dcc0", "5a3420", face="det", arm=(-35, 25), leg=(-14, 16), style="m", held=sword("wood"))
    person(c, 1010, base, 86, "8f5ad0", "4a3a6a", "e8b88a", "1c1410", face="happy", arm=(-150, 20), leg=(10, -10), style="braids", facing=-1)
    person(c, 1230, base, 92, "2fa36a", "2a3a5a", "8f5c3c", "1c1410", face="laugh", arm=(25, 35), leg=(16, -14), style="cap", facing=-1)
    label(c, W / 2, 110, "DAY 1", 62); sf.write_to_png(path)
def night(path):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); rng = random.Random(12)
    sky(c, "0d1236", "2a3168"); r = random.Random(2); [rect(c, r.random() * W, r.random() * 560, 4, 4, (1, 1, .9), .4 + .6 * r.random()) for _ in range(170)]
    c.rectangle(1450, 110, 110, 110); c.set_source_rgb(*C("f4f0d8")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    far_layer(c, 560, 230, 140, C("2b3560"), 1); far_layer(c, 640, 130, 110, C("1f3c36"), 2)
    hm = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2]
    base = 880; x0 = -20
    tree(c, x0 + 1 * B, base - B, B, random.Random(3), 4)
    terrain(c, x0, B, hm, base, rng); c.rectangle(0, 0, W, H); c.set_source_rgba(.05, .07, .2, .42); c.fill()
    # zombie-like? no: our own monsters — "Gloomies" (one-eyed purple blocks) and a horned "Brute"
    for gx, s, hop in ((250, 90, 0), (420, 70, 26), (580, 96, 6)):
        y0 = base - hop; body = (gx, y0 - s, s, s); mass(c, [body], C("5a2e8a"), 5); c.arc(gx + s * .5, y0 - s * .55, s * .2, 0, 7); c.set_source_rgb(.75, 1, .4); c.fill()
        g = cairo.RadialGradient(gx + s * .5, y0 - s * .55, 0, gx + s * .5, y0 - s * .55, s); g.add_color_stop_rgba(0, .7, 1, .4, .4); g.add_color_stop_rgba(1, .7, 1, .4, 0); c.set_source(g); c.arc(gx + s * .5, y0 - s * .55, s, 0, 7); c.fill()
    # their first shelter (planks) with torches
    hx = x0 + 19 * B; hb = base - B
    mass(c, [(hx + i * B, hb - (j + 1) * B, B, B) for i in range(5) for j in range(3) if not (i == 2 and j < 2)], C("b07a44"), 6)
    [stroke(c, [(hx + i * B + 4, hb - (j + 1) * B + B / 2), (hx + (i + 1) * B - 4, hb - (j + 1) * B + B / 2)], 2, mul(C("b07a44"), .7), closed=False) for i in range(5) for j in range(3)]
    rect(c, hx + 2 * B, hb - 2 * B, B, 2 * B, C("ffcc66")); mass(c, [(hx + i * B, hb - 4 * B, B, B * .6) for i in range(-1, 6)], C("7a5232"), 6)
    for tx_ in (hx - 30, hx + 5 * B + 30):
        rect(c, tx_ - 6, hb - 60, 12, 60, C("8a5a32")); rect(c, tx_ - 9, hb - 76, 18, 18, C("ffd24a"))
        g = cairo.RadialGradient(tx_, hb - 70, 0, tx_, hb - 70, 240); g.add_color_stop_rgba(0, 1, .8, .4, .5); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.arc(tx_, hb - 70, 240, 0, 7); c.fill()
    person(c, 900, base, 86, "2fa36a", "2a3a5a", "8f5c3c", "1c1410", face="shock", arm=(-50, 50), leg=(-34, 30), style="cap")
    person(c, 1060, base, 82, "8f5ad0", "4a3a6a", "e8b88a", "1c1410", face="shock", arm=(-45, 45), leg=(30, -32), style="braids")
    person(c, 1250, base - B, 90, "f0862a", "3a4a7a", "f6dcc0", "5a3420", face="det", arm=(-95, 35), leg=(-26, 30), style="m", facing=-1, held=sword("stone"))
    label(c, W / 2, 110, "NIGHT 1", 62, "9fd8ff"); sf.write_to_png(path)
day(OUT + "B2_day.png"); night(OUT + "B2_night.png"); print("ok")
