"""v3 chapters c01–c04: birth, baby, first steps + playground, kindergarten (Jay)."""
from shlib import *
from sets import hospital_bed, crib, barber_chair

def held_baby(F_, holder, x, yf, hh, face, bp=None, s=110, bl="8ab4ee", hp=None):
    """an adult holding the swaddled baby at the chest; hands placed on the bundle with IK"""
    bx, by = x + face * .16 * hh, yf - .6 * hh
    p = dict(hp or {}); p.update(face=face, la_to=(bx - 25, by + 10), ra_to=(bx + 25, by + 18))
    F_.ch(holder, x, yf, p)
    draw_baby(F_.c, bx, by, s, bp or dict(expr="smug"), F_.t, blanket=bl)
    if AURA(F_.t) > 0: aura_baby(F_.c, bx, by, s, F_.t)
    return bx, by


def aura_baby(c, x, y, s, t, a=1.):
    glow(c, x, y - s * .2, s * 1.4, "9a7aff", .25 * a)
    r = random.Random(4)
    for k in range(8):
        ph = (t * r.uniform(.3, .6) + r.random()) % 1; px = x + r.uniform(-s, s) * .8; py = y + s * .4 - ph * s * 1.6
        c.new_path(); c.arc(px, py, 3, 0, 7); fill(c, (1, 1, 1, .8 * math.sin(ph * math.pi) * a))


def mom_in_bed(F_, x=650, y=1120, expr="shock"):
    hospital_bed(F_.c, 300, 1000, y)
    F_.ch(MOM, x, y - 122, dict(face=1, floor=1, expr=expr, la=(.5, .6), ra=(.6, .5), noshadow=1))
    c = F_.c; c.new_path(); rrect(c, 520, y - 150, 480, 70, 26); fill(c, C("c8d8ec"))            # blanket over her legs


# ============================================================ c01 birth
@shot(None, 0, 0.)
def c01_logo(F):
    c = F.dark((.02, .02, .05)); c.restore(); c.save(); a = fade_in(F.u, .2, .8)
    glow(c, W / 2, H / 2 - 40, 260 + 20 * math.sin(F.t * 3), "8a6aff", .35 * a)
    big_word(c, W / 2, H / 2 - 40, "∞", "b8a8ff", a, size=200, rot=0)


@S("c01_n1", "you")
def c01_glow(F):
    c = F.set("hospital", (1150, 780, 2.2), (1150, 770, 2.5))
    held_baby(F, DOCTOR, 1050, 1120, 390, 1, dict(expr="smug"), s=130, hp=dict(expr="shock"))
    c = F.screen(); tag(c, W / 2 + 300, 260, "AURA: ∞", "c6ff4a", fade_in(F.t, tw_("c01_n1", "aura")), size=44)


@S("c01_n2")
def c01_lights(F):
    c = F.set("hospital", (1150, 640, 1.6), (1150, 640, 1.75))
    for x in (900, 1400):                                     # surgical lamps blazing
        c.new_path(); ell(c, x, 330, 160, 40); fill(c, C("e8ecef")); glow(c, x, 360, 420, "ffffff", .5)
    c = F.screen(); c.set_source_rgba(1, 1, 1, .5 * (1 - ramp(F.u, 0, 1.2))); c.paint()


@S("c01_n2", "every")
def c01_cry(F):
    c = F.set("nursery", (1200, 860, 1.4))
    for k, x in enumerate((700, 1000, 1300, 1600)):
        draw_baby(c, x, 920, 110, dict(expr="sad", mouth="open" if int(F.t * 6 + k) % 2 else "o"), F.t, blanket=["f0a8c8", "a8e0a8", "f0d070", "8ab4ee"][k]); crib(c, x, 1120, 220)


@S("c01_n2", "you")
def c01_look(F):
    c = F.set("hospital", (1180, 760, 2.0), (1180, 760, 2.15))
    held_baby(F, DOCTOR, 1080, 1120, 390, 1, dict(expr="neutral", look=(-.6, -.6)), s=130)
    c = F.screen(); tag(c, 1450, 260, "CRYING: 0%", "c6ff4a", fade_in(F.t, tw_("c01_n2", "don't")))


