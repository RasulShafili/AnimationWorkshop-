"""ninjavalley — the REAL-WORLD sets (town in December), house flat-vector look. Registered into nv_sets, so use the
same API:  V.bake("school_hallway"), V.bake_layers("festival_square"), V.MARKS["tv_studio"].

Built from sets_kit primitives (thin dark outlines, soft gradients) + approved assetlib assets (lockers, bleachers,
hoop, lamp posts, trees, bench, tv_news screen). World 2400x1350; interiors use the sets_kit floor F = 1120 for people
and the back-wall line SEAM = 1000 (furniture on the wall stands on SEAM). People scale 251.7 px/m (Ben 1.76 m = 443 px).
NATIVE sets draw their own night (kitchen/bedroom/main_street by tod, roof_night + festival_square are night-only):
nv_sets skips its generic night grade for them.

Do not import this module first: `import nv_sets` (it calls attach()). Standalone preview: python3 nv_real.py [names]."""
import math
import random
import sys
from pathlib import Path

import cairo

HERE = Path(__file__).resolve().parent
for _p in (str(HERE.parent / "ifn"), str(HERE.parent.parent)):
    if _p not in sys.path:
        sys.path.append(_p)
import ifnlib as I
import sets_kit as K
from sets_kit import box, oval, poly, line, label, gradient, halo
from longform25.assetlib.school import lockers as LOCK, bleachers as BLEACH, basketball_hoop as HOOP
from longform25.assetlib.street import lamp_post as LPOST, bench as BENCH, trash_bin as TBIN
from longform25.assetlib.nature import tree as TREE
from longform25.assetlib.city import tv_news as TVN

V = None                      # nv_sets, set by attach()
W, H = 2400, 1350
F, SEAM = 1120, 1000
PPM = 365 / 1.45
CREAM = "fff3db"
NATIVE = {"kitchen", "bedroom", "main_street", "roof_night", "festival_square"}


def A_(mod, c, x, y, d=1, st=None, s=PPM):
    mod.draw(c, x, y, s, d, st or {})


def P(c, pts, col, a=1.):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.set_source_rgba(*I.C(col), a)
    c.fill()


def rect(c, x, y, w, h, col, a=1.):
    c.rectangle(x, y, w, h)
    c.set_source_rgba(*I.C(col), a)
    c.fill()


def glow(c, x, y, rx, ry, col, a):
    c.save()
    c.set_operator(cairo.OPERATOR_ADD)
    halo(c, x, y, rx, ry, col, a)
    c.restore()


def tint(c, col, a):
    c.set_source_rgba(*I.C(col), a)
    c.paint()


def night_grade(c, mul="5867ad", lift="1a2350", a=.22):
    """Night for the warm interiors/street: multiply by moon-blue (keeps colour + contrast, no grey veil),
    then a thin deep-blue wash for the shadows. Lamps/windows are painted after this with glow()."""
    t = c.get_target()
    snap = cairo.ImageSurface(cairo.FORMAT_ARGB32, t.get_width(), t.get_height())
    sc = cairo.Context(snap); sc.set_source_surface(t); sc.paint()     # alpha mask: keep empty pixels empty
    c.save()
    c.identity_matrix()
    c.set_operator(cairo.OPERATOR_MULTIPLY)
    c.set_source_rgb(*I.C(mul))
    c.mask_surface(snap, 0, 0)
    c.set_operator(cairo.OPERATOR_OVER)
    c.set_source_rgba(*I.C(lift), a)
    c.mask_surface(snap, 0, 0)
    c.restore()


def snowcap(c, x0, x1, y, th=16, seed=0, col="f7fbff", drip=True):
    """Soft rounded snow layer sitting on a top edge from x0 to x1 (y = the edge), thin blue-grey outline."""
    rng = random.Random(seed)
    n = max(2, int((x1 - x0) / 46))
    pts = [(x0 + (x1 - x0) * i / n, y - th * (.55 + .45 * rng.random())) for i in range(n + 1)]
    c.move_to(x0 - 6, y + 3)
    c.line_to(x0 - 4, pts[0][1] + th * .3)
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        c.curve_to(xa + (xb - xa) * .35, ya - th * .25, xb - (xb - xa) * .35, yb - th * .25, xb, yb)
    c.line_to(x1 + 6, y + 3)
    if drip:
        for i in range(n, 0, -1):
            if rng.random() < .3:
                xm = x0 + (x1 - x0) * (i - .5) / n
                c.line_to(xm + 9, y + 3); c.curve_to(xm + 6, y + 14, xm - 6, y + 14, xm - 9, y + 3)
    c.close_path()
    I.fill_line(c, I.C(col), 2, I.C("a9b8d0"))


def flakes(c, rng, n, bx, r=(1.6, 4.2), a=(.45, .9), col="ffffff"):
    x0, y0, x1, y1 = bx
    for _ in range(n):
        c.arc(rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(*r), 0, math.tau)
        c.set_source_rgba(*I.C(col), rng.uniform(*a))
        c.fill()


def stars(c, rng, n, bx):
    x0, y0, x1, y1 = bx
    for _ in range(n):
        x, y, r = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(.8, 2.6)
        c.arc(x, y, r, 0, math.tau)
        c.set_source_rgba(1, 1, .96, rng.uniform(.4, .95))
        c.fill()


def lit_windows(c, rng, x, y, w, h, cols, rows, lit=.6, on="ffd98a", off="2c355e", frame=None, mw=.62, mh=.58):
    cw, ch = w / cols, h / rows
    for i in range(cols):
        for j in range(rows):
            wx, wy = x + i * cw + cw * (1 - mw) / 2, y + j * ch + ch * (1 - mh) / 2
            col = on if rng.random() < lit else off
            if frame:
                rect(c, wx - 3, wy - 3, cw * mw + 6, ch * mh + 6, frame)
            rect(c, wx, wy, cw * mw, ch * mh, col)
            if col == on:
                rect(c, wx, wy + ch * mh * .62, cw * mw, ch * mh * .38, "f3b25c", .55)


def bare_tree(c, rng, x, g, h, col="6b5a63", snow=True, depth=4):
    def br(x0, y0, ang, ln, wd, d):
        x1, y1 = x0 + math.cos(ang) * ln, y0 + math.sin(ang) * ln
        line(c, ((x0, y0), (x1, y1)), col, wd)
        if snow and d < 3 and abs(math.cos(ang)) > .25:
            line(c, ((x0 + (x1 - x0) * .2, y0 + (y1 - y0) * .2 - wd * .45), (x1, y1 - wd * .45)), "f4f8ff", max(1.5, wd * .45))
        if d:
            for s in (-1, 1):
                br(x1, y1, ang + s * rng.uniform(.3, .6), ln * rng.uniform(.62, .78), wd * .66, d - 1)
    br(x, g, -math.pi / 2 + rng.uniform(-.06, .06), h * .38, max(3, h * .05), depth)


def person_row(c, rng, x0, x1, y, hgt, tod="day", n=None, fade=.0, pal=None, emo="happy"):
    """Static audience: house cast style, calm poses, never the leads' hoodie colours (blue/pink/green/teal)."""
    pal = pal or ("b96554", "bd8a42", "a86582", "a78165", "795861", "d08b4a", "8d6f9e", "c4a046", "9a5a4a", "6f7f8f")
    light = {"day": "e4dbd4", "night": "6b7aa8"}[tod]
    n = n or max(1, int((x1 - x0) / (hgt * .42)))
    gap = (x1 - x0) / n
    for i in range(n):
        x = x0 + gap * (i + .5) + rng.uniform(-.12, .12) * gap
        hh = hgt * rng.uniform(.9, 1.06)
        top = K.I_color(rng.choice(pal), light, fade)
        ch = I.Ch("CROWD", top, head=K.I_color("1d1a22", light, fade * .4),
                  hair=rng.choice((None, "bun", "curly", "long", "cap", "beanie", "buns")),
                  hair_col=K.I_color(rng.choice(("563624", "815337", "4a3740", "2b1d14")), light, fade),
                  pants=K.I_color("2b2b41", light, fade))
        pose = dict(emo=emo, look=(rng.uniform(-.35, .35), -.1), face=rng.uniform(-.3, .3), blink=0)
        I.draw_char(c, ch, x, y, hh, pose, rng.uniform(0, 9))


# =================================================================== KITCHEN (sets_kit kitchen, December)
def snow_view(c, x, y, w, h, tod, seed=1, gate=False):
    """Back garden seen through a window: snowy roofs, shed, fence, bare tree, falling snow (+ the gate's pink glow)."""
    rng = random.Random(seed)
    night = tod == "night"
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    gradient(c, x, y, w, h, *(("15204a", "3a4b80") if night else ("bcd3ee", "fde2cf")))
    if night:
        stars(c, rng, 30, (x, y, x + w, y + h * .5))
    else:
        halo(c, x + w * .78, y + h * .62, w * .35, h * .5, "fff0d0", .6)
    roof, wall_ = ("6c7398", "4a5078") if night else ("b98d86", "d9c3b5")
    for i, (hx, hw, hh) in enumerate(((.05, .3, .3), (.42, .26, .24), (.74, .34, .34))):
        bx, bw, by = x + w * hx, w * hw, y + h * (.66 - hh)
        rect(c, bx, by, bw, h, wall_)
        P(c, ((bx - 8, by), (bx + bw / 2, by - h * .14), (bx + bw + 8, by)), roof)
        P(c, ((bx - 8, by), (bx + bw / 2, by - h * .14), (bx + bw + 8, by), (bx + bw / 2, by - h * .1)), "f2f6ff")
        for k in range(2):
            rect(c, bx + bw * (.2 + .4 * k), by + h * .07, bw * .18, h * .08, "ffd27a" if (night or k) else "a9bdd6")
    bare_tree(c, rng, x + w * .3, y + h * .82, h * .9, "5d4b55" if not night else "3b3552")
    gradient(c, x, y + h * .7, w, h * .3, *(("8d9bd0", "b9c4ea") if night else ("f4f8ff", "dbe6f5")))
    sx = x + w * .6                                      # the shed (same as garden_gate)
    rect(c, sx, y + h * .52, w * .3, h * .24, "6b4a3a" if not night else "3f2f3a")
    P(c, ((sx - 10, y + h * .53), (sx + w * .15, y + h * .43), (sx + w * .3 + 10, y + h * .53)), "f4f8ff")
    for k in range(9):                                   # fence posts with snow caps
        fx = x + 10 + k * w / 8.5
        rect(c, fx, y + h * .66, 10, h * .12, "8a6a55" if not night else "4b3d48")
        oval(c, fx + 5, y + h * .66, 9, 5, "f4f8ff")
    if gate:
        gx, gy = x + w * .47, y + h * .64
        glow(c, gx, gy, w * .22, h * .3, "ff7fb4", .75)
        glow(c, gx, gy, w * .07, h * .1, "ffe1ef", .9)
        for _ in range(26):
            V.petal(c, gx + rng.uniform(-w * .2, w * .05), gy + rng.uniform(-h * .25, h * .2), rng.uniform(3, 6),
                    rng.uniform(0, 6), rng.choice(("ffb3cf", "ffd2e2", "ff9cc2")))
    flakes(c, rng, 70, (x, y, x + w, y + h), (1.4, 3.6))
    for cx_, cy_ in ((x, y), (x + w, y), (x, y + h), (x + w, y + h)):           # frost in the corners
        halo(c, cx_, cy_, w * .16, h * .22, "ffffff", .55)
    c.restore()


def _kitchen(L, o):
    tod = "night" if L.tod == "night" else "day"
    rect(L.ctx["far"], 0, 0, W, H, "fff1d2")
    c = L.ctx["mid"]
    c.save()
    K._DRAW["kitchen"](c, tod, {"table": o.get("table", True), "pendant": True})
    x, y, w, h = 1160, 340, 445, 262
    snow_view(c, x, y, w, h, tod, seed=3)
    box(c, x + w / 2 - 6, y, 12, h, CREAM, 2)
    box(c, x, y + h * .57, w, 12, CREAM, 2)
    K.pendant(c, 1210, 420, tod)                         # the lamp hangs in front of the window
    kitchen_walls(c, tod == "night" and o.get("birthday", True))
    # wall calendar: DECEMBER (covers sets_kit's JUNE poster)
    box(c, 1906, 491, 127, 169, "fbfaf6", 4)
    box(c, 1906, 491, 127, 40, "d2463f", 4)
    label(c, "DEC", 1969, 522, 28, "ffffff")
    for i in range(5):
        for j in range(6):
            box(c, 1916 + i * 22, 540 + j * 19, 18, 15, "ece6dc", 2)
    oval(c, 1990, 559, 13, 10, "e98aa8")                 # Ben's birthday circled in pink
    # Rosie's drawing on the fridge (covers sets_kit's FINAL NOTICE)
    box(c, 380, 616, 112, 92, "fffdf5", 3)
    for fx, col in ((412, "2879dc"), (458, "ef7fae")):
        oval(c, fx, 650, 10, 10, "1b1820")
        line(c, ((fx, 660), (fx, 684)), col, 6)
        line(c, ((fx - 10, 670), (fx + 10, 670)), col, 4)
    c.move_to(435, 640); c.curve_to(428, 630, 418, 640, 435, 652); c.curve_to(452, 640, 442, 630, 435, 640)
    c.set_source_rgb(*I.C("e0475f")); c.fill()
    oval(c, 435, 618, 8, 8, "cc7568")
    if tod == "night":
        night_grade(c, mul="4c5aa8", a=.1)                   # kitchen: deeper blue, thinner wash (was a grey haze)
        rect(c, 362, 424, 256, 572, "1c2654", .22)            # white fridge was the brightest thing in the room
        glow(c, 1210, 640, 380, 300, "7a4a18", .4)             # warm lamp light on the wall + window
        glow(c, 1190, 930, 420, 160, "8a5520", .45)            # pool on the table
        snow_view(c, x, y, w, h, "night", seed=3)           # keep the window view readable after the tint
        tint_rect(c, x, y, w, h, "1c2654", .25)
        box(c, x + w / 2 - 6, y, 12, h, "c9b9a5", 2)
        box(c, x, y + h * .57, w, 12, "c9b9a5", 2)
        K.pendant(c, 1210, 420, "night")
        P(c, ((1172, 420), (1248, 420), (1268, 456), (1152, 456)), "ffe2a0")
        glow(c, 1210, 470, 260, 200, "ffc66e", .35)
    c.restore()


