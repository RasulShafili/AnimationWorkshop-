"""frozen c09–c12: the chase + jump, Mia's hologram (the cost), planting in the plastic park, the apple + the one-trip machine."""
from tpl import *
from fcast import *
from sh_a import YF, talk_amt, cars_flow, mix_hex, _Voice, WARDEN_V
from sh_b import robo_arm

MIA_V = _Voice("MIAOLD")


def holo_mia(F_, x, yf, h=330, a=1., p=None):
    """old Mia as a projector hologram standing on the projector beam"""
    p = dict(p or {}); m = F_.talking(MIAOLD)
    if m: p["mouth"] = m
    p.setdefault("face", 0); p.setdefault("expr", "happy" if not m else "neutral")
    projector(F_.c, x, yf + 70, 1, F_.t)
    hologram(F_.c, lambda c_: draw_char(c_, MIAOLD, x, yf, h, p, F_.t), x - h * .45, yf - h * 1.1, x + h * .45, yf + 4, F_.t, a)


def stink(c, x, y, t, n=3):
    for k in range(n):
        pts = [(x + k * 40 + 14 * math.sin(t * 4 + j + k), y - j * 22) for j in range(6)]; line(c, pts, (.6, .75, .3, .7), 5)


# ================================================================ c09 the chase
@S("c09_n1")
def c09_button(F):
    c = F.set("office", cu(1420, YF, 2.6, 405), cu(1420, YF, 2.8, 405))
    press = ramp(F.u, .3, .6)
    F.ch(VANCE, 1360, YF, dict(face=1, expr="smug", look=(.8, .5), ra_to=(1475, 878 + 6 * press)))
    c.new_path(); c.arc(1478, 870, 18, math.pi, 0); fill(c, C("ff3a3a")); glow(c, 1478, 866, 60, "ff3a3a", .6 * press)


@S("c09_n1", "screen")
def c09_wanted(F):
    c = F.set("plaza", (1200, 640, 1.05), (1200, 640, 1.1))
    c.new_path(); rrect(c, 700, 160, 1000, 560, 16); fill(c, C("15151a")); c.new_path(); rrect(c, 720, 180, 960, 520, 10); fill(c, C("3a0c10"))
    a = .6 + .4 * (math.sin(F.t * 8) > 0); font(c, 90); text(c, "WANTED", 1200 - tw(c, "WANTED") / 2, 290, (1, .3 * a + .2, .3))
    draw_char(c, LEO, 1200, 650, 300, dict(face=0, expr="worried"), F.t)
    font(c, 40); text(c, "ANCIENT THIEF", 1200 - tw(c, "ANCIENT THIEF") / 2, 690, (1, 1, 1))
    for k in range(5): robot(c, 300 + k * 450, YF + 40, .6, F.t + k, face=0, eye="ff3a3a", arms=.2)


@S("c09_n1", "door")
def c09_doors(F):
    c = F.set("plaza", (1200, 860, 1.6))
    for k in range(4):
        x = 560 + k * 440; on = F.u > .2 + k * .25
        c.new_path(); rrect(c, x - 70, 760, 140, 60, 10); fill(c, C("ff3a3a") if on else C("3a4050"))
        if on: font(c, 30); text(c, "LOCKED", x - 58, 800, (1, 1, 1)); glow(c, x, 790, 120, "ff3a3a", .3)
    robot(c, 1200, YF + 40, 1., F.t, face=-1 + 2 * ramp(F.u, .6, 1.4), eye="ff3a3a", arms=.5)


@S("c09_n2")
def c09_kitchen(F):
    c = F.set("plaza", (1200, 860, 1.4), (1300, 860, 1.45))
    r = random.Random(2)
    for k in range(5): x = 400 + k * 380; food_printer(c, x, YF + 30, F.t + k, (F.t * .5 + k * .3) % 1)
    for k in range(10): smoke_x = 400 + (k % 5) * 380; c.new_path(); c.arc(smoke_x + 20 * math.sin(F.t + k), 600 - (F.t * 60 + k * 50) % 200, 30, 0, 7); c.set_source_rgba(1, 1, 1, .25); c.fill()
    walker(F, ZIA, 300, 2000, YF + 40, run=True, expr="determined")
    walker(F, LEO, 120, 1820, YF + 40, run=True, expr="shock", ra=(1.3, 1.3), hold={"ra": jar_hold(1.)})
    c = F.screen(); tag(c, 330, 200, "CLOUD KITCHEN", "ffd24a", fade_in(F.u, .1), size=40)