@S("c01_n3")
def c01_clipboard(F):
    c = F.set("hospital", (1200, 820, 1.25), (1200, 820, 1.32))
    mom_in_bed(F)
    q = ramp(F.u, .2, .8)
    F.ch(DOCTOR, 1250, 1120, dict(face=-1, expr="shock", la=(.3, .2), ra=(.3, .2)))
    c.save(); c.translate(lerp(1180, 1150, q), lerp(900, 1110, q)); c.rotate(q * 1.4); c.new_path(); rrect(c, -40, -55, 80, 110, 6); fill(c, C("c8a070")); c.rectangle(-30, -40, 60, 80); fill(c, C("f4f4f4")); c.restore()
    nt = tw_("c01_n3", "nurse")
    F.ch(NURSE, 1600, 1110, dict(face=-1, expr="shock", ra=(1.25, .9) if F.t > nt else DOWN, hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.2, rec=True)} if F.t > nt else None))
    if F.t > tw_("c01_n3", "monitor"):
        bt = (F.t * 2.2) % 1; c.save(); c.translate(160, 560); c.scale(1 + .06 * (bt < .15), 1 + .06 * (bt < .15)); c.restore()
        notes(c, 220, 520, F.t, 4, (.4, 1, .6), 60, seed=3)
    c = F.screen()
    if F.t > tw_("c01_n3", "beeping"): tag(c, 420, 220, "♪ THEME SONG ✓".replace("♪ ", ""), "c6ff4a", fade_in(F.t, tw_("c01_n3", "beeping")))


@S("c01_doc1")
def c01_doc(F):
    c = F.set("hospital", cu(1250, 1120, 2.1, 390), cu(1250, 1120, 2.25, 390))
    F.ch(DOCTOR, 1250, 1120, dict(face=0, expr="raised", la=(.3, .2), ra=(.3, .2)))
    c = F.screen(); name_card(c, 80, 60, "DR. PATEL", "delivered 4,000 babies. never this.", a=fade_in(F.u, .1) * (1 - ramp(F.u, 2.2, 2.6)))


@S("c01_n4")
def c01_dad(F):
    c = F.set("hospital", (1300, 820, 1.35))
    fn = tw_("c01_n4", "faints") - (F.t - F.u); q = ramp(F.u, fn - .1, fn + .6)
    p = dict(face=-1, expr="shock" if q == 0 else "tired", mouth="o" if F.t > tw_("c01_n4", "wow") - .1 and q == 0 else None)
    if q > 0: p.update(rot=(1.45 * q, (1550, 1120)))
    F.ch(DAD, 1550, 1120, p)
    held_baby(F, NURSE, 1150, 1110, 370, 1, dict(expr="neutral", look=(.8, 0)), s=110)


@S("c01_n4", "above")
def c01_number(F):
    c = F.set("hospital", (1150, 760, 2.3), (1150, 750, 2.5))
    bx, by = held_baby(F, NURSE, 1050, 1110, 370, 1, dict(expr="smug"), s=120)
    a = fade_in(F.u, .2)
    c.save(); c.set_dash([10, 8]); line(c, [(bx, by - 90), (bx, by - 160)], (.8, .75, 1, .8 * a), 3); c.restore()
    tag(c, bx, by - 190, "AURA: ∞" if F.t > tw_("c01_n4", "aura") else "AURA: ???", "c6ff4a", a, size=30)


@S("c01_n4", "infinity", off=.9)
def c01_title(F):
    c = F.set("hospital", (1150, 760, 2.0), (1150, 760, 2.1))
    held_baby(F, NURSE, 1050, 1110, 370, 1, dict(expr="smug", mouth="smile"), s=120)
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .55 * fade_in(F.u, 0, .4)); c.fill()
    a = fade_in(F.u, .15, .3)
    big_word(c, W / 2, 400, "WHAT IF YOU WERE BORN WITH", "ffffff", a, size=74, rot=0); big_word(c, W / 2, 560, "UNLIMITED AURA?", "c6ff4a", a, size=124, rot=-.02, scale=.9 + .1 * a)
    F.nocap = True


