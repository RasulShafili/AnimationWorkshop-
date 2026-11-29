"""Chapters c09–c13: the problem, trying to lose it, the talent show, the aura breaks, the ending."""
from shlib import *


# ============================================================ c09 the problem
@S("c09_n1")
def c09_trailer(F):
    c = F.set("hallway", (1300, 820, 1.35), (1300, 820, 1.45))
    F.ch(extra(80), 1550, 1100, dict(face=-1, expr="shock", talk=1, la=(1.4, .4), ra=(2.5, .3)))
    F.ch(MAX, 1150, 1130, dict(face=1, expr="bored"))
    c = F.screen(); letterbox(c, fade_in(F.u, .3)); F.capy = 1040
    if F.t > tw_("c09_n1", "trailer") - .5:
        a = fade_in(F.t, tw_("c09_n1", "trailer") - .5); font(c, 40); text(c, "IN A WORLD... WHERE ONE BOY...", W / 2 - 330, 90, (1, 1, 1, a))


@S("c09_n2")
def c09_jokes(F):
    c = F.set("cafeteria", (1200, 820, 1.2))
    lg = F.t > tw_("c09_n2", "everyone") or F.t > tw_("c09_n2", "everyone", 2)
    harder = F.t > tw_("c09_n2", "everyone", 2)
    crowd_row(F, [520, 760, 1640, 1880], 1110, seed=21, faces=(1, 1, -1, -1), expr="happy" if lg else "neutral", cheer=.6 * lg + .6 * harder)
    F.ch(MAX, 1200, 1130, dict(face=0, expr="neutral", talk=F.t < tw_("c09_n2", "everyone")))
    c = F.screen()
    tag(c, 560, 260, "JOKE: BAD", "ff5a5a", fade_in(F.t, tw_("c09_n2", "bad")))
    tag(c, 1360, 260, "JOKE: NONE", "ff5a5a", fade_in(F.t, tw_("c09_n2", "no")))


@S("c09_n3")
def c09_test(F):
    c = F.dark((.06, .06, .09)); c.restore(); c.save()
    c.save(); c.translate(W / 2, H / 2 - 60); c.rotate(-.04); c.new_path(); rrect(c, -330, -400, 660, 760, 8); fill(c, C("f8f6f0"))
    for k in range(9): line(c, [(-280, -260 + k * 64), (230 - (k % 3) * 70, -260 + k * 64)], C("b8b8c0"), 4)
    font(c, 40); text(c, "MATH TEST", -280, -320, C("2a2a30"))
    sw = ramp(F.t, tw_("c09_n3", "gives"), tw_("c09_n3", "gives") + .3)
    if sw < 1: font(c, 120); text(c, "12/100", -40, -240, (.85, .2, .2, 1 - sw))
    if sw > 0: big_word(c, 150, -280, "A+", "d83a3a", sw, size=200, rot=.1)
    c.restore()
    if F.t > tw_("c09_n3", "apologizes"): tag(c, W / 2, 980, "SORRY FOR THE TEST", "c6ff4a", fade_in(F.t, tw_("c09_n3", "apologizes")))
    F.nocap = F.t > tw_("c09_n3", "apologizes")


@S("c09_n3", "a", 2)
def c09_hug(F):
    c = F.set("classroom", (1250, 820, 1.4))
    teacher = Ch("TEACHER", 390, "6a8a5a", "4a6a3a", "3a3a48", "4a3a2a", "short", "8a8a90", extra={"glasses": 1})
    hug = ramp(F.u, .1, .5)
    F.ch(MAX, 1300, 1130, dict(face=-1, expr="raised"))
    F.ch(teacher, 1420 - 60 * hug, 1120, dict(face=-1, expr="happy", la_to=(1250, 1120 - .55 * 390) if hug > .5 else None, ra_to=(1270, 1120 - .6 * 390) if hug > .5 else None))
    hearts(c, 1360, 650, F.t, 3)


