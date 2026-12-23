"""Chapter 1: the night on the rock, told first. Seconds are local to the shot; said() takes them from the voice."""
import math

import sn_kit as q
from sn_kit import HB, Frame, K, M, cut, first_cut, first_picture, grip_cut, grip_picture, ramp, wall_frame      # noqa: F401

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


# ------------------------------------------------------------------ n1  second 1, the place, the chest, the arms
def c01_place(s):
    """everything in one look: the rock is gone, a tiny boat, the wall full of people"""
    with Frame(s, water=.80, wave=.9) as f:
        f.omar("pole")
        f.boat("sit", -4.6)


def c01_chest(s):
    """a wave climbs over his chest and runs off again"""
    with Frame(s, water=.74 + .10 * q.bell(s.u, .1, 1.9), wave=.85) as f:
        f.omar("pole", emo="scared", over=dict(look=(-.2, .9 if s.u < .9 else -.1)))


CUTS.append(("c01_n1", [first_cut(), cut("harbour:storm+wide", "c01_place", (1200, 560, 1.25), "wide"), cut(ROCK, "c01_chest", (1165, 800, 3.1), "close"), grip_cut()],
             [("in the sea", .30), ("the water", .45), ("and he can't", .75)]))


# ------------------------------------------------------------------ n2  nobody tied him; Ben cannot hold that look
def c01_no_rope(s):
    with Frame(s, water=.78) as f:
        f.omar("pole", over=dict(emo="sad", look=(-.55 * ramp(s.u, .92, 1.4), .88 * (1 - ramp(s.u, .35, .95))), blink=1. if .9 < s.u < 1.02 else 0.), turn=.12)


def c01_ben_drops_eyes(s):
    a = w(s, "yes", 2.6) - .55
    k = ramp(s.u, a, a + .5)
    with Frame(s, water=.80) as f:
        f.boat("sit", -4.4, depth=13.6, over=lambda p: dict(emo="scared" if k < .3 else "sad", look=(.75 * (1 - k), .05 + .85 * k), face_roll=.13 * k, head_x=.02 * k, lean=.03 + .07 * k,
                                                            blink=1. if 1.1 < s.u < 1.22 else .22 * k), turn=.45)


CUTS.append(("c01_n2", [cut(ROCK, "c01_no_rope", (1190, 839, 3.45), "close"), cut(BOAT, "c01_ben_drops_eyes", (1270, 728, 2.03), "close")], [("you asked", .33)]))


# ------------------------------------------------------------------ n3  three hundred people
def c01_three_hundred(s):
    with Frame(s):
        pass


def belt_on_rail(x, depth=0.):
    """a lifebelt with its rope hangs unused on the railing"""
    def go(c, f):
        X, Y = f.lens.pt(x, HB.WALL_H + .50, depth); m = f.lens.m(depth)

        def paint(c):
            q.line(c, [(X, Y - .20 * m), (X - .02 * m, Y - .28 * m), (X + .02 * m, Y - .28 * m), (X, Y - .20 * m)], "d9cfae", .035 * m)
            HB.belt(c, X, Y, .20 * m)
        HB.graded(c, f.tod, paint)
    return HB.Thing(.06, go)


def c01_belts_unused(s):
    """they stand right beside the lifebelts and wave"""
    with Frame(s) as f:
        f.things += [belt_on_rail(7.2), belt_on_rail(9.4)]


def c01_woman_smiles(s):
    with Frame(s) as f:
        f.wall("WOMAN", q.WOMAN_X, "idle", d=-1, turn=.12)


CUTS.append(("c01_n3", [cut(WALL, "c01_three_hundred", "wide", "wide"), cut(END, "c01_belts_unused", (690, 705, 2.22), "medium"),
                        cut(END, "c01_woman_smiles", wall_frame(END, ("WOMAN", q.WOMAN_X), size="close"), "close")], [("they could", .5), ("they're all", .72)]))


# ------------------------------------------------------------------ n4  all of it is for him
def c01_for_him(s):
    k = ramp(s.u, w(s, "that", .8), w(s, "that", .8) + .6)
    with Frame(s, crowd="smile_wave", eye=1.75) as f:
        f.boat("sit", -4.4, depth=15.6, wear=dict(view="back"), over=lambda p: dict(emo="sad", head_x=0., root_y=p.get("root_y", 0.) + .035 * k, face_roll=.10 * k))


CUTS.append(("c01_n4", [cut(BOAT, "c01_for_him", (1110, 436, 1.68), "wide")]))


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
        f.page(q.rows_before(412, 6))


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


PAN["c01_place"] = (0, 6, 1.05); PAN["c01_three_hundred"] = (-50, 6, 1.12); PAN["c01_belts_unused"] = (15, 32, 1.07)
