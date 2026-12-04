"""reaction c01–c04: cold open (rolling bus, frozen rain), clumsy Max, lightning at the bus stop, the slow world at home and in class."""
from rshlib import *


# ================================================================ c01 cold open
@shot(None, 0, 0.)
def a01_hill(F):
    c = F.set("hill_road", (1150, 640, 1.05), (1250, 660, 1.12))
    bx = 520 + 520 * F.p; (px, py), ang = hill_at(bx)
    school_bus(c, px, py + 8, .55, 1, F.t, 900, ang, lights=1)
    for k in range(3): line(c, [(px - 330 - k * 60, py - 80 - k * 18), (px - 420 - k * 60, py - 95 - k * 18)], (1, 1, 1, .35), 4)   # speed lines
    c = F.screen(); rain_fx(c, F.t)
    tag(c, 1500, 210, "NO BRAKES", "ff5a5a", fade_in(F.u, .3), size=46); tag(c, 1500, 290, "50 KM/H", "ffd24a", fade_in(F.u, .8), size=40)


@S("c01_n1", "little")
def a02_girl(F):
    c = F.set("street_rain", (1250, 1000, 1.9), (1250, 1000, 2.05))
    F.ch(GIRL, 1250, RD, dict(face=-1, expr="shock", la=(.6, .4), ra=(.5, .3), look=(-1, 0)))
    glow(c, 650, 1150, 260, "fff4c0", .55 * ramp(F.u, 0, F.D))               # bus headlight coming from the left
    c = F.screen(); rain_fx(c, F.t)


@S("c01_n1", "everyone")
def a03_crowd(F):
    c = F.set("street_rain", (1200, 900, 1.5))
    crowd_row(F, [700, 860, 1020, 1380, 1540, 1700], SW, seed=31, faces=[1, 1, 1, -1, -1, -1], expr="shock", cheer=.6)
    school_bus(c, 230 + 120 * F.p, RD + 40, .7, 1, F.t, 900, 0, lights=1)
    c = F.screen(); rain_fx(c, F.t)


@S("c01_n2")
def a04_calm(F):
    c = F.set("street_rain", cu(900, SW, 2.6), cu(900, SW, 2.75))
    F.ch(MAX, 900, SW, dict(face=1, expr="neutral", look=(1, .1)))
    c = F.screen(); slow_world(F, ramp(F.u, .2, 1.2))
    speed_meter(c, 1650, 230, 1 + 9 * ramp(F.u, .3, 1.3), a=fade_in(F.u, .3))
    if F.u > .6: name_card(c, 80, 60, "MAX", "you. 14 years old.", "8af0ff", fade_in(F.u, .6))


@S("c01_n2", "for", n=1)
def a05_bus_slow(F):
    c = F.set("street_rain", (700, 1000, 1.6))
    school_bus(c, 420 + 30 * F.p, RD + 40, .9, 1, F.t, 40, 0, lights=1)          # barely moving, wheels crawl
    F.ch(GIRL, 1250, RD, dict(face=-1, expr="shock", la=(.6, .4), ra=(.5, .3), look=(-1, 0)))
    c = F.screen(); slow_world(F, 1)
    tag(c, 1500, 200, "BUS: 50 KM/H", "ff5a5a", 1, 38); tag(c, 1500, 280, "FOR YOU: 5 KM/H", "8af0ff", fade_in(F.u, .7), 38)


@S("c01_n2", "rain")
def a06_beads(F):
    c = F.set("street_rain", cu(1000, SW, 2.4), cu(1000, SW, 2.55))
    r = F.ch(MAX, 1000, SW, dict(face=1, expr="happy", ra_to=(1110, SW - 300), look=(1, -.3)))
    hx, hy = r["hands"]["ra"]; c.new_path(); c.arc(hx + 22, hy - 6, 9, 0, 7); c.set_source_rgba(.85, .92, 1, .9); c.fill()   # touching a drop
    c = F.screen(); slow_world(F, 1, 320, 7)
    tag(c, 1550, 240, "GLASS BEADS", "8af0ff", fade_in(F.u, .3), 36)


