"""The Park house and Maple Street, in 2400 × 1350 world coordinates.

FLOOR is the back-wall seam. Blocking marks below are actual shoe/seat
positions. For fridge fades use kitchen_base or kitchen_night_base as the set and fridge_art as a
world-space effect. For an animated timer bake maple_street_night_blank and
draw countdown_screen as an effect. This keeps changing art out of bake's cache.
"""
import math
import random
import sys
from pathlib import Path

import cairo
from rlib import C, ell, fill, font, line, mix, rrect, text, tw
from sets import FLOOR, SETS, _clock, _wood_floor

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ifn"))
import ifnlib as I

INK = "483d42"
CREAM = "fff2d6"
HONEY = "d99b59"
CORAL = "d77864"
GOLD = "e4b75b"
TEAL = "487c72"
KITCHEN_SEAT = (1540, 1230, 510)
VAN_ROOF_Y = 876
STAGE_Y = 1140


def finish(c, color, border=None, width=3):
    c.set_source_rgb(*C(color))
    c.fill_preserve()
    c.set_source_rgb(*C(border) if border else mix(C(color), C(INK), .38))
    c.set_line_width(width)
    c.stroke()


def box(c, x, y, w, h, color, radius=8, border=None):
    c.new_path()
    rrect(c, x, y, w, h, radius)
    finish(c, color, border)


def oval(c, x, y, rx, ry, color, border=None):
    c.new_path()
    ell(c, x, y, rx, ry)
    finish(c, color, border)


def poly(c, points, color, border=None):
    c.new_path()
    c.move_to(*points[0])
    for point in points[1:]:
        c.line_to(*point)
    c.close_path()
    finish(c, color, border)


def gradient(c, x, y, w, h, top, bottom):
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgb(0, *C(top))
    g.add_color_stop_rgb(1, *C(bottom))
    c.rectangle(x, y, w, h)
    c.set_source(g)
    c.fill()


def label(c, title, x, y, size, color=INK):
    font(c, size)
    text(c, title, x - tw(c, title) / 2, y, C(color))


def halo(c, x, y, radius, color, strength):
    g = cairo.RadialGradient(x, y, 0, x, y, radius)
    g.add_color_stop_rgba(0, *C(color), strength)
    g.add_color_stop_rgba(1, *C(color), 0)
    c.set_source(g)
    c.arc(x, y, radius, 0, math.tau)
    c.fill()


def room(c, w, h, top, bottom, wood):
    gradient(c, 0, 0, w, FLOOR, top, bottom)
    _wood_floor(c, w, h, FLOOR, C(wood), plank=115)
    box(c, -8, FLOOR - 42, w + 16, 42, CREAM, 1)
    box(c, -8, 76, w + 16, 17, bottom, 1)


def maple(c, x, y, s, night=False, seed=0):
    rng = random.Random(seed)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    trunk = "554047" if night else "9e6044"
    poly(c, [(-38, 0), (-18, -402), (-95, -512), (-67, -526),
             (1, -446), (78, -548), (105, -526), (25, -389), (40, 0)], trunk)
    palette = ("733d47", "9c4d45", "b36348", "82424b") if night else (
        "db5c4d", "f28a50", "eb7043", "f6af55")
    for dx, dy, r in [(-125, -400, 93), (112, -410, 100), (-199, -487, 113),
                      (185, -505, 112), (-126, -583, 130), (78, -614, 136),
                      (151, -574, 115), (5, -527, 153), (-48, -454, 116)]:
        oval(c, dx, dy, r, r * .79, rng.choice(palette))
    for _ in range(22):
        dx, dy = rng.uniform(-194, 196), rng.uniform(-598, -448)
        poly(c, [(dx, dy-9), (dx+3, dy-3), (dx+9, dy-5), (dx+6, dy+1),
                 (dx+8, dy+3), (dx+1, dy+5), (dx, dy+10), (dx-1, dy+5),
                 (dx-8, dy+3), (dx-6, dy+1), (dx-9, dy-5), (dx-3, dy-3)],
             rng.choice(palette))
    c.restore()


def sash(c, x, y, w, h, night=False):
    box(c, x - 17, y - 17, w + 34, h + 34, CREAM)
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    colors = ("253052", "65516d") if night else ("9cd5e6", "ffdfaa")
    gradient(c, x, y, w, h, *colors)
    poly(c, [(x, y+h), (x, y+h*.72), (x+w, y+h*.65), (x+w, y+h)],
         "58506a" if night else "a3ad72")
    for dx, s in ((.17, .29), (.63, .34), (.93, .22)):
        maple(c, x + w*dx, y+h*.91, s*h/250, night, int(dx*100))
    box(c, x, y+h*.85, w, h*.075, "716875" if night else "e3be9d", 1)
    c.restore()
    box(c, x+w*.5-6, y, 12, h, CREAM, 2)
    box(c, x, y+h*.43, w, 12, CREAM, 2)
    box(c, x-35, y+h+12, w+70, 22, CREAM, 4)


