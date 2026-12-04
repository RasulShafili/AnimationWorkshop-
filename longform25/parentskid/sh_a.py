"""parentskid c01–c04: cold open (bike race vs the dam), 2026 boring dad, the attic capsule + tape, waking up in 1996."""
from tpl import *
from fcast import *
YF = 1120


def leg_ik(hip, ft, th, sh_, f):
    """(a1, kb) for _leg so the foot lands on ft; knee bends forward (toward facing f)"""
    d = f or 1; dx, dy = (ft[0] - hip[0]) * d, ft[1] - hip[1]
    L = clamp(math.hypot(dx, dy), abs(th - sh_) + 1e-3, th + sh_ - 1e-3)
    base = math.atan2(dx, dy); k = math.acos(clamp((th * th + L * L - sh_ * sh_) / (2 * th * L), -1, 1))
    a1 = base + k                                           # knee in front of the hip-foot line
    kx, ky = math.sin(a1) * th, math.cos(a1) * th
    a2 = math.atan2(dx - kx, dy - ky); return a1, a1 - a2


def ride(F_, ch, x, y, s=1., f=1, expr="happy", look=None, lean=.3, tilt=0., ra=None, la=None, speed=1., p_extra=None):
    """bike + rider ON it (owner 2026-12-04: riders sat inside the bike): hips on the saddle, hands on the bar, feet on the pedals.
    ra/la given = that hand leaves the bar (wave/shout)."""
    ped = F_.t * 9 * speed; c = F_.c; h = 300 * s
    bike(c, x, y, s, f, None, F_.t, tilt, ped)
    c.save(); c.translate(x, y); c.rotate(tilt * f); c.translate(-x, -y)
    L = lambda lx, ly: (x + f * lx * s, y + ly * s)                       # bike-local → world
    hip = L(-25, -140); ry = hip[1] + .2 * h                               # draw_char sit: hip = y - .2 h
    th, sh_ = .19 * h, .185 * h; cx, cy = L(-10, -50)
    feet = [(cx + f * math.cos(ped + k * math.pi) * 22 * s, cy + math.sin(ped + k * math.pi) * 22 * s) for k in (0, 1)]
    p = dict(face=f, sit=1, ll=leg_ik(hip, feet[1], th, sh_, f), rl=leg_ik(hip, feet[0], th, sh_, f), lean=lean * f, expr=expr, noshadow=1,
             la_to=L(34, -150), ra_to=L(30, -152))
    if ra: p.pop("ra_to"); p["ra"] = ra
    if la: p.pop("la_to"); p["la"] = la
    if look: p["look"] = look
    if p_extra: p.update(p_extra)
    r = F_.ch(ch, hip[0], ry, p, h); c.restore(); return r


def road_y(x): return 1000 + (x / 2400) * 100 - 60 * math.sin(x / 2400 * math.pi)     # hill_night road surface (approx)


# ================================================================ c01 cold open
@shot(None, 0, 0.)
def a01_dam(F):
    c = F.set("dam_night", (1200, 700, 1.0), (1200, 680, 1.08)); shake(F, 6)
    pts = [(1180, 260), (1230, 420), (1170, 560), (1260, 720), (1210, 900), (1290, 1120)]
    n = 2 + int(4 * ramp(F.u, .2, 2.2)); line(c, pts[:n], C("0a0c10"), 18); line(c, [(x + 6, y) for x, y in pts[:n]], (.5, .55, .6, .6), 4)
    for k in range(1, n):                                          # side cracks branch off as it grows
        x, y = pts[k]; line(c, [(x, y), (x - 60 - 20 * k, y + 30), (x - 110 - 20 * k, y + 20)], C("0a0c10"), 6)
    jets(c, pts[1:n], F.t, .5 + .5 * ramp(F.u, .4, 2.0))
    mist(c, 1230, 1150, 900, 140, F.t, .3)
    c.rectangle(0, 1150, W * 2, 300); c.set_source_rgba(.1, .16, .22, .6); c.fill()
    c = F.screen(); stamp(c, "1996 - MIDNIGHT", fade_in(F.u, .2)); rain_fx(c, F.t)