@S("c01_n2", "walk")
def a07_walk(F):
    c = F.set("street_rain", (1050, 950, 1.45))
    x, d = walk_x(F, 760, 1150, 0, F.D * .8); y = lerp(SW, RD - 10, clamp(F.u / (F.D * .8)))
    if F.u < F.D * .8: F.ch(MAX, x, y, walk_pose(d, 1, 360, expr="neutral"))
    else: F.ch(MAX, x, y, dict(face=1, ra_to=(1215, RD - 150)))
    F.ch(GIRL, 1250, RD, dict(face=-1, expr="shock", la=(.6, .4), ra=(.5, .3), look=(-1, 0)))
    school_bus(c, 330 + 20 * F.p, RD + 40, .9, 1, F.t, 30, 0, lights=1)
    c = F.screen(); slow_world(F, 1)


@S("c01_n2", "take")
def a08_lead(F):
    c = F.set("street_rain", (1050, 950, 1.45))
    q = clamp(F.u / F.D); y = lerp(RD - 10, SW, q); x = lerp(1150, 1300, q); d = math.hypot(150 * q, (RD - SW) * q)
    F.ch(MAX, x, y, walk_pose(d + 40, 1, 360, expr="happy", la_to=(x - 60, y - 160)))
    F.ch(GIRL, x - 90, y + 6, walk_pose(d, 1, 215, expr="shock", ra_to=(x - 62, y - 158), look=(1, -.4)), 215)
    school_bus(c, 360 + 30 * F.p, RD + 40, .9, 1, F.t, 30, 0, lights=1)
    c = F.screen(); slow_world(F, 1)


@S("c01_n3")
def a09_bars(F):
    c = F.dark((.04, .05, .1))
    font(c, 54); text(c, "REACTION TIME", 360, 220, (1, 1, 1))
    bars(c, 360, 330, [("NORMAL PERSON", 1., "ff8a5a", "0.25 s"), ("YOU", .1, "8af0ff", "0.025 s")], ramp(F.u, .3, 1.4))


@S("c01_n3", "your")
def a09b_tenx(F):
    c = F.set("street_rain", cu(1000, SW, 2.4), cu(1000, SW, 2.6))
    F.ch(MAX, 1000, SW, dict(face=0, expr="smug", look=(.3, 0)))
    c = F.screen(); slow_world(F, 1)
    big_word(c, 1450, 330, "10x FASTER", "c6ff4a", fade_in(F.t, tw_("c01_n3", "ten")), 110)
    tag_at(F, "c01_n3", "anyone", 1450, 470, "THAN ANYONE ON EARTH", "8af0ff", 34)


@S("c01_max1")
def a10_safe(F):
    c = F.set("street_rain", (1150, 930, 1.6))
    school_bus(c, -200 + 3200 * F.p, RD + 40, .9, 1, F.t, 900, 0, lights=1)            # real time again: the bus roars past
    F.ch(MAX, 1150, SW, dict(face=-1, expr="worried", la_to=(1060, SW - 150), look=(-1, 0), mouth=None))
    F.ch(GIRL, 1010, SW + 4, dict(face=1, expr="shock", ra_to=(1058, SW - 150), look=(1, -.4)), 215)
    c = F.screen(); rain_fx(c, F.t)
    for k in range(5): line(c, [(0, 640 + k * 60), (500 * (1 - F.p), 640 + k * 60)], (1, 1, 1, .2), 5)


@S("c01_n4")
def a11_flash_back(F):
    c = F.set("hallway", (1100, 820, 1.5))
    t0 = .5; trip = clamp((F.u - t0) / .5)
    if F.u < t0: F.ch(MAX, 1050, YF, walk_pose(F.u * 300, 1, 360, expr="neutral", ra=(1.3, -.9), la=(1.3, -.9)))
    else: F.ch(MAX, 1110, YF, dict(face=1, expr="shock", rot=(trip * 1.2, (1110, YF)), la=(2.4, .2), ra=(2.6, .2), noshadow=1))
    books(c, 1200 + 200 * trip, YF - 250 + 230 * trip ** 2, 3, trip * 2, trip)
    tint(F, (.5, .45, .35), .35)
    c = F.screen(); stamp(c, "ONE MONTH AGO", fade_in(F.u, .1), "ffd24a")
    tag(c, 1500, 260, "CLUMSIEST KID IN SCHOOL", "ff8a5a", fade_in(F.u, .8), 34)


