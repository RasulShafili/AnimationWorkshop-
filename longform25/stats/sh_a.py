"""stats c01–c02: subway cold open (40 red panels, falling departure board) and the origin (gamer Jay, storm, spark, mom's panel, dog)."""
from slib import *

PF = 1100            # subway platform walking line
BX, BY = 1900, 470   # departure board centre (hanging)
# danger group under the board: (id, x, y) two rows, back row offset by half a gap
GROUP = [(20 + k, 1610 + k * 120, 1072) for k in range(6)] + [(30 + k, 1550 + k * 120, 1125) for k in range(7)]
NEAR = [(2, 260, 1085), (3, 420, 1120), (4, 980, 1080), (5, 1130, 1122), (6, 1290, 1090)]
KINDS = ["phone", "coffee", "chat", "phone", "look", "chat", "phone"]


def gpose(i, F_, f=None):
    return idle(F_, i, KINDS[i % len(KINDS)], f)


def group_people(F_, move=0., stare=0., hop=0.):
    """the 13 people under the board; move 0..1 = they step left out from under it; stare = they turn to Jay (left)"""
    out = []
    for i, x, y in GROUP:
        dx = -820 * move - (i % 3) * 30 * move
        if 0 < move < 1:
            p = walk_pose(abs(dx), -1, 340, expr="worried")
        elif stare > 0:
            p = dict(face=-1, expr=["shock", "raised", "neutral"][i % 3], look=(-1, 0), la=DOWN, ra=(.4 + .3 * (i % 2), .6) if i % 4 == 0 else DOWN)
        else: p = gpose(i, F_)
        if hop: p["bob"] = -abs(math.sin(F_.t * 9 + i)) * 26 * hop; p["expr"] = "shock"
        out.append((i, x + dx, y, p))
    return out


def near_people(F_):
    return [(i, x, y, gpose(i, F_)) for i, x, y in NEAR]


def board(F_, swing=None, sparks=0.):
    sw = .02 * math.sin(F_.t * 1.7) if swing is None else swing
    dep_board(F_.c, BX, BY, 1., F_.t, sw, sparks=sparks)


# ================================================================ c01 cold open
@shot(None, 0, 0.)
def a01_rush(F):
    """wide: rush hour, people streaming both ways, board hanging, slow push"""
    c = F.set("subway", (1150, 700, 1.0), (1200, 720, 1.08))
    board(F)
    ppl = near_people(F) + group_people(F)
    for k in range(6):                                                    # walkers crossing in both directions
        f = 1 if k % 2 else -1; x0 = 200 + k * 380 if f > 0 else 2300 - k * 330; d = 230 * F.u + k * 40
        ppl.append((50 + k, x0 + f * 230 * F.u, 1135 + (k % 3) * 6, walk_pose(d, f, 340, la=(.12, .08) if k % 3 else (1.15, 1.35))))
    crowd_people(F, ppl, huds=False)
    if F.u < .9: train_pass(c, 2600 + 6000 * F.u, F.t)                     # hook: a train blasts past and reveals the platform
    c = F.screen(); stamp(c, "RUSH HOUR · 8:14 AM", fade_in(F.u, .8), "ffd24a")


@S("c01_n1", "three")
def a02_count(F):
    """higher, wider feel: the crowd + counter 3,000"""
    c = F.set("subway", (700, 760, 1.25), (820, 760, 1.32))
    board(F)
    ppl = near_people(F) + [(60 + k, 120 + k * 150 + 30 * math.sin(k), 1090 + (k % 2) * 40, gpose(60 + k, F)) for k in range(9)]
    for k in range(3):
        ppl.append((70 + k, 300 + k * 400 + 200 * F.u, 1140, walk_pose(200 * F.u + k * 50, 1, 340)))
    crowd_people(F, ppl, huds=False)
    c = F.screen()
    font(c, 110); v = counter_val(F.u, 0, min(1.2, F.D * .7), 0, 3000) + " PEOPLE"; big_word(c, W / 2, 210, v, "ffffff", fade_in(F.u, 0), 104)


@S("c01_n1", "above")
def a03_pop(F):
    """panels pop in one by one above every head; Jay (left) looks up"""
    c = F.set("subway", (900, 780, 1.3), (960, 770, 1.36))
    board(F)
    ppl = near_people(F) + [(i, x, y, gpose(i, F)) for i, x, y in GROUP[:4]]
    rj = F.ch(JAY, 640, 1115, dict(face=1, expr="shock" if F.u > .5 else "neutral", look=(.5, -.8), ra=(.15, .1), la=(.15, .1)))
    eye_glow(F, rj, ramp(F.u, .1, .6), f=1)
    order = {i: k for k, (i, *_ ) in enumerate(sorted(ppl, key=lambda q: q[1]))}
    crowd_people(F, ppl, pop_fn=lambda i: clamp((F.u - .25 - order[i] * .16) / .25), hud_s=.9)


