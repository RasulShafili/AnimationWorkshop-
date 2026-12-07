"""strength c07–c09: day 13 General Hale + feather mode → day 16 the cargo ship, day 18 the sneeze, the helicopter → day 20 the desert bunker, calls home, Hale's weapon plan."""
from skit import *
from sets import _window


def night(F_, a=.2): tint(F_, (.05, .08, .2), a)


def _water_over(c, x0, x1, y, t, a=.85):
    """water band drawn OVER a wading character's legs"""
    c.rectangle(x0, y, x1 - x0, 400); c.set_source_rgba(.16, .45, .58, a); c.fill()
    for k in range(10): xx = x0 + (k * 97 + t * 60) % (x1 - x0); line(c, [(xx, y + 6), (xx + 50, y + 6)], (1, 1, 1, .5), 3)


def _family_living(F_, c, hale=True, heads=0.):
    """living room: Mom, Dad, Owen on the left, Hale + a soldier on the right"""
    sh = math.sin(F_.t * 8) * heads
    F_.ch(MOM, 760, YF, dict(face=1, expr="angry", la=HIPS, ra=HIPS, tilt=sh))
    F_.ch(DAD_HOME, 950, YF, dict(face=1, expr="determined", la=CROSS, ra=CROSS, tilt=-sh))
    owen(F_, 1130, YF, dict(face=1, expr="determined", la=DOWN, ra=DOWN, tilt=sh))
    if hale:
        F_.ch(HALE, 1560, YF, dict(face=-1, expr="neutral", la=DOWN, ra=(.6, 1.5), hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 30, hp[1] - 20, 60, 30, 6), fill(c_, C("4a5a2a")))}))
        F_.ch(SOLDIER, 1790, YF, dict(face=-1, expr="neutral", la=DOWN, ra=DOWN))


# ================================================================ c07 day 13 — Hale
@S("c07_n1", "Day")
def f01_trucks(F):
    """7 AM: three army trucks roll up and park in front of the house; DAY 13"""
    c = F.set("street", (1200, 800, 1.0))
    for k in range(3):
        x = lerp(-600 - k * 640, 500 + k * 640, ease(clamp(F.u / 2.5)))
        army_truck(c, x, YF + 120, .95, 1, F.t, 1 - clamp(F.u / 2.5))
    c = F.screen(); day_flip(F, 12, 13, .1); tag(c, 1560, 120, "7:00 AM", "ffd24a", 1, 48)


@S("c07_n1", "A")
def f02_knock(F):
    """at the front door: General Hale knocks very politely; name card"""
    c = F.set("street", cuq(1350, 2.2, 405))
    c.rectangle(900, 520, 700, 610); fill(c, C("e8d0a8")); c.new_path(); c.move_to(860, 530); c.line_to(1250, 330); c.line_to(1640, 530); fill(c, C("8a4a3a"))
    c.rectangle(1160, 800, 170, 320); fill(c, C("f4f0e6")); c.rectangle(1175, 815, 140, 305); fill(c, C("6a4a3a")); c.new_path(); c.arc(1290, 970, 9, 0, 7); fill(c, C("e8c040"))
    c.rectangle(1130, 1100, 230, 24); fill(c, C("b8b0a0")); c.rectangle(960, 640, 140, 120); fill(c, C("cfe2ea"))
    k = int(F.u * 3) % 2
    F.ch(HALE, 1420, YF, dict(face=-1, expr="neutral", la=DOWN, ra_to=(1325 if k else 1338, 860), look=(-1, 0)))
    c = F.screen(); name_card(c, 1350, 300, "GENERAL HALE", "army · very polite", "ffd24a", fade_in(F.u, lt(F, "c07_n1", "General")))


@S("c07_hale1")
def f03_hale(F):
    """living room: Hale explains, hat in hand; the family stands together"""
    c = F.set("living_room", (1270, 820, 1.25))
    _family_living(F, c)


