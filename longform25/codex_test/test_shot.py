"""Render the four-second kitchen dialogue shot and its contact sheet."""
import math
from pathlib import Path
import subprocess
import sys

import cairo
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "ifn"))

from ifnlib import C, Ch, H, LAP, W, bubble, draw_char, ease, ell, fill_line, rrect, surf

FPS = 24
FRAME_COUNT = 4 * FPS
OUT = HERE / "out"
FRAMES = OUT / "frames"
LINE = "Wait. Grandma is twelve?!"
WORD_FRAMES = (0, 12, 25, 38)
HERO = Ch("Hero", "286ce1", hair_col="382820")
FRIEND = Ch("Best friend", "e87937", hair="curly", hair_col="392620", head="9e6449")


def rect(c, x, y, w, h, color, radius=0, edge=None):
    if radius:
        rrect(c, x, y, w, h, radius)
    else:
        c.rectangle(x, y, w, h)
    if edge:
        fill_line(c, C(color), 2, C(edge))
    else:
        c.set_source_rgb(*C(color))
        c.fill()


def oval(c, x, y, rx, ry, color, angle=0):
    ell(c, x, y, rx, ry, angle)
    c.set_source_rgb(*C(color))
    c.fill()


def polygon(c, points, color):
    c.move_to(*points[0])
    for point in points[1:]:
        c.line_to(*point)
    c.close_path()
    c.set_source_rgb(*C(color))
    c.fill()


def stroke(c, points, color, width):
    c.move_to(*points[0])
    for point in points[1:]:
        c.line_to(*point)
    c.set_source_rgb(*C(color))
    c.set_line_width(width)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.stroke()


def mug(c, x, y, color):
    ell(c, x + 18, y - 26, 10, 9)
    c.set_source_rgb(*C(color))
    c.set_line_width(5)
    c.stroke()
    rect(c, x - 18, y - 39, 38, 39, color, 7)
    oval(c, x + 1, y - 37, 16, 3, "fbebd5")


def plant(c, x, y):
    for dx, dy, angle in [(-23, -55, .8), (0, -68, 0), (23, -54, -.8)]:
        stroke(c, [(x, y - 18), (x + dx, y + dy)], "6e8c52", 3)
        oval(c, x + dx, y + dy, 9, 19, "809d62", angle)
    polygon(c, [(x - 23, y - 31), (x + 23, y - 31),
                (x + 17, y), (x - 17, y)], "c97559")
    rect(c, x - 26, y - 36, 52, 10, "dc9171", 4)


