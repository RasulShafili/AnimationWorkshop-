"""timecoin c10–c11: noon — the master gate, Milo ages, the flow reverses, Hale grows old → after: the world changes → the ∞ baby."""
from sh_c import *
from sh_c import _bike, _gchair

RY = 1090


def gate_hold(F_, ch, power, p=None, x=1310, h=None):
    """character standing left of the master gate with both hands on its plates (gate at 1500, plates at y ≈ RY − 390)"""
    q = dict(face=1, expr="determined", la_to=(1418, RY - 282), ra_to=(1440, RY - 278)); q.update(p or {})
    return F_.ch(ch, x, RY, q, h)


def gold_up(F_, x, a=1.):
    """gold light rising up out of the roof through the gate"""
    c = F_.c; r = random.Random(3)
    for j in range(50):
        u = (F_.t * .8 + j / 50) % 1; px = x + r.uniform(-90, 90) * (1 - u); py = RY + 40 - u * 700
        c.new_path(); c.arc(px, py, 4 + 6 * (1 - u), 0, 7); c.set_source_rgba(1, .86, .45, .9 * a * (1 - u)); c.fill()
    glow(c, x, RY - 260, 260, GOLD, .5 * a)


# ================================================================ c10 noon
@S("c10_n1")
def e01_noon(F):
    """the clock hits 12:00, a gold flash"""
    c = F.dark((.5, .7, .9)); c.new_path(); c.arc(960, 540, 380, 0, 7); fill(c, C("f4f0e4")); c.new_path(); c.arc(960, 540, 380, 0, 7); c.set_source_rgb(*C("c8a24a")); c.set_line_width(30); c.stroke()
    for k in range(12): a = k / 12 * 6.283; line(c, [(960 + math.sin(a) * 320, 540 - math.cos(a) * 320), (960 + math.sin(a) * 350, 540 - math.cos(a) * 350)], C("2a2a30"), 12)
    line(c, [(960, 540), (960, 240)], C("2a2a30"), 14); line(c, [(960, 540), (960, 340)], C("2a2a30"), 22)
    gold_tint(c, pulse(F.u, .3, .5) * 2); stamp(c, "12:00", 1, GOLD)


@S("c10_n1", "Tokyo")
def e02_world(F):
    """triple split: a shop in Tokyo, a bus in Cairo, a school in Brazil — hands reaching for the gates"""
    c = F.dark((.05, .05, .08)); cols = [("e8a8c8", "TOKYO"), ("e8c890", "CAIRO"), ("8ad8a0", "BRAZIL")]
    for k, (bg, nm) in enumerate(cols):
        x0 = k * W / 3; c.save(); c.rectangle(x0 + 4, 0, W / 3 - 8, H); c.clip(); c.set_source_rgb(*C(bg)); c.paint()
        sk = mix(C(bg), (0, 0, 0), .18); r_ = random.Random(k)
        for j in range(7): bw = r_.uniform(60, 110); bh = r_.uniform(200, 460); c.rectangle(x0 + j * 95, 860 - bh, bw, bh); c.set_source_rgb(*sk); c.fill()   # skyline
        if k == 0: line(c, [(x0 + 470, 860), (x0 + 520, 300), (x0 + 570, 860)], C("d83a2a"), 14); line(c, [(x0 + 490, 600), (x0 + 550, 600)], C("d83a2a"), 10)   # red lattice tower
        if k == 1: c.new_path(); c.move_to(x0 + 330, 860); c.line_to(x0 + 480, 560); c.line_to(x0 + 630, 860); c.close_path(); c.set_source_rgb(*C("c8a060")); c.fill()   # pyramid
        if k == 2: line(c, [(x0 + 520, 860), (x0 + 530, 520)], C("6a4a2a"), 14); [line(c, [(x0 + 530, 520), (x0 + 530 + 110 * math.cos(a_), 520 + 60 * math.sin(a_) + 40)], C("2a8a4a"), 18) for a_ in (3.4, 4.1, 5.3, 6.0)]   # palm
        c.rectangle(x0, 860, W / 3, 220); c.set_source_rgb(*mix(C(bg), (0, 0, 0), .3)); c.fill()
        tap_gate(c, x0 + W / 6 + 90, 980, .9, F.t, lit=ramp(F.u, k * .5 + .4, k * .5 + .8))
        t0 = tw_("c10_n1", ["Tokyo", "Cairo", "Brazil"][k]) - (F.t - F.u)
        draw_char(c, extra(600 + k), x0 + W / 6 - 80, 980, 330, dict(face=1, expr="neutral", la_to=(x0 + W / 6 + 70, 980 - 300 * .9 + 30 * (1 - ramp(F.u, t0, t0 + .6)))), F.t)
        tag(c, x0 + W / 6, 120, nm, GOLD, 1, 32); c.restore()


