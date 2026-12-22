"""c08 A NEW RANK: safety switch, the candle, June at lunch, the shoebox, and the catch (rzC2). Mirrors c02."""
import math

import cairo

import rz_kit_c2 as K2
import shots_c02 as C2
import shots_c06 as C6
import shots_c07 as C7
from rz_kit_c2 import (KT, K, M, F, RS, RC, S, I, CA, Chap, P, A, walk, sit, seg, lerp, ease, clamp, cue_u, since, eout, lead, TAU,
                       no_rec, aura)

CH = Chap("c08")
HB, CDS, AR, HK, CF, LV = "main_hall+board", "cape_door+switch", "arena", "hallway+withkit", "cafeteria", "home_living"
PPM, XY = KT.PPM, S.pt


# ------------------------------------------------------------------ n1 a new rank
_R8 = RS.marks(HB)["rects"]["r8"][1]
ROWS8 = [("1", "ROSIE", "9,415", "wing"), ("2", "TWIN I", "8,940", "fist"), ("3", "TWIN II", "8,939", "fist"), ("40", "BLAZE", "5,570", "flame"),
         ("57", "PIP", "5,102", "wind"), ("203", "GOAT GIRL", "2,260", "goat"), ("410", "OMAR", "12", "ear"), ("!", "BEN", "HAZARD", "none")]


@CH.shot("board", HB, 1230, 690, 1.12, "wide", cam=dict(z=(1., 1.18), y=(0, 40)))
def _(k):
    """the ranking board again; this time everybody looks at the last row with a smile."""
    KT.board(k, ROWS8, hot=7, glow="ff2a2a" if k.u < 1.2 else "ffcb45")
    for w, x, y, d in (("S2", 790, 1096, 1), ("S5", 925, 1130, 1), ("PIP", 1075, 1100, 1), ("S7", 1480, 1130, -1), ("S0", 1625, 1100, -1)):
        P(k, w, "idle", x, y, d, over=dict(look=(.5 * d, -.7), emo="smile"))
    A(k, "BEN", M.pose("idle", k.t, 1, "BEN"), 1260, 1178, view="back")


@CH.shot("flip", HB, 1200, _R8 - 40, 1.90, "wide", cam=dict(z=(1., 1.07)), near=False)
def _(k):
    """the last row turns over and over: no number stays; a gold star does."""
    t0 = cue_u(k, "number", .45) - .55
    q = (k.u - t0) / .19
    n = int(max(0, q))
    seq = ["!", "7", "0", "12", ""]
    i = min(n, len(seq) - 1)
    u = q - n if 0 <= q < len(seq) - 1 else 0.
    row = lambda j: (seq[j], "BEN", "HAZARD" if j < 1 else ("- - -" if j < 4 else "NEW RANK"), "none")
    col = "ff2a2a" if i < 1 else "ffb52a"
    KT.board(k, ROWS8[:7] + [row(i)], hot=7, glow=col, flip={7: (u, row(min(i + 1, 4)))} if u else None)
    if i == 4:
        x, y, w, h = RS.marks(k.st)["rects"]["r8_rank"]
        a = eout(seg(q, 4., 5.6))
        KT.halo(k.c, x + w / 2, y + h / 2, h * 2 * a, h * 1.6 * a, "fff0a0", .6)
        F.star(k.c, x + w / 2, y + h / 2, h * .52 * a * (1 + .06 * math.sin(k.t * 6)), "fff6c0")


SIGN = RS.marks(CDS)["rects"]["sign"]


def cover(k, u):
    """Rosie's old practice cape over the sign; u 0..1 it slides off and falls."""
    if u >= 1:
        return
    c = k.c
    x, y, w, h = SIGN
    q = u * u
    c.save(); c.translate(x + w / 2 + 90 * q, y - 12 + 900 * q); c.rotate(.5 * q)
    ww, hh = w * .56, h + 44
    c.move_to(-ww, 0)
    c.curve_to(-ww * .3, 14, ww * .3, 14, ww, 0)
    c.curve_to(ww + 8, hh * .4, ww - 6, hh * .8, ww + 4, hh)
    for i in range(6):
        a, b = ww + 4 - (i + 1) * (2 * ww + 8) / 6, hh
        c.curve_to(a + ww * .25, b + 22 + 8 * math.sin(k.t * 2 + i), a + ww * .08, b + 20, a, b + 5 * math.sin(k.t * 2.4 + i * 2))
    c.close_path()
    c.set_source_rgb(*I.C("d42a7c")); c.fill_preserve(); c.set_source_rgb(*I.C("6a1340")); c.set_line_width(4); c.stroke()
    for i in range(5):
        a = -ww * .72 + i * ww * .36
        c.move_to(a, 14); c.curve_to(a + 10, hh * .4, a - 8, hh * .7, a + 5, hh - 4); c.set_source_rgba(.42, .08, .25, .5); c.set_line_width(4); c.stroke()
    F.star(c, 0, hh * .52, 24, "ffd34a")
    c.restore()


