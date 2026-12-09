"""Reference-style 2D library (refs_watch/INFINITE_IQ_STYLE.md): black round heads with big white eyes and a warm rim light,
capsule torsos in clothing colour, thin stick limbs; muted detailed sets rendered once, blurred (depth of field), cropped per
frame by the camera; glass stat panels, tags, captions with one lime keyword, dust, vignette.
World units = pixels of a 1920x1080 frame at zoom 1. Characters: draw_char(c, ch, x, y_feet, h, pose)."""
import cairo, math, random, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
W, H = 1920, 1080
INK = (.07, .07, .09)
FONT = "Montserrat XB"
SYM_FONT = "DejaVu Sans"
SYMS = set("∞✓✗→←↑↓★♪♫🔒⚠◀▶")


def C(h, a=None):
    h = h.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (r, g, b) if a is None else (r, g, b, a)


def mix(a, b, t): return tuple(a[i] * (1 - t) + b[i] * t for i in range(min(len(a), len(b))))
def lerp(a, b, t): return a + (b - a) * t
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)


def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_path()
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.arc(x + w - r, y + r, r, 1.5 * math.pi, 0)
    c.arc(x + w - r, y + h - r, r, 0, .5 * math.pi); c.arc(x + r, y + h - r, r, .5 * math.pi, math.pi); c.close_path()


def fill(c, col, a=1.):
    c.set_source_rgba(*col[:3], a if len(col) == 3 else col[3]); c.fill()


def line(c, pts, col, w, cap=cairo.LINE_CAP_ROUND):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.set_source_rgba(*col[:3], 1 if len(col) == 3 else col[3]); c.set_line_width(w); c.set_line_cap(cap)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()


