"""IFN-style 2D library (story-longform skill, studied from IFNation 2026-12-08).
Measured reference (refs_watch/ifnation/meas, MOTION_STUDY_eLr.md, VISUAL_STUDY_2videos.md):
  head diameter .30 H, hoodie .34 H, legs to the ankle, sneakers .05 H; glossy black ball head with grey rim ring and an oval
  specular; white eyes/brows/smile drawn ON the black ball; hoodie with hood collar, drawstrings, kangaroo pocket,
  shaded sleeves with glossy mitten hands; navy tube legs; chunky white sneakers. Every shape has a thin outline
  in a darker tone of its own colour.
World units = px of a 1920x1080 frame. draw_char(c, ch, x, y_feet, H, pose)."""
import cairo, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

W, H = 1920, 1080
FONT = "Nunito Heavy"   # static wght-900 instance made from Nunito[wght].ttf (~/.local/share/fonts)


def C(h, a=None):
    h = h.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (r, g, b) if a is None else (r, g, b, a)


def mix(a, b, t): return tuple(a[i] * (1 - t) + b[i] * t for i in range(3))
def dark(col, t=.25): return mix(col, (0, 0, 0), t)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)


def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def fill_line(c, col, lw, line_col=None, a=1.):
    c.set_source_rgba(*col[:3], a); c.fill_preserve()
    c.set_source_rgba(*(line_col or dark(col, .35))[:3], a); c.set_line_width(lw); c.stroke()


def ell(c, x, y, rx, ry, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(rx, .01), max(ry, .01)); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()


def tube(c, p0, p1, w, col, lw):
    """limb segment with rounded ends and an outline"""
    c.new_path(); c.move_to(*p0); c.line_to(*p1); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(*dark(col, .35)); c.set_line_width(w + 2 * lw); c.stroke()
    c.new_path(); c.move_to(*p0); c.line_to(*p1); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()


def glossy_ball(c, x, y, r, base=(.105, .094, .125), rim=True, shine_dir=1, lw=None):
    """black ball with radial shading, grey outline ring and an oval specular (head and hands)"""
    g = cairo.RadialGradient(x - .34 * r, y - .42 * r, 0, x, y, r)
    g.add_color_stop_rgb(0, *mix(base, (1, 1, 1), .16))
    g.add_color_stop_rgb(.57, *base)
    g.add_color_stop_rgb(1, *dark(base, .34))
    ell(c, x, y, r, r)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*dark(base, .56)); c.set_line_width((lw or r * .035) if rim else r * .08); c.stroke()
    if rim:
        edge = cairo.LinearGradient(x - r, y - r, x + r, y + r)
        edge.add_color_stop_rgba(0, .74, .68, .60, .86)
        edge.add_color_stop_rgba(1, .59, .56, .63, .20)
        ell(c, x, y, r * .978, r * .978)
        c.set_source(edge); c.set_line_width(r * .028); c.stroke()
    sx, sy = x + .46 * r * shine_dir, y - .56 * r
    c.save(); c.translate(sx, sy); c.rotate(.55 * shine_dir); c.scale(.23 * r, .13 * r)
    shine = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    shine.add_color_stop_rgba(0, 1, 1, 1, .68)
    shine.add_color_stop_rgba(1, 1, 1, 1, 0)
    ell(c, 0, 0, 1, 1); c.set_source(shine); c.fill()
    ell(c, 0, 0, .36, .35); c.set_source_rgba(1, 1, 1, .82); c.fill()
    c.restore()


class Ch:
    def __init__(s, name, top, pants="2b2b41", shoes="ece9ea", hair=None, hair_col="5a3a24", head="1b1820", kind="kid",
                 laces=None, extra=None):
        s.name, s.top, s.pants, s.shoes = name, C(top), C(pants), C(shoes)
        s.hair, s.hair_col, s.head, s.kind = hair, C(hair_col), C(head), kind
        s.laces = C(laces) if laces else None
        s.extra = extra or {}


def _hair(c, ch, hx, hy, R, f, front):
    """hair/hat shapes sit ON the ball (bun, buns, curly, beanie, cap, braids); front=False draws the parts behind the head"""
    k = ch.hair; col = ch.hair_col; lw = R * .03
    if not k: return
    if k == "beanie" and front:
        c.new_path(); c.arc(hx, hy - .05 * R, R * 1.0, math.pi * 1.05, math.pi * 1.95); c.close_path(); fill_line(c, col, lw)
        rrect(c, hx - R * .98, hy - .32 * R, R * 1.96, R * .22, R * .1); fill_line(c, dark(col, .1), lw)
    if k == "cap" and front:
        c.new_path(); c.arc(hx, hy - .1 * R, R * .98, math.pi * 1.08, math.pi * 1.92); c.close_path(); fill_line(c, col, lw)
        ell(c, hx + f * R * .75, hy - .32 * R, R * .55, R * .12, .1 * f); fill_line(c, dark(col, .1), lw)
    if k in ("bun", "buns") and not front:
        pts = [(0, -1.08)] if k == "bun" else [(-.62, -.86), (.62, -.86)]
        for px, py in pts:
            c.new_path(); c.arc(hx + px * R, hy + py * R, R * (.32 if k == "bun" else .26), 0, 7); fill_line(c, col, lw)
    if k in ("bun", "buns", "long") and front:
        c.new_path(); c.arc(hx, hy, R * 1.0, math.pi * 1.1, math.pi * 1.9); c.arc_negative(hx, hy + .05 * R, R * .9, math.pi * 1.85, math.pi * 1.15)
        c.close_path(); fill_line(c, col, lw)
    if k == "long" and not front:
        rrect(c, hx - R * 1.05, hy - R * .2, R * 2.1, R * 1.75, R * .5); fill_line(c, col, lw)
    if k == "curly" and front:
        for i in range(9):
            a = math.pi * (1.08 + .84 * i / 8); c.new_path(); c.arc(hx + math.cos(a) * R * .92, hy + math.sin(a) * R * .92, R * .2, 0, 7); fill_line(c, col, lw * .7)
    if k == "braids" and not front:
        for sgn in (-1, 1):
            for j in range(4):
                c.new_path(); c.arc(hx + sgn * R * 1.02, hy + R * (-.1 + j * .28), R * .14, 0, 7); fill_line(c, col, lw * .7)


LAST_EYES = []                                     # filled by _face: (side, x, y, rx) device px per open eye


def eye_geom(p):
    """The eyes exactly as _face draws them (head units, centre 0,0, R = 1): (visibility, [(side, ex, ey, rx, ry, tilt)])
    for the visible eyes. Use it for any overlay that must sit ON an eye (lids, glints, tears): ninjavalley v4 E10 —
    Ben's half-lids used p['face'] while _face turns the eyes by face_yaw/motion_yaw (sin·1.28), so the lids slid
    beside the eyes on every turned head."""
    f = clamp(p.get("face", 0.), -1., 1.)
    emo = {"scared": "shock"}.get(p.get("emo", "neutral"), p.get("emo", "neutral"))
    yaw = p.get("face_yaw", p.get("motion_yaw"))
    vis = 1.
    if yaw is not None:
        f = clamp(math.sin(yaw) * 1.28, -1.23, 1.23)
        vis = ease((math.pi * .68 - abs(yaw)) / .4)
    out = []
    for side in (-1, 1):
        angle = f * .93 + side * .35
        if yaw is not None and abs(angle) >= math.pi / 2:
            continue
        ex, ey = math.sin(angle) * .95, -.093 + abs(f) * .042
        rx = .240 * math.cos(angle)
        ry = (.336 if emo == "shock" else .274) * (1 - .11 * abs(angle))
        out.append((side, ex, ey, rx, ry, -.07 * side))
    return vis, out


