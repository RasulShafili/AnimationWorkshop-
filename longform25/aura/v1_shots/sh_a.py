"""Chapters c01–c04: cold open, first morning, walk to school, school."""
from shlib import *


# ============================================================ c01 cold open
@shot(None, 0, 0.)
def c01_logo(F):
    c = F.dark((.02, .02, .05)); a = fade_in(F.u, .2, .8)
    c.restore(); c.save()
    glow(c, W / 2, H / 2 - 40, 260 + 20 * math.sin(F.t * 3), "8a6aff", .35 * a)
    big_word(c, W / 2, H / 2 - 40, "∞", "b8a8ff", a, size=200, rot=0)


@S("c01_n1", "woke")
def c01_bed(F):
    c = F.set("bedroom", (820, 930, 1.55), (840, 925, 1.68))
    lying_head_right(F, MAX, 930, 985, dict(expr="neutral" if F.u > .4 else "tired", look=(-.3, -.6)))
    quilt(c, 470, 885, 955, 1060, "3a5aa8")


@S("c01_n1", "every")
def c01_rise(F):
    c = F.set("bedroom", med(1500, 1130, 1.35), med(1500, 1130, 1.6))
    q = ramp(F.u, 0, .6)
    F.ch(MAX, 1500, 1130, dict(face=0, expr="smug", mouth="smile", la=(.12 + 2.3 * q, .2), ra=(.12 + 2.3 * q, .2)))
    c = F.screen(); big_word(c, W / 2, 230, "THE COOLEST", "c6ff4a", fade_in(F.u, lt(F, "c01_n1", "coolest") - .1, .2))


@S("c01_n2")
def c01_yawn(F):
    c = F.set("bedroom", cu(1500, 1130, 2.4), cu(1500, 1130, 2.55))
    y = ramp(F.u, .1, .5) * (1 - ramp(F.u, 1.0, 1.3))
    F.ch(MAX, 1500, 1130, dict(face=0, expr="happy" if y > .5 else "neutral", mouth="o" if y > .3 else None, la=(.12 + 2.6 * y, .4), ra=(.12 + 2.6 * y, .4)))


@S("c01_n2", "somewhere")
def c01_gasp(F):
    c = F.set("gym", (1200, 640, 1.4), (1200, 640, 1.5))
    c = F.screen(); tag(c, W / 2, 140, "GASP", "ff5a5a", fade_in(F.u, .15))


@S("c01_n2", "you", 2)
def c01_scratch(F):
    c = F.set("bedroom", med(1500, 1130, 1.5), med(1500, 1130, 1.6))
    sc = math.sin(F.u * 14) * .15 if F.u > .2 else 0
    wind = ramp(F.u, tw_("c01_n2", "wind") - (F.t - F.u) - .2, tw_("c01_n2", "wind") - (F.t - F.u) + .4)
    F.ch(MAX, 1500, 1130, dict(face=0, expr="raised", ra=(2.5 + sc, 1.9), la=DOWN, tilt=.05 * wind * math.sin(F.t * 9)))
    r = random.Random(3)
    for k in range(9):                                     # papers and wind streaks blow through the room
        ph = (F.u * .7 + k / 9) % 1; x = 600 + ph * 1900; y = 600 + r.uniform(0, 500) + math.sin(F.t * 4 + k) * 30
        c.save(); c.translate(x, y); c.rotate(F.t * 3 + k); c.rectangle(-26, -34, 52, 68); fill(c, (1, 1, 1, .9 * wind)); c.restore()
        line(c, [(x - 300, y + 40), (x - 60, y + 40)], (1, 1, 1, .35 * wind), 4)


@S("c01_n2", "indoors")
def c01_window(F):
    c = F.set("bedroom", (1560, 430, 2.1), (1560, 430, 2.2))
    c = F.screen(); tag(c, W / 2, 900 - 0, "WINDOWS CLOSED ✓", "c6ff4a", fade_in(F.u, tw_("c01_n2", "window") - (F.t - F.u)))
    F.capy = 1030