@S("c09_n4")
def c09_jay_leaves(F):
    c = F.set("cafeteria", (1200, 820, 1.15))
    table_side(c, 760, 1650, 1150, 150, "a8885a")
    for k, x in enumerate((850, 1000, 1400, 1550)):
        F.ch(extra(90 + k), x, 1150, dict(face=1 if x < 1200 else -1, sit=1, expr="happy", look=(1 if x < 1200 else -1, 0)))
    F.ch(MAX, 1200, 1150, dict(face=0, sit=1, expr="worried", look=(1, 0)))
    table_side(c, 740, 1670, 1150, 150, "a8885a", legs=False)
    x, d = walk_x(F, 1700, 2150, .3)
    F.ch(JAY, x, 1130, walk_pose(d, 1, 350, expr="sad", la=(.9, 1.3), ra=(.9, 1.3)) if F.u > .3 else dict(face=1, expr="sad", la=(.9, 1.3), ra=(.9, 1.3)))
    c = F.screen(); tag(c, 1500, 240, "JAY'S SEAT: TAKEN", "ff5a5a", fade_in(F.t, tw_("c09_n4", "fans")))


@S("c09_jay3")
def c09_extra(F):
    c = F.set("hallway", cu(1350, 1115, 2.1, 350), cu(1350, 1115, 2.25, 350))
    F.ch(JAY, 1350, 1115, dict(face=-1, expr="sad", look=(-.6, .5), la=POCKET, ra=POCKET))
    c = F.screen(); tag(c, 600, 300, "ROLE: EXTRA", "ffd24a", fade_in(F.t, tw_("c09_jay3", "extra")))


@S("c09_max1")
def c09_bestfriend(F):
    c = F.set("hallway", cu(1150, 1130, 2.1), cu(1150, 1130, 2.2))
    F.ch(MAX, 1150, 1130, dict(face=1, expr="worried", ra=(1.45, .05), la=DOWN))


@S("c09_n4b")
def c09_crowd_between(F):
    c = F.set("hallway", (1300, 820, 1.2))
    F.ch(MAX, 900, 1130, dict(face=1, expr="worried", ra=(1.45, .05)))
    x, d = walk_x(F, 1650, 2250, .4)
    F.ch(JAY, x, 1120, walk_pose(d, 1, 350, expr="sad", la=POCKET, ra=POCKET) if F.u > .4 else dict(face=1, expr="sad"))
    q = ramp(F.u, 0, .8)
    xs = [lerp(-200 + k * 90, 1080 + k * 95, q) for k in range(5)]
    crowd_row(F, xs, 1160, seed=33, h=350, faces=(-1,), expr="happy", phones=.6, cheer=.4)
    c = F.screen(); tag(c, 1300, 230, "FANS: 40", "ffd24a", fade_in(F.t, tw_("c09_n4b", "forty")))


@S("c09_n5")
def c09_call(F):
    c = F.set("bedroom_night", (700, 860, 1.55))
    F.ch(MAX, 640, 1085, dict(face=1, sit=1, expr="sad", look=(.3, .3), ra_to=(688, 1085 + .17 * HT - .8 * HT), la=(.4, .5),
                              hold={"ra": lambda c_, hp, a_: phone_hand(c_, (hp[0] + 6, hp[1] + 26), 1.4, "6a9aff")}), )
    c = F.screen()
    vm = F.t > tw_("c09_n5", "voicemail") - .2
    c.new_path(); rrect(c, 1300, 140, 520, 150, 22); fill(c, (.05, .06, .12, .85)); font(c, 36); text(c, "Calling JAY..." if not vm else "VOICEMAIL", 1340, 205, (1, 1, 1) if not vm else C("ff5a5a"))
    font(c, 26); text(c, "00:0" + str(int(F.u) % 10), 1340, 250, (.7, .7, .8))
    if F.t > tw_("c09_n5", "feels"):
        panel(c, 80, 60, [("AURA", "∞", "c6ff4a"), ("FEELS LIKE", "0", "ff5a5a")], w=430, a=fade_in(F.t, tw_("c09_n5", "feels")))


# ============================================================ c10 trying to lose it
@S("c10_n1")
def c10_trip(F):
    c = F.set("hallway", (1300, 820, 1.25))
    tr = tw_("c10_n1", "trip") - (F.t - F.u); q = ramp(F.u, tr, tr + 2.4)     # slow-motion fall
    x, d = walk_x(F, 900, 1200, 0, tr)
    if q <= 0: F.ch(MAX, x, 1130, walk_pose(d, 1, HT, expr="neutral"))
    else:
        F.ch(MAX, 1200 + 40 * q, 1130, dict(face=1, expr="shock", rot=(1.35 * ease(q), (1200 + 40 * q, 1130)), la=(2.4 * q, .3), ra=(2.0 * q, .5), ll=(.5 * q, .3), rl=(-.6 * q, .6)))
    crowd_row(F, [1650, 1850, 2050], 1100, seed=41, faces=(-1,), phones=1., expr="shock")
    c = F.screen()
    if q > .1: tag(c, 400, 240, "SLOW MOTION ✓", "c6ff4a", 1)


