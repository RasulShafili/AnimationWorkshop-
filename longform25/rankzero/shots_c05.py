"""c05 COST WAVE 1: Vale's map, Omar suspended, behind the gym, Rosie heard it, she walks home (rzC2)."""
import math

import rz_kit_c2 as K2
from rz_kit_c2 import (KT, K, M, F, RS, S, I, Chap, P, A, walk, seg, lerp, ease, clamp, cue_u, eout, lead, TAU, no_rec,
                       photo, photo_sf, aura, folded_cape, tuck)

CH = Chap("c05")
OFF = "office"
MAP = RS.marks(OFF)["rects"]["map"]
DOTS = RS.marks(OFF)["dots"]
GYM = "behind_gym"
G = RS.marks(GYM)["stand"]
BEN, OMAR = G["ben"], (349, 977)                                 # 3.05 m apart; Omar half a step nearer the lens, clear of the planter
DUSK = "home_street:dusk"


def dots(k, n=14, t0=None, every=.13, w=1.):
    """red glitch dots; t0 = shot time of the first one."""
    for i, (x, y) in enumerate(DOTS[:n]):
        q = 1. if t0 is None else clamp((k.u - t0 - i * every) / .16)
        if q <= 0:
            continue
        r = 7.5 * w * (1 + 1.3 * (1 - q))
        KT.halo(k.c, x, y, r * 2.6, r * 2.6, "ff3a3a", .5 * q)
        F.dot(k.c, x, y, r, "d8202a", q)
        F.dot(k.c, x - r * .3, y - r * .3, r * .3, "ffffff", .8 * q)


def wall_photos(k, idx=range(14), t0=None, every=.13, w=54):
    R = RS.marks(OFF)["rects"]
    for j, i in enumerate(idx):
        x, y, pw, _ = R[f"photo{i + 1}"]
        q = 1. if t0 is None else clamp((k.u - t0 - j * every) / .18)
        photo(k.c, x + pw / 2, y, w, i, .05 * math.sin(i * 3), pop=q)


# ------------------------------------------------------------------ n1: map, dots, photos
@CH.shot("map", OFF, 1290, 640, 1.42, cam=dict(z=(1., 1.10)))
def _(k):
    """she smooths the last loose corner of the map and pushes the pin in, on 'pins'."""
    c = k.c
    q = ease(seg(k.u, .25, .75))                                 # corner flattens
    x1, y1 = MAP[0] + MAP[2], MAP[1] + MAP[3]
    s = 74 * (1 - q)
    if s > 2:
        c.move_to(x1 + 2, y1 - s); c.line_to(x1 + 2, y1 + 2); c.line_to(x1 - s, y1 + 2); c.close_path()
        c.set_source_rgb(*I.C("e8ede8")); c.fill()
        c.move_to(x1, y1 - s); c.line_to(x1 - s * .78, y1 - s * .78); c.line_to(x1 - s, y1); c.close_path()
        c.set_source_rgb(*I.C("fffaf0")); c.fill_preserve(); c.set_source_rgb(*I.C("8a7a60")); c.set_line_width(2); c.stroke()
    px, py = x1 - 14, y1 - 12
    u = seg(k.u, .55, .95)
    pin = lambda r: (F.pin(c, px, py, 420), K2.rehand(c, "VALE", r, lead(1)[0]) if k.u < 1.5 else None)
    back = ease(seg(k.u, 1.6, 2.3))

    def pose(p):
        a, bk = lead(1)
        x, y, h = 1330, 933, K.height("VALE", KT.sc(k, 933))
        press = .012 * math.sin(math.pi * u)
        p["reach"] = {a: lerp(((px - 10 - x) / h + press, (py + 8 - y) / h), (.19, -.50), back), bk: (-.125, -.36)}
        p.update(look=(.8, -.35), emo="focused", motion_yaw=.6, face_yaw=.75)
        return p
    P(k, "VALE", "idle", 1330, 933, 1, over=pose, after=pin)


@CH.shot("dots", OFF, 1131, 500, 2.35, "wide", cam=dict(z=(1., 1.08)))
def _(k):
    dots(k, t0=.05, every=.13)