@CH.shot("door", CDS, 1170, 790, 1.0, "full", cam=dict(z=(1., 1.10), y=(0, -30)))
def _(k):
    """your door: a pink cape hangs over something new; Rosie holds the corner, everybody waits."""
    P(k, "BEN", "idle", 1010, 1262, 1, over=dict(emo="neutral", look=(.45, -.9), face_roll=-.05))
    P(k, "OMAR", "idle", 640, 1290, 1, over=dict(emo="happy", mouth=.4, look=(.6, -.8), glow=0.))
    P(k, "JUNE", "idle", 1420, 1262, -1, over=dict(emo="smile", look=(-.5, -.9)))
    P(k, "ROSIE", "idle", 1720, 1285, -1, over=dict(emo="happy", mouth=.4, look=(-.6, -.8), reach={"l": (-.19, -.60), "r": (.12, -.36)}))
    cover(k, 0.)
    for i in range(7):
        q = (k.t * .4 + i * .618) % 1
        k.post.append(lambda q=q, i=i: F.star(k.c, SIGN[0] - 40 + 600 * ((i * .37) % 1), SIGN[1] + 170 - 210 * q, 9 * math.sin(math.pi * q), "ffd34a"))


@CH.shot("sign", CDS, 1200, 560, 1.72, "wide", cam=dict(z=(1., 1.10)), near=False)
def _(k):
    """the cape drops: SAFETY SWITCH, and the big red button under it."""
    th = cue_u(k, "safety", .85) - .10
    e = k.u - th
    x, y, w, h = SIGN
    if e > .1:
        a = math.exp(-1.6 * (e - .1))
        KT.halo(k.c, x + w / 2, y + h / 2, w * .8, h * 1.4, "ffe07a", .55 * a)
        for i in range(12):
            an = i * TAU / 12
            F.star(k.c, x + w / 2 + (w * .55 + 60 * eout(e)) * math.cos(an), y + h / 2 + (h * .8 + 50 * eout(e)) * math.sin(an), 15 * a, "ffd34a")
    cover(k, seg(e, 0., .55))


# ------------------------------------------------------------------ n2 the candle
BN = (-.2, 6.6)
BZ = (BN[0] - 3. - .235*K.height("BLAZE",1.)/PPM, BN[1])


def trainer(k, blaze, ben, after=None):
    bx, by = XY(k.st, *BN)
    zx, zy = XY(k.st, *BZ)
    m = RS.ppm(k.st, by)
    K2.ring(k, bx, by, .12)

    def flame(r):
        hx, hy = r["hands"]["r"]
        # Same depth as Ben. Palm projects onto the leftmost world-space
        # radius. Keep the entire flame on the powered side of that vertical.
        k.c.save()
        k.c.rectangle(0,0,bx-3*m,1350)
        k.c.clip()
        KT.halo(k.c, hx-.04*m, hy - .08*m, .14*m, .16*m, "ffc04a", .48)
        F.flame(k.c, hx-.025*m, hy-.03*m, k.t, .12*m, 0, -2)
        k.c.restore()
    p = dict(emo="focused", look=(.5, .25), reach={"r": (.235, -.62), "l": (-.13, -.36)}); p.update(blaze)
    P(k, "BLAZE", "idle", zx, zy, 1, over=p, after=flame)
    q = dict(emo="neutral", look=(-.7, .05)); q.update(ben)
    P(k, "BEN", "idle", bx, by, -1, over=q)
    training_observers(k)
    return m


@CH.shot("train", AR, 1020, 880, 1.35, "wide", cam=dict(z=(1.10, 1.), x=(-60, 40)))
def _(k):
    """Blaze practises at the edge of the ring. Vale writes it down."""
    trainer(k, {}, {})


