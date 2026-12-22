"""isC1 helpers for shots_c01 … shots_c04 (2026-12-21). C2 may import read-only (climax_frame for c07_n1).

- move(cam, shot, u, prefix): per-action camera moves (CAM table) + a default push-in on every shot of the module, so
  the camera never stands still (owner data 2026-12-21: 70 % gone in 2 min → fast, always moving).
- climax_frame(k, ...): THE cold-open frame (climax:red): volcano erupting, 31 kids + Ms. Park on the crate + Kai,
  one raft, the carved 90 board counting, every face turning to Ben (back view in the foreground, genius rings).
- ferry_ext(c, x, y, s, t): the class-trip ferry from outside at real scale (s = px per metre; 38 m long).
- shore(k, stage): per-frame waves on the plate's water line.  depth(stage, y) → scale for a person at floor y.
- formula(k, …): Ben's floating cyan maths.  reach(...): IK target in the pose units (H) from a world point."""
import math
import random

import cairo

import cast as CA
import is_cast as K
import is_moves as M
import is_fx as F
import is_kit as KT
import is_sets as IS
from is_kit import act, mv, sc_at, seg, lerp, eout, cue, glow_text, glow_arc, pulse, text, H   # noqa: F401
from is_sets import box, oval, poly, line, halo   # noqa: F401
import ifnlib as I

ease, clamp = I.ease, I.clamp
TAU = math.tau

# ------------------------------------------------------------------ camera
CAM = {}     # action → dict(z=(m0, m1), x=(dx0, dx1), y=(dy0, dy1), curve="ease"|"lin"|"whip"|"crash", rot=(r0, r1))
DEFAULT_PUSH = .05


def _curve(p, kind):
    if kind == "lin":
        return p
    if kind == "whip":                       # fast start, settles (whip pan / snap zoom)
        return 1 - (1 - p) ** 4
    if kind == "crash":                      # holds, then a crash zoom in the last 35 %
        return eout(seg(p, .65, 1.)) if p > .65 else 0.
    if kind == "late":
        return ease(seg(p, .3, 1.))
    return ease(p)


def move(cam, shot, u, prefixes):
    if not shot.action.startswith(prefixes):
        return cam
    cam = dict(cam)
    p = clamp(u / max(shot.duration, 1e-3))
    m = CAM.get(shot.action)
    if m is None:
        cam["z"] *= 1 + DEFAULT_PUSH * ease(p)
        return cam
    e = _curve(p, m.get("curve", "ease"))
    z0, z1 = m.get("z", (1., 1.))
    cam["z"] *= lerp(z0, z1, e)
    dx0, dx1 = m.get("x", (0, 0))
    dy0, dy1 = m.get("y", (0, 0))
    cam["cx"] += lerp(dx0, dx1, e)
    cam["cy"] += lerp(dy0, dy1, e)
    if "rot" in m:
        cam["rot"] = cam.get("rot", 0.) + lerp(*m["rot"], e)
    if "shake" in m:                         # trembling camera (rumbles), grows with p unless shake_flat
        a = m["shake"] * (1. if m.get("shake_flat") else p)
        cam["cx"] += a * math.sin(u * 53.) / cam["z"]
        cam["cy"] += a * math.cos(u * 47.) / cam["z"]
    return cam


# ------------------------------------------------------------------ small helpers
def depth(stage, y):
    return sc_at(stage, y)


def reach(x, floor, h, px, py):
    """IK target for pose['reach'] (units of the figure height h, from the floor point)."""
    return ((px - x) / h, (py - floor) / h)


def shore(k, stage, amp=5, rows=2):
    w = IS.marks(stage).get("water", {})
    pts = w.get("line")
    if pts:
        F.waves(k.c, k.t, pts, amp, rows)


def formula(k, s, x, y, size, t0=0., dur=None, rise=40.):
    """cyan formula that pops in at line-time t0 (s), rises a little and fades after dur."""
    age = k.lu - t0
    if age < 0:
        return
    a = eout(seg(age, 0, .18))
    if dur is not None:
        a *= 1 - seg(age, dur, dur + .3)
    if a <= 0:
        return
    glow_text(k.c, s, x, y - rise * eout(seg(age, 0, 1.2)), size * (.8 + .2 * eout(seg(age, 0, .25))), a=a)


def flash(k, age, dur=.25, col=(1, 1, 1), a=.85):
    """full-world white flash that dies in dur (age = seconds since the hit)."""
    if 0 <= age < dur:
        k.post.append(lambda: (k.c.set_source_rgba(*col, a * (1 - age / dur)), k.c.paint()))


def no_glasses():
    """`with no_glasses():` Omar drawn without his glasses (Ben is using them)."""
    class _NG:
        def __enter__(self):
            self.v = K.CAST["OMAR"].get("glasses")
            K.CAST["OMAR"]["glasses"] = False

        def __exit__(self, *a):
            K.CAST["OMAR"]["glasses"] = self.v
    return _NG()


