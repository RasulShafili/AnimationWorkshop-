"""Loser cast. Build widths and leg length are fractions of standing height."""
import copy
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
    "OMAR": I.Ch("OMAR", "3f9a55", head="3a2a24",shoes="17251e"),
    "MAYA": I.Ch("MAYA", "2fb3a6", hair="long", hair_col="9a5a32"),
    "MOM": I.Ch("MOM", "bd5f39", hair="waves", hair_col="855338"),
    "DAD": I.Ch("DAD", "7a5134", pants="3b3a44", shoes="5a3a26"),            # brown jacket; short hair = overlay
    "COACH": I.Ch("COACH", "3b3f47", pants="3b3f47", shoes="ece9ea", hair="cap", hair_col="c23b33"),
    "ANCHOR_M": I.Ch("ANCHOR_M", "484650", pants="2a2f3a", shoes="2a2420", head="3a2a24"),
    "LILY": I.Ch("LILY","ffcc25",hair="braids",hair_col="693a27"),
    "TANK": I.Ch("TANK","ee4438","312737",hair="bun",hair_col="422522"),
    "STICKS": I.Ch("STICKS","fffaf0","e7e4da",hair="flat",hair_col="302321"),
    "KIP": I.Ch("KIP","8845ca","54228c",head="39271f"),
    "KAP": I.Ch("KAP","8845ca","54228c",hair="crest",head="39271f"),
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
    adult_woman=build(1.68,.223,.12,.268,.072,.068,.382,.01,0,.99),
    adult_man=build(1.81,.258,.11,.22,.081,.07,.374,.012,0,.98),
    dad_belly=build(1.83,.28,1,.294,.082,.076,.35,.008,.12,.99))
BUILDS = BUILD
BODY = {k:BUILD[v].copy() for k,v in dict(BEN="average", ROSIE="teen_girl", OMAR="stocky_short",
    MAYA="teen_girl", MOM="adult_woman", DAD="dad_belly", LILY="kid_small", TANK="round_big",
    STICKS="slim_tall", KIP="kid_small", KAP="muscular", PIM="elderly_small", COACH="muscular",
    KRUSHER="muscular", ANCHOR_M="adult_man", REF="average").items()}
BODY["BEN"].update(height=1.40,shoulder_w=.192,hip_w=.178,arm_thick=.059,leg_thick=.051,posture=.18)
BODY["MAYA"].update(height=1.39,leg_len_ratio=.39)
BODY["KIP"].update(height=1.16,shoulder_w=.205,hip_w=.18,head_scale=1.04)
BODY["KAP"].update(height=1.98)
BODY["KRUSHER"].update(height=2.20,shoulder_w=.47,arm_thick=.166,neck=0,hip_w=.284,leg_thick=.108)
BODY["COACH"].update(height=1.86,shoulder_w=.32,arm_thick=.103)
BODY["ROSIE"].update(height=1.35)
BODY["OMAR"]=build(1.43,.251,.025,.19,.072,.067,.395,0,0,1)
BODY["TANK"].update(height=1.36,shoulder_w=.39,hip_w=.44,arm_thick=.145,leg_thick=.135)
BODY["STICKS"].update(height=1.41)
LEADS=set(CAST)
SPEAKS_AS={"ANCHOR_M":"NEWS","PIM":"GRANNY PIM","COACH":"COACH RAY"}
# extras: greys and browns (top, pants, hair kind, hair colour, head) — never blue / pink / green / teal / yellow
_EXTRA = [("7d6e5c", "3d3a40", None, "3a2a1e", "1b1820"), ("7a5f4b", "2f2a2e", "cap", "3b2d24", "3a2a24"),
          ("a39c92", "4a4048", "long", "2b1e18", "1b1820"), ("6e665f", "2b2b33", "bun", "5a3a24", "3a2a24"),
          ("94785f", "3c3440", None, "2b1e18", "1b1820"), ("5f5a57", "45403c", "long", "6b4a32", "3a2a24"),
          ("b3a99c", "3a3540", "beanie", "6d625a", "1b1820"), ("85705d", "2e2b30", None, "2b1e18", "3a2a24"),
          ("9c6b5a", "33303a", "cap", "2b1e18", "1b1820"), ("70675c", "4a4440", "buns", "3b2a20", "3a2a24")]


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
    if p.get("outfit")!="fight" and ch.name not in ("DAD", "HOST", "ANCHOR_M", "ANCHOR_F", "KYLE", "TEACHER", "PILOT", "GIRL"):
        I.ell(c, cx, 1.10, .78, .30); I.fill_line(c, I.dark(ch.top, .10), .03, I.dark(ch.top, .40))
        I.ell(c, cx, 1.04, .52, .14); c.set_source_rgba(*I.dark(ch.top, .35), .6); c.fill()


HOODS={"BEN","ROSIE","MAYA","OMAR","LILY"}
BOX={"KIP","KAP"}
GOLD=C("ffbf39")
WHITE=C("fff9ef")
INK=C("221e2a")

# Keep reach, seat, grip and sole coordinates in the original height units.
from contextvars import ContextVar
_cast_line = ContextVar("loser_cast_line", default="")
_ben_stage = ContextVar("loser_ben_stage", default=0)


def ben_stage(line_id, progress=1.):
    import re
    match = re.match(r"c0([1-8])_([a-z]+)([0-9]+)", line_id)
    if not match:
        return 5 if line_id in ("c01","c04","c05","c06","c07") else 0
    chapter, speaker, number = match.groups()
    n = int(number) if speaker == "n" else 0
    if chapter == "2":
        if speaker == "r": return min(int(number), 2)
        if speaker == "d": return 3
        if n == 11 and progress < .35: return 2
        return int(n >= 8) + int(n >= 10) + int(n >= 11)
    if chapter == "3":
        if n == 1 and progress < .88: return 3
        return 5 if speaker == "y" or n > 8 or (n == 8 and progress >= .39) else 4
    if chapter == "7" and (n > 12 or (n == 12 and progress >= .85)): return 0
    if chapter == "8": return int(n > 6 or (n == 6 and progress >= .46))
    return 5


def set_ben_line(line_id, progress=1.):
    _cast_line.set(line_id)
    _ben_stage.set(ben_stage(line_id, progress))


def set_ben_shot(shot, t, progress):
    """Use the VO cue when present, with line-relative fallback for draft timings."""
    line_id=shot.line.get("id",shot.id)
    if line_id in ("c02_n11","c03_n1","c03_n8","c07_n12","c08_n6"):
        cue="one" if line_id=="c07_n12" else "thump"
        for start,_,word in shot.line.get("words",()):
            if word.lower().strip(" .,!?")==cue:
                progress=float(t>=start)
                break
    set_ben_line(line_id,progress)


