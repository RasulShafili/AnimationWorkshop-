"""timecoin c01–c03: cold open in the time-money world (flash-forward) → the morning money died → kids are rich.
c02 before the news line: NO rings (RING[0] = 0) — the rings 'appear' on the news line."""
from kit import *


def geo(ch, x, y, p=None, h=None):
    """where a pose puts the head/hands, without drawing it on screen"""
    return draw_char(cairo.Context(surf(10, 10)), ch, x, y, h, p, 0.)


def go(F_, ch, x0, x1, t0=0., t1=None, run=False, y=YF, h=None, **p):
    """walker without any tag"""
    return walker(F_, ch, x0, x1, y, run=run, t0=t0, t1=t1, h=h, **p)


def clerk(F_, x, face=-1, seed=90, expr="neutral", p=None):
    q = dict(face=face, expr=expr); q.update(p or {}); return F_.ch(extra(seed), x, YF, q)


# ================================================================ c01_n1 your wrist
@shot(None, 0, 0.)
def a01_wrist(F):
    """cold open: close on a wrist, the gold ring pulses, years ticking"""
    c = wrist_insert(F, 57.3, sleeve="1ea0a0")
    big_word(c, W / 2, 900, "THIS IS YOUR LIFE", GOLD2, pop(F, "c01_n1", "life"), size=86)


@S("c01_n1", "coffee")
def a02_coffee(F):
    """corner shop counter: a man taps his wrist on the Tap Gate, the coffee price card glows"""
    c = F.set("corner_shop", (1900, 820, 1.7), (1930, 820, 1.78))
    tap_gate(c, 2080, 1080, .9, F.t, lit=pulse(F.u, 1.0, .6), price="COFFEE 5 MIN")
    clerk(F, 2300, -1, 91, "happy")
    r = F.ch(extra(12), 1860, YF, dict(face=1, expr="neutral", la=(1.5 - .2 * ramp(F.u, .3, .9), .3)))
    c.new_path(); rrect(c, 2180, 760, 44, 46, 6); fill(c, C("f4f0ea"))
    c = F.screen(); price_tag(c, 1180, 300, "−5 MIN", pop(F, "c01_n1", "coffee"), 1.3)


@S("c01_n1", "bus")
def a03_bus(F):
    """bus stop: a queue of commuters taps the gate one by one, each ring dips"""
    c = F.set("limo_street", (1200, 800, 1.3))
    tap_gate(c, 1500, 1090, 1., F.t, lit=pulse((F.u * 1.5) % 1.5, .4, .3), price="BUS 10 MIN")
    c.new_path(); rrect(c, 1640, 640, 520, 30, 8); fill(c, C("3a6ad8")); c.rectangle(1660, 670, 16, 420); fill(c, C("3a3e48")); c.rectangle(2120, 670, 16, 420); fill(c, C("3a3e48"))
    font(c, 34); text(c, "BUS 12", 1800, 666, C("f4f4f4"))
    crowd_row(F, [1150, 1290, 1720, 1860, 2000], YF, seed=8, faces=[1, 1, -1, -1, -1], expr="bored")
    c = F.screen(); price_tag(c, 1180, 280, "−10 MIN", pop(F, "c01_n1", "bus"), 1.3)


@S("c01_n1", "slice")
def a04_pizza(F):
    """pizza window: slice on a paper plate, the price card says 1 HOUR"""
    c = F.dark((.16, .1, .07)); glow(c, 960, 600, 700, "ffb060", .25)
    c.rectangle(0, 760, W, 320); fill(c, C("7a5034")); c.rectangle(0, 760, W, 16); fill(c, C("9a6a44"))      # counter
    c.new_path(); ell(c, 900, 760, 330, 44); fill(c, C("f4f0ea"))                                           # paper plate
    c.save(); c.translate(900, 740); c.rotate(-.08 + .02 * math.sin(F.t))
    c.new_path(); c.move_to(-260, 0); c.line_to(260, 0); c.line_to(0, -250); c.close_path(); fill(c, C("f2c84a"))
    c.new_path(); rrect(c, -280, -10, 560, 34, 16); fill(c, C("c8843a"))
    for px, py in ((-90, -40), (40, -70), (-10, -150), (110, -30), (-150, -20)): c.new_path(); c.arc(px, py, 24, 0, 7); fill(c, C("c83a2a"))
    for j in range(3): line(c, [(-40 + j * 50, -260), (-30 + j * 50, -330 - 10 * math.sin(F.t * 2 + j))], (1, 1, 1, .35), 6)
    c.restore()
    tsets.price_card(c, 1480, 560, "SLICE 1 HOUR", 2.2)
    c = F.screen(); price_tag(c, 1180, 300, "−1 HOUR", pop(F, "c01_n1", "pizza"), 1.3)


