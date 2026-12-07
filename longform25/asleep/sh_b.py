"""asleep c04–c06: the fun hour (highway bike, ice cream, World Cup goal) → the news map → Dad's plane (video call, sound OFF) →
the heist on Main Street (armored truck, orange earplugs, Victor Crane) → Pickle sneezes. Night everywhere."""
from kit import *
import copy

OWNER_NG = copy.copy(OWNER); OWNER_NG.extra = {k: v for k, v in OWNER.extra.items() if k != "glasses"}   # glasses read as an "8" on a sleeping face


def _rot(px, py, cx, cy, a):
    sn, co = math.sin(a), math.cos(a); dx, dy = px - cx, py - cy
    return cx + dx * co - dy * sn, cy + dx * sn + dy * co


def headpos(r):
    """real head centre (draw_char returns it before the torso lean)"""
    return _rot(*r["head"], *r["hip"], r["lean"])


def plug(c, r, f=0, a=1.):
    """orange foam earplug IN the ear: on the side edge of the head (profile = back edge), never on the face"""
    hx, hy = headpos(r); R = r["R"]
    for sd in ((-1, 1) if f == 0 else (-f,)):
        x = hx + sd * R * .96; y = hy + R * .12
        c.new_path(); ell(c, x, y, R * .19, R * .23); fill(c, C("1a1a1e"), a)
        c.new_path(); ell(c, x + sd * R * .02, y, R * .14, R * .18); fill(c, C(ORANGE), a)
        c.new_path(); ell(c, x + sd * R * .05, y - R * .07, R * .04, R * .05); fill(c, (1, 1, 1), .6 * a)
        glow(c, x, y, R * .55, ORANGE, .22 * a)


def go(F_, ch, x0, x1, t0=0., t1=None, plugs=True, **p):
    r, x = any_go(F_, ch, x0, x1, t0, t1, plugs=False, **p)
    if plugs: plug(F_.c, r, 1 if x1 >= x0 else -1)
    return r, x


def man(F_, ch, x, y=YF, p=None, h=None):
    p = dict(p or {}); r = crane_man(F_, ch, x, y, p, h, plugs=0); plug(F_.c, r, p.get("face", 0)); return r


def owner_asleep(F_, x=1760, y=1080):
    """ice cream man asleep behind his counter: bent forward, forearms on the counter top, head down on them (profile, eyes shut)"""
    br = .02 * math.sin(F_.t * 1.6)
    return F_.ch(OWNER_NG, x, y, dict(face=-1, blink=1, expr="tired", mouth="small", lean=-.7 + br * .5, tilt=.3 + br, la=(2.0, .3), ra=(2.2, .2)))


def night(F_, a=.22): tint(F_, (.05, .08, .2), a)


def leo_bike(F_, x, y=YF, s=1.17, f=1, expr="happy", ra=None, la=None, basket=True):
    r = ride(F_, LEO, x, y, s, f, expr, ra=ra, la=la); headphones(F_.c, r, f)
    if basket:                                                           # Pickle riding in the front basket
        c = F_.c; bx = x + f * 120 * s; by = y - 150 * s
        c.new_path(); rrect(c, bx - 40 * s, by - 10 * s, 80 * s, 50 * s, 8 * s); fill(c, C("b08a5a"))
        c.save(); c.rectangle(bx - 120 * s, by - 160 * s, 240 * s, 160 * s); c.clip(); pickle(c, bx - f * 20 * s, by + 40 * s, .42 * s, f, F_.t); c.restore()
    return r


def goal(c, x, yf, s=1., bulge=0.):
    """side-on goal: posts + net (bulges when the ball hits)"""
    w, h = 520 * s, 300 * s
    for k in range(9): line(c, [(x + k * w / 8, yf - h), (x + k * w / 8 + bulge * 40 * math.sin(k / 8 * math.pi), yf)], (1, 1, 1, .45), 3)
    for k in range(6): line(c, [(x, yf - h + k * h / 5), (x + w, yf - h + k * h / 5 + bulge * 30 * math.sin(k / 5 * math.pi))], (1, 1, 1, .45), 3)
    c.rectangle(x - 10 * s, yf - h, 20 * s, h); fill(c, (1, 1, 1)); c.rectangle(x - 10 * s, yf - h - 10 * s, w + 20 * s, 20 * s); fill(c, (1, 1, 1))


def sleeping_stands(F_, y0=560, rows=3, seed=5, h=220, n=11):
    """rows of seated fans asleep (heads tipped, scarves), drawn over the stadium stands"""
    r = random.Random(seed)
    for j in range(rows):
        y = y0 + j * h * .55
        for k in range(n):
            x = 90 + k * 2300 / n + (j % 2) * 100 + r.uniform(-20, 20)
            F_.ch(extra(seed * 30 + j * n + k, h), x, y, dict(face=r.choice([-1, 0, 1]), sit=1, blink=1, expr="tired", tilt=r.uniform(-.5, .5)), h)
        c = F_.c; c.rectangle(0, y - h * .12, 2400, h * .2); fill(c, C("2a2e3a"))


