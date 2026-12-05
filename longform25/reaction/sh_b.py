"""reaction c05–c08: dodgeball vs Tyler, viral video, game + batting cage + coach, city hero (pot, stroller), fame, Dr Reyes."""
from rshlib import *


def team(F_, xs, face, seed, out=()):
    for k, x in enumerate(xs):
        if k in out: continue
        F_.ch(extra(seed + k), x, YF, dict(face=face, expr="determined", la=(.5, .6), ra=(.5, .6)))


# ================================================================ c05 dodgeball
@S("c05_n1")
def e01_teams(F):
    c = F.set("gym", (1200, 820, 1.15), (1200, 820, 1.22))
    team(F, [620, 760], 1, 60); F.ch(MAX, 900, YF, dict(face=1, expr="worried"))
    F.ch(TYLER, 1520, YF, dict(face=-1, expr="smug", ra=(1.0, 1.6), hold={"ra": lambda c_, hp, a: dodgeball(c_, hp[0], hp[1] - 30, 30)}))
    team(F, [1660, 1800], -1, 70)
    for k in range(4): dodgeball(c, 1050 + k * 100, YF - 30, 30, col=["d83a3a", "3a6ad8"][k % 2])
    line(c, [(1200, YF - 60), (1200, YF + 40)], (1, 1, 1, .6), 6)
    c = F.screen(); stamp(c, "GYM CLASS - DODGEBALL", fade_in(F.u, .1), "ffd24a")


@S("c05_n1", "throws")
def e02_windup(F):
    c = F.set("gym", med(1500, z=1.7), med(1480, z=1.85))
    wind = F.u < .9; q = clamp((F.u - .9) / .25)
    r = F.ch(TYLER, 1500, YF, dict(face=-1, expr="angry", lean=(.15 if wind else -.25), ra=(2.7, .6) if wind else (1.5, 0), la=(1.2, .4)))
    hp = r["hands"]["ra"]
    if wind: dodgeball(c, hp[0] + 10, hp[1] - 25, 32)
    else: dodgeball(c, hp[0] - 600 * q, hp[1], 32, F.t * 9, blur=1.5, vx=-900)
    c = F.screen(); tag(c, 420, 240, "AS HARD AS HE CAN", "ff5a5a", fade_in(F.u, .4), 36)


@S("c05_n2")
def e03_catch(F):
    c = F.set("gym", cu(1000), cu(1000, z=2.65))
    q = ramp(F.u, 0, 1.0)
    bx = lerp(1600, 1150, q); r = F.ch(MAX, 1000, YF, dict(face=1, expr="neutral", ra_to=(1120 if q >= 1 else lerp(1050, 1120, q), YF - 300), look=(1, -.1)))
    hp = r["hands"]["ra"]
    dodgeball(c, bx if q < 1 else hp[0] + 22, YF - 300 if q < 1 else hp[1] - 4, 32)
    c = F.screen(); time_tint(c, .6); tag_at(F, "c05_n2", "one", 1500, 260, "ONE HAND ✓", "c6ff4a", 40)


@S("c05_n2", "whole")
def e04_quiet(F):
    c = F.set("gym", (1200, 760, 1.35))
    crowd_row(F, [700, 860, 1020, 1380, 1540, 1700], YF, seed=81, faces=[1, 1, 1, -1, -1, -1], expr="shock")
    c = F.screen(); big_word(c, W / 2, 260, "...", "ffffff", fade_in(F.u, .2), 120); tag(c, W / 2, 380, "SILENCE", "8af0ff", fade_in(F.u, .4), 40)


@S("c05_tyler2")
def e05_get_him(F):
    c = F.set("gym", cu(1500, h=395), cu(1500, z=2.65, h=395))
    F.ch(TYLER, 1500, YF, dict(face=-1, expr="angry", ra_to=(1290, YF - 330), la=DOWN))     # face left + arm points left at Max
    c = F.screen(); tag(c, 600, 240, "LUCKY?", "ff5a5a", fade_in(F.u, .3), 44)


SIX = [(1650, 520), (1700, 640), (1620, 760), (1750, 880), (1680, 420), (1600, 950)]


