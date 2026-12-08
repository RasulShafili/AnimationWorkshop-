"""Calibration frame: our ifnlib characters in a running-track set, compared side by side with the reference frame
refs_watch/ifnation/meas/f_110.png.  python3 test_track.py → out/test_track.png, out/compare_track.png"""
import os, sys, math, cairo
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from ifnlib import *

OUT = os.path.join(os.path.dirname(__file__), "out"); os.makedirs(OUT, exist_ok=True)


def track_set(c):
    g = cairo.LinearGradient(0, 0, 0, 640); g.add_color_stop_rgb(0, *C("8eaac3")); g.add_color_stop_rgb(1, *C("d9c6ae"))
    c.rectangle(0, 0, W, 700); c.set_source(g); c.fill()
    for cx_, cy_, s in ((420, 60, 1.), (1500, 110, .8)):                     # soft clouds
        for dx, dy, r in ((-60, 10, 45), (0, 0, 62), (65, 12, 44)):
            c.new_path(); c.arc(cx_ + dx * s, cy_ + dy * s, r * s, 0, 7); c.set_source_rgba(1, 1, 1, .55); c.fill()
    # school building far
    c.rectangle(0, 470, 1250, 170); c.set_source_rgb(*C("e9dcc6")); c.fill()
    c.rectangle(0, 470, 1250, 26); c.set_source_rgb(*C("3a4a78")); c.fill()
    for i in range(14):
        rrect(c, 30 + i * 88, 520, 60, 40, 4); c.set_source_rgb(*C("a9c3dd")); c.fill()
    rrect(c, 860, 505, 170, 70, 6); c.set_source_rgb(*C("2f3d6b")); c.fill(); rrect(c, 900, 522, 90, 34, 4); c.set_source_rgb(1, 1, 1); c.fill()
    # bleachers
    for r_ in range(5):
        c.rectangle(0, 600 + r_ * 12, 760, 7); c.set_source_rgb(*mix(C("8b97ad"), (1, 1, 1), r_ * .08)); c.fill()
    # fence + tree
    for i in range(40): c.rectangle(1260 + i * 17, 600, 2, 50); c.set_source_rgba(.6, .62, .64, .7); c.fill()
    c.rectangle(1260, 600, 680, 2); c.fill()
    c.rectangle(1693, 560, 8, 90); c.set_source_rgb(*C("6a4a30")); c.fill()
    for dx, dy, r in ((-30, -20, 40), (25, -25, 42), (0, -55, 40), (-10, 5, 34), (30, 5, 30)):
        c.new_path(); c.arc(1697 + dx, 560 + dy, r, 0, 7); c.set_source_rgb(*C("d9a441")); c.fill_preserve(); c.set_source_rgb(*C("b8862c")); c.set_line_width(2); c.stroke()
    # grass field
    g = cairo.LinearGradient(0, 640, 0, 760); g.add_color_stop_rgb(0, *C("6e8f52")); g.add_color_stop_rgb(1, *C("5d8046"))
    c.rectangle(0, 640, W, 140); c.set_source(g); c.fill()
    # track (perspective lanes)
    c.new_path(); c.move_to(0, 740); c.curve_to(600, 720, 1400, 700, W, 690); c.line_to(W, H); c.line_to(0, H); c.close_path()
    c.set_source_rgb(*C("b4604a")); c.fill()
    for i in range(6):
        yy = 760 + i * (60 + i * 22)
        c.new_path(); c.move_to(0, yy); c.curve_to(600, yy - 18 + i * 4, 1400, yy - 34 + i * 6, W, yy - 44 + i * 8)
        c.set_source_rgba(1, 1, 1, .9); c.set_line_width(5 + i * 1.6); c.stroke()
    c.new_path(); c.move_to(240, 760); c.line_to(120, 1080); c.set_line_width(7); c.stroke()


def main():
    bg = surf(W, H); bc = cairo.Context(bg); track_set(bc)
    bgim = to_pil(bg).convert("RGB").filter(ImageFilter.GaussianBlur(2.2))      # mid-shot bg: sigma ~2
    sf = from_pil(bgim); c = cairo.Context(sf)
    # cast (our own: hero colour = yellow here only to compare against the reference)
    HERO = Ch("HERO", "e7bc27", laces="d9a441")
    RED = Ch("RED", "c85047", hair="beanie", hair_col="3a4f8a")
    PURP = Ch("PURP", "885fa6", hair="braids", hair_col="8a5a2a", head="3a2a24")
    BLUE = Ch("BLUE", "3d7fc4")
    draw_char(c, BLUE, -20, 1010, 700, {"face": .6})
    draw_char(c, PURP, 205, 990, 690, {"face": .7, "look": (.8, 0)})
    draw_char(c, RED, 740, 925, 620, {"face": .8, "look": (.9, .4), "lean": .32, "la": (-.25, -.1), "ra": (.3, .1)})
    draw_char(c, HERO, 1230, 935, 655, {"face": -.6, "look": (-.6, -.1), "emo": "smile"})
    # a speech bubble mid-typing
    bubble(c, "Where did you get those?", 4, 900, 240, (790, 360), 6)
    im = vignette(to_pil(sf), .85); im.save(os.path.join(OUT, "test_track.png"))
    ref = Image.open(os.path.join(os.path.dirname(__file__), "../../refs_watch/ifnation/meas/f_110.png")).convert("RGB")
    cmp_ = Image.new("RGB", (1920, 540)); cmp_.paste(ref.resize((960, 540)), (0, 0)); cmp_.paste(im.resize((960, 540)), (960, 0))
    cmp_.save(os.path.join(OUT, "compare_track.png"))


if __name__ == "__main__": main()
