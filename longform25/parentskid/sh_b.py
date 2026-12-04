"""parentskid c05–c08: class 9B (Danny's backflip, Rosa + fan club), the quarry jump, adventures + the Hill Kids race, Rosa runs the school."""
from tpl import *
from fcast import *
from sh_a import ride, YF

SLOPE = .335; SLANG = math.atan(SLOPE)

def quarry_water(F_):
    """sharp animated green water at the bottom of the quarry (right of the ledge)"""
    water_surface(F_.c, 1010, 1470, 1200, 1350, F_.t, "4ab0a0", "174e52", reflect=[(1240, 420, 120, "a88a68"), (1240, 160, 80, "e8e8d0")], seed=3, speed=.6)


def river_water(F_, y0=840):
    water_surface(F_.c, 0, 2400, y0, 1350, F_.t, "6aa8c0", "234e66", reflect=[(80 + k * 250, 200, 220, "4a7a44") for k in range(10)], seed=5)
                     # deadmans road


def road_dm(x): return 610 + x * SLOPE                   # a point ON the Dead Man's Hill road (lane centre)


def trash_can(c, x, yf, s=1., col="6a7a8a"):
    c.new_path(); c.move_to(x - 70 * s, yf - 190 * s); c.line_to(x - 56 * s, yf); c.line_to(x + 56 * s, yf); c.line_to(x + 70 * s, yf - 190 * s); c.close_path(); fill(c, C(col))
    for k in range(4): line(c, [(x - 40 * s + k * 27 * s, yf - 175 * s), (x - 34 * s + k * 23 * s, yf - 12 * s)], mix(C(col), (0, 0, 0), .25), 5 * s)
    c.new_path(); rrect(c, x - 78 * s, yf - 205 * s, 156 * s, 22 * s, 8 * s); fill(c, mix(C(col), (1, 1, 1), .15))


def skater(F_, ch, x, y, f=1, expr="determined", ang=SLANG, h=None, p_extra=None):
    """standing on a skateboard that follows the slope angle"""
    h = h or ch.h; c = F_.c; c.save(); c.translate(x, y); c.rotate(ang * f); c.translate(-x, -y)
    skateboard(c, x, y - 16, .9 * h / 360, 0, "e84a3a" if ch is DANNY else "2a2a30")
    p = dict(face=f, expr=expr, ll=(-.25, .35), rl=(.35, .25), la=(-1.4, .2), ra=(1.2, .3), lean=.12 * f, noshadow=1)
    if p_extra: p.update(p_extra)
    r = F_.ch(ch, x, y - 30 * h / 360, p, h); c.restore(); return r


def fanclub(F_, xs, yf, seed=4, h=330, cheer=0.):
    """girls with ROSA badges (deterministic)"""
    r = random.Random(seed)
    for k, x in enumerate(xs):
        ch = extra(seed * 11 + k * 2 + 1, h * r.uniform(.95, 1.03)); b = F_.ch(ch, x, yf, dict(face=r.choice((-1, 1)), expr="happy", la=(2.6, .3) if cheer and k % 2 else DOWN, bob=-abs(math.sin(F_.t * 6 + k)) * 8 * cheer))
        badge(F_.c, x + 8, yf - .62 * h, 16, "R", "ff5aa8")


# ================================================================ c05 classmates
@S("c05_n1")
def b05_door(F):
    c = F.set("class96", (1200, 820, 1.25), (1200, 820, 1.3))
    for k, x in enumerate((500, 850, 1550, 1900)): sit_desk(F, extra(60 + k, 340), x, YF, p=dict(expr="happy"))
    desk_front(c, 1200, YF, 230, .42 * 355, "c8a46a")
    F.ch(DANNY, 1200, YF - .42 * 355 - 18, dict(face=0, expr="happy", la=(2.6, .3), ra=(2.6, -.3)))
    c = F.screen(); tag(c, 1450, 230, "STANDING ON HIS DESK", "c6ff4a", fade_in(F.t, tw_("c05_n1", "standing")), size=36)