@CH.shot("photos", OFF, 1131, 500, 2.45, "wide", cam=dict(z=(1., 1.16)))
def _(k):
    """'in every photo': the prints slap on; the three in front are big: Omar in each."""
    dots(k)
    wall_photos(k, [i for i in range(14) if i not in (1, 2, 4)], t0=.0, every=.05)
    for j, (x, y, i, a) in enumerate([(930, 372, 1, -.05), (1140, 418, 2, .04), (1345, 380, 4, -.03)]):
        photo(k.c, x, y, 176, i, a, pop=clamp((k.u - .55 - .33 * j) / .2))


@CH.shot("kitphoto", OFF, 1131, 500, 2.45, "mcu", cam=dict(z=(1., 1.10)), insert=True)
def _(k):
    """'With his kit.' one print fills the frame, a red marker circles the kit."""
    c = k.c
    photo(c, 1131, 352, 370, 7, .02)
    q = ease(seg(k.u, .15, .75))
    if q > 0:
        c.save(); c.translate(990, 603); c.rotate(-.1)
        c.new_path()
        for j in range(61):
            a = -1.2 + j / 60 * (TAU + .5) * q
            f = c.line_to if j else c.move_to
            f((48 + j * .08) * math.cos(a), (62 + j * .05) * math.sin(a))
        c.set_source_rgb(*I.C("d8202a")); c.set_line_width(6); c.set_line_cap(1); c.stroke(); c.restore()


# ------------------------------------------------------------------ n2: the kit has wheels now
@CH.shot("wheels", "hallway", 1250, 800, 1.55, cam=dict(z=(1., 1.05), x=(-50, 70)))
def _(k):
    walk(k, "OMAR", 1080, 1060, 1, "kit_pull", after=lambda r: None)


# ------------------------------------------------------------------ v1: she reads the photos
@CH.shot("lobes", OFF, 1240, 660, 2.05, "medium", dlg=True, cam=dict(z=(1., 1.12), x=(0, 14)))
def _(k):
    """Vale beside the map with two prints: earlobes lit — and dark (she turns the second one up on 'dark')."""
    dots(k); wall_photos(k)
    c = k.c
    swap = ease(seg(k.u - cue_u(k, "dark"), -.25, .1))

    def pose(p):
        a, bk = lead(-1)
        p["reach"] = {a: (-.30, -.60), bk: (-.02, -.50)}
        p.update(look=lerp((-.8, .35), (-.4, .0), seg(k.u, 4.6, 5.3)), emo="focused" if k.u < 4.7 else "smile", motion_yaw=-.5)
        return p

    def prints(r):
        a, bk = lead(-1)
        hx, hy = r["hands"][a]
        w = 84
        photo(c, hx - 24 + 10 * swap, hy - w * .80 + 6 * swap, w, 5, -.10 - .28 * swap, pin=False)
        if swap > 0:
            photo(c, hx - 4, hy - w * (.80 + .12 * swap), w, 5, .10, dark=True, pin=False)
        K2.rehand(c, "VALE", r, a)
    P(k, "VALE", "talk", 1330, 940, -1, over=pose, after=prints)


# ------------------------------------------------------------------ n3: suspended
@CH.shot("desk", OFF, 1290, 760, 1.42, cam=dict(z=(1., 1.06)))
def _(k):
    dots(k); wall_photos(k)
    P(k, "VALE", "point", 1130, 938, 1, over=dict(emo="focused", mouth=0.))
    x, y = 1425, 1030
    k.at(1024, lambda: F.kit(k.c, 1555, 1024, RS.ppm(OFF, 1024), 2))
    P(k, "OMAR", "idle", x, y, -1, over=dict(emo="scared", look=(-.7, -.2), glow=1.))