def ell(c, x, y, rx, ry, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()


# ---------------------------------------------------------------- characters
class Ch:
    def __init__(s, name, h, top, top2, pants, shoes, hair, hair_col, rim="f2a15e", sleeves="long", kind="boy", extra=None, headk=1.0):
        s.headk = headk
        s.name, s.h, s.top, s.top2, s.pants, s.shoes = name, h, C(top), C(top2), C(pants), C(shoes)
        s.hair, s.hair_col, s.rim, s.sleeves, s.kind, s.extra = hair, C(hair_col), C(rim), sleeves, kind, extra or {}


MAX = Ch("MAX", 360, "3b6fd6", "2c55a8", "2c3550", "f2f2f2", "messy", "4a2e1e", kind="boy", extra={"hoodie": 1, "chad": 1})
JAY = Ch("JAY", 350, "f08a2c", "c86a1a", "3a3a44", "d8382e", "spiky", "6a3a1c", kind="boy", extra={"cap": "c8302a", "hoodie": 1})
LILY = Ch("LILY", 345, "9b5bd4", "7a3fb0", "2b2440", "f07aa8", "pony", "5a2e1a", sleeves="short", kind="girl", extra={"skirt": "4a3a7a", "clip": "ffd34a"})
KAI = Ch("KAI", 365, "23242a", "3a3c46", "1c1c22", "f4f4f4", "quiff", "1a1a22", kind="boy", extra={"jacket": 1, "shades": 1})
MOM = Ch("MOM", 385, "c25a7a", "9c4560", "2e3048", "6a4a3a", "bun", "6a3a22", kind="woman", extra={"cardigan": 1})
PRINCIPAL = Ch("PRINCIPAL", 395, "e8e4dc", "c8c2b8", "3a3e4e", "2a1e18", "bald", "000000", kind="man", extra={"tie": "b02a3a", "glasses": 1})
SIS = Ch("SIS", 255, "f2c94c", "d8a838", "5a7ad0", "e85a7a", "pigtails", "5a2e1a", sleeves="short", kind="girl")
# younger Maxes / kid Jay (bigger heads), adults for the life story
MAX_TOD = Ch("MAX", 165, "7aa8f0", "5a88d0", "7aa8f0", "f2f2f2", "messy", "4a2e1e", sleeves="short", kind="boy", headk=1.6)
MAX_KID = Ch("MAX", 225, "3b6fd6", "2c55a8", "2c3550", "f2f2f2", "messy", "4a2e1e", sleeves="short", kind="boy", headk=1.32)
MAX_10 = Ch("MAX", 290, "3b6fd6", "2c55a8", "2c3550", "f2f2f2", "messy", "4a2e1e", kind="boy", extra={"hoodie": 1}, headk=1.14)
JAY_KID = Ch("JAY", 220, "f08a2c", "c86a1a", "3a3a44", "d8382e", "spiky", "6a3a1c", sleeves="short", kind="boy", extra={"cap": "c8302a"}, headk=1.32)
DAD = Ch("DAD", 395, "4a8a6a", "3a6a52", "2a2e3a", "3a2a20", "short", "2a1c14", kind="man", extra={"glasses": 1})
DOCTOR = Ch("DOCTOR", 390, "5ab8a8", "3a9888", "5ab8a8", "f4f4f4", "bald", "000000", kind="man", extra={"cap": "5ab8a8"})
NURSE = Ch("NURSE", 370, "e88ab0", "c86a90", "e88ab0", "f4f4f4", "bun", "3a2416", kind="woman")
GRANDMA = Ch("GRANDMA", 340, "8a6ab0", "6a4a90", "3a3a48", "6a4a3a", "bun", "d8d8d8", kind="woman", extra={"glasses": 1, "cardigan": 1})


def draw_baby(c, x, y, s=120, p=None, t=None, blanket="8ab4ee"):
    """swaddled baby (reference style): blanket capsule + black round head with a curl; x, y = centre of the bundle"""
    p = p or {}; R = s * .3; hx, hy = x, y - s * .42
    c.new_path(); rrect(c, x - s * .32, y - s * .5, s * .64, s * 1.0, s * .3); fill(c, C(blanket))
    c.new_path(); c.arc(hx, hy, R * 1.25, math.pi, 0); fill(c, mix(C(blanket), (1, 1, 1), .25))       # hood
    line(c, [(x - s * .3, y - s * .05), (x + s * .3, y + s * .25)], mix(C(blanket), (1, 1, 1), .5), s * .03)
    for k in range(5): c.new_path(); c.arc(x - s * .15 + k * s * .08, y + s * .1 + (k % 2) * s * .1, s * .015, 0, 7); fill(c, (1, 1, 1, .7))
    c.new_path(); c.arc(hx, hy, R, 0, 7); fill(c, INK)
    c.save(); c.new_path(); c.arc(hx, hy, R, 0, 7); c.clip(); c.new_path(); c.arc(hx, hy, R, 0, 7); c.arc_negative(hx - R * .16, hy - R * .02, R * .97, 7, 0); fill(c, C("f2a15e"), .9); c.restore()
    line(c, [(hx, hy - R), (hx + R * .2, hy - R * 1.25), (hx + R * .05, hy - R * 1.35)], INK, s * .03)
    ch = Ch("BABY", s, "000000", "000000", "000000", "000000", "bald", "000000")
    _face(c, ch, hx, hy, R, dict(face=0, **p), t)
    if p.get("blush", 1):
        for sd in (-1, 1): c.new_path(); c.arc(hx + sd * R * .55, hy + R * .3, R * .12, 0, 7); fill(c, (1, .45, .5, .5))


EXTRA_COLS = ["5a9e6a", "d8a04a", "6a7ad8", "c86a6a", "4ab0b0", "a06ad0", "e0c060", "7a8a9a", "d07aa0", "4a7a5a", "b0704a", "6aa0d0"]
EXTRA_HAIR = ["messy", "spiky", "pony", "bun", "short", "pigtails", "quiff", "short"]


def extra(i, h=None):
    r = random.Random(i * 31 + 7); hair = EXTRA_HAIR[i % len(EXTRA_HAIR)]
    kind = "girl" if hair in ("pony", "bun", "pigtails") else "boy"
    return Ch(f"X{i}", h or r.uniform(335, 365), EXTRA_COLS[i % len(EXTRA_COLS)], EXTRA_COLS[(i + 5) % len(EXTRA_COLS)],
              r.choice(["2c3550", "3a3a44", "4a3a2a", "2a4a5a"]), r.choice(["f2f2f2", "2a2a2a", "c8302a", "4a6ad0"]), hair,
              r.choice(["3a2416", "5a3420", "1e1a18", "7a4a22", "a8682a"]), sleeves=r.choice(["long", "short"]), kind=kind,
              extra={"skirt": EXTRA_COLS[(i + 3) % 12]} if kind == "girl" and i % 2 else {})


# pose: dict with keys (all optional)
#  face: -1 left / 0 front / 1 right (eye direction + rim), look: (dx, dy) pupil offset -1..1, expr, mouth, blink 0..1
#  la, ra: (upper angle, elbow angle) radians from straight down; positive = outward (away from body centre)
#  ll, rl: (hip angle, knee bend) hip positive = toward facing direction; knee bend positive = foot goes back
#  lean: torso lean (rad, positive = toward +x), bob: vertical offset px, sit: 0..1
#  hold: {"r": fn(c, hand_xy, ang)} props in hands
def pose(**k): return k


def ik(sh, tgt, up, lo, side, bend=1):
    """two-bone IK: angles (a1, a2) in the _arm convention so the hand reaches tgt; of the two elbow solutions the LOWER
    one is used (elbows hang down, like real arms), bend=-1 picks the higher one"""
    dx, dy = tgt[0] - sh[0], tgt[1] - sh[1]; d = clamp(math.hypot(dx, dy), abs(up - lo) + 1e-3, up + lo - 1e-3)
    base = math.atan2(dx, dy)                               # angle from straight down, + toward +x
    k = math.acos(clamp((up * up + d * d - lo * lo) / (2 * up * d), -1, 1))
    cands = []
    for a1 in (base + k, base - k):
        ex, ey = sh[0] + math.sin(a1) * up, sh[1] + math.cos(a1) * up; cands.append((ey, a1, ex))
    cands.sort(reverse=bend > 0); ey, ang1, ex = cands[0]
    ang2 = math.atan2(tgt[0] - ex, tgt[1] - ey)
    return ang1 * side, (ang2 - ang1) * side


RING_COL = (1.0, .78, .25)
RING = [1.]          # default ring alpha for everyone; shots before the rings exist set RING[0] = 0


def wrist_ring(c, e, hnd, s, a=1., t=0.):
    """timecoin: gold ring of light around the wrist (years left)"""
    if a <= 0: return
    wx, wy = mix(e, hnd, .74); ang = math.atan2(hnd[1] - e[1], hnd[0] - e[0])
    glow(c, wx, wy, .06 * s, "ffc84a", .55 * a * (.85 + .15 * math.sin(t * 5)))
    c.save(); c.translate(wx, wy); c.rotate(ang); c.new_path(); ell(c, 0, 0, .012 * s, .034 * s)
    c.set_source_rgba(*RING_COL, a); c.set_line_width(max(2.5, .011 * s)); c.stroke()
    c.new_path(); ell(c, 0, 0, .006 * s, .03 * s); c.set_source_rgba(1, .97, .8, .8 * a); c.set_line_width(max(1, .004 * s)); c.stroke(); c.restore()


def _arm(c, ch, sh, a, side, s, sleeve_col, thick=1., ring=0., t=0.):
    up, lo = .175 * s, .16 * s
    if isinstance(a, tuple) and len(a) == 3 and a[0] == "to": a = ik(sh, (a[1], a[2]), up, lo, side)
    a1, a2 = a
    ang1 = a1 * side; ang2 = (a1 + a2) * side
    e = (sh[0] + math.sin(ang1) * up, sh[1] + math.cos(ang1) * up)
    hnd = (e[0] + math.sin(ang2) * lo, e[1] + math.cos(ang2) * lo)
    if ch.sleeves == "long":
        line(c, [sh, e, hnd], sleeve_col, .05 * s * thick)
        line(c, [mix(e, hnd, .82), hnd], INK, .03 * s)
    else:
        line(c, [sh, e, hnd], INK, .03 * s)
        line(c, [sh, mix(sh, e, .55)], sleeve_col, .056 * s)
    c.new_path(); c.arc(hnd[0], hnd[1], .024 * s, 0, 7); fill(c, INK)
    if ring: wrist_ring(c, e, hnd, s, ring, t or 0.)
    return hnd, ang2


def _leg(c, ch, hip, l, f, s, col, ts=1.):
    th, sh_ = .19 * s * ts, .185 * s
    a1, kb = l; d = f if f != 0 else 1
    k = (hip[0] + math.sin(a1) * th * d, hip[1] + math.cos(a1) * th)
    a2 = a1 - kb
    ft = (k[0] + math.sin(a2) * sh_ * d, k[1] + math.cos(a2) * sh_)
    line(c, [hip, k, ft], col, .036 * s)
    c.save(); c.translate(ft[0] + .022 * s * d, ft[1] + .008 * s); c.rotate(-a2 * d * .6 if kb > .3 else 0)
    c.scale(.05 * s, .026 * s); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); fill(c, ch.shoes)
    return ft


CHAD_POLY = [(-.93, -.62), (-.7, -1.06), (.7, -1.06), (.93, -.62), (1.0, .18), (.86, .74), (.46, 1.2), (-.46, 1.2), (-.86, .74), (-1.0, .18)]


def _ray_poly(th, poly):
    dx, dy = math.cos(th), math.sin(th); best = 1.
    for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
        ex, ey = bx - ax, by - ay; den = dx * ey - dy * ex
        if abs(den) < 1e-9: continue
        t = (ax * ey - ay * ex) / den; u = (ax * dy - ay * dx) / den
        if t > 0 and 0 <= u <= 1: best = t
    return best


