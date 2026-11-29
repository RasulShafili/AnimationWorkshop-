"""v3 chapters c08–c11: the cost, mom, the talent show, the ending (sister is born)."""
from shlib import *
from sets import hospital_bed


# ============================================================ c08 the cost
@S("c08_n1")
def c08_fake(F):
    c = F.set("hallway", (1300, 820, 1.35), (1300, 820, 1.45))
    F.ch(extra(80), 1550, 1100, dict(face=-1, expr="shock", talk=1, la=(1.4, .4), ra=(2.5, .3)))
    F.ch(extra(81), 1780, 1100, dict(face=-1, expr="happy", talk=1, la=WAVE))
    F.ch(MAX, 1150, 1130, dict(face=1, expr="bored"))
    c = F.screen(); tag(c, 600, 240, "REAL TALK: 0", "ff5a5a", fade_in(F.t, tw_("c08_n1", "nobody")))


@S("c08_n2")
def c08_jokes(F):
    c = F.set("cafeteria", (1200, 820, 1.2))
    lg = F.t > tw_("c08_n2", "everyone"); harder = F.t > tw_("c08_n2", "everyone", 2)
    crowd_row(F, [520, 760, 1640, 1880], 1110, seed=21, faces=(1, 1, -1, -1), expr="happy" if lg else "neutral", cheer=.6 * lg + .6 * harder)
    F.ch(MAX, 1200, 1130, dict(face=0, expr="neutral", talk=F.t < tw_("c08_n2", "everyone")))
    c = F.screen(); tag(c, 560, 260, "JOKE: BAD", "ff5a5a", fade_in(F.t, tw_("c08_n2", "bad"))); tag(c, 1360, 260, "JOKE: NONE", "ff5a5a", fade_in(F.t, tw_("c08_n2", "no")))


@S("c08_n2", "you", 3)
def c08_test(F):
    c = F.dark((.06, .06, .09)); c.restore(); c.save()
    c.save(); c.translate(W / 2, H / 2 - 60); c.rotate(-.04); c.new_path(); rrect(c, -330, -400, 660, 760, 8); fill(c, C("f8f6f0"))
    for k in range(9): line(c, [(-280, -260 + k * 64), (230 - (k % 3) * 70, -260 + k * 64)], C("b8b8c0"), 4)
    font(c, 40); text(c, "MATH TEST", -280, -320, C("2a2a30"))
    sw = ramp(F.t, tw_("c08_n2", "gives"), tw_("c08_n2", "gives") + .3)
    if sw < 1: font(c, 120); text(c, "12/100", -40, -240, (.85, .2, .2, 1 - sw))
    if sw > 0: big_word(c, 150, -280, "A+", "d83a3a", sw, size=200, rot=.1)
    c.restore()
    if F.t > tw_("c08_n2", "sorry"): tag(c, W / 2, 980, "SORRY FOR THE TEST", "c6ff4a", fade_in(F.t, tw_("c08_n2", "sorry"))); F.nocap = True


@S("c08_n2b")
def c08_party(F):
    c = F.set("living_room", (1200, 780, 1.05))
    crowd_row(F, [250 + k * 150 for k in range(13)], 1080, seed=44, h=330, expr="happy", cheer=.5, phones=.4)
    F.ch(MAX, 1200, 1160, dict(face=0, expr="bored", ra=(1.2, .9), hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 26, hp[1] - 40, 52, 44, 6), fill(c_, C("f4e0e8")), c_.new_path(), c_.arc(hp[0], hp[1] - 46, 5, 0, 7), fill(c_, C("ffd24a")))}), h=380)
    c = F.screen(); panel(c, 1340, 40, [("GUESTS", "300", "ffd24a"), ("FRIENDS", "4", "ff5a5a")], w=480, a=fade_in(F.u, .3))


