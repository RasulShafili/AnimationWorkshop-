import sys, os, random, math
os.environ.setdefault("SHOW_DATA", "/home/rasul/Desktop/Animations/longform25/discipline/out"); os.environ.setdefault("SHOW_VO", "/home/rasul/Desktop/Animations/longform25/discipline/vo16")
sys.path.insert(0, "/home/rasul/Desktop/Animations/longform25/discipline")
from dlib import *
import cairo
LILY = Char("e8486a", 1.1, hair="2a1c14", style="long", dress=True, skin="f3d6b8")
OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/blockworld/test_sekiller/"
def rr(c, x, y, w, h, r):
    c.new_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def fillg(c, col, k1=1.12, k2=.88, y0=0, y1=1):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *mul(col, k1)); g.add_color_stop_rgb(1, *mul(col, k2)); c.set_source(g)
def blk(c, x, y, s, kind, style, rng, top=False):
    P = {"grass": "7a5536", "dirt": "7a5536", "stone": "8a8e96", "wood": "8a5a32", "leaf": "3fa653", "water": "3d86e0", "ore": "8a8e96"}
    col = C(P[kind]); gr = C("62c444")
    if style == "flat":
        c.rectangle(x, y, s + .6, s + .6); c.set_source_rgb(*col); c.fill(); c.rectangle(x, y, s, s); c.set_source_rgba(0, 0, 0, .08); c.set_line_width(2); c.stroke()
        if kind == "grass": c.rectangle(x, y, s + .6, s * .28); c.set_source_rgb(*gr); c.fill()
        if kind == "ore" and rng.random() < .6: c.arc(x + s * .5, y + s * .5, s * .12, 0, 7); c.set_source_rgb(*C(rng.choice(["4ad0d8", "ffd24a"]))); c.fill()
        return
    r = s * (.18 if style == "soft" else .06)
    rr(c, x + 1, y + 1, s - 2, s - 2, r); fillg(c, col, 1.1, .85, y, y + s); c.fill_preserve()
    if style == "comic": c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    else: c.set_source_rgba(0, 0, 0, .18); c.set_line_width(2); c.stroke()
    if kind == "grass":
        rr(c, x - 2, y - 4, s + 4, s * .34, r); fillg(c, gr, 1.15, .9, y - 4, y + s * .3); c.fill_preserve()
        c.set_source_rgb(*INK) if style == "comic" else c.set_source_rgba(0, .2, 0, .25); c.set_line_width(4 if style == "comic" else 2); c.stroke()
        for k in range(4): c.arc(x + s * (.15 + .23 * k), y + s * .3, s * .07, 0, math.pi); c.set_source_rgb(*mul(gr, .95)); c.fill()
    if kind == "ore": [ (c.arc(x + s * (.25 + .5 * rng.random()), y + s * (.25 + .5 * rng.random()), s * .08, 0, 7), c.set_source_rgb(*C(rng.choice(["4ad0d8", "ffd24a", "e8392e"]))), c.fill()) for _ in range(2)]
    if kind == "leaf": [ (c.arc(x + s * rng.random(), y + s * rng.random(), s * .12, 0, 7), c.set_source_rgb(*mul(col, 1.18)), c.fill()) for _ in range(3)]
    if kind == "water": c.set_source_rgba(1, 1, 1, .3); c.rectangle(x + s * .1, y + s * .2, s * .5, s * .06); c.fill()
    if top and style != "flat":
        c.set_source_rgba(1, 1, 1, .18); rr(c, x + s * .08, y + s * .05, s * .84, s * .12, s * .05); c.fill()
