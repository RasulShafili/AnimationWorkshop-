"""learnall cast — "What If You Could Learn Anything Instantly?" (part B1, 2026-12-19).

Everybody is a house ifnlib character (glossy black ball head) + small overlays drawn through ifnlib's head_overlay
hook (head-unit frame, head centre 0,0, R = 1; drawn after the face, before the near arms, so arms stay on top of
collars/straps). Rig fixes copied from ninjavalley (patterns only, no import of ninjavalley files):
  * ELBOW_FIX = ninjavalley ben_body._limit_elbow (turned view: natural flexion 0..150°, upper arm never thrown back;
    front view: 150° + elbows never poke inward) — owner 2026-12-18 "arms fold backward".
  * lids / glasses / blindfold placed with ifnlib.eye_geom (the eye exactly as _face draws it) and reported with
    motionqa.lid → LID_OFFSET (ninjavalley v4 E10 "eyelids offset to the side").
  * FORWARD far arm: a far (behind-the-body) arm whose hand reaches FORWARD of its shoulder is redrawn in front of the
    torso (ninjavalley v3 E6 `_forward`: "arms fold behind the body").
  * rig["arms"] = [(shoulder, elbow, wrist, front)] for l and r (world coords) for contact helpers / tests.

    rig = draw(c, who, x, floor, pose, t=0., scale=1., view="front")

Pose extras read here (removed before ifnlib): emo "focused" (level lids + lowered brows), "confident" (half lids),
"blindfold" (0..1 = band over the eyes, 1 = on; pulled down when < 1), "glasses_dy" (Mrs. Kim's glasses slide down
the nose, head units), "hood" (girl: raincoat hood up, default True), "no_shadow".

Hoodie colours: BEN blue (hero; nobody else wears blue), ROSIE pink + puff buns, OMAR green, MAYA teal + camera on a
lanyard, MOM mauve, DAD brown jacket + reading glasses pushed up on his head, KIM older woman (grey bun, big round
glasses, camel cardigan), LILY 13 (cream top, long black hair, big red bow), COACH (charcoal tracksuit, red cap,
whistle), HOST (silver suit, black bow tie, slick hair), KYLE (senior, grey letterman jacket with K patch, spiky
fair hair), FRESHMAN (small boy, orange hoodie), GIRL (6, yellow raincoat, hood up), GIRL_MOM (olive rain jacket),
TEACHER (maths, brown sweater vest + tie), PILOT (drone pilot, khaki vest, headset), ANCHOR_M / ANCHOR_F (news —
pick the one that matches the NEWS voice). Extras: greys / browns only.
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for _p in (str(HERE), str(HERE.parent / "ifn")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import cairo                                               # noqa: E402
import ifnlib as I                                         # noqa: E402

C = I.C
clamp = I.clamp

# ------------------------------------------------------------------ elbow limits (copy of ninjavalley ben_body v2)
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


I.ELBOW_FIX = _elbow_fix

# ------------------------------------------------------------------ cast
PPM = 365 / 1.45                       # px per metre (same world scale as every film)
M = lambda m: round(m * PPM)

CAST = {                               # hair: None, "curly", "cap", "bun", "buns", "long", "beanie"
    "BEN": I.Ch("BEN", "2879dc", hair="curly", hair_col="583727"),
    "ROSIE": I.Ch("ROSIE", "ee7fb0", hair="buns", hair_col="4a2c22"),
    "OMAR": I.Ch("OMAR", "3f9a55", head="3a2a24"),
    "MAYA": I.Ch("MAYA", "2fb3a6", hair="long", hair_col="9a5a32"),
    "MOM": I.Ch("MOM", "a8668c", hair="bun", hair_col="855338"),
    "DAD": I.Ch("DAD", "7a5134", pants="3b3a44", shoes="5a3a26"),            # brown jacket; short hair = overlay
    "KIM": I.Ch("KIM", "b08d5c", pants="4d4650", shoes="5b4a44", hair="bun", hair_col="bdb8c0"),
    "LILY": I.Ch("LILY", "f1e8da", pants="2a2a33", shoes="2a2226", hair="long", hair_col="1d1714"),
    "COACH": I.Ch("COACH", "3b3f47", pants="3b3f47", shoes="ece9ea", hair="cap", hair_col="c23b33"),
    "HOST": I.Ch("HOST", "c4c8d0", pants="aeb3bc", shoes="1e1d22"),          # silver suit; slick hair = overlay
    "KYLE": I.Ch("KYLE", "8f9196", pants="34343c", shoes="ece9ea"),          # grey letterman jacket; spiky hair overlay
    "FRESHMAN": I.Ch("FRESHMAN", "e08a3c", pants="3d3a44", hair="curly", hair_col="2b1e18", head="3a2a24"),
    "GIRL": I.Ch("GIRL", "f5c518", pants="cf5a6e", shoes="e8463c"),           # yellow raincoat, hood up = overlay
    "GIRL_MOM": I.Ch("GIRL_MOM", "77753f", pants="2f2c34", hair="long", hair_col="5a3a24"),
    "TEACHER": I.Ch("TEACHER", "8a7558", pants="3a3640", shoes="3a2a20"),     # sweater vest + tie; bald with side hair
    "PILOT": I.Ch("PILOT", "8c8462", pants="3c3a36", shoes="3a2a20", hair="beanie", hair_col="4a4640"),
    "ANCHOR_M": I.Ch("ANCHOR_M", "3e4a5e", pants="2a2f3a", shoes="2a2420", head="3a2a24"),
    "ANCHOR_F": I.Ch("ANCHOR_F", "7a3b52", pants="2a2730", shoes="2a2420", hair="long", hair_col="2b1e18", head="3a2a24"),
}
HEIGHT = {"BEN": M(1.76), "ROSIE": M(1.58), "OMAR": M(1.79), "MAYA": M(1.66), "MOM": M(1.68), "DAD": M(1.83),
          "KIM": M(1.55), "LILY": M(1.50), "COACH": M(1.82), "HOST": M(1.80), "KYLE": M(1.86),
          "FRESHMAN": M(1.45), "GIRL": M(1.08), "GIRL_MOM": M(1.66), "TEACHER": M(1.75), "PILOT": M(1.74),
          "ANCHOR_M": M(1.78), "ANCHOR_F": M(1.70)}
SPEAKS_AS = {"KIM": "MRS. KIM", "ANCHOR_M": "NEWS", "ANCHOR_F": "NEWS"}   # cast key → lines.py speaker id
LEADS = {"BEN", "ROSIE", "OMAR", "MAYA", "MOM", "DAD", "KIM", "LILY", "HOST"}

# extras: greys and browns (top, pants, hair kind, hair colour, head) — never blue / pink / green / teal / yellow
_EXTRA = [("7d6e5c", "3d3a40", None, "3a2a1e", "1b1820"), ("7a5f4b", "2f2a2e", "cap", "3b2d24", "3a2a24"),
          ("a39c92", "4a4048", "long", "2b1e18", "1b1820"), ("6e665f", "2b2b33", "bun", "5a3a24", "3a2a24"),
          ("94785f", "3c3440", None, "2b1e18", "1b1820"), ("5f5a57", "45403c", "long", "6b4a32", "3a2a24"),
          ("b3a99c", "3a3540", "beanie", "6d625a", "1b1820"), ("85705d", "2e2b30", None, "2b1e18", "3a2a24"),
          ("9c6b5a", "33303a", "curly", "2b1e18", "1b1820"), ("70675c", "4a4440", "buns", "3b2a20", "3a2a24")]


def extra(i):
    top, pants, hair, hc, head = _EXTRA[i % len(_EXTRA)]
    return I.Ch(f"EXTRA{i}", top, pants=pants, hair=hair, hair_col=hc, head=head)


def height(who, scale=1.):
    return HEIGHT.get(who, M(1.72)) * scale


# ------------------------------------------------------------------ overlay helpers (head units)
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


def _lid_report(c, who, side, centre):
    MQ = _mq()
    if MQ is not None and hasattr(MQ, "lid"):
        MQ.lid(c, who, side, centre, I.LAST_EYES)


# ---- eyes: lids, brows, blindfold, glasses (all from ifnlib.eye_geom)
def lids(c, ch, p, who, kind):
    """'focused' = level lids a third down + lowered brows; 'confident' = heavier lids. Clipped to each eye as drawn."""
    openness = 1 - clamp(p.get("blink", 0.))
    if openness < .15:
        return
    vis, eyes = I.eye_geom(p)
    if vis <= .01:
        return
    lid = .42 if kind == "confident" else .33
    c.save(); I.ell(c, 0, 0, .97, .97); c.clip()
    if vis < 1:
        c.push_group()
    for side, ex, ey, rx, ry, tilt in eyes:
        ryo = ry * openness
        ly = ey - ryo + 2 * ryo * lid
        c.save()
        I.ell(c, ex, ey, rx * 1.05, ryo * 1.05, tilt); c.clip()
        c.rectangle(ex - rx * 1.5, ey - ryo * 1.5, rx * 3, ly - (ey - ryo * 1.5)); c.clip()
        I.glossy_ball(c, 0, 0, 1., ch.head)
        c.restore()
        c.save()
        I.ell(c, ex, ey, rx * 1.02, ryo * 1.02, tilt); c.clip()
        _stroke(c, [(ex - rx * 1.2, ly), (ex + rx * 1.2, ly)], C("fff9ff"), .05)
        c.restore()
        _lid_report(c, who, side, (ex, ey))
        if kind == "focused":                                 # brows lowered onto the lids, inner ends down
            c.save(); c.rectangle(ex - rx * 1.1, ey - ry - .17, rx * 2.2, .166); c.clip()
            I.glossy_ball(c, 0, 0, 1., ch.head); c.restore()
            by = ly - .085; o, i_ = ex + side * rx * .62, ex - side * rx * .55
            c.new_path(); c.move_to(o, by - .012)
            c.curve_to(o - side * rx * .4, by - .04, i_ + side * rx * .3, by - .01, i_, by + .03)
            c.set_source_rgb(*C("fff9ff")); c.set_line_width(.04); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if vis < 1:
        c.pop_group_to_source(); c.paint_with_alpha(vis)
    c.restore()


def blindfold(c, p, k=1.):
    """Black-red satin band round the head over the eyes (k = 1 on the eyes; k < 1 slides down to the neck).
    The band is centred on the eyes from eye_geom (both eyes covered on every facing), knot + tails on the back
    side of the head."""
    if k <= 0:
        return
    vis, eyes = I.eye_geom(p)
    f = _f(p)
    ey = sum(e[2] for e in eyes) / len(eyes) if eyes else -.07
    ry = max((e[4] for e in eyes), default=.274)
    y0 = ey + (1 - k) * 1.25
    hw = ry * 1.25
    col, edge = C("a3233a"), C("4a0e18")
    c.save()
    c.new_path(); c.arc(0, 0, 1.025, 0, math.tau); c.clip()
    c.new_path()
    c.move_to(-1.1, y0 - hw + .06 * f); c.curve_to(-.4, y0 - hw - .08, .4, y0 - hw - .08, 1.1, y0 - hw - .06 * f)
    c.line_to(1.1, y0 + hw - .06 * f); c.curve_to(.4, y0 + hw + .05, -.4, y0 + hw + .05, -1.1, y0 + hw + .06 * f)
    c.close_path(); I.fill_line(c, col, .035, edge)
    _stroke(c, [(-1.05, y0 - hw * .15), (-.3, y0 - hw * .35), (.3, y0 - hw * .35), (1.05, y0 - hw * .15)],
            C("e0707e"), .03, .7)                             # satin sheen
    c.restore()
    if abs(f) > .25 and k > .5:                               # knot + two tails on the back of the head
        sd = -1 if f > 0 else 1
        kx = sd * .97
        I.ell(c, kx, y0, .12, .14); I.fill_line(c, col, .03, edge)
        for dy, ang in ((-.02, .5), (.06, .9)):
            c.new_path(); c.move_to(kx, y0 + dy)
            c.curve_to(kx + sd * .25, y0 + dy + .1, kx + sd * .28, y0 + dy + .35 * ang, kx + sd * .22, y0 + .55 * ang)
            c.line_to(kx + sd * .12, y0 + .5 * ang); c.curve_to(kx + sd * .16, y0 + .3, kx + sd * .1, y0 + .1, kx, y0 + dy + .05)
            c.close_path(); I.fill_line(c, col, .03, edge)


def glasses(c, p, who, frame="1e1a22", lens_k=1.38, dy=0., thick=.06, report=True):
    """Round glasses ON the eyes (lens centres = eye centres from eye_geom + dy), bridge between, temple arms to
    the ear on turned heads. dy > 0 = slid down the nose."""
    vis, eyes = I.eye_geom(p)
    if not eyes or vis <= .05:
        return
    f = _f(p)
    col = C(frame)
    rr = []
    for side, ex, ey, rx, ry, tilt in eyes:
        r = .240 * lens_k
        w = r * max(.25, rx / .240)
        rr.append((side, ex, ey + dy, w, r))
    c.save(); I.ell(c, 0, 0, 1.06, 1.06); c.clip()
    for side, ex, ey, w, r in rr:
        I.ell(c, ex, ey, w, r); c.set_source_rgba(.85, .92, 1., .16); c.fill()
        I.ell(c, ex, ey, w, r); c.set_source_rgb(*col); c.set_line_width(thick); c.stroke()
        I.ell(c, ex - w * .35, ey - r * .4, w * .18, r * .12, -.5); c.set_source_rgba(1, 1, 1, .5); c.fill()
        if report and dy == 0:
            _lid_report(c, who, side, (ex, ey))
    if len(rr) == 2:
        (s1, x1, y1, w1, r1), (s2, x2, y2, w2, r2) = sorted(rr, key=lambda q: q[1])
        c.new_path(); c.move_to(x1 + w1, y1 - r1 * .2); c.curve_to(x1 + w1 + .05, y1 - r1 * .45, x2 - w2 - .05, y2 - r2 * .45,
                                                                   x2 - w2, y2 - r2 * .2)
        c.set_source_rgb(*col); c.set_line_width(thick * .8); c.stroke()
    if abs(f) > .3:                                           # temple arm toward the ear (back side of the head)
        side, ex, ey, w, r = max(rr, key=lambda q: -q[1] * (1 if f > 0 else -1))
        sd = -1 if f > 0 else 1
        _stroke(c, [(ex + sd * w, ey - r * .25), (ex + sd * (w + .42), ey - r * .1)], col, thick * .8)
    c.restore()


# ---- hair
def short_hair(c, p, col="4a3022", curls=True):
    """Dad: short brown hair on top with a few curls at the hairline (Ben's curls, grown-up)."""
    f = _f(p) * .8
    colc = C(col)
    c.new_path(); c.arc(0, 0, 1.0, math.pi * 1.04, math.pi * 1.96)
    for px, py in ((.97, -.26), (.80, -.44), (.52, -.55), (.18, -.60), (-.18, -.60), (-.52, -.55), (-.80, -.44),
                   (-.97, -.26)):
        c.line_to(px + f * .10, py)
    c.close_path(); I.fill_line(c, colc, .03, I.dark(colc, .45))
    if curls:
        for i in range(7):
            a = math.pi * (1.16 + .68 * i / 6)
            I.ell(c, math.cos(a) * .86 + f * .08, math.sin(a) * .86 + .02, .15, .13); I.fill_line(c, colc, .022, I.dark(colc, .45))


def reading_glasses_up(c, p):
    """Dad's reading glasses pushed up onto the hair (above the hairline, never on the eyes)."""
    f = _f(p) * .85
    col = C("d4a64a")
    for side in (-1, 1):
        ang = f * .9 + side * .36
        if abs(ang) > 1.35:
            continue
        x = math.sin(ang) * .78; y = -.70 - .03 * abs(math.sin(ang))
        w = .19 * max(.3, math.cos(ang))
        I.ell(c, x, y, w, .13); c.set_source_rgba(.85, .92, 1., .35); c.fill()
        I.ell(c, x, y, w, .13); c.set_source_rgb(*col); c.set_line_width(.045); c.stroke()
    xs = [math.sin(f * .9 + s * .36) * .78 for s in (-1, 1)]
    _stroke(c, [(min(xs) + .12, -.72), (max(xs) - .12, -.72)], col, .04)


def slick_hair(c, p, col="3a2418"):
    """Host: slick swept-back hair with a shine streak."""
    f = _f(p) * .8
    colc = C(col)
    c.new_path(); c.arc(0, 0, 1.0, math.pi * 1.02, math.pi * 1.98)
    pts = [(.98, -.22), (.78, -.48), (.45, -.66), (.10, -.72), (-.30, -.66), (-.62, -.52), (-.90, -.34), (-.99, -.18)]
    for px, py in pts:
        c.line_to(px + f * .12, py)
    c.close_path(); I.fill_line(c, colc, .03, I.dark(colc, .5))
    c.new_path(); c.move_to(-.55 + f * .1, -.82); c.curve_to(-.2 + f * .1, -.95, .3 + f * .1, -.9, .62 + f * .1, -.68)
    c.set_source_rgba(1, 1, 1, .35); c.set_line_width(.06); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def spiky_hair(c, p, col="7a5a34"):
    """Kyle: spiky fair hair swept up."""
    f = _f(p) * .8
    colc = C(col)
    c.new_path(); c.arc(0, 0, 1.0, math.pi * 1.06, math.pi * 1.94)
    pts = [(.93, -.42), (.78, -.58), (.70, -.80), (.46, -.66), (.30, -.92), (.06, -.68), (-.16, -.90),
           (-.34, -.64), (-.60, -.78), (-.70, -.52), (-.95, -.40)]
    for px, py in pts:
        c.line_to(px + f * .08, py)
    c.close_path(); I.fill_line(c, colc, .03, I.dark(colc, .45))


def side_hair(c, p, col="6a625c"):
    """Teacher: bald top, grey side hair at the ears (behind the head silhouette, below the eye line)."""
    f = _f(p)
    colc = C(col)
    c.save(); c.new_path(); c.rectangle(-3, -3, 6, 6); c.arc_negative(0, 0, .985, math.tau, 0); c.clip()
    for sd in (-1, 1):
        if sd * f > .55:
            continue
        x0 = sd * .95 - f * .05
        I.ell(c, x0, .12, .14, .26); I.fill_line(c, colc, .03, I.dark(colc, .4))
    c.restore()


def bow(c, p, col="d7263d"):
    """Lily's big red bow on top of the head, a little to the side, follows the face turn."""
    f = _f(p) * .8
    x, y = .30 + f * .35, -.92
    colc = C(col)
    for sd in (-1, 1):
        c.new_path(); c.move_to(x, y)
        c.curve_to(x + sd * .18, y - .30, x + sd * .50, y - .26, x + sd * .48, y - .02)
        c.curve_to(x + sd * .46, y + .20, x + sd * .2, y + .14, x, y)
        c.close_path(); I.fill_line(c, colc, .03, I.dark(colc, .45))
    for sd in (-1, 1):                                        # ribbon tails
        c.new_path(); c.move_to(x - .03 * sd, y + .04); c.line_to(x + sd * .16, y + .36); c.line_to(x + sd * .26, y + .30)
        c.line_to(x + sd * .06, y); c.close_path(); I.fill_line(c, colc, .025, I.dark(colc, .45))
    I.ell(c, x, y, .10, .09); I.fill_line(c, I.dark(colc, .1), .025, I.dark(colc, .5))


def raincoat_hood(c, p):
    """Girl: yellow raincoat hood up over the top and the back of the head, face opening free (eyes clear)."""
    f = _f(p)
    col = C("f5c518")
    c.new_path(); c.arc(0, .02, 1.14, math.pi * .80, math.pi * 2.20)
    c.arc_negative(f * .16, .10, .93, math.pi * 2.12, math.pi * .88)
    c.close_path(); I.fill_line(c, col, .035, C("9a7a08"))
    _stroke(c, [(-.95 + f * .1, .52), (-.3 + f * .1, .95)], C("d9a90c"), .03, .8)


def kim_face(c, p, ch):
    glasses(c, p, "KIM", frame="c98a3c", lens_k=1.42, dy=p.get("glasses_dy", 0.), thick=.075,
            report=p.get("glasses_dy", 0.) == 0)


# ---- bodies (head-unit frame, below the head)
def lanyard_camera(c, p):
    """Maya: lanyard round the neck, small grey camera hanging at the chest."""
    cx, top, by, bot, hw = _torso_units(p)
    f = _fb(p)
    bx, byy = cx + f * .25, top + .95
    for sd in (-1, 1):
        _stroke(c, [(cx + sd * .34 + f * .08, top + .04), (bx + sd * .12, byy - .18)], C("e0533f"), .07)
    I.rrect(c, bx - .40, byy - .22, .80, .50, .08); I.fill_line(c, C("4a4e57"), .03, C("1c1e24"))
    I.rrect(c, bx - .40, byy - .22, .80, .12, .05); c.set_source_rgb(*C("2c2f36")); c.fill()
    I.ell(c, bx + f * .06, byy + .05, .17, .17); I.fill_line(c, C("23252b"), .03, C("0d0e12"))
    I.ell(c, bx + f * .06, byy + .05, .09, .09); c.set_source_rgb(*C("5e7da8")); c.fill()
    I.ell(c, bx + f * .06 - .03, byy + .02, .03, .03); c.set_source_rgba(1, 1, 1, .7); c.fill()
    I.ell(c, bx + .28, byy - .14, .05, .03); c.set_source_rgb(*C("e04848")); c.fill()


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


def letterman(c, ch, p):
    """Kyle: grey letterman jacket — cream striped collar/hem bands, snap buttons, red K patch on the chest."""
    cx, top, by, bot, hw = _torso_units(p)
    f = _fb(p)
    _cover_front(c, ch, p)
    vx = cx + f * .2
    _stroke(c, [(vx, top + .3), (vx, bot - .34)], I.dark(ch.top, .35), .03)
    for k in range(4):
        I.ell(c, vx + .07, top + .5 + k * .45, .035, .035); c.set_source_rgb(*C("e9e4d8")); c.fill()
    I.rrect(c, cx - hw * .82, bot - .52, hw * 1.64, .16, .04); I.fill_line(c, C("e9e4d8"), .02, C("9a9488"))
    _stroke(c, [(cx - hw * .8, bot - .44), (cx + hw * .8, bot - .44)], C("8b2a2f"), .04)
    px = cx - hw * .45 + f * hw * .35
    c.save(); c.translate(px, top + .85)
    c.select_font_face(I.FONT); c.set_font_size(.5)
    te = c.text_extents("K"); c.move_to(-te.width / 2 - te.x_bearing, te.height / 2)
    c.text_path("K"); c.set_source_rgb(*C("8b2a2f")); c.fill_preserve(); c.set_source_rgb(*C("e9e4d8"))
    c.set_line_width(.05); c.stroke()
    c.restore()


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


def vest_tie(c, ch, p):
    """Teacher: shirt sleeves (pale), brown sweater vest V-neck, dark tie."""
    cx, top, by, bot, hw = _torso_units(p)
    f = _fb(p)
    _cover_front(c, ch, p)
    vx = cx + f * .2
    c.new_path(); c.move_to(vx - .38, top + .02); c.line_to(vx + .38, top + .02); c.line_to(vx, top + .85); c.close_path()
    I.fill_line(c, C("e8ecef"), .025, C("8a8e94"))
    c.new_path(); c.move_to(vx - .06, top + .10); c.line_to(vx + .06, top + .10); c.line_to(vx + .08, top + .75)
    c.line_to(vx, top + .84); c.line_to(vx - .08, top + .75); c.close_path(); I.fill_line(c, C("2e3a4a"), .02, C("141a22"))
    for k in range(3):
        _stroke(c, [(cx - hw * .75, bot - .40 - k * .06), (cx + hw * .75, bot - .40 - k * .06)], I.dark(ch.top, .3), .02, .6)


def pilot_vest(c, ch, p):
    """Drone pilot: khaki vest with pockets over a dark shirt; headset over the beanie."""
    cx, top, by, bot, hw = _torso_units(p)
    f = _fb(p)
    _cover_front(c, ch, p)
    vx = cx + f * .2
    c.new_path(); c.move_to(vx - .2, top); c.line_to(vx + .2, top); c.line_to(vx + .1, bot - .3); c.line_to(vx - .1, bot - .3)
    c.close_path(); c.set_source_rgb(*C("33363c")); c.fill()
    for sd in (-1, 1):
        I.rrect(c, vx + sd * .55 - .22, top + 1.1, .44, .38, .05); I.fill_line(c, I.dark(ch.top, .1), .025, I.dark(ch.top, .45))


def headset(c, p):
    f = _f(p)
    _stroke(c, [(-.98, -.05), (-.7, -.85), (0, -1.07), (.7, -.85), (.98, -.05)], C("2a2a30"), .09)
    sd = -1 if f > 0 else 1
    if abs(f) < .4:
        for s in (-1, 1):
            I.ell(c, s * 1.0, .02, .14, .22); I.fill_line(c, C("3a3a42"), .03, C("15151a"))
    else:
        I.ell(c, sd * .98, .02, .16, .24); I.fill_line(c, C("3a3a42"), .03, C("15151a"))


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


def raincoat_front(c, ch, p):
    """Girl: toggle buttons + a darker yellow placket on the raincoat."""
    cx, top, by, bot, hw = _torso_units(p)
    f = _fb(p)
    _cover_front(c, ch, p)
    vx = cx + f * .2
    _stroke(c, [(vx, top + .05), (vx, bot - .32)], C("c99a0a"), .06)
    for k in range(3):
        I.rrect(c, vx - .1, top + .45 + k * .55, .2, .08, .03); c.set_source_rgb(*C("5a3d1c")); c.fill()


def back_view(c, ch, p):
    """Seen from behind (ifnlib has no back view): head ball over the face, hair from behind, no drawstrings/pocket,
    hood lying on the back."""
    cx, top, by, bot, hw = _torso_units(p)
    c.new_path(); c.rectangle(cx - hw * .80, top + .02, hw * 1.60, bot - top - .28)
    c.set_source_rgb(*ch.top); c.fill()
    I.glossy_ball(c, 0, 0, 1.0, ch.head)
    col = ch.hair_col; k = ch.hair
    if k == "long":
        c.new_path(); c.arc(0, 0, 1.03, math.pi * .92, math.pi * 2.08)
        c.line_to(1.0, 1.25); c.curve_to(.6, 1.45, -.6, 1.45, -1.0, 1.25); c.close_path()
        I.fill_line(c, col, .03, I.dark(col, .4))
    elif k in ("bun", "buns"):
        c.new_path(); c.arc(0, 0, 1.0, math.pi * 1.0, math.pi * 2.0); c.curve_to(.8, .35, -.8, .35, -1.0, 0)
        c.close_path(); I.fill_line(c, col, .03, I.dark(col, .4))
        for px, py, r in ([(0, -.55, .36)] if k == "bun" else [(-.62, -.86, .28), (.62, -.86, .28)]):
            c.new_path(); c.arc(px, py, r, 0, math.tau); I.fill_line(c, col, .03, I.dark(col, .4))
    elif k == "curly":
        c.new_path(); c.arc(0, 0, 1.0, math.pi * 1.0, math.pi * 2.0); c.curve_to(.8, .2, -.8, .2, -1.0, 0)
        c.close_path(); I.fill_line(c, col, .03, I.dark(col, .4))
        for i in range(11):
            a = math.pi * (1.0 + i / 10)
            I.ell(c, math.cos(a) * .9, math.sin(a) * .9, .2, .2); I.fill_line(c, col, .02, I.dark(col, .4))
    elif k in ("cap", "beanie"):
        c.new_path(); c.arc(0, -.1, .98, math.pi * 1.05, math.pi * 1.95); c.close_path(); I.fill_line(c, col, .03)
    if ch.name not in ("DAD", "HOST", "ANCHOR_M", "ANCHOR_F", "KYLE", "TEACHER", "PILOT", "GIRL"):
        I.ell(c, cx, 1.10, .78, .30); I.fill_line(c, I.dark(ch.top, .10), .03, I.dark(ch.top, .40))
        I.ell(c, cx, 1.04, .52, .14); c.set_source_rgba(*I.dark(ch.top, .35), .6); c.fill()


BODY_FNS = set()


def _torso_clip(fn, p):
    """body overlays never leave the torso silhouette (v1 sheet: Dad's pocket / Kyle's K floated beside the body
    in profile)"""
    def g(cc):
        cx, top, by, bot, hw = _torso_units(p)
        cc.new_path(); cc.rectangle(cx - hw * .97, top - .05, hw * 1.94, bot - top + .05); cc.clip()
        fn(cc)
    return g


def _overlays(who, ch, p, view):
    """list of head-unit overlay fns (face features first, then body details — all drawn under the near arms)."""
    if view == "back":
        o = [lambda cc: back_view(cc, ch, p)]
        hair = {"DAD": lambda cc: short_hair(cc, dict(p, face=0.), curls=False),
                "HOST": lambda cc: slick_hair(cc, dict(p, face=0.)),
                "KYLE": lambda cc: spiky_hair(cc, dict(p, face=0.)),
                "GIRL": lambda cc: raincoat_hood(cc, dict(p, face=0.)),
                "LILY": lambda cc: bow(cc, dict(p, face=0.))}.get(who)
        return o + ([hair] if hair else [])
    o = []
    emo2 = p.get("_emo2")
    if emo2 in ("focused", "confident"):
        o.append(lambda cc: lids(cc, ch, p, who, emo2))
    if who == "DAD":
        o += [lambda cc: short_hair(cc, p), lambda cc: reading_glasses_up(cc, p), _torso_clip(lambda cc: jacket_front(cc, ch, p), p)]
    elif who == "KIM":
        o += [lambda cc: kim_face(cc, p, ch), _torso_clip(lambda cc: cardigan(cc, ch, p), p)]
    elif who == "LILY":
        o += [lambda cc: bow(cc, p)]
    elif who == "MAYA":
        o += [_torso_clip(lambda cc: lanyard_camera(cc, p), p)]
    elif who == "HOST":
        o += [lambda cc: slick_hair(cc, p), _torso_clip(lambda cc: suit_front(cc, ch, p), p)]
    elif who == "ANCHOR_M":
        o += [lambda cc: short_hair(cc, p, "2b1e18", curls=False), _torso_clip(lambda cc: suit_front(cc, ch, p, "9b2b35", False), p)]
    elif who == "ANCHOR_F":
        o += [_torso_clip(lambda cc: suit_front(cc, ch, p, "f0e6e0", False), p)]
    elif who == "KYLE":
        o += [lambda cc: spiky_hair(cc, p), _torso_clip(lambda cc: letterman(cc, ch, p), p)]
    elif who == "COACH":
        o += [_torso_clip(lambda cc: tracksuit(cc, ch, p), p)]
    elif who == "TEACHER":
        o += [lambda cc: side_hair(cc, p), lambda cc: glasses(cc, p, "TEACHER", "b9bcc4", 1.2, thick=.05),
              _torso_clip(lambda cc: vest_tie(cc, ch, p), p)]
    elif who == "PILOT":
        o += [lambda cc: headset(cc, p), _torso_clip(lambda cc: pilot_vest(cc, ch, p), p)]
    elif who == "GIRL":
        o += [lambda cc: raincoat_hood(cc, p), _torso_clip(lambda cc: raincoat_front(cc, ch, p), p)]
    bf = p.get("blindfold", 0.)
    if bf:
        o.append(lambda cc: blindfold(cc, p, bf))
    return o


# ------------------------------------------------------------------ POWER FORMS (Ben, superpowers draft 2026-12-19)
# pose["form"] in FORMS, pose["form_k"] 0..1 (strength — a transform ramps it), pose["burst"] 0..1 (transform flash),
# pose["flap"] -1..1 (wings: -1 down-stroke end, +1 raised), pose["speed_v"] 0..1 (speed streak length),
# pose["alpha"] 0..1 (invisibility: whole figure faded + shimmer edge). blend aliases form_k. Stone mineralizes the hoodie.
POWERS = ("speed", "wings", "wall", "spark", "gills", "stone", "invisible", "fire", "giant")
FORMS = POWERS + ("final",)
FORM_COL = {"wall": "60ff93", "final": "ffdb72", "speed": "ffd23f", "wings": "fff3c4", "stone": "a39d94", "gills": "36c9d6", "spark": "7fe8ff",
            "fire": "ff7a1f", "giant": "ffb347", "invisible": "dff4ff"}
STONE_HEAD = "8b857d"
GIANT_K = 2.                                      # giant form: height × (1 + GIANT_K · form_k)


def _rgba(c, col, a):
    c.set_source_rgba(*I.C(col), a)


def _glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *I.C(col), a); g.add_color_stop_rgba(.55, *I.C(col), a * .45)
    g.add_color_stop_rgba(1, *I.C(col), 0.)
    c.new_path(); c.arc(x, y, r, 0, math.tau); c.set_source(g); c.fill()