def lead_hands(d):
    return M.lead(d)


def pose(name, k, who, d=1, t=None, **kw):
    return M.pose(name, k.t if t is None else t, d, who, **kw)


def look_pose(k, who, d, emo="neutral", look=(0., 0.), yaw=.45, **kw):
    p = M.idle(k.t, d, who, emo)
    p["look"] = look
    p["motion_yaw"] = yaw * d
    p.update(kw)
    return p


def cheer_pose(k, who, d, j=0, emo="happy"):
    a, b = M.lead(d)
    tt = k.t + j * .37
    up = .5 + .5 * math.sin(TAU * 1.6 * tt)
    return M._base(d, .3, emo=emo, reach={a: (d * .2, -1.02 - .05 * up), b: (-d * .14, -1.0 - .05 * (1 - up))},
                   root_y=-.015 * up, mouth=.5)


def screen_dim(k, a):
    if a > 0:
        k.post.append(lambda: (k.c.set_source_rgba(0, 0, 0, a), k.c.paint()))


# ------------------------------------------------------------------ the ferry from outside (real scale)
def ferry_ext(c, x, y, s, t, tilt=0., smoke=0., storm=False):
    """Class-trip ferry, bow to the RIGHT, waterline centre (x, y); s = px per metre (38 m long, 7.5 m to the bridge
    roof). White hull, blue band, blue rails, orange lifeboat, CLASS TRIP banner, a red funnel. Bobs with t."""
    bob = math.sin(t * 1.3) * .12 * s
    c.save()
    c.translate(x, y + bob)
    c.rotate(tilt + .008 * math.sin(t * 1.1))
    L = 38 * s
    hull = [(-L / 2, -3.2 * s), (L / 2 + 1.5 * s, -3.4 * s), (L / 2 - 1.2 * s, .9 * s), (-L / 2 + .6 * s, .9 * s)]
    poly(c, hull, "f6f7f9", max(1.5, .08 * s))
    poly(c, [(-L / 2 + .3 * s, -.2 * s), (L / 2 + .2 * s, -.2 * s), (L / 2 - 1.0 * s, .9 * s), (-L / 2 + .6 * s, .9 * s)],
         "c73a35", 0, out=False)
    line(c, [(-L / 2 + .1 * s, -1.4 * s), (L / 2 + .9 * s, -1.4 * s)], "2c6fc0", .55 * s)
    for j in range(16):                                         # portholes
        px = -L / 2 + 2.5 * s + j * 2.1 * s
        oval(c, px, -2.4 * s, .28 * s, .28 * s, "9fd0ef", max(1, .05 * s))
    # main deck cabin
    box(c, -L / 2 + 3 * s, -6.2 * s, 22 * s, 3.0 * s, "ffffff", .3 * s, max(1.2, .07 * s))
    for j in range(9):
        box(c, -L / 2 + 4 * s + j * 2.3 * s, -5.6 * s, 1.5 * s, 1.1 * s, "8cc8ec", .15 * s, max(1, .04 * s))
    # rails on the open deck (bow)
    for yy in (-4.4 * s, -3.8 * s):
        line(c, [(-L / 2 + 25.5 * s, yy), (L / 2 + .6 * s, yy)], "2c6fc0", .14 * s)
    for j in range(10):
        xx = -L / 2 + 25.5 * s + j * 1.25 * s
        line(c, [(xx, -4.6 * s), (xx, -3.3 * s)], "2c6fc0", .1 * s)
    # bridge + funnel + mast
    box(c, -L / 2 + 17 * s, -8.8 * s, 7.5 * s, 2.7 * s, "ffffff", .3 * s, max(1.2, .07 * s))
    box(c, -L / 2 + 17.6 * s, -8.2 * s, 6.3 * s, .9 * s, "38506e", .15 * s, max(1, .04 * s))
    poly(c, [(-L / 2 + 9 * s, -6.2 * s), (-L / 2 + 12 * s, -6.2 * s), (-L / 2 + 11.6 * s, -9.6 * s),
             (-L / 2 + 9.3 * s, -9.6 * s)], "d23f33", max(1, .06 * s))
    line(c, [(-L / 2 + 9.2 * s, -8.9 * s), (-L / 2 + 11.7 * s, -8.9 * s)], "1f2a3a", .35 * s)
    line(c, [(-L / 2 + 21 * s, -8.8 * s), (-L / 2 + 21 * s, -12 * s)], "56606e", .14 * s)
    # orange lifeboat on the cabin roof
    poly(c, [(-L / 2 + 3.5 * s, -6.9 * s), (-L / 2 + 9 * s, -6.9 * s), (-L / 2 + 8.3 * s, -6.2 * s),
             (-L / 2 + 4.2 * s, -6.2 * s)], "f08a24", max(1, .05 * s))
    # banner
    c.save()
    c.translate(-L / 2 + 13.5 * s, -4.8 * s)
    text(c, "CLASS TRIP", 0, 0, max(6, 1.0 * s), "1f4e8a")
    c.restore()
    c.restore()
    if smoke > 0:
        F.smoke(c, x - L / 2 + 10.5 * s, y - 9.6 * s, t, 1.6 * s, 14 * s, True, smoke)
    # wake + bow foam
    for j in range(6):
        u = (t * .6 + j / 6) % 1
        oval(c, x - L / 2 - u * 10 * s, y + .9 * s + bob, (1.5 + 3 * u) * s, .35 * s, "ffffff", 0, .6 * (1 - u), False)
    oval(c, x + L / 2, y + .7 * s + bob, 2.2 * s, .4 * s, "ffffff", 0, .8, False)


