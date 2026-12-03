"""frozen c05–c08: waking in 3026, Zia + translator, the future tour, no plants (Grey Blight), Vance + Chronos."""
from tpl import *
from fcast import *
from cast import flashlight, torch
from sh_a import YF, talk_amt, cars_flow, jar_in, mix_hex, _Voice
from fsets import _tower

VANCE_HOLO = VANCE


def robo_arm(c, hand, ang=-.6, s=1.):
    """scrap robot arm Zia holds like a sword: two metal segments + a claw"""
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s)
    line(c, [(0, 0), (90, 0)], C("8a8e98"), 18); c.new_path(); c.arc(90, 0, 14, 0, 7); fill(c, C("5a5e68"))
    line(c, [(90, 0), (170, -20)], C("9aa0aa"), 14)
    for k in (-1, 1): line(c, [(170, -20), (200, -20 + k * 16), (214, -20 + k * 6)], C("3a3e48"), 8)
    c.restore()


def blue_hands(F_, a=.35):
    tint(F_, (.3, .5, .9), a * (1 - ramp(F_.u, 0, F_.D)))


# ================================================================ c05 waking
@S("c05_n1")
def b05_wake(F):
    c = F.set("ruins_dark", (1200, 800, 1.5), (1150, 820, 1.6))
    pod(c, 1300, YF, .95, door=1, t=F.t, lit="5aff8a", age=.9, screen=("BATT 0%", "DOOR: OPEN"))
    q = ramp(F.u, .1, 1.0)
    F.ch(LEO, 1300 - 330 * q, YF, dict(face=-1, expr="tired" if F.u < 1.2 else "worried", kneel=1 if F.u > .9 else 0, lean=.35 * q,
                                       la=(1.2, .6), ra=(1.0, 1.2), hold={"ra": jar_hold(1.)}))
    glow(c, 1300 + 130, YF - 50, 220, "5aff8a", .3)
    c = F.screen(); tag(c, 330, 250, "*COUGH*", "ffffff", pulse(F.u, .6, .5) + pulse(F.u, 1.6, .5), size=44)
    blue_hands(F)


@S("c05_n1", "phone")
def b05_phone(F):
    phone_chat(F, [(0., "Leo where are you??", False), (.4, "Science fair started!!", False), (.8, "Mom is crying. Answer me", False), (1.4, "Where are you?", False)],
               top="Mia  ·  1,000 years ago", batt=1, signal=False)
    c = F.screen(); tag(c, 1500, 250, "BATTERY 1%", "ff5a5a", fade_in(F.u, .3), size=40); tag(c, 1500, 330, "NO SIGNAL", "ffd24a", fade_in(F.u, .6), size=40)


@S("c05_n2")
def b05_light(F):
    c = F.set("ruins_dark", cu(1000, YF, 2.3), cu(1000, YF, 2.4))
    F.ch(LEO, 1000, YF, dict(face=1, expr="tired", look=(.8, -.1), la=(1.2, .6), ra=(2.2, -.1), hold={"la": jar_hold(1.)}))
    c = F.screen(); flashlight(c, W + 40, 300, 980, 360, 260, .9)


