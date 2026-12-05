"""shift c06–c09: hero montage (fire/condor, flood/boat, news, whale) → Crane's offer → factory trap → water escape → Crane has Mimic
→ six hours an eagle, Maya's whistle → mirror → fake Finn robs banks → police → Maya + Tank join.
Finn's shapes: LIME eyes.  Crane's shapes: RED eyes (fake Finn on camera has a red glint — the clue)."""
from kit import *

YF = 1120
AS = .92


# ================================================================ c06_n1 nine days → fire
@S("c06_n1")
def c01_nine(F):
    """Finn and Maya walk home past the school gate, laughing; a calendar ticks DAY 1 → DAY 9"""
    c = F.set("school_gate", (1200, 800, 1.25), (1260, 800, 1.3))
    walker(F, FINN, 900, 1150, 1180, expr="happy")
    walker(F, MAYA, 1040, 1290, 1180, expr="happy", ra=(1.3, 1.0))
    c = F.screen(); d = counter_val(F.u, 0, 2.2, 1, 9); stamp(c, f"DAY {d}", 1, "c6ff4a")
    if d == "9": ltag(c, 80, 240, "RULE 1 · NOBODY CAN KNOW", "ffd24a", fade_in(F.u, 2.2))


@S("c06_n1", "apartment")
def c02_fire(F):
    """night street: an apartment block burns, flames out of the windows, smoke pouring into the sky"""
    c = F.set("street_night", (1200, 680, 1.0), (1200, 660, 1.1))
    apartment_fire(c, 890, 1060, F.t, 1.)
    crowd_row(F, [520, 640, 1640, 1760, 1880], 1110, seed=21, h=330, faces=[1, 1, -1, -1, -1], expr="shock")
    c = F.screen(); stamp(c, "DAY 9 · 11:40 PM", fade_in(F.u, .2), "ff7a3a")


# ================================================================ c06_n2 trapped family → ladder too short → condor
@S("c06_n2")
def c03_window(F):
    """close: a family of three at a sixth-floor window, waving, smoke curling over their heads"""
    c = F.set("street_night", (1240, 420, 2.4), (1240, 410, 2.6))
    wx, wy = apartment_fire(c, 890, 1060, F.t, 1.)
    family_window(F, wx, wy)
    c = F.screen(); ltag(c, 80, 220, "6TH FLOOR", "ff5a5a", fade_in(F.u, .3))


@S("c06_n2", "ladder")
def c04_ladder(F):
    """the fire truck's ladder stretches up — and stops two floors short; firefighters stare up"""
    c = F.set("street_night", (1200, 640, 1.0))
    wx, wy = apartment_fire(c, 890, 1060, F.t, 1.)
    family_window(F, wx, wy)
    q = ease(clamp(F.u / 1.2)); fire_truck(c, 1750, 1250, 1.0, -1, F.t, ladder_up=0)
    truck_ladder(c, (1950, 980), (1530, 1060 - 4 * 120 + 20), q)                  # stops at the 4th floor — two floors short
    c = F.screen(); ltag(c, 80, 220, "LADDER: 4 FLOORS", "ffd24a", fade_in(F.u, 1.0)); ltag(c, 80, 290, "FAMILY: 6TH FLOOR", "ff5a5a", fade_in(F.u, 1.3))


@S("c06_n2", "condor")
def c05_condor(F):
    """from the alley a black shape rises: a condor with wings twelve metres wide, lime eyes in the firelight"""
    c = F.set("street_night", (1240, 560, 1.15), (1240, 520, 1.2))
    wx, wy = apartment_fire(c, 890, 1060, F.t, 1.)
    family_window(F, wx, wy)
    y = 900 - 420 * ease(clamp(F.u / 1.6)); wing_bird(c, 1700, y, 2.2, -1, F.t, col="1e1e22", kind="condor", span=1.5, flap=.8)
    c = F.screen(); ltag(c, 80, 220, "CONDOR · 12 M WINGS", "c6ff4a", fade_in(F.u, .6))


@S("c06_n2", "carry")
def c06_carry(F):
    """the condor glides down to the street, a kid held safe in its talons; counter 1 → 2 → 3"""
    c = F.set("street_night", (1300, 760, 1.05), (1320, 760, 1.1))
    apartment_fire(c, 890, 1060, F.t, 1.)
    q = ease(clamp(F.u / 2.4)); x, y = lerp(1450, 1650, q), lerp(420, 860, q)
    wing_bird(c, x, y, 1.6, 1, F.t, col="1e1e22", kind="condor", span=1.5, flap=.6, glide=.4, talons=1)
    F.ch(extra(83, 105), x + 10, y + 190, dict(face=0, expr="shock", la=(2.9, .1), ra=(2.9, .1), noshadow=1), 105)
    for k in range(2): F.ch(extra(81 + k, 150), 1800 + k * 80, 1110, dict(face=-1, expr="happy", la=WAVE if k else DOWN, ra=DOWN), 150)
    c = F.screen(); n = 1 + min(2, int(F.u / 1.3)); ltag(c, 80, 220, f"SAVED: {n} / 3", "c6ff4a", 1)


# ================================================================ c06_n3 flood → school bus → boat
WL = 1000                         # flood water line in old_town


