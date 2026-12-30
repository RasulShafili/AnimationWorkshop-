"""WhatIfVille shared CAST (lib_anime, 2026-12-22): one file, no film imports, no hooks. Only dependency: ifn/ifnlib.py.

Merged from the newest versions: loser/lo_cast (body rig, IK, elbow limits) + island/is_cast (anime head, 3D hair) +
rankzero/rz_cast (costumes, capes, worn things). test_la_cast.py proves pixel equality with rankzero.

    import la_cast as K
    r = K.draw(c, "BEN", x, floor, pose, t, scale=1., view="front"|"back", emo="smile", mouth=.4,
               outfit="pyjama", cape="d42a7c", glasses=True, hat="cap", pack="c0563a")
    K.height(who, scale); K.names("lead"|"family"|"school"|"adult"|"villain"|"kid"); K.CAST[who]
    K.extra(7), K.extra(7, age="adult", gender="f", role="police")   -> an id usable everywhere ("X7:adult:f:police")
    K.crowd(20, seed=3, ages=("teen",))                               -> 20 ids that do not look alike
    K.voice(who)                                                      -> dict(gender=, age=) for casting a voice

Units: x, floor in px; scale 1 = PPM px per metre. Poses are fractions of the figure's height (see la_moves).
Pose keys of the face/body FX: emo neutral smile happy laugh laughcry blush sad shame cry surprise shock scared angry focused
confident (another name = neutral; an error with [render] strict = true); fx = set of sweat blush sparkle shockwhite; mouth 0..1, blink 0..1, look (x, y), genius 0..1
  _rot rotation about the hips (rad); _vel (vx, vy) in heights/s -> the cape trails; _cape False hides the cape
  glow (Omar's earlobes), soot, smoke, puff, red_nose 0..1; band "l"/"r" ankle band; cast "l"/"r" arm cast
The rig returned: head (x, y, R), collar, hip, hands{l,r}, ankles{l,r}, knees{l,r}, arms[(sh, el, wr, front)], h, who.

HOUSE RULES built in: only BEN wears blue (extra() never does; set_outfit asserts it), mixed skin tones, hair and voice
gender match, capes cannot stand up like a board, no cape on sitters, elbows never bend backwards.
"""
import copy
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
_IFN = str(HERE.parent / "ifn")
if _IFN not in sys.path:
    sys.path.append(_IFN)

import cairo                                               # noqa: E402
import ifnlib as I                                         # noqa: E402

C, clamp, ease = I.C, I.clamp, I.ease
TAU, D = math.tau, math.radians
WHITE, INK = C("ffffff"), C("2b1d24")
LWHITE, LINK = C("fff9ef"), C("221e2a")                    # the garment painter's warm white / ink
CYAN = C("52dcff")
PPM = 365 / 1.45                                           # px per metre (same world scale as every film)


def M(m):
    return round(m * PPM)


# ------------------------------------------------------------------ elbow limits
FLEX_MAX = math.radians(150)          # elbow flexion limit
SH_EXT = math.radians(70)             # shoulder extension limit in turned views (upper arm behind the body)
SH_FLEX = math.radians(165)           # overhead: at most 15° past vertical


def _flex(sh, el, wr, f):
    """signed elbow flexion (rad) for screen facing f: + = natural bend, - = hyperextension."""
    ux, uy = el[0] - sh[0], el[1] - sh[1]; vx, vy = wr[0] - el[0], wr[1] - el[1]
    return -(1 if f >= 0 else -1) * math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)


def _ik_ok(sh, el, wr, f):
    sg = 1 if f >= 0 else -1
    th = math.atan2((el[0] - sh[0]) * sg, el[1] - sh[1])
    fl = _flex(sh, el, wr, f)
    return not (-SH_FLEX < th < -SH_EXT) and -.03 <= fl <= FLEX_MAX + .01


def _constrained_ik(sh, target, L1, L2, f):
    sg = 1 if f >= 0 else -1

    def solve(ths, fls):
        best = None
        for th in ths:
            if -SH_FLEX < th < -SH_EXT:
                continue
            ex, ey = sh[0] + math.sin(th) * sg * L1, sh[1] + math.cos(th) * L1
            for fl in fls:
                if not (0 <= fl <= FLEX_MAX):
                    continue
                a = th + fl
                wx, wy = ex + math.sin(a) * sg * L2, ey + math.cos(a) * L2
                sc = (wx - target[0]) ** 2 + (wy - target[1]) ** 2 - 1e-4 * (ey - sh[1])
                if best is None or sc < best[0]:
                    best = (sc, th, fl, (ex, ey), (wx, wy))
        return best
    rd = math.radians
    b = solve([rd(d) for d in range(-180, 181, 4)], [rd(d) for d in range(0, 151, 5)])
    b = solve([b[1] + rd(d) for d in range(-4, 5)], [b[2] + rd(d) for d in range(-5, 6)]) or b
    return b[3], b[4]


def _limit_elbow(sh, el, wr, f, keep_hand, sd=0):
    ux, uy = el[0] - sh[0], el[1] - sh[1]; vx, vy = wr[0] - el[0], wr[1] - el[1]
    L1, L2 = math.hypot(ux, uy), math.hypot(vx, vy)
    if abs(f) > .2:
        if _ik_ok(sh, el, wr, f):
            return el, wr
        if _flex(sh, el, wr, f) < -.03:                             # mirror the elbow across sh→wr
            dx, dy = wr[0] - sh[0], wr[1] - sh[1]; dd = dx * dx + dy * dy
            if dd > 1e-12:
                k = (ux * dx + uy * dy) / dd
                e2 = (2 * (sh[0] + dx * k) - el[0], 2 * (sh[1] + dy * k) - el[1])
                if _ik_ok(sh, e2, wr, f):
                    return e2, wr
        return _constrained_ik(sh, wr, L1, L2, f)
    ang = math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
    if sd and wr[1] > sh[1] and (el[0] - sh[0]) * sd < -.03 and (el[0] - wr[0]) * sd < -.03:
        dx, dy = wr[0] - sh[0], wr[1] - sh[1]; dd = dx * dx + dy * dy
        k = (ux * dx + uy * dy) / dd
        return (2 * (sh[0] + dx * k) - el[0], 2 * (sh[1] + dy * k) - el[1]), wr
    if abs(ang) > FLEX_MAX:
        ang = math.copysign(FLEX_MAX, ang)
        a0 = math.atan2(uy, ux) + ang
        return el, (el[0] + math.cos(a0) * L2, el[1] + math.sin(a0) * L2)
    return el, wr


def _elbow_fix(sh, el, wr, f, keep_hand, sd):
    """ifnlib.ELBOW_FIX in body units (upper arm = .16 H) so the thresholds fit any size."""
    L = math.hypot(el[0] - sh[0], el[1] - sh[1])
    if L < 1e-6:
        return el, wr
    k = .16 / L
    to = lambda p: ((p[0] - sh[0]) * k, (p[1] - sh[1]) * k)
    back = lambda p: (sh[0] + p[0] / k, sh[1] + p[1] / k)
    e2, w2 = _limit_elbow((0., 0.), to(el), to(wr), f, keep_hand, sd)
    return back(e2), back(w2)


# ------------------------------------------------------------------ body builds (fractions of standing height)
def build(height, shoulder_w, belly, hip_w, arm_thick, leg_thick, leg_len_ratio, neck, posture, head_scale):
    return locals()


BUILD = dict(
    kid_small=build(1.18,.19,0,.24,.059,.055,.32,.01,0,1.13),
    slim_tall=build(1.98,.177,0,.156,.049,.046,.445,.023,0,.91),
    average=build(1.72,.224,.05,.215,.075,.061,.36,.01,0,1),
    stocky_short=build(1.59,.29,.48,.28,.09,.082,.325,0,.12,1.04),
    round_big=build(1.88,.335,1,.395,.115,.113,.308,0,.1,.97),
    muscular=build(1.93,.37,0,.214,.123,.088,.37,.016,0,.94),
    elderly_small=build(1.42,.194,.26,.235,.063,.059,.335,0,.96,1.06),
    teen_girl=build(1.59,.19,.02,.216,.064,.054,.373,0,0,1.03),
    adult_woman=build(1.68,.223,.12,.268,.072,.068,.382,.01,0,.99),
    adult_man=build(1.81,.258,.11,.22,.081,.07,.374,.012,0,.98),
    dad_belly=build(1.83,.28,1,.294,.082,.076,.35,.008,.12,.99))


# ------------------------------------------------------------------ people
def _b(base, **kw):
    d = BUILD[base].copy()
    d.update(kw)
    return d


class _People(dict):
    """CAST[who]; ids "X<n>[:age][:gender][:role]" are generated the first time anybody asks for them."""
    def __missing__(self, who):
        if isinstance(who, str) and who.startswith("X") and who[1:].split(":")[0].isdigit():
            self[who] = _make_extra(who)
            return self[who]
        raise KeyError(f"{who!r} is not in the cast; see la_cast.names() or use la_cast.extra(n)")


CAST = _People()
OUTFITS = {}                                               # name -> spec overrides (see _add_outfits)
GROUPS = {}


def _add(who, label, top, skin, hair, hair_col, body, iris="4a3020", male=False, age="teen", group="school", costume="hoodie", **kw):
    if male:                                               # owner 2026-12-21: boys/men 5 % broader shoulders
        body = dict(body, shoulder_w=body["shoulder_w"] * 1.05)
    CAST[who] = dict(ch=who, label=label, top=top, skin=skin, hair=hair, hair_col=hair_col, iris=iris, body=body, male=male,
                     age=age, group=group, costume=costume, gender="m" if male else "f", **kw)
    for g in (group,) if isinstance(group, str) else group:
        GROUPS.setdefault(g, []).append(who)


BLUE = "2879dc"                                            # Ben's hoodie; nobody else may wear blue
_add("BEN", "BEN 17", BLUE, "f2c9a4", "ben", "5b3524",
     _b("average", height=1.40, shoulder_w=.192, hip_w=.178, arm_thick=.059, leg_thick=.051, posture=.18), iris="3b7ad8", male=True,
     group="lead", cape=dict(col="d9302c", len=.45, clasp="ffd34a"), cape_on=False)
_add("OMAR", "OMAR 17", "3f9a55", "a8714c", "omar", "231a17",
     _b("stocky_short", height=1.34, shoulder_w=.300, belly=.62, hip_w=.285, arm_thick=.092, leg_thick=.084, leg_len_ratio=.33,
        posture=.05, head_scale=1.04), iris="4a2c1a", male=True, group="lead", glasses=True, jaw=2.7, brow_k=1.35,
     cape=dict(col="e2a72e", len=.42, clasp="d8d2c4"), cape_on=False)
_add("ROSIE", "ROSIE 14", "ee7fb0", "f1c7a3", "rosie", "5b3524", _b("teen_girl", height=1.24), iris="3b7ad8", group="lead",
     cape=dict(col="d42a7c", len=.45, clasp="ffd34a"), cape_on=False)
# --- family
_add("MOM", "MOM", "8a68b4", "eec09a", "mom", "6a3e28", _b("adult_woman", height=1.66), iris="3b6a58", age="adult", group="family",
     costume="apron", pants="4a4048", shoes="7a5a48")
_add("DAD", "DAD", "7a5134", "efc49e", "dadb", "5b3a26",
     _b("adult_man", height=1.76, shoulder_w=.262, belly=.42, hip_w=.24, head_scale=.95), iris="3b6ab0", male=True, age="adult",
     group="family", costume="jacket", pants="4a4640", shoes="5a3a26")
_add("GRANNY", "GRANNY", "b37b52", "f0caa8", "granny", "d9d6d4", _b("elderly_small", height=1.40, posture=.6), iris="4d6b7a", age="elder",
     group="family", costume="cardigan_pearl", pants="5a4a50", skirt="7d4a52", shoes="6a4a40", glasses=True)
_add("LBEN", "LITTLE BEN 7", BLUE, "f2c9a4", "lben", "5b3524",
     _b("kid_small", height=1.00, head_scale=1.20, shoulder_w=.205, hip_w=.20, arm_thick=.064, leg_thick=.058, leg_len_ratio=.32),
     iris="3b7ad8", male=True, age="kid", group="family", costume="tee_star", pants="6b5a4a")
_add("LROSIE", "LITTLE ROSIE 4", "f3a6c8", "f1c7a3", "lrosie", "5b3524",
     _b("kid_small", height=.82, head_scale=1.26, shoulder_w=.20, hip_w=.21, arm_thick=.066, leg_thick=.062, leg_len_ratio=.30),
     iris="3b7ad8", age="kid", group="family", costume="pyjama", pants="f3a6c8", shoes="fff1c9",
     cape=dict(col="f7cf3d", len=.40, clasp=None, towel=True), cape_on=False)
# --- school friends and rivals
_add("MIA", "MIA", "8b63c8", "c48a60", "mia", "2a1a16",
     _b("teen_girl", height=1.38, shoulder_w=.172, hip_w=.19, arm_thick=.056, leg_thick=.05, leg_len_ratio=.40), iris="4f2d1d")
_add("JUNE", "JUNE", "f0b93a", "b9764c", "june", "6a2f1c",
     _b("teen_girl", height=1.34, shoulder_w=.182, hip_w=.20, arm_thick=.058, leg_thick=.05), iris="5a3218", costume="cardigan",
     pants="5b3a3a", skirt="8f3f3a", shoes="f4ede2", pin=True)
_add("TANK", "TANK", "d9443a", "7c4b32", "tank", "1e1614",
     _b("muscular", height=1.62, shoulder_w=.40, belly=.25, hip_w=.30, arm_thick=.13, leg_thick=.115, leg_len_ratio=.35, head_scale=.95),
     iris="4a2a1a", male=True, costume="jersey")
_add("BLAZE", "BLAZE 17", "d9302c", "eebd92", "blaze", "e87a24",
     _b("average", height=1.60, shoulder_w=.262, hip_w=.185, belly=0., arm_thick=.074, leg_thick=.062, leg_len_ratio=.395, posture=0.,
        head_scale=.93), iris="b5541c", male=True, costume="blaze", pants="7c1b20", shoes="f0b83a",
     cape=dict(col="9c1420", len=.50, clasp="ffb52e"), cape_on=True, group=("school", "villain"))
_add("PIP", "PIP", "ef8b3a", "f4d3b6", "pip", "ecd58e", _b("kid_small", height=1.06, head_scale=1.16, shoulder_w=.19), iris="6d8a3a",
     male=True, age="kid", costume="windbreaker", pants="5a5348", shoes="f0ede6")
_add("GOATG", "GOAT GIRL", "f2e6c9", "d69a6c", "goat", "efe3cb", _b("teen_girl", height=1.26, shoulder_w=.186, hip_w=.205), iris="8a6a24",
     costume="overalls", pants="8a5c34", shoes="6b4a30", bell=True)
_add("ICE", "ICE GIRL", "bda9e0", "f6dcc8", "ice", "dff0f2",
     _b("teen_girl", height=1.38, shoulder_w=.176, hip_w=.19, arm_thick=.055, leg_thick=.05, leg_len_ratio=.39), iris="8c7fc4",
     costume="snow", pants="6d6288", shoes="f4f2f8")
for _w, _c, _n in (("TWINA", "e2a72e", "I"), ("TWINB", "7d3f8c", "II")):
    _add(_w, "TWIN " + _n, "8a5638", "8a5638", "twin", "2a1c18",
         _b("muscular", height=1.50, shoulder_w=.36, belly=.12, hip_w=.25, arm_thick=.118, leg_thick=.092, leg_len_ratio=.35,
            head_scale=.95, neck=0.), iris="5a3218", male=True, costume="singlet", singlet=_c, mark=_n, pants="3b3538", shoes="e9e4da")
# --- adults
_add("TEACHER", "MR. TEACHER", "f5f0e4", "c98e62", "teacher", "8d8680",
     _b("slim_tall", height=1.80, belly=.04, shoulder_w=.20, posture=.16, head_scale=.95), male=True, age="elder", group="adult",
     costume="vest", pants="6b5a44", shoes="4a3428")
_add("PARK", "MS. PARK", "9b3d52", "edc29e", "park", "2a2128", _b("adult_woman", height=1.58), iris="3a2420", age="adult", group="adult",
     costume="cardigan_pearl", pants="3a3346", shoes="4a3a36")
_add("COACH", "COACH RAY", "c23b33", "8d5a3c", "crew", "1f1714",
     _b("muscular", height=1.80, shoulder_w=.32, arm_thick=.103, belly=.15, head_scale=.92), male=True, age="adult", group="adult",
     costume="track", pants="3b3f47", hat="cap", hat_col="c23b33")
_add("NURSE", "NURSE", "e9f0ea", "a8714c", "knot", "2a1a16", _b("adult_woman", height=1.64), age="adult", group="adult", costume="scrubs",
     pants="8fb09c", shoes="f4f2ee")
_add("COP", "OFFICER", "4a4d55", "c98e62", "crew", "2a201c", _b("adult_man", height=1.78, belly=.3), male=True, age="adult", group="adult",
     costume="police", pants="2e2f36", shoes="1f1c20", hat="police", hat_col="3a3c44")
_add("KAI", "KAI", "b99b6b", "d69b6e", "kai", "efebe4",
     _b("elderly_small", height=1.46, shoulder_w=.2, belly=.12, hip_w=.2, arm_thick=.058, leg_thick=.054, posture=.55), iris="5d7c86",
     male=True, age="elder", group="adult", costume="castaway", pants="6e5c47", shoes="7a5236")
# --- people who hunt the hero
_add("VALE", "DR. VALE", "f4f3ee", "9a6544", "vale", "c3c6d1",
     _b("adult_woman", height=1.84, shoulder_w=.215, hip_w=.20, arm_thick=.066, leg_thick=.056, leg_len_ratio=.42, belly=0.,
        head_scale=.88), iris="4d6b4a", age="adult", group="villain", costume="labcoat", pants="3b2f45", shoes="2b2530")
