"""iq_alien c10–c13: the ten minutes, the message, peace, CTA."""
from shlib import *
from cast import *
from sets import mothership
from sh_a import play_violin, sky_ship
from sh_b import generals, big_screen


# ============================================================ c10 the ten minutes
@S("c10_n1")
def c10_alarm(F):
    c = F.set("bunker", (1200, 640, 1.2))
    def scr(c_, w, h):
        c_.rectangle(0, 0, w, h); fill(c_, C("2a0c14")); alien(c_, w / 2 - 300, h + 300, 700, F.t, dict(face=1, expr="angry", crown=1), skin="7a4ab0")
        font(c_, 140); text(c_, "10:00", w / 2 + 40, h / 2 + 50, C("ff5a5a"))
    big_screen(F, scr)
    c = F.screen(); c.set_source_rgba(1, 0, 0, .15 * (int(F.t * 3) % 2)); c.paint()


@S("c10_n2")
def c10_missiles(F):
    c = F.set("bunker", (1200, 820, 1.2))
    generals(F, (500, 800, 1600, 1900), expr="angry")
    F.ch(ELI, 1200, 1130, dict(face=0, expr="worried"))
    c = F.screen(); panel(c, 60, 40, [("MISSILES", "ARMED", "ff5a5a")], w=440)
    if F.t > tw_("c10_n2", "nobody"): tag(c, W / 2, 230, "WINNERS: 0", "ff5a5a", fade_in(F.t, tw_("c10_n2", "nobody")), size=40)


@S("c10_n3")
def c10_grab(F):
    c = F.set("bunker", (1300, 820, 1.3))
    x, d = walk_x(F, 1000, 1700, .5)
    run = F.u > .5; bob = -abs(math.sin(d / (1.15 * HT) * 2 * math.pi)) * .055 * HT if run else 0
    hx, hy = x + 95, 1130 - .5 * HT + bob                               # machine held at chest height in front of him
    F.ch(ELI, x, 1130, walk_pose(d, 1, HT, run=True, expr="determined", la_to=(hx - 40, hy - 10), ra_to=(hx + 30, hy - 5)) if run else dict(face=1, expr="determined", la_to=(hx - 40, hy - 10), ra_to=(hx + 30, hy - 5)))
    machine(c, hx, hy + 45, .55, F.t, on=.2)
    c = F.screen(); tag(c, W / 2, 220, "NEEDS: PERFECT MUSIC", "ffd24a", fade_in(F.t, tw_("c10_n3", "music")))


@S("c10_gen3")
def c10_general(F):
    c = F.set("bunker", cu(1200, 1120, 2.0, 400))
    F.ch(GENERAL, 1200, 1120, dict(face=0, expr="angry", ra_to=(1240, 1120 - .82 * 400), la=HIPS, hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 12, hp[1] - 50, 24, 60, 6), fill(c_, C("2a2a30")))}))
    c = F.screen(); panel(c, 1340, 40, [("TIME LEFT", "10:00", "ff5a5a")], w=500)


@S("c10_n4")
def c10_roof(F):
    c = F.set("roof", (1250, 820, 1.35))
    machine(c, 1000, 950, 1.1, F.t, on=.3)
    F.ch(NORA, 1450, 960, dict(face=-1, expr="worried", tilt=.04 * math.sin(F.t * 30), la_to=(1410, 760), hold={"la": lambda c_, hp, a_: violin(c_, hp, ang=1.2)}))
    hand = ramp(F.t, tw_("c10_n4", "hand"), tw_("c10_n4", "hand") + .5)
    F.ch(ELI, 1200, 960, dict(face=1, expr="determined", ra_to=(1260 + 60 * hand, 830)))
    if hand > 0: c.new_path(); rrect(c, 1240 + 60 * hand, 800, 60, 70, 4); fill(c, (1, 1, 1))


@S("c10_eli1")
def c10_eli(F):
    c = F.set("roof", cu(1200, 960, 2.2), cu(1200, 960, 2.35))
    F.ch(ELI, 1200, 960, dict(face=1, expr="determined"))


# ============================================================ c11 the message
@S("c11_n1")
def c11_play(F):
    c = F.set("roof", (1300, 600, 1.0))
    on = ramp(F.u, .3, 1.5)
    machine(c, 1000, 950, 1.1, F.t, on=on)
    beam_up(c, 1033, 730, 1500, 230, 20, 160, on)
    play_violin(F, NORA, 1450, 960, -1, expr="determined", t=F.t)
    F.ch(ELI, 1200, 960, dict(face=1, expr="neutral", look=(0, -1)))
    notes(c, 1250, 600, F.t, 8, (.6, 1, .9), 300, seed=6)


@S("c11_n2")
def c11_song(F):
    c = F.dark((.03, .03, .08)); c.restore(); c.save()
    alien(c, 600, 1000, 600, F.t, dict(face=1, la=(.9, -1.0), ra=(.9, -1.0)), skin="9a7ae0")
    alien(c, 690, 780, 230, F.t, dict(face=-1), skin="b89af0")
    notes(c, 1100, 700, F.t, 10, (.9, .8, 1), 500)
    if F.t > tw_("c11_n2", "notes"):
        tag(c, 1400, 420, "NEW NOTES:", "ffd24a", 1, size=34); tag(c, 1400, 500, "\"ENOUGH WATER FOR EVERYONE\"", "8af0e8", fade_in(F.t, tw_("c11_n2", "water")), size=34)