def scene(style, fname):
    cam = Cam((0, -5.6, 1.15), (0, 0, 1.0), 1000); sc = Scene(cam); c = sc.c; rng = random.Random(4)
    S = sc.cam.px(V(0, 0, 0), .5); gx0, gy0 = sc.cam.pr(V(0, 0, 0))   # block size in px, ground line at y=0
    skycols = {"soft": ("6ec0f5", "d8f0ff"), "flat": ("8fd0f0", "e8f6ff"), "comic": ("3f9ae8", "ffe4b0")}[style]
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C(skycols[0])); g.add_color_stop_rgb(1, *C(skycols[1])); c.set_source(g); c.paint()
    if style == "comic":
        for k in range(18): a = k * math.pi / 9; c.move_to(1550, 180); c.line_to(1550 + 1400 * math.cos(a), 180 + 1400 * math.sin(a)); c.line_to(1550 + 1400 * math.cos(a + .08), 180 + 1400 * math.sin(a + .08)); c.close_path(); c.set_source_rgba(1, .95, .7, .18); c.fill()
    c.arc(1550, 180, 85, 0, 7); c.set_source_rgb(*C("ffe066")); c.fill_preserve()
    if style == "comic": c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    else: c.new_path()
    for cx, cy, k in ((200, 160, 1), (650, 110, .8), (1100, 190, 1.1)):
        circ = [(cx + dx * k, cy + dy * k, r * k) for dx, dy, r in ((0, 0, 55), (60, -25, 65), (125, 0, 50))]
        if style == "comic":
            for x_, y_, r_ in circ: c.new_path(); c.arc(x_, y_, r_ + 4, 0, 7); c.set_source_rgb(*INK); c.fill()
        for x_, y_, r_ in circ: c.new_path(); c.arc(x_, y_, r_, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
    # far blocky mountains (stepped), mid hills
    for layer, (col, base, amp, st) in enumerate((("a8bcd8", gy0 - 60, 260, 150), ("86c47a", gy0 - 10, 120, 110))):
        r2 = random.Random(layer + 7); x = -40; c.move_to(-40, H)
        while x < W + 200: h = amp * (.4 + .6 * r2.random()); c.line_to(x, base - h); c.line_to(x + st, base - h); x += st
        c.line_to(W + 200, H); c.close_path(); c.set_source_rgb(*C(col)); c.fill_preserve()
        if style == "comic": c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        else: c.new_path()
    # ground columns (flat where the characters are, hills at the edges)
    hm = lambda i: (2 if i < 3 else 1 if i < 5 else 0) if i < 11 else (0 if i < 22 else 1 if i < 25 else 2)
    k0 = math.ceil(gx0 / S); x0 = gx0 - k0 * S; ncol = int(W / S) + 3
    for i in range(ncol):
        x = x0 + i * S; h = hm(i); top = gy0 - h * S
        for k, yy in enumerate(range(int(top), H + int(S), int(S))):
            kind = "grass" if k == 0 else ("dirt" if k < 3 else ("ore" if rng.random() < .08 else "stone"))
            if 7 <= i <= 9 and k == 0 and h == 0: kind = "water"
            blk(c, x, yy, S, kind, style, rng, top=k == 0)
    def btree(xc, h=4):
        base = gy0 - hm(int((xc - x0) // S)) * S
        for k in range(h): blk(c, xc, base - (k + 1) * S, S, "wood", style, rng)
        for dx in range(-2, 3):
            for dy in range(2): blk(c, xc + dx * S, base - (h + 1 + dy) * S, S, "leaf", style, rng)
        for dx in range(-1, 2): blk(c, xc + dx * S, base - (h + 3) * S, S, "leaf", style, rng)
    btree(x0 + 2 * S); btree(x0 + 24 * S, 5)
    # our cast (normal channel characters, not block people) on the flat ground at y=0 plane
    bx_, by_ = sc.cam.pr(V(-.85, .1, .5)); bs_ = sc.cam.px(V(-.85, .1, .5), .5); blk(c, bx_ - bs_ / 2, by_, bs_, "grass", style, rng, top=True)   # a grass block he sits on
    sit(MAX, 0, (-.85, .1, .5), 25, 1, fz=0.0); MAX.face = FACE["shock"]; MAX.hands = [MAX.hip + V(-.15, -.05, .35), MAX.hip + V(.2, -.1, .55)]; who(MAX, sc)
    pose(LILY, 0, (1.2, .2, 0), 300, "happy", 2); f_, r_ = side(LILY); LILY.hands[1] = LILY.hip + r_ * .3 + V(0, 0, .95); who(LILY, sc)
    pose(JAY, 0, (2.3, .4, 0), 290, "laugh", 3); who(JAY, sc)
    sc.flush()
    tx(sc, MAX.hip[0] * 0 + sc.cam.pr(MAX.hip + V(0, 0, 1.1))[0] + 60, sc.cam.pr(MAX.hip + V(0, 0, 1.1))[1], "?", 90, "ffffff", INK, .12)
    label(sc, W / 2, 110, {"soft": "STYLE A · SOFT CARTOON", "flat": "STYLE B · FLAT CLEAN", "comic": "STYLE C · BOLD COMIC"}[style], 54, "ffd24a")
    a = np.ndarray((H, W, 4), np.uint8, sc.surf.get_data()); from PIL import Image; Image.fromarray(a[:, :, 2::-1]).save(OUT + fname, quality=92)
for st, fn in (("soft", "A_soft_cartoon.jpg"), ("flat", "B_flat_clean.jpg"), ("comic", "C_bold_comic.jpg")): scene(st, fn)
print("ok")
