"""strength c04–c06: day 5 gym + Tess + Dante dodgeball → day 7 the car (viral) → day 10 the cost (pen, phone, spoon, floor, Mia's hug), Tess's math."""
from skit import *
from sets import _clock

CAR_S = 2.0          # car scale next to a 350-px kid (real proportions)


def _puff(c, x, y, t, s=1., col=(.86, .82, .74)):
    """dust puff from an impact at (x, y), t = seconds since impact"""
    if t < 0 or t > 1.4: return
    r = random.Random(7)
    for k in range(9):
        a = math.pi + k / 8 * math.pi; d = (40 + 120 * (1 - math.exp(-t * 4))) * s * r.uniform(.7, 1.1)
        rad = (26 + 50 * t) * s * r.uniform(.8, 1.2); px, py = x + math.cos(a) * d, y + math.sin(a) * d * .45
        al = .6 * (1 - t / 1.4)
        g = cairo.RadialGradient(px, py, 0, px, py, rad); g.add_color_stop_rgba(0, *col, al); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.new_path(); c.arc(px, py, rad, 0, 7); c.fill()


def _jack(c, x, y, ang=0., s=1.):
    """red scissor car jack lying tipped over on the asphalt, (x, y) = base contact point"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); rrect(c, -48, -12, 96, 12, 3); fill(c, C("b82a22"))                    # base plate
    line(c, [(-40, -12), (0, -44), (40, -12)], C("d83a2a"), 9)
    line(c, [(-44, -30), (44, -30)], C("8a8e96"), 5)                                    # screw rod
    c.new_path(); c.arc(-44, -30, 7, 0, 7); fill(c, C("6a6e76"))
    c.new_path(); rrect(c, -18, -54, 36, 10, 2); fill(c, C("b82a22"))                    # saddle
    c.restore()


def _gym_kids(F_, xs=(300, 470, 1820, 1990, 2160), y=YF, seed=21, look=None, expr=None):
    crowd_row(F_, list(xs), y, seed=seed, h=330, faces=None, expr=expr, look=look)


# ================================================================ c04 day 5 — gym, Tess, Dante
@S("c04_n1", "Day")
def c01_gym(F):
    """gym class: kids in a line, Coach with a whistle; DAY 5 flips"""
    c = F.set("gym_class", (1200, 760, 1.1), (1200, 780, 1.18))
    _gym_kids(F, (420, 600, 780, 1560, 1740), seed=21)
    F.ch(COACH, 1950, YF, dict(face=-1, expr="neutral", ra_to=(1905, 830), la=DOWN))
    c.new_path(); c.arc(1895, 830, 12, 0, 7); fill(c, C("c8c8d0"))
    owen(F, 1100, YF, dict(face=0, expr="worried", la=DOWN, ra=DOWN))
    F.ch(TESS, 1300, YF, dict(face=-1, expr="neutral", la=DOWN, ra=DOWN))
    c = F.screen(); day_flip(F, 4, 5, .1)


@S("c04_n1", "The")
def c02_tess(F):
    """Tess close-up with her notebook, name card"""
    c = F.set("gym_class", cuq(1300, 2.3, 340))
    F.ch(TESS, 1300, YF, dict(face=-1, expr="determined", ra=(1.2, 1.4), la=(1.0, 1.5)))
    notebook(c, 1235, 930, .45, title="OWEN x2?")
    owen(F, 1060, YF, dict(face=1, expr="worried", la=DOWN, ra=DOWN))
    c = F.screen(); name_card(c, 1240, 300, "TESS", "best friend · keeps the notes", a=fade_in(F.u, .3))


@S("c04_n1", "because")
def c03_list(F):
    """insert: Tess's notebook page — every broken thing, the numbers doubling"""
    c = F.dark((.08, .07, .06))
    rows = [("DAY 1", "pickle jar", "x2"), ("DAY 2", "toothpaste", "x4"), ("DAY 3", "car door", "x8"), ("DAY 4", "bed (4 legs)", "x16"), ("DAY 5", "???", "x32")]
    c.new_path(); rrect(c, 360, 90, 1200, 860, 18); fill(c, C("fbf8ee"))
    for k in range(13): line(c, [(400, 210 + k * 56), (1520, 210 + k * 56)], (.55, .7, .9, .5), 2)
    font(c, 54); text(c, "THINGS OWEN BROKE", 420, 180, C("c83a3a"))
    for k, (d, w_, m) in enumerate(rows):
        a_ = fade_in(F.u, .3 + k * .45)
        if a_ <= 0: continue
        y = 300 + k * 120; font(c, 52)
        text(c, d, 430, y, (.1, .1, .16, a_)); text(c, w_, 700, y, (.1, .1, .16, a_)); text(c, m, 1280, y, (.78, .2, .16, a_))


