"""c06 COST WAVE 2 + LOW POINT: assembly, HAZARD, the cruel line, the shoebox, the note, Hero Day on the sofa (rzC2)."""
import math

import cairo

import rz_kit_c2 as K2
from rz_kit_c2 import (KT, K, M, F, RS, RC, S, I, CA, Chap, P, A, walk, sit, seg, lerp, ease, clamp, cue_u, since, eout, lead, TAU,
                       no_rec, aura, audience, AH, AH_BEN, on_tv, lower_third, crowd_wobble)

CH = Chap("c06")
STG = "assembly+stage"
ST = RS.marks(STG)["stage_stand"]
AM = RS.marks(AH)
BSEAT, RSEAT = AM["seats"]["ben"], AM["seats"]["rosie"]
AH_ROSIE = S.world(AH, RSEAT[0], AM["seat_floors"]["rosie"])


# ------------------------------------------------------------------ the hall seen from the audience: Vale + Omar on stage
def on_stage(k, vale=("talk", {}), omar=("idle", {})):
    for who, key, (mv, ov), d in (("VALE", "vale", vale, 1), ("OMAR", "omar", omar, -1)):
        q = ST[key]
        s = q["ppm"] / KT.PPM

        def paint(who=who, q=q, mv=mv, ov=ov, d=d, s=s):
            KT.halo(k.c, q["x"], q["y"], 60, 10, "2a1030", .5)
            KT.mv(k, mv, who, q["x"], q["y"], d, s, over=ov)
        k.at(720 + (who == "OMAR"), paint)
    k.at(719, lambda: F.kit(k.c, ST["kit"]["x"], ST["kit"]["y"], ST["kit"]["ppm"], 2))


def backs(k):
    """the audience from behind; Ben alone in his gap on the left, Rosie in row three on the right."""
    # Raise the motto on the same curtain to clear both heads.
    import rz_sets_school as school
    with S.cam(STG).on():
        z = school.AS_Z-.4
        RC.K.quad(k.c,-3.2,3.2,2.48,3.34,z,"5a2a58",0,out=False)
        RC.plate(k.c,0,3.04,z,6.2,.66,"TRUTH MAKES HEROES",RC.VIO2)
    fl = sorted(set(RS.marks(STG)["seat_floors"].values()))      # far … near
    by, ry = fl[1], fl[2]
    pick = lambda y, xm: min((q for q in K2.seats_of(STG) if q[2] == y), key=lambda q: abs(q[3] - xm))
    bs, rs = pick(by, -1.85), pick(ry, 1.85)
    # Reverse rows 1..5 use the same 1.15 m pitch and 3.05 m gap as the front.
    import random
    for row,z in enumerate((7.5,6.2,4.9,3.6,2.3)):
        def row_backs(z=z,row=row):
            with S.cam(STG).on():
                for i,x in enumerate(sorted(school.ah_cols())):
                    if math.hypot(-x-AH_BEN[0],5.4+1.15*row-AH_BEN[1])<=3.05:
                        continue
                    if row==2 and abs(x+AH_ROSIE[0])<.3:
                        continue
                    RC.kid(k.c,x,z,random.Random(53+row*32+i),"sit",face=.06*math.sin(k.t+i),back=True)
        k.at(S.cam(STG).zy(z),row_backs)
    for who, q in (("BEN", bs), ("ROSIE", rs)):
        k.at(q[2], lambda who=who, q=q: sitter_back(k, who, q))


def sitter_back(k, who, q):
    s = KT.sc(k, q[2])
    h = K.height(who, s)
    p = M.B.sit(k.t, 1, who, emo="neutral", hands="knees", yaw=.12)
    p["_cape"] = False
    seat_y = RS.marks(STG)["seats"][q[0]][1]
    KT.MQ.seat(k.c, q[1] - .2 * h, q[1] + .2 * h, seat_y)
    KT.act(k, who, q[1], seat_y + M.seat_top(who) * h, p, s, view="back")


@CH.shot("hall", STG, 1200, 720, .92, "wide", cam=dict(z=(1., 1.10), y=(0, -40)))
def _(k):
    on_stage(k, ("talk", dict(emo="focused")), ("idle", dict(emo="sad", look=(-.3, .7), glow=1.)))
    backs(k)


@CH.shot("stage", STG, 1160, 610, 2.5, "full", cam=dict(z=(1., 1.08)), waive=("HEAD_EDGE",))       # Ben from behind, front row, cropped like the other backs
def _(k):
    on_stage(k, ("point", dict(emo="focused")), ("idle", dict(emo="scared", look=(-.8, -.1), glow=1.)))
    backs(k)


@CH.shot("criminal", STG, 1310, 612, 4.2, "medium", cam=dict(z=(1., 1.10)))
def _(k):
    """a hard spotlight on Omar alone, shoulders up, hands where everybody can see them."""
    c = k.c
    q = ST["omar"]
    u = ease(seg(k.u, .1, .3))
    c.save()
    c.set_source_rgba(.07, .03, .12, .42 * u); c.paint()
    c.move_to(q["x"] + 120, 190); c.line_to(q["x"] + 150, 190); c.line_to(q["x"] + 105, q["y"] + 10); c.line_to(q["x"] - 95, q["y"] + 10); c.close_path()
    c.set_source_rgba(1, .95, .75, .30 * u); c.fill()
    KT.halo(c, q["x"], q["y"] - 2, 118, 20, "fff2c4", .75 * u)
    c.restore()
    on_stage(k, ("idle", dict(emo="focused")), ("idle", dict(emo="scared", look=(.1, .5), glow=1., reach={"l": (-.20, -.62), "r": (.20, -.62)}, motion_yaw=-.12, shrug=.02)))


# ------------------------------------------------------------------ the hall seen from the stage
def ben_sits(k, d=-1, **ov):
    from rz_sets_school import hall_chair
    def chairs(row):
        with S.cam(AH).on():
            for xm in ((1.25,1.85) if row==1 else (1.85,)):
                hall_chair(k.c,xm,5.4 if row==1 else 6.55)
    k.at(931,lambda: chairs(2))
    sit(k, "BEN", "ben", d, over=dict(dict(emo="scared", mouth=0., look=(-.6, 0.)), **ov))
    k.at(1020,lambda: chairs(1))


