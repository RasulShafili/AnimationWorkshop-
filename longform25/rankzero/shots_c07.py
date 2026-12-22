"""c07 CLIMAX: the biggest fireball, the fire tornado, 'Pick me up', the thrown ball, the bouncy castle (rzC2)."""
import math
from functools import lru_cache

import cairo

import rz_kit_c2 as K2
import rz_climax as CX
import shots_c01 as C1
import shots_c02 as C2
import shots_c06 as C6
from rz_kit_c2 import (KT, K, M, F, RS, RC, S, I, CA, Chap, P, A, walk, sit, seg, lerp, ease, clamp, cue_u, since, eout, lead, TAU,
                       no_rec, aura, crowd_wobble)

CH = Chap("c07")
NI, SR = "stadium:night+withcrowd", CX.STAGE
GR, SH, SHN = "stadium_ground:red+withfleeing", "stadium_high:red+withfleeing", "stadium_high:night"
LR, LN, LNC = "stadium_landing:red+withfleeing", "stadium_landing:night", "stadium_landing:night+withcrowd"
FPS, G9, PPM = 30, 9.8, KT.PPM
V0 = (3., -20.)                                                  # launch speed of the grab: 20 m up
XY = S.pt


# ------------------------------------------------------------------ pieces
def ball(c, x, y, r, t):
    """a living fireball: rolling flames on the rim, white-hot core."""
    if r <= 1:
        return
    KT.halo(c, x, y, r * 3.4, r * 3.2, "ff7332", .6)
    for i in range(22):
        a = i * TAU / 22 + t * 1.3
        c.save(); c.translate(x + math.cos(a) * r * .62, y + math.sin(a) * r * .62); c.rotate(a + math.pi / 2)
        F.flame(c, 0, 0, t + i * .37, r * (.85 + .22 * math.sin(i * 5 + t * 6)), .25); c.restore()
    for f, col in ((1., "ff7a1a"), (.82, "ffab20"), (.60, "ffe07a"), (.36, "fffbe6")):
        F.dot(c, x + .03 * r * math.sin(t * 7), y, r * f, col)


def both_up(t, d=1, emo="confident", mouth=.3, k=1., look=(.1, -.8)):
    """both arms up over the head, palms to the sky."""
    s = .008 * math.sin(TAU * 5 * t)
    a, bk = lead(d)
    return M._base(d, .25, emo=emo, mouth=mouth, look=look, face_roll=-.02 * d,
                   reach={a: (d * lerp(.20, .37, k), lerp(-.5, -.97, k) + s), bk: (-d * lerp(.13, .35, k), lerp(-.45, -.97, k) - s)})


def tor_here(k, xm, z, growth=1., h=0., blaze=False, front_at=None):
    """a tornado standing at a world point of this plate (true metres)."""
    x, y = XY(k.st, xm, z)
    m = RS.ppm(k.st, y)
    F.tornado(k.c, x, y, k.t, m, "back", growth, embers=.4)
    F.tornado(k.c, x, y, k.t, m, "front", growth, embers=.4)
    return x, y, m


def duo(k, X, Y, m, u, over=None, rise=0.):
    """Rosie holding Ben, u seconds after the grab, drawn at a fixed point (the camera travels with them)."""
    (ox, oy), _ = M._path(u, (0., 0.), V0)
    rigs = patched(lambda: M.swoop_grab(k.c, X - ox * m, Y - oy * m, M.GRAB_T + u, 1, m / PPM, v0=V0), k, over)
    for w in ("BEN", "ROSIE"):
        KT.store(k, w, rigs[w])
    return rigs


def patched(fn, k, over=None):
    """run a pair move with my per-person pose overrides, blink and lip sync."""
    real = M.K.draw
    over = over or {}

    def draw(c, who, x, floor, pose=None, *a, **kw):
        p = dict(pose or {})
        if who in over:
            o = over[who]
            p.update(o(p) if callable(o) else o)
        return real(c, who, x, floor, KT.finish(k, who, p), *a, **kw)
    M.K.draw = draw
    try:
        return fn()
    finally:
        M.K.draw = real


def pair_at(k, name, x, y, m, t, d=1, over=None, depth=None, after=None, **kw):
    def paint():
        r = patched(lambda: M.PAIRS[name].fn(k.c, x, y, t, d, m / PPM, **kw), k, over)
        for w, q in r.items():
            if isinstance(q, dict):
                KT.store(k, w, q)
        if after:
            after(r)
    k.at(depth if depth is not None else y, paint)


BAND = dict(band="r")


def banded(k, fn):
    """run a shared painter (rz_climax, c01) with the red ankle band on Ben: he wears it since c06."""
    n = len(k.items)
    patched(fn, k, {"BEN": BAND})
    k.items[n:] = [(y, i, lambda f=f: patched(f, k, {"BEN": BAND})) for y, i, f in k.items[n:]]


def ember_sky(k, n=22):
    for i in range(n):
        q = (k.t * .22 + i * .618) % 1
        F.dot(k.c, 2400 * ((i * .37 + .05 * math.sin(k.t + i)) % 1), 1000 - 900 * q, 3.2 * (1 - q) + 1, "ffb14a", .8 * (1 - q))


# ------------------------------------------------------------------ n1 the biggest fireball
@CH.shot("asks", NI, 1200, 1050, 1.75, cam=dict(z=(1.15, 1.), y=(20, -20)))
def _(k):
    x, y = XY(k.st, 0, 6.2)
    C6.masked_crowd(k)
    q = eout(seg(k.u, .25, 1.0))
    g = seg(k.u, .5, k.dur)
    m = RS.ppm(k.st, y)
    def after(r):
        hx = sum(h[0] for h in r["hands"].values()) / 2
        hy = min(h[1] for h in r["hands"].values())
        R = (.10 + .72 * g) * m * (1 + .03 * math.sin(k.t * 23))
        if k.u > .5:
            k.mid.append(lambda: ball(k.c, hx, hy - R * 1.12, R, k.t))
            KT.halo(k.c, r["head"][0], r["head"][1] - r["head"][2], r["head"][2] * 1.6, r["head"][2], "ffb04a", .25 * g)
    KT.halo(k.c, x, y, 260 + 160 * g, 60, "ff9a3a", .45 * g)
    A(k, "BLAZE", both_up(k.t, 1, "focused", .35 + .45 * g, q), x, y, after=after)


@CH.shot("gets", NI, 1420, 800, 1.45, "wide", cam=dict(z=(1.18, 1.), curve="whip", shake=7), hits=[(.10, .7, "none")])
def _(k):
    """seen from the stands: the ball is suddenly bigger than a house; the field empties."""
    stand_crowd(k, amp=5)
    x, y = XY(k.st, *CX.TOR)
    m = RS.ppm(k.st, y)
    g = eout(seg(k.u, .0, .55))
    R = lerp(.9, 5.6, g) * m * (1 + .03 * math.sin(k.t * 19))
    KT.halo(k.c, x, y, R * 2.2, R * .5, "ff9a3a", .7)
    A(k, "BLAZE", both_up(k.t, 1, "shock", .9), x, y, s=1.5, after=lambda r: k.mid.append(lambda: ball(k.c, x, min(h[1] for h in r["hands"].values()) - R * 1.02, R, k.t)))
    for z, n, sd in ((24., 9, 3), (18., 7, 5)):
        for d in (-1, 1):
            KT.flee(k, [CX.TOR[0] + d * (3.5 + i * 1.9) for i in range(n)], z, d, seed=sd + d, speed=1.)


@CH.shot("cant_stop", NI, 1200, 1000, 1.9, cam=dict(z=(1., 1.12), shake=6), air=True)
def _(k):
    """the fire turns round him and lifts him off the grass; he shakes his hands and it does not go out."""
    C6.masked_crowd(k, amp=3)
    x, y = XY(k.st, 0, 6.2)
    m = RS.ppm(k.st, y)
    up = 1.05 * ease(seg(k.u, .1, k.dur))
    KT.halo(k.c, x, y - 1.2 * m, 3.2 * m, 2.6 * m, "ff6a1a", .55)
    k.post.append(lambda: (k.c.set_source_rgba(.85, .22, .05, .16 * k.p), k.c.paint()))

    def swirl(front):
        g = .22 + .11 * k.p
        F.tornado(k.c, x, y, k.t, m, "front" if front else "back", g, embers=.15)
        if front:
            for j in range(-6, 7):
                F.flame(k.c, x + .21*j*m, y + (.12-.003*j*j)*m, k.t+j*.57,
                        (.24+.014*j*j)*m, .25, j*4)
    k.at(y - 2, lambda: swirl(False))
    p = both_up(k.t, 1, "scared", .9, 1 - .25 * abs(math.sin(k.t * 9)), (.2 * math.sin(k.t * 6), -.3))
    p = M._air(p, .10 * math.sin(k.t * 3), (0, 0), (0, -1.))
    p["ankles"] = {"l": (-.06, -.06 - .02 * math.sin(k.t * 8)), "r": (.05, -.09 + .02 * math.sin(k.t * 8))}
    A(k, "BLAZE", p, x, y, dy=up * m)
    k.at(y + 2, lambda: swirl(True))