def head_path(c, hx, hy, R, kc, f=0, sx=0.):
    """round head (kc=0) morphing into the reference 'chad' head: flat cheeks, angled jaw, wide flat chin (kc=1)"""
    c.new_path()
    for k in range(48):
        th = k / 48 * 2 * math.pi; rr = lerp(1., _ray_poly(th, CHAD_POLY), kc)
        px, py = math.cos(th) * rr, math.sin(th) * rr
        if f and py > .2: px += f * .1 * kc * (py - .2)               # chin a bit forward in profile
        (c.line_to if k else c.move_to)(hx + sx + px * R, hy + py * R)
    c.close_path()


def _pompadour(c, hx, hy, R, f, col, a=1.):
    """swept-back volume hair of the reference (height at the front, side part); mirrored by facing"""
    d = f or 1; hi = mix(col, (1, 1, 1), .25)
    P = lambda x, y: (hx + x * d * R, hy + y * R)
    c.push_group(); c.new_path(); c.move_to(*P(-.98, -.42))
    c.curve_to(*P(-1.1, -1.0), *P(-.75, -1.5), *P(-.15, -1.62))
    c.curve_to(*P(.35, -1.72), *P(.95, -1.62), *P(1.1, -1.25))
    c.curve_to(*P(1.12, -.95), *P(1.04, -.7), *P(.97, -.52))
    c.curve_to(*P(.75, -.8), *P(.35, -.9), *P(-.05, -.88))
    c.curve_to(*P(-.45, -.86), *P(-.8, -.7), *P(-.98, -.42)); c.close_path(); fill(c, col)
    for k in range(3):                                      # smooth swept strands
        c.new_path(); c.move_to(*P(-.7 + k * .15, -.95 - k * .12)); c.curve_to(*P(-.3 + k * .1, -1.45 - k * .03), *P(.4, -1.6 + k * .06), *P(.92 - k * .04, -1.3 + k * .12))
        c.set_source_rgba(*hi, 1); c.set_line_width(R * (.06 - k * .012)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a)


def _hair_back(c, ch, hx, hy, R, f):
    col = ch.hair_col
    if ch.hair == "pony":
        side = -f if f else -1
        c.new_path(); c.move_to(hx + side * R * .55, hy - R * .55)
        c.curve_to(hx + side * R * 1.5, hy - R * .3, hx + side * R * 1.45, hy + R * .9, hx + side * R * 1.05, hy + R * 1.25)
        c.curve_to(hx + side * R * 1.15, hy + R * .5, hx + side * R * .9, hy - R * .1, hx + side * R * .4, hy - R * .2); c.close_path(); fill(c, col)
    if ch.hair == "pigtails":
        for sd in (-1, 1): ell(c, hx + sd * R * 1.08, hy + R * .15, R * .32, R * .48, sd * .3); fill(c, col)
    if ch.hair == "bun": c.new_path(); c.arc(hx - f * R * .1, hy - R * 1.12, R * .42, 0, 7); fill(c, col)
    if ch.hair == "braids":                                 # strength: Tess — two plaits hanging to the shoulders
        for sd in ((-1, 1) if f == 0 else (-f,)):
            for k in range(4): ell(c, hx + sd * R * (1.0 - k * .03), hy + R * (.1 + k * .32), R * .2, R * .2, 0); fill(c, col)
            c.new_path(); c.arc(hx + sd * R * .92, hy + R * 1.38, R * .09, 0, 7); fill(c, C("e85a7a"))


def _hair_front(c, ch, hx, hy, R, f):
    col = ch.hair_col; hi = mix(col, (1, 1, 1), .22)
    def cap(y0=-.35, sweep=0):
        c.new_path(); c.arc(hx, hy, R * 1.03, math.pi * (1.08), math.pi * 1.92)
        c.curve_to(hx + R * .6, hy + R * (y0 - .05), hx - R * .2 + sweep, hy + R * (y0 + .1), hx - R * 1.0, hy + R * (y0 + .25)); c.close_path(); fill(c, col)
    h = ch.hair
    if h == "messy":
        cap(-.4, f * R * .2)
        for k, (dx, dy, r) in enumerate(((-.6, -.78, .3), (-.15, -.98, .32), (.35, -.92, .3), (.72, -.62, .24))):
            ell(c, hx + dx * R, hy + dy * R, r * R, r * .8 * R, .4 * k); fill(c, col)
        line(c, [(hx - R * .2, hy - R * .82), (hx + R * .25, hy - R * .9)], hi, R * .06)
    elif h == "spiky":
        for k in range(6):
            a = math.pi * (1.05 + .9 * k / 5); b = math.pi * (1.05 + .9 * (k + .5) / 5); d = math.pi * (1.05 + .9 * (k + 1) / 5)
            c.new_path(); c.move_to(hx + math.cos(a) * R * .92, hy + math.sin(a) * R * .92)
            c.line_to(hx + math.cos(b) * R * 1.42, hy + math.sin(b) * R * 1.42); c.line_to(hx + math.cos(d) * R * .92, hy + math.sin(d) * R * .92); c.close_path(); fill(c, col)
        cap(-.45)
    elif h in ("pony", "pigtails", "braids"):
        cap(-.32, -f * R * .3)
        if ch.extra.get("clip"): c.new_path(); rrect(c, hx + R * .35, hy - R * .72, R * .32, R * .14, R * .06); fill(c, C(ch.extra["clip"]))
    elif h == "quiff":
        cap(-.42)
        c.new_path(); c.move_to(hx - R * .7, hy - R * .7); c.curve_to(hx - R * .4, hy - R * 1.55, hx + R * .9 * (f or 1), hy - R * 1.5, hx + R * 1.0 * (f or 1), hy - R * .9)
        c.curve_to(hx + R * .4, hy - R * 1.1, hx - R * .2, hy - R * 1.0, hx - R * .7, hy - R * .7); fill(c, col)
        line(c, [(hx - R * .3, hy - R * 1.15), (hx + R * .5 * (f or 1), hy - R * 1.28)], (.45, .5, .62), R * .07)
    elif h == "bun": cap(-.35)
    elif h == "bald":
        for sd in (-1, 1): ell(c, hx + sd * R * .9, hy - R * .05, R * .14, R * .3); fill(c, C("b8b4ac"))
    elif h == "short": cap(-.5)
    elif h == "buzz": cap(-.62)