# ================================================================ c01_n2 the girl who sells 30 years
@S("c01_n2")
def a05_girl_sells(F):
    """Minute Bank counter: a 9-year-old presses her wrist on the gate, a clerk slides a new phone box over"""
    c = F.set("bank_lobby", (1240, 800, 1.55))
    clerk(F, 1460, -1, 93, "smug")
    tap_gate(F.c, 1250, YF, .75, F.t, lit=ramp(F.u, .6, 1.0))
    r = F.ch(GIRL9, 1080, YF, dict(face=1, expr="happy", la_to=(1225, 860), ra=(.9, .9) if F.u > 1.5 else (.12, .08)))
    if F.u > 1.5: hx, hy = r["hands"]["ra"]; phone_box(F.c, hx, hy + 20, .38)
    transfer(F.c, wrist_pt(r), (1250, YF - 259), ramp(F.u, .6, 1.4), F.t, w=.7)
    c = F.screen(); price_tag(c, 1320, 200, "PHONE = 30 YEARS", fade_in(F.u, .3), 1.2)


@S("c01_n2", "gold")
def a06_girl_wrist(F):
    """insert: her pink sleeve, the gold pours out of the ring, years drop 71 → 41"""
    v = lerp(71.2, 41.2, ramp(F.u, .2, F.D - .3))
    wrist_insert(F, v, sleeve="f07aa8", drain=1., label="9 YEARS OLD")


@S("c01_n2", "three")
def a07_girl_ages(F):
    """the girl turns into a woman of 39 in three seconds, staring at her own hands"""
    c = F.set("bank_lobby", (1060, 760, 1.9))
    q = ramp(F.u, .1, 2.6)
    morph(F, GIRL9, GIRL39, 1060, YF, q, p=dict(face=0, expr="happy"), pb=dict(face=0, expr="shock", la=(2.4, 1.2), ra=(2.4, 1.2)))
    c = F.screen(); ring_readout(c, 1460, 260, f"{int(lerp(9, 39, q))} YEARS OLD", 1, .9, col="ff7a7a")


@S("c01_n2", "screaming")
def a07b_scream(F):
    """close: the woman screams at her hands (mouth wide), clerk shrugs behind"""
    c = F.set("bank_lobby", cuq(1060, 2.6))
    F.ch(GIRL39, 1060, YF, dict(face=0, expr="shock", mouth="o", la=(2.5, 1.3), ra=(2.5, 1.3)))


# ================================================================ c01_n3 the old man buys 40 years
@S("c01_n3")
def a08_old_buys(F):
    """across the street (bank lobby): an old man in a gold suit leans on a cane at the counter, gold flows INTO him"""
    c = F.set("bank_lobby", (1600, 780, 1.45), (1660, 780, 1.62))
    clerk(F, 1980, -1, 95, "happy", dict(la=(1.6, .1)))
    tap_gate(F.c, 1790, YF, .8, F.t, lit=ramp(F.u, .5, .9))
    r = F.ch(HALE_OLD, 1580, YF, dict(face=1, expr="smug", lean=.12, la_to=(1765, 840), ra_to=(1640, 950)))
    hx, hy = r["hands"]["ra"]; line(F.c, [(hx, hy - 10), (hx + 14, YF)], C("3a2a1a"), 10); line(F.c, [(hx - 22, hy - 10), (hx + 6, hy - 14)], C("3a2a1a"), 10)
    transfer(F.c, (1790, YF - 276), wrist_pt(r), ramp(F.u, .5, 1.3), F.t, w=.8)
    c = F.screen(); price_tag(c, 1320, 200, "BUYS 40 YEARS", fade_in(F.u, .4), 1.2)