def _power_build(who,b,p):
    if who == "KAP":
        return dict(b,shoulder_w=.418,arm_thick=.15,leg_thick=.098)
    if who != "BEN": return b
    stage=p["stage"]
    shoulder,waist,arm,leg,slump,roundness = (
        (.184,.17,.058,.05,.77,0),
        (.194,.172,.06,.051,.14,0),
        (.212,.18,.067,.054,0,0),
        (.263,.176,.085,.061,0,0),
        (.351,.184,.116,.074,0,0),
        (.438,.201,.148,.089,0,0))[stage]
    # Travel clips author their own forward pitch against the original Ben rig.
    if "travel" in p and "lean" in p: slump=b["posture"]
    return dict(b,shoulder_w=shoulder,hip_w=waist,arm_thick=arm,leg_thick=leg,
                posture=slump,belly=roundness,neck=.005 if stage<4 else -.015,
                leg_len_ratio=b["leg_len_ratio"])


def _strong_arm(c,ch,sh,el,wr,width,front):
    """Broad deltoid into the upper arm, overlapping at a common elbow width."""
    r=width*.5
    skin=I.dark(ch.head,0 if front else .19)
    def segment(start,end,upper):
        c.save();c.translate(*start)
        angle=math.atan2(end[1]-start[1],end[0]-start[0])
        c.rotate(angle)
        length=max(.012,math.dist(start,end))
        c.scale(1,r if math.sin(angle)>=0 else -r)
        if upper:
            c.move_to(0,-.96)
            c.curve_to(.35*length,-1.02,.62*length,-1.08,length,-.62)
            c.curve_to(length+.81*r,-.62,length+.81*r,.62,length,.62)
            c.curve_to(.71*length,.78,.65*length,1.19,.29*length,1.04)
            c.curve_to(-1.18*r,1.03,-1.14*r,-.92,0,-.96)
        else:
            c.move_to(0,-.61)
            c.curve_to(.26*length,-1.11,.61*length,-.68,length,-.42)
            c.line_to(length,.42)
            c.curve_to(.53*length,.53,.26*length,1.02,0,.61)
            c.curve_to(-.8*r,.52,-.8*r,-.52,0,-.61)
        c.close_path()
        g=cairo.LinearGradient(0,-1,0,1.08)
        for u,tint in [(0,I.dark(skin,.55)),(.27,I.mix(skin,WHITE,.17)),(.63,skin),(1,I.dark(skin,.66))]:
            g.add_color_stop_rgb(u,*tint)
        c.set_source(g);c.fill_preserve();c.clip()
        c.scale(r,1)
        L=length/r
        if upper:
            c.move_to(.08,.51);c.curve_to(.37,.27,.53,-.06,L*.82,.28)
            c.set_source_rgba(0,0,0,.34);c.set_line_width(.055);c.stroke()
            if ch.top!=ch.head:
                # Cloth follows the muscle contour. Only the torn hem crosses it.
                edge=[(.7,-1.1),(.52,-.67),(.76,-.43),(.41,-.17),
                      (.66,.17),(.39,.39),(.68,.73),(.53,1.16)]
                c.move_to(-1.4,-1.1)
                for pt in edge: c.line_to(*pt)
                c.line_to(-1.4,1.16);c.close_path()
                blue=I.dark(ch.top,0 if front else .18)
                cloth=cairo.LinearGradient(0,-1,0,1)
                for u,col in [(0,I.dark(blue,.36)),(.32,I.mix(blue,WHITE,.32)),(.65,blue),(1,I.dark(blue,.51))]:
                    cloth.add_color_stop_rgb(u,*col)
                c.set_source(cloth);c.fill()
                _stroke(c,edge,C("9ddaff"),.067)
        c.move_to(.08,-.66);c.curve_to(.21,-.74,L*.36,-.7,L*.51,-.59)
        c.set_line_width(.049);c.set_source_rgba(1,1,1,.38);c.stroke()
        c.restore()
    segment(sh,el,True)
    segment(el,wr,False)


def _ben_arm(c,ch,sh,el,wr,width,front,stage):
    if stage>=4:
        return _strong_arm(c,ch,sh,el,wr,width,front)
    if not stage:
        I._sleeve(c,ch,sh,el,wr,width/.075,.004,front)
        I.ell(c,*wr,.035,.032);I.fill_line(c,I.dark(ch.top,.18),.003)
        return
    if stage>=3:
        _power_arm(c,ch,sh,el,width,front,stage)
    # Roll follows the forearm, even in a foreshortened grip.
    cuff=I._between(el,wr,(0,.63,.31,0,0,0)[stage])
    if stage<3: I._sleeve(c,ch,sh,el,cuff,width/.075,.004,front)
    skin=I.dark(ch.head,0 if front else .16)
    radius=(0,.024,.029,.049,.052,.066)[stage]
    c.save();c.translate(*cuff);c.rotate(math.atan2(wr[1]-cuff[1],wr[0]-cuff[0]))
    L=math.dist(cuff,wr)
    # Elliptical head-material gradient fitted to the solved forearm.
    g=cairo.RadialGradient(-.34,-.42,0,0,0,1)
    for u,col in [(0,I.mix(skin,WHITE,.16)),(.57,skin),(1,I.dark(skin,.34))]:
        g.add_color_stop_rgb(u,*col)
    rx=max(.012,.63*L)
    g.set_matrix(cairo.Matrix(xx=1/rx,yy=1/radius,x0=-.43*L/rx))
    c.move_to(-.015,0)
    for side in (-1,1):
        if side<0: c.curve_to(-.01,-radius*1.36,L*.78,-radius*1.18,L,-radius*.42)
        else: c.curve_to(L*.78,radius*1.18,-.01,radius*1.36,-.015,0)
        if side<0: c.line_to(L,radius*.42)
    c.close_path();c.set_source(g);c.fill_preserve();c.set_source_rgb(*I.dark(skin,.55));c.set_line_width(.003);c.stroke()
    c.save();c.translate(.36*L,-.46*radius);c.rotate(.38)
    c.scale(.23*min(radius,L+.001),.13*radius)
    shine=cairo.RadialGradient(0,0,0,0,0,1)
    shine.add_color_stop_rgba(0,1,1,1,.68);shine.add_color_stop_rgba(1,1,1,1,0)
    I.ell(c,0,0,1,1);c.set_source(shine);c.fill()
    I.ell(c,0,0,.36,.35);c.set_source_rgba(1,1,1,.82);c.fill()
    c.restore()
    if stage>=3:
        c.restore()
        return
    for dx,col in [(-.013,I.dark(ch.top,.32)),(-.004,ch.top)]:
        _stroke(c,[(dx,-width*.45),(dx,width*.45)],col,.015)
    c.restore()


