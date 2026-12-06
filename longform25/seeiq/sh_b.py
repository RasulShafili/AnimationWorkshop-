"""seeiq c04–c06: school truths (Dex 72, Nia 181, Gus 210) → the team + robot contest → city blackout, Dark Night Team."""
from kit import *
from sh_a import geo


def school_kids(F_, xs, seed, y=YF, faces=None, expr=None, look=None):
    return crowd_tags(F_, xs, y, seed=seed, faces=faces, expr=expr, look=look, h=335)


# ================================================================ c04_n1 Dex the "genius" is a red 72
@S("c04_n1")
def d01_dex_walk(F):
    """hallway: kids make way for Dex, the 'genius'; over his head a red 72"""
    c = F.set("hallway", (1200, 830, 1.3))
    school_kids(F, [500, 680, 1700, 1880], 41, faces=[1, 1, -1, -1], expr="happy")
    r, x = wk(F, DEX, 820, 1420, 0, F.D, v=72, expr="smug")
    c = F.screen(); name_card(c, 90, 150, "DEX", "EVERYONE CALLS HIM A GENIUS", "ff5a5a", fade_in(F.u, .3))


@S("c04_n1", "math")
def d02_test(F):
    """math test: Dex at his desk slides a paper out of his sleeve; Leo at the next desk sees it"""
    c = F.set("classroom", (1200, 860, 1.7))
    t0 = lt(F, "c04_n1", "copy"); q = ramp(F.u, max(.2, t0 - 1.2), t0)
    rd = sit_desk(F, DEX, 1380, YF, p=dict(expr="smug", look=(-.6, .4), la_to=(1330, YF - 175), ra_to=(1430, YF - 168)))
    hx, hy = rd["hands"]["la"]; c.new_path(); rrect(c, hx - 10 - 60 * q, hy - 14, 10 + 60 * q, 22, 3); fill(c, C("f4f0e4"))
    tag_over(F, rd, 72)
    rl = sit_desk(F, LEO, 960, YF, p=dict(expr="raised", look=(1, 0)))
    tag_over(F, rl, "?")
    c = F.screen(); stamp(c, "MATH TEST", fade_in(F.u, .2), "ffd23a")


@S("c04_n1", "copy")
def d03_sleeve(F):
    """insert: the cheat sheet in the sleeve, every answer written tiny — callout CHEAT SHEET"""
    c = F.dark((.08, .06, .06))
    c.new_path(); rrect(c, 300, 300, 900, 300, 120); fill(c, C("c8302a")); c.new_path(); rrect(c, 1100, 290, 120, 320, 30); fill(c, C("9a2420"))
    q = ease(clamp(F.u / .9)); c.save(); c.translate(1150 + 300 * q, 450); c.rotate(-.06)
    c.new_path(); rrect(c, -200, -140, 400, 280, 8); fill(c, C("f6f2e6"))
    for k in range(8): font(c, 22, False); text(c, f"{k + 1}) {['x=12', '45', 'b', '3/4', '108', 'c', '7.5', 'a'][k]}", -170, -100 + k * 30, C("2a3a8a"))
    c.restore()
    tag(c, 1400, 180, "CHEAT SHEET", RED, fade_in(F.u, .5), 44)


# ================================================================ c04_dex1 "eyes on your own paper"
@S("c04_dex1")
def d04_dex_sneer(F):
    """Dex leans over and sneers at Leo's empty paper"""
    c = F.set("classroom", (1180, 820, 2.1))
    rl = sit_desk(F, LEO, 1000, YF, p=dict(expr="worried", look=(1, 0)))
    tag_over(F, rl, "?")
    flat_paper(F.c, 1000, YF - .42 * 350 - 18)
    rd = F.ch(DEX, 1340, YF, dict(face=-1, expr="smug", lean=-.18, la=(1.3, .4), ra=DOWN)); tag_over(F, rd, 72)
    c = F.screen(); tag(c, 640, 250, "BLANK", "ffffff", pop(F, "c04_dex1", "nothing"), 34)


# ================================================================ c04_n2 Nia in the back row
@S("c04_n2")
def d05_back_row(F):
    """the back row: a quiet girl alone at her desk, eyes down, pencil moving"""
    c = F.set("classroom", (1500, 820, 1.4), (1600, 820, 1.55))
    for k, x in enumerate((1100, 1330)): tag_over(F, sit_desk(F, extra(120 + k), x, YF, p=dict(expr="bored")), ext_iq(120 + k))
    rn = sit_desk(F, NIA, 1700, YF, p=dict(expr="neutral", look=(0, .7), ra_to=(1730, YF - 166 + 4 * math.sin(F.t * 9))))


