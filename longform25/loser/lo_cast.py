"""Loser cast. Build widths and leg length are fractions of standing height."""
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
    "COACH": I.Ch("COACH", "3b3f47", pants="3b3f47", shoes="ece9ea", hair="cap", hair_col="c23b33"),
    "ANCHOR_M": I.Ch("ANCHOR_M", "484650", pants="2a2f3a", shoes="2a2420", head="3a2a24"),
    "LILY": I.Ch("LILY","ffcc25",hair="braids",hair_col="693a27"),
    "TANK": I.Ch("TANK","ee4438","312737",hair="bun",hair_col="422522"),
    "STICKS": I.Ch("STICKS","fffaf0","e7e4da",hair="curly",hair_col="302321"),
    "KIP": I.Ch("KIP","8845ca","54228c",head="39271f"),
    "KAP": I.Ch("KAP","8845ca","54228c",head="39271f"),
    "PIM": I.Ch("PIM","b37b52",hair="bun",hair_col="c6c3c1"),
    "KRUSHER": I.Ch("KRUSHER","282532","181722"),
    "REF": I.Ch("REF","faf7ef","262532"),
}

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
    adult_woman=build(1.69,.21,.1,.25,.072,.068,.382,.01,0,.99),
    adult_man=build(1.81,.258,.11,.22,.081,.07,.374,.012,0,.98),
    dad_belly=build(1.83,.263,.79,.269,.082,.076,.35,.008,.12,.99))
BUILDS = BUILD
BODY = {k:BUILD[v].copy() for k,v in dict(BEN="average", ROSIE="teen_girl", OMAR="stocky_short",
    MAYA="teen_girl", MOM="adult_woman", DAD="dad_belly", LILY="kid_small", TANK="round_big",
    STICKS="slim_tall", KIP="kid_small", KAP="muscular", PIM="elderly_small", COACH="muscular",
    KRUSHER="muscular", ANCHOR_M="adult_man", REF="average").items()}
BODY["BEN"].update(height=1.71,shoulder_w=.192,hip_w=.178,arm_thick=.059,leg_thick=.051,posture=.18)
BODY["MAYA"].update(height=1.68,leg_len_ratio=.39)
BODY["KIP"].update(height=1.44,shoulder_w=.234,hip_w=.193,head_scale=1.04)
BODY["KAP"].update(height=2.02)
BODY["KRUSHER"].update(height=2.14,shoulder_w=.413,arm_thick=.14)
BODY["COACH"].update(height=1.86,shoulder_w=.32,arm_thick=.103)
LEADS=set(CAST)
SPEAKS_AS={"ANCHOR_M":"NEWS","PIM":"GRANNY PIM","COACH":"COACH RAY"}
# extras: greys and browns (top, pants, hair kind, hair colour, head) — never blue / pink / green / teal / yellow
_EXTRA = [("7d6e5c", "3d3a40", None, "3a2a1e", "1b1820"), ("7a5f4b", "2f2a2e", "cap", "3b2d24", "3a2a24"),
          ("a39c92", "4a4048", "long", "2b1e18", "1b1820"), ("6e665f", "2b2b33", "bun", "5a3a24", "3a2a24"),
          ("94785f", "3c3440", None, "2b1e18", "1b1820"), ("5f5a57", "45403c", "long", "6b4a32", "3a2a24"),
          ("b3a99c", "3a3540", "beanie", "6d625a", "1b1820"), ("85705d", "2e2b30", None, "2b1e18", "3a2a24"),
          ("9c6b5a", "33303a", "curly", "2b1e18", "1b1820"), ("70675c", "4a4440", "buns", "3b2a20", "3a2a24")]


def extra(i):
    top, pants, hair, hc, head = _EXTRA[i % len(_EXTRA)]
    return I.Ch(f"EXTRA{i}", top, pants=pants, hair=hair, hair_col=hc, head=head)

for i,key in enumerate(("average","adult_woman","stocky_short","slim_tall","round_big","muscular")):
    CAST[f"EXTRA{i}"]=extra(i)
    BODY[f"EXTRA{i}"]=BUILD[key].copy()
HEIGHT={k:M(v["height"]) for k,v in BODY.items()}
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


HOODS={"BEN","ROSIE","MAYA","OMAR","LILY","MOM"}
BOX={"KIP","KAP"}
GOLD=C("ffbf39")
WHITE=C("fff9ef")
INK=C("221e2a")

