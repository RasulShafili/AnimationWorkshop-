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


# ---------------------------------------------------------------- local props (fix round 2026-12-08)
SLAB = (480, 280)                    # carried slab (w, h) in a05–a07
SLAB_AT = (1190, 990)                # where it ends up, jammed in the crack
FOOT = (920, 1125)                   # Owen's spot on the rubble at the dam foot


def _rubble(c, x0=700, x1=1140, top=1125):
    """pile of fallen boulders at the dam foot, standing in the river (Owen stands on the top at FOOT)"""
    rr = random.Random(11)
    for k in range(16):
        x = lerp(x0, x1, rr.random()); w = rr.uniform(60, 130); hh = rr.uniform(40, 80)
        y = top + 10 + abs(x - FOOT[0]) * .12 + rr.uniform(0, 40)
        col = rr.choice(("7a5e44", "8a6e50", "6a5038", "947658"))
        c.new_path(); c.move_to(x - w / 2, y + hh / 2); c.line_to(x - w * .4, y - hh * .3); c.line_to(x - w * .05, y - hh / 2)
        c.line_to(x + w * .38, y - hh * .35); c.line_to(x + w / 2, y + hh / 2); c.close_path(); fill(c, C(col))
        line(c, [(x - w * .3, y - hh * .2), (x + w * .2, y - hh * .32)], mix(C(col), (1, 1, 1), .2), 4)
    c.new_path(); c.move_to(FOOT[0] - 70, top + 4); c.line_to(FOOT[0] - 40, top - 8); c.line_to(FOOT[0] + 50, top - 6); c.line_to(FOOT[0] + 80, top + 8)
    c.line_to(FOOT[0] + 70, top + 40); c.line_to(FOOT[0] - 60, top + 40); c.close_path(); fill(c, C("8a6e50"))          # flat top boulder under his feet
    for k in range(5):
        x = lerp(x0 - 40, x1 + 40, k / 4); line(c, [(x - 40, 1162 + k % 2 * 8), (x + 40, 1162 + k % 2 * 8)], (1, 1, 1, .5), 4)   # foam line


def _bed(c, x, yf, w=560, broken=0., col="4a5ab0", leg=70, missing=False):
    """side-view bed on TALL wooden legs; broken=1 → legs snapped, frame on the floor, splintered stumps beside it"""
    b = clamp(broken); top = yf - 56 - leg * (1 - b)
    wood, pale = C("7a5236"), C("e0c08a")
    c.new_path(); rrect(c, x - w / 2 - 22, top - 120, 30, 176 + leg * (1 - b), 8); fill(c, mix(C(col), (0, 0, 0), .2))   # headboard
    if b < 1:
        for lx in (x - w / 2 + 14, x + w / 2 - 34):
            c.rectangle(lx - 2, top + 56, 26, max(0, yf - top - 56)); fill(c, wood); c.rectangle(lx + 2, top + 60, 6, max(0, yf - top - 70)); fill(c, mix(wood, (1, 1, 1), .25))
            c.rectangle(lx - 3, yf - 8, 26, 8); fill(c, mix(wood, (0, 0, 0), .3))
    c.new_path(); rrect(c, x - w / 2, top, w, 34, 10); fill(c, C("f2f0ea")); c.new_path(); rrect(c, x - w / 2, top + 30, w, 26, 6); fill(c, C(col))
    c.new_path(); rrect(c, x - w / 2 + 10, top - 26, 120, 30, 14); fill(c, C("fbfbfb"))
    if b >= 1:
        for k, lx in enumerate((x - w / 2 - 60, x + w / 2 + 10)):
            if missing and k == 1: continue
            c.save(); c.translate(lx + 30, yf - 10); c.rotate(.12 - .24 * k); c.rectangle(-34, -10, 62, 20); fill(c, wood)
            c.new_path(); c.move_to(28, -10); c.line_to(40, -6); c.line_to(32, -1); c.line_to(42, 4); c.line_to(28, 10); fill(c, pale); c.restore()
    return top


