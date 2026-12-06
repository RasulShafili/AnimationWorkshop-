"""seeiq c07–c09: Vance's offer → ScoreGlasses → the divided world (Dad loses his job, Dex alone) → the numbers MOVE."""
from kit import *
from sh_a import geo, vance_on_screen


def limo(F_):
    """inside the black car: leather seats facing each other, tinted window with the school outside"""
    c = F_.dark((.05, .05, .07))
    mini_scene(c, 360, 120, 1200, 460, "school_gate", lambda c_: None, (1200, 760, 1.2))
    c.rectangle(360, 120, 1200, 460); c.set_source_rgba(0, 0, .05, .45); c.fill()
    c.new_path(); rrect(c, 340, 100, 1240, 500, 30); c.set_source_rgb(*C("1a1a20")); c.set_line_width(30); c.stroke()
    c.rectangle(0, 700, W, 380); fill(c, C("15151a"))
    for x0, f in ((140, 1), (1380, -1)):
        c.new_path(); rrect(c, x0, 560, 400, 320, 40); fill(c, C("3a2a22")); c.new_path(); rrect(c, x0, 820, 400, 120, 30); fill(c, C("4a3428"))
    return c


# ================================================================ c07_n1 the black car
@S("c07_n1")
def g01_black_car(F):
    """morning, school gate: a long black car waits at the curb; Leo stops"""
    c = F.set("school_gate", (1200, 840, 1.2))
    car(c, 1500, 1230, 1.5, -1, "1c1c22", F.t)
    who(F, LEO, 900, 1120, dict(face=1, expr="worried"))
    crowd_tags(F, [400, 560], 1120, seed=170, faces=[1], expr="neutral")


@S("c07_n1", "Inside")
def g02_inside(F):
    """inside the car: Vance sits across from Leo; up close the 300 glows"""
    c = limo(F)
    rv = F.ch(VANCE, 1580, 900, dict(face=-1, sit=1, expr="smug", la=DOWN, ra=(1.2, .6)), h=440); score_glasses(c, rv, -1)
    tag_over(F, rv, 300, pop(F, "c07_n1", "three", .3), s=1.2)
    rl = F.ch(LEO, 340, 900, dict(face=1, sit=1, expr="worried"), h=400); tag_over(F, rl, "?")


@S("c07_vance2")
def g03_vance_talk(F):
    """close-up: Vance leans in, voice low"""
    c = limo(F)
    c.new_path(); rrect(c, 1080, 560, 420, 520, 50); fill(c, C("3a2a22"))
    rv = F.ch(VANCE, 1250, 1340, dict(face=-1, sit=1, expr="smug", lean=-.12, ra=(1.3, .7)), h=900); score_glasses(c, rv, -1); tag_over(F, rv, 300)


@S("c07_vance2", "something")
def g04_transfer(F):
    """diagram: a glowing spark leaves the scanner helmet and lands inside Leo's head"""
    c = F.dark((.04, .05, .1))
    helmet(c, 520, 560, 120, F.t, 1, spark=.4, broken=1)
    r = draw_char(c, LEO, 1420, 1240, 1000, dict(face=-1, expr="shock"), F.t)
    q = ease(clamp(F.u / 1.6)); hx, hy = r["head"]; x = lerp(560, hx, q); y = lerp(480, hy, q) - 200 * math.sin(q * math.pi)
    glow(c, x, y, 120, "8ad8ff", .8); c.new_path(); c.arc(x, y, 22, 0, 7); fill(c, (1, 1, 1))
    c.save(); c.set_dash([14, 12]); line(c, [(560 + (hx - 560) * k / 20, 480 + (hy - 480) * k / 20 - 200 * math.sin(k / 20 * math.pi)) for k in range(int(20 * q) + 1)], (.55, .85, 1, .6), 4); c.restore()
    tag(c, 520, 300, "BROKEN SCANNER", RED, 1, 32); tag(c, 1420, 160, "INSIDE YOUR HEAD", QC, fade_in(F.u, 1.5), 36)


