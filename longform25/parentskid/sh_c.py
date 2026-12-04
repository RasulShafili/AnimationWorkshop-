"""parentskid c09–c13: war tunnel + the crack, nobody believes, the flood night, the hug + the tape, back in 2026."""
from tpl import *
from fcast import *
from sh_a import ride, YF
from sh_b import fanclub
from fcast import _blob

def lake(F_):
    """valley_lake foreground: sharp flooded valley — moving water, roofs + debris floating, then the hill redrawn on top"""
    c = F_.c; t = F_.t
    water_surface(c, 0, 2400, 735, 1010, t, "8ab4bc", "4a7a88", reflect=[(300 + k * 400, 260, 120, "f0c8a0") for k in range(6)], seed=8, speed=.5)
    for k, x in enumerate((300, 650, 1050, 1450, 1850, 2150)):
        yb = 840 + (k % 2) * 30 + 3 * math.sin(t * 1.5 + k)
        c.new_path(); c.move_to(x - 90, yb); c.line_to(x, yb - 70); c.line_to(x + 90, yb); fill(c, C(["8a4a3a", "4a5a6a", "6a4a3a"][k % 3]))
        line(c, [(x - 90, yb), (x + 90, yb)], (1, 1, 1, .5), 3)
    r = random.Random(4)
    for k in range(10 if F_.cam.z < 1.5 else 0):
        x = (r.uniform(0, 2400) + t * 18) % 2400; y = r.uniform(780, 960) + 3 * math.sin(t * 2 + k)
        c.save(); c.translate(x, y); c.rotate(r.uniform(-.4, .4)); kind = k % 3
        if kind == 0: c.new_path(); rrect(c, -40, -6, 80, 12, 3); fill(c, C("8a6440"))
        elif kind == 1: c.new_path(); rrect(c, -14, -18, 28, 30, 6); fill(c, C("c8502a"))
        else: c.new_path(); c.arc(0, 0, 12, math.pi, 0); fill(c, C("e8e4dc"))
        c.restore()
    c.new_path(); c.move_to(0, 1000); c.curve_to(800, 960, 1600, 1020, 2400, 990); c.line_to(2400, 1350); c.line_to(0, 1350); fill(c, C("6a9a52"))
    for k in range(60): gx = (k * 41) % 2400; gy = 1000 + (k * 37) % 300; line(c, [(gx, gy), (gx + 4, gy - 16)], C("5a8a44"), 4)



def blush(c, head, R, a=1.):
    """red ears / cheeks (Danny turning red)"""
    if a <= 0: return
    hx, hy = head
    for sd in (-1, 1): c.new_path(); ell(c, hx + sd * R * .95, hy + R * .1, R * .16, R * .26); fill(c, (1, .25, .25, .9 * a))
    glow(c, hx, hy, R * 1.6, "ff3a3a", .25 * a)


def torch(F_, ch, x, yf, f=1, a=0., on=1., p=None, h=None):
    """character holding a flashlight pointing along angle a (0 = straight ahead)"""
    q = dict(face=f, ra=(1.5, .1)); q.update(p or {})
    q["hold"] = {"ra": lambda c_, hp, ang: flashlight(c_, hp, a if f > 0 else math.pi - a, on, 800)}
    return F_.ch(ch, x, yf, q, h)


def photo_flood(c):
    """phone photo: front page from the future"""
    c.rectangle(-108, -226, 216, 452); fill(c, C("efe8d8"))
    font(c, 15); text(c, "VALLEY DAILY  SEPT 29, 1996", -98, -190, C("1a1a1a"))
    font(c, 30); text(c, "RIVER TAKES", -98, -140, C("1a1a1a")); text(c, "THE TOWN", -98, -104, C("1a1a1a"))
    c.rectangle(-98, -88, 196, 120); fill(c, C("6a7a80"))
    for k in range(4): c.new_path(); c.move_to(-90 + k * 50, 0); c.line_to(-65 + k * 50, -30); c.line_to(-40 + k * 50, 0); fill(c, C("8a4a3a"))
    c.rectangle(-98, 0, 196, 32); fill(c, C("5a6a60"))
    font(c, 15); text(c, "11 MISSING:", -98, 60, C("a02a1a"))
    for k, n in enumerate(("M. COLE, 17", "J. PARK, 41", "R. DIAZ, 66", "...")): text(c, n, -98, 84 + k * 22, C("1a1a1a"))


# ================================================================ c09 the tunnel
@S("c09_n1")
def c09_garage(F):
    c = F.set("garage", (1000, 820, 1.4), (1050, 820, 1.5))
    F.ch(DANNY, 900, YF, dict(face=1, expr="shock", la_to=(1050, 860), ra_to=(1150, 860)))
    map_paper(c, 1100, 840, .45, F.t)
    F.ch(SAM, 1350, YF, dict(face=-1, expr="raised", look=(-1, .3)))
    c = F.screen(); stamp(c, "SATURDAY - 1 WEEK LEFT", fade_in(F.u, .2), "ffd24a")


@S("c09_n1", "an")
def c09_map(F):
    c = F.dark((.18, .14, .1))
    map_paper(c, W / 2, 540, 2.3 * (1 + .04 * F.p), F.t)
    if F.t > tw_("c09_n1", "dam."): tag(c, 1450, 220, "ALL THE WAY TO THE DAM", "ff5a5a", fade_in(F.t, tw_("c09_n1", "dam.")), size=40)


@S("c09_danny4")
def c09_danny4(F):
    c = F.set("garage", cu(950, YF, 2.4, 355), cu(950, YF, 2.55, 355))
    F.ch(DANNY, 950, YF, dict(face=1, expr="happy", mouth="grin", ra=(2.0, .5), hold={"ra": lambda c_, hp, a: flashlight(c_, hp, -1.2, 0, 300)}))
    c = F.screen(); ticks(c, F, "c09_danny4", [("flashlights,", "FLASHLIGHTS"), ("ropes,", "ROPES"), ("sandwiches.", "SANDWICHES")], x=1350, y=280)


