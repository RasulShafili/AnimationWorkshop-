"""c01 COLD OPEN (rzC1): the climax frame at second 0 (rz_climax), Ben walks in, the flames stop, Blaze in the eye, Rosie who
cannot come near; the board BEN - 0; the rewind to the laundry. A new picture every ~2 s."""
import math

import rz_kit as KT
import rz_climax as CX
import rz_fx as F
import rz_moves as M
import rz_sets as RS
import sets as S
import is_action as AX
from rz_kit import B, P, A, walk, seg, lerp, eout, ease, clamp, cue, cue_u, since, FR, XY

GR = "stadium_ground:red+withfleeing"
ST, SG, SH = CX.STAGE, "stadium_ground:red", "stadium_high:red+withfleeing"
HB, AC, CR, HW = "main_hall+board", "academy", "cape_room+withcapes+withcart", "hallway"
NIGHT = "stadium:night+withcrowd"
AIR = {"c01_rosie_air", "c01_blaze_eye", "c01_cant_fly", "c01_school"}
WAIVE = {"ARM_DIR": {"c01_school", "c01_hero_day"},          # level flight: the trailing arm lies along her side (as in moves_qa)
         "HEAD_EDGE": {"c01_tilt_up"}}                       # the camera tilts up and leaves Ben on purpose
INSERTS = set()
NO_NEAR = {"c01_feet"}

CUTS = [
    ("c01_n1", [B(ST, *CX.CAM_WIDE, "c01_climax_wide", "wide"),
                B(ST, 1200, 1035, 2.2, "c01_panic_run", "full"),
                B(ST, *CX.CAM_BEN, "c01_climax_ben", "wide"),
                B(GR, 725, 385, 1.95, "c01_you", "wide")], [("people", .2, .25), ("one", .5, -.1), ("you", .85, -.1)]),
    ("c01_n2", [B(SG, 1080, 900, 1.2, "c01_feet", "wide"),
                B(ST, 1350, 1090, 1.9, "c01_flames_stop", "wide")], [("the", .5)]),
    ("c01_n3", [B(ST, 1330, 900, 1.45, "c01_tilt_up", "wide"),
                B(SH, 1210, 385, 2.8, "c01_blaze_eye", "wide"),
                B(SH, 1075, 500, 1.55, "c01_rosie_air", "wide"),
                B(ST, 1110, 945, 1.42, "c01_cant_fly", "wide")], [("a", .15, -.05), ("only", .45, -.1), ("and", .73, -.1)]),
    ("c01_n5", [B(HB, 1200, 600, 1.55, "c01_board_zero", "wide"),
                B(AC, 1200, 735, .95, "c01_school", "wide")], [("at", .25)]),
    ("c01_n6", [B(HW, 1200, 860, 1.25, "c01_nobody", "wide"),
                B(NIGHT, 1000, 560, 1.0, "c01_hero_day", "wide"),
                B(ST, 1320, 960, 1.9, "c01_climax_matters", "wide")], [("by", .43, -.1), ("it", .7, -.1)]),
    ("c01_n7", [B(ST, 1240, 675, .82, "c01_rewind", "wide"),
                B(CR, *FR("cape_room", -.35, 3.0, 1.4, "full", .1), "c01_fold", "full")], [("you're", .45, -.1)]),
]

