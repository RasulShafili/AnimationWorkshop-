"""strength c07–c09: day 13 General Hale + feather mode → day 16 the cargo ship, day 18 the sneeze, the helicopter → day 20 the desert bunker, calls home, Hale's weapon plan."""
from skit import *
from sets import _window


def night(F_, a=.2): tint(F_, (.05, .08, .2), a)


def _water_over(c, x0, x1, y, t, a=.85, y1=None):
    """water band drawn OVER a wading character's legs (down to y1, e.g. the near bank line)"""
    c.rectangle(x0, y, x1 - x0, (y1 or y + 400) - y); c.set_source_rgba(.16, .45, .58, a); c.fill()
    for k in range(10): xx = x0 + (k * 97 + t * 60) % (x1 - x0); line(c, [(xx, y + 6), (xx + 50, y + 6)], (1, 1, 1, .5), 3)


HALE_P = dict(expr="neutral", mouth="smile")      # owner: Hale friendly closed smile, never the big grin


def _move_cushion(c):
    """the MID sofa's yellow cushion sat right behind Dad's head: paint it out, put it on the far right end of the sofa"""
    c.new_path(); rrect(c, 876, 726, 98, 84, 18); fill(c, C("5a8a9a"))
    c.new_path(); rrect(c, 850, 800, 180, 100, 24); fill(c, C("6a9aaa"))
    c.new_path(); rrect(c, 1345, 730, 90, 80, 20); fill(c, C("f0c040"))


def _family_living(F_, c, hale=True, heads=0.):
    """living room: Mom, Dad, Owen on the left, Hale + a soldier on the right"""
    _move_cushion(c)
    sh = math.sin(F_.t * 8) * heads
    F_.ch(MOM, 760, YF, dict(face=1, expr="angry", la=HIPS, ra=HIPS, tilt=sh))
    F_.ch(DAD_HOME, 950, YF, dict(face=1, expr="determined", la=CROSS, ra=CROSS, tilt=-sh))
    owen(F_, 1130, YF, dict(face=1, expr="determined", la=DOWN, ra=DOWN, tilt=sh))
    if hale:
        F_.ch(HALE, 1560, YF, dict(HALE_P, face=-1, la=DOWN, ra=(.6, 1.5), hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 30, hp[1] - 20, 60, 30, 6), fill(c_, C("4a5a2a")))}))
        F_.ch(SOLDIER, 1790, YF, dict(face=-1, expr="neutral", la=DOWN, ra=DOWN))


# ================================================================ c07 day 13 — Hale
@S("c07_n1", "Day")
def f01_trucks(F):
    """7 AM: three army trucks roll up and park in front of the house; DAY 13"""
    c = F.set("street", (1200, 800, 1.0))
    for k in range(3):
        x = lerp(-800 - k * 760, 430 + k * 760, ease(clamp(F.u / 2.5)))
        army_truck(c, x, YF + 120, 1.33, 1, F.t, 1 - clamp(F.u / 2.5))
    c = F.screen(); day_flip(F, 12, 13, .1); tag(c, 1560, 120, "7:00 AM", "ffd24a", 1, 48)


@S("c07_n1", "A")
def f02_knock(F):
    """at the front door: General Hale knocks very politely; name card"""
    c = F.set("street", cuq(1350, 2.2, 405))
    c.rectangle(900, 520, 700, 610); fill(c, C("e8d0a8")); c.new_path(); c.move_to(860, 530); c.line_to(1250, 330); c.line_to(1640, 530); fill(c, C("8a4a3a"))
    c.rectangle(1160, 800, 170, 320); fill(c, C("f4f0e6")); c.rectangle(1175, 815, 140, 305); fill(c, C("6a4a3a")); c.new_path(); c.arc(1290, 970, 9, 0, 7); fill(c, C("e8c040"))
    c.rectangle(1130, 1100, 230, 24); fill(c, C("b8b0a0")); c.rectangle(960, 640, 140, 120); fill(c, C("cfe2ea"))
    k = int(F.u * 3) % 2
    F.ch(HALE, 1420, YF, dict(HALE_P, face=-1, la=DOWN, ra_to=(1325 if k else 1338, 860), look=(-1, 0)))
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
        cargo_ship(c_, 1100, 900, .85, 1, .12)
    news(F, "canal", cast, "GIANT SHIP STUCK", "Canal blocked · could take weeks", (1200, 720, 1.0))


