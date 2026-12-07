"""asleep c01–c03: cold open (sleeping world, Dad's plane, Leo running at 3%, someone else awake) → 7:02 PM at home → the headphones.
Story clock: cold open ≈ 9:10 PM; c02 starts ≈ 7:00 PM. Night everywhere."""
from kit import *
from slib import rewind


def night(F_, a=.22): tint(F_, (.05, .08, .2), a)


# ---------------------------------------------------------------- local helpers (fix round 1)
def _w(g, pt):
    """geo()/draw_char points are in the un-leaned frame: rotate them around the hip by the lean"""
    (px, py), (ox, oy), a = pt, g["hip"], g["lean"]
    dx, dy = px - ox, py - oy
    return ox + dx * math.cos(a) - dy * math.sin(a), oy + dx * math.sin(a) + dy * math.cos(a)


def _bench(c, x, y, h, w=None, col="6a4a3a"):
    """park bench seen from the side-ish: seat top at y - .2 h (= hip height of a side-view sitter)"""
    w = w or .55 * h; st = y - .2 * h
    for lx in (x - w / 2 + .03 * h, x + w / 2 - .06 * h): c.rectangle(lx, st + .03 * h, .03 * h, .17 * h); fill(c, mix(C(col), (0, 0, 0), .35))
    c.new_path(); rrect(c, x - w / 2, st, w, .045 * h, .015 * h); fill(c, C(col))


def _sleepers(F_, spec, y, h, seed=0):
    """spec = [(x, kind, face)]; kind: stand / lean / slump / lie / bench (side-view sit on a drawn bench)"""
    for k, (x, kind, f) in enumerate(spec):
        ch = extra(seed * 10 + k, h); z = k % 2 == 0
        if kind == "bench":
            _bench(F_.c, x - f * .04 * h, y, h)
            br = math.sin(F_.t * 1.6 + k) * .02
            r = F_.ch(ch, x, y, dict(face=f, sit=1, blink=1, expr="tired", mouth="small", tilt=(.5 + br) * f, lean=.12 * f, la=(.25, .1), ra=(.3, .15)), h)
            if z: zz(F_.c, r["head"][0] + r["R"] * .8, r["head"][1] - r["R"] * .6, F_.t, h / 360, k)
        elif kind == "slump":                                               # sat on the ground, leaning back, hands in the lap
            ff = f or 1; sleeper(F_, ch, x, y, "slump", ff, h, p=dict(lean=-.3 * ff, tilt=.55 * ff, la=(.35, .9), ra=(.45, 1.0)), z=z, seed=k)
        else: sleeper(F_, ch, x, y, kind, f, h, z=z, seed=k)


def _neck_phones(c, r, f=0, down=1., col="f4f4f6", band=True, cups=True):
    """headphones sliding from the ears (down=0) to around the neck (down=1). The band is drawn BEHIND the head
    (call with cups=False before the character), the cups after it (band=False) — the band never crosses the face."""
    hx, hy = r["head"]; R = r["R"]; q = clamp(down)
    if f == 0:
        cy = hy - R * .1 + q * R * 1.45; rad = R * (1.08 - .36 * q)
        if band: c.new_path(); c.arc(hx, cy, rad, math.pi * 1.05, math.pi * 1.95); c.set_source_rgb(*C("d8d8de")); c.set_line_width(R * .16); c.stroke()
        if cups:
            for sd in (-1, 1):
                cx = hx + sd * R * (1.02 - .3 * q); yy = hy + R * .25 + q * R * 1.2
                cw, chh = R * (.44 + .14 * q), R * (.62 - .26 * q)
                c.new_path(); rrect(c, cx - cw / 2, yy - chh / 2, cw, chh, min(cw, chh) * .4); fill(c, C(col))
                c.new_path(); rrect(c, cx - cw * .32, yy - chh * .3, cw * .64, chh * .6, min(cw, chh) * .25); fill(c, C("3a3e48"))
    else:
        cy = hy - R * .1 + q * R * 1.4; rad = R * (1.06 - .45 * q)
        if band: c.new_path(); c.arc(hx - f * R * .05, cy, rad, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*C("d8d8de")); c.set_line_width(R * .16); c.stroke()
        if cups:
            ex = hx - f * R * (.62 - .5 * q); ey = hy + R * .1 + q * R * 1.25
            if q > .5:                                       # band round the back of the neck
                a_ = (q - .5) * 2; c.new_path(); c.move_to(ex, ey - R * .1); c.curve_to(ex - f * R * .5, ey - R * .35, ex - f * R * .75, ey + R * .05, ex - f * R * .45, ey + R * .3)
                c.set_source_rgba(*C("d8d8de"), a_); c.set_line_width(R * .15); c.stroke()
            c.new_path(); ell(c, ex, ey, R * .28, R * (.36 - .1 * q)); fill(c, C(col)); c.new_path(); ell(c, ex - f * R * .04, ey, R * .16, R * (.22 - .06 * q)); fill(c, C("c8ccd4"))


def leo_n(F_, x, y=YF, p=None, h=None, down=0.):
    """Leo with headphones that never cover the face: side cups sit behind the eye; pulled down = around the neck"""
    p = dict(p or {}); f = p.get("face", 0)
    g = geo(LEO, x, y, p, h); g["head"] = _w(g, g["head"])
    _neck_phones(F_.c, g, f, down, cups=False)
    r = F_.ch(LEO, x, y, p, h); r = dict(r); r["head"] = _w(r, r["head"])
    _neck_phones(F_.c, r, f, down, band=False)
    return r


DOG_TUCK = dict(front_a=1.3, front_k=-2.2, back_a=-1.3, back_k=2.2)


