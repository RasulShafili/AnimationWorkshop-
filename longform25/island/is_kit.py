"""island shot kit (isC1 2026-12-21) — patterns copied from loser lo_kit (never imported).
Shared by shots_c01 … shots_c08 (C2 imports it; changes to it are C1's — C2 logs requests in NOTES).

Ctx (k.u/k.p shot time, k.lu/k.lp line time, k.su slow-motion time); act() = is_cast draw + blink + mouth + rigs
(+ genius mode); mv() = an is_moves move with blink/mouth; walkers that travel (foot-locked, walk_to/walk_from);
sitters on plate seats (sit_plate, hips ON the seat, seat registered for motion QA); island kids (extras X0…X11,
anime look) in crowds; night/dusk/storm/red grade on what a painter draws; the plate's near layer over the cast;
ACTION GRAMMAR (is_action: anticipation → strike → impact flash + burst + shake → hold); anime IMPACT FRAMES
(impact(k, fn) — 2 frames: black world + white burst, then red world, the character white with ink lines);
screen-space speed lines (speed(k, x, y, a)); in-world text.
Stage units: world 2400×1350 px; zoom .8 = whole world; sc_at(stage, y) = draw scale of a person standing at depth y."""
import math
import random
from functools import lru_cache

import cairo
import numpy as np

from filmkit.core import FPS, speaking

import cast as CA
import sets as S
import is_sets as IS
import is_cast as K
import is_moves as M
import is_fx as F
import is_action as AX
import ifnlib as I
import emotion as E
import camera as CM
import motionqa as MQ
from is_sets import box, oval, poly, line, label, halo, grad as gradient, rect   # noqa: F401

H = CA.height
PPM = CA.PPM
HREF = IS.HREF                       # Ben-at-1.71 m reference height of the set depth lines (430 px at F = 1120)
ease, clamp = I.ease, I.clamp
TAU = math.tau


class Ctx:
    """k.u/k.p shot-local time/progress; k.lu/k.lp line-local. When all cuts of a line share one action, u/p follow
    the line so a split shot never replays. k.su = slow-motion remapped shot time (is_action.SLOWMO)."""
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
        self.su = AX.slowmo(self.a, self.u, self.dur)
        self.near = None
        self.post = []                                # FX drawn after the grade (glows stay bright)

    def fg(self):
        if self.near:
            self.near()
            self.near = None


def seg(p, a, b):
    return I.clamp((p - a) / max(b - a, 1e-6))


def lerp(a, b, k):
    if isinstance(a, (tuple, list)):
        return tuple(x + (y - x) * k for x, y in zip(a, b))
    return a + (b - a) * k


def eout(x):
    x = I.clamp(x)
    return 1 - (1 - x) ** 3


def B(stage, x, y, z, act, size="full", dlg=False):
    """Beat tuple for CUTS. z = camera zoom (.8 = the whole 2400×1350 world)."""
    return stage, (x, y, z), size, act, dlg


def cue(k, word, fb=.5, n=0):
    """line-local time (s) of the n-th occurrence of `word` in the shot's line (fallback = fraction fb of the line)."""
    ln = k.shot.line
    hits = [w0 for w0, _, w in ln["words"] if w.lower().strip(".,!?…-") == word]
    if len(hits) > n:
        return hits[n] - ln["t0"]
    return fb * (ln["t1"] - ln["t0"])


def since(k, word, fb=.5, n=0):
    """seconds since the word was spoken (negative before it)."""
    return k.lu - cue(k, word, fb, n)


# ------------------------------------------------------------------ people
SPEAKS_AS = dict(CA.SPEAKS_AS)


def mouth_of(k, who):
    sh = k.shot
    spk = SPEAKS_AS.get(who, who)
    if sh.dialogue and sh.line["who"] == spk:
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
    elif k.shot.line["who"] == SPEAKS_AS.get(who, who) and k.shot.dialogue is False and "mouth" not in pose:
        p["mouth"] = 0
    elif k.shot.dialogue and "mouth" not in pose:
        p["mouth"] = 0
    return p


def _store(k, who, rig, key=None):
    if rig is not None and not who.startswith("X"):
        k.rigs[key or SPEAKS_AS.get(who, who)] = rig


def with_genius(c, rig_fn, t, g):
    """draw a character between the back and front parts of Ben's genius mode (g 0..1). rig_fn() draws + returns rig."""
    if g <= 0:
        return rig_fn()
    c.push_group()
    r = rig_fn()
    char = c.pop_group()
    K.genius_mode(c, r["head"], t, g, layer="back")
    c.set_source(char); c.paint()
    K.genius_mode(c, r["head"], t, g, layer="front")
    return r