@S("c01_n1", "you")
def a01_ride_wide(F):
    dx = 1300 * F.p; c = F.set("hill_night", (520 + dx, 900, 1.6))
    ride(F, DANNY, 700 + dx, 1050, 1.0, 1, "happy")
    ride(F, SAM, 330 + dx, 1030, 1.0, 1, "shock")
    c = F.screen(); rain_fx(c, F.t)
    tag(c, 1450, 200, "60 KM/H", "ffd24a", fade_in(F.u, .5), size=46)


@S("c01_n1", "behind")
def a01_danny_scream(F):
    c = F.set("hill_night", (1150, 860, 2.2), (1170, 860, 2.35))
    x = 1150 + 30 * math.sin(F.t * 3)
    ride(F, DANNY, x, 1040, 1.15, 1, "happy", p_extra=dict(mouth="grin"))
    c = F.screen(); rain_fx(c, F.t); tag(c, 1400, 260, "SCREAMING WITH JOY", "c6ff4a", fade_in(F.u, .3), size=36)


@S("c01_n2")
def a01_dam_behind(F):
    c = F.set("dam_night", (1200, 760, 1.25), (1220, 760, 1.32)); shake(F, 10)
    pts = [(1180, 260), (1230, 420), (1170, 560), (1260, 720), (1210, 900), (1290, 1120)]
    line(c, pts, C("0a0c10"), 24); line(c, [(x + 7, y) for x, y in pts], (.5, .55, .6, .6), 4)
    for k in range(1, 6):
        x, y = pts[k]; line(c, [(x, y), (x + 90 + 20 * k, y - 20), (x + 150, y + 15)], C("0a0c10"), 7); line(c, [(x, y), (x - 80, y + 35)], C("0a0c10"), 6)
    jets(c, pts[1:], F.t, 1.2); mist(c, 1250, 1130, 1000, 160, F.t, .4)
    concrete_chunks(c, 1240, 700, F.t, F.t - F.u + .4, 6, 4)
    c = F.screen(); rain_fx(c, F.t); tag(c, 300, 260, "THE OLD DAM", "ff5a5a", fade_in(F.u, .2), size=40)


@S("c01_n2", "front")
def a01_town_asleep(F):
    c = F.set("town_night", (1200, 760, 1.0), (1150, 760, 1.08))
    c = F.screen(); rain_fx(c, F.t)
    tag(c, 1400, 220, "WHOLE TOWN ASLEEP", "9ae8ff", fade_in(F.u, .3), size=40)


@S("c01_n2", "boy")
def a01_father(F):
    c = F.set("hill_night", (1000, 860, 1.9), (1000, 860, 2.05))
    ride(F, DANNY, 1150, 1040, 1.1, 1, "happy")
    ride(F, SAM, 760, 1030, 1.1, 1, "shock", look=(1, -.2))
    c = F.screen(); rain_fx(c, F.t)
    if F.t > tw_("c01_n2", "father."): big_word(c, 1450, 260, "YOUR FATHER.", "ffd24a", fade_in(F.t, tw_("c01_n2", "father.")), size=80)


@S("c01_danny1")
def a01_danny1(F):
    c = F.set("hill_night", cu(1150, 1040, 2.6, 300), cu(1160, 1040, 2.7, 300))
    ride(F, DANNY, 1150, 1040, 1.0, 1, "determined", look=(-1, 0), la=(-1.6, .6))
    c = F.screen(); rain_fx(c, F.t)
    name_card(c, 80, 60, "DANNY, 14", "your dad. the craziest kid in town.", "ff6a4a", fade_in(F.u, .1) * (1 - ramp(F.u, 2.6, 3.0)))


@S("c01_danny1", "if")
def a01_water(F):
    c = F.set("hill_night", (1200, 860, 1.1), (1250, 860, 1.15))
    flood_wave(c, -200 + 520 * F.u, 1150, 380, F.t, 1)
    ride(F, DANNY, 1500 + 120 * F.u, 1060, .9, 1, "determined")
    ride(F, SAM, 1250 + 120 * F.u, 1050, .9, 1, "shock", look=(-1, 0))
    c = F.screen(); rain_fx(c, F.t)


