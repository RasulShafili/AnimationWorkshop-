"""Chapter 1. CUTS = (line id, [beat(set, camera, action, size, dlg)], cues); one function per action, s = Scene.
Scene: s.on / s.seat / s.walk / s.rise / s.pair / s.crowd / s.put (filmkit/lib.py). Copy from longform25/proof_test. Moves: M.find("sad sit"). Effects: FX. Objects: OB."""
from filmkit.chapters import beat
from filmkit.lib import A, FX, K, M, OB, SL       # noqa: F401

CUTS = [
    ("c01_n1", [beat("living_room", "wide", "c01_ben_walks_in", "wide"),
                beat("living_room", "medium", "c01_nobody_looks")], [("nobody could", .6)]),
    ("c01_b1", [beat("living_room", "medium", "c01_ben_talks", dlg=True)]),
]
AIR, WAIVE, NEW_TIME = set(), {}, set()


def c01_ben_walks_in(s):
    s.seat("MOM", "sofa", "sofa_l")
    s.seat("ROSIE", "sofa", "sofa_r")
    s.walk("BEN", "left", "front", t0=.1)


def c01_nobody_looks(s):                 # MOM is outside this picture: do not draw half a person at its edge
    s.seat("ROSIE", "sofa", "sofa_r")
    s.on("BEN", "idle", "front", d=-1)


def c01_ben_talks(s):
    s.seat("ROSIE", "sofa", "sofa_r")
    s.on("BEN", "talk", "front", d=-1)   # he looks at the one he talks to