def act(k, who, x, floor, pose, scale=1., key=None, genius=0., view="front", **kw):
    """Draw `who` (is_cast) with blink + mouth; stores the rig under the line's speaker id (bubbles find the mouth)."""
    p = finish(k, who, pose)
    if genius:
        p["genius"] = genius
    r = with_genius(k.c, lambda: CA.draw(k.c, who, x, floor, p, k.t, scale, view, **kw), k.t, genius)
    _store(k, who, r, key)
    return r


def mv(k, name, who, x, floor, d=1, scale=1., t=None, over=None, genius=None, travel=False, props=True, key=None,
       **kw):
    """is_moves move `name` (props, seats and genius FX included) with blink + mouth. travel=False by default: the
    caller places walkers (walk_to / walk_from)."""
    tt = k.t if t is None else t
    p = M.pose(name, tt, d, who, **kw)
    if over:
        p.update(over)
    p = finish(k, who, p)
    r = M.draw(k.c, name, who, x, floor, tt, d, scale, props=props, p=p, travel=travel, genius=genius)
    _store(k, who, r, key)
    return r


def _travel(who, t, d, speed=1., run=False):
    g = M.run if run else M.walk
    return g(t, d, who, speed)["travel"]


def walk_to(k, who, scale, x_end, d, t_stop=None, speed=1., run=False):
    """walker that ARRIVES at x_end at shot time t_stop (default: shot end), foot-locked. Returns (x, moving)."""
    h = H(who, scale)
    ts = k.t - k.u
    t_stop = k.dur if t_stop is None else t_stop
    total = abs(h * (_travel(who, ts + t_stop, d, speed, run) - _travel(who, ts, d, speed, run)))
    now = abs(h * (_travel(who, ts + min(k.u, t_stop), d, speed, run) - _travel(who, ts, d, speed, run)))
    return x_end - d * (total - now), k.u < t_stop


def walk_from(k, who, scale, x0, d, t0=0., t1=None, speed=1., run=False):
    """walker that starts at x0 at shot time t0 and walks until t1 (then stands). Returns (x, moving)."""
    if k.u <= t0:
        return x0, False
    h = H(who, scale)
    ts = k.t - k.u
    u1 = k.u if t1 is None else min(k.u, t1)
    dx = abs(h * (_travel(who, ts + u1, d, speed, run) - _travel(who, ts + t0, d, speed, run)))
    return x0 + d * dx, (t1 is None or k.u < t1)


def walker(k, who, x, floor, d, moving, scale=1., run=False, speed=1., emo="neutral", **kw):
    if moving:
        return mv(k, "run" if run else "walk", who, x, floor, d, scale, speed=speed, emo=emo, **kw)
    return mv(k, "idle", who, x, floor, d, scale, emo=emo, **kw)


def hs(stage, y):
    """Ben-1.71 reference height (px) at floor depth y on a stage (is_sets depth line)."""
    return IS.hs_at(stage, y)


def sc_at(stage, y):
    """draw scale for any cast member standing at floor depth y (true metres: Ben 1.40 m, Park 1.78 m …)."""
    return hs(stage, y) / HREF


def hp(who, stage, y):
    return CA.height(who) * sc_at(stage, y)


def extra(k, i, x, floor, pose, scale=1., view="front"):
    """island kid i (X0…X11, anime look, neutral clothes) at true height."""
    who = CA.extra(i)
    p = dict(pose)
    p["blink"] = max(p.get("blink", 0), E.blink_track(k.t, i * 5 + int(x) % 7))
    p.setdefault("mouth", 0)
    return CA.draw(k.c, who, x, floor, p, k.t, scale, view)