@CH.shot("stamp", OFF, 1100, 860, 1.6, "cu", cam=dict(z=(1., 1.05)), insert=True, hits=[(-.42, .35, "none")])
def _(k):
    """the paper: OMAR, and the red SUSPENDED stamp comes down on the word."""
    c = k.c
    KT.rrect(c, 300, 520, 1700, 900, 0, "9a5a3a"); KT.rrect(c, 300, 500, 1700, 34, 0, "b87048")
    for j in range(6):
        c.rectangle(300, 590 + j * 120, 1700, 3); c.set_source_rgba(.35, .16, .08, .35); c.fill()
    c.save(); c.translate(1080, 860); c.rotate(-.04)
    c.rectangle(-352, -232, 720, 500); c.set_source_rgba(.2, .08, .05, .35); c.fill()
    KT.rrect(c, -360, -250, 720, 500, 6, "fffdf6", "b8b0a0", 2)
    KT.rrect(c, -330, -224, 190, 226, 4, "e6e0f6", "8a80a0", 2)
    sf = photo_sf(5, True)
    c.save(); c.rectangle(-324, -218, 178, 214); c.clip(); c.translate(-442, -218); c.scale(.98, .98); c.set_source_surface(sf, 0, -40); c.paint(); c.restore()
    KT.text(c, "OMAR", -110, -178, 54, "2c2558", "l")
    KT.text(c, "Class 11 · Rank 410", -110, -122, 28, "6a6480", "l")
    KT.text(c, "Power: glowing earlobes", -110, -82, 28, "6a6480", "l")
    KT.text(c, "until all tests are finished", -110, -28, 26, "6a6480", "l")
    for j in range(4):
        c.rectangle(-330, 40 + j * 44, 500 - 60 * (j % 2), 9); c.set_source_rgb(*I.C("ddd6ea")); c.fill()
    u = k.u - .42
    if u >= 0:                                                    # the print of the stamp
        c.save(); c.translate(60, 95); c.rotate(-.13)
        KT.rrect(c, -272, -52, 544, 104, 12, "d8202a", None, a=.0)
        I.rrect(c, -272, -52, 544, 104, 12); c.set_source_rgba(*I.C("d8202a"), .92); c.set_line_width(10); c.stroke()
        KT.text(c, "SUSPENDED", 0, 0, 82, "d8202a", a=.92); c.restore()
    c.restore()
    lift = (1 - ease(seg(k.u, .12, .42))) * 330 + ease(seg(k.u, .62, 1.1)) * 380
    x, y = 1140 + lift * .7, 905 - lift
    c.save(); c.translate(x, y); c.rotate(-.13)
    KT.rrect(c, -150, -8, 300, 46, 10, "5a2a1a", "2a120a", 4); KT.rrect(c, -34, -90, 68, 90, 24, "c8623a", "5a2a1a", 4); c.restore()
    K2.arm(c, x + 8, y - 88, -.62, 62, ln=15)


# ------------------------------------------------------------------ behind the gym: o1, b1, o2
def gym_pair(k, om, bn, stage=2, kit=True, wide=True):
    K2.ring(k, BEN[0], BEN[1], .15)
    m = RS.ppm(GYM, BEN[1])
    if kit:
        k.at(OMAR[1] - 6, lambda: F.kit(k.c, OMAR[0] - 128, OMAR[1] - 6, m, 2))
    om(); bn()


def ben_quiet(k, d=-1, emo="shame", **kw):
    P(k, "BEN", "shame", BEN[0], BEN[1], d, over=dict(emo=emo, **kw))


@CH.shot("excuses", GYM, 635, 810, 1.72, dlg=True, cam=dict(z=(1., 1.09)))
def _(k):
    hot = since_word(k, "make")

    def omar():
        P(k, "OMAR", "talk", OMAR[0], OMAR[1], 1, over=dict(emo="angry" if hot < 0 else "sad", glow=1., look=(.85, -.05)))
    gym_pair(k, omar, lambda: ben_quiet(k, look=(-.3, .75)))


def since_word(k, w, fb=.5):
    return KT.since(k, w, fb)


@CH.shot("cant", GYM, 960, 800, 3.0, "mcu", dlg=True, cam=dict(z=(1., 1.06)))
def _(k):
    gym_pair(k, lambda: None, lambda: ben_quiet(k, look=(-.75, .1) if k.lu < 1.1 else (-.2, .8)), kit=False)


@CH.shot("hiding", GYM, 420, 815, 2.6, "medium", dlg=True, cam=dict(z=(1., 1.12)))
def _(k):
    fin = k.lu - 2.0

    def omar():
        P(k, "OMAR", "point" if 0 < fin < 1.2 else "talk", OMAR[0], OMAR[1], 1, over=dict(emo="sad", glow=1., look=(.85, -.05)))
    gym_pair(k, omar, lambda: ben_quiet(k))


