"""v3 chapters c05–c07: school years + viral, the rival and the duel, the offers."""
from shlib import *


# ============================================================ c05 school years
@S("c05_n1")
def c05_photo(F):
    c = F.set("classroom", (1250, 840, 1.35))
    flash = pulse(F.t, tw_("c05_n1", "takes") + .3, .12)
    F.ch(MAX_KID, 1050, 1150, dict(face=1, expr="smug"), h=245)
    ph = Ch("PHOTOG", 380, "6a6a7a", "4a4a5a", "2a2a3a", "2a2a2a", "short", "8a5a3a", extra={"cap": "2a2a30"})
    qt = F.t > tw_("c05_n1", "quits")
    c.save(); line(c, [(1500, 1120), (1480, 960)], C("2a2a30"), 6); line(c, [(1500, 1120), (1540, 960)], C("2a2a30"), 6); c.new_path(); rrect(c, 1440, 900, 110, 70, 10); fill(c, C("2a2a30")); c.new_path(); c.arc(1440, 935, 26, 0, 7); fill(c, C("4a4a5a")); c.restore()
    F.ch(ph, 1600, 1130, dict(face=-1, expr="sad" if qt else "neutral", ra_to=(1550, 935) if not qt else None, la=(.3, .2)))
    c = F.screen()
    if flash > 0: c.set_source_rgba(1, 1, 1, .7 * flash); c.paint()
    if qt: tag(c, 1450, 220, "PHOTOGRAPHER: RETIRED", "ff5a5a", fade_in(F.t, tw_("c05_n1", "quits")))


@S("c05_n2")
def c05_classphoto(F):
    c = F.dark((.06, .06, .09)); c.restore(); c.save()
    c.save(); c.translate(W / 2, H / 2 - 40); c.rotate(-.02); c.new_path(); rrect(c, -640, -340, 1280, 680, 6); fill(c, C("f4f0e6"))
    def cast(c2):
        for row, (y, n) in enumerate(((1000, 6), (1120, 7))):
            for k in range(n):
                x = 700 + k * 170 + row * -80; mid = row == 1 and k == 3
                if mid: draw_char(c2, MAX_KID, x, y, 245, dict(face=0, expr="smug"), F.t)
                else: draw_char(c2, extra(140 + row * 10 + k, 235), x, y, None, dict(face=0, expr="happy", look=(clamp((1200 - x) / 300, -1, 1), .3)), F.t)
        draw_char(c2, Ch("TEACHER", 390, "6a8a5a", "4a6a3a", "3a3a48", "4a3a2a", "short", "8a8a90", extra={"glasses": 1}), 1820, 1120, None, dict(face=-1, expr="happy", look=(-1, .3)), F.t)
    mini_scene(c, -620, -320, 1240, 600, "classroom", cast, (1260, 860, 1.25))
    c.restore()
    tag(c, W / 2, 940, "LOOKING AT THE CAMERA: 0", "ff5a5a", fade_in(F.u, .6))
    F.capy = 1040


@S("c05_n2b")
def c05_sports(F):
    c = F.set("field", (1250, 760, 1.15))
    fin = tw_("c05_n2b", "last") - (F.t - F.u)
    if F.u < fin + .4:
        for k in range(4):
            x, d = walk_x(F, 400, 1700 - k * 30 + (k == 3) * -300, 0, fin)
            F.ch(MAX_KID if k == 3 else extra(150 + k, 245), x, 1000 + k * 25, walk_pose(d, 1, 245, run=True, expr="happy" if k < 3 else "smug"), h=245)
    else:
        q = ramp(F.u, fin + .4, fin + 1.2)
        crowd_row(F, [1050, 1200, 1350], 1110, seed=33, h=360, faces=(0,), expr="happy", cheer=.3)
        F.ch(MAX_KID, 1200, 1110 - 300 * q, dict(face=0, expr="smug", la=WAVE, noshadow=1), h=245)
        if F.t > tw_("c05_n2b", "autograph"): F.ch(extra(150, 245), 1650, 1100, dict(face=-1, expr="happy", ra=(1.3, .3), hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 30, hp[1] - 40, 40, 50, 4), fill(c_, (1, 1, 1)))}), h=245)
    c = F.screen()
    if F.u > fin: tag(c, 450, 220, "PLACE: LAST", "ff5a5a", 1); tag(c, 1450, 220, "CROWD: DOESN'T CARE", "c6ff4a", fade_in(F.u, fin + 1.0))