@S("c01_n3", "wrinkles")
def a09_old_young(F):
    """close: wrinkles melt away, white hair turns dark, he stands up straight"""
    c = F.set("bank_lobby", (1560, 700, 2.2))
    q = ramp(F.u, .1, 2.2); r = morph(F, HALE_OLD, HALE, 1560, YF, q, p=dict(face=0, expr="smug", lean=.12, ra=(.3, 0)), pb=dict(face=0, expr="happy"))
    if q < .6: line(F.c, [(1560 + 80, 960), (1560 + 96, YF)], (.23, .16, .1, 1 - q / .6), 10)
    c = F.screen(); ring_readout(c, 1400, 220, f"{int(lerp(3, 43, q))} Y", 1, .9)


@S("c01_n3", "walks")
def a10_hale_out(F):
    """he struts out of the bank, 25, laughing, guards hold the doors"""
    c = F.set("bank_lobby", (1200, 790, 1.35), (1000, 790, 1.35))
    for x in (640, 860): F.ch(GUARD, x, YF, dict(face=1))
    go(F, HALE, 1700, 1080, 0, F.D, expr="happy", mouth="grin")


@S("c01_hale1")
def a11_hale_line(F):
    """medium on Hale, arms open like a showman; name card"""
    c = F.set("bank_lobby", med(1200, z=1.7), med(1200, z=1.82))
    F.ch(HALE, 1200, YF, dict(face=0, expr="smug", la=(2.0, .4), ra=(2.0, .4)))
    c = F.screen(); name_card(c, 90, 150, "MISTER HALE", "OWNER OF THE MINUTE BANK", GOLD, fade_in(F.u, .4))


# ================================================================ c01_n4 the young man on the tower roof
@S("c01_n4")
def a12_roof(F):
    """wind on the tower roof: a young man in a teal hoodie stands by the master gate, the city far below"""
    c = F.set("tower_roof", (1200, 700, 1.0), (1300, 720, 1.12))
    master_gate(c, 1500, 1060, 1., F.t, .3)
    F.ch(MILO23, 1150, 1090, dict(face=-1, expr="determined", look=(-1, .3)))


@S("c01_n4", "Ten")
def a13_crowd_below(F):
    """the plaza below: thousands look up, phones raised (camera far above)"""
    c = F.set("plaza", (1200, 800, 1.0))
    for k, y in enumerate((980, 1060, 1140)):
        crowd_row(F, list(range(120 + k * 60, 2350, 140)), y, seed=4 + k, faces=[0], expr="shock", look=(0, -1), phones=.4, h=300 + 20 * k)


@S("c01_n4", "ring")
def a14_milo_ring(F):
    """insert: his teal sleeve, 57 years on the ring"""
    wrist_insert(F, 57.1, sleeve="1ea0a0", label="YOU")


@S("c01_n4", "thirteen")
def a15_thirteen(F):
    """flash: the same hoodie on a 13-year-old (memory, desaturated)"""
    c = F.set("school_front", med(1200, z=1.8))
    F.ch(MILO, 1200, YF, dict(face=0, expr="happy"))
    c = F.screen(); stamp(c, "3 WEEKS AGO: 13 YEARS OLD", fade_in(F.u, .1), GOLD)
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(.5, .5, .55, .35), c_.fill()))


@S("c01_n4", "minute")
def a16_hands_up(F):
    """close: he raises both hands over the gold plates, wind in his hood"""
    c = F.set("tower_roof", cuq(1300, 2.0, 395, 1090), cuq(1300, 2.35, 395, 1090))
    master_gate(c, 1500, 1060, 1., F.t, .4)
    F.ch(MILO23, 1250, 1090, dict(face=1, expr="determined", la=(1.4, .3), ra=(1.5, .2)))


