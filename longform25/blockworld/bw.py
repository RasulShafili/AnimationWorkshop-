"""block-world 2D style test (our own world + characters; side view with light 2.5D depth on blocks)"""
import cairo, math, random
W, H = 1920, 1080
def C(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
def mul(c, k): return tuple(max(0, min(1, x * k)) for x in c)
INK = (.09, .08, .1)
def rect(c, x, y, w, h, col, line=0, a=1):
    c.rectangle(x, y, w, h); c.set_source_rgba(*col, a); c.fill_preserve()
    if line: c.set_source_rgb(*INK); c.set_line_width(line); c.stroke()
    else: c.new_path()
def poly(c, pts, col, line=0, a=1):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgba(*col, a); c.fill_preserve()
    if line: c.set_source_rgb(*INK); c.set_line_width(line); c.stroke()
    else: c.new_path()
def block(c, x, y, s, kind, rng, top=False, dark=1.0, depth=.22):
    """a block: textured front face; optional lit top face (2.5D hint)"""
    P = {"grass": ("7a5536", "5fbf3f"), "dirt": ("7a5536", None), "stone": ("8a8e96", None), "deep": ("5c5f68", None), "wood": ("8a5a32", None),
         "leaf": ("3f9a3c", None), "plank": ("c08a4e", None), "sand": ("e8d49a", None), "water": ("3d86e0", None), "ore": ("8a8e96", None), "glow": ("ffd24a", None)}
    base, topc = P[kind]; b = mul(C(base), dark)
    rect(c, x, y, s, s, b)
    n = 4; q = s / n
    for i in range(n):
        for j in range(n):
            k = rng.random()
            if k < .28: rect(c, x + i * q, y + j * q, q, q, mul(b, .86))
            elif k > .86: rect(c, x + i * q, y + j * q, q, q, mul(b, 1.12))
    if kind == "grass": rect(c, x, y, s, s * .26, mul(C(topc), dark)); [rect(c, x + i * q, y + s * .26, q, q * .7, mul(C(topc), dark * .9)) for i in range(n) if rng.random() < .5]
    if kind == "ore": [rect(c, x + rng.random() * s * .7, y + rng.random() * s * .7, q * 1.1, q * .9, mul(C(rng.choice(["4ad0d8", "e8392e", "ffd24a"])), dark)) for _ in range(3)]
    if kind == "water": rect(c, x, y, s, s, (.6, .85, 1), a=.25)
    if kind == "leaf": [rect(c, x + i * q, y + j * q, q, q, mul(C("57c785"), dark)) for i in range(n) for j in range(n) if rng.random() < .15]
    if top:
        d = s * depth; poly(c, [(x, y), (x + d, y - d), (x + s + d, y - d), (x + s, y)], mul(C(topc or base), dark * 1.18))
    c.rectangle(x, y, s, s); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(1.5); c.stroke()
def sky(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C(top)); g.add_color_stop_rgb(1, *C(bot)); c.set_source(g); c.paint()
def stepped(c, base_y, heights, step, col):
    x = 0; pts = [(0, H)]
    for h in heights: pts += [(x, base_y - h), (x + step, base_y - h)]; x += step
    pts += [(x, H)]; poly(c, pts, col)
def cloud(c, x, y, s, col=(1, 1, 1), a=.95):
    for dx, dy, w, h in ((0, 0, 4, 1), (1, -1, 2, 1), (3, 0, 2, 1)): rect(c, x + dx * s, y + dy * s, w * s, h * s, col, a=a)
def person(c, x, y, s, shirt, pants, skin, hair, face="happy", arm=(0, 0), leg=(0, 0), girl=False, facing=1, eyes_glow=False, held=None):
    """blocky cartoon person (our style: cube head with big cartoon eyes, block body); x,y = feet centre; s = unit (head size)"""
    sk, sh, pa, hr = C(skin), C(shirt), C(pants), C(hair)
    bw, bh = s * .9, s * 1.2; lw = s * .42; lh = s * 1.1; aw = s * .36; ah = s * 1.1; dep = s * .22
    hipy = y - lh; shy = hipy - bh
    def limb(px, py, ang, w, h, col, endcol=None):
        c.save(); c.translate(px, py); c.rotate(math.radians(ang)); rect(c, -w / 2, 0, w, h, col, 3)
        if endcol: rect(c, -w / 2, h * .78, w, h * .22, endcol, 3)
        c.restore()
    limb(x - lw * .55, hipy, leg[0], lw, lh, mul(pa, .85), C("3a2a22")); limb(x - aw * .2 + bw * .45 * facing, shy + s * .08, -arm[1], aw, ah, mul(sh, .85), sk)
    poly(c, [(x - bw / 2, shy), (x - bw / 2 + dep, shy - dep), (x + bw / 2 + dep, shy - dep), (x + bw / 2, shy)], mul(sh, 1.15), 3)
    poly(c, [(x + bw / 2, shy), (x + bw / 2 + dep, shy - dep), (x + bw / 2 + dep, hipy - dep), (x + bw / 2, hipy)], mul(sh, .7), 3)
    rect(c, x - bw / 2, shy, bw, bh, sh, 3)
    if girl: poly(c, [(x - bw / 2, hipy - s * .25), (x + bw / 2, hipy - s * .25), (x + bw / 2 + s * .18, hipy + s * .35), (x - bw / 2 - s * .18, hipy + s * .35)], mul(sh, .9), 3)
    limb(x + lw * .55, hipy, leg[1], lw, lh, pa, C("3a2a22"))
    hs = s; hx = x - hs / 2; hy = shy - hs - s * .04
    poly(c, [(hx, hy), (hx + dep, hy - dep), (hx + hs + dep, hy - dep), (hx + hs, hy)], mul(hr, 1.1), 3)
    poly(c, [(hx + hs, hy), (hx + hs + dep, hy - dep), (hx + hs + dep, hy + hs - dep), (hx + hs, hy + hs)], mul(sk, .78), 3)
    rect(c, hx, hy, hs, hs, sk, 3); rect(c, hx, hy, hs, hs * .3, hr, 0)
    if girl:
        rect(c, hx - s * .14, hy, s * .2, hs * 1.05, hr, 3); rect(c, hx + hs - s * .06, hy, s * .2, hs * 1.05, hr, 3); rect(c, hx, hy, hs, hs * .26, hr, 0)
        rect(c, hx + hs * .62, hy - s * .1, s * .22, s * .16, C("e8392e"), 2)
    else:
        for k in range(4): poly(c, [(hx + k * hs / 4, hy), (hx + k * hs / 4 + hs / 8, hy - s * .22 - (k % 2) * s * .08), (hx + (k + 1) * hs / 4, hy)], hr, 2)
    ex = hx + hs * (.3 if facing > 0 else .22); ey = hy + hs * .5; er = s * .13
    for dx in (0, hs * .36):
        if face == "shock": c.arc(ex + dx, ey, er * 1.25, 0, 7); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke(); c.arc(ex + dx, ey, er * .45, 0, 7); c.fill()
        else: c.arc(ex + dx, ey, er, 0, 7); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke(); c.arc(ex + dx + er * .25, ey, er * .55, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(3)
    if face == "happy": c.arc(hx + hs * .48, hy + hs * .7, s * .14, .3, 2.8); c.stroke()
    elif face == "shock": c.arc(hx + hs * .48, hy + hs * .78, s * .09, 0, 7); c.fill()
    elif face == "det": c.move_to(hx + hs * .36, hy + hs * .76); c.line_to(hx + hs * .62, hy + hs * .74); c.stroke(); c.move_to(hx + hs * .2, hy + hs * .32); c.line_to(hx + hs * .44, hy + hs * .38); c.stroke()
    c.arc(hx + hs * .2, hy + hs * .72, s * .07, 0, 7); c.set_source_rgba(1, .5, .5, .45); c.fill(); c.arc(hx + hs * .78, hy + hs * .72, s * .07, 0, 7); c.fill()
    limb(x + bw * .5 - aw * .1, shy + s * .08, arm[0], aw, ah, sh, sk)
    if held:
        c.save(); c.translate(x + bw * .5, shy + s * .08); c.rotate(math.radians(arm[0])); held(c, 0, ah); c.restore()
def torch(c, x, y, s):
    rect(c, x - s * .08, y - s * .7, s * .16, s * .7, C("8a5a32"), 2); rect(c, x - s * .11, y - s * .86, s * .22, s * .2, C("ffd24a"), 2)
    g = cairo.RadialGradient(x, y - s * .8, 0, x, y - s * .8, s * 3.2); g.add_color_stop_rgba(0, 1, .85, .45, .55); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.arc(x, y - s * .8, s * 3.2, 0, 7); c.fill()
def tree(c, x, ground_y, B, rng, h=5, dark=1.0):
    for k in range(h): block(c, x, ground_y - (k + 1) * B, B, "wood", rng, dark=dark)
    for dx in range(-2, 3):
        for dy in range(2):
            if abs(dx) == 2 and dy == 1: continue
            block(c, x + dx * B, ground_y - (h + 1 + dy) * B, B, "leaf", rng, dark=dark, top=(dy == 1 or abs(dx) == 2))
    block(c, x, ground_y - (h + 3) * B, B, "leaf", rng, top=True, dark=dark)
def label(c, x, y, txt, size, col=(1, .82, .29), bg=(.13, .13, .16)):
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); e = c.text_extents(txt)
    rect(c, x - e.width / 2 - 22, y - size * .95, e.width + 44, size * 1.45, bg, a=.85); c.move_to(x - e.width / 2 - e.x_bearing, y); c.set_source_rgb(*col); c.show_text(txt)
