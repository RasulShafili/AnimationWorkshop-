"""frozen c01–c04: cold open on the light bridge, 2026 family + seed jar, the lab accident, the 1,000-year time-lapse."""
from tpl import *
from fcast import *
from fcast import lightning as _l0
YF = 1120                                    # standing floor line for interiors


class _Voice:                                # robots/holograms that talk but are not Ch rigs
    def __init__(s, name): s.name = name


WARDEN_V = _Voice("WARDEN")


def talk_amt(F_, who):
    m = F_.talking(who); return {"open": 1., "small": .5}.get(m, 0.)


def cars_flow(c, t, y0=500, n=7, seed=1, s=.6, span=2600):
    """sharp flying cars crossing the frame in lanes (both directions)"""
    r = random.Random(seed)
    for k in range(n):
        f = 1 if k % 2 else -1; v = r.uniform(180, 320); y = y0 + r.uniform(-140, 260); ph = r.uniform(0, span)
        x = (ph + f * v * t) % span - 100
        flying_car(c, x, y, s * r.uniform(.8, 1.1), f, r.choice(("e85a4a", "3a8ad8", "f0c040", "eef2f6", "8a5ad8")), t)


def jar_in(F_, ch, x, yf, p, glow_a=0., h=None):
    """character holding the seed jar in the front hand at chest height"""
    h = h or ch.h; f = p.get("face", 1); hx, hy = x + (f or 1) * .2 * h, yf - .55 * h
    p = dict(p); p.setdefault("ra_to", (hx, hy))
    r = F_.ch(ch, x, yf, p, h); seed_jar(F_.c, hx, hy + 30 * h / 360, .5 * h / 360, glow_a, label=False); return r


# ================================================================ c01 cold open (3026)
@shot(None, 0, 0.)
def a01_city(F):
    c = F.set("city_dusk", (1200, 640, 1.0), (1200, 600, 1.1))
    cars_flow(c, F.t, 520, 8, 1, .55)
    train(c, -300 + 900 * F.u, 760, 4, .5, 1)
    c = F.screen(); stamp(c, "YEAR 3026", fade_in(F.u, .2))


@S("c01_n1", "running")
def a01_run(F):
    x0, x1 = 250, 1250
    c = F.set("bridge", (650, 860, 1.3), (850, 860, 1.4))
    cars_flow(c, F.t, 1220, 5, 4, .5)
    walker(F, LEO, x0, x1, 1082, run=True, expr="determined", ra=(1.3, 1.3), hold={"ra": jar_hold(1., .6)})
    c = F.screen(); tag(c, 1500, 160, "200 FLOORS UP", "ffd24a", fade_in(F.u, .4), size=40)


@S("c01_n2")
def a01_chase(F):
    c = F.set("bridge", (900, 820, 1.0), (980, 820, 1.05))
    lx = 1000 + 120 * F.u
    walker(F, ZIA, 850 + 120 * F.u - 30, 850 + 120 * F.u, 1082, run=True, expr="determined")
    walker(F, LEO, lx - 60, lx, 1082, run=True, expr="shock", look=(-1, 0))
    for k in range(6):
        rx = 140 + k * 95 + 140 * F.u + 20 * math.sin(F.t * 2 + k); robot(c, rx, 1082 - (k % 2) * 30, .55 + .05 * (k % 3), F.t + k, face=1, arms=.8)
    c = F.screen(); tag(c, 300, 170, "CHRONOS SECURITY x6", "ff5a5a", fade_in(F.u, .3), size=36)


@S("c01_n2", "jar")
def a01_jar(F):
    c = F.dark((.05, .06, .1))
    glow(c, W / 2, H / 2, 600, "c6ff4a", .18)
    seed_jar(c, W / 2, 820 + 6 * math.sin(F.t * 9), 3.4 * (1 + .04 * F.p), .9)
    if F.t > tw_("c01_n2", "most"): big_word(c, W / 2, 200, "MOST VALUABLE THING ON EARTH", "ffd24a", fade_in(F.t, tw_("c01_n2", "most")), size=64)
    if F.t > tw_("c01_n2", "sister's"): tag(c, 1480, 520, "SCHOOL PROJECT", "c6ff4a", fade_in(F.t, tw_("c01_n2", "sister's")))