@S("c06_n3")
def c07_flood(F):
    """a week later: brown river water pours through the old town streets, waist-high and rising"""
    c = F.set("old_town", (1200, 700, 1.0), (1150, 720, 1.05))
    water_surface(c, -100, 2500, WL - 40 * F.p, 1400, F.t, top="8a7a5a", bot="4a3e2a", speed=2.)
    for k in range(4): r = random.Random(k); x = (r.uniform(0, 2400) + F.t * 160) % 2600 - 100; c.new_path(); rrect(c, x, WL - 50, 120, 30, 6); fill(c, C("6a4a2a"))   # floating planks
    c = F.screen(); stamp(c, "ONE WEEK LATER", fade_in(F.u, .2), "ffd24a")


@S("c06_n3", "school")
def c08_bus(F):
    """a yellow school bus stuck in the current, water up to the windows, kids pressed to the glass"""
    c = F.set("old_town", (1200, 760, 1.3), (1220, 760, 1.35))
    school_bus(c, 1200, WL + 210, .9, 1, F.t, 0, -.05 + .02 * math.sin(F.t * 1.5), kids=True)
    water_surface(c, -100, 2500, WL - 10, 1400, F.t, top="8a7a5a", bot="4a3e2a", speed=2.)
    for k in range(6): splash(c, 700 + k * 200, WL, F.t, F.t - (F.u + k * .3) % 1.2, .6, (.8, .75, .6))
    c = F.screen(); ltag(c, 80, 220, "STUCK", "ff5a5a", fade_in(F.u, .3))


@S("c06_n3", "boat,")
def c09_boat(F):
    """ZAP — a little orange motor boat with lime headlight-eyes, kids aboard, zipping through the flood"""
    q = morph_q(F.u, 0, .5); x = 900 + 700 * ease(clamp((F.u - .6) / 2.4))
    c = F.set("old_town", (x + 100, 800, 1.3), (x + 100, 800, 1.3), e=lambda q_: q_)
    school_bus(c, 700, WL + 210, .9, 1, F.t, 0, -.05, kids=False)
    water_surface(c, -100, 2500, WL - 10, 1400, F.t, top="8a7a5a", bot="4a3e2a", speed=2.)
    morph(c, q, 900, WL, 260, lambda c_: wing_bird(c_, 900, WL - 200, .8, 1, F.t, col="7a5a3a", kind="hawk"),
          lambda c_: boat(c_, x, WL + 10, .9, 1, F.t, kids=6), t=F.t)
    c = F.screen()
    if F.t > tw_("c06_n3", "yelling."): big_word(c, 1300, 300, "AAAAAAH!", "ffd24a", fade_in(F.t, tw_("c06_n3", "yelling.")), size=100)


# ================================================================ c06_news1 the Shifter
@S("c06_news1")
def c10_news(F):
    """TV: the anchor, and a shaky phone clip of a condor over the fire — headline THE SHIFTER"""
    def cast(c_):
        draw_char(c_, NEWSW, 900, YF, None, dict(face=0, expr="raised", la=DOWN, ra=(1.0, 1.2 + .1 * math.sin(F.t * 3))), F.t); c_.new_path(); rrect(c_, 1200, 300, 600, 380, 10); fill(c_, C("2a1a14")); fire_line(c_, 1210, 1790, 680, 120, F.t, a=.9)
        wing_bird(c_, 1500, 430, .9, 1, F.t, col="1e1e22", kind="condor", span=1.4)
    news(F, "tv_studio", cast, "THE SHIFTER?", "Mystery hero saves lives all over the city", cam=(1250, 700, 1.15))


# ================================================================ c06_n4 whale + cruise ship → T-shirts
@S("c06_n4")
def c11_ship(F):
    """open sea: a cruise ship, engines dead, drifting toward black rocks"""
    c = F.set("sea_day", (1200, 640, 1.0), (1300, 650, 1.08))
    rocks(c, 1950, 860, 1.2)
    cruise_ship(c, 1000 + 120 * F.p, 860, .9, F.t, tilt=.01 * math.sin(F.t))
    c = F.screen(); ltag(c, 80, 220, "4,000 PEOPLE ON BOARD", "ffd24a", fade_in(F.u, .3))


@S("c06_n4", "whale.")
def c12_whale(F):
    """a blue whale surfaces in the foreground and shoves the bow sideways — the ship swings clear of the rocks"""
    c = F.set("sea_day", (1300, 700, 1.0))
    rocks(c, 1950, 860, 1.2)
    q = ease(clamp((F.u - .4) / 1.8)); cruise_ship(c, 1250, 860, .9, F.t, tilt=-.03 * q)
    whale(c, 1650 - 200 * q, 1160 - 190 * ease(clamp(F.u / .6)), .9, -1, F.t, blow=clamp(F.u - .8))
    for k in range(5): splash(c, 1400 + k * 90, 1080, F.t, F.t - F.u + .3 + k * .1, 1.0)
    c = F.screen(); ltag(c, 80, 220, "BLUE WHALE · 30 M", "c6ff4a", fade_in(F.u, .5))