@S("c09_n2")
def c09_door(F):
    c = F.set("tunnel", (1200, 700, 1.0), (1200, 700, 1.08))
    op = ramp(F.u, .2, 1.0)
    c.save(); c.translate(900, 300); c.scale(1 - .85 * op, 1); c.new_path(); rrect(c, 0, 0, 600, 820, 10); fill(c, C("6a4a32")); c.restore()
    torch(F, DANNY, 1000, YF, 1, -.15, p=dict(expr="happy"))
    torch(F, SAM, 760, YF, 1, -.1, p=dict(expr="worried"))
    c = F.screen(); tag(c, 300, 230, "RUSTY DOOR", "ffd24a", fade_in(F.u, .2), size=40)


@S("c09_n2", "down")
def c09_steps(F):
    c = F.set("tunnel", (1200, 760, 1.35), (1200, 820, 1.45))
    for k in range(10): c.rectangle(500 + k * 140, 820 + k * 40, 160, 40); fill(c, C("4a4438"))
    q = F.p
    for k, ch in enumerate((DANNY, SAM, ROSA)):
        x = 600 + 1100 * q - k * 220; y = 820 + (x - 500) / 140 * 40
        torch(F, ch, x, y, 1, .35, p=dict(expr=["happy", "worried", "shock"][k]), h=ch.h)
    c = F.screen(); tag(c, 300, 230, "100 STEPS DOWN", "ffd24a", fade_in(F.u, .2), size=40)


@S("c09_n2", "past")
def c09_rats(F):
    c = F.set("tunnel", (1200, 880, 1.6), (1220, 880, 1.7))
    for k in range(4):
        x = (600 + k * 260 + 500 * F.u) % 2000 + 200; c.new_path(); ell(c, x, YF - 18, 34, 18); fill(c, C("5a5258")); line(c, [(x - 30, YF - 14), (x - 80, YF - 6)], C("8a7a7a"), 3)
        c.new_path(); c.arc(x + 30, YF - 26, 4, 0, 7); fill(c, C("ff5a5a"))
    torch(F, SAM, 1050, YF, 1, .5, p=dict(expr="shock"))
    torch(F, ROSA, 1400, YF, -1, .5, p=dict(expr="shock", la=(2.6, .3), mouth="open"))


@S("c09_n2", "rosa")
def c09_scream(F):
    c = F.set("tunnel", (1200, 860, 1.8), (1200, 860, 1.9))
    F.ch(ROSA, 950, YF, dict(face=1, expr="shock", la=(2.6, .3), ra=(2.6, -.3), mouth="open"))
    torch(F, DANNY, 1450, YF, -1, -.3, p=dict(expr="happy", mouth="grin"))
    c = F.screen()
    if F.t > tw_("c09_n2", "best"): tag(c, 1400, 260, "BEST NIGHT OF HIS LIFE", "c6ff4a", fade_in(F.t, tw_("c09_n2", "best")), size=36)


@S("c09_n3")
def c09_dam(F):
    c = F.set("dam_inside", (1200, 700, 1.0), (1220, 720, 1.1))
    for k, (x, ch) in enumerate(((600, DANNY), (420, SAM), (780, ROSA))): torch(F, ch, x, YF, 1, -.35, p=dict(expr="shock"), h=ch.h * .85)
    c = F.screen(); tag(c, 1450, 230, "INSIDE THE DAM", "9ae8ff", fade_in(F.u, .3), size=44)


@S("c09_n3", "water")
def c09_crack(F):
    c = F.set("dam_inside", (1250, 560, 1.7), (1250, 600, 1.9)); shake(F, 3)
    pts = [(1180, 60), (1230, 200), (1170, 330), (1260, 470), (1200, 600), (1290, 760), (1230, 900), (1300, 1080)]
    for k, (x, y) in enumerate(pts[1:-1]):
        for j in range(3):
            yy = y + ((F.t * 300 + j * 70 + k * 40) % 220); c.new_path(); ell(c, x + 8, yy, 6, 10); fill(c, (.6, .8, .95, .8))
        line(c, [(x + 4, y), (x + 40 + 10 * math.sin(F.t * 12 + k), y + 20)], (.8, .9, 1, .7), 4)
    jets(c, pts[2:-2], F.t, .45); mist(c, 1260, 1080, 700, 120, F.t, .25)
    c = F.screen(); tag(c, 300, 230, "AS LONG AS A BUS", "ff5a5a", fade_in(F.t, tw_("c09_n3", "bus.")), size=40)
    ticks(c, F, "c09_n3", [("dripping.", "DRIPPING"), ("hissing.", "HISSING"), ("growing.", "GROWING")], x=1500, y=300, col="ff5a5a")


@S("c09_n4")
def c09_remember(F):
    c = F.set("dam_inside", cu(800, YF, 2.6), cu(800, YF, 2.8))
    torch(F, SAM, 800, YF, 1, -.4, p=dict(expr="shock", look=(.3, -.3)))
    c = F.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .1, .3); c.fill()


@S("c09_n4", "your")
def c09_story(F):
    c = F.set("bedroom_night", (1200, 800, 1.4), (1200, 800, 1.5))
    in_bed(F, SAM, 1500, 1000, h=300, p=dict(expr="tired", blink=1))
    F.ch(DAD, 900, YF, dict(face=1, expr="sad", look=(1, .3)))
    tint(F, (.3, .4, .6), .25)
    c = F.screen(); stamp(c, "MEMORY - 2019", 1, "9ae8ff")


