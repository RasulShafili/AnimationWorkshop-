"""Shared shot helpers for heavyhouse painters (Ctx, acting wrappers, sitting via assetlib, extras, small effects).
Pattern copied from hidden/shots_hd.py. Every walk travels (gait_dx), every sitter sits on a drawn asset or a seat
registered with motionqa.seat, props held in hands are positioned from the rig's hand points."""
import math
import random

import cairo
from filmkit.core import FPS, speaking

import hh_cast as HC
import hh_sets as S
import emotion as E
import motionqa as MQ                       # seat()/prop() are no-ops unless QA is recording
from hh_cast import A, A2, I, K, PPM, HEIGHT, CAST, draw
from sets_kit import box, oval, poly, line, label, halo, gradient
from longform25.assetlib import interact as IT
from longform25.assetlib.home import sofa as SOFA, armchair as ARMCHAIR, chair as CHAIR

F = K.FLOOR


class Ctx:
    """k.u/k.p shot-local time/progress; k.lu/k.lp line-local. When all cuts of a line share one action, u/p follow
    the line so a split shot never replays."""
    def __init__(self, c, shot, u, t, rigs, cuts=None):
        self.c, self.shot, self.u, self.t, self.rigs = c, shot, u, t, rigs
        self.p = u / max(shot.duration, 1e-3)
        self.dur = shot.duration                     # always the span p runs over (line span when u/p follow the line)
        self.a = shot.action
        if cuts is None:
            from filmkit.core import registry
            cuts = [cut for cut in registry().shots if cut.line is shot.line]
        if cuts:
            self.lu = t - cuts[0].start / FPS
            self.lp = self.lu * FPS / (cuts[-1].stop - cuts[0].start)
            if len(cuts) > 1 and all(cut.action == self.a for cut in cuts):
                self.u, self.p = self.lu, self.lp
                self.dur = (cuts[-1].stop - cuts[0].start) / FPS
        else:
            self.lu, self.lp = u, self.p


def ease(x):
    x = I.clamp(x)
    return x * x * (3 - 2 * x)


def eout(x):
    x = I.clamp(x)
    return 1 - (1 - x) ** 3


def seg(p, a, b):
    return I.clamp((p - a) / max(b - a, 1e-6))


def mouth_of(k, who):
    sh = k.shot
    if sh.dialogue and sh.line["who"] == who:
        return speaking(sh, k.t)
    return None


def finish(k, who, pose):
    p = dict(pose)
    p["blink"] = p.get("blink", 0) if p.pop("noblink", False) else max(p.get("blink", 0), E.blink_track(k.t, len(who) * 7))
    m = mouth_of(k, who)
    if m is not None:
        p["mouth"] = m
    elif k.shot.dialogue:
        p["mouth"] = 0
    return p


def act(k, who, x, floor, pose, scale=1., key=None, **kw):
    rig = draw(k.c, who, x, floor, finish(k, who, pose), scale=scale, **kw)
    k.rigs[key or who] = rig
    return rig


def H(who, scale=1.):
    return HEIGHT[who] * scale


def idle(k, d, emo="neutral", **over):
    s = math.sin(k.t * 1.7 + d)
    base = A.merge(A.offer(d), emo=emo, reach={}, mouth=0, lean=.012 * s * d)
    base["bob"] = -1.5 * abs(math.sin(k.t * 1.1))
    return A.merge(base, **over)


def talk(k, d, emo="smile", energy=.5, **over):
    return A.merge(A.talk(k.t, d, energy), emo=emo, **over)


def walking(k, d, speed=.9, emo="neutral", **over):
    pose = I.walk(k.t, speed, facing=d)
    for arm, sign in (("la", -1), ("ra", 1)):
        upper, lower = pose[arm]
        pose[arm] = upper + sign * .19, lower
    return A.merge(pose, emo=emo, **over)


def wdx(k, who, speed=.9, d=1, scale=1., fn=None, **kw):
    """Distance walked since the shot started with gait fn (default ifnlib.walk), foot-locked."""
    h = H(who, scale)
    if fn is None:
        return h * (I.walk(k.t, speed, facing=d)["travel"] - I.walk(k.t - k.u, speed, facing=d)["travel"])
    return A2.gait_dx(fn, k.t, k.u, h, d=d, speed=speed, **kw)


def to_reach(x, floor, h, pt):
    return ((pt[0] - x) / h, (pt[1] - floor) / h)