@S("c01_sam1")
def a01_sam1(F):
    c = F.set("hill_night", cu(1100, 1040, 2.6, 300), cu(1100, 1040, 2.75, 300))
    ride(F, SAM, 1100, 1040, 1.0, 1, "shock", look=(1, -.1))
    c = F.screen(); rain_fx(c, F.t)
    name_card(c, 80, 60, "SAM, 14", "that's you. from 2026.", "2ad0c8", fade_in(F.u, .1) * (1 - ramp(F.u, 1.6, 2.0)))


@S("c01_n3")
def a01_thirty(F):
    c = F.dark((.03, .03, .06)); w = (W - 10) / 2
    mini_scene(c, 0, 0, w, H, "deadmans", lambda cc: draw_char(cc, DANNY, 1200, 760, 355, dict(face=1, expr="happy", la=(2.6, .3), ra=(2.6, -.3), bandaid=1), F.t), (1200, 600, 2.4))
    mini_scene(c, w + 10, 0, w, H, "home26", lambda cc: draw_char(cc, DAD, 1200, 1120, 395, dict(face=0, expr="bored"), F.t), (1200, 880, 2.6))
    c.rectangle(w, 0, 10, H); fill(c, (1, 1, 1))
    big_word(c, w / 2, 170, "1996", "ffd24a", fade_in(F.u, .2), size=90); big_word(c, w + 10 + w / 2, 170, "2026", "9ae8ff", fade_in(F.u, .6), size=90)


@S("c01_n3", "and")
def a01_class(F):
    c = F.set("class96", (1200, 860, 1.6), (1220, 860, 1.68))
    sit_desk(F, ROSA, 700, YF, p=dict(expr="smug"))
    sit_desk(F, DANNY, 1200, YF, p=dict(expr="happy", la=(2.6, .3)))
    sit_desk(F, SAM, 1700, YF, p=dict(expr="shock", look=(-1, 0)))
    tint(F, (.55, .42, .25), .15)
    c = F.screen(); tag(c, 1550, 220, "SAME CLASS", "c6ff4a", fade_in(F.u, .3), size=44)


@S("c01_n3", "how")
def a01_title(F):
    c = F.set("attic", (1200, 760, 1.25), (1200, 760, 1.4))
    capsule(c, 1200, YF, 1.0, open_=1.)
    glow(c, 1200, 900, 400, "ffd24a", .25 + .1 * math.sin(F.t * 4))
    c = F.screen(); big_word(c, W / 2, 200, "YOUR PARENTS' CLASSMATE?", "ffd24a", fade_in(F.u, .3), size=86)


# ================================================================ c02 2026
@S("c02_n1")
def a02_home(F):
    c = F.set("home26", (1200, 760, 1.0), (1200, 760, 1.06))
    F.ch(DAD, 1500, YF, dict(face=-1, expr="bored", la=CROSS, ra=CROSS))
    F.ch(SAM, 800, YF, dict(face=1, expr="bored", ra=(1.0, 1.3), hold={"ra": lambda c_, hp, a: phone_hand(c_, hp, 1.1)}))
    c = F.screen(); stamp(c, "2026", fade_in(F.u, .2), "9ae8ff")


@S("c02_n1", "your", 1)
def a02_sam_name(F):
    c = F.set("home26", cu(900, YF, 2.4), cu(900, YF, 2.55))
    F.ch(SAM, 900, YF, dict(face=1, expr="bored", ra=(1.0, 1.3), hold={"ra": lambda c_, hp, a: phone_hand(c_, hp, 1.1)}))
    c = F.screen(); name_card(c, 80, 60, "SAM, 14", "that's you", "2ad0c8", fade_in(F.u, .1) * (1 - ramp(F.u, 1.8, 2.2)))


@S("c02_n1", "when")
def a02_when(F):
    c = F.set("home26", cu(1450, YF, 2.3, 395), cu(1450, YF, 2.45, 395))
    F.ch(DAD, 1450, YF, dict(face=-1, expr="bored", la=CROSS, ra=(1.5, .3)))
    c = F.screen(); big_word(c, 640, 260, "\"WHEN I WAS YOUR AGE...\"", "ffffff", fade_in(F.u, .1), size=64)