@S("c05_n3")
def e06_six(F):
    c = F.set("gym", (1250, 780, 1.3))
    q = ramp(F.u, 0, F.D)
    step = ramp(F.u, F.D * .35, F.D * .55); duck = pulse(F.u, F.D * .75, .5)
    mx = 900 - 90 * step
    F.ch(MAX, mx, YF, dict(face=1, expr="determined", look=(1, -.2), kneel=1 if duck > .5 else 0, la=(1.0, .8), ra=(1.0, .8)))
    for k, (x0, y0) in enumerate(SIX):
        bx = lerp(x0, 760 + k * 25, q * (.75 + .05 * k)); by = lerp(y0, YF - 200 - k * 30, q)
        dodgeball(c, bx, by, 30, F.t * 2 + k, col=["d83a3a", "3a6ad8", "e8b030"][k % 3])
    c = F.screen(); time_tint(c, .7)
    tag(c, 380, 240, "6 BALLS", "ff5a5a", 1, 40); tag(c, 1550, 240, "LIKE BALLOONS", "8af0ff", fade_in(F.u, 1.), 36)


@S("c05_n3", "catch")
def e07_throwback(F):
    c = F.set("gym", (1300, 800, 1.3))
    th = F.u > .8; q = clamp((F.u - .8) / .5)
    r = F.ch(MAX, 900, YF, dict(face=1, expr="determined", ra=(2.6, .4) if not th else (1.5, 0), la=(1.0, .8), lean=-.1 if not th else .2))
    hp = r["hands"]["ra"]
    if not th: dodgeball(c, hp[0] + 8, hp[1] - 26, 30)
    else: dodgeball(c, lerp(hp[0], 1690, q), lerp(hp[1], YF - 250, q), 30, blur=1, vx=900)
    hit = q >= 1
    F.ch(extra(70), 1720, YF, dict(face=-1, expr="shock" if hit else "determined", rot=(.3 if hit else 0, (1720, YF)), la=(.5, .6), ra=(.5, .6)))
    if hit: stars_dizzy(c, (1720 + 60, YF - 330), 40, F.t)
    c = F.screen(); time_tint(c, .4)


@S("c05_n3", "then")
def e08_montage(F):
    c = F.set("gym", (1250, 780, 1.2))
    n = 1 + int(ramp(F.u, 0, F.D) * 5)
    F.ch(MAX, 800, YF, dict(face=1, expr="smug", ra=(1.5 + .9 * math.sin(F.t * 6), .2), la=(1.0, .8)))
    xs = [1500, 1650, 1800, 1950, 2100]
    for k, x in enumerate(xs):
        if k < n: F.ch(extra(70 + k), x, YF, dict(face=-1, floor=1, expr="sad"))
        else: F.ch(extra(70 + k), x, YF, dict(face=-1, expr="shock", la=(.5, .6), ra=(.5, .6)))
    F.ch(TYLER, 1350, YF, dict(face=-1, expr="shock", la=(.5, .6), ra=(.5, .6)))
    c = F.screen(); panel(c, 1350, 120, [("OUT", f"{n}", "c6ff4a"), ("HITS ON MAX", "0", "8af0ff")], 420)


@S("c05_n4")
def e09_last(F):
    c = F.set("gym", (1200, 780, 1.2), (1200, 790, 1.3))
    F.ch(MAX, 820, YF, dict(face=1, expr="determined", la=(.5, .6), ra=(.5, .6)))
    F.ch(TYLER, 1600, YF, dict(face=-1, expr="angry", ra=(1.0, 1.6), hold={"ra": lambda c_, hp, a: dodgeball(c_, hp[0], hp[1] - 30, 30)}))
    for k, x in enumerate((1880, 1990, 2100)): F.ch(extra(70 + k), x, YF, dict(face=-1, floor=1, expr="shock"))
    c = F.screen(); stamp(c, "90 SECONDS LATER", fade_in(F.u, .1), "ffd24a")
    tag_at(F, "c05_n4", "alone.", 1500, 260, "1 vs 1", "ff5a5a", 44)