@S("c04_n2", "third")
def d06_third_grade(F):
    """flashback, sepia: little Nia answers, the class laughs, she sits down small"""
    c = F.set("classroom", (1200, 860, 1.5))
    for k, x in enumerate((760, 1000, 1400, 1640)):
        sit_desk(F, extra(130 + k, 260), x, YF, h=260, p=dict(expr="happy", mouth="open", look=(1 if x < 1200 else -1, 0)))
    up = F.u < 1.0
    F.ch(NIA, 1200, YF, dict(face=0, sit=0 if up else 1, expr="happy" if up else "sad", ra=(2.6, .4) if up else DOWN), h=255)
    tint(F, (.45, .3, .1), .35); rewind(F, .4)
    c = F.screen(); stamp(c, "3RD GRADE", 1, "ffd23a")
    for k, x in enumerate((760, 1640)): tag(c, x * 1.5 - 900, 360, "HA HA", "ffffff", fade_in(F.u, .9 + .2 * k), 30)


@S("c04_n2", "Above")
def d07_nia_181(F):
    """close-up Nia: a BLAZING green 181 over her head"""
    c = F.set("classroom", cu(1700, z=2.5))
    rn = sit_desk(F, NIA, 1700, YF, p=dict(expr="neutral", look=(-.3, .3)))
    a = pop(F, "c04_n2", "blazing", .3); glow(c, rn["head"][0], rn["top"] - 60, 260, GREEN, .25 * a)
    tag_over(F, rn, 181, a, s=1.4)
    c = F.screen(); name_card(c, 90, 150, "NIA", "NEVER TALKS", "4aff7a", fade_in(F.u, .3))


# ================================================================ c04_n3 Gus 210
@S("c04_n3")
def d08_gus(F):
    """school basement: an old janitor fixes the boiler valve with a bent paperclip"""
    c = F.set("basement", (1200, 820, 1.35))
    boiler(c, 1450, YF, F.t)
    r = F.ch(GUS, 1180, YF, dict(face=1, expr="determined", ra_to=(1480 - 40, YF - 380 + 6 * math.sin(F.t * 8)), la_to=(1300, YF - 330)))
    hx, hy = r["hands"]["ra"]; line(c, [(hx, hy), (hx + 26, hy - 6), (hx + 30, hy + 8), (hx + 10, hy + 10)], C("d8dce2"), 3)
    tag_over(F, r, 210, pop(F, "c04_n3", "Two", .3))
    c = F.screen(); name_card(c, 90, 150, "GUS", "THE JANITOR", "4aff7a", fade_in(F.u, .4))


@S("c04_n3", "highest")
def d09_highest(F):
    """city ranking panel: GUS 210 at the top, above professors and CEOs"""
    c = F.set("basement", cuq(1180, z=2.3))
    boiler(c, 1450, YF, F.t)
    r = F.ch(GUS, 1180, YF, dict(face=0, expr="neutral")); tag_over(F, r, 210, s=1.3)
    c = F.screen()
    rows = [("1. GUS (JANITOR)", "210", GREEN), ("2. VANCE (CEO)", "300?", "8ad8ff"), ("3. PROFESSOR", "171", GREEN), ("4. SURGEON", "158", GREEN)]
    rows = [rows[0], ("2. PROFESSOR", "171", GREEN), ("3. SURGEON", "158", GREEN)]
    panel(c, 1300, 320, rows, 560, fade_in(F.u, 0, .15))
    tag(c, 1580, 270, "HIGHEST IN THE CITY", GREEN, fade_in(F.u, .3), 32)


# ================================================================ c04_gus1 thirty years I built rockets
@S("c04_gus1")
def d10_gus_talk(F):
    """Gus talks to Leo by the boiler, wiping his hands on a rag"""
    c = F.set("basement", (1250, 840, 1.6))
    boiler(c, 1650, YF, F.t)
    rg = F.ch(GUS, 1360, YF, dict(face=-1, expr="neutral", ra=(.9, 1.2), la=(.7, 1.3))); tag_over(F, rg, 210)
    rl = F.ch(LEO, 1020, YF, dict(face=1, expr="shock" if F.u < 1.5 else "neutral")); tag_over(F, rl, "?")


