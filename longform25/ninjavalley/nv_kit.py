"""Shared shot helpers for ninjavalley painters (pattern: heavyhouse hh_kit).
Ctx (k.u/k.p shot time, k.lu/k.lp line time), act() = cast.draw + blink + mouth + rigs, walking that travels,
parallax layers for the valley (far / mid / near planes move at different rates with the camera), screen-space
petals + god rays, Ben's look per story point (stage / outfit / beard / mane)."""
import math
import random
from functools import lru_cache

import cairo
import numpy as np
from PIL import ImageFilter

from filmkit.core import FPS, speaking
import filmkit.core as CORE

import cast as CA
import sets as S
import ifnlib as I
import acting as A
import emotion as E
import camera as CM
import motionqa as MQ                                # seat()/prop() are no-ops unless QA is recording
import nv_moves as MV
from sets_kit import box, oval, poly, line, label, halo, gradient   # noqa: F401

H = CA.height
PPM = CA.PPM


class Ctx:
    """k.u/k.p shot-local time/progress; k.lu/k.lp line-local. When all cuts of a line share one action, u/p follow
    the line so a split shot never replays."""
    def __init__(self, c, shot, u, t, rigs, cuts=None):
        self.c, self.shot, self.u, self.t, self.rigs = c, shot, u, t, rigs
        self.p = u / max(shot.duration, 1e-3)
        self.dur = shot.duration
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
        self.near = None                              # parallax near-plane painter (call k.fg() after the cast)

    def fg(self):
        if self.near:
            self.near()
            self.near = None


def ease(x):
    x = I.clamp(x)
    return x * x * (3 - 2 * x)


def eout(x):
    x = I.clamp(x)
    return 1 - (1 - x) ** 3


def seg(p, a, b):
    return I.clamp((p - a) / max(b - a, 1e-6))


def lerp(a, b, k):
    return a + (b - a) * k


SPEAKS_AS = {"ANCHOR": "NEWS"}                     # cast member → line speaker id (news lines are spoken by the anchor)


def mouth_of(k, who):
    sh = k.shot
    if sh.dialogue and sh.line["who"] == SPEAKS_AS.get(who, who):
        return speaking(sh, k.t)
    return None


def finish(k, who, pose, seed=None):
    p = dict(pose)
    if p.pop("noblink", False):
        p["blink"] = p.get("blink", 0)
    else:
        p["blink"] = max(p.get("blink", 0), E.blink_track(k.t, seed if seed is not None else len(who) * 7))
    m = mouth_of(k, who)
    if m is not None:
        p["mouth"] = m
    elif k.shot.dialogue and "mouth" not in pose:
        p["mouth"] = 0
    return p


def act(k, who, x, floor, pose, scale=1., key=None, **kw):
    """Draw `who` (cast.draw kwargs: stage, outfit, view, bracelet_on, ch) and store the rig."""
    rig = CA.draw(k.c, who, x, floor, finish(k, who, pose), k.t, scale, **kw)
    k.rigs[key or SPEAKS_AS.get(who, who)] = rig
    return rig


def extra(k, i, x, floor, pose, scale=1., h_m=1.72):
    ch = CA.extra(i)
    p = dict(pose)
    p["blink"] = max(p.get("blink", 0), E.blink_track(k.t, i * 5 + int(x) % 7))
    rig = I.draw_char(k.c, ch, x, floor, CA.M(h_m) * scale, p, k.t)
    return rig


def blinker(k, ch, x, floor, pose, h_m=1.72, scale=1.):
    """A one-off named character (I.Ch) with blinking, like extra()."""
    p = dict(pose)
    p["blink"] = max(p.get("blink", 0), E.blink_track(k.t, int(x) % 11))
    return I.draw_char(k.c, ch, x, floor, CA.M(h_m) * scale, p, k.t)


