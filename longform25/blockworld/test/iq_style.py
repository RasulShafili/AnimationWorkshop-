"""Block World frame in the reference style (owner 2026-11-29): muted blurred block background + sharp characters with black
square heads, white eyes, warm rim light, capsule torsos, stick limbs; glass stat panel; caption with one lime keyword."""
import sys; sys.path.insert(0, "/home/rasul/Desktop/Animations/longform25/blockworld")
from bw2 import *
from PIL import Image, ImageFilter, ImageEnhance
import numpy as np
OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/blockworld/test_sekiller/"
B = 72
def to_pil(sf): a = np.ndarray((H, W, 4), np.uint8, sf.get_data()); return Image.fromarray(a[:, :, 2::-1].copy())
def to_cairo(im):
    a = np.array(im.convert("RGB")); b = np.zeros((H, W, 4), np.uint8); b[:, :, 0] = a[:, :, 2]; b[:, :, 1] = a[:, :, 1]; b[:, :, 2] = a[:, :, 0]; b[:, :, 3] = 255
    return cairo.ImageSurface.create_for_data(bytearray(b.tobytes()), cairo.FORMAT_ARGB32, W, H)
def background(night=False):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); rng = random.Random(11)
    if night: sky(c, "101838", "2a3a5c")
    else: sky(c, "8fb8d0", "e8dcc0")
    for x, y, s in ((140, 170, 60), (620, 110, 46), (1080, 200, 66)): cloud(c, x, y, s)
    far_layer(c, 560, 230, 140, C("8a9cb0"), 1); far_layer(c, 640, 130, 110, C("7a9a70"), 2)
    hm = [3, 3, 2, 2, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 3, 3, 3, 3]; base = 880; x0 = -20
    tree(c, x0 + 2 * B, base - 2 * B, B, random.Random(3), 4, "apple"); tree(c, x0 + 22 * B, base - 2 * B, B, random.Random(8), 5)
    terrain(c, x0, B, hm, base, rng)
    im = to_pil(sf); im = ImageEnhance.Color(im).enhance(.62); im = ImageEnhance.Brightness(im).enhance(.86 if not night else .7)
    im = im.filter(ImageFilter.GaussianBlur(7))                                     # depth of field: background soft, cast sharp
    return to_cairo(im), base
