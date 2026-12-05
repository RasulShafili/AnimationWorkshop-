"""iq_alien cast + props (reference style)."""
from rlib import *
from props import *

ELI = Ch("ELI", 360, "3a8a6a", "2a6a50", "2c3550", "f2f2f2", "messy", "3a2416", kind="boy", extra={"hoodie": 1, "glasses": 1})
NORA = Ch("NORA", 345, "c8504a", "a83a34", "2b2440", "f4f4f4", "pony", "1e1410", sleeves="long", kind="girl", extra={"skirt": "2a3050", "clip": "f0f0f0"})
GENERAL = Ch("GENERAL", 400, "4a5a3a", "3a4a2a", "3a4a2a", "1a1a1a", "short", "8a8a90", kind="man", extra={"cap": "3a4a2a", "tie": "2a2a2a"})
SOLDIER = lambda i: Ch(f"SOLDIER{i}", 380, "5a6a44", "4a5a34", "4a5a34", "2a2a2a", "short", "1a1a1a", kind="man", extra={"cap": "4a5a34"})
MOM2 = Ch("MOM", 385, "8a6ab0", "6a4a90", "2e3048", "f4f4f4", "bun", "3a2416", kind="woman", extra={"cardigan": 1})
SAM = Ch("SAM", 350, "e8b040", "c89020", "3a3a44", "c83a3a", "spiky", "1a1a1a", kind="boy", extra={"cap": "3a6ad8"})


def alien(c, x, y, h=420, t=0., p=None, skin="7a5ad0", eyes=3, armor="2a2e44", glow_col="8af0e8"):
    """original alien: tall smooth violet body, long neck, oval head with 3 eyes, armour plates, glowing chest"""
    p = p or {}; s = h; f = p.get("face", 0); sk = C(skin); dk = mix(sk, (0, 0, 0), .3)
    sway = math.sin(t * 1.5) * .02 * s
    for sd in (-1, 1):                                       # legs (digitigrade)
        line(c, [(x + sd * .06 * s, y - .42 * s), (x + sd * .09 * s, y - .22 * s), (x + sd * .05 * s, y - .1 * s), (x + sd * .08 * s, y)], dk, .04 * s)
        c.new_path(); ell(c, x + sd * .1 * s, y, .05 * s, .018 * s); fill(c, C(armor))
    c.new_path(); rrect(c, x - .11 * s, y - .74 * s, .22 * s, .36 * s, .08 * s); fill(c, C(armor))
    c.new_path(); c.arc(x, y - .6 * s, .035 * s, 0, 7); fill(c, C(glow_col)); glow(c, x, y - .6 * s, .12 * s, glow_col, .4)
    for sd in (-1, 1):
        a = p.get("la" if sd < 0 else "ra", (.2, .1))
        e = (x + sd * (.12 * s + math.sin(a[0]) * .2 * s), y - .7 * s + math.cos(a[0]) * .2 * s)
        hnd = (e[0] + sd * math.sin(a[0] + a[1]) * .18 * s, e[1] + math.cos(a[0] + a[1]) * .18 * s)
        line(c, [(x + sd * .11 * s, y - .7 * s), e, hnd], sk, .03 * s)
        for k in range(3): line(c, [hnd, (hnd[0] + sd * (k - 1) * .02 * s, hnd[1] + .04 * s)], sk, .012 * s)
    line(c, [(x, y - .74 * s), (x + sway, y - .84 * s)], sk, .045 * s)
    hx, hy = x + sway + f * .02 * s, y - .93 * s
    c.new_path(); ell(c, hx, hy, .09 * s, .12 * s); fill(c, sk)
    c.new_path(); ell(c, hx - .025 * s, hy - .03 * s, .04 * s, .05 * s); fill(c, (1, 1, 1, .12))
    ex = [(-.04, -.01), (.04, -.01), (0, -.065)][:eyes]
    expr = p.get("expr", "neutral"); bl = (t * 1.3 + x) % 4 < .1
    for dx, dy in ex:
        px, py = hx + dx * s + f * .015 * s, hy + dy * s
        c.new_path(); ell(c, px, py, .022 * s, .016 * s if not bl else .004 * s); fill(c, C("e8ffe8"))
        if not bl: c.new_path(); c.arc(px + f * .006 * s, py, .009 * s, 0, 7); fill(c, INK)
    if expr == "angry": line(c, [(hx - .07 * s, hy - .05 * s), (hx - .015 * s, hy - .03 * s)], dk, .012 * s); line(c, [(hx + .07 * s, hy - .05 * s), (hx + .015 * s, hy - .03 * s)], dk, .012 * s)
    m = p.get("mouth")
    if m: c.new_path(); ell(c, hx, hy + .06 * s, .02 * s, .01 * s if m != "open" else .02 * s); fill(c, mix(sk, (0, 0, 0), .55))
    if p.get("crown"):
        for k in range(5): c.new_path(); c.move_to(hx - .08 * s + k * .04 * s, hy - .1 * s); c.line_to(hx - .06 * s + k * .04 * s, hy - .17 * s - (k % 2) * .03 * s); c.line_to(hx - .04 * s + k * .04 * s, hy - .1 * s); fill(c, C("f0c040"))
    return (hx, hy)


