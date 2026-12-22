"""c02 SETUP (rzC1): Heroville and its powers, the ranking, Class Zero, Blaze's cape, the 3 m rule, lunch alone, Omar's tape,
Rosie the flier, the dinner question, THE FLASHBACK (hug, fall, SORRY cast), nine days.
Continuity: kit = backpack (stage 0). June, Pip, Vale, the ice girl and the twins' names are not introduced yet."""
import math

import rz_kit as KT
import rz_fx as F
import rz_moves as M
import rz_cast as K
import rz_sets as RS
import rz_core as RC
import sets as S
import is_action as AX
from rz_kit import B, P, A, walk, sit, seg, lerp, eout, ease, clamp, cue, cue_u, since, FR, XY

AC, CY, MH, HB = "academy", "courtyard", "main_hall", "main_hall+board"
HW, CR, CD, CF = "hallway", "cape_room+withcapes+withcart", "cape_door", "cafeteria"
HD, FL, HH = "home_dinner:night", "flashback", "home_hall:night"

FOOT = "HEROVILLE ACADEMY  -  411 STUDENTS"
AIR = {"c02_sky_kids", "c02_flying_fire", "c02_flier_drop", "c02_rosie_loop", "c02_rosie_star", "c02_rosie_hi", "c02_little_float",
       "c02_little_hug", "c02_little_fall"}
WAIVE = {"ELBOW": {"c02_omar_knows"},                                                   # finger on his lips
         "POP": {"c02_goat_poof", "c02_goat_girl"},                                     # she turns into the goat / back on purpose
         "HEAD_EDGE": {"c02_rosie_star", "c02_dinner_ask"},                                              # flies through the frame
         "ARM_DIR": {"c02_sky_kids", "c02_flying_fire", "c02_rosie_loop", "c02_rosie_star"},   # level flight: trailing arm along the side
         "LOOKALIKE": {"c02_little_float", "c02_little_hug", "c02_little_fall", "c02_write_sorry"}}  # little Ben IS the hero, aged 7
INSERTS = {"c02_cast_close", "c02_calendar", "c02_dinner_ask"}          # no sideways drift
NO_NEAR = {"c02_cast_close", "c02_calendar"}

CUTS = [
    ("c02_n1", [B(AC, 1200, 560, 1.0, "c02_sky_kids", "wide"),
                B(CY, 1130, 930, 1.55, "c02_bus_selfie", "wide"),
                B(CY, 1200, 760, 1.0, "c02_flying_fire", "wide"),
                B(HW, 1330, 840, 1.5, "c02_goat_poof", "wide"),
                B(HW, 1200, 850, 1.35, "c02_goat_gallop", "wide")],
     [("every", .15, -.1), ("flying", .4, -.1), ("one", .68, -.1), ("very", .8, -.05)]),
    ("c02_n2", [B(MH, 1200, 650, 1.0, "c02_board_hall", "wide"),
                B(HB, 1300, 640, 1.12, "c02_board_blaze", "wide"),
                B(HB, 1160, 790, 1.5, "c02_board_ben", "wide")], [("blaze", .4, -.1), ("you", .75, -.1)]),
    ("c02_n3", [B(MH, 1200, 830, 1.75, "c02_scan_gate", "wide"),
                B(CD, 1200, 760, 1.15, "c02_class_zero", "wide"),
                B(CR, 1060, 830, 1.35, "c02_wash_capes", "wide")], [("so", .4, -.1), ("class", .7, -.1)]),
    ("c02_bz1", [B(CR, 1290, 830, 1.35, "c02_cape_throw", "wide", True)], []),
    ("c02_n4", [B(CR, *FR(CR, -.9, 3.1, 1.4, "medium"), "c02_cape_face", "medium"),
                B(CR, *FR(CR, -.75, 2.5, 1.4, "close"), "c02_worse", "medium")], [("the", .55, -.1)]),
    ("c02_n5", [B(HW, 1200, 840, 1.2, "c02_circle", "wide"),
                B(HW, 1640, 800, 1.35, "c02_power_dies", "wide"),
                B(HW, 1235, 750, .95, "c02_flier_drop", "wide"),
                B(HW, 1500, 880, 1.7, "c02_goat_girl", "wide")], [("loses", .27, -.1), ("fliers", .5, -.15), ("the", .8, -.1)]),
    ("c02_n6", [B(CF, 1330, 730, 1.3, "c02_lunch_alone", "wide"),
                B(CF, 1430, 840, 1.45, "c02_lunch_ring", "wide")], [("exactly", .5, -.1)]),
    ("c02_n7", [B(CF, 1480, 800, 1.6, "c02_omar_comes", "wide"),
                B(CF, *FR(CF, -.6, 4.7, 1.36, "close"), "c02_lobes_glow", "medium"),
                B(CF, 1545, 785, 2.3, "c02_lobes_dark", "wide"),
                B(CF, 1530, 800, 1.95, "c02_omar_knows", "wide")], [("his", .2, -.1), ("next", .52, -.1), ("he's", .75, -.1)]),
    ("c02_o1", [B(CF, 1500, 810, 2.0, "c02_tape", "wide", True)], []),
    ("c02_n10", [B(CY, 1130, 620, .95, "c02_rosie_loop", "wide"),
                 B(CY, 1210, 560, 1.7, "c02_rosie_hi", "wide"),
                 B(CY, 860, 820, 1.15, "c02_rosie_star", "wide")], [("your", .25, -.1), ("the", .55, -.1)]),
    ("c02_r1", [B(HD, 1620, 850, 1.6, "c02_dinner_ask", "wide", True)], []),
    ("c02_b1", [B(HD, 520, 920, 2.3, "c02_dinner_no", "medium", True)], []),
    ("c02_r2", [B(HD, 1570, 850, 1.78, "c02_dinner_selfish", "medium", True)], []),
    ("c02_n11", [B(HD, 455, 850, 3.4, "c02_dinner_down", "medium"),
                 B(FL, 1330, 760, 1.35, "c02_little_float", "wide"),
                 B(FL, 1080, 826, 1.5, "c02_little_hug", "wide"),
                 B(FL, 1090, 900, 1.85, "c02_little_fall", "wide")], [("at", .3, -.1), ("and", .53, .15), ("she", .78, -.05, )]),
    ("c02_n12", [B(FL, 1200, 675, 1.0, "c02_cast_close", "wide"),
                 B(FL, 1030, 950, 2.9, "c02_write_sorry", "wide"),
                 B(HH, 1130, 800, 1.12, "c02_three_metres", "wide")], [("on", .15, -.1), ("you've", .5, -.1)]),
    ("c02_n13", [B(HH, 1200, 675, .82, "c02_calendar", "wide"),
                 B(HH, 1110, 850, 1.36, "c02_hiding", "wide")], [("she's", .3, -.05)]),
]

KT.CAM.update({
    "c02_sky_kids": dict(z=(1.2, 1.0), y=(-60, 60), curve="ease"),
    "c02_bus_selfie": dict(z=(1., 1.08), curve="lin"),
    "c02_flying_fire": dict(z=(1., 1.06), x=(-70, 70), curve="lin"),
    "c02_goat_gallop": dict(z=(1., 1.04), x=(-120, 260), curve="lin"),
    "c02_board_hall": dict(z=(1., 1.35), y=(0, -80), curve="ease"),
    "c02_board_ben": dict(z=(.9, 1.08), curve="whip"),
    "c02_scan_gate": dict(z=(1., 1.1), curve="lin"),
    "c02_class_zero": dict(z=(1.15, 1.0), y=(-90, 0), curve="ease"),
    "c02_worse": dict(z=(1., 1.16), curve="ease"),
    "c02_circle": dict(z=(1., 1.08), curve="ease"),
    "c02_lunch_alone": dict(z=(1.0, 1.1), x=(-60, 60), curve="ease"),
    "c02_lunch_ring": dict(z=(1.1, 1.0), curve="ease"),
    "c02_lobes_glow": dict(z=(1., 1.12), curve="ease"),
    "c02_rosie_loop": dict(z=(1., 1.05), curve="lin"),
    "c02_rosie_hi": dict(z=(1., 1.08), curve="lin"),
    "c02_dinner_ask": dict(z=(.60, .94), x=(-420, 0), y=(30, 0), curve="ease"),
    "c02_dinner_down": dict(z=(1., 1.1), curve="lin"),
    "c02_little_float": dict(z=(1., 1.08), curve="ease"),
    "c02_little_hug": dict(z=(1., 1.1), curve="ease"),
    "c02_little_fall": dict(z=(1., 1.08), y=(-32, 0), curve="late"),
    "c02_write_sorry": dict(z=(1., 1.10), curve="ease"),
    "c02_cast_close": dict(z=(1., 1.05), curve="ease"),
    "c02_three_metres": dict(z=(1.06, 1.0), curve="ease"),
    "c02_hiding": dict(z=(1., 1.06), curve="ease"),
})
AX.HITS.update({"c02_flier_drop": [(-1.13, .55, "dust")], "c02_cape_throw": [(-1.18, .3, "none")], "c02_goat_poof": [(-1.0, .35, "none")]})