# ================================================================ c01_n5 that is you → rewind
@S("c01_n5")
def a17_you(F):
    """slow push on him: THAT'S YOU"""
    c = F.set("tower_roof", (1550, 830, 1.45), (1550, 830, 1.55))
    F.ch(MILO23, 1250, 1090, dict(face=0, expr="determined"))
    c = F.screen(); big_word(c, 1360, 300, "THAT'S YOU", "ffffff", pop(F, "c01_n5", "you"), size=100)


@S("c01_n5", "Three")
def a18_rewind(F):
    """rewind: gold light runs backwards, the stamp 3 WEEKS EARLIER"""
    c = F.set("dust_street", (1200, 760, 1.1))
    pedestrians(F, YF, 7, seed=5, speed=-260, tags=0)
    rewind(F, 1.)
    c = F.screen(); stamp(c, "3 WEEKS EARLIER", fade_in(F.u, .2), GOLD)


# ================================================================ c02 the morning money died
@S("c02_n1")
def b01_bedroom(F):
    """Milo (13) sits up in bed, reaches to the desk for a 5-dollar bill"""
    RING[0] = 0.
    c = F.set("bedroom", (1150, 760, 1.25), (1250, 760, 1.42))
    c.new_path(); rrect(c, 1500, 820, 420, 26, 6); fill(c, C("8a6a4a")); c.rectangle(1520, 846, 20, 230); fill(c, C("6a4a2a")); c.rectangle(1880, 846, 20, 230); fill(c, C("6a4a2a"))
    st = YF - .2 * MILO.h                                                   # mattress top = seat height of sit_side
    c.new_path(); rrect(c, 640, 760, 40, YF - 760, 8); fill(c, C("6a4a8a"))                             # headboard
    c.new_path(); rrect(c, 650, st + 34, 720, YF - st - 40, 8); fill(c, C("6a4a8a"))                     # bed frame
    c.new_path(); rrect(c, 660, st, 700, 46, 14); fill(c, C("e8e4f0"))                                  # mattress
    c.new_path(); rrect(c, 690, st - 46, 170, 54, 22); fill(c, C("f6f6fa"))                             # pillow
    c.new_path(); c.move_to(880, st + 2); c.curve_to(980, st - 60, 1080, st - 30, 1180, st - 10); c.line_to(1190, st + 46); c.line_to(880, st + 46); c.close_path(); fill(c, C("3a5aa8"))  # quilt thrown back
    for lx in (660, 1340): c.rectangle(lx, YF - 12, 24, 12); fill(c, C("4a3a2a"))
    sit_side(F, MILO, 1300, YF, 1, chair=False, p=dict(expr="tired", ra_to=(1560, 800)))
    money_dust(F.c, 1600, 790, F.t, 1e9, .5)
    c = F.screen(); stamp(c, "3 WEEKS AGO · 7:12 AM", fade_in(F.u, .2), GOLD)


@S("c02_n1", "crumbles")
def b02_dust_hand(F):
    """insert: the bill crumbles into grey dust between his fingers"""
    RING[0] = 0.
    c = F.dark((.42, .34, .26)); glow(c, 900, 600, 700, "ffe0b0", .45)                      # warm morning light so the black hand reads
    big_hand(c, 860, 760, 1.6)
    money_dust(c, 860, 690, F.t, F.t - F.u + .2, 2.2, seed=3)                                    # the bill lies on the palm


@S("c02_n2")
def b03_mom_wallet(F):
    """kitchen: Mom opens her wallet over the table, grey dust pours out"""
    RING[0] = 0.
    c = F.set("kitchen", (1200, 780, 1.5))
    r = F.ch(MOM, 1100, YF, dict(face=1, expr="shock", la_to=(1225, 800), ra_to=(1305, 800)))
    c = F.c; c.new_path(); rrect(c, 1225, 770, 80, 54, 6); fill(c, C("6a3a2a"))
    for j in range(30):
        u = (F.u * .8 + j / 30) % 1; c.new_path(); c.arc(1270 + math.sin(j) * 20, 820 + u * 260, 4, 0, 7); c.set_source_rgba(.6, .6, .6, .8 * (1 - u)); c.fill()