def tint_rect(c, x, y, w, h, col, a):
    rect(c, x, y, w, h, col, a)


def kitchen_walls(c, birthday=False):
    """Fill the empty kitchen walls: family photos + key hooks left of the fridge, a shelf with cookbooks and a
    plant over the right cabinets, a winter wreath on the back door. Night: birthday bunting + HAPPY BIRTHDAY."""
    for fx, fy, fw, fh in ((70, 330, 120, 150), (210, 300, 110, 90), (210, 410, 110, 110), (90, 520, 90, 80)):
        box(c, fx, fy, fw, fh, "8a5a43", 4)
        gradient(c, fx + 8, fy + 8, fw - 16, fh - 16, "cfe3f2", "f6e6cf")
        for k in range(2 if fw > 100 else 1):
            px = fx + fw * (.35 + .3 * k)
            oval(c, px, fy + fh * .45, fh * .1, fh * .1, "1b1820")
            box(c, px - fh * .1, fy + fh * .56, fh * .2, fh * .3, ("2879dc", "ef7fae")[k] if fx == 70 else "c08a3e", 3)
    box(c, 80, 660, 220, 26, "8a5a43", 6)                     # key hooks with Ben's and Rosie's keys
    for kx, col in ((120, "e6b84a"), (170, "ef7fae"), (220, "e6b84a")):
        line(c, ((kx, 686), (kx, 712)), "7a7a88", 3)
        oval(c, kx, 718, 8, 8, col)
    box(c, 1640, 360, 240, 20, "8a5a43", 4)                   # shelf over the right cabinets
    for k, (bx, bh, col) in enumerate(((1660, 50, "c4543e"), (1688, 58, "3a9d8f"), (1716, 46, "e6b84a"), (1744, 54, "8d6f9e"))):
        box(c, bx, 360 - bh, 24, bh, col, 3)
    box(c, 1800, 330, 46, 30, "c98a5a", 6)
    for a_ in (-.7, -.2, .3, .8):
        V.leaf(c, 1823, 332, 40, -math.pi / 2 + a_, "5c9a63")
    halo(c, 2190, 520, 70, 70, "3e7a4f", .95)                 # wreath on the back door
    I.ell(c, 2190, 520, 62, 62); c.set_source_rgb(*I.C("4f8a5c")); c.set_line_width(26); c.stroke()
    for a_ in range(8):
        oval(c, 2190 + 62 * math.cos(a_ * .8), 520 + 62 * math.sin(a_ * .8), 7, 7, "d0453d")
    P(c, ((2176, 582), (2204, 582), (2214, 612), (2166, 612)), "d0453d")
    if birthday:
        pts = [(700 + k * 70, 150 + 30 * math.sin(k * .5) + 22 * (k % 2)) for k in range(18)]
        line(c, pts, "7a6a5a", 2)
        for k, (bx, by) in enumerate(pts[:-1]):
            P(c, ((bx, by), (bx + 52, by + 4), (bx + 26, by + 50)), ("ef7fae", "f2c14e", "6fae8f", "e0745a")[k % 4])
        box(c, 1300, 210, 560, 70, "fffaf0", 10)
        label(c, "HAPPY BIRTHDAY BEN!", 1580, 258, 40, "d0453d")
        for bx, col in ((1250, "ef7fae"), (1920, "6fae8f")):    # two balloons by the banner
            oval(c, bx, 240, 34, 42, col)
            line(c, ((bx, 282), (bx + 8, 360)), "7a6a5a", 2)


# =================================================================== BEDROOM (sets_kit bedroom, midnight window)
def _bedroom(L, o):
    tod = "night" if L.tod == "night" else "day"
    rect(L.ctx["far"], 0, 0, W, H, "eee3f7")
    c = L.ctx["mid"]
    K._DRAW["bedroom"](c, tod, {})
    box(c, 1480, 150, 520, 230, "b98a5c", 8)                  # cork board: photos with Rosie + a PARTICIPANT ribbon
    box(c, 1494, 164, 492, 202, "d9b483", 4)
    for k, (px, py, ang) in enumerate(((1520, 180, -.06), (1640, 190, .05), (1760, 176, -.03))):
        c.save(); c.translate(px + 50, py + 60); c.rotate(ang)
        box(c, -50, -60, 100, 120, "fffdf6", 3)
        gradient(c, -42, -52, 84, 80, "cfe3f2", "f6e6cf")
        for j, col in enumerate(("2879dc", "ef7fae")):
            oval(c, -16 + 32 * j, -24, 10, 10, "1b1820")
            box(c, -24 + 32 * j, -14, 16, 36, col, 3)
        c.restore()
    for k in range(2):                                          # ribbon
        P(c, ((1900 + k * 14, 270), (1912 + k * 14, 270), (1918 + k * 14, 340), (1906 + k * 14, 330)), "3a7fc9" if k else "5fa0e0")
    oval(c, 1912, 240, 34, 34, "f2c14e"); oval(c, 1912, 240, 24, 24, "fff3db")
    label(c, "TRIED", 1912, 247, 15, "6b4a3a")
    snow_view(c, 485, 386, 430, 315, tod, seed=7, gate=o.get("gate", tod == "night"))
    box(c, 485 + 215 - 6, 386, 12, 315, CREAM, 2)
    box(c, 485, 386 + 315 * .57, 430, 12, CREAM, 2)
    for x in (448, 874):
        poly(c, [(x, 363), (x + 85, 363), (x + 60, 520), (x + 88, 722), (x, 722)], "9c91c7")
    line(c, ((427, 363), (984, 363)), K.WALNUT, 10)
    box(c, 1684, 874, 112, 46, "494759", 7)
    label(c, o.get("clock", "12:00" if tod == "night" else "7:00"), 1740, 906, 29, "c4ebc1")
    if tod == "night":
        night_grade(c)
        halo(c, 1647, 825, 420, 420, "f9b567", .42)
        snow_view(c, 485, 386, 430, 315, "night", seed=7, gate=o.get("gate", True))
        box(c, 485 + 215 - 6, 386, 12, 315, "8f86ad", 2)
        box(c, 485, 386 + 315 * .57, 430, 12, "8f86ad", 2)
        for x in (448, 874):
            poly(c, [(x, 363), (x + 85, 363), (x + 60, 520), (x + 88, 722), (x, 722)], "4d4a78")
        glow(c, 700, 640, 300, 260, "ff86b8", .22)          # pink light spills into the room
        poly(c, [(1614, 770), (1680, 770), (1696, 810), (1598, 810)], "ffe2a0")    # desk lamp shade lit
        glow(c, 1647, 830, 200, 120, "ffc66e", .4)
        box(c, 1684, 874, 112, 46, "2b2938", 7)
        label(c, o.get("clock", "12:00"), 1740, 906, 29, "9dffb0")
        glow(c, 1740, 896, 70, 30, "7dff9a", .3)


# =================================================================== MAIN STREET (sets_kit, snowy)
def _main_street(L, o):
    tod = "night" if L.tod == "night" else "day"
    rect(L.ctx["far"], 0, 0, W, H, "87c8ed")
    c = L.ctx["mid"]
    K._DRAW["main_street"](c, tod, {})
    rng = random.Random(11)
    top, bot = ("87c8ed", "e6f6f0") if tod == "day" else ("141d48", "435481")
    g = cairo.LinearGradient(0, 0, 0, 1020)                    # repaint the sky above the roofs (no cloud stubs)
    g.add_color_stop_rgb(0, *I.C(top)); g.add_color_stop_rgb(1, *I.C(bot))
    c.rectangle(0, 0, W, 252); c.set_source(g); c.fill()
    if tod == "day":
        for cx_, cy_, w_ in ((380, 120, 300), (1350, 80, 360), (2100, 140, 280)):
            V.cloud(c, cx_, cy_, w_, rng, col="ffffff", shade="dfe7f3", flat=False)
    else:
        stars(c, rng, 90, (0, 0, W, 240))
    for x, w_ in ((-188, 733), (575, 850), (1450, 880)):       # shop interiors behind the glass
        ww = (w_ - 305) / 2
        for wx in (x + 18, x + w_ - ww - 18):
            shop_window(c, rng, wx, 605, ww, 291, tod)
    rect(c, 545, 262, 30, 728, "8a8296")                     # close the alley seam between the first two shops
    rect(c, 2330, 250, 90, 740, "c98f73")                    # the next building continues off frame (no sky gap)
    for y in range(290, 990, 46):
        line(c, ((2330, y), (2420, y)), "b37b62", 2)
    snowcap(c, 2322, 2420, 252, 18, 77)
    K.seat(c, *K.MARKS["main_street"]["seats"]["bench"], w=259, color="b28a65")    # bench + lamps back in front of the glass
    K.streetlamp(c, 120, K.FLOOR)
    K.streetlamp(c, 2040, K.FLOOR)
    for x, sc in FIR_TUBS:                                     # small snowy firs in the tubs (no summer plants)
        fir_tub(c, x, sc)
    for x0, x1 in ((-20, 560), (760, 1380), (1560, 1980), (2130, 2420)):     # ploughed snow banks at the curb
        snowcap(c, x0, x1, 1186, 30, int(x0) + 50, drip=False)
    for x, w_ in ((-188, 733), (575, 850), (1450, 880)):                     # snow on the shop tops + awnings
        snowcap(c, x - 9, x + w_ + 9, 262, 22, x + 7)
        snowcap(c, x + 28, x + w_ - 28, 320, 10, x + 8, drip=False)
        ww = (w_ - 305) / 2
        for wx in (x + 18, x + w_ - ww - 18):
            snowcap(c, wx - 24, wx + ww + 24, 543, 12, int(wx))
    snowcap(c, 340, 600, K.FLOOR - K.SEAT - 2, 10, 3)
    for x, w_ in ((-188, 733), (575, 850), (1450, 880)):  # pine garland swags under the shop signs, red bows
        pts = [(xx, 556 + 16 * math.sin(math.pi * ((xx - x) % (w_ / 3)) / (w_ / 3))) for xx in range(int(x + 20), int(x + w_ - 19), 8)]
        line(c, pts, "3f7a5a", 12)
        line(c, pts, "5f9a72", 4)
        for k in range(4):
            bx = x + 20 + k * (w_ - 40) / 3
            P(c, ((bx, 556), (bx - 16, 546), (bx - 16, 568)), "d0453d"); P(c, ((bx, 556), (bx + 16, 546), (bx + 16, 568)), "d0453d")
            oval(c, bx, 556, 6, 6, "a8302a")
    if tod == "night":
        night_grade(c)
        for x, w_ in ((-188, 733), (575, 850), (1450, 880)):   # lit shop windows + lamp heads after the tint
            ww = (w_ - 305) / 2
            for wx in (x + 18, x + w_ - ww - 18):
                rect(c, wx, 605, ww, 291, "ffcf86", .55)
                glow(c, wx + ww / 2, 1000, ww * .8, 80, "ffc276", .35)
        halo(c, 1900, 110, 120, 120, "dfe8ff", .35)             # moon (after the grade, so it stays bright)
        oval(c, 1900, 110, 46, 46, "eef2ff")
        for x in (120, 2040):
            poly(c, [(x + 32, F - 523), (x + 94, F - 523), (x + 85, F - 478), (x + 41, F - 478)], "ffe7b0")
            glow(c, x + 63, 640, 260, 300, "f9b567", .45)
    flakes(c, rng, 260, (0, 0, W, H), (1.5, 4.2))