def _power_arm(c,ch,sh,el,width,front,stage):
    # Local +x runs down the humerus. Cap and torn edge rotate with it.
    c.save()
    c.translate(*sh)
    angle=math.atan2(el[1]-sh[1],el[0]-sh[0])
    c.rotate(angle)
    L=max(.015,math.dist(sh,el))
    r=width*.5
    c.scale(L,r if math.sin(angle)>=0 else -r)
    blue=I.dark(ch.top,0 if front else .2)
    ink=I.dark(blue,.55)
    base=blue if stage==3 else ch.head
    def finish(col,light):
        g=cairo.RadialGradient(.52,-.44,0,.56,0,1.12)
        g.set_matrix(cairo.Matrix(xx=2,x0=-.52))
        for u,tint in [(0,I.mix(col,WHITE,light)),(.57,col),(1,I.dark(col,.49))]:
            g.add_color_stop_rgb(u,*tint)
        c.set_source(g);c.fill_preserve()
        c.set_source_rgb(*I.dark(col,.6));c.set_line_width(.035);c.stroke()
    c.move_to(.04,0)
    c.curve_to(.18,-.7,.39,-.87,.64,-.93)
    c.curve_to(.88,-.96,.96,-.47,1.08,-.36)
    c.curve_to(1.21,.18,1.04,.56,.86,.55)
    c.curve_to(.65,1.44,.34,1.04,.21,.61)
    c.close_path();finish(base,.25)
    c.move_to(.31,.08)
    c.curve_to(.54,-.19,.8,-.28,.94,.38)
    c.curve_to(.68,1.54,.37,1.1,.31,.08)
    finish(base,.32)
    I.ell(c,.57,.29,.062,.062);c.set_source_rgba(1,1,1,.61);c.fill()
    c.restore()
    I.ell(c,*el,.57*r,.57*r)
    c.set_source_rgb(*I.dark(base,.28));c.fill()
    if ch.top==ch.head:
        I.glossy_ball(c,*sh,r,ch.head)
        return
    # Shoulder dome, wrapped sleeve rim and stretch folds.
    c.save();c.translate(*sh);c.rotate(angle)
    c.scale(r,r)
    c.move_to(.8,-1.02)
    c.curve_to(-1.56,-1.36,-1.54,1.39,.8,1.02)
    edge=[(.8,-1),(.65,-.64),(.93,-.47),(.57,-.22),(.81,.14),(.58,.36),(.94,.78),(.8,1)]
    if stage==5:
        for q in reversed(edge): c.line_to(*q)
    else:
        c.curve_to(.43,.52,.43,-.52,.8,-1)
    c.close_path()
    g=cairo.RadialGradient(-.37,-.31,0,0,0,1.12)
    for u,col in [(0,I.mix(blue,WHITE,.4)),(.61,blue),(1,I.dark(blue,.34))]:
        g.add_color_stop_rgb(u,*col)
    c.set_source(g);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.065);c.stroke()
    c.clip()
    if stage==5: _stroke(c,edge,C("99d6ff"),.12)
    for y in (-.63,.58):
        _stroke(c,[(.82,y),(.29,y*.85),(.05,y*.53)],ink,.062)
        _stroke(c,[(.65,y-.09),(.32,y*.85-.09)],C("79bfff"),.053)
    c.restore()


def _power_top(c,ch,p,f,w,v,top,bot):
    blue=ch.top
    ink=I.dark(blue,.53)
    stage=p["stage"]
    c.save();c.translate(0,top)
    H=bot-top
    rise=(.018,.053,.098)[stage-3]
    c.move_to(0,-rise)
    for side in (1,-1):
        c.save();c.scale(side,1)
        if side==1:
            c.curve_to(.61*w,-rise,.68*w,.009,w,.027)
            c.curve_to(1.13*w,H*.41,v,H*.61,v,H*.89)
            c.line_to(v,H);c.line_to(-v,H)
        else:
            c.line_to(v,H*.89)
            c.curve_to(v,H*.61,1.13*w,H*.41,w,.027)
            c.curve_to(.68*w,.009,.61*w,-rise,0,-rise)
        c.restore()
    c.close_path()
    g=cairo.LinearGradient(-w,0,w,0)
    for u,col in [(0,ink),(.41,blue),(.77,I.dark(blue,.12)),(1,ink)]:
        g.add_color_stop_rgb(u,*col)
    c.set_source(g);c.fill_preserve();c.set_line_width(.005);c.set_source_rgb(*ink);c.stroke_preserve();c.clip()
    mid=f*w*.69
    for side in (-1,1):
        c.save();c.translate(mid,0);c.scale(side,1)
        span=w-side*mid
        def plate(x,y,h,light):
            c.save();c.translate(.002,y);c.scale(x,h)
            c.move_to(0,.23)
            c.curve_to(.22,-.04,.72,-.08,1,.1)
            c.curve_to(.92,.93,.81,.96,.16,.96)
            c.curve_to(-.04,.92,0,.65,0,.23)
            g=cairo.RadialGradient(.39,.28,0,.43,.42,.65)
            for u,col in [(0,I.mix(blue,WHITE,light)),(.58,blue),(1,I.dark(blue,.38))]:
                g.add_color_stop_rgb(u,*col)
            c.set_source(g);c.fill_preserve();c.set_source_rgb(*I.dark(blue,.38));c.set_line_width(.042);c.stroke()
            c.restore()
        if not p.get("_mq_back"):
            plate(span*.96,H*.09,H*.42,.16+.09*(stage-3))
            if stage==5 or (stage==4 and p.get("outfit")=="fight"):
                for j in range(3):
                    plate((.079-j*.009)*(1-side*f*.72),H*(.51+j*.136),H*.137,.22)
            if p.get("outfit")!="fight":
                _stroke(c,[(.022,.012),(.026,.073)],WHITE,.005)
        for j in range(2):
            y=H*(.73+j*.096)
            _stroke(c,[(v-side*mid+.024,y-.04),(v*.58-side*mid*.58,y)],I.dark(blue,.32),.006)
        c.restore()
    _stroke(c,[(mid,H*.19),(mid,H*(.9 if stage==5 else .47))],ink,.005)
    _stroke(c,[(-v,H-.022),(v,H-.022)],ink,.005)
    c.restore()