# ------------------------------------------------------------------ n4: he leaves; the corner; Rosie
@CH.shot("leaves", GYM, 720, 790, 1.55, cam=dict(z=(1., 1.03), x=(-30, 40)), waive=("HEAD_EDGE",))                      # Omar walks out of the picture
def _(k):
    K2.ring(k, BEN[0], BEN[1], .1)
    walk(k, "OMAR", OMAR[0] - 20, OMAR[1], -1, "kit_pull", over=dict(emo="sad", glow=1.))
    P(k, "BEN", "idle", BEN[0], BEN[1], -1, over=dict(emo="sad", look=(-.8, .1)))


def rosie_hover(k, x, y, d=-1, h=.5, emo="scared", glow=1., over=None, after=None):
    """Rosie floating h metres up at floor point (x, y)."""
    m = RS.ppm(k.st, y)
    hh = K.height("ROSIE", KT.sc(k, y))
    bob = .03 * math.sin(k.t * 3.2) * (h > .02)
    k.at(y - .5, lambda: (KT.halo(k.c, x, y, hh * .34, hh * .07, "2a1c48", .4), aura(k, x, y - h * m - hh * .5, hh, glow)))
    P(k, "ROSIE", "hover_low" if h > .02 else "idle", x, y, d, dy=(h + bob) * m, over=lambda p: {**p, **dict(emo=emo), **(over or {})}, after=after)


@CH.shot("corner", GYM, 1130, 760, 1.62, cam=dict(z=(1., 1.05), x=(0, 420), curve="ease"), waive=("HEAD_EDGE", "EDGE_CUT",))       # the pan leaves Ben and finds Rosie
def _(k):
    """pan past the corner of the wall: someone is floating there."""
    K2.ring(k, BEN[0], BEN[1], .1)
    P(k, "BEN", "idle", BEN[0], BEN[1], -1, over=dict(emo="sad", look=(-.8, .1)))
    rosie_hover(k, *G["rosie_hidden"], over=dict(mouth=.0))


@CH.shot("heard", GYM, 1735, 690, 4.3, "mcu", cam=dict(z=(1., 1.10)))
def _(k):
    rosie_hover(k, *G["rosie_hidden"], over=dict(mouth=.15, look=(-.85, .1 + .25 * seg(k.p, .4, .8)), fx=set()))


@CH.shot("fell", GYM, 1375, 760, 1.72, dlg=True, cam=dict(z=(1., 1.06)))
def _(k):
    """she comes round the corner; he turns: they look at each other."""
    K2.ring(k, BEN[0], BEN[1], .1)
    q = ease(seg(k.u, 0, .55))
    x, y = lerp(G["rosie_hidden"], G["rosie_step"], q)
    rosie_hover(k, x, y, h=.5, emo="sad", over=dict(mouth=0.))
    P(k, "BEN", "surprised" if k.u < 1.5 else "shame", BEN[0], BEN[1], 1, over=dict(emo="shock" if k.u < 1.5 else "shame", mouth=.12, fx=set()))


@CH.shot("answer", GYM, 1375, 770, 1.76, cam=dict(z=(1., 1.08)))
def _(k):
    """soft hold: he looks down; she sinks to the ground, her glow goes out on her own."""
    K2.ring(k, BEN[0], BEN[1], .1)
    q = ease(seg(k.u, .9, 2.1))
    rosie_hover(k, *G["rosie_step"], h=.5 * (1 - q), emo="cry" if k.u > 1.9 else "sad", glow=1 - q, over=dict(mouth=.0))
    P(k, "BEN", "shame", BEN[0], BEN[1], 1, over=dict(look=lerp((.8, 0.), (.2, .9), ease(seg(k.u, .2, .8)))))


# ------------------------------------------------------------------ n6, n7: she walks home
def cape_walk(k, x0, y, t1=None, emo="sad", look=(.5, .55), to=False, stand_emo=None, d=1):
    def after(r):
        folded_cape(k.c, "ROSIE", r, d)
    ov = lambda p: tuck(d, dict(p, _cape=False, look=look))
    return walk(k, "ROSIE", x0, y, d, t1=t1, to=to, emo=emo, over=ov, after=after, stand_over=lambda p: tuck(d, dict(p, _cape=False, look=look, emo=stand_emo or emo)))


