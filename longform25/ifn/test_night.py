"""Calibration 2: night living-room two-shot (sad/cry), plus a strip of the power-disc effect. → out/test_night.png, out/power_strip.png"""
import os, sys, math, cairo
from PIL import Image, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(__file__))
from ifnlib import *
OUT = os.path.join(os.path.dirname(__file__), "out")


def room(c):
    c.rectangle(0, 0, W, H); c.set_source_rgb(*C("c9a789")); c.fill()                 # warm wall
    for i in range(0, W, 46): c.rectangle(i, 0, 2, 760); c.set_source_rgba(.55, .4, .3, .12); c.fill()
    rrect(c, 560, 170, 800, 360, 6); c.set_source_rgb(*C("5d4a3c")); c.fill()                         # window frame
    g = cairo.LinearGradient(0, 185, 0, 515); g.add_color_stop_rgb(0, *C("3a3566")); g.add_color_stop_rgb(.6, *C("8a5f8c")); g.add_color_stop_rgb(1, *C("d79a86"))
    rrect(c, 575, 185, 770, 330, 4); c.set_source(g); c.fill()
    for hx, hw, hh in ((600, 220, 90), (860, 260, 110), (1150, 200, 80)):                                # houses outside
        c.rectangle(hx, 515 - hh, hw, hh); c.set_source_rgb(*C("4a4566")); c.fill()
        c.new_path(); c.move_to(hx - 10, 515 - hh); c.line_to(hx + hw / 2, 515 - hh - 40); c.line_to(hx + hw + 10, 515 - hh); c.close_path(); c.fill()
        rrect(c, hx + hw * .4, 515 - hh * .7, 26, 22, 2); c.set_source_rgb(*C("f2c46a")); c.fill()
    c.new_path(); c.arc(1180, 300, 26, 0, 7); c.set_source_rgb(*C("f7e3b0")); c.fill()                # moon
    for xx in (950, 1155): c.rectangle(xx - 5, 185, 10, 330); c.set_source_rgb(*C("5d4a3c")); c.fill()
    c.rectangle(0, 760, W, 320); c.set_source_rgb(*C("8a6a52")); c.fill()                                # floor
    c.new_path(); ell(c, 960, 960, 760, 120); c.set_source_rgb(*C("4f6a62")); c.fill()                  # rug
    # lamp
    c.rectangle(420, 260, 8, 500); c.set_source_rgb(*C("6a5a4a")); c.fill()
    c.new_path(); c.move_to(370, 270); c.line_to(478, 270); c.line_to(455, 180); c.line_to(393, 180); c.close_path(); c.set_source_rgb(*C("f4e2b8")); c.fill()


def couch(c):
    # sharp mid-layer couch in character coordinates (seat top ≈ hips)
    rrect(c, 640, 700, 640, 210, 30); c.set_source_rgb(*C("8a7aa8")); c.fill_preserve(); c.set_source_rgb(*C("6a5a88")); c.set_line_width(4); c.stroke()
    rrect(c, 610, 790, 90, 160, 26); c.set_source_rgb(*C("7a6a98")); c.fill(); rrect(c, 1220, 790, 90, 160, 26); c.fill()
    rrect(c, 680, 885, 560, 85, 18); c.set_source_rgb(*C("9a8ab8")); c.fill()
    for xx in (700, 1220): c.rectangle(xx, 965, 14, 40); c.set_source_rgb(*C("4a3a30")); c.fill()



def grade_night(im):
    im = ImageEnhance.Color(im).enhance(.62); im = ImageEnhance.Brightness(im).enhance(.62)
    w, h = im.size; import numpy as np
    a = np.array(im).astype(np.float32); yy, xx = np.mgrid[0:h, 0:w]
    pool = np.exp(-(((xx - 420) / 520) ** 2 + ((yy - 300) / 420) ** 2))                     # warm lamp pool
    a[..., 0] *= 1 + .55 * pool; a[..., 1] *= 1 + .4 * pool; a[..., 2] *= 1 + .15 * pool
    a[..., 2] = a[..., 2] * 1.08 + 6                                                             # navy cast
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def main():
    bg = surf(W, H); room(cairo.Context(bg))
    sf = from_pil(to_pil(bg).convert("RGB").filter(ImageFilter.GaussianBlur(9))); c = cairo.Context(sf)   # emotional close-up: bg sigma ~9
    c.save(); c.translate(960, 1080); c.scale(1.45, 1.45); c.translate(-960, -1080)
    couch(c)
    MOM = Ch("MOM", "4f9a96", hair="bun", hair_col="5a3a24")
    SIS = Ch("SIS", "8a63b0", hair="buns", hair_col="6a4028")
    draw_char(c, MOM, 830, 1010, 560, {"sit": True, "face": .45, "look": (.7, .2), "emo": "sad", **LAP})
    draw_char(c, SIS, 1095, 1015, 440, {"sit": True, "face": -.3, "look": (-.2, .5), "emo": "cry", **LAP})
    c.restore()
    im = vignette(grade_night(to_pil(sf).convert("RGB")), .42); im.save(os.path.join(OUT, "test_night.png"))
    # power strip: plain cardboard box → gold chest, frames 0..27
    tiles = []
    for k in (0, 2, 4, 6, 9, 12, 16, 22):
        s2 = surf(480, 360); c2 = cairo.Context(s2); c2.set_source_rgb(*C("cfc6b8")); c2.paint()
        def old(cc): rrect(cc, 170, 170, 140, 110, 6); fill_line(cc, C("b88a5a"), 3)
        def new(cc):
            rrect(cc, 160, 160, 160, 120, 12); fill_line(cc, C("e8b84a"), 3, C("a8781a"))
            for j in range(4): cc.new_path(); cc.arc(185 + j * 37, 200, 9, 0, 7); cc.set_source_rgb(.55, .85, 1); cc.fill()
        power_disc(c2, 240, 225, k, new, old, 400, s=.45)
        if k >= 9: sparkles(c2, 240, 215, k)
        tiles.append(to_pil(s2).convert("RGB"))
    strip = Image.new("RGB", (480 * 4, 360 * 2))
    for i, t in enumerate(tiles): strip.paste(t, ((i % 4) * 480, (i // 4) * 360))
    strip.save(os.path.join(OUT, "power_strip.png"))
    ref = Image.open(os.path.join(os.path.dirname(__file__), "../../refs_watch/ifnation/meas/f_1149.png")).convert("RGB")
    cmp_ = Image.new("RGB", (1920, 540)); cmp_.paste(ref.resize((960, 540)), (0, 0)); cmp_.paste(im.resize((960, 540)), (960, 0)); cmp_.save(os.path.join(OUT, "compare_night.png"))


if __name__ == "__main__": main()