@S("c05_n4", "let")
def e10_behind(F):
    c = F.set("gym", (1150, 820, 1.6))
    q = ramp(F.u, .2, 1.0); got = q >= 1
    r = F.ch(MAX, 900, YF, dict(face=1, expr="smug", la=(-.9, -.6) if got or q > .6 else (.3, .3), ra=(.5, .6), look=(1, 0)))   # back arm reaches behind the hips
    if not got: dodgeball(c, lerp(1700, 880, q), YF - 210 - 60 * math.sin(q * math.pi), 30, blur=.6, vx=-500)
    else: hp = r["hands"]["la"]; dodgeball(c, hp[0] - 20, hp[1], 30)
    c = F.screen(); time_tint(c, .4); tag_at(F, "c05_n4", "behind", 1500, 260, "BEHIND THE BACK ✓", "c6ff4a", 38)


@S("c05_n4", "tap")
def e11_tap(F):
    c = F.set("gym", med(1250), push(med(1250))[1])
    r = F.ch(TYLER, 1360, YF, dict(face=-1, expr="shock", la=DOWN, ra=DOWN))
    tap = .5 + .5 * math.sin(F.u * 8)
    r2 = F.ch(MAX, 1150, YF, dict(face=1, expr="happy", ra_to=(1340, YF - 300 - 12 * tap)))
    hp = r2["hands"]["ra"]; dodgeball(c, hp[0] + 18, hp[1] - 8, 28)


@S("c05_n5")
def e12_lena(F):
    c = F.set("gym", cu(1250, h=342), cu(1250, z=2.65, h=342))
    F.ch(LENA, 1250, YF, dict(face=1, expr="happy", ra=(1.3, 1.0), la=(1.2, 1.2), hold={"ra": lambda c_, hp, a: phone_hand(c_, hp, 1.6, rec=True)}))
    c = F.screen(); name_card(c, 80, 60, "LENA", "your class. always filming.", "c08aff", fade_in(F.u, .3))
    tag(c, 1500, 260, "● REC", "ff5a5a", fade_in(F.u, .2), 36)


@S("c05_n5", "by")
def e13_viral(F):
    c = F.dark((.16, .14, .24)); glow(c, W / 2, H / 2, 700, "9a6ad8", .3)
    views = counter_val(F.t, F.t - F.u + .2, F.t - F.u + F.D * .7, 0, 2000000)
    def scr(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("101014"))
        mini_scene(c_, x, y + 140, w, w * 9 / 16, "gym", lambda c2: draw_char(c2, MAX, 1100, YF, 360, dict(face=1, expr="smug", la=(-.9, -.6)), F.t), (1150, 820, 1.6))
        font(c_, 22); text(c_, "clumsiest kid in school", x + 20, y + 140 + w * 9 / 16 + 50, (1, 1, 1)); text(c_, "becomes a ninja overnight", x + 20, y + 140 + w * 9 / 16 + 80, (1, 1, 1))
        font(c_, 34); text(c_, f"{views} views", x + 20, y + 140 + w * 9 / 16 + 140, C("c6ff4a"))
        for k in range(5): c_.new_path(); rrect(c_, x + 20, y + 560 + k * 52, w - 40, 40, 10); c_.set_source_rgba(1, 1, 1, .08); c_.fill()
    phone_screen(c, F.t, scr)
    hearts(c, 1300, 700, F.t, 6, 1.4)


# ================================================================ c06 skills
@S("c06_n1")
def f01_game(F):
    c = F.set("living_room", (1150, 820, 1.55))
    F.ch(OMAR, 1300, YF, dict(face=-1, expr="smug", ra_to=(1190, YF - 230), hold={"ra": lambda c_, hp, a: (c_.new_path(), rrect(c_, hp[0] - 55, hp[1] - 70, 70, 96, 6), fill(c_, C("3a1a5a")), font(c_, 14), text(c_, "HARDEST", hp[0] - 50, hp[1] - 20, C("ffd24a")))}))
    F.ch(MAX, 1010, YF, dict(face=1, expr="smug", look=(1, 0)))
    c = F.screen(); tag(c, 1550, 240, "LEVEL: IMPOSSIBLE", "ff5a5a", fade_in(F.u, .5), 36)