def rosie_sits(k, **ov):
    sit(k, "ROSIE", "rosie", 1, over=dict(dict(emo="focused", mouth=0.), **ov))


def rosie_up(k, up=1., pointing=False, **ov):
    """she rises out of row three: a flier stands up by floating over the heads (4 m from Ben: her power holds)."""
    y = AM["seat_floors"]["rosie"]
    m = RS.ppm(AH, y)
    if up < .03:
        return rosie_sits(k)
    x, h = RSEAT[0], up * .98 + .03 * math.sin(k.t * 3)
    hh = K.height("ROSIE", KT.sc(k, y))
    k.at(y + 1, lambda: aura(k, x, y - h * m - hh * .5, hh, .8 * up))

    def pose(p):
        p.update(emo="sad", mouth=0.)
        if pointing:
            q = M.pose("point", k.t, 1, "ROSIE")
            p.update(reach=q["reach"], look=(.9, .1), _point=q["_point"], emo="focused")
        p.update(ov)
        return p
    P(k, "ROSIE", "hover", x, y, 1, dy=h * m, over=pose, depth=y + 2)


@CH.shot("stands", AH, 1130, 740, 1.62, dlg=True, cam=dict(z=(1., 1.10), x=(0, 30)))
def _(k):
    """Rosie gets up in row three and says it; on 'brother' she points across the aisle at Ben."""
    y = AM["seat_floors"]["rosie"]
    up = ease(seg(k.u, -.40, .35))
    hot = since(k, "brother", .7)
    audience(k, turn=lambda x, z, j: (AH_ROSIE[0] - x) * .5 if k.lu > .35 + (j % 7) * .06 else 0., skip=[AH_ROSIE])
    rosie_up(k, up, hot > -.25)
    ben_sits(k, look=(-.85, 0.), emo="shock" if hot > .1 else "scared")


@CH.shot("turn", AH, 1200, 760, .92, "wide", cam=dict(z=(1., 1.10), x=(0, 60)))
def _(k):
    """every head swings round to Ben, a wave from Rosie's row to the walls."""
    def turn(x, z, j):
        d = math.hypot(x - AH_ROSIE[0], z - AH_ROSIE[1])
        q = ease(seg(k.u, .15 + d * .09, .45 + d * .09))
        return lerp((AH_ROSIE[0] - x) * .5, max(-1, min(1, (AH_BEN[0] - x) * .8)), q)
    audience(k, turn=turn, skip=[AH_ROSIE])
    y = AM["seat_floors"]["rosie"]
    rosie_up(k, 1.)
    ben_sits(k, look=(-.5 + 1.0 * seg(k.p, .4, .9), 0.))


@CH.shot("empty", AH, 1500, 840, 2.15, "medium", cam=dict(z=(1.12, .80), curve="lin"))
def _(k):
    """pull back: one kid, a hole of empty chairs."""
    audience(k, turn=lambda x, z, j: (AH_BEN[0] - x) * .8, skip=[AH_ROSIE])
    rosie_up(k, 1.)
    ben_sits(k, emo="scared", look=(-.7 + 1.4 * seg(k.p, .35, .6), .2), shrug=.02, lean=.018 * math.sin(k.t * 2.2))


# ------------------------------------------------------------------ n3: the scanner, the teacher
@CH.shot("scream", AH, 1010, 900, 1.55, cam=dict(z=(1., 1.75), x=(0, 185), y=(0, 5), curve="ease"))
def _(k):
    """Vale marches in from the side, the scanner screaming; at 3 m the needle slams into NULL."""
    audience(k, turn=lambda x, z, j: (AH_BEN[0] - x) * .5, skip=[AH_ROSIE])
    ben_sits(k, look=(-.9, .1))
    x, y = AM["stand"]["vale_3m"]
    t1 = 1.15
    xx, mov = KT.gait_x(k, "VALE", KT.sc(k, y), x - 30, 1, "walk", 0., t1, True)
    u = seg(k.u, .1, t1 + .25)

    def ov(p):
        q = M.scanner(k.t, 1, "VALE", 1., 1., clamp(.3 + .7 * u ** 1.5 + .02 * math.sin(k.t * 47)))
        if mov:
            w = M.pose("walk", k.t, 1, "VALE")
            q.update({a: w[a] for a in ("ankles", "root_y", "travel", "foot_roll") if a in w})
        q["mouth"] = 0.
        return q
    P(k, "VALE", "scanner", xx, y, 1, over=ov)
    if u >= 1:
        k.at(y - 300, lambda: K2.ring(k, *(BSEAT[0], AM["seat_floors"]["ben"]), .6 * math.exp(-2 * (k.u - t1 - .25))))


TZ0, TZ1 = 8.4, 5.45


def teacher(k, u):
    """he drifts over the seats reading aloud; 3 m from Ben the power goes: a ballistic drop into the front row.
    u = seconds after he crosses the circle (negative before). → floor row for depth sorting, impact age"""
    x1, z1 = 4.42, 8.1                                            # where the horizontal distance to Ben is 3.0 m
    h0 = 4.0
    ti = .12 + math.sqrt(2 * (h0 - .3) / 9.8)
    vx, vz = (3.72 - x1) / ti, (5.40 - z1) / ti
    if u < 0:
        xm, z, h = x1 - vx * u * -.55 * -1, z1, h0 + .06 * math.sin(k.t * 2.6)
        xm = x1 + .75 * -u
    else:
        q = min(u, ti)
        xm, z = x1 + vx * q, z1 + vz * q
        h = max(.3, h0 - 4.9 * max(0, q - .12) ** 2)
    x, y = S.pt(AH, xm, z)
    m = RS.ppm(AH, y)
    if u < 0:
        k.at(y, lambda: KT.halo(k.c, x, y - h * m - .9 * m, .9 * m, 1. * m, "fff2c0", .55))
        P(k, "TEACHER", "hover_teach", x, y, -1, dy=h * m)
    else:
        def paint():
            p = M.fall_land(min(.25 + u, .25 + math.sqrt(2 * 3. / 9.8) - .01) if u < ti else .25 + math.sqrt(6 / 9.8) + u - ti, -1, "TEACHER")
            p["_off"] = (0., 0.)
            for kk in ("_impact",):
                p.pop(kk, None)
            KT.act(k, "TEACHER", x, y - h * m, p, KT.sc(k, y))
            if u >= ti:
                KT._burst(k.c, x, y - h * m, 1.5 * m, u - ti, "dust", .6, 5)
        k.at(y + 4, paint)
        bq = min(u, ti + .5)                                     # the book falls too
        bx, by = S.pt(AH, x1 + .2 + vx * .9 * bq, z1 + vz * bq + .1)
        bh = max(.02, h0 + .9 - 4.9 * bq * bq)
        k.at(by + 6, lambda: book(k.c, bx, by - bh * m, m, k.u * 6 if bh > .05 else .3))
    return u - ti