# ------------------------------------------------------------------ Ben's look by story point
BEN = {   # name: (stage, outfit, beard, mane)
    "hook": (5, "robe", .55, .55),        # c01 / c04 morning: year 1000, robe, knee-long beard
    "day0": (1, "hoodie", 0., 0.),
    "y1": (1, "robe", 0., 0.), "y10": (2, "robe", 0., 0.), "y50": (3, "robe", 0., .06),
    "y200": (4, "robe", 0., .10), "y300": (4, "robe", 0., .12), "y500": (5, "robe", 0., .14),
    "y900": (5, "robe", 0., .16), "y1000": (5, "robe", .55, .55),
    "strong": (5, "hoodie", 0., 0.),      # c04+ home/school: new bigger blue hoodie
    "strong_robe": (5, "robe", 0., 0.),
    "warrior": (5, "robe", .55, .55),      # after the 2nd trip (c06_n5 on): 2,000 years, nobody cut his hair
    "warrior_home": (5, "hoodie", .55, .55),   # same, at home in the blue hoodie (c06_n8 … c07 until "Take them back")
    "normal": (1, "hoodie", 0., 0.),       # c07 after "Take them back" and c08
}


def ben(k, look, x, floor, pose, scale=1., key="BEN", **kw):
    st, outfit, beard, mane = BEN[look]
    p = dict(pose)
    p.setdefault("beard", beard)
    p.setdefault("mane", mane)
    kw.setdefault("stage", st)
    kw.setdefault("outfit", outfit)
    if look in NO_BRACELET:
        kw.setdefault("bracelet_on", False)
    return act(k, "BEN", x, floor, p, scale, key=key, **kw)


NO_BRACELET = {"warrior", "warrior_home", "normal"}     # the red string snapped on the mountain (c06)


def hb(look, scale=1.):
    return H("BEN", BEN[look][0], scale)


# ------------------------------------------------------------------ common poses
def idle(k, d, emo="neutral", **over):
    s = math.sin(k.t * 1.7 + d)
    base = A.merge(A.offer(d), emo=emo, reach={}, mouth=0, lean=.012 * s * d)
    base["bob"] = -1.5 * abs(math.sin(k.t * 1.1))
    return A.merge(base, **over)


def talk(k, d, emo="smile", energy=.5, **over):
    return A.merge(A.talk(k.t, d, energy), emo=emo, **over)


def walking(k, d, speed=.9, emo="neutral", run=False, **over):
    pose = (I.run if run else I.walk)(k.t, speed, facing=d)
    return A.merge(pose, emo=emo, **over)


def wdx(k, h, speed=.9, d=1, run=False, t0=None):
    """Foot-locked distance walked since the shot started (or since t0 seconds of shot time)."""
    g = I.run if run else I.walk
    u0 = k.u if t0 is None else k.u - t0
    if u0 <= 0:
        return 0.
    return h * (g(k.t, speed, facing=d)["travel"] - g(k.t - u0, speed, facing=d)["travel"])


def hand_pt(rig, lab):
    return rig["hands"][lab]


# ------------------------------------------------------------------ camera of this frame (for parallax / overlays)
def camera(k):
    return CORE._shot_camera(k.shot, round(k.t * FPS))


def camera0(shot):
    return CORE._shot_camera(shot, shot.start)