@S("c10_n1", "somebody")
def c10_meme(F):
    c = F.dark((.05, .05, .09)); c.restore(); c.save()
    def fn(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("101014"))
        mini_scene(c_, x, y + 150, w, w * 1.1, "hallway", lambda c2: draw_char(c2, MAX, 1200, 1130, None, dict(face=1, expr="smug", rot=(1.2, (1200, 1130)), la=(2.2, .3), ra=(2.0, .4)), F.t), (1300, 900, 1.6))
        font(c_, 44); text(c_, "SIGMA FALL", x + 70, y + 210, (1, 1, 1))
        font(c_, 30); text(c_, "how is falling this cool", x + 40, y + 150 + w * 1.1 + 60, (1, 1, 1))
    phone_screen(c, F.t, fn)
    tag(c, 1450, 300, "+50,000 AURA", "c6ff4a", fade_in(F.t, tw_("c10_n1", "plus")), size=42)


@S("c10_n2")
def c10_sandals(F):
    c = F.set("street", (1250, 1010, 2.4))
    F.ch(MAX, 1250, 1060, dict(face=1, expr="smug"))
    for sx in (1215, 1285):                                 # white socks + sandal straps
        c.new_path(); rrect(c, sx - 8, 1010, 30, 46, 8); fill(c, C("f4f4f4"))
        line(c, [(sx - 14, 1050), (sx + 40, 1050)], C("8a5a2a"), 8); line(c, [(sx - 6, 1062), (sx + 38, 1062)], C("6a4a22"), 6)


@S("c10_n2", "by")
def c10_soldout(F):
    c = F.dark((.05, .07, .12)); c.restore(); c.save()
    for k, (cx, cy, nm) in enumerate(((560, 360, "USA"), (840, 640, "BRAZIL"), (1080, 300, "GERMANY"), (1500, 420, "JAPAN"))):
        a = fade_in(F.u, .3 + k * .35)
        c.new_path(); rrect(c, cx - 190, cy - 120, 380, 240, 14); fill(c, (.92, .9, .86, a))
        font(c, 34); text(c, nm, cx - tw(c, nm) / 2, cy - 50, (.2, .2, .25, a))
        c.save(); c.translate(cx, cy + 40); c.rotate(-.12); c.new_path(); rrect(c, -150, -40, 300, 80, 10); c.set_source_rgba(.85, .2, .2, a); c.set_line_width(7); c.stroke()
        font(c, 40); text(c, "SOLD OUT", -110, 16, (.85, .2, .2, a)); c.restore()


@S("c10_n3")
def c10_fork(F):
    c = F.set("cafeteria", (1250, 900, 1.7))
    table_side(c, 1050, 1600, 1150, 150, "a8885a")
    sc = math.sin(F.t * 5) * .3
    F.ch(MAX, 1250, 1150, dict(face=1, sit=1, expr="smug", ra_to=(1360, 960 + 40 * sc), la=(.4, .6),
                               hold={"ra": lambda c_, hp, a_: (line(c_, [hp, (hp[0] + 40, hp[1] + 40)], C("c8ccd4"), 5), [line(c_, [(hp[0] + 36 + j * 5, hp[1] + 36), (hp[0] + 48 + j * 5, hp[1] + 52)], C("c8ccd4"), 3) for j in range(3)])}))
    table_side(c, 1040, 1610, 1150, 150, "a8885a", legs=False)
    c.new_path(); ell(c, 1420, 990, 70, 22); fill(c, C("e8e4dc")); c.new_path(); ell(c, 1420, 985, 56, 12); fill(c, C("d8803a"))


@S("c10_n3", "fork", 2)
def c10_restaurant(F):
    c = F.set("street", (1200, 640, 1.3))
    c.rectangle(850, 330, 700, 170); fill(c, C("2a2a36")); font(c, 90); text(c, "FORK SOUP", 900, 450, C("ffd24a"))
    a = fade_in(F.t, tw_("c10_n3", "star"))
    big_word(c, 1620, 330, "★", "ffd24a", a, size=150, rot=.1)
    crowd_row(F, [700 + k * 140 for k in range(8)], 1060, seed=51, faces=(1,), h=340, expr="happy")


