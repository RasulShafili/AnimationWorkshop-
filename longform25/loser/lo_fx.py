"""loser — in-world FX + props kit (helper loB, 2026-12-20).

Every effect is drawn PER FRAME from its own age (seconds since the event; < 0 = not started) — nothing is baked.
Conventions
- World px, the film's 1920x1080 stage. `m` = px per metre (lo_cast.PPM ~ 251.7 at scale 1). Props have real sizes.
- `age` = seconds since the event, `t` = free-running seconds for loops (sway, shimmer, spin).
- `d` = +1 right / -1 left. Text is never mirrored (faces that flip redraw their text unflipped).
- Colours: warm summer suburb (cream, apricot, leaf greens, pool aqua) + night arena (navy 141c3c / gold e8b84a).
Animated things that live in a plate (fridge, oak, cube, car, cake, tent) must be ABSENT from the plate: draw them here.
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

PPM = 365 / 1.45                                           # = lo_cast.PPM (kept local: no cast import needed)
INK = "221e2a"
NAVY, NAVY2, GOLD, GOLD2 = "141c3c", "26305f", "e8b84a", "ffe08a"
ORANGE, ORANGE_D, LCD = "ff8524", "9d3f1b", "d6e8ba"      # Rosie's watch = same colours as lo_cast._watch
FONT = I.FONT
clamp, ease = I.clamp, I.ease


# ------------------------------------------------------------------ core helpers
def C(col, a=None):
    if isinstance(col, str):
        return I.C(col, a)
    return tuple(col[:3]) if a is None else (*col[:3], a)


def dk(col, t=.3):
    return I.dark(C(col), t)


def lt(col, t=.3):
    return I.mix(C(col), (1, 1, 1), t)


def paint(c, col, lw, a=1., line=None, keep=False):
    """fill the current path + a thin darker outline of its own colour (house look)."""
    c.set_source_rgba(*C(col), a)
    c.fill_preserve()
    c.set_source_rgba(*(C(line) if line else dk(col, .35)), a)
    c.set_line_width(lw)
    c.stroke_preserve() if keep else c.stroke()


def grad_fill(c, x0, y0, x1, y1, stops, a=1.):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for u, col in stops:
        g.add_color_stop_rgba(u, *C(col), a)
    c.set_source(g)
    c.fill_preserve()


def glow(c, x, y, r, col, a=1.):
    if r <= 0 or a <= 0:
        return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *C(col), a)
    g.add_color_stop_rgba(.45, *C(col), a * .35)
    g.add_color_stop_rgba(1, *C(col), 0)
    c.set_source(g)
    c.new_path()
    c.arc(x, y, r, 0, math.tau)
    c.fill()


def line(c, pts, col, w, a=1., cap=cairo.LINE_CAP_ROUND):
    c.new_path()
    c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.set_source_rgba(*C(col), a)
    c.set_line_width(w)
    c.set_line_cap(cap)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke()


def poly(c, pts):
    c.new_path()
    c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path()


def smooth(c, pts, closed=True):
    """Catmull-Rom through the points."""
    n = len(pts)
    c.new_path()
    c.move_to(*pts[0])
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0, p1 = pts[(i - 1) % n if closed else max(i - 1, 0)], pts[i]
        p2, p3 = pts[(i + 1) % n], pts[(i + 2) % n if closed else min(i + 2, n - 1)]
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                   p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if closed:
        c.close_path()


def star(c, x, y, r, k=.3, n=4, rot=0.):
    c.new_path()
    for i in range(2 * n):
        rr = r if i % 2 == 0 else r * k
        a = rot + i * math.pi / n - math.pi / 2
        (c.move_to if i == 0 else c.line_to)(x + math.cos(a) * rr, y + math.sin(a) * rr)
    c.close_path()


def sparkle(c, x, y, r, a=1., col="fff6d8"):
    if a <= 0 or r <= 0:
        return
    glow(c, x, y, r * 1.6, col, .5 * a)
    star(c, x, y, r, .22)
    c.set_source_rgba(*C(col), a)
    c.fill()


def text(c, s, x, y, size, col, anchor="c", font=FONT, a=1.):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    e = c.text_extents(s)
    dx = {"l": 0, "c": -e.x_advance / 2, "r": -e.x_advance}[anchor]
    c.move_to(x + dx, y)
    c.set_source_rgba(*C(col), a)
    c.show_text(s)
    return e.x_advance


def text_w(c, s, size, font=FONT):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    return c.text_extents(s).x_advance


def seg(t, a, b):
    return clamp((t - a) / (b - a)) if b > a else float(t >= a)


def hsv(h, s, v):
    h = (h % 1) * 6
    i = int(h)
    f = h - i
    p, q, r = v * (1 - s), v * (1 - s * f), v * (1 - s * (1 - f))
    return [(v, r, p), (q, v, p), (p, v, r), (p, q, v), (r, p, v), (v, p, q)][i % 6]


def rattle(age, seed=0, amp=4., hop=0., dur=.55):
    """(dx, dy, rot) for a prop hit by a thump / ripple; damped jitter, optional little hop (px)."""
    if age < 0 or age > dur + .5:
        return 0., 0., 0.
    rnd = random.Random(seed)
    ph = rnd.uniform(0, 6)
    fr = rnd.uniform(26, 34)
    k = math.exp(-age * 7) * (1 - seg(age, dur, dur + .5))
    dx = amp * k * math.sin(fr * age + ph)
    dy = -abs(amp * .6 * k * math.sin(fr * 1.3 * age + ph))
    if hop:
        u = age / .32
        if u < 1:
            dy -= hop * 4 * u * (1 - u)
    return dx, dy, .05 * k * math.sin(fr * .8 * age + ph * 2) * (amp / 4)


# ================================================================== 1. ROSIE'S CALCULATOR WATCH
_SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc",
        "7": "abc", "8": "abcdefg", "9": "abcdfg", "-": "g", " ": "", "E": "adefg"}


def fmt(n, prefix="x"):
    """watch text: fmt(10) = 'x10', fmt(10_000_000) = 'x10,000,000', fmt(1) = 'x1' (back to normal)."""
    return f"{prefix}{n:,}"


def _cells(s):
    """split a display string into calculator cells [(char, comma_after)]."""
    s=str(s)
    prefix="x" if s.startswith(("x","×")) else ""
    digits=s[len(prefix):].replace(",","")
    if digits.isdigit():
        s=fmt(int(digits),prefix)
    out = []
    for ch in s:
        if ch in ",." and out:
            out[-1] = (out[-1][0], True)
        else:
            out.append((ch, False))
    return out


def _seg_digit(c, ch, x, y, w, h, col, ghost=None, a=1.):
    """7-segment glyph, box (x, y, w, h), upright. 'x' = multiply sign."""
    t = w * .22                                  # segment thickness
    sh = 0.
    segs = {"a": ((t * .6, 0), (w - t * .6, 0), "h"), "g": ((t * .6, h / 2), (w - t * .6, h / 2), "h"),
            "d": ((t * .6, h), (w - t * .6, h), "h"), "f": ((0, t * .6), (0, h / 2 - t * .3), "v"),
            "b": ((w, t * .6), (w, h / 2 - t * .3), "v"), "e": ((0, h / 2 + t * .3), (0, h - t * .6), "v"),
            "c": ((w, h / 2 + t * .3), (w, h - t * .6), "v")}
    def draw_seg(name, colr, aa):
        (x0, y0), (x1, y1), kind = segs[name]
        # tilt: shift x by shear * (h - y)
        def q(px, py):
            return (x + px + (h - py) * sh, y + py)
        hw = t / 2
        if kind == "h":
            pts = [q(x0, y0), q(x0 + hw, y0 - hw), q(x1 - hw, y1 - hw), q(x1, y1), q(x1 - hw, y1 + hw), q(x0 + hw, y0 + hw)]
        else:
            pts = [q(x0, y0), q(x0 + hw, y0 + hw), q(x1 + hw, y1 - hw), q(x1, y1), q(x1 - hw, y1 - hw), q(x0 - hw, y0 + hw)]
        poly(c, pts)
        c.set_source_rgba(*C(colr), aa)
        c.fill()
    if ghost:
        for n in "abcdefg":
            draw_seg(n, ghost, .07)
    if ch == "x":
        cx, cy, r = x + w * .5 + h * .5 * sh, y + h * .55, w * .36
        line(c, [(cx - r, cy - r), (cx + r, cy + r)], col, t * .9, a)
        line(c, [(cx - r, cy + r), (cx + r, cy - r)], col, t * .9, a)
        return
    if a > 0:
        for n in _SEG.get(ch, ""):
            draw_seg(n, col, a)


def lcd(c, x, y, w, h, frm, to=None, k=1., lit=0., cells=None, ink=INK, bg=LCD):
    """Calculator LCD window (x, y, w, h). Shows `frm` rolling into `to` (odometer roll, right to left, k 0..1).
    lit > 0 = backlight flash. Number of cells = max length (or `cells`)."""
    to = frm if to is None else to
    A, B = _cells(frm), _cells(to)
    n = max(len(A), len(B), cells or 6)
    A = [(" ", False)] * (n - len(A)) + A
    B = [(" ", False)] * (n - len(B)) + B
    c.save()
    I.rrect(c, x, y, w, h, h * .12)
    bgc = I.mix(C(bg), (.93, 1, .78), clamp(lit) * .6)
    c.set_source_rgb(*bgc)
    c.fill_preserve()
    c.save()
    c.clip()
    if lit > 0:
        glow(c, x + w / 2, y + h / 2, w * .7, "f4ffd0", .5 * lit)
    # inner shade along the top (the glass sits in the case)
    c.rectangle(x, y, w, h * .14)
    c.set_source_rgba(0, 0, 0, .1)
    c.fill()
    # Reserve separate gutters for thousands separators. Keep every segment
    # inside its own cell, including the stroke on the top and bottom bars.
    pad=h*.14
    comma=[a[1] or b[1] for a,b in zip(A,B)]
    cw=min((w-2*pad)/(n+.31*sum(comma)),h*.60)
    gw=cw*.69
    gh=min(h*.61,gw*1.76)
    top=y+(h-gh)*.5
    px=x+w-pad-cw*(n+.31*sum(comma))
    step=gh+gw*.32
    for i,((a0,c0),(b0,c1)) in enumerate(zip(A,B)):
        j=n-1-i
        kk=1. if k>=1 else ease(clamp((k-.32*j/max(1,n-1))/.68))
        gx=px+(cw-gw)*.5
        if kk<=0 or kk>=1 or a0==b0:
            _seg_digit(c,b0 if kk>=1 else a0,gx,top,gw,gh,ink)
        else:
            c.save()
            c.rectangle(px,top-(step-gh)/2,cw,step)
            c.clip()
            _seg_digit(c,a0,gx,top-kk*step,gw,gh,ink)
            _seg_digit(c,b0,gx,top+(1-kk)*step,gw,gh,ink)
            c.restore()
        px+=cw
        if (c0 if kk<.5 else c1):
            cx=px+.155*cw
            cy=top+gh
            line(c,[(cx,cy-.055*cw),(cx,cy+.035*cw),(cx-.085*cw,cy+.145*cw)],ink,.115*cw)
        if comma[i]:
            px+=.31*cw
    c.restore()
    c.restore()


def watch_face(c, cx, cy, w, frm, to=None, k=1., lit=0., ang=0., label=True):
    """Calculator watch case, centre (cx, cy), case width w px. Big orange case, LCD, 5x3 rubber keys."""
    h = w * .82
    lw = max(1., w * .018)
    c.save()
    c.translate(cx, cy)
    c.rotate(ang)
    # shadow
    I.rrect(c, -w / 2 + w * .02, -h / 2 + w * .035, w, h, w * .16)
    c.set_source_rgba(0, 0, 0, .18)
    c.fill()
    I.rrect(c, -w / 2, -h / 2, w, h, w * .16)
    grad_fill(c, 0, -h / 2, 0, h / 2, ((0, "ffa04a"), (.55, ORANGE), (1, "ef6d12")))
    c.set_source_rgb(*C(ORANGE_D))
    c.set_line_width(lw)
    c.stroke()
    # bezel highlight
    I.rrect(c, -w / 2 + lw * 2, -h / 2 + lw * 2, w - lw * 4, h * .2, w * .12)
    c.set_source_rgba(1, 1, 1, .18)
    c.fill()
    # side buttons
    for s in (-1, 1):
        I.rrect(c, s * w / 2 - (w * .035 if s > 0 else w * .0), -h * .2, w * .035, h * .14, w * .01)
        paint(c, "e0661a", lw * .6)
    # LCD frame
    fx, fy, fw, fh = -w * .41, -h * .37, w * .82, h * .36
    I.rrect(c, fx - w * .02, fy - w * .02, fw + w * .04, fh + w * .04, w * .05)
    paint(c, "3a2c2a", lw * .6)
    lcd(c, fx, fy, fw, fh, frm, to, k, lit)
    if label:
        text(c, "CALC-10", -w * .39, -h * .405 + 0, w * .045, "fff1dc", "l", a=.9)
    # keys
    for j in range(3):
        for i in range(5):
            kx, ky = -w * .41 + i * w * .171, h * .07 + j * h * .135
            I.rrect(c, kx, ky + w * .008, w * .135, h * .1, w * .03)
            c.set_source_rgba(0, 0, 0, .25)
            c.fill()
            I.rrect(c, kx, ky, w * .135, h * .1, w * .03)
            col = "ffd2a6" if (i, j) != (4, 2) else "ffe9c9"
            paint(c, col, lw * .5, line="c0601f")
    for i, ch in enumerate("x+-="):
        text(c, ch, -w * .41 + (i + 1) * w * .171 + w * .0675, h * .07 + 2 * h * .135 + h * .078, w * .06, "8a3a14")
    c.restore()


def wrist_watch(c, x, y, w, frm, to=None, k=1., lit=0., ang=0., strap="ef6d12", strap_len=None):
    """Watch on a wrist seen from above. (x, y) = face centre, ang = forearm angle (watch face turns with it).
    Draws the strap ends sticking out above and below the face (the wrist itself is the shot's)."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    sw = w * .58
    L = strap_len or w * 1.56
    I.rrect(c, -sw / 2, -L / 2, sw, L, sw * .2)
    paint(c, strap, max(1., w * .016))
    for v in (-.42, .42):
        I.ell(c, 0, v * L, w * .035, w * .035)
        c.set_source_rgba(*dk(strap, .45), 1)
        c.fill()
    c.restore()
    watch_face(c, x, y, w, frm, to, k, lit, ang)


def watch_roll_k(age, dur=1.1):
    """standard roll timing: holds 0.15 s, rolls `dur`, settles."""
    return ease(seg(age, .15, .15 + dur))


def watch_insert(c, W, H, age, frm, to=None, t=0., bg="arena", sleeve="ee7fb0", dur=1.1):
    """Full-frame insert of Rosie's wrist + watch. age = seconds since the insert starts; the roll starts at .15 s.
    bg: 'arena' (navy + gold bokeh), 'kitchen' (warm morning), 'park' (summer green), 'sunset'."""
    k = watch_roll_k(age, dur) if to else 1.
    settle = age - (.15 + dur) if to else -1
    lit = clamp(1 - settle / .5) if 0 <= settle else 0.
    # background
    pal = {"arena": (NAVY, NAVY2, [GOLD, "ffffff", "e86a5a", GOLD2]),
           "kitchen": ("f6d9a8", "fff2d6", ["ffffff", "ffd27a", "ffb889"]),
           "park": ("9fd18a", "e8f6c8", ["ffffff", "fff3b0", "cfeeb8"]),
           "sunset": ("f59a6a", "ffd48a", ["fff3c8", "ffffff", "ffb07a"])}[bg]
    c.rectangle(0, 0, W, H)
    grad_fill(c, 0, 0, 0, H, ((0, pal[1]), (1, pal[0])))
    c.new_path()
    rnd = random.Random(11)
    for i in range(26):
        bx, by, br = rnd.uniform(0, W), rnd.uniform(0, H * .75), rnd.uniform(.02, .07) * W
        drift = math.sin(t * .4 + i) * W * .006
        glow(c, bx + drift, by, br, pal[2][i % len(pal[2])], rnd.uniform(.2, .45))
    # forearm: sleeve from the left to the wrist, the hand ball beyond the watch (house hands = glossy balls)
    ang = -.16 + .012 * math.sin(t * 1.3)
    cx, cy = W * .46, H * .53
    ux, uy = math.cos(ang), math.sin(ang)
    sw = H * .66                                  # sleeve width (close-up: the camera is very near)
    ww = H * .52                                  # wrist width
    cuff = (cx - ux * H * .5, cy - uy * H * .5)
    hand = (cx + ux * H * .66, cy + uy * H * .66)
    I.tube(c, (cuff[0] + ux * sw * .05, cuff[1] + uy * sw * .05), hand, ww, (.12, .11, .14), sw * .02)
    line(c, [(cuff[0] + uy * ww * .3, cuff[1] - ux * ww * .3), (hand[0] + uy * ww * .3, hand[1] - ux * ww * .3)],
         "ffffff", ww * .05, .12)
    I.glossy_ball(c, *hand, H * .3)
    s0 = (cuff[0] - ux * W, cuff[1] - uy * W)
    line(c, [s0, cuff], dk(sleeve, .35), sw + sw * .04, cap=cairo.LINE_CAP_BUTT)
    line(c, [s0, (cuff[0] - ux * sw * .02, cuff[1] - uy * sw * .02)], sleeve, sw, cap=cairo.LINE_CAP_BUTT)
    c.save()                                      # cuff band (over the wrist start)
    c.translate(*cuff)
    c.rotate(ang)
    I.rrect(c, -sw * .26, -sw * .53, sw * .28, sw * 1.06, sw * .08)
    paint(c, dk(sleeve, .1), sw * .02)
    for i in range(5):
        line(c, [(-sw * .22 + i * sw * .05, -sw * .45), (-sw * .22 + i * sw * .05, sw * .45)], dk(sleeve, .25), sw * .01, .5)
    c.restore()
    wrist_watch(c, cx, cy, H * .56, frm, to, k, lit, ang, strap_len=ww * 1.04)
    if lit:
        for i in range(5):
            a = i * 1.3 + .4
            sparkle(c, cx + math.cos(a) * H * .34, cy + math.sin(a) * H * .24, H * .03 * lit, lit)


def wrist_watch_small(c, x, y, w, value, ang=0.):
    """tiny watch for wide shots (no roll): case + LCD only."""
    watch_face(c, x, y, w, value, None, 1., 0., ang, label=False)


# ================================================================== 2. THE THUMP
THUMP_SPEED = 1500.                              # px/s at m = PPM (ring speed for rattle delays)


def thump(c, x, y, h, age, k=1., beats=(0., .24)):
    """Deep heartbeat (lub-dub) from the chest at (x, y); h = the actor height px. Rings + a warm chest glow."""
    for b, t0 in enumerate(beats):
        a = age - t0
        if a < 0 or a > 1.1:
            continue
        s = 1. if b == 0 else .75
        glow(c, x, y, h * .28 * s, "ffcf7a", .55 * k * s * math.exp(-a * 9))
        for j in range(3):
            u = a - j * .07
            if u <= 0:
                continue
            p = 1 - (1 - min(1, u / .9)) ** 2.2
            r = h * (.08 + 1.25 * s * p)
            al = k * s * (1 - p) * (.75 - .2 * j)
            if al <= 0:
                continue
            wdt = h * .05 * (1 - p) + 2
            c.new_path()                                   # pressure band (air pushed outward)
            c.arc(x, y, r, 0, math.tau)
            c.set_source_rgba(1, .97, .86, al * .22)
            c.set_line_width(wdt * 2.4)
            c.stroke()
            c.new_path()                                   # dark leading edge
            c.arc(x, y, r + wdt * .9, 0, math.tau)
            c.set_source_rgba(.35, .12, .3, al * .35)
            c.set_line_width(wdt * .45)
            c.stroke()
            c.new_path()                                   # bright crest
            c.arc(x, y, r, 0, math.tau)
            c.set_source_rgba(*C("fff0c0"), al)
            c.set_line_width(wdt * .55)
            c.stroke()


def thump_arrival(dist_px, m=PPM):
    return dist_px / (THUMP_SPEED * m / PPM)


def thump_rattle(age, prop_xy, src_xy, seed=0, amp=4., hop=0., m=PPM):
    """rattle offset for a prop at prop_xy when the thump starts at src_xy (both beats)."""
    d = math.dist(prop_xy, src_xy)
    a = age - thump_arrival(d, m)
    dx, dy, r = rattle(a, seed, amp, hop)
    dx2, dy2, r2 = rattle(a - .24, seed + 9, amp * .6, hop * .5)
    return dx + dx2, dy + dy2, r + r2


def thump_cam(age, amp=7.):
    """camera offset (dx, dy) px for the two beats: short vertical bumps."""
    dy = 0.
    for t0, s in ((0, 1), (.24, .6)):
        a = age - t0
        if 0 <= a < .25:
            dy += amp * s * math.sin(a / .25 * math.pi * 3) * (1 - a / .25)
    return 0., dy


def mug(c, x, base_y, m, col="f2a65a", fill="7a4a2c", off=(0, 0, 0), slosh=0.):
    """coffee mug (9.5 cm) standing at (x, base_y); off = rattle offset; slosh tilts the liquid."""
    dx, dy, rot = off
    w, h = .085 * m, .095 * m
    lw = max(1., m * .004)
    c.save()
    c.translate(x + dx, base_y + dy)
    c.rotate(rot)
    I.ell(c, 0, 0, w * .55, w * .1)
    c.set_source_rgba(0, 0, 0, .15)
    c.fill()
    c.new_path()
    c.arc(w * .5, -h * .55, h * .22, -math.pi / 2, math.pi / 2)
    c.set_source_rgb(*dk(col, .35))
    c.set_line_width(h * .14)
    c.stroke()
    c.new_path()
    c.arc(w * .5, -h * .55, h * .22, -math.pi / 2, math.pi / 2)
    c.set_source_rgb(*C(col))
    c.set_line_width(h * .08)
    c.stroke()
    I.rrect(c, -w / 2, -h, w, h, w * .12)
    grad_fill(c, -w / 2, 0, w / 2, 0, ((0, lt(col, .15)), (1, dk(col, .08))))
    c.set_source_rgb(*dk(col, .35))
    c.set_line_width(lw)
    c.stroke()
    I.ell(c, 0, -h, w / 2, w * .13)
    paint(c, dk(col, .1), lw)
    I.ell(c, 0, -h + w * .02, w * .42, w * .09, slosh * .25)
    c.set_source_rgb(*C(fill))
    c.fill()
    if abs(slosh) > .05:
        line(c, [(-w * .3, -h + w * .02 - slosh * w * .05), (w * .3, -h + w * .02 + slosh * w * .05)], "c49a72", lw, .7)
    c.restore()


def cup_slosh(age, delay=0.):
    a = age - delay
    return 0. if a < 0 else math.exp(-a * 3) * math.sin(a * 18)


# ================================================================== 3. TOOTHPASTE / WALL / POOL
def toothpaste_tube(c, x, y, m, ang=0., squeeze=0., d=1):
    """tube held at its middle (x, y); the nozzle points along ang (d mirrors). Returns the nozzle point."""
    L, w = .19 * m, .045 * m
    lw = max(1., m * .0035)
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(d, 1)
    pinch = 1 - .55 * squeeze
    pts = [(-L * .5, -w * .55), (-L * .1, -w * .5 * (1 + .25 * squeeze)), (L * .05, -w * .5 * pinch),
           (L * .33, -w * .42), (L * .38, -w * .2), (L * .38, w * .2), (L * .33, w * .42),
           (L * .05, w * .5 * pinch), (-L * .1, w * .5 * (1 + .25 * squeeze)), (-L * .5, w * .55)]
    poly(c, pts)
    grad_fill(c, 0, -w / 2, 0, w / 2, ((0, "ffffff"), (.6, "eef4f6"), (1, "c9d8de")))
    c.set_source_rgb(*C("8aa3ad"))
    c.set_line_width(lw)
    c.stroke()
    # stripe + crimp
    c.save()
    poly(c, pts)
    c.clip()
    c.rectangle(-L * .5, -w * .12, L * .83, w * .24)
    c.set_source_rgb(*C("3fb7a8"))
    c.fill()
    c.rectangle(-L * .5, -w * .35, L * .83, w * .06)
    c.set_source_rgb(*C("e8443a"))
    c.fill()
    c.restore()
    I.rrect(c, -L * .56, -w * .6, L * .08, w * 1.2, w * .08)
    paint(c, "dfe7ea", lw)
    for i in range(4):
        line(c, [(-L * .55 + i * L * .02, -w * .55), (-L * .55 + i * L * .02, w * .55)], "9fb3ba", lw * .7)
    # cap removed: neck + nozzle
    I.rrect(c, L * .38, -w * .17, L * .1, w * .34, w * .05)
    paint(c, "f3f3f3", lw)
    c.restore()
    ca, sa = math.cos(ang), math.sin(ang)
    return (x + d * L * .48 * ca, y + d * L * .48 * sa)


def _ribbon(c, pts, w, a=1.):
    """striped toothpaste ribbon along a polyline: white with two mint stripes."""
    if len(pts) < 2:
        return
    for col, ww in (("7f98a2", w * 1.14), ("ffffff", w), ("2fae9e", w * .5), ("ffffff", w * .14)):
        line(c, pts, col, ww, a)
    # glossy edge
    line(c, [(px, py - w * .25) for px, py in pts], "ffffff", w * .12, .9 * a)


def paste_jet(c, p0, p1, age, m, speed=40., hold=.5, fade=.25):
    """straight jet from nozzle p0 to p1 (hit point). Head runs at `speed` m/s, stays `hold` s, then the tail
    leaves the nozzle and runs into p1. Draws speed streaks. Returns the age of the hit (or None)."""
    L = math.dist(p0, p1)
    v = speed * m
    if age < 0:
        return None
    head = min(L, age * v)
    t_hit = L / v
    tail = max(0., (age - t_hit - hold) * v)
    if tail >= L:
        return t_hit
    ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
    w = .03 * m
    a = [p0[0] + ux * tail, p0[1] + uy * tail]
    b = [p0[0] + ux * head, p0[1] + uy * head]
    wob = [(a[0] + (b[0] - a[0]) * i / 12 + -uy * math.sin(i * 1.7 + age * 40) * w * .06,
            a[1] + (b[1] - a[1]) * i / 12 + ux * math.sin(i * 1.7 + age * 40) * w * .06) for i in range(13)]
    _ribbon(c, wob, w)
    for i in range(5):                                         # speed streaks beside the jet
        u = (age * 3 + i * .23) % 1
        off = (i - 2) * w * 1.6
        s0 = tail + (head - tail) * u
        s1 = min(head, s0 + w * 6)
        line(c, [(p0[0] + ux * s0 - uy * off, p0[1] + uy * s0 + ux * off),
                 (p0[0] + ux * s1 - uy * off, p0[1] + uy * s1 + ux * off)], "ffffff", max(1, w * .12), .6 * (1 - u))
    return t_hit


def paste_arc(c, p0, p1, apex, age, m, dur=.9, w_m=.03):
    """paste flying on a parabola p0 -> p1 (apex = px above the straight line), head reaches p1 at `dur`.
    The ribbon is the last ~35 % of the path behind the head."""
    if age < 0:
        return
    def P(u):
        return (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u - 4 * apex * u * (1 - u))
    hd = min(1., age / dur)
    tl = max(0., hd - .35) if age < dur else min(1., .65 + (age - dur) / dur * 1.6)
    if tl >= 1:
        return
    pts = [P(tl + (hd - tl) * i / 20) for i in range(21)]
    _ribbon(c, pts, w_m * m)


def wall_hole(c, x, y, m, age, r_m=.035, d=1, tile="e9f3f2", grout="b9cdd0"):
    """hole punched through a tiled wall at (x, y). Cracks grow in .08 s, tile chips fly back toward -d, dust.
    Stays forever after (r_m = hole radius)."""
    if age < 0:
        return
    r = r_m * m
    rnd = random.Random(5)
    kk = ease(age / .08)
    # cracks
    for i in range(9):
        a = i * math.tau / 9 + rnd.uniform(-.25, .25)
        L = r * rnd.uniform(2.2, 4.2) * kk
        pts = [(x, y)]
        px, py = x, y
        for j in range(4):
            aa = a + rnd.uniform(-.35, .35)
            px += math.cos(aa) * L / 4
            py += math.sin(aa) * L / 4
            pts.append((px, py))
        line(c, pts, "5c6a70", max(1., r * .12), .85)
        line(c, [(q[0] + 1, q[1] + 1) for q in pts], "ffffff", max(1., r * .05), .5)
    # broken tile rim + dark hole + paste smear
    smooth(c, [(x + math.cos(a) * r * (1.25 + .25 * math.sin(a * 5)), y + math.sin(a) * r * (1.25 + .25 * math.sin(a * 5)))
               for a in [i * math.tau / 12 for i in range(12)]])
    paint(c, "cfd9db", max(1., r * .08), line="8a979b")
    I.ell(c, x, y, r, r)
    c.set_source_rgb(*C("2a2224"))
    c.fill()
    I.ell(c, x - r * .15, y + r * .2, r * .62, r * .55)
    c.set_source_rgb(*C("120e10"))
    c.fill()
    # paste smear on the rim
    c.new_path()
    c.arc(x, y, r * 1.05, math.pi * .9, math.pi * 1.6)
    c.set_source_rgb(*C("ffffff"))
    c.set_line_width(r * .3)
    c.stroke()
    c.new_path()
    c.arc(x, y, r * 1.05, math.pi * 1.0, math.pi * 1.4)
    c.set_source_rgb(*C("3fb7a8"))
    c.set_line_width(r * .1)
    c.stroke()
    # chips + dust
    if age < 1.2:
        for i in range(10):
            vx = -d * rnd.uniform(1.2, 3.5) * m
            vy = rnd.uniform(-2.5, .5) * m
            tt = age
            px, py = x + vx * tt, y + vy * tt + 4.9 * m * tt * tt
            s = r * rnd.uniform(.25, .5)
            c.save()
            c.translate(px, py)
            c.rotate(tt * rnd.uniform(-14, 14))
            poly(c, [(-s, -s * .6), (s * .8, -s * .5), (s * .5, s * .7), (-s * .7, s * .4)])
            paint(c, tile, max(1., s * .12), a=clamp(1 - (tt - .8) / .4))
            c.restore()
        for i in range(5):
            u = age / 1.2
            glow(c, x - d * (r * 2 + i * r * 1.2) * u, y + (i - 2) * r * .8 * u, r * (1.2 + 3 * u), "d8d2c8", .5 * (1 - u))


def wall_exit(c, x, y, m, age, d=1, wall="f3c79a"):
    """where the jet comes OUT of the outside wall (render / stucco): crack star + plaster crumbs falling."""
    if age < 0:
        return
    wall_hole(c, x, y, m, age, .03, -d, tile=wall)


def pool_splash(c, x, y, m, age, scale=1.):
    """splash where the paste lands in a pool at (x, y) (water surface). Crown + drops (.0-1.0 s),
    rings (to 3 s), then a white-mint curl of paste floats and bobs. Water seen at a low angle (rings flattened)."""
    if age < 0:
        return
    s = m * scale
    rnd = random.Random(3)
    # rings
    for j in range(4):
        a = age - j * .28
        if 0 < a < 3:
            u = a / 3
            rx = s * (.08 + .9 * (1 - (1 - u) ** 2))
            I.ell(c, x, y, rx, rx * .22)
            c.set_source_rgba(1, 1, 1, .75 * (1 - u))
            c.set_line_width(max(1., s * .012 * (1 - u)))
            c.stroke()
    # floating paste curl
    bob = math.sin(age * 2.2) * s * .006
    c.save()
    c.translate(x, y + bob)
    I.ell(c, 0, s * .005, s * .09, s * .018)
    c.set_source_rgba(0, .2, .3, .18)
    c.fill()
    pts = [(-s * .07, 0), (-s * .03, -s * .012), (s * .02, -s * .006), (s * .06, -s * .014)]
    _ribbon(c, pts, s * .02)
    c.restore()
    # crown
    if age < .6:
        u = age / .6
        hgt = s * .35 * math.sin(math.pi * min(1, u * 1.3)) * (1 - u * .3)
        for i in range(11):
            a = (i / 10 - .5) * 2.2
            bx = x + math.sin(a) * s * (.06 + .12 * u)
            line(c, [(bx, y), (bx + math.sin(a) * s * .05 * u, y - hgt * (1 - abs(a) * .3))], "dff6ff",
                 max(1., s * .02), .9 * (1 - u))
        I.ell(c, x, y, s * (.08 + .14 * u), s * (.02 + .03 * u))
        c.set_source_rgba(1, 1, 1, .85 * (1 - u))
        c.fill()
    # drops
    if age < 1.1:
        for i in range(18):
            vx = rnd.uniform(-1.4, 1.4) * s
            vy = -rnd.uniform(1.6, 3.4) * s
            px, py = x + vx * age, y + vy * age + 4.9 * s * age * age
            if py > y:
                continue
            r = s * rnd.uniform(.008, .016)
            I.ell(c, px, py, r, r * 1.3)
            c.set_source_rgba(*C("e8fbff"), .95)
            c.fill()


# ================================================================== 4. FRIDGE + DOOR
FRIDGE_W, FRIDGE_H = .72, 1.78


def fridge(c, x, floor, m, door="closed", light=1., t=0.):
    """fridge standing at x (left edge), feet on floor. door: 'closed' | 'gone' (door torn off: lit interior,
    broken hinge plates on the LEFT edge). Returns dict(handle=(x,y) of the closed door handle, hinge_top, hinge_bot)."""
    w, h = FRIDGE_W * m, FRIDGE_H * m
    lw = max(1., m * .005)
    top = floor - h
    I.ell(c, x + w / 2, floor, w * .55, m * .03)
    c.set_source_rgba(0, 0, 0, .18)
    c.fill()
    I.rrect(c, x, top, w, h, m * .06)
    grad_fill(c, x, 0, x + w, 0, ((0, "fbf8f2"), (.7, "eee8de"), (1, "d9d1c4")))
    c.set_source_rgb(*C("a79c8c"))
    c.set_line_width(lw)
    c.stroke()
    I.rrect(c, x + w * .05, floor - m * .07, w * .9, m * .05, m * .01)
    paint(c, "6d665e", lw)
    out = dict(handle=(x + w * .86, top + h * .42), hinge_top=(x + w * .02, top + h * .06),
               hinge_bot=(x + w * .02, top + h * .88))
    if door == "closed":
        fridge_door(c,*out["handle"],m,attached=True)
        return out
    # opening: interior
    ix, iy, iw, ih = x + w * .06, top + h * .04, w * .88, h * .86
    I.rrect(c, ix, iy, iw, ih, m * .03)
    grad_fill(c, 0, iy, 0, iy + ih, ((0, "f4fbff"), (1, "cfe3ee")))
    c.set_source_rgb(*C("9fb6c2"))
    c.set_line_width(lw)
    c.stroke()
    c.save()
    I.rrect(c, ix, iy, iw, ih, m * .03)
    c.clip()
    glow(c, ix + iw / 2, iy + ih * .08, iw * .9, "ffffff", .8 * light)
    # freezer
    I.rrect(c, ix + iw * .04, iy + ih * .02, iw * .92, ih * .22, m * .015)
    paint(c, "dfeaf2", lw)
    for i in range(3):
        I.rrect(c, ix + iw * (.1 + i * .28), iy + ih * .08, iw * .22, ih * .12, m * .01)
        paint(c, ("bfe3f0", "f2c6d8", "c9eac0")[i], lw)
    # shelves + food (summer-warm colours)
    for sy in (.42, .62, .8):
        I.rrect(c, ix, iy + ih * sy, iw, ih * .018, 2)
        c.set_source_rgba(.7, .85, .95, .9)
        c.fill()
    def item(px, sy, ww, hh, col, r=.15):
        I.rrect(c, ix + iw * px, iy + ih * sy - hh * m, ww * m, hh * m, ww * m * r)
        paint(c, col, lw)
    item(.06, .42, .09, .22, "ffffff", .1)                    # milk
    I.rrect(c, ix + iw * .06, iy + ih * .42 - .12 * m, .09 * m, .05 * m, 2)
    c.set_source_rgb(*C("4aa3d8")); c.fill()
    item(.24, .42, .08, .2, "ffb03b", .2)                     # orange juice
    item(.42, .42, .12, .1, "e6524a", .5)                     # jar
    item(.62, .42, .26, .07, "f6e6c2", .3)                    # cake box
    item(.1, .62, .22, .09, "9ad16b", .5)                     # lettuce
    item(.4, .62, .1, .13, "f3d24c", .3)                      # mustard
    item(.58, .62, .3, .06, "f0b1c6", .4)                     # strawberries tub
    item(.08, .8, .3, .1, "e3d6c4", .2)                       # leftovers
    item(.5, .8, .38, .12, "bfe9a7", .1)                      # crisper drawer
    c.restore()
    # broken hinge stubs on the left edge
    for hy in (out["hinge_top"][1], out["hinge_bot"][1]):
        I.rrect(c, x - m * .025, hy - m * .03, m * .06, m * .06, m * .008)
        paint(c, "9aa0a6", lw)
        line(c, [(x - m * .02, hy - m * .012), (x - m * .045, hy - m * .02)], "6d7378", lw * 2)
        for sx in (.0, .025):
            I.ell(c, x + m * sx, hy + m * .015, m * .006, m * .006)
            c.set_source_rgb(*C("5b6166")); c.fill()
    return out


def fridge_door(c, hx, hy, m, turn=1., face="out", d=1, rot=0., swing=0., attached=False):
    """the torn-off door, held by its handle at (hx, hy). Returns the y of its lowest corner: keep it ABOVE the floor
    (the handle sits 42 % from the top, so the hand must be >= 1.0 m above the floor when the door hangs straight). turn = width factor (1 = facing camera, .25 = edge-on).
    face 'out' = outer panel, 'in' = inner side (door shelves, grey gasket). d=+1: the hinge edge is LEFT of the
    handle (the door hangs to the left of the hand). Bent hinge plates dangle on the hinge edge."""
    w, h = FRIDGE_W * m * max(.08, turn), FRIDGE_H * m
    lw = max(1., m * .005)
    c.save()
    c.translate(hx, hy)
    c.rotate(rot + swing)
    c.scale(d, 1)
    # handle sits w*.86 from the hinge edge at 42 % height
    x0, y0 = -w * .86, -h * .42
    I.rrect(c, x0, y0, w, h, m * .05 * max(.3, turn))
    if face == "out":
        grad_fill(c, x0, 0, x0 + w, 0, ((0, "fbf8f2"), (.75, "eee8de"), (1, "d4ccbf")))
    else:
        grad_fill(c, x0, 0, x0 + w, 0, ((0, "eef3f5"), (1, "d5dfe4")))
    c.set_source_rgb(*C("a79c8c"))
    c.set_line_width(lw)
    c.stroke()
    if face == "out":
        I.rrect(c, x0 + w * .15, y0 + h * .45, w * .2, FRIDGE_W * m * .14, w * .02)
        paint(c, "ffd35c", lw)
    else:
        I.rrect(c, x0 + w * .04, y0 + h * .02, w * .92, h * .96, m * .04 * turn)
        c.set_source_rgb(*C("8f979c"))
        c.set_line_width(m * .02)
        c.stroke()
        for sy in (.3, .52, .74):
            I.rrect(c, x0 + w * .12, y0 + h * sy, w * .76, h * .06, 3)
            paint(c, "f7fbfd", lw)
            for i, col in enumerate(("ffcf4a", "e65445", "ffffff", "7ec55a")):
                I.rrect(c, x0 + w * (.18 + i * .17), y0 + h * sy - h * .07, w * .12, h * .08, 3)
                paint(c, col, lw)
    # handle (front)
    I.rrect(c, -w * .05, -h * .12, w * .07, h * .26, w * .035)
    paint(c, "c9c2b8", lw)
    # dangling hinge plates
    for hy0 in (() if attached else (y0 + h * .06, y0 + h * .9)):
        c.save()
        c.translate(x0, hy0)
        c.rotate(.5)
        I.rrect(c, -m * .07, -m * .015, m * .07, m * .03, m * .006)
        paint(c, "9aa0a6", lw)
        line(c, [(-m * .07, 0), (-m * .1, m * .02)], "6d7378", lw * 2.2)
        c.restore()
    c.restore()
    ca, sa = math.cos(rot + swing), math.sin(rot + swing)
    ys = [hy + px * d * sa + py * ca for px in (x0, x0 + w) for py in (y0, y0 + h)]
    return max(ys)


def hinge_snap(c, x, y, m, age, d=-1):
    """sparks + two screws popping out where a hinge breaks (age .0–.6)."""
    if not 0 <= age < .6:
        return
    u = age / .6
    rnd = random.Random(int(x) + 7)
    for i in range(9):
        a = rnd.uniform(-1.2, 1.2) + (math.pi if d < 0 else 0)
        r0, r1 = m * .02 + m * .3 * u * rnd.uniform(.6, 1), m * .02 + m * .3 * u * rnd.uniform(.6, 1) - m * .05
        line(c, [(x + math.cos(a) * r1, y + math.sin(a) * r1), (x + math.cos(a) * r0, y + math.sin(a) * r0)],
             "ffd76a", max(1., m * .006), 1 - u)
    for i in range(2):
        px = x + d * m * (.4 + .3 * i) * age
        py = y - m * 1.6 * age + 4.9 * m * age * age
        c.save()
        c.translate(px, py)
        c.rotate(age * 20 * (i + 1))
        I.rrect(c, -m * .012, -m * .004, m * .024, m * .008, 1)
        paint(c, "b6bcc2", 1)
        c.restore()
    sparkle(c, x, y, m * .05 * (1 - u), 1 - u)


# ================================================================== 5. EGGS (Dad's breakfast lesson)
def egg(c, x, y, m, rot=0., crack=0.):
    """egg (5.7 cm) centred at (x, y). crack 0..1 draws the zigzag crack."""
    h = .057 * m
    lw = max(1., m * .003)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.new_path()
    c.move_to(0, -h / 2)
    c.curve_to(h * .42, -h / 2, h * .42, h / 2, 0, h / 2)
    c.curve_to(-h * .42, h / 2, -h * .42, -h / 2, 0, -h / 2)
    c.close_path()
    g = cairo.RadialGradient(-h * .12, -h * .18, h * .05, 0, 0, h * .55)
    g.add_color_stop_rgb(0, *C("fffaf0"))
    g.add_color_stop_rgb(1, *C("ecd6b4"))
    c.set_source(g)
    c.fill_preserve()
    c.set_source_rgb(*C("b89a74"))
    c.set_line_width(lw)
    c.stroke()
    if crack > 0:
        pts = [(-h * .3 + h * .6 * i / 6, (-1) ** i * h * .05) for i in range(int(1 + 6 * crack))]
        if len(pts) > 1:
            line(c, pts, "6e5438", lw * 1.2)
    c.restore()


def egg_burst(c, x, y, m, age, ceil_y=None, d=1):
    """egg bursts in a hand at (x, y): shell bits drop, yolk + white shoot UP to ceil_y (if given) in ~.15 s.
    Before age 0 nothing. Use ceiling_egg() for what stays on the ceiling."""
    if age < 0 or age > 1.2:
        return
    rnd = random.Random(21)
    top = ceil_y if ceil_y is not None else y - 3 * m
    up = (y - top)
    # goo streak to the ceiling
    if age < .25:
        u = age / .15
        head = y - up * min(1, u)
        tail = y - up * clamp((age - .06) / .15)
        line(c, [(x, tail), (x + d * m * .02, head)], "d9c7a6", m * .062, .9)
        line(c, [(x, tail), (x + d * m * .02, head)], "fff6e4", m * .05, 1)
        line(c, [(x, (tail + head) / 2), (x + d * m * .02, head + m * .02)], "ffbe2e", m * .028, 1)
    if age < .14:                                              # burst blob in the fist
        u = age / .14
        for i in range(7):
            a = i * math.tau / 7 + .3
            I.ell(c, x + math.cos(a) * m * .05 * u, y + math.sin(a) * m * .035 * u, m * .025 * (1 - u * .5), m * .02 * (1 - u * .5))
            paint(c, "fff6e4" if i % 2 else "ffbe2e", 1, line="d9b98c")
    # side droplets
    for i in range(22):
        vx = rnd.uniform(-1.8, 1.8) * m
        vy = -rnd.uniform(2.5, 8) * m
        px, py = x + vx * age, y + vy * age + 4.9 * m * age * age
        if py < top:
            continue
        r = m * rnd.uniform(.009, .02)
        col = "ffbe2e" if i % 3 == 0 else "fff6e4"
        I.ell(c, px, py, r, r * 1.4, math.atan2(vy + 9.8 * m * age, vx) + math.pi / 2)
        paint(c, col, 1, line="d9b98c")
    # shell pieces fall
    for i in range(5):
        vx = rnd.uniform(-1, 1) * m
        px, py = x + vx * age, y - m * .6 * age + 4.9 * m * age * age
        c.save()
        c.translate(px, py)
        c.rotate(age * rnd.uniform(-12, 12))
        s = m * rnd.uniform(.012, .02)
        c.new_path()
        c.arc(0, 0, s, 0, math.pi)
        c.close_path()
        paint(c, "f6ead6", 1, line="b89a74")
        c.restore()
    sparkle(c, x, y - m * .03, m * .05 * clamp(1 - age / .15), clamp(1 - age / .15), "fff6e4")


def ceiling_egg(c, x, ceil_y, m, age, floor_y=None, period=2.6, seed=0):
    """egg splat stuck to the ceiling (seen from the side/below): grows in .1 s, then a slow drip forms, stretches
    and drops every `period` s (to floor_y if given). Stays for the rest of the scene."""
    if age < 0:
        return
    k = ease(age / .1)
    rnd = random.Random(seed)
    w = m * .26 * k
    # flat splat on the ceiling plane: irregular lobes
    pts = []
    for i in range(14):
        a = i * math.tau / 14
        r = w * (.75 + .3 * rnd.random())
        pts.append((x + math.cos(a) * r, ceil_y + abs(math.sin(a)) * r * .22 + (m * .004 if math.sin(a) > 0 else 0)))
    smooth(c, pts)
    paint(c, "fff6e4", max(1., m * .003), line="d9c7a6")
    I.ell(c, x + w * .08, ceil_y + w * .06, w * .28, w * .12)
    paint(c, "ffbe2e", max(1., m * .003), line="e09a1c")
    I.ell(c, x + w * .02, ceil_y + w * .045, w * .08, w * .03)
    c.set_source_rgba(1, 1, 1, .8)
    c.fill()
    # drip
    if age > .4:
        ph = ((age - .4) % period) / period
        n = int((age - .4) / period)
        L = m * .06 * ease(ph / .8)
        bx = x + w * .1
        if ph < .8:
            c.new_path()
            c.move_to(bx - m * .012, ceil_y + m * .01)
            c.curve_to(bx - m * .006, ceil_y + L * .6, bx - m * .014, ceil_y + L, bx, ceil_y + L + m * .012)
            c.curve_to(bx + m * .014, ceil_y + L, bx + m * .006, ceil_y + L * .6, bx + m * .012, ceil_y + m * .01)
            c.close_path()
            paint(c, "fff3dc", 1, line="d9c7a6")
        else:
            ft = (ph - .8) * period
            py = ceil_y + m * .07 + 4.9 * m * ft * ft
            if floor_y is None or py < floor_y:
                I.ell(c, bx, py, m * .009, m * .014)
                paint(c, "fff3dc", 1, line="d9c7a6")


def egg_glasses(c, hx, hy, R, yaw=0., egg_k=1., age=0., frame="d4a64a", on="up"):
    """Egg on Dad's glasses. hx, hy, R = head ball, yaw = the head's face yaw, egg_k 0..1, age drives a slow drip.
    on='up' (default): goo on the reading glasses lo_cast ALREADY draws pushed up on his hair (same geometry as
    lo_cast.reading_glasses_up; egg stays inside the rims). on='eyes': a full pair on the eyes —
    pass head_glasses=False to lo_cast.draw."""
    f = clamp(math.sin(yaw) * 1.28, -1.23, 1.23)
    lens = []
    if on == "up":
        fu = f * .85
        for side in (-1, 1):
            ang = fu * .9 + side * .36
            if abs(ang) > 1.35:
                continue
            lens.append((hx + math.sin(ang) * .78 * R, hy + (-.70 - .03 * abs(math.sin(ang))) * R,
                         .19 * max(.3, math.cos(ang)) * R, .13 * R))
    for side in ((-1, 1) if on == "eyes" else ()):
        ang = f * .93 + side * .35
        if abs(ang) >= math.pi / 2:
            continue
        ex, ey = math.sin(ang) * .95, -.093 + abs(f) * .042
        lens.append((hx + ex * R, hy + ey * R, .3 * R * max(.35, math.cos(ang)), .3 * R))
    if on=="up" and egg_k<=0:
        return
    lw = R * (.06 if on == "eyes" else .045)
    for (lx, ly, rx, ry) in (lens if on == "eyes" else ()):
        I.ell(c, lx, ly, rx, ry)
        c.set_source_rgba(.85, .93, 1, .22)
        c.fill()
    if egg_k > 0:
        rnd = random.Random(4)
        for i, (lx, ly, rx, ry) in enumerate(lens):
            c.save()
            I.ell(c, lx, ly, rx, ry)
            c.clip()
            pts = [(lx + math.cos(a) * rx * (.55 + .35 * rnd.random()) * egg_k - rx * .15,
                    ly + math.sin(a) * ry * (.55 + .35 * rnd.random()) * egg_k - ry * .1) for a in
                   [j * math.tau / 9 for j in range(9)]]
            smooth(c, pts)
            c.set_source_rgba(*C("fff6e4"), .92)
            c.fill()
            if i == len(lens) - 1 or len(lens) == 1:
                I.ell(c, lx - rx * .1, ly - ry * .05, rx * .42 * egg_k, ry * .38 * egg_k)
                paint(c, "ffbe2e", R * .02, line="e09a1c")
                I.ell(c, lx - rx * .2, ly - ry * .16, rx * .12 * egg_k, ry * .08 * egg_k)
                c.set_source_rgba(1, 1, 1, .8)
                c.fill()
            c.restore()
    if on=="up":
        return  # cast owns the rims and bridge
    for (lx, ly, rx, ry) in lens:
        I.ell(c, lx, ly, rx, ry)
        c.set_source_rgb(*C(frame))
        c.set_line_width(lw)
        c.stroke()
    if on != "eyes":
        return
    if len(lens) == 2:
        (ax, ay, arx, _), (bx, by, brx, _) = sorted(lens)
        line(c, [(ax + arx, ay - R * .04), (bx - brx, by - R * .04)], frame, lw)
    for (lx, ly, rx, ry) in lens:                               # arms to the ears
        if abs(lx - hx) > R * .2:
            s = 1 if lx > hx else -1
            if (s > 0 and f > -.3) or (s < 0 and f < .3):
                line(c, [(lx + s * rx, ly - R * .03), (hx + s * R * .97, ly - R * .02)], frame, lw)


# ================================================================== 6. DOOR HANDLES, SPOONS, BENT RAIL
def door_handle(c, x, y, m, bend=0., rot=0., rosette=True):
    """lever door handle (13 cm) with its round rosette + spindle (ripped out). (x, y) = rosette centre.
    bend 0..1 curls the lever down."""
    lw = max(1., m * .003)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    # spindle
    I.rrect(c, -m * .006, -m * .006, m * .05, m * .012, 1)
    paint(c, "8b8f94", lw)
    L = .13 * m
    pts = []
    for i in range(9):
        u = i / 8
        a = bend * 1.6 * u * u
        pts.append((L * u * math.cos(a) * (1 - .15 * bend), L * u * math.sin(a)))
    line(c, pts, "7d8288", m * .024)
    line(c, pts, "d8dcdf", m * .018)
    line(c, [(px, py - m * .004) for px, py in pts[1:]], "ffffff", m * .005, .8)
    if rosette:
        I.ell(c, 0, 0, m * .028, m * .028)
        g = cairo.RadialGradient(-m * .01, -m * .01, 1, 0, 0, m * .028)
        g.add_color_stop_rgb(0, *C("f4f5f6"))
        g.add_color_stop_rgb(1, *C("aeb3b8"))
        c.set_source(g)
        c.fill_preserve()
        c.set_source_rgb(*C("7d8288"))
        c.set_line_width(lw)
        c.stroke()
        for s in (-1, 1):
            I.ell(c, s * m * .017, s * m * .008, m * .003, m * .003)
            c.set_source_rgb(*C("6d7278")); c.fill()
    c.restore()


def spoon(c, x, y, m, fold=0., rot=0., col="cfd4d8"):
    """teaspoon (15 cm), (x, y) = handle end. fold 0..1 bends the neck until the bowl folds back onto the handle."""
    lw = max(1., m * .0025)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    L1 = .1 * m
    line(c, [(0, 0), (L1, 0)], dk(col, .3), m * .011)
    line(c, [(0, 0), (L1, 0)], col, m * .008)
    line(c, [(m * .005, -m * .002), (L1 * .9, -m * .002)], "ffffff", m * .002, .8)
    c.translate(L1, 0)
    c.rotate(-math.pi * .95 * fold)
    line(c, [(0, 0), (m * .015, 0)], col, m * .007)
    I.ell(c, m * .04, 0, m * .026, m * .017)
    g = cairo.LinearGradient(0, -m * .017, 0, m * .017)
    g.add_color_stop_rgb(0, *C("ffffff"))
    g.add_color_stop_rgb(1, *C(col))
    c.set_source(g)
    c.fill_preserve()
    c.set_source_rgb(*dk(col, .35))
    c.set_line_width(lw)
    c.stroke()
    c.restore()


def bent_rail(c, x0, y0, x1, y1, m, kink=.5, depth=.15, col="8a5a3c"):
    """wooden stair hand-rail from (x0, y0) to (x1, y1) with a squeezed kink at `kink` (fraction), depth m."""
    pts = []
    for i in range(21):
        u = i / 20
        k = math.exp(-((u - kink) / .06) ** 2)
        nx, ny = -(y1 - y0), (x1 - x0)
        L = math.hypot(nx, ny)
        pts.append((x0 + (x1 - x0) * u + nx / L * depth * m * k, y0 + (y1 - y0) * u + ny / L * depth * m * k))
    line(c, pts, dk(col, .35), m * .065)
    line(c, pts, col, m * .05)
    line(c, [(px, py - m * .012) for px, py in pts], lt(col, .35), m * .012, .8)
    # splinters at the kink
    kx, ky = pts[int(kink * 20)]
    for i in range(4):
        a = i * 1.4 + .3
        line(c, [(kx, ky), (kx + math.cos(a) * m * .04, ky + math.sin(a) * m * .04)], "f1d3a6", m * .008)


# ================================================================== 7. MOM'S GLASS BIRD
def glass_bird(c, x, y, m, state="intact", crack=1., t=0., size=.11, d=1, glint=True):
    """small glass bird on a round glass base; (x, y) = bottom centre of the base, size = height in m.
    state 'intact' | 'cracked' (white crack line through the near wing, `crack` = how far it ran 0..1) |
    'glued' (same line in gold). d mirrors (it has no text)."""
    s = size * m
    lw = max(1., s * .018)
    c.save()
    c.translate(x, y)
    c.scale(d * s, s)
    lw /= s
    glass = (.72, .92, .95)
    edge = (.24, .55, .62)
    I.ell(c, 0, 0, .34, .055)                                 # shadow
    c.set_source_rgba(0, .1, .15, .18)
    c.fill()
    # base disc
    I.rrect(c, -.28, -.09, .56, .09, .04)
    c.set_source_rgba(*glass, .55)
    c.fill_preserve()
    c.set_source_rgba(*edge, .9)
    c.set_line_width(lw)
    c.stroke()
    I.ell(c, 0, -.09, .28, .045)
    c.set_source_rgba(.9, 1, 1, .6)
    c.fill_preserve()
    c.set_source_rgba(*edge, .8)
    c.stroke()
    # tail
    poly(c, [(-.2, -.36), (-.52, -.56), (-.5, -.44), (-.56, -.38), (-.2, -.28)])
    c.set_source_rgba(*glass, .62)
    c.fill_preserve()
    c.set_source_rgba(*edge, 1)
    c.stroke()
    # body
    c.new_path()
    c.move_to(-.26, -.32)
    c.curve_to(-.26, -.12, .12, -.08, .24, -.3)
    c.curve_to(.33, -.48, .3, -.66, .16, -.72)
    c.curve_to(.02, -.62, -.26, -.58, -.26, -.32)
    c.close_path()
    g = cairo.LinearGradient(-.26, -.7, .3, -.1)
    g.add_color_stop_rgba(0, .92, 1, 1, .75)
    g.add_color_stop_rgba(.5, *glass, .55)
    g.add_color_stop_rgba(1, .5, .8, .86, .7)
    c.set_source(g)
    c.fill_preserve()
    c.set_source_rgba(*edge, 1)
    c.stroke()
    # legs into the base
    for lx in (-.04, .07):
        line(c, [(lx, -.16), (lx - .01, -.09)], (.5, .75, .8), .025)
    # head
    I.ell(c, .2, -.8, .15, .15)
    c.set_source_rgba(*glass, .65)
    c.fill_preserve()
    c.set_source_rgba(*edge, 1)
    c.stroke()
    poly(c, [(.33, -.84), (.47, -.8), (.33, -.76)])           # beak
    c.set_source_rgba(1, .8, .45, .85)
    c.fill_preserve()
    c.set_source_rgba(.75, .5, .2, 1)
    c.stroke()
    I.ell(c, .25, -.83, .028, .028)
    c.set_source_rgba(.15, .3, .38, .9)
    c.fill()
    # near wing (raised a little)
    wing = [(-.16, -.42), (.02, -.6), (.2, -.5), (.06, -.4), (-.14, -.3)]
    c.new_path()
    c.move_to(-.17, -.4)
    c.curve_to(-.08, -.62, .14, -.66, .22, -.52)
    c.curve_to(.12, -.46, .08, -.36, -.14, -.3)
    c.close_path()
    c.set_source_rgba(.85, .98, 1, .7)
    c.fill_preserve()
    c.set_source_rgba(*edge, 1)
    c.stroke()
    for i in range(3):                                         # feather grooves
        line(c, [(-.1 + i * .08, -.38 - i * .02), (.0 + i * .08, -.5 - i * .03)], (.55, .8, .86), .012)
    # inner refraction band + highlights
    line(c, [(-.18, -.3), (.0, -.22), (.18, -.3)], (1, 1, 1), .025, .7)
    I.ell(c, .14, -.88, .05, .025, -.4)
    c.set_source_rgba(1, 1, 1, .95)
    c.fill()
    I.ell(c, -.12, -.5, .025, .07, .5)
    c.set_source_rgba(1, 1, 1, .7)
    c.fill()
    # crack / gold seam through the wing (same path for both)
    if state in ("cracked", "glued"):
        path = [(-.15, -.33), (-.1, -.4), (-.03, -.43), (.01, -.5), (.08, -.52), (.13, -.58), (.2, -.53)]
        n = max(2, int(1 + (len(path) - 1) * (crack if state == "cracked" else 1)))
        pts = path[:n]
        if state == "cracked":
            line(c, pts, (.15, .35, .4), .03, .7)
            line(c, pts, (1, 1, 1), .016)
            if crack >= 1:
                line(c, [(.01, -.5), (-.02, -.56)], (1, 1, 1), .01)
        else:
            line(c, pts, (.6, .38, .05), .036)
            line(c, pts, C(GOLD), .026)
            line(c, [(px, py - .006) for px, py in pts], C(GOLD2), .008)
    c.restore()
    if glint:
        ph = (t * .35) % 1
        if ph < .25:
            sparkle(c, x + d * s * (.14 + .1 * ph), y - s * .86, s * .12 * math.sin(ph / .25 * math.pi), 1)


def crack_flash(c, x, y, m, age):
    """tiny white flash + glass sparkle when the crack appears (age .0–.35)."""
    if 0 <= age < .35:
        u = age / .35
        sparkle(c, x, y, m * .06 * (1 - u), 1 - u, "ffffff")
        c.new_path()
        c.arc(x, y, m * (.02 + .08 * u), 0, math.tau)
        c.set_source_rgba(1, 1, 1, .8 * (1 - u))
        c.set_line_width(max(1, m * .004))
        c.stroke()

# ================================================================== 8. FRISBEE (to orbit and back)
def frisbee(c, x, y, m, tilt=.32, spin=0., col="ff5a3c", heat=0.):
    """frisbee (27 cm) centre (x, y); tilt = ellipse squash (1 = seen from above); spin rotates the star print.
    heat 0..1 = re-entry glow (coming back from orbit)."""
    r = .135 * m
    lw = max(1., m * .004)
    ry = r * max(.12, tilt)
    if heat > 0:
        glow(c, x, y, r * 2.4, "ff9a3c", .7 * heat)
    I.ell(c, x, y + ry * .35, r, ry)                      # rim thickness
    c.set_source_rgb(*dk(col, .3))
    c.fill()
    I.ell(c, x, y, r, ry)
    g = cairo.LinearGradient(x, y - ry, x, y + ry)
    g.add_color_stop_rgb(0, *lt(col, .25))
    g.add_color_stop_rgb(1, *C(col))
    c.set_source(g)
    c.fill_preserve()
    c.set_source_rgb(*dk(col, .4))
    c.set_line_width(lw)
    c.stroke()
    I.ell(c, x, y, r * .72, ry * .72)
    c.set_source_rgba(*dk(col, .25), .8)
    c.set_line_width(lw)
    c.stroke()
    c.save()
    c.translate(x, y)
    c.scale(1, max(.12, tilt))
    star(c, 0, 0, r * .45, .45, 5, spin)
    c.restore()
    c.set_source_rgba(1, 1, 1, .9)
    c.fill()
    I.ell(c, x - r * .35, y - ry * .5, r * .3, ry * .18, -.15)
    c.set_source_rgba(1, 1, 1, .45)
    c.fill()
    if heat > 0:
        I.ell(c, x, y, r, ry)
        c.set_source_rgba(1, .55, .15, .55 * heat)
        c.fill()


def frisbee_up(c, x0, y0, m, age, top=-300., d=1, col="ff5a3c"):
    """thrown straight up from the hand (x0, y0): accelerates out through y = top in ~.7 s, streak trail,
    a white twinkle where it vanishes. Returns its (x, y) or None once gone."""
    if age < 0:
        return None
    vy = (y0 - top) / .7
    y = y0 - vy * age * (1 + age)                        # speeds up
    x = x0 + d * m * .3 * age
    if y < top:
        tw = age - .7
        if tw < .6:
            sparkle(c, x0 + d * m * .3 * .55, max(top, 30), m * .05 * math.sin(math.pi * tw / .6), 1)
        return None
    sp = vy * (1 + 2 * age)
    L = min(sp * .14, y0 - y + 1)
    r = .135 * m
    poly(c, [(x - r * .9, y), (x + r * .9, y), (x + r * .15, y + L), (x - r * .15, y + L)])
    g = cairo.LinearGradient(0, y, 0, y + L)
    g.add_color_stop_rgba(0, 1, 1, 1, .55)
    g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g)
    c.fill()
    for i in (-1, 1):
        line(c, [(x + i * r * 1.3, y + L * .1), (x + i * r * 1.1, y + L * .7)], "ffffff", max(1, m * .006), .5)
    frisbee(c, x, y, m, .32, age * 30, col)
    return x, y


