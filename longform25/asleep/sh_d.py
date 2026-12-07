"""asleep c10–c12: Nora alone feels the vibration → rips the red cable → silence but normal sleep → cold water wakes Leo → the alarm alert to
every phone → Dad wakes, turns to a runway; fans, Ivy; Crane wakes in handcuffs → island landing + call → heroes on the news →
twist in the police car → slowed hum: TEST ONE COMPLETE → CTA."""
from kit import *


def night(F_, a=.22): tint(F_, (.05, .08, .2), a)


def say_typed(F_, lid, x=1180, y=90, s=.75, w=760):
    txt = [t for c_, i, w_, t in __import__("lines").L if i == lid][0]
    c = F_.screen(); typed(c, x, y, txt, fade_in(F_.u, .1), s, w)


def cabinet(c, x, yf, w=300, h=560, shake_=0., t=0.):
    dx = shake_ * 5 * math.sin(t * 60)
    c.new_path(); rrect(c, x + dx, yf - h, w, h, 12); fill(c, C("3a3e48"))
    for k in range(6): c.rectangle(x + 30 + dx, yf - h + 40 + k * 80, w - 60, 50); fill(c, C("2a2e38"))
    for k in range(6): c.new_path(); c.arc(x + w - 50 + dx, yf - h + 65 + k * 80, 8, 0, 7); fill(c, C(["4ae88a", "ffcc3a"][k % 2]))
    if shake_:
        for k in range(3): line(c, [(x - 30 - k * 20, yf - h * .6 + k * 30), (x - 50 - k * 20, yf - h * .6 + k * 30 + 20)], (1, 1, 1, .5 * shake_), 4)


def leo_floor(F_, x, y=YF - 20, awake=0.):
    """Leo lying on the floor (head right) with his headphones still on; awake 0..1 opens the eyes"""
    p = dict(blink=0 if awake > .5 else 1, expr="shock" if awake > .5 else "tired", tilt=-1.35)
    r = lying_head_right(F_, LEO, x, y, p, LEO.h)
    c = F_.c; c.new_path(); c.arc(x + 18, y - 4, 36, math.pi * .7, math.pi * 1.6); c.set_source_rgb(*C("d8d8de")); c.set_line_width(10); c.stroke()
    c.new_path(); ell(c, x + 4, y + 14, 18, 22); fill(c, C("f4f4f6"))
    if awake < .5: zz(c, x + 20, y - 80, F_.t)
    return r


# ================================================================ c10_n1 Nora alone, feeling the walls
@S("c10_n1")
def e01_alone(F):
    """Nora stands alone among the screens, Crane asleep on the desk, Leo asleep on the floor"""
    c = F.set("control_room", (1200, 760, 1.15), (1200, 760, 1.22))
    leo_floor(F, 900); pickle(c, 600, YF, .55, 1, F.t)
    r = F.ch(CRANE, 1700, YF, dict(face=1, blink=1, expr="tired", lean=.6, tilt=1.0, la=(1.6, .3), ra=(1.5, .4)))
    c.new_path(); rrect(c, 1780, 880, 600, 50, 10); fill(c, C("3a3e48")); c.rectangle(1820, 930, 520, 150); fill(c, C("2a2e38"))
    F.ch(NORA, 1250, YF, dict(face=0, expr="worried"))
    c = F.screen(); tag(c, 1200, 220, "ALONE", "b89aff", fade_in(F.u, .3))


@S("c10_n1", "feel")
def e02_feel(F):
    """close: Nora's palm flat on a wall, then on a desk — vibration lines"""
    c = F.set("control_room", (1200, YF - 260, 2.2), (1260, YF - 260, 2.3))
    r = F.ch(NORA, 1150, YF, dict(face=1, expr="determined", ra=(1.6, .1), la=(1.4, .2)))
    hx, hy = r["hands"]["ra"]
    for k in range(3): line(c, [(hx + 20 + k * 16, hy - 30), (hx + 30 + k * 16, hy + 30)], (1, 1, 1, .4), 3)
    cabinet(c, hx + 30, YF, 300, 520)


