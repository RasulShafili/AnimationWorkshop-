"""timecoin c07–c09: the price of grandma (Milo gives 10 years, turns 23) → Hale's Free Year plan → into the tower."""
from sh_b import *
from sh_b import _bike, _scooter, _gchair
from sets import hospital_bed

BED_Y = 930          # body line of the patient in the hospital bed


def rose_arm(c, x0, y0, x1, y1, ring=1.):
    """Rose's forearm out of the quilt: lilac sleeve → dark hand, gold ring on the wrist"""
    line(c, [(x0, y0), (lerp(x0, x1, .7), lerp(y0, y1, .7))], C("8a6ab0"), 30); line(c, [(lerp(x0, x1, .7), lerp(y0, y1, .7)), (x1, y1)], C("121216"), 22)
    c.new_path(); c.arc(x1, y1, 15, 0, 7); fill(c, C("121216"))
    if ring: wx, wy = lerp(x0, x1, .72), lerp(y0, y1, .72); c.new_path(); c.arc(wx, wy, 15, 0, 7); c.set_source_rgba(*C(GOLD), ring); c.set_line_width(7); c.stroke(); glow(c, wx, wy, 40, GOLD, .4 * ring)


def rose_bed(F_, ch=None, p=None, xh=1500):
    hospital_bed(F_.c, xh - 520, xh + 160, BED_Y + 40)
    q = dict(expr="tired"); q.update(p or {})
    in_bed(F_, ch or ROSE, xh, BED_Y, 340, q, col="c8d8e8")


# ================================================================ c07 the price of grandma
@S("c07_n1")
def d01_phone(F):
    """Milo's kitchen: the phone on the table buzzes, the screen says HOSPITAL"""
    c = F.dark((.08, .07, .07)); big_hand(c, 980, 820, 1.4)
    c.new_path(); rrect(c, 780, 220, 360, 640, 40); fill(c, C("1a1a20")); c.new_path(); rrect(c, 800, 250, 320, 580, 28); fill(c, C("e84a3a") if int(F.t * 4) % 2 else C("c83a2a"))
    font(c, 44); text(c, "HOSPITAL", 960 - tw(c, "HOSPITAL") / 2, 420, (1, 1, 1)); font(c, 30); text(c, "incoming call", 960 - tw(c, "incoming call") / 2, 470, (1, 1, 1))
    for k in range(3): c.new_path(); c.arc(960, 640, 50 + k * 40 + (F.t * 60) % 40, 0, 7); c.set_source_rgba(1, 1, 1, .3 - k * .08); c.set_line_width(4); c.stroke()


@S("c07_n1", "hospital")
def d02_run(F):
    """hospital corridor: Milo runs in"""
    c = F.set("hospital", (1200, 790, 1.2), (1300, 790, 1.2))
    go(F, MILO, 520, 1500, 0, F.D, run=True, expr="worried")
    F.ch(DOCTOR, 1900, YF, dict(face=-1, expr="worried"))


@S("c07_n1", "doctor")
def d03_doctor(F):
    """Rose in bed asleep; the doctor lifts her wrist and shows Milo"""
    c = F.set("hospital", (1350, 760, 1.5))
    rose_bed(F, p=dict(expr="tired", blink=1))
    rose_arm(F.c, 1360, BED_Y + 4, 1270, 846, .5 + .5 * (int(F.t * 5) % 2))
    F.ch(DOCTOR, 1110, YF, dict(face=1, expr="sad", ra_to=(1262, 846), la_to=(1250, 870)))
    F.ch(MILO, 880, YF, dict(face=1, expr="worried"))


@S("c07_n1", "Three")
def d04_three_weeks(F):
    """insert: her ring flickers — 0 Y 0 M 21 D"""
    c = wrist_insert(F, 21 / 365, txt="0 Y  0 M  21 D", sleeve="dce6f0", label="THREE WEEKS")
    if int(F.t * 6) % 3 == 0: gold_tint(c, -1)


@S("c07_n2")
def d05_take_hand(F):
    """Milo takes her hand without a word"""
    c = F.set("hospital", (1290, 780, 1.75), (1320, 770, 2.0))
    rose_bed(F, p=dict(expr="tired", blink=1))
    rose_arm(F.c, 1420, BED_Y + 4, 1330, 880, .6)
    F.ch(MILO, 1180, YF, dict(face=1, expr="determined", la_to=(1322, 884), ra_to=(1338, 870)))