@S("c08_n3")
def c08_jay_leaves(F):
    c = F.set("cafeteria", (1200, 860, 1.25))
    for k, x in enumerate((880, 1040, 1360, 1520)):                  # everyone sits BEHIND a front-view table (no floating legs)
        F.ch(extra(90 + k), x, 1100, dict(face=0, sit=1, expr="happy", look=(clamp((1200 - x) / 200, -1, 1), 0)))
    F.ch(MAX, 1200, 1100, dict(face=0, sit=1, expr="worried", look=(1, 0)))
    ty = front_table(F, 760, 1640, 1100)
    for x in (880, 1040, 1200, 1360, 1520): on_table(c, x, 1100, "tray")
    x, d = walk_x(F, 1700, 2250, .3)
    F.ch(JAY, x, 1150, walk_pose(d, 1, 350, expr="sad", la_to=None) if F.u > .3 else dict(face=1, expr="sad"))
    c = F.screen(); tag(c, 1500, 240, "JAY'S SEAT: TAKEN", "ff5a5a", fade_in(F.t, tw_("c08_n3", "fans")))


@S("c08_jay2")
def c08_extra(F):
    c = F.set("hallway", cu(1350, 1115, 2.1, 350), cu(1350, 1115, 2.25, 350))
    F.ch(JAY, 1350, 1115, dict(face=-1, expr="sad", look=(-.6, .5), la=POCKET, ra=POCKET))
    c = F.screen(); tag(c, 600, 300, "ROLE: EXTRA", "ffd24a", fade_in(F.t, tw_("c08_jay2", "extra")))


@S("c08_n4")
def c08_call(F):
    c = F.set("bedroom_night", (700, 860, 1.55))
    F.ch(MAX, 640, 1085, dict(face=1, sit=1, expr="sad", look=(.3, .3), ra_to=(688, 1085 + .17 * HT - .8 * HT), la=(.4, .5),
                              hold={"ra": lambda c_, hp, a_: phone_hand(c_, (hp[0] + 6, hp[1] + 26), 1.4, "6a9aff")}))
    c = F.screen(); vm = F.t > tw_("c08_n4", "voicemail") - .2
    c.new_path(); rrect(c, 1300, 140, 520, 150, 22); fill(c, (.05, .06, .12, .85)); font(c, 36); text(c, "Calling JAY..." if not vm else "VOICEMAIL", 1340, 205, (1, 1, 1) if not vm else C("ff5a5a"))
    if F.t > tw_("c08_n4", "feels"): panel(c, 80, 60, [("AURA", "∞", "c6ff4a"), ("FEELS LIKE", "0", "ff5a5a")], w=430, a=fade_in(F.t, tw_("c08_n4", "feels")))


# ============================================================ c09 mom
def _tea(F, max_p=None, mom_p=None, mom_x=1480, mom_walk=None):
    sit_side(F, MAX, 1000, 1150, 1, p=max_p or dict(expr="sad"), hands_on=1080)
    if mom_walk is None: sit_side(F, MOM, mom_x, 1150, -1, p=mom_p or dict(expr="worried"), hands_on=1400)
    else: F.ch(MOM, mom_walk[0], 1150, mom_walk[1])
    table_between(F, 1080, 1400, 1150)
    if mom_walk is None or F.t > tw_("c09_n1", "tea"):
        on_table(F.c, 1140, 1150, "cup", t=F.t); on_table(F.c, 1340, 1150, "cup", t=F.t)


@S("c09_n1")
def c09_kitchen(F):
    c = F.set("kitchen_night", (1220, 880, 1.4))
    x, d = walk_x(F, 1900, 1480, 0, 1.6)
    _tea(F, mom_walk=(x, walk_pose(d, -1, 385, expr="worried")) if F.u < 1.6 else None)
    glow(c, 1240, 700, 500, "ffcf80", .18)


@S("c09_mom2")
def c09_happy(F):
    c = F.set("kitchen_night", (1440, 940, 2.0), (1440, 940, 2.2))
    _tea(F, mom_p=dict(expr="worried"))
    c = F.screen()
    for k, (y, t_) in enumerate(((420, "TAXES? ✓"), (520, "FAME? ✓"), (620, "HAPPY?"))):
        tag(c, 520, y, t_, "c6ff4a" if k < 2 else "ffd24a", fade_in(F.t, tw_("c09_mom2", "happy") - .6 + k * .2))