def planter(c, x, y, s=1):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for dx, dy in ((-47, -119), (-29, -151), (6, -171), (33, -138), (48, -106)):
        line(c, [(0, -53), (dx, dy)], C(TEAL), 4)
        oval(c, dx, dy, 19, 10, "79a377")
    poly(c, [(-41, -65), (41, -65), (30, 0), (-30, 0)], CORAL)
    box(c, -47, -72, 94, 15, "eb957e", 3)
    c.restore()


def lamp(c, x, y, night=False):
    line(c, [(x, 0), (x, y)], C(INK), 5)
    oval(c, x, y+47, 29, 19, "fff1bd")
    poly(c, [(x-34, y), (x+34, y), (x+66, y+46), (x-66, y+46)], CORAL)
    if night:
        halo(c, x, y+50, 150, "ffd17e", .26)


def drawing(c, x, y, scale=1, fourth_alpha=1, fourth_head=23, magnet=True):
    """Mia's crayon page. x, y is its upper-left corner."""
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    box(c, 0, 0, 228, 168, "fff6dc", 3)
    label(c, "MY FAMILY", 114, 33, 23, "a44953")
    for idx, (px, py, radius, shirt, head) in enumerate((
        (30, 75, 13, "cc625c", "e7b38b"), (80, 71, 14, "6c8651", "c1906f"),
        (125, 93, 11, "996fa5", "e7b38b"), (183, 77, fourth_head, "3987cf", "e7b38b"),
    )):
        c.push_group()
        oval(c, px, py, radius, radius, head, "795553")
        for eye in (-4, 4):
            oval(c, px+eye, py-2, 1.3, 1.5, INK)
        line(c, [(px-4, py+5), (px, py+7), (px+4, py+5)], C(INK), 1.5)
        poly(c, [(px-10, py+radius), (px+10, py+radius), (px+12, py+radius+23),
                 (px-12, py+radius+23)], shirt)
        for sign in (-1, 1):
            line(c, [(px+10*sign, py+radius+5), (px+18*sign, py+radius+17)], C(shirt), 3)
            line(c, [(px+5*sign, py+radius+22), (px+10*sign, py+radius+40)], C("555169"), 3)
        c.pop_group_to_source()
        c.paint_with_alpha(max(0, min(1, fourth_alpha)) if idx == 3 else 1)
    if magnet:
        box(c, 100, -8, 30, 13, GOLD, 4)
    c.restore()


def school_photo(c, x, y, scale=1, alpha=1, portrait=None):
    if alpha <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    c.push_group()
    box(c, 0, 0, 101, 123, CREAM, 3)
    c.save()
    c.rectangle(8, 9, 85, 88)
    c.clip()
    gradient(c, 8, 9, 85, 88, "c4d6d1", "829e9c")
    if portrait is None:
        I.draw_char(c, I.Ch("Leo", "2f7de1", hair_col="553325"), 50, 187, 172)
    else:
        portrait(c, 50, 187, 172)
    c.restore()
    label(c, "LEO", 50, 115, 15)
    oval(c, 51, 0, 9, 9, CORAL)
    c.pop_group_to_source()
    c.paint_with_alpha(min(1, alpha))
    c.restore()


def fridge_art(c, fourth_alpha=1, photo_alpha=1, portrait=None):
    drawing(c, 255, 671, .94, fourth_alpha)
    school_photo(c, 298, 502, 1, photo_alpha, portrait)


def chair(c, x, feet, height, color=HONEY):
    seat = feet - .233*height
    half = height*.18
    box(c, x-half, seat-height*.42, 2*half, height*.43, color, 19)
    for dx in (-half*.65, 0, half*.65):
        box(c, x+dx-5, seat-height*.34, 10, height*.29, "f7cb89", 4)
    for dx in (-half+10, half-26):
        box(c, x+dx, seat, 16, feet-seat, "aa6e48", 3)
    box(c, x-half-8, seat-3, 2*half+16, 21, color, 7)


