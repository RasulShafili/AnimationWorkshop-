"""asleep c07–c09: market chase → Nora in the bus station (deaf, types) → the plan (tower on the hill) → bridge blocked → fire-truck ladder
over the roofs → train roof over the river → the zoo (giraffe, penguins, LION) → ice cream truck + fish sticks → the tower: fish-stick
trail scares the guards → control room: Crane → 2% → Leo pulls Crane's earplug → 0% → Leo falls asleep pointing at the red cable."""
from kit import *


def night(F_, a=.22): tint(F_, (.05, .08, .2), a)


def nora(F_, x, y=YF, p=None, h=None, phone=False):
    p = dict(p or {})
    if phone: p.setdefault("ra", (1.5, 2.1))
    r = F_.ch(NORA, x, y, p, h)
    if phone: phone_hand(F_.c, r["hands"]["ra"], .8 * (h or NORA.h) / 340, scr="b89aff")
    return r


def nora_go(F_, x0, x1, t0=0., t1=None, run=False, y=YF, h=None, **p):
    return any_go(F_, NORA, x0, x1, t0, t1, run, y, h, **p)


def say_typed(F_, lid, x=1180, y=90, s=.75, w=760):
    """Nora's typed text pops up as a phone bubble while her line plays"""
    txt = [t for c_, i, w_, t in __import__("lines").L if i == lid][0]
    c = F_.screen(); typed(c, x, y, txt, fade_in(F_.u, .1), s, w)


def train_top(c, x0, n=3, y=520, t=0., driver=True):
    """commuter train standing on the rail bridge (side view), roof at y-150"""
    L = 520
    for k in range(n):
        x = x0 + k * (L + 16); c.new_path(); rrect(c, x, y - 150, L, 150, 16); fill(c, C("c8ccd4"))
        c.rectangle(x, y - 60, L, 10); fill(c, C("3a6ad8"))
        for j in range(5): c.new_path(); rrect(c, x + 30 + j * 98, y - 128, 64, 56, 8); fill(c, C("ffe8a8"), .8)
        for wx in (x + 60, x + L - 60): c.new_path(); c.arc(wx, y - 4, 16, 0, 7); fill(c, C("2a2a30"))
    if driver:                                                         # snoring driver in the front window
        fx = x0 + n * (L + 16) - 16; c.new_path(); c.move_to(fx, y - 150); c.line_to(fx + 60, y - 110); c.line_to(fx + 60, y); c.line_to(fx, y); fill(c, C("c8ccd4"))
        c.new_path(); c.arc(fx - 30, y - 96, 16, 0, 7); fill(c, INK); line(c, [(fx - 36, y - 100), (fx - 26, y - 99)], (1, 1, 1), 2)
        zz(c, fx - 10, y - 140, t, .6)


# ================================================================ c07_n1 the chase
@S("c07_n1")
def d01_run(F):
    """Leo sprints down Main Street with Pickle, two men in black chasing"""
    xl = lerp(400, 1900, F.p); c = F.set("main_street", (xl + 100, 780, 1.3))
    leo_go(F, 400, 1900, 0, F.D, run=True, dog=True, expr="shock")
    for k in range(2): any_go(F, MEN[k], -100 - k * 160, 1500 - k * 160, 0, F.D, run=True, plugs=True, expr="angry")


@S("c07_n1", "market,")
def d02_market(F):
    """night market: Leo hurdles a fruit seller asleep on his crates; oranges roll"""
    xl = lerp(500, 1800, F.p); c = F.set("market_night", (xl + 80, 800, 1.35))
    sleeper(F, extra(81, 360), 1150, YF, "slump", 1)
    jump = math.sin(math.pi * ramp(F.u, F.D * .3, F.D * .6)) * 160
    leo_go(F, 500, 1800, 0, F.D, run=True, dog=True, y=YF - jump, expr="determined")
    for k in range(6): c.new_path(); c.arc(1050 + k * 50 + 40 * F.u, YF - 10, 18, 0, 7); fill(c, C("f2902a"))
    any_go(F, MAN2, 100, 1300, .6, F.D, run=True, plugs=True, expr="angry")


