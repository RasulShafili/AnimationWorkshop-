"""ninjavalley cast. BEN = hand-built body in 5 strength stages (ben_body.draw_ben); everybody else = normal ifnlib
characters (house rig) with small overlays drawn through ifnlib's head_overlay hook (before the near arms, so arms stay
on top of collars/belts/straps).

Hoodie colours reserved for the film: BEN blue (house hero; in the valley he wears the pale-pink student robe),
ROSIE pink + puff buns, OMAR green, MAYA teal + black-belt sports bag, MOM mauve, LEO white gi + black belt,
JUN (v2 2026-12-18, replaces HANA — her code is kept but unused: draw("HANA") draws Jun, broom → staff):
short old man (.75 of Ben), white bushy brows + small white curly beard + white side tufts on the black ball head,
earth-tone wrap robe, dark sash, straw sandals, wooden staff gripped in the mitten (pose key staff), faded red
string bracelet. ANCHOR (news) = a man in a slate suit with short hair (v1 was drawn as a woman, voiced by Daniel).
Extras: greys / browns only (never blue / pink / green / teal / white gi).

    rig = draw(c, who, x, floor, pose, t, scale=1., stage=1, outfit="hoodie", view="front", bracelet=None)

Returns the rig dict (head (x, y, R), hands {l, r}, collar, ankles, h = effective standing height in px). Use rig["h"]
(not HEIGHT) for gait travel: Ben's body grows with the stage (tall 1.0 → 1.065), the head keeps its size.
Ben is recorded by motionqa like any draw_char call (see _ben_mq)."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for _p in (str(HERE), str(HERE.parent / "ifn")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import cairo                                               # noqa: E402
import ifnlib as I                                         # noqa: E402
import ben_body as BB                                      # noqa: E402

def _elbow_fix(sh, el, wr, f, keep_hand, sd):
    """ifnlib.ELBOW_FIX for every non-Ben character (v2): the same rule as Ben's rig (ben_body._limit_elbow),
    run in body units (upper arm = .16 H) so its thresholds fit any size."""
    L = math.hypot(el[0] - sh[0], el[1] - sh[1])
    if L < 1e-6: return el, wr
    k = .16 / L
    to = lambda p: ((p[0] - sh[0]) * k, (p[1] - sh[1]) * k)
    back = lambda p: (sh[0] + p[0] / k, sh[1] + p[1] / k)
    e2, w2 = BB._limit_elbow((0., 0.), to(el), to(wr), f, keep_hand, sd)
    return back(e2), back(w2)


I.ELBOW_FIX = _elbow_fix

PPM = 365 / 1.45                       # px per metre (same world scale as every film)
M = lambda m: round(m * PPM)

CAST = {                               # hair: None, "curly", "cap", "bun", "buns", "long"
    "BEN": I.Ch("BEN", "2879dc", hair="curly", hair_col="583727"),
    "ROSIE": I.Ch("ROSIE", "ee7fb0", hair="buns", hair_col="4a2c22"),
    "OMAR": I.Ch("OMAR", "3f9a55", head="3a2a24"),
    "MAYA": I.Ch("MAYA", "2fb3a6", hair="long", hair_col="9a5a32"),
    "MOM": I.Ch("MOM", "a8668c", hair="bun", hair_col="855338"),
    "LEO": I.Ch("LEO", "f4f2ec", pants="ecebe5", shoes="3a2a24", head="3a2a24"),
    "HANA": I.Ch("HANA", "7e6272", pants="54474f", shoes="d9b56c", hair="bun", hair_col="bdb9c2"),
    "JUN": I.Ch("JUN", "8c6a48", pants="6b5440", shoes="c9a46a", head="1b1820"),
    # v2: the news anchor is a MAN (voiced by Daniel): short side-parted hair, suit jacket colour (was long hair)
    "ANCHOR": I.Ch("ANCHOR", "3e4a5e", pants="2a2f3a", shoes="2a2420", hair=None, hair_col="2b1e18", head="3a2a24"),
    "ANCHOR_V1": I.Ch("ANCHOR", "6a3d5c", hair="long", hair_col="2b1e18", head="3a2a24"),   # v1 (unused)
}
HEIGHT = {"BEN": M(1.76), "ROSIE": M(1.58), "OMAR": M(1.79), "MAYA": M(1.66), "MOM": M(1.80), "LEO": M(1.74),
          "HANA": M(1.30), "ANCHOR": M(1.78),
          "JUN": round(M(1.76) * .75)}             # v2: Master Jun ≈ .75 of Ben's height
BEN_ROBE = I.Ch("BEN", "f6c6d6", hair="curly", hair_col="583727")   # what motionqa sees when Ben wears the robe

# extras: greys and browns (hoodie, pants, hair kind, hair colour, head)
_EXTRA = [("8d8a86", "3d3a40", None, "3a2a1e", "1b1820"), ("7a5f4b", "2f2a2e", "cap", "3b2d24", "3a2a24"),
          ("a39c92", "4a4048", "long", "2b1e18", "1b1820"), ("6e665f", "2b2b33", "bun", "5a3a24", "3a2a24"),
          ("94785f", "3c3440", None, "2b1e18", "1b1820"), ("5f5a57", "45403c", "long", "6b4a32", "3a2a24"),
          ("b3a99c", "3a3540", "beanie", "6d625a", "1b1820"), ("85705d", "2e2b30", None, "2b1e18", "3a2a24")]


def extra(i):
    top, pants, hair, hc, head = _EXTRA[i % len(_EXTRA)]
    return I.Ch(f"EXTRA{i}", top, pants=pants, hair=hair, hair_col=hc, head=head)


def height(who, stage=1, scale=1.):
    """Effective standing height in px (Ben grows with the stage)."""
    h = HEIGHT.get(who, M(1.72)) * scale
    return h * BB.S[int(stage)]["tall"] if who == "BEN" else h


# ------------------------------------------------------------------ overlays (head-unit coords, head centre = 0,0)
def _torso_units(p):
    """(cx, top, belt_y, bottom, half width) of the ifnlib hoodie in head units (R = .15 Hs)."""
    yaw = p.get("motion_yaw")
    width = 1. if yaw is None else .62 + .38 * abs(math.cos(yaw))
    k = 1 / .15
    cx = -p.get("head_x", 0.) * k
    hw = .112 * width * k
    return cx, .90, 2.88, 3.40, hw


def wrap_top(c, ch, p, sash, lapel=None, knot=True):
    """Crossed wrap collar (gi / old robe) + sash belt over the hoodie body; hides drawstrings and pocket."""
    cx, top, by, bot, hw = _torso_units(p)
    f = I.clamp(p.get("face", 0.) if p.get("motion_yaw") is None else math.sin(p["motion_yaw"]), -1, 1)
    lw = .028
    col = ch.top; lap = lapel or I.dark(col, .06)
    # repaint the front panel (drawstrings + pocket) in the top colour
    c.new_path(); c.rectangle(cx - hw * .78, top + .05, hw * 1.56, bot - top - .30)
    c.set_source_rgb(*col); c.fill()
    # crossed collar: the left panel over the right, V meeting at chest height
    vx = cx + f * .18; vy = 1.95
    for sd in (1, -1):
        c.new_path(); c.move_to(cx + sd * .42, top + .02); c.line_to(cx + sd * .62, top + .08)
        c.line_to(vx - sd * .05, vy + .06 if sd < 0 else vy - .04); c.line_to(vx - sd * .22, vy - .10)
        c.close_path(); I.fill_line(c, lap, lw, I.dark(col, .35))
    c.new_path(); c.move_to(cx - .55, top + .06); c.line_to(vx + .02, vy + .1); c.line_to(cx + hw * .55, by - .05)
    c.set_source_rgb(*I.dark(col, .30)); c.set_line_width(lw); c.stroke()
    # sash
    I.rrect(c, cx - hw * .99, by - .14, hw * 1.98, .30, .05); I.fill_line(c, sash, lw, I.dark(sash, .45))
    if knot:
        kx = cx + f * .35 - .15
        I.ell(c, kx, by + .01, .13, .11); I.fill_line(c, sash, lw, I.dark(sash, .45))
        for dx, rot in ((-.05, .25), (.08, -.15)):
            c.new_path(); c.move_to(kx + dx - .05, by + .08); c.line_to(kx + dx + .05, by + .08)
            c.line_to(kx + dx + .07 + rot * .3, by + .62); c.line_to(kx + dx - .05 + rot * .3, by + .60); c.close_path()
            I.fill_line(c, sash, lw, I.dark(sash, .45))


def leo_hair(c, p):
    """Short spiky fringe swept up (one silhouette for Leo)."""
    f = I.clamp(p.get("face", 0.) if p.get("motion_yaw") is None else math.sin(p["motion_yaw"]), -1, 1)
    col = I.C("1d1512")
    c.new_path(); c.arc(0, 0, 1.0, math.pi * 1.08, math.pi * 1.92)
    pts = [(.93, -.42), (.70, -.62), (.62, -.98), (.36, -.70), (.18, -1.12), (-.06, -.74), (-.30, -1.10),
           (-.42, -.70), (-.72, -.92), (-.70, -.56), (-.95, -.40)]
    for px, py in pts:
        c.line_to(px + f * .08, py)
    c.close_path(); I.fill_line(c, col, .03, I.dark(col, .5))


def anchor_hair(c, p):
    """news anchor (man): short neat side-parted hair on top of the head, part on the left"""
    f = I.clamp(p.get("face", 0.) if p.get("motion_yaw") is None else math.sin(p["motion_yaw"]), -1, 1)
    col = I.C("2b1e18")
    c.new_path(); c.arc(0, 0, 1.0, math.pi * 1.06, math.pi * 1.94)
    for px, py in ((.96, -.30), (.75, -.50), (.42, -.58), (.05, -.60), (-.30, -.66), (-.62, -.62), (-.92, -.40)):
        c.line_to(px + f * .10, py)
    c.close_path(); I.fill_line(c, col, .03, I.dark(col, .5))
    c.new_path(); c.move_to(-.34 + f * .1, -.98); c.curve_to(-.20 + f * .1, -.80, .30 + f * .1, -.70, .80 + f * .1, -.55)
    c.set_source_rgba(*I.C("6b5244"), .8); c.set_line_width(.04); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def anchor_suit(c, ch, p):
    """suit front: white shirt V, dark red tie, lapel lines (hides the hoodie drawstrings/pocket)"""
    cx, top, by, bot, hw = _torso_units(p)
    f = I.clamp(p.get("face", 0.) if p.get("motion_yaw") is None else math.sin(p["motion_yaw"]), -1, 1)
    c.new_path(); c.rectangle(cx - hw * .78, top + .05, hw * 1.56, bot - top - .30); c.set_source_rgb(*ch.top); c.fill()
    vx = cx + f * .2
    c.new_path(); c.move_to(vx - .42, top + .02); c.line_to(vx + .42, top + .02); c.line_to(vx, top + .95); c.close_path()
    I.fill_line(c, I.C("f2f2f4"), .025, I.C("8a8a94"))
    c.new_path(); c.move_to(vx - .07, top + .10); c.line_to(vx + .07, top + .10); c.line_to(vx + .10, top + .80)
    c.line_to(vx, top + .92); c.line_to(vx - .10, top + .80); c.close_path(); I.fill_line(c, I.C("9b2b35"), .02, I.C("4a1218"))
    for sd in (-1, 1):
        c.new_path(); c.move_to(vx + sd * .45, top + .02); c.line_to(vx + sd * .05, top + 1.0)
        c.set_source_rgb(*I.dark(ch.top, .35)); c.set_line_width(.03); c.stroke()


def maya_bag(c, p):
    """Black-belt sports bag: strap from the near shoulder across the chest, bag at the far hip, black belt knotted
    around the bag handle."""
    cx, top, by, bot, hw = _torso_units(p)
    f = I.clamp(p.get("face", 0.) if p.get("motion_yaw") is None else math.sin(p["motion_yaw"]), -1, 1)
    sd = 1 if f >= 0 else -1                                 # bag on the far hip side
    sx, sy = cx - sd * hw * .75, top + .12
    bx, byy = cx + sd * hw * .95, by - .05
    strap = I.C("2a2a30")
    c.new_path(); c.move_to(sx, sy); c.line_to(bx, byy)
    c.set_source_rgb(*strap); c.set_line_width(.16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    I.rrect(c, bx - .45, byy - .05, .90, .62, .14); I.fill_line(c, I.C("33313a"), .028, I.C("121116"))
    c.new_path(); c.move_to(bx - .40, byy + .22); c.line_to(bx + .40, byy + .22)
    c.set_source_rgb(*I.C("4a4752")); c.set_line_width(.03); c.stroke()
    I.rrect(c, bx - .06, byy + .02, .12, .5, .03); I.fill_line(c, I.C("0d0d10"), .02)   # black belt wrap
    I.ell(c, bx, byy + .14, .10, .07); I.fill_line(c, I.C("0d0d10"), .02)
    for dx in (-.06, .07):
        c.new_path(); c.move_to(bx + dx, byy + .18); c.line_to(bx + dx * 2.2, byy + .62)
        c.set_source_rgb(*I.C("0d0d10")); c.set_line_width(.07); c.stroke()


def back_view(c, ch, p):
    """Seen from behind (ifnlib has no back view): repaint the head ball over the face, hair from behind, hide the
    drawstrings + pocket, hood lying on the back. Head-unit frame."""
    cx, top, by, bot, hw = _torso_units(p)
    c.new_path(); c.rectangle(cx - hw * .80, top + .02, hw * 1.60, bot - top - .28)
    c.set_source_rgb(*ch.top); c.fill()
    for k in (.35, .62):                                     # back seams / shading
        c.new_path(); c.move_to(cx - hw * .7, top + k * 2.2); c.line_to(cx + hw * .7, top + k * 2.2)
        c.set_source_rgba(*I.dark(ch.top, .25), .25); c.set_line_width(.03); c.stroke()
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
    elif k == "cap":
        c.new_path(); c.arc(0, -.1, .98, math.pi * 1.05, math.pi * 1.95); c.close_path(); I.fill_line(c, col, .03)
    # hood lying on the back, over the neck
    I.ell(c, cx, 1.10, .78, .30); I.fill_line(c, I.dark(ch.top, .10), .03, I.dark(ch.top, .40))
    I.ell(c, cx, 1.04, .52, .14); c.set_source_rgba(*I.dark(ch.top, .35), .6); c.fill()


def _jun_f(p):
    yaw = p.get("face_yaw", p.get("motion_yaw"))
    return I.clamp(math.sin(yaw) * 1.28, -1.23, 1.23) if yaw is not None else I.clamp(p.get("face", 0.), -1, 1)


JUN_WHITE = I.C("f4f1ea")


def _white_tuft(c, circ, lw=.035):
    """fluffy white mass (merged circles, one grey outline, soft curl strokes) — head units"""
    def build():
        c.new_path()
        for x0, y0, r0 in circ:
            c.new_sub_path(); c.arc(x0, y0, r0, 0, math.tau)
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    build(); c.set_source_rgb(*I.C("8f8a84")); c.set_line_width(2 * lw); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke_preserve(); c.fill()
    build(); c.set_source_rgb(*JUN_WHITE); c.fill()
    for i, (x0, y0, r0) in enumerate(circ):
        a = 2.2 + (i * 1.7) % 1.6
        c.new_path(); c.arc(x0, y0 + r0 * .1, r0 * .55, a, a + 2.4)
        c.set_source_rgba(*I.C("b9b3aa"), .8); c.set_line_width(lw * .8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def lerp_(a, b, u):
    return a + (b - a) * u


def jun_face(c, p):
    """head overlay (head units, centre 0,0, R = 1): white bushy brows above the eyes, swept up and out (v3), a small white
    curly beard under the mouth (follows the face turn), white side tufts above the ears; the top stays bald."""
    f = _jun_f(p)
    emo = p.get("emo", "neutral")
    lift = .10 if emo == "shock" else 0.
    # side tufts — v4 E9 (owner: puffs ON the face disc at eye level read as hair in front of his eyes): now BEHIND
    # the head (clipped to outside the ball silhouette) and BELOW the eye line (eye bottom ≈ .18), at the ears
    c.save()
    c.new_path(); c.rectangle(-3, -3, 6, 6); c.arc_negative(0, 0, .985, math.tau, 0); c.clip()   # outside the ball only
    for side in (-1, 1):                                    # (the face-side one hides behind the head)
        if side * f > .55:
            continue
        x0 = side * (.93 + .05 * max(0., -side * f)) - f * .06
        _white_tuft(c, [(x0, .30, .17), (x0 + side * .03, .47, .15), (x0 - side * .02, .16, .12)])
    c.restore()
    for side in (-1, 1):                                    # bushy brows — v3 E3: ABOVE the eyes, swept up + out
        ang = f * .93 + side * .35
        if abs(ang) >= math.pi / 2 - .05:
            continue
        ex = math.sin(ang) * .95; ey = -.093 + abs(f) * .042
        rx = .24 * math.cos(ang)
        ry = (.336 if emo == "shock" else .274) * (1 - .11 * abs(ang))   # = ifnlib eye height
        by = ey - ry - .155 - lift                          # lowest tuft bottom stays ~.06 above the eye top
        tilt = {"sad": -.04, "angry": .05}.get(emo, 0.) * side
        if math.cos(ang) < .32:                             # far brow on the silhouette: hidden (would read as a horn)
            continue
        k_ = min(1., math.cos(ang) / .8)                    # the rise shrinks as the brow turns away
        pts = [(ex - side * rx * .45, by + tilt), (ex + side * rx * .15, by - .035 * k_), (ex + side * rx * .75, by - (.09 + tilt * .5) * k_),
               (ex + side * rx * 1.3, by - (.16 + tilt) * k_), (ex + side * rx * 1.8, by - (.25 + tilt) * k_)]   # up and OUT
        dense = [(lerp_(pts[i][0], pts[i + 1][0], u), lerp_(pts[i][1], pts[i + 1][1], u))
                 for i in range(len(pts) - 1) for u in (0, .5)] + [pts[-1]]
        _white_tuft(c, [(x, y, .108 - .005 * i) for i, (x, y) in enumerate(dense)]
                    + [(x, y - .055, .075) for x, y in dense[1:6]], .03)
    bx = math.sin(f * 1.11) * .85                           # under the mouth, follows the face
    circ = []
    for j, (y, w, r) in enumerate(((.66, .34, .15), (.85, .27, .145), (1.03, .17, .13), (1.19, .0, .115))):
        n = 1 if w == 0 else 3
        for i in range(n):
            u = 0 if n == 1 else (i / (n - 1) * 2 - 1)
            circ.append((bx + u * w, y + .02 * (i % 2), r))
    _white_tuft(c, circ)


def jun_back(c, p):
    """back view: a band of white tufts round the back of the bald head, above the collar"""
    _white_tuft(c, [(u * .80, .05 + .12 * abs(u) ** 2, .20) for u in (-1, -.66, -.33, 0, .33, .66, 1)]
                + [(u * .62, .26, .17) for u in (-1, -.5, 0, .5, 1)])


STAFF_LEN = 1.18                                            # × Jun's height: taller than him


def staff(c, a, b, Hs):
    """wooden staff from the bottom a to the top b (world): brown shaft with grain + knots, gnarled round top,
    dark iron foot ring"""
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); L = math.hypot(b[0] - a[0], b[1] - a[1])
    w = .024 * Hs
    c.save(); c.translate(*a); c.rotate(ang)
    c.new_path(); c.move_to(0, -w * .45); c.line_to(L, -w * .55); c.line_to(L, w * .55); c.line_to(0, w * .45); c.close_path()
    g = cairo.LinearGradient(0, -w * .6, 0, w * .6)
    g.add_color_stop_rgb(0, *I.C("b08458")); g.add_color_stop_rgb(.45, *I.C("8a6238")); g.add_color_stop_rgb(1, *I.C("5e4026"))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*I.C("3a2616")); c.set_line_width(.004 * Hs); c.stroke()
    for k in (.22, .47, .71):                                # knots
        I.ell(c, L * k, w * .08, w * .32, w * .22); c.set_source_rgb(*I.C("5a3c22")); c.fill()
    c.new_path(); c.move_to(L * .05, -w * .12); c.line_to(L * .95, -w * .18)
    c.set_source_rgba(*I.C("d2a878"), .55); c.set_line_width(.003 * Hs); c.stroke()
    I.ell(c, L + w * .25, 0, w * .95, w * .8); I.fill_line(c, I.C("8a6238"), .004 * Hs, I.C("3a2616"))   # gnarled top
    I.ell(c, L + w * .05, -w * .3, w * .4, w * .25); c.set_source_rgba(*I.C("c79a68"), .7); c.fill()
    I.rrect(c, 0, -w * .55, w * 1.1, w * 1.1, w * .2); I.fill_line(c, I.C("4a4550"), .003 * Hs, I.C("1e1b22"))
    c.restore()


def staff_line(rig, sp, Hs, floor_y):
    """world (bottom, top) of the staff for pose key staff = {hand, ang, grip, hand2}: grip None = leaning, the foot
    rests on the floor and the shaft passes through the hand at angle ang (rad from vertical, + = top to the
    right); grip k = the hand holds the shaft at fraction k from the foot; hand2 = second hand also on the shaft
    (the shaft then runs through both real hands)."""
    h1 = rig["hands"][sp.get("hand", "r")]
    L = STAFF_LEN * Hs
    if sp.get("foot") is not None:                          # explicit foot point (world): shaft foot → hand
        fx, fy = sp["foot"]; dx, dy = h1[0] - fx, h1[1] - fy; d = math.hypot(dx, dy) or 1.
        bot = (fx, fy); top = (fx + dx / d * L, fy + dy / d * L)
        return bot, top
    if sp.get("hand2") and sp["hand2"] in rig["hands"]:
        h2 = rig["hands"][sp["hand2"]]
        dx, dy = h2[0] - h1[0], h2[1] - h1[1]; d = math.hypot(dx, dy) or 1.
        ux, uy = dx / d, dy / d
        if uy > 0 or (abs(uy) < 1e-6 and sp.get("ang", 0) < 0): ux, uy = -ux, -uy   # unit vector toward the top
    else:
        a = sp.get("ang", .12); ux, uy = math.sin(a), -math.cos(a)
    k = sp.get("grip")
    if k is None:                                           # foot on the floor through the hand
        down = max((floor_y - h1[1]) / max(-uy, .2), .05 * Hs)
        bot = (h1[0] - ux * down, h1[1] - uy * down)
        top = (bot[0] + ux * L, bot[1] + uy * L)
    else:
        bot = (h1[0] - ux * k * L, h1[1] - uy * k * L); top = (bot[0] + ux * L, bot[1] + uy * L)
    return bot, top


def grip_hand(c, ch, pt, Hs, ang):
    """mitten redrawn over the shaft so the staff runs THROUGH the fist; one finger line across it"""
    c.save(); c.translate(*pt); c.rotate(ang)
    I.glossy_ball(c, 0, 0, .037 * Hs, ch.head, rim=False)
    c.new_path(); c.arc(0, 0, .024 * Hs, math.pi * .15, math.pi * .85)
    c.set_source_rgba(*I.C("4a4552"), .9); c.set_line_width(.0035 * Hs); c.stroke()
    c.restore()


# ------------------------------------------------------------------ props on bodies
def bracelet(c, el, wr, Hs, bead="R", faded=False):
    """Red string bracelet across the wrist (el → wr = forearm), one white bead with a letter."""
    ux, uy = wr[0] - el[0], wr[1] - el[1]
    ul = math.hypot(ux, uy) or 1
    ux, uy = ux / ul, uy / ul
    px, py = -uy, ux
    cx_, cy_ = wr[0] - ux * .012 * Hs, wr[1] - uy * .012 * Hs
    col = I.C("b8766e") if faded else I.C("d7263d")
    hw = .021 * Hs
    c.new_path(); c.move_to(cx_ - px * hw, cy_ - py * hw); c.line_to(cx_ + px * hw, cy_ + py * hw)
    c.set_source_rgb(*I.dark(col, .45)); c.set_line_width(max(1., .0085 * Hs)); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.stroke()
    c.new_path(); c.move_to(cx_ - px * hw, cy_ - py * hw); c.line_to(cx_ + px * hw, cy_ + py * hw)
    c.set_source_rgb(*col); c.set_line_width(max(.7, .0055 * Hs)); c.stroke()
    if bead:
        r = .0095 * Hs
        I.ell(c, cx_ + px * hw * .15, cy_ + py * hw * .15, r, r)
        I.fill_line(c, I.C("d9d2c4") if faded else I.C("fbf6ee"), max(.6, .002 * Hs), I.C("6b5a4a"))


def broom(c, hand, Hs, floor_y, ang=.18):
    """Hana's straw broom: the handle passes through the gripping hand at angle `ang` (rad from vertical, + = top
    leans right); the bristle tips rest on floor_y. hand = world point of the grip."""
    ux, uy = math.sin(ang), -math.cos(ang)                  # up along the handle
    bh = .20 * Hs                                           # bristle length along the handle
    down = max((floor_y - hand[1]) / max(-uy, .2) - bh, .05 * Hs)   # grip → bristle top along the handle
    bot = (hand[0] - ux * down, hand[1] - uy * down)
    top = (hand[0] + ux * .30 * Hs, hand[1] + uy * .30 * Hs)
    c.new_path(); c.move_to(*top); c.line_to(*bot)
    c.set_source_rgb(*I.C("6b4a2e")); c.set_line_width(.022 * Hs); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.move_to(*top); c.line_to(*bot)
    c.set_source_rgb(*I.C("9a7048")); c.set_line_width(.011 * Hs); c.stroke()
    c.save(); c.translate(*bot); c.rotate(ang)
    w, h = .085 * Hs, bh
    c.new_path(); c.move_to(-w * .35, -h * .1); c.line_to(w * .35, -h * .1); c.line_to(w, h); c.line_to(-w, h); c.close_path()
    I.fill_line(c, I.C("d9b56c"), .004 * Hs, I.C("8a6a2e"))
    for i in range(9):
        u = -1 + i / 4
        c.new_path(); c.move_to(u * w * .3, 0); c.line_to(u * w * .95, h * .97)
        c.set_source_rgba(*I.C("a8853e"), .8); c.set_line_width(.0025 * Hs); c.stroke()
    I.rrect(c, -w * .42, -h * .14, w * .84, h * .12, .01 * Hs); I.fill_line(c, I.C("c4373f"), .003 * Hs, I.C("6e1c22"))
    c.restore()


# ------------------------------------------------------------------ drawing
def _ben_mq(c, ch, x, floor, Heff, p, t, stage, outfit, view):
    """Draw Ben through motionqa's draw_char recorder when QA is running (records head/hands/ankles/arms/travel),
    else directly. Film frames are identical either way."""
    def body(c_, ch_, x_, y_, Hs_, p_=None, t_=0., *a, **kw):
        rig = BB.draw_ben(c_, x_, y_, Hs_ / BB.S[stage]["tall"], p_, stage, outfit, t_, view)
        MQ = sys.modules.get("motionqa")
        if MQ is not None and getattr(MQ, "_rec", None) is not None and MQ._stack:
            dev = c_.user_to_device
            for sh, el, wr, front in rig["arms"]:
                MQ._stack[-1].append((dev(*sh), dev(*el), dev(*wr), front))
        return rig
    MQ = sys.modules.get("motionqa")
    if MQ is not None and getattr(MQ, "_rec", None) is not None and "draw_char" in MQ._orig:
        saved = MQ._orig["draw_char"]
        MQ._orig["draw_char"] = body
        try:
            return MQ._draw_char(c, ch, x, floor, Heff, p, t)
        finally:
            MQ._orig["draw_char"] = saved
    return body(c, ch, x, floor, Heff, p, t)


def draw(c, who, x, floor, pose=None, t=0., scale=1., stage=1, outfit="hoodie", view="front", bracelet_on=None,
         ch=None):
    """Draw at floor point (x, floor); returns the rig dict for rigs[who].
    bracelet_on: None = story default (BEN 'R', ROSIE 'B', HANA faded), False = none, or a bead letter."""
    p = dict(pose or {})
    stage = int(I.clamp(stage, 1, 5))
    if who == "HANA":                                      # v2: Master Jun replaces Hana (old calls draw Jun)
        who = "JUN"
    if who == "JUN":
        if p.get("broom") and "staff" not in p:
            p["staff"] = {"hand": p["broom"] if p["broom"] in ("l", "r") else "r", "ang": p.get("broom_ang", .18)}
    p.pop("broom", None)
    sp = p.get("staff")
    if who == "JUN" and sp and sp.get("grip") is None:      # leaning on the staff: the hand holds it at chest height
        if p.get("motion_yaw") is None:                     # (ifnlib reach needs a motion pose)
            p["motion_yaw"] = math.asin(I.clamp(p.get("face", 0.), -.95, .95)); p["face"] = None
            p.pop("face")
        lab = sp.get("hand", "r")
        if lab not in p.get("reach", {}):
            sd = 1 if lab == "r" else -1
            p.setdefault("reach", {})[lab] = (sd * .21 + p.get("root_x", 0.), -.60 + p.get("root_y", 0.))
    if view == "back":
        p["_mq_back"] = True                               # motionqa: no facing-based elbow rules from behind
    if who == "BEN":
        Heff = height("BEN", stage, scale)
        rig = _ben_mq(c, ch or (BEN_ROBE if outfit == "robe" else CAST["BEN"]), x, floor, Heff, p, t, stage, outfit,
                      view)
        rig["h"] = Heff
        bead = "R" if bracelet_on is None else bracelet_on
        if bead and view != "back":
            sh, el, wr, front = rig["arms"][0]                # left wrist (Rosie tied it there), if not behind
            if front:
                bracelet(c, el, wr, Heff, bead)
        return rig
    h = HEIGHT.get(who, M(1.72)) * scale
    chr_ = ch or CAST.get(who) or extra(0)
    over = []
    if who == "LEO":
        over = [lambda cc: wrap_top(cc, chr_, p, I.C("16161a"), lapel=I.C("e6e3db")), lambda cc: leo_hair(cc, p)]
    elif who == "HANA_V1":                                # (unused since v2)
        over = [lambda cc: wrap_top(cc, chr_, p, I.C("c9a86a"), lapel=I.C("6a5060"))]
    elif who == "JUN":
        over = [lambda cc: wrap_top(cc, chr_, p, I.C("4e3626"), lapel=I.C("d8c7a5")), lambda cc: jun_face(cc, p)]
    elif who == "ANCHOR" and ch is None:
        over = [lambda cc: anchor_suit(cc, chr_, p), lambda cc: anchor_hair(cc, p)]
    elif who == "MAYA" and view != "back":
        over = [lambda cc: maya_bag(cc, p)]
    if view == "back":
        over = [lambda cc: back_view(cc, chr_, p)] + ([lambda cc: jun_back(cc, p)] if who == "JUN" else [])
        p["face"] = 0.
    if over:
        if "head_overlay" in p:
            over.append(p["head_overlay"])

        def overlay(cc):                                    # head-unit frame; belts/straps sit below the head
            for fn in over:
                cc.save(); fn(cc); cc.restore()
        p["head_overlay"] = overlay
    sleeves = []
    want = ((who in ("ROSIE", "HANA", "JUN") and bracelet_on is not False) or bool(bracelet_on)) and view != "back"
    if want:
        orig = I._sleeve

        def rec(c_, ch_, sh, el, wr, Hs_, lw, front):
            sleeves.append((c_.user_to_device(*el), c_.user_to_device(*wr), front))
            return orig(c_, ch_, sh, el, wr, Hs_, lw, front)
        I._sleeve = rec
    no_shadow = p.pop("no_shadow", False)
    if no_shadow:                                           # ifnlib always paints a contact shadow: clip it out
        c.save()
        c.new_path(); c.rectangle(x - 50 * h, floor - 50 * h, 100 * h, 100 * h)
        c.rectangle(x - .23 * h, floor - .036 * h, .46 * h, .09 * h)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    try:
        rig = I.draw_char(c, chr_, x, floor, h, p, t)
    finally:
        if no_shadow:
            c.restore()
        if want:
            I._sleeve = orig
    rig["h"] = h
    if want and sleeves:
        near = [s for s in sleeves if s[2]]
        if near:
            el, wr, _ = near[0]
            el = c.device_to_user(*el); wr = c.device_to_user(*wr)
            bead = {"ROSIE": "B", "HANA": "H", "JUN": "J"}.get(who, "R") if bracelet_on in (None, True) else bracelet_on
            bracelet(c, el, wr, h, bead, faded=who in ("HANA", "JUN"))
    sp = p.get("staff")
    if who == "JUN" and sp and sp.get("hand", "r") in rig["hands"]:
        bot, top = staff_line(rig, sp, h, floor if sp.get("floor") is None else sp["floor"])
        staff(c, bot, top, h)
        ang = math.atan2(top[1] - bot[1], top[0] - bot[0]) + math.pi / 2
        for lab in {sp.get("hand", "r"), sp.get("hand2")} - {None}:
            if lab in rig["hands"]:
                grip_hand(c, chr_, rig["hands"][lab], h, ang)
        rig["staff"] = (bot, top)
    return rig