@S("c04_n1", "Every.", 2)
def c04_every(F):
    """EVERY. SINGLE. DAY. on the doubling bars"""
    c = F.dark((.05, .06, .1))
    for k, w_ in enumerate(("EVERY.", "SINGLE.", "DAY.")):
        big_word(c, W / 2, 260 + k * 220, w_, "ffd24a" if k == 2 else "f4f4f4", fade_in(F.u, lt(F, "c04_n1", w_, 2 if k == 0 else 1) if k < 2 else lt(F, "c04_n1", "Day.", 2)), 150, 0)


@S("c04_tess1")
def c05_tess_talk(F):
    """Tess close-up counting on her fingers: two, four, eight, sixteen"""
    c = F.set("gym_class", cuq(1300, 2.3, 340), cuq(1290, 2.6, 340))
    words = ("Two,", "four,", "eight,", "sixteen.")
    n = sum(1 for w_ in words if F.u >= lt(F, "c04_tess1", w_))
    kick = max([0] + [1 - clamp((F.u - lt(F, "c04_tess1", w_)) / .25) for w_ in words if F.u >= lt(F, "c04_tess1", w_)])
    hx, hy = 1230, 880 - 14 * kick
    r = F.ch(TESS, 1300, YF, dict(face=-1, expr="worried", ra_to=(hx, hy), la=DOWN, look=(-.4, -.3)))
    hp = r["hands"]["ra"]
    for k in range(max(n, 1) if n else 0):                     # raised fingers, one per number
        a = -math.pi / 2 - .5 + k * .33
        line(c, [hp, (hp[0] + math.cos(a) * 34, hp[1] + math.sin(a) * 34)], INK, 9)
    c = F.screen()
    for k, w_ in enumerate(words):
        a_ = pop(F, "c04_tess1", w_)
        if a_ > 0: big_word(c, 420 + k * 150, 330 - k * 20, ("2", "4", "8", "16")[k], "c6ff4a", a_, 110, 0, .6 + .4 * a_)


@S("c04_tess1", "Owen,")
def c05b_tess_warn(F):
    """two-shot: Tess flips her notebook open at Owen; he goes pale at 'natural disaster'"""
    c = F.set("gym_class", (1200, 820, 1.6), (1190, 830, 1.85))
    fl = clamp(F.u / .6)                                       # page flip
    sh = F.u >= lt(F, "c04_tess1", "disaster.") - .2
    r = F.ch(TESS, 1330, YF, dict(face=-1, expr="determined", la_to=(1225, 900), ra_to=(1290, 890)))
    notebook(c, 1255, 900, .42, rows=("x2", "x4", "x8", "x16", "x32"), title="DAY 30 = ???")
    if fl < 1:                                                # turning page sweeping right→left
        wpg = 66 * math.cos(fl * math.pi); c.new_path(); c.move_to(1255, 855); c.line_to(1255 + wpg, 850 - 12 * math.sin(fl * math.pi))
        c.line_to(1255 + wpg, 950 - 12 * math.sin(fl * math.pi)); c.line_to(1255, 946); fill(c, C("f2eedc"))
    owen(F, 1060, YF, dict(face=1, expr="shock" if sh else "worried", la=DOWN, ra=DOWN, lean=-.08 if sh else 0, bob=-6 if sh else 0), strain=0)
    c = F.screen()
    big_word(c, W / 2, 180, "NATURAL DISASTER", "ff5a3a", pop(F, "c04_tess1", "disaster."), 96)


@S("c04_n2", "Then")
def c06_dante(F):
    """Dante walks in, the biggest kid in school; name card"""
    c = F.set("gym_class", (1500, 800, 1.4))
    r, x = go(F, DANTE, 2300, 1650, 0, 2.2)
    owen(F, 1150, YF, dict(face=1, expr="worried", la=DOWN, ra=DOWN))
    F.ch(TESS, 1000, YF, dict(face=1, expr="worried", la=DOWN, ra=DOWN))
    c = F.screen(); name_card(c, 1500, 330, "DANTE", "14 · biggest kid in school", "ff6a4a", fade_in(F.u, .5))


@S("c04_n2", "Today")
def c07_dante_ball(F):
    """Dante slaps the dodgeball between his hands; kids gather behind him"""
    c = F.set("gym_class", (1500, 800, 1.35))
    _gym_kids(F, (1900, 2080, 2250), seed=22, expr="smug")
    r = F.ch(DANTE, 1650, YF, dict(face=-1, expr="smug", la_to=(1580, 900), ra_to=(1640, 900)))
    dodgeball(c, 1610, 900, 40)
    owen(F, 1150, YF, dict(face=1, expr="worried", la=DOWN, ra=DOWN))


@S("c04_dante1")
def c08_dare(F):
    """Dante close-up: tosses the ball up and catches it in his palm, points at Owen on 'dare'"""
    c = F.set("gym_class", cuq(1650, 2.3, 400), cuq(1660, 2.5, 400))
    pt = clamp((F.u - lt(F, "c04_dante1", "dare")) / .25)
    toss = abs(math.sin(F.t * 3.4))
    r = F.ch(DANTE, 1650, YF, dict(face=-1, expr="smug", la_to=(1565, 1000 - 20 * (1 - toss)),
                                   ra=(lerp(.15, 1.5, pt), lerp(.1, .05, pt)) if pt > 0 else DOWN))
    hp = r["hands"]["la"]
    dodgeball(c, hp[0], hp[1] - 36 - 70 * toss, 40, F.t * 4)


