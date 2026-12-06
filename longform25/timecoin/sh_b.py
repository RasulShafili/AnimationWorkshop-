"""timecoin c04–c06: grandma Rose → the Minute Bank buys kids' years → the rule (body follows the ring) + June's string wall."""
from sh_a import *


def rose_chair(F_, p=None, x=1615, ch=None):
    """Rose sitting in her armchair (MID of grandma_flat: seat top ≈ 900)"""
    q = dict(face=-1, sit=1, expr="happy"); q.update(p or {})
    return F_.ch(ch or ROSE, x, 900 + .17 * 340 + 3 + 70, q)


# ================================================================ c04 grandma
@S("c04_n1")
def c01_door(F):
    """Milo walks into Grandma's flat; she waves from the armchair"""
    c = F.set("grandma_flat", (1250, 780, 1.2))
    rose_chair(F, dict(ra=(2.6 + .2 * math.sin(F.t * 6), .3)))
    go(F, MILO, 500, 1150, 0, 2.2, expr="happy")


@S("c04_n1", "nurse")
def c02_photo(F):
    """insert: an old photo on the wall — young Rose in a nurse's uniform"""
    c = F.dark((.2, .14, .1)); c.new_path(); rrect(c, 560, 120, 800, 840, 16); fill(c, C("c8a060")); c.new_path(); rrect(c, 600, 160, 720, 760, 6); fill(c, C("e8dcc0"))
    c.rectangle(600, 760, 720, 160); fill(c, C("c8bca0"))
    draw_char(c, Ch("ROSEP", 560, "f4f4f4", "e0e0e4", "f4f4f4", "f4f4f4", "bun", "5a3420", kind="woman", extra={"cap": "f4f4f4", "ring": 0.}), 960, 900, 560, dict(face=0, expr="happy", ring=0.), F.t)
    c.new_path(); rrect(c, 920, 560, 80, 80, 6); fill(c, C("e84a3a")); c.rectangle(950, 570, 20, 60); fill(c, (1, 1, 1)); c.rectangle(930, 590, 60, 20); fill(c, (1, 1, 1))
    gold_tint(c, .25); stamp(c, "NURSE · 40 YEARS", fade_in(F.u, .2), "ffffff", 1030)


@S("c04_n1", "taught")
def c03_bike(F):
    """memory: a younger Rose holds the back of a little kid's bike seat in the park (warm, desaturated)"""
    c = F.set("playground", (1200, 800, 1.3))
    x = 900 + F.u * 160
    F.ch(ROSE_YOUNG, x - 90, YF, walk_pose(F.u * 160, 1, 365, la_to=(x + 10, 900), ring=0.))
    _bike(c, x + 60, YF, .85)
    F.ch(Ch("MILO6", 210, "1ea0a0", "168080", "2c3550", "f2f2f2", "messy", "7a4a24", sleeves="short", kind="boy", headk=1.35), x + 60, YF - 70,
         dict(face=1, sit=1, expr="happy", la_to=(x + 140, YF - 205), ra_to=(x + 150, YF - 200), ring=0.), 210)
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(.9, .75, .5, .22), c_.fill()))


def _bike(c, x, yf, s=1.):
    c.save(); c.translate(x, yf); c.scale(s, s)
    for wx in (-110, 110): c.new_path(); c.arc(wx, -70, 66, 0, 7); c.set_source_rgb(*C("1a1a1e")); c.set_line_width(12); c.stroke(); c.new_path(); c.arc(wx, -70, 8, 0, 7); fill(c, C("8a8a90"))
    line(c, [(-110, -70), (-20, -70), (60, -170), (-60, -170), (-110, -70)], C("e84a3a"), 12); line(c, [(-20, -70), (-60, -200)], C("e84a3a"), 12)
    line(c, [(60, -170), (110, -70)], C("e84a3a"), 12); line(c, [(60, -170), (80, -230)], C("e84a3a"), 10); line(c, [(60, -240), (110, -232)], C("2a2a2e"), 10)
    c.new_path(); rrect(c, -95, -212, 70, 18, 8); fill(c, C("2a2a2e")); c.restore()


@S("c04_n1", "wrist")
def c04_her_wrist(F):
    """medium: Rose reaches for the remote, her sleeve slides back — Milo's eyes go to her wrist"""
    c = F.set("grandma_flat", (1500, 760, 1.7))
    rose_chair(F, dict(la=(1.6, .2), expr="neutral"))
    F.ch(MILO, 1300, YF, dict(face=1, expr="worried", look=(1, .4)))