def _bed_leg(c, hp, ang=0., s=1.):
    """a snapped wooden bed leg held at hp: foot cap at the bottom, splintered pale wood at the top"""
    c.save(); c.translate(*hp); c.rotate(ang); c.scale(s, s)
    c.rectangle(-11, -40, 22, 90); fill(c, C("7a5236")); c.rectangle(-14, 44, 28, 10); fill(c, C("4a3220"))
    c.new_path(); c.move_to(-11, -40); c.line_to(-8, -56); c.line_to(-2, -44); c.line_to(3, -62); c.line_to(7, -46); c.line_to(11, -54); c.line_to(11, -40); fill(c, C("e0c08a"))
    line(c, [(-4, -30), (-4, 36)], (0, 0, 0, .18), 3)
    c.restore()


def _present(c, x, yb, w=80, hh=70):
    """wrapped present, bottom centre at (x, yb)"""
    c.new_path(); rrect(c, x - w / 2, yb - hh, w, hh, 8); fill(c, C("4ab0e8"))
    line(c, [(x, yb - hh), (x, yb)], C("e84a4a"), 9); line(c, [(x - w / 2, yb - hh * .55), (x + w / 2, yb - hh * .55)], C("e84a4a"), 9)
    for d in (-1, 1): c.new_path(); ell(c, x + d * 13, yb - hh - 8, 14, 8, d * .5); fill(c, C("e84a4a"))


def _smoke(c, xs, y, u, a=1.):
    """thin curling smoke wisps rising from candle wicks, u = time since they went out"""
    if u <= 0 or a <= 0: return
    for k, x in enumerate(xs):
        pts = [(x + 8 * math.sin(j * .7 + u * 3 + k) * (j / 6), y - j * 14 * min(1, u * 2)) for j in range(9)]
        line(c, pts, (.82, .82, .86, .55 * a * clamp(1.6 - u * .5)), 3)


def _tube(c, hand, ang=0., s=1., sq=0., cap=1.):
    """toothpaste tube in a fist: crimped end at the bottom, body pinched where it is squeezed, nozzle (+cap) at the top"""
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s)
    pinch = 14 * sq
    c.new_path(); c.move_to(-22, 40); c.line_to(22, 40); c.line_to(16, -10); c.line_to(18 - pinch, -36); c.line_to(16, -66); c.line_to(-16, -66)
    c.line_to(-18 + pinch, -36); c.line_to(-16, -10); c.close_path(); fill(c, C("f2f2f4"))
    c.rectangle(-24, 36, 48, 10); fill(c, C("c8ccd4"))                                            # crimped end
    for xx in range(-20, 22, 8): line(c, [(xx, 37), (xx, 45)], (0, 0, 0, .2), 2)
    c.rectangle(-15, -54, 30, 14); fill(c, C("3a8ad8")); line(c, [(-12, -24), (12, -24)], C("e84a4a"), 5)
    c.rectangle(-6, -78, 12, 12); fill(c, C("dcdce0"))                                            # nozzle
    if cap > 0: c.new_path(); rrect(c, -10, -96, 20, 20, 4); fill(c, C("d83a3a"))
    c.restore()


def _rot(hp, ang, dx, dy):
    return (hp[0] + dx * math.cos(ang) - dy * math.sin(ang), hp[1] + dx * math.sin(ang) + dy * math.cos(ang))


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
    rock_slab(c, hm[0] + 40 * (1 - up), lerp(380, hm[1] - SLAB[1] / 2 + 12, up), SLAB[0], SLAB[1], .1 * (1 - up))
    if F.u < .8: debris(c, 300, 380, F.u, 0, 20, col=(.6, .48, .35))
    dawn(F)
    c = F.screen(); big_word(c, 1300, 220, "SIZE OF A HOUSE", "ffe08a", pop(F, "c01_n2", "house,"), 80)


