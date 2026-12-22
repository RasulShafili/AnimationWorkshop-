"""Film cast module for filmkit (rzC1 2026-12-22) = rz_cast (Ranked Zero people on the island anime rig).
    rig = draw(c, who, x, floor, pose, t=0., scale=1., view="front", **kw)
who = BEN, OMAR, ROSIE, BLAZE, JUNE, VALE, PIP, GOATG, MOM, ICE, TWINA/B, DAD, TEACHER, LBEN, LROSIE, or S0…S11 (students).
HEIGHT[who] = px at scale 1 (PPM px per metre); scale on a plate = sets.scale(stage, floor_y).
sys.path trap: rz_cast puts rankzero FIRST and drops loser/island copies of cast/sets/shots from sys.modules; it must be
the first film import (filmkit imports cast before sets and shots)."""
import sys
from pathlib import Path

HERE = str(Path(__file__).resolve().parent)
import rz_cast as K                                         # noqa: E402

while HERE in sys.path:
    sys.path.remove(HERE)
sys.path.insert(0, HERE)

L, I = K.L, K.I
PPM, M = L.PPM, L.M
CAST, HEIGHT = K.CAST, K.HEIGHT
ORDER, EXTRAS = list(K.ORDER), list(K.EXTRAS)
LEADS = set(K.LEADS)
NX = len(EXTRAS)
SPEAKS_AS = {}                                              # cast id → speaker id in lines.py (all identical here)
QA_NAME = dict(K.QA_NAME)
HEIGHTS = {k: CAST[k]["body"]["height"] for k in ORDER}     # metres


def draw(c, who, x, floor, pose=None, t=0., scale=1., view="front", **kw):
    return K.draw(c, who, x, floor, pose, t, scale, view, **kw)


def height(who, scale=1.):
    return HEIGHT[who] * scale


def extra(i):
    return f"S{int(i) % NX}"