def leo_go(F_, x0, x1, t0=0., t1=None, run=False, y=YF, h=None, dog=False, phones=1., yfn=None, **p):
    """local kit.leo_go: Pickle carried with his belly ON Leo's near hand, legs tucked; yfn(x) = floor height (stairs)"""
    x, d = walk_x(F_, x0, x1, t0, t1); f = 1 if x1 >= x0 else -1; h = h or LEO.h
    if yfn: y = yfn(x)
    moving = t0 <= F_.u <= (F_.D if t1 is None else t1)
    q = walk_pose(d, f, h, run=run) if moving else dict(face=f)
    q.update(p)
    if dog:
        q["ra"] = (.35, 1.45); s_ = .4 * h / 350
        def _carry(c, hp, *_):
            quad(c, hp[0] + f * 8 * s_, hp[1] + 50 * s_ - 3, s_, f, F_.t, 0, sp=PICKLE_SP, pose=DOG_TUCK)
            c.new_path(); c.arc(hp[0] + f * 4, hp[1] + 2, .022 * h, 0, 7); fill(c, INK)          # fingers under the belly
        q["hold"] = {"ra": _carry}
    r = F_.ch(LEO, x, y, q, h)
    if phones: headphones(F_.c, r, f)
    return r, x


def _fridge(c, x0, x1, yf, top=360):
    """sharp tall fridge (freezer door on top, handles, magnets, drawings)"""
    c.new_path(); rrect(c, x0, top, x1 - x0, yf - top, 18); fill(c, C("dfe4e8"))
    c.new_path(); rrect(c, x0, top, x1 - x0, yf - top, 18); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(4); c.stroke()
    ys = top + (yf - top) * .32; line(c, [(x0 + 4, ys), (x1 - 4, ys)], C("9aa2a8"), 5)
    for y0, y1 in ((top + 60, ys - 40), (ys + 40, ys + 260)): c.new_path(); rrect(c, x0 + 22, y0, 12, y1 - y0, 6); fill(c, C("8a9298"))
    for dx, dy, col in ((70, top + 70, "f0c050"), (130, ys + 70, "e86a6a"), (60, ys + 190, "6a9ae0")):
        c.rectangle(x0 + dx, dy, 70, 56); fill(c, C("f8f6f0")); line(c, [(x0 + dx + 10, dy + 20), (x0 + dx + 50, dy + 30), (x0 + dx + 40, dy + 44)], C(col), 4)
        c.new_path(); c.arc(x0 + dx + 35, dy - 2, 7, 0, 7); fill(c, C(col))
    c.rectangle(x0 + 10, yf - 30, x1 - x0 - 20, 30); fill(c, C("b8bec4"))


def _mom_fridge(F_, x=560, sw=0.):
    """Mom asleep standing, her back + head resting on the fridge side, spoon in her hand; returns her draw result"""
    p = dict(face=1, blink=1, expr="tired", mouth="small", lean=-.22 + sw, tilt=-.5 + sw, la=(.1, .1), ra=(.25, .35))
    g = geo(MOM, x, YF, p); hx, hy = _w(g, g["head"])
    _fridge(F_.c, hx - g["R"] * .98 - 260, hx - g["R"] * .98, YF + 8)
    r = sleeper(F_, MOM, x, YF, "lean", 1, p=p)
    hp = _w(r, r["hands"]["ra"]); spoon(F_.c, hp[0] + 6, hp[1] + 4, 2.9, .9)
    sh = _w(r, (x, r["hip"][1] - .3 * MOM.h)); r = dict(r); r["elbow"] = ((sh[0] + hp[0]) / 2, (sh[1] + hp[1]) / 2); r["shoulder"] = sh
    return r


# ================================================================ c01_n1 eight billion asleep
@shot(None, 0, 0.)
def a01_world(F):
    """city square at night: dozens of people asleep where they stood; slow push-in; '8,000,000,000 ASLEEP'"""
    c = F.set("plaza", (1200, 760, 1.0), (1200, 800, 1.12))
    _sleepers(F, [(150, "slump", 1), (460, "bench", 1), (930, "lie", 0), (1150, "bench", -1), (1580, "lie", 0),
                  (1820, "bench", -1), (2100, "slump", -1), (2360, "slump", 1)], YF - 40, 300, seed=3)
    _sleepers(F, [(320, "slump", 1), (1260, "bench", -1), (1990, "slump", -1), (2300, "bench", 1)], YF + 40, 340, seed=4)
    c = F.screen(); big_word(c, W / 2, 200, "8,000,000,000", "ffe08a", pop(F, "c01_n1", "billion"), 110)
    big_word(c, W / 2, 330, "ASLEEP", "c8d0ff", pop(F, "c01_n1", "asleep."), 90)


@S("c01_n1", "taxi")
def a02_taxi(F):
    """crossing: green light, a taxi stopped under it, driver asleep at the wheel, horn-less silence"""
    c = F.set("street_night", (1300, 820, 1.5), (1340, 820, 1.62))
    traffic_light(c, 1720, YF, True, 4.1)
    car_sleeper(c, 1250, YF + 10, 1.25, 1, "e8b020", F.t, taxi=True)
    sleeper(F, extra(31, 330), 1770, YF, "slump", 1)                       # sitting against the traffic-light pole
    night(F, .3)


