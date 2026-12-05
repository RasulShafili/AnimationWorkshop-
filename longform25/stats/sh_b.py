"""stats c03–c05: school full of panels (teacher, principal, Zia), Brock's secret (hungry), janitor Kai = Olympic champion."""
from slib import *
from fcast import TEACHER

LUNCH = Ch("LUNCH", 370, "f2f2f2", "d8d8d8", "3a3a48", "f4f4f4", "bun", "8a8a8a", kind="woman", extra={"cardigan": 1})
ZIAI = info("Zia", 13, 95, 24, 97, 12, "Wants to build a robot, but thinks everyone will laugh.")
BROCKI = info("Brock", 14, 60, 88, 82, 30, "Hasn't eaten since yesterday morning. No food at home.")
KAII = info("Kai", 89, 70, 52, 108, 40, "Won 2 Olympic gold medals in running. Nobody remembers his name.", speed=96)


# ---------------------------------------------------------------- props
def mop(c, hand, ang, s=1.):
    x, y = hand; ex, ey = x + math.sin(ang) * 260 * s, y + math.cos(ang) * 260 * s
    line(c, [(x - math.sin(ang) * 60, y - math.cos(ang) * 60), (ex, ey)], C("c8a060"), 8 * s)
    c.new_path(); rrect(c, ex - 50 * s, ey - 6, 100 * s, 22 * s, 8); fill(c, C("d8d4c8"))
    for k in range(7): line(c, [(ex - 45 * s + k * 15 * s, ey + 14), (ex - 48 * s + k * 15 * s, ey + 30 * s)], C("c8c4b8"), 5)


def bucket(c, x, yf):
    c.new_path(); c.move_to(x - 50, yf - 90); c.line_to(x + 50, yf - 90); c.line_to(x + 40, yf); c.line_to(x - 40, yf); c.close_path(); fill(c, C("e8c030"))
    c.new_path(); ell(c, x, yf - 90, 50, 10); fill(c, C("6a8ab0")); c.new_path(); c.arc(x, yf - 100, 46, math.pi, 0); c.set_source_rgb(.3, .3, .35); c.set_line_width(3); c.stroke()


def wet_floor(c, x, yf):
    c.new_path(); c.move_to(x - 40, yf); c.line_to(x, yf - 120); c.line_to(x + 40, yf); c.close_path(); fill(c, C("f2c63a"))
    font(c, 14); text(c, "WET", x - 16, yf - 40, (0, 0, 0)); text(c, "FLOOR", x - 24, yf - 22, (0, 0, 0))


def lunch_bag(c, hand, s=1., col="b88a5a"):
    x, y = hand; c.new_path(); rrect(c, x - 34 * s, y - 4, 68 * s, 80 * s, 6); fill(c, C(col))
    c.rectangle(x - 34 * s, y - 4, 68 * s, 16 * s); fill(c, mix(C(col), (0, 0, 0), .2))


def sandwich(c, x, y, s=1., bite=0.):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-40, 20); c.line_to(40, 20); c.line_to(0, -40); c.close_path(); fill(c, C("f0d8a0"))
    line(c, [(-30, 12), (30, 12)], C("6ac84a"), 6); line(c, [(-24, 4), (24, 4)], C("e84a4a"), 5)
    if bite: c.new_path(); c.arc(0, -36, 16, 0, 7); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    c.restore()


def guitar(c, hand, ang=-.5, s=1.):
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s)
    c.new_path(); ell(c, 0, 0, 60, 46); fill(c, C("c8302a")); c.new_path(); c.arc(-6, 0, 14, 0, 7); fill(c, C("2a1a14"))
    c.rectangle(40, -8, 150, 16); fill(c, C("6a4a2a")); c.rectangle(186, -14, 34, 28); fill(c, C("2a1a14")); c.restore()


def trophy(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-50, -120); c.line_to(50, -120); c.curve_to(50, -40, 20, -30, 12, -20); c.line_to(-12, -20); c.curve_to(-20, -30, -50, -40, -50, -120); fill(c, C("f2c63a"))
    for sd in (-1, 1): c.new_path(); c.arc(sd * 56, -95, 22, 0, 7); c.set_source_rgb(*C("d8a82a")); c.set_line_width(8); c.stroke()
    c.rectangle(-10, -20, 20, 30); fill(c, C("d8a82a")); c.new_path(); rrect(c, -40, 8, 80, 22, 4); fill(c, C("5a3a22"))
    glow(c, 0, -80, 140, "ffe08a", .25); c.restore()


