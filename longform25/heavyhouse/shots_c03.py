"""c03 OUTSIDE EVERYTHING IS LIGHT — school, Maya next door, Maya visits. Painters keyed by action.
Outside the house Ben is feather-light (A2.float_walk / hop / float_over); inside, outsiders are crushed
(A2.heavy_walk, pinned_sit, crawl). The yard shots use the INTERIM yard stage until the street asset set lands."""
import math

import hh_kit as KT
import hh_sets as S
from hh_kit import (A, A2, I, F, HC, act, idle, talk, walking, wdx, finish, seg, ease, eout, sit, extra, extra_n,
                    dust, impact_lines, sunk, cookie_plate, H, MQ, PPM)
from sets_kit import box, oval, poly, line, label, halo, gradient
from longform25.assetlib.home import sofa as SOFA, chair as CHAIR, heavy_fx as HFX
from longform25.assetlib.nature import fence as FENCE, flowers as FLOWERS
from longform25.assetlib.street import trash_bin as BIN
from longform25.assetlib.vehicles import sedan as SEDAN, box_truck as TRUCK

HFX.MAT.setdefault("living_carpet", ("c7a58b", "b38f74", "8e6f58", "3c2c22", "5e4a3a"))   # this film's carpet colours
SW = 1000                          # sidewalk stage: people floor (on the pavement)
FENCE_G = 960                      # sidewalk fence ground line (just behind the walkers)
GS = S.SC["gym"]
RS = S.SC["gym_roof"]
ROOF_TOP = S.ROOF_Y - 26           # parapet top on the gym_roof stage
LAWN = F - 40                      # gym_roof lawn line


# ------------------------------------------------------------------ c03_n1 (porch → sidewalk)
def door_out(k):
    c, p, t = k.c, k.p, k.t
    d = -1
    x = 1450 + wdx(k, "BEN", .8, d)
    out = x < S.WALL_X - 40
    pose = A2.float_walk(t, d, .8) if out else walking(k, d, .8, "neutral", look=(-.6, 0))
    act(k, "BEN", x, F, pose)


def sidewalk_fence(k, x0=-200, x1=2600):
    FENCE.draw(k.c, (x0 + x1) / 2, FENCE_G, PPM, 1, {"length": (x1 - x0) / PPM})


def bin_finger(k):
    c, t = k.c, k.t
    sidewalk_fence(k)
    d = 1
    x = 700 + wdx(k, "BEN", .7, d)
    pose = A2.float_walk(t, d, .7, rail=(d * .34, -.80))
    rig = act(k, "BEN", x, SW, A.merge(pose, emo="smile", look=(.5, -.3)))
    near = "r"
    hx, hy = rig["hands"][near]
    BIN.draw(c, hx, hy + 1.06 * PPM - 8, PPM, 1, {})                       # hangs from one finger by its rim
    line(c, ((hx, hy - 6), (hx, hy + 14)), "1b1820", 10)
    MQ.prop(c, "bin", (hx, hy + 10), held_by=("BEN", near))


def ben_bounce(k):
    c, p = k.c, k.p
    sidewalk_fence(k)
    kk = seg(p, .05, .95)
    BIN.draw(c, BOUNCE_X - 230, SW, PPM, 1, {})                             # the bin he just left at the curb
    act(k, "BEN", BOUNCE_X + A2.hop_x(kk, .55) * H("BEN"), SW, A2.hop(kk, 1, .55, 0.))     # shadow follows
    if .8 < kk:
        dust(c, BOUNCE_X + .55 * H("BEN"), SW, seg(kk, .8, 1.), 80, 5, "e8e4dc")


BOUNCE_X = 1180                                                             # where bin_finger's walk ends (no CUT_JUMP)


def fence_walk(k):
    c, t = k.c, k.t
    sidewalk_fence(k)
    d = 1
    x = 800 + wdx(k, "BEN", .55, d)
    h = H("BEN")
    rail = (d * .06, (FENCE_G - 1.12 * PPM - SW) / h)
    act(k, "BEN", x, SW, A2.float_walk(t, d, .55, rail=rail))
    for j, x2 in enumerate((1900, 2250)):                                   # a neighbour walking a normal pace
        xx = x2 - 430 * (I.walk(k.t, .9, facing=-1)["travel"] - I.walk(k.t - k.u, .9, facing=-1)["travel"]) * (j + 1) * 0
    leaf = (t * 120) % 2400
    oval(c, 2400 - leaf, 520 + 60 * math.sin(t * 2), 12, 6, "e0a33a")


# ------------------------------------------------------------------ c03_n3 (gym)
def gym_kids(k, look_up=False, seed=0):
    xs_l = (420, 640)
    xs_r = (1640, 1860, 2060)
    for j, x in enumerate(xs_l):
        extra_n(k, j + seed, x, F, A.merge(A.hands_on_head(k.t, 1) if look_up else ready(k, 1), look=(.3, -.8) if look_up else (.8, 0)),
                scale=GS, h=430)
    for j, x in enumerate(xs_r):
        extra_n(k, j + 3 + seed, x, F, A.merge(A.hands_on_head(k.t, -1) if look_up else ready(k, -1), look=(-.3, -.8) if look_up else (-.8, 0)),
                scale=GS, h=430)