def dusk_fliers(k, y0=235, n=2):
    for i in range(n):
        w = ("S3", "S9")[i % 2]
        s = .20 - .03 * i
        x = 500 + 260 * i + 235 * k.u
        y = y0 + 70 * i + 10 * math.sin(k.t * 2 + i)
        F.trail(k.c, [(x - 150 + 12 * j, y - 34 + 3 * math.sin(j * .5 + k.t)) for j in range(11)], k.t, 70)
        with no_rec():
            KT.mv(k, "cruise", w, x, y, 1, s, over=dict(blink=0))


@CH.shot("street", DUSK, 760, 700, 1.05, "wide", cam=dict(z=(1., 1.05), x=(-20, 90)))
def _(k):
    """everybody flies home over the roofs; Rosie walks, her cape under her arm."""
    dusk_fliers(k)
    cape_walk(k, 470, 982)

    def foreground():
        import rz_core as RC
        with S.cam(DUSK).on():
            x,y = RC.K.pt(-4.3,0,6)
            m = RC.K.pz(6)
            RC.line(k.c,((x,y-.3*m),(x,y-2*m)),"4a4468",.07*m)
            RC.S.box(k.c,x-.08*m,y-.3*m,.16*m,.3*m,"4a4468",3,1.5)
            RC.K.hydrant(k.c,-2.6,6.1,RC.CRIM)
    k.at(1100,foreground)


@CH.shot("walks", DUSK, 900, 860, 2.35, "medium", cam=dict(z=(1., 1.05), x=(-90, 55), curve="lin"))
def _(k):
    cape_walk(k, 830, 982, look=(.4, .65))


@CH.shot("decide", DUSK, 1185, 850, 2.9, "medium", cam=dict(z=(1., 1.12)))
def _(k):
    """at the garden gate she stops, lifts her head: she has decided."""
    q = ease(seg(k.u, .75, 1.3))
    cape_walk(k, 1150, 984, t1=.55, look=lerp((.4, .7), (.8, -.25), q), stand_emo="sad" if q < .5 else "focused")


@CH.shot("window", DUSK, 1330, 700, 1.38, cam=dict(z=(1., 1.07), y=(20, 5)))
def _(k):
    """Ben arrives alone and looks up at her lit window; her shadow draws the curtain shut."""
    c = k.c
    R = (1414, 430, 115, 105)                                     # upper right lit window of the house
    q = ease(seg(k.u, 1.1, 1.9))
    c.save(); c.rectangle(*R); c.clip()
    sx = R[0] + 58
    with no_rec():
        c.push_group()
        KT.mv(k, "idle", "ROSIE", sx, R[1] + 158, -1, .46, over=dict(_cape=False))
        c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(.28, .10, .22, 1.); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
        c.pop_group_to_source(); c.paint()
    k.rigs.pop("ROSIE", None)
    for s in (0, 1):                                             # curtains
        w = R[2] * (.12 + .40 * q)
        x0 = R[0] if s == 0 else R[0] + R[2] - w
        c.rectangle(x0, R[1], w, R[3]); c.set_source_rgba(*I.C("e0708e"), .96); c.fill()
        for j in range(4):
            c.rectangle(x0 + w * (j + .5) / 4, R[1], 2, R[3]); c.set_source_rgba(.5, .12, .25, .35); c.fill()
    c.restore()
    P(k, "BEN", "idle", 1262, 985, 1, over=dict(emo="sad", look=(.6, -.8), face_roll=-.08))


import cairo  # noqa: E402

CH.line("n1", ["map", "dots", "photos", "kitphoto"], [("a red", .30), ("and in", .57), ("with", .86, -.1)])
CH.line("n2", ["wheels"])
CH.line("v1", ["lobes"])
CH.line("n3", ["desk", "stamp"], [("suspended", .3)])
CH.line("o1", ["excuses"])
CH.line("b1", ["cant"])
CH.line("o2", ["hiding"])
CH.line("n4", ["leaves", "corner", "heard"], [("and around", .4), ("heard", .75, -.35)])
CH.line("r1", ["fell"])
CH.line("n5", ["answer"])
CH.line("n6", ["street", "walks"], [("rosie", .62, -.35)])
CH.line("n7", ["decide", "window"], [("you", .52)])
CUTS, ACT, AIR, INSERTS, WAIVE = CH.cuts, CH.acts, CH.air, CH.inserts, CH.waive
move = CH.move