def book(c, x, y, m, a):
    c.save(); c.translate(x, y); c.rotate(a)
    for s in (-1, 1):
        K._poly(c, [(0, 0), (s * .15 * m, -.05 * m), (s * .15 * m, .08 * m), (0, .11 * m)], "fbf6e6", "6a3a24", 2)
    c.restore()


@CH.shot("ceiling", AH, 1790, 330, 1.95, cam=dict(z=(1., 1.05), y=(0, 15)))
def _(k):
    audience(k, turn=lambda x, z, j: (AH_BEN[0] - x) * .8, skip=[AH_ROSIE])
    ben_sits(k)
    teacher(k, k.u - k.dur - .02)


@CH.shot("drop", AH, 1700, 675, 1.02, "wide", cam=dict(z=(1., 1.22), y=(-40, 150), curve="crash"), air=True, hits=[(-.99, .7, "none")])
def _(k):
    age = teacher(k, k.u)
    audience(k, turn=lambda x, z, j: (3.7 - x) * .8 if k.u > .5 else (AH_BEN[0] - x) * .8, skip=[AH_ROSIE], hop=math.exp(-3 * age) if age > 0 else 0)
    ben_sits(k, emo="shock", look=(.8, .1), fx={"shockwhite"} if age > 0 else set())
    k.at(AM["seat_floors"]["ben"] - 60, lambda: K2.ring(k, BSEAT[0], AM["seat_floors"]["ben"], .8 * math.exp(-2.5 * k.u), .5))


# ------------------------------------------------------------------ n4: HAZARD, the band, the gate
ROWS6 = [("1", "ROSIE", "9,415", "wing"), ("2", "TWIN I", "8,940", "fist"), ("3", "TWIN II", "8,939", "fist"), ("40", "BLAZE", "5,570", "flame"),
         ("57", "PIP", "5,102", "wind"), ("203", "GOAT GIRL", "2,260", "goat"), ("410", "OMAR", "12", "ear"), ("0", "BEN", "0", "none")]


@CH.shot("hazard", "main_hall+board", 1200, 640, 1.16, "wide", cam=dict(z=(1., 1.22), y=(0, 70), curve="late"))
def _(k):
    u = seg(k.u, cue_u(k, "hazard") - .35, cue_u(k, "hazard") + .05)
    KT.board(k, ROWS6, hot=7, glow="ffcb45" if u < .5 else "ff2a2a", flip={7: (u, ("!", "BEN", "HAZARD", "none"))})
    for w, x, y, d in (("S2", 800, 1096, 1), ("S5", 930, 1130, 1), ("S7", 1470, 1130, -1), ("S0", 1610, 1100, -1)):
        if k.u > 2.75:                                           # they turn and walk away from her
            walk(k, w, x, y, -d, t0=2.75, emo="scared")
            continue
        P(k, w, "surprised" if u >= .5 else "idle", x, y, d, over=dict(look=(.5 * d, -.7), fx=set()))
    A(k, "BEN", M.pose("idle", k.t, 1, "BEN"), 1200, 1178, view="back")


HALL = "hallway"


@CH.shot("band", HALL, 1105, 975, 3.5, "medium", cam=dict(z=(1., 1.06)), hits=[(-.72, .35, "none")])
def _(k):
    """Vale's hand snaps the red band on; it beeps; two pairs of hero shoes shuffle back out of the circle."""
    y = 1062
    on = k.u > .72
    sf = K2.ring
    sf(k, 1100, y, .5 * math.exp(-2 * (k.u - .72)) if on else 0.)
    m = RS.ppm(HALL, y)
    P(k, "BEN", "idle", 1100, y, 1, over=dict(band="r", beep=k.u > .95) if on else {}, after=lambda r: hand(r))
    for w, x0, d in (("BLAZE", 1310, -1), ("S3", 905, 1)):
        if k.u > 1.35:                                           # turn round and step out of the circle
            walk(k, w, x0, y - 26, -d, t0=1.35, t1=2.2, emo="scared", depth=y - 26)
        else:
            P(k, w, "idle", x0, y - 26, d, over=dict(emo="scared"), depth=y - 26)

    def hand(r):
        q = ease(seg(k.u, .10, .68)) - ease(seg(k.u, 1.0, 1.7))
        ax, ay = r["ankles"]["r"]
        hx, hy = lerp((1290, 1168), (ax + 27, ay - 6), q)
        if not on:
            F.band(k.c, hx - 26, hy + 2, k.t, m * .95, True)
        K2.arm(k.c, hx, hy, .52, 17, ln=16)


@CH.shot("banned", "academy", 1140, 960, 1.42, cam=dict(z=(1., 1.05), x=(30, -20)))
def _(k):
    """the gate behind him: his own poster crossed out; heroes inside step back; he walks away, beeping."""
    c = k.c
    poster(c, 1404, 865, 74)
    walk(k, "BEN", 1010, 1190, -1, emo="sad", over=dict(band="r", look=(-.4, .7)))
    for w, x, y, d in (("S1", 1130, 996, -1), ("S6", 1215, 985, -1), ("S9", 1290, 1000, -1), ("S4", 1180, 960, -1)):
        P(k, w, "idle", x, y, d, over=dict(emo="scared", look=(-.7, .2)))
    P(k, "VALE", "scanner", 1330, 1066, -1, over=dict(mouth=0.))


