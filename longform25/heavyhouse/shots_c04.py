"""c04 THE TURN + c05 THE MACHINE. Dial readings in this stretch: 100 → 101 → 103 (c04_n4) → 140 (c05_n1) →
200 (c05_n4, street pull) → 300 (c05_n7). The knob is broken from c04_n4 on (dial knob='broken', tape torn)."""
import math

import hh_kit as KT
import hh_sets as S
import hh_scenes as SC
from hh_kit import A, A2, I, F, HC, act, idle, talk, walking, wdx, seg, ease, eout, H, MQ, PPM, dust, impact_lines, extra, extra_n
from sets_kit import box, oval, poly, line, label, halo, gradient
import shots_c01 as C01
import shots_c03 as C03

G = S.SEAM
DX, DY = S.DIAL_XY
SW = 1120                                     # street sets: sidewalk floor


# ------------------------------------------------------------------ c04_n1 – n5 (night kitchen)
def knob_night(k):
    c, p, t = k.c, k.p, k.t
    act(k, "BEN", 1985, F, A.merge(idle(k, 1, "neutral"), motion_yaw=.45, look=(.55, -.75), arms_back=True,
                                   reach={"l": (-.12, -.47), "r": (.10, -.47)}))
    halo(c, DX, DY, 300, 300, "ffcf7a", .10 + .05 * math.sin(t * 2))


def knob_close(k):
    SC.knob_close(k, SC.dial_state(100, .9))


def thought_cloud(c, x, y, r, tail_to, q=1.):
    """White thought cloud centred (x, y), radius r, with three small puffs trailing to tail_to."""
    a = .95 * q
    for j in range(9):
        ang = j / 9 * math.tau
        c.set_source_rgba(1, 1, 1, a); c.arc(x + r * .78 * math.cos(ang), y + r * .55 * math.sin(ang), r * .38, 0, math.tau); c.fill()
    c.set_source_rgba(1, 1, 1, a); c.save(); c.translate(x, y); c.scale(1, .72); c.arc(0, 0, r, 0, math.tau); c.restore(); c.fill()
    for j in range(3):
        u = (j + 1) / 4
        c.set_source_rgba(1, 1, 1, a)
        c.arc(x + (tail_to[0] - x) * (.55 + .4 * u), y + r * .6 + (tail_to[1] - y - r * .6) * u, r * (.14 - .03 * j), 0, math.tau); c.fill()


def ben_thinks(k):
    c, p, t = k.c, k.p, k.t
    rig = act(k, "BEN", 1930, F, A.merge(idle(k, 1, "sad"), motion_yaw=.3, look=(.4, -.7),
                                         reach={"r": (.10, -.70), "l": (-.06, -.52)}))
    q = ease(seg(p, .1, .3))
    if q <= 0:
        return
    cx, cy, r = 1560, 485, 215                                            # whole cloud inside the frame
    hx, hy, hr = rig["head"]
    thought_cloud(c, cx, cy, r, (hx - hr, hy - hr), q)
    c.save()
    c.save(); c.translate(cx, cy); c.scale(1, .72); c.arc(0, 0, r * .86, 0, math.tau); c.restore(); c.clip()
    gradient(c, cx - r, cy - r, 2 * r, 2 * r, "f4dcc8", "e8c6ae")
    s = .42
    for i in range(7):                                                   # tiny staircase
        x0, y0 = cx - 230 + i * 62 * s * 2, cy + 160 - i * 38 * s * 2
        box(c, x0, y0, 62 * s * 2 + 4, 14, "c99466", 3); box(c, x0, y0 + 12, 62 * s * 2, 400, "8a5c3c", 0)
    u = seg(p, .3, 1.)
    i = min(6, 1 + 5 * u)
    mx = cx - 230 + i * 62 * s * 2 + 20
    my = cy + 160 - int(i) * 38 * s * 2
    pose = A.merge(walking(k, 1, .9, "happy") if u > 0 else idle(k, 1, "happy"), look=(.6, -.2))
    HC.draw(c, "MAYA", mx, my, KT.finish(k, "MAYA", pose), scale=s, shadow=False, cam="chest")
    c.restore()