def ready(k, d):
    """Dodgeball ready stance: knees soft, both hands up in front at chest height on the facing side."""
    return A.merge(idle(k, d, "smile"), motion_yaw=.45 * d, root_y=.03,
                   reach={"l": (d * .17 - .03, -.62), "r": (d * .17 + .03, -.63)})


def ball(c, x, y, r=26):
    oval(c, x, y, r, r, "d8453b"); oval(c, x - r * .3, y - r * .35, r * .35, r * .25, "f08a7a")


def dodge_wide(k):
    c, p, t = k.c, k.p, k.t
    gym_kids(k)
    bx = 1150
    act(k, "BEN", bx, F, A.merge(idle(k, 1, "neutral" if p < .6 else "shock"), look=(.8, -.1)), scale=GS)
    act(k, "OMAR", 870, F, A.merge(idle(k, 1, "smile"), look=(.8, 0)), scale=GS)
    thrower = extra_n(k, 4, 1720, F, A.merge(A.hammer_overhead(seg(p, .1, .3), -1), emo="angry"), scale=GS, h=430)
    q = seg(p, .3, 1.)
    hx, hy = thrower["hands"]["l"]
    tx, ty = bx + 40, F - .85 * H("BEN", GS)
    if q <= 0:
        ball(c, hx, hy - 20, 26 * GS / .55)
    else:
        ball(c, hx + (tx - hx) * q, hy - 20 + (ty - hy + 20) * q - 60 * math.sin(math.pi * q), 26 * GS / .55)


def gym_hop(k):
    c, p, t = k.c, k.p, k.t
    gym_kids(k, look_up=p > .35, seed=1)
    # QA "hop not shown": a readable crouch (p .05-.32), then the take-off starts slow (ease-in) and only then rockets up
    kk = .24 * seg(p, .05, .32) + .28 * seg(p, .32, .9) ** 2.2
    act(k, "BEN", S.SKY_X, F, A2.hop(kk, 1, 5.0, 0.), scale=GS)
    if .3 < p < .6:
        dust(c, S.SKY_X, F, seg(p, .3, .6), 90, 6, "d9c7a6")
    if .36 < p < .8:                                                        # speed lines under him
        for j in range(3):
            x = S.SKY_X + (j - 1) * 46
            line(c, ((x, F - 40 - 120 * seg(p, .36, .8)), (x, F - 160 - 160 * seg(p, .36, .8))), "fff4e0", 5)
    q = seg(p, .2, 1.0)                                                     # ball passes where his face was (after lift-off)
    ball(c, 1900 - 1300 * q, F - .85 * H("BEN", GS) - 10, 26)
    if p > .55:
        box(c, S.SKY_X - 140, 0, 280, 140, "3e4760", 0)                     # skylight popped open
        poly(c, ((S.SKY_X - 140, 140), (S.SKY_X + 140, 140), (S.SKY_X + 170, 40), (S.SKY_X - 110, 40)), "9fd6f0")


def roof_land(k):
    c, p, t = k.c, k.p, k.t
    kk = .55 + .45 * seg(p, 0, .7)
    x0 = 1430
    act(k, "BEN", x0 + A2.hop_x(kk, .9) * H("BEN", RS), ROOF_TOP, A.merge(A2.hop(kk, 1, 3.0, 0.), look=(.4, .5) if kk > .85 else (.3, .8)), scale=RS)
    if kk > .84:
        dust(c, x0 + .9 * H("BEN", RS), ROOF_TOP, seg(kk, .84, 1), 70, 5, "c9ccd0")


def lawn_props(c):
    """Outside the gym doors: two bins, a bike rack with bikes, a door sign (scale RS)."""
    s = PPM * RS
    for x in (660, 740):
        BIN.draw(c, x, LAWN, s, 1, {})
    line(c, ((1330, LAWN - .75 * s), (1660, LAWN - .75 * s)), "8b8f99", 6)          # bike rack
    for x in range(1350, 1661, 52):
        line(c, ((x, LAWN), (x, LAWN - .75 * s), (x + 30, LAWN - .75 * s), (x + 30, LAWN)), "8b8f99", 5)
    for j, (x, col) in enumerate(((1400, "d8453b"), (1560, "3f7fc4"))):
        for w in (-.5, .5):
            c.set_source_rgb(.15, .15, .18); c.set_line_width(5)
            c.arc(x + w * s, LAWN - .33 * s, .33 * s, 0, math.tau); c.stroke()
        line(c, ((x - .5 * s, LAWN - .33 * s), (x - .1 * s, LAWN - .8 * s), (x + .35 * s, LAWN - .8 * s),
                 (x + .5 * s, LAWN - .33 * s)), col, 6)
        line(c, ((x - .1 * s, LAWN - .8 * s), (x, LAWN - .33 * s), (x + .35 * s, LAWN - .8 * s)), col, 6)
    box(c, 1010, LAWN - 2.3 * s - 64, 150, 54, "f6efe2", 6); label(c, "GYM", 1085, LAWN - 2.3 * s - 37, 30, "26365c")


