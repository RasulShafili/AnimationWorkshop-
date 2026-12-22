"""Ranked Zero cast (rzK, 2026-12-22) = the owner-approved anime layer of island/is_cast.py + this film's people.

Nothing outside rankzero/ is edited: the new people, hair models and costumes are registered IN MEMORY on is_cast /
lo_cast when this module is imported, and act only while one of THIS film's characters is being drawn.

    import rz_cast as K
    r = K.draw(c, "BLAZE", x, floor, pose, t, scale=1., view="front"|"back", emo=..., cape=True, vel=(vx, vy))
    K.height(who, scale) ; K.CAST ; K.LEADS ; K.EXTRAS ; K.goat(c, x, floor, H, t, d, gait="gallop")

Extra pose keys (all optional; work with every move):
  _rot    whole-body rotation in radians, clockwise on screen, about the hips (flying, falling)
  _vel    (vx, vy) the figure's velocity in body heights per second -> the cape trails against it
  _cape   False hides the cape (dinner table, hugs with little room)
  glow    0..1 Omar's earlobes; soot 0..1 soot on the face; smoke 0..1 smoke from both hands
  puff    0..1 cheeks full of held breath; red_nose 0..1 (Pip has 1 by default)
  band    "l"/"r" red ankle band on that leg (beeps with t); cast "l"/"r" arm cast with SORRY on that arm
The returned rig is in the caller's coordinates also when the body is rotated; it has "hip" and "cape" added.
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_ISL = str(HERE.parent / "island")
if _ISL not in sys.path:
    sys.path.insert(0, _ISL)
import cairo                                               # noqa: E402
import is_cast as B                                        # noqa: E402

for _p in (_ISL, str(HERE)):                               # rankzero first, then island, then loser/ifn
    while _p in sys.path:
        sys.path.remove(_p)
sys.path.insert(0, _ISL)
sys.path.insert(0, str(HERE))
for _m in ("sets", "shots", "cast", "audio_cfg", "motionqa_cfg", "lines"):
    _mod = sys.modules.get(_m)                             # a loser/island copy imported by mistake must not stick
    if _mod is not None and str(HERE) not in str(getattr(_mod, "__file__", "")):
        del sys.modules[_m]

L, I = B.L, B.I
C, clamp, ease = I.C, I.clamp, I.ease
INK, WHITE = B.INK, B.WHITE
TAU = math.tau
PPM = L.PPM
D = math.radians


# ------------------------------------------------------------------ people
def _b(base, **kw):
    d = L.BUILD[base].copy()
    d.update(kw)
    return d


def _add(who, label, top, skin, hair, hair_col, body, iris="4a3020", male=False, hood=False, **kw):
    B.CAST[who] = dict(ch=f"RZ_{who}", label=label, top=top, skin=skin, house="1b1820", hair=hair, hair_col=hair_col,
                       iris=iris, body=body, **kw)
    B.BY_CH[f"RZ_{who}"] = who
    if male:
        B.MALE.add(who)
        B.CAST[who]["body"] = dict(body, shoulder_w=body["shoulder_w"] * 1.05)
    if hood:
        L.HOODS.add(f"RZ_{who}")


B.CAST["ROSIE"]["body"] = dict(B.CAST["ROSIE"]["body"], height=1.24)          # the island film's height (little sister)
B.CAST["ROSIE"]["cape"] = dict(col="d42a7c", len=.45, clasp="ffd34a")

_add("LBEN", "LITTLE BEN 7", "2879dc", "f2c9a4", "lben", "5b3524",
     _b("kid_small", height=1.00, head_scale=1.20, shoulder_w=.205, hip_w=.20, arm_thick=.064, leg_thick=.058,
        leg_len_ratio=.32), iris="3b7ad8", male=True, costume="tee_star", pants="6b5a4a")
_add("LROSIE", "LITTLE ROSIE 4", "f3a6c8", "f1c7a3", "lrosie", "5b3524",
     _b("kid_small", height=.82, head_scale=1.26, shoulder_w=.20, hip_w=.21, arm_thick=.066, leg_thick=.062,
        leg_len_ratio=.30), iris="3b7ad8", costume="pyjama", pants="f3a6c8", shoes="fff1c9",
     cape=dict(col="f7cf3d", len=.40, clasp=None, towel=True))
_add("BLAZE", "BLAZE 17", "d9302c", "eebd92", "blaze", "e87a24",
     _b("average", height=1.60, shoulder_w=.262, hip_w=.185, belly=0., arm_thick=.074, leg_thick=.062,
        leg_len_ratio=.395, posture=0., head_scale=.93), iris="b5541c", male=True, costume="blaze", pants="7c1b20",
     shoes="f0b83a", cape=dict(col="9c1420", len=.50, clasp="ffb52e"))
_add("DAD", "BLAZE'S DAD", "8b8d94", "e3b088", "dad", "b8602a",
     _b("adult_man", height=1.76, shoulder_w=.262, belly=.18, head_scale=.93), iris="7a4a22", male=True,
     costume="blazer", pants="45464f", shoes="3a2c26")
_add("JUNE", "JUNE", "f0b93a", "b9764c", "june", "6a2f1c",
     _b("teen_girl", height=1.34, shoulder_w=.182, hip_w=.20, arm_thick=.058, leg_thick=.05), iris="5a3218",
     costume="cardigan", pants="5b3a3a", skirt="8f3f3a", shoes="f4ede2")
_add("VALE", "DR. VALE", "f4f3ee", "9a6544", "vale", "c3c6d1",
     _b("adult_woman", height=1.84, shoulder_w=.215, hip_w=.20, arm_thick=.066, leg_thick=.056, leg_len_ratio=.42,
        belly=0., head_scale=.88), iris="4d6b4a", costume="labcoat", pants="3b2f45", shoes="2b2530")
_add("PIP", "PIP", "ef8b3a", "f4d3b6", "pip", "ecd58e",
     _b("kid_small", height=1.06, head_scale=1.16, shoulder_w=.19), iris="6d8a3a", male=True, costume="windbreaker",
     pants="5a5348", shoes="f0ede6", red_nose=1.)
_add("GOATG", "GOAT GIRL", "f2e6c9", "d69a6c", "goat", "efe3cb",
     _b("teen_girl", height=1.26, shoulder_w=.186, hip_w=.205), iris="8a6a24", costume="overalls", pants="8a5c34",
     shoes="6b4a30")
_add("MOM", "MOM", "8a68b4", "eec09a", "mom", "6a3e28", _b("adult_woman", height=1.66), iris="3b6a58",
     costume="apron", pants="4a4048", shoes="7a5a48")
_add("ICE", "ICE GIRL", "bda9e0", "f6dcc8", "ice", "dff0f2",
     _b("teen_girl", height=1.38, shoulder_w=.176, hip_w=.19, arm_thick=.055, leg_thick=.05, leg_len_ratio=.39),
     iris="8c7fc4", costume="snow", pants="6d6288", shoes="f4f2f8")
for _w, _c, _n in (("TWINA", "e2a72e", "I"), ("TWINB", "7d3f8c", "II")):
    _add(_w, "TWIN " + _n, "8a5638", "8a5638", "twin", "2a1c18",
         _b("muscular", height=1.50, shoulder_w=.36, belly=.12, hip_w=.25, arm_thick=.118, leg_thick=.092,
            leg_len_ratio=.35, head_scale=.95, neck=0.), iris="5a3218", male=True, costume="singlet", singlet=_c,
         mark=_n, pants="3b3538", shoes="e9e4da")
_add("TEACHER", "TEACHER", "f5f0e4", "c98e62", "teacher", "8d8680",
     _b("slim_tall", height=1.80, belly=.04, shoulder_w=.20, posture=.16, head_scale=.95), iris="4a3020", male=True, costume="vest",
     pants="6b5a44", shoes="4a3428")

_X = [  # hair, hair colour, top, pants, skin, male, height, base build, cape colour
    ("pony", "a34a2a", "c8c0ae", "4a4550", "f3cfae", 0, 1.32, "teen_girl", None),
    ("afro", "2a1c18", "b8d08a", "3d3a40", "8d5a3c", 1, 1.42, "average", "6d7a3a"),
    ("bowl", "30241e", "d9d2c4", "5a4a40", "e6b98e", 1, 1.28, "stocky_short", None),
    ("longx", "c99a4a", "a8584a", "3d3540", "f0c9a6", 0, 1.40, "teen_girl", "c98a3a"),
    ("tank", "1f1714", "8f8a80", "2f2b30", "a8714c", 1, 1.48, "slim_tall", None),
    ("knot", "4a2c20", "e0c49a", "4a4048", "c98a60", 0, 1.26, "teen_girl", None),
    ("sidep", "7a5230", "7c8264", "45403c", "f4d6b8", 1, 1.38, "average", None),
    ("afro", "7a4526", "9a6b86", "3a3540", "b57c56", 0, 1.30, "teen_girl", None),
    ("mohawk", "3f7a4c", "4a4448", "33303a", "e8b994", 1, 1.36, "average", None),
    ("braid", "231a17", "d0a03e", "5b4a44", "a06a46", 0, 1.35, "teen_girl", "7a4a8a"),
    ("bowl", "b5542c", "bfb5a6", "3c3440", "f6d8c0", 0, 1.22, "teen_girl", None),
    ("sidep", "1e1614", "a07a52", "2e2b30", "d9a57c", 1, 1.44, "stocky_short", None),
]
EXTRAS = [f"S{i}" for i in range(len(_X))]
for _i, (_h, _hc, _t, _pt, _sk, _ml, _hh, _bd, _cp) in enumerate(_X):
    _add(f"S{_i}", f"S{_i}", _t, _sk, _h, _hc, _b(_bd, height=_hh), male=bool(_ml), pants=_pt, costume="school",
         **({"cape": dict(col=_cp, len=.42, clasp="d8d2c4")} if _cp else {}))

LEADS = ["BEN", "OMAR", "ROSIE", "BLAZE", "JUNE", "VALE", "PIP", "GOATG", "MOM", "ICE", "TWINA", "TWINB", "DAD",
         "TEACHER", "LBEN", "LROSIE"]
ORDER = LEADS + EXTRAS
CAST, MALE = B.CAST, B.MALE
B.HEIGHT.update({k: L.M(s["body"]["height"]) for k, s in B.CAST.items()})
B._CH.clear()
HEIGHT = B.HEIGHT
SPEAKS_AS = {"VALE": "VALE"}
QA_NAME = {k: CAST[k]["ch"] for k in ORDER}
height, ch_for = B.height, B.ch_for


def extra(i):
    return EXTRAS[i % len(EXTRAS)]


# ------------------------------------------------------------------ hair models (same format as is_cast._hair_model)
def _dr(lam, phi, phi2, w=.24, curl=0., r=1.07, bulge=.03, **k):
    return dict(k="drape", lam=lam, phi=phi, phi2=phi2, w=w, curl=curl, r=r, bulge=bulge, **k)


def _hg(lam, phi, ln, w=.3, wave=.03, out=.08, r=1.05, **k):
    return dict(k="hang", lam=lam, phi=phi, len=ln, w=w, wave=wave, out=out, r=r, **k)


def _sp(lam, phi, ln, w=.24, up=.3, curl=.2, **k):
    return dict(k="spike", lam=lam, phi=phi, len=ln, w=w, up=up, curl=curl, **k)


def _hair(kind):
    lk, rnd = [], random.Random(sum(map(ord, kind)))
    U = rnd.uniform
    if kind in ("lben", "lrosie"):
        if kind == "lben":                                   # Ben's mop, softer and rounder
            cap = (1.07, [(0, 48), (30, 47), (60, 36), (90, 12), (120, -6), (180, -22)])
            for phi, n, ln in ((26, 10, .18), (56, 8, .20), (80, 4, .20)):
                for i in range(n):
                    lam = -180 + i * 360 / n + U(-8, 8)
                    if abs(lam) > 40 or phi > 70:
                        lk.append(_sp(lam, phi, ln * U(.8, 1.2), .32, U(.2, .5), U(-.4, .4)))
            lk += [_dr(a, 60, 43 + (i % 3) * 2, .26, .05 * (-1) ** i) for i, a in enumerate(range(-56, 60, 19))]
        else:                                                # Rosie's fringe, two tiny pigtails high up
            cap = (1.06, [(0, 53), (40, 48), (80, 22), (110, 0), (180, -20)])
            lk += [_dr(a, 62, 42 + (i % 2) * 2, .22, .05) for i, a in enumerate(range(-60, 63, 17))]
            for s in (-1, 1):
                lk += [_dr(s * 74, 38, 0, .24), _hg(s * 98, 34, .50, .28, .04, .24, tie="e2455f")]
        lk += [_dr(a, 6, -26, .3) for a in range(130, 240, 25)]
    elif kind == "blaze":                                    # flame: long locks swept up and back
        cap = (1.05, [(0, 60), (35, 54), (75, 26), (105, 4), (180, -14)])
        for phi, n, ln, up in ((30, 11, .26, .5), (52, 11, .40, 1.0), (72, 8, .52, 1.3)):
            for i in range(n):
                lam = -180 + (i + .5) * 360 / n
                if abs(lam) < 42 and phi < 55:
                    continue
                lk.append(_sp(lam + U(-6, 6), phi, ln * U(.85, 1.2), .34, up, U(-.5, .5)))
        lk += [_sp(a, 60, .36 + .06 * (i % 2), .30, 1.6, .35) for i, a in enumerate((-34, -12, 12, 34))]
        lk += [_dr(s * 76, 32, 6, .16, -s * .06) for s in (-1, 1)]
    elif kind == "dad":                                      # slicked side part + moustache in the same colour
        cap = (1.05, [(0, 58), (40, 52), (80, 26), (110, 4), (180, -16)])
        lk += [_dr(a, 74, 56, .26, .1, lam2=a + 42, bulge=.07) for a in (-58, -40, -22, -4, 14)]
        lk += [_dr(s * 78, 34, 4, .16) for s in (-1, 1)] + [_dr(a, 4, -20, .3) for a in range(130, 240, 25)]
        lk += [_dr(s * 3, -19, -27, .13, r=1.02, bulge=.02, lam2=s * 25) for s in (-1, 1)]
    elif kind == "june":                                     # a cloud of round curls
        cap = (1.08, [(0, 58), (40, 50), (80, 16), (110, -12), (180, -30)])
        for phi, n, rad in ((-10, 13, .20), (14, 14, .22), (38, 12, .23), (62, 8, .24), (84, 2, .24)):
            for i in range(n):
                lam = -180 + (i + .5 * (phi % 4 == 2)) * 360 / n
                if not (abs(lam) < 62 and phi < 50) and not (abs(lam) < 80 and phi < 0):
                    lk.append(dict(k="ball", lam=lam + U(-4, 4), phi=phi + U(-4, 4), r=1.12, rad=rad * U(.9, 1.1)))
        lk += [dict(k="ball", lam=a, phi=58 - abs(a) * .06, r=1.08, rad=.17) for a in (-44, -22, 0, 22, 44)]
    elif kind == "vale":                                     # sharp silver bob, longer on one side
        cap = (1.07, [(0, 56), (40, 50), (80, 20), (110, -4), (180, -24)])
        lk += [_dr(a, 66, 47, .26, 0., lam2=a + 10) for a in (-52, -36, -20, -4, 12, 28, 44)]
        for s in (-1, 1):
            ln = .92 if s > 0 else .70
            lk += [_hg(s * 80, 24, ln, .30, 0., .05), _hg(s * 100, 20, ln - .04, .34, 0., .08),
                   _hg(s * 122, 14, .72, .36, 0., .08), _hg(s * 146, 8, .62, .38, 0., .06)]
        lk.append(_hg(180, 6, .58, .42, 0., .06))
    elif kind == "pip":                                      # blown to one side by his own wind
        cap = (1.06, [(0, 54), (35, 50), (70, 28), (105, 2), (180, -18)])
        for phi, n, ln in ((24, 10, .26), (48, 10, .34), (72, 7, .40)):
            for i in range(n):
                lam = -180 + i * 360 / n + U(-6, 6)
                if abs(lam) > 38 or phi > 60:
                    lk.append(_sp(lam, phi, ln * U(.8, 1.15), .28, .5, 1.1))
        lk += [_dr(a, 62, 46, .22, .28) for a in (-52, -34, -16, 2, 20, 38)]
    elif kind == "goat":                                     # cream bob with two soft droopy side tufts
        cap = (1.07, [(0, 55), (40, 49), (80, 22), (110, 0), (180, -22)])
        lk += [_dr(a, 64, 45 + (i % 2) * 3, .24, .10) for i, a in enumerate((-50, -32, -14, 4, 22, 40))]
        for s in (-1, 1):
            lk += [_dr(s * 70, 38, 4, .2), _hg(s * 92, 26, .42, .34, .02, .34)]
        lk += [_dr(a, 4, -28, .32, bulge=.05) for a in range(120, 250, 22)]
    elif kind == "mom":                                      # shoulder-length waves, side part
        cap = (1.07, [(0, 58), (30, 54), (70, 26), (105, -4), (180, -26)])
        lk += [_dr(a, 72, 50, .28, .0, lam2=a + (26 if a > -20 else -20), bulge=.06) for a in (-44, -28, -8, 10, 26)]
        for s in (-1, 1):
            lk += [_hg(s * 82, 22, .92, .32, .06, .12, curly=True), _hg(s * 106, 16, .98, .38, .06, .14)]
        lk += [_hg(a, 6, .85, .42, .04, .08) for a in (135, 160, 180, 200, 225)]
    elif kind == "ice":                                      # very long straight pale hair
        cap = (1.06, [(0, 55), (40, 50), (80, 20), (110, -6), (180, -28)])
        lk += [_dr(a, 64, 43, .2, 0.) for a in range(-60, 64, 15)]
        for s in (-1, 1):
            lk += [_hg(s * 82, 22, 1.55, .22, .02, .05), _hg(s * 104, 16, 1.75, .34, .02, .08)]
        lk += [_hg(a, 6, 1.7, .44, .02, .06) for a in (130, 155, 180, 205, 230)]
    elif kind in ("twin", "mohawk"):
        cap = (1.022, [(0, 62), (40, 56), (80, 28), (110, 10), (180, -6)])
        ln, w = (.20, .36) if kind == "twin" else (.42, .34)
        for lam, phi in ((0, 62), (0, 72), (0, 82), (180, 84), (180, 70), (180, 56), (180, 42), (180, 28), (180, 14)):
            lk.append(_sp(lam, phi, ln * (1 if phi > 30 else .7), w, .9 if lam == 0 else .4, .12))
    elif kind == "teacher":                                  # bald crown, wild grey side tufts
        cap = (1.0, [(0, 90), (180, 90)])                     # no cap at all: skin on top, a fluffy grey horseshoe
        for phi, rad in ((-4, .21), (14, .24), (32, .23)):
            for a in range(88, 273, 17):
                lk.append(dict(k="ball", lam=a + U(-4, 4), phi=phi + U(-4, 4), r=1.02, rad=rad * U(.85, 1.1)))
    elif kind == "pony":
        cap = (1.05, [(0, 58), (40, 52), (80, 24), (110, 2), (180, -16)])
        lk += [_dr(a, 66, 50, .22, .1) for a in (-40, -22, -4, 14, 32)] + [_dr(s * 74, 34, 6, .12) for s in (-1, 1)]
        lk += [_hg(172, 52, 1.05, .46, .10, .30, tie="f2e6c9"), _hg(188, 52, .95, .40, .08, .34)]
    elif kind == "afro":
        cap = (1.10, [(0, 58), (40, 50), (80, 20), (110, -4), (180, -22)])
        for phi, n in ((4, 14), (28, 13), (52, 9), (76, 4)):
            for i in range(n):
                lam = -180 + (i + .5 * (phi % 8 == 4)) * 360 / n
                if not (abs(lam) < 66 and phi < 50):
                    lk.append(dict(k="ball", lam=lam, phi=phi, r=1.20, rad=.29))
        lk += [dict(k="ball", lam=a, phi=60, r=1.12, rad=.20) for a in (-40, -14, 14, 40)]
    elif kind == "bowl":
        cap = (1.09, [(0, 50), (45, 46), (80, 16), (105, 2), (180, -12)])
        lk += [_dr(a, 66, 43, .22, 0., r=1.1) for a in range(-66, 70, 14)] + \
              [_dr(a, 20, -14, .3, 0., r=1.08) for a in range(84, 280, 20)]
    elif kind == "longx":
        cap = (1.07, [(0, 58), (30, 54), (75, 24), (110, -4), (180, -26)])
        lk += [_dr(a, 74, 50, .26, 0., lam2=a * 1.9, bulge=.05) for a in (-34, -20, 20, 34)]
        for s in (-1, 1):
            lk += [_hg(s * 86, 20, 1.15, .30, .08, .14), _hg(s * 110, 14, 1.2, .38, .08, .14)]
        lk += [_hg(a, 6, 1.1, .42, .05, .08) for a in (140, 165, 190, 215)]
    elif kind == "knot":
        cap = (1.05, [(0, 56), (40, 51), (80, 24), (110, 2), (180, -16)])
        lk += [_dr(a, 66, 50, .2, -.08) for a in (-44, -26, -8, 10, 28, 46)]
        lk += [dict(k="ball", lam=0, phi=90, r=1.22, rad=.34)] + [_dr(s * 78, 30, 2, .12) for s in (-1, 1)]
    elif kind == "sidep":
        cap = (1.07, [(0, 57), (40, 50), (80, 20), (110, 0), (180, -18)])
        lk += [_dr(a, 74, 47, .3, 0., lam2=a + 34, bulge=.08) for a in (-62, -44, -26, -8, 12)]
        lk += [_dr(a, 6, -22, .3) for a in range(110, 260, 24)]
    elif kind == "braid":
        cap = (1.05, [(0, 57), (40, 51), (80, 22), (110, 0), (180, -20)])
        lk += [_dr(a, 68, 49, .24, 0., lam2=a - 18) for a in (-30, -12, 6, 24, 42)]
        for s in (-1, 1):                                    # two long braids resting on the chest (hang DOWN, not out)
            lk += [_hg(s * 84, 6, 1.35, .24, .035, .02, curly=True, tie="d0a03e")]
        lk += [_dr(a, 6, -24, .3) for a in range(120, 250, 24)]
    else:
        raise KeyError(kind)
    return dict(cap=cap, locks=lk)


for _k in ("lben", "lrosie", "blaze", "dad", "june", "vale", "pip", "goat", "mom", "ice", "twin", "mohawk", "teacher",
           "pony", "afro", "bowl", "longx", "knot", "sidep", "braid"):
    _hm = _hair(_k)
    _hl = _hm["cap"][1]
    _hm["locks"] = [q for q in _hm["locks"] if q["k"] != "spike"
                    or q["phi"] >= B._interp(_hl, abs(((q["lam"] + 180) % 360) - 180)) - 2]
    B._MODELS[_k] = _hm


# ------------------------------------------------------------------ small painters
def _rgb(c, col, a=1.):
    c.set_source_rgba(*(C(col) if isinstance(col, str) else col), a)


def _line(c, pts, col, w, a=1.):
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    _rgb(c, col, a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke()


def _poly(c, pts, fill, line=None, lw=.004):
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path()
    _rgb(c, fill)
    if line is None:
        c.fill()
    else:
        c.fill_preserve(); _rgb(c, line); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()


def flame_shape(c, x, y, s, t=0., cols=("e8442a", "ff9a2e", "ffe27a"), a=1.):
    """a small cartoon flame standing on (x, y), height s."""
    for k, col in zip((1., .68, .38), cols):
        h, w = s * k, s * .36 * k
        sw = math.sin(t * 11 + k * 5) * .10 * s * k
        c.new_path(); c.move_to(x, y)
        c.curve_to(x - w * 1.5, y - h * .12, x - w * .9, y - h * .55, x - w * .25 + sw * .5, y - h * .66)
        c.curve_to(x - w * .1, y - h * .82, x + sw * .6, y - h * .9, x + sw, y - h)
        c.curve_to(x + w * .35 + sw * .4, y - h * .70, x + w * 1.5, y - h * .35, x + w * .9, y - h * .10)
        c.curve_to(x + w * .5, y, x, y, x, y)
        c.close_path(); _rgb(c, col, a); c.fill()


# ------------------------------------------------------------------ costumes (hooked on lo_cast._garment)
def _shirt_clip(c, b, f, w, v, top, bot):
    left, right = [b["belly"] * (.081 + .066 * s * f) for s in (-1, 1)]
    c.new_path(); c.move_to(-w, top + .06)
    c.curve_to(-w, top - .024, w, top - .024, w, top + .06)
    c.curve_to(w + right, top + .155, v + right, bot, v - .012, bot)
    c.line_to(-v + .012, bot)
    c.curve_to(-v - left, bot, -w - left, top + .155, -w, top + .06)
    c.close_path()
    return f * (w * .57 + right * .32 + left * .32)


def _hem(c, col, v, w0, y0, y1, f, sway, split=None):
    """skirt / coat tail below the shirt hem: trapezoid from the hips, leaning a little with the leading knee."""
    k = 1.22
    pts = [(-v * 1.02, y0 - .03), (v * 1.02, y0 - .03), (v * k + sway + .012, y1), (-v * k + sway - .012, y1)]
    _poly(c, pts, col)
    _line(c, [(pts[0][0], y0 - .005), pts[3], pts[2], (pts[1][0], y0 - .005)], I.dark(C(col), .5), .005)
    for u in (-.5, 0., .5):
        _line(c, [(u * v, y0 + .01), (u * v * k + sway, y1 - .008)], I.dark(C(col), .22), .004, .8)
    if split is not None:
        mid = f * v * .6
        _poly(c, [(mid - .012, y0 - .02), (mid + .012, y0 - .02), (mid + sway + .05, y1 + .003), (mid + sway - .05, y1 + .003)],
              split)


def _costume(c, ch, who, p, b, f, w, v, top, bot):
    s = CAST[who]
    kind = s.get("costume")
    sit = p.get("sit") or p.get("seat_contact", 0) >= .5
    an = p.get("ankles") or {}
    sway = clamp(sum(q[0] for q in an.values()) / len(an) * .35 if an else 0., -.03, .03)
    dk = I.dark(ch.top, .5)
    if not sit and not p.get("_no_hem"):
        if s.get("skirt"):
            _hem(c, s["skirt"], v, w, bot, bot + .10, f, sway)
        if kind == "labcoat":
            _hem(c, "f4f3ee", v, w, bot, bot + .20, f, sway, split="3b2f45")
        if kind == "apron":
            _hem(c, "f3e8d2", v * .9, w, bot, bot + .09, f, sway)
    c.save()
    mid = _shirt_clip(c, b, f, w, v, top, bot)
    c.clip()
    h = bot - top
    P = lambda u, q: (mid * (.55 + .45 * q) + u * w * (1 - .25 * abs(f)), top + q * h)
    if kind == "blaze":
        _poly(c, [P(-1.6, .0), P(-.62, .0), P(-.42, 1.05), P(-1.6, 1.05)], "a81c22")
        _poly(c, [P(1.6, .0), P(.62, .0), P(.42, 1.05), P(1.6, 1.05)], "a81c22")
        _line(c, [P(-.62, 0), P(-.42, 1.05)], "ffb52e", .008); _line(c, [P(.62, 0), P(.42, 1.05)], "ffb52e", .008)
        ex, ey = P(0, .36)
        I.ell(c, ex, ey, .058 * (1 - .3 * abs(f)), .058); _rgb(c, "ffe9b0"); c.fill_preserve(); _rgb(c, "8a1a1a")
        c.set_line_width(.005); c.stroke()
        c.save(); c.translate(ex, ey); c.scale(1 - .3 * abs(f), 1); flame_shape(c, 0, .042, .092); c.restore()
        c.rectangle(-1, bot - .062, 2, .034); _rgb(c, "f0b83a"); c.fill()
        I.ell(c, mid, bot - .045, .024, .021); _rgb(c, "fff0c0"); c.fill_preserve(); _rgb(c, "8a5a10"); c.set_line_width(.004); c.stroke()
    elif kind == "blazer":
        _poly(c, [P(-.34, 0), P(.34, 0), P(.02, .62), P(-.02, .62)], "f7f3ea")
        _poly(c, [P(-.07, .03), P(.07, .03), P(.10, .48), P(0, .58), P(-.10, .48)], "a3262c")
        for sd in (-1, 1):
            _poly(c, [P(sd * .30, 0), P(sd * .56, 0), P(sd * .48, .30), P(0, .64)], I.dark(ch.top, .16), dk, .003)
        _line(c, [P(0, .64), P(0, 1)], dk, .005)
        for q in (.72, .86):
            I.ell(c, *P(.10, q), .008, .008); _rgb(c, dk); c.fill()
        I.ell(c, *P(-.62, .34), .026, .026); _rgb(c, "ffcf3f"); c.fill_preserve(); _rgb(c, "8a6a10"); c.set_line_width(.003); c.stroke()
        c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(.030)
        e = c.text_extents("#1"); q = P(-.62, .34); c.move_to(q[0] - e.x_advance / 2, q[1] + .011); _rgb(c, "7a1a1a"); c.show_text("#1")
    elif kind == "cardigan":
        _poly(c, [P(-.30, 0), P(.30, 0), P(.20, 1.1), P(-.20, 1.1)], "fff6e6")
        for sd in (-1, 1):
            _line(c, [P(sd * .30, 0), P(sd * .20, 1.1)], I.dark(ch.top, .28), .010)
        x, y = P(.58, .30)                                    # strawberry pin
        c.new_path(); c.move_to(x, y + .030); c.curve_to(x - .036, y - .002, x - .02, y - .02, x, y - .012)
        c.curve_to(x + .02, y - .02, x + .036, y - .002, x, y + .030); _rgb(c, "e23a4a"); c.fill()
        _line(c, [(x - .012, y - .016), (x, y - .010), (x + .012, y - .016)], "4c9a48", .007)
    elif kind == "labcoat":
        _poly(c, [P(-.34, 0), P(.34, 0), P(.10, 1.1), P(-.10, 1.1)], "6b3f6e")
        for sd in (-1, 1):
            _poly(c, [P(sd * .30, 0), P(sd * .60, .02), P(sd * .52, .34), P(sd * .14, .58)], "ffffff", "a9a7b0", .004)
            _line(c, [P(sd * .14, .58), P(sd * .10, 1.1)], "a9a7b0", .005)
        q = P(-.62, .42); c.rectangle(q[0] - .026, q[1], .052, .05); _rgb(c, "ffffff"); c.fill_preserve(); _rgb(c, "a9a7b0"); c.set_line_width(.003); c.stroke()
        for j, col in enumerate(("d9302c", "3a3a44")):
            _line(c, [(q[0] - .010 + j * .016, q[1] + .01), (q[0] - .010 + j * .016, q[1] - .016)], col, .006)
        q = P(.60, .42); c.rectangle(q[0] - .024, q[1], .048, .034); _rgb(c, "f0b83a"); c.fill_preserve(); _rgb(c, "8a6a10"); c.stroke()
    elif kind == "windbreaker":
        c.rectangle(-1, top + h * .46, 2, h * .20); _rgb(c, "fff3df"); c.fill()
        _line(c, [P(0, 0), P(0, 1.1)], "7a3a10", .007)
        c.rectangle(-1, bot - .03, 2, .04); _rgb(c, I.dark(ch.top, .2)); c.fill()
        q = P(-.55, .32)
        for j in range(3):                                    # a little wind swirl
            _line(c, [(q[0] - .028 + j * .006, q[1] - .014 + j * .014), (q[0] + .022 - j * .006, q[1] - .014 + j * .014)], "fff3df", .006)
    elif kind == "overalls":
        col = C(s["pants"])
        c.rectangle(-1, top + h * .60, 2, 1); _rgb(c, col); c.fill()
        _poly(c, [P(-.46, .34), P(.46, .34), P(.56, .66), P(-.56, .66)], col, I.dark(col, .4), .004)
        for sd in (-1, 1):
            _line(c, [P(sd * .40, .38), P(sd * .56, -.02)], col, .026)
            I.ell(c, *P(sd * .38, .40), .011, .011); _rgb(c, "ffd34a"); c.fill()
        q = P(0, .46); I.rrect(c, q[0] - .036, q[1], .072, .046, .008); _rgb(c, I.dark(col, .14)); c.fill()
        x, y = P(0, .13)                                      # the bell (the goat wears the same one)
        _line(c, [P(-.5, .0), (x, y - .012), P(.5, .0)], "a83a32", .010)
        I.ell(c, x, y + .008, .022, .024); _rgb(c, "ffcf3f"); c.fill_preserve(); _rgb(c, "7a5a10"); c.set_line_width(.004); c.stroke()
        _line(c, [(x - .012, y + .014), (x + .012, y + .014)], "7a5a10", .004)
    elif kind == "apron":
        _poly(c, [P(-.46, .22), P(.46, .22), P(.80, .62), P(.95, 1.1), P(-.95, 1.1), P(-.80, .62)], "f3e8d2", "b9a47e", .004)
        for sd in (-1, 1):
            _line(c, [P(sd * .42, .24), P(sd * .26, -.02)], "f3e8d2", .018)
        q = P(0, .66); I.rrect(c, q[0] - .05, q[1], .10, .05, .01); _rgb(c, "e6d5b4"); c.fill()
    elif kind == "snow":
        c.rectangle(-1, top - .05, 2, .075); _rgb(c, "f2ecfb"); c.fill()
        c.rectangle(-1, bot - .035, 2, .05); _rgb(c, "f2ecfb"); c.fill()
        x, y = P(0, .50)
        for j in range(3):
            a = j * math.pi / 3 + math.pi / 2
            dx, dy = math.cos(a) * .044, math.sin(a) * .044
            _line(c, [(x - dx, y - dy), (x + dx, y + dy)], "ffffff", .008)
    elif kind == "singlet":
        col = C(s["singlet"])
        c.set_source_rgb(*ch.top); c.paint()
        for sd in (-1, 1):
            _line(c, [P(sd * .42, -.1), P(sd * .52, .34)], col, .058)
        c.rectangle(-1, top + h * .30, 2, 2); _rgb(c, col); c.fill()
        c.rectangle(-1, bot - .045, 2, .03); _rgb(c, I.dark(col, .35)); c.fill()
        c.select_font_face("DejaVu Serif", 0, 1); c.set_font_size(.13)
        e = c.text_extents(s["mark"]); q = P(0, .72); c.move_to(q[0] - e.x_advance / 2, q[1]); _rgb(c, "fff6df"); c.show_text(s["mark"])
    elif kind == "vest":
        _poly(c, [P(-1.6, .0), P(-.40, .0), P(0, .42), P(.40, .0), P(1.6, 0), P(1.6, 1.1), P(-1.6, 1.1)], "8a5a3c", "4a2e1e", .004)
        _line(c, [P(0, .42), P(0, 1.1)], "4a2e1e", .005)
        for q in (.54, .70, .86):
            I.ell(c, *P(.07, q), .008, .008); _rgb(c, "f0d08a"); c.fill()
        x, y = P(0, .10)
        for sd in (-1, 1):
            _poly(c, [(x, y), (x + sd * .040, y - .020), (x + sd * .040, y + .020)], "d8a030", "7a5010", .003)
    elif kind == "pyjama":
        for j in range(12):
            r = random.Random(j)
            I.ell(c, r.uniform(-.14, .14), top + r.uniform(.04, .3), .009, .009); _rgb(c, "ffffff", .9); c.fill()
        _line(c, [P(0, 0), P(0, 1.1)], "d77fa5", .005)
    elif kind == "tee_star":
        x, y = P(0, .46)
        B._star(c, x, y, .07, C("ffe27a")); I.ell(c, x, y, .026, .026); _rgb(c, "ffe27a"); c.fill()
    elif kind == "school":                                    # Academy PE top: one chest band + a small H badge
        c.rectangle(-1, top + h * .40, 2, h * .13); _rgb(c, I.mix(ch.top, WHITE, .55)); c.fill()
        _line(c, [(-.4, bot - .02), (.4, bot - .02)], I.dark(ch.top, .25), .008)
        x, y = P(-.52, .24)
        I.rrect(c, x - .018, y - .02, .036, .04, .006); _rgb(c, "f0c84a"); c.fill()
    if s.get("cape") and not p.get("_cape") is False:         # cape yoke over the shoulders + clasp
        col = C(s["cape"]["col"])
        c.new_path(); c.move_to(-1, top - .1); c.line_to(1, top - .1); c.line_to(1, top + .052)
        c.line_to(w * .92, top + .060); c.curve_to(w * .5, top + .058, mid + .03, top + .05, mid + .012, top + .080)
        c.line_to(mid - .012, top + .080); c.curve_to(mid - .03, top + .05, -w * .5, top + .058, -w * .92, top + .060)
        c.line_to(-1, top + .052); c.close_path()
        _rgb(c, col); c.fill_preserve(); _rgb(c, I.dark(col, .5)); c.set_line_width(.005); c.stroke()
        if s["cape"].get("clasp"):
            I.ell(c, mid, top + .074, .017, .017); _rgb(c, s["cape"]["clasp"]); c.fill_preserve(); _rgb(c, "6a4a10")
            c.set_line_width(.004); c.stroke()
        else:                                                 # towel: a knot
            for sd in (-1, 1):
                _poly(c, [(mid, top + .066), (mid + sd * .03, top + .055), (mid + sd * .035, top + .10)], col, I.dark(col, .4), .003)
    c.restore()


_prev_elements = B._elements


def _elements(kind, th):
    els = _prev_elements(kind, th)
    return [e for e in els if e[3] != "cap"] if kind == "teacher" else els      # bald: no hair cap


B._elements = _elements
_prev_garment, _prev_back, _prev_marks = L._garment, L.back_view, B._marks


def _mine(name):
    who = B.BY_CH.get(name)
    return who if B._CUR and who and B._CUR.get("who") == who and B._CUR["p"].get("_rz") else None


def _garment(c, ch, p, b, f, w, v, top, bot):
    _prev_garment(c, ch, p, b, f, w, v, top, bot)
    who = _mine(ch.name)
    if who and not B._CUR.get("back"):
        _costume(c, ch, who, p, b, f, w, v, top, bot)
    elif who:
        s, kind = CAST[who], CAST[who].get("costume")
        hem = s.get("skirt") or {"labcoat": "f4f3ee"}.get(kind)
        c.save()
        _shirt_clip(c, b, f, w, v, top, bot)
        c.clip()
        hx_ = {"vest": "8a5a3c", "singlet": s.get("singlet")}.get(kind)
        col = C(hx_) if hx_ else ch.top
        g = cairo.LinearGradient(-w, 0, w, 0)                 # plain back: no pocket, strings or buttons
        for q, cc in ((0, I.dark(col, .23)), (.32, I.mix(col, WHITE, .13)), (.69, col), (1, I.dark(col, .24))):
            g.add_color_stop_rgb(q, *cc)
        c.set_source(g); c.paint()
        if kind == "singlet":
            for sd in (-1, 1):
                _poly(c, [(sd * w * 1.2, top - .1), (sd * w * .72, top - .1), (sd * w * .8, top + .10), (sd * w * 1.2, top + .14)], ch.top)
        elif kind == "overalls":
            c.rectangle(-1, top + (bot - top) * .52, 2, 1); _rgb(c, s["pants"]); c.fill()
            for sd in (-1, 1):
                _line(c, [(sd * w * .15, top + (bot - top) * .55), (sd * w * .55, top - .02)], s["pants"], .026)
        elif kind == "apron":
            _line(c, [(-.4, top + .16), (.4, top + .16)], "f3e8d2", .016)
            for sd in (-1, 1):
                I.ell(c, sd * .022, top + .165, .022, .012); _rgb(c, "f3e8d2"); c.fill_preserve(); _rgb(c, "b9a47e"); c.set_line_width(.003); c.stroke()
        elif kind == "labcoat":
            _line(c, [(0, top + .2), (0, bot + .1)], "a9a7b0", .005)
        c.restore()
        if hem and not (p.get("sit") or p.get("_no_hem")):
            _hem(c, hem, v, w, bot, bot + (.20 if kind == "labcoat" else .10), 0., 0.)


def _back(c, ch, p):
    """back of the head + a clean back of the garment. Hoodies keep the island hood."""
    who = _mine(ch.name)
    if not who:
        return _prev_back(c, ch, p)
    B._skin_ball(c, ch.head, who in MALE)
    B._draw_hair(c, who, B._CUR["p"], "front", True, back=True)
    if who == "OMAR":
        _lobes(c, B._CUR["p"], math.pi, B._CUR["t"])
    if who in ("BEN", "OMAR", "ROSIE"):                       # the hood, lying on the back
        cx = L._torso_units(p)[0]
        I.ell(c, cx, 1.10, .78, .30); I.fill_line(c, I.dark(ch.top, .10), .03, I.dark(ch.top, .40))
        I.ell(c, cx, 1.04, .52, .14); _rgb(c, I.dark(ch.top, .35), .6); c.fill()


def _lobes(c, p, th, t):
    """Omar's ears with glowing lobes (glow 0..1). They sit at +-90 deg on the head ball, level with the nose."""
    g = clamp(p.get("glow", 1.))
    skin = C(CAST["OMAR"]["skin"])
    for s in (-1, 1):
        a = s * math.pi / 2 + th
        z = math.cos(a)
        if z < -.42:
            continue
        x = math.sin(a) * 1.02
        sq = .55 + .45 * abs(z)
        I.ell(c, x, .06, .13 * sq + .02, .20); _rgb(c, skin); c.fill_preserve()
        _rgb(c, I.mix(I.dark(skin, .55), INK, .4)); c.set_line_width(.045); c.stroke()
        ly = .27
        pul = .9 + .1 * math.sin(t * 5)
        I.ell(c, x, ly, .095, .105); _rgb(c, I.mix(I.dark(skin, .12), C("ffe95a"), g)); c.fill_preserve()
        _rgb(c, I.mix(I.mix(I.dark(skin, .55), INK, .4), C("c08a10"), g)); c.set_line_width(.04); c.stroke()
        if g > .02:
            rg = cairo.RadialGradient(x, ly, .04, x, ly, .52 * pul)
            rg.add_color_stop_rgba(0, 1, .95, .45, .75 * g); rg.add_color_stop_rgba(.35, 1, .88, .30, .32 * g)
            rg.add_color_stop_rgba(1, 1, .85, .2, 0)
            c.new_path(); c.arc(x, ly, .52 * pul, 0, TAU); c.set_source(rg); c.fill()
            I.ell(c, x - .02, ly - .02, .04, .045); c.set_source_rgba(1, 1, .92, g); c.fill()


