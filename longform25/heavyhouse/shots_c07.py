"""c07 CLIMAX + c08 RESOLUTION. Dial: 800 (porch) → 900 (fridge) → 950 → 990 → 1,000 → off → 1.
Climax beats: Ben + Dad walk into 800–1000 G (heavy_walk travels), Dad holds the folding stairs (holding(), also the c01
flash-forward), Grandpa's recorder (recorder_ins = c01 recorder_ff), Rosie's pink sleeves + flat buns on the lever,
needle to 1,000 (dial_1000 = c01 dial_1000_ff), lever down, everything springs back."""
import math

import hh_kit as KT
import hh_sets as S
import hh_scenes as SC
from hh_kit import A, A2, I, F, HC, act, idle, talk, walking, seg, ease, eout, H, MQ, PPM, dust, impact_lines, extra, extra_n
from sets_kit import box, oval, poly, line, label, halo, gradient
import shots_c01 as C01
import shots_c02 as C02
import shots_c04 as C04

SW = 1120
BACK = F - 40
ISL = F - 232


def arrive(fn, k, u_end, h, x_end, **kw):
    """x of a walker who reaches x_end exactly at shot time u_end (gait fn travels; stands still after)."""
    t0 = k.t - k.u
    return x_end - h * (fn(t0 + u_end, **kw)["travel"] - fn(t0 + min(k.u, u_end), **kw)["travel"])


# ------------------------------------------------------------------ dial inserts
def dial_crisis(k, v0, v1, c0, c1):
    p = k.p
    v = v0 + (v1 - v0) * ease(seg(p, .05, .9)) + 4 * math.sin(k.t * 13)
    SC.dial_close(k, SC.dial_state(v, 1., crack=c0 + (c1 - c0) * ease(p), knob="broken",
                                   wobble=3 * math.sin(k.t * 17)), night=True)


def dial_990(k):
    dial_crisis(k, 980, 990, .8, .9)


def dial_1000(k):
    c, p = k.c, k.p
    v = 990 + 10 * ease(seg(p, .05, .55))
    SC.dial_close(k, SC.dial_state(v + 2 * math.sin(k.t * 15) * (1 - seg(p, .5, .6)), 1., crack=.9 + .1 * seg(p, .4, .6),
                                   knob="broken", wobble=2 * math.sin(k.t * 19)), night=True)
    if p > .55:
        c.set_source_rgba(1, .97, .85, .35 * (1 - seg(p, .55, .9))); c.paint()


# ------------------------------------------------------------------ c07_n1 – n3 (street, porch)
def tape_front(c):
    """The set's police tape again (redrawn over someone who is behind it)."""
    C04.tape(c, C04.TAPE_L)


def duck_under(k, who, x0, x1, p0, p1, scale_end=.92):
    """Walk along the sidewalk, duck under the tape (crouch) and come up behind it (floor moves back in depth)."""
    c, p = k.c, k.p
    h = H(who)
    q = seg(p, p0, p1)
    # crouch-walk under the tape: x follows the gait's own travel (no slide), floor moves back in depth
    u0, u1 = p0 * k.dur, p1 * k.dur
    uu = min(max(k.u, u0), u1)
    x = x0 + h * (I.walk(k.t - k.u + uu, .6, facing=1)["travel"] - I.walk(k.t - k.u + u0, .6, facing=1)["travel"])
    fl = SW - 90 * ease(seg(q, .3, .9))
    sc = 1 - (1 - scale_end) * ease(seg(q, .3, .9))
    crouch = math.sin(math.pi * seg(q, .2, .9))
    if q <= 0 or q >= 1:
        pose = A.merge(idle(k, 1, "angry"), look=(.6, -.2))
    else:
        pose = A.merge(walking(k, 1, .6, "angry"), root_y=.15 * crouch, lean=.10 * crouch, look=(.7, 0))
    act(k, who, x, fl, pose, scale=sc)
    if fl < 1061:
        tape_front(c)
    return x


def ben_ducks(k):
    c, p, t = k.c, k.p, k.t
    hb = H("BEN")
    if p < .45:
        x = arrive(I.walk, k, .45 * k.dur, hb, 600, speed=.9, facing=1)
        act(k, "BEN", x, SW, walking(k, 1, .9, "angry", look=(.7, -.2)))
    else:
        duck_under(k, "BEN", 600, 700, .45, .95)
    act(k, "VOSS", 1450, SW, A.merge(idle(k, -1, "shock"), look=(-.8, -.1)))


def porch_dip(c, x, depth=14):
    """Porch boards bowing under a heavy foot: a dark dip in the deck at x."""
    poly(c, ((x - 120, F - 30), (x, F - 30 + depth), (x + 120, F - 30)), "8e7d68")
    line(c, ((x - 120, F - 30), (x, F - 30 + depth), (x + 120, F - 30)), "6f604f", 3)


def porch_cement(k):
    c, p, t = k.c, k.p, k.t
    hb = H("BEN")
    x = 180 + A2.gait_dx(A2.heavy_walk, k.t, k.u, hb, d=1, speed=.32, strain=.85)
    porch_dip(c, x, 16)
    act(k, "BEN", x, F, A2.heavy_walk(t, 1, .32, .85))
    for j in range(3):                                                      # creak lines from the boards
        q = (t * .8 + j / 3) % 1
        line(c, ((x - 160 + j * 30, F - 20 - 40 * q), (x - 190 + j * 30, F - 50 - 40 * q)), "fff4e0", 3)