@S("c04_gus1", "rockets,")
def d11_rocket_photo(F):
    """the photo on the basement wall, drawn sharp: young Gus in front of a rocket on the pad"""
    c = F.dark((.12, .1, .08))
    c.save(); c.translate(W / 2, H / 2 - 40); c.rotate(-.02 + .01 * F.p); s_ = 1 + .06 * F.p; c.scale(s_, s_)
    c.new_path(); rrect(c, -480, -330, 960, 640, 8); fill(c, C("e8dcc0"))
    c.rectangle(-440, -290, 880, 520); g = cairo.LinearGradient(0, -290, 0, 230); g.add_color_stop_rgb(0, *C("9ac0d8")); g.add_color_stop_rgb(1, *C("e8d8b8")); c.set_source(g); c.fill()
    c.new_path(); c.move_to(160, 200); c.line_to(160, -150); c.line_to(200, -260); c.line_to(240, -150); c.line_to(240, 200); c.close_path(); fill(c, C("f4f4f4"))
    for sd in (-1, 1): c.new_path(); c.move_to(200 + sd * 40, 120); c.line_to(200 + sd * 90, 200); c.line_to(200 + sd * 40, 200); c.close_path(); fill(c, C("c83a2a"))
    c.rectangle(-440, 200, 880, 30); fill(c, C("a89878"))
    draw_char(c, Ch("GUS", 300, "f4f4f4", "d8d8d8", "3a4a6a", "2a2a2e", "short", "3a2a1a", kind="man"), -120, 200, 300, dict(face=0, expr="happy", ra=WAVE), F.t)
    font(c, 28, False); text(c, "Launch day, 1994", -420, 290, C("4a3a2a"))
    c.restore(); tint(F, (.4, .3, .1), .15)
    c = F.screen(); tag(c, 1560, 160, "ROCKET ENGINEER", GREEN, pop(F, "c04_gus1", "rockets,"), 36)


@S("c04_gus1", "Boilers")
def d12_boiler_pat(F):
    """Gus pats the boiler like an old friend; Leo grins"""
    c = F.set("basement", (1400, 800, 1.7))
    boiler(c, 1650, YF, F.t)
    rg = F.ch(GUS, 1420, YF, dict(face=1, expr="happy", ra_to=(1560, YF - 330 + 10 * math.sin(F.u * 6)))); tag_over(F, rg, 210)
    rl = F.ch(LEO, 1130, YF, dict(face=1, expr="happy")); tag_over(F, rl, "?")


