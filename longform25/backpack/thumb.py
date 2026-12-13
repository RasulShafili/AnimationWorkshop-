"""Draw the three backpack thumbnails at 2× with Cairo and finish in Pillow."""
import os

for variable in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"

from contextlib import contextmanager
from io import BytesIO
import math
from pathlib import Path
import random

import cairo
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

import bcast
from bcast import A, I
import autoqa
import emotion

W, H, SS = 1280, 720, 2
OUT = Path(__file__).resolve().parent / "out"
INK = "100b19"
QUOTES = {
    "A": ("“it's just a ", "backpack", "..”"),
    "B": ("“cut the ", "straps", "..”"),
    "C": ("“", "3,650 lb", "..”"),
}


def layer():
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * SS, H * SS)
    c = cairo.Context(surface)
    c.scale(SS, SS)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    return surface, c


def raster(surface):
    encoded = BytesIO()
    surface.write_to_png(encoded)
    encoded.seek(0)
    return Image.open(encoded).convert("RGBA")


def finish(c, color, width=0, ink=INK):
    if width:
        I.fill_line(c, I.C(color), width, I.C(ink))
    else:
        c.set_source_rgb(*I.C(color))
        c.fill()


def box(c, x, y, w, h, r, color, width=0):
    I.rrect(c, x, y, w, h, r)
    finish(c, color, width)


def oval(c, x, y, rx, ry, color, width=0):
    I.ell(c, x, y, rx, ry)
    finish(c, color, width)


def path(c, points, color, width=0, *, line=False):
    c.new_path()
    c.move_to(*points[0])
    for point in points[1:]:
        c.line_to(*point)
    if line:
        c.set_source_rgb(*I.C(color))
        c.set_line_width(width)
        c.stroke()
    else:
        c.close_path()
        finish(c, color, width)


def light(c, x, y, r, color, opacity):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *I.C(color), opacity)
    g.add_color_stop_rgba(.40, *I.C(color), opacity * .46)
    g.add_color_stop_rgba(1, *I.C(color), 0)
    I.ell(c, x, y, r, r)
    c.set_source(g)
    c.fill()


def flash(c, x, y, r, color="ffddff"):
    light(c, x, y, r * 2.6, color, .42)
    path(c, [(x,y-r), (x+r*.16,y-r*.15), (x+r*.78,y), (x+r*.16,y+r*.14),
             (x,y+r), (x-r*.16,y+r*.14), (x-r*.78,y), (x-r*.16,y-r*.15)], color)


HERO_RADIUS = 174


def cel_ball(c, x, y, r, base, rim=True, shine_dir=1, lw=None):
    I.ell(c, x, y, r, r)
    I.fill_line(c, base, r * (.047 if rim else .13), I.C(INK))
    if rim:
        c.move_to(x-r*.85, y+r*.36)
        c.curve_to(x-r*.24, y+r*.88, x+r*.53, y+r*.45, x+r*.93, y-r*.26)
        c.curve_to(x+r*1.02, y+r*.83, x-r*.28, y+r*1.38, x-r*.85, y+r*.36)
        c.close_path()
        finish(c, "100e1a")
        c.move_to(x-r*.76, y-r*.46)
        c.curve_to(x-r*.59, y-r*.81, x-r*.18, y-r*.93, x+r*.08, y-r*.88)
        c.curve_to(x-r*.14, y-r*.68, x-r*.46, y-r*.49, x-r*.76, y-r*.46)
        c.close_path()
        finish(c, "443451")


def cel_sleeve(c, ch, sh, el, wr, h, lw, front):
    col = ch.top if front else I.dark(ch.top, .23)
    for color, extra in ((I.C(INK), .014), (col, 0)):
        c.set_source_rgb(*color)
        for start, end, width in ((sh, el, .075), (el, wr, .061)):
            c.move_to(*start)
            c.line_to(*end)
            c.set_line_width(h * (width + extra))
            c.stroke()
    cuff = (wr[0] * .94 + el[0] * .06, wr[1] * .94 + el[1] * .06)
    I.ell(c, *cuff, .029*h, .015*h, math.atan2(wr[1]-el[1], wr[0]-el[0])+math.pi/2)
    I.fill_line(c, I.dark(col, .31), .005*h, I.C(INK))