@S("c06_n1", "finish")
def f02_win(F):
    c = F.set("living_room", (1200, 850, 1.7))
    boss = 1 - ramp(F.u, .2, F.D - .6); win = boss <= 0
    game_tv(c, 1560, YF - 330, 360, 210, F.t, boss, 0, win)
    c.rectangle(1420, YF - 210, 280, 210); fill(c, C("5a4a3a"))
    sit_side(F, MAX, 950, YF, 1, p=dict(expr="smug", la_to=(1035, YF - 200), ra_to=(1050, YF - 196), look=(1, -.3)), col="7a5a8a")
    controller(c, (1045, YF - 198), .7)
    sit_side(F, OMAR, 1200, YF, 1, p=dict(expr="shock", look=(1, -.3), la=DOWN, ra=DOWN), col="7a5a8a")
    c = F.screen(); tag(c, 380, 240, "HITS TAKEN: 0", "c6ff4a", 1, 38)


@S("c06_omar2")
def f03_omar(F):
    c = F.set("living_room", cu(1200, h=352), cu(1200, z=2.7, h=352))
    F.ch(OMAR, 1200, YF, dict(face=-1, expr="shock", la_to=(1080, YF - 260), ra=DOWN))
    c = F.screen(); panel(c, 1330, 140, [("OMAR", "8 MONTHS", "ff8a5a"), ("MAX", "12 MIN", "c6ff4a")], 460)


def _cage(F, swing=0., ball=None, trail=0., hit=False):
    c = F.c; pitch_machine(c, 1900, YF - 20, .9, F.t, 1 if ball and ball[0] > 1700 else 0)
    ang = lerp(-2.4, .4, ease(swing))                       # bat swings from behind the head to in front
    r = F.ch(MAX, 1000, YF - 20, dict(face=1, expr="determined", look=(1, -.1), la_to=(1060 + 70 * math.cos(ang) * .2, YF - 250), ra_to=(1050, YF - 240)))
    hp = r["hands"]["ra"]; bat(c, hp, ang, 1.0)
    if ball: baseball(c, ball[0], ball[1], 16, F.t * 9, trail, -1 if not hit else 1)


@S("c06_n2")
def f04_cage(F):
    c = F.set("batting_cage", (1400, 800, 1.3))
    q = (F.u % 1.3) / .3; ball = (lerp(1820, 1000, q), YF - 300) if q < 1 else None
    _cage(F, 0, ball, 1.)
    c = F.screen(); tag(c, 380, 240, "160 KM/H", "ff5a5a", 1, 44)
    tag_at(F, "c06_n2", "professional", 380, 320, "PROS MISS HALF", "ffd24a", 36)


@S("c06_n2", "for")
def f05_bubble(F):
    c = F.set("batting_cage", (1300, 820, 1.7))
    q = ramp(F.u, 0, F.D * .7); sw = ramp(F.u, F.D * .62, F.D * .75); hit = sw >= 1
    if not hit: ball = (lerp(1820, 1150, q), YF - 270)
    else: u = F.u - F.D * .75; ball = (1150 + 2000 * u, YF - 270 - 1200 * u)
    _cage(F, sw, ball, 0 if not hit else 1., hit)
    c = F.screen(); time_tint(c, 1 - .9 * hit)
    tag(c, 1500, 260, "LAZY SOAP BUBBLE", "8af0ff", fade_in(F.u, .4), 36)


@S("c06_n2", "hit")
def f06_every(F):
    c = F.set("batting_cage", (1350, 800, 1.35))
    ph = (F.u % .9) / .9; sw = ramp(ph, .45, .6)
    ball = (lerp(1820, 1150, ph / .6), YF - 270) if ph < .6 else (1150 + 2400 * (ph - .6), YF - 270 - 1400 * (ph - .6))
    _cage(F, sw, ball, 1., ph >= .6)
    n = int(F.u / .9) + 1; c = F.screen(); panel(c, 1350, 130, [("HITS", f"{n * 10}/{n * 10}", "c6ff4a")], 380)