def _garment(c,ch,p,b,f,w,v,top,bot):
    name=ch.name
    if name=="BEN" and p["stage"]>=3:
        return _power_top(c,ch,p,f,w,v,top,bot)
    # Cubic side seams keep the extra volume on the leading edge in profile.
    left,right=[b["belly"]*(.081+(.113 if name=="DAD" else .066)*s*f) for s in (-1,1)]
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
        if name=="STICKS" or (name=="KRUSHER" and p.get("robe")):
            trim=GOLD if name=="KRUSHER" else C("bcb6ae")
            for s in (-1,1):
                line([(mid+s*w*.55,top),(mid,top+.142),(mid-s*.045,bot-.052)],trim,.018)
        line([(-.4,bot-.041),(.4,bot-.041)],belt,.045)
        if name=="KRUSHER" and not p.get("robe"):
            line([(-.2,bot-.01),(.2,bot-.01)],INK,.022)
        elif name in ("TANK","STICKS","KRUSHER"):
            line([(mid-.04,bot),(mid,bot-.05),(mid+.04,bot)],belt,.022)
        else:
            I.ell(c,mid,bot-.041,.027,.022);I.fill_line(c,GOLD,.003,INK)
    elif name=="OMAR":
        line([(-w*.7,top),(mid,top+.06),(w*.7,top)],WHITE,.014)
        for side in (-1,1):
            line([(side*w*.87,top),(side*v*.85,bot)],C("f8dc55"),.009)
        c.select_font_face("sans",0,1);c.set_font_size(.126)
        c.move_to(mid-c.text_extents("9")[4]/2,top+.178)
        c.set_source_rgb(*WHITE);c.show_text("9")
    elif name=="MOM":
        c.new_path();c.move_to(mid-.066,top);c.line_to(mid+.066,top)
        c.line_to(mid+.035,bot);c.line_to(mid-.035,bot)
        c.close_path();I.fill_line(c,C("ffead0"),.005,C("913f29"))
        for s in (-1,1):
            line([(mid+s*.074,top),(mid+s*.045,bot)],C("e38c61"),.012)
        for j in range(3):
            I.glossy_ball(c,mid,top+.105+.043*j,.007,C("bf7c52"))
    elif name=="BEN" and p.get("outfit")=="fight":
        line([(-w*.68,top+.013),(mid,top+.066),(w*.68,top+.013)],WHITE,.009)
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
    if name=="KRUSHER":
        cy=bot-.049
        line([(-.4,cy),(.4,cy)],INK,.081)
        for side in (-1,1):
            line([(-.4,cy+side*.035),(.4,cy+side*.035)],GOLD,.006)
            for j in range(3):
                I.ell(c,mid+side*(.071+j*.026),cy,.008,.012);I.fill_line(c,GOLD,.002)
        I.ell(c,mid,cy,.062,.046);I.fill_line(c,GOLD,.004,INK)
        I.ell(c,mid,cy,.047,.034);I.fill_line(c,C("78371f"),.004,C("fff1af"))
        c.move_to(mid-.029,cy-.014)
        for dx,dy in [(-.012,-.003),(0,-.022),(.012,-.003),(.029,-.014),(.02,.016),(-.02,.016)]:
            c.line_to(mid+dx,cy+dy)
        c.close_path();I.fill_line(c,GOLD,.002)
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
    lean=p.get("lean",0)+(0 if p.get("upright") else f*b["posture"]*.28)
    r=.15*b["head_scale"]*p.get("headk",1)
    stage=p.get("stage",0) if name=="BEN" else 0
    hy=hip+leg-1+r+.041*b["posture"]-(0 if sit else .004*stage)
    hx=root+p.get("head_x",0)+p.get("hx",0)/h+f*.045*b["posture"]
    top=hy+r-.018+b["neck"]
    w=b["shoulder_w"]*(.5-.15*f*f)
    v=b["hip_w"]*(.5-.153*f*f)
    if name=="KRUSHER" and p.get("robe"): v*=1.59
    fight=p.get("outfit")=="fight" and name in ("BEN","KRUSHER","KIP")
    boxer=fight and name in ("BEN","KIP")
    kit=ch.top if name=="BEN" else C("923ed5") if name=="KIP" else C("201d29")
    trim=WHITE if name=="KIP" else GOLD
    arm=b["arm_thick"]
    c.save();c.translate(x,y);c.scale(h,h)
    if p.get("aura") and (stage==5 or name in ("KRUSHER","TANK","KAP","KIP","STICKS","PIM")):
        import lo_fx
        lo_fx.power_aura(c,root,hip+leg,1,t,gold=stage==5)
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
        extra=(.025,.044,.064)[stage-3]*co if stage>=3 and not sit else .024*co if name=="KIP" else 0
        foot=p.get("ankles",{}).get(lab,(side*(spread+extra+.042*abs(f))+(f*.17 if sit else 0),-I._SOLE))
        knee=I._joint(a,foot,(leg-I._SOLE)*.5,f+side*(1-abs(f))*.3)
        front_seat=sit and abs(f)<.48 and lab not in p.get("knees",{})
        if sit:
            knee=(foot[0],hip)
            if front_seat:
                knee=(root+side*(spread+.055)+f*.13,hip+.041)
        knee=p.get("knees",{}).get(lab,knee)
        knees[lab]=world(knee);ankles[lab]=world(foot)
        thick=b["leg_thick"]
        shade=.2*abs(f) if lab!=near else 0
        c.save()
        angle=p.get("foot_roll",{}).get(lab,0)
        c.translate(*foot);c.rotate(angle)
        local=lambda q:I._rotate_at((q[0]-foot[0],q[1]-foot[1]),(0,0),-angle)
        # Keep the sole fixed while shoe width follows the leg.
        leg_ch=ch
        if fight:
            leg_ch=copy.copy(ch)
            leg_ch.pants=ch.head if name=="BEN" else C("85533c" if boxer else "80452d")
            leg_ch.shoes=I.dark(kit,.28)
            shin=local(knee)
        _leg_shape(c,thick,leg_ch,local(a),local(knee),(0,0),1,.004,f+side*co*(1-abs(f)),shade=shade)
        if front_seat:
            # Thigh comes towards camera. The kneecap overlaps the top of the shin.
            thigh=I.dark(leg_ch.pants,shade)
            _stroke(c,[local(a),local(knee)],thigh,thick*1.18)
            kx,ky=local(knee)
            I.ell(c,kx,ky,.67*thick,.56*thick)
            I.fill_line(c,I.mix(thigh,WHITE,.09),.003,I.dark(thigh,.4))
            _stroke(c,[(kx-.32*thick,ky+.24*thick),(kx+.24*thick,ky+.34*thick)],thigh,.005)
        if fight:
            _boot(c,shin,thick,kit,trim)
        c.restore()
        if name=="OMAR":
            _stroke(c,[knee,I._between(knee,foot,.83)],WHITE,thick*.91)
            for u in (.12,.23):
                _stroke(c,[I._between(knee,foot,u),I._between(knee,foot,u+.048)],ch.top,thick*.94)
            _stroke(c,[a,I._between(a,knee,.69)],ch.pants,thick*1.32)
        if fight:
            _shorts(c,a,knee,thick,side,co,I.dark(kit,shade),trim)
        elif name in BOX|{"TANK","KRUSHER"}:
            _stroke(c,[a,I._between(a,knee,.65)],I.dark(C("bc2334") if name=="TANK" else ch.pants,shade),thick*1.24)
    c.translate(root,hip);c.rotate(lean);c.translate(-root,-hip)
    roll=p.get("face_roll",0)
    def head_space():
        c.save();c.translate(hx,hy);c.rotate(roll);c.scale(r,r)
    head_space()
    if name=="BEN" and stage==0 and not fight:
        # A loose fold behind the nape, shifted toward the rear in profile.
        c.save();c.translate(-.37*f,0)
        c.move_to(-1.03,.01)
        c.curve_to(-1.23,.32,-1.06,.97,-.56,1.12)
        c.curve_to(.08,1.34,1.24,1.02,1.03,.01)
        c.curve_to(.45,.28,-.48,.28,-1.03,.01)
        c.close_path();I.fill_line(c,I.dark(ch.top,.13),.04,I.dark(ch.top,.54))
        c.move_to(-1.03,.07);c.curve_to(-.95,.93,.85,1.27,1.02,.07)
        c.set_line_width(.105);c.set_source_rgb(*ch.top);c.stroke()
        c.restore()
    I._hair(c,ch,0,0,1,f,False)
    _identity(c,name,f,True)
    c.restore()
    arms={};hands={}
    def solve(lab,front):
        s=1 if lab=="r" else -1
        sh=(root+s*w*co,top+.054+s*p.get("shrug",0))
        if stage>=4:
            # Keep a profile shoulder behind the jaw as it turns toward camera.
            sh=(sh[0]-.061*f**3,sh[1]+.056*f*f)
        target=p.get("reach",{}).get(lab)
        guard=(name=="KIP" or (boxer and p["gloves"])) and target is None and lab+"a" not in p
        if guard:
            target=rot((root+s*.078*co+f*(.21 if front else .28 + (.065 if boxer and stage>=4 else 0)),top+.102+s*.009))
        if target is not None:
            wr=I._rotate_at(target,(root,hip),-lean)
            el=I._natural_elbow(sh,wr,1,f,s)
            # Preserve the contact point on long reaches. The stock solver
            # collapses the elbow to the midpoint past two bone lengths.
            if not guard and math.dist(sh,wr)>.308 and name in ("BEN","MOM","OMAR","KRUSHER","KAP"):
                dx,dy=wr[0]-sh[0],wr[1]-sh[1]
                turn=math.copysign(.17,f) if abs(f)>.2 else -s*.17
                el=(sh[0]+.5*dx-turn*dy,sh[1]+.5*dy+turn*dx)
            if guard and abs(f)<=.25:
                el=(sh[0]+s*.104,sh[1]+.112)
            if lab in p.get("elbows",{}):
                el=I._rotate_at(p["elbows"][lab],(root,hip),-lean)
        else:
            up,lo=p.get(lab+"a",(s*(.12+.32*b["belly"])*co+f*(-.33 if front else .43),f*(.33 if front else 1.16)))
            if name in ("DAD","TANK") and not front and lab+"a" not in p:
                up,lo=s*.41*co-.18*f,1.26*f
            if lab+"a" not in p and name in ("BEN","MOM","OMAR","KRUSHER") and not sit:
                # Keep the near wrist outside the thigh even in profile.
                up=s*(.22+.17*abs(f)+.025*stage)-.11*f
                lo=.22*f
            k=1.19 if name=="STICKS" else .9 if name=="LILY" else 1
            el=(sh[0]+.16*k*math.sin(up),sh[1]+.16*k*math.cos(up))
            wr=(el[0]+.15*k*math.sin(up+lo),el[1]+.15*k*math.cos(up+lo))
        el,wr=_elbow_fix(sh,el,wr,0 if name=="KIP" and abs(f)<=.25 else f,target is not None,s)
        return sh,el,wr
    behind=[order[0]] if abs(f)>.12 else []
    if p.get("arms_back"): behind=list(order)
    if p.get("arms_front"): behind=[]
    joints={lab:solve(lab,lab not in behind) for lab in order}
    if boxer:
        radius=_glove_radius(arm,p["gloves"])
        # Work in torso coordinates so the guard follows leans and falls.
        for lab in order:
            sh,el,wr=joints[lab]
            if abs(wr[0]-root)<v+.7*radius and wr[1]>hip-.055-radius:
                wr=(wr[0],hip-.055-radius)
                el=I._natural_elbow(sh,wr,1,f,1 if lab=="r" else -1)
                joints[lab]=(sh,el,wr)
        far=order[0]
        sh,el,wr=joints[far]
        other=joints[near][2]
        gap=math.dist(wr,other)
        clearance=radius*(2.12 if p["gloves"] else 2.34)
        if gap<clearance:
            # Keep the lead hand on its authored contact.
            dx,dy=(wr[0]-other[0],wr[1]-other[1])
            if gap<.001: dx,dy,gap=(1 if far=="r" else -1),0,1
            wr=(other[0]+dx*clearance/gap,other[1]+dy*clearance/gap)
            if abs(wr[0]-root)<v+.7*radius and wr[1]>hip-.055-radius:
                wr=(other[0]+math.copysign(clearance,dx),other[1])
            el=I._natural_elbow(sh,wr,1,f,1 if far=="r" else -1)
            joints[far]=(sh,el,wr)
        # A close guard can fold the far arm back onto itself. Foreshorten
        # the projected bones while preserving the glove contact.
        for lab,(sh,el,wr) in joints.items():
            if abs(f)>.25 and not _ik_ok(sh,el,wr,f):
                dx,dy=wr[0]-sh[0],wr[1]-sh[1]
                k=math.copysign(min(.92,.1/max(.001,math.hypot(dx,dy))),f)
                el=(sh[0]+dx*.5-dy*k,sh[1]+dy*.5+dx*k)
                if not _ik_ok(sh,el,wr,f):
                    el=I._between(sh,wr,.5)
                joints[lab]=(sh,el,wr)
    def sleeve(lab,front):
        s=1 if lab=="r" else -1
        sh,el,wr=joints[lab]
        arms[lab]=(*(world(rot(q)) for q in (sh,el,wr)),front)
        hands[lab]=world(rot(wr))
        cloth=copy.copy(ch)
        if name in BOX|{"TANK"}: cloth.top=C("85533c" if name in BOX else "ce875d")
        if name=="KRUSHER": cloth.top=C("80452d")
        if fight and name=="BEN" and stage<4:
            cloth.top=ch.head
            I._sleeve(c,cloth,sh,el,wr,arm/.075,.004,front)
        elif name=="BEN":
            if fight: cloth.top=ch.head
            _ben_arm(c,cloth,sh,el,wr,arm,front,4 if stage==3 and lab in p.get("palms",()) else stage)
        elif name in ("KRUSHER","TANK","KAP"):
            _athlete_arm(c,cloth,sh,el,wr,arm,front)
        else:
            I._sleeve(c,cloth,sh,el,I._between(wr,el,.11),arm/.075,.004,front)
        if name=="ROSIE" and lab==p.get("watch_arm",near) and p.get("watch",True) is not False:
            _watch(c,wr,el,p.get("watch"))
        if name=="PIM" and lab==near and p.get("cane","travel" not in p): return
        if boxer:
            _fight_hand(c,el,wr,arm,kit,p["gloves"],lab in p.get("palms",()))
        elif name in BOX:
            I.glossy_ball(c,*wr,.054*(arm/.075)**.45,C("ac50ed"))
            I.glossy_ball(c,*I._between(wr,el,.23),.03,C("7726a3"))
        else:
            if name=="TANK": cloth.head=cloth.top
            if lab==p.get("feather_hand"):
                _open_fingers(c,wr,ch.head)
                return
            if lab in p.get("palms",()):
                I.ell(c,*wr,.056,.016);I.fill_line(c,ch.head,.003)
                I.ell(c,wr[0]-s*.032,wr[1]-.011,.016,.013);I.fill_line(c,ch.head,.002)
                return
            size=(.54,.88,1,1.19,1.55,1.98)[stage] if name=="BEN" else (arm/.075)**.62
            I._mitten(c,cloth,*wr,size,0)
    for lab in behind: sleeve(lab,False)
    c.save();c.translate(root,0)
    if name in ("KRUSHER","KAP","TANK"):
        I.ell(c,0,top+.05,w*1.04,.095)
        I.fill_line(c,I.dark(ch.top,.09),.004,I.dark(ch.top,.53))
    _garment(c,ch,p,b,f,w,v,top,hip+(.082 if name=="LILY" else .043 if name=="TANK" else .119 if name=="KRUSHER" and p.get("robe") else .02))
    if fight and name=="BEN":
        width=v+.009
        I.rrect(c,-width,hip-.026,2*width,.063,.013)
        I.fill_line(c,I.dark(kit,.34),.004)
        I.rrect(c,-width,hip-.017,width*2,.032,.006)
        I.fill_line(c,GOLD,.003)
        c.save();c.translate(f*v*.7,hip);c.scale(.029,.029)
        I.ell(c,0,0,1,1);I.fill_line(c,kit,.12,INK)
        _bolt(c,0,0,.74)
        c.restore()
    c.restore()
    if name not in ("KRUSHER","MOM") and not fight:
        I.ell(c,hx,hy+r*.92,r*.69,.038);I.fill_line(c,I.dark(ch.top,.19),.004)
    head_space()
    I.glossy_ball(c,0,0,1,ch.head)
    if back: back_view(c,ch,p)
    else:
        I._hair(c,ch,0,0,1,f,True)
        if p.get("_snarl"):
            # Keep the shared eyes and brows, replacing only the mouth.
            c.save();c.rectangle(-2,-2,4,2.32);c.clip()
        I._face(c,ch,0,0,1,p,t)
        if p.get("_snarl"): c.restore()
        if p.get("_emo2"): lids(c,ch,p,name,p["_emo2"])
        _identity(c,name,f,False)
        if name=="DAD":
            short_hair(c,p,curls=False)
            if p.get("head_glasses",True): reading_glasses_up(c,p)
        if name=="ANCHOR_M": slick_hair(c,p);_quiff(c,f)
        if p.get("_snarl"):
            turn=_f(p)
            c.save();c.translate(math.sin(turn*1.11)*.66,.445)
            c.rotate(-.13*turn);c.scale(1-.37*abs(turn),1)
            c.move_to(-.29,.072);c.curve_to(-.26,-.115,.23,-.115,.29,.072)
            c.line_to(.24,.11);c.curve_to(.09,.062,-.13,.062,-.24,.11)
            c.close_path();I.fill_line(c,WHITE,.024,INK)
            _stroke(c,[(-.235,.031),(0,.01),(.235,.031)],C("655666"),.02)
            for tx in (-.14,0,.14): _stroke(c,[(tx,-.044),(tx,.07)],C("918494"),.012)
            c.restore()
        if name=="KRUSHER":
            c.save();I.ell(c,0,0,.99,.99);c.clip()
            _stroke(c,[(-.75+.26*f,-.62),(-.57+.26*f,-.36),(-.67+.26*f,-.33),(-.51+.26*f,-.08)],C("ff9770"),.064)
            c.restore()
        if name=="LILY":
            for s in (-1,1):
                I.ell(c,s*.99,-.15,.135,.103);I.fill_line(c,C("ff7540"),.023)
        if p.get("head_overlay"): p["head_overlay"](c)
    if fight and name=="BEN":
        _band(c,f,kit)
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
        I._mitten(c,ch,ax,ay,h*(arm/.075)**.62,0)
    return dict(head=(*world(rot((hx,hy))),r*h),collar=world(rot((root,top))),hands=hands,
                arms=[arms[k] for k in "lr"],ankles=ankles,knees=knees,h=h)