@S("c06_n4", "cheering")
def c13_cheer(F):
    """on deck: rows of passengers cheering, pointing down at the whale"""
    c = F.set("sea_day", (1200, 760, 1.3), (1230, 760, 1.35))
    c.rectangle(0, 1000, 2400, 400); fill(c, C("e8e4dc")); line(c, [(0, 960), (2400, 960)], C("c8ccd4"), 10)
    for k in range(8): line(c, [(150 + k * 300, 960), (150 + k * 300, 1040)], C("c8ccd4"), 8)
    crowd_row(F, [500 + k * 120 for k in range(12)], 1060, seed=41, h=330, cheer=1., expr="happy")
    c = F.screen(); counter = counter_val(F.u, 0, 1.4, 50, 4000); ltag(c, 80, 220, f"{counter} CHEERING", "c6ff4a", 1)


@S("c06_n4", "shirt")
def c14_shirts(F):
    """town street: everyone wears a black 'S' Shifter T-shirt — even Tank, grinning, flexing in his"""
    c = F.set("city_street", (1200, 760, 1.3), (1250, 760, 1.35))
    for k, x in enumerate((700, 880, 1500, 1680)):
        ch = Ch(f"FAN{k}", 340, "1e1e22", "15151a", "2c3550", "f2f2f2", ["pony", "short", "spiky", "bun"][k], "3a2416", kind="girl" if k % 2 == 0 else "boy")
        r = F.ch(ch, x + 40 * F.u * (1 if k < 2 else -1), 1060, walk_pose(40 * F.u, 1 if k < 2 else -1, 340)); shifter_logo(c, r)
    T = Ch("TANK", 420, "1e1e22", "15151a", "2c3550", "f4f4f4", "short", "3a2a1a", kind="boy", extra={"cap": "2a2a30"})
    r = F.ch(T, 1200, 1070, dict(face=0, expr="happy", la=(2.3, 2.0 + .2 * math.sin(F.t * 5)), ra=(2.3, 2.0))); shifter_logo(c, r)
    c = F.screen()
    if F.t > tw_("c06_n4", "tank"): ltag(c, 80, 220, "EVEN TANK", "ff5a5a", fade_in(F.t, tw_("c06_n4", "tank")))


# ================================================================ c06_crane1 the offer
@S("c06_crane1")
def c15_offer(F):
    """Finn's laptop at night: a video message — a man in a lab coat, glasses, soft smile"""
    c = F.set("bedroom_night", (2070, 700, 2.4), (2070, 690, 2.7))
    def scr(c_, x, y, w, h):
        mini_scene(c_, x, y, w, h, "crane_lab", lambda c_: draw_char(c_, CRANE, 1200, YF, None, dict(face=0, expr="smug", la=CROSS, ra=(1.0, 1.3 + .1 * math.sin(F.t * 2)), mouth=F.talking(CRANE) or None), F.t), (1200, 800, 1.7))
    c = F.screen(); tv_frame(c, scr, W / 2, H / 2 - 30, 1200, 680)
    name_card(c, 120, 820, "DR. CRANE", "scientist · wants Finn", "ff5a5a", fade_in(F.t, tw_("c06_crane1", "crane.")))


@S("c06_n5")
def c16_no(F):
    """flash of the reptile house — the same face in the dark. Finn shuts the laptop: NO"""
    c = F.set("bedroom_night", (2000, 820, 1.7))
    sit_desk(F, FINN, 2000, YF, p=dict(expr="angry", look=(0, 0)))
    c = F.screen()
    if F.u < 1.4:
        c.push_group(); mini_scene(c, 1180, 120, 640, 360, "reptile_house", lambda c_: draw_char(c_, CRANE, 400, YF, None, dict(face=1, expr="smug"), F.t), (400, 800, 2.2))
        c.pop_group_to_source(); c.paint_with_alpha(.9); ltag(c, 1190, 520, "THE REPTILE HOUSE", "ff5a5a", 1)
    if F.t > tw_("c06_n5", "no."): big_word(c, W / 2, 300, "NO.", "ffffff", fade_in(F.t, tw_("c06_n5", "no.")), size=140)


# ================================================================ c07_n1 the trap: harbor factory
@S("c07_n1")
def c17_alert(F):
    """phone alert: CHILD TRAPPED — OLD HARBOR FACTORY"""
    phone_chat(F, [(0, "BREAKING: child trapped in the old harbor factory!", False), (.8, "where is the Shifter??", False), (1.6, "on my way", True)], top="City Alerts")


@S("c07_n1", "fly")
def c18_harbor(F):
    """dusk at the harbor: a hawk swoops across the water and in through a broken factory window"""
    c = F.set("harbor", (1200, 620, 1.0), (1150, 600, 1.08))
    q = ease(clamp(F.u / 2.4)); x, y = bez((2300, 300), (1900, 200), (1500, 500), (870, 525), q)
    wing_bird(c, x, y, .9 * (1 - .4 * q), -1, F.t, col="7a5a3a", kind="hawk", tuck=clamp(q * 2 - 1))
    c = F.screen(); ltag(c, 80, 220, "HAWK", "c6ff4a", fade_in(F.u, .3))


