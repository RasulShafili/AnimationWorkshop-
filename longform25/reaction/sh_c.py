"""reaction c09–c13: the cost, fight with Omar, Sky Loop warning, emergency stop + 100x catch, hospital, cliffhanger."""
from rshlib import *
from rcast import _CD

CX0, CY0, CS = 80, 1050, .9          # Sky Loop placement in the park set (shared by every wide shot)
LIFT_A = math.atan2(-820, 700)        # lift hill angle (local)
CAR_BACK_D = LIFT_END * .5            # where the detached last car is caught by the safety teeth


def cpt(d):
    """world point + angle on the Sky Loop track at distance d"""
    (x, y), a = track_at(d); return (CX0 + x * CS, CY0 + y * CS), a


def booth_hut(c, x=150, y=1050):
    c.new_path(); rrect(c, x - 120, y - 200, 240, 200, 6); fill(c, C("c83a4a")); c.rectangle(x - 90, y - 170, 180, 80); fill(c, C("c8dce8"))
    c.new_path(); c.move_to(x - 140, y - 200); c.line_to(x + 140, y - 200); c.line_to(x + 110, y - 240); c.line_to(x - 110, y - 240); c.close_path(); fill(c, C("8a2a34"))
    font(c, 22); text(c, "CONTROL", x - tw(c, "CONTROL") / 2, y - 20, (1, 1, 1))


def park_coaster(F_, train=None, last_off=None, bolt=0., red=0., crowd=True, last_riders=2):
    c = F_.c
    if crowd:
        r = random.Random(4)
        for k in range(26): x = 400 + k * 75 + r.uniform(-20, 20); draw_char(c, extra(200 + k, 110), x, 1150 + (k % 3) * 18, 110, dict(face=r.choice((-1, 0, 1)), expr="happy"), F_.t)
    coaster(c, CX0, CY0, CS, F_.t, bolt=bolt, train=train, last_off=last_off, red=red, last_riders=last_riders)
    booth_hut(c)


# ---------------------------------------------------------------- close-up lift rail (same 49° slope as the real lift hill)
def rail_pt(cx, cy, s):
    return (cx + math.cos(LIFT_A) * s, cy + math.sin(LIFT_A) * s)


def lift_rail(c, cx, cy, t=0., car=None):
    """big lift-hill track through (cx, cy): two rails, ties, chain + safety teeth, one support column; returns (rail fn, column x)"""
    a = LIFT_A; nx, ny = -math.sin(a), math.cos(a)
    p0, p1 = rail_pt(cx, cy, -1200), rail_pt(cx, cy, 1200)
    colx = cx - 200
    line(c, [(colx, rail_pt(cx, cy, -200 / math.cos(a))[1] + 20), (colx, 1400)], C("8a96a8"), 34)                   # support column
    line(c, [(colx - 14, rail_pt(cx, cy, -200 / math.cos(a))[1] + 20), (colx - 14, 1400)], (1, 1, 1, .25), 6)
    for k in range(-24, 25):                                                                                             # ties
        q = rail_pt(cx, cy, k * 50); line(c, [(q[0] - nx * 6, q[1] - ny * 6), (q[0] + nx * 46, q[1] + ny * 46)], C("5a6474"), 12)
    for off, col, w in ((40, "6a7488", 22), (0, "c8d0dc", 18)):
        line(c, [(p0[0] + nx * off, p0[1] + ny * off), (p1[0] + nx * off, p1[1] + ny * off)], C(col), w)
    for k in range(-24, 25):                                                                                             # chain links + safety teeth
        q = rail_pt(cx, cy, k * 50 + 25); c.new_path(); c.arc(q[0] + nx * 20, q[1] + ny * 20, 7, 0, 7); fill(c, C("3a3a40"))
        if k % 2 == 0:
            c.new_path(); c.move_to(q[0] + nx * 52, q[1] + ny * 52); c.line_to(q[0] + nx * 52 + math.cos(a) * 26, q[1] + ny * 52 + math.sin(a) * 26); c.line_to(q[0] + nx * 76, q[1] + ny * 76); c.close_path(); fill(c, C("4a4a52"))
    return colx


def climb(F_, ch, lx, yb, ph, h=None, p=None):
    """climbing a vertical ladder at lx (side view, facing +x). yb = foot rung y; ph = climb phase (hands/feet alternate)."""
    h = h or ch.h; x = lx - .15 * h; s = math.sin(ph * math.pi)
    hip = (x, yb - .37 * h - 30)
    fa = (lx - 6, yb); fb = (lx - 6, yb - 60 - 40 * max(0, s))
    th, sh_ = .19 * h, .185 * h
    q = dict(face=1, ll=leg_ik(hip, fb, th, sh_, 1), rl=leg_ik(hip, fa, th, sh_, 1), la_to=(lx - 38, yb - 1.02 * h - 50 * max(0, -s)), ra_to=(lx + 38, yb - 1.06 * h - 50 * max(0, s)),
             noshadow=1, lean=-.05)
    q.update(p or {}); return F_.ch(ch, x, yb - 30, q, h)


# ================================================================ c09 the cost
@S("c09_n1")
def i01_night(F):
    c = F.set("bedroom_night", (760, 860, 1.5), (760, 860, 1.6))
    in_bed(F, MAX, 930, 985, p=dict(expr="tired", look=(0, -1)), col="3a4a8a")
    c = F.screen(); time_tint(c, .4); panel(c, 1350, 130, [("1 DAY", "= 10 DAYS", "8af0ff")], 420)


