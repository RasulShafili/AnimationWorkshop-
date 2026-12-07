"""strength c01–c03: cold open at the dam (day 25) → the birthday wish → days 1–4 (jar, arm wrestle, toothpaste, door handle, bed)."""
from skit import *
from slib import rewind
from sets import _clock

CRACK = [(1230, 300), (1190, 470), (1250, 640), (1180, 820), (1230, 1000), (1200, 1150)]


def dawn(F_, a=.12): tint(F_, (.95, .6, .35), a)


def flashback(F_): tint(F_, (.95, .8, .55), .16)


def _dam_water(F_, c, power=1., open_=1., t0=0.):
    crack(c, CRACK, 16, open_)
    if power > 0:
        jets(c, [CRACK[1], CRACK[2], CRACK[3], CRACK[4]], F_.t, power)
        for k, (x, y) in enumerate(CRACK[1:5]):                         # thick white fire-hose bursts
            for j in range(5):
                q = ((F_.t * 1.8 + j * .2 + k * .13) % 1)
                c.new_path(); c.arc(x + 40 + q * 260 * power, y + q * q * 300, (18 + 30 * q) * power, 0, 7); c.set_source_rgba(.92, .96, 1, .7 * (1 - q)); c.fill()
        mist(c, 1220, 1100, 900, 220, F_.t, .4 * power)


def _owen_lift(F_, x, y=YF, up=1., face=0, expr="determined", strain=1., h=None):
    """Owen with both arms raised (up 0→1); returns (r, hands-mid)"""
    a_ = lerp(.2, 2.95, ease(up)); p = dict(face=face, expr=expr, la=(a_, .1), ra=(a_, .1))
    r = owen(F_, x, y, p, h, strain=strain)
    hl, hr = r["hands"]["la"], r["hands"]["ra"]
    return r, ((hl[0] + hr[0]) / 2, min(hl[1], hr[1]))


# ================================================================ c01 cold open — the dam
@shot(None, 0, 0.)
def a01_dam(F):
    """dam at dawn, crack racing down the face, water bursting; '40,000,000 TONS'"""
    c = F.set("dam_face", (1200, 700, 1.0), (1220, 740, 1.12)); shake(F, 4)
    _dam_water(F, c, clamp(.3 + F.p), clamp(F.u / 1.5))
    concrete_chunks(c, 1220, 640, F.u, .4)
    dawn(F)
    c = F.screen(); big_word(c, W / 2, 190, "40,000,000 TONS", "8ad8ff", pop(F, "c01_n1", "forty"), 100)


@S("c01_n1", "right")
def a02_town(F):
    """the town below at dawn, everyone asleep, windows dark; the dam high above on the horizon"""
    c = F.set("town_dawn", (1200, 640, 1.1), (1200, 760, 1.25))
    for k, x in enumerate((420, 1100, 1780)):
        c.new_path(); c.arc(x, 380, 6, 0, 7)
    for x in (300, 700, 1300, 1900):                                   # sleeping z's from roofs
        F.c.save(); font(F.c, 40); text(F.c, "z", x + 30 * math.sin(F.t + x), 820 - (F.t * 30 + x) % 90, C("f4f4f4")); F.c.restore()
    dawn(F, .18)
    c = F.screen(); big_word(c, W / 2, 200, "12,000 PEOPLE", "ffe08a", pop(F, "c01_n1", "twelve"), 90)


@S("c01_n2", "Then")
def a03_fall(F):
    """something falls out of the sky: a small figure streaking down past the cliffs with speed lines"""
    c = F.set("dam_face", (600, 420, 1.3))
    y = lerp(-200, 520, ease(F.p) ** 2)
    r = owen(F, 420, y + 100, dict(face=1, expr="determined", la=(2.6, .3), ra=(2.4, .4), ll=(.4, 1.), rl=(-.2, .8)), 170)
    for k in range(8): line(c, [(380 + k * 12, y - 60 - k * 30), (380 + k * 12, y - 260 - k * 30)], (1, 1, 1, .5), 4)
    dawn(F)