@S("c07_n1", "hand")
def d03_grab(F):
    """a hand shoots out of the bus-station door, grabs Leo's hood and yanks him inside"""
    c = F.set("main_street", (1700, 780, 1.4))
    c.rectangle(1840, 640, 240, 440); fill(c, C("101420"))
    q = ramp(F.u, .5, 1.0); x = lerp(1400, 1950, q)
    leo_go(F, 1400, 1400, 0, 0, run=True, dog=True, expr="shock") if q == 0 else leo(F, x, YF, dict(face=-1, expr="shock", lean=-.3, rot=(-.3 * q, (x, YF))))
    if F.u > .3: line(c, [(2080, 760), (lerp(1500, 2000, q), 760)], C("8a4ad8"), 34)
    any_go(F, MAN1, 600, 1300, 0, F.D, run=True, plugs=True, expr="angry")


# ================================================================ c07_n2 Nora
@S("c07_n2")
def d04_nora_reveal(F):
    """inside the bus station: a girl in a purple jacket, finger on her lips; the men run past the window"""
    c = F.set("bus_station", (1200, 760, 1.35), (1200, 760, 1.45))
    for k in range(2): any_go(F, MEN[k], 2600 + k * 180, -200, 0, F.D, run=True, y=YF - 520, h=200, plugs=True)
    nora(F, 1100, YF, dict(face=1, expr="determined", la=(2.2, 2.6)))
    leo(F, 1400, YF, dict(face=-1, expr="shock")); pickle(c, 1560, YF, .6, -1, F.t)


@S("c07_n2", "nora.")
def d05_nora_card(F):
    """close on Nora; name card"""
    c = F.set("bus_station", (1100, YF - 260, 2.4), (1100, YF - 260, 2.55))
    nora(F, 1100, YF, dict(face=0, expr="happy"))
    c = F.screen(); name_card(c, 1300, 680, "NORA", "12 · BORN DEAF", "b89aff", fade_in(F.u, .1))


@S("c07_n2", "hearing")
def d06_aids(F):
    """insert: Nora's palm with two small hearing aids — the hum rings bounce off her"""
    c = F.dark((.08, .06, .14)); glow(c, W / 2, 600, 600, "6a4ab0", .3)
    c.new_path(); ell(c, W / 2, 620, 360, 240); fill(c, C("1a1a20"))
    for k, x in enumerate((W / 2 - 110, W / 2 + 110)):
        c.save(); c.translate(x, 600); c.rotate(.4 * (1 if k else -1)); c.new_path(); c.move_to(-40, 40); c.curve_to(-60, -60, 40, -90, 50, -20); c.curve_to(56, 20, 10, 40, -40, 40); fill(c, C("d8c8b8")); c.restore()
    c.new_path(); rrect(c, 160, 160, 220, 100, 20); fill(c, C("6a32b0"), .8)
    font(c, 40); text(c, "OFF", 225, 225, (1, 1, 1))


@S("c07_n2", "hum")
def d07_immune(F):
    """graphic: hum rings hit Nora and slide off; she stays bright while the crowd behind sleeps"""
    c = F.set("bus_station", (1200, 760, 1.3))
    sleeper(F, extra(90, 340), 600, YF, "lean", 1); sleeper(F, extra(91, 340), 1800, YF, "slump", -1)
    hum_waves(c, 1200, 600, F.t, .9, 2.4)
    glow(c, 1200, 900, 300, "b89aff", .3)
    nora(F, 1200, YF, dict(face=0, expr="smug"))
    c = F.screen(); tag(c, 1280, 240, "IMMUNE", "b89aff", fade_in(F.u, .3))


# ================================================================ c07_nora1 typed
@S("c07_nora1")
def d08_types(F):
    """Nora holds up her phone to Leo; her words appear as a typed bubble"""
    c = F.set("bus_station", (1150, YF - 230, 1.9))
    nora(F, 1000, YF, dict(face=1, expr="smug"), phone=True)
    leo(F, 1330, YF, dict(face=-1, expr="raised"))
    say_typed(F, "c07_nora1")