def kitchen_base(c, w, h, night=False):
    room(c, w, h, *("718f8d", "456e68", "986e56") if night else
         ("d6eee4", "9ccabe", "dca86e"))
    sash(c, 1090, 290, 540, 407, night)
    for yy in range(731, 865, 33):
        for xx in range(538, 2250, 64):
            box(c, xx, yy, 61, 30, "a9bfb1" if night else "e0ecda", 3)
    for x in (555, 771, 1753, 1969):
        box(c, x, 338, 202, 300, "d3a471" if night else "edbd81", 14)
        box(c, x+16, 354, 170, 267, "e4b87e" if night else "f6d298", 12)
        box(c, x+153, 530, 12, 55, TEAL, 5)
    for x in range(542, 2220, 210):
        box(c, x, 871, 206, 208, "bc875b" if night else HONEY, 5)
        box(c, x+13, 921, 181, 141, "d5a578" if night else "ecbb7f", 6)
        box(c, x+74, 895, 60, 9, TEAL, 4)
    box(c, 521, 855, 1709, 39, "d7c3aa" if night else CREAM, 9)
    oval(c, 1334, 857, 145, 20, "809995")
    oval(c, 1334, 853, 127, 13, "566e6d")
    c.new_path()
    c.move_to(1350, 851)
    c.line_to(1350, 785)
    c.curve_to(1350, 748, 1301, 748, 1301, 790)
    c.set_line_width(13)
    c.set_source_rgb(*C(TEAL))
    c.stroke()
    box(c, 678, 790, 145, 67, CORAL, 16)
    box(c, 695, 788, 77, 9, INK, 3)
    planter(c, 1693, 855, .61)
    for x, yy, color in ((1892, 798, GOLD), (1964, 778, TEAL), (2034, 811, CORAL)):
        box(c, x, yy, 55, 856-yy, color, 9)
        box(c, x-1, yy-8, 57, 13, CREAM, 4)
    _clock(c, 1274, 204, 43, (6, 28))
    box(c, 210, 277, 278, 106, "abccbc" if night else CREAM, 9)
    label(c, "PARK FAMILY", 349, 341, 31, TEAL)
    box(c, 2030, 686, 134, 42, HONEY, 5)
    for x in (2047, 2097, 2147):
        line(c, [(x, 702), (x, 743)], C(TEAL), 5)
        oval(c, x, 751, 11, 16, "a08874")
    box(c, 204, 462, 319, 617, "b8cbc3" if night else "e2e9dd", 25)
    box(c, 217, 479, 287, 567, "d1dbca" if night else "f2f3e8", 21)
    line(c, [(223, 644), (500, 644)], C(TEAL), 4)
    for yy in (551, 693):
        box(c, 476, yy, 13, 61, "7e9d90", 5)
    for px, py, color in ((250, 522, CORAL), (433, 543, TEAL), (240, 618, GOLD),
                          (447, 876, CORAL), (262, 909, TEAL)):
        oval(c, px, py, 12, 12, color)
    planter(c, 2270, 1120, 1.1)
    oval(c, 1240, 1200, 523, 109, "d4a261" if night else "eac883")
    for x in (925, 1210):
        chair(c, x, 1130, 495)
    for x in (910, 1386):
        box(c, x, 1002, 22, 171, "a87350", 5)
    for x in (954, 1455):
        box(c, x, 1045, 30, 168, "9d6645", 6)
    poly(c, [(891, 978), (1445, 978), (1516, 1040), (825, 1040)], "e9b678")
    box(c, 825, 1040, 691, 36, HONEY, 7)
    for x, y in ((962, 1002), (1128, 1002), (1360, 1018)):
        oval(c, x, y, 44, 12, CREAM)
        oval(c, x, y, 28, 7, "d1ded1")
    oval(c, 1232, 992, 41, 15, CORAL)
    for dx in (-18, 2, 19):
        oval(c, 1232+dx, 979, 11, 11, GOLD)
    chair(c, 808, 1227, 490)
    chair(c, *KITCHEN_SEAT, color=CORAL)
    for x in (1010, 1510):
        lamp(c, x, 269, night)
    if night:
        halo(c, 1200, 990, 590, "ffd39b", .13)


def kitchen_night_base(c, w, h):
    kitchen_base(c, w, h, True)


def park_kitchen(c, w, h):
    kitchen_base(c, w, h)
    fridge_art(c)


def park_kitchen_night(c, w, h):
    kitchen_night_base(c, w, h)
    fridge_art(c)


def family_frame(c, x, y, w, h, people):
    box(c, x, y, w, h, HONEY, 6)
    box(c, x+9, y+9, w-18, h-18, "e6dfbf", 3)
    for i, (shirt, skin) in enumerate(people):
        px = x+w*(i+1)/(len(people)+1)
        py = y+h*(.38+i%2*.09)
        oval(c, px, py+h*.22, h*.14, h*.18, shirt)
        oval(c, px, py, h*.10, h*.12, skin)


FAMILY = ((CORAL, "edb58b"), (TEAL, "b78361"), ("9a70ad", "eac09b"), ("408ccc", "edb58b"))


def tripod(c, x, y, height, camera=False):
    top = y-height
    for dx in (-74, 76, 14):
        line(c, [(x, top+72), (x+dx, y)], C("454654"), 11)
        box(c, x+dx-13, y-3, 26, 8, INK, 3)
    line(c, [(x, top), (x, y-45)], C("505260"), 13)
    if camera:
        box(c, x-62, top-77, 124, 80, "383d50", 12)
        box(c, x+53, top-62, 56, 45, "535a70", 5)
        box(c, x+100, top-69, 26, 60, "323647", 4)
        box(c, x-34, top-93, 57, 16, "616578", 6)
        oval(c, x+35, top-63, 7, 7, "ed665d")
    else:
        poly(c, [(x-74, top-95), (x+59, top-80), (x+65, top-12),
                 (x-81, top+2)], "41475b")
        box(c, x-62, top-75, 108, 54, "fff0bd", 5)
        halo(c, x, top-48, 140, "fff0bd", .19)