def voss_stop(k):
    c, t = k.c, k.t
    act(k, "VOSS", 1150, SW, A.merge(A.shout(t, -1, at=True), look=(-.8, -.1)))
    extra(k, "WORKER", "e9c23a", 1400, SW, A.merge(idle(k, -1, "shock"), look=(-.8, 0)), hair="cap", hair_col="e9c23a", h=440)


def dad_steps(k):
    c, p, t = k.c, k.p, k.t
    hd = H("DAD")
    if p < .45:
        x = arrive(I.walk, k, .45 * k.dur, hd, 600, speed=.9, facing=1)
        act(k, "DAD", x, SW, walking(k, 1, .9, "neutral", look=(.7, -.1)))
    else:
        duck_under(k, "DAD", 600, 720, .45, .95)
    act(k, "VOSS", 1300, SW, A.merge(A.hands_on_head(t, -1, "shock"), look=(-.8, -.1)))


def dad_wait(k):
    c, p, t = k.c, k.p, k.t
    hb, hd = H("BEN"), H("DAD")
    xb = 700 + A2.gait_dx(A2.heavy_walk, k.t, k.u, hb, d=1, speed=.25, strain=.9)
    xd = 380 + A2.gait_dx(A2.heavy_walk, k.t, k.u, hd, d=1, speed=.4, strain=.6)
    porch_dip(c, xb, 18); porch_dip(c, xd, 12)
    act(k, "BEN", xb, F, A.merge(A2.heavy_walk(t, 1, .25, .9), look=(-.6, 0) if k.p > .5 else (.7, .2)))
    act(k, "DAD", xd, F, A.merge(A2.heavy_walk(t, 1, .4, .6), emo="neutral"), keys=0)


def maya_rec(k):
    c, p, t = k.c, k.p, k.t
    rig = act(k, "MAYA", 820, SW, A.merge(idle(k, -1, "scared"), motion_yaw=-.4, look=(-.6, -.3),
                                          reach={"l": (-.12, -.76), "r": (-.26, -.76)}), cam="hands")
    if int(t * 2) % 2 == 0:
        cx, cy = rig.get("camera", rig["head"][:2])
        oval(c, cx + 18, cy - 24, 7, 7, "ff3030")
    orig = act(k, "OMAR", 1020, SW, A.merge(idle(k, -1, "scared"), look=(-.6, -.4), reach={"l": (-.24, -1.02)}))
    lx, ly = orig["hands"]["l"]
    box(c, lx - 12, ly - 30, 24, 40, "2b2a31", 5)
    SC.flashlight(c, lx, ly - 30, math.pi + .55, 600, .30)
    MQ.prop(c, "phone", (lx, ly), held_by=("OMAR", "l"))
    for j, x in enumerate((1380, 1560, 1760, 1960)):
        extra_n(k, j + 1, x, SW - 40, A.merge(idle(k, -1, "shock"), look=(-.7, -.4)), scale=.9, h=430)


# ------------------------------------------------------------------ c07_n4 (900: fridge, stairs creak)
def fridge_squash(k):
    c, p, t = k.c, k.p, k.t
    sq = ease(seg(p, .05, .55))
    SC.SQF.draw(c, 760, S.SEAM, S.S, 1, dict(squash=sq, leak=seg(p, .4, 1.)))
    SC.dial_wall(k, SC.dial_state(900 + 10 * p, 1., crack=.6, knob="broken", wobble=2 * math.sin(t * 13)), night=True)
    hb, hd = H("BEN"), H("DAD")
    xb = 1520 + A2.gait_dx(A2.heavy_walk, k.t, k.u, hb, d=-1, speed=.28, strain=.95)
    xd = 1860 + A2.gait_dx(A2.heavy_walk, k.t, k.u, hd, d=-1, speed=.28, strain=.75)
    act(k, "BEN", xb, F, A2.heavy_walk(t, -1, .28, .95))
    act(k, "DAD", xd, F, A2.heavy_walk(t, -1, .28, .75), keys=0)
    if .3 < p < .6:
        impact_lines(c, 760, S.SEAM - 200, seg(p, .3, .5), 200, 10, "fff4e0", 7)


BEN_T = .40                                   # Ben's spot on the basement stairs (nosing line t)
DADX = 330                                    # Dad holds the stairs here (under t ≈ .36)
FOLD_HELD = .38


def on_stairs(k, who, tt, fold, pose, **kw):
    x, y = SC.stair_at(tt, fold)
    return act(k, who, x, y, pose, **kw)


def ben_clinging(k, fold, emo="scared", talking=False):
    pose = A.merge(A.crouch(1, emo, hands={"l": (.10, -.30), "r": (.22, -.30)}), look=(.5, .6))
    if talking:
        pose = A.merge(pose, talk(k, 1, emo, .4), reach=pose["reach"])
    return on_stairs(k, "BEN", BEN_T, fold, pose)


def underside(fold):
    tt = (DADX - 70) / 720
    x, y = SC.stair_at(tt, fold)
    return x, y + 40