@S("c01_war1")
def a01_warden(F):
    c = F.set("bridge", (700, 820, 2.0), (700, 830, 2.15))
    robot(c, 700, 1082, 1.0, F.t, face=-.2, eye=mix_hex("ff3a3a", "ffb0a0", talk_amt(F, WARDEN_V)), arms=.4 + .3 * talk_amt(F, WARDEN_V))
    for k in range(2): robot(c, 380 - k * 200, 1060, .8, F.t + k, face=.5, arms=.3)
    c = F.screen(); name_card(c, 80, 60, "WARDEN UNIT", "Chronos city security", "ff5a5a", fade_in(F.u, .1) * (1 - ramp(F.u, 2.4, 2.8)))


def mix_hex(a, b, q):
    x = mix(C(a), C(b), q); return "%02x%02x%02x" % tuple(int(v * 255) for v in x)


@S("c01_zia1")
def a01_zia(F):
    c = F.set("bridge", cu(1300, 1082, 2.3, 350), cu(1300, 1082, 2.4, 350))
    F.ch(ZIA, 1300, 1082, dict(face=-1, expr="angry", la=(2.6, .3), ra=(.9, 1.2)))
    c = F.screen(); name_card(c, 80, 60, "ZIA", "ruin diver. knows every shortcut.", "2ad0c8", fade_in(F.u, .1) * (1 - ramp(F.u, 2.2, 2.6)))


@S("c01_n3")
def a01_edge(F):
    c = F.set("bridge", (1600, 860, 1.4), (1640, 900, 1.55))
    F.ch(LEO, 1700, 1082, dict(face=1, expr="shock", look=(.6, .8), lean=-.08, la=(1.2, .6), ra_to=(1760, 900)))
    seed_jar(c, 1760, 930, .45, .5, label=False)
    F.ch(ZIA, 1560, 1082, dict(face=1, expr="worried", look=(.8, .6)))


@S("c01_n3", "nothing")
def a01_drop(F):
    """looking straight down: towers converge to a vanishing point, car lanes and clouds far below"""
    c = F.dark(C("c89a80")); z = 1 + .12 * F.p; vx, vy = W / 2, H / 2 + 40
    g = cairo.RadialGradient(vx, vy, 0, vx, vy, 900); g.add_color_stop_rgb(0, *C("3a3050")); g.add_color_stop_rgb(1, *C("e8b090")); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    r = random.Random(7)
    for k in range(22):
        a0 = k / 22 * 2 * math.pi + r.uniform(-.08, .08); da = r.uniform(.12, .2); R0 = 900 * z; R1 = r.uniform(90, 200) * z
        col = mix(C(r.choice(("6a7aa8", "8a9ac0", "4a5888", "c8a870"))), (0, 0, 0), .15)
        pts = [(vx + math.cos(a0) * R0, vy + math.sin(a0) * R0), (vx + math.cos(a0 + da) * R0, vy + math.sin(a0 + da) * R0), (vx + math.cos(a0 + da) * R1, vy + math.sin(a0 + da) * R1), (vx + math.cos(a0) * R1, vy + math.sin(a0) * R1)]
        c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); fill(c, col)
        for j in range(6):
            q = .25 + j * .12; rr = R1 + (R0 - R1) * q
            line(c, [(vx + math.cos(a0 + .02) * rr, vy + math.sin(a0 + .02) * rr), (vx + math.cos(a0 + da - .02) * rr, vy + math.sin(a0 + da - .02) * rr)], (1, .9, .6, .5), 3)
    for k in range(40):
        a = r.uniform(0, 2 * math.pi); rr = (r.uniform(20, 90) + 40 * F.t) % 90 * z; c.new_path(); c.arc(vx + math.cos(a) * rr, vy + math.sin(a) * rr, 2.5, 0, 7); fill(c, C("fff0c0") if k % 2 else C("ff7a6a"))
    for k in range(8):
        a = k * .8 + F.t * .2; rr = (260 + k * 50) * z; c.new_path(); ell(c, vx + math.cos(a) * rr, vy + math.sin(a) * rr * .8, 170, 60); fill(c, (1, .97, .95, .55))
    tag(c, W / 2 - 160, 160, "DOWN: 800 m", "ff5a5a", fade_in(F.u, .3), size=40)


@S("c01_n3", "one")
def a01_flashback(F):
    c = F.set("street", (1150, 840, 1.4), (1250, 840, 1.45))
    walker(F, LEO, 700, 1500, YF, run=True, expr="worried", la=(1.0, 1.2))
    tint(F, (.55, .42, .25), .28)
    c = F.screen(); stamp(c, "1,000 YEARS EARLIER", 1, "ffd24a"); tag(c, 1450, 260, "LATE AGAIN", "ff5a5a", fade_in(F.u, .8))