def _body_box(rig, x, floor, h):
    hx, hy, R = rig["head"]
    return hx, hy, R, (x, floor - .45 * h)


def _wing(c, root, side, h, flap, k, back_k=1.):
    """one light wing: 6 feathers fanning out from the shoulder-blade root to screen side `side` (±1)."""
    span = .62 * h * (.35 + .65 * k) * back_k
    base = .68 + .47 * flap                          # wing angle above horizontal (rad)
    c.save(); c.translate(*root); c.scale(side, 1)
    for j in range(6):
        a = base - j * .205
        L = span * (1. - .074 * j)
        ex, ey = math.cos(a) * L, -math.sin(a) * L
        w = .07 * h * (1 - .08 * j) * back_k
        nx, ny = -math.sin(a) * w, -math.cos(a) * w
        c.new_path(); c.move_to(0, 0)
        c.curve_to(ex * .35 + nx, ey * .35 + ny, ex * .8 + nx * .9, ey * .8 + ny * .9, ex, ey)
        c.curve_to(ex * .8 - nx * .25, ey * .8 - ny * .25, ex * .3 - nx * .3, ey * .3 - ny * .3, 0, 0)
        g = cairo.LinearGradient(0, 0, ex, ey)
        g.add_color_stop_rgba(0, 1, .97, .85, .95 * k); g.add_color_stop_rgba(1, 1, .86, .45, .72 * k)
        c.set_source(g); c.fill_preserve()
        c.set_source_rgba(.96, .74, .30, .9 * k); c.set_line_width(max(.8, h * .003)); c.stroke()
    c.restore()


