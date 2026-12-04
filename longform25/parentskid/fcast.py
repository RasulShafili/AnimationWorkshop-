"""parentskid cast + sharp story props (drawn after F.set so they stay in focus)."""
from rlib import *
from props import *

# ---- cast (readable at a glance: Sam teal hoodie + glowing white sneakers; Danny red flannel jacket, torn light jeans, band-aid;
#      Rosa magenta top, denim skirt, black ponytail + yellow scrunchie; Brock tall, black jacket, backwards cap)
SAM = Ch("SAM", 360, "2ab0a0", "1a8a80", "2c3550", "e8fbff", "messy", "6a4024", kind="boy", extra={"hoodie": 1})
DANNY = Ch("DANNY", 355, "c8382e", "9a2a24", "7a9ac8", "e8e4dc", "spiky", "c89a4a", kind="boy", extra={"jacket": 1, "bandaid": 1})
ROSA = Ch("ROSA", 345, "d84a9a", "b03a7a", "3a3a54", "f4f4f4", "pony", "1e1414", kind="girl", extra={"skirt": "4a6aa8", "clip": "ffd34a"})
DAD = Ch("DAD", 395, "8a8e96", "6a6e76", "2e3240", "2a2a2e", "short", "6a5040", kind="man", extra={"glasses": 1, "cardigan": 1})
MOM = Ch("MOM", 380, "d84a9a", "b03a7a", "2e3048", "3a3a44", "bun", "2a1e1a", kind="woman", extra={"cardigan": 1})
BROCK = Ch("BROCK", 405, "2a2a30", "1a1a20", "3a4458", "f4f4f4", "short", "3a2a1a", kind="boy", extra={"jacket": 1, "cap": "b02a2a"})
MAYOR = Ch("MAYOR", 395, "e8e4dc", "c8c2b8", "3a3e4e", "2a1e18", "bald", "000000", kind="man", extra={"tie": "3a5aa8", "glasses": 1})
MIKE = Ch("MIKE", 385, "3a6aa8", "2a5088", "3a3a44", "e8e4dc", "spiky", "c89a4a", kind="boy", extra={"jacket": 1})
MIKE_OLD = Ch("MIKE", 395, "3a6aa8", "2a5088", "3a3a44", "2a2a2e", "short", "9a8a7a", kind="man", extra={"cardigan": 1})
TEACHER = Ch("TEACHER", 375, "a86a4a", "8a5238", "3a3a48", "3a2a20", "bun", "6a4a3a", kind="woman", extra={"glasses": 1, "cardigan": 1})
DANNY_KID_RIDE = DANNY