def drone(c, x, y, s=1., t=0., angry=1, broken=0):
    c.save(); c.translate(x, y + math.sin(t * 5) * 6 * s); c.scale(s, s); c.rotate(.2 * math.sin(t * 3) * (1 - broken) + broken * .8)
    c.new_path(); ell(c, 0, 0, 60, 34); fill(c, C("3a3e50")); c.new_path(); ell(c, 0, -10, 40, 16); fill(c, C("4a4e64"))
    c.new_path(); c.arc(0, 4, 16, 0, 7); fill(c, C("ff4a4a") if angry else C("8af0e8")); glow(c, 0, 4, 50, "ff4a4a" if angry else "8af0e8", .4)
    for sd in (-1, 1): line(c, [(sd * 58, -2), (sd * 90, -22)], C("6a6e80"), 6); c.new_path(); ell(c, sd * 92, -26, 30, 5 + 3 * math.sin(t * 40)); fill(c, (.8, .9, 1, .5))
    c.restore()


def violin(c, hand, ang=-.4, s=1.):
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s)
    c.new_path(); ell(c, 0, 0, 22, 32); fill(c, C("a8602a")); c.new_path(); ell(c, 0, -30, 17, 22); fill(c, C("a8602a"))
    line(c, [(0, -50), (0, -110)], C("2a1a10"), 6); c.new_path(); c.arc(0, -114, 6, 0, 7); fill(c, C("2a1a10"))
    for k in (-4, 4): line(c, [(k, 20), (k, -100)], (1, 1, 1, .7), 1.2)
    c.restore()


def bow(c, hand, ang=.9, s=1.):
    c.save(); c.translate(*hand); c.rotate(ang); line(c, [(0, 0), (150 * s, 0)], C("6a4020"), 4); line(c, [(5, 6), (145 * s, 6)], (1, 1, 1, .8), 2); c.restore()