@S("c01_n2")
def a04_stats(F):
    """close-up of one commuter: his full panel builds row by row on the words (Name. Level. Health. Strength. Luck.)"""
    c = F.set("subway", (1130, 820, 1.75), (1150, 815, 1.85))
    p = idle(F, 5, "coffee", -1); r = F.ch(extra(5, 350), 1130, 1122, p, 350)
    w = ["name", "level", "health", "strength", "luck"]
    n = sum(1 for k, x in enumerate(w) if F.t >= tw_("c01_n2", x)) - 1
    rows = {-1: -1, 0: 0, 1: 1, 2: 2, 3: 3, 4: 5}[n]
    if rows >= 0: hud(c, r["head"][0], r["top"] - 6, x_info(5) | dict(lv=34, hp=88, str=41, iq=104, luck=77), s=1.05, t=F.t, rows=rows, pop=clamp((F.t - tw_("c01_n2", "name")) / .25))


@S("c01_n2", "like")
def a05_game(F):
    """everyone is a character: a jogger, a kid bouncing, a grandma — panels following them"""
    c = F.set("subway", (1150, 860, 1.5), (1250, 860, 1.55))
    xj = 600 + 520 * F.u; rj = F.ch(extra(11, 345), xj, 1120, walk_pose(520 * F.u, 1, 345, run=True))
    hud(c, rj["head"][0], rj["top"] - 6, info("Ivy", 22, 97, 58, 101, 64), s=.85, t=F.t, rows=5)
    kb = -abs(math.sin(F.t * 6)) * 40
    rk = F.ch(extra(12, 230), 1400, 1110, dict(face=-1, bob=kb, la=(2.5, .4), ra=(2.4, .3), expr="happy"), 230)
    hud(c, rk["head"][0], rk["top"] - 6, info("Leo", 3, 100, 12, 96, 99), s=.75, t=F.t, rows=2)
    rg = F.ch(GRANDMA, 1700, 1100, dict(face=-1, ra=(.3 + .1 * math.sin(F.t * 2), .4), expr="happy"), 340)
    hud(c, rg["head"][0], rg["top"] - 6, info("Rose", 78, 64, 18, 120, 51), s=.85, t=F.t, rows=5)
    c = F.screen(); tag(c, 420, 140, "LIKE A VIDEO GAME", "7ad8ff", fade_in(F.u, .2), 40)


@S("c01_n2", "only")
def a06_jay(F):
    """Jay close-up, eyes glowing; nobody else sees anything (people stare at phones)"""
    c = F.set("subway", cu(700, 1115, 2.3), cu(700, 1115, 2.45))
    F.ch(extra(3, 340), 470, 1120, idle(F, 3, "phone", 1), 340)
    r = F.ch(JAY, 700, 1115, dict(face=0, expr="neutral", look=(math.sin(F.t * 1.3) * .9, -.4), la=(.18, .15), ra=(.25, .5 + .2 * math.sin(F.t * 2))))
    eye_glow(F, r, 1)
    c = F.screen(); name_card(c, 80, 70, "JAY", "you. 13 years old.", "ffb43a", fade_in(F.u, .25))


@S("c01_n3")
def a07_far(F):
    """camera whips right toward the far end; the board's group: panels turn red in a cascade from left to right"""
    q = ramp(F.u, 0, .6)
    c = F.set("subway", (lerp(900, 1850, q), 745, 1.28), (1870, 745, 1.32))
    board(F)
    ppl = group_people(F)
    crowd_people(F, ppl, red_fn=lambda i: 0., hud_s=.75)
    if F.u < .55:                                                          # whip blur lines
        c = F.screen(); r = random.Random(int(F.t * 30))
        for k in range(20): y = r.uniform(0, H); line(c, [(0, y), (W, y)], (1, 1, 1, .08), r.uniform(4, 20))


@S("c01_n3", "forty")
def a08_red(F):
    c = F.set("subway", (1880, 745, 1.35), (1890, 745, 1.4))
    board(F)
    ppl = group_people(F)
    order = {i: k for k, (i, x, y) in enumerate(sorted(GROUP, key=lambda q: q[1]))}
    crowd_people(F, ppl, red_fn=lambda i: clamp((F.u - .1 - order[i] * .07) / .15), hud_s=.75)
    c = F.screen(); glow(c, W / 2, H / 3, 900, "ff2a2a", .12 * ramp(F.u, .3, 1.2) * (.6 + .4 * math.sin(F.t * 14)))
    if F.t > tw_("c01_n3", "forty", 2): tag(c, 330, 170, "40 PEOPLE", "ff5a5a", fade_in(F.t, tw_("c01_n3", "forty", 2)), 44)