def kid_pose(k, j, d, mood="idle", amt=1.):
    """pose for crowd kid j: idle | cheer | clap | scared | point | look (turn to d)."""
    who = CA.extra(j)
    tt = k.t + j * .37
    if mood == "cheer":
        a, b = M.lead(d)
        up = .5 + .5 * math.sin(TAU * 1.6 * tt)
        p = M._base(d, .3, emo="happy", reach={a: (d * .2, -1.02 - .05 * up), b: (-d * .14, -1.0 - .05 * (1 - up))},
                    root_y=-.015 * up, mouth=.5)
    elif mood == "clap":
        a, b = M.lead(d)
        s = abs(math.sin(TAU * 1.8 * tt))
        p = M._base(d, .35, emo="happy", reach={a: (d * (.17 + .02 * s), -.56), b: (d * (.09 - .03 * s), -.56)}, mouth=.3)
    elif mood == "scared":
        p = M.surprised(tt, d, who, amt)
        p["emo"] = "shock"
    elif mood == "point":
        p = M.point(tt, d, who, "shock", high=True)
    elif mood == "sad":
        p = M.idle(tt, d, who, "sad")
    else:
        p = M.idle(tt, d, who, "neutral" if mood == "idle" else mood)
    return p


def crowd(k, xs, floor, scale, seed=0, d=None, mood="idle", look_at=None, start=0, view="front"):
    """a row of island kids at one depth; d = facing (None = toward the frame centre); look_at = world x they turn to."""
    rnd = random.Random(seed)
    for j, x in enumerate(xs):
        i = start + j + seed
        dd = d if d is not None else (1 if x < 1200 else -1)
        if look_at is not None:
            dd = 1 if look_at > x else -1
        md = mood(j) if callable(mood) else mood
        p = kid_pose(k, i, dd, md)
        sc = scale * rnd.uniform(.97, 1.03)
        extra(k, i, x, floor + rnd.uniform(-4, 4) * scale, p, sc, view)


# ------------------------------------------------------------------ seats on plates
def _mq_seat(c, x0, x1, top):
    if hasattr(MQ, "seat"):
        MQ.seat(c, min(x0, x1), max(x0, x1), top)


def sit_plate(k, who, stage, key, d=1, over=None, emo="neutral", hands="knees", scale=None, genius=0.):
    """Seat `who` on a plate seat (MARKS seats/seat_floors): the rig's hips ON the seat top (is_moves.sit, standing
    torso), seat registered for motion QA. Feet stand on the floor line that fits the rig's own shin."""
    mk = S.marks(stage)
    sx, sy = mk["seats"][key]
    fl = mk.get("seat_floors", {}).get(key, mk["floor_y"])
    sc = scale or sc_at(stage, fl)
    h = CA.height(who) * sc
    top = M.seat_top(who)
    floor = sy + top * h                      # the rig's seat line lands exactly on the plate seat
    x = sx + d * .07 * h
    p = M.sit(k.t, d, who, emo=emo, hands=hands)
    if over:
        p.update(over)
    _mq_seat(k.c, sx - .19 * h, sx + .19 * h, sy)
    return act(k, who, x, floor, p, sc, genius=genius)


# ------------------------------------------------------------------ grades (cast drawn inside the painter)
GRADE = {"night": ("1a2250", .30), "dusk": ("3a2c5c", .12), "storm": ("34483f", .24), "red": ("8a2412", .17),
         "sunrise": ("ff9a5a", .05)}


def tod(stage):
    return IS.parse(stage)[1]


def begin_grade(k):
    g = GRADE.get(tod(k.shot.stage))
    if g:
        k.c.push_group()
    return g


def end_grade(k, g):
    if not g:
        return
    c = k.c
    col, a = g
    c.set_operator(cairo.OPERATOR_ATOP)
    c.set_source_rgba(*I.C(col), a)
    c.paint()
    c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source()
    c.paint()


# ------------------------------------------------------------------ plate layers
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


@lru_cache(maxsize=2)
def near_surface(stage):
    im = S.layers(stage)["near"]
    if im.getbbox() is None:
        return None
    return _premul(im)


@lru_cache(maxsize=2)
def plate_surface(stage):
    return _premul(S.bake(stage))


@lru_cache(maxsize=4)
def layer_surface(stage, name):
    im = S.layers(stage).get(name)
    if im is None or im.getbbox() is None:
        return None
    return _premul(im)


NO_NEAR = set()          # actions that must not get the plate's near layer (inserts, close-ups)


def near(k, stage=None):
    if k.a in NO_NEAR:
        return
    sf = near_surface(stage or k.shot.stage)
    if sf is None:
        return

    def paint():
        k.c.set_source_surface(sf, 0, 0)
        k.c.paint()
    k.near = paint


def paint_layer(c, stage, name, dx=0., dy=0., alpha=1.):
    """a plate's movable/near/mid layer drawn at an offset (blades, boats, chair … that a shot moves)."""
    sf = layer_surface(stage, name)
    if sf is None:
        return
    c.set_source_surface(sf, dx, dy)
    c.paint_with_alpha(alpha)