@S("c10_n1", "Eight")
def e03_hands(F):
    """sea of raised hands, every wrist glowing gold"""
    c = F.set("plaza", (1200, 760, 1.0))
    for k, y in enumerate((980, 1060, 1140)):
        crowd_row(F, list(range(100 + k * 60, 2350, 120)), y, seed=80 + k, faces=[0], expr="neutral", cheer=1., h=300 + 20 * k)
    for gx in (520, 1200, 1880): tap_gate(F.c, gx, 1190, 1.1, F.t, lit=1.)


@S("c10_n2")
def e04_slam(F):
    """Milo slams both hands on the master gate — shock ring of gold"""
    c = F.set("tower_roof", (1380, 760, 1.6))
    t0 = .4; q = ramp(F.u, 0, t0)
    master_gate(c, 1500, 1060, 1., F.t, ramp(F.u, t0, t0 + .3))
    gate_hold(F, MILO_SUIT, 1., dict(la_to=(lerp(1330, 1418, q), lerp(RY - 330, RY - 282, q)), ra_to=(lerp(1350, 1440, q), lerp(RY - 330, RY - 278, q))))
    k = ramp(F.u, t0, t0 + .8); c.new_path(); c.arc(1430, RY - 280, 40 + 600 * k, 0, 7); c.set_source_rgba(1, .85, .4, .8 * (1 - k)); c.set_line_width(14); c.stroke()


@S("c10_n2", "June")
def e05_enter(F):
    """vault: June smashes ENTER"""
    c = F.set("vault", (1900, 800, 1.6))
    table_between(F, 1830, 2160, YF, col="5a5e66")                                                   # steel desk by the wall port
    c.new_path(); rrect(c, 2180, 900, 70, 90, 8); fill(c, C("d8d8dc")); c.new_path(); rrect(c, 2200, 925, 30, 40, 4); fill(c, C("2a2a2e"))   # wall port
    ty = table_top_y(YF); c.new_path(); c.move_to(2080, ty - 6); c.curve_to(2150, ty + 20, 2210, ty - 10, 2215, 990); c.set_source_rgb(*C("1a1a1e")); c.set_line_width(9); c.stroke()  # cable
    laptop(F.c, 1990, ty, 1.1, F.t * 3)
    F.ch(JUNE, 1760, YF, dict(face=1, expr="determined", la_to=(1945, ty - 4), ra_to=(1980, ty - 6 - 50 * (1 - ramp(F.u, .2, .4)))))
    c = F.screen(); big_word(c, 760, 300, "ENTER", "7affb0", pop(F, "c10_n2", "enter"), size=90)


@S("c10_n2", "shakes")
def e06_shake(F):
    """the whole tower shakes — wide on the glass tower, camera shaking"""
    sx = math.sin(F.t * 60) * 12 * (1 - F.p * .5)
    c = F.set("limo_street", (1200 + sx, 560 + sx * .5, .82))
    c.save(); c.translate(1200, 1090); c.rotate(.006 * math.sin(F.t * 40)); c.translate(-1200, -1090); glass_tower(c, F.t, top=20); c.restore()
    c.new_path(); c.arc(1200, -100, 160 + 40 * math.sin(F.t * 9), 0, 7); c.set_source_rgba(1, .85, .4, .35); c.fill(); glow(c, 1200, 0, 420, GOLD, .5)   # gold storm over the roof
    for k in range(6): debris(c, 1100 + k * 40, 200 + k * 120, F.t, F.t - F.u + .1 * k, n=6, seed=k)