# ================================================================ c07_n3 the network — the tower
@S("c07_n3")
def d09_trucks_map(F):
    """Nora's phone: a city map with red truck dots she has tracked"""
    c = F.dark((.05, .04, .1))
    c.new_path(); rrect(c, 560, 60, 800, 960, 50); fill(c, C("111318")); c.new_path(); rrect(c, 590, 120, 740, 860, 30); fill(c, C("1e2a3a"))
    for k in range(9): line(c, [(600, 160 + k * 95), (1320, 200 + k * 95)], (1, 1, 1, .1), 10)
    for k in range(6): line(c, [(640 + k * 130, 130), (700 + k * 120, 970)], (1, 1, 1, .1), 10)
    r = random.Random(5)
    for k in range(int(ramp(F.u, 0, F.D * .7) * 12)): px, py = 640 + r.uniform(0, 640), 160 + r.uniform(0, 780); c.new_path(); c.arc(px, py, 14, 0, 7); fill(c, C("ff4a3a"))
    font(c, 34); text(c, "CRANE TRUCKS — 7:30 → 8:30", 610, 105, (1, 1, 1))


@S("c07_n3", "emergency")
def d10_network(F):
    """diagram: millions of phones ← towers ← ONE master switch (pulsing)"""
    c = F.dark((.03, .04, .09))
    mx, my = W / 2, 260; c.new_path(); rrect(c, mx - 160, my - 70, 320, 140, 20); fill(c, C("b8201a"))
    font(c, 34); text(c, "MASTER SWITCH", mx - tw(c, "MASTER SWITCH") / 2, my + 12, (1, 1, 1)); glow(c, mx, my, 200, "ff4a3a", .25 + .15 * math.sin(F.t * 4))
    for k in range(5):
        tx = 260 + k * 350; ty = 560; line(c, [(mx, my + 70), (tx, ty - 60)], (1, 1, 1, .3), 4)
        line(c, [(tx - 30, ty + 40), (tx, ty - 60), (tx + 30, ty + 40)], C("c8ccd4"), 6)
        for j in range(4):
            px = tx - 120 + j * 80; py = 820; line(c, [(tx, ty + 40), (px, py - 40)], (1, 1, 1, .15), 3)
            hum_phone(c, px, py, .35, F.t + j, wave=False)
    hum_waves(c, mx, my, F.t, .6, 1.2)


@S("c07_n3", "tower,")
def d11_tower_far(F):
    """through the station window: the Emergency Broadcast Tower on the hill across the river, red lights blinking"""
    c = F.set("tower_ext", (1120, 640, 1.15), (1120, 600, 1.3))
    for y in (120, 300): glow(c, 1120, y, 50, "ff3a3a", .8 * (int(F.t * 2) % 2))
    c = F.screen(); tag(c, 1250, 220, "CRANE'S TOWER", ORANGE, pop(F, "c07_n3", "crane's", n=2))


# ================================================================ c07_nora2 deal
@S("c07_nora2")
def d12_deal(F):
    """Nora types the plan; at 'Deal?' Leo fist-bumps her"""
    c = F.set("bus_station", (1150, YF - 230, 1.9))
    dl = F.u > lt(F, "c07_nora2", "deal?")
    nora(F, 1020, YF, dict(face=1, expr="happy" if dl else "determined", **({"ra": (1.5, .1)} if dl else {})), phone=not dl)
    leo(F, 1300, YF, dict(face=-1, expr="determined", **({"la": (1.5, .1)} if dl else {})))
    if not dl: say_typed(F, "c07_nora2")
    else: glow(c, 1160, YF - 230, 60, "ffffff", .5 * pulse(F.u, lt(F, "c07_nora2", "deal?") + .1, .3))


# ================================================================ c07_n4 10 km, 61%, 1h15
@S("c07_n4")
def d13_hill(F):
    """Leo looks at the far hill; '10 KM' tag; HUD battery 61% + fuel 1h 15m"""
    c = F.set("tower_ext", (1120, 760, 1.0), (1120, 760, 1.08))
    c = F.screen()
    tag(c, 1180, 360, "10 KM", "ffe08a", pop(F, "c07_n4", "ten"))
    battery(c, 60, 60, 61, 1., pop(F, "c07_n4", "battery"))
    fuel(c, 1390, 60, "1h 15m", pop(F, "c07_n4", "plane"), 1.)