@S("c07_n2", "Ten")
def d06_wrists(F):
    """macro: two wrists pressed together, gold light flows from the teal sleeve into the lilac one"""
    c = F.dark((.1, .08, .06)); glow(c, 960, 540, 600, GOLD, .25)
    for sd, col, sk in ((1, "1ea0a0", (.07, .07, .09)), (-1, "dce6f0", (.07, .07, .09))):
        c.save(); c.translate(960, 560); c.scale(sd, 1); c.rotate(-.06)
        c.new_path(); rrect(c, -1100, -90, 680, 180, 36); fill(c, C(col))
        c.new_path(); c.move_to(-440, -74); c.line_to(-30, -58); c.curve_to(10, -50, 10, 50, -30, 58); c.line_to(-440, 74); c.close_path(); fill(c, sk)
        c.new_path(); ell(c, -170, 0, 30, 80); c.set_source_rgb(*C(GOLD)); c.set_line_width(16); c.stroke(); c.restore()
    transfer(c, (790, 540), (1130, 540), ramp(F.u, .2, .8), F.t, w=1.4)
    q = ramp(F.u, .3, max(.8, F.D * .7)); ring_readout(c, 560, 300, fmt_years(lerp(67.18, 57.18, q)), 1, .8)
    ring_readout(c, 1360, 300, fmt_years(lerp(21.5 / 365, 10 + 21.5 / 365, q)), 1, .8, col="c8a8f0")


@S("c07_n3")
def d07_rose_young(F):
    """Rose's grey hair turns brown, her hands stop shaking; she sits up in bed"""
    c = F.set("hospital", (1360, 780, 1.6), (1400, 770, 1.8))
    q = ramp(F.u, .3, 1.6)
    rose_bed(F, ROSE if q < .5 else ROSE_YOUNG, dict(expr="tired" if q < .5 else "shock", blink=0))
    glow(F.c, 1500, BED_Y - 40, 260, GOLD, .9 * math.sin(math.pi * q))                         # the change happens in a gold flash
    for j in range(16): a_ = j / 16 * 6.283 + F.t; F.c.new_path(); F.c.arc(1500 + math.cos(a_) * 150 * q, BED_Y - 40 + math.sin(a_) * 90 * q, 6, 0, 7); F.c.set_source_rgba(1, .86, .45, math.sin(math.pi * q)); F.c.fill()


@S("c07_n3", "mirror")
def d08_mirror(F):
    """the window turned mirror: Milo's reflection is a young man of 23 — he touches his own face"""
    c = F.set("hospital", (1100, 760, 1.9))
    mirror(c, 1100, 520, 520, 700)
    c.save(); c.new_path(); rrect(c, 840, 170, 520, 700, 8); c.clip()
    F.ch(MILO23, 1100, 1000, dict(face=0, expr="shock", la_to=(1030, 735)), 360); c.restore()
    c = F.screen(); ring_readout(c, 1450, 260, "LOOKS 23", pop(F, "c07_n3", "twenty"), .9, col="ff9a5a")


@S("c07_n3", "voice")
def d09_milo23(F):
    """medium: the young man in Milo's too-small hoodie, sleeves short, shocked"""
    c = F.set("hospital", cuq(1200, 2.3, 405), cuq(1200, 2.6, 405))
    F.ch(MILO23, 1200, YF, dict(face=0, expr="shock", la=(.6, 1.2), ra=(.6, 1.2), mouth="o"))


@S("c07_rose2")
def d10_rose_cries(F):
    """Rose (now ~60) holds his face with both hands, eyes wet"""
    c = F.set("hospital", (1350, 770, 1.85), (1340, 760, 2.05))
    hospital_bed(F.c, 1180, 1860, BED_Y + 40)
    F.ch(ROSE_YOUNG, 1460, BED_Y + 120, dict(face=-1, sit=1, expr="sad", la_to=(1280, 700), ra_to=(1300, 720)), 345)
    quilt(F.c, 1180, 1500, BED_Y - 20, BED_Y + 60, "c8d8e8")
    F.ch(MILO23, 1180, YF, dict(face=1, expr="sad"))


@S("c07_milo1")
def d11_milo_answer(F):
    """close on Milo (23), a small smile"""
    c = F.set("hospital", cuq(1180, 2.4, 395))
    F.ch(MILO23, 1180, YF, dict(face=1, expr="happy"))