@S("c01_n4", "so")
def a12_title(F):
    c = F.dark((.03, .04, .09)); rain_slow(c, F.t, 1, 200, 9, .4); time_tint(c, .7)
    s = .9 + .1 * ease(F.p)
    big_word(c, W / 2, 430, "WHAT IF YOUR", "ffffff", fade_in(F.u, 0), 80, 0, s)
    big_word(c, W / 2, 560, "REACTION TIME", "8af0ff", fade_in(F.u, .2), 110, 0, s)
    big_word(c, W / 2, 700, "WAS 10x FASTER?", "c6ff4a", fade_in(F.u, .4), 110, 0, s)
    F.nocap = True


# ================================================================ c02 clumsy Max
@S("c02_n1")
def b01_bedroom(F):
    c = F.set("bedroom", med(1150), push(med(1150))[1])
    F.ch(MAX, 1150, YF, dict(face=0, expr="neutral", ra=(.4, 1.6), hold={"ra": lambda c_, hp, a: cracked_phone(c_, hp[0], hp[1] - 30, .3)}))
    c = F.screen(); name_card(c, 80, 60, "MAX", "14. dropped his phone 47 times", "8af0ff", fade_in(F.u, .3))


@S("c02_n1", "dropped")
def b02_drop(F):
    c = F.set("bedroom", (1150, 880, 1.9))
    t0 = .3; y = min(falling(F.u, t0, YF - 230), YF - 16); bounce = F.u > t0 + .7
    F.ch(MAX, 1110, YF, dict(face=1, expr="shock" if F.u > t0 else "neutral", ra=(.9, .4) if F.u > t0 else (1.2, 1.4), look=(.6, .9)))
    cracked_phone(c, 1230 + (20 if bounce else 0), y - (abs(math.sin((F.u - t0 - .7) * 9)) * 30 * math.exp(-(F.u - t0 - .7) * 3) if bounce else 0), .3, 1.57 if y >= YF - 16 else F.u * 6)
    c = F.screen(); tag(c, 1500, 240, "DROP #47", "ff5a5a", fade_in(F.u, .9), 40)


@S("c02_n1", "screen")
def b03_crack(F):
    c = F.dark((.05, .05, .08)); cracked_phone(c, W / 2, H / 2 - 20, 3.2 + .2 * F.p, .05)
    tag(c, 1450, 300, "SPIDER WEB", "ff8a5a", fade_in(F.u, .3), 40)


@S("c02_n2")
def b04_dodge_hit(F):
    c = F.set("gym", (1150, 820, 1.4))
    t_hit = .9; q = clamp(F.u / t_hit); bx, by = lerp(1700, 1080, q), lerp(820, YF - 330, q) - 120 * math.sin(q * math.pi)
    hit = F.u > t_hit
    r = F.ch(MAX, 1050, YF, dict(face=1, expr="shock", rot=((.35 if hit else 0), (1050, YF)), la=(.4, .6) if hit else (1.0, 1.4), ra=(.6, .4) if hit else (1.0, 1.4)))
    F.ch(extra(41), 1750, YF, dict(face=-1, expr="happy", ra=(2.3, .3) if not hit else (1.4, 0)))
    if not hit: dodgeball(c, bx, by, 34, F.u * 9, vx=-600, vy=0, blur=1)
    else: dodgeball(c, 1000 - 200 * (F.u - t_hit), YF - 340 - 300 * (F.u - t_hit) + 500 * (F.u - t_hit) ** 2, 34); stars_dizzy(c, r["head"], r["R"], F.t)
    c = F.screen(); tag(c, 420, 240, "HIT FIRST. ALWAYS.", "ff5a5a", fade_in(F.u, .9), 36)