@S("c01_n3", "danger")
def a09_bolt(F):
    """insert: the board's ceiling plate — one bolt is turning out, dust trickles (the visible cause)"""
    bolt_insert(F, loose=ramp(F.u, 0, F.D * .8), sparks=0)
    c = F.screen(); tag(c, 1560, 180, "BOLT 4 / 4 — LOOSE", "ff5a5a", fade_in(F.u, .35), 40)


@S("c01_jay1")
def a10_shout(F):
    """Jay runs to the group waving both arms and shouting"""
    c = F.set("subway", (lerp(900, 1200, F.p), 780, 1.4))
    x = 640 + 560 * F.p
    p = walk_pose(560 * F.p, 1, 350, run=True, expr="shock")
    p["la"] = (2.7 + .25 * math.sin(F.t * 12), .5)                         # waving arm while running (outside the face)
    rj = F.ch(JAY, x, 1112, p)
    ppl = [(i, xx, y, gpose(i, F)) for i, xx, y in GROUP if xx < 1900]
    crowd_people(F, ppl, red_fn=lambda i: 1., hud_s=.75)
    board(F)


@S("c01_jay1", "now")
def a11_now(F):
    """Jay close: shouting, pointing up at the board"""
    c = F.set("subway", cu(1250, 1112, 2.1), cu(1250, 1112, 2.2))
    F.ch(JAY, 1250, 1112, dict(face=1, expr="angry", mouth="open", ra=(2.5 + .08 * math.sin(F.t * 9), .25), la=(.6, 1.2), look=(1, -.6)))
    c = F.screen(); big_word(c, 1450, 220, "MOVE!", "ff5a5a", fade_in(F.u, .05), 120, scale=1 + .08 * pulse(F.u, .1, .3))


@S("c01_n4")
def a12_stare(F):
    """the group turns and stares at Jay like he's crazy"""
    c = F.set("subway", (1700, 745, 1.35))
    board(F)
    F.ch(JAY, 1340, 1112, dict(face=1, expr="angry", ra=(2.5, .25), la=(.5, .9 + .3 * math.sin(F.t * 6)), look=(1, -.5)))
    crowd_people(F, group_people(F, stare=1), red_fn=lambda i: 1., hud_s=.75)
    c = F.screen()
    tag(c, 640, 150, "WHO IS THIS KID?", "ffd24a", fade_in(F.u, .5), 40)


@S("c01_n4", "move")
def a13_move(F):
    """they shrug and step left, out from under the board; the board starts to swing, sparks at the rod"""
    c = F.set("subway", (1600, 750, 1.3))
    m = ramp(F.u, .05, F.D * .95) / 1
    board(F, swing=.03 * math.sin(F.t * 5) * ramp(F.u, 0, F.D), sparks=.6 * ramp(F.u, F.D * .5, F.D))
    F.ch(JAY, 1000, 1112, dict(face=1, expr="worried", la=(.9 + .2 * math.sin(F.t * 7), 1.0), look=(1, -.3)))
    crowd_people(F, group_people(F, move=clamp(F.u / max(F.D, .1))), red_fn=lambda i: 1 - .3 * m, hud_s=.75)


@S("c01_n4", "four")
def a14_count(F):
    """4-3-2-1 over the empty spot under the swinging board; the board rips off at 'rips' (next shot)"""
    c = F.set("subway", (1900, 640, 1.5), (1900, 620, 1.6))
    board(F, swing=.06 * math.sin(F.t * 7), sparks=1)
    c = F.screen()
    n = 4 - int(F.u / max(F.D, .1) * 4); big_word(c, 380, 330, str(max(1, n)), "ffd24a", 1, 170, scale=1 + .15 * (1 - (F.u * 4 / max(F.D, .1)) % 1))


@S("c01_n4", "rips")
def a15_fall(F):
    """the board falls and smashes into the empty floor; shake, debris, dust; the people (left) flinch"""
    c = F.set("subway", (1650, 740, 1.25))
    t0 = .35; d = max(0, F.u - t0); th = t0 + math.sqrt(2 * (PF - 65 - BY) / 2600); shake(F, 22, th, th + .6)
    y = min(BY + .5 * 2600 * d * d, PF - 75 + 10)
    hit = BY + .5 * 2600 * d * d >= PF - 65
    crowd_people(F, group_people(F, move=1, hop=1 if hit else 0), red_fn=lambda i: .7, hud_s=.75)
    dep_board(c, BX, y, 1., F.t, .08 * math.sin(F.t * 9) if not d else (.04 if hit else .1), rods=(0, 0) if d else (1, 0), sparks=1 if not hit else 0, broken=1 if hit else 0)
    debris(c, BX, PF, F.u, th, n=26)
    if hit: flash(F, th, .18)