@S("c04_n2")
def c05_rose_ring(F):
    """insert: her lilac cardigan, the ring reads 1 Y 2 M — thin and weak"""
    wrist_insert(F, 1.17, sleeve="8a6ab0", label="GRANDMA ROSE · 79")


@S("c04_n2", "fridge")
def c06_fridge(F):
    """the fridge is open: one small jar on an empty shelf, cold light"""
    c = F.dark((.08, .09, .1)); c.new_path(); rrect(c, 520, 60, 880, 1000, 24); fill(c, C("e8ece8"))
    c.new_path(); rrect(c, 560, 100, 800, 920, 12); fill(c, C("f6fbff")); glow(c, 960, 300, 500, "e8f4ff", .5)
    for y in (360, 620, 860): c.rectangle(560, y, 800, 12); fill(c, C("c8d4dc"))
    c.new_path(); rrect(c, 900, 270, 90, 90, 12); fill(c, C("d8a040")); c.new_path(); rrect(c, 896, 256, 98, 22, 6); fill(c, C("c84a3a"))
    tsets.price_card(c, 1180, 560, "MILK 3 MIN", 2.)


@S("c04_rose1")
def c07_rose_talks(F):
    """Rose smiles at him from the armchair, holding out a jam jar"""
    c = F.set("grandma_flat", cuq(1600, 2.1, 340, 1060))
    rose_chair(F, dict(expr="happy", ra_to=(1500, 860)))
    c = F.c; c.new_path(); rrect(c, 1470, 830, 60, 64, 10); fill(c, C("d8a040")); c.new_path(); rrect(c, 1466, 820, 68, 18, 6); fill(c, C("c84a3a"))
    c = F.screen(); name_card(c, 90, 150, "GRANDMA ROSE", "79 · 1 YEAR 2 MONTHS LEFT", "c8a8f0", fade_in(F.u, .3))


@S("c04_rose1", "jar")
def c08_jar(F):
    """Milo opens the jar for her, she pats his arm"""
    c = F.set("grandma_flat", (1500, 790, 1.8))
    rose_chair(F, dict(expr="happy", ra_to=(1440, 860)))
    F.ch(MILO, 1330, YF, dict(face=1, expr="happy", la_to=(1400, 850), ra_to=(1420, 830)))
    c = F.c; c.new_path(); rrect(c, 1385, 820, 56, 60, 10); fill(c, C("d8a040"))
    c.new_path(); rrect(c, 1381 + 30 * ramp(F.u, .5, 1.5), 806 - 40 * ramp(F.u, .5, 1.5), 64, 18, 6); fill(c, C("c84a3a"))


@S("c04_n3")
def c09_street_count(F):
    """Milo walks home along the street; old people with tiny rings: Mr. Patel 8 M, the baker 2 Y"""
    c = F.set("dust_street", (1200 + 200 * F.p, 790, 1.3))
    r1 = F.ch(extra(201), 900, YF, dict(face=1, expr="sad", lean=.1))
    r2 = F.ch(extra(202), 1700, YF, dict(face=-1, expr="tired", lean=.08))
    go(F, MILO, 500, 1500, 0, F.D, expr="worried")
    c = F.screen()
    ring_readout(c, 500, 330, "MR. PATEL · 8 M", pop(F, "c04_n3", "Patel"), .7, col="ff7a7a")
    ring_readout(c, 1330, 330, "BAKER · 2 Y", pop(F, "c04_n3", "bakery"), .7, col="ff7a7a")


