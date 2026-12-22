"""loser shot kit (loC1 2026-12-20) — patterns copied from learnall la_kit (never imported).
Shared by shots_c01 … shots_c08 (C2 may import it; changes to it are C1's — log requests in NOTES).
Ctx (k.u/k.p shot time, k.lu/k.lp line time, k.su slow-motion time), act() = cast.draw + blink + mouth + rigs,
walkers that travel (foot-locked), lo_moves with blink/mouth, action grammar (lo_action: anticipation → strike →
impact flash + shake → hold), the THUMP on every loss (rings from Ben's chest + camera bump + rattles), night grade on
the cast, near layer over the cast, seats from plate MARKS, crowds of extras in 6 builds, in-world text."""
import math
import random
from functools import lru_cache

import cairo
import numpy as np

from filmkit.core import FPS, speaking

import cast as CA
import sets as S
import lo_sets as LS
import ifnlib as I
import acting as A
import emotion as E
import camera as CM
import motionqa as MQ
import lo_moves as MV
import lo_fx as FX
import lo_action as AX
from lo_sets import box, oval, poly, line, label, halo, grad as gradient, rect   # noqa: F401

H = CA.height
PPM = CA.PPM
HREF = LS.HREF                       # Ben-at-1.71 m reference height of the set depth lines (430 px at F)
ease, clamp = I.ease, I.clamp


class Ctx:
    """k.u/k.p shot-local time/progress; k.lu/k.lp line-local. When all cuts of a line share one action, u/p follow
    the line so a split shot never replays. k.su = slow-motion remapped shot time (lo_action.SLOWMO)."""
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
        MV.CA.set_ben_shot(shot, t, self.lp)
        self.su = AX.slowmo(self.a, self.u, self.dur)
        self.near = None
        self.post = []                                # FX drawn after the night grade (glows stay bright)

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


# ------------------------------------------------------------------ people
SPEAKS_AS = dict(CA.SPEAKS_AS)
NO_BUBBLE = {"ANCHOR_M"}                          # the news anchor talks on a TV (lower third), no bubble


def mouth_of(k, who):
    sh = k.shot
    spk = SPEAKS_AS.get(who, who)
    if sh.dialogue and sh.line["who"] == spk:
        return speaking(sh, k.t)
    if not sh.dialogue and sh.line["who"] == spk and spk == "NEWS":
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
    """Draw `who` and store the rig (rigs key = the line speaker id, so the bubble finds the mouth)."""
    rig = CA.draw(k.c, who, x, floor, finish(k, who, pose), k.t, scale, **kw)
    if who not in NO_BUBBLE:
        k.rigs[key or SPEAKS_AS.get(who, who)] = rig
    return rig


EXTRA_BUILDS = ("average", "adult_woman", "stocky_short", "slim_tall", "round_big", "muscular")


def extra(k, i, x, floor, pose, scale=1., build=None):
    """Extra i (greys/browns, one of 6 builds by i) at true height (scale = set depth scale)."""
    ch = CA.extra(i)
    b = build if isinstance(build, dict) else CA.BUILD[build or EXTRA_BUILDS[i % len(EXTRA_BUILDS)]]
    p = dict(pose)
    p["blink"] = max(p.get("blink", 0), E.blink_track(k.t, i * 5 + int(x) % 7))
    return CA.draw(k.c, f"EXTRA{i % 6}", x, floor, p, k.t, scale, ch=ch, build=b)


def idle(k, d, emo="neutral", **over):
    s = math.sin(k.t * 1.7 + d)
    base = A.merge(A.offer(d), emo=emo, reach={}, mouth=0, lean=.012 * s * d)
    base["bob"] = -1.5 * abs(math.sin(k.t * 1.1))
    return A.merge(base, **over)


def talk(k, d, emo="smile", energy=.5, **over):
    return A.merge(A.talk(k.t, d, energy), emo=emo, **over)


def walking(k, d, speed=.9, emo="neutral", run=False, **over):
    pose = (I.run if run else I.walk)(k.t, speed, facing=d)
    if not run and speed>0:
        for side,lab in ((-1,"la"),(1,"ra")):
            up,_=pose[lab]
            pose[lab]=(1.32*up+side*.19-d*.13,d*.27)
    return A.merge(pose, emo=emo, **over)


def walk_to(k, h, x_end, d, speed=.9, t_stop=None, run=False):
    """Walker that ARRIVES at x_end at shot time t_stop (default: shot end), foot-locked. Returns (x, walking)."""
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


