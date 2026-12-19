"""Ben's hand-crafted body in 5 strength stages (ninjavalley, owner 2026-12-18).

    draw_ben(c, x, y_feet, Hs, pose=None, stage=1..5, outfit='hoodie'|'robe', t=0., view='front'|'back') -> rig

Same head on every stage (glossy black ball .30 H, white face from ifnlib._face, brown curly ring); the BODY changes:
 1 Day 0 skinny/slouched, loose hoodie | 2 Year 10 straighter | 3 Year 100 athletic, forearms show |
 4 Year 500 V-torso, tight on the shoulders | 5 Year 1000 broad heroic, gold sash (+ gold dragon on the robe back).
Pose keys (ifnlib-compatible): face, look, emo, mouth, blink, la/ra/ll/rl (FK angles, rad from straight down,
+ = screen right), lean, bob, and the acting-style IK keys motion_yaw (-> face = sin), reach {l/r: (x, y)} and
ankles {l/r: (x, y)} in Hs units from the floor point (y up negative), root_y (+ = hips lower), elbow {l/r: ±1}.
Extra keys: hands {l/r: 'fist'|'open'|'ball'}; slouch (override the stage slouch 0..1).
Rig dict = {head: (x, y, R), hands: {l, r}, collar, ankles} in world px, like ifnlib.draw_char.
Every shape is a smooth outline (Catmull-Rom/bezier) filled with a soft gradient (light from upper left), outlined
in a darker tone (~.0045 H). Limbs are tapered muscle profiles drawn outline-pass-then-fill-pass so joints merge.
"""
import math, os, sys
import cairo

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ifn"))
import ifnlib as I                                   # noqa: E402
from ifnlib import C, mix, dark, clamp               # noqa: E402
import motionqa as MQ                                # noqa: E402

LW = .0045
HEAD = C("1b1820"); SKIN = C("2a2532"); HAIR = C("583727")
BLUE = C("2879dc"); NAVY = C("2b2b41")
PINK = C("f6c6d6"); PINK_D = C("d98aa6"); PINK_M = mix(C("f6c6d6"), C("d98aa6"), .45)
GOLD = C("e9b949"); GOLD_D = C("a8771f"); GOLD_L = C("fbe29a")
PLUM = C("4b2840"); CREAM = C("fbf4ec"); ROSE = C("c4668c"); STRAW = C("d9b56c"); WRAP = C("f3efe9")
WHITE = (1, 1, 1)

# per-stage body numbers (unit = standing height). sh = shoulder half-width, shy = shoulder top y,
# chest/waist/hem = torso half-widths, arm/fore = upper-arm/forearm thickness, bic/fb = muscle bulge,
# traps = neck-to-shoulder slope, slouch 0..1, loose = fabric looseness, stance = default foot spread.
# Shoulder silhouette (2*(sh+.004)) = 1.0 / 1.25 / 1.5 / 1.8 / 2.1 x head width; tall = body height factor (the head
# keeps its absolute size: R = .15 / tall). Review 2026-12-18 round 2: stages must read at a 300 px thumbnail.
S = {
    1: dict(sh=.146, shy=-.636, nw=.040, chest=.100, waist=.098, hem=.106, arm=.038, fore=.034, bic=.00, fb=.00,
            hip=.047, leg=.046, hand=.030, traps=0., slouch=1., loose=1.34, stance=.02, tall=1.0),
    2: dict(sh=.181, shy=-.655, nw=.047, chest=.140, waist=.116, hem=.124, arm=.052, fore=.046, bic=.07, fb=.06,
            hip=.053, leg=.056, hand=.034, traps=.3, slouch=.35, loose=1.14, stance=.045, tall=1.015),
    3: dict(sh=.214, shy=-.666, nw=.054, chest=.172, waist=.119, hem=.127, arm=.066, fore=.056, bic=.13, fb=.10,
            hip=.058, leg=.064, hand=.038, traps=.55, slouch=0., loose=1.06, stance=.07, tall=1.03),
    4: dict(sh=.254, shy=-.676, nw=.063, chest=.207, waist=.122, hem=.130, arm=.082, fore=.069, bic=.19, fb=.14,
            hip=.064, leg=.074, hand=.043, traps=.8, slouch=0., loose=1.03, stance=.10, tall=1.048),
    5: dict(sh=.292, shy=-.684, nw=.072, chest=.242, waist=.126, hem=.134, arm=.098, fore=.081, bic=.30, fb=.18,
            hip=.070, leg=.084, hand=.048, traps=1., slouch=0., loose=1.02, stance=.13, tall=1.065),
}


def _sleeve_k(stage, outfit):
    """sleeve width = arm * k + add (robe sleeves hug the biceps from stage 4)"""
    if outfit == "hoodie": return S[stage]["loose"], .008
    return (1.03, .006) if stage >= 4 else (1.08, .014)
L1, L2 = .16, .15            # upper arm / forearm
LL = .162                    # thigh = shin
HIP_Y = -.36


# ------------------------------------------------------------------ geometry helpers
def _catmull(c, pts):
    """curve_to through pts (current point must be pts[0])"""
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < n else pts[i + 1]
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                   p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])


def _closed(c, pts):
    """smooth closed Catmull-Rom path"""
    n = len(pts); c.new_path(); c.move_to(*pts[0])
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                   p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])
    c.close_path()


def _seg(c, a, b, wfun, sag=0., n=9):
    """tapered limb segment a->b; wfun(s) = full width at s; sag pushes the down-facing edge lower (cloth)"""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
    if L < 1e-6:
        c.new_sub_path(); c.arc(a[0], a[1], wfun(0) / 2, 0, math.tau); return
    ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    left, right = [], []
    for i in range(n):
        s = i / (n - 1); w = wfun(s) / 2; px, py = a[0] + dx * s, a[1] + dy * s
        el = w + (sag * s * max(0., ny) * (1 - abs(ny) * .3))
        er = w + (sag * s * max(0., -ny) * (1 - abs(ny) * .3))
        left.append((px + nx * el, py + ny * el)); right.append((px - nx * er, py - ny * er))
    th = math.atan2(ny, nx)
    c.new_sub_path(); c.move_to(*left[0]); _catmull(c, left)
    rb = math.hypot(left[-1][0] - right[-1][0], left[-1][1] - right[-1][1]) / 2
    mb = ((left[-1][0] + right[-1][0]) / 2, (left[-1][1] + right[-1][1]) / 2)
    c.arc_negative(mb[0], mb[1], rb, th, th - math.pi)
    _catmull(c, right[::-1])
    ra = wfun(0) / 2
    c.arc_negative(a[0], a[1], ra, th + math.pi, th); c.close_path()


def _shade(a, b, w, col, light=.16, dk=.26):
    """gradient across a segment: lit edge toward the upper-left light"""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    if nx * -.6 + ny * -.8 < 0: nx, ny = -nx, -ny          # n points toward the light
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    g = cairo.LinearGradient(mx + nx * w / 2, my + ny * w / 2, mx - nx * w / 2, my - ny * w / 2)
    g.add_color_stop_rgb(0, *mix(col, WHITE, light)); g.add_color_stop_rgb(.45, *col)
    g.add_color_stop_rgb(1, *dark(col, dk))
    return g


def _union(c, shapes, line_col, lw=LW):
    """shapes = [(build_fn, source)] -> outline pass under one fill pass (joints merge, outline stays outside)"""
    for build, _ in shapes:
        build(); c.set_source_rgb(*line_col); c.set_line_width(2 * lw)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.fill()
    for build, src in shapes:
        build()
        if isinstance(src, tuple): c.set_source_rgb(*src)
        else: c.set_source(src)
        c.fill()


def _stroke(c, pts, col, w, a=1.):
    c.new_path(); c.move_to(*pts[0]); _catmull(c, pts)
    c.set_source_rgba(*col[:3], a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def _joint(a, b, L, bend):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy)
    if d >= 2 * L * .999:
        return (a[0] + dx / 2, a[1] + dy / 2)
    depth = math.sqrt(max(0., L * L - (d / 2) ** 2)); k = bend * depth / max(d, 1e-9)
    return (a[0] + dx / 2 + dy * k, a[1] + dy / 2 - dx * k)


def _natural_elbow(sh, hand, f, sd, fallback):
    """ifnlib._natural_elbow for Ben's arm lengths: the LOWEST elbow whose forearm fits (foreshortened toward the
    camera is fine, .45..1.0 of its length), preferring behind the body in turned views and outward in front views.
    Continuous in the hand position (no elbow popping); a hand close to/behind the shoulder no longer flips the
    elbow forward toward the face side (motionqa ELBOW)."""
    best, best_s = None, -1e18
    for i in range(144):
        a = math.tau * i / 144
        e = (sh[0] + L1 * math.sin(a), sh[1] + L1 * math.cos(a))
        dd = math.hypot(hand[0] - e[0], hand[1] - e[1])
        if not (.45 * L2 <= dd <= L2 * 1.02):
            continue
        fl = _flex(sh, e, hand, f)                            # v2: only natural, <=150° screen bends
        if (abs(f) > .2 and not (-.03 <= fl <= FLEX_MAX)) or abs(fl) > FLEX_MAX:
            continue
        if abs(f) > .2 and e[1] < sh[1]:                      # v2: upper arm never thrown back above the shoulder
            th = math.atan2((e[0] - sh[0]) * (1 if f >= 0 else -1), e[1] - sh[1])
            if -SH_FLEX < th < -SH_EXT:
                continue
        sc = (e[1] - sh[1]) - .35 * f * (e[0] - sh[0]) + .2 * (1 - abs(f)) * sd * (e[0] - sh[0])
        if sc > best_s:
            best, best_s = e, sc
    return best if best is not None else fallback