def living_night_window(c):
    x, y, w, h = 273, 280, 510, 410
    box(c, x-17, y-17, w+34, h+34, "a69a93")
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    gradient(c, x, y, w, h, "151e39", "3b3651")
    rng = random.Random(73)
    for px, py in ((389,557), (667,535)):
        box(c, px-3, py, 6, 112, "262334", 3)
        halo(c, px, py, 110, "ffad6c", .54)
        oval(c, px, py, 14, 5, "ffdc9f")
    for row in range(3):
        for col in range(26):
            px = x+9+col*20+rng.randrange(-4,5)
            py = y+h-57+row*12+rng.randrange(-4,5)
            tone = rng.choice(("534053","66505b","7e5e60"))
            oval(c, px, py+6, 7, 8, tone)
            oval(c, px, py, 4, 5, "211f32")
    c.restore()
    box(c, x+w*.5-6, y, 12, h, "93868a", 2)
    box(c, x, y+h*.43, w, 12, "93868a", 2)
    box(c, x-35, y+h+12, w+70, 22, "b09b8e", 4)


def park_living(c, w, h, *, night=False):
    room(c, w, h, *("424a65", "58536a", "8f6a60") if night else
         ("e1f0dc", "a6c9ad", "d5a06a"))
    if night:
        halo(c, 1220, 432, 725, "ffc18a", .34)
        living_night_window(c)
    else:
        sash(c, 273, 280, 510, 410)
    for x, y, fw, fh, people in ((963, 355, 200, 143, FAMILY),
                                (1193, 319, 125, 145, FAMILY[:2]),
                                (1350, 379, 137, 106, FAMILY[2:])):
        family_frame(c, x, y, fw, fh, people)
    # Stair stringer terminates at the back-wall floor seam.
    start, run, rise, steps = 1635, 76, 50, 11
    path = [(start, FLOOR)]
    for step in range(steps):
        px, py = start+step*run, FLOOR-step*rise
        path.extend([(px+run, py), (px+run, py-rise)])
    poly(c, path+[(w+60, FLOOR)], "c58e5e")
    for step in range(steps):
        px, py = start+step*run, FLOOR-step*rise
        box(c, px, py-9, run+8, 12, "f0c487", 3)
        line(c, [(px+16, py-10), (px+16, py-184)], C("966747"), 9)
    line(c, [(start, FLOOR-187), (w+35, FLOOR-187-(w+35-start)*rise/run)],
         C("885b43"), 18)
    # Piano and bench
    box(c, 1002, 680, 434, 400, "81594d", 14)
    box(c, 983, 679, 472, 32, "9e6c54", 5)
    box(c, 1024, 735, 390, 125, "996d56", 6)
    box(c, 1016, 856, 404, 52, CREAM, 4)
    for key in range(23):
        px = 1025+key*17
        line(c, [(px, 859), (px, 903)], C("b8a58a"), 1.6)
        if key % 7 in (0, 1, 3, 4, 5):
            box(c, px+9, 856, 9, 26, INK, 2)
    box(c, 1140, 795, 147, 57, "fff4d8", 3)
    for yy in (809, 818, 827, 836):
        line(c, [(1153, yy), (1272, yy)], C("8c7771"), 1.4)
    for x in (1111, 1303):
        box(c, x, 995, 18, 119, "845c4f", 4)
    box(c, 1080, 980, 271, 30, "b76c5b", 7)
    oval(c, 907, 1199, 622, 123, "db9276")
    oval(c, 907, 1199, 574, 101, "eeb99b")
    oval(c, 907, 1199, 500, 78, "e9a98b")
    # Sofa, throw, end table, TV and Biscuit's bed
    box(c, 227, 848, 667, 234, TEAL, 39)
    for x in (286, 795):
        box(c, x, 1073, 28, 53, "946248", 4)
    for x in (279, 560):
        box(c, x, 951, 288, 104, "79a890", 24)
    for x in (221, 840):
        box(c, x, 932, 76, 143, "65a187", 26)
    box(c, 321, 878, 114, 95, GOLD, 19)
    box(c, 694, 878, 111, 93, CORAL, 19)
    poly(c, [(465, 853), (549, 853), (577, 1043), (483, 1043)], "f4dfb0")
    for x in (118, 196):
        box(c, x, 995, 13, 113, HONEY)
    box(c, 94, 982, 142, 22, "e5b67c")
    planter(c, 162, 980, .55)
    box(c, 1865, 980, 349, 140, HONEY, 12)
    for x in (1887, 2060):
        box(c, x, 1000, 136, 74, "edbd83")
    box(c, 1923, 875, 255, 105, "414553", 9)
    box(c, 1934, 883, 231, 81, "5b6d70", 6)
    poly(c, [(1947, 953), (2059, 885), (2110, 885), (1999, 953)], "738685")
    oval(c, 1756, 1207, 125, 49, "c77b61")
    oval(c, 1756, 1195, 98, 28, "edbc88")
    oval(c, 1660, 1257, 35, 12, "ecb358")
    if night:
        halo(c, 1290, 1115, 525, "ffc18a", .24)
        for dx in (-129, -66, 0, 66, 129):
            halo(c, 1130+dx, 209, 100, "ffb369", .48)
    line(c, [(1130, 0), (1130, 239)], C("916444"), 7)
    for dx in (-129, -66, 0, 66, 129):
        line(c, [(1130, 207), (1130+dx, 254), (1130+dx, 210)], C("a7764d"), 7)
        oval(c, 1130+dx, 209, 20, 24, "fff0b8")


