"""C1 helpers (loC1 2026-12-20) for shots_c01 … shots_c04: word cues, animals (dog, cats), props the plates must not
bake because a shot animates them (park bench that cracks, kettle + steam, limbo bar, hot dogs, napkin flag, hands for
rock-paper-scissors / thumb war, LOSER BEN sign, Rosie's math pad), the rewind whoosh, the memory tint, kid builds.
All sizes in metres through m = px per metre at that depth (lo_kit.sc_at(stage, y) * PPM)."""
import math
import random

import cairo

import ifnlib as I
import cast as CA
import lo_kit as KT
import lo_fx as FX
import motionqa as MQ
from lo_sets import box, oval, poly, line, INK

PPM = CA.PPM
ease, clamp = I.ease, I.clamp


# ------------------------------------------------------------------ timing
def words(k):
    return [(a, b, w.lower().strip(".,!?…;:\"'")) for a, b, w in k.shot.line.get("words", ())]


def cue(k, word, n=0, fb=0.):
    """seconds since the n-th occurrence of `word` in this line (negative before it). fb = fallback line fraction."""
    hits = [a for a, _, w in words(k) if w == word]
    if len(hits) > n:
        return k.t - hits[n]
    ln = k.shot.line
    return k.t - (ln["t0"] + fb * (ln["t1"] - ln["t0"]))


def m_at(stage, y):
    return KT.sc_at(stage, y) * PPM


def kid(height=1.05, head=1.18):
    """a child version of a cast build (memories: Ben at 5 / 10, Omar small)."""
    return dict(CA.BUILD["kid_small"], height=height, head_scale=head)


# ------------------------------------------------------------------ drawing basics
def _np(c):
    c.new_path()


def fillc(c, col, a=1.):
    c.set_source_rgba(*I.C(col), a)
    c.fill()


def ink(c, col, lw, a=1., keep=False):
    r = I.C(col)
    c.set_source_rgba(*r, a)
    c.fill_preserve()
    c.set_source_rgba(*I.mix(r, I.C(INK), .5), a)
    c.set_line_width(lw)
    c.stroke_preserve() if keep else c.stroke()


def E(c, x, y, rx, ry, col, lw, rot=0., a=1.):
    _np(c)
    I.ell(c, x, y, max(rx, .1), max(ry, .1), rot)
    ink(c, col, lw, a)


def pill(c, a, b, w, col, lw):
    """capsule from point a to point b, width w (legs, tails)."""
    _np(c)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    ln = math.hypot(b[0] - a[0], b[1] - a[1])
    c.save(); c.translate(*a); c.rotate(ang)
    I.rrect(c, -w / 2, -w / 2, ln + w, w, w / 2)
    c.restore()
    ink(c, col, lw)


def eye(c, x, y, r, look=(0., 0.), blink=0.):
    if blink > .6:
        line(c, [(x - r, y), (x + r, y)], "1d1a22", max(1.5, r * .35))
        return
    _np(c); I.ell(c, x, y, r, r * (1 - blink)); fillc(c, "ffffff")
    _np(c); I.ell(c, x + look[0] * r * .4, y + look[1] * r * .4, r * .55, r * .55 * (1 - blink)); fillc(c, "1d1a22")
    _np(c); I.ell(c, x + look[0] * r * .4 - r * .18, y + look[1] * r * .4 - r * .2, r * .17, r * .17); fillc(c, "ffffff")


# ------------------------------------------------------------------ dog (neighbour's golden dog, ~0.6 m at the shoulder)
DOG = dict(body="e0a35a", dark="b9773a", belly="f6d6a4", nose="2a2227")