@S("c05_n2", "goggles")
def b05_zia(F):
    c = F.set("ruins_dark", (1300, 820, 1.6), (1300, 820, 1.7))
    hd = F.ch(ZIA, 1450, YF, dict(face=-1, expr="angry", la=(1.5, .1), ra=(1.1, .9), hold={"ra": lambda c_, hp, a: robo_arm(c_, hp, -2.4, .9), "la": lambda c_, hp, a: torch(c_, hp, math.pi + .15, 1.)}))
    lh = hd["hands"].get("la", (1300, 800))
    flashlight(c, lh[0] - 40, lh[1] + 5, 900, 820, 200, .8)
    F.ch(LEO, 1000, YF, dict(face=1, expr="shock", la=(2.6, .3), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    c = F.screen()
    if F.t > tw_("c05_n2", "screams"): bubble(c, 1450, 330, "Vrrak tozza ka-NEE?!", 40, (-1, 1), fade_in(F.t, tw_("c05_n2", "screams")))


@S("c05_n3")
def b05_bracelet(F):
    c = F.set("ruins_dark", (1360, 860, 2.3), (1360, 860, 2.4))
    hd = F.ch(ZIA, 1380, YF, dict(face=-1, expr="neutral", look=(-.3, .9), la_to=(1300, 760), ra_to=(1330, 770)))
    bracelet(c, hd["hands"]["la"], 1.3, 1, F.t)
    c = F.screen(); panel(c, 120, 140, [("TRANSLATOR", "ON", "5aff8a"), ("LANGUAGE", "ENGLISH 2026", "9ae8ff")], w=640, a=fade_in(F.u, .4))
    big_word(c, 1400, 260, "1,000 YEARS = NEW ENGLISH", "ffd24a", fade_in(F.u, .2), size=56)


@S("c05_zia2")
def b05_zia_talk(F):
    c = F.set("ruins_dark", (1200, 860, 1.9), (1200, 860, 2.0))
    hd = F.ch(ZIA, 1340, YF, dict(face=-1, expr="shock", la=(2.6, .4), ra=(1.4, .3)))
    F.ch(LEO, 1040, YF, dict(face=1, expr="worried", ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    c = F.screen()
    if F.t > tw_("c05_zia2", "statue!"): tag(c, 330, 220, "MUSEUM STATUE?", "ffd24a", fade_in(F.t, tw_("c05_zia2", "statue!")), size=38)


@S("c05_n4")
def b05_diver(F):
    c = F.set("ruins_dark", (1200, 780, 1.4), (1260, 780, 1.45))
    for k, (x, col) in enumerate(((820, "8a8e98"), (900, "6a6e78"), (1580, "9aa0aa"))):     # her scrap pile
        c.new_path(); rrect(c, x - 60, YF - 80 - k * 10, 120, 80 + k * 10, 10); fill(c, C(col))
    c.new_path(); rrect(c, 1530, YF - 150, 200, 150, 12); fill(c, C("c8a040")); font(c, 26); text(c, "SCRAP", 1580, YF - 70, C("2a2a30"))
    F.ch(ZIA, 1300, YF, dict(face=-1, expr="smug", la=HIPS if False else DOWN, ra=(2.6, .3)))
    c = F.screen(); name_card(c, 80, 60, "ZIA", "ruin diver. digs up the old world.", "2ad0c8", fade_in(F.u, .1) * (1 - ramp(F.u, 2.6, 3.0)))
    ticks(c, F, "c05_n4", [("sells", "SELLS OLD STUFF")], 1350, 230, col="2ad0c8")


@S("c05_n4", "today,")
def b05_found(F):
    c = F.set("ruins_dark", (1150, 860, 1.9), (1150, 860, 2.0))
    F.ch(ZIA, 1300, YF, dict(face=-1, expr="happy", ra=(1.6, .1), la=DOWN))
    F.ch(LEO, 1000, YF, dict(face=1, expr="worried", ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    c = F.screen(); tag(c, 1400, 220, "TODAY'S FIND: YOU", "2ad0c8", fade_in(F.u, .2), size=40)


# ================================================================ c06 the future
@S("c06_n1")
def b06_elevator(F):
    rise = 900 * F.u
    c = F.set("elevator", (1200, 900 - 90 * F.p, 1.3))
    for k in range(4):                                                                   # floors flash past the glass
        yy = (k * 340 + rise * 2.2) % 1360 - 100; c.rectangle(700, yy, 1000, 18); fill(c, (.85, .9, 1, .35))
    F.ch(ZIA, 1300, 1080, dict(face=-1, expr="happy", look=(-.6, 0)))
    F.ch(LEO, 1060, 1080, dict(face=1, expr="worried", look=(.5, -.6), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    c = F.screen(); panel(c, 1340, 40, [("FLOOR", counter_val(F.t, F.t - F.u, F.t - F.u + F.D, -900, 0), "9ae8ff")], w=420)


@S("c06_n1", "doors")
def b06_reveal(F):
    c = F.set("city3026", (1200, 760, 1.25), (1200, 700, 1.0))
    cars_flow(c, F.t, 520, 10, 8, .5)
    train(c, -900 + 1100 * F.u, 640, 4, .55, 1)
    flash(F, 0, .25)
    c = F.screen()
    if F.t > tw_("c06_n1", "brain"): big_word(c, W / 2, 200, "BRAIN.EXE STOPPED", "ff5a5a", fade_in(F.t, tw_("c06_n1", "brain")), size=70)


@S("c06_n2")
def b06_towers(F):
    c = F.set("city3026", (1200, 600, 1.4), (1200, 520, 1.5))
    train(c, 2700 - 1200 * F.u, 700, 5, .6, -1)
    cars_flow(c, F.t, 420, 8, 11, .45)
    c = F.screen(); ticks(c, F, "c06_n2", [("buildings", "2 KM TALL"), ("trains", "NO RAILS"), ("dogs", "SELF-WALKING DOGS")], 320, 240, col="9ae8ff")


@S("c06_n2", "dogs")
def b06_dog(F):
    c = F.set("plaza", (1200, 900, 1.7), (1230, 900, 1.75))
    x = 700 + 260 * F.u
    dog(c, x, 1150, 1.1, 1, t=F.t, run=.6, col="c8a070")
    hx, hy = x + 40, 960 + 8 * math.sin(F.t * 4)                                          # the leash is held by a tiny drone
    line(c, [(x + 70, 1080), (hx, hy)], C("c83a3a"), 3)
    c.new_path(); rrect(c, hx - 30, hy - 14, 60, 22, 8); fill(c, C("e8ecf2"))
    for sd in (-1, 1): c.new_path(); ell(c, hx + sd * 34, hy - 18, 24, 4); c.set_source_rgba(.8, .85, .9, .6); c.fill()
    F.ch(LEO, 1450, YF + 30, dict(face=-1, expr="shock", look=(-.8, .2), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))


@S("c06_n2", "moon")
def b06_moon(F):
    c = F.dark((.02, .02, .06))
    r = random.Random(4)
    for k in range(160): c.new_path(); c.arc(r.uniform(0, W), r.uniform(0, H), r.uniform(.8, 2.2), 0, 7); fill(c, (1, 1, 1, r.uniform(.3, .9)))
    from fsets import _moon_city
    z = 1 + .15 * F.p; _moon_city(c, W / 2, H / 2 - 20, 360 * z)
    for k in range(5):                                                                    # shuttles to the moon
        q = (F.t * .15 + k * .2) % 1; sx = lerp(-100, W / 2 - 200, q); sy = lerp(H + 60, H / 2 + 100, q); c.new_path(); c.arc(sx, sy, 6, 0, 7); fill(c, C("ffd27a")); glow(c, sx, sy, 30, "ffd27a", .5)
    tag(c, 330, 200, "POPULATION: 4 MILLION", "ffd24a", fade_in(F.t, tw_("c06_n2", "somebody")), size=40)


@S("c06_n3")
def b06_printer(F):
    c = F.set("plaza", (1250, 900, 1.6), (1250, 900, 1.65))
    pr = ramp(F.t, tw_("c06_n3", "prints"), tw_("c06_n3", "seconds.") + .2)
    food_printer(c, 1400, YF + 30, F.t, pr)
    F.ch(LEO, 1100, YF + 30, dict(face=1, expr="shock" if pr > 0 else "neutral", look=(.8, 0), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    c = F.screen(); panel(c, 1360, 40, [("PRINT TIME", f"{4 * pr:.1f} s", "5aff8a")], w=460)


@S("c06_n3", "tastes")
def b06_taste(F):
    c = F.set("plaza", cu(1200, YF + 30, 2.4), cu(1200, YF + 30, 2.5))
    hd = F.ch(LEO, 1200, YF + 30, dict(face=1, expr="bored", mouth="flat", ra_to=(1262, YF + 30 - 240), la=DOWN))
    burger(c, 1275, YF + 30 - 226, .55, 1.); c.new_path(); c.arc(1248, YF + 30 - 250, 10, 0, 7); fill(c, C("f4ecd0"))
    c = F.screen(); panel(c, 1320, 80, [("TASTE", "6/10", "ffd24a"), ("REAL BURGER?", "NO", "ff5a5a")], w=520)


@S("c06_n4")
def b06_museum(F):
    c = F.set("museum_2026", (1200, 800, 1.35), (1200, 800, 1.4))
    case(c, 900, YF + 20, 220, 200, lambda c_, x, y: old_phone(c_, x, y, .9), "SMARTPHONE", "c. 2026 · 'for scrolling'")
    case(c, 1500, YF + 20, 220, 200, lambda c_, x, y: spinner(c_, x, y, .9, F.t), "FIDGET SPINNER", "c. 2017 · use unknown")
    F.ch(LEO, 1200, YF + 40, dict(face=0, expr="shock", ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    c = F.screen()
    if F.t > tw_("c06_n4", "phone"): callout(c, (900, 560), [(300, 200, "THAT'S MINE!")], fade_in(F.t, tw_("c06_n4", "phone")))


@S("c06_n4", "spinner")
def b06_spinner(F):
    c = F.set("museum_2026", (1350, 900, 1.9), (1350, 900, 2.0))
    case(c, 1250, YF + 20, 240, 220, lambda c_, x, y: spinner(c_, x, y, 1.1, F.t), "FIDGET SPINNER", "c. 2017 · use unknown")
    robot(c, 1620, YF + 20, .8, F.t, face=-.6, eye="5ad0ff", arms=.2)
    c = F.screen(); tag(c, 1450, 220, "24/7 GUARD", "9ae8ff", fade_in(F.u, .3), size=38)


@S("c06_n4", "cart")
def b06_cart(F):
    c = F.set("museum_2026", (1200, 820, 1.7), (1200, 820, 1.8))
    c.new_path(); rrect(c, 900, YF - 30, 600, 50, 8); fill(c, C("c8ccd8"))
    cart(c, 1200, YF - 30, 1.3)
    c.new_path(); rrect(c, 960, YF - 420, 480, 90, 10); fill(c, C("1a2030")); font(c, 34); s_ = "ANCIENT WAR CHARIOT"; text(c, s_, 1200 - tw(c, s_) / 2, YF - 362, C("ffd27a"))
    c = F.screen(); big_word(c, W / 2, 200, "...IT'S A SHOPPING CART", "ffffff", fade_in(F.u, 1.0), size=64)


@S("c06_zia3")
def b06_zia(F):
    c = F.set("museum_2026", cu(1250, YF + 40, 2.3, 350), cu(1250, YF + 40, 2.4, 350))
    F.ch(ZIA, 1250, YF + 40, dict(face=-1, expr="raised", ra=(2.0, .5), la=DOWN))
    c = F.screen()
    if F.t > tw_("c06_zia3", "dirt?"): big_word(c, 600, 260, "FROM DIRT?!", "c6ff4a", fade_in(F.t, tw_("c06_zia3", "dirt?")), size=80)


# ================================================================ c07 no plants
@S("c07_n1")
def b07_park(F):
    c = F.set("plastic_park", (1200, 820, 1.3), (1200, 820, 1.38))
    hx = 1050
    F.ch(LEO, 1150, YF + 40, dict(face=-1, expr="worried", la_to=(hx, 760), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    gl = pulse(F.u, 1.0, .5)
    if gl > 0:
        for k in range(6): c.rectangle(1000 + random.Random(k + int(F.t * 20)).uniform(-60, 60), 640 + k * 30, 140, 10); fill(c, (1, .3, .6, .6 * gl))
    c = F.screen(); ticks(c, F, "c07_n1", [("plastic.", "GRASS: PLASTIC"), ("screens.", "TREES: SCREENS")], 1300, 220, col="ff8a5a")


@S("c07_n1", "living")
def b07_glitch(F):
    """close-up: the 'tree' is a screen on a pole; it glitches when touched"""
    c = F.set("plastic_park", (1200, 700, 2.2))
    c = F.screen(); cx, cy = W / 2, H / 2 - 60
    c.rectangle(cx - 16, cy + 200, 32, 400); fill(c, C("9aa0aa"))
    c.new_path(); c.arc(cx, cy, 300, 0, 7); fill(c, C("2a3a34"))
    r = random.Random(int(F.t * 12))
    for k in range(60):
        a = r.uniform(0, 6.3); rr = r.uniform(0, 280); c.new_path(); ell(c, cx + math.cos(a) * rr, cy + math.sin(a) * rr, 36, 14, a); fill(c, C("5ad08a") if r.random() > .15 else C("ff4aa0"))
    for k in range(4):
        y = cy - 200 + r.uniform(0, 400); c.rectangle(cx - 300, y, 600, 12); c.set_source_rgba(1, .3, .7, .55); c.fill()
    c.new_path(); c.arc(cx, cy, 300, 0, 7); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(6); c.stroke()
    font(c, 30); text(c, "TREE v9  ·  ERROR", cx - 140, cy + 10, (1, 1, 1))
    tag(c, 330, 220, "LIVING PLANTS: 0", "ff5a5a", fade_in(F.u, .2), size=44)


@S("c07_n2")
def b07_blight(F):
    def scene(cc):
        q = ramp(F.u, .5, F.D - .5)
        cc.rectangle(0, 0, 2400, 1350); cc.set_source_rgba(.5, .5, .5, .75 * q); cc.fill()
        r = random.Random(3)
        for k in range(int(40 * q)): cc.new_path(); cc.arc(r.uniform(0, 2400), r.uniform(200, 1100), r.uniform(20, 60), 0, 7); cc.set_source_rgba(.35, .35, .35, .6); cc.fill()
    news(F, "forest_ruins", scene, "THE GREY BLIGHT", "300 years ago · every plant on Earth", (1200, 700, 1.1))
    c = F.screen(); panel(c, 1350, 40, [("PLANTS ALIVE", f"{int(100 * (1 - ramp(F.u, .5, F.D - .5)))}%", "ff5a5a")], w=500)
    stamp(c, "YEAR 2726", 1, "c8c8c8")


@S("c07_n2", "seed", n=1)
def b07_seedbank(F):
    c = F.dark((.04, .05, .07))
    for k in range(5):
        for j in range(3):
            x, y = 360 + k * 260, 260 + j * 200; c.new_path(); rrect(c, x, y, 200, 150, 10); fill(c, C("3a4048"))
            seed_jar(c, x + 100, y + 135, .7, 0, label=False)
            q = ramp(F.u, .3 + (k + j) * .12, .6 + (k + j) * .12); c.new_path(); rrect(c, x, y, 200, 150, 10); c.set_source_rgba(.45, .45, .45, .8 * q); c.fill()
    big_word(c, W / 2, 140, "EVERY SEED BANK: DEAD", "ff5a5a", fade_in(F.u, .5), size=64)


@S("c07_n3")
def b07_printed(F):
    c = F.set("plaza", (1200, 860, 1.45), (1200, 860, 1.5))
    for k, (x, lb) in enumerate(((800, "FOOD"), (1200, "WOOD"), (1600, "AIR"))):
        pr = ramp(F.u, .3 + k * .5, 1.5 + k * .5); food_printer(c, x, YF + 30, F.t, pr) if k == 0 else None
        if k:
            c.new_path(); rrect(c, x - 150, YF + 30 - 420, 300, 420, 18); fill(c, C("e8ecf2")); c.new_path(); rrect(c, x - 120, YF + 30 - 380, 240, 220, 12); fill(c, C("1a2230"))
            if k == 1: c.new_path(); rrect(c, x - 80, YF + 30 - 200 - 60 * pr, 160, 60 * pr, 6); fill(c, C("b0804a"))
            else:
                for j in range(int(8 * pr)): c.new_path(); c.arc(x - 60 + j * 17, YF + 30 - 260 + 20 * math.sin(F.t * 3 + j), 9, 0, 7); c.set_source_rgba(.7, .9, 1, .7); c.fill()
            font(c, 24); text(c, f"PRINT-A-{lb}", x - tw(c, f"PRINT-A-{lb}") / 2, YF + 30 - 120, C("3a4a6a"))
    c = F.screen()
    if F.t > tw_("c07_n3", "apple"): panel(c, 1240, 40, [("LAST REAL APPLE", "300 YRS AGO", "ff5a5a")], w=620, a=fade_in(F.t, tw_("c07_n3", "apple")))


@S("c07_n4")
def b07_jar(F):
    c = F.dark((.05, .06, .1))
    glow(c, W / 2, H / 2, 650, "c6ff4a", .22 + .06 * math.sin(F.t * 2))
    seed_jar(c, W / 2, 860, 3.6 * (1 + .05 * F.p), 1.)
    c = F.screen(); ticks(c, F, "c07_n4", [("apple.", "APPLE"), ("sunflower.", "SUNFLOWER"), ("tomato.", "TOMATO"), ("strawberry.", "1 STRAWBERRY")], 220, 300, col="c6ff4a", size=40)


@S("c07_n4", "frozen")
def b07_leo_jar(F):
    c = F.set("plaza", cu(1150, YF + 30, 2.3), cu(1150, YF + 30, 2.45))
    F.ch(LEO, 1150, YF + 30, dict(face=1, expr="shock", look=(.6, .9), ra_to=(1225, YF + 30 - 190), la_to=(1180, YF + 30 - 170)))
    seed_jar(c, 1210, YF + 30 - 150, .7, .7)
    c = F.screen()
    if F.t > tw_("c07_n4", "clean."): big_word(c, 560, 420, "OLDER THAN THE BLIGHT", "ffd24a", fade_in(F.t, tw_("c07_n4", "clean.")), size=56)
    stamp(c, "SEALED: 2026", fade_in(F.u, .2), "9ae8ff")


@S("c07_zia4")
def b07_zia(F):
    c = F.set("plaza", (1200, 860, 2.0), (1200, 860, 2.15))
    F.ch(ZIA, 1340, YF + 30, dict(face=-1, expr="shock", la=(2.4, .3), ra=(2.4, .3)))
    F.ch(LEO, 1060, YF + 30, dict(face=1, expr="shock", ra=(1.2, 1.2), hold={"ra": jar_hold(1., .6)}))
    c = F.screen()
    if F.t > tw_("c07_zia4", "only"): big_word(c, W / 2, 200, "THE ONLY REAL FOOD LEFT", "c6ff4a", fade_in(F.t, tw_("c07_zia4", "only")), size=66)


# ================================================================ c08 Chronos
@S("c08_n1")
def b08_signal(F):
    phone_chat(F, [(0., "Searching for network...", True), (1.0, "Signal found: CITY-NET", True), (1.8, "Sending...", True)], top="1% · Leo's phone", batt=1, signal=True)
    c = F.screen()
    for k in range(3):                                                                    # signal rings out of the phone
        rr = ((F.u * 260 + k * 200) % 600); c.new_path(); c.arc(W / 2, H / 2 - 30, 260 + rr, 0, 7); c.set_source_rgba(.4, .9, 1, .5 * (1 - rr / 600)); c.set_line_width(5); c.stroke()


@S("c08_n1", "somebody")
def b08_notice(F):
    c = F.set("office", (1500, 780, 1.5), (1500, 780, 1.6))
    F.ch(VANCE, 1360, YF, dict(face=1, expr="smug", look=(.8, -.2), ra_to=(1475, 872), la_to=(1500, 872)))
    c = F.screen(); tag(c, 300, 200, "ALERT: 1,000-YEAR-OLD DEVICE", "ff5a5a", .5 + .5 * math.sin(F.t * 8), size=36)


@S("c08_n2")
def b08_vance(F):
    c = F.set("office", cu(1350, YF, 2.0, 405), cu(1350, YF, 2.1, 405))
    F.ch(VANCE, 1350, YF, dict(face=0, expr="smug", la=DOWN, ra=(1.9, .4)))
    c = F.screen(); name_card(c, 80, 60, "VICTOR VANCE", "owns every food printer on Earth", "ffd27a", fade_in(F.u, .2))


@S("c08_n2", "if")
def b08_graph(F):
    c = F.dark((.04, .05, .09))
    c.new_path(); rrect(c, 260, 160, 1400, 720, 24); c.set_source_rgba(.08, .1, .18, .9); c.fill()
    font(c, 40); text(c, "CHRONOS VALUE IF PEOPLE GROW FOOD", 320, 240, C("ffd27a"))
    q = ramp(F.u, .5, F.D - .3); pts = [(340 + k * 60, 360 + (k * 7 % 23)) for k in range(12)]
    pts += [(340 + (12 + k) * 60, 360 + 480 * ease(min(1, k / 8))) for k in range(9)]
    n = max(2, int(len(pts) * q)); line(c, pts[:n], C("ff5a5a") if q > .55 else C("5aff8a"), 8)
    line(c, [(320, 850), (1620, 850)], (1, 1, 1, .3), 3)
    if q > .9: big_word(c, 1300, 800, "$0", "ff5a5a", fade_in(F.u, F.D - .5), size=110)


@S("c08_vance1")
def b08_holo(F):
    c = F.set("plaza", (1200, 760, 1.25), (1200, 760, 1.3))
    hologram(c, lambda c_: draw_char(c_, VANCE, 1250, 1100, 700, dict(face=0, expr="smug", mouth=F.talking(VANCE), ra=(2.0, .6)), F.t), 950, 350, 1550, 1110, F.t)
    c.new_path(); ell(c, 1250, 1110, 200, 26); fill(c, C("3a4050")); glow(c, 1250, 1100, 220, "7affe8", .35)
    F.ch(ZIA, 760, YF + 30, dict(face=1, expr="angry", look=(.6, -.8)))
    F.ch(LEO, 560, YF + 30, dict(face=1, expr="worried", look=(.6, -.8), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))


@S("c08_vance1", "ten")
def b08_offer(F):
    c = F.set("plaza", (900, 780, 1.9), (900, 780, 2.0))
    F.ch(ZIA, 1000, YF + 30, dict(face=1, expr="angry", look=(.6, -.8)))
    F.ch(LEO, 800, YF + 30, dict(face=1, expr="shock", look=(.6, -.8), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    glow(c, 1300, 500, 500, "7affe8", .25)
    c = F.screen(); panel(c, 1250, 120, [("CREDITS", "10,000,000", "ffd27a"), ("TOWER", "1", "ffd27a"), ("ROBOT ARMY", "YES", "ffd27a")], w=560, a=fade_in(F.u, .2))


@S("c08_leo2")
def b08_leo(F):
    c = F.set("plaza", cu(1150, YF + 30, 2.3), cu(1150, YF + 30, 2.4))
    F.ch(LEO, 1150, YF + 30, dict(face=1, expr="raised", look=(.7, -.5), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))


@S("c08_vance2")
def b08_vance2(F):
    c = F.set("office", cu(1300, YF, 2.1, 405), cu(1300, YF, 2.2, 405))
    F.ch(VANCE, 1300, YF, dict(face=-1, expr="smug", la=DOWN, ra=(1.4, 1.0)))


@S("c08_vance2", "wall.")
def b08_wall(F):
    c = F.set("plaza", (1200, 700, 1.0))
    c.rectangle(500, 380, 1400, 700); fill(c, C("3a3e48"))                                  # the wall
    for k in range(10): c.rectangle(500 + k * 140, 380, 6, 700); fill(c, (0, 0, 0, .25))
    line(c, [(500, 380), (1900, 380)], C("c8a040"), 10); font(c, 60); text(c, "CHRONOS FARM", 1200 - 220, 520, C("ffd27a"))
    c.new_path(); c.arc(1200, 300, 150, 0, 7); fill(c, C("4a9a3a"))                          # tree peeking over the wall
    for k in range(5): apple(c, 1110 + k * 45, 280 + (k % 2) * 40, 18)
    c = F.screen()
    if F.t > tw_("c08_vance2", "apple"): tag(c, 1400, 760, "1 APPLE = 1,000,000 CR", "ff5a5a", fade_in(F.t, tw_("c08_vance2", "apple")), size=44)
    if F.t > tw_("c08_vance2", "dream"): big_word(c, W / 2, 180, "EVERYONE ELSE: DREAM", "ffffff", fade_in(F.t, tw_("c08_vance2", "dream")), size=60)


@S("c08_n3")
def b08_no(F):
    c = F.set("plaza", (1150, 860, 1.9), (1150, 860, 2.0))
    F.ch(ZIA, 1300, YF + 30, dict(face=-1, expr="sad", look=(-.6, .3)))
    F.ch(LEO, 1020, YF + 30, dict(face=1, expr="sad" if F.t < tw_("c08_n3", "no.") else "determined", look=(.6, 0), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    c = F.screen()
    if F.t > tw_("c08_n3", "no."): big_word(c, W / 2, 230, "NO.", "c6ff4a", fade_in(F.t, tw_("c08_n3", "no.")), size=140)
