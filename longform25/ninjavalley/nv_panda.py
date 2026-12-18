"""The valley panda (PANDA pass, 2026-12-19) — an ORIGINAL cartoon giant panda who lives in the hidden valley.
Pays off the owner's thumbnail (split face: Ben | panda in a RED kung-fu robe with a GOLD standing collar, smug face).
Not a talking character: a valley animal / companion seen mostly in the background.
House look (ifnlib): flat fills with a soft radial shade (light from the upper left), thin outline in a darker tone of
each fill, black parts get the glossy grey rim + oval specular like the ball heads, pink cheeks.

draw_panda(c, x, y_floor, s, pose, t, d=1) → rig {head:(x,y,r), box:(x0,y0,x1,y1), paws}
  s = px per panda unit; the panda SITTING is ~1.17 units tall (ears), on all fours ~.92, standing ~1.62.
  `size_for(ben_h)` = s that fits a sitting panda at ~.50 of Ben's height (same depth).
Pose keys:
  mode   'sit' (eats bamboo / watches) | 'stand' (on hind legs) | 'walk' (all fours, side view)
  bamboo True = a bamboo stalk in both paws (sit), bite 0..1 (paws lift it to the mouth), chew 0..1 (jaw)
  paws   {'n': (x, y), 'f': (x, y)} local paw targets for sit/stand (units, y up negative); defaults per mode
  stance True (stand) = copy-a-stance: legs apart, lead (far) paw forward at shoulder height, near paw at the chest
  wave   0..1 near paw raised + waving (sit/stand)
  nod    0..1 head dips forward
  yaw    -1..1 head/body turn (0 = 3/4 toward d); emo 'smug'|'happy'|'neutral'|'focused'|'sleepy'; look (x, y); blink
  phase  walk cycle 0..1 (use walk_phase / walk_dx to keep the feet locked)
  age    0..1 grey muzzle, greyer fur, white brow tufts, droopier lids (years later)
"""
import math

import cairo

from ifnlib import C, mix, dark, ell, clamp

INK = (.09, .08, .11)
BLACK = (.13, .12, .15)
WHITE = (.97, .96, .95)
CREAM = (.99, .97, .93)
RED = C("c8282c")
RED_D = C("8e1a22")
GOLD = C("f0b52c")
GOLD_D = C("b07a14")
PAD = (.30, .27, .31)
PINK = (1, .62, .70)
BAMBOO = C("7cbf4a")
BAMBOO_D = C("4f8c2e")
LEAF = C("8fd35a")

SIT_H = 1.17


def size_for(ben_h, k=.50):
    return ben_h * k / SIT_H


# ------------------------------------------------------------------ drawing helpers (local units, outline in px)
class _P:
    def __init__(self, c, s, age):
        self.c, self.s, self.age = c, s, age
        self.lw = max(1.2, s * .011) / s            # outline width in units

    def black(self, k=0.):
        b = mix(BLACK, (.52, .50, .53), .42 * self.age)
        return mix(b, (1, 1, 1), k)

    def white(self):
        return mix(WHITE, (.93, .90, .84), .5 * self.age)


def _shade(c, cx, cy, r, col, hi=.14, lo=.22):
    g = cairo.RadialGradient(cx - .35 * r, cy - .45 * r, 0, cx, cy, r * 1.15)
    g.add_color_stop_rgb(0, *mix(col, (1, 1, 1), hi))
    g.add_color_stop_rgb(.6, *col)
    g.add_color_stop_rgb(1, *dark(col, lo))
    return g


def _fill(c, P, col, cx, cy, r, shade=True, line=None, lw_k=1.):
    c.set_source(_shade(c, cx, cy, r, col) if shade else cairo.SolidPattern(*col))
    c.fill_preserve()
    c.set_source_rgb(*(line or dark(col, .45)))
    c.set_line_width(P.lw * lw_k)
    c.stroke()


def _blob(c, P, shapes, col, cx, cy, r, line=None):
    """Several ellipses drawn as ONE outlined shape (stroke all at 2x, then fill all)."""
    for (x, y, rx, ry, rot) in shapes:
        ell(c, x, y, rx, ry, rot)
        c.set_source_rgb(*(line or dark(col, .45))); c.set_line_width(P.lw * 2); c.stroke()
    g = _shade(c, cx, cy, r, col)
    for (x, y, rx, ry, rot) in shapes:
        ell(c, x, y, rx, ry, rot)
        c.set_source(g); c.fill()


def _spec(c, x, y, r, a=.45, rot=.55):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(r, r * .55)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.new_path(); c.arc(0, 0, 1, 0, math.tau); c.set_source(g); c.fill(); c.restore()