@S("c01_n5")
def a16_green(F):
    """the panels flip back to green one by one; people film the smashed board"""
    c = F.set("subway", (1500, 750, 1.3), (1560, 750, 1.34))
    dep_board(c, BX, PF - 65, 1., F.t, .04, rods=(0, 0), broken=1)
    ppl = []
    for i, x, y, p in group_people(F, move=1):
        p = dict(face=1, expr="shock", look=(1, .3));
        if i % 2: p.update(ra=(1.2, .9), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.1, rec=True)})
        ppl.append((i, x, y, p))
    order = {i: k for k, (i, *_ ) in enumerate(ppl)}
    crowd_people(F, ppl, red_fn=lambda i: 1 - clamp((F.u - .2 - order[i] * .08) / .2), hud_s=.75)


@S("c01_n5", "nobody")
def a17_crowd_looks(F):
    """everyone turns to Jay; he scratches his neck awkwardly; phones point at him"""
    c = F.set("subway", (1050, 800, 1.45))
    rj = F.ch(JAY, 760, 1112, dict(face=1, expr="worried", la=(2.55, 1.75 + .2 * math.sin(F.t * 7)), ra=DOWN, look=(1, 0), tilt=-.06))
    ppl = []
    for k, (i, x, y) in enumerate(GROUP[:7]):
        p = dict(face=-1, expr=["raised", "happy", "shock"][k % 3], look=(-1, 0))
        if k % 2 == 0: p.update(ra=(1.2, .9), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.1, rec=True)})
        ppl.append((i, 980 + k * 110, y, p))
    crowd_people(F, ppl, hud_s=.75)
    c = F.screen(); tag(c, 1500, 180, "HOW DID HE KNOW?", "ffd24a", fade_in(F.u, .4), 40)


@S("c01_n5", "three")
def a18_homework(F):
    """3 weeks earlier (rewind look): Jay at his desk gaming, homework covered by snacks + controller, big red F"""
    c = F.set("bedroom", (1150, 860, 1.6), (1170, 860, 1.66))
    table_between(F, 1200, 1600, YF)
    ty = table_top_y(YF)
    game_tv(c, 1430, ty - 120, 300, 180, F.t)
    c.save(); c.translate(1290, ty - 4); c.rotate(-.06); c.new_path(); rrect(c, -70, -8, 140, 10, 2); fill(c, C("f6f4ec")); c.restore()   # homework sheet on the desk
    sit_side(F, JAY, 1080, YF, 1, p=dict(expr="happy", look=(1, -.2), la_to=(1255, ty - 16 + 6 * math.sin(F.t * 11)), ra_to=(1300, ty - 16 + 6 * math.cos(F.t * 13)),
                                         hold={"ra": lambda c_, hp, a_: controller(c_, (hp[0] - 22, hp[1]), .8)}))
    c = F.screen(); rewind(F, 1 - ramp(F.u, .2, 1)); stamp(c, "3 WEEKS EARLIER", fade_in(F.u, .1), "8ad8ff")
    if F.u > .5:                                                           # insert circle: the homework with a big red F
        cx, cy = 420, 420; c.new_path(); c.arc(cx, cy, 170, 0, 7); fill(c, (1, 1, 1)); c.new_path(); c.arc(cx, cy, 170, 0, 7); c.set_source_rgb(*C("ff5a5a")); c.set_line_width(8); c.stroke()
        c.save(); c.new_path(); c.arc(cx, cy, 166, 0, 7); c.clip()
        c.rectangle(cx - 120, cy - 150, 240, 300); fill(c, C("f6f4ec"))
        for k in range(8): line(c, [(cx - 100, cy - 100 + k * 30), (cx + 60, cy - 100 + k * 30)], (.6, .65, .8), 3)
        font(c, 150); text(c, "F", cx + 10, cy + 80, C("e83a3a")); c.restore()