@S("c09_mom3")
def c09_baby(F):
    c = F.set("hospital", (1150, 780, 1.9))
    from sh_a import held_baby
    held_baby(F, MOM, 1050, 1120, 385, 1, dict(expr="neutral", look=(-.6, -.6)), s=120, hp=dict(expr="worried"))
    c = F.screen(); c.set_source_rgba(.55, .42, .25, .25); c.paint(); tag(c, 1450, 220, "14 YEARS AGO", "ffd24a", 1)


@S("c09_n2")
def c09_silent(F):
    c = F.set("kitchen_night", (1060, 940, 2.2), (1060, 940, 2.5))
    _tea(F, max_p=dict(expr="sad", mouth="o" if F.t < tw_("c09_n2", "nothing") else None))
    c = F.screen(); tag(c, 1450, 220, "FANS: 50,000,000", "ffd24a", fade_in(F.t, tw_("c09_n2", "fifty"))); tag(c, 1450, 300, "ANSWER: ...", "ff5a5a", fade_in(F.t, tw_("c09_n2", "answer")))


# ============================================================ c10 the talent show
@S("c10_n1")
def c10_signup(F):
    c = F.set("hallway", (1150, 620, 1.6))
    c.new_path(); rrect(c, 900, 380, 460, 480, 8); fill(c, C("f4ead0")); font(c, 40); text(c, "TALENT SHOW", 960, 450, C("c82a2a"))
    font(c, 28)
    for k, s_ in enumerate(("1. Mia – juggling", "2. Theo – magic", "3. JAY – SINGING", "4. Sam – dance")): text(c, s_, 950, 530 + k * 70, C("c82a2a") if "JAY" in s_ else C("2a2a30"))
    if F.t > tw_("c10_n1", "cannot"): c = F.screen(); tag(c, 1500, 400, "SINGING SKILL: ✗", "ff5a5a", fade_in(F.t, tw_("c10_n1", "cannot")))


@S("c10_n2")
def c10_crack(F):
    c = F.set("stage", (1200, 760, 1.35))
    cr = F.t > tw_("c10_n2", "cracks")
    F.ch(JAY, 1200, 1060, dict(face=0, expr="shock" if cr else "happy", ra_to=(1215, 1060 - .78 * 350), la=(.3, .3)))
    notes(c, 1260, 700, F.t, 4, (1, .5, .5) if cr else (1, 1, 1), 140)
    if cr: c = F.screen(); tag(c, 1450, 260, "VOICE: CRACKED", "ff5a5a", fade_in(F.t, tw_("c10_n2", "cracks")))


@S("c10_n2", "somebody")
def c10_laugh(F):
    c = F.set("gym", (1200, 700, 1.25))
    ph = F.t > tw_("c10_n2", "phones")
    crowd_row(F, [350 + k * 200 for k in range(9)], 1100, seed=62, h=340, expr="happy", cheer=.5, phones=.8 if ph else 0)
    if ph:
        F.ch(MAX, 1250, 1180, dict(face=0, expr="worried"), h=380)
        c = F.screen(); tag(c, W / 2, 200, "FILMING: YOU", "ffd24a", fade_in(F.t, tw_("c10_n2", "to", 2)))


@S("c10_n3")
def c10_freeze(F):
    c = F.set("stage", cu(1200, 1060, 2.2, 350), cu(1200, 1060, 2.4, 350))
    lk = F.t > tw_("c10_n3", "you")
    hd = F.ch(JAY, 1200, 1060, dict(face=0, expr="worried", look=(0, .3) if not lk else (.7, .5), la=(.2, .1), ra=(.2, .1)))
    sweat(c, hd["head"][0] + hd["R"] * .9, hd["head"][1] - hd["R"] * .3, F.t, 1.2)


@S("c10_n3", "he's")
def c10_leaving(F):
    c = F.set("stage", (1200, 760, 1.3))
    x, d = walk_x(F, 1200, 1500)
    F.ch(JAY, x, 1060, walk_pose(d * .7, 1, 350, expr="sad", la=POCKET, ra=POCKET))


@S("c10_n4")
def c10_standup(F):
    c = F.set("gym", (1250, 820, 1.4))
    crowd_row(F, [700, 900, 1600, 1800], 1100, seed=63, h=340, expr="shock", look=(0, 0), faces=(1, 1, -1, -1))
    up = ramp(F.u, .1, .6)
    F.ch(MAX, 1250, 1150, dict(face=0, sit=up < .5, expr="determined"))