# ================================================================ c05_n1 lunch with Nia
@S("c05_n1")
def e01_lunch(F):
    """cafeteria: Leo carries his tray past the loud tables to Nia, who sits alone"""
    c = F.set("cafeteria", (1250, 830, 1.3), (1550, 830, 1.3))
    for tx in (550, 1050):
        tag_over(F, F.ch(extra(140 + tx // 100, 300), tx - 90, YF - 70, dict(face=1, sit=1, expr="happy", mouth="open" if int(F.t * 6 + tx) % 2 else None), 300), ext_iq(tx))
        tag_over(F, F.ch(extra(141 + tx // 100, 300), tx + 110, YF - 70, dict(face=-1, sit=1, expr="happy"), 300), ext_iq(tx + 1))
        table_side(c, tx - 50, tx + 70, YF - 70, .32 * 300)
    table_between(F, 1500, 1900, YF)
    rn = sit_side(F, NIA, 1960, YF, -1, hands_on=1900); tag_over(F, rn, 181)
    x, _ = walk_x(F, 700, 1340, 0, F.D * .8)
    rl, x = wk(F, LEO, 700, 1340, 0, F.D * .8, v="?", expr="happy", la_to=(x + 20, YF - 196), ra_to=(x + 90, YF - 196))
    c.new_path(); rrect(c, x - 10, YF - 200, 130, 12, 4); fill(c, C("c8ccd4")); c.new_path(); ell(c, x + 50, YF - 206, 34, 8); fill(c, C("e8b04a")); on_table(c, 1640, YF, "tray")


@S("c05_n1", "fixes")
def e02_homework(F):
    """at the table Nia corrects Leo's homework at lightning speed; a stopwatch runs to 4:00; she smiles"""
    c = F.set("cafeteria", (1700, 860, 1.9))
    table_between(F, 1500, 1900, YF)
    rl = sit_side(F, LEO, 1440, YF, 1, hands_on=1500); tag_over(F, rl, "?")
    rn = sit_side(F, NIA, 1960, YF, -1, p=dict(expr="happy" if F.u > lt(F, "c05_n1", "smile.") else "determined",
                                                 la_to=(1840 + 30 * math.sin(F.t * 14), YF - 130), ra_to=(1880, YF - 128))); tag_over(F, rn, 181)
    paper(c, 1760, YF - 128, "A", .3, 1.45)
    c = F.screen(); stamp(c, f"{min(4, int(F.u * 1.4))}:00 MIN", 1, "8ad8ff")


@S("c05_nia1")
def e03_nia_talk(F):
    """close: Nia, a small smile — CREATIVE WRONG"""
    c = F.set("cafeteria", cuq(1960, z=2.4))
    table_between(F, 1500, 1900, YF)
    rn = sit_side(F, NIA, 1960, YF, -1, p=dict(expr="happy")); tag_over(F, rn, 181)
    c = F.screen()
    tag(c, 560, 360, "BORING WRONG", RED, pop(F, "c05_nia1", "boring"), 36)
    tag(c, 560, 450, "CREATIVE WRONG", GREEN, pop(F, "c05_nia1", "creative"), 36)


# ================================================================ c05_n2 the robot contest
@S("c05_n2")
def e04_poster(F):
    """insert: contest poster on the hallway wall — ST. ARGENT: 7 WINS IN A ROW"""
    c = F.dark((.1, .1, .14))
    c.new_path(); rrect(c, 560, 70, 800, 860, 10); fill(c, C("f2c230"))
    font(c, 70); text(c, "CITY ROBOT", 960 - tw(c, "CITY ROBOT") / 2, 200, C("1a1a1a")); text(c, "CONTEST", 960 - tw(c, "CONTEST") / 2, 280, C("1a1a1a"))
    rival_robot(c, 960, 700, 1.0, F.t)
    font(c, 40); text(c, "IN 2 WEEKS", 960 - tw(c, "IN 2 WEEKS") / 2, 820, C("c83a2a"))
    for k in range(7): trophy(c, 1440 + (k % 4) * 110, 380 + (k // 4) * 260, .6, fade_in(F.u, .4 + k * .12))
    tag(c, 1600, 160, "ST. ARGENT: 7 WINS IN A ROW", RED, pop(F, "c05_n2", "seven"), 30)


@S("c05_n2", "bring")
def e05_team(F):
    """the garage: Leo, Nia, Gus — and Poppy, arms folded, refusing to stay home"""
    c = F.set("garage", (1200, 830, 1.35))
    xs = [(LEO, 800, "happy"), (NIA, 1030, "neutral"), (GUS, 1280, "happy")]
    for k, (ch, x, e) in enumerate(xs): who(F, ch, x, YF, dict(face=0, expr=e), a=fade_in(F.u, .2 + k * .3))
    who(F, POPPY, 1500, YF, dict(face=0, expr="angry", la=CROSS, ra=CROSS), a=pop(F, "c05_n2", "Poppy,"))
    c = F.screen(); tag(c, 1500 * 1.35 - 1200 * 1.35 + W / 2, 260, "REFUSES TO STAY HOME", "f07aa8", pop(F, "c05_n2", "refuses"), 30)


# ================================================================ c05_n3 building Sir Beeps
@S("c05_n3")
def e06_motors(F):
    """Gus pulls an old motor out of a trash bin with both hands, beaming"""
    c = F.set("garage", (1200, 860, 1.8))
    trash_bin(c, 1440, YF, 1.2)
    q = ease(clamp(F.u / 1.2)); my = lerp(YF - 250, YF - 330, q)
    r = F.ch(GUS, 1290, YF, dict(face=1, expr="happy", la_to=(1350, my), ra_to=(1400, my))); tag_over(F, r, 210)
    motor(c, 1375, my, 1.0)


@S("c05_n3", "Nia")
def e07_code(F):
    """Nia types code on a laptop at the workbench, lines scrolling"""
    c = F.set("garage", (1200, 860, 1.9))
    c.new_path(); rrect(c, 1000, YF - 230, 520, 22, 6); fill(c, C("8a6a4a")); c.rectangle(1020, YF - 210, 20, 210); fill(c, C("6a4a2a")); c.rectangle(1480, YF - 210, 20, 210); fill(c, C("6a4a2a"))
    laptop(c, 1300, YF - 230, 1.2, F.t, f=-1)
    r = F.ch(NIA, 1120, YF, dict(face=1, expr="determined", la_to=(1240 + 10 * math.sin(F.t * 16), YF - 240), ra_to=(1290 + 10 * math.sin(F.t * 13), YF - 240))); tag_over(F, r, 181)


@S("c05_n3", "Poppy")
def e08_poppy_name(F):
    """Poppy paints SIR BEEPS on the robot's chest"""
    c = F.set("garage", (1250, 900, 2.0))
    sir_beeps(c, 1380, YF, 1., F.t, flag=False)
    r = F.ch(POPPY, 1200, YF, dict(face=1, expr="happy", ra_to=(1330 + 20 * math.sin(F.t * 5), YF - 112))); tag_over(F, r, 140)
    c = F.screen(); big_word(c, 1300, 260, "SIR BEEPS", "f2c230", pop(F, "c05_n3", "Sir"), size=90)


@S("c05_n3", "you,")
def e09_idea(F):
    """Leo holds up a black rubber pad — light bulb — the thing they all missed"""
    c = F.set("garage", cuq(1200, z=2.3))
    r = F.ch(LEO, 1200, YF, dict(face=0, expr="happy", ra_to=(1300, YF - 330), la=DOWN)); tag_over(F, r, "?")
    rubber_pad(c, *r["hands"]["ra"], 1.4)
    bulb(c, 1040, YF - 420, 1., fade_in(F.u, lt(F, "c05_n3", "miss.") - .3 if lt(F, "c05_n3", "miss.") > .3 else .2))
    c = F.screen(); tag(c, 1450, 300, "RUBBER FEET", GREEN, fade_in(F.u, .6), 36)


# ================================================================ c05_n4 contest day
@S("c05_n4")
def e10_rival(F):
    """the arena: St. Argent's chrome robot glides perfectly; Sir Beeps waits at the start"""
    c = F.set("contest_hall", (1250, 900, 1.5))
    rival_robot(c, 900 + 300 * F.p, YF, .9, F.t, 0, f=1)
    sir_beeps(c, 1700, YF, .8, F.t, f=-1)
    c = F.screen(); tag(c, 560, 220, "ST. ARGENT", "c4ccd8", 1, 32); tag(c, 1450, 220, "SIR BEEPS", "f2c230", 1, 32)


@S("c05_n4", "until")
def e11_slip(F):
    """a water bottle tips over, a puddle spreads — the chrome robot slips and crashes"""
    c = F.set("contest_hall", (1250, 900, 1.6))
    puddle(c, 1250, YF + 10, 120 + 160 * ramp(F.u, 0, .6), F.t)
    c.save(); c.translate(1420, YF); c.rotate(-1.4 * ramp(F.u, 0, .3)); c.new_path(); rrect(c, -18, -90, 36, 90, 10); fill(c, C("8ad8ff"), .8); c.rectangle(-10, -104, 20, 16); fill(c, C("3a6ad8")); c.restore()
    s_ = ramp(F.u, .6, 1.3); rival_robot(c, 1180 + 60 * s_, YF, .9, F.t, s_, f=1)
    if s_ >= 1: debris(c, 1300, YF - 40, F.t - F.u, F.u - F.u + 1.3, n=10, seed=2)
    shake(F, 8, 1.2, 1.6)
    c = F.screen(); tag(c, 1400, 240, "WET FLOOR", "8ad8ff", fade_in(F.u, .3), 34)


@S("c05_n4", "Sir")
def e12_beeps_walk(F):
    """Sir Beeps steps straight through the puddle on its rubber feet — no slip"""
    c = F.set("contest_hall", (1250, 900, 1.6))
    puddle(c, 1250, YF + 10, 280, F.t)
    rival_robot(c, 1240, YF, .9, F.t, 1., f=1)
    sir_beeps(c, 1820 - 420 * F.p, YF + 6, .8, F.t, move=1, f=-1)
    c = F.screen(); tag(c, 1400, 240, "RUBBER FEET: NO SLIP", GREEN, fade_in(F.u, .3), 34)


@S("c05_n4", "win,")
def e13_win(F):
    """the team jumps, confetti, the gold trophy over Sir Beeps"""
    c = F.set("contest_hall", (1200, 840, 1.4))
    sir_beeps(c, 1200, YF, .8, F.t)
    for k, (ch, x) in enumerate(((LEO, 780), (NIA, 960), (GUS, 1440), (POPPY, 1620))):
        b = -abs(math.sin(F.t * 7 + k)) * 30; who(F, ch, x, YF, dict(face=0, expr="happy", la=(2.6, .3), ra=(2.6, .3), bob=b))
    trophy(c, 1200, YF - 300, 1., 1)
    for k in range(40):
        rr = random.Random(k); x = rr.uniform(400, 2000); y = (rr.uniform(0, 900) + F.u * 300) % 900 + 200
        c.rectangle(x, y, 10, 16); fill(c, C(rr.choice(["f2c230", "4aff7a", "f07aa8", "8ad8ff"])))


@S("c05_n4", "Nia")
def e14_mic(F):
    """Nia at the microphone in front of five hundred people"""
    c = F.set("contest_hall", (1200, 800, 1.9))
    r = F.ch(NIA, 1200, YF, dict(face=1, expr="happy", ra_to=(1280, YF - 290))); tag_over(F, r, 181)
    mic_stand(c, 1300, YF, 280)
    c = F.screen(); tag(c, 1500, 220, "500 PEOPLE", "ffffff", fade_in(F.u, .4), 34)


# ================================================================ c05_n5 the man in white
@S("c05_n5")
def e15_vance_notes(F):
    """the last row, half in shadow: Vance writes in a notebook, the green 300 glowing"""
    c = F.set("contest_hall", (500, 470, 2.2), (520, 470, 2.4))
    c.rectangle(0, 650, 1000, 30); fill(c, C("2a2a44")); c.new_path(); rrect(c, 250, 660 - .2 * 360 - 6, 560, 16, 5); fill(c, C("4a4a6a"))
    for lx in (280, 760): c.rectangle(lx, 660 - .2 * 360 + 10, 14, .2 * 360 - 10); fill(c, C("3a3a50"))
    r = F.ch(VANCE, 520, 660, dict(face=1, sit=1, expr="smug", la_to=(580, 500), ra_to=(600, 520)), h=360)
    hx, hy = r["hands"]["la"]; c.new_path(); rrect(c, hx - 30, hy - 40, 66, 80, 6); fill(c, C("f4f0e4"))
    tag_over(F, r, 300)
    tint(F, (0, 0, .05), .25)


# ================================================================ c06_n1 storm → blackout
@S("c06_n1")
def f01_storm(F):
    """night storm: lightning strikes the power station towers"""
    c = F.set("city_lit", (1200, 640, 1.0), (1200, 620, 1.08))
    lit = F.u < lt(F, "c06_n1", "fails,")
    if not lit: c.set_source_surface(bake(SETS["city_dark"]), 0, 0); c.paint()
    t0 = lt(F, "c06_n1", "fails,") - .2
    for px in (1380, 1620):
        line(c, [(px - 60, 1080), (px, 640), (px + 60, 1080)], C("10121a"), 10); line(c, [(px - 70, 700), (px + 70, 700)], C("10121a"), 8)
    line(c, [(1380, 650), (1620, 650)], C("10121a"), 3)
    if F.p < .9 and int(F.t * 7) % 3 != 2: lightning(c, 1420, 0, 1500, 650, seed=3 + int(F.t * 10), a=1., w=14)
    rain_fx(c, F.t, 260, 2, .45); flash(F, t0, .2)
    c = F.screen(); stamp(c, "ONE WEEK LATER", fade_in(F.u, .2), "8ad8ff")


@S("c06_n1", "black.")
def f02_dark_city(F):
    """the whole skyline goes black, block by block from right to left"""
    c = F.set("city_dark", (1200, 640, 1.08))
    q = ramp(F.u, 0, F.D * .6)
    c.save(); c.rectangle(0, 0, 2400 * (1 - q), 1350); c.clip(); c.set_source_surface(bake(SETS["city_lit"]), 0, 0); c.paint(); c.restore()
    rain_fx(c, F.t, 260, 2, .45)
    c = F.screen(); big_word(c, W / 2, 260, "BLACKOUT", "ffffff", fade_in(F.u, .7), size=130)


@S("c06_n1", "Hospitals")
def f03_hospital(F):
    """hospital ward on red emergency lights; a nurse with a torch"""
    c = F.set("hospital", (1200, 820, 1.4))
    hospital_bed(c, 1350, 1950, YF)
    tint(F, (.6, 0, 0), .35 + .12 * math.sin(F.t * 6)); tint(F, (0, 0, .05), .3)
    r = F.ch(extra(150), 1100, YF, dict(face=1, expr="worried", ra=(1.4, 0)))
    flashlight(c, r["hands"]["ra"][0], r["hands"]["ra"][1], 1700, 900, 160, .7)
    c = F.screen(); tag(c, 300, 200, "EMERGENCY POWER", RED, 1, 34)


@S("c06_n1", "traffic")
def f04_traffic(F):
    """crossing in the rain: traffic lights dead, cars nose to nose, horns"""
    c = F.set("street_night", (1200, 860, 1.25))
    traffic_light(c, 700, 1060, on=False); traffic_light(c, 1700, 1060, on=False)
    car(c, 1000, 1200, 1.0, 1, "c84a3a", F.t); car(c, 1420, 1200, 1.0, -1, "3a6ad8", F.t)
    rain_fx(c, F.t, 220, 3, .4)
    c = F.screen(); tag(c, 1200 * 0 + 960, 220, "TRAFFIC LIGHTS: DEAD", RED, fade_in(F.u, .3), 34)


@S("c06_n1", "forty")
def f05_stadium(F):
    """40,000 fans in a black stadium, only phone torches"""
    c = F.set("stadium_dark", (1200, 600, 1.05), (1200, 560, 1.15))
    c = F.screen(); panel(c, 1300, 140, [("TRAPPED", counter_val(F.u, 0, 1.4, 0, 40000), "ff5a5a")], 520, fade_in(F.u, .2))


# ================================================================ c06_n2 control room, mayor 85, engineer 152
@S("c06_n2")
def f06_control(F):
    """control room: the mayor shouts orders, red alarms; techs scramble"""
    c = F.set("control_room", (1200, 820, 1.25))
    tint(F, (.6, 0, 0), .12 + .08 * math.sin(F.t * 7))
    for k, x in enumerate((600, 1700)): crowd_tags(F, [x], YF, seed=160 + k, faces=[0], expr="worried")
    r = who(F, MAYOR, 1200, YF, dict(face=0, expr="angry", ra=(2.0, .6), la=DOWN), a=pop(F, "c06_n2", "eighty-five."))
    c = F.screen(); name_card(c, 90, 150, "THE MAYOR", "IN CHARGE TONIGHT", "ffd23a", fade_in(F.u, .3))


@S("c06_n2", "chief")
def f07_engineer(F):
    """at the edge of the room the chief engineer holds up a plan; nobody looks — green 152"""
    c = F.set("control_room", (1500, 840, 1.8))
    r = who(F, ENG, 1600, YF, dict(face=-1, expr="worried", ra_to=(1500, YF - 240), la_to=(1520, YF - 210)), a=pop(F, "c06_n2", "one-fifty-two."))
    tablet(c, r["hands"]["ra"], 1., F.t, ["1. HOSPITALS", "2. WATER", "3. STADIUM", "4. HOMES"])
    who(F, MAYOR, 1160, YF, dict(face=-1, expr="angry", ra=(1.6, .4)))
    c = F.screen(); name_card(c, 1240, 150, "CHIEF ENGINEER", "NOBODY LISTENS TO HIM", "4aff7a", fade_in(F.u, .3))


@S("c06_mayor1")
def f08_mayor_shout(F):
    """close-up: the mayor yells, fist up, alarms flashing"""
    c = F.set("control_room", cuq(1200, z=2.4))
    who(F, MAYOR, 1200, YF, dict(face=0, expr="angry", ra=(2.5, .4), la=(1.6, .3)))
    tint(F, (.7, 0, 0), .14 + .1 * math.sin(F.t * 9)); shake(F, 3)
    c = F.screen(); big_word(c, 1450, 300, "ALL AT ONCE!", RED, pop(F, "c06_mayor1", "once!"), size=80)


# ================================================================ c06_leo1 "not at once!"
@S("c06_leo1")
def f09_leo_steps(F):
    """Leo bursts in with Nia and Gus behind him, hand up"""
    c = F.set("control_room", (1180, 840, 1.5))
    rl, x = wk(F, LEO, 820, 1080, 0, .8, v="?", expr="determined", ra=(2.4, .3) if F.u > .8 else (0, 0))
    who(F, NIA, 800, YF, dict(face=1, expr="determined")); who(F, GUS, 640, YF, dict(face=1, expr="determined"))
    who(F, MAYOR, 1500, YF, dict(face=-1, expr="shock"))


@S("c06_leo1", "Listen")
def f10_point(F):
    """Leo points at the engineer: LISTEN TO HIM"""
    c = F.set("control_room", (1300, 840, 1.55))
    who(F, LEO, 1000, YF, dict(face=1, expr="determined", ra=(1.5, 0)))
    who(F, ENG, 1320, YF, dict(face=-1, expr="shock"))
    who(F, MAYOR, 1650, YF, dict(face=-1, expr="worried"))
    c = F.screen(); tag(c, W / 2, 140, "HE'S BEEN RIGHT ALL NIGHT", GREEN, pop(F, "c06_leo1", "right"), 36)


# ================================================================ c06_n3 the city lights up
@S("c06_n3")
def f11_nod(F):
    """the engineer looks at Leo — and nods"""
    c = F.set("control_room", (1400, 800, 2.0))
    who(F, ENG, 1500, YF, dict(face=-1, expr="determined", bob=8 * pulse(F.u, 1.2, .3)))
    who(F, LEO, 1220, YF, dict(face=1, expr="happy"))


@S("c06_n3", "Gus")
def f12_generator(F):
    """Gus yanks the cord of the old generator; it coughs and roars to life"""
    c = F.set("basement", (1250, 860, 1.6))
    on = ramp(F.u, .8, 1.2); generator(c, 1400, YF, F.t, on)
    pull = pulse(F.u, .5, .4); r = F.ch(GUS, 1050, YF, dict(face=1, expr="determined", lean=-.15 * pull, ra_to=(1180 - 120 * pull, YF - 200), la_to=(1150 - 120 * pull, YF - 190)))
    line(c, [r["hands"]["ra"], (1210, YF - 150)], C("2a2a30"), 4); tag_over(F, r, 210)
    c = F.screen(); tag(c, 1450, 220, "VROOOM", "4aff7a", fade_in(F.u, 1.1), 36)


@S("c06_n3", "Nia")
def f13_order(F):
    """Nia's tablet: the switch-on order, block by block — checks fill in"""
    c = F.dark((.04, .05, .1))
    c.new_path(); rrect(c, 520, 80, 880, 820, 40); fill(c, C("1a1e2a")); c.new_path(); rrect(c, 550, 110, 820, 760, 24); fill(c, C("0e1830"))
    font(c, 44); text(c, "SWITCH-ON ORDER", 600, 190, C("8ad8ff"))
    rows = ["HOSPITALS", "WATER PUMPS", "TRAFFIC", "BLOCKS 1-4", "BLOCKS 5-9", "STADIUM"]
    for k, rw in enumerate(rows):
        y = 280 + k * 100; font(c, 38); text(c, f"{k + 1}. {rw}", 620, y, (1, 1, 1))
        if F.u > .4 + k * .35: font(c, 44); text(c, "OK", 1260, y, C("4aff7a"))
    c = F.screen(); name_card(c, 1460, 200, "NIA", "DOES THE MATH", "4aff7a", 1)


@S("c06_n3", "Block")
def f14_lights_up(F):
    """skyline lights up block by block, left to right"""
    c = F.set("city_dark", (1200, 640, 1.0), (1200, 600, 1.1))
    q = ramp(F.u, .1, F.D * .9)
    for k in range(10):
        if q * 10 > k: c.save(); c.rectangle(k * 240, 0, 240, 1350); c.clip(); c.set_source_surface(bake(SETS["city_lit"]), 0, 0); c.paint(); c.restore()


@S("c06_n3", "stadium")
def f15_cheer(F):
    """stadium floodlights blaze on; 40,000 fans cheer"""
    c = F.set("stadium_lit", (1200, 600, 1.05), (1200, 620, 1.12))
    flash(F, .1, .3)
    c = F.screen(); big_word(c, W / 2, 260, "LIGHTS ON", "ffd23a", fade_in(F.u, .3), size=120)


# ================================================================ c06_news1 Dark Night Team
@S("c06_news1")
def f16_news(F):
    """TV news: anchor + photo of the four heroes — THE DARK NIGHT TEAM"""
    def cast_(c_):
        r = draw_char(c_, NEWS, 900, 1120, 400, dict(face=0, expr="happy", mouth="open" if int(F.t * 8) % 2 else None), F.t); iq_tag(c_, r["head"][0], r["top"] - 14, 117, F.t)
        c_.new_path(); rrect(c_, 1300, 640, 560, 340, 10); fill(c_, C("f4f4f4"))
        mini_scene(c_, 1310, 650, 540, 320, "control_room", lambda cc: [draw_char(cc, ch, x, 1120, None, dict(face=0, expr="happy"), F.t) for ch, x in ((LEO, 900), (NIA, 1100), (POPPY, 1300), (GUS, 1500))], (1200, 900, 1.6))
    news(F, "tv_studio", cast_, "KIDS + JANITOR SAVE THE CITY", "Mayor: \"the Dark Night Team\"", cam=(1150, 860, 1.5))


@S("c06_news1", "mayor")
def f17_team_title(F):
    """the four stand on the control-room steps at dawn; big title THE DARK NIGHT TEAM"""
    c = F.set("control_room", (1200, 820, 1.35))
    for k, (ch, x) in enumerate(((LEO, 860), (NIA, 1060), (POPPY, 1260), (GUS, 1460))): who(F, ch, x, YF, dict(face=0, expr="happy"))
    c = F.screen(); big_word(c, W / 2, 200, "THE DARK NIGHT TEAM", "f2c230", fade_in(F.u, .3), size=96)