@S("c02_n2", "TV")
def b04_tv(F):
    """TV in the kitchen: BREAKING · ALL MONEY GONE, a map of the world turning grey"""
    RING[0] = 0.
    c = F.dark((.05, .05, .08))
    big_screen(c, W / 2, H / 2 - 20, 1500, 840, lambda c_, x, y, w, h: _tv_news(F, c_, x, y, w, h))


def _tv_news(F_, c, x, y, w, h):
    c.set_source_rgb(*C("1a2a4a")); c.paint()
    r = random.Random(2)
    for k in range(40):
        px, py = x + r.uniform(.1, .9) * w, y + r.uniform(.15, .75) * h; c.new_path(); c.arc(px, py, r.uniform(20, 60), 0, 7)
        c.set_source_rgba(*mix(C("4ab06a"), C("8a8a8a"), ramp(F_.u, k / 40, k / 40 + .5)), .8); c.fill()
    c.rectangle(x, y + h - 150, w, 150); c.set_source_rgb(*C("c82a2a")); c.fill()
    font(c, 54); text(c, "BREAKING: ALL MONEY ON EARTH GONE", x + 40, y + h - 60, (1, 1, 1))


@S("c02_news1")
def b05_anchor(F):
    """news anchor at the desk, worried"""
    RING[0] = 0. if F.t < tw_("c02_news1", "ring") else 1.
    c = F.set("broadcast", med(1200, z=1.8))
    F.ch(NEWS, 1200, YF, dict(face=0, expr="worried", la=(.5, .6), ra=(.5, .6)))
    front_table(F, 850, 1550, YF + 60, 520)


@S("c02_news1", "ring")
def b06_rings_appear(F):
    """insert: on the anchor's wrist a gold ring lights up out of nothing"""
    c = wrist_insert(F, 39.6, sleeve="2a4ab0", t_sec=False)
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(0, 0, 0, 1 - ramp(F.u, 0, .8)), c_.fill()))


@S("c02_n3")
def b07_milo_looks(F):
    """Milo in the kitchen doorway lifts his wrist to his face"""
    c = F.set("kitchen", cuq(1200, 1.9), cuq(1200, 2.2))
    F.ch(MILO, 1200, YF, dict(face=0, expr="shock", ra=(1.5, 1.9)))


@S("c02_n3", "last")
def b08_milo_ring(F):
    """insert: 67 Y 2 M 4 D, the seconds running down"""
    wrist_insert(F, 67.18, sleeve="1ea0a0", label="MILO · 13")


# ================================================================ c03 kids are rich
@S("c03_n1")
def b09_shop(F):
    """corner shop: Milo with milk + bread at the Tap Gate"""
    c = F.set("corner_shop", (1500, 800, 1.3))
    tap_gate(c, 1640, 1090, 1., F.t, lit=pulse(F.u, 3.5, .5), price="")
    r = F.ch(MILO, 1450, YF, dict(face=1, expr="neutral", la_to=(1640, 760) if F.u > 3 else (1560, 860)))
    clerk(F, 2000, -1, 97)


@S("c03_n1", "beeps")
def b10_beep(F):
    """insert: ring dips by 5 minutes"""
    wrist_insert(F, 67.18, txt="67 Y  2 M  4 D   −5 MIN", sleeve="1ea0a0")


@S("c03_n2")
def b11_realize(F):
    """split: an old man counts his tiny ring (2 Y) vs a kid with a huge one (70 Y)"""
    c = F.set("limo_street", (1200, 780, 1.45))
    r1 = F.ch(old_x(140), 900, YF, dict(face=1, expr="worried", lean=.1, la=(1.3, 1.1)))
    r2 = F.ch(AMIR, 1500, YF, dict(face=-1, expr="happy", la=(1.3, 1.1)))
    c = F.screen(); ring_readout(c, 620, 330, "2 Y", pop(F, "c03_n2", "money"), .9, col="ff7a7a"); ring_readout(c, 1300, 330, "70 Y", pop(F, "c03_n2", "richest"), .9)