@S("c11_n3")
def c11_wait(F):
    c = F.set("roof", (1300, 600, 1.0))
    machine(c, 1000, 950, 1.1, F.t, on=1.)
    beam_up(c, 1033, 730, 1500, 230, 20, 160, .6)
    F.ch(NORA, 1450, 960, dict(face=-1, expr="worried", look=(0, -1)))
    F.ch(ELI, 1200, 960, dict(face=1, expr="worried", look=(0, -1)))
    left = "1:00" if F.t < tw_("c11_n3", "ten") else "0:00"
    c = F.screen(); panel(c, 1340, 40, [("TIME LEFT", left, "ff5a5a")], w=500)
    if F.t > tw_("c11_n3", "soldier"):
        tag(c, 520, 220, "FINGERS ON TRIGGERS: 4,000,000", "ff5a5a", fade_in(F.t, tw_("c11_n3", "soldier")), size=32)


@S("c11_vrax1")
def c11_vrax(F):
    c = F.dark((.08, .02, .06)); c.restore(); c.save()
    glow(c, W / 2, H / 2, 700, "8a6aff", .3)
    alien(c, W / 2, H + 380, 900, F.t, dict(face=0, expr="neutral", crown=1, mouth="open" if int(F.t * 8) % 2 else None), skin="7a4ab0")


@S("c11_n4")
def c11_land(F):
    c = F.set("city_ship", (1200, 560, 1.0))
    q = ramp(F.u, .5, F.D)
    c.save(); c.translate(0, 600 * q)
    from sets import mothership as ms
    ms(c, 1200, 230, 2600, lights=max(0, 1 - q * 1.5)); c.restore()
    c = F.screen(); tag(c, W / 2, 900, "TARGET: OCEAN", "8af0e8", fade_in(F.t, tw_("c11_n4", "land")), size=40)


# ============================================================ c12 peace
@S("c12_n1")
def c12_school(F):
    c = F.set("classroom", (1200, 800, 1.1))
    for k, x in enumerate((560, 860, 1480, 1740)):
        alien(c, x, 1150, 300, F.t + k, dict(face=1 if x < 1200 else -1, expr="neutral"), skin=["9a7ae0", "7ab0e0", "b07ae0", "7ae0b0"][k])
    F.ch(ELI, 1200, 1150, dict(face=0, expr="happy"))
    if F.t > tw_("c12_n1", "general"):
        F.ch(GENERAL, 1960, 1130, dict(face=-1, expr="happy", ra=(1.3, .2), hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 50, hp[1] - 30, 80, 40, 6), fill(c_, C("2a2a30")))}))
    c = F.screen(); tag(c, 500, 220, "FOOTBALL: ✗   MUSIC: ✓", "ffd24a", fade_in(F.t, tw_("c12_n1", "football")))


@S("c12_n2")
def c12_test(F):
    c = F.set("hallway", (1300, 820, 1.35))
    F.ch(NORA, 1500, 1110, dict(face=-1, expr="smug", ra=(1.2, .6), hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 45, hp[1] - 60, 90, 110, 4), fill(c_, (1, 1, 1)), text(c_, "7:00", hp[0] - 30, hp[1] - 10, C("d83a3a")))}))
    F.ch(ELI, 1150, 1130, dict(face=1, expr="neutral", look=(0, .8), la_to=(1200, 960), ra_to=(1220, 950)))
    c = F.screen(); panel(c, 1240, 40, [("NORA'S TEST TIME", "7:00", "c6ff4a"), ("YOUR TEST TIME", "8:00", "ffd24a")], w=560)


@S("c12_nora5")
def c12_nora(F):
    c = F.set("hallway", cu(1500, 1110, 2.1, 345))
    F.ch(NORA, 1500, 1110, dict(face=-1, expr="raised", la=HIPS))


@S("c12_n3")
def c12_help(F):
    c = F.set("hallway", (1300, 860, 1.5))
    sit = F.t > tw_("c12_n3", "sits")
    F.ch(ELI, 1200, 1140, dict(face=1, floor=1, expr="determined", look=(.4, .8), la_to=(1300, 1100), ra_to=(1320, 1090)))
    c.new_path(); rrect(c, 1280, 1095, 120, 40, 4); fill(c, (1, 1, 1))
    for k in range(3): line(c, [(1295 + k * 30, 1110), (1310 + k * 30, 1125)], C("3a6ad8"), 3)
    if sit: F.ch(NORA, 1450, 1140, dict(face=-1, floor=1, expr="happy", ra_to=(1380, 1100)))
    else: F.ch(NORA, 1550, 1110, dict(face=-1, expr="sad", look=(-1, .6)))
    c = F.screen()
    if F.t > tw_("c12_n3", "hear"): tag(c, 500, 240, "ELI IS BUSY INVENTING", "ffd24a", fade_in(F.t, tw_("c12_n3", "hear")))


# ============================================================ c13 CTA
@S("c13_n1")
def c13_cta(F):
    c = F.set("ocean", (1200, 760, 1.0))
    F.ch(ELI, 1050, 1160, dict(face=0, expr="happy")); F.ch(NORA, 1300, 1160, dict(face=-1, expr="happy", la=HIPS))
    alien(c, 1600, 1160, 320, F.t, dict(face=-1), skin="9a7ae0")
    c = F.screen(); a = fade_in(F.u, .3)
    big_word(c, W / 2, 170, "WHAT WOULD YOU INVENT FIRST?", "c6ff4a", a, size=74, rot=0)
    if F.t > tw_("c13_n1", "subscribe"):
        b = fade_in(F.t, tw_("c13_n1", "subscribe")); c.new_path(); rrect(c, W / 2 - 220, 280, 440, 90, 45); fill(c, (.85, .12, .12, b)); font(c, 44); text(c, "SUBSCRIBE", W / 2 - 140, 342, (1, 1, 1, b))