FLEX_MAX = math.radians(150)          # elbow flexion limit (v2 2026-12-18)
SH_EXT = math.radians(70)             # shoulder extension limit in turned views (upper arm behind the body)
SH_FLEX = math.radians(165)           # overhead: at most 15° past vertical (arms up, a little back)


def _flex(sh, el, wr, f):
    """signed elbow flexion (rad) for screen facing f: + = natural bend, - = hyperextension (arm folds backward).
    Facing right the forearm turns screen-counter-clockwise (y down) from the upper arm when the elbow flexes."""
    ux, uy = el[0] - sh[0], el[1] - sh[1]; vx, vy = wr[0] - el[0], wr[1] - el[1]
    return -(1 if f >= 0 else -1) * math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)


def _ik_ok(sh, el, wr, f):
    """turned view: shoulder outside the extension band and elbow flexion 0..150° for the facing"""
    sg = 1 if f >= 0 else -1
    th = math.atan2((el[0] - sh[0]) * sg, el[1] - sh[1])
    fl = _flex(sh, el, wr, f)
    return not (-SH_FLEX < th < -SH_EXT) and -.03 <= fl <= FLEX_MAX + .01


def _constrained_ik(sh, target, L1, L2, f):
    """nearest reachable hand to `target` with the shoulder (th outside -165..-70°) and elbow (0..150° natural
    flexion for facing f) limits; ties → the lower elbow. Coarse grid then a fine pass."""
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
                a = th + fl                                    # forearm turns forward (flexion) for the facing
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
    """v2 rig rule (owner 2026-12-18 "arms fold backward"). Turned view (|f| > .2): the elbow bends ONE way only —
    natural flexion for the facing, 0..150°, and the upper arm never points back/up-back (shoulder band
    -165..-70° from 'down', + = forward). A backward bend is first mirrored across the shoulder→wrist line (the hand
    stays put); if that still breaks a limit, the arm takes the nearest reachable pose (_constrained_ik, the hand
    moves as little as possible). Front view (|f| <= .2): 150° limit + elbows never poke inward."""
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
    ang = math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)          # screen turn upper → fore
    if sd and wr[1] > sh[1] and (el[0] - sh[0]) * sd < -.03 and (el[0] - wr[0]) * sd < -.03:
        dx, dy = wr[0] - sh[0], wr[1] - sh[1]; dd = dx * dx + dy * dy   # front view: elbow poking inward → outward
        k = (ux * dx + uy * dy) / dd
        return (2 * (sh[0] + dx * k) - el[0], 2 * (sh[1] + dy * k) - el[1]), wr
    if abs(ang) > FLEX_MAX:
        ang = math.copysign(FLEX_MAX, ang)
        a0 = math.atan2(uy, ux) + ang
        return el, (el[0] + math.cos(a0) * L2, el[1] + math.sin(a0) * L2)
    return el, wr


def _rot(pt, piv, ang):
    dx, dy = pt[0] - piv[0], pt[1] - piv[1]; co, si = math.cos(ang), math.sin(ang)
    return (piv[0] + dx * co - dy * si, piv[1] + dx * si + dy * co)


def _lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def _bump(s, a=.08, b=.85):
    s = clamp((s - a) / (b - a)); return math.sin(math.pi * s) ** 1.3


# ------------------------------------------------------------------ hands & feet
def _hand(c, pos, ang, r, kind="ball", far=False, flip=False):
    base = HEAD if not far else mix(HEAD, (0, 0, 0), .2)
    c.save(); c.translate(*pos); c.rotate(ang)
    if flip: c.scale(1, -1)
    if kind == "palm":
        # palm strike: flat hand standing up (ang = -pi/2), heel at the wrist, thumb lobe toward the body
        c.save(); c.translate(-r * .15, r * .78); c.scale(.46, .46)
        I.glossy_ball(c, 0, 0, r, base, rim=False); c.restore()
        c.save(); c.scale(1.45, .86); I.glossy_ball(c, 0, 0, r, base, rim=False); c.restore()
        for k in (-.3, .15):
            _stroke(c, [(r * .2, r * k), (r * 1.2, r * k * .8)], (.32, .30, .36), r * .07, .55)
    elif kind == "open":
        # flat palm: long axis along the forearm, thumb lobe on the upper side
        c.save(); c.translate(r * .5, -r * .62); c.scale(.42, .42)
        I.glossy_ball(c, 0, 0, r, base, rim=False); c.restore()
        c.save(); c.scale(1.32, .84); I.glossy_ball(c, 0, 0, r, base, rim=False); c.restore()
    elif kind == "pinch":
        # two fingers straight out along the forearm (petal catch), thumb tucked: fist + two finger capsules
        c.save(); c.scale(1.0, .92); I.glossy_ball(c, 0, 0, r * .98, base, rim=False); c.restore()
        for k, ln in ((-.30, 1.05), (.12, 1.15)):
            c.new_path(); c.move_to(r * .35, r * k); c.line_to(r * (.35 + ln), r * k * .6)
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(r * .44)
            c.set_source_rgb(*dark(base, .35)); c.stroke_preserve()
            c.set_line_width(r * .34); c.set_source_rgb(*mix(base, WHITE, .06)); c.stroke()
    elif kind == "fist":
        c.save(); c.scale(1.08, .96); I.glossy_ball(c, 0, 0, r * 1.04, base, rim=False); c.restore()
        _stroke(c, [(r * .55, -r * .45), (r * .72, 0), (r * .55, r * .45)], (.32, .30, .36), r * .07, .7)
    else:
        c.save(); c.scale(1, .94); I.glossy_ball(c, 0, 0, r, base, rim=False); c.restore()
    c.restore()


def _foot(c, an, toe, outfit, stage, far):
    """chunky white sneaker (hoodie) / white cloth wraps on a straw sole (robe); toe = -1..1 screen direction"""
    k = 1 + .025 * (stage - 1)
    sgn = 1 if toe >= 0 else -1; reach = .040 + .040 * abs(toe)
    c.save(); c.translate(an[0], an[1] + .037); c.scale(sgn * k, 1)   # sole follows the ankle (jumps, steps)
    shade = .14 if far else 0.
    sole_h = .017 if outfit == "hoodie" else .011
    back, front = -.046, reach + .012
    top = -.037 - .016
    # upper
    c.new_path(); c.move_to(back + .003, -sole_h)
    c.curve_to(back - .004, -sole_h - .016, back + .002, top + .006, back + .016, top)
    c.curve_to(.004, top - .007, .014, top - .004, .022, top + .006)
    c.curve_to(front - .012, -sole_h - .030, front + .006, -sole_h - .022, front, -sole_h)
    c.close_path()
    col = dark(WRAP if outfit == "robe" else C("f1eef2"), shade)
    g = cairo.LinearGradient(0, top, 0, -sole_h); g.add_color_stop_rgb(0, *mix(col, WHITE, .5))
    g.add_color_stop_rgb(1, *dark(col, .12))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*C("4b4652")); c.set_line_width(LW); c.stroke()
    if outfit == "robe":
        for j in range(3):                                    # cloth wrap bands
            xx = -.03 + j * .022
            _stroke(c, [(xx, top + .004 + j * .002), (xx + .014, -sole_h - .004)], C("c9c2c6"), LW * .8, .9)
    else:
        _stroke(c, [(front - .026, -sole_h - .022), (front - .004, -sole_h - .008)], C("b9b5bf"), LW * .9)
        for j in range(2):
            _stroke(c, [(.004 + j * .010, top + .012 + j * .006), (.016 + j * .010, top + .010 + j * .006)],
                    C("a9a6b0"), LW * .9)
    # sole
    I.rrect(c, back - .004, -sole_h, front - back + .010, sole_h, sole_h * .45)
    sc = dark(STRAW if outfit == "robe" else C("dcd9df"), shade)
    c.set_source_rgb(*sc); c.fill_preserve(); c.set_source_rgb(*C("4b4652")); c.set_line_width(LW); c.stroke()
    c.restore()


# ------------------------------------------------------------------ hair
_CURLS_BACK = [(i / 12, .96 + .03 * (i % 2), .17 + .025 * ((i * 7) % 3) / 2) for i in range(13)]
_CURLS_FRONT = ([(i / 11, .92 - .03 * (i % 2), .16 + .02 * ((i * 5) % 3) / 2) for i in range(12)]
                + [(.1 + i / 8 * .8, .80, .13 + .015 * (i % 2)) for i in range(9)])
_CURLS_CAP = [(.1 + i / 7 * .8, .60, .17) for i in range(8)]