def training_observers(k):
    x, y = XY(k.st, 2.6, 8.6)
    w = .02 * math.sin(k.t * 11)

    def book(r):
        c = k.c
        hx, hy = r["hands"]["l"]; h = r["h"]
        c.save(); c.translate(hx, hy); c.rotate(-.12)
        KT.rrect(c, -.055 * h, -.10 * h, .12 * h, .14 * h, 3, "f7f1e2", KT.INK, 2)
        for i in range(4):
            c.rectangle(-.04 * h, (-.075 + .026 * i) * h, .08 * h, .006 * h); c.set_source_rgba(.3, .3, .45, .7); c.fill()
        c.restore()
        px, py = r["hands"]["r"]
        c.move_to(px, py); c.line_to(px - .05 * h, py - .012 * h); c.set_source_rgb(*I.C("2a4fb0")); c.set_line_width(max(2, .012 * h)); c.stroke()
    P(k, "VALE", "idle", x, y, -1, after=book, over=dict(emo="smile", look=(-.6, .35 if math.sin(k.t * 1.7) > 0 else -.05), reach={"l": (-.19, -.56), "r": (-.075 + w, -.565 + w * .5)}))
    for w_, xm, z, d in (("S3", -6.2, 9.8, 1), ("S9", -4.52, 10.6, 1), ("S6", 5.3, 10.4, -1)):
        xx, yy = XY(k.st, xm, z)
        P(k, w_, "idle", xx, yy, d, over=dict(emo="smile", look=(.6 * d, .1)))


@CH.shot("candle", AR, 650, 854, 3.45, "medium", cam=dict(z=(1., 1.06)))
def _(k):
    """close: a flame like a birthday candle on his palm; he tries harder and it stays a candle."""
    s = math.sin(k.t * 9) * .006 * seg(k.u, 1.0, 1.3)
    trainer(k, dict(emo="focused" if k.u < 1.9 else "smile", reach={"r": (.235, -.62+s), "l": (-.13, -.36)}, look=(.6, .15)), {})


@CH.shot("thanks", AR, 900, 888, 2.32, "medium", cam=dict(z=(1., 1.06)))
def _(k):
    """'thank you', hand on his heart, with a little bow. Again."""
    q = math.sin(math.pi * seg(k.u % 1.05, .15, .85))
    trainer(k, dict(emo="happy", mouth=.55 * abs(math.sin(k.t * 9)) * (q > .1), lean=.10 * q, look=(.8, 0.), reach={"r": (.235, -.62), "l": (.03, -.56)}),
            dict(emo="neutral", look=(-.7, .1)))


@CH.shot("annoyed", AR, 1168, 885, 3.5, "medium", cam=dict(z=(1., 1.10)))
def _(k):
    """Ben rolls his eyes. (He is smiling a bit.)"""
    q = seg(k.u, .12, .45)
    trainer(k, dict(emo="happy", lean=.06, reach={"r": (.235, -.62), "l": (.03, -.56)}),
            dict(emo="neutral" if k.u < .8 else "smile", look=(lerp(-.7, .55, q), lerp(.1, -.95, q)), face_roll=.09 * q))


# ------------------------------------------------------------------ n3 locker, June
@CH.shot("locker", HK, 1660, 840, 1.55, "wide", near=False, cam=dict(z=(1.15, 1.), x=(40, -20)))
def _(k):
    """a locker with a brass plate for the kit; Omar polishes it, ears shining."""
    x, y = XY(k.st, 1.62, 5.0)
    s = math.sin(k.t * 7)

    def cloth(r):
        hx, hy = r["hands"]["r"]
        KT.rrect(k.c, hx - 14, hy - 16, 32, 28, 8, "fff4d0", KT.INK, 2)
        M._hand(k.c, "OMAR", r, "r")
    P(k, "OMAR", "idle", x, y, 1, after=cloth, depth=2000, over=dict(emo="happy", mouth=.4, glow=1., look=(.7, -.2), reach={"r": (.285 + .012 * s, -.72 + .035 * s), "l": (-.13, -.37)}))
    for w, xm, z, d, u0 in (("S8", -.9, 4.6, 1, 0.), ("S2", -2.0, 4.8, 1, 0.)):
        xx, yy = XY(k.st, xm, z)
        walk(k, w, xx, yy, d, t1=1.5 + .3 * (w == "S2"), emo="smile", stand_over=dict(emo="smile", look=(.7, -.1)))
    for i in range(4):
        q = (k.t * .7 + i * .25) % 1
        k.post.append(lambda q=q, i=i: F.star(k.c, 1640 + 60 * i, 640 + 50 * (i % 2) + 20 * q, 16 * math.sin(math.pi * q), "ffe9a8"))


JSEAT = "ben_far1"
M.seat_top("JUNE")                                               # measure her sitting height at import: the motion QA must not record that scratch drawing


def ben_seat(k, emo, look=(.8, -.05)):
    """C1's lunch seat; his face turned a little to us so the two heads stay apart."""
    n = len(k.items)
    C2.lunch_ben(k, emo=emo, look=look, d=-1)
    k.items[n:] = [(y, i, lambda f=f: C7.patched(f, k, {"BEN": dict(face_yaw=-.30)})) for y, i, f in k.items[n:]]