def _offset_rig(rig, ox, oy):
    out = dict(rig)
    for key in ("collar", "patch", "camera"):
        if key in out and out[key] is not None:
            out[key] = (out[key][0] + ox, out[key][1] + oy)
    if "head" in out:
        hx, hy, r = out["head"]
        out["head"] = (hx + ox, hy + oy, r)
    for key in ("hands", "ankles"):
        if isinstance(out.get(key), dict):
            out[key] = {s: (v[0] + ox, v[1] + oy) for s, v in out[key].items()}
    return out


def sit(k, asset, who, x, ground, d=1, pose=None, scale=1., key=None, state=None):
    """Seat `who` on an assetlib seat (chair/sofa/armchair, side view) via interact.sit_on. Returns the rig in
    world coordinates (sit_on translates the context, so the captured rig is offset back)."""
    cap = {}
    orig = I.draw_char

    def grab(c, ch, *a, **kw):
        r = orig(c, ch, *a, **kw)
        if ch.name == who:
            cap["rig"] = r
        return r
    I.draw_char = grab
    try:
        p = finish(k, who, pose or {})
        IT.sit_on(asset, k.c, x, ground, PPM * scale, who, d, height=HEIGHT[who] / PPM, pose=p, state=state)
    finally:
        I.draw_char = orig
    rig = _offset_rig(cap.get("rig", {"head": (x, ground - .8 * H(who, scale), .15 * H(who, scale)), "hands": {}}),
                      x, ground)
    rig["h"] = H(who, scale)
    k.rigs[key or who] = rig
    return rig


class sofa:                                   # ghost: same geometry as assetlib sofa, draws nothing (sitter only)
    meta = SOFA.meta

    @staticmethod
    def draw(*a, **kw):
        pass


SOFA_W = 1.78                                 # loveseat: assetlib sofa 3/4 view squeezed to two seats (2.22 m → 1.78 m)
SOFA_SX = SOFA_W / 2.22


def sofa_draw(c, x, ground, who="MAYA", scale=1.):
    """Two-seat sofa, 3/4 view, centre at (x, ground); seat height fitted to `who` like sit_on. Registers the seat."""
    s = PPM * scale
    h = HEIGHT[who] / PPM
    seat = IT.seat_height_for(who, h)
    c.save(); c.translate(x, ground); c.scale(SOFA_SX, 1)
    IT._fit_supports(c, SOFA, s, 1, {"view": "3/4"}, SOFA.meta["seat_line"], seat)
    c.restore()
    MQ.seat(c, x - .8 * s, x + .8 * s, ground - seat * s, "sofa2")
    return seat


def sofa_sit(k, who, x, ground, pose=None, scale=1., seat_dx=-.30, key=None, draw_sofa=True, d=1):
    """Sofa (two seats) + `who` sitting on its left seat (seat_dx m from the centre), profile facing d."""
    if draw_sofa:
        sofa_draw(k.c, x, ground, who, scale)
    return sit(k, sofa, who, x + seat_dx * PPM * scale, ground, d, pose, scale, key)


def extra(k, name, col, x, floor, pose, scale=1., hair=None, hair_col="3a2a22", head=None, h=440, pants="2b2b41"):
    ch = I.Ch(name, col, hair=hair, hair_col=hair_col, head=head or "1b1820", pants=pants)
    p = dict(pose)
    p["blink"] = max(p.get("blink", 0), E.blink_track(k.t, len(name) * 5 + int(x) % 7))
    return I.draw_char(k.c, ch, x, floor, h * scale, p, .24)


EXTRAS = (("b96554", "curly", "3a2a22", None), ("688958", "long", "5a3a22", "3a2a24"), ("bd8a42", None, "", None),
          ("8a7fb0", "braids", "2b1e18", "3a2a24"), ("c9c2b8", "cap", "6a2a2a", None), ("795861", "long", "8a5a32", None),
          ("d27a5e", None, "", "3a2a24"), ("9a8f84", "beanie", "4a4a5a", None))


def extra_n(k, j, x, floor, pose, scale=1., h=430):
    col, hair, hc, head = EXTRAS[j % len(EXTRAS)]
    return extra(k, f"X{j}", col, x, floor, pose, scale, hair=hair, hair_col=hc or "3a2a22", head=head, h=h)


# ------------------------------------------------------------------ small effects (cartoon physics)
def dust(c, x, y, k, w=120, n=7, col="d9cbb6", seed=2):
    """Impact dust puffs spreading from (x, y), k 0..1."""
    if not 0 < k < 1:
        return
    rnd = random.Random(seed)
    for j in range(n):
        a = math.pi * (j + .5) / n
        r = w * (.3 + .9 * eout(k)) * rnd.uniform(.7, 1.1)
        c.set_source_rgba(*I.C(col), .75 * (1 - k))
        c.arc(x - math.cos(a) * r, y - math.sin(a) * r * .35, w * (.10 + .14 * k), 0, math.tau); c.fill()