@S("c09_n2", "robot")
def c09_carwash(F):
    c = F.set("plaza", (1200, 860, 1.4))
    flying_car(c, 1200, 760, 1.6, 1, "3a8ad8", F.t)
    for sd in (-1, 1):
        x = 1200 + sd * 380; line(c, [(x, 300), (x, YF + 30)], C("9aa0aa"), 16)
        c.new_path(); c.arc(x - sd * 70, 700, 70, 0, 7); fill(c, C("e85a8a") if sd < 0 else C("5ad0e8"))
        for k in range(14): bx = x - sd * 120 - sd * random.Random(k).uniform(0, 200); by = 600 + random.Random(k * 3).uniform(0, 300); c.new_path(); c.arc(bx, by + 30 * math.sin(F.t * 9 + k), 9, 0, 7); c.set_source_rgba(.8, .95, 1, .7); c.fill()
    walker(F, ZIA, 500, 1900, YF + 40, run=True, expr="happy")
    walker(F, LEO, 300, 1700, YF + 40, run=True, expr="shock", ra=(1.3, 1.3), hold={"ra": jar_hold(1.)})
    c = F.screen(); tag(c, 330, 200, "ROBOT CAR WASH", "5ad0e8", fade_in(F.u, .1), size=40)


@S("c09_n2", "over")
def c09_train(F):
    c = F.set("city_dusk", (1200, 640, 1.2))
    for k in range(10): y = 300 + k * 90; xx = (k * 300 - F.t * 1800) % 2600 - 100; line(c, [(xx, y), (xx + 300, y)], (1, 1, 1, .25), 3)
    train(c, 2350, 900, 6, 1.1, 1)
    F.ch(ZIA, 1300, 824, walk_pose(F.t * 520, 1, 350, run=True, expr="determined"))
    F.ch(LEO, 1040, 824, walk_pose(F.t * 500, 1, 360, run=True, expr="shock", ra=(1.3, 1.3), hold={"ra": jar_hold(1.)}))
    c = F.screen(); panel(c, 1360, 40, [("TRAIN SPEED", "300 km/h", "ffd24a")], w=500)


@S("c09_n3")
def c09_bridge(F):
    c = F.set("bridge", (1450, 860, 1.25), (1500, 860, 1.3))
    F.ch(ZIA, 1700, 1082, dict(face=-1, expr="worried", look=(-1, 0)))
    F.ch(LEO, 1560, 1082, dict(face=-1, expr="shock", la=(1.2, .6), ra=(1.3, 1.3), hold={"ra": jar_hold(1.)}))
    for k in range(5): robot(c, 700 + k * 120 + 160 * F.p, 1082 - (k % 2) * 30, .6, F.t + k, face=1, arms=.8)


@S("c09_zia5")
def c09_trust(F):
    c = F.set("bridge", cu(1650, 1082, 2.4, 350), cu(1650, 1082, 2.6, 350))
    F.ch(ZIA, 1650, 1082, dict(face=-1, expr="determined", ra=(1.4, .3), la=DOWN))


@S("c09_n4")
def c09_jump(F):
    c = F.set("bridge", (1700, 900, 1.2), (1700, 1000, 1.2))
    q = ramp(F.u, .1, F.D)
    for ch, x0, d in ((ZIA, 1720, 0), (LEO, 1600, .12)):
        qq = clamp(q - d); x = x0 + 420 * qq; y = 1082 - 240 * math.sin(math.pi * min(qq * 1.4, 1)) + 900 * max(0, qq - .5) ** 2 * 4
        p = dict(face=1, expr="shock", la=(2.7, .3), ra=(2.7, .3), ll=(.6, 1.2), rl=(-.4, 1.0))
        if ch is LEO: p.update(ra=(2.4, .3), hold={"ra": jar_hold(1.)})
        F.ch(ch, x, y, p)
    c = F.screen(); big_word(c, W / 2, 200, "JUMP!", "ffffff", pulse(F.u, .3, .6), size=120)