@S("c02_dad1")
def a02_dad1(F):
    c = F.set("home26", cu(1400, YF, 2.2, 395), cu(1400, YF, 2.35, 395))
    F.ch(DAD, 1400, YF, dict(face=-1, expr="angry", la=CROSS, ra=(1.6, .25)))
    c = F.screen()
    name_card(c, 80, 60, "DAD", "44. accountant. never late.", "aab0ba", fade_in(F.u, .1) * (1 - ramp(F.u, 2.2, 2.6)))
    ticks(c, F, "c02_dad1", [("homework,", "HOMEWORK"), ("bed", "BED AT 9"), ("trouble.", "NEVER IN TROUBLE")], x=300, y=330)


@S("c02_dad1", "phone.")
def a02_phone(F):
    c = F.set("home26", (1150, YF - 200, 1.6), (1150, YF - 200, 1.7))
    F.ch(DAD, 1450, YF, dict(face=-1, expr="angry", ra=(1.5, .1)))
    F.ch(SAM, 900, YF, dict(face=1, expr="sad", ra=(1.2, .6), hold={"ra": lambda c_, hp, a: phone_hand(c_, hp, 1.1)}))
    c = F.screen()
    if F.t > tw_("c02_dad1", "now."): big_word(c, W / 2, 230, "NOW.", "ff5a5a", fade_in(F.t, tw_("c02_dad1", "now.")), size=110)


@S("c02_n2")
def a02_accountant(F):
    c = F.set("home26", (700, 760, 1.5), (760, 760, 1.6))
    table_between(F, 930, 1330, YF, 395, "e8e8ec")
    sit_side(F, DAD, 780, YF, 1, hands_on=930, p=dict(expr="bored"))
    ty = table_top_y(YF, 395)
    for k in range(5): c.new_path(); rrect(c, 1020, ty - 14 - k * 12, 200, 12, 3); fill(c, C(["f4f4f0", "dcdce0"][k % 2]))
    c.new_path(); rrect(c, 1240, ty - 40, 60, 40, 6); fill(c, C("3a3e48"))
    c = F.screen(); ticks(c, F, "c02_n2", [("accountant.", "ACCOUNTANT"), ("sweater", "SAME GREY SWEATER")], x=1300, y=260)


@S("c02_n2", "thinks")
def a02_rules(F):
    c = F.dark((.08, .09, .12))
    skateboard(c, 640, 560, 1.6); rollerc = [(1150, 700), (1300, 420), (1450, 650), (1600, 380), (1750, 700)]
    line(c, rollerc, C("e84a3a"), 16); [line(c, [(x, y), (x, 820)], C("8a8e98"), 6) for x, y in rollerc]
    for x, w_ in ((640, "skateboards"), (1450, "illegal.")):
        t0 = tw_("c02_n2", w_)
        if F.t > t0: a = fade_in(F.t, t0); line(c, [(x - 230, 360), (x + 230, 780)], (1, .25, .25, a), 26); line(c, [(x + 230, 360), (x - 230, 780)], (1, .25, .25, a), 26)
    tag(c, 460, 900, "DANGEROUS", "ff5a5a", fade_in(F.t, tw_("c02_n2", "dangerous,")), size=40); tag(c, 1320, 900, "ILLEGAL", "ff5a5a", fade_in(F.t, tw_("c02_n2", "illegal.")), size=40)


@S("c02_n2", "you")
def a02_forty(F):
    c = F.set("home26", cu(1200, YF, 2.0, 395), cu(1200, YF, 2.2, 395))
    F.ch(DAD, 1200, YF, dict(face=0, expr="bored"))
    c = F.screen(); tag(c, 1450, 300, "BORN 40 YEARS OLD?", "ffd24a", fade_in(F.u, .4), size=44)