def draw(c,who,x,floor,pose=None,t=0.,scale=1.,view="front",ch=None,build=None,**kw):
    p=dict(pose or {})
    for key in ("robe","head_glasses","stage","aura","outfit","gloves","line_id","shot_id"):
        if key in kw: p[key]=kw[key]
    b=build or p.get("build") or BODY.get(who,BUILD["average"])
    if isinstance(b,str): b=BUILD[b]
    if who=="BEN":
        line=p.get("line_id") or p.get("shot_id")
        p.setdefault("stage",ben_stage(line) if line else _ben_stage.get())
    import re
    cue=re.match(r"c0[137](?:_[a-z]+[0-9]+)?",p.get("line_id") or p.get("shot_id") or _cast_line.get())
    line=cue.group() if cue else ""
    boxing=line=="c03_n7"
    ring=line.startswith("c01") or (line.startswith("c07") and line!="c07_nw1")
    if who=="KRUSHER":
        p.setdefault("robe",p.get("outfit","robe" if line=="c07_n1" else "fight")=="robe")
        p["outfit"]="robe" if p["robe"] else "fight"
        if not p["robe"] and p.get("emo","neutral") in ("neutral","focused","confident","angry"):
            p["emo"]="angry"
            p["_snarl"]=p.get("mouth",0)<.12
    elif who in ("BEN","KIP"):
        p.setdefault("outfit","fight" if boxing or (ring and who=="BEN") else "hoodie")
        p.setdefault("gloves",boxing or who=="KIP")
    if who=="KIP": p.setdefault("emo","confident")
    if build is None and "build" not in p: b=_power_build(who,b,p)
    p["_build"]=b
    p.setdefault("motion_yaw",math.asin(clamp(p.get("face",0),-1,1)))
    if view=="back": p.update(_mq_back=True,motion_yaw=0)
    if who=="PIM": p.setdefault("emo","smile")
    if who=="PIM" and abs(math.sin(p["motion_yaw"]))>.25 and "reach" not in p and "travel" not in p and p.get("cane",True):
        far,near=I._limb_order(p["motion_yaw"])
        p.setdefault(far+"a",(-.51*math.sin(p["motion_yaw"]),1.35*math.sin(p["motion_yaw"])))
        p["reach"]={near:(math.copysign(.22,p["motion_yaw"]),-.435)}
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
    if ch.name=="OMAR":
        for j in range(4):
            xx=x0+sw*(.17+.22*j)
            _stroke(c,[(xx,base-.006),(xx,base)],C("171624"),.009)
        _stroke(c,[(x0+sw*.3,base-.031),(x0+sw*.51,base-.014),(x0+sw*.76,base-.026)],C("f8dc55"),.007)
    elif ch.laces:
        for j in range(3):
            c.new_path(); c.move_to(an[0] - sw * .18, an[1] - shh * .18 + j * shh * .16); c.line_to(an[0] + sw * .18, an[1] - shh * .18 + j * shh * .16)
            c.set_source_rgb(*ch.laces); c.set_line_width(lw * 1.2); c.stroke()
    return an