# ------------------------------------------------------------------ n2 it spins
def stand_crowd(k, amp):
    # Subtract the silhouettes separately since the speaker boxes overlap.
    c, cam = k.c, S.cam(k.st)
    c.save()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)

    def protect(points):
        c.rectangle(-500, -500, 3400, 2350)
        c.move_to(*points[0])
        for p in points[1:]:
            c.line_to(*p)
        c.close_path()
        c.clip()

    for s in (-1, 1):
        for x, z in ((27, 47), (41, 70)):
            protect([cam.pt(s*u, h, d) for u,h,d in (
                (x-.8,7.1,z+1.4),(x+.8,7.1,z),(x+.8,0,z),(x-.8,0,z+1.4))])
        for x,z in ((19,27),(26.5,36),(34,56)):
            protect([cam.pt(s*(x+dx), h, z) for dx,h in
                     ((.06,5.3),(-1.12,4.78),(-1.12,1.8),(.06,1.25))])
    protect([cam.pt(x,h,z) for x,h,z in ((30,0,44.7),(30,2.4,44.7),(33,4.2,44.7),
             (33,4.2,40.8),(36,2.4,40.8),(36,0,40.8))])
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    C6.masked_crowd(k, amp=amp)
    c.restore()


def terraces(k, density):
    # Each block empties toward its aisle, leaving the baked stair queues.
    c = k.c
    c.save()
    for j in range(24):
        w = 100 * clamp(density+.09*math.sin(j*8)*math.sin(math.pi*density))
        if w > 6:
            c.rectangle(j*100 + (100-w if j%2 else 0), 0, w, 1350)
    c.clip()
    stand_crowd(k, amp=3)
    c.restore()


@CH.shot("spin", SR, 1330, 720, 1.0, "wide", cam=dict(z=(1., 1.07), shake=4))
def _(k):
    terraces(k, 1-.56*k.p)
    ember_sky(k)
    g = lerp(.12, .55, ease(seg(k.u, 0, k.dur)))
    CX.tornado(k, growth=g, blaze=False)
    ex, ey, m = CX.eye_xy()
    KT.halo(k.c, ex, ey + 20 * m * (1 - 1.5 * g), 3.4 * m, 3 * m, "fff0a0", .7)
    with no_rec():                                               # he rides up with the column
        KT.mv(k, "curl", "BLAZE", ex, ey + 20 * m * (1 - 1.5 * g) + 1.2 * m, -1, m / PPM * 1.55, key="_b")
    k.rigs.pop("_b", None)
    KT.fire_field(k, None, n=int(70), z=(12., 26.), size=.9)
    for z, n, sd in ((19., 14, 3), (12.5, 8, 5)):
        w = 1200 / 1088 * z + 3
        KT.flee(k, [-w + 2 * w * i / n for i in range(n)], z, -1, seed=sd, x_wrap=(-w, w))


@CH.shot("run", LR, 1200, 775, 1.60, "wide", cam=dict(x=(80, -80), curve="lin", shake=5, shake_flat=True))
def _(k):
    """the students run at the exits: scared faces, three depths, the column turning behind them."""
    terraces(k, .44*(1-k.p))
    fx, fy = XY(k.st, 3.2, 26.)
    m = RS.ppm(k.st, fy)
    KT.halo(k.c, fx, fy - 6 * m, 20 * m, 16 * m, "ff6a1a", .4)
    for la in ("back", "front"):
        F.tornado(k.c, fx, fy, k.t, m, la, .55, embers=.4)
    for j in range(11):
        F.flame(k.c, fx + (j - 5) * .75 * m, fy + .3 * m, k.t + j * .7, (2.0 + .5 * math.sin(j * 5)) * m, .25, (j - 5) * 6)
    KT.fire_field(k, None, n=60, z=(14., 24.))
    for z, n, sd in ((15., 15, 5), (11., 11, 6)):
        w = 1.2 * z + 3
        KT.flee(k, [-w + 2 * w * i / n for i in range(n)], z, -1, seed=sd, x_wrap=(-w, w))
    for i, (w, xm, z) in enumerate((("S0", -2.6, 7.2), ("S4", -.6, 7.8), ("S7", 1.0, 7.0), ("S5", 2.9, 7.6), ("S2", 4.6, 7.1), ("S6", 6.6, 7.7), ("S11", 8.4, 7.2), ("S10", 10.4, 7.6), ("S8", 12.2, 7.1))):
        x, y = XY(k.st, xm, z)
        walk(k, w, x, y, -1, gait="run_scared", over=dict(look=(.5, -.2)) if i % 3 == 1 else None)


TV = C6.TV


def archive(k, u, wind=False):
    """the news archive in the TV: the real fire whirl over the hills, trees bent by the wind."""
    c, t = k.c, k.t
    x, y, w, h = TV
    s = w / 960
    c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x, y); c.scale(s, s)
    H_ = h / s
    KT.RC.grad(c, 0, 0, 960, H_, "3a1420", "e8702a")
    for i in range(7):
        KT.halo(c, 90 + i * 140 + 20 * math.sin(t * .4 + i), 40 + 26 * math.sin(i * 3), 190, 80, "2a1018", .75)
    gy = H_ * .80
    for j, (col, a0, f) in enumerate((("6a2420", 60, .011), ("43182a", 34, .017))):
        c.move_to(0, H_)
        for i in range(49):
            c.line_to(i * 20, gy - 50 + 40 * j - a0 * abs(math.sin(i * 20 * f * .5 + j * 2)))
        c.line_to(960, H_); c.close_path(); c.set_source_rgb(*I.C(col)); c.fill()
    fx = 600 - 18 * u
    KT.halo(c, fx, gy - 140, 420, 330, "ff8a2a", .55)
    F.tornado(c, fx, gy + 6, t * 1.25, 9.4, "back", 1., embers=.6)
    F.tornado(c, fx, gy + 6, t * 1.25, 9.4, "front", 1., embers=.6)
    for i in range(9):
        F.flame(c, fx - 170 + i * 42, gy + 12, t + i * .4, 52 + 18 * math.sin(i * 3), .3, 30 if i < 4 else -30)
    c.rectangle(0, gy + 6, 960, H_); c.set_source_rgb(*I.C("2a1220")); c.fill()
    for i, tx in enumerate((60, 150, 235, 330, 830, 905)):       # pines bent toward the column
        d = 1 if tx < fx else -1
        b = d * (26 + 7 * math.sin(t * 9 + i)) * (1.3 if wind else 1)
        hh = 120 + 26 * (i % 3)
        c.move_to(tx - 3, gy + 26); c.curve_to(tx, gy - hh * .5, tx + b * .5, gy - hh * .8, tx + b, gy - hh)
        c.set_source_rgb(*I.C("1c0c18")); c.set_line_width(7); c.stroke()
        for q in (.35, .55, .75, .92):
            px, py = tx + b * q * q, gy + 20 - (hh + 20) * q
            r = 34 * (1.15 - q)
            c.move_to(px - r, py + r * .7); c.line_to(px + b * .25, py - r * 1.1); c.line_to(px + r, py + r * .7); c.close_path(); c.fill()
    for i in range(16):                                          # things in the air
        q = (t * .9 + i * .618) % 1
        c.save(); c.translate(960 * ((i * .37) % 1) * (1 - q) + fx * q, gy - 30 - 250 * q * ((i % 4 + 1) / 4)); c.rotate(t * 7 + i)
        c.rectangle(-7, -2, 14, 4); c.set_source_rgba(.1, .04, .08, .8); c.fill(); c.restore()
    KT.rrect(c, 30, 28, 330, 56, 6, "d8282c")
    KT.text(c, "ARCHIVE  2018", 195, 56, 34, "ffffff", maxw=300)
    KT.rrect(c, 30, H_ - 84, 420, 54, 6, "ffffff")
    KT.text(c, "CALIFORNIA, USA", 240, H_ - 57, 34, "20183c", maxw=390)
    if wind:
        v = 214 * eout(seg(k.u, .0, max(.3, cue_u(k, "kilometres") + .1)))
        KT.rrect(c, 610, 28, 320, 128, 10, "20183c", "ffd34a", 4, a=.92)
        KT.text(c, "WIND SPEED", 770, 52, 25, "ffd34a")
        KT.text(c, f"{'OVER 200' if v > 200 else int(v)}", 770, 92, 46, "ffffff", maxw=290)
        KT.text(c, "KM/H", 770, 134, 28, "ffffff")
    for i in range(int(H_ / 6)):
        c.rectangle(0, i * 6, 960, 1.2); c.set_source_rgba(0, 0, 0, .10); c.fill()
    c.restore()


