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
        c.rectangle(x0, 860, W / 3, 220); c.set_source_rgb(*mix(C(bg), (0, 0, 0), .3)); c.fill()
        tap_gate(c, x0 + W / 6 + 90, 980, .9, F.t, lit=ramp(F.u, k * .5 + .4, k * .5 + .8))
        t0 = tw_("c10_n1", ["Tokyo", "Cairo", "Brazil"][k]) - (F.t - F.u)
        draw_char(c, extra(600 + k), x0 + W / 6 - 80, 980, 330, dict(face=1, expr="neutral", la_to=(x0 + W / 6 + 70, 980 - 300 * .9 + 30 * (1 - ramp(F.u, t0, t0 + .6)))), F.t)
        tag(c, x0 + 60, 120, nm, GOLD, 1, 32); c.restore()


@S("c10_n1", "Eight")
def e03_hands(F):
    """sea of raised hands, every wrist glowing gold"""
    c = F.set("plaza", (1200, 760, 1.0))
    for k, y in enumerate((980, 1060, 1140)):
        crowd_row(F, list(range(100 + k * 60, 2350, 120)), y, seed=80 + k, faces=[0], expr="neutral", cheer=1., h=300 + 20 * k)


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
    c = F.set("vault", (1900, 780, 2.2))
    F.ch(JUNE, 1720, YF, dict(face=1, kneel=1, expr="determined", la_to=(1850, 960), ra_to=(1880, 1050 - 50 * (1 - ramp(F.u, .2, .4)))))
    laptop(F.c, 1900, 1090, 1.2, F.t * 3)
    c = F.screen(); big_word(c, 1300, 300, "ENTER", "7affb0", pop(F, "c10_n2", "enter"), size=90)


@S("c10_n2", "shakes")
def e06_shake(F):
    """the whole tower shakes — wide on the glass tower, camera shaking"""
    sx = math.sin(F.t * 60) * 12 * (1 - F.p * .5)
    c = F.set("limo_street", (1200 + sx, 600, .9))
    g = cairo.LinearGradient(900, 0, 1500, 0); g.add_color_stop_rgb(0, *C("c8a24a")); g.add_color_stop_rgb(.5, *C("fff0b0")); g.add_color_stop_rgb(1, *C("a8822a"))
    c.new_path(); c.move_to(980, 1090); c.line_to(1040, -400); c.line_to(1360, -400); c.line_to(1420, 1090); c.close_path(); c.set_source(g); c.fill()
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
    v = lerp(57, 22, ramp(F.u, .3, F.D)); wrist_insert(F, v, sleeve="2a2e3a", drain=1.)


@S("c10_n3", "hair")
def e09_ages(F):
    """Milo ages at the gate: hair grey, back bent — an old man, holding on"""
    c = F.set("tower_roof", (1380, 740, 1.7))
    master_gate(c, 1500, 1060, 1., F.t, 1.); gold_up(F, 1500, .8)
    q = ramp(F.u, .1, F.D - .5)
    hold = dict(face=1, la_to=(1418, RY - 282), ra_to=(1440, RY - 278))
    morph(F, MILO_SUIT, MILO_OLD, 1310, RY, q, p=dict(hold, expr="worried"), pb=dict(hold, expr="angry", lean=.15))
    c = F.screen(); ring_readout(c, 600, 230, f"{int(lerp(30, 6, q))} Y LEFT", 1, .9, col="ff7a7a")


@S("c10_june3")
def e10_june_shouts(F):
    """June at the laptop, the diagram on screen flipping, she yells into a radio"""
    c = F.set("vault", (1850, 760, 2.0))
    F.ch(JUNE, 1720, YF, dict(face=1, kneel=1, expr="determined", ra_to=(1700, 840), la_to=(1860, 960)))
    laptop(F.c, 1900, 1090, 1.2, F.t * 5)
    c = F.c; c.new_path(); rrect(c, 1690, 800, 26, 60, 6); fill(c, C("2a2a30"))


@S("c10_june3", "turning", 2)
def e11_old_milo(F):
    """close: old Milo grits his teeth, gold light running up his arms"""
    c = F.set("tower_roof", cuq(1330, 2.0, 372, RY))
    gold_up(F, 1500, .8)
    gate_hold(F, MILO_OLD, 1., dict(expr="angry", lean=.15))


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
    c = F.set("vault", (1200, 600, 1.0))
    hourglass(c, 1200, 540, 760, 860, F.t, .75 * (1 - ramp(F.u, .8, 1.6)), 2., ramp(F.u, 0, .8), ramp(F.u, .7, 1.4))
    F.ch(JUNE, 520, YF, dict(face=1, expr="shock", la=(2.4, .6), ra=(2.4, .6)))
    F.ch(AMIR_DELIV, 360, YF, dict(face=1, expr="shock"))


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
    c = F.set("dust_street", (1200, 780, 1.6))
    c.new_path(); rrect(c, 950, 1000, 500, 24, 6); fill(c, C("8a5a3a")); c.rectangle(970, 1024, 20, 96); fill(c, C("4a3a2a")); c.rectangle(1410, 1024, 20, 96); fill(c, C("4a3a2a"))
    for k, x in enumerate((1080, 1320)):
        r = F.ch(extra(220 + k, 330), x, YF, dict(face=1 if k == 0 else -1, sit=1, expr="happy" if F.u > 1.2 else "sad", age=1 - .6 * ramp(F.u, .6, 1.6)))
        transfer(F.c, (x + 300 * (1 if k else -1), 300), wrist_pt(r), ramp(F.u, 0, .8), F.t, n=10, w=.5)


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
    c = F.set("tower_roof", cuq(1750, 2.2, 370, RY))
    F.ch(HALE_OLD, 1750, RY, dict(face=-1, kneel=1, expr="sad", la=(1.8, .6), ra=(1.6, .8)))
    r = random.Random(int(F.t * 10))
    for j in range(12):
        u = (F.t * .6 + j / 12) % 1; F.c.new_path(); F.c.arc(1640 + r.uniform(-40, 40), 840 - u * 400, 6, 0, 7); F.c.set_source_rgba(1, .86, .45, 1 - u); F.c.fill()


