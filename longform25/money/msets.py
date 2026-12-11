"""Money-specific sets and their blocking marks in kit world coordinates."""
from functools import lru_cache

import cairo
import storyboard as S
import sets_kit as K
import ifnlib as I

F = K.FLOOR
MARKS = {
    "cafeteria": K.marks(dict(left=1020, right=1280, delivery=1590),
                         {"kid1": (505, 882), "kid2": (720, 882),
                          "kid3": (1820, 882), "kid4": (2025, 882)},
                         {"table": 817}, {}, 2230),
    "hallway": K.marks(dict(delivery=1018), {}, {}, {"gap": (1110, 992)}, 1220, floor=1000),
    "diamond": K.marks(dict(owen=1160, lily=1388), {}, {}, {}, 1040),
    "oven": K.marks(dict(baker=1210), {}, {"worktop": 868}, {}, 2090),
    "bakery_step": K.marks(dict(owen=1270, doorway=1040, bike=1435),
                           {"step": (1040, F-72)}, {"sill": 895},
                           {"jug": (1134, F-63)}, 1040),
    "kitchen_view": K.marks(dict(window=970), {}, {}, {}, 0),
    "collapse": K.marks(dict(mom=675, rosie=480, owen=1810), {}, {}, {}, 2190),
    "garage_family": K.marks(dict(owen=810, mom=992, rosie=1170), {}, {}, {}, 2200),
    "audience": K.marks(dict(), {str(i): (440 + i*250, F-125) for i in range(7)}, {}, {}, 0),
    "prices": K.marks(dict(tv=875, gas=1710), {}, {}, {}, 0),
}


def cafeteria(c):
    K.room(c, "f1e3c7", "c4ae94", "d3c2a9")
    for x in (220, 651, 1470, 1900):
        K.window(c, x, 439, 350, 271, "day")
    K.door(c, 2230, color="77898b")
    K.box(c, 963, 420, 455, 223, "516b63", 12)
    K.label(c, "LUNCH MENU", 1190, 476, 38, K.CREAM)
    for y, text in ((535, "Pizza • Salad"), (585, "Milk • Apple")):
        K.label(c, text, 1190, y, 28, "eee2c0")
    for x in (320, 1660):
        for leg in (x+48, x+570):
            K.box(c, leg, 882, 22, 151, "657474", 4)
        K.box(c, x, 882, 640, 23, "be7851", 7)


def cafeteria_tables(c, pizza=False):
    for x in (310, 1650):
        K.table(c, x, 817, 662, ground=1030, color="c29569")
        for dx in (160, 378, 532):
            K.box(c, x+dx, 802, 107, 17, "648a80", 5)
            if pizza:
                K.poly(c, [(x+dx+16, 808), (x+dx+61, 780), (x+dx+90, 808)], "f2bc5a")
                K.line(c, ((x+dx+16, 808), (x+dx+90, 808)), "b46c42", 5)
                K.oval(c, x+dx+60, 800, 6, 3, "ba5448")
            else:
                K.oval(c, x+dx+42, 805, 22, 9, "e9a258")
            K.cup(c, x+dx+86, 804, "f1eee0", .45)


def hallway(c):
    K.room(c, "565773", "74718b", "555468")
    for x in (250, 2070):
        K.door(c, x, color="65566b")
    K.halo(c, 1215, 632, 528, 453, "f7c17e", .42)
    K.box(c, 1050, 470, 335, 530, "9a8076", 8)
    K.box(c, 1065, 484, 305, 516, "574653", 4)
    K.box(c, 1070, 489, 295, 498, "956c63", 4)
    K.box(c, 1071, 987, 293, 12, "372c3b", 1)
    K.box(c, 1090, 676, 254, 273, "805b57", 6)
    K.box(c, 1100, 685, 234, 251, "a27869", 6)
    K.box(c, 1171, 569, 91, 53, "574653", 5)
    K.label(c, "204", 1216, 605, 28, "f6dcb3")
    K.oval(c, 1327, 749, 12, 11, "e8b572")
    K.poly(c, [(1050, 1001), (1376, 1001), (1418, 1045), (1015, 1045)], "584657")
    K.label(c, "WELCOME", 1210, 1032, 17, "c7a78d")
    K.line(c, ((1464, 553), (1464, 614)), "8c6354", 10)
    K.poly(c, [(1441, 558), (1486, 558), (1502, 604), (1425, 604)], "f4cc8d")
    K.oval(c, 1464, 605, 35, 8, "ffe3af")
    K.frame(c, 730, 672, 122, 148)