@S("c10_n3b")
def c10_sleep(F):
    c = F.set("bedroom_night", (1000, 940, 1.6))
    lying_head_right(F, MAX, 930, 985, dict(expr="tired"))
    quilt(c, 470, 885, 955, 1060, "3a5aa8")
    c.new_path(); rrect(c, 1110, 952, 100, 48, 12); fill(c, C("2a2a30")); font(c, 30); text(c, "8:00", 1124, 988, C("ff5a4a"))
    c = F.screen(); tag(c, 1450, 220, "SATURDAY", "ffd24a", fade_in(F.u, .2))
    if F.t > tw_("c10_n3b", "trend"): tag(c, 1450, 320, "#SIGMASLEEP  TRENDING", "c6ff4a", fade_in(F.t, tw_("c10_n3b", "trend")), size=34)


@S("c10_n4")
def c10_infinity(F):
    c = F.set("bedroom", (1250, 820, 1.5))
    F.ch(MAX, 1250, 1130, dict(face=0, expr="bored", look=(.8, -.8), la=HIPS, ra=HIPS))
    c = F.screen(); panel(c, 1220, 100, [("AURA", "∞", "c6ff4a"), ("− 50,000", "∞", "c6ff4a"), ("− SOCKS", "∞", "c6ff4a")], w=560)


# ============================================================ c11 the talent show
@S("c11_n1")
def c11_signup(F):
    c = F.set("hallway", (1150, 620, 1.6))
    c.new_path(); rrect(c, 900, 380, 460, 480, 8); fill(c, C("f4ead0")); font(c, 40); text(c, "TALENT SHOW", 960, 450, C("c82a2a"))
    font(c, 28)
    for k, s_ in enumerate(("1. Mia – juggling", "2. Theo – magic", "3. JAY – SINGING", "4. Sam – dance")):
        text(c, s_, 950, 530 + k * 70, C("c82a2a") if "JAY" in s_ else C("2a2a30"))
    if F.t > tw_("c11_n1", "cannot"):
        c = F.screen(); tag(c, 1500, 400, "SINGING SKILL: ✗", "ff5a5a", fade_in(F.t, tw_("c11_n1", "cannot")))


@S("c11_n1", "he")
def c11_practice(F):
    c = F.set("hallway", (1350, 820, 1.4))
    hd = F.ch(JAY, 1250, 1120, dict(face=1, expr="happy", mouth="open", la=(.4, .3), ra=(1.9, .4), tilt=.1 * math.sin(F.t * 3)))
    notes(c, 1300, 760, F.t, 5, (1, .55, .5), 120, seed=8)
    F.ch(extra(95), 1650, 1110, dict(face=-1, expr="tired", mouth="frown", la_to=(1625, 1110 - .82 * 340), ra_to=(1680, 1110 - .82 * 340)))


@S("c11_n1b")
def c11_full(F):
    c = F.set("gym", (1200, 650, 1.1))
    crowd_row(F, [250 + k * 210 for k in range(10)], 1090, seed=61, h=330, expr="happy", look=(0, -.5))
    c.save(); hd = draw_char(c, KAI, 1700, 775, 250, dict(face=0, expr="smug", mouth="line", la=POCKET, ra=POCKET, noshadow=1), F.t); c.restore()
    if F.t > tw_("c11_n1b", "kai"):
        c = F.screen(); x_, y_ = F.cam.z * (1700 - F.cam.cx) + W / 2, F.cam.z * (775 - .9 * 250 - F.cam.cy) + H / 2
        callout(c, (x_, y_), [(x_ + 160, y_ - 120, "NOT CARING")], fade_in(F.t, tw_("c11_n1b", "pretending")))


@S("c11_n2")
def c11_crack(F):
    c = F.set("stage", (1200, 760, 1.35))
    cr = F.t > tw_("c11_n2", "cracks")
    F.ch(JAY, 1200, 1060, dict(face=0, expr="shock" if cr else "happy", ra_to=(1215, 1060 - .78 * 350), la=(.3, .3)))
    notes(c, 1260, 700, F.t, 4, (1, .5, .5) if cr else (1, 1, 1), 140)
    if cr: c = F.screen(); tag(c, 1450, 260, "VOICE: CRACKED", "ff5a5a", fade_in(F.t, tw_("c11_n2", "cracks")))


