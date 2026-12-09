"""Pinewood master sets. Art coordinates are 1920 × 1080.

Registered functions scale to the requested surface, including the film's
2400 × 1350 bake. Optional overlays use the art coordinates directly.
"""
import math
import random
from functools import wraps

import cairo
from rlib import C, ell, font, line, mix, rrect, text, tw
from sets import SETS, _wood_floor

INK = "273549"
NAVY = "263957"
BRICK = "aa564c"
CREAM = "f5e7cc"
SKY = "84c7e7"
GRASS = "83ad65"
GOLD = "e4b96c"
WOOD = "ad7953"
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


def chair(c, x, feet, height, color=WOOD):
    seat = feet - .233*height
    half = height*.18
    box(c, x-half, seat-height*.42, 2*half, height*.43, color, 19)
    for dx in (-half*.65, 0, half*.65):
        box(c, x+dx-5, seat-height*.34, 10, height*.29, "e8bf94", 4)
    for dx in (-half+10, half-26):
        box(c, x+dx, seat, 16, feet-seat, "875839", 3)
    box(c, x-half-8, seat-3, 2*half+16, 21, color, 7)


def master(draw):
    @wraps(draw)
    def render(c, w=1920, h=1080, *args, **kwargs):
        c.save()
        try:
            c.scale(w / 1920, h / 1080)
            draw(c, *args, **kwargs)
        finally:
            c.restore()
    SETS[draw.__name__] = render
    return render


def interior(c, seam, top, bottom, floor, wood=True):
    gradient(c, 0, 0, 1920, seam, top, bottom)
    if wood:
        _wood_floor(c, 1920, 1080, seam, C(floor), plank=125)
    else:
        gradient(c, 0, seam, 1920, 1080-seam, floor, "a7a4a0")
        for x in range(-900, 3000, 240):
            line(c, [(960+(x-960)*.58, seam), (x, 1080)], C("9d9f9e"), 2)
        for y in (seam+32, seam+84, seam+155, seam+247):
            line(c, [(0, y), (1920, y)], C("9d9f9e"), 2)
    box(c, -6, seam-24, 1932, 24, bottom, 2)


def tree(c, x, y, s=1, dark=False):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    oval(c, 3, -2, 72, 13, "536c55" if dark else "8ea175")
    poly(c, [(-16, 0), (-9, -130), (-40, -178), (-24, -181),
             (1, -151), (28, -191), (39, -184), (14, -122), (18, 0)], "80624e")
    for dx, dy, r, col in ((-49, -151, 47, "779656"), (48, -161, 53, "7e9e57"),
                           (-25, -211, 62, "9ab66a"), (39, -219, 54, "acc37b"),
                           (3, -155, 58, "91b063")):
        oval(c, dx, dy, r, r*.86, "405568" if dark else col)
    c.restore()


def town(c, x, y, w, h, night=False):
    """Distant houses and opposite riverbank, clipped by the caller."""
    gradient(c, x, y, w, h, *("273752", "627284") if night else (SKY, "e5f2ec"))
    rng = random.Random(27)
    for j in range(7):
        cx = x + w*(j+.2)/6
        oval(c, cx, y+h*.69, w*.20, h*rng.uniform(.12, .22),
             "495d68" if night else "acc890")
    for j in range(12):
        bx = x+w*(.015+j*.086)
        bw = w*.071
        base = y+h*(.67+(j%3)*.018)
        bh = h*rng.uniform(.12, .26)
        wall = "596677" if night else rng.choice(("dca694", "ead3a2", "eddfc4", "b9d1d1"))
        box(c, bx, base-bh, bw, bh, wall, 2)
        poly(c, [(bx-2, base-bh), (bx+bw/2, base-bh-bw*.28), (bx+bw+2, base-bh)],
             "3d485e" if night else BRICK)
        for i in (.19, .61):
            box(c, bx+bw*i, base-bh*.74, bw*.18, bh*.22, GOLD if night and j%3 == 0 else NAVY, 2)
    strip = y+h*.72
    gradient(c, x, strip, w, h*.28, *("485c6e", "60727d") if night else ("84bfca", "65aabc"))
    box(c, x-2, strip-h*.041, w+4, h*.058, "6c707c" if night else "beb3a3", 1)
    for j in range(19):
        dx = x+w*j/18
        line(c, [(dx, strip-h*.035), (dx, strip+h*.012)], C("858194" if night else "a39281"), 2)
    for j in range(16):
        dx = x+rng.random()*w
        dy = strip+h*rng.uniform(.04, .25)
        line(c, [(dx, dy), (dx+w*.035, dy)], C("76818b" if night else "a8d5da"), 2)


def rain(c, x, y, w, h, count, seed=8, strength=.43):
    rng = random.Random(seed)
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    for _ in range(count):
        px, py = x+rng.random()*w, y+rng.random()*h
        length = rng.uniform(9, 32)
        line(c, [(px, py), (px-length*.32, py+length)], (*C("c8e0ea"), rng.uniform(.12, strength)), 2)
    c.restore()


def window(c, x, y, w, h, night=False, wet=False, roof_slide=False, playground=False):
    trim = "a0aab8" if night else "f8edda"
    box(c, x-13, y-13, w+26, h+26, trim, 5)
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    town(c, x, y, w, h, night)
    if playground:
        box(c, x-4, y+h*.73, w+8, h*.29, "9bb873", 1)
        bx, by = x+w*.55, y+h*.89
        path(c, [(bx-85, by), (bx-52, by-115), (bx+78, by-115), (bx+110, by)], BRICK, 9)
        for dx in (-10, 43):
            for offset in (0, 22):
                line(c, [(bx+dx+offset, by-115), (bx+dx+offset, by-33)], C(NAVY), 3)
            box(c, bx+dx-5, by-34, 32, 7, NAVY, 2)
        box(c, x+w*.23, by-58, 55, 58, GOLD, 3)
        path(c, [(x+w*.23+55, by-53), (x+w*.23+85, by-12), (x+w*.23+110, by)], SKY, 13)
    if roof_slide:
        bx, by = x+w*.07, y+h*.56
        box(c, bx, by, w*.32, h*.48, BRICK, 1)
        box(c, bx-6, by-12, w*.34, 15, CREAM, 2)
        slide_tube(c, bx+w*.22, by-19, x+w*.96, y+h*.94, 53)
    if wet:
        rain(c, x, y, w, h, 162)
    c.restore()
    box(c, x+w/2-5, y, 10, h, trim, 2)
    box(c, x, y+h*.46, w, 9, trim, 2)
    box(c, x-25, y+h+10, w+50, 16, trim, 3)