def flight_app(c, x, y, s=1., t=0., p=1., fuel_txt=None):
    """phone flight tracker: dark ocean map, dotted route, plane icon at p"""
    c.new_path(); rrect(c, x, y, 520 * s, 900 * s, 50 * s); fill(c, C("111318"))
    c.new_path(); rrect(c, x + 20 * s, y + 70 * s, 480 * s, 760 * s, 30 * s); fill(c, C("123a5a"))
    for k in range(9): line(c, [(x + 30 * s, y + 120 * s + k * 80 * s), (x + 490 * s, y + 120 * s + k * 80 * s)], (1, 1, 1, .06), 2)
    c.new_path(); ell(c, x + 90 * s, y + 700 * s, 70 * s, 110 * s); fill(c, C("3a6a4a")); c.new_path(); ell(c, x + 430 * s, y + 200 * s, 70 * s, 90 * s); fill(c, C("3a6a4a"))
    ax, ay, bx, by = x + 110 * s, y + 620 * s, x + 410 * s, y + 260 * s
    for k in range(20):
        q = k / 20; c.new_path(); c.arc(lerp(ax, bx, q), lerp(ay, by, q), 5 * s, 0, 7); fill(c, (1, 1, 1), .6)
    px, py = lerp(ax, bx, p), lerp(ay, by, p); glow(c, px, py, 60 * s, "ffcc3a", .5)
    c.save(); c.translate(px, py); c.rotate(-.88); c.scale(s, s)
    c.new_path(); c.move_to(0, -30); c.line_to(8, -6); c.line_to(34, 4); c.line_to(8, 6); c.line_to(6, 24); c.line_to(16, 32); c.line_to(-16, 32); c.line_to(-6, 24); c.line_to(-8, 6); c.line_to(-34, 4); c.line_to(-8, -6); c.close_path()
    c.restore(); fill(c, C("ffcc3a"))
    font(c, 34 * s); text(c, "FLIGHT 714", x + 40 * s, y + 50 * s, (1, 1, 1))
    if fuel_txt: font(c, 30 * s); text(c, "FUEL  " + fuel_txt, x + 40 * s, y + 880 * s, C("ff6a4a"))


# ================================================================ c04_n1 the fun hour
@S("c04_n1")
def c01_fun(F):
    """street: Leo jumps on his bike, Pickle in the basket, a huge grin; 'THE FUN HOUR'"""
    c = F.set("street_night", (1200, 760, 1.2), (1300, 760, 1.25))
    sleep_crowd(F, [300, 2100], YF, seed=31, h=330, kinds=["lean", "slump"])
    leo_bike(F, lerp(800, 1400, ramp(F.u, .6, F.D)), YF, expr="happy")
    night(F); c = F.screen(); big_word(c, W / 2, 220, "THE FUN HOUR", "ffe08a", fade_in(F.u, .3), 100)


@S("c04_n1", "bike")
def c02_highway(F):
    """the empty highway at night: Leo rides down the middle lane, hands off the bar, between parked cars"""
    xl = lerp(300, 1900, F.p); c = F.set("highway_night", (xl + 150, 820, 1.3))
    for k, (x, col) in enumerate(((600, "c84a3a"), (1300, "3a8ad8"), (2100, "f2c230"))): car_sleeper(c, x, 900, .9, 1, col, F.t + k)
    leo_bike(F, xl, 1170, expr="happy", la=(2.7, .5) if F.p > .4 else None)


@S("c04_n1", "sundae")
def c03_sundae(F):
    """ice cream shop: Leo stacks a sundae taller than his head in a glass on the counter; the owner snores face-down on the counter"""
    c = F.set("icecream_shop", (1300, 700, 1.5), (1330, 690, 1.55))
    r = owner_asleep(F)
    counter(c, 1090, 2400)
    hx, hy = headpos(r); zz(c, hx + 40, hy - 70, F.t, 1.1)
    hgt = lerp(60, 270, ramp(F.u, 0, F.D * .8)); sundae(c, 1270, 860, hgt)
    leo(F, 1010, YF, dict(face=0, expr="neutral", mouth="grin", look=(.9, -.5), ra=(2.3, .5)))


def counter(c, x0, x1, top=860):
    c.new_path(); rrect(c, x0, top, x1 - x0, 1100 - top + 120, 10); fill(c, C("f4f4f8"))
    for k in range(int((x1 - x0) / 90)): c.rectangle(x0 + 30 + k * 90, top + 50, 40, 400); fill(c, C("f8d8e4"), .6)
    c.rectangle(x0 - 10, top - 4, x1 - x0 + 20, 22); fill(c, C("d86a9a"))