KT.FOLLOW["c01_you"] = ("BEN", XY(GR, 0, 3.2)[1], 1, "walk", .75, dict(emo="focused"))
KT.FOLLOW["c01_feet"] = ("BEN", XY(SG, 0, 1.45)[1], 1, "walk", .8, dict(emo="focused"))
KT.CAM.update({
    "c01_climax_wide": dict(z=(1.0, 1.08), y=(0, 30), curve="lin"),
    "c01_panic_run": dict(z=(1.0, 1.04), x=(60, -60), curve="lin", shake=5, shake_flat=True),
    "c01_climax_ben": dict(z=(.96, 1.06), x=(-30, 30), curve="lin"),
    "c01_you": dict(z=(1., 1.12), curve="ease"),
    "c01_feet": dict(z=(1., 1.05), x=(-60, 60), curve="lin"),
    "c01_flames_stop": dict(z=(1., 1.12), x=(-60, 90), curve="lin"),
    "c01_tilt_up": dict(z=(1., 1.35), y=(0, -560), curve="ease"),
    "c01_blaze_eye": dict(z=(1.08, 1.3), curve="lin", shake=5, shake_flat=True),
    "c01_rosie_air": dict(z=(1., 1.12), x=(-40, 40), curve="lin"),
    "c01_cant_fly": dict(z=(1., 1.08), curve="ease"),
    "c01_board_zero": dict(z=(.80, 1.20), x=(0, -30), y=(-130, 0), curve="whip"),
    "c01_school": dict(z=(1.15, 1.0), y=(-60, 20), curve="ease"),
    "c01_nobody": dict(z=(1., 1.12), curve="ease"),
    "c01_hero_day": dict(z=(1.35, 1.0), y=(-120, 40), curve="ease"),
    "c01_climax_matters": dict(z=(.98, 1.12), curve="lin"),
    "c01_rewind": dict(z=(1., 1.0), curve="lin"),
    "c01_fold": dict(z=(1.12, 1.0), curve="ease"),
})
AX.HITS.update({"c01_board_zero": [(-.3, .8, "none")], "c01_cant_fly": [(-1.05, .45, "none")]})


def overlay(c, shot, u, t, camera):
    if shot.action == "c01_rewind":
        q = u / shot.duration
        KT.screen_lines(c, t, .3 + .5 * q, 60, 5, vertical=True, up=True)
        c.set_source_rgba(1, .97, .92, .95 * seg(q, .72, 1.)); c.paint()
    elif shot.action == "c01_fold" and u < .3:
        c.set_source_rgba(1, .97, .92, .95 * (1 - u / .3)); c.paint()
    elif shot.action == "c01_board_zero" and u < .12:
        c.set_source_rgba(1, 1, 1, .8 * (1 - u / .12)); c.paint()


def climax_wide(k):
    CX.frame(k, x0=-2.6)


def climax_ben(k):
    CX.frame(k, x0=-1.5, near=False)


def climax_matters(k):
    CX.frame(k, x0=-.2, near=False)


def panic_run(k):
    """faces of the crowd running at us to the left, the fire behind; Ben passes the other way."""
    CX.tornado(k)
    y = XY(k.st, 0, 8.8)[1]
    xb = walk(k, "BEN", XY(k.st, -1.35, 8.8)[0], y, 1, emo="focused")
    xm = S.world(k.st, xb, y)[0]
    KT.ring(k, xb, y, .5)
    KT.fire_field(k, (xb, y), n=90, z=(6., 26.))
    for z, n, sd in ((17., 16, 5),):
        w = 1.1 * z + 3
        KT.flee(k, [-w + 2 * w * i / n for i in range(n)], z, -1, seed=sd, x_wrap=(-w, w))
    for i, (w, x0, z) in enumerate((("S0", -1.2, 12.4), ("S4", .6, 12.9), ("S7", 2.2, 12.3), ("S9", 3.9, 13.), ("S1", 5.6, 12.5), ("S5", 7.4, 12.8),
                                    ("S2", -3.4, 5.6), ("S6", -5.6, 5.9))):   # behind the circle, and two between the lens and him, already past him
        x, yy = XY(k.st, x0, z)
        walk(k, w, x, yy, -1, gait="run_scared")