def medal(c, x, y, s=1.):
    line(c, [(x - 14 * s, y - 60 * s), (x, y)], C("3a6ad8"), 6 * s); line(c, [(x + 14 * s, y - 60 * s), (x, y)], C("e84a4a"), 6 * s)
    c.new_path(); c.arc(x, y + 12 * s, 18 * s, 0, 7); fill(c, C("f2c63a")); c.new_path(); c.arc(x, y + 12 * s, 11 * s, 0, 7); fill(c, C("d8a82a"))


def hamster_cage(c, hand, s=1., t=0.):
    x, y = hand; c.new_path(); rrect(c, x - 70 * s, y, 140 * s, 90 * s, 8); fill(c, (1, 1, 1, .15))
    for k in range(9): line(c, [(x - 70 * s + k * 17.5 * s, y), (x - 70 * s + k * 17.5 * s, y + 90 * s)], C("c8ccd4"), 2)
    c.rectangle(x - 72 * s, y + 84 * s, 144 * s, 10 * s); fill(c, C("e84a8a"))
    hx = x + 30 * math.sin(t * 3) * s; c.new_path(); ell(c, hx, y + 72 * s, 20 * s, 13 * s); fill(c, C("e8a050")); c.new_path(); c.arc(hx + 14 * s, y + 66 * s, 3, 0, 7); fill(c, INK)