def cover_with_set(c, stage, x0, y0, x1, y1, alpha=1.):
    """Redraw part of the baked plate over the cast (a body behind a wall / rail / log)."""
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    c.set_source_surface(plate_surface(stage), 0, 0); c.paint_with_alpha(alpha)
    c.restore()


def set_picture(c, stage, x, y, w, h, src=(0, 0, 2400, 1350), alpha=1.):
    """Part `src` of a baked plate into the box (x, y, w, h) — flash-forward glimpses, screens, inserts."""
    sx, sy, sw, sh = src
    c.save(); c.rectangle(x, y, w, h); c.clip()
    c.translate(x, y); c.scale(w / sw, h / sh); c.translate(-sx, -sy)
    c.set_source_surface(plate_surface(stage), 0, 0); c.paint_with_alpha(alpha)
    c.restore()


def full_plate(k, stage, alpha=1.):
    """paint another plate over the whole world (cross-dissolves inside one shot)."""
    k.c.set_source_surface(plate_surface(stage), 0, 0)
    k.c.paint_with_alpha(alpha)


class no_rec:
    """`with no_rec():` draw people motion QA must not see (pictures on screens, memories, impact-frame copies)."""
    def __enter__(self):
        self.saved, MQ._rec = getattr(MQ, "_rec", None), None

    def __exit__(self, *a):
        MQ._rec = self.saved


def text(c, s, x, y, size, col="ffffff", align="c", bold=True, font="Nunito", a=1.):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(s)
    dx = {"c": -e.x_advance / 2, "l": 0, "r": -e.x_advance}[align]
    c.move_to(x + dx, y + size * .35)
    c.set_source_rgba(*I.C(col), a)
    c.show_text(s)
    return e.x_advance


def glow_text(c, s, x, y, size, col="52dcff", a=1., align="c"):
    """Ben's genius formulas as text floating in the world (cyan glow)."""
    for w_, aa in ((10, .18), (5, .35)):
        c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(size)
        e = c.text_extents(s)
        dx = {"c": -e.x_advance / 2, "l": 0, "r": -e.x_advance}[align]
        c.move_to(x + dx, y + size * .35); c.text_path(s)
        c.set_source_rgba(*I.C(col), aa * a); c.set_line_width(w_); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke()
    text(c, s, x, y, size, "e9fbff", align, True, "DejaVu Sans", a)


def glow_arc(c, pts, a=1., w=4., col="52dcff", dash=None):
    """a glowing cyan path (predicted trajectories, measuring lines)."""
    if len(pts) < 2:
        return
    for lw, aa in ((w * 4, .16), (w * 2, .3), (w, 1.)):
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.set_source_rgba(*(I.C(col) if aa < 1 else I.C("dff8ff")), aa * a)
        c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if dash and aa == 1.:
            c.set_dash(dash)
        c.stroke(); c.set_dash([])


# ------------------------------------------------------------------ action grammar (is_action) + anime FX
FXPT = {"pt": None}
SPEED = {"req": None}


def hit_u(k, i=0):
    return AX.hits(k.a, k.dur)[i][0]


def hit_age(k, i=0):
    hs_ = AX.hits(k.a, k.dur)
    return k.u - hs_[i][0] if len(hs_) > i else -1.