@S("c04_n3", "You")
def c09_throw(F):
    """Owen tosses the ball as softly as he can — a little underhand flick"""
    c = F.set("gym_class", (1250, 820, 1.7))
    q = clamp((F.u - .9) / .35)
    r = owen(F, 1150, YF, dict(face=1, expr="worried", ra=(lerp(-.4, 1.4, q), .2), la=DOWN))
    if q < 1: hp = r["hands"]["ra"]; dodgeball(c, hp[0] + 10, hp[1] - 20, 34)
    else:
        bx = 1270 + (F.u - 1.25) * 6000; dodgeball(c, bx, 900, 34, F.t * 30, blur=3, vx=6000)
    F.ch(DANTE, 1700, YF, dict(face=-1, expr="smug", la=HIPS, ra=HIPS))


@S("c04_n3", "The")
def c10_ear(F):
    """slow-mo: the ball zips past Dante's ear, he flinches, then BOOM — a hole through the gym wall"""
    c = F.set("gym_class", (1900, 700, 1.6))
    HY = 746                                                  # Dante's ear height
    q = clamp(F.u / .7)
    if F.u > .7: wall_hole(c, 2280, HY - 20, 60); debris(c, 2280, HY - 20, F.u, .7, 18, col=(.75, .7, .6))
    fl = clamp((F.u - .12) / .15) * (1 - .5 * clamp((F.u - 1.2) / .6))
    F.ch(DANTE, 1800, YF, dict(face=-1, expr="shock" if F.u > .2 else "smug", la=(.4 + .9 * fl, .9), ra=HIPS, lean=-.2 * fl, bob=18 * fl, look=(1, 0)))
    if q < 1: dodgeball(c, lerp(1450, 2280, q), lerp(HY + 10, HY - 20, q), 34, F.t * 20, blur=2, vx=1100)
    if F.u > .7: shake(F, 8, .7, 1.0)
    c = F.screen(); tag(c, 260, 320, "SLOW MOTION", "c6ff4a", 1 - clamp((F.u - .7) / .2), 36)


@S("c04_n3", "across")
def c11_roof(F):
    """outside: the ball arcs across the lot and the street and lands on the roof edge of the school across the street — dust puff"""
    c = F.set("school_gate", (1200, 600, 1.0), (1380, 520, 1.12))
    RX, RY = 1720, 230 - 44                                    # resting on the roof cornice (top y 230)
    q = clamp(F.p * 1.3)
    P = lambda qq: (lerp(-100, RX, qq), lerp(700, RY, qq) - 380 * math.sin(qq * math.pi))
    if q < 1:
        for k in range(1, 8): qq = max(0, q - k * .02); px, py = P(qq); c.new_path(); c.arc(px, py, 44 - 4 * k, 0, 7); c.set_source_rgba(.85, .23, .2, .25); c.fill()
        dodgeball(c, *P(q), 46, F.t * 20)
    else:
        tl = F.u - F.D / 1.3
        _puff(c, RX, 232, tl, 1.0)
        dodgeball(c, RX + 6 * math.sin(tl * 20) * math.exp(-tl * 4), RY - 30 * abs(math.sin(tl * 9)) * math.exp(-tl * 5), 46)
        debris(c, RX, 232, F.u, F.D / 1.3, 10, col=(.6, .3, .25))
    c = F.screen(); tag(c, 480, 380, "THE SCHOOL ACROSS THE STREET", "ffd24a", fade_in(F.u, .8), 34)


@S("c04_n3", "The", 7)
def c12_quiet(F):
    """the gym, dead quiet: every kid frozen, a beam of daylight through the hole"""
    c = F.set("gym_class", (1600, 760, 1.15))
    wall_hole(c, 2280, 726, 60)
    g = cairo.LinearGradient(2280, 726, 1700, 1100); g.add_color_stop_rgba(0, 1, .95, .8, .35); g.add_color_stop_rgba(1, 1, .95, .8, 0)
    c.new_path(); c.move_to(2250, 686); c.line_to(2310, 766); c.line_to(1900, 1120); c.line_to(1650, 1120); c.close_path(); c.set_source(g); c.fill()
    _gym_kids(F, (1950, 2110, 2260), seed=22, expr="shock")
    F.ch(DANTE, 1700, YF, dict(face=-1, expr="shock", la=DOWN, ra=DOWN))
    owen(F, 1150, YF, dict(face=1, expr="shock", la=(.3, .8), ra=(.3, .8)))
    F.ch(TESS, 990, YF, dict(face=1, expr="shock", la_to=(1010, 880), ra_to=(1035, 880)))
    F.ch(COACH, 1400, YF, dict(face=1, expr="shock", la=DOWN, ra=DOWN))