@S("c01_n5", "how", n=2)
def a19_title(F):
    """title: Jay in the middle of the platform, panels popping all around, big title question"""
    c = F.set("subway", (1150, 760, 1.18), (1180, 760, 1.24))
    ppl = [(80 + k, 280 + k * 230 + (k % 2) * 40, 1085 + (k % 2) * 40, gpose(80 + k, F)) for k in range(9) if abs(280 + k * 230 - 1180) > 150]
    crowd_people(F, ppl, pop_fn=lambda i: clamp((F.u - (i - 80) * .1) / .3), hud_s=.85)
    rj = F.ch(JAY, 1180, 1120, dict(face=0, expr="happy", la=(.5 + .1 * math.sin(F.t * 3), .4), ra=(.5, .4), look=(0, -.3)))
    eye_glow(F, rj, 1)
    c = F.screen(); a = fade_in(F.u, .15)
    big_word(c, W / 2, 140, "WHAT IF YOU COULD SEE", "ffffff", a, 70, rot=0)
    big_word(c, W / 2, 250, "EVERYONE'S STATS?", "ffb43a", fade_in(F.u, .4), 110, rot=-.02, scale=1 + .06 * pulse(F.u, .55, .3))


# ================================================================ c02 origin
def gaming(F, x=1080, phones=True, expr="happy", fast=1., night=True, look=(1, -.2)):
    """Jay at his own sharp desk: chair, desk, monitor (game), controller in both hands, thumbs moving"""
    c = F.c; table_between(F, 1200, 1600, YF); ty = table_top_y(YF)
    c.rectangle(1418, ty - 32, 24, 32); fill(c, C("2a2a30")); c.new_path(); rrect(c, 1370, ty - 8, 120, 10, 4); fill(c, C("2a2a30"))   # monitor stand
    game_tv(c, 1430, ty - 120, 300, 180, F.t)
    glow(c, 1430, ty - 120, 380, "7a6aff", .18 if night else .05)
    p = dict(expr=expr, look=look, phones=phones, la_to=(x + 150, ty - 40 + 5 * math.sin(F.t * 11 * fast)), ra_to=(x + 185, ty - 40 + 5 * math.cos(F.t * 13 * fast)),
             hold={"ra": lambda c_, hp, a_: controller(c_, (hp[0] - 18, hp[1] + 4), .75)}, bob=2 * math.sin(F.t * 6 * fast))
    return sit_side(F, JAY, x, YF, 1, p=p)


@S("c02_n1")
def b01_gamer(F):
    c = F.set("bedroom_night", (1200, 860, 1.55), (1220, 850, 1.65))
    gaming(F)
    c = F.screen(); name_card(c, 80, 70, "JAY", "13. gamer. legend online.", "ffb43a", fade_in(F.u, .3))


@S("c02_n1", "games")
def b02_screen(F):
    """insert: the game screen — YOU WIN, rank #1, Jay's fist pump reflected"""
    c = F.dark((.03, .03, .06))
    game_tv(c, W / 2, H / 2 - 40, 1300, 730, F.t, boss=max(0, 1 - F.u / max(F.D * .6, .1)), hits=0, win=F.u > F.D * .6)
    tag(c, W / 2, 140, "RANK #1 · LEGEND", "ffd24a", fade_in(F.u, .2), 46)
    if F.u > F.D * .6:
        for k in range(30):
            r = random.Random(k); ph = (F.u * .8 + r.random()) % 1; x = r.uniform(400, 1500); y = 300 + ph * 600
            c.rectangle(x, y, 12, 6); fill(c, C(["ffd24a", "ff5a8a", "7ad8ff", "8aff7a"][k % 4]))


@S("c02_n1", "real")
def b03_lv1(F):
    """real life: Jay walks in the hallway, trips on his own lace, books fly; tag LV 1"""
    c = F.set("hallway", (1100, 800, 1.45), (1180, 800, 1.5))
    trip = F.D * .45
    if F.u < trip:
        x = 760 + 260 * F.u / trip; F.ch(JAY, x, YF, walk_pose(260 * F.u / trip, 1, 350, expr="neutral", la_to=(x + 20, YF - 210)))
        books(c, x + 30, YF - 205, 3)
    else:
        q = ramp(F.u, trip, trip + .35); x = 1020 + 40 * q
        F.ch(JAY, x, YF, dict(face=1, expr="shock", rot=(1.35 * q, (x, YF)), la=(2.4, .3), ra=(2.0, .4), noshadow=1))
        for k in range(3):
            d = F.u - trip; bx = x + 120 + k * 70 + 160 * d; by = min(YF - 12, YF - 200 - 300 * d + 900 * d * d)
            books(c, bx, by, 1, ang=d * 6 * (k + 1))
    crowd_row(F, [1500, 1680], YF, seed=7, faces=[-1, -1], expr="happy")
    c = F.screen(); tag(c, 1500, 160, "REAL LIFE: LEVEL 1", "ff5a5a", fade_in(F.u, .25), 44)