def dog(c, x, floor, m, d=1, t=0., run=0., sit=0., look=0., wag=1., mouth=0., frisbee=None, blink=0., head_up=0.,
        jump=0., col=DOG):
    """side-view dog (~0.75 m to the ear tips at m = px/m), paws on `floor`, facing d. run 0..1 gallop, sit 0..1,
    head_up 0..1 (looking at the sky), look 1 = face turned to camera, frisbee = colour of a frisbee in its mouth.
    Returns the nose point."""
    s = m * .01                                  # 1 unit = 1 cm
    lw = max(1.5, 1.4 * s) / s
    c.save(); c.translate(x, floor - jump * m); c.scale(d * s, s)
    ph = t * 15 * run
    bob = -abs(math.sin(ph)) * 5 * run
    a = -.5 * sit
    cy = -44 + 4 * sit + bob
    ca, sa = math.cos(a), math.sin(a)
    R = lambda px, py: (px * ca - py * sa, cy + px * sa + py * ca)
    sh, hip = R(24, -2), R(-28, 6)
    dark, body = col["dark"], col["body"]
    # far legs
    for k_, base in enumerate((hip, sh)):
        sw = math.sin(ph + k_ * math.pi) * .6 * run
        if sit and k_ == 0:
            pill(c, (base[0] + 4, base[1]), (base[0] + 22, -3), 8, dark, lw)
        else:
            pill(c, (base[0] + 4, base[1]), (base[0] + 4 + math.sin(sw) * 20, -4), 8, dark, lw)
    # tail
    wg = math.sin(t * 13) * .6 * wag
    tx, ty = R(-38, -6)
    _np(c); c.move_to(tx, ty)
    c.curve_to(tx - 14, ty - 10 + 8 * wg, tx - 22, ty - 26 - 6 * wg, tx - 16 + 10 * wg, ty - 40)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(9)
    c.set_source_rgba(*I.mix(I.C(body), I.C(INK), .5)); c.stroke_preserve()
    c.set_line_width(6.5); c.set_source_rgba(*I.C(body)); c.stroke()
    # body
    c.save(); c.translate(0, cy); c.rotate(a)
    _np(c); I.rrect(c, -42, -16, 82, 32, 16); ink(c, body, lw)
    _np(c); I.ell(c, 2, 8, 26, 7); fillc(c, col["belly"], .9)
    c.restore()
    if sit:
        E(c, hip[0] + 4, hip[1] - 2, 17, 15, body, lw)                # haunch
    # near legs
    for k_, base in enumerate((hip, sh)):
        sw = math.sin(ph + k_ * math.pi + 1.6) * .6 * run
        if sit and k_ == 0:
            pill(c, (base[0] + 2, base[1] + 4), (base[0] + 24, -3), 9, body, lw)
        else:
            pill(c, base, (base[0] + math.sin(sw) * 20, -4 - max(0, math.sin(sw)) * 5), 9, body, lw)
    # head
    hx, hy = sh[0] + 16, sh[1] - 28 - 6 * head_up
    c.save(); c.translate(hx, hy); c.rotate(-.8 * head_up)
    pill(c, (-12, 18), (-4, 0), 16, body, lw)                       # neck
    E(c, 0, 0, 17, 15, body, lw)
    E(c, 17, 5, 12, 8, col["belly"], lw)                            # muzzle
    E(c, 28, 1, 4.5, 3.8, col["nose"], lw * .6)
    if mouth > 0:
        _np(c); c.move_to(18, 10); c.line_to(30, 10 + 7 * mouth); c.line_to(14, 13); c.close_path()
        fillc(c, "c2475a")
    if frisbee:
        FX.frisbee(c, 24, 12, 100, tilt=.38, col=frisbee)
    eye(c, 5 if not look else 2, -4, 4.2, (.5, -.3 if head_up else 0.), blink)
    if look:
        eye(c, -8, -4, 4.2, (.3, 0.), blink)
    _np(c); c.move_to(-10, -11); c.curve_to(-20, -10, -22, 8, -15, 14); c.curve_to(-8, 8, -5, -4, -10, -11)
    ink(c, dark, lw)                                                  # ear
    c.restore()
    c.restore()
    co, si = math.cos(-.8 * head_up), math.sin(-.8 * head_up)
    nx, ny = hx + 30 * co, hy + 30 * si
    return x + d * nx * s, floor - jump * m + ny * s