@S("c01_n1", "chef")
def a03_chef(F):
    """restaurant kitchen: a chef asleep face-down in a three-tier cake"""
    c = F.set("kitchen_night", (1200, 780, 1.6), (1180, 800, 1.72))
    c.new_path(); rrect(c, 900, 900, 760, 40, 8); fill(c, C("b8bcc4")); c.rectangle(940, 940, 30, 140); fill(c, C("8a8e96")); c.rectangle(1590, 940, 30, 140); fill(c, C("8a8e96"))
    br = math.sin(F.t * 1.6) * .015
    q = dict(face=1, blink=1, expr="tired", lean=.9 + br, tilt=.35, la=(.55, .25), ra=(.7, .35))
    g = geo(CHEF, 790, YF, q); hx, hy = _w(g, g["head"]); R = g["R"]
    r = F.ch(CHEF, 790, YF, q)                                              # beside the table, bent over its end
    cake(c, hx + R * .25 + 162, 902, 1.25)                                  # face pressed into the bottom tier
    c.new_path(); ell(c, hx + R * .35, hy + R * .1, R * .45, R * .55); fill(c, C("f4c8d8"))           # dent / smear round the face
    for k in range(5): c.new_path(); c.arc(hx + R * .2 + 14 * math.cos(k * 1.3), hy - R * .2 + 40 * math.sin(k * 1.3), 9, 0, 7); fill(c, C("ffffff"))
    zz(c, hx - 30, hy - 110, F.t)


@S("c01_n1", "ninety")
def a04_stadium(F):
    """World Cup final: the stands full, nobody moving; players asleep on the grass, ball resting by a boot"""
    c = F.set("stadium_lit", (1200, 820, 1.15), (1200, 860, 1.3))
    _fans(c, F.t)
    for k, x in enumerate((700, 1180, 1700)):
        sleeper(F, extra(40 + k, 400), x, YF - 60, "lie", seed=k)
    football(c, 1290, YF - 65, 30)
    c = F.screen(); c.new_path(); rrect(c, 760, 70, 400, 90, 16); fill(c, (0, 0, 0), .6); font(c, 46); text(c, "FINAL  0 : 0", 800, 132, C("ffffff"))
    big_word(c, W / 2, 300, "90,000 FANS", "ffe08a", pop(F, "c01_n1", "ninety"), 90)


def _fans(c, t):
    """sharp sleeping fans in every seat of the stadium_lit stands: slumped bodies, heads dropped sideways, eyes shut"""
    rr = random.Random(7)
    for row in range(6):
        y = 220 + row * 95
        for x in range(20 + (row % 2) * 30, 2700, 60):
            col = C(rr.choice(["c8503a", "3a6ad8", "e8c040", "4a9a6a", "f2f2f2"]))
            sd = rr.choice([-1, 1]); dx = sd * rr.uniform(5, 12); dy = rr.uniform(6, 14)
            c.new_path(); rrect(c, x - 19 + dx * .3, y + 36, 38, 40, 14); fill(c, col)
            hx, hy = x + dx, y + 24 + dy
            c.new_path(); c.arc(hx, hy, 17, 0, 7); fill(c, C("0a0a10"))
            for ex in (-6, 6): line(c, [(hx + ex - 4, hy + 1 + sd * ex * .15), (hx + ex + 4, hy + 1 + sd * ex * .15)], (1, 1, 1, .85), 2.5)
        c.rectangle(0, y + 70, 2700, 30); fill(c, C("3a4060"))
    for k, (x, y) in enumerate(((560, 520), (1150, 610), (1700, 430), (900, 700), (1450, 520))): zz(c, x, y, t, .7, k)


# ================================================================ c01_n2 the plane — your dad
@S("c01_n2")
def a05_plane(F):
    """above the clouds at night: the airliner glides across, autopilot"""
    c = F.set("sky_night", (1200, 700, 1.1), (1300, 680, 1.15))
    plane(c, lerp(500, 1500, F.p), 640 + 10 * math.sin(F.t), 1.1, 1, F.t)
    c = F.screen(); tag(c, 1300, 260, "AUTOPILOT", "8ad8ff", pop(F, "c01_n2", "autopilot."))


@S("c01_n2", "three")
def a06_cabin(F):
    """cabin: rows of passengers asleep in their seats, window shows night"""
    c = F.dark((.12, .13, .18))
    c.rectangle(0, 0, W, 260); fill(c, C("d8dce4")); c.rectangle(0, 900, W, 180); fill(c, C("3a3e58"))
    for k in range(5):
        wx = 120 + k * 380; c.new_path(); rrect(c, wx, 300, 120, 160, 50); fill(c, C("0a1030")); glow(c, wx + 60, 380, 60, "c8d8ff", .15)
    dx = -80 * F.p
    for k in range(4):
        x = 330 + k * 470 + dx
        plane_seat(c, x, 1010, 460)
        r = F.ch(extra(60 + k, 440), x, 1010, dict(face=1, sit=1, blink=1, expr="tired", tilt=.45 if k % 2 else -.35, la=(.5, .9), ra=(.4, 1.0)), 440)
        zz(c, r["head"][0] + 30, r["head"][1] - 70, F.t + k, 1., k)
    c.new_path(); rrect(c, 0, 0, W, 60, 0); fill(c, C("c8ccd4"))
    font(c, 70); text(c, "300 PASSENGERS", 560, 200, C("2a2e3a"))


@S("c01_n2", "pilot.")
def a07_cockpit(F):
    """cockpit: the captain slumped asleep in his seat, the screens glowing, the fuel warning appears"""
    c = F.set("cockpit", (1000, 820, 1.25), (960, 840, 1.35))
    plane_seat(c, 760, 1330, 640, "3a3e48")
    r = F.ch(DAD, 760, 1330, dict(face=1, sit=1, blink=1, expr="tired", tilt=.5 + .02 * math.sin(F.t * 1.6), la=(.5, .9), ra=(.4, 1.0)), 640)
    zz(c, r["head"][0] + 70, r["head"][1] - 100, F.t, 1.4)
    c = F.screen(); fuel(c, 1340, 80, "0h 40m", pop(F, "c01_n2", "forty"))
    if F.u > lt(F, "c01_n2", "forty"): glow(c, 1580, 140, 300, "ff3a3a", .18 * (int(F.t * 3) % 2))