def burst(k, x, y, h, i=None, kind=None):
    """world-space burst + shock ring for this action's hits; records the point for the overlay speed lines."""
    for j, (uh, pw, kd) in enumerate(AX.hits(k.a, k.dur)):
        if i is not None and j != i:
            continue
        age = k.u - uh
        if -1 / FPS <= age < 8 / FPS:
            FXPT["pt"] = (x, y)
        _burst(k.c, x, y, h, age, kind or kd, pw, j * 13 + int(uh * 10))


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
        px, py = x + math.cos(a) * dist, y + math.sin(a) * dist * (.55 if kind in ("dust", "sand") else 1)
        if kind in ("spray", "debris", "rock", "sand"):
            py += .9 * h * age * age
        if kind in ("dust", "sand"):
            r = (.025 + .06 * age) * h * rnd.uniform(.7, 1.3)
            c.new_path(); c.arc(px, py - .02 * h, r, 0, math.tau)
            col = (.93, .86, .74) if kind == "dust" else (.96, .88, .66)
            c.set_source_rgba(*col, .55 * fade); c.fill()
        elif kind == "spray":
            c.new_path(); c.arc(px, py, .010 * h * rnd.uniform(.6, 1.4), 0, math.tau)
            c.set_source_rgba(.92, .97, 1, .9 * fade); c.fill()
        elif kind in ("debris", "rock"):
            c.save(); c.translate(px, py); c.rotate(a + age * 9)
            c.rectangle(-.02 * h, -.008 * h, .04 * h, .016 * h)
            col = (.55, .55, .6) if kind == "debris" else (.25, .18, .16)
            c.set_source_rgba(*col, fade); c.fill()
            c.restore()
        elif kind in ("spark", "fire", "glass"):
            ln = .06 * h * fade
            c.new_path(); c.move_to(px, py); c.line_to(px - math.cos(a) * ln, py - math.sin(a) * ln)
            col = {"spark": (1, .93, .62), "fire": (1, .55, .15), "glass": (.75, .95, 1)}[kind]
            c.set_source_rgba(*col, fade); c.set_line_width(.007 * h); c.stroke()
    if age < .35:
        k_ = age / .35
        c.new_path(); I.ell(c, x, y, (.12 + .55 * k_) * h * (.6 + .5 * power), (.05 + .22 * k_) * h * (.6 + .5 * power))
        c.set_source_rgba(1, 1, 1, .7 * (1 - k_)); c.set_line_width(.012 * h * (1 - k_) + 1); c.stroke()


def impact_n(k, i=0):
    """1 or 2 on the two anime impact frames of hit i (the frame of the hit and the next), else 0."""
    age = hit_age(k, i)
    if age < 0:
        return 0
    f = int(round(age * FPS))
    return 1 if f == 0 else 2 if f == 1 else 0