def lawn_pair(k, speaker=None):
    c, t = k.c, k.t
    lawn_props(c)
    for j, x in enumerate((760, 1480, 1620)):                               # kids at the doors, looking up
        extra_n(k, j + 2, x, LAWN, A.merge(idle(k, 1 if x < 1100 else -1), look=(.2, -.9)), scale=RS, h=430)
    cpose = (A.merge(A.shout(t, 1, at=True), reach={"r": (.18, -1.05), "l": (-.08, -.38)}, look=(.4, -.9))
             if speaker == "COACH" else A.merge(idle(k, 1, "angry"), look=(.4, -.9), reach={"r": (.20, -.98)}))
    act(k, "COACH", 1000, LAWN, cpose, scale=RS)
    opose = (A.merge(A.hands_on_head(t, -1, "shock"), look=(-.2, -.9)) if speaker == "OMAR"
             else A.merge(A.hands_on_head(t, -1, "shock"), look=(-.2, -.9), mouth=.6))
    act(k, "OMAR", 1240, LAWN, opose, scale=RS)


def ben_on_parapet(k, x=1500, talking=False):
    c, t = k.c, k.t
    pose = A.merge(A.shrug(-1), emo="blush", look=(-.3, .7))               # standing on the roof edge, sheepish
    return act(k, "BEN", x, ROOF_TOP, pose, scale=RS)


def coach_shout(k):
    ben_on_parapet(k, 1500)                                                # the roof edge he shouts at is in the shot
    lawn_pair(k, "COACH")


def omar_how(k):
    lawn_pair(k, "OMAR")


def ben_roof(k):
    ben_on_parapet(k, 1600, True)


# ------------------------------------------------------------------ c03_n4 (Rosie's chairs, Dad's tyre)
def chair_stack(c, x, ground, n, d=1, s=PPM * .86):
    for j in range(n):
        CHAIR.draw(c, x + d * j * 3, ground - j * .14 * s, s, d, {})


def chair_tower(k):
    c, p, t = k.c, k.p, k.t
    for j, x in enumerate((180, 330, 480, 630, 780)):                      # finished stacks along the back wall
        chair_stack(c, x, F - 30, 9 + (j % 2))
    for j, x in enumerate((1780, 1930, 2080, 2230)):
        chair_stack(c, x, F - 30, 8 + (j % 3))
    d = 1
    x = 900 + wdx(k, "ROSIE", .7, d)
    pose = walking(k, d, .7, "neutral", look=(.6, -.2))
    pose.pop("ra", None)
    pose = A.merge(pose, arms_back=True, reach={"r": (.05, -1.08)})
    rig = act(k, "ROSIE", x, F, pose)
    hx, hy = rig["hands"]["r"]
    chair_stack(c, hx - 6, hy - 2, 10)                                      # stack sits ON her raised palm
    MQ.prop(c, "chairs", (hx, hy), held_by=("ROSIE", "r"))


CAR_X = 1500
CAR_L = 4.7 * PPM


def car_lifted(c, ang):
    """Sedan facing right on the driveway, rear lifted by ang (rad) about the front tyre. Returns rear bumper point."""
    fx = CAR_X + 1.39 * PPM
    c.save(); c.translate(fx, F); c.rotate(ang); c.translate(-fx, -F)
    SEDAN.draw(c, CAR_X, F, PPM, 1, {"colour": "red"})
    c.restore()
    rx, ry = CAR_X - CAR_L / 2 + 8, F - .42 * PPM
    dx, dy = rx - fx, ry - F
    return fx + dx * math.cos(ang) - dy * math.sin(ang), F + dx * math.sin(ang) + dy * math.cos(ang)


def tyre(c, x, y, r=.33 * PPM):
    oval(c, x, y, r, r, "2b2a31"); oval(c, x, y, r * .6, r * .6, "9aa0a8"); oval(c, x, y, r * .2, r * .2, "5d636b")


def tyre_lift(k, yoga=False):
    c, p, t = k.c, k.p, k.t
    ang = -.11 * (ease(seg(p, .08, .35)) if not yoga else 1.)
    bx, by = car_lifted(c, ang)
    h = H("DAD")
    dx = bx - 40
    reach_r = ((bx - dx) / h - .02, (by - F) / h + .01)
    if yoga:
        pose = A.merge(idle(k, 1, "smile"), motion_yaw=.4, blink=1., reach={"r": reach_r, "l": (-.10, -.98)}, arms_back=True,
                       lean=.14, root_y=.06)                                # bends to the low bumper (no rubber arm)
        pose["ankles"] = {"r": (.02, -.0385), "l": (.05, -.20)}
    else:
        pose = A.merge(idle(k, 1, "neutral"), motion_yaw=.6, look=(.7, .3), lean=.14, root_y=.08,  # bent to the bumper
                       reach={"r": reach_r, "l": (-.20, (-2 * .33 * PPM - 4) / h)})      # palm on top of the tyre
    if not yoga:
        r = .33 * PPM
        tx = dx - .20 * h
        tyre(c, tx, F - r)                                                  # new tyre stands on the driveway
        MQ.prop(c, "tyre", (tx, F - 2 * r), held_by=("DAD", "l"))
    rig = act(k, "DAD", dx, F, pose)
    if yoga:
        nx = 2050
        rig2 = extra(k, "NEIGHBOUR", "b98a6a", nx, F + 60, A.merge(A.clap(t, -1), look=(-.8, -.1), emo="happy"),
                     hair="bun", hair_col="d8d4cc", head="3a2a24", h=410)
        box(c, nx + 40, F + 60 - 300, 26, 160, "7fb8a8", 12)                 # rolled yoga mat under the arm