# ================================================================ c05 day 7 — the car
def _car_on_dante(F_, c, x=1400, lift=0., tilt=0., draw_dante=True, dante_expr="shock"):
    """parked car that slid off its jack; Dante lies under the near rear wheel (leg pinned). lift = car raised (0..1, overhead handled elsewhere)"""
    if draw_dante:
        lying_head_right(F_, DANTE, x + 552, YF - 6, dict(expr=dante_expr, la=(2.2, .4), ra=(2.0, .6)), 400)
    c.save(); c.translate(x, YF + 6); c.rotate(-tilt); car(c, 0, 0, CAR_S, 1, "c84a3a"); c.restore()
    _jack(c, x + 150, YF + 14, -1.35)                         # the jack it slid off, tipped on its side by the front wheel


@S("c05_n1", "Day")
def d01_lot(F):
    """after school, the parking lot; DAY 7"""
    c = F.set("parking", (1200, 760, 1.0), (1240, 780, 1.08))
    car(c, 600, YF - 20, CAR_S * .8, 1, "4a6ad0"); car(c, 1900, YF - 20, CAR_S * .8, -1, "e8b020")
    r, x = go(F, OWEN, 460, 1000, 0, F.D, h=330)
    go(F, TESS, 320, 860, 0, F.D, h=320)
    c = F.screen(); day_flip(F, 6, 7, .1)


@S("c05_n1", "crash.")
def d02_crash(F):
    """a car drops off its jack with a bang, dust"""
    c = F.set("parking", (1300, 860, 1.4)); shake(F, 10, 0, .4)
    q = clamp(F.u / .25)
    c.save(); c.translate(1400, YF + 6 - 60 * (1 - q)); c.rotate(-.08 * (1 - q)); car(c, 0, 0, CAR_S, 1, "c84a3a"); c.restore()
    _jack(c, 1550 + 30 * q, YF + 14 - 40 * (1 - q), lerp(0, -1.35, q))                   # the jack kicks out and tips over by the wheel
    smoke(c, 1200, YF, F.u, amt=1 - clamp(F.u / 2), spread=1.4, col=(.8, .78, .72))


@S("c05_n1", "and", 2)
def d03_pinned(F):
    """somebody is under it: Dante on his back, his leg under the wheel"""
    c = F.set("parking", (1800, 980, 2.0))
    _car_on_dante(F, c)
    c = F.screen(); tag(c, 1180, 300, "IT'S DANTE", "ff6a4a", pop(F, "c05_n1", "Dante."), 44)


@S("c05_dante2")
def d04_help(F):
    """Dante close-up on the ground, reaching out, yelling"""
    c = F.set("parking", (1900, 1040, 2.6))
    lying_head_right(F, DANTE, 1952, YF - 6, dict(expr="shock", la=(2.6, .5), ra=(2.0, .3)), 400)
    c.save(); c.translate(1400, YF + 6); car(c, 0, 0, CAR_S, 1, "c84a3a"); c.restore(); _jack(c, 1550, YF + 14, -1.35)


@S("c05_n2", "Six")
def d05_adults(F):
    """six adults in profile along the car, backs bent over, both hands under the sill/bumpers, straining; the car doesn't move"""
    c = F.set("parking", (1350, 840, 1.15), (1380, 850, 1.22))
    _car_on_dante(F, c)
    SILL = YF - 78
    crew = [(870, 1, 980, YF - 80),                                 # rear bumper end
            (1020, 1, 1110, SILL), (1170, 1, 1260, SILL), (1320, 1, 1410, SILL), (1470, 1, 1560, SILL),
            (2045, -1, 1828, YF - 100)]                               # front bumper end, beyond Dante's head
    for k, (x, f, hx, hy) in enumerate(crew):
        ch = extra(40 + k, 380); wob = math.sin(F.t * 9 + k * 1.7); ln = f * ((1.0 if k == 5 else .8) + .03 * wob)
        p = dict(face=f, expr="determined", bob=46 + 4 * wob, lean=ln, ll=(.45 * f, 1.0), rl=(-.3 * f, .8))
        hip = geo(ch, x, YF, p)["hip"]
        def unlean(pt):                                       # arm targets are solved before the torso lean: pre-rotate them
            dx, dy = pt[0] - hip[0], pt[1] - hip[1]; cs, sn = math.cos(-ln), math.sin(-ln)
            return (hip[0] + dx * cs - dy * sn, hip[1] + dx * sn + dy * cs)
        p.update(la_to=unlean((hx - 12 * f, hy + 2 * wob)), ra_to=unlean((hx + 10 * f, hy + 2 * wob)))
        F.ch(ch, x, YF, p)
        sweat(c, x + 70 * f, YF - 260, F.t + k)
    c = F.screen(); tag(c, 300, 300, "6 ADULTS", "ffd24a", 1, 40); tag(c, 300, 370, "0 CM", "ff6a4a", fade_in(F.u, 1.2), 40)


