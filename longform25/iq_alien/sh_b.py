"""iq_alien c06–c09: the army, the inventions + drone attack, the lullaby, the infiltration."""
from shlib import *
from cast import *
from sets import mothership
from sh_a import play_violin, sky_ship


def generals(F_, xs, y=1110, expr="neutral"):
    for k, x in enumerate(xs):
        g = Ch(f"GEN{k}", 395, "4a5a3a", "3a4a2a", "3a4a2a", "1a1a1a", "short", ["8a8a90", "3a2416", "d8d8d8"][k % 3], kind="man", extra={"tie": "2a2a2a", "glasses": k % 2})
        F_.ch(g, x, y, dict(face=1 if x < 1200 else -1, expr=expr, la=CROSS if k % 2 else HIPS, ra=CROSS if k % 2 else HIPS))


def bathrobe_mom(F_, x, y, p):
    F_.ch(Ch("MOM", 385, "e8e0f0", "c8c0d8", "e8e0f0", "f0a0c0", "bun", "3a2416", kind="woman", extra={"cardigan": 1}), x, y, p)


# ============================================================ c06 the army
@S("c06_n1")
def c06_heli(F):
    c = F.set("street", (1250, 800, 1.1))
    q = ramp(F.u, .3, 2.5)
    for k, x in enumerate((700, 1250, 1800)): helicopter(c, x, lerp(-200, 760 - k * 30, ease(q)), .8, F.t + k)
    bathrobe_mom(F, 1000, 1110, dict(face=1, expr="shock", la=(.3, .2), ra=(2.4, .4)))
    F.ch(ELI, 1500, 1110, dict(face=-1, expr="raised", look=(0, -1)))
    c = F.screen(); tag(c, 500, 220, "SATELLITE: 1 INVISIBLE STREET", "ffd24a", fade_in(F.u, .3), size=30)


@S("c06_n2")
def c06_bunker(F):
    c = F.set("bunker", (1200, 820, 1.2))
    generals(F, (700, 950, 1700), expr="angry")
    fx = F.t > tw_("c06_n2", "fix")
    F.ch(ELI, 1350, 1130, dict(face=-1, expr="bored", ra_to=(1250, 900) if fx else None, hold={"ra": lambda c_, hp, a_: line(c_, [hp, (hp[0] - 20, hp[1] - 20)], C("c8ccd4"), 4)} if fx else None))
    c = F.screen()
    if F.t > tw_("c06_n2", "radar"): tag(c, W / 2, 200, "RADAR: BROKEN 3 DAYS", "ff5a5a", fade_in(F.t, tw_("c06_n2", "radar")))
    if F.t > tw_("c06_n2", "four"): tag(c, W / 2, 280, "FIXED IN 4 SECONDS ✓ (PAPERCLIP)", "c6ff4a", fade_in(F.t, tw_("c06_n2", "four")), size=34)


@S("c06_gen2")
def c06_who(F):
    c = F.set("bunker", cu(1250, 1120, 2.0, 400))
    F.ch(GENERAL, 1250, 1120, dict(face=-1, expr="shock", la=(.3, .2), ra=(.3, .2)))
    c = F.screen(); name_card(c, 80, 60, "GENERAL HAYES", "40 years in the army. never seen this.", a=fade_in(F.u, .1) * (1 - ramp(F.u, 2.2, 2.6)))


@S("c06_n3")
def c06_badge(F):
    c = F.set("bunker", (1250, 820, 1.25))
    x, d = walk_x(F, 2100, 1600, 0, 1.6)
    F.ch(NORA, x, 1120, walk_pose(d, -1, 345, expr="smug", la=(.9, 1.2)) if F.u < 1.6 else dict(face=-1, expr="smug", ra=(1.2, 1.0), la=(.2, .1),
         hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 40, hp[1] - 30, 70, 46, 5), fill(c_, (1, 1, 1)), text(c_, "ASSISTANT", hp[0] - 36, hp[1] - 2, C("2a2a30")))}))
    for k, x0 in enumerate((900, 1150)): F.ch(SOLDIER(k), x0, 1110, dict(face=1, expr="shock"))
    F.ch(ELI, 1350, 1130, dict(face=1, expr="shock"))
    c = F.screen()
    if F.t > tw_("c06_n3", "polite"): tag(c, 1450, 220, "METHOD: POLITENESS ✓", "c6ff4a", fade_in(F.t, tw_("c06_n3", "polite")))