@S("c02_n2", "basketball")
def b05_bball(F):
    c = F.set("gym", (1100, 760, 1.8))
    q = clamp(F.u / .8); hit = F.u > .8
    r = F.ch(MAX, 1050, YF, dict(face=1, expr="shock" if hit else "neutral", la=(1.4, .8), ra=(1.5, .6), look=(1, -.6), lean=-.15 if hit else 0))
    hx, hy = r["head"]
    if not hit: basketball(c, lerp(1500, hx + 50, q), lerp(600, hy, q) - 100 * math.sin(q * math.pi), 34, False)
    else: u = F.u - .8; basketball(c, hx + 60 + 300 * u, hy - 200 * u + 700 * u * u, 34, False); stars_dizzy(c, r["head"], r["R"], F.t)


@S("c02_n2", "last")
def b06_science_fair(F):
    c = F.set("hallway", (1200, 820, 1.35))
    trip = ramp(F.u, .6, 1.3); pull = ramp(F.u, .8, 1.8)
    for k, (x, col, lb) in enumerate(((1250, "3a6ad8", "VOLCANO"), (1600, "c83a3a", "ROBOT"))):
        tilt_ = pull * (.25 + .1 * k)
        c.save(); c.translate(x, YF); c.rotate(-tilt_); c.translate(-x, -YF)
        table_side(c, x - 150, x + 150, YF, .34 * 360, "a8805a")
        ty = YF - .34 * 360                                             # table top
        c.new_path(); c.move_to(x - 130, ty); c.line_to(x - 110, ty - 170); c.line_to(x + 110, ty - 170); c.line_to(x + 130, ty); c.close_path(); fill(c, (1, 1, 1))   # tri-fold board standing on the top
        line(c, [(x - 60, ty - 168), (x - 66, ty)], (.8, .8, .82), 3); line(c, [(x + 60, ty - 168), (x + 66, ty)], (.8, .8, .82), 3)
        font(c, 30); text(c, lb, x - tw(c, lb) / 2, ty - 110, C(col))
        if k == 0:
            c.new_path(); c.move_to(x - 70, ty); c.line_to(x + 10, ty); c.line_to(x - 18, ty - 70); c.line_to(x - 42, ty - 70); c.close_path(); fill(c, C("8a5a3a"))
            c.new_path(); ell(c, x - 30, ty - 70, 13, 5); fill(c, C("e84a2a"))
        else:
            c.new_path(); rrect(c, x + 40, ty - 60, 50, 60, 8); fill(c, C("9aa4b0")); c.new_path(); c.arc(x + 65, ty - 75, 16, 0, 7); fill(c, C("9aa4b0"))
        c.restore()
    line(c, [(900, YF - 5), (1150, YF - 6), (1215 + 40 * pull, YF - 122 + 60 * pull)], C("1a1a20"), 4)        # the cable
    F.ch(MAX, 980 + 60 * trip, YF, dict(face=1, expr="shock", rot=(trip * 1.3, (1000 + 60 * trip, YF)), la=(2.4, .2), ra=(2.6, .2), noshadow=1 if trip else 0))
    if pull > .5: smoke(c, 1250, YF - 160, F.t, pull, 1.2, col=(.85, .8, .7))
    c = F.screen(); tag(c, 1500, 240, "WHOLE SCIENCE FAIR", "ff8a5a", fade_in(F.u, 1.2), 36)


@S("c02_tyler1")
def b07_tyler_throw(F):
    c = F.set("hallway", (1350, 800, 1.5))
    r = F.ch(TYLER, 1650, YF, dict(face=-1, expr="smug", ra=(2.6, .5) if F.u < .9 else (1.5, 0), la=DOWN))
    F.ch(MAX, 1050, YF, dict(face=1, expr="shock", la=(1.2, 1.4), ra=(1.2, 1.4), hold={"la": lambda c_, hp, a: books(c_, hp[0] + 20, hp[1] - 10, 3)}))
    if F.u < .9: hp = r["hands"]["ra"]; basketball(c, hp[0], hp[1] - 20, 30, False)
    else: q = clamp((F.u - .9) / .5); basketball(c, lerp(1580, 1100, q), lerp(YF - 380, YF - 300, q), 30, False)
    c = F.screen()
    if F.u > .2: name_card(c, 80, 60, "TYLER", "best athlete. captain of everything.", "ff6a5a", fade_in(F.u, .2))