@S("c01_n2", "lands")
def a04_land(F):
    """lands on the left ledge: crouch, shock ring, rocks jump, camera shakes"""
    c = F.set("dam_face", (480, 470, 1.9), (500, 470, 2.0)); shake(F, 16, 0, .7)
    q = clamp(F.u / .5)
    owen(F, 300, 560, dict(face=1, expr="determined", lean=.35 * (1 - q), ll=(.9 * (1 - q), 1.6 * (1 - q)), rl=(-.5 * (1 - q), 1.2 * (1 - q)),
                           la=(.9, .4), ra=(.9, .4), bob=30 * (1 - q)), 170)
    shock_ring(c, 300, 562, F.u, 0, .7, 500, a=.8)
    debris(c, 300, 560, F.u, 0, 22, col=(.6, .48, .35))
    dawn(F)


@S("c01_n2", "grabs")
def a05_grab(F):
    """rips a slab of cliff the size of a house out of the canyon wall and raises it overhead"""
    c = F.set("dam_face", (700, 520, 1.15))
    up = ease(clamp((F.u - .4) / 1.4))
    c.new_path(); c.move_to(60, 250); c.line_to(300, 170); c.line_to(500, 230); c.line_to(470, 520); c.line_to(90, 520); fill(c, C("3a2e24"), .8)   # hole left in the cliff
    r, hm = _owen_lift(F, 330, 560, up, 1, strain=1, h=170)
    rock_slab(c, hm[0] + 40 * (1 - up), lerp(380, hm[1] - 150, up), 520, 300, .1 * (1 - up))
    if F.u < .8: debris(c, 300, 380, F.u, 0, 20, col=(.6, .48, .35))
    dawn(F)
    c = F.screen(); big_word(c, 1300, 220, "SIZE OF A HOUSE", "ffe08a", pop(F, "c01_n2", "house,"), 80)


@S("c01_n2", "jams")
def a06_jam(F):
    """the slab flies into the crack; the water jets choke and spray"""
    c = F.set("dam_face", (1100, 700, 1.0)); shake(F, 10, .4, 1.2)
    q = ease(clamp(F.u / .6))
    _dam_water(F, c, 1 - .6 * clamp((F.u - .6) / .6), 1)
    rock_slab(c, lerp(380, 1215, q), lerp(260, 720, q), 520 - 180 * q, 300 - 70 * q, q * .6)
    if F.u > .55: splash(c, 1215, 720, F.u, .6, 1.6)
    owen(F, 300, 560, dict(face=1, expr="determined", la=(1.6, .1), ra=(1.5, .1), lean=.2), 170)
    dawn(F)


@S("c01_owen1")
def a07_hold(F):
    """close: Owen braced against the concrete, palms on the slab, spray in his face"""
    c = F.set("dam_face", (1120, 960, 2.0)); shake(F, 5)
    crack(c, CRACK, 16, 1)
    rock_slab(c, 1225, 1010, 260, 200, .5)
    jets(c, [(1190, 880), (1235, 1120)], F.t, .5)
    c.new_path(); ell(c, 1060, 1160, 200, 40); fill(c, C("6a5a4a"))                       # rocks at the foot of the dam
    owen(F, 1000, 1150, dict(face=1, expr="determined", la_to=(1100, 1000), ra_to=(1105, 1040), lean=.3, ll=(-.45, .25), rl=(.35, .15)), 250, strain=1)
    mist(c, 1200, 900, 400, 160, F.t, .2)
    dawn(F)


@S("c01_n3", "That")
def a08_you(F):
    """close-up, name card OWEN · 13"""
    c = F.set("dam_face", (440, 420, 2.4))
    r = owen(F, 330, 560, dict(face=1, expr="determined", la=(.4, .3), ra=(.5, .4)), 260)
    dawn(F)
    c = F.screen(); name_card(c, 1180, 300, "OWEN", "13 · that's you", a=fade_in(F.u, .3))