@S("c02_n2")
def b04_storm(F):
    """exterior: Jay's house in the storm, lightning flicker, rain; stamp FRIDAY 1:12 AM"""
    c = F.set("town_night", (1200, 700, 1.15), (1200, 690, 1.22))
    fl = pulse(F.u, F.D * .35, .12) + .6 * pulse(F.u, F.D * .42, .08)
    house_front(c, 1200, 1000, lit=1)
    power_pole(c, 1640, 1000, 620, F.t)
    wires(c, [(-50, 420), (1510, 430), (1770, 430), (2450, 440)]); wires(c, [(1600, 440), (1290, 620)], 30, w=3)
    c = F.screen(); rain_fx(c, F.t, 320); stamp(c, "FRIDAY · 1:12 AM", fade_in(F.u, .1), "8ad8ff")
    if fl > 0: c.rectangle(0, 0, W, H); c.set_source_rgba(.85, .9, 1, .5 * fl); c.fill()


@S("c02_n2", "playing")
def b05_late(F):
    """inside: Jay gaming with the headset, window flashing with lightning, clock 1:12"""
    c = F.set("bedroom_night", (1250, 820, 1.4), (1280, 820, 1.46))
    gaming(F, fast=1.4, expr="determined")
    fl = pulse(F.u, F.D * .6, .1)
    if fl > 0: glow(c, 1560, 420, 400, "dfeeff", .8 * fl)
    c = F.screen(); rain_fx(c, F.t, 60, a=.2)


@S("c02_n2", "lightning")
def b06_strike(F):
    """lightning hits the power line outside the window — white flash, sparks on the pole"""
    c = F.set("town_night", (1500, 620, 1.5))
    house_front(c, 1200, 1000, lit=1)
    t0 = .25; hit = clamp(1 - (F.u - t0) / .6) if F.u > t0 else 0
    power_pole(c, 1640, 1000, 620, F.t, hit=hit)
    wires(c, [(-50, 420), (1510, 430), (1770, 430), (2450, 440)]); wires(c, [(1600, 440), (1290, 620)], 30, w=3)
    if F.u > t0 - .05: lightning(c, 1700, -200, 1640, 410, seed=int(F.t * 8) % 5, a=hit + .3 * (F.u < t0 + .5), w=12)
    c = F.screen(); rain_fx(c, F.t, 320); flash(F, t0, .2)


@S("c02_n3")
def b07_cable(F):
    """the blue spark runs along the cable from the window, down the wall, into the headset"""
    c = F.set("bedroom_night", (1400, 760, 1.25))
    r = gaming(F, fast=1.6, expr="determined"); hx, hy = r["head"]; R = r["R"]
    pts = [(1560, 430), (1560, 600), (1700, 680), (1700, 1000), (1300, 1040), (1130, 1000), (hx - R * 1.05, hy + R * 1.4), (hx - R * 1.05, hy + R * .1)]
    line(c, pts[:-1], C("2a2a30"), 5)
    spark_path(c, pts, ramp(F.u, .1, F.D), F.t)


@S("c02_n3", "headset")
def b08_zap(F):
    """close: the spark wraps around Jay's head, body jolts (shake), eyes wide"""
    c = F.set("bedroom_night", cu(1080, YF, 2.3), cu(1080, YF, 2.45))
    shake(F, 10 * clamp(F.u * 3), 0, F.D)
    r = gaming(F, expr="shock", fast=3)
    hx, hy = r["head"]; R = r["R"]
    for k in range(4):
        a0 = F.t * 9 + k * 1.6; pts_ = [(hx + math.cos(a0 + j * .3) * R * (1.25 + .12 * math.sin(j * 3 + F.t * 20)), hy + math.sin(a0 + j * .3) * R * (1.25 + .1 * math.cos(j * 2))) for j in range(8)]
        line(c, pts_, (.6, .85, 1, .9), 6); line(c, pts_, (1, 1, 1, .9), 2)
    glow(c, hx, hy, R * 3, "9ad8ff", .5 + .2 * math.sin(F.t * 30))


@S("c02_n3", "white")
def b09_white(F):
    c = F.dark((1, 1, 1))
    q = ramp(F.u, 0, F.D)
    if q < .5: c.rectangle(0, 0, W, H); c.set_source_rgba(.6, .85, 1, .5 * (1 - q * 2)); c.fill()
    F.nocap = F.u > F.D * .7