@S("c04_n3", "kids")
def c10_split(F):
    """split screen: kids in a limo laughing | an old couple sharing one tiny meal"""
    c = F.dark((.05, .05, .08))
    def L_(c_):
        c_.save(); c_.rectangle(0, 0, W / 2 - 6, H); c_.clip(); c_.set_source_rgb(*C("f4a86a")); c_.paint()
        c_.rectangle(0, 900, W / 2, 180); c_.set_source_rgb(*C("5a5a64")); c_.fill()
        limo(c_, 480, 960, .75)
        for k, ch in enumerate((AMIR, extra(211, 330), extra(212, 330))):
            draw_char(c_, ch, 260 + k * 230, 1040, 360, dict(face=0, expr="happy", la=(2.6, .3), ra=(2.6, .3), bob=-abs(math.sin(F.t * 6 + k)) * 14), F.t)
        c_.restore()
    def R_(c_):
        c_.save(); c_.rectangle(W / 2 + 6, 0, W / 2, H); c_.clip(); c_.set_source_rgb(*C("4a4a5a")); c_.paint()
        c_.rectangle(W / 2 + 6, 760, W / 2, 320); c_.set_source_rgb(*C("6a5a4a")); c_.fill()
        for k, x in enumerate((1260, 1660)):
            f_ = 1 if k == 0 else -1; chair_side(c_, x - f_ * 10, 1000, f_, seat=.2 * 330, col="6a5040")
            draw_char(c_, extra(220 + k, 330), x, 1000, 330, dict(face=f_, expr="sad", sit=1, age=1.), F.t)
        c_.new_path(); rrect(c_, 1310, 820, 300, 24, 6); c_.set_source_rgb(*C("8a6a4a")); c_.fill(); c_.new_path(); ell(c_, 1460, 812, 50, 10); c_.set_source_rgb(*C("f4f4f4")); c_.fill()
        c_.restore()
    L_(c); R_(c)
    tag(c, 220, 120, "LIMOUSINES", GOLD, 1, 34); tag(c, W / 2 + 220, 120, "NOTHING AT ALL", "ff7a7a", pop(F, "c04_n3", "nothing"), 34)


# ================================================================ c05 the Minute Bank
@S("c05_n1")
def c11_tower(F):
    """downtown: a gold-glass tower rises over the old buildings, opening-day ribbon, cameras"""
    c = F.set("limo_street", (1200, 600, .9), (1200, 520, 1.0))
    g = cairo.LinearGradient(900, 0, 1500, 0); g.add_color_stop_rgb(0, *C("c8a24a")); g.add_color_stop_rgb(.5, *C("fff0b0")); g.add_color_stop_rgb(1, *C("a8822a"))
    c.new_path(); c.move_to(980, 1090); c.line_to(1040, -400); c.line_to(1360, -400); c.line_to(1420, 1090); c.close_path(); c.set_source(g); c.fill()
    for y in range(-380, 1080, 70): line(c, [(1000 + (1090 - y) * .0, y), (1400, y)], (1, 1, 1, .25), 3)
    tsets._hourglass_logo(c, 1200, 300, 1.4)
    crowd_row(F, list(range(500, 2000, 150)), YF, seed=51, faces=[0], expr="happy", look=(0, -1), phones=.5, h=300)


@S("c05_n1", "Hale")
def c12_hale_old(F):
    """Hale (old, cane, gold suit) cuts the ribbon; readout 3 Y over him"""
    c = F.set("bank_lobby", (1200, 780, 1.7))
    r = F.ch(HALE_OLD, 1180, YF, dict(face=0, expr="smug", lean=.06, ra_to=(1300, 900)))
    line(F.c, [(900, 880), (1500, 880)], C("d83a2a"), 10)
    hx, hy = r["hands"]["ra"]; line(F.c, [(hx, hy), (hx + 12, YF)], C("3a2a1a"), 10)
    c = F.screen(); ring_readout(c, 1300, 230, "3 Y LEFT", pop(F, "c05_n1", "three"), .9, col="ff7a7a")
    name_card(c, 90, 150, "MISTER HALE", "OLDEST · RICHEST · 3 YEARS LEFT", GOLD, fade_in(F.u, .3))


@S("c05_n2")
def c13_deal_board(F):
    """the bank's ad screen flips through the deals: 1 YEAR = CONSOLE / 5 = PHONE / 10 = SCOOTER"""
    c = F.dark((.04, .04, .06))
    def scr(c_, x, y, w, h):
        c_.set_source_rgb(*C("1a1430")); c_.paint(); k = 0 if F.t < tw_("c05_n2", "Five") else 1 if F.t < tw_("c05_n2", "Ten") else 2
        txt = ["1 YEAR", "5 YEARS", "10 YEARS"][k]; font(c_, 120); text(c_, txt, x + 120, y + 260, C(GOLD))
        font(c_, 70); text(c_, ["= GAME CONSOLE", "= NEW PHONE", "= MOTOR SCOOTER"][k], x + 120, y + 400, (1, 1, 1))
        [console_box, phone_box, _scooter][k](c_, x + w - 300, y + h / 2 + 40, 1.6 if k != 1 else 1.3)
    big_screen(c, W / 2, H / 2 - 30, 1600, 860, scr)