@S("c01_n3", "Twenty")
def a09_jar_fail(F):
    """flashback: skinny Owen red-faced, failing to open a pickle jar in the kitchen"""
    c = F.set("kitchen", cu(1200))
    wob = math.sin(F.t * 18) * .05
    r = owen(F, 1200, YF, dict(face=0, expr="worried", la_to=(1180, 960), ra_to=(1222, 905)), strain=.8)
    jar(c, 1200, 1000, .6, 0, wob)
    flashback(F)
    c = F.screen(); stamp(c, "25 DAYS AGO", col="ffd24a")


@S("c01_n3", "every")
def a10_midnight(F):
    """bedroom at night, clock 11:59 → 12:00, the counter doubles: DAY 1 → 2 → 4 … rolling"""
    c = F.set("bedroom_night", (1200, 640, 1.35))
    _clock(F.c, 1200, 500, 120, (0 if F.u > 1.1 else 11, 0 if F.u > 1.1 else 59))
    c = F.screen()
    n = min(25, int(max(0, F.u - 1.1) * 6))
    big_word(c, W / 2, 760, f"x{2 ** n:,}", "ff5a3a", 1, 150, 0)
    big_word(c, W / 2, 170, "EVERY MIDNIGHT", "ffe08a", fade_in(F.u, .2), 80)


@S("c01_n4", "So")
def a11_title(F):
    """title card: WHAT IF YOUR STRENGTH DOUBLED EVERY DAY? + a doubling bar chart that shoots off the top"""
    c = F.dark((.05, .06, .1))
    for k in range(30):
        hh = min(900, 8 * 1.32 ** k) * clamp((F.u - k * .06) / .3)
        c.new_path(); rrect(c, 200 + k * 50, 1000 - hh, 38, hh, 6); fill(c, C("e8402a") if k > 24 else C("4a6ad8"))
    big_word(c, W / 2, 230, "WHAT IF YOUR STRENGTH", "f4f4f4", fade_in(F.u, .1), 96, 0)
    big_word(c, W / 2, 370, "DOUBLED EVERY DAY?", "ffd24a", fade_in(F.u, .5), 120, 0)


@S("c01_n4", "Day", 2)
def a12_ladder(F):
    """day 1 vs day 30: tiny Owen with a jar vs Owen holding a mountain"""
    c = F.set("valley_hill", (1200, 720, 1.0))
    owen(F, 600, YF + 40, dict(face=1, expr="happy", ra_to=(680, 900)), 300)
    jar(c, 690, 905, .5, 30 * clamp(F.u * 2), .4)
    q = fade_in(F.u, lt(F, "c01_n4", "thirty,"), .4)
    if q > 0:
        r, hm = _owen_lift(F, 1700, YF + 40, 1, 0, "smug", 0)
        c.save(); c.translate(hm[0], hm[1] - 10); c.scale(q, q)
        c.new_path(); c.move_to(-420, 0); c.line_to(-60, -420); c.line_to(120, -300); c.line_to(420, 0); c.close_path(); fill(c, C("8a7a6a"))
        c.new_path(); c.move_to(-130, -340); c.line_to(-60, -420); c.line_to(40, -356); fill(c, C("f4f4f8")); c.restore()
    c = F.screen(); tag(c, 300, 330, "DAY 1 · x2", "c6ff4a", 1, 48)
    tag(c, 1240, 160, "DAY 30 · x1,073,741,824", "ff6a4a", q, 48)


@S("c01_n4", "Let's")
def a13_rewind(F):
    """rewind back to the start"""
    c = F.set("dam_face", (1200, 700, 1.0 + .4 * F.p))
    _dam_water(F, c, 1 - F.p, 1 - F.p)
    rewind(F, 1)
    c = F.screen(); big_word(c, W / 2, 540, "◀◀  DAY 0", "f4f4f4", fade_in(F.u, .1), 110, 0)


# ================================================================ c02 the wish
def _table(F_, x0=700, x1=1700):
    table_side(F_.c, x0, x1, YF, col="b08a5a")