@S("c02_n4")
def b10_wake(F):
    """Saturday morning: Jay lies on the floor next to the chair, wakes up and sits up rubbing his head"""
    c = F.set("bedroom", (1150, 900, 1.6), (1150, 900, 1.68))
    table_between(F, 1200, 1600, YF); ty = table_top_y(YF); game_tv(c, 1430, ty - 120, 300, 180, F.t)
    chair_side(c, 980, YF, 1, seat=.2 * 350)
    up = ramp(F.u, F.D * .45, F.D * .85)
    if up < .05:
        lying_head_right(F, JAY, 860, YF - 18, dict(expr="tired", phones=True))
    else:
        F.ch(JAY, 760, YF, dict(face=1, floor=1, expr="tired" if up < 1 else "shock", la=(2.6, 1.9), ra=(.3, .2), phones=True, look=(1, -.3)))
    c = F.screen(); stamp(c, "SATURDAY · 9:03 AM", fade_in(F.u, .1), "ffd24a")


@S("c02_n4", "walk")
def b11_kitchen(F):
    """Jay walks into the kitchen yawning; Mom flips pancakes at the stove"""
    c = F.set("kitchen", (1250, 820, 1.4), (1300, 820, 1.45))
    x, d = walk_x(F, 520, 1000, 0, F.D * .8)
    F.ch(JAY, x, YF, walk_pose(d, 1, 350, expr="tired", la=(2.4, 2.0)) if d < 479 else dict(face=1, expr="tired", la=(2.4, 2.0)))
    flip = (F.t * .9) % 1; pz = 1490 + 180; py = YF - 230 - 220 * math.sin(flip * math.pi)
    r = F.ch(MOM, 1490, YF, dict(face=-1, expr="happy", la_to=(1580, YF - 200 + 20 * math.sin(flip * math.pi * 2)), ra=(.3, .4)))
    hp = r["hands"]["la"]; pan(c, hp[0], hp[1], -.15, 1.); pancake(c, hp[0] + 160, py if flip < .9 else hp[1] - 8, flip * 6.3)


@S("c02_n4", "above")
def b12_mompanel(F):
    """Mom's panel pops above her head; Jay freezes mid-step (shock)"""
    c = F.set("kitchen", (1250, 800, 1.5))
    F.ch(JAY, 1000, YF, dict(face=1, expr="shock", la=(.4, .3), ra=(.5, .3), look=(1, -.6)))
    flip = (F.t * .9) % 1; py = YF - 230 - 220 * math.sin(flip * math.pi)
    r = F.ch(MOM, 1490, YF, dict(face=-1, expr="happy", la_to=(1580, YF - 200 + 20 * math.sin(flip * math.pi * 2)), ra=(.3, .4)))
    hp = r["hands"]["la"]; pan(c, hp[0], hp[1], -.15, 1.); pancake(c, hp[0] + 160, py if flip < .9 else hp[1] - 8, flip * 6.3)
    hud_on(F, r, info("Mom", 41, 92, 30, 118, 60), s=.9, rows=1, pop=clamp((F.u - .3) / .3))


MOMI = info("Mom", 41, 92, 30, 118, 60, "Ate your chocolate bar last night.")


@S("c02_n5")
def b13_rows(F):
    """close on Mom: her panel fills row by row on the words (level, health, strength, secret)"""
    c = F.set("kitchen", (1490, 820, 1.85), (1490, 815, 1.95))
    flip = (F.t * .9) % 1; py = YF - 230 - 220 * math.sin(flip * math.pi)
    r = F.ch(MOM, 1490, YF, dict(face=-1, expr="happy", la_to=(1580, YF - 200 + 20 * math.sin(flip * math.pi * 2)), ra=(.3, .4)))
    hp = r["hands"]["la"]; pan(c, hp[0], hp[1], -.15, 1.); pancake(c, hp[0] + 160, py if flip < .9 else hp[1] - 8, flip * 6.3)
    rows = 1 + sum(1 for w in ("health", "strength") if F.t >= tw_("c02_n5", w)) + (1 if F.t >= tw_("c02_n5", "strength") else 0)
    if F.t >= tw_("c02_n5", "secret"): rows = 6
    hud_on(F, r, MOMI if rows >= 6 else info("Mom", 41, 92, 30, None, None), s=.95, rows=rows)