@S("c06_coach1")
def f07_coach(F):
    c = F.set("batting_cage", cu(1300, h=400), cu(1300, z=2.6, h=400))
    F.ch(COACH, 1300, YF, dict(face=-1, expr="shock", la=(1.0, 1.4), ra=(.3, .2), look=(-1, 0), hold={"la": lambda c_, hp, a: (c_.new_path(), rrect(c_, hp[0] - 40, hp[1] - 60, 70, 90, 6), fill(c_, C("e8e0c8")))}))
    c = F.screen(); name_card(c, 80, 60, "COACH DIAZ", "30 years. never seen eyes like yours.", "6ab0ff", fade_in(F.u, .3))
    tag_at(F, "c06_coach1", "saturday.", 1500, 260, "TRIALS: SATURDAY", "ffd24a", 38)


@S("c06_n3")
def f08_lunch(F):
    c = F.set("cafeteria", (1200, 860, 1.5), (1150, 860, 1.65))
    sit_side(F, MAX, 1000, YF, 1, hands_on=1080, p=dict(expr="happy", mouth="open" if int(F.t * 6) % 2 else "small"))
    table_between(F, 1080, 1500, YF)
    n = 5 - int(ramp(F.u, .5, F.D) * 4); sandwiches(c, 1120, table_top_y(YF) - 2, n, 1.)
    sit_side(F, OMAR, 1580, YF, -1, hands_on=1500, p=dict(expr="shock"))
    c = F.screen(); tag(c, 380, 240, "5 SANDWICHES", "ffd24a", fade_in(F.u, .2), 38); tag(c, 1550, 240, "BRAIN = RACE CAR", "ff8a5a", fade_in(F.u, .8), 36)


@S("c06_n3", "every")
def f09_headache(F):
    c = F.set("bedroom_night", cu(1150), cu(1150, z=2.7))
    r = F.ch(MAX, 1150, YF, dict(face=0, expr="worried", la_to=(1110, YF - 330), ra_to=(1190, YF - 330)))
    pz = .5 + .5 * math.sin(F.t * 7); hx, hy = r["head"]
    for k in range(3):
        c.new_path(); c.arc(hx, hy, r["R"] * (1.3 + k * .25 + .1 * pz), 0, 7); c.set_source_rgba(1, .3, .3, .35 - k * .1); c.set_line_width(5); c.stroke()


# ================================================================ c07 city hero
@S("c07_n1")
def g01_city(F):
    c = F.set("city_street", (1250, 700, 1.05), (1250, 700, 1.12))
    x, d = walk_x(F, 500, 900); F.ch(MAX, x, SW, walk_pose(d, 1, 360, expr="happy"), )
    ox, od = walk_x(F, 1500, 1330); F.ch(OLDMAN, ox, SW, walk_pose(od, -1, 372, expr="neutral"))
    flower_pot(c, 1300, 391, .55)                                                          # on the 4th-floor balcony rail
    c = F.screen(); stamp(c, "SATURDAY MORNING", fade_in(F.u, .1), "ffd24a")


@S("c07_n1", "right")
def g02_pot_tips(F):
    c = F.set("city_street", (1300, 420, 2.4), (1300, 430, 2.6))
    ang = .5 * ramp(F.u, .1, F.D); flower_pot(c, 1300 + 30 * ang, 391 + 10 * ang, .55, ang)
    c = F.screen(); tag(c, 1500, 220, "4TH FLOOR", "ff8a5a", fade_in(F.u, .2), 38)


@S("c07_n2")
def g03_falling(F):
    c = F.set("city_street", (1250, 640, 1.25))
    py = lerp(420, 700, ramp(F.u, 0, F.D))                                                 # crawling down in slow motion
    flower_pot(c, 1330, py, .55, .5 + F.u * .3)
    F.ch(OLDMAN, 1330, SW, dict(face=-1, expr="neutral"))
    F.ch(MAX, 1100, SW, dict(face=1, expr="determined", look=(.5, -1)))
    c = F.screen(); time_tint(c, 1)
    ticks(c, F, "c07_n2", [("see", "SEE ✓"), ("think", "THINK ✓"), ("choose", "CHOOSE ✓")], x=380, y=240, size=38)