def lunch_two(k, june=None, ben=None, tray=True, after=None, rise=0.):
    ben_seat(k, "smile") if ben is None else ben()
    j = dict(emo="smile", look=(.7, .05), face_yaw=.30); j.update(june or {})
    if rise > 0:                                                 # still on the way down to the bench: hips up, feet planted
        j0 = dict(j)
        j = lambda p: dict(p, **dict(j0, root_y=p.get("root_y", 0.) - .10 * rise, lean=.10 * math.sin(math.pi * rise)))
        j_emo = j0["emo"]
    else:
        j_emo = j["emo"]
    seat = RS.seat(k.st,JSEAT)
    h = KT.H("JUNE",seat["ppm"]/PPM)
    def seated():
        x = seat["x"] + .07*h - .30*seat["ppm"]
        KT.MQ.seat(k.c,x-.2*h,x+.2*h,seat["y"])
        p = M.B.sit(k.t,1,"JUNE",emo=j_emo,hands={"r":(.25,-.415),"l":(.16,-.41)})
        p.update(j(p) if callable(j) else j)
        r = KT.act(k,"JUNE",x,seat["y"]+M.seat_top("JUNE")*h,p,seat["ppm"]/PPM)
        if after:
            after(r)
    k.at(seat["floor"],seated)


@CH.shot("june", CF, 1610, 850, 2.25, "wide", cam=dict(z=(1.05, 1.), x=(-30, 20)), waive=("SEAT_MISSING",))   # .3 s on the way down to the bench
def _(k):
    """June walks straight through the circle and sits down right beside him."""
    x, y = C2.ben_floor(k)
    q = RS.seat(k.st, JSEAT)
    t1 = .95
    h = KT.H("JUNE", KT.sc(k, q["floor"]))
    K2.ring(k, x, y, .1 + .5 * math.exp(-4 * abs(k.u - .35)))
    if k.u < t1:
        C2.lunch_ben(k, emo="neutral" if k.u < .5 else "smile", look=(.8, -.1), d=-1)
        walk(k, "JUNE", q["x"] + .07 * h - .30*q["ppm"], q["floor"], 1, t1=t1, to=True, emo="smile")
    else:
        lunch_two(k, rise=1 - ease(seg(k.u, t1, t1 + .32)))
    C2.lunch_kids(k)


@CH.shot("fizz", CF, 1690, 745, 3.9, "medium", cam=dict(z=(1., 1.08)), waive=("ARM_DIR",))      # arm out to the side, away from both faces
def _(k):
    """she waves her fingers for strawberries: two sparks, a sad little puff."""
    t0 = .35
    e = k.u - t0
    up = seg(k.u, 0, .3)
    w = .02 * math.sin(k.t * 12) * (e < .5)

    def spark(r):
        hx, hy = r["hands"]["l"]
        if 0 < e < .45:
            F.berries(k.c, hx, hy - 8, k.t, 46 * (1 - e / .45))
        KT.fizzle(k, hx, hy - 14, 20, e - .35, "ff9ac0", .8, 9)
        if .35 < e < 1.2:
            F.smoke(k.c, hx, hy - 12, k.t, 34, (e - .35) / .85)
    lunch_two(k, dict(emo="focused" if e < .45 else "neutral", look=(-.5, .1), face_yaw=0., reach={"l": (lerp(-.22, -.37, up), lerp(-.38, -.51, up) + w), "r": (.22, -.415)}), after=spark)


@CH.shot("shrug", CF, 1695, 765, 3.2, "medium", cam=dict(z=(1., 1.06)), waive=("ARM_DIR",))     # a shrug: both hands out
def _(k):
    """she shrugs, laughs, and steals a piece of his lunch."""
    q = math.sin(math.pi * seg(k.u, .1, .8))
    lower = ease(seg(k.u,0,.48))
    lunch_two(k, dict(emo="happy", mouth=.4, look=(.7, 0.), shrug=.03 * q, face_roll=.07 * q, reach={"r": (.24, lerp(-.415, -.50, q)), "l": (lerp(-.37,-.115,lower)-.07*math.sin(math.pi*lower),lerp(-.51,-.22,lower))}),
              ben=lambda: ben_seat(k, "happy", (.8, 0.)))