def impact(k, draw_fn, n, centre=None, seed=3):
    """Anime impact frame drawn in place of the painter on hit frames: n=1 black world + white burst, n=2 red world +
    pale burst; draw_fn() draws the character(s) (normal code); they come out white with ink lines (faces stay white).
    The whole frame is covered, so call it as the LAST thing in a painter and return."""
    c = k.c
    cx, cy = centre if centre else (1200, 675)
    c.save()
    c.set_source_rgb(*((8 / 255, 6 / 255, 12 / 255) if n == 1 else (214 / 255, 30 / 255, 50 / 255)))
    c.paint()
    rnd = random.Random(seed + n)
    far = 3000
    burst_col = (1, 1, 1) if n == 1 else (1, .93, .89)
    for _ in range(54):
        a = rnd.uniform(0, TAU)
        r0 = rnd.uniform(160, 260)
        wd = rnd.uniform(.004, .014)
        c.new_path()
        c.move_to(cx + math.cos(a) * r0, cy + math.sin(a) * r0)
        c.line_to(cx + math.cos(a - wd) * far, cy + math.sin(a - wd) * far)
        c.line_to(cx + math.cos(a + wd) * far, cy + math.sin(a + wd) * far)
        c.close_path(); c.set_source_rgb(*burst_col); c.fill()
    c.restore()
    c.push_group()
    draw_fn()
    pat = c.pop_group()
    sf = pat.get_surface()
    try:
        sf.flush()
        w, h = sf.get_width(), sf.get_height()
        buf = np.ndarray((h, sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :w]
        al = buf[..., 3].astype(np.float32)
        rgb = buf[..., :3].astype(np.float32)
        lum = rgb.mean(axis=2) / np.maximum(al, 1) * 255
        ink = (lum < 78) & (al > 20)
        # outline: alpha edge (1 px dilation of the silhouette) → ink
        solid = al > 110
        edge = solid & ~(np.roll(solid, 2, 0) & np.roll(solid, -2, 0) & np.roll(solid, 2, 1) & np.roll(solid, -2, 1))
        v = np.where(ink | edge, 0., 255.)
        out = (v[..., None] * (al[..., None] / 255.)).astype(np.uint8)
        buf[..., 0] = out[..., 0]; buf[..., 1] = out[..., 0]; buf[..., 2] = out[..., 0]
        sf.mark_dirty()
    except Exception:                                   # noqa: BLE001  (non-image group surface: plain silhouette)
        pass
    c.set_source(pat); c.paint()


def speed(k, x, y, a=1., safe=260.):
    """radial anime speed lines toward world point (x, y) this frame (drawn in screen space by overlay)."""
    SPEED["req"] = (x, y, a, safe)


def pulse(k, x, y, r, age, col="52dcff", dur=.6):
    """an expanding glow ring (genius 'click', thumps)."""
    if not 0 <= age < dur:
        return
    q = age / dur
    k.post.append(lambda: _ring(k.c, x, y, r * (.3 + 1.2 * eout(q)), (1 - q) ** 1.5, col))


def _ring(c, x, y, r, a, col):
    for lw, aa in ((r * .12, .2), (r * .05, .5), (r * .018, 1.)):
        c.new_path(); c.arc(x, y, r, 0, TAU)
        c.set_source_rgba(*I.C(col), aa * a); c.set_line_width(lw); c.stroke()


def fx_camera(cam, shot, u):
    """impact shake + punch zoom (is_action.HITS) and the thump bump (is_action.THUMPS)."""
    cam = dict(cam)
    hs_ = AX.hits(shot.action, shot.duration)
    if hs_:
        dx, dy = AX.shake(shot.action, u, shot.duration)
        z = cam["z"]
        for uh, pw, _ in hs_:
            age = u - uh
            if age >= 0:
                z *= 1 + .045 * pw * math.exp(-age * 5) * min(1, age * FPS / 2)
        cam["z"] = z
        cam["cx"] += dx / z
        cam["cy"] += dy / z
        cam["rot"] = cam.get("rot", 0.) + .004 * dx / 16
    for ut in AX.thumps(shot.action, shot.duration):
        age = u - ut
        if 0 <= age < .5:
            cam["cy"] += -10 * math.sin(age * 18) * math.exp(-age * 7) / cam["z"]
    return cam


def fx_overlay(c, shot, u, camera):
    req = SPEED["req"]
    SPEED["req"] = None
    if req:
        x, y, a, safe = req
        sx, sy = CM.world_to_screen(camera, x, y)
        K.speed_lines(c, CM.OW, CM.OH, sx, sy, a, safe * camera["z"] / 1.0, seed=int(u * 12) % 4)
    hs_ = AX.hits(shot.action, shot.duration)
    pt = FXPT["pt"]
    FXPT["pt"] = None
    if not hs_:
        return
    for j, (uh, pw, _) in enumerate(hs_):
        f = (u - uh) * FPS
        if not -0.01 <= f < 7:
            continue
        sx, sy = CM.world_to_screen(camera, *pt) if pt else (CM.OW / 2, CM.OH / 2)
        if pw >= .5 and 2 <= f < 3:
            c.set_source_rgba(1, .98, .95, .22 * pw); c.paint()
        a = (1 - f / 7) * (.55 + .4 * pw) * (1 if pw >= .5 else .5)
        rnd = random.Random(j * 31 + 7)
        for i in range(int(34 + 30 * pw)):
            ang = rnd.uniform(0, math.tau)
            r0 = rnd.uniform(180, 330) * (1 + .1 * f)
            r1 = r0 + rnd.uniform(260, 760)
            c.new_path()
            c.move_to(sx + math.cos(ang - .006) * r1, sy + math.sin(ang - .006) * r1)
            c.line_to(sx + math.cos(ang) * r0, sy + math.sin(ang) * r0)
            c.line_to(sx + math.cos(ang + .006) * r1, sy + math.sin(ang + .006) * r1)
            c.close_path()
            c.set_source_rgba(1, 1, 1, a * rnd.uniform(.5, 1)); c.fill()


def screen_lines(c, t, a=.5, n=40, seed=2, vertical=False):
    """full-screen motion streaks for whoosh / rewind / fall shots (screen space)."""
    rnd = random.Random(seed)
    W_, H_ = CM.OW, CM.OH
    for j in range(n):
        if vertical:
            x = rnd.uniform(0, W_)
            y = (rnd.uniform(0, H_ * 1.3) - t * rnd.uniform(1800, 2600)) % (H_ * 1.3) - 200
            ln = rnd.uniform(160, 420)
            c.new_path(); c.move_to(x, y); c.line_to(x, y + ln)
        else:
            y = rnd.uniform(0, H_)
            x = (rnd.uniform(0, W_ * 1.3) - t * rnd.uniform(1800, 2600)) % (W_ * 1.3) - 240
            ln = rnd.uniform(160, 420)
            c.new_path(); c.move_to(x, y); c.line_to(x + ln, y)
        c.set_source_rgba(1, 1, 1, a * rnd.uniform(.3, 1)); c.set_line_width(rnd.uniform(2, 5)); c.stroke()


def hand(rig, lab):
    return rig["hands"][lab]