def path(c, points, color, width):
    line(c, points, C(color), width)


def books(c, x, y, w, h):
    rng = random.Random(41)
    box(c, x, y, w, h, "825a46", 4)
    for j in range(4):
        top = y+9+j*(h-14)/4
        floor = top+(h-14)/4-8
        box(c, x+10, top, w-20, floor-top, "554443", 2)
        cursor = x+16
        for _ in range(8):
            bw = rng.randint(14, 24)
            bh = rng.randint(34, 56)
            box(c, cursor, floor-bh, bw, bh, rng.choice((BRICK, GOLD, NAVY, "8a9b83", CREAM)), 2)
            path(c, [(cursor+3, floor-8), (cursor+bw-3, floor-8)], CREAM, 2)
            cursor += bw+3


def table(c, x, y, w, feet, top=WOOD, apron="845844"):
    oval(c, x+w/2, feet, w*.54, 20, "888078")
    for px in (x+24, x+w-46):
        box(c, px, y+18, 22, feet-y-18, apron, 4)
    box(c, x+10, y+12, w-20, 36, apron, 3)
    box(c, x, y, w, 21, top, 6)


def bunting(c, x, y, w):
    anchors = [(x+w*i/11, y+66*math.sin(math.pi*i/11)) for i in range(12)]
    path(c, anchors, "8d786c", 3)
    for i, ((ax, ay), (bx, by)) in enumerate(zip(anchors, anchors[1:])):
        poly(c, [(ax+9, ay+2), (bx-8, by+2), ((ax+bx)/2, (ay+by)/2+45)],
             (BRICK, GOLD, SKY, CREAM)[i%4])


def screen(c, x, y, w, h, lines, heading=None, color="fff1be"):
    box(c, x, y, w, h, NAVY, 12)
    gradient(c, x+12, y+12, w-24, h-24, "24334b", "111d30")
    if heading:
        label(c, heading, x+w/2, y+43, 25, "a9c5d3")
        path(c, [(x+26, y+56), (x+w-26, y+56)], "5a7491", 2)
    top = y+(63 if heading else 15)
    lines = (lines,) if isinstance(lines, str) else tuple(lines)
    row = (y+h-16-top)/max(1, len(lines))
    for i, value in enumerate(lines):
        size = min(77, row*.70)
        font(c, size)
        size *= min(1, (w-48)/max(1, tw(c, value)))
        label(c, value, x+w/2, top+row*(i+.52)+size*.34, size, color)


@master
def gym_night(c, lines=("GRIMSBY 312", "OWEN 9,406")):
    interior(c, 721, "d7c8b9", "aa8e83", "c68f5d")
    for x in range(25, 1920, 197):
        box(c, x, 110, 8, 555, "bdab9c", 3)
    box(c, -4, 470, 1928, 18, BRICK, 1)
    box(c, -4, 488, 1928, 21, NAVY, 1)
    for x in (140, 1720):
        box(c, x-64, 235, 128, 170, NAVY, 7)
        gradient(c, x-55, 244, 110, 150, "455e79", "202e4d")
        path(c, [(x, 244), (x, 395)], "8892a1", 5)
    for j in range(4):
        y = 523+j*44
        box(c, -12, y, 640+j*18, 36, "7d665c", 4)
        box(c, -12, y-8, 640+j*18, 16, "ba9674", 3)
        for x in range(12, 620, 103):
            box(c, x, y+12, 7, 22, "9b8070", 1)
    box(c, 239, 279, 246, 120, CREAM, 9)
    box(c, 317, 334, 83, 47, "e2c9b1", 4)
    for dx in (-42, -21, 0, 21, 42):
        path(c, [(359+dx, 399), (359-dx*.57, 454)], CREAM, 3)
    path(c, [(327, 440), (391, 440)], CREAM, 3)
    oval(c, 359, 395, 51, 12, BRICK)
    for x in (692, 1234):
        box(c, x, 224, 11, 42, "8b807a", 3)
    screen(c, 650, 252, 625, 268, lines, "PINEWOOD ELECTION")
    bunting(c, 5, 120, 1910)
    for x in (1360, 1830):
        for dx, dy, col in ((-36, 5, BRICK), (6, -14, SKY), (44, 16, GOLD)):
            path(c, [(x+dx, 566+dy), (x, 705)], "74665f", 2)
            oval(c, x+dx, 530+dy, 31, 39, col)
        box(c, x-13, 698, 26, 13, CREAM, 4)
    table(c, 1403, 709, 388, 882, CREAM, NAVY)
    box(c, 1408, 727, 378, 82, NAVY, 3)
    for x in (1468, 1562):
        oval(c, x, 708, 40, 10, "b7a0a0")
        for dx, dy in ((-22, -1), (0, -10), (17, -2), (27, -6)):
            poly(c, [(x+dx-9, 707+dy), (x+dx, 694+dy), (x+dx+9, 708+dy)], GOLD)
    for x in (1660, 1694, 1728):
        poly(c, [(x-11, 679), (x+11, 679), (x+8, 707), (x-8, 707)], BRICK)
    for x in (510, 960, 1410):
        path(c, [(x, 829), (x+(x-960)*.29, 1080)], CREAM, 4)