@S("c05_n3")
def c05_talent8(F):
    c = F.set("stage", (1200, 760, 1.3))
    wv = tw_("c05_n3", "you") - (F.t - F.u)
    if F.u < wv: F.ch(extra(160, 250), 1200, 1060, dict(face=0, expr="happy", la=(2.6, .3), ra=(2.6, .3)), h=250); notes(c, 1200, 760, F.t, 3, (1, .7, .4), 100) if F.t > tw_("c05_n3", "girl") else None
    else:
        x, d = walk_x(F, 500, 1900, wv, F.D)
        F.ch(MAX_KID, x, 1060, walk_pose(d, 1, 260, expr="neutral"), h=260)
    c = F.screen()
    if F.t > tw_("c05_n3", "win"): big_word(c, W / 2, 260, "1ST PLACE", "ffd24a", fade_in(F.t, tw_("c05_n3", "win")), size=110)


@S("c05_n3b")
def c05_tooth(F):
    c = F.set("bedroom_night", (930, 900, 2.2))
    in_bed(F, MAX_10, 930, 985, 290, dict(expr="tired"))
    c.save(); c.translate(1160, 1000); c.rotate(-.06); c.new_path(); rrect(c, -46, -28, 92, 28, 4); fill(c, C("f8f4ea")); font(c, 15); text(c, "THANK YOU", -40, -8, C("c83a7a")); c.restore()   # note lying ON the nightstand
    c = F.screen(); tag(c, 1450, 220, "TOOTH FAIRY: FAN", "c6ff4a", fade_in(F.u, .5))


@S("c05_n4")
def c05_shoe(F):
    c = F.set("school_gate", (1300, 860, 1.45))
    F.ch(MAX_10, 1150, 1120, dict(face=1, kneel=1, expr="neutral", look=(.3, .8), ra_to=(1222, 1108), la_to=(1205, 1112)), h=290)
    F.ch(extra(51), 1620, 1110, dict(face=-1, expr="shock", ra=(1.25, 1.0), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.3, rec=True)}))
    if F.t > tw_("c05_n4", "by"):
        c = F.screen(); tag(c, 1450, 220, counter_val(F.t, tw_("c05_n4", "by"), tw_("c05_n4", "views", end=True), 0, 50_000_000) + " VIEWS", "c6ff4a", 1, size=40)


@S("c05_n4", "people")
def c05_world(F):
    c = F.dark((.05, .05, .09)); c.restore(); c.save()
    def kid(i): return lambda c_: draw_char(c_, extra(i), 1200, 1120, None, dict(face=1, kneel=1, ra_to=(1285, 1105), la_to=(1260, 1110), expr="smug"), F.t)
    for k, (x, y, st, lb) in enumerate(((40, 120, "street", "BRAZIL"), (980, 120, "school_gate", "JAPAN"), (40, 560, "kitchen", "FRANCE"), (980, 560, "playground", "USA"))):
        if F.u < k * .5: continue
        mini_scene(c, x, y, 900, 400, st, kid(170 + k), (1200, 900, 1.7)); tag(c, x + 450, y + 360, lb, "ffd24a", 1, size=34)
    F.capy = 1040