@CH.shot("archive", C6.TVS, 1200, 640, 1.55, "wide", cam=dict(z=(1., 1.18), y=(0, -50)), waive=("HEAD_EDGE",))   # back of the viewer's head
def _(k):
    archive(k, k.u)
    KT.halo(k.c, 1200, 760, 620, 330, "ff9a4a", .16)
    C6.sofa_backs(k)


@CH.shot("kmh", C6.TVS, 1200, 543, 2.72, "wide", cam=dict(z=(1., 1.05)), near=False)
def _(k):
    archive(k, k.u + 2.2, True)


# ------------------------------------------------------------------ n3 water, wind, heat
def push_hands(k, d, emo="angry"):
    s = .008 * math.sin(k.t * 31)
    a, bk = lead(d)
    p = M._base(d, .8, emo=emo, mouth=.4, lean=d * .06, look=(.8 * d, -.3), reach={a: (d * .30, -.70 + s), bk: (d * .25, -.63 - s)})
    p["ankles"] = {a: (d * .10, -M.SOLE), bk: (-d * .09, -M.SOLE)}
    return p


@CH.shot("water", SR, 1410, 900, 1.35, "wide", cam=dict(z=(1.05, 1.), x=(-30, 30)))
def _(k):
    """two heroes throw water at the foot of the fire: at the first flame every drop is steam."""
    CX.tornado(k, growth=.60)
    fx, fy, fm = CX.tor_xy()
    KT.fire_field(k, None, n=60, z=(17., 28.), size=1.)
    st = eout(seg(k.u, .25, 1.6))
    for j in range(6):                                           # the steam climbs and spreads
        a = clamp(st * 1.4 - j * .14)
        if a > 0:
            F.smoke(k.c, fx + (j - 2.5) * 105, fy - 10 - 60 * a * (j % 3), k.t * .6 + j * .37, 620 * a, steam=True)
            KT.halo(k.c, fx + (j - 2.5) * 120, fy - 150 - 190 * a, 200 * a, 150 * a, "eef6fb", .55 * a)
    for w, xm, z, d in (("S1", -1.9, 12.5, 1), ("S9", 9.4, 14.0, -1)):
        x, y = XY(k.st, xm, z)
        m = RS.ppm(k.st, y)
        q = eout(seg(k.u, .0, .4))

        def jet(r, d=d, m=m, q=q):
            hs = r["hands"][lead(d)[0]]
            end = (fx - d * 95, fy - 120)
            F.water(k.c, hs, (lerp(hs[0], end[0], q), lerp(hs[1], end[1], q)), k.t, m * .72)
        A(k, w, push_hands(k, d), x, y, after=jet)


@CH.shot("pip", SR, 1230, 925, 1.45, "wide", cam=dict(z=(1.04, 1.), y=(20, -20), shake=4), hits=[(.62, .5, "none")])
def _(k):
    """a sneeze: the gust runs into the column and it swells to twice the size."""
    t0 = .62
    g = lerp(.60, 1.0, eout(seg(k.u, t0 + .15, t0 + .75)))
    CX.tornado(k, growth=g)
    KT.fire_field(k, None, n=90, z=(14., 26.), size=.8 + .3 * (g - .6) / .4)
    x, y = XY(k.st, -2.6, 8.4)
    t = 1.25 + k.u - t0
    blow = M.sneeze(t)["_gust"]

    def wind(r):
        if blow > .03:
            hx, hy, radius = r["head"]
            F.gust(k.c, hx + .39 * radius, hy + .67 * radius, k.t, 247 * eout(blow), 1)
    P(k, "PIP", "sneeze", x, y, 1, t=t, props=False, after=wind)


@CH.shot("heat", SR, 1110, 700, 1.75, cam=dict(z=(1.06, 1.), shake=3), air=True)
def _(k):
    """the fliers push in, arms over their faces, and the heat carries them back."""
    CX.tornado(k)
    KT.fire_field(k, None, n=80, z=(16., 26.))
    for i, (w, xm, z, h, u0) in enumerate((("S3", -5.2, 17., 6.6, .5), ("ROSIE", -1.2, 13., 3.9, .25), ("S1", -4.6, 11.5, 1.2, .75))):
        inn = .9 * ease(seg(k.u, 0, u0 + .35))
        out = 1.7 * eout(seg(k.u, u0 + .35, u0 + 1.3))
        x, y = XY(k.st, xm + inn - out, z)
        m = RS.ppm(k.st, y)
        dy = (h + .12 * math.sin(k.t * 2 + i)) * m
        hot = seg(k.u, u0 + .2, u0 + .5)

        def ov(p, hot=hot):
            q = {a: lerp(p["reach"][a], tgt, hot) for a, tgt in ((lead(1)[0], (.235, -.80)), (lead(1)[1], (.17, -.70)))}
            return dict(reach=q, emo="scared" if hot < .5 else "sad", mouth=.35, lean=-.10 * hot, look=(.5, .1))
        P(k, w, "hover", x, y, 1, dy=dy, over=ov, s=1.15)
        if w == "ROSIE":
            k.at(y - 1, lambda x=x, y=y, m=m, dy=dy: aura(k, x, y - dy - .8 * m, 1.3 * m, .7))
    for i in range(5):                                           # waves of hot air
        q = (k.t * .8 + i * .2) % 1
        xx = lerp(1420, 620, q)
        k.c.save(); k.c.new_path()
        for j in range(25):
            k.c.line_to(xx + 26 * math.sin(j * .5 + k.t * 5 + i), 330 + j * 28)
        k.c.set_source_rgba(1, .72, .36, .30 * math.sin(math.pi * q)); k.c.set_line_width(16); k.c.stroke(); k.c.restore()


# ------------------------------------------------------------------ n4 out of the door
@CH.shot("realise", C6.LV, 1370, 965, 1.72, "medium", cam=dict(z=(1., 1.09), y=(0, -8)))
def _(k):
    """nobody WITH a power: he looks at the band, then up, and he knows."""
    q = seg(since(k, "power", .2), -.05, .2)
    C6.sofa_ben(k, dict(band="r", emo="focused" if q > .5 else "sad", look=(0, lerp(.6, -.25, q)), mouth=.25 * q, face_roll=0.))
    C6.table_box(k)
    k.post.append(lambda: C6.tv_light(k))


@CH.shot("out", "home_street:night+withdoor_open", 1390, 840, 1.36, "wide", cam=dict(x=(-60, 330), curve="late"), waive=("HEAD_EDGE", "EDGE_CUT",))     # he runs out of the picture
def _(k):
    """through the open door, down the path and along the pavement, the band blinking red."""
    # The optional door layer has foreground depth 9000. Paint the leaf first.
    k.fronts = False
    KT.blit(k.c, k.st, "door_open")
    l, top, w, h = RS.marks(k.st)["rects"]["front_door"]
    x0, y0, y1 = l + w/2, top + h, 1000
    for dy, col in ((0, "ffe3a4"), (123, "e3a970"), (147, "fff0bc"), (153, "b57454")):
        k.c.rectangle(l, top+dy, w, h-dy)
        k.c.set_source_rgb(*I.C(col)); k.c.fill()
    KT.halo(k.c, x0, y0, 135, 48, "ffba62", .48)
    s = KT.sc(k, 960)
    gx, _ = KT.gait_x(k, "BEN", s, 0, 1, "run_band", .72, 9.)
    q = ease(seg(k.u, 0, .75))
    x, y = x0 + 30 * q + gx, lerp(y0, y1, q)
    P(k, "BEN", "run_band", x, y, 1, depth=max(y, 985), after=lambda r: KT.halo(k.c, x, y - 14, 70, 60, "ff3a3a", .5 * (math.sin(k.t * 14) > 0)))


# ------------------------------------------------------------------ n5 = the cold open, frame for frame
def _again(name, fn):
    """the c01 shot itself: same camera, same clock, same people (only the line is new)."""
    def paint(k):
        from filmkit.core import registry
        s0 = next(q for q in registry().shots if q.action == "c01_" + name).start / FPS
        k.t = s0 + k.u
        banded(k, lambda: fn(k))
    b = next(q for _, bs, *_ in C1.CUTS for q in bs if "c01_" + name in q)
    act = "c07_" + name
    CH.beats[name] = tuple(act if q == "c01_" + name else q for q in b) if isinstance(b, tuple) else type(b)(act if q == "c01_" + name else q for q in b)
    KT.CAM[act] = KT.CAM["c01_" + name]
    def drift():
        from filmkit.core import registry
        return next(q for q in registry().shots if q.action == "c01_" + name).drift
    CH.raw[act] = drift                                          # exactly the same camera
    CH.acts[act] = paint