def hs(stage, y):
    """Ben-1.71 reference height (px) at floor depth y on a stage (lo_sets depth line)."""
    return LS.hs_at(stage, y)


def sc_at(stage, y):
    """draw scale for any cast member standing at floor depth y (true metres: Ben 1.40 m, Krusher 2.10 m …)."""
    return hs(stage, y) / HREF


def hp(who, stage, y):
    """that person's drawn height (px) at depth y."""
    return CA.height(who) * sc_at(stage, y)


def crowd(k, xs, floor, scale, seed=0, d=None, emo="happy", phones=0, cheer=0., flinch=0.):
    """A row of extras (6 builds) at one depth; phones = share filming; cheer 0..1; flinch 0..1 = eyes shut + arms up."""
    rnd = random.Random(seed)
    for j, x in enumerate(xs):
        dd = d if d is not None else (1 if x < 1200 else -1)
        i = j + seed
        r = rnd.random()
        if flinch > 0 and r < .85:
            pose = A.merge(A.cower(k.t + j * .3, dd), emo="scared") if flinch > .35 else idle(k, dd, "shock")
            pose["blink"] = 1. if flinch > .55 else 0.
            extra(k, i, x, floor, pose, scale)
        elif r < phones:
            lab = "r" if dd > 0 else "l"
            pose = A.merge(idle(k, dd, emo), reach={lab: (dd * .22, -.80)}, look=(dd * .3, -.2))
            rig = extra(k, i, x, floor, pose, scale)
            hx, hy = rig["hands"][lab]
            ph = .07 * rig["h"] if "h" in rig else 12 * scale
            box(k.c, hx - ph * .28, hy - ph * .95, ph * .56, ph, "1d1f26", ph * .1, 1.5)
            box(k.c, hx - ph * .22, hy - ph * .88, ph * .44, ph * .78, "9fd3ff", ph * .06, 0)
        elif cheer and r < phones + cheer:
            extra(k, i, x, floor, A.merge(A.cheer(k.t + j * .37, dd), emo="happy"), scale)
        else:
            extra(k, i, x, floor, A.merge(idle(k, dd, emo), look=(dd * .3, -.1)), scale)


# ------------------------------------------------------------------ moves (lo_moves) with blink + mouth
def play_move(k, m, pose_add=None, drop_under=False, over=True):
    m = dict(m)
    if drop_under:
        m["under"] = []
    if not over:
        m["over"] = []
    cast = []
    for e in m["cast"]:
        e = dict(e)
        p = dict(e["pose"])
        p.setdefault("blink", E.blink_track(k.t, len(e["who"]) * 7))
        mo = mouth_of(k, e["who"])
        if mo is not None:
            p["mouth"] = mo
        if pose_add and e["who"] in pose_add:
            p.update(pose_add[e["who"]])
        e["pose"] = p
        cast.append(e)
    m["cast"] = cast
    MV.play(k.c, m, k.rigs, k.t)
    for e in cast:
        key = e.get("key") or e["who"]
        if key in k.rigs and SPEAKS_AS.get(key):
            k.rigs[SPEAKS_AS[key]] = k.rigs[key]
    return m


def mv(name, t, x, y, h, d=1, **kw):
    return MV.MOVES[name](t, x, y, h, d, **kw)


# ------------------------------------------------------------------ seats
def _mq_seat(c, x0, x1, top):
    if hasattr(MQ, "seat"):
        MQ.seat(c, min(x0, x1), max(x0, x1), top)


def seated(d):
    """ifnlib sit_down(1) mirrored for facing d (profile)."""
    p = I.sit_down(1.)
    if d < 0:
        al, ar = p["ankles"]["l"], p["ankles"]["r"]
        p.update(motion_yaw=-p["motion_yaw"], root_x=-p["root_x"], lean=-p["lean"],
                 ankles={"l": (-ar[0], ar[1]), "r": (-al[0], al[1])})
    p.pop("la", None); p.pop("ra", None)
    return p


def sit_at(k, who, stage, key, d=1, over=None, scale=None, build=None):
    """Seat `who` on a plate seat (MARKS seats/seat_floors): hips ON the seat, feet on the floor under it."""
    mk = S.marks(stage)
    sx, sy = mk["seats"][key]
    fl = mk.get("seat_floors", {}).get(key, mk["floor_y"])
    sc = scale or sc_at(stage, fl)
    h = CA.height(who) * sc
    x = sx + d * .133 * h
    p = seated(d)
    p["seat_contact"] = 1.
    if over:
        p.update(over)
    _mq_seat(k.c, sx - .16 * h, sx + .14 * h, fl - I.SEAT_HEIGHT * h)
    kw = {"build": build} if build else {}
    return act(k, who, x, fl, p, sc, **kw)