@S("c01_n3", "how")
def a01_title(F):
    c = F.set("lab", (1200, 760, 1.35), (1200, 760, 1.45))
    pod(c, 1200, YF, 1.0, frost_a=.8, mist=.3, t=F.t, inside=lambda c_: draw_char(c_, LEO, 1200, YF - 105, 330, dict(face=0, expr="tired", blink=1), F.t), screen=("YEAR 2026", "SLEEP: ON"))
    c = F.screen(); big_word(c, W / 2, 190, "FROZEN FOR 1,000 YEARS?", "9ae8ff", fade_in(F.u, .3), size=86)


# ================================================================ c02 2026
@S("c02_n1")
def a02_late(F):
    c = F.set("school_gate", (1200, 800, 1.2), (1260, 800, 1.25))
    walker(F, LEO, 300, 1400, YF, run=True, expr="worried", t1=F.D * .8)
    c = F.screen(); stamp(c, "YEAR 2026", 1, "ffd24a")
    if F.t > tw_("c02_n1", "fourteen"): panel(c, 1340, 40, [("TIMES LATE", counter_val(F.t, tw_("c02_n1", "fourteen"), tw_("c02_n1", "late") + 1, 0, 1284), "ff5a5a")], w=520)


@S("c02_n1", "school,")
def a02_tags(F):
    c = F.set("kitchen", (1200, 780, 1.25), (1200, 780, 1.3))
    sit_side(F, MOMF, 900, YF, 1, hands_on=1000, p=dict(expr="bored", look=(.3, -.2)))
    sit_side(F, MIA, 1480, YF, -1, h=240, p=dict(expr="bored", look=(-.3, -.2)))
    table_between(F, 990, 1400, YF)
    on_table(c, 1090, YF, "plate"); on_table(c, 1300, YF, "plate"); on_table(c, 1195, YF, "cup", t=F.t)
    c = F.screen(); tag(c, 1500, 160, "DINNER: 7:00 · NOW: 7:48", "ffd24a", fade_in(F.u, .2), size=34)
    c = F.screen(); ticks(c, F, "c02_n1", [("school,", "SCHOOL: LATE"), ("dinner,", "DINNER: LATE"), ("birthdays.", "BIRTHDAYS: LATE")], 300, 260, col="ff8a5a")


@S("c02_n1", "never")
def a02_leo(F):
    c = F.set("bedroom", cu(1200, YF, 2.3), cu(1200, YF, 2.45))
    F.ch(LEO, 1200, YF, dict(face=0, expr="smug", la=HIPS if False else DOWN, ra_to=(1270, YF - .78 * 360)))
    c = F.screen(); name_card(c, 80, 60, "LEO (YOU)", "14. has never been early.", "ffb340", fade_in(F.u, .1))


@S("c02_n2")
def a02_mom(F):
    c = F.set("lab", (1200, 780, 1.5), (1150, 780, 1.6))
    pod(c, 1200, YF, .95, t=F.t, screen=("POD 7", "TEST: NO"), lit="ffd24a")
    F.ch(MOMF, 1450, YF, dict(face=-1, expr="neutral", look=(-.8, -.3), ra_to=(1330, YF - 240)))
    c = F.screen(); name_card(c, 80, 60, "MOM", "builds sleeping pods for astronauts", "e8ecf2", fade_in(F.u, .1) * (1 - ramp(F.u, 3, 3.4)))


@S("c02_n2", "mars.")
def a02_mars(F):
    c = F.dark((.02, .02, .06))
    r = random.Random(3)
    for k in range(120): c.new_path(); c.arc(r.uniform(0, W), r.uniform(0, H), r.uniform(.8, 2.4), 0, 7); fill(c, (1, 1, 1, r.uniform(.3, .9)))
    c.new_path(); c.arc(1500, 560, 320, 0, 7); fill(c, C("c8603a"))
    for k in range(7): c.new_path(); c.arc(1500 + r.uniform(-220, 220), 560 + r.uniform(-220, 220), r.uniform(20, 50), 0, 7); fill(c, C("a8482a"))
    sx = 300 + 500 * F.p; c.save(); c.translate(sx, 600); c.new_path(); rrect(c, -160, -40, 320, 80, 40); fill(c, C("e8ecf2"))
    for k in range(4): c.new_path(); rrect(c, -130 + k * 70, -22, 50, 44, 18); fill(c, C("9ad0e8"))
    c.new_path(); c.move_to(-160, 0); c.line_to(-230 - 20 * math.sin(F.t * 20), -14); c.line_to(-230 - 20 * math.sin(F.t * 20), 14); fill(c, C("ffb040")); c.restore()
    panel(c, 120, 820, [("TRIP TO MARS", "9 MONTHS", "ffd24a"), ("CREW", "ASLEEP", "9ae8ff")], w=560)