@S("c05_n2", "You")
def d06_walk(F):
    """Owen walks up through them; they step aside"""
    c = F.set("parking", (1250, 820, 1.2))
    _car_on_dante(F, c)
    for k, x in enumerate((560, 2250, 2380)): F.ch(extra(40 + k, 380), x, YF, dict(face=1 if x < 1400 else -1, expr="shock", la=DOWN, ra=DOWN))
    if F.u < F.D * .7: go(F, OWEN, 300, 880, 0, F.D * .7)
    else: owen(F, 880, YF, dict(face=1, expr="determined", bob=40, ll=(.5, .9), rl=(-.2, .8), lean=.2, ra_to=(985, YF - 60), la=DOWN))


@S("c05_n2", "lift", 2)
def d07_overhead(F):
    """one hand under the sill lifts the car to his shoulder, then both hands press it up over his head like a pizza box"""
    c = F.set("parking", (1300, 700, 1.0), (1300, 680, 1.05))
    lying_head_right(F, DANTE, 1952, YF - 6, dict(expr="shock", la=(2.2, .4), ra=(2.0, .6)), 400)
    q1 = ease(clamp((F.u - .15) / .9)); q2 = ease(clamp((F.u - 1.1) / 1.0))
    if q2 <= 0:                                               # phase 1: one hand under the sill
        hand = (lerp(1360, 1433, q1), YF - 64 - 178 * q1)
        p = dict(face=0, expr="determined", bob=40 * (1 - q1), ll=(.4 * (1 - q1), .7 * (1 - q1)), rl=(-.4 * (1 - q1), .7 * (1 - q1)), ra_to=hand, la=DOWN)
        cy = YF - 64 - 178 * q1 + 70 + 6 * (1 - q1) - 14 * q1
        c.save(); c.translate(1300, cy); car(c, 0, 0, CAR_S, 1, "c84a3a"); c.restore()
        owen(F, 1300, YF, p)
    else:                                                     # phase 2: both hands, overhead
        ar = lerp(1.6, 2.95, q2); al = lerp(.12, 2.95, clamp(q2 * 1.3))
        r = geo(OWEN, 1300, YF, dict(face=0, la=(al, .1), ra=(ar, .1)))
        hy = r["hands"]["ra"][1] if al < 2.6 else min(r["hands"]["la"][1], r["hands"]["ra"][1])
        c.save(); c.translate(1300, hy + 35 * CAR_S - 14); car(c, 0, 0, CAR_S, 1, "c84a3a"); c.restore()
        owen(F, 1300, YF, dict(face=0, expr="determined", la=(al, .1), ra=(ar, .1)))
    _jack(c, 1550, YF + 14, -1.35)
    c = F.screen(); big_word(c, W / 2 + 120, 170, "LIKE A PIZZA BOX", "ffd24a", pop(F, "c05_n2", "pizza."), 72)


@S("c05_n2", "Dante")
def d08_crawl(F):
    """Dante crawls out, stares up at Owen with his mouth open"""
    c = F.set("parking", (1500, 860, 1.5))
    q = clamp(F.u / 1.5)
    r = owen(F, 1300, YF, dict(face=0, expr="neutral", la=(2.95, .1), ra=(2.95, .1)))
    hy = min(r["hands"]["la"][1], r["hands"]["ra"][1])
    c.save(); c.translate(1300, hy + 35 * CAR_S - 14); car(c, 0, 0, CAR_S, 1, "c84a3a"); c.restore()
    _jack(c, 1550, YF + 14, -1.35)
    F.ch(DANTE, lerp(1660, 1820, q), YF, dict(face=-1, floor=1, expr="shock", mouth="open", la=(.4, .2), ra=(.5, .2), look=(-.6, -.8)))


def _lift_scene(F_, c, x=1300):
    """Owen holding the car overhead (both hands) at x"""
    r = geo(OWEN, x, YF, dict(face=0, la=(2.95, .1), ra=(2.95, .1)))
    hy = min(r["hands"]["la"][1], r["hands"]["ra"][1])
    c.save(); c.translate(x, hy + 35 * CAR_S - 14); car(c, 0, 0, CAR_S, 1, "c84a3a"); c.restore()
    owen(F_, x, YF, dict(face=0, expr="determined", la=(2.95, .1), ra=(2.95, .1)))