def _face(c, ch, hx, hy, R, p, t):
    """Project the white facial features around the curved head."""
    f = clamp(p.get("face", 0.), -1., 1.)
    emo = p.get("emo", "neutral")
    extra = emo                                    # money film: blush / laughcry / scared / shame map onto a base emotion
    emo = {"blush": "smile", "laughcry": "laugh", "scared": "shock", "shame": "sad"}.get(emo, emo)
    mo = clamp(p.get("mouth", 0.))
    laughing = emo == "laugh" or (emo == "happy" and mo > 0)
    look_x, look_y = (clamp(v, -1., 1.) for v in p.get("look", (f * .4, 0)))
    openness = 1 - clamp(p.get("blink", 0.))
    c.save(); c.translate(hx, hy); c.scale(R, R)
    ell(c, 0, 0, .97, .97); c.clip()
    LAST_EYES.clear()                              # v4 E10: drawn eye centres (device px) for overlay QA (LID_OFFSET)

    def line(start, controls, width=.041):
        c.new_path(); c.move_to(*start); c.curve_to(*controls)
        c.set_source_rgb(*C("fff9ff")); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_width(width); c.stroke()

    yaw = p.get("face_yaw", p.get("motion_yaw"))
    if yaw is not None:
        f = clamp(math.sin(yaw) * 1.28, -1.23, 1.23)
        visibility = ease((math.pi * .68 - abs(yaw)) / .4)
        c.push_group()

    for side in (-1, 1):
        # The eye on the silhouette recedes while the near eye stays readable.
        angle = f * .93 + side * .35
        ex, ey = math.sin(angle) * .95, -.093 + abs(f) * .042
        if yaw is not None and abs(angle) >= math.pi / 2:
            continue
        rx = .240 * math.cos(angle)
        ry = (.336 if emo == "shock" else .274) * (1 - .11 * abs(angle))
        cheek_x, cheek_y = ex + side * rx * .42, ey + .32
        bk = 1.45 if extra == "blush" else 1.
        c.save(); c.translate(cheek_x, cheek_y); c.scale(rx * .83 * bk, .104 * bk)
        blush = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
        blush.add_color_stop_rgba(0, .95, .42, .56, .85 if extra == "blush" else .40)
        blush.add_color_stop_rgba(1, .95, .42, .56, 0)
        ell(c, 0, 0, 1, 1); c.set_source(blush); c.fill(); c.restore()

        brow = ey - ry - (.115 if emo == "shock" else .075)
        tilt = {"sad": -.31, "cry": -.43, "angry": .46}.get(emo, -.07) * side   # mirrored (was unmirrored → sceptical look)
        if extra in ("scared", "laughcry"):
            tilt = (-.40 if extra == "scared" else -.30) * side
        line((ex - rx * .54, brow + rx * tilt),
             (ex - rx * .25, brow - .038 + rx * tilt, ex + rx * .25,
              brow - .038 - rx * tilt, ex + rx * .54, brow - rx * tilt), .037)
        smiling_eyes = emo == "happy" or (yaw is not None and laughing) or extra == "laughcry"
        if openness < .15 or smiling_eyes:
            arch = -.105 if smiling_eyes else .045
            line((ex - rx * .8, ey), (ex - rx * .36, ey + arch, ex + rx * .36,
                                      ey + arch, ex + rx * .8, ey))
            if extra == "laughcry":                # happy tears squeezed out of the closed eyes
                for n in (0, 1):
                    ell(c, ex + side * (rx * .7 + n * .02), ey + .09 + n * .15,
                        .031 - n * .009, .07 - n * .02, -.2 * side)
                    c.set_source_rgba(.61, .82, .98, .9); c.fill()
            continue

        LAST_EYES.append((side, *c.user_to_device(ex, ey), abs(c.user_to_device_distance(rx, 0)[0]) + 1e-6))
        c.save()
        ell(c, ex, ey, rx, ry * openness, -.07 * side); c.clip()
        if emo in ("sad", "cry", "angry"):
            lid = ry * (.55 if emo == "angry" else .10)
            delta = (-side if emo == "angry" else side) * ry * .44
            c.new_path(); c.move_to(ex - rx * 1.4, ey - lid - delta)
            c.line_to(ex + rx * 1.4, ey - lid + delta)
            c.line_to(ex + rx * 1.4, ey + ry); c.line_to(ex - rx * 1.4, ey + ry)
            c.close_path(); c.clip()
        white = cairo.LinearGradient(0, ey - ry, 0, ey + ry)
        white.add_color_stop_rgb(0, *C("fffcff")); white.add_color_stop_rgb(1, *C("dcd4e7"))
        c.set_source(white); c.paint()
        pupil = (.40 if extra == "scared" else .51) if emo == "shock" else .72
        px = ex + look_x * rx * .31
        gaze_y = .52 if p.get("hold") == "phone" else .29
        py = ey + (look_y * gaze_y + (.28 if emo in ("sad", "cry") else -.12)) * ry * openness
        pr = rx * pupil
        ell(c, px, py, pr, ry * pupil * .79 * openness); c.set_source_rgb(*C("17131e")); c.fill()
        ell(c, px + pr * .37, py - pr * .47, pr * .31, pr * .29)
        c.set_source_rgb(1, 1, 1); c.fill()
        c.restore()
        if emo == "cry" and yaw is not None:
            tear = ey + .72 * ry
            end = min(.72, tear + .33 + .039 * math.sin(math.tau * (2.2 * t + side * .17)))
            c.move_to(ex + .013 * side, tear)
            c.curve_to(ex + .04 * side, tear + .10, ex + .025 * side, end - .06, ex + .06 * side, end)
            c.set_source_rgba(.49, .76, .99, .90)
            c.set_line_width(.043); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        elif emo == "cry":
            for n in (0, 1):
                ell(c, ex + side * n * .022, ey + ry + .07 + n * .16,
                    .029 - n * .009, .075 - n * .021, -.16 * side)
                c.set_source_rgba(.61, .82, .98, .84); c.fill()

    mx, my = math.sin(f * 1.11) * .85, .46
    squash = 1 - .32 * abs(f)
    if laughing:
        c.save(); c.translate(mx, my); c.rotate(f * -.13); c.scale(squash, 1)
        width = .29
        depth = .18 + .105 * (mo if emo == "happy" else max(mo, .7))
        c.new_path(); c.move_to(-width, -.045)
        c.curve_to(-width * .4, -.006, width * .48, -.005, width, -.063)
        c.curve_to(width * .79, depth, -width * .63, depth, -width, -.045)
        c.close_path(); c.clip()
        c.set_source_rgb(*C("591c31")); c.paint()
        c.move_to(-width, -.066)
        c.curve_to(-width * .35, .067, width * .50, .045, width, -.021)
        c.line_to(width, -.10); c.line_to(-width, -.10); c.close_path()
        c.set_source_rgb(*C("fff8f7")); c.fill()
        ell(c, .022, depth * .65, .137, .058, -.08)
        c.set_source_rgb(*C("e87a91")); c.fill(); c.restore()
    elif mo > .05 or emo in ("shock", "cry"):
        width = (.082 + .041 * mo) if emo != "cry" else .166
        height = .065 + .103 * mo
        if emo in ("shock", "cry"):
            height = max(height, .104 if emo == "shock" else .144)
        ell(c, mx, my, width * squash, height, f * .19)
        mouth = cairo.LinearGradient(0, my - height, 0, my + height)
        mouth.add_color_stop_rgb(0, *C("70283c")); mouth.add_color_stop_rgb(1, *C("bc425a"))
        c.set_source(mouth); c.fill()
    else:
        width = {"smile": .24, "happy": .25, "neutral": .14, "sad": .15, "angry": .14}.get(emo, .14) * squash
        bend = {"smile": .17, "happy": .19, "neutral": .024, "sad": -.115, "angry": -.065}.get(emo, .075)
        line((mx - width, my), (mx - width * .37, my + bend, mx + width * .43,
                                 my + bend, mx + width, my - f * (.022 if emo == "neutral" else .065)), .036)
    if yaw is not None:
        c.pop_group_to_source(); c.paint_with_alpha(visibility)
    c.restore()