@S("c07_vance2", "Imagine")
def g05_imagine(F):
    """Vance opens his hands; behind him a glowing globe covered in tiny numbers"""
    c = limo(F)
    gx, gy = 960, 340; glow(c, gx, gy, 300, "8ad8ff", .3 * fade_in(F.u, .2))
    c.new_path(); c.arc(gx, gy, 200, 0, 7); c.set_source_rgba(.2, .5, .9, .6 * fade_in(F.u, .2)); c.fill()
    rr = random.Random(3)
    for k in range(18):
        a = rr.uniform(0, 6.28); d = rr.uniform(0, 170); v = ext_iq(k); iq_tag(c, gx + d * math.cos(a), gy + d * math.sin(a) * .8, v, F.t, fade_in(F.u, .3 + k * .05), .45)
    rv = F.ch(VANCE, 1580, 900, dict(face=-1, sit=1, expr="happy", la=(1.9, .3), ra=(1.9, .3)), h=440); score_glasses(c, rv, -1); tag_over(F, rv, 300)


# ================================================================ c07_n2 a million dollars; he steals the scan
@S("c07_n2")
def g06_cheque(F):
    """insert: a cheque for $1,000,000, VANCE LABS, made out to LEO"""
    c = F.dark((.05, .05, .08))
    c.save(); c.translate(W / 2, H / 2 - 40); c.rotate(-.03); s_ = 1 + .05 * F.p; c.scale(s_, s_)
    c.new_path(); rrect(c, -620, -250, 1240, 500, 16); fill(c, C("e8f0e4"))
    for k in range(10): line(c, [(-620, -250 + k * 50), (620, -250 + k * 50)], C("dce8d8"), 2)
    font(c, 40); text(c, "VANCE LABS", -560, -170, C("2a3a4a")); vance_logo(c, 520, -170, 1.)
    font(c, 34, False); text(c, "PAY TO:  LEO", -560, -60, C("2a2a3a"))
    font(c, 110); text(c, "$1,000,000", -560, 110, C("2a6a3a"))
    line(c, [(200, 190), (300, 170), (360, 200), (480, 160)], C("2a3a8a"), 4)
    c.restore()


@S("c07_n2", "no.")
def g07_no(F):
    """Leo pushes the cheque back across the seat and shakes his head"""
    c = limo(F)
    rl = F.ch(LEO, 340, 900, dict(face=1, sit=1, expr="determined", ra_to=(560 + 60 * ramp(F.u, .1, .6), 760), look=(math.sin(F.u * 12) * (F.u < 1.2), 0)), h=400); tag_over(F, rl, "?")
    hx, hy = rl["hands"]["ra"]; c.new_path(); rrect(c, hx - 70, hy - 8, 170, 50, 6); fill(c, C("e8f0e4")); font(c, 16); text(c, "$1,000,000", hx - 55, hy + 24, C("2a6a3a"))
    rv = F.ch(VANCE, 1580, 900, dict(face=-1, sit=1, expr="smug"), h=440); score_glasses(c, rv, -1); tag_over(F, rv, 300)
    c = F.screen(); big_word(c, 760, 230, "NO", RED, fade_in(F.u, .1), size=130)


@S("c07_n2", "That")
def g08_lab(F):
    """Vance's lab at night: the broken helmet under a lamp, Leo's brain scan on the big screen; Vance types"""
    c = F.set("vance_lab", (1000, 760, 1.15), (1040, 750, 1.22))
    for sd in (-1, 1):
        c.new_path(); ell(c, 650 + sd * 58, 462, 64, 84); c.set_source_rgba(1, .55, .7, .9); c.set_line_width(6); c.stroke()
        for j in range(3): c.new_path(); c.arc(650 + sd * 58, 430 + j * 32, 27, 3.4 if sd < 0 else 5.4, 5.6 if sd < 0 else 7.6); c.stroke()
    line(c, [(650, 544), (654, 562)], (1, .55, .7, .9), 9)
    glow(c, 680, 455, 50, "ff6a8a", .6 + .3 * math.sin(F.t * 4))
    c.new_path(); rrect(c, 820, YF - 240, 760, 24, 6); fill(c, C("3a4258")); c.rectangle(850, YF - 216, 20, 216); fill(c, C("2a3048")); c.rectangle(1530, YF - 216, 20, 216); fill(c, C("2a3048"))
    helmet(c, 1000, YF - 290, 50, F.t, .6, broken=1); glow(c, 1000, YF - 330, 160, "fff0c0", .25)
    laptop(c, 1300, YF - 240, 1.0, F.t)
    rv = F.ch(VANCE, 1460, YF, dict(face=-1, expr="smug", la_to=(1340 + 6 * math.sin(F.t * 15), YF - 250), ra_to=(1300 + 6 * math.sin(F.t * 13), YF - 252))); score_glasses(c, rv, -1); tag_over(F, rv, 300)
    c = F.screen(); stamp(c, "THAT NIGHT", fade_in(F.u, .2) * (1 - fade_in(F.u, 1.3, .3)), "8ad8ff")