@S("c05_n1", "doing")
def b05_flip(F):
    c = F.set("class96", (1350, 820, 1.35), (1380, 820, 1.4))
    desk_front(c, 1200, YF, 230, .42 * 355, "c8a46a"); trash_can(c, 1620, YF, 1.0)
    q = ramp(F.u, .2, 1.5); top = YF - .42 * 355 - 18
    x = 1200 + 420 * q; y = top + (YF - 140 - top) * q - 330 * math.sin(math.pi * q)
    if q < 1:
        F.ch(DANNY, x, y, dict(face=1, expr="happy", la=(2.8, .4), ra=(2.8, -.4), ll=(-.3, 1.3), rl=(-.2, 1.2), rot=(-2 * math.pi * q, (x, y - 180)), noshadow=1))
    else:                                                       # landed bum-first in the can, legs up
        F.ch(DANNY, 1620, YF - 150, dict(face=0, expr="happy", sit=1, ll=(2.6, .2), rl=(-2.6, -.2), la=(2.4, .3), ra=(2.4, -.3), mouth="grin", noshadow=1))
        trash_can(c, 1620, YF, 1.0)
        c.save(); c.rectangle(1540, YF - 205, 160, 205); c.clip(); trash_can(c, 1620, YF, 1.0); c.restore()
    c = F.screen()
    if F.t > tw_("c05_n1", "backflip,"): big_word(c, 520, 260, "BACKFLIP!", "ffd24a", fade_in(F.t, tw_("c05_n1", "backflip,")), size=90)


@S("c05_n1", "whole")
def b05_scream(F):
    c = F.set("class96", (1200, 780, 1.1), (1200, 780, 1.15))
    for k, x in enumerate((400, 750, 1100, 1650, 2000)): sit_desk(F, extra(60 + k, 340), x, YF, p=dict(expr="shock" if k % 2 else "happy", la=(2.6, .3), mouth="open"))
    F.ch(TEACHER, 1380, YF, dict(face=-1, expr="angry", la=(2.6, .3), ra=(2.6, -.3), mouth="open"))
    c = F.screen()
    if F.t > tw_("c05_n1", "louder."): big_word(c, 1500, 260, "LOUDER!", "ff5a5a", fade_in(F.t, tw_("c05_n1", "louder.")), size=80)


@S("c05_n2")
def b05_details(F):
    c = F.set("class96", cu(1200, YF, 2.6, 355), cu(1200, YF, 2.75, 355))
    F.ch(DANNY, 1200, YF, dict(face=0, expr="happy", la=HIPS, ra=HIPS))
    skateboard(c, 1380, YF - 14, .8)
    c = F.screen()
    ticks(c, F, "c05_n2", [("bandaid", "BAND-AID"), ("torn", "TORN JEANS"), ("skateboard", "SKATEBOARD")], x=1400, y=300, size=36)


@S("c05_n2", "and")
def b05_notebook(F):
    c = F.dark((.2, .16, .12))
    c.new_path(); rrect(c, 560, 200, 800, 680, 16); fill(c, C("3a5a9a")); c.new_path(); rrect(c, 640, 330, 640, 160, 10); fill(c, C("f4f0e4"))
    font(c, 70, False); text(c, "DANNY COLE", 690, 440, C("1a1a1a"))
    for k in range(6): c.new_path(); c.arc(700 + k * 100, 650 + (k % 2) * 40, 34, 0, 7); c.set_source_rgb(*C("f0c040")); c.set_line_width(6); c.stroke()
    font(c, 40); text(c, "SKATE OR DIE", 760, 800, C("f0c040"))
    if F.t > tw_("c05_n2", "dad."): big_word(c, W / 2, 140, "YOUR DAD.", "ffd24a", fade_in(F.t, tw_("c05_n2", "dad.")), size=90)


@S("c05_danny2")
def b05_danny2(F):
    c = F.set("class96", (1150, YF - 230, 1.9), (1150, YF - 230, 2.0))
    F.ch(DANNY, 1300, YF, dict(face=-1, expr="happy", ra=(1.5, .2)))
    F.ch(SAM, 950, YF, dict(face=1, expr="worried"))
    c = F.screen(); name_card(c, 80, 60, "DANNY COLE, 14", "your dad. 1996.", "ff6a4a", fade_in(F.u, .1) * (1 - ramp(F.u, 2.2, 2.6)))


@S("c05_danny2", "they")
def b05_shoes(F):
    c = F.set("class96", (950, YF - 30, 3.2), (950, YF - 30, 3.4))
    F.ch(SAM, 950, YF, dict(face=1, expr="worried"))
    glow(c, 950, YF - 10, 120, "aef4ff", .5)
    c = F.screen(); tag(c, 1300, 300, "SPACESHIPS?", "9ae8ff", fade_in(F.u, .2), size=48)