@S("c07_hale1", "sneezing.")
def f04_sneeze_warn(F):
    """Hale close-up: 'by sneezing' — a little building cartoon falling over in a thought bubble"""
    c = F.set("living_room", cuq(1560, 2.3, 405))
    F.ch(HALE, 1560, YF, dict(face=-1, expr="determined", la=DOWN, ra=(1.3, 1.3)))
    c = F.screen()
    c.new_path(); c.arc(480, 330, 230, 0, 7); fill(c, C("f4f4f4"))
    for k, r_ in ((0, 30), (1, 18)): c.new_path(); c.arc(700 + k * 50, 520 + k * 36, r_, 0, 7); fill(c, C("f4f4f4"))
    q = ease(clamp(F.u / 1.2))
    c.save(); c.translate(520, 500); c.rotate(.9 * q); c.rectangle(-60, -260, 120, 260); fill(c, C("8a9aaa"))
    for y in range(-240, -20, 50):
        for x in (-40, 10): c.rectangle(x, y, 30, 30); fill(c, C("e8e0a0"))
    c.restore()
    font(c, 60); text(c, "ACHOO!", 300, 230, C("e8402a"))


@S("c07_n2", "Mom")
def f05_no(F):
    """Mom says no, Dad says no, you say no — three heads shaking"""
    c = F.set("living_room", (1270, 820, 1.25))
    _family_living(F, c, heads=.18)
    c = F.screen()
    for k, (x, w_) in enumerate(((760, "NO."), (950, "NO."), (1130, "NO."))):
        tag(c, int((x - 1270) * 1.25 + 960) - 40, 260, w_, "ff6a4a", fade_in(F.u, lt(F, "c07_n2", "says" if k < 2 else "say", k + 1 if k < 2 else 1)), 44)


@S("c07_n2", "You", 2)
def f06_feather(F):
    """feather mode: in the kitchen Owen lifts an egg with open fingers, slow, holding his breath"""
    c = F.set("kitchen", (1200, 840, 2.2))
    q = (math.sin(F.u * 1.2) + 1) / 2
    hy = lerp(1000, 955, q)
    r = owen(F, 1200, YF, dict(face=0, expr="determined", mouth="small", la_to=(1176, hy), ra_to=(1224, hy)))
    c.new_path(); ell(c, 1200, hy - 20, 17, 23); fill(c, C("f4ead8")); c.new_path(); ell(c, 1194, hy - 28, 5, 8); fill(c, (1, 1, 1), .7)
    fx, fy = 1500 + 40 * math.sin(F.t * 1.5), 700 + (F.u * 40) % 300
    c.save(); c.translate(fx, fy); c.rotate(.6 + .3 * math.sin(F.t * 2)); c.new_path(); ell(c, 0, 0, 14, 60); fill(c, C("f4f4f8")); line(c, [(0, -60), (0, 70)], C("c8c8d0"), 3); c.restore()
    c = F.screen(); tag(c, 260, 300, "FEATHER MODE", "c6ff4a", fade_in(F.u, .3), 44)
    for k, t_ in enumerate(("SLOW", "OPEN HANDS", "HOLD YOUR BREATH")): tag(c, 260, 380 + k * 64, "✓ " + t_, "f4f4f4", fade_in(F.u, .8 + k * .4), 32)


@S("c07_n3", "Then")
def f07_news_ship(F):
    """TV news: the biggest cargo ship in the world stuck sideways in the canal"""
    def cast(c_):
        cargo_ship(c_, 1200, 900, .85, 1, -.12)
    news(F, "canal", cast, "GIANT SHIP STUCK", "Canal blocked · could take weeks", (1200, 720, 1.0))