def you(k):
    """Ben's calm face, warm light flickering on the fire side."""
    x, y = XY(k.st, -1.3, 3.2)
    CX.tornado(k, blaze=False)
    KT.fire_field(k, (x, y), n=60, z=(7., 24.), rim=False)
    KT.flee(k, [-26 + i * 4 for i in range(14)], 15., -1, seed=4, x_wrap=(-26, 26))
    fl = .5 + .5 * math.sin(k.t * 17) * math.sin(k.t * 7.3)

    def light(r):
        hx, hy, R = r["head"]
        k.post.append(lambda: KT.halo(k.c, hx + R * 1.5, hy + R * .2, R * 1.4, R * 1.9, "ff8a2a", .22 + .12 * fl))
    walk(k, "BEN", x, y, 1, emo="focused", over=dict(look=(.55, -.35 * seg(k.u, .5, .9))), after=light)


def feet(k):
    """your sneakers on scorched grass: the ring of dead ground moves with every step."""
    st = k.st
    s = S.scale(st, XY(st, 0, 1.45)[1])
    y = XY(st, 0, 1.45)[1]
    gx, _ = KT.gait_x(k, "BEN", s, 0., 1, "walk", 0., 9., emo="focused")
    xm = -.55 + gx / RS.ppm(st, y)
    x, y = XY(st, xm, 1.45)
    pts = [XY(st, xm + 3 * math.cos(a), 1.45 + 3 * math.sin(a)) for a in [math.pi * i / 60 for i in range(61)]]   # far half of the circle
    c = k.c
    for w, col, al in ((26, "a8ecff", .10), (9, "ffe9a8", .3), (3, "ffffff", .8)):
        c.new_path(); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]
        c.set_source_rgba(*KT.I.C(col), al); c.set_line_width(w); c.stroke()
    KT.fire_field(k, (x, y), n=70, x=(-7, 7), z=(3.2, 9.), size=.8)
    P(k, "BEN", "walk", x, y, 1, emo="focused")
    for j in range(2):                                           # a puff of ash under each step
        q = (k.u * 1.9 + j * .5) % 1
        k.at(y + 2, lambda q=q, j=j: KT.halo(c, x + (60 - 180 * q), y - 10 - 50 * q, 70 + 90 * q, 30 + 40 * q, "b9a08e", .35 * (1 - q)))


def flames_stop(k):
    """the wall of flames in front of him goes out as the circle's edge reaches it."""
    st = k.st
    CX.tornado(k, blaze=False)
    y = XY(st, 0, 8.6)[1]
    s = S.scale(st, y)
    gx, _ = KT.gait_x(k, "BEN", s, 0., 1, "walk", 0., 9., emo="focused")
    xm = -1.3 + gx / RS.ppm(st, y)
    x, y = XY(st, xm, 8.6)
    KT.ring(k, x, y, .5 + .4 * math.sin(k.t * 6))
    KT.fire_field(k, (x, y), n=230, x=(-9, 9), z=(6., 16.), size=1.1, seed=8)
    CX.crowd(k, xm, near=False)
    P(k, "BEN", "walk", x, y, 1, emo="focused", after=lambda r: CX.rim(k, r))


def tilt_up(k):
    CX.frame(k, x0=.2, near=False, people=k.p < .5)


def _eye_tornado(k, xm, z, front=True, back=True):
    """the tornado seen from 20 m up (stadium_high): returns the eye point and px per metre."""
    x, y = XY(k.st, xm, z)
    m = 1000 / z
    if back:
        F.tornado(k.c, x, y, k.t, m, "back", embers=.4)
    return x, y - 20 * m, m, (lambda: F.tornado(k.c, x, y, k.t, m, "front", embers=.4))


def _panic_pose(p):
    # Bent knees hang below the belt even in the frontal projection.
    a, b = M.lead(-1)
    leg = M.K.CAST["BLAZE"]["body"]["leg_len_ratio"]
    tremor = p["reach"][a][1] + .90
    # sideways wind: with the updraft of "curl" the cape stood up behind his head like a stiff board
    return dict(emo="scared", mouth=1., brow="up", _vel=(-1.6, .2),
                knees={a: (-.10, -leg + .11), b: (.10, -leg + .09)},
                ankles={a: (-.045, -leg + .235), b: (.055, -leg + .205)},
                reach={a: (-.37, -.635 + tremor), b: (.14, -.78 - tremor)},
                elbows={a: (-.236, -.575), b: (.255, -.67)})