@S("c05_n3")
def b05_rosa(F):
    c = F.set("class96", (1700, 860, 1.5), (1680, 860, 1.6))
    sit_desk(F, ROSA, 1800, YF, p=dict(expr="smug"))
    fanclub(F, [1500, 2060], YF)
    c = F.screen(); tag(c, 300, 260, "MOST POPULAR GIRL", "ff7ac8", fade_in(F.t, tw_("c05_n3", "popular")), size=44)


@S("c05_n3", "rosa.")
def b05_rosa_cu(F):
    c = F.set("class96", cu(1800, YF, 2.6, 345), cu(1800, YF, 2.8, 345))
    F.ch(ROSA, 1800, YF, dict(face=-1, expr="smug", la=HIPS))
    c = F.screen(); name_card(c, 80, 60, "ROSA, 14", "your mom. 1996.", "ff7ac8", fade_in(F.u, .1) * (1 - ramp(F.u, 2.0, 2.4)))


@S("c05_n3", "every", 2)
def b05_teachers(F):
    c = F.set("hallway", (1200, 780, 1.2), (1240, 780, 1.25))
    walker(F, ROSA, 700, 1200, YF, expr="happy")
    for k, x in enumerate((1450, 1700, 1950)): F.ch(extra(70 + k, 340), x, YF, dict(face=-1, expr="happy", la=WAVE if k == 1 else DOWN))
    F.ch(TEACHER, 400, YF, dict(face=1, expr="happy", la=WAVE))
    hearts(c, 1700, 720, F.t)


@S("c05_n3", "fan")
def b05_fanclub(F):
    c = F.set("hallway", (1200, 820, 1.35), (1200, 820, 1.4))
    F.ch(ROSA, 1200, YF, dict(face=0, expr="smug", la=HIPS))
    fanclub(F, [700, 900, 1500, 1700], YF, cheer=1)
    c = F.screen()
    if F.t > tw_("c05_n3", "badges."): badge(c, 1650, 300, 110 * (.7 + .3 * fade_in(F.t, tw_("c05_n3", "badges."))), "ROSA #1"); tag(c, 300, 260, "REAL FAN CLUB", "ff7ac8", 1, size=44)


@S("c05_n4")
def b05_mom(F):
    c = F.dark((.03, .03, .06)); w = (W - 10) / 2
    mini_scene(c, 0, 0, w, H, "class96", lambda cc: draw_char(cc, ROSA, 1200, 1120, 345, dict(face=0, expr="smug", la=HIPS), F.t), (1200, 880, 2.6))
    mini_scene(c, w + 10, 0, w, H, "home26", lambda cc: draw_char(cc, MOM, 1200, 1120, 380, dict(face=0, expr="worried", ra=(1.5, .2)), F.t), (1200, 870, 2.4))
    c.rectangle(w, 0, 10, H); fill(c, (1, 1, 1))
    big_word(c, w / 2, 170, "1996", "ffd24a", 1, size=80); big_word(c, w + 10 + w / 2, 170, "2026", "9ae8ff", 1, size=80)
    if F.t > tw_("c05_n4", "jacket"): tag(c, w + 200, 900, "\"WEAR A JACKET!\"", "ff7ac8", fade_in(F.t, tw_("c05_n4", "jacket")), size=40)


@S("c05_rosa1")
def b05_rosa1(F):
    c = F.set("class96", (1450, YF - 230, 1.8), (1450, YF - 230, 1.9))
    F.ch(ROSA, 1650, YF, dict(face=-1, expr="angry", ra=(1.6, .2)))
    F.ch(DANNY, 1250, YF, dict(face=1, expr="smug", la=HIPS))
    c = F.screen()
    if F.t > tw_("c05_rosa1", "again."): big_word(c, 500, 260, "AGAIN.", "ff7ac8", fade_in(F.t, tw_("c05_rosa1", "again.")), size=80)


# ================================================================ c06 the quarry
@S("c06_n1")
def b06_bikes(F):
    dx = 1100 * F.p; c = F.set("river", (500 + dx, 700, 1.3)); river_water(F)
    ride(F, DANNY, 700 + dx, 820, .9, 1, "happy")
    ride(F, SAM, 400 + dx, 820, .9, 1, "worried")
    c = F.screen(); stamp(c, "AFTER SCHOOL", fade_in(F.u, .2), "ffd24a")