# Elbow limit hook (ninjavalley v2, owner 2026-12-18 "arms fold backward"): None = old behaviour (other films
# unchanged). A film sets ELBOW_FIX = fn(shoulder, elbow, wrist, f, keep_hand, side) -> (elbow, wrist); draw_char
# passes the BODY facing (0 for a front body that only turns its face).
ELBOW_FIX = None
_CUR_F = 0.
_CUR_X = 0.


def _arm(c, ch, sh, ang, Hs, lw, front):
    """sleeve tube from the shoulder; ang = (upper, lower) radians from straight down (+ = toward screen right)"""
    up, lo = ang; L1, L2 = .16 * Hs, .15 * Hs
    el = (sh[0] + math.sin(up) * L1, sh[1] + math.cos(up) * L1)
    wr = (el[0] + math.sin(up + lo) * L2, el[1] + math.cos(up + lo) * L2)
    if ELBOW_FIX is not None:                          # opt-in per film (ninjavalley v2): no impossible elbows
        el, wr = ELBOW_FIX(sh, el, wr, _CUR_F, False, 1 if sh[0] >= _CUR_X else -1)
        up = math.atan2(el[0] - sh[0], el[1] - sh[1]); lo = math.atan2(wr[0] - el[0], wr[1] - el[1]) - up
    _sleeve(c, ch, sh, el, wr, Hs, lw, front)
    _mitten(c, ch, wr[0] + math.sin(up + lo) * .009 * Hs,
            wr[1] + math.cos(up + lo) * .009 * Hs, Hs, -(up + lo))
    return wr


def _seam(c, start, end, col, width):
    c.new_path(); c.move_to(*start); c.line_to(*end)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.set_line_width(width); c.stroke()


def _sleeve(c, ch, sh, el, wr, Hs, lw, front):
    col = ch.top if front else dark(ch.top, .13)
    upper_width, lower_width = .075 * Hs, .061 * Hs
    left = min(sh[0], el[0], wr[0]) - upper_width / 2
    right = max(sh[0], el[0], wr[0]) + upper_width / 2
    shade = cairo.LinearGradient(left, 0, right, 0)
    shade.add_color_stop_rgb(0, *mix(col, (1, 1, 1), .14))
    shade.add_color_stop_rgb(.42, *col); shade.add_color_stop_rgb(1, *dark(col, .22))

    c.set_line_cap(cairo.LINE_CAP_ROUND)
    # Draw both outlines first so the bent sleeve has one continuous fill.
    for source, border in ((None, 2 * lw), (shade, 0)):
        if source is None:
            c.set_source_rgb(*dark(col, .56))
        else:
            c.set_source(source)
        for start, end, width in ((sh, el, upper_width), (el, wr, lower_width)):
            c.new_path(); c.move_to(*start); c.line_to(*end)
            c.set_line_width(width + border); c.stroke()
    angle = math.atan2(wr[1] - el[1], wr[0] - el[0])
    cuff = (wr[0] - math.cos(angle) * .012 * Hs, wr[1] - math.sin(angle) * .012 * Hs)
    ell(c, *cuff, .031 * Hs, .019 * Hs, angle + math.pi / 2)
    fill_line(c, dark(col, .27), lw * .73, dark(col, .57))


def _mitten(c, ch, x, y, Hs, angle, grip=False):
    c.save(); c.translate(x, y); c.rotate(angle); c.scale(1, .84 if grip else .94)
    glossy_ball(c, 0, 0, Hs * (.036 if grip else .035), ch.head, rim=False)
    c.restore()


def _carry_arm(c, ch, shoulder, contact, side, Hs, lw):
    # The upper arm drops beside the torso. Screen-space forearm length
    # comes from the grip position because the hand reaches forward in depth.
    elbow = (shoulder[0] - side * .006 * Hs, shoulder[1] + .187 * Hs)
    wrist = tuple(v + (e - v) * .13 for v, e in zip(contact, elbow))
    _sleeve(c, ch, shoulder, elbow, wrist, Hs, lw, True)


def _prop_shape(c, hold, x, y, h, turn, lw):
    """Draw in local coordinates where one unit is character height."""
    c.save(); c.translate(x, y); c.scale(h, h)
    w = lw / h
    if hold in ("phone", "phone_out"):
        phone_scale = .42 * .30 / .154
        c.scale(phone_scale, phone_scale)
        w /= phone_scale
        rrect(c, -.049, -.077, .098, .154, .014)
        fill_line(c, C("424557"), w, C("171721"))
        if hold == "phone":
            rrect(c, -.039, -.064, .036, .034, .007); fill_line(c, C("6a6c80"), w * .65)
            for cy in (-.055, -.040):
                ell(c, -.030, cy, .006, .006); fill_line(c, C("222436"), w * .48)
            ell(c, -.013, -.051, .004, .004); c.set_source_rgb(*C("e6cb9e")); c.fill()
        else:
            rrect(c, -.041, -.068, .082, .136, .010); fill_line(c, C("e0ebf0"), w * .5)
            _seam(c, (-.010, -.060), (.010, -.060), C("44495b"), w)
            for i, color in enumerate(("7b9cb5", "b9cbd8", "7b9cb5")):
                sy = -.039 + i * .032
                rrect(c, -.030 if i % 2 else -.019, sy, .049, .019, .006)
                c.set_source_rgb(*C(color)); c.fill()
    elif hold == "box":
        depth = .035 * turn
        def panel(points, col):
            c.new_path(); c.move_to(*points[0])
            for point in points[1:]:
                c.line_to(*point)
            c.close_path(); fill_line(c, C(col), w, C("795339"))
        edge = .123 * turn
        panel(((edge, -.081), (edge + depth, -.109), (edge + depth, .054), (edge, .081)), "a9774d")
        panel(((-.123, -.081), (-.123 + depth, -.109), (.123 + depth, -.109), (.123, -.081)), "dbaf7e")
        panel(((-.123, -.081), (.123, -.081), (.123, .081), (-.123, .081)), "c69463")
        rrect(c, -.019, -.079, .038, .055, .003); c.set_source_rgb(*C("ebc68e")); c.fill()
        _seam(c, (-.087, .049), (-.045, .049), C("a67b55"), w)
    elif hold == "cup":
        # The handle sits behind the cup's wall and shares its outline.
        ell(c, .063, -.006, .024, .030)
        c.set_source_rgb(*C("523f3b")); c.set_line_width(w * 3.6); c.stroke_preserve()
        c.set_source_rgb(*C("e5c4ab")); c.set_line_width(w * 2); c.stroke()
        c.new_path(); c.move_to(-.058, -.045); c.line_to(-.048, .044)
        c.curve_to(-.043, .066, .043, .066, .048, .044)
        c.line_to(.058, -.045); c.close_path(); fill_line(c, C("e5c4ab"), w, C("78584f"))
        ell(c, 0, -.045, .058, .017); fill_line(c, C("f4ddca"), w, C("78584f"))
        ell(c, 0, -.042, .044, .010); c.set_source_rgb(*C("725047")); c.fill()
    else:
        rrect(c, -.097, -.076, .194, .152, .009); fill_line(c, C("963f54"), w)
        rrect(c, -.089, -.071, .178, .132, .007); fill_line(c, C("f2dfc4"), w * .65)
        _seam(c, (0, -.066), (0, .061), C("b3907a"), w)
        for side in (-1, 1):
            for i in range(3):
                sy = -.041 + i * .027
                _seam(c, (side * .018, sy), (side * .072, sy - .004), C("cab49e"), w * .52)
    c.restore()