@S("c09_n4", "september")
def c09_date(F):
    c = F.dark((.04, .03, .05))
    c.new_path(); rrect(c, 560, 230, 800, 620, 20); fill(c, C("efe8d8")); c.rectangle(560, 230, 800, 140); fill(c, C("c83a3a"))
    font(c, 60); text(c, "SEPTEMBER 1996", 640, 330, (1, 1, 1)); font(c, 300); text(c, "28", 760, 700, C("1a1a1a"))
    font(c, 50); text(c, "SATURDAY", 820, 800, C("c83a3a"))
    if F.t > tw_("c09_n4", "saturday."): big_word(c, W / 2, 960, "THIS SATURDAY.", "ff5a5a", fade_in(F.t, tw_("c09_n4", "saturday.")), size=70)


# ================================================================ c10 nobody believes
@S("c10_n1")
def c10_eleven(F):
    c = F.dark((.05, .05, .08))
    for k in range(11):
        x = 300 + (k % 6) * 260; y = 380 + (k // 6) * 360; a = fade_in(F.u, .1 + k * .12)
        c.push_group(); draw_char(c, extra(200 + k, 260), x, y + 150, 260, dict(face=0, expr="neutral"), F.t); c.pop_group_to_source(); c.paint_with_alpha(a * .55)
    big_word(c, W / 2, 160, "11 NEVER CAME HOME", "ff5a5a", fade_in(F.u, .3), size=70)


@S("c10_n1", "danny's")
def c10_mike(F):
    c = F.set("garage", cu(1200, YF, 2.3, 385), cu(1200, YF, 2.45, 385))
    F.ch(MIKE, 1200, YF, dict(face=0, expr="happy", la=CROSS))
    tint(F, (.55, .42, .25), .2)
    c = F.screen(); name_card(c, 80, 60, "MIKE COLE, 17", "Danny's big brother", "5a9aff", fade_in(F.u, .1) * (1 - ramp(F.u, 2.4, 2.8)))


@S("c10_n1", "after")
def c10_never(F):
    c = F.set("quarry", (900, 900, 1.8), (900, 900, 1.9))
    from sh_b import quarry_water; quarry_water(F)
    F.ch(DANNY, 900, 1080, dict(face=1, expr="sad", look=(1, .6)))
    tint(F, (.2, .25, .4), .35)
    c = F.screen(); tag(c, 1350, 260, "NEVER JUMPED AGAIN", "9ae8ff", fade_in(F.t, tw_("c10_n1", "never", 2)), size=40)


@S("c10_sam4")
def c10_mayor_room(F):
    c = F.set("mayor_office", (1050, YF - 240, 1.5), (1050, YF - 240, 1.58))
    F.ch(MAYOR, 1400, YF, dict(face=-1, expr="bored", la=CROSS, ra=CROSS))
    front_table(F, 1220, 1580, YF, 395, "6a4028")
    F.ch(SAM, 1000, YF, dict(face=1, expr="determined", ra=(1.6, .2)))
    F.ch(DANNY, 800, YF, dict(face=1, expr="worried"))
    F.ch(ROSA, 600, YF, dict(face=1, expr="worried", la=CROSS))


@S("c10_mayor1")
def c10_mayor1(F):
    c = F.set("mayor_office", cu(1400, YF, 2.2, 395), cu(1400, YF, 2.35, 395))
    F.ch(MAYOR, 1400, YF, dict(face=-1, expr="smug", ra=(1.5, .2)))
    c = F.screen(); name_card(c, 80, 60, "THE MAYOR", "\"that dam has stood for 80 years\"", "aab0ba", fade_in(F.u, .1) * (1 - ramp(F.u, 2.2, 2.6)))
    if F.t > tw_("c10_mayor1", "home."): big_word(c, 500, 300, "GO HOME.", "ff5a5a", fade_in(F.t, tw_("c10_mayor1", "home.")), size=80)


@S("c10_n2")
def c10_outside(F):
    c = F.set("town96", (1000, 760, 1.4), (1050, 760, 1.45))
    for k, (x, ch) in enumerate(((800, ROSA), (1050, SAM), (1300, DANNY))): F.ch(ch, x, 1000, dict(face=0, expr="sad", la=POCKET if k == 1 else DOWN))
    c = F.screen(); tag(c, 300, 230, "NOBODY LISTENS", "ff5a5a", fade_in(F.u, .2), size=40)


@S("c10_n2", "your", 2)
def c10_phone(F):
    c = F.dark((.08, .08, .1))
    q = ramp(F.t, tw_("c10_n2", "photo."), tw_("c10_n2", "photo.") + .4)
    phone26(c, W / 2, 540, 1.8, 1, None if q > 0 else "", photo=(photo_flood if q > 0 else None))
    tag(c, 1400, 200, "1% BATTERY", "ff5a5a", fade_in(F.t, tw_("c10_n2", "battery.")), size=44)
    if F.t > tw_("c10_n2", "river"): big_word(c, 420, 540, "RIVER TAKES THE TOWN", "ff5a5a", fade_in(F.t, tw_("c10_n2", "river")), size=46)


@S("c10_danny5")
def c10_danny5(F):
    c = F.set("town96", cu(1300, 1000, 2.5, 355), cu(1300, 1000, 2.7, 355))
    F.ch(DANNY, 1300, 1000, dict(face=-1, expr="sad", look=(-1, .4)))
    c = F.screen()
    if F.t > tw_("c10_danny5", "who"): big_word(c, 480, 280, "WHO ARE YOU?", "ffffff", fade_in(F.t, tw_("c10_danny5", "who")), size=70)


@S("c10_n3")
def c10_truth(F):
    c = F.set("town96", (1050, 760, 1.8), (1050, 760, 1.95))
    F.ch(ROSA, 800, 1000, dict(face=1, expr="shock", la=(2.0, .5)))
    F.ch(SAM, 1050, 1000, dict(face=1, expr="sad"))
    F.ch(DANNY, 1300, 1000, dict(face=-1, expr="shock"))


@S("c10_n3", "because", 2)
def c10_nose(F):
    c = F.dark((.03, .03, .06)); w = (W - 10) / 2
    mini_scene(c, 0, 0, w, H, "town96", lambda cc: draw_char(cc, SAM, 1200, 1000, 360, dict(face=1, expr="happy"), F.t), (1215, 760, 4.0))
    mini_scene(c, w + 10, 0, w, H, "town96", lambda cc: draw_char(cc, DANNY, 1200, 1000, 355, dict(face=-1, expr="happy"), F.t), (1185, 760, 4.0))
    c.rectangle(w, 0, 10, H); fill(c, (1, 1, 1))
    big_word(c, W / 2, 180, "SAME NOSE.", "ffd24a", fade_in(F.u, .3), size=70)


# ================================================================ c11 the flood night
@S("c11_n1")
def c11_rain(F):
    c = F.set("town_night", (1200, 760, 1.05), (1150, 760, 1.12))
    c = F.screen(); rain_fx(c, F.t, 400); stamp(c, "SATURDAY - 11:20 PM", fade_in(F.u, .2), "ff5a5a")
    ticks(c, F, "c11_n1", [("phones.", "NO PHONES"), ("alerts.", "NO ALERTS")], x=1450, y=260, col="ff5a5a")


@S("c11_n2")
def c11_plan(F):
    c = F.set("garage", (1200, YF - 240, 1.5), (1200, YF - 240, 1.6))
    for k, (x, ch) in enumerate(((900, ROSA), (1200, SAM), (1500, DANNY))): F.ch(ch, x, YF, dict(face=0, expr="determined", ra=(1.0, .9) if k == 1 else DOWN))
    map_paper(c, 1200, 965, .35)
    c = F.screen(); tag(c, 300, 230, "THE PLAN", "ffd24a", fade_in(F.u, .2), size=48)


@S("c11_n2", "rosa")
def c11_break_in(F):
    c = F.set("radio_night", (1200, 820, 1.35), (1200, 820, 1.42))
    walker(F, ROSA, 600, 1150, YF, run=True, expr="determined", t1=F.D * .7)
    c = F.screen(); tag(c, 300, 230, "SCHOOL RADIO → TOWN RADIO", "4ad0c8", fade_in(F.u, .3), size=36)


@S("c11_n2", "danny")
def c11_fireworks_box(F):
    c = F.set("garage", (1200, 900, 1.9), (1200, 900, 2.0))
    c.new_path(); rrect(c, 1050, 930, 300, 160, 8); fill(c, C("8a6a44")); font(c, 26); text(c, "DO NOT OPEN - DANNY", 1060, 1000, C("2a1a10"))
    for k in range(7): x = 1080 + k * 40; c.rectangle(x, 860, 22, 80); fill(c, C(["d83a3a", "f0c040", "3a8ad8"][k % 3])); c.new_path(); c.move_to(x, 860); c.line_to(x + 11, 830); c.line_to(x + 22, 860); fill(c, C("e8e8ec"))
    F.ch(DANNY, 900, YF, dict(face=1, expr="happy", mouth="grin", ra_to=(1080, 940)))
    c = F.screen(); tag(c, 300, 230, "HIDDEN SINCE SUMMER", "ffd24a", fade_in(F.u, .3), size=40)


@S("c11_rosa3")
def c11_rosa3(F):
    c = F.set("radio_night", cu(1200, YF, 2.3, 345), cu(1200, YF, 2.45, 345))
    F.ch(ROSA, 1200, YF, dict(face=0, expr="determined", ra_to=(1300, 860)))
    line(c, [(1300, 900), (1300, YF)], C("3a3a44"), 9); mic(c, 1300, 820, 1.2)
    c = F.screen(); tag(c, 1450, 220, "LIVE", "ff3a3a", .6 + .4 * math.sin(F.t * 6), size=50)


@S("c11_rosa3", "if")
def c11_radios(F):
    c = F.set("town_night", (1200, 760, 1.6), (1250, 760, 1.7))
    for k, x in enumerate((900, 1550)):
        glow(c, x, 840, 200, "ffd890", .4); c.new_path(); rrect(c, x - 60, 800, 120, 70, 8); fill(c, C("6a4a32")); c.new_path(); c.arc(x - 20, 835, 22, 0, 7); fill(c, C("2a2a30"))
        notes(c, x, 780, F.t, 3, (1, .9, .6))
    c = F.screen(); rain_fx(c, F.t)


@S("c11_n3")
def c11_race(F):
    dx = 1300 * F.p; c = F.set("town_night", (550 + dx, 900, 1.4))
    ride(F, DANNY, 800 + dx, 1150, 1.0, 1, "happy", ra=(2.6, .3), p_extra=dict(mouth="grin"))
    ride(F, SAM, 520 + dx, 1150, 1.0, 1, "determined")
    for k in range(4): firework(c, 700 + k * 450, 380, F.t, F.t - F.u + .3 + k * .7, ["ffd24a", "ff5a8a", "5ad0ff", "c6ff4a"][k], 220, k)
    c = F.screen(); rain_fx(c, F.t)


@S("c11_n3", "lights")
def c11_lights(F):
    c = F.set("town_night_lit", (1200, 760, 1.05), (1200, 760, 1.1))
    for k in range(3): firework(c, 500 + k * 700, 300, F.t, F.t - F.u + k * .5, ["ffd24a", "ff5a8a", "5ad0ff"][k], 260, k + 3)
    for k, x in enumerate(range(300, 2200, 300)):
        hx = x + 300 * F.u; F.ch(extra(220 + k, 300 + (k % 3) * 40), hx, 1040, walk_pose(300 * F.u + k * 50, 1, 320, run=True, expr="shock"), h=300 + (k % 3) * 40)
    c = F.screen(); rain_fx(c, F.t)
    if F.t > tw_("c11_n3", "pajamas."): tag(c, 300, 230, "IN THEIR PAJAMAS", "c6ff4a", fade_in(F.t, tw_("c11_n3", "pajamas.")), size=40)


@S("c11_n4")
def c11_break(F):
    c = F.set("dam_night", (1200, 700, 1.0), (1200, 700, 1.12)); shake(F, 18, .3)
    t0 = F.t - F.u + .3; q = ramp(F.u, .3, 2.0); fl = pulse(F.u, .3, .25)
    pts = [(1180, 260), (1230, 420), (1170, 560), (1260, 720), (1210, 900)]
    if q < .2: jets(c, pts, F.t, 1.4)
    # the breach: torn edges + a torrent with streaks pouring through
    w0 = 130 + 260 * q
    c.new_path(); c.move_to(1225 - w0, 230); c.line_to(1225 + w0, 230); c.line_to(1225 + w0 * 1.5, 1150); c.line_to(1225 - w0 * 1.5, 1150); c.close_path()
    g = cairo.LinearGradient(0, 230, 0, 1150); g.add_color_stop_rgba(0, .42, .36, .26, q); g.add_color_stop_rgba(.6, .62, .55, .42, q); g.add_color_stop_rgba(1, .92, .92, .9, q); c.set_source(g); c.fill()
    r = random.Random(5)
    for k in range(int(50 * q)):
        xx = 1225 + r.uniform(-1, 1) * w0 * 1.2; yy = (r.uniform(230, 1150) + F.t * 900) % 920 + 230; line(c, [(xx, yy), (xx, yy + r.uniform(40, 120))], (.95, .95, .9, .5), r.uniform(3, 7))
    for sd in (-1, 1):                                            # jagged broken concrete edges
        c.new_path(); c.move_to(1225 + sd * w0, 230)
        for k in range(10): c.line_to(1225 + sd * (w0 + (14 if k % 2 else -10)), 230 + k * 92)
        c.set_source_rgb(*C("5a6068")); c.set_line_width(16); c.stroke()
    concrete_chunks(c, 1225, 600, F.t, t0, 18, 9)
    for k in range(int(70 * q)):                                  # spray at the foot of the torrent
        ph = (k * .618 + F.t * 1.1) % 1; a_ = r.uniform(-3, -.1); sp = r.uniform(150, 520)
        _x = 1225 + math.cos(a_) * sp * ph; _y = 1150 + math.sin(a_) * sp * ph * 1.3 + 400 * ph * ph
        c.new_path(); c.arc(_x, _y, r.uniform(5, 16) * (1 - ph * .5), 0, 7); c.set_source_rgba(.96, .96, .94, .8 * (1 - ph)); c.fill()
    mist(c, 1225, 1080, 1600, 260, F.t, .5 * q + .1)
    flood_wave(c, 1225 + 1100 * q, 1340, 260 * q + 20, F.t, 1, 1400)
    c = F.screen(); rain_fx(c, F.t); stamp(c, "12:00 AM", 1, "ff5a5a")
    if fl > 0: c.rectangle(0, 0, W, H); c.set_source_rgba(.85, .9, 1, .6 * fl); c.fill()
    if F.t > tw_("c11_n4", "ten"): big_word(c, 1500, 300, "10 METERS", "ff5a5a", fade_in(F.t, tw_("c11_n4", "ten")), size=80)


@S("c11_n4", "you")
def c11_uphill(F):
    c = F.set("hill_night", (1200, 860, 1.1), (1260, 860, 1.15)); dx = 900 * F.p
    flood_wave(c, 200 + dx * 1.05, 1180, 420, F.t, 1)
    ride(F, DANNY, 1050 + dx, 1070, .9, 1, "determined")
    ride(F, SAM, 800 + dx, 1060, .9, 1, "shock", look=(-1, 0))
    c = F.screen(); rain_fx(c, F.t)


@S("c11_n5")
def c11_fall(F):
    c = F.set("hill_night", (1300, 900, 1.6), (1300, 900, 1.7)); x = 1350
    q = ramp(F.u, .1, .7)
    c.new_path(); ell(c, 1480, 1080, 50, 30); fill(c, C("5a5a60"))
    if q < 1: ride(F, DANNY, x, 1080, .95, 1, "shock", tilt=.9 * q)
    else:
        bike(c, x + 60, 1080, .95, 1, None, F.t, 1.4); F.ch(DANNY, x - 60, 1080, dict(face=1, expr="shock", floor=1, la=(2.4, .3)))
    flood_wave(c, 600 + 200 * F.u, 1200, 400, F.t, 1)
    c = F.screen(); rain_fx(c, F.t)


@S("c11_n5", "and")
def c11_hand(F):
    c = F.set("hill_night", cu(1300, 1080, 2.4, 300), cu(1300, 1080, 2.5, 300))
    F.ch(DANNY, 1240, 1080, dict(face=1, expr="shock", floor=1, ra=(2.4, -.1)))
    F.ch(BROCK, 1450, 1080, dict(face=-1, expr="determined", lean=-.3, ra_to=(1330, 900)))
    c = F.screen(); rain_fx(c, F.t)
    if F.t > tw_("c11_n5", "brock."): name_card(c, 80, 60, "BROCK", "the bully from the hill", "ff5a5a", fade_in(F.t, tw_("c11_n5", "brock.")))


@S("c11_n5", "he", 2)
def c11_truck(F):
    c = F.set("hill_night", (800 + 900 * F.p, 900, 1.35))
    tx = 700 + 1000 * F.p
    def bed(cc):
        draw_char(cc, DANNY, -170, -90, 260, dict(face=1, expr="happy", sit=1, noshadow=1), F.t)
        draw_char(cc, SAM, -60, -90, 260, dict(face=1, expr="happy", sit=1, la=(2.6, .3), noshadow=1), F.t)
    flood_wave(c, tx - 600, 1200, 380, F.t, 1)
    pickup(c, tx, 1090, 1.0, 1, "3a5a8a", F.t, 400, driver=True, bed=bed)
    c = F.screen(); rain_fx(c, F.t)


@S("c11_n6")
def c11_lake(F):
    c = F.set("valley_lake", (1200, 700, 1.0), (1200, 720, 1.06))
    lake(F)
    for k, x in enumerate(range(200, 2300, 150)): F.ch(extra(260 + k, 300), x, 1160 + (k % 2) * 20, dict(face=0, expr="sad" if k % 3 else "neutral"), h=300)
    c = F.screen(); stamp(c, "SUNDAY MORNING", fade_in(F.u, .2), "ffd24a")


@S("c11_n6", "eleven")
def c11_home(F):
    c = F.set("valley_lake", (1200, 900, 1.6), (1200, 900, 1.7))
    lake(F)
    F.ch(MIKE, 1050, 1160, dict(face=1, expr="happy", ra_to=(1210, 1000)))
    F.ch(DANNY, 1300, 1160, dict(face=-1, expr="happy", mouth="grin", la=(2.6, .3)))
    for k, x in enumerate((650, 800, 1600, 1750)): F.ch(extra(280 + k, 330), x, 1160, dict(face=0, expr="happy", la=(2.6, .3) if k % 2 else DOWN))
    c = F.screen(); big_word(c, W / 2, 230, "11 CAME HOME", "c6ff4a", fade_in(F.u, .2), size=80)
    if F.t > tw_("c11_n6", "mike."): tag(c, 900, 360, "INCLUDING MIKE", "5a9aff", fade_in(F.t, tw_("c11_n6", "mike.")), size=40)


@S("c11_n7")
def c11_run(F):
    c = F.set("valley_lake", (1200, 900, 1.4), (1250, 900, 1.45))
    lake(F)
    walker(F, ROSA, 600, 1150, 1160, run=True, expr="worried", t1=F.D * .8)
    F.ch(DANNY, 1400, 1160, dict(face=-1, expr="shock"))
    for k, x in enumerate((350, 900, 1750, 1950)): F.ch(extra(300 + k, 320), x, 1160, dict(face=0, expr="happy"))


@S("c11_n7", "hugs")
def c11_hug(F):
    c = F.set("valley_lake", cu(1250, 1160, 2.2, 350), cu(1250, 1160, 2.35, 350))
    lake(F)
    wob = -.12 * pulse(F.u, .4, .5)
    F.ch(DANNY, 1300, 1160, dict(face=-1, expr="shock", lean=wob, la=(.3, .2)))
    F.ch(ROSA, 1205, 1160, dict(face=1, expr="happy", lean=.15, la_to=(1330, 960), ra_to=(1340, 990)))
    c = F.screen()


@S("c11_n7", "for")
def c11_speechless(F):
    c = F.set("valley_lake", cu(1200, 1160, 2.6, 345), cu(1200, 1160, 2.8, 345))
    lake(F)
    F.ch(ROSA, 1200, 1160, dict(face=1, expr="raised", mouth="line", look=(1, .2)))
    c = F.screen(); big_word(c, 1500, 300, "...", "ff7ac8", fade_in(F.t, tw_("c11_n7", "nothing")), size=120)


# ================================================================ c12 the cost and the tape
@S("c12_n1")
def c12_news(F):
    news(F, "valley_lake", lambda cc: [draw_char(cc, ch, x, 1160, ch.h, dict(face=0, expr="happy"), F.t) for x, ch in ((1050, ROSA), (1200, SAM), (1350, DANNY))],
         "VALLEY THREE SAVE THE TOWN", "kids warned 1,400 people", (1200, 920, 2.0))


@S("c12_n1", "and")
def c12_skatepark(F):
    c = F.set("skatehill", (1300, 820, 1.3), (1330, 820, 1.35))
    F.ch(DANNY, 1100, YF, dict(face=1, expr="happy", ra_to=(1250, 900)))
    F.ch(BROCK, 1450, YF, dict(face=-1, expr="happy", ra_to=(1300, 900)))
    c.new_path(); rrect(c, 1170, 880, 210, 30, 6); fill(c, C("c8a878"))
    c = F.screen(); tag(c, 300, 230, "NEW SKATE PARK", "c6ff4a", fade_in(F.u, .3), size=44)


@S("c12_n1b")
def c12_desk(F):
    c = F.set("class96", (1300, 860, 1.6), (1300, 860, 1.68))
    mv = ramp(F.u, .3, 1.6)
    sit_desk(F, DANNY, 1200, YF, p=dict(expr="neutral"))
    sit_desk(F, ROSA, 1800 - 330 * mv, YF, p=dict(expr="smug"))
    fanclub(F, [1950, 2150], YF)
    c = F.screen()
    if F.t > tw_("c12_n1b", "furious."): tag(c, 1550, 230, "FAN CLUB: FURIOUS", "ff5a5a", fade_in(F.t, tw_("c12_n1b", "furious.")), size=40)


@S("c12_n1b", "danny", 1)
def c12_ears(F):
    c = F.set("class96", cu(1200, YF, 2.7, 355), cu(1200, YF, 2.85, 355))
    r = sit_desk(F, DANNY, 1200, YF, p=dict(expr="neutral", look=(-.6, 0)))
    blush(c, r["head"], r["R"], fade_in(F.t, tw_("c12_n1b", "ears")))
    c = F.screen()
    if F.t > tw_("c12_n1b", "red."): tag(c, 1500, 260, "BRIGHT RED", "ff5a5a", fade_in(F.t, tw_("c12_n1b", "red.")), size=44)


@S("c12_n2")
def c12_deadphone(F):
    c = F.dark((.06, .06, .08))
    phone26(c, W / 2, 540, 1.7, 0, "")
    c.new_path(); rrect(c, W / 2 - 60, 500, 120, 60, 8); c.set_source_rgb(*C("ff4a4a")); c.set_line_width(6); c.stroke(); c.rectangle(W / 2 - 50, 510, 12, 40); fill(c, C("ff4a4a"))
    tag(c, 1400, 230, "0%", "ff5a5a", 1, size=60)


@S("c12_n2", "today")
def c12_capsule(F):
    c = F.set("field", (1200, 820, 1.4), (1230, 820, 1.45))
    c.new_path(); ell(c, 1200, 1080, 220, 40); fill(c, C("5a3a24"))
    capsule(c, 1200, 1090, .7, open_=1., rust=0.)
    for k, x in enumerate((800, 1000, 1450, 1650)): F.ch(extra(320 + k, 330), x, 1100, dict(face=0, expr="happy"))
    F.ch(TEACHER, 1850, 1100, dict(face=-1, expr="happy"))
    c = F.screen(); tag(c, 300, 230, "TIME CAPSULE '96", "ffd24a", fade_in(F.u, .3), size=44)


@S("c12_n2", "you", 2)
def c12_record(F):
    c = F.set("garage", (1200, YF - 220, 1.7), (1200, YF - 220, 1.8))
    table_between(F, 1050, 1350, YF, 360, "6a5a4a")
    sit_side(F, SAM, 930, YF, 1, hands_on=1050)
    sit_side(F, DANNY, 1470, YF, -1, hands_on=1350)
    ty = table_top_y(YF, 360); c.save(); c.translate(1200, ty - 40); c.new_path(); rrect(c, -110, -40, 220, 80, 8); fill(c, C("2a2a30")); c.restore()
    c.new_path(); c.arc(1200, ty - 40, 10, 0, 7); fill(c, C("ff3a3a") if int(F.t * 2) % 2 else C("6a2a2a"))
    c = F.screen(); tag(c, 300, 230, "REC ●", "ff3a3a", .6 + .4 * math.sin(F.t * 5), size=44)


@S("c12_danny6")
def c12_danny6(F):
    c = F.set("garage", cu(1450, YF, 2.4, 355), cu(1450, YF, 2.55, 355))
    F.ch(DANNY, 1450, YF, dict(face=-1, expr="raised" if F.u > 1.2 else "happy"))


@S("c12_n2b")
def c12_look(F):
    c = F.set("field", (1100, 900, 1.5), (1150, 900, 1.6))
    F.ch(SAM, 800, 1100, dict(face=1, expr="smug", look=(1, 0)))
    F.ch(DANNY, 1050, 1100, dict(face=1, expr="neutral", look=(1, 0)))
    F.ch(ROSA, 1800, 1100, dict(face=-1, expr="happy", la=WAVE), h=300)


@S("c12_n2b", "then")
def c12_red(F):
    c = F.set("field", cu(1050, 1100, 2.6, 355), cu(1050, 1100, 2.8, 355))
    r = F.ch(DANNY, 1050, 1100, dict(face=1, expr="shock"))
    blush(c, r["head"], r["R"], ramp(F.u, .2, 1.0))
    c = F.screen(); tag(c, 1450, 260, "RED AS A FIRE TRUCK", "ff5a5a", fade_in(F.u, .6), size=40)


@S("c12_danny7")
def c12_danny7(F):
    c = F.set("field", (950, 880, 1.8), (950, 880, 1.9))
    r = F.ch(DANNY, 1050, 1100, dict(face=-1, expr="shock" if F.u < 1.4 else "happy", la=(2.6, .3) if F.u < 1.4 else HIPS))
    blush(c, r["head"], r["R"], 1 - ramp(F.u, 1.0, 2.0))
    F.ch(SAM, 800, 1100, dict(face=1, expr="smug"))


@S("c12_sam5")
def c12_sam5(F):
    c = F.set("field", cu(800, 1100, 2.4), cu(800, 1100, 2.55))
    F.ch(SAM, 800, 1100, dict(face=1, expr="sad", look=(1, .1)))
    c = F.screen(); ticks(c, F, "c12_sam5", [("careful.", "CAREFUL"), ("boring.", "BORING")], x=1350, y=280, col="9ae8ff")


@S("c12_sam5", "but")
def c12_why(F):
    c = F.set("field", cu(1050, 1100, 2.4, 355), cu(1050, 1100, 2.6, 355))
    F.ch(DANNY, 1050, 1100, dict(face=-1, expr="sad"))
    c = F.screen()
    if F.t > tw_("c12_sam5", "losing"): big_word(c, W / 2, 230, "SCARED OF LOSING SOMEONE.", "ffffff", fade_in(F.t, tw_("c12_sam5", "losing")), size=64)


@S("c12_n3")
def c12_write(F):
    c = F.dark((.14, .11, .08))
    cassette(c, W / 2, 560, 4.0, "")
    q = ramp(F.u, .6, 3.0); s1 = "For Sam."; s2 = "Play me when you think he's boring."
    font(c, 64, False); text(c, s1[:int(len(s1) * min(1, q * 3))], 640, 390, C("1a1a1a"))
    font(c, 40, False); text(c, s2[:int(len(s2) * clamp(q * 1.5 - .5))], 600, 460, C("1a1a1a"))


@S("c12_n3", "you", 2)
def c12_goodbye(F):
    c = F.set("garage", (1200, YF - 220, 1.7), (1200, YF - 220, 1.9))
    F.ch(SAM, 1100, YF, dict(face=1, expr="sad", phones=1, ra=(1.4, 1.2), hold={"ra": lambda c_, hp, a: walkman(c_, hp[0] + 10, hp[1], .35, 1)}))
    F.ch(DANNY, 1400, YF, dict(face=-1, expr="sad", la=WAVE))
    fade = ramp(F.u, F.D * .5, F.D * .95)
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(0, 0, 0, fade), c_.fill()))