@S("c01_n2", "jams")
def a06_jam(F):
    """Owen LEAPS off the ledge carrying the slab overhead, lands on the rubble at the dam foot and shoves it into the crack, holds it"""
    c = F.set("dam_face", (1060, 720, .9), (1110, 800, 1.05)); u = F.u
    SW, SH = SLAB; P1, P2 = .55, .85
    a = clamp(u / P1); b = ease(clamp((u - P1) / (P2 - P1))); choke = clamp((u - P2) / .5)
    _dam_water(F, c, 1 - .65 * choke, 1)
    _rubble(c)
    if u < P1:                                                          # the leap: slab held overhead
        x = lerp(330, FOOT[0], a); y = lerp(560, FOOT[1], a) - 500 * a * (1 - a)
        p = dict(face=1, expr="determined", la=(2.95, .1), ra=(2.95, .1), ll=(.7, 1.3), rl=(.2, 1.1))
        g = geo(OWEN, x, y, p, 170); hl, hr = g["hands"]["la"], g["hands"]["ra"]
        rock_slab(c, (hl[0] + hr[0]) / 2, min(hl[1], hr[1]) - SH / 2 + 12, SW, SH, -.05)
        owen(F, x, y, p, 170, strain=1)
        for k in range(5): line(c, [(x - 60 - k * 30, y - 60 - k * 40), (x - 160 - k * 30, y - 20 - k * 40)], (1, 1, 1, .45), 4)
    else:                                                               # landed: overhead → shoved sideways into the crack, then held
        g0 = geo(OWEN, FOOT[0], FOOT[1], dict(face=1, la=(2.95, .1), ra=(2.95, .1)), 170)
        top0 = min(g0["hands"]["la"][1], g0["hands"]["ra"][1])
        tr = 3 * math.sin(F.t * 40) * choke
        sx = lerp(FOOT[0] + 10, SLAB_AT[0], b) + tr; sy = lerp(top0 - SH / 2 + 12, SLAB_AT[1], b)
        rock_slab(c, sx, sy, SW, SH, -.05 * (1 - b))
        ex = sx - SW / 2 + 14
        hl = (lerp(FOOT[0] - 14, sx - 224, b), lerp(sy + SH / 2 - 14, sy - 10, b)); hr = (lerp(FOOT[0] + 14, sx - 208, b), lerp(sy + SH / 2 - 14, sy + 30, b))
        crouch = clamp(1 - (u - P1) / .2)
        owen(F, FOOT[0], FOOT[1], dict(face=1, expr="determined", la_to=hl, ra_to=hr, lean=.3 * b, bob=26 * crouch,
                                       ll=(-.45 * b + .5 * crouch, .25 * b + .9 * crouch), rl=(.35 * b, .15 * b + .7 * crouch)), 170, strain=1)
        if u < P1 + .3: shock_ring(c, FOOT[0], FOOT[1], u, P1, .4, 260, a=.7); debris(c, FOOT[0], FOOT[1], u, P1, 12, col=(.6, .48, .35))
        if b >= 1: splash(c, sx - SW / 2, sy, F.u, P2, 1.0); splash(c, sx + SW / 2 - 40, sy + SH / 2 - 20, F.u, P2 + .1, 1.0)
        if b > .9: shake(F, 10, P2, P2 + .6)
    dawn(F)