def yoga(k):
    tyre_lift(k, True)


# ------------------------------------------------------------------ c03_n5 – n7 (yard, interim street)
def yard_props(k, crushed=0.):
    c = k.c
    FENCE.draw(c, sum(S.YARD_FENCE) / 2, F - 10, PPM, 1, {"length": (S.YARD_FENCE[1] - S.YARD_FENCE[0]) / PPM})
    FLOWERS.draw(c, 1440, F - 6, PPM, 1, {})
    c.save()
    if crushed:
        c.translate(1290, F); c.scale(1, 1 - .5 * crushed); c.translate(-1290, -F)
    FLOWERS.draw(c, 1290, F - 6, PPM, 1, {})
    c.restore()


TRUCK_STOP = 2730                  # cab front ≈ 1790: Maya stands on her lawn left of it


def truck(k, x, wheel=0.):
    TRUCK.draw(k.c, x, F + 120, PPM, -1, {"wheel_angle": wheel})


def truck_arrives(k):
    c, p, t = k.c, k.p, k.t
    yard_props(k)
    q = eout(seg(p, 0, .7))
    x = TRUCK_STOP + 1500 * (1 - q)
    truck(k, x, (1500 * (1 - q)) / (.5 * PPM))
    act(k, "BEN", 980, F, A.merge(idle(k, 1, "neutral"), look=(.9, -.1)))


def maya_out(k):
    c, p, t = k.c, k.p, k.t
    yard_props(k)
    _maya_out(k)
    truck(k, TRUCK_STOP)                                                    # truck is nearer the camera: drawn over her


def _maya_out(k):
    c, p, t = k.c, k.p, k.t
    d = -1
    walk_end = .45
    u = min(k.u, walk_end * k.dur)
    hm = H("MAYA")
    t0 = k.t - k.u                                  # arrives clear of the truck's nose (QA: she was hidden behind it)
    x = 1600 - hm * (I.walk(t0 + walk_end * k.dur, .8, facing=d)["travel"] - I.walk(t0 + u, .8, facing=d)["travel"])
    if p < walk_end:
        act(k, "MAYA", x, F, walking(k, d, .8, "happy", look=(-.5, -.1)), cam="chest")
    else:
        up = ease(seg(p, walk_end, walk_end + .15))
        rig = act(k, "MAYA", x, F, A.merge(idle(k, 1, "happy"), motion_yaw=.6, look=(.6, -.3),
                                           reach={"l": (.12, -.70 - .1 * up), "r": (.26, -.70 - .1 * up)}), cam="hands")
        if .7 < p < .78:
            cx, cy = rig.get("camera", rig["head"][:2])
            halo(c, cx + 20, cy, 120, 120, "ffffff", .9)


def wave_hard(k):
    c, p, t = k.c, k.p, k.t
    yard_props(k)
    truck(k, TRUCK_STOP)
    lift = .25 * ease(seg(p, .6, 1.))
    pose = A.merge(I.wave(t * 1.8), motion_yaw=.3, emo="happy", look=(.8, -.1))
    if lift > 0:
        pose = A2.float_over(lift * .3, 1, .9, 1.25)
    air_shadow(c, FLOAT_X0, pose)
    act(k, "BEN", FLOAT_X0, F, pose, shadow=False)
    act(k, "MAYA", 1660, F, A.merge(idle(k, -1, "smile"), look=(-.8, -.1)), cam="chest")


FLOAT_X0, FLOAT_DIST = 820, 1.06


def air_shadow(c, x, pose, who="BEN"):
    """Ground shadow under a floating body: follows root_x, shrinks and fades with height."""
    h = H(who)
    up = max(0., -pose.get("root_y", 0.))
    c.save(); c.push_group()
    HC.person_shadow(c, x + pose.get("root_x", 0.) * h, F, h * .28 * (1 - .45 * min(1, up)))
    c.pop_group_to_source(); c.paint_with_alpha(1 - .6 * min(1, up)); c.restore()