# ------------------------------------------------------------------ n4 the shoebox
def on_sofa(k, who, seat, over):
    q = C6.sofa_edge(LV, seat)
    s = q["ppm"] / PPM
    h = K.height(who, s)
    fl = S.cam(LV).zy(3.53)

    def paint():
        KT.MQ.seat(k.c, q["x"] - .3 * h, q["x"] + .3 * h, q["y"])
        p = M.pose("sad_sofa", k.t, 1, who)
        C6.floor_pose(p,h,q["y"],M.B.SOFA_SEAT(who),fl)
        p.update(_cape=False, face_roll=0., band=None); p.update(over(q["x"], fl, s, p) if callable(over) else over)
        r = KT.act(k, who, q["x"], fl, p, s)
        if who == "ROSIE":
            k.rigs["_h"] = r
    k.at(q["floor"], paint)
    return q, h


@CH.shot("puts", LV, 1130, 900, 1.75, "full", cam=dict(z=(1., 1.14), y=(0, 40)))
def _(k):
    """on the sofa, side by side: she holds the cut band over the open box."""
    m = RS.ppm(LV, 1190) * .93
    bx, by = RS.marks(LV)["props"]["shoebox"]
    bx, by = bx - 92, by + 14
    q = ease(seg(k.u, .5, 1.7))
    seats = sorted((v[0], n) for n, v in RS.marks(LV)["seats"].items())
    near = min(seats, key=lambda v: abs(v[0] - bx))
    other = min((v for v in seats if v[1] != near[1]), key=lambda v: abs(v[0] - near[0]))
    tgt = lerp((bx + .05 * m, by - .72 * m), (bx + .10 * m, by - .42 * m), q)

    def rosie(x, fl, s, p):
        p.update(emo="smile", look=(clamp((bx - x) / 200, -1, 1) * .5, .8), lean=.02)
        lab = "l" if bx < x else "r"
        p.setdefault("reach", {"l": (-.12, -.36), "r": (.12, -.36)})
        r = M.reach_to(p, "ROSIE", x, fl, s, **{lab: tgt})
        return r

    def hand(lab):
        r = k.rigs.get("_h")
        if r:
            hx, hy = r["hands"][lab]
            F.band(k.c, hx + 12, hy + 4, k.t, m * 1.15, True)
            M._hand(k.c, "ROSIE", r, lab)
        k.rigs.pop("_h", None)
    on_sofa(k, "ROSIE", near[1], rosie)
    k.at(1499, lambda: hand("l" if bx < near[0] else "r"))
    on_sofa(k, "BEN", other[1], dict(emo="smile", look=(clamp((bx - other[0]) / 200, -1, 1) * .6, .6)))
    k.at(1500, lambda: F.shoebox(k.c, bx, by, m, True, False))


@CH.shot("kept", LV, 1200, 760, 1.12, "cu", cam=dict(z=(1., 1.16)), insert=True)
def _(k):
    """the band goes down beside the tiny SORRY cast and stops blinking."""
    c = k.c
    KT.halo(c, 1200, 700, 640, 420, "ffd9a0", .30)
    s, x, y = 1750, 1200, 1010
    # The close insert still rests on the coffee table after both hands leave.
    c.save()
    c.move_to(295, 634)
    for pt in ((2105, 634), (2540, 1440), (-140, 1440)):
        c.line_to(*pt)
    c.close_path()
    c.set_source_rgb(*I.C("d7a574")); c.fill_preserve()
    c.set_source_rgb(*I.C("a17150")); c.set_line_width(7); c.stroke()
    KT.rrect(c, x-344, y-84, 702, 103, 22, "b57e58", "b57e58", 1)
    c.restore()
    q = ease(seg(k.u, 0., .42))
    F.shoebox(c, x, y, s, True, q >= 1)
    tx, ty = x + .12 * s, y - .12 * s
    out = ease(seg(k.u, .55, 1.1))
    if q < 1:
        px, py = lerp((tx + 60, ty - 330), (tx, ty), q)
        c.save(); c.translate(px, py); c.rotate(-1.42 * q); F.band(c, 0, 0, 0., s * .55, True); c.restore()
    hx, hy = lerp(lerp((tx + 130, ty - 300), (tx + 55, ty - 40), q), (tx + 760, ty - 570), out)
    K2.arm(c, hx, hy, -.62, 64, ln=11, sleeve="f07fb4", skin="f1c7a3", rim="a83a72")
    c.save(); c.translate(x - .205 * s - 620*out, y - .055 * s + 350*out)
    K2.arm(c, 0, 0, math.pi - .55, 64, ln=11, sleeve="f07fb4", skin="f1c7a3", rim="a83a72"); c.restore()
    for i in range(9):
        w = (k.t * .10 + i * .618) % 1
        F.dot(c, 820 + (i * 97) % 760, 940 - 520 * w, 2.6, "fff0cc", .7 * math.sin(math.pi * w))