@S("c07_n3", "Four")
def f08_queue(F):
    """wide: the ship jammed bank to bank, a long line of ships waiting behind it"""
    c = F.set("canal", (1200, 700, 1.0), (1150, 700, 1.05))
    for k in range(6): cargo_ship(c, 1950 + k * 140, 700 - k * 6, .1, -1)
    cargo_ship(c, 1150, 900, .8, 1, .16)
    c = F.screen(); tag(c, 300, 300, "400 METERS OF STEEL", "ffd24a", fade_in(F.u, .2), 44)
    tag(c, 300, 380, "1,000 SHIPS WAITING", "ff6a4a", pop(F, "c07_n3", "thousand"), 44)


# ================================================================ c08 day 16 — the ship, day 18 — the sneeze
@S("c08_n1", "Day")
def g01_wade(F):
    """Owen, tiny next to the bow, wades into the canal; DAY 16"""
    c = F.set("canal", (1800, 800, 1.6))
    cargo_ship(c, 1150, 900, .8, 1, .16)                                  # bow (right end) grounded in the near bank
    x = lerp(2330, 2050, ease(clamp(F.u / 2))); y = lerp(1040, 1000, ease(clamp(F.u / 2)))
    owen(F, x, y, dict(face=-1, expr="determined", la=DOWN, ra=DOWN), 110)
    _water_over(c, 1500, 2400, max(y - 30, 970) if F.u > 1 else 1040, F.t, .7, 1036)
    c = F.screen(); day_flip(F, 15, 16, .1)


@S("c08_n1", "put")
def g02_shoulder(F):
    """close: shoulder against the red-and-blue steel wall of the bow, palms flat"""
    c = F.set("canal", (1500, 820, 2.4))
    c.new_path(); c.move_to(400, 300); c.line_to(1360, 300); c.curve_to(1420, 600, 1420, 900, 1380, 1200); c.line_to(400, 1200); fill(c, C("2a3a5a"))   # bow plating, curved stem
    c.new_path(); c.move_to(400, 900); c.line_to(1417, 900); c.curve_to(1412, 1000, 1400, 1100, 1380, 1200); c.line_to(400, 1200); fill(c, C("b83a2a"))
    for y in range(340, 900, 80): line(c, [(400, y), (1360 + 50 * (y - 300) / 600, y)], (0, 0, 0, .15), 3)
    owen(F, 1495, 1030, dict(face=-1, expr="determined", lean=-.45, la_to=(1418, 880), ra_to=(1418, 930), ll=(.55, .2), rl=(-.35, .1)), 300, strain=1)
    _water_over(c, 400, 2400, 930, F.t, .75)


