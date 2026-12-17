"""c01 HOOK — apple sinks, Mom doesn't blink, the dial, the locked basement, four flash-forwards.
Flash-forwards are the SAME painters as their later scenes (shots_c06/c07), only framed/tinted (FLASHFWD in overlay):
dial_cracked_ff = c06 dial_600 / c07 dial_990 (dial_crisis), dad_stairs_ff = c07 dad_holds (holding()), recorder_ff = c07
recorder_ins, house_glow_ff = c06 planes_bend (planes()), dial_1000_ff = c07 dial_1000."""
import math

import hh_kit as KT
import hh_sets as S
import hh_scenes as SC
from hh_kit import A, A2, I, F, HC, act, idle, talk, walking, seg, ease, eout, H, MQ, PPM, dust, impact_lines
from sets_kit import box, oval, poly, line, label, halo, gradient
import shots_c02 as C02

BACK = F - 40
ISL = F - 232
FLASHFWD = {"dial_cracked_ff", "dad_stairs_ff", "recorder_ff", "house_glow_ff", "dial_1000_ff"}
APPLE_X = 620                       # Ben stands here in front of the fridge side of the island


# ------------------------------------------------------------------ kitchen people
def toast_knife(c, rig, d, t, move=True):
    """Toast in the far hand on the island, butter knife in the near hand sawing over it."""
    near, far = ("r", "l") if d > 0 else ("l", "r")
    fx, fy = rig["hands"][far]
    box(c, fx - 34, fy - 16, 68, 20, "e9b872", 6); box(c, fx - 30, fy - 14, 60, 8, "f6e3a8", 3)
    nx, ny = rig["hands"][near]
    line(c, ((nx, ny), (nx - d * 70, ny - 10)), "c9ccd3", 7)
    MQ.prop(c, "knife", (nx, ny), held_by=("MOM", near))


def mom_butter(k, x, d=1, speak=False, blink=False, emo="smile"):
    h = H("MOM")
    near, far = ("r", "l") if d > 0 else ("l", "r")
    saw = .05 * math.sin(k.t * 7)
    pose = A.merge(talk(k, d, emo, .3) if speak else idle(k, d, emo), motion_yaw=.35 * d, look=(.4 * d, .6),
                   reach={far: (d * .12, (ISL - BACK) / h - .03), near: (d * (.20 + saw), (ISL - BACK) / h - .07)})
    if not blink:
        pose["noblink"] = True
        pose["blink"] = 0
    rig = act(k, "MOM", x, BACK, pose)
    return rig


def apple_fall(k, x, y0, p0, p1, ground=F):
    """Apple position: in the hand until p0, falls (100 G: fast) and hits the floor at p1."""
    q = seg(k.p, p0, p1)
    return x, y0 + (ground - 22 - y0) * q * q, q


# ------------------------------------------------------------------ c01_r1
def apple_drop(k):
    """Wide for context: the apple slips from Ben's hand and drops (cut on action to apple_close before it lands)."""
    c, p, t = k.c, k.p, k.t
    hb = H("BEN")
    slip = .30
    rig = act(k, "BEN", APPLE_X, F, A.merge(idle(k, 1, "neutral" if p < slip else "blush"), motion_yaw=.4,
                                            look=(.5, .2) if p < slip else (.3, .9),
                                            reach={"r": (.28, -.56 + .2 * ease(seg(p, slip - .06, slip + .06)))}))
    hx, hy = rig["hands"]["r"]
    ax = APPLE_X + .28 * hb
    if p < slip:
        SC.apple(c, hx, hy - 10, 24)
        MQ.prop(c, "apple", (hx, hy - 10), held_by=("BEN", "r"))
    else:
        q = seg(p, slip, .97)
        ay = hy - 10 + (F - 40 - hy) * q * q
        for j in range(1, 4):                                 # speed streak
            c.save(); c.set_source_rgba(.85, .2, .18, .15 * (4 - j)); c.arc(ax, ay - j * 26 * q, 20, 0, math.tau); c.fill(); c.restore()
        SC.apple(c, ax, ay, 24)
    C02.island(k)
    mom_butter(k, 1300, 1)
    act(k, "ROSIE", 1520, BACK, A.merge(idle(k, -1, "neutral"), look=(-.8, .5)))


