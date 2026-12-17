"""Shared scene helpers for heavyhouse c01 + c04–c08 (dial, basement, street, props drawn by shots).
The NEW assets (assetlib, pending owner review) are imported, never copied:
home/gravity_dial, door_frame_marks, squashed_fridge, tile_crack, heavy_fx; machines/basement_machine + basement_room;
street/lamp_post_bend, porch_steps, police_tape; vehicles/sinking_car, science_van, bicycle; city/ben_street,
motel_room, city_night_tv, tv_news."""
import math
import random

import cairo

import hh_kit as KT
import hh_sets as S
from hh_kit import A, A2, I, F, HC, act, idle, talk, seg, ease, eout, H, MQ, PPM, dust, impact_lines
from sets_kit import box, oval, poly, line, label, halo, gradient
from longform25.assetlib.home import (gravity_dial as DIAL, squashed_fridge as SQF, tile_crack as TCRACK,
                                      heavy_fx as HFX, door_frame_marks as DFM, door as DOOR, bed as BED)
from longform25.assetlib.machines import basement_room as BROOM, basement_machine as MACH
from longform25.assetlib.city import ben_street as STREET, motel_room as MOTEL, city_night_tv as CITY, tv_news as TVN
from longform25.assetlib.street import police_tape as TAPE, porch_steps as STEPS, lamp_post_bend as LAMP
from longform25.assetlib.vehicles import science_van as VAN, sinking_car as SCAR, bicycle as BIKE
from longform25.assetlib.props import _hand as HAND

TAU = math.tau
HFX.MAT.setdefault("terracotta", ("c8704a", "a8583a", "8a4630", "3a2620", "5a3022"))   # the kitchen floor (apple insert)

# ------------------------------------------------------------------ the dial
def dial_state(value, glow=.5, crack=0., knob="ok", tape=True, wobble=0., counter=None, knob_turn=0.):
    st = dict(value=value, glow=glow, crack=crack, knob=knob, tape=tape, wobble=wobble, knob_turn=knob_turn)
    if counter:
        st["counter"] = counter
    return st


def dial_wall(k, state, night=False):
    """Redraw the kitchen-wall dial (over the baked one) with another value / glow / crack."""
    S.kitchen_dial(k.c, state, night)


def wall_bg(c, night=False, warm=False):
    if night:
        gradient(c, 0, 0, 2400, 1350, "3c3550", "2a2640")
    else:
        gradient(c, 0, 0, 2400, 1350, "f6e6bd" if not warm else "f4dcc8", "f0d79f" if not warm else "e8c6ae")
    for x in range(0, 2400, 160):                                         # faint wallpaper stripes
        line(c, ((x, 0), (x, 1350)), "00000010" if night else "e9d6a8", 3)


def dial_close(k, state, night=False, cy=600, r=430):
    """Full-frame insert of the dial on the kitchen wall (camera pushes in via move())."""
    c = k.c
    wall_bg(c, night)
    if night:
        halo(c, 1200, cy, 900, 800, "ffcf7a", .18 + .35 * state.get("glow", 0))
    DIAL.draw_at(c, 1200, cy, r, state)


def knob_close(k, state, night=True):
    """Insert framed on the little knob + Grandpa's DON'T tape (dial face cut off at the top)."""
    c = k.c
    wall_bg(c, night)
    halo(c, 1200, 200, 1100, 700, "ffcf7a", .30)
    DIAL.draw_at(c, 1200, -360, 600, state)
    return 1200, -360 + 330 * 600 / 250                                 # knob centre on screen


def knob_prop(c, x, y, r, rot=0.):
    """The trim knob once it is OFF the dial: the same dark knurled knob with the white tick as gravity_dial's 'ok'
    knob (one design everywhere: in Ben's hand, pocket, Dad's hand in the motel)."""
    c.save(); c.translate(x, y); c.rotate(rot)
    oval(c, 0, 0, r, r, "1f1714")
    oval(c, 0, 0, r * .94, r * .94, "3a2c26")
    for i in range(24):
        a = math.tau * i / 24
        line(c, ((math.cos(a) * r * .84, math.sin(a) * r * .84), (math.cos(a) * r * .98, math.sin(a) * r * .98)), "6a554b",
             max(1., r * .05))
    oval(c, 0, 0, r * .66, r * .66, "4a3a33")
    box(c, -r * .11, -r * .94, r * .22, r * .72, "fff3d6", r * .08)
    oval(c, -r * .25, -r * .33, r * .22, r * .14, "ffffff40")
    c.restore()