@S("c07_milo1", "fell")
def d12_bike_memory(F):
    """warm flashback: little Milo falls off the bike, young Rose kneels and picks him up"""
    c = F.set("playground", (1200, 820, 1.5))
    c.save(); c.translate(1600, YF - 6); c.scale(1, .32); _bike(c, 0, 0, .85); c.restore()              # the bike lies flat on the grass (fell over)
    F.ch(ROSE_YOUNG, 1250, YF, dict(face=1, kneel=1, expr="happy", la_to=(1372, 1000), ra_to=(1398, 1006), ring=0.))
    F.ch(Ch("MILO6", 210, "1ea0a0", "168080", "2c3550", "f2f2f2", "messy", "7a4a24", sleeves="short", kind="boy", headk=1.35), 1390, YF,
         dict(face=-1, expr="sad", ring=0.), 210)
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(.9, .75, .5, .22), c_.fill()))


# ================================================================ c08 the plan
@S("c08_n1")
def d13_hale25(F):
    """Hale, now 25, in his glass office over the city, champagne-gold suit"""
    c = F.set("tower_dusk", (1200, 720, 1.4))
    F.ch(HALE, 1200, 1090, dict(face=0, expr="smug", la=HIPS, ra=(1.3, 1.2)))
    c = F.screen(); ring_readout(c, 1450, 230, "HALE · LOOKS 25", 1, .8)


@S("c08_n1", "news")
def d14_ads(F):
    """every screen in the city: FREE YEAR · TOMORROW 12:00"""
    c = F.set("limo_street", (1200, 700, 1.0))
    for x, y, w, h in ((640, 440, 460, 270), (1200, 420, 540, 300), (1760, 440, 460, 270)):
        big_screen(c, x, y, w, h, lambda c_, x0, y0, w_, h_: (c_.set_source_rgb(*C("2a1a08")), c_.paint(), font(c_, h_ * .2), text(c_, "FREE YEAR", x0 + 30, y0 + h_ * .45, C(GOLD)),
                                                              font(c_, h_ * .1), text(c_, "TOMORROW 12:00", x0 + 30, y0 + h_ * .7, (1, 1, 1))))
    pedestrians(F, YF, 4, seed=75, tags=0)


@S("c08_hale3")
def d15_hale_ad(F):
    """Hale's broadcast: warm smile, hand on heart"""
    c = F.set("broadcast", med(1200, z=1.8), med(1200, z=1.95))
    F.c.new_path(); ell(F.c, 1200, YF, 150, 22); fill(F.c, (0, 0, 0, .35))          # contact shadow
    F.ch(HALE, 1200, YF, dict(face=0, expr="happy", ra_to=(1180, 860), la=(1.0, .5)))


@S("c08_hale3", "touch")
def d16_gate_clock(F):
    """insert: a Tap Gate with a countdown 12:00 above it"""
    c = F.set("corner_shop", (1640, 720, 2.4))
    tap_gate(c, 1640, 1090, 1., F.t, lit=.7)
    c = F.screen(); ring_readout(c, W / 2, 200, "FREE YEAR · 12:00", 1, 1.)


@S("c08_june2")
def d17_june_math(F):
    """June at her desk, laptop math: 8,000,000,000 × 1 YEAR → one man"""
    c = F.set("june_room", (1950, 760, 1.6))
    sit_side(F, JUNE, 1900, YF, 1, hands_on=2010)
    table_between(F, 2010, 2400, YF, col="6a5038")
    laptop(F.c, 2150, table_top_y(YF), 1.1, F.t)
    F.ch(MILO23, 1650, YF, dict(face=1, expr="worried"))
    F.ch(AMIR, 1480, YF, dict(face=1, expr="worried"))
    c = F.screen(); ring_readout(c, 1000, 230, counter_val(F.u, .3, 2.5, 0, 8_000_000_000) + " YEARS", 1, .8)


@S("c08_june2", "never")
def d18_hale_forever(F):
    """graphic: one gold figure grows while a crowd of grey figures shrinks"""
    c = F.dark((.18, .14, .10)); glow(c, 960, 700, 900, GOLD, .18); q = ramp(F.u, 0, F.D)
    for k in range(16): draw_char(c, extra(500 + k, 180), 140 + k * 70, 980, 180 * (1 - .4 * q), dict(face=0, expr="sad", age=q), F.t, alpha=.7)
    glow(c, 1580, 700, 400, GOLD, .3 + .3 * q); draw_char(c, HALE, 1580, 980, 400 + 220 * q, dict(face=0, expr="smug"), F.t)