def _draw_hold(c, ch, hold, x, y, Hs, f, lw, shoulders):
    """Place grip centers in the same local space as the object and torso."""
    contacts = {
        "phone": (None, (.037, .046)),
        "phone_out": (None, (.038, .045)),
        "box": ((-.117, .096), (.117, .096)),
        "cup": (None, (.078, .019)),
        "book": ((-.082, .064), (.082, .064)),
    }[hold]
    hands = {}
    for label, side, shoulder, offset in zip(("l", "r"), (-1, 1), shoulders, contacts):
        if offset is not None:
            hand = (x + offset[0] * Hs, y + offset[1] * Hs)
            _carry_arm(c, ch, shoulder, hand, side, Hs, lw)
            hands[label] = hand
    _prop_shape(c, hold, x, y, Hs, -1 if f < 0 else 1, lw)
    # The palm is beyond the cuff, overlapping the prop edge. For the cup
    # the handle sits behind the palm and the wall remains visible.
    for label, hand in hands.items():
        side = -1 if label == "l" else 1
        _mitten(c, ch, *hand, Hs, side * .34, grip=True)
    return hands


def _leg(c, ch, hip, ang, Hs, lw, side, sit=False):
    """tube leg + sneaker; ang = (thigh, shin) radians from straight down; sit = front-view seated (thigh foreshortened)"""
    th, sh_ = ang; L1, L2 = (.035 if sit else .162) * Hs, .162 * Hs
    kn = (hip[0] + math.sin(th) * L1, hip[1] + math.cos(th) * L1)
    an = (kn[0] + math.sin(th + sh_) * L2, kn[1] + math.cos(th + sh_) * L2)
    return _leg_shape(c, ch, hip, kn, an, Hs, lw, side, sit)


def _leg_shape(c, ch, hip, kn, an, Hs, lw, side, sit=False, shade=0.):
    pants = dark(ch.pants, shade)
    shoes = dark(ch.shoes, shade)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path()
    c.move_to(*(kn if sit else hip)); c.line_to(*kn); c.line_to(*an)
    c.set_source_rgb(*dark(pants, .53)); c.set_line_width(.061 * Hs + 2 * lw); c.stroke_preserve()
    g = cairo.LinearGradient(min(hip[0], kn[0], an[0]) - .031 * Hs, 0,
                             max(hip[0], kn[0], an[0]) + .031 * Hs, 0)
    g.add_color_stop_rgb(0, *mix(pants, (1, 1, 1), .12))
    g.add_color_stop_rgb(.57, *pants); g.add_color_stop_rgb(1, *dark(pants, .27))
    c.set_source(g); c.set_line_width(.061 * Hs); c.stroke()
    if sit:                                            # thigh points at the camera: show it as a knee ellipse
        ell(c, kn[0], kn[1] - .01 * Hs, .04 * Hs, .036 * Hs); fill_line(c, mix(pants, (1, 1, 1), .06), lw)
    # sneaker: rounded slab, toe toward `side`
    sw, shh = .12 * Hs, .052 * Hs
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


LAP = {"la": (.0, .5), "ra": (.0, -.5)}              # seated hands resting in the lap