@S("c01_owen1")
def a07_hold(F):
    """close: Owen braced on the rubble at the dam foot, palms on the slab jammed in the crack, spray in his face"""
    c = F.set("dam_face", (1080, 990, 2.0), (1060, 1000, 2.15)); shake(F, 5)
    crack(c, CRACK, 16, 1)
    jets(c, [(1200, 840), (1250, 1140)], F.t, .5)
    _rubble(c)
    SW, SH = SLAB; tr = 4 * math.sin(F.t * 31); sx, sy = SLAB_AT[0] + tr, SLAB_AT[1]
    rock_slab(c, sx, sy, SW, SH, 0)
    ex = sx - SW / 2 + 14; push = math.sin(F.t * 2.2) * 6
    owen(F, FOOT[0] + push * .5, FOOT[1], dict(face=1, expr="determined", la_to=(sx - 224, sy - 10), ra_to=(sx - 208, sy + 30), lean=.3 + push * .01,
                                               ll=(-.45, .25), rl=(.35, .15)), 170, strain=1)
    mist(c, 1150, 930, 400, 160, F.t, .2)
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
    """bedroom at night, clock 11:59 → 12:00 on 'midnight', the counter doubles x1 → x33,554,432 by 'doubled'"""
    c = F.set("bedroom_night", (1200, 640, 1.35), (1200, 610, 1.5))
    tm = lt(F, "c01_n3", "midnight"); td = lt(F, "c01_n3", "doubled") + .15
    _clock(F.c, 1200, 500, 120, (0 if F.u > tm else 11, 0 if F.u > tm else 59))
    sa = (math.floor(F.u - tm) % 60) / 60 * 2 * math.pi
    line(F.c, [(1200, 500), (1200 + math.sin(sa) * 100, 500 - math.cos(sa) * 100)], C("d83a3a"), 3)
    c = F.screen()
    n = int(round(25 * clamp((F.u - tm) / (td - tm))))
    big_word(c, W / 2, 760, f"x{2 ** n:,}", "ff5a3a", 1, 150 if n < 18 else 130, 0)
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
    sw = 4 * math.sin(F.t * 2.5)                                        # Mia sways, present hidden behind her back (corner peeks out)
    _present(c, 1662 + sw, YF - 92, 66, 58)
    r = F.ch(MIA, 1650 + sw, YF, dict(face=-1, expr="happy", la_to=(1690 + sw, YF - 128), ra_to=(1694 + sw, YF - 112), bob=-abs(math.sin(F.t * 2.5)) * 4))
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
    """Owen blows; the 13 flames bend and go out on 'Every candle'; smoke wisps curl up; Mom and Mia cheer; Mia's present sits on the table"""
    c = F.set("kitchen", (1200, 800, 1.6), (1180, 810, 1.7)); u = F.u
    ty = YF - .34 * 360; tout = lt(F, "c02_n2", "Every") + .05
    q = clamp((u - tout) / .15); blow = .08 < u < tout + .1
    r = owen(F, 1300, YF, dict(face=-1, expr="happy", mouth="open" if blow else "small", lean=-.12 if blow else -.03, la=DOWN, ra=DOWN))
    _table(F, 900, 1500); cake13(c, 1110, ty, .6, 1 - q, t=F.t)
    _present(c, 1440, ty, 70, 60)
    if blow:                                                            # puff of air from his mouth to the candles
        hx, hy = r["head"]
        for k in range(4):
            ph = (F.t * 3 + k * .25) % 1; x0 = hx - 50 - ph * 160
            line(c, [(x0, hy + 18 + k * 8 - 10), (x0 - 50, hy + 22 + k * 10)], (1, 1, 1, .55 * (1 - ph)), 4)
    _smoke(c, [1110 + .6 * (-150 + k * 25) for k in range(13)], ty - .6 * 200, u - tout - .1)
    F.ch(MIA, 1640, YF, dict(face=-1, expr="happy", la=(2.6, .3), ra=(2.4, .3), bob=-abs(math.sin(F.t * 6)) * 10 * q))
    F.ch(MOM, 820, YF, dict(face=1, expr="happy", ra=(1.3, 1.2), la=(1.2, 1.4), bob=-abs(math.sin(F.t * 5)) * 4 * q,
                            hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.3, rec=True)}))