@S("c10_n1", "shakes")
def e03_cabinet(F):
    """the one cabinet that shakes the most — buzzing, Nora's hands on it"""
    c = F.set("control_room", (1600, YF - 260, 1.9))
    cabinet(c, 1700, YF, 340, 600, 1., F.t)
    F.ch(NORA, 1560, YF, dict(face=1, expr="shock", ra=(1.5, .2), la=(1.3, .3)))
    c = F.screen(); tag(c, 1300, 220, "THIS ONE", "ff6a4a", fade_in(F.u, .2))


# ================================================================ c10_n2 the red cable
@S("c10_n2")
def e04_cable(F):
    """behind the cabinet: a fat red cable; Nora grabs it with both hands and pulls — nothing"""
    c = F.set("control_room", (1600, YF - 220, 1.8))
    red_cable(c, [(1960, 560), (1900, 800), (1800, 900)], 36)
    tug = .04 * math.sin(F.t * 9)
    F.ch(NORA, 1620, YF, dict(face=1, expr="angry", lean=-.15 + tug, ra=(1.3, .3), la=(1.2, .4)))


@S("c10_n2", "feet")
def e05_feet_wall(F):
    """Nora braces both feet on the wall and heaves; RIP — sparks fly"""
    c = F.set("control_room", (1600, YF - 220, 1.8))
    q = ramp(F.u, F.D * .6, F.D * .8); rip = q > .5
    c.new_path(); rrect(c, 1900, 400, 300, 680, 0); fill(c, C("3a3e48"))
    red_cable(c, [(1960, 560), (1900, 800), (lerp(1800, 1500, q), lerp(900, 980, q))], 36, ripped=rip)
    x = lerp(1720, 1500, q)
    F.ch(NORA, x, YF, dict(face=1, expr="angry", lean=-.4, rot=(-.5 * (1 - q), (x, YF)), ra=(1.3, .3), la=(1.2, .4), ll=(1.2, .6), rl=(1.0, .5)))
    if rip: glow(c, 1900, 800, 200, "ffcc3a", .5 * (1 - ramp(F.u, F.D * .8, F.D))); flash(F, F.D * .7, .15)


@S("c10_n2", "silent.")
def e06_silence(F):
    """the screens go black one by one; the world map turns from grey to silent"""
    c = F.set("control_room", (1200, 760, 1.15))
    for k in range(5):
        if F.u < .2 + k * .15: grey_screen(c, 520 + k * 290, 400, 250, 150, F.t + k, "BROADCASTING")
        else: c.new_path(); rrect(c, 520 + k * 290, 400, 250, 150, 10); fill(c, C("0a0c10"))
    c = F.screen(); big_word(c, W / 2, 240, "SILENCE", "ffffff", fade_in(F.u, .9), 110)


# ================================================================ c10_n3 still asleep — 35 min
@S("c10_n3")
def e07_still_asleep(F):
    """montage split: the street, the stadium — everyone still sleeping, the z's slower"""
    c = F.set("street_night", (1200, 760, 1.15), (1200, 760, 1.22))
    sleep_crowd(F, [400, 900, 1500, 2000], YF, seed=61, h=330, kinds=["lean", "stand", "slump", "lie"])
    night(F); c = F.screen(); stamp(c, "NOBODY WAKES UP", fade_in(F.u, .4), "ffcc3a", 160)


@S("c10_n3", "normal")
def e08_normal(F):
    """Mom and Ivy at home, peacefully asleep, now with normal soft snoring z's"""
    c = F.set("kitchen_night", (1100, YF - 220, 1.6))
    sleeper(F, MOM, 520, YF, "lean", -1, p=dict(lean=-.14, tilt=-.45))
    table_between(F, 1500, 2050, YF)
    sleep_sit(F, IVY, 1450, YF, 1, h=IVY.h, p=dict(lean=.5, tilt=1.0), hands_on=1520)


@S("c10_n3", "flight")
def e09_fuel35(F):
    """the plane over the ocean; fuel HUD 35 MIN, red, blinking"""
    c = F.set("sky_night", (1200, 700, 1.25))
    plane(c, lerp(900, 1500, F.p), 640, 1.0, 1, F.t)
    c = F.screen(); fuel(c, 720, 80, "0h 35m", .4 + .6 * (int(F.t * 3) % 2), 1.2)