@S("c02_n1", "Your")
def b01_party(F):
    """kitchen birthday: Owen behind the cake, Mom filming with her phone, Mia hiding a present behind her back"""
    c = F.set("kitchen", (1200, 760, 1.25))
    owen(F, 1300, YF, dict(face=0, expr="happy", la=DOWN, ra=DOWN))
    _table(F, 900, 1500); cake13(c, 1110, YF - .34 * 360, .6, 1, t=F.t)
    F.ch(MOM, 760, YF, dict(face=1, expr="happy", ra=(1.3, 1.2), la=(1.2, 1.4), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.3, rec=True)}))
    c.new_path(); rrect(c, 1650 + 30, YF - 190, 80, 70, 8); fill(c, C("4ab0e8")); line(c, [(1720, YF - 190), (1720, YF - 120)], C("e84a4a"), 8)
    r = F.ch(MIA, 1650, YF, dict(face=-1, expr="happy", la=(.5, -1.3), ra=(.5, -1.3)))
    c = F.screen(); name_card(c, 1460, 330, "MIA", "little sister · 7", a=fade_in(F.u, lt(F, "c02_n1", "Mia")))
    if F.u < lt(F, "c02_n1", "Mia"): stamp(c, "BIRTHDAY · 13", col="ffd24a")


@S("c02_mia1")
def b02_mia(F):
    """Mia close-up, bouncing: make a wish!"""
    c = F.set("kitchen", cuq(1650, 2.6, 235))
    F.ch(MIA, 1650, YF, dict(face=-1, expr="happy", bob=-abs(math.sin(F.t * 7)) * 12, la=(2.5, .4), ra=(2.3, .5)))


@S("c02_n2", "You")
def b03_jar(F):
    """insert: the stubborn pickle jar on the counter"""
    c = F.set("kitchen", (900, 600, 2.6))
    jar(c, 900, 690, 1.3)
    c = F.screen(); tag(c, 1180, 420, "UNOPENED SINCE 8 AM", "ffd24a", fade_in(F.u, .3))


@S("c02_n2", "while")
def b04_dadlaugh(F):
    """flashback: Dad laughing, then opening the jar with one twist; Owen embarrassed"""
    c = F.set("kitchen", (1200, 720, 1.5))
    q = clamp((F.u - .6) / .5)
    F.ch(DAD_HOME, 1380, YF, dict(face=-1, expr="happy", mouth="open", la_to=(1300, 960), ra_to=(1292, 905 - 30 * q)))
    jar(c, 1295, 1000, .6, 40 * q, q * 2)
    owen(F, 1000, YF, dict(face=1, expr="sad", la=DOWN, ra=DOWN))
    flashback(F)


@S("c02_n2", "close")
def b05_wish(F):
    """close: Owen's eyes shut over the candles, the wish written out"""
    c = F.set("kitchen", (1240, 840, 2.4))
    owen(F, 1300, YF, dict(face=0, expr="happy", blink=1, la=DOWN, ra=DOWN))
    _table(F, 900, 1500); cake13(c, 1150, YF - .34 * 360, .6, 1, t=F.t)
    c = F.screen(); big_word(c, W / 2, 200, "\"I WISH I WAS STRONGER\"", "ffe08a", fade_in(F.u, .4), 76, 0)


@S("c02_n2", "blow.")
def b06_blow(F):
    """all thirteen candles go out at once; Mom and Mia cheer"""
    c = F.set("kitchen", (1200, 800, 1.6))
    q = clamp(F.u / .4)
    owen(F, 1300, YF, dict(face=-1, expr="happy", mouth="open" if q < 1 else "small", lean=-.08, la=DOWN, ra=DOWN))
    _table(F, 900, 1500); cake13(c, 1110, YF - .34 * 360, .6, 1 - q, t=F.t)
    F.ch(MIA, 1560, YF, dict(face=-1, expr="happy", la=(2.6, .3), ra=(2.4, .3), bob=-abs(math.sin(F.t * 6)) * 10 * q))
    F.ch(MOM, 820, YF, dict(face=1, expr="happy", ra=(1.3, 1.2), la=(1.2, 1.4), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.3, rec=True)}))