@S("c07_n2", "you")
def g04_pull(F):
    c = F.set("city_street", (1200, 800, 1.5), (1180, 800, 1.6))
    q = ramp(F.u, 0, .8); crash = F.u > 1.0
    ox = 1330 - 130 * q; mx = ox - 128                        # Max stays within arm's reach the whole time
    r = F.ch(OLDMAN, ox, SW, dict(face=-1, expr="shock", rot=(-.06 * q, (ox, SW)), la=(.5, .3), ra=(.4, .3)))
    up_arm = (ox - 8, SW - .6 * 372)                           # owner: Max must really HOLD the man — both hands on his upper arm
    F.ch(MAX, mx, SW, dict(face=1, expr="determined", lean=-.14 * q, ra_to=up_arm, la_to=(up_arm[0] - 6, up_arm[1] + 30)))
    if not crash: flower_pot(c, 1330, lerp(700, SW - 30, clamp((F.u - .2) / .8)), .55, .8)
    else: flower_pot(c, 1330, SW, .7, broken=clamp((F.u - 1.0) / .3))
    c = F.screen(); time_tint(c, .4 * (1 - crash))


@S("c07_n3")
def g05_stroller(F):
    c = F.set("city_street", (1250, 900, 1.25))
    q = ramp(F.u, .3, F.D); sx = 1500 + 120 * q; sy = lerp(SW, RD, q)
    stroller(c, sx, sy, .9, 1, F.t, 200 * (q < 1))
    car(c, 200 + 400 * q, RD + 60, 1.1, 1, "3a6ad8", F.t, 600)
    F.ch(extra(90), 1750, SW, dict(face=-1, expr="shock", la=(1.6, .2), ra=(1.4, .3)))
    c = F.screen(); tag(c, 380, 240, "TWO STREETS LATER", "ffd24a", fade_in(F.u, .1), 36)


@S("c07_n3", "you")
def g06_early(F):
    c = F.set("city_street", (1200, 900, 1.25))
    x, d = walk_x(F, 1000, 1450); y = lerp(SW, RD - 20, clamp(F.u / F.D))
    F.ch(MAX, x, y, walk_pose(d, 1, 360, run=True, expr="determined"))
    stroller(c, 1630, RD - 10, .9, 1, F.t, 30)
    car(c, 620 + 60 * F.p, RD + 60, 1.1, 1, "3a6ad8", F.t, 60)
    F.ch(extra(90), 1850, SW, dict(face=-1, expr="neutral"))                               # nobody else has even seen it
    c = F.screen(); time_tint(c, .4); tag(c, 380, 240, "STARTED FIRST", "c6ff4a", fade_in(F.u, .3), 38)


@S("c07_n4")
def g07_grab(F):
    c = F.set("city_street", (1450, 960, 1.6))
    grip = stroller(c, 1640, RD - 10, .9, 1, F.t, 0, happy=F.u > .8)
    F.ch(MAX, 1430, RD - 20, dict(face=1, expr="determined", ra_to=grip, la_to=(grip[0] - 10, grip[1] + 8), lean=-.1))
    stop = ramp(F.u, 0, .6); car(c, 820 + 160 * stop, RD + 60, 1.1, 1, "3a6ad8", F.t, 600 * (1 - stop))
    if F.u < 1.0:
        for k in range(3): line(c, [(560 + 160 * stop - k * 40, RD + 50), (400 + 160 * stop - k * 40, RD + 52)], (1, 1, 1, .5), 4)
    c = F.screen(); tag_at(F, "c07_n4", "laughs.", 1550, 240, "BABY: SAFE ✓", "c6ff4a", 38)


@S("c07_n4", "somebody")
def g08_filmed(F):
    c = F.set("city_street", cu(1500, SW, 2.3, 350), cu(1500, SW, 2.45, 350))
    F.ch(extra(93, 350), 1500, SW, dict(face=-1, expr="shock", ra=(1.3, 1.0), hold={"ra": lambda c_, hp, a: phone_hand(c_, hp, 1.6, rec=True)}))
    c = F.screen(); tag(c, 600, 240, "● REC", "ff5a5a", 1, 38)