# ================================================================ c10_n4 cold water
@S("c10_n4")
def e10_water(F):
    """Nora pours a bottle of cold water on Leo's face"""
    c = F.set("control_room", (1000, YF - 160, 2.0))
    leo_floor(F, 1000, awake=0)
    r = F.ch(NORA, 1180, YF, dict(face=-1, expr="determined", la=(1.6, .9)))
    hx, hy = r["hands"]["la"]; c.save(); c.translate(hx, hy); c.rotate(2.2); c.new_path(); rrect(c, -18, -60, 36, 110, 10); fill(c, C("8ad8ff"), .8); c.restore()
    for k in range(10):
        ph = (F.t * 3 + k / 10) % 1; c.new_path(); c.arc(lerp(hx - 30, 1010, ph), lerp(hy, YF - 40, ph), 7, 0, 7); fill(c, C("8ad8ff"), .8)


@S("c10_n4", "screaming.")
def e11_wake_scream(F):
    """Leo bolts upright screaming, soaking wet, headphones dripping"""
    c = F.set("control_room", (1000, YF - 240, 2.1))
    r = leo(F, 1000, YF, dict(face=0, floor=1, expr="shock", mouth="open", la=WAVE, ra=WAVE))
    for k in range(6): c.new_path(); c.arc(r["head"][0] - 80 + k * 32, r["head"][1] - 70 - 20 * math.sin(F.t * 8 + k), 7, 0, 7); fill(c, C("8ad8ff"))
    F.ch(NORA, 1300, YF, dict(face=-1, expr="happy"))
    shake(F, 8, 0, .4); c = F.screen(); big_word(c, W / 2, 220, "AAAH!", "8ad8ff", fade_in(F.u, .05), 110)


# ================================================================ c10_nora3 one alert
@S("c10_nora3")
def e12_plan(F):
    """Nora types; Leo, dripping, reads"""
    c = F.set("control_room", (1150, YF - 230, 1.9))
    F.ch(NORA, 1000, YF, dict(face=1, expr="smug", ra=(1.5, 2.1)))
    leo(F, 1320, YF, dict(face=-1, expr="raised"))
    say_typed(F, "c10_nora3")


# ================================================================ c10_leo8 alarm clock
@S("c10_leo8")
def e13_alarm(F):
    """Leo grins: 'My alarm clock.' Insert: a phone alarm screen — MONDAY 6:30, the worst sound ever made"""
    c = F.dark((.06, .04, .04)); glow(c, W / 2, H / 2, 600, "6a2a2a", .4)
    shake_ = 6 * math.sin(F.t * 50)
    c.new_path(); rrect(c, 760 + shake_, 140, 400, 760, 50); fill(c, C("111318"))
    c.new_path(); rrect(c, 780 + shake_, 200, 360, 640, 30); fill(c, C("d83a3a"))
    font(c, 110); text(c, "6:30", 840 + shake_, 470, (1, 1, 1)); font(c, 40); text(c, "MONDAY", 880 + shake_, 560, (1, 1, 1))
    for k in range(3): c.new_path(); c.arc(960, 520, 300 + k * 60 + 20 * math.sin(F.t * 12), -.5, .5); c.set_source_rgba(1, 1, 1, .4); c.set_line_width(8); c.stroke()
    big_word(c, W / 2, 1000, "WORST SOUND EVER", "fff27a", pop(F, "c10_leo8", "worst"), 80)


# ================================================================ c11_n1 send
@S("c11_n1")
def e14_plug_in(F):
    """Leo plugs his phone into the big machine; the screen: EVERY COUNTRY ✓ EVERY PHONE ✓ VOLUME MAX"""
    c = F.set("control_room", (1200, YF - 260, 1.7))
    r = leo(F, 1000, YF, dict(face=1, expr="determined", ra=(1.5, .3)))
    line(c, [r["hands"]["ra"], (1300, 800), (1500, 760)], C("f4f4f6"), 6)
    c = F.screen(); c.new_path(); rrect(c, 1180, 120, 620, 420, 20); fill(c, C("0e1424"))
    for k, (w, item) in enumerate((("country.", "EVERY COUNTRY"), ("phone.", "EVERY PHONE"), ("tv.", "EVERY TV"), ("maximum.", "VOLUME: MAX"))):
        a = pop(F, "c11_n1", w); font(c, 40); text(c, item, 1260, 200 + k * 85, (1, 1, 1, a))
        if a > 0: line(c, [(1210, 186 + k * 85), (1225, 200 + k * 85), (1245, 170 + k * 85)], C("4ae88a"), 6)