def machine(c, x, y, s=1., t=0., on=0.):
    """the microwave + bicycle + hearing-aid broadcaster"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.arc(-90, -40, 40, 0, 7); c.set_source_rgb(*C("2a2a30")); c.set_line_width(8); c.stroke()
    for k in range(8): a = k * .785 + t * 4 * on; line(c, [(-90, -40), (-90 + math.cos(a) * 38, -40 + math.sin(a) * 38)], C("8a8a90"), 2)
    c.new_path(); rrect(c, -40, -110, 150, 90, 10); fill(c, C("e8e4dc")); c.rectangle(-28, -98, 90, 64); fill(c, C("2a2a30") if not on else C("8af0e8"))
    c.new_path(); c.arc(130, -130, 18, 0, 7); fill(c, C("e8c8a0")); line(c, [(110, -100), (130, -115)], C("2a2a30"), 4)
    line(c, [(30, -110), (30, -190)], C("8a8a90"), 6); c.new_path(); c.arc(30, -196, 22, math.pi, 0); fill(c, C("b8bcc4"))
    if on: glow(c, 30, -200, 160 * on, "8af0e8", .6 * on)
    c.restore()


def beam_up(c, x0, y0, x1, y1, w0=20, w1=260, a=1., col=(.55, .95, 1.)):
    c.new_path(); c.move_to(x0 - w0, y0); c.line_to(x1 - w1, y1); c.line_to(x1 + w1, y1); c.line_to(x0 + w0, y0); c.close_path()
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *col, .7 * a); g.add_color_stop_rgba(1, *col, .05 * a); c.set_source(g); c.fill()


def tractor(c, x0, y0, x1, y1, t=0., a=1.):
    beam_up(c, x0, y0, x1, y1, 10, 70, a, (.6, 1, .6))
    for k in range(6):
        q = (t * 2 + k / 6) % 1; px, py = lerp(x0, x1, q), lerp(y0, y1, q)
        c.new_path(); c.arc(px, py, 10 + 30 * q, 0, 7); c.set_source_rgba(.7, 1, .7, .5 * a * (1 - q)); c.set_line_width(3); c.stroke()


def helicopter(c, x, y, s=1., t=0.):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); ell(c, 0, 0, 160, 60); fill(c, C("1e2226")); c.new_path(); ell(c, 50, -10, 60, 34); fill(c, C("5a7a8a"))
    line(c, [(-150, -5), (-330, -30)], C("1e2226"), 22); line(c, [(-330, -30), (-340, -80)], C("1e2226"), 10)
    line(c, [(0, -60), (0, -85)], C("1e2226"), 10); a = t * 30
    line(c, [(-260 * math.cos(a), -88), (260 * math.cos(a), -88)], (.2, .2, .2, .8), 8)
    line(c, [(-80, 60), (80, 60)], C("1e2226"), 6); c.restore()


def flashlight(c, x0, y0, x1, y1, r1=120, a=1., col=(1, .97, .8)):
    """torch cone from (x0, y0) to a lit spot at (x1, y1); works in any direction"""
    dx, dy = x1 - x0, y1 - y0; L_ = math.hypot(dx, dy) or 1; nx, ny = -dy / L_, dx / L_
    c.new_path(); c.move_to(x0 + nx * 8, y0 + ny * 8); c.line_to(x1 + nx * r1, y1 + ny * r1); c.line_to(x1 - nx * r1, y1 - ny * r1); c.line_to(x0 - nx * 8, y0 - ny * 8); c.close_path()
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *col, .55 * a); g.add_color_stop_rgba(1, *col, .12 * a); c.set_source(g); c.fill()
    g = cairo.RadialGradient(x1, y1, 0, x1, y1, r1 * 1.1); g.add_color_stop_rgba(0, *col, .35 * a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(x1, y1, r1 * 1.1, 0, 7); c.fill()
    g = cairo.RadialGradient(x0, y0, 0, x0, y0, 40); g.add_color_stop_rgba(0, 1, 1, 1, .9 * a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(x0, y0, 40, 0, 7); c.fill()


# ---------------------------------------------------------------- owner fixes 2026-12-03: detailed, readable models
def _metal(c, x0, y0, x1, y1, top, bot):
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgb(0, *C(top)); g.add_color_stop_rgb(1, *C(bot)); return g


def saucer(c, x, y, w, t=0., lights=1., tilt=0., beam=0., hull="5a6278"):
    """full flying saucer seen slightly from the side: glass dome, metal hull, chasing rim lights, engine ring below.
    Draw it AFTER the set so it stays sharp."""
    c.save(); c.translate(x, y); c.rotate(tilt); r = w / 2
    if beam > 0:
        c.new_path(); c.move_to(-r * .18, r * .12); c.line_to(-r * .55, r * 2.2); c.line_to(r * .55, r * 2.2); c.line_to(r * .18, r * .12); c.close_path()
        g = cairo.LinearGradient(0, r * .1, 0, r * 2.2); g.add_color_stop_rgba(0, .55, 1, .9, .55 * beam); g.add_color_stop_rgba(1, .55, 1, .9, 0); c.set_source(g); c.fill()
    glow(c, 0, r * .12, r * .7, "8af0e8", .25 * lights)
    c.new_path(); ell(c, 0, r * .07, r * .62, r * .13); c.set_source(_metal(c, 0, 0, 0, r * .2, "3a4052", "1a1e28")); c.fill()   # belly
    c.new_path(); ell(c, 0, r * .12, r * .26, r * .06); c.set_source_rgba(.55, 1, .9, .55 * lights + .2); c.fill()            # engine ring
    c.new_path(); ell(c, 0, r * .12, r * .16, r * .035); fill(c, C("1a1e28"))
    c.new_path(); c.move_to(-r, 0); c.curve_to(-r * .8, -r * .2, r * .8, -r * .2, r, 0); c.curve_to(r * .8, r * .1, -r * .8, r * .1, -r, 0); c.close_path()
    c.set_source(_metal(c, 0, -r * .2, 0, r * .1, "c8d0e0", hull)); c.fill_preserve(); c.set_source_rgba(0, 0, 0, .35); c.set_line_width(max(2, r * .012)); c.stroke()
    for k in range(-5, 6):                                       # panel seams
        px = k * r * .17; line(c, [(px, -r * .12 * (1 - (px / r) ** 2) - 2), (px * 1.05, r * .06 * (1 - (px / r) ** 2) + 2)], (0, 0, 0, .18), max(1.5, r * .006))
    c.new_path(); c.move_to(-r * .98, 0); c.curve_to(-r * .8, r * .08, r * .8, r * .08, r * .98, 0); c.set_source_rgba(0, 0, 0, .3); c.set_line_width(max(2, r * .02)); c.stroke()
    for k in range(16):                                          # chasing rim lights
        a = k / 16 * math.pi; lx = -math.cos(a) * r * .9; ly = r * .045 * math.sin(a) + r * .01
        on = .4 + .6 * (math.sin(t * 6 - k * .8) > .2)
        c.new_path(); c.arc(lx, ly, r * .022, 0, 7); c.set_source_rgba(.6, 1, .9, on * lights + .15); c.fill()
        glow(c, lx, ly, r * .06, "8af0e8", .25 * on * lights)
    c.new_path(); c.move_to(-r * .5, -r * .12); c.curve_to(-r * .5, -r * .5, r * .5, -r * .5, r * .5, -r * .12); c.close_path()   # dome
    g = cairo.LinearGradient(-r * .4, -r * .45, r * .3, -r * .1); g.add_color_stop_rgba(0, .7, .95, 1, .85); g.add_color_stop_rgba(1, .2, .45, .6, .9); c.set_source(g); c.fill()
    c.new_path(); ell(c, 0, -r * .2, r * .07, r * .09); fill(c, C("7a5ad0"))                       # alien pilot silhouette
    for dx in (-.025, .025): c.new_path(); c.arc(dx * r, -r * .21, r * .014, 0, 7); fill(c, C("e8ffe8"))
    c.new_path(); c.move_to(-r * .36, -r * .3); c.curve_to(-r * .3, -r * .42, -r * .12, -r * .44, -r * .02, -r * .42); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(max(2, r * .02)); c.stroke()
    c.new_path(); c.arc(0, -r * .44, r * .02, 0, 7); c.set_source_rgba(1, .3, .3, .5 + .5 * (math.sin(t * 4) > 0)); c.fill()
    c.restore()


def drone(c, x, y, s=1., t=0., angry=1, broken=0):
    """alien drone (football-sized): metal pod, big single eye, 4 rotor arms, antenna, claws"""
    c.save(); c.translate(x, y + math.sin(t * 5) * 6 * s * (1 - broken)); c.scale(s, s); c.rotate(.15 * math.sin(t * 3) * (1 - broken) + broken * .8)
    eye = "ff4a4a" if angry else "8af0e8"
    for sd in (-1, 1):                                           # back rotors (darker, behind)
        line(c, [(sd * 30, -14), (sd * 70, -40)], C("3a3e4c"), 7)
        c.new_path(); ell(c, sd * 72, -44, 26, 4 + 2 * math.sin(t * 50 + 1) * (1 - broken)); c.set_source_rgba(.6, .7, .8, .35); c.fill()
    for sd in (-1, 1):                                           # claws
        line(c, [(sd * 18, 26), (sd * 26, 46), (sd * 16, 56)], C("4a4e5c"), 5)
    c.new_path(); ell(c, 0, 0, 58, 38); c.set_source(_metal(c, 0, -38, 0, 38, "7a8296", "2a2e3a")); c.fill()
    c.new_path(); ell(c, 0, -12, 46, 20); c.set_source_rgba(1, 1, 1, .12); c.fill()
    line(c, [(-56, 4), (56, 4)], (0, 0, 0, .35), 3)                                               # seam
    for bx in (-40, -28, 28, 40): c.new_path(); c.arc(bx, 16, 3, 0, 7); fill(c, C("1a1e26"))        # bolts
    c.new_path(); c.arc(0, -2, 22, 0, 7); fill(c, C("1a1e26"))                                    # eye socket
    c.new_path(); c.arc(0, -2, 15, 0, 7); fill(c, C(eye) if not broken else C("5a3030"))
    if not broken:
        c.new_path(); c.arc(0, -2, 6, 0, 7); fill(c, C("ffe0e0")); glow(c, 0, -2, 46, eye, .45)
    c.new_path(); c.arc(-5, -7, 4, 0, 7); c.set_source_rgba(1, 1, 1, .6); c.fill()
    line(c, [(10, -36), (18, -62)], C("4a4e5c"), 4); c.new_path(); c.arc(18, -64, 5, 0, 7)
    c.set_source_rgba(1, .3, .3, (.4 + .6 * (math.sin(t * 8) > 0)) * (1 - broken) + .2); c.fill()
    for sd in (-1, 1):                                           # front rotors
        line(c, [(sd * 50, -6), (sd * 96, -26)], C("5a6070"), 8); c.new_path(); c.arc(sd * 96, -28, 7, 0, 7); fill(c, C("2a2e3a"))
        if broken: line(c, [(sd * 96 - 30, -34), (sd * 96 + 30, -22)], C("8a8e9a"), 4)
        else: c.new_path(); ell(c, sd * 96, -32, 38, 5 + 3 * math.sin(t * 40)); c.set_source_rgba(.85, .92, 1, .5); c.fill()
    if broken:
        line(c, [(-20, -30), (-6, -10), (-16, 8)], (0, 0, 0, .6), 3)
        for k in range(4):
            q = (t * 3 + k * .25) % 1; c.new_path(); c.arc(-10 + 20 * math.sin(k * 3), -40 - q * 60, 8 + q * 14, 0, 7); c.set_source_rgba(.3, .3, .32, .5 * (1 - q)); c.fill()
    c.restore()


def fbird(c, x, y, s=1., f=1, t=0., col="5a8ad0"):
    """flying bird, wings flapping"""
    c.save(); c.translate(x, y); c.scale(f * s, s); fl = math.sin(t * 14); dk = mix(C(col), (0, 0, 0), .25)
    c.new_path(); c.move_to(-6, -4); c.line_to(-30 - 6 * fl, -40 * fl - 6); c.line_to(8, -6); fill(c, dk)        # far wing
    c.new_path(); ell(c, 0, 0, 26, 12, -.08); fill(c, C(col))
    c.new_path(); c.move_to(-24, -2); c.line_to(-44, -10); c.line_to(-44, 6); fill(c, dk)                         # tail
    c.new_path(); c.arc(22, -6, 10, 0, 7); fill(c, C(col))
    c.new_path(); c.move_to(30, -9); c.line_to(42, -5); c.line_to(30, -1); fill(c, C("f0b040"))
    c.new_path(); c.arc(25, -8, 3, 0, 7); fill(c, INK)
    c.new_path(); c.move_to(-4, -2); c.line_to(-22 + 4 * fl, -46 * fl - 4); c.line_to(12, -4); fill(c, mix(C(col), (1, 1, 1), .12))  # near wing
    c.restore()


def machine(c, x, y, s=1., t=0., on=0.):
    """the microwave + bicycle + hearing-aid broadcaster. Returns world points of the two handlebar grips."""
    c.save(); c.translate(x, y); c.scale(s, s); spin = t * 5 * (.3 + on)
    line(c, [(-90, -45), (-30, -24), (-20, -20)], C("c84a3a"), 9); line(c, [(-90, -45), (-40, -112)], C("c84a3a"), 9)   # bike frame
    c.new_path(); c.arc(-90, -45, 46, 0, 7); c.set_source_rgb(*C("1e1e24")); c.set_line_width(11); c.stroke()
    c.new_path(); c.arc(-90, -45, 38, 0, 7); c.set_source_rgb(*C("b8bcc4")); c.set_line_width(3); c.stroke()
    for k in range(12): a = k * .5236 + spin; line(c, [(-90, -45), (-90 + math.cos(a) * 37, -45 + math.sin(a) * 37)], C("9a9ea8"), 1.6)
    c.new_path(); c.arc(-90, -45, 6, 0, 7); fill(c, C("5a5e68"))
    c.new_path(); c.arc(-28, -26, 15, 0, 7); fill(c, C("6a6e78"))                                  # chain ring + pedal
    for k in range(10): a = k * .628 + spin; c.new_path(); c.arc(-28 + math.cos(a) * 15, -26 + math.sin(a) * 15, 3, 0, 7); fill(c, C("6a6e78"))
    line(c, [(-90, -51), (-28, -41)], C("3a3a40"), 2.5); line(c, [(-90, -39), (-28, -11)], C("3a3a40"), 2.5)
    pa = spin * .8; px, py = -28 + math.cos(pa) * 22, -26 + math.sin(pa) * 22; line(c, [(-28, -26), (px, py)], C("4a4a52"), 4); c.rectangle(px - 8, py - 3, 16, 6); fill(c, C("2a2a30"))
    c.new_path(); rrect(c, -44, -124, 174, 104, 10); c.set_source(_metal(c, 0, -124, 0, -20, "f4f0e8", "c8c2b4")); c.fill()   # microwave
    c.new_path(); rrect(c, -34, -114, 112, 84, 6); fill(c, C("3a3e46"))
    c.new_path(); rrect(c, -28, -108, 100, 72, 5); fill(c, C("8af0e8") if on else C("20242c"))
    if on:
        glow(c, 22, -72, 70, "8af0e8", .5 * on); c.new_path(); ell(c, 22, -48, 36, 6); fill(c, (1, 1, 1, .35))
    c.new_path(); c.move_to(-24, -104); c.line_to(10, -104); c.line_to(-24, -60); c.close_path(); c.set_source_rgba(1, 1, 1, .12); c.fill()
    line(c, [(70, -104), (70, -40)], C("8a8e98"), 5)                                               # door handle
    c.rectangle(86, -114, 36, 26); fill(c, C("1a1e24")); font(c, 15); text(c, "1:00" if on else "0:00", 90, -95, C("6aff8a"))
    for i in range(3):
        for j in range(3): c.new_path(); rrect(c, 88 + i * 11, -82 + j * 11, 8, 8, 2); fill(c, C("b8b4a8"))
    c.new_path(); c.arc(104, -36, 9, 0, 7); fill(c, C("8a8e98"))
    for k in range(5): line(c, [(-30 + k * 12, -128), (-24 + k * 12, -128)], C("8a8e98"), 3)       # vents
    line(c, [(40, -124), (40, -196)], C("8a8e98"), 6)                                              # mast
    for k, col in enumerate(("c83a3a", "3a8ad0", "e8c040")):                                         # wires
        c.new_path(); c.move_to(110, -124); c.curve_to(130 + k * 6, -170, 70 + k * 4, -190, 52, -206 + k * 3); c.set_source_rgb(*C(col)); c.set_line_width(3); c.stroke()
    c.new_path(); c.move_to(10, -214); c.curve_to(10, -244, 70, -248, 72, -220); c.curve_to(74, -198, 50, -200, 46, -192); c.curve_to(30, -186, 10, -196, 10, -214); c.close_path()
    fill(c, C("e8c8a0")); c.new_path(); c.arc(38, -218, 8, 0, 7); fill(c, C("b89a78"))               # grandma's hearing aid
    c.new_path(); c.arc(40, -226, 46, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*C("b8bcc4")); c.set_line_width(5); c.stroke()
    c.new_path(); c.arc(56, -244, 5, 0, 7); c.set_source_rgba(1, .3, .3, .3 + .7 * (math.sin(t * 7) > 0)); c.fill()
    if on:
        glow(c, 40, -220, 170 * on, "8af0e8", .55 * on)
        for k in range(3):
            q = (t * .9 + k / 3) % 1; c.new_path(); c.arc(40, -220, 50 + q * 160, math.pi * 1.15, math.pi * 1.85); c.set_source_rgba(.6, 1, .95, .7 * on * (1 - q)); c.set_line_width(5); c.stroke()
    line(c, [(124, -118), (150, -156)], C("c84a3a"), 8); line(c, [(136, -160), (178, -152)], C("8a8e98"), 7)   # handlebar
    c.new_path(); rrect(c, 160, -160, 28, 14, 6); fill(c, C("1e1e24")); c.new_path(); rrect(c, 124, -166, 22, 14, 6); fill(c, C("1e1e24"))
    c.restore()
    return (x + 174 * s, y - 153 * s), (x + 135 * s, y - 159 * s)


def vacuum(c, cx, floor, grip, nozzle, t=0., on=1.):
    """canister vacuum on the floor, hose up to the wand held at grip, wand ends in a nozzle"""
    c.new_path(); rrect(c, cx - 80, floor - 90, 160, 80, 34); c.set_source(_metal(c, 0, floor - 90, 0, floor, "e8504a", "a8302a")); c.fill()
    c.new_path(); ell(c, cx - 10, floor - 64, 50, 18); fill(c, (1, 1, 1, .2))
    for wx in (cx - 50, cx + 50): c.new_path(); c.arc(wx, floor - 12, 14, 0, 7); fill(c, C("2a2a30"))
    c.new_path(); c.arc(cx + 40, floor - 60, 14, 0, 7); fill(c, C("3a3a40"))
    c.new_path(); c.move_to(cx + 78, floor - 50)
    c.curve_to(cx + 200, floor - 40, grip[0] - 120, grip[1] + 160, grip[0] - 10, grip[1] + 10)
    c.set_source_rgb(*C("3a3e48")); c.set_line_width(16); c.stroke()
    c.new_path(); c.move_to(cx + 78, floor - 50); c.curve_to(cx + 200, floor - 40, grip[0] - 120, grip[1] + 160, grip[0] - 10, grip[1] + 10)
    c.set_dash([4, 8]); c.set_source_rgba(1, 1, 1, .2); c.set_line_width(14); c.stroke(); c.set_dash([])
    line(c, [grip, nozzle], C("b8bcc4"), 12)
    a = math.atan2(nozzle[1] - grip[1], nozzle[0] - grip[0])
    c.save(); c.translate(*nozzle); c.rotate(a); c.new_path(); c.move_to(-6, -9); c.line_to(40, -26); c.line_to(40, 26); c.line_to(-6, 9); c.close_path(); fill(c, C("3a3a40")); c.restore()
    c.new_path(); rrect(c, grip[0] - 14, grip[1] - 10, 28, 20, 6); fill(c, C("2a2a30"))
    if on:
        for k in range(10):                                          # suction streaks
            q = (t * 2.2 + k * .1) % 1; d = 260 * (1 - q); off = (k % 5 - 2) * 34 * (1 - q)
            sx = nozzle[0] + math.cos(a) * (40 + d) - math.sin(a) * off; sy = nozzle[1] + math.sin(a) * (40 + d) + math.cos(a) * off
            line(c, [(sx, sy), (sx - math.cos(a) * 30, sy - math.sin(a) * 30)], (1, 1, 1, .45 * q), 3)


def beam_gun(c, hand, ang=0., s=1., t=0., on=1.):
    """tractor beam: car-engine block with cooling fins + copper coils + a red fridge magnet on the muzzle. Returns muzzle point."""
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s)
    c.new_path(); rrect(c, -10, 0, 22, 46, 6); fill(c, C("2a2a30"))                                 # grip
    c.new_path(); rrect(c, -40, -34, 120, 40, 8); c.set_source(_metal(c, 0, -34, 0, 6, "9aa0ac", "4a4e58")); c.fill()   # engine block
    for k in range(7): line(c, [(-32 + k * 14, -40), (-32 + k * 14, -34)], C("5a5e68"), 5)
    for k in range(5): c.new_path(); ell(c, 86 + k * 9, -14, 5, 20); c.set_source_rgb(*C("c87a3a")); c.set_line_width(4); c.stroke()  # coils
    c.new_path(); c.arc(140, -14, 26, -math.pi / 2, math.pi / 2); c.set_source_rgb(*C("d83a3a")); c.set_line_width(16); c.stroke()  # magnet
    for yy in (-40, 12): c.rectangle(124, yy, 18, 16); fill(c, C("e8e8ec"))
    c.new_path(); c.arc(20, -14, 9, 0, 7); fill(c, C("6aff8a") if on else C("3a5a3a"))
    if on: glow(c, 20, -14, 30, "6aff8a", .5 * on); glow(c, 150, -14, 60, "8aff8a", .5 * on)
    c.restore()
    return (hand[0] + (155 * math.cos(ang) + 14 * math.sin(ang)) * s, hand[1] + (155 * math.sin(ang) - 14 * math.cos(ang)) * s)


def torch(c, hand, ang=0., s=1.):
    """hand-held flashlight, lens pointing along ang"""
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s)
    c.new_path(); rrect(c, -30, -9, 50, 18, 6); c.set_source(_metal(c, 0, -9, 0, 9, "5a5e68", "2a2c32")); c.fill()
    c.new_path(); c.move_to(18, -11); c.line_to(44, -17); c.line_to(44, 17); c.line_to(18, 11); c.close_path(); c.set_source(_metal(c, 0, -17, 0, 17, "8a8e98", "3a3c44")); c.fill()
    c.new_path(); ell(c, 45, 0, 5, 16); fill(c, C("fff8d0"))
    c.restore()


def alien_board(c, x, y, t=0., opn=1., music=0.):
    """the captured drone opened on a workbench: shell halves, a circuit board whose traces are a music staff,
    note-shaped chips lighting up in a melody, a pulsing crystal, and a hologram of the commands above it"""
    c.new_path(); rrect(c, x - 330, y, 660, 26, 6); fill(c, C("8a6a4a"))                         # bench top
    c.rectangle(x - 310, y + 26, 22, 205); fill(c, C("5a4430")); c.rectangle(x + 288, y + 26, 22, 205); fill(c, C("5a4430"))
    c.save(); c.translate(x - 200, y - 6); c.rotate(-.5 * opn)                                    # lid, propped open
    c.new_path(); c.arc(0, 0, 70, math.pi, 0); c.close_path(); c.set_source(_metal(c, 0, -70, 0, 0, "7a8296", "2a2e3a")); c.fill()
    c.new_path(); c.arc(0, -30, 18, 0, 7); fill(c, C("5a3030")); c.restore()
    c.new_path(); c.move_to(x - 120, y - 70); c.curve_to(x - 120, y + 2, x + 120, y + 2, x + 120, y - 70); c.close_path()   # lower shell
    c.set_source(_metal(c, 0, y - 70, 0, y, "6a7286", "2a2e3a")); c.fill()
    c.new_path(); ell(c, x, y - 70, 120, 26); fill(c, C("12202a"))
    c.save(); c.new_path(); ell(c, x, y - 70, 112, 22); c.clip()
    for k in range(5): line(c, [(x - 110, y - 82 + k * 6), (x + 110, y - 82 + k * 6)], (.4, 1, .9, .35 + .3 * opn), 1.5)
    for k in range(8):
        lit = music > 0 and int(t * 4) % 8 == k
        nx, ny = x - 90 + k * 25, y - 80 + ((k * 3) % 5) * 5
        c.new_path(); ell(c, nx, ny, 6, 4.5); fill(c, C("ffd24a") if lit else C("3a8a80")); line(c, [(nx + 5, ny), (nx + 5, ny - 14)], C("3a8a80"), 1.5)
        if lit: glow(c, nx, ny, 30, "ffd24a", .8)
    c.restore()
    pul = .5 + .5 * math.sin(t * 6)
    c.new_path(); c.move_to(x, y - 112); c.line_to(x + 14, y - 88); c.line_to(x, y - 70); c.line_to(x - 14, y - 88); c.close_path(); fill(c, C("b89af0"))
    glow(c, x, y - 90, 60 + 30 * pul, "b89af0", .5 * opn)
    if music > 0:                                                                                 # hologram of commands
        a = music; hx, hy, hw, hh = x - 230, y - 470, 460, 300
        c.new_path(); c.move_to(x - 40, y - 110); c.line_to(hx, hy + hh); c.line_to(hx + hw, hy + hh); c.line_to(x + 40, y - 110); c.close_path(); c.set_source_rgba(.5, 1, .9, .1 * a); c.fill()
        c.new_path(); rrect(c, hx, hy, hw, hh, 14); c.set_source_rgba(.1, .4, .45, .45 * a); c.fill_preserve(); c.set_source_rgba(.5, 1, .9, .8 * a); c.set_line_width(3); c.stroke()
        for row, lab in enumerate(("FLY", "SCAN", "ATTACK")):
            yy = hy + 70 + row * 85
            for k in range(5): line(c, [(hx + 20, yy - 24 + k * 10), (hx + 300, yy - 24 + k * 10)], (.5, 1, .9, .45 * a), 1.5)
            for k in range(4 + row):
                nx = hx + 40 + k * 50; ny = yy - 14 + ((k * 7 + row * 3) % 5) * 7; lit = int(t * 5) % (4 + row) == k
                c.new_path(); ell(c, nx, ny, 9, 7, -.3); c.set_source_rgba(1, .85, .3, a) if lit else c.set_source_rgba(.6, 1, .95, .9 * a); c.fill()
                line(c, [(nx + 8, ny), (nx + 8, ny - 26)], (.6, 1, .95, .9 * a), 2)
            font(c, 26); text(c, "= " + lab, hx + 320, yy + 6, (1, .55, .55) if lab == "ATTACK" else (.8, 1, .95))


GENERAL_NOCAP = Ch("GENERAL", 400, "4a5a3a", "3a4a2a", "3a4a2a", "1a1a1a", "short", "8a8a90", kind="man", extra={"tie": "2a2a2a"})


def karaoke(c, x, y, t=0., on=1.):
    """karaoke machine on the floor (x = centre, y = floor): two pulsing speakers, lyrics screen, VU bars, a captured
    drone eye plugged in as the alien 'ear'. Returns the mic socket point."""
    bt = .5 + .5 * math.sin(t * 9) * on
    c.new_path(); rrect(c, x - 170, y - 230, 340, 230, 18); c.set_source(_metal(c, 0, y - 230, 0, y, "e04a9a", "9a2a6a")); c.fill()
    c.new_path(); rrect(c, x - 160, y - 222, 320, 6, 3); fill(c, (1, 1, 1, .25))
    for sx in (x - 100, x + 100):
        c.new_path(); c.arc(sx, y - 90, 56, 0, 7); fill(c, C("2a2a30")); c.new_path(); c.arc(sx, y - 90, 44 + 5 * bt, 0, 7); fill(c, C("3a3a42"))
        c.new_path(); c.arc(sx, y - 90, 16 + 3 * bt, 0, 7); fill(c, C("5a5a62"))
    c.new_path(); rrect(c, x - 60, y - 210, 120, 70, 6); fill(c, C("12161e"))
    font(c, 16); text(c, "HELLO," if on else "", x - 48, y - 182, C("8af0e8")); text(c, "EARTH." if on else "", x - 48, y - 160, C("8af0e8"))
    for k in range(7):
        hh = 8 + 26 * abs(math.sin(t * 7 + k * 1.3)) * on
        for j in range(int(hh / 6)): c.rectangle(x - 38 + k * 11, y - 30 - j * 6, 8, 4); fill(c, C("6aff8a") if j < 3 else C("ffd24a") if j < 5 else C("ff4a4a"))
    for k in range(6): c.new_path(); c.arc(x - 150 + k * 60 + (30 if k > 2 else 0), y - 14, 6, 0, 7); fill(c, C(["ffd24a", "8af0e8"][k % 2]))
    c.new_path(); c.arc(x + 160, y - 150, 30, 0, 7); c.set_source(_metal(c, 0, y - 180, 0, y - 120, "7a8296", "2a2e3a")); c.fill()   # drone eye "ear"
    c.new_path(); c.arc(x + 160, y - 150, 14, 0, 7); fill(c, C("8af0e8")); glow(c, x + 160, y - 150, 40, "8af0e8", .5 * on)
    line(c, [(x + 140, y - 130), (x + 120, y - 110)], C("3a3a40"), 4)
    return (x - 150, y - 200)


def mic(c, hand, ang=-.4, s=1.):
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s)
    c.new_path(); rrect(c, -6, -40, 12, 52, 5); fill(c, C("2a2a30")); c.new_path(); c.arc(0, -48, 15, 0, 7); fill(c, C("b8bcc4"))
    for k in range(3): line(c, [(-12, -54 + k * 6), (12, -54 + k * 6)], C("8a8e98"), 1.5)
    c.restore()
