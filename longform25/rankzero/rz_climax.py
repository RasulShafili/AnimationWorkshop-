"""THE climax frame (rzC1): cold open c01 and c07_n5 are the SAME picture with the SAME people.
    import rz_climax as CX
    beat: B(CX.STAGE, *CX.CAM_WIDE | CX.CAM_BEN, "c07_…", …)      painter: CX.frame(k)
World (metres from the lens, x right of centre): fire tornado base (4.2, 31); BLAZE 20 m up in its eye; ROSIE hovering
outside it on the left with a pink trail; two heroes (students with capes) hovering back; BEN walks right, toward the
fire, true 3 m circle around him; everybody else runs LEFT, away from the fire, in 4 depth rows, never through the circle.
frame(k, ben_x=…, t0=…) : ben_x metres at shot start, he walks foot-locked. Nobody else on the ground (Omar is behind the
barrier off screen, Vale and the crowd are fleeing)."""
import math

import rz_kit as KT
import rz_fx as F
import rz_moves as M
import rz_sets as RS
import sets as S
from rz_kit import P, walk, seg, lerp

STAGE = "stadium:red+withfleeing"
TOR = (4.2, 31.)                       # tornado base (x m, z m)
BEN_Z = 8.7
CAM_WIDE = (1230, 700, .87)            # tornado top to bottom, Ben small, the runners
CAM_BEN = (1190, 955, 1.42)            # Ben and the whole circle, the fire filling the back
WALK_X0 = -1.9                         # Ben's start in metres (c07_n5 uses the same)


def tor_xy(st=STAGE):
    x, y = S.pt(st, *TOR)
    return x, y, RS.ppm(st, y)


def eye_xy(st=STAGE):
    x, y, m = tor_xy(st)
    return x, y - 20 * m, m


def tornado(k, growth=1., wind=0., collapse=0., rewind=0., blaze=True, layer="both", t=None):
    """the tornado with Blaze 20 m up in its eye (scale true). Draws now: behind everybody on the grass."""
    c, t = k.c, k.t if t is None else t
    x, y, m = tor_xy(k.st)
    KT.halo(c, x, y - 8 * m, 26 * m, 24 * m, "ff6a1a", .42 * min(1, growth) * (1 - collapse) * (1 - rewind))
    F.tornado(c, x, y, t, m, "back", growth, wind, collapse, rewind, embers=.5)
    if blaze:
        ex, ey, _ = eye_xy(k.st)
        KT.halo(c, ex, ey, 3.4 * m, 3. * m, "fff0a0", .75)
        sc = m / KT.PPM * 1.55                                   # a little over true size: he must read at this distance
        with KT.no_rec():
            KT.mv(k, "curl", "BLAZE", ex, ey + .8 * m * 1.55, -1, sc, key="_blaze")
        k.rigs.pop("_blaze", None)
    F.tornado(c, x, y, t, m, "front", growth, wind, collapse, rewind, embers=.5)
    if .01 < rewind < 1:                                         # rewind lifts the column: a burning cloud hides its cut lower end
        yb = y - 40 * m * rewind ** 2
        for j in range(15):
            u = (j - 7) / 7
            r_ = (1.9 - .7 * abs(u) + .4 * math.sin(j * 5 + t * 6)) * m * (1.15 - .3 * rewind)
            KT.halo(c, x + u * 5.2 * m, yb + .5 * m * math.sin(j * 3), r_ * 1.9, r_ * 1.5, ("ff9a3a", "ffcf6a", "ff6a2a")[j % 3], .95)
    k_ = growth * (1 - collapse) * (1 - rewind)
    if k_ > .05:                                                 # foot of the column: a skirt of flames, no cut edge
        KT.halo(c, x, y, 8 * m, 1.6 * m, "ffb04a", .6 * k_)
        for j in range(13):
            u = (j - 6) / 6
            F.flame(c, x + u * 5.4 * m, y + (.9 - .7 * u * u) * m, t + j * .7, (2.6 - 1.1 * abs(u) + .5 * math.sin(j * 5)) * m * k_, .25, u * 26)