# ================================================================ c08_n1 bridge blocked → fire truck → ladder
@S("c08_n1")
def d14_bridge(F):
    """the bridge: two armored trucks parked across it, men with orange earplugs on guard"""
    c = F.set("bridge", (1200, 800, 1.2), (1200, 800, 1.28))
    armored_truck(c, 900, YF + 30, .9, 1, F.t); armored_truck(c, 1500, YF + 30, .9, -1, F.t)
    for k, x in enumerate((700, 1700)): crane_man(F, MEN[k], x, YF + 30, dict(face=1 if k else -1, expr="smug"))
    leo(F, 300, YF + 60, dict(face=1, expr="worried"), 300); nora(F, 160, YF + 60, dict(face=1, expr="worried"), 290)


@S("c08_n1", "fire")
def d15_fire_truck(F):
    """a parked fire truck, lights still flashing; the kids look at the steering wheel, then at the ladder"""
    c = F.set("main_street", (1200, 780, 1.25))
    fire_truck(c, 1250, YF + 30, 1.2, 1, F.t, ladder_up=ramp(F.u, F.D * .6, F.D))
    leo(F, 600, YF, dict(face=1, expr="raised")); nora(F, 450, YF, dict(face=1, expr="smug"))
    c = F.screen(); tag(c, 600, 240, "CAN'T DRIVE", "ff6a4a", pop(F, "c08_n1", "can't"))


@S("c08_n1", "ladder")
def d16_ladder(F):
    """rooftops: the fire ladder laid across the gap; Leo crawls over with Pickle, Nora behind, the alley far below"""
    c = F.set("roofs_night", (1200, 760, 1.25), (1250, 760, 1.32))
    line(c, [(820, 812), (1580, 852)], C("d8dce4"), 10); line(c, [(820, 836), (1580, 876)], C("d8dce4"), 10)
    for k in range(16): x = 830 + k * 48; line(c, [(x, 812 + (x - 820) * .053), (x, 836 + (x - 820) * .053)], C("d8dce4"), 6)
    xl = lerp(860, 1420, F.p); yl = 812 + (xl - 820) * .053
    leo(F, xl, yl, dict(face=1, kneel=1, lean=.5, expr="worried", la=(1.4, .2), ra=(1.3, .3)), 300)
    pickle(c, xl + 130, yl, .4, 1, F.t)
    xn = max(700, xl - 260); yn = 812 + (xn - 820) * .053 if xn > 820 else 820
    nora(F, xn, yn, dict(face=1, kneel=1, lean=.5, expr="determined", la=(1.4, .2), ra=(1.3, .3)), 290)


# ================================================================ c08_n2 train roof → zoo
@S("c08_n2")
def d17_train(F):
    """the rail bridge: the kids walk along the roof of a stopped train over the river"""
    c = F.set("river_night", (1200, 420, 1.9), (1350, 420, 1.9))
    train_top(c, 500, 3, 520, F.t)
    xl = lerp(800, 1500, F.p)
    leo_go(F, 800, 1500, 0, F.D, y=370, h=120, la=(1.6, .1), ra=(1.6, .1))
    nora_go(F, 640, 1340, 0, F.D, y=370, h=116)


@S("c08_n2", "zoo.")
def d18_zoo_gate(F):
    """the zoo gate swung wide open, a keeper asleep against the ticket booth"""
    c = F.set("zoo_street", (1200, 760, 1.15), (1200, 760, 1.25))
    sleeper(F, extra(95, 360), 760, YF, "lean", 1)
    leo(F, 1550, YF, dict(face=-1, expr="raised")); nora(F, 1720, YF, dict(face=-1, expr="worried"))


@S("c08_n2", "animals")
def d19_eyes(F):
    """darkness behind the gate: dozens of glowing eyes blink open"""
    c = F.set("zoo_street", (1200, 860, 2.0))
    r = random.Random(7)
    for k in range(int(ramp(F.u, 0, 1.5) * 18)):
        x, y = 940 + r.uniform(0, 520), 760 + r.uniform(0, 260); glow(c, x, y, 26, "c8ff4a", .6)
        for dx in (-10, 10): c.new_path(); c.arc(x + dx, y, 5, 0, 7); fill(c, C("e8ff8a"))


# ================================================================ c08_n3 giraffe / penguins / lion
@S("c08_n3")
def d20_giraffe(F):
    """a giraffe munches the leafy roof plants of the bus stop"""
    c = F.set("zoo_street", (1950, 760, 1.4))
    giraffe(c, 1950, YF, .55, 1, F.t, 1.)
    for k in range(7): c.new_path(); c.arc(1990 + k * 42, 628 + 6 * math.sin(k), 26, 0, 7); fill(c, C("3a8a4a"))