def notebook(c, x, y, s=1., t=0., drawn=1.):
    """open notebook with a robot sketch drawn in pencil + TOP SECRET stamp"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -330, -220, 660, 440, 14); fill(c, C("2a3a6a"))
    c.rectangle(-310, -200, 300, 400); fill(c, C("f8f6ee")); c.rectangle(10, -200, 300, 400); fill(c, C("f8f6ee"))
    for k in range(12): line(c, [(-300, -170 + k * 32), (-20, -170 + k * 32)], (.7, .8, .95), 2); line(c, [(20, -170 + k * 32), (300, -170 + k * 32)], (.7, .8, .95), 2)
    pc = (.25, .25, .3)
    segs = [[(110, -120), (210, -120), (210, -40), (110, -40), (110, -120)], [(140, -90), (150, -90)], [(170, -90), (180, -90)], [(160, -40), (160, -20)],
            [(90, -20), (230, -20), (230, 100), (90, 100), (90, -20)], [(90, 0), (40, 60)], [(230, 0), (280, 60)], [(120, 100), (110, 170)], [(200, 100), (210, 170)],
            [(140, 20), (180, 20), (180, 60), (140, 60), (140, 20)]]
    n = int(len(segs) * drawn)
    for sg in segs[:n]: line(c, sg, pc, 4)
    font(c, 26); text(c, "PROJECT: B0-T", -280, -150, pc); font(c, 20)
    for k, s_ in enumerate(("- arms: 2 servos", "- eyes: LED", "- brain: old phone", "- name?? ")): text(c, s_, -280, -100 + k * 40, pc)
    c.save(); c.translate(-150, 140); c.rotate(-.15); c.new_path(); rrect(c, -110, -30, 220, 60, 8); c.set_source_rgba(.9, .2, .2, .9); c.set_line_width(5); c.stroke()
    font(c, 30); text(c, "TOP SECRET", -95, 12, (.9, .2, .2)); c.restore()
    c.restore()


def empty_fridge(c, x, yf, s=1.):
    c.new_path(); rrect(c, x - 130 * s, yf - 520 * s, 260 * s, 520 * s, 16); fill(c, C("dfe2e6"))
    c.rectangle(x - 116 * s, yf - 500 * s, 232 * s, 480 * s); fill(c, C("fff8e0"))
    for k in range(3): c.rectangle(x - 116 * s, yf - 380 * s + k * 120 * s, 232 * s, 6); fill(c, (1, 1, 1, .8))
    glow(c, x, yf - 300 * s, 260 * s, "fff2c0", .45)
    c.new_path(); rrect(c, x + 116 * s, yf - 520 * s, 40 * s, 520 * s, 8); fill(c, C("c8ccd4"))      # open door edge
    c.new_path(); rrect(c, x - 30 * s, yf - 160 * s, 50 * s, 30 * s, 4); fill(c, C("f4f0e0"))        # one lonely item: a ketchup? keep: half a lemon
    c.new_path(); c.arc(x + 40 * s, yf - 145 * s, 16 * s, math.pi, 0); fill(c, C("f2d63a"))


def stomach_growl(c, x, y, t, a=1.):
    for k in range(3):
        ph = (t * 2 + k / 3) % 1; c.new_path(); c.arc(x, y, 30 + ph * 80, -.6, .6); c.set_source_rgba(1, 1, 1, .6 * (1 - ph) * a); c.set_line_width(4); c.stroke()
    font(c, 30); text(c, "grrr...", x + 70, y - 30, (1, 1, 1, .8 * a))


# ================================================================ c03 school
@S("c03_n1")
def c01_gate(F):
    c = F.set("school_gate", (1200, 760, 1.1), (1240, 770, 1.16))
    ppl = []
    for k in range(9):
        f = 1 if k % 3 else -1; x0 = 150 + k * 260; d = 150 * F.u + k * 31
        ppl.append((100 + k, x0 + f * 150 * F.u, 1110 + (k % 3) * 12, walk_pose(d, f, 340)))
    crowd_people(F, ppl, pop_fn=lambda i: clamp((F.u - .4 - (i - 100) * .1) / .25))
    c = F.screen(); stamp(c, "MONDAY · 8:02 AM", fade_in(F.u, .1), "ffd24a")


@S("c03_n1", "teachers")
def c02_hall(F):
    """Jay walks through the busy hallway, panels everywhere, his eyes glow"""
    c = F.set("hallway", (lerp(900, 1300, F.p), 790, 1.35))
    ppl = [(110 + k, 400 + k * 280, 1100 + (k % 2) * 25, idle(F, 110 + k, ["chat", "phone", "look", "chat"][k % 4])) for k in range(7)]
    crowd_people(F, ppl, hud_s=.8)
    rj, x = walker(F, JAY, 700, 1500, 1128, expr="happy", look=(1, -.5))
    eye_glow(F, rj, 1, f=1)


@S("c03_n1", "lunch")
def c03_lady(F):
    c = F.set("cafeteria", (1250, 820, 1.6))
    ang = .4 + .5 * math.sin(F.t * 4)
    r = F.ch(LUNCH, 1250, YF, dict(face=1, expr="happy", ra=(1.0 + .3 * math.sin(F.t * 4), 1.0), la=(.4, .9)))
    hp = r["hands"]["ra"]; line(c, [hp, (hp[0] + 60, hp[1] + 40)], C("c8ccd4"), 6); c.new_path(); c.arc(hp[0] + 70, hp[1] + 50, 18, 0, math.pi); fill(c, C("c8ccd4"))
    c.new_path(); rrect(c, 1330, YF - 150, 600, 150, 6); fill(c, C("c8ccd4")); c.rectangle(1330, YF - 160, 600, 16); fill(c, C("e8ecf0"))   # serving counter
    for k, col in enumerate(("e8803a", "6ac84a", "f2d24a", "c84a3a")): c.new_path(); rrect(c, 1360 + k * 140, YF - 190, 120, 34, 6); fill(c, C("9aa0a8")); c.new_path(); ell(c, 1420 + k * 140, YF - 190, 52, 10); fill(c, C(col))
    hud_on(F, r, info("Mrs. Lopez", 52, 85, 71, 99, 66), s=.85, rows=5, pop=clamp((F.u - .15) / .3))


@S("c03_n1", "feels")
def c04_biggame(F):
    c = F.set("hallway", (1200, 820, 1.3), (1200, 820, 1.42))
    ppl = [(120 + k, 300 + k * 300 + (150 if k > 2 else 0), 1090 + (k % 2) * 30, idle(F, 120 + k, "look")) for k in range(6)]
    crowd_people(F, ppl, hud_s=.8)
    rj = F.ch(JAY, 1200, 1125, dict(face=0, expr="happy", mouth="grin", la=(.8 + .1 * math.sin(F.t * 3), .5), ra=(.8, .5), bob=-abs(math.sin(F.t * 5)) * 8))
    eye_glow(F, rj, 1)
    c = F.screen(); big_word(c, W / 2, 200, "BIGGEST GAME EVER", "ffb43a", fade_in(F.u, .3), 100, scale=1 + .05 * pulse(F.u, .45, .3))


@S("c03_n2")
def c05_teacher(F):
    """math teacher writing on the board (arm moving), panel fills; flashback bubble: her rock band"""
    c = F.set("classroom", (1250, 800, 1.45))
    r = F.ch(TEACHER, 1000, YF, dict(face=1, expr="neutral", ra=(2.0 + .08 * math.sin(F.t * 3), .2), la=(.2, .3), look=(1, -.6)))
    hp = r["hands"]["ra"]; tip = (1230 + 60 * math.sin(F.t * 2), 520); line(c, [hp, tip], C("8a5a3a"), 6)
    font(c, 44); text(c, "x² + 2x = 15", 1160, 500, (.3, .3, .4))
    rows = 1 if F.t < tw_("c03_n2", "secret") else 6
    hud_on(F, r, info("Ms. Park", 55, 90, 33, 131, 48, "Used to play guitar in a rock band."), s=.85, rows=rows)
    if F.t > tw_("c03_n2", "guitar"):
        c = F.screen(); q = max(.02, fade_in(F.t, tw_("c03_n2", "guitar")))
        def cast(c_):
            m = draw_char(c_, TEACHER, 1180, 1100, 375, dict(face=0, expr="happy", mouth="open", ra=(1.0 + .3 * math.sin(F.t * 12), 1.4), la=(.9, 1.2), bob=-abs(math.sin(F.t * 8)) * 10), F.t)
            guitar(c_, (m["hands"]["la"][0] + 30, m["hands"]["la"][1] + 10), -.45, 1.1)
            for k in range(6): glow(c_, 900 + k * 120, 700, 140, ["ff4a8a", "4ad8ff", "ffd24a"][k % 3], .3)
        c.save(); c.translate(1480, 330); c.scale(q, q); c.translate(-1480, -330)
        c.new_path(); rrect(c, 1170, 130, 620, 400, 20); fill(c, (1, 1, 1)); mini_scene(c, 1180, 140, 600, 380, "stage", cast, (1180, 860, 1.6))
        font(c, 26); text(c, "1998 · THE SQUARE ROOTS", 1200, 180, (1, 1, 1)); c.restore()


@S("c03_n2", "principal")
def c06_principal(F):
    """the principal in the hallway; a kid walks past with a hamster cage — he jumps back"""
    c = F.set("hallway", (1200, 800, 1.45))
    jump = ramp(F.u, F.D * .5, F.D * .65)
    r = F.ch(PRINCIPAL, 1350 + 60 * jump, YF, dict(face=-1, expr="shock" if jump > .3 else "neutral", la=(.4 + 2.0 * jump, .4), ra=(.4 + 1.6 * jump, .6), bob=-30 * pulse(F.u, F.D * .58, .2), look=(-1, .3)))
    rows = 1 if F.t < tw_("c03_n2", "secret", 2) else 6
    hud_on(F, r, info("Mr. Grant", 63, 88, 40, 120, 35, "Afraid of hamsters."), s=.85, rows=rows)
    x = 700 + 450 * F.p; rk = F.ch(extra(130, 300), x, YF, walk_pose(450 * F.p, 1, 300, la_to=(x + 40, YF - 190), ra_to=(x + 60, YF - 185)), 300)
    hamster_cage(c, (x + 50, YF - 210), .8, F.t)


@S("c03_n3")
def c07_zia(F):
    """Zia at her desk with a tiny screwdriver and a circuit board; name card; panel rows"""
    c = F.set("classroom", (1150, 860, 1.65), (1170, 860, 1.72))
    ty = table_top_y(YF)
    table_between(F, 1150, 1450, YF)
    r = sit_side(F, ZIA, 1040, YF, 1, p=dict(expr="happy", la_to=(1200, ty - 20), ra_to=(1240 + 20 * math.sin(F.t * 9), ty - 30 + 8 * math.cos(F.t * 9)), look=(1, .6),
                                          hold={"ra": lambda c_, hp, a_: line(c_, [hp, (hp[0] + 40, hp[1] + 26)], C("e8c030"), 6)}))
    c.new_path(); rrect(c, 1250, ty - 14, 120, 14, 3); fill(c, C("3a8a4a"))
    for k in range(5): c.rectangle(1262 + k * 20, ty - 22, 10, 8); fill(c, C("2a2a30"))
    rows = 0
    for w, rr in (("intelligence", 4), ("luck", 5), ("secret", 6)):
        if F.t >= tw_("c03_n3", w): rows = rr
    hud_on(F, r, ZIAI if rows >= 6 else info("Zia", 13, 95, None, 97, 12 if rows >= 5 else None), s=.85, rows=max(rows, 2))
    c = F.screen(); name_card(c, 80, 70, "ZIA", "your best friend. inventor.", "3ae0d0", fade_in(F.u, .3))


@S("c03_n3", "robot")
def c08_sketch(F):
    """insert: her notebook — a robot sketch being drawn, TOP SECRET"""
    c = F.dark((.1, .09, .08)); c.rectangle(0, 0, W, H); fill(c, C("8a6a4a"))
    notebook(c, W / 2, H / 2 - 30, 1.35, F.t, drawn=ramp(F.u, 0, F.D * .8))
    tag(c, 1650, 120, "NOBODY KNOWS", "ffd24a", fade_in(F.u, .5), 38)


@S("c03_zia1")
def c09_bug(F):
    """Zia swats the air above her head with both hands (arms out to the sides), Jay staring up at her panel"""
    c = F.set("classroom", (1200, 830, 1.5))
    ty = table_top_y(YF); table_between(F, 1150, 1450, YF)
    sw = math.sin(F.t * 10)
    sit_side(F, ZIA, 1040, YF, 1, p=dict(expr="worried", la=(2.6 + .25 * sw, .6), ra=(2.5 - .25 * sw, .5), look=(0, -1)))
    F.ch(JAY, 1560, YF, dict(face=-1, expr="neutral", look=(-.6, -1), la=DOWN, ra=DOWN))
    hud(c, 1040, YF - 340 * .83 - 30, ZIAI, s=.8, t=F.t, rows=6)


@S("c03_jay3")
def c10_fair(F):
    c = F.set("classroom", (1300, 830, 1.5))
    table_between(F, 1150, 1450, YF)
    sit_side(F, ZIA, 1040, YF, 1, p=dict(expr="raised", la=DOWN, ra_to=(1200, table_top_y(YF) - 10), look=(1, -.2)))
    F.ch(JAY, 1560, YF, dict(face=-1, expr="happy", ra_to=(1460, table_top_y(YF) - 8), la=(1.2 + .15 * math.sin(F.t * 5), 1.2), lean=-.12))
    c.new_path(); rrect(c, 1640, 420, 300, 200, 8); fill(c, C("3a6ad8")); font(c, 34); text(c, "SCIENCE", 1690, 500, (1, 1, 1)); text(c, "FAIR", 1730, 550, C("ffd24a"))
    font(c, 20); text(c, "FRIDAY · GYM", 1720, 590, (1, 1, 1))


@S("c03_zia2")
def c11_how(F):
    c = F.set("classroom", cu(1040, YF, 2.1, 342), cu(1040, YF, 2.2, 342))
    table_between(F, 1150, 1450, YF)
    r = F.ch(ZIA, 1040, YF, dict(face=0, expr="shock", la_to=(1005, YF - 180), ra_to=(1075, YF - 182), tilt=.05 * math.sin(F.t * 4)))
    c.save(); c.translate(1040, YF - 175); c.rotate(.04 * math.sin(F.t * 3)); c.new_path(); rrect(c, -62, -42, 124, 84, 6); fill(c, C("2a3a6a")); font(c, 14); text(c, "TOP SECRET", -44, 6, C("ff5a5a")); c.restore()


# ================================================================ c04 Brock
@S("c04_n1")
def d01_brock(F):
    """Brock walks in through the classroom door; kids lean away; STR 88 panel"""
    c = F.set("classroom", (1250, 800, 1.35))
    rb, x = walker(F, BROCK, 1800, 1350, YF, t1=F.D * .7, expr="angry")
    for k, xx in enumerate((800, 1000)):
        r = sit_desk(F, extra(140 + k, 330), xx, YF, p=dict(lean=-.1 * ramp(F.u, .5, 1.2), expr="worried", look=(1, 0)))
    hud_on(F, rb, info("Brock", 14, 60, 88, None, None), s=.95, rows=3, pop=clamp((F.u - .5) / .3))
    c = F.screen(); name_card(c, 80, 70, "BROCK", "biggest kid in school.", "ff5a5a", fade_in(F.u, .4))


@S("c04_n1", "yours")
def d02_nine(F):
    """split: Brock's STR 88 vs Jay flexing a tiny arm, STR 9"""
    def left(c_):
        r = draw_char(c_, BROCK, 1200, 1110, 405, dict(face=0, expr="smug", ra=(1.6, 2.0 + .15 * math.sin(F.t * 4)), la=(1.6, 2.0 + .15 * math.sin(F.t * 4))), F.t)
        hud(c_, r["head"][0], r["top"] - 6, info("Brock", 14, 60, 88, None, None), s=1.1, t=F.t, rows=3)
    def right(c_):
        r = draw_char(c_, JAY, 1200, 1110, 350, dict(face=0, expr="worried", ra=(1.5, 2.1 + .2 * math.sin(F.t * 6)), la=DOWN), F.t)
        hud(c_, r["head"][0], r["top"] - 6, info("Jay", 1, 100, 9, None, None), s=1.1, t=F.t, rows=3)
    split(F, ("hallway", (1200, 800, 1.5), left), ("hallway", (1200, 800, 1.5), right))
    c = F.screen(); big_word(c, 760, 560, "88", "ff5a5a", 1, 120); big_word(c, 1720, 560, "9", "ffd24a", fade_in(F.u, .4), 120)