def sundae(c, bx, top, hgt):
    """tall sundae in a footed glass standing on the counter top (y = top)"""
    c.new_path(); ell(c, bx, top - 6, 60, 10); fill(c, C("c8e4f4"), .9)                 # foot
    c.rectangle(bx - 9, top - 60, 18, 56); fill(c, C("c8e4f4"), .9)                       # stem
    c.new_path(); c.move_to(bx - 85, top - 150); c.line_to(bx + 85, top - 150); c.curve_to(bx + 80, top - 70, bx + 30, top - 58, bx, top - 58)
    c.curve_to(bx - 30, top - 58, bx - 80, top - 70, bx - 85, top - 150); fill(c, C("dceefa"), .85)                       # bowl
    c.save(); c.new_path(); c.move_to(bx - 85, top - 150); c.line_to(bx + 85, top - 150); c.curve_to(bx + 80, top - 70, bx + 30, top - 58, bx, top - 58)
    c.curve_to(bx - 30, top - 58, bx - 80, top - 70, bx - 85, top - 150); c.clip(); c.rectangle(bx - 90, top - 120, 180, 70); fill(c, C("7a4a30"), .7); c.restore()
    cols = ["f8f0d8", "7a4a30", "9ae8c8", "e86a8a", "f8b840", "c8a0e8", "f4e070"]
    n = int(hgt / 66) + 1
    for k in range(n):
        y = top - 160 - k * 66; c.new_path(); c.arc(bx + 6 * math.sin(k * 1.3), y, 64, 0, 7); fill(c, C(cols[k % 7]))
        c.new_path(); c.arc(bx + 6 * math.sin(k * 1.3) - 20, y - 22, 14, 0, 7); fill(c, (1, 1, 1), .35)
    yt = top - 160 - (n - 1) * 66
    c.new_path(); c.move_to(bx - 50, yt - 40); c.curve_to(bx - 20, yt - 90, bx + 20, yt - 90, bx + 50, yt - 40); fill(c, (1, 1, 1))    # cream
    c.new_path(); c.arc(bx, yt - 92, 16, 0, 7); fill(c, C("e83a3a")); line(c, [(bx, yt - 106), (bx + 10, yt - 130)], C("3a8a3a"), 3)
    line(c, [(bx - 82, top - 150), (bx - 60, top - 70)], (1, 1, 1, .6), 4)                # glass shine


@S("c04_n1", "note.")
def c04_note(F):
    """close: a sticky note on the back of the snoring owner's bald head: SORRY. I OWE YOU $12 — LEO (face stays clear)"""
    c = F.set("icecream_shop", (1720, 700, 2.6))
    r = owner_asleep(F)
    counter(c, 1090, 2400)
    hx, hy = headpos(r); R = r["R"]; q = ramp(F.u, .2, .6)
    zz(c, hx - 30, hy - 120, F.t, 1.0)
    c.save(); c.translate(hx + R * .45 + 95, hy - R * .75 - 42 - 160 * (1 - q)); c.rotate(.22)
    c.new_path(); rrect(c, -95, -66, 190, 132, 6); fill(c, C("fff27a")); c.rectangle(-95, -66, 190, 22); fill(c, C("f4e060"))
    font(c, 24); text(c, "SORRY.", -78, -16, INK); font(c, 19); text(c, "I OWE YOU $12", -78, 16, INK); text(c, "— LEO", -78, 48, C("c83a2a")); c.restore()


# ================================================================ c04_n2 the World Cup goal
@S("c04_n2")
def c05_pitch(F):
    """Leo walks out of the tunnel onto the floodlit pitch; players asleep on the grass"""
    c = F.set("stadium_lit", (1000, 860, 1.25), (1150, 860, 1.3))
    for k, x in enumerate((1400, 1900)): sleeper(F, extra(40 + k, 400), x, YF + 50, "lie", seed=k)
    leo_go(F, 500, 1100, 0, F.D * .9, y=YF + 60, h=380, expr="happy")
    pickle(c, lerp(380, 980, clamp(F.u / (F.D * .9))), YF + 60, .6, 1, F.t, run=.6)


@S("c04_n2", "sleeping")
def c06_stands(F):
    """the stands: rows of fans asleep in their seats, scarves on, a giant flag drooping"""
    c = F.set("stadium_lit", (1200, 620, 1.4), (1260, 620, 1.48))
    sleeping_stands(F)
    c = F.screen(); big_word(c, W / 2, 180, "90,000 SLEEPING FANS", "c8d0ff", pop(F, "c04_n2", "ninety"), 80)


@S("c04_n2", "score")
def c07_goal(F):
    """Leo kicks — the ball flies past the keeper asleep against the post — the net bulges"""
    c = F.set("stadium_lit", (1500, 900, 1.35))
    goal(c, 1800, YF + 40, 1.1, pulse(F.u, 1.0, .5))
    sleeper(F, extra(47, 400), 1840, YF + 40, "slump", 1)
    k = ramp(F.u, .2, .45)
    leo(F, 1150, YF + 40, dict(face=1, expr="determined", rl=(-.9 * pulse(F.u, .3, .3) + .2, .3), la=(1.0, .4), ra=(-.5, .4)), 380)
    q = ramp(F.u, .4, 1.0); bx = lerp(1260, 2060, q); by = YF - 60 * q - 200 * math.sin(math.pi * q * .8)
    football(c, bx, by, 28, F.t * 12 * (1 - q))


# ================================================================ c04_leo4 GOAL — silence
@S("c04_leo4")
def c08_celebrate(F):
    """Leo knee-slides, arms up, in front of the silent sleeping stands; GOOOAL then '...'"""
    c = F.set("stadium_lit", (1200, 800, 1.3))
    sleeping_stands(F, 520, 2, 9, 200)
    x = lerp(800, 1250, ramp(F.u, 0, 1.0))
    leo(F, x, YF + 60, dict(face=1, kneel=1, expr="happy", la=WAVE, ra=WAVE, mouth="open"), 380)
    c = F.screen(); txt = "GOOOAL!" if F.u < lt(F, "c04_leo4", "crowd") else "..."
    big_word(c, W / 2, 230, txt, "c6ff4a" if txt != "..." else "c8d0ff", 1, 120)