# ================================================================ small props
def cassette(c, x, y, s=1., label="For Sam", spin=0.):
    """cassette tape, centre (x, y); hand-written label"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -110, -70, 220, 140, 10); fill(c, C("2a2a30"))
    c.new_path(); rrect(c, -95, -58, 190, 70, 6); fill(c, C("f4f0e0"))
    font(c, 22, False); text(c, label, -85, -28, C("1a1a1a"))
    c.new_path(); rrect(c, -60, 20, 120, 34, 8); fill(c, C("4a4a52"))
    for sd in (-1, 1):
        cx = sd * 34; c.new_path(); c.arc(cx, 37, 13, 0, 7); fill(c, C("f4f4f4"))
        for k in range(6): a = spin * sd + k * 1.05; line(c, [(cx, 37), (cx + math.cos(a) * 11, 37 + math.sin(a) * 11)], C("2a2a30"), 2)
    c.restore()


def cassette_hold(s=.5, label="For Sam"):
    return lambda c, hp, a: cassette(c, hp[0], hp[1] - 10 * s, s, label)


def walkman(c, x, y, s=1., on=0.):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -70, -95, 140, 190, 14); fill(c, C("c83a3a"))
    c.new_path(); rrect(c, -55, -75, 110, 80, 8); fill(c, C("2a2a30")); c.new_path(); rrect(c, -40, -60, 80, 50, 6); fill(c, C("5a5a64"))
    for k in range(4): c.new_path(); rrect(c, -58 + k * 30, 30, 24, 16, 4); fill(c, C("e8e8ec"))
    c.new_path(); c.arc(40, 70, 7, 0, 7); fill(c, C("5aff8a") if on else C("3a3a3a"))
    c.restore()


def capsule(c, x, yf, s=1., open_=0., rust=1.):
    """the school time capsule: metal box on the floor, lid opens up"""
    c.save(); c.translate(x, yf); c.scale(s, s)
    body = mix(C("8a96a2"), C("8a5a3a"), .5 * rust)
    c.new_path(); rrect(c, -200, -160, 400, 160, 12); fill(c, body)
    for k in range(5): c.new_path(); c.arc(-170 + k * 85, -140, 7, 0, 7); fill(c, mix(body, (0, 0, 0), .3))
    font(c, 22); text(c, "CLASS OF '96", -80, -70, C("2a2a30"))
    if open_ < .5:
        c.new_path(); rrect(c, -205, -175, 410, 30, 8); fill(c, mix(body, (1, 1, 1), .1))
    else:                                                   # lid standing open behind the box (we see its inside)
        lh = 150 * (open_ - .5) * 2; c.new_path(); c.move_to(-200, -160); c.line_to(-185, -160 - lh); c.line_to(185, -160 - lh); c.line_to(200, -160); c.close_path(); fill(c, mix(body, (0, 0, 0), .35))
        line(c, [(-185, -160 - lh), (185, -160 - lh)], mix(body, (1, 1, 1), .15), 8)
    if open_ > .5:
        c.new_path(); rrect(c, -180, -175, 360, 30, 6); fill(c, C("2a2420"))
        cassette(c, -60, -195, .45); c.new_path(); rrect(c, 40, -215, 130, 90, 4); fill(c, C("f4f0e4")); c.rectangle(50, -205, 110, 60); fill(c, C("6a8a5a"))
    for k in range(int(30 * rust)): r = random.Random(k); c.new_path(); c.arc(r.uniform(-190, 190), r.uniform(-150, -10), r.uniform(3, 9), 0, 7); fill(c, (.5, .3, .15, .45))
    c.restore()


def skateboard(c, x, y, s=1., ang=0., col="e84a3a", broken=False):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if broken:
        c.new_path(); rrect(c, -120, -12, 110, 20, 10); fill(c, C(col)); c.new_path(); rrect(c, 10, -6, 110, 20, 10); fill(c, C(col))
    else:
        c.new_path(); rrect(c, -130, -12, 260, 20, 10); fill(c, C(col)); line(c, [(-100, -6), (100, -6)], (1, 1, 1, .4), 3)
    for wx in (-80, 80):
        if broken and wx < 0: continue
        c.new_path(); c.arc(wx, 16, 12, 0, 7); fill(c, C("f0e0a0"))
    c.restore()


def drumsticks(c, hp, a=0., s=1.):
    line(c, [(hp[0] - 10 * s, hp[1]), (hp[0] + 60 * s * math.cos(a - .6), hp[1] + 60 * s * math.sin(a - .6))], C("e8c88a"), 7 * s)


def newspaper(c, x, y, s=1., head="SEPT 16, 1996", sub="VALLEY DAILY", photo=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -260, -330, 520, 660, 6); fill(c, C("efe8d8"))
    font(c, 40); text(c, sub, -220, -270, C("1a1a1a")); line(c, [(-230, -250), (230, -250)], C("1a1a1a"), 4)
    font(c, 54); text(c, head, -230, -180, C("1a1a1a"))
    c.rectangle(-230, -140, 460, 230); fill(c, C("9a9488"))
    if photo: photo(c)
    for k in range(9): line(c, [(-230, 120 + k * 22), (230 - (k % 3) * 40, 120 + k * 22)], (0, 0, 0, .35), 6)
    c.restore()


def map_paper(c, x, y, s=1., t=0.):
    """grandpa's old tunnel map: town, river, red dashed tunnel to the dam"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -330, -220, 660, 440, 6); fill(c, C("e8dcb8"))
    for k in range(6): line(c, [(-330 + k * 132, -220), (-330 + k * 132, 220)], (0, 0, 0, .08), 2)
    line(c, [(-330, 120), (-100, 60), (120, 100), (330, 40)], C("5a8ac8"), 18)
    for k in range(10): c.rectangle(-280 + (k % 5) * 50, -120 + (k // 5) * 50, 34, 30); fill(c, C("b89a7a"))
    c.rectangle(200, -180, 110, 200); fill(c, C("8a8a8a")); font(c, 22); text(c, "DAM", 225, -60, C("1a1a1a"))
    c.set_dash([18, 12]); line(c, [(-170, -40), (-20, -90), (100, -60), (200, -100)], C("d83a3a"), 6); c.set_dash([])
    font(c, 20, False); text(c, "TUNNEL 1943 - SEALED", -200, 180, C("6a3a2a")); text(c, "X", -180, -30, C("d83a3a"))
    c.restore()


def flashlight(c, hp, a=0., on=1., length=900, s=1.):
    """torch in the hand + a cone of light along angle a"""
    x, y = hp; dx, dy = math.cos(a), math.sin(a)
    if on:
        c.new_path(); c.move_to(x, y); c.line_to(x + dx * length - dy * length * .3, y + dy * length + dx * length * .3)
        c.line_to(x + dx * length + dy * length * .3, y + dy * length - dx * length * .3); c.close_path()
        g = cairo.RadialGradient(x, y, 0, x, y, length); g.add_color_stop_rgba(0, 1, .95, .75, .45); g.add_color_stop_rgba(1, 1, .95, .75, 0); c.set_source(g); c.fill()
    line(c, [(x - dx * 26 * s, y - dy * 26 * s), (x + dx * 26 * s, y + dy * 26 * s)], C("3a3a44"), 16 * s)


def drumkit(c, x, yf, s=1., hit=0.):
    """drum kit seen from the front; hit 0..1 shakes the snare + cymbal"""
    c.save(); c.translate(x, yf); c.scale(s, s)
    c.new_path(); ell(c, 0, -130, 120, 120); fill(c, C("c8382e")); c.new_path(); ell(c, 0, -130, 92, 92); fill(c, C("f4f0e4"))
    font(c, 26); text(c, "DANNY", -48, -122, C("c8382e"))
    for sd in (-1, 1):
        c.new_path(); ell(c, sd * 150, -200 + sd * 8 * hit, 70, 26); fill(c, C("e8e8ec")); c.rectangle(sd * 150 - 70, -200, 140, 60); fill(c, C("c8382e"))
        line(c, [(sd * 230, -10), (sd * 230, -330)], C("8a8a90"), 6)
        c.save(); c.translate(sd * 230, -330); c.rotate(sd * .2 * hit); c.new_path(); ell(c, 0, 0, 100, 14); fill(c, C("e8c040")); c.restore()
    c.restore()


def raft(c, x, y, s=1., sink=0.):
    c.save(); c.translate(x, y + sink * 40); c.rotate(.15 * sink); c.scale(s, s)
    for k in range(3): c.new_path(); rrect(c, -220, -40 + k * 28, 440, 26, 6); fill(c, C(["a8603a", "8a6a3a", "6a8a5a"][k]))
    c.rectangle(-10, -260, 14, 230); fill(c, C("6a4a2a")); c.new_path(); c.move_to(4, -250); c.line_to(130, -160); c.line_to(4, -120); fill(c, C("f4f0e4"))
    c.restore()


def mic(c, x, y, s=1.):
    line(c, [(x, y), (x, y + 140 * s)], C("3a3a44"), 8 * s); c.new_path(); ell(c, x, y - 20 * s, 26 * s, 36 * s); fill(c, C("5a5a64"))
    for k in range(4): line(c, [(x - 20 * s, y - 40 * s + k * 12 * s), (x + 20 * s, y - 40 * s + k * 12 * s)], C("2a2a30"), 2)


def badge(c, x, y, r=34, txt="ROSA #1", col="ff5aa8"):
    c.new_path(); c.arc(x, y, r, 0, 7); fill(c, C(col)); c.new_path(); c.arc(x, y, r * .8, 0, 7); c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.stroke()
    font(c, r * .42); text(c, txt, x - tw(c, txt) / 2, y + r * .15, (1, 1, 1))


def firework(c, x, y, t, t0, col="ffd24a", r=260, seed=1):
    """rocket trail from below to (x, y) then a burst; t, t0 in seconds"""
    u = t - t0
    if u < 0: return
    if u < .6:
        yy = y + 700 * (1 - u / .6); line(c, [(x, yy), (x, yy + 120)], (1, .9, .6, .8), 5); glow(c, x, yy, 40, "fff0c0", .8); return
    q = clamp((u - .6) / 1.2); rr = random.Random(seed)
    for k in range(28):
        a = k / 28 * 2 * math.pi + rr.uniform(-.05, .05); d = r * ease(q) * rr.uniform(.8, 1.05)
        px, py = x + math.cos(a) * d, y + math.sin(a) * d + 80 * q * q
        line(c, [(x + math.cos(a) * d * .7, y + math.sin(a) * d * .7 + 60 * q * q), (px, py)], (*C(col), 1 - q), 5)
    glow(c, x, y, r * 1.3, col, .45 * (1 - q))


def _blob(c, x, y, r, col, a=1.):
    c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgba(*col[:3], a); c.fill()


def flood_wave(c, x_front, y_base, h, t, f=1, w=3000):
    """detailed wall of flood water moving in direction f (owner 2026-12-04: water scenes need detail):
    dark back body, front body with flow streaks, rolling foam crest, spray thrown forward, debris tumbling, mist at the front"""
    x0 = x_front - f * w; r = random.Random(3)
    def crest(q, amp=1.):                                     # height of the surface at 0..1 along the wave (front = 1)
        front = 1 - .92 * max(0, q - .9) / .1
        return y_base - h * (.62 + .1 * math.sin(q * 17 + t * 5) + .05 * math.sin(q * 41 - t * 9)) * front * amp
    # back body (darker, taller, slower)
    c.new_path(); c.move_to(x0, y_base + 400)
    for k in range(61): q = k / 60; c.line_to(x0 + f * w * q * .97, crest(q, 1.12) - 30)
    c.line_to(x_front - f * 60, y_base + 400); c.close_path(); c.set_source_rgb(*C("2e281e")); c.fill()
    # front body
    pts = [(x0 + f * w * k / 60, crest(k / 60)) for k in range(61)]
    c.new_path(); c.move_to(x0, y_base + 400); [c.line_to(*p) for p in pts]; c.line_to(x_front, y_base + 400); c.close_path()
    g = cairo.LinearGradient(0, y_base - h, 0, y_base + 200); g.add_color_stop_rgb(0, *C("7a6446")); g.add_color_stop_rgb(.45, *C("4e3f2c")); g.add_color_stop_rgb(1, *C("221d16"))
    c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    for k in range(70):                                       # flow streaks moving with the water
        sx = x0 + f * ((r.uniform(0, w) + f * t * 420) % w); sy = r.uniform(y_base - h * .7, y_base + 150); L = r.uniform(60, 180)
        line(c, [(sx, sy), (sx - f * L, sy + r.uniform(-6, 6))], (.85, .78, .62, r.uniform(.12, .3)), r.uniform(2, 5))
    for k in range(25):                                       # brown swirls
        sx = x0 + f * ((r.uniform(0, w) + f * t * 300) % w); sy = r.uniform(y_base - h * .5, y_base + 100)
        c.new_path(); c.arc(sx, sy, r.uniform(14, 40), r.uniform(0, 3), r.uniform(3.5, 6)); c.set_source_rgba(.9, .85, .7, .18); c.set_line_width(3); c.stroke()
    c.restore()
    # debris tumbling in the water (planks, barrels, branches, a tyre)
    for k in range(9):
        q = .35 + .6 * ((k * .137 + t * .05) % 1); dx_ = x0 + f * w * q; dy_ = crest(q) + r.uniform(20, 140) + 10 * math.sin(t * 3 + k)
        c.save(); c.translate(dx_, dy_); c.rotate(t * (1.5 + k % 3) * f + k)
        kind = k % 4
        if kind == 0: c.new_path(); rrect(c, -70, -10, 140, 20, 4); fill(c, C("8a6440")); line(c, [(-60, 0), (60, 0)], C("6a4a2a"), 2)
        elif kind == 1: c.new_path(); rrect(c, -26, -34, 52, 68, 10); fill(c, C("b84a2a")); [line(c, [(-26, yy), (26, yy)], C("7a2a1a"), 4) for yy in (-18, 18)]
        elif kind == 2: line(c, [(-80, 0), (0, -8), (70, 6)], C("5a3e24"), 9); line(c, [(0, -8), (30, -40)], C("5a3e24"), 6); _blob(c, 30, -46, 16, C("4a6a34"))
        else: c.new_path(); c.arc(0, 0, 32, 0, 7); c.set_source_rgb(*C("1a1a1e")); c.set_line_width(14); c.stroke()
        c.restore()
    # foam crest: rolling white blobs along the top, thickest at the front lip
    for k in range(90):
        q = .25 + .75 * k / 90; cx_ = x0 + f * w * q; cy_ = crest(q)
        rr = (8 + 26 * q ** 3) * (0.7 + .3 * math.sin(t * 7 + k * 1.7)); _blob(c, cx_, cy_ + 4, rr, (.95, .95, .92), .85)
        if k % 3 == 0: _blob(c, cx_ - f * 10, cy_ + 22, rr * .6, (.82, .8, .74), .6)
    # spray thrown forward and up from the lip, mist at the front
    lx, ly = pts[-4]
    for k in range(60):
        ph = (k * .618 + t * 1.3) % 1; ang = -1.9 + r.uniform(-.6, .7); sp = r.uniform(120, 420)
        px = lx + f * math.cos(ang + math.pi / 2) * sp * ph * 1.2 + f * 30; py = ly + math.sin(ang) * sp * ph + 500 * ph * ph
        _blob(c, px, py, r.uniform(3, 9) * (1 - ph * .6), (1, 1, 1), .8 * (1 - ph))
    g = cairo.RadialGradient(lx, ly + 80, 10, lx, ly + 80, h * 1.1); g.add_color_stop_rgba(0, 1, 1, 1, .35); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.new_path(); c.arc(lx, ly + 80, h * 1.1, 0, 7); c.set_source(g); c.fill()


def water_surface(c, x0, x1, y0, y1, t, top="5aa8b0", bot="1e4a58", reflect=None, seed=1, speed=1.):
    """sharp animated water: depth gradient, mirrored reflection band, moving ripple highlights, sparkles, shore foam line"""
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *C(top)); g.add_color_stop_rgb(1, *C(bot))
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    if reflect:                                                 # reflection blobs (trees / houses / sky) wobbling
        for (rx, rw, rh, col) in reflect:
            for j in range(int(rh / 12)):
                yy = y0 + j * 12; wob = 8 * math.sin(t * 2.2 * speed + j * .9 + rx * .01)
                c.rectangle(rx - rw / 2 + wob, yy, rw * (1 - j * 12 / rh * .5), 7); c.set_source_rgba(*C(col), .28 * (1 - j * 12 / rh)); c.fill()
    r = random.Random(seed)
    for k in range(int((x1 - x0) * (y1 - y0) / 9000)):
        bx = r.uniform(x0, x1); by = r.uniform(y0, y1); d = (by - y0) / max(1, y1 - y0); L = 20 + 70 * d
        xx = x0 + (bx - x0 + t * 30 * speed * (1 if k % 2 else -.6)) % (x1 - x0); a = .18 + .3 * (.5 + .5 * math.sin(t * 3 + k))
        line(c, [(xx, by), (xx + L, by)], (1, 1, 1, a * (1 - .5 * d)), 2 + 3 * d)
    for k in range(int((x1 - x0) / 60)):                         # sparkles
        sx = r.uniform(x0, x1); sy = r.uniform(y0, y0 + (y1 - y0) * .5); a = max(0, math.sin(t * 4 + k * 2.1)) ** 6
        if a > .05: c.new_path(); c.move_to(sx - 10, sy); c.line_to(sx + 10, sy); c.move_to(sx, sy - 6); c.line_to(sx, sy + 6); c.set_source_rgba(1, 1, .9, a); c.set_line_width(2.5); c.stroke()
    c.restore()
    for k in range(int((x1 - x0) / 26)):                         # foam line along the near shore / top edge
        fx = x0 + k * 26 + 6 * math.sin(t * 2 + k); _blob(c, fx, y0 + 2 + 3 * math.sin(t * 3 + k * .7), 7 + 3 * math.sin(k * 1.3), (1, 1, 1), .45)


def splash(c, x, y, t, t0, s=1., col=(1, 1, 1)):
    """impact splash at shot time t0: crown of droplets, a white column, expanding rings"""
    u = t - t0
    if u < 0 or u > 2.2: return
    r = random.Random(int(x) + 7)
    if u < .9:
        q = u / .9; c.new_path(); c.move_to(x - 40 * s, y); c.curve_to(x - 30 * s, y - 220 * s * math.sin(math.pi * q), x + 30 * s, y - 220 * s * math.sin(math.pi * q), x + 40 * s, y); c.close_path(); c.set_source_rgba(*col, .8 * (1 - q)); c.fill()
        for k in range(26):
            a = -math.pi * r.uniform(.1, .9); sp = r.uniform(180, 420) * s
            px = x + math.cos(a) * sp * u; py = y + math.sin(a) * sp * u * 1.3 + 700 * s * u * u
            if py < y + 10: _blob(c, px, py, r.uniform(4, 11) * s, col, .9 * (1 - q * .7))
    for k in range(3):
        q = clamp((u - k * .25) / 1.6)
        if 0 < q < 1: c.new_path(); c.save(); c.translate(x, y + 6); c.scale(1, .22); c.arc(0, 0, (40 + 260 * q) * s, 0, 7); c.restore(); c.set_source_rgba(*col, .7 * (1 - q)); c.set_line_width(5 * s); c.stroke()


def mist(c, x, y, w, h, t, a=.35, seed=4):
    r = random.Random(seed)
    for k in range(18):
        mx = x + (r.uniform(-w / 2, w / 2) + t * 25 * (1 if k % 2 else -1)) % w - w / 2; my = y + r.uniform(-h / 2, h / 2) + 10 * math.sin(t + k)
        g = cairo.RadialGradient(mx, my, 0, mx, my, r.uniform(90, 200)); g.add_color_stop_rgba(0, .92, .94, .97, a * r.uniform(.5, 1)); g.add_color_stop_rgba(1, .92, .94, .97, 0)
        c.new_path(); c.arc(mx, my, 200, 0, 7); c.set_source(g); c.fill()


def jets(c, pts, t, power=1., seed=2):
    """water bursting out of crack points: arcing streams + droplets + spray"""
    r = random.Random(seed)
    for k, (x, y) in enumerate(pts):
        L = (90 + 70 * (k % 3)) * power
        for j in range(4):
            wob = 6 * math.sin(t * 14 + j * 2 + k); c.new_path(); c.move_to(x, y)
            c.curve_to(x + L * .5, y - 10 + wob, x + L * .9, y + L * .3, x + L * 1.1, y + L * .9 + wob)
            c.set_source_rgba(.82, .9, .96, .55 - j * .1); c.set_line_width((10 - j * 2) * power); c.stroke()
        for j in range(10):
            ph = (j * .1 + t * 1.7 + k * .3) % 1; px = x + L * 1.2 * ph; py = y + L * 1.1 * ph * ph - 10
            _blob(c, px + r.uniform(-8, 8), py, r.uniform(2.5, 6) * power, (.95, .97, 1), .8 * (1 - ph))


def concrete_chunks(c, cx, cy, t, t0, n=14, seed=9):
    """concrete pieces blasted out of the dam at t0, arcing down"""
    u = t - t0
    if u < 0: return
    r = random.Random(seed)
    for k in range(n):
        a = r.uniform(-2.6, -.5); sp = r.uniform(200, 600); px = cx + math.cos(a) * sp * u; py = cy + math.sin(a) * sp * u + 380 * u * u
        sz = r.uniform(14, 46); c.save(); c.translate(px, py); c.rotate(u * r.uniform(-6, 6))
        c.new_path(); c.move_to(-sz, -sz * .6); c.line_to(sz * .8, -sz * .8); c.line_to(sz, sz * .5); c.line_to(-sz * .4, sz * .8); c.close_path(); fill(c, C("8a9098")); line(c, [(-sz, -sz * .6), (sz * .8, -sz * .8)], C("b8bec6"), 3)
        c.restore()


def rain_fx(c, t, n=260, seed=2, a=.5):
    r = random.Random(seed)
    for k in range(n):
        x = (r.uniform(0, W) + t * 200) % W; y = (r.uniform(0, H) + t * 1500 * r.uniform(.8, 1.2)) % H
        line(c, [(x, y), (x - 10, y + 40)], (.8, .86, 1, a), 2)


def pickup(c, x, y, s=1., f=1, col="3a5a8a", t=0, v=0., driver=None, bed=None):
    """boxy 90s pickup truck, wheels on y; bed(c) draws people in the open bed (truck-local coords, bed floor y -90)"""
    c.save(); c.translate(x, y); c.scale(f * s, s); body = C(col)
    c.new_path(); rrect(c, -260, -130, 520, 95, 10); fill(c, body)
    c.new_path(); rrect(c, 20, -230, 170, 110, 10); fill(c, body); c.rectangle(40, -215, 130, 75); fill(c, C("b8d0e0"))
    if driver:
        c.save(); c.rectangle(40, -215, 130, 75); c.clip(); c.new_path(); c.arc(110, -160, 22, 0, 7); fill(c, INK)
        c.new_path(); c.arc(110, -166, 23, math.pi, 0); fill(c, C("b02a2a")); c.new_path(); c.arc(118, -160, 5, 0, 7); fill(c, (1, 1, 1)); c.restore()
    if bed: c.save(); bed(c); c.restore()
    c.rectangle(-260, -140, 280, 14); fill(c, mix(body, (0, 0, 0), .25))
    c.rectangle(240, -110, 26, 18); fill(c, C("f8f0c0"))
    for wx in (-160, 150):
        c.new_path(); c.arc(wx, -32, 44, 0, 7); fill(c, C("2a2a30")); c.new_path(); c.arc(wx, -32, 20, 0, 7); fill(c, C("b8bcc4"))
        a = t * v / 44
        for k in range(4): line(c, [(wx, -32), (wx + math.cos(a + k * 1.57) * 18, -32 + math.sin(a + k * 1.57) * 18)], C("6a6a70"), 3)
    c.restore()


def boxy_car(c, x, y, s=1., f=1, col="b8a070", t=0, v=0.):
    """90s station wagon (square, wood panel)"""
    c.save(); c.translate(x, y); c.scale(f * s, s); body = C(col)
    c.new_path(); rrect(c, -240, -120, 480, 88, 8); fill(c, body)
    c.new_path(); c.move_to(-220, -118); c.line_to(-200, -200); c.line_to(120, -200); c.line_to(170, -118); fill(c, body)
    for x0, x1 in ((-190, -60), (-45, 60), (75, 140)): c.rectangle(x0, -188, x1 - x0, 62); fill(c, C("b8d0e0"))
    c.rectangle(-230, -96, 380, 30); fill(c, C("8a5a32"))
    c.rectangle(225, -100, 20, 16); fill(c, C("f8f0c0"))
    for wx in (-150, 150):
        c.new_path(); c.arc(wx, -30, 36, 0, 7); fill(c, C("2a2a30")); c.new_path(); c.arc(wx, -30, 16, 0, 7); fill(c, C("b8bcc4"))
    c.restore()


def payphone_hand(c, hp, a=0.):
    """black handset in the hand (held at chest height, cord down)"""
    c.save(); c.translate(*hp); c.rotate(-.4); c.new_path(); rrect(c, -14, -60, 28, 120, 12); fill(c, C("1a1a1e")); c.restore()
    c.new_path(); c.move_to(hp[0], hp[1] + 50)
    for k in range(8): c.line_to(hp[0] + (10 if k % 2 else -10), hp[1] + 60 + k * 14)
    c.set_source_rgb(*C("1a1a1e")); c.set_line_width(4); c.stroke()


def phone26(c, x, y, s=1., batt=1, txt=None, photo=None):
    """Sam's 2026 smartphone (front), optional big text or a photo fn drawn inside the screen"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -120, -240, 240, 480, 32); fill(c, C("1a1a1e"))
    c.new_path(); rrect(c, -108, -226, 216, 452, 24); fill(c, C("0e1420"))
    if photo: c.save(); rrect(c, -108, -226, 216, 452, 24); c.clip(); photo(c); c.restore()
    font(c, 22); text(c, f"{batt}%", 50, -196, C("ff4a4a") if batt < 10 else (1, 1, 1))
    if txt:
        font(c, 30); y0 = -40
        for l_ in txt.split("|"): text(c, l_, -tw(c, l_) / 2, y0, (1, 1, 1)); y0 += 46
    c.restore()