def poster(c, x, y, w):
    h = w * 1.35
    c.save(); c.translate(x, y); c.rotate(.02)
    KT.rrect(c, -w / 2, -h / 2, w, h, 4, "fffaf0", "a01820", 3)
    KT.rrect(c, -w / 2 + 4, -h / 2 + 4, w - 8, h * .20, 3, "d8202a")
    KT.text(c, "BANNED", 0, -h / 2 + 4 + h * .10, w * .20, "ffffff")
    c.save(); c.rectangle(-w / 2 + 5, -h * .28, w - 10, h * .60); c.clip()
    with no_rec():
        K.draw(c, "BEN", 0, h * .92, dict(M.pose("idle", .3, 1, "BEN"), blink=0, mouth=0), .3, w / 74 * .32)
    c.restore()
    c.new_path(); c.arc(0, h * .03, w * .33, 0, TAU); c.set_source_rgba(.84, .12, .16, .9); c.set_line_width(w * .07); c.stroke()
    c.move_to(-w * .23, h * .03 - w * .23); c.line_to(w * .23, h * .03 + w * .23); c.stroke()
    c.restore()


# ------------------------------------------------------------------ home, upstairs
HH = "home_hall:night+norosie_shut+withrosie_open"
HN = "home_hall:night+norosie_shut"
HS = RS.marks("home_hall:night")
BEN_H, ROS_H, ROS_IN = HS["stand"]["ben_3m"], HS["stand"]["rosie"], HS["stand"]["rosie_in"]
OPEN = HS["rects"]["rosie_opening"]
BEN_H = (590, 1165)


def ben_home(k, mv="idle", d=1, **ov):
    P(k, "BEN", mv, BEN_H[0], BEN_H[1], d, over=dict(dict(band="r"), **ov))


def rosie_home(k, mv="idle", x=ROS_H[0], y=ROS_H[1], d=-1, **ov):
    P(k, "ROSIE", mv, x, y, d, over=dict(dict(_cape=False), **ov))


@CH.shot("spotlight", HH, 930, 900, 1.55, dlg=True, cam=dict(z=(1., 1.10), x=(0, -50)))
def _(k):
    ben_home(k, "talk", emo="angry", look=(.9, -.1), lean=.07, reach={"r": (.27, -.56), "l": (-.12, -.36)})
    rosie_home(k, "idle", emo="shock" if k.u > 1.0 else "sad", mouth=.1, look=(-.8, -.1))


@CH.shot("regret", HH, 670, 890, 2.40, "mcu", cam=dict(z=(1., 1.12)))
def _(k):
    q = .85 + k.u * .75
    P(k, "BEN", "cruel_regret", BEN_H[0], BEN_H[1], 1, t=q, over=dict(band="r"))


@CH.shot("goes_in", HH, 1100, 880, 1.48, cam=dict(z=(1., 1.03), x=(-30, 42)))
def _(k):
    """she turns without a word and walks into her room; his hand is still half up."""
    ben_home(k, "idle", emo="sad", reach={"r": (.24, -.52), "l": (-.12, -.36)}, look=(.9, -.05))
    t0 = .16
    q = clamp((k.u - t0) / 1.42)
    if q >= 1:
        return
    x, y = lerp(ROS_H, (OPEN[0]+OPEN[2]+85, 1000), q)
    if k.u < t0:
        rosie_home(k, emo="cry", mouth=0., look=(-.3, .8))
    else:
        w = lambda p: {**M.pose("walk", (k.u - t0) * .94, 1, "ROSIE", emo="cry"), "_cape": False, "mouth": 0.}
        def exit_room():
            k.c.save()
            k.c.rectangle(0,0,OPEN[0]+OPEN[2],1350); k.c.clip()
            KT.mv(k,"walk","ROSIE",x,y,1,KT.sc(k,y),over=w)
            k.c.restore()
        k.at(1029,exit_room)


def shoebox_walk(k, x, y, d, moving):
    def ov(p):
        q = dict(_cape=False, emo="sad", look=(d * .8, .1), mouth=0.)
        if moving:
            w = M.pose("walk", k.t, d, "ROSIE")
            q.update({a: w[a] for a in ("ankles", "root_y", "travel", "foot_roll", "motion_yaw") if a in w})
        return q
    P(k, "ROSIE", "shoebox", x, y, d, over=ov)


@CH.shot("returns", HH, 1010, 890, 1.55, cam=dict(z=(1., 1.10), x=(0, -60)))
def _(k):
    y = ROS_H[1] - 8
    x, mov = KT.gait_x(k, "ROSIE", KT.sc(k, y), 1180, -1, "walk", 0., 1.55, True)
    shoebox_walk(k, x, y, -1, mov)
    ben_home(k, "idle", emo="sad", look=(.85, 0.))


def box_insert(k, sorry_zoom=False):
    """the open box in her hands, straight on: the tiny cast on tissue paper."""
    c = k.c
    KT.halo(c, 1200, 700, 640, 420, "ffd9a0", .30)
    s = 1750
    x, y = 1200, 1010 + 5 * math.sin(k.t * 1.4)
    F.shoebox(c, x, y, s, True)
    for i in range(9):                                            # dust in the lamp light
        q = (k.t * .10 + i * .618) % 1
        F.dot(c, 820 + (i * 97) % 760, 940 - 520 * q, 2.6, "fff0cc", .7 * math.sin(math.pi * q))
    K2.arm(c, x - .205 * s, y - .055 * s, math.pi - .55, 64, ln=11, sleeve="f07fb4", skin="f1c7a3", rim="a83a72")
    c.save(); c.translate(x + .205 * s, y - .055 * s); c.scale(-1, 1)
    K2.arm(c, 0, 0, math.pi - .55, 64, ln=11, sleeve="f07fb4", skin="f1c7a3", rim="a83a72"); c.restore()


@CH.shot("box", "home_hall:night", 1200, 760, 1.12, "cu", cam=dict(z=(1., 1.18)), insert=True)
def _(k):
    box_insert(k)


@CH.shot("sorry", "home_hall:night", 1105, 800, 2.35, "ecu", cam=dict(z=(1., 1.16), x=(0, 10)), insert=True)
def _(k):
    box_insert(k)