def apple_close(k):
    """Floor-level CLOSE: the apple drops into frame and punches into the tiles — crater, chips flying, dust (thud).
    Ben's sneakers in the background; the camera shakes on the hit (move)."""
    c, p, t = k.c, k.p, k.t
    import random
    hit = .22
    Z = 7.0                                                   # world scale of the insert (px per m x Z)
    pp = PPM * Z
    gy = 900                                                  # floor line on screen
    gradient(c, 0, 0, 2400, gy, "f3e3b8", "e6cf9c")           # kitchen wall + cabinet kickboard
    box(c, 0, gy - 330, 2400, 250, "c9a36f"); box(c, 0, gy - 80, 2400, 80, "8e6a44")
    for x in range(0, 2400, 420):
        line(c, ((x, gy - 330), (x, gy - 80)), "a98654", 5)
    gradient(c, 0, gy, 2400, 1350, "c8704a", "a8583a")       # the kitchen's terracotta tiles, in perspective
    for j in range(-12, 13):
        line(c, ((1200 + j * 200, gy), (1200 + j * 520, 1350)), "e3a07e", 5)
    for y in (gy + 40, gy + 110, gy + 210, gy + 350):
        line(c, ((0, y), (2400, y)), "e3a07e", 5)
    for sx in (520, 760):                                     # Ben's sneakers + trouser hems (he dropped it)
        box(c, sx - 40, gy - 420, 120, 360, "2b2b41", 30)
        oval(c, sx + 30, gy - 30, 120, 52, "f4f4f6"); box(c, sx - 80, gy - 40, 220, 26, "dadbe2", 10)
    ax, ground = 1350, gy + 140
    TC = SC.TCRACK
    if p >= hit:
        TC.draw(c, ax, ground, pp, 1, dict(amount=ease(seg(p, hit, hit + .08)), width_m=.36, dent=1, material="terracotta",
                                           seed=3, dust=seg(p, hit, hit + .35)))
        SC.HFX.sunk(c, ax, ground, pp, SC.apple_asset, .012 + .04 * eout(seg(p, hit, hit + .1)), width_m=.12,
                    material="terracotta", seed=7, cracks=1., squash=.22)
        q = seg(p, hit, hit + .45)
        rnd = random.Random(4)
        for j in range(14):                                   # tile chips flying out
            a = math.pi * (.08 + .84 * rnd.random())
            v = rnd.uniform(500, 1100)
            cx = ax + math.cos(a) * v * q * (1 if j % 2 else -1)
            cy = ground - math.sin(a) * v * q + 1500 * q * q
            if cy < ground + 60 and q < 1:
                c.save(); c.translate(cx, cy); c.rotate(j + 9 * q)
                poly(c, ((-14, -8), (16, -10), (10, 12), (-12, 9)), "d47a52" if j % 3 else "9e4f33")
                c.restore()
        impact_lines(c, ax, ground - 60, seg(p, hit, hit + .14), 360, 12, "ffffff", 12)
        dust(c, ax, ground, seg(p, hit, hit + .5), 420, 11, "e2b28a")
    else:                                                     # falls in from the top of frame (100 G: a blur)
        q = seg(p, 0, hit)
        ay = -150 + (ground - .045 * pp * .9 + 150) * q * q
        for j in range(1, 5):
            c.save(); c.set_source_rgba(.85, .2, .18, .14 * (5 - j)); c.arc(ax, ay - j * 70 * q, .045 * pp * .8, 0, math.tau)
            c.fill(); c.restore()
        SC.apple(c, ax, ay, .045 * pp)


def mom_calm(k):
    """A beat on Mom's calm face: she keeps buttering, doesn't blink (Rosie's 'Mom.' starts off-screen)."""
    c, t = k.c, k.t
    C02.island(k)
    rig = mom_butter(k, 1720, -1)
    toast_knife(c, rig, -1, t)


def rosie_floor(k):
    c, t = k.c, k.t
    hr = H("ROSIE")
    act(k, "ROSIE", 1460, BACK, A.merge(talk(k, 1, "angry", .5), motion_yaw=.3, look=(.6, .1),
                                        reach={"l": (-.34, -.62 + .015 * math.sin(t * 5)), "r": (.05, (ISL - BACK) / hr)}))
    C02.island(k)
    rig = mom_butter(k, 1720, -1)
    toast_knife(c, rig, -1, t)


