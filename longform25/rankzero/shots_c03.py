"""c03 AT FIRST AMAZING (rzC1): Omar's kit and duck, June, three secret saves (Pip, ice lab, vending machine), Omar's excuses,
the glitch counter, Dr. Vale and the first beep.
Continuity: kit = backpack until Tuesday (stage 0), backpack + tall_ladder from Wednesday. Pip's windows stay broken on
Monday only. June, Pip, the ice girl, the twins and Vale enter here. Omar carries the kit in every save."""
import math

import cairo

import rz_kit as KT
import rz_fx as F
import rz_moves as M
import rz_cast as K
import rz_sets as RS
import rz_core as RC
import sets as S
import is_action as AX
from rz_kit import B, P, A, walk, sit, seg, lerp, eout, ease, clamp, cue, cue_u, since, FR, XY

HW, CR, LAB, GYM, AC, CD = "hallway", "cape_room+withcapes+withcart", "chem_lab", "gym", "academy", "cape_door"
AIR = set()
WAIVE = {"HEAD_EDGE": {"c03_nobody_knows"}, "EDGE_CUT": {"c03_nobody_knows"},    # Ben walks out of the frame on purpose
         "ELBOW": {"c03_big_sneeze"},                      # the sneeze throws the arm back
         "SLIDE_NO_STEPS": {"c03_vale_door", "c03_twins_up"},                               # scanner arms on walk legs: the checker looks for the walk move
         "FACE_COVER": {"c03_twins_between", "c03_twins_drop"}}         # Ben passes behind the twins' arms
INSERTS = {"c03_kit_open", "c03_excuses", "c03_count", "c03_needle"}
NO_NEAR = set(INSERTS)

CUTS = [
    ("c03_n0a", [B(HW, 1330, 850, 1.7, "c03_kit_in", "wide"),
                 B(CR, 1200, 675, .9, "c03_kit_open", "wide"),
                 B(HW, *FR(HW, 1.2, 3.6, 1.36, "medium"), "c03_duck", "medium")], [("plasters", .3, -.12), ("the", .68, -.1, 2)]),
    ("c03_n0b", [B(CR, 1180, 840, 1.5, "c03_june", "wide"),
                 B(CR, 1130, 800, 1.9, "c03_berries", "wide"),
                 B(CR, 1330, 850, 1.6, "c03_thanks", "wide")], [("she", .28, -.1), ("she", .62, -.1, 1)]),
    ("c03_n1", [B(HW, 1200, 800, 1.45, "c03_bounce", "wide")], []),
    ("c03_n2", [B(HW, 860, 790, 1.35, "c03_monday", "wide"),
                B(HW, *FR(HW, -1.7, 3.7, 1.15, "medium"), "c03_sniffle", "medium"),
                B(HW, 800, 700, 1.15, "c03_big_sneeze", "wide"),
                B(HW, 900, 790, 1.3, "c03_walk_past", "wide"),
                B(HW, *FR(HW, -1.7, 3.7, 1.15, "medium"), "c03_tiny_sneeze", "medium")], [("has", .14, -.35), ("his", .26, -.05), ("you", .56, -.1), ("his", .75, -.1, 1)]),
    ("c03_o1", [B(HW, 1080, 810, 1.6, "c03_allergies", "wide", True)], []),
    ("c03_n3", [B(HW, *FR(HW, -1.4, 3.4, 1.36, "medium", k=.86), "c03_phew", "medium"),
                B(HW, 1200, 675, .82, "c03_excuses", "wide")], [("he'll", .5, -.15)]),
    ("c03_n4", [B(LAB, 1200, 730, 1.05, "c03_ice_grow", "wide"),
                B(LAB, 1200, 820, 1.45, "c03_ice_pencil", "wide"),
                B(LAB, 1170, 840, 1.6, "c03_ice_stop", "wide")], [("you", .42, -.1), ("the", .75, -.1)]),
    ("c03_o2", [B(LAB, 1190, 840, 1.45, "c03_flare", "wide", True)], []),
    ("c03_n5", [B(HW, 1230, 800, 1.35, "c03_ladder", "wide"),
                B(HW, 1490, 760, 1.9, "c03_wont_say", "medium")], [("he", .66, -.1)]),
    ("c03_n6", [B(GYM, 1200, 660, 1.75, "c03_twins_up", "wide"),
                B(GYM, 1200, 690, 2.0, "c03_twins_between", "wide"),
                B(GYM, 1230, 690, 1.95, "c03_twins_drop", "wide"),
                B(GYM, 1200, 730, 1.54, "c03_chocolate", "wide")], [("you", .4, -.1), ("suddenly", .56, -.1), ("free", .78, -.1)]),
    ("c03_n7", [B(GYM, 1200, 750, 2.2, "c03_nobody_hurt", "wide"),
                B(GYM, 1300, 740, 1.6, "c03_nobody_knows", "wide"),
                B(HW, *FR(HW, .2, 3.4, 1.4, "medium"), "c03_useful", "medium")], [("nobody", .24, -.1, 1), ("you've", .44, -.05)]),
    ("c03_n8", [B(HW, 1500, 680, 1.12, "c03_notices", "wide"),
                B(HW, 1823, 411, 2.6, "c03_count", "wide")], [("fourteen", .5, -.2)]),
    ("c03_n9", [B(AC, 1200, 820, 1.45, "c03_vale_gate", "wide"),
                B(AC, *FR(AC, .3, 4.2, 1.8, "medium"), "c03_vale_close", "medium"),
                B(HW, 1180, 780, 1.4, "c03_vale_scan", "wide")], [("she", .4, -.1), ("her", .66, -.1)]),
    ("c03_v1", [B(HW, 1190, 740, 1.45, "c03_vale_vow", "medium", True)], []),
    ("c03_n10", [B(CD, 1180, 760, 1.2, "c03_vale_door", "wide"),
                 B(CD, 1200, 675, .84, "c03_needle", "wide"),
                 B(CR, 1380, 810, 1.7, "c03_hold", "medium")], [("scanner", .4, -.1), ("you're", .7, -.1)]),
]

KT.CAM.update({
    "c03_kit_in": dict(z=(1., 1.1), curve="lin"),
    "c03_duck": dict(z=(1., 1.14), curve="ease"),
    "c03_june": dict(z=(1., 1.08), curve="lin"),
    "c03_berries": dict(z=(1., 1.1), curve="ease"),
    "c03_bounce": dict(z=(1., 1.06), x=(-60, 200), curve="lin"),
    "c03_sniffle": dict(z=(1., 1.12), curve="lin"),
    "c03_big_sneeze": dict(z=(1.12, 1.), curve="ease"),
    "c03_tiny_sneeze": dict(z=(1., 1.08), curve="lin"),
    "c03_ice_grow": dict(z=(1.15, 1.), curve="ease"),
    "c03_ice_pencil": dict(z=(1., 1.1), curve="lin"),
    "c03_ice_stop": dict(z=(1., 1.12), curve="ease"),
    "c03_ladder": dict(z=(1., 1.05), curve="lin"),
    "c03_twins_up": dict(z=(.92, 1.15), curve="lin"),
    "c03_twins_between": dict(z=(1., 1.08), curve="lin"),
    "c03_nobody_knows": dict(z=(1., 1.08), curve="lin"),
    "c03_useful": dict(z=(.92, 1.0), curve="ease"),
    "c03_notices": dict(z=(1., 1.08), x=(0, 30), y=(0, -20), curve="ease"),
    "c03_count": dict(z=(1., 1.06), curve="lin"),
    "c03_vale_gate": dict(z=(.94, 1.0), curve="ease"),
    "c03_vale_close": dict(z=(.86, .93), curve="ease"),
    "c03_vale_vow": dict(z=(1., 1.12), curve="ease"),
    "c03_vale_door": dict(z=(1., 1.12), curve="lin"),
    "c03_hold": dict(z=(1., 1.18), curve="ease"),
})
AX.HITS.update({"c03_big_sneeze": [(-1.27, .9, "none")], "c03_twins_drop": [(-.62, 1., "none")]})


# ------------------------------------------------------------------ helpers
def own_kit(k, who="OMAR", stage=0):
    """Omar standing with the kit on his back (pose for P(..., 'kit_wear', over=...))."""
    def f(p):
        q = M.B.idle(k.t, 1, who, "smile")
        q.setdefault("ankles", KT.I._rest_ankles(q["motion_yaw"])); q.setdefault("root_y", 0.); q.setdefault("root_x", 0.); q.setdefault("lean", 0.)
        return dict(q, reach=p["reach"], _kit=0, travel=0.)
    return f


def omar_kit(k, xm, z, d=1, stage=0, move="idle", glow=1., over=None, **kw):
    """Omar with his kit standing on the floor beside him; true size."""
    x, y = XY(k.st, xm, z)
    m = RS.ppm(k.st, y)
    kx = x - d * .52 * m
    k.at(y - 3, lambda: F.kit(k.c, kx, y - 4, m * .92, stage))
    P(k, "OMAR", move, x, y, d, over=dict(dict(glow=glow), **(over or {})), **kw)
    return x, y, m