@S("c09_n1", "every", n=2)
def i02_lesson(F):
    c = F.set("classroom", cu(950, YF + 60, 2.2), cu(950, YF + 60, 2.35))
    sit_desk(F, MAX, 950, YF + 60, p=dict(expr="tired", look=(1, -.2)))
    c = F.screen(); time_tint(c, .4); tag(c, 1500, 240, "1 LESSON = 1 WEEK", "8af0ff", fade_in(F.u, .2), 40)


@S("c09_n1", "night")
def i03_endless(F):
    c = F.set("bedroom_night", (900, 900, 2.3), (900, 900, 2.5))
    in_bed(F, MAX, 930, 985, p=dict(expr="worried", look=(0, -1)), col="3a4a8a")
    c = F.screen(); time_tint(c, .5)
    font(c, 90); s_ = f"2:{14 + int(F.u * .3):02d} AM"; text(c, s_, 1450, 200, C("ff5a5a"))


@S("c09_n2")
def i04_interrupt(F):
    c = F.set("cafeteria", (1200, 860, 1.45))
    sit_side(F, MAX, 950, YF, 1, hands_on=1030, p=dict(expr="smug"))
    table_between(F, 1030, 1450, YF)
    sit_side(F, extra(130), 1530, YF, -1, hands_on=1450, p=dict(expr="neutral", talk=1))
    c = F.screen()
    bubble(c, 1500, 330, "So yesterday I was...", 30, (0, 1), 1)
    if F.u > F.D * .45: bubble(c, 900, 330, "...at the mall. With your cousin. I know.", 30, (0, 1), fade_in(F.u, F.D * .45))


@S("c09_n2", "everyone")
def i05_hate(F):
    c = F.set("cafeteria", (1200, 860, 1.45))
    sit_side(F, MAX, 950, YF, 1, hands_on=1030, p=dict(expr="worried"))
    table_between(F, 1030, 1450, YF)
    sit_side(F, extra(130), 1530, YF, -1, hands_on=1450, p=dict(expr="angry"))
    crowd_row(F, [1750, 1900], YF, seed=133, faces=[-1, -1], expr="angry")
    c = F.screen(); tag(c, 1500, 240, "ANNOYING ✓", "ff5a5a", fade_in(F.u, .2), 40)


@S("c09_n3")
def i06_waiting(F):
    c = F.set("living_room", (1200, 850, 1.7))
    game_tv(c, 1560, YF - 330, 360, 210, F.t, .7)
    c.rectangle(1420, YF - 210, 280, 210); fill(c, C("5a4a3a"))
    sit_side(F, MAX, 950, YF, 1, p=dict(expr="bored", look=(1, -.2), la=DOWN, ra=DOWN), col="7a5a8a")
    controller(c, (975, YF - 120), .7)
    sit_side(F, OMAR, 1200, YF, 1, p=dict(expr="worried", la_to=(1285, YF - 198), ra_to=(1300, YF - 196), look=(1, -.3)), col="7a5a8a")
    controller(c, (1295, YF - 198), .7)
    c = F.screen(); tag(c, 380, 240, f"WAITING{'.' * (1 + int(F.t * 2) % 3)}", "ffd24a", 1, 40)


@S("c09_n3", "lunch")
def i07_phone(F):
    c = F.set("cafeteria", (1200, 860, 1.45))
    sit_side(F, MAX, 950, YF, 1, p=dict(expr="happy", ra_to=(985, YF - 232), la_to=(1020, YF - 150), look=(-.3, -.2),
                                        hold={"ra": lambda c_, hp, a: phone_hand(c_, (hp[0] + 4, hp[1] + 16), 1.1)}))
    table_between(F, 1030, 1450, YF)
    sit_side(F, OMAR, 1530, YF, -1, hands_on=1450, p=dict(expr="sad", talk=1))
    c = F.screen(); tag(c, 380, 240, "RACING TEAM - CALL", "8af0ff", fade_in(F.u, .2), 34)


@S("c09_n3", "forget")
def i08_birthday(F):
    c = F.set("kitchen_night", (1200, 860, 1.7), (1200, 860, 1.8))
    sit_side(F, OMAR, 1000, YF, 1, hands_on=1080, p=dict(expr="sad", look=(1, .3)))
    table_between(F, 1080, 1500, YF)
    ty = table_top_y(YF); c.new_path(); rrect(c, 1180, ty - 70, 110, 70, 10); fill(c, C("f0d8b0")); c.new_path(); rrect(c, 1175, ty - 80, 120, 20, 8); fill(c, C("f4a0c0"))
    line(c, [(1235, ty - 80), (1235, ty - 120)], C("f4f4f4"), 6); c.new_path(); ell(c, 1235, ty - 134, 7, 13); fill(c, C("ffc040")); glow(c, 1235, ty - 134, 70, "ffc040", .5)
    chair_side(c, 1580, YF, -1, seat=.2 * 360, col="5a6a8a")                                            # Max's empty chair
    c = F.screen(); tag(c, 1550, 240, "MAX: NOT HERE", "ff5a5a", fade_in(F.u, .5), 36)
    stamp(c, "OMAR'S BIRTHDAY", fade_in(F.u, .1), "ffd24a")


@S("c09_omar3")
def i09_omar_talks(F):
    c = F.set("hallway", med(1250), push(med(1250))[1])
    F.ch(MAX, 1080, YF, dict(face=1, expr="worried"))
    F.ch(OMAR, 1400, YF, dict(face=-1, expr="sad", la=DOWN, ra=DOWN))