@S("c06_n1", "drop")
def b06_quarry(F):
    c = F.set("quarry", (1100, 760, 1.0), (1100, 760, 1.05))
    quarry_water(F)
    F.ch(DANNY, 850, 1080, dict(face=1, expr="happy", la=HIPS), h=190)
    F.ch(SAM, 680, 1080, dict(face=1, expr="shock", look=(1, .6)), h=190)
    c = F.screen(); tag(c, 1450, 600, "15 METERS", "ffd24a", fade_in(F.t, tw_("c06_n1", "fifteen")), size=50)
    line(c, [(1430, 650), (1430, 1060)], (1, .85, .3, fade_in(F.t, tw_("c06_n1", "fifteen"))), 5)


@S("c06_n1", "danger.")
def b06_sign(F):
    c = F.set("quarry", (1830, 390, 3.0), (1830, 390, 3.2))
    from fsets import _sign
    line(c, [(1830, 420), (1830, 600)], C("6a5a4a"), 10); _sign(c, 1650, 330, 360, 90, "DANGER - DO NOT JUMP", "e8c040", "a02a1a", 28)


@S("c06_n2")
def b06_jump(F):
    c = F.set("quarry", (1000, 900, 1.5), (1050, 1000, 1.5)); quarry_water(F)
    tl = next((k / 100 * 1.2 + .1 for k in range(101) if 1080 - 160 * math.sin(math.pi * min(k / 100, .5)) + 2700 * max(0, k / 100 - .4) ** 2 > 1200), 9)
    splash(c, 950 + 250 * min(1, (tl - .1) / 1.2), 1210, F.u, tl, 1.1)
    q = ramp(F.u, .1, 1.3); x = 950 + 250 * q; y = 1080 - 160 * math.sin(math.pi * min(q, .5) * 1.0) + 900 * max(0, q - .4) ** 2 * 3
    if y < 1600: F.ch(DANNY, x, y, dict(face=1, expr="happy", la=(2.8, .4), ra=(2.8, -.4), mouth="grin", ll=(.2, .8), noshadow=1))
    F.ch(SAM, 760, 1080, dict(face=1, expr="shock", la=(2.0, .5), look=(1, .5)))


@S("c06_n2", "then")
def b06_bottom(F):
    c = F.set("quarry_low", (1200, 760, 1.0), (1200, 740, 1.08))
    water_surface(c, 0, 2400, 965, 1350, F.t, "4ab0a0", "174e52", reflect=[(700, 900, 260, "b89a78"), (1800, 900, 200, "dce8ec")], seed=6, speed=.6)
    splash(c, 1500, 1040, F.u, .05, 1.0)
    hx = 1500; hy = 1030 + 8 * math.sin(F.t * 3)
    c.save(); c.rectangle(0, 0, W * 2, 1040); c.clip(); F.ch(DANNY, hx, hy + 250, dict(face=-1, expr="happy", la=WAVE, mouth="grin", noshadow=1)); c.restore()
    for k in range(3): c.new_path(); ell(c, hx, 1045, 90 + k * 40 + 20 * math.sin(F.t * 2 + k), 12); c.set_source_rgba(1, 1, 1, .5 - k * .15); c.set_line_width(3); c.stroke()
    c = F.screen(); tag(c, 300, 260, "LAUGHING", "c6ff4a", fade_in(F.t, tw_("c06_n2", "laughing.")), size=40)


@S("c06_n2", "you", 2)
def b06_sam_jump(F):
    c = F.dark(C("7ab8e0"))
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C("7ab8e0")); g.add_color_stop_rgb(1, *C("c8e0e8")); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for k in range(10): y = (k * 160 - F.u * 1400) % (H + 200) - 100; c.rectangle(0, y, 300, 60); fill(c, C("b89a78")); c.rectangle(W - 260, y + 80, 260, 60); fill(c, C("a88a68"))
    draw_char(c, SAM, W / 2, 900 + 20 * math.sin(F.t * 5), 520, dict(face=0, expr="shock", la=(2.8, .4), ra=(2.8, -.4), mouth="o", noshadow=1), F.t)
    big_word(c, W / 2, 200, "SCARIEST. BEST.", "ffd24a", fade_in(F.t, tw_("c06_n2", "scariest,")), size=80)