def sit_front(k, who, x, floor, scale, over=None, seat_top=None, **kw):
    """Seated facing the camera (stands, benches seen from the front). Registers the seat for motion QA."""
    h = CA.height(who) * scale
    p = I.sit_down(1.)
    p.update(motion_yaw=0., root_x=0., lean=0., seat_contact=1.)
    p["ankles"] = {"l": (-.07, -MV.SOLE), "r": (.07, -MV.SOLE)}
    p.pop("la", None); p.pop("ra", None)
    if over:
        p.update(over)
    _mq_seat(k.c, x - .16 * h, x + .16 * h, seat_top if seat_top is not None else floor - I.SEAT_HEIGHT * h)
    return act(k, who, x, floor, p, scale, **kw)


# ------------------------------------------------------------------ grades
def tod(stage):
    return LS.parse(stage)[1]


GRADE = {"night": ("1a2250", .30), "dusk": ("3a2c5c", .12), "sunrise": ("ff9a5a", .05)}
GRADE_SET = {"arena": ("1a2250", .16), "stadium:night": ("1a2250", .2)}     # spot-lit ring / floodlights


def begin_grade(k):
    st = k.shot.stage
    name, t, _, _ = LS.parse(st)
    g = GRADE_SET.get(f"{name}:{t}") or GRADE_SET.get(name if t == LS.DEFAULT_TOD.get(name) else "") or GRADE.get(t)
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


# ------------------------------------------------------------------ near layer (drawn over the cast)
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


@lru_cache(maxsize=3)
def near_surface(stage):
    im = S.layers(stage)["near"]
    if im.getbbox() is None:
        return None
    return _premul(im)


@lru_cache(maxsize=3)
def plate_surface(stage):
    return _premul(S.bake(stage))


@lru_cache(maxsize=3)
def layer_surface(stage, name):
    im = S.layers(stage).get(name)
    if im is None or im.getbbox() is None:
        return None
    return _premul(im)


NO_NEAR = set()          # actions that must not get the plate's near layer (inserts, close-ups inside the ropes)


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


def paint_layer(c, stage, name, dx=0., dy=0.):
    """a plate's movable/near layer drawn at an offset (cube, car, bus … that a shot moves)."""
    sf = layer_surface(stage, name)
    if sf is None:
        return
    c.set_source_surface(sf, dx, dy)
    c.paint()


def cover_with_set(c, stage, x0, y0, x1, y1, alpha=1.):
    """Redraw part of the baked plate over the cast (a body behind a wall / a counter / a window frame)."""
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    c.set_source_surface(plate_surface(stage), 0, 0); c.paint_with_alpha(alpha)
    c.restore()


def set_picture(c, stage, x, y, w, h, src=(0, 0, 2400, 1350)):
    """Part `src` of a baked plate into the box (x, y, w, h) — TV screens, phone videos, inserts."""
    sx, sy, sw, sh = src
    c.save(); c.rectangle(x, y, w, h); c.clip()
    c.translate(x, y); c.scale(w / sw, h / sh); c.translate(-sx, -sy)
    c.set_source_surface(plate_surface(stage), 0, 0); c.paint()
    c.restore()


class no_rec:
    """`with no_rec():` draw people motion QA must not see (pictures on screens, ghosts)."""
    def __enter__(self):
        self.saved, MQ._rec = MQ._rec, None

    def __exit__(self, *a):
        MQ._rec = self.saved


def text(c, s, x, y, size, col="ffffff", align="c", bold=True, font="Nunito"):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(s)
    dx = {"c": -e.x_advance / 2, "l": 0, "r": -e.x_advance}[align]
    c.move_to(x + dx, y + size * .35)
    c.set_source_rgb(*I.C(col))
    c.show_text(s)
    return e.x_advance


# ------------------------------------------------------------------ THE THUMP (every loss)
def chest(rig):
    """world point of the chest centre of a drawn rig."""
    hx, hy, r = rig["head"]
    cx, cy = rig.get("collar", (hx, hy + r))
    return cx, cy + .09 * rig.get("h", 8 * r)


def thump_age(k, i=0):
    ts = AX.thumps(k.a, k.dur)
    return k.u - ts[i] if len(ts) > i else -1.