def draw_char(c, ch, x, y, Hs, p=None, t=0.):
    """Draw at floor point (x, y) with standing height Hs.

    A hold pose (phone, phone_out, box, cup, book) overrides the carrying
    arm angles. Motion poses also support floor-relative ankle and hand
    targets. The returned hands mapping keeps the l/r keys.
    """
    p = p or {}; lw = max(.65, Hs * .0042)
    yaw = p.get("motion_yaw")
    floor_x, floor_y = x, y
    y += p.get("bob", 0.)
    if yaw is not None:
        x += Hs * p.get("root_x", 0.)
        y += Hs * p.get("root_y", 0.)
    D = .30 * Hs * p.get("headk", 1.); R = D / 2
    sit = p.get("sit", False); drop = .127 * Hs if sit else 0.               # front-view sitting: upper body drops onto the seat
    feet = y; y = y + drop; hip_y = y - .36 * Hs; top_y = y - Hs + D - .015 * Hs   # measured: hem at .36 H above the floor
    f = p.get("face", 0.) if yaw is None else math.sin(yaw)
    width = 1. if yaw is None else .62 + .38 * abs(math.cos(yaw))
    front_detail = 1. if yaw is None else ease((math.cos(yaw) + .08) / .62)
    # contact shadow
    c.save(); c.translate(x if yaw is None else floor_x, (feet if yaw is None else floor_y) + 2); c.scale(1, .16); g = cairo.RadialGradient(0, 0, 0, 0, 0, .2 * Hs)
    g.add_color_stop_rgba(0, 0, 0, 0, .28); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.new_path(); c.arc(0, 0, .2 * Hs, 0, 7); c.fill(); c.restore()
    hx, hy = x + p.get("hx", 0.) + p.get("head_x", 0.) * Hs, y - Hs + R
    global _CUR_F, _CUR_X
    _CUR_F = f if yaw is not None else 0.; _CUR_X = x
    lean = p.get("lean", 0.)
    c.save(); c.translate(x, hip_y); c.rotate(lean); c.translate(-x, -hip_y)
    _hair(c, ch, hx, hy, R, f, front=False)
    c.restore()
    # legs
    hipsp = .057 * Hs
    legs = lambda: (_leg(c, ch, (x - hipsp, hip_y), p.get("ll", (0, 0)), Hs, lw, -1 if f <= 0 else 1, sit),
                    _leg(c, ch, (x + hipsp, hip_y), p.get("rl", (0, 0)), Hs, lw, 1 if f >= 0 else -1, sit))
    if yaw is not None:
        order = _limb_order(yaw)
        ankles = p.get("ankles") or _rest_ankles(yaw)

        def legs():
            for label in order:
                side = -1 if label == "l" else 1
                far = label == order[0]
                hip = (x + side * .057 * Hs * math.cos(yaw), hip_y)
                dx, dy = ankles[label]
                ankle = (floor_x + dx * Hs, floor_y + dy * Hs)
                bend = f + side * (1 - abs(f)) * .30
                knee = _joint(hip, ankle, .162 * Hs, bend)
                if "seat_contact" in p:
                    # As the thighs settle, put the knees over the planted
                    # ankles and at the same height as the supported hips.
                    knee = _between(knee, (ankle[0], hip_y), p["seat_contact"])
                toe = side * math.cos(yaw) * (1 - abs(f)) + f
                _leg_shape(c, ch, hip, knee, ankle, Hs, lw, toe,
                           shade=.21 * abs(f) if far else 0.)
    if not sit: legs()
    c.save(); c.translate(x, hip_y); c.rotate(lean); c.translate(-x, -hip_y)
    # far arm (behind body) when turned
    tw_top, tw_bot = .224 * Hs * width, .215 * Hs * width
    shL = (x - tw_top * .5, top_y + .05 * Hs); shR = (x + tw_top * .5, top_y + .05 * Hs)
    la = p.get("la", (-.05, .0)); ra = p.get("ra", (.05, .0))   # (upper, lower) rad from straight down; − = screen left
    arms_behind = []
    hold = p.get("hold")
    holding = {
        "phone": ("r",), "phone_out": ("r",), "box": ("l", "r"),
        "cup": ("r",), "book": ("l", "r"),
    }.get(hold, ())
    if p.get("grip"):
        holding = ()
    if yaw is not None:
        shL, shR = ((x + side * tw_top * .5 * math.cos(yaw),
                     top_y + (.05 + p.get("shrug", 0.) * side) * Hs)
                    for side in (-1, 1))
        # owner 2026-12-11: near-front views (|sin yaw| small) flipped the far arm front/behind every frame
        arms_behind = [_limb_order(yaw)[0]] if abs(math.sin(yaw)) > .12 else []
    if yaw is None and f > .3: arms_behind = ["r"]     # far arm = the facing-side one (see _limb_order)
    if yaw is None and f < -.3: arms_behind = ["l"]
    arms_behind = [side for side in arms_behind if side not in holding]
    # a far arm whose hand reaches across/in front of the torso is drawn IN FRONT (owner 2026-12-10: hands vanished
    # behind the body in arms_crossed / clap / nervous / hug_self)
    arms_behind = [side for side in arms_behind
                   if (p.get("reach", {}).get(side) is None
                       or abs(p["reach"][side][0]) > .14 or p["reach"][side][1] < -.75)]  # hand ON the torso → front
    if p.get("arms_back"):                     # arms raised over the head: draw both behind head + body
        arms_behind = ["l", "r"]
    hands = {}

    def arm(label, shoulder, angles, front):
        target = p.get("reach", {}).get(label)
        if yaw is None:
            return _rotate_at(_arm(c, ch, shoulder, angles, Hs, lw, front), (x, hip_y), lean)
        if target is None:
            wrist = _arm(c, ch, shoulder, angles, Hs, lw, front)
            if label == p.get("pointing"):
                angle = sum(angles)
                tip = (wrist[0] + .059 * Hs * math.sin(angle),
                       wrist[1] + .059 * Hs * math.cos(angle))
                tube(c, wrist, tip, .022 * Hs, ch.head, lw * .55)
            return _rotate_at(wrist, (x, hip_y), lean)
        # Targets are measured from the standing floor point. Convert them
        # to the torso's space so the grip stays put as the torso tilts.
        hand = (floor_x + target[0] * Hs, floor_y + target[1] * Hs)
        local = _rotate_at(hand, (x, hip_y), -lean)
        sign = p.get("elbow", {}).get(label)
        overhead = local[1] < shoulder[1] - .22 * Hs      # hand above the head centre
        if sign is not None and not overhead and abs(f) > .25:
            # owner 2026-12-11: explicit screen-space signs written for one facing bent the elbow FORWARD
            # (toward the face direction) after the character turned -> drop them, use the natural elbow
            e = _joint(shoulder, local, .157 * Hs, sign)
            mid = ((shoulder[0] + local[0]) / 2, (shoulder[1] + local[1]) / 2)
            if (e[0] - mid[0]) * math.copysign(1, f) > .5 * math.hypot(e[0] - mid[0], e[1] - mid[1]):
                sign = None
        if sign is None:
            if overhead:                                   # hand over the head: elbow out, away from the body
                e1, e2 = _joint(shoulder, local, .157 * Hs, 1), _joint(shoulder, local, .157 * Hs, -1)
                elbow = max(e1, e2, key=lambda e: abs(e[0] - x) - f * (e[0] - x) * .5)
            else:
                elbow = _natural_elbow(shoulder, local, Hs, f, 1 if shoulder[0] >= x else -1)
        else:
            elbow = _joint(shoulder, local, .157 * Hs, sign)
        if ELBOW_FIX is not None:                      # natural side for the facing, judged on the hand target
            elbow, local = ELBOW_FIX(shoulder, elbow, local, _CUR_F, True, 1 if shoulder[0] >= x else -1)
        wrist = tuple(a + .11 * (b - a) for a, b in zip(local, elbow))
        _sleeve(c, ch, shoulder, elbow, wrist, Hs, lw, front)
        if label == p.get("grip"):
            px, py = p["prop_center"]
            c.save(); c.translate(*local); c.rotate(-lean)
            _prop_shape(c, hold, px * Hs, py * Hs, Hs * p.get("prop_scale", 1.), 1, lw)
            c.restore()
        _mitten(c, ch, *local, Hs, 0, grip=label == p.get("grip"))
        return hand

    if "l" in arms_behind: hands["l"] = arm("l", shL, la, False)
    if "r" in arms_behind: hands["r"] = arm("r", shR, ra, False)
    # hoodie body
    bot = hip_y + .02 * Hs
    c.new_path(); c.move_to(x - tw_top / 2, top_y + .05 * Hs)
    c.curve_to(x - tw_top / 2, top_y, x - tw_top * .3, top_y - .005 * Hs, x, top_y - .005 * Hs)
    c.curve_to(x + tw_top * .3, top_y - .005 * Hs, x + tw_top / 2, top_y, x + tw_top / 2, top_y + .05 * Hs)
    c.line_to(x + tw_bot / 2, bot - .02 * Hs); c.curve_to(x + tw_bot / 2, bot, x + tw_bot / 2 - .02 * Hs, bot, x + tw_bot / 2 - .03 * Hs, bot)
    c.line_to(x - tw_bot / 2 + .03 * Hs, bot); c.curve_to(x - tw_bot / 2 + .02 * Hs, bot, x - tw_bot / 2, bot, x - tw_bot / 2, bot - .02 * Hs)
    c.close_path()
    g = cairo.LinearGradient(x - tw_bot / 2, 0, x + tw_bot / 2, 0)
    g.add_color_stop_rgb(0, *dark(ch.top, .14))
    g.add_color_stop_rgb(.31, *mix(ch.top, (1, 1, 1), .105))
    g.add_color_stop_rgb(.69, *ch.top); g.add_color_stop_rgb(1, *dark(ch.top, .19))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*dark(ch.top, .35)); c.set_line_width(lw); c.stroke()
    # hem band + pocket
    c.new_path(); c.move_to(x - tw_bot / 2 + lw, bot - .025 * Hs); c.line_to(x + tw_bot / 2 - lw, bot - .025 * Hs)
    c.set_source_rgba(*dark(ch.top, .3), .7); c.set_line_width(lw); c.stroke()
    pk_t, pk_b = bot - .13 * Hs, bot - .058 * Hs
    c.new_path(); c.move_to(x - tw_bot * .30, pk_t + .012 * Hs)
    c.curve_to(x - tw_bot * .15, pk_t - .005 * Hs, x + tw_bot * .15, pk_t - .005 * Hs,
               x + tw_bot * .30, pk_t + .012 * Hs)
    c.line_to(x + tw_bot * .24, pk_b); c.line_to(x - tw_bot * .24, pk_b)
    c.close_path(); c.set_source_rgba(*dark(ch.top, .11), front_detail); c.fill()
    if sit:
        c.save()
        if p.get("plant_seated_feet"):
            c.translate(x, hip_y); c.rotate(-lean); c.translate(-x, -hip_y)
        legs()
        c.restore()
    # Draw the collar underneath the sphere so its ends tuck behind the head.
    ell(c, hx, hy + R * .87, R * .72, .035 * Hs)
    fill_line(c, dark(ch.top, .17), lw, dark(ch.top, .48))
    glossy_ball(c, hx, hy, R, ch.head)
    # drawstrings
    if yaw is not None:
        c.push_group()
    for sgn in (-1, 1):
        sx = x + sgn * .03 * Hs + f * .01 * Hs; sy = hy + R * .93
        c.new_path(); c.move_to(sx, sy); c.line_to(sx + sgn * .002 * Hs, sy + .07 * Hs); c.set_source_rgb(.96, .96, .97); c.set_line_width(lw * 1.3); c.stroke()
        rrect(c, sx - .005 * Hs, sy + .068 * Hs, .01 * Hs, .016 * Hs, .003 * Hs); fill_line(c, C("c9c9cf"), lw * .6, C("8a8a90"))
    if yaw is not None:
        c.pop_group_to_source(); c.paint_with_alpha(front_detail)
    _hair(c, ch, hx, hy, R, f, front=True)
    face_pose = dict(p, look=p.get("look", (.55, 1))) if hold == "phone" else p
    _face(c, ch, hx, hy, R, face_pose, t)
    head_overlay = p.get("head_overlay")
    if head_overlay is not None:
        c.save()
        c.translate(hx, hy)
        c.scale(R, R)
        head_overlay(c)
        c.restore()
    # near arms
    if "l" not in arms_behind and "l" not in holding: hands["l"] = arm("l", shL, la, True)
    if "r" not in arms_behind and "r" not in holding: hands["r"] = arm("r", shR, ra, True)
    if holding:
        prop_x = x + .018 * Hs * f
        prop_y = top_y + {"phone": .083, "phone_out": .134, "box": .151,
                          "cup": .144, "book": .117}[hold] * Hs
        if hold in ("phone", "phone_out", "cup"):
            prop_x += {"phone": .027, "phone_out": .035, "cup": -.007}[hold] * Hs
        if hold == "phone":
            prop_y = max(prop_y, hy + R + .071 * Hs)
        hands.update(_draw_hold(c, ch, hold, prop_x, prop_y, Hs, f, lw, (shL, shR)))
    c.restore()
    hx, hy = _rotate_at((hx, hy), (x, hip_y), lean)
    collar = _rotate_at((x, top_y), (x, hip_y), lean)
    feet_world = {}
    if yaw is not None:
        for side, (dx, dy) in ankles.items():
            point = floor_x + dx * Hs, floor_y + dy * Hs
            if sit and not p.get("plant_seated_feet"):
                point = _rotate_at(point, (x, hip_y), lean)
            feet_world[side] = point
    return {"head": (hx, hy, R), "hands": hands, "collar": collar, "ankles": feet_world}


