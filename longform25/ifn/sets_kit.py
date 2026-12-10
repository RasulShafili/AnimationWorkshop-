"""Reusable IFNation sets in world pixels. Treat cached bake images as read-only.

Stand marks are shoe contact points. Seats are cushion-top centers. Surfaces
are top edges, and hand points are suggested prop contacts. Coordinates are
shared by the drawing and blocking code.
"""
from functools import lru_cache
import math
import random

import cairo
from PIL import ImageFilter

import ifnlib as I

PX_PER_METRE = 560 / 2.1
W, H = 2400, 1350
FLOOR = 1120
PILE_RISE = 675
SEAT = round(.45 * PX_PER_METRE)
TABLE = round(.75 * PX_PER_METRE)
COUNTER = round(.90 * PX_PER_METRE)
TIMES = ("day", "dusk", "night")


def marks(stand, seats, tops, hands, door, floor=FLOOR):
    return dict(floor_y=floor, stand={key: (x, floor) for key, x in stand.items()},
                seats=seats, tops=tops, hands=hands, door_x=door)


MARKS = {
    "kitchen": marks(dict(left=310, mother=1170, child=1510, right=1810),
                     dict(chair=(1170, FLOOR-SEAT), spare=(2010, FLOOR-SEAT)),
                     dict(table=FLOOR-TABLE, counter=1000-COUNTER),
                     dict(calculator=(1325, 893), notice=(414, 660)), 2190),
    "bedroom": marks(dict(left=760, right=1510), dict(bed=(1110, 975), stool=(1870, FLOOR-SEAT)),
                     dict(desk=FLOOR-TABLE), dict(clock=(1740, 892)), 2170),
    "bakery": marks(dict(left=685, center=1050, seller=1480, right=1930),
                    dict(bench=(1010, FLOOR-SEAT)), dict(stand=FLOOR-210),
                    dict(cup=(1575, 868), jug=(1718, 858)), 1040),
    "bank": marks(dict(customer=830, teller=1510), dict(bench=(400, FLOOR-SEAT)),
                  dict(counter=FLOOR-COUNTER), dict(tray=(1215, 866)), 2030),
    "bike_shop": marks(dict(left=1030, right=1460), dict(stool=(1890, FLOOR-SEAT), display_saddle=(554, 809)),
                       dict(workbench=FLOOR-COUNTER), dict(bell=(1970, 833)), 2200),
    "grocery_checkout": marks(dict(left=950, center=1280, right=1760), dict(stool=(2020, FLOOR-SEAT)),
                              dict(belt=FLOOR-COUNTER), dict(milk=(729, 828)), 2160),
    "main_street": marks(dict(left=740, center=1130, right=1550), dict(bench=(470, FLOOR-SEAT)),
                         {}, dict(call_button=(2025, 775)), 1890),
    "warehouse": marks(dict(left=765, center=1200, right=1620), dict(bench=(375, FLOOR-SEAT)),
                       dict(workbench=FLOOR-COUNTER), dict(switch=(701, 785)), 550),
    "garage": marks(dict(left=820, center=1090, right=1760), dict(stool=(500, FLOOR-SEAT)),
                    dict(workbench=FLOOR-COUNTER), dict(wrench=(1910, 866)), 2200),
    "studio": marks(dict(left=975, right=1370), dict(sofa_left=(600, FLOOR-SEAT), sofa_right=(833, FLOOR-SEAT),
                                                      host=(1660, FLOOR-SEAT)),
                    dict(desk=FLOOR-TABLE), dict(mug=(1800, 881)), 2180),
    "car_interior": marks(dict(aisle=1200, outside=1826), dict(driver=(970, 977), passenger=(1405, 871)),
                          dict(dashboard=795), dict(wheel=(1124, 779), letter=(1150, 805)), 1780,
                          floor=1076),
    "car_exterior": marks(dict(left=520, right=1840), dict(bench=(470, FLOOR-SEAT),
                                                            driver=(1180, 838), passenger=(1050, 838)),
                          {}, dict(handle=(1215, 836)), 1310),
}
MARKS["car_interior"]["stand"]["outside"] = (1826, 882)
SETS = list(MARKS)

INK = "34334a"
CREAM = "fff3db"
WOOD = "cd986e"
WALNUT = "97634b"
TEAL = "3f9388"


def box(c, x, y, w, h, color, r=8):
    I.rrect(c, x, y, w, h, min(r, w/2, h/2))
    finish(c, color)


def oval(c, x, y, rx, ry, color):
    I.ell(c, x, y, rx, ry)
    finish(c, color)


def finish(c, color, width=3):
    rgb = I.C(color)
    I.fill_line(c, rgb, width, I.mix(rgb, I.C(INK), .44))


def poly(c, points, color):
    c.move_to(*points[0])
    for point in points[1:]:
        c.line_to(*point)
    c.close_path()
    finish(c, color)


def line(c, points, color, width=3):
    c.move_to(*points[0])
    for point in points[1:]:
        c.line_to(*point)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgb(*I.C(color))
    c.set_line_width(width)
    c.stroke()


def gradient(c, x, y, w, h, top, bottom):
    paint = cairo.LinearGradient(0, y, 0, y+h)
    paint.add_color_stop_rgb(0, *I.C(top))
    paint.add_color_stop_rgb(1, *I.C(bottom))
    c.rectangle(x, y, w, h)
    c.set_source(paint)
    c.fill()