@S("c01_n2", "dad.")
def a08_dad(F):
    """close on the sleeping captain; name card"""
    c = F.set("cockpit", (800, 820, 2.0), (800, 810, 2.12))
    plane_seat(c, 760, 1330, 640, "3a3e48")
    r = F.ch(DAD, 760, 1330, dict(face=1, sit=1, blink=1, expr="tired", tilt=.5 + .02 * math.sin(F.t * 1.6), la=(.5, .9), ra=(.4, 1.0)), 640)
    zz(c, r["head"][0] + 70, r["head"][1] - 100, F.t, 1.4)
    c = F.screen(); name_card(c, 1180, 700, "DAD", "CAPTAIN, FLIGHT 714", "8ad8ff", fade_in(F.u, .1))


# ================================================================ c01_n3 the kid running
@S("c01_n3")
def a09_run_wide(F):
    """Main Street at night: Leo sprints through the sleeping crowd, Pickle under his arm, camera follows"""
    x0, x1 = 200, 2100
    xl = lerp(x0, x1, ease(F.p)); c = F.set("main_street", (xl, 760, 1.25))
    _sleepers(F, [(250, "slump", 1), (700, "bench", 1), (960, "slump", -1), (1250, "lie", 0), (1530, "slump", -1),
                  (2230, "bench", -1), (2480, "slump", 1)], YF - 70, 300, seed=7)
    leo_go(F, x0, x1, 0, F.D, run=True, dog=True, expr="determined")


@S("c01_n3", "small")
def a10_run_close(F):
    """medium tracking shot: Leo running, the orange dog bouncing under his arm"""
    xl = lerp(600, 1700, F.p); c = F.set("main_street", (xl + 80, YF - 230, 2.0))
    leo_go(F, 600, 1700, 0, F.D, run=True, dog=True, expr="determined")
    c = F.screen(); tag(c, 300, 200, "PICKLE", "ffb060", pop(F, "c01_n3", "dog"))


@S("c01_n3", "headphones")
def a11_phones_insert(F):
    """close on the big white headphones; the battery HUD drops to 3% and blinks red"""
    c = F.set("main_street", (1200, 760, 1.0))
    c = F.dark((.05, .06, .12)); glow(c, W / 2, 520, 600, "3a4a8a", .3)
    r = F.ch(LEO, W / 2, 1900, dict(face=0, expr="determined"), 1300)
    headphones(c, r, 0)
    c = F.screen(); a = 1 if int(F.t * 3) % 2 or F.u < lt(F, "c01_n3", "three") else .4
    battery(c, 690, 90, 3 if F.u > lt(F, "c01_n3", "three") else 5, 1.2, a)


@S("c01_leo1")
def a12_stay_alive(F):
    """Leo running, tapping the headphones, panicked"""
    xl = lerp(900, 1500, F.p); c = F.set("plaza", (xl + 60, YF - 250, 2.1))
    sleep_crowd(F, [700, 1000, 1700], YF - 10, seed=12, h=320)
    leo_go(F, 900, 1500, 0, F.D, run=True, dog=True, la=(2.6, 1.7), expr="worried")
    c = F.screen(); battery(c, 60, 60, 3, 1., .4 + .6 * (int(F.t * 4) % 2))


# ================================================================ c01_n4 that kid is you — someone else is awake
@S("c01_n4")
def a13_freeze(F):
    """freeze frame on Leo mid-stride, the world drops to black and white, THAT'S YOU"""
    c = F.set("plaza", (1200, YF - 260, 1.9))
    _sleepers(F, [(880, "slump", 1), (1600, "bench", -1)], YF - 10, 320, seed=12)
    r, _ = leo_go(F, 1200, 1200, 0, 0, run=True, dog=True, expr="determined")
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(0, 0, 0, .35), c_.fill()))
    c = F.screen(); big_word(c, W / 2, 200, "THAT'S YOU", "ffe08a", pop(F, "c01_n4", "you."), 110)


@S("c01_n4", "only")
def a14_only_awake(F):
    """high wide over the sleeping city, one tiny figure in yellow in an empty street"""
    c = F.set("city_lit", (1200, 700, 1.0), (1200, 760, 1.1))
    glow(c, lerp(1100, 1300, F.p), YF - 80, 160, "ffe08a", .35); leo_go(F, 1100, 1300, 0, F.D, h=170)
    c = F.screen(); big_word(c, W / 2, 230, "THE ONLY ONE AWAKE?", "c8d0ff", pop(F, "c01_n4", "only"), 80)


@S("c01_n4", "wrong.")
def a15_tower(F):
    """the broadcast tower on the hill; one lit window high up"""
    c = F.set("tower_ext", (1120, 600, 1.3), (1120, 560, 1.45))
    glow(c, 1120, 420, 90, "ffd890", .7)
    c = F.screen(); stamp(c, "WRONG.", pop(F, "c01_n4", "wrong."), "ff4a3a", 160)


@S("c01_n4", "somebody")
def a16_crane_window(F):
    """inside the control room: a man in a grey suit stands at the screens, back-lit, orange plugs glowing"""
    c = F.set("control_room", (1200, 760, 1.4), (1250, 740, 1.6))
    r = crane_man(F, CRANE, 1250, YF, dict(face=-1, expr="smug", la=HIPS, ra=HIPS))
    for k in range(4): grey_screen(c, 760 + k * 260, 420, 220, 130, F.t, "BROADCASTING")