@S("c05_n3", "Somebody")
def d09_filmed(F):
    """over a bystander's shoulder in the parking lot: his hand holds up a phone filming Owen with the car overhead, REC"""
    c = F.set("parking", (1300, 700, .95), (1300, 700, 1.02))
    _lift_scene(F, c)
    lying_head_right(F, DANTE, 1952, YF - 6, dict(expr="shock", la=(2.2, .4), ra=(2.0, .6)), 400)
    c = F.screen()
    wob = math.sin(F.t * 11) * 6; px, py = 1380 + wob, 500 + .5 * wob; pw, ph = 330, 600
    line(c, [(1950, 1200), (px + pw / 2 + 30, py + ph / 2 + 20)], C("3a5a8a"), 130)          # bystander's sleeve from the bottom right
    c.save(); c.translate(px, py); c.rotate(.07)
    c.new_path(); rrect(c, -pw / 2 - 12, -ph / 2 - 12, pw + 24, ph + 24, 40); fill(c, C("15151c"))
    c.save(); c.rectangle(-pw / 2, -ph / 2, pw, ph); c.clip()
    c.set_source_rgb(.62, .7, .78); c.paint(); c.rectangle(-pw / 2, 60, pw, 300); fill(c, C("5a5a62"))
    c.translate(0, 210); c.scale(.36, .36); c.translate(-1300, -YF)
    rr = geo(OWEN, 1300, YF, dict(face=0, la=(2.95, .1), ra=(2.95, .1)))
    hy = min(rr["hands"]["la"][1], rr["hands"]["ra"][1]); car(c, 1300, hy + 35 * CAR_S - 14, CAR_S, 1, "c84a3a")
    draw_char(c, OWEN, 1300, YF, None, dict(face=0, expr="determined", la=(2.95, .1), ra=(2.95, .1)), F.t)
    c.restore()
    font(c, 34); text(c, "● REC", -pw / 2 + 20, -ph / 2 + 50, C("ff3a3a"))
    # gripping hand at the bottom: palm under the phone, fingers over the right edge, thumb on the left edge
    c.new_path(); ell(c, pw / 2 + 4, ph / 2 - 20, 62, 70, -.4); fill(c, INK)
    for k in range(3): c.new_path(); rrect(c, pw / 2 - 44, ph / 2 - 170 + k * 42, 70, 34, 16); fill(c, INK)
    c.new_path(); rrect(c, -pw / 2 - 18, ph / 2 - 110, 40, 100, 18); fill(c, INK)
    c.restore()


@S("c05_n3", "By")
def d10_views(F):
    """the views counter explodes to 20,000,000"""
    c = F.dark((.06, .05, .1))
    v = 20000000 * ease(clamp((F.u - .2) / 1.6))
    views_counter(c, W / 2, 480, v, 1, 1.6)
    big_word(c, W / 2, 230, "KID LIFTS CAR", "f4f4f4", fade_in(F.u, .2), 90, 0)
    hearts(c, W / 2 + 500, 700, F.t, 6, 1.4)


@S("c05_n3", "By", 2)
def d11_vans(F):
    """breakfast: news vans and reporters in front of the house"""
    c = F.set("street", (1250, 840, 1.15))
    news_van(c, 700, YF + 60, 1.0, 1); news_van(c, 1800, YF + 60, 1.0, -1)
    F.ch(REPORTER, 1250, YF + 60, dict(face=1, expr="happy", ra=(1.3, 1.0), la=DOWN))
    crowd_row(F, [450, 1000, 1500, 2050], YF + 70, seed=31, h=360, phones=.8)


@S("c05_n3", "a")
def d12_alien(F):
    """the reporter pushes a microphone at Mia: is your brother an alien?"""
    c = F.set("street", (1300, 900, 2.1))
    r = F.ch(REPORTER, 1470, YF + 40, dict(face=-1, expr="happy", ra_to=(1400, 930), la=DOWN))
    hp = r["hands"]["ra"]; line(c, [hp, (hp[0] - 50, hp[1] - 30)], C("2a2a30"), 10); c.new_path(); c.arc(hp[0] - 60, hp[1] - 36, 18, 0, 7); fill(c, C("3a3a44"))
    F.ch(MIA, 1250, YF + 40, dict(face=1, expr="raised", la=DOWN, ra=DOWN, look=(.5, -.6)))
    c = F.screen(); big_word(c, W / 2, 210, "\"IS HE AN ALIEN?\"", "8af0ff", pop(F, "c05_n3", "alien."), 90)


# ================================================================ c06 day 10 — the cost
@S("c06_n1", "Day")
def e01_pencil(F):
    """homework: the pencil snaps in his fingers, again and again; DAY 10"""
    c = F.set("bedroom", (1700, 860, 2.0))
    k = int(F.u * 1.6); q = (F.u * 1.6) % 1
    r = sit_desk(F, OWEN, 1750, YF, p=dict(face=0, expr="worried"), hands=True)
    hp = r["hands"]["ra"]
    for j in range(min(k, 6)): c.save(); c.translate(hp[0] - 40 + j * 22, hp[1] + 6); c.rotate(.3 * j); c.rectangle(-26, -4, 52, 8); fill(c, C("f2c040")); c.restore()
    if q < .7: c.save(); c.translate(*hp); c.rotate(-.6); c.rectangle(-4, -50, 8, 60); fill(c, C("f2c040")); c.restore()
    else: debris(c, hp[0], hp[1] - 20, q, .7, 6, col=(.95, .75, .25))
    c = F.screen(); day_flip(F, 9, 10, .1)
    big_word(c, W / 2, 200, "x1,024", "ff5a3a", fade_in(F.u, .8), 100)