# ================================================================ c04_n3 the giant screen — the news
@S("c04_n3")
def c09_look_up(F):
    """from behind the goal: Leo looks up at the stadium's giant screen showing the news"""
    c = F.set("stadium_lit", (1200, 700, 1.15), (1200, 640, 1.25))
    big_screen(c, 1200, 330, 900, 480, lambda c_, x, y, w, h: _news_on_screen(c_, x, y, w, h, F.t))
    leo(F, 1200, YF + 80, dict(face=0, expr="raised", look=(0, -1)), 380)


def _news_on_screen(c, x, y, w, h, t):
    c.rectangle(x, y, w, h); fill(c, C("1a2a5a"))
    world_map(c, x + w * .35, y + h * .1, w * .6, h * .6, t)
    c.new_path(); ell(c, x + w * .18, y + h * .55, w * .07, h * .12); fill(c, INK)
    c.rectangle(x + w * .05, y + h * .62, w * .28, h * .2); fill(c, C("2a4ab0"))
    c.rectangle(x, y + h * .86, w, h * .14); fill(c, C("d83a3a")); font(c, h * .07); text(c, "BREAKING: THE WHOLE WORLD IS ASLEEP", x + 20, y + h * .955, (1, 1, 1))


@S("c04_n3", "anchor")
def c10_anchor(F):
    """TV studio: the news anchor asleep face-down on his desk (head on his folded arms), papers everywhere, Zs rising from him"""
    c = F.set("tv_studio", (1200, 760, 1.5), (1200, 760, 1.6))
    world_map(c, 800, 380, 800, 380, F.t)
    top = 860; br = .02 * math.sin(F.t * 1.6)
    q = dict(face=0, blink=1, expr="tired", mouth="small", tilt=.55 + br, la=(.3, .2), ra=(.3, .2))
    g = geo(NEWSM, 1200, YF, q); dy = (top - 22) - (g["head"][1] + g["R"] * .75)      # chin just above the forearms
    c.save(); c.rectangle(0, 0, 2400, top + 2); c.clip(); r = F.ch(NEWSM, 1200, YF + dy, q); c.restore()
    c.new_path(); ell(c, 1200, top - 30, 125, 58); fill(c, NEWSM.top); c.new_path(); ell(c, 1200, top - 62, 30, 22); fill(c, C("d8d8dc"))   # slumped shoulders
    c.new_path(); rrect(c, 850, top, 700, 240, 12); fill(c, C("2a3a6a")); c.rectangle(850, top, 700, 20); fill(c, C("4a5a9a"))
    for k in range(4): c.save(); c.translate(960 + k * 160 + (40 if k > 1 else 0), top - 4); c.rotate(.15 * (k - 1.5)); c.rectangle(-50, -6, 100, 10); fill(c, C("f4f4f4")); c.restore()
    for sd in (-1, 1):                                                                  # folded forearms lying on the desk top
        c.new_path(); rrect(c, 1200 + (-175 if sd < 0 else 0), top - 38, 175, 38, 19); fill(c, mix(NEWSM.top, (0, 0, 0), .15) if sd < 0 else NEWSM.top)
        c.new_path(); c.arc(1200 + sd * 178, top - 19, 19, 0, 7); fill(c, INK)
    hx, hy = r["head"]; R = r["R"]
    c.save(); c.new_path(); c.arc(hx, hy - R * .1, R * 1.6, 0, 7); c.clip(); F.ch(NEWSM, 1200, YF + dy, q); c.restore()   # head back over the arms
    zz(c, hx + R * .9, hy - R * .6, F.t, .9)


@S("c04_n3", "map.")
def c11_map(F):
    """full-screen live map: cities switch to ASLEEP one by one"""
    c = F.dark((.03, .04, .08))
    world_map(c, 200, 70, 1520, 760, F.t, asleep=1.)
    c.new_path(); rrect(c, 200, 850, 1520, 72, 10); fill(c, C("d83a3a"))
    font(c, 40); text(c, "LIVE  ·  EVERY CITY ON EARTH WENT QUIET AT 7:02 PM", 230, 900, (1, 1, 1))


# ================================================================ c05_n1 planes — Dad
@S("c05_n1")
def c12_ticker(F):
    """the red ticker: PLANES IN THE AIR 9,000 · EVERY PILOT ASLEEP; little plane icons fill the map"""
    c = F.dark((.03, .04, .08))
    world_map(c, 200, 40, 1520, 720, F.t, label=False)
    r = random.Random(3); n = int(ramp(F.u, .3, 2.5) * 60)
    for k in range(n):
        px, py = 240 + r.uniform(0, 1440), 70 + r.uniform(0, 660)
        c.save(); c.translate(px, py); c.rotate(r.uniform(0, 6.3)); c.new_path(); c.move_to(0, -14); c.line_to(5, 10); c.line_to(-5, 10); fill(c, C("ffcc3a")); c.restore()
    c.new_path(); rrect(c, 0, 790, W, 104, 0); fill(c, C("d83a3a"))
    font(c, 54); text(c, f"PLANES IN THE AIR: {int(9000 * ramp(F.u, .3, 2.5)):,}", 80, 862, (1, 1, 1))
    if F.u > lt(F, "c05_n1", "every"): text(c, "· EVERY PILOT ASLEEP", 1020, 862, C("fff27a"))