def broken(k, name, age, seed=1):
    """the panes of a hallway window after the blast: jagged glass left in the frame, shards on the floor."""
    c = k.c
    x, y, w, h = RS.marks(k.st)["rects"][name]
    c.save(); c.new_path(); c.move_to(x, y + h); c.line_to(x, y + w / 2); c.arc(x + w / 2, y + w / 2, w / 2 - 2, math.pi, 0); c.line_to(x + w, y + h); c.close_path(); c.clip()
    cx, cy = x + w * .52, y + h * .55
    pts = []
    for i in range(22):
        a = i * KT.TAU / 22
        r = (.30 if i % 2 else .47) * (1 + .22 * math.sin(i * 7 + seed))
        pts.append((cx + math.cos(a) * w * r, cy + math.sin(a) * h * r * .92))
    c.set_fill_rule(1); c.new_path(); c.rectangle(x - 5, y - 5, w + 10, h + 10); c.move_to(*pts[0])      # what is left of the glass: milky, a jagged hole
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path(); K._rgb(c, "eef8ff", .62); c.fill_preserve(); K._rgb(c, "ffffff"); c.set_line_width(6); c.stroke(); c.set_fill_rule(0)
    for i in range(11):
        a = i * KT.TAU / 11 + .15
        K._line(c, [(cx + math.cos(a) * w * .40, cy + math.sin(a) * h * .38), (cx + math.cos(a + .1) * w * .55, cy + math.sin(a + .1) * h * .52), (cx + math.cos(a) * w * .9, cy + math.sin(a) * h * .8)], "ffffff", 3.5, .95)
    c.restore()
    fl = y + h + 190
    for i in range(16):                                          # shards fly out to the yard side, some drop inside
        q = clamp(age / .55)
        a = i * 1.7 + seed
        sx = cx + math.cos(a) * w * (.3 + .75 * q)
        sy = lerp(cy + math.sin(a) * h * .3, fl + 26 * math.sin(i * 5), q * q) - 90 * math.sin(math.pi * q)
        s = 13 + 7 * math.sin(i * 3)
        r = a + 6 * q
        k.at(fl - 40, lambda sx=sx, sy=sy, s=s, r=r: K._poly(c, [(sx + s * math.cos(r + b), sy + s * .6 * math.sin(r + b)) for b in (0, 2.2, 3.9)], "d8f0ff", "7fa8c8", 1.6))


def paper_bits(k, x, y, d, u, n=9):
    for i in range(n):
        q = clamp(u * 1.3 - i * .04)
        if 0 < q < 1:
            px, py = x + d * (80 + 620 * q) + 30 * math.sin(i * 3), y - 80 * math.sin(i * 2) - 160 * math.sin(math.pi * q) + 260 * q * q
            k.post.append(lambda px=px, py=py, i=i, q=q: (k.c.save(), k.c.translate(px, py), k.c.rotate(i + 7 * q), k.c.rectangle(-15, -20, 30, 40), K._rgb(k.c, "ffffff"), k.c.fill_preserve(), K._rgb(k.c, "6a5f8a"), k.c.set_line_width(1.6), k.c.stroke(), k.c.restore()))


# ------------------------------------------------------------------ the kit, the duck
def kit_in(k):
    """Omar marches in with the red backpack kit and pats it."""
    x, y = XY(k.st, -.9, 4.3)
    walk(k, "OMAR", x, y, 1, gait="kit_wear", t1=1.35, stand="kit_wear", stand_over=own_kit(k), over=dict(glow=1.))
    for w, xm, z, d in (("S5", 2.0, 5.1, -1), ("S9", 2.7, 5.2, -1)):
        xx, yy = XY(k.st, xm, z)
        P(k, w, "idle", xx, yy, d, over=dict(emo="smile", look=(-.8, .1)))