@S("c08_n3", "penguins")
def d21_penguins(F):
    """a line of penguins waddling down the road under the street lamps"""
    c = F.set("zoo_street", (1200, 860, 1.4))
    for k in range(6): penguin(c, lerp(700, 1500, F.p) - k * 140, YF + 40, 1.1, 1, F.t + k * .2)


@S("c08_n3", "lion")
def d22_lion(F):
    """the lion in the middle of the road, staring; Pickle freezes, ears flat"""
    c = F.set("zoo_street", (1200, 900, 1.5), (1200, 900, 1.6))
    lion(c, 900, YF + 40, 1.1, 1, F.t, look=(1, 0))
    pickle(c, 1500, YF + 40, .7, -1, F.t, look=(-1, 0))
    c = F.screen(); stamp(c, "VERY AWAKE", pop(F, "c08_n3", "awake"), "ffcc3a", 160)


# ================================================================ c08_leo6 nobody move
@S("c08_leo6")
def d23_nobody_move(F):
    """Leo whispers, hand out towards Pickle; the lion's tail flicks"""
    c = F.set("zoo_street", (1350, 820, 1.5))
    lion(c, 700, YF + 40, 1.0, 1, F.t)
    pickle(c, 1250, YF + 40, .65, -1, F.t, run=.8 if F.u > lt(F, "c08_leo6", "pickle!") else 0)
    leo(F, 1650, YF, dict(face=-1, expr="shock", la=(1.5, .2), mouth="small")); nora(F, 1850, YF, dict(face=-1, expr="shock"))


# ================================================================ c08_n4 chase → ice cream truck → fish sticks
@S("c08_n4")
def d24_chase(F):
    """the chain: Pickle runs, the lion runs after Pickle, Leo after the lion, Nora after Leo"""
    xl = lerp(400, 2000, F.p); c = F.set("zoo_street", (xl, 820, 1.2))
    d = F.u * 900
    pickle(c, xl + 500, YF + 40, .6, 1, F.t, run=1, dist=d)
    lion(c, xl + 100, YF + 40, .9, 1, F.t, run=1, dist=d)
    r, _ = leo_go(F, 400 - 350, 2000 - 350, 0, F.D, run=True, expr="shock")
    nora_go(F, 400 - 600, 2000 - 600, 0, F.D, run=True, expr="shock", ra=(2.0, 1.6))


@S("c08_n4", "ice")
def d25_truck(F):
    """everyone in an ice cream truck, doors shut; the lion licks the window, the kids pressed back inside"""
    c = F.set("zoo_street", (1200, 820, 1.5))
    icecream_truck(c, 1300, YF + 40, 1.0, 1, F.t)
    for k, (x, ch) in enumerate(((1100, LEO), (1240, NORA))):
        c.save(); c.new_path(); rrect(c, 1000, 830, 320, 160, 14); c.clip()
        r = F.ch(ch, x, 1230, dict(face=-1, expr="shock")); headphones(c, r, -1) if ch is LEO else None; c.restore()
    lion(c, 700, YF + 40, 1.0, 1, F.t, pose=dict(rot=-.25))
    lk = .5 + .5 * math.sin(F.t * 7); c.new_path(); ell(c, 1005, 900 + 20 * lk, 22, 40); fill(c, C("e86a8a"))


@S("c08_n4", "nora")
def d26_fish(F):
    """Nora flings a box of frozen fish sticks out of the window; the lion bounds after it"""
    c = F.set("zoo_street", (1100, 820, 1.25))
    icecream_truck(c, 1450, YF + 40, .9, 1, F.t)
    q = ramp(F.u, .3, 1.3); bx = lerp(1300, 400, q); by = 760 - 260 * math.sin(math.pi * q) + 300 * q
    fish_sticks(c, bx, by, 1.2, F.t * 6)
    lion(c, lerp(1000, 500, ramp(F.u, .8, F.D)), YF + 40, 1.0, -1, F.t, run=ramp(F.u, .8, 1.2), dist=F.u * 600)
    c.save(); c.new_path(); rrect(c, 1180, 863, 288, 144, 12); c.clip(); F.ch(NORA, 1290, 1260, dict(face=-1, expr="smug", ra=(2.0, .3))); c.restore()