@S("c01_n3")
def c01_number(F):
    c = F.set("bedroom", (1500, 860, 1.2), (1500, 860, 1.35))
    hd = F.ch(MAX, 1500, 1130, dict(face=0, expr="neutral", look=(0, -1)))
    a = fade_in(F.u, .2); hx, hy = hd["head"]
    c.save(); c.set_dash([10, 8]); line(c, [(hx, hy - hd["R"] - 10), (hx, hy - hd["R"] - 60)], (.8, .75, 1, .8 * a), 3); c.restore()
    tag(c, hx, hy - hd["R"] - 90, "AURA: ∞" if F.t > tw_("c01_n3", "aura") else "AURA: ???", "c6ff4a", a, size=40)


@S("c01_n3", "infinity", off=.9)
def c01_title(F):
    c = F.set("bedroom", med(1500, 1130, 1.7), med(1500, 1130, 1.8))
    F.ch(MAX, 1500, 1130, dict(face=0, expr="smug", mouth="smile"))
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .55 * fade_in(F.u, 0, .4)); c.fill()
    a = fade_in(F.u, .15, .3)
    big_word(c, W / 2, 440, "WHAT IF YOU HAD", "ffffff", a, size=86, rot=0); big_word(c, W / 2, 580, "UNLIMITED AURA?", "c6ff4a", a, size=120, rot=-.02, scale=.9 + .1 * a)
    F.nocap = True


# ============================================================ c02 first morning
@S("c02_n1")
def c02_alarm(F):
    c = F.set("bedroom", (1160, 965, 3.2), (1160, 965, 3.4))
    sh = math.sin(F.t * 60) * 4
    c.new_path(); rrect(c, 1110 + sh, 952, 100, 48, 12); fill(c, C("2a2a30")); font(c, 34); text(c, "7:00", 1124 + sh, 988, C("ff5a4a"))
    for k in (1, 2):
        c.new_path(); c.arc(1160 + sh, 965, 60 + k * 18, -2.4, -.7); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(4); c.stroke()
    c = F.screen(); panel(c, 1390, 50, [("TIME", "7:00 AM", "ffd24a")], w=420)


@S("c02_n1", "you")
def c02_slap(F):
    c = F.set("bedroom", (1020, 955, 2.2), (1020, 955, 2.3))
    lying_head_right(F, MAX, 930, 985, dict(expr="tired", look=(-.4, -.3)))
    quilt(c, 470, 885, 955, 1060, "3a5aa8")
    q = ramp(F.u, .3, .7); hx = lerp(1000, 1160, q); hy = lerp(995, 946, q)
    line(c, [(960, 990), (lerp(1050, 1085, q), lerp(1000, 930, q)), (hx, hy)], C("2c55a8"), 18); c.new_path(); c.arc(hx, hy, 9, 0, 7); fill(c, INK)
    c.new_path(); rrect(c, 1110, 952, 100, 48, 12); fill(c, C("2a2a30")); font(c, 30)
    if q < 1: text(c, "7:00", 1124, 988, C("ff5a4a"))


@S("c02_n1", "and")
def c02_poster(F):
    c = F.set("bedroom", med(1500, 1130, 1.45), med(1500, 1130, 1.55))
    F.ch(MAX, 1500, 1130, dict(face=0, expr="smug", la=POCKET, ra=(2.4, -.6), tilt=-.05))
    c = F.screen(); a = fade_in(F.u, .2, .3); c.set_source_rgba(0, 0, 0, .5 * a); c.rectangle(0, 0, W, H); c.set_operator(cairo.OPERATOR_OVER); c.fill()
    c.set_line_width(14); c.rectangle(W / 2 - 440, 30, 880, 1020); c.set_source_rgba(.95, .85, .5, a); c.stroke()
    big_word(c, W / 2, 140, "THE ALARM", "ffd24a", a, size=110, rot=0); font(c, 30); text(c, "★★★★★   IN CINEMAS NEVER", W / 2 - 230, 960, (1, 1, 1, a))
    F.capy = 1050


