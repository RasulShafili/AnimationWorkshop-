"""iq_alien c01–c05: cold open, hidden genius, the ships arrive, silence dome, drone + music language + alien WiFi."""
from shlib import *
from cast import *
from sets import mothership

ELI_KID = Ch("ELI", 230, "3a8a6a", "2a6a50", "2c3550", "f2f2f2", "messy", "3a2416", sleeves="short", kind="boy", extra={"glasses": 1}, headk=1.3)
NORA_KID = Ch("NORA", 200, "c8504a", "a83a34", "2b2440", "f4f4f4", "pony", "1e1410", sleeves="short", kind="girl", extra={"skirt": "2a3050"}, headk=1.35)


def sky_ship(F_, cx=1200, cy=180, w=2600, hum=0.):
    mothership(F_.c, cx, cy, w, .9, hum)


def play_violin(F_, ch, x, yf, face=1, h=None, expr="neutral", t=0., extra=None):
    """violin under the chin on the shoulder, neck pointing forward to the left hand, bow arm sawing across the strings"""
    h = h or ch.h; saw = math.sin(t * 6) * .05 * h
    body = (x + face * .03 * h, yf - .735 * h); ang = face * 1.15; s = h / 360
    scroll = (body[0] + math.sin(ang) * 100 * s, body[1] - math.cos(ang) * 100 * s)
    bh = (x - face * .11 * h + saw, yf - .64 * h)                      # bow hand on the far side, bow crosses the strings
    p = dict(face=face, expr=expr, la_to=scroll, ra_to=bh)
    p.update(extra or {})
    F_.ch(ch, x, yf, p, h)
    violin(F_.c, body, ang=ang, s=s)
    bow(F_.c, bh, ang=-.38 if face > 0 else math.pi + .38, s=s)


# ============================================================ c01 cold open
@shot(None, 0, 0.)
def c01_city(F):
    c = F.set("city_ship", (1200, 600, 1.0), (1200, 560, 1.08))
    c = F.screen(); panel(c, 60, 40, [("INVASION", "DAY 3", "ff5a5a")], w=420)
    if F.t > tw_("c01_n1", "every", 1): tag(c, W / 2, 900, "ARMIES WON: 0", "ff5a5a", fade_in(F.t, tw_("c01_n1", "lost")), size=40)


@S("c01_n2")
def c01_roof(F):
    c = F.set("roof", (1150, 860, 1.3), (1150, 860, 1.4))
    g1, g2 = machine(c, 980, 960, 1.1, F.t, on=.3)
    F.ch(ELI, 1290, 960, dict(face=-1, expr="determined", lean=-.06, ra_to=g1, la_to=g2))
    c = F.screen()
    for k, (x, t_) in enumerate(((420, "MICROWAVE ✓"), (420, "BICYCLE ✓"), (420, "GRANDMA'S HEARING AID ✓"))):
        if F.t > tw_("c01_n2", ["microwave", "bicycle", "hearing"][k]): tag(c, x + 60 * k, 260 + k * 70, t_, "c6ff4a", fade_in(F.t, tw_("c01_n2", ["microwave", "bicycle", "hearing"][k])))


@S("c01_gen1")
def c01_general(F):
    c = F.set("bunker", cu(1200, 1120, 2.0, 400), cu(1200, 1120, 2.2, 400))
    F.ch(GENERAL, 1200, 1120, dict(face=0, expr="angry", ra_to=(1240, 1120 - .82 * 400), la=HIPS, hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 12, hp[1] - 50, 24, 60, 6), fill(c_, C("2a2a30")))}))
    c = F.screen(); panel(c, 1340, 40, [("TIME LEFT", "10:00", "ff5a5a")], w=500)