_add("INSPECTOR", "INSPECTOR", "8a7a62", "e8bd98", "slick", "77716e",
     _b("slim_tall", height=1.86, shoulder_w=.225, belly=.05, head_scale=.90, arm_thick=.062, leg_thick=.056), iris="6a7a72", male=True,
     age="adult", group="villain", costume="coat", pants="3a3638", shoes="2a2422")
_add("BLAZEDAD", "BLAZE'S DAD", "8b8d94", "e3b088", "dad", "b8602a", _b("adult_man", height=1.76, shoulder_w=.262, belly=.18, head_scale=.93),
     iris="7a4a22", male=True, age="adult", group="villain", costume="blazer", pants="45464f", shoes="3a2c26", badge=True)
NAMED = list(CAST)
LEADS = GROUPS["lead"]

OUTFITS.update({                                           # any character can wear any outfit: draw(..., outfit="pyjama")
    "hoodie": dict(costume="hoodie"), "tee": dict(costume="tee"), "stripe": dict(costume="stripe"), "shirt": dict(costume="shirt"),
    "sweater": dict(costume="sweater"), "varsity": dict(costume="varsity", sleeve="f2eee4"), "puffer": dict(costume="puffer"),
    "track": dict(costume="track"), "school": dict(costume="school"), "windbreaker": dict(costume="windbreaker"),
    "pyjama": dict(costume="pyjama", shoes="fff1c9", pants=None), "swim": dict(costume="tee", sleeve="skin", pants="e2a72e", shoes="skin"),
    "suit": dict(costume="suit", top="4a4850", pants="38363d", shoes="2a2422"), "blazer": dict(costume="blazer", top="6b6058", pants="45403c"),
    "labcoat": dict(costume="labcoat", top="f4f3ee", pants="4a4640"), "coat": dict(costume="coat", top="8a7a62", pants="3a3638"),
    "apron": dict(costume="apron"), "chef": dict(costume="chef", top="f6f4ee", pants="4a4a50", hat="chef", hat_col="fbfaf6"),
    "police": dict(costume="police", top="4a4d55", pants="2e2f36", shoes="1f1c20", hat="police", hat_col="3a3c44"),
    "worker": dict(costume="hiviz", top="7a6a55", pants="5a4a3a", shoes="6b4a30", hat="hardhat", hat_col="f2c230"),
    "scrubs": dict(costume="scrubs", top="8fb09c", pants="8fb09c", shoes="f4f2ee"), "hero": dict(costume="heroic", cape_on=True),
    "dress": dict(costume="dress", skirt="=top", pants="skin"), "overalls": dict(costume="overalls", pants="8a5c34"),
    "waiter": dict(costume="vest", top="f5f0e4", pants="2f2b30", shoes="2a2422"),
})


def names(group=None):
    """cast ids of a group: lead, family, school, adult, villain (None = all named people)."""
    return list(NAMED if group is None else GROUPS[group])


# ------------------------------------------------------------------ unlimited extras
SKINS = ("f6d8c0", "f3cfae", "eebd92", "e6b98e", "d9a57c", "d69a6c", "c98e62", "b57c56", "a8714c", "8d5a3c", "7c4b32")
HAIRC = ("2a1c18", "1f1714", "4a2c20", "7a5230", "a34a2a", "c99a4a", "6a3e28", "30241e", "e0c07a", "7a4526")
TOPS = ("c8c0ae", "a8584a", "7c8264", "d0a03e", "9a6b86", "e0c49a", "8f8a80", "c4694a", "6d7a3a", "a07a52", "b7a4c9", "d9d2c4", "8a4a52",
        "e39a6a", "5f7d5a", "f0dca0", "6b5a6e", "bfb5a6")  # never blue; Rosie's pink and Omar's green are left out
PANTS = ("4a4550", "3d3a40", "5a4a40", "2f2b30", "6b5a48", "45403c", "5b4a44", "7a6a58")
HAIR_M = ("sidep", "afro", "bowl", "crew", "mohawk", "curlytop", "spiky", "tank", "longm", "flattop")
HAIR_F = ("pony", "longx", "puffs", "braid", "wavybob", "knot", "afro", "pixie", "hijab", "bowl")
TEEN_WEAR = ("tee", "stripe", "varsity", "hoodie", "sweater", "shirt", "puffer", "track", "overalls", "windbreaker", "school")
ADULT_WEAR = ("shirt", "sweater", "jacket", "suit", "puffer", "stripe", "cardigan", "blazer", "coat", "tee", "vest")
ROLES = ("police", "chef", "worker", "scrubs", "labcoat", "waiter", "suit", "hero", "pyjama", "school", "swim")


def extra(n, age=None, gender=None, role=None):
    """id of extra number n. age kid|teen|adult|elder, gender m|f, role = an OUTFITS name. Same id = same person forever."""
    who = ":".join([f"X{int(n)}"] + [str(v) for v in (age, gender, role) if v])
    CAST[who]
    return who