@S("c07_news1")
def g09_news(F):
    def cast_(c_):
        draw_char(c_, NEWS, 1200, 1100, 380, dict(face=0, expr="happy", talk=1), F.t)
    news(F, "tv_studio", cast_, "FASTEST KID ALIVE?", "14-year-old saves 3 lives in one week", (1200, 800, 1.5))


@S("c07_news1", "saved")
def g10_footage(F):
    c = F.dark((.05, .06, .1))
    def draw(c_, x, y, w, h):
        def cast_(c2):
            stroller(c2, 1640, RD - 10, .9, 1, F.t, 0, happy=True)
            draw_char(c2, MAX, 1430, RD - 20, 360, dict(face=1, expr="happy", ra_to=(1514, RD - 195)), F.t)
            draw_char(c2, OLDMAN, 1100, SW, 372, dict(face=1, expr="happy", ra=(2.5, .3)), F.t)
        mini_scene(c_, x, y, w, h, "city_street", cast_, (1350, 940, 1.4))
        c_.rectangle(x, y + h - 90, w, 90); fill(c_, (0, 0, 0), .6); font(c_, 30); text(c_, "PHONE VIDEO - MAPLE ST.", x + 30, y + h - 32, (1, 1, 1))
    tv_frame(c, draw)
    tag(c, 1560, 160, "3 LIVES", "c6ff4a", fade_in(F.u, .3), 40)


# ================================================================ c08 fame
@S("c08_n1")
def h01_show(F):
    c = F.set("tv_studio", (1200, 820, 1.3))
    sit_side(F, NEWS, 900, 1060, 1, p=dict(expr="happy", ra=(1.3, .6)), col="c83a4a")
    sit_side(F, MAX, 1450, 1060, -1, p=dict(expr="happy"), col="c83a4a")
    c = F.screen(); tag(c, 380, 240, "MORNING SHOWS", "ffd24a", fade_in(F.u, .2), 38)
    tag(c, 1650, 120, "● LIVE", "ff5a5a", 1, 34)


@S("c08_n1", "racing")
def h02_sim(F):
    c = F.set("esports", (1250, 760, 1.5))
    wheel, hands = race_sim(c, 1000, YF - 40, 1., F.t, 4.0 * ramp(F.u, .3, F.D))
    sit_side(F, MAX, 980, YF - 40 - 112 + 70, 1, chair=False, p=dict(expr="determined", la_to=(wheel[0] - 20, wheel[1] + 10), ra_to=(wheel[0] + 20, wheel[1] + 30), look=(1, -.4)))
    F.ch(extra(95, 380), 1750, YF, dict(face=-1, expr="shock", la=DOWN, ra=DOWN))
    c = F.screen(); panel(c, 1350, 140, [("BEST DRIVER", "1:21.4", "ff8a5a"), ("MAX", f"1:{21.4 - 4.0 * ramp(F.u, .3, F.D):04.1f}", "c6ff4a")], 470)


@S("c08_n2")
def h03_check(F):
    c = F.set("esports", (1200, 800, 1.35))
    F.ch(MAX, 1050, YF, dict(face=0, expr="shock", la_to=(990, YF - 190), ra_to=(1110, YF - 190)))
    c.new_path(); rrect(c, 980, YF - 250, 360, 140, 10); fill(c, (1, 1, 1)); font(c, 50); text(c, "$1,000,000", 1000, YF - 162, C("2a8a4a"))
    F.ch(extra(96, 385), 1460, YF, dict(face=-1, expr="happy", la_to=(1335, YF - 190), ra=DOWN))
    c = F.screen(); tag(c, 380, 240, "ESPORTS TEAM", "8af0ff", fade_in(F.u, .2), 38)


@S("c08_n2", "shoe")
def h04_billboard(F):
    c = F.set("city_street", (1200, 600, 1.15))
    billboard(c, 860, 160, 700, 360, "FAST.", "MAX x BOLT SHOES")
    crowd_row(F, [600, 760, 1700, 1860], SW, seed=101, faces=[1, 1, -1, -1], expr="happy", phones=.5)