@S("c09_omar3", "now")
def i10_omar_cu(F):
    c = F.set("hallway", cu(1300, h=352), cu(1300, z=2.7, h=352))
    F.ch(OMAR, 1300, YF, dict(face=-1, expr="angry", la_to=(1190, YF - 250)))


@S("c09_max3")
def i11_wait(F):
    c = F.set("hallway", (1150, 820, 1.5))
    x, d = walk_x(F, 1300, 1780, .2); F.ch(OMAR, x, YF, walk_pose(d, 1, 352, expr="sad"))
    F.ch(MAX, 1050, YF, dict(face=1, expr="sad", ra_to=(1190, YF - 250)))                                 # face + reaching arm both toward Omar


@S("c09_n4")
def i12_silence(F):
    c = F.set("hallway", (1150, 820, 1.4), (1150, 820, 1.55))
    F.ch(MAX, 1050, YF, dict(face=1, expr="sad", look=(1, .3)))
    c = F.screen(); time_tint(c, .7)
    tag_at(F, "c09_n4", "silence", 1450, 240, "SILENCE x10", "8af0ff", 40)


# ================================================================ c10 the Sky Loop
@S("c10_n1")
def j01_park(F):
    c = F.set("park", (1200, 700, 1.0), (1200, 690, 1.06))
    park_coaster(F, train=_CD[-1] * ((F.t * .12) % 1))
    c = F.screen(); stamp(c, "TWO WEEKS LATER", fade_in(F.u, .1), "ffd24a")
    tag(c, 1550, 240, "GRAND OPENING", "ff6a8a", fade_in(F.u, .5), 40)


@S("c10_n1", "the", n=2)
def j02_loop(F):
    c = F.set("park", (1450, 640, 1.35), (1450, 620, 1.45))
    park_coaster(F, train=CREST_END + (F.u * 420) % 1400, crowd=False)
    c = F.screen(); tag(c, 380, 240, "SKY LOOP", "ffd24a", 1, 44); tag_at(F, "c10_n1", "forty", 380, 320, "40 METERS", "ff8a5a", 40)


@S("c10_n1", "omar")
def j03_last_car(F):
    c = F.set("park_queue", (1500, 800, 1.2), (1560, 800, 1.3))
    line(c, [(1000, 1012), (2400, 1012)], C("8a96a8"), 10); line(c, [(1000, 1022), (2400, 1022)], C("5a6474"), 6)    # station rails
    riders = [(extra(160), extra(161)), (extra(162), TYLER), (extra(163), extra(164)), (LENA, OMAR)]
    cols = ["e84a3a", "f0c040", "3a8ad0", "4ac88a"]
    for k in range(4):                                       # car 1 (front) on the right … car 4 (LAST) on the left
        cx = 2150 - k * 300
        for j, ch in enumerate(riders[k]):
            ex = dict(expr="sad", look=(1, .2)) if ch is OMAR else dict(expr="happy", look=(1, -.2))
            sit_side(F, ch, cx - 60 + j * 110, 960, 1, chair=False, h=int(ch.h * .72), p=ex)
        car_big(c, cx, 1010, .66, cols[k]); lap_bar(c, cx - 58, 900, .7); lap_bar(c, cx + 52, 900, .7)
        if k < 3: line(c, [(cx - 145, 990), (cx - 155, 990)], C("3a3e48"), 8)       # couplings
    c = F.screen(); tag(c, 520, 240, "LAST CAR", "4ad8a0", fade_in(F.u, .3), 40)
    callout(c, (560, 270), [(760, 380, "OMAR + LENA")], fade_in(F.u, .5))
    tag_at(F, "c10_n1", "look", 520, 320, "WON'T LOOK AT YOU", "ff8a5a", 34)


@S("c10_n2")
def j04_queue(F):
    c = F.set("park_queue", (900, 780, 1.4))
    crowd_row(F, [450, 600, 1000, 1150], 1080, seed=140, faces=[1, 1, 1, 1], expr="happy")
    F.ch(MAX, 800, 1080, dict(face=1, expr="neutral", look=(.7, -1)))
    F.ch(TYLER, 1300, 1080, dict(face=-1, expr="smug"))


@S("c10_n2", "every")
def j05_bolt(F):
    c = F.set("sky_high", (1200, 600, 1.0))
    (bx, by), a = track_at(BOLT_D)
    c.save(); c.translate(1200 - bx * 2.6, 560 - by * 2.6); c.scale(2.6, 2.6)
    shake_t = pulse(F.u % 2.2, 1.0, .4)
    coaster(c, 0, 0, 1., F.t, bolt=.3 + shake_t, train=BOLT_D + 300 - (F.u % 2.2) * 400, red=fade_in(F.u, .4))
    c.restore()
    c = F.screen(); tag(c, 1450, 220, "ONE BOLT", "ff5a5a", fade_in(F.u, .3), 44)
    callout(c, (1210, 560), [(1500, 340, "SHAKING")], fade_in(F.u, .6))


@S("c10_n3")
def j06_math(F):
    c = F.set("park_queue", cu(800, 1080, 2.4), cu(800, 1080, 2.55))
    F.ch(MAX, 800, 1080, dict(face=1, expr="worried", look=(.7, -1)))
    c = F.screen(); time_tint(c, .5)
    rows = [("LAP 1", "+1 mm", "ffd24a")]
    if F.u > F.D * .3: rows.append(("LAP 2", "+2 mm", "ffb24a"))
    if F.u > F.D * .6: rows.append(("LAP 3", "+4 mm", "ff6a4a"))
    panel(c, 1300, 140, rows, 460)