# ============================================================ c07 inventions + drone attack
@S("c07_n1")
def c07_translator(F):
    c = F.set("bunker", (1200, 860, 1.5))
    on = ramp(F.u, .6, 1.2)
    sock = karaoke(c, 1080, 1130, F.t, on)
    drone(c, 1420, 880 + 10 * math.sin(F.t * 2), .8, F.t, angry=0)                    # a captured drone, now friendly, "sings" in
    notes(c, 1340, 820, F.t, 5, (.6, 1, .9), 120, seed=3)
    hand = (1560, 900)
    c.new_path(); c.move_to(*sock); c.curve_to(sock[0] - 40, 1180, hand[0] - 200, 1180, hand[0], hand[1] + 10); c.set_source_rgb(*C("2a2a30")); c.set_line_width(5); c.stroke()
    F.ch(ELI, 1640, 1130, dict(face=-1, expr="happy", ra_to=hand, la=DOWN))
    mic(c, hand, -.5)
    c = F.screen(); tag(c, 1450, 220, "KARAOKE TRANSLATOR ✓", "c6ff4a", fade_in(F.u, .5))
    tag(c, 330, 220, "ALIEN ♪♫ → ENGLISH", "8af0e8", fade_in(F.u, 1.0), size=34)
    if F.u > 1.4: bubble(c, 820, 330, "\"HELLO, EARTH.\"", 40)


@S("c07_n2")
def c07_coat(F):
    c = F.set("bunker", (1250, 860, 1.3))
    x, d = walk_x(F, 900, 1500)
    F.ch(GENERAL, 1750, 1110, dict(face=-1, expr="neutral"))
    c.new_path(); rrect(c, 1480, 960, 140, 30, 6); fill(c, C("b08a5a"))
    for k in range(4 - int(ramp(F.u, 1.5, 3) * 4)): c.new_path(); c.arc(1505 + k * 30, 952, 12, 0, 7); fill(c, C("c8904a"))
    F.ch(NORA, x, 1120, walk_pose(d * .6, 1, 345, expr="smug"), alpha=.22)
    c = F.screen(); tag(c, 500, 220, "LIGHT-BENDING COAT ✓", "c6ff4a", fade_in(F.u, .4))
    if F.t > tw_("c07_n2", "cookies"): tag(c, 1450, 220, "GENERAL'S COOKIES: STOLEN", "ffd24a", fade_in(F.t, tw_("c07_n2", "cookies")))


@S("c07_n3")
def c07_beam(F):
    c = F.set("field", (1200, 760, 1.1))
    t2 = tw_("c07_n3", "second")
    F.ch(ELI, 600, 1050, dict(face=1, expr="determined", ra_to=(668, 905), la_to=(720, 880)))
    if F.t < t2:
        q = ramp(F.u, .5, 2.5); jx = lerp(1900, 1000, q); tgt = (jx - 60, 1000)
    else:
        q = ramp(F.t, t2 + .6, t2 + 1.6); tgt = (lerp(1500, 930, q), lerp(1060 - 384, 880, q))
    ang = math.atan2(tgt[1] - 890, tgt[0] - 668) * .35
    mz = beam_gun(c, (668, 905), ang, .9, F.t)
    if F.t < t2:
        car(c, jx, 1090, .8, -1, "5a6a44", F.t, 0); tractor(c, mz[0], mz[1], *tgt, F.t, .8)
    else:
        F.ch(GENERAL_NOCAP if F.t > t2 + .6 else GENERAL, 1500, 1060, dict(face=-1, expr="shock" if q > .3 else "neutral", **({"look": (-1, -.3)} if q > .3 else {})))
        if F.t > t2 + .6:
            hx, hy = tgt; c.save(); c.translate(hx, hy); c.rotate(-2 * q); c.new_path(); c.arc(0, 0, 44, math.pi * 1.02, math.pi * 1.98); c.close_path(); fill(c, C("3a4a2a"))
            c.new_path(); c.move_to(-46, 0); c.line_to(-70, 4); c.line_to(-40, 8); fill(c, mix(C("3a4a2a"), (0, 0, 0), .25)); c.restore()
            tractor(c, mz[0], mz[1], hx, hy, F.t, .8)
        if F.t > tw_("c07_n3", "nora"): F.ch(NORA, 300, 1050, dict(face=1, expr="happy", mouth="grin"))
    c = F.screen(); tag(c, 500, 200, "TRACTOR BEAM ✓", "c6ff4a", fade_in(F.u, .4))