def basement_roar(k, value, fold=0., roar=.8, lever=0., off=False):
    SC.basement(k, fold=fold, swing=8 * math.sin(k.t * 2.1) * (1 - off), cracks=min(1, value / 1000) if not off else .6,
                machine=SC.machine_state(k, value, lever=lever, roar=roar, off=off))


def stairs_creak(k):
    c, p, t = k.c, k.p, k.t
    fold = .25 * ease(seg(p, .1, 1.))
    basement_roar(k, 920, fold)
    ben_clinging(k, fold)
    on_stairs(k, "DAD", .78, fold, A.merge(A.crouch(1, "angry"), look=(.4, -.3)), keys=0)
    for j in range(4):
        x, y = SC.stair_at(.3 + .12 * j, fold)
        q = (t * 1.2 + j / 4) % 1
        line(c, ((x + 30, y + 10 + 30 * q), (x + 60, y + 30 + 30 * q)), "fff4e0", 3)
        oval(c, x + 10, y + 60 + 200 * q, 4, 4, "c9b8a2")


def holding(k, ff=False, talker=None, walk_in=False):
    """Dad under the folding stairs pushing up (strain_hold_up), Ben clinging on the treads above him."""
    c, p, t = k.c, k.p, k.t
    hd = H("DAD")
    if walk_in:
        fold = .25 + (FOLD_HELD + .06 - .25) * ease(seg(p, 0, .32)) - .06 * ease(seg(p, .4, .6))
    else:
        fold = FOLD_HELD + .006 * math.sin(t * 9)
    basement_roar(k, 950, fold)
    ben_clinging(k, fold, "scared", talking=(talker == "BEN"))
    ux, uy = underside(fold)
    hh = (F - uy) / hd
    if walk_in and p < .3:                      # QA: the push must start inside the first shot of the line
        x = arrive(A2.heavy_walk, k, .3 * k.dur, hd, DADX, d=-1, speed=.4, strain=.7)
        act(k, "DAD", x, F, A2.heavy_walk(t, -1, .4, .7), keys=0)
        return
    rise = ease(seg(p, .3, .4)) if walk_in else 1.
    pose = A2.strain_hold_up(t, 1, hh * rise + .6 * (1 - rise), strain=1.)
    if talker == "DAD":
        pose.pop("mouth", None)
    pose["emo"] = "angry" if talker != "DAD" else "neutral"
    rig = act(k, "DAD", DADX, F, pose, keys=0)
    hx, hy, r = rig["head"]
    for j in range(2):                                                      # sweat drops
        ph = (t * 1.5 + j * .5) % 1
        oval(c, hx + (j - .5) * r * 1.3, hy - r * .2 + r * .8 * ph, 6, 9, "9fd6f0")
    for j in range(3):
        q = (t * 1.6 + j / 3) % 1
        line(c, ((ux - 80 + j * 60, uy - 10 - 20 * q), (ux - 100 + j * 60, uy - 30 - 20 * q)), "fff4e0", 3)


def dad_holds(k):
    holding(k, walk_in=True)


def dad_i_hold(k):
    holding(k, talker="DAD")


def why_stairs(k):
    holding(k)


def ben_sorry(k):
    holding(k, talker="BEN")
    hx = k.rigs["BEN"]
    SC.tears(k.c, hx, k)


def dad_go(k):
    holding(k, talker="DAD")


def ben_crawls_down(k):
    c, p, t = k.c, k.p, k.t
    fold = FOLD_HELD
    hb = H("BEN")
    x0, _ = SC.stair_at(BEN_T, fold)
    x = x0 + A2.gait_dx(A2.crawl, k.t, k.u, hb, d=1, speed=1.5, slope=-.5, strain=.9)
    tt = min(1., max(0., (x - 70) / 720))
    _, y = SC.stair_at(tt, fold)
    basement_roar(k, 960, fold)
    ux, uy = underside(fold)
    act(k, "DAD", DADX, F, A2.strain_hold_up(t, 1, (F - uy) / H("DAD"), 1.), keys=0)
    act(k, "BEN", x, y if tt < 1 else F, A2.crawl(t, 1, 1.5, -.5, .9))


def recorder_ins(k):
    c, t = k.c, k.t
    st = SC.machine_state(k, 950, roar=.8)
    x0, g0, s = SC.machine_close(k, st, 1.81, .80, 3.4)
    rx, ry = x0 + 1.81 * s, g0 - .76 * s
    for j in range(14):                                                     # dust on the old recorder
        oval(c, rx - 120 + (j * 37) % 240, ry - 60 + (j * 23) % 50, 3, 2, "d8d0c0")


def recorder_play(k):
    c, p, t = k.c, k.p, k.t
    st = SC.machine_state(k, 960, roar=.85)
    x0, g0, s = SC.machine_close(k, st, 1.81, 1.10, 3.0)
    rx, ry = x0 + 1.81 * s, g0 - .76 * s
    press = ease(seg(p, .05, .14)) * (1 - ease(seg(p, .2, .32)))
    if p < .32:
        SC.sleeve_hand(c, rx + 40 + 30 * (1 - press), ry - 40 + 20 * (1 - press), -2.3, 1000, s=.8)
    if p > .14:
        for j in range(3):                                                  # sound rings from the speaker
            q = (t * .9 + j / 3) % 1
            c.save(); c.set_source_rgba(1, 1, 1, .5 * (1 - q)); c.set_line_width(5)
            c.arc(rx - 40, ry, 40 + 160 * q, -1.2, 1.2); c.stroke(); c.restore()