@S("c02_n3", "At")
def b07_clock(F):
    """midnight: Owen asleep in bed (quilt breathing), alarm clock ticks 11:59 → 12:00 on 'clicks', lamp flickers, a faint pulse runs over him"""
    c = F.set("bedroom_night", (1150, 860, 1.7), (1160, 880, 1.9))
    tc = lt(F, "c02_n3", "clicks")
    glow(F.c, 1225, 870, 190, "ffcf80", .08 + .06 * abs(math.sin(F.t * 7.3) * math.sin(F.t * 2.1)))   # lamp flicker
    in_bed(F, OWEN, 930, 985 + 3 * math.sin(F.t * 1.6))
    _clock(F.c, 1400, 700, 70, (0 if F.u > tc else 11, 0 if F.u > tc else 59))
    sa = (math.floor(F.u - tc) % 60) / 60 * 2 * math.pi                 # ticking second hand
    line(F.c, [(1400, 700), (1400 + math.sin(sa) * 60, 700 - math.cos(sa) * 60)], C("d83a3a"), 3)
    for k in range(3):                                                  # sleeping z's
        ph = (F.t * .5 + k / 3) % 1; font(F.c, 30 + 12 * ph); text(F.c, "z", 1000 + 40 * ph + k * 6, 900 - 120 * ph, (1, 1, 1, .7 * (1 - ph)))
    if F.u > tc:
        q = clamp((F.u - tc) / .8); glow(F.c, 1050, 960, 300 * q, "ffd890", .35 * (1 - q))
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
    """Dad close-up: rubs his sore wrist laughing, hands up on 'Okay! Okay!', then shakes the hand out and points at Owen"""
    c = F.set("kitchen", cuq(1300, 2.4, 400), (1290, YF - .8 * 400 + 10, 2.6)); u = F.u
    t2 = lt(F, "c02_dad1", "okay", 2); tw = lt(F, "c02_dad1", "Who's")
    bob = -abs(math.sin(F.t * 9)) * 8
    if u < t2 - .08:                                                    # rubbing the wrist
        k = math.sin(F.t * 14)
        p = dict(ra_to=(1262, 930 + 4 * k), la_to=(1272 + 12 * k, 920))
    elif u < tw:                                                        # "Okay! Okay!" palms up
        lift = math.sin(clamp((u - t2) / .25) * 1.57)
        p = dict(la=(lerp(.3, 2.1, lift), .6), ra=(lerp(.3, 2.2, lift), .6), bob=bob - 6 * abs(math.sin(F.t * 8)))
    else:                                                               # shakes the sore hand out, points at Owen
        p = dict(ra=(1.55, .05 + .05 * math.sin(F.t * 6)), la=(.9 + .35 * math.sin(F.t * 22), .9))
    p.setdefault("bob", bob)
    F.ch(DAD_HOME, 1300, YF, dict(face=-1, expr="shock" if u < t2 else "happy", mouth="open", **p))