# Motion poses use seconds or normalized progress, and distances in units
# of standing height. The draw point stays on the floor throughout.
_SOLE = .0385
SEAT_HEIGHT = .27
SEAT_DEPTH = .20
SEAT_BACK_X = -.197


def _rotate_at(point, pivot, angle):
    dx, dy = (value - origin for value, origin in zip(point, pivot))
    co, si = math.cos(angle), math.sin(angle)
    return pivot[0] + dx * co - dy * si, pivot[1] + dx * si + dy * co


def _joint(start, end, length, bend):
    """Mid-joint of a two-link limb, with a signed perpendicular bend."""
    dx, dy = (b - a for a, b in zip(start, end))
    distance = math.hypot(dx, dy)
    depth = math.sqrt(max(0., length ** 2 - (distance / 2) ** 2))
    factor = bend * depth / max(distance, 1e-9)
    return start[0] + dx / 2 + dy * factor, start[1] + dy / 2 - dx * factor


def _natural_elbow(shoulder, hand, Hs, f, side):
    """Elbow for a hand below head height (owner 2026-12-11 bug: 'wing' elbows poking forward/up).

    Gravity first: the LOWEST elbow whose screen forearm fits (foreshortened toward the camera is fine,
    .45..1.0 of its length), with a small preference for behind the body in turned views and outward
    from the torso in front views. Continuous in the hand position, so elbows never pop side to side.
    """
    L = .157 * Hs
    dist = math.hypot(hand[0] - shoulder[0], hand[1] - shoulder[1])
    if dist >= 2 * L * .999:
        return ((shoulder[0] + hand[0]) / 2, (shoulder[1] + hand[1]) / 2)
    best, best_score = None, -1e18
    for i in range(144):
        a = math.tau * i / 144
        e = (shoulder[0] + L * math.sin(a), shoulder[1] + L * math.cos(a))
        d = math.hypot(hand[0] - e[0], hand[1] - e[1])
        if not (.45 * L <= d <= L):
            continue
        score = (e[1] - shoulder[1]) - .35 * f * (e[0] - shoulder[0]) \
            + .2 * (1 - abs(f)) * side * (e[0] - shoulder[0])
        if score > best_score:
            best, best_score = e, score
    if best is None:                                   # hand very close to the shoulder: plain IK, low solution
        return max(_joint(shoulder, hand, L, 1), _joint(shoulder, hand, L, -1), key=lambda e: e[1])
    return best


def _limb_order(yaw):
    """(far, near). Facing screen right (yaw > 0) the screen-LEFT limbs swing toward the camera.
    owner 2026-12-11 bug: the order was reversed, so a back-side arm reaching forward vanished behind the
    torso and read as a swapped / reversed arm."""
    return ("r", "l") if yaw >= 0 else ("l", "r")


def _rest_ankles(yaw):
    return {label: (side * .057 * math.cos(yaw), -_SOLE)
            for label, side in (("l", -1), ("r", 1))}


def _gait(t, speed, running, view, facing):
    """speed scales cadence. Facing is -1 or +1. View is 'three_quarter' or 'profile'."""
    if view not in ("three_quarter", "profile"):
        raise ValueError("view must be three_quarter or profile")
    direction = -1 if facing < 0 else 1
    yaw = direction * (math.pi / 2 if view == "profile" else .65)
    cycle = (12 if running else 14) / 30
    duty = .39 if running else .56
    stride = (.58 if running else .45) * math.sin(yaw)
    travel = t * max(0., speed) / cycle
    phase = travel % 1
    bob = (.065 * (1 - math.cos(math.tau * (phase - duty / 2) * 2)) / 2
           if running else .004 * math.sin(math.tau * phase) ** 2)
    pose = {"motion_yaw": yaw, "ankles": {}, "root_y": -.026 - bob,
            "lean": direction * (.26 if running else .035),
            "travel": stride * travel, "stance": []}
    for side, label, shift in ((-1, "l", 0.), (1, "r", .5)):
        u = (phase + shift) % 1
        swing = clamp((u - duty) / (1 - duty))
        # Linear stance exactly cancels the corresponding world scroll.
        # The swing's eased forward advance joins the stance at its velocity.
        step = stride * (duty / 2 - u + ease(swing))
        lift = (.153 if running else .067) * math.sin(math.pi * swing) ** 2
        if running:
            flight = clamp(((phase % .5) - duty) / (.5 - duty))
            lift += .031 * math.sin(math.pi * flight) ** 2
        pose["ankles"][label] = (side * .057 * math.cos(yaw) + step, -_SOLE - lift)
        if u < duty:
            pose["stance"].append(label)
        pump = -direction * math.cos(math.tau * (u - duty * .1))
        pose[label + "a"] = ((.53 if running else .35) * pump * abs(math.sin(yaw))
                             + side * .08, direction * (.86 if running else .14))
    if speed <= 0:
        return {"motion_yaw": yaw, "travel": 0., "stance": ("l", "r")}
    return pose