def laugh_cry(k):
    c, t = k.c, k.t
    basement_roar(k, 970, FOLD_HELD)
    h = H("BEN")
    rx, ry = SC.RECORDER
    sob = abs(math.sin(t * 5))                                              # laugh-sob shakes the shoulders
    rig = act(k, "BEN", 1990, F, A.merge(A.kneel(1, "laugh"), mouth=.5 + .3 * sob, look=(.6, .3 - .1 * sob),
                                         root_y=.17 + .012 * sob, shrug=.012 * sob, head_x=.008 * math.sin(t * 2.3),
                                         reach={"r": ((rx - 1990) / h, (ry - F) / h),
                                                "l": (.06, -.40 + .02 * math.sin(t * 1.7))}, elbow={}))   # hand on his chest
    SC.tears(c, rig, k)


def storm_memory(k):
    """Sepia memory (FLASHBACK overlay): a small wooden house in a storm, its roof lifting away; Grandpa (then young,
    brown hair) holds little Dad (4) close."""
    c, p, t = k.c, k.p, k.t
    gradient(c, 0, 0, 2400, 1350, "4a5468", "7a8494")
    for j in range(5):
        oval(c, 300 + j * 480 + 60 * math.sin(t + j), 160 + 30 * (j % 2), 340, 110, "5a6478")
    gradient(c, 0, F, 2400, 1350 - F, "6a7a5a", "4f5d44")
    hx, g = 1500, F
    box(c, hx - 330, g - 380, 660, 380, "9a7a5a", 0)
    for y in range(int(g - 380), g, 38):
        line(c, ((hx - 330, y), (hx + 330, y)), "7a5a3e", 3)
    box(c, hx - 60, g - 220, 120, 220, "5a3a2a", 4); box(c, hx + 120, g - 300, 130, 110, "e9d6a8", 4)
    q = ease(seg(p, .15, .85))
    c.save(); c.translate(hx - 380 + 900 * q, g - 380 - 520 * q); c.rotate(-.6 * q)
    poly(c, ((0, 0), (380, -230), (760, 0)), "6a4a3a"); c.restore()
    for j in range(60):                                                     # rain + wind
        x = (j * 97 + t * 1400) % 2600 - 100
        y = (j * 53 + t * 1900) % 1300
        line(c, ((x, y), (x + 40, y + 70)), "c9d3e0", 3)
    for j in range(5):
        y = 300 + j * 120
        x = (t * 900 + j * 400) % 2800 - 300
        line(c, ((x, y), (x + 260, y - 20)), "e8edf3", 4)
    gx = 820
    extra(k, "GRANDPA_MEM", "8a6a4c", gx, F, A.merge(idle(k, 1, "sad"), motion_yaw=.4, look=(.6, -.2),
                                                     reach={"r": (.22, -.48), "l": (.12, -.50)}),
          hair="curly", hair_col="5a3a22", h=H("GRANDPA"))
    kid = act(k, "DAD", gx + 150, F, A.merge(idle(k, 1, "scared"), look=(.6, -.3), arms_back=True,
                                            reach={"l": (-.2, -.5), "r": (.2, -.5)}),
              scale=.55, headk=1.3, key="DAD_KID", keys=0)


def lever_reveal(k):
    c, p, t = k.c, k.p, k.t
    basement_roar(k, 975, FOLD_HELD, roar=.9)
    up = ease(seg(p, .05, .4))
    if up < 1:
        act(k, "BEN", 1990, F, A.merge(A.kneel(1, "sad"), look=(.5, -.6 * up)))
    else:
        act(k, "BEN", 1990, F, A.merge(idle(k, 1, "neutral"), look=(.5, -.7)))
    if p > .45:
        I.sparkles(c, SC.LEVER_UP[0], SC.LEVER_UP[1] - 20, seg(p, .45, .9), 6, 70)


BENX, ROSX = 2035, 2255                        # close enough that both grips stay < .5 Hs from the shoulder


def on_lever(k, who, x, lever, pull=1., emo="angry", talking=False, buns="flat", look=None):
    h = H(who)
    if who == "BEN":
        x += 60 * lever                          # rides forward with the swinging grip (QA RUBBER_ARM at lever down)
    gx, gy = SC.lever_grip(lever)
    d = -1 if who == "ROSIE" else 1              # Ben left of the lever, Rosie right (fixed: the grip swings past her)
    shake = .006 * pull * math.sin(k.t * 23 + (who == "ROSIE"))
    lean = -d * .05 * pull * (1 - lever) + d * .12 * lever                  # pulls back, then rides the lever down
    crouch = .14 * lever
    pose = A.merge(A.pull(k.t, d, emo) if hasattr(A, "pull") else idle(k, d, emo), lean=lean, root_y=crouch, motion_yaw=.18 * d,
                   look=look or (.5 * d, -.5), arms_back=True,
                   reach={"l": ((gx - x) / h - .015 + shake, (gy - F) / h + .01), "r": ((gx - x) / h + .015 - shake, (gy - F) / h - .01)})
    if talking:
        pose = A.merge(pose, talk(k, d, emo, .4), reach=pose["reach"], lean=lean, root_y=crouch, motion_yaw=.18 * d)
    kw = {"buns": buns} if who == "ROSIE" else {}
    return act(k, who, x, F, pose, **kw)