@S("c04_brock1")
def d03_demand(F):
    c = F.set("cafeteria", (1250, 820, 1.55))
    F.ch(JAY, 1100, YF, dict(face=1, expr="worried", ra_to=(1160, YF - 170), la=DOWN, look=(1, -.6), hold={"ra": lambda c_, hp, a_: lunch_bag(c_, hp)}))
    F.ch(BROCK, 1380, YF, dict(face=-1, expr="angry", la_to=(1250, YF - 190 + 6 * math.sin(F.t * 3)), ra=(.3, .3), lean=-.08))


@S("c04_n2")
def d04_panel(F):
    c = F.set("cafeteria", (1380, 760, 1.55), (1380, 750, 1.62))
    r = F.ch(BROCK, 1380, YF, dict(face=-1, expr="angry", la_to=(1250, YF - 190), ra=(.3, .3), lean=-.08))
    rows = 3
    for w, rr in (("health", 4), ("secret", 6)):
        if F.t >= tw_("c04_n2", w): rows = rr
    hud_on(F, r, BROCKI, s=.9, rows=rows if rows < 6 else 6)


@S("c04_n2", "there's")
def d05_fridge(F):
    """flashback: Brock's kitchen at night, the fridge is empty, his little sister looks in"""
    c = F.set("kitchen_night", (1350, 800, 1.45))
    empty_fridge(c, 1550, YF)
    F.ch(SISB, 1330, YF, dict(face=1, expr="sad", look=(1, -.3), la=DOWN, ra_to=(1420, YF - 130)), 240)
    F.ch(BROCK, 1220, YF, dict(face=1, expr="sad", la=DOWN, ra_to=(1318, YF - 172), look=(1, .2)))
    c = F.screen(); stamp(c, "BROCK'S HOME · LAST NIGHT", fade_in(F.u, .1), "8ad8ff")