@S("c05_news1")
def c05_news(F):
    c = F.dark((.04, .04, .07)); c.restore(); c.save()
    def fn(c_, x, y, w, h):
        g = cairo.LinearGradient(x, y, x, y + h); g.add_color_stop_rgb(0, *C("1a3a7a")); g.add_color_stop_rgb(1, *C("0a1a3a")); c_.rectangle(x, y, w, h); c_.set_source(g); c_.fill()
        anchor = Ch("NEWS", 360, "2a2a3a", "1a1a2a", "2a2a30", "2a2a2a", "short", "3a2a1a", extra={"tie": "c83a3a"})
        c_.save(); c_.translate(x + w * .3, y + h * .98); c_.scale(1.4, 1.4)
        draw_char(c_, anchor, 0, 0, None, dict(face=0, expr="raised", talk=1, la=(.3, .4), ra=(.3, .4)), F.t); c_.restore()
        c_.rectangle(x, y + h * .74, w, h * .26); fill(c_, C("1a1a22")); c_.rectangle(x, y + h * .74, 300, 64); fill(c_, C("d82a2a")); font(c_, 34); text(c_, "BREAKING", x + 40, y + h * .74 + 46, (1, 1, 1))
        font(c_, 58); text(c_, "THE AURA KID", x + 40, y + h * .74 + 140, (1, 1, 1))
        c_.new_path(); rrect(c_, x + w * .58, y + 90, 420, 260, 10); fill(c_, C("dde4ee"))
        mini_scene(c_, x + w * .58 + 10, y + 100, 400, 240, "school_gate", lambda c2: draw_char(c2, MAX_10, 1200, 1120, 290, dict(face=0, expr="smug"), F.t), (1200, 900, 1.6))
    tv_frame(c, fn); F.capy = 1040


# ============================================================ c06 the rival + the duel (age 14)
@S("c06_n1")
def c06_kai(F):
    c = F.set("hallway", (1350, 800, 1.3), (1350, 800, 1.38))
    F.ch(KAI, 1350, 1110, dict(face=0, expr="smug", mouth="line", la=POCKET, ra=POCKET))
    c = F.screen(); name_card(c, 80, 60, "KAI", "the coolest kid. until you.", "ff5a5a", fade_in(F.u, .2) * (1 - ramp(F.u, 2.8, 3.2)))
    tag(c, 520, 380, "LEATHER JACKET ✓", "c6ff4a", fade_in(F.t, tw_("c06_n1", "leather")))
    tag(c, 1420, 300, "SUNGLASSES INDOORS ✓", "c6ff4a", fade_in(F.t, tw_("c06_n1", "sunglasses")))


@S("c06_n1", "a", 2)
def c06_mirror(F):
    c = F.set("bedroom_night", (1300, 820, 1.35))
    x, d = walk_x(F, 1000, 1240)
    F.ch(KAI, x, 1130, walk_pose(d * .45, 1, 365, expr="smug", mouth="line", la=POCKET, ra=POCKET))
    c.new_path(); rrect(c, 1380, 560, 330, 600, 16); fill(c, C("8a6a4a")); c.new_path(); rrect(c, 1395, 575, 300, 570, 10); fill(c, C("b8ccd8"))
    c.save(); rrect(c, 1395, 575, 300, 570, 10); c.clip(); mx = 1380 + (1380 - x) * .6 + 160
    draw_char(c, KAI, mx, 1120, 330, walk_pose(d * .45, -1, 330, expr="smug", mouth="line", la=POCKET, ra=POCKET, noshadow=1), F.t, light=-1); c.restore()
    c = F.screen(); tag(c, W / 2, 200, "PRACTICE: 3 YEARS", "ffd24a", fade_in(F.u, .3))


@S("c06_kai1")
def c06_challenge(F):
    c = F.set("hallway", (1350, 820, 1.4), (1350, 820, 1.5))
    crowd_row(F, [700, 880, 1820, 2000], 1080, seed=8, h=320, faces=(1, 1, -1, -1), expr="shock")
    F.ch(KAI, 1580, 1110, dict(face=-1, expr="angry", ra=(1.5, 0) if F.t > tw_("c06_kai1", "aura") else POCKET, la=POCKET))
    F.ch(MAX, 1150, 1130, dict(face=1, expr="neutral"))
    c = F.screen(); big_word(c, W / 2, 230, "AURA DUEL", "ff5a5a", fade_in(F.t, tw_("c06_kai1", "aura")), size=120)


