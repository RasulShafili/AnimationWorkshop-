"""Chapter 2: the boy everybody says no to. Seconds are local to the shot; w(s, "word") gives the second at which a word is spoken."""
import math
from functools import lru_cache

import cairo
import numpy as np

import sn_kit as q
from sn_kit import A, HB, K, M, OB, SL, Frame, bell, cut, ramp

line, oval, poly, cast = q.line, q.oval, K._poly, q.cast
CUTS, AIR, NEW_TIME, PAN = [], set(), set(), {}
WAIVE = {"ARM_DIR": {"c02_armband"}}                            # he pats the armband on his other arm: that is the shot
INK = "2b2630"
KD, KE, KN, FISH = "kitchen:day", "kitchen:dusk", "kitchen:night", "harbour:day+fish"


def w(s, word, last=1., nth=0):
    """second in this shot at which a word of the line begins"""
    start = s.t - s.u
    hits = [a[0] - start for a in s.shot.line["words"] if a[2].lower().strip(".,!?…") == word]
    return hits[min(nth, len(hits) - 1)] if hits else last


def px(r):
    """pixels of one metre at a rig"""
    return r["h"] / K.height(r["who"]) * K.PPM


def arms(p, who, reach, elbows=None):
    """over= part: hands at these points of the own body (heights of the person)"""
    n = M.fit({**p, "reach": {"l": (-.14, -.37), "r": (.14, -.37), **p.get("reach", {}), **reach}, "elbows": elbows or {}}, who); return dict(reach=n["reach"], elbows=n.get("elbows") or {})


def hands(s, who, seat, base=None, d=1, move="sofa", **to):
    """over= of a sitter: hands on points of the picture, l=(X, Y), r=(X, Y)"""
    k = A.on_seat(SL, s.stage, seat, who, d); x, fl = M.seated_at(move, who, k["seat"][0], k["seat"][1], k["d"], k["scale"])

    def over(p):
        o = dict(base(p) if callable(base) else base or {})
        n = A.touch({**p, **o}, who, x, fl, k["scale"], **{a: v for a, v in to.items() if v})
        o.update(reach=n["reach"], elbows={}); return o
    return over


# ------------------------------------------------------------------ r1, n1  breakfast: only the milk
MILK0, MILK1, TABLE = (1684, 962), (1868, 966), 268


def breakfast(s, rosie, milk_x, ben=None, reach=0.):
    """Ben at the left, Rosie at the right behind the table, one bowl each, the milk between them"""
    with Frame(s) as f:
        go = (1560 + 72 * reach, 905 - 4 * reach)
        f.seat("BEN", "table_l", "sofa", d=1, turn=.55, over=hands(s, "BEN", "table_l", ben, 1, r=go, l=(1478, 948)))
        f.seat("ROSIE", "table_r", "sofa", d=-1, over=hands(s, "ROSIE", "table_r", rosie[0], -1, **rosie[1]), turn=rosie[2])

        def top(c):
            q.bowl(c, 1540, 978, TABLE); q.bowl(c, 1772, 980, TABLE); q.milk(c, *milk_x, TABLE)
            for who in ("BEN", "ROSIE"):
                for h in "lr":
                    M.redraw_arm(c, who, s.rigs[who], h)
            x, y = s.rigs["ROSIE"]["hands"]["l"][:2]
            if rosie[3]:
                line(c, [(x - 12, y + 16), (x + 15, y - 22)], "3f4a58", 7); line(c, [(x - 12, y + 16), (x + 15, y - 22)], "e9eef2", 4); oval(c, x - 15, y + 19, 9, 6, "e9eef2", "3f4a58", 2)
                M._hands(c, dict(who="ROSIE", r=s.rigs["ROSIE"]), "l")
        s.put(1220, top)


def c02_no(s):
    """she chews and doesn't even look up"""
    t = s.u; k = ramp(t, .0, .25) * (1 - ramp(t, .3, .55))
    said = t < w(s, "no", .5) + .5
    face = dict(emo="neutral", look=(-.35, .95), blink=1. if 1.25 < t < 1.36 else .42, face_roll=.03 * math.sin(3 * t), arms_front=True)
    if not said:
        face["mouth"] = .22 * abs(math.sin(9 * t))
    breakfast(s, (face, dict(l=(1742 - 4 * k, 942 - 46 * k), r=(1822, 952)), .30, True), MILK0, dict(emo="smile", look=(.8, .4)))


def c02_milk_away(s):
    """his hand hangs in the air; she moves the milk further away"""
    t = s.u; a = w(s, "asked", .7); k = ramp(t, a + .15, a + .95)
    x, y = MILK0[0] + (MILK1[0] - MILK0[0]) * k, MILK0[1] + 34 * math.sin(math.pi * k)
    on = ramp(t, a - .35, a + .1) * (1 - ramp(t, a + 1.05, a + 1.35))
    face = dict(emo="neutral", look=(-.2 + .7 * k, .8), arms_front=True, mouth=.2 * abs(math.sin(8 * t)))
    hand = (1830 + (x + 18 - 1830) * on, 948 + (y - 48 - 948) * on)
    breakfast(s, (face, dict(r=hand, l=(1738, 948)), .32, True), (x, y),
              dict(emo="smile" if t < a + .35 else "sad", look=(.8 if t < a + 1.2 else .3, .45), arms_front=True), reach=1 - .25 * ramp(t, a + .8, a + 1.4))


CUTS += [("c02_r1", [cut(KD, "c02_no", (1690, 826, 3.2), "close", True)]),
         ("c02_n1", [cut(KD, "c02_milk_away", (1668, 850, 2.35), "medium")])]


# ------------------------------------------------------------------ n2  corridor, bus driver, doors
def c02_dominoes(s):
    """he walks along; one after another they shake their heads. He hasn't asked anything"""
    with Frame(s) as f:
        who = cast.CLASS[1:7]
        spots = [(862, 1008), (996, 930), (1154, 991), (1265, 906), (1430, 954), (1570, 1012)]
        poses = ("proud", "idle", "arms_crossed", "proud", "idle", "arms_crossed")
        for i, (p, at) in enumerate(zip(who, spots)):
            u = s.u - .25 - .32 * i
            d = -1 if i > 1 else 1
            # A single refusal travels along the hall. Keep their individual stances.
            shake = math.sin(math.tau * 1.45 * u) * bell(u, 0., 1.)
            f.on(p, poses[i], at, d, t=s.u + i,
                 over=dict(look=(-.55 if u < 0 else .45 * d, .16),
                           face_yaw=d * .38 + .65 * shake,
                           emo="neutral" if u <= 0 else ("sad" if i % 2 else "focused")))
        x0, x1 = 760, 1640
        f.walk("BEN", (x0, 1120), (x1, 1120), t0=-.2, over=lambda p: dict(emo="smile" if s.u < 1.3 else "sad", look=(.4, -.35 if s.u % 1.1 < .6 else -.1), face_yaw=.35))