@S("c02_n5", "ate")
def b14_flash(F):
    """flashback bubble: last night, Mom sneaking Jay's chocolate from the fridge in the dark"""
    c = F.set("kitchen", (1490, 820, 1.6))
    r = F.ch(MOM, 1490, YF, dict(face=-1, expr="worried", la_to=(1580, YF - 200), ra=(.3, .4)))
    hp = r["hands"]["la"]; pan(c, hp[0], hp[1], -.15, 1.)
    c = F.screen()
    cx, cy, rw, rh = 600, 420, 430, 300; q = max(.02, fade_in(F.u, .1, .3))
    c.save(); c.translate(cx, cy); c.scale(q, q); c.translate(-cx, -cy)
    c.new_path(); ell(c, cx, cy, rw + 14, rh + 14); fill(c, (1, 1, 1))
    for k, (bx, by, br) in enumerate(((cx + 330, cy + 260, 34), (cx + 410, cy + 330, 20))): c.new_path(); c.arc(bx, by, br, 0, 7); fill(c, (1, 1, 1))
    c.save(); c.new_path(); ell(c, cx, cy, rw, rh); c.clip()
    def cast(c_):
        m = draw_char(c_, MOM, 1250, 1110, 385, dict(face=1, expr="happy", ra_to=(1360, 860 - 40 * abs(math.sin(F.t * 3))), la=(.3, .3)), F.t)
        chocolate(c_, m["hands"]["ra"][0] + 20, m["hands"]["ra"][1] - 10, 1.3, -.4)
        c_.new_path(); rrect(c_, 1380, 640, 260, 470, 20); fill(c_, C("e8e8ec")); c_.rectangle(1390, 650, 240, 450); fill(c_, C("fff8d8")); glow(c_, 1500, 860, 300, "fff2c0", .5)
    mini_scene(c, cx - rw, cy - rh, rw * 2, rh * 2, "kitchen_night", cast, (1330, 870, 2.3))
    c.restore(); font(c, 30); text(c, "LAST NIGHT, 11:48 PM", cx - 170, cy - rh + 50, (1, 1, 1)); c.restore()


@S("c02_n6")
def b15_pinch(F):
    """Jay pinches his own cheek (hand at the side of the face) — it's not a dream"""
    c = F.set("kitchen", cu(1000, YF, 2.2), cu(1000, YF, 2.3))
    w = math.sin(F.t * 10) * .12
    F.ch(JAY, 1000, YF, dict(face=0, expr="worried", ra_to=(1000 + 40, YF - 350 * .83 + 6 * w), la=(.25, .3), tilt=w * .5))
    c = F.screen(); tag(c, 1450, 200, "NOT A DREAM", "ffd24a", fade_in(F.u, .6), 42)


@S("c02_n6", "dog")
def b16_dog(F):
    """next door: the dog digging up flowers, dirt flying, its tiny panel"""
    c = F.set("street", (1300, 860, 1.55), (1330, 860, 1.6))
    flowers_dug(c, 1180, 1135, F.t)
    dg = abs(math.sin(F.t * 8))
    dog(c, 1330, 1130, 1.1, -1, 0, F.t, run=.5, col="c8a070")
    d = info("Biscuit", 3, 100, 22, 40, 88, "Dug up the neighbor's flowers.")
    rows = 2 if F.t < tw_("c02_n6", "secret") else 6
    hud(c, 1310, 1010, d, s=.85, t=F.t, rows=rows, pop=clamp((F.u - .2) / .3))


@S("c02_jay2")
def b17_ask(F):
    c = F.set("kitchen", (1250, 820, 1.5))
    F.ch(JAY, 1020, YF, dict(face=1, expr="raised", ra=(1.55 + .05 * math.sin(F.t * 4), .1), la=(.3, .2), look=(1, -.2)))
    r = F.ch(MOM, 1490, YF, dict(face=-1, expr="shock", la_to=(1580, YF - 200), ra=(.3, .4)))
    hp = r["hands"]["la"]; pan(c, hp[0], hp[1], -.15, 1.)
    hud_on(F, r, MOMI, s=.8, rows=6)


@S("c02_mom1")
def b18_guilty(F):
    """Mom close: guilty, hides the wrapper behind her back, sweats"""
    c = F.set("kitchen", cu(1490, YF, 2.2, 385), cu(1490, YF, 2.3, 385))
    r = F.ch(MOM, 1490, YF, dict(face=0, expr="worried", la=(.35, -.8 + .1 * math.sin(F.t * 5)), ra=(1.1 + .2 * math.sin(F.t * 7), 1.3), look=(-.6, 0), tilt=.06 * math.sin(F.t * 3)))
    sweat(c, r["head"][0] + r["R"] * .9, r["head"][1] - r["R"] * .4, F.t)


@S("c02_mom1", "how")
def b19_how(F):
    """Mom leans in, suspicious; Jay steps back with a nervous smile"""
    c = F.set("kitchen", (1250, 820, 1.55))
    F.ch(JAY, 1060, YF, dict(face=1, expr="happy", mouth="grin", la=(2.55, 1.8), ra=DOWN, look=(1, -.2), lean=-.08))
    F.ch(MOM, 1400, YF, dict(face=-1, expr="smug", lean=-.14 * ramp(F.u, 0, .6), ra=HIPS, la=HIPS, look=(-1, 0)))