@S("c07_n3", "Four")
def f08_queue(F):
    """wide: the ship jammed bank to bank, a long line of ships waiting behind it"""
    c = F.set("canal", (1200, 700, 1.0), (1150, 700, 1.05))
    for k in range(6): cargo_ship(c, 1950 + k * 140, 700 - k * 6, .1, -1)
    cargo_ship(c, 1300, 900, .8, 1, -.16)
    c = F.screen(); tag(c, 300, 300, "400 METERS OF STEEL", "ffd24a", fade_in(F.u, .2), 44)
    tag(c, 300, 380, "1,000 SHIPS WAITING", "ff6a4a", pop(F, "c07_n3", "thousand"), 44)


# ================================================================ c08 day 16 — the ship, day 18 — the sneeze
@S("c08_n1", "Day")
def g01_wade(F):
    """Owen, tiny next to the bow, wades into the canal; DAY 16"""
    c = F.set("canal", (500, 780, 1.6))
    cargo_ship(c, 1300, 900, .8, 1, -.16)
    x = lerp(160, 360, ease(clamp(F.u / 2))); y = lerp(1040, 1000, ease(clamp(F.u / 2)))
    owen(F, x, y, dict(face=1, expr="determined", la=DOWN, ra=DOWN), 110)
    _water_over(c, 0, 900, max(y - 30, 970) if F.u > 1 else 1040, F.t, .7)
    c = F.screen(); day_flip(F, 15, 16, .1)


@S("c08_n1", "put")
def g02_shoulder(F):
    """close: shoulder against the red-and-blue steel wall of the bow, palms flat"""
    c = F.set("canal", (900, 820, 2.4))
    c.rectangle(980, 300, 900, 900); fill(c, C("2a3a5a")); c.rectangle(980, 900, 900, 300); fill(c, C("b83a2a"))
    for y in range(340, 900, 80): line(c, [(980, y), (1880, y)], (0, 0, 0, .15), 3)
    owen(F, 905, 1030, dict(face=1, expr="determined", lean=.45, la_to=(978, 880), ra_to=(978, 930), ll=(-.55, .2), rl=(.35, .1)), 300, strain=1)
    _water_over(c, 400, 1400, 930, F.t, .75)


@S("c08_n1", "The")
def g03_slide(F):
    """wide: the ship slowly swings back to the middle of the canal; foam at the bow"""
    c = F.set("canal", (1200, 700, 1.0))
    q = ease(clamp(F.u / (F.D * .9)))
    cargo_ship(c, 1300 - 60 * q, 900, .8, 1, lerp(-.16, 0, q))
    splash(c, 420, 950, F.u, .2, .8)
    owen(F, 420 + 40 * q, 1000, dict(face=1, expr="determined", lean=.35, la=(1.5, .1), ra=(1.45, .1)), 90)
    _water_over(c, 0, 900, 975, F.t, .6)


@S("c08_n1", "every")
def g04_sailors(F):
    """on deck: sailors jump and cheer, caps in the air"""
    c = F.set("canal", (1300, 560, 1.4))
    cargo_ship(c, 1240, 900, .8, 1, 0)
    for k, x in enumerate((1000, 1150, 1450, 1600)):
        F.ch(SAILOR, x, 717, dict(face=0 if k % 2 else (1 if x < 1300 else -1), expr="happy", mouth="open", la=(2.6, .3), ra=(2.4, .3), bob=-abs(math.sin(F.t * 7 + k)) * 18), 130)
    c = F.screen(); big_word(c, W / 2, 200, "HERO", "ffd24a", fade_in(F.u, .5), 120)