def mom_toast(k):
    c, t = k.c, k.t
    act(k, "ROSIE", 1330, BACK, A.merge(idle(k, 1, "angry"), look=(.7, 0), arms_back=True,
                                        reach={"l": (-.14, -.50), "r": (.14, -.50)}))
    C02.island(k)
    rig = mom_butter(k, 1640, -1, speak=True, emo="smile")
    toast_knife(c, rig, -1, t)


# ------------------------------------------------------------------ c01_n2
def dial_push(k):
    SC.dial_close(k, SC.dial_state(100, .55, wobble=.4 * math.sin(k.t * 3)))


BASE_DOOR = 1660                    # hallway: the basement door (closed, three padlocks)
LOCKS = (1.02, 1.22, 1.42)          # padlock heights (m) on the latch side


def padlock(c, x, y, open_=0., s=1.):
    box(c, x - 34 * s, y - 6 * s, 68 * s, 12 * s, "8f959e", 3)                 # hasp
    lift = 22 * open_ * s
    c.save(); c.set_source_rgb(*I.C("aab1ba")); c.set_line_width(7 * s)
    c.arc(x, y + 6 * s - lift, 15 * s, math.pi, 0); c.stroke(); c.restore()
    box(c, x - 20 * s, y + 6 * s, 40 * s, 40 * s, "d8b25a", 6 * s); oval(c, x, y + 24 * s, 5 * s, 7 * s, "6e4519")


def basement_door(c, opens=(0, 0, 0), open_door=0.):
    g = S.SEAM
    SC.DOOR.draw(c, BASE_DOOR, g, S.S, 1, {"open": open_door})
    if open_door < .05:
        for j, hm in enumerate(LOCKS):
            padlock(c, BASE_DOOR + .38 * PPM, g - hm * PPM, opens[j])


def padlocks_night(k):
    c, p, t = k.c, k.p, k.t
    g = S.SEAM
    basement_door(c)
    hd = H("DAD")
    i = min(2, int(seg(p, .1, .7) * 3))
    tug = .015 * math.sin(t * 22) if .1 < p < .7 else 0
    lx = BASE_DOOR + .38 * PPM
    if p < .72:
        tgt = ((lx - 1560) / hd + tug, -LOCKS[i] * PPM / hd + .02)
    else:                                                                 # flicks the light switch, hall goes dark
        tgt = ((1810 - 1560) / hd, -1.25 * PPM / hd)
    box(c, 1798, g - 1.25 * PPM - 26, 26, 44, "f6efe2", 4)
    act(k, "DAD", 1560, g, A.merge(idle(k, 1, "neutral"), motion_yaw=.6, look=(.7, .2), reach={"r": tgt}))
    if p > .8:
        c.set_source_rgba(.03, .04, .1, .55 * ease(seg(p, .8, .86))); c.rectangle(-200, -200, 2800, 1800); c.fill()


# ------------------------------------------------------------------ c01_n1 (premise)
def balance(c, x, y, tilt, left=None, right=None):
    """Kitchen balance scale on the island (base at (x, y)): beam tilt (rad, + = right pan down)."""
    box(c, x - 70, y - 20, 140, 20, "8f959e", 6); box(c, x - 10, y - 170, 20, 152, "aab1ba", 4)
    c.save(); c.translate(x, y - 170); c.rotate(tilt)
    box(c, -190, -6, 380, 12, "c9ccd3", 5); oval(c, 0, 0, 14, 14, "8f959e")
    ends = [(-180, 0), (180, 0)]
    c.restore()
    pans = []
    for ex, _ in ends:
        px = x + ex * math.cos(tilt)
        py = y - 170 + ex * math.sin(tilt)
        line(c, ((px, py), (px - 50, py + 90)), "8f959e", 3); line(c, ((px, py), (px + 50, py + 90)), "8f959e", 3)
        poly(c, ((px - 70, py + 90), (px + 70, py + 90), (px + 50, py + 110), (px - 50, py + 110)), "c9ccd3")
        pans.append((px, py + 90))
    return pans