def park_living_night(c, w, h):
    park_living(c, w, h, night=True)


def stair_ladder(c):
    ladder_x, ladder_y = 1829, FLOOR-2*50-9
    for dx in (-25, 25):
        line(c, [(ladder_x+dx, ladder_y), (1986+dx, 466)], C("647182"), 12)
        box(c, ladder_x+dx-9, ladder_y-5, 18, 5, INK, 2)
    for i in range(10):
        f = i/10
        x, y = ladder_x+157*f, ladder_y-22-503*f
        line(c, [(x-25, y), (x+25, y)], C("8794a0"), 8)


def park_living_tv_clean(c, w, h, *, night=False):
    park_living(c, w, h, night=night)
    c.new_path()
    c.move_to(374, 1210)
    c.curve_to(528, 1327, 1500, 1224, 1477, 1264)
    c.curve_to(1440, 1320, 1042, 1315, 829, 1225)
    c.set_source_rgb(*C("464251"))
    c.set_line_width(7)
    c.stroke()
    tripod(c, 374, 1210, 465)
    tripod(c, 1477, 1264, 488)
    tripod(c, 829, 1225, 376, camera=True)
    box(c, 1905, 1166, 215, 103, "545568", 10)
    for x in (1926, 2084):
        box(c, x, 1169, 15, 91, "888593", 3)


def park_living_tv(c, w, h):
    park_living_tv_clean(c, w, h)
    stair_ladder(c)


def park_living_tv_night(c, w, h):
    park_living_tv_clean(c, w, h, night=True)
    stair_ladder(c)


def shirt(c, x, y, s, color):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    poly(c, [(-32, 0), (-66, 18), (-55, 49), (-35, 41), (-35, 104),
             (35, 104), (35, 41), (55, 49), (66, 18), (32, 0),
             (14, 0), (0, 13), (-14, 0)], color)
    label(c, "MAPLE", 0, 47, 17, CREAM if color != GOLD else INK)
    c.restore()