@S("c06_n1", "You", 2)
def e02_phone(F):
    """he taps the phone screen and it caves in like a cracker"""
    c = F.set("bedroom", (1500, 820, 2.4))
    q = clamp((F.u - .5) / .2)
    r = owen(F, 1500, YF, dict(face=0, expr="worried" if q < 1 else "shock", la=(.7, 1.2), ra=(.6, 1.4)))
    hl = r["hands"]["la"]
    if q < 1: phone_hand(c, (hl[0], hl[1] + 30), 1.6)
    else: cracked_phone(c, hl[0], hl[1] + 10, .45, .2); debris(c, hl[0], hl[1], F.u, .7, 10, col=(.2, .3, .5))


@S("c06_n1", "A", 3)
def e03_offer(F):
    """kitchen table: a sports agent slides over a $1,000,000 contract"""
    c = F.set("kitchen", (1200, 820, 1.6))
    table_side(c, 1000, 1400, YF, col="b08a5a")
    F.ch(AGENT, 1520, YF, dict(face=-1, sit=1, expr="happy", ra_to=(1300, YF - .34 * 360 - 4), la_to=(1360, YF - .34 * 360 - 4)))
    chair_side(c, 1520, YF, -1); chair_side(c, 880, YF, 1)
    owen(F, 880, YF, dict(face=1, sit=1, expr="raised", la_to=(1010, YF - .34 * 360 - 4), ra_to=(1040, YF - .34 * 360 - 4)))
    paper_contract(c, 1200, YF - .34 * 360 - 4, .7)
    c = F.screen(); tag(c, 1300, 300, "$1,000,000", "c6ff4a", fade_in(F.u, .6), 54)


@S("c06_n1", "pen")
def e04_pen(F):
    """close-up: the pen bursts into ink all over the contract"""
    c = F.set("kitchen", (1060, 880, 2.8))
    ty = YF - .34 * 360 - 4; table_side(c, 900, 1400, YF, col="b08a5a")
    q = clamp((F.u - .4) / .4)
    paper_contract(c, 1160, ty, .7, q)
    r = owen(F, 880, YF, dict(face=1, sit=1, expr="shock" if q > 0 else "determined", la_to=(1010, ty - 2), ra_to=(1100, ty - 30)))
    pen(c, r["hands"]["ra"], 1.2, .6, q, F.t)


@S("c06_n2", "You")
def e05_spoon(F):
    """dinner: Owen eats carefully with a thick steel spoon Dad made; Dad watches proudly"""
    c = F.set("kitchen", (1200, 840, 1.7))
    ty = YF - .34 * 360
    chair_side(c, 1000, YF, 1); chair_side(c, 1400, YF, -1)
    r = owen(F, 1000, YF, dict(face=1, sit=1, expr="neutral", la_to=(1090, ty - 4), ra_to=(1080, ty - 90 - 40 * math.sin(F.t * 2) ** 2)))
    F.ch(DAD_HOME, 1400, YF, dict(face=-1, sit=1, expr="happy", la_to=(1310, ty - 4), ra_to=(1290, ty - 4)))
    table_side(c, 1060, 1340, YF, col="b08a5a"); plate(c, 1120, ty - 6, 0, 1.0)
    steel_spoon(c, r["hands"]["ra"], 1.3, .3)
    c = F.screen(); tag(c, 1100, 300, "SOLID STEEL", "c6ff4a", fade_in(F.u, .5), 40)


@S("c06_n2", "You", 2)
def e06_floor(F):
    """night: Owen asleep on a mattress on the floor; the bed frame in pieces in the corner"""
    c = F.set("bedroom_night", (1650, 960, 1.6))
    for k in range(4): c.save(); c.translate(2000 + k * 40, YF - 10 - k * 18); c.rotate(.2 * k); c.rectangle(-140, -10, 280, 20); fill(c, C("3a3a6a")); c.restore()
    c.new_path(); rrect(c, 1300, YF - 40, 560, 50, 14); fill(c, C("e8e8f0"))
    in_bed(F, OWEN, 1760, YF - 40, col="4a5ab0")
    font(c, 50); text(c, "z", 1840 + 10 * math.sin(F.t * 2), 880 - (F.t * 30) % 80, C("f4f4f4"))


@S("c06_n2", "And")
def e07_hug(F):
    """school gate: Mia runs at him for a hug — he steps back with his hands up"""
    c = F.set("school_gate", (1100, 820, 1.35))
    q = clamp(F.u / 1.6)
    if F.u <= 1.6: r, _ = go(F, MIA, 620, 1000, 0, 1.6, run=True)
    else: r = F.ch(MIA, 1000, YF, dict(face=1, expr="sad", la=(.9, .6), ra=(.2, .2)))
    hp = r["hands"]["la"]; bunny(c, hp[0] + 4, hp[1] + 14, .62, .25)          # bunny dangling from her hand
    back = ease(clamp((F.u - 1.0) / .6))
    owen(F, 1250 + 120 * back, YF, dict(face=-1, expr="worried", la=(1.4 * back, .3), ra=(1.4 * back, .3), lean=.15 * back))