@S("c10_n3")
def e07_light_rises(F):
    """gold light rises through the roof into the gate and up Milo's arms"""
    c = F.set("tower_roof", (1380, 760, 1.5))
    master_gate(c, 1500, 1060, 1., F.t, 1.); gold_up(F, 1500)
    gate_hold(F, MILO_SUIT, 1., dict(expr="worried"))
    for side in ("la", "ra"): transfer(F.c, (1430, RY - 280), (1330, RY - 230), 1., F.t + (side == "ra") * .4, n=10, w=.6)


@S("c10_n3", "burns")
def e08_ring_spins(F):
    """insert: his ring spins, years dropping 50 → 40 → 30"""
    ks = [lt(F, "c10_n3", w_) for w_ in ("Fifty", "Forty", "Thirty")]
    v = float(np.interp(F.u, [0, ks[0], ks[1], ks[2], F.D], [57, 50, 40, 30, 28])); wrist_insert(F, v, sleeve="2a2e3a", drain=1., label="LEFT WRIST")


@S("c10_n3", "hair")
def e09_ages(F):
    """Milo ages at the gate: hair grey, back bent — an old man, holding on"""
    c = F.set("tower_roof", (1380, 740, 1.7))
    master_gate(c, 1500, 1060, 1., F.t, 1.); gold_up(F, 1500, .8)
    q = ramp(F.u, .1, F.D - .5)
    hold = dict(face=1, la_to=(1418, RY - 282), ra_to=(1440, RY - 278))
    morph(F, MILO_SUIT, MILO_OLD, 1310, RY, q, p=dict(hold, expr="worried"), pb=dict(hold, expr="angry", lean=.28))
    c = F.screen(); ring_readout(c, 600, 230, f"{int(lerp(30, 6, q))} Y LEFT", 1, .9, col="ff7a7a")


@S("c10_june3")
def e10_june_shouts(F):
    """June at the laptop, the diagram on screen flipping, she yells into a radio"""
    c = F.set("vault", (1880, 790, 1.6), (1870, 770, 1.85))
    table_between(F, 1830, 2160, YF, col="5a5e66")                                                   # steel desk by the wall port
    c.new_path(); rrect(c, 2180, 900, 70, 90, 8); fill(c, C("d8d8dc")); c.new_path(); rrect(c, 2200, 925, 30, 40, 4); fill(c, C("2a2a2e"))   # wall port
    ty = table_top_y(YF); c.new_path(); c.move_to(2080, ty - 6); c.curve_to(2150, ty + 20, 2210, ty - 10, 2215, 990); c.set_source_rgb(*C("1a1a1e")); c.set_line_width(9); c.stroke()  # cable
    laptop(F.c, 1990, ty, 1.1, F.t * 5)
    F.ch(JUNE, 1760, YF, dict(face=1, expr="determined", mouth="o", la_to=(1945, ty - 4), ra_to=(1980, ty - 6)))


@S("c10_june3", "turning", 2)
def e11_old_milo(F):
    """close: old Milo grits his teeth, gold light running up his arms"""
    c = F.set("tower_roof", cuq(1330, 2.0, 372, RY))
    gold_up(F, 1500, .8)
    gate_hold(F, MILO_OLD, 1., dict(expr="angry", lean=.28))


@S("c10_n4")
def e12_reverse(F):
    """the flow reverses: gold now pours OUT of the gate, outward in every direction"""
    c = F.set("tower_roof", (1300, 700, 1.15))
    master_gate(c, 1500, 1060, 1., F.t, 1.)
    gate_hold(F, MILO_OLD, 1., dict(expr="angry", lean=.15))
    for k in range(10):
        a = k / 10 * 6.283; transfer(F.c, (1500, RY - 280), (1500 + math.cos(a) * 1300, RY - 280 + math.sin(a) * 700), ramp(F.u, .1, 1.), F.t + k * .2, n=10, w=.7, col="ffe08a")