def sleeve_hand(c, x, y, ang, length=900, col="2879dc", fist=True, s=1.):
    """Ben's sleeve coming into an insert from off-screen, hand at (x, y), arm along angle ang (rad, pointing to hand)."""
    bx, by = x - math.cos(ang) * length, y - math.sin(ang) * length
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(*I.C(col)); c.set_line_width(150 * s); c.move_to(bx, by); c.line_to(x - math.cos(ang) * 70 * s, y - math.sin(ang) * 70 * s); c.stroke()
    c.restore()
    oval(c, x, y, 64 * s, 58 * s, "1b1820")
    if fist:
        for j in range(3):
            line(c, ((x - 30 * s + j * 22 * s, y - 30 * s), (x - 26 * s + j * 22 * s, y + 4 * s)), "34303c", 4 * s)


# ------------------------------------------------------------------ basement
def machine_state(k, value=100., lever=0., roar=0., off=False, recorder=True):
    """Machine look by gravity: hum (100) → white-hot roar (900+) → off."""
    if off:
        return dict(lever=1., glow=0., pulse=0., steam=0., recorder=recorder, photo=True)
    g = .55 + .45 * roar
    hz = 1.2 + 4 * roar
    st = dict(lever=lever, glow=g * (1 - lever), pulse=(k.t * hz) % 1, steam=roar, steam_t=k.t, shake=3 * roar * math.sin(k.t * 47),
                gauges=(min(1, value / 1000), .4 + .5 * roar, .3 + .6 * roar), recorder=recorder, photo=True)
    if roar > .5:
        st["core_col"] = "fff2c0"
    return st


def basement(k, fold=0., bulb=1., swing=0., top_light=.6, cracks=0., dust_=.5, machine=None):
    st = dict(fold=fold, bulb=bulb, swing=swing, top_light=top_light, cracks=cracks, dust=dust_,
              machine=machine if machine is not None else machine_state(k))
    BROOM.draw_set(k.c, st)


MX = 1620                                                                # machine x on the basement set
LEVER_UP = (MX + 2.1 * PPM, F - 1.71 * PPM)
LEVER_DOWN = (MX + 2.49 * PPM, F - .62 * PPM)
RECORDER = (MX + 1.81 * PPM, F - .76 * PPM)
PHOTO = (MX + 1.80 * PPM, F - 1.48 * PPM)
CORE = (MX - .55 * PPM, F - 1.42 * PPM)


def lever_grip(lever):
    """Grip point of the red lever (world) for lever 0 (up) .. 1 (down), swinging about its pivot."""
    px, py = MX + 2.15 * PPM, F - 1.11 * PPM
    a0 = math.atan2(LEVER_UP[1] - py, LEVER_UP[0] - px)
    a1 = math.atan2(LEVER_DOWN[1] - py, LEVER_DOWN[0] - px)
    r = math.hypot(LEVER_UP[0] - px, LEVER_UP[1] - py)
    a = a0 + (a1 - a0) * lever
    return px + r * math.cos(a), py + r * math.sin(a)


def stair_at(t, fold=0.):
    """Point on the basement stair nosing line, t 0 = top, 1 = floor."""
    return BROOM.stair_point(t, fold)