def c02_driver_no(s):
    """The driver refuses Ben before he boards."""
    t = s.u
    with Frame(s, speed=0) as f:
        f.driver(face_yaw=-.55 + .45 * math.sin(math.tau * 1.25 * max(0., t - .12)), look=(-.7, 0.))


BUS_M, BUS_Y = 205, 1120


def coin(c, x, y, m):
    oval(c, x, y, .035 * m, .035 * m, "ffcf4a", "7a5310", max(1.5, .008 * m)); oval(c, x, y, .022 * m, .022 * m, "ffe28a")


def c02_doors_shut(s):
    """the doors fold shut in front of his nose, the bus drives off, he is left with his coin"""
    t = s.u; shut = ramp(t, .12, .42); v = max(0., t - .62); go = 1300 * v * v
    with Frame(s) as f:
        def lane(c):
            q._box(c, -50, 986, 2500, 181, "606574", 0, 0)
            line(c, [(-50, 992), (2450, 992)], "3b4150", 12)
            for x in range(0, 2450, 210):
                line(c, [(x, 1020), (x + 105, 1020)], "eee8d4", 7)
            line(c, [(-50, 1144), (2450, 1144)], "efbf53", 8)
            line(c, [(-50, 1162), (2450, 1162)], "b1a497", 13)
            line(c, [(-50, 1170), (2450, 1170)], "fcf0d8", 6)
        s.put(1110, lane)

        def bus(c):
            X = 1010 + go
            OB.bus(c, X, BUS_Y + 1.5 * math.sin(30 * t) * (t > .5), BUS_M, view="side", door_open=1 - shut, wheel_angle=go / (.48 * BUS_M))
            x, y = X + 3.31 * BUS_M, BUS_Y - 2.50 * BUS_M                           # the same line as on the sign inside the bus
            q._box(c, x - .85 * BUS_M, y - .165 * BUS_M, 1.70 * BUS_M, .33 * BUS_M, "10151f", 8, 0); q.text(c, x, y, "07  SCHOOL", .23 * BUS_M, "ffc94d")
            if v > 0:                                                               # soft exhaust close to the ground, no balls
                for i in range(3):
                    u = (v * 1.6 + i * .33) % 1; c.save(); c.translate(X - 6.1 * BUS_M - 90 * u, BUS_Y - 30 - 26 * u); c.scale(70 + 90 * u, 22 + 22 * u); q.halo(c, 0, 0, 1.2, "e6e2dc", .58 * (1 - u)); c.restore()
        s.put(1125, bus)

        def stop(c):
            line(c, [(1395, 1205), (1395, 800)], "2f3746", 13); q._box(c, 1336, 712, 118, 112, "f2b53a", 14, 5); q.text(c, 1395, 752, "BUS", 42, INK); q.text(c, 1395, 795, "07", 34, INK)
        s.put(1206, stop)
        wind = bell(t, .75, 1.5)
        f.on("BEN", "idle", (1215, 1215), 1, turn=-.55 if t < .5 else -.2, over=lambda p: dict(
            emo="surprise" if t < .62 else "sad", mouth=.45 * (1 - ramp(t, .3, .5)), head_x=-.03 * bell(t, .3, .6), look=(-.7, -.1) if t < .7 else (.5, .2), lean=.05 * wind,
            **arms(p, "BEN", {"l": (-.20, -.58), "r": (.14, -.37)}, {})),
            after=lambda c, r: (coin(c, r["hands"]["l"][0] - .01 * px(r), r["hands"]["l"][1] - .06 * px(r), px(r) * 1.25), M._hands(c, dict(who="BEN", r=r), "l")))


CUTS.append(("c02_n2", [cut("corridor:day", "c02_dominoes", (1180, 880, 1.55), "wide"), cut("bus:day", "c02_driver_no", "driver", "close"), cut("town:day", "c02_doors_shut", (1130, 900, 1.35), "full")],
             [("the bus", .55), ("before you", .74)]))
PAN["c02_dominoes"] = (190, 0, 1.04)


# ------------------------------------------------------------------ n3  football, chess
def c02_team_no(s):
    """eleven fold their arms, one two three; the ball comes to him and is taken away again"""
    t = s.u; no = w(s, "no", 1.1)
    with Frame(s) as f:
        spots = [(460 + 95 * i, y) for i, y in enumerate((797, 843, 778, 822, 760, 812, 752, 826, 775, 841, 797))]
        for i, (p, at) in enumerate(zip(cast.TEAM, spots)):
            u = t - .15 - .09 * i
            f.on(p, "arms_crossed" if u > 0 else "idle", at, -1, t=max(0., u) if u > 0 else t + i, over=dict(_wear=dict(number=i + 1), look=(-.7, .05), emo="neutral" if u <= 0 else "focused"))
        k = ramp(t, .05, .75); b = ramp(t, no, no + .55); x = 470 - 185 * k + 420 * b
        f.on("BEN", "idle", (205, 856), 1, over=dict(emo="smile" if t < no + .2 else "sad", look=(.6, .7 if t < no + .3 else .1)))
        s.put(866, lambda c: (oval(c, x, 866, 26, 6, "20402a", None, 0, .3), q.ball(c, x, 866, 235, (x - 470) / 26)))


def bag(c, x, y, m, sq=0.):
    """school bag, (x, y) = middle of its base"""
    c.save(); c.translate(x, y); c.scale(1 + .10 * sq, 1 - .14 * sq)
    line(c, q._curve((-.07 * m, -.36 * m), (-.06 * m, -.47 * m), (.06 * m, -.47 * m), (.07 * m, -.36 * m)), "4a3b2a", .03 * m)
    q._box(c, -.17 * m, -.38 * m, .34 * m, .38 * m, "a9764a", .08 * m, .012 * m); q._box(c, -.12 * m, -.19 * m, .24 * m, .15 * m, "c08d5c", .03 * m, .010 * m); q._box(c, -.17 * m, -.29 * m, .34 * m, .05 * m, "7f5533", 2, 0)
    q._box(c, -.025 * m, -.30 * m, .05 * m, .07 * m, "f4cf56", .01 * m, .008 * m); c.restore()