@S("c10_n4", "hourglass")
def e13_crack(F):
    """vault: the hourglass cracks — then bursts"""
    c = F.set("vault", (1100, 680, 1.0))
    hourglass(c, 1250, 640, 620, 700, F.t, .75 * (1 - ramp(F.u, .8, 1.6)), 2., ramp(F.u, 0, .8), ramp(F.u, .7, 1.4))
    F.ch(JUNE, 640, YF, dict(face=1, expr="shock", la=(2.4, .6), ra=(2.4, .6)))
    F.ch(AMIR_DELIV, 470, YF, dict(face=1, expr="shock"))


@S("c10_n4", "across")
def e14_city_gold(F):
    """the city from above: gold streams fan out of the tower into every street"""
    c = F.set("city_lit", (1200, 640, 1.0))
    c.new_path(); c.move_to(1120, 1080); c.line_to(1150, 240); c.line_to(1250, 240); c.line_to(1280, 1080); c.close_path(); fill(c, C("c8a24a"))
    for k in range(11): transfer(c, (1200, 260), (60 + k * 230, 1000 - (k % 3) * 100), ramp(F.u, k * .08, k * .08 + .8), F.t + k * .3, n=14, w=.6)


@S("c10_n5")
def e15_carboy_back(F):
    """the classroom: the grey-haired boy shrinks back into a 13-year-old"""
    c = F.set("classroom", (1300, 780, 1.8))
    desk_front(F.c, 1300, YF, 230, .42 * 360, "c8a46a")
    morph(F, CARBOY_OLD, CARBOY, 1300, YF, ramp(F.u, .1, 1.8), p=dict(face=0, expr="tired"), pb=dict(face=0, expr="happy", la=(2.6, .3), ra=(2.6, .3)))


@S("c10_n5", "Amir's")
def e16_amir_back(F):
    """Amir touches his lip: the shadow is gone"""
    c = F.set("vault", cuq(600, 2.4, 345))
    morph(F, AMIR15, AMIR, 600, YF, ramp(F.u, .1, 1.2), p=dict(face=0, expr="raised", ra_to=(620, 870)), pb=dict(face=0, expr="happy", ra_to=(620, 870)), fx=True)


@S("c10_n5", "Grandparents")
def e17_grandparents(F):
    """old couple on a bench in the street: gold lands on their wrists, they straighten up and laugh"""
    c = F.set("dust_street", (1200, 830, 1.45))
    by = YF - .2 * 330; c.new_path(); rrect(c, 900, by - 120, 600, 22, 6); fill(c, C("7a4a2a"))                          # backrest
    c.new_path(); rrect(c, 900, by, 600, 24, 6); fill(c, C("8a5a3a")); c.rectangle(920, by + 24, 20, YF - by - 24); fill(c, C("4a3a2a")); c.rectangle(1460, by + 24, 20, YF - by - 24); fill(c, C("4a3a2a"))
    for k, x in enumerate((1060, 1340)):
        ch = old_x(220 + k, 330); r = sit_side(F, ch, x, YF, 1 if k == 0 else -1, h=330, chair=False, p=dict(expr="happy" if F.u > 1.2 else "sad", age=1 - .6 * ramp(F.u, .6, 1.6)))
        wx, wy = wrist_pt(r); transfer(F.c, (wx + (-700 if k == 0 else 700), wy - 60), (wx, wy), ramp(F.u, 0, .8), F.t, n=10, w=.5)


@S("c10_n5", "middle")
def e18_hale_ages(F):
    """the roof: Hale ages fast — 25 → 50 → 70 → 90"""
    c = F.set("tower_roof", (1750, 740, 1.7))
    q = ramp(F.u, .2, F.D - .3)
    morph(F, HALE, HALE_OLD, 1800, RY, q, p=dict(face=-1, expr="shock", la=(1.4, 1.3), ra=(1.4, 1.3)), pb=dict(face=-1, expr="shock", lean=.2, la=(1.4, 1.3)))
    c = F.screen(); ring_readout(c, 1350, 230, f"LOOKS {int(lerp(25, 90, q))}", 1, .9, col="ff7a7a")