def float_fence(k):
    c, p, t = k.c, k.p, k.t
    land = seg(p, .78, .86)
    yard_props(k, crushed=ease(land))
    truck(k, TRUCK_STOP)
    kk = .075 + .925 * seg(p, 0, .95)
    fp = A2.float_over(kk, 1, .95, FLOAT_DIST)
    air_shadow(c, FLOAT_X0, fp)
    act(k, "BEN", FLOAT_X0, F, fp, shadow=False)
    lx = FLOAT_X0 + FLOAT_DIST * H("BEN")
    if p > .8:
        for j in range(8):                                                  # petals fly up
            q = seg(p, .8, 1.)
            a = j * .8
            oval(c, lx + math.cos(a) * 160 * q, F - 60 - 200 * q + 220 * q * q, 9, 6, ("f0a6b8", "f2d45a", "ffffff")[j % 3])
    look = (-.8, -.6 + .8 * p)
    act(k, "MAYA", 1660, F, A.merge(idle(k, -1, "shock" if p > .3 else "smile"), look=look,
                                    reach={"l": (-.12, -.70), "r": (-.24, -.70)}), cam="hands")


BEN_BED = FLOAT_X0 + FLOAT_DIST * 443       # ≈ 1290, in her flower bed


def maya_fly(k):
    c, t = k.c, k.t
    yard_props(k, crushed=1.)
    act(k, "BEN", BEN_BED, F, A.merge(A.crouch(1, "blush", hands={"l": (.08, -.28), "r": (.20, -.28)}), look=(.8, -.4)))
    act(k, "MAYA", 1560, F, A.merge(talk(k, -1, "shock", .4), look=(-.8, .2)), cam="chest")


def ben_garden(k):
    c, t = k.c, k.t
    yard_props(k, crushed=1.)
    rig = act(k, "BEN", BEN_BED, F, A.merge(talk(k, 1, "blush", .3), look=(.8, -.1), reach={"r": (.22, -.62)}))
    hx, hy = rig["hands"]["r"]
    line(c, ((hx, hy), (hx + 6, hy - 70)), "5c9a5a", 5)
    oval(c, hx + 6, hy - 80, 20, 16, "f0a6b8"); oval(c, hx + 6, hy - 80, 7, 7, "f2d45a")
    act(k, "MAYA", 1560, F, A.merge(idle(k, -1, "smile"), look=(-.8, 0)), cam="chest")


def maya_laughs(k):
    c, t = k.c, k.t
    yard_props(k, crushed=1.)
    act(k, "BEN", BEN_BED, F, A.merge(idle(k, 1, "blush"), look=(.8, -.1)))
    b = .5 - .5 * math.cos(t * 9)
    act(k, "MAYA", 1560, F, A.merge(idle(k, -1, "laugh"), motion_yaw=-.3, mouth=.5 + .4 * b, lean=-.06 * b,
                                    reach={"l": (-.22, -.50), "r": (.18, -.52)}), cam="chest")


def ears_red(k):
    c, p, t = k.c, k.p, k.t
    yard_props(k, crushed=1.)
    rig = act(k, "BEN", BEN_BED, F, A.merge(idle(k, 1, "blush"), look=(.7, .2), motion_yaw=.25))
    hx, hy, r = rig["head"]
    a = .35 + .45 * ease(seg(p, .1, .5))
    for sd in (-1, 1):
        halo(c, hx + sd * r * .95, hy + r * .05, r * .32, r * .38, "ff3b4a", a)


# ------------------------------------------------------------------ c03_n8 – n12 (Maya visits)
def plate_in_hands(c, rig, sink=0.):
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    x, y = (lx + rx) / 2, (ly + ry) / 2 - 6 + sink
    cookie_plate(c, x, y, 1.0)
    MQ.prop(c, "cookies", (x, y), held_by=None)
    return x, y


def knock(k):
    c, p, t = k.c, k.p, k.t
    rap = abs(math.sin(t * 9)) if p < .35 else 0
    mrig = act(k, "MAYA", 1010, F, A.merge(idle(k, 1, "smile"), look=(.8, -.1),
                                           reach={"l": (.24, -.50), "r": (.30 + .03 * rap, -.52 - .20 * (p < .35))}), cam="chest")
    if p >= .35:
        plate_in_hands(c, mrig)
    else:
        (lx, ly) = mrig["hands"]["l"]
        cookie_plate(c, lx + 20, ly - 6, 1.0)
    d = -1
    q = seg(p, .3, .7)
    x = 1900 + wdx(k, "BEN", .9, d) if p > .3 else 1900
    if p > .3:
        u = k.u - .3 * k.dur
        hb = H("BEN")
        x = 1900 + hb * (I.walk(k.t, .9, facing=d)["travel"] - I.walk(k.t - u, .9, facing=d)["travel"])
        x = max(x, 1330)
        moving = x > 1331
        act(k, "BEN", x, F, walking(k, d, .9, "neutral") if moving else A.merge(idle(k, d, "shock"), look=(-.8, -.1)))
    else:
        act(k, "BEN", 1900, F, A.merge(idle(k, d, "neutral"), look=(-.8, 0)))


def ben_panic(k):
    c, t = k.c, k.t
    mrig = act(k, "MAYA", 1000, F, A.merge(idle(k, 1, "happy"), look=(.8, -.1), reach={"l": (.24, -.50), "r": (.30, -.52)}), cam="chest")
    plate_in_hands(c, mrig)
    act(k, "BEN", 1330, F, A.merge(A.nervous(t, -1), look=(-.8, -.1), reach={"l": (-.06, -.63), "r": (0., -.635)}))


