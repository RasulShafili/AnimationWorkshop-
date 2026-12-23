"""Chapter 1 (v2, 2026-12-23): the power at work, then the night on the rock, told first. Seconds are local to the shot; said() takes them from the voice."""
import math

import shots_c03 as C3
import shots_c04 as C4
import sn_kit as q
from sn_kit import HB, OB, Frame, K, M, cut, first_cut, first_picture, grip_cut, grip_picture, ramp, wall_frame      # noqa: F401

CUTS, AIR, NEW_TIME, PAN = [], set(), set(), {}
WAIVE = {"TEXT_OUT": {"c01_pockets"}}                      # the cinema ticket is tilted; its word lies inside (looked at full size), the check measures an upright box
ROCK, BOAT, WALL, END = "harbour:storm+rock", "harbour:storm+boat", "harbour:storm+wall", "harbour:storm+end"


def w(s, word, last=1., nth=0):
    """second in this shot at which a word of the line begins"""
    start = s.t - s.u
    hits = [a[0] - start for a in s.shot.line["words"] if a[2].lower().strip(".,!?…") == word]
    return hits[min(nth, len(hits) - 1)] if hits else last


def painted(th, fn):
    """fn(c, f, rig) is painted on a person of the harbour, in the light of the night"""
    old = th.fn

    def go(c, f):
        r = old(c, f)
        if r and "head" in r:
            HB.graded(c, f.tod, lambda c: fn(c, f, r) and None)
        return r
    th.fn = go
    return th


# ------------------------------------------------------------------ n1  the power at work: a policeman gives his car away
COP_AT, BEN_AT = (1345, 1120), (1065, 1120)


def police(s, yes, close=False):
    """he asks, TOK, the keys go over; the policeman looks down at his own mouth. yes = second of the TOK (negative = it is over)"""
    t = s.u
    give = ramp(t, yes + .1, yes + .45); take = ramp(t, yes + .35, yes + .7)
    with Frame(s, people=None) as f:
        s.put(1000, lambda c: OB.police_car(c, 1120, 1040, 218, d=1, lights_on=True))
        palm = (1275 - 90 * give, 910 - 56 * give)
        f.on("BEN", "idle", BEN_AT, 1, turn=.6, over=C4.hands(s, "BEN", BEN_AT, dict(emo="happy" if give else "confident", mouth=.5 * abs(math.sin(9 * t)) if t < yes - .2 else .15, arms_front=True),
                                                              r=(1120 + 63 * take, 978 - 112 * take)))
        if t < yes + .15:
            f.ask(t0=0, r=34)

        def officer(p):
            pose = C4.hands(s, "COP", COP_AT, dict(emo="neutral" if t < yes else "surprise", motion_yaw=0., arms_front=True), d=-1, l=palm, r=(1428, 967))(p)
            pose["elbows"] = {"r": (.17, -.45)}
            if close:                                           # his eyes hunt for the thing that said it
                pose.update(look=(.22 * math.sin(2.6 * t) - .1, 1.), mouth=0., blink=0., face_roll=-.10 * ramp(t, .15, .6))
            return pose
        f.on("COP", "idle", COP_AT, -1, turn=.38 if not close else .2, yes=None if close else yes, over=officer)

        def keys(c):
            r = s.rigs["COP"]; x, y = r["hands"]["l"][:2]
            c.save(); c.translate(x, y + 16); c.rotate(.32 * math.sin(11 * t) * (1 - take))
            for col, width in ((C4.INK, 8), ("f4f1d9", 4)):
                c.arc(0, 0, 19, 0, math.tau); K._rgb(c, col); c.set_line_width(width); c.stroke()
            K._poly(c, [(-6, 40), (6, 40), (6, 62), (13, 66), (6, 72), (12, 78), (0, 88), (-6, 82)], "fff1ab", C4.INK, 3)
            q._box(c, -17, 14, 34, 40, "292537", 8, 3); q.oval(c, 0, 31, 8, 8, "ffda67", C4.INK, 2); c.restore()
            M._hands(c, dict(who="COP", r=r), "l")
            if take > .65:
                M._hands(c, dict(who="BEN", r=s.rigs["BEN"]), "r")
        s.put(1225, keys)


def c01_police(s):
    police(s, w(s, "yes", 3.) - .1)


def c01_own_mouth(s):
    police(s, -2., close=True)


CUTS.append(("c01_n1", [cut("town:day", "c01_police", (1200, 800, 2.1), "medium"), cut("town:day", "c01_own_mouth", (1354, 690, 5.6), "close")], [("then", .68, -.1)]))


# ------------------------------------------------------------------ n2  the fire engine
def c01_fire_engine(s):
    C4.engine(s, s.u + C4.KEY_CUT)


CUTS.append(("c01_n2", [cut("fire_engine:night", "c01_fire_engine", (1200, 575, 1.6), "medium")]))


# ------------------------------------------------------------------ n3  everybody; the ones who do not want to; the best week
def c01_carried(s):
    C3.c03_carried(s)


def c01_push_ups(s):
    C3.c03_pike_pumps(s)


def c01_cinema(s):
    C3.c03_cinema(s)


AIR.add("c01_carried")
CUTS.append(("c01_n3", [cut("field:day", "c01_carried", (1190, 650, 1.48), "full"), cut("sports_hall:day", "c01_push_ups", (1230, 865, 1.95), "full"), cut("cinema:night", "c01_cinema", (1240, 620, 1.12), "wide")],
             [("even", .42), ("it's the", .72)]))