@S("c05_n1", "stomach")
def c13_stomach(F):
    """push in on Leo's face as it drops; 'DAD.'"""
    c = F.set("stadium_lit", (1200, YF - 280, 2.2), (1200, YF - 290, 3.0))
    leo(F, 1200, YF + 40, dict(face=0, expr="shock"), 380)
    c = F.screen(); big_word(c, W / 2, 220, "DAD.", "ff6a4a", pop(F, "c05_n1", "dad."), 130)


# ================================================================ c05_n2 the flight app
@S("c05_n2")
def c14_app(F):
    """the flight app: FLIGHT 714, a yellow plane over the middle of the ocean, a straight dotted line"""
    c = F.dark((.04, .05, .1)); glow(c, W / 2, H / 2, 700, "1a3a6a", .4)
    flight_app(c, 700, 60, 1., F.t, lerp(.45, .5, F.p), "1h 45m" if F.u > lt(F, "c05_n2", "fuel") else None)
    c = F.screen(); tag(c, 1300, 300, "STRAIGHT LINE", "8ad8ff", pop(F, "c05_n2", "straight"))


@S("c05_n2", "fuel")
def c15_fuel(F):
    """outside: the plane over the black ocean, fuel HUD counting"""
    c = F.set("sky_night", (1200, 700, 1.2))
    plane(c, lerp(900, 1500, F.p), 620, 1.0, 1, F.t)
    c = F.screen(); fuel(c, 720, 80, "1h 45m", 1, 1.2)


# ================================================================ c05_n3 video call, sound off
@S("c05_n3")
def c16_call(F):
    """Leo holds the phone up: CALLING DAD… ringing"""
    c = F.set("stadium_lit", (1200, YF - 260, 2.0))
    r = leo(F, 1200, YF + 40, dict(face=0, expr="worried", ra=(1.6, 2.0)), 380)
    phone_hand(c, r["hands"]["ra"], .9)
    c = F.screen(); tag(c, 1250, 260, "CALLING DAD…", "c6ff4a", .5 + .5 * (int(F.t * 2) % 2))


@S("c05_n3", "video")
def c17_screen(F):
    """the phone screen: video call, MUTED badge up top — Dad asleep in the cockpit, chin on his chest, breathing"""
    c = F.dark((.03, .03, .05))
    c.new_path(); rrect(c, 640, 30, 640, 960, 60); fill(c, C("111318"))
    X, Y, Wd, Hd = 670, 100, 580, 820

    def cast(c_):
        br = math.sin(F.t * 1.6); rr = random.Random(2)
        for px, pw in ((560, 300), (900, 330)):                                           # windscreen panes: night sky over the sea
            c_.save(); c_.new_path(); rrect(c_, px, 478, pw, 84, 18); c_.clip()
            g = cairo.LinearGradient(0, 478, 0, 562); g.add_color_stop_rgb(0, *C("0a1030")); g.add_color_stop_rgb(.7, *C("2a3a6a")); g.add_color_stop_rgb(.71, *C("1a2a48")); g.add_color_stop_rgb(1, *C("0a1424"))
            c_.set_source(g); c_.paint()
            for _ in range(25): c_.new_path(); c_.arc(px + rr.uniform(0, pw), 482 + rr.uniform(0, 50), rr.uniform(1, 3), 0, 7); fill(c_, (1, 1, 1), rr.uniform(.4, .9))
            c_.restore(); c_.new_path(); rrect(c_, px, 478, pw, 84, 18); c_.set_source_rgb(*C("3a3e48")); c_.set_line_width(14); c_.stroke()
        c_.new_path(); c_.arc(1120, 500, 14, 0, 7); fill(c_, C("f4f0d8"))
        plane_seat(c_, 760, 1330, 640, "3a3e48")
        r = draw_char(c_, DAD, 760, 1330 + 3 * br, 640, dict(face=1, sit=1, blink=1, expr="tired", mouth="small", tilt=.95 + .03 * br,
                                                              la=(.55, .9), ra=(.45, 1.0), noshadow=1), F.t)
        yk = (1010, 1040)                                                                 # control yoke in front of him
        line(c_, [(yk[0] + 120, 1400), (yk[0] + 40, yk[1] + 20)], C("3a3e48"), 26)
        c_.new_path(); rrect(c_, yk[0] - 20, yk[1] - 10, 90, 34, 14); fill(c_, C("2a2e38"))
        for sd in (-1, 1): c_.new_path(); rrect(c_, yk[0] - 26 + (0 if sd < 0 else 80), yk[1] - 60, 26, 90, 12); fill(c_, C("2a2e38"))
        for k in range(6):                                                                # blinking panel lights
            on = (int(F.t * 2 + k * .7) % 2) == 0
            c_.new_path(); c_.arc(1120 + k * 40, 600 + (k % 2) * 30, 9, 0, 7); fill(c_, C(["e84a3a", "4ae88a", "e8c040"][k % 3]), 1 if on else .25)
        zz(c_, r["head"][0] + 90, r["head"][1] - 60, F.t, 1.6)
    mini_scene(c, X, Y, Wd, Hd, "cockpit", cast, (880, lerp(830, 815, F.p), lerp(3.05, 3.3, F.p)))
    c.new_path(); rrect(c, X, Y, Wd, 76, 0); fill(c, (0, 0, 0), .45)
    font(c, 30); text(c, "DAD", X + 26, Y + 50, (1, 1, 1)); font(c, 20); text(c, "VIDEO  " + f"{int(F.u) // 60:02d}:{int(F.u) % 60:02d}", X + 110, Y + 48, (1, 1, 1, .7))
    c.new_path(); rrect(c, X + Wd - 190, Y + 18, 170, 42, 21); fill(c, C("d83a3a"))
    line(c, [(X + Wd - 168, Y + 30), (X + Wd - 150, Y + 48)], (1, 1, 1), 4); line(c, [(X + Wd - 168, Y + 48), (X + Wd - 150, Y + 30)], (1, 1, 1), 4)
    font(c, 24); text(c, "MUTED", X + Wd - 134, Y + 48, (1, 1, 1))