def impact_lines(c, x, y, k, r=90, n=8, col="ffffff", w=5):
    if not 0 < k < 1:
        return
    for j in range(n):
        a = math.tau * j / n + .2
        r0, r1 = r * (.5 + .6 * k), r * (.9 + .9 * k)
        c.set_source_rgba(*I.C(col), 1 - k)
        c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a) * .6); c.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a) * .6)
        c.stroke()


def floor_crack(c, x, y, amount, s=1., seed=5):
    """INTERIM star crack on a floor (swap for assetlib heavy_house_damage crack decal when approved)."""
    if amount <= 0:
        return
    rnd = random.Random(seed)
    c.save(); c.translate(x, y); c.scale(1, .32)
    for j in range(9):
        a = math.tau * j / 9 + rnd.uniform(-.2, .2)
        L = s * 150 * amount * rnd.uniform(.6, 1.2)
        pts = [(0, 0)]
        for q in range(1, 4):
            pts.append((math.cos(a) * L * q / 3 + rnd.uniform(-10, 10) * s, math.sin(a) * L * q / 3 + rnd.uniform(-10, 10) * s))
        line(c, pts, "5a3022", 5 * s)
    oval(c, 0, 0, 34 * s * amount, 34 * s * amount, "6a3a2a")
    c.restore()


def sunk(c, draw_fn, x, ground, depth, lip_w, lip_col="b38f74", lip_dark="8e6f58"):
    """INTERIM sink-into-the-floor: draw_fn(c) drawn shifted down by depth and clipped at the floor line, plus a
    crater lip (swap for assetlib heavy_house_damage sunk helper when approved)."""
    if depth > 1:                                         # crater first, the prop sinks into it
        c.save(); c.translate(x, ground); c.scale(1, .22)
        c.arc(0, 0, lip_w * .62, 0, math.tau); c.set_source_rgb(*I.C(lip_dark)); c.fill()
        c.restore()
    c.save()
    c.rectangle(x - lip_w * 2, -5000, lip_w * 4, ground + 5000)
    c.clip()
    c.translate(0, depth)
    draw_fn(c)
    c.restore()
    if depth > 1:
        line(c, ((x - lip_w * .62, ground), (x + lip_w * .62, ground)), lip_col, 6)


def steel_spoon(c, x, y, s=1., rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot)
    box(c, -6 * s, 0, 12 * s, 120 * s, "aab1ba", 5 * s)
    oval(c, 0, -10 * s, 20 * s, 28 * s, "c3c9d1"); oval(c, -4 * s, -14 * s, 7 * s, 11 * s, "eef1f4")
    c.restore()


def bowl(c, x, y, s=1., col="f3f0ea"):
    poly(c, ((x - 80 * s, y - 40 * s), (x + 80 * s, y - 40 * s), (x + 55 * s, y), (x - 55 * s, y)), col)
    oval(c, x, y - 40 * s, 80 * s, 14 * s, I_hex_dark(col))
    line(c, ((x - 70 * s, y - 28 * s), (x + 70 * s, y - 28 * s)), "6f9fcf", 4 * s)


def I_hex_dark(col, t=.12):
    return "".join(f"{round(v * 255):02x}" for v in I.dark(I.C(col), t))


def milk_carton(c, x, y, s=1., tilt=0.):
    """Carton with its spout at (x, y) after tilting; returns spout point."""
    c.save(); c.translate(x, y); c.rotate(tilt)
    box(c, -36 * s, -10 * s, 72 * s, 130 * s, "f6f7fb", 4 * s)
    poly(c, ((-36 * s, -10 * s), (36 * s, -10 * s), (0, -40 * s)), "e9ecf3")
    box(c, -36 * s, 40 * s, 72 * s, 40 * s, "4f8fd0", 2 * s); label(c, "MILK", 0, 60 * s, 20 * s, "ffffff")
    c.restore()


def cookie_plate(c, x, y, s=1., n=5):
    oval(c, x, y, 70 * s, 14 * s, "f3f0ea"); oval(c, x, y - 2 * s, 58 * s, 10 * s, "e3ddd2")
    for j in range(n):
        cx = x - 40 * s + j * 20 * s
        cy = y - 10 * s - (12 * s if j in (1, 3) else 0)
        oval(c, cx, cy, 17 * s, 9 * s, "c98a46"); oval(c, cx - 4 * s, cy - 2 * s, 3 * s, 2 * s, "5a3322")