def maya_step(k):
    c, p, t = k.c, k.p, k.t
    d = 1
    hm = H("MAYA")
    cross = .35
    u0 = min(k.u, cross * k.dur)
    t0 = k.t - k.u
    x = 900 + hm * (I.walk(t0 + u0, .8, facing=d)["travel"] - I.walk(t0, .8, facing=d)["travel"])
    if p < cross:
        rig = act(k, "MAYA", x, F, A.merge(walking(k, d, .8, "happy"), reach={"l": (.24, -.50), "r": (.30, -.52)}), cam="chest")
        plate_in_hands(c, rig)
    else:
        u1 = k.u - u0
        x += A2.gait_dx(A2.heavy_walk, k.t, u1, hm, d=d, speed=.3)
        pose = A2.heavy_walk(k.t, d, .3, 1.)
        pose = A.merge(pose, reach={"l": (.20, -.40), "r": (.26, -.42)}, emo="shock")
        rig = act(k, "MAYA", x, F, pose, cam="chest")
        px, py = plate_in_hands(c, rig, 10)
        q = seg(p, cross + .1, cross + .3)
        if q > 0:
            cookie_plate(c, px + 50, py + (F - py) * q * q, .5, 1)
    act(k, "BEN", 1800, F, A.merge(A.hands_on_head(t, -1, "scared") if p > cross else idle(k, -1, "smile"), look=(-.8, .1)))


SOFA_SINK = 46


def sofa_sunk(k, who, pose, sink, x=S.SOFA_X, cam="lap"):
    c = k.c
    rig = KT.sofa_sit(k, who, x, F + sink, pose)
    if sink > 1:                                                            # carpet lip over the sunk sofa feet
        poly(c, ((x - 270, F + sink + 4), (x - 240, F - 6), (x + 240, F - 6), (x + 270, F + sink + 4)), "bb9a80")
        line(c, ((x - 240, F - 6), (x + 240, F - 6)), "a8876e", 5)
    if who == "MAYA" and cam:
        HC.maya_camera(c, rig, rig["h"], cam, 1.)
    return rig


def sofa_drop(k):
    c, p, t = k.c, k.p, k.t
    hm = H("MAYA")
    walk_end, drop = .30, .38                      # QA teleport: she walks up to the seat, then the 100 G drop sits her
    seat_x = S.SOFA_X - .30 * KT.PPM
    if p < drop:
        t0 = k.t - k.u
        uu = min(k.u, walk_end * k.dur)
        x = seat_x - hm * (A2.heavy_walk(t0 + walk_end * k.dur, d=1, speed=.35)["travel"]
                           - A2.heavy_walk(t0 + uu, d=1, speed=.35)["travel"])
        KT.sofa_draw(c, S.SOFA_X, F)
        if p < walk_end:
            act(k, "MAYA", x, F, A2.heavy_walk(k.t, 1, .35, 1.), cam="chest")
        else:                                                               # knees give: quick squat down onto the seat
            q = ease(seg(p, walk_end, drop))
            act(k, "MAYA", x, F, A.merge(idle(k, 1, "shock"), root_y=.22 * q, lean=.08 * q, motion_yaw=.3,
                                        reach={"l": (.10, -.40), "r": (.22, -.42)}), cam="chest")
    else:
        sink = SOFA_SINK * ease(seg(p, walk_end, walk_end + .12))
        sofa_sunk(k, "MAYA", A2.pinned_sit(t, 1, .6 + .4 * seg(p, .5, 1)), sink)
        dust(c, S.SOFA_X, F, seg(p, walk_end, walk_end + .4), 260, 7, "d8c3ae")
    act(k, "BEN", 1750, F, A.merge(A.hands_on_head(t, -1, "scared") if p > walk_end else idle(k, -1, "neutral"), look=(-.8, .2)))
    q = seg(p, walk_end, 1.)
    sunk(c, lambda cc: cookie_plate(cc, 1450, F + 4, 1.0), 1450, F + 4, 30 * q, 160)


def maya_magnetic(k):
    c, t = k.c, k.t
    sofa_sunk(k, "MAYA", A.merge(A2.pinned_sit(t, 1, .5), look=(.2, -.8)), SOFA_SINK)
    act(k, "BEN", 1620, F, A.merge(A.nervous(t, -1), look=(-.8, .3), reach={"l": (-.06, -.63), "r": (0., -.635)}))
    sunk(k.c, lambda cc: cookie_plate(cc, 1450, F + 4, 1.0), 1450, F + 4, 30, 160)