@S("c02_n2", "mia")
def a02_mia(F):
    c = F.set("kitchen", cu(1200, YF, 2.0, 240), cu(1200, YF, 2.1, 240))
    F.ch(MIA, 1200, YF, dict(face=0, expr="happy", la=HIPS if False else DOWN, ra=(2.5, .4)))
    c = F.screen(); name_card(c, 80, 60, "MIA", "8. future scientist. very serious.", "ff8ac0", fade_in(F.u, .1))


@S("c02_mia1")
def a02_jar_give(F):
    c = F.set("kitchen", (1200, 900, 1.6), (1200, 900, 1.7))
    hand = (1260, YF - 150)
    F.ch(MIA, 1340, YF, dict(face=-1, expr="neutral", ra_to=hand, la=DOWN))
    seed_jar(c, hand[0], hand[1] + 26, .7, 0, label=True)
    F.ch(LEO, 1000, YF, dict(face=1, expr="bored", look=(.6, .2)))
    c = F.screen(); ticks(c, F, "c02_mia1", [("apple,", "APPLE"), ("sunflower,", "SUNFLOWER"), ("tomato,", "TOMATO"), ("strawberry.", "1 STRAWBERRY")], 260, 240, col="c6ff4a")


@S("c02_mia1", "keep")
def a02_jar_cu(F):
    c = F.set("kitchen", (1300, 860, 3.2), (1300, 860, 3.45))
    hand = (1300, YF - 150)
    F.ch(MIA, 1380, YF, dict(face=-1, expr="neutral", ra_to=hand, la_to=(1290, YF - 120)))
    seed_jar(c, hand[0], hand[1] + 26, .7, 0, label=True)
    c = F.screen(); tag(c, 300, 200, "KEEP IT SAFE", "ff8ac0", fade_in(F.u, .2), size=40)


@S("c02_leo1")
def a02_leo_takes(F):
    c = F.set("kitchen", cu(1150, YF, 2.2), cu(1150, YF, 2.3))
    hand = (1230, YF - 200)
    F.ch(LEO, 1150, YF, dict(face=1, expr="neutral", ra_to=hand))
    seed_jar(c, hand[0], hand[1] + 30, .75, 0, label=True)


@S("c02_mia2")
def a02_dont(F):
    c = F.set("kitchen", cu(1300, YF, 2.3, 240), cu(1300, YF, 2.5, 240))
    F.ch(MIA, 1300, YF, dict(face=-1, expr="angry", ra=(1.9, .2), la=HIPS if False else DOWN))
    c = F.screen()
    if F.t > tw_("c02_mia2", "late."): big_word(c, W / 2 - 300, 260, "DON'T BE LATE.", "ff8ac0", fade_in(F.t, tw_("c02_mia2", "late.")), size=80)


# ================================================================ c03 the accident
@S("c03_n1")
def a03_arrive(F):
    c = F.set("lab", (1200, 760, 1.05), (1200, 760, 1.12))
    pod(c, 1200, YF, .95, t=F.t, screen=("POD 7", "TEST: NO"), lit="ffd24a")
    walker(F, LEO, 300, 760, YF, t1=F.D * .7, expr="neutral")
    F.ch(MOMF, 1650, YF, dict(face=-1, expr="happy", ra=(2.2, .5)))


@S("c03_n1", "storm")
def a03_storm(F):
    c = F.set("street", (1200, 600, 1.1))
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(.05, .06, .14, .62); c.fill()
    a = pulse(F.u, .7, .25) + pulse(F.u, 1.3, .15)
    if a > 0: _l0(c, 1100, 0, 700, seed=int(F.u * 3), a=clamp(a))
    flash(F, .7, .2)
    tag(c, 330, 160, "LIGHTNING: DIRECT HIT", "ffd24a", fade_in(F.u, .8), size=36)