@S("c06_n2")
def c06_gym(F):
    c = F.set("gym", (1100, 760, 1.15))
    x, d = walk_x(F, 300, 900, .8)
    smoke(c, 250, 1050, F.t, 1.0, 1.0)
    F.ch(KAI, x, 1150, walk_pose(d * .6, 1, 365, expr="smug", mouth="line", la=POCKET, ra=POCKET))
    if F.t > tw_("c06_n2", "brought"): smoke_machine(c, 380, 1160)
    c = F.screen(); big_word(c, W / 2, 230, "FRIDAY", "ffffff", 1 - ramp(F.u, 1.0, 1.4), size=110, rot=0)


@S("c06_n3")
def c06_flip(F):
    c = F.set("gym", (1100, 760, 1.15))
    fl = tw_("c06_n3", "backflip") - (F.t - F.u); q = ramp(F.u, fl, fl + 1.0); jump = math.sin(q * math.pi) * 230
    shades = F.t < tw_("c06_n3", "sunglasses") + .8
    cx, cy = 1100, 1150 - jump - .5 * 365
    F.ch(KAI, 1100, 1150 - jump, dict(face=1, expr="smug", noshades=not shades, rot=(-q * 2 * math.pi, (cx, cy)) if 0 < q < 1 else None,
                                       la=(2.6, .2) if 0 < q < 1 else POCKET, ra=(2.6, .2) if 0 < q < 1 else POCKET,
                                       ll=(1.2 * math.sin(q * math.pi), 1.5 * math.sin(q * math.pi)), rl=(1.2 * math.sin(q * math.pi), 1.5 * math.sin(q * math.pi))))
    c = F.screen(); panel(c, 60, 40, [("KAI", counter_val(F.t, tw_("c06_n3", "plus"), tw_("c06_n3", "aura", end=True), 2000, 7000), "ffd24a")], w=420)
    if q >= 1: tag(c, 1400, 300, "LANDED ✓", "c6ff4a", fade_in(F.u, fl + 1.1))


@S("c06_n3", "people")
def c06_crowd(F):
    c = F.set("gym", (1200, 560, 1.5))
    crowd_row(F, [300 + k * 230 for k in range(9)], 950, seed=12, h=330, cheer=1., expr="happy")


@S("c06_n3b")
def c06_turn(F):
    c = F.set("gym", (1300, 860, 1.25))
    crowd_row(F, [450, 650, 850], 1280, seed=13, h=380, faces=(1,), expr="shock", look=(1, 0))
    F.ch(JAY, 1050, 1290, dict(face=1, expr="worried", la_to=(1110, 1290 - .82 * 350), ra=DOWN), h=380)
    F.ch(MAX, 1650, 1150, dict(face=-1, expr="neutral"))
    if F.t > tw_("c06_n3b", "bro"): bubble(c, 1200, 760, "do something...", 30, (-1, 1))


@S("c06_n4")
def c06_tie(F):
    tm = tw_("c06_n4", "sit") - (F.t - F.u)
    x, d = walk_x(F, 1700, 1250, 0, tm)
    c = F.set("gym", (x, 860, 1.25))
    kn = ramp(F.u, tm, tm + .5)
    if kn <= 0: F.ch(MAX, x, 1150, walk_pose(d, -1, HT, expr="neutral"))
    else: F.ch(MAX, x, 1150, dict(face=-1, kneel=1, expr="neutral", look=(-.3, .8), ra_to=(x - 85, 1135), la_to=(x - 60, 1140)))
    F.ch(KAI, 750, 1150, dict(face=1, expr="smug", mouth="line", la=POCKET, ra=POCKET))


