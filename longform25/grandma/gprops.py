"""grandma props + custom sets (world coords, floor y=1120)."""
import math, cairo, random
from gcore import *
YF = 1120
def B(fn): fn.behind = True; return fn
def txt(c, s, x, y, size=30, col=(0.1, .1, .12), anchor=.5, font="Nunito Heavy"):
    c.select_font_face(font, 0, 1); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - e.x_advance * anchor, y); c.set_source_rgb(*col); c.show_text(s)
def box(c, x, y, w, h, col, r=8, lc=None): rrect(c, x, y, w, h, r); fill_line(c, C(col) if isinstance(col, str) else col, 3, C(lc) if lc else None)

def desk(c, x, yf=YF, w=230):                           # front-view school desk drawn OVER a seated kid's lap
    box(c, x - w / 2, yf - 210, w, 26, "c8a46a", 6); box(c, x - w / 2 + 14, yf - 186, 14, 186, "7a7f8a", 3); box(c, x + w / 2 - 28, yf - 186, 14, 186, "7a7f8a", 3)
def chair_back(c, x, yf=YF): box(c, x - 70, yf - 330, 140, 150, "4a6ab0", 10); box(c, x - 75, yf - 190, 150, 22, "3a5aa0", 6)
def table(c, x0, x1, y, col="b08a5a"): box(c, x0, y, x1 - x0, 24, col, 6); box(c, x0 + 20, y + 24, 16, YF - y - 24, "6a5a4a", 3); box(c, x1 - 36, y + 24, 16, YF - y - 24, "6a5a4a", 3)
def cake(c, x, y, n=12, lit=1., t=0., s=1.):
    box(c, x - 110 * s, y - 70 * s, 220 * s, 70 * s, "f6e2c8", 14 * s, "c8a080"); box(c, x - 110 * s, y - 78 * s, 220 * s, 22 * s, "f07aa8", 10 * s)
    for j in range(n):
        cx = x - 95 * s + 190 * s * (j + .5) / n; box(c, cx - 4 * s, y - 118 * s, 8 * s, 40 * s, ["5ab0f0", "f0c040", "70d080"][j % 3], 2)
        if lit > 0:
            fl = 1 + .15 * math.sin(t * 20 + j); ell(c, cx, y - 128 * s, 6 * s * fl, 12 * s * fl); c.set_source_rgba(1, .75, .2, lit); c.fill()
def photo(c, x, y, w=120, small=1.):                     # sepia photo: skinny girl on a bike, 1964
    box(c, x, y, w, w * 1.15, (.96, .93, .85), 4); box(c, x + 8, y + 8, w - 16, w * .85, (.78, .66, .5), 2)
    cx, cy = x + w / 2, y + w * .72
    for dx in (-w * .2, w * .2): c.new_path(); c.arc(cx + dx, cy, w * .13, 0, 7); c.set_source_rgb(.35, .25, .18); c.set_line_width(2.5); c.stroke()
    k = small; c.new_path(); c.arc(cx, cy - w * .4 * k, w * .08 * k, 0, 7); c.set_source_rgb(.25, .18, .14); c.fill()
    c.move_to(cx, cy - w * .32 * k); c.line_to(cx, cy - w * .1); c.set_line_width(4); c.stroke()
    txt(c, "1964", cx, y + w * 1.1, w * .14, (.4, .3, .2))
def doorframe(c, x, marks, ytop=330):                    # kitchen door frame with pencil marks [(y, colour)]
    box(c, x - 18, ytop, 36, YF - ytop, "f2ece0", 3, "c8bca8")
    for y, col in marks: c.new_path(); c.move_to(x - 22, y); c.line_to(x + 22, y); c.set_source_rgb(*C(col)); c.set_line_width(4); c.stroke()
def scarf(c, x, y, l=1., col="2f7de1"):
    for j in range(int(10 * l)):
        box(c, x + j * 26 - 13, y + 10 * math.sin(j * .7), 28, 52, col if j % 2 else "5a9af0", 4, "1f5fb5")
def scarf_neck(c, x, yf, Hs=520):
    y = yf - Hs * .70; rrect(c, x - Hs * .12, y - 14, Hs * .24, 32, 14); fill_line(c, C("2f7de1"), 2.5, C("1f5fb5"))
    box(c, x + Hs * .04, y + 12, 34, Hs * .3, "5a9af0", 6, "1f5fb5")