def members(f, s, t0, look=(-.9, -.1)):
    u = s.u - t0
    for who, seat, d in (("CHESS1", "left", 1), ("CHESS2", "right", -1)):
        yaw = (-.35 if d > 0 else .75) + (.40 * math.sin(math.tau * 1.2 * u) if u > 0 else 0.)
        f.seat(who, seat, "table", eat=False, over=dict(emo="neutral", face_yaw=yaw * (1 if d > 0 else -1), look=look, mouth=0.))


def c02_chess_no(s):
    """two members, one free chair; both shake their heads together"""
    no = w(s, "no", .9)
    with Frame(s) as f:
        members(f, s, no - .15)
        f.on("BEN", "idle", (520, 1150), 1, turn=.8, over=lambda p: dict(emo="smile" if s.u < no + .45 else "sad", look=(.8, .15), **arms(p, "BEN", {"r": (.21, -.56 + .02 * math.sin(5 * s.u)), "l": (-.14, -.37)}, {})))


def c02_chair_taken(s):
    """a bag lands on the free chair"""
    two = w(s, "two", .7); fall = .28; t = s.u
    with Frame(s) as f:
        members(f, s, 99, look=(0., .1))
        seat = SL.seat(s.stage, "president"); m = 300
        k = min(1., max(0., (t - two + fall) / fall)); sq = math.exp(-7 * (t - two)) * math.cos(16 * (t - two)) if t > two else 0.
        if k > 0:
            s.put(seat["floor"] + 1, lambda c: bag(c, seat["x"], seat["y"] + 4 - 420 * (1 - k * k), m, sq))


CUTS.append(("c02_n3", [cut("field:day", "c02_team_no", (790, 690, 1.24), "wide"), cut("chess:day", "c02_chess_no", (1010, 790, 1.5), "medium"), cut("chess:day", "c02_chair_taken", (1170, 835, 2.4), "close")],
             [("the chess", .34), ("the chess club has", .66)]))
PAN["c02_team_no"] = (0, 0, 1.03)


# ------------------------------------------------------------------ n4  the No Book
def flat_book(c, x, y, m):
    """the open No Book lies on the table, seen flat"""
    P = lambda a, b: (x + (a + .28 * b) * m, y - b * m)
    poly(c, [P(-.27, -.055), P(.27, -.055), P(.27, .085), P(-.27, .085)], "c23b3b", INK, .010 * m)
    for d in (-1, 1):
        poly(c, [P(0, -.045), P(d * .245, -.045), P(d * .245, .075), P(0, .075)], q.PAPER, "8a6a4a", .007 * m)
        for i in range(4):
            b = .055 - .026 * i; line(c, [P(d * .03, b), P(d * (.22 if i < 3 or d < 0 else .1), b)], q.PEN if i < 3 or d < 0 else q.BLUE_LINE, .006 * m, .75)


def c02_writes(s):
    """tongue between his teeth, very neat, like a clerk"""
    t = s.u
    with Frame(s) as f:
        def after(c, r):
            hx, hy, R = r["head"]; x, y = r["hands"]["r"][:2]
            line(c, [(x + 6, y + 14), (x - 16, y - 52)], INK, 13); line(c, [(x + 6, y + 14), (x - 16, y - 52)], "e9b24a", 8)
            M._hands(c, dict(who="BEN", r=r), "r")
        f.seat("BEN", "end_l", "write", turn=.55, after=after, over=lambda p: q._overlay(dict(emo="focused", look=(.5, .95), mouth=0., blink=1. if 1.4 < t < 1.5 else 0.), tongue))
        s.put(1136, lambda c: None)

        def book(c):
            x, y = s.rigs["BEN"]["hands"]["r"][:2]; flat_book(c, 1600, 958, 290)
            M.redraw_arm(c, "BEN", s.rigs["BEN"], "r"); after(c, s.rigs["BEN"])
        s.put(1221, book)


def tongue(c, th, sp):
    c.save(); q._mouth_space(c, sp["male"], th); oval(c, .075, .055, .045, .05, "ea7286", "7a2f3a", .018); c.restore()


def c02_no_book(s):
    """the cover falls shut: THE NO BOOK, thick as a brick; the rubber band snaps round it"""
    t = s.u; hit = max(.15, w(s, "no", .1) + .1); snap = w(s, "book", .45, 1) + .12
    k = min(1., t / hit); jolt = 12 * math.exp(-9 * (t - hit)) * math.cos(40 * (t - hit)) if t > hit else 0.
    with Frame(s):
        def go(c):
            m = 2500; x, y = 1200, 690 + jolt - 210 * (1 - k * k)
            oval(c, x + 20, 690 + 470, 380 + 60 * k, 60, "2a1810", None, 0, .32 * k)
            q.book(c, x, y, m, "flat", -.05 + .03 * k, band=False)
            c.save(); c.translate(x, y); c.rotate(-.02); g = ramp(t, snap - .10, snap); bx = .072 * m + 330 * (1 - g); wob = 9 * math.exp(-8 * (t - snap)) * math.sin(60 * (t - snap)) if t > snap else 0.
            q._box(c, bx + wob, -.171 * m, .024 * m, .342 * m, "e8c77a", 5, 7)
            c.restore()
            by = y + 60; q.big_hand(c, x + bx + 170, by, 1.0, "hold", math.pi + .1, sleeve=K.BLUE, wet=False, t=t, side=-1) if t < snap + .25 else q.big_hand(c, x + bx + 170 + 900 * ramp(t, snap + .25, snap + .7), by, 1.0, "reach", math.pi + .1, sleeve=K.BLUE, wet=False, t=t, side=-1)
        s.put(1300, go)


def c02_last_no(s):
    """the pen finishes 638 and rules a line under it"""
    a = w(s, "six", .5)
    with Frame(s) as f:
        rows = q.rows_before(638, 5) + [(638, "Rosie (milk)", "NO")]
        b = w(s, "eight", 1.2)
        f.page(rows, write=(5, 1, .05, max(.6, a + .55)) if s.u < a + .75 else (5, 2, a + .75, .35) if s.u < max(b, a + 1.15) else (5, "rule", max(b, a + 1.15), .45))