@S("c06_n3")
def b06_weather(F):
    c = F.dark((.03, .03, .06)); w = (W - 10) / 2
    def dad_phone(cc):
        draw_char(cc, DAD, 1200, 1120, 395, dict(face=0, expr="worried", ra=(1.2, 1.3), hold={"ra": lambda c_, hp, a: phone_hand(c_, hp, 1.2)}), F.t)
    mini_scene(c, 0, 0, w, H, "home26", dad_phone, (1200, 870, 2.4))
    mini_scene(c, w + 10, 0, w, H, "quarry", lambda cc: draw_char(cc, DANNY, 1100, 1000 + 300 * ((F.u * .6) % 1), 355, dict(face=0, expr="happy", ll=(1.6, 1.8), rl=(1.6, 1.8), la=(1.5, 1.5), ra=(1.5, 1.5), sit=1, noshadow=1), F.t), (1100, 900, 2.0))
    c.rectangle(w, 0, 10, H); fill(c, (1, 1, 1))
    ticks(c, F, "c06_n3", [("weather", "CHECKS WEATHER x3")], x=60, y=160, size=34)
    if F.t > tw_("c06_n3", "cannonball"): big_word(c, w + 10 + w / 2, 170, "CANNONBALL!", "ffd24a", fade_in(F.t, tw_("c06_n3", "cannonball")), size=70)


@S("c06_danny3")
def b06_danny3(F):
    c = F.set("quarry", cu(800, 1080, 2.4, 355), cu(800, 1080, 2.55, 355))
    quarry_water(F)
    F.ch(DANNY, 800, 1080, dict(face=1, expr="happy", la=HIPS, ra=(1.4, .2)))


@S("c06_danny3", "seven")
def b06_scars(F):
    c = F.set("quarry", (780, 860, 2.8), (780, 860, 2.9))
    quarry_water(F)
    F.ch(DANNY, 800, 1080, dict(face=1, expr="happy", ra=(1.6, .1), la=HIPS))
    c = F.screen(); [tag(c, 120, 260 + k * 74, lb, "ff8a5a", fade_in(F.t, tw_("c06_danny3", "seven") + k * .25), size=32) for k, lb in enumerate(("ARM - 1993", "LEG - 1994", "CHIN - 1995", "HOSPITAL x7"))]


# ================================================================ c07 adventures + Hill Kids
@S("c07_n1")
def b07_forest(F):
    dx = 1100 * F.p; c = F.set("watertower", (550 + dx, 1000, 1.3))
    ride(F, DANNY, 800 + dx, 1150, .9, 1, "happy", tilt=-.08 * math.sin(F.t * 6))
    ride(F, SAM, 550 + dx, 1150, .9, 1, "happy")
    ride(F, ROSA, 300 + dx, 1150, .9, 1, "smug")
    c = F.screen(); tag(c, 300, 230, "ADVENTURE #1", "c6ff4a", fade_in(F.u, .2), size=40)


@S("c07_n1", "climbing")
def b07_tower(F):
    c = F.set("watertower", (1200, 470, 1.6), (1200, 450, 1.7))
    for k, (x, ch) in enumerate(((1000, DANNY), (1200, SAM), (1400, ROSA))):
        F.ch(ch, x, 556, dict(face=0, expr="happy", ra=(2.2, .2) if k == 0 else DOWN, hold={"ra": lambda c_, hp, a: line(c_, [(hp[0], hp[1]), (hp[0] + 20, hp[1] - 50)], C("e84a3a"), 10)} if k == 0 else None), h=250)
    c = F.screen(); tag(c, 300, 230, "ADVENTURE #2", "c6ff4a", fade_in(F.u, .2), size=40)