@CH.shot("forgave", HH, 900, 880, 1.72, dlg=True, cam=dict(z=(1., 1.13)))
def _(k):
    last = since(k, "didn't", .85)
    P(k, "ROSIE", "shoebox", 1180, ROS_H[1] - 8, -1, over=dict(_cape=False, emo="sad" if last < .4 else "cry", look=(-.8, -.05) if k.lu > .9 else (-.45, .8)))
    ben_home(k, "idle", emo="sad" if last < 0 else "shame", mouth=0., look=(.85, .1) if last < .1 else (.2, .9))


def door_leaf(k, ang):
    """Rosie's door leaf about its right hinge: 0 = shut in the frame, 1.9 rad = open toward us (thin strips = true perspective)."""
    c = k.c
    ox,oy,w,h = OPEN
    hinge = ox+w
    def pt(u,v):
        scale = 1150/(1150-w*u*math.sin(ang))
        return hinge-w*u*math.cos(ang)*scale,585+(oy+v*h-585)*scale
    def panel(l,t,r,b,col):
        RC.poly(c,[pt(l,t),pt(r,t),pt(r,b),pt(l,b)],col,1.6)
    side = 9*math.sin(ang)
    a,b = pt(1,0),pt(1,1)
    RC.poly(c,[a,b,(b[0]+side,b[1]),(a[0]+side,a[1])],"8b455f",1.3)
    if abs(math.cos(ang))<.006:
        return
    panel(0,0,1,1,"dc8ba3")
    panel(.16,.10,.84,.48,"c97993")
    panel(.16,.59,.84,.91,"c97993")
    RC.oval(c,*pt(.9,.53),max(1,8*abs(math.cos(ang))),8,RC.GOLD,1)
    if ang < math.pi/2:
        x,y = pt(.5,.42)
        c.save(); c.translate(x,y); c.scale(math.cos(ang),1)
        KT.rrect(c,-75,-24,150,48,3,"fff6f0","a74a75",2)
        KT.text(c,"ROSIE",0,10,31,"c8507a")
        RC.star(c,0,-96,33,RC.GOLD,1.8)
        c.restore()


@CH.shot("closes", HN, 1240, 850, 1.75, "medium", cam=dict(z=(1., 1.10), x=(0, 60)), waive=("POP",))              # the door shuts in front of her
def _(k):
    """the box stays on the floor; the door swings shut, slowly, without a sound."""
    q = ease(seg(k.u, .35, 2.45))
    ang = lerp(1.95, 0., q)
    c = k.c

    def inside():
        c.save(); c.rectangle(*OPEN); c.clip()
        KT.mv(k, "idle", "ROSIE", ROS_IN[0] + 6, 1024, -1, KT.sc(k, 1034), over=dict(_cape=False, emo="sad", look=(-.4, .7), reach={"l": (-.15, -.37), "r": (.16, -.50)}))
        c.restore()
    if q < .995:
        k.at(1000, inside)
    k.at(1031, lambda: door_leaf(k, ang))
    k.at(1100, lambda: F.shoebox(c, 1110, 1112, RS.ppm("home_hall:night", 1112), True))
    ben_home(k, "idle", emo="sad", look=(.85, 0.))


@CH.shot("alone", "home_hall:night", 880, 880, 1.45, cam=dict(z=(1.12, .94), curve="lin"))
def _(k):
    k.at(1100, lambda: F.shoebox(k.c, 1110, 1112, RS.ppm("home_hall:night", 1112), True))
    ben_home(k, "shame", emo="shame", look=(.4, .8))


# ------------------------------------------------------------------ the note
BR = "ben_room:night"
GAP = "ben_room:night+gap"


@CH.shot("bed", BR, 960, 850, 1.45, cam=dict(z=(1., 1.08), x=(0, 60)))
def _(k):
    q = RS.seat(BR,"bed")
    q["y"] = S.cam(BR).pt(0,.34,4.025)[1]
    q["ppm"] = S.cam(BR).pz(4.025)
    s = q["ppm"]/KT.PPM
    h = K.height("BEN",s)
    floor = S.cam(BR).zy(4.00)
    def seated():
        KT.MQ.seat(k.c,q["x"]-.25*h,q["x"]+.25*h,q["y"])
        p = M.B.sofa(k.t,1,"BEN","sad")
        p.update(look=(.3,.8),band="r",mouth=0.)
        floor_pose(p,h,q["y"],M.B.SOFA_SEAT("BEN"),floor)
        KT.act(k,"BEN",q["x"],floor,p,s)
    k.at(floor,seated)
    k.at(1200, lambda: None)


@CH.shot("slides", GAP, 1200, 790, 1.22, "wide", cam=dict(z=(1., 1.10)))
def _(k):
    """two shoe shadows in the light under the door; the pink note slides through the gap."""
    c = k.c
    for i in range(2):
        step = ease(seg(k.u,.65+.21*i,1.15+.21*i))
        x = 1110+180*i+550*step
        y = 707-22*math.sin(math.pi*step)
        c.save(); c.rectangle(0,681,2400,30); c.clip()
        c.translate(x,y)
        c.move_to(-53,0); c.line_to(-50,-30); c.line_to(6,-31)
        c.curve_to(10,-14,55,-25,60,-3); c.line_to(59,0); c.close_path()
        c.set_source_rgba(.1,.05,.08,.9*(1-step)); c.fill()
        c.restore()
        KT.halo(c,x,y,90,17,"1a0a14",.50*(1-step))
    u = ease(seg(k.u, .30, .95))
    y = 706 + 105 * ease(seg(k.u, .55, 1.25))
    c.save(); c.rectangle(0, 703, 2400, 700); c.clip()
    c.translate(1200, y); c.transform(cairo.Matrix(1, 0, -.12, .62, 0, 0))
    c.rectangle(-190, 6, 390, 214); c.set_source_rgba(.1, .03, .05, .35 * u); c.fill()
    F.note(c, 0, 0, 1650, max(.02, u)); c.restore()
    F.berries(c, 1035, y + 60, k.t, 170 * max(.05, u))