CUTS.append(("c02_n4", [cut(KE, "c02_writes", (1510, 850, 2.7), "medium"), cut("page:dusk", "c02_no_book", (1200, 690, .95), "close"), cut("page:dusk", "c02_last_no", (1090, 880, 1.02), "close")],
             [("the no", .42), ("you're at", .63)]))


# ------------------------------------------------------------------ o1, n5  the crisp
def on_crate(f, who, x, face, over=None, after=None, move="sit", front=None, d=None, bands=0, whistle=False):
    """a friend on his crate on the rock; over(p) may use to=dict(r=fn(f) -> plate point) through front"""
    s, dd = f.s, d or HB.ROCK_D + .1

    def go(c, fr):
        X, Y = fr.lens.pt(x, 0, dd); m = fr.lens.m(dd); sc = m / K.PPM
        oval(c, X, Y + .02 * m, .42 * m, .05 * m, "2a2036", None, 0, .22); HB.crate(c, X, Y, m, fr.tod)
        px_, fl = M.seated_at(move, who, X, Y - .30 * m, face, sc); p = M.pose(move, s.u, face, who); p["no_shadow"] = True
        p.update(over(p) if over else {})
        if front:
            p.pop("elbows", None); p = A.touch(p, who, px_, fl, sc, **{h: (X + a * m, Y - b * m) for h, (a, b) in front.items()})
        p = M.fit(p, who); p.update(s._face(who, f.face(who, face))(p))
        mq = K._mq()
        if mq is not None and hasattr(mq, "seat"):
            mq.seat(c, X - .2 * m, X + .2 * m, Y - .30 * m)
        r = K.draw(c, who, px_, fl, p, s.u, sc); r = dict(r, who=who, floor=fl, x=px_, move="sit", d=face, seat=(X - .2 * m, X + .2 * m, Y - .30 * m))
        s.rigs[who] = r
        if bands:
            q.armbands(c, r, bands)
        if whistle:
            q.whistle(c, r)
        if after:
            after(c, r)
        return r
    th = HB.Thing(dd, go, who=who, on_rock=True); f.things.append(th); return th


NEAR = dict(BEN=.06, OMAR=-.80)                                 # both sit on the right side of the red pole, an arm's length apart


def crisp(c, x, y, m, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); oval(c, 0, 0, .040 * m, .026 * m, "f0b850", "8a5a20", max(1.4, .006 * m)); oval(c, -.008 * m, -.004 * m, .016 * m, .008 * m, "fadb8e"); c.restore()


def c02_smaller_things(s):
    """Omar shakes a bag of crisps under Ben's nose"""
    t = s.u; a = w(s, "ask", 2.2, 1); k = ramp(t, a - .45, a); sh = .018 * math.sin(math.tau * 5 * t) * k
    with Frame(s) as f:
        on_crate(f, "BEN", NEAR["BEN"], 1, over=lambda p: dict(emo="sad" if t < a else "surprise", look=(.7, .1 + .5 * k), face_yaw=.75))
        on_crate(f, "OMAR", NEAR["OMAR"], -1, bands=2, whistle=True, over=lambda p: dict(emo="smile", look=(-.8, .1), face_yaw=-.55),
                 front={"l": (-.24 - .12 * k, .60 + .07 * k + sh), "r": (-.03, .52)}, after=lambda c, r: q.crisps(c, r, "l"))


def c02_crisp_in_mouth(s):
    """before Ben can ask, a crisp is in his mouth; Omar grins"""
    t = s.u; k = ramp(t, .25, .62); back = ramp(t, .85, 1.25)

    def stuck(c, r):                                             # it sticks out of his mouth and gets shorter
        if .74 <= t < 1.6:
            hx, hy, R = r["head"]; m = px(r); u = ramp(t, 1.0, 1.6)
            crisp(c, hx + .74 * R - .05 * m * u, hy + .60 * R, 1.25 * m * (1 - .75 * u), .1 + .12 * math.sin(14 * t))
    with Frame(s) as f:
        on_crate(f, "BEN", NEAR["BEN"], 1, over=lambda p: dict(emo="surprise" if t < 1.15 else "happy", mouth=.6 * ramp(t, .1, .3) * (1 - ramp(t, .62, .7)) + (.25 * abs(math.sin(8 * t)) if t > 1.15 else 0.), look=(.8, .35 if t < 1.1 else -.1), face_yaw=.7), after=stuck)
        reach = k * (1 - back)

        def feed(c, r):
            q.crisps(c, r, "r")
            b = s.rigs.get("BEN")
            if t < .74:
                M._hands(c, dict(who="OMAR", r=r), "l"); x, y = r["hands"]["l"][:2]; crisp(c, x - .05 * px(r), y - .02 * px(r), 1.25 * px(r), .2)
        on_crate(f, "OMAR", NEAR["OMAR"], -1, bands=2, whistle=True, over=lambda p: dict(emo="happy", mouth=.35 if t > .8 else 0., look=(-.8, .05), face_yaw=-.5),
                 front={"l": (-.20 - .36 * reach, .56 + .27 * reach), "r": (-.05, .52)}, after=feed)


def c02_not_in_book(s):
    """his finger runs down the names: no Omar anywhere"""
    rows = q.rows_before(639, 6)
    with Frame(s) as f:
        f.page(rows)

        def trace(c):
            # Follow the gap after each name, keeping the forearm below frame.
            row = 5 * ramp(s.u, .1, s.length - .7)
            x = 1200 + 14 * math.sin(6 * s.u)
            y = 180 + 150 * (row + .67)
            c.save()
            c.translate(x, y)
            c.rotate(-.35)
            c.scale(1.35, 1.35)
            for color, width in (("173a72", 176), (K.BLUE, 160)):
                line(c, [(10, 250), (58, 1546)], color, width)
            c.restore()
            q.pointing_hand(c, x, y, 1.35)
        s.put(1301, trace)


CUTS += [("c02_o1", [cut(FISH, "c02_smaller_things", (1340, 800, 2.5), "medium", True)]),
         ("c02_n5", [cut(FISH, "c02_crisp_in_mouth", (1330, 795, 3.4), "close"), cut("page:day", "c02_not_in_book", (1200, 675, .86), "close")], [("and he's", .5)])]