@S("c08_n2")
def d19_reverse_idea(F):
    """June's laptop screen: animated diagram, arrows from gates to tower… then they flip"""
    c = F.dark((.04, .05, .08))
    def scr(c_, x, y, w, h):
        c_.set_source_rgb(*C("0e1424")); c_.paint(); flip = F.t > tw_("c08_n2", "back")
        tx, ty = x + w / 2, y + 140; tsets._hourglass_logo(c_, tx, ty, .6)
        for k in range(8):
            gx, gy = x + 100 + k * (w - 200) / 7, y + h - 120; c_.new_path(); rrect(c_, gx - 20, gy - 40, 40, 80, 8); c_.set_source_rgb(*C("8a94a4")); c_.fill()
            a, b = ((gx, gy - 50), (tx, ty + 60)) if not flip else ((tx, ty + 60), (gx, gy - 50))
            transfer(c_, a, b, 1., F.t + k * .2, n=8, w=.5, col=GOLD if not flip else "7affb0")
    big_screen(c, W / 2, H / 2 - 30, 1500, 840, scr)


@S("c08_n2", "master")
def d20_master_gate(F):
    """the plan on June's wall: a photo of the roof, a red circle around the master gate"""
    c = F.dark((.2, .17, .12)); c.new_path(); rrect(c, 420, 120, 1080, 760, 10); fill(c, (1, 1, 1))
    sc = .78 + .08 * F.p                                                   # slow push into the photo, gate centred
    c.save(); c.new_path(); rrect(c, 450, 150, 1020, 700, 4); c.clip(); c.translate(450, 150); c.scale(sc, sc); c.translate(-1000, -450)
    tsets.tower_roof(c, 2400, 1350); master_gate(c, 1500, 1060, 1., F.t, .5); c.restore()
    gx, gy = 450 + 500 * sc, 150 + 450 * sc; c.new_path(); ell(c, gx, gy, 230, 200); c.set_source_rgb(*C("e83a2a")); c.set_line_width(10); c.stroke()
    c.new_path(); rrect(c, 760, 60, 400, 70, 8); fill(c, (.96, .92, .7)); font(c, 40); text(c, "HOLD IT AT 12:00", 960 - tw(c, "HOLD IT AT 12:00") / 2, 110, C("2a1a0a"))   # paper label on top


@S("c08_amir2")
def d21_amir_nope(F):
    """Amir backs away with both hands up; June and Milo turn to him"""
    c = F.set("june_room", (1500, 760, 1.6))
    F.ch(JUNE, 1200, YF, dict(face=1, expr="raised"))
    F.ch(MILO23, 1420, YF, dict(face=1, expr="neutral"))
    x = 1700 + 120 * ramp(F.u, 2.4, 3.6)
    F.ch(AMIR, x, YF, dict(face=-1, expr="worried", la=(2.5, .6), ra=(2.5, .6)))


@S("c08_amir2", "Not")
def d22_amir_close(F):
    """close: Amir, deadpan 'not me'"""
    c = F.set("june_room", cuq(1700, 2.6, 345))
    F.ch(AMIR, 1700, YF, dict(face=0, expr="bored", la=(2.5, .6), ra=(2.5, .6)))


# ================================================================ c09 into the tower
@S("c09_n1")
def d23_clock(F):
    """big tower clock 11:50 over the plaza"""
    c = F.dark((.5, .7, .9)); c.new_path(); c.arc(960, 540, 380, 0, 7); fill(c, C("f4f0e4")); c.new_path(); c.arc(960, 540, 380, 0, 7); c.set_source_rgb(*C("c8a24a")); c.set_line_width(30); c.stroke()
    for k in range(12): a = k / 12 * 6.283; line(c, [(960 + math.sin(a) * 320, 540 - math.cos(a) * 320), (960 + math.sin(a) * 350, 540 - math.cos(a) * 350)], C("2a2a30"), 12)
    m = 50 + F.u * .5; line(c, [(960, 540), (960 + math.sin(m / 60 * 6.283) * 300, 540 - math.cos(m / 60 * 6.283) * 300)], C("2a2a30"), 14)
    h = 11 + m / 60; line(c, [(960, 540), (960 + math.sin(h / 12 * 6.283) * 200, 540 - math.cos(h / 12 * 6.283) * 200)], C("2a2a30"), 22)
    stamp(c, "11:50", 1, GOLD)