@S("c08_n1", "The", 3)
def g03_slide(F):
    """wide: the ship slowly swings back to the middle of the canal; foam at the bow"""
    c = F.set("canal", (1200, 700, 1.0))
    q = ease(clamp(F.u / (F.D * .9)))
    X = 1150 - 60 * q; A = lerp(.16, 0, q)
    cargo_ship(c, X, 900, .8, 1, A)
    bx = X + 700 * math.cos(A) + 40                                       # just past the bow stem
    splash(c, bx, 950, F.u, .2, .8)
    owen(F, bx, 1000, dict(face=-1, expr="determined", lean=-.35, la=(1.5, .1), ra=(1.45, .1)), 90)
    _water_over(c, bx - 300, bx + 300, 975, F.t, .6, 1036)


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
    """his own street: Owen with a red nose, shivering, wiping his nose with a tissue, sniffling"""
    c = F.set("street", (1200, 860, 2.0), (1200, 840, 2.35))
    x = 1200 + 3 * math.sin(F.t * 38)                            # shiver
    w = clamp((F.u - .9) / .4) * (1 - clamp((F.u - 2.6) / .4))   # tissue up to the nose, then down
    sn = max(0., math.sin(F.u * 5.5)) ** 6 if F.u > 3 else 0.     # sniffles
    g = geo(OWEN, x, YF, dict(face=0)); hx, hy = g["head"]; R = g["R"]
    nose = (hx + 6 * math.sin(F.t * 9) * w, hy + R * .3)
    rhand = (lerp(1290, nose[0] + 16, w), lerp(1010, nose[1] + 34, w))
    r = owen(F, x, YF - 8 * sn, dict(face=0, expr="sad", tilt=-.08 * sn + .03 * math.sin(F.t * 30), la_to=(1150 + 4 * math.sin(F.t * 40), 960), ra_to=rhand, blink=sn * .8))
    hp = r["hands"]["ra"]; c.new_path(); ell(c, hp[0], hp[1] - 10, 22, 17); fill(c, C("f8f8fa"))
    hx, hy = r["head"]; c.new_path(); c.arc(hx, hy + r["R"] * .25, r["R"] * .18, 0, 7); fill(c, C("e85a5a"))
    for k in range(3):                                             # cold breath puffs
        q = (F.u * .8 + k / 3) % 1; c.new_path(); c.arc(hx + 40 + 80 * q, hy + r["R"] * .6 - 30 * q, 10 + 26 * q, 0, 7); fill(c, (1, 1, 1), .35 * (1 - q))
    c = F.screen(); tag(c, 1250, 330, "A COLD.", "ffd24a", fade_in(F.u, .4), 48)
    if sn > .3: big_word(c, 1300, 460, "*sniff*", "f4f4f4", sn, 54)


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
    """'You can't.' — scrunch AH… AH…, then on 'sneeze' ACHOO: shock ring; on 'Every window' the windows blow out"""
    ts = lt(F, "c08_n3", "sneeze."); tw = lt(F, "c08_n3", "Every")
    c = F.set("street", (1200, 780, 1.25), (1200, 720, 1.0))
    if F.u >= ts: shake(F, 18, ts, ts + .7)
    qa = clamp(F.u / max(ts, .1))                                   # build-up 0 → 1
    for k, x in enumerate((130, 450, 770, 1090, 1410, 1730, 2050)):
        if F.u >= tw: blown_window(c, x + 60, 600, 90, 90, clamp((F.u - tw) / .15))
        shards(c, x + 100, 640, F.u, tw + k * .03, 14, 420, k)
    shock_ring(c, 1200, 900, F.u, ts, .7, 1500, a=.9, sq=.5)
    if F.u < ts:
        owen(F, 1200, YF, dict(face=0, expr="tired", blink=.6 + .4 * qa, mouth="o", lean=-.1 * qa, tilt=-.18 * qa + .04 * math.sin(F.t * 14), la=(.4 + .3 * qa, .9), ra=(.4 + .3 * qa, .9)))
    else:
        owen(F, 1200, YF, dict(face=0, expr="shock" if F.u > ts + .5 else "tired", blink=0 if F.u > ts + .5 else 1, mouth="open", lean=.12, la=(.4, .6), ra=(.4, .6)))
        smoke(c, 1200, 820, F.u - ts, amt=.6, spread=2.0, col=(.95, .95, 1))
    c = F.screen()
    if F.u < ts: big_word(c, W / 2, 210, "AH…" if F.u < ts * .5 else "AH… AHH…", "f4f4f4", 1, 90 + 30 * qa)
    else: big_word(c, W / 2, 200, "ACHOO!", "ff5a3a", 1 - clamp((F.u - ts - 1.2) / .4), 160, 0)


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