# ================================================================ c08_n5 a very bad idea
@S("c08_n5")
def d27_look_fish(F):
    """close: Nora looks at a fish stick in her hand"""
    c = F.set("zoo_street", (1200, YF - 260, 2.6))
    r = nora(F, 1200, YF, dict(face=1, expr="raised", ra=(1.4, 1.6)))
    fish_stick(c, *r["hands"]["ra"], 1.4)


@S("c08_n5", "lion.")
def d28_look_lion(F):
    """the lion happily crunching fish sticks under a street lamp"""
    c = F.set("zoo_street", (500, 860, 2.0))
    lion(c, 520, YF + 40, 1.0, 1, F.t, pose=dict(rot=.05))
    fish_sticks(c, 720, YF + 30, 1.0)


@S("c08_n5", "tower")
def d29_look_tower(F):
    """the tower on the hill, red lights blinking"""
    c = F.set("tower_ext", (1120, 600, 1.4), (1120, 580, 1.5))
    for y in (120, 300): glow(c, 1120, y, 50, "ff3a3a", .8 * (int(F.t * 2) % 2))


@S("c08_n5", "smiles,")
def d30_smile(F):
    """Nora's slow evil-genius smile; Leo next to her looks worried"""
    c = F.set("zoo_street", (1300, YF - 250, 2.2), (1300, YF - 250, 2.4))
    nora(F, 1200, YF, dict(face=0, expr="smug")); leo(F, 1430, YF, dict(face=-1, expr="worried"))
    c = F.screen(); tag(c, 1250, 230, "VERY BAD IDEA", "ff6a4a", pop(F, "c08_n5", "bad"))


# ================================================================ c09_n1 the tower
@S("c09_n1")
def d31_tower(F):
    """the tower on the hilltop: four guards with orange earplugs at the door; Crane's black car outside"""
    c = F.set("hilltop", (1200, 760, 1.15), (1200, 760, 1.22))
    c.rectangle(980, 0, 260, 1000); fill(c, C("5a5e68")); c.new_path(); c.move_to(980, 1000); c.line_to(1110, -200); c.line_to(1240, 1000); fill(c, C("6a6e78"))
    for y in (60, 300): glow(c, 1110, y, 60, "ff3a3a", .8 * (int(F.t * 2) % 2))
    c.rectangle(1060, 860, 100, 160); fill(c, C("ffd890"))
    for k, x in enumerate((800, 900, 1320, 1420)): crane_man(F, MEN[k % 2], x, YF - 80, dict(face=1 if x < 1100 else -1, expr="bored"), 300)
    from props import car
    car(c, 1800, YF - 60, 1.0, -1, "1a1a20", F.t)


# ================================================================ c09_n2 fish-stick trail, the lion, guards flee
@S("c09_n2")
def d32_trail(F):
    """a guard looks down: a trail of fish sticks leading to his shoes"""
    c = F.set("hilltop", (1000, 980, 2.0))
    for k in range(9): fish_stick(c, 300 + k * 80, YF - 70 + 4 * math.sin(k), 1.3, .3 * k)
    crane_man(F, MAN1, 1050, YF - 80, dict(face=-1, expr="raised", look=(0, 1)), 330)


@S("c09_n2", "lion,")
def d33_lion_arrives(F):
    """at the other end of the trail: the lion steps out of the dark, licking its lips"""
    c = F.set("hilltop", (800, 900, 1.6))
    lion(c, lerp(300, 650, F.p), YF - 70, 1.0, 1, F.t, run=.3, dist=F.u * 200)
    for k in range(4): fish_stick(c, 800 + k * 80, YF - 70, 1.3, .3 * k)
    c = F.screen(); big_word(c, W / 2, 230, "A LION.", "ffcc3a", fade_in(F.u, .2), 100)


@S("c09_n2", "scream")
def d34_guards_flee(F):
    """the four guards scream and sprint down the hill; the lion trots after the snacks"""
    c = F.set("hilltop", (1200, 800, 1.15))
    for k in range(4): any_go(F, MEN[k % 2], 900 + k * 120, 2600 + k * 120, .1 * k, F.D, run=True, y=YF - 80, h=300, plugs=True, expr="shock", la=WAVE, ra=WAVE)
    lion(c, lerp(500, 1900, ramp(F.u, .5, F.D)), YF - 80, .8, 1, F.t, run=1, dist=F.u * 700)
    leo(F, 300, YF - 80, dict(face=1, expr="happy"), 290); nora(F, 180, YF - 80, dict(face=1, expr="smug"), 280)