@S("c09_n1", "three")
def d24_walk_in(F):
    """the three walk into the Minute Bank: Amir (delivery cap, pizza box), June (laptop), Milo (23, tight suit)"""
    c = F.set("bank_lobby", (1200, 680, .95), (1100, 680, .95))
    x0 = 2000 - 900 * ramp(F.u, 0, F.D)
    r = F.ch(AMIR_DELIV, x0, YF, walk_pose(900 * ramp(F.u, 0, F.D), -1, 345, ra=(1.5, .3)))
    pizza_box(F.c, r["hands"]["ra"][0] - 20, r["hands"]["ra"][1] + 10, .8, 1)
    F.ch(JUNE, x0 + 220, YF, walk_pose(900 * ramp(F.u, 0, F.D) + 60, -1, 340))
    F.ch(MILO_SUIT, x0 + 440, YF, walk_pose(900 * ramp(F.u, 0, F.D) + 120, -1, 395))
    F.ch(GUARD, 500, YF, dict(face=1, expr="bored"))


@S("c09_n1", "suit")
def d25_tight_suit(F):
    """medium on Milo in a suit three sizes too small, sleeves halfway up his arms"""
    c = F.set("bank_lobby", med(1200, z=1.9, h=395))
    F.ch(MILO_SUIT, 1200, YF, dict(face=0, expr="worried", la=(.25, .2), ra=(.25, .2)))
    c = F.c
    c = F.screen(); stamp(c, "NOBODY STOPS YOU", pop(F, "c09_n1", "Nobody"), GOLD, 230)


@S("c09_n2")
def d26_elevator(F):
    """elevator display counting floors 1 → 100"""
    c = F.dark((.42, .43, .46)); sh = 4 * math.sin(F.t * 30) * (1 - ramp(F.u, F.D - .5, F.D))           # brushed-steel cabin, slight hum shake
    for x in range(120, 1920, 180): line(c, [(x, 300), (x, 1080)], (1, 1, 1, .08), 4)
    c.rectangle(0, 1030, W, 50); fill(c, C("2a2a2e")); line(c, [(0, 300), (W, 300)], C("8a8c94"), 8)
    for k in range(3): c.new_path(); rrect(c, 300 + k * 520, 120, 280, 60, 30); fill(c, (1, 1, .9, .7))                  # ceiling lights
    c.new_path(); rrect(c, 1620, 520, 120, 260, 12); fill(c, C("6a6c74"))
    for k in range(4): c.new_path(); c.arc(1680, 560 + k * 56, 18, 0, 7); fill(c, C("f2c230") if k == 0 else C("d8d8dc"))   # button panel
    c.new_path(); rrect(c, 760, 330, 400, 170, 16); fill(c, C("0a0a0c"))
    v = int(lerp(1, 100, ramp(F.u, 0, F.D * .8))); font(c, 120); text(c, str(v), 930 - tw(c, str(v)) / 2, 460, C(GOLD))
    c.new_path(); c.move_to(1100, 370); c.line_to(1135, 430); c.line_to(1065, 430); c.close_path(); fill(c, C(GOLD))
    c.save(); c.translate(0, sh)
    draw_char(c, AMIR_DELIV, 640, 1050, 345 * 1.45, dict(face=0, expr="worried", ra=(1.5, .3)), F.t)
    draw_char(c, JUNE, 960, 1050, 340 * 1.45, dict(face=0, expr="determined"), F.t)
    draw_char(c, MILO_SUIT, 1300, 1050, 405 * 1.45, dict(face=0, expr="worried", look=(0, -1)), F.t); c.restore()


@S("c09_n2", "vault")
def d27_vault(F):
    """the vault: the giant hourglass, a storm of gold inside; three tiny figures at its foot"""
    c = F.set("vault", (1150, 680, 1.0), (1150, 670, 1.06))
    hourglass(c, 1250, 640, 620, 700, F.t, .75, 1.2)
    for k, (ch, x) in enumerate(((AMIR_DELIV, 830), (JUNE, 690), (MILO_SUIT, 550))): F.ch(ch, x, YF, dict(face=1, expr="shock", look=(1, -.6)))