@S("c10_n3", "two")
def j07_laps(F):
    c = F.dark((.05, .05, .09))
    (bx, by), a = track_at(BOLT_D); c.save(); c.translate(W / 2 - bx * 3, 640 - by * 3); c.scale(3, 3)
    coaster(c, 0, 0, 1., F.t, bolt=1.5, red=1); c.restore()
    big_word(c, W / 2, 220, "2 LAPS LEFT", "ff5a5a", fade_in(F.u, .1), 100)
    tag_at(F, "c10_n3", "breaks.", W / 2, 340, "THEN IT BREAKS", "ffd24a", 40)


@S("c10_max4")
def j08_shout(F):
    c = F.set("park_queue", (1400, 780, 1.45))
    F.ch(MAX, 1150, 1080, dict(face=1, expr="angry", ra=(2.5 + .2 * math.sin(F.t * 9), .3), la=(2.3 + .2 * math.sin(F.t * 9 + 1), .3)))   # both arms up, toward the operator
    F.ch(OPERATOR, 1600, 1080, dict(face=-1, expr="neutral"))
    c.new_path(); rrect(c, 1660, 900, 120, 180, 8); fill(c, C("3a3e48")); c.new_path(); c.arc(1720, 930, 14, 0, 7); fill(c, C("4ac860"))     # dispatch podium
    c = F.screen(); tag(c, 380, 240, "STOP THE RIDE!", "ff5a5a", fade_in(F.u, .2), 44)


@S("c10_tyler3")
def j09_tyler(F):
    c = F.set("park_queue", cu(1100, 1080, 2.2, 395), cu(1100, 1080, 2.35, 395))
    F.ch(TYLER, 1100, 1080, dict(face=0, expr="smug", look=(-1, 0), la=POCKET, ra=POCKET))
    c = F.screen(); tag(c, 1500, 240, "BRAND NEW", "ffd24a", fade_in(F.u, .3), 40)


@S("c10_n4")
def j10_laugh(F):
    c = F.set("park_queue", (1500, 800, 1.6))
    F.ch(OPERATOR, 1600, 1080, dict(face=-1, expr="happy", mouth="grin", ra=(1.0, 1.6)))
    F.ch(MAX, 1320, 1080, dict(face=1, expr="worried", ra_to=(1450, 1080 - 240)))


@S("c10_n4", "train")
def j11_climb(F):
    c = F.set("park", (700, 700, 1.25))
    park_coaster(F, train=lerp(350, 650, F.p))
    c = F.screen(); tag(c, 1550, 240, "CLIMBING", "ffd24a", fade_in(F.u, .2), 40)


@S("c10_n4", "best")
def j12_omar_lift(F):
    c = F.set("sky_high", (1200, 640, 1.0))
    lift_rail(c, 1200, 760, F.t)
    p0 = rail_pt(1200, 760, -40); c.save(); c.translate(p0[0] - _NX * 4, p0[1] - _NY * 4); c.rotate(LIFT_A); c.translate(-950, -750)   # car ON the rail, tilted with the lift
    sit_side(F, LENA, 860, 700, 1, chair=False, p=dict(expr="worried", look=(1, -.4)))
    sit_side(F, OMAR, 1030, 700, 1, chair=False, p=dict(expr="sad", look=(-1, .2)))
    car_big(c, 950, 750, 1., "4ac88a"); lap_bar(c, 865, 580); lap_bar(c, 1035, 580)
    c.restore()
    c = F.screen(); name_card(c, 80, 60, "OMAR", "your best friend. last car.", "4ad8a0", fade_in(F.u, .3))


# ---------------------------------------------------------------- one geometry for the whole hang → climb → catch sequence
RCX, RCY = 1150, 560
_NX, _NY = -math.sin(LIFT_A), math.cos(LIFT_A)


def _max_pose(lx, yb, reach, tgt, expr="determined"):
    hx = lerp(lx - 54, lx - 10, reach); hip = (hx, yb - .37 * 360 - 30)
    return hx, dict(face=1, expr=expr, look=(1, .5), lean=.6 * reach, noshadow=1,
                    ll=leg_ik(hip, (lx + 4, yb + 2), .19 * 360, .185 * 360, 1), rl=leg_ik(hip, (lx + 30, yb - 58), .19 * 360, .185 * 360, 1),
                    la_to=(lx - 38, yb - 395 + 60 * reach), ra_to=(lerp(lx + 38, tgt[0], reach), lerp(yb - 385, tgt[1], reach)))


_GEO = {}


def _geo():
    """lx = ladder x, yb = Max's foot rung, G = the point Max's fully stretched hand reaches (where he catches Omar's wrist),
    hl/hr = Omar's hands on the underside rail before he slips (left hand straight above G, 70 px higher)."""
    if _GEO: return _GEO["v"]
    lx, yb0 = 1040, 800; far = (lx + 600, yb0 - 260)
    sf = surf(10, 10); cc = cairo.Context(sf)
    hx, q = _max_pose(lx, yb0, 1., far); h0 = draw_char(cc, MAX, hx, yb0 - 30, 360, q, 0.)["hands"]["ra"]
    ry = _rail_y_at(h0[0]); yb = yb0 + (ry + 70 - h0[1])
    G = (h0[0], ry + 70)
    hl = (G[0], ry); hr = (G[0] + 90, _rail_y_at(G[0] + 90))
    _GEO["v"] = (hl, hr, G, lx, yb); return _GEO["v"]


def _rail_y_at(x):
    return RCY + _NY * 50 + (x - RCX - _NX * 50) * math.tan(LIFT_A)