# ================================================================ c07_n3 ScoreGlasses
@S("c07_n3")
def g09_reveal(F):
    """two weeks later on stage: Vance lifts a pair of thin white glasses; camera flashes"""
    c = F.set("tower_stage", (1200, 900, 1.7))
    rv = F.ch(VANCE, 1200, YF, dict(face=0, expr="happy", ra_to=(1300, YF - 470), la=DOWN)); tag_over(F, rv, 300)
    hx, hy = rv["hands"]["ra"]; c.save(); c.translate(hx, hy - 30); c.scale(.35, .35); glasses_product(c, 0, 0, 1., F.t); c.restore()
    rr = random.Random(int(F.t * 6))
    for k in range(3): glow(c, rr.uniform(400, 2000), rr.uniform(900, 1300), 90, "ffffff", .7)
    c = F.screen(); stamp(c, "TWO WEEKS LATER", fade_in(F.u, .2), "8ad8ff")


@S("c07_n3", "ScoreGlasses.")
def g10_product(F):
    """product shot: SCOREGLASSES on a glowing plinth"""
    c = F.dark((.03, .04, .08))
    glasses_product(c, W / 2, 420, 1.3 + .05 * F.p, F.t)
    c.new_path(); ell(c, W / 2, 640, 340, 40); fill(c, C("e8ecf4"), .2)
    big_word(c, W / 2, 780, "SCOREGLASSES", "ffffff", fade_in(F.u, .2), size=110, rot=0)


@S("c07_n3", "Put")
def g11_pov(F):
    """POV through the glasses: a normal street — then a number blinks on above every head"""
    c = F.set("city_street", (1200, 860, 1.3))
    pedestrians(F, 1110, 8, seed=44, tags=pop(F, "c07_n3", "number", .3))
    c = F.screen()
    c.push_group(); c.set_source_rgba(0, 0, 0, .85); c.paint(); c.set_operator(cairo.OPERATOR_CLEAR)
    for sd in (-1, 1): c.new_path(); rrect(c, W / 2 + sd * 470 - 430, 120, 860, 760, 200); c.fill()
    c.pop_group_to_source(); c.paint()
    for sd in (-1, 1): c.new_path(); rrect(c, W / 2 + sd * 470 - 430, 120, 860, 760, 200); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.stroke()


@S("c07_n3", "Ninety")
def g12_price(F):
    """the glasses box with a price sticker: $99"""
    c = F.dark((.06, .06, .1))
    c.new_path(); rrect(c, 560, 220, 800, 560, 20); fill(c, C("f4f6fa"))
    c.save(); c.translate(960, 480); c.scale(.6, .6); glasses_product(c, 0, 0, 1., F.t); c.restore()
    font(c, 44); text(c, "SCOREGLASSES", 960 - tw(c, "SCOREGLASSES") / 2, 700, C("1a1e2a"))
    c.save(); c.translate(1340, 260); c.rotate(.2); c.new_path(); c.arc(0, 0, 130 * fade_in(F.u, .1, .2), 0, 7); fill(c, C("ffd23a")); font(c, 80); text(c, "$99", -tw(c, "$99") / 2, 28, C("1a1a1a")); c.restore()