@S("c07_n1", "slam")
def c19_doors(F):
    """inside: the hawk lands on the dusty floor — behind it the huge doors SLAM shut"""
    c = F.set("factory_in", (1200, 760, 1.1), (1200, 770, 1.15))
    dq = ease(clamp((F.u - .3) / .3))
    c.rectangle(1800, 400, 200, 680); fill(c, C("ffb070"))                       # dusk light through the open half
    c.rectangle(1600, 400, 200, 680); fill(c, C("4a3a30")); c.rectangle(1800 + 200 * (1 - dq), 400, 200, 680); fill(c, C("5a4a3e"))
    line(c, [(1800, 400), (1800, 1080)], C("2a2a2a"), 6)
    wing_bird(c, 1100, 980, .55, 1, F.t, col="7a5a3a", kind="hawk", flap=.6, glide=.5)
    if dq >= 1: shake(F, 12, .6, 1.0)
    c = F.screen()
    if dq >= 1: big_word(c, 1600, 300, "SLAM!", "ff5a5a", fade_in(F.u, .6), size=110)


# ================================================================ c07_n2 cage drops
@S("c07_n2")
def c20_cage(F):
    """no child anywhere. Finn turns human to look around — a steel cage crashes down over him"""
    c = F.set("factory_in", (1200, 760, 1.25))
    q = morph_q(F.u, 0, .5); drop = ease(clamp((F.u - 1.6) / .35))
    steel_cage(c, 1150, YF, drop=drop, front=False)
    morph(c, q, 1150, YF, 320, lambda c_: wing_bird(c_, 1150, YF - 140, .55, 1, F.t, col="7a5a3a", kind="hawk", glide=.6),
          lambda c_: F.ch(FINN, 1150, YF, dict(face=0, expr="shock" if drop > 0 else "worried", look=(math.sin(F.u * 3), -.3), la=(.4, 1.5) if drop > 0 else DOWN, ra=(.4, 1.5) if drop > 0 else DOWN)), t=F.t)
    steel_cage(c, 1150, YF, drop=drop, front=True)
    if drop >= 1: shake(F, 16, 2.0, 2.4); concrete_chunks(c, 1150, YF - 20, F.t, F.t - F.u + 1.95, n=8)
    c = F.screen(); ltag(c, 80, 220, "NO CHILD", "ff5a5a", fade_in(F.u, .6))


@S("c07_n2", "crane")
def c21_crane_bars(F):
    """Crane strolls out of the shadow to the other side of the bars, hands behind his back"""
    c = F.set("factory_in", (1350, 760, 1.4), (1380, 760, 1.5))
    steel_cage(c, 1150, YF, front=False)
    F.ch(FINN, 1150, YF, dict(face=1, expr="angry", la_to=(1340, 860), ra_to=(1340, 940)))
    steel_cage(c, 1150, YF, front=True)
    walker(F, CRANE, 1800, 1580, YF, t1=1.4, expr="smug", la=CROSS, ra=CROSS)


# ================================================================ c07_crane2 what are you going to be now?
@S("c07_crane2")
def c22_taunt(F):
    """Crane leans close to the bars, smiling; X marks: GORILLA ✗  ELEPHANT ✗"""
    c = F.set("factory_in", (1420, 720, 2.0), (1430, 720, 2.15))
    steel_cage(c, 1150, YF, front=False)
    F.ch(FINN, 1250, YF, dict(face=1, expr="worried", la_to=(1350, 880), ra=DOWN))
    steel_cage(c, 1150, YF, front=True)
    F.ch(CRANE, 1520, YF, dict(face=-1, expr="smug", lean=-.12, la=CROSS, ra=(1.1, 1.5)))
    c = F.screen()
    if F.t > tw_("c07_crane2", "gorilla"): ltag(c, 80, 220, "GORILLA ✗", "ff5a5a", fade_in(F.t, tw_("c07_crane2", "gorilla")))
    if F.t > tw_("c07_crane2", "elephant"): ltag(c, 80, 290, "ELEPHANT ✗", "ff5a5a", fade_in(F.t, tw_("c07_crane2", "elephant")))


# ================================================================ c07_n3 water down the drain
@S("c07_n3")
def c23_melt(F):
    """Finn shuts his eyes — his body melts into a wobbling column of water and splashes flat on the floor"""
    c = F.set("factory_in", (1180, 900, 1.75))
    steel_cage(c, 1150, YF, front=False); drain(c, 1150, YF + 10)
    q = morph_q(F.u, .8, .7)
    morph(c, q, 1150, YF, 320, lambda c_: F.ch(FINN, 1150, YF, dict(face=0, expr="determined", blink=1)),
          lambda c_: puddle_water(c_, 1150, YF, 1.6, F.t, 1 - clamp((F.u - 1.6) / 1.2)), t=F.t, col="8ad8ff")
    steel_cage(c, 1150, YF, front=True)
    c = F.screen(); ltag(c, 80, 220, "WATER", "8ad8ff", fade_in(F.u, 1.2))


@S("c07_n3", "pours")
def c24_drain(F):
    """the puddle swirls into the floor drain and is gone; Crane grabs the bars a second too late"""
    c = F.set("factory_in", (1250, 980, 2.1))
    steel_cage(c, 1150, YF, front=False); drain(c, 1150, YF + 10)
    q = clamp(F.u / 1.4); puddle_water(c, 1150, YF + 6, 1.6 * (1. - .8 * q), F.t, 0)
    if q < 1:
        for k in range(10): a = F.t * 8 + k * .63; c.new_path(); c.arc(1150 + math.cos(a) * 110 * (1 - q), YF + 10 + math.sin(a) * 16 * (1 - q), 7, 0, 7); fill(c, C("8ad8ff"))
    steel_cage(c, 1150, YF, front=True)
    F.ch(CRANE, 1500, YF, dict(face=-1, expr="angry", la_to=(1420, 860), ra_to=(1420, 920)))