@S("c11_n1", "send.")
def e15_send(F):
    """close: Leo's finger hits SEND"""
    c = F.dark((.04, .05, .1))
    c.new_path(); rrect(c, 560, 260, 800, 400, 60); fill(c, C("d83a3a") if F.u < .4 else C("ff5a4a"))
    font(c, 150); text(c, "SEND", W / 2 - tw(c, "SEND") / 2, 520, (1, 1, 1))
    y = lerp(1200, 640, ramp(F.u, 0, .4)); c.new_path(); rrect(c, 900, y, 120, 500, 60); fill(c, INK)
    if F.u > .4: flash(F, .45, .2)


@S("c11_n1", "eight")
def e16_ring(F):
    """world map lights up: every city rings — phones buzzing in rings of gold"""
    c = F.dark((.03, .04, .08))
    world_map(c, 160, 140, 1600, 800, F.t, wake=ramp(F.u, 0, 1.2))
    r = random.Random(2)
    for k in range(30):
        x, y = 200 + r.uniform(0, 1500), 180 + r.uniform(0, 700); hum_waves(c, x, y, F.t + k * .1, .5, .5, "ffcc3a")
    big_word(c, W / 2, 1000, "RIIIIING!", "ffcc3a", 1, 90)


# ================================================================ c11_n2 Dad wakes
@S("c11_n2")
def e17_dad_jumps(F):
    """the cockpit: Dad's phone rings in his pocket, he jumps — BONK — hits his head on the ceiling"""
    c = F.set("cockpit", (1000, 820, 1.25))
    plane_seat(c, 760, 1330, 640, "3a3e48")
    j = math.sin(math.pi * ramp(F.u, .3, .9)) * 90
    r = F.ch(DAD, 760, 1330 - j, dict(face=1, sit=1, expr="shock", mouth="open", la=WAVE), 640)
    hum_waves(c, 800, 1150, F.t, .6, .6, "ffcc3a")
    if j > 70: c_ = F.screen(); big_word(c_, W / 2, 200, "BONK!", "fff27a", 1, 110)


@S("c11_n2", "sees")
def e18_fuel_light(F):
    """Dad sees the red fuel light, grabs the controls"""
    c = F.set("cockpit", (1100, 820, 1.6))
    glow(c, 1180, 760, 120, "ff3a3a", .7 * (int(F.t * 3) % 2))
    plane_seat(c, 760, 1330, 640, "3a3e48")
    F.ch(DAD, 760, 1330, dict(face=1, sit=1, expr="determined", la=(1.4, .5), ra=(1.3, .6)), 640)
    c = F.screen(); fuel(c, 1340, 80, "0h 32m", 1, 1.)


@S("c11_n2", "turns")
def e19_plane_turns(F):
    """outside: the airliner banks and turns toward a runway's lights far away"""
    c = F.set("sky_night", (1200, 700, 1.15))
    c.save(); c.translate(1200, 640); c.rotate(-.18 * ramp(F.u, 0, 1.0)); plane(c, 0, 0, 1.0, 1, F.t); c.restore()
    for k in range(8): glow(c, 1900 + k * 40, 1180, 18, "ffd890", .8)


# ================================================================ c11_n3 fans + Ivy
@S("c11_n3")
def e20_fans(F):
    """the stadium wakes in confusion; the scoreboard: 1 : 0 — '???'"""
    c = F.set("stadium_lit", (1200, 620, 1.3))
    r = random.Random(5)
    for j in range(2):
        for k in range(10):
            x = 120 + k * 230 + (j % 2) * 100; y = 560 + j * 120
            F.ch(extra(200 + j * 10 + k, 220), x, y, dict(face=0, sit=1, expr=r.choice(["shock", "raised"]), la=(2.5, 1.0) if k % 3 == 0 else (.1, .1)), 220)
    c = F.screen(); c.new_path(); rrect(c, 760, 70, 400, 90, 16); fill(c, (0, 0, 0), .6); font(c, 46); text(c, "FINAL  1 : 0", 790, 132, C("ffffff"))
    tag(c, 1200, 220, "FOR NOBODY", "fff27a", pop(F, "c11_n3", "nobody."))