def cookies_sink(k):
    """Insert: the plate of cookies presses down into the carpet (heavy_fx.sunk, carpet material): the pile parts,
    a ring of carpet dust puffs out, the cookies go under the fibres."""
    c, p, t = k.c, k.p, k.t
    gradient(c, 0, 0, 2400, 1350, "c7a58b", "b38f74")
    import random
    rnd = random.Random(3)
    for _ in range(900):
        oval(c, rnd.uniform(0, 2400), rnd.uniform(0, 1350), 4, 2.5, "bb9a80")
    sc = 4.2
    ppm = PPM * sc
    gx, gy = 1200, 820
    depth_px = 150 * ease(seg(p, .08, .85))

    def plate(cc, x, y, s_, d_=1, st=None):
        cookie_plate(cc, x, y - 14 * sc, sc, 5)
    HFX.sunk(c, gx, gy, ppm, plate, depth_px / ppm, width_m=150 * sc / ppm, material="living_carpet", seed=4, cracks=.6)
    dust(c, gx - 280, gy, seg(p, .1, .7), 260, 8, "d8c3ae", seed=3)
    dust(c, gx + 280, gy, seg(p, .14, .74), 260, 8, "d8c3ae", seed=5)
    if depth_px > 6:                                                        # creak lines as it goes down
        impact_lines(c, gx, gy - 80, seg(p, .1, .3), 340, 10, "fff4e0", 7)


def camera_lap(k):
    c, p, t = k.c, k.p, k.t
    rig = sofa_sunk(k, "MAYA", A.merge(A2.pinned_sit(t, 1, 1.), look=(.3, .8)), SOFA_SINK, cam=None)
    HC.maya_camera(c, rig, rig["h"], "lap", 1.)
    cx, cy = rig.get("camera", (S.SOFA_X, F - 200))
    for j in range(3):                                                      # pressure lines
        line(c, ((cx - 50 + j * 50, cy - 70 - 10 * math.sin(t * 9 + j)), (cx - 50 + j * 50, cy - 40)), "ffffff", 4)


def clock_spin(c, x, y, t, speed=30.):
    oval(c, x, y, 56, 56, "6d4a33"); oval(c, x, y, 46, 46, "fbf6ec")
    for j in range(12):
        a = j * math.tau / 12
        oval(c, x + 38 * math.sin(a), y - 38 * math.cos(a), 2.5, 2.5, "2a2533")
    a1 = t * speed
    line(c, ((x, y), (x + 34 * math.sin(a1), y - 34 * math.cos(a1))), "2a2533", 4)
    line(c, ((x, y), (x + 22 * math.sin(a1 / 12), y - 22 * math.cos(a1 / 12))), "2a2533", 6)


MAYA_CRAWL = .6                                # crawl speed: she reaches step three as the crawl shot ends


def maya_rest_x():
    """Where maya_crawl leaves her (end of c03_n11_01): the resting shots continue from exactly there."""
    from filmkit.core import registry, FPS
    sh = next(s_ for s_ in registry().shots if s_.action == "maya_crawl")
    t1, u = sh.stop / FPS, sh.duration
    return S.stair_point(0, .3)[0] + A2.gait_dx(A2.crawl, t1, u, H("MAYA"), d=1, speed=MAYA_CRAWL, slope=.55, strain=1.)


def maya_crawl(k):
    c, p, t = k.c, k.p, k.t
    clock_spin(c, 700, 470, t, 8.)
    hm = H("MAYA")
    x = S.stair_point(0, .3)[0] + A2.gait_dx(A2.crawl, k.t, k.u, hm, d=1, speed=MAYA_CRAWL, slope=.55, strain=1.)
    fl = S.stair_top(x - .05 * hm)
    act(k, "MAYA", x, fl, A2.crawl(t, 1, MAYA_CRAWL, .55, 1.), cam=None)
    act(k, "BEN", 820, F, A.merge(A.plead(t, 1), look=(.8, -.4)))


def maya_on_step(k, talking=False):
    """Maya stuck mid crawl-climb on step three (same crawl rig as maya_crawl, stopped): two bent legs, knees on the
    steps, hands on the step above, breathing hard."""
    c, t = k.c, k.t
    clock_spin(c, 700, 470, t, 8.)
    hm = H("MAYA")
    x = maya_rest_x()
    pose = A2.crawl(t, 1, 0., .55, 1.)
    pose = A.merge(pose, root_y=pose["root_y"] + .035 + .008 * math.sin(t * 2.4), emo="sad" if not talking else "angry",
                   mouth=.2 + .15 * abs(math.sin(t * 2.4)), look=(.6, .1))
    # two legs clearly apart (round 4: they overlapped into one): near knee on the lower step, far knee a step higher
    pose["ankles"] = {"r": (-.25, .005), "l": (-.07, -.085)}
    act(k, "MAYA", x, S.stair_top(x - .05 * hm), pose, cam=None)
    act(k, "BEN", 960, F, A.merge(A.plead(t, 1), look=(.8, -.3)))


def step_three(k):
    maya_on_step(k)


def maya_hates(k):
    maya_on_step(k, True)


def carry_sofa(k):
    c, p, t = k.c, k.p, k.t
    d = -1
    x = 1650 + wdx(k, "BEN", .5, d, fn=A2.carry_overhead)
    rig = act(k, "BEN", x, F, A2.carry_overhead(t, d, .5, .2))
    gx, gy = A2.overhead_grip(rig)
    KT.sofa_sit(k, "MAYA", gx, gy, A.merge(A2.pinned_sit(t, 1, .3), emo="blush", look=(-.3, .4)))
    HC.maya_camera(c, k.rigs["MAYA"], k.rigs["MAYA"]["h"], "lap", 1.)