def machine_close(k, st, cx, cy, scale=3.2, bg="5a5560"):
    """Close insert of the machine's control cabinet: the machine drawn big so (cx, cy) world-metres point is centred.
    cx, cy: metres from the machine anchor (x right, y up)."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "6d6670", bg)
    s = PPM * scale
    x0 = 1200 - cx * s
    g0 = 675 + cy * s
    MACH.draw(c, x0, g0, s, 1, st)
    return x0, g0, s


# ------------------------------------------------------------------ street / props
def street(k, **st):
    STREET.draw_set(k.c, st)


def suitcase(c, x, ground, col="e0703a", s=1., handle=True):
    w, h = .42 * PPM * s, .62 * PPM * s
    box(c, x - w / 2, ground - h, w, h, col, 10 * s)
    for j in (1, 2):
        line(c, ((x - w / 2 + j * w / 3, ground - h + 8), (x - w / 2 + j * w / 3, ground - 8)), I_dark(col), 4 * s)
    for sd in (-1, 1):
        oval(c, x + sd * w * .32, ground - 2, 7 * s, 7 * s, "2b2a31")
    if handle:
        line(c, ((x - 14 * s, ground - h), (x - 14 * s, ground - h - 40 * s), (x + 14 * s, ground - h - 40 * s),
                 (x + 14 * s, ground - h)), "3a3942", 5 * s)


def I_dark(col, t=.18):
    return "".join(f"{round(v * 255):02x}" for v in I.dark(I.C(col), t))


def plane(c, x, y, s=1., ang=0., trail=None, trail_col=(1, 1, 1)):
    """Small airliner seen from below/side, nose along ang; trail = list of points behind it (contrail)."""
    if trail and len(trail) > 1:
        for j in range(len(trail) - 1):
            a = .55 * (j + 1) / len(trail)
            c.set_source_rgba(*trail_col, a); c.set_line_width(10 * s * (.4 + .6 * (j + 1) / len(trail)))
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(*trail[j]); c.line_to(*trail[j + 1]); c.stroke()
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    poly(c, ((-60, -4), (50, -6), (66, 0), (50, 6), (-60, 5)), "e9edf3")
    poly(c, ((-5, -4), (-25, -40), (-12, -40), (18, -4)), "c9d1dc")
    poly(c, ((-5, 4), (-25, 40), (-12, 40), (18, 4)), "c9d1dc")
    poly(c, ((-52, -3), (-66, -18), (-58, -18), (-44, -3)), "c9d1dc")
    oval(c, 2, 9, 7, 4, "aab3bf"); oval(c, 2, -9, 7, 4, "aab3bf")
    c.restore()
    oval(c, x, y, 5, 5, "ff4b4b")


def curved_trail(x0, y0, x1, y1, bend, n=24, q=1.):
    """Contrail points from (x0, y0) toward (x1, y1), bowed by `bend` px toward the ground at the middle; q = drawn part."""
    pts = []
    m = max(2, int(n * q))
    for j in range(m + 1):
        u = j / n
        pts.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + bend * math.sin(math.pi * u) * u))
    return pts


def robot(c, x, ground, fold=0., s=1., arm=0.):
    """Voss's survey robot (side view): tracked base, box body with LAB stripe, mast camera, one arm. fold 0..1
    collapses it like a lawn chair (mast and body fold flat onto the tracks)."""
    f = ease(fold)
    sc = PPM * s / 250
    c.save(); c.translate(x, ground); c.scale(sc, sc)
    box(c, -150, -70, 300, 70, "2b2a31", 30)                                  # tracks
    for j in range(5):
        oval(c, -110 + j * 55, -35, 26, 26, "4a4955"); oval(c, -110 + j * 55, -35, 9, 9, "8a8a96")
    c.save(); c.translate(-120, -70); c.rotate(-1.35 * f)                     # body hinges at the back of the tracks
    box(c, 0, -230, 250, 230, "eef1f5", 18); box(c, 0, -120, 250, 28, "2f6fc4", 4)
    label(c, "NGL-7", 125, -180, 30, "2f6fc4")
    c.save(); c.translate(200, -230); c.rotate(-1.2 * f)                      # camera mast folds too
    box(c, -12, -200, 24, 200, "c3cad3", 8)
    box(c, -50, -260, 100, 70, "3a3942", 14); oval(c, 30, -225, 22, 22, "8fb6d8"); oval(c, 30, -225, 10, 10, "1a1a22")
    oval(c, -30, -250, 7, 7, "e23b3b")
    c.restore()
    c.save(); c.translate(250, -150); c.rotate(.5 - .9 * arm + 1.0 * f)       # arm
    box(c, 0, -14, 150, 28, "c3cad3", 12); oval(c, 150, 0, 24, 24, "8a8a96")
    c.restore()
    c.restore()
    c.restore()


# ------------------------------------------------------------------ apples (hook + mirror)
def apple(c, x, y, r=26, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot)
    oval(c, -r * .28, 0, r * .72, r * .9, "d8352f"); oval(c, r * .28, 0, r * .72, r * .9, "d8352f")
    oval(c, -r * .3, -r * .35, r * .22, r * .3, "f2756a")
    line(c, ((0, -r * .8), (r * .1, -r * 1.25)), "5a3a22", r * .14)
    poly(c, ((r * .1, -r * 1.1), (r * .7, -r * 1.35), (r * .3, -r * .9)), "5fa246")
    c.restore()


def apple_asset(c, x, ground, ppm, facing=1, st=None):
    """heavy_fx.sunk draw_fn: an apple resting on the floor at (x, ground)."""
    r = .045 * ppm
    apple(c, x, ground - r * .9, r)


def sunk_apple(k, x, ground, depth_m, material="tile"):
    HFX.sunk(k.c, x, ground, PPM, apple_asset, depth_m, width_m=.16, material=material, seed=7, cracks=1., squash=.22)


# ------------------------------------------------------------------ people helpers
def keyed(k, who, x, floor, pose, **kw):
    return act(k, who, x, floor, pose, **kw)


def pocket_pose(k, d, emo="nervous"):
    """Hand pressed over the hoodie pocket (the knob)."""
    near = "r" if d > 0 else "l"
    far = "l" if d > 0 else "r"
    # near-frontal (yaw .15) so both elbows hang down beside the body (turned views bent them forward: ELBOW)
    return A.merge(idle(k, d, "blush" if emo == "nervous" else emo), motion_yaw=.15 * d, look=(.3 * d, .1),
                   reach={near: (d * .07, -.50), far: (-d * .14, -.40)})          # one hand on the pocket, other at the side


def headphones(c, rig, h):
    hx, hy, r = rig["head"]
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(*I.C("2b2a31")); c.set_line_width(r * .16)
    c.arc(hx, hy, r * 1.06, math.pi * 1.08, math.pi * 1.92); c.stroke()
    c.restore()
    for sd in (-1, 1):
        oval(c, hx + sd * r * .98, hy + r * .05, r * .22, r * .30, "ee7fb0")


def tears(c, rig, k, amount=1.):
    hx, hy, r = rig["head"]
    for sd in (-1, 1):
        ph = (k.t * 1.3 + (sd > 0) * .5) % 1
        oval(c, hx + sd * r * .42, hy + r * (.15 + .5 * ph), r * .07, r * .10, "9fd6f0")


def flashlight(c, x, y, ang, length=700, a=.35):
    c.save()
    c.move_to(x, y)
    c.line_to(x + length * math.cos(ang - .18), y + length * math.sin(ang - .18))
    c.line_to(x + length * math.cos(ang + .18), y + length * math.sin(ang + .18))
    c.close_path()
    g = cairo.LinearGradient(x, y, x + length * math.cos(ang), y + length * math.sin(ang))
    g.add_color_stop_rgba(0, 1, .97, .8, a); g.add_color_stop_rgba(1, 1, .97, .8, 0)
    c.set_source(g); c.fill(); c.restore()
    box(c, x - 18, y - 9, 36, 18, "3a3942", 6)


def in_bed(k, who, x, ground, sitting=False, pose=None, facing=1):
    """assetlib interact.lie_in_bed (bed base + quilt + person), rig captured into k.rigs[who] in world coords."""
    cap = {}
    orig = I.draw_char

    def grab(cc, ch, *a, **kw):
        r = orig(cc, ch, *a, **kw)
        if ch.name == who:
            cap["rig"] = r
        return r
    I.draw_char = grab
    try:
        KT.IT.lie_in_bed(BED, k.c, x, ground, PPM, who, facing, height=H(who) / PPM, sitting=sitting,
                         pose=KT.finish(k, who, pose or {}))
    finally:
        I.draw_char = orig
    rig = KT._offset_rig(cap["rig"], x, ground) if "rig" in cap else {"head": (x, ground - 300, 40), "hands": {}}
    rig["h"] = H(who)
    k.rigs[who] = rig
    return rig