# ------------------------------------------------------------------ cat (~0.3 m sitting)
CATS = {"ginger": dict(body="f0a24e", dark="c9772c", belly="fbe3c4"),
        "grey": dict(body="8c8c96", dark="6a6a74", belly="d9d9de")}


def cat(c, x, floor, m, d=1, t=0., sit=1., look=0., blink=0., squint=0., kind="ginger", tail=1., yawn=0.,
        fur=0.):
    """sitting (sit=1) or standing cat, facing d. look=1: face to camera (both eyes). squint: narrowed staring eyes.
    fur 0..1 = fur standing up (scared/angry). Returns the head (x, y, r)."""
    col = CATS[kind]
    s = m * .01
    lw = max(1.3, 1.2 * s) / s
    c.save(); c.translate(x, floor); c.scale(d * s, s)
    sw = math.sin(t * 2.2) * tail
    _np(c); c.move_to(-14, -4)
    c.curve_to(-34, -2, -40 + 6 * sw, -24, -30 + 8 * sw, -40)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(7.5)
    c.set_source_rgba(*I.mix(I.C(col["body"]), I.C(INK), .5)); c.stroke_preserve()
    c.set_line_width(5); c.set_source_rgba(*I.C(col["body"])); c.stroke()
    if sit:
        _np(c); c.move_to(-16, 0); c.curve_to(-20, -26, -8, -40, 6, -38)
        c.curve_to(18, -34, 18, -12, 14, 0); c.close_path(); ink(c, col["body"], lw)
        _np(c); I.ell(c, 4, -14, 6, 12); fillc(c, col["belly"], .9)
        for px in (0, 9):
            E(c, px, -2, 5, 3, col["body"], lw * .8)
        hx, hy = 5, -46
    else:
        ph = t * 14
        for k, bx in enumerate((-12, 14, -16, 10)):
            a = math.sin(ph + k * 1.5) * .0
            pill(c, (bx, -16), (bx + a, -2), 6, col["dark"] if k < 2 else col["body"], lw)
        _np(c); I.rrect(c, -22, -30, 46, 18, 9); ink(c, col["body"], lw)
        hx, hy = 26, -36
    if fur:
        for j in range(9):
            a = math.pi * (1.05 + .9 * j / 8)
            line(c, [(hx - 6 + 22 * math.cos(a), hy + 10 + 20 * math.sin(a)),
                     (hx - 6 + (22 + 7 * fur) * math.cos(a), hy + 10 + (20 + 7 * fur) * math.sin(a))], col["dark"],
                 2.2)
    for ex_ in (-8, 8):
        _np(c); c.move_to(hx + ex_ - 6, hy - 6); c.line_to(hx + ex_ * 1.15, hy - 19); c.line_to(hx + ex_ + 6 * (ex_ > 0) - 2,
                                                                                               hy - 4)
        c.close_path(); ink(c, col["body"], lw)
    E(c, hx, hy, 12.5, 11, col["body"], lw)
    E(c, hx + 4 * (1 - look), hy + 5, 5.5, 3.5, col["belly"], lw * .5)
    _np(c); I.ell(c, hx + 4 * (1 - look), hy + 2.5, 1.8, 1.3); fillc(c, "d9667a")
    if yawn > 0:
        E(c, hx + 4 * (1 - look), hy + 7 + 2 * yawn, 3.2, 4.5 * yawn, "a8374c", lw * .4)
    eyes = (hx - 4, hx + 4) if look else (hx + 6,)
    for ex in eyes:
        if squint > 0 and blink < .6:
            _np(c); I.ell(c, ex, hy - 2, 3.2, 3.2 * (1 - .6 * squint)); fillc(c, "d8e86a")
            _np(c); I.ell(c, ex + .5, hy - 2, .9, 2.6 * (1 - .6 * squint)); fillc(c, "1d1a22")
        elif blink > .6:
            line(c, [(ex - 3, hy - 2), (ex + 3, hy - 2)], "1d1a22", 1.4)
        else:
            _np(c); I.ell(c, ex, hy - 2, 3.2, 3.4); fillc(c, "d8e86a")
            _np(c); I.ell(c, ex + .5, hy - 2, 1.1, 2.8); fillc(c, "1d1a22")
    for sgn in (-1, 1):
        line(c, [(hx + 4, hy + 4), (hx + 4 + sgn * 14, hy + 1 + sgn * 2)], "fff8ee", .9)
    c.restore()
    return x + d * hx * s, floor + hy * s, 12.5 * s