def lever_pull(k):
    c, p, t = k.c, k.p, k.t
    basement_roar(k, 988, FOLD_HELD, roar=1.)
    lev = .02 + .015 * math.sin(t * 20)
    on_lever(k, "BEN", BENX, lev)
    for j in range(3):
        line(c, ((2210 + j * 18, 600 + j * 30), (2250 + j * 18, 590 + j * 30)), "ffffff", 5)


def rosie_x(k):
    return arrive(A2.heavy_walk, k, .4 * k.dur, H("ROSIE"), ROSX, d=-1, speed=.3, strain=1.)


def rosie_hands(k):
    c, p, t = k.c, k.p, k.t
    basement_roar(k, 990, FOLD_HELD, roar=1.)
    lev = .03 + .015 * math.sin(t * 20)
    on_lever(k, "BEN", BENX, lev, look=(.3, -.3) if p > .45 else None)
    if p < .4:
        act(k, "ROSIE", rosie_x(k), F, A2.heavy_walk(t, -1, .3, 1.), buns="flat")
    else:
        on_lever(k, "ROSIE", ROSX, lev, buns="flat")


def rosie_help(k):
    basement_roar(k, 992, FOLD_HELD, roar=1.)
    lev = .05 + .02 * math.sin(k.t * 20)
    on_lever(k, "BEN", BENX, lev, emo="sad", look=(.6, .1))
    on_lever(k, "ROSIE", ROSX, lev, emo="smile", talking=True)


def bye_grandpa(k):
    c = k.c
    basement_roar(k, 995, FOLD_HELD, roar=1.)
    lev = .07 + .02 * math.sin(k.t * 20)
    rig = on_lever(k, "BEN", BENX, lev, emo="sad", talking=True, look=(.35, -.7))
    SC.tears(c, rig, k)
    on_lever(k, "ROSIE", ROSX, lev, emo="sad", look=(-.6, -.2))


def lever_down(k):
    c, p, t = k.c, k.p, k.t
    lev = .07 + .93 * ease(seg(p, .02, .22))
    off = p > .62
    roar = max(0., 1 - ease(seg(p, .2, .6)))
    basement_roar(k, 1000 * (1 - seg(p, .25, .6)) + 1, FOLD_HELD * (1 - ease(seg(p, .3, .7))), roar=roar, lever=lev, off=off)
    if lev < .3:                                                            # they drag it past the stuck point …
        on_lever(k, "BEN", BENX, lev)
        on_lever(k, "ROSIE", ROSX, lev, buns="flat")
    elif p < .45:                                                           # … and it clunks down on its own: hands fly off
        q = ease(seg(lev, .3, .6))
        act(k, "BEN", BENX, F, A.merge(idle(k, 1, "shock"), look=(.5, .2), lean=-.04 * q,
                                       reach={"l": (-.10, -.70 - .1 * q), "r": (.12, -.74 - .1 * q)}))
        act(k, "ROSIE", ROSX, F, A.merge(idle(k, -1, "shock"), look=(-.5, .2), lean=.04 * q,
                                         reach={"l": (-.12, -.74 - .1 * q), "r": (.10, -.70 - .1 * q)}), buns="flat")
    else:
        buns = "puff" if p > .6 else "flat"
        act(k, "BEN", BENX, F, A.merge(idle(k, 1, "happy" if p > .7 else "shock"), look=(.8, -.1) if p > .7 else (.2, -.6)))
        rig = act(k, "ROSIE", ROSX, F, A.merge(idle(k, -1, "happy" if p > .7 else "shock"), look=(-.8, -.1)), buns=buns)
        if .58 < p < .78:
            hx, hy, r = rig["head"]
            I.sparkles(c, hx, hy - r, seg(p, .58, .78), 7, r * 1.6)


def spring_back(k):
    c, p, t = k.c, k.p, k.t
    q = ease(seg(p, .08, .42))
    wob = .08 * math.sin(seg(p, .42, .8) * math.pi * 3) * (1 - seg(p, .42, .8)) if p > .42 else 0
    pull = max(0., (1 - q) + wob)
    cq = ease(seg(p, .25, .5))
    SC.street(k, time="night", pull=pull, heavy=pull, tape=True, van=True, dial_glow=1 - q, lights=1,
              car_depth=.95 * (1 - cq), car_pop=math.sin(math.pi * cq))
    if p > .4:
        u = seg(p, .4, 1.)
        x = -150 + 2700 * u
        SC.plane(c, x, 170, 1.0, 0., trail=[(x - 900 + 60 * j, 170) for j in range(16)])
    cheer = p > .45
    act(k, "MAYA", 660, SW, A.merge(A.cheer(t, 1) if cheer else idle(k, 1, "shock"), look=(.5, -.4)), cam="chest")
    act(k, "OMAR", 1010, SW, A.merge(A.cheer(t + .4, -1) if cheer else idle(k, -1, "shock"), look=(-.4, -.4)))
    act(k, "PARK", 300, SW, A.merge(A.hands_on_head(t, 1, "shock"), look=(-.5, -.2)))
    act(k, "VOSS", 1520, SW, A.merge(A.hands_on_head(t, -1, "shock") if p < .6 else idle(k, -1, "happy"), look=(-.6, -.4)))