def kit_open(k):
    """insert: the open kit from above on the laundry table: plasters / fire extinguisher / rubber duck pop up on their words."""
    c = k.c
    RC.grad(c, 0, 0, 2400, 1350, "efe6fb", "cbbde8")
    KT.rrect(c, -20, 960, 2440, 420, 0, "b98d5e"); KT.rrect(c, -20, 960, 2440, 36, 0, "d9b384", KT.INK, 4)
    KT.I.ell(c, 1200, 1070, 640, 46); K._rgb(c, "3a2418", .25); c.fill()
    KT.rrect(c, 640, 560, 1120, 500, 60, "9e2342", KT.INK, 9)      # the case, lid behind
    c.save(); KT.rrect(c, 660, 250, 1080, 340, 50, "d63b44", KT.INK, 9); KT.rrect(c, 710, 295, 980, 270, 34, "7d1a30", KT.INK, 5); c.restore()
    KT.rrect(c, 700, 575, 1000, 90, 20, "4a1020", KT.INK, 5)
    a, b, d_ = (eout(seg(since(k, w), -.12, .22)) for w in ("plasters", "fire", "rubber"))
    pop = lambda v: v * (1 + .18 * math.sin(math.pi * v))

    def lift(v):
        return lerp(760, 560, pop(v))
    # plasters: a fan of three
    if a > 0:
        for j in range(3):
            c.save(); c.translate(880, lift(a) - 70); c.rotate((j - 1) * .5); c.translate(0, -60)
            KT.rrect(c, -34, -150, 68, 300, 34, "f7be91", KT.INK, 6); KT.rrect(c, -32, -45, 64, 90, 6, "ffe9d0", "b98a62", 4)
            for m in range(6):
                KT.I.ell(c, -12 + 24 * (m % 2), -105 + (m // 2) * 28 + (120 if m > 3 else 0), 4, 4); K._rgb(c, "a8754c"); c.fill()
            c.restore()
    if b > 0:
        y = lift(b)
        KT.rrect(c, 1125, y - 270, 150, 400, 54, "e23b3b", KT.INK, 8); KT.rrect(c, 1175, y - 330, 50, 70, 8, "3b3b46", KT.INK, 6)
        K._line(c, [(1150, y - 335), (1275, y - 365)], KT.INK, 24); K._line(c, [(1175, y - 300), (1090, y - 280), (1080, y - 130)], KT.INK, 20)
        K._poly(c, [(1062, y - 140), (1098, y - 140), (1110, y - 70), (1050, y - 70)], "3b3b46", KT.INK, 5)
        KT.rrect(c, 1135, y - 150, 130, 90, 8, "ffffff", KT.INK, 5); KT.text(c, "FIRE", 1200, y - 105, 46, "c8323c")
        K._line(c, [(1150, y - 220), (1150, y - 170)], "ff9b8b", 12)
    if d_ > 0:
        duck(c, 1520, lift(d_) - 20, 1.5, 0 if d_ < 1 else .05 * math.sin(k.t * 9))
    KT.rrect(c, 640, 660, 1120, 400, 50, "ec4646", KT.INK, 9)
    KT.rrect(c, 690, 700, 1020, 40, 18, "ff8a78", None, a=.6)
    KT.rrect(c, 900, 770, 600, 190, 26, "bc2434", KT.INK, 6)
    KT.text(c, "EMERGENCY KIT", 1200, 865, 74, "ffffff", maxw=540)
    for x, v in ((880, a), (1200, b), (1520, d_)):
        if 0 < v < 1:
            for j in range(7):
                q = math.pi + math.pi * j / 6
                K._line(c, [(x + 190 * math.cos(q), 480 + 190 * math.sin(q)), (x + (190 + 70 * v) * math.cos(q), 480 + (190 + 70 * v) * math.sin(q))], "ffd76a", 10, 1 - v)


def duck(c, x, y, s, a=0., squash=0.):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s * (1 + .5 * squash), s * (1 - squash))
    KT.I.ell(c, 0, 20, 92, 58); K._rgb(c, "ffd23a"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(5); c.stroke()
    K._poly(c, [(72, 6), (118, -28), (96, 30)], "ffd23a", KT.INK, 5)
    KT.I.ell(c, -48, -50, 50, 48); K._rgb(c, "ffd23a"); c.fill_preserve(); K._rgb(c, KT.INK); c.stroke()
    KT.I.ell(c, -104, -42, 26, 12); K._rgb(c, "ff7a29"); c.fill_preserve(); K._rgb(c, KT.INK); c.stroke()
    KT.I.ell(c, -62, -62, 7, 9); K._rgb(c, KT.INK); c.fill()
    KT.I.ell(c, 14, 18, 42, 24); K._rgb(c, "f2b21c"); c.fill_preserve(); K._rgb(c, KT.INK); c.stroke()
    c.restore()


def duck_hold(k):
    """Omar holds the duck in both hands, very seriously; one squeeze."""
    x, y = XY(k.st, 1.2, 3.6)
    u = since(k, "morale")
    sq = .28 * math.exp(-((u - .1) / .10) ** 2)
    p = M._base(1, .45, emo="focused" if u < .1 else "confident", look=(.1, .55 if u < .25 else 0.), glow=1., reach={"r": (.20, -.53), "l": (-.02, -.53)}, face_roll=.05 * eout(seg(u, 0, .3)))

    def held(r):
        (lx, ly), (rx, ry), h = r["hands"]["l"], r["hands"]["r"], r["h"]
        duck(k.c, (lx + rx) / 2 + .01 * h, (ly + ry) / 2 - .055 * h, h * .00105, 0, sq)
        M._hand(k.c, "OMAR", r, "l"); M._hand(k.c, "OMAR", r, "r")
        if sq > .05:
            for s_ in (-1, 1):
                for j in range(3):
                    a = -.5 * math.pi + s_ * (.7 + .35 * j)
                    cx, cy = (lx + rx) / 2, (ly + ry) / 2 - .07 * h
                    K._line(k.c, [(cx + .15 * h * math.cos(a), cy + .13 * h * math.sin(a)), (cx + .20 * h * math.cos(a), cy + .18 * h * math.sin(a))], KT.INK, .008 * h)
    A(k, "OMAR", p, x, y, after=held)


# ------------------------------------------------------------------ June
def june(k):
    """June at the pile of clean capes in the laundry; she turns to us and waves shyly. Ben folds at the other side."""
    x, y = XY(k.st, -.75, 4.5)
    P(k, "JUNE", "wave" if k.u < 1.5 else "idle", x, y, 1, over=dict(emo="happy", brow="up"))
    pile(k, x + 170, y)
    bx, by = XY(k.st, 1.9, 4.7)
    P(k, "BEN", "fold_cape", bx, by, -1, over=dict(emo="smile", look=(-.8, .1)))


def pile(k, x, y, n=6):
    """the folded capes on a small trolley table, waist high."""
    m = RS.ppm(k.st, y)

    def f():
        c = k.c
        KT.I.ell(c, x, y + 2, .36 * m, .05 * m); K._rgb(c, "3a2a5a", .22); c.fill()
        for s_ in (-1, 1):
            K._line(c, [(x + s_ * .24 * m, y - .02 * m), (x + s_ * .24 * m, y - .60 * m)], "8a7fb0", .035 * m)
        KT.rrect(c, x - .32 * m, y - .64 * m, .64 * m, .06 * m, 4, "f4eee2", KT.INK, 3)
        F.capes(c, x, y - .64 * m, m, n)
    k.at(y + 1, f)


def berries(k):
    """she moves her hand over the capes: pink puffs and strawberries of smell rise from them (Ben is out of reach)."""
    x, y = XY(k.st, -.75, 4.5)
    m = RS.ppm(k.st, y)
    P(k, "JUNE", "strawberry", x, y, 1, over=dict(emo="happy", mouth=.3))
    pile(k, x + 170, y)
    c = k.c

    def smell():
        for i in range(12):
            q = (k.t * .42 + i * .618) % 1
            X, Y = x + 170 + (60 + 40 * q) * math.sin(i * 2.4 + 2 * q), y - .95 * m - 1.0 * m * q
            al = math.sin(math.pi * q) * eout(seg(k.u, .1, .5))
            KT.halo(c, X, Y, 60 + 50 * q, 60 + 50 * q, "ff9ac0", .55 * al)
            if i % 2 == 0:
                strawberry(c, X, Y, 24, .4 * math.sin(i + k.t * 2), al)
    k.post.append(smell)


def strawberry(c, x, y, r, a=0., al=1.):
    c.save(); c.translate(x, y); c.rotate(a)
    c.new_path(); c.move_to(0, r * 1.15); c.curve_to(-r * 1.3, r * .1, -r * .9, -r * .8, 0, -r * .6); c.curve_to(r * .9, -r * .8, r * 1.3, r * .1, 0, r * 1.15)
    K._rgb(c, "f0405e", al); c.fill_preserve(); K._rgb(c, "8a1430", al); c.set_line_width(2.4); c.stroke()
    for i in range(5):
        KT.I.ell(c, (i - 2) * r * .28, r * (.05 + .28 * (i % 2)), r * .07, r * .11); K._rgb(c, "ffe9a8", al); c.fill()
    for i in (-1, 0, 1):
        K._line(c, [(0, -r * .6), (i * r * .55, -r * (.95 if i == 0 else .75))], "3f9a4a", r * .24, al)
    c.restore()


def thanks(k):
    """Ben hands June her clean cape; she hugs it and says thank you. Both smile."""
    st = k.st
    y = XY(st, 0, 4.4)[1]
    jx, bx = XY(st, .15, 4.4)[0], XY(st, .95, 4.4)[0]
    q = ease(seg(k.u, .55, 1.05))
    m = RS.ppm(st, y)
    hB = KT.H("BEN", KT.sc(k, y))
    ends = []
    g = lerp(1., 0., ease(seg(k.u, 1.15, 1.6)))
    pb = M._base(-1, .5, emo="smile", look=(-.8, 0), reach={"l": (lerp(-.21, -.30, q) * g - .12 * (1 - g), lerp(-.50, -.56, q) * g - .36 * (1 - g)), "r": (lerp(-.025, -.13, q) * g + .12 * (1 - g), lerp(-.50, -.55, q) * g - .36 * (1 - g))})
    A(k, "BEN", pb, bx, y)
    w = ease(seg(k.u, .8, 1.05)); hug = ease(seg(k.u, 1.15, 1.55))
    pj = M._base(1, .5, emo="happy" if hug > .3 else "smile", look=(.8, 0), mouth=.35 * abs(math.sin(k.t * 7)) * (hug > .2) * (k.u < 2.4), lean=.05 * hug, root_y=.012 * hug * abs(math.sin(k.t * 5)),
                 reach={"r": (lerp(lerp(.125, .28, w), .115, hug), lerp(lerp(-.36, -.55, w), -.53, hug)), "l": (lerp(lerp(-.12, .105, w), -.074, hug), lerp(lerp(-.36, -.52, w), -.48, hug))})

    def cloth(r):
        c = k.c
        rb = k.rigs.get("BEN")
        h = r["h"]
        if k.u < 1.0 and rb:
            (ax, ay), (cx_, cy_) = rb["hands"]["l"], rb["hands"]["r"]
        else:
            (ax, ay), (cx_, cy_) = r["hands"]["l"], r["hands"]["r"]
        X, Y = (ax + cx_) / 2, (ay + cy_) / 2
        # Soft pleats converge on the clasp. Both hands grasp the outer folds.
        c.save(); c.translate(X,Y); c.scale(h,h)
        c.move_to(-.048,-.074)
        c.curve_to(-.08,-.045,-.086,.066,-.142,.163)
        c.curve_to(-.073,.128,-.072,.202,-.017,.177)
        c.curve_to(.051,.146,.061,.235,.143,.236)
        c.curve_to(.084,.103,.111,.04,.042,-.074)
        c.curve_to(.023,-.049,-.028,-.048,-.048,-.074)
        K._rgb(c,"3883c9"); c.fill_preserve(); K._rgb(c,KT.INK); c.set_line_width(.007); c.stroke()
        for dx in (-.068,.027,.092):
            c.move_to(dx*.33,-.038); c.curve_to(dx*.4,.06,dx*.5,.115,dx,.164)
            c.curve_to(dx*.5,.137,dx*.1,.05,dx*.33,-.038)
            K._rgb(c,"20559f"); c.fill()
        c.move_to(-.125,.144); c.curve_to(-.065,.112,-.058,.19,-.014,.16)
        c.curve_to(.052,.132,.077,.218,.133,.217)
        K._rgb(c,"ffd76a"); c.set_line_width(.01); c.stroke()
        for d in (-1,1):
            K._poly(c,[(0,-.055),(.042*d,-.096),(.074*d,-.059),(.047*d,-.014)],"8edbff",KT.INK,.005)
        KT.I.ell(c,0,-.052,.027,.027); K._rgb(c,"ffd358"); c.fill_preserve()
        K._rgb(c,KT.INK); c.set_line_width(.004); c.stroke()
        c.restore()
        F.star(c,X,Y-.052*h,.021*h,"fffbe0")
        for w_, rr in ((("JUNE", r),) if k.u >= 1. else (("BEN", rb),)):
            if rr:
                M._hand(c, w_, rr, "l"); M._hand(c, w_, rr, "r")
    A(k, "JUNE", pj, jx, y + 2, after=cloth)
    pile(k, XY(st, -.75, 4.5)[0] + 170, XY(st, 0, 4.5)[1])
    if k.u > 1.2:
        k.post.append(lambda: KT.I.bubble(k.c, "Thank you!", 2, jx - 150, y - 1.62 * m, (jx - 30, y - 1.22 * m), (k.u - 1.2) * 30, 30, 300))
    if hug > .4:
        for i in range(3):
            q2 = (k.u - 1.35 - i * .25) / .9
            if 0 < q2 < 1:
                k.post.append(lambda q2=q2, i=i: heart(k.c, jx + 40 * (i - 1), y - 1.45 * m - 80 * q2, 15, 1 - q2))


def heart(c, x, y, r, a=1.):
    c.new_path(); c.move_to(x, y + r); c.curve_to(x - 1.6 * r, y - .1 * r, x - .8 * r, y - 1.2 * r, x, y - .4 * r); c.curve_to(x + .8 * r, y - 1.2 * r, x + 1.6 * r, y - .1 * r, x, y + r)
    K._rgb(c, "ff5a8c", a); c.fill()


def bounce(k):
    """at first it is amazing: Ben walks down the sunny corridor with a spring and a smile, kids wave."""
    x, y = XY(k.st, -1.9, 4.4)
    walk(k, "BEN", x, y, 1, emo="smile", over=dict(brow="up", mouth=.55))
    for i, (w, xm, z, d) in enumerate((("S0", -2.6, 5.3, 1), ("S5", 2.6, 5.3, -1), ("S9", 3.3, 5.2, -1))):
        xx, yy = XY(k.st, xm, z)
        P(k, w, "idle" if i else "wave", xx, yy, d, over=dict(emo="happy", look=(.7 * d, 0)))


# ------------------------------------------------------------------ Monday: Pip
def monday(k):
    """Pip shuffles in with a red nose and a tissue; the others make room."""
    day_tag(k, "MON")
    x, y = XY(k.st, -.3, 4.6)
    walk(k, "PIP", x, y, -1, emo="sad", over=dict(shrug=.015), after=lambda r: KT.halo(k.c, r["head"][0] - .55 * r["head"][2], r["head"][1] + .42 * r["head"][2], .22 * r["head"][2], .16 * r["head"][2], "ff5a5a", .55))
    for i, (w, xm, z, d) in enumerate((("S5", .6, 5.2, -1), ("S6", 1.3, 5.3, -1))):
        xx, yy = XY(k.st, xm, z)
        P(k, w, "idle", xx, yy, d, over=dict(emo="scared", look=(-.8, .1)))


PIP = (-1.7, 4.6)


def day_tag(k, s):
    """small calendar leaf in the corner of the picture on the day word (screen space, drawn last)."""
    TAG["s"], TAG["shot"] = s, k.shot.id


TAG = {"s": None, "shot": None}


def overlay(c, shot, u, t, camera):
    if TAG["shot"] != shot.id or not shot.id.startswith("c03") or shot.action not in ("c03_monday", "c03_ice_grow", "c03_ladder", "c03_twins_up", "c03_vale_gate"):
        return
    q = eout(seg(u, .05, .3))
    x, y = 1650, lerp(-220, 60, q)
    KT.rrect(c, x + 7, y + 9, 200, 190, 14, "1a1238", None, a=.3)
    KT.rrect(c, x, y, 200, 190, 14, "fffaf0", KT.INK, 4); KT.rrect(c, x, y, 200, 62, 14, "d63b44", KT.INK, 4)
    for i in (50, 150):
        K._line(c, [(x + i, y - 12), (x + i, y + 18)], KT.INK, 9)
    KT.text(c, TAG["s"], x + 100, y + 122, 74, "2c2558", maxw=170)


def sniffle(k):
    """Pip with a red nose, a tissue in his hand, building up a sneeze."""
    x, y = XY(k.st, -1.7, 3.7)
    b = math.sin(k.t * 5)
    p = M._base(-1, .4, emo="sad", mouth=.15, look=(-.5, .2), reach={"r": (-.105, -.565 + .008 * b), "l": (-.135, -.36)}, face_roll=.03 * b, shrug=.01 + .006 * b)

    def nose(r):
        hx, hy, R = r["head"]
        h = r["h"]
        lx, ly = r["hands"]["r"]
        q = lambda pts: [(lx + dx * h, ly + dy * h) for dx, dy in pts]              # a hanky hanging out of his fist
        K._poly(k.c, q([(-.035, -.045), (.0, -.065), (.04, -.04), (.055, .05), (.075, .135), (.02, .105), (-.015, .165), (-.05, .11), (-.085, .12), (-.055, .04)]), "ffffff", "7d76a0", 4)
        for u_ in (-.028, .004, .034):
            K._line(k.c, q([(u_ * .6, -.01), (u_ * 1.3, .10)]), "c0b8d8", 3)
        M._hand(k.c, "PIP", r, "r")
        KT.halo(k.c, hx - .55 * R, hy + .42 * R, .22 * R, .16 * R, "ff5a5a", .55)
    A(k, "PIP", p, x, y, after=nose)


def big_sneeze(k):
    """AAH… CHOO: a real gale to the left, two windows burst, a boy is blown back."""
    st = k.st
    x, y = XY(st, -1.3, 4.6)
    t = k.u + .0
    P(k, "PIP", "sneeze", x, y, -1, t=t)
    m = RS.ppm(st, y)
    hit = 1.27
    if t > hit:
        a = t - hit
        broken(k, "window1", a, 3); broken(k, "window2", max(0, a - .08), 5)
        k.post.append(lambda: F.gust(k.c, x - .3 * m, y - .95 * m, k.t, -m * 1.6, min(1, a * 5)) if a < .75 else None)
        paper_bits(k, x - 60, y - 200, -1, a)
    else:
        for i in range(8):                                        # air rushes in
            q = (k.u * 1.6 + i * .13) % 1
            X = x - (1 - q) * 2.2 * m
            k.post.append(lambda X=X, i=i, q=q: K._line(k.c, [(X, y - m * (.75 + .09 * i) + (1 - q) * 30 * (i - 4)), (X + 80 * q + 20, y - m * (.78 + .08 * i) + (1 - q) * 20 * (i - 4))], "ffffff", 4, .7 * q * seg(k.u, .1, .5)))
    for w, xm, z, d in (("S5", .6, 5.2, -1), ("S6", 1.3, 5.3, -1)):
        xx, yy = XY(st, xm, z)
        P(k, w, "surprised" if t > hit else "idle", xx, yy, d, over=None if t > hit else dict(emo="scared", look=(-.7, 0)))


def walk_past(k):
    """you walk right past him: he feels the next one coming …"""
    st = k.st
    broken(k, "window1", 9, 3); broken(k, "window2", 9, 5)
    px, py = XY(st, *PIP)
    P(k, "PIP", "sneeze", px, py, -1, t=min(1.05, k.u * .62), over=dict(emo="scared"))
    for w, xm, z in (("S5", .6, 5.2), ("S6", 1.3, 5.3)):
        xx, yy = XY(st, xm, z)
        P(k, w, "idle", xx, yy, -1, over=dict(emo="scared", look=(-.8, 0)))
    x, y = XY(st, -.45, 4.05)
    xb = walk(k, "BEN", x, y, -1, emo="neutral", over=dict(look=(-.6, .0)))
    KT.ring(k, xb, y, .15 + .6 * math.exp(-4 * abs(since(k, "past"))))


def tiny_sneeze(k):
    """… and it is just a sneeze. He looks at the unbroken world."""
    x, y = XY(k.st, -1.7, 3.7)
    t = k.u + .55
    dip = seg(t,1.18,1.34)*(1-seg(t,1.51,1.94))
    p = M.sneeze(t,-1,"PIP",tiny=True)
    p["reach"]["r"] = (-.145-.065*dip,-.46-.166*dip)
    p.update(root_y=.032*dip, mouth=max(p["mouth"],dip))
    if t>1.75:
        p.update(emo="surprised",look=(-.6,0),brow="up")

    def tissue(r):
        c,h = k.c,r["h"]
        lx,ly = r["hands"]["r"]
        K._poly(c,[(lx+a*h,ly+b*h) for a,b in [(-.06,-.045),(.025,-.095),(.068,-.045),(.042,.03),(.078,.09),(.003,.065),(-.06,.11),(-.04,.015)]],"ffffff","786c92",3)
        K._line(c,[(lx,ly),(lx+.024*h,ly+.052*h)],"c0b8d8",3)
        M._hand(c,"PIP",r,"r")
        u = seg(t,1.26,1.87)
        if 0<u<1:
            hx,hy,R = r["head"]
            X,Y = hx-(.98+1.32*u)*R,hy+(.56+.32*u)*R
            rr = (.09+.22*u)*R
            c.push_group()
            for edge,col in ((.03*R,"716280"),(0,"ffffff")):
                for dx,dy in ((-.62,0),(.25,-.47),(.25,.47),(.86,.12)):
                    KT.I.ell(c,X+dx*rr,Y+dy*rr,rr+edge,.79*rr+edge)
                    K._rgb(c,col); c.fill()
            c.pop_group_to_source(); c.paint_with_alpha(1-seg(u,.57,1))
    A(k,"PIP",p,x,y,after=tissue)


def allergies(k):
    """Omar jumps in between with his kit, arms wide: nothing to see here."""
    st = k.st
    broken(k, "window1", 9, 3); broken(k, "window2", 9, 5)
    px, py = XY(st, *PIP)
    P(k, "PIP", "idle", px, py, 1, over=dict(emo="surprised", look=(.7, 0)))
    w = math.sin(k.t * 8)
    x, y, m = omar_kit(k, -.55, 4.5, 1, move="talk", over=dict(emo="happy", look=(.5, 0), brow="up", fx={"sweat"}))
    for i, (wh, xm, z) in enumerate((("S5", .75, 5.0), ("S6", 1.5, 5.1))):
        xx, yy = XY(st, xm, z)
        P(k, wh, "idle", xx, yy, -1, over=dict(emo=("neutral", "surprised", "neutral")[i], look=(-.8, 0)))


def phew(k):
    """that was close: shoulders drop, a long breath."""
    x, y = XY(k.st, -1.4, 3.4)
    p=M.wave(k.u,1,"OMAR")
    p.update(glow=1.,fx={"sweat"})
    if k.u>1.2:
        p.update(emo="smile",look=(.4,0),fx=set())
    A(k,"OMAR",p,x,y)


def excuses(k):
    """insert: his notebook. 1. ALLERGIES gets its tick; the pencil goes down to a very long empty list."""
    c = k.c
    RC.grad(c, 0, 0, 2400, 1350, "3fae6a", "2a8a50")
    c.save(); c.translate(1160, 690); c.rotate(-.035); c.translate(-1160, -690)
    KT.rrect(c, 665, 75, 1050, 1260, 26, "0d3a20", None, a=.35); KT.rrect(c, 640, 50, 1050, 1260, 26, "fffdf2", KT.INK, 7)
    for i in range(9):
        KT.I.ell(c, 740 + i * 107, 62, 15, 26); K._rgb(c, "c8c2d8"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(4); c.stroke()
    KT.text(c, "EXCUSES", 1165, 190, 116, "2c2558")
    K._line(c, [(900, 262), (1430, 256)], "d63b44", 9)
    word = "ALLERGIES"
    n = int(clamp((k.u + .1) / .62) * len(word) + .001)
    for i in range(8):
        y = 370 + i * 118
        K._line(c, [(720, y + 46), (1620, y + 46)], "bcd0e8", 5)
        KT.text(c, f"{i + 1}.", 740, y, 70, "2f6a9a", "l")
    KT.text(c, word[:n], 850, 370, 82, "1e5a3a", "l")
    tick = clamp((k.u - .60) / .22)
    c.select_font_face(KT.I.FONT if hasattr(KT.I, "FONT") else "Nunito")
    px, py = 850 + 58 * n, 395
    if tick > 0:
        pts = [(1470, 365), (1505, 400), (1590, 300)]
        q = tick * 2
        ln = [pts[0], lerp(pts[0], pts[1], min(1, q))] + ([lerp(pts[1], pts[2], q - 1)] if q > 1 else [])
        K._line(c, ln, "2f9a4a", 20); px, py = ln[-1]
    if k.u > .95:                                                # then he runs down the empty numbers
        q = ease(seg(k.u, .95, min(1.7, k.dur)))
        px, py = lerp(1590, 860, min(1, q * 2)), lerp(300, 1190, q)
    c.restore()
    K._line(c, [(px + 20, py - 30), (px + 330, py - 240)], KT.INK, 50); K._line(c, [(px + 20, py - 30), (px + 330, py - 240)], "ffb52e", 38)
    K._poly(c, [(px, py), (px + 50, py - 14), (px + 22, py - 54)], "f3d9b0", KT.INK, 5)
    hx, hy = px + 190, py - 100
    K._line(c, [(hx + 90, hy + 60), (hx + 2200, hy + 1360)], KT.INK, 236); K._line(c, [(hx + 90, hy + 60), (hx + 2200, hy + 1360)], "2f9a50", 220)
    KT.I.ell(c, hx + 20, hy + 20, 122, 106); K._rgb(c, "8a5a3a"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(8); c.stroke()
    KT.I.ell(c, hx - 40, hy - 40, 56, 44); K._rgb(c, "8a5a3a"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(7); c.stroke()


# ------------------------------------------------------------------ Tuesday: ice
ICE_AT = (1.3, 7.1)


def ice_front(k, r, ben=None, gap=None, br=3.0):
    """ice crystals over the lab floor and benches in depth rows out to r metres from the girl; none within 3 m of ben (metres)."""
    st = k.st
    gx, gz = ICE_AT
    c = k.c
    for z in (8.4, 7.75, 7.15, 6.5, 5.9, 5.3, 4.75, 4.25):
        half = r * r - (z - gz) ** 2 * 1.15
        if half <= 0:
            continue
        half = math.sqrt(half)
        n = int(half * 2 / .30) + 1
        y = XY(st, 0, z)[1]
        m = RS.ppm(st, y)

        def row(z=z, half=half, n=n, y=y, m=m):
            for i in range(n):
                xm = gx - half + (i + .5) * 2 * half / n + .06 * math.sin(i * 9 + z * 5)
                if ben and math.hypot(xm - ben[0], z - ben[1]) < br + .06:
                    continue
                if gap and abs(xm - gap[0]) < 1.0 and z < gap[1]:
                    continue
                if abs(xm) > 5.6 or (abs(xm - gx) < .42 and abs(z - gz) < .5):
                    continue
                e = clamp((r - math.hypot(xm - gx, (z - gz) * 1.07)) / .55)
                h = (.30 + .26 * math.sin(i * 13 + z * 7) ** 2) * m * eout(e)
                if h < 3:
                    continue
                x = XY(st, xm, z)[0]
                w = .20 * m
                ln = .06 * m * math.sin(i * 5 + z)
                K._poly(c, [(x - w * .5, y), (x - w * .35 + ln, y - h * .62), (x + ln, y - h), (x + w * .38 + ln, y - h * .55), (x + w * .5, y)], "7fd8ee", "ffffff", 2.2)
                K._poly(c, [(x - w * .1, y), (x + ln, y - h), (x + w * .38 + ln, y - h * .55), (x + w * .5, y)], "c4f4ff")
        k.at(y + 1, row)
    # frost sheet on the floor under it
    pts = []
    for i in range(72):
        a = i * KT.TAU / 72
        rr = r * (1 + .05 * math.sin(a * 9) + .04 * math.sin(a * 17))
        xm, z = gx + rr * math.cos(a), gz + rr * math.sin(a) / 1.07
        pts.append(XY(st, clamp(xm, -5.8, 5.8), clamp(z, 3.4, 9.0)))
    c.save()
    if ben:
        q = RS.circle_pts(st, *XY(st, *ben), br, 96)
        c.set_fill_rule(1); c.new_path(); c.rectangle(-50, -50, 2500, 1450); c.move_to(*q[0])
        for p in q[1:]:
            c.line_to(*p)
        c.close_path(); c.clip(); c.set_fill_rule(0)
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); K._rgb(c, "c8f2ff", .8); c.fill_preserve(); K._rgb(c, "ffffff", .9); c.set_line_width(5); c.stroke(); c.restore()


def ice_girl(k, emo=None):
    x, y = XY(k.st, *ICE_AT)
    P(k, "ICE", "ice_panic", x, y, -1, over=emo)
    KT.halo(k.c, x, y - 150, 220, 220, "bff2ff", .5)
    return x, y


def frost_walls(k, a):
    c = k.c
    for i in range(84):                                          # crystals like on the floor, growing on the wall over the benches
        x = 450 + i * 18.2 + 7 * math.sin(i * 11)
        h = (46 + 104 * math.sin(i * 1.9) ** 2 * (.5 + .5 * math.sin(i * .31 + 1) ** 2)) * eout(clamp(a * 1.7 - abs(i - 50) * .014))
        y = 742 + 16 * math.sin(i * 7)
        if h > 4:
            ln = 10 * math.sin(i * 5)
            K._poly(c, [(x - 13, y), (x - 9 + ln * .6, y - h * .6), (x + ln, y - h), (x + 10 + ln * .6, y - h * .55), (x + 13, y)], ("7fd8ee", "a8e8f8")[i % 2], "ffffff", 2)
            K._poly(c, [(x - 2, y), (x + ln, y - h), (x + 10 + ln * .6, y - h * .55), (x + 13, y)], "d4f7ff")


def ice_grow(k):
    day_tag(k, "TUE")
    r = .5 + 3.6 * ease(seg(k.u, .1, k.dur))
    frost_walls(k, seg(k.u, .5, 2.2))
    ice_front(k, r)
    ice_girl(k)
    bench_pencil(k)


PENCIL = (-2.05, 4.85)
BEN_ICE = (-1.40, 4.35)


def bench_pencil(k, there=True):
    """the plate's pencil lies too far from him: painted over; the film's own one lies at the bench end until he takes it."""
    c, st = k.c, k.st
    m0, m1 = RS.ppm(st, XY(st, 0, 4.95)[1]), RS.ppm(st, XY(st, 0, PENCIL[1])[1])
    x0, y0 = XY(st, -2.35, 4.95); x1, y1 = XY(st, *PENCIL)
    y0 -= .905 * m0; y1 -= .905 * m1

    def paint():
        K._line(c, [(x0 - 3, y0), (x0 + 43, y0 - 5)], "7b8792", 11)
        if there:
            K._line(c, [(x1, y1), (x1 + 36, y1 - 5)], KT.INK, 9); K._line(c, [(x1, y1), (x1 + 36, y1 - 5)], "ffb52e", 6)
    k.at(XY(st, 0, 4.7)[1], paint)
    return x1 + 18, y1


def ice_pencil(k):
    """Ben strolls in through the ice for his pencil: the ice melts back from his circle as he walks (frost line = circle)."""
    st = k.st
    x1, y = XY(st, *BEN_ICE)
    frost_walls(k, 1.)
    t1 = .95
    got = k.u > t1 + .42
    px, py = bench_pencil(k, not got)
    hB = KT.H("BEN", KT.sc(k, y))
    g, up = ease(seg(k.u, t1, t1 + .38)), ease(seg(k.u, t1 + .46, t1 + .8))
    a, bk = KT.lead(-1)
    hand = lerp(lerp((-.12, -.38), ((px - x1) / hB, (py - y) / hB - .01), g), (-.20, -.61), up)
    xb = walk(k, "BEN", x1, y, -1, t1=t1, to=True, emo="neutral", over=dict(look=(-.6, .3)),
              stand_over=lambda p: dict(look=(-.7, .6), reach=dict(p.get("reach", {}), **{a: hand})), after=(lambda r: pencil(k, r, a)) if got else None)
    bm = S.world(st, xb, y)
    ice_front(k, 4.1, bm, br=lerp(1.0, 3.0, ease(seg(k.u, 0, .55))))       # the ice that was already there melts back to his circle
    KT.ring(k, xb, y, .35)
    ice_girl(k)


def pencil(k, r, lab="r"):
    hx, hy = r["hands"][lab]
    h = r["h"]
    K._line(k.c, [(hx - .01 * h, hy + .03 * h), (hx + .03 * h, hy - .10 * h)], KT.INK, .034 * h); K._line(k.c, [(hx - .01 * h, hy + .03 * h), (hx + .03 * h, hy - .10 * h)], "ffb52e", .024 * h)
    K._line(k.c, [(hx + .031 * h, hy - .105 * h), (hx + .036 * h, hy - .122 * h)], KT.INK, .014 * h)
    M._hand(k.c, "BEN", r, lab)


def ice_stop(k):
    """he picks the pencil up; the ice stands in a perfect arc around him and does not grow any more. The girl stares."""
    st = k.st
    x, y = XY(st, *BEN_ICE)
    frost_walls(k, 1.)
    ice_front(k, 4.1, BEN_ICE)
    bench_pencil(k, False)
    KT.ring(k, x, y, .8 * math.exp(-1.5 * abs(since(k, "stops"))))
    up = ease(seg(k.u, .1, .5))
    p = M.B.idle(k.t, 1, "BEN", "smile" if up > .5 else "neutral")
    p["reach"] = {"r": lerp((.15, -.36), (.19, -.60), up), "l": (-.125, -.36)}
    p["look"] = (.5, -.1 if up > .5 else .4)

    A(k, "BEN", p, x, y, after=lambda r: pencil(k, r))
    gx, gy = XY(st, *ICE_AT)
    q = since(k, "stops")
    P(k, "ICE", "ice_panic" if q < .1 else "surprised", gx, gy, -1, over=None if q < .1 else dict(fx=set()))


def flare(k):
    """Omar pops up in front of the frozen lab with the most confident lie of his life; points at the window."""
    st = k.st
    frost_walls(k, 1.)
    ice_front(k, 4.1, BEN_ICE, gap=(2.1, 5.4))
    bench_pencil(k, False)
    x, y = XY(st, *BEN_ICE)
    P(k, "BEN", "idle", x, y, 1, over=lambda p: dict(emo="surprised" if k.u < 1. else "neutral", look=(.8, 0), reach=dict(p["reach"], r=(.19, -.56))), after=lambda r: pencil(k, r))
    gx, gy = XY(st, *ICE_AT)
    P(k, "ICE", "idle", gx, gy, 1, over=dict(emo="surprised", look=(.6, 0)))
    w = math.sin(k.t * 7)
    omar_kit(k, 1.95, 4.4, -1, move="point", glow=1., over=dict(emo="happy", brow="up", look=(-.5, 0), fx={"sweat"}))


# ------------------------------------------------------------------ Wednesday: the ladder
def tall_ladder(k, x, y, d=1):
    """a real folding ladder strapped to the backpack: it stands out half a metre over his head."""
    h = KT.H("OMAR", KT.sc(k, y))
    c = k.c
    b = .008 * h * math.sin(k.t * 11)
    x0, x1, y0, y1 = x - d * .30 * h, x - d * .16 * h, y - .28 * h + b, y - 1.34 * h + b
    for j in range(9):
        yy = lerp(y0, y1, (j + .5) / 9)
        K._line(c, [(x0, yy), (x1, yy)], KT.INK, .034 * h); K._line(c, [(x0, yy), (x1, yy)], "ffd84a", .020 * h)
    for xx in (x0, x1):
        K._line(c, [(xx, y0), (xx, y1)], KT.INK, .046 * h); K._line(c, [(xx, y0), (xx, y1)], "ffc02a", .030 * h)


    for level in (.36, .695):
        yy = y - level*h + b
        KT.rrect(c, x0-.037*h, yy, .22*h, .043*h, .009*h, "563751", KT.INK, 2)
        KT.rrect(c, x0-.017*h, yy+.008*h, .035*h, .027*h, .005*h, "ffc95e", KT.INK, 1)

def ladder(k):
    """the same backpack, now with a ladder on it: it sticks out, two kids duck."""
    day_tag(k, "WED")
    st = k.st
    x, y = XY(st, -1.7, 4.35)
    xo = walk(k, "OMAR", x, y, 1, gait="kit_wear", stage=0, over=dict(glow=1., emo="focused"))
    k.at(y - 1, lambda: tall_ladder(k, xo, y))
    for w, xm, z, d in (("S0", -.4, 5.55, -1), ("S9", 1.5, 5.6, -1), ("S5", 2.9, 5.3, -1)):
        xx, yy = XY(st, xm, z)
        near = abs(xx - xo) < 170
        P(k, w, "surprised" if near else "idle", xx, yy, -1 if xx > xo else 1, over=dict(root_y=-.0) if near else dict(look=(-.8 if xx > xo else .8, -.2)))


def wont_say(k):
    """Ben looks at the ladder, Omar looks at the ceiling."""
    st = k.st
    x, y = XY(st, .5, 4.35)
    q = ease(seg(k.u, .35, .7))
    k.at(y - 1, lambda: tall_ladder(k, x, y))
    P(k, "OMAR", "kit_wear", x, y, 1, stage=0, over=lambda p: dict(own_kit(k)(p), emo="neutral", look=(lerp(.7, -.5, q), lerp(0, -.8, q)), face_roll=-.05 * q, glow=0., mouth=.12 if q > .8 else 0.))
    bx, by = XY(st, 1.8, 4.35)
    P(k, "BEN", "think" if k.u < 1.1 else "idle", bx, by, -1, over=dict(emo="surprised" if k.u > 1.1 else "neutral", look=(-.9, -.6)))


# ------------------------------------------------------------------ Thursday: the twins
TW = (0., 7.4)


def gym_kids(k, mood="idle", skip=()):
    for i, (w, xm, z, d) in enumerate((("S0", -3.5, 8.8, 1), ("S5", -2.9, 9.4, 1), ("S9", 3.2, 8.9, -1), ("S6", 3.9, 9.3, -1), ("S2", -4.2, 9.2, 1), ("S7", 2.7, 9.6, -1))):
        if w in skip:
            continue
        x, y = XY(k.st, xm, z)
        m = {"idle": "idle", "fear": "surprised", "cheer": "cheer"}[mood]
        P(k, w, m, x, y, d, t=k.t + i * .37, over=dict(emo="scared", look=(.8 * d, -.2)) if mood == "idle" else None)


def twins_up(k):
    """the twins hold one vending machine between them over their heads and pull."""
    day_tag(k, "THU")
    x, y = XY(k.st, *TW)
    pull = .085 * math.sin(k.t * 5.2) + .012 * math.sin(k.t * 23)

    def tug():                                                   # shear about the floor: feet stay, bodies and machine are pulled left and right
        c = k.c
        c.save(); c.transform(cairo.Matrix(1, 0, -pull, 1, pull * y, 0))
        M.pair(c, "twins_lift", x, y, .55, 1, KT.sc(k, y))
        c.restore()
    k.at(y, tug)
    KT.halo(k.c, x, y, 330, 40, "2c2558", .10)
    gym_kids(k)
    for s_ in (-1, 1):                                           # puffs of anger over both heads
        q = (k.t * 1.3 + .25 * s_) % 1
        k.post.append(lambda s_=s_, q=q: [KT.halo(k.c, x + s_ * (205 + 46 * q * j), y - 268 - 40 * q - 12 * j, 20 + 22 * q, 16 + 16 * q, "ffffff", .9 * (1 - q)) for j in (0, 1)])


BEN_Z = 6.6


def twins_between(k):
    """Ben walks through between them, right in front of the machine, and does not even look up."""
    st = k.st
    x, y = XY(st, *TW)
    bx, by = XY(st, -1.15, BEN_Z)
    xb = walk(k, "BEN", bx, by, 1, emo="neutral", over=dict(look=(.6, .1)))
    KT.ring(k, xb, by, .1 + .5 * seg(k.u, .7, 1.2))
    KT.pair(k, "twins_lift", x + 2 * math.sin(k.t * 9), y, .55, 1)
    gym_kids(k)


def twins_drop(k):
    """their strength is gone: strain … it comes down like a meteor behind him."""
    st = k.st
    x, y = XY(st, *TW)
    t0 = cue(k, "heavy", .8) - .02
    t = min(1.0 + (k.lu - t0) + .30, 9.) if k.lu > t0 - .30 else .98
    strain = seg(k.u, .1, .5) if t < 1. else 0.
    bx, by = XY(st, 1.05, BEN_Z)
    xb = walk(k, "BEN", bx, by, 1, t1=k.u - k.lu + t0 + .15, emo="neutral", over=dict(look=(.6, .1)), stand="surprised", stand_over=dict(fx=set()))   # he walks until the crash
    KT.ring(k, xb, by, math.exp(-2.0 * max(0, k.u - .1)))
    KT.pair(k, "twins_lift", x + 5 * strain * math.sin(k.t * 60), y, t, 1, floor_spill=True)
    ti = 1.0 + .47
    if t > ti:
        a = (t - ti) / .6
        if a < 1:
            for j in range(12):
                s_ = -1 if j % 2 else 1
                k.at(y + 2, lambda j=j, s_=s_, a=a: KT.halo(k.c, x + s_ * (150 + 60 * (j // 2) + 200 * a), y - 14 - 50 * a, 70 + 90 * a, 40 + 46 * a, "e8d2b8", .8 * (1 - a)))
    gym_kids(k, "fear" if t > ti else "idle")
    if strain:
        KT.fizzle(k, x - 230, y - 330, 60, k.u, "ffd76a"); KT.fizzle(k, x + 230, y - 330, 60, k.u, "ffd76a")


def spill(k,taken=True):
    x,y = XY(k.st,*TW)
    c,m = k.c,RS.ppm(k.st,y)
    for who,xm,d in (("S7",.69,-1),("S2",-.69,1)):
        xx,yy=XY(k.st,xm*(1.63 if taken else 1),8.2)
        P(k,who,"clap",xx,yy,d,t=k.t+xm,over=dict(emo="happy"))
    def bars():
        for j in range(26):
            if taken and j in (3,7,10,16,21,24): continue
            q = 1 if taken else eout(clamp(k.u * 1.6 - j * .015 + .25))
            sx = x + (j - 12.5) * .145 * m * q
            sy = y + (.12 + .11 * (j % 4) + .055*math.sin(j*5)) * m * q
            c.save(); c.translate(sx, sy); c.rotate(math.sin(j * 7) * .6)
            KT.rrect(c, -.10 * m, -.032 * m, .20 * m, .064 * m, 3, ("713623", "c03a4a", "d9a03a")[j % 3], KT.INK, 2)
            c.restore()
    k.at(y + 3, bars)


def chocolate(k):
    """free chocolate: bars slide out over the floor, everybody runs in and grabs."""
    st = k.st
    x, y = XY(st, *TW)
    KT.pair(k, "twins_lift", x, y, 3.0 + k.u, 1)
    c = k.c
    m = RS.ppm(st, y)

    spill(k,False)
    bx, by = XY(st, 2.81, BEN_Z)
    P(k,"BEN","idle",bx,by,-1,over=dict(emo="smile",look=(-.7,.35)))
    for i, (w, xm, z, d, tx) in enumerate((("S0", -3.6, 6.9, 1, -2.25), ("S9", 3.6, 6.8, -1, 2.2), ("S5", -3.5, 6.2, 1, -1.45), ("S6", 3.6, 6.1, -1, 1.5))):
        x0, yy = XY(st, xm, z)
        x1 = XY(st, tx, z)[0]
        go = abs(x1 - x0) / (KT.RUN_MPS * RS.ppm(st, yy))
        if k.u < go:
            walk(k, w, x0, yy, d, gait="run", emo="happy")
        else:
            up = .5 + .5 * math.sin(k.t * 5 + i)
            p = M._base(d, .4, emo="happy", mouth=.6, look=(.5 * d, -.3), reach={KT.lead(d)[0]: (d * .22, lerp(-.62, -.80, up)), KT.lead(d)[1]: (d * .10, -.50)}, root_y=-.0)

            def bar(r, d=d):
                h = r["h"]
                for lab in "lr":
                    hx, hy = r["hands"][lab]
                    KT.rrect(c, hx - .05 * h, hy - .06 * h, .10 * h, .05 * h, 3, "713623", KT.INK, 2)
                    M._hand(c, w, r, lab)
            A(k, w, p, x1, yy, after=bar)


def nobody_hurt(k):
    """the twins on the floor side by side, sharing a chocolate, laughing. Everybody fine."""
    st = k.st
    x, y = XY(st, *TW)
    c = k.c
    m = RS.ppm(st, y)

    def machine():
        c.save(); c.translate(x - .935 * m, y - 8); c.rotate(math.pi / 2); c.translate(-.47 * m, 0); F.vending(c, 0, 0, m, 0); c.restore()
    k.at(y - 1, machine)
    for i, (w, xm, d) in enumerate((("TWINA", -.42, 1), ("TWINB", .42, -1))):
        xx, yy = XY(st, xm, 6.5)
        b = abs(math.sin(k.t * 4 + i))
        p = M._base(d, .5, emo="happy", mouth=.35 + .4 * b, look=(.7 * d, 0), reach={KT.lead(d)[0]: (d * .20, -.56 - .05 * b), KT.lead(d)[1]: (d * .08, -.50)}, lean=-d * .03 * b)

        def bar(r, w=w):
            hx, hy = r["hands"][KT.lead(d)[0]]
            h = r["h"]
            KT.rrect(c, hx - .045 * h, hy - .065 * h, .09 * h, .05 * h, 3, "713623", KT.INK, 2); M._hand(c, w, r, KT.lead(d)[0])
        A(k, w, p, xx, yy, after=bar)
    for i, (w, xm, z, d) in enumerate((("S5", -1.75, 7.0, 1), ("S6", 1.75, 6.9, -1), ("S0", -2.55, 7.4, 1), ("S9", 2.55, 7.3, -1))):
        xx, yy = XY(st, xm, z)
        P(k, w, "cheer" if i in (0, 3) else "clap", xx, yy, d, t=k.t + i * .4, over=dict(emo="happy"))
    spill(k)


def nobody_knows(k):
    """behind the happy crowd Ben walks out of the gym, unseen; Omar beside the door holds a thumb up."""
    st = k.st
    x, y = XY(st, *TW)
    c = k.c
    m = RS.ppm(st, y)
    k.at(y - 1, lambda: (c.save(), c.translate(x - .935 * m, y - 8), c.rotate(math.pi / 2), c.translate(-.47 * m, 0), F.vending(c, 0, 0, m, 0), c.restore()))
    for i, (w, xm, z, d) in enumerate((("TWINA", -.5, 6.7, 1), ("TWINB", .5, 6.6, -1), ("S5", -1.8, 7.2, 1), ("S6", 1.6, 7.3, -1), ("S0", -2.6, 6.9, 1), ("S9", 2.45, 7.5, -1))):
        xx, yy = XY(st, xm, z)
        P(k, w, "cheer" if i % 2 else "clap", xx, yy, d, t=k.t + i * .31, over=dict(emo="happy"))
    spill(k)
    bx, by = XY(st, 2.81, BEN_Z)
    walk(k, "BEN", bx, by, 1, emo="smile", over=dict(look=(.6, .3)))


def useful(k):
    """hallway, sun through the windows: he stops, looks at his hands, and a big quiet smile comes."""
    x, y = XY(k.st, .2, 3.4)
    q = ease(seg(k.u, .9, 1.7))
    KT.halo(k.c, x - 40, y - 420, 520, 520, "ffe9a8", .55 * q)
    p = M._base(1, .45, emo="neutral" if q < .3 else "smile" if q < .8 else "happy", look=(lerp(.5, .3, q), lerp(.6, -.25, q)), mouth=.35 * seg(q, .8, 1), brow="up" if q > .3 else None,
                reach={"r": lerp((.20, -.60), (.11, -.52), q), "l": (-.125, -.36)}, root_y=.006 * math.sin(k.t * 2), shrug=.012 * q)
    if p["brow"] is None:
        p.pop("brow")
    A(k, "BEN", p, x, y)
    for i in range(14):
        q2 = (k.t * .12 + i * .37) % 1
        k.post.append(lambda i=i, q2=q2: F.dot(k.c, x - 500 + (i * 211) % 1000, y - 100 - 700 * q2, 5, "fff3c8", .7 * math.sin(math.pi * q2) * q))


# ------------------------------------------------------------------ the counter
def glitch_screen(k, n, big=False):
    c = k.c
    x, y, w, h = RS.marks(k.st)["rects"]["screen"]
    KT.rrect(c, x, y, w, h, 4, "2a1440")
    for i in range(12):
        c.rectangle(x, y + i * h / 12, w, 1.6); K._rgb(c, "ff5a4a", .10); c.fill()
    pul = .75 + .25 * math.sin(k.t * 8)
    KT.rrect(c, x, y, w, h * .24, 4, "d63b44", None, a=pul)
    KT.text(c, "POWER GLITCHES", x + w / 2, y + h * .12, h * .15, "ffffff", maxw=w * .9)
    KT.text(c, "THIS WEEK", x + w * .27, y + h * .52, h * .13, "cfc6ea", maxw=w * .42)
    KT.text(c, str(n), x + w * .72, y + h * .56, h * .52, "ffd23a")
    for i in range(14):                                          # one bar per glitch
        on = i < n
        c.rectangle(x + w * (.05 + .064 * i), y + h * .97, w * .042, -h * (.06 + .07 * ((i * 5) % 4) / 3)); K._rgb(c, "ff5a4a" if on else "5a3a7a", 1. if on else .6); c.fill()


def notices(k):
    """students stop under the hallway screen; Ben and Omar at the back look at each other."""
    st = k.st
    glitch_screen(k, 11)
    for i, (w, xm, z) in enumerate((("S0", 1.5, 4.7), ("S5", 2.6, 5.4), ("S9", 3.15, 4.9), ("S7", 3.95, 5.1))):
        x, y = XY(st, xm, z)
        p = M.B.point(k.t, 1, w, high=True) if i == 1 else M.B.idle(k.t + i, 1 if i % 2 else -1, w)
        if i == 2:                                                # she turns to her neighbour
            P(k, w, "talk", x, y, 1, over=dict(emo="surprised"))
            continue
        A(k, w, dict(p, mouth=0, root_y=.008 * math.sin(k.t * 3 + i * 2)), x, y, view="back")
    x, y = XY(st, .35, 4.4)
    P(k, "BEN", "idle", x, y, 1, over=dict(emo="smile" if k.u < .8 else "shock", look=(.7, -.7)))
    ox, oy = XY(st, -.75, 4.35)
    k.at(oy - 1, lambda: tall_ladder(k, ox, oy))
    P(k, "OMAR", "kit_wear", ox, oy, 1, stage=0, over=lambda p: dict(own_kit(k)(p), emo="neutral" if k.u < 1. else "shock", look=(.7, -.7), glow=0.))


def count(k):
    n = int(lerp(11, 14.99, seg(since(k, "fourteen"), -.05, .9)))
    glitch_screen(k, min(14, n), True)


# ------------------------------------------------------------------ Dr. Vale
def grip(p, d=1):
    """both hands on the scanner: the second one holds its body behind the dial."""
    a, bk = KT.lead(d)
    q = dict(p["reach"])
    q[bk] = (q[a][0] - d * .075, q[a][1] - .030)
    return q


def vale_gate(k):
    """Friday: a tall woman in a white coat walks through the gate straight at us; kids step aside."""
    day_tag(k, "FRI")
    st = k.st
    q = seg(k.u, 0, k.dur)
    z = lerp(11.5, 7.6, q)
    x, y = XY(st, .15, z)
    step = math.sin(k.t * KT.TAU * 1.05)
    p = M._base(1, .12, emo="focused", look=(0, 0), root_y=.012 * abs(step), lean=.012 * step, reach={"r": (.13, -.50 + .010 * step), "l": (-.02, -.485 + .010 * step)}, _scan=dict(needle=.2, beep=0, up=0.))
    rest = KT.I._rest_ankles(p["motion_yaw"])
    p["ankles"] = {"l": (rest["l"][0], -M.SOLE - .055 * max(0, step)), "r": (rest["r"][0], -M.SOLE - .055 * max(0, -step))}
    P(k, "VALE", "scanner", x, y, 1, aim=0., over=p)
    for i, (w, xm, zz, d) in enumerate((("S0", -1.7, 9.3, 1), ("S5", -2.4, 8.2, 1), ("S9", 1.9, 9.0, -1), ("S6", 2.6, 8.0, -1))):
        xx, yy = XY(st, xm, zz)
        P(k, w, "idle", xx, yy, d, t=k.t + i, over=dict(emo=("neutral", "surprised", "scared", "neutral")[i], look=(.8 * d, -.2)))


def vale_close(k):
    """she raises the scanner that looks like a big hair dryer."""
    x, y = XY(k.st, .3, 4.2)
    q = ease(seg(k.u, .4, .9))
    P(k, "VALE", "scanner", x, y, 1, aim=q, over=lambda p: dict(reach=grip(p), emo="focused" if k.u < 1.2 else "confident"))


def vale_scan(k):
    """hallway: she sweeps; the needle jumps at the goat girl, at Pip; Ben far behind behind Omar's kit is not reached yet."""
    st = k.st
    x, y = XY(st, -1.5, 4.5)
    b = since(k, "beeps")
    P(k, "VALE", "scanner", x, y, 1, aim=1., beep=1. if b > 0 else 0., needle=clamp(.3 + .55 * eout(seg(b, 0, .2)) + .03 * math.sin(k.t * 40)), over=lambda p: dict(reach=grip(p)))
    for i, (w, xm, z) in enumerate((("GOATG", .75, 4.9), ("PIP", 1.6, 4.6), ("S7", 2.4, 5.1))):
        xx, yy = XY(st, xm, z)
        P(k, w, "surprised" if b > .05 + .25 * i and i < 2 else "idle", xx, yy, -1, over=dict(emo="scared", look=(-.8, 0)))


def vale_vow(k):
    """'There's a hole in this school. I will find it.' to the principal's wall of kids; the kids shrink."""
    st = k.st
    x, y = XY(st, -.75, 4.3)
    q = ease(seg(k.u, 1.5, 1.9))
    P(k, "VALE", "scanner", x, y, 1, aim=0., over=lambda p: dict(reach=grip(p), emo="focused" if q < .5 else "confident", look=(.7, 0)))
    for i, (w, xm, z, e) in enumerate((("GOATG", .75, 4.9, "scared"), ("PIP", 1.6, 4.6, "scared"), ("S7", 2.4, 5.1, "neutral"))):
        xx, yy = XY(st, xm, z)
        P(k, w, "idle", xx, yy, -1, over=dict(emo=e, look=(-.8, -.3), root_y=-.006 * q))


def vale_door(k):
    """she walks past the CLASS ZERO door, scanner in her hand; at the door it answers."""
    st = k.st
    x, y = XY(st, -2.1, 3.6)
    x, _ = KT.gait_x(k, "VALE", KT.sc(k, y), x, 1)
    P(k, "VALE", "scanner", x, y, 1, aim=.35, over=lambda p: vale_legs(k, p))


def vale_legs(k, p):
    """scanner in her hands, legs of the walk."""
    w = M.walk(k.t, 1, "VALE")
    return dict({a: w[a] for a in ("ankles", "root_y", "stance", "_vel") if a in w}, look=(.8, .2), reach=grip(p))


def needle(k):
    """insert: the dial. The needle trembles up to NULL; one soft beep ring."""
    c = k.c
    RC.grad(c, 0, 0, 2400, 1350, "f0c84a", "d9a62a")
    for x in (180, 2220):
        for y in (150, 1200):
            KT.I.ell(c, x, y, 46, 46); K._rgb(c, "b98a1c"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(5); c.stroke(); K._line(c, [(x - 26, y - 14), (x + 26, y + 14)], KT.INK, 8)
    cx, cy, R = 1200, 740, 530
    KT.I.ell(c, cx, cy, R + 46, R + 46); K._rgb(c, "3b3b46"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(8); c.stroke()
    KT.I.ell(c, cx, cy, R, R); K._rgb(c, "fffaf0"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(5); c.stroke()
    piv = (cx, cy + 170)
    for i in range(21):
        a = -1.24 + i * .124
        r0, r1 = (440, 520) if i % 5 == 0 else (470, 520)
        K._line(c, [(piv[0] + r0 * math.sin(a), piv[1] - r0 * math.cos(a)), (piv[0] + r1 * math.sin(a), piv[1] - r1 * math.cos(a))], "d63b44" if i >= 16 else "2c2558", 12 if i % 5 == 0 else 7)
    for i in range(12):
        a0, a1 = .74 + i * .041, .74 + (i + 1) * .041
        K._poly(c, [(piv[0] + r * math.sin(a), piv[1] - r * math.cos(a)) for r, a in ((400, a0), (428, a0), (428, a1), (400, a1))], "d63b44")
    b = since(k, "beep", .6)
    u = clamp(.24 + .70 * ease(seg(b, -.45, .05)) + .012 * math.sin(k.t * 45) - .06 * seg(b, .9, 1.6))
    a = (u - .5) * 2.48
    K._line(c, [piv, (piv[0] + 455 * math.sin(a), piv[1] - 455 * math.cos(a))], "8a1420", 22); K._line(c, [piv, (piv[0] + 455 * math.sin(a), piv[1] - 455 * math.cos(a))], "e23b3b", 14)
    KT.I.ell(c, *piv, 44, 44); K._rgb(c, "2c2558"); c.fill()
    KT.text(c, "NULL", cx, cy + 330, 120, "d63b44" if b > 0 else "8a86a0")
    KT.I.ell(c, cx, cy - 610 + 0, 34, 34); K._rgb(c, "ff4a3a" if 0 < b < .35 else "6a2a2a"); c.fill()
    if b > 0:
        for j in range(2):
            q = (b - j * .22) / .9
            if 0 < q < 1:
                KT.I.ell(c, cx, cy, R + 60 + 260 * q, R + 60 + 260 * q); K._rgb(c, "ffffff", .7 * (1 - q)); c.set_line_width(16 * (1 - q) + 2); c.stroke()


def palm(k, r):
    """a flat hand over the mouth: four fingers across the cheek, the wrist below."""
    hx, hy = r["hands"][KT.lead(1)[1]]
    h, c = r["h"], k.c
    skin = K.CAST["BEN"]["skin"]
    for grow, col in ((.007, KT.INK), (0, skin)):
        for i in range(4):
            y = hy - .040 * h + i * .023 * h
            K._line(c, [(hx - .035 * h, y + .010 * h), (hx + (.040 - .006 * abs(i - 1.3)) * h, y)], col, (.022 + 2 * grow) * h)
        KT.I.ell(c, hx - .030 * h, hy + .002 * h, (.036 + grow) * h, (.044 + grow) * h); K._rgb(c, col); c.fill()
    for i in range(3):
        y = hy - .0285 * h + i * .023 * h
        K._line(c, [(hx - .012 * h, y + .004 * h), (hx + .036 * h, y)], "b98a70", .004 * h)


def hold(k):
    """inside, behind the rack: Ben, hand over his mouth, cheeks full; through the door gap Vale's shadow stops … and goes on."""
    st = k.st
    q = RS.stand(st, "hide")
    x, y = q["x"], q["y"]
    P(k, "BEN", "hold_breath", x, y, 1, after=lambda r: palm(k, r))
    c = k.c
    s_ = seg(k.u, 0, k.dur)

    def vale_glass():                                            # her silhouette slides past the pane of the closed door
        X, Y, W, H = 1697, 592, 106, 126
        c.save(); c.rectangle(X, Y, W, H); c.clip()
        q1 = lerp(-70, W * .62, ease(min(1, s_ * 1.6))) if s_ < .72 else lerp(W * .62, W + 90, (s_ - .72) / .28)
        hx = X + W - q1                                          # seen from inside she goes the other way: right to left
        KT.I.ell(c, hx, Y + 62, 33, 35); K._rgb(c, "3a2a68", .92); c.fill()
        KT.I.ell(c, hx + 6, Y + 44, 38, 26); K._rgb(c, "3a2a68", .92); c.fill()
        KT.rrect(c, hx - 46, Y + 96, 92, 90, 24, "3a2a68", None, a=.92)
        KT.rrect(c, hx - 90, Y + 92, 54, 20, 8, "3a2a68", None, a=.92)
        c.restore()
    k.mid.append(vale_glass)
    h = KT.H("BEN", KT.sc(k, y))

    def front_capes():                                           # two capes of the rack hang in front of his shoulders
        for sd, col, dk in ((-1, "7a4a8a", "57306a"), (1, "3f9a7a", "2a6e56")):
            w_ = .012 * h * math.sin(k.t * 2 + sd)
            X = x + sd * .185 * h
            K._poly(c, [(X - .055 * h, y - 1.02 * h), (X + .055 * h, y - 1.02 * h), (X + .085 * h + w_, y - .14 * h), (X + w_, y - .115 * h), (X - .085 * h + w_, y - .14 * h)], col, KT.INK, 3)
            for v in (-.03, .025):
                K._line(c, [(X + v * h, y - .96 * h), (X + v * 1.5 * h + w_, y - .17 * h)], dk, 3)
    k.at(y + 1, front_capes)


ACT = {f"c03_{n}": f for n, f in dict(monday=monday,
    kit_in=kit_in, kit_open=kit_open, duck=duck_hold, june=june, berries=berries, thanks=thanks, bounce=bounce, sniffle=sniffle, big_sneeze=big_sneeze, walk_past=walk_past,
    tiny_sneeze=tiny_sneeze, allergies=allergies, phew=phew, excuses=excuses, ice_grow=ice_grow, ice_pencil=ice_pencil, ice_stop=ice_stop, flare=flare, ladder=ladder,
    wont_say=wont_say, twins_up=twins_up, twins_between=twins_between, twins_drop=twins_drop, chocolate=chocolate, nobody_hurt=nobody_hurt, nobody_knows=nobody_knows, useful=useful,
    notices=notices, count=count, vale_gate=vale_gate, vale_close=vale_close, vale_scan=vale_scan, vale_vow=vale_vow, vale_door=vale_door, needle=needle, hold=hold).items()}