@S("c02_n2")
def c02_hoodie(F):
    c = F.set("bedroom", med(1300, 1130, 1.5), med(1300, 1130, 1.6))
    q = ramp(F.u, .1, .7)
    F.ch(MAX, 1300, 1130, dict(face=0, expr="neutral", la=(2.7 * (1 - q) + .12, .3), ra=(2.7 * (1 - q) + .12, .3)))
    for k in range(8):
        a = (1 - q) * (k % 2 + .5); c.new_path(); c.arc(1300 + math.cos(k) * 160, 870 + math.sin(k * 2) * 160, 5, 0, 7); fill(c, (1, 1, 1, min(1, a)))
    c = F.screen(); tag(c, 1400, 260, "PERFECT FIT ✓", "c6ff4a", fade_in(F.u, .7))


@S("c02_n2", "made")
def c02_designer(F):
    c = F.set("bathroom", (1200, 760, 1.3))
    c = F.screen(); c.set_source_rgba(.95, .8, .9, .25); c.paint()
    c.save(); c.translate(-200, 0); cam = F.cam; cam.apply(c)
    des = Ch("DES", 360, "2a2a30", "1a1a20", "1e1e22", "c8302a", "bun", "e8c040", rim="f2a15e", extra={"glasses": 1})
    c.new_path(); rrect(c, 1250, 900, 360, 40, 8); fill(c, C("e8e4dc"))                                        # sewing table + machine
    c.rectangle(1270, 940, 16, 180); fill(c, C("8a8a90")); c.rectangle(1574, 940, 16, 180); fill(c, C("8a8a90"))
    c.new_path(); rrect(c, 1330, 790, 180, 110, 20); fill(c, C("d8d8e0")); c.rectangle(1460, 820, 30, 80); fill(c, C("b8b8c0"))
    hd = F.ch(des, 1180, 1120, dict(face=1, expr="sad", mouth="frown", la=(1.3, .1 + .2 * math.sin(F.t * 9)), ra=(1.4, .1)))
    tears(c, hd["head"], hd["R"], F.t)
    c.restore(); c.save()
    tag(c, W / 2 + 300, 220, "TEARS: 2 LITRES", "6ac0ff", fade_in(F.u, .5))


@S("c02_n3")
def c02_teeth(F):
    c = F.set("bathroom", med(1200, 1130, 1.6), med(1200, 1130, 1.7))
    br = 12 * math.sin(F.t * 20)
    F.ch(MAX, 1200, 1130, dict(face=0, expr="smug", ra_to=(1218 + br, 836), la=DOWN,
                               hold={"ra": lambda c_, hp, a_: line(c_, [(hp[0], hp[1]), (hp[0] - 34, hp[1] - 6)], C("6ac0e8"), 9)}))


@S("c02_n3", "a")
def c02_bird(F):
    c = F.set("bathroom", (1850, 470, 2.6), (1850, 470, 2.75))
    land = ramp(F.u, 0, .7); bird(c, lerp(2200, 1880, land), lerp(330, 498, land) - math.sin(land * math.pi) * 60, 1.3, -1, F.t, hop=0 if land < 1 else 0)
    c = F.screen(); tag(c, W / 2 - 300, 260, "AUDIENCE: 1", "c6ff4a", fade_in(F.u, 1.0))


@S("c02_mom1")
def c02_mom(F):
    c = F.set("kitchen", (1150, 760, 1.15), (1150, 760, 1.22))
    x, d = walk_x(F, 1700, 1350); F.ch(MAX, x, 1130, walk_pose(d * 3.2, -1, HT, expr="neutral"))   # slow-motion walk: long legs swing, short distance
    F.ch(MOM, 700, 1110, dict(face=1, expr="shock", la=(.4, 1.3), ra=(1.1, 1.5), hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 10, hp[1] - 40, 34, 40, 6), fill(c_, C("f4f4f4")))}))
    c = F.screen(); tag(c, 560, 300, "SLOW MOTION ✓", "c6ff4a", fade_in(F.u, .3))
    name_card(c, 80, 60, "MOM", "has seen everything. not this.", a=fade_in(F.u, .1) * (1 - ramp(F.u, 2.6, 3.0)))