def _bolt(c, p0, p1, rnd, col, w, a, n=6):
    pts = [p0]
    for i in range(1, n):
        u = i / n
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        L = math.hypot(dx, dy) or 1
        off = (rnd.random() - .5) * .45 * L
        pts.append((p0[0] + dx * u - dy / L * off, p0[1] + dy * u + dx / L * off))
    pts.append(p1)
    for lw, col_, aa in ((w * 2.6, col, a * .35), (w, col, a), (w * .4, "ffffff", a)):
        c.new_path(); c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
        _rgba(c, col_, aa); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()


def _flame(c, x, y, s, t, seed, col1="ff7a1f", col2="ffd23f", a=1.):
    """teardrop flame of height s rising from (x, y), flickering with t."""
    fl = 1 + .18 * math.sin(t * 23 + seed * 1.7) + .1 * math.sin(t * 37 + seed)
    sw = .08 * s * math.sin(t * 17 + seed * 2.3)
    for kk, col in ((1., col1), (.6, col2), (.3, "fff6d8")):
        H = s * fl * kk; W = .32 * s * kk
        c.new_path(); c.move_to(x - W, y)
        c.curve_to(x - W, y - H * .45, x + sw - W * .2, y - H * .7, x + sw, y - H)
        c.curve_to(x + sw + W * .2, y - H * .7, x + W, y - H * .45, x + W, y)
        c.arc_negative(x, y, W, 0, math.pi) if False else c.curve_to(x + W, y + W * .9, x - W, y + W * .9, x - W, y)
        _rgba(c, col, a * (.92 if kk < 1 else .85)); c.fill()