def _scene(F):
    """rail + support column + maintenance ladder bolted to it"""
    hl, hr, G, lx, yb = _geo(); c = F.c
    lift_rail(c, RCX, RCY, F.t)
    line(c, [(lx - 70, _rail_y_at(lx - 70) - 30), (lx - 70, 1400)], C("8a96a8"), 30)              # column the ladder is bolted to
    ladder(c, lx, 1400, yb - 440)                                                                 # runs up past the track to the service walkway
    c.rectangle(lx - 110, yb - 452, 150, 14); fill(c, C("9aa6b8"))
    for y in range(int(yb - 400), 1400, 180): line(c, [(lx - 70, y), (lx - 45, y)], C("5a6474"), 8)   # brackets
    return hl, hr, G, lx, yb


def _omar_on_rail(F, hl, hr, expr="shock", slip=0.):
    """hanging by the LEFT hand from the rail underside; the right hand claws up toward the rail but can't get a grip"""
    reach = (hl[0] + OX + 85 + 10 * math.sin(F.t * 5), hl[1] - 30 + 8 * math.cos(F.t * 4))     # up-RIGHT, clear of his face
    _omar_at(F, (hl[0], hl[1] + 22 * slip), expr, ra_to=reach)


OX = 75                                  # Omar hangs 75 px right of the grip so his raised LEFT arm never crosses his face


def _omar_at(F, grip, expr="shock", ra_to=None):
    """Omar hanging from his left wrist at grip (arm straight, up-left so it never crosses his face)"""
    sx = OX - 16; vy = math.sqrt(max(1., (.335 * 352) ** 2 - sx ** 2)); y = grip[1] + vy + .665 * 352
    q = dict(face=0, expr=expr, la_to=grip, ra=(.5, .4), ll=(.2, .3), rl=(-.1, .2), noshadow=1, look=(-.6, -.5))
    if ra_to: q["ra_to"] = ra_to
    F.ch(OMAR, grip[0] + OX, y, q)


def _omar_falling(F, hl, fall):
    _omar_at(F, (hl[0], hl[1] + fall))


def _max_ladder(F, lx, yb, reach, G, expr="determined", nose=0.):
    """Max on the ladder: left foot on a rung, right foot hooked behind the next rung, left hand on the ladder rail, right hand → G"""
    hx, q = _max_pose(lx, yb, reach, G, expr)
    if nose > 0: q["mouth"] = "line"
    r = F.ch(MAX, hx, yb - 30, q)
    if nose > 0:
        hxh, hyh = r["head"]; R_ = r["R"]; line(F.c, [(hxh + R_ * .52, hyh + R_ * .28), (hxh + R_ * .5, hyh + R_ * (.28 + .4 * nose))], C("d82a2a"), R_ * .1)
    return r


# ================================================================ c11 the rescue
@S("c11_n1")
def k01_run(F):
    c = F.set("park", (600, 900, 1.5))
    x, d = walk_x(F, 1100, 380); F.ch(MAX, x, 1250, walk_pose(d, -1, 300, run=True, expr="determined"), 300)
    booth_hut(c)
    c = F.screen(); tag(c, 1450, 240, "CONTROL BOOTH", "ffd24a", fade_in(F.u, .2), 40)


@S("c11_n1", "emergency")
def k02_button(F):
    c = F.set("booth", (1200, 760, 1.5))
    smash = lt(F, "c11_n1", "break"); press = lt(F, "c11_n1", "hit")
    estop(c, 1300, 840, .9, glass=0 if F.u > smash else 1, pressed=1 if F.u > press else 0)
    reach = (1300, 840) if F.u > smash - .2 else (1180, 900)
    F.ch(MAX, 1020, YF, dict(face=1, expr="determined", ra_to=reach, look=(1, .2)))
    if smash <= F.u < smash + .3: flash(F, smash, .2)
    c = F.screen(); tag_at(F, "c11_n1", "hit", 1550, 240, "STOP ✓", "c6ff4a", 44)


@S("c11_n2")
def k03_stop(F):
    c = F.set("park", (900, 600, 1.2))
    d = lerp(LIFT_END - 260, LIFT_END + 10, ramp(F.u, 0, 1.2))
    park_coaster(F, train=d)
    c = F.screen(); tag_at(F, "c11_n2", "works.", 1500, 240, "IT WORKS ✓", "c6ff4a", 44)


@S("c11_n2", "then")
def k04_snap(F):
    c = F.set("park", (900, 560, 1.6)); shake(F, 10, 0, .5)
    snap = lt(F, "c11_n2", "breaks")
    q = ramp(F.u, snap, F.D + .5)
    if F.u < snap: last = None
    else:
        (x, y), a = track_at(LIFT_END + 10 - 330 - 300 * q); last = (x, y, a)
    park_coaster(F, train=LIFT_END + 10, last_off=last, crowd=False)
    if snap <= F.u < snap + .4:
        (x, y), a = cpt(LIFT_END + 10 - 300); glow(c, x, y, 120, "ffe8a0", .8); flash(F, snap, .2)
    c = F.screen(); tag_at(F, "c11_n2", "breaks", 1500, 240, "LAST CAR: LOOSE", "ff5a5a", 40)


@S("c11_n3")
def k05_rollback(F):
    c = F.set("park", (700, 700, 1.4))
    q = ramp(F.u, 0, 1.3); dd = lerp(LIFT_END - 630, CAR_BACK_D, q)
    (x, y), a = track_at(dd); park_coaster(F, train=LIFT_END + 10, last_off=(x, y, a), crowd=False)
    caught = q >= 1
    if caught and F.u < 2.0: c_ = F.screen(); big_word(c_, 1300, 400, "CLACK!", "ffd24a", fade_in(F.u, 1.3), 120)