# ------------------------------------------------------------------ parallax layers
def _premul(im):
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    al = a[:, :, 3:4] / 255.
    rgb = a[:, :, :3] * al
    out = np.concatenate([rgb[:, :, 2:3], rgb[:, :, 1:2], rgb[:, :, 0:1], a[:, :, 3:4]], axis=2).astype(np.uint8)
    h, w = out.shape[:2]
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    buf = np.ndarray((h, sf.get_stride() // 4, 4), np.uint8, sf.get_data())
    buf[:, :w] = out
    sf.mark_dirty()
    return sf


@lru_cache(maxsize=12)
def layer_surface(stage, which, blur):
    im = S.layers(stage)[which]
    if blur > .3:
        if which == "far":
            im = im.filter(ImageFilter.GaussianBlur(blur))
        else:                                          # blur RGBA without dark fringes: premultiply first
            im = im.convert("RGBa").filter(ImageFilter.GaussianBlur(blur)).convert("RGBA")
    return _premul(im)


def _paint_layer(c, sf, dx, sc, cx, cy):
    c.save()
    c.translate(cx, cy); c.scale(sc, sc); c.translate(-cx + dx, -cy)
    c.set_source_surface(sf, 0, 0)
    c.get_source().set_extend(cairo.EXTEND_PAD)
    c.paint()
    c.restore()


def parallax(k, stage=None, far=.35, near=1.5, blur=None, mid=True):
    """Paint far + mid planes now (people stand on mid), keep the near plane for k.fg() after the cast.
    far/near = how fast each plane moves with the camera (mid = 1 = the world the actors stand in).
    The planes also scale with the push-in at their own rate, so a push-in opens depth."""
    stage = stage or k.shot.stage
    cam, cam0 = camera(k), camera0(k.shot)
    dx = cam["cx"] - cam0["cx"]
    zr = cam["z"] / cam0["z"]
    b = CM.depth_blur(k.shot.size) / cam["z"] if blur is None else blur
    cx, cy = cam["cx"], cam["cy"]
    sf_far = layer_surface(stage, "far", round(b * 1.5 * 2) / 2)
    _paint_layer(k.c, sf_far, dx * (1 - far), zr ** (far - 1), cx, cy)
    if mid:
        _paint_layer(k.c, layer_surface(stage, "mid", round(b * 2) / 2), 0, 1, cx, cy)
    sf_near = layer_surface(stage, "near", round((b * 2 + 1.5) * 2) / 2)
    k.near = lambda: _paint_layer(k.c, sf_near, -dx * (near - 1), zr ** (near - 1), cx, cy)


# ------------------------------------------------------------------ valley atmosphere (screen space, overlay)
PETAL_COLS = ((1, .80, .87), (.99, .70, .80), (1, .90, .93), (.97, .62, .74))


def _petal(c, x, y, s, ang, col, a):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.new_path(); c.move_to(0, -s)
    c.curve_to(s * .9, -s * .5, s * .7, s * .6, 0, s)
    c.curve_to(-s * .7, s * .6, -s * .9, -s * .5, 0, -s)
    c.set_source_rgba(*col, a); c.fill()
    c.restore()


def petals_screen(c, t, cam, n=46, wind=1., seed=3, alpha=1., night=False):
    """Falling cherry petals in 3 depth bands, wrapping around the screen; they move against the camera
    (parallax: near petals big, fast, blurred-looking soft alpha)."""
    rnd = random.Random(seed)
    W_, H_ = 1920, 1080
    for i in range(n):
        dep = (.45, .8, 1.35)[i % 3]
        x0, y0 = rnd.uniform(0, W_ + 300), rnd.uniform(0, H_ + 200)
        vx, vy = (40 + rnd.uniform(0, 60)) * wind * dep, (55 + rnd.uniform(0, 45)) * dep
        ph = rnd.uniform(0, 6.3)
        x = (x0 + vx * t + 28 * dep * math.sin(t * 1.3 + ph) - cam["cx"] * cam["z"] * dep * .5) % (W_ + 300) - 150
        y = (y0 + vy * t - cam["cy"] * cam["z"] * dep * .2) % (H_ + 200) - 100
        s = (5 + 4 * rnd.random()) * dep * (cam["z"] ** .3)
        col = PETAL_COLS[i % 4]
        if night:
            col = (col[0] * .9, col[1] * .75, col[2] * 1.0)
        _petal(c, x, y, s, t * (1.2 + rnd.random()) + ph, col, alpha * (.95 if dep < 1.3 else .7))


def god_rays(c, t, x=1500, y=-80, n=6, col=(1, .94, .78), a=.10, spread=.9, base=1.95):
    """Soft warm light shafts from a point above the frame, slowly breathing."""
    c.save()
    for j in range(n):
        ang = base + spread * (j / max(n - 1, 1) - .5) + .02 * math.sin(t * .4 + j)
        w = .045 + .03 * math.sin(j * 2.1)
        L = 1700
        g = cairo.LinearGradient(x, y, x + math.cos(ang) * L, y + math.sin(ang) * L)
        al = a * (.65 + .35 * math.sin(t * .7 + j * 1.7))
        g.add_color_stop_rgba(0, *col, al); g.add_color_stop_rgba(1, *col, 0)
        c.new_path(); c.move_to(x, y)
        c.line_to(x + math.cos(ang - w) * L, y + math.sin(ang - w) * L)
        c.line_to(x + math.cos(ang + w) * L, y + math.sin(ang + w) * L)
        c.close_path(); c.set_source(g); c.fill()
    c.restore()


def sparkle_motes(c, t, n=24, seed=5, box_=(0, 0, 1920, 1080), col=(1, .97, .85), a=.8):
    rnd = random.Random(seed)
    x0, y0, w, h = box_
    for i in range(n):
        x = x0 + (rnd.uniform(0, w) + 12 * math.sin(t * .6 + i)) % w
        y = y0 + (rnd.uniform(0, h) - 14 * t * rnd.uniform(.3, 1)) % h
        r = rnd.uniform(1.5, 3.5)
        al = a * (.4 + .6 * abs(math.sin(t * 1.5 + i * 1.3)))
        c.set_source_rgba(*col, al); c.arc(x, y, r, 0, math.tau); c.fill()


def snow_screen(c, t, cam, n=70, seed=9, alpha=.9):
    rnd = random.Random(seed)
    for i in range(n):
        dep = (.5, .9, 1.4)[i % 3]
        x0, y0 = rnd.uniform(0, 2100), rnd.uniform(0, 1200)
        x = (x0 + 18 * dep * t + 14 * math.sin(t + i) - cam["cx"] * cam["z"] * dep * .4) % 2100 - 90
        y = (y0 + 70 * dep * t) % 1200 - 60
        c.set_source_rgba(1, 1, 1, alpha * (.6 + .3 * dep / 1.4))
        c.arc(x, y, 1.6 * dep + 1, 0, math.tau); c.fill()


# ------------------------------------------------------------------ world petals (falling in the world, e.g. from the beard)
def world_petals(c, t, x0, y0, x1, y1, n=8, seed=1, size=9, fall=60):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1) + 20 * math.sin(t * 1.4 + i)
        span = y1 - y0
        y = y0 + (rnd.uniform(0, span) + fall * t) % span
        _petal(c, x, y, size * rnd.uniform(.7, 1.2), t * 2 + i, PETAL_COLS[i % 4], .95)


def tint(c, rgb, a):
    c.save(); c.set_source_rgba(*rgb, a); c.paint(); c.restore()


def warm_flashback(c, a=.28):
    c.save(); c.set_source_rgba(.62, .46, .26, a); c.paint()
    g = cairo.RadialGradient(960, 540, 300, 960, 540, 1100)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .25, .15, .05, .5)
    c.set_source(g); c.paint(); c.restore()