def knob_turn(k):
    c, p, t = k.c, k.p, k.t
    harder = seg(p, .45, .6)
    jig = (.04 + .06 * harder) * math.sin(t * (14 + 16 * harder)) * seg(p, .1, .2)
    kx, ky = SC.knob_close(k, SC.dial_state(100, .9, knob_turn=.5 + jig))
    SC.sleeve_hand(c, kx + 30, ky + 40 + 4 * math.sin(t * 30) * harder, -2.4, 1100, s=.7)
    if harder > 0:
        for j in range(4):                                                # strain marks
            line(c, ((kx + 160 + j * 20, ky - 120 + j * 30), (kx + 200 + j * 20, ky - 140 + j * 30)), "ffffff", 6)


def knob_snap(k):
    c, p, t = k.c, k.p, k.t
    snap = .38
    broken = p > snap
    kx, ky = SC.knob_close(k, SC.dial_state(100, .9, knob="broken" if broken else "ok",
                                            knob_turn=.5 + .08 * math.sin(t * 30) * (not broken)))
    back = ease(seg(p, snap, snap + .25))
    hx, hy = kx + 30 + 180 * back, ky + 40 + 160 * back
    if broken:
        SC.knob_prop(c, hx - 10, hy - 50, 86, .6 + .4 * back)                 # the same dark knob, now in his fingers
        SC.sleeve_hand(c, hx + 20, hy + 10, -2.4, 1100, fist=False, s=.7)
        impact_lines(c, kx, ky, seg(p, snap, snap + .15), 220, 12, "ffffff", 10)
        if p < snap + .06:
            c.set_source_rgba(1, 1, 1, .5 * (1 - seg(p, snap, snap + .06))); c.paint()
    else:
        SC.sleeve_hand(c, hx, hy + 4 * math.sin(t * 30), -2.4, 1100, s=.7)


def needle_climb(k):
    p = k.p
    v = 100 + (1 if p > .25 else 0) + (2 if p > .62 else 0)
    v += .3 * math.sin(k.t * 9)
    SC.dial_close(k, SC.dial_state(v, .8 + .2 * seg(p, .2, 1), knob="broken", wobble=1.2 * math.sin(k.t * 7)), night=True)


def knob_pocket(k):
    c, p, t = k.c, k.p, k.t
    SC.dial_wall(k, SC.dial_state(103, 1., knob="broken"), night=True)
    h = H("BEN")
    if p < .55:
        act(k, "BEN", 1985, F, A.merge(SC.pocket_pose(k, -1), look=(.4, -.6) if p < .3 else (-.6, .2)))
    else:
        u = k.u - .55 * k.dur
        x = 1985 + h * (I.walk(k.t, .7, facing=-1)["travel"] - I.walk(k.t - u, .7, facing=-1)["travel"])
        act(k, "BEN", x, F, A.merge(walking(k, -1, .7, "sad", look=(-.6, .3)), reach={"r": (-.05, -.50)}))


def bed_awake(k):
    c, p, t = k.c, k.p, k.t
    SC.in_bed(k, "BEN", S.BED_X, F - 40, False, {"emo": "neutral", "look": (.1 + .5 * ease(seg(p, .45, .6)), -.8), "blink": 0,
                                                "noblink": True, "head_x": .01 * ease(seg(p, .45, .6))})   # glances at the clock
    halo(c, 1000, F - 200, 60, 40, "ff6a5a", .10 + .10 * (math.sin(t * 6.3) > .7))     # clock face blinks the seconds


# ------------------------------------------------------------------ c04_n6 / p1 (Mr. Park's car)
def car_sunk(k):
    c, p, t = k.c, k.p, k.t
    h = H("PARK")
    walk_end = .55
    u = min(k.u, walk_end * k.dur)
    x = 160 + h * (I.walk(k.t - k.u + u, .8, facing=1)["travel"] - I.walk(k.t - k.u, .8, facing=1)["travel"])
    if k.p < walk_end:
        rig = act(k, "PARK", x, SW, A.merge(walking(k, 1, .8, "neutral", look=(.6, -.1)), reach={"r": (.20, -.55)}))
    else:
        rig = act(k, "PARK", x, SW, A.merge(idle(k, -1, "shock"), motion_yaw=-.5, look=(-.6, -.5), mouth=.7,
                                            reach={"r": (.12, -.55), "l": (-.16, -.80)}))
    mug(c, rig, "r")
    act(k, "BEN", 1180, SW, A.merge(SC.pocket_pose(k, -1), look=(-.8, -.2)))