@S("c02_sam2")
def a02_sam2(F):
    c = F.set("home26", cu(900, YF, 2.4), cu(900, YF, 2.6)); shake(F, 4, 0, .6)
    F.ch(SAM, 900, YF, dict(face=1, expr="angry", la=(.4, .3), ra=(2.4, .2)))
    c = F.screen(); big_word(c, 1450, 260, "NEVER A KID!", "ff5a5a", fade_in(F.u, .2), size=80)


@S("c02_sam2", "you've")
def a02_dad_hurt(F):
    c = F.set("home26", cu(1450, YF, 2.4, 395), cu(1450, YF, 2.55, 395))
    F.ch(DAD, 1450, YF, dict(face=-1, expr="sad", la=CROSS, ra=CROSS, look=(-1, .3)))


@S("c02_n3")
def a02_slam(F):
    c = F.set("hallway", (1200, 760, 1.3), (1200, 760, 1.35)); shake(F, 14, .3, .7)
    walker(F, SAM, 900, 1500, YF, run=True, expr="angry", t1=.8)
    flash(F, .45, .15, (1, .95, .8))
    c = F.screen(); big_word(c, 1500, 300, "SLAM!", "ffffff", fade_in(F.u, .35) * (1 - ramp(F.u, 1.2, 1.6)), size=110)


@S("c02_n3", "attic,")
def a02_ladder(F):
    c = F.set("attic", (1200, 760, 1.15), (1200, 760, 1.2))
    c.rectangle(890, YF - 20, 220, 30); fill(c, C("2a1e18"))                          # hatch
    up = ramp(F.u, 0, 1.4); F.ch(SAM, 1000, YF + 260 * (1 - up), dict(face=1, expr="sad", la=(2.4, .3), ra=(2.6, -.2)))
    c.rectangle(830, YF + 10, 400, 300); fill(c, C("3a2a22"))
    c = F.screen(); tag(c, 1400, 230, "DAD NEVER COMES HERE", "ffd24a", fade_in(F.u, .6), size=38)


# ================================================================ c03 the capsule
@S("c03_n1")
def a03_box(F):
    c = F.set("attic", (1500, 820, 1.6), (1450, 820, 1.75))
    capsule(c, 1500, YF, 1.0, open_=0.)
    F.ch(SAM, 1150, YF, dict(face=1, expr="raised", kneel=1, look=(1, .4)))
    c = F.screen(); tag(c, 1550, 250, "TIME CAPSULE - CLASS OF '96", "ffd24a", fade_in(F.t, tw_("c03_n1", "school")), size=36)


@S("c03_n1", "inside,")
def a03_open(F):
    c = F.set("attic", (1500, 880, 2.0), (1500, 880, 2.1))
    capsule(c, 1500, YF, 1.0, open_=ramp(F.u, 0, .8))
    F.ch(SAM, 1180, YF, dict(face=1, expr="shock", kneel=1, la_to=(1320, 990), ra_to=(1320, 990)))


@S("c03_n1", "broken")
def a03_items(F):
    c = F.dark((.18, .13, .1))
    glow(c, W / 2, H / 2, 700, "ffb060", .2)
    items = [("skateboard,", lambda: skateboard(c, 420, 620, 1.4, -.1, broken=True)),
             ("photo", lambda: (c.rectangle(760, 420, 360, 280), fill(c, C("f4f0e4")), c.rectangle(780, 440, 320, 220), fill(c, C("7a6a4a")),
                                [(c.new_path(), c.arc(850 + k * 90, 540, 34, 0, 7), fill(c, C("1a1a1e")), c.new_path(), c.arc(840 + k * 90, 535, 8, 0, 7), fill(c, (1, 1, 1))) for k in range(3)],
                                [(c.new_path(), c.arc(800 + (k * 47) % 300, 600 + (k * 13) % 50, 14, 0, 7), fill(c, C("5a4030"))) for k in range(14)])),
             ("walkman,", lambda: walkman(c, 1350, 580, 1.4)), ("cassette", lambda: cassette(c, 1650, 580, 1.2))]
    for w_, fn in items:
        t0 = tw_("c03_n1", w_)
        if F.t > t0 - .1: c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(fade_in(F.t, t0 - .1))
    if F.t > tw_("c03_n1", "mud,"): tag(c, 780, 780, "THREE KIDS. COVERED IN MUD.", "c6ff4a", fade_in(F.t, tw_("c03_n1", "mud,")), size=30)