# ------------------------------------------------------------------ n6  the big rock, the armbands
def shoulder_rod(c, r, d=1):
    """fishing rod carried over the shoulder"""
    m = px(r); x, y = r["hands"][M.lead(d)[0]][:2]; a, b = (x + d * .20 * m, y + .10 * m), (x - d * .92 * m, y - 1.02 * m)
    line(c, [a, b], "3a2415", .038 * m); line(c, [a, b], "d9a45c", .022 * m); line(c, [b, (b[0] - d * .02 * m, b[1] + .34 * m)], "f4f7fa", .007 * m)
    M._hands(c, dict(who=r["who"], r=r), M.lead(d)[0])


def tide_sign(c, f):
    """on the harbour wall by the steps: the sea stands over it on a night like that of chapter 1"""
    X, Y = f.lens.pt(9.05, 1.42, .03); m = f.lens.m(.03)
    q._box(c, X - .86 * m, Y - .27 * m, 1.72 * m, .54 * m, "fff6df", .04 * m, .022 * m); q._box(c, X - .82 * m, Y - .23 * m, .40 * m, .46 * m, "f2b53a", .03 * m, .012 * m)
    for i in range(3):
        line(c, [(X + (-.78 + .04 * j) * m, Y + (.12 - .11 * i + .025 * math.sin(j * 1.5)) * m) for j in range(9)], "2b3560", .025 * m)
    q.text(c, X + .21 * m, Y - .10 * m, "HIGH TIDE", .19 * m, INK, w=1.10 * m); q.text(c, X + .21 * m, Y + .11 * m, "COVERS THE ROCK", .13 * m, INK, w=1.10 * m)


def c02_to_the_rock(s):
    """every day after school: rods, kit bag, past the sign that nobody reads"""
    with Frame(s) as f:
        f.things.append(HB.Thing(.05, tide_sign))
        arm = lambda d: lambda p: dict(emo="happy", **arms(p, "BEN", {"r": (.13, -.55)}))
        f.wall("OMAR", 8.23, "walk", d=1, over=dict(emo="smile"), after=lambda c, r: (q.kit_bag(c, r), q.armbands(c, r, 2), q.whistle(c, r)))
        f.wall("BEN", 9.05, "walk", d=1, over=arm(1), after=lambda c, r: shoulder_rod(c, r, 1))


def c02_big_rock(s):
    """the flat rock, dry, twelve metres out; two rods, flat green sea"""
    with Frame(s) as f:
        f.fisher("BEN", x=-1.05, side=-1); f.fisher("OMAR", x=1.05, side=1)
        f.things.append(HB.bucket())
        f.boat("empty", -3.9, depth=12.6)


def c02_knight(s):
    """armbands, whistle, kit bag: he stands there like a knight in armour, looks at the water and takes a step back"""
    t = s.u; a = w(s, "swim", .6); k = ramp(t, a - .1, a + .35)
    with Frame(s) as f:
        on_crate(f, "BEN", -1.5, 1, over=lambda p: dict(emo="smile" if t < a + .2 else "laugh", look=(.8, -.2), face_yaw=.7))

        def pose(p):
            hip = {"l": (-.155, -.37), "r": (.155, -.37)}
            return dict(emo="proud" if False else "confident" if k < .3 else "scared", look=(-.1 - .3 * k, .9 * k), lean=.05 * k, face_yaw=-.12, face_roll=-.05 * k, **arms(p, "OMAR", hip, {"l": (-.24, -.47), "r": (.24, -.47)}))
        q_ = f.omar("stand", over=pose, x=-.50)
        old = q_.fn

        def go(c, fr):
            r = old(c, fr); q.whistle(c, r); q.kit_bag(c, dict(r, d=-1)); return r
        q_.fn = go


def c02_armband(s):
    """one last serious puff into the left armband, then he pats it"""
    t = s.u; full = min(.95, s.length - .45); air = .25 + .75 * ramp(t, .1, full); puff = abs(math.sin(7 * t)) if t < full else 0.; pat = abs(math.sin(9 * (t - full))) if t > full else 0.
    with Frame(s) as f:
        def pose(p):
            return dict(emo="focused" if t < full else "confident", mouth=.30 + .1 * puff if t < full else 0., look=(-.7, .8), face_yaw=-.55, face_roll=-.16 * (1 - ramp(t, full, full + .2)), head_x=-.025,
                        **arms(p, "OMAR", {"l": (-.25, -.42), "r": (-.115 + .02 * pat, -.545 - .015 * pat)}, {}))
        th = f.omar("stand", over=pose, x=-.45, bands=0)
        old = th.fn

        def go(c, fr):
            r = old(c, fr); m = px(r); arms = sorted(r["arms"], key=lambda a: a[0][0])
            for i, (sh, el, *_) in enumerate(arms[:2]):
                e = 1. if i else air
                q.armband(c, sh[0] + (el[0] - sh[0]) * .60, sh[1] + (el[1] - sh[1]) * .60, m * ((.72 + .36 * air) if not i else 1.) * (1 + .05 * puff * (not i)), math.atan2(el[1] - sh[1], el[0] - sh[0]), e)
            M.redraw_arm(c, "OMAR", r, "r"); q.armband(c, arms[1][0][0] + (arms[1][1][0] - arms[1][0][0]) * .60, arms[1][0][1] + (arms[1][1][1] - arms[1][0][1]) * .60, m, math.atan2(arms[1][1][1] - arms[1][0][1], arms[1][1][0] - arms[1][0][0]))
            q.whistle(c, r); return r
        th.fn = go


def c02_tiny_fish(s):
    """to fish: this one"""
    t = s.u
    with Frame(s) as f:
        def catch(c, r):
            m = px(r); x, y = r["hands"]["r"][:2]; a = .22 * math.sin(5 * t); X, Y = x + .20 * m * math.sin(a), y + .20 * m * math.cos(a)
            line(c, [(x, y), (X, Y)], "f4f7fa", .010 * m); c.save(); c.translate(X, Y); c.rotate(-a + math.pi / 2 + .25 * math.sin(17 * t)); u = .055 * m
            poly(c, [(u * 1.0, 0), (u * 1.9, -u * .6), (u * 1.9, u * .6)], "8fb9a8", "2b4a44", .008 * m); oval(c, 0, 0, u * 1.25, u * .62, "a9d3bf", "2b4a44", .008 * m); oval(c, -u * .7, -u * .1, u * .15, u * .15, INK); c.restore()
            M._hands(c, dict(who="OMAR", r=r), "r")
        on_crate(f, "OMAR", NEAR["OMAR"], 1, bands=2, whistle=True, front={"r": (.47, .98), "l": (.02, .46)}, over=lambda p: dict(emo="confident", look=(.6, .1) if t > .45 else (0., 0.), face_yaw=.25), after=catch)
        on_crate(f, "BEN", NEAR["BEN"], 1, over=lambda p: dict(emo="surprise" if t < .5 else "laugh", look=(.7, -.1), face_yaw=.7))