def walk(t, speed=1., *, view="three_quarter", facing=1):
    """Return a 14-frame walk stride at speed 1 and 30 fps."""
    return _gait(t, speed, False, view, facing)


def run(t, speed=1., *, view="three_quarter", facing=1):
    """Return a running stride with a flight phase after each push-off."""
    return _gait(t, speed, True, view, facing)


def feet_lock(pose, height, x=0., *, camera_x=0.):
    """Return screen root X. Use height * pose['travel'] as camera_x to follow.

    For a fixed screen root, scroll ground features by -camera_x. The
    stance soles then share the same motion as the ground features.
    """
    return x + height * pose.get("travel", 0.) - camera_x


def sit_down(k):
    """Sit facing right on a seat SEAT_HEIGHT * Hs above the floor."""
    sink = ease((k - .08) / .92)
    bow = math.sin(math.pi * sink)
    # The top of the cushion supports the underside of the trouser tube.
    hip_drop = .36 - SEAT_HEIGHT - .034
    return {"motion_yaw": math.pi / 2, "root_x": -.133 * sink,
            "root_y": hip_drop * sink, "lean": .34 * bow + .055 * sink,
            "seat_contact": ease(sink),
            "ankles": {"l": (.013, -_SOLE), "r": (.031, -_SOLE)},
            "la": (.04, .38 * sink), "ra": (.08 + .12 * sink, .85 * sink)}


def stand_up(k):
    """Rise from the same chair and planted feet as sit_down."""
    k = clamp(k)
    pose = sit_down(1 - ease((k - .12) / .78))
    preload = ease(k / .16) * (1 - ease((k - .23) / .38))
    pose["lean"] += .24 * preload
    return pose


def _between(a, b, k):
    return tuple(x + (y - x) * k for x, y in zip(a, b))


def _pickup(k):
    reach = ease((k - .04) / .40)
    rise = ease((k - .54) / .43)
    bend = reach - rise
    low = (.117, -.079)
    hand = _between((.066, -.370), low, reach)
    hand = _between(hand, (.16, -.394), rise)
    return {"motion_yaw": math.pi / 2, "root_y": .249 * bend,
            "root_x": -.116 * bend, "lean": math.radians(41) * bend,
            "ankles": {"l": (-.038, -_SOLE), "r": (.046, -_SOLE)},
            "reach": {"r": hand, "l": _between((-.034, -.361), (-.038, -.224), bend)},
            "elbow": {"l": -1},
            "look": (.65, bend), "prop_contact": low}


def pick_up(k):
    """From k=.44 onward, the near hand carries a floor-level phone.

    Before contact, draw the floor prop at prop_contact + (.032, .014)
    from the floor origin, in units of standing height.
    """
    pose = _pickup(clamp(k))
    if k >= .44:
        pose.update(hold="phone", grip="r", prop_center=(.032, .014))
    return pose


def put_down(k):
    """Lower the phone to the same contact location and release it."""
    return pick_up(1 - clamp(k))


def hand_off(k, giver, taker):
    """Return (giver_pose, taker_pose) for floor anchors (x, y, height).

    Place characters about .50 standing heights apart, facing each other.
    The phone switches owners while both hands are on opposite edges.
    """
    gx, gy, gh = giver
    tx, ty, th = taker
    direction = 1 if gx < tx else -1
    extended = ease(k / .42)
    withdraw = ease((k - .58) / .42)
    center = ((gx + tx) / 2, (gy + ty) / 2 - .49 * min(gh, th))
    prop = _between((gx + direction * .21 * gh, gy - .42 * gh), center, extended)
    prop = _between(prop, (tx - direction * .21 * th, ty - .42 * th), withdraw)
    result = []
    for x, y, h, toward, owns, reach in (
        (gx, gy, gh, direction, k < .5, 1 - withdraw),
        (tx, ty, th, -direction, k >= .5, extended),
    ):
        label = "r" if toward > 0 else "l"
        # Reuse the giver's phone scale through the ownership change.
        offset = toward * .030 * gh / h
        contact = ((prop[0] - x) / h - offset, (prop[1] - y) / h)
        target = contact if owns else _between((toward * .09, -.34), contact, reach)
        pose = {"motion_yaw": toward * 1.37, "reach": {label: target},
                "look": (toward * .8, .35)}
        if owns:
            pose.update(hold="phone", grip=label, prop_center=(offset, 0.), prop_scale=gh / h)
        result.append(pose)
    return tuple(result)


def turn(k):
    """Pivot front to right profile to back, moving one sole at a time."""
    k = clamp(k)
    yaw = math.pi * ease(k)
    ankles = {}
    for label, side, start in (("l", -1, 0.), ("r", 1, .5)):
        half = clamp((k - start) * 2)
        ankles[label] = (side * .057 * (1 - 2 * ease(half)),
                         -_SOLE - .026 * math.sin(math.pi * half) ** 2)
    lead = k + .26 * k * (1 - k)
    return {"motion_yaw": yaw, "face_yaw": math.pi * ease(lead), "ankles": ankles,
            "look": (math.sin(math.pi * ease(lead + .05)), 0.)}


def jump(k):
    """Grounded preload, quick extension, flight, compression and recovery."""
    k = clamp(k)
    crouch = ease(k / .21) - ease((k - .21) / .09)
    rise = clamp((k - .30) / .30)
    fall = clamp((k - .60) / .13)
    height = .29 * (1 - (1 - rise) ** 2 - fall ** 2)
    land = ease((k - .73) / .07) - ease((k - .80) / .20)
    arm = ease((k - .10) / .25) - ease((k - .68) / .28)
    tuck = .052 * height / .29
    pose = {"motion_yaw": .28, "root_y": .104 * crouch - height + .124 * land,
            "lean": .15 * crouch + .22 * land,
            "la": (-.09 - 2.37 * arm - .88 * land, -.24 * arm),
            "ra": (.09 + 2.37 * arm + .88 * land, .24 * arm)}
    pose["ankles"] = {side: (x, y - height - tuck)
                      for side, (x, y) in _rest_ankles(pose["motion_yaw"]).items()}
    return pose


def wave(t):
    """A raised hand with a 20-frame forearm wave."""
    crest = math.sin(math.tau * t * 1.5)
    return {"motion_yaw": 0., "ra": (1.35, 1.06 + .38 * crest), "emo": "smile"}


def point(dir):
    """Point to screen left (-1) or right (+1)."""
    facing = 1 if dir >= 0 else -1
    label = "ra" if facing > 0 else "la"
    return {"motion_yaw": .56 * facing, label: (1.46 * facing, .10 * facing),
            "look": (facing, 0.), "pointing": label[0]}