# ============================================================ c02 baby
@S("c02_n1")
def c02_nursery(F):
    c = F.set("nursery", (1200, 820, 1.15))
    arr = ramp(F.u, 0, 1.4); turn = F.t > tw_("c02_n1", "stop")
    cols = ["f0a8c8", "a8e0a8", "f0d070", "8ab4ee", "f0a8c8", "a8e0a8"]
    for k, x in enumerate((420, 720, 1020, 1620, 1920, 2220)):
        cry = not turn and int(F.t * 6 + k) % 2
        draw_baby(c, x, 920, 90, dict(expr="shock" if turn else "tired", mouth="open" if cry else ("o" if turn else None), look=(clamp((1320 - x) / 400, -1, 1), 0) if turn else (0, 0)), F.t, blanket=cols[k]); crib(c, x, 1120, 200)
    mx = lerp(2700, 1320, arr); draw_baby(c, mx, 920, 95, dict(expr="smug"), F.t); crib(c, mx, 1120, 210); aura_baby(c, mx, 920, 95, F.t)
    F.ch(NURSE, mx + 200, 1110, walk_pose(abs(mx - 2700), -1, 370, la_to=(mx + 110, 1000)) if arr < 1 else dict(face=-1, expr="shock"))
    if not turn: c = F.screen(); tag(c, 500, 220, "CRYING: 12/12", "ff5a5a", 1)
    else: c = F.screen(); tag(c, 500, 220, "CRYING: 0/12", "c6ff4a", 1)


@S("c02_n2")
def c02_bottle(F):
    c = F.set("living_room", (1150, 820, 2.0), (1150, 820, 2.1))
    c.new_path(); rrect(c, 900, 830, 460, 160, 40); fill(c, C("5a8a9a"))                       # sofa cushion close
    draw_baby(c, 1130, 860, 160, dict(expr="smug", look=(.5, 0)), F.t); aura_baby(c, 1130, 860, 160, F.t)
    sip = .5 + .5 * math.sin(F.t * 1.2)
    c.save(); c.translate(1150, 818); c.rotate(-2.356 + .12 * sip)                            # nipple at the mouth, bottle up and away
    c.new_path(); c.arc(0, 0, 12, 0, math.pi); fill(c, C("e8c890")); c.new_path(); rrect(c, -18, 6, 36, 90, 12); fill(c, (.95, .97, 1, .9)); c.rectangle(-18, 50, 36, 46); fill(c, C("f8f4ea")); c.restore()
    c.new_path(); c.arc(1178, 800, 13, 0, 7); fill(c, C("9ac0f0"))                              # little hand on the bottle
    c = F.screen(); tag(c, 1460, 240, "COFFEE ON A BALCONY ✓", "c6ff4a", fade_in(F.u, 1.0))


@S("c02_n2", "your")
def c02_views(F):
    c = F.dark((.05, .05, .09)); c.restore(); c.save()
    def fn(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("101014"))
        for k, (ttl, v, hl) in enumerate((("baby drinks milk like a boss", counter_val(F.t, F.t - F.u, F.t - F.u + 2.5, 0, 48_000_000), True), ("OUR WEDDING ❤", "212", False))):
            yy = y + 120 + k * 330; c_.new_path(); rrect(c_, x + 20, yy, w - 40, 230, 12); fill(c_, C("2a2a36") if not hl else C("3a3a5a"))
            if hl: draw_baby(c_, x + w / 2, yy + 150, 120, dict(expr="smug"), F.t)
            else:
                for j in range(2): draw_char(c_, [DAD, MOM][j], x + w / 2 - 50 + j * 100, yy + 220, 200, dict(face=0, expr="happy"), F.t)
            font(c_, 26); text(c_, ttl.replace(" ❤", ""), x + 24, yy + 262, (1, 1, 1)); text(c_, v + " views", x + 24, yy + 296, C("c6ff4a") if hl else (.6, .6, .65))
    phone_screen(c, F.t, fn)