def overlay(c, shot, u, t, camera):
    a = shot.action
    if a.startswith("c02_little") or a in ("c02_write_sorry", "c02_cast_close"):            # memory: warm soft edges
        import cairo
        g = cairo.RadialGradient(960, 540, 480, 960, 540, 1120)
        g.add_color_stop_rgba(0, 1, .93, .78, 0); g.add_color_stop_rgba(.7, 1, .92, .76, .30); g.add_color_stop_rgba(1, 1, .95, .84, .95)
        c.set_source(g); c.paint()
        if a == "c02_little_float" and u < .45:
            c.set_source_rgba(1, .95, .84, 1 - u / .45); c.paint()
    elif a == "c02_dinner_down" and shot.duration - u < .35:
        c.set_source_rgba(1, .95, .84, 1 - (shot.duration - u) / .35); c.paint()
    elif a == "c02_three_metres" and u < .35:
        c.set_source_rgba(1, .95, .84, 1 - u / .35); c.paint()


def fly(k, who, x0, y0, d, v, m, move="cruise", bob=8, trail=False, over=None, depth=5):
    """a flier crossing the sky (m = px per metre there, v = m/s)."""
    x = x0 + d * v * m * k.u
    y = y0 + bob * math.sin(k.t * 2 + x0)
    if -400 < x < 2800:
        if trail:
            F.trail(k.c, [(x - d * (14 - i) * .28 * m, y - .5 * m + bob * math.sin(i * .5)) for i in range(15)], k.t, m)
        k.at(depth, lambda: KT.mv(k, move, who, x, y, d, m / KT.PPM, over=over))
    return x, y


def flame_hand(k, r, lab, size=1., on=1.):
    if on > .03:
        hx, hy = r["hands"][lab]
        KT.halo(k.c, hx, hy - .12 * r["h"], .3 * r["h"] * size, .3 * r["h"] * size, "ff9a3a", .5 * on)
        F.flame(k.c, hx, hy - .01 * r["h"], k.t, .42 * r["h"] * size * on, .1)
        M._hand(k.c, r["who"], r, lab)


# ------------------------------------------------------------------ n1: powers
def sky_kids(k):
    fly(k, "S3", 300, 430, 1, 3.2, 150)
    fly(k, "S9", 2060, 300, -1, 3.0, 115)
    fly(k, "S1", 860, 365, 1, 3.4, 95)
    for i, (w, xm, z, d) in enumerate((("S5", -2.4, 8.2, 1), ("S2", 2.9, 8.6, -1), ("S6", -.6, 13.5, 1), ("S11", .9, 15., -1), ("S10", 3.9, 7.8, -1), ("S7", -3.8, 7.6, 1))):
        x, y = XY(k.st, xm, z)
        walk(k, w, x, y, d, emo="smile")