def _limb(c, P, p0, p1, w, col, cap=True):
    for wd, cl in ((w + 2 * P.lw, dark(col, .5)), (w, col)):
        c.new_path(); c.move_to(*p0); c.line_to(*p1)
        c.set_line_cap(cairo.LINE_CAP_ROUND if cap else cairo.LINE_CAP_BUTT)
        c.set_source_rgb(*cl); c.set_line_width(wd); c.stroke()
    # soft lit ridge along the upper/left side
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    if ny > 0:
        nx, ny = -nx, -ny
    o = w * .24
    c.new_path(); c.move_to(p0[0] + nx * o, p0[1] + ny * o); c.line_to(p1[0] + nx * o, p1[1] + ny * o)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(*mix(col, (1, 1, 1), .22), .55); c.set_line_width(w * .22); c.stroke()


def _ik(sh, tgt, l1, l2, bend=1):
    dx, dy = tgt[0] - sh[0], tgt[1] - sh[1]
    D = math.hypot(dx, dy)
    D2 = clamp(D, abs(l1 - l2) + 1e-3, l1 + l2 - 1e-3)
    if D < 1e-6:
        return (sh[0], sh[1] + l1), (sh[0], sh[1] + l1 + l2)
    ux, uy = dx / D, dy / D
    tgt = (sh[0] + ux * D2, sh[1] + uy * D2)
    a = (l1 * l1 - l2 * l2 + D2 * D2) / (2 * D2)
    hgt = math.sqrt(max(l1 * l1 - a * a, 0))
    mx, my = sh[0] + ux * a, sh[1] + uy * a
    el = (mx - uy * hgt * bend, my + ux * hgt * bend)
    return el, tgt


def _paw(c, P, x, y, r, col, toes=True, ang=0.):
    ell(c, x, y, r, r * .92, ang)
    _fill(c, P, col, x, y, r)
    _spec(c, x + .3 * r, y - .45 * r, r * .45, .30)
    if toes:
        c.set_source_rgba(*mix(col, (1, 1, 1), .28), .9); c.set_line_width(P.lw * .9)
        for j in (-1, 0, 1):
            a = ang - math.pi / 2 + j * .45
            c.new_path(); c.move_to(x + math.cos(a) * r * .55, y + math.sin(a) * r * .55)
            c.line_to(x + math.cos(a) * r * .92, y + math.sin(a) * r * .92); c.stroke()


def _arm(c, P, sh, paw, l1=.20, l2=.20, w=.14, bend=1, sleeve=.55):
    """Front leg as an arm: red sleeve over the upper part (gold cuff), black forearm, round paw."""
    el, pw = _ik(sh, paw, l1, l2, bend)
    _limb(c, P, el, pw, w * .92, P.black())
    _limb(c, P, sh, el, w * 1.12, RED)
    # cuff: gold band just past the elbow along the forearm
    k = sleeve * .35
    cx, cy = el[0] + (pw[0] - el[0]) * k, el[1] + (pw[1] - el[1]) * k
    ang = math.atan2(pw[1] - el[1], pw[0] - el[0])
    c.save(); c.translate(cx, cy); c.rotate(ang)
    c.new_path(); c.rectangle(-w * .16, -w * .62, w * .32, w * 1.24)
    _fill(c, P, GOLD, 0, 0, w * .6, shade=False, line=GOLD_D)
    c.restore()
    _paw(c, P, pw[0], pw[1], w * .62, P.black(), ang=ang)
    return pw


def _bamboo(c, P, p0, p1, t):
    """A cut bamboo stalk from p0 (bottom) to p1 (top) with nodes and a leaf spray at the top."""
    w = .045
    _limb(c, P, p0, p1, w, BAMBOO)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    c.set_source_rgb(*BAMBOO_D); c.set_line_width(P.lw * 1.3)
    for k in (.3, .62):
        mx, my = p0[0] + dx * k, p0[1] + dy * k
        c.new_path(); c.move_to(mx - nx * w * .6, my - ny * w * .6); c.line_to(mx + nx * w * .6, my + ny * w * .6); c.stroke()
    ang0 = math.atan2(dy, dx)
    for j, (da, ln) in enumerate(((-.7, .16), (-.25, .2), (.35, .17), (.8, .13))):
        a = ang0 + da + .08 * math.sin(t * 2.2 + j)
        bx, by = p1[0] - dx / L * .02 * j, p1[1] - dy / L * .02 * j
        tx, ty = bx + math.cos(a) * ln, by + math.sin(a) * ln
        c.new_path(); c.move_to(bx, by)
        mx, my = (bx + tx) / 2, (by + ty) / 2
        px, py = -math.sin(a) * ln * .22, math.cos(a) * ln * .22
        c.curve_to(mx + px, my + py, tx, ty, tx, ty)
        c.curve_to(tx, ty, mx - px, my - py, bx, by)
        c.close_path()
        _fill(c, P, LEAF, mx, my, ln, line=BAMBOO_D)