def frisbee_down(c, x, y_end, m, age, dur=2.2, top=-200., col="ff5a3c"):
    """falls back at sunrise: from y = top to y_end in `dur`, slowing (air), side-to-side wobble, re-entry glow
    fading in the first half, smoke wisps. Returns (x, y)."""
    if age < 0:
        return None
    u = clamp(age / dur)
    k = 1 - (1 - u) ** 1.6
    y = top + (y_end - top) * k
    sway = math.sin(age * 5) * m * .12 * (1 - u)
    xx = x + sway
    heat = clamp(1 - u * 2)
    for i in range(8):                                   # smoke trail
        tu = u - i * .025
        if tu < 0:
            break
        ty = top + (y_end - top) * (1 - (1 - tu) ** 1.6)
        glow(c, x + math.sin((age - i * .05) * 5) * m * .12 * (1 - tu), ty - m * .05, m * (.06 + i * .02), "ffffff",
             .35 * heat * (1 - i / 8))
    frisbee(c, xx, y, m, .32 + .2 * math.sin(age * 5) * (1 - u), age * 12, col, heat)
    return xx, y


# ================================================================== 9. OAK + SNEEZE + LEAF STORM
def _oak_model(seed, height_m):
    rnd = random.Random(seed)
    br = []                                              # branches in metres (x right, y up from ground)
    def grow(x, y, a, L, w, depth):
        # slightly curved limb: two segments
        mx, my = x + math.cos(a) * L * .5, y + math.sin(a) * L * .5
        a2 = a + rnd.uniform(-.25, .25)
        x1, y1 = mx + math.cos(a2) * L * .5, my + math.sin(a2) * L * .5
        br.append((x, y, mx, my, w))
        br.append((mx, my, x1, y1, w * .85))
        if depth:
            n = 2 if depth > 1 else rnd.choice((2, 3))
            for j in range(n):
                s = (-1, 1, 0)[j]
                grow(x1, y1, a2 + s * rnd.uniform(.3, .75) + rnd.uniform(-.15, .15), L * rnd.uniform(.58, .8), w * .6, depth - 1)
    trunk_h = height_m * .36
    for a, L in ((math.pi / 2 + .6, .27), (math.pi / 2 - .55, .29), (math.pi / 2 + .1, .25), (math.pi / 2 - .15, .2)):
        grow(rnd.uniform(-.15, .15), trunk_h * rnd.uniform(.85, 1), a, height_m * L, .34 * height_m / 9, 4)
    tips = [(b[2], b[3]) for b in br if b[4] < .03 * height_m / 9]
    # leaf clusters: around branch tips + a filled crown ellipse
    cl = []
    cx, cy, rx, ry = 0, height_m * .64, height_m * .52, height_m * .34
    for i in range(70):
        a = rnd.uniform(0, math.tau)
        rr = math.sqrt(rnd.random())
        cl.append((cx + math.cos(a) * rx * rr, cy + math.sin(a) * ry * rr, height_m * rnd.uniform(.09, .14),
                   rnd.randrange(3), rnd.random()))
    for (tx, ty) in tips[::2]:
        cl.append((tx, ty, height_m * rnd.uniform(.07, .1), rnd.randrange(3), rnd.random()))
    cl.sort(key=lambda q: q[1])                          # low clusters first (top ones overlap)
    return br, cl