def oven(c):
    K.room(c, "d7ada0", "aa736e", "a5847d")
    for y in range(563, 991, 62):
        K.line(c, ((0, y), (2400, y)), "c99f95", 3)
    for x in (355, 1580):
        K.box(c, x, 420, 465, 501, "b98c77", 9)
        K.box(c, x+17, 438, 431, 458, "91706b", 4)
        for y in (550, 698, 847):
            K.box(c, x+15, y, 435, 18, "d3a08a", 4)
    K.box(c, 1270, 584, 267, 424, "70626a", 12)
    K.box(c, 1295, 690, 218, 122, "473d4a", 8)
    K.box(c, 1308, 703, 194, 84, "a4695e", 6)
    K.line(c, ((1320, 814), (1483, 814)), "c9a499", 11)
    for x in (1324, 1390, 1460):
        K.oval(c, x, 644, 14, 14, "bba9a0")
    K.table(c, 842, 868, 277, color="af806d")
    K.door(c, 2090, color="a06c63")


def dusk_bakery(c):
    K.draw_set(c, "bakery", "dusk", stand=False, bench=False)
    for x, w in ((545, 350), (1131, 348)):
        K.gradient(c, x, 774, w, 121, "ac808e", "dbaa88")
        K.box(c, x, 887, w, 8, "ca9c83", 3)
        K.box(c, x+w/2, 767, 8, 129, "d9b296")
    K.poly(c, [(924, F-72), (1146, F-72), (1218, F-30), (879, F-30)], "d7a88e")
    K.box(c, 879, F-30, 339, 30, "a87b70", 3)


DRIVER_SEAT = (982, 985)
DRIVER_FLOOR = 1090
DRIVER_WHEEL = (1151, 876)


def driver(c):
    K.gradient(c, 0, 0, K.W, K.H, "88bdcf", "fce2a9")
    K.oval(c, 1520, 469, 53, 53, "ffedb2")
    K.box(c, 0, 699, K.W, 208, "b1ba86", 0)
    K.poly(c, [(1530, 701), (1600, 701), (2020, 880), (1000, 880)], "8f949a")
    for x, y, color in ((720, 781, "ddd0b2"), (1020, 747, "eba689"),
                        (1310, 719, "e4ccb4"), (1760, 738, "d5c2a5")):
        K.box(c, x-100, y-111, 200, 111, color, 1)
        K.poly(c, [(x-111,y-111), (x-18,y-170), (x+110,y-111)], "906d65")
        for dx in (-71, 25):
            K.box(c, x+dx, y-82, 43, 42, "faf0d3", 2)
            K.box(c, x+dx+4, y-78, 35, 34, "9ebdc5", 2)
    K.poly(c, [(0,0),(K.W,0),(K.W,504),(1500,512),(845,546),(0,666)], "483b43")
    K.poly(c, [(1364,507),(1405,507),(1596,822),(1553,829)], "493d49")
    K.poly(c, [(0,833),(877,817),(1120,845),(1530,801),(K.W,788),(K.W,K.H),(0,K.H)], "5d5360")
    K.line(c, ((0,847),(877,830),(1120,857),(1530,814),(K.W,800)), "b27a73", 9)
    K.poly(c, [(0,1110),(736,1045),(1110,1090),(K.W,998),(K.W,K.H),(0,K.H)], "393442")
    x, y = DRIVER_SEAT
    K.poly(c, [(x-85,y-230),(x-34,y-215),(x+17,y+10),(x-65,y+16)], "625467")
    K.line(c, ((x-69,y-208),(x-40,y-26)), "9e8790", 5)
    K.box(c, x-100, y-290, 78, 68, "665568", 17)
    K.box(c, x-65, y+14, 32, DRIVER_FLOOR-y-14, "443c49", 4)
    K.box(c, x-70, y-2, 162, 32, "766477", 13)
    K.line(c, ((x-54,y+19),(x+73,y+19)), "a48a94", 4)
    K.poly(c, [(1220,839),(1540,816),(1740,825),(1636,967),(1213,956)], "423b48")
    K.line(c, ((1198,884),(1250,877)), "282633", 24)
    K.box(c, 1248, 835, 105, 57, "242733", 12)
    for dx in (1275, 1320):
        K.oval(c, dx, 858, 15, 15, "746d79")
        K.line(c, ((dx,858),(dx+7,850)), "efcca1", 2)
    for y in (847, 857, 867):
        K.line(c, ((1385,y),(1464,y-4)), "9d8d99", 4)


def steering_wheel(c):
    x, y = DRIVER_WHEEL
    K.line(c, ((x,y+7),(1224,882)), "2b2733", 19)
    K.line(c, ((x-26,y-4),(x,y+7),(x+27,y-5)), "35303d", 10)
    K.line(c, ((x,y+6),(x+4,y+37)), "35303d", 9)
    K.oval(c, x, y+5, 13, 11, "625463")
    I.ell(c, x, y, 31, 45)
    c.set_source_rgb(*I.C("282532"))
    c.set_line_width(11)
    c.stroke_preserve()
    c.set_source_rgb(*I.C("736574"))
    c.set_line_width(3)
    c.stroke()