# ================================================================ c13 2026
@S("c13_n1")
def c13_wake(F):
    c = F.set("attic", (1200, 800, 1.4), (1200, 800, 1.5))
    F.ch(SAM, 1200, YF, dict(face=0, expr="shock", kneel=1, phones=1))
    capsule(c, 1550, YF, .9, open_=1.)
    c = F.screen(); stamp(c, "2026", fade_in(F.u, .2), "9ae8ff")
    a = 1 - ramp(F.u, 0, .8); F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(0, 0, 0, a), c_.fill()))


@S("c13_n1", "your")
def c13_mike(F):
    c = F.set("kitchen", (1200, YF - 220, 1.5), (1220, YF - 220, 1.55))
    table_between(F, 1050, 1450, YF, 395, "a8805a")
    sit_side(F, MIKE_OLD, 920, YF, 1, hands_on=1050, p=dict(expr="happy", mouth="grin"))
    on_table(c, 1150, YF, "plate", 395); on_table(c, 1350, YF, "cup", 395, F.t)
    F.ch(SAM, 1700, YF, dict(face=-1, expr="shock"))
    c = F.screen(); name_card(c, 80, 60, "UNCLE MIKE, 47", "alive. because of you.", "5a9aff", fade_in(F.u, .3))


@S("c13_n2")
def c13_photos(F):
    c = F.dark((.7, .62, .55))
    for k, (x, col) in enumerate(((480, "6a8a5a"), (960, "c86a3a"), (1440, "4a6aa8"))):
        a = 1. if k == 0 else fade_in(F.t, tw_("c13_n2", ["three", "skate", "mom,"][k]) - .1)
        if a <= 0: continue
        c.push_group(); c.translate(x, 520); c.rotate((k - 1) * .05); c.rectangle(-210, -170, 420, 340); fill(c, C("c8a060")); c.rectangle(-190, -150, 380, 300); fill(c, C(col))
        if k == 0:
            for j in range(3): draw_char(c, [DANNY, SAM, ROSA][j], -110 + j * 110, 130, 220, dict(face=0, expr="happy"), F.t)
            for j in range(18): c.new_path(); c.arc(-170 + (j * 53) % 340, 40 + (j * 31) % 100, 10, 0, 7); fill(c, C("5a4030"))
        if k == 1:
            c.new_path(); c.move_to(-190, 150); c.curve_to(0, 150, 100, 60, 190, -40); c.line_to(190, 150); fill(c, C("c8a878"))
            font(c, 30); text(c, "COLE SKATE PARK", -150, -90, (1, 1, 1)); draw_char(c, DANNY, -60, 130, 200, dict(face=0, expr="happy", la=(2.6, .3)), F.t)
        if k == 2:
            draw_char(c, ROSA, -40, 140, 230, dict(face=0, expr="happy", ra=(2.6, -.3)), F.t)
            c.new_path(); rrect(c, 40, -80, 70, 100, 8); fill(c, C("f0c040")); font(c, 22); text(c, "WVHS", 46, -20, C("2a2030"))
        c.pop_group_to_source(); c.paint_with_alpha(a); c.identity_matrix()
    ticks(c, F, "c13_n2", [("mud.", "VALLEY THREE '96"), ("skate", "COLE SKATE PARK"), ("award.", "RADIO AWARD - ROSA")], x=700, y=820)