@S("c10_hale5")
def e19_hale_kneels(F):
    """old Hale on his knees, clutching at gold sparks that slip through his fingers"""
    c = F.set("tower_roof", (1750, RY - 230, 1.75), (1740, RY - 240, 2.0))
    F.ch(HALE_OLD, 1750, RY, dict(face=-1, kneel=1, expr="sad", la=(1.8, .6), ra=(1.6, .8)))
    r = random.Random(int(F.t * 10))
    for j in range(12):
        u = (F.t * .6 + j / 12) % 1; F.c.new_path(); F.c.arc(1640 + r.uniform(-40, 40), 840 - u * 400, 6, 0, 7); F.c.set_source_rgba(1, .86, .45, 1 - u); F.c.fill()


# ================================================================ c11 after
@S("c11_n1")
def f01_lying(F):
    """the roof after: Milo (23 again) lying on his back, breathing, the sky calm"""
    c = F.set("tower_roof", (1300, 860, 1.5), (1330, 870, 1.65))
    master_gate(c, 1950, 1060, 1., F.t, 0.)                                                    # the gate, dark now
    for vx in (700, 880): c.new_path(); rrect(c, vx - 60, RY - 110, 120, 110, 8); fill(c, C("6a6c74")); [line(c, [(vx - 44, RY - 90 + j * 22), (vx + 44, RY - 90 + j * 22)], C("3a3c44"), 5) for j in range(4)]   # vents
    for j in range(14): u = (F.t * .2 + j / 14) % 1; c.new_path(); c.arc(1000 + j * 70, RY - 60 - u * 500, 5, 0, 7); c.set_source_rgba(1, .86, .45, (1 - u) * .7); c.fill()   # last sparks drifting up
    lying_head_right(F, MILO_SUIT, 1450, RY - 10, dict(expr="tired", blink=0), 405)


@S("c11_n1", "hands")
def f02_hands(F):
    """POV: his hands above his face — young again, the ring steady"""
    c = F.dark(C("8ab4e0")); _clouds_simple(c, F.t)
    big_hand(c, 600, 540, 1.7)                                                      # his LEFT hand (screen-left), thumb inward
    c.save(); c.translate(1320, 540); c.scale(-1, 1); big_hand(c, 0, 0, 1.7); c.restore()   # right hand, mirrored
    wy = 540 + 200 * 1.7; c.new_path(); ell(c, 600, wy, 205, 42); c.set_source_rgb(*C(GOLD)); c.set_line_width(22); c.stroke()   # the ring on the left wrist
    glow(c, 600, wy, 260, GOLD, .55)


def _clouds_simple(c, t):
    for k, (x, y, s) in enumerate(((300, 200, 1.), (1100, 140, 1.3), (1700, 260, .9))):
        for dx, dy, r in ((0, 0, 60), (60, -20, 70), (120, 0, 55)): c.new_path(); c.arc(x + dx * s + t * 6, y + dy * s, r * s, 0, 7); fill(c, (1, 1, 1), .9)


@S("c11_n1", "ring")
def f03_ring57(F):
    """insert: 57 Y — ten years less than before"""
    wrist_insert(F, 57.0, sleeve="2a2e3a", label="10 YEARS LESS")


@S("c11_n1", "Grandma")
def f04_rose_watch(F):
    """Rose (60) watching the news in her flat, hand on her heart"""
    c = F.set("grandma_flat", (1500, 760, 1.6))
    rose_chair(F, dict(ra_to=(1580, 830), expr="happy"), ch=ROSE_YOUNG)