@S("c03_n1", "every")
def a03_alarm(F):
    c = F.set("lab_dark", (1200, 760, 1.2), (1200, 760, 1.25)); shake(F, 6)
    pod(c, 1200, YF, .95, door=1, t=F.t, screen=("ERROR", "ERROR"), lit="ff3a3a")
    F.ch(LEO, 800, YF, dict(face=1, expr="shock", la=(2.6, .4), ra=(2.6, .4)))
    a = .5 + .5 * math.sin(F.t * 10)
    c = F.screen(); glow(c, 300, 100, 500, "ff2a2a", .25 * a); glow(c, 1600, 100, 500, "ff2a2a", .25 * a)
    big_word(c, W / 2, 200, "ALARM", "ff4a3a", a, size=110)


@S("c03_mom1")
def a03_mom(F):
    c = F.set("lab_dark", cu(1400, YF, 2.2, 385), cu(1400, YF, 2.35, 385)); shake(F, 4)
    F.ch(MOMF, 1400, YF, dict(face=-1, expr="shock", la=(1.35, .25), ra=(1.6, .15)))
    c = F.screen(); glow(c, 300, 80, 400, "ff2a2a", .2 + .1 * math.sin(F.t * 10))


@S("c03_n2")
def a03_dark(F):
    c = F.set("lab_dark", (1150, 760, 1.4)); shake(F, 10, 0, 1.2)
    pod(c, 1200, YF, .95, door=1, t=F.t, screen=("ERROR", "POWER"), lit="ff3a3a")
    q = ramp(F.u, .6, 1.8)
    F.ch(LEO, 900 + 250 * q, YF, dict(face=-1, expr="shock", lean=.25 * q, la=(2.4, .3), ra=(1.2, 1.2), hold={"ra": jar_hold(1.)}))
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .3 * pulse(F.u, .3, .3)); c.fill()


@S("c03_n2", "glass")
def a03_slam(F):
    c = F.set("lab_dark", (1200, 840, 1.9), (1200, 840, 2.0)); shake(F, 14, .2, .5)
    door = 1 - ramp(F.u, 0, .3)
    pod(c, 1200, YF, .95, door=door, t=F.t, screen=("LOCKED", "-196 C"), lit="7ad0ff", frost_a=ramp(F.u, .4, 2.5) * .5,
        inside=lambda c_: (draw_char(c_, LEO, 1200, YF - 100, 320, dict(face=0, expr="shock", la=(2.8, .3), ra_to=(1245, YF - 250)), F.t), seed_jar(c_, 1245, YF - 222, .5, 0, False)))
    flash(F, .3, .12)
    c = F.screen(); big_word(c, W / 2, 200, "SLAM!", "ffffff", pulse(F.u, .4, .6), size=110)


@S("c03_n2", "mist")
def a03_mist(F):
    c = F.set("lab_dark", (1200, 760, 2.6), (1200, 760, 2.9))
    pod(c, 1200, YF, .95, t=F.t, screen=("SLEEP", "STARTED"), lit="7ad0ff", frost_a=.3 + .5 * F.p, mist=.3 + .7 * F.p,
        inside=lambda c_: (draw_char(c_, LEO, 1200, YF - 100, 320, dict(face=0, expr="worried", la=(1.6, -1.2), ra_to=(1250, YF - 260)), F.t), seed_jar(c_, 1250, YF - 230, .5, 0, False)))


@S("c03_n3")
def a03_mom_glass(F):
    c = F.set("lab_dark", cu(1200, YF, 2.6, 385), cu(1200, YF, 2.8, 385))
    F.ch(MOMF, 1200, YF, dict(face=0, expr="sad", la_to=(1085, YF - 330), ra_to=(1315, YF - 330)))
    c = F.screen(); frost(c, 0, 0, W, H, .25 + .6 * F.p, seed=9)
    c.push_group(); c.rectangle(0, 0, W, H); fill(c, C("c8ccd4")); c.set_operator(cairo.OPERATOR_CLEAR); rrect(c, 260, -60, W - 520, H + 120, 300); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()



@S("c03_n3", "seed")
def a03_last(F):
    c = F.set("lab_dark", cu(1200, YF - 100, 2.6, 320), cu(1200, YF - 100, 2.9, 320))
    pod(c, 1200, YF, .95, t=F.t, frost_a=.6, mist=.8, lit="7ad0ff",
        inside=lambda c_: (draw_char(c_, LEO, 1200, YF - 100, 320, dict(face=0, expr="tired", blink=1 if F.u > 1.2 else 0, ra_to=(1235, YF - 250), la_to=(1170, YF - 250)), F.t), seed_jar(c_, 1200, YF - 220, .55, .3, False)))