@S("c07_n1", "building")
def b07_raft(F):
    c = F.set("river", (1200, 820, 1.3), (1250, 840, 1.35)); river_water(F)
    sink = ramp(F.t, tw_("c07_n1", "sinking"), tw_("c07_n1", "sinking") + 1.4)
    rx = 900 + 200 * F.u; ry = 990
    for k, ch in enumerate((DANNY, SAM)): F.ch(ch, rx - 90 + k * 160, ry - 40 + sink * 120, dict(face=1 - 2 * k, expr="happy" if sink < .3 else "shock", la=(2.6, .3) if sink > .3 else DOWN, noshadow=1), h=280)
    raft(c, rx, ry, 1.0, sink)
    splash(c, rx, ry + 20, F.t, tw_("c07_n1", "sinking") + .5, .8)
    c.rectangle(0, ry + 30 + sink * 40, W * 2, 600); c.set_source_rgba(.3, .55, .7, .55); c.fill()
    c = F.screen(); tag(c, 300, 230, "ADVENTURE #3", "c6ff4a", fade_in(F.u, .2), size=40)


@S("c07_n2")
def b07_hill(F):
    c = F.set("skatehill", (1500, 760, 1.15), (1520, 760, 1.2))
    for k, x in enumerate((1550, 1950, 2200)): skater(F, extra(80 + k, 380), x, YF, -1, "smug", 0) if k == 1 else F.ch(extra(80 + k, 380), x, YF, dict(face=-1, expr="smug", la=CROSS, ra=CROSS))
    F.ch(BROCK, 1780, YF, dict(face=-1, expr="smug", la=CROSS, ra=CROSS))
    c = F.screen(); tag(c, 300, 230, "THE HILL KIDS", "ff5a5a", fade_in(F.u, .2), size=48)


@S("c07_n2", "brock,")
def b07_brock(F):
    c = F.set("skatehill", cu(1780, YF, 2.4, 405), cu(1780, YF, 2.55, 405))
    F.ch(BROCK, 1780, YF, dict(face=-1, expr="smug", la=CROSS, ra=CROSS))
    c = F.screen(); name_card(c, 80, 60, "BROCK, 16", "leader of the Hill Kids", "ff5a5a", fade_in(F.u, .1) * (1 - ramp(F.u, 2.2, 2.6)))


@S("c07_brock1")
def b07_brock1(F):
    c = F.set("skatehill", (1350, YF - 250, 1.6), (1350, YF - 250, 1.7))
    F.ch(BROCK, 1650, YF, dict(face=-1, expr="angry", ra=(1.6, .2)))
    F.ch(DANNY, 1150, YF, dict(face=1, expr="angry", la=HIPS, ra=HIPS))
    F.ch(SAM, 900, YF, dict(face=1, expr="worried"))


@S("c07_n3")
def b07_challenge(F):
    c = F.set("skatehill", cu(1300, YF, 2.3, 355), cu(1300, YF, 2.45, 355))
    F.ch(DANNY, 1300, YF, dict(face=1, expr="determined", ra=(1.7, .1)))
    c = F.screen(); tag(c, 1550, 300, "CHALLENGE!", "ffd24a", fade_in(F.t, tw_("c07_n3", "challenges")), size=48)


@S("c07_n3", "down")
def b07_deadmans(F):
    c = F.set("deadmans", (1200, 680, 1.0), (1200, 680, 1.05))
    c = F.screen()
    if F.t > tw_("c07_n3", "winner"): big_word(c, 1300, 260, "WINNER TAKES THE PARK", "ffd24a", fade_in(F.t, tw_("c07_n3", "winner")), size=60)


@S("c07_n4")
def b07_crowd(F):
    c = F.set("deadmans", (1550, 640, 1.2), (1580, 640, 1.25))
    for k, x in enumerate(range(1150, 2000, 120)):
        if x == 1510: F.ch(ROSA, x, 345 + x * SLOPE - 70, dict(face=0, expr="worried", la=(2.4, .3)), h=345); continue
        F.ch(extra(100 + k, 330), x, 345 + x * SLOPE - 70, dict(face=0, expr="happy", la=(2.6, .3) if k % 2 else DOWN, bob=-abs(math.sin(F.t * 6 + k)) * 8), h=330)
    c = F.screen(); tag(c, 300, 230, "EVEN ROSA", "ff7ac8", fade_in(F.t, tw_("c07_n4", "even")), size=44)


@S("c07_n4", "danny")
def b07_race(F):
    x0 = 300 + 1300 * F.p; c = F.set("deadmans", (x0 + 150, road_dm(x0 + 150) - 260, 1.4))
    skater(F, DANNY, x0 + 300, road_dm(x0 + 300), 1, "determined")
    skater(F, BROCK, x0 - 80, road_dm(x0 - 80), 1, "angry")
    c = F.screen(); tag(c, 300, 230, "DANNY LEADS", "c6ff4a", fade_in(F.u, .2), size=44)