def _hair(c, hx, hy, R, front, back_view=False):
    """brown curly ring: one fluffy silhouette (circles merged, one outer outline) + curl strokes inside"""
    lw = LW * .85
    if not front:
        lst, a0, a1, col = _CURLS_BACK, 1.10, 1.90, dark(HAIR, .25)
    else:
        lst, a0, a1, col = _CURLS_FRONT + (_CURLS_CAP if back_view else []), 1.13, 1.87, HAIR
    circ = []
    for k, rad, sz in lst:
        a = math.pi * (a0 + (a1 - a0) * k)
        circ.append((hx + math.cos(a) * R * rad, hy + math.sin(a) * R * rad, R * sz))
    g = cairo.LinearGradient(hx - R, hy - R * 1.1, hx + R, hy)
    g.add_color_stop_rgb(0, *mix(col, WHITE, .14)); g.add_color_stop_rgb(1, *dark(col, .18))

    def build():
        c.new_path()
        for x0, y0, r0 in circ:
            c.new_sub_path(); c.arc(x0, y0, r0, 0, math.tau)
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    _union(c, [(build, g)], dark(HAIR, .55), lw)
    if not front: return
    for i, (x0, y0, r0) in enumerate(circ):                  # little curl strokes (texture), no bead outlines
        a = 2.2 + (i * 1.7) % 1.6
        c.new_path(); c.arc(x0 + r0 * .05, y0 + r0 * .1, r0 * .55, a, a + 2.6)
        c.set_source_rgba(*dark(HAIR, .45), .75); c.set_line_width(lw * .9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if y0 < hy - R * .5:
            c.new_path(); c.arc(x0, y0, r0 * .62, math.pi * 1.15, math.pi * 1.55)
            c.set_source_rgba(1, .88, .76, .38); c.set_line_width(lw * .9); c.stroke()


# ------------------------------------------------------------------ limbs
def _arm(c, st, stage, outfit, sh, el, wr, hand_kind, far, back=False):
    a, fo = st["arm"], st["fore"]
    delt = st["bic"] * .55                                    # rounded deltoid cap at the top of the upper arm
    up_w = lambda s: a * (1. - .14 * s) * (1 + st["bic"] * _bump(s, .05, .9) + delt * max(0., 1 - s / .3) ** 2)
    fo_w = lambda s: (a * .90 + (fo * .78 - a * .90) * s) * (1 + st["fb"] * _bump(s, -.15, .75))
    dk = .13 if far else 0.
    u = (wr[0] - el[0], wr[1] - el[1]); ul = math.hypot(*u) or 1; u = (u[0] / ul, u[1] / ul)
    hand_pos = (wr[0] + u[0] * st["hand"] * .62, wr[1] + u[1] * st["hand"] * .62)
    hang = math.atan2(u[1], u[0])
    palm_flip = False; hand_ang = hang
    if hand_kind == "palm":                                   # fingers up, heel on the wrist
        hand_pos = (wr[0] + u[0] * st["hand"] * .25, wr[1] - st["hand"] * .95)
        hand_ang = -math.pi / 2; palm_flip = u[0] > 0
    skin = dark(SKIN, dk)

    def bare(t0=0.):
        """black glossy forearm from t0 (0..1 along forearm) to the wrist"""
        p0 = _lerp(el, wr, t0)
        fw = lambda s: fo_w(t0 + (1 - t0) * s)
        _union(c, [(lambda: _seg(c, p0, wr, fw), _shade(p0, wr, fo_w(.3), skin, .22, .35))], dark(skin, .6))
        # muscle highlight along the lit edge
        dx, dy = wr[0] - p0[0], wr[1] - p0[1]; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        if nx * -.6 + ny * -.8 < 0: nx, ny = -nx, -ny
        w0 = fo_w(t0 + .15) * .28
        _stroke(c, [(p0[0] + dx * .12 + nx * w0, p0[1] + dy * .12 + ny * w0),
                    (p0[0] + dx * .5 + nx * w0 * 1.1, p0[1] + dy * .5 + ny * w0 * 1.1),
                    (p0[0] + dx * .8 + nx * w0 * .7, p0[1] + dy * .8 + ny * w0 * .7)], WHITE, LW * 1.1, .16)

    if outfit == "hoodie":
        col = dark(BLUE, dk); lo = st["loose"]
        pushed = stage == 3
        if pushed: bare(.25)
        end = _lerp(el, wr, .42) if pushed else wr
        upw = lambda s: up_w(s) * lo + .008
        few = (lambda s: fo_w(s * .42) * lo * 1.08 + .010) if pushed else (lambda s: fo_w(s) * lo + .008)
        _union(c, [(lambda: _seg(c, sh, el, upw), _shade(sh, el, upw(.5), col)),
                   (lambda: _seg(c, el, end, few), _shade(el, end, few(.3), col))], dark(col, .5))
        # elbow crease + cuff
        if not back:
            mid = el; d1 = (el[0] - sh[0], el[1] - sh[1]); d2 = (end[0] - el[0], end[1] - el[1])
            inner = (d2[0] - d1[0], d2[1] - d1[1]); il = math.hypot(*inner)
            if il > .02:
                ix, iy = inner[0] / il * upw(1) * .3, inner[1] / il * upw(1) * .3
                _stroke(c, [(mid[0] + ix - iy * .6, mid[1] + iy + ix * .6), (mid[0] + ix * 1.3, mid[1] + iy * 1.3),
                            (mid[0] + ix + iy * .6, mid[1] + iy - ix * .6)], dark(col, .35), LW * .9, .7)
        cw = few(1) * (1.02 if pushed else .98)
        I.ell(c, *_lerp(el, end, .97 if pushed else .93), cw / 2, cw * (.30 if pushed else .26), hang + math.pi / 2)
        I.fill_line(c, dark(col, .2), LW * .8, dark(col, .55))
        if pushed:                                            # bunched rings
            for k in (.55, .75):
                pc = _lerp(el, end, k)
                I.ell(c, *pc, few(k) / 2 * 1.02, few(k) * .16, hang + math.pi / 2)
                c.set_source_rgba(*dark(col, .35), .6); c.set_line_width(LW * .8); c.stroke()
    else:
        col = dark(PINK, dk)
        # bare arm under the sleeve
        bare(0.)
        open_t = .50                                         # sleeve ends mid-forearm
        op = _lerp(el, wr, open_t)
        km, ka = _sleeve_k(stage, outfit)
        upw = lambda s: up_w(s) * km + ka
        ow = fo_w(open_t) * 1.08 + .016 if stage >= 4 else fo_w(open_t) + .036 + .004 * stage
        few = lambda s: upw(1) + (ow - upw(1)) * s ** 1.5
        sag = .004 if stage >= 4 else .010 + .002 * stage
        _union(c, [(lambda: _seg(c, sh, el, upw), _shade(sh, el, upw(.5), col, .2, .18)),
                   (lambda: _seg(c, el, op, few, sag=sag), _shade(el, op, ow, col, .2, .18))], dark(PINK_D, .1 + dk))
        # sleeve opening: dark inside, forearm comes out of it, gold trim on the lip
        I.ell(c, *op, ow / 2 * .9, ow * .13, hang + math.pi / 2)
        c.set_source_rgb(*dark(PINK_D, .3 + dk)); c.fill()
        fw = lambda s: fo_w(open_t + (1 - open_t) * s)
        _union(c, [(lambda: _seg(c, op, wr, fw), _shade(op, wr, fw(.2), skin, .22, .35))], dark(skin, .6))
        c.save(); c.translate(*op); c.rotate(hang + math.pi / 2); c.scale(ow / 2 * .97, ow * .15)
        c.new_path(); c.arc(0, 0, 1, -.15, math.pi + .15); c.restore()
        c.set_source_rgb(*mix(col, WHITE, .1)); c.set_line_width(LW * 2.6); c.stroke()
        c.save(); c.translate(*op); c.rotate(hang + math.pi / 2); c.scale(ow / 2 * .97, ow * .15)
        c.new_path(); c.arc(0, 0, 1, -.15, math.pi + .15); c.restore()
        c.set_source_rgb(*GOLD); c.set_line_width(LW * .9); c.stroke()
        if stage == 5:                                       # thin pink cloth wraps around the thick black forearm
            dx, dy = wr[0] - el[0], wr[1] - el[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
            for k in (.80, .87, .94):
                pc = _lerp(el, wr, k); wv = fo_w(k) / 2 * .98
                _stroke(c, [(pc[0] + nx * wv, pc[1] + ny * wv - .005), (pc[0] - nx * wv, pc[1] - ny * wv + .007)],
                        dark(PINK_D, dk), LW * 2.0)
        # fold lines on the sleeve
        for k, off in ((.35, .25), (.7, -.2)):
            p1 = _lerp(el, op, k)
            dx, dy = op[0] - el[0], op[1] - el[1]; L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L
            w = few(k) / 2
            _stroke(c, [(p1[0] + nx * w * .8, p1[1] + ny * w * .8), (p1[0] + nx * w * off + dx * .12, p1[1] + ny * w * off + dy * .12)],
                    PINK_D, LW * .9, .55)
    if stage >= 4:
        _tension(c, sh, el, upw, dark(BLUE, dk) if outfit == "hoodie" else dark(PINK, dk), stage)
    _hand(c, hand_pos, hand_ang, st["hand"], hand_kind, far, palm_flip)
    return hand_pos


def _tension(c, sh, el, upw, col, stage):
    """fabric stretched over the shoulder cap and biceps: short tension folds + a lit ridge on the muscle"""
    dx, dy = el[0] - sh[0], el[1] - sh[1]; L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    if nx * -.6 + ny * -.8 < 0: nx, ny = -nx, -ny             # n = lit side
    fold = dark(col, .32)
    for k, a in ((.36, .7), (.66, .6)):                          # curved pull lines from the shadow side
        p = _lerp(sh, el, k); w = upw(k) / 2
        _stroke(c, [(p[0] - nx * w * .95, p[1] - ny * w * .95), (p[0] - nx * w * .45 - ux * .012, p[1] - ny * w * .45 - uy * .012),
                    (p[0] - nx * w * .02 - ux * .040, p[1] - ny * w * .02 - uy * .040)], fold, LW * 1.0, a)
    p0 = _lerp(sh, el, .30); p1 = _lerp(sh, el, .58); w = upw(.45) / 2
    _stroke(c, [(p0[0] + nx * w * .55, p0[1] + ny * w * .55), (p1[0] + nx * w * .62, p1[1] + ny * w * .62)],
            WHITE, LW * (2.0 if stage == 5 else 1.5), .22)


def _leg(c, st, stage, outfit, hip, kn, an, far):
    dk = .16 if far else 0.
    g = st["leg"]
    if outfit == "hoodie":
        col = dark(NAVY, dk)
        th = lambda s: g * (1.18 - .25 * s) * (1 + .06 * (stage - 1) / 4 * _bump(s))
        sn = lambda s: g * (.93 - .12 * s) * (1 + .05 * _bump(s, 0, .6))
        line = dark(col, .5)
    else:
        col = dark(PLUM, dk)
        th = lambda s: g * (1.55 + .05 * s)
        sn = lambda s: g * (1.6 + .25 * math.sin(math.pi * min(s / .86, 1)) ) if s < .86 else g * (1.6 - (s - .86) / .14 * .85)
        line = dark(col, .55)
    _union(c, [(lambda: _seg(c, hip, kn, th), _shade(hip, kn, th(.5), col, .14, .3)),
               (lambda: _seg(c, kn, an, sn), _shade(kn, an, sn(.5), col, .14, .3))], line)
    if outfit == "robe":                                       # ankle tie + folds
        tp = _lerp(kn, an, .87); ang = math.atan2(an[1] - kn[1], an[0] - kn[0])
        I.ell(c, *tp, g * .55, g * .17, ang + math.pi / 2); I.fill_line(c, dark(PLUM, .35 + dk), LW * .7, dark(PLUM, .7))
        for k in (.35, .62):
            p1 = _lerp(kn, an, k); w = sn(k) * .3
            _stroke(c, [(p1[0] - w, p1[1] - .01), (p1[0], p1[1] + .006), (p1[0] + w * .6, p1[1] + .002)],
                    mix(col, WHITE, .15), LW * .9, .5)


# ------------------------------------------------------------------ torso
def _torso_pts(st, cx, kL, kR, bottom, waist_y):
    """closed outline points (clockwise from the neck, left half then right half)"""
    nw, sh, shy, ch, wa, hm, tr = st["nw"], st["sh"], st["shy"], st["chest"], st["waist"], st["hem"], st["traps"]
    neck_y = -.708
    half = [(nw, neck_y), (nw + (sh * .55 - nw) * .55, neck_y + .012 - tr * .004),
            (sh * .72, shy - .002 + .004 * (1 - tr)), (sh * .94, shy + .010), (sh + .004, shy + .034),
            (sh - .002, shy + .062), (ch + .004, -.585), (wa + (ch - wa) * (.95 - .23 * tr), -.52), (wa + .004, waist_y),
            (hm, bottom - .012), (hm - .012, bottom)]
    left = [(cx - x * kL, y) for x, y in half]
    right = [(cx + x * kR, y) for x, y in reversed(half)]
    return left + [(cx, bottom + .004)] + right


def _torso_fill(c, col, cx, top, bottom, w):
    g = cairo.LinearGradient(cx - w, 0, cx + w, 0)
    g.add_color_stop_rgb(0, *mix(col, WHITE, .10)); g.add_color_stop_rgb(.38, *mix(col, WHITE, .06))
    g.add_color_stop_rgb(.7, *col); g.add_color_stop_rgb(1, *dark(col, .2))
    c.set_source(g); c.fill_preserve()
    hl = cairo.RadialGradient(cx - w * .45, top + .05, 0, cx - w * .45, top + .05, w * .9)
    hl.add_color_stop_rgba(0, 1, 1, 1, .26); hl.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(hl); c.fill_preserve()
    sh = cairo.LinearGradient(0, bottom - .12, 0, bottom)
    sh.add_color_stop_rgba(0, 0, 0, 0, 0); sh.add_color_stop_rgba(1, 0, 0, 0, .10)
    c.set_source(sh); c.fill_preserve()


def _dragon(c, x, y, r):
    """small embroidered gold dragon coiled in a circle (back of the stage-5 robe) — original design"""
    pts = [(.55, -.62), (.85, -.15), (.70, .42), (.20, .78), (-.38, .70), (-.80, .25), (-.78, -.30),
           (-.38, -.66), (.02, -.55), (.08, -.15), (-.18, .12)]
    P = [(x + px * r, y + py * r) for px, py in pts]
    for w, col in ((.30, GOLD_D), (.20, GOLD)):
        c.new_path(); c.move_to(*P[0]); _catmull(c, P)
        c.set_source_rgb(*col); c.set_line_width(w * r); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.move_to(*P[0]); _catmull(c, P); c.set_dash([.05 * r, .06 * r])
    c.set_source_rgb(*GOLD_L); c.set_line_width(.06 * r); c.stroke(); c.set_dash([])
    for i in range(1, 8):                                    # back spikes
        a, b = P[i], P[i + 1]
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
        nx, ny = dy / L, -dx / L
        m = _lerp(a, b, .5)
        c.new_path(); c.move_to(m[0] - dx * .15, m[1] - dy * .15); c.line_to(m[0] + nx * .2 * r, m[1] + ny * .2 * r)
        c.line_to(m[0] + dx * .15, m[1] + dy * .15); c.close_path(); I.fill_line(c, GOLD, .015 * r, GOLD_D)
    hx, hy = P[0]
    c.new_path(); c.move_to(hx - .18 * r, hy + .12 * r); c.curve_to(hx - .1 * r, hy - .28 * r, hx + .3 * r, hy - .3 * r, hx + .42 * r, hy - .08 * r)
    c.curve_to(hx + .3 * r, hy + .02 * r, hx + .2 * r, hy + .16 * r, hx - .18 * r, hy + .12 * r); c.close_path()
    I.fill_line(c, GOLD, .025 * r, GOLD_D)
    _stroke(c, [(hx - .05 * r, hy - .14 * r), (hx - .2 * r, hy - .42 * r), (hx - .32 * r, hy - .48 * r)], GOLD_D, .05 * r)
    _stroke(c, [(hx + .38 * r, hy - .02 * r), (hx + .55 * r, hy + .15 * r), (hx + .5 * r, hy + .35 * r)], GOLD, .03 * r)
    c.new_path(); c.arc(hx + .14 * r, hy - .12 * r, .045 * r, 0, math.tau); c.set_source_rgb(*GOLD_D); c.fill()
    c.new_path(); c.arc(x + .12 * r, y + .02 * r, .13 * r, 0, math.tau); I.fill_line(c, GOLD_L, .02 * r, GOLD_D)


def _hoodie_torso(c, st, stage, cx, kL, kR, f, far_col, back):
    bottom = -.338; col = BLUE
    pts = _torso_pts(st, cx, kL, kR, bottom, -.43)
    _closed(c, pts); _torso_fill(c, col, cx, st["shy"], bottom, st["sh"]); c.set_source_rgb(*dark(col, .45))
    c.set_line_width(LW); c.stroke()
    c.save(); _closed(c, pts); c.clip()
    fold = dark(col, .28)
    if stage <= 2:                                            # loose fabric hangs: long drape folds
        for sx, k in ((-.6, 1), (-.15, .7), (.4, .9)):
            x0 = cx + sx * st["chest"]
            _stroke(c, [(x0 + .01, -.60), (x0 - .004, -.50), (x0 + .006, -.40), (x0, -.35)], fold, LW * .9, .45 * k)
        for sgn, k in ((-1, kL), (1, kR)):                     # droop under the armpit
            ax = cx + sgn * st["chest"] * k
            _stroke(c, [(ax - sgn * .004, -.585), (ax - sgn * .03, -.555), (ax - sgn * .05, -.548)], fold, LW, .6)
    else:                                                     # stretched over the chest/shoulders
        n = 1 if stage == 3 else 2
        for sgn, k in ((-1, kL), (1, kR)):
            for j in range(n):
                ax = cx + sgn * (st["chest"] - .004) * k; o = j * .022
                _stroke(c, [(ax, -.592 + o), (ax - sgn * (.035 + o) * k, -.605 + o * .5),
                            (ax - sgn * (.07 + o) * k, -.635 + o * .3)], fold, LW * .9, .55)
        if not back:                                          # pec line
            for sgn, k in ((-1, kL), (1, kR)):
                _stroke(c, [(cx + sgn * .008, -.56), (cx + sgn * .05 * k, -.548), (cx + sgn * .095 * k, -.565)],
                        fold, LW, .35 + .08 * (stage - 3))
    # hem band
    hm = st["hem"]
    c.new_path(); c.move_to(cx - hm * kL - .01, bottom - .026); c.curve_to(cx - .03, bottom - .022, cx + .03, bottom - .022, cx + hm * kR + .01, bottom - .026)
    c.line_to(cx + hm * kR + .01, bottom + .01); c.line_to(cx - hm * kL - .01, bottom + .01); c.close_path()
    c.set_source_rgba(*dark(col, .14), 1); c.fill_preserve(); c.restore()
    c.new_path(); c.move_to(cx - hm * kL + .006, bottom - .026); c.curve_to(cx - .03, bottom - .022, cx + .03, bottom - .022, cx + hm * kR - .006, bottom - .026)
    c.set_source_rgb(*dark(col, .4)); c.set_line_width(LW * .8); c.stroke()
    if back:
        # hood lying on the back
        c.new_path(); c.move_to(cx - .085, -.71); c.curve_to(cx - .10, -.62, cx - .06, -.575, cx, -.57)
        c.curve_to(cx + .06, -.575, cx + .10, -.62, cx + .085, -.71); c.close_path()
        I.fill_line(c, dark(col, .08), LW, dark(col, .45))
        _stroke(c, [(cx - .05, -.69), (cx, -.6), (cx + .05, -.69)], dark(col, .3), LW, .6)
        return
    # kangaroo pocket
    pw = min(st["hem"], st["waist"]) * .62
    pt, pb = bottom - .125, bottom - .045
    c.new_path(); c.move_to(cx - pw * kL - .012, pb); c.line_to(cx - pw * kL, pt + .012)
    c.curve_to(cx - pw * .5, pt - .004, cx + pw * .5, pt - .004, cx + pw * kR, pt + .012)
    c.line_to(cx + pw * kR + .012, pb); c.close_path()
    c.set_source_rgba(*dark(col, .09), 1); c.fill_preserve(); c.set_source_rgb(*dark(col, .38)); c.set_line_width(LW * .85); c.stroke()
    for sgn, k in ((-1, kL), (1, kR)):
        _stroke(c, [(cx + sgn * pw * k, pt + .016), (cx + sgn * (pw * k + .010), pb - .006)], mix(col, WHITE, .18), LW, .5)


def _robe_torso(c, st, stage, cx, kL, kR, f, back, legs_span):
    """training gi top: jacket length (hem just below the hip), belt at the waist, wrap collar left over right"""
    belt_t, belt_b = (-.458, -.404) if stage == 5 else (-.450, -.408)
    pts = _torso_pts(st, cx, kL, kR, belt_b + .004, -.43)
    col = PINK
    # short jacket skirt below the belt: hugs the hips, ends at hip level so the trousers read clearly
    hem_y = -.328
    wide = max(st["waist"] + .016, st["hip"] + st["leg"] * .78 + .012)
    xl = cx - wide * kL - max(0, cx - legs_span[0] - .16) * .12
    xr = cx + wide * kR + max(0, legs_span[1] - cx - .16) * .12
    c.new_path(); c.move_to(cx - st["waist"] * kL - .004, belt_b - .01)
    c.curve_to(xl + .004, -.39, xl, -.35, xl - .002, hem_y)
    c.curve_to((xl + cx) / 2, hem_y + .008, (xr + cx) / 2, hem_y + .008, xr + .002, hem_y)
    c.curve_to(xr, -.35, xr - .004, -.39, cx + st["waist"] * kR + .004, belt_b - .01); c.close_path()
    g = cairo.LinearGradient(xl, 0, xr, 0); g.add_color_stop_rgb(0, *mix(col, WHITE, .08)); g.add_color_stop_rgb(.6, *col)
    g.add_color_stop_rgb(1, *dark(col, .14))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*PINK_D); c.set_line_width(LW); c.stroke()
    for k in (.25, .75):                                       # a couple of short folds
        xx = xl + (xr - xl) * k
        _stroke(c, [(xx + .003, belt_b + .012), (xx - .002, hem_y + .006)], PINK_D, LW * .85, .45)
    # upper torso
    _closed(c, pts); _torso_fill(c, col, cx, st["shy"], belt_b, st["sh"])
    c.set_source_rgb(*PINK_D); c.set_line_width(LW); c.stroke()
    c.save(); _closed(c, pts); c.clip()
    if stage <= 2:                                             # loose: long empty drape folds
        for sx in (-.6, -.2, .5):
            x0 = cx + sx * st["chest"]
            _stroke(c, [(x0, -.62), (x0 - .006, -.54), (x0 + .004, -.46)], PINK_D, LW * .9, .5)
        for sgn, k in ((-1, kL), (1, kR)):
            ax = cx + sgn * st["chest"] * k
            _stroke(c, [(ax - sgn * .004, -.59), (ax - sgn * .03, -.555), (ax - sgn * .05, -.548)], PINK_D, LW, .55)
    else:                                                      # stretched over chest/lats
        n = 1 if stage == 3 else 2
        for sgn, k in ((-1, kL), (1, kR)):
            for j in range(n):
                ax = cx + sgn * (st["chest"] - .004) * k; o = j * .024
                _stroke(c, [(ax, -.592 + o), (ax - sgn * (.04 + o) * k, -.607 + o * .5),
                            (ax - sgn * (.08 + o) * k, -.64 + o * .3)], PINK_D, LW * .9, .6)
            lx = cx + sgn * (st["waist"] + (st["chest"] - st["waist"]) * .5) * k     # lat line
            _stroke(c, [(lx, -.56), (lx - sgn * .012 * k, -.50), (cx + sgn * (st["waist"] - .004) * k, -.462)],
                    PINK_D, LW * .9, .45)
    if back:
        c.restore()
        c.new_path(); c.move_to(cx - st["nw"] - .012, -.712); c.curve_to(cx - .03, -.69, cx + .03, -.69, cx + st["nw"] + .012, -.712)
        c.set_source_rgb(*C("eeb0c5")); c.set_line_width(.024); c.stroke()
        c.new_path(); c.move_to(cx - st["nw"] - .012, -.700); c.curve_to(cx - .03, -.678, cx + .03, -.678, cx + st["nw"] + .012, -.700)
        c.set_source_rgb(*GOLD); c.set_line_width(.004); c.stroke()
        _stroke(c, [(cx, -.68), (cx, belt_t)], PINK_D, LW * .8, .6)
        if stage == 5: _dragon(c, cx, -.575, .09)
        _belt(c, st, stage, cx, kL, kR, belt_t, belt_b, back=True)
        return
    # open collar: the chest inside the V is BODY (glossy black like the head), never cream
    nwo = {1: .9, 2: .95, 3: 1.05, 4: 1.55, 5: 1.85}[stage] * st["nw"]
    Xy = {1: -.60, 2: -.59, 3: -.565, 4: -.505, 5: -.475}[stage]
    top = -.716
    X = (cx + f * .012 - .004, Xy)
    end = (cx - st["waist"] * .55 * kL, belt_t + .002)
    TL, TR = (cx - nwo * kL, top), (cx + nwo * kR, top)
    c.new_path(); c.move_to(*TL); c.line_to(*X); c.line_to(*TR); c.close_path()
    c.save(); c.clip()
    gx = cairo.LinearGradient(cx - nwo, 0, cx + nwo, 0)
    gx.add_color_stop_rgb(0, *mix(HEAD, WHITE, .10)); gx.add_color_stop_rgb(.5, *HEAD); gx.add_color_stop_rgb(1, *dark(HEAD, .3))
    c.set_source(gx); c.paint()
    if stage >= 3:                                             # pecs: lit upper plates, darker fold under them
        for sgn, k in ((-1, kL), (1, kR)):
            pw = (st["chest"] * .62) * k; py = -.585 + .004 * (5 - stage)
            c.new_path(); c.move_to(cx + sgn * .004, py + .004)
            c.curve_to(cx + sgn * pw * .45, py + .022, cx + sgn * pw * .9, py + .006, cx + sgn * pw * 1.05, py - .04)
            c.line_to(cx + sgn * pw * 1.05, top); c.line_to(cx + sgn * .004, top); c.close_path()
            hl = cairo.RadialGradient(cx + sgn * pw * .45 - .015, py - .05, 0, cx + sgn * pw * .45 - .015, py - .05, pw * .75)
            a = .30 if sgn < 0 else .16
            hl.add_color_stop_rgba(0, 1, 1, 1, a * (stage - 2) / 3); hl.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.set_source(hl); c.fill_preserve()
            c.set_source_rgba(0, 0, 0, .55); c.set_line_width(LW * 1.3); c.stroke()
            _stroke(c, [(cx + sgn * .012, py - .004), (cx + sgn * pw * .45, py + .010), (cx + sgn * pw * .85, py - .004)],
                    WHITE, LW * 1.1, .22)
        _stroke(c, [(cx, top + .02), (cx, -.47)], (0, 0, 0), LW * 1.1, .5)          # sternum
    else:                                                      # thin: collarbones only
        for sgn in (-1, 1):
            _stroke(c, [(cx + sgn * .008, -.69), (cx + sgn * st["nw"] * .9, -.70)], WHITE, LW, .18)
    c.restore()
    bw = .021 + .003 * (stage >= 4)
    def band(pts_, side):
        a, b = pts_[0], pts_[-1]
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * side, dx / L * side
        c.new_path(); c.move_to(*pts_[0])
        for q in pts_[1:]: c.line_to(*q)
        for q in pts_[::-1]: c.line_to(q[0] + nx * bw, q[1] + ny * bw)
        c.close_path(); I.fill_line(c, C("eeb0c5"), LW * .8, PINK_D)
        c.new_path(); c.move_to(pts_[0][0] + nx * .002, pts_[0][1] + ny * .002)
        for q in pts_[1:]: c.line_to(q[0] + nx * .002, q[1] + ny * .002)
        c.set_source_rgb(*GOLD); c.set_line_width(.0042); c.stroke()
    band([TL, (X[0] + .004, X[1] + .02)], 1)                   # under panel (tail hidden under the over panel)
    c.restore()
    band([TR, X, end], -1)                                     # over panel: collar edge, then down to the belt
    _stroke(c, [(end[0] + .02, -.53), (end[0] + .05, -.49), (end[0] + .06, belt_t - .006)], PINK_D, LW * .8, .4)
    _belt(c, st, stage, cx, kL, kR, belt_t, belt_b, back=False, f=f)


def _belt(c, st, stage, cx, kL, kR, bt, bb, back, f=0.):
    wl, wr = cx - (st["waist"] + .006) * kL, cx + (st["waist"] + .006) * kR
    sash = stage == 5
    col = GOLD if sash else ROSE
    c.new_path(); c.move_to(wl, bt); c.curve_to(cx - .03, bt + .006, cx + .03, bt + .006, wr, bt)
    c.line_to(wr, bb); c.curve_to(cx + .03, bb + .007, cx - .03, bb + .007, wl, bb); c.close_path()
    g = cairo.LinearGradient(0, bt, 0, bb); g.add_color_stop_rgb(0, *mix(col, WHITE, .3)); g.add_color_stop_rgb(.5, *col)
    g.add_color_stop_rgb(1, *dark(col, .22))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*dark(col, .45)); c.set_line_width(LW); c.stroke()
    if sash:                                                  # woven lines
        for k in (.33, .66):
            yy = bt + (bb - bt) * k
            c.new_path(); c.move_to(wl + .004, yy); c.curve_to(cx - .03, yy + .006, cx + .03, yy + .006, wr - .004, yy)
            c.set_source_rgba(*GOLD_D, .5); c.set_line_width(LW * .7); c.stroke()
    # knot on the near hip (screen left when facing right / front; mirrored when facing left)
    side = 1 if f < -.12 else -1
    kx = (wr if side > 0 else wl) - side * .02; ky = (bt + bb) / 2 + .003
    if back: side = -side; kx = (wr if side > 0 else wl) - side * .02
    tl = .10 if sash else .075
    for j, (dx, ln) in enumerate(((-.004, tl), (.016, tl * .85))):
        x0 = kx + side * dx
        c.new_path(); c.move_to(x0 - .008, ky)
        c.curve_to(x0 - .01, ky + ln * .5, x0 + side * .008 - .012, ky + ln * .8, x0 + side * .012 - .011, ky + ln)
        c.line_to(x0 + side * .012, ky + ln - .008); c.line_to(x0 + side * .012 + .011, ky + ln)
        c.curve_to(x0 + side * .008 + .012, ky + ln * .7, x0 + .012, ky + ln * .5, x0 + .009, ky); c.close_path()
        I.fill_line(c, dark(col, .06 * j), LW, dark(col, .45))
    I.ell(c, kx, ky, .017, .015); I.fill_line(c, mix(col, WHITE, .12), LW, dark(col, .45))