@S("c01_n4", "waiting")
def a17_crane_turn(F):
    """close: he turns to us and smiles; orange earplug glows"""
    c = F.set("control_room", (1250, YF - 290, 2.6), (1250, YF - 290, 2.8))
    f = -1 if F.u < .5 else 0
    crane_man(F, CRANE, 1250, YF, dict(face=f, expr="smug"))
    c = F.screen(); tag(c, 1300, 220, "AWAKE TOO", ORANGE, pop(F, "c01_n4", "waiting"))


# ================================================================ c02_n1 two hours earlier — dad's promise
@S("c02_n1")
def b01_rewind(F):
    """VHS rewind back to 7 PM: Leo's street, a plane crossing the dusk sky"""
    c = F.set("street_night", (1200, 700, 1.0), (1200, 720, 1.08))
    plane(c, lerp(300, 2100, F.p), 300, .35, 1, F.t); night(F, .35)
    rewind(F, 1 - ramp(F.u, .8, 1.6))
    c = F.screen(); clock_tag(c, 1600, 60, "7:00 PM", fade_in(F.u, .6))
    big_word(c, W / 2, 260, "TWO HOURS EARLIER", "ffe08a", 1 - ramp(F.u, 2.2, 2.6), 80)


@S("c02_n1", "leo.")
def b02_leo_card(F):
    """Leo in his bedroom with the controller, headphones on; name card"""
    c = F.set("bedroom_night", (1300, YF - 260, 1.9), (1330, YF - 250, 2.0))
    game_tv(c, 1700, 760, 420, 250, F.t)
    r = sit_side(F, LEO, 1120, YF, 1, p=dict(expr="happy"))
    controller(c, r["hands"]["ra"], .8); headphones(c, r, 1)
    c = F.screen(); name_card(c, 240, 720, "LEO", "13 · YOU", "f2c230", fade_in(F.u, .1))


@S("c02_n1", "afternoon,")
def b03_dad_leaves(F):
    """flashback to the afternoon: Dad in his pilot uniform at the door, ruffles Leo's hair, shows a football shirt photo on his phone"""
    c = F.set("living_room", (1200, YF - 250, 1.6))
    d = F.ch(DAD, 1380, YF, dict(face=-1, expr="happy", la=(2.3, .4)))
    leo_n(F, 1080, YF, dict(face=1, expr="happy"), down=1)
    if F.u > lt(F, "c02_n1", "shirt."):
        c = F.screen(); c.new_path(); rrect(c, 1460, 110, 300, 300, 24); fill(c, C("f4f4f8"))
        c.save(); c.translate(220, -70)
        c.new_path(); c.move_to(1300, 240); c.line_to(1480, 240); c.line_to(1510, 300); c.line_to(1460, 320); c.line_to(1460, 440); c.line_to(1320, 440); c.line_to(1320, 320); c.line_to(1270, 300); fill(c, C("e83a3a"))
        font(c, 40); text(c, "10", 1365, 380, (1, 1, 1)); c.restore()
    rewind(F, .5)


# ================================================================ c02_n2 mom / ivy / gaming
@S("c02_n2")
def b04_kitchen(F):
    """kitchen at 7 PM: Mom mashing potatoes at the stove, Ivy drawing at the table"""
    c = F.set("kitchen_night", (1200, 780, 1.3), (1250, 780, 1.38))
    table_between(F, 1500, 2050, YF)
    F.ch(MOM, 900, YF, dict(face=1, expr="happy", la=(1.3, .9), ra=(1.2, 1.0)))
    c.new_path(); rrect(c, 1010, 780, 130, 70, 14); fill(c, C("8a8e96")); c.new_path(); ell(c, 1075, 780, 60, 14); fill(c, C("f4ecd0"))
    sit_side(F, IVY, 1450, YF, 1, hands_on=1520, p=dict(expr="happy"))
    c.new_path(); rrect(c, 1560, table_top_y(YF) - 8, 160, 10, 3); fill(c, C("f4f4f4"))


@S("c02_n2", "gaming,")
def b05_gaming(F):
    """Leo gaming, headphones on full, music notes; the game boss on screen"""
    c = F.set("bedroom_night", (1400, YF - 250, 1.8), (1420, YF - 250, 1.95))
    game_tv(c, 1750, 760, 420, 250, F.t, hits=int(F.u * 3))
    r = sit_side(F, LEO, 1180, YF, 1, p=dict(expr="determined"))
    controller(c, r["hands"]["ra"], .8); headphones(c, r, 1)
    notes(c, r["head"][0] - 60, r["head"][1] - 40, F.t, 4)
    c = F.screen(); tag(c, 280, 200, "NOISE CANCELLING: MAX", "8ad8ff", pop(F, "c02_n2", "noise"))


# ================================================================ c02_n3 7:02 — the hum
@S("c02_n3")
def b06_phones_light(F):
    """7:02: on the kitchen counter every phone lights up grey at once; clock 7:02"""
    c = F.dark((.06, .07, .1))
    c.rectangle(0, 700, W, 380); fill(c, C("6a4a3a")); c.rectangle(0, 700, W, 20); fill(c, C("8a6a4a"))
    for k, x in enumerate((420, 820, 1220, 1560)):
        on = F.u > .3 + k * .12
        if on: hum_phone(c, x, 600, 1.4, F.t, wave=F.u > 1.2)
        else: c.new_path(); rrect(c, x - 77, 460, 154, 280, 20); fill(c, C("1a1a20"))
    c = F.screen(); clock_tag(c, 830, 60, "7:02 PM")