# ------------------------------------------------------------------ park bench (Pim's bench; cracks in half)
def bench(c, x, floor, m, crack=0., t=0., col="d9823e", qa=True, seat_h=.45):
    """park bench 1.7 m wide, seat .45 m, back .85 m. crack 0..1: splits in the middle, both halves fold in.
    Returns the seat top y (unsplit). Registers the seat for motion QA."""
    s = m
    seat_y = floor - seat_h * s
    lw = max(1.5, .012 * s)
    halves = ((-1, x - .85 * s, x), (1, x, x + .85 * s))
    for side, x0, x1 in halves:
        c.save()
        if crack > 0:
            px = x + side * .85 * s
            c.translate(px, floor); c.rotate(-side * .32 * ease(crack)); c.translate(-px, -floor)
            c.translate(0, .12 * s * ease(crack))
        for lx in (x0 + .08 * s, x1 - .08 * s) if side < 0 else (x0 + .08 * s, x1 - .08 * s):
            if abs(lx - x) < .1 * s and crack > 0:
                continue
            _np(c); c.rectangle(lx - .025 * s, seat_y, .05 * s, seat_h * s); ink(c, "3c3f4a", lw)
        for j in range(3):                                   # back slats
            _np(c); I.rrect(c, x0, seat_y - .38 * s + j * .12 * s, x1 - x0, .08 * s, .02 * s); ink(c, col, lw)
        _np(c); I.rrect(c, x0, seat_y - .04 * s, x1 - x0, .07 * s, .02 * s); ink(c, col, lw)
        if crack > 0:                                        # splintered ends
            ex = x0 if side > 0 else x1
            for j in range(4):
                yy = seat_y - .36 * s + j * .1 * s
                poly(c, [(ex, yy), (ex - side * .05 * s, yy + .02 * s), (ex, yy + .05 * s)], "f2c48a", lw * .6)
        c.restore()
    if qa and crack < .05 and hasattr(MQ, "seat"):
        MQ.seat(c, x - .85 * s, x + .85 * s, seat_y - .04 * s)
    return seat_y - .04 * s


# ------------------------------------------------------------------ kettle on the stove + steam
def kettle(c, x, base, m, t=0., boil=0., col="ef8a6b"):
    s = m
    lw = max(1.5, .01 * s)
    _np(c); c.move_to(x - .11 * s, base); c.curve_to(x - .13 * s, base - .16 * s, x + .13 * s, base - .16 * s,
                                                     x + .11 * s, base); c.close_path(); ink(c, col, lw)
    _np(c); c.move_to(x + .1 * s, base - .06 * s); c.line_to(x + .2 * s, base - .15 * s); c.line_to(x + .2 * s,
                                                                                                   base - .12 * s)
    c.line_to(x + .11 * s, base - .03 * s); ink(c, col, lw)
    _np(c); c.arc(x, base - .14 * s, .07 * s, math.pi, 0); c.set_line_width(.016 * s)
    c.set_source_rgb(*I.C("3a2f3e")); c.stroke()
    E(c, x, base - .125 * s, .03 * s, .012 * s, "3a2f3e", lw * .6)
    if boil > 0:                                       # steam puffs from the spout
        rnd = random.Random(3)
        for j in range(10):
            ph = (t * .9 + j / 10) % 1
            px = x + .2 * s + ph * .25 * s + math.sin(ph * 6 + j) * .04 * s
            py = base - .15 * s - ph * .5 * s
            _np(c); I.ell(c, px, py, (.02 + .05 * ph) * s, (.02 + .05 * ph) * s)
            fillc(c, "ffffff", .75 * boil * (1 - ph) * rnd.uniform(.6, 1))