@S("c06_n5")
def c06_reverse(F):
    c = F.set("gym", (900, 900, 1.5))
    flick = 1 - .55 * (F.t > tw_("c06_n5", "lights")) * (math.sin(F.t * 40) > .3)
    smoke_machine(c, 600, 1160); smoke(c, 660, 1120, F.t, 1.2, .9, rev=True)
    F.ch(KAI, 1050, 1150, dict(face=-1, expr="shock", look=(-1, .4)))
    c = F.screen(); c.set_source_rgba(0, 0, 0, 1 - flick); c.paint()
    if F.t > tw_("c06_n5", "somebody"):
        c.save(); F.cam.apply(c); hd = draw_char(c, extra(77), 1330, 925, 250, dict(face=-1, expr="sad", mouth="frown", la_to=(1300, 925 - .72 * 250)), F.t); tears(c, hd["head"], hd["R"], F.t); c.restore()


@S("c06_n6")
def c06_zero(F):
    c = F.set("gym", cu(1100, 1150, 2.2, 365))
    F.ch(KAI, 1100, 1150, dict(face=0, expr="shock", noshades=1, la=(.3, .2), ra=(.3, .2)))
    z = tw_("c06_n6", "zero")
    v = counter_val(F.t, F.t - F.u + .2, z, 7000, 0) if F.t < z + .1 else counter_val(F.t, tw_("c06_n6", "negative"), tw_("c06_n6", "million", end=True), 0, -1_000_000)
    c = F.screen(); panel(c, 1340, 40, [("KAI AURA", v, "ff5a5a" if F.t > z else "ffd24a")], w=520)
    callout(c, (960, 320), [(700, 160, "ERROR"), (1180, 140, "?!")], fade_in(F.t, tw_("c06_n6", "negative")))


@S("c06_kai2")
def c06_unfair(F):
    c = F.set("gym", (1300, 860, 1.4))
    F.ch(KAI, 1050, 1150, dict(face=1, expr="angry", ra=(1.5, 0), la=(.6, .8)))
    F.ch(MAX, 1550, 1150, dict(face=-1, kneel=1, expr="neutral"))


# ============================================================ c07 the offers
def _suit(i): return Ch(f"SUIT{i}", 390, "2a2c34", "1a1c22", "1e2028", "1a1a1a", "short", "2a1c14", extra={"tie": ["c83a3a", "3a6ad8", "2a2a2a"][i % 3], "shades": 1})


@S("c07_n1")
def c07_offers(F):
    c = F.set("living_room", (1250, 820, 1.25))
    F.ch(MAX, 1250, 1130, dict(face=0, expr="raised"))
    n = 1 + (F.t > tw_("c07_n1", "movie"))
    for k in range(n):
        x = [800, 1700][k]; F.ch(_suit(k), x, 1110, dict(face=1 if x < 1250 else -1, expr="happy", ra=(1.3, .1), hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 30, hp[1] - 40, 60, 80, 4), fill(c_, (1, 1, 1)))}))
    c = F.screen()
    tag(c, 500, 240, "OFFER: SHOELACES", "ffd24a", fade_in(F.t, tw_("c07_n1", "shoe")))
    if n > 1: tag(c, 1420, 240, "$1,000,000 / ROOM", "c6ff4a", fade_in(F.t, tw_("c07_n1", "million")))


@S("c07_n2")
def c07_football(F):
    c = F.set("field", (1200, 700, 1.0))
    tk = tw_("c07_n2", "goes") - (F.t - F.u) - .4; q = ramp(F.u, tk, tk + 1.6)
    F.ch(MAX, 400, 900, dict(face=1, expr="neutral", rl=(.3 * pulse(F.u, tk, .3), 0)), h=250)
    bx = lerp(470, 2050, q); by = 890 - math.sin(q * math.pi) * 520 + 120 * q
    football(c, bx, by, 18, F.t * 8 * (q < 1))
    gk = Ch("GK", 300, "f0c040", "d8a830", "2a2a3a", "2a2a2a", "short", "1a1a1a")
    dive = ramp(F.u, tk + 1.1, tk + 1.6)
    F.ch(gk, 2050 - 80 * dive, 900, dict(face=-1, expr="shock", rot=(-1.2 * dive, (2050 - 80 * dive, 900)), la=(2.4, .2), ra=(2.4, .2)), h=250)
    c = F.screen(); tag(c, W / 2, 200, "FOOTBALLS TOUCHED: " + ("1" if F.u > tk else "0"), "ffd24a", 1)
    if q >= 1: big_word(c, W / 2, 320, "GOAL", "c6ff4a", fade_in(F.u, tk + 1.6), size=130)


