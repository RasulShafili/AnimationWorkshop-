"""c06 COST + LOW POINT — motel (Dad finds the knob), Ben alone at the tape (600), the door frame in the dial glow,
planes curve, Voss's robot folds, her team pinned, LIVE TV. planes() is also the c01 flash-forward house_glow_ff."""
import math

import hh_kit as KT
import hh_sets as S
import hh_scenes as SC
from hh_kit import A, A2, I, F, HC, act, idle, talk, walking, seg, ease, eout, H, MQ, PPM, dust, impact_lines, extra, extra_n
from sets_kit import box, oval, poly, line, label, halo, gradient
import shots_c04 as C04

SW = 1120
MF = SC.MOTEL.FLOOR if hasattr(SC.MOTEL, "FLOOR") else 1120


# ------------------------------------------------------------------ motel
def knob_in_hand(c, rig, side):
    x, y = rig["hands"][side]
    SC.knob_prop(c, x, y - 16, 18, .5)
    MQ.prop(c, "knob", (x, y), held_by=("DAD", side))


def rosie_bed(k, phones=0.):
    """Rosie sitting up on bed 2 (motel), headphones on when phones > .5."""
    pose = {"emo": "angry", "look": (-.6, .1)}
    if 0 < phones < .7:
        pose["reach"] = {"l": (-.12, -.84), "r": (.12, -.84)}
    rig = SC.in_bed(k, "ROSIE", SC.MOTEL.BED1_X, MF, True, pose)
    if phones > .5:
        SC.headphones(k.c, rig, rig["h"])
    return rig


FAMILY_CASES = (("e0703a", 0), ("2f6fc4", 1), ("ee7fb0", 0), ("3f9a55", 1))     # same four as c05_n8 (Ben's pink, …)


def motel_cases(c):
    """The family's four suitcases (c05_n8 colours) stood against the back wall, behind everyone's path."""
    for j, (col, alt) in enumerate(FAMILY_CASES):
        SC.suitcase(c, 1600 + j * 105, MF - 30 - 6 * alt, col, .92)


def motel_people(k, dad_pose, ben_pose, knob=True, rosie=True):
    c = k.c
    motel_cases(c)
    if rosie:
        rosie_bed(k)
    act(k, "MOM", 1560, MF, A.merge(idle(k, -1, "sad"), motion_yaw=-.15, look=(-.8, -.1),        # near-frontal: no ELBOW
                                     reach={"r": (.07, -.56), "l": (-.07, -.56)}))
    act(k, "BEN", 860, MF, ben_pose)
    rig = act(k, "DAD", 1180, MF, dad_pose, keys=3)
    if knob:
        knob_in_hand(c, rig, "l")
    return rig


def motel_knob(k):
    c, p, t = k.c, k.p, k.t
    up = ease(seg(p, .15, .45))
    motel_people(k, A.merge(idle(k, -1, "sad"), look=(-.6, -.3 * up), reach={"l": (-.18 - .10 * up, -.55 - .30 * up)}),
                 A.merge(A.look_down_shame(1), look=(.5, .5)))


def ben_confess(k):
    motel_people(k, A.merge(idle(k, -1, "sad"), look=(-.8, .1), reach={"l": (-.25, -.58)}),
                 A.merge(talk(k, 1, "sad", .4), look=(.8, -.1)))


def dad_lied(k):
    motel_people(k, A.merge(talk(k, -1, "sad", .25), look=(-.8, .1), reach={"l": (-.22, -.56)}),
                 A.merge(A.look_down_shame(1), look=(.5, .6)))


def dad_leaves(k):
    c, p, t = k.c, k.p, k.t
    h = H("DAD")
    x = 1180 + h * (I.walk(k.t, .8, facing=1)["travel"] - I.walk(k.t - k.u, .8, facing=1)["travel"])
    motel_cases(c)                                                   # back lane: Dad walks in front of them
    rosie_bed(k, ease(seg(p, .25, .7)))
    act(k, "MOM", 650, MF, A.merge(idle(k, -1, "sad"), look=(-.8, .2)))      # by Rosie's bed, out of Dad's path
    act(k, "BEN", 860, MF, A.merge(A.look_down_shame(1), look=(.6, .4)))
    act(k, "DAD", x, MF, walking(k, 1, .8, "sad", look=(.6, .3)), keys=3)


class step_seat:                                                    # ghost seat for the motel walkway step
    meta = dict(name="step_seat", contacts={"seat": (.12, .38)}, seat_line=.38)

    @staticmethod
    def draw(*a, **kw):
        pass