@S("c02_mom1")
def c02_nod(F):
    c = F.set("living_room", (1050, 800, 1.6))
    nod = pulse(F.t, tw_("c02_mom1", "nod") - .2, .3)
    held_baby(F, MOM, 1050, 1120, 385, 1, dict(expr="smug", tilt=.25 * nod), s=120, hp=dict(expr="shock", mouth=None))
    c = F.screen(); tag(c, 1450, 260, "NOD ✓", "c6ff4a", fade_in(F.t, tw_("c02_mom1", "nod")))


@S("c02_n3")
def c02_highchair(F):
    c = F.set("kitchen", (1250, 860, 1.6))
    c.new_path(); rrect(c, 1080, 930, 200, 24, 8); fill(c, C("f4f4f4")); line(c, [(1100, 954), (1060, 1130)], C("d8d8d8"), 10); line(c, [(1260, 954), (1300, 1130)], C("d8d8d8"), 10)
    c.new_path(); rrect(c, 1120, 760, 130, 190, 30); fill(c, C("f4f4f4"))
    draw_char(c, MAX_TOD, 1185, 1000, 160, dict(face=0, sit=1, expr="smug", la=(.9, .4), ra=(.9, .4), noshadow=1), F.t)
    dr = tw_("c02_n3", "drop") - (F.t - F.u); pk = tw_("c02_n3", "picks") - (F.t - F.u)
    q = ramp(F.u, dr, dr + .5)
    pick = ramp(F.u, pk, pk + .8)
    dx = lerp(1700, 1420, ramp(F.u, pk - .8, pk))
    F.ch(DAD, dx, 1130, dict(face=-1, expr="neutral" if F.t < tw_("c02_n3", "failed") else "sad", lean=-.6 * pulse(F.u, pk + .3, .5), ra_to=(1330, 1120 - 260 * pick) if pick > 0 else None))
    if pick <= 0: spoon(c, lerp(1250, 1330, q), lerp(920, 1110, q), q * 3, 1.)
    elif pick < 1: spoon(c, 1335, 1110 - 260 * pick, .5, 1.)
    else: spoon(c, 1250, 930, -.3, 1.)
    if F.t > tw_("c02_n3", "failed"): c = F.screen(); tag(c, 1450, 250, "DAD: TEST FAILED", "ff5a5a", fade_in(F.t, tw_("c02_n3", "failed")))


@S("c02_n3b")
def c02_fan(F):
    c = F.set("living_room", (1150, 600, 1.5))
    sp = F.t * (3 if F.t < tw_("c02_n3b", "nice") else 14)
    c.new_path(); ell(c, 1150, 260, 40, 16); fill(c, C("e8e0d0")); line(c, [(1150, 120), (1150, 250)], C("8a8a90"), 6)
    for k in range(4):
        a = sp + k * math.pi / 2; c.save(); c.translate(1150, 262); c.scale(1, .22); c.rotate(a); c.new_path(); rrect(c, 20, -22, 240, 44, 20); fill(c, C("b08a5a")); c.restore()
    draw_baby(c, 1150, 840, 150, dict(expr="smug", look=(0, -1), mouth="o" if abs(F.t - tw_("c02_n3b", "nice")) < .4 else None), F.t); aura_baby(c, 1150, 840, 150, F.t)
    if F.t > tw_("c02_n3b", "nice"): c = F.screen(); big_word(c, W / 2, 250, "\"NICE.\"", "ffffff", fade_in(F.t, tw_("c02_n3b", "nice")), size=96)