_again("climax_wide", C1.climax_wide)
_again("climax_ben", C1.climax_ben)


@CH.shot("flood", SH, 1200, 830, 1.30, "wide", cam=dict(z=(1.18, 1.), y=(60, -20), curve="lin"))
def _(k):
    """from twenty metres up: the whole field streams to the left round one small empty circle."""
    high_fire(k)
    flood_runners(k)


def high_fire(k):
    fx, fy = XY(k.st, 16., 60.)
    m = RS.ppm(k.st, fy)
    KT.halo(k.c, fx, fy - 8 * m, 24 * m, 22 * m, "ff6a1a", .4)
    for la in ("back", "front"):
        F.tornado(k.c, fx, fy, k.t, m, la, 1., embers=.5)
    KT.halo(k.c, fx, fy, 9*m, 2*m, "ffb04a", .8)
    for j in range(-8, 9):
        F.flame(k.c, fx + j*.65*m, fy + (1-.014*j*j)*m, k.t+j*.71,
                m*(2.6-.12*abs(j)+.55*math.sin(j*5)), .27, j*3)


def flood_runners(k):
    bz = 33.
    y = XY(k.st, 0, bz)[1]
    gx, _ = KT.gait_x(k, "BEN", KT.sc(k, y), 0., 1, "walk", 0., 9., emo="focused")
    xm = -2.2 + gx / RS.ppm(k.st, y)
    x = XY(k.st, xm, bz)[0]
    KT.halo(k.c, x, y, 105, 60, "1a0f14", .5)
    K2.ring(k, x, y, .6)
    KT.fire_field(k, (x, y), n=90, x=(-34, 34), z=(25., 62.), size=1.6)
    for j, (z, n) in enumerate(((58, 26), (51, 25), (45, 22), (39.5, 20), (35, 18), (31, 16), (27.5, 13), (24.5, 11))):
        w = 1.0 * z + 4
        KT.flee(k, [-w + 2 * w * (i + .5 * (j % 2)) / n for i in range(n)], z, -1, seed=40 + j, x_wrap=(-w, w), avoid=(xm, bz, 3.4))
    P(k, "BEN", "walk", x, y, 1, emo="focused", over=BAND)


# ------------------------------------------------------------------ n6 twenty metres
@CH.shot("eye", SH, 1200, 395, 2.6, "medium", cam=dict(z=(1.15, 1.), shake=5, shake_flat=True), air=True)
def _(k):
    C1.blaze_eye(k)


@CH.shot("twenty", SR, 1440, 590, 1.9, "wide", cam=dict(z=(1.1, .92), x=(0, -190), y=(0, 420), curve="ease"), waive=("HEAD_EDGE",))   # the tilt down finds Ben
def _(k):
    """from the eye down to the grass: a dashed line counts the metres."""
    ember_sky(k)
    banded(k, lambda: CX.frame(k, x0=.1, near=False))
    ex, ey, m = CX.eye_xy()
    bot = ey + 20 * m
    x = ex - 150
    q = eout(seg(k.u, .1, .85))

    def line():
        c = k.c
        c.save(); c.set_line_width(5); c.set_source_rgba(1, 1, 1, .95); c.set_dash([16, 11])
        c.move_to(x, ey); c.line_to(x, lerp(ey, bot, q)); c.stroke(); c.set_dash([])
        for yy in (ey, lerp(ey, bot, q)):
            c.move_to(x - 16, yy); c.line_to(x + 16, yy); c.stroke()
        c.restore()
        yy = lerp(ey, bot, q) - 70                               # the reading rides on the end of the line
        KT.rrect(c, x - 150, yy - 29, 128, 58, 12, "20183c", "ffffff", 3, a=.9)
        KT.text(c, f"{int(20 * q + .01)} m", x - 86, yy + 1, 38, "ffffff")
    k.post.append(line)


@CH.shot("cant_fly", GR, 1235, 400, 1.75, "mcu", cam=dict(z=(1., 1.10), y=(20, -10)))
def _(k):
    """he looks up at him; his own feet stay on the ground."""
    x, y = XY(k.st, 0, 3.2)
    CX.tornado(k, blaze=False)
    KT.fire_field(k, (x, y), n=60, z=(7., 24.), rim=False)
    fl = .5 + .5 * math.sin(k.t * 17) * math.sin(k.t * 7.3)

    def light(r):
        hx, hy, R = r["head"]
        k.post.append(lambda: KT.halo(k.c, hx + R * 1.5, hy + R * .2, R * 1.4, R * 1.9, "ff8a2a", .22 + .12 * fl))
    q = ease(seg(k.u, 0, .5))
    P(k, "BEN", "idle", x, y, 1, over=dict(emo="sad" if k.u > .5 else "focused", look=(.6, -.9 * q), face_roll=-.16 * q, face_yaw=.5, band="r"), after=light)


@CH.shot("near_you", SR, 1060, 955, 1.50, "wide", cam=dict(z=(1., 1.08), y=(0, 30)), hits=[(1.42, .5, "dust")], air=True)
def _(k):
    """a flier comes to help: at the edge of the circle his power is gone; he lands on his bottom."""
    CX.tornado(k)
    bx, by = XY(k.st, .7, 8.6)
    m = RS.ppm(k.st, by)
    KT.fire_field(k, (bx, by), n=130, z=(5.8, 24.), x=(-14, 14))
    th = .42
    e = k.u - th
    KT.ring(k, bx, by, .2 + (math.exp(-3 * e) if e > 0 else 0))
    P(k, "BEN", "idle", bx, by, -1, over=dict(emo="shock" if 0 < e < 1.2 else "sad", look=(-.7, -.5 if e < .5 else .2), band="r"))
    if e < 0:
        x, y = XY(k.st, .7 - 3. - 2.2 * (1 - eout(k.u / th)), 8.6)
        P(k, "S3", "hover", x, y, 1, dy=3. * m, over=dict(emo="focused"))
    else:
        x, y = XY(k.st, .7 - 3., 8.6)
        P(k, "S3", "fall_land", x, y, 1, t=e, travel=True)
        KT.fizzle(k, x, y - 3.6 * m, .5 * m, e, "8ad8ff")
        KT.pulse(k, x, y - 3.6 * m, .5 * m, e)
        k.mid.append(lambda: KT.burst(k, x, y, 200))


# ------------------------------------------------------------------ r1 … b1 at the edge of the circle
EDGE_Z = 6.4
ROS_X, BEN_X = -2.30, .85                                        # 3.15 m apart


def edge(k, fires=150, rosie=None, ben=None, bite=.2):
    st = k.st
    CX.tornado(k)
    bx, by = XY(st, BEN_X, EDGE_Z)
    rx, ry = XY(st, ROS_X, EDGE_Z)
    m = RS.ppm(st, by)
    KT.ring(k, bx, by, bite)
    KT.fire_field(k, (bx, by), n=fires, x=(-1.5, 14), z=(5.2, 24.), rim=False)
    # Rebuild the ring crown with a clear patch for the smoking cape.
    for i in range(44):
        a = i * TAU / 44
        r = 3.22 + .12*math.sin(i*7)
        xm, zm = BEN_X+r*math.cos(a), EDGE_Z+r*math.sin(a)
        if math.hypot(xm-ROS_X, zm-EDGE_Z) < 1.35 or zm < 3.75:
            continue
        px, py = XY(st, xm, zm)
        h = RS.ppm(st, py)*(.42+.16*math.sin(i*5)**2)*(.45+1.1*(r-3))
        lean = (3.5-r)*120*(1 if xm>BEN_X else -1)
        k.at(py, lambda px=px,py=py,h=h,i=i,lean=lean:
             F.flame(k.c,px,py,k.t+3*(i*.37%1),h,.1,lean))
    land = clamp(k.lu / .4) if k.shot.line["id"] == "c07_r1" else 1.
    r = dict(emo="scared", look=(.9, -.05), reach={"r": (.24, -.52), "l": (.10, -.50)})
    r["lean"] = .012 * math.sin(k.t * 1.9)                       # they breathe
    r.update(rosie or {})
    P(k, "ROSIE", "idle" if land >= 1 else "hover", rx, ry, 1, dy=.8 * m * (1 - eout(land)), over=r)
    F.smoke(k.c, rx - .30 * m, ry - .35 * m, k.t, .75 * m)        # the hem of her cape smokes
    b = dict(emo="sad", look=(-.9, -.05), band="r", lean=.012 * math.sin(k.t * 1.6 + 1)); b.update(ben or {})
    P(k, "BEN", "idle", bx, by, -1, over=b, after=lambda q: CX.rim(k, q))
    return bx, by, rx, ry, m


@CH.shot("carry", SR, 1085, 1125, 2.05, "full", dlg=True, cam=dict(z=(1., 1.08)), air=True)
def _(k):
    edge(k)