@S("c08_n2", "kids")
def h05_autograph(F):
    c = F.set("hallway", (1300, 820, 1.35))
    F.ch(MAX, 950, YF, dict(face=1, expr="happy", ra_to=(1062, YF - 222), la_to=(1035, YF - 200)))
    c.new_path(); rrect(c, 1030, YF - 250, 120, 80, 4); fill(c, C("f4f0e4")); line(c, [(1090, YF - 250), (1090, YF - 170)], C("c8c0b0"), 3)   # open notebook
    for k in range(3): line(c, [(1040, YF - 232 + k * 18), (1080, YF - 232 + k * 18)], C("9aa0b0"), 2)
    line(c, [(1062, YF - 222), (1078, YF - 205)], C("2a4ad0"), 5)                                    # pen
    for k, x in enumerate((1230, 1390, 1550)): F.ch(extra(110 + k), x, YF, dict(face=-1, expr="happy", la_to=(1150, YF - 215) if k == 0 else (x - 70, YF - 230)))
    tl = F.t > tw_("c08_n2", "even")
    F.ch(TYLER, 1720, YF, dict(face=-1, expr="worried" if tl else "neutral", look=(-1, .3), la_to=(1630, YF - 240)))
    c.new_path(); rrect(c, 1610, YF - 280, 26, 70, 3); fill(c, C("c83a3a"))      # Tyler holds up his notebook
    c = F.screen(); tag_at(F, "c08_n2", "even", 1550, 220, "EVEN TYLER", "ff6a5a", 40)


@S("c08_n3")
def h06_lab(F):
    c = F.set("lab", (1200, 820, 1.4))
    hit = [0, 4, 8, 1, 5, 9][int(F.t * 3) % 6]                       # the light he just pressed (within reach)
    line(c, [(1310, YF - 180), (1310, YF)], C("3a3e48"), 16); line(c, [(1230, YF), (1390, YF)], C("3a3e48"), 12)   # board stand
    light_board(c, 1310, YF - 330, F.t, 3., .85, hit)
    tx, ty = 1310 + (-165 + (hit % 4) * 110) * .85, YF - 330 + (-100 + (hit // 4) * 100) * .85
    F.ch(MAX, 1045, YF, dict(face=1, expr="determined", ra_to=(tx - 18, ty), look=(1, -.2)))
    F.ch(REYES, 1720, YF, dict(face=-1, expr="shock", la=(1.0, 1.4), hold={"la": lambda c_, hp, a: (c_.new_path(), rrect(c_, hp[0] - 50, hp[1] - 60, 70, 90, 6), fill(c_, C("e8ecf0")))}))
    c = F.screen(); name_card(c, 80, 60, "DR. REYES", "studies reaction speed", "8af0ff", fade_in(F.u, .4))


@S("c08_doctor1")
def h07_ms(F):
    c = F.set("lab", cu(1350, h=392), cu(1350, z=2.6, h=392))
    F.ch(REYES, 1350, YF, dict(face=-1, expr="shock", talk=0, la_to=(1230, YF - 330)))
    c = F.screen()
    rows = [("NORMAL", "250 ms", "ff8a5a")]
    if F.t > tw_("c08_doctor1", "you", 1): rows.append(("MAX", "25 ms", "c6ff4a"))
    if F.t > tw_("c08_doctor1", "scared,"): rows.append(("MAX SCARED", "100x ?", "ff5a5a"))
    panel(c, 120, 140, rows, 480)


@S("c08_doctor2")
def h08_warn(F):
    c = F.set("lab", cu(1350, h=392), cu(1350, z=2.6, h=392))
    F.ch(REYES, 1350, YF, dict(face=-1, expr="worried", la_to=(1240, YF - 280), ra=DOWN))
    c = F.screen(); q = ramp(F.u, .4, F.D * .7)
    c.new_path(); rrect(c, 300, 200, 70, 520, 35); fill(c, (1, 1, 1, .15)); c.new_path(); rrect(c, 300, 720 - 520 * q, 70, 520 * q, 35); fill(c, C("ff5a3a"))
    c.new_path(); c.arc(335, 760, 60, 0, 7); fill(c, C("ff5a3a")); font(c, 34); text(c, "BRAIN HEAT", 220, 870, C("ff8a5a"))
    tag_at(F, "c08_doctor2", "life", 1500, 240, "ONLY TO SAVE A LIFE", "ffd24a", 36)