@S("c07_n2b")
def c07_rapper(F):
    c = F.set("stage", (1200, 760, 1.3))
    rp = Ch("RAPPER", 380, "e8c040", "c8a030", "2a2a30", "f4f4f4", "short", "1a1a1a", extra={"shades": 1, "cap": "1a1a1a"})
    F.ch(rp, 1200, 1060, dict(face=0, expr="smug", talk=1, ra_to=(1215, 1060 - .78 * 380), la=(2.3 + .3 * math.sin(F.t * 6), .4)))
    notes(c, 1250, 700, F.t, 6, (1, .85, .3), 260)
    c = F.screen(); tag(c, W / 2, 200, "#1 IN 11 COUNTRIES", "c6ff4a", fade_in(F.t, tw_("c07_n2b", "number")))
    tag(c, 1500, 330, "SONG: 'HOW HE DRINKS WATER'", "ffd24a", fade_in(F.u, .6), size=26)


@S("c07_n3")
def c07_cars(F):
    c = F.set("street_night", (1250, 880, 1.2))
    c.new_path(); c.rectangle(0, 0, 0, 0)
    if F.t < tw_("c07_n3", "black"):
        c = F.screen(); big_word(c, W / 2, 400, "MAX BLUE", "3b6fd6", fade_in(F.u, .2), size=120)
        c.new_path(); rrect(c, W / 2 - 160, 520, 320, 200, 10); fill(c, C("3b6fd6"))
        return
    for k, x in enumerate((700, 1300, 1900)): car(c, x, 1250, 1.0, 1, "1a1a20", F.t, 0, driver=1, look=1)
    n = 1 + (F.t > tw_("c07_n3", "men"))
    for k in range(n * 2): F.ch(_suit(k), 900 + k * 250, 1080, dict(face=1, expr="neutral", la=POCKET if k % 2 else (1.3, .1), hold={"la": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 40, hp[1] - 20, 80, 50, 6), fill(c_, C("1a1a1a")))} if not k % 2 else None))


@S("c07_n4")
def c07_spoon(F):
    tt = max(0., F.t - tw_("c07_n4", "then")); c = F.set("street", (1250 + min(tt, 3.5) * 170, 860, 1.15))
    ch = F.t > tw_("c07_n4", "then")
    if not ch:
        F.ch(MOM, 1000, 1080, dict(face=1, expr="happy", la=HIPS, talk=1)); F.ch(DAD, 820, 1080, dict(face=1, expr="neutral", la=CROSS, ra=CROSS))
        F.ch(_suit(0), 1450, 1080, dict(face=-1, expr="happy", ra=(1.3, .1)))
    else:
        x, d = walk_x(F, 1450, 2250, lt(F, "c07_n4", "then"), lt(F, "c07_n4", "then") + 4.5)
        F.ch(_suit(0), x, 1080, walk_pose(d, 1, 390, run=True, expr="shock"))
        mx, md = walk_x(F, 1000, 1950, lt(F, "c07_n4", "then") + .3, lt(F, "c07_n4", "then") + 4.8)
        F.ch(MOM, mx, 1080, walk_pose(md, 1, 385, run=True, expr="angry", ra=(2.6, .2), hold={"ra": lambda c_, hp, a_: (line(c_, [hp, (hp[0] + 20, hp[1] - 70)], C("b08a5a"), 9), c_.new_path(), ell(c_, hp[0] + 26, hp[1] - 86, 16, 22), fill(c_, C("b08a5a")))}))
    c = F.screen(); tag(c, W / 2, 200, "ANSWER: NO", "ff5a5a", fade_in(F.t, tw_("c07_n4", "no")))
