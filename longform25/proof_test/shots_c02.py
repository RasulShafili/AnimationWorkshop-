"""Chapter 2: the hospital at night."""
from filmkit.chapters import beat

NIGHT = "hospital_room:night"
CUTS = [
    ("c02_n1", [beat(NIGHT, (1240, 740, 1.12), "c02_night_room", "wide")]),
    ("c02_r1", [beat(NIGHT, (1360, 790, 1.4), "c02_rosie_asks", "medium", True)]),
    ("c02_b1", [beat(NIGHT, (1650, 790, 2.2), "c02_ben_talks", "close", True)]),
]
AIR, WAIVE, NEW_TIME = set(), {}, set()


def both(s, ben="sad_sit"):
    s.seat("ROSIE", "sofa", "bed_edge", over=dict(face_yaw=.75, look=(.8, 0), emo="sad"))
    s.seat("BEN", ben, "chair")


def c02_night_room(s):
    both(s)


def c02_rosie_asks(s):
    both(s)


def c02_ben_talks(s):
    both(s)