@S("c07_n4", "until")
def b07_wheel(F):
    c = F.dark((.12, .12, .14))
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C("8ac0e8")); g.add_color_stop_rgb(1, *C("4a4a52")); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    br = ramp(F.u, .3, .6)
    skateboard(c, W / 2, 620, 3.0, -.05, "e84a3a")
    c.new_path(); c.arc(W / 2 + 240 + 400 * br, 700 + 200 * br, 36, 0, 7); fill(c, C("f0e0a0"))
    if br > 0: big_word(c, W / 2, 260, "CRACK!", "ff5a5a", fade_in(F.u, .35), size=110)


@S("c07_n4", "he")
def b07_bush(F):
    c = F.set("deadmans", (2050, 1000, 1.7), (2050, 1000, 1.75))
    q = ramp(F.u, 0, .9); x = 1800 + 330 * q; y = road_dm(1800) + (road_dm(2130) - 220 - road_dm(1800)) * q - 260 * math.sin(math.pi * q)
    if q < 1: F.ch(DANNY, x, y, dict(face=1, expr="shock", la=(2.8, .4), ra=(2.8, -.4), rot=(1.5 * q, (x, y - 180)), noshadow=1))
    bush(c, 2150, road_dm(2150) - 60, 1.6)
    if q >= 1:
        for k in range(2): line(c, [(2120 + k * 60, road_dm(2150) - 200), (2140 + k * 60, road_dm(2150) - 310)], C("e8e4dc"), 22)   # legs sticking out
    c = F.screen()
    if F.t > tw_("c07_n4", "laughs."): tag(c, 300, 230, "BROCK LAUGHS", "ff5a5a", fade_in(F.t, tw_("c07_n4", "laughs.")), size=44)


@S("c07_n4", "but")
def b07_rematch(F):
    c = F.set("deadmans", (1700, road_dm(1700) - 260, 2.0), (1700, road_dm(1700) - 260, 2.15))
    F.ch(DANNY, 1700, road_dm(1700), dict(face=1, expr="happy", mouth="grin", ra=(2.6, -.2)), h=355)
    for k in range(3): c.new_path(); c.arc(1660 + k * 20, road_dm(1700) - 290 + k * 30, 6, 0, 7); fill(c, C("d83a3a"))
    c = F.screen()
    if F.t > tw_("c07_n4", "rematch."): big_word(c, 1450, 260, "REMATCH!", "ffd24a", fade_in(F.t, tw_("c07_n4", "rematch.")), size=90)


@S("c07_n5")
def b07_know(F):
    c = F.set("deadmans", cu(1500, road_dm(1500), 2.5, 360), cu(1500, road_dm(1500), 2.7, 360))
    F.ch(SAM, 1500, road_dm(1500), dict(face=1, expr="worried", look=(.8, .1)))
    c = F.screen()
    if F.t > tw_("c07_n5", "something"): big_word(c, W / 2, 230, "SOMETHING HAPPENED.", "ffffff", fade_in(F.t, tw_("c07_n5", "something")), size=70)


# ================================================================ c08 Rosa runs the school
@S("c08_n1")
def b08_rosa_wide(F):
    c = F.set("hallway", (1200, 780, 1.2), (1250, 780, 1.25))
    walker(F, ROSA, 600, 1300, YF, expr="smug")
    fanclub(F, [300, 420], YF)
    c = F.screen(); ticks(c, F, "c08_n1", [("president.", "CLASS PRESIDENT"), ("play.", "STAR OF THE PLAY"), ("volleyball", "VOLLEYBALL CAPTAIN")], x=1350, y=260)


@S("c08_n1", "she")
def b08_radio(F):
    c = F.set("radio", (1200, 820, 1.4), (1200, 820, 1.5))
    F.ch(ROSA, 1200, YF, dict(face=0, expr="happy", ra_to=(1300, 860)))
    line(c, [(1300, 900), (1300, YF)], C("3a3a44"), 9); line(c, [(1240, YF), (1360, YF)], C("3a3a44"), 9); mic(c, 1300, 820, 1.2)
    c = F.screen(); tag(c, 300, 230, "EVERY MORNING 8:00", "4ad0c8", fade_in(F.u, .3), size=40)