def _marks(c, p, back):
    _prev_marks(c, p, back)
    who = B._CUR.get("who") if B._CUR and B._CUR["p"].get("_rz") else None
    if not who or back:
        return
    t = B._CUR["t"]
    th = B._theta(p)
    s = CAST[who]
    if who == "OMAR":
        _lobes(c, p, th, t)
    rn = p.get("red_nose", s.get("red_nose", 0.))
    if rn > 0 and abs(th) < 1.2:
        nx = math.sin(th / .93 * 1.11) * .85 * .95
        I.ell(c, nx, .24, .115, .095); _rgb(c, "e8503f", .85 * rn); c.fill()
        I.ell(c, nx - .035, .21, .03, .022); c.set_source_rgba(1, 1, 1, .7 * rn); c.fill()
    if who == "GOATG":                                        # headband with two small felt horns
        c.new_path()
        for i in range(25):
            q = B._sph(D(-84 + i * 7), D(70 - abs(i - 12) * 3.4), 1.12, th)
            (c.move_to if i == 0 else c.line_to)(q[0], q[1])
        _rgb(c, "a83a32"); c.set_line_width(.085); c.stroke()
        for sd in (-1, 1):
            x0, y0, z0 = B._sph(D(sd * 30), D(64), 1.10, th)
            if z0 > -.5:
                c.save(); c.translate(x0, y0); c.scale(sd if abs(th) < .9 else math.copysign(1, x0 or 1), 1)
                c.new_path(); c.move_to(-.11, .06); c.curve_to(-.08, -.22, .06, -.36, .26, -.36)
                c.curve_to(.16, -.24, .13, -.10, .13, .05); c.close_path()
                _rgb(c, "cbb08a"); c.fill_preserve(); _rgb(c, "5a4630"); c.set_line_width(.04); c.stroke()
                for q in (.0, -.11, -.21):
                    _line(c, [(-.07 - q * .4, q), (.10 - q * .25, q - .02)], "8f7550", .022)
                c.restore()
    if who == "JUNE":                                         # strawberry hair clip
        x, y, z = B._sph(D(58), D(46), 1.26, th)
        if z > 0:
            c.new_path(); c.move_to(x, y + .20); c.curve_to(x - .24, y + .02, x - .14, y - .14, x, y - .08)
            c.curve_to(x + .14, y - .14, x + .24, y + .02, x, y + .20); _rgb(c, "e23a4a"); c.fill_preserve()
            _rgb(c, "7a1420"); c.set_line_width(.03); c.stroke()
            for dx, dy in ((-.06, .0), (.06, .0), (0, .08)):
                I.ell(c, x + dx, y + dy, .014, .02); _rgb(c, "ffe9a0"); c.fill()
            _line(c, [(x - .09, y - .12), (x, y - .07), (x + .09, y - .12)], "4c9a48", .05)
    if p.get("puff", 0) > .02 and abs(th) < 1.3:              # cheeks full of air + a tiny pressed mouth
        k = p["puff"]
        skin = C(s["skin"])
        for sd in (-1, 1):
            q = B._sph(D(sd * 40), D(-27), .98, th)
            if q[2] > .1:
                g = cairo.RadialGradient(q[0], q[1], .02, q[0], q[1], .24)
                g.add_color_stop_rgba(0, .96, .42, .42, .60 * k); g.add_color_stop_rgba(.6, .96, .5, .48, .30 * k)
                g.add_color_stop_rgba(1, .96, .5, .5, 0)
                c.new_path(); c.arc(q[0], q[1], .24, 0, TAU); c.set_source(g); c.fill()
                I.ell(c, q[0] - .05, q[1] - .05, .055, .035); c.set_source_rgba(1, 1, 1, .55 * k); c.fill()   # shiny, tight skin
    if p.get("soot", 0) > .02:
        k = p["soot"]
        c.save(); c.new_path(); c.arc(0, 0, .97, 0, TAU); c.clip()
        for lam, phi, rx, ry in ((-46, -24, .20, .11), (40, -30, .24, .12), (4, -56, .30, .10), (-30, 40, .16, .06), (26, 38, .12, .05),
                                 (8, -14, .09, .05)):
            q = B._sph(D(lam), D(phi), 1., th)
            if q[2] > 0:
                for j in range(3):
                    I.ell(c, q[0] + (j - 1) * rx * .45, q[1] + ((j % 2) - .5) * ry * .5, rx * (.75 - .1 * j), ry * (.9 - .1 * j))
                    c.set_source_rgba(.16, .13, .14, .42 * k); c.fill()
        c.restore()
        for j in range(3):                                    # smoke curls off the hair
            u = (t * .55 + j / 3) % 1
            x, y = (j - 1) * .45 + .10 * math.sin(u * 6 + j), -1.25 - u * .75
            I.ell(c, x, y, .10 + .14 * u, .08 + .11 * u); c.set_source_rgba(.45, .43, .45, .45 * k * (1 - u)); c.fill()