def cold_flashfwd(c, t):
    c.save(); c.set_source_rgba(.10, .16, .30, .22 + .03 * math.sin(t * 31)); c.paint()
    g = cairo.RadialGradient(960, 540, 260, 960, 540, 1000)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .55)
    c.set_source(g); c.paint(); c.restore()


def B(stage, x, y, z, act, size="full", dlg=False):
    """Beat tuple for CUTS."""
    return stage, (x, y, z), size, act, dlg


def walk_to(k, h, x_end, d, speed=.9, t_stop=None, run=False):
    """Walker that ARRIVES at x_end at shot time t_stop (default: shot end), foot-locked (travel-driven).
    Returns (x, walking) — walking False once arrived (switch to a standing pose)."""
    g = I.run if run else I.walk
    ts = k.t - k.u
    t_stop = k.dur if t_stop is None else t_stop
    tr = lambda tt: g(tt, speed, facing=d)["travel"]
    total = h * (tr(ts + t_stop) - tr(ts))
    now = h * (tr(ts + min(k.u, t_stop)) - tr(ts))
    return x_end - d * abs(total - now), k.u < t_stop


def walk_from(k, h, x0, d, speed=.9, t0=0., run=False, t1=None):
    """Walker that starts at x0 at shot time t0 and walks until shot time t1 (then stands)."""
    if k.u <= t0:
        return x0
    g = I.run if run else I.walk
    ts = k.t - k.u
    u1 = k.u if t1 is None else min(k.u, t1)
    tr = lambda tt: g(tt, speed, facing=d)["travel"]
    return x0 + d * abs(h * (tr(ts + u1) - tr(ts + t0)))