def kitchen(c):
    rect(c, 0, 0, W, H, "f6eddd")
    rect(c, 0, 473, W, 258, "f8f6e9")
    for y in range(479, 732, 44):
        stroke(c, [(0, y), (W, y)], "e9e4d6", 2)
        offset = ((y - 479) // 44 % 2) * 55
        for x in range(offset, W, 110):
            stroke(c, [(x, y), (x, min(y + 44, 731))], "e9e4d6", 2)

    rect(c, 0, 758, W, 322, "ecd0aa")
    for y in (793, 840, 901, 976, 1060):
        stroke(c, [(0, y), (W, y)], "dfbc94", 2)
    for x in range(-400, 2401, 250):
        stroke(c, [(960 + (x - 960) * .48, 758), (x, H)], "dfbc94", 2)
    rect(c, 0, 731, W, 27, "decbb1")
    rect(c, 0, 731, W, 5, "fff5e2")

    # Window with a garden view, sill and plant.
    rect(c, 738, 135, 544, 325, "e1ccb3", 10)
    rect(c, 751, 145, 518, 298, "fffaf1", 8, "cbbba7")
    rect(c, 767, 161, 486, 267, "cde7e4")
    c.save()
    c.rectangle(767, 161, 486, 267)
    c.clip()
    for x, y in [(846, 216), (1105, 205)]:
        oval(c, x, y, 53, 12, "f3f7ec")
        oval(c, x - 12, y - 7, 26, 15, "f3f7ec")
    oval(c, 885, 455, 215, 111, "b7cd9b")
    oval(c, 1154, 455, 223, 132, "a9c58f")
    c.restore()
    rect(c, 997, 158, 12, 275, "fffaf1")
    rect(c, 765, 289, 490, 12, "fffaf1")
    rect(c, 733, 433, 553, 17, "fffaf1", 5, "cbbba7")
    plant(c, 1207, 432)

    # Base cabinets, worktop, and sink.
    rect(c, 348, 515, 1550, 226, "8a9f79")
    rect(c, 348, 713, 1550, 29, "788c69")
    for x in range(361, 1870, 151):
        rect(c, x, 527, 139, 172, "aebd98", 6, "899e77")
        rect(c, x + 42, 542, 55, 5, "63765c", 2)
        rect(c, x + 10, 560, 119, 128, "b9c7a6", 4, "9caf8c")
    rect(c, 329, 494, 1589, 29, "e4c39e", 6, "bca285")
    rect(c, 329, 494, 1589, 10, "f6dec0", 4)
    oval(c, 1068, 496, 97, 8, "a18975")
    oval(c, 1068, 494, 84, 5, "748783")
    c.move_to(1102, 493)
    c.line_to(1102, 456)
    c.curve_to(1102, 431, 1068, 431, 1068, 450)
    c.line_to(1068, 454)
    c.set_source_rgb(*C("82948e"))
    c.set_line_width(8)
    c.stroke()

    # Fridge, handles, magnets and a note.
    rect(c, 142, 188, 265, 565, "cabcae", 18)
    rect(c, 130, 176, 261, 559, "f1f2e9", 16, "a5aea2")
    rect(c, 139, 184, 239, 149, "fafaf0", 12)
    rect(c, 139, 347, 239, 380, "fafaf0", 12)
    rect(c, 131, 335, 259, 9, "a5aea2")
    rect(c, 151, 266, 11, 54, "89998c", 5)
    rect(c, 151, 363, 11, 84, "89998c", 5)
    rect(c, 231, 399, 72, 91, "f3d591", 3)
    oval(c, 266, 399, 9, 9, "c26554")
    oval(c, 315, 460, 8, 8, "81a179")
    for y in (424, 437, 450):
        stroke(c, [(244, y), (288, y)], "c7a76d", 2)

    # Open shelves and counter props.
    for y in (248, 363):
        for x in (1438, 1728):
            rect(c, x, y, 10, 25, "b49171", 2)
        rect(c, 1397, y - 6, 383, 13, "cda783", 4)
    for x, w, height, color in [(1430, 43, 65, "e1ae79"),
                                 (1489, 55, 46, "a6bb8f"),
                                 (1557, 44, 55, "d69474")]:
        rect(c, x, 242 - height, w, height, color, 8)
        rect(c, x - 2, 236 - height, w + 4, 10, "a77e61", 4)
        rect(c, x + 8, 225 - height / 2, w - 16, 11, "f6e7d0", 3)
    for y in (350, 344, 338):
        oval(c, 1484, y, 47, 6, "c3cdc1")
        oval(c, 1484, y - 2, 44, 4, "f4f3df")
    mug(c, 1605, 357, "ce886d")
    mug(c, 1671, 357, "9ea980")

    rect(c, 443, 411, 83, 83, "cda27a", 10, "ad8260")
    oval(c, 485, 423, 5, 5, "8e6b52")
    mug(c, 422, 493, "a8b57f")
    rect(c, 1474, 440, 100, 54, "c3c8b9", 7, "8d9b89")
    rect(c, 1486, 445, 64, 4, "737e72", 2)
    oval(c, 1559, 474, 5, 5, "bf7657")
    for x, y in [(1637, 469), (1667, 468), (1650, 460)]:
        oval(c, x, y, 14, 13, "dc9c47")
    polygon(c, [(1612, 474), (1689, 474), (1670, 494), (1632, 494)], "c67559")
    plant(c, 1800, 494)


def chair(c, x, seat_y, floor_y):
    oval(c, x, floor_y - 1, 91, 9, "dbc09e")
    for side in (-1, 1):
        stroke(c, [(x + side * 75, seat_y - 171),
                   (x + side * 66, seat_y + 6),
                   (x + side * 79, floor_y - 5)], "997457", 15)
    rect(c, x - 88, seat_y - 170, 176, 49, "ca9e75", 11, "a57c5b")
    for dx in (-43, 0, 43):
        stroke(c, [(x + dx, seat_y - 123), (x + dx, seat_y)], "b48964", 10)
    rect(c, x - 95, seat_y, 190, 24, "bb8d64", 8, "946e53")
    rect(c, x - 92, seat_y + 1, 184, 10, "e0b58b", 5)


def dining_area(c):
    chair(c, 1033, 767, 884)
    chair(c, 1410, 810, 936)
    oval(c, 1033, 930, 223, 15, "dec19d")
    for x, y, length in [(866, 748, 183), (1176, 748, 183),
                         (915, 729, 140), (1134, 729, 140)]:
        stroke(c, [(x, y), (x, y + length)], "a67957", 19)
    rect(c, 839, 713, 369, 53, "b98a62", 9, "9e7556")
    polygon(c, [(839, 721), (875, 681), (1172, 681), (1208, 721)], "e5ba8e")
    rect(c, 839, 720, 369, 16, "d1a073", 5)
    oval(c, 978, 701, 47, 12, "c99e78")
    oval(c, 978, 698, 45, 10, "f6f0dc")
    oval(c, 978, 698, 26, 6, "e7dfc8")
    mug(c, 1104, 706, "a76a53")


def blink(frame, center):
    return ease(1 - abs(frame - center) / 3)


def short_hair(c, head):
    """A fitted sweep across the crown, above the face."""
    x, y, radius = head
    c.save()
    c.translate(x, y)
    c.scale(radius, radius)
    c.move_to(-.91, -.45)
    c.curve_to(-.78, -.88, -.39, -1.08, -.04, -1.03)
    c.curve_to(.25, -1.13, .72, -.91, .90, -.50)
    c.curve_to(.66, -.57, .46, -.67, .33, -.81)
    c.curve_to(.09, -.57, -.49, -.48, -.91, -.45)
    c.close_path()
    fill_line(c, HERO.hair_col, .025, C("2e211d"))
    c.restore()


def frame(index):
    t = index / FPS
    surface = surf(W, H)
    c = cairo.Context(surface)
    zoom = 1 + .03 * t
    c.translate(W / 2, H / 2)
    c.scale(zoom, zoom)
    c.translate(-W / 2, -H / 2)
    kitchen(c)
    dining_area(c)

    emphasis = ease((t - .26) / .49) * ease((2.48 - t) / .52)
    mouth = (.5 + .5 * math.cos(index * math.tau / 5)) if t < 2 else 0
    hero = draw_char(c, HERO, 625, 941, 556, {
        "face": .61, "look": (.8, .23), "mouth": mouth,
        "blink": blink(index, 30), "la": (-.13, .08),
        "ra": (.12 + .63 * emphasis, .91 * emphasis),
    }, t)
    short_hair(c, hero["head"])
    draw_char(c, FRIEND, 1410, 940, 558, {
        **LAP, "sit": True, "face": -.56, "look": (-.9, -.52),
        "blink": blink(index, 63),
    }, t)

    hx, hy, radius = hero["head"]
    shown = sum(index >= start for start in WORD_FRAMES)
    bubble(c, LINE, shown, 995, 368, (hx + radius * 1.05, hy + radius * .34),
           index, size=39, maxw=570)
    return surface


def main():
    FRAMES.mkdir(parents=True, exist_ok=True)
    samples = (0, 12, 30, 43, 63, 95)
    tile_w, tile_h = 528, 297
    sheet = Image.new("RGB", (3 * tile_w, 2 * tile_h))
    for index in range(FRAME_COUNT):
        path = FRAMES / f"{index:04d}.png"
        frame(index).write_to_png(str(path))
        if index in samples:
            slot = samples.index(index)
            with Image.open(path) as source:
                tile = source.resize((tile_w, tile_h), Image.Resampling.LANCZOS)
                sheet.paste(tile, (slot % 3 * tile_w, slot // 3 * tile_h))

    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-framerate", str(FPS),
        "-i", str(FRAMES / "%04d.png"), "-frames:v", str(FRAME_COUNT),
        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(OUT / "test_shot.mp4"),
    ], check=True)
    sheet.save(OUT / "sheet.jpg", quality=94, subsampling=0)


if __name__ == "__main__":
    main()