@S("c13_dad2")
def c13_dad2(F):
    c = F.set("home26_new", cu(1300, YF, 2.2, 395), cu(1300, YF, 2.35, 395))
    F.ch(DAD, 1300, YF, dict(face=-1, expr="happy", mouth="grin", ra=(1.6, .3), hold={"ra": lambda c_, hp, a: (c_.new_path(), c_.arc(hp[0], hp[1] - 30, 46, math.pi, 0), fill(c_, C("e84a3a")))}))
    c = F.screen()
    if F.t > tw_("c13_dad2", "backflip."): big_word(c, 520, 280, "MY BACKFLIP.", "ffd24a", fade_in(F.t, tw_("c13_dad2", "backflip.")), size=80)


@S("c13_n3")
def c13_mom(F):
    c = F.set("home26_new", (1250, YF - 230, 1.7), (1250, YF - 230, 1.8))
    F.ch(MOM, 1450, YF, dict(face=-1, expr="smug", ra_to=(1320, 900), hold=None))
    cassette(c, 1310, 890, .35, "My turn")
    F.ch(SAM, 1100, YF, dict(face=1, expr="shock", ra_to=(1280, 905)))


@S("c13_n3", "for")
def c13_tape(F):
    c = F.dark((.12, .1, .12))
    cassette(c, W / 2, 560, 4.0, "")
    font(c, 64, False); text(c, "For Sam. My turn.", 600, 390, C("b03a7a")); font(c, 54, False); text(c, "1981", 600, 460, C("b03a7a"))
    if F.t > tw_("c13_n3", "nineteen"): big_word(c, W / 2, 150, "PART 2?", "ff7ac8", fade_in(F.t, tw_("c13_n3", "nineteen")), size=80)


@S("c13_n3", "so,")
def c13_question(F):
    c = F.set("watertower", (1200, 900, 1.4), (1200, 890, 1.45))
    for x, ch, p in ((950, DANNY, dict(la=(2.6, .3))), (1200, SAM, {}), (1450, ROSA, dict(la=HIPS))):
        q = dict(face=0, expr="happy"); q.update(p); F.ch(ch, x, 1150, q)
    c = F.screen(); big_word(c, W / 2, 140, "WOULD YOU BE FRIENDS WITH THEM?", "ffd24a", fade_in(F.u, .3), size=58)
    if F.t > tw_("c13_n3", "comments."): big_word(c, W / 2, 250, "TELL US IN THE COMMENTS", "ffffff", fade_in(F.t, tw_("c13_n3", "comments.")), size=46)