def hug(k):
    """Return two poses for equal-height actors starting .51 Hs apart."""
    close = ease((k - .07) / .53)
    wrap = ease((k - .20) / .52)
    poses = []
    for direction in (1, -1):
        yaw = direction * 1.18
        near, far = _limb_order(yaw)[::-1]
        ankles = _rest_ankles(yaw)
        step = clamp(k / .46)
        x, y = ankles[near]
        ankles[near] = (x + direction * .116 * ease(step),
                         y - .034 * math.sin(math.pi * step) ** 2)
        poses.append({
            "motion_yaw": yaw, "root_x": direction * .116 * close,
            "head_x": -direction * .038 * wrap,
            "lean": direction * .057 * wrap, "emo": "smile", "ankles": ankles,
            "reach": {
                near: _between((direction * .10, -.34),
                               (direction * .363, -.54 - .041 * direction), wrap),
                far: _between((-direction * .06, -.34),
                              (direction * .278, -.58 + .036 * direction), wrap),
            },
        })
    return tuple(poses)


def cry_shake(t):
    """Uneven shoulder pulses over planted feet, with the existing cry face."""
    pulse = math.sin(math.tau * t * 4.1) * (.55 + .45 * math.sin(math.tau * t * 1.4) ** 2)
    return {"motion_yaw": .09, "shrug": .005 * pulse, "head_x": .0027 * pulse,
            "lean": .015 + .009 * pulse, "emo": "cry", "mouth": .55 + .32 * pulse,
            "look": (0., .7)}


def laugh_bounce(t):
    """Four-frame bob with hands near the belly and soles on the ground."""
    bob = .5 - .5 * math.cos(math.tau * t * 7.5)
    return {"motion_yaw": .12, "root_y": .017 * bob, "lean": .073 * bob,
            "reach": {"l": (-.068, -.457 + .012 * bob), "r": (.070, -.455 + .012 * bob)},
            "elbow": {"l": -1, "r": 1}, "emo": "laugh", "mouth": .6 + .4 * bob}


# ---------- speech bubble (MOTION_STUDY rule 8) ----------
def bubble(c, text_full, words_shown, x, y, tail_to, t_in, size=34, maxw=520):
    """bubble sized for the full text; pops 0.87→1.03→1.00 over 6 frames (t_in = frames since shot start);
    words_shown = how many words of text_full are visible (from voice word times)."""
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    words = text_full.split(); lines, cur = [], []
    for w_ in words:
        test = " ".join(cur + [w_])
        if cur and c.text_extents(test).x_advance > maxw: lines.append(cur); cur = [w_]
        else: cur.append(w_)
    lines.append(cur)
    lh = size * 1.22; bw = max(c.text_extents(" ".join(l)).x_advance for l in lines) + size * 1.3; bh = lh * len(lines) + size * .75
    k = [0.87, .93, .99, 1.03, 1.01, 1.0][min(int(t_in), 5)]
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
    bx, by = x - bw / 2, y - bh / 2
    # tail
    tx, ty = tail_to; ax = clamp(tx, bx + 30, bx + bw - 30)
    c.new_path(); c.move_to(ax - 18, by + bh - 2); c.line_to(tx, ty); c.line_to(ax + 10, by + bh - 2); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(.1, .1, .12); c.set_line_width(2.5); c.stroke()
    rrect(c, bx, by, bw, bh, 14); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(.1, .1, .12); c.set_line_width(2.5); c.stroke()
    c.new_path(); c.move_to(ax - 16, by + bh - 1.5); c.line_to(ax + 8, by + bh - 1.5); c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke()
    n = 0
    for i, l in enumerate(lines):
        lw_ = c.text_extents(" ".join(l)).x_advance; xx = x - lw_ / 2; yy = by + size * .38 + lh * (i + .78)
        for w_ in l:
            if n < words_shown:
                c.move_to(xx, yy); c.set_source_rgb(.08, .08, .1); c.show_text(w_)
            xx += c.text_extents(w_ + " ").x_advance; n += 1
    c.restore()


# ---------- upgrade / power effect (MOTION_STUDY rule 12) ----------
PINK, GOLD = C("ff3c8c"), C("e8b84a")


def power_disc(c, x, y, k, new_draw=None, old_draw=None, max_r=600, s=1.):
    """k = frames since the power fired. 0–4 pulse ring, 5–16 growing disc (pink rim + gold band) wiping in new_draw,
    17–27 residue fade. old_draw/new_draw(c) draw the object before/after."""
    if k < 5:
        if old_draw: old_draw(c)
        r = (60 + 65 * k / 4) * s; a = 1 - k / 5
        c.new_path(); c.arc(x, y, 8, 0, 7); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgba(*PINK, a); c.set_line_width(5 * max(s, .5)); c.stroke(); return
    j = k - 5
    r = (58 + 41 * j + 3 * j * j) * s
    if old_draw: old_draw(c)
    if new_draw:
        c.save(); c.new_path(); c.arc(x, y, min(r, max_r * 3), 0, 7); c.clip(); new_draw(c); c.restore()
    if j <= 11:
        c.new_path(); c.arc(x, y, r * .92, 0, 7); c.set_source_rgba(*GOLD, .4); c.set_line_width(r * .15); c.stroke()
        c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgba(*PINK, 1); c.set_line_width(12 * max(s, .5)); c.stroke()
    elif j <= 22:
        a = 1 - (j - 11) / 11
        c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgba(*PINK, .5 * a); c.set_line_width(12 * a * max(s, .5)); c.stroke()


def sparkles(c, x, y, k, n=7, spread=120, seed=3):
    rnd = random.Random(seed)
    for i in range(n):
        px = x + rnd.uniform(-spread, spread); py = y + rnd.uniform(-spread, spread) - k * .6
        ph = (k + rnd.uniform(0, 30)) / 30 * math.pi * 2; s = 6 + 10 * max(0, math.sin(ph))
        c.new_path()
        for a in range(8):
            rr = s if a % 2 == 0 else s * .28; ang = a * math.pi / 4
            (c.move_to if a == 0 else c.line_to)(px + math.cos(ang) * rr, py + math.sin(ang) * rr)
        c.close_path(); c.set_source_rgba(1, .97, .85, .95); c.fill()


# ---------- frame helpers ----------
def surf(w, h): return cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w), int(h))


def to_pil(sf):
    w, h = sf.get_width(), sf.get_height(); a = np.ndarray((h, sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :w]
    return Image.fromarray(a[:, :, [2, 1, 0, 3]].copy(), "RGBA")


def from_pil(im):
    im = im.convert("RGBA"); a = np.array(im); w, h = im.size
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); st = sf.get_stride()
    buf = np.ndarray((h, st // 4, 4), np.uint8, sf.get_data()); buf[:, :w] = a[:, :, [2, 1, 0, 3]]; sf.mark_dirty(); return sf


def vignette(im, corner=.85):
    """multiply by a radial falloff: corner = brightness factor at the corners (day .85, night .4)"""
    w, h = im.size; yy, xx = np.mgrid[0:h, 0:w]; d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / math.sqrt(2)
    m = 1 - (1 - corner) * np.clip((d - .35) / .65, 0, 1) ** 1.6
    a = np.array(im.convert("RGB")).astype(np.float32) * m[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def push_cam(k, n, rate=.03, fps=30, cx=W / 2, cy=H / 2):
    """default camera: push-in rate (scale/s) eased over the shot; returns (zoom, cx, cy) for frame k of n"""
    z = 1 + rate * (n / fps) * ease(k / max(1, n - 1)); return z, cx, cy