@S("c02_n3", "tv")
def b07_tv_grey(F):
    """living room TV switches to a grey EMERGENCY ALERT screen, hum rings pulse"""
    c = F.set("living_night", (680, 640, 1.6), (680, 640, 1.75))
    grey_screen(c, 330, 450, 700, 380, F.t)
    hum_waves(c, 680, 640, F.t, .8, 1.6)


@S("c02_n3", "hum.")
def b08_hum_house(F):
    """wide: the hum fills the house — rings pulse from the TV, the radio, the phones; Mom yawns"""
    c = F.set("kitchen_night", (1200, 760, 1.15))
    for x, y in ((320, 560), (1500, 700), (2100, 760)): hum_waves(c, x, y, F.t, .7)
    q = ramp(F.u, .3, 2.0)
    F.ch(MOM, 900, YF, dict(face=0, expr="tired", blink=1 if q > .7 else 0, tilt=.3 * q, la=(.5 + 1.8 * (1 - q), 1.2), ra=(.12, .08)))
    c = F.screen(); big_word(c, W / 2, 200, "HMMMMMMM", "c8d0ff", pop(F, "c02_n3", "hum."), 100)


@S("c02_n3", "don't")
def b09_winning(F):
    """upstairs, Leo yells at the game, oblivious, notes blasting"""
    c = F.set("bedroom_night", (1400, YF - 250, 2.0))
    game_tv(c, 1750, 760, 420, 250, F.t, hits=5, win=F.u > lt(F, "c02_n3", "winning."))
    won = F.u > lt(F, "c02_n3", "winning."); q = dict(expr="happy" if won else "determined")
    if won: q["la"] = (2.6, 1.5)
    r = sit_side(F, LEO, 1180, YF, 1, p=q)
    headphones(c, r, 1); notes(c, r["head"][0] - 60, r["head"][1] - 40, F.t, 5)
    c = F.screen(); tag(c, 260, 200, "CAN'T HEAR IT", "c6ff4a", pop(F, "c02_n3", "don't"))


def _stairs(c, x0, x1, top, yf, n=6, col="9a6a44"):
    """wooden staircase coming down from the upstairs landing (left) to the kitchen floor"""
    c.rectangle(0, top, x0, yf - top); fill(c, C("6a4a34")); c.rectangle(0, top - 14, x0 + 10, 18); fill(c, C(col))   # landing
    c.new_path(); c.move_to(x0, top); c.line_to(x1, yf); c.line_to(x0, yf); c.close_path(); fill(c, C("5a3e2a"))      # side stringer
    rs, rn = (yf - top) / n, (x1 - x0) / n
    for k in range(n):
        x = x0 + k * rn; y = top + (k + 1) * rs
        c.rectangle(x, y - rs, rn + 6, rs); fill(c, C("7a5236")); c.new_path(); rrect(c, x - 4, y - rs - 8, rn + 14, 14, 4); fill(c, C(col))
    line(c, [(x0 - 10, top - 230), (x1 - 10, yf - 230)], C("c8a070"), 10)                                 # handrail + posts
    for k in range(0, n + 1, 2): line(c, [(x0 - 10 + k * rn, top - 230 + k * rs), (x0 - 10 + k * rn, top + k * rs)], C("b08a5a"), 6)


# ================================================================ c02_n4 downstairs: everyone asleep
@S("c02_n4")
def b10_stairs(F):
    """Leo walks into the kitchen, headphones on, rubbing his stomach; the house strangely still"""
    c = F.set("kitchen_night", (1000, 740, 1.25), (1080, 760, 1.3))
    top, x0s, x1s = 720, 380, 760
    _stairs(c, x0s, x1s, top, YF)
    yfn = lambda x: YF if x >= x1s else top + (YF - top) * clamp((x - x0s + 40) / (x1s - x0s))
    leo_go(F, 360, 1000, 0, F.D * .8, expr="neutral", yfn=yfn)
    c = F.screen(); clock_tag(c, 1600, 60, "7:22 PM")


@S("c02_n4", "mom")
def b11_mom_fridge(F):
    """Mom asleep standing up, leaning on the fridge, spoon still in hand"""
    c = F.set("kitchen_night", (460, YF - 260, 2.0), (470, YF - 260, 2.12))
    _mom_fridge(F)
    c = F.screen(); tag(c, 1200, 220, "ASLEEP · STANDING UP", "c8d0ff", fade_in(F.u, .4))


@S("c02_n4", "ivy")
def b12_ivy_potato(F):
    """Ivy asleep with her face in the mashed potatoes; crayons rolling"""
    c = F.set("kitchen_night", (1720, YF - 170, 2.3), (1720, YF - 170, 2.45))
    table_between(F, 1530, 2100, YF)
    ty = table_top_y(YF); yi = YF - 60; br = math.sin(F.t * 1.6) * .015                 # tall kitchen chair: feet dangle
    q = dict(face=1, sit=1, blink=1, expr="tired", lean=1.0 + br, tilt=.25, la=(.9, .2), ra=(1.1, .3))
    g = geo(IVY, 1480, yi, q, IVY.h); hx, hy = _w(g, g["head"]); R = g["R"]
    chair_side(c, 1470, YF, 1, seat=.2 * IVY.h + 60)
    c.new_path(); ell(c, hx + 22, ty - 6, 76, 13); fill(c, C("f4f4f8")); c.new_path(); ell(c, hx + 22, ty - 10, 56, 8); fill(c, C("e0e0e6"))
    r = F.ch(IVY, 1480, yi, q, IVY.h)
    c.new_path(); ell(c, hx + 24, ty - 20, 58, 22); fill(c, C("f4ecd0"))                  # the mash heap swallows her face
    c.new_path(); ell(c, hx + 50, ty - 30, 22, 10); fill(c, C("fff8e0"))
    c.new_path(); ell(c, hx - R * .1, hy + R * .2, R * .3, R * .16); fill(c, C("f4ecd0"))           # potato on the cheek
    zz(c, hx - 10, hy - 70, F.t, .8)
    for k in range(3): c.new_path(); rrect(c, 1820 + k * 40, table_top_y(YF) - 10, 30, 8, 3); fill(c, C(["e83a3a", "3a8ad8", "4ab06a"][k]))