def bowling_ball(c, x, y, r=54):
    oval(c, x, y, r, r, "2f3f7a"); oval(c, x - r * .3, y - r * .35, r * .3, r * .22, "5a6aa8")
    for dx, dy in ((-.15, -.3), (.15, -.32), (0, -.05)):
        oval(c, x + dx * r * 1.6, y + dy * r * 1.2, r * .11, r * .11, "141a3a")


def apple_premise(k):
    c, p, t = k.c, k.p, k.t
    hb = H("BEN")
    placed = p > .38
    tilt = .32 * (1 - ease(seg(p, .38, .55))) + .02 * math.sin(t * 6) * seg(p, .38, .6) * (1 - seg(p, .6, .8))
    rig = act(k, "BEN", 1000, BACK, A.merge(idle(k, 1, "smile"), motion_yaw=.35, look=(.6, .6),
                                            reach={"r": ((1050 - 1000) / hb + .25 * ease(seg(p, .1, .35)) * (1 - ease(seg(p, .4, .6))),
                                                         (ISL - 150 - BACK) / hb)}))
    C02.island(k)
    pans = balance(c, 1260, ISL, tilt)
    bowling_ball(c, pans[1][0], pans[1][1] - 54)
    hx, hy = rig["hands"]["r"]
    if placed:
        SC.apple(c, pans[0][0], pans[0][1] - 26, 26)
    else:
        SC.apple(c, hx, hy - 12, 26)
        MQ.prop(c, "apple", (hx, hy - 12), held_by=("BEN", "r"))
    act(k, "ROSIE", 1560, BACK, A.merge(idle(k, -1, "neutral"), look=(-.7, .5)))


def house_100g(k):
    c, t = k.c, k.t
    C02.breakfast_wide(k)
    g = .75 + .25 * math.sin(t * 2.4)
    SC.dial_wall(k, SC.dial_state(100, g))
    halo(c, S.DIAL_XY[0], S.DIAL_XY[1], 260, 260, "ffcf7a", .12 + .12 * math.sin(t * 2.4))


# ------------------------------------------------------------------ c01 flash-forwards (painters live in c06/c07)
def dial_cracked_ff(k):
    import shots_c07 as C07
    C07.dial_crisis(k, 480, 540, .25, .7)


def dad_stairs_ff(k):
    import shots_c07 as C07
    C07.holding(k, ff=True)


def recorder_ff(k):
    import shots_c07 as C07
    C07.recorder_ins(k)


def house_glow_ff(k):
    import shots_c06 as C06
    C06.planes(k, 1)


def dial_1000_ff(k):
    import shots_c07 as C07
    C07.dial_1000(k)


ACT = {
    "apple_drop": apple_drop, "apple_close": apple_close, "mom_calm": mom_calm, "rosie_floor": rosie_floor, "mom_toast": mom_toast, "dial_push": dial_push,
    "padlocks_night": padlocks_night, "dial_cracked_ff": dial_cracked_ff, "apple_premise": apple_premise,
    "house_100g": house_100g, "dad_stairs_ff": dad_stairs_ff, "recorder_ff": recorder_ff,
    "house_glow_ff": house_glow_ff, "dial_1000_ff": dial_1000_ff,
}


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "apple_close":
        cam = CM.shake(cam, u, .22 * shot.duration, 26, .35)
    if a == "mom_calm":
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .05 * p)
    if a in ("dial_push", "dial_cracked_ff", "dial_1000_ff"):
        cam = dict(cam); cam["z"] = cam["z"] * (1 + .18 * ease(p))
    if a == "dial_cracked_ff":
        cam = CM.handheld(cam, u, 6)
    if a == "house_100g":
        q = ease(seg(p, .25, 1.))
        cam = dict(cam); cam["cx"] += (S.DIAL_XY[0] - cam["cx"]) * .2 * q; cam["cy"] += (S.DIAL_XY[1] - cam["cy"]) * .3 * q
        cam["z"] = cam["z"] * (1 + .25 * q)          # gentle: the whole family stays in frame (QA: push cropped Dad/Ben)
    if a == "dad_stairs_ff":
        cam = CM.shake(cam, u, 0, 4, 9.)
    return cam