def _town_night(F_, c, t):
    """small-town night view from Owen's roof: low houses with lit windows, a street of blown-out windows, lamps, a car"""
    g = cairo.LinearGradient(0, 0, 0, 760); g.add_color_stop_rgb(0, *C("0a1030")); g.add_color_stop_rgb(1, *C("2a3460"))
    c.rectangle(-400, -400, 3400, 1300); c.set_source(g); c.fill()
    rr = random.Random(7)
    for k in range(70):
        sx, sy = rr.uniform(-300, 2700), rr.uniform(-200, 480); tw_ = .5 + .5 * math.sin(t * rr.uniform(1, 3) + k)
        c.new_path(); c.arc(sx, sy, rr.uniform(1.5, 3.5), 0, 7); fill(c, (1, 1, .9), .35 + .5 * tw_)
    glow(c, 1850, 170, 160, "f4f0d0", .25); c.new_path(); c.arc(1850, 170, 55, 0, 7); fill(c, C("f4f0d8"))
    c.new_path(); c.move_to(-400, 600)                                   # far hills
    for x in range(-400, 3000, 200): c.line_to(x, 560 - 50 * math.sin(x * .004) - 25 * math.sin(x * .011))
    c.line_to(3000, 900); c.line_to(-400, 900); fill(c, C("1a2240"))
    for k in range(26):                                                  # far row: tiny houses, tiny lights
        x = -300 + k * 120 + rr.uniform(-20, 20); w_ = rr.uniform(70, 100); h_ = rr.uniform(40, 60); b = 640
        c.rectangle(x, b - h_, w_, h_); fill(c, C("222a48")); c.new_path(); c.move_to(x - 8, b - h_); c.line_to(x + w_ / 2, b - h_ - 30); c.line_to(x + w_ + 8, b - h_); fill(c, C("1c2240"))
        if rr.random() < .7: c.rectangle(x + w_ * .35, b - h_ * .6, 14, 14); fill(c, C("ffd890"), .8)
    c.rectangle(-400, 640, 3400, 30); fill(c, C("1e2440"))
    for k in range(13):                                                  # near row: the street that lost its windows
        x = -260 + k * 230; w_ = 180; h_ = 120 + (k % 3) * 22; b = 780
        col = ["3a3450", "34405a", "40384e", "2e3a52"][k % 4]
        c.rectangle(x, b - h_, w_, h_); fill(c, C(col))
        c.new_path(); c.move_to(x - 14, b - h_); c.line_to(x + w_ / 2, b - h_ - 62); c.line_to(x + w_ + 14, b - h_); fill(c, C("26203a"))
        c.rectangle(x + 76, b - 52, 28, 52); fill(c, C("1e1a2a"))           # door
        for wx in (x + 22, x + 128):
            wy = b - h_ + 28
            if k % 3 == 1 or (k * 7 + int(wx)) % 4 == 0:                 # blown-out window: dark hole, shards, a plank
                c.rectangle(wx, wy, 32, 32); fill(c, C("12121c"))
                for j in range(3): c.new_path(); c.move_to(wx + (0 if j % 2 else 32), wy + 4 + j * 9); c.line_to(wx + 16, wy + 2); c.line_to(wx + (0 if j % 2 else 32), wy + 12 + j * 9); fill(c, (.8, .9, 1, .5))
                c.save(); c.translate(wx + 16, wy + 16); c.rotate(.5 if k % 2 else -.4); c.rectangle(-24, -4, 48, 8); fill(c, C("8a6a4a")); c.restore()
            else:
                fl = .85 + .15 * math.sin(t * 7 + k) if k == 5 else 1
                glow(c, wx + 16, wy + 16, 30, "ffd890", .3 * fl); c.rectangle(wx, wy, 32, 32); fill(c, C("ffd890"), fl)
                line(c, [(wx + 16, wy), (wx + 16, wy + 32)], C("6a5030"), 2)
    c.rectangle(-400, 780, 3400, 50); fill(c, C("2a2a36"))               # the street
    for x in range(-200, 2800, 360):                                     # lamps
        line(c, [(x, 830), (x, 700)], C("4a4a56"), 5); glow(c, x, 700, 70, "ffd27a", .45); c.new_path(); c.arc(x, 700, 7, 0, 7); fill(c, C("fff0c0"))
    cx_ = -300 + (t * 160) % 3200                                        # a car rolling past, headlights on
    c.new_path(); rrect(c, cx_ - 50, 790, 100, 26, 8); fill(c, C("5a2a2a")); c.new_path(); rrect(c, cx_ - 30, 776, 56, 18, 6); fill(c, C("4a2424"))
    glow(c, cx_ + 54, 804, 40, "fff4c0", .6)
    g = cairo.LinearGradient(0, 560, 0, 830); g.add_color_stop_rgba(0, .1, .14, .3, 0); g.add_color_stop_rgba(1, .1, .14, .3, .25); c.rectangle(-400, 560, 3400, 270); c.set_source(g); c.fill()