# ================================================================ c05_leo5 wake up, Dad
@S("c05_leo5")
def c18_shout_phone(F):
    """Leo shouts into the phone, tears in his eyes"""
    c = F.set("stadium_lit", (1200, YF - 290, 2.5))
    r = leo(F, 1200, YF + 40, dict(face=0, expr="sad", mouth="open", ra=(1.6, 2.0)), 380)
    phone_hand(c, r["hands"]["ra"], .9); tears(c, r["head"], r["R"], F.t)


# ================================================================ c05_n4 wake up the planet
@S("c05_n4")
def c19_alone(F):
    """huge pull-out: Leo alone in the middle of the stadium, 90,000 asleep around him"""
    z = lerp(2.2, 1.0, ease(F.p)); c = F.set("stadium_lit", (1200, lerp(YF - 110, 780, ease(F.p)), z))
    sleeping_stands(F, 560, 2, 9, 200)
    leo(F, 1200, YF + 40, dict(face=0, expr="sad"), 330)
    pickle(c, 1300, YF + 40, .42, -1, F.t)


@S("c05_n4", "battery")
def c20_batt70(F):
    """HUD: battery 70%"""
    c = F.set("stadium_lit", (1200, YF - 270, 2.3))
    leo(F, 1200, YF + 40, dict(face=0, expr="worried"), 380)
    c = F.screen(); battery(c, 690, 120, 70, 1.3)


@S("c05_n4", "only")
def c21_planet(F):
    """graphic: the Earth turning, grey hum rings over every continent; tiny Leo stands on top"""
    c = F.dark((.02, .03, .07)); _stars_s(c, F.t)
    cx, cy, R = W / 2, 1300, 760
    c.new_path(); c.arc(cx, cy, R, 0, 7); fill(c, C("1e4a8a"))
    for k in range(7):
        a = k * .9 + F.t * .08; x = cx + R * .8 * math.cos(a - 1.57); y = cy + R * .3 * math.sin(a - 1.57) - 220
        if x < cx - R * .9 or x > cx + R * .9: continue
        c.new_path(); ell(c, x, y + 120, 120, 70); fill(c, C("3a7a4a")); hum_waves(c, x, y + 120, F.t + k, .6, .8)
    leo(F, cx, cy - R + 6, dict(face=0, expr="determined"), 240)
    big_word(c, W / 2, 200, "WAKE UP THE PLANET", "ffe08a", pop(F, "c05_n4", "entire"), 90)


def _stars_s(c, t):
    r = random.Random(4)
    for _ in range(160): c.new_path(); c.arc(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 3), 0, 7); fill(c, (1, 1, 1), r.uniform(.3, .9))


# ================================================================ c06_n1 a car is moving
def beams(c, ox, t, a=1., L=1300):
    """two headlight cones from a car off-screen right, sweeping slowly"""
    sw = .10 * math.sin(t * 2.2)
    for k, oy in enumerate((1010, 1050)):
        an = math.pi + (-.10 + k * .06) + sw; hw = .16
        p1 = (ox + L * math.cos(an - hw), oy + L * math.sin(an - hw)); p2 = (ox + L * math.cos(an + hw), oy + L * math.sin(an + hw))
        g = cairo.LinearGradient(ox, oy, ox - L, oy); g.add_color_stop_rgba(0, 1, .96, .78, .45 * a); g.add_color_stop_rgba(1, 1, .96, .78, 0)
        c.new_path(); c.move_to(ox, oy); c.line_to(*p1); c.line_to(*p2); c.close_path(); c.set_source(g); c.fill()
        glow(c, ox, oy, 90, "fff4c8", .8 * a)