@S("c07_n3", "sell")
def g13_sold_out(F):
    """phone store page: the stock counter drops to zero — SOLD OUT IN 1 HOUR"""
    c = F.dark((.05, .05, .08))
    def scr(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("f4f6fa")); font(c_, 30); text(c_, "Vance Store", x + 30, y + 90, C("1a1e2a"))
        c_.save(); c_.translate(x + w / 2, y + 250); c_.scale(.5, .5); glasses_product(c_, 0, 0, 1., F.t); c_.restore()
        font(c_, 28); text(c_, "IN STOCK:", x + 40, y + 460, C("2a2a3a")); font(c_, 54); v = counter_val(F.u, 0, 1.4, 5000000, 0); text(c_, v, x + 40, y + 530, C("c83a2a"))
        if F.u > 1.5: c_.new_path(); rrect(c_, x + 30, y + 600, w - 60, 100, 20); fill(c_, C("c83a2a")); font(c_, 44); text(c_, "SOLD OUT", x + w / 2 - tw(c_, "SOLD OUT") / 2, y + 667, (1, 1, 1))
    phone_screen(c, F.t, scr)
    c = F.screen(); tag(c, 1500, 300, "1 HOUR", RED, fade_in(F.u, .8), 44)


# ================================================================ c08_n1 the world divided
@S("c08_n1")
def h01_hire(F):
    """HR line: applicants in a row — only the green one gets HIRED, the rest REJECTED"""
    c = F.set("office", (1200, 840, 1.25))
    vals = [131, 94, 77, 142, 101]
    out = crowd_tags(F, [600, 840, 1080, 1320, 1560], YF, seed=180, faces=[0], expr="neutral", vals=vals)
    c = F.screen()
    for k, (r, v) in enumerate(out):
        a = fade_in(F.u, .3 + k * .12); x = (r["head"][0] - 1200) * 1.25 + W / 2; y = (r["head"][1] - 840) * 1.25 + 540 + 190
        tag(c, x, y, "HIRED" if v >= 120 else "NO", GREEN if v >= 120 else RED, a, 40)


@S("c08_n1", "Schools")
def h02_school_split(F):
    """hallway with three class doors: GREEN / YELLOW / RED — students herded to their colour"""
    c = F.set("hallway", (1200, 800, 1.2))
    for k, (x, lb, col) in enumerate(((600, "GREEN CLASS", GREEN), (1200, "YELLOW CLASS", YEL), (1800, "RED CLASS", RED))):
        c.new_path(); rrect(c, x - 110, 640, 220, 60, 10); fill(c, C("101418")); font(c, 26); text(c, lb, x - tw(c, lb) / 2, 680, C(col))
    for k, (x, v) in enumerate(((560, 133), (660, 126), (1160, 102), (1250, 95), (1760, 74), (1850, 81))):
        r = F.ch(extra(190 + k, 330), x, YF, dict(face=0, expr="sad" if v < 85 else "neutral")); tag_over(F, r, v, s=.8)


@S("c08_n1", "Dating")
def h03_dating(F):
    """dating app: profiles under 120 are blurred out — HIDDEN"""
    c = F.dark((.06, .04, .08))
    def scr(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("fff0f4")); font(c_, 32); text(c_, "Match+", x + 30, y + 90, C("e8507a"))
        for k, v in enumerate((141, 104, 126, 92)):
            yy = y + 140 + k * 175; c_.new_path(); rrect(c_, x + 24, yy, w - 48, 155, 20); fill(c_, C("ffffff"))
            draw_char(c_, extra(200 + k, 300), x + 100, yy + 330, 300, dict(face=0, expr="happy"), F.t)
            iq_tag(c_, x + 280, yy + 90, v, F.t, 1, .7)
            if v < 120: c_.new_path(); rrect(c_, x + 24, yy, w - 48, 155, 20); c_.set_source_rgba(.25, .25, .3, .95); c_.fill(); font(c_, 40); text(c_, "HIDDEN", x + w / 2 - tw(c_, "HIDDEN") / 2, yy + 92, C("ff5a7a"))
    phone_screen(c, F.t, scr, cy=520, scale=1.15)


@S("c08_n1", "hats")
def h04_hats(F):
    """street: people pull beanies down over their heads — the numbers float above the hats anyway"""
    c = F.set("city_street", (1200, 860, 1.4))
    pedestrians(F, 1110, 6, seed=57, hats=1., span=(-100, 2500))
    c = F.screen(); tag(c, W / 2, 230, "IT DOESN'T WORK", RED, pop(F, "c08_n1", "doesn't"), 40)


