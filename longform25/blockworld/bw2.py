"""Block World style B2 (owner 2026-11-29): flat colours, outlines on LAYERS/MASSES (not per block), thin lines between earth
strata, lots of small detail; our own blocky cast (not any game's characters)."""
import cairo, math, random
W, H = 1920, 1080
INK = (.10, .09, .12)
def C(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
def mul(c, k): return tuple(max(0, min(1, x * k)) for x in c)
def path(c, pts): c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
def fill(c, pts, col, a=1.0): path(c, pts); c.set_source_rgba(*col, a); c.fill()
def stroke(c, pts, w, col=INK, closed=True):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    if closed: c.close_path()
    c.set_source_rgb(*col); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def rect(c, x, y, w, h, col, a=1.0): c.rectangle(x, y, w, h); c.set_source_rgba(*col, a); c.fill()
def mass(c, rects, col, ow=7, shade=None, hi=None):
    """union of blocks with ONE bold outline: stroke all wide first, then fill all"""
    for x, y, w, h in rects: c.rectangle(x, y, w, h); c.set_source_rgb(*INK); c.set_line_width(ow * 2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for x, y, w, h in rects: rect(c, x - .5, y - .5, w + 1, h + 1, col)
    if shade: [rect(c, x, y + h * .72, w, h * .28 + .5, shade) for x, y, w, h in rects]
    if hi: [rect(c, x + w * .12, y + h * .12, w * .3, h * .18, hi) for x, y, w, h in rects[::2]]
def stepped_surface(x0, B, heights, base_y):
    pts = []; x = x0
    for h in heights: y = base_y - h * B; pts += [(x, y), (x + B, y)]; x += B
    return pts
def terrain(c, x0, B, heights, base_y, rng, cave=None):
    top = stepped_surface(x0, B, heights, base_y); right = top[-1][0]
    ground = top + [(right, H + 10), (x0, H + 10)]
    fill(c, ground, C("8a8f98"))                                                     # stone
    dirt_bot = [(x, y + 2.6 * B) for x, y in top]; fill(c, top + dirt_bot[::-1], C("8b5e3c"))
    grass_bot = [(x, y + .28 * B) for x, y in top]; fill(c, top + grass_bot[::-1], C("5ec43c"))
    stroke(c, grass_bot, 3, mul(C("3f8f2a"), .9), closed=False); stroke(c, dirt_bot, 3, mul(C("5a3c26"), .9), closed=False)
    deep = [(x, y + 5.2 * B) for x, y in top]; stroke(c, deep, 3, C("6a6e78"), closed=False)
    fill(c, deep + [(right, H + 10), (x0, H + 10)], C("70747e"))
    for i in range(len(heights)):                                                    # detail: pebbles, roots, ores, cracks
        xb = x0 + i * B; yt = base_y - heights[i] * B
        for _ in range(2): px, py = xb + rng.random() * B, yt + .45 * B + rng.random() * 2 * B; c.arc(px, py, B * .05, 0, 7); c.set_source_rgb(*mul(C("8b5e3c"), .78)); c.fill()
        if rng.random() < .35: rx = xb + rng.random() * B; stroke(c, [(rx, yt + .3 * B), (rx + 6, yt + .7 * B), (rx - 4, yt + B)], 2.5, mul(C("8b5e3c"), .65), closed=False)
        for _ in range(2):
            ox, oy = xb + rng.random() * B * .8, yt + 2.9 * B + rng.random() * 2.2 * B
            if rng.random() < .28: col = C(rng.choice(["3fd0d8", "ffcc33", "e8392e", "8f5ad0"])); fill(c, [(ox, oy), (ox + B * .14, oy - B * .07), (ox + B * .22, oy + B * .05), (ox + B * .07, oy + B * .13)], col); stroke(c, [(ox, oy), (ox + B * .14, oy - B * .07), (ox + B * .22, oy + B * .05), (ox + B * .07, oy + B * .13)], 2)
            else: stroke(c, [(ox, oy), (ox + B * .15, oy + B * .05), (ox + B * .2, oy + B * .2)], 2, mul(C("8a8f98"), .72), closed=False)
    if cave:
        cx, cy, cw, ch = cave; pts = [(cx, cy), (cx + cw * .2, cy - ch * .5), (cx + cw * .55, cy - ch * .62), (cx + cw * .85, cy - ch * .4), (cx + cw, cy), (cx + cw * .8, cy + ch * .35), (cx + cw * .2, cy + ch * .3)]
        fill(c, pts, C("1c1a22")); stroke(c, pts, 5)
    stroke(c, top + [(right, H + 50), (x0, H + 50)], 7)                              # ONE bold outline round the land mass
    for i in range(len(heights)):                                                    # grass tufts + flowers on top
        xb = x0 + i * B; yt = base_y - heights[i] * B
        for k in range(3):
            gx = xb + (k + .3 + .4 * rng.random()) * B / 3; fill(c, [(gx - 5, yt + 1), (gx, yt - 12 - 8 * rng.random()), (gx + 5, yt + 1)], C("4caa30"))
        if rng.random() < .25: fx = xb + rng.random() * B; stroke(c, [(fx, yt), (fx, yt - 22)], 3, C("3f8f2a"), closed=False); c.arc(fx, yt - 24, 7, 0, 7); c.set_source_rgb(*C(rng.choice(["e8392e", "ffd24a", "f06aa0", "ffffff"]))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
    return top
def tree(c, x, ground_y, B, rng, h=4, kind="oak"):
    trunk = [(x, ground_y - (k + 1) * B, B, B) for k in range(h)]
    mass(c, trunk, C("8a5a32"), 6); [stroke(c, [(x + B * (.3 + .4 * rng.random()), ground_y - (k + 1) * B + 6), (x + B * (.3 + .4 * rng.random()), ground_y - k * B - 6)], 2, mul(C("8a5a32"), .7), closed=False) for k in range(h)]
    can = []
    for dx in range(-2, 3):
        for dy in range(2):
            if abs(dx) == 2 and dy == 1 and rng.random() < .7: continue
            can.append((x + dx * B, ground_y - (h + 1 + dy) * B, B, B))
    can += [(x + dx * B, ground_y - (h + 3) * B, B, B) for dx in range(-1, 2)]
    mass(c, can, C("3fa046"), 7, shade=mul(C("3fa046"), .86))
    for _ in range(14): px = x - 2 * B + rng.random() * 5 * B; py = ground_y - (h + 3) * B + rng.random() * 2.6 * B; c.arc(px, py, B * .09, 0, 7); c.set_source_rgb(*mul(C("3fa046"), 1.22)); c.fill()
    if kind == "apple": [(c.arc(x - B + rng.random() * 3 * B, ground_y - (h + 1) * B + rng.random() * B, B * .1, 0, 7), c.set_source_rgb(*C("e8392e")), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(2), c.stroke()) for _ in range(4)]
def sky(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C(top)); g.add_color_stop_rgb(1, *C(bot)); c.set_source(g); c.paint()
def far_layer(c, base_y, amp, step, col, seed, ow=4):
    r = random.Random(seed); pts = [(-50, H)]; x = -50
    while x < W + step: h = amp * (.35 + .65 * r.random()); pts += [(x, base_y - h), (x + step, base_y - h)]; x += step
    pts += [(W + step, H)]; fill(c, pts, col); stroke(c, pts[1:-1], ow, mul(col, .7), closed=False)
def cloud(c, x, y, s):
    R = [(x, y, 2 * s, s), (x + .6 * s, y - .6 * s, 1.4 * s, .7 * s), (x + 1.6 * s, y - .3 * s, 1.2 * s, .5 * s)]
    mass(c, R, (1, 1, 1), 4)
def person(c, x, y, s, shirt, pants, skin, hair, face="happy", arm=(0, 0), leg=(0, 0), style="m", facing=1, held=None, held_back=None):
    """our blocky person (side/3-4 view): block head with big cartoon eyes, block torso, block limbs; bold outlines.
    style: 'm' spiky hair (Max) | 'braids' (girlfriend) | 'cap' (Jay)"""
    sk, sh, pa, hr = C(skin), C(shirt), C(pants), C(hair); ow = 4
    bw, bh = s * .82, s * 1.05; lw, lh = s * .38, s * 1.0; aw, ah = s * .32, s * .98
    hipy = y - lh; shy = hipy - bh
    def limb(px, py, ang, w, h, col, endcol, extra=None):
        c.save(); c.translate(px, py); c.rotate(math.radians(ang)); c.rectangle(-w / 2, 0, w, h); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(ow); c.stroke()
        c.rectangle(-w / 2, h * .8, w, h * .2); c.set_source_rgb(*endcol); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(ow); c.stroke()
        if extra: extra(c, h)
        c.restore()
    limb(x - lw * .3, hipy, leg[0], lw, lh, mul(pa, .82), C("3a2a22")); limb(x - bw * .15, shy + s * .1, -arm[1], aw, ah, mul(sh, .82), mul(sk, .9), held_back)
    c.rectangle(x - bw / 2, shy, bw, bh); c.set_source_rgb(*sh); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(ow); c.stroke()
    rect(c, x - bw / 2 + 2, shy + bh * .78, bw - 4, bh * .1, mul(sh, .8))
    if style == "m": c.rectangle(x - bw * .18, shy + bh * .12, bw * .36, bh * .42); c.set_source_rgb(*mul(sh, .88)); c.fill()                       # hoodie pocket strip
    if style == "braids": c.rectangle(x - bw / 2, shy + bh * .55, bw, bh * .45); c.set_source_rgb(*mul(sh, .9)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    limb(x + lw * .3, hipy, leg[1], lw, lh, pa, C("3a2a22"))
    hs = s; hx = x - hs / 2 + hs * .06 * facing; hy = shy - hs * 1.02
    if style == "braids":
        for bx_ in (hx - hs * .12, hx + hs * .92): c.rectangle(bx_, hy + hs * .3, hs * .2, hs * 1.15); c.set_source_rgb(*hr); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.rectangle(hx, hy, hs, hs); c.set_source_rgb(*sk); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(ow); c.stroke()
    if style == "m":
        pts = [(hx, hy + hs * .32), (hx, hy)] + [(hx + hs * (k + .5) / 5, hy - hs * (.28 if k % 2 == 0 else .16)) for k in range(5)] + [(hx + hs, hy), (hx + hs, hy + hs * .3), (hx + hs * .7, hy + hs * .22), (hx + hs * .4, hy + hs * .3), (hx + hs * .15, hy + hs * .2)]
        fill(c, pts, hr); stroke(c, pts, 3)
    elif style == "braids":
        pts = [(hx - hs * .05, hy + hs * .45), (hx - hs * .05, hy - hs * .06), (hx + hs * 1.05, hy - hs * .06), (hx + hs * 1.05, hy + hs * .45), (hx + hs * .85, hy + hs * .22), (hx + hs * .5, hy + hs * .3), (hx + hs * .15, hy + hs * .22)]
        fill(c, pts, hr); stroke(c, pts, 3); c.rectangle(hx + hs * .62, hy - hs * .14, hs * .22, hs * .14); c.set_source_rgb(*C("ffd24a")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke()
    elif style == "cap":
        pts = [(hx - hs * .04, hy + hs * .3), (hx - hs * .04, hy - hs * .1), (hx + hs * 1.04, hy - hs * .1), (hx + hs * 1.04, hy + hs * .3)]; fill(c, pts, C("20242c")); stroke(c, pts, 3)
        bill = [(hx + hs * (1.04 if facing > 0 else -.04), hy + hs * .2), (hx + hs * (1.4 if facing > 0 else -.4), hy + hs * .26), (hx + hs * (1.4 if facing > 0 else -.4), hy + hs * .34), (hx + hs * (1.04 if facing > 0 else -.04), hy + hs * .32)]; fill(c, bill, C("20242c")); stroke(c, bill, 3)
    ex = hx + hs * (.38 if facing > 0 else .24); ey = hy + hs * .5
    for dx in (0, hs * .32):
        r = hs * (.13 if face != "shock" else .16); c.arc(ex + dx, ey, r, 0, 7); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
        c.arc(ex + dx + r * .3 * facing, ey + (0 if face != "det" else r * .2), r * (.5 if face != "shock" else .35), 0, 7); c.set_source_rgb(*INK); c.fill()
    if face == "det": stroke(c, [(ex - hs * .14, ey - hs * .22), (ex + hs * .1, ey - hs * .14)], 3, closed=False); stroke(c, [(ex + hs * .22, ey - hs * .14), (ex + hs * .46, ey - hs * .22)], 3, closed=False)
    mx = hx + hs * .52
    if face == "happy": c.new_path(); c.arc(mx, hy + hs * .74, hs * .12, .25, 2.9); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    elif face == "shock": c.new_path(); c.arc(mx, hy + hs * .8, hs * .08, 0, 7); c.set_source_rgb(*INK); c.fill()
    elif face == "det": stroke(c, [(mx - hs * .12, hy + hs * .8), (mx + hs * .12, hy + hs * .78)], 3, closed=False)
    elif face == "laugh": pts = [(mx - hs * .16, hy + hs * .7), (mx + hs * .16, hy + hs * .7), (mx, hy + hs * .88)]; fill(c, pts, C("8a2a2a")); stroke(c, pts, 3)
    for cx_ in (hx + hs * .18, hx + hs * .84): c.arc(cx_, hy + hs * .7, hs * .07, 0, 7); c.set_source_rgba(1, .45, .45, .45); c.fill()
    limb(x + bw * .42, shy + s * .1, arm[0], aw, ah, sh, sk, held)
def sword(kind="wood"):
    blade = {"wood": "b8864e", "stone": "9aa0a8", "iron": "e0e6ee", "gold": "ffd24a", "crystal": "7ee8f0", "fire": "ff7a2a"}[kind]
    def fn(c, h):
        c.save(); c.translate(0, h * .92); c.rotate(math.radians(180))
        pts = [(-6, 0), (6, 0), (6, h * 1.05), (0, h * 1.2), (-6, h * 1.05)]; fill(c, pts, C(blade)); stroke(c, pts, 3)
        rect(c, -18, -2, 36, 9, C("6a4a2a")); c.rectangle(-18, -2, 36, 9); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        if kind in ("crystal", "fire"):
            g = cairo.RadialGradient(0, h * .6, 0, 0, h * .6, h * .9); g.add_color_stop_rgba(0, *C(blade), .5); g.add_color_stop_rgba(1, *C(blade), 0); c.set_source(g); c.arc(0, h * .6, h * .9, 0, 7); c.fill()
        c.restore()
    return fn
def label(c, x, y, txt, size, col="ffd24a", bg=(.13, .13, .16)):
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); e = c.text_extents(txt)
    c.rectangle(x - e.width / 2 - 22, y - size * .95, e.width + 44, size * 1.45); c.set_source_rgba(*bg, .88); c.fill(); c.move_to(x - e.width / 2 - e.x_bearing, y); c.set_source_rgb(*C(col)); c.show_text(txt)