def mug(c, rig, side, who="PARK"):
    mx, my = rig["hands"][side]
    box(c, mx - 20, my - 42, 40, 48, "f3f0ea", 7)
    c.set_source_rgb(*I.C("d9d4cc")); c.set_line_width(6); c.arc(mx + 24, my - 20, 12, -1.4, 1.4); c.stroke()
    MQ.prop(c, "mug", (mx, my), held_by=(who, side))


def park_sinkhole(k):
    c, t = k.c, k.t
    rig = act(k, "PARK", 470, SW, A.merge(talk(k, -1, "angry", .9), motion_yaw=-.3, look=(-.5, -.3),
                                          reach={"r": (.16, -.56), "l": (-.30, -.98 + .02 * math.sin(t * 8))}))
    mug(c, rig, "r")
    act(k, "BEN", 820, SW, A.merge(SC.pocket_pose(k, -1), look=(-.8, -.1)))


# ------------------------------------------------------------------ c05_n1 (140, the keys)
def dial_140(k):
    SC.dial_close(k, SC.dial_state(140, .65, knob="broken", wobble=.8 * math.sin(k.t * 4)))


def keys_open(k):
    c, p, t = k.c, k.p, k.t
    hd = H("DAD")
    opens = tuple(ease(seg(p, .35 + .17 * j, .45 + .17 * j)) for j in range(3))
    C01.basement_door(c, opens)
    lx = C01.BASE_DOOR + .38 * PPM
    x = 1560
    if p < .3:                                                            # lifts the string off his neck
        q = ease(seg(p, .02, .25))
        # pulls the string of keys out from under his collar (chest height, near-frontal: no arm over the face)
        pose = A.merge(idle(k, 1, "sad"), motion_yaw=.15, look=(.3, .5),
                       reach={"r": (.10 + .08 * q, -.60 - .06 * q), "l": (-.06, -.62)})
        rig = act(k, "DAD", x, G, pose, keys=0)
        (ax, ay), (bx, by) = rig["hands"]["r"], rig["hands"]["l"]
        line(c, ((bx, by), ((ax + bx) / 2, max(ay, by) + 50), (ax, ay)), "d9d3c4", 4)
        keys_bunch(c, ax, ay + 10)
    else:
        i = min(2, int(seg(p, .32, .86) * 3))
        tgt = ((lx - x) / hd, -LOCK_H(i) / hd + .03)
        rig = act(k, "DAD", x, G, A.merge(idle(k, 1, "sad"), motion_yaw=.6, look=(.7, .2), reach={"r": tgt}), keys=0)
        keys_bunch(c, *rig["hands"]["r"])
        MQ.prop(c, "keys", rig["hands"]["r"], held_by=("DAD", "r"))
    act(k, "BEN", 1330, G, A.merge(SC.pocket_pose(k, 1), look=(.8, -.1)))
    act(k, "ROSIE", 1130, G, A.merge(idle(k, 1, "neutral"), look=(.8, 0)))


def LOCK_H(i):
    return C01.LOCKS[i] * PPM


def keys_bunch(c, x, y):
    for j, col in enumerate(("d8b25a", "c9ccd3", "b07a4a")):
        c.save(); c.translate(x, y); c.rotate((j - 1) * .35)
        oval(c, 0, 6, 8, 8, col); box(c, -3, 12, 6, 30, col, 2); box(c, -3, 34, 12, 5, col, 1)
        c.restore()


# ------------------------------------------------------------------ c05_n2 – n3 (basement)
def hum(k):
    SC.basement(k, swing=3 * math.sin(k.t * 1.3), machine=SC.machine_state(k, 140, roar=.1))


def basement_reveal(k):
    c, p, t = k.c, k.p, k.t
    hum(k)
    hb = H("BEN")
    walk_end = .5
    u = min(k.u, walk_end * k.dur)
    x = 820 + hb * (I.walk(k.t - k.u + u, .7, facing=1)["travel"] - I.walk(k.t - k.u, .7, facing=1)["travel"])
    if p < walk_end and x < 1130:
        act(k, "BEN", x, F, walking(k, 1, .7, "shock", look=(.7, -.3)))
    else:
        act(k, "BEN", min(x, 1130), F, A.merge(idle(k, 1, "shock"), look=(.7, -.4), mouth=.5))
    act(k, "DAD", 1380, F, A.merge(idle(k, -1, "sad"), look=(-.6, -.1)))