# ================================================================ c07_n4 out at sea; the empty box
@S("c07_n4")
def c25_sea(F):
    """Finn bursts out of the dark harbor water, gasping, human again; the factory far behind"""
    c = F.set("harbor", (1200, 900, 1.5), (1200, 890, 1.6))
    up = ease(clamp(F.u / .6)) * 70
    F.ch(FINN, 1200, 1220 - up + 8 * math.sin(F.t * 3), dict(face=0, expr="shock", mouth="open", la=(2.2, .8), ra=(2.0, .9), noshadow=1))
    water_surface(c, 0, 2400, 1040, 1400, F.t, top="3a5a7a", bot="1a2a40")
    splash(c, 1200, 1040, F.t, F.t - F.u + .1, 1.2)
    c = F.screen(); ltag(c, 80, 220, "ESCAPED", "c6ff4a", fade_in(F.u, .8))


@S("c07_n4", "desk.")
def c26_box(F):
    """memory flash: Crane's desk — the glass box, empty, its lid off. Next to it a grey tail curls out of a jar"""
    c = F.set("crane_lab", (1200, 820, 2.0), (1200, 820, 2.3))
    c.rectangle(900, 920, 600, 30); fill(c, C("5a4a3a")); c.rectangle(920, 950, 30, 170); fill(c, C("4a3a2a")); c.rectangle(1450, 950, 30, 170); fill(c, C("4a3a2a"))
    glass_box(c, 1100, 920, F.t, 1.0, empty=True, w=300, stand=False)
    c.new_path(); rrect(c, 1320, 800, 110, 120, 20); fill(c, (.8, 1, .9), .35)
    line(c, [(1370, 900), (1400, 860), (1380, 830), (1350, 850)], C("8a9078"), 9)
    c = F.screen(); c.new_path(); c.rectangle(0, 0, W, H); c.set_source_rgba(.4, 0, 0, .12); c.fill()
    if F.t > tw_("c07_n4", "tail."): big_word(c, W / 2, 260, "A GRAY TAIL", "ff5a5a", fade_in(F.t, tw_("c07_n4", "tail.")), size=80)


@S("c07_crane3")
def c27_has_mimic(F):
    """Crane in his lab lifts his hand: old grey Mimic sits on it. Crane's eyes flash red"""
    c = F.set("crane_lab", (1200, 760, 2.0), (1200, 750, 2.3))
    r = F.ch(CRANE, 1150, YF, dict(face=1, expr="smug", ra=(.9, .8), la=CROSS))
    hx, hy = r["hands"]["ra"]; chameleon(c, hx - 10, hy - 6, 1.0, 1, F.t, "8a9078", look=(-1, -.3))
    eye_glow(F, r, .8, "ff3030", 1)
    c = F.screen(); big_word(c, 1450, 300, "I HAVE MIMIC.", "ff5a5a", fade_in(F.t, tw_("c07_crane3", "mimic.")), size=80)


# ================================================================ c08_n1 six hours an eagle
def night_city(c, t, scroll):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C("0e1430")); g.add_color_stop_rgb(1, *C("2a2a4a")); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    r = random.Random(7)
    for k in range(60):
        x = ((k * 70 - scroll * 200) % 2200) - 140; y = 700 + (k % 6) * 60; ww = 60 + r.random() * 50; hh = 60 + r.random() * 220
        c.rectangle(x, y - hh * .5, ww, hh * .5 + 400); fill(c, mix(C("1a1e34"), C("2e3456"), r.random()))
        for j in range(4): c.rectangle(x + 8 + j * 14, y - hh * .5 + 14, 6, 8); fill(c, C("ffd890"), .7 * (r.random() > .4))


@S("c08_n1")
def c28_search(F):
    """night after night: the eagle circles over the lit city; a clock ticks HOUR 1 → 6"""
    c = F.dark(); night_city(c, F.t, F.u)
    a = F.u * .9; wing_bird(c, 960 + 520 * math.cos(a), 380 + 120 * math.sin(a), 1.4, -1 if math.sin(a) > 0 else 1, F.t, col="6a4a30", kind="eagle", glide=.4)
    h = counter_val(F.u, .3, 5.0, 1, 6); stamp(c, f"HOUR {h} · NO LANDING", 1, "ffd24a")


@S("c08_n1", "rule")
def c29_broken(F):
    """the notebook again: RULE 2 gets a big red stamp — BROKEN"""
    c = F.dark((.08, .07, .1)); glow(c, 960, 540, 900, "ffcf80", .2)
    notebook(c, 960, 560, 1400, 760, [("RULE 1: NOBODY CAN KNOW", "2a3a8a", 54), ("RULE 2: NEVER STAY IN", "c83a3a", 54), ("ONE SHAPE TOO LONG", "c83a3a", 54)], F.t, [0, 0, 0], 1, -.02)
    stamp(c, "BROKEN", fade_in(F.u, .3), "ff3030", y=760)