@CH.shot("smells", BR, 1560, 850, 2.2, "medium", cam=dict(z=(1., 1.10)))
def _(k):
    """he holds it under his nose: strawberries."""
    q = ease(seg(k.u, .15, .7))

    def note(r):
        a, bk = lead(1)
        hx, hy = r["hands"][a]
        H = r["h"]
        k.c.save(); k.c.translate(hx + .01 * H, hy - .125 * H); k.c.rotate(-.12)
        KT.rrect(k.c, -.10 * H, 0, .20 * H, .125 * H, 3, "ffafcd", "a83a72", 2)
        for j in range(3):
            k.c.rectangle(-.075 * H, (.03 + .03 * j) * H, (.15 - .04 * (j == 2)) * H, .008 * H); k.c.set_source_rgba(.5, .1, .3, .55); k.c.fill()
        k.c.restore()
        K2.rehand(k.c, "BEN", r, a)
        F.berries(k.c, hx + .16 * H, hy - .04 * H, k.t, H * .42)
    P(k, "BEN", "idle", 1580, 1091, 1, over=lambda p: dict(emo="sad" if k.u < .8 else "smile", band="r", blink=1. if .85 < k.u < 1.5 else 0., look=(.4, .5),
                                                         reach={"r": lerp((.24, -.50), (.225, -.60), q), "l": (-.125, -.355)}, fx={"blush"} if k.u > .8 else set()), after=note)


@CH.shot("note", BR, 1200, 700, 1.25, "ecu", cam=dict(z=(1., 1.12)), insert=True)
def _(k):
    """three words, in June's round hand."""
    c = k.c
    KT.halo(c, 1200, 680, 700, 460, "ffd0e2", .35)
    c.save(); c.translate(1200, 690 + 4 * math.sin(k.t * 1.3)); c.rotate(-.035)
    c.rectangle(-424, -238, 870, 500); c.set_source_rgba(.12, .03, .1, .35); c.fill()
    KT.rrect(c, -440, -250, 880, 500, 8, "ffb3cf", "c05a88", 3)
    for j in range(6):
        c.rectangle(-410, -150 + j * 72, 820, 2); c.set_source_rgba(.85, .35, .55, .35); c.fill()
    c.rectangle(-440, -4, 880, 5); c.set_source_rgba(.8, .35, .55, .25); c.fill()
    words = [("I'M", "i'm", .84), ("NOT", "not", .88), ("SCARED.", "scared", .92)]
    x = -392
    for w, q, fb in words:
        a = 1.
        KT.text(c, w, x, -20, 90, "7a1c4a", "l", a=lerp(.0, 1., a))
        c.set_font_size(90); x += c.text_extents(w).x_advance + 26
    KT.text(c, "— J", 300, 140, 84, "7a1c4a")
    strawberry(c, -330, 140, 46)
    c.restore()
    for s in (-1, 1):
        c.save(); c.translate(1200 + s * 432, 800); c.scale(s, 1)
        K2.arm(c, 0, 0, .75, 70, "2879dc", "f2c9a4", ln=12, rim="123f86"); c.restore()
    F.berries(c, 830, 850, k.t, 300)


def strawberry(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 1); c.curve_to(-1.1, .3, -1., -.6, 0, -.55); c.curve_to(1., -.6, 1.1, .3, 0, 1); c.set_source_rgb(*I.C("e8364a")); c.fill_preserve()
    c.set_source_rgb(*I.C("7a1020")); c.set_line_width(.07); c.stroke()
    for i, (a, b) in enumerate([(-.4, -.1), (.35, -.15), (0, .15), (-.25, .4), (.28, .4)]):
        c.arc(a, b, .055, 0, TAU); c.set_source_rgb(*I.C("ffe08a")); c.fill()
    for i in range(5):
        a = -math.pi / 2 + (i - 2) * .55
        c.move_to(0, -.5); c.line_to(math.cos(a) * .55 + .1, -.5 + math.sin(a) * .5); c.line_to(math.cos(a) * .55 - .1, -.42 + math.sin(a) * .4); c.close_path()
        c.set_source_rgb(*I.C("3f9a48")); c.fill()
    c.restore()


# ------------------------------------------------------------------ Hero Day
SN = "stadium:night+withcrowd"


from functools import lru_cache


@lru_cache(maxsize=3)
def stage_patch(st):
    # Both the baked crowd and the animated pass can obscure the stage.
    cam = S.cam(st)
    x,y = cam.pt(-25,11.4,80)
    x2,y2 = cam.pt(-7,0,80)
    x,y = int(x)-3,int(cam.pt(-25,11.4,86)[1])-4
    box = x,y,int(x2)+10,int(y2)+5
    im = S.bake(st.replace("+withcrowd","")).crop(box)
    data = bytearray(im.convert("RGBA").tobytes("raw","BGRA"))
    return cairo.ImageSurface.create_for_data(data,cairo.FORMAT_ARGB32,*im.size),x,y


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
    masked_crowd(k, amp=amp)
    c.restore()
def masked_crowd(k, amp=2.2):
    crowd_wobble(k, amp=amp)
    sf,x,y = stage_patch(k.st)
    c,cam = k.c,S.cam(k.st)
    c.save()
    for left,right,bottom,top,z in [(-25,-7,1.4,11.4,86),(-25,-7,0,1.4,80)]:
        a,b = cam.pt(left,top,z)
        u,v = cam.pt(right,bottom,z)
        c.rectangle(a-1,b-1,u-a+2,v-b+2)
    c.clip()
    c.set_source_surface(sf,x,y)
    c.paint()
    c.restore()


def fireworks(k, pts, m=1.):
    for j, (x, y, t0, col) in enumerate(pts):
        a = (k.t * .9 + t0) % 1.7 / 1.1
        if a > 1:
            continue
        KT.halo(k.c, x, y, 260 * m, 200 * m, col, .30 * (1 - a))
        for i in range(22):
            an = i * TAU / 22 + j
            r = 150 * m * eout(a) * (.75 + .25 * (i % 2))
            px, py = x + math.cos(an) * r, y + math.sin(an) * r + 50 * m * a * a
            k.c.move_to(px, py); k.c.line_to(px - math.cos(an) * 24 * m * (1 - a), py - math.sin(an) * 24 * m * (1 - a))
            k.c.set_source_rgba(*I.C(col), 1 - a); k.c.set_line_width(4 * m); k.c.set_line_cap(1); k.c.stroke()


