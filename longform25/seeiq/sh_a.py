"""seeiq c01–c03: cold open in the divided world (flash-forward) → museum origin → the numbers appear at home.
Tags only exist in c01 (flash-forward, ScoreGlasses world) and from c03 on. c02 = before the power: NO tags."""
from kit import *


def geo(ch, x, y, p=None, h=None):
    """where a pose puts the head/hands, without drawing it on screen"""
    return draw_char(cairo.Context(surf(10, 10)), ch, x, y, h, p, 0.)


def vance_on_screen(F_, c, x0, y0, w, h, talk=True, num=300):
    """Vance from the chest up inside a screen rect, logo + his tag"""
    c.set_source_rgb(*C("1a2a4a")); c.paint()
    g = cairo.RadialGradient(x0 + w / 2, y0 + h * .4, 10, x0 + w / 2, y0 + h * .4, w * .6); g.add_color_stop_rgba(0, .55, .8, 1, .45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(x0, y0, w, h); c.set_source(g); c.fill()
    vance_logo(c, x0 + 90, y0 + 80, 1.1)
    p = dict(face=0, expr="happy", la=(.5, 1.4), ra=(1.3, .6))
    if talk and int(F_.t * 8) % 2: p["mouth"] = "open"
    r = draw_char(c, VANCE, x0 + w / 2, y0 + h * 1.95, h * 1.5, p, F_.t); score_glasses(c, r, 0)
    iq_tag(c, r["head"][0], r["top"] - 20, num, F_.t, 1, r["R"] / 42)
    return r


# ================================================================ c01_n1 the glowing numbers
@shot(None, 0, 0.)
def a01_lookup(F):
    """busy street; camera tilts up from the pavement to the heads — the glowing numbers pop in"""
    c = F.set("city_street", (1200, 1000, 1.3), (1200, 720, 1.25))
    pedestrians(F, 1110, 9, seed=3, tags=pop(F, "c01_n1", "glowing", .4))
    pedestrians(F, 1180, 5, seed=8, h=345, tags=pop(F, "c01_n1", "glowing", .4))
    c = F.screen(); big_word(c, W / 2, 210, "LOOK UP", "ffffff", fade_in(F.u, .1) * (1 - fade_in(F.u, 2.2, .3)), size=110)


@S("c01_n1", "Green")
def a02_green_red(F):
    """two strangers side by side: a smiling green 142 / a slumped red 78"""
    c = F.set("city_street", (1200, 900, 1.9))
    r1 = F.ch(extra(41), 1010, YF, dict(face=1, expr="smug", la=HIPS, ra=DOWN)); tag_over(F, r1, 142, pop(F, "c01_n1", "Green"))
    r2 = F.ch(extra(47), 1390, YF, dict(face=-1, expr="sad", lean=.08, la=DOWN, ra=DOWN)); tag_over(F, r2, 78, pop(F, "c01_n1", "Red"))
    c = F.screen()
    tag(c, 760, 560, "SMART", GREEN, pop(F, "c01_n1", "smart"), 40)
    tag(c, 1180, 560, "DONE", RED, pop(F, "c01_n1", "done"), 40)


# ================================================================ c01_n2 interview / bank / café
@S("c01_n2")
def a03_interview(F):
    """HR office: the manager points at the door, the red-78 man is walked out holding his CV"""
    c = F.set("office", (1150, 830, 1.35))
    table_between(F, 1180, 1560, YF)
    sit_side(F, extra(55), 1640, YF, -1, p=dict(expr="bored", ra=(1.55, 0), la=DOWN))
    tag_over(F, geo(extra(55), 1640, YF, dict(sit=1, face=-1)), 131)
    rr, x = wk(F, extra(47), 1050, 520, .6, F.D, v=78, expr="sad")
    paper(F.c, x + 60, YF - 200, "CV", .3, .2)
    c = F.screen(); stamp(c, "JOB INTERVIEW", fade_in(F.u, .2), "ff5a5a")


@S("c01_n2", "girl")
def a04_bank(F):
    """bank queue of yellows and reds; a green 145 girl walks straight past them to window 1"""
    c = F.set("bank", (1200, 840, 1.25))
    crowd_tags(F, [860, 980, 1100, 1220, 1340], YF, seed=21, faces=[-1], expr="bored", vals=[96, 84, 103, 71, 99])
    wk(F, extra(61), 2050, 640, 0, F.D * .9, v=145, expr="smug")
    c.new_path(); rrect(c, 480, 560, 180, 50, 8); fill(c, C("2a4a3a")); font(c, 24); text(c, "WINDOW 1", 570 - tw(c, "WINDOW 1") / 2, 594, C("f4e8c8"))
    c = F.screen(); tag(c, 1460, 230, "145+  SKIP THE LINE", GREEN, fade_in(F.u, .6), 34)


@S("c01_n2", "sign")
def a05_cafe(F):
    """café door with the sign UNDER 90 · NO ENTRY; a red 84 man is blocked by the doorman's arm"""
    c = F.set("city_street", (1500, 860, 1.6))
    c.new_path(); rrect(c, 1380, 640, 260, 440, 10); fill(c, C("6a3a24")); c.new_path(); rrect(c, 1410, 680, 200, 220, 8); fill(c, C("e8c890"), .6)
    c.new_path(); rrect(c, 1415, 730, 190, 110, 10); fill(c, C("f4f0e4")); font(c, 30); text(c, "UNDER 90", 1510 - tw(c, "UNDER 90") / 2, 775, C("c83a2a"))
    font(c, 26); text(c, "NO ENTRY", 1510 - tw(c, "NO ENTRY") / 2, 818, C("1a1a1a"))
    who(F, GUARD, 1700, YF, dict(face=-1, expr="bored", la=(1.57, 0)), v=104)
    rr, x = wk(F, extra(77), 1050, 1300, 0, 1.0, v=79, expr="sad")
    c = F.screen(); big_word(c, W / 2, 130, "UNDER 90, NO ENTRY", RED, pop(F, "c01_n2", "Under"), size=80)


# ================================================================ c01_n3 the billionaire on the giant screen
@S("c01_n3")
def a06_plaza(F):
    """night plaza, giant screen with Vance; a crowd in ScoreGlasses looks up, numbers everywhere"""
    c = F.set("plaza", (1200, 700, 1.0), (1200, 640, 1.08))
    big_screen(c, 1200, 400, 1080, 520, lambda c_, x, y, w, h: vance_on_screen(F, c_, x, y, w, h, False))
    crowd_tags(F, list(range(180, 2300, 150)), 1150, seed=5, faces=[0, 1, -1], expr="happy", look=(0, -1), glasses=.9)
    c = F.screen(); tag(c, 260, 160, "2,000,000,000 GLASSES", QC, pop(F, "c01_n3", "billion"), 34)


@S("c01_n3", "Three")
def a07_vance_300(F):
    """close on the screen: Vance's smile and the green 300 over his head"""
    c = F.dark((.03, .03, .06))
    big_screen(c, W / 2, H / 2 - 30, 1500, 840, lambda c_, x, y, w, h: vance_on_screen(F, c_, x, y, w, h, False))


# ================================================================ c01_vance1 the speech
@S("c01_vance1")
def a08_speech(F):
    """Vance on the World Score stage, arms open, talking to the cameras"""
    c = F.set("tower_stage", (1200, 900, 1.8), (1200, 880, 1.95))
    big_screen(c, 1200, 400, 1320, 600, lambda c_, x, y, w, h: (c_.set_source_rgb(*C("12203a")), c_.paint(), vance_logo(c_, x + w / 2, y + h / 2 - 40, 3.2)))
    who(F, VANCE, 1200, YF, dict(face=0, expr="happy", la=(2.2, .4), ra=(2.2, .4)), glasses=True)
    c = F.screen(); name_card(c, 90, 150, "VANCE", "BILLIONAIRE · INVENTOR OF SCOREGLASSES", "8ad8ff", fade_in(F.u, .4))


@S("c01_vance1", "finally")
def a09_crowd_glasses(F):
    """front row of the crowd in ScoreGlasses clapping; a red one in the middle looks down"""
    c = F.set("plaza", (1200, 900, 1.6))
    crowd_tags(F, [820, 1000, 1180, 1360, 1540], YF, seed=12, faces=[0], expr="happy", cheer=.8, glasses=1., vals=[131, 76, 104, 122, 98])
    c = F.screen(); stamp(c, "TOMORROW: WORLD SCORE DAY", fade_in(F.u, .3), "8ad8ff")


# ================================================================ c01_n4 the boy with the question mark
@S("c01_n4")
def a10_find_leo(F):
    """camera slides along the crowd and stops on a boy in a yellow hoodie — above him only a '?'"""
    c = F.set("plaza", (700, 860, 1.5), (1500, 860, 1.5))
    xs = [300, 470, 640, 810, 980, 1150, 1330, 1690, 1860, 2030]
    crowd_tags(F, xs, YF, seed=31, faces=[0, 1, -1], expr="neutral", look=(0, -1), glasses=.9)
    who(F, LEO, 1510, YF, dict(face=0, expr="determined", look=(0, -.6)), a=pop(F, "c01_n4", "question", .4))


@S("c01_n4", "reason")
def a10b_reason(F):
    """medium on Leo among the glasses-wearers: callout THE REASON THE NUMBERS EXIST"""
    c = F.set("plaza", med(1500, z=1.9))
    crowd_tags(F, [1150, 1330, 1690, 1860], YF, seed=31, faces=[0, 1, -1], expr="neutral", look=(0, -1), glasses=1., hide=())
    who(F, LEO, 1510, YF, dict(face=0, expr="determined", look=(0, -.6)))
    c = F.screen(); tag(c, W / 2, 880, "THE REASON THE NUMBERS EXIST", "f2c230", fade_in(F.u, .3), 36)


@S("c01_n4", "question")
def a11_leo_q(F):
    """close-up: Leo looks up at the screen; the '?' pulses; callout NO NUMBER"""
    c = F.set("plaza", cuq(1200, z=2.5))
    r = who(F, LEO, 1200, YF, dict(face=0, expr="determined", look=(.2, -.6)))
    c = F.screen(); tag(c, 1420, 300, "NO NUMBER", QC, fade_in(F.u, .5), 38)


# ================================================================ c01_n5 that boy is you
@S("c01_n5")
def a12_you(F):
    """Leo turns to camera — big YOU arrow"""
    c = F.set("plaza", cuq(1200, z=2.3), cuq(1200, z=2.45))
    r = who(F, LEO, 1200, YF, dict(face=0, expr="happy"))
    c = F.screen(); big_word(c, 1500, 360, "YOU", "f2c230", fade_in(F.u, .2), size=150, rot=-.08)


@S("c01_n5", "live")
def a13_tower(F):
    """Vance's tower lit like a rocket over the night city; LIVE · 2 BILLION"""
    c = F.set("tower_ext", (1200, 600, 1.0), (1200, 560, 1.12))
    for k in range(4): glow(c, 1200 + 300 * math.sin(F.t + k), 300 + 80 * k, 120, "8ad8ff", .15)
    c = F.screen(); tag(c, 300, 160, "LIVE", RED, 1, 40); big_word(c, W / 2, 320, "EVERY NUMBER IS A LIE", "ffffff", pop(F, "c01_n5", "lie"), size=86)


# ================================================================ c01_n6 rewind
@S("c01_n6")
def a14_rewind(F):
    """rewind: Leo in an empty classroom staring at an F paper — 30 DAYS EARLIER"""
    c = F.set("classroom", (1200, 880, 2.1))
    r = sit_desk(F, LEO, 1200, YF, p=dict(expr="sad", look=(.3, .6), ra_to=(1270, YF - 205)))
    paper(F.c, 1290, YF - 215, "F", .32, .15)
    rewind(F, 1 - fade_in(F.u, 1.4, .6))
    c = F.screen(); stamp(c, "30 DAYS EARLIER", fade_in(F.u, .3), "ffd23a")


# ================================================================ c02_n1 Leo, 13, more red than a fire truck
@S("c02_n1")
def b01_leo_name(F):
    """Leo walks down the school hallway, backpack, head low — name card"""
    c = F.set("hallway", (1200, 830, 1.45), (1350, 830, 1.45))
    walker(F, LEO, 900, 1500, YF, expr="neutral")
    c = F.screen(); name_card(c, 90, 150, "LEO", "13 · THAT'S YOU", "f2c230", fade_in(F.u, .3))


@S("c02_n1", "report")
def b02_report(F):
    """report card insert: every subject red"""
    c = F.dark((.06, .06, .1))
    c.new_path(); rrect(c, 560, 90, 800, 820, 14); fill(c, C("f6f2e8"))
    font(c, 48); text(c, "REPORT CARD — LEO", 620, 180, C("1a1a2a"))
    rows = [("MATH", "F"), ("SCIENCE", "D"), ("HISTORY", "F"), ("ENGLISH", "D-"), ("GEOGRAPHY", "F"), ("ART", "B")]
    for k, (s_, g) in enumerate(rows):
        a = fade_in(F.u, .25 + k * .22); y = 280 + k * 95; font(c, 40); text(c, s_, 640, y, C("2a2a3a"))
        if a: c.push_group(); font(c, 56); text(c, g, 1220, y + 6, C("d83a3a") if g[0] in "DF" else C("2a8a3a")); c.pop_group_to_source(); c.paint_with_alpha(a)
        line(c, [(620, y + 30), (1300, y + 30)], C("d8d0c0"), 2)
    big_word(c, 1550, 300, "FIRE TRUCK", RED, pop(F, "c02_n1", "fire"), size=70, rot=.1)


@S("c02_n1", "everybody")
def b03_class_laugh(F):
    """classroom: kids point and laugh at Leo, who slumps at his desk (no numbers yet)"""
    c = F.set("classroom", (1200, 860, 1.45))
    for k, x in enumerate((560, 820, 1580, 1840)):
        sit_desk(F, extra(80 + k), x, YF, p=dict(expr="happy", mouth="open", ra=(1.5, .1) if k % 2 == 0 else None, face=0, look=(1 if x < 1200 else -1, 0)), hands=k % 2 == 1)
    sit_desk(F, LEO, 1200, YF, p=dict(expr="sad", look=(0, .5)))
    c = F.screen()
    for k, (x, y) in enumerate(((560, 520), (1840, 520))): tag(c, x, y, "HA HA", "ffffff", fade_in(F.u, .3 + k * .2), 32)


# ================================================================ c02_n2 the science museum
@S("c02_n2")
def b04_museum(F):
    """the class walks into the science museum behind the teacher"""
    c = F.set("museum", (1000, 780, 1.15), (1150, 780, 1.15))
    walker(F, extra(90), 650, 1250, YF, expr="happy")
    for k in range(4): walker(F, extra(91 + k, 330), 400 - k * 170, 1000 - k * 170, YF, expr=("happy", "neutral")[k % 2])
    walker(F, LEO, -320, 280, YF, expr="neutral")
    c = F.screen(); stamp(c, "SCHOOL TRIP", fade_in(F.u, .2), "8ad8ff")


@S("c02_n2", "shiny")
def b05_scanner(F):
    """the exhibit: silver helmet hanging from a curved arm, sign VANCE LABS — THE BRAIN SCANNER OF THE FUTURE"""
    c = F.set("museum", (1250, 600, 1.9), (1250, 590, 2.05))
    scanner(c, 1340, YF, F.t)  # helmet hangs at x-260
    c.new_path(); rrect(c, 1500, 560, 200, 120, 10); fill(c, C("1a2a4a")); font(c, 18); text(c, "THE BRAIN", 1520, 600, (1, 1, 1)); text(c, "SCANNER OF", 1520, 625, (1, 1, 1)); text(c, "THE FUTURE", 1520, 650, (1, 1, 1))
    c = F.screen(); tag(c, 1460, 210, "VANCE LABS", "8ad8ff", pop(F, "c02_n2", "Vance"), 36)


# ================================================================ c02_vance1 who wants to be first?
@S("c02_vance1")
def b06_vance_demo(F):
    """Vance beside the scanner, palm up to the class; kids step back"""
    c = F.set("museum", (1250, 820, 1.25))
    scanner(c, 1700, YF, F.t)
    F.ch(VANCE, 1200, YF, dict(face=-1, expr="happy", ra=(1.3, .3), la=DOWN))
    for k, x in enumerate((560, 720, 880)):
        F.ch(extra(91 + k, 330), x - 25 * ramp(F.u, .8, 1.6), YF, dict(face=1, expr="worried", la=DOWN, ra=DOWN))
    F.ch(DEX, 380, YF, dict(face=1, expr="smug")); F.ch(LEO, 1020, YF, dict(face=1, expr="worried"))
    c = F.screen(); name_card(c, 1300, 150, "VANCE", "TECH BILLIONAIRE", "8ad8ff", fade_in(F.u, .3))


# ================================================================ c02_n3 Dex pushes you, the helmet drops, lights explode
@S("c02_n3")
def b07_push(F):
    """Dex shoves Leo forward with both hands on his back; Leo stumbles under the helmet"""
    c = F.set("museum", (1350, 820, 1.35))
    scanner(c, 1700, YF, F.t)
    q = ramp(F.u, .7, 1.5); lx = 1060 + 380 * q
    F.ch(LEO, lx, YF, dict(face=1, expr="shock", lean=.25 * pulse(F.u, 1.1, .5), la=(.8, .4), ra=(.6, .4)))
    dx = lx - 190; F.ch(DEX, dx, YF, dict(face=1, expr="smug", lean=.15, ra_to=(lx - 50, YF - 240), la_to=(lx - 55, YF - 200)))
    c = F.screen(); tag(c, 520, 220, "DEX", RED, fade_in(F.u, .3), 34)


@S("c02_n3", "helmet")
def b08_helmet_drop(F):
    """the helmet drops onto Leo's head, hums, then sparks"""
    c = F.set("museum", (1520, 720, 2.0))
    scanner(c, 1700, YF, F.t, helmet_on=False)
    r = F.ch(LEO, 1440, YF, dict(face=0, expr="shock", la=(.4, .3), ra=(.4, .3)))
    hang = (1440, YF - 640); q = ease(clamp(F.u / .5)); hx, hy = r["head"]
    helmet(c, lerp(hang[0], hx, q), lerp(hang[1], hy, q), r["R"], F.t, 1, spark=ramp(F.u, lt(F, "c02_n3", "sparks"), lt(F, "c02_n3", "sparks") + .3) if F.u > lt(F, "c02_n3", "sparks") else 0)
    line(c, [(1440, YF - 790), (lerp(hang[0], hx, q), lerp(hang[1], hy, q) - r["R"] * 1.1)], C("2a2e38"), 5)
    if F.u > lt(F, "c02_n3", "hums"): shake(F, 3)
    c = F.screen(); big_word(c, 500, 260, "HMMMM", "8ad8ff", pop(F, "c02_n3", "hums"), size=80)


@S("c02_n3", "every")
def b09_explode(F):
    """every light in the museum bursts — white flash, then dark with sparks raining down"""
    c = F.set("museum", (1300, 700, 1.05))
    t0 = lt(F, "c02_n3", "explodes")
    for k in range(7):
        x = 200 + k * 330; glow(c, x, 120, 160, "fff4c0", .7 if F.u < t0 else 0)
        if F.u >= t0: debris(c, x, 120, F.t - F.u, t0 + k * .05, n=10, seed=k, col=(1, .9, .5))
    scanner(c, 1700, YF, F.t, lit=0 if F.u > t0 else 1, helmet_on=False)
    rl = F.ch(LEO, 1440, YF, dict(face=0, expr="shock", la=(2.4, .4), ra=(2.4, .4)))
    helmet(c, *rl["head"], rl["R"], F.t, 1, spark=1.); line(c, [(1440, YF - 790), (1440, rl["head"][1] - rl["R"] * 1.1)], C("2a2e38"), 5)
    flash(F, t0, .3); tint(F, (0, 0, .03), .8 * fade_in(F.u, t0 + .2, .3)); shake(F, 10, t0, t0 + .8)
    c = F.screen(); big_word(c, W / 2, 230, "BOOM", "ffd23a", pop(F, "c02_n3", "explodes", .1), size=140)


# ================================================================ c02_n4 Vance is interested
@S("c02_n4")
def b10_wake(F):
    """Leo on the floor blinks awake; Vance kneels over him, not angry — curious, writing in a notebook"""
    c = F.set("museum", (1250, 900, 1.6))
    tint(F, (0, 0, .05), .35)
    F.ch(LEO, 1100, YF, dict(floor=1, face=1, expr="worried" if F.u > .6 else "sad", blink=1 if F.u < .5 else 0, la=(.3, .2), ra=(.3, .2)))
    r = F.ch(VANCE, 1430, YF, dict(kneel=1, face=-1, expr="smug", la_to=(1340, YF - 240), ra_to=(1360, YF - 200)))
    hx, hy = r["hands"]["la"]; c.new_path(); rrect(c, hx - 40, hy - 50, 70, 90, 6); fill(c, C("f4f0e4")); line(c, [(hx - 28, hy - 30), (hx + 20, hy - 30)], C("8a94a4"), 3)
    c = F.screen(); tag(c, 1400, 260, "INTERESTED", "8ad8ff", pop(F, "c02_n4", "Interested."), 34)


@S("c02_n4", "puts")
def b11_case(F):
    """close: the cracked helmet goes into a black case — click"""
    c = F.set("museum", (1200, 880, 2.2))
    q = ease(clamp(F.u / .8)); hy_ = lerp(YF - 380, YF - 110, q); helmet(c, 1200, hy_, 60, F.t, .2, 0, broken=1)
    black_case(c, 1200, YF, 1.4)
    r = F.ch(VANCE, 1360, YF + 60, dict(face=-1, expr="smug", ra_to=(1240, hy_ - 60), la=DOWN), h=480)
    c = F.screen(); tag(c, 480, 260, "BROKEN", RED, fade_in(F.u, .3), 34)


# ================================================================ c03_n1 the numbers appear at home
@S("c03_n1")
def c01_kitchen(F):
    """morning kitchen: Leo walks in and freezes — a yellow 98 above Dad, a green 124 above Mom"""
    c = F.set("kitchen", (1200, 820, 1.25))
    who(F, DADQ, 1380, YF, dict(face=0, sit=1, expr="neutral", la=DOWN, ra=DOWN), a=pop(F, "c03_n1", "ninety-eight."))
    who(F, MOMQ, 1640, YF, dict(face=-1, expr="happy", ra=(1.2, .5)), a=pop(F, "c03_n1", "one-twenty-four."))
    front_table(F, 1220, 1560, YF)
    on_table(c, 1300, YF, "cup", t=F.t); on_table(c, 1460, YF, "plate")
    r, x = walker(F, LEO, 600, 900, YF, t1=1.0, expr="shock" if F.u > 1.0 else "neutral")
    c = F.screen(); stamp(c, "THE NEXT MORNING", fade_in(F.u, .2), "ffd23a")


@S("c03_n1", "Mom,")
def c01b_parents(F):
    """closer: Dad's yellow 98 and Mom's green 124 glow over the breakfast table"""
    c = F.set("kitchen", (1500, 780, 1.9))
    who(F, DADQ, 1380, YF, dict(face=0, sit=1, expr="neutral", la=DOWN, ra=DOWN))
    who(F, MOMQ, 1640, YF, dict(face=-1, expr="happy", ra=(1.2, .5)), a=pop(F, "c03_n1", "one-twenty-four."))
    front_table(F, 1220, 1560, YF); on_table(c, 1300, YF, "cup", t=F.t); on_table(c, 1460, YF, "plate")


@S("c03_n2")
def c02_poppy(F):
    """Poppy, 7, eats cereal with her fingers; a bright green 140 pops over her head"""
    c = F.set("kitchen", (1200, 880, 1.9))
    rg = geo(POPPY, 1200, YF, dict(face=0, sit=1)); hm = (rg["head"][0] + rg["R"] * .15, rg["head"][1] + rg["R"] * .5)
    up = .5 + .5 * math.sin(F.u * 4); hand = (lerp(1250, hm[0], up), lerp(YF - 125, hm[1], up))
    who(F, POPPY, 1200, YF, dict(face=0, sit=1, expr="happy", ra_to=hand, la=DOWN), a=pop(F, "c03_n2", "one-forty."))
    front_table(F, 1000, 1400, YF, h=300)
    c.new_path(); c.move_to(1210, YF - 96 - 34); c.curve_to(1214, YF - 96, 1306, YF - 96, 1310, YF - 96 - 34); c.close_path(); fill(c, C("e8e0d0"))
    c.new_path(); ell(c, 1260, YF - 130, 50, 9); fill(c, C("e8b04a"))
    c = F.screen(); name_card(c, 90, 150, "POPPY", "YOUR SISTER · 7", "f07aa8", fade_in(F.u, .3))


@S("c03_poppy1")
def c03_poppy_talk(F):
    """close: Poppy squints at Leo; cereal bits stuck in her pigtails"""
    c = F.set("kitchen", cu(1200, z=3.0, h=235))
    r = who(F, POPPY, 1200, YF, dict(face=0, sit=1, expr="raised", ra=(2.3, .9)))
    hx, hy = r["head"]
    for k in range(6): c.new_path(); c.arc(hx - 50 + k * 22, hy - r["R"] * .9 + (k % 2) * 10, 5, 0, 7); fill(c, C("e8b04a"))


@S("c03_n3")
def c04_dog_fish(F):
    """the dog with a red 12, the goldfish with a red 2"""
    c = F.set("kitchen", (1200, 940, 1.7))
    dog(c, 1000, YF, 1.1, 1, t=F.t); iq_tag(c, 1040, YF - 210, 12, F.t, pop(F, "c03_n3", "twelve."))
    c.new_path(); rrect(c, 1340, YF - 220, 260, 220, 6); fill(c, C("a8805a"))
    fish_bowl(c, 1470, YF - 290, F.t); iq_tag(c, 1470, YF - 370, 2, F.t, pop(F, "c03_n3", "two."))


@S("c03_n3", "mirror")
def c05_mirror(F):
    """bathroom mirror: Leo's reflection — and over his head only a question mark"""
    c = F.set("mirror_bath", (1200, 560, 1.45))
    mirror(c, 1200, 520, 640, 700)
    c.save(); c.new_path(); rrect(c, 880, 170, 640, 700, 22); c.clip()
    r = who(F, LEO, 1200, 1080, dict(face=0, expr="shock" if F.u > .8 else "worried"), h=720, a=pop(F, "c03_n3", "floats", .4))
    c.restore()
    c = F.screen()


@S("c03_n3", "question")
def c06_q(F):
    """push in on the '?' — callout YOUR NUMBER: ???"""
    c = F.set("mirror_bath", (1200, 470, 2.0), (1200, 450, 2.35))
    mirror(c, 1200, 520, 640, 700)
    c.save(); c.new_path(); rrect(c, 880, 170, 640, 700, 22); c.clip()
    who(F, LEO, 1200, 1080, dict(face=0, expr="shock"), h=720); c.restore()
    c = F.screen(); tag(c, 1500, 250, "YOUR NUMBER: ???", QC, fade_in(F.u, .4), 36)