STOCK_FACE = I._face


def portrait_face(c, ch, x, y, r, pose, time):
    if ch.name != "BEN":
        STOCK_FACE(c, ch, x, y, r, pose, time)
        return
    c.save()
    c.translate(x, y+r-HERO_RADIUS)
    c.scale(HERO_RADIUS, HERO_RADIUS)
    for ex, ey, rx, side in ((-.34, -.03, .245, -1), (.31, -.075, .255, 1)):
        oval(c, ex+side*.06, .265, .163, .067, "c64d79")
        c.save()
        I.ell(c, ex, ey, rx, .218)
        c.clip()
        path(c,[(ex-rx,ey-.06-side*.02), (ex+rx,ey-.06+side*.02),
                (ex+rx,ey+.24), (ex-rx,ey+.24)], "fff8ff")
        oval(c, ex+.045, ey+.014, .098, .142, "1a1225")
        oval(c, ex+.078, ey+.023, .033, .033, "ffffff")
        c.restore()
        b = -.37 if side < 0 else -.49
        c.move_to(ex-.15, b+.016)
        c.curve_to(ex-.065, b-.071, ex+.064, b-.083, ex+.154, b-.026)
        c.set_source_rgb(*I.C("fff6ff"))
        c.set_line_width(.046)
        c.stroke()
    c.move_to(-.21, .43)
    c.curve_to(-.04, .48, .19, .45, .37, .31)
    c.curve_to(.31, .55, -.006, .63, -.21, .43)
    c.close_path()
    finish(c, "fff5fd", .031)
    c.restore()


def mitten(c, x, y, radius, skin, side):
    c.save()
    c.translate(x, y)
    c.scale(radius * side, radius)
    c.move_to(-.82,.63)
    c.curve_to(-1.25,.12,-.98,-.83,-.48,-.94)
    c.curve_to(.04,-1.16,.51,-.91,.66,-.45)
    c.curve_to(1.05,-.86,1.44,-.39,1.11,.08)
    c.curve_to(.85,.51,.56,1.02,.08,1.04)
    c.curve_to(-.35,1.07,-.64,.94,-.82,.63)
    c.close_path()
    finish(c, skin, .25)
    c.restore()


@contextmanager
def thumbnail_rig():
    old_ball, old_sleeve, old_oval = I.glossy_ball, I._sleeve, bcast.K.oval
    I.glossy_ball, I._sleeve = cel_ball, cel_sleeve

    def cast_oval(c, x, y, rx, ry, color, *args, **kwargs):
        if color in bcast.SKIN.values() and math.isclose(rx*.028, ry*.029):
            mitten(c, x, y, rx * 1.12, color, 1)
        else:
            old_oval(c, x, y, rx, ry, color, *args, **kwargs)

    bcast.K.oval = cast_oval
    autoqa.watch()
    try:
        yield
    finally:
        I.glossy_ball, I._sleeve, bcast.K.oval = old_ball, old_sleeve, old_oval
        I.draw_char = autoqa._orig.pop("draw_char")
        I.bubble = autoqa._orig.pop("bubble")
        autoqa._orig.clear()