@S("c10_n4", "you", 2)
def c10_sing(F):
    tw2 = tw_("c10_n4", "stand") - (F.t - F.u)
    x, d = walk_x(F, 600, 1080, 0, tw2)
    c = F.set("stage", (1200, 760, 1.3))
    sing = F.t > tw_("c10_n4", "sing")
    F.ch(JAY, 1320, 1060, dict(face=0 if sing else -1, expr="shock" if F.u < tw2 + .5 else "happy", look=(-1, 0), mouth="open" if sing else None, la=(2.0, .5) if sing else (.12, .08)))
    F.ch(MAX, x, 1070, walk_pose(d, 1, HT, expr="determined") if F.u < tw2 else dict(face=0 if sing else 1, expr="happy", mouth="open" if sing else None, ra=(2.0, .5) if sing else (.12, .08)))
    if sing: notes(c, 1210, 680, F.t, 6, (1, .5, .5), 220, seed=11)
    if F.t > tw_("c10_n4", "dog"):
        c = F.screen(); c.save(); c.translate(1500, 560); c.scale(.55, .55); c.new_path(); rrect(c, -300, -260, 600, 460, 20); fill(c, C("cfd8e0"))
        dog(c, 60, 160, 1.4, -1, look=1, t=F.t, tail=.2); c.restore(); bubble(c, 1470, 380, "AWOOOO", 36, (1, 1))


@S("c10_n5")
def c10_drain(F):
    c = F.set("stage", (1210, 760, 1.5), (1210, 780, 1.65))
    F.ch(MAX, 1100, 1070, dict(face=0, expr="happy", mouth="open", ra=(2.0, .5), la=(.3, .2)))
    F.ch(JAY, 1320, 1060, dict(face=0, expr="happy", mouth="open", la=(2.0, .5), ra=(.3, .2)))
    a = AURA(F.t)
    v = "∞" if a >= 1 else counter_val(F.t, tw_("c10_n5", "down"), tw_("c10_n5", "zero"), 9_999_999, 0)
    c = F.screen(); panel(c, 1340, 40, [("YOUR AURA", v, "c6ff4a" if a > .5 else "ff5a5a")], w=520)
    for k, w_ in enumerate(("WIND", "SLOW MOTION")):
        if F.t > tw_("c10_n5", w_.split()[0].lower()): tag(c, 560 + k * 560, 330, w_ + " ✗", "ff5a5a", 1)


@S("c10_n6")
def c10_with(F):
    c = F.set("gym", (1250, 800, 1.2))
    crowd_row(F, [300 + k * 200 for k in range(10)], 1080, seed=71, h=340, expr="happy", cheer=1.)
    c = F.screen(); tag(c, W / 2, 200, "LAUGHING WITH YOU ✓", "c6ff4a", fade_in(F.t, tw_("c10_n6", "with")))


@S("c10_jay3")
def c10_jay_asks(F):
    c = F.set("stage", (1210, 780, 1.6))
    F.ch(MAX, 1100, 1070, dict(face=1, expr="happy"), aura=0)
    F.ch(JAY, 1320, 1060, dict(face=-1, expr="raised", ra=(.4, .4), la=(1.2, .6)))


@S("c10_max1")
def c10_for_you(F):
    c = F.set("stage", (1210, 780, 1.6), (1210, 780, 1.7))
    fb = ramp(F.t, tw_("c10_max1", "man", end=True), tw_("c10_max1", "man", end=True) + .5)
    F.ch(MAX, 1100, 1070, dict(face=1, expr="happy", mouth="smile", ra_to=(1200 - 6 * fb, 1070 - .62 * HT) if fb > 0 else (.3, .2)))
    F.ch(JAY, 1320, 1060, dict(face=-1, expr="happy", ra_to=(1222 + 6 * fb, 1060 - .63 * 350) if fb > 0 else (.3, .2)))
    if fb >= 1: c = F.screen(); tag(c, W / 2, 220, "FRIENDSHIP: +∞", "c6ff4a", fade_in(F.t, tw_("c10_max1", "man", end=True) + .5))