L._garment, L.back_view, B._marks = _garment, _back, _marks


# ------------------------------------------------------------------ capes
def _unit(x, y):
    n = math.hypot(x, y) or 1e-9
    return x / n, y / n


def cape_mesh(r, who, p, t, floor=None, vel=(0., 0.)):
    """Cloth points for this frame: rows[s][u] in world px. A pure function of the pose, the velocity and t, so any
    frame can be rendered alone. The cloth starts along the torso, bends toward gravity + airflow, ripples toward the
    hem, wraps round the back (U-shaped cross-section) and is pushed out wherever it would cross torso or legs."""
    s = CAST[who]["cape"]
    b = CAST[who]["body"]
    H, yaw = r["h"], p.get("motion_yaw", 0.)
    f, co = math.sin(yaw), math.cos(yaw)
    col, hip = r["collar"], r["hip"]
    ank = [sum(q[i] for q in r["ankles"].values()) / 2 for i in (0, 1)]
    sg = 1. if f >= 0 else -1.
    d0 = _unit(hip[0] - col[0], hip[1] - col[1])
    d1 = _unit(ank[0] - hip[0], ank[1] - hip[1])
    lt, ll = math.dist(hip, col), math.dist(ank, hip)
    sp = math.hypot(*vel)
    wk = sp / (sp + 1.6)                                      # 0 still .. ~.75 fast flight
    drag = sp / (sp + 1.2)
    # the small push to the back keeps the swing hanging <-> streaming up smooth (it never flips in one frame)
    tx, ty = _unit(-vel[0] * drag - sg * .6 * wk * (sp > .3), 1. - vel[1] * drag)
    a0, a1 = math.atan2(d0[1], d0[0]), math.atan2(ty, tx)
    da = (a1 - a0 + math.pi) % TAU - math.pi
    if abs(f) > .3 and abs(da) > 2.2:                         # a big swing always goes round the BACK, never the front
        want = 1 if sg > 0 else -1                            # facing right: back = left, i.e. clockwise from down
        if da * want < 0:
            da += TAU * want
    n, m = 12, 9
    seg = s["len"] * H / n
    wS = b["shoulder_w"] * .47
    phs = sum(map(ord, who))
    x, y = col[0] + d0[0] * .012 * H, col[1] + d0[1] * .012 * H
    rows = []
    for i in range(n + 1):
        u = i / n
        a = a0 + da * ease(min(1., u / .42)) + (.035 + .34 * wk) * u * math.sin(TAU * (.45 + 1.5 * wk) * t - 5.2 * u + phs)
        if i:
            x += math.cos(a) * seg; y += math.sin(a) * seg
        nx, ny = math.sin(a), -math.cos(a)                    # "screen right" of the hanging cloth
        row = []
        for j in range(m):
            ph = (2 * j / (m - 1) - 1) * 1.38
            fold = .012 * u * math.sin(ph * 5 + t * 1.7 + phs) * (1 + 2 * wk)
            lat = math.sin(ph) * wS * (1.02 + .62 * u) + fold
            bk = .018 + math.cos(ph) * (.030 + .075 * u + .07 * wk * u) + fold * .6
            off = (lat * co - sg * abs(f) * bk) * H
            q = [x + nx * off, y + ny * off + (.012 * H * u * math.cos(ph * 4 + 1.) if i == n else 0.)]
            if abs(f) > .3:                                   # keep it on the back side of torso and legs
                for (ox, oy), dd, ln, mg in ((col, d0, lt, .060 + .05 * b["belly"]), (hip, d1, ll, .030)):
                    if dd is d1 and d0[0] * d1[0] + d0[1] * d1[1] < .55:
                        continue                              # legs stretched forward (sitting, curled): torso only
                    rx, ry = q[0] - ox, q[1] - oy
                    al = rx * dd[0] + ry * dd[1]
                    if -.02 * H < al < ln + .02 * H:
                        bx, by = -sg * dd[1], sg * dd[0]
                        side = rx * bx + ry * by
                        need = (mg * abs(f) + .012 * (j / (m - 1))) * H - abs(lat * co) * H * .9
                        if side < need:
                            q[0] += bx * (need - side); q[1] += by * (need - side)
            if floor is not None:
                q[1] = min(q[1], floor - .012 * H)
            row.append(tuple(q))
        rows.append(row)
    return rows