@S("c03_n2", "kids")
def b12_kids_rich(F):
    """big word: THE RICHEST PEOPLE ON EARTH… KIDS (schoolyard of kids cheering)"""
    c = F.set("school_front", (1200, 800, 1.2))
    crowd_row(F, list(range(500, 1950, 160)), YF, seed=21, faces=[0], expr="happy", cheer=1., h=290)
    c = F.screen(); big_word(c, W / 2, 220, "KIDS ARE RICH", GOLD2, fade_in(F.u, .2), size=110)


@S("c03_amir1")
def b13_amir(F):
    """Amir grabs Milo's shoulders, shouting; name card"""
    c = F.set("school_front", (1200, 760, 1.75), (1220, 760, 1.95))
    F.ch(MILO, 1350, YF, dict(face=-1, expr="raised"))
    F.ch(AMIR, 1080, YF, dict(face=1, expr="happy", la_to=(1300, 830), ra_to=(1320, 840)))
    c = F.screen(); name_card(c, 90, 150, "AMIR", "BEST FRIEND · 70 YEARS", "e8702a", fade_in(F.u, .3))


@S("c03_amir1", "can't")
def b14_car_gag(F):
    """Amir sits behind the wheel of a red sports car, feet nowhere near the pedals"""
    c = F.set("limo_street", (1200, 860, 1.6))
    c.save(); c.rectangle(0, 0, 2400, 1060); c.clip()
    F.ch(AMIR, 1230, 1090, dict(face=1, expr="happy", sit=1, la=(1.4, .3), ra=(1.5, .3)), 250); c.restore()
    sports_car(c, 1200, 1110, 1.4, glass=.35)


@S("c03_n3")
def b15_pizza_school(F):
    """cafeteria: Amir with a tower of pizza boxes, the whole school cheering"""
    c = F.set("cafeteria", (1200, 780, 1.3))
    crowd_row(F, [700, 860, 1540, 1700], YF, seed=31, faces=[1, 1, -1, -1], expr="happy", cheer=.8)
    F.ch(AMIR, 1200, YF, dict(face=0, expr="happy", la=(2.5, .3), ra=(2.5, .3)))
    front_table(F, 1300, 1480, YF)
    pizza_box(F.c, 1390, YF - .32 * HT - 18, 1., 7)


@S("c03_n3", "limousines")
def b16_limo(F):
    """a limousine stops at the school; a 12-year-old steps out in sunglasses"""
    c = F.set("school_front", (1200, 820, 1.2))
    lx = lerp(-400, 1200, ease(clamp(F.u / 1.5)))
    limo(c, lx, 1120, 1.)
    if F.u > 1.8: go(F, extra(150, 290), 1500, 1700, 1.8, F.D, p=None)


@S("c03_n3", "Grown")
def b17_adults_beg(F):
    """adults queue at the school gate holding out their wrists to kids"""
    c = F.set("school_front", (1150, 800, 1.4), (1230, 800, 1.6))
    for k, x in enumerate((700, 860, 1020)): F.ch(old_x(161 + k, 400), x, YF, dict(face=1, expr="worried", lean=.06))
    r = F.ch(old_x(160, 405), 1200, YF, dict(face=1, expr="worried", la=(1.5, 0.1)))
    F.ch(MILO, 1470, YF, dict(face=-1, expr="raised"))
    c = F.screen(); price_tag(c, 1000, 260, "1 MINUTE FOR THE BUS?", fade_in(F.u, .3))


@S("c03_n4")
def b18_four_days(F):
    """Milo on a pile of new stuff, grinning — stamp FOR ABOUT 4 DAYS"""
    c = F.set("bedroom", med(1200, z=1.6))
    console_box(F.c, 980, 1080, 1.)
    F.ch(MILO, 1200, YF, dict(face=0, expr="happy", la=(2.4, .4), ra=(2.4, .4)))
    c = F.screen(); stamp(c, "FOR ABOUT 4 DAYS", pop(F, "c03_n4", "four"), GOLD)