def blaze_eye(k):
    """inside the eye: Blaze curled up in mid-air, screaming, fire turning round him."""
    ex, ey, m, fr = _eye_tornado(k, 0., 8.2)
    KT.halo(k.c, ex, ey, 330, 330, "fff0b0", .8)
    KT.halo(k.c, ex, ey, 620, 520, "ff7a1a", .5)
    k.at(1200, lambda: KT.mv(k, "curl", "BLAZE", ex, ey + .72 * m * 1.5, -1, m / KT.PPM * 1.5, over=_panic_pose))
    k.at(1201, fr)
    for i in range(16):
        q = (k.t * .9 + i * .618) % 1
        k.post.append(lambda q=q, i=i: F.star(k.c, ex + (120 + 280 * ((i * .37) % 1)) * math.cos(i * 2.4 + k.t * 2), ey + 330 - 700 * q, 9 * (1 - q), "ffd76a"))


def rosie_air(k):
    """Rosie hovers outside the fire, looking in at Blaze, the pink trail behind her."""
    KT.fire_field(k, None, n=190, x=(-34, 12), z=(34, 69), size=1.6)
    for i, z in enumerate((56, 63, 70)):
        KT.flee(k, range(-36, 13, 3), z, -1, seed=71+i, x_wrap=(-36, 15))
    # The entire field is behind the vortex, including its back wall.
    for _, _, paint in sorted(k.items):
        paint()
    k.items.clear()
    ex, ey, m, fr = _eye_tornado(k, 5.9, 17.)
    KT.halo(k.c, ex, ey, 420, 420, "ff7a1a", .5)
    with KT.no_rec():
        KT.mv(k, "curl", "BLAZE", ex, ey + .8 * m, -1, m / KT.PPM, key="_b", over=_panic_pose)
    k.rigs.pop("_b", None)
    k.at(500, fr)
    mm = 210
    x, y = 900 + 26 * math.sin(k.t * .9), 590 + 12 * math.sin(k.t * 2.)
    F.trail(k.c, [(x - 60 - (13 - i) * 34, y - 90 + 60 * math.sin(i * .5 + k.t * 1.5) * (13 - i) / 13) for i in range(14)], k.t, mm * .8)
    turn = since(k, "lift") > 0
    k.at(900, lambda: KT.mv(k, "hover", "ROSIE", x, y, 1, mm / KT.PPM * 1.15,
                            over=dict(emo="scared", mouth=.25, look=(.8, -.3) if not turn else (.3, .9))))


def cant_fly(k):
    """she tries: at exactly 3 m her glow goes out, she drops a metre and backs off; Ben looks up at her."""
    st = k.st
    CX.tornado(k)
    bx, by = XY(st, .9, 8.6)
    m = RS.ppm(st, by)
    KT.fire_field(k, (bx, by), n=150, z=(5.6, 24.))
    w = 24
    KT.flee(k, [-w + 2 * w * i / 20 for i in range(20)], 17., -1, seed=3, x_wrap=(-w, w))
    P(k, "BEN", "idle", bx, by, -1, over=dict(emo="sad", look=(-.6, -.6)))
    u, th = k.u, 1.05
    hgt = .70                                                   # her feet are that high: the straight distance to Ben = 3 m at reach
    reach = math.sqrt(3.0 ** 2 - (hgt - .2) ** 2)
    x = lerp(-5.2, .9 - reach, ease(seg(u, 0, th))) if u < th else lerp(.9 - reach, -3.6, ease(seg(u, th + .18, th + 1.0)))
    dy = hgt - (.55 * math.sin(math.pi * seg(u, th, th + .7)) if u > th else 0)
    px = XY(st, x, 8.6)[0]
    bite = math.exp(-3.5 * (u - th)) if u > th else 0
    KT.ring(k, bx, by, .25 + bite)
    glow = 1 if u < th else seg(u, th + .7, th + 1.1)
    if glow > .05:
        F.trail(k.c, [(px - (12 - i) * .20 * m, by - (dy + .55) * m + 10 * math.sin(i * .6 + k.t * 4)) for i in range(13)], k.t, m * glow)
    P(k, "ROSIE", "hover", px, by, 1, dy=dy * m, depth=by - 1, over=dict(emo="scared" if u < th else "sad", mouth=.3 if u < th + .5 else 0, look=(.8, .4)))
    KT.pulse(k, px + .3 * m, by - (dy + .6) * m, .5 * m, u - th, "ff8ac0")
    KT.fizzle(k, px + .2 * m, by - (dy + .5) * m, .45 * m, u - th, "ffafd0")