@S("c09_n4", "fall")
def c09_fall(F):
    c = F.dark(C("e8b090"))
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C("6a7ad0")); g.add_color_stop_rgb(1, *C("f0c8a0")); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for k in range(14): x = 100 + k * 140; y = (k * 211 - F.t * 1400) % 1400 - 200; line(c, [(x, y), (x, y + 220)], (1, 1, 1, .5), 4)
    for k in range(6): cx = (k * 400) % 2100; cy = (k * 260 - F.t * 900) % 1500 - 200; c.new_path(); ell(c, cx, cy, 220, 60); fill(c, (1, .97, .95, .8))
    shake_ = 8 * math.sin(F.t * 30)
    draw_char(c, ZIA, 1080, 640 + shake_, 330, dict(face=0, expr="happy", la=(2.8, .5), ra=(2.8, .5), ll=(.4, .6), rl=(-.4, .6)), F.t)
    draw_char(c, LEO, 820, 660 - shake_, 340, dict(face=0, expr="shock", la=(2.8, .5), ra=(2.6, .3), ll=(.3, .8), rl=(-.5, .5), hold={"ra": jar_hold(1.)}), F.t)
    big_word(c, W / 2, 180, "1... 2... 3...", "ffffff", fade_in(F.u, .2), size=80)