@S("c01_n3")
def c01_nora(F):
    c = F.set("roof", (1250, 860, 1.5))
    hd = play_violin(F, NORA, 1400, 960, -1, expr="worried", t=0., extra=dict(tilt=.03 * math.sin(F.t * 30)))
    F.ch(ELI, 1100, 960, dict(face=1, expr="neutral"))
    c = F.screen()
    if F.t > tw_("c01_n3", "hated"): tag(c, 1500, 260, "3 DAYS AGO: HATED YOU", "ff5a5a", fade_in(F.t, tw_("c01_n3", "hated")))


@S("c01_n3", "here", off=.8)
def c01_title(F):
    c = F.set("city_ship", (1200, 600, 1.1))
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .5 * fade_in(F.u, 0, .4)); c.fill(); a = fade_in(F.u, .15, .3)
    big_word(c, W / 2, 380, "WHAT IF YOU HAD INFINITE IQ", "ffffff", a, size=78, rot=0)
    big_word(c, W / 2, 540, "DURING AN ALIEN INVASION?", "c6ff4a", a, size=96, rot=-.02, scale=.9 + .1 * a)
    F.nocap = True


# ============================================================ c02 hidden genius
@S("c02_n1")
def c02_young(F):
    c = F.set("classroom", (1150, 1030, 1.75), (1150, 1045, 1.9))
    for k, x in enumerate((700, 920, 1380, 1600)):                       # classmates, all busy with their test
        sit_desk(F, extra(30 + k, 230), x, 1150, 230, dict(expr="worried", look=(0, .8)))
    sit_desk(F, ELI_KID, 1150, 1150, 230, dict(expr="bored", look=(.6, -.4)))
    for k in range(4):                                                    # finished tests stacked on his desk
        c.new_path(); rrect(c, 1125 + k * 3, 1150 - .42 * 230 - 22 - k * 5, 50, 8, 2); fill(c, C("f8f6f0"))
    font(c, 18); text(c, "A+", 1140, 1150 - .42 * 230 - 34, C("d83a3a"))
    c = F.screen()
    for k, (w_, t_) in enumerate((("four", "AGE 4: MATH ✓"), ("five", "AGE 5: TAXES ✓"), ("ten", "AGE 10: BORED"))):
        if F.t > tw_("c02_n1", w_): tag(c, 1450, 220 + k * 80, t_, "c6ff4a" if k < 2 else "ffd24a", fade_in(F.t, tw_("c02_n1", w_)))


@S("c02_n2")
def c02_hide(F):
    c = F.dark((.06, .06, .09)); c.restore(); c.save()
    c.save(); c.translate(W / 2 - 300, H / 2 - 40); c.rotate(-.04); c.new_path(); rrect(c, -260, -330, 520, 640, 8); fill(c, C("f8f6f0"))
    for k in range(8): line(c, [(-220, -200 + k * 60), (180 - (k % 3) * 60, -200 + k * 60)], C("b8b8c0"), 4)
    big_word(c, 120, -240, "B", "3a6ad8", fade_in(F.t, tw_("c02_n2", "b")), size=170, rot=.1); c.restore()
    if F.t > tw_("c02_n2", "chess"):
        c.new_path(); rrect(c, 1180, 260, 520, 520, 12); fill(c, C("f0e0c0"))
        for i in range(8):
            for j in range(8):
                if (i + j) % 2: c.rectangle(1200 + i * 60, 280 + j * 60, 60, 60); fill(c, C("8a6a4a"))
        tag(c, 1440, 840, "LOST ON PURPOSE ✓", "c6ff4a", 1)


@S("c02_n3")
def c02_nora(F):
    c = F.set("classroom", (1200, 840, 1.25))
    for k, x in enumerate((500, 800, 1600, 1900)):
        sit_desk(F, extra(20 + k), x, 1150, p=dict(expr="worried", look=(0, .8)))
    sit_desk(F, ELI, 1050, 1150, p=dict(expr="bored"))
    sit_desk(F, NORA, 1350, 1150, p=dict(expr="angry", look=(-1, 0)))
    c = F.screen()
    if F.t > tw_("c02_n3", "nine"): panel(c, 1240, 40, [("NORA'S TEST TIME", "9:00", "ffd24a"), ("YOUR TEST TIME", "8:00", "c6ff4a")], w=560)
    name_card(c, 80, 60, "NORA", "second smartest. hates second place.", "ff8ac0", fade_in(F.t, tw_("c02_n3", "nora")) * (1 - ramp(F.u, 3.5, 3.9)))