def bunny(c, x, y, s=1., eye=True):
    for dx in (-14, 14): ell(c, x + dx * s, y - 70 * s, 10 * s, 32 * s); fill_line(c, C("f2f2f6"), 2, C("b8b8c8"))
    c.new_path(); c.arc(x, y - 30 * s, 30 * s, 0, 7); fill_line(c, C("f2f2f6"), 2, C("b8b8c8")); ell(c, x, y + 18 * s, 34 * s, 32 * s); fill_line(c, C("f2f2f6"), 2, C("b8b8c8"))
    c.new_path(); c.arc(x - 10 * s, y - 34 * s, 4 * s, 0, 7); c.set_source_rgb(.1, .1, .1); c.fill()
    if eye: c.new_path(); c.arc(x + 10 * s, y - 34 * s, 4 * s, 0, 7); c.fill()
def tv(c, x, y, w, inner=None, f=None):
    h = w * .58; box(c, x, y, w, h, "1a1a22", 12); c.save(); c.rectangle(x + 10, y + 10, w - 20, h - 20); c.clip()
    c.set_source_rgb(.85, .9, .98); c.paint()
    if inner: inner(c, x + 10, y + 10, w - 20, h - 20, f or CUR[0])
    c.restore()
def lower_third(c, x, y, w, h, title, live=True):       # news bar inside a screen rect
    box(c, x, y + h * .74, w, h * .16, (1, 1, 1), 2); txt(c, title, x + w * .2, y + h * .86, h * .08, anchor=0)
    if live: box(c, x + w * .03, y + h * .75, w * .14, h * .14, "d8283a", 3); txt(c, "LIVE", x + w * .1, y + h * .86, h * .08, (1, 1, 1))
def van(c, x, yf=YF, label="NEWS 7"):
    box(c, x - 210, yf - 230, 420, 190, "f4f4f8", 20, "b0b0c0"); box(c, x + 120, yf - 200, 80, 70, "9ac8f0", 8)
    box(c, x - 200, yf - 120, 400, 26, "2a6ae0", 4); txt(c, label, x - 40, yf - 150, 40, (.15, .3, .7))
    c.new_path(); c.move_to(x - 120, yf - 230); c.line_to(x - 150, yf - 330); c.set_source_rgb(.5, .5, .55); c.set_line_width(8); c.stroke()
    ell(c, x - 150, yf - 340, 55, 22, -.3); fill_line(c, C("e8e8f0"), 3, C("9090a0"))
    for wx in (x - 120, x + 120): c.new_path(); c.arc(wx, yf - 38, 40, 0, 7); fill_line(c, C("2a2a30"), 3); c.new_path(); c.arc(wx, yf - 38, 16, 0, 7); c.set_source_rgb(.7, .7, .75); c.fill()
def sign(c, x, y, s, w=360, col="fff6d0"):
    box(c, x - w / 2, y, w, 90, col, 10, "c8a040"); txt(c, s, x, y + 60, 44)
def candle_box(c, x, y, s=1.):
    box(c, x - 50 * s, y - 60 * s, 100 * s, 60 * s, "e8b84a", 6, "a8781a"); box(c, x - 54 * s, y - 70 * s, 108 * s, 16 * s, "f2cf6a", 4, "a8781a")
    txt(c, "YOUTH", x, y - 22 * s, 20 * s, (.45, .25, .05))