def dad_curb(k):
    c, p, t = k.c, k.p, k.t
    top = F - KT.IT.seat_height_for("DAD", H("DAD") / PPM) * PPM
    box(c, 700, top, 1000, F - top, "a9a39a", 6); box(c, 700, top, 1000, 12, "c3bdb3", 4)
    MQ.seat(c, 700, 1700, top, "step")
    KT.sit(k, step_seat, "DAD", 1180, F, 1, {"emo": "sad", "look": (.4 + .1 * math.sin(t * .6), .6),       # rubs his hands, breathes
                                              "shrug": .01 * (.5 + .5 * math.sin(t * 1.2)), "head_x": .014 * math.sin(t * .9),
                                              "reach": {"l": (.14 + .02 * math.sin(t * 2.1), -.27), "r": (.20, -.28 + .015 * math.sin(t * 2.1))}})
    halo(c, 1900, 200, 500, 300, "ff5fa8", .10 + .04 * math.sin(t * 9))


# ------------------------------------------------------------------ c06_n3 (Ben alone, 600)
def ben_alone(k):
    c, p, t = k.c, k.p, k.t
    h = H("BEN")
    x = 420 + h * (I.walk(k.t - k.u + min(k.u, 2.2), .55, facing=1)["travel"] - I.walk(k.t - k.u, .55, facing=1)["travel"])
    if k.u < 2.2:
        act(k, "BEN", x, SW, walking(k, 1, .55, "sad", look=(.4, .3)))
    else:
        act(k, "BEN", x, SW, A.merge(idle(k, 1, "sad"), look=(.3, -.5), arms_back=True))
    halo(c, SC.STREET.BEN_X if hasattr(SC.STREET, "BEN_X") else 830, 700, 260, 160, "ffb060", .18 + .08 * math.sin(t * 3))


def dial_600(k):
    import shots_c07 as C07
    C07.dial_crisis(k, 560, 600, .35, .55)


def frame_glow(k):
    c, p, t = k.c, k.p, k.t
    g = .5 + .5 * math.sin(t * 2.2)
    halo(c, 300, 560, 900, 700, "ff9a3c", .18 + .12 * g)
    halo(c, S.HALL_DOOR_X, S.SEAM - 2.16 * PPM, 380, 120, "ffcf7a", .10 + .10 * g)
    for j in range(10):                                                     # dust shaken loose by the pull
        ph = (t * .5 + j / 10) % 1
        oval(c, 900 + (j * 97) % 600, 300 + 700 * ph, 3, 3, "ffe2b0")


# ------------------------------------------------------------------ planes
def planes(k, n=2):
    """Street at night (pull 1): planes curve off their paths toward the glowing house. n planes (2nd starts at p .45)."""
    c, p, t = k.c, k.p, k.t
    hx, hy = 830, 760
    for j in range(n):
        q = seg(p, .02 + .45 * j, .02 + .45 * j + .75)
        if q <= 0:
            continue
        x0, y0 = (-150, 160 + 60 * j) if j == 0 else (2550, 120)
        x1, y1 = (2550, 140) if j == 0 else (-150, 200)
        bend = 520 + 120 * j
        pts = SC.curved_trail(x0, y0, x1, y1, bend, 40, q)
        (ax, ay), (bx, by) = pts[-2], pts[-1]
        SC.plane(c, bx, by, 1.1 - .2 * j, math.atan2(by - ay, bx - ax), trail=pts[:-1])
    halo(c, hx, hy, 380, 260, "ffb060", .20 + .08 * math.sin(t * 3))


def planes_bend(k):
    planes(k, 2)
    act(k, "BEN", 640, SW, A.merge(idle(k, 1, "shock"), look=(.3, -.9)))


def tablet(c, rig, side, t):
    x, y = rig["hands"][side]
    box(c, x - 40, y - 70, 80, 60, "2b2a31", 8); gradient(c, x - 34, y - 64, 68, 48, "1a2a5a", "2f6fc4")
    c.save(); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(2); c.arc(x, y - 40, 16, 0, math.tau); c.stroke(); c.restore()
    oval(c, x + 16 * math.cos(t * 2), y - 40 + 16 * math.sin(t * 2), 4, 4, "ffd257")
    MQ.prop(c, "tablet", (x, y), held_by=("VOSS", side))


def voss_satellites(k):
    c, t = k.c, k.t
    rig = act(k, "VOSS", 1700, SW, A.merge(talk(k, -1, "scared", .5), look=(-.8, -.2), reach={"r": (-.05, -.58), "l": (-.18, -.62)}))
    tablet(c, rig, "l", t)
    act(k, "BEN", 1420, SW, A.merge(idle(k, 1, "sad"), look=(.8, -.1)))


