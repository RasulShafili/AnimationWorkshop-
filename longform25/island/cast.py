"""Film cast module for filmkit (isC1 2026-12-21) = is_cast (anime-touch layer on the loser rig, owner-approved) +
film-only runtime overrides. is_cast.py itself is not edited.
    rig = draw(c, who, x, floor, pose, t=0., scale=1., view="front", **kw)      # who = BEN, OMAR, … or X0…X11 (extras)
Heights are per BUILD (metres, CAST[who]["body"]["height"]) → HEIGHT[who] px at scale 1 (PPM px/m).

isC1 decisions:
- adults clearly taller than the kids: MS. PARK 1.58 → 1.78 m, KAI 1.46 → 1.70 m (stooped, still taller than every
  kid); ROSIE (14) 1.30 → 1.24 m so she reads as Ben's LITTLE sister; Tank (the big football captain) stays 1.62 m.
- extras X0…X11 = island kids in the same anime look (skin heads, 3D hair) with neutral greys/browns/olive tops and
  hair kinds borrowed from the leads in other colours (never Ben's spikes, never blue/green/pink/purple/red tops).
- motion QA sees characters by their Ch names (BEN, IS_OMAR, …): QA_NAME maps them.
- is_cast puts loser/ and ifn/ in FRONT of sys.path (loser has its own cast/sets/shots modules): the island folder is
  moved back to sys.path[0] here, before filmkit imports sets/shots."""
import sys
from pathlib import Path

HERE = str(Path(__file__).resolve().parent)
import is_cast as K                                         # noqa: E402
while HERE in sys.path:
    sys.path.remove(HERE)
sys.path.insert(0, HERE)
for _m in ("sets", "shots", "audio_cfg", "motionqa_cfg"):  # a loser copy imported by mistake must not stick
    _mod = sys.modules.get(_m)
    if _mod is not None and "/loser/" in str(getattr(_mod, "__file__", "")):
        del sys.modules[_m]

L = K.L
I = K.I
PPM = L.PPM
M = L.M
BUILD = L.BUILD

# ------------------------------------------------------------------ heights (runtime override, isC1)
for _w, _h in (("PARK", 1.78), ("KAI", 1.70), ("ROSIE", 1.24)):
    K.CAST[_w]["body"] = dict(K.CAST[_w]["body"], height=_h)

# ------------------------------------------------------------------ extras (island kids, anime look)
_X = [  # top, pants, skin, hair kind, hair colour, build
    ("8a7f72", "3d3a40", "e8b994", "omar", "3a2a1e", "average"),
    ("8c6a5a", "2f2a2e", "c28a63", "park", "2b1e18", "teen_girl"),
    ("6f7466", "3a3540", "f0cba8", "tank", "5a3a24", "average"),
    ("b0a596", "4a4048", "9c6a48", "mia", "6b4a32", "teen_girl"),
    ("7d6553", "2b2b33", "d9a57c", "omar", "1e1614", "stocky_short"),
    ("84877f", "45403c", "f2d0b0", "rosie", "8a5a34", "teen_girl"),
    ("5f5a57", "3c3440", "b57c56", "tank", "2a1a16", "slim_tall"),
    ("6e4a3a", "33303a", "e6b48e", "park", "4a2f22", "teen_girl"),
    ("7a8270", "3a3a42", "8a5a3c", "omar", "171210", "average"),
    ("c2b5a0", "4a4440", "f4d2b4", "mia", "a0703f", "teen_girl"),
    ("6e665f", "2e2b30", "cf9870", "tank", "3b2a20", "stocky_short"),
    ("6b5d52", "3d3a40", "a87452", "rosie", "231a17", "teen_girl"),
]
_XH = (1.36, 1.30, 1.42, 1.33, 1.32, 1.27, 1.46, 1.31, 1.38, 1.35, 1.34, 1.28)
NX = len(_X)
for _i, (_top, _pants, _skin, _hair, _hc, _b) in enumerate(_X):
    _bd = dict(L.BUILD[_b], height=_XH[_i])
    K.CAST[f"X{_i}"] = dict(ch=f"IS_X{_i}", label=f"X{_i}", top=_top, pants=_pants, skin=_skin, house="1b1820",
                            hair=_hair, hair_col=_hc, iris="4a3020", body=_bd)
    K.BY_CH[f"IS_X{_i}"] = f"X{_i}"
L.HOODS.update({f"IS_X{_i}" for _i in range(NX)})
K.HEIGHT.update({k: M(s["body"]["height"]) for k, s in K.CAST.items()})
K._CH.clear()

CAST = K.CAST
HEIGHT = K.HEIGHT
ORDER = list(K.ORDER)                                       # the 7 leads
LEADS = set(ORDER)
SPEAKS_AS = {"PARK": "MS. PARK"}                            # cast id → speaker id in lines.py
QA_NAME = {k: s["ch"] for k, s in CAST.items()}             # cast id → Ch name motion QA records
EXTRAS = [f"X{i}" for i in range(NX)]


def draw(c, who, x, floor, pose=None, t=0., scale=1., view="front", **kw):
    return K.draw(c, who, x, floor, pose, t, scale, view, **kw)


def height(who, scale=1.):
    return HEIGHT.get(who, M(1.40)) * scale


def extra(i):
    return f"X{i % NX}"