def draw_cape(c, rows, who, p, H, back=False):
    s = CAST[who]["cape"]
    f = abs(math.sin(p.get("motion_yaw", 0.)))
    col = C(s["col"])
    base = col if back else I.mix(I.dark(col, .30), col, clamp((f - .45) * 2.5))     # the lining is darker
    ink = I.mix(I.dark(col, .72), INK, .35)
    n, m = len(rows), len(rows[0])
    order = sorted(range(m - 1), key=lambda j: abs(j - (m - 2) / 2))                  # middle (furthest back) first
    if back:
        order = order[::-1]

    def strip(j):
        c.new_path(); c.move_to(*rows[0][j])
        for i in range(1, n):
            c.line_to(*rows[i][j])
        for i in range(n - 1, -1, -1):
            c.line_to(*rows[i][j + 1])
        c.close_path()
    c.save(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for j in order:
        strip(j); _rgb(c, ink); c.set_line_width(.013 * H); c.stroke()
    for j in order:
        k = .5 + .5 * math.sin(j * 2.1 + .6)
        cc = I.mix(I.dark(base, .20), I.mix(base, WHITE, .13), k)
        strip(j); _rgb(c, cc); c.fill_preserve(); c.set_line_width(max(.6, .0025 * H)); c.stroke()
    if s.get("towel"):
        for i in (n - 4, n - 2):
            c.new_path(); c.move_to(*rows[i][0])
            for j in range(1, m):
                c.line_to(*rows[i][j])
            _rgb(c, "fff6d8"); c.set_line_width(.018 * H); c.stroke()
    for j in range(2, m - 2, 2):
        c.new_path(); c.move_to(*rows[3][j])
        for i in range(4, n):
            c.line_to(*rows[i][j])
        _rgb(c, I.dark(base, .38), .7); c.set_line_width(.006 * H); c.stroke()
    c.restore()


# ------------------------------------------------------------------ worn things
def arm_cast(c, r, lab, H):
    """little Rosie's arm cast: white plaster over the forearm, SORRY in green crayon."""
    w = r["hands"][lab]
    for sh, el, wr, _f in r["arms"]:
        if math.dist(wr, w) < 1e-3:
            dx, dy = _unit(wr[0] - el[0], wr[1] - el[1])
            ln = math.dist(el, wr)
            c.save(); c.translate(*el); c.rotate(math.atan2(dy, dx))
            tiny_cast(c, -.04 * H, 0, ln + .02 * H, .058 * H)
            c.restore()
            I.glossy_ball(c, wr[0] + dx * .020 * H, wr[1] + dy * .020 * H, .030 * H, C(CAST["LROSIE"]["skin"]), rim=False)


_GLYPH = {"S": [[(.85, .12), (.45, .0), (.1, .2), (.35, .45), (.8, .62), (.7, .95), (.1, .9)]],
          "O": [[(.5, .02), (.08, .3), (.12, .8), (.55, 1.), (.92, .65), (.85, .18), (.5, .02)]],
          "R": [[(.12, 1.), (.15, .02), (.75, .1), (.8, .4), (.18, .52), (.9, 1.)]],
          "Y": [[(.05, .05), (.48, .5), (.9, .0)], [(.48, .5), (.42, 1.)]]}


def sorry(c, cx, cy, w, h, col="2f9a4a"):
    """SORRY in a child's green crayon, centred on (cx, cy)."""
    cw = w / 5
    for i, ch in enumerate("SORRY"):
        k, dy = (1., .9, 1.08, .92, 1.05)[i], (.0, .06, -.05, .05, -.03)[i] * h
        for st in _GLYPH[ch]:
            _line(c, [(cx - w / 2 + (i + .10 + .80 * x) * cw, cy + (y - .5) * h * k + dy) for x, y in st], col, h * .15)


def tiny_cast(c, x, y, ln, hw, text=True):
    """the heart object, lying along +x from (x, y): length ln, half width hw (also used for the shoebox)."""
    I.rrect(c, x, y - hw, ln, 2 * hw, hw * .55); _rgb(c, "fbf8f0"); c.fill_preserve(); _rgb(c, "8f887c")
    c.set_line_width(max(1., hw * .12)); c.stroke()
    for k in (.0, .96):
        I.ell(c, x + ln * (k + .02), y, hw * .28, hw * .92); _rgb(c, "e4dccc"); c.fill_preserve(); _rgb(c, "8f887c"); c.stroke()
    if text:
        c.save()
        flip = c.user_to_device_distance(1, 0)[0] < 0         # keep the word readable on either arm
        c.translate(x + ln * .52, y)
        if flip:
            c.rotate(math.pi)
        sorry(c, 0, 0, min(ln * .78, hw * 4.6), hw * 1.05)
        c.restore()


def ankle_band(c, r, lab, t, H, beep=True):
    ax, ay = r["ankles"][lab]; kx, ky = r["knees"][lab]
    ux, uy = _unit(kx - ax, ky - ay)
    x, y = ax + ux * .034 * H, ay + uy * .034 * H
    on = beep and (t * 2.2) % 1 < .45
    c.save(); c.translate(x, y); c.rotate(math.atan2(uy, ux) + math.pi / 2)
    I.rrect(c, -.040 * H, -.017 * H, .080 * H, .034 * H, .010 * H); _rgb(c, "c9242c"); c.fill_preserve()
    _rgb(c, "4a0c12"); c.set_line_width(.005 * H); c.stroke()
    I.ell(c, 0, 0, .012 * H, .012 * H); _rgb(c, "fff2c0" if on else "7a1016"); c.fill()
    c.restore()
    if on:
        g = cairo.RadialGradient(x, y, 0, x, y, .11 * H)
        g.add_color_stop_rgba(0, 1, .35, .30, .75); g.add_color_stop_rgba(1, 1, .2, .2, 0)
        c.new_path(); c.arc(x, y, .11 * H, 0, TAU); c.set_source(g); c.fill()


def hand_smoke(c, r, t, H, k=1.):
    for h, (hx, hy) in enumerate(r["hands"].values()):
        for j in range(4):
            u = (t * .8 + j / 4 + h * .37) % 1
            I.ell(c, hx + math.sin(u * 6 + j + h) * .025 * H, hy - .02 * H - u * .20 * H, (.014 + .034 * u) * H, (.012 + .028 * u) * H)
            c.set_source_rgba(.42, .40, .42, .55 * k * (1 - u)); c.fill()


# ------------------------------------------------------------------ draw
def hip_of(who, x, floor, H, p):
    leg = CAST[who]["body"]["leg_len_ratio"]
    return x + H * p.get("root_x", 0.), floor + H * (p.get("root_y", 0.) - leg) + (.127 * H if p.get("sit") else 0.)


def spin(q, o, a):
    dx, dy = q[0] - o[0], q[1] - o[1]
    return o[0] + dx * math.cos(a) - dy * math.sin(a), o[1] + dx * math.sin(a) + dy * math.cos(a)


def local(q, who, x, floor, H, p):
    """world px -> reach units of a figure drawn at (x, floor) with pose p (its _rot undone)."""
    q = spin(q, hip_of(who, x, floor, H, p), -p.get("_rot", 0.))
    return (q[0] - x) / H, (q[1] - floor) / H


def draw(c, who, x, floor, pose=None, t=0., scale=1., view="front", cape=None, vel=None, **kw):
    p = dict(pose or {})
    for k in ("glow", "soot", "smoke", "puff", "red_nose", "band", "cast"):
        if k in kw:
            p[k] = kw.pop(k)
    p["_rz"] = True
    if cape is False:
        p["_cape"] = False
    s = CAST[who]
    H = B.height(who, scale)
    has = bool(s.get("cape")) and p.get("_cape") is not False
    rot = p.get("_rot", 0.)
    if rot or p.get("_mq_air"):
        p.setdefault("no_shadow", True)
    piv = hip_of(who, x, floor, H, p)
    if has:
        c.push_group()
    c.save()
    if rot:
        c.translate(*piv); c.rotate(rot); c.translate(-piv[0], -piv[1])
    r = dict(B.draw(c, who, x, floor, p, t, scale, view, anime=True, **kw))
    c.restore()
    if rot:
        m = lambda q: spin(q, piv, rot)
        r["head"] = (*m(r["head"][:2]), r["head"][2])
        r["collar"] = m(r["collar"])
        for k in ("hands", "ankles", "knees"):
            r[k] = {a: m(q) for a, q in r[k].items()}
        r["arms"] = [(m(a), m(b), m(w), fr) for a, b, w, fr in r["arms"]]
    r.update(hip=piv, rot=rot, who=who)
    if has:
        fig = c.pop_group()
        grounded = not (rot or p.get("_mq_air"))
        rows = cape_mesh(r, who, p, t, floor if grounded else p.get("_cape_floor"), vel or p.get("_vel", (0., 0.)))
        r["cape"] = rows
        if view != "back":
            draw_cape(c, rows, who, p, H)
        c.set_source(fig); c.paint()
        if view == "back":
            hx, hy, R = r["head"]
            c.save(); c.rectangle(hx - 9 * R, hy - 9 * R, 18 * R, 18 * R); c.new_sub_path(); c.arc(hx, hy, R * 1.05, 0, TAU)
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
            draw_cape(c, rows, who, p, H, True); c.restore()
    if p.get("band"):
        ankle_band(c, r, p["band"], t, H, p.get("beep", True))
    if p.get("cast"):
        arm_cast(c, r, p["cast"], H)
    if p.get("smoke", 0) > .02:
        hand_smoke(c, r, t, H, p["smoke"])
    return r


# ------------------------------------------------------------------ the goat form
GOAT_H = .86                       # withers+head height of the goat = .86 of the girl's height


def _limb(c, pts, ws, col, ink, lw):
    """one limb (joint points + half widths) as a single outlined silhouette with round joints."""
    def path():
        for (a, b, w0, w1) in zip(pts, pts[1:], ws, ws[1:]):
            dx, dy = _unit(b[0] - a[0], b[1] - a[1])
            c.new_path(); c.move_to(a[0] - dy * w0, a[1] + dx * w0); c.line_to(b[0] - dy * w1, b[1] + dx * w1)
            c.line_to(b[0] + dy * w1, b[1] - dx * w1); c.line_to(a[0] + dy * w0, a[1] - dx * w0); c.close_path()
            yield
        for a, w in zip(pts, ws):
            c.new_path(); c.arc(a[0], a[1], w, 0, TAU)
            yield
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for _ in path():
        _rgb(c, ink); c.set_line_width(lw * 2); c.stroke()
    for _ in path():
        _rgb(c, col); c.fill()


def _ik2(a, b, l1, l2, side):
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = clamp(math.hypot(dx, dy), abs(l1 - l2) + 1e-4, (l1 + l2) * .9995)
    ux, uy = _unit(dx, dy)
    k = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0., l1 * l1 - k * k))
    return (a[0] + ux * k - uy * h * side, a[1] + uy * k + ux * h * side), (a[0] + ux * d, a[1] + uy * d)