@S("c07_n4")
def c07_attack(F):
    c = F.set("roof", (1200, 700, 1.0))
    grab = tw_("c07_n4", "grab")
    for k in range(9):
        x = 300 + k * 230 + 60 * math.sin(F.t * 1.3 + k); y = 260 + (k % 3) * 90 + 30 * math.cos(F.t * 2 + k)
        if F.t > grab and k in (3, 4, 5): x, y = 1150 + (k - 4) * 80, 700 + (k - 4) * 20
        drone(c, x, y, .8, F.t + k, angry=1)
    for k, x in enumerate((400, 650, 1850, 2050)): F.ch(SOLDIER(k), x, 960, dict(face=1 if x < 1200 else -1, expr="shock", ra=(2.3, .3), la=(2.1, .5)))
    F.ch(ELI, 1200, 960, dict(face=0, expr="determined", ra_to=(1260, 800), la_to=(1220, 810)))
    if F.t > grab: tractor(c, 1250, 790, 1150, 700, F.t, .9)
    c = F.screen(); panel(c, 1360, 40, [("DRONES", "20", "ff5a5a")], w=440)


@S("c07_n5")
def c07_hammer(F):
    c = F.set("roof", (1200, 700, 1.0))
    sw = ramp(F.u, .9, 2.0); ang = -1.2 + 2.4 * sw
    cx, cy = 1230 + math.sin(ang) * 520, 800 - math.cos(ang) * 520
    hit_u = .9 + 1.1 * .85
    r = random.Random(4); swarm = [(1560 + (k % 6) * 105 + r.uniform(-20, 20), 230 + (k // 6) * 120 + r.uniform(-20, 20)) for k in range(17)]
    for k, (x, y) in enumerate(swarm):                                    # the other 17, closing in
        if F.u < hit_u: drone(c, x - 40 * ramp(F.u, 0, hit_u) + 10 * math.sin(F.t * 2 + k), y + 8 * math.cos(F.t * 3 + k), .55, F.t + k, angry=1)
    for k in range(3): drone(c, cx + (k - 1) * 70, cy + (k - 1) * 20, .8, F.t, angry=1, broken=1)
    tractor(c, 1250, 790, cx, cy, F.t, .9)
    if F.u >= hit_u:
        fx = pulse(F.u, hit_u + .1, .5)
        for k, (x, y) in enumerate(swarm):
            if fx > 0: glow(c, x, y, 140, "ffb04a", .9 * fx); c.new_path(); c.arc(x, y, 50 * fx, 0, 7); fill(c, (1, .95, .7, .8 * fx))
            for j in range(3):                                           # every drone breaks into falling metal
                q = clamp((F.u - hit_u) / 2.2); px = x + (j - 1) * 50 * q * 3 + r.uniform(-20, 20); py = y + 1100 * q * q + 200 * q * (j - 1) * -.3
                c.save(); c.translate(px, py); c.rotate(F.t * 6 + k + j); c.rectangle(-16, -7, 32, 14); fill(c, C("6a6e80") if j else C("3a3e50")); c.restore()
    F.ch(ELI, 1200, 960, dict(face=0, expr="determined" if F.t < tw_("c07_n5", "notice") else "neutral", ra_to=(1260, 800), la_to=(1220, 810)))
    if F.t > tw_("c07_n5", "nora"): F.ch(NORA, 1950, 960, dict(face=-1, expr="happy", la=CROSS, ra=CROSS, tilt=.08))
    c = F.screen(); panel(c, 1360, 40, [("DRONES", "0" if F.u >= hit_u else "20" if F.u < .9 else "17", "c6ff4a" if F.u >= hit_u else "ff5a5a")], w=440)
    if F.t > tw_("c07_n5", "cool"): tag(c, 1550, 330, "NORA: \"KIND OF COOL\"", "ff8ac0", fade_in(F.t, tw_("c07_n5", "cool")))


# ============================================================ c08 the lullaby
def big_screen(F_, draw):
    c = F_.c; c.save(); c.rectangle(520, 160, 1360, 520); c.clip(); c.translate(520, 160); draw(c, 1360, 520); c.restore()


@S("c08_n1")
def c08_folder(F):
    c = F.set("bunker", (1200, 700, 1.05))
    q = ramp(F.u, .4, 2.0)
    def scr(c_, w, h):
        c_.rectangle(0, 0, w, h); fill(c_, C("0c2a34")); c_.new_path(); rrect(c_, w / 2 - 120, 140, 240, 180, 16); fill(c_, C("e8c040"))
        c_.new_path(); rrect(c_, w / 2 - 36, 210, 72, 64, 8); fill(c_, C("c83a3a") if q < 1 else C("5aff8a"))
        font(c_, 40); text(c_, "UNLOCKING " + str(int(q * 100)) + "%", w / 2 - 170, 420, (1, 1, 1))
    big_screen(F, scr)
    generals(F, (500, 750, 1700, 1950), y=1120)
    F.ch(ELI, 1200, 1130, dict(face=0, expr="determined", look=(0, -1)))


@S("c08_n2")
def c08_lullaby(F):
    c = F.set("bunker", (1200, 600, 1.35))
    def scr(c_, w, h):
        c_.rectangle(0, 0, w, h); fill(c_, C("1a1440")); glow(c_, w / 2, h / 2, 400, "8a6aff", .4)
        alien(c_, w / 2 - 60, h - 20, 420, F.t, dict(face=1, la=(.9, -1.0), ra=(.9, -1.0)), skin="9a7ae0")
        alien(c_, w / 2 + 40, h - 160, 160, F.t, dict(face=-1), skin="b89af0")
        notes(c_, w / 2, h / 2, F.t, 5, (.9, .8, 1), 160)
    big_screen(F, scr)
    c = F.screen(); tag(c, W / 2, 900, "WAR PLAN ✗   LULLABY ✓", "c6ff4a", fade_in(F.t, tw_("c08_n2", "lullaby")), size=38)


@S("c08_n3")
def c08_refugees(F):
    c = F.dark((.03, .03, .08)); c.restore(); c.save()
    q = ramp(F.u, .3, 2.5)
    glow(c, 500, 450, 260 * (1 - .7 * q), "ffb060", .8 * (1 - q)); c.new_path(); c.arc(500, 450, 120 * (1 - .6 * q), 0, 7); fill(c, mix(C("ffb060"), (.2, .1, .1), q))
    mothership(c, lerp(700, 1500, q), 480, 700, .9)
    big_word(c, W / 2, 200, "REFUGEES", "c6ff4a", fade_in(F.t, tw_("c08_n3", "refugees")), size=110)
    if F.t > tw_("c08_n3", "water"): tag(c, 1500, 800, "LOOKING FOR: WATER", "8af0e8", fade_in(F.t, tw_("c08_n3", "water")), size=40)


@S("c08_n4")
def c08_vrax(F):
    c = F.set("bunker", (1200, 600, 1.35))
    def scr(c_, w, h):
        c_.rectangle(0, 0, w, h); fill(c_, C("2a0c14")); glow(c_, w / 2, h / 2, 500, "ff3a3a", .25)
        alien(c_, w / 2, h + 300, 700, F.t, dict(face=0, expr="angry", crown=1, mouth="open" if int(F.t * 8) % 2 else None), skin="7a4ab0")
    big_screen(F, scr)
    c = F.screen(); name_card(c, 80, 60, "COMMANDER VRAX", "trusts nobody. especially humans.", "ff5a5a", fade_in(F.t, tw_("c08_n4", "vrax")))


# ============================================================ c09 the infiltration
@S("c09_n1")
def c09_stadium(F):
    c = F.set("stadium", (1250, 640, 1.0), (1250, 650, 1.05))
    alien(c, 1650, 1130, 800, F.t, dict(face=-1, expr="angry"), skin="5a4a90", armor="1a1c28")
    c = F.screen(); tag(c, 700, 220, "GUARD: 3 METERS", "ff5a5a", fade_in(F.t, tw_("c09_n1", "three")))


@S("c09_n2")
def c09_sneak(F):
    c = F.set("stadium", (1300, 700, 1.05))
    x, d = walk_x(F, 700, 1250)
    alien(c, 1650, 1130, 800, F.t, dict(face=-1, expr="neutral"), skin="5a4a90", armor="1a1c28")
    F.ch(NORA, x - 140, 1130, walk_pose(d * .7, 1, 345, expr="worried"), alpha=.25)
    F.ch(ELI, x, 1130, walk_pose(d * .7, 1, HT, expr="determined"), alpha=.25)
    c = F.screen(); panel(c, 1340, 40, [("STEPS", str(int(212 * F.p)) + "/212", "c6ff4a")], w=460)


@S("c09_n3")
def c09_download(F):
    c = F.set("stadium", (1200, 820, 1.7))
    p = 90 + 5 * ramp(F.t, tw_("c09_n3", "ninety"), tw_("c09_n3", "five"))
    c.new_path(); rrect(c, 1080, 960, 200, 120, 10); fill(c, C("d83a8a")); line(c, [(1180, 960), (1180, 900)], C("2a2a30"), 6)
    F.ch(ELI, 1000, 1150, dict(face=1, kneel=1, expr="determined", ra_to=(1110, 1010)), alpha=.35)
    F.ch(NORA, 1450, 1140, dict(face=-1, expr="worried" if F.t < tw_("c09_n3", "sneezes") else "shock", tilt=.25 * pulse(F.t, tw_("c09_n3", "sneezes"), .2)), alpha=.35)
    c = F.screen(); panel(c, 1340, 40, [("MAP", f"{int(p)}%", "ffd24a")], w=420)


@S("c09_nora4")
def c09_sorry(F):
    c = F.set("stadium", cu(1450, 1140, 2.2, 345))
    F.ch(NORA, 1450, 1140, dict(face=-1, expr="worried", la_to=(1420, 1140 - .78 * 345), ra_to=(1440, 1140 - .78 * 345)), alpha=.6)
    c = F.screen(); c.set_source_rgba(1, 0, 0, .25 * (int(F.t * 4) % 2)); c.paint()


@S("c09_n4")
def c09_escape(F):
    tb = tw_("c09_n4", "aim") - (F.t - F.u); q = ramp(F.u, tb + .8, F.D)
    c = F.set("stadium", (lerp(1300, 1560, q), 720, 1.15))
    alien(c, 1650, 1130, 800, F.t, dict(face=-1 if F.t < tw_("c09_n4", "turns") else 1, expr="angry", la=(2.0, .3), ra=(1.2, .2)), skin="5a4a90", armor="1a1c28")
    car(c, lerp(1700, 2350, q), 1185, 1.25, 1, "e8e4dc", F.t, 400)
    ex = lerp(1200, 1950, q); ey = 1130 - 110 * math.sin(q * math.pi)
    if q > 0: tractor(c, ex, ey - 200, lerp(1700, 2350, q) - 100, 1080, F.t, .8)
    F.ch(ELI, ex, ey, dict(face=1, expr="determined", rot=(-.9 * min(1, q * 3), (ex, ey - 180)), ra_to=(ex + 120, ey - 240)))
    F.ch(NORA, ex - 120, ey + 20, dict(face=1, expr="shock", mouth="open", rot=(-1.0 * min(1, q * 3), (ex - 120, ey - 160)), la=(2.4, .3), ra=(2.4, .3)))
    c = F.screen(); c.set_source_rgba(1, 0, 0, .18 * (int(F.t * 4) % 2)); c.paint()
    if F.t > tw_("c09_n4", "eighty"): panel(c, 1340, 40, [("SPEED", "80 KM/H", "ffd24a"), ("MAP", "100% ✓", "c6ff4a")], w=460)