@S("c02_n0")
def c02_sis(F):
    c = F.set("kitchen", (1560, 900, 1.9), (1560, 900, 2.0))
    table_side(c, 1580, 1920, 1120, .42 * 255 + 30, "a8805a")
    chair_side(c, 1480, 1120, 1, .2 * 255 * 1.1, "e0a040")
    lk = ramp(F.u, .2, .5)
    hd = F.ch(SIS, 1480, 1120, dict(face=1, sit=1, expr="shock" if lk > .5 else "neutral", look=(.6, -.6 * lk), la=(.9, .9), ra=(1.2, .7 if F.t < tw_("c02_n0", "drops") else .1)))
    c.new_path(); ell(c, 1700, 1003, 50, 14); fill(c, C("e8e0d0"))                                    # cereal bowl
    td = tw_("c02_n0", "drops") - (F.t - F.u); q = ramp(F.u, td, td + 1.6)
    spoon(c, lerp(1640, 1660, q), lerp(1000, 1100, q), q * 2.6, 1., face=F.t > tw_("c02_n0", "shy") - .3)
    c = F.screen(); tag(c, 1500, 220, "SOUND: 0 dB", "c6ff4a", fade_in(F.u, td + 1.4))
    name_card(c, 80, 60, "LITTLE SISTER", "age 7", a=fade_in(F.u, .1) * (1 - ramp(F.u, 2.6, 3.0)))


@S("c02_n4")
def c02_drop(F):
    c = F.set("kitchen", med(1250, 1130, 1.7), med(1250, 1130, 1.8))
    tc = tw_("c02_n4", "catch") - (F.t - F.u)
    catch = ramp(F.u, tc, tc + .35)
    F.ch(MAX, 1250, 1130, dict(face=0, expr="neutral" if catch < 1 else "smug", ra=(.5 - .2 * catch, .3 - .5 * catch) if F.u > tc else (1.2, 1.4), la=DOWN))
    fall = ramp(F.u, .1, tc + .2)
    if catch < 1: spoon(c, 1350, lerp(880, 1060, fall), fall * 3, 1.)
    else: spoon(c, 1330, 1000, .4, 1.)
    c = F.screen()
    p1 = tw_("c02_n4", "plus") - (F.t - F.u); p2 = tw_("c02_n4", "plus", 2) - (F.t - F.u)
    tag(c, 500, 300, "+1,000 AURA", "c6ff4a", fade_in(F.u, p1)); tag(c, 1420, 300, "+10,000 AURA", "c6ff4a", fade_in(F.u, p2), size=40)


@S("c02_n4", "you", 3)
def c02_try(F):
    c = F.set("kitchen", (1150, 760, 1.15), (1150, 760, 1.2))
    F.ch(MOM, 700, 1110, dict(face=1, expr="shock", la=(.3, .2), ra=(.3, .2)))
    F.ch(SIS, 1750, 1120, dict(face=-1, expr="shock", la=(2.6, .3), ra=(2.6, .3)))
    F.ch(MAX, 1250, 1130, dict(face=0, expr="bored", ra=(.5, -.2), la=POCKET, hold={"ra": lambda c_, hp, a_: spoon(c_, hp[0], hp[1] - 40, .3)}))
    c = F.screen(); tag(c, W / 2, 200, "EFFORT: 0%", "ffd24a", fade_in(F.u, .4))


# ============================================================ c03 walk to school
@S("c03_n1")
def c03_walk(F):
    x, d = walk_x(F, 500, 1500); c = F.set("street", (x + 150, 760, 1.15))
    F.ch(MAX, x, 1060, walk_pose(d, 1, HT, expr="neutral"))