@S("c11_n2")
def f05_bus_share(F):
    """bus stop: a kid taps an old woman's wrist, sharing a minute"""
    c = F.set("limo_street", (1450, 800, 1.4), (1470, 800, 1.6))
    c.new_path(); rrect(c, 1640, 560, 520, 24, 6); fill(c, C("3a6a9a")); c.rectangle(1660, 584, 14, YF - 584); fill(c, C("6a6c74")); c.rectangle(2130, 584, 14, YF - 584); fill(c, C("6a6c74"))   # shelter
    c.rectangle(1680, 600, 440, 380); fill(c, (.75, .85, .95, .25)); c.new_path(); rrect(c, 1720, YF - 90, 380, 20, 6); fill(c, C("8a5a3a"))   # glass + bench
    c.rectangle(1240, 520, 12, YF - 520); fill(c, C("6a6c74")); c.new_path(); c.arc(1246, 520, 50, 0, 7); fill(c, C("2a6ad8")); font(c, 38); text(c, "BUS", 1246 - tw(c, "BUS") / 2, 534, (1, 1, 1))   # bus stop sign
    r1 = F.ch(extra(700, 290), 1350, YF, dict(face=1, expr="happy", la_to=(1450, 880)))
    r2 = F.ch(old_x(701, 330), 1560, YF, dict(face=-1, expr="happy", la_to=(1470, 885)))
    transfer(F.c, (1440, 870), (1480, 870), 1., F.t, n=6, w=.4)


@S("c11_n2", "law")
def f06_law(F):
    """newspaper headline: NEW LAW · MAX 1 YEAR"""
    c = F.dark((.15, .13, .1)); c.save(); c.translate(960, 560); c.rotate(-.04 + .02 * math.sin(F.t))
    c.new_path(); rrect(c, -620, -420, 1240, 840, 6); fill(c, C("f2eee2")); font(c, 46); text(c, "THE DAILY MINUTE", -tw(c, "THE DAILY MINUTE") / 2, -340, C("2a2a30"))
    line(c, [(-580, -310), (580, -310)], C("2a2a30"), 4); font(c, 96); text(c, "NEW LAW:", -560, -180, C("1a1a1a")); text(c, "MAX 1 YEAR", -560, -60, C("c83a2a"))
    for k in range(8): line(c, [(-560, 40 + k * 40), (100 - (k % 3) * 80, 40 + k * 40)], C("a8a49a"), 8)
    c.new_path(); rrect(c, 160, 30, 400, 320, 4); fill(c, C("c8c4b8")); tsets._hourglass_logo(c, 360, 190, .9); c.restore()


@S("c11_n2", "every")
def f07_five_years(F):
    """Milo's street: old neighbours get a gold glow from a city truck, cheering"""
    c = F.set("dust_street", (1200, 790, 1.3))
    for k, x in enumerate((800, 1050, 1300, 1550)):
        r = F.ch(old_x(201 + k, 330), x, YF, dict(face=0, expr="happy", la=(2.4, .4), ra=(2.4, .4), age=.9 - .4 * ramp(F.u, .5, 1.5)))
    c = F.screen(); price_tag(c, 1000, 230, "+5 YEARS FROM THE CITY", fade_in(F.u, .3), 1.1)


@S("c11_rose3")
def f08_shoes(F):
    """Rose kneels to tie the shoe of 23-year-old Milo, teasing; he laughs"""
    c = F.set("grandma_flat", (1320, 800, 1.6), (1330, 810, 1.75))
    F.ch(MILO23, 1440, YF, dict(face=-1, expr="raised", look=(-.4, .9)))                                  # looks down at his own feet, sheepish
    for k, dx in enumerate((-30, 10)): c_ = F.c; c_.new_path(); c_.move_to(1410 + dx, YF - 14); c_.curve_to(1380 + dx, YF + 4, 1330 + dx - 30 * k, YF - 2, 1290 + dx - 40 * k, YF - 4); c_.set_source_rgb(1, 1, 1); c_.set_line_width(6); c_.stroke()   # untied laces on the floor
    F.ch(ROSE_YOUNG, 1170, YF, dict(face=1, expr="happy", ra_to=(1300, 920), la=HIPS), 365)                  # points at the laces, teasing