CUTS.append(("c02_n6", [cut("harbour:day+end", "c02_to_the_rock", (980, 800, 1.18), "wide"), cut("harbour:day+wide", "c02_big_rock", (1130, 690, 1.9), "wide"),
                        cut("harbour:day+rock", "c02_knight", (960, 850, 2.05), "full"), cut("harbour:day+rock", "c02_armband", (1070, 805, 3.9), "close"), cut(FISH, "c02_tiny_fish", (1400, 795, 2.9), "medium")],
             [("on the big", .30), ("omar can't", .57), ("he wears", .74), ("to fish", .91)]))
PAN["c02_big_rock"] = (30, 10, 1.10)


# ------------------------------------------------------------------ n7  Mia
def sunbeam(c, t):
    """afternoon sun from the window on her desk"""
    g = cairo.LinearGradient(330, 560, 820, 960); g.add_color_stop_rgba(0, 1, .93, .62, .26); g.add_color_stop_rgba(1, 1, .93, .62, 0)
    c.new_path(); c.move_to(300, 480); c.line_to(480, 500); c.line_to(980, 1000); c.line_to(560, 1060); c.close_path(); c.set_source(g); c.fill()
    for i in range(9):
        a = i * 2.4; oval(c, 520 + 40 * i + 18 * math.sin(.7 * t + a), 700 + (i * 67) % 230 + 14 * math.cos(.6 * t + a), 3.2, 3.2, "fff6cf", None, 0, .8)


def mia(f, s, over=None):
    base = dict(emo="smile", look=(-.6, .0), arms_front=True); base.update(over or {})
    f.seat("MIA", "r1c1", "sofa", d=-1, turn=.75, over=hands(s, "MIA", "r1c1", base, -1, l=(622, 868), r=(706, 906)))
    s.put(1001, lambda c: sunbeam(c, s.u))


def c02_mia(s):
    """past Ben's ear: Mia at the window, sun in her hair"""
    t = s.u
    with Frame(s) as f:
        mia(f, s, dict(blink=1. if .9 < t < 1.0 else 0.))
        k = 640 / K.PPM

        def back(c):
            p = M.pose("idle", t, -1, "BEN"); p.update(no_shadow=True, _mq_air=True, motion_yaw=-.35, face_yaw=-.35, head_x=-.01 + .004 * math.sin(2 * t), face_roll=-.07)
            K.draw(c, "BEN", 985, 1560, p, t, k, view="back")
        s.put(1340, back)


def c02_tips(s):
    """he leans over to speak to her, tips, saves himself with both arms and looks for a pencil"""
    t = s.u; go = ramp(t, .05, .75); slip = ramp(t, .75, .95); save = ramp(t, 1.0, 1.25); down = ramp(t, 1.45, 1.75)
    with Frame(s) as f:
        mia(f, s, dict(look=(-.6, 0.) if t < 1.2 else (.8, .2), emo="smile" if t < 1.2 else "surprise", face_yaw=-.75 + 1.25 * ramp(t, 1.15, 1.4)))
        lean = -.16 * go - .34 * slip + .42 * save; X = 1022
        base = lambda p: dict(emo="smile" if t < .72 else "surprise" if t < 1.5 else "blush", mouth=.3 * (go > .5) * (t < .75) + .5 * slip * (1 - save), lean=lean, face_roll=.6 * lean, look=(-.8, .1) if t < 1.4 else (.5, 1.), face_yaw=-.55 + .75 * down, arms_front=True)
        l = (X - 60 - 60 * slip * (1 - save), 906 - 46 * slip * (1 - save)); r = (X + 62 + 26 * slip * (1 - save), 906 - 90 * slip * (1 - save))
        f.seat("BEN", "r1c2", "sofa", d=-1, over=hands(s, "BEN", "r1c2", base, -1, l=l, r=r))


def c02_empty_line(s):
    """at the bottom, alone: Mia, and nothing after it"""
    with Frame(s) as f:
        f.page(q.rows_before(639, 4) + [("", "", None), ("", "Mia", "")], write=(5, 1, w(s, "her", 1.8) - .1, .5))


CUTS.append(("c02_n7", [cut("class:day", "c02_mia", (745, 815, 2.7), "medium"), cut("class:day", "c02_tips", (850, 815, 2.55), "medium"), cut("page:day", "c02_empty_line", (1200, 675, .86), "close")],
             [("she sits", .24), ("there's an", .54)]))


# ------------------------------------------------------------------ n8, n9  seventeen
CAKE = (1648, 966)


def family(s, f, ben, lit=True, blow=0., cheer=0., omar="smile", bend=None):
    """Ben and Rosie behind the table, Omar with his paper hat at the end, Mum behind them"""
    t = s.u
    f.on("MOM", "clap" if cheer else "idle", (1925, 1008), -1, turn=.25, over=dict(emo="happy", look=(-.6, .5)))
    f.seat("ROSIE", "table_r", "sofa", d=-1, turn=.55, over=hands(s, "ROSIE", "table_r", dict(emo="smile", look=(-.7, .3), face_roll=.02 * math.sin(1.5 * t + 1), arms_front=True), -1, l=(1722, 950), r=(1812, 950)))
    f.seat("OMAR", "end_r", "table", eat=False, turn=.8, over=dict(emo=omar, look=(-.7, .1)))
    f.seat("BEN", "table_l", "sofa", d=1, turn=.35, over=hands(s, "BEN", "table_l", ben, 1, l=(1482, 948), r=(1552, 962)))

    def top(c):
        if not cheer:  # the cake slides onto the table in the next insert
            q.cake(c, *CAKE, 300, lit=lit and bend is None, t=t, blow=blow)
        if bend is not None:
            flame(c, CAKE[0], CAKE[1] - .24 * 300, 25 + 7 * bend, bend, t)
        for who in ("BEN", "ROSIE"):
            for h in "lr":
                M.redraw_arm(c, who, s.rigs[who], h)
    s.put(1220, top)