def dad_promise(k):
    hum(k)
    act(k, "BEN", 1080, F, A.merge(idle(k, 1, "sad"), look=(.8, -.1)))
    act(k, "DAD", 1380, F, A.merge(talk(k, -1, "sad", .35), look=(-.8, -.1), motion_yaw=-.4))


def dad_knob(k):
    hum(k)
    act(k, "BEN", 1060, F, A.merge(SC.pocket_pose(k, 1), look=(.8, -.1)))
    act(k, "DAD", 1330, F, A.merge(talk(k, -1, "neutral", .4), look=(-.8, -.1), motion_yaw=-.5))


def ben_lie(k):
    hum(k)
    act(k, "BEN", 1060, F, A.merge(talk(k, 1, "blush", .3), A.shrug(1), emo="blush", look=(-.3, -.5)))
    act(k, "DAD", 1330, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)))


def pocket_heavy(k):
    c, p, t = k.c, k.p, k.t
    hum(k)
    h = H("BEN")
    px, py = 1060 + .04 * h, F - .47 * h
    a = .5 + .5 * math.sin(t * 3)
    halo(c, px, py, 70, 55, "ffcf7a", .12 + .08 * a)                       # faint glow behind (hand stays solid)
    glance = seg(p, .35, .45) - seg(p, .62, .72)                            # acting: glances off toward Dad, back down
    press = .015 * ease(seg(p, .1, .25)) - .01 * ease(seg(p, .75, .9))
    pose = A.merge(SC.pocket_pose(k, 1), look=(.3 + .5 * glance, .8 - .9 * glance), emo="sad" if glance < .5 else "scared")
    pose["reach"]["r"] = (pose["reach"]["r"][0], pose["reach"]["r"][1] + press)
    pose["lean"] = pose.get("lean", 0) + .02 * glance
    rig = act(k, "BEN", 1060, F, pose)
    sag = 6 * ease(seg(p, 0, .5))
    for side in (-1, 1):                                                  # weight ticks beside the hips (not on the legs)
        x = px + side * .24 * h
        for j in range(2):
            y = py + 10 + j * 34 + 8 * a
            line(c, ((x - 10, y), (x, y + 14), (x + 10, y)), "fff4e0", 4)


# ------------------------------------------------------------------ c05_n4 (200: posts bend)
def posts_bend(k):
    c, p, t = k.c, k.p, k.t
    pull = .25 + .45 * ease(seg(p, .05, .9))
    SC.street(k, time="day", pull=pull, heavy=pull)
    act(k, "BEN", 1050, SW, A.merge(idle(k, -1, "scared"), look=(-.5, -.6)))
    act(k, "MAYA", 1500, SW, A.merge(idle(k, -1, "shock"), look=(-.6, -.5), reach={"l": (-.12, -.70), "r": (-.24, -.70)}),
        cam="hands")


# ------------------------------------------------------------------ c05_n5 – n6 (Maya's yard)
MAYA_DOOR = 2034
YH = 760                                                                  # yard stage house ground line


def maya_yard(k, crack=0., bike=0.):
    c = k.c
    C03.yard_props(k, crushed=1.)
    SC.STEPS.draw(c, MAYA_DOOR, YH + 8, PPM * .8, 1, dict(view="front", crack=crack, sink=.5 * crack, width_m=1.5))
    SC.HFX.sunk(c, 1780, F - 60, PPM * .9, lambda cc, x, y, s, d=1, st=None: SC.BIKE.draw(cc, x, y, s, -1, {}),
                .55 * bike, width_m=1.9, material="grass", seed=5, cracks=.5)


def maya_porch_cracks(k):
    c, p, t = k.c, k.p, k.t
    maya_yard(k, ease(seg(p, .05, .45)), ease(seg(p, .3, .95)))
    rig = act(k, "MAYA", 1480, F, A.merge(idle(k, 1, "shock"), motion_yaw=.5, look=(.6, .3),
                                          reach={"l": (.12, -.74), "r": (.26, -.74)}), cam="hands")
    if int(t * 2) % 2:
        cx, cy = rig.get("camera", rig["head"][:2])
        oval(c, cx - 26, cy - 22, 6, 6, "e23b3b")