def gills_overlay(c, p):
    """3 gill slits on the neck side + a fin ridge on the head (head units)."""
    f = _f(p)
    sd = -1 if f > 0 else 1                           # gills on the cheek side away from the face
    gx = sd * (.62 - .22 * abs(f)) if abs(f) > .15 else None
    sides = (gx,) if gx is not None else (-.66, .66)
    for x0 in sides:
        for j in range(3):
            c.new_path(); c.arc(x0, .22 + j * .17, .16, math.pi * (.15 if x0 > 0 else .65), math.pi * (.35 if x0 > 0 else .85))
            c.set_source_rgba(*I.C("36c9d6"), .95); c.set_line_width(.06); c.stroke()
    c.new_path(); c.move_to(-.25 + f * .3, -.92)
    for i in range(5):
        c.line_to(-.25 + f * .3 + i * .12, -1.12 - .06 * (i % 2))
    c.line_to(.35 + f * .3, -.9); c.close_path()
    c.set_source_rgba(*I.C("36c9d6"), .9); c.fill()


def stone_overlay(c, p):
    """cracks + chips on the stone head (head units)."""
    f = _f(p)
    for pts in (((-.55, -.70), (-.35, -.45), (-.42, -.20)), ((.62, -.50), (.40, -.30), (.52, -.05), (.38, .15)),
                ((-.10, .70), (.08, .55), (.0, .38))):
        c.new_path(); c.move_to(pts[0][0] + f * .2, pts[0][1])
        for q in pts[1:]:
            c.line_to(q[0] + f * .2, q[1])
        c.set_source_rgba(.32, .30, .28, .85); c.set_line_width(.05); c.stroke()
    for ex, ey, r in ((-.7, .3, .08), (.66, .55, .06), (.2, -.8, .07)):
        I.ell(c, ex + f * .2, ey, r, r * .7); c.set_source_rgba(.42, .39, .36, .8); c.fill()