def steam(c, x, y, m, t, a=1., n=8, seed=1):
    rnd = random.Random(seed)
    for j in range(n):
        ph = (t * .6 + j / n) % 1
        px = x + math.sin(ph * 5 + j) * .04 * m + rnd.uniform(-.03, .03) * m
        py = y - ph * .3 * m
        _np(c); I.ell(c, px, py, (.015 + .03 * ph) * m, (.015 + .03 * ph) * m)
        fillc(c, "ffffff", .55 * a * (1 - ph))


# ------------------------------------------------------------------ hot dogs, napkin, limbo bar
def hotdog(c, x, y, m, rot=0., bite=0.):
    s = m
    c.save(); c.translate(x, y); c.rotate(rot)
    lw = max(1., .006 * s)
    _np(c); I.rrect(c, -.09 * s, -.012 * s, .18 * s, .035 * s, .017 * s); ink(c, "f2c06d", lw)
    _np(c); I.rrect(c, -.1 * s, -.028 * s, .2 * s, .026 * s, .013 * s); ink(c, "c7503a", lw)
    line(c, [(-.07 * s + i * .028 * s, -.02 * s + (.004 * s if i % 2 else -.004 * s)) for i in range(6)], "f7d23a",
         .006 * s)
    if bite > 0:                                       # a bite out of the right end
        c.set_operator(cairo.OPERATOR_CLEAR) if False else None
        _np(c); I.ell(c, .1 * s, -.012 * s, .03 * s * bite, .03 * s * bite); fillc(c, "fbf3e8")
    c.restore()


def plate_of_dogs(c, x, y, m, n=8, eaten=0):
    s = m
    E(c, x, y, .2 * s, .04 * s, "f6f4ef", max(1., .006 * s))
    k = 0
    for row in range(3):
        for j in range(4 - row):
            if k >= n - eaten:
                return
            hotdog(c, x + (j - (3 - row) / 2) * .085 * s, y - .02 * s - row * .03 * s, m * .85, .1 * (j - 1.5))
            k += 1


def napkin_flag(c, hx, hy, m, t, a=1.):
    """white napkin held up by one corner at the hand (hx, hy): surrender flag that flutters."""
    s = m
    w = .26 * s
    pts = []
    for j in range(9):
        u = j / 8
        pts.append((hx + u * w * .2 - .02 * s, hy - .02 * s - u * w * .1 + .015 * s * math.sin(t * 9 + u * 4)))
    _np(c)
    c.move_to(hx, hy)
    for j in range(9):
        u = j / 8
        c.line_to(hx + u * w, hy - .03 * s + .02 * s * math.sin(t * 9 + u * 5) * u)
    for j in range(9):
        u = 1 - j / 8
        c.line_to(hx + u * w * .95, hy + .2 * s + .02 * s * math.sin(t * 9 + u * 5 + 1) * u)
    c.close_path(); ink(c, "fbfbf8", max(1., .007 * s), a)


def limbo_stand(c, x, floor, m, top):
    s = m
    _np(c); c.rectangle(x - .02 * s, top, .04 * s, floor - top); ink(c, "f2b733", max(1., .007 * s))
    E(c, x, floor, .1 * s, .02 * s, "3a2f3e", max(1., .006 * s))
    for j in range(6):
        y = floor - .4 * s - j * .14 * s
        if y > top:
            line(c, [(x - .03 * s, y), (x + .03 * s, y)], "8a6a2a", .008 * s)