# ================================================================ c08_n2 Maya — who?
@S("c08_n2")
def c30_land(F):
    """dawn in the park: the eagle lands heavily on the grass; Maya runs across to it"""
    c = F.set("field", (1200, 800, 1.2), (1250, 800, 1.25))
    q = ease(clamp(F.u / 1.2))
    if q < 1: wing_bird(c, lerp(900, 1000, q), lerp(700, 1074, q), 1.6, 1, F.t, col="6a4a30", kind="eagle", flap=1 - q * .8, talons=1)
    else: eagle_standing(c, 1000, 1180, 1.6, F.t)
    walker(F, MAYA, 1900, 1350, 1180, run=True, expr="happy", t0=.4)


@S("c08_n2", "know")
def c31_who(F):
    """close: the eagle's head tilts, staring at Maya like a stranger — its lime eyes dim to plain bird eyes"""
    c = F.set("field", (1150, 960, 2.0), (1160, 950, 2.2))
    dim = clamp(F.u / 1.5)
    eagle_standing(c, 1000, 1180, 1.6, F.t, eye="finn" if dim < .7 else None, look=(.6, 0))
    F.ch(MAYA, 1350, 1180, dict(face=-1, expr="worried", la=(.5, 1.3), ra=DOWN))
    c = F.screen()
    if F.u > 1.0: big_word(c, 1300, 260, "WHO ARE YOU?", "ffffff", fade_in(F.u, 1.0), size=80)


# ================================================================ c08_n3 wings open → the whistle
@S("c08_n3")
def c32_fly_off(F):
    """the eagle spreads its wings and lifts off the grass, Maya reaching after it"""
    c = F.set("field", (1150, 720, 1.2), (1150, 640, 1.25))
    up = 260 * ease(clamp((F.u - .6) / 2.4))
    if F.u < .6: eagle_standing(c, 1000, 1180, 1.6, F.t, eye=None, flap=.8 * F.u)
    else: wing_bird(c, 1000, 1074 - up, 1.6, 1, F.t, col="6a4a30", kind="eagle", flap=1.2, eye=None)
    F.ch(MAYA, 1400, 1180, dict(face=-1, expr="shock", la=(1.9, .3), ra=DOWN))
    c = F.screen()
    if F.t > tw_("c08_n3", "home."): ltag(c, 80, 220, "THE SKY FEELS LIKE HOME", "8ad8ff", fade_in(F.t, tw_("c08_n3", "home.")))


@S("c08_n3", "whistle.")
def c33_whistle(F):
    """Maya puts two fingers in her mouth and whistles — music notes fly up to the eagle, which jerks its head round"""
    c = F.set("field", (1250, 760, 1.5))
    r = F.ch(MAYA, 1400, 1180, dict(face=-1, expr="determined", ra_to=(1380, 1180 - .86 * MAYA.h), la=HIPS))
    notes(c, 1340, 820, F.t, n=6, col=(1, 1, 1), spread=220)
    wing_bird(c, 1000, 640, 1.4, 1, F.t, col="6a4a30", kind="eagle", flap=.5, eye="finn" if F.u > 1.0 else None, look=(1, .5))
    c = F.screen(); ltag(c, 80, 220, "THE KINDERGARTEN WHISTLE", "1ea0a0", fade_in(F.u, .3))


@S("c08_maya3")
def c34_shout(F):
    """close on Maya, hands cupped, shouting up at the sky"""
    c = F.set("field", (1380, 800, 2.2), (1390, 790, 2.4))
    F.ch(MAYA, 1400, 1180, dict(face=-1, expr="determined", mouth="open", la_to=(1340, 1180 - .82 * MAYA.h), ra_to=(1350, 1180 - .78 * MAYA.h), look=(-.6, -.8)))
    c = F.screen()
    for k, (w_, lab) in enumerate((("finn!", "YOUR NAME IS FINN"), ("broccoli,", "YOU HATE BROCCOLI"), ("dollars!", "YOU OWE ME $12"))):
        if F.t > tw_("c08_maya3", w_): ltag(c, 80, 220 + k * 70, lab, "1ea0a0", fade_in(F.t, tw_("c08_maya3", w_)))


# ================================================================ c08_n4 back, barely
@S("c08_n4")
def c35_feathers(F):
    """the eagle drops to the grass — feathers burst away — Finn on his knees, shaking"""
    c = F.set("field", (1150, 840, 1.6))
    q = morph_q(F.u, .2, .8)
    morph(c, q, 1100, 1180, 320, lambda c_: eagle_standing(c_, 1100, 1180, 1.4, F.t),
          lambda c_: F.ch(FINN, 1100, 1180, dict(face=1, kneel=1, expr="sad", la=(.4, .4), ra=(.4, .4), bob=3 * math.sin(F.t * 30))), t=F.t)
    r = random.Random(4)
    for k in range(16):
        tq = clamp(F.u - .5) ; fx = 1100 + r.uniform(-300, 300) * tq; fy = 900 + r.uniform(-100, 300) * tq + 200 * tq * tq
        c.save(); c.translate(fx, fy); c.rotate(F.t * 2 + k); c.new_path(); ell(c, 0, 0, 30, 9); fill(c, C("6a4a30"), 1 - tq * .5); c.restore()