@S("c11_n2", "somebody")
def c11_laugh(F):
    c = F.set("gym", (1200, 700, 1.25))
    crowd_row(F, [350 + k * 200 for k in range(9)], 1100, seed=62, h=340, expr="happy", cheer=.5, phones=.0 if F.t < tw_("c11_n2", "phones") else .8)
    if F.t > tw_("c11_n2", "phones"):
        F.ch(MAX, 1250, 1180, dict(face=0, expr="worried"), h=380)
        c = F.screen(); tag(c, W / 2, 200, "FILMING: YOU", "ffd24a", fade_in(F.t, tw_("c11_n2", "to", 2)))


@S("c11_n3")
def c11_freeze(F):
    c = F.set("stage", cu(1200, 1060, 2.2, 350), cu(1200, 1060, 2.4, 350))
    lk = F.t > tw_("c11_n3", "you")
    hd = F.ch(JAY, 1200, 1060, dict(face=0, expr="worried", look=(0, .3) if not lk else (.7, .5), la=(.2, .1), ra=(.2, .1)))
    sweat(c, hd["head"][0] + hd["R"] * .9, hd["head"][1] - hd["R"] * .3, F.t, 1.2)


@S("c11_n3", "he", 3)
def c11_leaving(F):
    c = F.set("stage", (1200, 760, 1.3))
    x, d = walk_x(F, 1200, 1500)
    F.ch(JAY, x, 1060, walk_pose(d * .7, 1, 350, expr="sad", la=POCKET, ra=POCKET))


@S("c11_n4")
def c11_standup(F):
    c = F.set("gym", (1250, 820, 1.4))
    crowd_row(F, [700, 900, 1600, 1800], 1100, seed=63, h=340, expr="shock", look=(0, 0), faces=(1, 1, -1, -1))
    up = ramp(F.u, .1, .6)
    F.ch(MAX, 1250, 1150, dict(face=0, sit=up < .5, expr="determined"), h=HT)


@S("c11_n4", "you", 2)
def c11_walkon(F):
    tw2 = tw_("c11_n4", "stand", 2) - (F.t - F.u)
    x, d = walk_x(F, 600, 1080, 0, tw2)
    c = F.set("stage", (1200, 760, 1.3))
    sing = F.t > tw_("c11_n4", "sing")
    F.ch(JAY, 1320, 1060, dict(face=0 if sing else -1, expr="shock" if F.u < tw2 + .5 else "happy", look=(-1, 0), mouth="open" if sing else None, la=(2.0, .5) if sing else (.12, .08)))
    F.ch(MAX, x, 1070, walk_pose(d, 1, HT, expr="determined") if F.u < tw2 else dict(face=0 if sing else 1, expr="happy", mouth="open" if sing else None, ra=(2.0, .5) if sing else (.12, .08)))
    if sing: notes(c, 1210, 680, F.t, 6, (1, .5, .5), 220, seed=11)


@S("c11_n5")
def c11_badsing(F):
    c = F.set("stage", (1200, 760, 1.45))
    F.ch(MAX, 1100, 1070, dict(face=0, expr="happy", mouth="open", la=(.3, .2), ra=(2.0, .5), tilt=.08 * math.sin(F.t * 4)))
    F.ch(JAY, 1320, 1060, dict(face=0, expr="happy", mouth="open", ra=(.3, .2), la=(2.0, .5), tilt=-.08 * math.sin(F.t * 4)))
    notes(c, 1210, 680, F.t, 7, (1, .5, .5), 250, seed=9)
    c = F.screen(); tag(c, 1500, 220, "SINGING: TERRIBLE", "ff5a5a", fade_in(F.t, tw_("c11_n5", "badly")))


@S("c11_n5", "your")
def c11_dog(F):
    c = F.set("school_gate", (1400, 900, 1.7))
    dog(c, 1400, 1150, 1.5, -1, look=1, t=F.t, tail=.2)
    notes(c, 1300, 820, F.t, 3, (1, 1, 1), 60, seed=10)
    c = F.screen(); bubble(c, 1100, 300, "AWOOOO", 44, (1, 1))