@S("c11_rose3", "dancing")
def f09_dance(F):
    """they dance in the flat, the old TV playing music, warm lamp light"""
    c = F.set("grandma_flat", (1250, 780, 1.5))
    sw = math.sin(F.u * 2.5)
    F.ch(MILO23, 1180 + 30 * sw, YF, dict(face=1, expr="happy", la_to=(1290 + 30 * sw, 800), ra_to=(1290 + 30 * sw, 760), bob=-abs(sw) * 8))
    F.ch(ROSE_YOUNG, 1360 + 30 * sw, YF, dict(face=-1, expr="happy", la_to=(1290 + 30 * sw, 790), ra_to=(1290 + 30 * sw, 770), bob=-abs(sw) * 8), 365)


@S("c11_n3")
def f10_night_hospital(F):
    """night, the hospital from outside, one window lit"""
    c = F.set("city_dark", (1200, 640, 1.2))
    c.new_path(); rrect(c, 820, 360, 760, 720, 10); fill(c, C("dfe6ee")); c.new_path(); rrect(c, 1080, 280, 240, 100, 8); fill(c, C("e84a3a"))
    c.rectangle(1185, 296, 30, 68); fill(c, (1, 1, 1)); c.rectangle(1166, 316, 68, 28); fill(c, (1, 1, 1))
    for k in range(12): c.rectangle(870 + (k % 4) * 180, 430 + (k // 4) * 200, 120, 120); fill(c, C("fff0b0") if k == 6 else C("3a4a5a"))


@S("c11_n3", "baby")
def f11_nursery(F):
    """the nursery: a nurse lifts a newborn's tiny wrist"""
    c = F.set("nursery", (1200, 800, 1.6))
    for k, (sx_, sy_) in enumerate(((760, 420), (1500, 380), (1620, 520))): c.new_path(); c.arc(sx_, sy_, 22, 0, 7); fill(c, C(["f2c230", "8ab4ee", "f07aa8"][k]))   # wall decals
    cx_ = 1330; c.new_path(); rrect(c, cx_ - 170, 900, 340, 30, 8); fill(c, C("f4f0ea")); [c.rectangle(cx_ - 175 + j * 50, 930, 12, YF - 930) or fill(c, C("e8e0d4")) for j in range(8)]   # crib base + legs
    r = F.ch(Ch("NURSE", 370, "e88ab0", "c86a90", "e88ab0", "f4f4f4", "bun", "3a2416", kind="woman"), 1070, YF, dict(face=1, expr="happy", la_to=(1250, 870), ra_to=(1290, 876)))
    draw_baby(F.c, 1300, 870, 130, {}, F.t)
    for j in range(8): F.c.rectangle(cx_ - 175 + j * 50, 760, 10, 150); fill(F.c, C("f4f0ea"))
    F.c.new_path(); rrect(F.c, cx_ - 180, 752, 360, 16, 6); fill(F.c, C("f4f0ea"))                                             # crib rail (in front)


@S("c11_n3", "drops")
def f12_chart_drop(F):
    """the clipboard falls out of her hand"""
    c = F.set("nursery", cuq(1050, 2.2, 370))
    r = F.ch(Ch("NURSE", 370, "e88ab0", "c86a90", "e88ab0", "f4f4f4", "bun", "3a2416", kind="woman"), 1050, YF, dict(face=1, expr="shock", mouth="o", ra=(1.1, .9)))
    hx, hy = r["hands"]["ra"]; d = max(0., F.u - .35); y = min(hy + 20 + .5 * 2200 * d * d, 1080)
    F.c.save(); F.c.translate(hx + 20 + 60 * d, y); F.c.rotate(d * 4); F.c.new_path(); rrect(F.c, -40, -55, 80, 110, 6); fill(F.c, C("b8865a")); F.c.rectangle(-30, -40, 60, 80); fill(F.c, C("f4f4f4")); F.c.restore()


@S("c11_n4")
def f13_infinity(F):
    """insert: the baby's tiny wrist — the ring shows ∞ instead of years"""
    c = F.dark((.08, .06, .04)); glow(c, 960, 560, 700, "ffe8b0", .3)
    c.save(); c.translate(960, 660)
    c.new_path(); c.move_to(-1000, -260); c.curve_to(-700, -300, -520, -200, -480, -60); c.curve_to(-460, 60, -520, 200, -560, 300); c.line_to(-1000, 300); c.close_path(); fill(c, C("8ab4ee"))   # blanket
    for j in range(5): line(c, [(-980, -200 + j * 100), (-560, -170 + j * 100)], (1, 1, 1, .18), 6)
    ink = (.07, .07, .09)
    c.new_path(); c.move_to(-520, -88); c.curve_to(-380, -104, -250, -96, -150, -84); c.curve_to(-90, -78, -60, -70, -30, -66)
    c.line_to(-30, 66); c.curve_to(-60, 70, -90, 78, -150, 84); c.curve_to(-250, 96, -380, 104, -520, 88); c.close_path(); fill(c, ink)   # smooth chubby forearm
    c.new_path(); c.arc(70, -6, 96, 0, 7); fill(c, ink)                                                                       # little fist
    for j in range(4): c.new_path(); c.arc(150, -62 + j * 40, 26, 0, 7); fill(c, ink)                                       # curled fingers
    c.new_path(); c.arc(40, -90, 34, 0, 7); fill(c, ink)                                                                      # thumb
    c.new_path(); ell(c, -20, 0, 26, 78); c.set_source_rgb(*C(GOLD)); c.set_line_width(14); c.stroke(); c.restore()             # ring on the wrist
    a = ramp(F.u, .6, 1.4); c.save(); c.translate(900, 340); c.scale(1.6, 1.6)
    c.new_path(); c.move_to(0, 0); c.curve_to(40, -50, 100, -50, 100, 0); c.curve_to(100, 50, 40, 50, 0, 0); c.curve_to(-40, -50, -100, -50, -100, 0); c.curve_to(-100, 50, -40, 50, 0, 0)
    c.set_source_rgba(1, .86, .4, a); c.set_line_width(14); c.stroke(); c.restore(); glow(c, 900, 340, 260, GOLD, .5 * a)


@S("c11_n4", "Infinity")
def f14_word(F):
    """big word INFINITY over the glowing symbol"""
    c = F.dark((.05, .04, .02)); glow(c, 960, 500, 600, GOLD, .4)
    big_word(c, W / 2, 560, "INFINITY", GOLD2, fade_in(F.u, .1), size=150)


@S("c11_n5")
def f15_question(F):
    """end: Milo (23) on the roof at sunset looking at his wrist; the question card"""
    c = F.set("tower_dusk", (1180, 760, 1.35), (1150, 750, 1.55))
    F.ch(MILO23, 1100, RY, dict(face=-1, expr="neutral", la=(1.6, 1.3), look=(-1, .5)))      # facing left → his LEFT (ringed) wrist is the near arm
    c = F.screen(); ui_card(c, 1100, 220, 720, 240, "1a1410", fade_in(F.u, .4))
    font(c, 40); text(c, "WOULD YOU SELL", 1140, 300, C(GOLD2)); text(c, "ONE YEAR?", 1140, 360, C(GOLD2)); font(c, 30); text(c, "TELL ME IN THE COMMENTS", 1140, 420, (1, 1, 1))


@S("c11_n5", "subscribe")
def f16_end(F):
    """end card: the baby's ∞ ring glowing, SUBSCRIBE"""
    c = F.dark((.05, .04, .02)); glow(c, 960, 460, 500, GOLD, .4)
    c.save(); c.translate(960, 460); c.scale(1.4, 1.4)
    c.new_path(); c.move_to(0, 0); c.curve_to(40, -50, 100, -50, 100, 0); c.curve_to(100, 50, 40, 50, 0, 0); c.curve_to(-40, -50, -100, -50, -100, 0); c.curve_to(-100, 50, -40, 50, 0, 0)
    c.set_source_rgb(*C(GOLD)); c.set_line_width(14); c.stroke(); c.restore()
    big_word(c, W / 2, 820, "SUBSCRIBE", "ffffff", fade_in(F.u, .3), size=90)