def chopsticks(c, hand, tip, w=5):
    """Two thin chopsticks from the hand to the tip point (slightly apart)."""
    hx, hy = hand
    tx, ty = tip
    nx, ny = -(ty - hy), (tx - hx)
    L = math.hypot(nx, ny) or 1
    nx, ny = nx / L, ny / L
    for s_ in (-1, 1):
        c.new_path(); c.move_to(hx + nx * 5 * s_, hy + ny * 5 * s_); c.line_to(tx + nx * 1.5 * s_, ty + ny * 1.5 * s_)
        c.set_source_rgb(*I.C("b07a48")); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def flake(c, x, y, s, ang, col="e8b24a"):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(1, .62)
    c.new_path(); c.arc(0, 0, s, 0, math.tau)
    c.set_source_rgb(*I.C(col)); c.fill_preserve()
    c.set_source_rgb(*I.C("b07a2a")); c.set_line_width(1.6); c.stroke()
    c.restore()


def bowl(c, x, y, s=1., col="f3f0ea", rim="6f9fcf"):
    poly(c, ((x - 80 * s, y - 44 * s), (x + 80 * s, y - 44 * s), (x + 52 * s, y), (x - 52 * s, y)), col)
    oval(c, x, y - 44 * s, 80 * s, 13 * s, "d9d3c8")
    line(c, ((x - 72 * s, y - 30 * s), (x + 72 * s, y - 30 * s)), rim, 4 * s)


def cereal_box(c, x, y, s=1., ang=0.):
    """Box with its bottom centre at (x, y) (before rotation about that point)."""
    c.save(); c.translate(x, y); c.rotate(ang)
    box(c, -55 * s, -170 * s, 110 * s, 170 * s, "e45a3c", 6 * s)
    box(c, -45 * s, -150 * s, 90 * s, 40 * s, "ffd25a", 4 * s)
    label(c, "OATY", 0, -128 * s, 22 * s, "8a2a1a")
    oval(c, 0, -70 * s, 28 * s, 22 * s, "ffe9b0")
    c.restore()


def mug(c, x, y, s=1., col="d9c7e8"):
    box(c, x - 26 * s, y - 56 * s, 52 * s, 56 * s, col, 8 * s)
    c.new_path(); c.arc(x + 30 * s, y - 30 * s, 15 * s, -1.3, 1.3)
    c.set_source_rgb(*I.C(col)); c.set_line_width(7 * s); c.stroke()


@lru_cache(maxsize=6)
def _set_surface(stage):
    return _premul(S.bake(stage))


def set_picture(c, stage, x, y, w, h, src=(0, 0, 2400, 1350)):
    """Paint part `src` (x, y, w, h in set px) of a set image into the box (x, y, w, h) — TV screens, portals."""
    sx, sy, sw, sh = src
    c.save(); c.rectangle(x, y, w, h); c.clip()
    c.translate(x, y); c.scale(w / sw, h / sh); c.translate(-sx, -sy)
    c.set_source_surface(_set_surface(stage), 0, 0); c.paint()
    c.restore()


