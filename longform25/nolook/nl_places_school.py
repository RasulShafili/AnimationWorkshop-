"""class2 (primary class: small chairs, teacher's desk, 26 children with eye states; +desk = the desk close), bus (inside), max_room (six screens, town map)."""
from nl_places_core import *
import nl_places_hall as HL

# ================================================================== class2
QC = Cam(520, 1.75, 1200)
QD = Cam(700, 1.35, 1250)
DESK_H = .72


def _small_chair(c, x, y, p, col):
    for d in (-1, 1):
        line(c, ((x + d * .15 * p, y - .3 * p), (x + d * .18 * p, y)), "7a8a90", .04 * p)
    box(c, x - .19 * p, y - .62 * p, .38 * p, .3 * p, col, .06 * p, 2.4)
    poly(c, [(x - .19 * p, y - .33 * p), (x + .19 * p, y - .33 * p), (x + .22 * p, y - .24 * p), (x - .22 * p, y - .24 * p)], S.lt(col, .15), 2.4)


KIDS = []
_r = random.Random(5)
_deck = _r.sample(range(44), 26)                                   # nobody twice
for _i, _z in enumerate((4.25, 5.05)):                             # 13 a row, two rows, backs to us: they look at the desk
    for _j in range(14 if _i == 0 else 12):
        _n = 7 if _i == 0 else 6
        KIDS.append(dict(x=(1 if _j >= _n else -1) * (.92 + (_j % _n) * .45 + (.2 if _i else 0)), z=_z, who=_deck[len(KIDS)], off=_r.random() * 9, lag=.1 + .7 * _r.random(), col=("ef8a6b", "f7c95e", "8fc7a8", "7fb8c8")[(_i + _j) % 4]))


@lru_cache(maxsize=1)
def _kidpool():
    p = sorted(C.crowd(60, 11, ("kid",)), key=lambda w: random.Random(w).random())
    return p[:1] + p[2:45]                                         # number 1 has grey hair: not a child


@place("class2", QC, dict(teacher=(2.55, 6.6), hero=(-2.6, 6.4), before_desk=(0, 5.9), door=(3.3, 7.3), left=(-3.2, 5.9), land=(.95, 5.75)), [box_floor(3.9, 3.2, 7.7)],
       blocks=[("desk", -1.0, 1.0, 6.3, 7.0)], room=True, bare=("desk",), views=dict(desk=(1200, 640, 1300), low=(1200, 560, 1000), class_=(1200, 760, 2100)),
       note="Primary class ten years ago. NP.at on_desk = standing on the teacher's desk, jump = top of the jump, land = the floor. 26 children sit with their backs to us; extra eyes (laugh, flap, gasp show). "
            "kids=False empties the chairs. +desk = low view from the first row up to the desk; +desk extra faces=True: children face us at the bottom edge.")