def spinning_chair(c, x, feet):
    oval(c, x, feet, 105, 18, "645354")
    path(c, [(x, feet-122), (x, feet-17)], NAVY, 18)
    for dx, dy in ((-83, -6), (-38, 7), (38, 7), (83, -6)):
        path(c, [(x, feet-26), (x+dx, feet+dy-8)], NAVY, 9)
        oval(c, x+dx, feet+dy, 10, 11, INK)
    box(c, x-86, feet-319, 172, 202, "9e4449", 34)
    box(c, x-66, feet-301, 132, 163, "b65a59", 26)
    for dx in (-103, 84):
        box(c, x+dx, feet-176, 19, 53, NAVY, 5)
        box(c, x+dx-9, feet-181, 37, 11, NAVY, 5)
    box(c, x-107, feet-138, 214, 29, BRICK, 13)


def office_art(c, night=False, roof_slide=False):
    interior(c, 768, *("52627d", "344660", "806759") if night else
             ("f4e5cb", "d4b68f", "af7e5e"))
    for x in range(0, 1920, 192):
        box(c, x+12, 661, 168, 90, "465773" if night else "dfc49b", 4)
    window(c, 650, 126, 755, 463, night, wet=night, roof_slide=roof_slide)
    books(c, 1543, 252, 287, 516)
    box(c, 275, 162, 218, 245, "95613f", 5)
    box(c, 288, 175, 192, 219, GOLD, 3)
    box(c, 300, 186, 168, 197, "7b8a8b", 2)
    c.save()
    c.rectangle(300, 186, 168, 197)
    c.clip()
    oval(c, 384, 388, 83, 68, "634d47")
    oval(c, 384, 268, 51, 53, "272732")
    oval(c, 366, 260, 3, 5, CREAM)
    oval(c, 402, 260, 3, 5, CREAM)
    oval(c, 372, 279, 15, 6, "cec6b8")
    oval(c, 397, 279, 15, 6, "cec6b8")
    poly(c, [(361, 331), (406, 331), (384, 364)], CREAM)
    poly(c, [(368, 339), (400, 355), (400, 339), (368, 355)], BRICK)
    c.restore()
    label(c, "GRIMSBY", 384, 398, 13)
    oval(c, 573, 785, 59, 14, "78694f")
    path(c, [(573, 782), (573, 350)], GOLD, 9)
    oval(c, 573, 346, 10, 10, GOLD)
    poly(c, [(577, 372), (728, 399), (716, 532), (577, 506)], GOLD)
    poly(c, [(584, 382), (719, 406), (708, 520), (584, 499)], NAVY)
    poly(c, [(649, 414), (626, 461), (643, 461), (631, 478), (670, 478),
             (658, 461), (674, 461)], GOLD)
    spinning_chair(c, 1000, 829)
    oval(c, 990, 943, 410, 35, "786052")
    poly(c, [(698, 721), (1276, 721), (1357, 777), (630, 777)], "c59365")
    box(c, 652, 774, 685, 149, "956248", 7)
    box(c, 685, 793, 619, 102, "ac7953", 6)
    box(c, 711, 806, 567, 73, "b98459", 6)
    box(c, 630, 772, 727, 22, "a4704a", 4)
    for i in range(3):
        poly(c, [(910, 746-i*5), (1047, 746-i*5), (1074, 765-i*5), (923, 765-i*5)], CREAM)
    path(c, [(1096, 756), (1139, 749)], NAVY, 5)
    path(c, [(1093, 756), (1096, 756)], GOLD, 3)
    oval(c, 763, 753, 31, 8, "756451")
    path(c, [(763, 752), (756, 665), (788, 640)], GOLD, 8)
    poly(c, [(769, 658), (804, 634), (820, 657), (800, 681)], NAVY)
    if night:
        halo(c, 799, 695, 150, "ffd28d", .47)
        halo(c, 819, 755, 185, "ffc271", .22)


@master
def office(c):
    office_art(c)


@master
def office_night(c):
    office_art(c, night=True)


@master
def office_slide(c):
    office_art(c, roof_slide=True)


def arch_window(c, x, y, w, h, glass="6b90a4"):
    box(c, x-9, y-9, w+18, h+17, CREAM, w*.46)
    box(c, x, y, w, h, glass, w*.46)
    path(c, [(x+w/2, y+6), (x+w/2, y+h-5)], CREAM, 4)
    path(c, [(x+4, y+h*.46), (x+w-4, y+h*.46)], CREAM, 4)
    box(c, x-14, y+h-3, w+28, 10, CREAM, 2)


def steps(c, x, y, w, n, rise=21):
    for i in range(n):
        box(c, x-i*23, y+i*rise, w+i*46, rise, ("c4b395", "eee0c8")[i%2], 2)


def fountain(c, x, y):
    oval(c, x, y, 155, 36, "a79a8c")
    oval(c, x, y-21, 153, 41, "d7cbba")
    oval(c, x, y-24, 130, 29, "72b7cf")
    box(c, x-16, y-106, 32, 77, "d0c4ad", 4)
    oval(c, x, y-109, 57, 17, "e7d5bb")
    oval(c, x, y-111, 45, 10, SKY)
    for dx in (-35, -19, 19, 35):
        path(c, [(x, y-120), (x+dx*.65, y-149), (x+dx, y-116)], "acf0f3", 4)
    for dx in (-120, -70, 70, 120):
        path(c, [(x+dx*.32, y-104), (x+dx*.66, y-76), (x+dx, y-26)], "bde9e9", 3)


def civic_crowd(c, seed=29):
    crowd_rows(c, seed, (440, 1325), 829, 907, 5, 17, 58)