@S("c02_nora1")
def c02_nora_cu(F):
    c = F.set("classroom", cu(1300, 1150, 2.1, 345), cu(1300, 1150, 2.25, 345))
    F.ch(NORA, 1300, 1150, dict(face=-1, expr="angry", ra=(1.45, .05)))


# ============================================================ c03 the ships arrive
@S("c03_n1")
def c03_dark(F):
    c = F.set("street", (1200, 720, 1.05))
    q = ramp(F.u, 0, 2.5); sky_ship(F, 1200, lerp(-200, 330, ramp(F.t, tw_("c03_n1", "above"), tw_("c03_n1", "clouds", end=True))), 2600)
    for k, x in enumerate((700, 1000, 1500, 1750)):
        F.ch(extra(30 + k), x, 1080, dict(face=0, expr="shock" if F.t > tw_("c03_n1", "above") else "neutral", look=(0, -1) if F.t > tw_("c03_n1", "above") else (0, .5),
                                          ra=(1.0, 1.2), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.2, "1a1a1a" if F.t > tw_("c03_n1", "phones") else "9ad0ff")}))
    c = F.screen(); c.set_source_rgba(.02, .02, .08, .5 * q); c.paint()


@S("c03_n2")
def c03_shadows(F):
    c = F.set("street", (1200, 820, 1.3)); sky_ship(F, 1200, 120, 2600)
    crowd_row(F, [700, 900, 1500, 1700], 1080, seed=31, faces=(0,), expr="shock", look=(0, -1))
    F.ch(ELI, 1200, 1100, dict(face=0, expr="raised", look=(0, 1)))
    c.save(); c.translate(1200, 1180); c.scale(1, .25); t = F.t
    for k in range(3): c.new_path(); c.arc(0, 0, 160 + k * 90 + 20 * math.sin(t * 2 + k), 0, 7); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(14); c.stroke()
    c.restore()
    c = F.screen()
    if F.t > tw_("c03_n2", "seventeen"): tag(c, 1450, 260, "HUM: 17 HZ", "c6ff4a", fade_in(F.t, tw_("c03_n2", "seventeen")), size=40)