@S("c04_n3")
def d06_belly(F):
    c = F.set("cafeteria", cu(1380, YF, 2.0, 405), cu(1380, YF, 2.1, 405))
    r = F.ch(BROCK, 1380, YF, dict(face=0, expr="sad", ra_to=(1395, YF - 405 * .47), la=(.2, .2)))
    stomach_growl(c, 1440, YF - 200, F.t, fade_in(F.u, .4))


@S("c04_n3", "give")
def d07_give(F):
    """Jay hands his lunch bag over — both their hands on the bag; Brock surprised"""
    c = F.set("cafeteria", (1250, 820, 1.6))
    q = ramp(F.u, 0, .7); bx = lerp(1170, 1250, q); by = YF - 175
    F.ch(JAY, 1100, YF, dict(face=1, expr="happy", ra_to=(bx - 10, by), la_to=(bx + 14, by + 4), look=(1, -.5)))
    F.ch(BROCK, 1380, YF, dict(face=-1, expr="shock", la_to=(bx + 20, by + 10) if q > .9 else (1300, YF - 120), ra=DOWN, look=(-1, .3)))
    lunch_bag(c, (bx, by))


@S("c04_n3", "zia's")
def d08_zias(F):
    """Zia walks up behind Jay — he takes her lunch from her hands and gives it too; Zia: 'hey!'"""
    c = F.set("cafeteria", (1150, 820, 1.45))
    q = ramp(F.u, .3, 1.1); bx = lerp(960, 1250, q)
    F.ch(ZIA, 860, YF, dict(face=1, expr="angry" if q > .2 else "happy", ra_to=(bx, YF - 170) if q < .3 else (940, YF - 200), la=(2.5, .6) if q > .3 else DOWN, mouth="open" if q > .3 else None))
    F.ch(JAY, 1100, YF, dict(face=1, expr="happy", la_to=(bx - 10, YF - 172), ra=DOWN, look=(1, -.4)))
    rb = F.ch(BROCK, 1380, YF, dict(face=-1, expr="shock", la_to=(1290, YF - 190), ra_to=(1300, YF - 150), hold={"ra": lambda c_, hp, a_: lunch_bag(c_, hp)}))
    lunch_bag(c, (bx, YF - 175), col="6a9ad8")
    if q > .3: bubble(c, 820, 640, "HEY!", 40)