# ------------------------------------------------------------------ face
def _ben_face(c, hx, hy, R, p, t):
    """ifnlib face + Ben's own 'confident' (half-lidded, small smirk) and 'focused' (level lids, flat mouth).
    v4 E10: lids use I.eye_geom (the SAME eye centre/size/tilt/turn as the drawn eye — v3 used p['face'] while the
    eyes follow motion_yaw, so on a turned head the lid slid beside the eye), clipped to the eye, scaled by blink,
    skipped on closed eyes, faded with the face."""
    emo = p.get("emo", "neutral")
    if emo not in ("confident", "focused"):
        I._face(c, None, hx, hy, R, p, t); return
    q = dict(p); q["emo"] = "smirk" if emo == "confident" else "neutral"
    I._face(c, None, hx, hy, R, q, t)
    openness = 1 - clamp(p.get("blink", 0.))
    if openness < .15:
        return                                               # closed: ifnlib already drew the closed-eye arcs
    vis, eyes = I.eye_geom(q)
    if vis <= .01:
        return
    lid = .42 if emo == "confident" else .33
    c.save(); c.translate(hx, hy); c.scale(R, R)
    I.ell(c, 0, 0, .97, .97); c.clip()                       # = ifnlib face clip
    if vis < 1: c.push_group()
    for side, ex, ey, rx, ry, tilt in eyes:
        ryo = ry * openness                                  # the eye as drawn (blink squashes it)
        ly = ey - ryo + 2 * ryo * lid
        c.save()
        I.ell(c, ex, ey, rx * 1.04, ryo * 1.04, tilt); c.clip()
        c.rectangle(ex - rx * 1.5, ey - ryo * 1.5, rx * 3, ly - (ey - ryo * 1.5)); c.clip()
        c.scale(1 / R, 1 / R); c.translate(-hx, -hy)
        I.glossy_ball(c, hx, hy, R, HEAD)                    # repaint the head inside the lid area (= upper lid)
        c.restore()
        c.save()
        I.ell(c, ex, ey, rx * 1.02, ryo * 1.02, tilt); c.clip()
        c.new_path(); c.move_to(ex - rx * 1.2, ly + .01 * side * (1 if emo == "confident" else 0)); c.line_to(ex + rx * 1.2, ly)
        c.set_source_rgb(*C("fff9ff")); c.set_line_width(.05); c.stroke()
        c.restore()
        MQ.lid(c, "BEN", side, (ex, ey), I.LAST_EYES)        # motionqa LID_OFFSET (lid vs the eye _face drew)
        if emo == "focused":                                 # brows lowered onto the lids, inner ends slightly down
            c.save()
            c.rectangle(ex - rx * 1.1, ey - ry - .17, rx * 2.2, .17 - .004); c.clip()
            c.scale(1 / R, 1 / R); c.translate(-hx, -hy)
            I.glossy_ball(c, hx, hy, R, HEAD); c.restore()
            c.save()
            by = ly - .085; o, i_ = ex + side * rx * .62, ex - side * rx * .55
            c.new_path(); c.move_to(o, by - .012); c.curve_to(o - side * rx * .4, by - .04, i_ + side * rx * .3, by - .01, i_, by + .03)
            c.set_source_rgb(*C("fff9ff")); c.set_line_width(.04); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            c.restore()
    if vis < 1:
        c.pop_group_to_source(); c.paint_with_alpha(vis)
    c.restore()