def bus_selfie(k):
    """the strong kid holds up the front of the school bus, his friend takes the picture; a six-year-old gets her first spark."""
    c, st = k.c, k.st
    gx, gy = XY(st, -2.05, 8.6)
    m = RS.ppm(st, gy)
    H_ = 1.5 * m
    q = S.surface("courtyard+withbus", "bus")
    if q:
        px, py = 1795, 1140                                      # rear wheel: the bus turns about it
        a = .150 + .006 * math.sin(k.t * 3)
        c.save(); c.translate(px, py); c.rotate(a); c.translate(-px, -py)
        c.set_source_surface(q[0], q[1], q[2]); c.paint(); c.restore()
    p = M._base(1, .5, emo="focused", look=(.5, -.5), arms_back=True, root_y=.012 + .004 * math.sin(k.t * 9),
                reach={"r": (.235, -.945), "l": (.10, -.945)}, fx={"sweat"})
    A(k, "TWINA", p, gx, gy)
    sx, sy = XY(st, -3.35, 7.2)
    P(k, "S6", "film_phone", sx, sy, -1, over=dict(emo="happy", mouth=.4))
    if k.u > 1.0 and k.u < 1.15:
        k.post.append(lambda: (c.set_source_rgba(1, 1, 1, .5), c.paint()))
    kx, ky = XY(st, .15, 6.3)                                     # six today: balloon, first sparks
    on = eout(seg(since(k, "six"), -.25, .15))
    ph = dict(M.B.surprised(k.t, 1, "S10", .9) if on > .3 else M.B.idle(k.t, 1, "S10", "smile"))
    ph.update(emo="happy", mouth=.6 * on, look=(.5, -.4), fx=set())

    def spark(r):
        for lab in "lr":
            hx, hy = r["hands"][lab]
            if on > 0:
                KT.halo(c, hx, hy - 12, 80 * on, 80 * on, "ffe27a", .7 * on)
                for j in range(8):
                    a = j * KT.TAU / 8 + k.t * 3
                    F.star(c, hx + 50 * on * math.cos(a), hy - 12 + 50 * on * math.sin(a), 13 * on, "fff0a0")
        bx, by = kx + 150, ky - 330 + 8 * math.sin(k.t * 1.6)
        hx, hy = r["hands"]["r"]
        K._line(c, [(bx, by + 52), (lerp(bx, hx, .6), lerp(by + 52, hy, .5)), (hx, hy)], "8a7f9a", 2.5)
        KT.I.ell(c, bx, by, 48, 58); K._rgb(c, "ef6a9a"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(3); c.stroke()
        KT.text(c, "6", bx, by, 62, "ffffff")
    A(k, "S10", ph, kx, ky, s=.80, after=spark)


def flying_fire(k):
    """Flying. Fire. Super speed. — one courtyard, three powers on their words."""
    c, st = k.c, k.st
    u1, u2, u3 = since(k, "flying"), since(k, "fire"), since(k, "super")
    if u1 > -.2:
        m = 190
        x = 250 + 5.2 * m * (u1 + .2)
        def flier(x=x):
            c.push_group()
            rig = KT.mv(k, "cruise", "S3", x, 560 - 95 * math.sin(x / 420), 1, m / KT.PPM, over=dict(emo="happy", mouth=.6))
            body = c.pop_group()
            ax, ay = min(rig["ankles"].values())
            path = [(ax - j * .26 * m, ay + 95 * (math.sin(x / 420) - math.sin((x - j * .26 * m) / 420))) for j in range(14, -1, -1)]
            for i, (a, b) in enumerate(zip(path, path[1:])):
                for width, col in ((25, "2aabce"), (11, "81f4fc"), (4, "ffffff")):
                    K._line(c, [a, b], col, width * (i + 1) / 14, (i + 1) / 16)
            c.set_source(body); c.paint()
        k.at(5, flier)
    bx, by = XY(st, 1.55, 6.6)
    f = eout(seg(u2, -.08, .18))
    p = M.B.idle(k.t, -1, "BLAZE", "confident")
    if f > 0:
        p["reach"] = {"l": lerp((-.135, -.355), (-.26, -.66), f), "r": p["reach"]["r"]}
        p["look"] = (-.6, -.3)

    def fire(r):
        flame_hand(k, r, "l", 1.25 * (1 + .5 * math.exp(-5 * max(0, u2))), f)
    A(k, "BLAZE", p, bx, by, after=fire)
    if u3 > -.20:                                                 # a blur across the yard, dust and streaks behind it
        x0, y = XY(st, -7.4, 7.6)
        m = RS.ppm(st, y)
        x = x0 + 15. * m * (u3 + .20)
        for j in range(16):
            yy = y - (.12 + .085 * j) * m
            ln = (2.2 + 1.6 * math.sin(j * 5) ** 2) * m
            K._line(c, [(x - ln, yy), (x - .1 * m, yy)], ("fff2c0", "ffd76a", "ffffff")[j % 3], 5, .75)
        for j in range(9):
            q = clamp((u3 + .15 - j * .05) * 1.6)
            if 0 < q < 1:
                KT.halo(c, x0 + 15. * m * j * .05 + .3 * m, y - 8 - 30 * q, 60 + 80 * q, 26 + 30 * q, "ffffff", .6 * (1 - q))
        if x < 2500:
            P(k, "S8", "run", x, y, 1, t=k.t * 2.6, over=dict(emo="happy", mouth=.5))
    for w, xm, z, d in (("S5", -2.9, 9.4, 1), ("S11", -2.2, 9.7, -1), ("S7", 3.6, 9.2, -1)):
        x, y = XY(st, xm, z)
        P(k, w, "idle", x, y, d, over=dict(emo="happy", look=(.6 * d, -.4)))


def goat_poof(k):
    """one girl … turns into a goat (1.0 s: poof)."""
    x, y = XY(k.st, .45, 4.3)
    h = KT.H("GOATG", KT.sc(k, y))
    if k.u < 1.0:
        w = seg(k.u, .45, 1.0)
        P(k, "GOATG", "idle", x, y, 1, over=dict(emo="happy", mouth=.3, root_y=.05 * ease(w), look=(.6, .1)))
    else:
        k.at(y, lambda: K.goat(k.c, x, y, h, k.t, 1, "stand"))
    if .95 < k.u < 1.65:
        def cloud():
            phase = seg(k.u, .95, 1.65)
            radius = h * .52 * min(1., phase * 7) * (1 - ease(seg(phase, .42, 1.)))
            c = k.c
            c.new_path()
            for i in range(12):
                a = math.tau * i / 12 + phase * .3
                c.new_sub_path()
                c.arc(x + radius * .70 * math.cos(a), y - .5*h + radius * .67 * math.sin(a),
                      radius * (.4 + .045 * math.sin(i * 7)), 0, math.tau)
            c.new_sub_path(); c.arc(x, y - .5*h, radius * .76, 0, math.tau)
            K._rgb(c, "fff4df"); c.fill()
        k.post.append(cloud)
    for w, xm, z, d in (("S5", -1.5, 5.2, 1), ("S9", 2.5, 5.2, -1)):
        xx, yy = XY(k.st, xm, z)
        P(k, w, "idle" if k.u < 1.05 else "surprised", xx, yy, d, over=dict(emo="smile") if k.u < 1.05 else None)


def goat_gallop(k):
    """a very fast goat: down the hallway, papers and kids spin."""
    x0, y = XY(k.st, -1.4, 4.2)
    h = KT.H("GOATG", KT.sc(k, y))
    t0 = k.t - k.u
    x = x0 + 1.75 * h * (K.goat_travel(k.t * 1.35, "gallop") - K.goat_travel(t0 * 1.35, "gallop"))
    for j in range(12):
        yy = y - (.10 + .075 * j) * h
        K._line(k.c, [(x - (1.4 + .8 * math.sin(j * 3) ** 2) * h, yy), (x - .5 * h, yy)], "ffffff" if j % 2 else "cfc6ea", 5, .8)
    k.at(y, lambda: K.goat(k.c, x, y, h, k.t * 1.35, 1, "gallop"))
    for w, xm, z in (("S5", -1.5, 5.3), ("S9", 1.2, 5.3), ("S6", 3.3, 5.2)):
        xx, yy = XY(k.st, xm, z)
        P(k, w, "surprised" if x > xx - 1.5 * h else "idle", xx, yy, 1 if x > xx else -1)
    for i in range(7):                                            # papers in the draught
        q = clamp((x - 700 - i * 170) / 900)
        if 0 < q < 1:
            px, py = 720 + i * 180 + 160 * q, y - 60 - 420 * math.sin(math.pi * q * .8)
            k.post.append(lambda px=px, py=py, i=i, q=q: _paper(k.c, px, py, .5 * i + 6 * q))


def _paper(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(1, .55 + .45 * math.sin(a * 2)); c.rectangle(-24, -32, 48, 64)
    K._rgb(c, "ffffff"); c.fill_preserve(); K._rgb(c, "6a5f8a"); c.set_line_width(2); c.stroke()
    for j in range(4):
        K._line(c, [(-15, -18 + j * 12), (15, -18 + j * 12)], "b8b0d0", 2.5)
    c.restore()


# ------------------------------------------------------------------ n2: the board
def board_hall(k):
    """everyone is ranked: the whole hall stands before the board."""
    KT.board(k, footer=FOOT)
    for i, (w, xm, z, bk) in enumerate((("S5", -2.5, 8.6, 1), ("S0", -1.5, 7.7, 1), ("S7", 1.35, 8.2, 1), ("S11", 2.35, 7.5, 1), ("S8", -3.3, 7.3, 1), ("S2", 3.4, 8.4, 1),
                                        ("S10", -.75, 6.4, 1), ("S4", .95, 6.2, 1), ("S9", -2.2, 5.7, 1), ("S1", 2.3, 5.6, 1))):
        x, y = XY(k.st, xm, z)
        p = M.B.idle(k.t + i * .7, 1 if i % 2 else -1, w)
        if i % 4 == 0:                                            # some point at their own name
            p = M.B.point(k.t + i, 1 if xm < 0 else -1, w, high=True); p["mouth"] = 0
        p["root_y"] = p.get("root_y", 0) + .008 * math.sin(k.t * 3 + i * 1.7)
        A(k, w, p, x, y, view="back")
    x, y = XY(k.st, -4.12, 6.6)
    walk(k, "S6", x, y, 1, emo="smile", t1=.48)


def board_blaze(k):
    KT.board(k, hot=0, glow="ff8a2a", footer=FOOT)
    x, y = XY(k.st, 1.15, 3.7)
    f = eout(seg(since(k, "number"), -.1, .2))
    p = M.hands_hips(k.t, -1, "BLAZE")
    p["reach"]["l"] = lerp(p["reach"]["l"], (-.27, -.68), f)
    if f > 0:
        p["elbows"] = {"r": p["elbows"]["r"]}
    A(k, "BLAZE", p, x, y, after=lambda r: flame_hand(k, r, "l", 1.3, f))
    for w, xm, z, d in (("S0", -2.2, 5.4, 1), ("S7", -1.5, 5.0, 1), ("S3", -.8, 5.5, 1)):
        xx, yy = XY(k.st, xm, z)
        P(k, w, "clap", xx, yy, d, t=k.t + xm)


def board_ben(k):
    """the last row burns red; you stand in front of it, small, from behind."""
    KT.board(k, hot=7, glow="e8383a", footer=FOOT)
    x, y = XY(k.st, -.95, 3.3)
    A(k, "BEN", dict(M.B.idle(k.t, 1, "BEN", "neutral"), face_roll=.03 * math.sin(k.t)), x, y, view="back")


# ------------------------------------------------------------------ n3: Class Zero
def scan_gate(k):
    """the Academy scanner: a gate, a green bar runs over you, the screen says NO POWER."""
    c, st = k.c, k.st
    x, y = XY(st, 0, 6.0)
    m = RS.ppm(st, y)
    w, h = 1.05 * m, 2.15 * m
    q = (k.u * .75) % 1 if k.u < 1.33 else 1.
    no = since(k, "no") > -.1
    KT.rrect(c, x - w - .16 * m, y - h - .30 * m, 2 * w + .32 * m, .52 * m, 10, "2c2558", KT.INK, 4)
    KT.text(c, "NO POWER" if no else "SCANNING...", x, y - h - .04 * m, .30 * m, "ff6a5a" if no else "9affc0")

    def post(sx, yy):
        KT.rrect(c, x + sx * w - .13 * m, y - h, .26 * m, h, 8, "f4eee2", KT.INK, 4)
        KT.rrect(c, x + sx * w - .055 * m, y - h * .92, .11 * m, h * .84, 5, "ff6a5a" if no else "7ff0b0", KT.INK, 2)
        KT.rrect(c, x + sx * w - .22 * m, y - .10 * m, .44 * m, .12 * m, 5, "6a55b8", KT.INK, 3)
    k.at(y - 2, lambda: (post(-1, 0), post(1, 0)))
    P(k, "BEN", "idle", x, y, 1, over=dict(emo="neutral" if not no else "sad", look=(.1, -.7 if not no else .5)))

    def beam():
        if not no:
            yy = y - h * (.05 + .85 * abs(2 * q - 1))
            KT.halo(c, x, yy, w, .16 * m, "7ff0b0", .6)
            K._line(c, [(x - w + .13 * m, yy), (x + w - .13 * m, yy)], "c8ffe0", .03 * m)
        else:                                                    # a big red cross on the floor plate
            KT.halo(c, x, y - .02 * m, w, .2 * m, "ff4a3a", .35 + .2 * math.sin(k.t * 12))
    k.mid.append(beam)
    tx, ty = XY(st, 2.0, 6.2)
    P(k, "TEACHER", "idle", tx, ty, -1, over=dict(emo="sad" if no else "neutral", look=(-.7, 0)))
    for i, (wh, xm, z) in enumerate((("S0", -2.1, 6.4), ("S9", -2.9, 6.2), ("S6", -3.7, 6.5))):
        xx, yy = XY(st, xm, z)
        P(k, wh, "idle", xx, yy, 1, t=k.t + i, over=dict(emo="shock" if no else "neutral"))


def class_zero(k):
    """the door says CLASS ZERO; you walk up to it with an armful of capes."""
    x, y = XY(k.st, .15, 3.75)
    walk(k, "BEN", x, y, 1, gait="carry_capes", t1=1.25, to=True, stand="carry_capes", stand_over=lambda p: M.carry_capes(k.t, 1, "BEN", False))


def wash_capes(k):
    """Class Zero washes the capes: machines turning, you carry a pile to the cart."""
    drums(k)
    x, y = XY(k.st, -1.2, 4.2)
    walk(k, "BEN", x, y, 1, gait="carry_capes", over=dict(emo="sad"))


def drums(k):
    """the washing-machine drums turn (plate machines, centres measured on the plate)."""
    c = k.c
    for i, cx in ((3, 957), (4, 1118)):                           # the others stand behind the cart
        cy = 858
        for j, col in enumerate(("c93a52", "e2a72e", "7a4a8a", "3f9a6a")):
            a = k.t * (5 + .4 * i) + j * KT.TAU / 4 + i
            KT.I.ell(c, cx + 15 * math.cos(a), cy + 13 * math.sin(a), 15, 12); K._rgb(c, col, .9); c.fill()


# ------------------------------------------------------------------ Blaze's cape
BEN_C = (-.95, 4.1)


def cape_throw(k):
    """Blaze in the doorway throws his red cape; it lands on your head at 'fold'."""
    st = k.st
    x, y = XY(st, *BEN_C)
    bx, by = XY(st, 2.35, 4.7)
    m = RS.ppm(st, y)
    drums(k)
    from filmkit import core
    core._BUBBLE_REF[k.shot.id] = (-1, -205, -350)
    hit = 1.18
    P(k, "BLAZE", "toss", bx, by, -1, t=min(k.u + .1, 1.35), cape=False, over=dict(emo="confident"), after=(lambda r: in_hand(k, r)) if k.u < .62 else None)
    P(k, "BEN", "fold_cape", x, y, 1, t=min(k.u, .75), over=None if k.u < .75 else dict(emo="shock", fx=set(), look=(.5, -.4)),
      after=(lambda r: draped(k, r, 1.)) if k.u >= hit else None)
    if .62 < k.u < hit:
        q = seg(k.u, .62, hit)
        k.at(by + 60, lambda: flying_cape(k, lerp((bx - .5 * m, by - 1.05 * m), (x + .05 * m, y - 1.42 * m), q)[0], lerp(by - 1.05 * m, y - 1.42 * m, q) - .19 * m * math.sin(math.pi * q), m, q))


def in_hand(k, r):
    hx, hy = r["hands"][KT.lead(-1)[0]]
    h = r["h"]
    w = .02 * h * math.sin(k.t * 9)
    K._poly(k.c, [(hx - .03 * h, hy - .02 * h), (hx + .03 * h, hy - .02 * h), (hx + .10 * h + w, hy + .30 * h), (hx + .04 * h + w, hy + .27 * h), (hx - .02 * h + w, hy + .32 * h), (hx - .10 * h + w, hy + .28 * h)], "c93a52", KT.INK, 3)
    for v in (-.012, .012):
        K._line(k.c, [(hx + v * h, hy + .01 * h), (hx + v * 3 * h + w, hy + .26 * h)], "8f2338", 3)
    M._hand(k.c, "BLAZE", r, KT.lead(-1)[0])


def flying_cape(k, x, y, m, q):
    c = k.c
    top, bot = [], []
    for i in range(17):
        u = i / 16
        wv = .06 * m * math.sin(u * 7 - k.t * 22) * (.3 + u)
        top.append((x + 1.0 * m * u, y - (.20 + .20 * u) * m + wv)); bot.append((x + 1.0 * m * u, y + (.16 + .18 * u) * m + wv * 1.2))
    K._poly(c, top + [(top[-1][0] - m * (.11 * math.sin(math.pi * v) + .04 * math.sin(4 * math.pi * v)),
                     lerp(top[-1][1], bot[-1][1], v)) for v in (j / 16 for j in range(1, 16))] + bot[::-1], "c93a52", KT.INK, 4)
    for v in (.3, .55, .8):
        K._line(c, [lerp(a, b, v) for a, b in zip(top[:-3], bot[:-3])], "8f2338", 3)


def draped(k, r, a):
    """the red cape hanging over his head and shoulders, only the chin and mouth free."""
    c = k.c
    hx, hy, R = r["head"]
    sw = .05 * R * math.sin(k.t * 6) * math.exp(-1.5 * max(0, k.u - 1.2))
    P_ = [(hx - 1.22 * R, hy + 1.75 * R), (hx - 1.34 * R + sw, hy + .5 * R), (hx - 1.12 * R, hy - .75 * R), (hx - .5 * R, hy - 1.32 * R), (hx + .35 * R, hy - 1.34 * R),
          (hx + 1.1 * R, hy - .8 * R), (hx + 1.32 * R + sw, hy + .3 * R), (hx + 1.3 * R + sw, hy + 1.2 * R), (hx + .95 * R, hy + .95 * R), (hx + .7 * R, hy + .30 * R),
          (hx + .1 * R, hy + .42 * R), (hx - .35 * R, hy + .28 * R), (hx - .6 * R, hy + 1.05 * R), (hx - .72 * R, hy + 1.9 * R)]
    c.new_path(); n = len(P_)
    c.move_to(*lerp(P_[-1], P_[0], .5))
    for i in range(n):
        q, b = P_[i], lerp(P_[i], P_[(i + 1) % n], .5)
        c.curve_to(*lerp(c.get_current_point(), q, .66), *lerp(b, q, .66), *b)
    c.close_path(); K._rgb(c, "c93a52"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(.05 * R); c.stroke()
    for dx in (-.7, -.1, .55):
        K._line(c, [(hx + dx * .7 * R, hy - 1.15 * R), (hx + dx * R, hy - .3 * R), (hx + dx * 1.15 * R, hy + .22 * R)], "8f2338", .045 * R)


def cape_face(k):
    """you pull the cape off your head and look at it. The official story."""
    x, y = XY(k.st, -.9, 3.1)
    drums(k)
    off = .75
    if k.u < off:
        P(k, "BEN", "idle", x, y, 1, over=dict(emo="sad"), after=lambda r: draped(k, r, 1))
    else:
        P(k, "BEN", "fold_cape", x, y, 1, t=(k.u - off) * .8, over=dict(emo="sad", look=(.5, .5)))


def worse(k):
    """close: your eyes go to the side, nobody may hear this."""
    x, y = XY(k.st, -.75, 2.5)
    drums(k)
    e = ease(seg(k.u, .35, .8))
    P(k, "BEN", "idle", x, y, 1, over=dict(emo="sad", look=(lerp(.2, -.9, e), .1), face_roll=-.03 * e, fx={"sweat"}, shrug=.01 * e))


# ------------------------------------------------------------------ n5: the 3 m rule
def circle(k):
    """hallway: you walk, the faint circle walks with you; three metres on each side."""
    st = k.st
    x0, y = XY(st, -1.35, 4.5)
    xb = walk(k, "BEN", x0, y, 1, emo="neutral")
    a = eout(seg(since(k, "within"), -.3, .5))
    if a > 0:
        KT.ring(k, xb, y, .5 * a * (1 - .6 * seg(since(k, "metres"), .2, 1)), r=3 * max(.05, a), a=a)
    x, yy = XY(st, 4.6, 4.7)
    walk(k, "S9", x, yy, -1, emo="smile", t1=1.35, stand="surprised", stand_over={})
    x, yy = XY(st, -5.9, 5.1)
    walk(k, "S6", x, yy, -1, emo="smile")


def power_dies(k):
    """a girl plays with a ball of light; your circle reaches her: it is just gone."""
    st = k.st
    x0, y = XY(st, -.1, 4.4)
    xb = walk(k, "BEN", x0, y, 1, emo="neutral")
    gx, gy = XY(st, 3.9, 4.75)
    d3 = KT.dist3(st, (xb, y), (gx, gy))
    # moment the circle touched her (walk speed is steady: solve backwards from the distance now)
    v = KT.H("BEN", KT.sc(k, y)) * .68 * 1.02
    over_ = d3 < 3.
    since_ = max(0., (3. - d3) * RS.ppm(st, y) / v) if over_ else 0
    KT.ring(k, xb, y, math.exp(-2.5 * since_) if over_ else .1)
    a, b = "l", "r"
    p = M.B.surprised(k.t, -1, "S7", 1.) if over_ else M._base(-1, .4, emo="happy", mouth=.4, look=(-.4, .2), reach={"l": (-.26, -.45), "r": (.20, -.45)})

    def light(r):
        if not over_:
            for j in range(3):
                q = k.t * 4 + j * KT.TAU / 3
                X, Y = gx + .34 * r["h"] * math.cos(q) - .1 * r["h"], gy - .80 * r["h"] + .20 * r["h"] * math.sin(q) - .1 * r["h"]
                KT.halo(k.c, X, Y, 60, 60, ("a8ffd8", "ffd76a", "ff9ac8")[j], .8)
                F.star(k.c, X, Y, 26, "ffffff")
    A(k, "S7", p, gx, gy, after=light)
    if over_:
        KT.fizzle(k, gx - 20, gy - 250, 70, since_, "ffd76a")


def flier_drop(k):
    """Fliers drop (she lands on her bottom exactly at the edge). Fire goes out (Blaze's hand flame)."""
    st = k.st
    x, y = XY(st, .15, 4.4)
    th = .15
    KT.ring(k, x, y, max(math.exp(-3 * abs(k.u - th - .1)), math.exp(-3 * abs(since(k, "goes"))) if since(k, "goes") > -.3 else 0))
    P(k, "BEN", "idle", x, y, 1 if since(k, "fire") > -.1 else -1, over=dict(emo="shock" if k.u > .3 else "neutral", look=(-.7, -.6) if k.u < .7 else (.6, 0)))
    fx, fy = XY(st, -2.55, 5.0)
    P(k, "S3", "fall_land", fx, fy, 1, t=max(0., k.u - th), travel=True, depth=fy)
    k.mid.append(lambda: KT.burst(k, fx, fy, 330))
    out = since(k, "goes")
    edge = .15 + math.sqrt(9 - .09)
    by = XY(st, 0, 4.7)[1]
    x1 = XY(st, edge - .12, 4.7)[0]
    tc = k.u - out                                                # he crosses the line on "goes": a step later he stands
    bx, moving = KT.gait_x(k, "BLAZE", KT.sc(k, by), x1, -1, "walk", max(0., tc - .8), tc + .12, True, emo="confident")
    on = 1. if out < 0 else 0.

    def fire(r):
        flame_hand(k, r, "l", 1.2, on)
        if out > 0:
            hx, hy = r["hands"]["l"]
            F.smoke(k.c, hx, hy - 10, k.t, r["h"] * .55, clamp(out / 1.0))

    def pose(p):
        q = dict(emo="confident" if out < .05 else "shock", look=(-.7, .1), mouth=.4 if out > .05 else 0.)
        for lab in ("la",):
            p.pop(lab, None)
        q["reach"] = {"l": (-.26, -.64)} if moving else dict(p.get("reach", {}), l=(-.26, -.64))
        return q
    P(k, "BLAZE", "walk" if moving else "idle", bx, by, -1, over=pose, after=fire)


def goat_girl(k):
    """the goat trots along the lockers, crosses the edge: poof, a confused girl."""
    st = k.st
    bx, by = XY(st, -.75, 4.4)
    ty = XY(st, 0, 4.9)[1]
    h = KT.H("GOATG", KT.sc(k, ty))
    edge = -.75 + math.sqrt(9 - .25)                             # metres where the circle crosses her lane
    th = cue_u(k, "becomes")
    ex = XY(st, edge, 4.9)[0]
    x = ex + h * (K.goat_travel(k.t - k.u + th, "walk") - K.goat_travel(min(k.t, k.t - k.u + th), "walk"))
    age = k.u - th
    KT.ring(k, bx, by, math.exp(-3 * age) if age > 0 else .1)
    P(k, "BEN", "idle", bx, by, 1, over=dict(emo="neutral" if age < 0 else "sad", look=(.8, .2)))
    if age < 0:
        k.at(ty, lambda: K.goat(k.c, x, ty, h, k.t, -1, "walk"))
    else:
        p = M.B.surprised(k.t, -1, "GOATG", 1.) if age < .8 else M.B.idle(k.t, -1, "GOATG", "shock")
        p.update(look=(.5 * math.sin(age * 5), .3), fx=set())
        A(k, "GOATG", p, ex, ty)
    if 0 <= age < .7:
        k.post.append(lambda: K.poof(k.c, ex, ty - .5 * h, h, age / .7))


# ------------------------------------------------------------------ lunch
BEN_SEAT, OMAR_P = "ben_far2", (.35, 7.1)


def lunch_ben(k, emo="sad", look=(.3, .5), d=-1):
    sit(k, "BEN", BEN_SEAT, d, move=None, emo=emo, hands={KT.lead(d)[0]: (d * .25, -.415), KT.lead(d)[1]: (d * .16, -.41)}, over=dict(look=(look[0] * d, look[1])), after=lambda r: None)
    q = RS.seat(k.st, BEN_SEAT)

    def tray():
        m = q["ppm"]
        x, y = q["x"] - .30 * m, RS.marks(k.st)["tops"]["table_ben"][2] - 8
        KT.rrect(k.c, x - .26 * m, y - .05 * m, .52 * m, .05 * m, 3, "e8573f", KT.INK, 2)
        KT.rrect(k.c, x - .18 * m, y - .17 * m, .20 * m, .12 * m, 3, "f0cf94", KT.INK, 2)
        KT.rrect(k.c, x + .10 * m, y - .21 * m, .09 * m, .16 * m, 2, "f7f1e2", KT.INK, 2)
    k.at(1010, tray)


def lunch_kids(k, all_=True):
    for i, (s_, w, d) in enumerate((("a2_far1", "S5", 1), ("a2_far3", "S0", -1), ("a2_near2", "S2", 1), ("b1_far1", "S7", 1), ("b1_far3", "S11", -1), ("b1_near1", "S6", 1),
                                    ("b2_far2", "S9", 1), ("b2_near3", "S1", -1), ("b1_near3", "S10", -1), ("a2_near1", "S8", 1), ("a1_far3", "S4", 1), ("a1_near3", "S3", 1))):
        sit(k, w, s_, d, emo=("happy", "smile", "neutral")[i % 3], hands={KT.lead(d)[0]: (d * .25, -.42 - .06 * abs(math.sin(k.t * 2 + i))), KT.lead(d)[1]: (d * .17, -.41)},
            over=dict(mouth=.5 * abs(math.sin(k.t * 3 + i * 1.3)) if i % 2 else 0.))


def ben_floor(k):
    q = RS.seat(k.st, BEN_SEAT)
    return q["x"], q["floor"]


def lunch_alone(k):
    lunch_kids(k)
    tray_kids(k)
    lunch_ben(k)


TRAYS = (("S4", 176), ("S9", 163), ("S8", 149))


def tray_kids(k, leave=False):
    """kids who eat standing, all of them just outside the line; leave: they stroll off to the left."""
    x, y = ben_floor(k)
    bx, bz = S.world(k.st, x, y)
    for i, (w, a) in enumerate(TRAYS):
        q = math.radians(a)
        xx, yy = XY(k.st, bx + 3.45 * math.cos(q), bz + 3.45 * math.sin(q))
        if leave:
            walk(k, w, xx, yy, -1, emo="neutral")
            continue
        e = .5 + .5 * math.sin(k.t * 4 + i * 1.7)
        p = M._base(1, .5, emo=("neutral", "scared", "neutral")[i], look=(.7, 0), mouth=.35 * e, reach={"r": (.23, lerp(-.52, -.655, e)), "l": (.15, -.50)})

        def food(r, w=w):
            (lx, ly), (rx, ry), h = r["hands"]["l"], r["hands"]["r"], r["h"]
            KT.rrect(k.c, lx - .03 * h, ly - .035 * h, .24 * h, .03 * h, 3, "e8573f", KT.INK, 2)
            KT.rrect(k.c, lx + .10 * h, ly - .09 * h, .06 * h, .055 * h, 2, "f7f1e2", KT.INK, 1.5)
            KT.rrect(k.c, rx - .02 * h, ry - .055 * h, .06 * h, .045 * h, 3, "f0cf94", KT.INK, 1.5)
        A(k, w, p, xx, yy, after=food)


def lunch_ring(k):
    """exactly three metres: the circle, and everybody's tray stays outside it."""
    x, y = ben_floor(k)
    KT.ring(k, x, y, .35 + .5 * math.exp(-1.5 * abs(since(k, "metres"))))
    lunch_ben(k, look=(.8, .1))
    tray_kids(k)
    lunch_kids(k)


def omar_comes(k):
    """Omar walks up with the backpack kit, stops exactly at the edge and grins."""
    x, y = ben_floor(k)
    KT.ring(k, x, y, .1)
    lunch_ben(k, emo="neutral" if k.u < .8 else "smile", look=(.8, -.1))
    ox, oy = XY(k.st, *OMAR_P)
    walk(k, "OMAR", ox, oy, 1, gait="kit_wear", t1=1.15, to=True, stand="kit_wear", stand_over=lambda p: stand_kit(k, 1), props=True)
    lunch_kids(k)
    tray_kids(k, True)


def stand_kit(k, d, glow=1.):
    p = M.B.idle(k.t, d, "OMAR", "smile")
    p["reach"] = {KT.lead(d)[1]: (d * .075, -.555), KT.lead(d)[0]: (d * .20, -.545)}
    p.setdefault("ankles", KT.I._rest_ankles(p["motion_yaw"]))
    for q in ("root_x", "root_y", "lean"):
        p.setdefault(q, 0.)
    p.update(_kit=0, glow=glow, travel=0.)
    return p


def lobes_glow(k):
    """close: his power. Glowing earlobes. He is very proud of them."""
    x, y = XY(k.st, -.6, 4.7)
    g = .35 + .65 * eout(seg(since(k, "glowing"), -.15, .25))
    p = M.B.idle(k.t, 1, "OMAR", "confident")
    p.update(glow=g * (1 + .15 * math.sin(k.t * 6)), motion_yaw=.10, face_yaw=.05, look=(0, -.1), face_roll=.05 * math.sin(k.t * 2.4))
    A(k, "OMAR", p, x, y)


def lobes_dark(k):
    """he leans over the line: they go dark. Back: they glow. He shows it twice."""
    x, y = ben_floor(k)
    lunch_ben(k, emo="smile", look=(.8, 0))
    ox, oy = XY(k.st, *OMAR_P)
    x0 = ox
    ox, moving = KT.gait_x(k, "OMAR", KT.sc(k, oy), ox + .25 * RS.ppm(k.st, oy), 1, "kit_wear", .0, 1.25)
    dark = S.dist(k.st, (ox, oy), (x, y)) < 2.97
    age = max(0., k.u - .3)
    KT.ring(k, x, y, .15 + math.exp(-2.5 * age) if dark else .15)

    def pose(p):
        q = dict(glow=0. if dark else 1., look=(.7, 0), emo="smile")
        if not moving:
            q = dict(stand_kit(k, 1), **q)
        return q
    P(k, "OMAR", "kit_wear", ox, oy, 1, over=pose)
    lunch_kids(k)
    if dark:
        KT.fizzle(k, ox, oy - 1.05 * RS.ppm(k.st, oy), 34, age, "ffe24a")


OMAR_IN = 1.16                                                     # metres walked in c02_lobes_dark (2.76 m from Ben)


def omar_knows(k):
    """the only one who knows: he looks left and right, finger on the lips, a wink; Ben smiles back."""
    x, y = ben_floor(k)
    KT.ring(k, x, y, .1)
    lunch_ben(k, emo="smile", look=(.8, 0))
    ox, oy = XY(k.st, *OMAR_P)
    ox += OMAR_IN * RS.ppm(k.st, oy)                              # where c02_lobes_dark left him: inside the circle, lobes dark
    sh = ease(seg(k.u, .55, .9))

    def pose(p):
        q = stand_kit(k, 1)
        g = M.legs("OMAR")
        q["reach"] = dict(q["reach"], r=lerp(q["reach"]["r"], (.112, g["head_y"] + g["head_r"] * .94), sh))
        q.update(glow=0., look=(-.8 if k.u < .5 else .8, 0), emo="smile", face_roll=.05 * sh)
        return q

    def finger(r):
        if sh > .9:
            hx, hy = r["hands"]["r"]
            h = r["h"]
            K._line(k.c, [(hx, hy), (hx, hy - .068 * h)], KT.INK, .026 * h); K._line(k.c, [(hx, hy), (hx, hy - .068 * h)], K.CAST["OMAR"].get("skin", "8a5a3a") if isinstance(K.CAST["OMAR"].get("skin", ""), str) and K.CAST["OMAR"].get("skin") else "8a5a3a", .017 * h)
            M._hand(k.c, "OMAR", r, "r")
    P(k, "OMAR", "kit_wear", ox, oy, 1, over=pose, after=finger)
    lunch_kids(k)


def tape(k):
    """the tape lies on the floor from his shoes to Ben's bench: exactly three metres."""
    x, y = ben_floor(k)
    st = k.st
    KT.ring(k, x, y, .12)
    lunch_ben(k, emo="smile", look=(.8, .2))
    ox, oy = XY(st, *OMAR_P)
    m = RS.ppm(st, oy)
    bx, bz = S.world(st, x, y)
    c = k.c
    hO = KT.H("OMAR", KT.sc(k, oy))
    a, b = (ox + .30 * hO, oy - 4), (x, y - 6)
    K._line(c, [a, b], KT.INK, 11); K._line(c, [a, b], "ffcb45", 7)
    for i in range(1, 30):
        q = lerp(a, b, i / 30)
        K._line(c, [(q[0], q[1] - 4), (q[0], q[1] + (3 if i % 10 == 0 else 0))], KT.INK, 1.6)
    P(k, "OMAR", "measure", ox, oy, 1, props=False, over=dict(glow=1., emo="confident", look=(.8, -.2)))
    F.kit(c, *XY(st, -.45, 7.3), m * .92, 0)
    lunch_kids(k)


# ------------------------------------------------------------------ Rosie
def _yard_kids(k, look=-.6, mood="cheer", xs=None):
    for i, (w, xm, z) in enumerate(xs or (("S5", -2.3, 7.4), ("S0", -1.5, 8.2), ("S7", -.4, 7.6), ("S11", .7, 8.3), ("S2", 1.7, 7.5), ("S9", 2.6, 8.2), ("S6", 3.3, 7.3), ("S10", .2, 6.8))):
        x, y = XY(k.st, xm, z)
        P(k, w, "cheer" if (i % 3 == 0) == (mood == "cheer") else "clap", x, y, 1 if i % 2 else -1, t=k.t + i * .31, over=dict(look=(.3, look)))


def rosie_loop(k):
    """a loop over the towers, pink ribbon behind her, kids cheer below."""
    m = 215
    t0, H_ = .25, 1.24 * m
    # a full loop, then level out of frame
    def pos(u):
        cx, cy, R = 1210, 330, 190
        a = -2.2 + 3.9 * u
        if a < 0:
            return cx + 760 * (a / 2.2), cy + R + 12 * math.sin(a * 3)
        if a < KT.TAU:
            return cx + R * 1.15 * math.sin(a), cy + R * math.cos(a)
        return cx + (a - KT.TAU) * R * 1.15, cy + R
    x, y = pos(k.u)
    F.trail(k.c, [pos(max(-.3, k.u - (22 - i) * .028)) for i in range(23)], k.t, m)
    x2, y2 = pos(k.u + .02)
    ang = math.atan2(x2 - x, -(y2 - y))
    p = M._fly_pose(1, "ROSIE", k.t)
    v = (x2 - x) / .02 / H_, (y2 - y) / .02 / H_
    p.update(emo="happy", mouth=.7)
    M._air(p, ang, (0, 0), v)
    k.at(5, lambda: KT.act(k, "ROSIE", x, y + .5 * H_, p, m / KT.PPM))
    _yard_kids(k)


def rosie_hi(k):
    """your sister: she stops in the air, laughs and waves down at us."""
    m = 330
    x, y = 1210 + 14 * math.sin(k.t), 740 + 10 * math.sin(k.t * 2.1)
    F.trail(k.c, [(x - 80 - (12 - i) * 60 * (1 - .5 * seg(k.u, 0, 1.5)), y - 200 + 50 * math.sin(i * .6 + k.t)) for i in range(13)], k.t, m * .7 * (1 - .5 * seg(k.u, .5, 2)))
    w = math.sin(k.t * 9)
    k.at(5, lambda: KT.mv(k, "hover", "ROSIE", x, y, 1, m / KT.PPM, over=lambda p: dict(emo="happy", mouth=.5, look=(.2, .2), motion_yaw=.25, face_yaw=.2,
                                                                                        reach={"r": (.27 + .03 * w, -.86), "l": (-.17, -.44)})))


def rosie_star(k):
    """the poster: ROSIE, YOUNGEST FLIER. She shoots past it, the yard goes wild."""
    m = 200
    x0, y0 = 60, 610
    x = x0 + 3.1 * m * k.u
    if x < 2700:
        F.trail(k.c, [(x - (16 - i) * .3 * m, y0 - .5 * m - 40 * math.sin((x - (16 - i) * .3 * m) / 300)) for i in range(17)], k.t, m)
        k.at(5, lambda: KT.mv(k, "cruise", "ROSIE", x, y0 - 40 * math.sin(x / 300), 1, m / KT.PPM, over=dict(emo="happy", mouth=.6)))
    _yard_kids(k, xs=(("S5", -1.7, 6.6), ("S0", -.9, 7.4), ("S7", -.1, 6.7), ("S11", .8, 7.5), ("S2", -4.9, 7.0), ("S9", 1.6, 6.8), ("S6", -5.6, 7.6)))


# ------------------------------------------------------------------ dinner
def dinner(k, talk=None, ben=None, rosie=None, mom=None):
    """the three of them: Ben at the far left end, Mom right, Rosie on the far side near Mom. No capes at the table."""
    if k.a in ("c02_dinner_ask", "c02_dinner_selfish"):
        # Sample the wall just left of the cup, preserving the moulding.
        from filmkit import core
        bg = core.background(k.st, k.shot.size, k.shot.camera[2])
        c = k.c
        c.save()
        c.rectangle(1885, 676, 98, 95); c.clip()
        c.translate(1885, 0); c.scale(10, 1)
        c.set_source_surface(bg, -1868, 0); c.paint()
        c.restore()
        RC.line(c, ((2110, 745), (2110, 736)), RC.dk("f2c330", .15), 4.65)
        RC.trophy(c, 2110, 768, 186)
    sit(k, "BEN", "ben", 1, emo="sad", hands={"r": (.27, -.415), "l": (.18, -.41)}, over=dict(dict(look=(.6, .4)), **(ben or {})))
    sit(k, "ROSIE", "rosie", -1, emo="neutral", hands={"l": (-.27, -.42), "r": (-.19, -.42)}, over=dict(dict(look=(-.8, 0)), **(rosie or {})))
    sit(k, "MOM", "mom", -1, emo="smile", hands={"l": (-.25, -.42), "r": (-.17, -.41)}, over=dict(dict(look=(-.6, .2)), **(mom or {})))


def dinner_ask(k):
    b = .5 + .5 * math.sin(k.t * 6)
    dinner(k, rosie=dict(emo="focused", reach={"l": (-.28, -.53 - .03 * b), "r": (-.19, -.42)}),
           ben=dict(emo="neutral" if since(k, "ruined") < 0 else "shock" if since(k, "ruined") < .7 else "sad", look=(.8, 0) if since(k, "ruined") > 0 else (.5, .5)),
           mom=dict(emo="neutral", look=(-.7, 0)))


def dinner_no(k):
    dinner(k, ben=dict(emo="sad", look=(.8, .0) if k.u < .95 else (.2, .7)))


def dinner_selfish(k):
    from filmkit import core
    core._BUBBLE_REF[k.shot.id] = (-1, -410, -150)
    dinner(k, rosie=dict(emo="angry", look=(-.9, 0)), mom=dict(emo="sad" if k.u > .4 else "neutral", look=(-.8, .2)))


def dinner_down(k):
    dinner(k, ben=dict(emo="sad", look=(.3, .9), face_roll=.05 + .13 * ease(seg(k.u, .4, 1.6)), lean=.05 * ease(seg(k.u, .4, 1.6)), blink=.5 * seg(k.u, 1.2, 1.9)))


# ------------------------------------------------------------------ THE FLASHBACK
FB = (-.34, 3.05)                                             # where she falls (metres)


def _dust(k):
    for i in range(18):                                          # sunlit dust, slow
        q = (k.t * .05 + i * .618) % 1
        k.post.append(lambda q=q, i=i: F.dot(k.c, 700 + (i * 173) % 1100 + 30 * math.sin(k.t * .5 + i), 1050 - 700 * q, 5, "fff3c8", .5 * math.sin(math.pi * q)))


def little_float(k):
    """four years old, towel cape, floating over her bed; seven-year-old Ben in the doorway, amazed."""
    m = 350
    q = ease(seg(k.u, 0, k.dur))
    x, y = lerp(1500, 1330, q), 850 - 26 * math.sin(k.t * 1.5) - 20 * q
    KT.I.ell(k.c, x, 912, 120, 15); K._rgb(k.c, "7a4a10", .28); k.c.fill()
    KT.halo(k.c, x, y - 150, 240, 240, "ffd9ea", .5)
    p = lambda p_: dict(emo="happy", mouth=.6, look=(-.4, .2), reach={"l": (-.27, -.60 + .05 * math.sin(k.t * 5)), "r": (.27, -.50 - .05 * math.sin(k.t * 5))}, motion_yaw=-.25, face_yaw=-.2)
    k.at(1063, lambda: KT.mv(k, "hover", "LROSIE", x, y, -1, m / KT.PPM, over=p))
    for i in range(7):
        a = k.t * .9 + i * .9
        k.post.append(lambda a=a: F.star(k.c, x + 170 * math.cos(a), y - 130 + 130 * math.sin(a), 13, "ffd0e4"))
    bx, by = XY(k.st, -1.25, 3.05)
    P(k, "LBEN", "idle", bx, by, 1, over=dict(emo="happy", mouth=.6, look=(.7, -.6), reach={"r": (.17, -.62), "l": (.08, -.60)}, root_y=-.012 * abs(math.sin(k.t * 7))))
    _dust(k)


def _hug_t(k):
    """clock of the pair move: he runs, the hug lasts (slowed) until 'fell', then real time."""
    a0, h = cue(k, "ran") - .15, .95
    lu = k.lu - a0
    drop = cue(k, "fell") - .02 - a0                              # line second of the drop
    if lu < h:
        return max(0., lu)
    if lu < drop:
        return lerp(h, 1.45, (lu - h) / (drop - h))
    f = lu - drop
    return min(1.45 + .5 * f if f < .9 else 1.90 + (f - .9), 9.)            # the fall itself in half speed


def little_pair(k, bed=True):
    x, y = XY(k.st, *FB)
    t = _hug_t(k)
    if .7 < t < 1.45:
        q = seg(t, .8, 1.)
        KT.halo(k.c, x - 40, y - 330, 300 * q + 1, 300 * q + 1, "ffe0b0", .55 * q)
        for i in range(6):
            a = i * 1.05 + k.t
            k.post.append(lambda a=a, i=i: F.star(k.c, x - 40 + 230 * math.cos(a), y - 330 + 190 * math.sin(a), 12 * q, "ffd0e4" if i % 2 else "ffe9a8"))
    if t >= 1.45:                                                # the first time the circle ever bites
        KT.ring(k, x - .31 * RS.ppm(k.st, y), y, math.exp(-1.6 * (t - 1.45)) * .9, a=math.exp(-1.0 * (t - 1.45)))
        KT.fizzle(k, x, y - 330, 120, t - 1.45, "ffd0e4", 1.)
    if t < 1.8:
        KT.I.ell(k.c, x, y, 82, 12)
        K._rgb(k.c, "80411c", .22); k.c.fill()
    KT.pair(k, "little_hug", x, y, t, 1, lift=.66)
    _dust(k)
    return t


def little_hug(k):
    little_pair(k)


def little_fall(k):
    t = little_pair(k)
    if 1.78 < t < 1.86:
        KT.flash(k, t - 1.78, .12, (1, .95, .9), .28)
    if t > 1.95:                                                 # her arm: small red pain marks
        x, y = XY(k.st, *FB)
        b = .7 + .3 * math.sin(k.t * 14)

        def pain():
            for j in range(3):
                a = -2.4 + .55 * j
                px, py = x + 62, y - 58
                K._line(k.c, [(px + 34 * math.cos(a), py + 30 * math.sin(a)), (px + 44 * math.cos(a + .12), py + 40 * math.sin(a + .12)), (px + 46 * math.cos(a - .12), py + 43 * math.sin(a - .12)), (px + (56 + 6 * b) * math.cos(a), py + (53 + 6 * b) * math.sin(a))], "e23b3b", 6, b)
        k.post.append(pain)


def write_sorry(k):
    """he kneels beside her and writes on the plaster, tongue out, very carefully."""
    x, y = RS.marks(k.st)["stand"]["rosie_sit"]
    KT.pair(k, "write_sorry", x, y, k.t, 1)
    _dust(k)


GLYPH = [[(3, 0), (0, 0), (0, 2), (3, 2), (3, 4), (0, 4)], [(0, 0), (3, 0), (3, 4), (0, 4), (0, 0)], [(0, 4), (0, 0), (3, 0), (3, 2), (0, 2), (3, 4)],
         [(0, 4), (0, 0), (3, 0), (3, 2), (0, 2), (3, 4)], [(0, 0), (1.5, 2), (3, 0), (1.5, 2), (1.5, 4)]]


def cast_close(k):
    """insert: the tiny plaster, five shaky green letters; the crayon draws them."""
    c = k.c
    KT.RC.grad(c, 0, 0, 2400, 1350, "f6c9d8", "e79ab4")
    for i in range(40):                                          # her spotted pyjamas
        KT.I.ell(c, (i * 397) % 2400, (i * 223) % 1350, 24, 24); K._rgb(c, "fff4f8", .8); c.fill()
    for y0 in (1090, 260):
        K._line(c, [(0, y0), (800, y0 + 60), (1600, y0 + 20), (2400, y0 + 90)], "c97b98", 9, .5)
    x, y, w, h = 560, 430, 1240, 460                              # plaster
    k_ = lambda pts, col, lw: K._poly(c, pts, col, KT.INK, lw)
    KT.I.ell(c, x - 40, y + h / 2, 150, 135); K._rgb(c, "f1c7a3"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(7); c.stroke()   # her hand
    KT.rrect(c, x, y, w, h, 120, "fffaf0", KT.INK, 8)
    for i in range(9):
        K._line(c, [(x + 90 + i * 130, y + 14), (x + 60 + i * 130, y + h - 14)], "e4d8c6", 7)
    KT.I.ell(c, x + 22, y + h / 2, 60, h * .47); K._rgb(c, "f3e8d6"); c.fill_preserve(); K._rgb(c, "a89a86"); c.set_line_width(5); c.stroke()
    q = clamp((k.u + .25) / (k.dur * .74)) * 5
    s, gx, gy = 58, x + 130, y + 118
    tip = None
    for j, g in enumerate(GLYPH):
        part = clamp(q - j)
        if part <= 0:
            continue
        pts = [(gx + j * 208 + p[0] * s * .98 + 7 * math.sin(j * 3 + n * 2), gy + p[1] * s + 9 * math.cos(j * 5 + n * 3)) for n, p in enumerate(g)]
        L_ = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
        left, out = part * sum(L_), [pts[0]]
        for a, b, l_ in zip(pts, pts[1:], L_):
            if left <= 0:
                break
            out.append(lerp(a, b, min(1., left / l_))); left -= l_
        for lw, col, al in ((34, "2f9a4a", 1.), (12, "7fd08a", .55)):
            K._line(c, out, col, lw, al)
        tip = out[-1]
    if tip:
        up = 40 * seg(q, 4.98, 5.) + 260 * seg(k.p, .80, 1.)
        tx, ty = tip[0] + up * .8, tip[1] - up * .2
        a, b = (tx, ty), (tx + 170, ty + 210)
        K._line(c, [(tx + 26, ty + 32), b], KT.INK, 62); K._line(c, [(tx + 26, ty + 32), b], "3fae5c", 48)
        K._poly(c, [(tx, ty), (tx + 46, ty + 14), (tx + 14, ty + 46)], "2f9a4a", KT.INK, 5)
        K._line(c, [(tx + 250, ty + 330), (tx + 900, ty + 1000)], KT.INK, 236); K._line(c, [(tx + 250, ty + 330), (tx + 900, ty + 1000)], "2879dc", 220)   # sleeve
        KT.I.ell(c, tx + 180, ty + 235, 128, 112); K._rgb(c, "f2c9a4"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(8); c.stroke()
        KT.I.ell(c, tx + 112, ty + 170, 58, 46); K._rgb(c, "f2c9a4"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(7); c.stroke()


def three_metres(k):
    """today, upstairs: she comes toward you smiling; you step back, always exactly three metres."""
    st = k.st
    z = 4.3
    y = XY(st, 0, z)[1]
    m = RS.ppm(st, y)
    v0 = 1.9
    rx0 = XY(st, 2.5, z)[0]
    rt1 = .95
    P0 = XY(st, -.75, z)[0]
    xr = walk(k, "ROSIE", rx0, y - 3, -1, t0=.15, t1=rt1, emo="smile", stand_over=dict(emo="sad" if k.u > 1.4 else "neutral", look=(-.8, .1)))
    t_b = .35
    xb = walk(k, "BEN", P0, y, -1, t0=t_b, t1=1.05, emo="sad", stand="idle", stand_over=dict(emo="sad", look=(-.3, .6))) if k.u >= t_b else P(k, "BEN", "idle", P0, y, 1, over=dict(emo="shock")) or P0
    if k.u > 1.45:
        k.items.pop()
        P(k, "BEN", "idle", xb, y, 1, over=dict(emo="sad", look=(.5, .4)))
    KT.ring(k, xb, y, .12)


def calendar(k):
    """insert: the hall calendar; nine days fill up one after the other to the red-ringed mystery."""
    c = k.c
    KT.RC.grad(c, 0, 0, 2400, 1350, "c98e78", "a86a58")
    for i in range(13):
        K._line(c, [(i * 200, 0), (i * 200, 1350)], "b57a66", 5, .6)
    KT.rrect(c, 542, 100, 1340, 1190, 14, "3a1c18", None, a=.35)
    KT.rrect(c, 520, 70, 1340, 1190, 14, "fffaf0", KT.INK, 7)
    KT.rrect(c, 520, 70, 1340, 210, 14, "6a55b8", KT.INK, 7)
    KT.text(c, "OCTOBER", 1190, 175, 104, "ffe9a8", maxw=1200)
    for i in range(12):
        KT.I.ell(c, 600 + i * 108, 72, 14, 24); K._rgb(c, "d8d2e6"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(4); c.stroke()
    cw, ch, x0, y0 = 184, 218, 546, 326
    today = 6
    n = since(k, "nine") * 9 / .85
    for d in range(28):
        x, y = x0 + (d % 7) * cw, y0 + (d // 7) * ch
        fill = "fff3c0" if today < d <= today + 9 and d - today <= n else "ffffff"
        KT.rrect(c, x + 5, y + 5, cw - 10, ch - 10, 8, fill, "8a7fb0", 4)
        KT.text(c, str(d + 4), x + 44, y + 48, 46, "3a3060")
        if d == today + 21:
            KT.text(c, "HERO", x + 92, y + 102, 44, "bc352c")
            KT.text(c, "DAY", x + 92, y + 155, 44, "bc352c")
        if d == today + 9:
            KT.text(c, "?", x + 136, y + 50, 66, "bc352c")
        if d < today:
            K._line(c, [(x + 40, y + 80), (x + cw - 40, y + ch - 34)], "c8403a", 10); K._line(c, [(x + cw - 40, y + 80), (x + 40, y + ch - 34)], "c8403a", 10)
        if d == today:
            KT.text(c, "TODAY", x + cw / 2, y + 128, 42, "6a55b8")
        if today < d <= today + 9 and d - today <= n:
            KT.text(c, str(d - today), x + cw / 2, y + 135, 92, "e9a020")
    d = today + 9
    x, y = x0 + (d % 7) * cw, y0 + (d // 7) * ch
    q = clamp((since(k, "nine") - .9) / .3)
    if q > 0:
        c.new_path(); c.save(); c.translate(x + cw / 2, y + ch / 2); c.scale(1, .95); c.arc(0, 0, 128, -1.2, -1.2 + KT.TAU * 1.06 * q); c.restore()
        K._rgb(c, "d42a2a"); c.set_line_width(14); c.stroke()


def hiding(k):
    """night: Ben leans on his closed door; at the other end Rosie looks at him. She already wonders."""
    st = k.st
    q = RS.stand(st, "rosie")
    rx, y = q["x"] + 170, q["y"] + 10
    z = S.world(st, rx, y)[1]
    bx = XY(st, S.world(st, rx, y)[0] - 3.05, z)[0]
    P(k, "ROSIE", "idle" if k.u < .7 else "think", rx, y, -1, over=dict(emo="neutral" if k.u < .7 else "focused", look=(-.8, 0)))
    e = ease(seg(k.u, 1.2, 1.5))
    KT.ring(k, bx, y, .1)
    P(k, "BEN", "idle", bx, y, 1 if k.u < .9 else -1, over=dict(emo="sad" if k.u > .9 else "shock", look=(.8, .1) if k.u < .9 else (lerp(-.4, .9, e), .3), fx={"sweat"}, shrug=.01))


ACT = {f"c02_{n}": f for n, f in dict(
    sky_kids=sky_kids, bus_selfie=bus_selfie, flying_fire=flying_fire, goat_poof=goat_poof, goat_gallop=goat_gallop, board_hall=board_hall, board_blaze=board_blaze,
    board_ben=board_ben, scan_gate=scan_gate, class_zero=class_zero, wash_capes=wash_capes, cape_throw=cape_throw, cape_face=cape_face, worse=worse, circle=circle,
    power_dies=power_dies, flier_drop=flier_drop, goat_girl=goat_girl, lunch_alone=lunch_alone, lunch_ring=lunch_ring, omar_comes=omar_comes, lobes_glow=lobes_glow,
    lobes_dark=lobes_dark, omar_knows=omar_knows, tape=tape, rosie_loop=rosie_loop, rosie_hi=rosie_hi, rosie_star=rosie_star, dinner_ask=dinner_ask, dinner_no=dinner_no,
    dinner_selfish=dinner_selfish, dinner_down=dinner_down, little_float=little_float, little_hug=little_hug, little_fall=little_fall, write_sorry=write_sorry,
    cast_close=cast_close, three_metres=three_metres, calendar=calendar, hiding=hiding).items()}