@S("c03_n2")
def a03_label(F):
    c = F.dark((.12, .09, .07))
    cassette(c, W / 2, 520, 4.2 * (1 + .04 * F.p), "")
    font(c, 64, False); s1 = "For Sam."; text(c, s1, 600, 350, C("1a1a1a"))
    if F.t > tw_("c03_n2", "play"):
        q = fade_in(F.t, tw_("c03_n2", "play")); c.push_group(); font(c, 40, False); text(c, "Play me when you think he's boring.", 560, 420, C("1a1a1a")); c.pop_group_to_source(); c.paint_with_alpha(q)


@S("c03_n3")
def a03_name(F):
    c = F.set("attic", cu(1200, YF, 2.6), cu(1200, YF, 2.8))
    F.ch(SAM, 1200, YF, dict(face=0, expr="shock", la_to=(1150, 905), ra_to=(1250, 905)))
    cassette(c, 1200, 900, .45)
    c = F.screen(); tag(c, 1450, 300, "30 YEARS OLD", "ffd24a", fade_in(F.t, tw_("c03_n3", "thirty")), size=40)


@S("c03_n3", "you", 1)
def a03_play(F):
    c = F.set("attic", cu(1200, YF, 2.4), cu(1200, YF, 2.55))
    F.ch(SAM, 1200, YF, dict(face=1, expr="worried", kneel=1, phones=1, ra=(1.4, 1.2), hold={"ra": lambda c_, hp, a: walkman(c_, hp[0] + 10, hp[1], .35, F.u > 1.2)}))
    c = F.screen()
    if F.t > tw_("c03_n3", "play."): tag(c, 1450, 300, "PLAY >", "5aff8a", fade_in(F.t, tw_("c03_n3", "play.")), size=44)


@S("c03_n3", "boy")
def a03_voice(F):
    c = F.dark((.04, .04, .07))
    for k in range(40):
        a = .5 + .5 * math.sin(F.t * 11 + k * .7) * math.sin(F.t * 3 + k); hh = 30 + 300 * a
        c.new_path(); rrect(c, 360 + k * 30, 540 - hh / 2, 18, hh, 9); fill(c, C("e8a030"))
    if F.t > tw_("c03_n3", "voice"): big_word(c, W / 2, 250, "THAT'S YOUR VOICE.", "ffffff", fade_in(F.t, tw_("c03_n3", "voice")), size=70)
    if F.t > tw_("c03_n3", "see"): big_word(c, W / 2, 880, "\"SEE YOU IN '96\"", "ffd24a", fade_in(F.t, tw_("c03_n3", "see")), size=80)


@S("c03_n3", "attic")
def a03_spin(F):
    c = F.set("attic", (1200, 760, 1.3 + .6 * F.p))
    c.translate(1200, 760); c.rotate(F.u * F.u * 1.4); c.translate(-1200, -760)
    F.ch(SAM, 1200, YF, dict(face=0, expr="shock", phones=1, la=(2.6, .3), ra=(2.6, -.3)))
    fade = ramp(F.u, F.D * .5, F.D * .95)
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(0, 0, 0, fade), c_.fill()))


# ================================================================ c04 1996
@S("c04_n1")
def a04_wake(F):
    c = F.set("field", (1200, 900, 1.6), (1200, 880, 1.7))
    up = ramp(F.u, .6, 2.0)
    lying_head_right(F, SAM, 1300, 1060, dict(expr="tired" if F.u < .8 else "shock")) if up < .3 else F.ch(SAM, 1200, 1060, dict(face=0, expr="shock", kneel=1, look=(.8, -.2)))
    c = F.screen(); stamp(c, "???", fade_in(F.u, .2), "ffd24a")
    a = 1 - ramp(F.u, 0, .8); F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(0, 0, 0, a), c_.fill()))