def clouds(c):
    """Soft sky silhouettes for exterior daylight views."""
    for x, y, scale in ((205, 133, 1), (1590, 124, 1.18), (1752, 203, .58)):
        c.new_path()
        for dx, dy, rx, ry in ((-49, 0, 65, 17), (0, -11, 51, 24), (53, 0, 60, 16)):
            ell(c, x+dx*scale, y+dy*scale, rx*scale, ry*scale)
        c.set_source_rgba(*C("f5f0db"), .47)
        c.fill()


@master
def cityhall_steps(c, podium=False, crowd=False):
    gradient(c, 0, 0, 1920, 740, SKY, "e8f1dd")
    clouds(c)
    gradient(c, 0, 532, 1920, 548, "9eb67e", "79985b")
    poly(c, [(467, 609), (1454, 609), (1918, 1080), (0, 1080)], "d1c2aa")
    for y in (703, 762, 836, 923, 1024):
        path(c, [(max(0, 467-(y-609)), y), (min(1920, 1454+(y-609)), y)], "b9a890", 3)
    for x in range(175, 1900, 174):
        path(c, [(960+(x-960)*.53, 680), (x, 1080)], "b9a890", 2)
    box(c, 295, 318, 1330, 340, BRICK, 2)
    for x in (355, 502, 1347, 1494):
        arch_window(c, x, 386, 78, 148)
    box(c, 274, 300, 1372, 29, CREAM, 2)
    for y in range(344, 652, 26):
        path(c, [(297, y), (1621, y)], "b96c5e", 2)
    box(c, 696, 165, 528, 489, "dcb995", 3)
    poly(c, [(642, 268), (960, 107), (1278, 268)], CREAM)
    poly(c, [(707, 249), (960, 128), (1213, 249)], "d9b89b")
    oval(c, 960, 201, 45, 45, CREAM)
    for i in range(12):
        a = i*math.tau/12
        oval(c, 960+34*math.sin(a), 201+34*math.cos(a), 2, 2, NAVY)
    path(c, [(947, 187), (960, 201), (980, 197)], NAVY, 4)
    box(c, 665, 261, 590, 63, CREAM, 2)
    label(c, "PINEWOOD CITY HALL", 960, 301, 26)
    arch_window(c, 883, 393, 154, 247, NAVY)
    for x in (690, 820, 1100, 1230):
        box(c, x-13, 321, 58, 19, CREAM, 2)
        box(c, x, 338, 32, 301, "eee1c6", 2)
        box(c, x+25, 340, 7, 293, "cfb997", 1)
        box(c, x-13, 634, 58, 22, CREAM, 2)
    steps(c, 665, 655, 590, 5)
    for x, y, s in ((134, 674, 1.03), (1770, 671, 1.12), (1710, 573, .63), (232, 587, .67)):
        tree(c, x, y, s)
    fountain(c, 1497, 848)
    if podium:
        oval(c, 960, 752, 79, 14, "a3917f")
        poly(c, [(892, 615), (1027, 615), (1009, 744), (912, 744)], WOOD)
        box(c, 886, 613, 148, 21, "86573f", 4)
        oval(c, 960, 674, 26, 26, NAVY)
        label(c, "P", 960, 684, 25, CREAM)
        path(c, [(974, 616), (969, 588), (951, 585)], INK, 5)
    if crowd:
        civic_crowd(c)


# Back pair, then front pair. The singular mark retains the legacy tuple shape.
KITCHEN_SEATS = ((557, 870, 330), (772, 870, 330),
                 (435, 973, 330), (895, 973, 330))
KITCHEN_SEAT = KITCHEN_SEATS[0]


def kitchen_art(c, night=False):
    interior(c, 755, *("586981", "42546e", "879099") if night else
             ("f7ead5", "d4e0c1", "d8c9ad"), wood=False)
    cabinet = "596e7c" if night else "94aaa0"
    counter = "adb0a8" if night else CREAM
    window(c, 852, 162, 455, 287, night)
    for x in (446, 639, 1352, 1546):
        box(c, x, 228, 181, 202, cabinet)
        box(c, x+12, 241, 156, 170, cabinet, 3)
        box(c, x+135, 346, 8, 38, GOLD, 3)
    for j in range(3):
        for x in range(445, 1790, 61):
            box(c, x, 480+j*35, 59, 34, "687a88" if night else "e0e9d5", 2)
    for x in range(446, 1780, 190):
        box(c, x, 600, 187, 155, cabinet, 3)
        box(c, x+11, 635, 164, 104, cabinet, 3)
        box(c, x+61, 619, 65, 7, GOLD, 3)
    box(c, 437, 579, 1350, 28, counter, 5)
    oval(c, 1074, 587, 106, 12, "697c86")
    path(c, [(1074, 581), (1074, 539), (1062, 529), (1043, 529), (1032, 544)], "8a9da6", 9)
    for j in range(6):
        oval(c, 1215+j*12, 570-j*2, 10, 19+j, CREAM)
    box(c, 1202, 574, 89, 9, NAVY, 3)
    box(c, 111, 305, 278, 454, "a7b3b9" if night else "ecdfce", 15)
    box(c, 119, 316, 261, 125, "b8bdbe" if night else "f9ecd9", 10)
    box(c, 119, 446, 261, 301, "b8bdbe" if night else "f9ecd9", 10)
    for y in (365, 477):
        box(c, 142, y, 10, 49, "7a878b", 4)
    box(c, 225, 483, 90, 76, CREAM, 3)
    box(c, 257, 478, 22, 11, BRICK, 2)
    label(c, "PIZZA FRI", 270, 516, 13)
    path(c, [(245, 540), (291, 540)], "ad937b", 2)
    box(c, 1648, 526, 78, 53, BRICK, 8)
    path(c, [(1662, 536), (1709, 536)], INK, 3)
    for seat in KITCHEN_SEATS[:2]:
        chair(c, *seat, color="8a695a" if night else WOOD)
    table(c, 355, 808, 626, 957, "b29073" if night else "d6a677")
    poly(c, [(401, 802), (921, 802), (978, 814), (358, 814)], "ba9a7e" if night else "e6bf91")
    for x, y in ((478, 809), (595, 805), (748, 805), (856, 809)):
        oval(c, x, y, 34, 7, CREAM)
    oval(c, 665, 799, 26, 10, BRICK)
    for dx in (-11, 1, 12):
        oval(c, 665+dx, 790-abs(dx)*.18, 8, 7, "ba6d56")
    for seat in KITCHEN_SEATS[2:]:
        chair(c, *seat, color="8a695a" if night else WOOD)
    for x in (525, 793):
        path(c, [(x, 0), (x, 127)], NAVY, 5)
        oval(c, x, 171, 24, 13, CREAM)
        poly(c, [(x-23, 126), (x+23, 126), (x+49, 169), (x-49, 169)], BRICK)
        if night:
            halo(c, x, 191, 156, "ffce88", .36)
    if night:
        halo(c, 664, 810, 304, "ffd698", .18)