@S("c02_n3")
def b08_drop_books(F):
    c = F.set("hallway", (1300, 800, 1.45))
    q = ramp(F.u, 0, .5)
    F.ch(MAX, 1050, YF, dict(face=1, expr="sad", floor=1 if F.u > .5 else 0, la=(.8, .3), ra=(.6, .3), look=(1, .6)))
    books(c, 1150 + 120 * q, YF - 200 + 190 * q * q, 3, q * 1.5, q)
    basketball(c, 1180 + 300 * q, YF - 300 + 260 * q * q, 30, False)
    F.ch(TYLER, 1650, YF, dict(face=-1, expr="happy", mouth="grin", la=HIPS if False else DOWN, ra=(1.0, 1.6)))
    crowd_row(F, [1880, 2010], YF, seed=55, faces=[-1, -1], expr="happy")
    c = F.screen(); tag_at(F, "c02_n3", "never", 1500, 240, "CATCHES: 0", "ff5a5a", 40)


@S("c02_omar1")
def b09_omar(F):
    c = F.set("hallway", med(1250), push(med(1250))[1])
    F.ch(MAX, 1120, YF, dict(face=1, expr="sad", look=(1, -.3), ra_to=(1235, YF - 220)))
    F.ch(OMAR, 1360, YF, dict(face=-1, expr="happy", la_to=(1240, YF - 222)))
    c = F.screen()
    if F.u > .3: name_card(c, 80, 60, "OMAR", "best friend since kindergarten", "4ad8a0", fade_in(F.u, .3))


@S("c02_omar1", "well.")
def b10_controller(F):
    c = F.set("living_room", (1150, 850, 1.8))
    game_tv(c, 1560, YF - 330, 360, 210, F.t, .6)
    c.rectangle(1420, YF - 210, 280, 210); fill(c, C("5a4a3a"))                          # TV stand
    q = ramp(F.u, .6, 1.1); drop = q > 0
    sit_side(F, MAX, 900, YF, 1, p=dict(expr="shock" if drop else "happy", la_to=(985, YF - 200) if not drop else None, ra_to=(1000, YF - 196) if not drop else None,
                                         la=(.9, .6), ra=(.8, .5), look=(.6, .8) if drop else (1, -.2)), col="7a5a8a")
    controller(c, (995 + 60 * q, YF - 198 + 180 * q * q), .7)
    sit_side(F, OMAR, 1150, YF, 1, p=dict(expr="happy", mouth="grin", la_to=(1235, YF - 198), ra_to=(1250, YF - 196), look=(1, -.2)), col="7a5a8a")
    controller(c, (1245, YF - 198), .7)


@S("c02_n4")
def b11_photo(F):
    c = F.dark((.08, .07, .06))
    c.new_path(); rrect(c, 560, 180, 800, 600, 10); fill(c, C("f4ecd8")); c.rectangle(600, 220, 720, 460); fill(c, C("a8c8e0"))
    c.save(); c.rectangle(600, 220, 720, 460); c.clip(); c.rectangle(600, 560, 720, 120); fill(c, C("8ab878"))
    draw_char(c, MAX, 860, 660, 230, dict(face=1, expr="happy", ra_to=(950, 520)), F.t); draw_char(c, OMAR, 1060, 660, 225, dict(face=-1, expr="happy", la_to=(955, 520)), F.t)
    c.restore(); font(c, 34); text(c, "MAX + OMAR  -  KINDERGARTEN", 640, 740, C("5a4a3a"))
    tag(c, 1620, 300, "NEVER LAUGHS AT YOU", "4ad8a0", fade_in(F.u, .5), 34)


# ================================================================ c03 lightning
@S("c03_n1")
def c01_busstop(F):
    c = F.set("busstop_storm", (1250, 820, 1.25), (1250, 820, 1.32))
    gx, gy = 1400, SW; grip = stop_sign(c, gx, gy, .95)
    F.ch(MAX, gx - 95, gy, dict(face=1, expr="worried", lean=.12, la_to=(grip[0] - 6, grip[1] - 30), ra_to=(grip[0] - 4, grip[1] + 10), look=(1, -.2)))
    c = F.screen(); rain_fx(c, F.t, 380, 4, .6); stamp(c, "FRIDAY - 6:40 PM", fade_in(F.u, .2), "8af0ff")
    tag_at(F, "c03_n1", "storm.", 1550, 260, "HUGE STORM", "ffd24a", 38)