@S("c03_n1", "a")
def c03_dogcat(F):
    c = F.set("street", (1500, 830, 1.5), (1500, 830, 1.55))
    stop = tw_("c03_n1", "stops") - (F.t - F.u); q = ramp(F.u, stop - .5, stop)
    cx = lerp(1250, 1640, q); dx = lerp(1000, 1380, q)
    cat(c, cx, 1060, 1.2, 1, look=1 if q >= 1 else 0, t=F.t, run=1 - q)
    dog(c, dx, 1060, 1.1, 1, look=1 if q >= 1 else 0, t=F.t, run=1 - q, tail=1 if q >= 1 else .3)
    if q >= 1: c = F.screen(); tag(c, W / 2, 200, "CHASE PAUSED", "ffd24a", fade_in(F.u, stop + .2))


@S("c03_n1", "they")
def c03_friends(F):
    c = F.set("street", (1450, 860, 1.8), (1450, 860, 1.85))
    fr = F.t > tw_("c03_n1", "become")
    if not fr:
        cat(c, 1560, 1060, 1.2, -1, t=F.t); dog(c, 1330, 1060, 1.1, 1, t=F.t, tail=1)
    else:
        dog(c, 1400, 1060, 1.1, 1, t=F.t, tail=1.4); cat(c, 1400, 965, 1.0, 1, t=F.t, sit=1)
        hearts(c, 1430, 860, F.t, 4, 1.4)


@S("c03_n2")
def c03_car(F):
    c = F.set("street", (1300, 900, 1.25))
    q = ramp(F.u, 0, 2.2); cx = lerp(300, 1350, 1 - (1 - q) ** 2)
    F.ch(MAX, 1650, 1060, walk_pose(F.u * 90, -1, HT, expr="neutral"))
    car(c, cx, 1250, 1.0, 1, "c84a3a", F.t, v=300 * (1 - q), driver=1, look=1)
    c = F.screen(); tag(c, 600, 230, "SPEED: 3 KM/H", "ffd24a", fade_in(F.u, 1.2))


@S("c03_n2", "a")
def c03_bike(F):
    c = F.set("street", (1250, 900, 1.25), (1250, 900, 1.3))
    tf = tw_("c03_n2", "falls") - (F.t - F.u) - .6
    q = ramp(F.u, 0, tf); fall = ramp(F.u, tf, tf + 1.0)
    rider = extra(33, 360)
    bx = lerp(400, 1180, q) + 150 * fall
    bush(c, 1500, 1090, 1.5)
    bike(c, bx, 1090, 1., 1, rider, F.t, tilt=1.25 * fall, pedal=F.u * 6 * (1 - fall))
    F.ch(MAX, 1900, 1060, dict(face=-1, expr="neutral"))
    c = F.screen(); tag(c, W / 2, 200, "BIKE SKILLS: FORGOTTEN", "ff5a5a", fade_in(F.u, tf + .3))


@S("c03_n3")
def c03_gate(F):
    c = F.set("school_gate", (1300, 740, 1.2), (1300, 740, 1.28))
    F.ch(JAY, 1500, 1110, dict(face=-1, expr="neutral", la=(.4, -.9), ra=(.3, .1)))
    c = F.screen(); name_card(c, 80, 60, "JAY", "best friend since forever", a=fade_in(F.u, .2) * (1 - ramp(F.u, 3, 3.4)))


@S("c03_n3", "he")
def c03_backpack(F):
    c = F.set("school_gate", cu(1500, 1110, 2.2), cu(1500, 1110, 2.35))
    q = ramp(F.u, .5, 1.1)
    hd = F.ch(JAY, 1500, 1110, dict(face=0, expr="shock", la=(.25, .1), ra=(.25 + .4 * q, .1)))
    c.save(); c.translate(1585, lerp(900, 1095, q)); c.rotate(q * .6); c.new_path(); rrect(c, -40, -60, 80, 100, 18); fill(c, C("3a8a5a")); c.rectangle(-28, -10, 56, 30); fill(c, C("2a6a44")); c.restore()


@S("c03_jay1")
def c03_bro(F):
    c = F.set("school_gate", (1350, 780, 1.45))
    F.ch(JAY, 1550, 1110, dict(face=-1, expr="shock", la=(1.0, 1.0), ra=(.3, .1)))
    F.ch(MAX, 1150, 1120, dict(face=1, expr="neutral"))
    notes(c, 1150, 760, F.t, 4, (1, 1, 1), 120)