@S("c06_n1")
def c22_walk_home(F):
    """Main Street: Leo pushes his bike home past sleepers slumped on the bank steps and lying on the sidewalk; at the end headlights sweep in"""
    c = F.set("main_street", (900, 780, 1.3), (1060, 780, 1.35))
    sleeper(F, extra(411, 330), 1270, 1020, "slump", -1, 330, seed=1)                  # sitting asleep on the bank steps
    sleeper(F, extra(413, 330), 1530, 1020, "slump", -1, 330, seed=3, z=False)              # second sleeper on the steps
    x = lerp(280, 820, F.p); bike(c, x + 90, YF, 1.17, 1, None, F.t, 0, F.t * 4)
    leo_go(F, 280, 820, 0, F.D, expr="sad")
    q = ramp(F.p, .6, 1.)
    if q > 0:                                                                             # "a car is moving": its nose rolls in from the right, lamps on
        from props import car
        cx = lerp(1990, 1800, q); car(c, cx, YF + 20, 1.2, -1, "8a2a2a", F.t, 40)
        beams(c, cx - 250, F.t, 1.7 * q, 1100)


@S("c06_n1", "moving.")
def c23_headlights(F):
    """headlight beams sweep in from the right across the sleepers; Leo ducks behind a parked car (car between him and the light)"""
    c = F.set("main_street", (1200, 800, 1.3))
    sleeper(F, extra(415, 330), 1560, 1020, "slump", -1, 330, seed=2, z=False)
    car_sleeper(c, 1150, YF + 10, 1.2, 1, "4ab06a", F.t)
    beams(c, 2150 - 260 * ease(F.p), F.t)                                                # the moving car's lamps, beams sweeping
    leo(F, 720, YF, dict(face=1, kneel=1, expr="shock", look=(1, -.2)))


@S("c06_n1", "armored")
def c24_truck_rolls(F):
    """an armored truck rolls slowly down Main Street, steering around the sleepers"""
    c = F.set("main_street", (1300, 800, 1.15))
    sleep_crowd(F, [700, 1100], YF - 10, seed=42, h=320, kinds=["stand", "lean"])
    x = lerp(2700, 1500, F.p); armored_truck(c, x, YF + 40, .95, -1, F.t, 300)
    glow(c, x - 330, YF - 60, 300, "fff4c8", .3)


@S("c06_n1", "stops")
def c25_truck_bank(F):
    """the truck stops at the CITY BANK steps"""
    c = F.set("main_street", (1150, 760, 1.15), (1150, 760, 1.22))
    armored_truck(c, lerp(1500, 1350, ramp(F.u, 0, .8)), YF + 40, .95, -1, F.t, 300 * (1 - ramp(F.u, 0, .8)))


# ================================================================ c06_n2 six men, orange earplugs, gold
@S("c06_n2")
def c26_men_out(F):
    """six men in black step out from behind the armored truck (rear doors open) and line up in front of it"""
    c = F.set("main_street", (1300, 780, 1.25))
    for k in range(6):                                                                    # walk on the far side of the truck, then step out past its nose
        t0 = .2 + k * .25; x1 = 640 + k * 130
        if F.u > t0: go(F, MEN[k % 2], 2150, x1, t0, t0 + 1.4, y=YF)
    armored_truck(c, 1750, YF + 40, .95, -1, F.t, doors=1)


@S("c06_n2", "orange")
def c27_plug_close(F):
    """close on a man's head in profile: bright orange earplug pushed into his ear on the side of the head"""
    c = F.set("main_street", (1200, YF - 330, 3.2))
    man(F, MAN1, 1200, YF, dict(face=1, expr="smug", look=(1, 0)))
    c = F.screen(); tag(c, 700, 300, "EARPLUGS", ORANGE, fade_in(F.u, .3))


@S("c06_n2", "walk")
def c28_into_bank(F):
    """the men stroll up to the bank door in single file, spaced out, past a sleeping guard"""
    c = F.set("main_street", (1150, 780, 1.25), (1150, 760, 1.3))
    sleeper(F, GUARD, 850, YF - 60, "slump", 1)
    for k in range(4): go(F, MEN[k % 2], 1700 + k * 200, 1180 + k * 170, 0, F.D, y=YF - 70)


@S("c06_n2", "gold")
def c29_gold(F):
    """men carry gold bars in both hands from the bank to the open rear doors of the truck, where more bars are stacked"""
    c = F.set("main_street", (1350, 780, 1.25))
    tx = 1930; armored_truck(c, tx, YF + 40, .95, 1, F.t, doors=1)
    rx = tx - 340 * .95                                                                   # rear opening (cut-away): dark cargo hold with stacked bars
    c.rectangle(rx + 4, YF + 40 - 312, 118, 220); fill(c, C("1a1e1a")); c.rectangle(rx + 4, YF + 40 - 96, 118, 8); fill(c, C("3a3e3a"))
    gold_bars(c, rx + 63, YF + 40 - 96, 6, .62); gold_bars(c, rx + 63, YF + 40 - 140, 3, .62)
    for k in range(3):
        x0 = 880 + k * 175
        r = go(F, MEN[k % 2], x0, x0 + 120, 0, F.D, la=(1.15, .95), ra=(1.25, .85))[0]
        (ax, ay), (bx_, by_) = r["hands"]["la"], r["hands"]["ra"]
        gold_bars(c, (ax + bx_) / 2 + 30, max(ay, by_) + 16, 2, .9)