# ------------------------------------------------------------------ n5 on purpose
STAND = (2.15, 6.0)                                              # Ben beside his table; she comes from the left


def spot(k):
    x, y = XY(k.st, *STAND)
    return x, y, RS.ppm(k.st, y)


def lunch_tray(k):
    """Match the c02 tray even after Ben leaves the bench."""
    q = RS.seat(k.st,C2.BEN_SEAT)
    m = q["ppm"]
    x,y = q["x"]-.30*m, RS.marks(k.st)["tops"]["table_ben"][2]-8
    def paint():
        KT.rrect(k.c,x-.26*m,y-.05*m,.52*m,.05*m,3,"e8573f",KT.INK,2)
        KT.rrect(k.c,x-.18*m,y-.17*m,.20*m,.12*m,3,"f0cf94",KT.INK,2)
        KT.rrect(k.c,x+.10*m,y-.21*m,.09*m,.16*m,2,"f7f1e2",KT.INK,2)
    k.at(1010,paint)


def friends(k, look=-.7, mood="happy"):
    """June and Omar at his table."""
    lunch_tray(k)
    sit(k, "JUNE", "ben_far2", -1, emo=mood, hands={"l": (-.25, -.415), "r": (-.16, -.41)}, over=dict(look=(look, -.05), mouth=.4))
    sit(k, "OMAR", "ben_far3", -1, emo=mood, hands={"l": (-.25, -.415), "r": (-.16, -.41)}, over=dict(look=(look, -.05), mouth=.3, glow=0.))


def hall(k):
    C2.lunch_kids(k)


def finale(k, t, over=None, extra=None):
    x, y, m = spot(k)

    def after(r):
        if extra:
            extra(r)
    C7.pair_at(k, "finale", x, y, m, t, -1, over=over, after=after,
               clearance=.65, arm_in_front=False)
    return x, y, m


@CH.shot("lunch", CF, 1200, 800, 1.0, "wide", cam=dict(z=(1.0, 1.12), x=(-60, 90), curve="ease"), air=True, waive=("HEAD_EDGE", "ARM_DIR", "LOOKALIKE",))   # flies in; cruise pose; the c02 lunch crowd at its tables
def _(k):
    """the c02 lunch picture, camera and all; but he is not alone, and something pink comes over the tables."""
    x, y = C2.ben_floor(k)
    lunch_two(k, dict(mouth=.3*abs(math.sin(k.t*4)) if k.u<1.3 else .1), ben=lambda: ben_seat(k, "smile" if k.u<1.3 else "shock", (.8,-.1 if k.u<1.3 else -.5)))
    sit(k, "OMAR", "ben_far3", -1, emo="happy", hands={"l": (-.25, -.415), "r": (-.16, -.41)}, over=dict(look=(-.7, 0), glow=0.))
    K2.ring(k, x, y, .1)
    hall(k)
    u = k.u - .35
    m = 150
    rx = -160 + 520 * u + 40 * u * u
    ry = 465 + 22 * math.sin(k.t * 2)
    if u > 0:
        k.at(1040, lambda: F.trail(k.c, [(rx - (18 - i) * 34, ry - 40 + 26 * math.sin(((rx - (18 - i) * 34)) / 150)) for i in range(19)], k.t, m))
        k.at(1041, lambda: KT.mv(k, "cruise", "ROSIE", rx, ry + 60, 1, m / PPM, over=dict(emo="happy", mouth=.5)))


def t_of(k):
    """clock of the catch: real until she lets go at 'stops', stretched through 'on purpose', real again from 'catch'."""
    a, b, c_ = 3.70, 4.95, cue(k)
    lu = k.lu
    if lu < a:
        return max(0., .75 - (a - lu) * .62)
    if lu < b:
        return lerp(.75, .86, (lu - a) / (b - a))
    if lu < c_ - .12:
        return lerp(.86, 1.10, (lu - b) / (c_ - .12 - b))
    return 1.10 + (lu - c_ + .12)


def cue(k):
    return KT.cue(k, "catch", .85)


def glow_of(k, r, m, on):
    hx, hy, R = r["ROSIE"]["head"]
    aura(k, hx - .1 * m, hy + .45 * m, 1.35 * m, on)