# ================================================================ c02_leo2 wake up!
@S("c02_leo2")
def b13_wake_mom(F):
    """Leo shakes Mom's arm; she sways, eyes shut"""
    c = F.set("kitchen_night", (620, YF - 240, 1.8))
    sw = math.sin(F.t * 10) * .06
    m = _mom_fridge(F, sw=sw); ex, ey = m["elbow"]                          # both hands ON her arm
    r = leo_n(F, ex + 100, YF, dict(face=-1, expr="worried", la_to=(ex + 6, ey - 14), ra_to=(ex + 14, ey + 22)))


# ================================================================ c02_n5 only Pickle is awake
@S("c02_n5")
def b14_shout(F):
    """Leo shouts into Mom's face; nothing — zzz"""
    c = F.set("kitchen_night", (620, YF - 280, 2.4))
    sh_ = lt(F, "c02_n5", "nothing."); sw = math.sin(F.t * 11) * .05 * (1 - ramp(F.u, sh_ - .2, sh_ + .1))
    m = _mom_fridge(F, sw=sw); sx, sy = m["shoulder"]                        # hands on her shoulders, shaking
    leo_n(F, sx + 108, YF, dict(face=-1, expr="shock", mouth="open", la_to=(sx + 4, sy + 4), ra_to=(sx + 18, sy + 30)))
    c = F.screen(); a_ = pop(F, "c02_n5", "nothing.")
    if a_ > 0:                                                               # on the dark wall, not over the light fridge
        font(c, 72); w_ = tw(c, "NOTHING."); c.push_group(); c.new_path(); rrect(c, 1340, 70, w_ + 70, 110, 22); c.set_source_rgba(.04, .05, .1, .85); c.fill()
        text(c, "NOTHING.", 1375, 152, C("ff4a3a")); c.pop_group_to_source(); c.paint_with_alpha(a_)


@S("c02_n5", "only")
def b15_pickle_barks(F):
    """Pickle barking at the humming grey TV"""
    c = F.set("living_night", (800, 820, 1.5), (780, 820, 1.6))
    grey_screen(c, 330, 450, 700, 380, F.t); hum_waves(c, 680, 640, F.t, .6, 1.3)
    bk = 1 if int(F.t * 4) % 2 else 0; s_, f_ = .9, -1
    pickle(c, 1150, YF - 20, s_, f_, F.t, bark=bk)
    c.save(); c.translate(1150, YF - 20); c.scale(f_ * s_, s_)                          # open barking mouth on the muzzle
    c.new_path(); c.move_to(118, -138); c.line_to(168, -134 + 4 * bk); c.line_to(150, -118 + 8 * bk); c.close_path(); fill(c, C("5a1a1a"))
    c.new_path(); ell(c, 144, -128 + 3 * bk, 8, 4); fill(c, C("e8606a")); c.restore()
    if bk: font(c, 54); text(c, "WOOF!", 1150 + f_ * 300 * s_ - 120, YF - 20 - 230 * s_, C("ffb060"))
    c = F.screen(); name_card(c, 1380, 420, "PICKLE", "WIDE AWAKE", "ffb060", pop(F, "c02_n5", "pickle,"))


# ================================================================ c03_n1 the street
@S("c03_n1")
def b16_street(F):
    """Leo bursts out of the front door onto the street — every neighbour asleep"""
    c = F.set("street_night", (1200, 760, 1.15), (1300, 760, 1.22))
    leo_go(F, 600, 1250, 0, 1.4, run=True, expr="worried")
    _sleepers(F, [(1440, "bench", 1), (1690, "slump", -1), (2030, "lie", 0)], YF, 330, seed=21)
    night(F)


@S("c03_n1", "mail")
def b17_mailman(F):
    """the mail man asleep on the grass, letters scattered"""
    c = F.set("street_night", (1100, YF - 120, 1.9))
    _grass(c, 300, 1900, 1012, 1100, F.t)
    sleeper(F, MAIL, 1180, YF - 40, "lie")
    for k, (x, y, a) in enumerate(((720, 1062, .4), (775, 1085, -.3), (1010, 1088, .15), (1270, 1060, .5), (1335, 1082, -.25), (1410, 1050, .3))):
        c.save(); c.translate(x, y); c.rotate(a); c.rectangle(-24, -15, 48, 30); fill(c, C("f4f0e4")); line(c, [(-24, -15), (0, 2), (24, -15)], C("c8c0b0"), 2); c.restore()
    night(F)


@S("c03_n1", "car,")
def b18_car(F):
    """a man asleep in his car, the radio humming"""
    c = F.set("street_night", (1200, YF - 170, 2.0))
    car_sleeper(c, 1200, YF + 10, 1.3, 1, "3a6ad8", F.t)
    hum_waves(c, 1290, YF - 150, F.t, .7, .8)
    night(F)