def _face(c, ch, hx, hy, R, p, t):
    f = p.get("face", 0); expr = p.get("expr", "neutral"); lk = p.get("look", (f * 1.0, 0))
    if f == 0 and "look" not in p:                             # owner 2026-12-04: head must look where the arm points
        tgt = None
        for k_, sd in (("ra", 1), ("la", -1)):
            if p.get(k_ + "_to"): tgt = (1 if p[k_ + "_to"][0] > hx else -1); break
            a_ = p.get(k_)
            if a_ and .9 < a_[0] < 2.3: tgt = sd; break
        if tgt: lk = (tgt * .9, 0)
    ex = hx + R * .34 * f + R * .08 * lk[0] * (f == 0); ey = hy - R * .02 + R * .1 * lk[1] * .3
    blink = p.get("blink", 0)
    if blink == 0 and t is not None:                      # automatic blink every ~3.7 s per character
        ph = (t + hash(ch.name) % 37 * .1) % 3.7; blink = 1 if ph < .11 else 0
    W_ = (1, 1, 1)
    sp = R * .36 * (1 - .25 * abs(f))
    if ch.extra.get("shades") and expr not in ("shock",) and not p.get("noshades"):
        for sd in (-1, 1):
            c.new_path(); rrect(c, ex + sd * sp - R * .3, ey - R * .2, R * .6, R * .36, R * .14); fill(c, (.04, .04, .06))
            line(c, [(ex + sd * sp - R * .18, ey - R * .1), (ex + sd * sp - R * .02, ey - R * .14)], (.55, .6, .75), R * .05)
        line(c, [(ex - sp + R * .3, ey - R * .08), (ex + sp - R * .3, ey - R * .08)], (.04, .04, .06), R * .07)
    else:
        for sd in (-1, 1):
            x = ex + sd * sp
            if expr == "happy" or blink:
                c.new_path(); c.arc(x, ey + R * .08, R * .19, math.pi * 1.15, math.pi * 1.85) if expr == "happy" else (c.move_to(x - R * .17, ey), c.line_to(x + R * .17, ey))
                c.set_source_rgb(*W_); c.set_line_width(R * .085); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); continue
            rx, ry = (R * .25, R * .29) if expr == "shock" else (R * .22, R * .27)
            ell(c, x, ey, rx, ry); fill(c, W_)
            pr = R * (.07 if expr == "shock" else .1)
            px = x + lk[0] * R * .09; py = ey + lk[1] * R * .1
            c.new_path(); c.arc(px, py, pr, 0, 7); fill(c, INK)
            c.new_path(); c.arc(px + pr * .35, py - pr * .35, pr * .3, 0, 7); fill(c, W_)
            if expr in ("smug", "tired", "bored"):                # upper lid
                c.new_path(); c.rectangle(x - rx - 2, ey - ry - 2, 2 * rx + 4, ry * (.95 if expr == "smug" else 1.1)); fill(c, INK)
                line(c, [(x - rx, ey - ry * .05), (x + rx, ey - ry * .05)], W_, R * .04)
            if expr in ("sad", "worried"):
                line(c, [(x - sd * R * .2, ey - R * .46), (x + sd * R * .18, ey - R * .32)], W_, R * .06)   # inner end raised = worried (was reversed = angry)
            if expr in ("angry", "determined"):
                line(c, [(x - sd * R * .22, ey - R * .28), (x + sd * R * .16, ey - R * .46)], W_, R * .07)   # inner end low = angry
            if expr == "raised" and sd == 1:
                line(c, [(x - R * .18, ey - R * .46), (x + R * .18, ey - R * .5)], W_, R * .06)
    kc = p.get("chad", 0.) if ch.extra.get("chad") else 0.
    if kc > .05 and expr not in ("angry", "determined", "sad", "worried", "shock", "happy") and not (ch.extra.get("shades") and not p.get("noshades")):
        for sd in (-1, 1):                                  # heavy low 'sigma' brows
            bx = ex + sd * sp; line(c, [(bx - sd * R * .26, ey - R * .21), (bx + sd * R * .22, ey - R * .27)], (1, 1, 1, kc), R * .11)
    m = p.get("mouth", {"happy": "smile", "shock": "o"}.get(expr))
    mx, my = ex, hy + R * .48
    if p.get("talk") and t is not None:
        op = .5 + .5 * math.sin(t * 23 + hash(ch.name) % 7) * math.sin(t * 9.1)
        m = "open" if op > .55 else ("small" if op > .25 else m or "line")
    if m == "smile": c.new_path(); c.arc(mx, my - R * .14, R * .2, .35, math.pi - .35); c.set_source_rgb(*W_); c.set_line_width(R * .07); c.stroke()
    elif m == "grin":
        c.new_path(); c.move_to(mx - R * .25, my - R * .1); c.curve_to(mx - R * .2, my + R * .22, mx + R * .2, my + R * .22, mx + R * .25, my - R * .1); c.close_path(); fill(c, W_)
    elif m == "o": ell(c, mx, my, R * .1, R * .14); fill(c, C("e8606a"))
    elif m == "open": ell(c, mx, my, R * .15, R * .11); fill(c, C("e8606a"))
    elif m == "small": ell(c, mx, my, R * .1, R * .05); fill(c, C("e8606a"))
    elif m == "line": line(c, [(mx - R * .12, my), (mx + R * .12, my)], W_, R * .05)
    elif m == "frown": c.new_path(); c.arc(mx, my + R * .14, R * .16, math.pi + .5, -.5); c.set_source_rgb(*W_); c.set_line_width(R * .06); c.stroke()
    age = p.get("age", ch.extra.get("age", 0.))
    if age > .05:                                           # timecoin: wrinkles (white hairlines on the black head)
        wc = (1, 1, 1, .55 * age)
        for k in range(1 + int(age * 2.4)):
            yy = hy - R * (.55 + .13 * k); line(c, [(ex - R * .38, yy + R * .03), (ex - R * .1, yy - R * .02), (ex + R * .1, yy - R * .02), (ex + R * .38, yy + R * .03)], wc, R * .035)
        for sd in (-1, 1):
            x0 = ex + sd * (sp + R * .3)
            if f == 0 or sd == f:
                for j in (-1, 0, 1): line(c, [(x0, ey + j * R * .02), (x0 + sd * R * .13, ey + j * R * .1)], wc, R * .028)
        line(c, [(mx - R * .3, my - R * .26), (mx - R * .36, my - R * .02)], wc, R * .03); line(c, [(mx + R * .3, my - R * .26), (mx + R * .36, my - R * .02)], wc, R * .03)
    bc = ch.extra.get("beard") or p.get("beard")
    if bc:                                                  # stubble / beard / moustache in hair colour
        k_ = p.get("beard_k", ch.extra.get("beard_k", 1.)); bcol = C(bc) if isinstance(bc, str) else ch.hair_col
        c.save(); c.new_path(); c.arc(ex, hy + R * .05, R * .82, .25, math.pi - .25); c.arc_negative(ex, hy + R * .1, R * .55, math.pi - .5, .5); c.close_path()
        c.set_source_rgba(*bcol, .9 * k_); c.fill(); c.restore()
        c.new_path(); ell(c, mx, my - R * .14, R * .22, R * .07); c.set_source_rgba(*bcol, k_); c.fill()
    if ch.extra.get("mous"):                                 # strength: General Hale's grey moustache
        mc = C(ch.extra["mous"])
        for sd in (-1, 1): c.new_path(); ell(c, mx + sd * R * .15, my - R * .2, R * .19, R * .08, sd * .25); fill(c, mc)
    if ch.extra.get("bandaid"):                              # parentskid: Danny's band-aid across the nose
        c.save(); c.translate(ex, ey + R * .24); c.rotate(-.35); c.new_path(); rrect(c, -R * .26, -R * .07, R * .52, R * .14, R * .06); fill(c, C("e8b888"))
        c.new_path(); rrect(c, -R * .08, -R * .07, R * .16, R * .14, R * .03); fill(c, C("d8a070")); c.restore()
    if p.get("phones"):                                       # parentskid: Walkman headphones over the head
        c.new_path(); c.arc(hx, hy, R * 1.12, math.pi * 1.05, math.pi * 1.95); c.set_source_rgb(*C("3a3a44")); c.set_line_width(R * .1); c.stroke()
        for sd in ((-1, 1) if f == 0 else (-f,)): c.new_path(); ell(c, hx + sd * R * 1.0, hy + R * .05, R * .2, R * .28); fill(c, C("e8a030"))
    if ch.extra.get("glasses"):
        for sd in (-1, 1): c.new_path(); c.arc(ex + sd * sp, ey, R * .28, 0, 7); c.set_source_rgb(.86, .86, .92); c.set_line_width(R * .07); c.stroke()
        line(c, [(ex - sp + R * .28, ey), (ex + sp - R * .28, ey)], (.86, .86, .92), R * .07)