@S("c11_n3", "but")
def k06_thrown(F):
    c = F.set("sky_high", (1200, 640, 1.0))
    hl, hr, G, lx, yb = _scene(F)
    q = ramp(F.u, 0, .6)
    if q < 1:
        F.ch(OMAR, lerp(1500, hl[0] + OX, q), lerp(250, hl[1] + .97 * 352, q), dict(face=0, expr="shock", la=(2.6, .2), ra=(2.6, .2), rot=(1.5 * (1 - q), (1300, 400)), noshadow=1))
    else: _omar_on_rail(F, hl, hr)
    c = F.screen(); tag(c, 380, 240, "THROWN OUT", "ff5a5a", fade_in(F.u, .2), 40)


@S("c11_n3", "now")
def k07_twenty(F):
    c = F.set("park", (700, 760, 1.15))
    (x, y), a = track_at(CAR_BACK_D); park_coaster(F, train=LIFT_END + 10, last_off=(x, y, a), last_riders=1)
    (hx, hy), _ = cpt(CAR_BACK_D + 120); draw_char(c, OMAR, hx + 8, hy + 82, 70, dict(face=0, expr="shock", la_to=(hx - 4, hy + 12), ra_to=(hx + 18, hy + 6), noshadow=1), F.t)
    line(c, [(hx + 120, hy), (hx + 120, CY0)], (1, 1, 1, .7), 3); c.save(); c.set_dash([10, 8]); c.restore()
    c = F.screen(); big_word(c, 1300, 420, "20 METERS", "ff5a5a", fade_in(F.u, .3), 90)


@S("c11_omar4")
def k08_omar_cu(F):
    c = F.set("sky_high", (1250, 760, 1.7), (1250, 770, 1.8))
    hl, hr, G, lx, yb = _scene(F); _omar_on_rail(F, hl, hr)


@S("c11_n4")
def k09_ladder(F):
    c = F.set("sky_high", (1150, 800, 1.3), (1150, 760, 1.3))
    hl, hr, G, lx, yb = _scene(F)
    y = lerp(1480, yb, ramp(F.u, 0, F.D * .9))
    climb(F, MAX, lx, y, F.u * 2.2, p=dict(expr="determined", look=(1, -.6)))
    _omar_on_rail(F, hl, hr)
    c = F.screen(); tag_at(F, "c11_n4", "burning.", 1550, 240, "ARMS: BURNING", "ff8a5a", 38)
    tag_at(F, "c11_n4", "not", 1550, 320, "STRENGTH: NORMAL", "ffd24a", 34)


@S("c11_n4", "then")
def k10_slip(F):
    c = F.set("sky_high", (1230, 560, 2.4), (1230, 560, 2.6))
    hl, hr, G, lx, yb = _scene(F)
    _max_ladder(F, lx, yb, 0., G)
    _omar_on_rail(F, hl, hr, slip=ramp(F.u, .2, F.D))
    c = F.screen(); tag(c, 380, 240, "SLIPPING", "ff5a5a", fade_in(F.u, .2), 40)


@S("c11_n5")
def k11_hundred(F):
    c = F.set("sky_high", (1150, 640, 1.6), (1150, 640, 1.75))
    hl, hr, G, lx, yb = _scene(F)
    _max_ladder(F, lx, yb, 0., G, "shock"); _omar_falling(F, hl, 20 + 6 * F.u)
    c = F.screen(); time_tint(c, 1.2); speed_meter(c, 1700, 220, 10 + 90 * ramp(F.u, .2, 1.5), a=1)


@S("c11_n5", "his")
def k12_threads(F):
    c = F.set("sky_high", (1250, 600, 2.8), (1250, 600, 3.0))
    hl, hr, G, lx, yb = _scene(F)
    _max_ladder(F, lx, yb, 0., G, "shock"); _omar_falling(F, hl, 30 + 6 * F.u)
    c = F.screen(); time_tint(c, 1.2); tag(c, 380, 240, "FEW CM / SECOND", "8af0ff", fade_in(F.u, .2), 36)
    tag_at(F, "c11_n5", "thread", 380, 320, "EVERY THREAD", "8af0ff", 36)


@S("c11_n6")
def k13_plan(F):
    c = F.set("sky_high", (1150, 640, 1.6))
    hl, hr, G, lx, yb = _scene(F)
    _max_ladder(F, lx, yb, .12 * ramp(F.u, 0, F.D), G); _omar_falling(F, hl, 40 + 6 * F.u)
    c = F.screen(); time_tint(c, 1.)
    ticks(c, F, "c11_n6", [("time.", "TIME ✓"), ("moment,", "THE MOMENT ✓"), ("angle.", "THE ANGLE ✓")], x=380, y=240, size=38)


@S("c11_n6", "you", n=3)
def k14_grab(F):
    c = F.set("sky_high", (1150, 640, 1.6), (1180, 640, 1.75))
    hl, hr, G, lx, yb = _scene(F)
    reach = ramp(F.u, .1, F.D * .8); fall = lerp(50, 70, reach)
    r = _max_ladder(F, lx, yb, reach, G)
    if reach < 1: _omar_falling(F, hl, fall)
    else: _omar_at(F, r["hands"]["ra"])
    c = F.screen(); time_tint(c, 1 - .4 * ramp(F.u, F.D * .8, F.D))
    tag_at(F, "c11_n6", "wrist.", 1550, 240, "GOT HIM ✓", "c6ff4a", 44)


