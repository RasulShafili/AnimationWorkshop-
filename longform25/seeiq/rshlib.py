"""reaction: shared shot helpers (imported by sh_a/sh_b/sh_c/sh_d)."""
from tpl import *
from rcast import *
from fcast import TEACHER, rain_fx, splash, mist
from sets import hospital_bed
YF = 1120          # interior floor line
SW = 1060          # street sidewalk feet line (street, street_rain, city_street, busstop_storm)
RD = 1250          # feet line on the road


def bez(p0, p1, p2, p3, q):
    u = 1 - q; return (u ** 3 * p0[0] + 3 * u * u * q * p1[0] + 3 * u * q * q * p2[0] + q ** 3 * p3[0],
                       u ** 3 * p0[1] + 3 * u * u * q * p1[1] + 3 * u * q * q * p2[1] + q ** 3 * p3[1])


HILL = ((0, 610), (700, 650), (1300, 1000), (2400, 1070))      # hill_road centre line


def hill_at(x):
    """point + tangent angle on the hill_road centre line at world x"""
    lo, hi = 0., 1.
    for _ in range(30):
        m = (lo + hi) / 2
        if bez(*HILL, m)[0] < x: lo = m
        else: hi = m
    p = bez(*HILL, lo); p2 = bez(*HILL, min(1, lo + .01)); return p, math.atan2(p2[1] - p[1], p2[0] - p[0])


def slow_world(F_, a, n=240, seed=3):
    """screen overlay: rain beads freeze + blue tint (call after F.screen())"""
    rain_slow(F_.c, F_.t, a, n, seed); time_tint(F_.c, a)


def hang(F_, ch, hl, hr, p=None, h=None, swing=0.):
    """hanging by both hands from points hl, hr (world). Feet below; arms almost straight."""
    h = h or ch.h; mx = (hl[0] + hr[0]) / 2 + swing * 20; y = min(hl[1], hr[1]) + .97 * h          # higher hand straight, lower arm bends
    q = dict(face=0, la_to=hl, ra_to=hr, ll=(.15 + .1 * swing, .35), rl=(-.1 + .1 * swing, .2), noshadow=1); q.update(p or {})
    return F_.ch(ch, mx, y, q, h)


def big_hand(c, x, y, s=1., pattern=0., ang=0.):
    """close-up of a hand (black, like the cast) with the lightning pattern"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); rrect(c, -150, -120, 300, 280, 110); fill(c, INK)
    for k, (fx, L_) in enumerate(((-105, 210), (-38, 250), (32, 240), (98, 190))):
        c.new_path(); rrect(c, fx - 30, -120 - L_ + 60, 60, L_, 30); fill(c, INK)
    c.new_path(); c.save(); c.translate(-150, 40); c.rotate(-.7); rrect(c, -40, -150, 76, 200, 38); c.restore(); fill(c, INK)
    c.rectangle(-110, 150, 220, 200); fill(c, INK)
    c.restore()
    if pattern > 0: lichtenberg(c, x + 10 * s, y + 140 * s, 3.2 * s, pattern); glow(c, x, y, 220 * s, "ff7a5a", .12 * pattern)


def tag_at(F_, lid, word, x, y, label, col="c6ff4a", size=34, n=1):
    if F_.t >= tw_(lid, word, n): tag(F_.c, x, y, label, col, fade_in(F_.t, tw_(lid, word, n)), size)


def bars(c, x, y, rows, a=1., w=900):
    """comparison bars: rows = [(label, value 0..1, colour, text)]"""
    if a <= 0: return
    for k, (lb, v, col, txt) in enumerate(rows):
        yy = y + k * 130; font(c, 38); text(c, lb, x, yy, (.9, .92, .98))
        c.new_path(); rrect(c, x, yy + 20, w, 56, 18); c.set_source_rgba(1, 1, 1, .1); c.fill()
        c.new_path(); rrect(c, x, yy + 20, max(30, w * v * a), 56, 18); fill(c, C(col))
        font(c, 34); text(c, txt, x + w + 30, yy + 62, C(col))


def falling(t, t0, y0, g=900.):
    """y offset of something dropped at t0 (px, normal gravity scaled for the frame)"""
    d = max(0., t - t0); return y0 + .5 * g * d * d


def books(c, x, y, n=3, ang=0., spread=0.):
    for k in range(n):
        c.save(); c.translate(x + k * 30 * spread, y - k * 20 * (1 - spread)); c.rotate(ang * (k + 1) * .5)
        c.new_path(); rrect(c, -50, -14, 100, 26, 4); fill(c, C(["c83a3a", "3a6ad8", "e8b030"][k % 3])); c.rectangle(-46, -10, 92, 4); fill(c, (1, 1, 1, .7)); c.restore()