def tv_bezel(c, x, y, w, h, live=True, lower="", sub="", t=0.):
    """TV frame around a picture area + LIVE badge + news lower third (all text in the world)."""
    c.save()
    c.new_path(); c.rectangle(x - 40, y - 40, w + 80, h + 80); c.rectangle(x, y, w, h)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(*I.C("1d1f26")); c.fill()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.rectangle(x - 40, y - 40, w + 80, h + 80); c.set_source_rgb(*I.C("3a3d48")); c.set_line_width(6); c.stroke()
    if live:
        box(c, x + 40, y + 36, 150, 58, "e0283c", 8)
        oval(c, x + 70, y + 65, 10 * (1 if int(t * 2) % 2 else .6), 10 * (1 if int(t * 2) % 2 else .6), "ffffff")
        label(c, "LIVE", x + 128, y + 66, 34, "ffffff")
    if lower:
        box(c, x + 30, y + h - 190, w - 60, 92, "ffffff", 6)
        box(c, x + 30, y + h - 190, 26, 92, "e0283c", 3)
        label(c, lower, x + w / 2, y + h - 143, 50, "1d1f26")
        if sub:
            box(c, x + 30, y + h - 98, w - 60, 54, "1d2a4a", 4)
            label(c, sub, x + w / 2, y + h - 70, 30, "ffffff")
    c.restore()


def garden_scale(look, y):
    """v3 E7: one depth scale for the back garden near the gate (horizon 498): 250 px tall at the gate threshold
    (base 975) so everyone fits the 285 px opening; returns the draw scale for Ben's `look` (or a cast name)."""
    hpx = 250 * (y - 498) / (975 - 498)
    return hpx / (hb(look) if look in BEN else H(look))


def gate_occlude(k, leaf_angle=None):
    """v3 E7: someone is BEHIND the garden gate plane (feet y < base): redraw the hedge + posts around the opening
    over him from the baked set (he is seen only through the opening); optionally the leaf again."""
    import nv_sets as NS
    G = NS.GG()
    G.occlude(k.c, lambda cc: set_picture(cc, k.shot.stage, 0, 0, 2400, 1350))
    if leaf_angle is not None:
        G.leaf(k.c, leaf_angle, "8a6a55", line_col="5e4a40", snow="f4f7ff")
    return G


def dry(k, fn, *args, **kw):
    """v3 E4: run a drawing call (act/ben/warrior …) on a 1×1 scratch surface with QA recording off and return its
    rig — used to read where a hand REALLY lands before drawing the prop it must touch."""
    import motionqa as MQ_
    c0, rigs0, rec0 = k.c, dict(k.rigs), MQ_._rec
    k.c, MQ_._rec = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 1, 1)), None
    try:
        import copy
        return fn(k, *copy.deepcopy(args), **copy.deepcopy(kw))   # the rig may edit nested pose dicts in place
    finally:
        k.c, k.rigs, MQ_._rec = c0, rigs0, rec0


def play_move(k, m, look=None, drop_under=False, over=True, pose_add=None):
    """Draw an nv_moves clip into the shot: optional drop of the move's test props (the set has the real ones),
    Ben's beard/mane from the story look, rigs into k.rigs."""
    m = dict(m)
    if drop_under:
        m["under"] = []
    if not over:
        m["over"] = []
    if look or pose_add:
        cast = []
        for e in m["cast"]:
            e = dict(e)
            if e["who"] == "BEN":
                p = dict(e["pose"])
                if look:
                    _, _, beard, mane = BEN[look]
                    p.setdefault("beard", beard); p.setdefault("mane", mane)
                if pose_add:
                    p.update(pose_add)
                e["pose"] = p
                if look in NO_BRACELET:
                    e["bracelet_on"] = False
            cast.append(e)
        m["cast"] = cast
    MV.play(k.c, m, k.rigs, k.t)
    return m


def cover_with_set(c, stage, x0, y0, x1, y1, alpha=.92, layer="mid"):
    """Redraw part of the set over the cast (a body sinking into the pool shows only above the water)."""
    sf = _set_surface(stage) if layer == "comp" else layer_surface(stage, layer, 0)
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    c.set_source_surface(sf, 0, 0); c.paint_with_alpha(alpha)
    c.restore()


INSERTS = set()                                     # actions drawn full-frame (no core drift; slow push only)


def insert(fn):
    INSERTS.add(fn.__name__)
    return fn