def bus(c, x, y, scale, angle, bright=False, passengers=False, rear=False):
    """Bus in profile, with the rear at the local origin."""
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(scale, scale)
    yellow, shade = ("ffd047", "f19a2b") if bright else ("c69a44", "97613c")
    for wheel in (-66, -252):
        oval(c, wheel, 90, 26, 26, "191421", 4)
        oval(c, wheel, 90, 12, 12, "aea1b3", 3)
    path(c, [(-328,85),(-328,64),(-306,53),(-289,11),(-272,0),
             (-19,0),(0,9),(0,80),(-10,91),(-315,91)], yellow, 6)
    path(c, [(-324,65),(-4,65),(-4,80),(-12,88),(-320,88)], shade)
    path(c, [(-303,53),(-287,17),(-262,17),(-266,53)], "544b78", 4)
    for wx in (-251, -205, -159, -113, -67):
        box(c, wx, 17, 36, 32, 3, "4a466b", 4)
        if passengers:
            oval(c, wx+18, 34, 11, 11, "1a1524", 2)
            for eye in (-3.5, 3.5):
                oval(c, wx+18+eye, 32, 2.4, 3, "fff8f4")
            oval(c, wx+18, 39, 2.9, 2.3, "ed7592")
            oval(c, wx+28, 42, 3, 4, "e5af88", 1)
        else:
            path(c, [(wx+5,22),(wx+30,22),(wx+5,35)], "8975a1")
    path(c, [(-316,59),(-8,59)], "38283b", 5, line=True)
    box(c, -12, 11, 10, 12, 2, "f86163", 2)
    box(c, -18, 84, 23, 10, 3, "b9aabe", 4)
    if rear:
        path(c, [(-18,0),(28,13),(35,25),(34,80),(24,94),(-18,91)],
             "f4ad38", 5)
        box(c,-8,20,32,33,4,"645577",4)
        path(c, [(4,21),(4,51)], "362844", 3, line=True)
        for lx in (-13,23):
            box(c,lx,67,9,10,2,"fa626d",2)
        path(c, [(-21,87),(33,88),(35,98),(-21,99)], "a99eaf", 5)
    c.restore()


def bokeh(c, seed, palette):
    rnd = random.Random(seed)
    for _ in range(56):
        x, y = rnd.randrange(W), rnd.randrange(115, 690)
        r = rnd.randrange(3, 18)
        color = rnd.choice(palette)
        light(c, x, y, r*2.5, color, .31)
        c.set_source_rgba(*I.C(color), .24)
        I.ell(c, x, y, r, r*.82)
        c.fill()


def city(c, horizon, seed):
    rnd = random.Random(seed)
    for x in range(-15, W, 38):
        top = rnd.randint(horizon-121, horizon-45)
        box(c, x, top, rnd.randint(23, 38), horizon-top, 1, "261939")
        for y in range(top+14, horizon-8, 19):
            box(c, x+8, y, 7, 5, 1, rnd.choice(("90587b", "61456f", "d7829e")))


def river_bridge(c):
    city(c, 326, 32)
    for x in (71, 689, 1175):
        path(c, [(x,233),(x+52,223),(x+78,543),(x-16,551)], "392345", 7)
    rnd = random.Random(53)
    for _ in range(95):
        x, y = rnd.randrange(W), rnd.randrange(365, 715)
        path(c, [(x,y),(x+rnd.randint(12,85),y-2)],
             rnd.choice(("47315f","754071","8d4c7f")), 3, line=True)
    path(c, [(0,266),(1038,230),(1100,254),(1132,235),(1280,219),
             (1280,273),(1117,287),(1091,275),(1052,288),(0,327)], "654774", 8)
    for x in (*range(30, 1030, 65), 1239):
        y = 260-x*.035
        path(c, [(x,y),(x,y-55)], "584065", 9, line=True)
    for rail in ([(0,206),(1007,174),(1053,185),(1071,207)],
                 [(1280,167),(1180,173),(1167,192),(1137,203)]):
        path(c, rail, INK, 16, line=True)
        path(c, rail, "ac799f", 7, line=True)
    bus(c, 1181, 192, 1.91, -.49, passengers=True)
    for shards in ([(1049,249),(1025,255),(995,284)],[(1121,274),(1104,293),(1100,309)]):
        path(c, shards, "ce9abd", 5, line=True)
    path(c, [(0,630),(150,612),(347,656),(643,674),(847,625),(988,622),
             (1072,645),(1280,616),(1280,720),(0,720)], "30213f", 8)
    path(c, [(0,633),(150,617),(347,662),(643,680),(852,631),(985,628),
             (1073,651),(1280,622)], "986286", 5, line=True)


def bridge_deck(c):
    city(c, 358, 87)
    path(c, [(0,545),(822,433),(1280,418),(1280,720),(0,720)], "4d355b", 9)
    for x in range(29, 1280, 74):
        y = 540-x*.094
        path(c, [(x,y),(x,y-65)], "493258", 9, line=True)
    path(c, [(0,475),(1280,354)], "966483", 12, line=True)
    path(c, [(0,499),(1280,380)], "64476d", 7, line=True)
    for x in (20, 790, 1150):
        y = 463-x*.065
        path(c, [(x,y),(x,y-230),(x+34,y-230)], "31203d", 9, line=True)
        light(c,x+34,y-224,66,"ffb694",.51)
        box(c,x+20,y-230,32,10,4,"ffe4b5",3)
    for x in (8, 225, 460, 737, 1045):
        path(c, [(x,701-x*.10),(x+72,692-x*.10)], "ae7790", 7, line=True)
    bus(c, 1067, 246, 2.79, -.08, True, rear=True)