@S("c06_mia2")
def e08_mia(F):
    c = F.set("school_gate", cuq(1080, 2.6, 235))
    F.ch(MIA, 1080, YF, dict(face=1, expr="sad", la_to=(1062, YF - 112 + 3 * math.sin(F.t * 2)), ra_to=(1110, YF - 108 + 3 * math.sin(F.t * 2)), bob=2 * math.sin(F.t * 2)))
    bunny(c, 1088, YF - 100 + 3 * math.sin(F.t * 2), .72, -.1)                  # hugged to her chest
    tears(c, (1080, YF - .87 * 235 * 1.1), 30, F.t)


@S("c06_owen3")
def e09_owen(F):
    """Owen crouched low on a step so his eyes are at Mia's level, hands kept back"""
    c = F.set("school_gate", (1330, 900, 2.0))
    c.new_path(); rrect(c, 1400, YF - 72, 160, 72, 8); fill(c, C("9a968c"))
    owen(F, 1450, YF, dict(face=-1, expr="sad", sit=1, la=(.3, .2), ra=(.3, .2)))
    by = YF - 112 + 3 * math.sin(F.t * 2)
    F.ch(MIA, 1150, YF, dict(face=1, expr="sad", la_to=(1140, by - 6), ra_to=(1190, by), bob=2 * math.sin(F.t * 2)))
    bunny(c, 1162, by + 8, .72, -.1)


@S("c06_n3", "That")
def e10_math(F):
    """night, Owen's bedroom (mattress on the floor): Tess flips her notebook open and points down the numbers; Owen leans in"""
    c = F.set("bedroom_night", (1700, 840, 1.75), (1710, 860, 2.0))
    c.new_path(); rrect(c, 1980, YF - 40, 560, 50, 14); fill(c, C("e8e8f0"))       # his mattress on the floor
    c.new_path(); rrect(c, 2260, YF - 70, 120, 34, 12); fill(c, C("f6f6fa"))
    glow(c, 1730, 860, 260, "ffd890", .18)                                         # lamp light on the page
    NX, NY = 1730, 900
    fl = clamp((F.u - .2) / .7)
    rows = ("10: 1,024", "15: 32,768", "20: 1 MILLION", "25: 33 MILLION", "30: 1 BILLION")
    row = min(4, int(clamp((F.u - 1.2) / 2.6) * 5))
    tip = (NX - 50 + 12 * math.sin(F.t * 3), NY - 26 + row * 13)
    F.ch(TESS, 1860, YF, dict(face=-1, expr="worried", la_to=(NX + 62, NY + 30), ra_to=tip if fl >= 1 else (NX + 40, NY + 22), look=(-.3, .5)))
    notebook(c, NX, NY, .42, rows=rows, title="END OF MONTH")
    if fl < 1:
        wpg = 66 * math.cos(fl * math.pi); c.new_path(); c.move_to(NX, NY - 46); c.line_to(NX + wpg, NY - 50 - 12 * math.sin(fl * math.pi))
        c.line_to(NX + wpg, NY + 50 - 12 * math.sin(fl * math.pi)); c.line_to(NX, NY + 46); fill(c, C("f2eedc"))
    else:
        c.new_path(); rrect(c, NX - 64, NY - 34 + row * 13, 60, 12, 4); c.set_source_rgba(1, .85, .2, .35); c.fill()
    lean = .14 * ease(clamp(F.u / 1.5))
    owen(F, 1560, YF, dict(face=1, expr="worried", la=DOWN, ra=DOWN, lean=lean, look=(.6, .6)))


@S("c06_n3", "Day")
def e11_big(F):
    """DAY 20 → A MILLION; DAY 30 → A BILLION"""
    c = F.dark((.05, .05, .09))
    big_word(c, W / 2, 330, "DAY 20 = x1,000,000", "ffd24a", fade_in(F.u, .1), 110, 0)
    big_word(c, W / 2, 560, "DAY 30 = x1,000,000,000", "ff5a3a", pop(F, "c06_n3", "thirty,"), 110, 0)


@S("c06_n3", "nobody")
def e12_stop(F):
    """Owen alone under the porch light, looking at his hands"""
    c = F.set("street_night", (1100, 820, 2.2))
    owen(F, 1100, YF, dict(face=0, expr="worried", la=(.9, 1.7), ra=(.9, 1.7), look=(0, .6)))
    c = F.screen(); big_word(c, W / 2, 200, "DOES IT EVER STOP?", "f4f4f4", fade_in(F.u, .5), 80)