@S("c02_n4")
def c02_sneeze(F):
    c = F.set("living_room", (1450, 620, 1.3))
    sn = tw_("c02_n4", "sneeze") - (F.t - F.u); w = ramp(F.u, sn, sn + .5)
    draw_baby(c, 1100, 950, 120, dict(expr="tired" if pulse(F.u, sn, .2) > .2 else "smug", tilt=.3 * pulse(F.u, sn, .25)), F.t); aura_baby(c, 1100, 950, 120, F.t)
    for sd in (0, 1):                                         # curtains billowing although the window is shut
        x0 = 1380 if sd == 0 else 1940; c.save(); c.translate(x0, 170); c.new_path(); c.move_to(0, 0); c.line_to(60, 0)
        c.curve_to(60 + 25 * w * math.sin(F.t * 5), 220, 55 + 35 * w, 360, 60 + 45 * w * math.sin(F.t * 4 + 1), 470); c.line_to(0 + 30 * w * math.sin(F.t * 4 + 1), 470); c.close_path(); fill(c, C("c86a4a")); c.restore()
    c = F.screen(); tag(c, 1450, 900, "WINDOWS: CLOSED", "ffd24a", fade_in(F.u, sn + .6))


# ============================================================ c03 first steps, haircut, playground
@S("c03_n1")
def c03_steps(F):
    c = F.set("living_room", (1150, 860, 1.4))
    st = tw_("c03_n1", "you") - (F.t - F.u)
    x, d = walk_x(F, 850, 1300, st, F.D)
    for k, (ch, xx) in enumerate(((MOM, 520), (DAD, 1650))):
        F.ch(ch, xx, 1110, dict(face=1 if xx < 1100 else -1, expr="shock", ra=(1.2, .9), la=(1.2, .9), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.2, rec=True)}))
    F.ch(MAX_TOD, x, 1150, walk_pose(d * .5, 1, 165, expr="smug") if F.u > st else dict(face=1, expr="neutral"))
    sal = F.t > tw_("c03_n1", "dog")
    dog(c, 1950, 1150, .9, -1, look=1, t=F.t, tail=1)
    if sal: line(c, [(1815, 1010), (1790, 950)], C("c8a070"), 12)
    c = F.screen()
    if F.t > tw_("c03_n1", "slow"): tag(c, 420, 220, "SLOW MOTION ✓", "c6ff4a", fade_in(F.t, tw_("c03_n1", "slow")))
    if sal: tag(c, 1500, 220, "DOG: SALUTING", "ffd24a", fade_in(F.t, tw_("c03_n1", "dog")))


@S("c03_n2")
def c03_grandma(F):
    c = F.set("living_room", cu(1250, 1120, 2.0, 340), cu(1250, 1120, 2.15, 340))
    hd = F.ch(GRANDMA, 1250, 1120, dict(face=-1, expr="sad", mouth="smile", la_to=(1215, 1120 - .66 * 340), ra_to=(1290, 1120 - .66 * 340)))
    tears(c, hd["head"], hd["R"], F.t)
    c = F.screen(); name_card(c, 80, 60, "GRANDMA", "has cried at every movie since 1962", a=fade_in(F.u, .1) * (1 - ramp(F.u, 2.4, 2.8)))


@S("c03_n2b")
def c03_haircut(F):
    c = F.set("barbershop", (1250, 860, 1.5))
    barber_chair(c, 1200, 1140)
    F.ch(MAX_TOD, 1200, 1060, dict(face=0, sit=1, expr="smug", noshadow=1))
    br = Ch("BARBER", 390, "f4f4f4", "d8d8d8", "2a2a3a", "2a2a2a", "quiff", "3a2a1a", extra={"glasses": 1})
    back = ramp(F.t, tw_("c03_n2b", "steps"), tw_("c03_n2b", "steps") + .6)
    give = F.t > tw_("c03_n2b", "money")
    F.ch(br, 1430 + 120 * back, 1130, dict(face=-1, expr="shock" if back > 0 else "neutral", ra_to=(1300 - 0 * back, 830) if back == 0 else ((1.3, .2) if give else DOWN),
                                       hold={"ra": lambda c_, hp, a_: [line(c_, [hp, (hp[0] - 40, hp[1] - 14)], C("b8bcc4"), 5), line(c_, [hp, (hp[0] - 40, hp[1] + 10)], C("b8bcc4"), 5)]}))
    c = F.screen()
    if F.t > tw_("c03_n2b", "improve"): tag(c, 1450, 240, "HAIR CUT: 1", "ffd24a", fade_in(F.t, tw_("c03_n2b", "improve")))
    if give: tag(c, 1450, 320, "REFUND ✓  SCISSORS ✓", "c6ff4a", fade_in(F.t, tw_("c03_n2b", "money")))