def _own_roof(c, x0=-400, x1=3000):
    """Owen's house: roof edge (gutter) he sits on, shingles behind him, siding + a lit window below"""
    c.rectangle(x0, 830, x1 - x0, 600); fill(c, C("4a4258"))                     # siding
    for y in range(880, 1400, 34): line(c, [(x0, y), (x1, y)], (0, 0, 0, .18), 2)
    c.rectangle(1460, 960, 170, 150); fill(c, C("ffd890"), .9); c.rectangle(1450, 950, 190, 10); fill(c, C("e8e0d0"))
    line(c, [(1545, 960), (1545, 1110)], C("6a5030"), 4); line(c, [(1460, 1035), (1630, 1035)], C("6a5030"), 4)
    c.rectangle(x0, 820, x1 - x0, 28); fill(c, C("5a5468")); c.rectangle(x0, 846, x1 - x0, 10); fill(c, (0, 0, 0), .25)   # gutter edge


@S("c08_n4", "But")
def g13_roof(F):
    """night: Owen alone on the edge of his roof, looking at the small town's lit windows and the broken-window street"""
    c = F.set("roofs_night", (1200, 700, 1.3), (1230, 690, 1.4))
    _town_night(F, c, F.t); _own_roof(c)
    br = .5 + .5 * math.sin(F.t * 1.6)
    owen(F, 1200, 900, dict(face=1, sit=1, expr="sad", la=(.35, .5), ra=(.4 + .05 * br, .5), tilt=.04 * br, look=(1, .1 + .1 * br)))
    night(F, .1)


@S("c08_n4", "You", 2)
def g14_call(F):
    """phone at his ear (held very gently with two fingers): 'Okay. Come get me.'"""
    c = F.set("roofs_night", (1200, 740, 2.3), (1200, 730, 2.5))
    _town_night(F, c, F.t); _own_roof(c)
    g = geo(OWEN, 1200, 900, dict(face=1, sit=1)); hx, hy = g["head"]
    phone_hand(c, (hx - g["R"] * .1, hy + g["R"] * .55), 1.2, ang=-.2)
    r = owen(F, 1200, 900, dict(face=1, sit=1, expr="sad", ra_to=(hx - g["R"] * .1, hy + g["R"] * .7), la=(.4, .5), blink=1 if (F.t % 3) < .12 else 0))
    night(F, .1)


