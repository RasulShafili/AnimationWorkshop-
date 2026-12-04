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


def flood_wave(c, x_front, y_base, h, t, f=1, w=3000):
    """wall of brown water moving in direction f; front edge at x_front"""
    c.new_path(); x0 = x_front - f * w
    c.move_to(x0, y_base)
    for k in range(41):
        q = k / 40; xx = x0 + f * w * q; yy = y_base - h * (.75 + .1 * math.sin(q * 20 + t * 6)) * (1 - .9 * max(0, q - .92) / .08)
        c.line_to(xx, yy)
    c.line_to(x_front, y_base + 400); c.line_to(x0, y_base + 400); c.close_path()
    g = cairo.LinearGradient(0, y_base - h, 0, y_base + 200); g.add_color_stop_rgb(0, *C("5a4a34")); g.add_color_stop_rgb(1, *C("2a2620")); c.set_source(g); c.fill()
    r = random.Random(3)
    for k in range(40):
        xx = x_front - f * r.uniform(0, 260); yy = y_base - h * r.uniform(.4, .95) + 30 * math.sin(t * 8 + k)
        c.new_path(); c.arc(xx, yy, r.uniform(10, 28), 0, 7); fill(c, (.92, .92, .88, .8))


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