def living_room(c):
    c.set_source_rgb(*I.C("654051"))
    c.paint()
    light(c, 158, 258, 618, "ffad60", .67)
    light(c, 1087, 297, 464, "ed49de", .55)
    for x in range(10, W, 62):
        path(c, [(x,140),(x,528)], "704554", 3, line=True)
    box(c, 22, 203, 254, 253, 6, "9b6273", 10)
    box(c, 38, 219, 222, 218, 4, "35254f", 7)
    oval(c, 187, 272, 27, 27, "ffcdb0")
    oval(c, 197, 265, 25, 25, "35254f")
    for x,y in ((64,257),(104,287),(148,252),(225,292),(85,328)):
        flash(c,x,y,4,"f4b5dc")
    path(c, [(38,369),(91,327),(134,365),(190,342),(260,389),(260,435),(38,435)], "211b3a")
    path(c, [(150,222),(150,435)], "a16e83", 8, line=True)
    path(c, [(38,329),(260,329)], "a16e83", 7, line=True)
    box(c, 845, 172, 220, 397, 7, "a46876", 10)
    box(c, 860, 186, 185, 378, 2, "40243e", 7)
    path(c, [(974,212),(1041,189),(1041,562),(975,543)], "76506c", 5)
    oval(c, 990, 420, 6, 6, "ffbb83", 3)
    box(c, 1091, 218, 142, 98, 7, "502f4b", 8)
    path(c, [(1117,267),(1140,246),(1162,285),(1200,244)], "ff74ca", 7, line=True)
    path(c, [(0,537),(472,520),(889,539),(1280,537),(1280,720),(0,720)], "885062", 7)
    for y, color in ((558,"a7656b"),(589,"9a5963"),(633,"9c5d6b"),(682,"975a72")):
        path(c, [(0,y),(1280,y-6)], "513345", 5, line=True)
        path(c, [(0,y+5),(1280,y-1)], color, 4, line=True)
    for x,y in ((140,557),(230,589),(612,633),(752,679),(940,556),(1080,628),(56,686)):
        path(c, [(x,y),(x+(x-640)*.085,y+35)], "523244", 4, line=True)


def backdrop(variant):
    surface, c = layer()
    sky = cairo.LinearGradient(0, 0, 0, H)
    for at, color in ((0,"1a112e"),(.48,"663367"),(.74,"392751"),(1,"271e3a")):
        sky.add_color_stop_rgb(at, *I.C(color))
    c.set_source(sky)
    c.paint()
    light(c, 220, 285, 433, "e05eaa", .59)
    light(c, 1090, 306, 420, "a564f8", .49)
    {"A": river_bridge, "B": bridge_deck, "C": living_room}[variant](c)
    bokeh(c, ord(variant), ("ff8dc9","ed88f2","a697ff") if variant != "C"
          else ("ffd18e","ff9db8","e779ff"))
    return raster(surface).filter(ImageFilter.GaussianBlur(SS * 1.25))