@CH.shot("heroday", "stadium_high:night+withcrowd", 1200, 640, .86, "wide", cam=dict(z=(1.12, 1.), curve="lin"))
def _(k):
    stand_crowd(k, amp=2.)
    fireworks(k, [(520, 205, .1, "ff7ab8"), (1960, 190, .7, "ffd34a"), (1500, 170, 1.2, "8fe8c8"), (960, 160, .4, "c9a0ff"), (1240, 150, .9, "ffd34a"), (1740, 160, .2, "ff7ab8")], .8)
    for j in range(27):
        a = TAU*j/27 + .07*k.u
        radius = 1 + .20*math.cos(5*a)
        x,y = 1200+520*radius*math.cos(a), 914+102*radius*math.sin(a)
        mood = ("watch","clap","idle","clap")[j%4]
        KT.spr(k.c,j*5+j%3,mood,x,y,1.89*RS.ppm(k.st,y),k.t*1.9+j*.31,1 if x<1200 else -1)
    sweep(k, [(520, 330), (1880, 330)])


def sweep(k, src):
    """searchlights sweeping over the sky."""
    c = k.c
    for j, (x, y) in enumerate(src):
        a = -math.pi / 2 + .45 * math.sin(k.t * .9 + j * 2)
        for w, al in ((.05, .10), (.025, .12)):
            c.move_to(x, y); c.line_to(x + math.cos(a - w) * 900, y + math.sin(a - w) * 900); c.line_to(x + math.cos(a + w) * 900, y + math.sin(a + w) * 900); c.close_path()
            c.set_source_rgba(1, .96, .8, al); c.fill()


FANS = [(-6.3, 6.9, 3), (-4.9, 6.4, 7), (-3.4, 7.0, 1), (3.2, 6.9, 5), (4.8, 6.4, 9), (6.2, 7.0, 10), (-7.0, 8.4, 0), (-5.4, 8.8, 11), (-3.8, 8.5, 4), (-2.3, 9.0, 8), (2.4, 8.8, 2), (4.0, 8.4, 6), (5.6, 8.9, 0), (7.2, 8.5, 3)]


@CH.shot("fans", SN, 1200, 800, 1.06, "wide", cam=dict(z=(1., 1.10), y=(20, -30)))
def _(k):
    """fifty thousand: the full bowl behind, the kids at the rope in front, waving flags at different moments."""
    stand_crowd(k, amp=5.)
    fireworks(k, [(500, 190, .3, "ffd34a"), (1780, 160, 1.0, "ff7ab8")])
    for xm, z, i in FANS:
        x, y = S.pt(SN, xm, z)
        d = 1 if xm < 0 else -1
        mv = "cheer" if i % 3 else "clap"
        P(k, CA.extra(i), mv, x, y, d, t=k.t + i * .37, after=(lambda r, i=i: flag(k, r, i)) if mv == "cheer" and i % 2 else None)