def limbo_bar(c, x0, y0, x1, y1, m):
    s = m
    lw = max(1., .006 * s)
    ang = math.atan2(y1 - y0, x1 - x0)
    ln = math.hypot(x1 - x0, y1 - y0)
    c.save(); c.translate(x0, y0); c.rotate(ang)
    for j in range(8):
        _np(c); c.rectangle(j * ln / 8, -.015 * s, ln / 8, .03 * s)
        c.set_source_rgb(*I.C("ef6a4d" if j % 2 else "fff4dc")); c.fill()
    _np(c); c.rectangle(0, -.015 * s, ln, .03 * s); c.set_source_rgb(*I.C("6a3a2a")); c.set_line_width(lw); c.stroke()
    c.restore()


# ------------------------------------------------------------------ hands (close-ups: RPS, thumb war, cupped bird)
SKIN = "1d1a22"           # the IFN cast has glossy black hands


def _glossy(c, x, y, rx, ry, rot=0.):
    _np(c); I.ell(c, x, y, rx, ry, rot)
    g = cairo.RadialGradient(x - rx * .35, y - ry * .4, 1, x, y, max(rx, ry) * 1.1)
    g.add_color_stop_rgb(0, .32, .3, .36); g.add_color_stop_rgb(.5, .12, .11, .14); g.add_color_stop_rgb(1, .05, .05, .07)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgb(0, 0, 0); c.set_line_width(max(1, rx * .05)); c.stroke()


def hand_shape(c, x, y, r, kind="rock", d=1, ang=0.):
    """big glossy close-up hand at (x, y) radius r: rock (fist), paper (flat, 4 fingers + thumb), scissors (2 fingers),
    thumb (fist with the thumb up)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(d, 1)
    if kind == "paper":
        for j in range(4):
            fx = -.45 * r + j * .3 * r
            _glossy(c, fx + .25 * r, -.95 * r + abs(j - 1.5) * .08 * r, .13 * r, .42 * r, -.08 + j * .05)
        _glossy(c, -.75 * r, -.15 * r, .14 * r, .36 * r, -.9)
        _glossy(c, 0, 0, .62 * r, .55 * r)
    elif kind == "scissors":
        _glossy(c, -.05 * r, -.9 * r, .13 * r, .5 * r, -.25)
        _glossy(c, .3 * r, -.88 * r, .13 * r, .5 * r, .25)
        _glossy(c, 0, 0, .55 * r, .5 * r)
    else:
        _glossy(c, 0, 0, .55 * r, .5 * r)
        for j in range(4):
            line(c, [(-.3 * r + j * .2 * r, -.42 * r), (-.3 * r + j * .2 * r, -.2 * r)], "3a3640", max(1, .04 * r))
        if kind == "thumb":
            _glossy(c, -.1 * r, -.62 * r, .14 * r, .3 * r, .1)
    c.restore()


# ------------------------------------------------------------------ signs, pads
def sign_board(c, x, y, w, h, text, col="fff4dc", txt="d9503f", rot=0., size=None):
    c.save(); c.translate(x, y); c.rotate(rot)
    _np(c); I.rrect(c, -w / 2, -h / 2, w, h, h * .08); ink(c, col, max(2, h * .03))
    KT.text(c, text, 0, 0, size or h * .5, txt)
    c.restore()


def math_pad(c, x, y, w, k, t):
    """Rosie's notepad: the ×10 ladder written line by line (k 0..1 = how much is written)."""
    h = w * 1.3
    c.save(); c.translate(x, y); c.rotate(-.06)
    _np(c); I.rrect(c, -w / 2, -h / 2, w, h, w * .04); ink(c, "fffdf4", max(2, w * .012))
    for j in range(7):
        line(c, [(-w * .42, -h * .32 + j * h * .11), (w * .42, -h * .32 + j * h * .11)], "bcd6ee", max(1, w * .006))
    for j in range(5):
        line(c, [(-w * .52 + j * w * .26 + w * .02, -h / 2 - w * .03), (-w * .52 + j * w * .26 + w * .02, -h / 2 + w * .03)],
             "8a8a96", max(1.5, w * .02))
    rows = ["1 loss = x10", "2 = x100", "3 = x1,000", "4 = x10,000", "…"]
    n = k * len(rows)
    for j, s in enumerate(rows):
        if n <= j:
            break
        c.save()
        c.rectangle(-w * .45, -h * .45 + j * h * .11 * 1.0 + h * .02, w * .9 * clamp(n - j), h * .2)
        c.clip()
        KT.text(c, s, -w * .4, -h * .35 + j * h * .11 + h * .06, w * .085, "2a4b8c", "l")
        c.restore()
    c.restore()