@S("c04_brock2")
def d09_eat(F):
    c = F.set("cafeteria", (1300, 850, 1.65))
    ty = table_top_y(YF, 405); table_between(F, 1350, 1650, YF, 405)
    bite = (F.t * .8) % 1
    r = sit_side(F, BROCK, 1240, YF, 1, h=405, p=dict(expr="sad", ra_to=(1290 + 40 * (1 - abs(math.sin(bite * math.pi))), YF - 405 * .7 + 120 * (1 - abs(math.sin(bite * math.pi)))), la_to=(1360, ty), look=(1, .2)))
    hp = r["hands"]["ra"]; sandwich(c, hp[0] + 18, hp[1] - 10, .8)
    on_table(c, 1480, YF, "tray", 405); sandwich(c, 1450, ty - 26, .7); sandwich(c, 1520, ty - 26, .7)
    F.ch(JAY, 1800, YF, dict(face=-1, expr="happy", la=DOWN, ra=(.5, .6), look=(-1, 0)))


@S("c04_n5")
def d10_morning(F):
    """next morning at Brock's home: his little sister hugs him, his HP climbs 60 → 90"""
    c = F.set("living_room", (1250, 780, 1.4))
    r = F.ch(BROCK, 1300, YF, dict(face=-1, expr="happy", la_to=(1170, YF - 200), ra=(.3, .3)))
    F.ch(SISB, 1180, YF, dict(face=1, expr="happy", ra_to=(1270, YF - 170), la_to=(1300, YF - 160), bob=-abs(math.sin(F.t * 4)) * 6), 240)
    hp = 60 + 30 * ramp(F.u, .3, 1.6)
    hud_on(F, r, info("Brock", 14, hp, 88, 82, 30, "Told his little sister about the nice kid with the sandwiches."), s=.85, rows=2 if F.t < tw_("c04_n5", "secret") else 6)
    c = F.screen(); stamp(c, "NEXT MORNING", fade_in(F.u, .1), "ffd24a")