# ================================================================ c08_n2 Dad loses his job
@S("c08_n2")
def h05_dad_box(F):
    """Dad walks home early, both hands under a cardboard box of his desk things"""
    c = F.set("street", (1200, 860, 1.4), (1100, 860, 1.4))
    x, _ = walk_x(F, 1500, 900)
    r, x = wk(F, DADQ, 1500, 900, 0, F.D, v=98, expr="sad", la_to=(x - 120, YF - 200), ra_to=(x - 20, YF - 200))
    office_box(c, x - 70, YF - 200, .7)


@S("c08_n2", "Twenty")
def h06_boss(F):
    """flashback in his office: the boss in ScoreGlasses looks at Dad's yellow 98 and points to the door"""
    c = F.set("office", (1200, 840, 1.5))
    rb = F.ch(extra(210), 1450, YF, dict(face=-1, expr="bored", ra=(1.5, 0))); score_glasses(c, rb, -1); tag_over(F, rb, 121)
    who(F, DADQ, 1050, YF, dict(face=1, expr="sad"))
    tint(F, (.3, .25, .2), .15)
    c = F.screen(); stamp(c, "20 YEARS · SAME JOB", fade_in(F.u, .2), "ffd23a")


@S("c08_n2", "sits")
def h07_car_dark(F):
    """night: Dad alone in the parked car, hands on the wheel, head down"""
    c = F.set("car_night", (1200, 700, 1.15))
    c.new_path(); rrect(c, 820, 640, 150, 380, 30); fill(c, C("2a2420")); c.new_path(); rrect(c, 820, 960, 330, 70, 20); fill(c, C("3a3028"))
    r = F.ch(DADQ, 1000, 1000, dict(face=1, sit=1, expr="sad", look=(.3, .8), la_to=(1180, 800), ra_to=(1230, 790)), h=520); tag_over(F, r, 98)
    c.new_path(); c.arc(1220, 800, 90, 0, 7); c.set_source_rgb(*C("2a2e3a")); c.set_line_width(16); c.stroke()


@S("c08_dad1")
def h08_dad_talk(F):
    """Leo at the car window, Dad tries to smile"""
    c = F.set("car_night", (1200, 680, 1.5))
    c.new_path(); rrect(c, 820, 640, 150, 380, 30); fill(c, C("2a2420")); c.new_path(); rrect(c, 820, 960, 330, 70, 20); fill(c, C("3a3028"))
    rl = F.ch(LEO, 1560, 1120, dict(face=-1, expr="sad"), h=500); tag_over(F, rl, "?")
    c.new_path(); rrect(c, 1360, 880, 700, 500, 20); fill(c, C("23262e")); line(c, [(1360, 880), (1380, 420), (2000, 420), (2060, 880)], C("15161c"), 26)
    line(c, [(1420, 950), (1520, 950)], C("8a8e98"), 10)
    r = F.ch(DADQ, 1000, 1000, dict(face=1, sit=1, expr="sad", la_to=(1180, 800), ra=DOWN), h=520); tag_over(F, r, 98)
    c.new_path(); c.arc(1220, 800, 90, 0, 7); c.set_source_rgb(*C("2a2e3a")); c.set_line_width(16); c.stroke()


# ================================================================ c08_n3 Dex alone in the rain
@S("c08_n3")
def h09_dex_rain(F):
    """rain: Dex sits alone on a bench eating his sandwich, red 72 dripping"""
    c = F.set("street_rain", (1200, 860, 1.5))
    c.new_path(); rrect(c, 1040, 1060 - 83 - 8, 360, 16, 5); fill(c, C("6a4a2a")); c.new_path(); rrect(c, 1040, 1060 - 220, 360, 14, 5); fill(c, C("6a4a2a"))
    for lx in (1060, 1370): c.rectangle(lx, 1060 - 230, 14, 230); fill(c, C("3a3a40"))
    rd = F.ch(DEX, 1200, 1060, dict(face=1, sit=1, expr="sad", ra_to=hand_mouth(geo(DEX, 1200, 1060, dict(face=1, sit=1), 415)) if int(F.u) % 2 else (1290, 930)), h=415)
    tag_over(F, rd, 72); rain_fx(c, F.t, 260, 4, .5)