def shoebox(c, x, y, s=1., cash=1.):
    box(c, x - 140 * s, y - 90 * s, 280 * s, 90 * s, "e0e0e0", 6, "a0a0a0")
    for j in range(int(9 * cash)): box(c, x - 120 * s + (j % 5) * 50 * s, y - 112 * s - (j // 5) * 12 * s, 70 * s, 34 * s, "7ac070", 3, "3a8a40")
def vending(c, x, yf=YF, open_=0.):
    box(c, x - 150, yf - 620, 300, 620, "d8443a", 14); box(c, x - 120, yf - 580, 170, 420, "cfe8f8", 6)
    for r in range(5):
        for q in range(3): box(c, x - 110 + q * 55, yf - 565 + r * 82, 44, 58, ["f0c040", "5ab0f0", "f07aa8"][(r + q) % 3], 4)
    if open_: c.save(); c.translate(x - 120, yf - 580); c.scale(1 - .6 * open_, 1); box(c, 0, 0, 170, 420, (.85, .93, .98), 6); c.restore()
def clock_big(c, x, y, s, w=520):
    box(c, x - w / 2, y, w, w * .36, "101018", 16, "3a3a50"); txt(c, s, x, y + w * .27, w * .24, (1, .25, .3))
def easel(c, x, yf=YF, girl=1.):
    for dx in (-80, 80): c.new_path(); c.move_to(x, yf - 560); c.line_to(x + dx, yf); c.set_source_rgb(.5, .35, .2); c.set_line_width(10); c.stroke()
    box(c, x - 150, yf - 560, 300, 230, (.98, .97, .94), 4, "a08860")
    cx, cy = x, yf - 380
    for dx in (-45, 45): c.new_path(); c.arc(cx + dx, cy, 30, 0, 7); c.set_source_rgb(.3, .5, .9); c.set_line_width(4); c.stroke()
    c.new_path(); c.arc(cx, cy - 100 * girl, 18 * girl, 0, 7); c.set_source_rgb(.9, .4, .6); c.fill(); c.move_to(cx, cy - 80 * girl); c.line_to(cx, cy - 20); c.set_line_width(7); c.stroke()
def note_paper(c, x, y, lines_, w=700):
    box(c, x - w / 2, y, w, 120 + 70 * len(lines_), (.99, .97, .9), 6, "c8b890")
    for j, s in enumerate(lines_): txt(c, s, x, y + 90 + 70 * j, 46, (.2, .2, .45), font="Comic Sans MS")
def needles(c, x, y, a=0.):
    for d in (-.35, .35):
        c.new_path(); c.move_to(x, y); c.line_to(x + 130 * math.cos(-1.2 + d + a), y + 130 * math.sin(-1.2 + d + a)); c.set_source_rgb(.75, .75, .8); c.set_line_width(5); c.stroke()
    c.new_path(); c.arc(x, y + 10, 30, 0, 7); c.set_source_rgb(*C("2f7de1")); c.fill()
def phone(c, x, y, s, inner=None, f=None):               # held phone, screen space or world
    box(c, x - 150 * s, y - 280 * s, 300 * s, 560 * s, "1a1a22", 34 * s); c.save(); rrect(c, x - 135 * s, y - 260 * s, 270 * s, 520 * s, 22 * s); c.clip()
    c.set_source_rgb(.97, .97, 1); c.paint()
    if inner: inner(c, x - 135 * s, y - 260 * s, 270 * s, 520 * s, f or CUR[0])
    c.restore()
def views(c, x, y, w, h, n, label="Granny Twelve"):
    box(c, x + 10, y + 40, w - 20, h * .45, (.86, .9, .98), 6)
    draw_char(c, CAST["JUNE"], x + w / 2, y + 40 + h * .43, h * .38, {"emo": "happy", "la": (2.6, 0), "ra": (-2.6, 0)})
    txt(c, label, x + w / 2, y + h * .62, w * .09); txt(c, f"{n:,} views", x + w / 2, y + h * .72, w * .1, (.85, .15, .25))
    box(c, x + w * .2, y + h * .8, w * .6, h * .08, "d8283a", 12); txt(c, "♥ 1.2M", x + w / 2, y + h * .86, w * .07, (1, 1, 1))
def crowd(c, x0, x1, y, rows=6, s=1., seed=4, phones=0., t=0., cheer=0., night=False):
    rnd = random.Random(seed); cols = ["e05a5a", "5a8ae0", "8a5ae0", "e0a03a", "3ab0a0", "d070b0", "70b040", "f0c040"]
    for r in range(rows):
        sc = s * (.55 + .45 * (r + 1) / rows); yy = y + r * 46 * sc * 1.6
        n = int((x1 - x0) / (60 * sc))
        for j in range(n):
            xx = x0 + j * 60 * sc + (r % 2) * 30 * sc + rnd.uniform(-8, 8); bob = -abs(math.sin(t * 6 + j + r)) * 10 * sc * cheer
            col = C(rnd.choice(cols)); col = mix(col, (.1, .12, .3), .45) if night else col
            rrect(c, xx - 26 * sc, yy + 18 * sc + bob, 52 * sc, 60 * sc, 14 * sc); c.set_source_rgb(*col); c.fill()
            c.new_path(); c.arc(xx, yy + bob, 22 * sc, 0, 7); c.set_source_rgb(.1, .09, .12); c.fill()
            if phones and rnd.random() < phones:
                c.new_path(); c.arc(xx + 18 * sc, yy - 36 * sc + bob, 10 * sc, 0, 7); c.set_source_rgba(1, .95, .75, .95); c.fill()
                g = cairo.RadialGradient(xx + 18 * sc, yy - 36 * sc + bob, 0, xx + 18 * sc, yy - 36 * sc + bob, 40 * sc); g.add_color_stop_rgba(0, 1, .9, .6, .5); g.add_color_stop_rgba(1, 1, .9, .6, 0)
                c.set_source(g); c.arc(xx + 18 * sc, yy - 36 * sc + bob, 40 * sc, 0, 7); c.fill()

# ------------------------------------------------ custom sets (callables c, f)
def stadium(c, f, clock="23:57"):
    g = cairo.LinearGradient(0, 0, 0, 1350); g.add_color_stop_rgb(0, .05, .06, .16); g.add_color_stop_rgb(1, .12, .1, .26); c.set_source(g); c.rectangle(0, 0, 2400, 1350); c.fill()
    for x in (300, 2100):
        c.new_path(); c.move_to(x, 60); c.line_to(x - 400, 900); c.line_to(x + 400, 900); c.close_path(); c.set_source_rgba(1, .95, .8, .07); c.fill()
        box(c, x - 60, 30, 120, 50, "f6f0d8", 6)
    crowd(c, -40, 2440, 260, rows=7, s=.75, seed=9, phones=getattr(f, "phones", 0.), t=f.t, cheer=getattr(f, "cheer", 1.), night=True)
    clock_big(c, 1200, 60, getattr(f, "clock", clock), 560)
    box(c, -20, 1000, 2440, 400, "2a2440", 0); box(c, -20, 990, 2440, 26, "e8b84a", 0)
    for j in range(14): c.new_path(); c.arc(80 + j * 175, 1003, 7, 0, 7); c.set_source_rgb(1, .9, .6); c.fill()
    g = cairo.RadialGradient(1200, 1080, 40, 1200, 1080, 700); g.add_color_stop_rgba(0, 1, .9, .7, .35); g.add_color_stop_rgba(1, 1, .9, .7, 0); c.set_source(g); c.rectangle(0, 600, 2400, 750); c.fill()
def white_desk(c, f):                                    # neutral insert background (table top)
    c.set_source_rgb(*C("d9c4a2")); c.rectangle(0, 0, 2400, 1350); c.fill()
    for j in range(9): c.rectangle(0, j * 160, 2400, 3); c.set_source_rgba(0, 0, 0, .05); c.fill()
def wall_insert(col="f4ead8"):
    def s(c, f): c.set_source_rgb(*C(col)); c.rectangle(0, 0, 2400, 1350); c.fill()
    return s

SETS["white_d"] = lambda c, w, h: (c.set_source_rgb(*C("e8e2f4")), c.paint())
SETS["white_d"].__name__ = "white_d"
def _stx(c, w, h):
    class _f: t = 0.; phones = 0.; cheer = 0.; clock = "--:--"
    stadium(c, _f)
_stx.__name__ = "stadium_x"; SETS["stadium_x"] = _stx
def candle1(c, x, y, lit=1., t=0., s=1.):              # one thin birthday candle held in a hand; (x, y) = bottom of the candle
    box(c, x - 5 * s, y - 62 * s, 10 * s, 62 * s, "5ab0f0", 3)
    for k in range(3): c.new_path(); c.move_to(x - 5 * s, y - (14 + 18 * k) * s); c.line_to(x + 5 * s, y - (22 + 18 * k) * s); c.set_source_rgb(1, 1, 1); c.set_line_width(2 * s); c.stroke()
    if lit > 0:
        fl = 1 + .15 * math.sin(t * 20); ell(c, x, y - 76 * s, 7 * s * fl, 14 * s * fl); c.set_source_rgba(1, .75, .2, lit); c.fill()