# ================================================================ c06_n3 Victor Crane
@S("c06_n3")
def c30_black_car(F):
    """a black car stops; the door opens; a man in a grey suit steps out"""
    c = F.set("main_street", (900, 780, 1.4))
    from props import car
    car(c, 700, YF + 10, 1.3, 1, "1a1a20", F.t, 0)
    go(F, CRANE, 800, 1050, .6, F.D, expr="smug")


@S("c06_n3", "victor")
def c31_crane_card(F):
    """close: Crane smiles at the bank, adjusting his cuffs; name card"""
    c = F.set("main_street", (1150, YF - 300, 2.4), (1150, YF - 300, 2.55))
    man(F, CRANE, 1150, YF, dict(face=0, expr="smug", la=(1.1, 1.8), ra=(.9, 1.7)))
    c = F.screen(); name_card(c, 1300, 640, "VICTOR CRANE", "OWNER, CRANE TELECOM", ORANGE, fade_in(F.u, .2))


@S("c06_n3", "company")
def c32_towers(F):
    """insert: CRANE TELECOM logo over phone towers across the country map"""
    c = F.dark((.04, .05, .1))
    c.new_path(); ell(c, W / 2, 600, 760, 330); fill(c, C("1e2e4a"))
    r = random.Random(9)
    for k in range(int(ramp(F.u, 0, 2.0) * 26)):
        x, y = W / 2 + r.uniform(-650, 650), 600 + r.uniform(-250, 250)
        line(c, [(x - 16, y + 30), (x, y - 30), (x + 16, y + 30)], C("c8ccd4"), 4); glow(c, x, y - 30, 30, ORANGE, .6)
    big_word(c, W / 2, 160, "CRANE TELECOM", ORANGE, fade_in(F.u, .1), 100)


# ================================================================ c06_crane1 the plan
@S("c06_crane1")
def c33_speech(F):
    """Crane spreads his arms to his men on the bank steps"""
    c = F.set("main_street", (1150, 760, 1.3), (1150, 740, 1.42))
    man(F, CRANE, 1150, YF - 60, dict(face=0, expr="smug", la=(2.3, .3), ra=(2.3, .3)))
    for k, x in enumerate((700, 860, 1440, 1600)): man(F, MEN[k % 2], x, YF + 10, dict(face=1 if x < 1150 else -1, expr="smug"))


@S("c06_crane1", "banks")
def c34_list(F):
    """graphic: Crane's list — BANKS ✓ MUSEUM AIRPORT VAULT — ticking off"""
    c = F.dark((.05, .04, .04))
    c.new_path(); rrect(c, 560, 120, 800, 840, 20); fill(c, C("f4ecd8"))
    font(c, 60); text(c, "TONIGHT", 820, 230, C("1a1a1a"))
    for k, (w, item) in enumerate((("banks", "BANKS"), ("museum.", "MUSEUM"), ("airport", "AIRPORT VAULT"))):
        a = pop(F, "c06_crane1", w); font(c, 54); text(c, item, 700, 380 + k * 170, (0, 0, 0, a))
        if a > 0: line(c, [(640, 360 + k * 170), (660, 380 + k * 170), (690, 330 + k * 170)], C("d83a3a"), 8)
    gold_bars(c, 1200, 920, 3)


# ================================================================ c06_n4 the hum was no accident — sneeze
@S("c06_n4")
def c35_hiding(F):
    """Leo hides behind a parked car with Pickle, peeking at the men; 'NOT AN ACCIDENT'"""
    c = F.set("main_street", (700, YF - 200, 2.0))
    leo(F, 760, YF, dict(face=1, kneel=1, expr="shock", look=(1, 0)))
    pickle(c, 560, YF, .6, 1, F.t)
    car_sleeper(c, 1060, YF + 20, 1.3, 1, "4ab06a", F.t)
    c = F.screen(); stamp(c, "NOT AN ACCIDENT", pop(F, "c06_n4", "accident."), "ff4a3a", 160)


@S("c06_n4", "pickle")
def c36_sneeze(F):
    """close: Pickle's nose twitches… ACHOO!"""
    c = F.set("main_street", (700, YF - 80, 3.2))
    sn = pulse(F.u, F.D - .5, .3)
    pickle(c, 700, YF + 30, 1.1, 1, F.t, look=(0, -1 if sn else 0))
    c = F.screen()
    if F.u > F.D - .7: big_word(c, W / 2, 260, "ACHOO!", "fff27a", 1, 130); shake(F, 10, F.D - .7)


# ================================================================ c06_crane2 get him
@S("c06_crane2")
def c37_get_him(F):
    """every man turns; Crane points at Leo: 'Get him.'"""
    c = F.set("main_street", (1250, 780, 1.25), (1250, 760, 1.32))
    gt = F.u > lt(F, "c06_crane2", "get"); q = dict(face=-1, expr="angry" if gt else "smug")
    if gt: q["ra"] = (1.6, .1)
    man(F, CRANE, 1400, YF - 60, q)
    for k, x in enumerate((1700, 1850, 2000)): man(F, MEN[k % 2], x, YF + 10, dict(face=-1, expr="angry"))
    leo(F, 780, YF, dict(face=1, expr="shock")); pickle(c, 640, YF, .6, 1, F.t)
