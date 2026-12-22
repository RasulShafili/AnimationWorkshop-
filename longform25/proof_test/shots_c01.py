"""Chapter 1: the lake in the evening, then six weeks earlier in the sun."""
import math

from filmkit.chapters import beat
from filmkit.lib import FX, K, OB, X

EVE, DAY = "park_lake:dusk", "park_lake"
CUTS = [
    ("c01_n1", [beat(EVE, (1230, 850, 1.2), "c01_ben_heals_runner", "wide"),
                beat(EVE, (1230, 965, 2.35), "c01_gold_light", "close"),
                beat(EVE, (1230, 850, 1.3), "c01_runner_stands_up", "wide")], [("gold light", .55), ("he stands", .8)]),
    ("c01_n2", [beat(EVE, (1610, 790, 1.85), "c01_crowd_films", "medium"),
                beat(EVE, (1130, 850, 2.6), "c01_ben_looks_at_hands", "close")], [("know what", .55)]),
    ("c01_n3", [beat(DAY, (700, 760, 1.35), "c01_ben_pushes_chair", "wide")]),
    ("c01_pk1", [beat(DAY, (1010, 790, 1.9), "c01_pike_shouts", "medium", True)]),
    ("c01_n4", [beat(DAY, (1240, 820, 2.1), "c01_pike_grabs_wrist", "full")]),
    ("c01_n5", [beat(DAY, (1245, 760, 3.7), "c01_gold_up_the_arm", "close"),
                beat(DAY, (1330, 790, 1.4), "c01_pike_walks_away", "wide")], [("he gets up", .25)]),
    ("c01_o1", [beat(DAY, (1230, 810, 1.6), "c01_omar_soup", "medium", True)]),
]
PAN = {"c01_ben_pushes_chair": (500, 0), "c01_pike_shouts": (330, 0)}
AIR = set()
WAIVE = {"EYELINE": {"c01_pike_shouts"}}              # he shouts at the road, the one who pushes is behind him
NEW_TIME = {"c01_n4_01", "c01_o1_01"}                # at the lake later; a minute after he left

X0, Y0 = 1120, 1085                                  # Ben and the runner on the lawn
CHAIR = (1060, 940)                                  # the wheelchair on the path


def watchers(s, states):
    s.crowd(560, 1960, 860, 945, 2, 7, states, seed=4, gap=(1010, 1330))


def healing(s, start, glow=True):
    def light(c, r):
        X.leg_cast(c, r["RUNNER"], r["leg"], splint=True)
        if glow:
            FX.heal_pulse(c, *r["hit"], s.u, 100)
            FX.heal_run(c, 0, 0, s.u - .5, 20, path_=r["path"], dur=1.2)
    s.pair("heal_shin", ("BEN", "RUNNER"), (X0, Y0), start=start, after=light)


def c01_ben_heals_runner(s):
    watchers(s, "watch")
    healing(s, .6, False)


def c01_gold_light(s):
    watchers(s, "gasp")
    healing(s, -5)


def c01_runner_stands_up(s):
    watchers(s, [(0, "gasp"), (1.3, "cheer")])
    x = X0 + .30 * K.height("RUNNER", s.scale(Y0))
    s.on("BEN", "kneel", (X0 - 80, Y0), d=1, over=dict(emo="smile", look=(.5, -.9)))
    s.on("RUNNER", "get_up", (x, Y0), d=-1, over=dict(emo="surprise"))
    s.put(Y0 + 1, lambda c: FX.heal_done(c, x, Y0, s.u - .5, 480))


def c01_crowd_films(s):
    watchers(s, "film")


def c01_ben_looks_at_hands(s):
    watchers(s, "film")
    def gold(c, r):
        for h in "lr":
            FX.heal_pulse(c, *r["hands"][h], s.u, 42)
    s.on("BEN", "stare_hands", (X0, Y0), over=dict(smoke=0., look=(.6, 1.), face_roll=.22), after=gold)


def c01_ben_pushes_chair(s):
    s.pair("push_wheelchair", ("BEN", "PIKE"), (420, 940), over={"PIKE": dict(emo="angry")})


def c01_pike_shouts(s):
    s.pair("push_wheelchair", ("BEN", "PIKE"), (900, 940), over={"PIKE": dict(emo="angry")})


def grab(s, start, glow=False, shout=False):
    angry = dict(emo="angry", mouth=.25 + .55 * abs(math.sin(s.u * 9))) if shout else {}
    def light(c, r):
        FX.heal_pulse(c, *r["hit"], s.u, 55)
        FX.heal_run(c, 0, 0, s.u - .2, 11, path_=r["path"], dur=1.)
    s.pair("chair_grab", ("BEN", "PIKE"), CHAIR, start=start, after=light if glow else None, over={"PIKE": angry})


def c01_pike_grabs_wrist(s):
    grab(s, .9, shout=s.u > 1.3)


def c01_gold_up_the_arm(s):
    grab(s, -5, True)


def c01_pike_walks_away(s):
    x, y = CHAIR
    m = s.scale(y) * K.PPM
    g = OB.where("wheelchair", x + .35 * m, y, m)
    s.put(y, lambda c: OB.wheelchair(c, x + .35 * m, y, m, layer="back"))
    s.rise("PIKE", g["seat"], (2300, y), t0=0., over=dict(emo="happy"))
    s.put(y, lambda c: OB.wheelchair(c, x + .35 * m, y, m, layer="front"))
    s.on("BEN", "shrug", (x + 320, y - 55), d=-1)


def c01_omar_soup(s):
    s.on("BEN", "facepalm", (930, 1010), d=1)
    s.crowd(1590, 2100, 850, 870, 1, 4, [(0, "watch"), (1.2, "point")], seed=9)
    s.walk("OMAR", (1650, 1010), (1330, 1010), t0=0., gait="carry", stand="hold_box", hold="soup_pot")