def _garment(c,ch,p,b,f,w,v,top,bot):
    name=ch.name
    # Cubic side seams keep the extra volume on the leading edge in profile.
    left,right=[b["belly"]*(.081+.066*s*f) for s in (-1,1)]
    c.new_path()
    c.move_to(-w,top+.06)
    c.curve_to(-w,top-.024,w,top-.024,w,top+.06)
    c.curve_to(w+right,top+.155,v+right,bot,v-.012,bot)
    c.line_to(-v+.012,bot)
    c.curve_to(-v-left,bot,-w-left,top+.155,-w,top+.06)
    c.close_path()
    g=cairo.LinearGradient(-w-left*.7,0,w+right*.7,0)
    for pos,col in [(0,I.dark(ch.top,.23)),(.32,I.mix(ch.top,WHITE,.13)),(.69,ch.top),(1,I.dark(ch.top,.24))]:
        g.add_color_stop_rgb(pos,*col)
    c.set_source(g);c.fill_preserve()
    c.set_line_width(.005);c.set_source_rgb(*I.dark(ch.top,.53));c.stroke_preserve()
    c.save();c.clip()
    mid=f*(w*.57+right*.32+left*.32)
    def line(pts,col,width):
        _stroke(c,pts,col,width)
    if name=="REF":
        for j in range(-5,6):
            line([(mid+j*.041,top),(mid+j*.041,bot)],INK,.021)
    if name in BOX|{"TANK","STICKS","KRUSHER"}:
        belt=INK if name=="STICKS" else GOLD if name=="KRUSHER" else WHITE if name in BOX else C("951932")
        if name in ("STICKS","KRUSHER"):
            trim=GOLD if name=="KRUSHER" else C("bcb6ae")
            for s in (-1,1):
                line([(mid+s*w*.55,top),(mid,top+.142),(mid-s*.045,bot-.052)],trim,.018)
        line([(-.4,bot-.041),(.4,bot-.041)],belt,.045)
        if name in ("TANK","STICKS","KRUSHER"):
            line([(mid-.04,bot),(mid,bot-.05),(mid+.04,bot)],belt,.022)
        else:
            I.ell(c,mid,bot-.041,.027,.022);I.fill_line(c,GOLD,.003,INK)
    elif name in HOODS or name.startswith("EXTRA"):
        line([(-v,bot-.023),(v,bot-.023)],I.dark(ch.top,.22),.005)
        for s in (-1,1):
            line([(mid+s*.027,top),(mid+s*.032,top+.091)],WHITE,.006)
        I.rrect(c,mid-.062,bot-.126,.124,.077,.018)
        I.fill_line(c,I.dark(ch.top,.095),.003,I.dark(ch.top,.22))
    else:
        fn={"DAD":jacket_front,"PIM":cardigan,"COACH":tracksuit,"ANCHOR_M":suit_front}.get(name)
        if fn:
            c.translate(mid*.56,top-.135);c.scale(.15,(bot-top)/2.5)
            if name=="ANCHOR_M": fn(c,ch,dict(p,head_x=0),"a02032",False)
            else: fn(c,ch,dict(p,head_x=0))
    if name=="MAYA":
        c.translate(mid*.55,top-.135);c.scale(.15,.15)
        lanyard_camera(c,dict(p,head_x=0))
    c.restore()