def backpack_shell(c, hero_x, shoulder):
    c.save()
    c.translate(hero_x + 102, shoulder - 151)
    c.rotate(.12)
    # Rear carry handle, then the curved shell and stacked pockets.
    box(c, -30, -249, 136, 86, 37, "46562b", 9)
    box(c, -5, -228, 86, 49, 20, "55265a", 5)
    box(c, -184, -208, 442, 483, 112, "354c28", 12)
    box(c, -163, -205, 377, 441, 104, "7b9b3c", 9)
    c.move_to(-155, -62)
    c.curve_to(-146,-178,-85,-198,15,-198)
    c.curve_to(119,-199,177,-165,198,-82)
    c.curve_to(42,-121,-69,-119,-155,-62)
    c.close_path()
    finish(c, "b0bf57")
    c.move_to(-146,-57)
    c.curve_to(-73,-107,90,-123,196,-77)
    c.set_source_rgb(*I.C("342f25"))
    c.set_line_width(8)
    c.stroke()
    path(c, [(189,-76),(184,-47),(176,-39)], "e5bd78", 7, line=True)
    box(c, 174, 49, 95, 164, 32, "53622a", 9)
    box(c, 186, 58, 76, 44, 18, "9da747", 7)
    box(c, -31, 39, 217, 181, 45, "4e652e", 9)
    box(c, -27, 40, 208, 64, 30, "a8b655", 7)
    path(c, [(15,112),(149,112)], "27311f", 5, line=True)
    path(c, [(146,112),(139,138)], "e2bb73", 7, line=True)
    path(c, [(115,-32),(100,45),(102,135)], INK, 27, line=True)
    path(c, [(115,-32),(100,45),(102,135)], "aa784c", 17, line=True)
    box(c, 84, 92, 36, 27, 6, "e7bb70", 6)
    box(c, 93, 99, 18, 10, 2, "5a4435", 3)
    c.restore()


def shock_ticks(c, x, y, size, color="ffd19a"):
    for start, end in (((-.7,.6),(-1.22,.2)), ((0,.25),(-.12,-.49)), ((.65,.49),(1.11,-.13))):
        points = [(x+u*size,y+v*size) for u,v in (start,end)]
        path(c, points, INK, size*.38, line=True)
        path(c, points, color, size*.17, line=True)


def reaction_pose(d, gripping=False, moment=0):
    pose = A.merge(A.recoil(d=d), emotion.arc(0, [(0, "shock")]),
                   lean=-d*.035, root_x=0, motion_yaw=d*.31, face_yaw=d*.12,
                   look=(d*.96,-.10), reach={"l":(-.245,-.718+moment),
                                             "r":(.245,-.735-moment)}, headk=1.54)
    if gripping:
        pace = I.run(.03, facing=d)
        pose.update(ankles=pace["ankles"], lean=d*.11,
                    reach={"l":(-.235,-.505), "r":(.155,-.478)})
    return pose


def reaction(c, who, x, floor, height, *, d=-1, gripping=False, moment=0, fx=True):
    pose = reaction_pose(d, gripping, moment)
    oval(c, x, floor-2, height*.123, max(2, height*.015), "302039")
    rig = bcast.draw(c, who, x, floor, pose, scale=height/bcast.HEIGHT[who])
    hx, hy, r = rig["head"]
    if fx:
        dx, dy = hx+r*.76, hy-r*.40
        drop = min(1, r/68)
        c.save()
        c.translate(dx, dy)
        c.scale(drop, drop)
        c.move_to(6,-19)
        c.curve_to(29,7,10,20,1,13)
        c.curve_to(-9,7,-1,-5,6,-19)
        c.close_path()
        finish(c, "90e5fb", 4)
        oval(c, 5, 6, 3, 4, "effcff")
        c.restore()
        shock_ticks(c, hx-r*.72, hy-r*.94, r*.27)
    if gripping:
        axe(c, rig["hands"], bcast.SKIN[who], height)
    return rig


def axe(c, hands, skin, height):
    left, right = hands["l"], hands["r"]
    c.save()
    c.translate(*left)
    angle = math.atan2(right[1]-left[1], right[0]-left[0])
    length = math.dist(left, right)
    c.rotate(angle)
    box(c, -74, -8, length+108, 16, 7, "b8794c", 6)
    path(c, [(-70,11),(-67,-9),(-76,-15),(-88,-53),(-30,-57),
             (-35,-25),(-49,-11),(-49,12)], "b5bed2", 6)
    path(c, [(-83,-52),(-34,-54),(-36,-45),(-80,-43)], "f2e9f5")
    mitten(c, 0, 0, height*.034, skin, 1)
    mitten(c, length, 0, height*.034, skin, -1)
    c.restore()