@S("c04_n4")
def d11_bodyguard(F):
    """hallway: Jay and Brock walk side by side; two bullies step aside against the lockers"""
    c = F.set("hallway", (lerp(1000, 1350, F.p), 800, 1.35))
    walker(F, BROCK, 700, 1450, 1126, expr="smug")
    walker(F, JAY, 820, 1570, 1112, expr="happy", look=(1, -.3))
    for k, xx in enumerate((1650, 1820)):
        F.ch(extra(150 + k, 360), xx, 1095, dict(face=-1, expr="shock", lean=.12 * ramp(F.u, .5, 1.2), la=DOWN, ra=DOWN, look=(-1, 0)))


# ================================================================ c05 janitor Kai
def kai_mop(F_, x, f=1, sw=0., expr="tired", look=None, h=372):
    """Kai mopping: both hands low on the handle (chest/waist), mop head on the floor in front"""
    p = dict(face=f, expr=expr, ra_to=(x + f * (70 + 40 * sw), YF - .45 * h), la_to=(x + f * (40 + 30 * sw), YF - .62 * h), lean=.06 * f)
    if look: p["look"] = look
    r = F_.ch(KAI, x, YF, p, h); hp = r["hands"]["ra"]
    ang = math.atan2((x + f * (150 + 60 * sw)) - hp[0], YF - 10 - hp[1])
    mop(F_.c, hp, ang, 1.); return r

@S("c05_n1")
def e01_mop(F):
    c = F.set("gym_empty", (1250, 840, 1.4), (1290, 840, 1.45))
    sw = math.sin(F.t * 3)
    r = kai_mop(F, 1300, 1, sw); bucket(c, 1560, YF); wet_floor(c, 1000, YF)
    for k in range(2):
        x = 600 + 600 * F.p + k * 140; F.ch(extra(160 + k, 340), x, YF + 8, walk_pose(600 * F.p, 1, 340, la_to=(x + 10, YF - 150), hold={"la": lambda c_, hp, a_: phone_hand(c_, hp, 1.1)}))
    c = F.screen(); stamp(c, "AFTER SCHOOL", fade_in(F.u, .1), "ffd24a")


@S("c05_n1", "panel")
def e02_gold(F):
    c = F.set("gym_empty", (1300, 760, 1.6))
    sw = math.sin(F.t * 3)
    r = kai_mop(F, 1300, 1, sw)
    glow(c, 1300, r["top"] - 150, 420, "ffd24a", .35 + .1 * math.sin(F.t * 4))
    hud_on(F, r, KAII, s=.9, rows=1, pop=clamp((F.u - .2) / .35))
    F.ch(JAY, 900, YF, dict(face=1, expr="shock", look=(1, -.8), la=DOWN, ra=DOWN))


@S("c05_n2")
def e03_rows(F):
    c = F.set("gym_empty", (1300, 730, 1.6), (1300, 720, 1.66))
    sw = math.sin(F.t * 2)
    r = kai_mop(F, 1300, 1, sw)
    glow(c, 1300, r["top"] - 150, 420, "ffd24a", .3)
    hud_on(F, r, KAII, s=.9, rows=6 if F.t >= tw_("c05_n2", "secret") else 2)