@S("c11_n7")
def k15_weight(F):
    c = F.set("sky_high", (1150, 660, 1.7), (1150, 680, 1.6)); shake(F, 6, 0, .4)
    hl, hr, G, lx, yb = _scene(F)
    sag = 12 * ramp(F.u, 0, .4); Gs = (G[0] - 4, G[1] + sag)
    r = _max_ladder(F, lx, yb, 1., Gs, "determined", ramp(F.u, .5, 1.5))
    _omar_at(F, r["hands"]["ra"])
    c = F.screen(); tag_at(F, "c11_n7", "weight", 1500, 240, "FULL WEIGHT", "ff8a5a", 38)
    tag_at(F, "c11_n7", "blood", 1500, 320, "100x COST", "ff5a5a", 34)


@S("c11_n7", "below")
def k16_firetruck(F):
    c = F.set("park", (700, 760, 1.15))
    (x, y), a = track_at(CAR_BACK_D); park_coaster(F, train=LIFT_END + 10, last_off=(x, y, a), last_riders=1)
    (hx, hy), _ = cpt(CAR_BACK_D + 120)
    draw_char(c, OMAR, hx + 8, hy + 90, 70, dict(face=0, expr="shock", la=(2.7, .1), ra_to=(hx - 10, hy + 20), noshadow=1), F.t)
    fire_truck(c, 1050, 1300, .55, -1, F.t, ramp(F.u, 0, F.D) * .55)
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, ramp(F.u, F.D - .8, F.D)); c.fill()


# ================================================================ c12 hospital
@S("c12_n1")
def l01_wake(F):
    c = F.set("hospital", (1150, 800, 1.55), (1150, 800, 1.62))
    c.save(); c.translate(2240, 0); c.scale(-1, 1); hospital_bed(c, 820, 1420, YF); c.restore()
    in_bed(F, MAX, 1330, YF - 146, p=dict(expr="tired"), col="dce6f0")
    sit_side(F, OMAR, 1600, YF, -1, p=dict(expr="sad", look=(-1, .3)))
    c = F.screen(); stamp(c, "NEXT MORNING", fade_in(F.u, .1), "ffd24a"); tag(c, 1550, 300, "OMAR: ALL NIGHT", "4ad8a0", fade_in(F.u, .8), 36)


@S("c12_omar5")
def l02_omar(F):
    c = F.set("hospital", cu(1600, YF, 2.3, 352), cu(1600, YF, 2.45, 352))
    sit_side(F, OMAR, 1600, YF, -1, p=dict(expr="worried", look=(-1, .3)))


@S("c12_max5")
def l03_max(F):
    c = F.set("hospital", (1380, 940, 2.4), (1380, 940, 2.55))
    c.save(); c.translate(2240, 0); c.scale(-1, 1); hospital_bed(c, 820, 1420, YF); c.restore()
    in_bed(F, MAX, 1330, YF - 146, p=dict(expr="happy"), col="dce6f0")


@S("c12_n2")
def l04_reyes(F):
    c = F.set("hospital", (1200, 800, 1.45))
    c.save(); c.translate(2240, 0); c.scale(-1, 1); hospital_bed(c, 820, 1420, YF); c.restore()
    in_bed(F, MAX, 1330, YF - 146, p=dict(expr="neutral"), col="dce6f0")
    F.ch(REYES, 1620, YF, dict(face=-1, expr="neutral", la=(1.0, 1.4), hold={"la": lambda c_, hp, a: (c_.new_path(), rrect(c_, hp[0] - 50, hp[1] - 60, 70, 90, 6), fill(c_, C("e8ecf0")))}))
    c = F.screen(); tag(c, 380, 240, "100x: FORBIDDEN", "ff5a5a", fade_in(F.u, .5), 38)


@S("c12_n2", "and")
def l05_listen(F):
    c = F.set("cafeteria", (1200, 860, 1.45))
    sit_side(F, MAX, 950, YF, 1, hands_on=1030, p=dict(expr="happy"))
    table_between(F, 1030, 1450, YF)
    sit_side(F, OMAR, 1530, YF, -1, hands_on=1450, p=dict(expr="happy", talk=1))
    c = F.screen(); bubble(c, 1500, 330, "...and THEN he said...", 30, (0, 1), 1); tag(c, 380, 240, "LISTENING ✓", "c6ff4a", fade_in(F.u, .4), 38)


@S("c12_n3")
def l06_closed(F):
    c = F.set("park", (800, 760, 1.2))
    park_coaster(F, train=None, crowd=False)
    for k in range(5): c.rectangle(500 + k * 140, 1000, 120, 24); fill(c, C("f0c020") if k % 2 else C("1a1a1e"))
    for px in (500, 1180): line(c, [(px, 990), (px, 1060)], C("3a3e48"), 8)
    c.new_path(); rrect(c, 640, 860, 380, 110, 10); fill(c, (1, 1, 1)); font(c, 40); text(c, "CLOSED", 720, 900, C("d82a2a")); font(c, 26); text(c, "FOR REPAIRS", 735, 945, C("3a3a40"))
    line(c, [(830, 970), (830, 1000)], C("3a3e48"), 8)


@S("c12_n3", "the", n=2)
def l07_letter(F):
    c = F.dark((.12, .1, .08))
    c.new_path(); rrect(c, 560, 140, 800, 760, 8); fill(c, C("f6f2e8"))
    font(c, 40); text(c, "SKY LOOP PARK", 620, 230, C("c83a4a")); font(c, 30)
    for k, l_ in enumerate(("Dear Max,", "You were right about the bolt.", "We are sorry we did not listen.", "Thank you for saving everyone.", "", "Free tickets for life.")):
        text(c, l_, 620, 330 + k * 60, C("2a2a34"))