@S("c08_n4", "name")
def c36_remember(F):
    """Maya kneels beside him, hand on his shoulder; Finn whispers his name, eyes wide"""
    c = F.set("field", (1200, 900, 2.0), (1210, 900, 2.15))
    F.ch(FINN, 1120, 1180, dict(face=1, kneel=1, expr="worried", la=(.4, .4), ra=(.4, .4)))
    F.ch(MAYA, 1300, 1180, dict(face=-1, kneel=1, expr="worried", la_to=(1180, 1180 - .78 * FINN.h), ra=DOWN))
    c = F.screen()
    if F.t > tw_("c08_n4", "barely."): ltag(c, 80, 220, "MEMORY: 41%", "ff5a5a", fade_in(F.t, tw_("c08_n4", "barely.")))


# ================================================================ c08_n5 the mirror
@S("c08_n5")
def c37_mirror(F):
    """bathroom at night: Finn leans to the mirror; in the reflection his eyes flicker lime, eagle-yellow, cat-green"""
    c = F.set("bathroom", (1200, 400, 2.4), (1200, 390, 2.6))
    c_ = F.c; c_.save(); c_.rectangle(965, 195, 470, 350); c_.clip()
    c_.rectangle(965, 195, 470, 350); fill(c_, C("2a3a48"))
    r = draw_char(c_, FINN, 1200, 740, 380, dict(face=0, expr="worried"), F.t)
    hx, hy = r["head"]; R = r["R"]; cols = ["c6ff4a", "f0c040", "6ae08a", "ffffff"]; col = cols[int(F.u * 1.5) % 4]
    for sd in (-1, 1): glow(c_, hx + sd * R * .38, hy - R * .05, R * .5, col, .6)
    c_.restore()
    c = F.screen(); c.new_path(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, .02, .08, .35); c.fill()
    if F.t > tw_("c08_n5", "forgetting"): big_word(c, W / 2, 200, "WHO AM I?", "ffffff", fade_in(F.t, tw_("c08_n5", "forgetting")), size=90)


# ================================================================ c09_n1 the phone explodes
@S("c09_n1")
def c38_messages(F):
    """phone: messages flood in — 'FINN??' 'is that YOU on the news' 'dude what'"""
    phone_chat(F, [(0, "FINN??", False), (.4, "is that YOU on the news", False), (.8, "dude what did you do", False), (1.2, "turn on the TV NOW", False), (1.6, "call me — Maya", False)], top="47 new messages", batt=12)


# ================================================================ c09_news2 the robbery footage
def bank_scene(F_, x_fake, t_bear):
    """CCTV bank vault: fake Finn walks to the vault, turns into a red-eyed bear, rips the door"""
    c = F_.c; c.rectangle(0, 0, W, H); fill(c, C("5a5e5a")); c.rectangle(0, 820, W, 260); fill(c, C("3e423e"))
    vault_door(c, 1300, 520, 260, open_=clamp(t_bear - .6), smashed=1 if t_bear > .4 else 0)
    if t_bear <= 0:
        r = draw_char(c, FINN, x_fake, 940, 300, walk_pose(x_fake, 1, 300, expr="smug"), F_.t)
        hx, hy = r["head"]; glow(c, hx + r["R"] * .35, hy, 20, "ff3030", .9)
    else:
        sw = math.sin(clamp(t_bear * 1.6) * math.pi); quad(c, 860, 940, 1.05, 1, F_.t, 0, sp=BEAR, eye="crane", pose=dict(front_a=-.7 * sw, front_k=.4 * sw, head_dx=10 * sw))


@S("c09_news2")
def c39_footage(F):
    """grainy security camera: a boy in a green hoodie walks to the vault — red glint in his eye"""
    c = F.dark(); bank_scene(F, 500 + 300 * clamp(F.u / 3), 0); cctv(c, F.t)
    font(c, 40); text(c, "BREAKING · BOY, 12, ROBS 3 BANKS", 60, 230, C("ff4a3a"))


@S("c09_news2", "bear")
def c40_bear_vault(F):
    """…and becomes a grizzly that tears the vault door off its hinges"""
    c = F.dark(); bank_scene(F, 800, clamp(F.u / 1.6) + .01); cctv(c, F.t)
    if F.u > .7: shake(F, 10, .7, 1.2)
    c = F.screen(); font(c, 40); text(c, "POLICE SEARCHING FOR THIS BOY", 60, 230, C("ff4a3a"))


# ================================================================ c09_n2 it's Crane, wearing you
@S("c09_n2")
def c41_freeze(F):
    """freeze-frame of the camera: zoom on fake Finn's face — the eye glints RED"""
    c = F.dark(); c.save(); k = ease(clamp(F.u / 2)); z = 1 + 1.6 * k; c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-lerp(W / 2, 770, k), -lerp(H / 2, 690, k))
    bank_scene(F, 760, 0); c.restore(); cctv(c, 2.0)
    c = F.screen(); ltag(c, 80, 220, "HOME ALL NIGHT", "c6ff4a", fade_in(F.t, tw_("c09_n2", "home")))