def goat_travel(t, gait="gallop", speed=1.):
    """distance run after t seconds in units of the goat's H (move x by H*travel*d)."""
    return {"gallop": 3.6, "walk": .62}.get(gait, 0.) * t * speed


def goat(c, x, floor, H, t=0., d=1, gait="gallop", speed=1., emo="happy", mouth=0.):
    """The goat girl's goat form, side view, facing d. H = the girl's height in px. Real goat build: deep barrel, neck
    up and forward, long muzzle with beard, horns swept back, ears out to the side, short tail turned UP, four legs
    with the front knee bending forward (cannon folds back) and the hock pointing backward, split hooves.
    gait: 'stand' | 'walk' | 'gallop'. Same cream hair, red collar and bell as the girl. x = middle of the body."""
    S = H * GOAT_H
    lw = max(1.4, .011 * S)
    coat, patch, ink = C("efe3cb"), C("a9744a"), C("4a3528")
    c.save(); c.translate(x, floor); c.scale(d, 1)
    cyc = {"gallop": 2.35, "walk": 1.0}.get(gait, 0.) * speed * t
    stride = {"gallop": 1.55, "walk": .62}.get(gait, 0.) * S / 1.0
    duty = {"gallop": .28, "walk": .62}.get(gait, 1.)
    offs = {"gallop": (.0, .12, .50, .62), "walk": (.0, .5, .75, .25)}.get(gait, (0, 0, 0, 0))   # hind n/f, fore n/f
    bob = {"gallop": math.sin(TAU * cyc + 2.2) * .045, "walk": math.sin(2 * TAU * cyc) * .008}.get(gait, .006 * math.sin(t * 2)) * S
    pitch = -.10 * math.sin(TAU * cyc + .9) if gait == "gallop" else 0.
    by = -.50 * S + bob - (.05 * S if gait == "gallop" else 0.)
    c.new_path()
    I.ell(c, 0, .004 * S, .46 * S, .035 * S); c.set_source_rgba(.1, .075, .14, .16); c.fill()
    rt = lambda q: (q[0] * math.cos(pitch) - q[1] * math.sin(pitch), by + q[0] * math.sin(pitch) + q[1] * math.cos(pitch))
    hipj, shj = rt((-.27 * S, .02 * S)), rt((.25 * S, .05 * S))

    def foot(off, x0):
        if gait == "stand" or not cyc and gait not in ("gallop", "walk"):
            return x0, 0., True
        ph = (cyc + off) % 1
        span = stride * duty / 2 * (1. if gait == "walk" else .62)
        if ph < duty:
            return x0 + span * (1 - 2 * ph / duty), 0., True
        u = (ph - duty) / (1 - duty)
        return x0 - span * math.cos(math.pi * ease(u)) * 1.0, -(.20 if gait == "gallop" else .08) * S * math.sin(math.pi * u), False

    def hind(near, off):
        col = coat if near else I.dark(coat, .20)
        fx, fy, _ = foot(off, -.30 * S + (0 if near else .05 * S))
        stifle_h = hipj[0] + .0 * S
        han = (fx, fy - .035 * S)
        hock_t = (fx - .055 * S + (.05 * S if fy < -.02 * S else 0), min(-.20 * S + fy * .9, -.12 * S))
        kn, hock = _ik2((stifle_h, hipj[1]), hock_t, .19 * S, .19 * S, -1)            # stifle forward, hock back
        _limb(c, [(stifle_h, hipj[1]), kn, hock, han], [.092 * S, .058 * S, .028 * S, .021 * S], col, ink, lw)
        hoof(han, fx, fy)

    def fore(near, off):
        col = coat if near else I.dark(coat, .20)
        fx, fy, down = foot(off, .24 * S + (0 if near else .05 * S))
        han = (fx, fy - .035 * S)
        kn, han2 = _ik2(shj, han, .222 * S, .214 * S, -1)                              # knee bends forward
        _limb(c, [shj, kn, han2], [.060 * S, .031 * S, .021 * S], col, ink, lw)
        hoof(han2, han2[0], han2[1] + .035 * S)

    def hoof(a, fx, fy):
        _poly(c, [(a[0] - .024 * S, a[1] - .004 * S), (a[0] + .022 * S, a[1] - .004 * S), (a[0] + .040 * S, a[1] + .036 * S),
                  (a[0] - .030 * S, a[1] + .036 * S)], "4d3f38", ink, lw * .7)
        _line(c, [(a[0] + .012 * S, a[1] + .036 * S), (a[0] + .004 * S, a[1] + .008 * S)], "1f1814", lw * .7)   # cloven

    hind(False, offs[1]); fore(False, offs[3])
    c.save(); c.translate(0, by); c.rotate(pitch)
    wag = math.sin(t * 9) * .012 * S                                                    # tail: short, attached, up
    _poly(c, [(-.35 * S, -.10 * S), (-.43 * S + wag, -.25 * S), (-.385 * S + wag, -.255 * S), (-.355 * S + wag, -.21 * S), (-.30 * S, -.13 * S)],
          "fff8ea", ink, lw)
    nod = (.06 * math.sin(TAU * cyc + 1.2) if gait == "gallop" else .02 * math.sin(t * 1.8)) * S
    hx, hy = .49 * S, -.36 * S + nod                                                    # head joint
    c.new_path(); c.move_to(.13 * S, -.13 * S)                                          # neck
    c.curve_to(.26 * S, -.20 * S, .36 * S, -.34 * S, hx - .09 * S, hy - .05 * S)
    c.line_to(hx + .04 * S, hy + .07 * S); c.curve_to(.46 * S, -.14 * S, .40 * S, .02 * S, .33 * S, .10 * S); c.close_path()
    _rgb(c, coat); c.fill_preserve(); _rgb(c, ink); c.set_line_width(lw); c.stroke()
    c.new_path(); c.move_to(-.36 * S, -.02 * S)                                         # barrel
    c.curve_to(-.40 * S, -.17 * S, -.26 * S, -.185 * S, -.12 * S, -.155 * S)
    c.curve_to(.02 * S, -.13 * S, .12 * S, -.17 * S, .24 * S, -.165 * S)
    c.curve_to(.37 * S, -.13 * S, .38 * S, .03 * S, .30 * S, .12 * S)
    c.curve_to(.10 * S, .20 * S, -.10 * S, .16 * S, -.22 * S, .11 * S)
    c.curve_to(-.32 * S, .10 * S, -.35 * S, .06 * S, -.36 * S, -.02 * S); c.close_path()
    _rgb(c, coat); c.fill_preserve(); _rgb(c, ink); c.stroke_preserve()
    c.save(); c.clip()
    I.ell(c, -.03 * S, -.13 * S, .13 * S, .10 * S); _rgb(c, patch); c.fill()
    I.ell(c, .02 * S, .20 * S, .34 * S, .09 * S); c.set_source_rgba(*I.dark(coat, .22), .6); c.fill()
    c.restore()
    c.new_path(); c.move_to(.14 * S, -.12 * S); c.curve_to(.24 * S, -.18 * S, .33 * S, -.26 * S, .37 * S, -.34 * S)   # hide the neck/barrel seam
    c.line_to(.45 * S, -.20 * S); c.curve_to(.42 * S, -.06 * S, .36 * S, .02 * S, .31 * S, .06 * S); c.close_path(); _rgb(c, coat); c.fill()
    # collar + bell
    _line(c, [(.335 * S, -.285 * S + nod * .6), (.475 * S, -.185 * S + nod * .6)], "a83a32", .036 * S)
    I.ell(c, .470 * S, -.135 * S + nod * .6, .034 * S, .038 * S); _rgb(c, "ffcf3f"); c.fill_preserve(); _rgb(c, "7a5a10"); c.set_line_width(lw * .8); c.stroke()
    # head
    c.save(); c.translate(hx, hy); c.rotate(.24)
    for off, dk in ((.030 * S, .25), (0., 0.)):                                         # horns swept back (far, near)
        c.new_path(); c.move_to(-.035 * S + off, -.095 * S); c.curve_to(-.06 * S + off, -.20 * S, -.13 * S + off, -.26 * S, -.24 * S + off, -.25 * S)
        c.curve_to(-.16 * S + off, -.22 * S, -.11 * S + off, -.15 * S, -.095 * S + off, -.075 * S); c.close_path()
        _rgb(c, I.dark(C("cbb08a"), dk)); c.fill_preserve(); _rgb(c, ink); c.set_line_width(lw); c.stroke()
    c.new_path(); c.move_to(.10 * S, .085 * S); c.curve_to(.105 * S, .15 * S, .085 * S, .19 * S, .06 * S, .225 * S)   # beard
    c.curve_to(.045 * S, .17 * S, .03 * S, .13 * S, .03 * S, .08 * S); c.close_path(); _rgb(c, "fff8ea"); c.fill_preserve(); _rgb(c, ink); c.stroke()
    c.new_path(); c.move_to(-.115 * S, -.02 * S); c.curve_to(-.12 * S, -.13 * S, .0, -.145 * S, .07 * S, -.085 * S)
    c.curve_to(.14 * S, -.05 * S, .235 * S, -.02 * S, .25 * S, .035 * S); c.curve_to(.25 * S, .09 * S, .19 * S, .105 * S, .13 * S, .095 * S)
    c.curve_to(.04 * S, .10 * S, -.10 * S, .11 * S, -.115 * S, -.02 * S); c.close_path()
    _rgb(c, coat); c.fill_preserve(); _rgb(c, ink); c.stroke_preserve()
    c.save(); c.clip(); I.ell(c, .235 * S, .05 * S, .075 * S, .075 * S); _rgb(c, "f0b9a0"); c.fill(); c.restore()
    I.ell(c, .222 * S, .022 * S, .012 * S, .008 * S); _rgb(c, ink); c.fill()
    if mouth > .05:
        _poly(c, [(.12 * S, .070 * S), (.215 * S, .070 * S), (.17 * S, (.072 + .055 * mouth) * S)], "76202f", ink, lw * .7)
    else:
        _line(c, [(.13 * S, .068 * S), (.18 * S, .078 * S), (.215 * S, .066 * S)], ink, lw * .9)
    for j in range(4):                                                                  # the girl's cream fringe
        _poly(c, [(-.085 * S + j * .033 * S, -.125 * S), (-.045 * S + j * .033 * S, -.120 * S), (-.045 * S + j * .036 * S, -.060 * S)],
              "fff8ea", ink, lw * .6)
    ex, ey = .035 * S, -.022 * S                                                         # anime eye
    if emo == "happy_closed":
        c.new_path(); c.arc(ex, ey + .015 * S, .032 * S, math.pi, TAU); _rgb(c, ink); c.set_line_width(lw * 1.6); c.stroke()
    else:
        k = 1.15 if emo == "shock" else 1.
        I.ell(c, ex, ey, .040 * S * k, .050 * S * k); _rgb(c, "ffffff"); c.fill_preserve(); _rgb(c, ink); c.set_line_width(lw); c.stroke()
        I.ell(c, ex + .008 * S, ey + .003 * S, .027 * S, .036 * S); _rgb(c, "c9962e"); c.fill()
        I.rrect(c, ex - .012 * S, ey - .005 * S, .040 * S, .018 * S, .007 * S); _rgb(c, "1c1318"); c.fill()  # bar pupil
        I.ell(c, ex - .003 * S, ey - .018 * S, .010 * S, .010 * S); _rgb(c, "ffffff"); c.fill()
    flap = math.sin(t * (14 if gait == "gallop" else 3)) * .10                           # ear, out to the side/back
    c.save(); c.translate(-.075 * S, -.055 * S); c.rotate(.25 + flap)
    c.new_path(); c.move_to(.02 * S, -.02 * S); c.curve_to(-.05 * S, -.055 * S, -.14 * S, -.04 * S, -.175 * S, .015 * S)
    c.curve_to(-.12 * S, .045 * S, -.04 * S, .04 * S, .02 * S, .025 * S); c.close_path()
    _rgb(c, coat); c.fill_preserve(); _rgb(c, ink); c.set_line_width(lw); c.stroke()
    _line(c, [(-.02 * S, .004 * S), (-.12 * S, .004 * S)], "f0b9a0", .018 * S)
    c.restore(); c.restore(); c.restore()
    hind(True, offs[0]); fore(True, offs[2])
    I.ell(c, hipj[0] + .012 * S, hipj[1] - .022 * S, .080 * S, .080 * S); _rgb(c, coat); c.fill()        # blend thigh / shoulder
    I.ell(c, shj[0], shj[1] - .035 * S, .062 * S, .062 * S); _rgb(c, coat); c.fill()
    c.restore()
    return dict(head=(x + d * (hx + .03 * S), floor + by + hy, .16 * S), h=S, x=x, floor=floor)


def poof(c, x, y, s, k, col="fff6ea"):
    """transformation cloud (goat <-> girl): k 0..1, centre (x, y), radius s."""
    if not 0 < k < 1:
        return
    rnd = random.Random(4)
    g = math.sin(math.pi * min(1, k * 1.15) ** .6)
    for i in range(16):
        a = i * TAU / 16 + rnd.uniform(-.2, .2)
        rr = s * (.25 + .75 * ease(k)) * rnd.uniform(.6, 1.05)
        rad = s * .34 * g * rnd.uniform(.7, 1.1)
        if rad > .5:
            I.ell(c, x + math.cos(a) * rr, y + math.sin(a) * rr * .85, rad, rad)
            _rgb(c, I.mix(C(col), C("e9b9c9"), .35 * (i % 2)), min(1., 1.6 * (1 - k))); c.fill()