@S("c12_n3", "tyler")
def l08_tyler_comes(F):
    c = F.set("hospital", (1200, 800, 1.45))
    c.save(); c.translate(2240, 0); c.scale(-1, 1); hospital_bed(c, 820, 1420, YF); c.restore()
    in_bed(F, MAX, 1330, YF - 146, p=dict(expr="shock"), col="dce6f0")
    x, d = walk_x(F, 2000, 1640, 0, F.D * .7)
    F.ch(TYLER, x, YF, walk_pose(d, -1, 395, expr="worried", ra=(1.2, 1.3), hold={"ra": lambda c_, hp, a: basketball(c_, hp[0] - 20, hp[1] - 30, 38)}) if F.u < F.D * .7 else
         dict(face=-1, expr="worried", ra=(1.2, 1.3), hold={"ra": lambda c_, hp, a: basketball(c_, hp[0] - 20, hp[1] - 30, 38)}))


@S("c12_tyler4")
def l09_thanks(F):
    c = F.set("hospital", cu(1640, h=395), cu(1640, z=2.65, h=395))
    F.ch(TYLER, 1640, YF, dict(face=-1, expr="happy", ra_to=(1500, YF - 240), hold={"ra": lambda c_, hp, a: basketball(c_, hp[0] - 30, hp[1] - 10, 40)}))
    c = F.screen(); tag(c, 600, 240, "SIGNED BY THE TEAM", "ffd24a", fade_in(F.u, .3), 36)


# ================================================================ c13 cliffhanger
@S("c13_n1")
def m01_games(F):
    c = F.set("living_room", (1200, 850, 1.7))
    game_tv(c, 1560, YF - 330, 360, 210, F.t, .3)
    c.rectangle(1420, YF - 210, 280, 210); fill(c, C("5a4a3a"))
    sit_side(F, MAX, 950, YF, 1, p=dict(expr="smug", la_to=(1035, YF - 200), ra_to=(1050, YF - 196), look=(1, -.3)), col="7a5a8a")
    controller(c, (1045, YF - 198), .7)
    sit_side(F, OMAR, 1200, YF, 1, p=dict(expr="happy", mouth="grin", la_to=(1285, YF - 198), ra_to=(1300, YF - 196), look=(1, -.3)), col="7a5a8a")
    controller(c, (1295, YF - 198), .7)
    c = F.screen(); stamp(c, "ONE WEEK LATER", fade_in(F.u, .1), "ffd24a")
    tag_at(F, "c13_n1", "purpose.", 380, 300, "LOSING ON PURPOSE", "8af0ff", 34)


@S("c13_n2")
def m02_weather(F):
    c = F.dark((.04, .05, .1)); tv_frame(c, lambda c_, x, y, w, h: weather_map(c_, x, y, w, h, F.t))


@S("c13_n2", "and")
def m03_smile(F):
    c = F.set("living_room", cu(1200, h=352), cu(1200, z=2.7, h=352))
    F.ch(OMAR, 1200, YF, dict(face=-1, expr="smug", mouth="grin", look=(-1, 0)))


@S("c13_omar6")
def m04_offer(F):
    c = F.set("living_room", (1150, 820, 1.6))
    sit_side(F, MAX, 1000, YF, 1, p=dict(expr="shock"), col="7a5a8a")
    sit_side(F, OMAR, 1300, YF, -1, p=dict(expr="smug", mouth="grin"), col="7a5a8a")


@S("c13_n3")
def m05_end(F):
    c = F.set("busstop_storm", (1350, 820, 1.4))
    on = int(F.t * 2.3) % 5 == 0
    grip = stop_sign(c, 1400, SW, .95, glow_a=.6 if on else 0)
    F.ch(OMAR, 1305, SW, dict(face=1, expr="smug", la_to=(grip[0] - 6, grip[1] - 30), ra_to=(grip[0] - 4, grip[1] + 10), look=(1, -.6)))
    if on: lightning(c, 1100, -100, 1400, SW - 400, int(F.t * 5) % 4 + 1, .9, 12)
    c = F.screen(); rain_fx(c, F.t, 380, 4, .6)
    tag_at(F, "c13_n3", "comments.", 380, 240, "WHAT WOULD YOU DO?", "c6ff4a", 38)


@S("c13_n3", "subscribe,")
def m06_sub(F):
    c = F.set("busstop_storm", (1400, 760, 1.9), (1400, 760, 2.05))
    on = int(F.t * 2.3) % 4 == 0
    grip = stop_sign(c, 1400, SW, .95, glow_a=.7 if on else 0)
    F.ch(OMAR, 1305, SW, dict(face=1, expr="smug", mouth="grin", la_to=(grip[0] - 6, grip[1] - 30), ra_to=(grip[0] - 4, grip[1] + 10), look=(1, -.6)))
    c = F.screen(); rain_fx(c, F.t, 380, 4, .6)
    if on: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, .25); c.fill()
    a = fade_in(F.u, .1); c.push_group(); c.new_path(); rrect(c, 120, 170, 360, 90, 20); fill(c, C("e8322a")); font(c, 40); text(c, "SUBSCRIBE", 170, 230, (1, 1, 1)); c.pop_group_to_source(); c.paint_with_alpha(a)
    tag_at(F, "c13_n3", "omar", 300, 330, "PART 2: OMAR", "ffd24a", 38)