# ------------------------------------------------------------------ c08 RESOLUTION
def dial_one(k):
    SC.dial_close(k, SC.dial_state(1, 0., crack=.3, knob="broken", tape=False))


def talk_nightly(k):
    c, p, t = k.c, k.p, k.t
    SC.dial_wall(k, SC.dial_state(1, 0., crack=.3, knob="broken", tape=False), night=True)
    halo(c, 1250, 560, 500, 300, "ffcf7a", .18)                            # warm pendant light
    line(c, ((1250, 0), (1250, 470)), "2b2a31", 4); poly(c, ((1190, 500), (1310, 500), (1280, 470), (1220, 470)), "e9b85a")
    hb, hd = H("BEN"), H("DAD")
    ben_talks = math.sin(t * .9) > 0
    rb = act(k, "BEN", 1120, BACK, A.merge(talk(k, 1, "smile", .4) if ben_talks else idle(k, 1, "smile"), look=(.8, -.1),
                                         reach={"r": (.16, (ISL - BACK) / hb - .02), "l": (.08, (ISL - BACK) / hb)}))
    rd = act(k, "DAD", 1400, BACK, A.merge(idle(k, -1, "happy") if ben_talks else talk(k, -1, "happy", .4), look=(-.8, -.1),
                                          reach={"l": (-.16, (ISL - BACK) / hd - .02), "r": (-.06, (ISL - BACK) / hd)}), keys=0)
    C02.island(k)
    for rig, side in ((rb, "r"), (rd, "l")):
        mx, my = rig["hands"][side]
        box(c, mx - 20, my - 44, 40, 48, "e9e2d4", 7)


def park_haunted(k):
    c, p, t = k.c, k.p, k.t
    h = H("PARK")
    d = 1 if p < .5 else -1
    if p < .5:
        x = 260 + h * (I.walk(k.t, .5, facing=1)["travel"] - I.walk(k.t - k.u, .5, facing=1)["travel"])
        rig = act(k, "PARK", x, SW, A.merge(walking(k, 1, .5, "scared", look=(.3, -.4)), reach={"r": (.28, -.62)}))
    else:
        u_half = .5 * k.dur
        x = 260 + h * (I.walk(k.t - k.u + u_half, .5, facing=1)["travel"] - I.walk(k.t - k.u, .5, facing=1)["travel"])
        rig = act(k, "PARK", x, SW, A.merge(idle(k, -1, "scared"), look=(-.6, -.5), reach={"l": (-.30, -.66)}))
    side = "r" if d > 0 else "l"
    fx, fy = rig["hands"][side]
    SC.flashlight(c, fx, fy, -.9 if d > 0 else math.pi + .5, 650, .35)
    MQ.prop(c, "flashlight", (fx, fy), held_by=("PARK", side))


def voss_notebooks(k):
    c, p, t = k.c, k.p, k.t
    SC.basement(k, fold=0., bulb=1., machine=SC.machine_state(k, 1, off=True))
    for j in range(4):                                                     # stack of Grandpa's notebooks on a crate
        box(c, 760, F - 260 - j * 26, 220, 24, ("6a4a3a", "3f6a8a", "8a3f3f", "4a6a3a")[j], 5)
    box(c, 700, F - 156, 340, 156, "b98a5a", 6)
    SC.MACH.draw(c, 900, F - 156 - 4 * 26 - 2, PPM * .1, 1, SC.machine_state(k, 1, roar=.1) | {"recorder": False})
    box(c, 1520, 330, 300, 220, "f6efe2", 4)                                # space-station sketch pinned up
    c.save(); c.set_source_rgba(.25, .3, .4, .9); c.set_line_width(4)
    c.arc(1670, 440, 70, 0, math.tau); c.stroke(); c.move_to(1560, 440); c.line_to(1780, 440); c.stroke(); c.restore()
    for sd in (-1, 1):
        box(c, 1670 + sd * 120 - 40, 420, 80, 40, "6f9fcf", 3)
    rig = act(k, "VOSS", 1250, F, A.merge(idle(k, -1, "happy"), look=(-.3, .5), reach={"l": (-.16, -.60), "r": (-.02, -.62)}))
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    cx, cy = (lx + rx) / 2, (ly + ry) / 2
    hw = max(70, abs(rx - lx) / 2 + 12)
    box(c, cx - hw, cy - 46, 2 * hw, 90, "fbf6e6", 5); line(c, ((cx, cy - 46), (cx, cy + 44)), "b9a88a", 3)
    for j in range(4):
        line(c, ((cx - 60, cy - 30 + j * 18), (cx - 10, cy - 30 + j * 18)), "6a7a8a", 2)
        line(c, ((cx + 10, cy - 30 + j * 18), (cx + 60, cy - 30 + j * 18)), "6a7a8a", 2)
    MQ.prop(c, "notebook", (lx, ly), held_by=("VOSS", "l"))                 # open notebook held at both edges