# ============================================================ c11 ending
@S("c11_n1")
def c11_walk(F):
    x, d = walk_x(F, 600, 1500); c = F.set("street", (x + 100, 820, 1.2))
    F.ch(MAX, x, 1070, walk_pose(d, 1, HT, expr="happy"), aura=0)
    c = F.screen(); panel(c, 1340, 40, [("AURA", "0", "ff5a5a"), ("MOOD", "100%", "c6ff4a")], w=480, a=fade_in(F.t, tw_("c11_n1", "best")))


@S("c11_n2")
def c11_gate(F):
    c = F.set("school_gate", (1350, 820, 1.4))
    x, d = walk_x(F, 900, 1180, 0, 1.4)
    F.ch(MAX, x, 1120, walk_pose(d, 1, HT, expr="happy") if F.u < 1.4 else dict(face=1, expr="happy", ra_to=(1300, 1120 - .62 * HT) if F.t > tw_("c11_n2", "pickle") else None), aura=0)
    F.ch(JAY, 1480, 1110, dict(face=-1, expr="happy", ra_to=(1360, 1110 - .62 * 350) if F.t > tw_("c11_n2", "pickle") else None,
                                hold={"ra": lambda c_, hp, a_: (c_.new_path(), ell(c_, hp[0] - 10, hp[1], 22, 9, -.4), fill(c_, C("6a9a3a")))} if F.t > tw_("c11_n2", "pickle") else None))


@S("c11_jay4")
def c11_welcome(F):
    c = F.set("school_gate", cu(1450, 1110, 2.1, 350))
    F.ch(JAY, 1450, 1110, dict(face=-1, expr="happy", mouth="smile"))


@S("c11_n3")
def c11_sister(F):
    c = F.set("hospital", (1150, 780, 2.0), (1150, 780, 2.15))
    from sh_a import held_baby
    drop = F.t > tw_("c11_n3", "drops")
    bx, by = held_baby(F, DOCTOR, 1050, 1120, 390, 1, dict(expr="smug" if F.t > tw_("c11_n3", "looks") else "tired"), s=125, bl="f0a8c8", hp=dict(expr="shock" if drop else "neutral"))
    glow(c, bx, by, 260, "9a7aff", .3 * fade_in(F.t, tw_("c11_n3", "eyes")))
    if drop:
        q = ramp(F.t, tw_("c11_n3", "drops"), tw_("c11_n3", "drops") + .6)
        c.save(); c.translate(lerp(1180, 1210, q), lerp(900, 1110, q)); c.rotate(q * 1.4); c.new_path(); rrect(c, -40, -55, 80, 110, 6); fill(c, C("c8a070")); c.rectangle(-30, -40, 60, 80); fill(c, C("f4f4f4")); c.restore()
        c = F.screen(); tag(c, 1450, 220, "SISTER AURA: ∞", "c6ff4a", fade_in(F.t, tw_("c11_n3", "drops") + .5))


@S("c11_n4")
def c11_cta(F):
    c = F.set("school_gate", (1300, 820, 1.25))
    from sh_a import held_baby
    for ch, x, p in ((JAY, 1050, dict(face=1, expr="happy", la=WAVE)), (MAX, 1300, dict(face=0, expr="happy", mouth="smile"))):
        F.ch(ch, x, 1120, p, aura=0)
    bx, by = held_baby(F, MOM, 1620, 1120, 385, -1, dict(expr="smug"), s=100, bl="f0a8c8", hp=dict(expr="happy")); glow(c, bx, by, 200, "9a7aff", .3)
    c = F.screen(); a = fade_in(F.u, .3)
    big_word(c, W / 2, 170, "BORN WITH UNLIMITED AURA?", "c6ff4a", a, size=80, rot=0)
    if F.t > tw_("c11_n4", "subscribe"):
        b = fade_in(F.t, tw_("c11_n4", "subscribe")); c.new_path(); rrect(c, W / 2 - 220, 280, 440, 90, 45); fill(c, (.85, .12, .12, b)); font(c, 44); text(c, "SUBSCRIBE", W / 2 - 140, 342, (1, 1, 1, b))