def scale_damage(c):
    for points in (
        [(315,637),(247,616),(203,626),(165,609),(118,614),(83,592),(66,575),(48,578),(33,566)],
        [(344,651),(262,661),(234,648),(215,677),(151,680),(124,714)],
        [(269,661),(257,690),(282,708),(278,725)],
        [(173,612),(163,588),(121,569),(129,554)],
    ):
        path(c, points, "341f32", 8, line=True)
        path(c, [(x,y+4) for x,y in points], "c27b86", 2, line=True)
    c.save()
    c.translate(132, 644)
    c.rotate(-.12)
    path(c, [(-105,-29),(-87,-61),(76,-62),(108,-33),(91,23),
             (22,35),(13,26),(-4,35),(-94,28)], "797085", 8)
    box(c, -96, -52, 192, 70, 22, "c5aeb7", 6)
    oval(c, 0, -12, 68, 42, "423448", 6)
    oval(c, 0, -12, 60, 34, "fff0d6", 4)
    for j in range(11):
        a = math.pi + j*math.pi/10
        path(c, [(math.cos(a)*52,-12+math.sin(a)*28),
                 (math.cos(a)*43,-12+math.sin(a)*21)], "614052", 3, line=True)
    path(c, [(-4,-16),(6,-15),(48,6),(5,-7)], "ea536d", 2)
    oval(c, 0, -12, 6, 5, "4f3548", 2)
    for points in (((-14,-43),(-9,-25),(-20,-14),(6,1),(12,17)),
                   ((-20,-14),(-39,-6),(-53,-10)), ((6,1),(24,-3),(32,-18),(55,-25))):
        path(c, points, "493650", 3, line=True)
    for x,y in ((-73,-65),(77,-72),(98,-52)):
        path(c, [(x,y),(x+12,y-9),(x+7,y+9)], "f6bed1", 3)
    c.restore()
    shock_ticks(c, 157, 556, 21, "ffb4d8")


def chest_portrait(c, x, y):
    c.save()
    c.translate(x, y)
    # The shoulder arc and the sleeves continue through the frame edge.
    c.move_to(-257, 373)
    c.curve_to(-253, 277,-244,224,-202,195)
    c.curve_to(-169,171,-124,167,-77,141)
    c.curve_to(-45,131,47,132,78,144)
    c.curve_to(112,162,170,174,209,198)
    c.curve_to(248,230,257,282,274,373)
    c.close_path()
    finish(c, "2479ef", 11)
    c.move_to(-247,370)
    c.curve_to(-237,285,-222,233,-194,215)
    c.curve_to(-197,264,-194,297,-182,370)
    c.close_path()
    finish(c, "1d53ad")
    c.move_to(135,370)
    c.curve_to(172,308,172,245,177,190)
    c.curve_to(237,206,248,258,267,370)
    c.close_path()
    finish(c, "1955b6")
    for sign in (-1, 1):
        path(c, [(sign*187,237),(sign*169,280),(sign*169,373)], "153565", 6, line=True)
    oval(c, 0, 158, 139, 58, "1a4e98", 9)
    oval(c, 0, 149, 112, 41, "11274d", 7)
    for sign in (-1, 1):
        c.save()
        c.scale(sign, 1)
        # The dark-blue wrinkle is pressed down by the padded green webbing.
        path(c, [(182,196),(165,240),(171,306),(198,344),(150,330),
                 (121,264),(142,203)], "143d83")
        for color, width in ((INK,53),("526a32",40),("91ad50",30)):
            c.move_to(124, 128)
            c.curve_to(157, 156,175,174,166,211)
            c.curve_to(155,254,135,296,136,373)
            c.set_source_rgb(*I.C(color))
            c.set_line_width(width)
            c.stroke()
        path(c, [(174,225),(163,255),(151,288)], "cada75", 3, line=True)
        box(c, 137, 254, 38, 33, 5, "e0b46c", 6)
        box(c, 145, 262, 22, 16, 3, "525334", 4)
        path(c, [(174,242),(199,237),(187,246)], "5ca8ff")
        path(c, [(122,269),(102,278),(116,261)], "1551a6")
        oval(c, 37, 196, 7, 6, "10254d", 2)
        path(c, [(38,196),(46,219),(43,247),(49,271+sign*8)], INK, 9, line=True)
        path(c, [(38,196),(46,219),(43,247),(49,271+sign*8)], "fff1ef", 5, line=True)
        box(c, 45, 268+sign*8, 8, 12, 2, "bbcce5", 2)
        c.restore()
    cel_ball(c, 0, 0, HERO_RADIUS, bcast.CAST["BEN"].head)
    portrait_face(c, bcast.CAST["BEN"], 0, 0, HERO_RADIUS, {}, 0)
    c.restore()