class no_rec:
    """`with KT.no_rec():` draw people that motion QA must not see (photos, thumbnails, fading cross-fade copies)."""
    def __enter__(self):
        self.saved, MQ._rec = MQ._rec, None

    def __exit__(self, *a):
        MQ._rec = self.saved


# ------------------------------------------------------------------ v2 C3 action grammar (nv_action has the data)
import nv_action as AX                                # noqa: E402

FX = {"pt": None, "frame": None}                      # impact world point of the current frame (painter → overlay)


def hit_u(k, i=0):
    """shot time (s) of hit i of this action (nv_action.HITS)."""
    return AX.hits(k.a, k.dur)[i][0]


def mt(k, u=None):
    """move time with the action's slow-motion window applied (nv_action.SLOWMO)."""
    return AX.slowmo(k.a, k.u if u is None else u, k.dur)


def _burst(c, x, y, h, age, kind, power, seed):
    if kind == "none" or age < 0 or age > .9:
        return
    rnd = random.Random(seed)
    fade = (1 - age / .9) ** 1.3
    n = int(14 + 16 * power)
    for j in range(n):
        a = rnd.uniform(0, math.tau) if kind != "spray" else rnd.uniform(math.pi * 1.05, math.pi * 1.95)
        sp = rnd.uniform(.35, 1.0) * (.55 + .6 * power) * h
        dist = sp * (1 - math.exp(-age * 5)) * .9
        px, py = x + math.cos(a) * dist, y + math.sin(a) * dist * (.55 if kind == "dust" else 1)
        if kind in ("spray", "snow", "petal"):
            py += .9 * h * age * age                                  # gravity
        if kind == "petal":
            _petal(c, px, py, .016 * h, a + age * 6, PETAL_COLS[j % 4], fade)
        elif kind == "dust":
            r = (.025 + .06 * age) * h * rnd.uniform(.7, 1.3)
            c.new_path(); c.arc(px, py - .02 * h, r, 0, math.tau)
            c.set_source_rgba(.93, .86, .74, .55 * fade); c.fill()
        elif kind == "spray":
            c.new_path(); c.arc(px, py, .010 * h * rnd.uniform(.6, 1.4), 0, math.tau)
            c.set_source_rgba(.92, .97, 1, .9 * fade); c.fill()
        elif kind == "snow":
            c.new_path(); c.arc(px, py, .012 * h * rnd.uniform(.5, 1.5), 0, math.tau)
            c.set_source_rgba(1, 1, 1, .95 * fade); c.fill()
        elif kind == "spark":
            l = .06 * h * fade
            c.new_path(); c.move_to(px, py); c.line_to(px - math.cos(a) * l, py - math.sin(a) * l)
            c.set_source_rgba(1, .93, .62, fade); c.set_line_width(.007 * h); c.stroke()
    if age < .35:                                                     # shock ring
        k_ = age / .35
        c.new_path(); I.ell(c, x, y, (.12 + .55 * k_) * h * (.6 + .5 * power), (.05 + .22 * k_) * h * (.6 + .5 * power))
        c.set_source_rgba(1, 1, 1, .7 * (1 - k_)); c.set_line_width(.012 * h * (1 - k_) + 1); c.stroke()


def impact(k, x, y, h, i=None, kind=None):
    """World-space impact effects at (x, y) for this action's hits (all of them, or hit i): burst + shock ring;
    records the point so the overlay aims the speed lines at it. Call it every frame after the cast."""
    for j, (uh, pw, kd) in enumerate(AX.hits(k.a, k.dur)):
        if i is not None and j != i:
            continue
        age = k.u - uh
        if -1 / FPS <= age < 8 / FPS:
            FX["pt"] = (x, y); FX["frame"] = round(k.t * FPS)
        _burst(k.c, x, y, h, age, kind or kd, pw, j * 13 + int(uh * 10))


def land_dust(c, x, y, h, age, s=1.):
    """two puffs that roll out sideways from the feet on landing (age = s since touch-down)"""
    if not 0 <= age < .7:
        return
    f = 1 - age / .7
    for sd in (-1, 1):
        for j in range(4):
            px = x + sd * (.06 + .28 * (1 - math.exp(-age * 6)) * (1 + .25 * j)) * h * s
            r = (.025 + .03 * j * .4 + .05 * age) * h * s
            c.new_path(); c.arc(px, y - r * .6, r, 0, math.tau)
            c.set_source_rgba(.94, .88, .78, .5 * f); c.fill()