@S("c03_n1", "holding")
def c02_grip(F):
    c = F.set("busstop_storm", (1360, 760, 1.85), (1360, 760, 1.95))
    gx, gy = 1400, SW; grip = stop_sign(c, gx, gy, .95)
    sway = math.sin(F.t * 5) * .04
    F.ch(MAX, gx - 95, gy, dict(face=1, expr="worried", lean=.12 + sway, la_to=(grip[0] - 6, grip[1] - 30), ra_to=(grip[0] - 4, grip[1] + 10), look=(1, -.4)))
    c = F.screen(); rain_fx(c, F.t, 420, 5, .65)
    for k in range(6): y = 300 + k * 110; line(c, [(1920 - (F.t * 1800 + k * 400) % 2400, y), (1920 - (F.t * 1800 + k * 400) % 2400 + 220, y - 10)], (1, 1, 1, .25), 3)   # wind gusts


@S("c03_n2")
def c03_strike(F):
    c = F.set("busstop_storm", (1300, 760, 1.4)); t0 = lt(F, "c03_n2", "lightning")
    on = t0 <= F.u < t0 + .5; gx, gy = 1400, SW
    grip = stop_sign(c, gx, gy, .95, glow_a=.9 if on else 0)
    F.ch(MAX, gx - 95, gy, dict(face=1, expr="shock", lean=.1, la_to=(grip[0] - 6, grip[1] - 30), ra_to=(grip[0] - 4, grip[1] + 10), look=(1, -.8)))
    if on: lightning(c, gx - 300, -100, gx, gy - 400, int(F.u * 20) % 4 + 1, 1, 14)
    c = F.screen(); rain_fx(c, F.t, 380, 4, .6)
    sky_flash = clamp(1 - abs(F.u - lt(F, "c03_n2", "white")) / .3)
    flash(F, t0, .35); c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, .5 * sky_flash); c.fill()


@S("c03_n2", "everything")
def c04_silent(F):
    c = F.set("busstop_storm", (1150, 900, 1.8))
    stop_sign(c, 1400, SW, .95)
    F.ch(MAX, 1180, SW + 10, dict(rot=(-math.pi / 2 * .98, (1180, SW + 10)), face=0, expr="neutral", blink=1, noshadow=1))
    smoke(c, 1400, SW - 400, F.t, .6, .6)
    c = F.screen(); rain_fx(c, F.t, 200, 4, .3)
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, clamp(1 - F.u / .6)); c.fill()
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, ramp(F.u, F.D - .6, F.D)); c.fill(); F.nocap = F.u > F.D - .3


@S("c03_n3")
def c05_hospital(F):
    c = F.set("hospital", (1150, 800, 1.55), (1150, 800, 1.62))
    c.save(); c.translate(2240, 0); c.scale(-1, 1); hospital_bed(c, 820, 1420, YF); c.restore()      # mirrored: tall headboard on the right, at the head
    in_bed(F, MAX, 1330, YF - 130 - 16, p=dict(expr="tired"), col="dce6f0")
    F.ch(DOCTOR, 1600, YF, dict(face=-1, expr="happy", la=(1.2, 1.4), hold={"la": lambda c_, hp, a: (c_.new_path(), rrect(c_, hp[0] - 50, hp[1] - 60, 70, 90, 6), fill(c_, C("f4f4f4")))}))
    F.ch(MOM, 700, YF, dict(face=1, expr="worried", look=(1, .2)))
    c = F.screen(); tag_at(F, "c03_n3", "lucky", 1500, 240, "NOT A SINGLE BURN", "c6ff4a", 36)


@S("c03_n3", "only")
def c06_hand(F):
    c = F.dark((.2, .22, .3)); glow(c, W / 2, H / 2, 600, "8a9ac8", .25); big_hand(c, W / 2, H / 2 + 120, 1.3 + .05 * F.p, ramp(F.u, .3, 1.5), -.08)
    tag(c, 1450, 260, "LIGHTNING TREE", "ff8a5a", fade_in(F.u, 1.), 38)