# ================================================================ c09_n3 the control room — Crane
@S("c09_n3")
def d35_room(F):
    """the control room: screens all saying BROADCASTING; the kids sneak in"""
    c = F.set("control_room", (1200, 760, 1.15), (1200, 760, 1.25))
    for k in range(5): grey_screen(c, 520 + k * 290, 400, 250, 150, F.t + k, "BROADCASTING")
    leo_go(F, 200, 600, 0, F.D, expr="worried"); nora_go(F, 30, 430, 0, F.D, expr="determined")


@S("c09_n3", "standing")
def d36_crane_turns(F):
    """Victor Crane, at the main desk, turns slowly to face them"""
    c = F.set("control_room", (1450, YF - 280, 2.0), (1450, YF - 280, 2.2))
    crane_man(F, CRANE, 1450, YF, dict(face=-1 if F.u > .6 else 1, expr="smug"))


# ================================================================ c09_crane3 too late
@S("c09_crane3")
def d37_too_late(F):
    """Crane strolls toward Leo, smiling, hands behind his back"""
    c = F.set("control_room", (1200, YF - 250, 1.7))
    any_go(F, CRANE, 1600, 1350, 0, F.D * .6, plugs=True, expr="smug", la=(.4, -1.6), ra=(.4, -1.6))
    leo(F, 900, YF, dict(face=1, expr="worried")); nora(F, 740, YF, dict(face=1, expr="angry"))


@S("c09_crane3", "headphones,")
def d38_two_pct(F):
    """HUD: battery 2%, flashing red over Leo's frightened face"""
    c = F.set("control_room", (900, YF - 300, 2.6))
    leo(F, 900, YF, dict(face=0, expr="shock"))
    c = F.screen(); battery(c, 690, 110, 2, 1.3, .4 + .6 * (int(F.t * 4) % 2))


# ================================================================ c09_n4 the earplugs
@S("c09_n4")
def d39_beep(F):
    """close on the headphones: BEEP — red light"""
    c = F.set("control_room", (900, YF - 320, 3.2))
    r = leo(F, 900, YF, dict(face=0, expr="worried"))
    glow(c, r["head"][0] + r["R"] * 1.0, r["head"][1], 60, "ff3a3a", .9 * (int(F.t * 4) % 2))
    c = F.screen(); big_word(c, W / 2, 240, "BEEP", "ff4a3a", .4 + .6 * (int(F.t * 4) % 2), 90)


@S("c09_n4", "understand")
def d40_realise(F):
    """Leo's eyes narrow at Crane's ears; zoom insert on the two orange plugs"""
    c = F.set("control_room", (1350, YF - 330, 3.0), (1350, YF - 330, 3.4))
    crane_man(F, CRANE, 1350, YF, dict(face=0, expr="smug"))
    c = F.screen(); tag(c, 1250, 260, "HIS ONLY PROTECTION", ORANGE, pop(F, "c09_n4", "orange"))


# ================================================================ c09_n5 pull the plug
@S("c09_n5")
def d41_charge(F):
    """Leo runs straight at Crane"""
    c = F.set("control_room", (1200, YF - 230, 1.6))
    leo_go(F, 700, 1180, 0, F.D, run=True, expr="angry")
    crane_man(F, CRANE, 1400, YF, dict(face=-1, expr="shock"))


@S("c09_n5", "grabs")
def d42_grab(F):
    """Crane grabs Leo's arm; Leo stretches up with the other hand"""
    c = F.set("control_room", (1300, YF - 290, 2.3))
    crane_man(F, CRANE, 1420, YF, dict(face=-1, expr="angry", ra=(1.3, .5)))
    leo(F, 1230, YF, dict(face=1, expr="determined", la=(1.1, .3), ra=(2.5, .5)))