def c02_seventeen(s):
    t = s.u
    with Frame(s) as f:
        family(s, f, dict(emo="happy", look=(.4, .5), mouth=.15 + .1 * math.sin(4 * t), arms_front=True), cheer=1.)


def c02_one_candle(s):
    """INSERT: a very small cake is pushed in; Rosie's hand puts one candle on it, it burns"""
    t = s.u; put = w(s, "candle", 1.2) + .02; k = ramp(t, put - .55, put); fire = t > put + .28; x0 = 1200 - 900 * (1 - ramp(t, -.1, .45)); m, y = 1750, 1010
    with Frame(s):
        def go(c):
            q._table(c, "c07a4c", "8a4f45", 700); q.halo(c, x0, 700, 900, "ffd27a", .35 if fire else .12)
            oval(c, x0, y + 18, 380, 60, "4a2418", None, 0, .35)
            c.save(); c.rectangle(-10, y - .127 * m, 2420, 900); c.clip(); q.cake(c, x0, y, m, lit=False); q._box(c, x0 - .021 * m, y - .121 * m, .042 * m, .022 * m, "f7a9bd", 0, 0); c.restore()
            line(c, [(x0 - .03 * m, y - .125 * m), (x0 + .03 * m, y - .125 * m)], "2b2630", .007 * m)
            if fire:
                q.cake(c, x0, y, m, lit=True, t=t)
            elif k > 0:
                dy = -430 * (1 - k); c.save(); c.translate(0, dy); c.rectangle(x0 - .2 * m, y - .36 * m, .4 * m, .228 * m); c.clip(); q.cake(c, x0, y, m, lit=False); c.restore()
            if k > 0:
                dy = -430 * (1 - k)
                if t < put + .7:
                    off = 1100 * ramp(t, put + .06, put + .6); sp = K.spec("ROSIE")
                    q.big_hand(c, x0 + 190 + off, y - .19 * m + dy, 1.15, "hold" if off < 40 else "reach", math.pi - .12, sp["skin"], sp["top"], False, t, -1)
        s.put(1300, go)


def c02_wish(s):
    """he shuts his eyes; the flame bends TOWARDS his mouth, as if it wanted to hear the wish"""
    t = s.u; a, b = w(s, "somebody", .7), w(s, "yes", 3.)
    k = ramp(t, a - .1, a + .9); talk = a < t < b + .3
    with Frame(s) as f:
        family(s, f, dict(emo="smile", blink=1. if t > .25 else 0., look=(.4, .4), face_roll=.022 * math.sin(1.9 * t), head_x=.004 * math.sin(1.3 * t), mouth=.16 * abs(math.sin(5.5 * t)) if talk else 0., lean=.05, arms_front=True), bend=k * (.94 + .06 * math.sin(6 * t)))


def flame(c, x, y, h, bend, t):
    """flame of the wish: h px high; bend 0..1 = it stretches towards the point up left where his mouth is"""
    h *= 1 + .06 * math.sin(17 * t); tip = (x - 1.55 * h * bend, y - h * (1 - .10 * bend)); mid = (x - .25 * h * bend, y - .75 * h)
    q.halo(c, x - .3 * h * bend, y - .4 * h, 5 * h, "ffd27a", .5)
    for k_, col in ((1., "ff9a2e"), (.60, "ffe27a")):
        tx, ty = x + (tip[0] - x) * k_, y + (tip[1] - y) * k_; mx, my = x + (mid[0] - x) * k_, y + (mid[1] - y) * k_; b = .30 * h * k_
        c.new_path(); c.move_to(x, y); c.curve_to(x + 1.2 * b, y - .5 * b, mx + b, my, tx, ty); c.curve_to(mx - b, my + .55 * h * k_ * (.35 + .5 * bend), x - 1.2 * b, y - .5 * b, x, y); c.close_path(); K._rgb(c, col); c.fill()


SMOKE = [(0, 0), (.010, -.04), (-.010, -.085), (.004, -.13)], [(0, -.215), (.001, -.245), (.030, -.275), (.048, -.31), (.030, -.35), (-.008, -.358), (-.038, -.332)]


def smooth(p, n=10):
    out = []
    for i in range(len(p) - 1):
        a, b, d, e = p[max(0, i - 1)], p[i], p[i + 1], p[min(len(p) - 1, i + 2)]
        out += [tuple(.5 * (2 * b[j] + (d[j] - a[j]) * v + (2 * a[j] - 5 * b[j] + 4 * d[j] - e[j]) * v * v + (3 * b[j] - a[j] - 3 * d[j] + e[j]) * v ** 3) for j in (0, 1)) for v in (k / n for k in range(n))]
    return out + [p[-1]]


def smoke(c, x, y, m, u):
    """one thread of smoke that ends as a small question mark: thread, dot, hook (u = seconds)"""
    c.push_group()
    for pts, a, b, lw in ((smooth(SMOKE[0]), 0., .55, .010), (smooth(SMOKE[1]), .75, 1.55, .017)):
        k = ramp(u, a, b); n = round(k * len(pts))
        if n > 1:
            line(c, [(x + (px_ + .003 * math.sin(3 * u - 22 * py)) * m, y + py * m) for px_, py in pts[:n]], "e4e8f2", lw * m)
    d = ramp(u, .5, .75)
    if d > 0:
        oval(c, x + .001 * m, y - .178 * m, .013 * m * d, .013 * m * d, "e4e8f2")
    c.pop_group_to_source(); c.paint_with_alpha(.90)


def dim(c, a, x, y, r=520):
    """the light of one candle is gone"""
    c.rectangle(-10, -10, 2420, 1370); K._rgb(c, "0a0f26", .80 * a); c.fill()


def c02_smoke(s):
    """he blows; black; a thread of smoke in the shape of a small question mark"""
    t = s.u; out = w(s, "goes", .5) + .12
    with Frame(s) as f:
        family(s, f, dict(emo="focused" if t < out + .2 else "surprise", mouth=.35 if t < out + .15 else 0., look=(.5, .7) if t < out + .9 else (.45, .1), lean=.07 * (1 - ramp(t, out, out + .5)), arms_front=True), lit=t < out, blow=.9 * ramp(t, out - .4, out - .05))
        if t >= out:
            s.put(1300, lambda c: dim(c, ramp(t, out, out + .08), *CAKE))
            s.put(1301, lambda c: smoke(c, CAKE[0], CAKE[1] - .24 * 300, 430, t - out - .05))