@S("c11_n3", "ivy")
def e21_ivy(F):
    """Ivy lifts her face out of the mashed potatoes, a blob on her nose"""
    c = F.set("kitchen_night", (1720, YF - 200, 2.3))
    table_between(F, 1580, 2100, YF)
    q = ramp(F.u, 0, .8)
    r = sit_side(F, IVY, 1560, YF, 1, h=IVY.h, p=dict(expr="raised", lean=.5 * (1 - q), tilt=1.0 * (1 - q)), hands_on=1620)
    c.new_path(); ell(c, 1650, table_top_y(YF) - 4, 70, 12); fill(c, C("f4f4f8")); c.new_path(); ell(c, 1650, table_top_y(YF) - 14, 46, 16); fill(c, C("f4ecd0"))
    hx, hy = r["head"]; c.new_path(); c.arc(hx + r["R"] * .7, hy + r["R"] * .2, 12, 0, 7); fill(c, C("f4ecd0"))


# ================================================================ c11_n4 Crane wakes in handcuffs
@S("c11_n4")
def e22_crane_cuffs(F):
    """Crane lifts his face off the desk — a policeman on each side, cuffs on"""
    c = F.set("control_room", (1300, YF - 250, 1.7))
    q = ramp(F.u, 0, 1.0)
    F.ch(CRANE, 1300, YF, dict(face=0, expr="shock" if q > .6 else "tired", blink=0 if q > .5 else 1, la=(.3, -1.0), ra=(.3, -1.0)))
    c.new_path(); c.arc(1300, YF - 170, 14, 0, 7); c.set_source_rgb(.8, .8, .85); c.set_line_width(5); c.stroke()
    for x, f in ((1060, 1), (1540, -1)): F.ch(POLICE, x, YF, dict(face=f, expr="smug"))


@S("c11_n4", "six")
def e23_men_cuffed(F):
    """outside: six men in handcuffs next to the armored truck full of gold, police lights flashing"""
    c = F.set("main_street", (1250, 780, 1.2))
    armored_truck(c, 1800, YF + 40, .95, -1, F.t, doors=1); gold_bars(c, 1980, YF - 60, 6, 1.2)
    for k in range(6): crane_man(F, MEN[k % 2], 500 + k * 160, YF, dict(face=0, expr="sad", la=(.3, -1.0), ra=(.3, -1.0)), 360)
    police_car(c, 300, YF + 30, 1.0, 1, F.t)


# ================================================================ c12_n1 the landing + the call
@S("c12_n1")
def e24_landing(F):
    """dawn on a tiny island: the airliner touches down on the short runway"""
    c = F.set("island_dawn", (1200, 760, 1.0), (1200, 780, 1.05))
    x = lerp(400, 1700, ease(F.p)); y = lerp(760, 1000, ramp(F.u, 0, F.D * .6))
    plane(c, x, y, .7, 1, F.t)
    c = F.screen(); fuel(c, 1340, 80, "0h 02m", 1, 1., "ffcc3a")


@S("c12_n1", "dad")
def e25_call(F):
    """split screen: Dad on the runway crying with his phone / Leo crying, Pickle barking at the phone"""
    t = F.t
    def left(c2):
        r = draw_char(c2, DAD, 1600, 1100, 400, dict(face=0, expr="sad", ra=(1.6, 2.0)), t); phone_hand(c2, r["hands"]["ra"], .8); tears(c2, r["head"], r["R"], t)
    def right(c2):
        r = draw_char(c2, LEO, 1100, YF, 350, dict(face=0, expr="sad", ra=(1.6, 2.0)), t); headphones(c2, r, 0); phone_hand(c2, r["hands"]["ra"], .8); tears(c2, r["head"], r["R"], t)
        pickle(c2, 1330, YF, .6, -1, t, bark=1 if int(t * 4) % 2 else 0)
    split(F, ("island_dawn", (1600, 860, 1.9), left), ("bedroom_night", (1150, YF - 230, 1.9), right))