@S("c09_n4", "land")
def c09_drone(F):
    c = F.set("city_dusk", (1200, 640, 1.15))
    dx = 820 + 260 * F.p; dy = 760 + 12 * math.sin(F.t * 3)
    garbage_drone(c, dx, dy, 1.6, F.t)
    F.ch(LEO, dx - 90, dy - 70, dict(face=0, expr="tired" if F.t < tw_("c09_n4", "alive.") else "happy", kneel=1, la=(2.6, .4), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    F.ch(ZIA, dx + 100, dy - 70, dict(face=0, expr="happy", kneel=1, la=(2.6, .3)))
    stink(c, dx - 160, dy - 260, F.t); stink(c, dx + 140, dy - 260, F.t)
    garbage_drone(c, dx, dy, 1.6, F.t, load=0) if False else None
    c = F.screen()
    if F.t > tw_("c09_n4", "smells"): tag(c, 330, 220, "SMELL: 10/10 BAD", "a8d040", fade_in(F.t, tw_("c09_n4", "smells")), size=40)
    if F.t > tw_("c09_n4", "alive."): big_word(c, 1450, 260, "ALIVE ✓", "c6ff4a", fade_in(F.t, tw_("c09_n4", "alive.")), size=80)


# ================================================================ c10 the cost
@S("c10_n1")
def c10_edge(F):
    c = F.set("city_dusk", (1200, 640, 1.0), (1150, 660, 1.05))
    q = ramp(F.u, 0, F.D); dx = lerp(400, 1700, q); dy = 600 + 260 * q
    garbage_drone(c, dx, dy, .7, F.t)
    c = F.screen(); tag(c, 330, 200, "CITY EDGE", "ffd24a", fade_in(F.u, .3), size=40)


@S("c10_n1", "sign.")
def c10_sign(F):
    c = F.set("hideout", (1200, 165, 2.6), (1200, 165, 2.8))
    from fsets import _sign
    c.save(); c.translate(0, 0); _sign(c, 900, 120, 600, 90, "DR. MIA HART - CRYO LAB", "8a8478", "2a2622", 36)
    for k in range(5): line(c, [(920 + k * 120, 125), (960 + k * 120, 205)], (.35, .3, .25, .4), 3)       # scratches
    c.restore()
    c = F.screen()
    if F.t > tw_("c10_n1", "hart."): big_word(c, W / 2, 900, "...HART?", "ffd24a", fade_in(F.t, tw_("c10_n1", "hart.")), size=80)


@S("c10_n2")
def c10_projector(F):
    c = F.set("hideout", (1200, 800, 1.35), (1200, 800, 1.42))
    on = ramp(F.t, tw_("c10_n2", "hologram"), tw_("c10_n2", "hologram") + .6)
    if on > 0: holo_mia(F, 1250, YF - 60, 330, on)
    else: projector(c, 1250, YF + 10, 0, F.t)
    F.ch(LEO, 900, YF, dict(face=1, expr="shock", ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    F.ch(ZIA, 700, YF, dict(face=1, expr="worried"))


@S("c10_n2", "grey")
def c10_face(F):
    c = F.set("hideout", cu(1250, YF - 60, 2.4, 330), cu(1250, YF - 60, 2.6, 330))
    holo_mia(F, 1250, YF - 60, 330, 1, dict(expr="happy"))
    c = F.screen()
    if F.t > tw_("c10_n2", "mia."): name_card(c, 80, 60, "MIA", "your little sister. 90 years old.", "ff8ac0", fade_in(F.t, tw_("c10_n2", "mia.")))


@S("c10_miaold1")
def c10_mia1(F):
    c = F.set("hideout", cu(1250, YF - 60, 2.3, 330), cu(1250, YF - 60, 2.45, 330))
    holo_mia(F, 1250, YF - 60, 330, 1, dict(expr="sad"))


@S("c10_miaold1", "seat")
def c10_table(F):
    c = F.set("kitchen", (1200, 820, 1.4), (1200, 820, 1.45))
    sit_side(F, MIA18, 880, YF, 1, hands_on=990, p=dict(expr="sad", look=(.6, -.1)))
    table_between(F, 980, 1400, YF)
    on_table(c, 1090, YF, "plate"); on_table(c, 1300, YF, "plate"); on_table(c, 1195, YF, "cup", t=F.t)
    chair_side(c, 1500, YF, -1, seat=.2 * 360, col="5a6a8a")                            # Leo's empty chair, always set
    tint(F, (.55, .42, .25), .3)
    c = F.screen(); tag(c, 1380, 240, "LEO'S SEAT", "ffd24a", fade_in(F.u, .3), size=40)
    stamp(c, "EVERY DINNER. 80 YEARS.", fade_in(F.u, .2), "ffd24a")


@S("c10_miaold2")
def c10_mom(F):
    c = F.set("lab", (1200, 780, 1.4), (1200, 780, 1.45))
    pod(c, 1200, YF, .95, t=F.t, frost_a=.55, mist=.4, lit="7ad0ff", inside=lambda c_: draw_char(c_, LEO, 1200, YF - 100, 320, dict(face=0, expr="tired", blink=1), F.t))
    F.ch(MOMF_OLD, 1450, YF, dict(face=-1, expr="sad", la_to=(1325, YF - 330), ra_to=(1330, YF - 260)))
    tint(F, (.55, .42, .25), .3)
    c = F.screen(); tag(c, 330, 230, "MOM · NEVER STOPPED", "ff8ac0", fade_in(F.u, .3), size=40)


@S("c10_miaold2", "late.")
def c10_mia2(F):
    c = F.set("hideout", cu(1250, YF - 60, 2.3, 330), cu(1250, YF - 60, 2.5, 330))
    holo_mia(F, 1250, YF - 60, 330, 1, dict(expr="happy"))
    c = F.screen()
    if F.t > tw_("c10_miaold2", "plant"): big_word(c, 520, 300, "PLANT MY SEEDS.", "c6ff4a", fade_in(F.t, tw_("c10_miaold2", "plant")), size=70)


@S("c10_n3")
def c10_sad(F):
    c = F.set("hideout", (1150, 900, 1.8), (1150, 900, 1.95))
    F.ch(LEO, 1100, YF, dict(face=1, expr="sad", floor=1, ra_to=(1180, YF - 80), la_to=(1150, YF - 70)))
    seed_jar(c, 1175, YF - 50, .55, .2, label=False)
    F.ch(ZIA, 1300, YF, dict(face=-1, expr="sad", floor=1))
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .05, .25); c.fill()


@S("c10_n3", "zia")
def c10_quiet(F):
    c = F.set("hideout", (1300, 860, 1.5), (1300, 860, 1.42))
    F.ch(LEO, 1150, YF, dict(face=1, expr="sad", floor=1))
    F.ch(ZIA, 1290, YF, dict(face=-1, expr="sad", floor=1))
    projector(c, 1600, YF + 10, 0, F.t)
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .05, .3); c.fill()


# ================================================================ c11 planting
def crowd_hands(F_, x0, x1, yf, h=330, seed=5, alpha=1.):
    """a line of people holding hands (front view, arms out to the neighbours)"""
    n = int((x1 - x0) / (.42 * h)) + 1
    for k in range(n):
        x = x0 + k * .42 * h; ch = extra(seed * 13 + k, h * random.Random(seed + k).uniform(.94, 1.04))
        F_.ch(ch, x, yf, dict(face=0, expr="determined" if k % 3 else "neutral", la=(1.45, .1), ra=(1.45, .1)), alpha=alpha)


@S("c11_n1")
def c11_walk(F):
    c = F.set("plastic_park", (1200, 800, 1.2), (1250, 800, 1.25))
    walker(F, LEO, 400, 1200, YF + 40, t1=F.D * .9, expr="determined", ra=(1.0, 1.0), hold={"ra": lambda c_, hp, a: shovel(c_, hp, -.35, 1.)})
    walker(F, ZIA, 220, 1000, YF + 40, t1=F.D * .9, expr="determined")
    c = F.screen(); tag(c, 330, 200, "BIGGEST PARK IN THE CITY", "ffd24a", fade_in(F.u, .2), size=36)


@S("c11_n2")
def c11_hack(F):
    c = F.set("plastic_park", (1200, 800, 1.3))
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .45); c.fill()
    for k in range(6):
        x, y = 160 + (k % 3) * 560, 140 + (k // 3) * 360; on = F.u > .2 + k * .15
        c.new_path(); rrect(c, x, y, 500, 300, 12); fill(c, C("15151a"))
        if on: c.rectangle(x + 12, y + 12, 476, 276); fill(c, C("3a6a3a")); draw_char(c, LEO, x + 250, y + 280, 220, dict(face=0, expr="determined"), F.t)
        if on: c.new_path(); rrect(c, x + 20, y + 20, 90, 34, 6); fill(c, C("d83a3a")); font(c, 22); text(c, "LIVE", x + 36, y + 45, (1, 1, 1))
    panel(c, 1340, 860, [("WATCHING", counter_val(F.t, F.t - F.u + .3, F.t - F.u + F.D, 0, 10000000), "ff5a5a")], w=520)


@S("c11_n2", "dig")
def c11_dig(F):
    c = F.set("plastic_park", (1200, 950, 2.0), (1200, 950, 2.1))
    q = ramp(F.u, 0, F.D * .6)
    c.new_path(); ell(c, 1300, YF + 60, 160 * q + 20, 40 * q + 6); fill(c, C("4a3424"))           # real dirt under the plastic
    for k in range(int(6 * q)): c.new_path(); c.move_to(1150 + k * 50, YF + 40); c.line_to(1170 + k * 50, YF + 10 - 20 * (k % 2)); c.line_to(1190 + k * 50, YF + 40); fill(c, C("5ae07a"))
    dig = math.sin(F.t * 5)
    F.ch(LEO, 1120, YF + 50, dict(face=1, expr="determined", lean=.2 + .1 * dig, ra_to=(1210, YF - 160 + 30 * dig), la_to=(1180, YF - 110 + 30 * dig),
                                  hold={"ra": lambda c_, hp, a: shovel(c_, hp, -.55 + .1 * dig, 1.)}))
    c = F.screen()
    if F.t > tw_("c11_n2", "real"): tag(c, 1300, 200, "REAL DIRT ✓", "c6ff4a", fade_in(F.t, tw_("c11_n2", "real")), size=40)


@S("c11_n2", "plant")
def c11_seeds(F):
    c = F.dark(C("4a3424"))
    r = random.Random(6)
    for k in range(200): c.new_path(); c.arc(r.uniform(0, W), r.uniform(0, H), r.uniform(4, 14), 0, 7); fill(c, mix(C("4a3424"), C("2a1a10"), r.random()))
    for k in range(5):
        x = 400 + k * 280; t0 = .2 + k * .45
        c.new_path(); ell(c, x, 640, 46, 18); fill(c, C("24160c"))                         # holes
        if F.u > t0 + .25: c.new_path(); ell(c, x, 636, 12, 8); fill(c, C(["5a3a24", "2a2a30", "e8d070", "c83a3a", "5a3a24"][k]))
    k = min(4, max(0, int((F.u - .2) / .45))); jx = 400 + k * 280 + 30
    c.save(); c.translate(jx, 380); c.rotate(2.4); seed_jar(c, 0, 0, 1.4, .2, label=False); c.restore()
    for j in range(3):
        q = ((F.u * 3 + j / 3) % 1); c.new_path(); ell(c, jx - 30, 420 + 210 * q, 9, 6); fill(c, C("5a3a24"))
    tag(c, 330, 160, "ONE BY ONE", "c6ff4a", fade_in(F.u, .1), size=40)


@S("c11_n3")
def c11_robots(F):
    c = F.set("plastic_park", (1200, 800, 1.15))
    for k in range(7):
        rx = 2500 - 500 * ramp(F.u, 0, 1.5) + k * 110; robot(c, rx, YF + 40 - (k % 2) * 30, .65, F.t + k, face=-1, eye="ff3a3a", arms=.7)
    F.ch(LEO, 600, YF + 40, dict(face=1, expr="worried", kneel=1))
    F.ch(ZIA, 780, YF + 40, dict(face=1, expr="angry"))


@S("c11_n3", "between")
def c11_crowd(F):
    c = F.set("plastic_park", (1200, 820, 1.1), (1200, 820, 1.15))
    for k in range(5): robot(c, 1950 + k * 100, YF + 10 - (k % 2) * 30, .6, F.t + k, face=-1, eye="ff3a3a", arms=.3)
    q = ramp(F.u, .1, 1.4)
    crowd_hands(F, 700, 1800, YF - 10, 300, seed=7, alpha=1)
    crowd_hands(F, 820, 1700, YF + 70, 320, seed=9, alpha=q)
    F.ch(LEO, 420, YF + 60, dict(face=1, expr="shock", kneel=1))
    c = F.screen()
    if F.t > tw_("c11_n3", "thousands"): tag(c, 330, 200, "THOUSANDS OF PEOPLE", "ffd24a", fade_in(F.t, tw_("c11_n3", "thousands")), size=40)


@S("c11_vance3")
def c11_vance(F):
    c = F.set("office", cu(1300, YF, 2.3, 405), cu(1300, YF, 2.5, 405)); shake(F, 6)
    F.ch(VANCE, 1300, YF, dict(face=0, expr="angry", la=(1.6, .3), ra=(2.6, .4)))


@S("c11_war2")
def c11_error(F):
    c = F.set("plastic_park", (1100, 850, 2.1))
    robot(c, 1100, YF + 40, 1.0, F.t, face=0, eye="ffd24a", arms=0, scan=1)
    c = F.screen(); callout(c, (1000, 380), [(330, 250, "ERROR"), (330, 330, "TOO MANY HUMANS")], fade_in(F.u, .2))


@S("c11_n4")
def c11_sprout(F):
    c = F.set("plastic_park", (1200, 1120, 2.6), (1200, 1105, 2.8))
    c.new_path(); ell(c, 1200, YF + 60, 200, 46); fill(c, C("4a3424"))
    g = ramp(F.t, tw_("c11_n4", "something"), tw_("c11_n4", "sunflower.") + .2)
    sprout(c, 1200, YF + 60, g * .5, 1., F.t)
    c = F.screen(); stamp(c, "3 DAYS LATER", 1, "c6ff4a")
    if F.t > tw_("c11_n4", "first"): big_word(c, W / 2, 260, "FIRST PLANT IN 300 YEARS", "c6ff4a", fade_in(F.t, tw_("c11_n4", "first")), size=60)


@S("c11_n4", "cry")
def c11_sunflower(F):
    c = F.set("plastic_park", (1200, 820, 1.3), (1200, 820, 1.35))
    c.new_path(); ell(c, 1200, YF + 60, 220, 50); fill(c, C("4a3424"))
    sprout(c, 1200, YF + 60, .6 + .4 * ramp(F.u, 0, 1.5), 1.6, F.t)
    for k, x in enumerate((700, 860, 1540, 1700)):
        ch = extra(30 + k, 330); hd = F.ch(ch, x, YF + 50, dict(face=1 if x < 1200 else -1, expr="sad" if k % 2 else "happy", la=(2.4, .4) if k == 1 else DOWN))
        if k % 2 == 0: tears(c, hd["head"], hd["R"], F.t)
    c = F.screen()
    if F.t > tw_("c11_n4", "gone"): panel(c, 1240, 60, [("CHRONOS STOCK", "$0", "ff5a5a")], w=560, a=fade_in(F.t, tw_("c11_n4", "gone")))


# ================================================================ c12 the ending
@S("c12_n1")
def c12_apple(F):
    c = F.set("plastic_park", (1200, 800, 1.5), (1200, 800, 1.55))
    c.new_path(); c.rectangle(0, YF - 20, W * 2, 400); fill(c, C("4a8a3a"))                    # real grass now
    line(c, [(1200, YF + 40), (1200, YF - 300)], C("6a4a2a"), 40)
    c.new_path(); c.arc(1200, YF - 430, 260, 0, 7); fill(c, C("3a8a3a")); c.new_path(); c.arc(1080, YF - 380, 150, 0, 7); fill(c, C("4a9a44"))
    for k in range(8): apple(c, 1060 + (k * 47) % 300, YF - 520 + (k * 71) % 220, 18)
    bite = ramp(F.t, tw_("c12_n1", "bite"), tw_("c12_n1", "bite") + .4)
    F.ch(LEO, 940, YF + 40, dict(face=1, expr="happy", ra_to=(1010, YF + 40 - 300)))
    apple(c, 1020, YF + 40 - 285, 24, bite)
    F.ch(ZIA, 1450, YF + 40, dict(face=-1, expr="happy", la_to=(1385, YF + 40 - 290)))
    apple(c, 1375, YF + 40 - 280, 22, ramp(F.t, tw_("c12_n1", "zia"), tw_("c12_n1", "zia") + .6))
    c = F.screen(); stamp(c, "ONE YEAR LATER", 1, "c6ff4a")


@S("c12_n1", "face")
def c12_face(F):
    c = F.set("plastic_park", cu(1250, YF + 40, 2.6, 350), cu(1250, YF + 40, 2.75, 350))
    F.ch(ZIA, 1250, YF + 40, dict(face=0, expr="shock", la_to=(1310, YF + 40 - 260)))
    apple(c, 1320, YF + 40 - 248, 26, 1)
    c = F.screen(); tag(c, 330, 220, "COLORS EXIST?!", "ff8ac0", fade_in(F.u, .3), size=44)


@S("c12_zia6")
def c12_zia(F):
    c = F.set("plastic_park", cu(1250, YF + 40, 2.3, 350), cu(1250, YF + 40, 2.4, 350))
    F.ch(ZIA, 1250, YF + 40, dict(face=-1, expr="happy", ra=(2.3, .4), la_to=(1180, YF + 40 - 220)))
    apple(c, 1172, YF + 40 - 208, 24, 1)


@S("c12_n2")
def c12_famous(F):
    def scene(cc):
        cc.rectangle(0, 1000, 2400, 400); cc.set_source_rgb(*C("4a8a3a")); cc.fill()
        for k in range(9): x = 200 + k * 260; line(cc, [(x, 1010), (x, 700)], C("6a4a2a"), 26); cc.new_path(); cc.arc(x, 640, 130, 0, 7); cc.set_source_rgb(*C("3a8a3a")); cc.fill()
        draw_char(cc, LEO, 1200, 1040, 420, dict(face=0, expr="happy", ra=(2.6, .4)), F.t)
    news(F, "city3026", scene, "THE BOY WHO BROUGHT BACK THE TREES", "Year 3027 · 9,000 new parks", (1200, 760, 1.0), col="3a9a4a")


@S("c12_n2", "night,")
def c12_night(F):
    c = F.set("hideout", (1200, 800, 1.4), (1200, 800, 1.45))
    holo_mia(F, 1300, YF - 60, 330, 1, dict(expr="happy"))
    F.ch(LEO, 1000, YF, dict(face=1, expr="sad", floor=1))
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .08, .35); c.fill()
    if F.t > tw_("c12_n2", "new."): tag(c, 1400, 220, "NEW MESSAGE", "9ae8ff", .6 + .4 * math.sin(F.t * 8), size=40)


@S("c12_miaold3")
def c12_mia(F):
    c = F.set("hideout", cu(1250, YF - 60, 2.3, 330), cu(1250, YF - 60, 2.5, 330))
    holo_mia(F, 1250, YF - 60, 330, 1, dict(expr="neutral"))
    c = F.screen()
    if F.t > tw_("c12_miaold3", "once."): big_word(c, 520, 300, "ONLY ONCE.", "ff5a5a", fade_in(F.t, tw_("c12_miaold3", "once.")), size=80)


@S("c12_miaold3", "never")
def c12_leo(F):
    c = F.set("hideout", cu(1100, YF, 2.4), cu(1100, YF, 2.6))
    F.ch(LEO, 1100, YF, dict(face=1, expr="shock", look=(.7, -.2)))
    c = F.screen(); big_word(c, 1450, 300, "NEVER TESTED.", "ff5a5a", fade_in(F.u, .2), size=70)


@S("c12_n3")
def c12_door(F):
    c = F.set("hideout", (1200, 720, 1.3), (1200, 720, 1.5))
    op = ramp(F.u, .2, 1.8)
    c.new_path(); c.rectangle(900, 360, 600, YF - 360); fill(c, C("0a0c12"))
    pod(c, 1200, YF, .9, t=F.t, lit="ff8ac0", label="POD 8", screen=("ONE TRIP", "NOT TESTED"))
    glow(c, 1200, 700, 400, "ff8ac0", .15 * op)
    for sd in (-1, 1): c.rectangle(1200 + sd * 300 * op - (300 if sd < 0 else 0), 360, 300, YF - 360); fill(c, C("5a5048"))
    F.ch(LEO, 700, YF, dict(face=1, expr="shock"))


@S("c12_n3", "date,")
def c12_date(F):
    c = F.dark((.03, .02, .05))
    on = math.sin(F.u * 5) > -.75
    c.new_path(); rrect(c, 460, 280, 1000, 380, 30); fill(c, C("15151a")); c.new_path(); rrect(c, 490, 310, 940, 320, 20); fill(c, C("1a0c14"))
    font(c, 40); text(c, "DESTINATION", 560, 390, C("ff8ac0"))
    if on: font(c, 110); text(c, "DEC 3, 2026", 560, 540, C("ff8ac0")); glow(c, 960, 500, 400, "ff8ac0", .15)
    font(c, 30); text(c, "TRIPS LEFT: 1", 560, 600, (1, 1, 1))


@S("c12_n3", "would")
def c12_choice(F):
    c = F.dark((.03, .03, .06)); w = (W - 10) / 2
    mini_scene(c, 0, 0, w, H, "kitchen", lambda cc: (draw_char(cc, MOMF, 1000, 1120, 385, dict(face=1, expr="sad"), F.t), draw_char(cc, MIA, 1250, 1120, 240, dict(face=-1, expr="sad"), F.t)), (1120, 860, 3.0))
    mini_scene(c, w + 10, 0, w, H, "plastic_park", lambda cc: (sprout(cc, 1100, 1160, 1., 1.6, F.t), draw_char(cc, ZIA, 1350, 1160, 350, dict(face=-1, expr="happy"), F.t)), (1220, 880, 3.0))
    c.rectangle(w, 0, 10, H); fill(c, (1, 1, 1))
    big_word(c, w / 2, 160, "GO BACK?", "ff8ac0", fade_in(F.u, .3), size=80); big_word(c, w + 10 + w / 2, 160, "STAY?", "c6ff4a", fade_in(F.u, .8), size=80)
    if F.t > tw_("c12_n3", "comments."): big_word(c, W / 2, 430, "TELL US IN THE COMMENTS", "ffffff", fade_in(F.t, tw_("c12_n3", "comments.")), size=60)