def shop_window(c, rng, x, y, w, h, tod):
    """Warm shop interior behind the glass: back wall, two shelves with goods, mullions redrawn."""
    gradient(c, x, y, w, h, "fbe6c4", "efcf9e")
    for sy in (y + h * .38, y + h * .78):
        rect(c, x, sy, w, 8, "a77d50")
        xx = x + 10
        while xx < x + w - 20:
            bw = rng.uniform(14, 30)
            bh = rng.uniform(24, 60)
            box(c, xx, sy - bh, bw, bh, rng.choice(("c4543e", "3a9d8f", "e6b84a", "8d6f9e", "e0745a", "fff6ec")), 3)
            xx += bw + rng.uniform(4, 14)
    halo(c, x + w * .5, y + h * .3, w * .5, h * .4, "fff3d0", .5)
    box(c, x + w / 2 - 6, y, 12, h, CREAM, 2)
    box(c, x, y + h * .57, w, 12, CREAM, 2)
    P(c, ((x + w * .1, y + h), (x + w * .3, y + h), (x + w * .6, y), (x + w * .4, y)), "ffffff", .18)


# =================================================================== SCHOOL HALLWAY
def _school_hallway(L, o):
    rng = random.Random(21)
    f = L.ctx["far"]
    gradient(f, 0, 0, W, SEAM, "fbe3cf", "f1cdb2")                 # peach wall
    rect(f, 0, 0, W, 120, "e9e4ef")                                 # ceiling strip
    for x in range(120, W, 520):
        box(f, x, 34, 300, 38, "fffbea", 6)
        halo(f, x + 150, 90, 260, 90, "fff6d8", .5)
    box(f, -8, 118, W + 16, 16, "e2c7b2", 2)
    rect(f, 0, 640, W, 360, "e7b79a")                               # lower wall band
    box(f, -8, 630, W + 16, 14, "d79e7f", 2)
    for x in (150, 1840):                                           # high windows, snowy day (view clipped to the glass)
        box(f, x - 12, 188, 424, 214, CREAM, 6)
        f.save(); f.rectangle(x, 200, 400, 190); f.clip()
        gradient(f, x, 200, 400, 190, "b9d5ef", "eef4fb")
        for k in range(3):
            P(f, ((x + k * 140, 390), (x + 60 + k * 140, 318), (x + 140 + k * 140, 390)), "f6f9ff")
        bare_tree(f, rng, x + 300, 392, 200, "7f6f78")
        flakes(f, rng, 40, (x, 200, x + 400, 390), (1.2, 3))
        f.restore()
        box(f, x + 194, 200, 12, 190, CREAM, 2)
    c = L.ctx["mid"]
    gradient(c, 0, SEAM, W, H - SEAM, "efe7da", "d8cbb8")           # polished floor
    for k in range(-10, 26):
        xa, xb = 1200 + (k * 150 - 1200) * .55, k * 150
        line(c, ((xa, SEAM), (xb, H)), "d2c4ae", 2)
    for y in (1040, 1095, 1170, 1270):
        line(c, ((0, y), (W, y)), "d2c4ae", 2)
    for i, x in enumerate(range(-60, W + 100, 300)):                # checker tiles
        if i % 2:
            P(c, ((1200 + (x - 1200) * .62, 1040), (1200 + (x + 150 - 1200) * .62, 1040),
                  (1200 + (x + 150 - 1200) * .7, 1095), (1200 + (x - 1200) * .7, 1095)), "e3d2bb")
    box(c, -8, SEAM - 22, W + 16, 22, "b9826a", 2)                 # skirting
    # left: locker bank, classroom door, locker bank, trophy case, notice board, locker bank, water fountain
    A_(LOCK, c, 390, SEAM)
    door_x = 900                                                    # classroom door with window
    box(c, door_x - 120, SEAM - 560, 240, 560, "a8746a", 6)
    box(c, door_x - 105, SEAM - 545, 210, 545, "cf8f6a", 4)
    box(c, door_x - 60, SEAM - 500, 120, 150, "cde6f4", 4)
    line(c, ((door_x - 60, SEAM - 425), (door_x + 60, SEAM - 425)), "a9c1d6", 3)
    oval(c, door_x + 75, SEAM - 270, 12, 12, "e6c35c")
    box(c, door_x - 85, SEAM - 624, 170, 50, "fffdf6", 4)
    label(c, "ROOM 12", door_x, SEAM - 590, 24, "6b4a3a")
    A_(LOCK, c, 1410, SEAM)
    # notice board above the lockers gap
    box(c, 1030, 300, 300, 200, "b98a5c", 8)
    box(c, 1044, 314, 272, 172, "d9b483", 4)
    for (px, py, pw, ph, col, txt) in ((1056, 324, 120, 82, "fff6c4", "SPORTS DAY"), (1188, 330, 116, 74, "ffd8e4", "LANTERN"),
                                        (1060, 416, 96, 62, "d9f0e6", "CHESS"), (1172, 412, 134, 66, "e6e0ff", "BAKE SALE")):
        box(c, px, py, pw, ph, col, 3)
        label(c, txt, px + pw / 2, py + 26, 13 if len(txt) > 9 else 16, "4a3a4a")
        oval(c, px + pw / 2, py + 4, 5, 5, "d0453d")
    label(c, "FEST DEC 31", 1246, 386, 13, "4a3a4a")
    # trophy case
    tx = 1780
    box(c, tx, SEAM - 470, 330, 470, "8a5c45", 8)
    box(c, tx + 16, SEAM - 454, 298, 300, "dcecf2", 4)
    for sy in (SEAM - 354, SEAM - 254):
        box(c, tx + 16, sy, 298, 10, "b98a5c", 2)
    for k, (dx, th, col) in enumerate(((50, 80, "e6b84a"), (120, 62, "c9ccd6"), (190, 92, "e6b84a"), (260, 56, "d29b62"),
                                       (70, 70, "c9ccd6"), (150, 84, "e6b84a"), (240, 66, "e6b84a"))):
        by = SEAM - 354 if k < 4 else SEAM - 254
        box(c, tx + dx - 16, by - 18, 32, 18, "6d4a33", 3)
        poly(c, ((tx + dx - 20, by - th), (tx + dx + 20, by - th), (tx + dx + 8, by - 30), (tx + dx - 8, by - 30)), col)
    halo(c, tx + 165, SEAM - 380, 150, 80, "ffffff", .35)
    for k, (dx, col) in enumerate(((60, "e6b84a"), (130, "c9ccd6"), (200, "d29b62"))):     # medals on the bottom shelf
        line(c, ((tx + dx - 14, SEAM - 236), (tx + dx, SEAM - 196), (tx + dx + 14, SEAM - 236)), ("3e4a7a", "c4543e", "2e7d4f")[k], 5)
        oval(c, tx + dx, SEAM - 184, 16, 16, col)
    box(c, tx + 236, SEAM - 236, 64, 76, "6d4a33", 4); box(c, tx + 244, SEAM - 226, 48, 40, "e6b84a", 2)   # plaque
    box(c, tx + 16, SEAM - 140, 298, 124, "a87355", 4)
    # water fountain + fire extinguisher + exit sign + clock + banner
    box(c, 2200, SEAM - 280, 40, 280, "aab0bc", 4)              # drinking fountain: pillar, basin, spout, button
    box(c, 2160, SEAM - 330, 120, 50, "dfe3ea", 18)
    oval(c, 2220, SEAM - 322, 44, 10, "b9c4d0")
    line(c, ((2200, SEAM - 330), (2200, SEAM - 346), (2214, SEAM - 346)), "8a93a3", 6)
    oval(c, 2264, SEAM - 305, 9, 9, "7f8a9c")
    box(c, 2320, SEAM - 520, 70, 40, "d23b35", 4); label(c, "FIRE", 2355, SEAM - 491, 20, "ffffff")
    box(c, 2334, SEAM - 440, 44, 110, "d23b35", 16)             # extinguisher with hose
    box(c, 2342, SEAM - 456, 28, 18, "2b2b33", 4)
    line(c, ((2370, SEAM - 448), (2392, SEAM - 430), (2386, SEAM - 360)), "2b2b33", 5)
    box(c, 1050, 150, 120, 48, "2e7d4f", 6)
    label(c, "EXIT", 1110, 186, 30, "ffffff")
    oval(c, 1600, 250, 52, 52, "fffdf6"); oval(c, 1600, 250, 44, 44, "ffffff")
    line(c, ((1600, 250), (1600, 220)), "34334a", 5); line(c, ((1600, 250), (1622, 260)), "34334a", 5)
    box(c, 1530, 330, 140, 100, "fff6e0", 3)                      # GO HAWKS poster under the clock
    label(c, "GO", 1600, 372, 30, "c4543e"); label(c, "HAWKS", 1600, 410, 30, "c4543e")
    box(c, 560, SEAM + 8, 90, 100, "c4543e", 22)                   # a backpack dropped by the lockers
    box(c, 574, SEAM + 50, 62, 40, "a8402f", 10)



def I_hex(rgb):
    return "".join(f"{round(max(0, min(1, v)) * 255):02x}" for v in rgb)