def _render(c,ch,x,y,h,p,t):
    name=ch.name
    b=p["_build"]
    yaw=p["motion_yaw"]; f=math.sin(yaw); co=math.cos(yaw)
    order=I._limb_order(yaw)
    near=order[-1]
    back=p.get("_mq_back")
    leg=b["leg_len_ratio"]
    root=p.get("root_x",0)
    hip=p.get("root_y",0)+p.get("bob",0)/h-leg
    sit=p.get("sit") or p.get("seat_contact",0)>=.5
    if p.get("sit"): hip+=.127
    lean=p.get("lean",0)+f*b["posture"]*.28
    r=.15*b["head_scale"]*p.get("headk",1)
    hy=hip+leg-1+r+.041*b["posture"]
    hx=root+p.get("head_x",0)+p.get("hx",0)/h+f*.045*b["posture"]
    top=hy+r-.018+b["neck"]
    w=b["shoulder_w"]*(.5-.15*f*f)
    v=b["hip_w"]*(.5-.153*f*f)
    arm=b["arm_thick"]
    c.save();c.translate(x,y);c.scale(h,h)
    if not p.get("no_shadow"):
        I.ell(c,0,.003,.21,.027);c.set_source_rgba(.1,.075,.14,.16);c.fill()
    def world(pt):
        return x+h*pt[0],y+h*pt[1]
    def rot(q):
        return I._rotate_at(q,(root,hip),lean)
    ankles={};knees={}
    for lab in order:
        side=1 if lab=="r" else -1
        spread=.277*b["hip_w"]*co
        a=(root+side*spread,hip)
        foot=p.get("ankles",{}).get(lab,(side*(spread+.042*abs(f))+(f*.17 if sit else 0),-I._SOLE))
        knee=I._joint(a,foot,(leg-I._SOLE)*.5,f+side*(1-abs(f))*.3)
        if sit: knee=(foot[0],hip)
        knee=p.get("knees",{}).get(lab,knee)
        knees[lab]=world(knee);ankles[lab]=world(foot)
        thick=b["leg_thick"]
        shade=.2*abs(f) if lab!=near else 0
        c.save()
        angle=p.get("foot_roll",{}).get(lab,0)
        c.translate(*foot);c.rotate(angle)
        local=lambda q:I._rotate_at((q[0]-foot[0],q[1]-foot[1]),(0,0),-angle)
        # Keep the sole fixed while shoe width follows the leg.
        _leg_shape(c,thick,ch,local(a),local(knee),(0,0),1,.004,f+side*co*(1-abs(f)),shade=shade)
        c.restore()
        if name in BOX|{"TANK"}:
            _stroke(c,[a,I._between(a,knee,.65)],I.dark(C("bc2334") if name=="TANK" else ch.pants,shade),thick*1.24)
    c.translate(root,hip);c.rotate(lean);c.translate(-root,-hip)
    roll=p.get("face_roll",0)
    def head_space():
        c.save();c.translate(hx,hy);c.rotate(roll);c.scale(r,r)
    head_space()
    I._hair(c,ch,0,0,1,f,False)
    c.restore()
    arms={};hands={}
    def sleeve(lab,front):
        s=1 if lab=="r" else -1
        sh=(root+s*w*co,top+.054+s*p.get("shrug",0))
        target=p.get("reach",{}).get(lab)
        if target is not None:
            wr=I._rotate_at(target,(root,hip),-lean)
            el=I._natural_elbow(sh,wr,1,f,s)
            if lab in p.get("elbows",{}):
                el=I._rotate_at(p["elbows"][lab],(root,hip),-lean)
        else:
            up,lo=p.get(lab+"a",(s*(.12+.32*b["belly"])*co+f*(-.33 if front else .43),f*(.33 if front else 1.16)))
            k=1.19 if name=="STICKS" else .9 if name=="LILY" else 1
            el=(sh[0]+.16*k*math.sin(up),sh[1]+.16*k*math.cos(up))
            wr=(el[0]+.15*k*math.sin(up+lo),el[1]+.15*k*math.cos(up+lo))
        el,wr=_elbow_fix(sh,el,wr,f,target is not None,s)
        arms[lab]=(*(world(rot(q)) for q in (sh,el,wr)),front)
        hands[lab]=world(rot(wr))
        import copy
        cloth=copy.copy(ch)
        if name in BOX|{"TANK"}: cloth.top=C("85533c" if name in BOX else "ce875d")
        if name=="KRUSHER": cloth.top=C("39323a")
        I._sleeve(c,cloth,sh,el,I._between(wr,el,.11),arm/.075,.004,front)
        if name=="ROSIE" and lab==p.get("watch_arm",near) and p.get("watch",True) is not False:
            _watch(c,I._between(wr,el,.29),p.get("watch"))
        if name in BOX:
            I.glossy_ball(c,*wr,.054*(arm/.075)**.45,C("ac50ed"))
            I.glossy_ball(c,*I._between(wr,el,.23),.03,C("7726a3"))
        else:
            I._mitten(c,ch,*wr,(arm/.075)**.62,0)
    behind=[order[0]] if abs(f)>.12 else []
    if p.get("arms_back"): behind=list(order)
    for lab in behind: sleeve(lab,False)
    c.save();c.translate(root,0)
    _garment(c,ch,p,b,f,w,v,top,hip+(.082 if name=="LILY" else .043 if name=="TANK" else .089 if name=="KRUSHER" else .02))
    c.restore()
    I.ell(c,hx,hy+r*.92,r*.69,.038);I.fill_line(c,I.dark(ch.top,.19),.004)
    head_space()
    I.glossy_ball(c,0,0,1,ch.head)
    if back: back_view(c,ch,p)
    else:
        I._hair(c,ch,0,0,1,f,True)
        I._face(c,ch,0,0,1,p,t)
        if p.get("_emo2"): lids(c,ch,p,name,p["_emo2"])
        if name=="DAD": short_hair(c,p);reading_glasses_up(c,p)
        if name=="ANCHOR_M": slick_hair(c,p)
        if name=="KRUSHER":
            _stroke(c,[(-.61+.26*f,-.62),(-.46+.26*f,-.48),(-.53+.26*f,-.45),(-.39+.26*f,-.32)],WHITE,.043)
        if name=="LILY":
            for s in (-1,1):
                I.ell(c,s*.99,-.15,.135,.103);I.fill_line(c,C("ff7540"),.023)
        if p.get("head_overlay"): p["head_overlay"](c)
    c.restore()
    for lab in order:
        if lab not in behind: sleeve(lab,True)
    c.restore()
    if p.get("hold"):
        lab=p.get("grip",near)
        px,py=p.get("prop_center",(0,-.045))
        I._prop_shape(c,p["hold"],hands[lab][0]+px*h,hands[lab][1]+py*h,h*p.get("prop_scale",1),1,h*.004)
    if name=="PIM" and p.get("cane","travel" not in p):
        ax,ay=hands[near]
        end=p.get("cane_end",(ax+.02*h*f,y-.011*h))
        _stroke(c,[end,(ax,ay),(ax+.034*h,ay)],C("713b22"),.023*h)
        I.glossy_ball(c,ax,ay,.033*h,ch.head)
    return dict(head=(*world(rot((hx,hy))),r*h),collar=world(rot((root,top))),hands=hands,
                arms=[arms[k] for k in "lr"],ankles=ankles,knees=knees,h=h)