@S("c08_n3", "friends")
def h10_friends_leave(F):
    """his old friends walk past in ScoreGlasses, not looking at him"""
    c = F.set("street_rain", (1200, 860, 1.25))
    c.new_path(); rrect(c, 1040, 1060 - 83 - 8, 360, 16, 5); fill(c, C("6a4a2a")); c.new_path(); rrect(c, 1040, 1060 - 220, 360, 14, 5); fill(c, C("6a4a2a"))
    for lx in (1060, 1370): c.rectangle(lx, 1060 - 230, 14, 230); fill(c, C("3a3a40"))
    rd = F.ch(DEX, 1200, 1060, dict(face=1, sit=1, expr="sad"), h=415); tag_over(F, rd, 72)
    for k in range(3):
        x, d = walk_x(F, 1450 + k * 200, 2600 + k * 200); r = F.ch(extra(220 + k), x, 1100, walk_pose(d, 1, 340, expr="smug")); score_glasses(c, r, 1); tag_over(F, r, (128, 122, 135)[k], s=.8)
    rain_fx(c, F.t, 260, 4, .5)


# ================================================================ c08_n4 your fault
@S("c08_n4")
def h11_guilt(F):
    """night bedroom: Leo at the window, the city full of glowing numbers outside"""
    c = F.set("bedroom_night", (1500, 700, 1.5))
    for k in range(6): iq_tag(c, 1410 + k * 58, 420 + (k % 3) * 45, ext_iq(400 + k), F.t, .9, .4)
    r = F.ch(LEO, 1560, YF, dict(face=0, expr="sad", look=(0, -.3))); tag_over(F, r, "?")
    c = F.screen(); tag(c, 520, 420, "YOUR FAULT?", RED, fade_in(F.u, .6), 44)


@S("c08_n4", "Vance")
def h12_stolen(F):
    """TV in the dark bedroom: Vance grinning — callout STOLEN FROM YOUR HEAD"""
    c = F.dark((.03, .03, .06))
    tv_frame(c, lambda c_, x, y, w, h: vance_on_screen(F, c_, x, y, w, h))
    tag(c, 1560, 180, "STOLEN FROM YOUR HEAD", RED, fade_in(F.u, .3), 34)


# ================================================================ c09_n1 Dex asks Nia for help
@S("c09_n1")
def i01_dex_asks(F):
    """empty classroom after school: Dex stands awkwardly at Nia's desk, hands in pockets"""
    c = F.set("classroom", (1300, 820, 1.5))
    rn = sit_desk(F, NIA, 1150, YF, p=dict(expr="raised", look=(1, -.3))); tag_over(F, rn, 181)
    rd = F.ch(DEX, 1500, YF, dict(face=-1, expr="worried", la=POCKET, ra=POCKET)); tag_over(F, rd, 72)
    c = F.screen(); stamp(c, "AFTER SCHOOL", fade_in(F.u, .2), "ffd23a")


@S("c09_n1", "Every")
def i02_study(F):
    """they study side by side day after day — DAY 1…9, his test grades climb F → D → C"""
    c = F.set("classroom", (1200, 860, 1.7))
    table_between(F, 1020, 1380, YF)
    rn = sit_side(F, NIA, 960, YF, 1, hands_on=1020); tag_over(F, rn, 181)
    rd = sit_side(F, DEX, 1440, YF, -1, h=415, p=dict(expr="determined", la_to=(1330, YF - 140), ra_to=(1300 + 20 * math.sin(F.t * 12), YF - 140))); tag_over(F, rd, 72)
    day = 1 + min(8, int(F.u / max(F.D, .1) * 9)); g = "FDDDCCCCC"[day - 1]
    flat_paper(c, 1200, table_top_y(YF))
    c = F.screen(); stamp(c, f"DAY {day}", 1, "ffd23a"); paper(c, 1650, 330, g, .7, .05)


@S("c09_dex2")
def i03_dex_talk(F):
    """close-up Dex: quiet, embarrassed"""
    c = F.set("classroom", cuq(1440, z=2.3, h=415))
    table_between(F, 1020, 1380, YF)
    rd = sit_side(F, DEX, 1440, YF, -1, h=415, p=dict(expr="worried", look=(-1, .3))); tag_over(F, rd, 72)


