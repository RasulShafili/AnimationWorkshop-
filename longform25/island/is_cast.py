"""Island cast + optional ANIME layer (isStyle, 2026-12-21).

The body rig, arm IK and elbow limits, acting poses and hoodie drawing all come from longform25/loser/lo_cast.py,
which is imported unchanged. This module adds:
  * the island cast (BEN, OMAR, ROSIE, MIA, TANK, KAI, MS. PARK), each with its own build and skin tone;
  * a 3D-consistent hair system (locks placed on the head sphere and projected with the same face turn the eyes use),
    so each character has the same hair in every view, and fringe tips that stop above the brows (hair never covers
    the eyes; a safety clip also cuts any hair out of the eye + brow zone);
  * ANIME=True: a skin-coloured cel-shaded head with an ink face. The eyes are larger, with a coloured iris and 2
    white highlights. The eyelids are part of the eye shape (clipped to it, so they can never slide off the eye).
    There are expression extras: sweat drop, blush lines, sparkle eyes, shock-white eyes.
    ANIME=False: the house IFNation head (black/brown ball with the white face) with the same hair designs;
  * FX: genius_mode (glowing blue formula lines around the head), speed_lines, impact_frame (2-frame high contrast).

Hooks: lo_cast._identity, lo_cast.back_view and lo_cast._garment are wrapped IN MEMORY when this module is imported.
They only act while is_cast.draw() is drawing one of OUR characters; every other caller gets the original function.
lo_cast.HOODS gets IS_OMAR / IS_MIA / IS_ROSIE added in memory (they get the hoodie pocket and drawstrings). No file is edited.

Usage:
    import is_cast as K
    K.set_anime(True)
    K.draw(c, "BEN", x, floor, pose, t, emo=..., fx={"sweat"}, genius=0..1)
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for _p in (str(HERE), str(HERE.parent / "loser"), str(HERE.parent / "ifn")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import cairo                                               # noqa: E402
import lo_cast as L                                        # noqa: E402

I = L.I
C, clamp, ease = I.C, I.clamp, I.ease
WHITE = C("ffffff")
INK = C("2b1d24")
CYAN = C("52dcff")

ANIME = True


def set_anime(on=True):
    global ANIME
    ANIME = bool(on)


# ------------------------------------------------------------------ cast
def _b(base, **kw):
    d = L.BUILD[base].copy()
    d.update(kw)
    return d


# skin: anime head colour (mixed tones, none near-black). house: the IFNation ball colour for ANIME=False.
CAST = {
    "BEN": dict(ch="BEN", label="BEN 17", top="2879dc", skin="f2c9a4", house="1b1820", hair="ben", hair_col="5b3524",
                iris="3b7ad8", body=dict(L.BODY["BEN"])),
    "OMAR": dict(ch="IS_OMAR", label="OMAR", top="3f9a55", skin="a8714c", house="3a2a24", hair="omar",
                 hair_col="231a17", iris="6a4026", glasses=True,
                 body=_b("stocky_short", height=1.34, shoulder_w=.27, belly=.85, hip_w=.33, arm_thick=.088,
                         leg_thick=.084, leg_len_ratio=.33, posture=.05, head_scale=1.04)),
    "ROSIE": dict(ch="IS_ROSIE", label="ROSIE 14", top="ee7fb0", skin="f1c7a3", house="1b1820", hair="rosie",
                  hair_col="5b3524", iris="3b7ad8", body=_b("teen_girl", height=1.30)),
    "MIA": dict(ch="IS_MIA", label="MIA", top="8b63c8", skin="c48a60", house="3a2a24", hair="mia", hair_col="2a1a16",
                iris="4f2d1d", sketchbook=True,
                body=_b("teen_girl", height=1.38, shoulder_w=.172, hip_w=.19, arm_thick=.056, leg_thick=.05,
                        leg_len_ratio=.40)),
    "TANK": dict(ch="IS_TANK", label="TANK", top="d9443a", skin="7c4b32", house="3a2a24", hair="tank",
                 hair_col="1e1614", iris="4a2a1a",
                 body=_b("muscular", height=1.62, shoulder_w=.40, belly=.25, hip_w=.30, arm_thick=.13, leg_thick=.115,
                         leg_len_ratio=.35, head_scale=.95)),
    "KAI": dict(ch="IS_KAI", label="KAI", top="b99b6b", pants="6e5c47", shoes="7a5236", skin="d69b6e",
                house="1b1820", hair="kai", hair_col="efebe4", iris="5d7c86",
                body=_b("elderly_small", height=1.46, shoulder_w=.2, belly=.12, hip_w=.2, arm_thick=.058,
                        leg_thick=.054, posture=.55)),
    "PARK": dict(ch="IS_PARK", label="MS. PARK", top="9b3d52", pants="3a3346", shoes="4a3a36", skin="edc29e",
                 house="1b1820", hair="park", hair_col="2a2128", iris="3a2420", body=_b("adult_woman", height=1.58)),
}
MALE = {"BEN", "OMAR", "TANK", "KAI"}
for _w in MALE:                                   # owner 2026-12-21: boys/men 5 % broader shoulders
    CAST[_w]["body"] = dict(CAST[_w]["body"], shoulder_w=CAST[_w]["body"]["shoulder_w"] * 1.05)
# owner 2026-12-21: eyes 20-25 % smaller than the first anime test (1.14 x 1.30 of the house eye) -> near house size
EYE_X = {"m": 1.03, "f": 1.05}
EYE_Y = {"m": 1.02, "f": 1.08}


def eye_k(who):
    g = "m" if who in MALE else "f"
    return EYE_X[g], EYE_Y[g]


ORDER = ["BEN", "OMAR", "ROSIE", "MIA", "TANK", "KAI", "PARK"]
BY_CH = {s["ch"]: k for k, s in CAST.items()}
HEIGHT = {k: L.M(s["body"]["height"]) for k, s in CAST.items()}
L.HOODS.update({"IS_OMAR", "IS_MIA", "IS_ROSIE"})
_CH = {}


def ch_for(who, anime=None):
    a = ANIME if anime is None else anime
    key = (who, a)
    if key not in _CH:
        s = CAST[who]
        hair = "curly" if (who == "BEN" and not a) else None          # house Ben keeps the house curl ring
        _CH[key] = I.Ch(s["ch"], s["top"], pants=s.get("pants", "2b2b41"), shoes=s.get("shoes", "ece9ea"), hair=hair,
                        hair_col=s["hair_col"], head=s["skin"] if a else s["house"])
    return _CH[key]


def height(who, scale=1.):
    return HEIGHT[who] * scale


_CUR = {}


def draw(c, who, x, floor, pose=None, t=0., scale=1., view="front", anime=None, **kw):
    """Draw a cast member. Face extras go in the pose or kw: emo, mouth, blink, look, fx={'sweat','blush','sparkle',
    'shockwhite'}, genius=0..1 (Ben's glowing eyes; draw genius_mode() around him for the lines)."""
    a = ANIME if anime is None else anime
    s = CAST[who]
    p = dict(pose or {})
    for k in ("emo", "mouth", "blink", "look", "fx", "genius", "face"):
        if k in kw:
            p[k] = kw.pop(k)
    p.setdefault("motion_yaw", math.asin(clamp(p.get("face", 0.), -1, 1)))
    p["stage"] = 0
    p.setdefault("outfit", "hoodie")
    prev = dict(_CUR)
    _CUR.clear()
    _CUR.update(who=who, anime=a, p=p, t=t, spec=s, back=(view == "back"))
    try:
        r = L.draw(c, s["ch"] if who != "BEN" else "BEN", x, floor, p, t, scale, view, ch=ch_for(who, a),
                   build=s["body"], **kw)
    finally:
        _CUR.clear()
        _CUR.update(prev)
    if s.get("sketchbook") and r and view != "back" and p.get("book", True):
        _sketchbook(c, ch_for(who, a), r, p)
    return r


# ------------------------------------------------------------------ geometry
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


D = math.radians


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


# ------------------------------------------------------------------ hair designs (degrees; λ 0 = face centre)
def _hair_model(kind):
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
    elif kind == "omar":
        cap = (1.045, [(0, 60), (40, 54), (80, 26), (110, 6), (180, -14)])
        for i, lam in enumerate((-40, -22, -4, 14, 32)):
            locks.append(dict(k="drape", lam=lam, phi=66, phi2=53, w=.22, curl=.22, r=1.06, bulge=.03))
        rnd = _rand(3)
        for i in range(14):
            lam = -180 + i * 360 / 14
            if abs(lam) > 40:
                locks.append(dict(k="spike", lam=lam, phi=55 + rnd.uniform(-8, 8), len=.09, w=.22, up=.3, curl=.2))
        for lam in range(144, 230, 14):
            locks.append(dict(k="drape", lam=lam, phi=-6, phi2=-18, w=.16, curl=.04, r=1.02, bulge=.0))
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


_MODELS = {}


def _model(kind):
    if kind not in _MODELS:
        m = _hair_model(kind)
        if m:                      # a spike must grow from the hair cap, never from bare skin (Mia/Kai cheek blobs v1)
            hl = m["cap"][1]
            m["locks"] = [lk for lk in m["locks"] if lk["k"] != "spike"
                          or lk["phi"] >= _interp(hl, abs(((lk["lam"] + 180) % 360) - 180)) - 2]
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
    for i in range(nl):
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


def _eye_zones(p, anime, who="BEN"):
    """(cx, cy, rx, ry) per visible eye INCLUDING the brow: the hair may never enter these."""
    vis, eyes = I.eye_geom(dict(p, emo="neutral"))              # zone from the neutral eye: no fringe bite on shock
    out = []
    for side, ex, ey, rx, ry, tilt in eyes:
        kx, ky = eye_k(who) if anime else (1., 1.)
        RX, RY = rx * kx, ry * ky
        out.append((ex, ey - RY * .25, RX * 1.18, RY * 1.25 + .1))
    return out


def _draw_hair(c, who, p, layer, anime, back=False):
    s = CAST[who]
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
    ink = C("6f6a66") if white_hair else (INK if anime else I.dark(col, .45))
    olw = .055 if anime else .03
    shade = I.mix(col, C("8a8f9c"), .35) if white_hair else I.dark(col, .28)
    light = I.mix(col, WHITE, .10) if white_hair else I.mix(col, C("ffe9d6"), .30)
    c.save()
    if layer == "front" and not back:                             # safety: no hair inside the eye + brow zones
        c.new_path()
        c.rectangle(-4, -4, 8, 8)
        for (ex, ey, rx, ry) in _eye_zones(p, anime, who):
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
    if anime:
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
    n = 2.3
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
    if emo == "confident":
        e.update(lid=.40, slant=0., brow_tilt=.02)
    if emo == "blush":
        e.update(brow_tilt=-.06)
    if emo == "laughcry":
        e["tears"] = True
    return emo, fx, e


def _anime_face(c, who, p, t):
    s = CAST[who]
    skin = C(s["skin"])
    iris_col = C(s["iris"])
    genius = clamp(p.get("genius", 0.))
    if genius > 0:
        iris_col = I.mix(iris_col, C("39d6ff"), genius)
    hair_col = C(s["hair_col"])
    emo, fx, e = _emo_info(p)
    openness = 1 - clamp(p.get("blink", 0.))
    look_x, look_y = (clamp(v, -1., 1.) for v in p.get("look", (0., 0.)))
    th = _theta(p)
    f = th / .93
    vis, eyes = I.eye_geom(p)
    if vis <= .01:
        return
    c.save()
    c.new_path(); c.arc(0, 0, .985, 0, math.tau); c.clip()           # features never poke out of the head outline
    if vis < 1:
        c.push_group()
    MQ = L._mq()
    ink = INK
    male = who in MALE
    kx, ky = eye_k(who)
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
                L._stroke(c, [(x0 + .03 * side, y0 - .045), (x0 - .03 * side, y0 + .045)], C("c8405c"), .022)
        # brows
        bcol = I.dark(hair_col, .15) if sum(hair_col) < 2.4 else C("ece8e2")
        bout = C("8d8780") if sum(hair_col) >= 2.4 else None
        if male:     # owner 2026-12-21: thicker, straighter, lower brows on boys and men
            by = ey - RY * 1.0 - .075 - e["brow_up"]
            inner = (ex - side * RX * .84, by + e["brow_tilt"] * 1.1)
            outer = (ex + side * RX * .92, by - .01 - e["brow_tilt"] * .35)
            mid = ((inner[0] + outer[0]) / 2, min(inner[1], outer[1]) - .018)
            _taper(c, inner, mid, outer, .088, .05, bcol, bout)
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
            L._stroke(c, [d, (d[0] + side * .07, d[1] - .06)], ink, .04)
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
            L._stroke(c, list(lid_line), ink, .075)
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
        L._stroke(c, [(nx + .01 * math.copysign(1, f or 1), .20), (nx - .025 * math.copysign(1, f or 1), .28)],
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


def _glasses(c, p, anime):
    vis, eyes = I.eye_geom(p)
    if vis <= .01 or not eyes:
        return
    th = _theta(p)
    frame = C("2b2b30") if anime else C("cfc8dc")
    lens = []
    for side, ex, ey, rx, ry, tilt in eyes:
        RX, RY = (rx * 1.08, ry * 1.08) if anime else (rx, ry)
        w, h = RX * 1.22 + .05, RY * 1.0 + .06
        lens.append((side, ex, ey + RY * .12, w, h))
        I.rrect(c, ex - w, ey + RY * .12 - h, 2 * w, 2 * h, min(w, h) * .45)
        c.set_source_rgba(1, 1, 1, .14 if anime else .10); c.fill_preserve()
        c.set_source_rgb(*frame); c.set_line_width(.05); c.stroke()
        L._stroke(c, [(ex - w * .5, ey - h * .25), (ex - w * .1, ey - h * .65)], WHITE, .03, .5)
    if len(lens) == 2:
        a, b = sorted(lens, key=lambda q: q[1])
        L._stroke(c, [(a[1] + a[3], a[2] - a[4] * .3), (b[1] - b[3], b[2] - b[4] * .3)], frame, .045)
    for side, ex, ey, w, h in lens:
        ear = side * math.pi / 2 + th
        if math.cos(ear) > -.05:
            exr = .97 * math.sin(ear)
            x0 = ex + (w if exr > ex else -w)
            if abs(exr - x0) > .05:
                L._stroke(c, [(x0, ey - h * .3), (exr, ey - h * .15)], frame, .04)


def _marks(c, p, back):
    """expression extras around the head (never on the eyes)."""
    if back:
        return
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
            L._stroke(c, [(math.cos(a) * 1.50, math.sin(a) * 1.50), (math.cos(a) * 1.74, math.sin(a) * 1.74)],
                      INK, .05)
    if "sparkle" in fx:
        for (x, y, r) in ((-1.28, -.62, .13), (1.30, -.42, .10), (1.18, -1.0, .07)):
            _star(c, x, y, r, C("fff3a6"))
            _star(c, x, y, r * .5, WHITE)


def _identity_hook(c, name, f, behind):
    who = BY_CH.get(name)
    if not _CUR or who is None or _CUR.get("who") != who:
        return _orig_identity(c, name, f, behind)
    p, a, back = _CUR["p"], _CUR["anime"], _CUR["back"]
    if behind:
        if not (who == "BEN" and not a):
            _draw_hair(c, who, p, "back", a, back)
        return
    if a:
        _skin_ball(c, C(CAST[who]["skin"]), who in MALE)
        _anime_face(c, who, p, _CUR["t"])
    if CAST[who].get("glasses"):
        _glasses(c, p, a)
    if not (who == "BEN" and not a):
        _draw_hair(c, who, p, "front", a)
    _marks(c, p, back)


def _back_hook(c, ch, p):
    who = BY_CH.get(ch.name)
    if not _CUR or who is None or _CUR.get("who") != who:
        return _orig_back(c, ch, p)
    a = _CUR["anime"]
    if who == "BEN" and not a:
        return _orig_back(c, ch, p)
    cx, top, by, bot, hw = L._torso_units(p)
    c.new_path(); c.rectangle(cx - hw * .80, top + .02, hw * 1.60, bot - top - .28)
    c.set_source_rgb(*ch.top); c.fill()
    if a:
        _skin_ball(c, ch.head, who in MALE)
    else:
        I.glossy_ball(c, 0, 0, 1.0, ch.head)
    _draw_hair(c, who, _CUR["p"], "front", a, back=True)
    if who not in ("KAI", "PARK"):
        I.ell(c, cx, 1.10, .78, .30); I.fill_line(c, I.dark(ch.top, .10), .03, I.dark(ch.top, .40))
        I.ell(c, cx, 1.04, .52, .14); c.set_source_rgba(*I.dark(ch.top, .35), .6); c.fill()


def _garment_hook(c, ch, p, b, f, w, v, top, bot):
    _orig_garment(c, ch, p, b, f, w, v, top, bot)
    who = BY_CH.get(ch.name)
    if not _CUR or who not in ("TANK", "KAI", "PARK") or _CUR.get("who") != who or _CUR.get("back"):
        return
    left, right = [b["belly"] * (.081 + .066 * s * f) for s in (-1, 1)]
    c.save()
    c.new_path()
    c.move_to(-w, top + .06)
    c.curve_to(-w, top - .024, w, top - .024, w, top + .06)
    c.curve_to(w + right, top + .155, v + right, bot, v - .012, bot)
    c.line_to(-v + .012, bot)
    c.curve_to(-v - left, bot, -w - left, top + .155, -w, top + .06)
    c.close_path()
    c.clip()
    mid = f * (w * .57 + right * .32 + left * .32)
    if who == "TANK":                                  # football jersey: V collar, shoulder stripes, number 1
        L._stroke(c, [(mid - .05, top + .005), (mid, top + .05), (mid + .05, top + .005)], WHITE, .012)
        for sd in (-1, 1):
            L._stroke(c, [(sd * w * .78, top + .03), (sd * w * .98, top + .11)], WHITE, .016)
        c.select_font_face("DejaVu Sans", 0, 1)
        c.set_font_size(.16)
        ext = c.text_extents("1")
        c.move_to(mid - ext.x_advance / 2, top + .23)
        c.text_path("1")
        c.set_source_rgb(*WHITE); c.fill_preserve()
        c.set_source_rgb(*I.dark(ch.top, .45)); c.set_line_width(.004); c.stroke()
    elif who == "KAI":                                 # castaway shirt: patches, frayed hem, rope belt
        for (u, vv, pw, ph, col) in ((-.55, .35, .05, .05, "8e7448"), (.42, .62, .045, .04, "a58f6a")):
            I.rrect(c, mid + u * w, top + vv * (bot - top), pw, ph, .008)
            I.fill_line(c, C(col), .003, I.dark(C(col), .35))
            for j in range(3):
                x0 = mid + u * w + .008 + j * pw / 3
                L._stroke(c, [(x0, top + vv * (bot - top) - .004), (x0, top + vv * (bot - top) + .006)], INK, .003)
        for j in range(9):
            x0 = -v + j * 2 * v / 8
            c.new_path(); c.move_to(x0 - .02, bot + .01); c.line_to(x0, bot - .028); c.line_to(x0 + .02, bot + .01)
            c.close_path(); c.set_source_rgb(*I.dark(ch.pants, .1)); c.fill()
        L._stroke(c, [(-v, bot - .06), (v, bot - .06)], C("c9a76a"), .014)
        L._stroke(c, [(mid + .02, bot - .06), (mid + .035, bot - .02)], C("c9a76a"), .008)
    elif who == "PARK":                                # cardigan front (lo_cast.cardigan, as Pim's)
        c.translate(mid * .56, top - .135)
        c.scale(.15, (bot - top) / 2.5)
        L.cardigan(c, ch, dict(p, head_x=0))
    c.restore()


def _sketchbook(c, ch, r, p):
    """Mia's sketchbook in her near hand, hanging at her side (a hand ball is redrawn over its edge)."""
    hands = r.get("hands") or {}
    if not hands:
        return
    h = r["h"]
    yaw = p.get("motion_yaw", 0.)
    far, near = I._limb_order(yaw)
    lab = p.get("book_hand", near if abs(math.sin(yaw)) > .12 else "r")
    hx, hy = hands[lab]
    w, hh = .11 * h, .145 * h
    sd = 1 if hx >= r["head"][0] else -1
    x0, y0 = hx - w * .5 + sd * .01 * h, hy - hh * .25
    c.save()
    I.rrect(c, x0, y0, w, hh, .008 * h)
    I.fill_line(c, C("2f6e8f"), .004 * h, C("16384a"))
    I.rrect(c, x0 + .012 * h, y0 + .02 * h, w - .024 * h, hh - .04 * h, .004 * h)
    c.set_source_rgb(*C("f6f0e2")); c.fill()
    L._stroke(c, [(x0 + .02 * h, y0 + .06 * h), (x0 + .05 * h, y0 + .045 * h), (x0 + .085 * h, y0 + .07 * h)],
              C("3c6f50"), .004 * h)
    for j in range(5):
        I.ell(c, x0 + .012 * h + j * (w - .024 * h) / 4, y0 + .004 * h, .005 * h, .007 * h)
        c.set_source_rgb(*C("8a8f99")); c.fill()
    c.restore()
    I._mitten(c, ch, hx, hy, h * (r.get("arm_k", 1.)), 0)


_orig_identity = L._identity
_orig_back = L.back_view
_orig_garment = L._garment
L._identity = _identity_hook
L.back_view = _back_hook
L._garment = _garment_hook


# ------------------------------------------------------------------ FX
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


FORMULAS = ["v = √(2gh)", "F·Δt = mΔv", "∫ f(x) dx", "λ / 2", "Σ 1/n²", "θ = 37°", "x² + y² = r²", "P = IV"]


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