# ------------------------------------------------------------------ main
def _contact_shadow(c, stage):
    c.save(); c.translate(0, .004); c.scale(1, .15)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, .22 + .01 * stage); g.add_color_stop_rgba(0, 0, 0, 0, .30)
    g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.new_path(); c.arc(0, 0, .24, 0, math.tau); c.fill(); c.restore()



def _curl_mass(c, circ, col, R, lw=None, hl_y=None):
    """v2 (owner 2026-12-18: long hair + beard must be the SAME curly brown as the short ring): a curly mass drawn
    exactly like _hair — merged circles = one bumpy silhouette with one outer outline, a curl stroke inside every
    circle, warm highlight arcs on the upper curls (y < hl_y)."""
    if not circ: return
    lw = lw or LW * .85
    xs = [p[0] for p in circ]; ys = [p[1] for p in circ]
    g = cairo.LinearGradient(min(xs) - R * .3, min(ys) - R * .3, max(xs) + R * .3, max(ys))
    g.add_color_stop_rgb(0, *mix(col, WHITE, .14)); g.add_color_stop_rgb(1, *dark(col, .18))

    def build():
        c.new_path()
        for x0, y0, r0 in circ:
            c.new_sub_path(); c.arc(x0, y0, r0, 0, math.tau)
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    _union(c, [(build, g)], dark(HAIR, .55), lw)
    for i, (x0, y0, r0) in enumerate(circ):
        a = 2.2 + (i * 1.7) % 1.6
        c.new_path(); c.arc(x0 + r0 * .05, y0 + r0 * .1, r0 * .55, a, a + 2.6)
        c.set_source_rgba(*dark(col, .45), .75); c.set_line_width(lw * .9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if hl_y is None or y0 < hl_y:
            c.new_path(); c.arc(x0, y0, r0 * .62, math.pi * 1.15, math.pi * 1.55)
            c.set_source_rgba(1, .88, .76, .30); c.set_line_width(lw * .9); c.stroke()


def _curl_fill(x_of, w_of, y0, y1, r):
    """circles filling a shape between y0..y1 whose centre x and half width are functions of k = 0..1; rows of
    curls (alternate rows offset), edge curls sit on the outline so the silhouette is bumpy-curly."""
    out = []; L = max(y1 - y0, 1e-6); nrow = max(1, int(L / (r * 1.25)))
    for j in range(nrow + 1):
        k = j / nrow; y = y0 + L * k
        w = max(w_of(k) - r * .55, 0.)
        rr = r * (1 - .25 * k ** 2) * (1 + .08 * ((j * 7) % 3 - 1))
        n = max(1, int(round(2 * w / (rr * 1.35)))) + 1
        for i in range(n):
            u = (i + (.5 if j % 2 and n > 1 else 0)) / max(n - 1, 1)
            if u > 1.001: continue
            xx = x_of(k) - w + 2 * w * u if n > 1 else x_of(k)
            out.append((xx, y + rr * .12 * ((i * 5 + j) % 3 - 1), rr * (1 + .06 * ((i * 3 + j * 2) % 3 - 1))))
    return out


def _curl_lock(x0, y0, x1, y1, xm, w0, n=None):
    """one curly lock (a chain of ringlets) from (x0,y0) to the tip (x1,y1), bending through xm, tapering"""
    L = math.hypot(x1 - x0, y1 - y0); n = n or max(3, int(L / (w0 * 1.1)))
    out = []
    for i in range(n + 1):
        k = i / n
        x = (1 - k) ** 2 * x0 + 2 * (1 - k) * k * xm + k * k * x1
        y = y0 + (y1 - y0) * k
        r = w0 * (1 - .55 * k)
        out.append((x + r * .25 * (1 if i % 2 else -1), y, r))
    return out


def _mane(c, hx, hy, R, L, t, f=0., back=False):
    if back and L > .2:
        return _mane_locks(c, hx, hy, R, L, t)
    return _mane_fall(c, hx, hy, R, L, t, f)


def _mane_locks(c, hx, hy, R, L, t):
    """back view of very long hair: a curly mass from the crown to the shoulders + 7 curly locks (ringlet chains)
    that end at different lengths with gaps between them (v2: curly like the short ring, same brown)"""
    n = 7; circ = []
    for i in range(n):
        k = (i - (n - 1) / 2) / ((n - 1) / 2)              # -1 … 1
        Li = L * (.80 + .20 * math.cos(k * 1.7) - .06 * (i % 2))
        x0 = hx + k * R * .78
        x1 = hx + k * R * (1.05 - .3 * abs(k)) + .02 * math.sin(t * 1.3 + i * .7)
        xm = (x0 + x1) / 2 + R * .10 * math.sin(i * 1.9 + t * 1.1)
        circ += _curl_lock(x0, hy + R * .45, x1, hy + Li, xm, R * (.24 - .03 * abs(k)))
    # the back of the head is covered by hair too (v1 left a black band between the crown ring and the locks)
    circ = _curl_fill(lambda k: hx, lambda k: R * (.80 + .22 * k), hy - R * .55, hy + R * .5, R * .19) + circ
    _curl_mass(c, circ, dark(HAIR, .06), R, hl_y=hy + R * .9)


def _mane_front(c, hx, hy, R, L, t, f=0.):
    """front view of long hair: two curly locks on each side come forward over the shoulders onto the chest,
    outside the beard (v2: ringlet chains, same brown + texture as the short ring)"""
    if L < .12: return
    q = min(1., (L - .12) / .3)
    bx = hx - f * R * .25
    for side in (-1, 1):
        circ = []
        for j in range(2):
            Li = L * (.62 + .10 * j) * (.55 + .45 * q)
            x0 = bx + side * R * (.80 + .14 * j)
            x1 = bx + side * R * (.98 + .26 * j) + .012 * math.sin(t * 1.2 + j + side)
            xm = (x0 + x1) / 2 + side * R * .08 * math.sin(j * 2.1 + t * 1.0)
            circ += _curl_lock(x0, hy + R * .2, x1, hy + Li, xm, R * (.21 - .03 * j))
        _curl_mass(c, circ, HAIR, R, hl_y=hy + R * 1.2)


def _mane_fall(c, hx, hy, R, L, t, f=0.):
    """long hair behind the head (pose key mane = length below the head centre, H units): a curly mass, widest at
    the shoulders, swaying a little (v2: curls like the short ring, a touch darker = behind the head)"""
    if L <= 0: return
    sw = .012 * math.sin(t * 1.3)
    w0, w1 = R * 1.0, R * (.96 + .12 * min(L, .5))
    bx = hx - f * R * .25
    circ = _curl_fill(lambda k: bx + sw * k ** 1.5,
                      lambda k: w0 + (w1 - w0) * min(1, k / .45) - (w1 * .18) * max(0, (k - .7) / .3),
                      hy, hy + L, R * .19)
    _curl_mass(c, circ, dark(HAIR, .22), R, hl_y=hy - R)


BEARD = HAIR                       # v2 (owner 2026-12-18): beard = the same brown as his curly hair, not white


def _beard(c, hx, hy, R, L, t, fh=0.):
    """long curly brown beard from the jaw (pose key beard = length below the chin, H units; .43 = to the knees);
    follows the face turn at the top, sways at the tip. v2: same brown and curl texture as the hair ring."""
    if L <= 0: return
    sw = .016 * math.sin(t * 1.1 + .6) * min(1, L * 3)
    tx = hx + fh * R * .42
    yc = hy + R * .92                                       # jaw line
    wj = R * (.80 - .12 * abs(fh))
    circ = _curl_fill(lambda k: tx + sw * k ** 1.5,
                      lambda k: wj * (1.06 - .72 * k ** 1.6),
                      yc, yc + L, R * .17)
    circ += [(tx + sd * wj * .86, hy + R * .62, R * .15) for sd in (-1, 1)]     # sideburn curls at the jaw
    _curl_mass(c, circ, BEARD, R, hl_y=yc + R * .3)

def draw_ben(c, x, y, Hs, p=None, stage=1, outfit="hoodie", t=0., view="front"):
    p = dict(p or {}); st = S[int(clamp(stage, 1, 5))]; stage = int(clamp(stage, 1, 5))
    Hs = Hs * st["tall"]                                     # taller body, same absolute head size (R below)
    back = view == "back"
    yaw = p.get("motion_yaw")
    f = p.get("face", 0.) if yaw is None else math.sin(yaw)
    f = clamp(f, -1, 1)
    if back: f = 0.
    slouch = p.get("slouch", st["slouch"])
    root = p.get("root_y", 0.)
    rx = p.get("root_x", 0.) if yaw is not None else 0.      # hips/upper body shift; ankles stay floor-relative
    fy = p.get("face_yaw")
    fh = clamp(math.sin(fy), -1, 1) if fy is not None else f   # head/face direction (ifnlib turn: face leads the body)
    if back: fh = 0.
    lean = p.get("lean", 0.) + slouch * .05 * (1 if f >= 0 else -1) * min(1, abs(f) * 3)
    sgn_f = 1 if f >= 0 else -1
    kL = 1 - .26 * max(-f, 0.); kR = 1 - .26 * max(f, 0.)
    tk = p.get("torso_k", 1.); kL *= tk; kR *= tk          # torso_k < 1: true-profile narrow torso (push-up plank)
    cx = .028 * f
    far = "r" if f > .12 else ("l" if f < -.12 else None)

    c.save(); c.translate(x, y + p.get("bob", 0.)); c.scale(Hs, Hs)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    # contact shadow (off for rotated / lying bodies: it would smear in the rotated frame)
    if not p.get("no_shadow"):
        _contact_shadow(c, stage)

    # ---- legs (world-planted)
    hip_y = HIP_Y + root
    hips = {"l": (rx + cx * .5 - st["hip"] * kL, hip_y), "r": (rx + cx * .5 + st["hip"] * kR, hip_y)}
    hips = {k: _rot(v, (rx, hip_y), lean * .4) for k, v in hips.items()}
    sp = st["stance"]
    legs = {}
    for lab, sd in (("l", -1), ("r", 1)):
        hp = hips[lab]
        if "ankles" in p and lab in p["ankles"]:
            ax, ay = p["ankles"][lab]; an = (ax, ay)
            if p.get("knees") == "out": bend = sd
            elif abs(f) > .12: bend = sgn_f
            else: bend = sd * .6
            kn = _joint(hp, an, LL, bend)
        else:
            dflt = (sd * sp, -sd * sp * .6) if stage > 1 else (-sd * .03, sd * .05)
            th, sh_ = p.get(lab + "l", dflt)
            kn = (hp[0] + math.sin(th) * LL, hp[1] + math.cos(th) * LL)
            an = (kn[0] + math.sin(th + sh_) * LL, kn[1] + math.cos(th + sh_) * LL)
        legs[lab] = (hp, kn, an)
    order = ["l", "r"] if far != "l" else ["r", "l"]
    if far == "r": order = ["r", "l"]
    # pelvis/crotch piece joining the legs
    def pelvis():
        col = NAVY if outfit == "hoodie" else PLUM
        hl, hr = hips["l"], hips["r"]; w = st["leg"] * (1.2 if outfit == "hoodie" else 1.6)
        c.new_path(); c.move_to(hl[0] - w / 2, hl[1] - .03); c.line_to(hr[0] + w / 2, hr[1] - .03)
        c.line_to(hr[0] + w / 2, hr[1] + .02); c.curve_to(hr[0], hr[1] + .07, hl[0], hl[1] + .07, hl[0] - w / 2, hl[1] + .02)
        c.close_path(); c.set_source_rgb(*col); c.fill()
    for lab in order:
        hp, kn, an = legs[lab]
        isfar = lab == far
        toe = f if abs(f) > .12 else (-.5 if lab == "l" else .5)
        if back: toe = (-.35 if lab == "l" else .35)
        _leg(c, st, stage, outfit, hp, kn, an, isfar)
        _foot(c, an, toe, outfit, stage, isfar)
    pelvis()

    # ---- upper body (root + lean)
    c.save(); c.translate(rx, root); c.translate(0, HIP_Y); c.rotate(lean); c.translate(0, -HIP_Y)
    shy = st["shy"]
    km, ka = _sleeve_k(stage, outfit); w0 = st["arm"] * km + ka
    sho = {"l": (cx - (st["sh"] + .004 - w0 / 2) * kL, shy + w0 / 2 + .006),
           "r": (cx + (st["sh"] + .004 - w0 / 2) * kR, shy + w0 / 2 + .006)}
    default_arm = {1: .03, 2: .09, 3: .15, 4: .21, 5: .27}[stage]           # lats push the arms out
    arms = {}
    reach = p.get("reach", {})
    for lab, sd in (("l", -1), ("r", 1)):
        s0 = sho[lab]
        if lab in reach:
            tx, ty = reach[lab]
            loc = _rot((tx - rx, ty - root), (0, HIP_Y), -lean)
            if (lab == far and abs(f) > .2 and -.80 < loc[1] < -.45 and (loc[0] - s0[0]) * sgn_f < .10
                    and abs(loc[0] - cx) < abs(s0[0] - cx) + .02):
                # v3 E6: a far-arm hand target INSIDE the (wide, stage 4–5) torso at chest height came from gesture
                # tables made for slim bodies: the elbow folded back into/behind the body. The hand goes just in
                # front of the far shoulder instead → forearm forward, elbow down, arm drawn in front of the beard.
                loc = (s0[0] + sgn_f * .10, loc[1])
            d = math.hypot(loc[0] - s0[0], loc[1] - s0[1]); Lr = (L1 + L2) / 2 + .004
            dmin = 2 * Lr * math.sin((math.pi - FLEX_MAX) / 2)   # v2: a target inside the shoulder would fold the
            if d < dmin:                                         # elbow past 150° (stump arm): push it out
                u0 = ((loc[0] - s0[0]) / d, (loc[1] - s0[1]) / d) if d > .01 else (sgn_f, 0.)
                loc = (s0[0] + u0[0] * dmin, s0[1] + u0[1] * dmin); d = dmin
            if d > 2 * Lr * .995:
                u = ((loc[0] - s0[0]) / d, (loc[1] - s0[1]) / d)
                el = (s0[0] + u[0] * L1, s0[1] + u[1] * L1); wr = (el[0] + u[0] * L2, el[1] + u[1] * L2)
                el, wr = _limit_elbow(s0, el, wr, f, False, sd)     # v2: a straight arm obeys the shoulder too
            else:
                e1, e2 = _joint(s0, loc, Lr, 1), _joint(s0, loc, Lr, -1)
                if p.get("elbow", {}).get(lab) is not None:
                    el = _joint(s0, loc, Lr, p["elbow"][lab])
                elif loc[1] < s0[1] - .16 and abs(f) <= .2:    # overhead (front view): elbow out, away from the body
                    el = max(e1, e2, key=lambda e: abs(e[0] - cx))
                else:                                          # gravity: lowest elbow, a bit outward
                    # (ifnlib _natural_elbow scoring: behind the body in turned views, outward in front views —
                    # the old '+ outward' term pushed the FAR elbow forward toward the face side)
                    el = _natural_elbow(s0, loc, f, sd, max(e1, e2, key=lambda e: e[1]))
                hr_ = st["hand"] * .62
                el, loc = _limit_elbow(s0, el, loc, f, True, sd)   # natural side, judged on the hand target
                u = (loc[0] - el[0], loc[1] - el[1]); ul = math.hypot(*u) or 1
                wr = (loc[0] - u[0] / ul * hr_, loc[1] - u[1] / ul * hr_)
            arms[lab] = (s0, el, wr, lab in reach and abs(reach[lab][0] - cx) < .16 and -.8 < reach[lab][1] < -.3)
        else:
            up, lo = p.get(lab + "a", (sd * default_arm, -sd * (.04 + .025 * stage) - (.04 if stage == 1 else 0) * sd))
            if abs(f) > .2 and up * sgn_f < -SH_EXT:              # v2: the upper arm can't swing back past ~70°
                up = -SH_EXT * sgn_f
            el = (s0[0] + math.sin(up) * L1, s0[1] + math.cos(up) * L1)
            wr = (el[0] + math.sin(up + lo) * L2, el[1] + math.cos(up + lo) * L2)
            el, wr = _limit_elbow(s0, el, wr, f, False, sd)
            arms[lab] = (s0, el, wr, False)
    if p.get("crossed"):
        # real crossed arms high on the chest: far forearm lower (its hand tucked under the near upper arm),
        # near forearm stacked above it, near hand gripping the far biceps
        fl = far or "r"; nl = "l" if fl == "r" else "r"
        for i, lab in enumerate((fl, nl)):
            sd = -1 if lab == "l" else 1; s0 = sho[lab]; o = sho[nl if lab == fl else fl]
            hr_ = st["hand"] * .62
            if i == 0:
                el = (s0[0] + sd * w0 * .10, s0[1] + .215)
                wr = (o[0] + sd * w0 * .38 + sd * hr_, s0[1] + .165)
            else:
                el = (s0[0] + sd * w0 * .25, s0[1] + .118)
                wr = (o[0] + sd * w0 * .05 + sd * hr_, s0[1] + .062)
            arms[lab] = (s0, el, wr, True)
    def _forward(lab):
        """v3 E6: the far arm's hand/elbow is IN FRONT of the body (forward in the facing direction) — then it is drawn
        in front of the torso AND the beard; v2 drew it behind both (the forearm vanished under the beard / the arm
        seemed to fold behind the body when bearded Ben reached toward someone)."""
        s0, el, wr, _ = arms[lab]
        # … or the hand is raised to the face / above the shoulder (shielding the face, waving): in front too
        return (wr[0] - s0[0]) * sgn_f > .035 or (el[0] - s0[0]) * sgn_f > .06 or (p.get("beard", 0) > 0 and wr[1] < s0[1] - .06)
    behind = [far] if far and not arms[far][3] and not _forward(far) else []
    if p.get("arms_back"): behind = ["l", "r"]
    if back: behind = []
    hands_k = p.get("hands", {})
    hands = {}
    R = .15 / st["tall"]
    hx = cx * .6 + slouch * .022 * sgn_f * min(1, abs(f) * 3) + .012 * (fh - f)
    hy = -.70 - R + slouch * .026 - (.012 if stage == 5 else 0.)      # Day 0 head forward/down; Year 1000 chin up
    hx += p.get("head_x", 0.)
    for lab in behind:
        s0, el, wr, _ = arms[lab]
        hands[lab] = _arm(c, st, stage, outfit, s0, el, wr, hands_k.get(lab, "ball"), True, back)
    _hair(c, hx, hy, R, front=False)
    if not back:
        _mane(c, hx, hy, R, p.get("mane", 0.), t, fh)
    span = (min(legs["l"][1][0], legs["r"][1][0], legs["l"][0][0]) - rx - st["leg"] * .8,
            max(legs["l"][1][0], legs["r"][1][0], legs["r"][0][0]) - rx + st["leg"] * .8)
    span = (min(span[0], -.11) if outfit == "robe" else span[0], max(span[1], .11))
    if outfit == "hoodie": _hoodie_torso(c, st, stage, cx, kL, kR, f, None, back)
    else: _robe_torso(c, st, stage, cx, kL, kR, f, back, (span[0] - root * .3, span[1] + root * .3))
    # collar under the head
    if outfit == "hoodie":
        I.ell(c, hx, -.72, st["nw"] + .058 + .02 * (stage - 1) / 4, .036); I.fill_line(c, dark(BLUE, .16), LW, dark(BLUE, .5))
    elif not back:                                            # neck = black body material (never cream/pink)
        I.rrect(c, hx - st["nw"] * .85, hy + R * .6, st["nw"] * 1.7, -.704 - (hy + R * .6), st["nw"] * .5)
        g = cairo.LinearGradient(hx - st["nw"], 0, hx + st["nw"], 0)
        g.add_color_stop_rgb(0, *mix(HEAD, WHITE, .08)); g.add_color_stop_rgb(1, *dark(HEAD, .35))
        c.set_source(g); c.fill()
    if not back:
        _mane_front(c, hx, hy, R, p.get("mane", 0.), t, fh)
    I.glossy_ball(c, hx, hy, R, HEAD)
    if not back:
        pf = dict(p); pf["face"] = fh
        if "look" not in pf: pf["look"] = (fh * .4, 0)
        _ben_face(c, hx, hy, R, pf, t)              # face first: the fringe may overlap the brows
    _hair(c, hx, hy, R, front=True, back_view=back)
    if back:
        _mane(c, hx, hy, R, p.get("mane", 0.), t, 0., back=True)
    else:
        _beard(c, hx, hy, R, p.get("beard", 0.), t, fh)
    if not back:
        if outfit == "hoodie":                               # drawstrings
            for sd in (-1, 1):
                sx = hx + sd * (.028 + .002 * stage) + f * .008; sy = hy + R * .95
                ln = .07 if stage < 4 else .06
                _stroke(c, [(sx, sy), (sx + sd * .002, sy + ln * .5), (sx + sd * .004 * (stage >= 4), sy + ln)], (.96, .96, .97), LW * 1.3)
                I.rrect(c, sx - .005 + sd * .004 * (stage >= 4), sy + ln - .002, .010, .016, .003); I.fill_line(c, C("c9c9cf"), LW * .6, C("8a8a90"))
    front_arms = [l for l in ("l", "r") if l not in behind]
    # a far hand crossing the torso is drawn first, the near arm on top
    front_arms.sort(key=lambda l: 0 if l == far else 1)
    for lab in front_arms:
        s0, el, wr, _ = arms[lab]
        hands[lab] = _arm(c, st, stage, outfit, s0, el, wr, hands_k.get(lab, "ball"), lab == far, back)
    c.restore(); c.restore()

    def W(pt):
        q = _rot(pt, (0, HIP_Y), lean); q = (q[0] + rx, q[1] + root)
        return (x + q[0] * Hs, y + p.get("bob", 0.) + q[1] * Hs)
    hxw, hyw = W((hx, hy))
    return {"head": (hxw, hyw, R * Hs), "hands": {k: W(v) for k, v in hands.items()}, "collar": W((cx, -.715)),
            "ankles": {k: (x + v[2][0] * Hs, y + v[2][1] * Hs) for k, v in legs.items()},
            "arms": [(W(arms[lab][0]), W(arms[lab][1]), W(arms[lab][2]), lab not in behind) for lab in ("l", "r")],
            "knees": {k: (x + v[1][0] * Hs, y + v[1][1] * Hs) for k, v in legs.items()},
            "hip": W((0, HIP_Y)), "h": Hs, "stage": stage, "face": fh}