# ------------------------------------------------------------------ board, school
def board_zero(k):
    KT.board(k, hot=7, glow="e8383a", footer="HEROVILLE ACADEMY  -  411 STUDENTS")


def _fly_by(k, who, x0, y0, d, v, m, u0=0., move="cruise", over=None):
    """a flier crossing the sky: v metres per second; m px per metre there; pink/none trail free."""
    u = k.u - u0
    x = x0 + d * v * m * u
    if -300 < x < 2700:
        k.at(5 + m, lambda: KT.mv(k, move, who, x, y0 + 8 * math.sin(k.t * 2 + x0), d, m / KT.PPM, over=over))


def school(k):
    """the best school for heroes: floating towers, kids flying to class, others walking in through the gate."""
    _fly_by(k, "S3", 420, 420, 1, 3.4, 120)
    _fly_by(k, "S9", 1980, 455, -1, 3.2, 105)
    _fly_by(k, "S1", 40, 380, 1, 3.6, 90, 0)
    _fly_by(k, "ROSIE", 60, 250, 1, 4.6, 130, -.1)
    for i, (w, xm, z, d) in enumerate((("S5", -2.8, 8.2, 1), ("S2", -4.0, 8.4, 1), ("S6", 3.4, 7.8, -1), ("S11", 4.6, 8.0, -1), ("S0", 1.2, 14., -1), ("S8", -1.3, 15., 1))):
        x, y = XY(k.st, xm, z)
        walk(k, w, x, y, d, emo="smile")
    x, y = XY(k.st, -.4, 6.6)
    A(k, "BEN", dict(M.B.idle(k.t, 1, "BEN", "neutral"), look=(.4, -.6)), x, y, view="back")


def nobody(k):
    """the hallway: you walk in, and on both sides everybody jumps back and gets away from you."""
    st = k.st
    x0, y = XY(st, -.75, 4.5)
    xb = walk(k, "BEN", x0, y, 1, t1=1.35, emo="sad", over=dict(look=(.3, .5)), stand_over=dict(emo="sad", look=(.3, .8)))
    KT.ring(k, xb, y, .15)
    for i, (w, xm, z, d) in enumerate((("S5", -3.75, 4.9, 1), ("S0", 3.1, 5.1, -1), ("S6", 3.75, 4.5, -1), ("S9", 2.6, 5.6, -1), ("S2", -3.35, 5.5, 1), ("S10", 4.4, 5.3, -1), ("S7", -4.5, 5.2, 1))):
        x, yy = XY(st, xm, z)
        walk(k, w, x, yy, -d, gait="run_scared" if i in (1, 4) else "walk", t0=.75 + .16 * (i % 4), t1=9, emo="scared",
             stand="surprised", stand_over={}) if k.u > .75 + .16 * (i % 4) else P(k, w, "surprised", x, yy, d)