# ------------------------------------------------------------------ the rewind whoosh (c01_n6) + memory tint
def rewind(c, t, k, seed=4):
    """screen-space: white streaks racing right→left + a bright wash; k 0..1 strength."""
    if k <= 0:
        return
    rnd = random.Random(seed)
    c.set_source_rgba(1, .97, .9, .55 * k); c.paint()
    for j in range(60):
        y = rnd.uniform(0, 1080)
        x = (rnd.uniform(0, 2600) + t * rnd.uniform(2400, 3600)) % 2600 - 300
        ln = rnd.uniform(200, 600) * k
        _np(c); c.move_to(x, y); c.line_to(x - ln, y)
        c.set_source_rgba(1, 1, 1, .8 * k * rnd.uniform(.4, 1)); c.set_line_width(rnd.uniform(2, 7)); c.stroke()


def memory_frame(c, a=1.):
    """screen-space warm vignette that marks a memory (c02_n2–n4 flashbacks): soft sepia edges, rounded."""
    g = cairo.RadialGradient(960, 540, 300, 960, 540, 1150)
    g.add_color_stop_rgba(0, 1, .9, .7, 0)
    g.add_color_stop_rgba(.7, 1, .86, .6, .12 * a)
    g.add_color_stop_rgba(1, .55, .35, .2, .55 * a)
    c.set_source(g); c.paint()


# ------------------------------------------------------------------ THUMP on a spoken word (every loss)
THUMPW = {}          # action -> (word, n, delay s)  — the heartbeat fires when the narrator says `word`


def _word_t(line, word, n=0):
    hits = [a for a, _, w in line.get("words", ()) if w.lower().strip(".,!?…;:\"'") == word]
    return hits[n] if len(hits) > n else None


def thump_age(k):
    """seconds since this action's thump (None if the action has none / the word is missing)."""
    spec = THUMPW.get(k.a)
    if not spec:
        return None
    word, n, delay = spec
    if word is None:
        return k.u - delay
    w = _word_t(k.shot.line, word, n)
    return None if w is None else k.t - w - delay


def thump(k, rig, kk=1.):
    age = thump_age(k)
    if age is None or age < 0 or age > 1.6:
        return age
    x, y = KT.chest(rig)
    h = rig.get("h", 8 * rig["head"][2])
    k.post.append(lambda: FX.thump(k.c, x, y, h, age, kk))
    return age


def thump_rattle(k, prop, src, seed=0, amp=4., hop=0.):
    age = thump_age(k)
    if age is None or age < 0:
        return 0., 0., 0.
    return FX.thump_rattle(age, prop, src, seed, amp, hop)


def thump_cam(cam, shot, u):
    spec = THUMPW.get(shot.action)
    if not spec:
        return cam
    from filmkit.core import FPS
    word, n, delay = spec
    if word is None:
        age = u - delay
    else:
        w = _word_t(shot.line, word, n)
        if w is None:
            return cam
        age = shot.start / FPS + u - w - delay
    _, dy = FX.thump_cam(age)
    return dict(cam, cy=cam["cy"] + dy / cam["z"])