def _heli(c, x, y, s, t):
    """army helicopter (faces right): rotor blur + blades, spinning tail rotor, skids on struts, searchlight, blinking nav lights.
    Returns the skid bar's y (world)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    g = cairo.LinearGradient(110, 40, 340, 520); g.add_color_stop_rgba(0, 1, .97, .8, .35); g.add_color_stop_rgba(1, 1, .97, .8, 0)   # searchlight
    c.new_path(); c.move_to(105, 38); c.line_to(120, 42); c.line_to(420, 560); c.line_to(120, 560); c.close_path(); c.set_source(g); c.fill()
    c.new_path(); c.move_to(-140, -18); c.line_to(-345, -38); c.line_to(-345, -22); c.line_to(-140, 14); c.close_path(); fill(c, C("3e4a30"))   # tail boom
    c.new_path(); c.move_to(-330, -30); c.line_to(-370, -100); c.line_to(-350, -100); c.line_to(-318, -30); fill(c, C("3e4a30"))           # fin
    c.new_path(); ell(c, -350, -40, 46, 46); fill(c, (.75, .78, .8), .22)                                                              # tail rotor disc
    a2 = t * 50; line(c, [(-350 - 44 * math.cos(a2), -40 - 44 * math.sin(a2)), (-350 + 44 * math.cos(a2), -40 + 44 * math.sin(a2))], C("22262a"), 6)
    c.new_path(); c.arc(-350, -40, 7, 0, 7); fill(c, C("22262a"))
    for sx in (-60, 60): line(c, [(sx, 48), (sx * 1.2, 96)], C("22262a"), 8)                                                          # struts
    line(c, [(-140, 96), (125, 96)], C("2a2e34"), 9); line(c, [(125, 96), (150, 82)], C("2a2e34"), 9)                                 # skid
    c.new_path(); ell(c, 0, 0, 160, 62); fill(c, C("4e5c3a")); c.new_path(); ell(c, -10, 26, 130, 26); fill(c, (0, 0, 0), .15)        # body
    c.new_path(); ell(c, 70, -10, 66, 38); fill(c, C("7aa0b4")); c.new_path(); ell(c, 82, -22, 26, 12); fill(c, (1, 1, 1), .35)        # cockpit glass
    c.new_path(); c.arc(-50, -4, 22, 0, 7); fill(c, C("f4f4f4")); font(c, 26); text(c, "★", -61, 6, C("4e5c3a"))
    c.rectangle(-8, -82, 16, 26); fill(c, C("22262a")); c.new_path(); ell(c, 0, -60, 46, 12); fill(c, C("3e4a30"))                     # mast
    c.new_path(); ell(c, 0, -86, 330, 18); fill(c, (.75, .78, .8), .2)                                                                 # rotor blur
    a = t * 28
    for ph in (0, math.pi / 2): line(c, [(-320 * math.cos(a + ph), -86), (320 * math.cos(a + ph), -86)], (.13, .14, .16, .85), 9)
    c.new_path(); c.arc(0, -86, 10, 0, 7); fill(c, C("22262a"))
    c.new_path(); c.arc(112, 38, 9, 0, 7); fill(c, C("fff8d8"))                                                                       # searchlight lamp
    if int(t * 2) % 2: glow(c, -362, -100, 26, "ff3a3a", .9); c.new_path(); c.arc(-362, -100, 6, 0, 7); fill(c, C("ff5a5a"))
    if int(t * 3 + .5) % 3 == 0: glow(c, 0, 60, 30, "ffffff", .8)
    glow(c, 150, 0, 16, "4aff6a", .7)
    c.restore()
    return y + 96 * s


@S("c08_n4", "He")
def g15_heli(F):
    """the helicopter lifts off; Owen hangs on the OUTSIDE by the skid so he won't break it"""
    c = F.set("sky_night", (1200, 640, 1.0))
    q = F.u / F.D; hx, hy = lerp(900, 1400, q), lerp(520, 330, q) + 10 * math.sin(F.t * 3)
    sy = _heli(c, hx, hy, 1.5, F.t)
    hang(F, OWEN, (hx - 45, sy), (hx + 35, sy), dict(expr="determined"), 250, swing=math.sin(F.t * 2) * .5)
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
    q = ease(clamp(F.u / 1.1))
    x0, y0, x1, y1 = 450, 760, 1450, 330
    for k in range(int(30 * q)): t_ = k / 30; c.new_path(); c.arc(lerp(x0, x1, t_), lerp(y0, y1, t_) - 120 * math.sin(t_ * math.pi), 8, 0, 7); fill(c, C("e8402a"))
    c.new_path(); c.arc(x0, y0, 22, 0, 7); fill(c, C("2a6ab0")); font(c, 40); text(c, "HOME", x0 - 50, y0 + 70, C("1a1a2a"))
    c.new_path(); c.arc(x1, y1, 22, 0, 7); fill(c, C("5a6a3a")); text(c, "BASE 7", x1 - 70, y1 - 40, C("1a1a2a"))
    big_word(c, W / 2, 560, "300 MILES", "ffd24a", fade_in(F.u, .7), 110, 0)