# ================================================================ c03 days 2–4
@S("c03_n1", "Day")
def b11_paste(F):
    """bathroom: Owen squeezes the toothpaste on 'squeeze' — the cap shoots off and paste splats all over the mirror above the sink. DAY 2"""
    c = F.set("mirror_bath", (1130, 775, 1.55), (1150, 755, 1.65)); u = F.u
    tsq = lt(F, "c03_n1", "squeeze"); sq = clamp((u - tsq) / .1)
    MX0, MY0, MX1, MY1 = 940, 455, 1460, 740
    c.new_path(); rrect(c, MX0 - 16, MY0 - 16, MX1 - MX0 + 32, MY1 - MY0 + 32, 10); fill(c, C("b8a888"))          # mirror frame
    g = cairo.LinearGradient(MX0, MY0, MX1, MY1); g.add_color_stop_rgb(0, *C("dff0f6")); g.add_color_stop_rgb(1, *C("a8c4d0"))
    c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); c.set_source(g); c.fill()
    for k in range(3): line(c, [(MX0 + 60 + k * 50, MY1 - 20), (MX0 + 200 + k * 50, MY0 + 20)], (1, 1, 1, .35), 10 - k * 3)
    aim = clamp((u - .4) / 1.2)
    p = dict(face=1, expr="shock" if sq > 0 else "neutral", ra_to=(lerp(800, 880, ease(aim)), lerp(1010, 830, ease(aim))), la=DOWN,
             bob=-abs(math.sin(F.t * 3)) * 4 if sq <= 0 else 0, lean=-.08 * sq)
    hp = geo(OWEN, 760, YF, p, None)["hands"]["ra"]
    tx, ty_ = 1200, 560; ang = math.atan2(tx - hp[0], -(ty_ - hp[1]))
    noz = _rot(hp, ang, 0, -80 * 1.3)
    rr = random.Random(7); spl = [(rr.uniform(MX0 + 30, MX1 - 30), rr.uniform(MY0 + 30, MY1 - 40), rr.uniform(40, 90), rr.uniform(0, 3)) for _ in range(18)]
    spl.sort(key=lambda s_: math.hypot(s_[0] - tx, s_[1] - ty_))
    c.save(); c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); c.clip()
    cur = None
    for k, (x, y, rad, rot) in enumerate(spl):                          # splats stick flat on the glass, then drip
        t0 = tsq + .08 + k * .07
        if u < t0: continue
        g_ = clamp((u - t0) / .08); cur = (x, y); d = min(70, 40 * (u - t0))
        line(c, [(x, y), (x + 4, y + rad * .4 + d)], C("f4f8ff"), 12 * g_)
        c.new_path(); ell(c, x, y, rad * g_, rad * .6 * g_, rot); fill(c, C("f4f8ff"))
        c.new_path(); ell(c, x + 4, y + 2, rad * .45 * g_, rad * .12 * g_, rot); fill(c, C("6ab8ff"))
    c.restore()
    owen(F, 760, YF, dict(p, hold={"ra": lambda c_, hp_, a_: _tube(c_, hp_, ang, 1.3, sq, 1 if u < tsq else 0)}))
    if tsq < u < tsq + .08 + 18 * .07 and cur:                          # the paste blast from the nozzle to the glass
        line(c, [noz, ((noz[0] + cur[0]) / 2, (noz[1] + cur[1]) / 2 - 20), cur], C("f4f8ff"), 16)
    if u >= tsq:                                                        # the cap shoots off, bounces off the glass, drops into the sink
        v = u - tsq
        if v < .12: cp = (lerp(noz[0], 1110, v / .12), lerp(noz[1], 520, v / .12))
        else: cp = (1110 + 60 * (v - .12), 520 + 900 * (v - .12) ** 2)
        if cp[1] < 790:
            c.save(); c.translate(*cp); c.rotate(v * 20); c.new_path(); rrect(c, -13, -13, 26, 26, 5); fill(c, C("d83a3a")); c.restore()
    c = F.screen(); day_flip(F, 1, 2, .1)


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
    """bedroom: Owen walks in, sits down a bit fast on the tall bed, it creaks, all four legs snap on 'snap', mattress on the floor. DAY 4"""
    c = F.set("bedroom", (1600, 880, 1.6), (1580, 900, 1.75)); u = F.u
    ts = lt(F, "c03_n2", "sit"); tsn = lt(F, "c03_n2", "snap") - .1
    br = clamp((u - tsn) / .15); creak = clamp((u - ts - .4) / (tsn - ts - .4)) * (1 - br)
    top = _bed(c, 1560 + 3 * math.sin(F.t * 40) * creak, YF, 560, br, "4a5ab0", 95)
    if creak > 0:
        for k, x in enumerate((1290, 1820)):
            ph = (F.t * 2 + k * .5) % 1; line(c, [(x - 20, YF - 40 - 30 * ph), (x + 20, YF - 50 - 30 * ph)], (1, 1, 1, .6 * (1 - ph)), 4)
    sitq = clamp((u - ts) / .4)
    if u < ts: go(F, OWEN, 2050, 1600, .2, ts - .1, face=-1)
    elif sitq < 1: owen(F, 1600, YF, dict(face=-1, expr="neutral", lean=-.25 * sitq, ll=(.6 * sitq, 1.0 * sitq), rl=(.6 * sitq, 1.0 * sitq), bob=22 * sitq))
    else: owen(F, 1600, top + 70, dict(face=-1, sit=1, expr="shock" if br > 0 else ("worried" if creak > .3 else "happy"),
                                       la=(.6 + .3 * br, .3), ra=(.6 + .3 * br, .3)))
    if br > 0: shake(F, 8, tsn, tsn + .4); debris(c, 1560, YF - 30, u, tsn + .05, 14, col=(.48, .32, .2))
    c = F.screen(); day_flip(F, 3, 4, .1)


