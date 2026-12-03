"""frozen cast + sharp story props (drawn after F.set so they stay in focus)."""
from rlib import *
from props import *

LEO = Ch("LEO", 360, "d8a030", "b88018", "2c3550", "f2f2f2", "messy", "6a4024", kind="boy", extra={"hoodie": 1})
LEO_KIDH = LEO
MIA = Ch("MIA", 240, "e86a8a", "c84a6a", "5a7ad0", "f4f4f4", "pigtails", "5a2e1a", sleeves="short", kind="girl", headk=1.3, extra={"clip": "ffd34a"})
MIA18 = Ch("MIA", 345, "e86a8a", "c84a6a", "3a3a54", "f4f4f4", "pony", "5a2e1a", kind="girl", extra={"jacket": 1})
MIAOLD = Ch("MIA", 335, "8a6ab0", "6a4a90", "3a3a48", "6a4a3a", "bun", "dcdcdc", kind="woman", extra={"glasses": 1, "cardigan": 1})
MOMF = Ch("MOM", 385, "eef0f2", "c8ccd2", "2e3048", "3a3a44", "bun", "3a2416", kind="woman", extra={"cardigan": 1})
MOMF_OLD = Ch("MOM", 375, "eef0f2", "c8ccd2", "2e3048", "3a3a44", "bun", "bcbcbc", kind="woman", extra={"cardigan": 1, "glasses": 1})
ZIA = Ch("ZIA", 350, "2a9a9a", "1a7a7a", "3a3448", "e8c040", "pony", "c8502a", kind="girl", extra={"jacket": 1, "goggles": "e8a040"})
VANCE = Ch("VANCE", 405, "f2f0ea", "d8d4cc", "e8e6e0", "1a1a1a", "quiff", "d8d8d8", kind="man", extra={"tie": "c8a040"})
TEACHER = Ch("GUIDE", 380, "5a7ab0", "4a6a9a", "2e3048", "2a2a2a", "short", "2a1c14", kind="man", extra={"tie": "d84a4a"})


def frost(c, x, y, w, h, a=1., seed=3):
    """frost on glass: white haze thicker at the edges + small ice flowers growing in from the rim"""
    if a <= 0: return
    r = random.Random(seed); c.save(); c.rectangle(x, y, w, h); c.clip()
    g = cairo.RadialGradient(x + w / 2, y + h / 2, min(w, h) * .2, x + w / 2, y + h / 2, max(w, h) * .65)
    g.add_color_stop_rgba(0, .9, .97, 1, .12 * a); g.add_color_stop_rgba(1, .95, .98, 1, .85 * a); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
    for k in range(int(40 * a) + 2):
        sd = r.random(); cx = x + (r.uniform(0, w) if sd < .5 else (r.uniform(0, w * .18) if r.random() < .5 else w - r.uniform(0, w * .18)))
        cy = y + (r.uniform(0, h) if sd >= .5 else (r.uniform(0, h * .12) if r.random() < .5 else h - r.uniform(0, h * .12))); L = r.uniform(8, 22)
        for j in range(6):
            an = j * math.pi / 3 + k; ex, ey = cx + math.cos(an) * L, cy + math.sin(an) * L
            line(c, [(cx, cy), (ex, ey)], (1, 1, 1, .7 * a), 1.6)
    c.restore()