@S("c09_n1", "The", 3)
def h03_walls(F):
    """inside the bunker: two-meter walls covered in Owen's hand prints; he presses his palm on the wall and a new print stays"""
    c = F.set("bunker", (1180, 760, 1.25), (1120, 780, 1.45))
    for k, (x, y, a_) in enumerate(((600, 600, .2), (760, 760, -.3), (1650, 640, .1), (1800, 820, .4), (980, 520, 0), (1450, 900, -.2))):
        handprint(c, x, y, 1.3, 1, a_)
    tp = lt(F, "c09_n1", "still") - .2                               # palm hits the wall
    reach = ease(clamp((F.u - tp + .6) / .6)) * (1 - ease(clamp((F.u - tp - .9) / .5)))
    if F.u > tp:                                                     # the fresh print: dented, dust ring, hairline cracks
        a_ = clamp((F.u - tp) / .25)
        c.new_path(); c.arc(1075, 810, 70, 0, 7); fill(c, (.75, .78, .8), .25 * a_)
        for k in range(6): an = k * 1.05 + .3; line(c, [(1075 + 50 * math.cos(an), 810 + 50 * math.sin(an)), (1075 + 95 * math.cos(an + .15), 810 + 95 * math.sin(an + .15))], (.1, .1, .12, .7 * a_), 3)
        handprint(c, 1075, 810, 1.3, a_)
    hand = (lerp(1150, 1080, reach), lerp(1000, 816, reach))
    owen(F, 1200 - 45 * reach, YF, dict(face=-1, expr="sad" if F.u < tp else "worried", lean=.12 * reach, la=DOWN, ra_to=hand), strain=.6 if abs(F.u - tp - .4) < .4 else 0)
    if 0 < F.u - tp < .4: glow(c, 1075, 810, 90, "ffffff", .4 * (1 - (F.u - tp) / .4))
    c = F.screen(); tag(c, 260, 300, "WALLS: 2 METERS THICK", "ffd24a", fade_in(F.u, .2), 40)