# ================================================================ c11 after
@S("c11_n1")
def f01_lying(F):
    """the roof after: Milo (23 again) lying on his back, breathing, the sky calm"""
    c = F.set("tower_roof", (1300, 860, 1.6))
    lying_head_right(F, MILO_SUIT, 1450, RY - 10, dict(expr="tired", blink=0), 395)


@S("c11_n1", "hands")
def f02_hands(F):
    """POV: his hands above his face — young again, the ring steady"""
    c = F.dark(C("8ab4e0")); _clouds_simple(c, F.t)
    big_hand(c, 760, 760, 2.2); big_hand(c, 1200, 760, 2.2)
    glow(c, 760, 900, 120, GOLD, .5)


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
    c = F.set("limo_street", (1450, 800, 1.5))
    r1 = F.ch(extra(700, 290), 1350, YF, dict(face=1, expr="happy", la_to=(1450, 880)))
    r2 = F.ch(extra(701, 330), 1560, YF, dict(face=-1, expr="happy", age=.8, la_to=(1470, 885)))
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
        r = F.ch(extra(201 + k, 330), x, YF, dict(face=0, expr="happy", la=(2.4, .4), ra=(2.4, .4), age=.9 - .4 * ramp(F.u, .5, 1.5)))
    c = F.screen(); price_tag(c, 1000, 230, "+5 YEARS FROM THE CITY", fade_in(F.u, .3), 1.1)


@S("c11_rose3")
def f08_shoes(F):
    """Rose kneels to tie the shoe of 23-year-old Milo, teasing; he laughs"""
    c = F.set("grandma_flat", (1300, 790, 1.8))
    F.ch(MILO23, 1420, YF, dict(face=-1, expr="happy"))
    F.ch(ROSE_YOUNG, 1220, YF, dict(face=1, kneel=1, expr="happy", la_to=(1390, YF - 10), ra_to=(1410, YF - 14)), 365)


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
    c = F.set("nursery", (1200, 760, 1.7))
    r = F.ch(Ch("NURSE", 370, "e88ab0", "c86a90", "e88ab0", "f4f4f4", "bun", "3a2416", kind="woman"), 1050, YF, dict(face=1, expr="happy", la_to=(1230, 860), ra_to=(1250, 880)))
    draw_baby(F.c, 1240, 880, 130, {}, F.t)


@S("c11_n3", "drops")
def f12_chart_drop(F):
    """the clipboard falls out of her hand"""
    c = F.set("nursery", cuq(1050, 2.2, 370))
    F.ch(Ch("NURSE", 370, "e88ab0", "c86a90", "e88ab0", "f4f4f4", "bun", "3a2416", kind="woman"), 1050, YF, dict(face=1, expr="shock", mouth="o"))
    y = falling(F.u, .1, 860); F.c.save(); F.c.translate(1150, min(y, 1080)); F.c.rotate(F.u * 3); F.c.new_path(); rrect(F.c, -40, -55, 80, 110, 6); fill(F.c, C("b8865a")); F.c.restore()


@S("c11_n4")
def f13_infinity(F):
    """insert: the baby's tiny wrist — the ring shows ∞ instead of years"""
    c = F.dark((.08, .06, .04)); glow(c, 960, 560, 700, "ffe8b0", .3)
    c.save(); c.translate(960, 640); c.new_path(); rrect(c, -900, -70, 1000, 140, 60); fill(c, C("f4f0ea")); c.new_path(); c.arc(140, 0, 90, 0, 7); fill(c, (.07, .07, .09))
    c.new_path(); rrect(c, -500, -60, 600, 120, 50); fill(c, (.07, .07, .09)); c.new_path(); ell(c, -60, 0, 24, 64); c.set_source_rgb(*C(GOLD)); c.set_line_width(12); c.stroke(); c.restore()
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
    c = F.set("tower_dusk", (1200, 760, 1.4))
    F.ch(MILO23, 1100, RY, dict(face=1, expr="neutral", la=(1.6, 1.3), look=(1, .5)))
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