@S("c03_max1")
def c03_what(F):
    c = F.set("school_gate", cu(1150, 1120, 2.4))
    F.ch(MAX, 1150, 1120, dict(face=1, expr="raised"))
    notes(c, 1150, 750, F.t, 3, (1, 1, 1), 100)


@S("c03_n4")
def c03_violin(F):
    c = F.set("school_gate", (1350, 780, 1.3), (1350, 780, 1.35))
    F.ch(MAX, 1150, 1120, dict(face=1, expr="neutral", look=(-.8, -.5)))
    F.ch(JAY, 1550, 1110, dict(face=-1, expr="raised", look=(.9, -.6), la=(.6, 1.2)))
    notes(c, 1350, 800, F.t, 7, (1, 1, 1), 300, seed=3)
    c = F.screen(); callout(c, (W / 2 + 180, 330), [(W / 2 + 350, 160, "VIOLIN?")], fade_in(F.u, .8))


@S("c03_n4", "nobody")
def c03_nobody(F):
    c = F.set("school_gate", (1200, 760, 1.0), (1200, 760, 1.04))
    for k, x in enumerate((420, 640, 1750, 1980)):
        F.ch(extra(k + 40), x, 1100 + (k % 2) * 12, dict(face=1 if x < 1200 else -1, expr="raised", look=(.4 if k % 2 else -.4, -.8), la=(.3, .2)))
    F.ch(MAX, 1150, 1120, dict(face=0, expr="neutral", look=(0, -.6)))
    F.ch(JAY, 1400, 1110, dict(face=-1, expr="raised", look=(.6, -.9)))
    notes(c, 1200, 820, F.t, 8, (1, 1, 1), 600, seed=5)


# ============================================================ c04 school
@S("c04_n1")
def c04_river(F):
    x, d = walk_x(F, 700, 1650); c = F.set("hallway", (x + 100, 760, 1.1))
    for k, (sx, f) in enumerate(((1000, -1), (1300, 1), (1650, -1), (1900, 1))):
        aside = ramp(x, sx - 420, sx - 200)                 # students walk back to the lockers (real steps) before he reaches them
        dx = (110 if k % 2 else -110) * aside; dy = -70 * aside
        if 0 < aside < 1: p = walk_pose(math.hypot(dx, dy * 2), 1 if dx > 0 else -1, 340 - 12 * aside, expr="shock")
        else: p = dict(face=-1 if (sx + dx) > x else 1, expr="shock" if aside >= 1 else "neutral", look=(-.8 if (sx + dx) > x else .8, 0))
        F.ch(extra(k + 1), sx + dx, 1110 + dy, p, h=340 - 12 * aside)
    F.ch(MAX, x, 1130, walk_pose(d, 1, HT, expr="neutral"))


@S("c04_n1", "two")
def c04_locker(F):
    c = F.set("hallway", (1350, 760, 1.4))
    hit = tw_("c04_n1", "locker") - (F.t - F.u); q = ramp(F.u, hit - .6, hit)
    for k, x0 in enumerate((1150, 1300)):
        x = lerp(x0, x0 - 140, q); bounce = ramp(F.u, hit, hit + .3)
        hd = F.ch(extra(k + 12), x + 30 * bounce, 1110, dict(face=-1, expr="shock" if bounce > 0 else "happy", look=(1, 0), tilt=.2 * bounce))
        if bounce > 0: stars_dizzy(c, hd["head"], hd["R"], F.t)
    F.ch(MAX, 1750, 1130, dict(face=-1, expr="neutral"))
    c = F.screen(); tag(c, 700, 240, "ON PURPOSE ✓", "c6ff4a", fade_in(F.u, hit + .3))