@S("c03_n3", "white.")
def a03_white(F):
    c = F.dark((1, 1, 1))
    c.rectangle(0, 0, W, H); c.set_source_rgba(.85, .95, 1, 1 - F.p * .3); c.fill()


# ================================================================ c04 the time-lapse
def _pod_lab(c, F_, s=.95, frost_a=.55):
    return pod(c, 1200, YF, s, t=F_.t, frost_a=frost_a, mist=.4, lit="7ad0ff", screen=("ASLEEP", "BATT OK"),
               inside=lambda c_: (draw_char(c_, LEO, 1200, YF - 100, 320, dict(face=0, expr="tired", blink=1, ra_to=(1232, YF - 228), la_to=(1168, YF - 228)), F_.t), seed_jar(c_, 1200, YF - 205, .55, 0, False)))


@S("c04_n1")
def a04_y1(F):
    c = F.set("lab", (1250, 780, 1.3), (1250, 780, 1.38))
    _pod_lab(c, F)
    h1, h2 = console(c, 1620, YF, 1., F.t, txt=("POD 7", "PC BURNED"))
    F.ch(MOMF, 1760, YF, dict(face=-1, expr="worried", look=(-.8, .3), ra_to=h1, la_to=h2))
    c = F.screen(); year_counter(F, 2026, 2027, F.t - F.u, F.t - F.u + 1.2)
    if F.t > tw_("c04_n1", "lightning"): tag(c, 330, 330, "POD COMPUTER: BURNED", "ff5a5a", fade_in(F.t, tw_("c04_n1", "lightning")))


@S("c04_n1", "breaks")
def a04_glass(F):
    c = F.set("lab", (1200, 720, 2.0), (1200, 720, 2.1))
    _pod_lab(c, F)
    c = F.screen(); callout(c, (1060, 560), [(380, 330, "BREAK THE GLASS?")], fade_in(F.u, .2))
    if F.t > tw_("c04_n1", "die."): big_word(c, 1500, 300, "= HE DIES", "ff4a3a", fade_in(F.t, tw_("c04_n1", "die.")), size=80)


@S("c04_n2")
def a04_sunday(F):
    c = F.set("lab", (1150, 800, 1.6), (1150, 800, 1.66))
    _pod_lab(c, F)
    sit_side(F, MIA18, 900, YF, 1, p=dict(expr="happy", ra=(1.6, .6)), col="7a6a5a")
    c = F.screen(); year_counter(F, 2027, 2036, F.t - F.u, F.t - F.u + 1.4)
    if F.t > tw_("c04_n2", "sunday"): tag(c, 300, 330, "EVERY SUNDAY", "ff8ac0", fade_in(F.t, tw_("c04_n2", "sunday")))


@S("c04_n2", "studying")
def a04_study(F):
    c = F.set("lab", (1100, 800, 1.7), (1100, 800, 1.75))
    sit_side(F, MIA18, 1010, YF, 1, hands_on=1090, p=dict(expr="determined", look=(.5, .4)))
    table_between(F, 1080, 1460, YF, col="8a8e98")
    tt = table_top_y(YF)
    for k in range(4): c.new_path(); rrect(c, 1260 + k * 4, tt - 22 - k * 20, 160, 20, 3); fill(c, C(["c84a3a", "3a6ad8", "e8c040", "5aa05a"][k]))
    c = F.screen(); tag(c, 330, 250, "CRYO SCIENCE · YEAR 1", "c6ff4a", fade_in(F.u, .3)); tag(c, 330, 330, "GOAL: GET LEO OUT", "ff8ac0", fade_in(F.u, 1.))


@S("c04_n3")
def a04_museum(F):
    c = F.set("museum_old", (1200, 760, 1.15), (1200, 760, 1.22))
    pod(c, 1200, YF - 30, .9, t=F.t, frost_a=.55, mist=.4, lit="7ad0ff", screen=("ASLEEP", "BATT OK"), age=.15,
        inside=lambda c_: draw_char(c_, LEO, 1200, YF - 125, 300, dict(face=0, expr="tired", blink=1), F.t))
    for k, x in enumerate((780, 900, 1500, 1620)):
        kid = extra(70 + k, 230); F.ch(kid, x, YF + 30, dict(face=1 if x < 1200 else -1, expr="shock" if k % 2 else "happy"))
    c = F.screen(); year_counter(F, 2036, 2126, F.t - F.u, F.t - F.u + 1.4)