def draw_char(c, ch, x, y, h=None, p=None, t=None, light=1, alpha=1.):
    """x, y = point between the feet on the floor; h = height px; light = side of rim light (+1 right / -1 left)."""
    p = p or {}; s = h or ch.h; f = p.get("face", 0)
    if alpha < 1: c.push_group()
    rot = p.get("rot")
    if rot:                                                # whole-body rotation (faint, lie down, backflip): (angle, (px, py))
        c.save(); c.translate(*rot[1]); c.rotate(rot[0]); c.translate(-rot[1][0], -rot[1][1])
    y = y + p.get("bob", 0)
    R = .118 * s * getattr(ch, "headk", 1.)
    lean = p.get("lean", 0.)
    mode = "sit" if p.get("sit") else "kneel" if p.get("kneel") else "floor" if p.get("floor") else None
    drop = {"sit": .17, "kneel": .19, "floor": .35}.get(mode, 0) * s
    yf = y; y = y + drop                                   # upper body lowered; legs still reach the floor at yf
    hip = (x, y - .37 * s)
    tor_bot = (x, y - .36 * s); tor_top_d = .37 * s
    # contact shadow
    if not p.get("noshadow") and not rot:
        g = cairo.RadialGradient(x, yf + 2, 0, x, yf + 2, .2 * s); g.add_color_stop_rgba(0, 0, 0, 0, .35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.save(); c.translate(x, yf + 2); c.scale(1, .18); c.translate(-x, -(yf + 2)); c.set_source(g); c.arc(x, yf + 2, .2 * s, 0, 7); c.fill(); c.restore()
    if mode == "sit": dl, dr = ((1.5, 1.5), (1.5, 1.5)) if f else ((0, 0), (0, 0))
    elif mode == "kneel": dl, dr = (0, 1.57), (1.45, 1.45)
    elif mode == "floor": dl, dr = (1.52, .05), (1.5, -.05)
    else: dl, dr = ((0, 0), (0, 0)) if f == 0 else ((-.07, .02), (.07, 0))
    ll = p.get("ll", dl); rl = p.get("rl", dr)
    ts = .08 if (mode == "sit" and f == 0) else 1.
    hsp = .045 * s
    if f == 0:                                             # front view: legs side by side, feet point outward
        _leg(c, ch, (hip[0] - hsp, hip[1]), (ll[0] + .03, ll[1]), -1, s, ch.pants, ts)
    else:                                                  # side view: far leg darker, behind
        _leg(c, ch, (hip[0] - hsp * .3 * f, hip[1]), ll, f, s, mix(ch.pants, (0, 0, 0), .3))
    # torso + head rotate around the hip (lean)
    c.save(); c.translate(*hip); c.rotate(lean); c.translate(-hip[0], -hip[1])
    tw = .145 * s; tt = tor_bot[1] - tor_top_d
    sh_y = tt + .065 * s
    kc = p.get("chad", 0.) if ch.extra.get("chad") else 0.        # 'sigma' build: V torso, wide shoulders, thick arms, square jaw
    swid = tw * .5 * (1 + (.8 if f == 0 else .3) * kc); thick = 1 + .35 * kc
    back_arm = "la" if f >= 0 else "ra"
    # back arm (far side when facing sideways)
    arms = {"la": p.get("la", (.12, .08)), "ra": p.get("ra", (.12, .08))}
    for k_ in ("la", "ra"):
        if p.get(k_ + "_to"): arms[k_] = ("to",) + tuple(p[k_ + "_to"])
    sleeve = ch.top2 if ch.extra.get("jacket") or ch.extra.get("cardigan") else mix(ch.top, (0, 0, 0), .12)
    held = {}; RG = p.get("ring", ch.extra.get("ring", RING[0]))
    if f != 0:
        held[back_arm] = _arm(c, ch, (x - f * tw * .15, sh_y), arms[back_arm], f, s, mix(sleeve, (0, 0, 0), .2), thick, RG if back_arm == "la" else 0, t)
    # hood behind neck
    if ch.extra.get("hoodie"):
        ell(c, x - f * tw * .2, tt + .01 * s, tw * .62, .045 * s); fill(c, ch.top2)
    # torso capsule
    if ch.extra.get("skirt"):
        c.new_path(); c.move_to(x - tw * .5, tor_bot[1] - .1 * s); c.line_to(x - tw * .95, tor_bot[1] + .035 * s)
        c.line_to(x + tw * .95, tor_bot[1] + .035 * s); c.line_to(x + tw * .5, tor_bot[1] - .1 * s); c.close_path(); fill(c, C(ch.extra["skirt"]))
    r = tw / 2
    def body_path():
        c.new_path()
        if kc <= 0: c.arc(x, tt + r, r, math.pi, 0); c.arc(x, tor_bot[1] - r, r, 0, math.pi); c.close_path(); return
        rt = swid; rw = r * .94; xo = f * r * .1
        c.move_to(x + xo - rt, tt + rt * .6); c.curve_to(x + xo - rt, tt + rt * .1, x + xo - rt * .72, tt, x + xo - rt * .38, tt)
        c.line_to(x + xo + rt * .38, tt); c.curve_to(x + xo + rt * .72, tt, x + xo + rt, tt + rt * .1, x + xo + rt, tt + rt * .6)
        c.line_to(x + rw, tor_bot[1] - rw); c.arc(x, tor_bot[1] - rw, rw, 0, math.pi); c.close_path()
    body_path(); fill(c, ch.top)
    if kc > 0:                                              # chest + abs hints
        line(c, [(x - swid * .55, tt + .1 * s), (x - swid * .08, tt + .125 * s)], (0, 0, 0, .14 * kc), .008 * s)
        line(c, [(x + swid * .55, tt + .1 * s), (x + swid * .08, tt + .125 * s)], (0, 0, 0, .14 * kc), .008 * s)
    c.save(); body_path(); c.clip()
    if ch.extra.get("jacket"):
        c.new_path(); c.move_to(x - r * .25, tt); c.line_to(x + r * .25, tt); c.line_to(x + r * .18, tor_bot[1]); c.line_to(x - r * .18, tor_bot[1]); c.close_path(); fill(c, C("d8d8dc"))
        line(c, [(x - r * .3, tt), (x - r * .05, tt + .12 * s)], ch.top2, .02 * s); line(c, [(x + r * .3, tt), (x + r * .05, tt + .12 * s)], ch.top2, .02 * s)
        for k in range(3): line(c, [(x + r * .32, tt + .1 * s + k * .05 * s), (x + r * .32, tt + .13 * s + k * .05 * s)], (.6, .6, .65), .006 * s)
    if ch.extra.get("cardigan"):
        c.new_path(); c.rectangle(x - r * .12, tt, r * .24, tor_bot[1] - tt); fill(c, C("e8d8c8"))
        for k in range(4): c.new_path(); c.arc(x + r * .2, tt + .07 * s + k * .06 * s, .009 * s, 0, 7); fill(c, C("f0e0d0"))
    if ch.extra.get("tie"):
        c.new_path(); c.move_to(x - .012 * s, tt + .01 * s); c.line_to(x + .012 * s, tt + .01 * s); c.line_to(x + .02 * s, tt + .2 * s); c.line_to(x, tt + .23 * s); c.line_to(x - .02 * s, tt + .2 * s); c.close_path(); fill(c, C(ch.extra["tie"]))
    if ch.extra.get("medals"):                               # strength: Hale's ribbon bars + star shoulder boards
        cols = ("d83a3a", "3a6ad8", "f2c94c", "3a9a5a", "f4f4f4", "c84a9a")
        for k in range(6):
            c.new_path(); c.rectangle(x - r * .62 + (k % 3) * r * .17, tt + .06 * s + (k // 3) * .024 * s, r * .15, .02 * s); fill(c, C(cols[k]))
        for sd in (-1, 1):
            c.new_path(); rrect(c, x + sd * r * .55 - r * .22, tt - .005 * s, r * .44, .03 * s, .01 * s); fill(c, C("2a2e22"))
            c.new_path(); c.arc(x + sd * r * .55, tt + .01 * s, .009 * s, 0, 7); fill(c, C("f2c94c"))
    if ch.extra.get("hoodie"):
        c.new_path(); rrect(c, x - r * .7, tor_bot[1] - .13 * s, r * 1.4, .07 * s, .02 * s); fill(c, ch.top2)
        for sd in (-.3, .3): line(c, [(x + sd * r, tt + .02 * s), (x + sd * r * 1.1, tt + .1 * s)], C("e8e8f0"), .008 * s)
    # side shade + highlight line (reference)
    g = cairo.LinearGradient(x - r, 0, x + r, 0)
    g.add_color_stop_rgba(0, 0, 0, 0, .22 if light > 0 else 0); g.add_color_stop_rgba(.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .22 if light < 0 else 0)
    c.set_source(g); c.paint()
    c.restore()
    line(c, [(x + light * r * .62, tt + r * .9), (x + light * r * .62, tor_bot[1] - r * .9)], (1, 1, 1, .32), .008 * s)
    # neck + head
    head_tilt = p.get("tilt", 0.)
    hx, hy = x + f * .01 * s, tt - .02 * s - R
    if kc > 0:                                              # thick neck with trapezius slopes
        nw = R * (.22 + .22 * kc); c.new_path(); c.move_to(x - nw, hy + R * .8); c.line_to(x + nw, hy + R * .8)
        c.line_to(x + nw * (1 + .35 * kc), tt + .02 * s); c.line_to(x - nw * (1 + .35 * kc), tt + .02 * s); c.close_path(); fill(c, INK)
    else: line(c, [(x, tt + .01 * s), (x, hy + R * .8)], INK, .03 * s)
    c.save(); c.translate(hx, hy + R); c.rotate(head_tilt); c.translate(-hx, -(hy + R))
    _hair_back(c, ch, hx, hy, R, f)
    if kc > 0:
        head_path(c, hx, hy, R, kc, f); fill(c, ch.rim, .95)              # rim colour first, then the head shifted away from the light
        c.save(); head_path(c, hx, hy, R, kc, f); c.clip(); head_path(c, hx, hy, R, kc, f, sx=-light * R * .13); fill(c, INK); c.restore()
    else:
        c.new_path(); c.arc(hx, hy, R, 0, 7); fill(c, INK)
        # warm rim light crescent
        c.save(); c.new_path(); c.arc(hx, hy, R, 0, 7); c.clip()
        c.new_path(); c.arc(hx, hy, R, 0, 7); c.arc_negative(hx - light * R * .16, hy - R * .02, R * .97, 7, 0); fill(c, ch.rim, .95)
        c.restore()
    if ch.extra.get("officer"):                              # strength: peaked officer cap (wide crown, gold band, badge, black visor)
        oc = C(ch.extra["officer"])
        c.new_path(); c.move_to(hx - R * .95, hy - R * .55); c.curve_to(hx - R * 1.35, hy - R * 1.2, hx + R * 1.35, hy - R * 1.2, hx + R * .95, hy - R * .55); c.close_path(); fill(c, oc)
        c.new_path(); c.rectangle(hx - R * .95, hy - R * .7, R * 1.9, R * .17); fill(c, C("d8b040"))
        c.new_path(); c.arc(hx + f * R * .3, hy - R * .9, R * .16, 0, 7); fill(c, C("f2d060"))
        c.new_path(); ell(c, hx + f * R * .45, hy - R * .5, R * .85 if f else R * .9, R * .13); fill(c, C("141414"))
    elif ch.extra.get("cap"):
        c.new_path(); c.arc(hx, hy - R * .05, R * 1.04, math.pi * 1.02, math.pi * 1.98); c.close_path(); fill(c, C(ch.extra["cap"]))
        c.new_path(); rrect(c, hx - f * R * .2 - R * .85 if f <= 0 else hx + R * .2, hy - R * .22, R * .8 if f else R * 1.2, R * .16, R * .08)
        if f == 0: c.new_path(); rrect(c, hx - R * .5, hy - R * .25, R * 1.0, R * .12, R * .06)
        fill(c, mix(C(ch.extra["cap"]), (0, 0, 0), .25))
    elif kc > 0:
        if kc < 1: c.push_group(); _hair_front(c, ch, hx, hy, R, f); c.pop_group_to_source(); c.paint_with_alpha(1 - kc)
        _pompadour(c, hx, hy, R, f, ch.hair_col, kc)
    else: _hair_front(c, ch, hx, hy, R, f)
    if ch.extra.get("goggles"):                            # diving goggles pushed up on the forehead (frozen: Zia)
        gc = C(ch.extra["goggles"]); line(c, [(hx - R * .98, hy - R * .5), (hx + R * .98, hy - R * .5)], mix(gc, (0, 0, 0), .5), R * .1)
        for sd in ((-1, 1) if f == 0 else (f,)):
            gx = hx + sd * R * .34 if f == 0 else hx + f * R * .42
            c.new_path(); ell(c, gx, hy - R * .55, R * .27, R * .2); fill(c, gc); c.new_path(); ell(c, gx, hy - R * .55, R * .18, R * .12); fill(c, (.55, .85, .95))
            c.new_path(); ell(c, gx - R * .05, hy - R * .6, R * .06, R * .035); fill(c, (1, 1, 1, .8))
    _face(c, ch, hx, hy, R, p, t)
    c.restore()
    # front arm
    for k in ("la", "ra"):
        if k in held: continue
        side = (-1 if k == "la" else 1) if f == 0 else f
        sx = (-1 if k == "la" else 1) * (tw * .32 + (swid - tw * .5) * .9) if f == 0 else f * tw * .1
        held[k] = _arm(c, ch, (x + sx, sh_y), arms[k], side, s, sleeve, thick, RG if k == ("ra" if f == 0 else "la") else 0, t)   # front view: screen-right arm = character's LEFT wrist
    c.restore()
    if f == 0: _leg(c, ch, (hip[0] + hsp, hip[1]), (rl[0] + .03, rl[1]), 1, s, ch.pants, ts)
    else: _leg(c, ch, (hip[0] + hsp * .3 * f, hip[1]), rl, f, s, ch.pants)
    for k, fn in (p.get("hold") or {}).items():
        if k in held: fn(c, held[k][0], held[k][1])
    if rot: c.restore()
    if alpha < 1: c.pop_group_to_source(); c.paint_with_alpha(alpha)
    return {"head": (hx, hy), "R": R, "hands": {k: v[0] for k, v in held.items()}, "top": hy - R, "lean": lean, "hip": hip}


def walk_pose(dist, f, s, run=False, **extra):
    """walk/run cycle from distance travelled (feet never slide): stride .55 h (walk) / 1.15 h (run). f = ±1."""
    stride = (1.15 if run else .55) * s; ph = dist / stride * 2 * math.pi
    if run:
        a = .62 * math.sin(ph); b = .62 * math.sin(ph + math.pi)
        kl = .25 + 1.25 * max(0, math.sin(ph + 2.2)); kr = .25 + 1.25 * max(0, math.sin(ph + math.pi + 2.2))   # heel kick on the back swing
        p = dict(face=f, ll=(a, kl), rl=(b, kr), lean=.2 * f, bob=-abs(math.sin(ph)) * .055 * s,
                 la=(-.65 * math.sin(ph), 1.55), ra=(.65 * math.sin(ph) - .1, 1.55))                # arms pump opposite to legs, elbows 90°
    else:
        a = .34 * math.sin(ph); b = -a
        kl = .5 * max(0, math.sin(ph + 2.0)); kr = .5 * max(0, math.sin(ph + math.pi + 2.0))
        p = dict(face=f, ll=(a, kl), rl=(b, kr), bob=-abs(math.cos(ph)) * .014 * s,
                 la=(-.3 * math.sin(ph), .2), ra=(.3 * math.sin(ph), .2))
    p.update(extra); return p


HIPS = (.85, -1.45)       # hands on hips
POCKET = (.12, -.25)
DOWN = (.12, .08)
WAVE = (2.7, .5)
CROSS = (.15, -1.6)        # forearm across the belly
# ---------------------------------------------------------------- overlays
def aura_fx(c, x, y, h, t, power=1.):
    """Max's aura: violet/cyan glow behind him, soft rising wisps hugging the body, sparkles."""
    if power <= 0: return
    cy = y - .55 * h
    g = cairo.RadialGradient(x, cy, h * .05, x, cy, h * .7)
    g.add_color_stop_rgba(0, .66, .5, 1, .45 * power); g.add_color_stop_rgba(.5, .4, .7, 1, .16 * power); g.add_color_stop_rgba(1, .3, .6, 1, 0)
    c.set_source(g); c.new_path(); c.arc(x, cy, h * .7, 0, 7); c.fill()
    r = random.Random(3)
    for k in range(14):                                    # wisps: curved flame tongues rising along the silhouette
        sp = r.uniform(.35, .7); ph = (t * sp + r.random()) % 1; side = -1 if k % 2 else 1
        bx = x + side * r.uniform(.1, .2) * h; by = y - r.uniform(.05, .8) * h - ph * .25 * h
        a = math.sin(ph * math.pi) * power; L = .16 * h * (.6 + .4 * a)
        c.new_path(); c.move_to(bx, by)
        c.curve_to(bx + side * .05 * h, by - L * .3, bx - side * .03 * h + 8 * math.sin(t * 3 + k), by - L * .7, bx + side * .02 * h, by - L)
        c.set_source_rgba(.78, .66, 1, .42 * a); c.set_line_width(.016 * h * (1 - ph * .5)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for k in range(16):
        ph = (t * r.uniform(.2, .45) + r.random()) % 1; px = x + r.uniform(-.38, .38) * h + 10 * math.sin(t + k); py = y - ph * h * 1.2
        a = math.sin(ph * math.pi) * power; sz = r.uniform(2.5, 5)
        g = cairo.RadialGradient(px, py, 0, px, py, sz * 3); g.add_color_stop_rgba(0, 1, 1, 1, .9 * a); g.add_color_stop_rgba(1, .7, .6, 1, 0)
        c.set_source(g); c.new_path(); c.arc(px, py, sz * 3, 0, 7); c.fill()


def dust(c, t, n=55, seed=5, col=(1, 1, .92), z=1.):
    r = random.Random(seed)
    for _ in range(n):
        x0, y0, sp, sz, ph = r.random() * W, r.random() * H, r.uniform(4, 14), r.uniform(1., 3.6), r.random() * 6
        x = (x0 + sp * t * .7) % W; y = (y0 - sp * t * .4 + 8 * math.sin(t * .5 + ph)) % H
        a = .18 + .3 * (.5 + .5 * math.sin(t * .8 + ph))
        c.new_path(); c.arc(x, y, sz * z, 0, 7); fill(c, (*col, a))
    for _ in range(5):                                     # big soft bokeh
        x0, y0, sp = r.random() * W, r.random() * H, r.uniform(3, 8)
        x = (x0 + sp * t) % W; y = (y0 + 4 * math.sin(t * .3 + x0)) % H
        g = cairo.RadialGradient(x, y, 0, x, y, 22); g.add_color_stop_rgba(0, *col, .16); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.new_path(); c.arc(x, y, 22, 0, 7); c.fill()


def vignette(c, a=.55):
    g = cairo.RadialGradient(W / 2, H / 2, H * .38, W / 2, H / 2, H * 1.0)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); c.set_source(g); c.paint()


def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *C(col), a); g.add_color_stop_rgba(1, *C(col), 0)
    c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()


def font(c, size, bold=True):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)


def _segs(txt):
    out = []
    for ch_ in txt:
        sym = ch_ in SYMS
        if out and out[-1][1] == sym: out[-1][0] += ch_
        else: out.append([ch_, sym])
    return out


def tw(c, txt):
    """advance width of txt; symbols (∞ ✓) come from DejaVu Sans Bold"""
    face = c.get_font_face(); size = c.get_font_matrix().xx; w = 0
    for seg, sym in _segs(txt):
        if sym: c.select_font_face(SYM_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        w += c.text_extents(seg).x_advance; c.set_font_face(face); c.set_font_size(size)
    return w


def tpath(c, txt, x, y):
    """add txt to the path at (x, y) baseline, with symbol fallback"""
    face = c.get_font_face(); size = c.get_font_matrix().xx
    for seg, sym in _segs(txt):
        if sym: c.select_font_face(SYM_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        c.move_to(x, y); c.text_path(seg); x += c.text_extents(seg).x_advance
        c.set_font_face(face); c.set_font_size(size)
    return x


def text(c, txt, x, y, col):
    c.new_path(); tpath(c, txt, x, y); c.set_source_rgba(*col[:3], 1 if len(col) == 3 else col[3]); c.fill()


def panel(c, x, y, rows, w=470, a=1.):
    """glass stat panel; rows = [(label, value, value_colour)]"""
    if a <= 0: return
    h = 64 * len(rows) + 26
    c.push_group()
    rrect(c, x, y, w, h, 20); c.set_source_rgba(.05, .07, .15, .8); c.fill_preserve(); c.set_source_rgba(.45, .62, 1, .95); c.set_line_width(3); c.stroke()
    rrect(c, x + 3, y + 3, w - 6, h * .45, 18); c.set_source_rgba(1, 1, 1, .04); c.fill()
    for k, (lb, v, col) in enumerate(rows):
        yy = y + 58 + k * 64; font(c, 30); text(c, lb, x + 28, yy, (.88, .9, .96))
        font(c, 36); text(c, v, x + w - 28 - tw(c, v), yy, C(col))
    c.pop_group_to_source(); c.paint_with_alpha(a)


def tag(c, x, y, label, col="c6ff4a", a=1., size=30):
    """small dark pill with a neon border ("SIGMA ✓")"""
    if a <= 0: return
    font(c, size); wd = tw(c, label); w, h = wd + 34, size * 1.55
    x = min(max(x, w / 2 + 50), 1920 - w / 2 - 50)                 # keep the pill inside the frame (QA 2026-12-07: clipped tags)
    c.push_group(); rrect(c, x - w / 2, y - h / 2, w, h, h / 2.6); c.set_source_rgba(.06, .07, .1, .88); c.fill_preserve()
    c.set_source_rgb(*C(col)); c.set_line_width(2.5); c.stroke()
    text(c, label, x - wd / 2, y + size * .36, C(col))
    c.pop_group_to_source(); c.paint_with_alpha(a)


def big_word(c, x, y, label, col="c6ff4a", a=1., size=96, rot=-.03, scale=1.):
    """big outlined title word over a character ("VERY ALERT")"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(scale, scale)
    font(c, size); wd = tw(c, label)
    c.push_group(); c.new_path(); tpath(c, label, -wd / 2, size * .35)
    c.set_source_rgb(.05, .05, .08); c.set_line_width(size * .16); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*C(col)); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def callout(c, frm, boxes, a=1.):
    """dashed red lines from a head to little boxes ("???", "ERROR")"""
    if a <= 0: return
    for (bx, by, txt) in boxes:
        c.save(); c.set_dash([8, 7]); line(c, [frm, (bx, by + 22)], (1, .35, .35, .9 * a), 2.5); c.restore()
        font(c, 28); wd = tw(c, txt); w = wd + 26
        rrect(c, bx - w / 2, by - 24, w, 48, 10); c.set_source_rgba(.08, .08, .1, .9 * a); c.fill_preserve(); c.set_source_rgba(*C("c6ff4a"), a); c.set_line_width(2.5); c.stroke()
        text(c, txt, bx - wd / 2, by + 10, C("ff5a5a", a))


def caption(c, words, key=None, y=1012, size=60):
    font(c, size); sp = c.text_extents(" ").x_advance
    ws = [tw(c, w) for w in words]; x = W / 2 - (sum(ws) + sp * (len(words) - 1)) / 2
    for w_, wd in zip(words, ws):
        c.new_path(); tpath(c, w_, x, y); c.set_source_rgb(0, 0, 0); c.set_line_width(11); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        k = key and w_.strip(".,!?").lower() in ([key] if isinstance(key, str) else key)
        c.set_source_rgb(*(C("c6ff4a") if k else (1, 1, 1))); c.fill(); x += wd + sp


# ---------------------------------------------------------------- sets: render once, blur, crop per frame
def surf(w, h): return cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w), int(h))


def to_pil(sf):
    w, h = sf.get_width(), sf.get_height(); a = np.ndarray((h, sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :w]
    return Image.fromarray(a[:, :, [2, 1, 0, 3]].copy(), "RGBA")


def from_pil(im):
    im = im.convert("RGBA"); a = np.array(im); w, h = im.size
    b = np.empty((h, w, 4), np.uint8); b[:, :, 0] = a[:, :, 2]; b[:, :, 1] = a[:, :, 1]; b[:, :, 2] = a[:, :, 0]; b[:, :, 3] = a[:, :, 3]
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); st = sf.get_stride()
    buf = np.ndarray((h, st // 4, 4), np.uint8, sf.get_data()); buf[:, :w] = b; sf.mark_dirty(); return sf


def bake(draw_fn, w=2400, h=1350, blur=3, sat=.78, bright=.92, cache={}):
    """draw a set at world size, mute + blur it (depth of field). Returns a cairo surface."""
    key = (draw_fn.__name__, w, h, blur, sat, bright)
    if key in cache: return cache[key]
    sf = surf(w, h); c = cairo.Context(sf); draw_fn(c, w, h)
    im = to_pil(sf).convert("RGB"); im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Brightness(im).enhance(bright)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    cache[key] = from_pil(im); return cache[key]


class Cam:
    """world → screen: centre (cx, cy) shown at screen centre with zoom z; clamped so the view stays inside the 2400x1350 set."""
    def __init__(s, cx=1200, cy=675, z=1.):
        z = max(z, 1.0); hw, hh = W / 2 / z, H / 2 / z
        s.cx, s.cy, s.z = clamp(cx, hw, 2400 - hw), clamp(cy, hh, 1350 - hh), z
    def apply(s, c): c.translate(W / 2, H / 2); c.scale(s.z, s.z); c.translate(-s.cx, -s.cy)


def frame_start(bg, cam):
    sf = surf(W, H); c = cairo.Context(sf); c.save(); cam.apply(c); c.set_source_surface(bg, 0, 0)
    c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); return sf, c