# ================================================================ c12_n2 heroes on the news
@S("c12_n2")
def e26_news(F):
    """morning news: photo of Leo and Nora — 'THE KIDS WHO WOKE THE WORLD'"""
    c = F.set("tv_studio", (1200, 700, 1.2))
    c = F.screen()
    c.new_path(); rrect(c, 460, 160, 1000, 560, 20); fill(c, C("f4ecd8"))
    c.save(); c.rectangle(480, 180, 960, 520); c.clip(); c.rectangle(480, 180, 960, 520); fill(c, C("3a6ad8"))
    r = draw_char(c, LEO, 860, 960, 620, dict(face=0, expr="happy"), F.t); headphones(c, r, 0)
    draw_char(c, NORA, 1100, 960, 600, dict(face=0, expr="happy"), F.t); c.restore()
    c.new_path(); rrect(c, 0, 860, W, 120, 0); fill(c, C("d83a3a")); font(c, 54); text(c, "THE KIDS WHO WOKE THE WORLD", 120, 940, (1, 1, 1))


@S("c12_n2", "pickle")
def e27_medal(F):
    """Pickle gets a gold medal… and chews it"""
    c = F.set("plaza", (1200, YF - 120, 2.2))
    pickle(c, 1200, YF + 20, 1.0, 1, F.t)
    q = ramp(F.u, .3, 1.0); mx = 1330; my = YF - 140
    line(c, [(1260, YF - 170), (mx, my)], C("d83a3a"), 8); c.new_path(); c.arc(mx + 10 * q, my + 10, 30, 0, 7); fill(c, C("ffcc3a"))
    if F.u > lt(F, "c12_n2", "eats"): c_ = F.screen(); big_word(c_, W / 2, 220, "CHOMP", "ffcc3a", 1, 100)


# ================================================================ c12_nora4
@S("c12_nora4")
def e28_charge(F):
    """sunny morning at Leo's house: Nora hands him a charger, smirking"""
    c = F.set("street_night", (1200, YF - 230, 1.8))
    r = F.ch(NORA, 1060, YF, dict(face=1, expr="smug", ra=(1.3, .3)))
    hx, hy = r["hands"]["ra"]; c.new_path(); rrect(c, hx, hy - 20, 50, 40, 8); fill(c, C("f4f4f6")); line(c, [(hx + 50, hy), (hx + 120, hy + 60)], C("f4f4f6"), 5)
    leo(F, 1330, YF, dict(face=-1, expr="happy"))
    say_typed(F, "c12_nora4")


# ================================================================ c12_n3 + crane4 the twist
@S("c12_n3")
def e29_police_car(F):
    """night: Crane in the back of a police car, cuffed, an officer asking questions"""
    c = F.set("car_night", (1200, 700, 1.3), (1200, 700, 1.4))
    F.ch(CRANE, 1400, 1150, dict(face=-1, sit=1, expr="smug", la=(.3, -1.0), ra=(.3, -1.0)), 520)
    F.ch(POLICE, 800, 1150, dict(face=1, sit=1, expr="angry"), 520)


@S("c12_n3", "laughs.")
def e30_laugh(F):
    """close: Crane laughs, head back"""
    c = F.set("car_night", (1400, 760, 2.4))
    F.ch(CRANE, 1400, 1150, dict(face=0, sit=1, expr="happy", mouth="open", tilt=-.2, la=(.3, -1.0), ra=(.3, -1.0)), 520)


@S("c12_crane4")
def e31_didnt_build(F):
    """Crane leans toward the officer: 'I didn't build it.'"""
    c = F.set("car_night", (1200, 860, 1.8))
    F.ch(CRANE, 1400, 1150, dict(face=-1, sit=1, expr="smug", lean=-.2, la=(.3, -1.0), ra=(.3, -1.0)), 520)
    F.ch(POLICE, 900, 1150, dict(face=1, sit=1, expr="shock"), 520)


