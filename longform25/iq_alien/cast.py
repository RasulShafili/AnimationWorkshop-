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