@S("c05_n2", "won")
def e04_podium(F):
    """old photo come alive: young Kai on the Olympic podium with two gold medals, flashes"""
    c = F.set("stadium", (1200, 760, 1.25))
    for k, (x, hgt, col) in enumerate(((1000, 140, "c8ccd4"), (1200, 220, "f2c63a"), (1400, 100, "c8804a"))):
        c.rectangle(x - 90, YF - hgt, 180, hgt); fill(c, C(col)); font(c, 60); text(c, str([2, 1, 3][k]), x - 18, YF - hgt + 80, (1, 1, 1))
    KY = Ch("KAIY", 370, "e84a3a", "c83a2a", "2a3a6a", "f4f4f4", "short", "1e1410", kind="man")
    r = F.ch(KY, 1200, YF - 220, dict(face=0, expr="happy", la=(2.7, .3), ra=(2.6 + .1 * math.sin(F.t * 4), .3)))
    medal(c, 1185, YF - 220 - 250, .9); medal(c, 1215, YF - 220 - 245, .9)
    for x in (1000, 1400): F.ch(extra(170 + x // 400, 350), x, YF - (140 if x == 1000 else 100), dict(face=0, expr="happy", la=(.3, .3), ra=(.3, .3)))
    for k in range(8):
        r_ = random.Random(k + int(F.t * 3)); glow(c, r_.uniform(200, 2200), r_.uniform(300, 700), 60, "ffffff", .6 * (r_.random() > .6))
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(.6, .45, .2, .18); c.fill()
    stamp(c, "OLYMPICS · 1984", fade_in(F.u, .1), "ffd24a")


@S("c05_n2", "lost")
def e05_alone(F):
    c = F.set("gym_empty", cu(1300, YF, 2.2, 372), cu(1300, YF, 2.35, 372))
    r = kai_mop(F, 1300, 1, .2 * math.sin(F.t), expr="sad", look=(1, .6))


@S("c05_jay4")
def e06_ask(F):
    c = F.set("gym_empty", (1250, 820, 1.55))
    r = kai_mop(F, 1400, -1, 0, expr="neutral", look=(-1, 0))
    rj, x = walker(F, JAY, 950, 1130, YF, t1=F.D * .4, expr="happy")
    if F.u > F.D * .4: F.ch(JAY, 1130, YF, dict(face=1, expr="happy", ra=(1.2 + .2 * math.sin(F.t * 5), 1.0), la=DOWN, look=(1, -.3)))
    crowd_row(F, [520, 650, 780], YF, seed=12, faces=[1, 1, 1], expr="worried")
    c = F.screen(); tag(c, 380, 160, "RUNNING TEAM · 0 WINS", "ff5a5a", fade_in(F.u, .3), 36)


@S("c05_kai1")
def e07_laugh(F):
    c = F.set("gym_empty", cu(1400, YF, 2.1, 372), cu(1400, YF, 2.2, 372))
    r = kai_mop(F, 1400, -1, .1 * math.sin(F.t * 7), expr="happy", look=(-1, 0))


@S("c05_n3")
def e08_race(F):
    """two months later: city final, our runner (orange) wins by a step, breaks the tape; Kai yells from the side"""
    c = F.set("field", (lerp(900, 1500, F.p), 800, 1.35))
    xs = [520 + 1150 * F.p - k * (50 + 130 * F.p) for k in range(4)]
    cols = [extra(180 + k, 345) for k in range(4)]
    cols[0] = Ch("RUN", 345, "f08a2c", "c86a1a", "2c3550", "f2f2f2", "short", "1e1410", kind="boy")
    for k, x in enumerate(xs):
        F.ch(cols[3 - k], xs[3 - k], YF - (3 - k) * 22, walk_pose(xs[3 - k] - 400, 1, 345, run=True, expr="determined"))
    tx = 1560
    for py in (YF - 90, YF + 40): line(c, [(tx, py), (tx, py - 190)], C("e8e4da"), 8)
    if xs[0] + 40 < tx: line(c, [(tx, YF - 260), (tx, YF - 150)], C("ff5a5a"), 4)
    else:
        for sd in (-1, 1): line(c, [(tx, YF - 260 + sd * 0), (tx - 60 - 40 * sd, YF - 200 + 50 * sd)], C("ff5a5a"), 4)
    rk = F.ch(KAI, 1720, YF, dict(face=-1, expr="happy", mouth="open", la=(2.6 + .2 * math.sin(F.t * 10), .4), ra=(2.5, .4)))
    c = F.screen(); stamp(c, "2 MONTHS LATER · CITY FINAL", fade_in(F.u, .1), "ffd24a")


@S("c05_n3", "kai")
def e09_trophy(F):
    c = F.set("field", (1250, 800, 1.5))
    c.new_path(); rrect(c, 1170, YF - 240, 160, 240, 6); fill(c, C("e8e4da"))
    trophy(c, 1250, YF - 270, 1.2)
    r = F.ch(KAI, 1450, YF, dict(face=-1, expr="sad", mouth="smile", la_to=(1340, YF - 240), ra=(.3, .3), look=(-1, -.3)))
    tears(c, r["head"], r["R"], F.t)
    crowd_row(F, [800, 930, 1060, 1640, 1770], YF, seed=19, faces=[1, 1, 1, -1, -1], expr="happy", cheer=1)
    big_word(F.screen(), W / 2, 170, "CITY CHAMPIONS", "ffd24a", fade_in(F.u, .2), 100)