def pod(c, x, yf, s=1., door=0., frost_a=0., mist=0., inside=None, lit="5aff8a", label="POD 7", screen=None, t=0., age=0.):
    """hero cryo pod 7 (front view). inside(c) draws the person inside BEFORE the glass. door 0 closed → 1 open (glass slides up).
    age 0..1 = rust/dirt/scratches over the centuries. screen = (line1, line2) on the base display."""
    w, h = 250 * s, 560 * s; top = yf - h
    body = mix(C("dfe4ea"), C("7a6a58"), age * .6)
    c.new_path(); rrect(c, x - w / 2, top, w, h, 90 * s); fill(c, body)
    c.new_path(); rrect(c, x - w / 2 + 26 * s, top + 48 * s, w - 52 * s, h - 150 * s, 66 * s); fill(c, C("1e2a36"))
    gx, gy, gw, gh = x - w / 2 + 26 * s, top + 48 * s, w - 52 * s, h - 150 * s
    c.save(); rrect(c, gx, gy, gw, gh, 66 * s); c.clip()
    if inside: inside(c)
    if mist > 0:
        r = random.Random(5)
        for k in range(14): c.new_path(); c.arc(gx + r.uniform(0, gw), gy + gh - r.uniform(0, gh * mist) + 8 * math.sin(t * 1.3 + k), r.uniform(30, 60) * s, 0, 7); c.set_source_rgba(.95, .98, 1, .35 * mist); c.fill()
    c.restore()
    dy = -door * (gh + 40 * s)                                                          # sliding glass
    c.save(); rrect(c, gx, gy, gw, gh, 66 * s); c.clip(); c.translate(0, dy)
    c.new_path(); rrect(c, gx, gy, gw, gh, 66 * s); c.set_source_rgba(.6, .85, 1, .18); c.fill()
    frost(c, gx, gy, gw, gh, frost_a)
    line(c, [(gx + 26 * s, gy + 40 * s), (gx + 26 * s, gy + gh * .55)], (1, 1, 1, .45), 9 * s)
    c.restore()
    c.new_path(); rrect(c, gx, gy, gw, gh, 66 * s); c.set_source_rgb(*mix(body, (0, 0, 0), .25)); c.set_line_width(10 * s); c.stroke()
    c.new_path(); rrect(c, x - w / 2 - 14 * s, yf - 100 * s, w + 28 * s, 100 * s, 14 * s); fill(c, mix(body, (0, 0, 0), .35))
    for k in range(5): c.rectangle(x - 90 * s + k * 40 * s, yf - 70 * s, 22 * s, 8 * s); fill(c, mix(body, (0, 0, 0), .5))      # vents
    if screen:                                                                          # side console on an arm (kept above the caption zone)
        cx0, cy0 = x + w / 2 + 6 * s, yf - h * .62
        line(c, [(x + w / 2 - 4 * s, cy0 + 40 * s), (cx0 + 20 * s, cy0 + 40 * s)], mix(body, (0, 0, 0), .4), 10 * s)
        c.new_path(); rrect(c, cx0 + 10 * s, cy0, 150 * s, 84 * s, 10 * s); fill(c, mix(body, (0, 0, 0), .45))
        c.new_path(); rrect(c, cx0 + 18 * s, cy0 + 8 * s, 134 * s, 68 * s, 6 * s); fill(c, C("0a1418"))
        font(c, 19 * s); text(c, screen[0], cx0 + 28 * s, cy0 + 36 * s, C(lit)); text(c, screen[1], cx0 + 28 * s, cy0 + 64 * s, C(lit))
        glow(c, cx0 + 85 * s, cy0 + 42 * s, 90 * s, lit, .12)
    c.new_path(); c.arc(x + w / 2 - 22 * s, yf - 50 * s, 9 * s, 0, 7); fill(c, C(lit)); glow(c, x + w / 2 - 22 * s, yf - 50 * s, 30 * s, lit, .5)
    font(c, 26 * s); text(c, label, x - tw(c, label) / 2, top + 36 * s, mix(body, (0, 0, 0), .6))
    if age > 0:
        r = random.Random(7)
        for k in range(int(30 * age)): line(c, [(x + r.uniform(-w / 2, w / 2), top + r.uniform(0, h)), (x + r.uniform(-w / 2, w / 2), top + r.uniform(0, h))], (.35, .25, .15, .25 * age), r.uniform(2, 6))
    g = cairo.RadialGradient(x, yf, 0, x, yf, w * .7); g.add_color_stop_rgba(0, 0, 0, 0, .35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.save(); c.translate(x, yf); c.scale(1, .15); c.translate(-x, -yf); c.set_source(g); c.arc(x, yf, w * .7, 0, 7); c.fill(); c.restore()
    return (gx, gy, gw, gh)


def seed_jar(c, x, y, s=1., glow_a=0., label=True):
    """glass jar (base centre x, y): lid, label MIA'S SEEDS, four kinds of seeds visible"""
    w, h = 90 * s, 120 * s
    if glow_a > 0: glow(c, x, y - h / 2, 160 * s, "c6ff4a", .45 * glow_a)
    c.new_path(); rrect(c, x - w / 2, y - h, w, h, 18 * s); c.set_source_rgba(.75, .9, .95, .55); c.fill()
    r = random.Random(2)
    for k in range(34):
        kind = k % 4; sx, sy = x + r.uniform(-w * .38, w * .38), y - r.uniform(6, h * .5) * s / s
        col = ["5a3a24", "2a2a30", "e8d070", "c83a3a"][kind]
        c.new_path(); ell(c, sx, sy, (6 if kind != 1 else 5) * s, (4 if kind != 1 else 7) * s, r.uniform(0, 3)); fill(c, C(col))
        if kind == 1: line(c, [(sx, sy - 5 * s), (sx, sy + 5 * s)], (.9, .9, .9, .7), 1.4 * s)
    c.new_path(); rrect(c, x - w / 2 - 4 * s, y - h - 16 * s, w + 8 * s, 22 * s, 6 * s); fill(c, C("c8503a"))
    for k in range(6): line(c, [(x - w / 2 + k * w / 5, y - h - 14 * s), (x - w / 2 + k * w / 5, y - h + 4 * s)], (0, 0, 0, .25), 1.5 * s)
    if label and s > .5:
        c.new_path(); rrect(c, x - w * .42, y - h * .82, w * .84, h * .3, 4 * s); fill(c, C("f4ecd8"))
        for t_, fs, yy, col in (("MIA'S SEEDS", 13, .72, "c83a3a"), ("DO NOT EAT!", 9, .6, "3a3a44")):
            font(c, fs * s); k_ = min(1, w * .76 / max(tw(c, t_), 1)); font(c, fs * s * k_); text(c, t_, x - tw(c, t_) / 2, y - h * yy, C(col))
    line(c, [(x - w * .32, y - h * .9), (x - w * .32, y - h * .2)], (1, 1, 1, .6), 4 * s)


def jar_hold(s=1., glow_a=0.):
    """hold-fn for a hand: jar hangs from the hand centre"""
    return lambda c, hp, a: seed_jar(c, hp[0], hp[1] + 40 * s, .55 * s, glow_a, label=False)


def robot(c, x, y, s=1., t=0., face=0, eye="ff3a3a", arms=0., hover=1., scan=0.):
    """Chronos security robot (original design): hovering white egg body, black visor band with one eye light, two jointed arms,
    a blue thruster ring underneath. x, y = point on the floor under it; height ~ 330 px at s 1."""
    bob = 10 * math.sin(t * 3 + x * .01) * hover; cy = y - 210 * s + bob
    g = cairo.RadialGradient(x, y, 0, x, y, 90 * s); g.add_color_stop_rgba(0, .3, .7, 1, .35); g.add_color_stop_rgba(1, .3, .7, 1, 0)
    c.save(); c.translate(x, y); c.scale(1, .2); c.translate(-x, -y); c.set_source(g); c.arc(x, y, 90 * s, 0, 7); c.fill(); c.restore()
    c.new_path(); c.move_to(x - 40 * s, cy + 100 * s); c.line_to(x - 22 * s, cy + 160 * s); c.line_to(x + 22 * s, cy + 160 * s); c.line_to(x + 40 * s, cy + 100 * s); fill(c, C("3a4050"))
    glow(c, x, cy + 165 * s, 50 * s, "7ad0ff", .6); c.new_path(); ell(c, x, cy + 160 * s, 22 * s, 7 * s); fill(c, C("aef0ff"))
    for sd in (-1, 1):                                                                    # arms (behind body for the far one)
        a = arms; sh = (x + sd * 68 * s, cy - 10 * s)
        el = (sh[0] + sd * (30 + 40 * a) * s, sh[1] + (70 - 60 * a) * s); hd = (el[0] + sd * (10 + 60 * a) * s, el[1] + (60 - 70 * a) * s)
        line(c, [sh, el, hd], C("2a2e38"), 14 * s); c.new_path(); c.arc(*el, 11 * s, 0, 7); fill(c, C("e8ecf2"))
        for k in (-1, 0, 1): line(c, [hd, (hd[0] + sd * 14 * s, hd[1] + k * 12 * s)], C("2a2e38"), 6 * s)
    g = cairo.LinearGradient(x - 80 * s, 0, x + 80 * s, 0); g.add_color_stop_rgb(0, *C("c8ccd6")); g.add_color_stop_rgb(.45, *C("f6f8fc")); g.add_color_stop_rgb(1, *C("9aa0b0"))
    c.new_path(); ell(c, x, cy, 78 * s, 110 * s); c.set_source(g); c.fill()
    c.new_path(); rrect(c, x - 64 * s, cy - 62 * s, 128 * s, 40 * s, 20 * s); fill(c, C("12141a"))
    ex = x + (face * 30 + 28 * math.sin(t * 2) * scan) * s
    c.new_path(); ell(c, ex, cy - 42 * s, 18 * s, 9 * s); fill(c, C(eye)); glow(c, ex, cy - 42 * s, 50 * s, eye, .6)
    line(c, [(x - 50 * s, cy + 20 * s), (x + 50 * s, cy + 20 * s)], (0, 0, 0, .15), 3 * s)
    font(c, 16 * s); text(c, "CHRONOS", x - tw(c, "CHRONOS") / 2, cy + 50 * s, C("c8a040"))
    line(c, [(x, cy - 110 * s), (x, cy - 140 * s)], C("2a2e38"), 4 * s); c.new_path(); c.arc(x, cy - 142 * s, 6 * s, 0, 7); fill(c, C(eye))


def flying_car(c, x, y, s=1., f=1, col="e85a4a", t=0., lights=1.):
    """hover car side view (no wheels): teardrop body, canopy, glowing thruster pods under it"""
    c.save(); c.translate(x, y); c.scale(f * s, s)
    for k in (-60, 60): c.new_path(); ell(c, k, 34, 34, 12); fill(c, C("2a2e38")); glow(c, k, 46, 34, "7ad0ff", .5 * lights); c.new_path(); ell(c, k, 44, 22, 5); fill(c, C("bff4ff"))
    c.new_path(); c.move_to(-120, 20); c.curve_to(-120, -10, -60, -24, 0, -24); c.curve_to(70, -24, 130, -4, 136, 18); c.curve_to(130, 34, -110, 38, -120, 20); fill(c, C(col))
    c.new_path(); c.move_to(-56, -22); c.curve_to(-40, -62, 40, -62, 66, -20); c.close_path(); c.set_source_rgba(.55, .8, .95, .85); c.fill()
    line(c, [(-30, -44), (10, -54)], (1, 1, 1, .6), 4); line(c, [(-110, 16), (126, 16)], (0, 0, 0, .2), 3)
    c.new_path(); ell(c, 128, 8, 8, 5); fill(c, C("fff4c0")); c.new_path(); ell(c, -116, 8, 6, 5); fill(c, C("ff4a4a"))
    c.restore()


def train(c, x, y, n=4, s=1., f=1, col="eef2f6", stripe="3ad0c8"):
    """rail-less flying train (side view), front at x, cars trailing behind"""
    c.save(); c.translate(x, y); c.scale(f * s, s)
    for k in range(n):
        x0 = -k * 330 - 320
        c.new_path(); rrect(c, x0, -70, 310, 120, 40 if k == 0 or k == n - 1 else 16); fill(c, C(col))
        if k == 0: c.new_path(); c.move_to(x0 + 220, -70); c.curve_to(x0 + 340, -70, x0 + 360, 40, x0 + 300, 50); c.line_to(x0 + 220, 50); fill(c, C(col))
        c.rectangle(x0, 4, 310, 12); fill(c, C(stripe))
        for j in range(5): c.new_path(); rrect(c, x0 + 20 + j * 56, -50, 40, 40, 8); fill(c, C("2a3a4a"))
        glow(c, x0 + 155, 66, 60, "7ad0ff", .45)
    c.restore()


def garbage_drone(c, x, y, s=1., t=0., load=1.):
    """four-rotor cargo drone with an open bin full of junk bags"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in (-1, 1):
        line(c, [(0, -60), (k * 190, -110)], C("3a3e48"), 12)
        c.new_path(); ell(c, k * 190, -116, 80, 10 + 4 * math.sin(t * 40 + k)); c.set_source_rgba(.8, .85, .9, .45); c.fill()
        c.new_path(); c.arc(k * 190, -112, 12, 0, 7); fill(c, C("2a2e38"))
    c.new_path(); c.move_to(-170, -60); c.line_to(170, -60); c.line_to(140, 60); c.line_to(-140, 60); fill(c, C("5a7a4a"))
    for k in range(5): line(c, [(-150 + k * 75, -55), (-125 + k * 62, 55)], (0, 0, 0, .15), 3)
    if load > 0:
        r = random.Random(4)
        for k in range(9): c.new_path(); c.arc(-130 + k * 32 + r.uniform(-8, 8), -64 - r.uniform(0, 26) * load, 26, 0, 7); fill(c, C(["2a2a30", "3a4a5a", "4a3a2a"][k % 3]))
    font(c, 26); text(c, "WASTE-07", -64, 20, C("e8e0a0"))
    c.restore()


def hologram(c, draw_fn, x0, y0, x1, y1, t=0., a=1.):
    """draw something as a flickering cyan hologram inside a box"""
    c.push_group(); draw_fn(c)
    c.set_operator(cairo.OPERATOR_ATOP); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgba(.4, .9, 1, .55); c.fill()
    for yy in range(int(y0), int(y1), 7): c.rectangle(x0, yy, x1 - x0, 2); c.set_source_rgba(1, 1, 1, .12); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint_with_alpha(a * (.82 + .1 * math.sin(t * 23) * (math.sin(t * 3) > .8)))


def projector(c, x, yf, on=1., t=0.):
    c.new_path(); rrect(c, x - 70, yf - 60, 140, 60, 10); fill(c, C("4a4a52")); c.new_path(); c.arc(x, yf - 62, 22, math.pi, 0); fill(c, C("2a2a30"))
    if on: c.new_path(); c.move_to(x - 16, yf - 70); c.line_to(x - 260, yf - 520); c.line_to(x + 260, yf - 520); c.line_to(x + 16, yf - 70); c.set_source_rgba(.5, .9, 1, .12 * on); c.fill(); glow(c, x, yf - 70, 60, "8af0ff", .6 * on)


def food_printer(c, x, yf, t=0., progress=0., burger_a=0.):
    """kiosk-size food printer: glass chamber, nozzle moving, a burger appearing layer by layer"""
    c.new_path(); rrect(c, x - 150, yf - 420, 300, 420, 18); fill(c, C("e8ecf2")); c.new_path(); rrect(c, x - 120, yf - 380, 240, 220, 12); fill(c, C("1a2230"))
    nx = x + 70 * math.sin(t * 9) * (progress < 1 and progress > 0); line(c, [(nx, yf - 380), (nx, yf - 290)], C("9aa0b0"), 10)
    c.new_path(); c.arc(nx, yf - 286, 7, 0, 7); fill(c, C("ff8a3a")); glow(c, nx, yf - 286, 30, "ff8a3a", .6 * (0 < progress < 1))
    burger(c, x, yf - 172, .9, progress)
    font(c, 24); text(c, "PRINT-A-MEAL", x - tw(c, "PRINT-A-MEAL") / 2, yf - 120, C("3a4a6a"))
    c.new_path(); rrect(c, x - 100, yf - 100, 200, 30, 6); fill(c, C("c8ccd6")); c.rectangle(x - 96, yf - 96, 192 * clamp(progress), 22); fill(c, C("5ad08a"))


def burger(c, x, y, s=1., p=1.):
    """burger bottom-up; p 0..1 = how much is built (printer)"""
    layers = [("d89a4a", 16, 70, 12), ("6a3a24", 14, 66, 8), ("e8c040", 6, 70, 2), ("c83a3a", 7, 64, 2), ("5ab04a", 6, 72, 2), ("d89a4a", 30, 70, 26)]
    yy = y
    for k, (col, hh, ww, rr) in enumerate(layers):
        if p < (k + .5) / len(layers): break
        c.new_path(); rrect(c, x - ww * s, yy - hh * s, 2 * ww * s, hh * s, rr * s); fill(c, C(col)); yy -= hh * s - 1


def case(c, x, yf, w, h, inside, label, sub=None):
    """museum glass case on a plinth; inside(c, cx, cy) draws the exhibit"""
    c.new_path(); rrect(c, x - w / 2 - 20, yf - 200, w + 40, 200, 8); fill(c, C("dfe3ea")); c.rectangle(x - w / 2 - 20, yf - 200, w + 40, 10); fill(c, C("c8ccd6"))
    inside(c, x, yf - 200 - h / 2)
    c.rectangle(x - w / 2, yf - 200 - h, w, h); c.set_source_rgba(.75, .9, 1, .18); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(3); c.stroke()
    line(c, [(x - w / 2 + 20, yf - 190 - h), (x - w / 2 + 60, yf - 210)], (1, 1, 1, .35), 6)
    font(c, 28); text(c, label, x - tw(c, label) / 2, yf - 120, C("2a3448"))
    if sub: font(c, 20, False); text(c, sub, x - tw(c, sub) / 2, yf - 86, C("5a6478"))


def old_phone(c, x, y, s=1., on=0., txt=None):
    c.new_path(); rrect(c, x - 40 * s, y - 80 * s, 80 * s, 160 * s, 12 * s); fill(c, C("1a1a20")); c.new_path(); rrect(c, x - 34 * s, y - 70 * s, 68 * s, 140 * s, 6 * s); fill(c, C("2a3448") if not on else C("dfe8f4"))


def spinner(c, x, y, s=1., t=0.):
    c.save(); c.translate(x, y); c.rotate(t * 6)
    for k in range(3):
        a = k * 2 * math.pi / 3; c.new_path(); c.arc(math.cos(a) * 46 * s, math.sin(a) * 46 * s, 26 * s, 0, 7); fill(c, C("3a8ad8"))
        line(c, [(0, 0), (math.cos(a) * 46 * s, math.sin(a) * 46 * s)], C("3a8ad8"), 30 * s)
    c.new_path(); c.arc(0, 0, 18 * s, 0, 7); fill(c, C("c8ccd6")); c.restore()


def cart(c, x, yf, s=1.):
    """shopping cart side view"""
    c.save(); c.translate(x, yf); c.scale(s, s)
    c.new_path(); c.move_to(-120, -200); c.line_to(130, -200); c.line_to(100, -70); c.line_to(-90, -70); c.close_path(); c.set_source_rgb(*C("9aa0aa")); c.set_line_width(6); c.stroke()
    for k in range(1, 8): line(c, [(-120 + k * 31, -200), (-90 + k * 27, -70)], C("9aa0aa"), 3)
    for k in range(1, 4): line(c, [(-120 + k * 6, -200 + k * 32), (130 - k * 7, -200 + k * 32)], C("9aa0aa"), 3)
    line(c, [(-120, -200), (-170, -240)], C("9aa0aa"), 7); line(c, [(-180, -246), (-150, -228)], C("c83a3a"), 12)
    line(c, [(-90, -70), (-100, -20)], C("9aa0aa"), 6); line(c, [(100, -70), (100, -20)], C("9aa0aa"), 6); line(c, [(-100, -40), (100, -40)], C("9aa0aa"), 5)
    for wx in (-100, 100): c.new_path(); c.arc(wx, -12, 12, 0, 7); fill(c, C("2a2a30"))
    c.restore()


def shovel(c, hand, ang=.5, s=1.):
    x, y = hand; c.save(); c.translate(x, y); c.rotate(ang)
    line(c, [(0, -60 * s), (0, 170 * s)], C("8a6a4a"), 9 * s); line(c, [(-18 * s, -66 * s), (18 * s, -66 * s)], C("2a2a30"), 9 * s)
    c.new_path(); c.move_to(-28 * s, 170 * s); c.line_to(28 * s, 170 * s); c.line_to(22 * s, 230 * s); c.line_to(0, 248 * s); c.line_to(-22 * s, 230 * s); fill(c, C("9aa0aa"))
    c.restore()


def sprout(c, x, y, g=1., s=1., t=0., kind="sun"):
    """growth g: 0 nothing → .3 two leaves → 1 full sunflower"""
    if g <= 0: return
    hh = (30 + 260 * clamp((g - .2) / .8)) * s; sw = 3 * math.sin(t * 1.4) * s
    line(c, [(x, y), (x + sw, y - hh)], C("4a9a3a"), (5 + 6 * g) * s)
    for sd in (-1, 1):
        L = (22 + 40 * g) * s; c.new_path(); ell(c, x + sd * L * .55, y - hh * .35 - 8 * s, L * .55, L * .22, sd * -.5); fill(c, C("5ab04a"))
    if g > .6 and kind == "sun":
        q = clamp((g - .6) / .4); R = 60 * s * q; cx, cy = x + sw, y - hh
        for k in range(16): a = k / 16 * 2 * math.pi; c.new_path(); ell(c, cx + math.cos(a) * R * .95, cy + math.sin(a) * R * .95, R * .42, R * .16, a); fill(c, C("f4c430"))
        c.new_path(); c.arc(cx, cy, R * .55, 0, 7); fill(c, C("6a3a1a"))


def apple(c, x, y, r=34, bite=0.):
    c.new_path(); c.arc(x - r * .3, y, r * .8, 0, 7); c.arc(x + r * .3, y, r * .8, 0, 7); fill(c, C("d83a3a"))
    line(c, [(x, y - r * .7), (x + 4, y - r * 1.1)], C("5a3a24"), 5); c.new_path(); ell(c, x + r * .3, y - r * 1.0, r * .3, r * .14, -.4); fill(c, C("5ab04a"))
    c.new_path(); ell(c, x - r * .35, y - r * .35, r * .16, r * .24, -.4); fill(c, (1, 1, 1, .35))
    if bite > 0: c.new_path(); c.arc(x + r * 1.0, y - r * .1, r * .5 * bite, 0, 7); fill(c, C("f4ecd0"))


def bracelet(c, hand, s=1., on=1., t=0.):
    x, y = hand; c.new_path(); ell(c, x, y - 18 * s, 15 * s, 7 * s); c.set_source_rgb(*C("2a2e38")); c.set_line_width(7 * s); c.stroke()
    if on: glow(c, x, y - 18 * s, 30 * s, "7affe8", .7 * on * (.7 + .3 * math.sin(t * 8)))


def lightning(c, x, y0, y1, seed=1, a=1.):
    r = random.Random(seed); pts = [(x, y0)]; yy = y0
    while yy < y1: yy += r.uniform(40, 90); pts.append((pts[-1][0] + r.uniform(-50, 50), yy))
    line(c, pts, (1, 1, 1, a), 7); line(c, pts, (.7, .85, 1, .5 * a), 18); glow(c, x, (y0 + y1) / 2, 300, "c8e0ff", .4 * a)


def console(c, x, yf, s=1., t=0., col="7ad0ff", txt=("POD 7", "ERROR")):
    """lab console desk (side view) at height for a standing adult's hands: returns the two hand points on its keyboard"""
    top = yf - 205 * s
    c.new_path(); rrect(c, x - 120 * s, top, 240 * s, 205 * s, 10 * s); fill(c, C("4a5662")); c.rectangle(x - 130 * s, top - 14 * s, 260 * s, 22 * s); fill(c, C("5a6672"))
    line(c, [(x - 60 * s, top - 14 * s), (x - 80 * s, top - 120 * s)], C("3a4450"), 10 * s)
    c.new_path(); rrect(c, x - 200 * s, top - 250 * s, 190 * s, 130 * s, 10 * s); fill(c, C("2a323c")); c.new_path(); rrect(c, x - 190 * s, top - 240 * s, 170 * s, 110 * s, 6 * s); fill(c, C("0c1c24"))
    font(c, 22 * s); text(c, txt[0], x - 178 * s, top - 200 * s, C(col)); text(c, txt[1], x - 178 * s, top - 160 * s, C("ff5a5a") if "ERR" in txt[1] or "BURN" in txt[1] else C(col))
    for k in range(6): c.rectangle(x - 110 * s + k * 36 * s, top - 10 * s, 28 * s, 8 * s); fill(c, C("9aa4b0"))
    glow(c, x + 70 * s, top - 185 * s, 120 * s, col, .15)
    return (x - 60 * s, top - 8 * s), (x + 10 * s, top - 8 * s)