@S("c04_n2")
def c04_class(F):
    c = F.set("classroom", (1200, 760, 1.05), (1200, 760, 1.1))
    font(c, 70); text(c, "3x + 7 = 4x − ?", 760, 380, C("2a4ab0"))
    teacher = Ch("TEACHER", 390, "6a8a5a", "4a6a3a", "3a3a48", "4a3a2a", "short", "8a8a90", extra={"glasses": 1})
    F.ch(teacher, 1650, 1110, dict(face=-1, expr="raised", la=(1.4, .2), ra=DOWN))
    for k, x in enumerate((500, 820, 1460)):
        F.ch(extra(k + 20), x, 1150, dict(face=0, sit=1, expr="neutral", look=(.4, -.3)))
        desk_front(c, x, 1150)
    F.ch(MAX, 1140, 1150, dict(face=0, sit=1, expr="neutral", look=(.5, -.3)))
    desk_front(c, 1140, 1150)


@S("c04_n2", "you", 2)
def c04_idk(F):
    c = F.set("classroom", cu(1140, 1150, 2.2))
    stand = ramp(F.u, 0, .4)
    F.ch(MAX, 1140, 1150, dict(face=0, sit=stand < .5, expr="neutral", mouth=None, la=(.2, .2), ra=(.5 + .6 * stand, 1.0 * stand)))
    desk_front(c, 1140, 1150)


@S("c04_n2", "the", 2)
def c04_nod(F):
    c = F.set("classroom", (1200, 840, 1.2), (1200, 840, 1.26))
    for k, x in enumerate((420, 700, 980, 1420, 1700, 1980)):
        F.ch(extra(k + 20), x, 1150, dict(face=0, sit=1, expr="smug", look=(.4 if x < 1200 else -.4, 0), tilt=.12 * math.sin(F.t * 2.6 + k * .2)))
        desk_front(c, x, 1150)
    F.ch(MAX, 1200, 1160, dict(face=0, expr="neutral"))
    c = F.screen(); tag(c, W / 2, 230, "DEEP ✓", "c6ff4a", fade_in(F.u, .6))


@S("c04_n3")
def c04_board(F):
    c = F.set("classroom", (1180, 440, 1.9))
    td = tw_("c04_n3", "i") - (F.t - F.u); full = "I don't know."; n = int(len(full) * ramp(F.u, td, td + .8))
    font(c, 76); text(c, full[:n], 860, 470, C("2a4ab0"))
    u1 = ramp(F.u, tw_("c04_n3", "underlined") - (F.t - F.u), tw_("c04_n3", "underlined") - (F.t - F.u) + .4)
    u2 = ramp(F.u, tw_("c04_n3", "twice") - (F.t - F.u), tw_("c04_n3", "twice") - (F.t - F.u) + .4)
    if u1 > 0: line(c, [(850, 500), (850 + 520 * u1, 504)], C("d83a3a"), 7)
    if u2 > 0: line(c, [(850, 525), (850 + 520 * u2, 520)], C("d83a3a"), 7)


@S("c04_n4")
def c04_lunch(F):
    c = F.set("cafeteria", (1250, 760, 1.35), (1250, 760, 1.42))
    lady = Ch("LUNCH", 380, "f4f4f4", "d8d8d8", "3a3a48", "f4f4f4", "bun", "8a5a3a", extra={"cardigan": 0})
    F.ch(lady, 1000, 1050, dict(face=1, expr="happy", la=(.3, .2), ra=(1.3, .2)))
    c.rectangle(0, 900, 2400, 40); fill(c, C("b8b0a0")); c.rectangle(0, 940, 2400, 200); fill(c, C("c8c4bc"))   # counter in front of her
    n = 1 + (F.t > tw_("c04_n4", "second")) + (F.t > tw_("c04_n4", "third"))
    hd = F.ch(MAX, 1450, 1150, dict(face=-1, expr="neutral", la=(1.25, -.2), ra=(1.25, -.2)))
    c.new_path(); rrect(c, 1280, 980, 220, 22, 6); fill(c, C("d8dce0"))
    for k in range(n): c.new_path(); rrect(c, 1300 + k * 62, 935, 54, 44, 10); fill(c, C(["f0d0e0", "e8a8c0", "d878a0"][k])); c.new_path(); c.arc(1327 + k * 62, 932, 8, 0, 7); fill(c, C("d83a3a"))
    c = F.screen()
    if F.t > tw_("c04_n4", "recipe"): tag(c, 760, 280, "RECIPE ✓", "c6ff4a", fade_in(F.t, tw_("c04_n4", "recipe")))
    if F.t > tw_("c04_n4", "keys"): tag(c, 1150, 220, "CAR KEYS ✓", "ffd24a", fade_in(F.t, tw_("c04_n4", "keys")))