def _make_extra(who):
    n, *opt = who[1:].split(":")
    n = int(n)
    rnd = random.Random(f"extra{n}")
    age = next((o for o in opt if o in ("kid", "teen", "adult", "elder")), None) or ("teen", "teen", "adult", "teen", "adult", "elder", "teen", "kid")[n % 8]
    gender = next((o for o in opt if o in ("m", "f")), None) or "mf"[(n + n // 8) % 2]
    role = next((o for o in opt if o not in ("kid", "teen", "adult", "elder", "m", "f")), None)
    if role is not None and role not in OUTFITS:
        raise ValueError(f"unknown role {role!r}; one of {sorted(OUTFITS)}")
    male = gender == "m"
    skin = SKINS[(n * 4 + n // 11) % 11]                    # steps through all tones: neighbours are never alike
    light = SKINS.index(skin) < 5
    hc = HAIRC[(n * 3 + n // 10) % 10]
    if not light and hc in ("a34a2a", "c99a4a", "e0c07a", "7a5230"):
        hc = ("2a1c18", "1f1714", "4a2c20")[n % 3]
    hair = (HAIR_M if male else HAIR_F)[(n // 2 * 3 + n // 20) % 10]
    if age == "elder":
        hc = ("c9c6c2", "a8a29c", "e2dfda")[n % 3]
        hair = (("teacher", "slick", "sidep") if male else ("granny", "wavybob", "park"))[n % 3]
    h, build_, hs = {"kid": (rnd.uniform(1.0, 1.2), ("kid_small",), 1.15),
                     "teen": (rnd.uniform(1.36, 1.56) if male else rnd.uniform(1.28, 1.46), ("average", "slim_tall", "stocky_short", "average") if male else ("teen_girl",), None),
                     "adult": (rnd.uniform(1.70, 1.88) if male else rnd.uniform(1.58, 1.72), ("adult_man", "dad_belly", "slim_tall", "muscular", "round_big") if male else ("adult_woman",), .95),
                     "elder": (rnd.uniform(1.52, 1.66) if male else rnd.uniform(1.40, 1.54), ("elderly_small",), 1.0)}[age]
    base = BUILD[build_[n % len(build_)]]
    k = rnd.uniform(.94, 1.10)
    body = dict(base, height=round(h, 3), shoulder_w=base["shoulder_w"] * k * (1.05 if male else 1), hip_w=base["hip_w"] * k,
                belly=clamp(base["belly"] + rnd.choice((0, 0, .1, .35)), 0, 1))
    if hs:
        body["head_scale"] = hs
    if male and age in ("adult", "elder") and n % 3 == 0:
        hair += "+beard"
    wear = (TEEN_WEAR if age in ("teen", "kid") else ADULT_WEAR)
    top = TOPS[(n * 5 + n // 18) % 18]
    spec = dict(ch=who, label=who, top=top, skin=skin, hair=hair, hair_col=hc, iris=rnd.choice(("4a3020", "5a3218", "6d8a3a", "7a5a2a", "5d6c66")),
                body=body, male=male, gender=gender, age=age, group="extra", pants=PANTS[(n * 3 + n // 8) % 8],
                shoes=rnd.choice(("ece9ea", "f0ede6", "6b4a30", "3a3234", "d9d2c4")), costume=wear[(n * 4 + n // 11) % 11], deco=n)
    if hair == "hijab":
        spec.update(hair_col=TOPS[(n * 5 + 7) % 18], brow_col=hc)
        spec["scarf"] = spec["hair_col"]
    if spec["costume"] in ("suit", "blazer", "coat"):
        spec["top"] = ("6b6058", "8b8d94", "7d6e5c", "5a5250")[n % 4]
    if spec["costume"] == "varsity":
        spec["sleeve"] = "f2eee4"
    if not male and spec["costume"] in ("tee", "sweater", "stripe", "cardigan") and n % 2:
        spec["skirt"] = PANTS[(n * 5) % 8]
    if rnd.random() < .22:
        spec["glasses"] = True
    if age in ("teen", "kid") and hair not in ("mohawk", "afro", "puffs", "hijab", "flattop", "knot", "spiky") and rnd.random() < .25:
        spec.update(hat=rnd.choice(("cap", "beanie")), hat_col=TOPS[(n * 7 + 3) % 18])
    if role:
        spec.update(_outfit_spec(spec, role))
    _no_blue(who, spec)
    return spec


def _outfit_spec(spec, outfit):
    o = dict(OUTFITS[outfit]) if isinstance(outfit, str) else dict(outfit)
    top = o.get("top", spec["top"])
    if "costume" in o:                                     # a new costume brings its own skirt, sleeves and hat
        for k in ("skirt", "sleeve", "hat", "hat_col"):
            o.setdefault(k, spec.get(k) if k.startswith("hat") and spec.get("hat") in ("cap", "beanie") else None)
        if spec["costume"] == "singlet" and "top" not in o:   # the twins' "top" is bare skin
            o["top"] = spec["singlet"]
        o.setdefault("mark", spec.get("mark") or "7")
        o.setdefault("singlet", spec.get("singlet") or top)
    for k, v in list(o.items()):
        if v == "skin":
            o[k] = spec["skin"]
        elif v == "=top":
            o[k] = top
        elif v is None and k == "pants":
            o[k] = top
    if o.get("cape_on") and not spec.get("cape"):
        o["cape"] = dict(col="8a4a52", len=.44, clasp="ffd34a")
    return o


def is_blue(col):
    import colorsys
    h, s, v = colorsys.rgb_to_hsv(*(C(col) if isinstance(col, str) else col))
    return .52 < h < .70 and s > .33 and v > .30


def _no_blue(who, spec):
    if who not in ("BEN", "LBEN") and not CAST.get(who, {}).get("is_ben") and is_blue(spec["top"]):   # is_ben: Ben himself with another skin (red face)
        raise ValueError(f"{who}: only Ben wears blue (top {spec['top']})")


def add(name, like, outfit=None, **wear):
    """A person of THIS film under his own name: K.add("PIKE", "X45:elder:m", outfit="cardigan", top="8a5a3a") in cast.py.
    Then "PIKE" works everywhere: speaker in lines.py, s.on("PIKE"), pairs, bubbles, QA, [voice.kokoro] PIKE = "bm_george"."""
    if name in CAST and CAST[name].get("group") != "film":
        raise ValueError(f"{name} is already a person of the library")
    s = {k: v for k, v in spec(like, outfit, **wear).items() if k != "_ch"}
    s.update(ch=name, label=name, group="film")
    _no_blue(name, s)
    CAST[name] = s
    return name


def crowd(n, seed=0, ages=("teen",), role=None, avoid=()):
    """n extras for one frame; no two share hair + top, nobody repeats. role = OUTFITS name for all (school uniform ...)."""
    out, seen, i = [], set(), seed * 97
    while len(out) < n:
        who = extra(i, age=ages[i % len(ages)], role=role)
        s = CAST[who]
        key = (s["hair"], s["hair_col"], s["skin"]) if role else (s["hair"], s["top"])
        if who not in avoid and (key not in seen or len(seen) > 60):
            seen.add(key)
            out.append(who)
        i += 1
    return out


def voice(who):
    """what the voice must sound like: gender and age follow the drawn person, so hair and voice always match."""
    s = CAST[who]
    return dict(gender=s["gender"], age=s["age"], kokoro=("am_" if s["male"] else "af_"))


HEIGHT = {k: M(s["body"]["height"]) for k, s in CAST.items()}


def height(who, scale=1.):
    return (HEIGHT.get(who) or M(CAST[who]["body"]["height"])) * scale


# owner 2026-12-21: eyes 20-25 % smaller than the first anime test
def eye_k(male):
    return (1.03, 1.02) if male else (1.05, 1.08)


@lru_cache(maxsize=512)
def _spec(who, outfit, wear):
    s = dict(CAST[who])
    if outfit:
        s.update(_outfit_spec(s, dict(outfit) if isinstance(outfit, tuple) else outfit))
    for k, v in wear:
        if k == "cape":
            if v in (True, False):
                s["cape_on"] = v
                if v and not s.get("cape"):
                    s["cape"] = dict(col="8a4a52", len=.44, clasp="ffd34a")
            else:
                s["cape"] = dict(s.get("cape") or dict(len=.44, clasp="ffd34a"), col=v)
                s["cape_on"] = True
        else:
            s[k] = v
    _no_blue(who, s)
    s["_ch"] = I.Ch(who, s["top"], pants=s.get("pants") or "2b2b41", shoes=s.get("shoes") or "ece9ea", hair=None, hair_col=s["hair_col"], head=s["skin"])
    return s


WEAR = ("cape", "glasses", "shades", "hat", "hat_col", "pack", "scarf", "headphones", "top", "pants", "shoes", "skirt")


def spec(who, outfit=None, **wear):
    """the resolved look (cached): spec("OMAR", "pyjama", hat="party")."""
    o = tuple(sorted(outfit.items())) if isinstance(outfit, dict) else outfit
    return _spec(who, o, tuple(sorted(wear.items())))


def ch_for(who, outfit=None, **wear):
    return spec(who, outfit, **wear)["_ch"]


# ------------------------------------------------------------------ small painters


def _f(p):
    """face turn as _face uses it for features that follow the face (sin·1.28 of the yaw)."""
    yaw = p.get("face_yaw", p.get("motion_yaw"))
    return clamp(math.sin(yaw) * 1.28, -1.23, 1.23) if yaw is not None else clamp(p.get("face", 0.), -1, 1)


def _fb(p):
    """body turn (torso details)."""
    return clamp(p.get("face", 0.) if p.get("motion_yaw") is None else math.sin(p["motion_yaw"]), -1, 1)


def _torso_units(p):
    """(cx, top, belt_y, bottom, half width) of the ifnlib hoodie in head units (R = .15 Hs)."""
    yaw = p.get("motion_yaw")
    width = 1. if yaw is None else .62 + .38 * abs(math.cos(yaw))
    k = 1 / .15
    cx = -p.get("head_x", 0.) * k
    return cx, .90, 2.88, 3.40, .112 * width * k


def _cover_front(c, ch, p, col=None):
    """repaint the hoodie front panel (drawstrings + pocket) in the top colour"""
    cx, top, by, bot, hw = _torso_units(p)
    c.new_path(); c.rectangle(cx - hw * .80, top + .04, hw * 1.60, bot - top - .30)
    c.set_source_rgb(*(col or ch.top)); c.fill()


def _stroke(c, pts, col, w, a=1.):
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.set_source_rgba(*col[:3], a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()


def _mq():
    return sys.modules.get("motionqa")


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


# ------------------------------------------------------------------ head geometry + hair


def _theta(p, back=False):
    """face rotation in radians, the same one ifnlib's eyes use (angle = f*.93 ± .35)."""
    if back:
        return math.pi
    yaw = p.get("face_yaw", p.get("motion_yaw"))
    f = clamp(math.sin(yaw) * 1.28, -1.23, 1.23) if yaw is not None else clamp(p.get("face", 0.), -1, 1)
    return f * .93


def _sph(lam, phi, r, th):
    cp = math.cos(phi)
    a = lam + th
    return (r * cp * math.sin(a), -r * math.sin(phi), r * cp * math.cos(a))


def _interp(pts, x):
    """piecewise linear over sorted (x, y) control points."""
    if x <= pts[0][0]:
        return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            u = (x - x0) / (x1 - x0)
            u = u * u * (3 - 2 * u)
            return y0 + (y1 - y0) * u
    return pts[-1][1]


def _rand(seed):
    return random.Random(seed)


def _hair_island(kind):
    """cap: (radius, hairline control points [(|λ|°, φ°)]); locks: list of dicts (kind spike / drape / hang / ball)."""
    locks = []
    if kind == "ben":
        cap = (1.07, [(0, 50), (30, 49), (60, 38), (90, 14), (120, -4), (150, -16), (180, -22)])
        rnd = _rand(7)
        # owner 2026-12-21: spikes ~20 % shorter and messier (uneven length, angle, width), less "cute"
        for ring, (phi, n, ln) in enumerate(((22, 12, .28), (48, 11, .30), (74, 6, .24))):
            for i in range(n):
                lam = -180 + (i + .5 * (ring % 2)) * 360 / n + rnd.uniform(-7, 7)
                if abs(lam) < 35 and phi < 60:
                    continue                                    # the front is the fringe
                locks.append(dict(k="spike", lam=lam, phi=phi + rnd.uniform(-7, 7), len=ln * rnd.uniform(.68, 1.22),
                                  w=.30 * rnd.uniform(.8, 1.15), up=rnd.uniform(.3, .65),
                                  curl=rnd.choice((1, -1)) * rnd.uniform(.15, .55)))
        for i, lam in enumerate((-56, -36, -16, 4, 24, 44, 60)):
            locks.append(dict(k="drape", lam=lam, phi=60, phi2=44 + (i % 3) * 2.5, w=.24,
                              curl=-.14 + .09 * ((i * 2) % 3), r=1.08, bulge=.04))
        for s in (-1, 1):
            locks.append(dict(k="drape", lam=s * 82, phi=30, phi2=6, w=.2, curl=-s * .12, r=1.07, bulge=.03))
        for lam in (150, 170, -170, -150):
            locks.append(dict(k="drape", lam=lam, phi=0, phi2=-30, w=.24, curl=.1, r=1.07, bulge=.03))
    elif kind == "rosie":
        cap = (1.06, [(0, 55), (40, 50), (80, 24), (110, 2), (180, -20)])
        for i, lam in enumerate((-60, -42, -24, -6, 12, 30, 48, 62)):
            locks.append(dict(k="drape", lam=lam, phi=62, phi2=42 + (i % 2) * 2, w=.2, curl=.06, r=1.07, bulge=.03))
        for s in (-1, 1):
            locks.append(dict(k="drape", lam=s * 72, phi=40, phi2=-2, w=.24, curl=-s * .05, r=1.07, bulge=.03))
            locks.append(dict(k="hang", lam=s * 96, phi=16, r=1.05, len=1.05, w=.30, wave=.05, out=.18, tie="e2455f"))
        for lam in range(130, 240, 25):
            locks.append(dict(k="drape", lam=lam, phi=10, phi2=-24, w=.3, curl=0, r=1.06, bulge=.02))
    elif kind == "omar":                                      # owner 2026-12-28: a boy's short cut: straight hairline, tight sides, higher flat top
        cap = (1.035, [(0, 57), (36, 54), (52, 40), (74, 24), (100, 8), (150, -8), (180, -12)])
        rnd = _rand(3)
        for phi, n, ln in ((60, 16, .20), (72, 12, .22), (84, 6, .22)):
            for i in range(n):
                lam = -180 + (i + .5 * (phi == 72)) * 360 / n
                if abs(lam) < 30 and phi < 70:
                    continue
                locks.append(dict(k="spike", lam=lam, phi=phi + rnd.uniform(-3, 3), len=ln * rnd.uniform(.9, 1.1), w=.26, up=.9, curl=.05))
        for lam in (-32, -16, 0, 16, 32):
            locks.append(dict(k="spike", lam=lam, phi=60, len=.19, w=.24, up=1., curl=.0))
    elif kind == "mia":
        cap = (1.12, [(0, 55), (40, 47), (80, 16), (110, -14), (180, -32)])
        rnd = _rand(11)
        for ring, (phi, n) in enumerate(((-6, 13), (18, 14), (42, 12), (66, 7), (86, 2))):
            for i in range(n):
                lam = -180 + (i + .5 * (ring % 2)) * 360 / n
                if abs(lam) < 40 and phi < 55:
                    continue
                locks.append(dict(k="spike", lam=lam, phi=phi + rnd.uniform(-5, 5), len=.24 * rnd.uniform(.8, 1.2),
                                  w=.30, up=.15, curl=(1.1 if i % 2 else -1.0) * rnd.uniform(.8, 1.2), r0=1.1))
        for i, lam in enumerate((-48, -27, -6, 15, 36)):
            locks.append(dict(k="drape", lam=lam, phi=62, phi2=47, w=.26, curl=.35 * (1 if i % 2 else -1), r=1.13,
                              bulge=.09))
        for s in (-1, 1):
            locks.append(dict(k="hang", lam=s * 88, phi=8, r=1.1, len=.62, w=.3, wave=.09, out=.12, curly=True))
    elif kind == "tank":
        cap = (1.025, [(0, 62), (40, 56), (80, 30), (110, 12), (180, -4)])
        for i in range(24):
            lam = -180 + i * 15
            locks.append(dict(k="spike", lam=lam, phi=(40 if abs(lam) > 50 else 62) + (i % 3) * 4, len=.05, w=.16,
                              up=.2, curl=.1))
    elif kind == "kai":
        cap = (1.08, [(0, 70), (30, 63), (70, 26), (110, 2), (180, -20)])
        rnd = _rand(5)
        for ring, (phi, n, ln) in enumerate(((-4, 12, .36), (22, 12, .32), (48, 8, .22))):
            for i in range(n):
                lam = -180 + (i + .5 * (ring % 2)) * 360 / n
                if abs(lam) < 45:
                    continue
                locks.append(dict(k="spike", lam=lam, phi=phi + rnd.uniform(-5, 5), len=ln * rnd.uniform(.8, 1.2),
                                  w=.24, up=-.35, curl=(.5 if i % 2 else -.45), wavy=True))
        for lam in (-20, 0, 20):
            locks.append(dict(k="spike", lam=lam, phi=78, len=.16, w=.14, up=.6, curl=.6, wavy=True))
        # beard + moustache: the SAME wavy white locks as the hair (owner, ninjavalley: hair and beard match)
        locks.append(dict(k="beardcap", lam=0))
        for i, lam in enumerate(range(-70, 71, 14)):
            locks.append(dict(k="hang", lam=lam, phi=-40, r=1.03, len=.22 + .58 * math.cos(D(lam)) ** 3, w=.24,
                              wave=.06, out=.05, wavy=True))
        for s in (-1, 1):
            locks.append(dict(k="drape", lam=s * 4, phi=-19, lam2=s * 32, phi2=-30, w=.11, curl=0, r=1.02, bulge=.03,
                              wavy=True))
    elif kind == "park":
        cap = (1.06, [(0, 56), (40, 50), (80, 22), (110, 0), (180, -18)])
        for i, lam in enumerate((-52, -36, -20, -4, 12, 28)):
            locks.append(dict(k="drape", lam=lam, phi=64, lam2=lam + 26, phi2=46 + i, w=.24, curl=0, r=1.08,
                              bulge=.05))
        for s in (-1, 1):
            locks.append(dict(k="drape", lam=s * 70, phi=36, phi2=-8, w=.09, curl=-s * .05, r=1.07, bulge=.03))
        locks.append(dict(k="ball", lam=180, phi=58, r=1.22, rad=.36))
    else:
        return None
    return dict(cap=cap, locks=locks)


def _dr(lam, phi, phi2, w=.24, curl=0., r=1.07, bulge=.03, **k):
    return dict(k="drape", lam=lam, phi=phi, phi2=phi2, w=w, curl=curl, r=r, bulge=bulge, **k)


def _hg(lam, phi, ln, w=.3, wave=.03, out=.08, r=1.05, **k):
    return dict(k="hang", lam=lam, phi=phi, len=ln, w=w, wave=wave, out=out, r=r, **k)


def _sp(lam, phi, ln, w=.24, up=.3, curl=.2, **k):
    return dict(k="spike", lam=lam, phi=phi, len=ln, w=w, up=up, curl=curl, **k)


def _hair_rank(kind):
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
        return None
    return dict(cap=cap, locks=lk, bald=kind == "teacher")


def _hair_new(kind):
    """hair added for the library's adults and extras."""
    rnd = random.Random(sum(map(ord, kind)))
    U = rnd.uniform
    lk = []
    if kind == "dadb":                                       # Ben's dad: short, soft side part, Ben's colour
        cap = (1.055, [(0, 60), (40, 53), (80, 26), (110, 5), (180, -14)])
        lk += [_dr(a, 76, 54 - abs(i - 2), .28, .1, lam2=a + 36, bulge=.08) for i, a in enumerate((-60, -42, -24, -6, 12))]
        lk += [_dr(s * 80, 34, 3, .18) for s in (-1, 1)] + [_dr(a, 6, -18, .3) for a in range(125, 250, 24)]
    elif kind == "slick":                                    # combed straight back, high forehead
        cap = (1.045, [(0, 66), (30, 60), (70, 32), (110, 6), (180, -16)])
        lk += [_dr(a, 63, 88, .24, 0., bulge=.07) for a in (-50, -30, -10, 10, 30, 50)] + [_dr(s * 80, 34, 0, .16) for s in (-1, 1)]
        lk += [_dr(a, 8, -20, .3) for a in range(125, 250, 24)]
    elif kind == "granny":                                   # soft white waves and a bun on top
        cap = (1.07, [(0, 57), (40, 50), (80, 20), (110, -2), (180, -20)])
        lk += [_dr(a, 68, 49, .28, .22 * (1 if i % 2 else -1), bulge=.07) for i, a in enumerate((-50, -32, -14, 6, 24, 42))]
        lk += [dict(k="ball", lam=s * 82, phi=p, r=1.06, rad=.16) for s in (-1, 1) for p in (4, 22)]
        lk += [dict(k="ball", lam=0, phi=90, r=1.24, rad=.36)] + [_dr(a, 6, -20, .3) for a in range(120, 250, 24)]
    elif kind == "crew":
        cap = (1.03, [(0, 60), (40, 55), (80, 28), (110, 8), (180, -8)])
        lk += [_sp(-180 + i * 18, 64 if abs(-180 + i * 18) < 60 else 44, .06, .2, .3, .1) for i in range(20)]
    elif kind == "flattop":
        cap = (1.03, [(0, 60), (40, 55), (80, 28), (110, 8), (180, -8)])
        lk += [_sp(a, 66 if abs(a) < 60 else 58, .22, .34, 1.6, .05) for a in range(-180, 180, 24)]
        lk += [_sp(a, 80, .20, .36, .6, .0) for a in range(-180, 180, 60)]
    elif kind == "curlytop":                                 # tight curls on top, short sides
        cap = (1.04, [(0, 58), (40, 53), (80, 28), (110, 8), (180, -8)])
        for phi, n in ((58, 12), (76, 6), (90, 1)):
            lk += [dict(k="ball", lam=-180 + i * 360 / n + U(-5, 5), phi=phi, r=1.13, rad=.20 * U(.9, 1.1)) for i in range(n)]
    elif kind == "spiky":
        cap = (1.05, [(0, 57), (40, 51), (80, 26), (110, 4), (180, -16)])
        for phi, n, ln in ((34, 10, .24), (56, 10, .34), (76, 6, .36)):
            lk += [_sp(-180 + (i + .5) * 360 / n + U(-6, 6), phi, ln * U(.8, 1.15), .30, .8, U(-.3, .3)) for i in range(n)
                   if phi > 50 or abs(-180 + (i + .5) * 360 / n) > 44]
        lk += [_dr(a, 64, 50 + (i % 2) * 3, .22, .12) for i, a in enumerate((-44, -22, 0, 22, 44))]
    elif kind == "longm":                                    # chin-length, middle part
        cap = (1.06, [(0, 60), (30, 54), (75, 22), (110, 0), (180, -22)])
        lk += [_dr(a, 78, 46, .28, 0., lam2=a * 2.4, bulge=.06) for a in (-26, -14, 14, 26)]
        for s in (-1, 1):
            lk += [_hg(s * 88, 18, .62, .28, .04, .08), _hg(s * 112, 12, .60, .34, .04, .08)]
        lk += [_hg(a, 4, .52, .40, .03, .06) for a in (140, 165, 190, 215)]
    elif kind == "puffs":                                    # two round puffs
        cap = (1.05, [(0, 56), (40, 51), (80, 24), (110, 2), (180, -16)])
        lk += [_dr(a, 66, 50, .22, .08) for a in (-44, -26, -8, 10, 28, 46)]
        lk += [dict(k="ball", lam=s * 70, phi=58, r=1.30, rad=.34) for s in (-1, 1)]
    elif kind == "wavybob":
        cap = (1.07, [(0, 57), (40, 50), (80, 20), (110, -4), (180, -24)])
        lk += [_dr(a, 70, 49, .28, 0., lam2=a - 22, bulge=.06) for a in (-20, -2, 16, 34, 50)]
        for s in (-1, 1):
            lk += [_hg(s * 82, 22, .66, .32, .07, .12, curly=True), _hg(s * 108, 14, .66, .38, .06, .12, curly=True)]
        lk += [_hg(a, 4, .58, .42, .05, .08) for a in (138, 162, 186, 210)]
    elif kind == "pixie":
        cap = (1.06, [(0, 56), (40, 50), (80, 22), (110, 2), (180, -18)])
        lk += [_dr(a, 72, 46 + (i % 2) * 3, .26, 0., lam2=a + 24, bulge=.05) for i, a in enumerate((-60, -42, -24, -6, 12, 30))]
        lk += [_dr(s * 78, 30, -6, .20, -s * .06) for s in (-1, 1)] + [_dr(a, 4, -28, .28) for a in range(115, 255, 20)]
    elif kind == "hijab":                                    # a headscarf: smooth cloth, no strands (see _draw_hair)
        cap = (1.09, [(0, 55), (30, 52), (52, 38), (66, 4), (72, -34), (90, -62), (180, -74)])
        lk += [_dr(a, 82, 57 - abs(a) * .12, .34, 0., lam2=a * 1.5, r=1.08) for a in (-34, -12, 12, 34)]
    else:
        return None
    return dict(cap=cap, locks=lk)


_MODELS = {}


def _model(kind):
    """hair by name; "<name>+beard" adds a short beard in the same colour (owner: hair and beard match)."""
    if kind not in _MODELS:
        base, _, extra_ = kind.partition("+")
        m = _hair_island(base) or _hair_rank(base) or _hair_new(base)
        if m is None:
            raise KeyError(f"no hair model {base!r}")
        hl = m["cap"][1]                                     # a spike must grow from the hair cap, never from bare skin
        m["locks"] = [lk for lk in m["locks"] if lk["k"] != "spike"
                      or lk["phi"] >= _interp(hl, abs(((lk["lam"] + 180) % 360) - 180)) - 2]
        if extra_ == "beard":
            m["locks"].append(dict(k="beardcap", lam=0))
            m["locks"] += [dict(k="hang", lam=lam, phi=-40, r=1.03, len=.14 + .16 * math.cos(D(lam)) ** 3, w=.24, wave=.03, out=.03)
                           for lam in range(-70, 71, 14)]
            m["locks"] += [dict(k="drape", lam=s * 4, phi=-19, lam2=s * 28, phi2=-28, w=.10, curl=0, r=1.02, bulge=.03) for s in (-1, 1)]
            m["locks"] += [_dr(s * 74, 14, -34, .20) for s in (-1, 1)]
        _MODELS[kind] = m
    return _MODELS[kind]


def _spine(lk, th):
    """3D spine points of a lock (head units) + width per point."""
    k = lk["k"]
    n = 12
    pts, ws = [], []
    if k == "spike":
        r0 = lk.get("r0", 1.04)
        lam, phi = D(lk["lam"]), D(lk["phi"])
        b = _sph(lam, phi, r0, th)
        rad = (b[0] / r0, b[1] / r0, b[2] / r0)
        up = lk.get("up", 0.)
        d = (rad[0], rad[1] - up, rad[2])
        dn = math.sqrt(sum(v * v for v in d))
        d = tuple(v / dn for v in d)
        tg = (math.cos(lam + th), 0., -math.sin(lam + th))           # along the latitude circle
        for i in range(n + 1):
            s = i / n
            ln = lk["len"]
            cv = lk["curl"] * ln * s * s
            wv = (.05 * math.sin(s * math.pi * 3) if lk.get("wavy") else 0.)
            pts.append(tuple(b[j] + d[j] * ln * s + tg[j] * (cv + wv) for j in range(3)))
            ws.append(lk["w"] * .5 * (1 - s) ** .85)
    elif k == "drape":
        lam, phi, phi2 = D(lk["lam"]), D(lk["phi"]), D(lk["phi2"])
        lam2 = D(lk.get("lam2", lk["lam"]))
        for i in range(n + 1):
            s = i / n
            la = lam + (lam2 - lam) * s + lk.get("curl", 0) * s * s
            if lk.get("wavy"):
                la += .05 * math.sin(s * math.pi * 3)
            pts.append(_sph(la, phi + (phi2 - phi) * s, lk.get("r", 1.07) + lk.get("bulge", 0) * math.sin(math.pi * s), th))
            ws.append(lk["w"] * .5 * (1 - s) ** .7 * (1 + .25 * math.sin(math.pi * s)))
    elif k == "hang":
        lam, phi = D(lk["lam"]), D(lk["phi"])
        b = _sph(lam, phi, lk.get("r", 1.05), th)
        ox, oz = math.sin(lam + th), math.cos(lam + th)
        for i in range(n + 1):
            s = i / n
            wave = lk.get("wave", 0) * math.sin(s * math.pi * (4 if lk.get("curly") else 2.5) + lk["lam"])
            out = lk.get("out", 0) * math.sin(min(1, s * 1.6) * math.pi / 2)
            pts.append((b[0] + ox * out + wave, b[1] + lk["len"] * s, b[2] + oz * out))
            ws.append(lk["w"] * .5 * (.75 + .45 * math.sin(math.pi * min(1, s * 1.3))) * (1 - s) ** .55)
    return pts, ws


def _ribbon(c, pts, ws):
    """tapered closed outline from a screen-space spine."""
    left, right = [], []
    n = len(pts)
    for i in range(n):
        a = pts[max(0, i - 1)]
        b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        dl = math.hypot(dx, dy) or 1e-6
        nx, ny = -dy / dl, dx / dl
        w = ws[i]
        left.append((pts[i][0] + nx * w, pts[i][1] + ny * w))
        right.append((pts[i][0] - nx * w, pts[i][1] - ny * w))
    poly = left + right[::-1]
    c.new_path()
    c.move_to(*poly[0])
    for i in range(1, len(poly) - 1):                               # smooth through midpoints
        mx, my = (poly[i][0] + poly[i + 1][0]) / 2, (poly[i][1] + poly[i + 1][1]) / 2
        c.curve_to(poly[i][0], poly[i][1], poly[i][0], poly[i][1], mx, my)
    c.line_to(*poly[-1])
    c.close_path()


def _elements(kind, th):
    """list of (layer z, sort key, draw_fn, tag) for every hair piece."""
    m = _model(kind)
    if not m:
        return []
    out = []
    rc, hl = m["cap"]
    nl, npf = 48, 7
    for i in range(0 if m.get("bald") else nl):
        l0 = -math.pi + i * math.tau / nl
        l1 = l0 + math.tau / nl
        lm = (l0 + l1) / 2
        p0 = D(_interp(hl, abs(math.degrees(l0)) if abs(math.degrees(l0)) <= 180 else 360 - abs(math.degrees(l0))))
        p1 = D(_interp(hl, abs(math.degrees(l1)) if abs(math.degrees(l1)) <= 180 else 360 - abs(math.degrees(l1))))
        for j in range(npf):
            a0, a1 = j / npf, (j + 1) / npf
            q = [_sph(l0, p0 + (math.pi / 2 - p0) * a0, rc, th), _sph(l1, p1 + (math.pi / 2 - p1) * a0, rc, th),
                 _sph(l1, p1 + (math.pi / 2 - p1) * a1, rc, th), _sph(l0, p0 + (math.pi / 2 - p0) * a1, rc, th)]
            z = sum(v[2] for v in q) / 4

            def fn(c, q=q):
                c.new_path()
                c.move_to(q[0][0], q[0][1])
                for v in q[1:]:
                    c.line_to(v[0], v[1])
                c.close_path()
            out.append((z, z - .6, fn, "cap"))
    for lk in m["locks"]:
        if lk["k"] == "ball":
            b = _sph(D(lk["lam"]), D(lk["phi"]), lk["r"], th)

            def fn(c, b=b, rad=lk["rad"]):
                c.new_path()
                c.arc(b[0], b[1], rad, 0, math.tau)
            out.append((b[2], b[2], fn, "lock"))
            continue
        if lk["k"] == "beardcap":
            for i in range(10):
                la0, la1 = D(-75 + i * 15), D(-60 + i * 15)
                q = [_sph(la0, D(-36), 1.03, th), _sph(la1, D(-36), 1.03, th), _sph(la1, D(-75), 1.03, th),
                     _sph(la0, D(-75), 1.03, th)]
                z = sum(v[2] for v in q) / 4

                def fn(c, q=q):
                    c.new_path()
                    c.move_to(q[0][0], q[0][1])
                    for v in q[1:]:
                        c.line_to(v[0], v[1])
                    c.close_path()
                out.append((z, z - .6, fn, "cap"))
            continue
        pts, ws = _spine(lk, th)
        z = pts[0][2] if lk["k"] != "spike" else max(pts[0][2], pts[-1][2] * .6)
        sp = [(v[0], v[1]) for v in pts]

        def fn(c, sp=sp, ws=ws):
            _ribbon(c, sp, ws)
        fn.spine = sp
        out.append((z, z, fn, "lock"))
        if lk.get("tie"):
            tb = pts[0]

            def tie(c, tb=tb, col=lk["tie"]):
                c.new_path()
                c.arc(tb[0], tb[1], .1, 0, math.tau)
            out.append((tb[2], tb[2] + .01, tie, "tie:" + lk["tie"]))
    return out


def _eye_zones(p):
    """(cx, cy, rx, ry) per visible eye INCLUDING the brow: the hair may never enter these."""
    vis, eyes = I.eye_geom(dict(p, emo="neutral"))              # zone from the neutral eye: no fringe bite on shock
    out = []
    for side, ex, ey, rx, ry, tilt in eyes:
        kx, ky = eye_k(p["_s"]["male"])
        RX, RY = rx * kx, ry * ky
        out.append((ex, ey - RY * .25, RX * 1.18, RY * 1.25 + .1))
    return out


def _draw_hair(c, p, layer, back=False):
    s = p["_s"]
    th = _theta(p, back)
    els = _elements(s["hair"], th)
    if not els:
        return
    sel = [e[1:] for e in els if (e[0] < 0) == (layer == "back")]
    if not sel:
        return
    sel.sort(key=lambda e: e[0])
    col = C(s["hair_col"])
    white_hair = sum(col) > 2.4
    ink = C("6f6a66") if white_hair else (INK)
    olw = .055
    shade = I.mix(col, C("8a8f9c"), .35) if white_hair else I.dark(col, .28)
    light = I.mix(col, WHITE, .10) if white_hair else I.mix(col, C("ffe9d6"), .30)
    c.save()
    if layer == "front" and not back:                             # safety: no hair inside the eye + brow zones
        c.new_path()
        c.rectangle(-4, -4, 8, 8)
        for (ex, ey, rx, ry) in _eye_zones(p):
            c.new_sub_path()
            c.save(); c.translate(ex, ey); c.scale(rx, ry); c.arc(0, 0, 1, 0, math.tau); c.restore()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.clip()
        c.set_fill_rule(cairo.FILL_RULE_WINDING)
    # pass 1: ink silhouette
    for z, fn, tag in sel:
        fn(c)
        c.set_source_rgb(*ink)
        c.set_line_width(olw * 2)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke()
    # pass 2: fills into a group (used as a mask for cel shade + highlight)
    c.push_group()
    for z, fn, tag in sel:
        fn(c)
        if tag.startswith("tie:"):
            c.set_source_rgb(*C(tag[4:]))
        else:
            c.set_source_rgb(*col)
        c.fill_preserve()
        c.set_line_width(.012)
        c.stroke()
    pat = c.pop_group()
    c.set_source(pat)
    c.paint()
    if True:
        # cel shadow: everything outside a circle offset toward the light (upper left)
        c.save()
        c.new_path()
        c.rectangle(-4, -4, 8, 8)
        c.new_sub_path()
        c.arc(-.22, -.30, 1.12, 0, math.tau)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.clip()
        c.set_source_rgba(*shade, .45 if white_hair else .85)
        c.mask(pat)
        c.restore()
        # angel-ring highlight: short tapered streaks along the lit crown (upper left)
        c.save()
        c.push_group()
        for i, (a0, a1, rr) in enumerate(((1.12, 1.22, .80), (1.25, 1.36, .82), (1.39, 1.47, .80), (1.50, 1.57, .78))):
            pts = [(math.cos(math.pi * (a0 + (a1 - a0) * u)) * rr - .04,
                    math.sin(math.pi * (a0 + (a1 - a0) * u)) * rr - .04) for u in (0, .25, .5, .75, 1)]
            _ribbon(c, pts, [.0, .028, .04, .028, .0])
            c.set_source_rgb(1, 1, 1); c.fill()
        streak = c.pop_group()
        c.push_group()
        c.set_source_rgba(*light, .8); c.mask(pat)
        lit = c.pop_group()
        c.set_source(lit); c.mask(streak)
        c.restore()
        # one strand line down the middle of each lock (same on hair and beard)
        scol = C("c4beb6") if white_hair else I.dark(col, .42)
        for z, fn, tag in sel:
            sp = getattr(fn, "spine", None)
            if sp:
                n = len(sp)
                seg = sp[int(n * .15):int(n * .8)]
                if len(seg) > 1:
                    c.new_path(); c.move_to(*seg[0])
                    for q in seg[1:]:
                        c.line_to(*q)
                    c.set_source_rgba(*scol, .6); c.set_line_width(.014); c.set_line_cap(cairo.LINE_CAP_ROUND)
                    c.stroke()
    c.restore()


# ------------------------------------------------------------------ anime head + face


def _head_path(c, male=False):
    """Unit head. Boys/men (owner 2026-12-21): the lower half is a soft superellipse (n 2.3) -> a slightly squarer
    jaw and chin; the jaw corners stand ~4 % outside the circle, the top half stays round (hair caps fit)."""
    c.new_path()
    if not male:
        c.arc(0, 0, 1, 0, math.tau)
        return
    n = 2.3 if male is True else float(male)            # a number = that person's own jaw (Omar: 3.0, squarer)
    for i in range(73):
        a = math.tau * i / 72
        ca, sa = math.cos(a), math.sin(a)
        if sa > 0:                                     # lower half (cairo y down)
            r = (abs(ca) ** n + abs(sa) ** n) ** (-1 / n)
            r = 1 + (r - 1) * min(1., sa * 2.2)        # blend in smoothly from the ears
        else:
            r = 1.
        (c.move_to if i == 0 else c.line_to)(r * ca, r * sa)
    c.close_path()


def _skin_ball(c, skin, male=False):
    _head_path(c, male)
    c.set_source_rgb(*skin)
    c.fill()
    c.save()
    _head_path(c, male)
    c.clip()
    c.new_path()
    c.rectangle(-2, -2, 4, 4)
    c.new_sub_path()
    c.arc(-.16, -.22, 1.04, 0, math.tau)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.set_source_rgb(*I.mix(skin, C("9a4f5a"), .17))
    c.fill()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.restore()
    _head_path(c, male)
    c.set_source_rgb(*I.mix(I.dark(skin, .55), INK, .4))
    c.set_line_width(.05)
    c.stroke()


def _bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u ** 3 * p0[i] + 3 * u * u * t * p1[i] + 3 * u * t * t * p2[i] + t ** 3 * p3[i] for i in range(2))


EMOS = set("neutral smile happy laugh laughcry blush sad shame cry shock surprise scared angry focused confident shout".split())


def check_emo(p):
    """filmkit's Scene calls this in films with [render] strict = true (all new ones). la_cast itself draws it as neutral (lastplace depends on that)."""
    if p.get("emo", "neutral") not in EMOS:
        raise ValueError(f"emo {p['emo']!r} does not exist (it would be drawn as neutral): {' '.join(sorted(EMOS))}")
    return p


def _emo_info(p):
    emo = p.get("emo", "neutral")
    fx = set(p.get("fx", ()) or ())
    e = dict(lid=0., slant=0., brow_up=0., brow_tilt=0., closed=False, white=False, ry=1., tears=False,
             look_down=False)
    if emo in ("happy", "laugh", "laughcry"):
        e["closed"] = True
    if emo in ("shock", "scared") or "shockwhite" in fx:
        e.update(brow_up=.08, ry=1.06)
        if emo == "scared":
            e["brow_tilt"] = -.10
    if "shockwhite" in fx:
        e["white"] = True
    if emo == "angry":
        e.update(lid=.30, slant=.22, brow_tilt=.13, brow_up=-.03)
    if emo in ("sad", "shame"):
        e.update(lid=.18, slant=-.16, brow_tilt=-.12)
    if emo == "cry":
        e.update(lid=.14, slant=-.18, brow_tilt=-.14, tears=True)
    if emo == "focused":
        e.update(lid=.30, slant=.06, brow_tilt=.07)
    if emo == "surprise":                                   # mild: raised brows, open eyes ("shock" = white eyes)
        e.update(brow_up=.085, ry=1.07, brow_tilt=-.03)
    if emo == "confident":
        e.update(lid=.40, slant=0., brow_tilt=.02)
    if emo == "blush":
        e.update(brow_tilt=-.06)
    if emo == "laughcry":
        e["tears"] = True
    return emo, fx, e


def _anime_face(c, p, t):
    s, who = p["_s"], p["_who"]
    skin = C(s["skin"])
    iris_col = C(s["iris"])
    genius = clamp(p.get("genius", 0.))
    if genius > 0:
        iris_col = I.mix(iris_col, C("39d6ff"), genius)
    hair_col = C(s.get("brow_col") or s["hair_col"])
    emo, fx, e = _emo_info(p)
    openness = 1 - clamp(p.get("blink", 0.))
    look_x, look_y = (clamp(v, -1., 1.) for v in p.get("look", (0., 0.)))
    th = _theta(p)
    f = th / .93
    vis, eyes = I.eye_geom(p)
    if vis <= .01:
        return
    I.LAST_EYES[:] = [(q[0], *c.user_to_device(q[1], q[2]), abs(c.user_to_device_distance(q[3], 0)[0]) + 1e-6) for q in eyes]
    c.save()
    c.new_path(); c.arc(0, 0, .985, 0, math.tau); c.clip()           # features never poke out of the head outline
    if vis < 1:
        c.push_group()
    MQ = _mq()
    ink = INK
    male = s["male"]
    kx, ky = eye_k(male)
    lw_skin = I.mix(I.dark(skin, .55), INK, .4)
    for side, ex, ey, rx, ry, tilt in eyes:
        RX = rx * kx
        RY = (ry if emo not in ("shock", "scared") else ry / 1.226) * e["ry"] * ky   # eye_geom's shock eye is 1.226x taller

        def P(u, v, op=1.):
            v = .55 + (v - .55) * op
            x, y = side * u * RX, v * RY
            ct, st = math.cos(tilt), math.sin(tilt)
            return (ex + x * ct - y * st, ey + x * st + y * ct)

        # cheeks
        blushing = emo == "blush" or "blush" in fx
        k_bl = (.20 if blushing else .06) if male else (.62 if blushing else .30)   # boys: no / very faint blush
        c.save(); c.translate(*P(.25, 1.55)); c.scale(RX * .78, .085)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
        g.add_color_stop_rgba(0, .96, .45, .56, k_bl); g.add_color_stop_rgba(1, .96, .45, .56, 0)
        c.arc(0, 0, 1, 0, math.tau); c.set_source(g); c.fill(); c.restore()
        if blushing and not male:
            for j in range(3):
                x0, y0 = P(-.25 + .34 * j, 1.45)
                _stroke(c, [(x0 + .03 * side, y0 - .045), (x0 - .03 * side, y0 + .045)], C("c8405c"), .022)
        # brows
        bcol = I.dark(hair_col, .15) if sum(hair_col) < 2.4 else C("ece8e2")
        bout = C("8d8780") if sum(hair_col) >= 2.4 else None
        if male:     # owner 2026-12-21: thicker, straighter, lower brows on boys and men
            by = ey - RY * 1.0 - .075 - e["brow_up"]
            inner = (ex - side * RX * .84, by + e["brow_tilt"] * 1.1)
            outer = (ex + side * RX * .92, by - .01 - e["brow_tilt"] * .35)
            mid = ((inner[0] + outer[0]) / 2, min(inner[1], outer[1]) - .018)
            bk = s.get("brow_k", 1.)
            _taper(c, inner, mid, outer, .088 * bk, .05 * bk, bcol, bout)
        else:
            by = ey - RY * 1.0 - .12 - e["brow_up"]
            inner = (ex - side * RX * .78, by + e["brow_tilt"])
            outer = (ex + side * RX * .86, by - .02 - e["brow_tilt"] * .35)
            mid = ((inner[0] + outer[0]) / 2, min(inner[1], outer[1]) - .05)
            _taper(c, inner, mid, outer, .052, .018, bcol, bout)
        if openness < .15 or e["closed"]:
            # closed: happy ∩ arcs, or a blink line on the lid
            if e["closed"]:
                a, b, cc, d = P(-1, .5), P(-.55, -.25), P(.55, -.25), P(1.02, .45)
            else:
                a, b, cc, d = P(-1, .45), P(-.5, .7), P(.5, .7), P(1.02, .4)
            c.new_path(); c.move_to(*a); c.curve_to(*b, *cc, *d)
            c.set_source_rgb(*ink); c.set_line_width(.06); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            _stroke(c, [d, (d[0] + side * .07, d[1] - .06)], ink, .04)
            if e["tears"]:
                for n_ in (0, 1):
                    I.ell(c, ex + side * (RX * .9 + n_ * .03), ey + RY * .6 + n_ * .14, .035 - n_ * .01, .07 - n_ * .02)
                    c.set_source_rgba(.61, .82, .98, .92); c.fill()
            if MQ is not None and hasattr(MQ, "lid"):
                MQ.lid(c, who, side, (ex, ey), I.LAST_EYES)
            continue
        op = openness
        I0, I1, I2, O = P(-1, .18, op), P(-.80, -.80, op), P(.38, -1.08, op), P(1.02, -.40, op)
        B1, B2, B, B3, B4 = P(1.04, .45, op), P(.55, 1.0, op), P(0, 1.0, op), P(-.55, 1.0, op), P(-1.0, .72, op)

        def eye_path():
            c.new_path(); c.move_to(*I0); c.curve_to(*I1, *I2, *O); c.curve_to(*B1, *B2, *B)
            c.curve_to(*B3, *B4, *I0); c.close_path()
        eye_path()
        c.set_source_rgb(*C("fbfbff")); c.fill()
        c.save(); eye_path(); c.clip()
        px = ex + look_x * RX * .33
        py = ey + RY * (.12 + look_y * .25 + (.18 if e["look_down"] else 0))
        if e["white"]:
            I.ell(c, px, py, .045, .05); c.set_source_rgb(*ink); c.fill()
        else:
            irx, iry = RX * (.60 if emo not in ("shock", "scared") else .46), RY * (.80 if emo not in ("shock", "scared") else .58)
            g = cairo.LinearGradient(0, py - iry, 0, py + iry)
            g.add_color_stop_rgb(0, *I.dark(iris_col, .62)); g.add_color_stop_rgb(.45, *iris_col)
            g.add_color_stop_rgb(1, *I.mix(iris_col, WHITE, .45))
            I.ell(c, px, py, irx, iry); c.set_source(g); c.fill_preserve()
            c.set_source_rgb(*I.dark(iris_col, .65)); c.set_line_width(.022); c.stroke()
            I.ell(c, px, py + .02 * RY, irx * .44, iry * .48); c.set_source_rgb(*C("1c1318")); c.fill()
            if genius > 0:
                I.ell(c, px, py, irx * .95, iry * .95)
                c.set_source_rgba(.6, .95, 1., .35 * genius); c.set_line_width(.03); c.stroke()
            sp = "sparkle" in fx
            hx, hy = px - irx * .42, py - iry * .42
            if sp:
                _star(c, hx, hy, irx * .62, WHITE)
                _star(c, px + irx * .38, py + iry * .40, irx * .30, WHITE)
            else:
                I.ell(c, hx, hy, irx * .36, iry * .27); c.set_source_rgb(1, 1, 1); c.fill()
                I.ell(c, px + irx * .38, py + iry * .42, irx * .15, iry * .11); c.set_source_rgb(1, 1, 1); c.fill()
        # upper-lid shadow on the eye white
        g = cairo.LinearGradient(0, ey - RY * op, 0, ey - RY * .2 * op)
        g.add_color_stop_rgba(0, *I.dark(skin, .45), .45); g.add_color_stop_rgba(1, *I.dark(skin, .45), 0)
        c.rectangle(ex - 2 * RX, ey - 2 * RY, 4 * RX, 4 * RY); c.set_source(g); c.fill()
        # lowered lid (angry / sad / focused): skin fills the eye above the lid line, a lash line on it
        lid_line = None
        if e["lid"] > 0:
            yi = -1.0 + 2 * e["lid"] + e["slant"]
            yo = -1.0 + 2 * e["lid"] - e["slant"]
            a, b = P(-1.3, yi, op), P(1.3, yo, op)
            c.new_path(); c.move_to(*a); c.line_to(*b); c.line_to(b[0], b[1] - 3); c.line_to(a[0], a[1] - 3); c.close_path()
            c.set_source_rgb(*I.mix(skin, C("9a4f5a"), .08)); c.fill()
            lid_line = (a, b)
        c.restore()
        if lid_line:
            c.save(); eye_path(); c.clip()
            _stroke(c, list(lid_line), ink, .075)
            c.restore()
        # upper lash: thick tapered band along the top curve + outer wing
        top = [_bez(I0, I1, I2, O, i / 16) for i in range(17)]
        up_side, low_side = [], []
        for i, q in enumerate(top):
            a = top[max(0, i - 1)]; b = top[min(16, i + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]; dl = math.hypot(dx, dy) or 1e-6
            nx, ny = dy / dl, -dx / dl
            if ny > 0:
                nx, ny = -nx, -ny
            w = (.020 + .010 * (i / 16)) if male else (.012 + .034 * (i / 16) ** 1.3)   # no thick lash on boys
            up_side.append((q[0] + nx * w, q[1] + ny * w))
            low_side.append((q[0] - nx * .012, q[1] - ny * .012))
        wing = (O[0] + side * .045 * math.cos(tilt), O[1] - .035)      # girls: a small flick only, boys: none
        c.new_path(); c.move_to(*low_side[0])
        for q in up_side:
            c.line_to(*q)
        if not male:
            c.line_to(*wing)
        c.line_to(*low_side[-1])
        for q in low_side[::-1]:
            c.line_to(*q)
        c.close_path(); c.set_source_rgb(*ink); c.fill()
        # lower lash: outer half only
        low = [_bez(O, B1, B2, B, i / 10) for i in range(6)]
        c.new_path(); c.move_to(*low[0])
        for q in low[1:]:
            c.line_to(*q)
        c.set_source_rgba(*ink, .55 if male else .85); c.set_line_width(.018 if male else .022)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if e["tears"] and emo == "cry":
            tx, ty = P(.1, 1.05, op)
            end = ty + .30 + .04 * math.sin(math.tau * (2.2 * t + side * .17))
            c.new_path(); c.move_to(tx, ty); c.curve_to(tx + .02 * side, ty + .1, tx, end - .06, tx + .03 * side, end)
            c.set_source_rgba(.49, .76, .99, .92); c.set_line_width(.05); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if MQ is not None and hasattr(MQ, "lid"):
            MQ.lid(c, who, side, (ex, ey), I.LAST_EYES)
    # nose + mouth
    mx, my = math.sin(f * 1.11) * .85, .47
    squash = 1 - .32 * abs(f)
    if abs(th) < 1.05:
        nx = mx * .9
        _stroke(c, [(nx + .01 * math.copysign(1, f or 1), .20), (nx - .025 * math.copysign(1, f or 1), .28)],
                  I.dark(skin, .38), .024)
    mo = clamp(p.get("mouth", 0.))
    laughing = emo in ("laugh", "laughcry") or (emo == "happy" and mo > 0)
    c.save(); c.translate(mx, my); c.rotate(f * -.12)
    c.scale(squash * (.80 if male else 1.), .82 if male else 1.)     # boys: smaller, flatter mouth
    if laughing or emo in ("shock", "scared", "cry") or mo > .05:
        if laughing:
            w, h = .17, .10 + .08 * max(mo, .6)
        elif emo in ("shock", "scared"):
            w, h = .075 + .02 * mo, .10 + .05 * mo
        elif emo == "cry":
            w, h = .12, .09 + .04 * mo
        else:
            w, h = .07 + .05 * mo, .035 + .12 * mo
            if emo in ("smile", "blush"):
                w += .03
        c.new_path()
        if emo in ("shock", "scared"):
            c.save(); c.scale(w, h); c.arc(0, 0, 1, 0, math.tau); c.restore()
        else:
            c.move_to(-w, -.02)
            c.curve_to(-w * .4, -.04 + (.02 if laughing else 0), w * .4, -.04 + (.02 if laughing else 0), w, -.02)
            c.curve_to(w * .9, h * 1.25, -w * .9, h * 1.25, -w, -.02)
            c.close_path()
        c.set_source_rgb(*C("76202f")); c.fill_preserve()
        c.save(); c.clip()
        I.ell(c, 0, h * .95, w * .7, h * .5); c.set_source_rgb(*C("ea7286")); c.fill()
        c.restore()
        c.new_path()
        if emo in ("shock", "scared"):
            c.save(); c.scale(w, h); c.arc(0, 0, 1, 0, math.tau); c.restore()
        else:
            c.move_to(-w, -.02)
            c.curve_to(-w * .4, -.04 + (.02 if laughing else 0), w * .4, -.04 + (.02 if laughing else 0), w, -.02)
            c.curve_to(w * .9, h * 1.25, -w * .9, h * 1.25, -w, -.02)
            c.close_path()
        c.set_source_rgb(*ink); c.set_line_width(.022); c.stroke()
    else:
        w = {"smile": .12, "blush": .09, "neutral": .075, "sad": .085, "angry": .08, "focused": .07,
             "confident": .11, "shame": .07}.get(emo, .08)
        bend = {"smile": .06, "blush": .04, "neutral": .012, "sad": -.04, "angry": -.03, "focused": 0.,
                "confident": .035, "shame": -.02}.get(emo, .02) * (.6 if male else 1.)
        c.new_path(); c.move_to(-w, -bend * .4)
        if emo == "confident":
            c.curve_to(-w * .3, bend * .5, w * .4, bend * .8, w, -bend * .9)
        else:
            c.curve_to(-w * .35, bend, w * .35, bend, w, -bend * .4)
        c.set_source_rgb(*ink); c.set_line_width(.028); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()
    if vis < 1:
        c.pop_group_to_source(); c.paint_with_alpha(vis)
    c.restore()


def _taper(c, a, m, b, w0, w1, col, outline=None):
    pts = []
    for i in range(13):
        t = i / 12
        u = 1 - t
        pts.append((u * u * a[0] + 2 * u * t * m[0] + t * t * b[0], u * u * a[1] + 2 * u * t * m[1] + t * t * b[1]))
    ws = [(w0 + (w1 - w0) * (i / 12)) / 2 for i in range(13)]
    _ribbon(c, pts, ws)
    if outline:
        c.set_source_rgb(*outline); c.set_line_width(.02); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


def _star(c, x, y, r, col, a=1.):
    c.new_path()
    for i in range(8):
        ang = i * math.pi / 4 - math.pi / 2
        rr = r if i % 2 == 0 else r * .28
        c.line_to(x + math.cos(ang) * rr, y + math.sin(ang) * rr)
    c.close_path()
    c.set_source_rgba(*col, a); c.fill()


def _glasses(c, p, dark=False):
    vis, eyes = I.eye_geom(p)
    if vis <= .01 or not eyes:
        return
    th = _theta(p)
    frame = C("2b2b30")
    lens = []
    for side, ex, ey, rx, ry, tilt in eyes:
        RX, RY = rx * 1.08, ry * 1.08
        w, h = RX * 1.22 + .05, RY * 1.0 + .06
        lens.append((side, ex, ey + RY * .12, w, h))
        I.rrect(c, ex - w, ey + RY * .12 - h, 2 * w, 2 * h, min(w, h) * .45)
        c.set_source_rgba(*((.10, .09, .12, .94) if dark else (1, 1, 1, .14))); c.fill_preserve()
        c.set_source_rgb(*frame); c.set_line_width(.05); c.stroke()
        _stroke(c, [(ex - w * .5, ey - h * .25), (ex - w * .1, ey - h * .65)], WHITE, .03, .5)
    if len(lens) == 2:
        a, b = sorted(lens, key=lambda q: q[1])
        _stroke(c, [(a[1] + a[3], a[2] - a[4] * .3), (b[1] - b[3], b[2] - b[4] * .3)], frame, .045)
    for side, ex, ey, w, h in lens:
        ear = side * math.pi / 2 + th
        if math.cos(ear) > -.05:
            exr = .97 * math.sin(ear)
            x0 = ex + (w if exr > ex else -w)
            if abs(exr - x0) > .05:
                _stroke(c, [(x0, ey - h * .3), (exr, ey - h * .15)], frame, .04)


def _marks_base(c, p):
    """expression extras around the head (never on the eyes)."""
    emo, fx, e = _emo_info(p)
    th = _theta(p)
    sd = -1 if th > .15 else 1
    if "sweat" in fx:
        x, y = sd * .86, -.56
        c.new_path(); c.move_to(x, y - .26)
        c.curve_to(x + .05, y - .12, x + .13, y - .02, x + .12, y + .06)
        c.curve_to(x + .11, y + .17, x - .11, y + .17, x - .12, y + .06)
        c.curve_to(x - .13, y - .02, x - .05, y - .12, x, y - .26)
        c.close_path()
        c.set_source_rgb(*C("a9ddff")); c.fill_preserve()
        c.set_source_rgb(*C("3f7fc0")); c.set_line_width(.025); c.stroke()
        I.ell(c, x - .04, y + .04, .025, .045); c.set_source_rgb(1, 1, 1); c.fill()
    if emo in ("shock", "scared") or "shockwhite" in fx:
        for k in range(3):                             # emanata beside the head, never straight up (read as antenna)
            a = math.pi * (1.30 - .10 * k) if sd < 0 else math.pi * (1.70 + .10 * k)
            _stroke(c, [(math.cos(a) * 1.50, math.sin(a) * 1.50), (math.cos(a) * 1.74, math.sin(a) * 1.74)],
                      INK, .05)
    if "sparkle" in fx:
        for (x, y, r) in ((-1.28, -.62, .13), (1.30, -.42, .10), (1.18, -1.0, .07)):
            _star(c, x, y, r, C("fff3a6"))
            _star(c, x, y, r * .5, WHITE)


def _lobes(c, p, th, t):
    """Omar's ears with glowing lobes (glow 0..1, off by default). They sit at +-90 deg on the head ball, level with the nose."""
    g = clamp(p.get("glow", 0.))
    skin = C(p["_s"]["skin"])
    for s in (-1, 1):
        a = s * math.pi / 2 + th
        z = math.cos(a)
        if z < -.42:
            continue
        x = math.sin(a) * 1.02
        sq = .55 + .45 * abs(z)
        I.ell(c, x, .06, .13 * sq + .02, .20); _rgb(c, skin); c.fill_preserve()
        _rgb(c, I.mix(I.dark(skin, .55), INK, .4)); c.set_line_width(.045); c.stroke()
        if g <= .02:                                       # owner 2026-12-28: a separate lobe reads as an EARRING -> one plain ear
            q = -1 if x < 0 else 1
            _stroke(c, [(x + q * .035 * sq, -.05), (x - q * .02 * sq, .02), (x + q * .01 * sq, .12)], I.dark(skin, .42), .03)
            continue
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


def _marks(c, p, t):
    """everything on the skin / around the head: sweat, sparkles, red nose, headbands, puffed cheeks, soot."""
    _marks_base(c, p)
    who = p["_who"]
    th = _theta(p)
    s = p["_s"]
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
            q = _sph(D(-84 + i * 7), D(70 - abs(i - 12) * 3.4), 1.12, th)
            (c.move_to if i == 0 else c.line_to)(q[0], q[1])
        _rgb(c, "a83a32"); c.set_line_width(.085); c.stroke()
        for sd in (-1, 1):
            x0, y0, z0 = _sph(D(sd * 30), D(64), 1.10, th)
            if z0 > -.5:
                c.save(); c.translate(x0, y0); c.scale(sd if abs(th) < .9 else math.copysign(1, x0 or 1), 1)
                c.new_path(); c.move_to(-.11, .06); c.curve_to(-.08, -.22, .06, -.36, .26, -.36)
                c.curve_to(.16, -.24, .13, -.10, .13, .05); c.close_path()
                _rgb(c, "cbb08a"); c.fill_preserve(); _rgb(c, "5a4630"); c.set_line_width(.04); c.stroke()
                for q in (.0, -.11, -.21):
                    _line(c, [(-.07 - q * .4, q), (.10 - q * .25, q - .02)], "8f7550", .022)
                c.restore()
    if who == "JUNE":                                         # strawberry hair clip
        x, y, z = _sph(D(58), D(46), 1.26, th)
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
            q = _sph(D(sd * 40), D(-27), .98, th)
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
            q = _sph(D(lam), D(phi), 1., th)
            if q[2] > 0:
                for j in range(3):
                    I.ell(c, q[0] + (j - 1) * rx * .45, q[1] + ((j % 2) - .5) * ry * .5, rx * (.75 - .1 * j), ry * (.9 - .1 * j))
                    c.set_source_rgba(.16, .13, .14, .42 * k); c.fill()
        c.restore()
        for j in range(3):                                    # smoke curls off the hair
            u = (t * .55 + j / 3) % 1
            x, y = (j - 1) * .45 + .10 * math.sin(u * 6 + j), -1.25 - u * .75
            I.ell(c, x, y, .10 + .14 * u, .08 + .11 * u); c.set_source_rgba(.45, .43, .45, .45 * k * (1 - u)); c.fill()


# ------------------------------------------------------------------ garments


def jacket_front(c, ch, p, shirt="e9e2d4"):
    """Dad: open brown jacket over a cream T-shirt: shirt strip, lapel collar, zip edges, chest pocket."""
    cx, top, by, bot, hw = _torso_units(p)
    f = _fb(p)
    _cover_front(c, ch, p)
    vx = cx + f * hw * .35
    c.new_path(); c.move_to(vx - .30, top + .02); c.line_to(vx + .30, top + .02); c.line_to(vx + .24, bot - .30)
    c.line_to(vx - .24, bot - .30); c.close_path(); I.fill_line(c, C(shirt), .025, C("a89c88"))
    for sd in (-1, 1):                                        # lapels
        c.new_path(); c.move_to(vx + sd * .30, top + .02); c.line_to(vx + sd * .62, top + .05)
        c.line_to(vx + sd * .30, top + .95); c.close_path(); I.fill_line(c, I.dark(ch.top, .12), .025, I.dark(ch.top, .45))
        _stroke(c, [(vx + sd * .26, top + .9), (vx + sd * .24, bot - .32)], I.dark(ch.top, .4), .03)
    I.rrect(c, vx - .78 - f * .1, top + .75, .34, .26, .04); c.set_source_rgba(*I.dark(ch.top, .3), .5); c.fill()


def suit_front(c, ch, p, tie="1a1a1e", bow_tie=True):
    """Host: silver suit with white shirt V and black bow tie; anchor: shirt + tie."""
    cx, top, by, bot, hw = _torso_units(p)
    f = _fb(p)
    _cover_front(c, ch, p)
    vx = cx + f * .2
    c.new_path(); c.move_to(vx - .42, top + .02); c.line_to(vx + .42, top + .02); c.line_to(vx, top + .95); c.close_path()
    I.fill_line(c, C("f4f4f6"), .025, C("8a8a94"))
    if bow_tie:
        for sd in (-1, 1):
            c.new_path(); c.move_to(vx, top + .16); c.line_to(vx + sd * .22, top + .06); c.line_to(vx + sd * .22, top + .28)
            c.close_path(); I.fill_line(c, C(tie), .02, C("000000"))
        I.ell(c, vx, top + .17, .06, .06); c.set_source_rgb(*C(tie)); c.fill()
    else:
        c.new_path(); c.move_to(vx - .07, top + .10); c.line_to(vx + .07, top + .10); c.line_to(vx + .10, top + .80)
        c.line_to(vx, top + .92); c.line_to(vx - .10, top + .80); c.close_path(); I.fill_line(c, C(tie), .02, I.dark(C(tie), .5))
    for sd in (-1, 1):
        _stroke(c, [(vx + sd * .45, top + .02), (vx + sd * .05, top + 1.0)], I.dark(ch.top, .35), .03)
    if ch.name == "HOST":                                     # glittery sheen on the silver suit
        for i, (u, v) in enumerate(((-.6, 1.4), (.55, 1.8), (-.35, 2.3), (.7, 2.6), (-.7, 2.0))):
            I.ell(c, cx + u * hw, v, .04, .04); c.set_source_rgba(1, 1, 1, .8); c.fill()


def tracksuit(c, ch, p):
    """Coach: zip line, white collar stripe, whistle on a red cord."""
    cx, top, by, bot, hw = _torso_units(p)
    f = _fb(p)
    _cover_front(c, ch, p)
    vx = cx + f * .2
    _stroke(c, [(vx, top + .05), (vx, bot - .32)], C("8a8e96"), .035)
    _stroke(c, [(cx - hw * .7, top + .12), (cx + hw * .7, top + .12)], C("f2f2f2"), .05)
    wx, wy = vx + .18, top + 1.05
    _stroke(c, [(vx - .3, top + .05), (wx, wy - .1), (vx + .35, top + .05)], C("c23b33"), .035)
    I.rrect(c, wx - .14, wy - .08, .30, .18, .06); I.fill_line(c, C("c9ccd2"), .02, C("5a5e66"))


def cardigan(c, ch, p):
    """Mrs. Kim: camel cardigan buttons + a short pearl necklace."""
    cx, top, by, bot, hw = _torso_units(p)
    f = _fb(p)
    _cover_front(c, ch, p)
    vx = cx + f * .2
    c.new_path(); c.move_to(vx - .34, top + .02); c.line_to(vx + .34, top + .02); c.line_to(vx, top + .75); c.close_path()
    I.fill_line(c, C("efe8e0"), .02, C("9a9088"))
    _stroke(c, [(vx, top + .75), (vx, bot - .32)], I.dark(ch.top, .35), .03)
    for k in range(4):
        I.ell(c, vx + .06, top + .95 + k * .38, .04, .04); c.set_source_rgb(*I.dark(ch.top, .45)); c.fill()
    for i in range(9):
        u = -1 + i / 4
        I.ell(c, vx + u * .3, top + .12 + .16 * (1 - u * u), .045, .045); I.fill_line(c, C("fbf7f0"), .01, C("b8b0a6"))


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
    col = C(col) if isinstance(col, str) else col
    pts = [(-v * 1.02, y0 - .03), (v * 1.02, y0 - .03), (v * k + sway + .012, y1), (-v * k + sway - .012, y1)]
    _poly(c, pts, col)
    _line(c, [(pts[0][0], y0 - .005), pts[3], pts[2], (pts[1][0], y0 - .005)], I.dark(col, .5), .005)
    for u in (-.5, 0., .5):
        _line(c, [(u * v, y0 + .01), (u * v * k + sway, y1 - .008)], I.dark(col, .22), .004, .8)
    if split is not None:
        mid = f * v * .6
        _poly(c, [(mid - .012, y0 - .02), (mid + .012, y0 - .02), (mid + sway + .05, y1 + .003), (mid + sway - .05, y1 + .003)],
              split)


def _costume(c, ch, p, b, f, w, v, top, bot):
    s = p["_s"]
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
        if kind == "coat":
            _hem(c, I.dark(ch.top, .06), v, w, bot, bot + .22, f, sway)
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
        if s.get("badge"):
            I.ell(c, *P(-.62, .34), .026, .026); _rgb(c, "ffcf3f"); c.fill_preserve(); _rgb(c, "8a6a10"); c.set_line_width(.003); c.stroke()
            c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(.030)
            e = c.text_extents("#1"); q = P(-.62, .34); c.move_to(q[0] - e.x_advance / 2, q[1] + .011); _rgb(c, "7a1a1a"); c.show_text("#1")
    elif kind == "cardigan":
        _poly(c, [P(-.30, 0), P(.30, 0), P(.20, 1.1), P(-.20, 1.1)], "fff6e6")
        for sd in (-1, 1):
            _line(c, [P(sd * .30, 0), P(sd * .20, 1.1)], I.dark(ch.top, .28), .010)
        if s.get("pin"):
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
        if s.get("bell"):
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
        _star(c, x, y, .07, C("ffe27a")); I.ell(c, x, y, .026, .026); _rgb(c, "ffe27a"); c.fill()
    elif kind == "school":                                    # Academy PE top: one chest band + a small H badge
        c.rectangle(-1, top + h * .40, 2, h * .13); _rgb(c, I.mix(ch.top, WHITE, .55)); c.fill()
        _line(c, [(-.4, bot - .02), (.4, bot - .02)], I.dark(ch.top, .25), .008)
        x, y = P(-.52, .24)
        I.rrect(c, x - .018, y - .02, .036, .04, .006); _rgb(c, "f0c84a"); c.fill()
    else:
        _costume_more(c, ch, s, kind, P, mid, h, w, v, top, bot)
    if p.get("_has_cape"):         # cape yoke over the shoulders + clasp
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


def _costume_more(c, ch, s, kind, P, mid, h, w, v, top, bot):
    """costumes from island (jersey, castaway, cardigan_pearl), loser (jacket, track, suit) and the library's own."""
    dk, lt = I.dark(ch.top, .45), I.mix(ch.top, WHITE, .55)
    if kind == "jersey":                                     # V collar, shoulder stripes, number
        _stroke(c, [(mid - .05, top + .005), (mid, top + .05), (mid + .05, top + .005)], WHITE, .012)
        for sd in (-1, 1):
            _stroke(c, [(sd * w * .78, top + .03), (sd * w * .98, top + .11)], WHITE, .016)
        num = str(s.get("number", 1))
        c.select_font_face("DejaVu Sans", 0, 1)
        c.set_font_size(.16)
        ext = c.text_extents(num)
        c.move_to(mid - ext.x_advance / 2, top + .23)
        c.text_path(num)
        c.set_source_rgb(*WHITE); c.fill_preserve()
        c.set_source_rgb(*dk); c.set_line_width(.004); c.stroke()
    elif kind == "castaway":                                 # patches, frayed hem, rope belt
        for (u, vv, pw, ph, col) in ((-.55, .35, .05, .05, "8e7448"), (.42, .62, .045, .04, "a58f6a")):
            I.rrect(c, mid + u * w, top + vv * h, pw, ph, .008)
            I.fill_line(c, C(col), .003, I.dark(C(col), .35))
            for j in range(3):
                x0 = mid + u * w + .008 + j * pw / 3
                _stroke(c, [(x0, top + vv * h - .004), (x0, top + vv * h + .006)], INK, .003)
        for j in range(9):
            x0 = -v + j * 2 * v / 8
            _poly(c, [(x0 - .02, bot + .01), (x0, bot - .028), (x0 + .02, bot + .01)], I.dark(ch.pants, .1))
        _stroke(c, [(-v, bot - .06), (v, bot - .06)], C("c9a76a"), .014)
        _stroke(c, [(mid + .02, bot - .06), (mid + .035, bot - .02)], C("c9a76a"), .008)
    elif kind in ("cardigan_pearl", "jacket", "track", "suit"):
        c.save()
        c.translate(mid * .56, top - .135); c.scale(.15, h / 2.5)
        q = dict(motion_yaw=math.asin(clamp(mid / max(.01, w * .57), -1, 1)))
        if kind == "suit":
            suit_front(c, ch, q, s.get("tie", "8a2f3a"), False)
        else:
            {"cardigan_pearl": cardigan, "jacket": jacket_front, "track": tracksuit}[kind](c, ch, q)
        c.restore()
    elif kind in ("tee", "varsity"):
        _line(c, [P(-.36, -.02), P(0, .10), P(.36, -.02)], lt if kind == "tee" else WHITE, .014)
        x, y = P(0, .46)
        g, col = s.get("deco", 0) % 5, lt if sum(ch.top) < 2.1 else I.dark(ch.top, .45)
        if kind == "varsity":
            _line(c, [P(0, .12), P(0, 1.1)], dk, .006)
            for q in (.3, .5, .7, .9):
                I.ell(c, *P(.05, q), .008, .008); _rgb(c, "f2eee4"); c.fill()
            c.rectangle(-1, bot - .03, 2, .05); _rgb(c, "f2eee4"); c.fill()
            x, y = P(-.5, .42)
            c.select_font_face("DejaVu Serif", 0, 1); c.set_font_size(.075)
            t_ = "WHAT IF"[(s.get("deco", 0) % 4)]
            c.move_to(x - c.text_extents(t_).x_advance / 2, y + .025); _rgb(c, "f2eee4"); c.show_text(t_)
        elif g == 0:
            _star(c, x, y, .065, col)
        elif g == 1:
            I.ell(c, x, y, .042, .042); _rgb(c, col); c.fill()
        elif g == 2:
            _poly(c, [(x + .012, y - .05), (x - .03, y + .008), (x - .002, y + .008), (x - .014, y + .05), (x + .03, y - .012), (x + .004, y - .012)], col)
        elif g == 3:
            c.rectangle(-1, top + h * .38, 2, h * .16); _rgb(c, col); c.fill()
    elif kind == "stripe":
        for q in (.18, .40, .62, .84):
            c.rectangle(-1, top + h * q, 2, h * .09); _rgb(c, lt); c.fill()
        _line(c, [P(-.36, -.02), P(0, .08), P(.36, -.02)], dk, .010)
    elif kind == "sweater":
        for q in (.34, .52):
            _line(c, [P(-1.4 + j * .28, q + (.07 if j % 2 else 0.)) for j in range(11)], lt, .012)
        c.rectangle(-1, bot - .034, 2, .05); _rgb(c, I.dark(ch.top, .16)); c.fill()
        _line(c, [P(-.40, -.02), P(0, .09), P(.40, -.02)], I.dark(ch.top, .2), .022)
    elif kind == "shirt":
        _line(c, [P(0, .10), P(0, 1.1)], dk, .005)
        for sd in (-1, 1):
            _poly(c, [P(0, .10), P(sd * .16, -.06), P(sd * .44, -.03), P(sd * .30, .17)], lt, dk, .003)
        for q in (.30, .50, .70, .90):
            I.ell(c, *P(.05, q), .007, .007); _rgb(c, "f7f3ea"); c.fill()
        q = P(-.70, .34); I.rrect(c, q[0], q[1], .05, .05, .008); _rgb(c, I.dark(ch.top, .14)); c.fill()
    elif kind == "puffer":
        for q in (.20, .42, .64, .86):
            _line(c, [(-.4, top + h * q), (.4, top + h * q)], I.dark(ch.top, .3), .008)
            _line(c, [(-.4, top + h * (q + .05)), (.4, top + h * (q + .05))], I.mix(ch.top, WHITE, .3), .006, .7)
        _line(c, [P(0, 0), P(0, 1.1)], dk, .010)
        c.rectangle(-1, top - .05, 2, .068); _rgb(c, I.dark(ch.top, .14)); c.fill()
    elif kind == "police":
        _line(c, [P(0, .10), P(0, 1.1)], dk, .005)
        for sd in (-1, 1):
            _poly(c, [P(0, .10), P(sd * .16, -.06), P(sd * .44, -.03), P(sd * .30, .17)], I.dark(ch.top, .2), dk, .003)
        _poly(c, [P(-.05, .10), P(.05, .10), P(.07, .70), P(0, .78), P(-.07, .70)], "26262c")
        _star(c, *P(-.60, .36), .036, C("f0c84a"))
        c.rectangle(-1, bot - .045, 2, .034); _rgb(c, "26262c"); c.fill()
        q = P(0, 1); I.rrect(c, q[0] - .018, bot - .042, .036, .028, .004); _rgb(c, "f0c84a"); c.fill()
    elif kind == "chef":
        for sd in (-1, 1):
            for q in (.28, .48, .68):
                I.ell(c, *P(sd * .26, q), .010, .010); _rgb(c, "4a4a50"); c.fill()
        _poly(c, [P(-.40, -.04), P(.40, -.04), P(0, .22)], "c4483c", "7a2018", .003)
        _line(c, [P(.50, .12), P(.46, 1.1)], "bdb9b0", .005)
        c.rectangle(-1, bot - .05, 2, .012); _rgb(c, "cfcac0"); c.fill()
    elif kind == "scrubs":
        _poly(c, [P(-.34, -.04), P(.34, -.04), P(0, .28)], s["skin"], I.dark(ch.top, .3), .008)
        q = P(.22, .55); I.rrect(c, q[0], q[1], .055, .05, .006); _rgb(c, I.dark(ch.top, .12)); c.fill()
        q = P(-.55, .40); c.rectangle(q[0] - .02, q[1], .04, .05); _rgb(c, "fbfaf6"); c.fill()
        _line(c, [(q[0] - .010, q[1] + .034), (q[0] + .010, q[1] + .034)], "d9443a", .006)
    elif kind == "hiviz":
        _poly(c, [P(-1.6, 0), P(-.28, 0), P(-.10, .4), P(-.08, 1.1), P(-1.6, 1.1)], "f28a2a"); _poly(c, [P(1.6, 0), P(.28, 0), P(.10, .4), P(.08, 1.1), P(1.6, 1.1)], "f28a2a")
        for sd in (-1, 1):
            _line(c, [P(sd * .62, -.02), P(sd * .62, 1.1)], "f6f0a8", .022)
        for sd in (-1, 1):
            _line(c, [P(sd * .09, .74), P(sd * 1.6, .74)], "f6f0a8", .022)
    elif kind == "coat":                                     # long belted trench coat
        _poly(c, [P(-.26, -.02), P(.26, -.02), P(0, .42)], "f1ece0"); _poly(c, [P(-.06, .06), P(.06, .06), P(.05, .36), P(0, .42), P(-.05, .36)], "5a2f33")
        for sd in (-1, 1):
            _poly(c, [P(sd * .24, -.04), P(sd * .62, .0), P(sd * .50, .30), P(0, .46)], I.dark(ch.top, .12), dk, .004)
            for q in (.56, .92):
                I.ell(c, *P(sd * .24, q), .009, .009); _rgb(c, "3a2c22"); c.fill()
        _line(c, [P(0, .46), P(-.03, 1.1)], dk, .005)
        c.rectangle(-1, top + h * .70, 2, .030); _rgb(c, I.dark(ch.top, .28)); c.fill()
        q = P(0, .70); I.rrect(c, q[0] - .020, top + h * .70 - .004, .040, .038, .006); c.set_source_rgb(*C("d9b65a")); c.set_line_width(.008); c.stroke()
    elif kind == "dress":
        c.rectangle(-1, top + h * .72, 2, .020); _rgb(c, lt); c.fill()
        _line(c, [P(-.42, -.02), P(0, .12), P(.42, -.02)], lt, .016)
        for j in range(12):
            r = random.Random(j)
            I.ell(c, r.uniform(-.14, .14), top + r.uniform(.05, .3), .007, .007); _rgb(c, lt); c.fill()
    elif kind == "heroic":                                   # hero suit: chest emblem on a shield, belt
        x, y = P(0, .38)
        _poly(c, [(x - .060, y - .045), (x + .060, y - .045), (x + .046, y + .025), (x, y + .062), (x - .046, y + .025)], "ffd34a", "8a5a10", .005)
        _star(c, x, y - .002, .044, C("fff6df"))
        c.rectangle(-1, bot - .055, 2, .032); _rgb(c, "ffd34a"); c.fill()
        I.ell(c, mid, bot - .039, .022, .020); _rgb(c, "fff0c0"); c.fill_preserve(); _rgb(c, "8a5a10"); c.set_line_width(.004); c.stroke()


BACK_COL = {"vest": "8a5a3c", "hiviz": "f28a2a"}
HEM = {"labcoat": .20, "coat": .22}
HOODED = ("hoodie",)


def _garment(c, ch, p, b, f, w, v, top, bot):
    s = p["_s"]
    kind, back = s["costume"], p["_back"]
    # Cubic side seams keep the extra volume on the leading edge in profile.
    _shirt_clip(c, b, f, w, v, top, bot)
    left, right = [b["belly"] * (.081 + .066 * q * f) for q in (-1, 1)]
    g = cairo.LinearGradient(-w - left * .7, 0, w + right * .7, 0)
    for pos, col in [(0, I.dark(ch.top, .23)), (.32, I.mix(ch.top, LWHITE, .13)), (.69, ch.top), (1, I.dark(ch.top, .24))]:
        g.add_color_stop_rgb(pos, *col)
    c.set_source(g); c.fill_preserve()
    c.set_line_width(.005); c.set_source_rgb(*I.dark(ch.top, .53)); c.stroke()
    if not back:
        if kind == "hoodie":                                 # hem line, drawstrings, pocket
            mid = f * (w * .57 + right * .32 + left * .32)
            c.save(); _shirt_clip(c, b, f, w, v, top, bot); c.clip()
            _stroke(c, [(-v, bot - .023), (v, bot - .023)], I.dark(ch.top, .22), .005)
            for q in (-1, 1):
                _stroke(c, [(mid + q * .027, top), (mid + q * .032, top + .091)], LWHITE, .006)
            I.rrect(c, mid - .062, bot - .126, .124, .077, .018)
            I.fill_line(c, I.dark(ch.top, .095), .003, I.dark(ch.top, .22))
            c.restore()
        return _costume(c, ch, p, b, f, w, v, top, bot)
    c.save()                                                 # plain back: no pocket, strings or buttons
    _shirt_clip(c, b, f, w, v, top, bot); c.clip()
    hx_ = s.get("singlet") if kind == "singlet" else BACK_COL.get(kind)
    col = C(hx_) if hx_ else ch.top
    g = cairo.LinearGradient(-w, 0, w, 0)
    for q, cc in ((0, I.dark(col, .23)), (.32, I.mix(col, WHITE, .13)), (.69, col), (1, I.dark(col, .24))):
        g.add_color_stop_rgb(q, *cc)
    c.set_source(g); c.paint()
    h = bot - top
    if kind == "singlet":
        for sd in (-1, 1):
            _poly(c, [(sd * w * 1.2, top - .1), (sd * w * .72, top - .1), (sd * w * .8, top + .10), (sd * w * 1.2, top + .14)], ch.top)
    elif kind == "overalls":
        c.rectangle(-1, top + h * .52, 2, 1); _rgb(c, s["pants"]); c.fill()
        for sd in (-1, 1):
            _line(c, [(sd * w * .15, top + h * .55), (sd * w * .55, top - .02)], s["pants"], .026)
    elif kind == "apron":
        _line(c, [(-.4, top + .16), (.4, top + .16)], "f3e8d2", .016)
        for sd in (-1, 1):
            I.ell(c, sd * .022, top + .165, .022, .012); _rgb(c, "f3e8d2"); c.fill_preserve(); _rgb(c, "b9a47e"); c.set_line_width(.003); c.stroke()
    elif kind in HEM:
        _line(c, [(0, top + .2), (0, bot + .1)], "a9a7b0" if kind == "labcoat" else I.dark(ch.top, .35), .005)
        if kind == "coat":
            c.rectangle(-1, top + h * .70, 2, .030); _rgb(c, I.dark(ch.top, .28)); c.fill()
    elif kind == "stripe":
        for q in (.18, .40, .62, .84):
            c.rectangle(-1, top + h * q, 2, h * .09); _rgb(c, I.mix(ch.top, WHITE, .55)); c.fill()
    elif kind == "school":
        c.rectangle(-1, top + h * .40, 2, h * .13); _rgb(c, I.mix(ch.top, WHITE, .55)); c.fill()
    elif kind == "jersey":
        num = str(s.get("number", 1))
        c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(.18)
        c.move_to(-c.text_extents(num).x_advance / 2, top + .24); _rgb(c, "ffffff"); c.show_text(num)
    elif kind == "puffer":
        for q in (.20, .42, .64, .86):
            _line(c, [(-.4, top + h * q), (.4, top + h * q)], I.dark(ch.top, .3), .008)
    elif kind == "hiviz":
        for sd in (-1, 1):
            _line(c, [(sd * w * .6, top - .05), (sd * w * .6, bot)], "f6f0a8", .022)
        _line(c, [(-.4, top + h * .72), (.4, top + h * .72)], "f6f0a8", .022)
    c.restore()
    hem = s.get("skirt") or (ch.top if kind in HEM else None)
    if hem and not (p.get("sit") or p.get("_no_hem")):
        _hem(c, hem, v, w, bot, bot + HEM.get(kind, .10), 0., 0.)


def back_view(c, ch, p):
    """back of the head + the hood lying on the back (hoodies only)."""
    s = p["_s"]
    _skin_ball(c, ch.head, s["male"])
    _draw_hair(c, p, "front", back=True)
    if p["_who"] == "OMAR":
        _lobes(c, p, math.pi, p["_t"])
    if s["costume"] in HOODED:
        cx = _torso_units(p)[0]
        I.ell(c, cx, 1.10, .78, .30); I.fill_line(c, I.dark(ch.top, .10), .03, I.dark(ch.top, .40))
        I.ell(c, cx, 1.04, .52, .14); _rgb(c, I.dark(ch.top, .35), .6); c.fill()


# ------------------------------------------------------------------ limbs + the figure


def _leg_shape(c, thick, ch, hip, kn, an, Hs, lw, side, sit=False, shade=0.):
    dark, mix, ell, fill_line = I.dark, I.mix, I.ell, I.fill_line
    pants = dark(ch.pants, shade)
    c.save()
    if kn[1]<an[1]:
        c.rectangle(-3,-3,6,3+an[1]+.018);c.clip()
    shoes = dark(ch.shoes, shade)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path()
    c.move_to(*(kn if sit else hip)); c.line_to(*kn); c.line_to(*an)
    c.set_source_rgb(*dark(pants, .53)); c.set_line_width(thick + 2 * lw); c.stroke_preserve()
    g = cairo.LinearGradient(min(hip[0], kn[0], an[0]) - .031 * Hs, 0,
                             max(hip[0], kn[0], an[0]) + .031 * Hs, 0)
    g.add_color_stop_rgb(0, *mix(pants, (1, 1, 1), .12))
    g.add_color_stop_rgb(.57, *pants); g.add_color_stop_rgb(1, *dark(pants, .27))
    c.set_source(g); c.set_line_width(thick); c.stroke()
    if sit:                                            # thigh points at the camera: show it as a knee ellipse
        ell(c, kn[0], kn[1] - .01 * Hs, .04 * Hs, .036 * Hs); fill_line(c, mix(pants, (1, 1, 1), .06), lw)
    c.restore()
    # sneaker: rounded slab, toe toward `side`
    sw, shh = .12 * (thick/.061)**.55, .052 * Hs
    x0 = an[0] - sw / 2 + side * sw * .18
    base = an[1] + shh * .68
    c.new_path(); c.move_to(x0, base - shh * .22)
    c.curve_to(x0, base - shh * 1.12, x0 + sw, base - shh * 1.12, x0 + sw, base - shh * .22)
    c.curve_to(x0 + sw, base + shh * .1, x0, base + shh * .1, x0, base - shh * .22)
    c.close_path()
    leather = cairo.LinearGradient(0, base - shh, 0, base)
    leather.add_color_stop_rgb(0, *mix(shoes, (1, 1, 1), .48))
    leather.add_color_stop_rgb(1, *dark(shoes, .14))
    c.set_source(leather); c.fill_preserve(); c.set_source_rgb(*C("494451")); c.set_line_width(lw); c.stroke()
    c.new_path(); c.move_to(x0 + sw * .1, an[1] + shh * .3); c.line_to(x0 + sw * .9, an[1] + shh * .3)
    c.set_source_rgba(.72, .70, .74, 1); c.set_line_width(lw); c.stroke()
    if ch.laces:
        for j in range(3):
            c.new_path(); c.move_to(an[0] - sw * .18, an[1] - shh * .18 + j * shh * .16); c.line_to(an[0] + sw * .18, an[1] - shh * .18 + j * shh * .16)
            c.set_source_rgb(*ch.laces); c.set_line_width(lw * 1.2); c.stroke()
    return an


def _ben_sleeve(c, ch, sh, el, wr, width, front):
    """Ben's (and any .loose_cuff) sleeve: full length with a soft cuff over the hand."""
    I._sleeve(c, ch, sh, el, wr, width / .075, .004, front)
    I.ell(c, *wr, .035, .032); I.fill_line(c, I.dark(ch.top, .18), .003)


def hand_size(who):
    """mitten size of a person in units of I._mitten's Hs factor."""
    return .54 if CAST[who].get("loose", who == "BEN") else (CAST[who]["body"]["arm_thick"] / .075) ** .62


def _render(c, ch, x, y, h, p, t):
    """the figure: legs, far arm, torso, head, near arm. Returns the rig in the caller's coordinates."""
    s, who = p["_s"], p["_who"]
    b = s["body"]
    ben = who == "BEN"
    yaw = p["motion_yaw"]
    f, co = math.sin(yaw), math.cos(yaw)
    order = I._limb_order(yaw)
    near = order[-1]
    back = p["_back"]
    leg = b["leg_len_ratio"]
    root = p.get("root_x", 0)
    hip = p.get("root_y", 0) + p.get("bob", 0) / h - leg
    sit = p.get("sit") or p.get("seat_contact", 0) >= .5
    if p.get("sit"):
        hip += .127
    lean = p.get("lean", 0) + (0 if p.get("upright") else f * b["posture"] * .28)
    r = .15 * b["head_scale"] * p.get("headk", 1)
    hy = hip + leg - 1 + r + .041 * b["posture"]
    hx = root + p.get("head_x", 0) + p.get("hx", 0) / h + f * .045 * b["posture"]
    top = hy + r - .018 + b["neck"]
    w = b["shoulder_w"] * (.5 - .15 * f * f)
    v = b["hip_w"] * (.5 - .153 * f * f)
    arm = b["arm_thick"]
    c.save(); c.translate(x, y); c.scale(h, h)
    if not p.get("no_shadow"):
        I.ell(c, 0, .003, .21, .027); c.set_source_rgba(.1, .075, .14, .16); c.fill()

    def world(pt):
        return x + h * pt[0], y + h * pt[1]

    def rot(q):
        return I._rotate_at(q, (root, hip), lean)
    ankles, knees = {}, {}
    for lab in order:
        side = 1 if lab == "r" else -1
        spread = .277 * b["hip_w"] * co
        a = (root + side * spread, hip)
        foot = p.get("ankles", {}).get(lab, (side * (spread + .042 * abs(f)) + (f * .17 if sit else 0), -I._SOLE))
        knee = I._joint(a, foot, (leg - I._SOLE) * .5, f + side * (1 - abs(f)) * .3)
        away = back and sit and p.get("_away")               # seen from behind: thighs and knees point away, only the shins show under the seat
        front_seat = sit and abs(f) < .48 and lab not in p.get("knees", {}) and not away
        if sit:
            knee = (foot[0], hip)
            if front_seat:
                knee = (root + side * (spread + .055) + f * .13, hip + .041)
        knee = p.get("knees", {}).get(lab, knee)
        knees[lab] = world(knee); ankles[lab] = world(foot)
        thick = b["leg_thick"]
        shade = .2 * abs(f) if lab != near else 0
        c.save()
        if away:
            c.rectangle(-1, hip + .060, 2, 2); c.clip()
        angle = p.get("foot_roll", {}).get(lab, 0)
        c.translate(*foot); c.rotate(angle)
        local_ = lambda q: I._rotate_at((q[0] - foot[0], q[1] - foot[1]), (0, 0), -angle)
        # Keep the sole fixed while shoe width follows the leg.
        _leg_shape(c, thick, ch, local_(a), local_(knee), (0, 0), 1, .004, f + side * co * (1 - abs(f)), shade=shade)
        if front_seat:                                       # thigh comes towards camera, the kneecap overlaps the shin
            thigh = I.dark(ch.pants, shade)
            _stroke(c, [local_(a), local_(knee)], thigh, thick * 1.18)
            kx, ky = local_(knee)
            I.ell(c, kx, ky, .67 * thick, .56 * thick)
            I.fill_line(c, I.mix(thigh, LWHITE, .09), .003, I.dark(thigh, .4))
            _stroke(c, [(kx - .32 * thick, ky + .24 * thick), (kx + .24 * thick, ky + .34 * thick)], thigh, .005)
        c.restore()
    c.translate(root, hip); c.rotate(lean); c.translate(-root, -hip)

    def head_space():
        c.save(); c.translate(hx, hy); c.rotate(p.get("face_roll", 0)); c.scale(r, r)
    head_space()
    if ben and s["costume"] in HOODED:                       # a loose fold of the hood behind the nape
        c.save(); c.translate(-.37 * f, 0)
        c.move_to(-1.03, .01)
        c.curve_to(-1.23, .32, -1.06, .97, -.56, 1.12)
        c.curve_to(.08, 1.34, 1.24, 1.02, 1.03, .01)
        c.curve_to(.45, .28, -.48, .28, -1.03, .01)
        c.close_path(); I.fill_line(c, I.dark(ch.top, .13), .04, I.dark(ch.top, .54))
        c.move_to(-1.03, .07); c.curve_to(-.95, .93, .85, 1.27, 1.02, .07)
        c.set_line_width(.105); c.set_source_rgb(*ch.top); c.stroke()
        c.restore()
    if not back:
        _head_wear(c, p, "back")
    _draw_hair(c, p, "back", back)
    c.restore()
    arms, hands = {}, {}

    def solve(lab, front):
        q = 1 if lab == "r" else -1
        sh = (root + q * w * co, top + .054 + q * p.get("shrug", 0))
        target = p.get("reach", {}).get(lab)
        if target is not None:
            wr = I._rotate_at(target, (root, hip), -lean)
            el = I._natural_elbow(sh, wr, 1, f, q)
            if math.dist(sh, wr) > .308 and ben:             # keep a bend on long reaches (the stock solver goes straight)
                dx, dy = wr[0] - sh[0], wr[1] - sh[1]
                turn = math.copysign(.17, f) if abs(f) > .2 else -q * .17
                el = (sh[0] + .5 * dx - turn * dy, sh[1] + .5 * dy + turn * dx)
            if lab in p.get("elbows", {}):
                el = I._rotate_at(p["elbows"][lab], (root, hip), -lean)
        else:
            up, lo = p.get(lab + "a", (q * (.12 + .32 * b["belly"]) * co + f * (-.33 if front else .43), f * (.33 if front else 1.16)))
            if lab + "a" not in p and ben and not sit:       # keep the near wrist outside the thigh even in profile
                up = q * (.22 + .17 * abs(f)) - .11 * f
                lo = .22 * f
            el = (sh[0] + .16 * math.sin(up), sh[1] + .16 * math.cos(up))
            wr = (el[0] + .15 * math.sin(up + lo), el[1] + .15 * math.cos(up + lo))
        el, wr = _elbow_fix(sh, el, wr, f, target is not None, q)
        return sh, el, wr
    behind = [order[0]] if abs(f) > .12 else []
    if p.get("arms_back"):
        behind = list(order)
    if p.get("arms_front"):
        behind = []
    joints = {lab: solve(lab, lab not in behind) for lab in order}
    cloth = ch
    if s.get("sleeve"):
        cloth = copy.copy(ch)
        cloth.top = C(s["sleeve"])

    def sleeve(lab, front):
        q = 1 if lab == "r" else -1
        sh, el, wr = joints[lab]
        arms[lab] = (*(world(rot(o)) for o in (sh, el, wr)), front)
        hands[lab] = world(rot(wr))
        if ben:
            _ben_sleeve(c, cloth, sh, el, wr, arm, front)
        else:
            I._sleeve(c, cloth, sh, el, I._between(wr, el, .11), arm / .075, .004, front)
        if lab in p.get("palms", ()):                        # open palm, seen from the side
            I.ell(c, *wr, .056, .016); I.fill_line(c, ch.head, .003)
            I.ell(c, wr[0] - q * .032, wr[1] - .011, .016, .013); I.fill_line(c, ch.head, .002)
            return
        I._mitten(c, cloth, *wr, hand_size(who), 0)
    for lab in behind:
        sleeve(lab, False)
    if s.get("pack") and not back:
        _pack(c, s, root, top, hip, w, f, "behind")
    c.save(); c.translate(root, 0)
    _garment(c, ch, p, b, f, w, v, top, hip + .02)
    c.restore()
    if s.get("pack"):
        _pack(c, s, root, top, hip, w, f, "back" if back else "straps")
    I.ell(c, hx, hy + r * .92, r * .69, .038); I.fill_line(c, I.dark(ch.top, .19), .004)
    if s.get("scarf"):
        _scarf(c, s, hx, hy + r * .94, r, w, f, t)
    head_space()
    I.glossy_ball(c, 0, 0, 1, ch.head)
    if back:
        back_view(c, ch, p)
    else:
        _skin_ball(c, C(s["skin"]), s.get("jaw") or s["male"])
        _anime_face(c, p, t)
        if s.get("glasses") or s.get("shades"):
            _glasses(c, p, bool(s.get("shades")))
        _draw_hair(c, p, "front")
        _marks(c, p, t)
    _head_wear(c, p, "front")
    if p.get("head_overlay"):
        p["head_overlay"](c)
    c.restore()
    for lab in order:
        if lab not in behind:
            sleeve(lab, True)
    c.restore()
    return dict(head=(*world(rot((hx, hy))), r * h), collar=world(rot((root, top))), hands=hands, arms=[arms[k] for k in "lr"],
                ankles=ankles, knees=knees, h=h)


# ------------------------------------------------------------------ capes
def _unit(x, y):
    n = math.hypot(x, y) or 1e-9
    return x / n, y / n


def cape_mesh(r, who, p, t, floor=None, vel=(0., 0.)):
    """Cloth points for this frame: rows[s][u] in world px. A pure function of the pose, the velocity and t, so any
    frame can be rendered alone. The cloth starts along the torso, bends toward gravity + airflow, ripples toward the
    hem, wraps round the back (U-shaped cross-section) and is pushed out wherever it would cross torso or legs."""
    s, b = p["_s"]["cape"], p["_s"]["body"]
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
    up = 0.
    if ty < 0 and abs(p.get("_rot", 0.)) < .7:                 # owner: a cape in an updraft stood up like a board ->
        e = math.atan2(-ty, abs(tx))                           # it flares BACK, at most ~40 deg above level, and flaps
        sd = -sg if abs(f) > .1 or abs(tx) < 1e-6 else math.copysign(1., tx)
        e2 = .70 * math.tanh(e / .70)
        tx, ty, up = sd * math.cos(e2), -math.sin(e2), clamp(e / 1.2)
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
        a = a0 + da * ease(min(1., u / .42)) + (.035 + .34 * wk + .16 * up) * u * math.sin(TAU * (.45 + 1.5 * wk) * t - 5.2 * u + phs) - sg * .55 * up * u * u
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
    s = p["_s"]["cape"]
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
            I.glossy_ball(c, wr[0] + dx * .020 * H, wr[1] + dy * .020 * H, .030 * H, C(CAST[r["who"]]["skin"]), rim=False)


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


def _dome(c, th, r, lam0, phi, col, lw=.05, back=False):
    """half ball above the latitude phi (deg), seen under the face turn th."""
    y = -r * math.sin(D(phi))
    hw = r * math.cos(D(phi))
    c.new_path(); c.arc(0, 0, r, -math.pi + D(phi), -D(phi))
    c.curve_to(hw * .7, y + (.10 if not back else .04), -hw * .7, y + (.10 if not back else .04), -hw, y)
    c.close_path()
    g = cairo.LinearGradient(-r, 0, r, 0)
    g.add_color_stop_rgb(0, *I.mix(col, WHITE, .14)); g.add_color_stop_rgb(.6, *col); g.add_color_stop_rgb(1, *I.dark(col, .22))
    c.set_source(g); c.fill_preserve(); _rgb(c, INK); c.set_line_width(lw); c.stroke()
    return y, hw


def _brim(c, th, col, r0, r1, phi, half):
    """visor: a flat plate from the hat edge outward around lam 0."""
    a = [_sph(D(l), D(phi), r0, th) for l in range(-half, half + 1, 8)]
    b = [_sph(D(l * .86), D(phi - 16), r1, th) for l in range(half, -half - 1, -8)]
    _poly(c, [(q[0], q[1]) for q in a + b], I.dark(col, .22), INK, .045)
    return math.cos(th)


def _head_wear(c, p, layer):
    """hats and headphones in head units; layer 'back' is drawn before the hair, 'front' after the face."""
    s = p["_s"]
    hat, back = s.get("hat"), p["_back"]
    th = _theta(p, back)
    if s.get("headphones") and layer == "front":
        col = C(s["headphones"] if isinstance(s["headphones"], str) else "e2504a")
        for wd, cc in ((.17, INK), (.10, col)):
            c.new_path(); c.arc(0, .02, 1.20, math.pi * 1.04, math.pi * 1.96); _rgb(c, cc); c.set_line_width(wd); c.stroke()
        for sd in (-1, 1):
            x = 1.08 * math.sin(sd * math.pi / 2 + th)
            if math.cos(sd * math.pi / 2 + th) > -.4:
                I.ell(c, x, .04, .15 + .10 * abs(math.sin(th)), .27); _rgb(c, col); c.fill_preserve(); _rgb(c, INK); c.set_line_width(.045); c.stroke()
    if not hat:
        return
    col = C(s.get("hat_col") or "c23b33")
    r = 1.17
    if hat in ("cap", "police", "hardhat"):
        vis = math.cos(th)                                   # > 0: the peak points at us
        if layer == "back":
            return
        y, hw = _dome(c, th, r + (.03 if hat != "cap" else 0), 0, 31, col, back=back)
        if hat == "cap":
            for sd in (-34, 34):
                q = [_sph(D(sd), D(a), r, th) for a in range(32, 90, 12)]
                if q[0][2] > 0:
                    _line(c, [(o[0], o[1]) for o in q], I.dark(col, .3), .025)
            I.ell(c, 0, -r, .07, .04); _rgb(c, I.dark(col, .3)); c.fill()
        elif hat == "hardhat":
            q = [_sph(0, D(a), r + .05, th) for a in range(30, 100, 10)]
            if vis > 0:
                _line(c, [(o[0], o[1]) for o in q], I.mix(col, WHITE, .4), .12)
        else:                                                # police: dark band + badge
            _line(c, [(-hw, y - .07), (-hw * .5, y - .01), (hw * .5, y - .01), (hw, y - .07)], "1f1f25", .13)
            q = _sph(0, D(56), r + .03, th)
            if q[2] > 0:
                _star(c, q[0], q[1], .16, C("f0c84a"))
        if vis > .05:
            _brim(c, th, col if hat != "police" else C("1f1f25"), r * .98, 1.56 if hat != "hardhat" else 1.42, 33, 50)
    elif hat == "beanie" and layer == "front":
        y, hw = _dome(c, th, r + .02, 0, 26, col, back=back)
        for wd, cc in ((.34, INK), (.26, I.mix(col, WHITE, .22))):
            c.new_path(); c.move_to(-hw * .99, y - .04); c.curve_to(-hw * .6, y + .07, hw * .6, y + .07, hw * .99, y - .04)
            _rgb(c, cc); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke()
        for j in range(-4, 5):
            _line(c, [(j * hw * .22, y - .10 + .03 * (1 - abs(j) / 4)), (j * hw * .22, y + .09)], I.dark(col, .12), .022)
        I.ell(c, 0, -r - .12, .19, .18); _rgb(c, I.mix(col, WHITE, .5)); c.fill_preserve(); _rgb(c, INK); c.set_line_width(.045); c.stroke()
    elif hat == "chef" and layer == "front":
        for x, yy, rr in ((-.52, -1.42, .40), (.52, -1.42, .40), (0, -1.56, .50)):
            I.ell(c, x, yy, rr, rr * .9); _rgb(c, col); c.fill_preserve(); _rgb(c, INK); c.set_line_width(.045); c.stroke()
        I.rrect(c, -.80, -1.26, 1.60, .56, .10); _rgb(c, col); c.fill_preserve(); _rgb(c, INK); c.stroke()
        c.rectangle(-.76, -1.40, 1.52, .20); _rgb(c, col); c.fill()
        for j in (-.4, 0., .4):
            _line(c, [(j, -1.18), (j, -.80)], I.dark(col, .12), .025)
    elif hat == "party" and layer == "front":
        _poly(c, [(-.44, -.82), (0, -2.0), (.44, -.82)], col, INK, .05)
        for j, (x, yy) in enumerate(((-.16, -1.05), (.14, -1.12), (-.02, -1.45), (.02, -.92))):
            I.ell(c, x, yy, .07, .07); _rgb(c, ("ffd34a", "f6f0e2", "e2a72e", "ffffff")[j]); c.fill()
        I.ell(c, 0, -2.0, .13, .13); _rgb(c, "ffd34a"); c.fill_preserve(); _rgb(c, INK); c.set_line_width(.04); c.stroke()
    elif hat == "crown" and layer == "front":
        g = C("ffcf3f")
        pts = [(-.74, -.72), (-.82, -1.42), (-.42, -1.10), (0, -1.58), (.42, -1.10), (.82, -1.42), (.74, -.72)]
        _poly(c, pts, g, INK, .05)
        _line(c, [(-.70, -.82), (.70, -.82)], "e0a520", .10)
        for x, cc in ((-.4, "d9302c"), (0, "3f9a55"), (.4, "d9302c")):
            I.ell(c, x, -.96, .07, .07); _rgb(c, cc); c.fill()


def _pack(c, s, root, top, hip, w, f, layer):
    """school backpack in body units. behind: the bag seen past the back in profile; straps: over the front; back: whole."""
    col = C(s["pack"] if isinstance(s["pack"], str) else "a8584a")
    ink = I.dark(col, .6)
    sg = 1 if f >= 0 else -1
    if layer == "behind" and abs(f) > .15:
        x = root - sg * (w * .55 + .085 * abs(f))
        I.rrect(c, x - .085, top + .035, .17, .235, .05); _rgb(c, col); c.fill_preserve(); _rgb(c, ink); c.set_line_width(.006); c.stroke()
        I.rrect(c, x - sg * .045 - .05, top + .145, .10, .105, .025); _rgb(c, I.dark(col, .15)); c.fill_preserve(); _rgb(c, ink); c.stroke()
    elif layer == "straps":
        for q in ((-1, 1) if abs(f) < .5 else (0,)):
            x = root + q * w * .55 + f * w * .10
            for wd, cc in ((.030, ink), (.021, I.dark(col, .10))):
                c.new_path(); c.move_to(x, top + .008); c.curve_to(x + sg * .012, top + .07, x + sg * .008, top + .13, x - sg * w * .45 * (1 if q == 0 else 0) + q * .02, top + .19)
                _rgb(c, cc); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    elif layer == "back":
        I.rrect(c, root - .105, top + .015, .21, .27, .055); _rgb(c, col); c.fill_preserve(); _rgb(c, ink); c.set_line_width(.006); c.stroke()
        _line(c, [(root - .085, top + .10), (root + .085, top + .10)], ink, .006)
        I.rrect(c, root - .075, top + .15, .15, .11, .025); _rgb(c, I.dark(col, .15)); c.fill_preserve(); _rgb(c, ink); c.stroke()
        c.new_path(); c.arc(root, top + .015, .028, math.pi, TAU); c.set_line_width(.010); c.stroke()


def _scarf(c, s, x, y, r, w, f, t):
    col = C(s["scarf"] if isinstance(s["scarf"], str) else "d9443a")
    ink = I.dark(col, .55)
    sg = -1 if f >= 0 else 1
    sw = .012 * math.sin(t * 2.2)
    _poly(c, [(x + sg * .045, y), (x + sg * .095, y), (x + sg * .10 + sw, y + .165), (x + sg * .04 + sw, y + .165)], col, ink, .005)
    I.rrect(c, x - r * .80, y - .032, r * 1.60, .072, .034); _rgb(c, col); c.fill_preserve(); _rgb(c, ink); c.set_line_width(.005); c.stroke()
    for q in (.10, .13):
        _line(c, [(x + sg * .046 + sw * q * 6, y + q), (x + sg * .094 + sw * q * 6, y + q)], I.mix(col, WHITE, .5), .008)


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


_POSE_KW = ("emo", "mouth", "blink", "look", "fx", "genius", "face", "glow", "soot", "smoke", "puff", "red_nose", "band", "cast")


def draw(c, who, x, floor, pose=None, t=0., scale=1., view="front", vel=None, outfit=None, **kw):
    """Draw one person; returns the rig (see the module text). Extra keywords: face keys (emo, mouth, look ...) and wear
    (cape, glasses, shades, hat, hat_col, pack, scarf, headphones, top, pants, shoes, skirt)."""
    p = dict(pose or {})
    wear = dict(p.pop("_wear", None) or {})
    for k in list(kw):
        if k in _POSE_KW:
            p[k] = kw.pop(k)
        elif k in WEAR:
            v = kw.pop(k)
            if v is not None:
                wear[k] = v
    if kw:
        raise TypeError(f"la_cast.draw: unknown keyword(s) {sorted(kw)}")
    if view not in ("front", "back"):
        raise ValueError("view is 'front' or 'back'; turn a figure with pose['motion_yaw'] or face=-1..1")
    s = spec(who, outfit or p.get("_outfit"), **wear)
    H = height(who, scale)
    sitting = bool(p.get("sit")) or p.get("seat_contact", 0) >= .5
    has = bool(s.get("cape") and s.get("cape_on")) and p.get("_cape") is not False and not sitting
    rot = p.get("_rot", 0.)
    if rot or p.get("_mq_air"):
        p.setdefault("no_shadow", True)
    p.setdefault("motion_yaw", math.asin(clamp(p.get("face", 0.), -1, 1)))
    if s.get("red_nose"):
        p.setdefault("red_nose", s["red_nose"])
    back = view == "back"
    if back:
        p.update(_mq_back=True, _yaw0=p["motion_yaw"], motion_yaw=0)
    p.update(_s=s, _who=who, _t=t, _back=back, _has_cape=has)
    piv = hip_of(who, x, floor, H, p)
    if has:
        c.push_group()
    c.save()
    if rot:
        c.translate(*piv); c.rotate(rot); c.translate(-piv[0], -piv[1])
    args = (c, s["_ch"], x, floor, H, p, t)
    mq = _mq()
    if mq is not None and getattr(mq, "_rec", None) is not None:  # motion QA records the rig exactly once
        prev = mq._orig["draw_char"]
        mq._orig["draw_char"] = _render
        try:
            r = dict(mq._draw_char(*args))
        finally:
            mq._orig["draw_char"] = prev
    else:
        r = _render(*args)
    c.restore()
    if rot:
        m = lambda q: spin(q, piv, rot)
        r["head"] = (*m(r["head"][:2]), r["head"][2])
        r["collar"] = m(r["collar"])
        for k in ("hands", "ankles", "knees"):
            r[k] = {a: m(q) for a, q in r[k].items()}
        r["arms"] = [(m(a), m(b), m(w), fr) for a, b, w, fr in r["arms"]]
    r.update(hip=piv, rot=rot, who=who, wear=wear, outfit=outfit or p.get("_outfit"), yaw=p["motion_yaw"], x=x, floor=floor)
    if has:
        fig = c.pop_group()
        grounded = not (rot or p.get("_mq_air"))
        if back:                                             # the cloth keeps the caller's yaw, as in rankzero
            p["motion_yaw"] = p["_yaw0"]
        rows = cape_mesh(r, who, p, t, floor if grounded else p.get("_cape_floor"), vel or p.get("_vel", (0., 0.)))
        r["cape"] = rows
        if not back:
            draw_cape(c, rows, who, p, H)
        c.set_source(fig); c.paint()
        if back:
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


# ------------------------------------------------------------------ anime FX (screen or world space)
FORMULAS = ["v = √(2gh)", "F·Δt = mΔv", "∫ f(x) dx", "λ / 2", "Σ 1/n²", "θ = 37°", "x² + y² = r²", "P = IV"]


def _glow_stroke(c, width, col=CYAN, a=1.):
    """stroke the current path as a neon line: wide soft halo + core + white centre."""
    path = c.copy_path()
    c.save()
    c.set_operator(cairo.OPERATOR_SCREEN)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for wk, al, cc in ((5.5, .10, col), (3.0, .22, col), (1.6, .55, col), (.7, .95, I.mix(col, WHITE, .7))):
        c.new_path(); c.append_path(path)
        c.set_source_rgba(*cc, al * a); c.set_line_width(width * wk); c.stroke()
    c.restore()
    c.new_path()


def genius_mode(c, head, t, k=1., layer="front", seed=1):
    """Ben's genius mode around a head (x, y, R) in the current user space. layer 'back' = parts behind the head
    (draw before the character), 'front' = everything else. Nothing is drawn inside 1.2 R of the head centre below
    the hairline, so the face stays clear."""
    if k <= 0:
        return
    hx, hy, R = head
    lw = max(1.2, R * .018)
    # crown orbits: two tilted ellipses above the brow line; back half behind the head
    for j, (cy, rx, ry, rot, spd) in enumerate(((-1.72, 1.55, .30, -.08, .9), (-1.60, 1.85, .22, .12, -.6))):
        a0 = t * spd * 1.6 + j * 2.1
        c.save(); c.translate(hx, hy + cy * R); c.rotate(rot); c.scale(rx * R, ry * R)
        c.new_path()
        if layer == "back":
            c.arc(0, 0, 1, math.pi, math.tau)                                  # upper half (behind the head)
        else:
            c.arc(0, 0, 1, 0, math.pi)                                         # lower half (in front)
        c.restore()
        _glow_stroke(c, lw, a=k * (.85 if layer == "front" else .6))
        # travelling dot on the orbit
        ang = a0 % math.tau
        if (layer == "front") == (math.sin(ang) > 0):
            dx = math.cos(ang) * rx * R; dy = math.sin(ang) * ry * R
            x = hx + dx * math.cos(rot) - dy * math.sin(rot)
            y = hy + cy * R + dx * math.sin(rot) + dy * math.cos(rot)
            c.new_path(); c.arc(x, y, lw * 1.6, 0, math.tau)
            c.save(); c.set_operator(cairo.OPERATOR_SCREEN); c.set_source_rgba(*I.mix(CYAN, WHITE, .6), k); c.fill(); c.restore()
            c.new_path(); c.arc(x, y, lw * 5, 0, math.tau)
            c.save(); c.set_operator(cairo.OPERATOR_SCREEN); c.set_source_rgba(*CYAN, .25 * k); c.fill(); c.restore()
    if layer == "back":
        return
    # side brackets: arcs at 1.5 R left and right
    for sd in (-1, 1):
        c.new_path()
        a = .6 + .1 * math.sin(t * 2 + sd)
        c.arc(hx, hy, 1.55 * R, (math.pi if sd < 0 else 0) - a * sd * 0 - a, (math.pi if sd < 0 else 0) + a)
        _glow_stroke(c, lw * .8, a=k * .7)
    # a calculated trajectory: dotted parabola from the head out to the right with nodes
    c.new_path()
    pts = []
    for i in range(16):
        u = i / 15
        pts.append((hx + R * (1.6 + 2.4 * u), hy - R * (1.0 + 1.2 * u - 1.9 * u * u)))
    shown = int(len(pts) * clamp(k * 1.2))
    for i in range(1, shown):
        if i % 2:
            c.new_path(); c.move_to(*pts[i - 1]); c.line_to(*pts[i]); _glow_stroke(c, lw * .7, a=k)
    for i in (5, 10, 15):
        if i < shown:
            c.new_path(); c.arc(pts[i][0], pts[i][1], lw * 2.4, 0, math.tau); _glow_stroke(c, lw * .6, a=k)
    # a little angle diagram on the left
    ax, ay = hx - R * 2.6, hy - R * .2
    c.new_path(); c.move_to(ax, ay); c.line_to(ax + R * .9, ay); c.move_to(ax, ay); c.line_to(ax + R * .72, ay - R * .55)
    _glow_stroke(c, lw * .7, a=k * .9)
    c.new_path(); c.arc_negative(ax, ay, R * .35, 0, -.65); _glow_stroke(c, lw * .6, a=k * .9)
    # formulas floating around (never over the face)
    rnd = _rand(seed)
    spots = [(-2.45, -1.35), (1.95, -1.75), (2.55, -.45), (-2.65, .35), (-1.2, -2.05), (2.35, .55)]
    c.select_font_face("DejaVu Sans Mono", 0, 1)
    for i, (sx, sy) in enumerate(spots):
        appear = clamp(k * 1.6 - i * .12)
        if appear <= 0:
            continue
        txt = FORMULAS[(i + seed) % len(FORMULAS)]
        fs = R * (.26 if i % 2 else .22)
        c.set_font_size(fs)
        ext = c.text_extents(txt)
        x = hx + sx * R - ext.x_advance / 2 + R * .08 * math.sin(t * 1.3 + i)
        y = hy + sy * R + R * .06 * math.cos(t * 1.1 + i * 2)
        c.new_path(); c.move_to(x, y); c.text_path(txt)
        path = c.copy_path()
        c.save(); c.set_operator(cairo.OPERATOR_SCREEN)
        for wk, al in ((fs * .22, .12), (fs * .10, .28)):
            c.new_path(); c.append_path(path); c.set_source_rgba(*CYAN, al * appear)
            c.set_line_width(wk); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        c.new_path(); c.append_path(path); c.set_source_rgba(*I.mix(CYAN, WHITE, .75), appear); c.fill()
        c.restore()
        _ = rnd


def speed_lines(c, w, h, cx, cy, k, safe, seed=0, n=70, col=(1, 1, 1)):
    """radial anime speed lines in screen space: thin wedges from the frame edge toward (cx, cy), never inside
    radius `safe`."""
    if k <= 0:
        return
    rnd = _rand(seed)
    far = math.hypot(w, h)
    c.save()
    for i in range(n):
        a = rnd.uniform(0, math.tau)
        r0 = safe * rnd.uniform(1.05, 1.6) + (1 - k) * far * .3
        wd = rnd.uniform(.004, .013)
        c.new_path()
        c.move_to(cx + math.cos(a) * r0, cy + math.sin(a) * r0)
        c.line_to(cx + math.cos(a - wd) * far, cy + math.sin(a - wd) * far)
        c.line_to(cx + math.cos(a + wd) * far, cy + math.sin(a + wd) * far)
        c.close_path()
        c.set_source_rgba(*col, rnd.uniform(.45, .9) * k)
        c.fill()
    c.restore()


def impact_frame(img, n=1, centre=None, seed=3, mask=None):
    """2-frame anime impact frame from a rendered PIL RGB frame and the character's alpha mask (PIL 'L').
    n=1: black world with white burst lines, the character in white with black ink lines;
    n=2: red world with pale burst lines, the same white-and-ink character (faces stay white, never red/black)."""
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps
    w, h = img.size
    cx, cy = centre or (w / 2, h / 2)
    lum = ImageOps.autocontrast(img.convert("L"), cutoff=1)
    edges = img.convert("L").filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 34 else 0)
    if mask is None:
        mask = Image.new("L", (w, h), 255)
    m = mask.point(lambda v: 255 if v > 110 else 0)
    if n == 1:
        bg = Image.new("RGB", (w, h), (8, 6, 12))
        ink = lum.point(lambda v: 0 if v < 70 else 255)
        ink = ImageChops.multiply(ink, ImageOps.invert(edges))
        fig = Image.merge("RGB", (ink, ink, ink))
        burst = (255, 255, 255)
    else:
        bg = Image.new("RGB", (w, h), (214, 30, 50))
        ink = lum.point(lambda v: 0 if v < 70 else 255)
        ink = ImageChops.multiply(ink, ImageOps.invert(edges))
        fig = Image.merge("RGB", (ink, ink, ink))
        burst = (255, 236, 226)
    d = ImageDraw.Draw(bg)
    rnd = _rand(seed + n)
    far = math.hypot(w, h)
    for i in range(54):
        a = rnd.uniform(0, math.tau)
        r0 = rnd.uniform(.30, .46) * h
        wd = rnd.uniform(.004, .014)
        d.polygon([(cx + math.cos(a) * r0, cy + math.sin(a) * r0),
                   (cx + math.cos(a - wd) * far, cy + math.sin(a - wd) * far),
                   (cx + math.cos(a + wd) * far, cy + math.sin(a + wd) * far)], fill=burst)
    out = Image.composite(fig, bg, m)
    rim = m.filter(ImageFilter.MaxFilter(9))
    rim = ImageChops.subtract(rim, m)
    out = Image.composite(Image.new("RGB", (w, h), burst), out, rim)
    return out