@S("c03_n3")
def c03_swings(F):
    c = F.set("playground", (1150, 860, 1.3))
    jp = ramp(F.t, tw_("c03_n3", "three"), tw_("c03_n3", "three") + .5)
    for k, x0 in enumerate((650, 810, 940)):
        x = x0 + (300 + k * 120) * jp; y = 1080 - math.sin(jp * math.pi) * 120
        F.ch(extra(100 + k, 210), x, y, dict(face=1, expr="shock", la=(2.4, .3), ra=(2.4, .3)) if 0 < jp < 1 else dict(face=-1, expr="shock"))
    x, d = walk_x(F, 1500, 1350, 0, 1.2)
    F.ch(MAX_KID, x, 1150, walk_pose(d, -1, 225, expr="smug") if F.u < 1.2 else dict(face=-1, expr="smug"), h=225)


@S("c03_n3", "the", 2)
def c03_throne(F):
    c = F.set("playground", (1210, 940, 1.9))
    up = ramp(F.u, 0, 1.6)
    c.new_path(); c.move_to(1100, 1060); c.line_to(1100, 1060 - 160 * up); c.line_to(1140, 1060 - 160 * up); c.line_to(1150, 1060 - 60 * up); c.line_to(1270, 1060 - 60 * up)
    c.line_to(1280, 1060 - 160 * up); c.line_to(1320, 1060 - 160 * up); c.line_to(1320, 1060); c.close_path(); fill(c, C("e8cc90"))
    for k, x in enumerate((960, 1460)):
        F.ch(extra(110 + k, 200), x, 1080, dict(face=1 if x < 1200 else -1, kneel=1, expr="happy", ra_to=(x + (60 if x < 1200 else -60), 1060)), h=200)
    if up >= 1: F.ch(MAX_KID, 1210, 1080, dict(face=0, sit=1, expr="smug"), h=225)
    c = F.screen(); tag(c, 1450, 240, "THRONE (SAND) ✓", "c6ff4a", fade_in(F.u, 1.6))


@S("c03_n4")
def c03_pigeons(F):
    x, d = walk_x(F, 600, 1500); c = F.set("street", (x + 100, 820, 1.2))
    F.ch(MAX_KID, x, 1070, walk_pose(d, 1, 225, expr="smug"), h=225)
    n = 1 + int(ramp(F.u, .5, F.D - .5) * 14)
    for k in range(n):
        bx = x - 120 - k * 70; hop = abs(math.sin(F.t * 9 + k)) * 10
        bird(c, bx, 1070 - hop, .8, 1, F.t)
    c = F.screen(); tag(c, 1450, 220, f"PIGEONS: {n}", "c6ff4a", 1)