@CH.shot("stops", CF, 1360, 752, 1.55, "wide", cam=dict(z=(1.08, 1.)), air=True, waive=("HEAD_EDGE",))             # she flies into the picture
def _(k):
    """exactly at the edge she lets go: the glow goes out, her choice."""
    t = t_of(k)
    x, y, m = spot(k)
    e = since(k, "stops", .5) - .0
    K2.ring(k, x, y, .15 + .85 * math.exp(-3 * abs(e)))
    on = 1. if t < .75 else max(0., 1 - e / .25)
    friends(k)
    hall(k)
    pre = max(0., 2.75 - k.lu)
    k.at(y - 1, lambda: glow_of(k, dict(ROSIE=k.rigs["_r"]), m, on) if k.rigs.get("_r") else None)

    def extra(r):
        k.rigs.pop("_r", None)
        hx, hy, R = r["ROSIE"]["head"]
        if t < .75:
            pts = [(hx - (15 - i) * .24 * m, hy + .30 * m - (15 - i) * 3) for i in range(16)]
            k.mid.insert(0, lambda: None)
        KT.pulse(k, hx - .2 * m, hy + .3 * m, .55 * m, e, "ff8ac0", .9)
        KT.fizzle(k, hx - .2 * m, hy + .3 * m, .5 * m, e, "ffafd0", 1.1, 14)
    if t < .75:                                                  # the trail lies on the straight line she flies
        v = (3. - M.HUG_DX) / (M.FIN_CATCH - M.FIN_CUT)
        rx = x - (M.HUG_DX + v * (M.FIN_CATCH - t)) * m
        k.at(y - 2, lambda: (aura(k, rx, y - 2.10 * m, 1.35 * m, .8),
                             F.trail(k.c, [(rx - .55 * m - (15 - i) * .26 * m, y - 2.07 * m + 5 * math.sin(i * .6 + k.t * 4)) for i in range(16)], k.t, m)))
    finale(k, t, {"BEN": dict(emo="shock" if e < 1. else "happy")}, extra)


@CH.shot("purpose", CF, 1330, 660, 2.06, "medium", cam=dict(z=(1., 1.08), x=(22, 24), curve="lin"), air=True)
def _(k):
    """slow motion: no glow, no power, a grin; she lets herself fall toward him."""
    x, y, m = spot(k)
    friends(k)
    hall(k)
    K2.ring(k, x, y, .3)
    wink = 1. if .45 < k.u < .72 else 0.
    finale(k, t_of(k), {"ROSIE": dict(emo="happy", mouth=.7), "BEN": dict(emo="happy" if k.u > .5 else "shock")})


@CH.shot("catch", CF, 1500, 750, 2.0, "full", cam=dict(z=(1., 1.12)), hits=[(.12, .6, "none")], air=True)
def _(k):
    """he catches her: a step of swing, feet planted."""
    t = t_of(k)
    x, y, m = spot(k)
    K2.ring(k, x, y, .2)
    friends(k)
    hall(k)
    finale(k, min(t, 2.55))
    e = t - M.FIN_CATCH
    for i in range(10):
        a = i * TAU / 10
        q = eout(clamp(e / .7))
        if 0 < e < .8:
            k.post.append(lambda a=a, q=q: F.star(k.c, x - .2 * m + math.cos(a) * 190 * q, y - 1.1 * m + math.sin(a) * 170 * q, 16 * (1 - q), "ffd0e4"))


def hold(k, amp=1.):
    """the soft hold: she hangs in his arms, a slow sway."""
    return 2.30 + .10 * math.sin(k.t * 1.6) * amp


@CH.shot("heavy", CF, 1535, 800, 2.45, "medium", dlg=True, cam=dict(z=(1., 1.03)), air=True)
def _(k):
    from filmkit import core
    core._BUBBLE_REF["c08_r1_01"] = (1,360,-180)
    friends(k)
    hall(k)
    def cheek(r):
        # Give filmkit a dialogue anchor just above the hair between the faces.
        x, y, radius = r["ROSIE"]["head"]
        k.rigs["ROSIE"] = dict(r["ROSIE"], head=(x-.075*radius, y-.14*radius, radius))
    finale(k, hold(k), {"ROSIE": dict(emo="happy"), "BEN": dict(emo="smile", mouth=0.)}, cheek)


# ------------------------------------------------------------------ n6 in the air
@CH.shot("hug", CF, 1488, 775, 3.0, "medium", cam=dict(z=(1., 1.12)), air=True)
def _(k):
    """ten years: eyes closed, both of them."""
    friends(k)
    finale(k, hold(k), {"ROSIE": dict(emo="happy", mouth=.1), "BEN": dict(emo="happy", mouth=.1)})
    x, y, m = spot(k)
    KT.halo(k.c, x - .1 * m, y - 1. * m, 1.6 * m, 1.3 * m, "ffe0b0", .35)
    for i in range(8):
        q = (k.t * .22 + i * .618) % 1
        k.post.append(lambda q=q, i=i: F.dot(k.c, x - 230 + 460 * ((i * .37) % 1), y - 40 - 330 * q, 4, "fff0cc", .7 * math.sin(math.pi * q)))