def _watch(c,wr,el,value):
    """Calculator face in torso space. Pass watch=False for a separate prop layer."""
    c.save()
    c.translate(*I._between(wr,el,.43))
    angle=math.atan2(wr[1]-el[1],wr[0]-el[0])-math.pi/2
    c.rotate((angle+math.pi/2)%math.pi-math.pi/2)
    I.rrect(c,-.038,-.019,.076,.038,.008)
    I.fill_line(c,C("ed6614"),.004,C("92340b"))
    c.scale(.54,.54)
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

def _athlete_arm(c,ch,sh,el,wr,width,front):
    # Taper the upper and lower contours independently around the solved joints.
    soft=ch.name=="TANK"
    tone=I.dark(ch.top,0 if front else .18)
    I._sleeve(c,ch,sh,el,I._between(wr,el,.12),width*.40/.075,.004,front)
    def muscle(a,b,profile,start,end):
        length=max(.001,math.dist(a,b))
        c.save();c.translate(*a);c.rotate(math.atan2(b[1]-a[1],b[0]-a[0]))
        c.new_path();c.move_to(0,-start*width)
        for x1,y1,x2,y2,x3,y3 in profile:
            c.curve_to(x1*length,-y1*width,x2*length,-y2*width,x3*length,-y3*width)
        c.arc(length,0,end*width,-math.pi/2,math.pi/2)
        points=[(0,start)]+[(q[4],q[5]) for q in profile]
        for q,(x0,y0) in reversed(list(zip(profile,points))):
            c.curve_to(q[2]*length,q[3]*width,q[0]*length,q[1]*width,x0*length,y0*width)
        c.arc(0,0,start*width,math.pi/2,1.5*math.pi)
        c.close_path()
        g=cairo.LinearGradient(0,-width*.6,0,width*.6)
        for u,col in [(0,I.dark(tone,.25)),(.37,I.mix(tone,WHITE,.13)),(.65,tone),(1,I.dark(tone,.24))]:
            g.add_color_stop_rgb(u,*col)
        c.set_source(g);c.fill_preserve();c.set_source_rgb(*I.dark(tone,.56));c.set_line_width(.0035);c.stroke()
        c.restore()
    upper=[(.32,.65,.76,.59,1,.41)] if soft else [(.12,.56,.28,.55,.38,.49),(.59,.615,.85,.51,1,.335)]
    muscle(sh,el,upper,.51,.41 if soft else .335)
    muscle(el,wr,[(.32,.57,.55,.43,1,.239)],.40 if soft else .335,.239)
    if ch.name=="KRUSHER":
        c.save();c.translate(*el);c.rotate(math.atan2(wr[1]-el[1],wr[0]-el[0]))
        L=math.dist(el,wr)
        for pts in [[(.02,-.14),(.27,-.05),(.43,-.16),(.72,-.09)],[(.27,-.05),(.39,.12),(.57,.18)]]:
            _stroke(c,[(a*L,b*width) for a,b in pts],C("e5a673"),width*.036,.74)
        c.restore()
    if not soft:
        I.ell(c,*sh,width*.513,width*.495)
        g=cairo.RadialGradient(sh[0]-.024,sh[1]-.028,.001,*sh,width*.55)
        g.add_color_stop_rgb(0,*I.mix(tone,WHITE,.23));g.add_color_stop_rgb(1,*tone)
        c.set_source(g);c.fill()