@S("c02_n3", "At")
def b07_clock(F):
    """midnight: Owen asleep in bed, alarm clock 11:59 → 12:00, a faint pulse runs over him"""
    c = F.set("bedroom_night", (1150, 860, 1.7))
    in_bed(F, OWEN, 930, 985)
    _clock(F.c, 1400, 700, 70, (0 if F.u > 1.2 else 11, 0 if F.u > 1.2 else 59))
    if F.u > 1.2:
        q = clamp((F.u - 1.2) / .8); glow(F.c, 1050, 960, 300 * q, "ffd890", .35 * (1 - q))
    c = F.screen(); stamp(c, "12:00 AM")


@S("c02_n3", "But")
def b08_jarpop(F):
    """morning: one easy twist and the lid pops off; DAY 1 · x2"""
    c = F.set("kitchen", (1100, 820, 2.2))
    q = clamp((F.u - .5) / .3)
    owen(F, 1100, YF, dict(face=0, expr="raised" if q > 0 else "neutral", la_to=(1080, 960), ra_to=(1122, 905 - 80 * q)))
    jar(c, 1100, 1000, .6, 90 * q, q * 3)
    c = F.screen(); day_hud(c, 1, fade_in(F.u, .2))


@S("c02_n3", "And")
def b09_arm(F):
    """arm wrestling, elbows on the table: Owen's hand slams Dad's down"""
    c = F.set("kitchen", (1200, 860, 2.0))
    ty = YF - .34 * 360; q = ease(clamp((F.u - 1.) / .3))
    ang = lerp(-.25, 1.35, q); el = (1200, ty - 4)
    hand = (el[0] + 70 * math.sin(ang), el[1] - 70 * math.cos(ang))
    chair_side(c, 1330, YF, -1); chair_side(c, 1070, YF, 1)
    F.ch(DAD_HOME, 1330, YF, dict(face=-1, sit=1, expr="determined" if q < 1 else "shock", ra_to=(hand[0] + 6, hand[1]), la_to=(1265, ty - 6), lean=-.15))
    owen(F, 1070, YF, dict(face=1, sit=1, expr="happy" if q > .5 else "determined", ra_to=(hand[0] - 6, hand[1] + 2), la_to=(1135, ty - 6), lean=.15))
    table_side(c, 1110, 1290, YF, col="b08a5a")
    c.new_path(); c.arc(hand[0], hand[1], 16, 0, 7); fill(c, INK)                       # gripped fists
    if q >= 1: shake(F, 6, 1.3, 1.5)
    c = F.screen(); day_hud(c, 1)
    if q >= 1: big_word(c, W / 2, 230, "TWICE.", "c6ff4a", fade_in(F.u, 1.3), 90)


@S("c02_dad1")
def b10_dad(F):
    """Dad close-up, rubbing his wrist, laughing in disbelief"""
    c = F.set("kitchen", cuq(1300, 2.4, 400))
    F.ch(DAD_HOME, 1300, YF, dict(face=-1, expr="shock", mouth="open", la_to=(1275, 900), ra_to=(1255, 905)))


# ================================================================ c03 days 2–4
@S("c03_n1", "Day")
def b11_paste(F):
    """the mirror POV: Owen squeezes the toothpaste and it splats all over the glass (= the screen). DAY 2"""
    c = F.set("mirror_bath", (1200, 760, 2.0))
    q = clamp((F.u - .6) / .25)
    owen(F, 1200, YF, dict(face=0, expr="shock" if q > 0 else "neutral", ra=(.9, 1.6), la=DOWN,
                           hold={"ra": lambda c_, hp, a_: toothpaste(c_, hp, 1.5, -.4, q)}))
    c = F.screen()
    if q > 0:
        for k in range(16):
            rr = random.Random(k); x = W / 2 + rr.uniform(-800, 800) * q ** .5; y = 520 + rr.uniform(-420, 300) * q ** .5
            c.new_path(); ell(c, x, y, rr.uniform(40, 110) * q, rr.uniform(26, 60) * q, rr.uniform(0, 3)); fill(c, C("f4f8ff"), .92)
            c.new_path(); ell(c, x + 6, y + 4, rr.uniform(10, 30) * q, 10 * q); fill(c, C("6ab8ff"))
    day_flip(F, 1, 2, .1)