@master
def home_kitchen(c):
    kitchen_art(c)


@master
def home_kitchen_night(c):
    kitchen_art(c, night=True)


@master
def owen_room(c):
    interior(c, 755, "5d7293", "48627c", "897064")
    window(c, 709, 125, 462, 333, night=True)
    for x in (686, 1164):
        poly(c, [(x-29, 110), (x+35, 110), (x+27, 467), (x-39, 480)], "a56560")
        path(c, [(x-9, 116), (x-20, 461)], "7c5055", 3)
    path(c, [(638, 106), (1222, 106)], WOOD, 9)
    for x, y, title, shade in ((233, 183, "SPACE CAMP", "314964"), (429, 242, "PINEWOOD", "8b585b")):
        box(c, x, y, 147, 185, CREAM, 4)
        box(c, x+9, y+8, 129, 169, shade, 2)
        label(c, title, x+73, y+158, 14, CREAM)
        if title == "SPACE CAMP":
            oval(c, x+73, y+73, 31, 31, GOLD)
            path(c, [(x+35, y+92), (x+110, y+54)], CREAM, 3)
        else:
            oval(c, x+97, y+57, 18, 18, GOLD)
            poly(c, [(x+22, y+117), (x+56, y+55), (x+90, y+101),
                     (x+112, y+77), (x+126, y+117)], "b6bd9b")
    oval(c, 576, 943, 488, 75, "77616a")
    box(c, 194, 544, 32, 351, WOOD, 9)
    box(c, 224, 577, 56, 190, "bd916b", 6)
    box(c, 257, 809, 24, 83, "845c47", 3)
    box(c, 876, 809, 22, 83, "845c47", 3)
    poly(c, [(236, 702), (755, 702), (902, 772), (239, 772)], CREAM)
    box(c, 236, 768, 668, 77, "9d775c", 7)
    poly(c, [(419, 706), (757, 706), (904, 771), (904, 821), (429, 821), (429, 769)],
         "6d8997")
    for x in (493, 592, 691, 790):
        path(c, [(x, 709), (x+68, 771), (x+68, 817)], "9ab0b8", 3)
    oval(c, 329, 742, 79, 28, "d0c4ae")
    oval(c, 325, 736, 76, 24, CREAM)
    table(c, 1286, 683, 471, 866, "b98c66")
    chair(c, 1508, 912, 352, "9a7661")
    box(c, 1369, 668, 115, 14, BRICK, 3)
    box(c, 1385, 653, 97, 14, CREAM, 3)
    oval(c, 1687, 681, 32, 8, NAVY)
    path(c, [(1687, 681), (1687, 592), (1662, 570)], GOLD, 8)
    poly(c, [(1644, 564), (1676, 566), (1690, 591), (1633, 591)], BRICK)
    halo(c, 1665, 632, 131, "ffd18d", .39)
    box(c, 1266, 310, 438, 17, WOOD, 4)
    for i, h in enumerate((51, 65, 61, 38, 54, 69, 52)):
        box(c, 1280+i*25, 310-h, 21, h, (CREAM, BRICK, GOLD)[i%3], 2)
    oval(c, 1606, 287, 28, 23, "a86b52")
    for i in range(5):
        path(c, [(1606, 277), (1572+i*17, 244-abs(i-2)*-7)], "9bab88", 6)


@master
def cafeteria(c):
    interior(c, 713, "f5e9ce", "c8d3b2", "ddd3c2", wood=False)
    window(c, 388, 138, 1098, 396, playground=True)
    for x in (50, 1561):
        box(c, x, 413, 256, 300, BRICK, 5)
        box(c, x+13, 432, 229, 114, "768e98", 7)
        path(c, [(x+128, 433), (x+128, 546)], CREAM, 4)
        box(c, x+159, 576, 51, 12, WOOD, 4)
    for x, y, w, feet in ((538, 649, 855, 767), (170, 779, 602, 955), (1147, 779, 602, 955)):
        table(c, x, y, w, feet, "d5a575", NAVY)
        table(c, x+23, y+(feet-y)*.54, w-46, feet+12, "ba8265", NAVY)
        for px in (x+w*.24, x+w*.51, x+w*.77):
            box(c, px-43, y-7, 86, 15, "a26c64", 4)
            poly(c, [(px-25, y-3), (px-4, y-18), (px+27, y+4)], GOLD)
            path(c, [(px-25, y-3), (px-4, y-18)], WOOD, 4)
            oval(c, px-2, y-6, 4, 4, BRICK)
            oval(c, px+9, y-2, 4, 4, BRICK)
    box(c, 1822, 637, 62, 108, NAVY, 5)
    box(c, 1818, 628, 70, 15, "536c7a", 4)