# ============================================================ c12 the aura breaks
@S("c12_n1")
def c12_drain(F):
    c = F.set("stage", (1210, 760, 1.5), (1210, 780, 1.65))
    F.ch(MAX, 1100, 1070, dict(face=0, expr="happy", mouth="open", ra=(2.0, .5), la=(.3, .2)))
    F.ch(JAY, 1320, 1060, dict(face=0, expr="happy", mouth="open", la=(2.0, .5), ra=(.3, .2)))
    a = AURA(F.t)
    if a >= 1: v = "∞"
    else: v = counter_val(F.t, tw_("c12_n1", "minus"), tw_("c12_n2", "zero"), 9_999_999, 0) if F.t > tw_("c12_n1", "minus") else "∞"
    c = F.screen(); panel(c, 1340, 40, [("YOUR AURA", v, "c6ff4a" if a > .5 else "ff5a5a")], w=520)


@S("c12_n2")
def c12_zero(F):
    c = F.set("stage", (1210, 760, 1.4))
    F.ch(MAX, 1100, 1070, dict(face=0, expr="happy", mouth="open", ra=(2.0, .5), la=(.3, .2)))
    F.ch(JAY, 1320, 1060, dict(face=0, expr="happy", mouth="open", la=(2.0, .5), ra=(.3, .2)))
    c = F.screen(); big_word(c, W / 2, 200, "ZERO", "ff5a5a", 1 - ramp(F.u, 1.0, 1.4), size=140, rot=0)
    for k, w_ in enumerate(("WIND", "VIOLIN", "SLOW MOTION")):
        t0 = tw_("c12_n2", w_.split()[0].lower()); tag(c, 420 + k * 540, 320, w_ + " ✗", "ff5a5a", fade_in(F.t, t0))


@S("c12_n3")
def c12_laugh_with(F):
    c = F.set("gym", (1250, 800, 1.2))
    crowd_row(F, [300 + k * 200 for k in range(10)], 1080, seed=71, h=340, expr="happy", cheer=1.)
    if F.t > tw_("c12_n3", "lily"):
        F.ch(LILY, 1550, 1140, dict(face=-1, floor=1, expr="happy", mouth="grin", la_to=(1500, 1000), ra_to=(1480, 1010)), h=400)
    c = F.screen(); tag(c, W / 2, 200, "LAUGHING WITH YOU ✓", "c6ff4a", fade_in(F.t, tw_("c12_n3", "with")))


@S("c12_jay4")
def c12_jay_asks(F):
    c = F.set("stage", (1210, 780, 1.6))
    F.ch(MAX, 1100, 1070, dict(face=1, expr="happy"), aura=0)
    F.ch(JAY, 1320, 1060, dict(face=-1, expr="raised", ra=(.4, .4), la=(1.2, .6)))


@S("c12_max2")
def c12_for_you(F):
    c = F.set("stage", (1210, 780, 1.6), (1210, 780, 1.7))
    fb = ramp(F.t, tw_("c12_max2", "man", end=True), tw_("c12_max2", "man", end=True) + .5)
    F.ch(MAX, 1100, 1070, dict(face=1, expr="happy", mouth="smile", ra_to=(1200 - 6 * fb, 1070 - .62 * HT) if fb > 0 else (.3, .2)))
    F.ch(JAY, 1320, 1060, dict(face=-1, expr="happy", ra_to=(1222 + 6 * fb, 1060 - .63 * 350) if fb > 0 else (.3, .2)))
    if fb >= 1: c = F.screen(); tag(c, W / 2, 220, "FRIENDSHIP: +∞", "c6ff4a", fade_in(F.t, tw_("c12_max2", "man", end=True) + .5))


# ============================================================ c13 after + CTA
@S("c13_n1")
def c13_morning(F):
    c = F.set("bedroom", (1000, 940, 1.6))
    lying_head_right(F, MAX, 930, 985, dict(expr="happy"))
    quilt(c, 470, 885, 955, 1060, "3a5aa8")
    off = F.t > tw_("c13_n1", "off")
    c.new_path(); rrect(c, 1110, 952, 100, 48, 12); fill(c, C("2a2a30")); font(c, 30)
    if not off: text(c, "7:00", 1124, 988, C("ff5a4a"))
    c = F.screen(); panel(c, 1340, 40, [("AURA", "0", "ff5a5a"), ("MOOD", "100%", "c6ff4a")], w=480, a=fade_in(F.t, tw_("c13_n1", "it", 3)))