def hero_day(k):
    """Hero Day at night: fifty thousand people, fireworks over the banner, fliers with trails."""
    KT.blit(k.c, k.st, "crowd", 0, 2.2 * math.sin(k.t * 9), .9)
    for i in range(6):
        q = k.u * .8 - i * .28
        if 0 < q < 1:
            x, y = 380 + (i * 733) % 1700, 170 + (i * 97) % 230
            col = ("ff8ac0", "ffd76a", "8ff0d0", "ff7a4a", "c7a8ff", "ffffff")[i]
            KT.halo(k.c, x, y, 260 * eout(q), 260 * eout(q), col, .4 * (1 - q))
            for j in range(26):
                a = j * KT.TAU / 26
                r = 210 * eout(q) * (.7 + .3 * (j % 2))
                F.star(k.c, x + r * math.cos(a), y + r * math.sin(a) + 90 * q * q, 13 * (1 - q), col)
    m = 95
    x = 300 + 640 * k.u
    F.trail(k.c, [(x - (16 - i) * 40, 520 - 60 * math.sin((x - (16 - i) * 40) / 260)) for i in range(17)], k.t, m)
    k.at(50, lambda: KT.mv(k, "cruise", "ROSIE", x, 545 - 60 * math.sin(x / 260), 1, m / KT.PPM))
    for j in range(5):
        xx, y = XY(k.st, (-6.3, -4.4, -.7, 1.9, 5.6)[j], (12., 15.5, 12.6, 16.8, 13.4)[j])
        P(k, f"S{j * 2 + 1}", "cheer" if j % 2 else "clap", xx, y, 1 if j < 3 else -1)


def rewind(k):
    """the fire is sucked back up into the sky, people run backwards, day returns."""
    q = seg(k.p, .05, .8)
    CX.tornado(k, rewind=q, blaze=q < .25)
    CX.fliers(k, rosie=False)
    k.t2 = k.t
    x, y = XY(k.st, .6 - 1.4 * k.u, CX.BEN_Z)
    t0, k.t = k.t, 40 - k.u * 2.2                                 # everything runs in reverse
    CX.crowd(k, -90, near=False)
    KT.fire_field(k, (x, y), n=int(150 * (1 - q)), z=(5.3, 26.), size=1 - .6 * q)
    k.t = t0
    s = S.scale(k.st, y)
    px, _ = KT.gait_x(k, "BEN", s, 0, 1, "walk", 0, 9, emo="focused")
    P(k, "BEN", "walk", XY(k.st, .9, CX.BEN_Z)[0] - px, y, 1, t=60 - k.u, emo="focused")
    k.post.append(lambda: (k.c.set_source_rgba(.75, .85, 1., .35 * q), k.c.paint()))


def fold(k):
    """three weeks earlier: the laundry, a cart full of capes, you fold them."""
    x, y = XY("cape_room", -.35, 3.0)
    P(k, "BEN", "fold_cape", x, y, 1, over=dict(emo="neutral"))


ACT = {"c01_climax_wide": climax_wide, "c01_panic_run": panic_run, "c01_climax_ben": climax_ben, "c01_you": you, "c01_feet": feet,
       "c01_flames_stop": flames_stop, "c01_tilt_up": tilt_up, "c01_blaze_eye": blaze_eye, "c01_rosie_air": rosie_air,
       "c01_cant_fly": cant_fly, "c01_board_zero": board_zero, "c01_school": school, "c01_nobody": nobody, "c01_hero_day": hero_day,
       "c01_climax_matters": climax_matters, "c01_rewind": rewind, "c01_fold": fold}


def _worn(fn):
    def play(k):
        k.wear = {"BEN": dict(band="r")}
        fn(k)
    return play


for _n in ("climax_wide", "panic_run", "climax_ben", "you", "feet", "flames_stop", "tilt_up", "cant_fly", "climax_matters", "rewind"):
    ACT["c01_" + _n] = _worn(ACT["c01_" + _n])                  # Hero Day: he already has the red ankle band of c06