def _identity(c,name,f,behind):
    if name=="STICKS":
        c.save();c.translate(0,-.074)
        side=-1 if f>=0 else 1
        if behind:
            for off in (.12,.59):
                _stroke(c,[(side*.79,-.655),(side*1.22,-.48+off),(side*1.413,-.65+off*1.56)],C("c7272f"),.145)
        else:
            I.rrect(c,-.798,-1.055,1.596,.418,.11);I.fill_line(c,C("322627"),.032)
            for j in range(11):
                _stroke(c,[(-.68+.13*j,-.985),(-.64+.13*j,-.844)],C("533f39"),.044)
            I.rrect(c,-.825,-.776,1.65,.188,.068);I.fill_line(c,C("ef353c"),.026,C("9c192d"))
            I.ell(c,side*.834,-.681,.142,.145);I.fill_line(c,C("df2734"),.021)
        c.restore()
    if name=="MOM":
        if behind:
            I.rrect(c,-1.13,-.985,2.26,2.545,.82);I.fill_line(c,C("693622"),.035)
            for s in (-1,1):
                I.ell(c,s*.89,1.04,.41,.53,-s*.44);I.fill_line(c,C("693622"),.028)
        else:
            c.new_path();c.move_to(-1.04,.16)
            c.curve_to(-1.25,-1.24,.85,-1.42,1.04,-.13)
            c.curve_to(.78,-.54,.53,-.69,.35,-.82)
            c.curve_to(-.12,-.62,-.79,-.76,-1.04,.16)
            I.fill_line(c,C("85452d"),.03,C("49251d"))
            for s in (-1,1):
                if f*s<.56:
                    I.glossy_ball(c,s*.98+.13*f,.35,.089,GOLD)
                    I.glossy_ball(c,s*.98+.13*f,.487,.077,WHITE)
    if name=="KAP" and not behind:
        x=.34*f
        c.new_path();c.move_to(x-.38,-.81)
        c.curve_to(x-.44,-1.07,x-.27,-1.2,x-.18,-1.27)
        c.line_to(x-.12,-1.15);c.line_to(x+.04,-1.34);c.line_to(x+.09,-1.14)
        c.line_to(x+.28,-1.25);c.curve_to(x+.33,-1.1,x+.42,-.91,x+.36,-.84)
        c.close_path();I.fill_line(c,C("2b1919"),.024)
        _stroke(c,[(x-.19,-.94),(x-.14,-1.062)],C("5e3830"),.049)