def fliers(k, rosie=True):
    """the heroes hang back in the air, their faces lit orange; Rosie nearest, circling, never closer than 3 m to Ben."""
    st = k.st
    rows = [("S1", -9.5, 27., 9.5), ("S3", 14.5, 28., 12.), ("S9", 17., 33., 17.)]
    for j, (w, xm, z, h) in enumerate(rows):
        x, y = S.pt(st, xm + .5 * math.sin(k.t * .9 + j), z)
        m = RS.ppm(st, y)
        with KT.no_rec():
            KT.mv(k, "hover", w, x, y - (h + .3 * math.sin(k.t * 1.7 + j)) * m, 1 if xm < TOR[0] else -1, m / KT.PPM * 1.5, over=dict(emo="scared", mouth=.3))
    if rosie:
        x, y = S.pt(st, -4.6 + .7 * math.sin(k.t * .8), 19.)
        m = RS.ppm(st, y)
        y0 = y - (7.2 + .5 * math.sin(k.t * 1.3)) * m
        F.trail(k.c, [(x - (14 - i) * .16 * m - 1.2 * m * math.sin(i * .3 + k.t), y0 + (14 - i) * .10 * m - .5 * m) for i in range(12)], k.t, m)
        with KT.no_rec():
            KT.mv(k, "hover", "ROSIE", x, y0, 1, m / KT.PPM * 1.35, over=dict(emo="scared", mouth=.4))


def crowd(k, ben_xm, rows=((18.5, 24), (14.2, 15), (11.9, 9)), near=True):
    """everybody runs left, away from the fire; the stream parts around Ben's circle."""
    for j, (z, n) in enumerate(rows):
        w = 1200 / 1088 * z + 3
        KT.flee(k, [-w + 2 * w * i / n for i in range(n)], z, -1, seed=3 + j, x_wrap=(-w, w), avoid=(ben_xm, BEN_Z, 3.35), speed=1.05)
    if near:                                                     # one row between the lens and the circle, low in the frame
        ts = k.t - k.u                                           # they start left of the circle: nobody crosses it or covers Ben
        KT.flee(k, [KT.RUN_MPS * 1.1 * ts + ben_xm - 2.3 - i * 1.7 for i in range(3)], 5.6, -1, seed=11, speed=1.1)


def ben_x(k, x0=WALK_X0, u0=0.):
    """foot-locked metres of Ben at this moment (he walks through the whole line)."""
    y = S.pt(k.st, 0, BEN_Z)[1]
    s = S.scale(k.st, y)
    px, _ = KT.gait_x(k, "BEN", s, 0., 1, "walk", 0., k.dur + 9, emo="focused")
    return x0 + (px + (u0 * .001)) / RS.ppm(k.st, y)


def frame(k, x0=WALK_X0, blaze=True, rosie=True, near=True, fire=1., growth=1., people=True, ring=1., ben=True):
    """the whole frame. x0 = Ben's start (metres) in this shot."""
    st = k.st
    xm = ben_x(k, x0)
    x, y = S.pt(st, xm, BEN_Z)
    for i in range(26):                                          # embers in the sky
        q = (k.t * .22 + i * .618) % 1
        F.dot(k.c, 2400 * ((i * .37 + .05 * math.sin(k.t + i)) % 1), 1000 - 900 * q, 3.2 * (1 - q) + 1, "ffb14a", .8 * (1 - q))
    tornado(k, growth=growth, blaze=blaze)
    fliers(k, rosie)
    KT.halo(k.c, x, y, 380, 90, "1a0f14", .45)                   # the grass inside the circle is dark: no fire light
    KT.ring(k, x, y, ring * (.45 + .25 * math.sin(k.t * 5)))
    if fire:
        KT.fire_field(k, (x, y), n=int(150 * fire), z=(5.3, 26.), size=1.0)
    if people:
        crowd(k, xm, near=near)
    if ben:
        P(k, "BEN", "walk", x, y, 1, emo="focused", over=dict(look=(.8, -.15)), after=lambda r: rim(k, r))
    return x, y, xm


def rim(k, r):
    """orange rim light on Ben's fire side."""
    hx, hy, R = r["head"]
    k.post.append(lambda: KT.halo(k.c, hx + R * 1.0, hy, R * 1.1, R * 1.5, "ff8a2a", .22))