def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *C(col), a); g.add_color_stop_rgba(1, *C(col), 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def char(c, x, y, s, shirt, pants, shoes, face="neutral", hat=None, arms="down", look=1, held=None):
    """reference-style character with a SQUARE head (our block-world twist): black head, white eyes, warm rim light"""
    ink = (.06, .06, .08); hs = s * .82; ty = y - s * .95; hy = ty - s * 1.05 - s * .08 - hs
    for dx in (-.12, .12): c.move_to(x + dx * s, ty); c.line_to(x + dx * s * 1.1, y - s * .06); c.set_source_rgb(*ink); c.set_line_width(s * .09); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for dx in (-.12, .12): c.save(); c.translate(x + dx * s * 1.1 + s * .04 * look, y - s * .03); c.scale(1, .55); c.arc(0, 0, s * .1, 0, 7); c.restore(); c.set_source_rgb(*C(shoes)); c.fill()
    tw, th = s * .5, s * 1.05; r = tw / 2; c.new_path(); c.arc(x, ty - th + r, r, math.pi, 0); c.arc(x, ty - r * .6, r, 0, math.pi); c.close_path(); c.set_source_rgb(*C(shirt)); c.fill()
    c.new_path(); c.arc(x + r * .55 * look, ty - th * .55, r * .12, 0, 7); c.set_source_rgba(1, 1, 1, .0); c.fill()
    c.move_to(x + r * .78 * look, ty - th + r); c.line_to(x + r * .78 * look, ty - r); c.set_source_rgba(1, 1, 1, .28); c.set_line_width(s * .035); c.stroke()
    sh = (x, ty - th * .82)
    for sg in (-1, 1):
        if arms == "hips": pts = [(sh[0] + sg * r * .8, sh[1]), (sh[0] + sg * s * .55, sh[1] + s * .35), (sh[0] + sg * r * .9, sh[1] + s * .62)]
        elif arms == "up" and sg == look: pts = [(sh[0] + sg * r * .8, sh[1]), (sh[0] + sg * s * .5, sh[1] - s * .3), (sh[0] + sg * s * .55, sh[1] - s * .75)]
        else: pts = [(sh[0] + sg * r * .8, sh[1]), (sh[0] + sg * s * .42, sh[1] + s * .45), (sh[0] + sg * s * .4, sh[1] + s * .85)]
        c.move_to(*pts[0]); c.line_to(*pts[1]); c.line_to(*pts[2]); c.set_source_rgb(*ink); c.set_line_width(s * .075); c.stroke(); c.arc(*pts[2], s * .07, 0, 7); c.fill()
        if held and sg == look: held(c, pts[2])
    c.move_to(x, ty - th + s * .02); c.line_to(x, hy + hs); c.set_source_rgb(*ink); c.set_line_width(s * .08); c.stroke()
    hx = x - hs / 2; c.new_path(); c.rectangle(hx, hy, hs, hs); c.set_source_rgb(*ink); c.fill()
    c.new_path(); c.rectangle(hx + hs - hs * .1 if look > 0 else hx, hy + hs * .06, hs * .1, hs * .88); c.set_source_rgb(*C("f0a060")); c.fill()   # rim light
    if hat == "spiky":
        for k in range(5): c.move_to(hx + hs * k / 5, hy + 2); c.line_to(hx + hs * (k + .5) / 5, hy - hs * (.24 if k % 2 else .32)); c.line_to(hx + hs * (k + 1) / 5, hy + 2); c.close_path(); c.set_source_rgb(*C("5a3420")); c.fill()
    elif hat == "cap": c.rectangle(hx - 4, hy - hs * .08, hs + 8, hs * .3); c.set_source_rgb(*C("20242c")); c.fill(); c.rectangle(hx + (hs if look > 0 else -hs * .4), hy + hs * .14, hs * .4, hs * .08); c.fill()
    elif hat == "braids":
        c.rectangle(hx - hs * .06, hy - hs * .08, hs * 1.12, hs * .3); c.set_source_rgb(*C("2a1c14")); c.fill()
        for bx_ in (hx - hs * .16, hx + hs * 1.02): c.rectangle(bx_, hy + hs * .15, hs * .16, hs * 1.1); c.fill()
    ex = x + hs * .1 * look; ey = hy + hs * .48
    for dx in (-hs * .19, hs * .19):
        if face == "happy": c.new_path(); c.arc(ex + dx, ey + hs * .04, hs * .11, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(1, 1, 1); c.set_line_width(hs * .07); c.stroke()
        else:
            c.save(); c.translate(ex + dx, ey); c.scale(1, 1.25 if face == "shock" else 1.12); c.arc(0, 0, hs * (.13 if face == "shock" else .115), 0, 7); c.restore(); c.set_source_rgb(1, 1, 1); c.fill()
            c.arc(ex + dx + hs * .03 * look, ey + hs * .01, hs * .05, 0, 7); c.set_source_rgb(*ink); c.fill()
        if face == "det": c.move_to(ex + dx - hs * .13, ey - hs * .2 - (0 if dx < 0 else hs * .04)); c.line_to(ex + dx + hs * .12, ey - hs * .16 - (hs * .04 if dx < 0 else 0)); c.set_source_rgb(1, 1, 1); c.set_line_width(hs * .05); c.stroke()
    if face == "shock": c.save(); c.translate(ex, hy + hs * .8); c.scale(1, 1.3); c.arc(0, 0, hs * .06, 0, 7); c.restore(); c.set_source_rgb(*C("d06060")); c.fill()
    if face == "happy": c.new_path(); c.arc(ex, hy + hs * .7, hs * .12, .2, math.pi - .2); c.set_source_rgb(1, 1, 1); c.set_line_width(hs * .05); c.stroke()
def panel(c, x, y, rows):
    w, h = 470, 64 * len(rows) + 30; c.new_path(); c.arc(x + 22, y + 22, 22, math.pi, 1.5 * math.pi); c.arc(x + w - 22, y + 22, 22, 1.5 * math.pi, 0); c.arc(x + w - 22, y + h - 22, 22, 0, .5 * math.pi); c.arc(x + 22, y + h - 22, 22, .5 * math.pi, math.pi); c.close_path()
    c.set_source_rgba(.06, .08, .16, .78); c.fill_preserve(); c.set_source_rgba(.45, .65, 1, .95); c.set_line_width(3); c.stroke()
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for k, (a, b, col) in enumerate(rows):
        yy = y + 62 + k * 64; c.set_font_size(34); c.set_source_rgb(.88, .9, .95); c.move_to(x + 30, yy); c.show_text(a)
        c.set_font_size(38); e = c.text_extents(b); c.set_source_rgb(*C(col)); c.move_to(x + w - 30 - e.width, yy); c.show_text(b)
def caption(c, words, key):
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(58)
    tot = sum(c.text_extents(w_ + " ").x_advance for w_ in words); x = W / 2 - tot / 2; y = 1010
    for w_ in words:
        c.move_to(x, y); c.text_path(w_); c.set_source_rgb(0, 0, 0); c.set_line_width(10); c.stroke_preserve(); c.set_source_rgb(*(C("c6ff4a") if w_ == key else (1, 1, 1))); c.fill(); x += c.text_extents(w_ + " ").x_advance
def frame(path, night=False):
    bg, base = background(night); sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); c.set_source_surface(bg); c.paint()
    if night: glow(c, 1500, 700, 520, "ffb060", .25)
    else: glow(c, 1340, 150, 700, "fff0c0", .35)
    def wsword(c, p): c.save(); c.translate(*p); c.rotate(-.6); c.rectangle(-7, -150, 14, 150); c.set_source_rgb(*C("b8864e")); c.fill(); c.rectangle(-22, -8, 44, 12); c.set_source_rgb(*C("6a4a2a")); c.fill(); c.restore()
    char(c, 760, base, 150, "f0862a", "2a3048", "c0302a", face="det", hat="spiky", arms="up", look=1, held=wsword)
    char(c, 1060, base, 140, "8f5ad0", "2a2438", "e86a9a", face="happy", hat="braids", arms="hips", look=-1)
    char(c, 1330, base, 150, "2fa36a", "1e2a3a", "f4f4f4", face="shock", hat="cap", arms="down", look=-1)
    r = random.Random(5)
    for _ in range(60): x, y = r.random() * W, r.random() * H; c.arc(x, y, 1 + 3 * r.random(), 0, 7); c.set_source_rgba(1, 1, .9, .25 + .35 * r.random()); c.fill()
    g = cairo.RadialGradient(W / 2, H / 2, H * .35, W / 2, H / 2, H * .95); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .55); c.set_source(g); c.paint()
    panel(c, 1380, 60, [("LIVES", "3", "ff5a5a"), ("DAY", "1", "ffd24a"), ("SWORD", "WOOD", "c6ff4a")])
    caption(c, ["A", "sad,", "wooden", "sword."], "wooden")
    sf.write_to_png(path)
frame(OUT + "REF_STYLE_day1.png"); print("ok")