def _scooter(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    for wx in (-90, 90): c.new_path(); c.arc(wx, 60, 34, 0, 7); fill(c, C("1a1a1e"))
    c.new_path(); rrect(c, -110, 20, 220, 30, 12); fill(c, C("3ad8a8")); line(c, [(80, 30), (60, -90)], C("3ad8a8"), 14); line(c, [(30, -95), (100, -90)], C("2a2a2e"), 10)
    c.restore()


@S("c05_n2", "line")
def c14_queue(F):
    """a queue of kids around the block outside the tower"""
    c = F.set("limo_street", (1200, 800, 1.2), (1400, 800, 1.2))
    for k in range(14): F.ch(extra(300 + k, 280 + (k * 13) % 50), 300 + k * 150, YF, dict(face=1, expr=["happy", "bored", "neutral"][k % 3]))
    tap_gate(c, 2350, YF, 1., F.t, lit=1.)


@S("c05_hale2")
def c15_hale_pitch(F):
    """Hale on a little stage, a gold mic, kids below with phones"""
    c = F.set("bank_lobby", (1200, 760, 1.5))
    mic_stand(F.c, 1300, YF, 300)
    r = F.ch(HALE_OLD, 1200, YF, dict(face=1, expr="happy", lean=.06, la=(2.2, .3), ra_to=(1290, 830)))
    crowd_row(F, [700, 840, 1600, 1740], YF + 30, seed=61, faces=[1, 1, -1, -1], expr="happy", h=280, phones=.5)


@S("c05_hale2", "coolest")
def c16_hale_close(F):
    """close on old Hale's grin, gold teeth glint"""
    c = F.set("bank_lobby", cuq(1200, 2.6, 370))
    F.ch(HALE_OLD, 1200, YF, dict(face=0, expr="smug", mouth="grin"))


@S("c05_n3")
def c17_amir_sells(F):
    """Amir at the counter taps the gate; a gaming chair rolls out to him"""
    c = F.set("bank_lobby", (1240, 800, 1.55))
    tap_gate(F.c, 1250, YF, .8, F.t, lit=ramp(F.u, .5, .9))
    r = F.ch(AMIR, 1060, YF, dict(face=1, expr="happy", la_to=(1225, 840)))
    transfer(F.c, wrist_pt(r), (1250, YF - 276), ramp(F.u, .5, 1.2), F.t, w=.7)
    _gchair(F.c, 1500 - 120 * ramp(F.u, 1.3, 2.4), YF, .9)


def _gchair(c, x, yf, s=1.):
    c.save(); c.translate(x, yf); c.scale(s, s)
    for k in range(5): a0 = k * 1.256; line(c, [(0, -30), (math.cos(a0) * 70, -12 + math.sin(a0) * 8)], C("2a2a2e"), 10)
    line(c, [(0, -30), (0, -140)], C("5a5a60"), 14); c.new_path(); rrect(c, -80, -170, 160, 40, 12); fill(c, C("d83a2a"))
    c.new_path(); rrect(c, -70, -400, 140, 240, 30); fill(c, C("1a1a1e")); c.new_path(); rrect(c, -40, -380, 80, 200, 20); fill(c, C("d83a2a")); c.restore()


@S("c05_n3", "jaw")
def c18_amir_face(F):
    """close: Amir's face changes — wider jaw, a shadow on his lip (13 → 15)"""
    c = F.set("school_front", cuq(1200, 2.4, 360))
    morph(F, AMIR, AMIR15, 1200, YF, ramp(F.u, .2, F.D - .4), p=dict(face=0, expr="happy"), fx=False)
    c = F.screen(); ring_readout(c, 1460, 260, "LOOKS 15", pop(F, "c05_n3", "fifteen"), .8, col="ff9a5a")


@S("c05_n4")
def c19_tower_night(F):
    """night: the tower glows, gold streams flow into its top from all over the city"""
    c = F.set("city_lit", (1200, 640, 1.0))
    for k in range(9):
        a = (100 + k * 270, 1000 - (k % 3) * 120); transfer(c, a, (1200, 260), 1., F.t + k * .3, n=14, w=.6)
    c.new_path(); c.move_to(1120, 1080); c.line_to(1150, 240); c.line_to(1250, 240); c.line_to(1280, 1080); c.close_path(); fill(c, C("c8a24a")); glow(c, 1200, 260, 260, GOLD, .6)


@S("c05_n4", "younger")
def c20_hale_younger(F):
    """Hale in front of his window at night: 80 → 60 in a slow shimmer"""
    c = F.set("vault", (1200, 640, 1.2))
    hourglass(c, 1560, 540, 700, 860, F.t, .5, .6)
    morph(F, HALE_OLD, Ch("HALE60", 395, "d8a630", "b08420", "2a2a30", "1a1a1a", "quiff", "a8a8a8", kind="man", extra={"jacket": 1, "tie": "1a1a1a", "age": .5}),
          860, YF, ramp(F.u, .2, F.D - .3), p=dict(face=0, expr="smug", lean=.06), pb=dict(face=0, expr="smug"))


# ================================================================ c06 the rule
@S("c06_n1")
def c21_rule_card(F):
    """the rule as a graphic: one silhouette, slider of years; fewer → older, more → younger"""
    c = F.dark((.06, .05, .04)); q = .5 + .5 * math.sin(F.u * 1.4)
    yrs = int(lerp(5, 70, q)); ch = MILO if yrs > 55 else MILO23 if yrs > 35 else MILO_OLD
    draw_char(c, ch, 960, 900, ch.h * 1.4, dict(face=0, expr="neutral"), F.t)
    line(c, [(560, 990), (1360, 990)], (1, 1, 1, .3), 10); c.new_path(); c.arc(lerp(560, 1360, q), 990, 22, 0, 7); fill(c, C(GOLD))
    font(c, 40); text(c, f"{yrs} YEARS LEFT", 960 - tw(c, f"{yrs} YEARS LEFT") / 2, 1060, C(GOLD2))
    big_word(c, W / 2, 140, "YOUR BODY FOLLOWS YOUR RING", "ffffff", fade_in(F.u, .2), size=70)


@S("c06_n2")
def c22_empty_desks(F):
    """classroom with empty desks; teacher looks at the gaps"""
    c = F.set("classroom", (1200, 800, 1.3))
    for k, x in enumerate((600, 900, 1500, 1800)):
        if k in (1, 2): desk_front(F.c, x, YF, 230, .42 * 360, "c8a46a"); continue
        sit_desk(F, extra(400 + k, 330), x, YF)


@S("c06_n2", "boy")
def c23_carboy(F):
    """flash: a boy in a blue jacket taps the gate, a red sports car pulls up"""
    c = F.set("limo_street", (1300, 820, 1.4))
    sports_car(c, 1650, 1110, 1.2)
    F.ch(CARBOY, 1150, YF, dict(face=1, expr="happy", la=(1.5, .3)))
    c = F.screen(); price_tag(c, 900, 230, "SPORTS CAR = 20 YEARS", fade_in(F.u, .3))


@S("c06_n2", "grey")
def c24_carboy_old(F):
    """the same boy comes to class: grey hair, a bent back, too big for the school desk"""
    c = F.set("classroom", (1200, 780, 1.7))
    sit_desk(F, extra(410, 330), 800, YF)
    sit_desk(F, CARBOY_OLD, 1300, YF, p=dict(expr="tired", lean=.12))
    c = F.screen(); ring_readout(c, 1220, 220, "13 → LOOKS 33", 1, .8, col="ff9a5a")


@S("c06_june1")
def c25_june(F):
    """a girl with glasses leans over from the desk behind, whispering; name card"""
    c = F.set("classroom", (1300, 780, 1.9))
    sit_desk(F, MILO, 1150, YF)
    sit_desk(F, JUNE, 1500, YF - 40, p=dict(lean=-.12, expr="determined"))
    c = F.screen(); name_card(c, 90, 150, "JUNE", "SITS BEHIND YOU · NEVER TALKS", "b89af0", fade_in(F.u, .3))


@S("c06_june1", "Every")
def c26_wall(F):
    """June's room: the string wall, every red string ends at the tower"""
    c = F.set("june_room", (1000, 540, 1.1), (1180, 480, 1.5))
    F.ch(JUNE, 1950, YF, dict(face=-1, expr="determined", ra=(2.0, .1)))


@S("c06_n3")
def c27_june_points(F):
    """close: June's finger on the tower pin, Milo beside her looking at the wall"""
    c = F.set("june_room", (1250, 700, 1.35))
    F.ch(MILO, 1500, YF, dict(face=-1, expr="shock", look=(-1, -.6)))
    F.ch(JUNE, 1250, YF, dict(face=-1, expr="neutral", ra=(2.5, 0.)))


@S("c06_n3", "string")
def c28_string_macro(F):
    """macro: pins and string converge, a gold dot travels along each string into the tower"""
    c = F.set("june_room", (1180, 470, 3.2))
    r = random.Random(5)
    for k in range(10):
        a = (r.uniform(700, 1650), r.uniform(200, 900)); q = (F.u * .6 + k / 10) % 1
        c.new_path(); c.arc(lerp(a[0], 1180, q), lerp(a[1], 450, q), 6, 0, 7); fill(c, C(GOLD))