def _grass(c, x0, x1, y0, y1, t=0.):
    """lawn strip with a kerb and blades along the top edge"""
    c.rectangle(x0, y0, x1 - x0, y1 - y0); fill(c, C("3a6a3a")); c.rectangle(x0, y1 - 10, x1 - x0, 14); fill(c, C("8a8e96"))
    rr = random.Random(5)
    for k in range(int((x1 - x0) / 9)):
        x = x0 + k * 9 + rr.uniform(-3, 3); y = y0 + rr.uniform(-2, (y1 - y0) * .8); hh = rr.uniform(10, 20)
        line(c, [(x, y + 4), (x + rr.uniform(-5, 5), y - hh)], C(rr.choice(["4a8a4a", "2e5a2e", "5a9a4a"])), 3)


# ================================================================ c03_n2 headphones down → sleepy
@S("c03_n2")
def b19_pull_down(F):
    """close: Leo pulls the headphones down to listen — his eyes droop, the image blurs and tilts"""
    c = F.set("street_night", (1200, YF - 300, 2.6))
    q = ramp(F.u, .2, .8); sl = ramp(F.u, .9, 2.6)
    r = leo_n(F, 1200, YF, dict(face=0, expr="tired" if sl > .3 else "raised", blink=1 if sl > .8 else 0, tilt=.2 * sl,
                                la=(2.3, 1.9) if q < 1 else (.12, .08)), down=q)
    for x, y in ((500, 600), (1900, 640)): hum_waves(c, x, y, F.t, .6 + .3 * q)
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(0, 0, 0, .45 * sl), c_.fill()))


@S("c03_n2", "knees")
def b20_knees(F):
    """Leo's knees buckle, the street spins (camera rotation)"""
    c = F.set("street_night", (1200, YF - 220, 1.8))
    c.translate(1200, 700); c.rotate(.12 * math.sin(F.u * 2.5)); c.translate(-1200, -700)
    sl = ramp(F.u, 0, 1.2)
    p = dict(face=1, expr="tired", blink=int(F.t * 3) % 2, tilt=.3 * sl)
    if sl > .6: p.update(kneel=1, ll=(-.33, 1.24), rl=(1.57, 1.57), lean=.12, la=(.5, .6), ra=(.9, .9))      # half-kneel: back knee down, front foot planted
    leo_n(F, 1200, YF, p, down=1)
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(0, 0, 0, .35), c_.fill()))


@S("c03_n2", "slap")
def b21_slap_back(F):
    """SLAP — headphones back on, eyes snap open"""
    c = F.set("street_night", (1200, YF - 300, 2.6))
    q = 1 - ramp(F.u, 0, .25)
    leo_n(F, 1200, YF, dict(face=0, expr="shock" if F.u > .3 else "tired", la=(2.4, 1.8) if F.u < .5 else (.12, .08)), down=q)
    flash(F, .25, .2)
    c = F.screen(); big_word(c, W / 2, 200, "WIDE AWAKE", "c6ff4a", fade_in(F.u, .3), 90)


# ================================================================ c03_leo3 it's the sound
@S("c03_leo3")
def b22_realise(F):
    """Leo, hands on headphones, realising; sleeping street behind"""
    c = F.set("street_night", (1200, YF - 260, 2.0), (1200, YF - 250, 2.15))
    _sleepers(F, [(860, "bench", 1), (1560, "slump", -1)], YF, 330, seed=22)
    leo(F, 1200, YF, dict(face=0, expr="raised", la=(2.4, 1.8), ra=(2.4, 1.8)))
    night(F, .15)


@S("c03_leo3", "these")
def b23_diagram(F):
    """2D graphic: HUM → ear → ZZZ, with headphones → blocked"""
    c = F.dark((.05, .06, .12))
    hum_waves(c, 380, 420, F.t, .9, 1.2); font(c, 54); text(c, "HUM", 320, 600, C(HUMC))
    line(c, [(560, 420), (860, 420)], (1, 1, 1, .6), 8)
    r = F.ch(extra(70, 360), 1000, 650, dict(face=-1, blink=1, expr="tired", tilt=.3), 360); zz(c, 1040, 300, F.t, 1.2)
    hum_waves(c, 380, 820, F.t, .9, 1.2)
    line(c, [(560, 820), (820, 820)], (1, 1, 1, .6), 8); line(c, [(840, 760), (900, 880)], C("ff4a3a"), 14); line(c, [(900, 760), (840, 880)], C("ff4a3a"), 14)
    r2 = leo(F, 1100, 1070, dict(face=-1, expr="happy"), 360)
    font(c, 44); text(c, "ASLEEP", 1260, 520, C("c8d0ff")); text(c, "AWAKE", 1260, 920, C("c6ff4a"))


# ================================================================ c03_n3 battery = clock
@S("c03_n3")
def b24_battery(F):
    """Leo checks the battery on his phone app; HUD 84%"""
    c = F.set("street_night", (1200, YF - 280, 2.3))
    r = leo(F, 1200, YF, dict(face=0, expr="worried", ra=(1.3, 2.0)))
    phone_hand(c, r["hands"]["ra"], .8)
    c = F.screen(); battery(c, 700, 140, 84, 1.3, pop(F, "c03_n3", "eighty"))


@S("c03_n3", "clock")
def b25_clock(F):
    """the battery HUD becomes a big clock graphic, ticking"""
    c = F.dark((.04, .05, .1))
    battery(c, 560, 420, 84 - ramp(F.u, 0, F.D), 2.0)
    c.new_path(); c.arc(W / 2, 260, 90, 0, 7); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(8); c.stroke()
    a = F.t * 2; line(c, [(W / 2, 260), (W / 2 + 70 * math.sin(a), 260 - 70 * math.cos(a))], (1, 1, 1), 8)
    big_word(c, W / 2, 860, "YOUR CLOCK", "ffe08a", fade_in(F.u, .2), 90)