def _call_screen(c, x0, y0, w, h, who="TESS", t=0., up=0.):
    """video call: Tess (or Mia, who raises her bunny to the camera by `up` 0..1 and waves its paw)"""
    c.set_source_rgb(*C("8a6a9a")); c.paint()
    _window(c, x0 + w * .6, y0 + h * .1, w * .3, h * .45)
    if who == "TESS": draw_char(c, TESS, x0 + w / 2, y0 + h + .38 * h, h * .95, dict(face=0, expr="worried"), t)
    else:
        draw_char(c, TESS, x0 + w / 2 + 170, y0 + h + .38 * h, h * .95, dict(face=-1, expr="happy"), t)
        mx = x0 + w / 2 - 110; mh = h * .66; my = y0 + h + .1 * h
        g = geo(MIA, mx, my, dict(face=0), mh); hx, hy = g["head"]; R = g["R"]
        bs = lerp(1.1, 1.8, up) * h / 500; bx, by = mx + R * lerp(1.6, 2.1, up), lerp(hy + R * 3.0, hy + R * .5, up)   # bunny raised toward the camera
        draw_char(c, MIA, mx, my, mh, dict(face=0, expr="happy", la_to=(bx - 18 * bs, by + 24 * bs), ra_to=(bx + 18 * bs, by + 30 * bs)), t)
        wv = math.sin(t * 9) * .6 * up
        c.new_path(); ell(c, bx - 26 * bs, by + 4 * bs, 9 * bs, 14 * bs); fill(c, C("f4e8ec"))
        bunny(c, bx, by, bs)
        c.save(); c.translate(bx + 22 * bs, by - 2 * bs); c.rotate(-2.3 + wv); c.new_path(); ell(c, 0, 16 * bs, 9 * bs, 18 * bs); fill(c, C("f4e8ec")); c.restore()   # waving paw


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
    c = F.set("bunker", (1200, 500, 1.8), (1200, 480, 2.05))
    big_screen(c, 1200, 520, 820, 460, lambda c_, x, y, w, h: _call_screen(c_, x, y, w, h, "MIA", F.t, ease(clamp((F.u - lt(F, "c09_n2", "holds") + .2) / .7))))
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
    """Hale points a laser at the war-room screen; on each word a target lights up red; Owen steps back"""
    c = F.set("bunker", (1250, 700, 1.15), (1220, 690, 1.25))
    on = fade_in(F.u, lt(F, "c09_n3", "screen") - .2)
    T = [lt(F, "c09_n3", "Bridges."), lt(F, "c09_n3", "Bases."), lt(F, "c09_n3", "ships."), lt(F, "c09_n3", "ships.") + .5]
    TG = ((.2, .3, "BRIDGE"), (.55, .6, "BASE"), (.8, .35, "SHIPS"), (.35, .75, "BRIDGE"))
    sx0, sy0, sw, shh = 1200 - 450, 500 - 240, 900, 480
    def scr(c_, x, y, w, h):
        c_.set_source_rgb(*C("0e1a24")); c_.paint()
        for k in range(10): line(c_, [(x, y + k * h / 10), (x + w, y + k * h / 10)], (.2, .5, .6, .3 * on), 2)
        for k in range(8): line(c_, [(x + k * w / 8, y), (x + k * w / 8, y + h)], (.2, .5, .6, .2 * on), 2)
        for k, (px, py, lab) in enumerate(TG):
            a_ = clamp((F.u - T[k]) / .2)
            if a_ <= 0: continue
            pul = 1 + .15 * math.sin(F.t * 8 + k) + .6 * (1 - a_)
            glow(c_, x + w * px, y + h * py, 60, "ff3a3a", .35 * a_)
            c_.new_path(); c_.arc(x + w * px, y + h * py, 26 * pul, 0, 7); c_.set_source_rgba(1, .23, .23, a_); c_.set_line_width(5); c_.stroke()
            font(c_, 24); text(c_, lab, x + w * px + 34, y + h * py + 8, C("ff6a6a"))
    big_screen(c, 1200, 500, 900, 480, scr)
    k = max([j for j in range(4) if F.u >= T[j] - .3] or [-1])
    tx, ty = (sx0 + sw * TG[k][0], sy0 + shh * TG[k][1]) if k >= 0 else (1500, 560)
    r = F.ch(HALE, 1730, YF, dict(HALE_P, face=-1, ra_to=(lerp(1730, tx, .3), lerp(780, ty, .3)), la=DOWN))
    hp = r["hands"]["ra"]
    line(c, [(hp[0] + 4, hp[1] + 2), (hp[0] - 26, hp[1] - 8)], C("2a2a30"), 8)                       # laser pointer in his fist
    if k >= 0:
        line(c, [(hp[0] - 26, hp[1] - 8), (tx, ty)], (1, .2, .2, .35), 2); glow(c, tx, ty, 22, "ff2a2a", .9)
    st = ease(clamp((F.u - T[0]) / (T[2] - T[0] + .3)))                                        # Owen steps back
    ph = math.sin(st * math.pi * 3) * (1 if 0 < st < 1 else 0)
    owen(F, 720 - 130 * st, YF, dict(face=1, expr="worried", lean=-.08 * st, la=DOWN, ra=(.3 + .3 * st, .4), ll=(.25 * ph, .1), rl=(-.25 * ph, .1), look=(1, -.3)))


@S("c09_hale2")
def h08_hale_cu(F):
    """Hale close-up, calm and friendly: 'a weapon'"""
    c = F.set("bunker", cuq(1780, 2.3, 405), cuq(1770, 2.55, 405))
    F.ch(HALE, 1780, YF, dict(HALE_P, face=-1, la=DOWN, ra=(1.4 + .15 * math.sin(F.t * 2), 1.1)))
    c = F.screen(); big_word(c, W / 2 - 200, 220, "\"A WEAPON\"", "ff5a3a", pop(F, "c09_hale2", "weapon"), 90)


@S("c09_owen5")
def h09_no(F):
    """Owen close-up, firm: I'm not a weapon — shakes his head, then turns away; slow push-in"""
    c = F.set("bunker", cuq(700, 2.3), cuq(700, 2.9))
    sh = clamp(F.u / 1.6); tu = F.D * .6
    look = (math.sin(F.u * 11) * (1 - sh) * 1.0 + (1 if F.u < tu else -1) * .3, 0)
    face = 1 if F.u < tu else (0 if F.u < tu + .15 else -1)
    owen(F, 700 - 25 * clamp((F.u - tu) / .6), YF, dict(face=face, expr="angry", tilt=.1 * math.sin(F.u * 11) * (1 - sh), look=look, la=DOWN, ra=DOWN))