def rosie_hair_up(k):
    c, p, t = k.c, k.p, k.t
    love = math.sin(t * 1.4) > 0
    rig = act(k, "ROSIE", 1300, F - 20, A.merge(A.hands_on_head(t, 1, "angry" if not love else "happy"), look=(.3, -.6)), buns="tall")
    if p < .3:
        hx, hy, r = rig["head"]
        I.sparkles(c, hx, hy - r * 1.2, seg(p, 0, .3), 7, r * 1.8)


def omar_in(k):
    c, p, t = k.c, k.p, k.t
    h = H("OMAR")
    x = arrive(I.walk, k, .7 * k.dur, h, 1420, speed=.7, facing=1)
    if k.p < .7:
        act(k, "OMAR", x, F, walking(k, 1, .7, "happy", look=(.6, .4) if p < .5 else (.6, -.1)))
    else:
        act(k, "OMAR", x, F, A.merge(talk(k, 1, "laugh", .5), look=(.7, -.1)))
    act(k, "BEN", 1800, F, A.merge(A.cheer(t, -1) if p > .55 else idle(k, -1, "happy"), look=(-.7, -.1)))


MAYA_MARK = {"h": 1.66 * 1.0, "text": "MAYA 17", "year": "2026", "side": "R", "col": "2f6f9f"}


def frame_state(extra=(), text=None, reveal=1.):
    st = {"marks": S.FRAME_MARKS, "wear": .7, "extra": list(extra)}
    if text:
        st["extra_text"] = text
    return st


def new_marks(k):
    c, p, t = k.c, k.p, k.t
    g = S.SEAM
    ex = []
    if p > .3:
        ex.append({"h": 1.49 * 1.2, "text": "BEN 17", "year": "DEC", "side": "L", "col": "2f4f9f"})
    if p > .85:
        ex.append(MAYA_MARK)
    SC.DFM.draw(c, S.HALL_DOOR_X, g, S.S, 1, frame_state(ex))
    hm = H("MOM")
    act(k, "MOM", 950, g, A.merge(idle(k, 1, "smile"), motion_yaw=.4, look=(.6, -.4),
                                  reach={"r": ((1050 - 950) / hm + .01 * math.sin(t * 9) * (p < .3), -1.06)}))
    hr, hy_ = H("ROSIE"), H("MAYA")
    give = ease(seg(p, .45, .65))
    rr = act(k, "ROSIE", 1460, g, A.merge(idle(k, 1, "happy"), look=(.8, -.1), reach={"r": (.20 + .06 * give, -.58)}))
    mr = act(k, "MAYA", 1660, g, A.merge(idle(k, -1, "blush"), look=(-.8, -.1),
                                         reach={"l": (-.12 - .12 * give, -.58 + .04 * (1 - give))}), cam="chest")
    hx, hy = (rr if p < .6 else mr)["hands"]["r" if p < .6 else "l"]
    line(c, ((hx - 30, hy - 6), (hx + 30, hy - 14)), "e9b85a", 7)
    rb = act(k, "BEN", 1870, g, A.merge(idle(k, -1, "blush"), look=(-.8, 0)))
    bx, by, r = rb["head"]
    for sd in (-1, 1):
        halo(c, bx + sd * r * .95, by + r * .05, r * .32, r * .38, "ff3b4a", .5 + .2 * math.sin(t * 3))


def we_did(k):
    c, p, t = k.c, k.p, k.t
    gradient(c, 0, 0, 2400, 1350, "e6dcef", "d8cbe6")
    s = S.S * 3.4
    ground = 640 + 2.16 * s
    SC.DFM.draw(c, 1200, ground, s, 1, frame_state([MAYA_MARK], "WE DID."))
    q = ease(seg(p, .15, .75))
    x0 = 1522 + 148 * q                                                     # not yet written: plain casing over it
    c.save(); c.rectangle(x0, 662, 1700 - x0, 58); c.clip()
    SC.DFM.draw(c, 1200, ground, s, 1, frame_state([MAYA_MARK]))
    c.restore()
    if p < .85:
        px, py = x0, 706
        line(c, ((px, py), (px + 70, py + 90)), "e9b85a", 10)
        SC.sleeve_hand(c, px + 75, py + 100, -2.3, 600, s=.4)


def apple_bounce(k):
    """MIRROR of apple_drop: same framing, the apple bounces, Maya catches it, Mom blinks."""
    c, p, t = k.c, k.p, k.t
    hb = H("BEN")
    rig = act(k, "BEN", C01.APPLE_X, F, A.merge(idle(k, 1, "neutral" if p < .3 else "happy"), motion_yaw=.4,
                                                look=(.5, .2) if p < .2 else (.4, .7),
                                                reach={"r": (.28, -.56 + .2 * ease(seg(p, .12, .2)))}))
    hx, hy = rig["hands"]["r"]
    ax0 = C01.APPLE_X + .28 * hb
    mx = 1020
    hm = H("MAYA")
    catch = .62
    if p < .16:
        SC.apple(c, hx, hy - 10, 24)
        ax, ay = hx, hy - 10
    else:
        u = seg(p, .16, catch)
        ax = ax0 + (mx - 60 - ax0) * u
        bounce1 = .35
        if u < bounce1:
            q = u / bounce1
            ay = (hy - 10) + (F - 24 - hy + 10) * q * q
        else:
            q = (u - bounce1) / (1 - bounce1)
            ay = F - 24 - 300 * 4 * q * (1 - q) * 1.15 + (1 - q) * 0
            ay = min(ay, F - 24)
        if p >= catch:
            ax, ay = None, None
        else:
            SC.apple(c, ax, ay, 24, rot=3 * u)
    C02.island(k)
    mrig = act(k, "MAYA", mx, F, A.merge(idle(k, -1, "happy"), look=(-.7, .3),
                                         reach={"l": (-.14 - .04 * seg(p, .4, catch), -.70 + .1 * seg(p, catch, 1))}), cam="chest")
    if p >= catch:
        lx, ly = mrig["hands"]["l"]
        SC.apple(c, lx, ly - 14, 24)
        MQ.prop(c, "apple", (lx, ly - 14), held_by=("MAYA", "l"))
    blink = 1. if .44 < p < .52 else 0.
    pose_blink = dict(blink=blink)
    rigm = C01.mom_butter(k, 1300, 1, blink=True)
    act(k, "ROSIE", 1520, BACK, A.merge(idle(k, -1, "happy", ), look=(-.8, .5)), buns="tall")