_OAKS = {}
LEAF = ("5aa547", "73bd55", "4a9440")


def oak(c, x, ground, m, t=0., gust=None, seed=2, height_m=9.):
    """summer oak drawn per frame at (x, ground). gust = (age, origin_x, d): a sneeze gust front travels at 30 m/s
    from origin_x in direction d (15 m/s, +-.6 s jitter) and strips every leaf cluster it passes (each sheds a burst of flying leaves);
    after ~1.5 s the tree is bare (branches only). gust None = full tree swaying gently."""
    key = (seed, height_m)
    if key not in _OAKS:
        _OAKS[key] = _oak_model(seed, height_m)
    br, cl = _OAKS[key]
    S = m
    def P(px, py):
        return x + px * S, ground - py * S
    # ground shadow
    I.ell(c, x, ground, height_m * .45 * S, height_m * .04 * S)
    c.set_source_rgba(0, .15, 0, .15)
    c.fill()
    # branches (bark with a darker outline)
    sway = math.sin(t * .9) * .01
    for (x0, y0, x1, y1, w) in br:
        f0, f1 = max(0, y0 - height_m * .36) / height_m, max(0, y1 - height_m * .36) / height_m
        a = P(x0 + sway * f0 * height_m, y0)
        b = P(x1 + sway * f1 * height_m, y1)
        line(c, [a, b], "5b3a26", w * S + 2)
    for (x0, y0, x1, y1, w) in br:
        f0, f1 = max(0, y0 - height_m * .36) / height_m, max(0, y1 - height_m * .36) / height_m
        a = P(x0 + sway * f0 * height_m, y0)
        b = P(x1 + sway * f1 * height_m, y1)
        line(c, [a, b], "8a5a3c", w * S)
    # tapered trunk with a root flare
    q = height_m / 9
    th = height_m * .36
    pts = [P(-.85 * q, 0), P(-.45 * q, .4), P(-.36 * q, th * .6), P(-.24 * q, th * 1.02), P(.24 * q, th * 1.02),
           P(.36 * q, th * .6), P(.45 * q, .4), P(.85 * q, 0)]
    poly(c, pts)
    paint(c, "8a5a3c", max(1, S * .03), line="5b3a26")
    for j in range(3):                                   # bark lines
        line(c, [P((-.12 + j * .12) * q, .5), P((-.1 + j * .1) * q, th * .85)], "74492f", max(1, S * .03), .7)
    ga = None
    if gust:
        ga, ox, gd = gust
    flying = []
    for i, (lx, ly, r, tone, jit) in enumerate(cl):
        wx = x + lx * S
        if ga is not None and ga >= 0:
            front = ox + gd * 30 * S * ga
            t_pass = ((wx - ox) * gd) / (15 * S) + jit * .6
            if ga > t_pass:
                flying.append((i, lx, ly, ga - t_pass))
                continue
            shake = math.sin(ga * 40 + i) * S * .04 * clamp(1 - (t_pass - ga) / .3)
        else:
            shake = 0.
        fy = (ly - height_m * .36) / height_m
        px, py = P(lx + sway * fy * height_m, ly)
        px += shake
        I.ell(c, px, py, r * S, r * S * .86)
        paint(c, LEAF[tone], max(1., S * .012), line="35722e")
        I.ell(c, px - r * S * .25, py - r * S * .3, r * S * .45, r * S * .3)
        c.set_source_rgba(1, 1, .8, .18)
        c.fill()
    if ga is not None:
        for (i, lx, ly, a) in flying:
            leaf_burst(c, *P(lx, ly), m, a, gd, seed=i)