# ================================================================ c09_n2 the number moves
@S("c09_n2")
def i04_flicker(F):
    """day ten: over Dex's head the 72 flickers… and turns into a 75"""
    c = F.set("classroom", cuq(1440, z=2.0, h=415))
    table_between(F, 1020, 1380, YF)
    rd = sit_side(F, DEX, 1440, YF, -1, h=415, p=dict(expr="determined", la_to=(1330, YF - 140), ra_to=(1300, YF - 140)))
    t1 = lt(F, "c09_n2", "seventy-five."); fl = F.u > t1 - 1.2 and F.u < t1
    tag_over(F, rd, 75 if F.u >= t1 else 72, flick=1 if fl else 0)
    c = F.screen(); stamp(c, "DAY 10", 1, "ffd23a")
    if F.u >= t1: tag(c, 600, 300, "+3", GREEN, fade_in(F.u, t1), 50)


@S("c09_n2", "next")
def i05_81(F):
    """next week: 81 — Dex grins at a C+ paper"""
    c = F.set("classroom", cuq(1440, z=2.0, h=415))
    table_between(F, 1020, 1380, YF)
    rd = sit_side(F, DEX, 1440, YF, -1, h=415, p=dict(expr="happy", ra_to=(1330, YF - 260)))
    hx_, hy_ = rd["hands"]["ra"]; paper(c, hx_, hy_ - 40, "C+", .35, -.1)
    tag_over(F, rd, 81 if F.u > lt(F, "c09_n2", "eighty-one.") else 75)
    c = F.screen(); stamp(c, "NEXT WEEK", 1, "ffd23a")


# ================================================================ c09_nia2 the numbers move — the science
@S("c09_nia2")
def i06_nia_up(F):
    """Nia jumps to her feet, pointing at Dex's number"""
    c = F.set("classroom", (1200, 840, 1.6))
    rn = F.ch(NIA, 1000, YF, dict(face=1, expr="happy", ra=(2.2, .2), bob=-10 * pulse(F.u, .3, .3))); tag_over(F, rn, 181)
    rd = sit_side(F, DEX, 1440, YF, -1, h=415, p=dict(expr="shock")); tag_over(F, rd, 81)
    c = F.screen(); big_word(c, W / 2, 230, "THE NUMBERS MOVE!", GREEN, fade_in(F.u, .2), size=100)


@S("c09_nia2", "Scientists")
def i07_science(F):
    """motion graphic: London study — teen brain scans 4 years apart; some scores +20"""
    c = F.dark((.04, .06, .12))
    tag(c, W / 2, 110, "LONDON STUDY · TEENAGERS · 4 YEARS", QC, 1, 34)
    for k, (x, lb, v) in enumerate(((560, "AGE 14", 100), (1360, "AGE 18", 120))):
        a = fade_in(F.u, .2 + k * .8); c.push_group()
        for j in range(5): c.new_path(); ell(c, x, 420, 100 + j * 34, 80 + j * 26); c.set_source_rgba(.4, .85, 1, .55 - j * .08); c.set_line_width(4); c.stroke()
        font(c, 40); text(c, lb, x - tw(c, lb) / 2, 660, (1, 1, 1)); c.pop_group_to_source(); c.paint_with_alpha(a)
        iq_tag(c, x, 290, v, F.t, a, 1.2)
    a = fade_in(F.u, 1.4); big_word(c, W / 2, 440, "+20", GREEN, a, size=130, rot=0)
    c.save(); c.set_dash([16, 12]); line(c, [(760, 420), (1150, 420)], (.3, 1, .5, a), 6); c.restore()
    tag(c, W / 2, 780, "THE BRAIN IS A MUSCLE", GREEN, pop(F, "c09_nia2", "muscle."), 40)