def pack_tag(c, x, y):
    path(c, [(x-5,y-38),(x+1,y-24),(x,y-11)], "f8d48f", 5, line=True)
    light(c, x, y, 67, "ffe45d", .58)
    bcast.star(c, x, y, 23)
    flash(c, x+27, y-24, 11, "fff6ba")
    flash(c, x-27, y+15, 7, "ffed9b")


def glow_band(hero):
    mask = hero.getchannel("A").resize((W,H), Image.Resampling.BOX)
    composite = Image.new("RGBA", hero.size)
    for distance, blur, opacity, color in (
        (7, 15, .92, (255,29,179)), (3, 5, .98, (255,42,182)), (1, 1, .95, (255,161,223)),
    ):
        spread = mask.filter(ImageFilter.MaxFilter(distance*2+1))
        spread = spread.filter(ImageFilter.GaussianBlur(blur)).resize(hero.size, Image.Resampling.BILINEAR)
        # Fade the shoulder rim into the lower crop.
        table = [round(i*opacity) for i in range(256)]
        spread = spread.point(table)
        fade = Image.new("L", (1,H*SS))
        fade.putdata([round(255 * I.clamp((660*SS-y)/(90*SS))) for y in range(H*SS)])
        tint = Image.new("RGBA", hero.size, (*color, 0))
        tint.putalpha(ImageChops.multiply(spread, fade.resize(hero.size)))
        composite.alpha_composite(tint)
    return composite


def quote(image, variant):
    parts = QUOTES[variant]
    title = "".join(parts)
    local_fonts = Path.home()/".local/share/fonts"
    font_path = local_fonts/"Fredoka.ttf"
    if not font_path.is_file():
        font_path = local_fonts/"NunitoHeavy.ttf"
    if not font_path.is_file():
        font_path = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    for size in range(154, 70, -1):
        font = ImageFont.truetype(str(font_path), size*SS)
        if font_path.name == "Fredoka.ttf":
            font.set_variation_by_name("Bold")
        bounds = font.getbbox(title, stroke_width=9*SS)
        if bounds[2]-bounds[0] <= (W-78)*SS and bounds[3]-bounds[1] <= 146*SS:
            break
    draw_at = ((W*SS-bounds[2]-bounds[0])/2, 20*SS-bounds[1])
    shadow = Image.new("RGBA", image.size)
    ImageDraw.Draw(shadow).text((draw_at[0],draw_at[1]+8*SS), title, font=font,
                                fill=(12,4,21,255), stroke_width=12*SS)
    image.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(SS*4)))
    draw = ImageDraw.Draw(image)
    draw.text(draw_at, title, font=font, fill="#fff9ff", stroke_width=9*SS, stroke_fill="#100918")
    prefix = ""
    for part, fill in zip(parts, ("#fffaff", "#ffde36", "#fffaff")):
        draw.text((draw_at[0]+font.getlength(prefix),draw_at[1]), part, font=font, fill=fill)
        prefix += part