# ============================================================ c04 kindergarten, Jay
@S("c04_n1")
def c04_corner(F):
    c = F.set("kindergarten", (1200, 860, 1.15))
    lunch = F.t > tw_("c04_n1", "lunch")
    F.ch(MAX_KID, 1900, 1150, dict(face=-1, floor=1, expr="neutral"), h=225)
    for k in range(7):
        x0 = 400 + k * 150; x = 1500 + (k % 4) * 110 - (k // 4) * 50 if lunch else x0
        F.ch(extra(120 + k, 220), x, 1150 + (k % 2) * 20 if lunch else 1150, dict(face=1, floor=1, expr="happy"), h=215)
    if lunch: c = F.screen(); tag(c, 600, 220, "SAME CORNER: 31", "c6ff4a", 1)


@S("c04_n2")
def c04_blue(F):
    c = F.set("kindergarten", (1200, 900, 1.35))
    week = F.t > tw_("c04_n2", "for")
    for k, x in enumerate((600, 900, 1500, 1800)):
        F.ch(extra(130 + k, 215), x, 1150, dict(face=1 if x < 1200 else -1, floor=1, expr="happy", ra_to=(x + (60 if x < 1200 else -60), 1110), hold={"ra": lambda c_, hp, a_, w_=week: line(c_, [hp, (hp[0] + 30, hp[1] + 20)], C("3a6ad8") if w_ else C(EXTRA_COLS[k]), 9)}), h=215)
        c.new_path(); rrect(c, x + (40 if x < 1200 else -140), 1120, 100, 60, 4); fill(c, C("f8f4ea"))
        if week: c.new_path(); c.arc(x + (90 if x < 1200 else -90), 1150, 20, 0, 7); fill(c, C("3a6ad8"))
    F.ch(MAX_KID, 1200, 1160, dict(face=0, floor=1, expr="smug", ra=(1.2, .6), hold={"ra": lambda c_, hp, a_: line(c_, [hp, (hp[0] + 26, hp[1] - 20)], C("3a6ad8"), 10)}), h=225)
    c = F.screen()
    if F.t > tw_("c04_n2", "runs"): tag(c, W / 2, 220, "BLUE CRAYONS: SOLD OUT", "ff5a5a", fade_in(F.t, tw_("c04_n2", "runs")))


@S("c04_n3")
def c04_jay(F):
    c = F.set("kindergarten", (1350, 920, 1.6))
    F.ch(MAX_KID, 1150, 1150, dict(face=1, floor=1, expr="neutral"), h=225)
    hd = F.ch(JAY_KID, 1500, 1150, dict(face=-1, floor=1, expr="neutral", ra_to=(1440, 1150 - .5 * 220)), h=220)
    c.save(); c.translate(1435, 1150 - .5 * 220); c.new_path(); c.move_to(-30, 10); c.line_to(30, 10); c.line_to(0, -30); c.close_path(); fill(c, C("e8c890")); c.restore()
    c = F.screen(); name_card(c, 80, 60, "JAY", "not impressed. has a sandwich.", a=fade_in(F.u, .2) * (1 - ramp(F.u, 2.6, 3.0)))


@S("c04_jay1")
def c04_pickle(F):
    c = F.set("kindergarten", (1330, 940, 1.9))
    F.ch(MAX_KID, 1150, 1150, dict(face=1, floor=1, expr="raised"), h=225)
    pk = F.t > tw_("c04_jay1", "pickle") - .3
    F.ch(JAY_KID, 1480, 1150, dict(face=-1, floor=1, expr="neutral", ra_to=(1360, 1050) if pk else (1430, 1060),
                                    hold={"ra": lambda c_, hp, a_: (c_.new_path(), ell(c_, hp[0] - 10, hp[1], 22, 9, -.4), fill(c_, C("6a9a3a")))} if pk else None), h=220)


@S("c04_n4")
def c04_friends(F):
    c = F.set("kindergarten", (1330, 940, 1.7), (1330, 940, 1.85))
    tk = ramp(F.t, tw_("c04_n4", "take"), tw_("c04_n4", "take") + .5)
    F.ch(MAX_KID, 1180, 1150, dict(face=1, floor=1, expr="happy", ra_to=(1260 - 40 * tk, 1050 + 40 * tk), hold={"ra": lambda c_, hp, a_: (c_.new_path(), ell(c_, hp[0], hp[1], 22, 9, -.4), fill(c_, C("6a9a3a")))} if tk > 0 else None), h=225)
    F.ch(JAY_KID, 1470, 1150, dict(face=-1, floor=1, expr="happy"), h=220)
    if F.t > tw_("c04_n4", "best"): c = F.screen(); tag(c, W / 2, 230, "BEST FRIEND ✓", "c6ff4a", fade_in(F.t, tw_("c04_n4", "best")), size=40)