@S("c08_n2")
def b08_phone(F):
    c = F.set("class96", (1200, YF - 230, 1.9), (1200, YF - 230, 2.0))
    F.ch(SAM, 1080, YF, dict(face=1, expr="smug", ra=(1.3, 1.1), hold={"ra": lambda c_, hp, a: phone_hand(c_, hp, 1.2)}))
    F.ch(ROSA, 1350, YF, dict(face=-1, expr="shock", look=(-1, .4)))
    c = F.screen(); tag(c, 300, 230, "SECRET WEAPON: 2026", "9ae8ff", fade_in(F.t, tw_("c08_n2", "weapon.")), size=40)


@S("c08_n2", "by", 1)
def b08_dance_school(F):
    c = F.set("gym", (1200, 820, 1.2), (1200, 820, 1.25))
    for k, x in enumerate(range(400, 2100, 190)):
        ph = F.t * 4 + (k % 2) * .5; arm = (2.4 + .4 * math.sin(ph), .3); legs = (.25 * math.sin(ph), 0)
        ch = ROSA if x == 1160 else extra(120 + k, 340)
        F.ch(ch, x, YF, dict(face=0, expr="happy", la=arm, ra=(2.4 + .4 * math.sin(ph + 3), -.3), ll=legs, rl=(-legs[0], 0), bob=-abs(math.sin(ph)) * 14))
    c = F.screen(); stamp(c, "FRIDAY", 1, "ff7ac8")


@S("c08_n2", "by", 2)
def b08_dance_town(F):
    c = F.set("town96", (1200, 760, 1.05), (1200, 760, 1.1))
    for k, x in enumerate(range(250, 2300, 210)):
        ph = F.t * 4 + (k % 3) * .4
        F.ch(extra(140 + k, 330 + (k % 3) * 25), x, 1000, dict(face=0, expr="happy", la=(2.4 + .4 * math.sin(ph), .3), ra=(2.4 + .4 * math.sin(ph + 3), -.3), bob=-abs(math.sin(ph)) * 12))
    c = F.screen(); stamp(c, "MONDAY", 1, "ff7ac8")


@S("c08_n2", "even")
def b08_principal(F):
    c = F.set("gym", cu(1200, YF, 2.2, 395), cu(1200, YF, 2.35, 395))
    ph = F.t * 4
    F.ch(PRINCIPAL, 1200, YF, dict(face=0, expr="happy", la=(2.4 + .4 * math.sin(ph), .3), ra=(2.4 + .4 * math.sin(ph + 3), -.3), bob=-abs(math.sin(ph)) * 14))
    c = F.screen(); tag(c, 1450, 300, "EVEN THE PRINCIPAL", "ffd24a", fade_in(F.u, .2), size=40)


@S("c08_rosa2")
def b08_rosa2(F):
    c = F.set("hallway", cu(1300, YF, 2.4, 345), cu(1300, YF, 2.55, 345))
    F.ch(ROSA, 1300, YF, dict(face=-1, expr="smug", la=HIPS))


@S("c08_sam3")
def b08_sam3(F):
    c = F.set("hallway", cu(1050, YF, 2.4), cu(1050, YF, 2.55))
    F.ch(SAM, 1050, YF, dict(face=1, expr="smug", la=POCKET, ra=POCKET))
    c = F.screen()
    if F.t > tw_("c08_sam3", "future."): big_word(c, 1450, 260, "FROM THE FUTURE.", "9ae8ff", fade_in(F.t, tw_("c08_sam3", "future.")), size=60)


@S("c08_n3")
def b08_three(F):
    c = F.set("watertower", (1200, 980, 1.4), (1200, 960, 1.5))
    for k, (x, ch, p) in enumerate(((950, DANNY, dict(la=(2.6, .3))), (1200, SAM, {}), (1450, ROSA, dict(la=HIPS)))):
        q = dict(face=0, expr="happy"); q.update(p); F.ch(ch, x, 1150, q)
    c = F.screen()
    ticks(c, F, "c08_n3", [("wild", "THE WILD BOY"), ("popular", "THE POPULAR GIRL"), ("spaceship", "THE NEW KID")], x=200, y=260)
    if F.t > tw_("c08_n3", "valley"): big_word(c, W / 2, 900 - 130, "THE VALLEY THREE", "ffd24a", fade_in(F.t, tw_("c08_n3", "valley")), size=80)