# =================================================================== GYM
def _gym(L, o):
    rng = random.Random(31)
    f = L.ctx["far"]
    gradient(f, 0, 0, W, 190, "6b5f86", "877ba0")                   # roof with trusses
    for x in range(-120, W + 120, 240):
        line(f, ((x, 0), (x + 120, 172), (x + 240, 0)), "564c72", 7)
    line(f, ((0, 176), (W, 176)), "564c72", 9)
    for x in range(160, W, 480):
        halo(f, x + 120, 200, 160, 70, "fff4cf", .55)
        box(f, x + 70, 180, 100, 22, "fff8de", 6)
    gradient(f, 0, 190, W, SEAM - 190, "f3ead8", "eadbc0")
    for x in range(60, W, 300):                                     # cinder-block rows
        for y in range(230, SEAM, 46):
            line(f, ((x + (150 if (y // 46) % 2 else 0), y), (x + (150 if (y // 46) % 2 else 0), y + 46)), "e2d2b5", 2)
    for y in range(230, SEAM, 46):
        line(f, ((0, y), (W, y)), "e2d2b5", 2)
    for x in range(100, W, 400):                                    # high windows with snow
        box(f, x, 220, 260, 120, "fbf6ea", 4)
        gradient(f, x + 10, 230, 240, 100, "b7d3ee", "eef4fb")
        P(f, ((x + 10, 330), (x + 80, 300), (x + 170, 318), (x + 250, 296), (x + 250, 330)), "f7faff")
        line(f, ((x + 130, 230), (x + 130, 330)), "fbf6ea", 6)
    rect(f, 0, 520, W, 44, "e0745a"); rect(f, 0, 564, W, 16, "3e4a7a")   # coral / navy band
    c = L.ctx["mid"]
    gradient(c, 0, SEAM, W, H - SEAM, "eec27f", "d7a160")           # maple floor
    for x in range(-900, 3300, 120):
        line(c, ((1200 + (x - 1200) * .6, SEAM), (x, H)), "cf9a5b", 2)
    for y in (1030, 1075, 1140, 1230):
        line(c, ((0, y), (W, y)), "d9a96a", 1.5)
    c.save(); c.translate(1200, 1170); c.scale(1, .17); c.arc(0, 0, 340, 0, math.tau); c.restore()
    c.set_source_rgb(*I.C("3e4a7a")); c.set_line_width(5); c.stroke()
    line(c, ((1200, SEAM), (1200, H)), "3e4a7a", 5)
    line(c, ((0, 1060), (W, 1060)), "e0745a", 5)
    box(c, -8, SEAM - 26, W + 16, 26, "3e4a7a", 2)
    # banner + scoreboard + flags
    box(c, 800, 380, 800, 100, "3e4a7a", 10)
    label(c, "MAPLE HIGH HAWKS", 1200, 448, 52, "ffc46a")
    box(c, 1020, 214, 360, 140, "2b2f45", 10)
    for k, (t, x) in enumerate((("HOME", 1110), ("GUEST", 1290))):
        label(c, t, x, 252, 24, "fff3db")
        box(c, x - 52, 266, 104, 64, "141726", 6)
        label(c, "0", x, 318, 52, "ff6a4a")
    line(c, [(x, 598 + 10 * math.sin(x / 300)) for x in range(0, W + 1, 50)], "7a6a5a", 2)    # bunting on its string
    for k in range(24):
        x = 20 + k * 100
        y = 598 + 10 * math.sin(x / 300)
        P(c, ((x, y), (x + 70, 598 + 10 * math.sin((x + 70) / 300)), (x + 35, y + 54)), ("e0745a", "f2c14e", "3e4a7a")[k % 3])
    # left: bleachers with folded mats, right: hoop, climbing ropes, ball cart
    A_(BLEACH, c, 440, SEAM, 1, None, PPM * .8)                     # .8: rear rail stays under the banner/windows
    oval(c, 1000, SEAM + 14, 130, 12, "c9925a")                     # folded mats stacked on the floor
    for k, col in enumerate(("e7895f", "4f7f9f", "e7895f")):
        box(c, 900 + k * 12, SEAM + 12 - (k + 1) * 46, 200, 46, col, 14)
    for k, (px, txt) in enumerate(((130, "2019"), (290, "2022"))):           # championship pennants
        P(c, ((px, 220), (px + 110, 250), (px, 280)), ("e0745a", "3e4a7a")[k])
        line(c, ((px, 214), (px, 290)), "8a6a55", 4)
        label(c, txt, px + 40, 258, 16, "fff3db")
    A_(HOOP, c, 2240, SEAM + 6, -1, None, PPM * .92)                 # backboard clears the trusses
    cx = 1960                                                       # ball cart with red dodgeballs
    box(c, cx - 130, SEAM - 150, 260, 120, "9aa0ad", 10)
    for k in range(9):
        oval(c, cx - 100 + (k % 5) * 50, SEAM - 170 - (k // 5) * 38, 26, 26, "d9463f")
        oval(c, cx - 108 + (k % 5) * 50, SEAM - 178 - (k // 5) * 38, 7, 5, "f39a8a")
    for wx in (cx - 110, cx + 110):
        oval(c, wx, SEAM - 22, 18, 18, "40404f")
    # sunlight from the windows onto the floor
    for x in range(100, W, 400):
        halo(c, x + 260, 1150, 180, 40, "fff3cf", .35)


# =================================================================== RUNNING TRACK (crisp December sports day)
TRACK_TOP, TRACK_BOT = 975, 1350
LANES = [975, 1050, 1135, 1232, 1350]            # lane boundaries (4 lanes)


def _running_track(L, o):
    rng = random.Random(41)
    s = L.ctx["sky"]
    gradient(s, 0, 0, W, 760, "a9cdf0", "eaf2f8")
    for cx_, cy_, w_ in ((420, 170, 360), (1500, 120, 420), (2100, 230, 300), (900, 330, 220), (1850, 420, 200)):
        V.cloud(s, cx_, cy_, w_, rng, col="ffffff", shade="dfe7f3", flat=False)
    for k in range(7):                                             # a few birds
        bx, by = 1180 + k * 46, 260 + 18 * math.sin(k * 1.7)
        line(s, ((bx - 12, by - 6), (bx, by), (bx + 12, by - 6)), "5b6278", 3)
    f = L.ctx["far"]
    for x0, hgt, col in ((0, 140, "c9d2e6"), (500, 190, "bfc8de"), (1100, 160, "c9d2e6"), (1700, 210, "bfc8de"), (2150, 150, "c9d2e6")):
        P(f, ((x0 - 100, 760), (x0 + 200, 760 - hgt), (x0 + 520, 760)), col)
        P(f, ((x0 + 120, 760 - hgt * .74), (x0 + 200, 760 - hgt), (x0 + 290, 760 - hgt * .7), (x0 + 220, 760 - hgt * .78)), "f7faff")
    rect(f, 0, 740, W, 40, "e6edf6")
    box(f, 60, 470, 560, 290, "c97f63", 6)                         # the school behind the field
    P(f, ((40, 476), (340, 400), (640, 476)), "8a5a4a")
    P(f, ((52, 472), (340, 406), (628, 472), (340, 430)), "f4f8ff")
    lit_windows(f, random.Random(8), 90, 520, 500, 200, 6, 2, .0, on="ffe2a8", off="cfe0f2", frame="efe2d4")
    box(f, 240, 480, 200, 34, "3e4a7a", 4); label(f, "MAPLE HIGH", 340, 506, 24, "ffc46a")
    for x in range(-40, W + 60, 110):                              # tree line with snow
        hh = rng.uniform(120, 190)
        P(f, ((x - 66, 780), (x, 780 - hh), (x + 66, 780)), "5d8a73")
        P(f, ((x - 40, 780 - hh * .45), (x, 780 - hh), (x + 40, 780 - hh * .45)), "f4f8ff")
        P(f, ((x - 58, 780 - hh * .12), (x, 780 - hh * .5), (x + 58, 780 - hh * .12), (x, 780 - hh * .3)), "f4f8ff")
    c = L.ctx["mid"]
    gradient(c, 0, 770, W, 210, "eef3fb", "dfe8f4")                # snowy infield, grass showing through in patches
    for _ in range(14):                                             # soft snow drifts (shadow under a white crest)
        x, y, rx = rng.uniform(0, W), rng.uniform(800, 890), rng.uniform(60, 150)
        halo(c, x, y + 6, rx, 14, "c3d1e6", .55)
        halo(c, x, y - 2, rx * .8, 9, "ffffff", .8)
    # bleachers + crowd on the far side of the field
    for bx in (260, 1950):                                         # empty stands (shots add the crowd)
        halo(c, bx + 40, 884, 220, 16, "9fb0c8", .6)
        A_(BLEACH, c, bx, 880, 1, None, PPM * .42)
    # SPORTS DAY banner on the fence
    for x in range(0, W, 46):                                       # low fence
        line(c, ((x, 900), (x, 960)), "c3c9d4", 4)
    line(c, ((0, 905), (W, 905)), "c3c9d4", 5); line(c, ((0, 958), (W, 958)), "c3c9d4", 5)
    for px in (890, 1510):                                          # banner posts
        box(c, px - 7, 860, 14, 104, "8a6a55", 3)
    box(c, 860, 846, 680, 92, "3e4a7a", 8)
    label(c, "MAPLE HIGH SPORTS DAY", 1200, 908, 46, "ffc46a")
    for xa, xb in ((520, 860), (1540, 1880)):                       # bunting strings
        line(c, [(x, 852 + 8 * math.sin((x - 520) / 85 * .7)) for x in range(xa, xb + 1, 20)], "7a6a5a", 2)
    for k in range(16):                                              # bunting along the fence between the stands
        x = 520 + k * 85
        y = 852 + 8 * math.sin(k * .7)
        if 840 < x < 1560:
            continue
        P(c, ((x, y), (x + 50, y + 3), (x + 25, y + 38)), ("e0745a", "f2c14e", "6fae8f", "c47bb0")[k % 4])
    # the track
    gradient(c, 0, TRACK_TOP, W, H - TRACK_TOP, "d06a4c", "bc5a3e")
    for y in LANES:
        line(c, ((0, y), (W, y)), "fff6ec", 5)
    rect(c, 0, TRACK_TOP - 14, W, 14, "e9e2d6")                    # curb
    for k, (ya, yb) in enumerate(zip(LANES, LANES[1:])):            # lane numbers at the start
        label(c, str(k + 1), 230, (ya + yb) / 2 + 16, 40 + k * 6, "fff6ec")
    line(c, ((300, TRACK_TOP), (300, H)), "fff6ec", 7)              # start line
    fx = 2060                                                       # finish: straight checkered line + centred gantry
    for k in range(20):
        y0 = TRACK_TOP + k * (H - TRACK_TOP) / 20
        for j in range(2):
            rect(c, fx - 14 + j * 14, y0, 14, (H - TRACK_TOP) / 20, "1b1820" if (k + j) % 2 else "ffffff")
    for px in (fx - 170, fx + 170):
        box(c, px - 9, 640, 18, TRACK_TOP - 640, "d9dde6", 4)
    box(c, fx - 190, 610, 380, 70, "e0745a", 8)
    label(c, "FINISH", fx, 662, 46, "ffffff")
    for x in (420, 760, 1640, 1800):                                # cones along the infield (clear of the banner)
        poly(c, ((x - 16, TRACK_TOP - 12), (x + 16, TRACK_TOP - 12), (x, TRACK_TOP - 60)), "f08a3c")
        line(c, ((x - 9, TRACK_TOP - 36), (x + 9, TRACK_TOP - 36)), "ffffff", 5)
    # starter's step + table with spoons and eggs (sports day)
    box(c, 90, 900, 150, 70, "3e4a7a", 6)                          # starter's box
    label(c, "START", 165, 946, 30, "ffc46a")
    box(c, 600, 900, 220, 16, "ece3d2", 4)                         # egg-and-spoon table: big spoons with eggs
    box(c, 606, 916, 208, 30, "e0745a", 3); label(c, "EGG & SPOON", 710, 940, 20, "ffffff")
    for k in range(4):
        line(c, ((618 + k * 50, 898), (640 + k * 50, 884)), "aab0bc", 5)
        oval(c, 648 + k * 50, 880, 14, 8, "aab0bc")
        oval(c, 648 + k * 50, 868, 10, 13, "fffaf0")
    for lx in (612, 808):
        line(c, ((lx, 946), (lx, 970)), "8a6a55", 6)


# =================================================================== DOWNTOWN TOWER (wide, low angle) + FACADE (close)
TW_BASE, TW_TOP, TW_N = 1210, 30, 24
TW_R = .96
_H0 = (TW_BASE - TW_TOP) * (1 - TW_R) / (1 - TW_R ** TW_N)


def tower_floor_y(k):
    """y of the floor line of floor k (0 = street) on the tower's front face."""
    return TW_BASE - _H0 * (1 - TW_R ** k) / (1 - TW_R)


def tower_x(y):
    """(left, right) x of the tower front face at height y (slight upward convergence)."""
    u = (TW_BASE - y) / (TW_BASE - TW_TOP)
    hw = 330 - 80 * u
    return 1200 - hw, 1200 + hw


def _downtown_tower(L, o):
    rng = random.Random(51)
    s = L.ctx["sky"]
    gradient(s, 0, 0, W, H, "7fb4e6", "dfeef8")
    for cx_, cy_, w_ in ((300, 230, 420), (2000, 150, 480), (720, 420, 240)):     # full clouds, clear of the buildings
        V.cloud(s, cx_, cy_, w_, rng, col="ffffff", shade="dce6f2", flat=False)
    f = L.ctx["far"]
    for x0, w_, top, col in ((-40, 260, 520, "b9c6dc"), (180, 220, 380, "aebcd6"), (1660, 240, 300, "b9c6dc"),
                             (1900, 200, 470, "aebcd6"), (2110, 330, 560, "b9c6dc")):
        rect(f, x0, top, w_, H, col)
        lit_windows(f, random.Random(x0), x0 + 16, top + 20, w_ - 32, H - top - 200, 4, 14, .1, on="e9f1fb", off="9fb0cc")
    c = L.ctx["mid"]
    # left neighbour: brick block with snow ledges + water tower
    rect(c, 0, 600, 640, H, "c97f63")
    for y in range(640, 1180, 70):
        rect(c, 0, y + 50, 640, 8, "b06a52")
        snowcap(c, 0, 640, y + 50, 7, y)
    lit_windows(c, random.Random(2), 30, 630, 580, 540, 5, 8, .15, on="ffe2a8", off="5b6f99", frame="efe2d4")
    snowcap(c, -10, 650, 600, 22, 9)
    for lx in (360, 470):
        line(c, ((lx, 600), (lx - 10, 470)), "6b4a3a", 8)
    box(c, 320, 380, 200, 100, "8a5a43", 10)
    P(c, ((310, 384), (420, 330), (530, 384)), "6b4a3a")
    snowcap(c, 330, 510, 362, 14, 5)
    # right neighbour: cream stone block with fire escape
    rect(c, 1700, 520, 700, H, "eadfca")
    lit_windows(c, random.Random(3), 1730, 560, 640, 620, 5, 9, .15, on="ffe2a8", off="5b6f99", frame="d8c8ad")
    for y in range(640, 1180, 140):                                 # fire escape: landings, railings, ladders
        rect(c, 1860, y - 4, 220, 12, "4b4f63")
        line(c, ((1860, y - 44), (2080, y - 44)), "4b4f63", 4)
        for x in range(1860, 2081, 22):
            line(c, ((x, y - 44), (x, y)), "4b4f63", 2)
        if y + 140 < 1180:
            line(c, ((1900, y + 8), (2040, y + 136)), "4b4f63", 5)
            for k in range(1, 7):
                xx = 1900 + k * 20
                line(c, ((xx - 8, y + 8 + k * 18.3), (xx + 8, y + 8 + k * 18.3)), "4b4f63", 3)
        snowcap(c, 1860, 2080, y - 4, 6, y + 1)
    snowcap(c, 1690, 2410, 520, 20, 12)
    # THE TOWER: glass front face + narrow side face
    for k in range(TW_N):
        ya, yb = tower_floor_y(k), tower_floor_y(k + 1)
        la, ra = tower_x(ya)
        lb, rb = tower_x(yb)
        P(c, ((la, ya), (ra, ya), (rb, yb), (lb, yb)), I_hex(I.mix(I.C("4f86b8"), I.C("9ccbe8"), k / TW_N)))
        P(c, ((ra, ya), (ra + 70 - k * 1.2, ya - 8), (rb + 70 - (k + 1) * 1.2, yb - 8), (rb, yb)), "2f5a86")
    c.save()                                                       # sky reflections + diagonal glints, clipped to the face
    lb, rb = tower_x(TW_TOP); la, ra = tower_x(TW_BASE)
    c.move_to(la, TW_BASE); c.line_to(ra, TW_BASE); c.line_to(rb, TW_TOP); c.line_to(lb, TW_TOP); c.close_path(); c.clip()
    for cx_, cy_ in ((1050, 300), (1300, 760), (1120, 1000)):
        halo(c, cx_, cy_, 220, 60, "eaf6ff", .55)
    for k in range(5):
        x = 860 + k * 190
        P(c, ((x, TW_TOP), (x + 60, TW_TOP), (x - 340, TW_BASE), (x - 400, TW_BASE)), "ffffff", .12)
    for j in range(1, 8):                                          # vertical mullions converging upward
        u = j / 8
        xa = la + (ra - la) * u; xb = lb + (rb - lb) * u
        line(c, ((xa, TW_BASE), (xb, TW_TOP)), "2c4f78", 3)
    for k in range(TW_N + 1):
        y = tower_floor_y(k); l_, r_ = tower_x(y)
        line(c, ((l_, y), (r_, y)), "2c4f78", 6 - 4 * k / TW_N)
    c.restore()
    for k in range(TW_N + 1):
        y = tower_floor_y(k); l_, r_ = tower_x(y)
        snowcap(c, l_ - 4, r_ + 4, y + 1, 4, k, drip=False) if k in (4, 8, 12, 16) else None
    lt, rt = tower_x(TW_TOP)
    box(c, lt - 14, TW_TOP - 40, rt - lt + 28, 44, "dfe6ef", 4)    # roof crown + davit arm
    line(c, ((1200, TW_TOP - 40), (1200, -40)), "9aa6b8", 8)
    line(c, ((lt + 60, TW_TOP - 40), (lt + 60, TW_TOP - 110), (lt - 40, TW_TOP - 110)), "6f7a8c", 10)
    # street level: lobby, sidewalk, road, lamp posts, bare trees
    l0, r0 = tower_x(TW_BASE)
    box(c, l0, TW_BASE - 120, r0 - l0, 120, "e9eef4", 4)
    for k in range(6):
        box(c, l0 + 20 + k * (r0 - l0 - 40) / 6, TW_BASE - 104, (r0 - l0 - 40) / 6 - 10, 104, "a9d0ea", 2)
    box(c, 1080, TW_BASE - 170, 240, 40, "34334a", 6)
    label(c, "SKYLINE ONE", 1200, TW_BASE - 140, 28, "fff3db")
    gradient(c, 0, 1180, W, 70, "d8d9de", "c9cbd2")               # sidewalk
    for x in range(0, W, 120):
        line(c, ((x, 1180), (x - 20, 1250)), "b9bbc4", 2)
    snowcap(c, -10, 520, 1182, 18, 1); snowcap(c, 1640, 2410, 1182, 18, 2)
    rect(c, 0, 1250, W, 14, "a7a9b3")
    gradient(c, 0, 1264, W, 86, "6c6f80", "585b6b")               # road
    for x in range(40, W, 260):
        rect(c, x, 1305, 130, 9, "f2d36b")
    for x in (420, 1640, 2240):
        A_(LPOST, c, x, 1250, 1 if x < 1200 else -1, {"on": 0}, PPM * .36)
    for x in (140, 1960):
        bare_tree(c, random.Random(x), x, 1236, 316, "5f4b55")
    if o.get("gondola", True):                                     # window cleaner's platform at floor 20
        gy = tower_floor_y(o.get("gondola_floor", 20))
        gl, gr = tower_x(gy)
        gx = gl + (gr - gl) * .28
        for dx in (-50, 50):
            line(c, ((gx + dx, TW_TOP - 40), (gx + dx, gy - 26)), "3b3f52", 2)
        box(c, gx - 64, gy - 30, 128, 26, "e7b33f", 3)
        line(c, ((gx - 64, gy - 48), (gx + 64, gy - 48)), "6f7a8c", 3)
        for dx in (-60, 0, 60):
            line(c, ((gx + dx, gy - 48), (gx + dx, gy - 30)), "6f7a8c", 2)


FACADE_FLOOR = 270                    # tower_facade repeats every 5 floors = 1350 px: tiles seamlessly in y


def _tower_facade(L, o):
    """Close view of the glass curtain wall for the run up the building. Seamless when stacked vertically
    (scroll the bake by any multiple of 270 px). Corner at x 300; sky + far city on the left."""
    rng = random.Random(61)
    f = L.ctx["far"]
    gradient(f, 0, 0, W, H, "88bde9", "88bde9")
    for x in range(0, 300, 6):
        rect(f, x, 0, 6, H, I_hex(I.mix(I.C("dceefa"), I.C("88bde9"), x / 300)))
    r5 = random.Random(9)                                               # far city far below (seen past the corner):
    for k in range(5):                                                  # thin towers, repeat every 1350 px vertically
        for yy in (0, H):
            bx, bw, by = 10 + k * 58, r5.uniform(34, 52), r5.uniform(200, 900)
            rect(f, bx, by + yy - H, bw, 1350, ("b9cde3", "a9c0db", "c3d4e8")[k % 3], .9)
            for wy in range(int(by + 20), int(by + 1350), 54):
                rect(f, bx + 8, wy + yy - H, bw - 16, 10, "dceaf6", .8)
    for cx_, cy_ in ((120, 300), (200, 980)):
        halo(f, cx_, cy_, 140, 40, "ffffff", .6)
    c = L.ctx["mid"]
    rect(c, 300, 0, W - 300, H, "5b8fc0")
    colw = 300
    for fl in range(5):
        y0 = fl * FACADE_FLOOR
        rect(c, 300, y0 + FACADE_FLOOR - 56, W - 300, 56, "2f5277")           # spandrel band
        line(c, ((300, y0 + FACADE_FLOOR - 56), (W, y0 + FACADE_FLOOR - 56)), "8fb2d4", 3)
        for i, x in enumerate(range(330, W, colw)):
            gx, gy, gw, gh = x + 6, y0 + 8, colw - 12, FACADE_FLOOR - 72
            r2 = random.Random(fl * 31 + i)
            gradient(c, gx, gy, gw, gh, "9ecbea", "4f86b8")
            kind = r2.random()
            if kind < .3:                                                    # office inside: desk + lamp + plant
                rect(c, gx + 20, gy + gh - 60, gw - 40, 14, "e8d8c0", .55)
                P(c, ((gx + gw - 64, gy + gh - 60), (gx + gw - 36, gy + gh - 60), (gx + gw - 40, gy + gh - 40),
                      (gx + gw - 60, gy + gh - 40)), "c98a5a", .7)
                for a_ in (-.6, 0, .6):
                    V.leaf(c, gx + gw - 50, gy + gh - 60, 34, -math.pi / 2 + a_, "6fae6b", a=.7)
                box(c, gx + 40, gy + 4, 50, 8, "fff6d8", 3)                    # crisp ceiling lamp + soft light
                halo(c, gx + 65, gy + 30, 70, 30, "ffe9b0", .2)
            elif kind < .55:                                                 # blinds half down
                for b in range(int(gh * r2.uniform(.25, .6) / 12)):
                    rect(c, gx, gy + b * 12, gw, 8, "e9eef4", .75)
            P(c, ((gx + gw * .1, gy + gh), (gx + gw * .3, gy + gh), (gx + gw * .75, gy), (gx + gw * .55, gy)), "ffffff", .16)
            halo(c, gx + gw * .5, gy + gh * .3, gw * .45, gh * .18, "ffffff", .25)
        for x in range(330 + colw, W + 1, colw):
            rect(c, x - 6, y0, 12, FACADE_FLOOR - 56, "c9d6e3")
            line(c, ((x - 6, y0), (x - 6, y0 + FACADE_FLOOR - 56)), "7f93ad", 2)
    rect(c, 300, 0, 36, H, "dfe7f0")                                          # corner column (one edge line)
    line(c, ((336, 0), (336, H)), "7f93ad", 3)
    if o.get("snow", True):
        flakes(c, rng, 120, (0, 0, W, H), (1.5, 3.8), (.5, .85))


# =================================================================== TV STUDIO — karate mat, stands, LIVE screen
MAT_BACK, MAT_FRONT = 930, 1330


def _vs_picture(c, x, y, w, h):
    gradient(c, x, y, w, h, "3a1d5e", "b23b6a")
    for k in range(12):
        a = k * math.tau / 12
        P(c, ((x + w / 2, y + h * .45), (x + w / 2 + math.cos(a) * w, y + h * .45 + math.sin(a) * w),
              (x + w / 2 + math.cos(a + .14) * w, y + h * .45 + math.sin(a + .14) * w)), "ffffff", .07)
    for sx, col in ((.26, "ffffff"), (.74, "f2c14e")):
        oval(c, x + w * sx, y + h * .3, h * .1, h * .1, "1b1820")
        P(c, ((x + w * sx - h * .14, y + h * .62), (x + w * sx + h * .14, y + h * .62), (x + w * sx + h * .1, y + h * .41),
              (x + w * sx - h * .1, y + h * .41)), col)
    label(c, "?", x + w * .74, y + h * .34, int(h * .13), "ffffff")
    label(c, "VS", x + w / 2, y + h * .47, int(h * .2), "ffd65a")


def tv_camera(c, x, d):
    """TV camera on a tripod (front corner of the studio, base y 1330). Shots redraw it over people behind it."""
    for k in range(3):                                           # cables snaking off-frame
        c.move_to(x, 1300); c.curve_to(x - d * 120, 1330 - k * 6, x - d * 220, 1260 + k * 20, x - d * 420, 1300 + k * 14)
        c.set_source_rgb(*I.C("120f22")); c.set_line_width(6); c.stroke()
    line(c, ((x - 70, 1330), (x, 1220), (x + 70, 1330)), "4b5070", 8)
    line(c, ((x, 1220), (x, 1330)), "4b5070", 6)
    box(c, x - 90, 1130, 180, 92, "3b4060", 12)
    box(c, x - 90, 1130, 180, 16, "565c82", 8)
    box(c, x + (90 if d > 0 else -136), 1146, 46, 60, "24283c", 8)   # lens towards the mat
    oval(c, x + (136 if d > 0 else -136), 1176, 10, 24, "6a8acb")
    oval(c, x - 60 * d, 1150, 8, 8, "ff3b3b")                    # tally light
    box(c, x - 30 * d - 30, 1094, 60, 36, "24283c", 4)           # viewfinder


def tv_light_stand(c, x):
    """Studio light stand with a soft spot (base y 1340). Shots redraw it over people behind it."""
    line(c, ((x - 50, 1340), (x, 1180), (x + 50, 1340)), "4b5070", 6)
    line(c, ((x, 1180), (x, 980)), "4b5070", 6)
    box(c, x - 40, 950, 80, 50, "565c82", 8)
    glow(c, x, 975, 120, 60, "fff3d6", .25)


FIR_TUBS = ((653, 1.0), (1460, 1.23), (2315, .93))          # main_street tubs (base y 1075)


def fir_tub(c, x, sc):
    """Snowy fir in a wooden tub on the main_street pavement (base y 1075). Shots redraw it over people behind it."""
    box(c, x - 40 * sc, 1075 - 60 * sc, 80 * sc, 62 * sc, "a77d50", 8)
    for k in range(3):
        yy = 1075 - 60 * sc - k * 46 * sc
        P(c, ((x - (62 - 14 * k) * sc, yy), (x + (62 - 14 * k) * sc, yy), (x, yy - 70 * sc)), "3f7a5a")
        P(c, ((x - (30 - 8 * k) * sc, yy - 36 * sc), (x + (30 - 8 * k) * sc, yy - 36 * sc), (x, yy - 70 * sc)), "f4f8ff")


def festival_lamp(c, x):
    """festival_square lamp post (base on the front floor F). Shots redraw it over people behind / at its depth."""
    A_(LPOST, c, x, F, -1 if x < 1200 else 1, {"on": 1}, PPM * .8)


def tv_adboards(c):
    """Ad boards in front of the stands (y 880-936; the front row stands behind them). Shots redraw them over a
    spectator in the front row."""
    rect(c, 0, 880, W, 56, "f6efe2")
    for k, (txt, col) in enumerate((("NATIONAL KARATE NIGHT", "c4543e"), ("NEWS 7", "3e4a7a"), ("SKYLINE ONE", "6b4a8a"),
                                    ("GRANT FAMILY KARATE", "c4543e"))):
        label(c, txt, 300 + k * 600, 922, 30, col)
    line(c, ((0, 880), (W, 880)), "c9b9a5", 3)


def _tv_studio(L, o):
    rng = random.Random(71)
    f = L.ctx["far"]
    gradient(f, 0, 0, W, H, "1e1838", "3b2a5e")
    for x in range(-200, W + 200, 300):                              # light truss + spots + beams
        halo(f, x + 150, 520, 260, 420, "7b4fb0", .25)
    rect(f, 0, 40, W, 26, "5b5376"); rect(f, 0, 96, W, 10, "5b5376")
    for x in range(0, W, 60):
        line(f, ((x, 66), (x + 30, 96), (x + 60, 66)), "5b5376", 3)
    c = L.ctx["mid"]
    # stands: 5 risers behind the mat, back to front, with a seated crowd
    rows = [(560, .62), (640, .7), (720, .78), (800, .86)]
    for k, (y, sc) in enumerate(rows):
        rect(c, 0, y, W, 90, I_hex(I.mix(I.C("4b3c74"), I.C("6c5596"), k / 4)))
        line(c, ((0, y), (W, y)), "8a76b8", 3)
    for k, (y, sc) in enumerate(rows):
        if o.get("crowd", True):
            person_row(c, random.Random(80 + k), -60, W + 60, y + 52, 250 * sc, tod="night", fade=.35 - .07 * k)
    # LED screen above the stands
    sx, sy, sw, sh = 820, 150, 760, 380
    box(c, sx - 18, sy - 18, sw + 36, sh + 36, "17142a", 10)
    TVN.draw_screen(c, sx, sy, sw, sh, {"headline": o.get("headline", "CHAMPION vs THE DRAGON WARRIOR"),
                                        "kicker": "LIVE TONIGHT", "viewers": o.get("viewers", "9,400,000 WATCHING"),
                                        "channel": "NEWS 7", "picture": _vs_picture, "t": 0,
                                        "ticker": "NATIONAL KARATE NIGHT  •  LEO GRANT 7 YEARS UNBEATEN  •  "})
    glow(c, sx + sw / 2, sy + sh / 2, sw * .7, sh * .8, "c86bff", .18)
    for x0 in (200, 1900):                                          # side screens
        box(c, x0, 250, 300, 170, "17142a", 8)
        gradient(c, x0 + 12, 262, 276, 146, "b23b6a", "3a1d5e")
        label(c, "LIVE", x0 + 150, 355, 64, "ffffff")
        oval(c, x0 + 40, 300, 12, 12, "ff3b3b")
    tv_adboards(c)                                                   # ad boards in front of the stands
    # floor + the mat
    gradient(c, 0, 936, W, H - 936, "2a2346", "1c1731")
    def mx(u, y):
        t = (y - MAT_BACK) / (MAT_FRONT - MAT_BACK)
        l_, r_ = 620 - 360 * t, 1780 + 360 * t
        return l_ + (r_ - l_) * u
    P(c, ((mx(0, MAT_BACK), MAT_BACK), (mx(1, MAT_BACK), MAT_BACK), (mx(1, MAT_FRONT), MAT_FRONT), (mx(0, MAT_FRONT), MAT_FRONT)), "3a9d8f")
    ya, yb = MAT_BACK + 40, MAT_FRONT - 50
    P(c, ((mx(.08, ya), ya), (mx(.92, ya), ya), (mx(.92, yb), yb), (mx(.08, yb), yb)), "f4ead5")
    for k in range(1, 8):                                            # tatami seams
        u = k / 8
        line(c, ((mx(u, MAT_BACK), MAT_BACK), (mx(u, MAT_FRONT), MAT_FRONT)), "c9bda5", 2)
    for u in (.4, .6):                                               # start lines
        ym = (ya + yb) / 2
        line(c, ((mx(u, ym - 30), ym - 30), (mx(u, ym + 30), ym + 30)), "c4543e", 8)
    halo(c, 1200, 1130, 800, 220, "fff2d6", .35)
    # judges' table with the bell (right of the mat) + TV cameras
    box(c, 2000, 1010, 330, 120, "f6efe2", 8)
    box(c, 2000, 1010, 330, 22, "c4543e", 6)
    oval(c, 2250, 1000, 22, 14, "e6b84a"); oval(c, 2250, 994, 6, 5, "fff0b0")
    for x, d in ((260, 1), (2160, -1)):                              # TV cameras on tripods (in the front corners)
        tv_camera(c, x, d)
    for x in (520, 1880):                                            # light stands with soft spots
        tv_light_stand(c, x)
    for x in (300, 1200, 2100):                                      # spot beams on the mat
        P(L.ctx["near"], ((x - 30, 0), (x + 30, 0), (x + 260, 1200), (x - 260, 1200)), "fff3d6", .05)


# =================================================================== ROOF AT NIGHT (Ben's house, snow)
ROOF_RIDGE, ROOF_EAVE = 820, 1290


def _roof_night(L, o):
    rng = random.Random(81)
    s = L.ctx["sky"]
    gradient(s, 0, 0, W, 900, "0f1638", "2d3c74")
    stars(s, rng, 240, (0, 0, W, 700))
    halo(s, 1950, 200, 160, 160, "dfe8ff", .45)
    oval(s, 1950, 200, 58, 58, "f4f6ff")
    for cx_, cy_ in ((1930, 190), (1972, 214)):
        oval(s, cx_, cy_, 9, 7, "dfe3f2")
    halo(s, 1200, 800, 1500, 260, "6a6fa8", .55)                       # warm-blue town glow on the horizon
    halo(s, 1200, 820, 1100, 140, "c99a8a", .3)                        # (black heads read against it)
    for cx_, cy_, w_ in ((420, 260, 520), (1180, 160, 420), (1500, 430, 600), (300, 520, 380)):   # moonlit clouds
        for j in range(5):
            halo(s, cx_ + (j - 2) * w_ * .18, cy_ + (j % 2) * 18, w_ * .22, 46, "5b6aa3", .55)
        halo(s, cx_ + w_ * .1, cy_ - 14, w_ * .3, 26, "a7b3e0", .35)     # rim towards the moon
    for x0, x1, top in ((-100, 900, 600), (600, 1700, 560), (1400, 2500, 590)):   # snowy hills behind the town
        cx_ = (x0 + x1) / 2
        P(s, ((x0, 820), (cx_, top), (x1, 820)), "45528f")
        P(s, ((cx_ - 100, top + 50), (cx_, top), (cx_ + 100, top + 50), (cx_ + 55, top + 38), (cx_ + 20, top + 56),
              (cx_ - 25, top + 40), (cx_ - 60, top + 58)), "aebbe6")
    f = L.ctx["far"]
    P(f, ((1180, 700), (1196, 600), (1212, 700)), "27305e")             # church steeple + water tower in the town
    rect(f, 1170, 700, 52, 60, "27305e"); rect(f, 1190, 724, 12, 18, "ffd98a")
    rect(f, 760, 640, 70, 50, "27305e"); P(f, ((752, 640), (795, 615), (838, 640)), "27305e")
    for d in (-24, 24):
        line(f, ((795 + d, 690), (795 + d * 1.3, 740)), "27305e", 5)
    for x0, hgt in ((-50, 120), (420, 160), (980, 110), (1500, 170), (2050, 130)):  # town below, lit windows
        P(f, ((x0 - 40, 820), (x0 + 120, 820 - hgt), (x0 + 300, 820 - hgt + 20), (x0 + 520, 820)), "27305e")
    r3 = random.Random(5)
    for _ in range(160):
        x, y = r3.uniform(0, W), r3.uniform(700, 820)
        rect(f, x, y, 8, 10, r3.choice(("ffd98a", "ffe7b0", "f3b25c")), r3.uniform(.6, 1))
    for _ in range(14):                                              # street lamps glow far below
        glow(f, r3.uniform(0, W), r3.uniform(760, 820), 60, 30, "ffc276", .3)
    c = L.ctx["mid"]
    # neighbours' roofs, snowy, at the sides
    gradient(c, 0, 820, 700, H - 820, "1b2246", "131834")          # looking down past the gable: dark garden
    for k, (x0, y0) in enumerate(((-30, 1000), (90, 1120), (-40, 1240))):   # snowy garden hedges far below
        box(c, x0, y0, 260, 46, "2a3360", 22)
        snowcap(c, x0 + 6, x0 + 254, y0 + 2, 10, 40 + k, "c9d3f0", drip=False)
    for x0, x1, top, col in ((2000, 2460, 740, "4b4f7a"),):
        P(c, ((x0, 900), ((x0 + x1) / 2, top), (x1, 900)), col)
        P(c, ((x0 + 10, 892), ((x0 + x1) / 2, top + 6), (x1 - 10, 892), ((x0 + x1) / 2, top + 30)), "cfd8f2")
        rect(c, x0 + 60, 900, x1 - x0 - 120, 200, "39406a")
        rect(c, (x0 + x1) / 2 - 40, 940, 80, 70, "ffd27a")
        glow(c, (x0 + x1) / 2, 975, 140, 90, "ffb45a", .3)
    # Ben's roof plane: ridge at the back, eave at the front; slate shingle rows (taller towards the camera),
    # snow lying on the rows in drifts (never a flat blanket), white barge board along the left gable edge
    def rx(y, side):
        t = (y - ROOF_RIDGE) / (ROOF_EAVE - ROOF_RIDGE)
        return 260 - 320 * t if side < 0 else 2600
    P(c, ((rx(ROOF_RIDGE, -1), ROOF_RIDGE), (W + 10, ROOF_RIDGE), (W + 10, ROOF_EAVE), (rx(ROOF_EAVE, -1), ROOF_EAVE)), "4f4f7c")
    y, k = ROOF_RIDGE + 14, 0
    while y < ROOF_EAVE - 30:
        hgt = 22 + 40 * (y - ROOF_RIDGE) / (ROOF_EAVE - ROOF_RIDGE)
        x0 = rx(y, -1)
        rect(c, x0, y, W - x0 + 10, hgt * .45, "5d5d8e")                # moonlit top of each row
        line(c, ((x0, y + hgt), (W + 10, y + hgt)), "3a3a62", 3)
        tab = hgt * 2.1
        xx = x0 + (k % 2) * tab / 2
        while xx < W:
            line(c, ((xx, y + hgt * .2), (xx, y + hgt)), "3f3f68", 2)
            xx += tab
        r4 = random.Random(k * 7 + 3)                                  # snow lying on the row: long drifts with gaps
        xx = x0 + r4.uniform(0, 200)
        while xx < W:
            ln = r4.uniform(160, 620) * (1 + (y - ROOF_RIDGE) / 500)
            if r4.random() < .72:
                c.move_to(xx, y + hgt)
                c.curve_to(xx + ln * .2, y + hgt - hgt * .55, xx + ln * .8, y + hgt - hgt * .6, xx + ln, y + hgt)
                c.close_path()
                I.fill_line(c, I.C("dbe3fa"), 1.5, I.C("9aa6cc"))
            xx += ln + r4.uniform(40, 260)
        y += hgt; k += 1
    P(c, ((rx(ROOF_RIDGE, -1) - 6, ROOF_RIDGE - 4), (rx(ROOF_RIDGE, -1) + 22, ROOF_RIDGE - 4),
          (rx(ROOF_EAVE, -1) + 30, ROOF_EAVE), (rx(ROOF_EAVE, -1) - 8, ROOF_EAVE)), "e9e4da")   # barge board
    line(c, ((rx(ROOF_RIDGE, -1) + 22, ROOF_RIDGE - 4), (rx(ROOF_EAVE, -1) + 30, ROOF_EAVE)), "a9a39a", 3)
    snowcap(c, rx(ROOF_RIDGE, -1) - 10, W + 10, ROOF_RIDGE - 2, 10, 6, "e6ecff", drip=False)
    box(c, rx(ROOF_RIDGE, -1), ROOF_RIDGE - 14, W - rx(ROOF_RIDGE, -1) + 20, 22, "47476f", 6)      # ridge cap
    snowcap(c, rx(ROOF_RIDGE, -1) - 6, W + 10, ROOF_RIDGE - 14, 20, 7, "e6ecff")
    rect(c, rx(ROOF_EAVE, -1), ROOF_EAVE - 16, W + 80, 16, "3b3f63")  # gutter + icicles
    snowcap(c, rx(ROOF_EAVE, -1), 2410, ROOF_EAVE - 16, 22, 8, "dfe6fb", drip=False)
    for x in range(int(rx(ROOF_EAVE, -1)) + 20, W, 37):
        ln = rng.uniform(10, 46)
        P(c, ((x - 5, ROOF_EAVE), (x + 5, ROOF_EAVE), (x, ROOF_EAVE + ln)), "cfe0ff")
    gradient(c, 0, ROOF_EAVE, W, H - ROOF_EAVE, "1b2246", "131834")  # dark garden below the eave
    for x in range(0, W, 46):                                        # snowy fence tops far below
        box(c, x, ROOF_EAVE + 34, 26, 40, "2a3360", 4)
        snowcap(c, x - 2, x + 28, ROOF_EAVE + 34, 6, x, "c9d3f0", drip=False)
    rect(c, 0, ROOF_EAVE + 66, W, 20, "c9d3f0", .55)
    if o.get("gate_glow", False):
        glow(c, 1900, 1340, 320, 70, "ff86b8", .3)                   # the garden gate's pink, far below
    # chimney + smoke, satellite dish, Rosie's ladder top (right)
    box(c, 1580, ROOF_RIDGE - 200, 150, 230, "8a5a4a", 4)
    for y in range(ROOF_RIDGE - 180, ROOF_RIDGE + 30, 36):
        line(c, ((1582, y), (1728, y)), "6d4538", 2)
    box(c, 1568, ROOF_RIDGE - 214, 174, 28, "7a4c3e", 4)
    snowcap(c, 1566, 1744, ROOF_RIDGE - 214, 16, 3, "dfe6fb")
    for k in range(4):
        halo(c, 1650 + k * 40, ROOF_RIDGE - 260 - k * 70, 60 + k * 20, 40 + k * 10, "aab4d6", .25)
    ax = 520                                                         # old TV antenna on the ridge (clear silhouette)
    box(c, ax - 22, ROOF_RIDGE - 22, 44, 16, "6f7690", 4)
    line(c, ((ax, ROOF_RIDGE - 14), (ax, ROOF_RIDGE - 250)), "8a92b0", 7)
    for k, half in enumerate((110, 92, 74, 56)):
        yy = ROOF_RIDGE - 240 + k * 34
        line(c, ((ax - half, yy), (ax + half, yy)), "8a92b0", 5)
        snowcap(c, ax - half, ax + half, yy - 2, 5, k + 11, "e6ecff", drip=False)
    line(c, ((ax, ROOF_RIDGE - 120), (ax - 70, ROOF_RIDGE - 10)), "6f7690", 3)          # guy wires
    line(c, ((ax, ROOF_RIDGE - 120), (ax + 70, ROOF_RIDGE - 10)), "6f7690", 3)
    lx = 2150
    for d in (-36, 36):
        line(c, ((lx + d, H), (lx + d * .8, ROOF_EAVE - 70)), "b88a58", 12)
    for y in range(ROOF_EAVE - 50, H, 50):
        line(c, ((lx - 34, y), (lx + 34, y)), "b88a58", 9)
    n = L.ctx["near"]
    flakes(n, rng, 220, (0, 0, W, H), (1.5, 4.5), (.45, .9))


# =================================================================== LANTERN FESTIVAL SQUARE (New Year's Eve)
LAMPS_X = (760, 1650)


def paper_lantern(c, x, y, r, col):
    halo(c, x, y, r * 2.4, r * 2.2, "ffb45a", .35)
    I.ell(c, x, y, r, r * 1.15)
    I.fill_line(c, I.C(col), 2, I.C("7a2a2a"))
    for k in (-.5, 0, .5):
        line(c, ((x + r * k, y - r * 1.1), (x + r * k * 1.2, y + r * 1.1)), I_hex(I.dark(I.C(col), .2)), 1.5)
    rect(c, x - r * .45, y - r * 1.22, r * .9, r * .2, "e6b84a")
    rect(c, x - r * .45, y + r * 1.04, r * .9, r * .2, "e6b84a")
    halo(c, x - r * .2, y - r * .2, r * .5, r * .5, "fff1c8", .6)


def lantern_string(c, rng, x0, y0, x1, y1, sag, n, r=16):
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)))
    line(c, pts, "2b2238", 2)
    for (x, y) in pts[1:-1]:
        paper_lantern(c, x, y + r * 1.3, r * rng.uniform(.85, 1.15), rng.choice(("e04a3c", "f08a3c", "f26a8d", "e86a3a")))


def food_cart(c, x, g, name, awning, body, s=1.):
    box(c, x - 150 * s, g - 210 * s, 300 * s, 160 * s, body, 10 * s)
    box(c, x - 150 * s, g - 230 * s, 300 * s, 22 * s, "f6efe2", 6 * s)
    for k in range(6):                                              # striped awning
        P(c, ((x - 170 * s + k * 57 * s, g - 330 * s), (x - 170 * s + (k + 1) * 57 * s, g - 330 * s),
              (x - 170 * s + (k + 1) * 57 * s, g - 290 * s), (x - 170 * s + k * 57 * s, g - 290 * s)),
          awning if k % 2 else "fff3db")
    for k in range(6):
        c.arc(x - 141.5 * s + k * 57 * s, g - 290 * s, 28.5 * s, 0, math.pi)
        c.set_source_rgb(*I.C(awning if k % 2 else "fff3db")); c.fill()
    line(c, ((x - 160 * s, g - 290 * s), (x - 160 * s, g - 50 * s)), "6b4a3a", 6 * s)
    line(c, ((x + 160 * s, g - 290 * s), (x + 160 * s, g - 50 * s)), "6b4a3a", 6 * s)
    box(c, x - 120 * s, g - 390 * s, 240 * s, 54 * s, "2b2238", 8 * s)
    label(c, name, x, g - 352 * s, int(26 * s), "ffd27a")
    for dx in (-90, 0, 90):                                          # cups / steam
        box(c, x + dx * s - 14 * s, g - 252 * s, 28 * s, 22 * s, "fff6ec", 3 * s)
        halo(c, x + dx * s, g - 280 * s, 18 * s, 26 * s, "ffffff", .3)
    for wx in (x - 100 * s, x + 100 * s):
        oval(c, wx, g - 40 * s, 40 * s, 40 * s, "3b3348")
        oval(c, wx, g - 40 * s, 14 * s, 14 * s, "9a8fa8")
    glow(c, x, g - 200 * s, 260 * s, 160 * s, "ffb45a", .35)


def _screen_lanterns(c, sx, sy, sw, sh):
    """Live footage on the big screen: night sky over rooftops with lanterns rising (fills the empty picture area)."""
    px, py, pw, ph = sx + 6, sy + 34, sw - 12, sh * .62
    c.save()
    c.rectangle(px, py, pw, ph); c.clip()
    gradient(c, px, py, pw, ph, "1a2458", "4a4a8a")
    rr = random.Random(33)
    for _ in range(26):
        x, y, r = rr.uniform(px, px + pw), rr.uniform(py + 8, py + ph - 40), rr.uniform(3, 7)
        halo(c, x, y, r * 3.5, r * 3.5, "ffa64a", .45)
        box(c, x - r * .7, y - r, r * 1.4, r * 2, "ffcf7a", 2)
    for k in range(9):                                               # rooftop silhouettes
        bx = px + k * pw / 9
        bh = rr.uniform(26, 60)
        rect(c, bx, py + ph - bh, pw / 9 + 1, bh, "141433")
        for j in range(2):
            rect(c, bx + 8 + j * 18, py + ph - bh + 10, 8, 8, "ffd98a")
    c.restore()


def _festival_square(L, o):
    rng = random.Random(91)
    s = L.ctx["sky"]
    gradient(s, 0, 0, W, 900, "121a46", "3a3f7e")
    stars(s, rng, 160, (0, 0, W, 520))
    if o.get("sky_lanterns", True):
        for _ in range(70):
            x, y, r = rng.uniform(0, W), rng.uniform(30, 560), rng.uniform(4, 11)
            glow(s, x, y, r * 4, r * 4, "ffa64a", .35)
            box(s, x - r * .7, y - r, r * 1.4, r * 2, "ffcf7a", 2)
    f = L.ctx["far"]
    # town hall with clock tower at the back, snowy roofs
    box(f, 980, 360, 440, 420, "c9b9d6", 6)
    P(f, ((960, 370), (1200, 250), (1440, 370)), "6b5a8a")
    snowcap(f, 960, 1440, 370, 14, 1, "e6ecff") if False else None
    P(f, ((970, 366), (1200, 256), (1430, 366), (1200, 290)), "e6ecff")
    box(f, 1130, 90, 140, 200, "b9a8c8", 4)
    P(f, ((1110, 96), (1200, 20), (1290, 96)), "6b5a8a")
    oval(f, 1200, 180, 52, 52, "fff3db"); oval(f, 1200, 180, 44, 44, "fffaf0")
    line(f, ((1200, 180), (1200, 142)), "34334a", 5); line(f, ((1200, 180), (1196, 148)), "34334a", 4)  # 11:59
    glow(f, 1200, 180, 120, 120, "ffe7b0", .25)
    lit_windows(f, random.Random(4), 1000, 400, 400, 340, 5, 3, .85, on="ffd98a", off="3a3f6e")
    # side buildings, lit windows, snowy roofs; big screen on the left building
    for x0, w_, top, col in ((-20, 640, 300, "7a5a8a"), (1500, 420, 360, "8a6a7a"), (1900, 520, 260, "6a5a8a"), (600, 380, 420, "8a6a7a")):
        rect(f, x0, top, w_, 900, col)
        P(f, ((x0 - 14, top + 4), (x0 + w_ + 14, top + 4), (x0 + w_ + 6, top - 16), (x0 - 6, top - 16)), "e6ecff")
        lit_windows(f, random.Random(x0 + 9), x0 + 20, top + 30, w_ - 40, 820 - top, max(2, w_ // 110), 5, .7,
                    on="ffd98a", off="3a3f6e")
    sx, sy, sw, sh = 80, 330, 470, 270                               # big screen
    box(f, sx - 14, sy - 14, sw + 28, sh + 28, "17142a", 8)
    TVN.draw_screen(f, sx, sy, sw, sh, {"headline": o.get("headline", "LANTERN FESTIVAL: 30,000 LANTERNS"),
                                        "kicker": "LIVE", "viewers": "30,000 HERE", "channel": "NEWS 7",
                                        "picture": "1f2a5e", "t": 0, "ticker": "HAPPY NEW YEAR  •  MIDNIGHT COUNTDOWN  •  "})
    _screen_lanterns(f, sx, sy, sw, sh)
    glow(f, sx + sw / 2, sy + sh / 2, sw * .8, sh * .9, "8fb0ff", .18)
    c = L.ctx["mid"]
    # plaza: cobbles in perspective + snow at the edges
    gradient(c, 0, 820, W, H - 820, "5a4f78", "3f3760")
    for y in (850, 890, 940, 1000, 1070, 1150, 1240, 1340):
        line(c, ((0, y), (W, y)), "4a4168", 2)
    for k in range(-14, 30):
        line(c, ((1200 + (k * 110 - 1200) * .35, 820), (k * 110, H)), "4a4168", 2)
    snowcap(c, -10, 520, 1350, 40, 3, "c9d3f0", drip=False)
    snowcap(c, 1980, 2410, 1350, 46, 4, "c9d3f0", drip=False)
    # back crowd (small, far) under the hall
    if o.get("crowd", True):
        for k in range(3):
            person_row(c, random.Random(100 + k), 560 + k * 20, 1880 - k * 20, 860 + k * 22, 120 + k * 14, tod="night",
                       fade=.3 - .08 * k)
    # food carts + lamp posts (lamp right = the one Rosie grabs)
    for x, name, aw, body in ((330, "HOT COCOA", "e04a3c", "f2c14e"), (2060, "DUMPLINGS", "3a9d8f", "f08a5a")):
        food_cart(c, x, 1010, name, aw, body, .9)
    for x in LAMPS_X:
        festival_lamp(c, x)                                          # arms point outwards (clock tower stays clear)
    # lantern strings across the square (to the lamps and buildings)
    r2 = random.Random(7)
    # strings stay above the cart signs, the big screen and the crowd's heads (lowest lantern < y 715, heads >= 740)
    lantern_string(c, r2, 600, 470, 760 + 30, 560, 40, 3)
    lantern_string(c, r2, 760 + 30, 560, 1650 - 30, 560, 110, 10)
    lantern_string(c, r2, 1650 - 30, 560, 2420, 330, 120, 8)
    lantern_string(c, r2, 560, 300, 1880, 300, 140, 14, 13)
    for x in LAMPS_X:                                                # warm light pools on the plaza
        glow(c, x + (-60 if x < 1200 else 60), 1110, 340, 90, "ffc276", .35)
    flakes(L.ctx["near"], rng, 160, (0, 0, W, H), (1.4, 3.8), (.4, .85))


# =================================================================== LEO'S FAMILY DOJO (Fifth Street)
def _leo_dojo(L, o):
    rng = random.Random(111)
    f = L.ctx["far"]
    gradient(f, 0, 0, W, SEAM, "e5ead9", "d4dcc4")                  # sage wall
    rect(f, 0, 0, W, 90, "c9a77a")
    for x in range(0, W, 160):
        line(f, ((x, 0), (x, 90)), "b08b5a", 3)
    box(f, -8, 86, W + 16, 16, "a77d50", 2)
    rect(f, 0, 640, W, 360, "d9b98a")                               # wood wainscot
    for x in range(0, W, 120):
        line(f, ((x, 640), (x, SEAM)), "c9a374", 2)
    box(f, -8, 630, W + 16, 14, "a77d50", 2)
    c = L.ctx["mid"]
    gradient(c, 0, SEAM, W, H - SEAM, "d9a86c", "c08c55")           # honey wood floor
    for x in range(-900, 3300, 140):
        line(c, ((1200 + (x - 1200) * .6, SEAM), (x, H)), "c4925a", 2)
    def mx(x, y):
        return 1200 + (x - 1200) * (.6 + .4 * (y - SEAM) / (H - SEAM))
    for i in range(-4, 4):                                           # puzzle mats (coral / navy checker) in the middle
        for j, (ya, yb) in enumerate(((1030, 1100), (1100, 1190), (1190, 1300))):
            xa, xb = 1200 + i * 190, 1200 + (i + 1) * 190
            P(c, ((mx(xa, ya), ya), (mx(xb, ya), ya), (mx(xb, yb), yb), (mx(xa, yb), yb)), "e0745a" if (i + j) % 2 else "3e4a7a")
    line(c, ((mx(440, 1030), 1030), (mx(1960, 1030), 1030)), "f6efe2", 3)
    box(c, -8, SEAM - 22, W + 16, 22, "a77d50", 2)
    # banner, front window to Fifth Street (left), belt rack, trophies, family photo, punching bags, shoe cubby, mop
    box(c, 760, 150, 880, 110, "c4543e", 10)
    label(c, "GRANT FAMILY KARATE", 1200, 206, 52, "fff3db")
    label(c, "SINCE 1991", 1200, 246, 24, "ffd9c4")
    wx, wy, ww, wh = 70, 260, 470, 470
    box(c, wx - 14, wy - 14, ww + 28, wh + 28, "a77d50", 6)
    gradient(c, wx, wy, ww, wh, "bcd5ef", "eef3fa")
    for k, (bx, bw, bt) in enumerate(((wx, 150, 380), (wx + 160, 180, 330), (wx + 350, 120, 400))):
        rect(c, bx, wy + bt - 300, bw, wh - bt + 300, ("d9b9a0", "c9c2d6", "e2cfb1")[k])
        lit_windows(c, random.Random(k), bx + 10, wy + bt - 280, bw - 20, 200, 2, 3, .2, on="ffe2a8", off="9fb0cc")
    rect(c, wx, wy + wh - 70, ww, 70, "eef2f8")
    flakes(c, rng, 40, (wx, wy, wx + ww, wy + wh), (1.4, 3))
    line(c, ((wx + ww / 2, wy), (wx + ww / 2, wy + wh)), "a77d50", 10)
    line(c, ((wx + 120, wy + 70), (wx + 120, wy + wh - 60)), "5b6676", 6)     # street sign on its pole
    box(c, wx + 60, wy + 50, 120, 34, "2f7a4e", 5)
    label(c, "5TH ST", wx + 120, wy + 75, 20, "ffffff")
    for k, col in enumerate(("ffffff", "f2d14e", "f08a3c", "4fae6a", "7b62c9", "8a5a3a", "1b1820")):   # belt rack
        line(c, ((700 + k * 42, 440), (700 + k * 42, 600)), col, 12)
        line(c, ((700 + k * 42 - 2, 440), (700 + k * 42 + 2, 600)), I_hex(I.dark(I.C(col), .3)), 1.5)
    box(c, 680, 420, 300, 24, "8a5a43", 6)
    box(c, 1060, 380, 520, 26, "8a5a43", 4)                         # trophy shelf
    for k, (dx, th, col) in enumerate(((40, 90, "e6b84a"), (110, 70, "c9ccd6"), (180, 110, "e6b84a"), (260, 80, "e6b84a"),
                                       (330, 64, "d29b62"), (400, 96, "e6b84a"), (470, 76, "c9ccd6"))):
        box(c, 1060 + dx - 16, 362, 32, 18, "6d4a33", 3)
        poly(c, ((1060 + dx - 22, 380 - th), (1060 + dx + 22, 380 - th), (1060 + dx + 8, 362), (1060 + dx - 8, 362)), col)
    box(c, 1180, 450, 200, 150, "6d4a33", 6)                         # family photo: 4 people in front of the dojo
    gradient(c, 1192, 462, 176, 126, "bcd5ef", "f3e9d6")
    for k, (px, hh, col) in enumerate(((1225, 70, "c4543e"), (1265, 80, "8a6a55"), (1310, 52, "f4f4ee"), (1345, 44, "e0a050"))):
        oval(c, px, 580 - hh, hh * .16, hh * .16, "1b1820")
        box(c, px - hh * .14, 580 - hh * .84, hh * .28, hh * .7, col, 4)
    box(c, 1420, 450, 140, 180, "6d4a33", 6)                         # Leo's champion photo
    gradient(c, 1430, 460, 120, 160, "f2c14e", "e0745a")
    oval(c, 1490, 510, 20, 20, "1b1820"); box(c, 1470, 532, 40, 70, "f4f4ee", 6)
    poly(c, ((1478, 532), (1502, 532), (1490, 560)), "1b1820")
    for bx in (1860, 2080):                                          # punching bags
        line(c, ((bx, 90), (bx, 300)), "5b5b66", 4)
        box(c, bx - 60, 300, 120, 400, "b23b3b", 50)
        box(c, bx - 62, 330, 124, 20, "8a2a2a", 4)
        box(c, bx - 62, 640, 124, 20, "8a2a2a", 4)
    box(c, 2230, SEAM - 360, 150, 360, "a77d50", 6)                  # shoe cubby
    for j in range(4):
        for i in range(2):
            box(c, 2244 + i * 66, SEAM - 346 + j * 86, 56, 74, "7a5536", 4)
            if (i + j) % 3:
                oval(c, 2272 + i * 66, SEAM - 290 + j * 86, 22, 10, ("ffffff", "c9ccd6", "e0745a")[(i + j) % 3])
    line(c, ((600, SEAM + 10), (660, SEAM - 330)), "c9a374", 8)        # mop + bucket (c08)
    for k in range(7):
        line(c, ((600, SEAM + 10), (570 + k * 10, SEAM + 40)), "eae2cf", 5)
    box(c, 630, SEAM - 60, 110, 90, "f2c14e", 12)
    oval(c, 685, SEAM - 60, 55, 10, "e0a83a")
    halo(c, wx + ww / 2, 1100, 420, 90, "fff3cf", .3)                # window light on the floor


# =================================================================== cherry canopy check (helper)
DRAW = dict(kitchen=_kitchen, bedroom=_bedroom, main_street=_main_street, school_hallway=_school_hallway, gym=_gym,
            running_track=_running_track, downtown_tower=_downtown_tower, tower_facade=_tower_facade,
            tv_studio=_tv_studio, roof_night=_roof_night, festival_square=_festival_square, leo_dojo=_leo_dojo)


def _mk(floor, stand, hs, **kw):
    d = dict(floor_y=floor, stand={k: (v if isinstance(v, tuple) else (v, floor)) for k, v in stand.items()},
             hs=hs, seats=kw.pop("seats", {}), steps=kw.pop("steps", []))
    d.update(kw)
    return d


_KM = K.MARKS
MARKS = {
    "kitchen": _mk(F, {k: v[0] for k, v in _KM["kitchen"]["stand"].items()}, {k: 443 for k in _KM["kitchen"]["stand"]},
                   seats=dict(_KM["kitchen"]["seats"]), tops=dict(_KM["kitchen"]["tops"]), window=(1160, 340, 445, 262),
                   calendar=(1906, 491), fridge_drawing=(380, 616)),
    "bedroom": _mk(F, {k: v[0] for k, v in _KM["bedroom"]["stand"].items()}, {k: 443 for k in _KM["bedroom"]["stand"]},
                   seats=dict(_KM["bedroom"]["seats"]), tops=dict(_KM["bedroom"]["tops"]), window=(485, 386, 430, 315)),
    "main_street": _mk(F, {k: v[0] for k, v in _KM["main_street"]["stand"].items()}, {k: 443 for k in _KM["main_street"]["stand"]},
                       seats=dict(_KM["main_street"]["seats"])),
    "school_hallway": _mk(F, dict(left=500, center=1200, right=1900, at_lockers=(1410, SEAM + 8)),
                          dict(left=443, center=443, right=443, at_lockers=430),
                          lockers=((88, 692), (1108, 1712)), door=900, notice_board=(1030, 300, 300, 200)),
    "gym": _mk(F, dict(left=600, center=1200, right=1800), dict(left=443, center=443, right=443),
               ball_cart=(1960, SEAM - 150), hoop_x=2240, bleachers_x=420),
    "running_track": _mk(1135, dict(start=(330, 1135), mid=(1200, 1135), finish=(2060, 1135)),
                         dict(start=360, mid=360, finish=360),
                         lanes=[((a + b) / 2, round(300 + (((a + b) / 2) - 975) * .55)) for a, b in zip(LANES, LANES[1:])],
                         start_x=300, finish_x=2060, egg_table=(600, 900)),
    "downtown_tower": _mk(1240, dict(left=700, door=1200, right=1580), dict(left=130, door=130, right=130),
                          floors=[round(tower_floor_y(k)) for k in range(TW_N + 1)], tower_x="nv_real.tower_x(y)",
                          gondola_floor=20, note="climber on the face: hs ~ 40 px near floor 20"),
    "tower_facade": _mk(None, {}, {}, floor_px=FACADE_FLOOR, corner_x=320, column_w=300, columns_x=list(range(330, W + 1, 300)),
                        note="tiles vertically every 1350 px; run lane x 800-1900 (on the glass), hs ~ 420"),
    "tv_studio": _mk(1160, dict(left=(880, 1160), center=(1200, 1160), right=(1520, 1160), mat_edge=(1900, 1200)),
                     dict(left=443, center=443, right=443, mat_edge=450),
                     seats=dict(front_row=[(x, 880) for x in range(200, 2300, 180)]), front_row_hs=250 * .86,
                     mat=((MAT_BACK, 620, 1780), (MAT_FRONT, 260, 2140)), screen=(820, 150, 760, 380), bell=(2250, 1000),
                     judges_table=(2000, 1010, 330, 120)),
    "roof_night": _mk(1150, dict(center=(1100, 1150), rosie=(1500, 1170), ridge=(900, ROOF_RIDGE + 40), ladder_top=(2150, 1250)),
                      dict(center=443, rosie=450, ridge=360, ladder_top=470),
                      seats=dict(roof_sit=(1100, 1110)), chimney=(1580, 1730, ROOF_RIDGE - 214)),
    "festival_square": _mk(F, dict(left=(500, F), center=(1200, F), lamp_post=(LAMPS_X[1] - 40, F), lamp_left=(LAMPS_X[0] + 40, F)),
                           dict(left=443, center=443, lamp_post=443, lamp_left=443),
                           lamps_x=LAMPS_X, lamp_pole_grip=(LAMPS_X[1], F - 300), carts=((330, 1010), (2060, 1010)),
                           screen=(80, 330, 470, 270), clock=(1200, 180)),
    "leo_dojo": _mk(F, dict(left=600, center=1200, right=1700, door=320), dict(left=443, center=443, right=443, door=443),
                    mats=(440, 1960, 1030, 1300), mop=(600, SEAM), bags_x=(1860, 2080), window=(70, 260, 470, 470)),
}


# WALK zones (v2 placement QA, format in nv_sets.WALK): floor polygons + props on the floor baked into far/mid.
def _rc(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


_ROOM = [_rc(-50, 2450, SEAM - 15, 1400)]
WALK = {
    "kitchen": dict(floor=_ROOM, block=[("table", 945, 1425, 920, 1108), ("chair", 1100, 1240, 870, 1115),
                                        ("spare_chair", 1940, 2080, 870, 1115)]),
    "bedroom": dict(floor=_ROOM, block=[("bed", 804, 1494, 795, 1108), ("desk", 1614, 1944, 900, 1108),
                                        ("plant", 339, 459, 930, 1035)]),
    "main_street": dict(floor=[_rc(-50, 2450, 985, 1400)],
                        block=[("bench", 340, 600, 860, 1118), ("fir_tub", 590, 716, 880, 1075),
                               ("fir_tub", 1383, 1537, 830, 1075), ("fir_tub", 2257, 2373, 880, 1075),
                               ("streetlamp", 100, 140, 600, 1118), ("streetlamp", 2020, 2060, 600, 1118),
                               ("bin", 2169, 2244, 969, 1074)]),
    "school_hallway": dict(floor=_ROOM, block=[("backpack", 560, 660, 1000, 1100)]),
    "gym": dict(floor=_ROOM, block=[("mat_stack", 900, 1128, 866, 1016), ("ball_cart", 1815, 2085, 759, 990)]),
    "running_track": dict(floor=[_rc(-50, 2450, LANES[0] - 10, 1400)], block=[]),
    "tv_studio": dict(floor=[_rc(-50, 2450, MAT_BACK - 10, 1400),
                             _rc(-50, 2450, 880, MAT_BACK)],      # front row of the stands, behind the ad boards
                      block=[("tv_camera", 170, 350, 1094, 1330), ("tv_camera", 2024, 2296, 1094, 1330),
                             ("light_stand", 480, 560, 950, 1335), ("light_stand", 1840, 1920, 950, 1335),
                             ("judges_table", 2000, 2330, 1010, 1130)]),
    "leo_dojo": dict(floor=_ROOM, block=[]),
    "festival_square": dict(floor=[_rc(-50, 2450, 950, 1400)],
                            block=[("food_cart", 195, 465, 659, 1012), ("food_cart", 1925, 2195, 659, 1012),
                                   ("lamp_post", LAMPS_X[0] - 18, LAMPS_X[0] + 18, 500, F),
                                   ("lamp_post", LAMPS_X[1] - 18, LAMPS_X[1] + 18, 500, F)]),
    "roof_night": dict(floor=[_rc(-50, 2450, ROOF_RIDGE - 10, ROOF_EAVE + 10)], block=[]),
}


def attach(v):
    global V
    V = v
    return DRAW, MARKS, NATIVE


if __name__ == "__main__":
    import nv_sets as VS
    names = sys.argv[1:] or list(DRAW) + ["kitchen:night", "bedroom:night", "main_street:night"]
    items = []
    for key in names:
        name, _, tod = key.partition(":")
        im = VS.bake(name, tod or "day")
        fn = f"set_{name}.png" if not tod or tod == "day" else f"set_{name}_{tod}.png"
        im.save(HERE / "assets" / fn)
        items.append((key, im))
        print("wrote", fn, flush=True)
    if not sys.argv[1:]:
        VS.sheet(items, str(HERE / "assets" / "realworld_sets_sheet.png"), cols=3, cw=530)
        print("wrote realworld_sets_sheet.png")