CUTS.append(("c02_n8", [cut(KN, "c02_seventeen", (1690, 800, 1.75), "wide"), cut(KN, "c02_one_candle", (1200, 760, 1.0), "close"), cut(KN, "c02_wish", (1600, 846, 3.75), "close")], [("one cake", .25), ("and you wish", .56)]))


@lru_cache(1)
def dark_town():
    """the same street with every lamp out: bright and warm places fall to night blue, the moon stays"""
    a = np.asarray(SL.paint("sn_town:night").convert("RGB"), np.float32); lum = a.max(axis=2, keepdims=True); yy, xx = np.ogrid[:a.shape[0], :a.shape[1]]
    lim = 46 + .16 * np.minimum(lum, 130); b = a * np.minimum(1., lim / np.maximum(lum, 1)); g = b.mean(axis=2, keepdims=True); b = g + (b - g) * .45; b = b * np.array((.62, .74, 1.12), np.float32)
    moon = (np.clip(1.4 - np.hypot(xx - 1328, yy - 170) / 60, 0, 1)[..., None]).astype(np.float32); b = b * (1 - moon) + a * moon
    o = np.zeros((*a.shape[:2], 4), np.uint8); o[..., :3] = np.clip(b, 0, 255)[..., ::-1]; o[..., 3] = 255
    return cairo.ImageSurface.create_for_data(o, cairo.FORMAT_RGB24, a.shape[1], a.shape[0]), o


def dog(c, x, y, m, sit=0., t=0., up=0.):
    """a small street dog, looks to the right; sit 0..1"""
    c.save(); c.translate(x, y); c.scale(m, m); col, ed, lw = "8a6a52", "2a1f22", .016
    k = sit; back = (-.20, -.30 + .13 * k); chest = (.15, -.32 - .03 * k)
    wag = .06 * math.sin(9 * t) * (1 - k); line(c, q._curve((back[0] - .05, back[1] + .02), (-.34, -.34 + .16 * k), (-.38, -.46 + .26 * k + wag), (-.33, -.54 + .34 * k + wag)), ed, .062); line(c, q._curve((back[0] - .05, back[1] + .02), (-.34, -.34 + .16 * k), (-.38, -.46 + .26 * k + wag), (-.33, -.54 + .34 * k + wag)), col, .036)
    for a, b in (((-.20, -.22), (-.21 + .12 * k, 0)), ((-.13, -.22), (-.12 + .12 * k, 0)), ((.12, -.24), (.12, 0)), ((.18, -.24), (.19, 0))):
        line(c, [a, (b[0], -.03)], ed, .075); line(c, [a, (b[0], -.03)], col, .047); oval(c, b[0] + .02, -.022, .045, .022, col, ed, lw)
    c.save(); c.translate((back[0] + chest[0]) / 2, (back[1] + chest[1]) / 2); c.rotate(math.atan2(chest[1] - back[1], chest[0] - back[0])); oval(c, 0, 0, .27, .125, col, ed, lw); c.restore()
    if k > .4:
        oval(c, -.15, -.12, .12 * k, .115 * k, col, ed, lw)
    hx, hy = .25, -.52 - .02 * k - .02 * up; line(c, [chest, (hx, hy)], ed, .17); line(c, [chest, (hx, hy)], col, .138); line(c, [(chest[0] - .005, chest[1] - .07), (chest[0] + .10, chest[1] - .02)], "d9573f", .036)
    c.save(); c.translate(hx, hy); c.rotate(-.28 * up); oval(c, .125, .035, .085, .055, "b99a7c", ed, lw); oval(c, 0, 0, .125, .115, col, ed, lw); oval(c, .125, .035, .072, .043, "b99a7c"); oval(c, .195, .015, .026, .020, ed)
    oval(c, .045, -.025, .030, .036, "fffdf6", ed, .008); oval(c, .056, -.028, .015, .020, ed); c.save(); c.translate(-.055, -.05); c.rotate(.35); oval(c, 0, .055, .046, .092, "5f4636", ed, lw); c.restore(); c.restore(); c.restore()


BANDS = ((1040, 1420), (420, 1040), (1420, 1860), (0, 420), (1860, 2400))      # far end of the street first, then house by house


def c02_every_light(s):
    """window by window the street goes dark, for one second, and comes back; one dog sits down"""
    t = s.u; a = w(s, "so", .6); b = a + .10 * len(BANDS) + 1.
    with Frame(s, people=None):
        def lights(c):
            sf = dark_town()[0]
            lv = {}
            for i, (x0, x1) in enumerate(BANDS):                                    # they flicker once when they return
                lv[x0, x1] = float(a + .10 * i <= t < b + .06 * i or b + .06 * i + .05 < t < b + .06 * i + .10)
            if any(lv.values()):
                g = cairo.LinearGradient(0, 0, 2400, 0)                              # soft edges between the houses: light has no ruler
                for (x0, x1), v in sorted(lv.items()):
                    g.add_color_stop_rgba((x0 + 45) / 2400 if x0 else 0, 0, 0, 0, v); g.add_color_stop_rgba((x1 - 45) / 2400 if x1 < 2400 else 1, 0, 0, 0, v)
                c.set_source_surface(sf, 0, 0); c.mask(g)
        s.put(1236, lights)
        night = .55 * ramp(t, a + .1, a + .25) * (1 - ramp(t, b, b + .15))

        def animal(c):
            oval(c, 1080, 1177, 95, 12, "10142c", None, 0, .35); c.push_group(); dog(c, 1080, 1175, 310, ramp(t, a + .55, a + .85), t, ramp(t, a + .15, a + .4))
            c.set_operator(cairo.OPERATOR_ATOP); K._rgb(c, "1b2350", .18 + night); c.paint(); c.pop_group_to_source(); c.paint()
        s.put(1240, animal)


CUTS.append(("c02_n9", [cut(KN, "c02_smoke", (1605, 838, 3.55), "close"), cut("town:night", "c02_every_light", (1200, 700, 1.02), "wide")], [("for one", .38)]))
PAN["c02_every_light"] = (-30, 70, 1.08); PAN["c02_empty_line"] = (-35, 176, 1.12, "ease")


def overlay(c, shot, u, t, camera):
    # no page turn where somebody speaks at once (c02_no, c02_smaller_things): his bubble would hang on the paper
    q.turns(c, shot, u, into=("c02_seventeen",), out=("c02_empty_line",))