@CH.shot("three", SR, 1080, 1100, 1.35, "full", cam=dict(z=(1., 1.30), y=(0, 40)))
def _(k):
    """ten years: the ring between them, neither steps over it."""
    q = max(0., 1 - abs(since(k, "three", .3) - .3) / .7)
    down = seg(k.u, 1.2, 1.6)
    edge(k, bite=.15 + .7 * q, rosie=dict(emo="sad", look=(.8, lerp(-.05, .6, down))), ben=dict(look=(-.8, lerp(-.05, .6, down))))


@CH.shot("fall", C2.FL, 1090, 890, 1.95, "wide", cam=dict(z=(1., 1.10)))
def _(k):
    """one fall: the hug, her power gone, the floor."""
    x, y = XY(k.st, *C2.FB)
    t = 1.12 + k.u
    if t > 1.45:
        KT.ring(k, x - .31 * RS.ppm(k.st, y), y, math.exp(-1.6 * (t - 1.45)) * .9, a=math.exp(-1.0 * (t - 1.45)))
        KT.fizzle(k, x, y - 330, 120, t - 1.45, "ffd0e4", 1.)
    KT.pair(k, "little_hug", x, y, t, 1)
    C2._dust(k)


@CH.shot("pick", GR, 1170, 440, 1.85, "mcu", dlg=True, cam=dict(z=(1., 1.10)))
def _(k):
    """the decision: he holds his hand out to her."""
    x, y = XY(k.st, 0, 3.2)
    CX.tornado(k, blaze=False)
    KT.fire_field(k, (x, y), n=60, z=(7., 24.), rim=False)
    q = eout(seg(since(k, "pick", .6), -.25, .2))
    P(k, "BEN", "idle", x, y, -1, over=dict(emo="focused", look=(-.8, -.05), face_yaw=-.45, band="r",
                                            reach={"l": (lerp(-.16, -.31, q), lerp(-.38, -.66, q)), "r": (.12, -.36)}), after=lambda r: CX.rim(k, r))


# ------------------------------------------------------------------ n8 up and down
def smoke_bank(k, y, a=1., n=16, sc=1.):
    for i in range(n):
        x = 2400 * i / (n - 1) + 40 * math.sin(k.t * .7 + i)
        KT.halo(k.c, x, y + 46 * math.sin(i * 2.3 + k.t * .5), 250 * sc, 130 * sc, ("4a2430", "5c2c30", "6e3a34")[i % 3], .88 * a)


@CH.shot("up", SR, 900, 860, 1.30, "wide", cam=dict(z=(1.1, 1.), y=(60, -190), curve="late"), air=True)
def _(k):
    """a nod, a crouch, and she is a pink line into the smoke."""
    CX.tornado(k)
    bx, by = XY(k.st, .7, 8.7)
    m = RS.ppm(k.st, by)
    KT.ring(k, bx, by, .15)
    KT.fire_field(k, (bx, by), n=120, z=(5.8, 24.))
    P(k, "BEN", "idle", bx, by, -1, over=dict(emo="focused", look=(-.6, -.9 * seg(k.u, .4, .8)), face_roll=.12 * seg(k.u, .4, .8), band="r"))
    t0 = .32
    u = max(0., k.u - t0)
    h = 4.3 * u * u
    x = XY(k.st, -2.6, 8.7)[0] + .35 * h * m
    if u <= 0:
        P(k, "ROSIE", "idle", x, by, 1, over=dict(emo="focused", root_y=.05 * seg(k.u, .05, .28), look=(.4, -.6)))
    else:
        y = by - h * m
        n = 16
        pts = [(x - .35 * m * h * (i / n), y + h * m * (i / n)) for i in range(n, -1, -1)]
        k.at(by - 3, lambda: F.trail(k.c, [(a, b - .6 * m) for a, b in pts], k.t, m * min(1, h)))
        k.at(by - 2, lambda: aura(k, x, y - .7 * m, 1.5 * m, .8))
        P(k, "ROSIE", "fly_up", x, by, 1, dy=h * m)
    k.post.append(lambda: smoke_bank(k, 215))
    k.post.append(lambda: smoke_bank(k, 110, 1., 14, 1.2))


@CH.shot("turn", SH, 1130, 470, 1.55, "full", cam=dict(z=(1., 1.06)), air=True, waive=("HEAD_EDGE", "EDGE_CUT",))   # dives out of the picture
def _(k):
    """above everything she tips over and points at the ground."""
    C1._eye_tornado(k, 7., 22.)[3]()
    smoke_bank(k, 330, .75, 16, 1.2)
    m = 215
    q = ease(seg(k.u, .30, .85))
    dn = 650 * max(0., k.u - .80) ** 2
    x, y = 1000 + dn * .8, 640 + dn
    aura(k, x, y - 130, 330, .9)

    def ov(p):
        d_ = M.pose("dive", k.t, 1, "ROSIE")
        r = {}
        for a in ("reach", "ankles"):
            r[a] = {s: lerp(p[a][s], d_[a][s], q) for s in "lr"}
        r.update(_rot=lerp(0., d_["_rot"], q), face_roll=lerp(p.get("face_roll", 0), d_["face_roll"], q), motion_yaw=lerp(p["motion_yaw"], d_["motion_yaw"], q),
                 emo="focused", mouth=0., _vel=d_["_vel"] if q > .5 else p.get("_vel"))
        return r
    k.at(900, lambda: KT.mv(k, "hover", "ROSIE", x, y, 1, m / PPM, over=ov))
    k.post.append(lambda: smoke_bank(k, 1010, .55, 16, 1.0))


@CH.shot("fastest", SH, 1000, 480, 1.6, "full", cam=dict(z=(1., 1.10), x=(0, 420), y=(0, 330), curve="lin", shake=9, shake_flat=True), air=True)
def _(k):
    """the dive: a pink streak, both fists forward, the stadium tearing past."""
    high_fire(k)
    bx, by = XY(k.st, 9., 33.)
    KT.ring(k, bx, by, .6)
    KT.fire_field(k, (bx, by), n=90, x=(-34, 34), z=(25., 62.), size=1.6)
    P(k, "BEN", "idle", bx, by, -1, over=dict(band="r", look=(-.7, -.8)))
    e = k.p
    x, y = 1040 + 420 * e + 60 * math.sin(k.u * 3), 600 + 330 * e
    m = 230
    dx, dy = math.sin(2.35), -math.cos(2.35)
    k.at(1500, lambda: F.trail(k.c, [(x - dx * i * 62 - 40, y - 150 - dy * i * 62) for i in range(17, -1, -1)], k.t * 2, m * 1.25))
    k.at(1501, lambda: aura(k, x, y - 150, 380, 1.))
    k.at(1502, lambda: KT.mv(k, "dive", "ROSIE", x, y, 1, m / PPM))


def streaks(c, t, ang, a=.5, n=34):
    """screen-space speed lines running along `ang` (radians)."""
    W_, H_ = KT.CM.OW, KT.CM.OH
    c.save(); c.translate(W_ / 2, H_ / 2); c.rotate(ang); c.scale(1.25, 1.25); c.translate(-W_ / 2, -H_ / 2)
    KT.screen_lines(c, t, a, n, 9); c.restore()


# ------------------------------------------------------------------ n9 the grab
GX, GZ = -.9, 8.7


def grab_stage(k, n=130, bite=0.):
    CX.tornado(k)
    x, y = XY(k.st, GX, GZ)
    KT.ring(k, x, y, bite)
    KT.fire_field(k, (x, y), n=n, z=(5.8, 24.))
    return x, y, RS.ppm(k.st, y)


@lru_cache(maxsize=2)
def swoop_path(m):
    """Rosie's body centre on the way in: (move time, dx, dy) from Ben's feet."""
    c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 4, 4))
    out = []
    with no_rec():
        for i in range(30):
            t = M.GRAB_T * i / 29.01
            q = M.swoop_grab(c, 0., 0., t, 1, m / PPM, v0=V0)["ROSIE"]
            hx = sum(h[0] for h in q["hips"]) / 2 if q.get("hips") else q["head"][0]
            hy = sum(h[1] for h in q["hips"]) / 2 if q.get("hips") else q["head"][1]
            out.append((t, (hx + q["head"][0]) / 2, (hy + q["head"][1]) / 2))
    return out


def ascent(frames):
    return .024 * frames / FPS + .000044 * max(0., frames - 123)**2


def flight_time(k):
    # Absolute film frames. Stretch the moment of contact, then ramp out of
    # slow motion continuously. The camera changes lens, never the clock.
    f = k.shot.start + k.u * FPS - 13942
    if f < 0:
        return f / FPS
    return ascent(f)