def class2(L, c, tod):
    """Primary classroom: letters, paper kites, small chairs, teacher's desk with globe and apple."""
    P = QC.pt
    R.hall_room(L, 8, 8.4, 3.3, "fbeacb", floor=("d9a877", "cb9a69"), kind="wood", dado=(.95, "a9d3c6"), beams=False, nl=(2, 2), ceil_col="fbf4e4")
    m = L.ctx["mid"]
    K.quad(m, -2.35, 1.55, 1.12, 2.55, 7.95, "b97a4c", 3); K.quad(m, -2.25, 1.45, 1.2, 2.47, 7.94, "3b7a68", 2.4)
    for i, w in enumerate(("What can you do?", "I can swim", "I can sing")):
        x, y = P(-.4, 2.18 - i * .32, 7.93)
        S.label(m, w, x, y + 12, 38 if i == 0 else 31, "f4f7ea")
    x, y = P(.95, 1.62, 7.93)
    R.star(m, x, y, 24, "ffe08a", 2)
    for i, ch in enumerate("ABCDEFGHIJKLM"):
        x, y = P(-2.9 + i * .43, 2.88, 7.95)
        box(m, x - 23, y - 22, 46, 46, ("ef8a6b", "f7c95e", "8fc7a8", "7fb8c8")[i % 4], 6, 2.4); S.label(m, ch, x, y + 13, 34, "fffaf0")
    K.window(L, "mid", -3.85, -2.6, 1.05, 2.45, 7.94, tod, curtains="f7c95e") if False else None
    for z in (4.6, 6.3):                                           # windows left
        K.sidequad(m, -4.18, z - .08, z + 1.28, 1.0, 2.62, CREAM, 3); K.sidequad(m, -4.17, z, z + 1.2, 1.08, 2.54, "a6d8ec", 2)
        K.sidequad(m, -4.165, z, z + 1.2, 1.08, 1.5, "7fb86a", 0); K.sidequad(m, -4.16, z + .57, z + .63, 1.08, 2.54, CREAM, 0); K.sidequad(m, -4.16, z, z + 1.2, 1.78, 1.84, CREAM, 0)
    K.door(m, 3.2, 7.94, 1.0, 2.1, TEAL, CREAM)
    for i in range(6):                                             # children's drawings
        x, y = P(2.02 + (i % 2) * .4, 2.4 - (i // 2) * .46, 7.94)
        box(m, x - 25, y - 28, 50, 58, "fffaf0", 2, 2); col = ("ef6f5a", "f7c95e", "5fae9f", "e88aa6", "6fae5c", "b08ad0")[i]
        oval(m, x, y - 6, 13, 12, col, 1.6); line(m, ((x - 16, y + 18), (x + 16, y + 18)), "6fae5c", 5)
    for i in range(4):                                             # paper birds on strings
        x, y = P(-3 + i * 2.1, 3.3, 5.6 + .5 * (i % 2)); y2 = y + 34 + 16 * (i % 2)
        if y2 > 0:
            line(m, ((x, y - 60), (x, y2)), "b9ab90", 2)
            poly(m, [(x - 36, y2 - 6), (x, y2 + 12), (x + 38, y2 - 14), (x + 8, y2 + 26)], ("fffaf0", "f7c95e", "ef8a6b", "8fc7a8")[i], 2.4)
    K.rug(m, 0, 5.9, 3.4, .7, "7fb8c8", "e8f2ec", True)
    K.shelf_unit(m, -3.5, 7.5, 1.1, 1.0, .35, "c98f5e", 3)
    g = L.front(QC.zy(6.3))
    teacher_desk(g, P, 6.3, 7.0)


def teacher_desk(g, P, z0, z1):
    K.box3(g, -.95, .95, z0, z1, 0, DESK_H - .06, "b9794c")
    K.box3(g, -1.03, 1.03, z0 - .05, z1 + .03, DESK_H - .06, DESK_H, "d9a06a", top="e8b985")
    for x0, x1 in ((-.86, -.3), (.3, .86)):
        for h in (.08, .36):
            K.quad(g, x0, x1, h, h + .24, z0 - .01, "a8673f", 2.2)
            q = P((x0 + x1) / 2, h + .12, z0 - .02); oval(g, *q, 7, 7, GOLD, 1.8)


def _desk_things(c, P, z, s):
    x, y = P(-.78, DESK_H, z)
    line(c, ((x, y), (x, y - .1 * s)), "8a5236", .03 * s); oval(c, x, y, .1 * s, .03 * s, "8a5236", 2)
    oval(c, x, y - .24 * s, .145 * s, .145 * s, "6fb8cc", 2.6)
    for a, b, r in ((-.04, -.29, .05), (.05, -.2, .06), (-.03, -.16, .035)):
        oval(c, x + a * s, y + b * s, r * s, r * .8 * s, "86bf64", 0, out=False)
    x, y = P(.8, DESK_H, z)
    oval(c, x, y - .05 * s, .055 * s, .052 * s, "d8503c", 2.2); line(c, ((x, y - .1 * s), (x + .02 * s, y - .14 * s)), "6f4028", 3)
    for k, col in enumerate(("3f8a86", "f7c95e", "c8604a")):
        box(c, x - .36 * s, y - (.05 + .045 * k) * s, .24 * s, .045 * s, col, 2, 2)


HIGH["nl_class2"] = dict(on_desk=(QC.pt(0, 0, 6.6)[0], QC.pt(0, DESK_H, 6.6)[1], QC.pz(6.6)), jump=(1370, QC.pt(0, DESK_H + .45, 6.4)[1], QC.pz(6.4)))
R.CAMS["nl_class2+desk"] = QC; S.MARKS["nl_class2+desk"] = S.MARKS["nl_class2"]; S.WALK["nl_class2+desk"] = S.WALK["nl_class2"]
R.FRAMES["nl_class2+desk"] = dict(face=(1200, 330, 620), full=(1200, 520, 1500))
HIGH["nl_class2+desk"] = dict(on_desk=(1200, QD.pt(0, DESK_H, 4.0)[1], QD.pz(4.0)), jump=(1480, QD.pt(0, DESK_H + .3, 3.9)[1], QD.pz(3.9)))


@live("class2", QC.zy(6.3) + 1)
def class2_things(c, t, o):
    _desk_things(c, QC.pt, 6.45, QC.pz(6.45))


@live("class2", QC.zy(5.05))
def class2_kids(c, t, o):
    names = _kidpool()
    for k in sorted(KIDS, key=lambda q: -q["z"]):
        x, y = QC.pt(k["x"], 0, k["z"])
        p = QC.pz(k["z"])
        if o.get("kids", True):
            HL.pupil(c, names[k["who"]], HL.cue(o.get("eyes", "open"), t, k["lag"]), x, y, 1.12 * p, t + k["off"], True, .012 * sin(t * 1.2 + k["off"]))
            for d in (-1, 1):
                line(c, ((x + d * .16 * p, y - .3 * p), (x + d * .19 * p, y + .02 * p)), "7a8a90", .035 * p)
            box(c, x - .18 * p, y - .56 * p, .36 * p, .27 * p, k["col"], .06 * p, 2.4)
        else:
            _small_chair(c, x, y, p, k["col"])


def _desk_plate(tod):
    def fn(c):
        P = QD.pt
        with graded(hour("nl_class2", tod)):
            rect(c, -5, -5, W + 10, H + 10, "fbeacb")
            y = P(0, 0, 5.6)[1]
            rect(c, -5, P(0, .95, 5.6)[1], W + 10, H, "a9d3c6"); line(c, ((0, P(0, .95, 5.6)[1]), (W, P(0, .95, 5.6)[1])), "5a9a8c", 6)
            a, b = P(-2.3, 2.02, 5.58), P(2.3, 1.02, 5.58)
            box(c, a[0] - 22, -40, b[0] - a[0] + 44, b[1] + 62, "b97a4c", 8, 5); box(c, a[0], -40, b[0] - a[0], b[1] + 40, "3b7a68", 4, 3)
            S.label(c, "What can you do?", 1110, 205, 88, "f4f7ea"); S.label(c, "I can swim", 1110, 335, 66, "f4f7ea"); S.label(c, "I can sing", 1110, 440, 66, "f4f7ea")
            R.star(c, 1600, 340, 50, "ffe08a", 4); R.star(c, 1520, 420, 26, "ffe08a", 3)
            for i in range(4):
                x = 110 if i % 2 == 0 else 2290
                yy = 220 + 240 * (i // 2)
                box(c, x - 78, yy - 90, 156, 184, "fffaf0", 4, 4); oval(c, x, yy - 14, 44, 40, ("ef6f5a", "f7c95e", "5fae9f", "e88aa6")[i], 3); line(c, ((x - 52, yy + 60), (x + 52, yy + 60)), "6fae5c", 14)
            rect(c, -5, y, W + 10, H, "d9a877")
            for z in (5.2, 4.7, 4.2, 3.8, 3.4, 3.0, 2.7):
                line(c, ((0, P(0, 0, z)[1]), (W, P(0, 0, z)[1])), "b98456", 3)
    return surf(W, H, fn)


@live("class2", 5, "desk")
def desk_plate(c, t, o):
    c.set_source_surface(cached(_desk_plate, o["tod"]), 0, 0); c.paint()


@live("class2", 400, "desk")
def desk_close(c, t, o):
    with QD.on():
        teacher_desk(c, QD.pt, 3.8, 4.3)
    _desk_things(c, QD.pt, 4.1, QD.pz(4.1))


@live("class2", 1300, "desk")
def desk_heads(c, t, o):
    if not o.get("kids", True):
        return
    names = _kidpool()
    for k in range(8):
        s = random.Random(k + 3)
        HL.pupil(c, names[(k * 7 + 3) % 44], HL.cue(o.get("eyes", "open"), t, .1 + .6 * s.random()), 130 + k * 306 + s.uniform(-20, 20), 1600 + s.uniform(-16, 16), 560, t + k, not o.get("faces", False), .012 * sin(t + k))


# ================================================================== bus
QB = Cam(560, 1.45, 1250)
ZW = 5.6                                                           # the window wall opposite
B_SEATS = [(-3.05, "ben"), (-1.55, "boy1"), (-.62, "boy2"), (.75, "rosie"), (2.25, "empty")]


@place("bus", QB, dict(hero=(-1.6, 4.0), aisle_l=(-2.6, 3.95), aisle_r=(2.4, 3.95)), [box_floor(4.6, 3.3, 4.35)],
       seats={n: (x, 4.75, 1, .46) for x, n in B_SEATS if n != "empty"} | dict(empty=(2.25, 4.75, 1, .46)), room=True,
       views=dict(rosie=(1400, 640, 860), boys=(1130, 660, 1150), ots=(700, 640, 1000), book=(1440, 760, 520)),
       note="School bus from the aisle, it drives to the right: people sit facing right (d=1). Seats ben (last row), boy1, boy2 (behind Rosie), rosie, empty. "
            "extra: speed px/s of the street outside (700), 0 = the bus stands. Seat fronts hide the legs.")
def bus(L, c, tod):
    """Inside the school bus: teal seats, windows with the town rushing past, handrails."""
    P = QB.pt
    m = L.ctx["mid"]
    # wall with window holes: painted as frames, the view is live underneath
    top, bot = P(0, 2.45, ZW)[1], P(0, 1.02, ZW)[1]
    rect(m, -5, -5, W + 10, top + 5 + 40, "f4e6c8")
    rect(m, -5, bot, W + 10, P(0, 0, ZW)[1] - bot, "f0c65a")
    rect(m, -5, P(0, .5, ZW)[1], W + 10, 16, "c98f2e")
    line(m, ((0, bot), (W, bot)), "8a6420", 4)
    for k in range(-4, 6):
        x = 1200 + k * 372 - 40
        box(m, x - 26, top + 20, 52, bot - top, "f4e6c8", 6, 3)
    box(m, -20, top + 22, W + 40, 34, "f4e6c8", 4, 3); box(m, -20, bot - 22, W + 40, 30, "f4e6c8", 4, 3)
    poly(m, [(0, -10), (W, -10), (W, 66), (0, 66)], "e6d3ab", 0, out=False)
    for k in range(6):
        box(m, 90 + k * 420, 14, 250, 34, "fff8dc", 10, 3)
    line(m, ((-10, 122), (W + 10, 122)), "8c98a4", 16); line(m, ((-10, 118), (W + 10, 118)), "c4ced4", 5)
    for k in range(9):
        x = 110 + k * 280
        line(m, ((x, 124), (x, 176)), "c8604a", 8)
        c2 = m
        c2.new_path(); c2.arc(x, 204, 28, 0, tau); c2.set_source_rgb(*I.C("f4f0e4")); c2.set_line_width(9); c2.stroke()
    y0 = P(0, 0, ZW)[1]
    rect(m, -5, y0, W + 10, H, "7a868c")
    for z in (5.2, 4.7, 4.2, 3.8, 3.4):
        line(m, ((0, P(0, 0, z)[1]), (W, P(0, 0, z)[1])), "66727a", 4)
    box(m, 1480, 208, 330, 58, "2f5560", 8, 3); R.fit(m, "NEXT STOP: SCHOOL", 1645, 248, 300, 30, "ffd98a")
    for x, n in B_SEATS:
        seat_(m, P, x, back=True)
    f = L.front(QB.zy(4.62))
    for x, n in B_SEATS:
        seat_(f, P, x, back=False)


def seat_(c, P, x, back):
    """double seat seen from the side, facing right: backrest at the left"""
    s = QB.pz(4.75)
    a, y = P(x, 0, 4.75)
    if back:
        poly(c, [(a - .42 * s, y - 1.12 * s), (a - .24 * s, y - 1.12 * s), (a - .16 * s, y - .42 * s), (a - .36 * s, y - .36 * s)], "2a6f74", 3)
        box(c, a - .34 * s, y - .47 * s, .72 * s, .13 * s, "3f979a", 10, 3)
    else:
        s2 = QB.pz(4.62)
        a, y = P(x, 0, 4.62)
        poly(c, [(a - .45 * s2, y - .98 * s2), (a - .33 * s2, y - .98 * s2), (a - .24 * s2, y - .40 * s2), (a - .42 * s2, y - .34 * s2)], "3f979a", 3)
        box(c, a - .38 * s2, y - .40 * s2, .80 * s2, .13 * s2, "3f979a", 10, 3)
        box(c, a - .34 * s2, y - .28 * s2, .70 * s2, .07 * s2, "24555a", 5, 2.4)
        box(c, a - .30 * s2, y - .24 * s2, .62 * s2, .24 * s2, "2f6166", 6, 2.6)      # closed seat base: no loose shoes under it
        c.new_path(); c.arc(a - .40 * s2, y - 1.02 * s2, .075 * s2, pi, tau); c.set_source_rgb(*I.C("c4ced4")); c.set_line_width(9); c.stroke()


def _town(tod):
    def fn(c):
        rng = random.Random(6)
        with graded(tod):
            x = 0
            while x < 3180:
                w = rng.uniform(4, 6)
                w = min(w, (3200 - x) / 62)
                house(c, x, 700, w, 2, 62, rng.randrange(999), None, "eave" if rng.random() < .7 else "gable")
                x += w * 62 + rng.uniform(8, 50)
            for k in range(8):
                tree(c, 150 + k * 400, 716, 4.2, 58, k)
            rect(c, -10, 700, 3220, 300, "d9cbb2"); rect(c, -10, 736, 3220, 200, "8a8d92")
    return Strip(3200, 40, 900, fn)


@live("bus", "under")
def bus_view(c, t, o):
    with graded(o["tod"]):
        sky(c, o["tod"], 700)
        cached(_town, o["tod"]).draw(c, -(o.get("speed", 700.) * t), 6 * sin(t * 2.2) if o.get("speed", 700) else 0)
        for k in range(3):                                         # lamp posts flick by
            x = (k * 1500 - o.get("speed", 700.) * 1.5 * t) % 4500 - 300
            rect(c, x, 100, 26, 700, "2f5560")
    with lit():
        for k in range(-4, 6):
            x = 1200 + k * 372
            poly(c, [(x + 40, 560), (x + 120, 230), (x + 170, 230), (x + 90, 560)], WHITE, 0, .16, out=False)


# ================================================================== max_room
QX = Cam(560, 1.6, 1200)
SCREENS = []                                                       # (x, y, w, h) px of the six screens
for _k in range(6):
    _x, _y = QX.pt(-1.62 + (_k % 3) * 1.12, 2.28 - (_k // 3) * .74, 5.86)
    SCREENS.append((_x - 104, _y - 62, 208, 126))
FEEDS = ("street", "church", "alder", "garden", "school", "square")


@place("max_room", QX, dict(hero=(.1, 4.0), other=(1.6, 4.1), left=(-2.4, 4.3), map=(2.5, 4.9), door=(-2.9, 4.4)), [box_floor(3.5, 3.1, 4.5), [(1.9, 5.7), (3.4, 5.7), (3.4, 4.5), (1.9, 4.5)]],
       blocks=[("desk", -2.1, 1.3, 4.95, 5.75)], seats=dict(desk=(-.45, 4.55, 1, .46), desk_r=(.5, 4.55, -1, .46)), room=True,
       views=dict(screens=(1010, 470, 960), desk=(1100, 640, 1200), max=(1105, 560, 640), map=(1760, 500, 800)),
       note="Max's room. extra on = second when the screens wake (one number = all, list of six = one by one, big number = stays black, default all awake); feed = {4: fn(c, w, h)} replaces the picture of screen 1..6; "
            "rec = numbers with a red dot; pins 0..1 = small cameras on the town map. props.screens = six rectangles (x, y, w, h). Seat desk: he sits at the desk, seen from behind or half turned.")
def max_room(L, c, tod):
    """Max's tidy room: desk with six screens, town map with pins, shelf of solved cases, PROVE IT sign."""
    P = QX.pt
    night_ = tod in ("night", "storm")
    R.hall_room(L, 6, 7.4, 2.95, "b9c9cf" if not night_ else "8ea6b4", floor=("b58a68", "a67c5c"), kind="wood", dado=None, beams=False, lights=None, ceil_col="eef0ea")
    m = L.ctx["mid"]
    x, y = P(2.45, 1.98, 5.95)
    town_map(m, x, y, 400, 240)
    K.shelf_unit(m, -3.15, 5.75, .85, 1.95, .35, "e8e2d4", 6)
    x, y = P(-.5, 2.78, 5.95)
    box(m, x - 190, y - 36, 380, 62, NAVY, 10, 3); R.fit(m, "PROVE IT", x, y + 12, 330, 46, "ffd98a")
    for k in range(3):                                             # solved cases: ghost sheet, crystal ball, big tooth
        x, y = P(1.72 + k * .58, .80, 5.9)
        box(m, x - 56, y, 112, 12, "8a5236", 3, 2.2)
        if k == 0:
            c2 = m; c2.new_path(); c2.move_to(x - 30, y); c2.curve_to(x - 34, y - 90, x + 34, y - 90, x + 30, y); c2.close_path(); S.fin(c2, "f4f0e6", 2.4)
            oval(m, x - 9, y - 46, 5, 8, NAVY, 0); oval(m, x + 9, y - 46, 5, 8, NAVY, 0)
        elif k == 1:
            oval(m, x, y - 34, 28, 28, "b7a4dc", 2.4); oval(m, x - 9, y - 44, 9, 7, WHITE, 0, .8, out=False); box(m, x - 24, y - 10, 48, 11, GOLD, 4, 2)
        else:
            poly(m, [(x - 26, y - 56), (x + 26, y - 56), (x + 22, y - 20), (x + 14, y), (x + 4, y - 20), (x - 4, y - 20), (x - 14, y), (x - 22, y - 20)], "fffaf0", 2.6)
    for k, (sx, sy, w, h) in enumerate(SCREENS):
        box(m, sx - 9, sy - 9, w + 18, h + 18, "24303a", 8, 3)
    K.box3(m, -2.1, 1.3, 4.95, 5.75, .60, .66, "e2c69c", top="f0d8b0")
    for x in (-2.0, 1.1):
        K.box3(m, x, x + .1, 5.0, 5.7, 0, .6, "a8804f")
    K.box3(m, .55, 1.1, 5.0, 5.7, 0, .56, "e8e2d4")
    for h in (.06, .3):
        K.quad(m, .6, 1.05, h, h + .2, 4.99, "d3cbb8", 2)
    x, y = P(-.45, .67, 5.15)
    poly(m, [(x - 104, y + 10), (x + 104, y + 10), (x + 90, y - 16), (x - 90, y - 16)], "3a4650", 2.4)
    for r in range(3):
        for j in range(12):
            rect(m, x - 88 + j * 15 + r * 1.5, y - 12 + r * 7, 11, 4.5, "93a2ab")
    x, y = P(.72, .67, 5.3)
    box(m, x - 16, y - 44, 32, 44, "f4f0e6", 5, 2.4); line(m, ((x - 6, y - 40), (x - 12, y - 78)), "ef8a6b", 5); line(m, ((x + 5, y - 40), (x + 9, y - 74)), "3f8a86", 5)
    K.rug(m, .1, 4.0, 3.2, .9, "3f8a86", "8fc7c0", True)
    K.bin_(m, 1.55, 5.3, "8a96a0")


def town_map(c, x, y, w, h):
    box(c, x - w / 2 - 12, y - h / 2 - 12, w + 24, h + 24, "a8804f", 6, 3); box(c, x - w / 2, y - h / 2, w, h, "eee6cc", 2, 2)
    rng = random.Random(3)
    for i in range(7):
        for j in range(5):
            a, b = x - w / 2 + 14 + i * 54, y - h / 2 + 8 + j * (h - 8) / 5
            box(c, a, b, 44, (h - 8) / 5 - 9, rng.choice(("e9b79c", "f0cf98", "b9d3a8", "e2d3ae", "b9d3a8")), 3, 1.4)
    c.new_path(); c.move_to(x - w / 2, y + 40); c.curve_to(x - 80, y - 10, x + 40, y + 120, x + w / 2, y + 60); c.set_source_rgb(*I.C("7fb8d0")); c.set_line_width(16); c.stroke()
    box(c, x - 14, y - 46, 28, 28, "c8604a", 3, 2); poly(c, [(x - 16, y - 46), (x + 16, y - 46), (x, y - 72)], "4f9a92", 2)


MAP = QX.pt(2.45, 1.98, 5.95)
S.MARKS["nl_max_room"]["props"].update(screens=SCREENS, pins=[(MAP[0] + a, MAP[1] + b) for a, b in ((-150, -90), (0, -84), (120, -60), (-90, 40), (60, 96), (150, 60))])


def feed(c, w, h, name, t):
    """night-vision picture of one small camera: 0..w, 0..h"""
    rect(c, 0, 0, w, h, "12382e")
    g = "3f8f6c"
    rect(c, 0, h * .72, w, h * .28, "1d5643")
    if name in ("street", "square"):
        for k in range(4):
            box(c, k * w * .26 - 8, h * (.30 - .05 * (k % 2)), w * .24, h * .5, "2c6f55", 1, 1.4); rect(c, k * w * .26 + 8, h * .46, w * .06, h * .1, "8fe0b0")
        line(c, ((w * .7, h * .9), (w * .7, h * .22)), g, 4)
        if name == "square":
            oval(c, w * .4, h * .82, w * .16, h * .07, g, 2)
    elif name == "church":
        box(c, w * .4, h * .3, w * .2, h * .5, "2c6f55", 1, 1.4); poly(c, [(w * .38, h * .3), (w * .62, h * .3), (w * .5, h * .04)], g, 1.4); oval(c, w * .5, h * .42, h * .075, h * .075, "a8f0c4", 1.4)
    elif name == "alder":
        box(c, w * .3, h * .46, w * .5, h * .32, "2c6f55", 1, 1.4); poly(c, [(w * .24, h * .48), (w * .86, h * .48), (w * .78, h * .2), (w * .32, h * .2)], g, 1.4); rect(c, w * .38, h * .55, w * .12, h * .12, "c4ffd8")
        for k in range(6):
            oval(c, k * w * .06, h * .85, w * .05, h * .1, "1a4a38", 1)
    elif name == "garden":
        for k in range(4):
            poly(c, [(w * .7 - w * .05 * (k + 1), h * (.22 + .16 * k + .14)), (w * .7 + w * .05 * (k + 1), h * (.22 + .16 * k + .14)), (w * .7, h * (.08 + .16 * k))], g, 1.2)
        line(c, ((w * .2, h * .8), (w * .24, h * .4), (w * .44, h * .4), (w * .48, h * .8)), g, 4)
    else:
        box(c, w * .1, h * .34, w * .8, h * .42, "2c6f55", 1, 1.4)
        for k in range(6):
            rect(c, w * (.15 + .12 * k), h * .44, w * .07, h * .1, g)
    y = (t * 46) % h
    rect(c, 0, y, w, 3, "c8ffe0", .25)
    for k in range(int(h / 6)):
        rect(c, 0, k * 6, w, 2, "041a12", .22)


@live("max_room", QX.zy(5.7))
def max_screens(c, t, o):
    on = o.get("on", 0.)
    for k, (x, y, w, h) in enumerate(SCREENS):
        t0 = on[k] if isinstance(on, (list, tuple)) else on
        u = t - t0
        with lit():
            c.save(); c.rectangle(x, y, w, h); c.clip()
            if u < 0:
                rect(c, x, y, w, h, "0d1820"); poly(c, [(x + 12, y + h), (x + 70, y), (x + 104, y), (x + 46, y + h)], "ffffff", 0, .06, out=False)
            else:
                c.translate(x, y)
                f = (o.get("feed") or {}).get(k + 1)
                f(c, w, h) if f else feed(c, w, h, FEEDS[k], t + k * .7)
                if f is None:
                    S.label(c, str(k + 1), 15, 24, 21, "c8ffe0")
                    if k + 1 in o.get("rec", ()) and sin(t * 5) > -.4:
                        oval(c, w - 16, 16, 7, 7, "ff4a3a", 0, out=False)
                if u < .3:                                         # wake up: white line opens
                    rect(c, 0, 0, w, h / 2 * (1 - u / .3), "0d1820"); rect(c, 0, h - h / 2 * (1 - u / .3), w, h, "0d1820"); rect(c, 0, h / 2 - 2, w, 4, WHITE, 1 - u / .3)
            c.restore()
        if u >= 0 and o["tod"] != "day":
            lamp(c, x + w / 2, y + h / 2, 230, .16, "8ff0c8")
    for k, (x, y) in enumerate(S.MARKS["nl_max_room"]["props"]["pins"]):
        if k < o.get("pins", 1.) * 6:
            line(c, ((x, y), (x + 5, y - 17)), "e8e2d4", 3); oval(c, x + 5, y - 20, 8, 8, "e0503c", 1.8)


@live("max_room", QX.zy(4.62))
def max_chair(c, t, o):
    """office chair (its back is at the left, he looks at the screens to the right)"""
    s = QX.pz(4.62)
    x, y = QX.pt(-.45, 0, 4.62)
    S.shadow(c, x, y, .34 * s, .25)
    for d in (-1, 0, 1):
        line(c, ((x, y - .14 * s), (x + d * .26 * s, y - .02 * s)), "3a4650", .05 * s); oval(c, x + d * .26 * s, y - .015 * s, .035 * s, .035 * s, INK, 1)
    line(c, ((x, y - .12 * s), (x, y - .4 * s)), "8c98a4", .06 * s)
    box(c, x - .27 * s, y - .47 * s, .54 * s, .11 * s, "c8604a", 9, 3)
    box(c, x - .36 * s, y - 1.02 * s, .13 * s, .56 * s, "c8604a", 14, 3)