def thump(k, rig, i=0, kk=1.):
    """deep heartbeat rings from his chest for this action's i-th thump (drawn after the grade so it glows)."""
    age = thump_age(k, i)
    if age < 0 or age > 1.5:
        return
    x, y = chest(rig)
    h = rig.get("h", 8 * rig["head"][2])
    k.post.append(lambda: FX.thump(k.c, x, y, h, age, kk))


def rattle(k, prop_xy, src_xy, seed=0, amp=4., hop=0., i=0):
    """(dx, dy, rot) for a prop near the thump source."""
    age = thump_age(k, i)
    if age < 0:
        return 0., 0., 0.
    return FX.thump_rattle(age, prop_xy, src_xy, seed, amp, hop)


# ------------------------------------------------------------------ impacts (lo_action)
FXPT = {"pt": None}


def hit_u(k, i=0):
    return AX.hits(k.a, k.dur)[i][0]


def impact(k, x, y, h, i=None, kind=None):
    """World-space burst + shock ring for this action's hits; records the point for the overlay speed lines."""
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
        px, py = x + math.cos(a) * dist, y + math.sin(a) * dist * (.55 if kind == "dust" else 1)
        if kind in ("spray", "fruit", "debris"):
            py += .9 * h * age * age
        if kind == "dust":
            r = (.025 + .06 * age) * h * rnd.uniform(.7, 1.3)
            c.new_path(); c.arc(px, py - .02 * h, r, 0, math.tau)
            c.set_source_rgba(.93, .86, .74, .55 * fade); c.fill()
        elif kind == "spray":
            c.new_path(); c.arc(px, py, .010 * h * rnd.uniform(.6, 1.4), 0, math.tau)
            c.set_source_rgba(.92, .97, 1, .9 * fade); c.fill()
        elif kind == "fruit":
            c.new_path(); c.arc(px, py, .02 * h, 0, math.tau)
            c.set_source_rgba(*(I.C("ff8817") if j % 3 else I.C("ed4252")), fade); c.fill()
        elif kind == "debris":
            c.save(); c.translate(px, py); c.rotate(a + age * 9)
            c.rectangle(-.02 * h, -.008 * h, .04 * h, .016 * h); c.set_source_rgba(.55, .55, .6, fade); c.fill()
            c.restore()
        elif kind in ("spark", "glass"):
            ln = .06 * h * fade
            c.new_path(); c.move_to(px, py); c.line_to(px - math.cos(a) * ln, py - math.sin(a) * ln)
            col = (1, .93, .62) if kind == "spark" else (.75, .95, 1)
            c.set_source_rgba(*col, fade); c.set_line_width(.007 * h); c.stroke()
    if age < .35:
        k_ = age / .35
        c.new_path(); I.ell(c, x, y, (.12 + .55 * k_) * h * (.6 + .5 * power), (.05 + .22 * k_) * h * (.6 + .5 * power))
        c.set_source_rgba(1, 1, 1, .7 * (1 - k_)); c.set_line_width(.012 * h * (1 - k_) + 1); c.stroke()


def fx_camera(cam, shot, u):
    """impact shake + punch zoom (lo_action.HITS) and the thump bump (lo_action.THUMPS)."""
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
        _, dy = FX.thump_cam(u - ut)
        cam["cy"] += dy / cam["z"]
    return cam


def fx_overlay(c, shot, u, camera):
    hs_ = AX.hits(shot.action, shot.duration)
    pt = FXPT["pt"]
    FXPT["pt"] = None
    if not hs_:
        return
    for j, (uh, pw, _) in enumerate(hs_):
        f = (u - uh) * FPS
        if not -0.01 <= f < 7:
            continue
        sx, sy = CM.world_to_screen(camera, *pt) if pt else (960, 540)
        if pw >= .5:
            if f < 1:
                c.set_source_rgba(1, 1, 1, .35 + .35 * pw); c.paint()
            elif f < 2:
                c.set_source_rgba(1, .98, .95, .18 * pw); c.paint()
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


def speed_lines(c, t, a=.5, n=40, seed=2, horiz=True):
    """full-screen motion lines for whoosh / rewind shots (screen space)."""
    rnd = random.Random(seed)
    for j in range(n):
        y = rnd.uniform(0, 1080)
        x = (rnd.uniform(0, 2400) - t * rnd.uniform(1800, 2600)) % 2400 - 240
        ln = rnd.uniform(160, 420)
        c.new_path(); c.move_to(x, y); c.line_to(x + ln, y)
        c.set_source_rgba(1, 1, 1, a * rnd.uniform(.3, 1)); c.set_line_width(rnd.uniform(2, 5)); c.stroke()


def hand(rig, lab):
    return rig["hands"][lab]