# ================================================================ c04 slow world
@S("c04_n1")
def d01_wake(F):
    c = F.set("bedroom", (1200, 800, 1.4), (1180, 820, 1.55))
    F.ch(MAX, 1150, YF, dict(face=1, expr="neutral", look=(1, -.3), la=DOWN, ra=DOWN))
    fx = 900 + 700 * F.p; fly(c, fx, 640 + 30 * math.sin(F.t * 2), F.t, .9, 1.4)
    c = F.screen(); time_tint(c, .5); stamp(c, "THE NEXT MORNING", fade_in(F.u, .1), "ffd24a")


@S("c04_n1", "count")
def d02_fly(F):
    c = F.set("bedroom", cu(1150, YF, 2.8), cu(1150, YF, 3.0))
    F.ch(MAX, 1080, YF, dict(face=1, expr="shock", look=(1, -.3)))
    fly(c, 1210 + 30 * F.p, YF - 290, F.t, .97, 2.2)
    c = F.screen(); time_tint(c, .6)
    n = int(1 + ramp(F.u, 0, F.D) * 11); tag(c, 1450, 260, f"WING FLAPS: {n}", "8af0ff", 1, 40)


def _kitchen_catch(F, q_plate, q_fork, q_egg, mom_mouth=None):
    c = F.c; mx, mox = 1000, 1480
    plate_p = (lerp(mox - 90, mx + 120, q_plate), lerp(YF - 230, YF - 200, q_plate) + 120 * math.sin(q_plate * math.pi) * .3)
    fork_p = (lerp(mox - 70, mx + 140, q_fork), lerp(YF - 240, YF - 270, q_fork))
    egg_p = bez((mox - 230, YF - 250), (mox - 260, YF - 600), (mx + 300, YF - 560), (mx + 125, YF - 215), q_egg)
    la = (mx + 110, YF - 205) if q_plate > .05 else DOWN
    ra = (mx + 135, YF - 270) if q_fork > .05 else DOWN
    r = F.ch(MAX, mx, YF, dict(face=1, expr="neutral", la_to=la if q_plate > .05 else None, ra_to=ra if q_fork > .05 else None, look=(1, -.2)))
    F.ch(MOM, mox, YF, dict(face=-1, expr="shock", mouth=mom_mouth or "o", la=(1.4, .3), ra_to=(mox - 120, YF - 225),
                            hold={"ra": lambda c_, hp, a: pan(c_, hp[0], hp[1], math.pi - .35, .7)}))
    plate(c, *plate_p, 0, 1.); fork(c, *fork_p, -.6 * q_fork, 1.)
    if q_egg > 0: egg(c, *egg_p, q_egg * 6 if q_egg < 1 else 0, .9)


@S("c04_n2")
def d03_plate(F):
    c = F.set("kitchen", (1200, 860, 1.6))
    _kitchen_catch(F, ramp(F.u, .3, F.D), 0, 0)
    c = F.screen(); time_tint(c, .5)


@S("c04_n2", "then")
def d04_fork_egg(F):
    c = F.set("kitchen", (1200, 820, 1.5))
    _kitchen_catch(F, 1, ramp(F.u, 0, .9), ramp(F.u, 1.0, F.D - .8))
    c = F.screen(); time_tint(c, .5)
    tag(c, 380, 240, "PLATE ✓", "c6ff4a", 1, 34); tag(c, 380, 316, "FORK ✓", "c6ff4a", fade_in(F.u, .9), 34); tag(c, 380, 392, "EGG ✓", "c6ff4a", fade_in(F.u, F.D - .7), 34)
    if F.t > tw_("c04_n2", "oh"): bubble(c, 1450, 300, "ooooh... nooooo...", 34, (0, 1), fade_in(F.t, tw_("c04_n2", "oh")))


@S("c04_mom1")
def d05_mom(F):
    c = F.set("kitchen", med(1200), push(med(1200))[1])
    F.ch(MAX, 1050, YF, dict(face=1, expr="happy", la_to=(1170, YF - 205), ra=(.3, .2)))
    plate(c, 1180, YF - 200); egg(c, 1180, YF - 214, 0, .8)
    F.ch(MOM, 1500, YF, dict(face=-1, expr="shock", ra_to=(1385, YF - 225), la=DOWN, hold={"ra": lambda c_, hp, a: pan(c_, hp[0], hp[1], math.pi - .35, .7)}))