@CH.shot("grab", SR, 1060, 1040, 1.85, "full", cam=dict(z=(1., 1.12), y=(20, -110), curve="late"), hits=[(.62, .8, "spark")], air=True)
def _(k):
    """she comes in low from behind and takes him under the arms on the upswing; then the moment stretches."""
    e = (k.shot.start - 13942) / FPS + k.u
    t = M.GRAB_T + flight_time(k)
    x, y, m = grab_stage(k, bite=.15 + (.85 * math.exp(-2 * e) if e >= 0 else 0))

    def after(r):
        KT.burst(k, *r["BEN"]["head"][:2], 230)
    pair_at(k, "swoop_grab", x, y, m, max(0., t), 1, over={"BEN": BAND}, after=after, v0=V0)
    if e < 0:
        P0 = swoop_path(round(m, 2))
        tt = max(0., t)
        pts = [(x + a, y + b) for tq, a, b in P0 if tt - .5 <= tq <= tt]
        a, b = pts[-1]
        pts = [(pts[0][0] - (8 - i) * .30 * m, pts[0][1] - (8 - i) * .20 * m) for i in range(8)] + pts
        k.at(y - 1, lambda: (aura(k, a, b, 1.35 * m, .8), F.trail(k.c, pts[-22:], k.t, m)))
    KT.pulse(k, x, y - 1.0 * m, 1.1 * m, e, "ff8ac0", .9)


@CH.shot("dies", SR, 1080, 970, 2.85, "medium", cam=dict(z=(1., 1.08), y=(0, -150), curve="lin"), air=True)
def _(k):
    """Slow motion, close: she notices the lost power. Nobody lets go."""
    e = since(k, "dies", .4)
    x, y, m = grab_stage(k, 100, bite=.15)
    u = flight_time(k)
    pair_at(k, "swoop_grab", x, y, m, M.GRAB_T + u, 1, v0=V0,
            over={"BEN": dict(band="r", look=(-.5, -.3) if e > .3 else (.6, -.5)), "ROSIE": dict(emo="shock" if 0 < e < .7 else "focused", mouth=.35 if 0 < e < .7 else .05)})


@CH.shot("speed", SR, 1150, 820, 1.65, "full", cam=dict(z=(1.1, .92), y=(0, -375), curve="late", shake=7, shake_flat=True), air=True)
def _(k):
    """her speed does not die: both shoot up, no glow, no trail, only the wind."""
    x, y, m = grab_stage(k, bite=.15)
    e = flight_time(k)
    (dx, dy), _ = M._path(e, (0., 0.), V0)
    X, Y = x + dx*m, y + dy*m
    k.at(y + 3, lambda: duo(k, X, Y, m, e, {"BEN": dict(band="r", mouth=.6), "ROSIE": dict(mouth=.3)}))


# ------------------------------------------------------------------ n10 the thrown ball
@CH.shot("ball", SR, 1240, 690, .95, "wide", cam=dict(z=(1., 1.22), x=(0, 90), y=(0, -40)), air=True)
def _(k):
    """One continuing rise from above the stands toward the eye."""
    ember_sky(k)
    CX.tornado(k)
    KT.fire_field(k, None, n=120, z=(9., 26.))
    CX.crowd(k, 0, near=False)

    ex, ey, em = CX.eye_xy()

    # Carry takeoff height into the wide lens before compressing depth.
    u = flight_time(k)
    u0 = ascent(177)
    x0, y0 = XY(k.st, GX, GZ)
    m0 = RS.ppm(k.st, y0)
    def at(t):
        (_, dy), _ = M._path(t, (0., 0.), V0)
        q = clamp((t-u0)/(1.11-u0))
        # In the wide view depth increases towards the eye. Project the
        # remaining rise onto the visible segment of the arc.
        h0 = -M._path(u0, (0., 0.), V0)[0][1]
        h1 = -M._path(1.11, (0., 0.), V0)[0][1]
        y = lerp(y0-h0*m0, ey+100, (-dy-h0)/(h1-h0))
        return lerp(x0+3*u0*m0, ex-90, q), y, lerp(m0, 64, ease(q))
    x, y, m = at(u)
    def arc():
        for i in range(27):
            px, py, _ = at(lerp(u0, u, i/26))
            F.dot(k.c, px, py-30, 3+3.5*i/26, "ffffff", .25+.6*i/26)
    k.at(1400, arc)
    k.at(1401, lambda: duo(k, x, y, max(m, 56.), u, {"BEN": BAND}))


@CH.shot("into", SH, 1200, 440, 1.75, "wide", cam=dict(z=(1., 1.18), y=(40, -10), shake=6), air=True)
def _(k):
    """they come up through the wall of fire: it opens three metres around him."""
    q = ease(seg(k.u, 0, k.dur))
    ex, ey, m = 1290, 430, 118
    foot = ey + 20 * m
    X, Y = lerp(800, 1040, q), lerp(850, 640, q)
    KT.halo(k.c, ex, ey, 620, 560, "ff7a1a", .55)
    fld = F.Field(X, Y - 90, m)
    F.tornado(k.c, ex, foot, k.t, m, "back", embers=.4, field=fld)
    k.at(1000, lambda: KT.mv(k, "curl", "BLAZE", ex + 60, ey + .95 * m, -1, m / PPM * 1.15))
    k.at(1001, lambda: F.tornado(k.c, ex, foot, k.t, m, "front", embers=.4, field=fld))

    def rim():
        for i in range(40):
            a = i * TAU / 40 + .2 * math.sin(k.t + i)
            r = 3.06 * m
            px, py = X + r * math.cos(a), Y - 90 + r * math.sin(a)
            if abs(px - ex) < 5.4 * m:
                F.dot(k.c, px, py, 5 + 4 * math.sin(k.t * 9 + i), "ffe9a8", .8)
    k.at(1002, rim)
    k.at(1003, lambda: duo(k, X, Y, 150, 1.0 + .8 * q, {"BEN": dict(band="r", emo="focused"), "ROSIE": dict(mouth=.2)}))


# ------------------------------------------------------------------ n11 the hand
@CH.shot("wrist", SH, 1330, 450, 1.70, "full", cam=dict(z=(1., 1.12)), hits=[(.42, .6, "spark")], air=True)
def _(k):
    """his hand closes round the wrist; the fire goes out of Blaze's hands."""
    t = .28 + k.u
    m = 152
    e = t - M.CATCH_T
    ex, foot = 1330, 430 + 20 * m
    w = 1 - .45 * seg(e, .05, 1.2)
    KT.halo(k.c, ex, 430, 760, 620, "ff7a1a", .5 * w)
    fld = F.Field(1200, 430, m)
    F.tornado(k.c, ex, foot, k.t, m, "back", collapse=.30 * seg(e, .15, 1.4), embers=.4, field=fld)

    def after(r):
        gx, gy = r["grip"]
        if e >= 0:
            KT.burst(k, gx, gy, 260)
        KT.pulse(k, gx, gy, 150, e, "fff0a0", .8)
    pair_at(k, "wrist_catch", 1200, 640, m, min(t, 1.49), 1, over={"BEN": BAND}, depth=1000, after=after)


@CH.shot("collapse", SR, 1330, 665, 1.0, "wide", cam=dict(z=(1.12, .92), y=(-40, 20)), air=True)
def _(k):
    """the column sags, tears and rolls away as rings of smoke; night comes back."""
    q = seg(k.u, .05, k.dur + .1)
    if q > 0:
        KT.set_picture(k.c, "stadium:night", 0, 0, 2400, 1350, alpha=seg(q, .25, .95))
    fx, fy, m = CX.tor_xy()
    # Break the core from the bottom up before it narrows to a pole.
    tear = seg(q, .16, .62)
    if tear < 1:
        c = k.c
        c.push_group()
        CX.tornado(k, collapse=q, blaze=False)
        c.pop_group_to_source()
        fade = cairo.LinearGradient(0, fy-1500*tear-60, 0, fy-1500*tear+360)
        fade.add_color_stop_rgba(0,1,1,1,1-tear**3)
        fade.add_color_stop_rgba(1,1,1,1,0)
        c.mask(fade)
    for j in range(21):
        a = seg(q, .19+.016*j, .65+.016*j)
        if 0 < a < 1:
            px = fx + m*(1+6*a)*math.sin(j*5+k.t*2)
            py = fy - j*44 - 145*a
            F.smoke(k.c, px, py, k.t+j, (2+2*a)*m*math.sin(math.pi*a))
            F.flame(k.c, px, py, k.t+j, 2*m*math.sin(math.pi*a), .15, 45*math.sin(j))
    KT.fire_field(k, None, n=int(100 * (1 - q)), z=(9., 26.), size=1 - .7 * q)
    for i in range(6):                                           # wide lazy rings
        a = clamp(q * 1.5 - i * .1)
        if 0 < a < 1:
            y = fy - (2 + i * 3.6) * m - 60 * a
            r = (4 + i * .7 + 9 * a) * m
            k.c.save(); k.c.translate(fx, y); k.c.scale(1, .22)
            for lw, al in ((46, .16), (26, .26), (12, .34)):
                k.c.new_path(); k.c.arc(0, 0, r, 0, TAU); k.c.set_source_rgba(.86, .82, .86, al * (1 - a)); k.c.set_line_width(lw); k.c.stroke()
            k.c.restore()
    ex, ey, _ = CX.eye_xy()
    k.at(1400, lambda: trio(k, ex - 30, ey + 40, 52, 1.45))