def mom_huh(k):
    c, t = k.c, k.t
    act(k, "ROSIE", 1330, BACK, A.merge(idle(k, 1, "happy"), look=(.7, 0)), buns="tall")
    C02.island(k)
    rig = C01.mom_butter(k, 1640, -1, speak=True, blink=True, emo="happy")
    C01.toast_knife(c, rig, -1, t)


def final_wide(k):
    c, p, t = k.c, k.p, k.t
    SC.dial_wall(k, SC.dial_state(1, 0., crack=.3, knob="broken", tape=False))
    for j, (who, x, d, emo) in enumerate((("DAD", 860, 1, "happy"), ("MOM", 1040, 1, "smile"), ("BEN", 1250, 1, "happy"),
                                          ("MAYA", 1440, -1, "happy"), ("ROSIE", 1620, -1, "laugh"))):
        kw = {"buns": "tall"} if who == "ROSIE" else ({"cam": "chest"} if who == "MAYA" else ({"keys": 0} if who == "DAD" else {}))
        act(k, who, x, BACK, A.merge(talk(k, d, emo, .3) if (int(t * .7) + j) % 3 == 0 else idle(k, d, emo),
                                     look=(.6 * d, .1)), **kw)
    C02.island(k)
    act(k, "OMAR", 1900, F, A.merge(idle(k, -1, "laugh"), look=(-.7, -.1), reach={"l": (-.10, -.55)}))


ACT = {
    "dial_990": dial_990, "dial_1000": dial_1000, "ben_ducks": ben_ducks, "porch_cement": porch_cement,
    "voss_stop": voss_stop, "dad_steps": dad_steps, "dad_wait": dad_wait, "maya_rec": maya_rec,
    "fridge_squash": fridge_squash, "stairs_creak": stairs_creak, "dad_holds": dad_holds, "dad_i_hold": dad_i_hold,
    "why_stairs": why_stairs, "ben_sorry": ben_sorry, "dad_go": dad_go, "ben_crawls_down": ben_crawls_down,
    "recorder_ins": recorder_ins, "recorder_play": recorder_play, "laugh_cry": laugh_cry, "storm_memory": storm_memory,
    "lever_reveal": lever_reveal, "lever_pull": lever_pull, "rosie_hands": rosie_hands, "rosie_help": rosie_help,
    "bye_grandpa": bye_grandpa, "lever_down": lever_down, "spring_back": spring_back,
    "dial_one": dial_one, "talk_nightly": talk_nightly, "park_haunted": park_haunted, "voss_notebooks": voss_notebooks,
    "rosie_hair_up": rosie_hair_up, "omar_in": omar_in, "new_marks": new_marks, "we_did": we_did,
    "apple_bounce": apple_bounce, "mom_huh": mom_huh, "final_wide": final_wide,
}


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a in ("dial_990", "dial_1000", "dial_one"):
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .15 * ease(p))
    if a in ("dial_990",):
        cam = CM.handheld(cam, u, 7)
    if a in ("lever_pull", "rosie_hands", "rosie_help", "bye_grandpa", "stairs_creak", "dad_holds", "dad_i_hold",
             "why_stairs", "ben_sorry", "dad_go", "ben_crawls_down", "fridge_squash"):
        cam = CM.shake(cam, u, 0, 3, 99.)
    if a == "lever_down":
        cam = CM.shake(cam, u, .05 * shot.duration, 14, .5)
    if a == "lever_reveal":
        cam = dict(cam); cam["cx"] += 250 * ease(p); cam["cy"] -= 60 * ease(p); cam["z"] = cam["z"] * (1 + .25 * ease(p))
    if a == "spring_back":
        cam = CM.shake(cam, u, .1 * shot.duration, 10, .5)
    if a == "we_did":
        q = ease(seg(p, 0, .4))
        cam = dict(cam); cam["cx"] += (1450 - cam["cx"]) * q; cam["cy"] += (680 - cam["cy"]) * q; cam["z"] = cam["z"] * (1 + 1.0 * q)
    if a == "final_wide":
        cam = dict(cam); cam["z"] = cam["z"] * (1.15 - .15 * ease(p))
    if a == "porch_cement":
        cam = dict(cam); cam["cx"] += 140 * p
    return cam