SET_X = 1000
SOFA_OFF = 200


def set_down(k):
    """Overhead grip → the sofa slides forward over his hands → hands carry it forward (clear of his head) → lowered
    to the boards, hands on the near armrest. Draw order: sofa over Ben while overhead, Ben over the sofa after."""
    c, p, t = k.c, k.p, k.t
    d = -1
    h = H("BEN")
    a = ease(seg(p, .08, .34))                                              # slide forward overhead
    f = ease(seg(p, .36, .56))                                              # hands move forward (still high)
    b = ease(seg(p, .56, .88))                                              # lower to the floor
    hx = SET_X - 20 - .28 * h * f
    hy = F - 1.10 * h + .82 * h * b
    grip = 126 * b                                                          # grip slides from underside to armrest
    sofa_x = hx - SOFA_OFF * a
    sofa_g = hy + grip
    over = f < .5
    crouch = .14 * b
    pose = A.merge(A2.carry_overhead(t, d, 0., .2), root_y=crouch, look=(-.6, .5 * b), arms_back=over,
                   emo="blush" if b > .5 else "smile",
                   reach={"l": ((hx - 14 - SET_X) / h, (hy - F) / h), "r": ((hx + 14 - SET_X) / h, (hy - 4 - F) / h)})

    def sofa_and_maya():
        KT.sofa_sit(k, "MAYA", sofa_x, sofa_g, A.merge({"emo": "happy", "look": (.4, .2)}))
        HC.maya_camera(c, k.rigs["MAYA"], k.rigs["MAYA"]["h"], "chest", 1.)
    pose["arms_back"] = False                                               # QA: hands must stay visible on the frame
    sofa_and_maya(); act(k, "BEN", SET_X, F, pose)                          # head stays below the sofa base (hy < head top)


def same_time(k):
    c, t = k.c, k.t
    rig = KT.sofa_sit(k, "MAYA", SET_X - 20 - .28 * H("BEN") - SOFA_OFF, F, {"emo": "happy", "look": (.6, -.2)})
    HC.maya_camera(c, rig, rig["h"], "chest", 1.)
    act(k, "BEN", SET_X, F, A.merge(idle(k, -1, "blush"), look=(-.8, .2)))


ACT = {
    "door_out": door_out, "bin_finger": bin_finger, "ben_bounce": ben_bounce, "fence_walk": fence_walk,
    "dodge_wide": dodge_wide, "gym_hop": gym_hop, "roof_land": roof_land, "coach_shout": coach_shout,
    "omar_how": omar_how, "ben_roof": ben_roof, "chair_tower": chair_tower, "tyre_lift": tyre_lift, "yoga": yoga,
    "truck_arrives": truck_arrives, "maya_out": maya_out, "wave_hard": wave_hard, "float_fence": float_fence,
    "maya_fly": maya_fly, "ben_garden": ben_garden, "maya_laughs": maya_laughs, "ears_red": ears_red,
    "knock": knock, "ben_panic": ben_panic, "maya_step": maya_step, "sofa_drop": sofa_drop,
    "maya_magnetic": maya_magnetic, "cookies_sink": cookies_sink, "camera_lap": camera_lap,
    "maya_crawl": maya_crawl, "step_three": step_three, "maya_hates": maya_hates, "carry_sofa": carry_sofa,
    "set_down": set_down, "same_time": same_time,
}


def _line_dx(shot, u, who, speed, d, fn=None, scale=1.):
    from filmkit.core import registry, FPS
    cuts = [s for s in registry().shots if s.line is shot.line]
    t = shot.start / FPS + u
    lu = t - cuts[0].start / FPS if len(cuts) > 1 and all(s.action == shot.action for s in cuts) else u
    h = H(who, scale)
    if fn is None:
        return h * (I.walk(t, speed, facing=d)["travel"] - I.walk(t - lu, speed, facing=d)["travel"])
    return A2.gait_dx(fn, t, lu, h, d=d, speed=speed)


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    follow = {"fence_walk": ("BEN", .55, 1, A2.float_walk), "bin_finger": ("BEN", .7, 1, A2.float_walk),
              "carry_sofa": ("BEN", .5, -1, A2.carry_overhead), "chair_tower": ("ROSIE", .7, 1, None)}
    if a in follow:
        who, sp, d, fn = follow[a]
        cam = dict(cam); cam["cx"] += _line_dx(shot, u, who, sp, d, fn)
    if a == "gym_hop":
        cam = dict(cam); cam["cy"] -= 260 * ease(seg(p, .3, .8))
    if a == "roof_land":
        cam = CM.shake(cam, u, .68 * shot.duration, 10, .3)
    if a == "float_fence":
        cam = dict(cam); cam["cx"] += 300 * ease(p)
    if a == "sofa_drop":
        cam = CM.shake(cam, u, .4 * shot.duration, 14, .3)
    if a in ("coach_shout", "omar_how"):
        cam = CM.handheld(cam, u, 5)
    return cam