def trio(k, x, y, m, t, over=None):
    """the chain Rosie – Ben – Blaze at a fixed point."""
    drop = .5 * G9 * max(0., t - 1.5) ** 2
    o = {"BEN": dict(band="r")}
    o.update(over or {})
    r = patched(lambda: M.wrist_catch(k.c, x, y - drop * m, t, 1, m / PPM), k, o)
    for w in ("ROSIE", "BEN", "BLAZE"):
        KT.store(k, w, r[w])
    return r


@CH.shot("three_fall", SHN, 1200, 520, 1.6, "full", cam=dict(z=(1.08, 1.), y=(-140, 170), curve="lin"), air=True)
def _(k):
    """one beat of nothing, then three kids fall."""
    F.smoke(k.c, 1500, 500, k.t, 420); F.smoke(k.c, 820, 420, k.t + .5, 380)
    y = 660 - 90 * (1 - seg(k.u, 0, .25)) + 170 * k.p
    k.at(1000, lambda: trio(k, 1130, y, 170, 1.40 + .55 * k.u))


@CH.shot("twenty_down", SHN, 1200, 708, 1.20, "wide", cam=dict(z=(1.06, 1.), y=(-28, 47), curve="lin"), air=True, waive=("HEAD_EDGE",))   # the tilt down finds Omar
def _(k):
    """the whole height: three small kids over a big dark field; one boy with a red box runs to the middle."""
    xx, yy = XY(k.st, 0, 31.)
    m = RS.ppm(k.st, yy)
    h = 20 - .5 * G9 * (.57*k.u + .25) ** 2
    KT.halo(k.c, xx, yy, 90, 16, "101030", .5)
    ox, oy = XY(k.st, -8.2, 31.)
    P(k, "OMAR", "kit_push", KT.gait_x(k, "OMAR", KT.sc(k, oy), ox, 1, "kit_push", 0., 9.)[0], oy, 1, s=1.35)
    k.at(1400, lambda: trio(k, xx, yy - h * m, m * 1.6, 1.6 + .3 * k.u))


# ------------------------------------------------------------------ n12 one cord
KIT_M = (-3.9, 11.4)


def omar_cord(k, xm, z, t, props=True, over=None):
    x, y = XY(k.st, xm, z)
    o = dict(glow=1.); o.update(over or {})
    P(k, "OMAR", "pull_cord", x, y, 1, t=clamp(t, 0., 1.75), over=o, props=props)
    return x, y


@CH.shot("below", LN, 798, 775, 2.6, "full", cam=dict(z=(1., 1.06), x=(-40, 50)))
def _(k):
    """down on the grass Omar shoves the fridge-size kit into the ring."""
    y = XY(k.st, 0, 11.4)[1]
    x1 = XY(k.st, -5.35, 11.4)[0]
    x, mv_ = KT.gait_x(k, "OMAR", KT.sc(k, y), x1, 1, "kit_push", 0., k.dur - .12, to=True)
    P(k, "OMAR", "kit_push", x, y, 1, over=dict(look=(.5, -.7)))


@CH.shot("cord", LN, 795, 800, 3.6, "full", cam=dict(z=(1., 1.14)), hits=[(.70, .5, "none")])
def _(k):
    """both hands on the yellow cord, one long pull."""
    t0 = cue_u(k, "one") + .02
    omar_cord(k, -5.35, 11.4, k.u - t0 + .45)
    e = k.u - t0 - .25
    if e > 0:
        x, y = XY(k.st, -4.2, 11.4)
        m = RS.ppm(k.st, y)
        for i in range(9):
            a = -2.6 + i * .27
            k.post.append(lambda a=a: F.star(k.c, x + math.cos(a) * 158 * eout(e / .5), y - 1.1 * m + math.sin(a) * 158 * eout(e / .5), 11 * max(0, 1 - e / .7), "ffd34a"))


CAS = RS.marks("stadium_landing")["castle"]


def castle(k, u, sq=0., x=None):
    """the castle grows out of the kit: its left end stays at the kit."""
    x0 = CAS["x"] - CAS["w"] / 2
    w = .09 + .91 * min(1, 2 * u)
    cx = lerp(x0 + 40, CAS["x"], (w - .09) / .91) if x is None else x
    KT.halo(k.c, cx, CAS["y"], CAS["w"] * .62 * w, 34, "101030", .5)
    F.castle(k.c, cx, CAS["y"], CAS["s"] * 100, u, sq)
    return cx


def left_kit(k, xm=-5.35, z=11.4):
    """the big kit stays where Omar pulled the cord, between him and the castle's left tower."""
    x, y = XY(k.st, xm, z)
    m = RS.ppm(k.st, y)
    H = M.hm("OMAR") * m
    k.at(y - 1, lambda: F.kit(k.c, M.big_kit_x(x + .10 * H, 1, H, m), y, m, 3))


@CH.shot("unfolds", LN, 1130, 740, 1.85, "wide", cam=dict(z=(1.12, 1.), x=(-120, 40)), hits=[(.22, .5, "dust")])
def _(k):
    """the box bursts; something flat and striped rolls out over the grass and starts to breathe."""
    u = seg(k.u, .18, k.dur-1/FPS)
    y = CAS["y"]
    x, yy = XY(k.st, -5.2, 11.4)
    omar_cord(k, -5.35, 11.4, 1.2, over=dict(look=(.9, -.1)))
    if u > 0:
        def deploy():
            c = k.c
            start = CAS["x"]-CAS["w"]/2
            if u < .72:
                # A folded stack slides from the right hatch and unrolls.
                emerge = ease(seg(u, 0, .26))
                length = ease(seg(u,.26,.72))
                end = lerp(start, start+CAS["w"], length)
                cx = end - 60*(1-emerge)
                floor = lerp(yy-46, y, emerge)
                if length:
                    c.save(); c.rectangle(start,y-60,end-start,64); c.clip()
                    c.translate(CAS["x"], y); c.scale(1,.055)
                    F.castle(c, 0, 0, CAS["s"]*100, 1)
                    c.restore()
                for j,col in enumerate(("ac75da","4bcde4","68d37e","ffbd38","ff5678")):
                    width = 58*(1-length)
                    if width > 2:
                        KT.rrect(c,cx-width*.65,floor-(j+1)*8*(1-length),width,9*(1-length),4*(1-length),col,"502947",1)
            else:
                # Full footprint before inflation. Match n12_04 at the cut.
                v = ease(seg(u,.72,1))
                c.save(); c.translate(CAS["x"],y)
                c.scale(1,lerp(.055,.04+.96*(.66-.31)/.69,v))
                F.castle(c,0,0,CAS["s"]*100,1)
                c.restore()
        k.at(yy+1, deploy)
    k.mid.append(lambda: KT.burst(k, x + 170, y - 50, 190, "dust"))
    for i in range(6):                                           # air hisses in
        q = (k.t * 1.3 + i / 6) % 1
        k.post.append(lambda q=q, i=i: F.dot(k.c, x + 150 - 70 * q, y - 20 - 14 * i, 14 * q, "ffffff", .30 * (1 - q)))


@CH.shot("castle", LN, 1150, 720, 1.85, "wide", cam=dict(z=(1.06, 1.), y=(20, -20), curve="whip"), hits=[(.42, .6, "none")])
def _(k):
    """BOING: towers up, eight metres of bouncy castle."""
    u = .66 + .34 * eout(seg(k.u, 0, .45))
    w = .25 * math.exp(-4 * max(0, k.u - .42)) * abs(math.sin(14 * max(0, k.u - .42)))
    k.at(CAS["y"], lambda: castle(k, u, w))
    left_kit(k)
    x, y = XY(k.st, -5.35, 11.4)
    P(k, "OMAR", "cheer" if k.u > .4 else "surprised", x, y, 1, over=dict(glow=1.))
    for i in range(3):                                           # their shadows grow on the cushions
        a = seg(k.u, .3, k.dur)
        k.post.append(lambda i=i, a=a: KT.halo(k.c, CAS["x"] + (i - 1) * 96, CAS["y"] - 72, 20 + 34 * a, 7 + 9 * a, "101030", .55 * a))


@CH.shot("weeks", LN, 775, 780, 3.5, "medium", dlg=True, cam=dict(z=(1., 1.06)))
def _(k):
    """Omar beside it, arms wide, shouting at the sky."""
    left_kit(k)
    k.at(CAS["y"], lambda: castle(k, 1., .06 * abs(math.sin(k.t * 5))))
    x, y = XY(k.st, -5.35, 11.4)
    P(k, "OMAR", "cheer", x, y, 1, over=dict(glow=1., look=(.4,-.7)))