@S("c04_n1", "football")
def a04_field(F):
    c = F.set("field", (1200, 700, 1.0), (1250, 700, 1.05))
    F.ch(SAM, 1300, 1060, dict(face=0, expr="shock"), h=260)
    for k in range(3): boxy_car(c, 130 + k * 200, 860, .32, 1, ["b8a070", "8a3a3a", "3a5a8a"][k])
    c = F.screen(); tag(c, 1450, 220, "YOUR SCHOOL", "c6ff4a", fade_in(F.t, tw_("c04_n1", "school.")), size=40)


@S("c04_n1", "gym")
def a04_school(F):
    c = F.set("school_gate", (1200, 760, 1.05), (1200, 760, 1.1))
    boxy_car(c, 500, 1150, .9, 1, "b8a070"); boxy_car(c, 1900, 1180, .9, -1, "6a8a5a")
    for k, x in enumerate((900, 1150, 1450)): F.ch(extra(40 + k, 330), x, 1000, dict(face=[-1, 1, 0][k], expr="neutral"), h=320)
    c = F.screen()
    ticks(c, F, "c04_n1", [("new,", "BRAND NEW GYM"), ("boxy,", "BOXY CARS"), ("haircut.", "SAME HAIRCUT")], x=1400, y=230)


@S("c04_n2")
def a04_phone(F):
    c = F.dark((.16, .17, .22)); glow(c, W / 2, 540, 600, "9ae8ff", .15)
    phone26(c, W / 2, 540, 1.7, 63, "No signal|No internet")
    big_word(c, 400, 300, "NO SIGNAL", "ff5a5a", fade_in(F.u, .1), size=60)
    if F.t > tw_("c04_n2", "internet."): big_word(c, 1520, 300, "NO INTERNET", "ff5a5a", fade_in(F.t, tw_("c04_n2", "internet.")), size=60)


@S("c04_n2", "burger")
def a04_burger(F):
    c = F.set("town96", (1650, 760, 1.45), (1650, 760, 1.55))
    F.ch(extra(9, 380), 1760, 900, dict(face=-1, expr="raised"), h=380)
    F.ch(SAM, 1450, YF, dict(face=1, expr="happy", ra=(1.5, .3), hold={"ra": lambda c_, hp, a: phone_hand(c_, hp, 1.1)}))
    c = F.screen(); tag(c, 300, 260, "$1", "ffd24a", fade_in(F.u, .2), size=60)
    if F.t > tw_("c04_n2", "rock."): big_word(c, 650, 420, "A ROCK?!", "ffffff", fade_in(F.t, tw_("c04_n2", "rock.")), size=70)


@S("c04_n2", "newspaper")
def a04_paper(F):
    c = F.dark((.08, .07, .06))
    newspaper(c, W / 2, 560 - 20 * F.p, 1.3, "SEPT 16, 1996", "VALLEY DAILY")
    big_word(c, 420, 560, "1996?!", "ffd24a", fade_in(F.t, tw_("c04_n2", "september")), size=90)


@S("c04_n3")
def a04_teacher(F):
    c = F.set("hallway", (1200, 800, 1.5), (1300, 800, 1.55))
    walker(F, TEACHER, 1300, 1550, YF, expr="angry", ra_to=None)
    F.ch(SAM, 1150 + 250 * clamp(F.u / F.D), YF, dict(face=-1, expr="shock", lean=.15, la=(2.0, .2)))
    c = F.screen(); tag(c, 300, 260, "\"YOU'RE LATE.\"", "ff5a5a", fade_in(F.t, tw_("c04_n3", "late.")), size=44)


@S("c04_n3", "pushes")
def a04_door(F):
    c = F.set("hallway", cu(1200, YF, 1.9), cu(1200, YF, 2.0))
    c.rectangle(1100, 600, 200, 520); fill(c, C("8a5a32")); _ = None
    font(c, 40); text(c, "9B", 1170, 680, C("f4f0e4"))
    walker(F, SAM, 1000, 1180, YF, expr="worried", t1=F.D * .7)
    c = F.screen(); tag(c, 1450, 260, "CLASS 9B", "c6ff4a", fade_in(F.u, .3), size=44)