@S("c13_n2")
def c13_gate(F):
    c = F.set("school_gate", (1300, 800, 1.3))
    F.ch(JAY, 1550, 1110, dict(face=-1, expr="happy", la=(2.6, .4)))
    x, d = walk_x(F, 700, 1050, 0, 1.8)
    F.ch(MAX, x, 1120, walk_pose(d, 1, HT, expr="happy") if F.u < 1.8 else dict(face=1, expr="happy"))
    if F.t > tw_("c13_n2", "lily"):
        lx, ld = walk_x(F, 2300, 1800, lt(F, "c13_n2", "lily"), lt(F, "c13_n2", "says"))
        F.ch(LILY, lx, 1100, walk_pose(ld, -1, 345, expr="happy") if F.t < tw_("c13_n2", "says") else dict(face=-1, expr="happy", ra=(2.5, .3)))
        c = F.screen(); tag(c, 1400, 240, "STILL STANDING ✓", "c6ff4a", fade_in(F.t, tw_("c13_n2", "standing")))


@S("c13_lily2")
def c13_lily(F):
    c = F.set("school_gate", (1400, 800, 1.5))
    F.ch(MAX, 1200, 1120, dict(face=1, expr="happy", mouth="grin"))
    F.ch(LILY, 1550, 1100, dict(face=-1, expr="happy", la=HIPS))
    F.ch(JAY, 1760, 1110, dict(face=-1, expr="happy", mouth="grin"))


@S("c13_n3")
def c13_kai(F):
    c = F.set("hallway", (1350, 820, 1.5))
    nod = pulse(F.t, tw_("c13_n3", "nods") + .2, .3)
    F.ch(KAI, 1550, 1110, dict(face=-1, expr="smug", mouth="line", la=POCKET, ra=POCKET, tilt=-.15 * nod))
    F.ch(MAX, 1150, 1130, dict(face=1, expr="happy", tilt=-.12 * nod))
    c = F.screen(); tag(c, 1450, 240, "SUNGLASSES INDOORS ✓", "c6ff4a", fade_in(F.t, tw_("c13_n3", "sunglasses")))


@S("c13_n4")
def c13_violin(F):
    c = F.set("hallway", (1300, 820, 1.4))
    turn = F.t > tw_("c13_n4", "turn")
    F.ch(MAX, 1050, 1130, dict(face=1 if turn else -1, expr="shock" if turn else "raised"))
    notes(c, 1500, 820, F.t, 4, (1, 1, 1), 160)


@S("c13_n4", "your")
def c13_sis(F):
    c = F.set("hallway", (1400, 900, 1.8), (1400, 900, 1.95))
    F.ch(SIS, 1400, 1130, dict(face=1, kneel=1, expr="smug", ra_to=(1460, 1118), la_to=(1440, 1122)), aura=1.)
    notes(c, 1400, 800, F.t, 5, (1, 1, 1), 160)
    c = F.screen(); tag(c, 1450, 220, "SISTER AURA: ∞", "c6ff4a", fade_in(F.u, .8))


@S("c13_n5")
def c13_cta(F):
    c = F.set("school_gate", (1300, 820, 1.25))
    for ch, x, p in ((JAY, 1000, dict(face=1, expr="happy", la=(2.6, .3))), (MAX, 1250, dict(face=0, expr="happy", mouth="smile")), (LILY, 1500, dict(face=-1, expr="happy", la=HIPS)),
                     (SIS, 1700, dict(face=-1, expr="smug"))):
        F.ch(ch, x, 1120, p, aura=1. if ch is SIS else 0)
    c = F.screen(); a = fade_in(F.u, .3)
    big_word(c, W / 2, 170, "UNLIMITED AURA FOR ONE DAY?", "c6ff4a", a, size=78, rot=0)
    if F.t > tw_("c13_n5", "subscribe"):
        b = fade_in(F.t, tw_("c13_n5", "subscribe")); c.new_path(); rrect(c, W / 2 - 220, 280, 440, 90, 45); fill(c, (.85, .12, .12, b)); font(c, 44); text(c, "SUBSCRIBE", W / 2 - 140, 342, (1, 1, 1, b))