def draw(c,who,x,floor,pose=None,t=0.,scale=1.,view="front",ch=None,build=None,**kw):
    p=dict(pose or {})
    b=build or p.get("build") or BODY.get(who,BUILD["average"])
    if isinstance(b,str): b=BUILD[b]
    p["_build"]=b
    p.setdefault("motion_yaw",math.asin(clamp(p.get("face",0),-1,1)))
    if view=="back": p.update(_mq_back=True,motion_yaw=0)
    if who=="PIM": p.setdefault("emo","smile")
    if who=="PIM" and abs(math.sin(p["motion_yaw"]))>.25 and "reach" not in p and "travel" not in p and p.get("cane",True):
        p["reach"]={I._limb_order(p["motion_yaw"])[-1]:(math.copysign(.22,p["motion_yaw"]),-.435)}
    if p.get("emo") in ("focused","confident"):
        p["_emo2"]=p["emo"];p["emo"]="neutral"
    args=(c,ch or CAST[who],x,floor,M(b["height"])*scale,p,t)
    # Let the shared recorder see the local geometry exactly once.
    mq=_mq()
    if mq and getattr(mq,"_rec",None) is not None:
        prev=mq._orig["draw_char"]
        mq._orig["draw_char"]=_render
        try: return mq._draw_char(*args)
        finally: mq._orig["draw_char"]=prev
    return _render(*args)
def _leg_shape(c, thick, ch, hip, kn, an, Hs, lw, side, sit=False, shade=0.):
    from ifnlib import dark,mix,ell,fill_line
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

def _watch(c,centre,value):
    """Calculator face in torso space. Pass watch=False for a separate prop layer."""
    c.save()
    c.translate(*centre)
    I.rrect(c,-.049,-.039,.098,.078,.014)
    I.fill_line(c,C("ff8524"),.005,C("9d3f1b"))
    I.rrect(c,-.04,-.029,.08,.033,.005)
    I.fill_line(c,C("d6e8ba"),.003,INK)
    for i in range(5):
        for j in range(2):
            I.rrect(c,-.037+i*.015,.009+j*.012,.012,.009,.002)
            c.set_source_rgb(*INK);c.fill()
    if value is not None and value is not True:
        text=str(value)
        c.select_font_face("monospace",0,1);c.set_font_size(.026)
        c.scale(min(1,.074/max(.001,c.text_extents(text)[4])),1)
        c.move_to(-.5*c.text_extents(text)[4],-.003);c.show_text(text)
    c.restore()