@S("c04_n3", "kids")
def a04_faces(F):
    c = F.set("museum_old", (1200, 820, 1.9), (1200, 820, 2.0))
    pod(c, 1200, YF - 30, .9, t=F.t, frost_a=.5, mist=.4, lit="7ad0ff", age=.15,
        inside=lambda c_: draw_char(c_, LEO, 1200, YF - 125, 300, dict(face=0, expr="tired", blink=1), F.t))
    for k, x in enumerate((1110, 1290)):
        F.ch(extra(80 + k, 230), x, YF + 40, dict(face=0, expr="happy" if k else "shock", la_to=(x - 40, YF - 175), ra_to=(x + 40, YF - 175)))
    c = F.screen(); tag(c, 1450, 240, "SCHOOL TRIP · 2126", "ffd24a", fade_in(F.u, .3), size=34)


@S("c04_n3", "sign")
def a04_sign(F):
    c = F.set("museum_old", (1200, 980, 2.6))
    c = F.screen(); c.new_path(); rrect(c, 560, 380, 800, 300, 20); fill(c, C("3a3028")); c.new_path(); rrect(c, 580, 400, 760, 260, 14); c.set_source_rgb(*C("c8a040")); c.set_line_width(4); c.stroke()
    font(c, 64); text(c, "FROZEN BOY", W / 2 - tw(c, "FROZEN BOY") / 2, 500, C("f4e8c8")); font(c, 46); text(c, "DO NOT KNOCK", W / 2 - tw(c, "DO NOT KNOCK") / 2, 590, C("ff8a7a"))
    font(c, 26, False); text(c, "Leo Hart, 2026 - still asleep", W / 2 - 170, 640, C("c8b898"))


@S("c04_n4")
def a04_sea(F):
    c = F.set("museum_old", (1200, 760, 1.15))
    lv = ramp(F.u, .2, 2.6)                                              # water rises from the floor up
    pod(c, 1200, YF - 30, .9, t=F.t, frost_a=.55, mist=.4, lit="7ad0ff", age=.2,
        inside=lambda c_: draw_char(c_, LEO, 1200, YF - 125, 300, dict(face=0, expr="tired", blink=1), F.t))
    c = F.screen(); y = H - H * 1.05 * lv
    g = cairo.LinearGradient(0, y, 0, H); g.add_color_stop_rgba(0, .2, .55, .7, .75); g.add_color_stop_rgba(1, .05, .2, .35, .9); c.rectangle(0, y, W, H - y); c.set_source(g); c.fill()
    for x in range(0, W, 90): line(c, [(x, y + 6 * math.sin(F.t * 3 + x)), (x + 50, y + 6 * math.sin(F.t * 3 + x + 1))], (1, 1, 1, .5), 3)
    year_counter(F, 2126, 2326, F.t - F.u, F.t - F.u + 1.6)


@S("c04_n4", "fish")
def a04_under(F):
    c = F.set("underwater", (1200, 760, 1.3), (1200, 760, 1.4))
    pod(c, 1200, YF, .95, t=F.t, frost_a=.5, mist=.3, lit="7ad0ff", age=.45,
        inside=lambda c_: draw_char(c_, LEO, 1200, YF - 100, 320, dict(face=0, expr="tired", blink=1), F.t))
    for k in range(9):
        fx = (k * 290 + 140 * F.t * (1 if k % 2 else -1)) % 2600 - 100; fy = 500 + (k * 83) % 400; f = 1 if k % 2 else -1
        c.save(); c.translate(fx, fy); c.scale(f, 1); c.new_path(); ell(c, 0, 0, 40, 16); fill(c, C(["e8a040", "4ac0d0", "f4f4f4"][k % 3]))
        c.new_path(); c.move_to(-36, 0); c.line_to(-66, -18); c.line_to(-66, 18); fill(c, C(["e8a040", "4ac0d0", "f4f4f4"][k % 3])); c.new_path(); c.arc(22, -4, 4, 0, 7); fill(c, INK); c.restore()
    for k in range(12): bx = 1150 + 30 * math.sin(k * 2.1 + F.t); by = 600 - ((F.t * 90 + k * 60) % 600); c.new_path(); c.arc(bx, by, 5 + k % 3 * 3, 0, 7); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(2); c.stroke()
    c = F.screen(); stamp(c, "YEAR 2326", 1, "9ae8ff")