def bedroom(c, w, h, state):
    leo, museum = state == "leo", state == "museum"
    room(c, w, h, *("dbe7f3", "a6bbc9", "d3a36f") if leo else
         ("fffdf2", "e9e5db", "d3a36f"))
    sash(c, 923, 278, 523, 428)
    for x in (870, 1461):
        poly(c, [(x, 246), (x+64, 246), (x+53, 721), (x-8, 721)],
             "719cbc" if leo else "e6dfd0")
        for dx in (12, 34):
            line(c, [(x+dx, 250), (x+dx-5, 716)], C("698ba7" if leo else "cfc6b8"), 3)
    line(c, [(847, 246), (1554, 246)], C("936d52"), 9)
    # The headboard, window, door and floor remain aligned across the three states.
    if leo:
        box(c, 673, 922, 131, 155, "ba8b63", 9)
        box(c, 664, 912, 149, 22, "e9b781", 5)
        box(c, 688, 946, 98, 54, "d8a779", 5)
        oval(c, 737, 970, 7, 7, TEAL)
        planter(c, 740, 911, .53)
    box(c, 195, 716, 299, 379, "c08b61", 23)
    for x in (233, 450):
        box(c, x, 1090, 29, 72, "94694e", 5)
    box(c, 782, 1095, 26, 77, "94694e", 5)
    poly(c, [(229, 912), (489, 894), (847, 999), (517, 1046), (228, 1002)],
         "6d9ac1" if leo else "e9e3d8")
    poly(c, [(228, 1002), (517, 1046), (847, 999), (846, 1118),
             (518, 1162), (228, 1115)], "779dc0" if leo else "f4eee4")
    poly(c, [(252, 916), (424, 904), (517, 934), (333, 955)],
         "e8eff0" if leo else "fff8e9")
    for yy in (1070, 1091, 1112):
        line(c, [(236, yy-36), (518, yy+2), (835, yy-41)], C("9bbbd3" if leo else "dbd0c0"), 3)
    box(c, 2066, 490, 269, 590, "c28f64", 12)
    box(c, 2082, 506, 237, 565, "e5bd8c", 9)
    for yy in (543, 795):
        box(c, 2110, yy, 181, 216, "efc998", 7)
    oval(c, 2104, 795, 10, 10, "825b42")
    if leo:
        oval(c, 1150, 1198, 437, 90, "86a7c7")
        oval(c, 1150, 1198, 384, 69, "a7c5dd")
        for x, y, color, title in ((239, 352, "4b7399", "ORBIT"), (536, 400, "58677a", "LEVEL UP")):
            box(c, x, y, 174, 238, color, 5)
            oval(c, x+87, y+96, 50, 28, GOLD)
            line(c, [(x+35, y+130), (x+138, y+62)], C(CREAM), 5)
            label(c, title, x+87, y+200, 27, CREAM)
        for x in (1555, 1960):
            box(c, x, 877, 26, 222, "a77553", 5)
        box(c, 1525, 860, 510, 35, HONEY, 8)
        box(c, 1613, 677, 252, 145, "45576d", 10)
        box(c, 1625, 689, 228, 121, "6d94a9", 5)
        box(c, 1719, 822, 42, 37, "45576d")
        box(c, 1866, 819, 109, 42, "525462", 7)
        oval(c, 1891, 834, 5, 5, "b7d97a")
        box(c, 1590, 838, 85, 22, "404e63", 9)
        chair(c, 1864, 1150, 440, "85a6be")

    else:
        for i in range(3):
            box(c, 595+i*8, 986-i*19, 140-i*16, 23, "d7ccbb" if i%2 else "f1ead9", 9)
        for x in (1764, 1955):
            box(c, x, 888, 21, 194, "b78b69", 6)
        box(c, 1728, 871, 289, 28, "e1bb91", 7)
        if not museum:
            planter(c, 1934, 871, .5)
    if museum:
        box(c, 421, 407, 456, 118, "fcf0d4", 6)
        label(c, "MISTER MAPLE'S", 649, 456, 34)
        label(c, "ROOM - $20", 649, 501, 34)
        box(c, 508, 129, 1393, 19, "69595c", 3)
        for x in (560, 833, 1545, 1860):
            box(c, x-26, 145, 52, 43, "716166", 7)
            oval(c, x, 185, 21, 6, "fff0bf")
            halo(c, x, 357, 280, "f7cc77", .25)
        for x in (1791, 1882, 1972):
            shirt(c, x, 800, .65, (CORAL, TEAL, GOLD)[(x//90)%3])
        box(c, 1802, 936, 125, 48, CREAM, 6)
        label(c, "GIFT SHOP", 1864, 970, 19)
        rope(c, [(185, 1206), (504, 1265), (831, 1205)])


def rope(c, posts):
    for (x, y), (nx, ny) in zip(posts, posts[1:]):
        c.new_path()
        c.move_to(x, y-124)
        c.curve_to(x+(nx-x)*.26, y-49, nx-(nx-x)*.26, ny-49, nx, ny-124)
        c.set_source_rgb(*C("8e4351"))
        c.set_line_width(12)
        c.stroke()
    for x, y in posts:
        oval(c, x, y, 34, 9, "b08049")
        box(c, x-6, y-133, 12, 133, GOLD, 4)
        oval(c, x, y-133, 12, 12, "edc56e")


def leo_room(c, w, h):
    bedroom(c, w, h, "leo")


def guest_room(c, w, h):
    bedroom(c, w, h, "guest")


def maple_museum(c, w, h):
    bedroom(c, w, h, "museum")


def facade(c, night):
    wall = "688779" if night else "a7cbb2"
    trim = "cab08c" if night else CREAM
    box(c, 697, 365, 889, 560, wall, 3)
    poly(c, [(642, 390), (814, 243), (1467, 243), (1650, 390)],
         "624652" if night else "a96357")
    poly(c, [(929, 389), (1139, 197), (1350, 389)], wall)
    line(c, [(914, 394), (1139, 190), (1364, 394)], C(trim), 11)
    for yy in range(439, 910, 31):
        line(c, [(705, yy), (1578, yy)], C("5a746c" if night else "94b7a3"), 2)
    oval(c, 1139, 318, 31, 27, trim)
    oval(c, 1139, 318, 22, 19, "6e7786")
    for x, y in ((775, 446), (1045, 427), (1330, 446), (787, 714), (1340, 714)):
        box(c, x-24, y, 20, 119, TEAL, 3)
        box(c, x+131, y, 20, 119, TEAL, 3)
        box(c, x, y, 126, 119, trim, 5)
        box(c, x+9, y+8, 108, 100, "ffd287" if night else "a2c8cf", 3)
        line(c, [(x+63, y+9), (x+63, y+110)], C(trim), 5)
        line(c, [(x+10, y+53), (x+115, y+53)], C(trim), 5)
        if night:
            halo(c, x+63, y+60, 106, "ffcb78", .16)
    poly(c, [(735, 695), (822, 630), (1451, 630), (1549, 695)],
         "665052" if night else "ba7a61")
    for x in (769, 981, 1290, 1513):
        box(c, x, 693, 18, 224, trim, 3)
    box(c, 1061, 708, 155, 207, "98574e" if night else CORAL, 9)
    box(c, 1080, 728, 116, 59, "ffd085" if night else "a8d0ca", 5)
    oval(c, 1187, 820, 8, 8, GOLD)
    for j in range(3):
        box(c, 1025-j*16, 914+j*14, 224+j*32, 15, "af8e73", 3)
    for x in (1032, 1249):
        box(c, x, 742, 14, 25, "ffd77b" if night else GOLD, 4)
        if night:
            halo(c, x+7, 756, 97, "ffcf78", .39)


def fence(c, x, y, length, night=False):
    color = "a68f7f" if night else "e8d9b6"
    for yy in (y-76, y-43):
        box(c, x, yy, length, 12, color, 2)
    for px in range(x+7, x+length, 37):
        poly(c, [(px, y), (px, y-91), (px+10, y-104),
                 (px+21, y-91), (px+21, y)], color)


def neighborhood(c, w, h, night):
    gradient(c, 0, 0, w, h, *("19253f", "796078") if night else ("9ed6e8", "f6e6b5"))
    if night:
        oval(c, 284, 226, 38, 38, "fff0c6")
        rng = random.Random(82)
        for _ in range(39):
            x, y = rng.randrange(w), rng.randrange(120, 640)
            oval(c, x, y, 2, 2, "d9c6ba")
    else:
        for x, y in ((423, 277), (1120, 130), (1820, 280)):
            for dx, dy, rx in ((0, 0, 74), (62, -13, 86), (120, 4, 74)):
                oval(c, x+dx, y+dy, rx, 21, "e6eddf")
    gradient(c, 0, 809, w, 212, *("56635b", "77755c") if night else ("9fb47d", "c2bf79"))
    for x, y, scale in ((185, 934, .88), (543, 896, .69), (1692, 924, .87), (2318, 939, .99)):
        maple(c, x, y, scale, night, x)
    facade(c, night)
    poly(c, [(1080, 952), (1192, 952), (1314, 1040), (973, 1040)],
         "ae998a" if night else "e1c6a1")
    fence(c, 0, 990, 903, night)
    fence(c, 1362, 990, 1038, night)
    gradient(c, 0, 999, w, 80, *("a29791", "797080") if night else ("e0cfb8", "c4b3a7"))
    gradient(c, 0, 1080, w, h-1080, *("555669", "393c52") if night else ("9b9694", "777d87"))
    box(c, -10, 1070, w+20, 11, "b4a9a1" if night else "e1cdb8", 1)
    for x in range(-57, w, 348):
        box(c, x, 1284, 164, 8, "bc9874" if night else "e5c789", 2)
    rng = random.Random(284)
    for _ in range(65):
        x, y = rng.randrange(w), rng.randrange(953, 1064)
        if y > 998 or x < 680 or x > 1550:
            oval(c, x, y, rng.uniform(4, 9), 2, rng.choice(("a46051", "d59a61", "ca7754")))


def van(c, x, y, s=1, night=False, color=CORAL):
    """Wheel contact is y. The flat roof contact is y - 224*s."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    oval(c, 0, -4, 274, 23, "626171" if night else "807d7e")
    body = "ded4bb" if night else "f8ebd1"
    poly(c, [(-265,-37), (-265,-194), (-238,-224), (135,-224),
             (203,-168), (265,-141), (275,-42), (252,-27), (-245,-27)], body, "62565b")
    poly(c, [(105,-200), (132,-200), (184,-151), (105,-151)], "596c7d")
    box(c, -76, -202, 138, 69, "647789", 8)
    box(c, -241, -126, 494, 43, color, 5)
    label(c, "MAPLE  •  NEWS", -57, -95, 30, CREAM)
    box(c, 105, -136, 28, 8, "635761", 3)
    box(c, 245, -119, 23, 20, "ffe4a1", 3)
    box(c, -265, -116, 15, 27, CORAL, 3)
    for dx in (-171, 185):
        oval(c, dx, -42, 43, 42, "414152")
        oval(c, dx, -42, 21, 21, "aaa5a0")
    box(c, -186, -241, 111, 16, "767780", 4)
    line(c, [(-133, -239), (-133, -292), (-177, -310)], C("76717f"), 13)
    c.save()
    c.translate(-171, -312)
    c.rotate(-.45)
    oval(c, 0, 0, 85, 22, "d5cbba")
    line(c, [(0, 0), (29, -57)], C("777481"), 6)
    oval(c, 29, -57, 13, 9, "a29a9a")
    c.restore()
    if night:
        halo(c, 271, -109, 58, "ffce83", .39)
    c.restore()


def crowd(c, n, seed, *, left=0, right=2400, back=840, front=1120,
          height=145, night=False):
    """Draw n deterministic IFNation extras, back row first, feet in [back, front]."""
    if n <= 0:
        return
    rng = random.Random(seed)
    colors = ("d3ae5f", "a8876c", "777775", "a69c89", "d7c8a3", "65574e", "919294")
    skins = ("1b1820", "3a2a24", "1b1820", "3a2a24", "1b1820")
    chars = [I.Ch("Spectator", color, head=skins[i%len(skins)],
                  hair=(None, "bun", "curly", "cap")[i%4])
             for i, color in enumerate(colors*3)]
    for y in sorted(rng.uniform(back, front) for _ in range(n)):
        depth = (y-back)/max(1, front-back)
        size = height*(.46+.54*depth)*rng.uniform(.88, 1.1)
        x = rng.uniform(left, right)
        if night:
            c.push_group()
        I.draw_char(c, rng.choice(chars), x, y, size, {"face": rng.uniform(-.48, .48)})
        if night:
            c.pop_group_to_source()
            c.paint_with_alpha(.83)


def street_light(c, x, y, night):
    line(c, [(x, y), (x, y-392), (x+49, y-392), (x+66, y-370)],
         C("53586a" if night else "69706b"), 9)
    box(c, x+49, y-373, 38, 22, "ffd58f" if night else "dfdac3", 5)
    box(c, x-12, y-26, 24, 26, "6b6671", 4)
    if night:
        halo(c, x+68, y-358, 123, "ffd18b", .23)


def merch_stand(c, x, y):
    for dx in (-164, 164):
        box(c, x+dx-7, y-298, 14, 298, "aa7555", 3)
    box(c, x-181, y-125, 362, 125, HONEY, 9)
    box(c, x-194, y-136, 389, 23, "f0bf82", 5)
    for dx, color in ((-96, CORAL), (0, TEAL), (96, GOLD)):
        shirt(c, x+dx, y-227, .83, color)
    poly(c, [(x-214, y-273), (x-155, y-332), (x+155, y-332),
             (x+214, y-273)], CORAL)
    box(c, x-214, y-277, 428, 46, CREAM, 5)
    label(c, "I SAW MISTER MAPLE", x, y-247, 26)


def maple_street_day(c, w, h):
    neighborhood(c, w, h, False)
    street_light(c, 2235, 1060, False)
    van(c, 412, 1154, .99)
    van(c, 1960, 1094, .82, color=TEAL)
    merch_stand(c, 1330, 1160)


def barrier(c, x, y, w):
    box(c, x, y-76, w, 67, "777381", 5)
    for dx in range(13, w, 40):
        box(c, x+dx, y-69, 28, 51, "474554", 2)
    for dx in (19, w-20):
        line(c, [(x+dx, y-14), (x+dx, y+8)], C("a3999c"), 7)
        line(c, [(x+dx-17, y+8), (x+dx+17, y+8)], C("a3999c"), 6)


def countdown_screen(c, value="00:59"):
    box(c, 1296, 640, 650, 289, "32394e", 12)
    box(c, 1311, 655, 620, 258, "20273c", 7)
    for yy in range(671, 904, 13):
        for xx in range(1325, 1920, 13):
            c.new_path()
            ell(c, xx, yy, 1.4, 1.4)
            fill(c, C("514255"))
    halo(c, 1622, 786, 233, "ef8e64", .18)
    c.select_font_face("DejaVu Sans Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(146)
    extents = c.text_extents(value)
    c.move_to(1621-extents.x_bearing-extents.width/2, 784-extents.y_bearing-extents.height/2)
    c.set_source_rgb(*C("ffbc76"))
    c.show_text(value)


def distant_audience(c, seed):
    rng = random.Random(seed)
    for row in range(24):
        y = 913+row*6
        for x in range(-18, 2400, 18):
            dx = x+rng.randrange(17)
            dy = y+rng.randrange(8)
            size = rng.uniform(3.2, 5.7)
            c.new_path()
            ell(c, dx, dy-6, size, size)
            fill(c, C(rng.choice(("ad8271", "805a5d", "c29579", "a0766a"))))
            c.new_path()
            ell(c, dx, dy+2, size*1.55, size*1.04)
            fill(c, C(rng.choice(("766481", "815f69", "8b725b", "64786f"))))


def maple_street_night_blank(c, w, h):
    neighborhood(c, w, h, True)
    street_light(c, 2235, 1060, True)
    distant_audience(c, 73)
    crowd(c, 116, 30, back=979, front=1095, height=110, night=True)
    for x in (12, 571, 1129, 1688, 2246):
        barrier(c, x, 1106, 554)
    van(c, 445, 1100, 1, True)
    for x in (1441, 1796):
        box(c, x, 910, 23, 194, "797180", 3)
    poly(c, [(1340, 1100), (1871, 1100), (1931, 1166), (1268, 1166)], "877077")
    box(c, 1268, 1166, 663, 52, "654d61", 5)
    for x in (1278, 1927):
        box(c, x, 1026, 83, 112, "454555", 7)
        oval(c, x+41, 1081, 26, 26, "5d5a6a")
    oval(c, 1566, STAGE_Y, 46, 11, "4e464e")
    line(c, [(1566, STAGE_Y), (1566, 985), (1603, 954)], C("443f50"), 8)
    box(c, 1582, 944, 54, 17, "666174", 8)
    for x in (1196, 2036):
        line(c, [(x, 1080), (x, 775)], C("615969"), 8)
        box(c, x-25, 754, 50, 26, "ffd17d", 4)
        halo(c, x, 772, 179, "ffc173", .27)


def maple_street_night(c, w, h, value="00:59"):
    maple_street_night_blank(c, w, h)
    countdown_screen(c, value)


SET_NAMES = (
    "park_kitchen", "park_kitchen_night", "park_living", "park_living_tv", "park_living_night", "park_living_tv_night",
    "leo_room", "guest_room", "maple_museum", "maple_street_day", "maple_street_night",
)
SETS.update({name: globals()[name] for name in SET_NAMES})
SETS.update(kitchen_base=kitchen_base, kitchen_night_base=kitchen_night_base,
            maple_street_night_blank=maple_street_night_blank)