@S("c09_nia2", "Vance")
def i08_river(F):
    """a photo of a rushing river, pinned and frozen — 'Vance froze a photo of a river'"""
    c = F.dark((.05, .05, .08))
    c.save(); c.translate(W / 2, H / 2 - 40); c.rotate(.02)
    c.new_path(); rrect(c, -520, -320, 1040, 640, 8); fill(c, C("f4f0e4"))
    mini_scene(c, -480, -280, 960, 520, "river", lambda c_: None, (1200, 700, 1.3))
    q = fade_in(F.u, .8, .6); c.rectangle(-480, -280, 960, 520); c.set_source_rgba(.85, .95, 1, .55 * q); c.fill()
    for k in range(6): line(c, [(-480 + k * 190, -280), (-400 + k * 170, 240)], (1, 1, 1, .5 * q), 3)
    c.restore()
    tag(c, 1500, 140, "FROZEN PHOTO", QC, q, 36)


# ================================================================ c09_n3 Poppy goes up, Vance goes down
@S("c09_n3")
def i09_poppy_read(F):
    """Poppy reads a picture book on the sofa; her 140 ticks up to 146"""
    c = F.set("living_room", (1200, 860, 1.8))
    r = sit_side(F, POPPY, 1150, YF, 1, p=dict(expr="happy", look=(1, .4), la_to=(1220, YF - 110), ra_to=(1250, YF - 115)), col="c8604a")
    c.new_path(); rrect(c, 1200, YF - 160, 90, 70, 6); fill(c, C("e85a5a")); c.new_path(); rrect(c, 1208, YF - 154, 74, 58, 3); fill(c, C("f6f2e6"))
    v = int(counter_val(F.u, lt(F, "c09_n3", "one-forty"), lt(F, "c09_n3", "one-forty-six.") + .3, 140, 146))
    tag_over(F, r, v)


@S("c09_n3", "Vance")
def i10_vance_down(F):
    """TV: Vance swears the glasses are perfect — his 300 flickers to 293"""
    c = F.dark((.03, .03, .06))
    t1 = lt(F, "c09_n3", "down.")
    tv_frame(c, lambda c_, x, y, w, h: vance_on_screen(F, c_, x, y, w, h, num=293 if F.u > t1 else 300))
    tag(c, 1560, 180, "LYING", RED, fade_in(F.u, .5), 40)


# ================================================================ c09_n4 updates once a year
@S("c09_n4")
def i11_calendar(F):
    """calendar insert: one red circle — WORLD SCORE DAY · the only update of the year"""
    c = F.dark((.05, .05, .09))
    c.new_path(); rrect(c, 520, 120, 880, 760, 20); fill(c, C("f6f6f8")); c.rectangle(520, 120, 880, 120); fill(c, C("c83a3a"))
    font(c, 54); text(c, "CALENDAR", 960 - tw(c, "CALENDAR") / 2, 200, (1, 1, 1))
    for d in range(30):
        x = 570 + (d % 7) * 118; y = 320 + (d // 7) * 110; font(c, 34); text(c, str(d + 1), x, y, C("3a3a44"))
    c.new_path(); c.arc(570 + 1 * 118 + 18, 320 + 4 * 110 - 12, 46 * fade_in(F.u, .4), 0, 7); c.set_source_rgb(*C("c83a3a")); c.set_line_width(7); c.stroke()
    tag(c, 1680, 520, "WORLD SCORE DAY", RED, fade_in(F.u, .7), 34)
    tag(c, 1680, 600, "UPDATE: ONCE A YEAR", "ffffff", pop(F, "c09_n4", "once"), 30)


@S("c09_n4", "stuck")
def i12_forever(F):
    """a padlock snaps shut on a red 72 tag — FOREVER"""
    c = F.dark((.04, .03, .06))
    iq_tag(c, W / 2 - 160, 640, 72, F.t, 1, 4.)
    q = ease(clamp(F.u / .6)); y = lerp(150, 440, q); X = W / 2 + 300
    c.new_path(); c.arc(X, y, 90, math.pi, 0); c.set_source_rgb(*C("b8bcc8")); c.set_line_width(30); c.stroke()
    c.new_path(); rrect(c, X - 140, y, 280, 220, 24); fill(c, C("d8a830")); c.new_path(); c.arc(X, y + 90, 22, 0, 7); fill(c, C("3a2a10"))
    if q >= 1: shake(F, 6, .6, .9)
    big_word(c, W / 2, 860, "FOREVER", RED, pop(F, "c09_n4", "Forever."), size=120, rot=0)