# ------------------------------------------------------------------ n4  and it ends here: the rock is gone, the chest, the arms
def c01_place(s):
    """everything in one look: the rock is gone, a tiny boat, the wall full of people"""
    with Frame(s, water=.80, wave=.9) as f:
        f.omar("pole")
        f.boat("sit", -4.6)


CUTS.append(("c01_n4", [cut("harbour:storm+wide", "c01_place", (1200, 560, 1.25), "wide"), first_cut(), grip_cut()], [("your best", .2), ("and he can't", .55)]))


# ------------------------------------------------------------------ n5  everything he owns; the flat little yes; dark
def c01_pockets(s):
    """phone, captain's band, cinema ticket: he holds all of it out to the sea"""
    k = ramp(s.u, w(s, "everything", 1.2), w(s, "everything", 1.2) + .6)

    def pose(p):
        a, b = M.lead(1)
        r = dict(p["reach"]); r[a] = (.25 + .13 * k, -.33 - .19 * k); r[b] = (.13 + .11 * k, -.32 - .19 * k)
        return dict(emo="scared" if k < .5 else "cry", reach=r, look=(.8, .55 - .5 * k), mouth=.35 * k)

    def owned(c, f, r):
        m = f.lens.m(13.6); (ax, ay), (bx, by) = [r["hands"][h][:2] for h in M.lead(1)]
        x, y = (ax + bx) / 2 + .03 * m, min(ay, by) - .02 * m
        y += .035 * m
        c.save(); c.translate(x - .06 * m, y); c.rotate(-.15); q._box(c, -.055 * m, -.23 * m, .11 * m, .20 * m, "2b2f3d", .014 * m, .008 * m); q._box(c, -.042 * m, -.212 * m, .084 * m, .155 * m, "7fb2d6", .004 * m, 0); c.restore()
        c.save(); c.translate(x + .08 * m, y); c.rotate(.24); q._box(c, -.065 * m, -.21 * m, .13 * m, .19 * m, "f4cf56", .006 * m, .008 * m); q.text(c, 0, -.165 * m, "CINEMA", .024 * m, w=.09 * m)
        K._star(c, 0, -.10 * m, .034 * m, K.C("c2486a")); c.restore()
        q._box(c, x - .18 * m, y - .075 * m, .34 * m, .085 * m, "fffdf4", .014 * m, .008 * m); q.text(c, x, y - .032 * m, "C", .068 * m, "c23b3b")
        M._hands(c, dict(who="BEN", r=r))
    with Frame(s, water=.80) as f:
        painted(f.boat("sit", -4.4, depth=13.6, over=pose, turn=.5), owned)


def c01_flat_yes(s):
    """a question we do not hear; his lips begin a word and a flat little yes comes out"""
    a = w(s, "tiny", .9)
    with Frame(s, water=.80) as f:
        o = f.omar("pole", yes=a, over=dict(emo="sad" if s.u < a else "scared", look=(-.8, .1), face_yaw=-.25))

        def hand(c, fr):
            m = fr.lens.m(12.6); k = ramp(s.u, .05, .5); X, Y = fr.lens.pt(-1.05 + .20 * k, 1.12 + .02 * math.sin(3 * s.u), 12.6)
            HB.graded(c, fr.tod, lambda c: q.big_hand(c, X, Y, .30 * m / 330 * 1.0, "open", -.10, sleeve=q.cast.soaked("BEN")["top"], t=s.u) and None)
        f.things.append(HB.Thing(12.6, hand))
        return o and None


def c01_dark(s):
    """a wave goes over the lamp light"""
    k = ramp(s.u, s.length - 1.5, s.length - .35)
    with Frame(s, water=.80 + .05 * k, wave=.85 + .15 * k, lamps=1 - k) as f:
        f.omar("pole")
        f.boat("sit", -4.6)


CUTS.append(("c01_n5", [cut(BOAT, "c01_pockets", (1290, 700, 2.1), "medium"), cut(ROCK, "c01_flat_yes", (1110, 805, 3.3), "close"), cut("harbour:storm+wide", "c01_dark", (1200, 560, 1.15), "wide")],
             [("to hear", .33), ("the word you've", .62)]))


# ------------------------------------------------------------------ n6  the pages turn back
def c01_noes(s):
    """NO, NO, NO, NO: the whole picture is drawn in overlay()"""
    with Frame(s) as f:
        f.page(q.rows_before(638, 6))


CUTS.append(("c01_n6", [cut("page:day", "c01_noes", (1200, 675, .86), "wide")]))


def overlay(c, shot, u, t, camera):
    if shot.action == "c01_noes":
        q.flutter(c, u, n=9, seconds=shot.duration)
    if shot.action == "c01_dark":                                  # the night closes from below like water
        k = ramp(u, shot.duration - 1.1, shot.duration - .15)
        if k > 0:
            for off, col, sp in ((0, "2a5a86", 3.), (70, "1c4066", 2.3), (170, "10264a", 1.8), (300, "070f1f", 1.4)):        # one wave, darker towards its foot
                y = 1120 - 1560 * k + off * (1 + .3 * k)
                pts = [(x, y + 46 * math.sin(x * .0042 + sp * u + off) + 15 * math.sin(x * .013 - 2 * sp * u + off)) for x in range(-20, 1960, 24)]
                c.new_path(); c.move_to(-20, 1120); [c.line_to(*v) for v in pts]; c.line_to(1960, 1120); c.close_path(); K._rgb(c, col); c.fill()
                if off < 100:
                    q.line(c, [(a, b + 10) for a, b in pts], "7fa9c6", 26, .7); q.line(c, pts, "eef6fb", 15)
            if u > shot.duration - .15:
                K._rgb(c, "070f1f"); c.paint()


PAN["c01_place"] = (0, 6, 1.05)