def stone_body(c, rig, h, k):
    """stone plates over the hoodie edges: a few grey chips on shoulders + knuckle studs (world coords)."""
    hx, hy, R = rig["head"]
    cx, cy = rig["collar"]
    for dx, dy, r in ((-.09, .03, .024), (.09, .03, .022), (-.05, .11, .016), (.06, .16, .018)):
        I.ell(c, cx + dx * h, cy + dy * h, r * h, r * h * .75)
        c.set_source_rgba(*I.C(STONE_HEAD), .92 * k); c.fill_preserve()
        c.set_source_rgba(.35, .33, .3, .8 * k); c.set_line_width(max(.7, h * .002)); c.stroke()


def form_under(c, form, rig, p, x, floor, h, t):
    """layers drawn BEHIND the character (wings, auras)."""
    k = p.get("form_k", 1.)
    hx, hy, R = rig["head"]
    cx, cy = rig["collar"]
    f = _fb(p)
    if form == "wings":
        root = (cx - (.035 * h if f > .25 else -.035 * h if f < -.25 else 0), cy + .07 * h)
        flap = p.get("flap", 0.)
        _glow(c, root[0], root[1], .5 * h * k, "fff3c4", .45 * k)
        if abs(f) < .25:
            for sd in (-1, 1):
                _wing(c, (root[0] + sd * .05 * h, root[1]), sd, h, flap, k)
        else:
            back = -1 if f > 0 else 1                     # wings stream toward the back
            _wing(c, (root[0] + back * .02 * h, root[1] - .01 * h), back, h, flap * .75 + .69, k * .85, .91)
            _wing(c, root, back, h, flap, k)
    elif form == "spark":
        _glow(c, cx, cy + .2 * h, .55 * h, "7fe8ff", .40 * k)
        rnd = random.Random(int(t * 15) * 7 + 3)
        for i in range(5):
            a = rnd.random() * math.tau
            r0, r1 = .18 * h, .34 * h
            ox, oy = cx, cy + .22 * h
            _bolt(c, (ox + math.cos(a) * r0, oy + math.sin(a) * r0 * 1.6),
                  (ox + math.cos(a + .4) * r1, oy + math.sin(a + .4) * r1 * 1.6), rnd, "7fe8ff", max(1., .006 * h), .9 * k, 5)
    elif form == "speed":
        v = p.get("speed_v", k)
        back = -1 if f > .1 else 1 if f < -.1 else 0
        if back and v > .05:
            for j in range(7):
                yy = floor - (.08 + .12 * j) * h
                L = (.4 + .35 * ((j * 37) % 5) / 5) * h * v
                x0 = cx + back * .12 * h
                g = cairo.LinearGradient(x0, yy, x0 + back * L, yy)
                g.add_color_stop_rgba(0, *I.C("ffd23f"), .75 * v); g.add_color_stop_rgba(1, *I.C("ffd23f"), 0)
                c.new_path(); c.move_to(x0, yy); c.line_to(x0 + back * L, yy)
                c.set_source(g); c.set_line_width(max(1., .012 * h)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    elif form == "gills":
        _glow(c, cx, cy + .1 * h, .45 * h, "36c9d6", .22 * k)
    elif form == "giant":
        c.save()
        c.translate(x, floor)
        c.scale(h, .14*h)
        _glow(c, 0, 0, .32, "242037", .57*k)
        for j in range(26):
            a = j*math.tau/26
            r = .24+.023*math.sin(7*a+t*3)
            _glow(c, r*math.cos(a), r*math.sin(a), .078, "c4b6a6", .26*k)
        c.restore()


def form_over(c, form, rig, p, x, floor, h, t):
    """layers drawn ON the character (bolts, hand flames, leg glow, stone chips)."""
    k = p.get("form_k", 1.)
    hx, hy, R = rig["head"]
    cx, cy = rig["collar"]
    if form == "spark":
        rnd = random.Random(int(t * 15) * 7 + 3)
        for lab, hp in rig["hands"].items():
            if hp is None:
                continue
            _glow(c, hp[0], hp[1], .09 * h, "bff6ff", .8 * k)
            for j in range(3):
                a = rnd.random() * math.tau
                _bolt(c, hp, (hp[0] + math.cos(a) * .1 * h, hp[1] + math.sin(a) * .1 * h), rnd, "7fe8ff",
                      max(.8, .004 * h), .95 * k, 4)
    elif form == "fire":
        for i, (lab, hp) in enumerate(rig["hands"].items()):
            if hp is None:
                continue
            for j in range(7):
                u = (t*1.7 + j*.37 + i*.14) % 1
                ex = hp[0] + h*.05*math.sin(j*4+u*2)
                ey = hp[1] + h*(.025-.123*u)
                _glow(c, ex, ey, .024*h, "ff6221", k*(1-u))
                _stroke(c, [(ex, ey), (ex+.002*h, ey-.008*h)], C("ffd466"), .006*h, k*(1-u))
        mx = hx + math.sin(_f(p)*1.11)*.85*R
        _glow(c, mx, hy+.46*R, .28*R, "ff591c", .95*k)
        _glow(c, mx, hy+.46*R, .12*R, "ffcf63", .88*k)
    elif form == "speed":
        ank = rig.get("ankles") or {}
        pts = list(ank.values()) or [(x - .057 * h, floor), (x + .057 * h, floor)]
        for a_ in pts:
            _glow(c, a_[0], a_[1] - .04 * h, .09 * h, "ffd23f", .75 * k)
            _glow(c, a_[0], a_[1] - .12 * h, .06 * h, "fff2a8", .45 * k)
    elif form == "stone":
        stone_body(c, rig, h, k)
    elif form == "invisible":
        pass


def form_burst(c, form, rig, k, h):
    """transform flash: expanding ring + 10 sparks in the form colour, k = 0..1 age of the burst."""
    if not 0 < k < 1:
        return
    col = FORM_COL.get(form, "ffffff")
    cx, cy = rig["collar"]
    oy = cy + .2 * h
    r = (.15 + .75 * I.ease(k)) * h
    a = (1 - k) ** 1.3
    _glow(c, cx, oy, r * 1.1, col, .55 * a)
    c.new_path(); c.arc(cx, oy, r, 0, math.tau)
    _rgba(c, col, .9 * a); c.set_line_width(.025 * h * (1 - k) + 1); c.stroke()
    c.new_path(); c.arc(cx, oy, r * .8, 0, math.tau)
    c.set_source_rgba(1, 1, 1, .7 * a); c.set_line_width(.01 * h * (1 - k) + .5); c.stroke()
    for i in range(10):
        ang = i * math.tau / 10 + .3
        d0, d1 = r * .9, r * (1.15 + .15 * (i % 3))
        c.new_path(); c.move_to(cx + math.cos(ang) * d0, oy + math.sin(ang) * d0)
        c.line_to(cx + math.cos(ang) * d1, oy + math.sin(ang) * d1)
        _rgba(c, col, a); c.set_line_width(.012 * h + .5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def form_ch(ch, form, k):
    """character colours for a form (stone: grey head + hands; everything else keeps the house black ball)."""
    if form == "stone" and k > .01:
        import copy
        ch2 = copy.copy(ch)
        ch2.top = I.mix(ch.top, I.C("91979e"), k)
        ch2.head = I.mix(ch.head, I.C(STONE_HEAD), clamp(k))
        return ch2
    return ch


# ------------------------------------------------------------------ drawing
FORWARD_FAR = True


def _redraw_forward(c, ch, rig, Hs, p):
    """ninjavalley v3 E6 `_forward`: a FAR arm (drawn behind the torso) whose hand is forward of its shoulder by
    > .06 Hs and below the chin is redrawn on top, so the forearm never vanishes behind the body."""
    f = _fb(p)
    if abs(f) < .25 or p.get("arms_back") or p.get("_no_forward"):
        return
    hx, hy, R = rig["head"]
    lw = max(.65, Hs * .0042)
    for i, (sh, el, wr, front) in enumerate(rig["arms"]):
        if front or sh is None:
            continue
        lab = "lr"[i]
        hand = rig["hands"].get(lab)
        if hand is None:
            continue
        fwd = (hand[0] - sh[0]) * (1 if f > 0 else -1)
        if fwd < .06 * Hs or hand[1] < hy + R * .9:
            continue
        I._sleeve(c, ch, sh, el, wr, Hs, lw, False)
        ang = math.atan2(wr[1] - el[1], wr[0] - el[0])
        I._mitten(c, ch, hand[0], hand[1], Hs, ang - math.pi / 2, grip=p.get("grip") == lab)
        rig["arms"][i] = (sh, el, wr, True)


def draw(c, who, x, floor, pose=None, t=0., scale=1., view="front", ch=None, **_):
    """Draw at floor point (x, floor); returns the rig dict for rigs[who] (head, hands, collar, ankles, arms, h)."""
    p = dict(pose or {})
    if p.get("emo") in ("focused", "confident"):
        p["_emo2"] = p["emo"]; p["emo"] = "neutral"
    if view == "back":
        p["_mq_back"] = True
        p["face"] = 0.
    h = HEIGHT.get(who, M(1.72)) * scale
    chr_ = ch or CAST.get(who) or extra(0)
    form = p.get("form") if who == "BEN" else None
    k = p["form_k"] = clamp(p.get("blend", p.get("form_k", 1.)))
    if form and "motion_yaw" not in p:
        p["motion_yaw"] = math.asin(clamp(p.get("face", 0.), -1., 1.))
    if form == "giant":
        h *= 1 + GIANT_K * k
        if "ankles" not in p:
            rest = I._rest_ankles(p["motion_yaw"])
            p["ankles"] = {key:(ax+side*.047*k, ay)
                           for (key,(ax,ay)),side in zip(rest.items(),(-1,1))}
    chr_ = form_ch(chr_, form, k)
    over = _overlays(who, chr_, p, view)
    if form == "stone" and k:
        def cracks(cc):
            cc.push_group()
            stone_overlay(cc, p)
            cc.pop_group_to_source()
            cc.paint_with_alpha(k)
        over.insert(0, cracks)
    if over:
        if "head_overlay" in p:
            over.append(p["head_overlay"])

        def overlay(cc):
            cc.rotate(p.get("face_roll",0))
            for fn in over:
                cc.save(); fn(cc); cc.restore()
        p["head_overlay"] = overlay
    sleeves = []
    layers = ("wings", "spark", "fire") if form == "final" else (form,)
    grouped = bool(form and k)
    if grouped:
        c.save()
        c.rectangle(x-h*1.3, floor-h*1.65, 2.6*h, 2.1*h)
        c.clip()
        c.push_group()
    orig = I._sleeve
    leg = I._leg_shape

    def mineral(body):
        import copy
        arm = copy.copy(body)
        arm.top = I.mix(body.top, C("959daa"), k)
        arm.head = I.mix(body.head, C("818995"), k)
        return arm

    def legs(cc, body, hip, knee, ankle, *args, **kw):
        if p.get("kneel"):
            knee = (x+math.copysign(.045*h,_fb(p)),floor-.035*h)
        if form == "wall" and p.get("climbing"):
            sign = 1 if _fb(p)>0 else -1
            def local(pt):
                return (sign*(ankle[1]-pt[1]),sign*(pt[0]-ankle[0]))
            cc.save()
            cc.translate(*ankle)
            cc.rotate(-sign*math.pi/2)
            leg(cc,body,local(hip),local(knee),(0,0),*args,**kw)
            cc.restore()
        else:
            leg(cc, body, hip, knee, ankle, *args, **kw)
        if form == "gills":
            fin(cc, knee, ankle, h, k, _fb(p))
        elif form in ("speed", "final"):
            for a,b in ((hip,knee),(knee,ankle)):
                _stroke(cc,[a,b],C("ffb512"),.065*h,.48*k)
                _stroke(cc,[a,b],C("fff78a"),.017*h,.86*k)


    def rec(c_, ch_, sh, el, wr, Hs_, lw, front):
        if ch_ is chr_:
            sleeves.append((c_.user_to_device(*sh), c_.user_to_device(*el), c_.user_to_device(*wr), front))
        orig(c_, mineral(ch_) if form == "final" else ch_, sh, el, wr, Hs_, lw, front)
        if form == "gills":
            fin(c_, el, wr, h, k, _fb(p))
        if form in ("stone","final"):
            for a,b in ((sh,el),(el,wr)):
                u,v = (a[0]+b[0])/2,(a[1]+b[1])/2
                _stroke(c_,[(u-.019*h,v-.018*h),(u,v),(u-.006*h,v+.009*h),(u+.016*h,v+.02*h)],C("353d4c"),.005*h,k)
    I._leg_shape = legs
    I._sleeve = rec
    no_shadow = p.pop("no_shadow", False)
    # ifnlib's first fill is its ground shadow. Skip only that fill on airborne rigs.
    class AirContext:
        def __getattr__(self, name):
            return getattr(c, name)

        def fill(self):
            c.new_path()
            self.fill = c.fill

    face, hair = I._face, I._hair
    if p.get("face_roll"):
        def level_face(cc, body, hx, hy, radius, pose, time):
            cc.save()
            cc.translate(hx,hy)
            cc.rotate(pose["face_roll"])
            cc.translate(-hx,-hy)
            face(cc,body,hx,hy,radius,pose,time)
            cc.restore()
        def level_hair(cc, body, hx, hy, radius, f, front):
            cc.save()
            cc.translate(hx,hy)
            cc.rotate(p["face_roll"])
            cc.translate(-hx,-hy)
            hair(cc,body,hx,hy,radius,f,front)
            cc.restore()
        I._face, I._hair = level_face, level_hair
    try:
        rig = I.draw_char(AirContext() if no_shadow else c, chr_, x, floor, h, p, t)
    finally:
        I._face, I._hair = face, hair
        I._sleeve = orig
        I._leg_shape = leg
    rig["h"] = h
    # arms in user coords, labelled by the nearest returned hand
    arms = [None, None]
    for sh, el, wr, front in sleeves:
        sh, el, wr = (c.device_to_user(*q) for q in (sh, el, wr))
        best = min(("l", "r"), key=lambda lab: math.dist(rig["hands"].get(lab, (1e9, 1e9)), wr))
        arms["lr".index(best)] = (sh, el, wr, front)
    rig["arms"] = [a if a is not None else (None, None, rig["hands"].get(lab), True) for a, lab in zip(arms, "lr")]
    if FORWARD_FAR and view != "back" and all(a[0] is not None for a in rig["arms"]):
        I._sleeve = rec
        try:
            _redraw_forward(c, chr_, rig, h, p)
        finally:
            I._sleeve = orig
    if grouped:
        import la_fx as fx
        body = c.pop_group()
        c.restore()
        c.save()
        for layer in layers:
            form_under(c, layer, rig, p, x, floor, h, t)
        if form == "speed":
            fx.afterimages(c,body,h,_fb(p),k)
        if form == "invisible":
            fx.shimmer(c,body,h,k,t)
        else:
            c.set_source(body)
            c.paint()
        for layer in layers:
            form_over(c, layer, rig, p, x, floor, h, t)
        if form in ("wings","final"):
            fx.feathers(c,rig,h,_fb(p),t,k)
        if form == "wall":
            for pt in (*rig["hands"].values(), *rig["ankles"].values()):
                _glow(c,*pt,.085*h,"54ff87",k)
        if form == "gills":
            hx,hy,r = rig["head"]
            cx,cy = rig["collar"]
            c.save()
            c.translate(hx,hy)
            c.rotate(p.get("lean",0) if p.get("face_roll") else math.atan2(hy-cy,hx-cx)+math.pi/2)
            c.scale(h,h)
            if p.get("face_roll"):
                c.translate(math.copysign(.036,_fb(p)),0)
            for side in ((-1,1) if abs(_fb(p))<.25 else (-1 if _fb(p)>0 else 1,)):
                for j in range(3):
                    v = r/h-.003+j*.014
                    pts=[(side*.023,v),(side*.045,v-.003),(side*.061,v-.012)]
                    _stroke(c,pts,C("112c42"),.011,k)
                    _stroke(c,pts,C("77ffee"),.005,k)
            c.restore()
        if form == "speed":
            fx.dust(c,x,floor,h,_fb(p),t,k)
        c.restore()
    if form:
        form_burst(c,form,rig,p.get("burst",0),h)
    return rig


def fin(c,a,b,h,k,facing):
    if k <= 0:
        return
    c.save()
    c.translate((a[0]+b[0])/2,(a[1]+b[1])/2)
    c.rotate(math.atan2(b[1]-a[1],b[0]-a[0]))
    c.scale(h,h*k*(1 if facing>=0 else -1))
    c.move_to(-.048,.019)
    c.curve_to(-.033,.064,.016,.072,.044,.094)
    c.line_to(.034,.022)
    c.close_path()
    I.fill_line(c,C("ff973c"),.004,C("bd4824"))
    _stroke(c,[(-.024,.032),(.028,.072)],C("ffde76"),.005)
    c.restore()