def maya_what(k):
    c, t = k.c, k.t
    maya_yard(k, 1., 1.)
    act(k, "BEN", 1200, F, A.merge(SC.pocket_pose(k, 1), look=(.8, -.1)))
    act(k, "MAYA", 1560, F, A.merge(talk(k, -1, "scared", .5), look=(-.8, -.1)), cam="chest")


def ben_pipes(k):
    maya_yard(k, 1., 1.)
    act(k, "BEN", 1200, F, A.merge(A.shrug(1), emo="blush", look=(.6, -.2)))
    act(k, "MAYA", 1560, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)), cam="chest")


def maya_no_laugh(k):
    c, p, t = k.c, k.p, k.t
    maya_yard(k, 1., 1.)
    act(k, "BEN", 1200, F, A.merge(idle(k, 1, "blush"), look=(.8, -.1)))
    q = ease(seg(p, .1, .5))
    act(k, "MAYA", 1560, F, A.merge(idle(k, -1, "sad"), look=(-.8, .2 * q),
                                    reach={"l": (-.12, -.74 + .26 * q), "r": (-.24, -.74 + .26 * q)}), cam="hands")


# ------------------------------------------------------------------ c05_tv
def shop_tv(k):
    c, t = k.c, k.t
    SC.CITY.draw_set(c, dict(t=t, tv=dict(headline="THE STREET THAT EATS CARS", kicker="BREAKING NEWS", live=True,
                                          picture="street", picture_state=dict(time="day", pull=.6), t=t,
                                          channel="NEWS 7", ticker="LAMP POSTS BEND ON MAPLE STREET  ·  NO INJURIES")))
    for j, (x, d) in enumerate(((700, 1), (1650, -1), (1830, -1))):
        extra_n(k, j + 2, x, F, A.merge(idle(k, d, "shock"), look=(.5 * d, -.3)), h=430)


# ------------------------------------------------------------------ c05_n7 – n9 (Voss, tape, sunset)
VAN_X = 1840
VOSS_X = 1150                                  # clear of the van's nose (she was hidden behind it at 1450)
TAPE_X = 120
TAPE_PPM = SC.STREET.depth_ppm(1060)
TAPE_L = 1250


def van(c, x, lights=.6):
    SC.VAN.draw(c, x, 1335, 205, -1, dict(lights=lights))


def tape(c, length_px, broken=False):
    if length_px > 10:
        SC.TAPE.draw(c, TAPE_X, 1060, TAPE_PPM, 1, dict(length_m=length_px / TAPE_PPM, stakes=max(2, int(5 * length_px / TAPE_L)),
                                                      flutter=.3, broken=broken))


def voss_van(k):
    c, p, t = k.c, k.p, k.t
    q = eout(seg(p, 0, .35))
    hv = H("VOSS")
    x = None
    if p > .35:
        u = k.u - .35 * k.dur
        x = 1720 + hv * (I.walk(k.t, .8, facing=-1)["travel"] - I.walk(k.t - u, .8, facing=-1)["travel"])
        x = max(x, VOSS_X)                                                # steps out from behind the van (nearer lane)
    behind = x is not None and x > 1480                                   # QA "Voss pops": van body hides her until she clears its nose
    if not behind:
        van(c, VAN_X + 1100 * (1 - q))
    if x is not None:
        moving = x > VOSS_X + 1
        rig = act(k, "VOSS", x, SW, walking(k, -1, .8, "neutral") if moving else A.merge(idle(k, -1, "neutral"), look=(-.6, -.4)))
        clipboard(c, rig, "r")
    if behind:
        van(c, VAN_X + 1100 * (1 - q))
    # worker unrolls the tape walking left→right along the lawn line
    if p > .4:
        u = k.u - .4 * k.dur
        wx = min(860, 240 + 430 * (I.walk(k.t, .9, facing=1)["travel"] - I.walk(k.t - u, .9, facing=1)["travel"]))     # stops short of Voss (QA overlap)
        tape(c, min(TAPE_L, wx - TAPE_X))
        extra(k, "WORKER", "e9c23a", wx, 1060, walking(k, 1, .9, "neutral") if wx < 860 else idle(k, 1, "neutral"), scale=TAPE_PPM / PPM * 1.0, hair="cap",
              hair_col="e9c23a", h=440)