@S("c12_crane4", "somebody")
def e32_again(F):
    """dark: the world map pulses grey once — 'THEY'LL SEND IT AGAIN'"""
    c = F.dark((.02, .02, .04))
    world_map(c, 160, 140, 1600, 800, F.t, asleep=.5 + .5 * math.sin(F.t * 2), label=False)
    big_word(c, W / 2, 1000, "AGAIN", "c8d0ff", pop(F, "c12_crane4", "again."), 100)


# ================================================================ c12_n4 slowed recording
@S("c12_n4")
def e33_waveform(F):
    """Nora's laptop in her room: the hum waveform, speed slider dragged to 0.01x"""
    c = F.dark((.05, .04, .1))
    c.new_path(); rrect(c, 300, 140, 1320, 760, 30); fill(c, C("1a1a22")); c.new_path(); rrect(c, 330, 170, 1260, 700, 18); fill(c, C("0e1018"))
    sp = lerp(1., .01, ramp(F.u, .4, 2.0))
    pts = [(360 + k * 6, 520 + math.sin(k * .4 * sp * 20 + F.t * 2 * sp) * 120 * (.4 + .6 * math.sin(k * .03))) for k in range(200)]
    line(c, pts, C("9aa4c8"), 4)
    c.rectangle(400, 780, 1100, 10); fill(c, C("3a3e48")); c.new_path(); c.arc(lerp(1500, 400, ramp(F.u, .4, 2.0)), 785, 22, 0, 7); fill(c, C("b89aff"))
    font(c, 40); text(c, f"SPEED {sp:.2f}x", 400, 250, (1, 1, 1))


@S("c12_n4", "voice.")
def e34_voice(F):
    """Nora and Leo lean in to the laptop, eyes wide; a hidden voice shape appears in the waveform"""
    c = F.set("bedroom_night", (1400, YF - 250, 2.0), (1400, YF - 250, 2.2))
    F.ch(NORA, 1250, YF, dict(face=1, expr="shock", lean=.2)); leo(F, 1480, YF, dict(face=-1, expr="shock", lean=-.2))
    c.new_path(); rrect(c, 1250, 960, 300, 30, 6); fill(c, C("8a6a4a")); c.new_path(); rrect(c, 1320, 880, 160, 90, 8); fill(c, C("1a1a22")); glow(c, 1400, 925, 120, "b89aff", .4)


@S("c12_n4", "test")
def e35_test(F):
    """black: the words type out — TEST ONE COMPLETE."""
    c = F.dark((0, 0, 0))
    txt = "TEST ONE COMPLETE."; n = int(len(txt) * ramp(F.u, 0, 1.6))
    font(c, 110); text(c, txt[:n], W / 2 - tw(c, txt) / 2, 580, C("c8d0ff"))
    hum_waves(c, W / 2, 540, F.t, .3, 3)


# ================================================================ c12_n5 CTA
@S("c12_n5")
def e36_cta(F):
    """Leo, headphones on, looks out of his window at the night city; Pickle beside him; the comment question"""
    c = F.set("bedroom_night", (1300, YF - 260, 1.7), (1300, YF - 260, 1.8))
    leo(F, 1300, YF, dict(face=-1, expr="determined")); pickle(c, 1120, YF, .6, 1, F.t)
    c = F.screen(); c.new_path(); rrect(c, 260, 120, 1400, 150, 30); fill(c, (0, 0, 0), .6)
    font(c, 48); text(c, "WHAT WOULD YOU DO FIRST?", W / 2 - tw(c, "WHAT WOULD YOU DO FIRST?") / 2, 215, C("ffe08a"))


@S("c12_n5", "subscribe,")
def e37_end(F):
    """end: the dark world map, one city pulses grey again — 'TEST TWO?' + subscribe"""
    c = F.dark((.02, .02, .05))
    world_map(c, 260, 120, 1400, 700, F.t, asleep=0., label=False)
    hum_waves(c, 260 + .47 * 1400, 120 + .26 * 700, F.t, .9, 1.4)
    big_word(c, W / 2, 920, "TEST TWO?", "c8d0ff", fade_in(F.u, .5), 110)
    c.new_path(); rrect(c, 760, 980, 400, 70, 35); fill(c, C("d83a3a")); font(c, 36); text(c, "SUBSCRIBE", 860, 1028, (1, 1, 1))