def pitcher(c, x, y):
    K.oval(c, x, y+1, 34, 6, "a6746b")
    c.move_to(x+23,y-69)
    c.curve_to(x+57,y-77,x+56,y-30,x+24,y-23)
    c.set_source_rgb(*I.C("7f9da0"))
    c.set_line_width(8)
    c.stroke_preserve()
    c.set_source_rgb(*I.C("dce8de"))
    c.set_line_width(4)
    c.stroke()
    c.move_to(x-35,y-82)
    c.line_to(x-17,y-81)
    c.curve_to(x-8,y-88,x+18,y-87,x+26,y-79)
    c.curve_to(x+25,y-56,x+33,y-55,x+32,y-28)
    c.curve_to(x+35,y+8,x-32,y+7,x-31,y-25)
    c.curve_to(x-31,y-46,x-23,y-57,x-24,y-67)
    c.close_path()
    c.set_source_rgb(*I.C("d9e8dc"))
    c.fill_preserve()
    c.save()
    c.clip()
    K.gradient(c, x-34, y-63, 68, 65, "fff0ad", "e8b44e")
    K.oval(c, x, y-63, 30, 6, "fce7a3")
    for dx, dy in ((-13,-30),(13,-46)):
        K.oval(c, x+dx, y+dy, 11, 12, "e8ad41")
        K.oval(c, x+dx, y+dy, 8.5, 9, "fff1a3")
        K.line(c, ((x+dx-7,y+dy),(x+dx+7,y+dy)), "edc65f", 1)
        K.line(c, ((x+dx,y+dy-7),(x+dx,y+dy+7)), "edc65f", 1)
    for dx, dy in ((-17,-56),(4,-62),(13,-26)):
        K.poly(c, [(x+dx,y+dy),(x+dx+9,y+dy-3),(x+dx+13,y+dy+7),
                   (x+dx+4,y+dy+11)], "eff5d9")
    K.line(c, ((x-19,y-62),(x-24,y-31),(x-20,y-13)), "fff9df", 3)
    c.restore()
    c.move_to(x-35,y-82)
    c.line_to(x-24,y-67)
    c.curve_to(x-23,y-57,x-31,y-46,x-31,y-25)
    c.curve_to(x-32,y+7,x+35,y+8,x+32,y-28)
    c.curve_to(x+33,y-55,x+25,y-56,x+26,y-79)
    c.set_source_rgb(*I.C("7f9da0"))
    c.set_line_width(2.5)
    c.stroke()
    K.line(c, ((x-35,y-82),(x-17,y-81),(x-4,y-85),(x+15,y-85),(x+26,y-79),
               (x+17,y-73),(x-15,y-75),(x-35,y-82)), "9ab3ac", 2.5)


def lemonade_stand(c):
    y = K.MARKS["bakery"]["tops"]["stand"]
    K.table(c, 1278, y, 493, color="eac25f")
    K.box(c, 1306, y+31, 437, 130, "f5d983", 8)
    K.box(c, 1332, y+60, 385, 67, K.CREAM, 8)
    K.label(c, "LEMONADE 50¢", 1525, y+107, 44, "975a3c")
    for x in (1575, 1619):
        K.cup(c, x, y)
    pitcher(c, 1719, y)
    K.oval(c, 1313, y-10, 17, 10, "eab744")
    K.oval(c, 1343, y-13, 19, 13, "f8cd50")


def lit_night(c, name, **options):
    K.draw_set(c, name, "night", **options)
    c.push_group()
    K.draw_set(c, name, "day", **options)
    if name == "bedroom":
        # Keep the window in the night grade while lifting the room.
        c.set_operator(cairo.OPERATOR_CLEAR)
        c.rectangle(480, 380, 445, 340)
        c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source()
    c.paint_with_alpha(.65)
    if name == "bedroom":
        K.halo(c, 1647, 815, 190, 150, "ffcc8b", .18)
        K.oval(c, 1647, 808, 45, 6, "fddc9e")


def fridge_night(c):
    lit_night(c, "kitchen", table=False)


def rosie_night(c):
    lit_night(c, "bedroom")


def airdrop(c):
    street = I.from_pil(K.bake("main_street", "day").convert("RGBA"))
    c.set_source_surface(street, 0, 205)
    c.get_source().set_extend(cairo.EXTEND_PAD)
    c.paint()


def kitchen_view(c):
    K.room(c, "e9d9ba", "ac9e82", "cbaa88")
    K.window(c, 825, 495, 870, 410, "day")
    K.plant(c, 778, 995, .9)
    K.cabinet(c, 1540, 925, 503, F, "98a9a0")
    K.cup(c, 1590, 918)


@lru_cache(maxsize=8)
def bake(name):
    surface = I.surf(K.W, K.H)
    {"cafeteria": cafeteria, "hallway": hallway, "oven": oven,
     "dusk_bakery": dusk_bakery, "kitchen_view": kitchen_view, "driver": driver, "airdrop": airdrop,
     "fridge_night": fridge_night, "rosie_night": rosie_night}[name](cairo.Context(surface))
    return I.to_pil(surface)
