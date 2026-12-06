"""seeiq c10–c11: World Score Day live — Gus in the broadcast room, Nia's live update, Dex's number climbs, Vance's falls
→ ending: the question mark is unfinished → Poppy sees countdown timers (Part 2 hook) → CTA."""
from kit import *
from sh_a import geo


def stage_screen(F_, c, num_fn=None):
    """the stage's big screen: WORLD SCORE DAY + optional live number readout"""
    def d(c_, x, y, w, h):
        c_.set_source_rgb(*C("12203a")); c_.paint(); vance_logo(c_, x + 130, y + 110, 1.4)
        font(c_, 50); text(c_, "WORLD SCORE DAY", x + 240, y + 130, (1, 1, 1))
        if num_fn: num_fn(c_, x, y, w, h)
    big_screen(c, 1200, 400, 1320, 600, d)


def puzzle_board(c, x, yf, t=0., solved=0.):
    """easel with a 4x4 sliding-tile puzzle; tiles drift into order as solved → 1"""
    line(c, [(x - 160, yf), (x - 60, yf - 560)], C("6a4a2a"), 14); line(c, [(x + 160, yf), (x + 60, yf - 560)], C("6a4a2a"), 14)
    c.new_path(); rrect(c, x - 200, yf - 580, 400, 400, 14); fill(c, C("1a1e2a"))
    rr = random.Random(5); order = list(range(15)); rr.shuffle(order)
    for k in range(15):
        tgt = k; src = order[k]; q = ease(clamp(solved * 1.2 - k * .015))
        gx = lerp(src % 4, tgt % 4, q); gy = lerp(src // 4, tgt // 4, q)
        tx, ty = x - 190 + gx * 96, yf - 570 + gy * 96
        c.new_path(); rrect(c, tx + 4, ty + 4, 88, 88, 10); fill(c, mix(C("3a6ad8"), C("4aff7a"), q))
        font(c, 34); text(c, str(k + 1), tx + 48 - tw(c, str(k + 1)) / 2, ty + 60, (1, 1, 1))


# ================================================================ c10_n1 World Score Day
@S("c10_n1")
def j01_tower(F):
    """the tower lit up like a rocket; LIVE viewer counter racing to 2 billion"""
    c = F.set("tower_ext", (1200, 640, 1.0), (1200, 560, 1.15))
    for k in range(5): glow(c, 1200 + 400 * math.sin(F.t * .7 + k), 120 + 60 * k, 140, "8ad8ff", .18)
    c = F.screen(); stamp(c, "WORLD SCORE DAY", fade_in(F.u, .2), "8ad8ff")
    panel(c, 1300, 140, [("VIEWERS", counter_val(F.u, 0, 2.5, 0, 2000000000), "ff5a5a")], 560, fade_in(F.u, .4))


@S("c10_n1", "plan,")
def j02_team_walk(F):
    """the team walks toward the tower in a line: Gus, Nia, Poppy, Dex, Leo"""
    c = F.set("plaza", (1200, 820, 1.12), (1350, 820, 1.12))
    big_screen(c, 1200, 400, 1080, 520, lambda c_, x, y, w, h: (c_.set_source_rgb(*C("12203a")), c_.paint(), vance_logo(c_, x + w / 2, y + h / 2, 3.)))
    for k, (ch, x0) in enumerate(((LEO, 1100), (DEX, 920), (POPPY, 760), (NIA, 620), (GUS, 470))):
        r, x = wk(F, ch, x0, x0 + 600, 0, F.D, expr="determined")


# ================================================================ c10_n2 Gus walks in with his mop
@S("c10_n2")
def j03_service_door(F):
    """service door: Gus pushes his mop bucket past a bored guard who doesn't look up"""
    c = F.set("broadcast", (900, 840, 1.5))
    c.new_path(); rrect(c, 520, 600, 240, 480, 8); fill(c, C("3a4256")); _sign_ = "STAFF ONLY"; font(c, 24); text(c, _sign_, 640 - tw(c, _sign_) / 2, 800, C("ffd23a"))
    glow(c, 1250, YF - 260, 320, "ffe0a0", .3)
    who(F, GUARD, 1250, YF, dict(face=-1, expr="bored", look=(0, .7), ra_to=(1200, YF - 220)))
    x, d = walk_x(F, 600, 1050, 0, F.D * .8)
    r = F.ch(GUS, x, YF, walk_pose(d, 1, GUS.h, la_to=(x + 60, YF - 260), ra_to=(x + 70, YF - 200), expr="neutral")); tag_over(F, r, 210)
    line(c, [(x + 40, YF - 300), (x + 130, YF - 10)], C("c8a060"), 8); c.new_path(); ell(c, x + 135, YF - 4, 50, 12); fill(c, C("d8d8d8"))
    c.new_path(); rrect(c, x + 150, YF - 110, 110, 110, 10); fill(c, C("e8c040"))
    c = F.screen(); tag(c, 960, 110, "NOBODY LOOKS TWICE", "ffffff", fade_in(F.u, .5), 32)


@S("c10_n2", "Ten")
def j04_cables(F):
    """broadcast room: Gus splices two cables, sparks, the monitor wall flickers"""
    c = F.set("broadcast", (1500, 820, 1.6))
    r = F.ch(GUS, 1500, YF, dict(face=-1, expr="determined", la_to=(1380, YF - 300), ra_to=(1420, YF - 290))); tag_over(F, r, 210)
    line(c, [(1100, 700), (1380, YF - 300)], C("c83a2a"), 7); line(c, [(1100, 760), (1420, YF - 290)], C("3a6ad8"), 7)
    if int(F.t * 5) % 3 == 0: glow(c, 1400, YF - 296, 50, "fff0a0", .8)
    c = F.screen(); stamp(c, "BROADCAST ROOM", fade_in(F.u, .2), "8ad8ff")
    tag(c, 560, 300, "WIRED IT 30 YEARS AGO", GREEN, pop(F, "c10_n2", "thirty"), 30)


# ================================================================ c10_n3 Nia's code makes the glasses live
@S("c10_n3")
def j05_upload(F):
    """Nia types in the broadcast room; a bar fills: UPLOADING TO 2,000,000,000 GLASSES"""
    c = F.set("broadcast", (1700, 840, 1.6))
    laptop(c, 1800, YF - 300, 1.2, F.t, f=-1)
    c.new_path(); rrect(c, 1600, YF - 300, 420, 22, 6); fill(c, C("3a4256"))
    r = F.ch(NIA, 1600, YF, dict(face=1, expr="determined", la_to=(1720 + 8 * math.sin(F.t * 15), YF - 310), ra_to=(1770 + 8 * math.sin(F.t * 13), YF - 310))); tag_over(F, r, 181)
    c = F.screen(); q = ramp(F.u, .3, F.D * .9)
    c.new_path(); rrect(c, 300, 180, 1320, 70, 20); c.set_source_rgba(.05, .07, .15, .85); c.fill()
    c.new_path(); rrect(c, 310, 190, 1300 * q, 50, 16); fill(c, C("4aff7a"))
    font(c, 30); s_ = f"UPLOADING TO 2,000,000,000 GLASSES  {int(q * 100)}%"; text(c, s_, 960 - tw(c, s_) / 2, 228, (1, 1, 1))


@S("c10_n3", "For")
def j06_live_mode(F):
    """inside a lens: the tag switches from STATIC to LIVE and starts ticking"""
    c = F.dark((.03, .05, .09))
    for sd in (-1, 1): c.new_path(); rrect(c, W / 2 + sd * 470 - 430, 120, 860, 760, 200); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.stroke()
    r = draw_char(c, extra(240), W / 2, 1200, 900, dict(face=0, expr="happy"), F.t)
    v = 100 + int(3 * math.sin(F.t * 2.3)); iq_tag(c, r["head"][0], r["top"] - 30, v, F.t, 1, 1.8)
    tag(c, 330, 560, "STATIC" if F.u < .7 else "LIVE · REAL-TIME", QC if F.u < .7 else GREEN, 1, 40)


# ================================================================ c10_vance3 "your number is your destiny"
@S("c10_vance3")
def j07_destiny(F):
    """Vance at center stage, arms wide, the giant screen behind him"""
    c = F.set("tower_stage", (1200, 760, 1.3))
    stage_screen(F, c)
    rv = who(F, VANCE, 1200, YF, dict(face=0, expr="smug", la=(2.0, .4), ra=(2.0, .4)), glasses=True)
    c = F.screen(); big_word(c, W / 2, 130, "IT NEVER CHANGES", "ffffff", pop(F, "c10_vance3", "never"), size=80)


# ================================================================ c10_n4 Dex volunteers
@S("c10_n4")
def j08_volunteer(F):
    """Vance points into the audience — Dex walks up the steps onto the stage"""
    c = F.set("tower_stage", (1250, 860, 1.4))
    stage_screen(F, c)
    who(F, VANCE, 1450, YF, dict(face=-1, expr="happy", ra=(1.5, .2)), glasses=True)
    for k in range(3): c.new_path(); rrect(c, 620 - k * 60, YF - 30 * (k + 1) + 30, 200, 30 * (k + 1), 4); fill(c, C("c8ccd8"))
    wk(F, DEX, 500, 1100, .3, F.D, expr="determined")
    crowd_tags(F, list(range(400, 2200, 240)), 1330, seed=275, faces=[0], expr="neutral", glasses=1., h=360)


@S("c10_n4", "smiles,")
def j09_puzzle(F):
    """Vance wheels out a sliding-tile puzzle on an easel and smirks at Dex's red 72"""
    c = F.set("tower_stage", (1250, 860, 1.5))
    stage_screen(F, c)
    puzzle_board(c, 1250, YF, F.t, 0)
    who(F, VANCE, 1600, YF, dict(face=-1, expr="smug", ra=(1.4, .3)), glasses=True)
    who(F, DEX, 900, YF, dict(face=1, expr="worried"))
    c = F.screen(); tag(c, 1560, 880, "\"IMPOSSIBLE FOR A 72\"", RED, fade_in(F.u, .6), 40)


# ================================================================ c10_n5 Dex's number climbs live
@S("c10_n5")
def j10_think(F):
    """Dex breathes, then slides the tiles — Nia's tricks; the tiles start falling into order"""
    c = F.set("tower_stage", (1150, 820, 1.8))
    sv = ramp(F.u, .8, F.D); puzzle_board(c, 1250, YF, F.t, sv * .4)
    r = F.ch(DEX, 960, YF, dict(face=1, expr="determined", ra_to=(1100 + 40 * math.sin(F.t * 3), YF - 470 + 30 * math.sin(F.t * 2)))); tag_over(F, r, 72)
    if F.u < .8: sweat(c, r["head"][0] + 40, r["head"][1] - 30, F.t)


@S("c10_n5", "as")
def j11_climb(F):
    """the tag over Dex climbs: 72 → 80 → 90 → 94, turning from red to yellow"""
    c = F.set("tower_stage", (1100, 800, 2.0))
    t0 = lt(F, "c10_n5", "Seventy-two."); t1 = lt(F, "c10_n5", "Ninety-four.")
    v = int(counter_val(F.u, t0, t1 + .2, 72, 94).replace(",", ""))
    puzzle_board(c, 1250, YF, F.t, .4 + .6 * ramp(F.u, 0, t1 + .3))
    r = F.ch(DEX, 960, YF, dict(face=1, expr="happy" if v > 90 else "determined", ra_to=(1120, YF - 440))); tag_over(F, r, v, s=1.3)
    c = F.screen(); tag(c, 520, 260, f"+{v - 72}", GREEN, fade_in(F.u, t0), 54)


@S("c10_n5", "Two")
def j12_world_watch(F):
    """split: a family in front of their TV / a plaza crowd in glasses — all watching the number move"""
    def fam(c_):
        c_.new_path(); rrect(c_, 850, 940, 700, 200, 40); fill(c_, C("7a4a3a"))
        for k, (x, v) in enumerate(((1000, 103), (1200, 96), (1400, 127))):
            r = draw_char(c_, extra(250 + k, 330), x, 1120, 330, dict(face=0, sit=1, expr="shock", look=(0, -.3)), F.t); score_glasses(c_, r); iq_tag(c_, r["head"][0], r["top"] - 14, v, F.t, 1, .8)
    def crowd(c_):
        for k, x in enumerate(range(800, 1700, 150)):
            r = draw_char(c_, extra(260 + k, 330), x, 1120, 330, dict(face=0, expr="shock", look=(0, -1)), F.t); score_glasses(c_, r); iq_tag(c_, r["head"][0], r["top"] - 14, ext_iq(260 + k), F.t, 1, .8)
    def fam2(c_):
        fam(c_); c_.new_path(); rrect(c_, 960, 1180, 480, 200, 10); fill(c_, C("15151a")); glow(c_, 1200, 1170, 260, "8ad8ff", .35)
    split(F, ("living_room", (1200, 900, 1.2), fam2), ("plaza", (1200, 900, 1.0), crowd))
    c = F.screen(); tag(c, W / 2, 120, "2,000,000,000 WATCHING", "ffffff", 1, 40)


# ================================================================ c10_n6 Vance's number falls
@S("c10_n6")
def j13_vance_shake(F):
    """Vance sweats and stammers into the camera: THE SYSTEM IS BROKEN"""
    c = F.set("tower_stage", cuq(1300, z=2.3, h=402))
    rv = F.ch(VANCE, 1300, YF, dict(face=0, expr="worried", bob=3 * math.sin(F.t * 40), la=(1.2, .8), ra=(1.2, .8))); score_glasses(c, rv); tag_over(F, rv, 300, flick=1)
    sweat(c, rv["head"][0] + 50, rv["head"][1] - 40, F.t)
    c = F.screen(); tag(c, 440, 380, "\"THE SYSTEM IS BROKEN\"", "ff7a7a", pop(F, "c10_n6", "broken.", .1), 52)


@S("c10_n6", "with")
def j14_falling(F):
    """with every lie his number drops — 300 → 280 → 260 → 240, red LIE callouts pop around him"""
    c = F.set("tower_stage", cuq(1300, z=2.0, h=402))
    t0 = lt(F, "c10_n6", "Two-eighty."); t1 = lt(F, "c10_n6", "Two-forty.")
    v = int(counter_val(F.u, t0 - .4, t1 + .2, 300, 240).replace(",", ""))
    rv = F.ch(VANCE, 1300, YF, dict(face=0, expr="worried", bob=3 * math.sin(F.t * 40))); score_glasses(c, rv); tag_over(F, rv, v, s=1.3, flick=.5)
    c = F.screen()
    for k, (x, y) in enumerate(((520, 420), (1420, 360), (560, 640))): tag(c, x, y, "LIE", RED, fade_in(F.u, t0 - .4 + k * .7), 80)


@S("c10_n6", "Live.")
def j15_big_screen(F):
    """wide: the giant screen shows his falling number to the hall; the front row gasps"""
    c = F.set("tower_stage", (1200, 700, 1.15))
    stage_screen(F, c, lambda c_, x, y, w, h: iq_tag(c_, x + w / 2, y + h - 80, 240 - int(F.u * 3), F.t, 1, 3.5))
    who(F, VANCE, 1200, YF, dict(face=0, expr="shock"), glasses=True, v=240 - int(F.u * 3))
    crowd_tags(F, list(range(380, 2100, 245)), 1330, seed=270, faces=[0], expr="shock", glasses=1., h=360)


# ================================================================ c10_n7 he runs; the world wakes up
@S("c10_n7")
def j16_run(F):
    """Vance rips off his glasses, throws them down and runs off the stage"""
    c = F.set("tower_stage", (1200, 860, 1.4))
    stage_screen(F, c)
    t0 = .5
    if F.u < t0:
        who(F, VANCE, 1200, YF, dict(face=0, expr="angry", ra_to=(1240, YF - 360), la_to=(1160, YF - 360)), glasses=True, v=231)
    else:
        x, d = walk_x(F, 1200, 2300, t0, F.D * .8)
        r = F.ch(VANCE, x, YF, walk_pose(d, 1, VANCE.h, run=True, expr="shock")); tag_over(F, r, 231)
        glasses_product(c, 1150, YF - 10, .25, F.t)


@S("c10_n7", "all")
def j17_world(F):
    """city street: people take off their glasses, look at each other — numbers ticking up as they try things"""
    c = F.set("city_street", (1200, 860, 1.3))
    out = crowd_tags(F, [600, 820, 1040, 1360, 1580, 1800], 1110, seed=280, faces=[1, -1, 1, -1, 1, -1], expr="happy",
                     vals=lambda k: 80 + k * 9 + int(F.u * 2))
    c = F.screen(); big_word(c, W / 2, 120, "EVERY NUMBER CAN MOVE", GREEN, fade_in(F.u, .8), size=80)


# ================================================================ c11_n1 a week later
@S("c11_n1")
def k01_trash(F):
    """a trash bin overflowing with white ScoreGlasses; people walk by without them"""
    c = F.set("city_street", (1200, 860, 1.4))
    pedestrians(F, 1100, 6, seed=61)
    trash_bin(c, 1450, 1175, 1.3)
    for k in range(5):
        c.save(); c.translate(1400 + k * 25, 1175 - 260 - (k % 2) * 20); c.rotate(-.3 + k * .15); c.scale(.18, .18); glasses_product(c, 0, 0, 1., 0); c.restore()
    c = F.screen(); stamp(c, "ONE WEEK LATER", fade_in(F.u, .2), "ffd23a")


@S("c11_n1", "dad")
def k02_dad_back(F):
    """Dad back at his desk, everyone clapping him in"""
    c = F.set("office", (1200, 840, 1.45))
    table_between(F, 1150, 1500, YF)
    tag_over(F, sit_side(F, DADQ, 1560, YF, -1, p=dict(expr="happy"), hands_on=1500), 98)
    for k, x in enumerate((780, 980)):
        cl = 12 * abs(math.sin(F.t * 9 + k)); r = F.ch(extra(290 + k), x, YF, dict(face=1, expr="happy", la_to=(x + 60 - cl, YF - 240), ra_to=(x + 70 + cl, YF - 245))); tag_over(F, r, ext_iq(290 + k))


@S("c11_n1", "Gus")
def k03_gus_teach(F):
    """Gus at the blackboard drawing a rocket; kids' hands shoot up"""
    c = F.set("classroom", (1200, 820, 1.35))
    line(c, [(1150, YF), (1200, 820)], C("6a4a2a"), 12); line(c, [(1400, YF), (1350, 820)], C("6a4a2a"), 12)
    c.new_path(); rrect(c, 1120, 540, 310, 280, 10); fill(c, C("2a3a2e"))
    c.save(); c.translate(1300, 690); c.scale(.6, .6)
    c.new_path(); c.move_to(0, -150); c.line_to(40, -60); c.line_to(40, 120); c.line_to(-40, 120); c.line_to(-40, -60); c.close_path(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke(); c.restore()
    tag_over(F, F.ch(GUS, 1395, YF, dict(face=-1, expr="happy", ra_to=(1330, 720))), 210)
    for k, x in enumerate((700, 950)): tag_over(F, sit_desk(F, extra(300 + k), x, YF, p=dict(expr="happy", ra=(2.6, .3)), hands=False), ext_iq(300 + k))
    c = F.screen(); tag(c, 1500, 230, "ROCKET SCIENCE 101", GREEN, fade_in(F.u, .3), 32)


@S("c11_n1", "Nia")
def k04_club(F):
    """robotics club: Nia leads, Dex and kids build a new robot next to Sir Beeps"""
    c = F.set("garage", (1200, 860, 1.4))
    sir_beeps(c, 1500, YF, .8, F.t)
    c.new_path(); rrect(c, 1020, YF - 200, 260, 20, 6); fill(c, C("8a6a4a")); c.rectangle(1040, YF - 180, 16, 180); fill(c, C("6a4a2a")); c.rectangle(1244, YF - 180, 16, 180); fill(c, C("6a4a2a"))
    c.new_path(); rrect(c, 1080, YF - 330, 140, 130, 14); c.set_source_rgb(*C("8ad8ff")); c.set_line_width(5); c.stroke(); line(c, [(1100, YF - 300), (1200, YF - 240)], C("c83a2a"), 4)
    who(F, NIA, 1380, YF, dict(face=-1, expr="happy", ra=(1.5, .2)))
    who(F, DEX, 900, YF, dict(face=1, expr="happy", ra_to=(1060, YF - 240)), v=94)
    motor(c, 1075, YF - 240, .8)
    for k, x in enumerate((640, 760)): tag_over(F, F.ch(extra(310 + k, 300), x, YF, dict(face=1, expr="happy"), 300), ext_iq(310 + k))
    c = F.screen(); stamp(c, "ROBOTICS CLUB", fade_in(F.u, .2), "4aff7a")


# ================================================================ c11_n2 the mirror again
@S("c11_n2")
def k05_mirror(F):
    """the bathroom mirror again — still a question mark, and this time Leo smiles"""
    c = F.set("mirror_bath", (1200, 520, 1.6))
    mirror(c, 1200, 520, 640, 700)
    c.save(); c.new_path(); rrect(c, 880, 170, 640, 700, 22); c.clip()
    who(F, LEO, 1200, 1080, dict(face=0, expr="happy" if F.p > .55 else "neutral"), h=720); c.restore()


@S("c11_n2", "Your")
def k06_unfinished(F):
    """close on the '?' — it turns into 'NOT FINISHED'"""
    c = F.set("mirror_bath", (1200, 450, 2.3))
    mirror(c, 1200, 520, 640, 700)
    c.save(); c.new_path(); rrect(c, 880, 170, 640, 700, 22); c.clip()
    r = who(F, LEO, 1200, 1080, dict(face=0, expr="happy"), h=720, v=False); c.restore()
    q = fade_in(F.u, .6, .3); tag_over(F, r, "?", 1 - q); tag_over(F, r, "NOT FINISHED", q)


@S("c11_leo2")
def k07_leo_talk(F):
    """Leo, close, grinning at himself"""
    c = F.set("mirror_bath", (1200, 450, 2.3))
    mirror(c, 1200, 520, 640, 700)
    c.save(); c.new_path(); rrect(c, 880, 170, 640, 700, 22); c.clip()
    who(F, LEO, 1200, 1080, dict(face=0, expr="happy"), h=720); c.restore()


# ================================================================ c11_n3 Poppy finds the helmet
@S("c11_n3")
def k08_workshop(F):
    """night, Gus's workshop: Poppy tiptoes to a shelf where the old silver helmet sits"""
    c = F.set("garage", (1250, 900, 2.0))
    tint(F, (0, 0, .08), .3); glow(c, 1300, YF - 200, 380, "ffe8b0", .3)
    c.new_path(); rrect(c, 1350, YF - 420, 360, 18, 4); fill(c, C("6a4a2a"))
    helmet(c, 1520, YF - 440, 46, F.t, .1, broken=1)
    wk(F, POPPY, 1000, 1330, 0, F.D * .7, expr="happy")


@S("c11_n3", "puts")
def k09_poppy_helmet(F):
    """Poppy puts the helmet on — it hums, it sparks"""
    c = F.set("garage", cuq(1300, z=2.4, h=235))
    tint(F, (0, 0, .08), .3)
    r = F.ch(POPPY, 1300, YF, dict(face=0, expr="shock" if F.u > lt(F, "c11_n3", "sparks.") else "happy", la=(2.2, .7), ra=(2.2, .7)))
    sp = 1. if F.u > lt(F, "c11_n3", "sparks.") else 0
    helmet(c, *r["head"], r["R"], F.t, 1, spark=sp, broken=1); tag_over(F, r, 140)
    if sp: shake(F, 4)


@S("c11_poppy2")
def k10_timers(F):
    """Poppy's view: Leo and Gus in the doorway — over their heads, red countdown timers"""
    c = F.set("garage", (1200, 840, 1.5))
    tint(F, (0, 0, .08), .3)
    for ch, x, base in ((LEO, 1050, 3 * 3600 + 12 * 60 + 44), (GUS, 1350, 26 * 3600 + 5 * 60 + 9)):
        r = F.ch(ch, x, YF, dict(face=0, expr="neutral"))
        s_ = base - int(F.u); countdown_tag(c, r["head"][0], r["top"] - 14, f"{s_ // 3600:02d}:{s_ // 60 % 60:02d}:{s_ % 60:02d}", F.t)
    c = F.screen(); big_word(c, W / 2, 200, "PART 2?", RED, fade_in(F.u, F.D - 1.2), size=100)


# ================================================================ c11_n4 CTA
@S("c11_n4")
def k11_cta(F):
    """the whole team in daylight, numbers glowing — SEND THIS TO SOMEONE WHO THINKS THEY'RE NOT SMART"""
    c = F.set("school_gate", (1200, 840, 1.3))
    for ch, x in ((GUS, 760), (NIA, 960), (LEO, 1160), (POPPY, 1340), (DEX, 1520)):
        who(F, ch, x, YF, dict(face=0, expr="happy"), v=94 if ch is DEX else None)
    c = F.screen(); big_word(c, W / 2, 100, "SEND THIS TO SOMEONE", "ffffff", fade_in(F.u, .3), size=70)
    big_word(c, W / 2, 180, "WHO THINKS THEY'RE NOT SMART", "f2c230", fade_in(F.u, .6), size=60)
