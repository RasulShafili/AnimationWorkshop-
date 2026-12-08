"""IFN-style 2D library (story-longform skill, studied from IFNation 2026-12-08).
Measured reference (refs_watch/ifnation/meas, MOTION_STUDY_eLr.md, VISUAL_STUDY_2videos.md):
  head diameter .30 H, hoodie .34 H, legs .24 H, sneakers .08 H; glossy black ball head with grey rim ring and an oval
  specular; white eyes/brows/smile drawn ON the black ball; hoodie with hood collar, drawstrings, kangaroo pocket,
  sleeve-tube arms with glossy black ball hands; navy tube legs; chunky white sneakers. Every shape has a thin outline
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
    g = cairo.RadialGradient(x - .25 * r * shine_dir, y - .3 * r, .1 * r, x, y, r)
    g.add_color_stop_rgb(0, *mix(base, (1, 1, 1), .07)); g.add_color_stop_rgb(.75, *base); g.add_color_stop_rgb(1, *dark(base, .35))
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()
    if rim:
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(.42, .40, .46, .95); c.set_line_width(lw or max(1.5, r * .035)); c.stroke()
    # specular: small bright oval + soft halo, upper side
    sx, sy = x + .45 * r * shine_dir, y - .55 * r
    ell(c, sx, sy, .2 * r, .11 * r, .5 * shine_dir); c.set_source_rgba(1, 1, 1, .13); c.fill()
    ell(c, sx, sy, .085 * r, .05 * r, .5 * shine_dir); c.set_source_rgba(1, 1, 1, .85); c.fill()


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


def _face(c, ch, hx, hy, R, p, t):
    """eyes, brows, mouth in WHITE on the black ball; face = -1..1 slides the features toward the facing side"""
    f = p.get("face", 0.)                      # 0 = front, ±1 = 3/4 toward that side
    emo = p.get("emo", "neutral")
    cx = hx + f * R * .62; cy = hy - .04 * R
    sq = 1 - .25 * abs(f)                      # eyes squash a little when turned
    er = R * .215                              # eye radius
    gap = R * .44 * sq
    blink = p.get("blink", 0.)
    look = p.get("look", (f * .5, 0))          # pupil offset in eye radii
    for k, sgn in enumerate((-1, 1)):
        ex = cx + sgn * gap / 2; ey = cy
        near = 1 + .12 * f * sgn                # near eye slightly bigger (perspective)
        rx, ry = er * sq * near, er * 1.1 * near
        if emo == "happy":                     # ^ arcs
            c.new_path(); c.arc(ex, ey + ry * .3, rx * .9, math.pi * 1.15, math.pi * 1.85)
            c.set_source_rgb(1, 1, 1); c.set_line_width(R * .07); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); continue
        open_ = 1 - blink
        if open_ < .15:
            c.new_path(); c.move_to(ex - rx, ey); c.line_to(ex + rx, ey); c.set_source_rgb(1, 1, 1); c.set_line_width(R * .05); c.stroke(); continue
        ell(c, ex, ey, rx, ry * open_); c.set_source_rgb(.97, .97, .98); c.fill()
        pr = rx * (.38 if emo == "shock" else .58)
        px = ex + look[0] * (rx - pr) * .9; py = ey + look[1] * (ry - pr) * .9 + (.25 * ry if emo == "sad" else 0)
        c.save(); ell(c, ex, ey, rx, ry * open_); c.clip()
        c.new_path(); c.arc(px, py, pr, 0, 7); c.set_source_rgb(.06, .05, .08); c.fill()
        c.new_path(); c.arc(px - pr * .35, py - pr * .4, pr * .28, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
        if emo == "sad":                       # droopy lid
            c.new_path(); c.move_to(ex - rx * 1.2, ey - ry * (.2 + .5 * sgn)); c.line_to(ex + rx * 1.2, ey - ry * (.2 - .5 * sgn))
            c.line_to(ex + rx * 1.2, ey - ry * 1.3); c.line_to(ex - rx * 1.2, ey - ry * 1.3); c.close_path(); c.set_source_rgb(*ch.head); c.fill()
        c.restore()
        # brow: small white arc above
        bry = ey - ry * 1.35; tilt = {"sad": -.35 * sgn, "angry": .4 * sgn, "shock": 0}.get(emo, 0)
        c.new_path(); c.move_to(ex - rx * .7, bry + tilt * rx * .5); c.curve_to(ex - rx * .2, bry - rx * .25, ex + rx * .2, bry - rx * .25, ex + rx * .7, bry - tilt * rx * .5)
        c.set_source_rgba(1, 1, 1, .95); c.set_line_width(R * .045); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        # blush: soft pink dot under each eye
        g = cairo.RadialGradient(ex + sgn * rx * .2, ey + ry * 1.45, 0, ex + sgn * rx * .2, ey + ry * 1.45, rx * .75)
        g.add_color_stop_rgba(0, .95, .45, .55, .55); g.add_color_stop_rgba(1, .95, .45, .55, 0)
        c.new_path(); c.arc(ex + sgn * rx * .2, ey + ry * 1.45, rx * .75, 0, 7); c.set_source(g); c.fill()
        if emo == "cry":
            c.new_path(); c.move_to(ex, ey + ry * .9); c.curve_to(ex - rx * .3, ey + ry * 2, ex + rx * .3, ey + ry * 2.6, ex, ey + ry * 3.2)
            c.set_source_rgba(.55, .8, 1, .9); c.set_line_width(R * .07); c.stroke()
    # mouth
    mo = p.get("mouth", 0.)                    # 0 closed .. 1 open (talking)
    mx, my = cx + f * R * .05, cy + R * .45
    if mo > .05 or emo in ("shock", "cry"):
        o = max(mo, .7 if emo in ("shock", "cry") else 0)
        ell(c, mx, my, R * .1, R * .04 + R * .12 * o); c.set_source_rgb(.78, .2, .28); c.fill()
    elif emo in ("happy", "smile", "neutral"):
        w = R * (.2 if emo == "neutral" else .26)
        c.new_path(); c.move_to(mx - w, my - R * .03); c.curve_to(mx - w * .4, my + R * (.08 if emo == "neutral" else .14), mx + w * .4, my + R * (.08 if emo == "neutral" else .14), mx + w, my - R * .03)
        c.set_source_rgb(1, 1, 1); c.set_line_width(R * .05); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    elif emo == "sad":
        c.new_path(); c.move_to(mx - R * .15, my + R * .06); c.curve_to(mx - R * .05, my - R * .04, mx + R * .05, my - R * .04, mx + R * .15, my + R * .06)
        c.set_source_rgb(1, 1, 1); c.set_line_width(R * .045); c.stroke()


def _arm(c, ch, sh, ang, Hs, lw, front):
    """sleeve tube from the shoulder; ang = (upper, lower) radians from straight down (+ = toward screen right)"""
    up, lo = ang; L1, L2 = .16 * Hs, .15 * Hs
    el = (sh[0] + math.sin(up) * L1, sh[1] + math.cos(up) * L1)
    wr = (el[0] + math.sin(up + lo) * L2, el[1] + math.cos(up + lo) * L2)
    col = ch.top if front else dark(ch.top, .12)
    tube(c, sh, el, .062 * Hs, col, lw); tube(c, el, wr, .058 * Hs, col, lw)
    c.new_path(); c.arc(*wr, .03 * Hs, 0, 7); c.set_source_rgb(*dark(ch.top, .45)); c.fill()   # cuff shadow
    glossy_ball(c, wr[0] + math.sin(up + lo) * .012 * Hs, wr[1] + math.cos(up + lo) * .012 * Hs, .037 * Hs, rim=False)
    return wr


def _leg(c, ch, hip, ang, Hs, lw, side, sit=False):
    """tube leg + sneaker; ang = (thigh, shin) radians from straight down; sit = front-view seated (thigh foreshortened)"""
    th, sh_ = ang; L1, L2 = (.035 if sit else .162) * Hs, .162 * Hs
    kn = (hip[0] + math.sin(th) * L1, hip[1] + math.cos(th) * L1)
    an = (kn[0] + math.sin(th + sh_) * L2, kn[1] + math.cos(th + sh_) * L2)
    tube(c, kn, an, .05 * Hs, ch.pants, lw)
    if sit:                                            # thigh points at the camera: show it as a knee ellipse
        ell(c, kn[0], kn[1] - .01 * Hs, .04 * Hs, .036 * Hs); fill_line(c, mix(ch.pants, (1, 1, 1), .06), lw)
    else: tube(c, hip, kn, .052 * Hs, ch.pants, lw)
    # sneaker: rounded slab, toe toward `side`
    sw, shh = .12 * Hs, .052 * Hs
    x0 = an[0] - sw / 2 + side * sw * .22
    rrect(c, x0, an[1] - shh * .45, sw, shh, shh * .5); fill_line(c, ch.shoes, lw, C("a9a6ab"))
    c.new_path(); c.move_to(x0 + sw * .1, an[1] + shh * .3); c.line_to(x0 + sw * .9, an[1] + shh * .3)
    c.set_source_rgba(.72, .70, .74, 1); c.set_line_width(lw); c.stroke()
    if ch.laces:
        for j in range(3):
            c.new_path(); c.move_to(an[0] - sw * .18, an[1] - shh * .18 + j * shh * .16); c.line_to(an[0] + sw * .18, an[1] - shh * .18 + j * shh * .16)
            c.set_source_rgb(*ch.laces); c.set_line_width(lw * 1.2); c.stroke()
    return an


LAP = {"la": (.0, .5), "ra": (.0, -.5)}              # seated hands resting in the lap


def draw_char(c, ch, x, y, Hs, p=None, t=0.):
    """x, y = point between the feet on the floor; Hs = full height (feet → head top) in px"""
    p = p or {}; lw = max(1.2, Hs * .0045)
    y = y + p.get("bob", 0.)
    D = .30 * Hs * p.get("headk", 1.); R = D / 2
    sit = p.get("sit", False); drop = .127 * Hs if sit else 0.               # front-view sitting: upper body drops onto the seat
    feet = y; y = y + drop; hip_y = y - .36 * Hs; top_y = y - Hs + D - .015 * Hs   # measured: hem at .36 H above the floor
    f = p.get("face", 0.)
    # contact shadow
    c.save(); c.translate(x, feet + 2); c.scale(1, .16); g = cairo.RadialGradient(0, 0, 0, 0, 0, .2 * Hs)
    g.add_color_stop_rgba(0, 0, 0, 0, .28); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.new_path(); c.arc(0, 0, .2 * Hs, 0, 7); c.fill(); c.restore()
    hx, hy = x + p.get("hx", 0.), y - Hs + R
    _hair(c, ch, hx, hy, R, f, front=False)
    # legs
    hipsp = .052 * Hs
    legs = lambda: (_leg(c, ch, (x - hipsp, hip_y), p.get("ll", (0, 0)), Hs, lw, -1 if f <= 0 else 1, sit),
                    _leg(c, ch, (x + hipsp, hip_y), p.get("rl", (0, 0)), Hs, lw, 1 if f >= 0 else -1, sit))
    if not sit: legs()
    lean = p.get("lean", 0.)
    c.save(); c.translate(x, hip_y); c.rotate(lean); c.translate(-x, -hip_y)
    # far arm (behind body) when turned
    tw_top, tw_bot = .2 * Hs, .215 * Hs
    shL = (x - tw_top * .5, top_y + .05 * Hs); shR = (x + tw_top * .5, top_y + .05 * Hs)
    la = p.get("la", (-.05, .0)); ra = p.get("ra", (.05, .0))   # (upper, lower) rad from straight down; − = screen left
    arms_behind = []
    if f > .3: arms_behind = ["l"]
    if f < -.3: arms_behind = ["r"]
    hands = {}
    if "l" in arms_behind: hands["l"] = _arm(c, ch, shL, la, Hs, lw, False)
    if "r" in arms_behind: hands["r"] = _arm(c, ch, shR, ra, Hs, lw, False)
    # hoodie body
    bot = hip_y + .02 * Hs
    c.new_path(); c.move_to(x - tw_top / 2, top_y + .05 * Hs)
    c.curve_to(x - tw_top / 2, top_y, x - tw_top * .3, top_y - .005 * Hs, x, top_y - .005 * Hs)
    c.curve_to(x + tw_top * .3, top_y - .005 * Hs, x + tw_top / 2, top_y, x + tw_top / 2, top_y + .05 * Hs)
    c.line_to(x + tw_bot / 2, bot - .02 * Hs); c.curve_to(x + tw_bot / 2, bot, x + tw_bot / 2 - .02 * Hs, bot, x + tw_bot / 2 - .03 * Hs, bot)
    c.line_to(x - tw_bot / 2 + .03 * Hs, bot); c.curve_to(x - tw_bot / 2 + .02 * Hs, bot, x - tw_bot / 2, bot, x - tw_bot / 2, bot - .02 * Hs)
    c.close_path()
    g = cairo.LinearGradient(x - tw_bot / 2, 0, x + tw_bot / 2, 0)
    g.add_color_stop_rgb(0, *dark(ch.top, .1)); g.add_color_stop_rgb(.35, *ch.top); g.add_color_stop_rgb(1, *dark(ch.top, .06))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*dark(ch.top, .35)); c.set_line_width(lw); c.stroke()
    # hem band + pocket
    c.new_path(); c.move_to(x - tw_bot / 2 + lw, bot - .025 * Hs); c.line_to(x + tw_bot / 2 - lw, bot - .025 * Hs)
    c.set_source_rgba(*dark(ch.top, .3), .7); c.set_line_width(lw); c.stroke()
    pk_t, pk_b = bot - .12 * Hs, bot - .04 * Hs
    c.new_path(); c.move_to(x - tw_bot * .26, pk_t); c.line_to(x + tw_bot * .26, pk_t); c.line_to(x + tw_bot * .34, pk_b); c.line_to(x - tw_bot * .34, pk_b); c.close_path()
    c.set_source_rgb(*dark(ch.top, .07)); c.fill_preserve(); c.set_source_rgba(*dark(ch.top, .3), .8); c.set_line_width(lw * .8); c.stroke()
    if sit: legs()
    # head
    glossy_ball(c, hx, hy, R, ch.head, shine_dir=1 if f >= 0 else -1)
    # hood collar ring around the neck (in front of the head bottom)
    c.new_path(); c.arc(hx, hy + R * .02, R * .98, math.pi * .22, math.pi * .78); c.arc_negative(hx, hy + R * .15, R * .78, math.pi * .72, math.pi * .28); c.close_path()
    fill_line(c, dark(ch.top, .08), lw)
    # drawstrings
    for sgn in (-1, 1):
        sx = x + sgn * .03 * Hs + f * .01 * Hs; sy = hy + R * .93
        c.new_path(); c.move_to(sx, sy); c.line_to(sx + sgn * .002 * Hs, sy + .07 * Hs); c.set_source_rgb(.96, .96, .97); c.set_line_width(lw * 1.3); c.stroke()
        rrect(c, sx - .005 * Hs, sy + .068 * Hs, .01 * Hs, .016 * Hs, .003 * Hs); fill_line(c, C("c9c9cf"), lw * .6, C("8a8a90"))
    _hair(c, ch, hx, hy, R, f, front=True)
    _face(c, ch, hx, hy, R, p, t)
    # near arms
    if "l" not in arms_behind: hands["l"] = _arm(c, ch, shL, la, Hs, lw, True)
    if "r" not in arms_behind: hands["r"] = _arm(c, ch, shR, ra, Hs, lw, True)
    c.restore()
    return {"head": (hx, hy, R), "hands": hands}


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