# ------------------------------------------------------------------ head (front 3/4)
def _head(c, P, hx, hy, R, pose, t, yaw):
    emo = pose.get("emo", "smug")
    look = pose.get("look", (.5, 0))
    blink = pose.get("blink", 0.)
    chew = pose.get("chew", 0.)
    f = clamp(.35 + .45 * yaw, -.9, .9)                 # how far the face features sit toward +x
    blk = P.black()
    # ears (behind the head)
    for ex, ey in ((-.70, -.78), (.62, -.84)):
        exx = hx + (ex - f * .18) * R
        ell(c, exx, hy + ey * R, .34 * R, .32 * R)
        _fill(c, P, blk, exx, hy + ey * R, .34 * R)
        ell(c, exx, hy + ey * R + .03 * R, .17 * R, .15 * R)
        c.set_source_rgba(*P.black(.16), 1); c.fill()
    # head: wider than tall, cheeks full
    _blob(c, P, [(hx, hy, R * 1.02, R * .90, 0), (hx + f * .12 * R, hy + .22 * R, R * .92, R * .70, 0)],
          P.white(), hx, hy, R * 1.1, line=(.55, .52, .58))
    _spec(c, hx - .42 * R, hy - .55 * R, .30 * R, .55, -.5)
    # eye patches (slanted down outward: the smug panda look) + eyes
    for side in (-1, 1):
        persp = 1 - .35 * f * side                       # the far side (side=+1 when f>0) is narrower
        ex = hx + (f * .42 + side * .40 * (1 - .12 * abs(f))) * R
        ey = hy + .02 * R
        rot = -side * .30
        ell(c, ex, ey + .03 * R, .27 * R * persp, .20 * R, rot)
        c.set_source_rgb(*blk); c.fill_preserve()
        c.set_source_rgb(*dark(blk, .5)); c.set_line_width(P.lw); c.stroke()
        # the eye: white almond with brown iris
        er = .125 * R * persp
        open_ = 1 - blink
        lid = {"smug": .45, "sleepy": .62, "focused": .3, "happy": .2, "neutral": .12}.get(emo, .2)
        lid = clamp(lid + .15 * P.age, 0, .8)
        if open_ > .08:
            c.save()
            ell(c, ex + .02 * R * side, ey, er * 1.05, er * .95 * open_)
            c.clip()
            ell(c, ex + .02 * R * side, ey, er * 1.05, er * .95)
            c.set_source_rgb(*WHITE); c.fill()
            ix = ex + .02 * R * side + look[0] * er * .35
            iy = ey + look[1] * er * .3 + .1 * er
            ell(c, ix, iy, er * .62, er * .66)
            c.set_source_rgb(*C("8a4a1c")); c.fill()
            ell(c, ix, iy, er * .32, er * .34)
            c.set_source_rgb(.05, .04, .05); c.fill()
            ell(c, ix - er * .2, iy - er * .25, er * .16, er * .14)
            c.set_source_rgb(1, 1, 1); c.fill()
            # upper lid (black fur) — flat for smug, tilted down toward the nose
            if lid > 0:
                top = ey - er * .95
                c.new_path()
                c.move_to(ex - er * 1.4, top - er)
                c.line_to(ex + er * 1.4, top - er)
                yo = top + 2 * er * .95 * lid
                c.line_to(ex + er * 1.4, yo + side * er * .22 * (1 if emo == "smug" else 0))
                c.line_to(ex - er * 1.4, yo - side * er * .22 * (1 if emo == "smug" else 0))
                c.close_path(); c.set_source_rgb(*blk); c.fill()
            c.restore()
        else:
            c.new_path(); c.move_to(ex - er, ey); c.curve_to(ex - er * .3, ey + er * .5, ex + er * .3, ey + er * .5, ex + er, ey)
            c.set_source_rgb(*WHITE); c.set_line_width(P.lw * 1.4); c.stroke()
        # brow (white fur arc above the patch); old age: bushy white tufts
        bw = 1 + 1.2 * P.age
        c.new_path()
        bx0, bx1 = ex - side * .02 * R - .16 * R, ex - side * .02 * R + .16 * R
        tilt = {"smug": .10, "focused": .12, "happy": -.04, "neutral": 0, "sleepy": .05}.get(emo, 0) * side
        by = ey - .27 * R
        c.move_to(bx0, by + tilt * R * (1 if side < 0 else -1) * -1)
        c.curve_to(bx0 + .1 * R, by - .06 * R, bx1 - .1 * R, by - .06 * R, bx1, by - tilt * R * (1 if side < 0 else -1) * -1)
        c.set_source_rgba(*dark(P.white(), .45), .9); c.set_line_width(P.lw * 1.6 * bw); c.stroke()
        if P.age > .05:
            for j in range(4):
                tx = bx0 + (bx1 - bx0) * (j + .5) / 4
                c.new_path(); c.move_to(tx, by - .01 * R); c.line_to(tx + side * .05 * R, by - .09 * R * P.age - .02 * R)
                c.set_source_rgba(.97, .97, .97, P.age); c.set_line_width(P.lw * 1.8); c.stroke()
    # cheeks
    for side in (-1, 1):
        cx = hx + (f * .45 + side * .62) * R
        ell(c, cx, hy + .34 * R, .14 * R, .08 * R)
        c.set_source_rgba(*PINK, .45); c.fill()
    # muzzle (cream, toward the face side), nose, smirk
    mx, my = hx + f * .55 * R, hy + .36 * R
    ell(c, mx, my, .30 * R, .22 * R)
    mcol = mix(CREAM, (.80, .78, .80), .65 * P.age)
    _fill(c, P, mcol, mx, my, .3 * R, line=(.70, .66, .70))
    if P.age > .05:                                      # grey muzzle speckles
        import random
        rnd = random.Random(7)
        for _ in range(16):
            a, r = rnd.uniform(0, math.tau), rnd.uniform(.1, .95)
            c.new_path(); c.arc(mx + math.cos(a) * r * .27 * R, my + .03 * R + math.sin(a) * r * .18 * R, .016 * R, 0, math.tau)
            c.set_source_rgba(.55, .53, .57, .7 * P.age); c.fill()
    nx, ny = mx + .03 * R, my - .07 * R
    c.new_path()
    c.move_to(nx - .13 * R, ny - .05 * R)
    c.curve_to(nx - .1 * R, ny - .11 * R, nx + .1 * R, ny - .11 * R, nx + .13 * R, ny - .05 * R)
    c.curve_to(nx + .1 * R, ny + .06 * R, nx + .03 * R, ny + .09 * R, nx, ny + .09 * R)
    c.curve_to(nx - .03 * R, ny + .09 * R, nx - .1 * R, ny + .06 * R, nx - .13 * R, ny - .05 * R)
    c.close_path()
    c.set_source_rgb(*BLACK); c.fill()
    _spec(c, nx - .03 * R, ny - .05 * R, .05 * R, .7, 0)
    # mouth
    c.set_source_rgb(*dark(BLACK, .2)); c.set_line_width(P.lw * 1.5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    mo = .04 * R * chew
    c.new_path(); c.move_to(nx, ny + .09 * R); c.line_to(nx, ny + .14 * R + mo); c.stroke()
    if emo == "smug":
        c.new_path(); c.move_to(nx - .12 * R, ny + .17 * R + mo)
        c.curve_to(nx - .05 * R, ny + .21 * R + mo, nx + .05 * R, ny + .18 * R + mo, nx, ny + .14 * R + mo)
        c.stroke()
        c.new_path(); c.move_to(nx, ny + .14 * R + mo)
        c.curve_to(nx + .08 * R, ny + .20 * R + mo, nx + .17 * R, ny + .16 * R + mo, nx + .22 * R, ny + .07 * R + mo)
        c.stroke()
    elif emo == "happy":
        c.new_path(); c.move_to(nx - .16 * R, ny + .13 * R)
        c.curve_to(nx - .1 * R, ny + .28 * R + mo, nx + .1 * R, ny + .28 * R + mo, nx + .16 * R, ny + .13 * R)
        c.close_path(); c.set_source_rgb(*C("5a1f2a")); c.fill()
    else:
        for sd in (-1, 1):
            c.new_path(); c.move_to(nx, ny + .14 * R + mo)
            c.curve_to(nx + sd * .05 * R, ny + .19 * R + mo, nx + sd * .11 * R, ny + .18 * R + mo, nx + sd * .14 * R, ny + .14 * R + mo)
            c.stroke()
    if chew > .05:                                       # bamboo bits at the mouth corner
        c.set_source_rgb(*BAMBOO); c.set_line_width(P.lw * 2.2)
        c.new_path(); c.move_to(nx + .14 * R, ny + .15 * R); c.line_to(nx + .22 * R, ny + .12 * R + .03 * R * chew); c.stroke()
    if P.age > .05:                                      # whiskery grey tufts on the cheeks
        for side in (-1, 1):
            for j in range(3):
                x0 = hx + (f * .4 + side * (.78 + .05 * j)) * R
                y0 = hy + (.30 + .12 * j) * R
                c.new_path(); c.move_to(x0, y0); c.line_to(x0 + side * .12 * R, y0 + .03 * R)
                c.set_source_rgba(.75, .74, .77, P.age); c.set_line_width(P.lw * 1.5); c.stroke()


# ------------------------------------------------------------------ upright body (sit / stand), front 3/4
def _robe_torso(c, P, cx, top, bot, wtop, wbot, f, t):
    """Red kung-fu robe torso (trapezoid with round shoulders + belly), gold standing collar, gold piping and frog
    buttons down the front, gold hem."""
    c.new_path()
    c.move_to(cx - wtop, top + .08)
    c.curve_to(cx - wtop, top - .02, cx - wtop * .6, top - .05, cx, top - .05)
    c.curve_to(cx + wtop * .6, top - .05, cx + wtop, top - .02, cx + wtop, top + .08)
    c.curve_to(cx + wbot * 1.12, top + (bot - top) * .55, cx + wbot * 1.05, bot - .02, cx + wbot, bot)
    c.curve_to(cx + wbot * .5, bot + .035, cx - wbot * .5, bot + .035, cx - wbot, bot)
    c.curve_to(cx - wbot * 1.05, bot - .02, cx - wbot * 1.12, top + (bot - top) * .55, cx - wtop, top + .08)
    c.close_path()
    path = c.copy_path()
    _fill(c, P, RED, cx, (top + bot) / 2, (bot - top) * .8, line=RED_D)
    # cloth folds
    c.save(); c.append_path(path); c.clip()
    c.set_source_rgba(*RED_D, .55); c.set_line_width(P.lw * 1.3)
    for k in (-.55, .45):
        c.new_path(); c.move_to(cx + k * wbot, bot - .02)
        c.curve_to(cx + k * wbot * .9, bot - .1, cx + k * wtop * .8, top + .2, cx + k * wtop * .7, top + .16); c.stroke()
    # gold hem
    c.new_path(); c.move_to(cx - wbot * 1.2, bot - .012)
    c.curve_to(cx - wbot * .5, bot + .023, cx + wbot * .5, bot + .023, cx + wbot * 1.2, bot - .012)
    c.set_source_rgb(*GOLD); c.set_line_width(.032); c.stroke()
    # front opening: gold piping (shifted to the face side) + frog buttons
    ox = cx + f * wtop * .45
    c.new_path(); c.move_to(ox, top + .02); c.curve_to(ox + .03, top + .2, ox + .03, bot - .15, ox + .01, bot + .02)
    c.set_source_rgb(*GOLD_D); c.set_line_width(.028); c.stroke()
    c.new_path(); c.move_to(ox, top + .02); c.curve_to(ox + .03, top + .2, ox + .03, bot - .15, ox + .01, bot + .02)
    c.set_source_rgb(*GOLD); c.set_line_width(.016); c.stroke()
    for j, yy in enumerate((top + .14, top + .26, top + .38)):
        if yy > bot - .06:
            break
        xx = ox + .025
        c.new_path(); c.move_to(xx - .07, yy); c.line_to(xx + .07, yy)
        c.set_source_rgb(*GOLD_D); c.set_line_width(.03); c.stroke()
        c.new_path(); c.move_to(xx - .07, yy); c.line_to(xx + .07, yy)
        c.set_source_rgb(*GOLD); c.set_line_width(.016); c.stroke()
        for sd in (-1, 1):
            ell(c, xx + sd * .075, yy, .018, .018)
            _fill(c, P, GOLD, xx + sd * .075, yy, .02, shade=False, line=GOLD_D)
    c.restore()


def _collar(c, P, cx, y, w, f):
    """Gold mandarin collar: a standing band around the neck, open at the front (gap on the face side)."""
    gx = cx + f * w * .45
    for sd in (-1, 1):
        c.new_path()
        x_out = cx + sd * w
        c.move_to(gx + sd * .018, y + .035)
        c.curve_to(gx + sd * .02, y + .05, x_out - sd * .05, y + .03, x_out, y - .01)
        c.line_to(x_out - sd * .005, y - .075)
        c.curve_to(x_out - sd * .06, y - .04, gx + sd * .03, y - .03, gx + sd * .018, y - .045)
        c.close_path()
        _fill(c, P, GOLD, cx, y - .02, w, line=GOLD_D)
        c.new_path(); c.move_to(gx + sd * .03, y - .005)
        c.curve_to(gx + sd * .05, y, x_out - sd * .07, y - .01, x_out - sd * .02, y - .04)
        c.set_source_rgba(*mix(GOLD, (1, 1, 1), .5), .8); c.set_line_width(P.lw); c.stroke()


def _upright(c, P, pose, t, d):
    mode = pose.get("mode", "sit")
    yaw = pose.get("yaw", 0.)
    f = clamp(.35 + .45 * yaw, -.9, .9)
    nod = pose.get("nod", 0.)
    stand = mode == "stand"
    stance = pose.get("stance", False) and stand
    breath = .008 * math.sin(t * 2.1)
    lift = .30 if stand else 0.                            # hips this much higher when standing
    hip_y = -.20 - lift
    wav = pose.get("wave", 0.)
    blk = P.black()
    rig = {}
    # ---- legs
    if stand:
        spread = .24 if stance else .14
        bend = .07 if stance else .02
        for sd in (1, -1):                                  # far leg first
            hx_, fx = sd * .14, sd * spread + (.05 if sd > 0 and stance else 0)
            knee = ((hx_ + fx) / 2 + sd * bend, hip_y + .17)
            _limb(c, P, (hx_, hip_y + .02), knee, .26, blk)
            _limb(c, P, knee, (fx, -.07), .23, blk)
            ell(c, fx + .03 * sd, -.05, .14, .065)
            _fill(c, P, blk, fx + .03 * sd, -.05, .14)
    # ---- body (white belly / bum under the robe)
    body_cy = hip_y - .10
    _blob(c, P, [(0, body_cy, .34, .28, 0), (.01, hip_y - .33, .27, .26, 0)], P.white(), 0, body_cy - .1, .45,
          line=(.55, .52, .58))
    top = hip_y - .52 + breath
    _robe_torso(c, P, .01, top, hip_y - .02, .26, .33, f, t)
    # ---- sitting hind legs: forward, soles toward us
    if not stand:
        for sd in (1, -1):
            hx_, fx, fy = sd * .17, sd * .33, -.07
            _limb(c, P, (hx_, -.17), (fx, fy), .22, blk)
            sx, sy = fx + sd * .02, fy + .005
            ell(c, sx, sy, .10, .12, sd * .3)
            _fill(c, P, blk, sx, sy, .12)
            ell(c, sx, sy + .02, .055, .05, sd * .3)
            c.set_source_rgb(*PAD); c.fill()
            for j in (-1, 0, 1):
                ell(c, sx + j * .04 + sd * .005, sy - .065 + abs(j) * .012, .02, .018)
                c.set_source_rgb(*PAD); c.fill()
    # ---- head
    R = .25
    hx = .02 + f * .03 + nod * .03
    hy = top - .21 + nod * .06
    # neck shadow
    ell(c, hx, top + .02, .17, .05); c.set_source_rgba(0, 0, 0, .18); c.fill()
    _collar(c, P, .01, top + .04, .17, f)
    # ---- arms
    sh_f, sh_n = (.22, top + .1), (-.22, top + .1)
    paws = dict(pose.get("paws") or {})
    if pose.get("bamboo"):
        bite = pose.get("bite", 0.)
        mouth = (hx + .17, hy + .13)                       # mouth corner on the face side
        tip = (lerp(.30, mouth[0], bite), lerp(top + .12, mouth[1], bite))
        tail = (tip[0] - .40, tip[1] + .36)                # leafy end hangs down over the lap
        rz = pose.get("raise", 0.)                         # bamboo lifted up like a trophy (copies Ben's cheer)
        if rz > 0:
            tip = (lerp(tip[0], .40, rz), lerp(tip[1], top + .02, rz))
            tail = (lerp(tail[0], .52, rz), lerp(tail[1], top - .58, rz))
            paws["f"] = (lerp(tip[0], tail[0], .18), lerp(tip[1], tail[1], .18))
            paws.setdefault("n", (-.17, hip_y - .03))
        paws.setdefault("f", (lerp(tip[0], tail[0], .36), lerp(tip[1], tail[1], .36)))
        paws.setdefault("n", (lerp(tip[0], tail[0], .66), lerp(tip[1], tail[1], .66)))
    elif stance:
        paws.setdefault("f", (.50, top + .02))
        paws.setdefault("n", (.16, top + .16))
    else:
        paws.setdefault("f", (.20, hip_y - .02))
        paws.setdefault("n", (-.17, hip_y - .03))
    if wav > 0:
        sw = .07 * math.sin(t * 9)
        up = clamp(wav * 1.5)
        paws["n"] = (lerp(paws["n"][0], -.34 + sw, up), lerp(paws["n"][1], top - .3, up))
    pw_f = _arm(c, P, sh_f, paws["f"], bend=1 if (stance or pose.get("bamboo")) else -1)
    nodr = nod * .25
    c.save(); c.translate(hx, hy + R); c.rotate(-nodr * 0); c.translate(-hx, -hy - R)
    _head(c, P, hx, hy, R, pose, t, yaw)
    c.restore()
    if pose.get("bamboo"):                                 # over the face: the cut end sits in the mouth corner
        _bamboo(c, P, tip, tail, t)
        _paw(c, P, *pw_f, .14 * .62, P.black())           # far paw grips over the stalk
        rig["bamboo"] = (tip, tail)
    pw_n = _arm(c, P, sh_n, paws["n"], bend=1 if not wav else -1)
    rig.update(head=(hx, hy, R), paws={"f": pw_f, "n": pw_n})
    return rig


def lerp(a, b, k):
    return a + (b - a) * k


# ------------------------------------------------------------------ walk (side view, all fours)
WALK_T = 1.05                     # seconds per gait cycle
STRIDE = .34                      # units per half cycle of foot contact
DUTY = .62


def walk_phase(t):
    return (t / WALK_T) % 1.


def walk_dx(t0, t1):
    """Units travelled between t0 and t1 (feet locked: body speed = stride / stance time)."""
    v = STRIDE / (DUTY * WALK_T)
    return v * (t1 - t0)


def _foot(ph):
    """Foot x offset (units, + forward) and lift for one leg at phase ph."""
    ph %= 1.
    if ph < DUTY:
        q = ph / DUTY
        return STRIDE * (.5 - q), 0.
    q = (ph - DUTY) / (1 - DUTY)
    return STRIDE * (-.5 + q), .07 * math.sin(math.pi * q)


def _walker(c, P, pose, t):
    ph = pose.get("phase", walk_phase(t))
    blk = P.black()
    nod = pose.get("nod", 0.)
    bob = .012 * math.sin(ph * math.tau * 2)
    by = -.47 + bob
    hips, shs = (-.28, by + .10), (.28, by + .08)
    legs = (("hf", shs, ph + .5, True), ("bf", hips, ph, True), ("hn", shs, ph, False), ("bn", hips, ph + .5, False))
    # far legs (darker) behind the body
    for name, root, p_, far in legs[:2]:
        fx, lift = _foot(p_)
        col = dark(blk, .25)
        ft = (root[0] + fx, -.04 - lift)
        knee = ((root[0] + ft[0]) / 2 + (.03 if name[0] == "b" else -.02), (root[1] + ft[1]) / 2)
        _limb(c, P, root, knee, .22, RED if name[0] == "h" else col)
        _limb(c, P, knee, ft, .19, col)
        ell(c, ft[0] + .035, ft[1] + .005, .11, .05); _fill(c, P, col, ft[0], ft[1], .1)
    # body: white rump, red robe over the back and chest
    _blob(c, P, [(0, by, .47, .27, 0), (-.30, by + .02, .24, .24, 0)], P.white(), 0, by, .5, line=(.55, .52, .58))
    c.save()
    c.new_path(); c.rectangle(-.16, by - .4, 1, .8); c.clip()
    _blob(c, P, [(.02, by - .005, .46, .265, 0)], RED, 0, by, .5, line=RED_D)
    c.restore()
    c.new_path(); c.move_to(-.15, by - .24); c.curve_to(-.19, by - .05, -.19, by + .12, -.15, by + .24)
    c.set_source_rgb(*GOLD); c.set_line_width(.03); c.stroke()
    # near legs
    for name, root, p_, far in legs[2:]:
        fx, lift = _foot(p_)
        ft = (root[0] + fx, -.04 - lift)
        knee = ((root[0] + ft[0]) / 2 + (.03 if name[0] == "b" else -.02), (root[1] + ft[1]) / 2)
        _limb(c, P, root, knee, .24, RED if name[0] == "h" else blk)
        if name[0] == "h":
            c.save(); c.translate(knee[0], knee[1]); c.new_path(); c.rectangle(-.125, -.022, .25, .044)
            _fill(c, P, GOLD, 0, 0, .1, shade=False, line=GOLD_D); c.restore()
        _limb(c, P, knee, ft, .21, blk)
        ell(c, ft[0] + .04, ft[1] + .005, .12, .055); _fill(c, P, blk, ft[0], ft[1], .11)
    # head (side view) + collar
    hx, hy = .60, by - .08 + nod * .08
    ell(c, .44, by - .03, .13, .19, -.5); _fill(c, P, P.white(), .44, by - .03, .2, line=(.55, .52, .58))
    c.save(); c.translate(.45, by - .04); c.rotate(-.45)
    c.new_path(); c.rectangle(-.028, -.19, .056, .38); _fill(c, P, GOLD, 0, 0, .2, line=GOLD_D); c.restore()
    R = .21
    ell(c, hx - .12, hy - .19, .075, .07); _fill(c, P, blk, hx - .12, hy - .19, .08)      # ear
    _blob(c, P, [(hx, hy, R, R * .9, 0), (hx + .13, hy + .06, .13, .095, 0)], P.white(), hx, hy, R * 1.1,
          line=(.55, .52, .58))
    _spec(c, hx - .06, hy - .12, .06, .5, -.5)
    ell(c, hx + .07, hy - .01, .08, .055, -.35); c.set_source_rgb(*blk); c.fill()        # eye patch
    ell(c, hx + .085, hy - .015, .026, .028)
    c.set_source_rgb(*WHITE); c.fill()
    ell(c, hx + .093, hy - .012, .016, .018); c.set_source_rgb(.05, .04, .05); c.fill()
    c.new_path(); c.move_to(hx + .05, hy - .045); c.line_to(hx + .12, hy - .03)
    c.set_source_rgb(*blk); c.set_line_width(.018); c.stroke()                           # half lid (smug)
    ell(c, hx + .24, hy + .04, .035, .028); c.set_source_rgb(*BLACK); c.fill()          # nose
    c.new_path(); c.move_to(hx + .23, hy + .08); c.curve_to(hx + .2, hy + .11, hx + .15, hy + .11, hx + .12, hy + .08)
    c.set_source_rgb(*BLACK); c.set_line_width(P.lw * 1.4); c.stroke()
    ell(c, hx + .02, hy + .07, .05, .03); c.set_source_rgba(*PINK, .45); c.fill()
    if P.age > .05:
        ell(c, hx + .17, hy + .07, .08, .05); c.set_source_rgba(.7, .68, .72, .6 * P.age); c.fill()
    return {"head": (hx, hy, R), "paws": {}}


# ------------------------------------------------------------------ public
def draw_panda(c, x, y_floor, s, pose=None, t=0., d=1):
    pose = pose or {}
    P = _P(c, s, pose.get("age", 0.))
    mode = pose.get("mode", "sit")
    c.save()
    # contact shadow
    c.save(); c.translate(x, y_floor + 2); c.scale(1, .16)
    rr = (.55 if mode == "walk" else .42) * s
    g = cairo.RadialGradient(0, 0, 0, 0, 0, rr)
    g.add_color_stop_rgba(0, 0, 0, 0, .30); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.new_path(); c.arc(0, 0, rr, 0, 7); c.fill(); c.restore()
    c.translate(x, y_floor); c.scale(s * d, s)
    lean = pose.get("lean", 0.)
    if lean:
        c.rotate(lean)
    rig = _walker(c, P, pose, t) if mode == "walk" else _upright(c, P, pose, t, d)
    c.restore()

    def W(p):
        return (x + p[0] * s * d, y_floor + p[1] * s)
    hx, hy, R = rig["head"]
    top = {"walk": .86, "sit": SIT_H, "stand": SIT_H + .30}[mode]
    wdt = {"walk": .8, "sit": .5, "stand": .5}[mode]
    out = {"head": (*W((hx, hy)), R * s), "paws": {k: W(v) for k, v in rig.get("paws", {}).items()},
           "box": (x - wdt * s, y_floor - top * s, x + wdt * s, y_floor)}
    return out


# ------------------------------------------------------------------ shot helpers
def eat(t, seed=0., period=2.4):
    """Idle bamboo eating: the stalk goes up to the mouth, a few chews, down again."""
    ph = ((t + seed) / period) % 1.
    bite = clamp(math.sin(math.pi * clamp(ph / .7)) * 1.25)
    chew = (.5 + .5 * math.sin(t * 14)) if bite > .75 else 0.
    return dict(mode="sit", bamboo=True, bite=bite, chew=chew)


def depth_s(y, y_mark, h_mark, horizon, k=.50):
    """Panda unit size at floor y, from a reference person height h_mark at y_mark and the set's horizon."""
    return size_for(h_mark * (y - horizon) / (y_mark - horizon), k)


def blink_at(t, seed=0.):
    ph = (t * .37 + seed) % 1.
    return 1. if ph < .035 else 0.


def panda(k, x, y, s, pose, d=1):
    """Draw the panda in a shot painter (k = nv_kit.Ctx); blink added; returns the rig."""
    p = dict(pose)
    p.setdefault("blink", blink_at(k.t, x * .001))
    return draw_panda(k.c, x, y, s, p, k.t, d)