# ------------------------------------------------------------------ robot + team
def robot_folds(k):
    c, p, t = k.c, k.p, k.t
    rx = 120 + 520 * ease(seg(p, 0, .45))
    fold = ease(seg(p, .48, .66))
    depth = .45 * ease(seg(p, .68, 1.))
    if depth > .001:
        SC.HFX.sunk(c, rx, F - 4, PPM, lambda cc, x, y, s, d=1, st=None: SC.robot(cc, x, y, 1., 1.), depth,
                    width_m=1.4, material="wood", seed=8, cracks=1.)
    else:
        SC.robot(c, rx, F - 4, fold, 1., arm=.5 + .5 * math.sin(t * 3) * (1 - fold))
    if .48 < p < .7:
        impact_lines(c, rx, F - 200, seg(p, .48, .6), 220, 10, "fff4e0", 7)
        dust(c, rx, F - 4, seg(p, .55, .9), 240, 8, "c9b8a2")


def team_pinned(k):
    c, p, t = k.c, k.p, k.t
    stop = .42
    for j, x0 in enumerate((1550, 1780, 2010)):
        u = min(k.u, stop * k.dur)
        x = x0 + 430 * (I.walk(k.t - k.u + u, .8, facing=-1)["travel"] - I.walk(k.t - k.u, .8, facing=-1)["travel"])
        if p < stop + j * .04:
            extra(k, f"TEAM{j}", "eef0ee", x, F, walking(k, -1, .8, "scared"), hair="cap", hair_col="2f6fc4", h=440,
                  head=("3a2a24", None, "6a4a3a")[j])
        else:
            q = seg(p, stop + j * .04, stop + j * .04 + .12)
            sq = .45 * ease(seg(p, stop + j * .04 + .06, stop + j * .04 + .16))
            c.save(); c.translate(x, F); c.scale(1, 1 - sq); c.translate(-x, -F)
            extra(k, f"TEAM{j}", "eef0ee", x, F, A.merge(A2.prone(q, -1), emo="shock"), hair="cap", hair_col="2f6fc4",
                  h=440, head=("3a2a24", None, "6a4a3a")[j])
            c.restore()
            dust(c, x - 120, F, seg(p, stop + j * .04 + .06, stop + j * .04 + .4), 200, 7, "8a9a6a")


def tv_live(k):
    c, t = k.c, k.t
    SC.CITY.draw_set(c, dict(t=t, tv=dict(headline="THE HEAVIEST HOUSE ON EARTH", kicker="LIVE", live=True,
                                          viewers="4,000,000 WATCHING", picture="house", t=t, channel="NEWS 7",
                                          ticker="GRAVITY LAB: DO NOT APPROACH MAPLE STREET  ·  PLANES REROUTED")))
    for j, (x, d) in enumerate(((620, 1), (820, 1), (1620, -1), (1820, -1))):
        extra_n(k, j + 4, x, F, A.merge(idle(k, d, "shock"), look=(.5 * d, -.3)), h=430)


def ben_looks(k):
    c, p, t = k.c, k.p, k.t
    rig = act(k, "BEN", 600, SW, A.merge(idle(k, 1, "sad"), motion_yaw=.35, look=(.4, -.7)))
    hx, hy, r = rig["head"]
    halo(c, hx + r * .7, hy, r * 1.4, r * 1.6, "ffb060", .18 + .06 * math.sin(t * 3))


ACT = {
    "motel_knob": motel_knob, "ben_confess": ben_confess, "dad_lied": dad_lied, "dad_leaves": dad_leaves,
    "dad_curb": dad_curb, "ben_alone": ben_alone, "dial_600": dial_600, "frame_glow": frame_glow,
    "planes_bend": planes_bend, "voss_satellites": voss_satellites, "robot_folds": robot_folds,
    "team_pinned": team_pinned, "tv_live": tv_live, "ben_looks": ben_looks,
}


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "frame_glow":
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .25 * ease(p)); cam["cy"] -= 140 * ease(p)
    if a in ("planes_bend", "house_glow_ff"):
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .05 * p)
    if a == "robot_folds":
        cam = CM.shake(cam, u, .5 * shot.duration, 12, .4)
    if a == "ben_looks":
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .1 * ease(p))
    if a == "dial_600":
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .15 * ease(p)); cam = CM.handheld(cam, u, 6)
    return cam