@master
def bus_stop_rain(c):
    gradient(c, 0, 0, 1920, 734, "85949b", "c6c9c1")
    for j in range(10):
        x = 180*j
        ht = 135+(j*77)%169
        box(c, x, 604-ht, 147, ht, "9da5a2", 2)
        for i in range(3):
            box(c, x+22+i*39, 622-ht, 15, 37, "b5bfba", 2)
    gradient(c, 0, 579, 1920, 307, "7d8c82", "657775")
    oval(c, 1376, 668, 347, 62, "8e9b9c")
    for i in range(3):
        x = 1165+i*175
        box(c, x, 564, 19, 87, "778181", 2)
    box(c, 1116, 535, 491, 37, "8b9290", 4)
    for x in range(1126, 1607, 47):
        box(c, x, 503, 5, 35, "646e70", 1)
    path(c, [(1117, 501), (1607, 501)], "646e70", 5)
    gradient(c, 0, 706, 1920, 374, "b0b4ae", "939fa1")
    box(c, -3, 956, 1925, 19, "c6c6b7", 2)
    gradient(c, 0, 975, 1920, 105, "777f84", "54656e")
    for x in range(0, 1920, 350):
        path(c, [(x, 1048), (x+156, 1048)], "bec0ac", 5)
    box(c, 435, 382, 670, 391, "73868c", 5)
    for x, w in ((452, 195), (665, 201), (884, 204)):
        gradient(c, x, 401, w, 344, "a9b7b7", "8f9f9e")
        path(c, [(x+10, 546), (x+w-12, 428)], "bac7c5", 3)
    for x in (429, 650, 867, 1090):
        box(c, x, 363, 15, 463, "536669", 4)
    poly(c, [(390, 366), (441, 322), (1081, 322), (1133, 366)], "839492")
    box(c, 387, 362, 750, 24, "5e7274", 4)
    table(c, 545, 710, 439, 812, "889697", "586c70")
    box(c, 552, 645, 426, 55, "889697", 4)
    for x in (590, 935):
        box(c, x, 691, 10, 22, "586c70", 2)
    box(c, 1235, 447, 13, 387, "657477", 3)
    box(c, 1188, 420, 108, 93, "d9dfd4", 10)
    label(c, "7", 1242, 463, 37)
    label(c, "ELM STREET", 1242, 491, 12)
    rng = random.Random(51)
    for _ in range(24):
        x, y = rng.uniform(14, 1910), rng.uniform(776, 1050)
        oval(c, x, y, rng.uniform(12, 70), rng.uniform(2, 10), "a2b4b7")
        path(c, [(x-11, y), (x+11, y)], "bac8c8", 2)
    rain(c, 0, 0, 1920, 1080, 490, strength=.54)


@master
def studio(c):
    interior(c, 771, "3e526b", NAVY, "7a828c", wood=False)
    box(c, 281, 150, 1358, 495, "9f8c79", 23)
    gradient(c, 300, 169, 1320, 456, "496985", "cc9390")
    rng = random.Random(77)
    for j in range(20):
        x = 310+j*65
        ht = rng.randint(75, 280)
        box(c, x, 626-ht, rng.randrange(43, 64), ht, rng.choice(("344965", "4b5774", "52627c")), 2)
        for y in range(644-ht, 608, 28):
            for dx in (8, 23, 35):
                if rng.random() < .44:
                    box(c, x+dx, y, 6, 9, "e2ba89", 1)
    for x in (75, 196, 1719, 1840):
        box(c, x, 213, 16, 554, "8b7784", 3)
        halo(c, x, 482, 98, "ddb0a1", .20)
    for x in (304, 570, 1350, 1616):
        path(c, [(x, 0), (x, 79)], INK, 9)
        box(c, x-47, 72, 94, 45, "344250", 7)
        box(c, x-37, 106, 74, 15, "f4d7a7", 4)
        halo(c, x, 125, 112, "ffd497", .36)
    oval(c, 960, 905, 774, 91, "ad9484")
    oval(c, 960, 892, 774, 84, "c4ae91")
    for x in (267, 688):
        box(c, x, 807, 22, 74, INK, 4)
    box(c, 242, 627, 494, 164, "986269", 38)
    for x in (269, 415, 561):
        box(c, x, 647, 145, 97, "b7797c", 13)
    box(c, 236, 753, 507, 77, "aa6d72", 22)
    for x in (231, 694):
        box(c, x, 710, 59, 118, "9d646c", 18)
    poly(c, [(1195, 730), (1600, 730), (1657, 767), (1154, 767)], "ac8a6b")
    poly(c, [(1169, 765), (1646, 765), (1608, 883), (1196, 883)], "694e52")
    box(c, 1201, 785, 412, 80, "93676c", 9)
    box(c, 1154, 758, 504, 23, WOOD, 5)
    box(c, 1489, 715, 32, 44, CREAM, 5)
    for j in range(3):
        y = 958+j*43
        poly(c, [(0, y-35), (153+j*58, y), (181+j*58, y+42), (0, y+42)], NAVY)
        poly(c, [(1920, y-35), (1767-j*58, y), (1739-j*58, y+42), (1920, y+42)], NAVY)
        for x in (36, 1884):
            oval(c, x+(-1 if x>960 else 1)*j*25, y-17, 25+j*3, 18, "665c66")