def render(variant):
    x, y = 425, 373
    image = backdrop(variant)
    distant, c = layer()
    if variant == "A":
        for who, cx, floor, height in (("HOST",85,635,145),("REPORTER",155,639,177),
                                       ("EXTRA",798,640,142),("LILY",865,646,195)):
            rig = reaction(c, who, cx, floor, height, d=1 if cx < x else -1,
                           moment=.025, fx=False)
            if who in {"REPORTER", "EXTRA"}:
                hx, hy = rig["hands"]["r"]
                box(c, hx-5, hy-16, 14, 18, 3, "69627f", 3)
                oval(c, hx+2, hy-10, 4, 4, "d4b6e3", 2)
                mitten(c, hx, hy, height*.027, bcast.SKIN[who], 1)
                flash(c, hx+2, hy-10, 15)
        flash(c, 93, 534, 13)
        flash(c, 912, 506, 14)
    elif variant == "B":
        reaction(c, "COLE", 113, 620, 253, d=1, moment=.04)
        reaction(c, "LILY", 1185, 620, 251, moment=-.035)
    else:
        c.save()
        c.rectangle(850, 218, 126, 350)
        c.clip()
        reaction(c, "MOM", 921, 569, 302, moment=.035)
        c.restore()
        box(c, 964, 222, 24, 341, 3, "84556d", 6)
        oval(c, 974, 426, 5, 5, "ffc88b", 2)
        reaction(c, "LILY", 792, 608, 215, moment=-.04)
    image.alpha_composite(raster(distant).filter(ImageFilter.GaussianBlur(SS*.78)))

    scenery, c = layer()
    if variant == "C":
        scale_damage(c)
        for crack in ([(661,707),(718,694),(745,701),(774,674),(820,665),(852,644)],
                      [(774,674),(811,687),(861,682),(897,704),(934,708)],
                      [(820,665),(843,668),(870,651),(892,649)]):
            path(c, crack, "41283d", 6, line=True)
            path(c, [(px,py+3) for px,py in crack], "b77481", 2, line=True)
    else:
        if variant == "B":
            for dx, dy in ((0,0),(16,23),(33,44)):
                path(c, [(1119+dx,544+dy),(1174+dx,542+dy)], "ffb2d9", 4, line=True)
        else:
            for dx, dy in ((0,0),(23,29),(47,54)):
                path(c, [(738+dx,463+dy),(718+dx,481+dy)], "d09bbc", 4, line=True)
    backpack_shell(c, x, y+181)
    if variant == "A":
        reaction(c, "JAY", 1041, 627, 340)
    elif variant == "B":
        reaction(c, "JAY", 1016, 632, 336, gripping=True)
    else:
        c.save()
        c.translate(0, -5)
        c.save()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(0, 0, W, H+5)
        c.rectangle(1183, 498, 18, 46)
        c.clip()
        reaction(c, "DAD", 1190, 627, 382)
        c.restore()
        box(c, 1161, 451, 21, 17, 3, "9b8797", 2)
        path(c, [(1163,455),(1180,455)], "e4c1c5", 2, line=True)
        for px in (1173, 1204):
            for py in (571, 590, 608):
                path(c, [(px-7,py),(px+6,py)], "6e607c", 2, line=True)
        c.restore()
    image.alpha_composite(raster(scenery))
    hero, c = layer()
    chest_portrait(c, x, y)
    hero = raster(hero)
    image.alpha_composite(glow_band(hero))
    image.alpha_composite(hero)
    accent, c = layer()
    pack_tag(c, x+150, y+310)
    image.alpha_composite(raster(accent))
    quote(image, variant)
    return image.convert("RGB").resize((W,H), Image.Resampling.LANCZOS)


def audit_facings():
    autoqa.begin("arm pose facings", size=(W*SS,H*SS))
    _, c = layer()
    for d in (-1, 1):
        for who, height, gripping, moment in (
            ("JAY",340,False,0), ("JAY",336,True,0), ("MOM",302,False,.035),
            ("LILY",251,False,-.035), ("LILY",215,False,-.04),
            ("DAD",382,False,0), ("COLE",253,False,.04),
            ("HOST",145,False,.025), ("REPORTER",177,False,.025),
            ("EXTRA",142,False,.025), ("LILY",195,False,.025),
        ):
            reaction(c, who, 640, 720, height, d=d, gripping=gripping, moment=moment)
    return [issue for issue in autoqa.end() if issue[0] in {"ELBOW","HANDS_LOW"}]


def main():
    OUT.mkdir(exist_ok=True)
    sheet = Image.new("RGB",(W,H*3))
    with thumbnail_rig():
        issues = audit_facings()
        for row, variant in enumerate(QUOTES):
            autoqa.begin(variant, size=(W*SS,H*SS))
            image = render(variant)
            issues.extend(issue for issue in autoqa.end() if issue[0] in {"ELBOW","HANDS_LOW"})
            image.save(OUT/f"thumb_{variant}.png")
            sheet.paste(image,(0,row*H))
    sheet.save(OUT/"thumb_sheet.jpg",quality=94,subsampling=0)
    if issues:
        raise SystemExit(issues)
    print("Rendered A, B and C. HANDS_LOW and ELBOW clear in both facings.")


if __name__ == "__main__":
    main()