@CH.shot("air", CF, 1500, 815, 2.1, "full", cam=dict(z=(1.10, 1.), y=(20, 0)), air=True)
def _(k):
    """her shoes hang half a metre over the floor; no power at all is holding her."""
    x, y, m = spot(k)
    K2.ring(k, x, y, .15)
    friends(k)
    hall(k)
    finale(k, hold(k), {"ROSIE": dict(emo="happy", mouth=.2), "BEN": dict(emo="happy", mouth=.1)})


@CH.shot("down", CF, 1500, 815, 2.2, "full", cam=dict(z=(1., 1.05)), air=True)
def _(k):
    """about one second: his arms give up; she lands on her feet and both laugh."""
    x, y, m = spot(k)
    K2.ring(k, x, y, .15)
    friends(k)
    hall(k)
    t0 = max(.15, cue_u(k, "second", .82) - .30)
    t = 2.45 if k.u < t0 else 2.45 + min(k.u - t0, 1.6)
    sh = .01 * math.sin(k.t * 40) * seg(k.u, .0, t0) * (k.u < t0)
    finale(k, t, {"BEN": lambda p: dict(emo="shock" if k.u < t0 + .2 else "happy", mouth=.35, lean=p.get("lean", 0.) + sh), "ROSIE": dict(emo="happy", mouth=.5)})


# ------------------------------------------------------------------ n7 the question
@CH.shot("question", CF, 1300, 830, 1.38, "wide", cam=dict(z=(1.18, .80), x=(60, -120), y=(30, -40), curve="ease"), waive=("HEAD_EDGE", "LOOKALIKE",))      # the pull-back reveals them; the c02 lunch crowd
def _(k):
    """the same room as the first lunch: the circle on the floor, heroes round its edge, and inside it the people who stayed."""
    lunch_tray(k)
    x, y, m = spot(k)
    K2.ring(k, x, y, .25 + .15 * math.sin(k.t * 2))
    hall(k)
    sit(k, "OMAR", "ben_far3", -1, emo="happy", hands={"l": (-.25, -.415), "r": (-.16, -.41)}, over=dict(look=(-.7, -.05), mouth=.3, glow=0.))
    sit(k, "JUNE", "ben_far2", -1, emo="happy", hands={"l": (-.25, -.415), "r": (-.16, -.41)}, over=dict(look=(-.6, 0), mouth=.3))
    q = ease(seg(k.u, .5, 1.1))
    P(k, "ROSIE", "idle", x - .42 * m, y - 4, 1, over=dict(emo="happy", mouth=.25, look=(lerp(.8, .1, q), 0.), reach={"r": (.19, -.60), "l": (-.12, -.37)}))
    P(k, "BEN", "idle", x, y, -1, over=dict(emo="smile", look=(lerp(-.8, 0., q), 0.), face_yaw=lerp(-.5, -.05, q)))
    for i, (w, xm, z, d) in enumerate((("PIP", -1.25, 6.6, 1), ("S3", -1.6, 5.3, 1), ("BLAZE", -1.3, 7.7, 1), ("ICE", -2.6, 6.1, 1), ("GOATG", -.75, 8.9, 1))):
        xx, yy = XY(k.st, xm, z)
        P(k, w, "idle", xx, yy, d, over=dict(emo=("smile", "neutral", "smile", "smile", "happy")[i], look=(.7, .1)))


CH.line("n1", ["board", "flip", "door", "sign"], [("it", .40, -.1), ("it's", .565, -.05), ("safety", .85, -.5)])
CH.line("n2", ["train", "candle", "thanks", "annoyed"], [("his", .31, -.05), ("he", .61, -.05), ("it's", .85, -.1)], 1.1)
CH.line("n3", ["locker", "june", "fizz", "shrug"], [("june", .37, -.05), ("her", .62, -.05), ("she", .82, -.05)])
CH.line("n4", ["puts", "kept"], [("next", .72, -.45)])
CH.line("n5", ["lunch", "stops", "purpose", "catch"], [("three", .37, -.05), ("on", .68, -.05), ("you", .84, -.05)])
CH.line("r1", ["heavy"])
CH.line("n6", ["hug", "air", "down"], [("you", .35, -.05), ("for", .725, -.05)])
CH.line("n7", ["question"])
CUTS, ACT, AIR, INSERTS, WAIVE = CH.cuts, CH.acts, CH.air, CH.inserts, CH.waive
move = CH.move