def slide_tube(c, x, y, end_x, end_y, width):
    dx, dy = end_x-x, end_y-y
    for fraction, height in ((.31, .35), (.61, .77), (.83, .89)):
        px, py = x+fraction*dx, y+height*dy
        path(c, [(px, py), (px, end_y+34)], "6a7380", 13)
        path(c, [(px-23, end_y+30), (px+23, end_y+30)], "6a7380", 8)
    def route():
        c.new_path()
        c.move_to(x, y)
        c.curve_to(x+dx*.25, y, x+dx*.22, y+dy*.18, x+dx*.43, y+dy*.52)
        c.curve_to(x+dx*.63, y+dy*.88, x+dx*.91, end_y+dy*.08, end_x, end_y)
    for thick, col, shift in ((width+8, NAVY, 0), (width, "679fc2", 0),
                              (width*.28, "b8dce8", -width*.21)):
        c.save()
        c.translate(0, shift)
        route()
        c.set_source_rgb(*C(col))
        c.set_line_width(thick)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.stroke()
        c.restore()
    oval(c, end_x, end_y, width*.31, width*.44, "416987")


def levee(c, storm=False, crack=False, sandbags=False):
    masonry = "5b6471" if storm else "a89c87"
    cap = "929096" if storm else "cfc0a6"
    box(c, -4, 530, 1928, 141, masonry, 2)
    for j in range(4):
        y = 544+j*36
        path(c, [(0, y), (1920, y)], cap, 2)
        for x in range(-40+(j%2)*58, 1930, 109):
            path(c, [(x, y), (x, y+36)], cap, 2)
    box(c, -4, 519, 1928, 20, cap, 2)
    if crack:
        points = [(1006, 520), (1025, 551), (1012, 569), (1044, 597), (1031, 619), (1063, 653)]
        path(c, points, "343e4d" if storm else "5e5249", 8)
        path(c, [(1012, 569), (985, 581), (978, 603)], "424958" if storm else "6d6052", 4)
    if sandbags:
        for j in range(2):
            for x in range(-15+j*22, 1940, 44):
                box(c, x, 501-j*13, 48, 15, ("958578", "b3a495")[(x//44+j)%2], 7)


def tent(c, x, y, w, storm=False):
    top = "a1917b" if storm else CREAM
    for dx in (12, w-14):
        path(c, [(x+dx, y-68), (x+dx, y)], "746b66", 6)
    poly(c, [(x-8, y-69), (x+w*.48, y-125), (x+w+8, y-69)],
         "785760" if storm else BRICK)
    for j in range(6):
        box(c, x+w*j/6, y-73, w/6, 17, top, 4)


NEUTRAL_COATS = ("63636a", "777479", "9d9487", "80746a", "574c4a", "aca39a", "67615a")
SKIN = ("b9866a", "d1a080", "e2b596", "a77a65")


def crowd_rows(c, seed, span, y_back, y_front, rows, per_row, height, detailed=False):
    """Draw from back to front with planted feet and a repeatable layout."""
    rng = random.Random(seed)
    left, right = span
    for row in range(rows):
        depth = row/max(1, rows-1)
        feet_y = y_back+(y_front-y_back)*depth
        pitch = (right-left)/per_row
        for j in range(per_row):
            x = left+(j+.5)*pitch+rng.uniform(-.32, .32)*pitch
            y = feet_y+rng.uniform(-1, 1)*height*.035
            h = height*(.65+.35*depth)*rng.uniform(.86, 1.13)
            coat, skin = rng.choice(NEUTRAL_COATS), rng.choice(SKIN)
            if detailed:
                oval(c, x, y, h*.21, h*.055, "3c434a")
                for side in (-1, 1):
                    path(c, [(x+side*h*.063, y-h*.42), (x+side*h*.088, y-h*.045)], "363d48", h*.109)
                    oval(c, x+side*h*.091, y-h*.022, h*.069, h*.031, "d2cdc2")
                    path(c, [(x+side*h*.116, y-h*.58), (x+side*h*.20, y-h*.41)], coat, h*.088)
                    oval(c, x+side*h*.20, y-h*.39, h*.043, h*.052, skin)
                box(c, x-h*.145, y-h*.686, h*.29, h*.33, coat, h*.087)
                oval(c, x, y-h*.819, h*.17, h*.178, "282b34")
                oval(c, x-h*.052, y-h*.821, h*.022, h*.02, CREAM)
                oval(c, x+h*.052, y-h*.821, h*.022, h*.02, CREAM)
                path(c, [(x-h*.04, y-h*.756), (x+h*.041, y-h*.756)], "c5b9ab", 1.7)
            else:
                path(c, [(x, y-h*.11), (x, y-h*.62)], coat, h*.30)
                c.new_path()
                ell(c, x, y-h*.77, h*.16, h*.17)
                c.set_source_rgb(*C("3d414a"))
                c.fill()


def river_crowd(c, seed=81):
    crowd_rows(c, seed, (28, 1889), 697, 813, 22, 120, 18)
    crowd_rows(c, seed+1, (22, 1898), 823, 883, 3, 33, 52, detailed=True)


def river_stage(c, lines, storm):
    for x in (1244, 1737):
        box(c, x, 370, 15, 318, "596271", 2)
        for y in range(393, 681, 30):
            path(c, [(x+1, y), (x+14, y+21)], "88888d", 2)
    poly(c, [(1213, 405), (1270, 342), (1730, 342), (1781, 405)],
         "695e6b" if storm else BRICK)
    box(c, 1211, 399, 570, 21, NAVY, 5)
    screen(c, 1329, 437, 337, 161, lines, "OWEN FEST",
           color="ffd28e" if storm else "ffedbc")
    for x in (1277, 1692):
        box(c, x, 559, 40, 104, "444b59", 5)
        oval(c, x+20, 590, 11, 11, "676877")
        oval(c, x+20, 630, 13, 13, "676877")
    poly(c, [(1244, 658), (1749, 658), (1807, 697), (1188, 697)],
         "857067" if storm else "b28b71")
    box(c, 1188, 694, 619, 35, NAVY, 4)
    for x in (1285, 1498, 1709):
        box(c, x-22, 409, 44, 17, GOLD, 5)
        if storm:
            halo(c, x, 475, 135, "ffbf67", .35)
            halo(c, x, 646, 114, "f5b46c", .13)


def park(c, lines, storm=False, crack=False, crowd=False, slide=True, sandbags=False, seed=81):
    gradient(c, 0, 0, 1920, 521, *("182741", "56647b") if storm else (SKY, "e3f1e2"))
    if not storm:
        clouds(c)
    for x, y, s in ((88, 409, .69), (322, 415, .88), (655, 411, .6),
                    (787, 423, .76), (1054, 421, .69), (1877, 414, .91)):
        tree(c, x, y, s, storm)
    waterline = 523 if storm else 447
    gradient(c, 0, 406, 1920, waterline-406, *("82705e", "a1846f") if storm else ("7cb8bc", "98cbd1"))
    if not storm:
        gradient(c, 0, 447, 1920, 79, "a6b97d", "9caa73")
    rng = random.Random(72)
    for _ in range(79):
        x, y = rng.uniform(-30, 1920), rng.uniform(407, waterline)
        length = rng.uniform(10, 77)
        path(c, [(x, y), (x+length, y-.8)], "b69c83" if storm else "a6d8dd", 2)
    gradient(c, 0, 632, 1920, 448, *("4b5b60", "344754") if storm else (GRASS, "a5be79"))
    poly(c, [(441, 669), (1477, 669), (1920, 1080), (0, 1080)], "637071" if storm else "d1c3a1")
    levee(c, storm, crack, sandbags)
    box(c, 196, 350, 394, 169, "696672" if storm else BRICK, 4)
    box(c, 182, 334, 425, 20, "aaa1a0" if storm else CREAM, 3)
    for x in (218, 329, 440, 534):
        arch_window(c, x, 388, 40, 108, "48596c" if storm else "85a9b5")
    if slide:
        oval(c, 835, 764, 227, 50, "575f6e" if storm else "89a898")
        oval(c, 835, 750, 218, 52, "8996a0" if storm else CREAM)
        oval(c, 835, 746, 200, 41, "537686" if storm else "85c9df")
        slide_tube(c, 477, 323, 887, 718, 76)
        for dx in (-62, -40, 29, 50):
            path(c, [(885, 738), (885+dx*.56, 714), (885+dx, 737)],
                 "9abcc7" if storm else "d1eff0", 3)
    tent(c, 53, 718, 176, storm)
    tent(c, 251, 734, 164, storm)
    tent(c, 989, 685, 161, storm)
    for x, y in ((25, 709), (430, 735), (1165, 718), (1847, 770)):
        path(c, [(x, y), (x, y-241)], "78808a" if storm else NAVY, 6)
        poly(c, [(x+4, y-232), (x+72, y-220), (x+5, y-194)], GOLD if storm else BRICK)
    river_stage(c, lines, storm)
    if crowd:
        river_crowd(c, seed)
    if storm:
        for x, y in ((292, 947), (480, 1017), (1308, 944), (1593, 1009), (104, 899)):
            oval(c, x, y, 75, 9, "778187")
            path(c, [(x-28, y), (x+22, y)], "aaa8a0", 2)
        rain(c, 0, 0, 1920, 1080, 861, seed=15, strength=.62)


@master
def river_park_day(c, lines="00:59", crack=False, slide=True, sandbags=False, crowd=False, seed=81):
    park(c, lines, crack=crack, slide=slide, sandbags=sandbags, crowd=crowd, seed=seed)


@master
def river_park_storm(c, lines="00:00", crack=True, slide=True, sandbags=False, crowd=True, seed=81):
    park(c, lines, storm=True, crack=crack, slide=slide, sandbags=sandbags, crowd=crowd, seed=seed)


def crown(c, x, y, scale, state):
    """Draw the cereal-box crown centered at x, with its base at y."""
    if state not in ("new", "crushed", "taped"):
        raise ValueError(f"Unknown crown state: {state}")
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    tall = state != "crushed"
    if tall:
        points = [(-125, -4), (-135, -91), (-81, -60), (-57, -119),
                  (-13, -71), (19, -135), (57, -71), (101, -109), (130, -6)]
    else:
        points = [(-130, -5), (-143, -53), (-82, -46), (-47, -77),
                  (-5, -43), (46, -67), (67, -30), (111, -53), (138, -8)]
    poly(c, points, "bd8955", "79553f")
    c.save()
    c.translate(0, -6)
    poly(c, points, "e8bd83", "936241")
    c.restore()
    if state == "crushed":
        path(c, [(-66, -78), (-58, -52), (-78, -34), (-66, -11)], "9c694f", 4)
        path(c, [(45, -68), (34, -46), (65, -30), (76, -11)], "9c694f", 4)
    elif state == "taped":
        for dx, dy, length in ((-102, -72, 35), (84, -79, 29), (91, -42, 24)):
            path(c, [(dx, dy), (dx+9, dy+length)], "a7845c", 20)
            path(c, [(dx, dy), (dx+9, dy+length)], "f4e5bb", 15)
    title = {"new": "MAYOR OWEN", "crushed": "MAYOR OW", "taped": "OWEN"}[state]
    label(c, title, 0, -19, 29 if tall else 26, "9d3962")
    label(c, title, 0, -21, 29 if tall else 26, "d85e91")
    rng = random.Random(8)
    limit = 106 if state != "taped" else 51
    for _ in range(76):
        px, py = rng.uniform(-limit, limit), rng.uniform(-42, -21)
        radius = rng.uniform(.6, 1.8)
        c.new_path()
        ell(c, px, py, radius, radius)
        c.set_source_rgb(*C(rng.choice(("f699bb", "df6393", "f9c3c9"))))
        c.fill()
    c.restore()


SET_NAMES = (
    "gym_night", "office", "office_night", "office_slide", "cityhall_steps",
    "home_kitchen", "home_kitchen_night", "owen_room", "cafeteria",
    "bus_stop_rain", "studio", "river_park_day", "river_park_storm",
)