@S("c08_n2", "You")
def g05_screens(F):
    """a wall of TV screens, every one showing Owen and the ship"""
    c = F.dark((.05, .05, .08))
    for k in range(9):
        x = 340 + (k % 3) * 620; y = 230 + (k // 3) * 310; a_ = fade_in(F.u, k * .12)
        if a_ <= 0: continue
        def scr(c_, x0, y0, w, h, k=k):
            c_.set_source_rgb(*C(["3a6a8a", "8a6a3a", "3a8a6a"][k % 3])); c_.paint()
            cargo_ship(c_, x0 + w * .6, y0 + h * .75, .12, 1); font(c_, 24); text(c_, ["HERO KID", "SHIP FREED", "WHO IS OWEN?"][k % 3], x0 + 16, y0 + 36, (1, 1, 1))
        big_screen(c, x, y, 560, 270, scr)


@S("c08_n2", "on")
def g06_cold(F):
    """his own street: Owen with a red nose, a tissue box, sniffling"""
    c = F.set("street", (1200, 860, 2.2))
    r = owen(F, 1200, YF, dict(face=0, expr="sad", la=(.5, 1.6), ra=(.9, 1.6)))
    hp = r["hands"]["ra"]; c.new_path(); ell(c, hp[0], hp[1] - 14, 26, 20); fill(c, C("f8f8fa"))
    hx, hy = r["head"]; c.new_path(); c.arc(hx, hy + r["R"] * .25, r["R"] * .18, 0, 7); fill(c, C("e85a5a"))
    c = F.screen(); tag(c, 1250, 330, "A COLD.", "ffd24a", fade_in(F.u, .4), 48)


@S("c08_n3", "Day")
def g07_coming(F):
    """DAY 18: the sneeze builds — head tilts back, eyes squeeze, neighbours look over"""
    c = F.set("street", (1200, 840, 1.6))
    q = clamp(F.u / F.D)
    crowd_row(F, [700, 1700], YF, seed=55, h=380, faces=[1, -1], expr="worried")
    owen(F, 1200, YF, dict(face=0, expr="tired", blink=q, lean=-.12 * q, tilt=-.2 * q, la=(.4, .9), ra=(.4, .9)))
    c = F.screen(); day_flip(F, 17, 18, .1); big_word(c, W / 2, 230, "AH… AHH…", "f4f4f4", fade_in(F.u, .8), 90)


@S("c08_n3", "You", 3)
def g08_sneeze(F):
    """ACHOO: shock ring, every window on the street blows out, glass flies"""
    c = F.set("street", (1200, 720, 1.0)); shake(F, 18, 0, .6)
    for k, x in enumerate((130, 450, 770, 1090, 1410, 1730, 2050)):
        blown_window(c, x + 60, 600, 90, 90, clamp(F.u / .2))
        shards(c, x + 100, 640, F.u, .05 + k * .02, 14, 420, k)
    shock_ring(c, 1200, 900, F.u, 0, .7, 1500, a=.9, sq=.5)
    owen(F, 1200, YF, dict(face=0, expr="shock", mouth="open", lean=.1, la=(.4, .6), ra=(.4, .6)))
    smoke(c, 1200, 820, F.u, amt=.6, spread=2.0, col=(.95, .95, 1))
    c = F.screen(); big_word(c, W / 2, 200, "ACHOO!", "ff5a3a", 1 - clamp((F.u - 1.2) / .4), 160, 0)


@S("c08_n3", "Car")
def g09_alarms(F):
    """car alarms for three blocks — cars flashing orange along the street"""
    c = F.set("street", (1200, 840, 1.2))
    for k, x in enumerate((300, 900, 1500, 2100)):
        car(c, x, YF + 120, 1.2, 1 if k % 2 else -1, ["4a6ad0", "e8b020", "3a8a4a", "8a3ab0"][k])
        if int(F.t * 4 + k) % 2: glow(c, x - 230, YF + 40, 90, "ffb030", .7); glow(c, x + 230, YF + 40, 90, "ffb030", .7)
    for k in range(3): blown_window(c, 130 + 640 * k + 60, 600, 90, 90)
    c = F.screen(); tag(c, 300, 300, "CAR ALARMS · 3 BLOCKS", "ffd24a", fade_in(F.u, .2), 40)


@S("c08_n3", "Mr.")
def g10_fence(F):
    """Mr. Patel's whole fence sails over the hills toward the next town"""
    c = F.set("hill_road", (1200, 640, 1.0))
    q = F.u / F.D
    c.save(); c.translate(lerp(300, 2000, q), lerp(700, 300, q) - 200 * math.sin(q * math.pi)); c.rotate(q * 6)
    for k in range(8): c.rectangle(-200 + k * 52, -70, 30, 140); fill(c, C("f4f4f4"))
    c.rectangle(-210, -40, 440, 18); fill(c, C("e8e8e8")); c.rectangle(-210, 20, 440, 18); fill(c, C("e8e8e8")); c.restore()
    c = F.screen(); tag(c, 1300, 900, "NEXT TOWN →", "ffd24a", fade_in(F.u, .4), 40)


@S("c08_owen4")
def g11_sorry(F):
    """Owen in the wrecked street, hands up, apologising to the neighbours"""
    c = F.set("street", (1200, 860, 1.7))
    for k in range(3): blown_window(c, 130 + 320 * (k + 2) + 60, 600, 90, 90)
    owen(F, 1200, YF, dict(face=-1, expr="sad", la=(1.6, 1.2), ra=(1.5, 1.3)))
    crowd_row(F, [800, 950], YF, seed=56, h=380, faces=[1, 1], expr="shock")


@S("c08_n4", "Nobody")
def g12_ok(F):
    """neighbours check each other: thumbs up, nobody is hurt"""
    c = F.set("street", (1200, 820, 1.3))
    crowd_row(F, [700, 900, 1500, 1700], YF, seed=57, h=380, faces=[1, 1, -1, -1], expr="happy")
    owen(F, 1200, YF, dict(face=0, expr="worried", la=DOWN, ra=DOWN))
    c = F.screen(); tag(c, 300, 300, "NOBODY HURT", "c6ff4a", fade_in(F.u, .3), 44)


@S("c08_n4", "But")
def g13_roof(F):
    """night: Owen alone on the roof, knees up, looking at the town lights"""
    c = F.set("roofs_night", (1200, 760, 1.3))
    c.rectangle(800, 830, 900, 40); fill(c, C("3a3a4a"))
    owen(F, 1200, 900, dict(face=1, sit=1, expr="sad", la=(.4, .5), ra=(.4, .5), look=(1, .2)))
    night(F, .1)


@S("c08_n4", "You", 2)
def g14_call(F):
    """phone at his ear (held very gently with two fingers): 'Okay. Come get me.'"""
    c = F.set("roofs_night", (1200, 760, 2.4))
    c.rectangle(900, 830, 700, 40); fill(c, C("3a3a4a"))
    g = geo(OWEN, 1200, 900, dict(face=1, sit=1)); hx, hy = g["head"]
    phone_hand(c, (hx - g["R"] * .1, hy + g["R"] * .55), 1.2, ang=-.2)
    r = owen(F, 1200, 900, dict(face=1, sit=1, expr="sad", ra_to=(hx - g["R"] * .1, hy + g["R"] * .7), la=(.4, .5)))
    night(F, .1)


@S("c08_n4", "He")
def g15_heli(F):
    """the helicopter lifts off; Owen hangs on the OUTSIDE by the skid so he won't break it"""
    c = F.set("sky_night", (1200, 640, 1.0))
    q = F.u / F.D; hx, hy = lerp(900, 1500, q), lerp(560, 360, q) + 10 * math.sin(F.t * 3)
    helicopter(c, hx, hy, 1.8, F.t)
    for sx in (-70, 70): line(c, [(hx + sx, hy + 95), (hx + sx * 1.15, hy + 160)], C("1e2226"), 9)
    line(c, [(hx - 190, hy + 160), (hx + 170, hy + 160)], C("2a2e34"), 12)
    hang(F, OWEN, (hx - 40, hy + 160), (hx + 40, hy + 160), dict(expr="determined"), 250, swing=math.sin(F.t * 2) * .5)
    c = F.screen(); tag(c, 260, 300, "OUTSIDE. SO IT WON'T BREAK.", "ffd24a", fade_in(F.u, lt(F, "c08_n4", "outside,")), 36)


# ================================================================ c09 day 20 — the bunker
@S("c09_n1", "Day")
def h01_base(F):
    """the desert base: bunker dome, fence, radar; the helicopter lands; DAY 20"""
    c = F.set("base_ext", (1200, 740, 1.0), (1150, 760, 1.08))
    helicopter(c, 2200, lerp(700, 1000, ease(clamp(F.u / 2))), 1.4, F.t)
    c = F.screen(); day_flip(F, 19, 20, .1); big_word(c, W / 2, 230, "x1,048,576", "ff5a3a", fade_in(F.u, .7), 110)


@S("c09_n1", "three")
def h02_map(F):
    """map insert: a dotted line from home to the base — 300 MILES"""
    c = F.dark((.08, .1, .12))
    c.new_path(); rrect(c, 260, 140, 1400, 800, 30); fill(c, C("d8c8a0"))
    for k in range(6): c.new_path(); ell(c, 500 + k * 200, 300 + (k % 3) * 160, 140, 60); fill(c, C("c8b888"))
    q = ease(clamp(F.u / 1.6))
    x0, y0, x1, y1 = 450, 760, 1450, 330
    for k in range(int(30 * q)): t_ = k / 30; c.new_path(); c.arc(lerp(x0, x1, t_), lerp(y0, y1, t_) - 120 * math.sin(t_ * math.pi), 8, 0, 7); fill(c, C("e8402a"))
    c.new_path(); c.arc(x0, y0, 22, 0, 7); fill(c, C("2a6ab0")); font(c, 40); text(c, "HOME", x0 - 50, y0 + 70, C("1a1a2a"))
    c.new_path(); c.arc(x1, y1, 22, 0, 7); fill(c, C("5a6a3a")); text(c, "BASE 7", x1 - 70, y1 - 40, C("1a1a2a"))
    big_word(c, W / 2, 560, "300 MILES", "ffd24a", fade_in(F.u, 1.4), 110, 0)


@S("c09_n1", "The")
def h03_walls(F):
    """inside the bunker: two-meter walls covered in Owen's hand prints"""
    c = F.set("bunker", (1200, 760, 1.3))
    for k, (x, y, a_) in enumerate(((600, 600, .2), (760, 760, -.3), (1650, 640, .1), (1800, 820, .4), (980, 520, 0), (1450, 900, -.2))):
        handprint(c, x, y, 1.3, 1, a_)
    owen(F, 1200, YF, dict(face=-1, expr="sad", la=DOWN, ra_to=(1050, 800)))
    if F.u > .6: handprint(c, 1030, 800, 1.3, clamp((F.u - .6) / .3))
    c = F.screen(); tag(c, 260, 300, "WALLS: 2 METERS THICK", "ffd24a", fade_in(F.u, .2), 40)


def _call_screen(c, x0, y0, w, h, who="TESS", t=0.):
    """video call: Tess (or Mia with bunny) at home"""
    c.set_source_rgb(*C("8a6a9a")); c.paint()
    _window(c, x0 + w * .6, y0 + h * .1, w * .3, h * .45)
    if who == "TESS": draw_char(c, TESS, x0 + w / 2, y0 + h + .38 * h, h * .95, dict(face=0, expr="worried"), t)
    else:
        draw_char(c, TESS, x0 + w / 2 + 170, y0 + h + .38 * h, h * .95, dict(face=-1, expr="happy"), t)
        r = draw_char(c, MIA, x0 + w / 2 - 110, y0 + h + .1 * h, h * .66, dict(face=0, expr="happy", la=(.9, 1.9), ra=(.9, 1.9)), t)
        bunny(c, x0 + w / 2 - 110, y0 + h * .92, .9 * h / 500)


@S("c09_n2", "Every")
def h04_tess_call(F):
    """bunker night: Owen on the floor in front of a big screen, Tess on the video call"""
    c = F.set("bunker", (1200, 760, 1.25))
    big_screen(c, 1200, 520, 820, 460, lambda c_, x, y, w, h: _call_screen(c_, x, y, w, h, "TESS", F.t))
    c.new_path(); rrect(c, 520, YF - 72, 180, 72, 8); fill(c, C("5a6a3a"))
    owen(F, 600, YF, dict(face=1, sit=1, expr="happy", la=(.3, .5), ra=(.3, .5)))
    night(F, .1)


@S("c09_n2", "Mia")
def h05_bunny(F):
    """the screen: Mia holds her bunny up so the bunny can say goodnight too"""
    c = F.set("bunker", (1200, 470, 1.9))
    big_screen(c, 1200, 520, 820, 460, lambda c_, x, y, w, h: _call_screen(c_, x, y, w, h, "MIA", F.t))
    c = F.screen(); big_word(c, W / 2, 110, "\"GOODNIGHT, OWEN!\"", "f4f4f4", fade_in(F.u, 1.0), 56, 0)


@S("c09_tess2")
def h06_promise(F):
    """Tess on the screen, serious: promise me you won't jump; Owen nods"""
    c = F.set("bunker", (1200, 680, 1.5))
    big_screen(c, 1200, 520, 820, 460, lambda c_, x, y, w, h: _call_screen(c_, x, y, w, h, "TESS", F.t))
    c.new_path(); rrect(c, 680, YF - 72, 180, 72, 8); fill(c, C("5a6a3a"))
    owen(F, 760, YF, dict(face=1, sit=1, expr="worried", la=(.3, .5), ra=(.3, .5)))
    c = F.screen(); big_word(c, W / 2, 110, "DON'T JUMP", "ff6a4a", pop(F, "c09_tess2", "jump."), 70, 0)


@S("c09_n3", "But")
def h07_targets(F):
    """Hale at the war-room screen: bridges, bases, enemy ships marked in red"""
    c = F.set("bunker", (1250, 700, 1.15))
    def scr(c_, x, y, w, h):
        c_.set_source_rgb(*C("0e1a24")); c_.paint()
        for k in range(10): line(c_, [(x, y + k * h / 10), (x + w, y + k * h / 10)], (.2, .5, .6, .3), 2)
        for k, (px, py, lab) in enumerate(((.2, .3, "BRIDGE"), (.55, .6, "BASE"), (.8, .35, "SHIPS"), (.35, .75, "BRIDGE"))):
            if F.u > .3 + k * .35:
                c_.new_path(); c_.arc(x + w * px, y + h * py, 26, 0, 7); c_.set_source_rgb(*C("ff3a3a")); c_.set_line_width(5); c_.stroke()
                font(c_, 24); text(c_, lab, x + w * px + 34, y + h * py + 8, C("ff6a6a"))
    big_screen(c, 1200, 500, 900, 480, scr)
    F.ch(HALE, 1780, YF, dict(face=-1, expr="smug", ra_to=(1640, 640), la=DOWN))
    owen(F, 700, YF, dict(face=1, expr="worried", la=DOWN, ra=DOWN))


@S("c09_hale2")
def h08_hale_cu(F):
    c = F.set("bunker", cuq(1780, 2.3, 405))
    F.ch(HALE, 1780, YF, dict(face=-1, expr="smug", la=DOWN, ra=(1.4, 1.1)))
    c = F.screen(); big_word(c, W / 2 - 200, 220, "\"A WEAPON\"", "ff5a3a", pop(F, "c09_hale2", "weapon"), 90)


@S("c09_owen5")
def h09_no(F):
    """Owen close-up, firm: I'm not a weapon"""
    c = F.set("bunker", cuq(700, 2.4))
    owen(F, 700, YF, dict(face=1, expr="angry", la=DOWN, ra=DOWN))