def trail(k, make, u, n=3, dt=1 / 30, alpha=.30, look=None, min_speed=0.):
    """Speed trail: ghost copies of a move at u-dt, u-2dt … (pale, behind). make(u) → nv_moves move dict.
    Drawn BEFORE the real figure; motion QA never sees the ghosts."""
    with no_rec():
        for i in range(n, 0, -1):
            m = make(u - i * dt)
            if look:
                m = dict(m); m["cast"] = [dict(e, pose=dict(e["pose"], beard=BEN[look][2], mane=BEN[look][3]))
                                          if e["who"] == "BEN" else e for e in m["cast"]]
            m = dict(m, under=[], over=[])
            k.c.push_group()
            MV.play(k.c, m, {}, k.t)
            k.c.pop_group_to_source()
            k.c.paint_with_alpha(alpha * (1 - (i - 1) / n))


def ghost_char(k, draw_fn, n=3, alpha=.28):
    """Trail for a hand-posed character: draw_fn(i) draws the copy i frames back (no QA recording)."""
    with no_rec():
        for i in range(n, 0, -1):
            k.c.push_group()
            draw_fn(i)
            k.c.pop_group_to_source()
            k.c.paint_with_alpha(alpha * (1 - (i - 1) / n))


def fx_camera(cam, shot, u):
    """8-frame decaying shake + a small push-in at every hit of the shot's action."""
    hs = AX.hits(shot.action, shot.duration)
    if not hs:
        return cam
    cam = dict(cam)
    dx, dy = AX.shake(shot.action, u, shot.duration)
    z = cam["z"]
    for uh, pw, _ in hs:
        age = u - uh
        if age >= 0:
            z *= 1 + .045 * pw * math.exp(-age * 5) * min(1, age * FPS / 2)
    cam["z"] = z
    cam["cx"] += dx / z
    cam["cy"] += dy / z
    cam["rot"] = cam.get("rot", 0.) + .004 * dx / 16
    return cam


def fx_overlay(c, shot, u, camera):
    """1 white flash frame (+1 fading) and radial speed lines toward the impact point for 7 frames."""
    hs = AX.hits(shot.action, shot.duration)
    pt = FX["pt"]
    FX["pt"] = None
    if not hs:
        return
    for j, (uh, pw, _) in enumerate(hs):
        age = u - uh
        f = age * FPS
        if not -0.01 <= f < 7:
            continue
        sx, sy = CM.world_to_screen(camera, *pt) if pt else (960, 540)
        if pw < .5:                                    # light hits: speed lines only, no flash
            pass
        elif f < 1:
            c.set_source_rgba(1, 1, 1, .45 + .4 * pw); c.paint()
        elif f < 2:
            c.set_source_rgba(1, .98, .95, .22 * pw); c.paint()
        a = (1 - f / 7) * (.55 + .4 * pw) * (1 if pw >= .5 else .5)
        rnd = random.Random(j * 31 + 7)
        for i in range(int(34 + 30 * pw)):
            ang = rnd.uniform(0, math.tau)
            r0 = rnd.uniform(180, 330) * (1 + .1 * f)
            r1 = r0 + rnd.uniform(260, 760)
            w = rnd.uniform(2, 7) * (1 - f / 9)
            c.new_path()
            c.move_to(sx + math.cos(ang - .006) * r1, sy + math.sin(ang - .006) * r1)
            c.line_to(sx + math.cos(ang) * r0, sy + math.sin(ang) * r0)
            c.line_to(sx + math.cos(ang + .006) * r1, sy + math.sin(ang + .006) * r1)
            c.close_path()
            c.set_source_rgba(1, 1, 1, a * rnd.uniform(.5, 1)); c.fill()
            if w < 0:
                break