def clipboard(c, rig, side="r"):
    x, y = rig["hands"][side]
    box(c, x - 26, y - 64, 52, 70, "b08a5a", 5); box(c, x - 20, y - 54, 40, 54, "fbfbf6", 3)
    for j in range(4):
        line(c, ((x - 14, y - 44 + j * 11), (x + 14, y - 44 + j * 11)), "8a8f9a", 2)
    MQ.prop(c, "clipboard", (x, y), held_by=("VOSS", side))


def voss_out(k):
    c, t = k.c, k.t
    van(c, VAN_X)
    tape(c, TAPE_L)
    rig = act(k, "VOSS", VOSS_X, SW, A.merge(talk(k, -1, "neutral", .6), look=(-.8, -.1),
                                           reach={"l": (-.30, -.70 + .03 * math.sin(t * 4))}))
    clipboard(c, rig, "r")
    act(k, "DAD", VOSS_X - 330, SW, A.merge(idle(k, 1, "sad"), look=(.8, -.1)))
    act(k, "MOM", VOSS_X - 570, SW, A.merge(idle(k, 1, "scared"), look=(.8, -.1)))


def family_tape(k):
    c, p, t = k.c, k.p, k.t
    for x, col in ((620, "e0703a"), (790, "2f6fc4"), (1080, "ee7fb0"), (1290, "3f9a55")):
        SC.suitcase(c, x, SW + 2, col)
    act(k, "DAD", 700, SW, A.merge(idle(k, 1, "sad"), look=(.4, -.5)))
    act(k, "MOM", 880, SW, A.merge(idle(k, 1, "sad"), look=(.3, -.5)))
    act(k, "ROSIE", 1160, SW, A.merge(A.arms_crossed(-1), look=(-.3, -.6)))
    act(k, "BEN", 1380, SW, A.merge(SC.pocket_pose(k, -1), look=(-.5, .4), emo="sad"))


def rosie_somebody(k):
    c, t = k.c, k.t
    SC.suitcase(c, 1080, SW + 2, "ee7fb0")
    act(k, "ROSIE", 900, SW, A.merge(talk(k, 1, "angry", .7), motion_yaw=.15, look=(.2, -.8),
                                          reach={"l": (-.14, -.52), "r": (.14, -.52)}))
    act(k, "BEN", 1180, SW, A.merge(SC.pocket_pose(k, -1), look=(-.6, .4), emo="sad"))


def ben_silent(k):
    c, p, t = k.c, k.p, k.t
    o = ease(seg(p, .1, .3)) * (1 - ease(seg(p, .55, .75)))
    act(k, "BEN", 800, SW, A.merge(idle(k, -1, "sad"), look=(-.5, .3 + .4 * seg(p, .6, 1)), mouth=.45 * o))


ACT = {
    "knob_night": knob_night, "knob_close": knob_close, "ben_thinks": ben_thinks, "knob_turn": knob_turn,
    "knob_snap": knob_snap, "needle_climb": needle_climb, "knob_pocket": knob_pocket, "bed_awake": bed_awake,
    "car_sunk": car_sunk, "park_sinkhole": park_sinkhole, "dial_140": dial_140, "keys_open": keys_open,
    "basement_reveal": basement_reveal, "dad_promise": dad_promise, "dad_knob": dad_knob, "ben_lie": ben_lie,
    "pocket_heavy": pocket_heavy, "posts_bend": posts_bend, "maya_porch_cracks": maya_porch_cracks,
    "maya_what": maya_what, "ben_pipes": ben_pipes, "maya_no_laugh": maya_no_laugh, "shop_tv": shop_tv,
    "voss_van": voss_van, "voss_out": voss_out, "family_tape": family_tape, "rosie_somebody": rosie_somebody,
    "ben_silent": ben_silent,
}


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a in ("knob_close", "dial_140", "needle_climb"):
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .12 * ease(p))
    if a == "knob_snap":
        cam = CM.shake(cam, u, .38 * shot.duration, 18, .3)
    if a == "knob_night":
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .1 * ease(p))
    if a == "basement_reveal":
        cam = dict(cam); cam["cx"] += 260 * ease(p); cam["z"] = cam["z"] * (1 + .08 * p)
    if a == "pocket_heavy":
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .1 * ease(p))
    if a == "ben_silent":
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .08 * ease(p))
    return cam