@S("c03_n3")
def c03_birds(F):
    c = F.set("city_ship", (1200, 600, 1.0), (1250, 560, 1.08))
    tT, tJ, tM, tB = tw_("c03_n3", "turns"), tw_("c03_n3", "jets"), tw_("c03_n3", "missiles"), tw_("c03_n3", "birds", 2)
    turn = ramp(F.t, tT, tT + 1.6); flee = ramp(F.t, tB, tB + 2.5)
    sx = 1450 + 350 * turn + 900 * flee; sy = 330 - 70 * turn - 200 * flee; sw = 1000 - 300 * turn - 250 * flee
    tilt = .22 * turn * (1 - .5 * flee) + .05 * math.sin(F.t * 1.3)
    for tk, (hx, hy) in ((tJ + .6, (-.35, .02)), (tM + .7, (.3, .05))):          # jets + missiles just flash on its shield
        if F.t > tk - .9:
            q = ramp(F.t, tk - .9, tk); mx, my = lerp(-100, sx + hx * sw, q), lerp(700, sy + hy * sw, q)
            if q < 1: line(c, [(mx - 120, my + 50), (mx, my)], (1, 1, 1, .5), 5); c.new_path(); c.arc(mx, my, 9, 0, 7); fill(c, C("ffd24a"))
    saucer(c, sx, sy, sw, F.t, tilt=tilt)
    for tk in (tJ + .6, tM + .7):
        a = pulse(F.t, tk + .15, .4)
        if a > 0:
            c.new_path(); ell(c, sx, sy - sw * .08, sw * .62, sw * .3); c.set_source_rgba(.6, .95, 1, .5 * a); c.set_line_width(10); c.stroke()
            glow(c, sx + (-.35 if tk < tM else .3) * sw, sy, 160, "ffd24a", .9 * a)
    r = random.Random(7)
    lead = lerp(-300, sx - sw * .55, ease(clamp(F.u / 5.5)))                    # the flock keeps coming at the ship
    for k in range(22):
        ox, oy, ph = -(k // 2) * 55 - r.uniform(0, 40), (k % 2 * 2 - 1) * (k // 2) * 22 + r.uniform(-15, 15), r.uniform(0, 6)
        bx = lead + ox + 14 * math.sin(F.t * 2 + ph); by = lerp(820, sy + 40, ease(clamp(F.u / 5.5))) + oy + 10 * math.sin(F.t * 3 + ph)
        fbird(c, bx, by, .9 + .2 * (k % 3), 1, F.t + ph)
    c = F.screen()
    for k, (tk, lab, col) in enumerate(((tJ, "JETS: IGNORED", "ff5a5a"), (tM, "MISSILES: IGNORED", "ff5a5a"), (tB, "BIRDS: RUN AWAY!", "c6ff4a"))):
        if F.t > tk: tag(c, 330, 200 + k * 70, lab, col, fade_in(F.t, tk))


@S("c03_n4")
def c03_discovery(F):
    c = F.set("street", cu(1200, 1100, 2.2), cu(1200, 1100, 2.4)); sky_ship(F, 1200, 160, 2600)
    F.ch(ELI, 1200, 1100, dict(face=0, expr="smug", look=(0, -.6)))
    c = F.screen(); big_word(c, W / 2, 220, "THEY CAN'T SEE", "c6ff4a", fade_in(F.t, tw_("c03_n4", "can't")), size=96)
    if F.t > tw_("c03_n4", "bats"): tag(c, W / 2, 330, "NAVIGATION: SOUND", "ffd24a", fade_in(F.t, tw_("c03_n4", "bats")))


# ============================================================ c04 silence dome
@S("c04_n1")
def c04_garage(F):
    c = F.set("garage", (1200, 820, 1.2))
    F.ch(ELI, 1250, 1130, dict(face=1, expr="determined", la_to=(1340, 880), ra_to=(1360, 890)))
    c = F.screen()
    for k, (w_, t_) in enumerate((("speakers", "SPEAKERS x2"), ("fan", "FAN"), ("battery", "CAR BATTERY"), ("headphones", "MOM'S HEADPHONES"))):
        if F.t > tw_("c04_n1", w_): tag(c, 1500, 200 + k * 70, t_ + " ✓", "c6ff4a", fade_in(F.t, tw_("c04_n1", w_)))


def _dome(c, x, y, r, t, a=1.):
    g = cairo.RadialGradient(x, y, r * .7, x, y, r); g.add_color_stop_rgba(0, .55, .9, 1, 0); g.add_color_stop_rgba(.9, .55, .9, 1, .18 * a); g.add_color_stop_rgba(1, .55, .9, 1, 0)
    c.save(); c.new_path(); c.arc(x, y, r, math.pi, 0); c.close_path(); c.set_source(g); c.fill()
    for k in range(5): c.new_path(); c.arc(x, y, r * (.4 + k * .14) + 10 * math.sin(t * 2 + k), math.pi, 0); c.set_source_rgba(.6, .95, 1, .12 * a); c.set_line_width(4); c.stroke()
    c.restore()


@S("c04_n2")
def c04_dome(F):
    c = F.set("street_night", (1200, 760, 1.0))
    _dome(c, 1200, 1120, 1100 * ramp(F.u, 0, 1.5), F.t)
    dog(c, 900, 1080, 1.0, 1, look=0, t=F.t, tail=1)
    c = F.screen(); tag(c, 600, 260, "BARK VOLUME: 0 dB", "c6ff4a", fade_in(F.t, tw_("c04_n2", "dogs")))


@S("c04_n3")
def c04_drones(F):
    c = F.set("street_night", (1200, 700, 1.0))
    _dome(c, 1200, 1120, 1100, F.t)
    for k in range(4):
        x = lerp(-300, 2700, ((F.u * .22) + k * .25) % 1); drone(c, x, 300 + k * 50, .9, F.t + k, angry=1)
        beam_up(c, x, 330 + k * 50, x, 800, 10, 90, .25)
    c = F.screen(); tag(c, W / 2, 200, "YOUR STREET: NOT FOUND", "c6ff4a", fade_in(F.t, tw_("c04_n3", "exist")))


@S("c04_nora2")
def c04_nora(F):
    c = F.set("garage", (1700, 860, 1.6))
    pj = Ch("NORA", 345, "e8b8d8", "c898b8", "e8b8d8", "f4f4f4", "pony", "1e1410", kind="girl")
    F.ch(pj, 1900, 1130, dict(face=-1, expr="angry", ra_to=(1790, 905), la=DOWN))
    torch(c, (1790, 905), math.pi + .03)
    F.ch(ELI, 1450, 1130, dict(face=1, expr="shock", la=(2.6, .2)))
    flashlight(c, 1738, 900, 1460, 900, 110, .9)


@S("c04_n4")
def c04_suspicious(F):
    c = F.set("garage", cu(1900, 1130, 2.1, 345))
    pj = Ch("NORA", 345, "e8b8d8", "c898b8", "e8b8d8", "f4f4f4", "pony", "1e1410", kind="girl")
    F.ch(pj, 1900, 1130, dict(face=0, expr="raised", look=(-.6, 0), la=HIPS, ra_to=(1960, 1000)))
    torch(c, (1960, 1000), 1.75); flashlight(c, 1955, 1060, 1930, 1135, 40, .5)
    c = F.screen(); tag(c, 600, 300, "IMPRESSED: NO", "ff5a5a", fade_in(F.t, tw_("c04_n4", "impressed")))
    tag(c, 600, 380, "SUSPICIOUS: YES", "ffd24a", fade_in(F.t, tw_("c04_n4", "suspicious")))


# ============================================================ c05 drone, music language, WiFi
@S("c05_n1")
def c05_vacuum(F):
    c = F.set("garage", (1300, 820, 1.4))
    tc = tw_("c05_n1", "catch"); q = ramp(F.t, tc + .3, tc + 1.6)
    wob = (1 - q) * 40 * math.sin(F.t * 9)
    pre = ramp(F.u, 0, tc - (F.t - F.u))                                   # lost drone zig-zags in the garage first
    gx, gy = 1290, 960; nz = (1470 - 30 * q, 820 + 20 * q)
    dx = lerp(lerp(1900, 1650, pre) + 120 * math.sin(F.t * 2.2) * (1 - q), nz[0] + 60, q) + wob
    dy = lerp(560 + 60 * math.sin(F.t * 3), nz[1] - 30, q)
    if F.t < tc: F.ch(ELI, 1150, 1130, dict(face=1, expr="shock", look=(1, -1), ra_to=(gx - 30, gy + 80), la_to=(gx - 50, gy + 90)))
    vacuum(c, 1000, 1130, (gx, gy) if F.t >= tc else (gx - 40, gy + 90), nz if F.t >= tc else (1400, 1110), F.t, on=1. if F.t >= tc else 0)
    if F.t >= tc: F.ch(ELI, 1150, 1130, dict(face=1, expr="determined", lean=-.05 * q, ra_to=(gx, gy), la_to=(gx - 60, gy + 30)))
    drone(c, dx, dy, .75 * (1 - .25 * q), F.t, angry=1)
    if q >= 1: c.new_path(); c.arc(nz[0] + 40, nz[1] - 30, 10, 0, 7); fill(c, C("ff4a4a"))
    c = F.screen()
    if F.t > tw_("c05_n1", "angry"): tag(c, 1500, 260, "DRONE MOOD: FURIOUS", "ff5a5a", fade_in(F.t, tw_("c05_n1", "angry")))


@S("c05_n2")
def c05_open(F):
    c = F.set("garage", (1270, 760, 1.75), (1270, 750, 1.9))
    alien_board(c, 1160, 925, F.t, ramp(F.t, tw_("c05_n2", "open"), tw_("c05_n2", "open") + .8), ramp(F.t, tw_("c05_n2", "music"), tw_("c05_n2", "music") + 1))
    F.ch(ELI, 1470, 1130, dict(face=-1, expr="raised" if F.t < tw_("c05_n2", "music") else "happy", lean=-.08, la_to=(1350, 900), ra_to=(1390, 935),
                               hold={"la": lambda c_, hp, a_: line(c_, [hp, (hp[0] - 45, hp[1] + 4)], C("e8c040"), 7)}))
    c = F.screen()
    for k, (w_, lab, col) in enumerate((("words", "WORDS: NONE", "ff5a5a"), ("numbers", "NUMBERS: NONE", "ff5a5a"), ("music", "LANGUAGE: MUSIC ♪", "c6ff4a"))):
        if F.t > tw_("c05_n2", w_): tag(c, 1560, 200 + 70 * k, lab, col, fade_in(F.t, tw_("c05_n2", w_)), size=34)


@S("c05_n3")
def c05_need(F):
    c = F.set("garage", cu(1200, 1130, 2.2), cu(1200, 1130, 2.35))
    F.ch(ELI, 1200, 1130, dict(face=0, expr="worried", mouth="o" if F.t > tw_("c05_n3", "can't") and F.t < tw_("c05_n3", "can't") + .6 else None))
    c = F.screen()
    tag(c, 500, 300, "LEARN LANGUAGE: 1 HOUR ✓", "c6ff4a", fade_in(F.t, tw_("c05_n3", "learn")))
    tag(c, 500, 380, "SINGING: ✗", "ff5a5a", fade_in(F.t, tw_("c05_n3", "sing")))
    if F.t > tw_("c05_n3", "someone", 2):
        c.save(); c.translate(1400, 340); c.new_path(); rrect(c, -230, -160, 460, 320, 14); fill(c, C("e8d8b0")); c.restore()
        def kid(c2):
            draw_char(c2, NORA_KID, 1200, 1120, 200, dict(face=1, expr="happy", la_to=(1240, 968), ra_to=(1190, 990)), F.t); violin(c2, (1222, 975), ang=-1.2, s=.56)
        mini_scene(c, 1180, 190, 440, 300, "bedroom", kid, (1200, 960, 2.2))
        tag(c, 1400, 520, "NORA, AGE 3", "ffd24a", 1)


@S("c05_nora3")
def c05_ask(F):
    c = F.set("garage", (1650, 860, 1.6))
    F.ch(NORA, 1850, 1130, dict(face=-1, expr="raised", la=CROSS, ra=CROSS))
    F.ch(ELI, 1450, 1130, dict(face=1, expr="worried"))


@S("c05_n4")
def c05_play(F):
    c = F.set("garage", (1450, 860, 1.5))
    play_violin(F, NORA, 1650, 1130, -1, expr="happy" if F.t > tw_("c05_n4", "smiles") and F.t < tw_("c05_n4", "then") else "neutral", t=F.t)
    drone(c, 1250, 860, .7, F.t, angry=F.t < tw_("c05_n4", "stops"))
    notes(c, 1450, 760, F.t, 5, (.6, 1, .9), 200)
    F.ch(ELI, 1050, 1130, dict(face=1, expr="shock" if F.t > tw_("c05_n4", "stare") else "neutral"))
    c = F.screen()
    if F.t > tw_("c05_n4", "smiles"): tag(c, 1500, 260, "NORA SMILED ✓", "c6ff4a", fade_in(F.t, tw_("c05_n4", "smiles")))
    if F.t > tw_("c05_n4", "hates"): tag(c, 1500, 340, "...UNDO", "ff5a5a", fade_in(F.t, tw_("c05_n4", "hates")))


def _wifi(c, x, y, w, h, t, stage):
    c.rectangle(x, y, w, h); fill(c, C("101420")); font(c, 34); text(c, "Wi-Fi", x + 30, y + 110, (1, 1, 1))
    nets = [("Home_5G", .5), ("Neighbors_Net", .4), ("♪ ♫ ♪", 1.)]
    for k, (n, a) in enumerate(nets):
        yy = y + 170 + k * 100; c.new_path(); rrect(c, x + 20, yy, w - 40, 80, 14); fill(c, (1, 1, 1, .08 if k < 2 else .2))
        font(c, 30); text(c, n, x + 50, yy + 52, (1, 1, 1, .6 if k < 2 else 1))
        if k == 2: font(c, 22); text(c, "no password", x + 250, yy + 52, C("c6ff4a"))
    if stage >= 1:
        p = clamp(stage - 1); c.new_path(); rrect(c, x + 20, y + 520, w - 40, 30, 15); fill(c, (1, 1, 1, .1)); c.new_path(); rrect(c, x + 20, y + 520, (w - 40) * p, 30, 15); fill(c, C("8af0e8"))
        font(c, 26); text(c, f"Downloading alien internet  {int(p * 100)}%", x + 30, y + 600, (1, 1, 1))


@S("c05_n5")
def c05_wifi(F):
    c = F.dark((.05, .05, .09)); c.restore(); c.save()
    phone_screen(c, F.t, lambda c_, x, y, w, h: _wifi(c_, x, y, w, h, F.t, 0))
    tag(c, 1450, 300, "PASSWORD: NONE", "c6ff4a", fade_in(F.t, tw_("c05_n5", "password")), size=36)


@S("c05_n6")
def c05_download(F):
    c = F.dark((.05, .05, .09)); c.restore(); c.save()
    st = 1 + ramp(F.u, .2, 2.5)
    phone_screen(c, F.t, lambda c_, x, y, w, h: _wifi(c_, x, y, w, h, F.t, st), cx=W / 2 - 350)
    for k, (w_, t_) in enumerate((("star", "STAR MAPS ✓"), ("engine", "ENGINE BLUEPRINTS ✓"), ("nine", "ALIEN PET FAIL VIDEOS: 9,000"))):
        if F.t > tw_("c05_n6", w_): tag(c, 1350, 300 + k * 110, t_, "c6ff4a" if k < 2 else "ffd24a", fade_in(F.t, tw_("c05_n6", w_)), size=34)


@S("c05_n7")
def c05_locked(F):
    c = F.dark((.05, .05, .09)); c.restore(); c.save()
    def fn(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("101420"))
        c_.new_path(); rrect(c_, x + w / 2 - 110, y + 300, 220, 170, 16); fill(c_, C("e8c040")); c_.new_path(); rrect(c_, x + w / 2 - 110, y + 280, 100, 40, 10); fill(c_, C("e8c040"))
        c_.new_path(); rrect(c_, x + w / 2 - 34, y + 360, 68, 60, 8); fill(c_, C("c83a3a")); c_.new_path(); c_.arc(x + w / 2, y + 360, 26, math.pi, 0); c_.set_source_rgb(*C("c83a3a")); c_.set_line_width(10); c_.stroke()
        font(c_, 28); text(c_, "MOTHERSHIP / ????", x + 90, y + 540, (1, 1, 1)); text(c_, "ACCESS DENIED", x + 110, y + 600, C("ff5a5a"))
    phone_screen(c, F.t, fn)
    tag(c, 1450, 300, "THEY'RE SCARED OF THIS", "ff5a5a", fade_in(F.t, tw_("c05_n7", "scared")), size=34)