@S("c03_n1", "Day", 2)
def b12_handle(F):
    """the driveway: Owen opens the car door and the handle stays in his hand. DAY 3"""
    c = F.set("street", (1300, 880, 2.0))
    car(c, 1460, YF + 20, 1.25, -1, "4a6ad0")
    q = clamp((F.u - .8) / .2)
    if q <= 0: car_door_handle(c, (1350, 985), 1.4)
    else: c.new_path(); rrect(c, 1325, 975, 50, 22, 6); fill(c, C("1a1a22"))          # empty socket
    owen(F, 1180 - 60 * q, YF + 20, dict(face=1, expr="shock" if q > 0 else "neutral", ra_to=(1345 - 150 * q, 990 - 60 * q), la=DOWN,
                                         hold={"ra": lambda c_, hp, a_: car_door_handle(c_, hp, 1.6)} if q > 0 else None))
    if q > 0: debris(c, 1350, 985, F.u, .8, 8, col=(.6, .6, .65))
    c = F.screen(); day_flip(F, 2, 3, .1)


@S("c03_n2", "Day")
def b13_bed(F):
    """bedroom: Owen sits down a bit fast, all four legs snap, mattress on the floor. DAY 4"""
    c = F.set("bedroom", (1580, 880, 1.7))
    br = clamp((F.u - 1.4) / .15)
    bed_frame(c, 1560, YF, 560, br, "4a5ab0")
    sitq = clamp((F.u - .8) / .6)
    ytop = YF - .2 * 350 + 52 * br
    if sitq < 1: owen(F, 1600, YF, dict(face=-1, expr="neutral", lean=-.25 * sitq, ll=(.6 * sitq, 1.0 * sitq), rl=(.6 * sitq, 1.0 * sitq), bob=60 * sitq))
    else: owen(F, 1600, ytop + .2 * 350, dict(face=-1, sit=1, expr="shock", la=(.6, .3), ra=(.6, .3)))
    if br > 0: shake(F, 8, 1.4, 1.8); debris(c, 1560, YF - 30, F.u, 1.45, 14, col=(.42, .32, .52))
    c = F.screen(); day_flip(F, 3, 4, .1)


@S("c03_n2", "Mom")
def b14_mom(F):
    """Mom runs in from the hall, Mia behind her laughing so hard she bends over"""
    c = F.set("bedroom", (1760, 820, 1.4))
    bed_frame(c, 1560, YF, 560, 1, "4a5ab0")
    owen(F, 1600, YF + 52, dict(face=1, sit=1, expr="worried", la=(.6, .3), ra=(.6, .3)))
    if F.u <= .9: go(F, MOM, 2500, 2050, 0, .9, run=True)
    else: F.ch(MOM, 2050, YF, dict(face=-1, expr="shock", la_to=(2020, 790), ra_to=(2075, 790)))
    lean = -.5 - .1 * math.sin(F.t * 9)
    F.ch(MIA, 2330, YF, dict(face=-1, expr="happy", mouth="open", lean=lean, la_to=(2285, 1010), ra_to=(2270, 1020)))


@S("c03_mom1")
def b15_mom_cu(F):
    c = F.set("bedroom", cuq(2050, 2.4, 385))
    F.ch(MOM, 2050, YF, dict(face=-1, expr="worried", la_to=(2020, 920), ra_to=(2085, 920)))


@S("c03_owen2")
def b16_owen_cu(F):
    """Owen on the snapped bed, holding a snapped bed leg up"""
    c = F.set("bedroom", (1600, 900, 2.3))
    bed_frame(c, 1560, YF, 560, 1, "4a5ab0")
    r = owen(F, 1600, YF + 52, dict(face=1, sit=1, expr="worried", la=(.5, .3), ra=(2.2, .5)))
    hp = r["hands"]["ra"]; c.save(); c.translate(*hp); c.rotate(.4); c.rectangle(-10, -50, 20, 90); fill(c, C("2e3a7a")); c.restore()