def label(c, text, x, y, size=32, color=INK):
    c.select_font_face("Nunito", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    c.move_to(x-c.text_extents(text).x_advance/2, y)
    c.set_source_rgb(*I.C(color))
    c.show_text(text)


def halo(c, x, y, rx, ry, color, strength):
    c.save()
    c.translate(x, y)
    c.scale(rx, ry)
    paint = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    paint.add_color_stop_rgba(0, *I.C(color), strength)
    paint.add_color_stop_rgba(1, *I.C(color), 0)
    c.arc(0, 0, 1, 0, math.tau)
    c.set_source(paint)
    c.fill()
    c.restore()


def sky(c, x, y, w, h, tod):
    top, bottom = dict(day=("87c8ed", "e6f6f0"), dusk=("c7839d", "ffc58b"),
                       night=("141d48", "435481"))[tod]
    gradient(c, x, y, w, h, top, bottom)
    if tod != "day":
        oval(c, x+w*.79, y+h*.22, h*.065, h*.065, "ffe3aa" if tod == "dusk" else "c3d6f5")
    else:
        for u, v in ((.21, .37), (.70, .27)):
            for i in range(3):
                oval(c, x+w*u+i*w*.045, y+h*v-(i%2)*h*.04, w*.06, h*.043, "f5fcf7")


def room(c, wall, base, floor="d9ab80", seam=1000):
    gradient(c, 0, 0, W, seam, wall, base)
    gradient(c, 0, seam, W, H-seam, floor, "bd937f")
    for x in range(-600, 3001, 230):
        line(c, ((1200+(x-1200)*.65, seam), (x, H)), "b59078", 2)
    for y in (1040, 1100, 1190, 1310):
        line(c, ((0, y), (W, y)), "b59078", 2)
    box(c, -8, seam-27, W+16, 27, CREAM, 2)
    box(c, -8, 95, W+16, 16, base, 2)


def window(c, x, y, w, h, tod, trim=CREAM, lit=True):
    box(c, x-14, y-14, w+28, h+28, trim)
    sky(c, x, y, w, h, tod)
    if tod == "dusk" and lit:
        halo(c, x+w/2, y+h*.84, w*.48, h*.47, "ffd286", .48)
    box(c, x+w/2-6, y, 12, h, trim, 2)
    box(c, x, y+h*.57, w, 12, trim, 2)
    box(c, x-22, y+h, w+44, 17, trim)


def door(c, x, ground=1000, color="a77b60", glass=False):
    y = ground-560
    box(c, x-123, y-13, 246, 573, CREAM, 5)
    box(c, x-109, y, 218, 560, color, 5)
    box(c, x-85, y+28, 170, 305, "98c7cf" if glass else color, 5)
    box(c, x-85, y+370, 170, 158, color, 5)
    oval(c, x+75, y+349, 11, 11, "eab86d")


def shadow(c, x, y, w):
    halo(c, x, y, w, 25, "554050", .25)


def seat(c, x, y, ground=FLOOR, w=155, color=TEAL, back=True):
    shadow(c, x, ground, w*.78)
    for dx in (-w*.42, w*.32):
        box(c, x+dx, y-8, w*.09, ground-y+8, WALNUT, 3)
    if back:
        box(c, x-w*.49, y-164, w*.98, 166, WALNUT, 15)
        box(c, x-w*.43, y-157, w*.86, 127, color, 12)
        line(c, ((x-w*.34, y-142), (x+w*.34, y-142)), "d6b4a1", 2)
    box(c, x-w/2, y, w, 31, color, 11)


def table(c, x, y, w, ground=FLOOR, color=WOOD):
    shadow(c, x+w/2, ground, w*.62)
    for dx in (22, w-62):
        box(c, x+dx, y+12, 31, ground-y-12, WALNUT, 4)
    box(c, x+16, y+20, w-32, 47, WALNUT, 5)
    box(c, x, y, w, 26, color)


def cabinet(c, x, top, w, ground, color, count=3):
    box(c, x+10, top+14, w-20, ground-top-14, color, 5)
    bay = (w-30)/count
    for i in range(count):
        left = x+15+i*bay
        box(c, left, top+32, bay-9, ground-top-51, color, 6)
        box(c, left+bay*.39, top+52, bay*.20, 9, WALNUT, 4)
    box(c, x, top, w, 20, CREAM, 5)


def plant(c, x, y, s=1):
    for dx, dy, rx, color in ((-27, -67, 22, "579c74"), (29, -81, 24, "76af70"),
                               (0, -111, 22, "8ab47b"), (-13, -94, 17, "619e79")):
        line(c, ((x, y-34*s), (x+dx*s, y+dy*s)), "477e65", 4*s)
        oval(c, x+dx*s, y+dy*s, rx*s, 25*s, color)
    poly(c, [(x-37*s, y-49*s), (x+37*s, y-49*s), (x+26*s, y), (x-26*s, y)], "cb805f")
    box(c, x-41*s, y-53*s, 82*s, 13*s, "e39472", 4)


def cup(c, x, y, color="f7cf68", s=1):
    poly(c, [(x-15*s, y-38*s), (x+15*s, y-38*s), (x+11*s, y), (x-11*s, y)], color)
    oval(c, x, y-38*s, 15*s, 4*s, CREAM)


def books(c, x, y, palette=("e5987a", "80aba3", "eac56f", "b492af")):
    for i, color in enumerate(palette):
        h = (74, 58, 82, 66)[i%4]
        box(c, x+i*24, y-h, 23, h, color, 3)
        line(c, ((x+i*24+4, y-15), (x+i*24+18, y-15)), CREAM, 2)


def frame(c, x, y, w=140, h=130):
    box(c, x, y, w, h, WALNUT, 4)
    box(c, x+10, y+10, w-20, h-20, CREAM, 2)
    oval(c, x+w*.69, y+h*.35, w*.11, h*.11, "f1b969")
    poly(c, [(x+16, y+h-18), (x+w*.38, y+h*.37), (x+w*.57, y+h*.66),
             (x+w*.74, y+h*.52), (x+w-16, y+h-18)], "75a89c")


def clock(c, x, y):
    oval(c, x, y, 46, 46, WALNUT)
    oval(c, x, y, 38, 38, CREAM)
    for i in range(12):
        a = i*math.tau/12
        oval(c, x+32*math.sin(a), y-32*math.cos(a), 1.7, 1.7, INK)
    line(c, ((x-14, y-10), (x, y), (x+5, y-25)), INK, 4)


def pendant(c, x, y, tod):
    line(c, ((x, 0), (x, y-28)), INK, 5)
    poly(c, [(x-34, y-42), (x+34, y-42), (x+67, y), (x-67, y)], "bd8057")
    oval(c, x, y, 65, 12, "fff0b5" if tod == "night" else CREAM)


def rug(c, x, y, w, color):
    oval(c, x, y, w/2, 63, color)
    oval(c, x, y, w/2-30, 48, I_color(color, CREAM, .24))


def I_color(a, b, amount):
    return "".join(f"{round(v*255):02x}" for v in I.mix(I.C(a), I.C(b), amount))


def poster(c, x, y, w, h, title, color):
    box(c, x, y, w, h, CREAM, 3)
    box(c, x+7, y+7, w-14, h-14, color, 2)
    label(c, title, x+w/2, y+h*.36, min(w*.15, 24), CREAM)
    for dy, length in ((.53, .67), (.66, .54), (.78, .62)):
        line(c, ((x+w*.16, y+h*dy), (x+w*length, y+h*dy)), CREAM, 2)


def _kitchen(c, tod, opts):
    m = MARKS["kitchen"]
    room(c, "fff1d2", "eac8aa")
    for x in range(675, 1880, 85):
        for y in range(602, 760, 54):
            box(c, x, y, 85, 54, "f5e5d6", 1)
    window(c, 1160, 340, 445, 262, tod)
    door(c, m["door_x"], color="a98368")
    cabinet(c, 672, m["tops"]["counter"], 1210, 1000, "80a594", 6)
    for x in (678, 946, 1650):
        box(c, x, 420, 218, 178, "8aaf9c", 5)
        for dx in (12, 112):
            box(c, x+dx, 434, 94, 149, "a1beaa", 5)
            box(c, x+dx+69, 511, 8, 30, WALNUT, 4)
    box(c, 360, 424, 260, 576, "e6ede5", 23)
    line(c, ((365, 574), (615, 574)), "a2aaa5", 4)
    for y in (507, 607):
        box(c, 575, y, 13, 51, "afbdba", 6)
    box(c, 386, 623, 100, 79, "efa6bc", 3)
    label(c, "FINAL", 436, 650, 20)
    label(c, "NOTICE", 436, 678, 20)
    oval(c, 435, 626, 8, 8, "cc7568")
    box(c, 1330, 746, 148, 22, "9cacaa", 8)
    line(c, ((1407, 750), (1407, 712), (1438, 712), (1438, 725)), "758b91", 8)
    plant(c, 1785, 760, .62)
    for dx, h in ((0, 54), (42, 70), (89, 46)):
        box(c, 920+dx, 760-h, 37, h, "dba56c", 6)
        box(c, 917+dx, 755-h, 43, 10, CREAM, 3)
    # Each small appliance and dish rests on the counter.
    y = m["tops"]["counter"]
    box(c, 688, y-54, 105, 54, "b7aa9e", 11)
    line(c, ((709,y-46),(771,y-46)), "777382", 4)
    box(c, 800, y-22, 49, 22, "bb765e", 5)
    for i in range(4):
        oval(c, 1509+i*13, y-30, 14, 29, ("e9dfc8", "acbfb2")[i%2])
    box(c, 1490, y-18, 89, 18, "969fa2", 4)
    for x in (1502, 1522, 1542, 1562):
        line(c, ((x,y-18),(x,y)), "606d75", 3)
    for x, dy, color in ((1630,29,"db9863"), (1651,38,"c77b69"), (1671,25,"d8b667")):
        oval(c, x, y-dy, 13, 13, color)
    poly(c, [(1611,y-22),(1690,y-22),(1676,y),(1625,y)], "a0869e")
    poster(c, 1914, 499, 111, 153, "JUNE", "967755")
    for x, yy, color in ((517,649,"c4786c"), (548,704,"7d9e8d"), (412,760,"c7a05e"),
                         (451,785,"9b87a5"), (489,752,"93a996")):
        oval(c, x, yy, 10, 8, color)
    box(c, 1727, y-37, 28, 37, "d0af7e", 5)
    if opts.get("pendant", True):
        clock(c, 1075, 316)
        pendant(c, 1210, 420, tod)
    for point in m["seats"].values():
        seat(c, *point, color="c87f60")
    if opts.get("table", True):
        kitchen_table(c)


def kitchen_table(c, tod="day"):
    """Foreground table pass for a character seated behind the table."""
    if tod == "night":
        c.push_group()
    y = MARKS["kitchen"]["tops"]["table"]
    table(c, 944, y, 487)
    poly(c, [(997,y), (1069,y), (1090,y-24), (1016,y-24)], CREAM)
    poly(c, [(1080,y-2), (1143,y-2), (1156,y-16), (1102,y-16)], "edb9b8")
    box(c, 1289, y-38, 72, 38, "545668", 5)
    box(c, 1297, y-34, 56, 8, "b8d4be", 2)
    for dx in range(1300, 1352, 12):
        box(c, dx, y-19, 7, 8, "9ea1aa", 1)
    if tod == "night":
        mask = c.pop_group()
        c.set_source(mask)
        c.paint()
        c.set_source_rgba(*I.C("272e54"), .34)
        c.mask(mask)


def _bedroom(c, tod, opts):
    m = MARKS["bedroom"]
    room(c, "eee3f7", "cbbfdd", "d9b391")
    window(c, 485, 386, 430, 315, tod)
    for x in (448, 874):
        poly(c, [(x, 363),(x+85,363),(x+60,520),(x+88,722),(x,722)], "9c91c7")
    line(c, ((427, 363), (984, 363)), WALNUT, 10)
    door(c, m["door_x"], color="a79cc5")
    poster(c, 1050, 332, 143, 131, "SPACE", "6d7494")
    poster(c, 1230, 368, 151, 108, "SKATE", "997288")
    box(c, 151, 695, 201, 305, "a47966", 7)
    for y in (785, 879, 975):
        box(c, 162, y-73, 179, 73, "785c61", 4)
        books(c, 176, y)
        box(c, 162, y, 179, 9, WOOD, 2)
    toy_y = 1067
    box(c, 552, toy_y-49, 109, 49, "af8da9", 7)
    box(c, 541, toy_y-54, 130, 14, "bca0b5", 4)
    for x, y, color in ((594, 1106, "d2916a"), (632, 1106, "90a895"), (611, 1085, "c9a85e")):
        box(c, x, y, 21, 20, color, 3)
    oval(c, 700, 1101, 20, 19, "cb907b")
    frame(c, 1130, 492, 172, 145)
    frame(c, 1340, 530, 105, 115)
    rug(c, 1100, 1150, 950, "c492a6")
    shadow(c, 1100, FLOOR, 390)
    box(c, 810, 797, 86, FLOOR-797, WALNUT, 10)
    box(c, 820, 810, 210, 213, "8f83bd", 20)
    for x in (954, 1430):
        box(c, x, 1023, 37, FLOOR-1023, WALNUT, 5)
    box(c, 836, 1007, 650, 58, WALNUT, 10)
    box(c, 843, m["seats"]["bed"][1], 638, 63, CREAM, 19)
    box(c, 859, 944, 164, 48, "f4e2ce", 19)
    box(c, 1033, 975, 448, 70, "7e9fc7", 14)
    for x in range(1058, 1470, 48):
        line(c, ((x, 983), (x, 1034)), "a6bbda", 2)
    table(c, 1610, m["tops"]["desk"], 370)
    books(c, 1810, 920)
    box(c, 1684, 874, 112, 46, "494759", 7)
    label(c, "6:00", 1740, 907, 31, "c4ebc1")
    box(c, 1622, 908, 48, 12, WALNUT, 4)
    line(c, ((1647, 909), (1647, 798)), WALNUT, 6)
    poly(c, [(1614, 770), (1680, 770), (1696, 810), (1598, 810)], "edc484")
    seat(c, *m["seats"]["stool"], w=135, color="9c81b7", back=False)
    plant(c, 400, 1043, 1.15)


def pavement(c, tod):
    sky(c, 0, 0, W, 1020, tod)
    gradient(c, 0, 988, W, 184, "e9cdb3", "c9ad9e")
    for x in range(40, W, 228):
        line(c, ((x, 988), (x-32, 1160)), "ba9d91")
    box(c, 0, 1157, W, 20, "b59e92", 1)
    gradient(c, 0, 1177, W, H-1177, "8e9ba5", "7e8593")
    for x in range(-110, W, 385):
        box(c, x, 1288, 200, 9, "e2ce9d", 2)


def facade(c, x, w, name, wall, awning, tod, ground=988):
    box(c, x, 260, w, ground-260, wall, 8)
    for y in (290, 405, 952):
        box(c, x-9, y, w+18, 15, I_color(wall, CREAM, .32), 2)
    box(c, x+28, 318, w-56, 72, awning, 9)
    label(c, name, x+w/2, 368, min(43, w/12), CREAM)
    door(c, x+w*.5, ground, awning, True)
    ww = (w-305)/2
    for wx in (x+18, x+w-ww-18):
        window(c, wx, 605, ww, 291, tod)
        for i in range(7):
            sx = wx-20+i*(ww+40)/7
            sw = (ww+40)/7
            poly(c, [(sx, 542),(sx+sw,542),(sx+sw+4,603),(sx-4,603)],
                 awning if i%2==0 else CREAM)


def streetlamp(c, x, y):
    box(c, x-28, y-15, 56, 15, "555668", 3)
    box(c, x-7, y-549, 14, 549, "6a6977", 4)
    line(c, ((x, y-546), (x+46, y-546), (x+68, y-526)), "58576b", 11)
    poly(c, [(x+32,y-523),(x+94,y-523),(x+85,y-478),(x+41,y-478)], "f8ce87")


def lemonade(c):
    y = MARKS["bakery"]["tops"]["stand"]
    table(c, 1278, y, 493, color="eac25f")
    box(c, 1306, y+31, 437, 130, "f5d983", 8)
    box(c, 1332, y+60, 385, 67, CREAM, 8)
    label(c, "LEMONADE 50¢", 1525, y+107, 44, "975a3c")
    for x in (1575, 1619):
        cup(c, x, y)
    box(c, 1688, y-82, 63, 82, "ffe191", 15)
    oval(c, 1719, y-81, 29, 8, CREAM)
    line(c, ((1751,y-61),(1766,y-59),(1766,y-30),(1751,y-27)), "b38a48", 6)
    oval(c, 1313, y-10, 17, 10, "eab744")
    oval(c, 1343, y-13, 19, 13, "f8cd50")


def _bakery(c, tod, opts):
    pavement(c, tod)
    facade(c, -230, 725, "ELM BOOKS", "c2b4c9", "817493", tod)
    facade(c, 520, 1040, opts.get("sign", "ALVAREZ BAKERY"), "edae93", "ac5b56", tod)
    facade(c, 1585, 890, "FLORIST", "c5cdb3", "6e8d72", tod)
    for x in (621, 705, 797, 1174, 1246, 1331):
        oval(c, x, 874, 34, 22, "d79b59")
        line(c, ((x-8, 860), (x+7, 874)), "efc490", 4)
    plant(c, 566, 1042, .96)
    plant(c, 1815, 1047, 1.14)
    plant(c, 2120, 1047, .8)
    streetlamp(c, 2270, FLOOR)
    if opts.get("bench", True):
        seat(c, *MARKS["bakery"]["seats"]["bench"], w=233, color="cb946f", back=False)
    if opts.get("spring", False):
        for x in (569, 1840):
            for dx, dy in ((-37, -94), (-8, -134), (25, -112), (41, -76)):
                line(c, ((x, 1015), (x+dx, 1042+dy)), "638463", 4)
                oval(c, x+dx, 1042+dy, 13, 10, "eaa1b6")
    if opts.get("stand", True):
        lemonade(c)


def _main_street(c, tod, opts):
    pavement(c, tod)
    for x, w, name, wall, trim in (
        (-188, 733, "ELM BOOKS", "c2bad4", "897198"),
        (575, 850, "PINEWOOD MARKET", "ebc991", "9c7356"),
        (1450, 880, "BOWLING", "bfcbd9", "5b788d"),
    ):
        facade(c, x, w, name, wall, trim, tod)
    seat(c, *MARKS["main_street"]["seats"]["bench"], w=259, color="b28a65")
    streetlamp(c, 120, FLOOR)
    streetlamp(c, 2040, FLOOR)
    for x, s in ((653, 1.0), (1460, 1.23), (2315, .93)):
        plant(c, x, 1075, s)
    box(c, 2180, 976, 66, 119, "779384", 9)
    box(c, 2175, 974, 76, 16, "648071", 4)


def _bank(c, tod, opts):
    m = MARKS["bank"]
    room(c, "eef2e8", "bdc9be", "d5ccbe")
    for x in (231, 652, 1825, 2230):
        box(c, x, 130, 52, 870, "dce5d9", 4)
        box(c, x-17, 968, 86, 32, CREAM, 5)
    window(c, 310, 386, 294, 320, tod)
    door(c, m["door_x"], color="698c82", glass=True)
    box(c, 985, 287, 752, 97, "558578", 13)
    label(c, "PINEWOOD BANK", 1361, 354, 60, CREAM)
    for x in (980, 1380):
        box(c, x, 485, 381, 355, "526e6e", 8)
        box(c, x+12, 497, 356, 330, "b8dadd", 6)
        line(c, ((x+40, 612), (x+140, 512)), "dfede4", 4)
        box(c, x+138, 779, 117, 58, "7f9da2", 12)
    clock(c, 780, 422)
    plant(c, 683, FLOOR, 1.24)
    rug(c, 1130, 1170, 1110, "89a69b")
    seat(c, *m["seats"]["bench"], w=245)
    for x, y, title, color in ((118, 545, "SAVE", "728d81"), (1878, 555, "HOURS", "8b846f"),
                                (731, 535, "PLAN", "98847e")):
        poster(c, x, y, 100, 135, title, color)
    table(c, 119, 831, 129, ground=1000, color="a08d76")
    for i, color in enumerate(("78988b", "b79d86", "958fa6")):
        box(c, 136+i*29, 771+i*4, 28, 60-i*4, color, 3)
        box(c, 140+i*29, 787+i*4, 18, 8, CREAM, 2)
    box(c, 130, 807, 99, 24, "aea99a", 3)
    for x, y in ((408, 1254), (656, 1198), (890, 1142)):
        oval(c, x, y-3, 27, 8, "868f91")
        line(c, ((x,y-10),(x,y-115)), "777e83", 8)
        oval(c, x, y-117, 9, 8, "b0b2ae")
    for x, y, nx, ny in ((408, 1254, 656, 1198), (656, 1198, 890, 1142)):
        c.move_to(x, y-110)
        c.curve_to(x+80, y-65, nx-55, ny-77, nx, ny-110)
        c.set_source_rgb(*I.C("92545e"))
        c.set_line_width(7)
        c.stroke()
    plant(c, 2291, 1040, .9)
    if opts.get("counter", True):
        bank_counter(c)


def bank_counter(c):
    y = MARKS["bank"]["tops"]["counter"]
    cabinet(c, 963, y, 822, FLOOR, "9d8064", 3)
    box(c, 1175, y-13, 80, 13, "879d9b", 5)
    box(c, 1633, y-52, 102, 52, "728487", 6)
    label(c, "NEXT", 1683, y-17, 23, CREAM)
    box(c, 1562, y-56, 63, 56, "aaa9a0", 8)
    box(c, 1571, y-48, 37, 19, "5f7070", 5)
    for x in (1570, 1583, 1596, 1609):
        box(c, x, y-21, 8, 9, "777984", 2)
    # Tethered customer pen across the near edge.
    line(c, ((1275,y-1),(1284,y+7),(1294,y+7),(1306,y-2)), "565b67", 2)
    line(c, ((1306,y-2),(1327,y-9)), "485261", 5)
    cup(c, 1010, y, "79aa9b", .75)


def bicycle(c, x, ground, s=1, color="c95655"):
    c.save()
    c.translate(x, ground)
    c.scale(s, s)
    for wx in (-124, 124):
        oval(c, wx, -64, 63, 63, "3a3d49")
        oval(c, wx, -64, 52, 52, "d9dfd8")
        for i in range(8):
            a = i*math.tau/8
            line(c, ((wx,-64),(wx+49*math.cos(a),-64+49*math.sin(a))), "98a4a5", 2)
        oval(c, wx, -64, 7, 7, "6f7984")
    line(c, ((-124,-64),(-38,-166),(13,-67),(-124,-64),(-38,-166),(82,-155),
             (13,-67),(34,-66)), color, 9)
    line(c, ((124,-64),(82,-155),(68,-203),(91,-212)), "515b65", 9)
    line(c, ((-37,-167),(-46,-189)), "515b65", 6)
    box(c, -67, -195, 51, 11, "55515e", 5)
    c.restore()


def helicopter(c, x, y, s=1, tod="day", rotor_t=0., door_open=True, rider=None):
    """Draw a 12 m helicopter and return its doorway sill in world pixels.

    The sill is (x, y). An optional rider(c, x, y, s) draws in world
    coordinates at the open sill, before the foreground door trim.
    """
    unit = s * (12 * PX_PER_METRE / 800)
    hull, stripe, glass = {
        "day": ("f5efe3", "b64946", "7bb8cc"),
        "dusk": ("e8c4b2", "a34b54", "8789ad"),
        "night": ("a3aec7", "8c526f", "48597d"),
    }[tod]
    metal = "414657"
    c.save()
    c.translate(x, y)
    c.scale(unit, unit)

    for dy, color in ((-4, "69717e"), (8, metal)):
        for sx in (-151, 88):
            line(c, ((sx+18, 7+dy), (sx, 39+dy)), color, 7)
        line(c, ((-212, 26+dy), (-200, 38+dy), (-185, 39+dy),
                 (146, 39+dy)), color, 8)

    poly(c, ((111, -90), (500, -65), (523, -49), (498, -38), (113, -32)), hull)
    poly(c, ((445, -62), (480, -121), (516, -125), (504, -55)), stripe)
    poly(c, ((339, -57), (446, -45), (387, -36), (323, -45)), hull)
    line(c, ((152, -57), (498, -48)), stripe, 6)
    tail_x, tail_y = 510, -68
    c.set_source_rgba(*I.C(metal), .18)
    c.arc(tail_x, tail_y, 40, 0, math.tau)
    c.fill()
    tail_angle = rotor_t * 31
    for i in range(3):
        a = tail_angle + i * math.tau / 3
        line(c, ((tail_x, tail_y),
                 (tail_x+38*math.cos(a), tail_y+38*math.sin(a))), metal, 4)
    oval(c, tail_x, tail_y, 7, 7, "d7dce1")
    oval(c, 501, -124, 6, 4, "ff7467")

    c.move_to(-246, -45)
    c.curve_to(-230, -89, -179, -119, -121, -125)
    c.curve_to(-58, -136, 86, -137, 135, -108)
    c.curve_to(171, -89, 176, -37, 146, -10)
    c.curve_to(116, 17, -174, 20, -225, 0)
    c.curve_to(-247, -10, -255, -25, -246, -45)
    c.close_path()
    finish(c, hull)
    poly(c, ((-241, -29), (-69, -26), (112, -26), (161, -36),
             (153, -20), (115, -11), (-197, -10), (-237, -15)), stripe)

    c.move_to(-236, -52)
    c.curve_to(-215, -86, -171, -110, -121, -115)
    c.line_to(-82, -115)
    c.line_to(-108, -57)
    c.line_to(-144, -42)
    c.line_to(-241, -42)
    c.close_path()
    finish(c, glass)
    line(c, ((-207, -56), (-172, -82), (-135, -96)), "c6e8e9", 5)
    line(c, ((-152, -108), (-173, -44)), hull, 5)
    box(c, 65, -111, 76, 63, glass, 16)
    line(c, ((79, -96), (114, -96)), "c6e8e9", 4)
    box(c, -60, -119, 120, 119, "313242" if door_open else hull, 12)
    if door_open:
        box(c, 18, -68, 30, 47, "55566a", 7)
        line(c, ((-48, -107), (-48, -7)), "848694", 3)
        # The sliding door stacks against the cabin behind the opening.
        box(c, 61, -117, 91, 112, hull, 10)
        box(c, 71, -107, 70, 54, glass, 9)
        line(c, ((76, -23), (138, -23)), stripe, 11)
        box(c, 119, -43, 21, 6, metal, 3)
        line(c, ((-62, -122), (153, -122)), metal, 3)
    else:
        box(c, -48, -107, 96, 54, glass, 11)
        line(c, ((-54, -23), (54, -23)), stripe, 11)
        box(c, 26, -43, 20, 6, metal, 3)

    oval(c, -232, -25, 9, 6, "fff2a0")
    oval(c, 149, -43, 6, 5, "92ecc1")
    box(c, -105, -145, 148, 19, metal, 8)
    for vx in (-90, -78, -66, -54):
        line(c, ((vx, -140), (vx-4, -133)), "9aa6af", 3)
    line(c, ((-28, -144), (-28, -165)), metal, 8)

    # Foreshortened sweep with translucent blades advancing inside the disk.
    rotor_x, rotor_y = -28, -165
    for rx, ry, alpha in ((365, 20, .16), (344, 12, .13)):
        I.ell(c, rotor_x, rotor_y, rx, ry)
        c.set_source_rgba(*I.C(metal), alpha)
        c.fill()
    for i in range(4):
        a = rotor_t * 19 + i * math.pi / 2
        dx, dy = math.cos(a), math.sin(a)
        I.ell(c, rotor_x+dx*210, rotor_y+dy*11, 153*abs(dx)+10, 2+2*abs(dy))
        c.set_source_rgba(*I.C(metal), .34)
        c.fill()
    oval(c, rotor_x, rotor_y, 15, 6, "757b89")
    c.restore()
    if door_open and rider is not None:
        rider(c, x, y, s)
    if door_open:
        line(c, ((x-60*unit, y), (x+60*unit, y)), "666776", 5*unit)
    return x, y


def crowd_layers(c, x0, x1, floor_y, rows=3, seed=0, tod="day", mood="cheer", t=0.):
    """Draw a seeded crowd from back to front; floor_y anchors the nearest row."""
    if x1 <= x0:
        return
    rnd = random.Random(seed)
    tops = ("b96554", "bd8a42", "688958", "a86582", "a78165", "795861")
    heads = ("1b1820", "1f1a22", "241f27")   # house look: every head a glossy black ball
    hair = (None, "bun", "curly", "braids", "long", "buns", "cap", "beanie")
    hair_colors = ("563624", "815337", "4a3740", "ab865f")
    light = {"day": "e4dbd4", "dusk": "d5abb5", "night": "8e9ebd"}[tod]
    emo, arm, mouth = {
        "cheer": ("happy", 2.37, .48),
        "shock": ("shock", 1.8, .64),
        "sad": ("sad", .55, 0.),
    }[mood]
    # Reserve foreground faces first, then draw the accepted rows in reverse.
    faces, layers = [], []
    count = max(1, round((x1-x0)/208))
    gap = (x1-x0)/count
    for row in range(rows):
        depth = .88**row
        y = floor_y - 76*row
        fade = min(.54, .16*row + (0 if tod == "day" else .10))
        people = []
        for i in range(count):
            x = x0 + gap*(i + (.72 if row % 2 else .28) + rnd.uniform(-.07, .07))
            height = rnd.choice((235, 322, 343, 365, 381)) * depth
            r = .19 * height
            hy = y - .85 * height
            if any(math.hypot(x-fx, hy-fy) < r+fr+9 for fx, fy, fr in faces):
                continue
            faces.append((x, hy, r))
            colors = [I_color(rnd.choice(palette), light, fade * (.3 if palette is heads else 1))
                      for palette in (tops, heads, hair_colors)]
            person = I.Ch("CROWD", colors[0], head=colors[1],
                          hair=rnd.choice(hair), hair_col=colors[2],
                          pants=I_color("2b2b41", light, fade))
            phase = rnd.uniform(0, math.tau)
            side = rnd.choice(("l", "r", "both"))
            pose = dict(emo=emo, mouth=mouth, look=(rnd.uniform(-.4, .4), .2 if mood == "sad" else -.7))
            people.append((x, y, height, person, pose, phase, side))
        layers.append(people)
    for people in reversed(layers):
        for x, y, height, person, pose, phase, side in people:
            wave = .18 * math.sin(5*t + phase)
            if side in ("l", "both"):
                pose["la"] = (-arm-wave, -.4)
            if side in ("r", "both"):
                pose["ra"] = (arm+wave, .4)
            I.draw_char(c, person, x, y, height, pose, t + phase)


def _bike_shop(c, tod, opts):
    m = MARKS["bike_shop"]
    room(c, "eaf5f3", "bed8d1", "c9c0ad")
    window(c, 305, 426, 575, 378, tod)
    door(c, m["door_x"], color="508880", glass=True)
    box(c, 939, 343, 907, 83, "4e8e84", 8)
    label(c, "PINEWOOD BIKES", 1392, 402, 60, CREAM)
    for x, color in zip((960, 1150, 1340, 1530, 1720),
                        ("ce7865", "d1ac61", "7a9b88", "a482a0", "788a9f")):
        bicycle(c, x, 675, .47, color)
        box(c, x-8, 675, 45, 26, CREAM, 2)
        label(c, "$480", x+14, 694, 13)
    box(c, 852, 673, 952, 15, "777f82", 4)
    for x in (866, 1290, 1730):
        line(c, ((x,687),(x-21,711)), "666e73", 6)
    for x in (183, 251):
        oval(c, x, 986, 48, 67, "474a56")
        oval(c, x, 986, 31, 48, "b9ccc0")
    box(c, 114, 1049, 214, 20, WALNUT, 4)
    box(c, 1715, 468, 342, 335, "e1b88b", 6)
    for y in range(486, 790, 23):
        for x in range(1737, 2040, 23):
            oval(c, x, y, 2, 2, "9c806c")
    for x, color in ((1778, "d38461"), (1853, "688d9e"), (1931, "c39754")):
        oval(c, x, 529, 13, 13, color)
        line(c, ((x, 538), (x, 614)), color, 10)
    for x, color in ((1750, "cb746b"), (1860, "79979e"), (1970, "dcbb70")):
        oval(c, x, 727, 34, 28, color)
        box(c, x-29, 746, 58, 6, color, 3)
    box(c, 350, 1004, 516, 116, "9ba4a6", 10)
    bicycle(c, 600, 1004)
    box(c, 699, 753, 158, 54, CREAM, 5)
    label(c, opts.get("price", "$2,000"), 778, 791, 36, "ae514c")
    table(c, 1693, m["tops"]["workbench"], 384)
    for x, yy, color in ((1710, 869, "99778a"), (1755, 870, "b99460"), (1800, 873, "647f87")):
        line(c, ((x, yy), (x+27, yy+3)), "69717c", 5)
        line(c, ((x, yy), (x+11, yy+1)), color, 8)
    oval(c, 1970, 853, 26, 22, "a9b5ba")
    box(c, 1926, 869, 76, 11, "748490", 4)
    seat(c, *m["seats"]["stool"], w=126, color="d5a060", back=False)
    plant(c, 173, 1000)


def _grocery_checkout(c, tod, opts):
    m = MARKS["grocery_checkout"]
    room(c, "f7f2dd", "d6d9b9", "c9d2c6")
    door(c, m["door_x"], color="7b9e89", glass=True)
    # Narrow shelving ends recede behind the full-height aisles.
    for x, y, w in ((335, 328, 170), (740, 361, 143), (1120, 322, 162), (1510, 358, 151)):
        poly(c, [(x,y+23),(x+44,y),(x+w+46,y),(x+w,y+23),(x+w,1000),(x,1000)], "bbaa98")
        box(c, x, y+23, w, 977-y, "dfd4b3", 3)
        for shelf in (y+92, y+147):
            for dx in range(12, w-25, 30):
                box(c, x+dx, shelf-27, 20, 27, ("a795a3","a2ae8d","c9a589")[(dx//30)%3], 3)
            box(c, x, shelf, w, 6, WALNUT, 2)
    for i, x in enumerate((220, 647, 1074, 1501)):
        box(c, x, 484, 405, 516, "e4c9a9", 7)
        box(c, x+5, 495, 395, 53, ("8f9e6c","86a797","c9906c","9d92ac")[i], 5)
        label(c, ("PANTRY","BREAKFAST","BAKING","TEA")[i], x+201, 534, 34, CREAM)
        for y in (674, 803, 932):
            for j in range(7):
                h = (48, 65, 54)[(i+j)%3]
                color = ("d48773","e7bb67","7fa69f","b39bc0")[(i+j)%4]
                box(c, x+21+j*52, y-h, 39, h, color, 4)
                box(c, x+24+j*52, y-29, 33, 12, CREAM, 2)
            box(c, x+12, y, 381, 16, WALNUT, 3)
    for x in (500, 1300):
        box(c, x, 263, 327, 19, CREAM, 8)
    y = m["tops"]["belt"]
    cabinet(c, 274, y, 569, FLOOR, "799794")
    box(c, 290, y-8, 538, 14, "686c76", 4)
    box(c, 340, y-60, 115, 52, "535a69", 11)
    box(c, 353, y-90, 88, 35, "81aaa3", 5)
    poly(c, [(690,y-8),(690,y-74),(710,y-102),(745,y-102),(768,y-75),(768,y-8)], CREAM)
    box(c, 693, y-57, 72, 25, "96bfc9", 4)
    label(c, "MILK", 729, y-39, 17)
    poly(c, [(295,y-3),(818,y-3),(800,y+20),(301,y+20)], "505761")
    for x in (346, 459, 572, 685, 778):
        line(c, ((x,y),(x-8,y+17)), "6c7379", 2)
    box(c, 491, y-47, 63, 47, "393b48", 7)
    box(c, 499, y-41, 47, 16, "a8c1a8", 3)
    for x in (505, 520, 535):
        box(c, x, y-18, 7, 7, "b6a4ae", 2)
    # Cart wheels sit on the foreground floor.
    for x in (101, 227):
        oval(c, x, 1177, 13, 13, "4f5460")
    line(c, ((101,1173),(124,1113),(222,1113),(227,1173),(101,1173)), "777f87", 6)
    poly(c, [(56,1033),(250,1033),(222,1118),(123,1118)], "b6c3bc")
    for x in (103, 135, 167, 200, 230):
        line(c, ((x,1038),(125+(x-103)*.72,1112)), "7e9290", 3)
    line(c, ((74,1058),(241,1058)), "7e9290", 3)
    line(c, ((251,1034),(271,1004),(291,1004)), "a7656d", 7)
    for i in range(4):
        base = 1136 - i*16
        poly(c, [(2186,base-42),(2317,base-42),(2301,base),(2200,base)], "a8666b")
        line(c, ((2190,base-35),(2311,base-35)), "cf9a96", 4)
    box(c, 1823, 813, 87, 234, "c2a783", 6)
    for y in (884, 956, 1028):
        for x in (1831, 1867):
            box(c, x, y-41, 31, 41, "9b8da2" if x==1831 else "d6a56d", 3)
        box(c, 1825, y, 83, 8, WALNUT, 2)
    seat(c, *m["seats"]["stool"], w=129, back=False)
    box(c, 1930, 727, 48, 393, "9a9a80", 6)
    box(c, 1908, 711, 92, 58, "cd9e55", 9)
    label(c, "04", 1954, 751, 30, CREAM)


def pile_crest(amount):
    """Return the support height for actors on the mound between x=1050 and x=1330."""
    return MARKS["warehouse"]["floor_y"] - PILE_RISE * min(1, max(0, amount))


def penny_pile(c, amount):
    """A deterministic coin mound. Returns its flat crest height."""
    amount = min(1, max(0, amount))
    if not amount:
        return FLOOR
    base = FLOOR
    crest = pile_crest(amount)
    left, right = 625-220*amount, 1760+230*amount
    c.move_to(left, base)
    c.curve_to(left+290, base-75*amount, 896, crest, 1050, crest)
    c.line_to(1330, crest)
    c.curve_to(1500, crest, right-280, base-53*amount, right, base)
    c.close_path()
    paint = cairo.LinearGradient(0, crest, 0, base)
    paint.add_color_stop_rgb(0, *I.C("ebb072"))
    paint.add_color_stop_rgb(1, *I.C("a05b45"))
    c.set_source(paint)
    c.fill_preserve()
    c.save()
    c.clip()
    rng = random.Random(131)
    for _ in range(round(2400*amount)):
        x = rng.uniform(left, right)
        y = rng.uniform(crest+4, base)
        r = rng.uniform(5, 12)
        oval(c, x, y, r, .46*r, rng.choice(("c98251", "d8955d", "efb278", "b96d48")))
    c.restore()
    return crest


def _warehouse(c, tod, opts):
    m = MARKS["warehouse"]
    room(c, "cad1d8", "a5afb6", "afa9a1")
    for x in (125, 737, 1650, 2260):
        box(c, x, 118, 34, 882, "818c98", 3)
        for y in (188, 507, 866):
            oval(c, x+17, y, 6, 6, "c2c9cc")
    for y in (236, 467, 689):
        line(c, ((0, y), (W, y)), "949fa9", 3)
    box(c, 306, 438, 488, 562, "6c7683", 5)
    if opts.get("open_door", False):
        sky(c, 319, 452, 462, 548, tod)
    else:
        for y in range(452, 990, 33):
            box(c, 319, y, 462, 31, "8999a2", 2)
    box(c, 661, 751, 80, 68, "bec4b8", 8)
    oval(c, 701, 785, 12, 12, "d38467")
    window(c, 1740, 356, 386, 229, tod)
    box(c, 812, 602, 217, 86, "d9b277", 7)
    label(c, "LOADING BAY", 921, 654, 25)
    box(c, 132, 786, 102, 121, "aa817d", 9)
    box(c, 148, 808, 70, 67, "b1c2c5", 5)
    label(c, "HOSE", 183, 893, 18, CREAM)
    for x, y, w, h in ((2010, 850, 162, 150),(2160, 879, 132, 121),(2040, 742, 123, 108)):
        box(c, x, y, w, h, "b88b65", 4)
        line(c, ((x+6,y+7),(x+w-6,y+h-7)), "9a705a", 13)
        box(c, x+12, y+12, 51, 22, CREAM, 2)
    table(c, 1790, m["tops"]["workbench"], 200)
    cup(c, 1954, 880, "aa875f")
    pendant(c, opts.get("lamp_x", 1200), 335, tod)
    seat(c, *m["seats"]["bench"], w=192, color="b69471")
    penny_pile(c, opts.get("pile", 0))


def piggy(c, x, y, s=1):
    """Ceramic pig with its feet at y."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    line(c, ((-66,-45),(-87,-55),(-91,-70),(-79,-76),(-71,-66)), "a76077", 5)
    for dx in (-44, 26):
        box(c, dx, -34, 23, 34, "d982a2", 7)
    oval(c, 0, -59, 75, 49, "ed9db4")
    poly(c, [(17,-99),(31,-129),(48,-95)], "e38aa7")
    oval(c, 68, -57, 20, 15, "df87a3")
    for dx in (62, 74):
        oval(c, dx, -57, 2.6, 4.8, "8b526e")
    oval(c, 44, -77, 4, 5, "69445a")
    line(c, ((-20,-103),(3,-103)), "975773", 4)
    oval(c, -26, -80, 24, 9, "f9bfd0")
    c.restore()


def _garage(c, tod, opts):
    m = MARKS["garage"]
    room(c, "eff0e6", "bdc6bc", "b8beb8")
    box(c, 187, 340, 1176, 660, "889b9b", 9)
    for y in range(363, 973, 65):
        box(c, 210, y, 1130, 61, "a9b9b7", 3)
    for x in range(250, 1280, 218):
        box(c, x, 435, 188, 53, "cfe0dc", 5)
    door(c, m["door_x"], color="8e9b8e")
    box(c, 1477, 435, 550, 363, "d7b18b", 8)
    for x in (1560, 1670, 1780, 1890):
        oval(c, x, 520, 15, 16, "70858d")
        line(c, ((x, 534), (x, 604)), "70858d", 11)
        box(c, x-9, 584, 18, 43, "bd705d", 4)
    box(c, 91, 613, 248, 420, "8f7867", 5)
    for y in (720, 840, 960):
        box(c, 106, y-89, 218, 89, "686774", 2)
        for j in range(3):
            x = 122+j*66
            if y == 840:
                box(c, x, y-52, 48, 52, ("aa8877", "849c95", "c3a375")[j], 8)
                oval(c, x+24, y-52, 24, 6, "a7aba7")
                box(c, x+7, y-33, 34, 16, CREAM, 2)
            else:
                box(c, x, y-63+j*6, 53, 63-j*6, "bc9874", 4)
                box(c, x+19, y-63+j*6, 15, 28, "d8b893", 2)
        box(c, 101, y, 228, 11, WOOD, 3)
    bicycle(c, 639, 1017, .63, "b79666")
    line(c, ((1372,972),(1413,674)), "836247", 9)
    poly(c, [(1345,965),(1389,968),(1400,1002),(1333,1002)], "af8e51")
    box(c, 1994, 996, 110, 78, "a28274", 8)
    box(c, 2028, 980, 43, 22, "555b62", 5)
    table(c, 1460, m["tops"]["workbench"], 545)
    box(c, 1481, 803, 126, 77, "c97661", 5)
    box(c, 1521, 789, 46, 16, "805b58", 4)
    line(c, ((1861, 873), (1953, 873)), "839198", 10)
    seat(c, *m["seats"]["stool"], w=135, color="c58663", back=False)
    pendant(c, 1050, 327, tod)
    if opts.get("pig", False):
        shadow(c, 1670, FLOOR, 255)
        piggy(c, 1665, FLOOR, 2.85)
    else:
        box(c, 1360, 924, 78, 139, "a8906b", 8)
        box(c, 1356, 918, 86, 15, "c1a57b", 4)


def _studio(c, tod, opts):
    m = MARKS["studio"]
    room(c, "53617f", "3d536c", "a8a4aa")
    for x in (295, 1848):
        box(c, x, 164, 253, 807, "766986", 9)
        for dx in range(16, 247, 26):
            box(c, x+dx, 170, 5, 792, "8c7890", 2)
    door(c, m["door_x"], color="667482")
    box(c, 675, 364, 938, 349, "393b57", 21)
    gradient(c, 695, 385, 898, 306, "84b5c5", "536c97")
    for i in range(19):
        h = 41 + i*47%147
        box(c, 697+i*47, 691-h, 39, h, "687f9d", 2)
    box(c, 764, 435, 165, 68, "be5c66", 8)
    label(c, "LIVE", 847, 485, 52, CREAM)
    label(c, "PINEWOOD TONIGHT", 1160, 579, 59, CREAM)
    rug(c, 1170, 1150, 1590, "7b8ba7")
    for x in (536, 886):
        box(c, x, 1034, 30, FLOOR-1034, WALNUT, 4)
    box(c, 498, 826, 442, 223, "ae677e", 24)
    for x in (516, 720):
        box(c, x, 849, 202, 150, "c28499", 17)
        box(c, x, FLOOR-SEAT, 202, 49, "d296a8", 14)
    for x in (470, 925):
        box(c, x, 930, 67, 125, "b97d93", 18)
    seat(c, *m["seats"]["host"], w=160, color="837ca4")
    table(c, 1505, m["tops"]["desk"], 412)
    cup(c, 1800, 920, "a1bca7")
    box(c, 1540, 900, 115, 20, "a1b2bc", 6)
    for x in (625, 1785):
        pendant(c, x, 303, tod)
    plant(c, 1036, 1050, 1.15)


def _car_street(c, tod):
    sky(c, 0, 175, W, 650, tod)
    horizon = 490
    lawn, road = {"day": ("91ae7b", "8c9096"), "dusk": ("a59170", "807980"),
                  "night": ("435670", "606c86")}[tod]
    box(c, 0, horizon, W, 345, lawn, 0)
    poly(c, [(1340, horizon), (1500, horizon), (2190, 835), (470, 835)], "c6bbb0")
    poly(c, [(1362, horizon), (1478, horizon), (2050, 835), (630, 835)], road)
    for y, w, h in ((509, 4, 9), (541, 7, 16), (591, 12, 30), (676, 20, 57)):
        poly(c, [(1420-w/2, y), (1420+w/2, y), (1417+w, y+h), (1417-w, y+h)], "f1dbad")
    for x, y, scale, wall in ((1275, 505, .43, "e3ceac"), (1550, 515, .52, "b1c4b5"),
                               (1125, 535, .70, "c6b9c8"), (1710, 560, .80, "e0ba96"),
                               (875, 585, 1., "dfc09c"), (1930, 635, 1.22, "b0b9bd")):
        c.save()
        c.translate(x, y)
        c.scale(scale, scale)
        box(c, -110, -104, 220, 104, wall, 1)
        poly(c, [(-125, -104), (-18, -174), (123, -104)], "796269")
        box(c, 22, -66, 38, 66, "87797d", 2)
        for wx in (-83, -32):
            box(c, wx, -78, 34, 40, CREAM, 2)
            box(c, wx+4, -74, 26, 32, "a9cbd4" if tod == "day" else "f7c37d", 1)
        c.restore()


def _car_seat(c, x, y, floor):
    shadow(c, x, floor, 224)
    for dx in (-72, 52):
        box(c, x+dx, y+15, 23, floor-y-15, "373a48", 5)
        box(c, x+dx-12, floor-8, 55, 8, "555766", 3)
    for dx in (-89, -66):
        line(c, ((x+dx, y-240), (x+dx+9, y-201)), "a4a5aa", 5)
    box(c, x-117, y-284, 84, 63, "4d5363", 19)
    poly(c, [(x-112, y-211), (x-44, y-216), (x-4, y-20),
             (x-27, y+12), (x-80, y+12)], "575f70")
    line(c, ((x-98, y-197), (x-63, y-26)), "7f8794", 4)
    box(c, x-76, y-2, 174, 33, "686f7e", 14)
    line(c, ((x-55, y+20), (x+72, y+20)), "878b96", 2)


def _car_interior(c, tod, opts):
    """Oblique view from behind the front seats, along the driver's side."""
    m = MARKS["car_interior"]
    _car_street(c, tod)
    poly(c, [(0,0),(W,0),(W,242),(1878,245),(1095,285),(524,427),(0,608)], "52505e")
    poly(c, [(1066,286),(1116,275),(1204,633),(1167,682),(1127,651)], "434653")
    poly(c, [(1850,225),(1908,220),(2070,670),(2011,699)], "484b59")
    poly(c, [(0,654),(519,565),(571,384),(626,368),(573,703),(0,838)], "474a58")
    poly(c, [(0,795),(590,692),(1120,674),(1519,668),(W,623),(W,H),(0,H)], "555968")
    poly(c, [(0,1018),(569,912),(1132,936),(1600,831),(W,957),(W,H),(0,H)], "686b77")
    poly(c, [(0,1167),(693,1033),(1220,1033),(1583,940),(W,1072),(W,H),(0,H)], "454957")
    for x, y in ((373, 795), (2110, 745)):
        box(c, x, y, 125, 26, "7d8190", 12)
        box(c, x+22, y-29, 51, 13, "b6b9c1", 5)
    poly(c, [(1117,674),(1476,641),(2004,613),(2114,677),(2067,774),
             (1546,804),(1250,859),(1124,805)], "353c4c")
    poly(c, [(1134,799),(1225,789),(1263,841),(1166,861)], "555c69")
    line(c, ((1166,861),(1263,841)), "777e8b", 4)
    line(c, ((1153,678),(1490,656),(2011,630),(2081,674)), "777e8b", 7)
    box(c, 1580, 672, 132, 73, "252b39", 9)
    box(c, 1590, 680, 112, 33, "6e9893", 5)
    for x in (1600, 1624, 1648, 1672):
        box(c, x, 722, 14, 7, "8a8e9d", 3)
    for x in (1502, 1760):
        for y in (684, 695, 706):
            line(c, ((x, y), (x+56, y-4)), "858999", 3)
    line(c, ((1490,261),(1490,325)), "454957", 11)
    box(c, 1428, 312, 131, 43, "363a48", 12)
    box(c, 1436, 318, 115, 29, "8899a6", 7)
    poly(c, [(1250,863),(1300,839),(1341,858),(1314,1012),(1189,1048),(1198,984)], "505664")
    line(c, ((1280,899),(1289,866)), "353a48", 10)
    oval(c, 1290, 865, 15, 11, "777b87")
    for seat in ("passenger", "driver"):
        _car_seat(c, *m["seats"][seat], m["seat_floors"][seat])
    if opts.get("controls", True):
        car_controls(c)


def car_controls(c):
    x, y = MARKS["car_interior"]["hands"]["wheel"]
    line(c, ((1184,768),(x,y+17)), "252937", 16)
    c.save()
    c.translate(x, y)
    c.rotate(.26)
    c.scale(.65, 1)
    c.arc(0, 0, 44, 0, math.tau)
    c.set_source_rgb(*I.C("242834"))
    c.set_line_width(12)
    c.stroke_preserve()
    c.set_source_rgb(*I.C("8c8490"))
    c.set_line_width(4)
    c.stroke()
    line(c, ((-38, 5), (0, 11), (36, 4)), "343949", 10)
    line(c, ((0, 11), (0, 38)), "343949", 10)
    oval(c, 0, 10, 16, 13, "5e6674")
    c.restore()


def _car_exterior(c, tod, opts):
    _main_street(c, tod, opts)
    m = MARKS["car_exterior"]
    y = m["floor_y"]
    shadow(c, 1180, y, 608)
    c.save()
    c.translate(1180, y)
    # 4.35 m long, 1.51 m tall. Both wheel circles meet y=0.
    for x in (-360, 355):
        oval(c, x, -84, 83, 83, "363846")
        oval(c, x, -84, 56, 56, "a8adb4")
        for i in range(5):
            a = i*math.tau/5
            line(c, ((x, -84), (x+43*math.cos(a), -84+43*math.sin(a))), "e1ded9", 9)
        oval(c, x, -84, 13, 13, "777f8a")
    c.move_to(-581, -117)
    c.curve_to(-589,-198,-580,-268,-534,-291)
    c.line_to(-447,-310)
    c.line_to(-351,-380)
    c.curve_to(-318,-413,-69,-407,79,-403)
    c.curve_to(197,-403,253,-355,328,-292)
    c.curve_to(464,-282,528,-262,553,-229)
    c.curve_to(578,-193,588,-137,577,-99)
    c.line_to(446,-85)
    c.curve_to(446,-211,264,-211,264,-85)
    c.line_to(-269,-85)
    c.curve_to(-269,-211,-451,-211,-451,-85)
    c.line_to(-559,-91)
    c.close_path()
    finish(c, "b95f55")
    poly(c, [(-467,-299),(-346,-376),(-168,-385),(-169,-282),(-455,-282)], "a8c8cf")
    poly(c, [(-149,-385),(-2,-385),(-1,-284),(-151,-283)], "9abcc5")
    poly(c, [(17,-385),(107,-382),(192,-345),(270,-288),(16,-284)], "a8c8cf")
    for x in (-162, 7):
        line(c, ((x,-278),(x-3,-110)), "874d50")
        box(c, x+16, -257, 59, 13, "deb0a4", 5)
    line(c, ((-239,-124),(240,-124)), "a15350", 5)
    box(c, 249, -291, 55, 26, "a9514d", 9)
    poly(c, [(489,-240),(549,-225),(567,-197),(517,-205)], "ffe2a5")
    box(c, -580, -250, 39, 49, "ed9583", 7)
    box(c, 497, -125, 81, 21, "5b5660", 7)
    c.restore()


_DRAW = {name: globals()["_"+name] for name in SETS}
_LIGHTS = dict(kitchen=(1210, 635), bedroom=(1647, 825), bakery=(2338, 735),
               bank=(450, 618), bike_shop=(590, 665), grocery_checkout=(665, 435),
               main_street=(2108, 735), warehouse=(1200, 630), garage=(1050, 580),
               studio=(625, 525), car_interior=(884, 709), car_exterior=(2108, 735))


def draw_set(c, name, tod="day", **opts):
    """Paint the set at 2400 × 1350 without changing the caller's transform."""
    draw = _DRAW[name]
    if tod not in TIMES:
        raise ValueError(f"Unknown time of day: {tod!r}")
    c.save()
    try:
        c.rectangle(0, 0, W, H)
        c.clip()
        draw(c, tod, opts)
        if tod != "day":
            color, opacity = ("1c2654", .59) if tod == "night" else ("aa645f", .14)
            c.set_source_rgba(*I.C(color), opacity)
            c.paint()
        if tod == "night":
            x, y = _LIGHTS[name]
            if name == "warehouse" and "lamp_x" in opts:
                x, y = opts["lamp_x"], 453
                halo(c, x, 335, 142, 127, "ffd598", .64)
                oval(c, x, 335, 62, 8, "ffe3b3")
            halo(c, x, y, 520, 590, "f9b567", .49)
        edge = cairo.RadialGradient(W/2, H*.50, 445, W/2, H*.50, 1400)
        edge.add_color_stop_rgba(0, 0, 0, 0, 0)
        edge.add_color_stop_rgba(1, .07, .08, .16, .15 if tod == "day" else .28)
        c.set_source(edge)
        c.paint()
    finally:
        c.restore()


@lru_cache(maxsize=24)
def _bake(name, tod, blur, options):
    surface = I.surf(W, H)
    draw_set(cairo.Context(surface), name, tod, **dict(options))
    im = I.to_pil(surface).convert("RGB")
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im


def bake(name, tod, blur=0, **opts):
    """Return a cached PIL RGB image. Blur is specified in world pixels."""
    return _bake(name, tod, blur, tuple(sorted(opts.items())))


SEAT_FLOORS = {"car_interior": {"driver": 1076, "passenger": 970},
               "car_exterior": {"bench": FLOOR, "driver": 928, "passenger": 928},
               "bike_shop": {"display_saddle": 1004}}
for _set, _marks in MARKS.items():
    _marks["seat_floors"] = {key: SEAT_FLOORS.get(_set, {}).get(key, _marks["floor_y"])
                            for key in _marks["seats"]}


def seated_pose(point, floor_y, height, pose=None):
    """Anchor the current rig's hips to a seat and plant both soles."""
    _, seat_y = point
    hip = seat_y - .027*height
    return dict(pose or {}, sit=True, motion_yaw=0., bob=0., root_x=0.,
                root_y=(hip-floor_y)/height+.233, seat_contact=1.,
                ankles={"l": (-.080, -.038), "r": (.080, -.038)})