def leaf(c, x, y, s, rot, col="73bd55", flip=1.):
    """one oak leaf, length s px (lobed edge), flip = width factor for the flutter."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(1, flip)
    pts = []
    for i in range(13):
        u = i / 12
        w = math.sin(math.pi * u) * (.32 + .07 * math.sin(u * math.pi * 6))
        pts.append((s * (u - .5), -w * s))
    for i in range(12, -1, -1):
        u = i / 12
        w = math.sin(math.pi * u) * (.32 + .07 * math.sin(u * math.pi * 6))
        pts.append((s * (u - .5), w * s))
    poly(c, pts)
    paint(c, col, max(1., s * .05), line="35722e")
    line(c, [(-s * .6, 0), (s * .45, 0)], "35722e", max(1., s * .04))
    c.restore()


def leaf_burst(c, x, y, m, age, d=1, seed=0, n=5):
    """leaves torn off a cluster at (x, y), blown in direction d: fast at first, then fluttering, falling slowly."""
    if age < 0:
        return
    rnd = random.Random(seed * 31 + 5)
    for j in range(n):
        v = rnd.uniform(14, 26) * m
        drag = rnd.uniform(1.4, 2.2)
        dist = v * (1 - math.exp(-drag * age)) / drag
        lift = rnd.uniform(-2, 3) * m * (1 - math.exp(-2 * age))
        fall = .9 * m * age
        px = x + d * dist + rnd.uniform(-.4, .4) * m
        py = y - lift + fall + math.sin(age * rnd.uniform(4, 7) + j) * m * .25
        s = m * rnd.uniform(.24, .34)
        leaf(c, px, py, s, age * rnd.uniform(3, 9) * (1 if j % 2 else -1) + j, LEAF[j % 3],
             math.cos(age * rnd.uniform(6, 12) + j))


def sneeze_gust(c, x, y, m, age, d=1):
    """the sneeze: spray + a cone of wind lines leaving the face at (x, y) in direction d (age 0..1.2)."""
    if age < 0 or age > 1.2:
        return
    rnd = random.Random(9)
    u = age / 1.2
    # pressure cone
    c.save()
    c.translate(x, y)
    c.scale(d, 1)
    L = m * 6 * (1 - (1 - min(1, age / .5)) ** 2)
    g = cairo.LinearGradient(0, 0, L, 0)
    g.add_color_stop_rgba(0, 1, 1, 1, .55 * (1 - u))
    g.add_color_stop_rgba(1, 1, 1, 1, 0)
    poly(c, [(0, -m * .05), (L, -L * .28), (L, L * .28), (0, m * .05)])
    c.set_source(g)
    c.fill()
    for i in range(16):
        ph = rnd.uniform(0, 1)
        s = ((age * 2.2 + ph) % 1)
        a = rnd.uniform(-.26, .26)
        r0 = m * .2 + L * s
        r1 = r0 + m * rnd.uniform(.6, 1.2)
        pts = [(r0 + (r1 - r0) * q / 6, math.tan(a) * (r0 + (r1 - r0) * q / 6) + math.sin(q + i) * m * .04)
               for q in range(7)]
        line(c, pts, "ffffff", max(1., m * .025), .8 * (1 - s) * (1 - u))
    for i in range(14):                                  # spray
        v = rnd.uniform(4, 9) * m
        a = rnd.uniform(-.3, .3)
        px, py = math.cos(a) * v * age, math.sin(a) * v * age + 4.9 * m * age * age
        I.ell(c, px, py, m * .012, m * .012)
        c.set_source_rgba(.85, .95, 1, .8 * (1 - u))
        c.fill()
    c.restore()


# ================================================================== 10. SKIPPING STONE + THE TAP
def stone(c, x, y, r, rot=0., col="9a948c"):
    I.ell(c, x, y, r, r * .55, rot)
    g = cairo.LinearGradient(x, y - r * .5, x, y + r * .5)
    g.add_color_stop_rgb(0, *lt(col, .25))
    g.add_color_stop_rgb(1, *dk(col, .1))
    c.set_source(g)
    c.fill_preserve()
    c.set_source_rgb(*dk(col, .4))
    c.set_line_width(max(1., r * .12))
    c.stroke()


def skip_stone(c, p0, ph, m, age, hops=16, dt0=.32, r_m=.05):
    """stone skipping from the near water point p0 to the horizon point ph (screen space, perspective).
    Each touch leaves flattened rings that spread and fade (3 s) + a splash; the stone shrinks with distance and
    passes OVER the horizon. Rings of early touches stay while later ones appear (to the horizon)."""
    if age < 0:
        return
    rate = .64
    touches, t = [], 0.
    for i in range(hops):
        f = 1 - rate ** i
        touches.append((t, f))
        t += dt0 * (.93 ** i)
    def at(f):
        return (p0[0] + (ph[0] - p0[0]) * f, p0[1] + (ph[1] - p0[1]) * f)
    # rings
    for (tt, f) in touches:
        a = age - tt
        if a < 0:
            continue
        sc = 1 - f
        x, y = at(f)
        for j in range(3):
            aa = a - j * .3
            if 0 < aa < 3:
                u = aa / 3
                rx = m * sc * (.12 + 1.4 * (1 - (1 - u) ** 2))
                I.ell(c, x, y, rx, rx * (.12 + .16 * sc))
                c.set_source_rgba(1, 1, 1, .8 * (1 - u))
                c.set_line_width(max(.8, m * .014 * sc * (1 - u)))
                c.stroke()
        if a < .45:                                      # splash
            u = a / .45
            for j in range(7):
                sx = x + (j - 3) * m * .05 * sc * (1 + u)
                sy = y - m * .25 * sc * math.sin(math.pi * u) * (1 - abs(j - 3) / 4)
                I.ell(c, sx, sy, max(1., m * .012 * sc), max(1., m * .014 * sc))
                c.set_source_rgba(*C("e8fbff"), 1 - u)
                c.fill()
    # stone in flight
    for i in range(hops - 1):
        t0, f0 = touches[i]
        t1, f1 = touches[i + 1]
        if t0 <= age < t1:
            u = (age - t0) / (t1 - t0)
            f = f0 + (f1 - f0) * u
            x, y = at(f)
            sc = 1 - f
            hop = m * 1.1 * sc * (.85 ** i) * 4 * u * (1 - u)
            stone(c, x, y - hop, max(1.2, r_m * m * sc), math.sin(age * 20) * .3)
            return
    if age < t + .5 and age >= touches[-1][0]:
        x, y = at(1)
        sparkle(c, x, y - 2, max(3., m * .03), clamp(1 - (age - touches[-1][0]) / .5))


def stone_tap(c, hx, hy, R, age, d=-1, ground=None, m=PPM):
    """the same stone, 40 s later, from the other side of the world: arrives from behind (direction d = where it
    comes FROM, -1 = left), taps the back-top of the head (hx, hy, R) at age 0 ('tok' star), bounces off and drops to
    `ground` with one small bounce."""
    if age < -.35:
        return
    tx, ty = hx + d * R * .62, hy - R * .82                # contact on the head
    r = .05 * m
    if age < 0:
        u = (age + .35) / .35
        sx, sy = tx + d * m * 3 * (1 - u), ty - m * 1.4 * (1 - u) ** 2
        for i in range(4):
            line(c, [(sx + d * (i + 1) * m * .12, sy - (i + 1) * m * .06 * (1 - u)), (sx + d * (i + 1.8) * m * .12, sy - (i + 1.8) * m * .06 * (1 - u))],
                 "ffffff", max(1, m * .012), .6 - i * .12)
        stone(c, sx, sy, r, age * 30)
        return
    # tok
    if age < .3:
        u = age / .3
        star(c, tx, ty - R * .1, R * (.25 + .2 * u), .4, 5, .3)
        c.set_source_rgba(1, .95, .6, 1 - u)
        c.fill()
        for i in range(5):
            a = -math.pi / 2 + (i - 2) * .45
            line(c, [(tx + math.cos(a) * R * (.3 + .2 * u), ty + math.sin(a) * R * (.3 + .2 * u)),
                     (tx + math.cos(a) * R * (.45 + .3 * u), ty + math.sin(a) * R * (.45 + .3 * u))], "ffffff",
                 max(1, R * .05), 1 - u)
    g = ground if ground is not None else hy + 4 * R
    vx, vy = -d * m * .9, -m * 1.6
    px, py = tx + vx * age, ty + vy * age + 4.9 * m * age * age
    if py > g:                                           # landed: one small bounce then rest
        tl = (-vy + math.sqrt(vy * vy + 4 * 4.9 * m * (g - ty))) / (2 * 4.9 * m)
        a2 = age - tl
        bx = tx + vx * tl + vx * .3 * min(a2, .35)
        by = g - max(0., m * .9 * a2 - 4.9 * m * a2 * a2) if a2 < .18 else g
        stone(c, bx, by - r * .4, r, 0)
        return
    stone(c, px, py, r, age * 18)


# ================================================================== 11. GRANNY PIM'S STEEL-BAR KNITTING
def steel_bar(c, a, b, w, t=0.):
    """steel rebar from a to b, width w px: blue-grey with ribs and a moving highlight."""
    line(c, [a, b], "4d5560", w + 2)
    line(c, [a, b], "9aa4ae", w)
    L = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    line(c, [(a[0] - uy * w * .25, a[1] + ux * w * .25), (b[0] - uy * w * .25, b[1] + ux * w * .25)], "dfe6ec", w * .22)
    n = int(L / (w * 1.4))
    for i in range(1, n):
        px, py = a[0] + ux * i * w * 1.4, a[1] + uy * i * w * 1.4
        line(c, [(px - uy * w * .5 + ux * w * .3, py + ux * w * .5 + uy * w * .3),
                 (px + uy * w * .5 - ux * w * .3, py - ux * w * .5 - uy * w * .3)], "6b737d", max(1, w * .15))
    for e in (a, b):                                     # cut ends
        I.ell(c, e[0], e[1], w * .5, w * .5)
        paint(c, "b8c0c8", max(1, w * .1), line="4d5560")


def knitting_pose(t):
    lift=.012*math.sin(t*math.tau/.6)
    return dict(sit=True,cane=False,emo="smile",
                reach={"l":(-.11,-.405+lift),"r":(.11,-.405-lift)},
                elbows={"l":(-.194,-.326),"r":(.194,-.326)})


def steel_knitting(c, hl, hr, m, t, rows=40, d=1, cols=("c66b8e", "f3e6cf")):
    """two 0.9 m steel bars held at the hands hl / hr (world px), tips crossing just above the hands, the long
    back ends sticking out past each hand; the scarf hangs from the
    crossing (rows = knitted rows, 1 row = 1 cm; stripes in `cols`). The bars clack: tips swap every ~.6 s.
    Draw AFTER the body and BEFORE nothing else (hands are the cast's; draw them again over the bars if needed).
    Returns the cross point."""
    L = .9 * m
    w = .022 * m
    mx, my = (hl[0] + hr[0]) / 2, (hl[1] + hr[1]) / 2
    clk = math.sin(t * math.tau / .6)
    cross = (mx + clk * m * .015, my - m * .05)
    # scarf (hangs from the crossing)
    sw = .2 * m
    sh = max(.02, rows * .01) * m
    sway = math.sin(t * 1.4) * .03
    c.save()
    c.translate(*cross)
    c.rotate(sway)
    for i in range(int(sh / (.01 * m)) + 1):
        y0 = i * .01 * m
        if y0 > sh:
            break
        band = cols[(i // 4) % len(cols)]
        I.rrect(c, -sw / 2, y0, sw, min(.012 * m, sh - y0 + 1), 1)
        c.set_source_rgb(*C(band))
        c.fill()
        for j in range(10):                              # knit V stitches
            vx = -sw / 2 + (j + .5) * sw / 10
            line(c, [(vx - sw * .03, y0 + .002 * m), (vx, y0 + .008 * m), (vx + sw * .03, y0 + .002 * m)], dk(band, .18),
                 max(1, m * .002))
    I.rrect(c, -sw / 2, 0, sw, sh, m * .01)
    c.set_source_rgb(*dk(cols[0], .4))
    c.set_line_width(max(1, m * .003))
    c.stroke()
    for j in range(6):                                   # fringe at the bottom end
        fx = -sw / 2 + (j + .5) * sw / 6
        line(c, [(fx, sh), (fx + math.sin(t * 2 + j) * m * .006, sh + m * .05)], cols[0], max(1, m * .006))
    c.restore()
    # bars: from each hand through the crossing and beyond
    for (h, s) in ((hl, -1), (hr, 1)):
        ux, uy = cross[0] - h[0], cross[1] - h[1]
        n = math.hypot(ux, uy) or 1
        ux, uy = ux / n, uy / n
        b = (cross[0] + ux * m * .09, cross[1] + uy * m * .09)     # tip just past the crossing
        a = (b[0] - ux * L, b[1] - uy * L)                         # long back end sticks out past the hand
        steel_bar(c, a, b, w, t)
    if abs(clk) > .97:                                   # clink sparkle when they meet
        sparkle(c, cross[0], cross[1] - m * .02, m * .05, 1)
    return cross


def yarn_ball(c, x, y, m, col="c66b8e", thread_to=None):
    """ball of wool resting with its bottom at (x, y) + an optional thread to a point."""
    r = .06 * m
    if thread_to:
        c.new_path()
        c.move_to(x, y - r)
        c.curve_to(x, y - r * 4, thread_to[0], thread_to[1] + r * 3, *thread_to)
        c.set_source_rgb(*C(col))
        c.set_line_width(max(1, m * .004))
        c.stroke()
    I.ell(c, x, y - r, r, r)
    paint(c, col, max(1, m * .004))
    for i in range(5):
        c.new_path()
        c.arc(x, y - r, r * (.3 + .13 * i), -2.2 + i * .3, .4 + i * .3)
        c.set_source_rgba(*dk(col, .25), .9)
        c.set_line_width(max(1, m * .003))
        c.stroke()


# ================================================================== 12. SOAP BUBBLES
def soap_bubble(c, x, y, r, t=0., seed=0, a=1., warm=0., squash=0.):
    """iridescent soap bubble: clear body, rainbow rim drifting with t, window highlight. warm 0..1 tints it gold
    (sunset). squash > 0 flattens it (sitting on a fingertip)."""
    if r < 1 or a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(1 + squash, 1 - squash)
    g = cairo.RadialGradient(-r * .2, -r * .25, r * .1, 0, 0, r)
    g.add_color_stop_rgba(0, 1, 1, 1, .02 * a)
    g.add_color_stop_rgba(.75, 1, 1, 1, .06 * a)
    g.add_color_stop_rgba(1, 1, 1, 1, .2 * a)
    c.new_path()
    c.arc(0, 0, r, 0, math.tau)
    c.set_source(g)
    c.fill()
    n = 18 if r < 30 else 72
    for i in range(n):                                   # rainbow rim (thin-film colours)
        a0 = i * math.tau / n
        hue = (.55 + .35 * math.sin(a0 * 2 + t * .9 + seed) + .15 * math.sin(a0 * 5 - t * 1.7)) % 1
        col = hsv(hue, .6, 1)
        col = I.mix(col, C("ffd27a"), warm * .5)
        c.new_path()
        c.arc(0, 0, r * .93, a0, a0 + math.tau / n * 1.01)
        c.set_source_rgba(*col, .6 * a)
        c.set_line_width(max(1., r * .1))
        c.stroke()
    c.new_path()
    c.arc(0, 0, r, 0, math.tau)
    c.set_source_rgba(1, 1, 1, .7 * a)
    c.set_line_width(max(.8, r * .025))
    c.stroke()
    # swirl band
    c.new_path()
    c.arc(0, 0, r * .7, .4 + t * .3, 1.6 + t * .3)
    c.set_source_rgba(*hsv((.8 + t * .05) % 1, .4, 1), .25 * a)
    c.set_line_width(max(1., r * .06))
    c.stroke()
    # window highlight + spot
    c.save()
    c.rotate(-.6)
    I.rrect(c, -r * .28, -r * .78, r * .42, r * .22, r * .08)
    c.restore()
    c.set_source_rgba(1, 1, 1, .85 * a)
    c.fill()
    I.ell(c, r * .45, r * .45, r * .07, r * .07)
    c.set_source_rgba(1, 1, 1, .7 * a)
    c.fill()
    c.restore()


def bubble_pop(c, x, y, r, age, warm=0.):
    """pop: the film snaps open (.0-.06 s), a ring of droplets flies out and fades (.25 s)."""
    if not 0 <= age < .28:
        return
    u = age / .28
    if age < .06:
        k = age / .06
        c.new_path()
        c.arc(x, y, r, -math.pi * .5 + k * 2.5, math.pi * 1.5 - k * .5)
        c.set_source_rgba(1, 1, 1, .8)
        c.set_line_width(max(1., r * .06))
        c.stroke()
    for i in range(12):
        a = i * math.tau / 12 + .2
        rr = r * (1 + .9 * u)
        I.ell(c, x + math.cos(a) * rr, y + math.sin(a) * rr + r * .4 * u * u, max(1., r * .05), max(1., r * .05))
        c.set_source_rgba(*I.mix(hsv(i / 12, .4, 1), C("ffd27a"), warm * .5), 1 - u)
        c.fill()
    glow(c, x, y, r * 1.3, "ffffff", .3 * (1 - u))


def _bubble_life(i, seed):
    rnd = random.Random(i * 7919 + seed)
    return dict(life=rnd.uniform(2.5, 6), r=rnd.uniform(.025, .07), vx=rnd.uniform(.25, .7), vy=rnd.uniform(-.25, .05),
                wob=rnd.uniform(.5, 1.4), ph=rnd.uniform(0, 6), pop=rnd.random() < .85)


def bubble_field(c, src, m, t, rate=6., seed=0, d=1, warm=0., prewarm=True, bounds=None, pops=True):
    """bubbles blown from the wand ring at src: `rate` per second drift with the breeze (d), wobble, rise a bit and
    pop at the end of their life (some just fade). Deterministic in t. bounds=(x0, y0, x1, y1) culls."""
    maxlife = 6.
    i0 = int(math.floor((t - maxlife) * rate)) if prewarm else max(0, int(math.floor((t - maxlife) * rate)))
    i1 = int(math.floor(t * rate))
    for i in range(i0, i1 + 1):
        b = _bubble_life(i, seed)
        born = i / rate
        a = t - born
        if a < 0 or a > b["life"] + .3:
            continue
        r = b["r"] * m * min(1, .4 + a * 3)
        x = src[0] + d * (b["vx"] * m * a + .1 * m * math.sin(a * b["wob"] + b["ph"]))
        y = src[1] + b["vy"] * m * a - .12 * m * a + .06 * m * math.sin(a * b["wob"] * 1.3 + b["ph"])
        if bounds and not (bounds[0] - r < x < bounds[2] + r and bounds[1] - r < y < bounds[3] + r):
            continue
        if a < b["life"]:
            soap_bubble(c, x, y, r, t + i, i, 1., warm)
        elif b["pop"] and pops:
            bubble_pop(c, x, y, r, a - b["life"], warm)


def bubble_wand(c, x, y, m, ang=-.4, film=True, t=0.):
    """plastic bubble wand held at the handle end (x, y); returns the ring centre."""
    L = .2 * m
    ux, uy = math.cos(ang), math.sin(ang)
    e = (x + ux * L, y + uy * L)
    line(c, [(x, y), e], "c94f8a", max(2, m * .012))
    line(c, [(x, y), e], "ff8fc0", max(1, m * .007))
    rc = (e[0] + ux * m * .035, e[1] + uy * m * .035)
    if film:
        soap_bubble(c, rc[0], rc[1], m * .03, t, 3, .7)
    c.new_path()
    c.arc(rc[0], rc[1], m * .035, 0, math.tau)
    c.set_source_rgb(*C("c94f8a"))
    c.set_line_width(max(2, m * .01))
    c.stroke()
    c.new_path()
    c.arc(rc[0], rc[1], m * .035, 0, math.tau)
    c.set_source_rgb(*C("ff8fc0"))
    c.set_line_width(max(1, m * .006))
    c.stroke()
    return rc


def fingertip_bubble(c, hx, hy, hr, r, t, age=10., warm=0.):
    """bubble 100: drifts down onto the top of the hand ball (hx, hy, radius hr) and stays. age < 0: not there;
    0..1.6 s: descending with sway; then resting with a soft squash that settles."""
    if age < 0:
        return
    rest_y = hy - hr - r * .92
    if age < 1.6:
        u = age / 1.6
        k = 1 - (1 - u) ** 2
        x = hx + math.sin(age * 3) * hr * 1.2 * (1 - k)
        y = rest_y - hr * 7 * (1 - k)
        soap_bubble(c, x, y, r, t, 7, 1, warm)
        return
    a = age - 1.6
    sq = .07 * math.exp(-a * 3) * math.cos(a * 12) + .035
    soap_bubble(c, hx, rest_y + r * sq, r, t, 7, 1, warm, squash=sq)
    I.ell(c, hx, hy - hr - r * .02, r * .2, r * .05)       # contact meniscus
    c.set_source_rgba(1, 1, 1, .6)
    c.fill()


# ================================================================== 13. FEATHER IN AN OPEN PALM
def feather(c, x, y, m, rot=0., t=0., flutter=1., size=.14, col="fbf8f2"):
    """white feather, (x, y) = its middle, length `size` m, rot along the quill. Barbs bend with flutter."""
    L = size * m
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    bend = math.sin(t * 6) * .06 * flutter + math.sin(t * 13) * .02 * flutter
    def spine(u):
        return (L * (u - .5), -L * bend * u * u)
    for side in (-1, 1):
        pts = [spine(.18)]
        for i in range(13):
            u = .18 + .8 * i / 12
            px, py = spine(u)
            w = L * .15 * math.sin(math.pi * (u - .12) / .9) ** .8 * (1 + .05 * math.sin(i * 3 + t * 9) * flutter)
            pts.append((px - L * .04, py + side * w))
        pts.append(spine(1.))
        smooth(c, pts, closed=False)
        c.line_to(*spine(.18))
        c.close_path()
        paint(c, col if side < 0 else I.mix(C(col), C("d9dde6"), .35), max(1, L * .01), line="b9bcc8")
        for i in range(1, 12):
            u = .2 + .76 * i / 12
            px, py = spine(u)
            w = L * .13 * math.sin(math.pi * (u - .12) / .9) ** .8
            line(c, [(px, py), (px - L * .06, py + side * w)], "c8ccd6", max(.8, L * .006), .8)
    pts = [spine(u / 10) for u in range(11)]
    line(c, pts, "d6cdbd", max(1, L * .018))
    line(c, [spine(0), spine(.18)], "c9bba3", max(1, L * .022))
    c.restore()


def mat_pose():
    # Hip one thigh radius above mat, knees bent up, feet planted.
    return dict(sit=True,root_y=.36-.127-.028,emo="sad",face=.65,
                knees={"l":(.074,-.148),"r":(.162,-.129)},
                ankles={"l":(.19,-I._SOLE),"r":(.29,-I._SOLE)},
                reach={"l":(-.133,-.034),"r":(.245,-.245)},palms=("r",))


def palm_feather(c, hx, hy, hr, m, t, tremble=0., size=.14):
    """feather lying on top of the open hand (cast palms flag, hx, hy centre, hr = .035 H), shaking slightly in the breeze;
    tremble 0..1 = the hand's own nervous shake (also shifts the feather)."""
    jx = tremble * hr * .05 * math.sin(t * 31)
    feather(c, hx + jx + hr * .2, hy - hr * .59, m, -.12 + .03 * math.sin(t * 2.3), t, .6 + tremble, size)


# ================================================================== 14. STEEL-BEAM TENT (backyard, night)
def ibeam(c, a, b, w, col="7e8a96"):
    """I-beam seen from the side: flanges + web, rivets."""
    L = math.dist(a, b)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    c.save()
    c.translate(*a)
    c.rotate(ang)
    I.rrect(c, 0, -w / 2, L, w, w * .06)
    paint(c, col, max(1, w * .05), line="3e464f")
    I.rrect(c, 0, -w / 2, L, w * .2, w * .05)
    c.set_source_rgb(*lt(col, .25))
    c.fill()
    I.rrect(c, 0, w * .3, L, w * .2, w * .05)
    c.set_source_rgb(*dk(col, .2))
    c.fill()
    for i in range(int(L / (w * 1.6))):
        I.ell(c, w * .8 + i * w * 1.6, 0, w * .09, w * .09)
        c.set_source_rgb(*dk(col, .45))
        c.fill()
    c.restore()


def steel_tent(c, x, ground, m, part="all", lamp=1., t=0.):
    """tent made of steel I-beams (2.6 m wide, 2.0 m tall ridge), open front, warm lantern inside, sleeping mat.
    part: 'back' (back panels, inside, mat, lantern), 'front' (front A-frame + ridge end), 'all'.
    Put a sitter between 'back' and 'front'. Returns marks: mat_y (seat/floor inside), mat x-range, ridge."""
    W, Hh = 2.6 * m, 2.0 * m
    bw = .16 * m
    apex = (x, ground - Hh)
    bl, brt = (x - W / 2, ground), (x + W / 2, ground)
    off = (m * .35, -m * .3)                                # depth offset of the back A-frame
    marks = dict(mat_y=ground - .06 * m, mat_x=(x - W * .3, x + W * .3), ridge=apex)
    if part in ("back", "all"):
        bapex = (apex[0] + off[0], apex[1] + off[1])
        # back corrugated panels (inside view): darker
        poly(c, [(bl[0] + off[0], bl[1] + off[1]), bapex, (brt[0] + off[0], brt[1] + off[1]), brt, apex, bl])
        c.set_source_rgb(*C("3b4450"))
        c.fill()
        poly(c, [(bl[0] + off[0], bl[1] + off[1]), bapex, (brt[0] + off[0], brt[1] + off[1])])
        c.set_source_rgb(*C("2c333d"))
        c.fill()
        c.save()
        poly(c, [(bl[0] + off[0], bl[1] + off[1]), bapex, (brt[0] + off[0], brt[1] + off[1])])
        c.clip()
        for i in range(30):
            px = bl[0] + i * m * .1
            line(c, [(px, ground + 10), (px + off[0], ground - Hh * 1.2)], "46505d", max(1, m * .012))
        c.restore()
        if lamp > 0:
            glow(c, x + m * .55, ground - m * .45, m * 1.5, "ffb655", .55 * lamp * (1 + .05 * math.sin(t * 7)))
        # sleeping mat + pillow + blanket (soft summer colours)
        I.rrect(c, x - W * .32, ground - .07 * m, W * .64, .07 * m, .03 * m)
        paint(c, "5f8fb8", max(1, m * .006))
        I.rrect(c, x - W * .3, ground - .16 * m, .4 * m, .12 * m, .05 * m)
        paint(c, "f3ead8", max(1, m * .006))
        # lantern
        lx, ly = x + m * .62, ground
        I.rrect(c, lx - m * .07, ly - m * .26, m * .14, m * .22, m * .02)
        paint(c, "2b2b33", max(1, m * .006))
        I.rrect(c, lx - m * .05, ly - m * .23, m * .1, m * .16, m * .015)
        c.set_source_rgb(*C("ffd98a"))
        c.fill()
        glow(c, lx, ly - m * .15, m * .25, "fff1c4", .8 * lamp)
        c.new_path()
        c.arc(lx, ly - m * .28, m * .04, math.pi, 0)
        c.set_source_rgb(*C("2b2b33"))
        c.set_line_width(max(1, m * .008))
        c.stroke()
        ibeam(c, (bl[0] + off[0], bl[1] + off[1]), bapex, bw, "6c7783")
        ibeam(c, (brt[0] + off[0], brt[1] + off[1]), bapex, bw, "6c7783")
        ibeam(c, bapex, apex, bw, "7e8a96")                  # ridge beam (going back)
    if part in ("front", "all"):
        ibeam(c, bl, (apex[0], apex[1] + bw * .2), bw)
        ibeam(c, brt, (apex[0], apex[1] + bw * .2), bw)
        # apex gusset plate + bolts
        poly(c, [(apex[0] - bw * .9, apex[1] + bw * .9), (apex[0], apex[1] - bw * .3), (apex[0] + bw * .9, apex[1] + bw * .9)])
        paint(c, "9aa6b2", max(1, m * .008), line="3e464f")
        for s in (-1, 0, 1):
            I.ell(c, apex[0] + s * bw * .35, apex[1] + bw * .45, bw * .08, bw * .08)
            c.set_source_rgb(*C("3e464f"))
            c.fill()
        for foot in (bl, brt):                               # base plates on the grass
            I.rrect(c, foot[0] - bw * .9, foot[1] - bw * .15, bw * 1.8, bw * .3, 2)
            paint(c, "5e6873", max(1, m * .006))
    return marks


# ================================================================== 15. BINGO CARDS
def bingo_card(c, x, y, m, seed=0, marked=(), rot=0., w_m=.2, col="e8574f"):
    """bingo card (20 cm wide) centred at (x, y): BINGO header, 5x5 numbers (column ranges 1-15 ... 61-75),
    FREE star centre, `marked` = list of (col, row) dabbed in translucent pink."""
    w = w_m * m
    h = w * 1.22
    rnd = random.Random(seed)
    nums = [rnd.sample(range(1 + 15 * i, 16 + 15 * i), 5) for i in range(5)]
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    I.rrect(c, -w / 2 + w * .02, -h / 2 + w * .03, w, h, w * .04)
    c.set_source_rgba(0, 0, 0, .15)
    c.fill()
    I.rrect(c, -w / 2, -h / 2, w, h, w * .04)
    paint(c, "fffaf0", max(1, w * .006), line="c9b9a0")
    I.rrect(c, -w / 2, -h / 2, w, h * .17, w * .04)
    c.set_source_rgb(*C(col))
    c.fill()
    cw = w * .9 / 5
    x0, y0 = -w * .45, -h / 2 + h * .2
    for i, ch in enumerate("BINGO"):
        text(c, ch, x0 + (i + .5) * cw, -h / 2 + h * .135, h * .12, "ffffff")
    for i in range(5):
        for j in range(5):
            cx, cy = x0 + i * cw, y0 + j * cw
            c.rectangle(cx, cy, cw, cw)
            c.set_source_rgb(*C("c9b9a0"))
            c.set_line_width(max(.6, w * .004))
            c.stroke()
            if (i, j) == (2, 2):
                star(c, cx + cw / 2, cy + cw / 2, cw * .32, .45, 5)
                c.set_source_rgb(*C(GOLD))
                c.fill()
            else:
                text(c, str(nums[i][j]), cx + cw / 2, cy + cw * .66, cw * .45, INK)
            if (i, j) in marked:
                I.ell(c, cx + cw / 2, cy + cw / 2, cw * .4, cw * .4)
                c.set_source_rgba(*C("ff3c8c"), .55)
                c.fill()
    c.restore()


def dabber(c, x, y, m, rot=0., col="ff3c8c"):
    """bingo dabber bottle (14 cm) standing on (x, y)."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    I.rrect(c, -.025 * m, -.11 * m, .05 * m, .11 * m, .012 * m)
    paint(c, col, max(1, m * .003))
    I.rrect(c, -.018 * m, -.14 * m, .036 * m, .035 * m, .01 * m)
    paint(c, "fffaf0", max(1, m * .003))
    I.rrect(c, -.02 * m, -.07 * m, .04 * m, .03 * m, .004 * m)
    c.set_source_rgba(1, 1, 1, .7)
    c.fill()
    c.restore()

# ================================================================== 16. THE STREET RIPPLE (stamp → the street jumps like a rug)
RIPPLE_SPEED, RIPPLE_AMP, RIPPLE_WL = 9., .45, 1.6          # m/s, m, m (crest half-width)


def ripple_dy(x, age, x0, m, d=0, speed=RIPPLE_SPEED, amp=RIPPLE_AMP, wl=RIPPLE_WL, fade=7.):
    """vertical offset (px, negative = up) of the street at world x: one rug-like crest leaves the stamp at x0 and
    travels outward (d = +1 / -1 one way, 0 both ways), losing height over `fade` s."""
    if age < 0:
        return 0.
    dist = (x - x0) * (d if d else (1 if x >= x0 else -1))
    if dist < -wl * m:
        return 0.
    front = speed * m * age
    z = (dist - front) / (wl * m)
    k = math.exp(-age / fade) * clamp(age / .08)
    near = clamp(1 - abs(dist) / (wl * m * 1.5)) * math.exp(-age * 6)      # the stamp dent itself
    flat = 1 - math.exp(-(dist / (.45 * m)) ** 2) if not d else 1.      # no crease at the stamp point
    return -amp * m * k * flat * (math.exp(-z * z * 2.2) - .18 * math.exp(-(z + 1.1) ** 2 * 3)) + near * .05 * m


def ripple_strip(c, src, sx, sy, sw, sh, dx, dy, age, x0, m, d=0, slice_px=4, under="4a3a34", **kw):
    """draw the part (sx, sy, sw, sh) of the cairo ImageSurface `src` at world (dx, dy), cut into vertical slices
    lifted by ripple_dy (x0 in world px). The gap under a lifted slice is filled with `under` (shadowed ground) —
    use for the road/pavement strip of a street plate (the plate's own strip is covered by this one)."""
    n = int(math.ceil(sw / slice_px))
    base = dy + sh
    pts = []
    for i in range(n + 1):
        wx = dx + min(sw, i * slice_px)
        pts.append((wx, ripple_dy(wx, age, x0, m, d, **kw)))
    # shadow under lifted parts
    c.new_path()
    c.move_to(dx, base)
    for wx, oy in pts:
        c.line_to(wx, base + min(0., oy))
    c.line_to(dx + sw, base)
    c.close_path()
    c.set_source_rgb(*C(under))
    c.fill()
    for i in range(n):
        wx = dx + i * slice_px
        oy = (pts[i][1] + pts[i + 1][1]) / 2
        c.save()
        c.rectangle(wx, dy + oy - 1, min(slice_px, sw - i * slice_px) + .6, sh + 2)
        c.clip()
        c.set_source_surface(src, dx - sx, dy - sy + oy)
        c.paint()
        # light on the front of the crest, shade on the back
        slope = (pts[i + 1][1] - pts[i][1]) / slice_px
        if abs(slope) > .02:
            c.rectangle(wx, dy + oy, slice_px + .6, sh)
            c.set_source_rgba(*((1, 1, .9) if slope < 0 else (0, 0, .05)), min(.22, abs(slope) * .35))
            c.fill()
        c.restore()


def ripple_hop(x, age, x0, m, d=0, lift=1.25, seed=0, **kw):
    """(dy, rot) for a prop standing on the street at world x: it rides the crest, gets thrown a bit higher than the
    street (ballistic), lands and settles. dy px (negative = up)."""
    speed = kw.get("speed", RIPPLE_SPEED)
    dist = abs(x - x0) if not d else (x - x0) * d
    t_arr = max(0., dist) / (speed * m)
    a = age - t_arr
    ride = ripple_dy(x, age, x0, m, d, **kw)
    if a < 0:
        return ride, 0.
    amp = -min(ride, ripple_dy(x, t_arr, x0, m, d, **kw))
    h = max(amp, kw.get("amp", RIPPLE_AMP) * m * math.exp(-t_arr / 7.)) * lift
    g = 9.8 * m
    v = math.sqrt(2 * g * h)
    yb = -(v * a - g * a * a / 2)
    rnd = random.Random(seed)
    spin = rnd.uniform(-.35, .35)
    t_land = 2 * v / g
    if a < t_land:
        return min(ride, yb), spin * math.sin(math.pi * a / t_land)
    b = a - t_land                                          # small bounce
    if b < .2:
        return -(v * .25 * b - g * b * b / 2) if v * .25 * b > g * b * b / 2 else 0., 0.
    return 0., 0.


def ripple_dust(c, y, x0, x1, age, xs, m, d=0, **kw):
    """dust puffs kicked up along the crest between x0 and x1 at ground y (xs = stamp x)."""
    if age < 0 or age > 6:
        return
    speed = kw.get("speed", RIPPLE_SPEED)
    for s in ((d,) if d else (1, -1)):
        fx = xs + s * speed * m * age
        if not x0 - m < fx < x1 + m:
            continue
        for j in range(4):
            u = ((age * 3 + j * .25) % 1)
            glow(c, fx - s * (j * .4 * m + u * .6 * m), y - .1 * m - u * .4 * m, m * (.25 + .4 * u), "e8dccb",
                 .5 * (1 - u) * math.exp(-age / 4))


def stamp_ring(c, x, y, m, age):
    """the stamp itself: a flat dust ring + cracks around the foot (age 0..0.8)."""
    if not 0 <= age < .8:
        return
    u = age / .8
    I.ell(c, x, y, m * (.2 + 1.2 * u), m * (.05 + .2 * u))
    c.set_source_rgba(*C("e8dccb"), .7 * (1 - u))
    c.set_line_width(m * .08 * (1 - u) + 1)
    c.stroke()
    for i in range(5):
        a = (i - 2) * .5
        line(c, [(x, y), (x + math.cos(a) * m * .4, y + abs(math.sin(a)) * m * .06)], "5a4c45", max(1, m * .012), 1 - u)
        line(c, [(x, y), (x - math.cos(a) * m * .4, y + abs(math.sin(a)) * m * .06)], "5a4c45", max(1, m * .012), 1 - u)


# ================================================================== 17. FIVE-LEVEL WEDDING CAKE
CAKE_TIERS = ((.56, .17), (.47, .16), (.38, .15), (.29, .14), (.2, .13))     # width, height (m)


def wedding_cake(c, x, base_y, m, rot=0., tiers=5, topper=True, stand=True, squash=0., pivot=None):
    """five-tier wedding cake on a gold stand; (x, base_y) = bottom centre of the stand. rot around `pivot`
    (default: the cake's middle). squash 0..1 flattens it (landing). Total height ~1.0 m with topper."""
    lw = max(1., m * .004)
    tot = sum(h for _, h in CAKE_TIERS[:tiers]) + (.06 if stand else 0)
    pv = pivot or (x, base_y - tot * m / 2)
    c.save()
    c.translate(*pv)
    c.rotate(rot)
    c.translate(-pv[0], -pv[1])
    c.translate(x, base_y)
    c.scale(1 + squash * .35, 1 - squash * .55)
    y = 0.
    if stand:
        poly(c, [(-.12 * m, 0), (-.05 * m, -.04 * m), (.05 * m, -.04 * m), (.12 * m, 0)])
        paint(c, GOLD, lw, line="a8792a")
        I.ell(c, 0, -.045 * m, .33 * m, .02 * m)
        paint(c, GOLD2, lw, line="a8792a")
        y = -.06 * m
    for i, (w, h) in enumerate(CAKE_TIERS[:tiers]):
        W, Hh = w * m, h * m
        I.rrect(c, -W / 2, y - Hh, W, Hh, m * .015)
        g = cairo.LinearGradient(-W / 2, 0, W / 2, 0)
        g.add_color_stop_rgb(0, *C("fffdf6"))
        g.add_color_stop_rgb(.7, *C("fbf1e2"))
        g.add_color_stop_rgb(1, *C("eadac2"))
        c.set_source(g)
        c.fill_preserve()
        c.set_source_rgb(*C("c9b393"))
        c.set_line_width(lw)
        c.stroke()
        # drape swags + pearl border + roses
        for j in range(int(w / .09)):
            sx = -W / 2 + (j + .5) * W / int(w / .09)
            c.new_path()
            c.arc(sx, y - Hh * .72, W / int(w / .09) * .45, .2, math.pi - .2)
            c.set_source_rgb(*C("f6b3c6"))
            c.set_line_width(max(1, m * .006))
            c.stroke()
        for j in range(int(w / .025)):
            I.ell(c, -W / 2 + (j + .5) * W / int(w / .025), y - m * .008, m * .008, m * .008)
            c.set_source_rgb(*C("fff8ea"))
            c.fill_preserve()
            c.set_source_rgb(*C("d9c4a4"))
            c.set_line_width(max(.6, lw * .5))
            c.stroke()
        for sx in (-W * .3, W * .32):
            I.ell(c, sx, y - Hh, m * .022, m * .018)
            paint(c, "f27ea0", lw, line="c4526f")
            I.ell(c, sx + m * .02, y - Hh + m * .004, m * .012, m * .006, .4)
            paint(c, "7cc06a", lw * .5)
        y -= Hh
    if topper and tiers == 5:
        # little bride (white) + groom (black) figurine
        for sx, col in ((-.03, "2a2730"), (.03, "fbf8f2")):
            I.rrect(c, (sx - .018) * m, y - .07 * m, .036 * m, .07 * m, .012 * m)
            paint(c, col, lw)
            I.ell(c, sx * m, y - .085 * m, .016 * m, .016 * m)
            paint(c, "2a2730", lw)
        c.new_path()
        c.arc(0, y - .07 * m, .055 * m, math.pi * 1.1, math.pi * 1.9)
        c.set_source_rgb(*C(GOLD))
        c.set_line_width(max(1, m * .006))
        c.stroke()
    c.restore()


def cake_path(age, p0, p1, apex_m, m, dur=1.1, spin=1.6):
    """(x, y, rot, k) of the cake base flying p0 -> p1 (parabola, apex_m metres above the higher end), k 0..1."""
    k = clamp(age / dur)
    top = min(p0[1], p1[1]) - apex_m * m
    # quadratic Bezier through the apex
    cx = (p0[0] + p1[0]) / 2
    cy = 2 * top - (p0[1] + p1[1]) / 2
    x = (1 - k) ** 2 * p0[0] + 2 * (1 - k) * k * cx + k * k * p1[0]
    y = (1 - k) ** 2 * p0[1] + 2 * (1 - k) * k * cy + k * k * p1[1]
    return x, y, spin * math.sin(math.pi * k) * .35 + spin * k * .25, k


def cake_on_head(c, hx, hy, R, m, age, ground=None, d=1):
    """the cake lands on the groom's head (hx, hy, R). age 0 = impact: frosting splash + chunks fly (to `ground`),
    then a squashed 'cake hat' stays: lower tiers squeezed round the head top, the upper tiers tilted on it,
    the topper askew, slow icing drips down the head. Draw AFTER the groom."""
    if age < 0:
        return
    rnd = random.Random(12)
    lw = max(1., m * .004)
    k = ease(age / .12)
    # chunks + crumbs flying out
    if age < 1.4:
        for i in range(14):
            vx = rnd.uniform(-2.2, 2.2) * m
            vy = -rnd.uniform(1, 3) * m
            px, py = hx + vx * age, hy - R + vy * age + 4.9 * m * age * age
            if ground is not None and py > ground:
                py = ground
            s = m * rnd.uniform(.02, .045)
            c.save()
            c.translate(px, py)
            c.rotate(age * rnd.uniform(-8, 8))
            I.rrect(c, -s, -s * .7, 2 * s, 1.4 * s, s * .4)
            paint(c, "fffaf0" if i % 3 else "f6b3c6", lw, line="c9b393")
            c.restore()
    # squashed hat: a frosting dome over the top of the head, lower edge above the eyes, drips run down
    w = R * (1.12 + .2 * (1 - k))
    edge = hy - R * .5
    top = hy - R * (.95 + .45 * k)
    c.new_path()
    c.move_to(hx - w, edge)
    c.curve_to(hx - w * 1.02, top - R * .25, hx + w * 1.02, top - R * .25, hx + w, edge)
    for i in range(9, -1, -1):                              # dripping lower edge
        px = hx - w + 2 * w * i / 9
        dl = R * (.05 + .12 * ((i * 37) % 5) / 5) * (1 + 1.2 * ease(clamp(age / 4)) * (i % 2))
        c.line_to(px, edge + dl)
    c.close_path()
    g = cairo.LinearGradient(0, top, 0, hy)
    g.add_color_stop_rgb(0, *C("fffdf6"))
    g.add_color_stop_rgb(1, *C("efe2cd"))
    c.set_source(g)
    c.fill_preserve()
    c.set_source_rgb(*C("c9b393"))
    c.set_line_width(lw)
    c.stroke()
    for sx in (-.6, -.1, .45):
        I.ell(c, hx + sx * w, edge - R * .12, m * .022, m * .018)
        paint(c, "f27ea0", lw, line="c4526f")
    # tilted upper tiers on top
    c.save()
    c.translate(hx + d * R * .1, top + R * .1)
    c.rotate(d * .22)
    y = 0.
    for (wt, ht) in CAKE_TIERS[2:]:
        W, Hh = wt * m * .95, ht * m * .8
        I.rrect(c, -W / 2, y - Hh, W, Hh, m * .015)
        paint(c, "fbf3e6", lw, line="c9b393")
        c.new_path()
        c.arc(0, y - Hh * .6, W * .3, .3, math.pi - .3)
        c.set_source_rgb(*C("f6b3c6"))
        c.set_line_width(max(1, m * .006))
        c.stroke()
        y -= Hh
    c.restore()
    if age < .5:                                            # splash ring
        u = age / .5
        for i in range(10):
            a = math.pi + i * math.pi / 9
            r0 = R * (1.4 + 1.2 * u)
            I.ell(c, hx + math.cos(a) * r0, top + R * .4 + math.sin(a) * r0 * .5, m * .02 * (1 - u) + 1, m * .02 * (1 - u) + 1)
            c.set_source_rgba(1, .99, .95, 1 - u)
            c.fill()


# ================================================================== 18. ARENA: LED SCOREBOARD CUBE
def _face_matrix(c, o, ex, ey):
    """map unit square (0..1, 0..1) to the parallelogram with origin o and edge vectors ex, ey."""
    c.transform(cairo.Matrix(ex[0], ex[1], ey[0], ey[1], o[0], o[1]))


def _led_screen(c, label, bg, fg, t, lit, glow_col, sub=None):
    """draw an LED screen into the unit square (call after _face_matrix)."""
    c.rectangle(0, 0, 1, 1)
    c.set_source_rgb(*C(bg))
    c.fill()
    if lit > 0:
        g = cairo.LinearGradient(0, 0, 0, 1)
        g.add_color_stop_rgba(0, *C(glow_col), .35 * lit)
        g.add_color_stop_rgba(1, *C(glow_col), .05 * lit)
        c.rectangle(0, 0, 1, 1)
        c.set_source(g)
        c.fill()
        # scrolling light band
        u = (t * .35) % 1.4 - .2
        c.rectangle(u, 0, .08, 1)
        c.set_source_rgba(1, 1, 1, .08 * lit)
        c.fill()
    c.save()
    c.scale(1, 1)
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(.3)
    e = c.text_extents(label)
    sc = min(1., .86 / max(e.x_advance, .01))
    c.translate(.5, .56 if sub else .62)
    c.scale(sc, 1)
    c.move_to(-e.x_advance / 2, 0)
    c.set_source_rgba(*C(fg), .25 + .75 * lit)
    c.show_text(label)
    c.restore()
    if sub:
        c.save()
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(.13)
        e = c.text_extents(sub)
        c.move_to(.5 - e.x_advance / 2, .82)
        c.set_source_rgba(*C(fg), .2 + .6 * lit)
        c.show_text(sub)
        c.restore()
    # LED dot grid
    for i in range(1, 40):
        c.rectangle(i / 40, 0, .004, 1)
    for j in range(1, 24):
        c.rectangle(0, j / 24, 1, .006)
    c.set_source_rgba(0, 0, 0, .22)
    c.fill()


def cube_tops(cx, cy, m, rot=0., size_m=6.):
    """the scoreboard's 4 top corners (cable anchors) [left, near, right, far] in world px, without drawing.
    Draw cables() FIRST with these, then scoreboard() over them (the far cable must hide behind the cube)."""
    s = size_m * m
    hgt, a, b, a2, b2 = s * .62, s * .82, s * .2, s * .7, s * .17
    cr, sr = math.cos(rot), math.sin(rot)
    return [(cx + x * cr - y * sr, cy + x * sr + y * cr) for x, y in
            ((-a, b - hgt), (0, -hgt), (a2, b2 - hgt), (a2 - a, b + b2 - hgt))]


def scoreboard(c, cx, cy, m, t=0., rot=0., lit=1., size_m=6., flicker=0.):
    """the giant LED scoreboard cube hanging over the ring, seen from below at 3/4 (two side screens + the
    underside). (cx, cy) = the near bottom corner. Left screen KRUSHER (black/gold), right LOSER BEN (Ben blue),
    underside = steel grid with lamps. rot tilts the whole cube (falling). flicker 0..1 makes screens blink
    (cables snapping). Returns cube_tops(...). Order: cables(c, cube_tops(...), ...) then scoreboard(...)."""
    s = size_m * m
    hgt = s * .62
    a, b = s * .82, s * .2                                   # left edge vector (-a, +b)
    a2, b2 = s * .7, s * .17                                  # right edge vector (+a2, +b2)
    F = (0., 0.)
    Lb, Rb = (-a, b), (a2, b2)
    Bk = (a2 - a, b + b2)
    up = (0, -hgt)
    def W(p):
        x, y = p
        cr, sr = math.cos(rot), math.sin(rot)
        return (cx + x * cr - y * sr, cy + x * sr + y * cr)
    lit_eff = lit * (1 - flicker * (1 if int(t * 17) % 3 == 0 else 0))
    lw = max(1., m * .03)
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    # underside (visible from below): steel frame + lamps
    poly(c, [F, Rb, Bk, Lb])
    paint(c, "2a2f3d", lw, line="12141c")
    for i in range(1, 6):
        u = i / 6
        line(c, [(Lb[0] * (1 - u) + 0 * u, Lb[1] * (1 - u)), (Bk[0] * (1 - u) + Rb[0] * u, Bk[1] * (1 - u) + Rb[1] * u)], "3d4456", max(1, lw * .7))
        line(c, [(Rb[0] * u, Rb[1] * u), (Lb[0] + (Bk[0] - Lb[0]) * u, Lb[1] + (Bk[1] - Lb[1]) * u)], "3d4456", max(1, lw * .7))
    for i in range(3):
        for j in range(3):
            u, v = (i + .5) / 3, (j + .5) / 3
            px = Lb[0] * u + Rb[0] * v
            py = Lb[1] * u + Rb[1] * v
            glow(c, px, py, s * .04, "fff3c8", .9 * lit_eff)
            I.ell(c, px, py, s * .012, s * .008)
            c.set_source_rgba(1, .98, .9, .4 + .6 * lit_eff)
            c.fill()
    # side faces
    for (o, ex, label, bg, fg, gc, sub) in (
            ((Lb[0], Lb[1] - hgt), (a, -b), "KRUSHER", "1a1418", GOLD, "e8a23a", "99 - 0"),
            ((0, -hgt), (a2, b2), "LOSER BEN", "0f2a55", "ffffff", "2879dc", "0 - 0")):
        c.save()
        _face_matrix(c, o, ex, (0, hgt))
        c.rectangle(-.03, -.04, 1.06, 1.08)                  # steel frame
        c.set_source_rgb(*C("1b1e28"))
        c.fill()
        c.save()
        c.translate(.04, .1)
        c.scale(.92, .8)
        _led_screen(c, label, bg, fg, t, lit_eff, gc, sub)
        c.restore()
        # gold trims (top + bottom bands)
        c.rectangle(0, 0, 1, .06)
        c.rectangle(0, .94, 1, .06)
        c.set_source_rgb(*C(GOLD))
        c.fill()
        c.restore()
    # edges
    for p, q in ((F, (0, -hgt)), (Lb, (Lb[0], Lb[1] - hgt)), (Rb, (Rb[0], Rb[1] - hgt)), (F, Lb), (F, Rb),
                 ((0, -hgt), (Lb[0], Lb[1] - hgt)), ((0, -hgt), (Rb[0], Rb[1] - hgt))):
        line(c, [p, q], "0d0f15", lw * 1.4)
    if lit_eff > 0:
        glow(c, 0, b * .6, s * .5, "ffe3a0", .12 * lit_eff)
    c.restore()
    tops = [W((Lb[0], Lb[1] - hgt)), W((0, -hgt)), W((Rb[0], Rb[1] - hgt)), W((Bk[0], Bk[1] - hgt))]
    return tops


def cables(c, anchors, roof_y, m, snap=None, t=0., col="1e2029"):
    """steel cables from the cube's top corners up to the roof truss at roof_y. snap = list of ages per cable
    (None = intact): at snap the cable breaks ~.6 m below the roof, sparks fly; the upper piece whips up and
    sways, the lower piece falls slack with the cube (curls)."""
    w = max(2., m * .035)
    for i, a in enumerate(anchors):
        sa = None if snap is None else snap[i]
        top = (a[0] + (i - 1.5) * m * .15, roof_y)
        if sa is None or sa < 0:
            line(c, [a, top], col, w)
            line(c, [(a[0] + 1, a[1]), (top[0] + 1, top[1])], "6c7280", max(1, w * .3), .7)
            continue
        brk = (top[0], top[1] + m * .6)
        # upper stub whips
        ang = math.sin(sa * 14) * math.exp(-sa * 3) * 1.2
        L = m * .6
        line(c, [top, (top[0] + math.sin(ang) * L, top[1] + math.cos(ang) * L * (.6 + .4 * math.exp(-sa * 2)))], col, w)
        # lower piece: slack curl from the anchor up
        Lc = math.dist(a, brk)
        pts = []
        for j in range(16):
            u = j / 15
            curl = math.sin(u * math.pi * (2 + sa * 4)) * m * .4 * u * min(1, sa * 4)
            px = a[0] + (brk[0] - a[0]) * u * (1 - .5 * min(1, sa * 2)) + curl
            py = a[1] - Lc * u * (1 - .6 * min(1, sa * 2))
            pts.append((px, py))
        line(c, pts, col, w)
        if sa < .5:                                          # sparks at the break
            u = sa / .5
            rnd = random.Random(i)
            for j in range(10):
                an = rnd.uniform(0, math.tau)
                v = rnd.uniform(2, 5) * m
                sx, sy = brk[0] + math.cos(an) * v * sa, brk[1] + math.sin(an) * v * sa + 4.9 * m * sa * sa
                line(c, [(sx, sy), (sx - math.cos(an) * m * .12, sy - math.sin(an) * m * .12)], "ffd36a", max(1, m * .02), 1 - u)
            sparkle(c, *brk, m * .25 * (1 - u), 1 - u)


def fall_streaks(c, x0, x1, y_top, y_bot, m, t, k=1., seed=0):
    """slow-motion speed streaks above a falling object (between x0..x1, streaks from y_top down to y_bot) +
    hanging dust motes. k = strength."""
    if k <= 0:
        return
    rnd = random.Random(seed)
    for i in range(22):
        x = rnd.uniform(x0, x1)
        L = rnd.uniform(.3, 1) * (y_bot - y_top)
        u = (t * .25 + rnd.random()) % 1
        y = y_top + (y_bot - y_top - L) * u
        g = cairo.LinearGradient(0, y, 0, y + L)
        g.add_color_stop_rgba(0, 1, 1, 1, 0)
        g.add_color_stop_rgba(1, 1, .96, .85, .35 * k)
        c.rectangle(x, y, max(1, m * .02), L)
        c.set_source(g)
        c.fill()
    for i in range(30):
        x = rnd.uniform(x0 - m, x1 + m)
        y = rnd.uniform(y_top, y_bot) - t * m * .05
        r = m * rnd.uniform(.015, .04)
        glow(c, x, y, r * 3, "fff1c4", .25 * k)
        I.ell(c, x, y, r, r)
        c.set_source_rgba(1, .95, .8, .6 * k)
        c.fill()


def slowmo_debris(c, cx, cy, m, t, k=1., n=14, seed=4, spread=4.):
    """small steel/plastic fragments floating and turning slowly around (cx, cy) (slow motion)."""
    rnd = random.Random(seed)
    for i in range(n):
        x = cx + rnd.uniform(-spread, spread) * m + t * rnd.uniform(-.2, .2) * m
        y = cy + rnd.uniform(-spread * .5, spread * .3) * m + t * m * .08
        s = m * rnd.uniform(.05, .14)
        c.save()
        c.translate(x, y)
        c.rotate(t * rnd.uniform(-.8, .8) + i)
        poly(c, [(-s, -s * .4), (s * .8, -s * .6), (s, s * .3), (-s * .6, s * .5)])
        paint(c, ("2a2f3d", GOLD, "3d4456")[i % 3], max(1, m * .008), a=k)
        c.restore()


def dust_burst(c, x, y, m, age, size=1., col="d9cbb8"):
    """dust cloud rolling out along the floor from (x, y) (landing / ring floor crack), age 0..2.5."""
    if not 0 <= age < 2.5:
        return
    u = age / 2.5
    k = 1 - (1 - u) ** 3
    rnd = random.Random(int(x) % 97)
    for i in range(16):
        s = (-1) ** i
        r0 = size * m * (.3 + rnd.uniform(.5, 2.6) * k)
        px = x + s * r0
        py = y - size * m * rnd.uniform(0, .5) * k
        radius=size*m*(.08+.27*k)*rnd.uniform(.6,1.1)
        py=min(py,y-radius*.33)
        c.new_path()
        for j in range(6):
            a=j*math.tau/6
            c.new_sub_path()
            c.arc(px+radius*.56*math.cos(a),py+radius*.4*math.sin(a),radius*.58,0,math.tau)
        c.set_source_rgba(*C(col),.89*(1-u));c.fill()
        I.ell(c,px-radius*.32,py-radius*.53,radius*.44,radius*.21)
        c.set_source_rgba(*lt(col,.62),.67*(1-u));c.fill()


def floor_crack(c, x, y, m, k=1., seed=3, col="2b2630"):
    """cracks in the ring canvas/floor around a landing spot (k 0..1 grows), flattened for perspective."""
    if k <= 0:
        return
    rnd = random.Random(seed)
    for i in range(9):
        a = i * math.tau / 9 + rnd.uniform(-.2, .2)
        px, py = x, y
        pts = [(px, py)]
        L = m * rnd.uniform(.6, 1.4) * k
        for j in range(4):
            aa = a + rnd.uniform(-.4, .4)
            px += math.cos(aa) * L / 4
            py += math.sin(aa) * L / 4 * .25
            pts.append((px, py))
        line(c,[(xx,yy+2) for xx,yy in pts],"fff1cc",max(2,m*.048),.64)
        for j in range(4):
            line(c,pts[j:j+2],col,max(1,m*(.063-.015*j)))
        bx,by=pts[2]
        line(c,[(bx,by),(bx+.16*L,by-.048*L),(bx+.23*L,by-.04*L)],col,max(1,m*.016))
    I.ell(c, x, y, m * .5 * k, m * .1 * k)
    c.set_source_rgba(0, 0, 0, .25)
    c.fill()


# ================================================================== 19. CROWD CAMERA FLASHES
def crowd_flashes(c, x0, y0, x1, y1, t, rate=8., seed=0, size=16., col="ffffff"):
    """phone/camera flashes popping in the stands (rect x0..x1, y0..y1), deterministic in t: each flash lives
    .2 s (star + glow + tiny phone glint). Perspective: flashes higher up are smaller."""
    life = .2
    i0, i1 = int((t - life) * rate) - 1, int(t * rate) + 1
    for i in range(i0, i1 + 1):
        rnd = random.Random(i * 104729 + seed)
        born = i / rate + rnd.uniform(0, 1 / rate)
        a = t - born
        if not 0 <= a < life:
            continue
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        sc = size * (.5 + .5 * (y - y0) / max(1, y1 - y0))
        k = 1 - a / life
        glow(c, x, y, sc * 3, col, .6 * k)
        star(c, x, y, sc * (1.4 + .4 * k), .12, 4, .1)
        c.set_source_rgba(1, 1, 1, .9 * k)
        c.fill()
        I.ell(c, x, y, sc * .35, sc * .35)
        c.set_source_rgba(1, 1, 1, k)
        c.fill()


# ================================================================== 20. NEWS LOWER-THIRD, WATCHING COUNTER, TV PROMO
def lower_third(c, x, y, w, age, title="KRUSHER vs LOSER BEN", tag="TONIGHT", ticker="WORLD CHAMPION KRUSHER (99-0) "
                "MEETS THE INTERNET'S FAVOURITE LOSER  •  LIVE FROM CITY ARENA  •  ", t=None):
    """broadcast lower third at (x, y) = left/top, width w (inside a TV screen — never as a caption).
    Slides in over .4 s from age 0; LIVE pill with a blinking dot, navy bar + gold edge, TONIGHT tag, ticker."""
    t = age if t is None else t
    k = ease(age / .4)
    if k <= 0:
        return
    h = w * .085
    c.save()
    c.rectangle(x, y - h * .9, w, h * 2.6)
    c.clip()
    c.translate(-(1 - k) * w, 0)
    # LIVE pill
    live_width = text_w(c, "LIVE", h * .42)
    I.rrect(c, x, y - h * .78, live_width + .62*h, h * .62, h * .12)
    c.set_source_rgb(*C("e0243a"))
    c.fill()
    if int(t * 2) % 2 == 0:
        I.ell(c, x + h * .21, y - h * .47, h * .1, h * .1)
        c.set_source_rgb(1, 1, 1)
        c.fill()
    text(c, "LIVE", x + h * .44, y - h * .3, h * .42, "ffffff", anchor="l")
    # main bar
    I.rrect(c, x, y, w * .86, h, h * .1)
    grad_fill(c, x, y, x, y + h, ((0, NAVY2), (1, NAVY)))
    c.new_path()
    c.rectangle(x, y + h - h * .08, w * .86, h * .08)
    c.set_source_rgb(*C(GOLD))
    c.fill()
    sz = h * .56
    tw = text_w(c, title, sz)
    sz *= min(1, w * .6 / max(tw, 1))
    text(c, title, x + w * .02, y + h * .7, sz, "ffffff", "l")
    # tag
    I.rrect(c, x + w * .66, y + h * .14, w * .18, h * .72, h * .1)
    c.set_source_rgb(*C(GOLD))
    c.fill()
    text(c, tag, x + w * .75, y + h * .66, h * .42, NAVY)
    # ticker
    c.rectangle(x, y + h, w, h * .62)
    c.set_source_rgb(*C("f4f1ea"))
    c.fill()
    c.save()
    c.rectangle(x, y + h, w, h * .62)
    c.clip()
    step = text_w(c, ticker, h * .36)
    off = (t * w * .12) % step
    for i in range(3):
        text(c, ticker, x + w * .01 + i * step - off, y + h * 1.45, h * .36, NAVY, "l")
    c.restore()
    c.restore()


def _eye_icon(c, x, y, s, col):
    c.new_path()
    c.move_to(x - s, y)
    c.curve_to(x - s * .5, y - s * .7, x + s * .5, y - s * .7, x + s, y)
    c.curve_to(x + s * .5, y + s * .7, x - s * .5, y + s * .7, x - s, y)
    c.close_path()
    c.set_source_rgb(*C(col))
    c.fill()
    I.ell(c, x, y, s * .32, s * .32)
    c.set_source_rgb(*C(NAVY))
    c.fill()


def watching_counter(c, x, y, s, value, frm=None, k=1., t=0.):
    """'40,000,000 WATCHING' broadcast counter, (x, y) = left middle, s = height px. Digits roll from `frm`
    (number) to `value` with k 0..1 (odometer, fixed-width cells)."""
    to = f"{value:,}"
    fr = f"{frm:,}" if frm is not None else to
    n = max(len(to), len(fr))
    to, fr = to.rjust(n), fr.rjust(n)
    cw = s * .48
    wid = [cw * (.42 if ch == "," else 1) for ch in to]
    tot = sum(wid)
    W = s * 1.3 + tot + s * 4.2
    I.rrect(c, x, y - s / 2, W, s, s * .2)
    grad_fill(c, x, y - s / 2, x, y + s / 2, ((0, NAVY2), (1, NAVY)))
    c.set_source_rgba(*C(GOLD), 1)
    c.set_line_width(max(1, s * .05))
    c.stroke()
    I.ell(c, x + s * .35, y, s * .13, s * .13)
    c.set_source_rgb(*C("e0243a") if int(t * 2) % 2 == 0 else C("7a1422"))
    c.fill()
    _eye_icon(c, x + s * .85, y, s * .28, "ffffff")
    x0 = x + s * 1.3
    c.save()
    c.rectangle(x0, y - s * .42, tot, s * .84)
    c.clip()
    px = x0
    for i in range(n):
        j = n - 1 - i
        kk = ease(clamp((k - .35*j/max(1,n-1)) / .65))
        a0, b0 = fr[i], to[i]
        cx = px + wid[i] / 2
        px += wid[i]
        base = y + s * .3
        if a0 == b0 or kk<=0 or kk>=1:
            text(c, b0 if kk>=1 else a0, cx, base, s * .78, "ffffff")
        elif a0.isdigit() and b0.isdigit():
            steps = (int(b0) - int(a0)) % 10 + 10
            pos = steps * kk
            d0 = (int(a0) + int(pos)) % 10
            fr_ = pos - int(pos)
            text(c, str(d0), cx, base - fr_ * s, s * .78, "ffffff")
            text(c, str((d0 + 1) % 10), cx, base - fr_ * s + s, s * .78, "ffffff")
        else:
            text(c, a0.strip(), cx, base - kk * s, s * .78, "ffffff")
            text(c, b0.strip(), cx, base + (1 - kk) * s, s * .78, "ffffff")
    c.restore()
    text(c, "WATCHING", x0 + tot + s * .3, y + s * .27, s * .62, GOLD, "l")


def tv_promo(c, x, y, w, h, t, faces=None, live=True):
    """the KRUSHER vs LOSER BEN promo on a TV / big screen rect. faces(c, left_rect, right_rect) lets the shot draw
    the real cast heads (lo_cast) into the two portrait slots; without it, simple silhouettes. Includes the
    lower third (slides in at t=.6) and screen glare."""
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    c.rectangle(x, y, w, h)
    grad_fill(c, x, y, x, y + h, ((0, NAVY2), (1, NAVY)))
    c.new_path()
    for i in range(14):                                      # gold rays from the centre
        a = i * math.tau / 14 + t * .1
        poly(c, [(x + w / 2, y + h * .45), (x + w / 2 + math.cos(a) * w, y + h * .45 + math.sin(a) * w),
                 (x + w / 2 + math.cos(a + .12) * w, y + h * .45 + math.sin(a + .12) * w)])
        c.set_source_rgba(*C(GOLD), .12)
        c.fill()
    L = (x + w * .06, y + h * .12, w * .36, h * .58)
    R = (x + w * .58, y + h * .12, w * .36, h * .58)
    for (rx, ry, rw, rh), col in ((L, "e8a23a"), (R, "2879dc")):
        glow(c, rx + rw / 2, ry + rh * .6, rw * .6, col, .5)
    if faces:
        faces(c, L, R)
    else:
        for (rx, ry, rw, rh), sc in ((L, 1.), (R, .7)):
            I.ell(c, rx + rw / 2, ry + rh * .38, rw * .2 * sc, rw * .2 * sc)
            c.set_source_rgb(*C("0d0f15"))
            c.fill()
            I.rrect(c, rx + rw / 2 - rw * .3 * sc, ry + rh * .38 + rw * .18 * sc, rw * .6 * sc, rh, rw * .1)
            c.fill()
    text(c, "VS", x + w / 2, y + h * .5, h * .2, GOLD)
    if live:
        lower_third(c, x + w * .04, y + h * .76, w * .92, t - .6, t=t)
    # glare
    poly(c, [(x, y), (x + w * .35, y), (x + w * .1, y + h), (x, y + h)])
    c.set_source_rgba(1, 1, 1, .06)
    c.fill()
    c.restore()


# ================================================================== 21. KRUSHER'S CAR (carried like a gym bag)
CAR_L, CAR_H = 4.5, 1.32


def car_pose(d=1):
    return dict(emo="smile",face=-.18*d,reach={"r" if d>0 else "l":(.394*d,-1.045)})


def krusher_car(c, gx, gy, m, d=1, swing=0., strap=.22, ground=None, lights=0.):
    """black sports coupe with gold stripe and gold rims at REAL scale (4.5 x 1.32 m), hanging from a gym-bag
    strap whose top loop is at the grip (gx, gy) = Krusher's hand. strap = strap drop to the roof (m). The car
    faces d. swing = pendulum angle (rad). ground draws a soft shadow at that y. Returns dict(bottom = exact y of the
    lowest tyre point incl. swing — keep it >= 0.05 m above the ground, roof=(x, y)). Use car_pose(d) and |swing| <= .10 for at least 0.30 m clearance.
    The car hangs BEHIND the carrier: draw it before Krusher, his hand ball on the grip loop."""
    lw = max(1., m * .012)
    L, H = CAR_L * m, CAR_H * m
    roof_drop = strap * m
    if ground is not None:
        I.ell(c, gx + math.sin(swing) * (roof_drop + H), ground, L * .5, m * .12)
        c.set_source_rgba(0, 0, 0, .18)
        c.fill()
    c.save()
    c.translate(gx, gy)
    c.rotate(-swing)
    # strap: two webbing bands from the grip loop down to the roof rails
    for u, v in ((.404, .012), (.6, .035)):                 # clamps ON the roof line (car-local u along, v down)
        sx = d * (u - .5) * L
        sy = roof_drop + v * H
        line(c, [(math.copysign(.08 * m, sx), m * .03), (sx, sy)], "0e0e12", m * .085)
        line(c, [(math.copysign(.08 * m, sx), m * .03), (sx, sy)], GOLD, m * .06)
        line(c, [(math.copysign(.08 * m, sx), m * .03), (sx, sy)], "1b1922", m * .035)
        I.rrect(c, sx - m * .07, sy - m * .03, m * .14, m * .05, m * .015)              # roof clamp
        paint(c, "8a8f98", lw)
    I.rrect(c, -m * .13, -m * .035, m * .26, m * .09, m * .045)                          # padded handle
    paint(c, "1b1922", lw, line="0e0e12")
    line(c, [(-m * .1, 0), (m * .1, 0)], GOLD, m * .012)
    c.translate(0, roof_drop)
    c.scale(d, 1)
    # body, origin = roof centre; car spans x -L/2..L/2 (front = +x), y 0..H (bottom)
    X0 = -L * .5
    def P(u, v):
        return (X0 + u * L, v * H)
    wheel_u = (.19, .8)
    R = .34 * m
    # lower body silhouette with wheel arches
    c.new_path()
    c.move_to(*P(.0, .5))
    c.line_to(*P(.02, .78))
    c.line_to(*P(.1, .8))
    for wu in wheel_u:
        cxw, cyw = P(wu, .78)
        c.line_to(cxw - R * 1.15, cyw)
        c.arc(cxw, cyw + R * .05, R * 1.15, math.pi, 0)
    c.line_to(*P(.98, .8))
    c.line_to(*P(1., .6))
    c.line_to(*P(.99, .42))
    c.curve_to(*P(.9, .33), *P(.78, .3), *P(.68, .27))
    c.curve_to(*P(.6, .0), *P(.55, -.02), *P(.4, .0))
    c.curve_to(*P(.3, .02), *P(.22, .12), *P(.14, .28))
    c.curve_to(*P(.06, .33), *P(.01, .38), *P(.0, .5))
    c.close_path()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *C("4a4656"))
    g.add_color_stop_rgb(.45, *C("2a2733"))
    g.add_color_stop_rgb(.5, *C("1b1922"))
    g.add_color_stop_rgb(1, *C("121118"))
    c.set_source(g)
    c.fill_preserve()
    c.set_source_rgb(*C("07060a"))
    c.set_line_width(lw)
    c.stroke()
    # windows (tinted) + pillars
    for (u0, u1) in ((.3, .47), (.5, .65)):
        c.new_path()
        c.move_to(*P(u0 + (.03 if u0 > .4 else .05), .06))
        c.line_to(*P(u1 - (.07 if u1 > .6 else 0), .06))
        c.line_to(*P(u1, .26))
        c.line_to(*P(u0, .26))
        c.close_path()
        g2 = cairo.LinearGradient(*P(u0, .06), *P(u1, .26))
        g2.add_color_stop_rgb(0, *C("5a6a86"))
        g2.add_color_stop_rgb(1, *C("1f2636"))
        c.set_source(g2)
        c.fill()
        line(c, [P(u0 + .05, .22), P(u0 + .09, .09)], "ffffff", m * .03, .25)
    # gold stripe on the shoulder crease
    line(c, [P(.03, .47), P(.97, .44)], GOLD, m * .05)
    line(c, [P(.03, .45), P(.97, .42)], GOLD2, m * .015)
    # door line, handle, mirror
    line(c, [P(.48, .28), P(.48, .76)], "07060a", lw)
    I.rrect(c, *P(.52, .5), .12 * m, .03 * m, .01 * m)
    paint(c, GOLD, lw * .5)
    poly(c, [P(.66, .27), P(.7, .22), P(.73, .27)])
    paint(c, "2a2733", lw)
    # lights
    poly(c, [P(.93, .37), P(.995, .43), P(.99, .5), P(.95, .47)])
    paint(c, "fff4c8", lw * .5)
    if lights > 0:
        glow(c, *P(1., .45), m * .6, "fff4c8", .5 * lights)
    poly(c, [P(.0, .44), P(.04, .4), P(.05, .5), P(.003, .52)])
    paint(c, "e0243a", lw * .5)
    # sills + bumpers
    line(c, [P(.27, .82), P(.72, .82)], "07060a", m * .06)
    line(c, [P(.0, .7), P(.06, .74)], "07060a", m * .07)
    line(c, [P(.95, .74), P(1., .7)], "07060a", m * .07)
    # wheel wells (dark inside the arch, never see-through), then tyres + 7-spoke gold rims
    for wu in wheel_u:
        cxw, cyw = P(wu, .78)
        c.save()
        c.rectangle(cxw - R * 1.3, cyw - R * 1.3, R * 2.6, R * 1.3 + .02 * H)
        c.clip()
        I.ell(c, cxw, cyw + R * .05, R * 1.13, R * 1.13)
        c.set_source_rgb(*C("0b0a0e"))
        c.fill()
        c.restore()
    for wu in wheel_u:
        cxw, cyw = P(wu, .78)
        cyw += R * .02
        I.ell(c, cxw, cyw, R, R)
        paint(c, "141318", lw)
        I.ell(c, cxw, cyw, R * .64, R * .64)
        paint(c, "c99a3a", lw * .6, line="7a5a1c")
        for j in range(7):
            a = j * math.tau / 7 + .3
            line(c, [(cxw + math.cos(a) * R * .15, cyw + math.sin(a) * R * .15),
                     (cxw + math.cos(a) * R * .58, cyw + math.sin(a) * R * .58)], GOLD2, R * .1)
        I.ell(c, cxw, cyw, R * .16, R * .16)
        paint(c, "3a3440", lw * .5)
    c.restore()
    # exact lowest tyre point in world px (rotation included)
    cs, sn = math.cos(-swing), math.sin(-swing)
    def Wp(lx, ly):
        return (gx + lx * cs - ly * sn, gy + lx * sn + ly * cs)
    lows = []
    for wu in wheel_u:
        lx = d * (-L * .5 + wu * L)
        ly = roof_drop + .78 * H + R * .02
        lows.append(Wp(lx, ly)[1]+R+lw/2)
    return dict(bottom=max(lows), roof=Wp(0, roof_drop))


# ================================================================== 22. THE PUNCH THAT ONLY MOVES HAIR
def punch_pose(d=1):
    lead,guard=("r","l") if d>0 else ("l","r")
    lean=.16*d
    return dict(emo="focused",face=.89*d,upright=True,lean=lean,root_y=.045,
                ankles={lead:(.175*d,-I._SOLE),guard:(-.163*d,-I._SOLE)},
                reach={guard:(.171*d,-.665)},elbows={guard:(.075*d,-.481)},
                **{lead+"a":(d*math.pi/2+lean,0)})


def punch_impact(c, x, y, m, age, d=1, size=1., layer="behind"):
    """Fist at (x, y), punch travelling in d. Nothing breaks.
    layer='behind' (draw BEFORE Ben): air rings + speed lines blow past him in d and fade (age 0..0.9).
    layer='front' (draw after Ben + fist): only a tiny white contact flash (.08 s) — nothing crosses his face."""
    if not 0 <= age < .9:
        return
    u = age / .9
    s = m * size
    if layer == "front":
        if age < .08:
            sparkle(c, x, y, s * .08 * (1 - age / .08), 1 - age / .08, "ffffff")
        return
    # shock ring (ellipse, seen side-on) travelling in d
    for j in range(3):
        a = age - j * .06
        if a <= 0:
            continue
        v = clamp(a / .7)
        cx = x + d * s * (.2 + 2.4 * v)
        r = s * (.25 + .9 * v)
        I.ell(c, cx, y, r * .3, r)
        c.set_source_rgba(1, 1, 1, .5 * (1 - v))
        c.set_line_width(s * .05 * (1 - v) + 1)
        c.stroke()
    rnd = random.Random(2)
    for i in range(10):
        oy = rnd.uniform(-.6, .6) * s
        L = s * rnd.uniform(.5, 1.2)
        st = x + d * (s * .3 + s * 2.5 * u * rnd.uniform(.6, 1))
        line(c, [(st, y + oy), (st + d * L, y + oy)], "ffffff", max(1, s * .02), .55 * (1 - u))


def hair_wisps(c, hx, hy, R, age, d=1, col="583727", n=4):
    """Ben's curly hair moving 'a little' from the punch wind: a few loose curls on the far side of the head flick in
    direction d and settle (damped, 1.2 s). Same colour/line as ifnlib curly hair. Draw AFTER Ben."""
    if age < 0 or age > 1.4:
        return
    k = math.exp(-age * 3.2) * math.sin(age * 14 + .6) * clamp(age / .05)
    lw = R * .03 * .7
    for i in range(n):
        a = math.pi * (1.08 + .84 * (i + (5 if d > 0 else 0)) / 8)
        bx, by = hx + math.cos(a) * R * .92, hy + math.sin(a) * R * .92
        dx = d * R * .12 * k * (1 + .3 * i)
        dy = -R * .05 * abs(k)
        c.new_path()
        c.arc(bx + dx, by + dy, R * .2, 0, math.tau)
        c.set_source_rgb(*C(col))
        c.fill_preserve()
        c.set_source_rgb(*dk(col, .35))
        c.set_line_width(lw)
        c.stroke()


def power_aura(c,x,y,h,t,gold=False):
    """Paint behind the actor. Height is in caller units."""
    c.save();c.translate(x,y);c.scale(h,h)
    col="ffc543" if gold else "ce1727"
    # Keep the entire falloff inside the actor's staging margins.
    c.save();c.translate(0,-.54);c.scale(.445 if gold else .526,.579)
    if not gold: glow(c,0,0,1,"230d20",.87)
    glow(c,0,-.04,.95,col,.32 if gold else .96)
    c.restore()
    for s in (-1,1):
        for j in range(8):
            u=(t*.68+j*.382)%1
            px=s*(.24+.099*math.sin(j*8)**2)
            pts=[(px+.014*math.sin(13*u+i*.65+j),-.08-.88*u-.012*i) for i in range(12)]
            line(c,pts,col,.006 if gold else .016,.46*math.sin(math.pi*u))
    c.restore()


def stomp_crack(c,x,y,m,age):
    if age<0: return
    floor_crack(c,x,y,m,seg(age,0,.11))
    dust_burst(c,x,y,m,age,size=.54)


def flex_wave(c,x,y,h,age):
    if not 0<=age<.53: return
    u=age/.53
    c.save();c.translate(x,y);c.scale(h,h)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1,1):
        c.save();c.scale(side,1);c.translate(.26,-.094)
        for j,theta in enumerate((-1.06,-.57,-.09,.42,.86)):
            v=max(0.,(u-.035*(j%3))/(1-.035*(j%3)))
            radius=.09+(.206+.024*(j%2))*(1-(1-v)**2)
            half=.12+.05*math.sin(j+v*4)
            c.new_path();c.arc(0,0,radius,theta-half,theta+half)
            c.set_source_rgba(*C("f7a22f"),.94*(1-v));c.set_line_width(.011*(1-v));c.stroke()
            a=theta+.19
            line(c,[(r*math.cos(a),r*math.sin(a)) for r in (radius-.064,radius-.013)],
                 "ffcd56",.009*(1-v),1-v)
        c.restore()
    c.restore()


def dash_trails(c,x,y,h,t,d):
    for i in range(24):
        u=(i*.618+t*6)%1
        a=x-d*h*(.03+u*.38)
        b=y-h*(.21+.66*((i*.381)%1))
        line(c,[(a,b),(a-d*h*(.28+.52*u),b)],("ff4a35","fff6ce","321b2b")[i%3],
             h*(.003+.008*(1-u)),.72*(1-u))