@S("c09_n5", "pull")
def d43_pluck(F):
    """POP — the orange plug comes out of Crane's ear in Leo's fingers"""
    c = F.set("control_room", (1400, YF - 330, 3.2))
    q = ramp(F.u, .1, .5)
    r = F.ch(CRANE, 1420, YF, dict(face=-1, expr="shock"))
    hx, hy = r["head"]; R = r["R"]
    if q < 1: earplug(c, r, -1)
    c.new_path(); ell(c, hx + R * .4 + 80 * q, hy + R * .1 - 60 * q, R * .16, R * .2); fill(c, C(ORANGE))
    c = F.screen(); big_word(c, W / 2, 230, "POP!", ORANGE, fade_in(F.u, .4), 110)


@S("c09_n5", "roll")
def d44_eyes_roll(F):
    """Crane's eyes roll back, he sways"""
    c = F.set("control_room", (1420, YF - 330, 3.0))
    q = ramp(F.u, 0, 1.0)
    F.ch(CRANE, 1420, YF, dict(face=0, expr="tired", blink=1 if q > .6 else 0, look=(0, -1), tilt=.3 * q))
    hum_waves(c, 1700, 500, F.t, .7, 1.5)


@S("c09_n5", "victor")
def d45_face_desk(F):
    """THUD — Crane face-down on his own control desk, asleep"""
    c = F.set("control_room", (1300, 840, 1.6))
    r = F.ch(CRANE, 1300, YF, dict(face=1, blink=1, expr="tired", lean=.6, tilt=1.0, la=(1.6, .3), ra=(1.5, .4)))
    c.new_path(); rrect(c, 1200, 880, 700, 50, 10); fill(c, C("3a3e48")); c.rectangle(1240, 930, 620, 150); fill(c, C("2a2e38"))
    for k in range(8): c.new_path(); c.arc(1270 + k * 80, 900, 10, 0, 7); fill(c, C(["e84a3a", "4ae88a", "ffcc3a"][k % 3]))
    zz(c, r["head"][0] + 40, r["head"][1] - 120, F.t, 1.2)
    shake(F, 8, 0, .3)


# ================================================================ c09_n6 1% → 0%
@S("c09_n6")
def d46_zero(F):
    """HUD drops 1% → 0%; the headphone light dies"""
    c = F.set("control_room", (1100, YF - 300, 2.4))
    leo(F, 1100, YF, dict(face=0, expr="shock", la=(2.4, 1.8), ra=(2.4, 1.8)))
    c = F.screen(); battery(c, 690, 110, 0 if F.u > lt(F, "c09_n6", "zero.") else 1, 1.3, .5 + .5 * (int(F.t * 4) % 2))


@S("c09_n6", "hum")
def d47_rush(F):
    """the hum rushes in: grey rings flood the frame, the image blurs dark"""
    c = F.set("control_room", (1100, YF - 300, 2.4))
    q = ramp(F.u, 0, F.D)
    leo(F, 1100, YF, dict(face=0, expr="tired", blink=1 if q > .6 else 0, tilt=.3 * q))
    for k in range(3): hum_waves(c, 1100, YF - 300, F.t + k * .3, .9, 3)
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(0, 0, 0, .5 * q), c_.fill()))


# ================================================================ c09_leo7 the red cable
@S("c09_leo7")
def d48_point(F):
    """Leo on his knees, pointing at a cabinet with a fat red cable, eyes closing"""
    c = F.set("control_room", (1600, YF - 220, 1.4))
    red_cable(c, [(1900, 700), (1950, 900), (2100, YF)])
    c.new_path(); rrect(c, 1750, 520, 300, 560, 12); fill(c, C("3a3e48"))
    leo(F, 1100, YF, dict(face=1, kneel=1, expr="tired", blink=int(F.t * 2) % 2, ra=(1.6, .1)))
    nora(F, 850, YF, dict(face=1, expr="shock"))


# ================================================================ c09_n7 asleep, hand still pointing
@S("c09_n7")
def d49_asleep(F):
    """Leo asleep on the floor, arm still pointing; Nora kneels and shakes him; Pickle licks his face"""
    c = F.set("control_room", (1200, YF - 120, 1.8))
    sleeper(F, LEO, 1300, YF - 20, "lie")
    nora(F, 1500, YF, dict(face=-1, kneel=1, expr="worried", la=(1.2, .4)))
    pickle(c, 900, YF, .6, 1, F.t)