@S("c09_n2", "wearing")
def c42_wearing(F):
    """split: fake Finn's silhouette peels away into Crane with Mimic on his shoulder"""
    c = F.set("crane_lab", (1200, 760, 1.6))
    q = morph_q(F.u, .3, 1.0)
    morph(c, q, 1200, YF, 400, lambda c_: F.ch(FINN, 1200, YF, dict(face=0, expr="smug")),
          lambda c_: F.ch(CRANE, 1200, YF, dict(face=0, expr="smug", la=CROSS, ra=CROSS)), t=F.t, col="ff4a3a")
    c = F.screen(); big_word(c, W / 2, 260, "HE IS WEARING YOU", "ff5a5a", fade_in(F.u, .4), size=80)


# ================================================================ c09_n3 police at the house
@S("c09_n3")
def c43_police(F):
    """night: police cars stop outside Finn's house, lights flashing red-blue across the walls"""
    c = F.set("street_night", (1200, 820, 1.1), (1240, 820, 1.15))
    house_front(c, 1000, 1060, 1., "6a5a7a", True)
    x = 1800 - 500 * ease(clamp(F.u / 1.4)); police_car(c, x, 1250, 1.0, -1, F.t); police_car(c, x + 600, 1250, 1.0, -1, F.t + .3)
    c.new_path(); c.rectangle(0, 0, 2400, 1350); c.set_source_rgba(*((1, .1, .1) if int(F.t * 6) % 2 else (.1, .3, 1)), .08); c.fill()


@S("c09_n3", "crying.")
def c44_mom(F):
    """living room: Mom on the sofa crying into her hands; the TV shows Finn's face; Finn stands by the curtain with Maya"""
    c = F.set("living_room", (1000, 760, 1.05), (1020, 760, 1.08))
    c.rectangle(1632, 532, 316, 186); fill(c, C("3a4a6a"))                      # the TV (living_room MID screen) shows WANTED Finn
    c.save(); c.rectangle(1632, 532, 316, 186); c.clip(); draw_char(c, FINN, 1790, 800, 240, dict(face=0, expr="smug"), F.t); c.restore()
    c.rectangle(1632, 532, 316, 36); fill(c, C("c8302a")); font(c, 24); text(c, "WANTED", 1740, 560, (1, 1, 1))
    F.ch(MOM2, 620, YF, dict(face=1, expr="sad", la_to=(650, YF - .86 * MOM2.h), ra_to=(670, YF - .84 * MOM2.h), bob=3 * math.sin(F.t * 9)))
    F.ch(FINN, 420, YF, dict(face=1, expr="sad", la=DOWN, ra=DOWN))
    F.ch(MAYA, 290, YF, dict(face=1, expr="worried", la=DOWN, ra=DOWN))
    c = F.screen()
    if F.t > tw_("c09_n3", "maya."): ltag(c, 80, 220, "ONLY MAYA BELIEVES YOU", "1ea0a0", fade_in(F.t, tw_("c09_n3", "maya.")))


@S("c09_maya4")
def c45_find(F):
    """Maya turns to Finn, jaw set, and pulls the curtain shut: we find him"""
    c = F.set("living_room", (420, 760, 2.0), (430, 750, 2.2))
    F.ch(FINN, 330, YF, dict(face=1, expr="worried", la=DOWN, ra=DOWN))
    F.ch(MAYA, 510, YF, dict(face=-1, expr="determined", ra=(1.6, .2) if F.t > tw_("c09_maya4", "find") else DOWN, la=HIPS))


# ================================================================ c09_n4 Tank at the door
@S("c09_n4")
def c46_tank_door(F):
    """the front door opens: Tank on the step in his Shifter T-shirt — he pulls it off over his head (red jacket under)"""
    c = F.set("street_night", (1050, 820, 1.6), (1060, 820, 1.7))
    house_front(c, 1000, 1060, 1., "6a5a7a", True)
    off = clamp((F.t - tw_("c09_n4", "pulls")) / 1.0)
    T = Ch("TANK", 420, "1e1e22", "15151a", "2c3550", "f4f4f4", "short", "3a2a1a", kind="boy", extra={"cap": "2a2a30"})
    r = F.ch(TANK if off >= 1 else T, 1150, 1080, dict(face=-1, expr="sad" if off < 1 else "determined", la=(2.9, .2) if 0 < off < 1 else DOWN, ra=(2.9, .2) if 0 < off < 1 else (1.5, .1) if off >= 1 else DOWN))
    if off < 1: shifter_logo(c, r, 1 - off)
    F.ch(FINN, 880, 1080, dict(face=1, expr="shock", la=DOWN, ra=DOWN))


@S("c09_n4", "forest.")
def c47_go(F):
    """dawn: Finn, Maya and Tank walk side by side toward a dark forest, three long shadows"""
    c = F.set("forest_edge", (1200, 760, 1.15), (1300, 760, 1.2))
    walker(F, TANK, 900, 1200, 1150, expr="determined")
    walker(F, FINN, 1060, 1360, 1150, expr="determined")
    walker(F, MAYA, 1200, 1500, 1150, expr="determined")
    c = F.screen(); ltag(c, 80, 220, "THE OLD FOREST", "c6ff4a", fade_in(F.t, tw_("c09_n4", "forest.")))