@S("c03_n2", "Mom")
def b14_mom(F):
    """Mom runs in from the hall; Mia runs in after her and stands in her OWN space doubled over laughing"""
    c = F.set("bedroom", (1760, 820, 1.4), (1780, 830, 1.48)); u = F.u
    top = _bed(c, 1560, YF, 560, 1, "4a5ab0", 60)
    owen(F, 1600, top + 70, dict(face=1, sit=1, expr="worried", la=(.6, .3), ra=(.6 + .1 * math.sin(F.t * 3), .3)))
    if u <= .9: go(F, MOM, 2500, 1960, 0, .9, run=True)
    else: F.ch(MOM, 1960, YF, dict(face=-1, expr="shock", la_to=(1930, 790), ra_to=(1985, 790)))
    tl = lt(F, "c03_n2", "Mia") - .1
    if u <= tl: go(F, MIA, 2700, 2300, .3, tl, run=True)
    else:
        sh_ = math.sin(F.t * 11)
        F.ch(MIA, 2300, YF, dict(face=-1, expr="happy", mouth="open", lean=-.9 - .06 * sh_, la_to=(2262, 1060 + 3 * sh_), ra_to=(2250, 1066 + 3 * sh_),
                                 bob=4 * abs(sh_)))
        for k in range(2):
            ph = (F.t * 1.5 + k * .5) % 1; font(F.c, 34); text(F.c, "HA", 2200 - 30 * ph - k * 60, 900 - 80 * ph, (1, 1, 1, .8 * (1 - ph)))


@S("c03_mom1")
def b15_mom_cu(F):
    c = F.set("bedroom", cuq(2050, 2.4, 385))
    F.ch(MOM, 2050, YF, dict(face=-1, expr="worried", la_to=(2020, 920), ra_to=(2085, 920)))


@S("c03_owen2")
def b16_owen_cu(F):
    """Owen on the snapped bed, a broken bed leg in his hand: shrugs on 'I don't know!', then holds the leg up"""
    c = F.set("bedroom", (1600, 900, 2.3), (1610, 890, 2.5)); u = F.u
    top = _bed(c, 1560, YF, 560, 1, "4a5ab0", 60, missing=True)
    tk = lt(F, "c03_owen2", "know") + .35
    if u < tk:                                                          # "I don't know!" shrug
        sh_ = math.sin(clamp(u / .25) * 1.57)
        p = dict(la_to=(lerp(1590, 1505, sh_), lerp(1050, 935, sh_)), ra_to=(lerp(1640, 1700, sh_), lerp(1050, 925, sh_)), bob=-8 * sh_, expr="worried")
        ang = 0.
    else:
        g_ = clamp((u - tk) / .4); bb = math.sin(F.t * 5) * .08
        p = dict(la=(.6, .3), ra=(lerp(1.8, 2.3, g_) + bb, .5), expr="worried" if u < tk + 1.2 else "shock")
        ang = lerp(0., .3, g_)
    owen(F, 1600, top + 70, dict(face=1, sit=1, hold={"ra": lambda c_, hp, a_: _bed_leg(c_, hp, ang, .9)}, **p))