def _quiff(c,f):
    c.save()
    if f<0: c.scale(-1,1)
    c.new_path();c.move_to(-.88,-.46)
    c.curve_to(-.64,-1.21,.31,-.96,.76,-1.34)
    c.curve_to(1.02,-1.03,.84,-.78,.58,-.66)
    c.curve_to(.13,-.72,-.36,-.73,-.88,-.46)
    I.fill_line(c,C("42291e"),.026,C("23191c"))
    _stroke(c,[(-.38,-.84),(.31,-.97),(.64,-1.11)],C("87604b"),.038)
    c.restore()


def _bolt(c,x,y,r):
    c.save();c.translate(x,y);c.scale(r,r)
    c.move_to(.45,-1)
    for q in [(-.61,.14),(-.05,.14),(-.39,1),(.65,-.19),(.09,-.19)]:
        c.line_to(*q)
    c.close_path();c.set_source_rgb(*WHITE);c.fill();c.restore()


def _band(c,f,kit):
    c.move_to(-.99,-.52)
    c.curve_to(-.37,-.65,.37,-.65,.99,-.52)
    c.line_to(.99,-.31)
    c.curve_to(.38,-.4,-.38,-.4,-.99,-.31)
    c.close_path();I.fill_line(c,kit,.028,INK)
    _stroke(c,[(-.88,-.49),(0,-.55),(.88,-.49)],I.mix(kit,WHITE,.36),.024)
    _bolt(c,.72*f,-.48,.11)


def _boot(c,shin,t,kit,trim):
    c.save();c.rotate(math.atan2(shin[0],-shin[1]))
    h=math.hypot(*shin)*.51
    I.rrect(c,-t*.56,-h,t*1.12,h+.004,.009)
    I.fill_line(c,I.dark(kit,.25),.003)
    _stroke(c,[(-t*.51,-h+.009),(t*.51,-h+.009)],trim,.009)
    for j in range(3):
        y=-h*(.25+.2*j)
        _stroke(c,[(-t*.23,y),(t*.23,y)],WHITE,.005)
    c.restore()


def _shorts(c,a,knee,t,side,co,kit,trim):
    c.save();c.translate(*a);c.rotate(math.atan2(a[0]-knee[0],knee[1]-a[1]))
    h=math.dist(a,knee)*.65
    w=t*.64+.013
    I.rrect(c,-w,-.014,2*w,h+.014,.013)
    I.fill_line(c,kit,.004,INK)
    x=side*co*w*.77
    _stroke(c,[(x,0),(x,h-.009)],trim,.008)
    _stroke(c,[(-w+.006,h-.01),(w-.006,h-.01)],trim,.006)
    c.restore()


def _glove_radius(arm,boxing):
    return (.052+.13*arm) if boxing else .023+.23*arm


def _fight_hand(c,el,wr,arm,kit,boxing,palm):
    c.save();c.translate(*wr);c.rotate(math.atan2(wr[1]-el[1],wr[0]-el[0]))
    r=_glove_radius(arm,boxing)
    c.scale(r,r)
    I.rrect(c,-1.66,-.64,1.44,1.28,.14)
    I.fill_line(c,WHITE,.065,INK)
    for x in (-1.44,-1.19,-.94):
        _stroke(c,[(x,-.56),(x+.17,.56)],C("b9cbe1"),.055)
    if palm and not boxing: c.scale(1.21,.5)
    I.glossy_ball(c,0,0,1,kit)
    if not boxing:
        for j in (-1,0,1):
            I.glossy_ball(c,.84-.1*abs(j),j*.42,.24,INK)
    I.glossy_ball(c,-.35,.65,.42,I.dark(kit,.25))
    _bolt(c,-.09,-.08,.44)
    c.restore()

def _open_fingers(c,wr,skin):
    """Palm up, thumb on the far side. The feather rests across the fingers."""
    c.save();c.translate(*wr);c.scale(.04,.04)
    rim=I.mix(skin,WHITE,.28)
    _stroke(c,[(-.63,-.05),(-.76,-.72),(-.51,-1.04)],skin,.44)
    _stroke(c,[(-.87,-.6),(-.85,-.79),(-.6,-1.09)],rim,.055)
    for j,(x,y) in enumerate([(1.86,-.8),(2.31,-.55),(2.18,-.19),(1.78,.19)]):
        path=[(.18,.015),(.99,-.32+.225*j),(x-.28,y+.12),(x,y)]
        _stroke(c,path,C("090812"),.39)
        _stroke(c,path,I.mix(skin,WHITE,.11-.027*j),.32)
        _stroke(c,[(x-.38,y+.047),(x-.06,y-.095)],rim,.046)
    c.move_to(-1,-.47);c.curve_to(-.44,-.68,.57,-.54,1,-.41)
    c.line_to(1,.51);c.curve_to(.25,.92,-.69,.76,-1,.41)
    c.close_path();c.set_source_rgb(*skin);c.fill()
    _stroke(c,[(-.56,-.43),(.15,-.39),(.74,-.33)],rim,.052)
    _stroke(c,[(-.28,.45),(.28,.48),(.79,.38)],I.mix(skin,WHITE,.12),.06)
    c.restore()