def open_sea(k, horizon=640, storm=False):
    """sky + open sea over the whole world (for exterior ferry shots)."""
    c = k.c
    sky = ("6f7d78", "a3aca5") if storm else ("6db8ec", "cbe9fb")
    KT.gradient(c, 0, 0, 2400, horizon, sky[0], sky[1])
    sea = ("4b6a66", "2f4a49") if storm else ("4fc0d9", "1f7fb3")
    KT.gradient(c, 0, horizon, 2400, 1350 - horizon, sea[0], sea[1])
    rnd = random.Random(4)
    for j in range(60):
        yy = horizon + (j / 60) ** 1.6 * (1350 - horizon)
        xx = (rnd.uniform(0, 2400) + k.t * 40 * (1 + j / 30)) % 2600 - 100
        ln = 30 + 120 * j / 60
        line(c, [(xx, yy), (xx + ln, yy)], "ffffff", 1 + 2 * j / 60, .35)
    if not storm:
        for (cx, cy, r) in ((400, 180, 90), (1700, 140, 120), (2150, 260, 70)):
            for dx, dy, rr in ((0, 0, 1), (.8, .2, .7), (-.8, .25, .65)):
                oval(c, cx + dx * r + 8 * k.t, cy + dy * r, rr * r * 1.3, rr * r * .8, "ffffff", 0, .95, False)


# ------------------------------------------------------------------ THE climax frame (c01 cold open + c07_n1)
CX = "climax:red"
CX_BEN = (1150, 1330)            # Ben, back view, foreground (feet just below the frame edge at zoom .8)
CX_CRATER = (900, 150)
CX_BOARD = (520, 1080)
# (who, x, floor) — 27 extras + Omar, Rosie, Tank, Mia = 31 kids; Ms. Park on the crate; Kai by the raft
CX_KIDS = [("TANK", 1700, 955), ("X5", 1380, 1050), ("MIA", 760, 1045), ("ROSIE", 930, 1150)]
_XS = [(470, 935), (600, 945), (1000, 940), (1130, 950), (1260, 945), (1530, 950), (1860, 960), (1990, 965),
       (2130, 975),
       (440, 1035), (590, 1040), (900, 1045), (1060, 1050), (1220, 1055), (1540, 1055), (1700, 1060),
       (1870, 1065), (2230, 1070),
       (380, 1135), (560, 1145), (740, 1150), (1450, 1160), (1610, 1165), (1790, 1170), (300, 1230), (620, 1240),
       (1700, 1250)]
CX_KIDS += [(f"X{i % CA.NX}", x, y) for i, (x, y) in enumerate(_XS)]
CX_KIDS.sort(key=lambda r: r[2])
CX_PARK = "crate"
CX_KAI = (1395, 928)
CX_BOMBS = [((900, 150), (2050, 640), 260, .0), ((900, 150), (300, 760), 300, .55), ((900, 150), (1600, 700), 380, 1.1),
            ((900, 150), (2300, 820), 340, 1.6)]
CX_LAVA = [(900, 160), (980, 300), (1040, 430), (1150, 560)]


def climax_turn(i, t, turn_t):
    """0 → 1 head turn of kid i (staggered 0.04 s per kid from turn_t)."""
    if turn_t is None:
        return 1.
    return clamp((t - turn_t - .04 * (i % 9)) / .12)