# ------------------------------------------------------------------ n13 you land, you bounce, twice
@CH.shot("land", LN, 1125, 715, 1.74, "wide", cam=dict(z=(1., 1.05), y=(-20, 10)), hits=[(.30, .8, "none")], air=True)
def _(k):
    terraces(k, .82*ease(k.p))
    t = .60 + k.u
    pair_at(k, "castle_fall", CAS["x"], CAS["y"], CAS["s"] * 100, t, 1, over={"BEN": BAND})
    left_kit(k)
    x, y = XY(k.st, -5.35, 11.4)
    P(k, "OMAR", "cheer" if k.u > .4 else "surprised", x, y, 1, over=dict(glow=1.))
    KT.pulse(k, CAS["x"], CAS["y"] - 80, 260, k.u - .30, "ffffff", .5)


# ------------------------------------------------------------------ the three on the cushion (seen from closer)
SITZ = 5.6


def on_cushion(k, over=None, stage_dx=0.):
    x, y = XY(k.st, stage_dx, SITZ)
    m = RS.ppm(k.st, y)
    o = {"BEN": dict(band="r"), "BLAZE": dict(soot=1., smoke=0.), "ROSIE": {}}
    for w, q in (over or {}).items():
        o[w] = dict(o[w], **q)
    KT.halo(k.c, x, y, 4.4 * m, .4 * m, "101030", .5)
    pair_at(k, "castle_fall", x, y, m, 9. + k.t * .001, 1, over=o)
    return x, y, m


@CH.shot("zero_you", LN, 1365, 855, 2.85, "medium", dlg=True, cam=dict(z=(1., 1.06)), near=False)
def _(k):
    on_cushion(k, {"BLAZE": dict(emo="shock", look=(-.8, .0)), "BEN": dict(emo="neutral", mouth=0., look=(.8, -.05)), "ROSIE": dict(emo="smile", mouth=0.)})


@CH.shot("puff", LN, 1252, 825, 2.58, "medium", dlg=True, cam=dict(z=(1.05, 1.)), near=False)
def _(k):
    on_cushion(k, {"BLAZE": dict(emo="shock", look=(-.8, .0), mouth=.1), "BEN": dict(emo="sad", look=(.7, .1)), "ROSIE": dict(emo="smile", mouth=0.)})


# ------------------------------------------------------------------ n14 total silence
def silent_field(k, rows=((13.5, 11, 3), (16.5, 13, 8)), skip=(-4.6, 4.6)):
    """people who came back onto the grass, standing still, all looking at the castle."""
    for z, n, sd in rows:
        w = .95 * z + 1
        for i in range(n):
            xm = -w + 2 * w * i / (n - 1) + .35 * math.sin(i * 7 + sd)
            if skip[0] < xm < skip[1]:
                continue
            x, y = XY(k.st, xm, z + .5 * math.sin(i * 5 + sd))
            h = 1.4 * RS.ppm(k.st, y)
            j = (i * 5 + sd) % 12
            P(k, f"S{j}", "idle", x, y, 1 if xm < 0 else -1, over=dict(emo="shock" if i % 3 else "neutral", mouth=.12, look=(.7 if xm < 0 else -.7, 0)))


@CH.shot("bowl", LNC, 1200, 640, 1.0, "wide", cam=dict(z=(1.25, 1.), curve="lin"))
def _(k):
    """a full stadium, and the smallest thing in it: three kids on a bouncy castle."""
    crowd_wobble(k, amp=.5)
    pair_at(k, "castle_fall", CAS["x"], CAS["y"], CAS["s"] * 100, 9., 1, over={"BEN": BAND, "BLAZE": dict(soot=1.)})
    silent_field(k)
    left_kit(k)
    for w, xm, z, d in (("OMAR", -5.35, 11.4, 1), ("VALE", 7.0, 10.2, -1)):
        x, y = XY(k.st, xm, z)
        P(k, w, "idle", x, y, d, over=dict(emo="neutral", look=(.6 * d, 0)))


FACES = (("S0", -2.45, 6.0, 1), ("S4", -1.45, 5.7, 1), ("GOATG", -.35, 6.1, 1), ("S7", .75, 5.7, 1), ("S10", 1.75, 6.1, 1), ("S3", 2.75, 5.8, 1),
         ("S5", -2.0, 7.4, 1), ("S9", -.95, 7.3, 1), ("S11", .25, 7.5, 1), ("S6", 1.3, 7.3, 1), ("S1", 2.4, 7.5, 1))


def faces(k, clap=0.):
    crowd_wobble(k, amp=.5)
    for i, (w, xm, z, d) in enumerate(FACES):
        x, y = XY(k.st, xm, z)
        if w == "GOATG" and clap > 0:
            P(k, w, "clap", x, y, 1, t=k.u - cue_u(k, "starts"))
            continue
        q = seg(k.u, .75 + .06 * i, 1.0 + .06 * i) if clap > 0 and w != "GOATG" else 0.
        sx = -1 if xm > -.35 else 1
        look = lerp((.8, -.05), (.85 * sx, .0), q)
        yaw = lerp(.45, .5 * sx, q)
        P(k, w, "idle", x, y, 1, over=dict(emo="shock" if i % 3 else "neutral", mouth=.14 if i % 2 else 0., look=look, face_yaw=yaw))


@CH.shot("silence", LNC, 1190, 880, 2.05, "medium", cam=dict(x=(-110, 90), curve="lin"))
def _(k):
    """nobody says a word."""
    faces(k)


@CH.shot("clapping", LNC, 1160, 890, 2.5, "medium", cam=dict(z=(1., .88)))
def _(k):
    """one pair of hands. Everybody turns to the goat girl."""
    faces(k, clap=1 if since(k, "starts", .8) > -.25 else 0.)


def overlay(c, shot, u, t, camera):
    a = shot.action
    if a in ("c07_weeks", "c07_puff"):
        # Pin the existing filmkit bubble on the face side of these two speakers.
        from filmkit import core
        core._BUBBLE_REF[shot.id] = (1, 378, -315) if a == "c07_puff" else (1, 440, -212)
    if a == "c07_fastest":
        streaks(c, t, .80, .55, 60)
    elif a == "c07_speed":
        KT.screen_lines(c, t, .5, 46, 4, vertical=True)
    elif a == "c07_ball" and u > .2:
        streaks(c, t, -.55, .16, 18)
    elif a == "c07_three_fall" and u > .2:
        KT.screen_lines(c, t, .45 * seg(u, .2, .6), 40, 4, vertical=True, up=True)
    elif a == "c07_twenty_down":
        KT.screen_lines(c, t, .16, 16, 4, vertical=True, up=True)


CH.line("n1", ["asks", "gets", "cant_stop"], [("gets", .57, -.12), ("and", .74, -.05)])
CH.line("n2", ["spin", "run", "archive", "kmh"], [("tornadoes", .24, -.35), ("in", .44, -.08), ("at", .69, -.05)])
CH.line("n3", ["water", "pip", "heat"], [("pip's", .38, -.1), ("nobody", .67, -.08)])
CH.line("n4", ["realise", "out"], [("you're", .43, -.1)])
CH.line("n5", ["climax_wide", "flood", "climax_ben"], [("fifty", .32, .0), ("one", .70, -.1)])
CH.line("n6", ["eye", "twenty", "cant_fly", "near_you"], [("twenty", .28, -.1), ("you", .47, -.1), ("and", .69, -.1)])
CH.line("r1", ["carry"])
CH.line("n7", ["three", "fall"], [("because", .68, -.1)])
CH.line("b1", ["pick"])
CH.line("n8", ["up", "turn", "fastest"], [("then", .41, -.05), ("faster", .61, -.05)], .9)
CH.line("n9", ["grab", "dies", "speed"], [("her", .35, -.05), ("speed", .77, -.15)])
CH.line("n10", ["ball", "into"], [("straight", .6, -.05)])
CH.line("n11", ["wrist", "collapse", "three_fall", "twenty_down"], [("the", .25, -.05), ("and", .61, -.05), ("falling", .76, .1)])
CH.line("n12", ["below", "cord", "unfolds", "castle"], [("omar", .14, .0), ("the", .46, -.05), ("a", .78, -.05)], .9)
CH.line("o1", ["weeks"])
CH.line("n13", ["land"])
CH.line("bz1", ["zero_you"])
CH.line("b2", ["puff"])
CH.line("n14", ["bowl", "silence", "clapping"], [("total", .37, -.05), ("then", .70, -.05)])
CUTS, ACT, AIR, INSERTS, WAIVE = CH.cuts, CH.acts, CH.air, CH.inserts, CH.waive
move = CH.move