@S("c04_n5")
def c04_lily(F):
    c = F.set("hallway", cu(1300, 1120, 2.0, 345), cu(1300, 1120, 2.15, 345))
    hd = F.ch(LILY, 1300, 1120, dict(face=-1, expr="neutral", look=(-.8, 0), la_to=(1262, 1120 - .5 * 345), ra_to=(1258, 1120 - .55 * 345)))
    c.save(); c.translate(1256, 1120 - .53 * 345); c.rotate(-.15); c.new_path(); rrect(c, -30, -48, 60, 86, 5); fill(c, C("4a6ad0")); c.rectangle(-24, -40, 48, 10); fill(c, C("f0e0a0")); c.restore()
    c = F.screen(); name_card(c, 80, 60, "LILY", "you like her. since grade 4.", "ff8ac0", fade_in(F.u, .2) * (1 - ramp(F.u, 2.8, 3.2)))


@S("c04_n5", "you")
def c04_grade4(F):
    c = F.set("classroom", (1200, 900, 1.3))
    k4 = .72
    F.ch(LILY, 1400, 1150, dict(face=-1, expr="neutral", look=(-.8, -.3)), h=345 * k4)
    hd = F.ch(MAX, 950, 1150, dict(face=1, expr="happy"), h=HT * k4, aura=0)
    hearts(c, hd["head"][0], hd["head"][1] - 60, F.t, 3)
    c = F.screen(); c.set_source_rgba(.6, .45, .25, .28); c.paint(); tag(c, W / 2, 140, "GRADE 4", "ffd24a", 1)


@S("c04_n5", "she")
def c04_never(F):
    x, d = walk_x(F, 1800, 900); c = F.set("hallway", (1300, 760, 1.25))
    F.ch(MAX, 1150, 1130, dict(face=1, expr="sad" if F.u > 1 else "neutral", look=(.4 if x > 1150 else -.6, 0)))
    F.ch(LILY, x, 1100, walk_pose(d, -1, 345, expr="neutral", look=(-.7, -.2)))
    c = F.screen(); tag(c, W / 2, 200, "LOOKS AT YOU: 0", "ff5a5a", fade_in(F.u, .5))


@S("c04_n6")
def c04_look(F):
    c = F.set("hallway", (1350, 820, 1.55))
    fn = tw_("c04_n6", "faints") - (F.t - F.u)
    q = ramp(F.u, fn - .1, fn + .6)
    F.ch(MAX, 1150, 1130, dict(face=1, expr="neutral"))
    p = dict(face=-1, expr="shock" if F.u > .3 else "neutral", look=(-1, 0), mouth="o" if F.t > tw_("c04_n6", "opens") else None)
    if q > 0: p.update(rot=(1.45 * q, (1530, 1100)), expr="tired")
    F.ch(LILY, 1530, 1100, p)
    if F.t > tw_("c04_n6", "opens") and q == 0: bubble(c, 1560, 640, "h–", 40)


@S("c04_jay2")
def c04_minus(F):
    c = F.set("hallway", (1350, 820, 1.35))
    F.ch(LILY, 1460, 1100, dict(face=-1, rot=(1.45, (1460, 1100)), expr="tired"))
    F.ch(JAY, 1000, 1115, dict(face=1, expr="smug", la=(1.6, -.2), ra=DOWN))
    F.ch(MAX, 1250, 1130, dict(face=1, expr="worried"))
    c = F.screen(); tag(c, 1450, 300, "LILY −500", "ff5a5a", fade_in(F.u, .3)); panel(c, 1390, 40, [("YOU", "∞", "c6ff4a")], w=420, a=fade_in(F.t, tw_("c04_jay2", "infinity") - .3))