@S("c04_n3")
def d06_brain(F):
    c = F.dark((.04, .05, .1))
    draw_char(c, MAX, 760, 980, 700, dict(face=1, expr="neutral"), F.t)
    gl = .5 + .5 * math.sin(F.t * 6); glow(c, 790, 400, 170, "8af0ff", .35 + .2 * gl)
    for k in range(6): a = F.t * 2 + k; line(c, [(790, 400), (790 + math.cos(a) * 150, 400 + math.sin(a) * 110)], (.55, .95, 1, .5), 3)
    ticks(c, F, "c04_n3", [("brain", "BRAIN: 10x ✓"), ("body", "BODY: 1x"), ("legs", "LEGS: SAME"), ("arms", "ARMS: SAME")], x=1400, y=300, dy=90, size=40)


@S("c04_n3", "but")
def d07_timing(F):
    c = F.set("kitchen", (1150, 820, 1.5))
    t_ = (F.u * .7) % 1.2; q = clamp(t_ / .9)
    r = F.ch(MAX, 1050, YF, dict(face=1, expr="smug", ra_to=(1175, YF - 230 + 60 * (1 - q)), look=(1, -.2)))
    fork(c, 1180, falling(t_, 0, YF - 520, 700) if t_ < .9 else YF - 230, 0)
    c = F.screen(); tag(c, 1500, 260, "TIMING: PERFECT ✓", "c6ff4a", fade_in(F.u, .4), 40)


@S("c04_n4")
def d08_class(F):
    c = F.set("classroom", (1200, 800, 1.3), (1150, 820, 1.42))
    F.ch(TEACHER, 1500, YF - 20, dict(face=-1, expr="neutral", ra_to=(1360, YF - 420), talk=1))
    for k, x in enumerate((700, 950, 1200)):
        if k == 1: sit_desk(F, MAX, x, YF + 60, p=dict(expr="bored", look=(1, -.3)))
        else: sit_desk(F, extra(70 + k), x, YF + 60, p=dict(expr="neutral", look=(1, -.3)))
    c = F.screen(); stamp(c, "MATH - 45 MIN", fade_in(F.u, .1), "ffd24a")


@S("c04_n4", "lasts")
def d09_clock(F):
    c = F.dark((.04, .05, .1))
    for k, (x, lb, col, spd) in enumerate(((560, "EVERYONE", "ff8a5a", 1.), (1360, "MAX", "8af0ff", .1))):
        c.new_path(); c.arc(x, 500, 230, 0, 7); fill(c, C("f4f4f0")); c.new_path(); c.arc(x, 500, 230, 0, 7); c.set_source_rgb(*C(col)); c.set_line_width(14); c.stroke()
        for j in range(12): a = j * math.pi / 6; line(c, [(x + math.cos(a) * 200, 500 + math.sin(a) * 200), (x + math.cos(a) * 180, 500 + math.sin(a) * 180)], INK, 6)
        a = -math.pi / 2 + F.u * 2.5 * spd; line(c, [(x, 500), (x + math.cos(a) * 170, 500 + math.sin(a) * 170)], C("d83a3a"), 8)
        font(c, 44); text(c, lb, x - tw(c, lb) / 2, 830, C(col))
    font(c, 50); text(c, "45 MIN", 560 - tw(c, "45 MIN") / 2, 210, (1, 1, 1))
    if F.t > tw_("c04_n4", "seven"): text(c, "7.5 HOURS", 1360 - tw(c, "7.5 HOURS") / 2, 210, C("8af0ff"))


@S("c04_max2")
def d10_bored(F):
    c = F.set("classroom", cu(950, YF + 60, 2.3), cu(950, YF + 60, 2.45))
    sit_desk(F, MAX, 950, YF + 60, p=dict(expr="tired", look=(1, -.2), lean=.0, mouth=None))
    c = F.screen(); time_tint(c, .4)
    bubble(c, 1500, 260, "Sooo... the... aaanswer... iiis...", 30, (-.6, 1), fade_in(F.u, .1))