@S("c09_n2", "Every")
def d28_storm_close(F):
    """close inside the glass: tiny gold sparks each carrying a little kid's face silhouette"""
    c = F.dark((.05, .04, .02)); hourglass(c, 960, 740, 1900, 2000, F.t, .95, 2.)


@S("c09_n3")
def d29_june_plug(F):
    """June plugs the laptop into a wall port, code races"""
    c = F.set("vault", (1900, 800, 1.5), (1920, 790, 1.65))
    table_between(F, 1830, 2160, YF, col="5a5e66")                                                   # steel desk by the wall port
    c.new_path(); rrect(c, 2180, 900, 70, 90, 8); fill(c, C("d8d8dc")); c.new_path(); rrect(c, 2200, 925, 30, 40, 4); fill(c, C("2a2a2e"))   # wall port
    ty = table_top_y(YF); c.new_path(); c.move_to(2080, ty - 6); c.curve_to(2150, ty + 20, 2210, ty - 10, 2215, 990); c.set_source_rgb(*C("1a1a1e")); c.set_line_width(9); c.stroke()  # cable
    laptop(F.c, 1990, ty, 1.1, F.t * 3)
    F.ch(JUNE, 1760, YF, dict(face=1, expr="determined", la_to=(1945, ty - 4), ra_to=(1975, ty - 6)))


@S("c09_n3", "Amir")
def d30_vending(F):
    """Amir shoves a vending machine across the elevator doors"""
    c = F.set("vault", (600, 760, 1.6))
    vx = 700 - 160 * ramp(F.u, .1, 1.2)
    c.new_path(); rrect(c, 300, 600, 300, 480, 8); fill(c, C("8a94a4")); line(c, [(450, 600), (450, 1080)], C("5a646e"), 6)
    c.new_path(); rrect(c, vx - 110, 640, 220, 440, 10); fill(c, C("d83a2a")); c.new_path(); rrect(c, vx - 90, 670, 120, 280, 6); fill(c, C("2a3a4a"))
    F.ch(AMIR_DELIV, vx + 200, YF, dict(face=-1, lean=-.25, expr="determined", la_to=(vx + 112, 860), ra_to=(vx + 112, 900)))


@S("c09_n3", "ladder")
def d31_ladder(F):
    """Milo climbs the last ladder through a hatch, wind blasting his tie"""
    c = F.set("vault", (1200, 500, 1.6))
    ladder(c, 1200, 200, 1080)
    y = lerp(900, 420, ramp(F.u, 0, F.D))
    F.ch(MILO_SUIT, 1200, y + 395, dict(face=0, expr="determined", la_to=(1155, y + 60), ra_to=(1245, y + 140), ll=(-.3, .9), rl=(.1, .3)))


@S("c09_hale4")
def d32_roof_hale(F):
    """the roof: Hale (25) waits beside the master gate, hands in pockets"""
    c = F.set("tower_roof", (1300, 740, 1.25), (1340, 740, 1.4))
    master_gate(c, 1500, 1060, 1., F.t, .2)
    F.ch(HALE, 1800, 1090, dict(face=-1, expr="smug", la=HIPS, ra=HIPS))
    F.ch(MILO_SUIT, 900, 1090, dict(face=1, expr="determined"))


@S("c09_hale4", "rich")
def d33_hale_offer(F):
    """close: Hale leans in, a gold glow in his palm — the offer"""
    c = F.set("tower_roof", cuq(1700, 2.3, 405, 1090))
    F.ch(HALE, 1700, 1090, dict(face=-1, expr="smug", ra_to=(1520, 880)))
    glow(F.c, 1515, 870, 70, GOLD, .7)


@S("c09_milo2")
def d34_milo_no(F):
    """close: Milo, calm, wind in his hair"""
    c = F.set("tower_roof", cuq(1000, 2.1, 405, 1090), cuq(1000, 2.4, 405, 1090))
    F.ch(MILO_SUIT, 1000, 1090, dict(face=1, expr="determined"))


@S("c09_milo2", "normal")
def d35_two_shot(F):
    """two-shot: Milo walks past Hale to the gate"""
    c = F.set("tower_roof", (1350, 740, 1.4))
    master_gate(c, 1500, 1060, 1., F.t, .3)
    F.ch(HALE, 1850, 1090, dict(face=-1, expr="angry"))
    go(F, MILO_SUIT, 900, 1320, 0, F.D * .8, y=1090)