def flag(k, r, i):
    c = k.c
    hx, hy = min(r["hands"].values(), key=lambda q: q[1])
    H = r["h"]
    c.save(); c.translate(hx, hy); c.rotate(.18 * math.sin(k.t * 7 + i))
    K._line(c, [(0, .05 * H), (0, -.30 * H)], "f4eee2", .018 * H)
    pts = [(0, -.30 * H)] + [(.04 * H * j, (-.30 + .012 * math.sin(k.t * 9 + j)) * H) for j in range(1, 7)] + [(.04 * H * j, (-.16 + .012 * math.sin(k.t * 9 + j)) * H) for j in range(6, -1, -1)]
    K._poly(c, pts, ("ff7ab8", "ffcb45")[i % 4 // 2], "3a2038", .008 * H)
    F.star(c, .12 * H, -.23 * H, .05 * H)
    c.restore()


@CH.shot("show", SN, 1240, 520, 1.12, "wide", cam=dict(z=(1., 1.06)), air=True, waive=("ELBOW", "ARM_DIR",))    # she is upside down in the loop
def _(k):
    """Rosie's opening show: loops with a pink trail in the searchlights."""
    stand_crowd(k, amp=3.)
    c = k.c
    s = .62
    h = K.height("ROSIE", s)

    def at(t):
        ph = TAU * t / 1.8
        return 1250 + 250 * math.sin(ph) + 60 * (t - 1), 560 - 215 * (1 - math.cos(ph))
    t = k.u + .25
    for q in (.12, .5):
        KT.halo(c, *at(t), h * (1.6 - q), h * (1.6 - q), "fff2c8", .22)
    F.trail(c, [at(t - .035 * (34 - j)) for j in range(34)], k.t, h * .62)
    x, y = at(t)
    x2, y2 = at(t + .02)
    ang = math.atan2(x2 - x, -(y2 - y))
    p = M.pose("loop", 0., 1, "ROSIE")
    p.update(_rot=ang, _off=(0, 0), emo="smile", mouth=.4, _vel=((x2 - x) / .02 / h, (y2 - y) / .02 / h))

    def paint():
        ox, oy = K.hip_of("ROSIE", 0, 0, h, p)
        KT.act(k, "ROSIE", x - ox, y - oy, p, s)
    k.at(1000, paint)


@CH.shot("fridge", SN, 720, 1000, 1.62, cam=dict(z=(1., 1.05), x=(-40, 60)))
def _(k):
    """Omar leans into a kit taller than he is."""
    stand_crowd(k, amp=3.)
    walk(k, "OMAR", 440, 1190, 1, "kit_push", over=dict(glow=1.))
    for xm, z, i in ((-6.4, 10.4, 3), (-1.3, 10.6, 8), (-.2, 10.2, 5)):
        x, y = S.pt(SN, xm, z)
        P(k, CA.extra(i), "surprised" if i == 8 else "idle", x, y, 1 if xm < -3 else -1, t=k.t + i, over=dict(fx=set(), look=(-.7, -.4) if xm > -3 else (.7, -.3)))


LV = "home_living:night"
TVS = "home_living:night+tv"
TV = RS.marks(TVS)["rects"]["tv"]


def tv_light(k):
    """TV flicker on the room (the TV is behind the camera)."""
    a = .10 + .05 * math.sin(k.t * 7) * math.sin(k.t * 3.1)
    KT.halo(k.c, 1200, 1050, 900, 520, "a9b8ff", a)


def floor_pose(p, h, seat_y, top, floor):
    """Anchor the soles and shadow to floor. Preserve torso and hand heights."""
    delta = (floor - seat_y) / h - top
    p["root_y"] -= delta
    p["reach"] = {lab:(x,y-delta) for lab,(x,y) in p["reach"].items()}
    return p


def sofa_edge(stage, name):
    q = RS.seat(stage,name)
    cam = S.cam(stage)
    q.update(y=cam.pt(0,.30,3.57)[1],ppm=cam.pz(3.57))
    return q


def sofa_ben(k, over=None, band=True):
    """Ben on the plate's own sofa, front view, feet on the rug."""
    q = sofa_edge(LV, "right")
    s = q["ppm"] / KT.PPM
    h = K.height("BEN", s)
    top = M.B.SOFA_SEAT("BEN")
    q["x"] += 25

    def paint():
        KT.MQ.seat(k.c, q["x"] - .3 * h, q["x"] + .3 * h, q["y"])
        p = M.pose("sad_sofa", k.t, 1, "BEN")
        p.update(over or {})
        floor = S.cam(LV).zy(3.53)
        floor_pose(p,h,q["y"],top,floor)
        KT.act(k, "BEN", q["x"], floor, p, s)
    k.at(q["floor"], paint)
    return h


def table_box(k, kept=False):
    m = RS.ppm(LV, 1190) * .93
    x, y = RS.marks(LV)["props"]["shoebox"]
    k.at(1500, lambda: F.shoebox(k.c, x - 92, y + 14, m, True, kept))


@CH.shot("sofa", LV, 1200, 860, 1.30, cam=dict(z=(1., 1.10)))
def _(k):
    sofa_ben(k)
    table_box(k)
    k.post.append(lambda: tv_light(k))


@CH.shot("beep", LV, 1290, 1075, 2.75, "medium", cam=dict(z=(1., 1.08)))
def _(k):
    sofa_ben(k)
    table_box(k)


def sofa_backs(k, who="BEN"):
    """Ben from behind on the sofa in the +tv plate."""
    q = RS.seat(TVS, "ben")
    s = q["ppm"] / KT.PPM
    h = K.height(who, s)
    k.at(q["floor"], lambda: sitter_tv(k, q, s, h))


def sitter_tv(k, q, s, h):
    p = M.B.sit(k.t, 1, "BEN", yaw=.12)
    KT.MQ.seat(k.c, q["x"] - .2 * h, q["x"] + .2 * h, q["y"])
    KT.act(k, "BEN", q["x"], q["y"] + M.seat_top("BEN") * h, p, s, view="back")


TSRC = (760, 720, 960, 540)                                      # stadium part in the TV picture


def tv_blaze(k, move="walk", src=TSRC, x0=1.6, **ov):
    def draw(c):
        z = 7.4
        x, y = S.pt(SN, 0, z)
        s = KT.sc(k, y, SN)
        if move == "walk":
            xx, _ = KT.gait_x(k, "BLAZE", s, x + 150, -1, "walk")
            KT.mv(k, "walk", "BLAZE", xx, y, -1, s, over=dict(smoke=1., emo="confident", mouth=0.))
        else:
            KT.mv(k, move, "BLAZE", x, y, -1 if move != "stare_hands" else 1, s, over=dict(dict(smoke=1.), **ov))
        r = k.rigs.get("BLAZE")
        if r:
            for j, (hx, hy) in enumerate(r["hands"].values()):
                F.smoke(c, hx, hy - 4, k.t + j * .4, 95 if move == "stare_hands" else 60)
        k.rigs.pop("BLAZE", None)
    on_tv(k, *TV, "stadium:night+withcrowd", src, draw)


@CH.shot("tv", TVS, 1200, 700, 1.22, "wide", cam=dict(z=(1., 1.25), y=(0, -90)))
def _(k):
    tv_blaze(k)
    KT.halo(k.c, 1200, 760, 620, 330, "a9b8ff", .16)
    sofa_backs(k)


@CH.shot("captain", TVS, 1200, 543, 2.9, "wide", cam=dict(z=(1., 1.04)), near=False)
def _(k):
    """the TV picture: Blaze waves to the bowl, the strap says who he is again."""
    tv_blaze(k, "wave", src=(890, 940, 620, 349), emo="confident", mouth=.2)
    lower_third(k.c, *TV, "BLAZE", "HERO DAY CAPTAIN — AGAIN", seg(k.u, .0, .35))


@CH.shot("smoking", TVS, 1200, 543, 2.9, "wide", cam=dict(z=(1., 1.10)), near=False)
def _(k):
    """closer: he looks at his hands; they smoke, they will not stop."""
    tv_blaze(k, "stare_hands", src=(1035, 962, 330, 186), emo="sad" if k.u < 1.2 else "scared")


CH.line("n1", ["hall", "stage", "criminal"], [("omar", .45), ("like", .72, -.05)])
CH.line("r1", ["stands"])
CH.line("n2", ["turn", "empty"], [("the empty", .42)])
CH.line("n3", ["scream", "ceiling", "drop"], [("a teacher", .38, -.45), ("drops", .64, -.05)])
CH.line("n4", ["hazard", "band", "banned"], [("you", .47), ("you're", .78, -.1)])
CH.line("b1", ["spotlight"])
CH.line("n5", ["regret", "goes_in"], [("take", .5, -.3)])
CH.line("n6", ["returns", "box", "sorry"], [("inside", .32), ("sorry", .72, -.5)])
CH.line("r2", ["forgave"])
CH.line("n7", ["closes", "alone"], [("somehow", .5)])
CH.line("n8", ["bed", "slides", "smells", "note"], [("note", .15), ("smells", .42, -.05), ("three", .66)])
CH.line("n9", ["heroday", "fans", "show", "fridge"], [("fifty", .28), ("rosie", .5), ("omar", .73)])
CH.line("n10", ["sofa", "beep"], [("beeping", .5, -.2)])
CH.line("n11", ["tv", "captain", "smoking"], [("captain", .43), ("hands", .65, -.1)])
CUTS, ACT, AIR, INSERTS, WAIVE = CH.cuts, CH.acts, CH.air, CH.inserts, CH.waive
move = CH.move