@S("c04_n4", "battery")
def a04_battery(F):
    c = F.dark((.03, .05, .08))
    c.new_path(); rrect(c, 560, 380, 700, 300, 30); c.set_source_rgb(*C("c6ff4a")); c.set_line_width(14); c.stroke(); c.rectangle(1270, 470, 40, 120); fill(c, C("c6ff4a"))
    lv = 1 - .3 * F.p; c.rectangle(590, 410, 640 * lv, 240); fill(c, C("5ad08a"))
    font(c, 80); s = f"{int(lv * 100)}%"; text(c, s, 910 - tw(c, s) / 2, 560, (1, 1, 1))
    panel(c, 560, 740, [("BUILT TO LAST", "1,000 YEARS", "ffd24a"), ("EVER TESTED?", "NO", "ff5a5a")], w=700)


@S("c04_n5")
def a04_forest(F):
    c = F.set("forest_ruins", (1200, 760, 1.2), (1200, 760, 1.3))
    pod(c, 1200, YF, .95, t=F.t, frost_a=.5, mist=.3, lit="7ad0ff", age=.7,
        inside=lambda c_: draw_char(c_, LEO, 1200, YF - 100, 320, dict(face=0, expr="tired", blink=1), F.t))
    for k in range(14):                                                    # moss + roots over the pod base
        x = 1060 + k * 21; c.new_path(); ell(c, x, YF - 20 - (k * 37) % 50, 28, 14); fill(c, C("4a7a3a"))
    c = F.screen(); year_counter(F, 2326, 2626, F.t - F.u, F.t - F.u + 1.6)


@S("c04_n5", "city")
def a04_grow(F):
    """time-lapse: towers rise out of the forest one after another"""
    from fsets import _tower
    c = F.dark(C("6a8ad0")); q = ramp(F.u, .1, F.D - .2)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C("5a7ac8")); g.add_color_stop_rgb(1, *C("f0c8a0")); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    r = random.Random(14)
    for layer, (n, base, sc, col) in enumerate(((10, 1000, .5, "9aa8c8"), (8, 1060, .75, "6a7aa8"), (6, 1120, 1., "4a5888"))):
        for k in range(n):
            x = r.uniform(40, W - 40); full = r.uniform(500, 900) * sc; dl = r.uniform(0, .55)
            hgt = full * ease((q - dl) / .45)
            if hgt > 30: _tower(c, x, base, r.uniform(80, 140) * sc, hgt, col, r=random.Random(k + 10 * layer))
        r2 = random.Random(layer)
        for k in range(30): c.new_path(); c.arc(r2.uniform(0, W), base + 10, r2.uniform(30, 70) * (1 - .6 * q), 0, 7); fill(c, C("4a7a40"))
    c.rectangle(0, 1110, W, H); fill(c, C("3a5a30"))
    if F.t > tw_("c04_n5", "higher.", 1): big_word(c, W / 2, 300, "HIGHER.", "ffffff", fade_in(F.t, tw_("c04_n5", "higher.", 1)), size=90)
    year_counter(F, 2626, 3000, F.t - F.u, F.t - F.u + F.D, y=170, size=90)


@S("c04_n6")
def a04_dark(F):
    c = F.set("ruins_dark", (1200, 760, 1.15), (1200, 760, 1.3))
    on = ramp(F.t, tw_("c04_n6", "green"), tw_("c04_n6", "green") + .4)
    door = ramp(F.t, tw_("c04_n6", "open.") + .2, tw_("c04_n6", "open.") + 1.6)
    pod(c, 1200, YF, .95, door=door, t=F.t, frost_a=.4 * (1 - door), mist=.3, lit="5aff8a" if on > .5 else "2a3a2a", age=.9,
        screen=("BATT 0%", "DOOR: OPEN") if on > .5 else None, inside=lambda c_: draw_char(c_, LEO, 1200, YF - 100, 320, dict(face=0, expr="tired", blink=1), F.t))
    if on: glow(c, 1200 + 110, YF - 50, 200, "5aff8a", .4 * on)
    c = F.screen(); stamp(c, "YEAR 3026", fade_in(F.u, .1), "5aff8a")