def climax_frame(k, turn_t=None, g=1., tt=None, kids=True, ben=True, bombs=True, predict=False, count_t=0.,
                 ben_pose=None, ben_view="back", only=None):
    """Paint the cold-open climax over the climax:red plate.
    turn_t: absolute film time when the faces turn to Ben (None = already turned, math.inf = still on the volcano).
    g: Ben's genius-mode strength. count_t: seconds the 90 board has counted. predict: show the cyan landing arcs.
    only: set of names to draw (close-ups that reuse the staging); None = everyone."""
    c = k.c
    t = k.t if tt is None else tt
    F.volcano(c, *CX_CRATER, t, .62)
    F.lava(c, CX_LAVA, t, front=1, w=26)
    if bombs:
        for j, (a, b, h, off) in enumerate(CX_BOMBS):
            F.bomb(c, a, b, h, (t + off) % 2.6 - .3, 2.0, predict=predict, r=12)
    shore(k, CX, amp=5, rows=2)
    KT.paint_layer(c, CX, "raft")                           # the raft sits IN the water: over the waves
    F.countdown(c, count_t, *CX_BOARD)
    bx = CX_BEN[0]
    for i, (who, x, fl) in enumerate(CX_KIDS):
        if only is not None and who not in only:
            continue
        if not kids and who.startswith("X"):
            continue
        sc = sc_at(CX, fl)
        q = climax_turn(i, k.t, turn_t)
        d = 1 if x < bx else -1
        if q < .5:                                          # still watching the volcano (back to us)
            dv = 1 if x < CX_CRATER[0] else -1
            p = M.idle(t + i * .3, dv, who if not who.startswith("X") else "BEN", "shock")
            p["look"] = (.3 * dv, -.8)
            view = "back"
        else:
            p = M.idle(t + i * .3, d, who if not who.startswith("X") else "BEN", "shock")
            p["look"] = (-.5 * d * (abs(x - bx) > 200), .45)
            p["motion_yaw"] = .25 * d
            view = "front"
        if who.startswith("X"):
            p["blink"] = I.clamp(.0 + .9 * (abs(math.sin(k.t * 1.7 + i)) > .985))
            p.setdefault("mouth", .15)
            CA.draw(c, who, x, fl, p, k.t, sc, view)
        else:
            act(k, who, x, fl, p, sc, view=view)
    if only is None or "PARK" in only:
        p = M.sit_crate(k.t, -1, "PARK")
        p["emo"] = "shock"
        KT.sit_plate(k, "PARK", CX, "crate", d=-1, over=dict(p, emo="shock"))
    if only is not None and "KAI" in only:                  # lead QA: Omar + Kai arrive by boat in c07, never on this beach
        kx, kf = CX_KAI
        p = M.idle(k.t, -1, "KAI", "focused")
        p["look"] = (-.6, .3)
        act(k, "KAI", kx, kf, p, sc_at(CX, kf))
    F.ash(c, t, 260)
    if ben and (only is None or "BEN" in only):
        p = ben_pose or M.idle(k.t, 1, "BEN", "focused")
        p = dict(p)
        if ben_view == "back":
            p["look"] = (0., -.2)
        r = act(k, "BEN", bx, CX_BEN[1], p, sc_at(CX, CX_BEN[1]), genius=g, view=ben_view)
        return r
    return None


def life_vest(c, r, a=1.):
    """orange life jacket worn over the torso (from the rig's collar; width from the head radius)."""
    cx, cy = r["collar"]
    h = r["h"]
    R = r["head"][2]
    w = 1.25 * R
    poly(c, [(cx - w, cy + .02 * h), (cx - .35 * w, cy - .01 * h), (cx - .2 * w, cy + .12 * h), (cx + .2 * w, cy + .12 * h),
             (cx + .35 * w, cy - .01 * h), (cx + w, cy + .02 * h), (cx + .95 * w, cy + .30 * h),
             (cx - .95 * w, cy + .30 * h)], "f07a1e", max(1.5, .006 * h), a)
    for yy in (.17, .24):
        line(c, [(cx - .93 * w, cy + yy * h), (cx + .93 * w, cy + yy * h)], "f4f4f4", .018 * h, a)


def held_vest(c, x, y, h, a=1.):
    """a folded life jacket held between hands at (x, y); h = holder height."""
    box(c, x - .09 * h, y - .07 * h, .18 * h, .14 * h, "f07a1e", .02 * h, max(1.5, .005 * h), a)
    line(c, [(x - .08 * h, y), (x + .08 * h, y)], "f4f4f4", .014 * h, a)


def memory_tint(k, col=(1., .86, .6), a=.22):
    """flashback look: warm wash + soft vignette (post, over the grade)."""
    def f():
        c = k.c
        c.set_source_rgba(*col, a); c.paint()
        g = cairo.RadialGradient(1200, 675, 500, 1200, 675, 1500)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .15, .08, .02, .55)
        c.set_source(g); c.paint()
    k.post.append(f)


def place(k, who, name, x, fl, d, stage, emo=None, over=None, genius=None, **kw):
    """mv() at true depth scale on a stage (emo passed only where the move takes it)."""
    if emo is not None:
        kw["emo"] = emo
    return mv(k, name, who, x, fl, d, sc_at(stage, fl), over=over, genius=genius, **kw)
