"""Ranked Zero shot kit (rzC1 2026-12-22): patterns copied from island is_kit/is_kit_c1 (never imported). C1 owns it; C2 imports it.

A shot module (shots_c0N.py) has CUTS + ACT, optional AIR, WAIVE, INSERTS, NO_NEAR, overlay(c, shot, u, t, camera), move(cam, shot, u).
    CUTS = [(line_id, [B(stage, x, y, zoom, action, size, dlg), ...], [(cue_word, fallback[, offset_s]), ...])]
    ACT  = {action: painter(k)}        zoom .8 = whole 2400×1350 plate; dlg=True = speech bubble of the line's speaker
    KT.CAM[action] = dict(z=(m0, m1), x=(dx0, dx1), y=(dy0, dy1), curve="ease|lin|whip|crash|late", rot=(r0, r1), shake=px)
Inside a painter (k = Ctx; k.u shot seconds, k.p 0..1, k.t film seconds, k.lu line seconds, since(k, word)):
    k.at(y, fn)      QUEUE a drawing at floor depth y: drawn far → near, the plate's furniture / visible movables whose base is
                     lower on screen are put back over it, night grade included. Everything on a floor goes through this.
    P(k, who, move, x, y, d, **)   queue one person (rz_moves move) at true scale; after=fn(rig) draws what the hands hold
    walk(k, who, x0, y, d, ...)    queue a foot-locked walker (from x0, or to= an end point); returns x now
    A(k, who, pose, x, y, **)      queue a person with an own pose dict
    pair(k, name, x, y, t, d)      queue a two-person action
    sit(k, who, seat, d)           queue a sitter on a plate seat (hips on the seat, feet on the floor)
    direct k.c drawing = BEHIND everybody (walls, screens, far fire);  k.post.append(fn) = on top, after the grade (glows)
    ring(k, stage, x, y, bite)     Ben's true 3 m circle;  dist3(stage, a, b) metres;  in3(...) True inside 3 m
    fire_field(k, ...)             ground flames that stop exactly at the circle;  board(k, ...) the ranking board
    crowd sprites: spr(c, kid, mood, x, y, h, phase, d)  (moving far people, cheap)   moods run laugh clap idle scared watch
"""
import math
import random
from functools import lru_cache

import cairo
import numpy as np

from filmkit.core import FPS, speaking

import cast as CA
import sets as S
import rz_cast as K
import rz_core as RC
import rz_moves as M
import rz_fx as F
import rz_sets as RS
import is_action as AX
import ifnlib as I
import emotion as E
import camera as CM
import motionqa as MQ

H = CA.height
PPM = CA.PPM
ease, clamp = I.ease, I.clamp
TAU = math.tau
INK = K.INK
kf, lead, front = M.kf, M.lead, M.front


class Ctx:
    def __init__(self, c, shot, u, t, rigs):
        self.c, self.shot, self.u, self.t, self.rigs = c, shot, u, t, rigs
        self.p = u / max(shot.duration, 1e-3)
        self.dur, self.a, self.st = shot.duration, shot.action, shot.stage
        from filmkit.core import registry
        cuts = [q for q in registry().shots if q.line is shot.line]
        if not cuts:
            cuts = [q for q in registry().shots if q.line["id"] == shot.line["id"]]
        self.lu = t - shot.line["t0"]
        if len(cuts) > 1 and all(q.action == self.a for q in cuts):      # a split shot never replays
            self.u = t - cuts[0].start / FPS
            self.dur = (cuts[-1].stop - cuts[0].start) / FPS
            self.p = self.u / self.dur
        self.su = AX.slowmo(self.a, self.u, self.dur)
        self.items, self.post, self.mid = [], [], []
        self.fronts = True

    def at(self, y, fn):
        self.items.append((y, len(self.items), fn))


def seg(p, a, b):
    return clamp((p - a) / max(b - a, 1e-6))


def lerp(a, b, k):
    if isinstance(a, (tuple, list)):
        return tuple(x + (y - x) * k for x, y in zip(a, b))
    return a + (b - a) * k


def eout(x):
    return 1 - (1 - clamp(x)) ** 3


def B(stage, x, y, z, act, size="full", dlg=False):
    return stage, (x, y, z), size, act, dlg


def cue(k, word, fb=.5, n=0):
    """seconds (from the line start) of the n-th time `word` is spoken in this line."""
    ln = k.shot.line
    hits = [w0 for w0, _, w in ln["words"] if w.lower().strip(".,!?…-") == word]
    return hits[n] - ln["t0"] if len(hits) > n else fb * (ln["t1"] - ln["t0"])


def since(k, word, fb=.5, n=0):
    return k.lu - cue(k, word, fb, n)


def cue_u(k, word, fb=.5, n=0):
    """the same moment in shot-local time (k.u)."""
    return k.u - since(k, word, fb, n)


# ------------------------------------------------------------------ people
def mouth_of(k, who):
    sh = k.shot
    return speaking(sh, k.t) if sh.dialogue and sh.line["who"] == who else None


def finish(k, who, pose, seed=None):
    p = dict(pose, **getattr(k, "wear", {}).get(who, {}))         # k.wear = {"BEN": dict(band="r")}: worn through a whole shot
    if p.pop("noblink", False):
        p["blink"] = p.get("blink", 0)
    else:
        p["blink"] = max(p.get("blink", 0), E.blink_track(k.t, seed if seed is not None else sum(map(ord, who)) % 97))
    m = mouth_of(k, who)
    if m is not None:
        p["mouth"] = m
    elif k.shot.dialogue or k.shot.line["who"] == who:                  # nobody else talks during a line
        p["mouth"] = min(p.get("mouth", 0), .12) if p.get("emo") not in ("shock", "cry", "happy", "scared") else p.get("mouth", 0)
    return p


def store(k, who, rig, key=None):
    if rig is not None and who not in CA.EXTRAS:
        k.rigs[key or who] = rig
    return rig


def sc(k, y, stage=None):
    return S.scale(stage or k.st, y)


def act(k, who, x, floor, pose, scale, key=None, view="front", **kw):
    return store(k, who, CA.draw(k.c, who, x, floor, finish(k, who, pose), k.t, scale, view, **kw), key)


def mv(k, name, who, x, floor, d=1, scale=1., t=None, over=None, travel=False, props=True, key=None, stage=0, view=None,
       cape=None, **kw):
    """rz_moves move with blink + mouth; caller places walkers (travel=False)."""
    tt = k.t if t is None else t
    p = M.pose(name, tt, d, who, **kw)
    if over:
        p.update(over(p) if callable(over) else over)
    p = finish(k, who, p)
    return store(k, who, M.draw(k.c, name, who, x, floor, tt, d, scale, props=props, p=p, travel=travel, stage=stage, cape=cape), key)


def P(k, who, move, x, y, d=1, after=None, before=None, dy=0., s=1., depth=None, **kw):
    """queue `who` doing `move` with the feet at (x, y) on this plate. dy (px) lifts the body (flying). after(rig)/before()"""
    def paint():
        if before:
            before()
        r = mv(k, move, who, x, y - dy, d, sc(k, y) * s, **kw)
        if after:
            after(r)
    k.at(depth if depth is not None else y, paint)


def A(k, who, pose, x, y, after=None, dy=0., s=1., depth=None, **kw):
    def paint():
        r = act(k, who, x, y - dy, pose, sc(k, y) * s, **kw)
        if after:
            after(r)
    k.at(depth if depth is not None else y, paint)


def pair(k, name, x, y, t, d=1, after=None, s=1., over=None, **kw):
    def paint():
        rigs = M.pair(k.c, name, x, y, t, d, sc(k, y) * s, **kw)
        for w, r in rigs.items():
            if isinstance(r, dict):
                store(k, w, r)
        if after:
            after(rigs)
    k.at(y, paint)


def _trav(who, t, d, gait, **kw):
    return M.pose(gait, t, d, who, **kw)["travel"]


def gait_x(k, who, scale, x, d, gait="walk", t0=0., t1=None, to=False, **kw):
    """foot-locked x of a walker: starts at x at shot time t0 (to=False) or ARRIVES at x at t1 (to=True). → (x now, moving)"""
    h, ts = H(who, scale), k.t - k.u
    t1 = k.dur if t1 is None else t1
    a, b, n = _trav(who, ts + t0, d, gait, **kw), _trav(who, ts + t1, d, gait, **kw), _trav(who, ts + clamp(k.u, t0, t1), d, gait, **kw)
    return (x - h * (b - n) if to else x + h * (n - a)), t0 <= k.u < t1


def walk(k, who, x, y, d=1, gait="walk", t0=0., t1=None, to=False, stand="idle", emo="neutral", over=None, after=None,
         depth=None, props=True, stage=0, stand_over=None, **kw):
    """queue a walker/runner; it stands (move `stand`) before t0 and after t1. Returns its x now."""
    scale = sc(k, y)
    ekw = dict(emo=emo) if gait in ("walk", "run") else {}
    xx, moving = gait_x(k, who, scale, x, d, gait, t0, t1, to, **ekw, **kw)
    if moving:
        P(k, who, gait, xx, y, d, after=after, over=over, depth=depth, props=props, stage=stage, **ekw, **kw)
    else:
        P(k, who, stand, xx, y, d, after=after, over=stand_over if stand_over is not None else dict(emo=emo), depth=depth, props=props, stage=stage)
    return xx


def sit(k, who, seat, d=1, move=None, over=None, emo="neutral", hands="knees", after=None, s=1.):
    """queue `who` on a plate seat: the rig's hips land ON the seat top (standing torso), feet where the rig's shin ends."""
    q = RS.seat(k.st, seat)
    scale = sc(k, q["floor"]) * s
    h = H(who, scale)
    x, floor = q["x"] + d * .07 * h, q["y"] + M.seat_top(who) * h

    def paint():
        MQ.seat(k.c, q["x"] - .2 * h, q["x"] + .2 * h, q["y"])
        p = M.pose(move, k.t, d, who) if move else M.B.sit(k.t, d, who, emo=emo, hands=hands)
        if over:
            p.update(over(p) if callable(over) else over)
        p["_cape"] = False
        r = act(k, who, x, floor, p, scale)
        if after:
            after(r)
    k.at(q["floor"], paint)
    return x, floor, scale


def reach_pt(x, floor, h, px, py):
    """IK target for pose['reach'] from a world point."""
    return (px - x) / h, (py - floor) / h


def laugh(t=0., d=1, who="S0", point=False):
    """laughing: eyes shut, mouth wide, body bouncing back; one hand on the belly, the other slaps the thigh / points."""
    b = abs(math.sin(TAU * 2.1 * t))
    a, bk = lead(d)
    p = M._base(d, .42, emo="happy", mouth=.55 + .4 * b, lean=-d * (.05 + .06 * b), root_y=.010 * b, shrug=.012 * b,
                face_roll=-d * (.06 + .05 * b), reach={bk: (d * front(who, .06), -.45 + .01 * b), a: (d * .17, -.40 - .05 * b)})
    if point:
        p["reach"][a] = (d * .36, -.60 + .02 * b)
    return p


# ------------------------------------------------------------------ far people as moving sprites
SPR_H, SPR_N = 150, 6


def _spr_pose(who, mood, ph):
    if mood == "run":
        period = 2 * .56 * (1 + .14 * K.CAST[who]["body"]["belly"]) * .5
        p = M.run_scared(ph * period, 1, who)
    elif mood == "laugh":
        p = laugh(ph / 2.1, 1, who)
    elif mood == "clap":
        p = M.clap(ph / 1.9, 1, who)
    elif mood == "scared":
        p = M.B.surprised(ph, 1, who, 1.)
    elif mood == "watch":
        p = M.B.idle(ph / .35, 1, who, "neutral"); p["look"] = (.5, -.5)
    else:
        p = M.B.idle(ph / .35, 1, who, "smile")
    return p


@lru_cache(maxsize=260)
def _sprite(i, mood, ph, d):
    who = CA.extra(i)
    w, h = int(SPR_H * 1.5), int(SPR_H * 1.35)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(sf)
    p = _spr_pose(who, mood, ph / SPR_N)
    if d < 0:                                                # faces the other way: mirror the finished figure
        c.translate(w, 0); c.scale(-1, 1)
    p.update(no_shadow=True)
    with no_rec():
        K.draw(c, who, w / 2, h - 12, p, ph / SPR_N, SPR_H / K.HEIGHT["BEN"])
    return sf, w / 2, h - 12


def spr(c, i, mood, x, y, h, ph, d=1, a=1.):
    """one far person: kid i, h = px height of BEN at that depth, ph = phase in cycles (any float)."""
    sf, ax, ay = _sprite(int(i) % CA.NX, mood, int(ph * SPR_N) % SPR_N, 1 if d >= 0 else -1)
    q = h / SPR_H
    c.save(); c.translate(x, y); c.scale(q, q); c.set_source_surface(sf, -ax, -ay)
    c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(a); c.restore()


RUN_MPS = 1.04 * 1.4 / .56                                   # metres per second of the run gait for a 1.4 m kid


def flee(k, xs, z, d, seed=0, away=None, speed=1., x_wrap=None, avoid=None, stage=None):
    """queue sprites running sideways over the floor at world depth z (metres): xs = start metres; foot-true speed.
    x_wrap=(a, b) metres: endless stream."""
    st = stage or k.st
    rnd = random.Random(seed)
    for j, x0 in enumerate(xs):
        zz, off, i = z + rnd.uniform(-.5, .5), rnd.random(), rnd.randrange(12)
        v = RUN_MPS * speed * K.CAST[CA.extra(i)]["body"]["height"] / 1.4
        xm = x0 + d * v * k.t
        if x_wrap:
            xm = x_wrap[0] + (xm - x_wrap[0]) % (x_wrap[1] - x_wrap[0])
        if avoid and math.hypot(xm - avoid[0], zz - avoid[1]) < avoid[2]:
            continue
        x, y = S.pt(st, xm, zz)
        h = 1.4 * RS.ppm(st, y)
        if -h < x < 2400 + h:
            k.at(y, lambda i=i, x=x, y=y, h=h, off=off: spr(k.c, i, "run", x, y, h, k.t / .56 * speed + off, d))


# ------------------------------------------------------------------ grade + depth-sorted flush
GRADE = {"stadium:red": ("a8300e", .16), "stadium:night": ("1a2250", .22), "arena:night": ("1a2250", .30), "home:night": ("8a3c1a", .13),
         "main_hall:night": ("1a2250", .34), "home_street:night": ("1a2250", .34), "home_street:dusk": ("7a2c4c", .16),
         "academy:dusk": ("7a2c4c", .14), "office:dusk": ("8a3c1a", .14), "flashback": ("ffb45a", .08)}


def grade_of(stage):
    name, tod = RC.S.parse(stage)[:2]
    for key in (f"{name}:{tod}", f"{name.split('_')[0]}:{tod}", name):
        if key in GRADE:
            return GRADE[key]
    return ("8a3c1a", .13) if tod == "night" else None


GRADES_OFF = set()                                          # actions without a cast grade
NO_NEAR = set()                                             # actions that must not get furniture put back over the cast


def blit(c, stage, name, dx=0., dy=0., a=1., vig=True):
    """paint one plate layer (also movables that are OFF in the key) at an offset."""
    q = S.surface(stage, name, vig)
    if q:
        c.set_source_surface(q[0], q[1] + dx, q[2] + dy); c.paint_with_alpha(a)


def flush(k):
    """draw the queue far → near with the plate's fronts between; then near layer, then k.post."""
    c = k.c
    items = [(y, 1, n, f) for y, n, f in k.items]
    if k.a not in NO_NEAR and k.fronts:
        lo = min([y for y, *_ in items], default=1e9)
        items += [(b, 0, j, nm) for j, (b, nm) in enumerate(S.fronts(k.st)) if b > lo]
        items += [(1e8, 0, 0, "near")] if k.items else []
    g = None if k.a in GRADES_OFF else grade_of(k.st)
    open_ = False
    for y, kind, _, f in sorted(items, key=lambda q: q[:3]):
        if kind == 1:
            if g and not open_:
                c.push_group(); open_ = True
            f()
        else:
            if open_:
                _tint(c, g); open_ = False
            blit(c, k.st, f)
    if open_:
        _tint(c, g)
    k.items = []
    for f in k.mid + k.post:
        f()


def _tint(c, g):
    c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(*I.C(g[0]), g[1]); c.paint()
    c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()


class no_rec:
    """`with no_rec():` people motion QA must not see (screens, photos, sprites, memories)."""
    def __enter__(self):
        self.saved, MQ._rec = getattr(MQ, "_rec", None), None

    def __exit__(self, *a):
        MQ._rec = self.saved


@lru_cache(maxsize=2)
def _plate(stage):
    im = S.bake(stage)
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, im.width, im.height)
    a = np.asarray(im.convert("RGB"))
    b = np.ndarray((im.height, sf.get_stride() // 4, 4), np.uint8, sf.get_data())
    b[:, :im.width, 0], b[:, :im.width, 1], b[:, :im.width, 2] = a[..., 2], a[..., 1], a[..., 0]
    sf.mark_dirty()
    return sf


def set_picture(c, stage, x, y, w, h, src=(0, 0, 2400, 1350), alpha=1.):
    """part of another plate into a box (screens, phone picture)."""
    sx, sy, sw, sh = src
    c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x, y); c.scale(w / sw, h / sh); c.translate(-sx, -sy)
    c.set_source_surface(_plate(stage), 0, 0); c.paint_with_alpha(alpha); c.restore()


def clear_caches():
    from filmkit import core
    core.background.cache_clear(); _plate.cache_clear(); S.clear(); RS._comp.cache_clear(); RS.layers.cache_clear()


# ------------------------------------------------------------------ in-world text and shapes
def text(c, s, x, y, size, col="ffffff", align="c", bold=True, font="Nunito", a=1., maxw=None):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(s)
    if maxw and e.x_advance > maxw:
        size *= maxw / e.x_advance; c.set_font_size(size); e = c.text_extents(s)
    c.move_to(x + {"c": -e.x_advance / 2, "l": 0, "r": -e.x_advance}[align], y + size * .35)
    K._rgb(c, col, a); c.show_text(s)
    return e.x_advance


def rrect(c, x, y, w, h, r, fill, line=None, lw=2., a=1.):
    I.rrect(c, x, y, w, h, r); K._rgb(c, fill, a)
    if line:
        c.fill_preserve(); K._rgb(c, line, a); c.set_line_width(lw); c.stroke()
    else:
        c.fill()


def halo(c, x, y, rx, ry, col, a=.5):
    RC.halo(c, x, y, rx, ry, col, a)


# ------------------------------------------------------------------ the ranking board
BOARD = [("1", "BLAZE", "9,870", "flame"), ("2", "ROSIE", "9,415", "wing"), ("3", "TWIN I", "8,940", "fist"), ("4", "TWIN II", "8,939", "fist"),
         ("57", "PIP", "5,102", "wind"), ("203", "GOAT GIRL", "2,260", "goat"), ("410", "OMAR", "12", "ear"), ("0", "BEN", "RANK 0", "none")]


def _icon(c, kind, x, y, s, t):
    if kind == "flame":
        K.flame_shape(c, x, y + s * .5, s * 1.05, t)
    elif kind == "none":
        c.new_path(); c.arc(x, y, s * .30, 0, TAU); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(s * .09); c.stroke()
    else:
        col = {"wing": "ff8ac0", "fist": "e2a72e", "wind": "a8ecd8", "goat": "efe3cb", "ear": "ffe24a"}.get(kind, "cfc6ea")
        RC.star(c, x, y, s * .46, col, 0)


def board(k, rows=None, title="HERO RANKING", footer=None, hot=None, flip=None, glow=None, stage=None):
    """rows = [(rank, name, score, icon)] in the plate's r1…r8. hot = index of the glowing row (glow colour hex).
    flip = {row index: (u 0..1, new_row)}: that row turns over like a split-flap display."""
    c, R = k.c, RS.marks(stage or k.st)["rects"]
    rows = rows or BOARD
    x, y, w, h = R["title"]; text(c, title, x + w / 2, y + h / 2, h * .62, "ffe9a8", maxw=w * .9)
    if footer:
        x, y, w, h = R["footer"]; text(c, footer, x + w / 2, y + h / 2, h * .5, "cfc6ea", maxw=w * .92)
    for i, row in enumerate(rows[:8]):
        x, y, w, h = R[f"r{i + 1}"]
        sy = 1.
        if flip and i in flip:
            u, new = flip[i]
            u = clamp(u); sy = max(.03, abs(math.cos(math.pi * u)))
            row = new if u >= .5 else row
        c.save(); c.translate(0, y + h / 2); c.scale(1, sy)
        if hot == i:
            col = glow or "ff5a4a"
            pul = .72 + .28 * math.sin(k.t * 7)
            halo(c, x + w / 2, 0, w * .62, h * 1.9, col, .40 * pul)
            rrect(c, x, -h / 2, w, h, h * .16, col, None, a=.55 + .25 * pul)
        for part, s, al in (("rank", row[0], "c"), ("name", row[1], "l"), ("score", row[2], "r")):
            px, _, pw, _ = R[f"r{i + 1}_{part}"]
            text(c, s, {"c": px + pw / 2, "l": px, "r": px + pw}[al], 0, h * .70, "ffffff" if hot == i or part == "name" else "ffd76a", al, maxw=pw)
        px, _, pw, _ = R[f"r{i + 1}_icon"]
        _icon(c, row[3], px + pw / 2, 0, h * .9, k.t)
        c.restore()


# ------------------------------------------------------------------ Ben's 3 m circle
def dist3(stage, a, b):
    return S.dist(stage, a, b)


def in3(stage, a, b):
    return S.dist(stage, a, b) < 3.


WALL_Y = {"flashback": 905, "home_hall": 1028, "cafeteria": 735, "home_living": 908, "ben_room": 935, "office": 875, "gym": 712, "behind_gym": 860,
          "cape_room": 905, "hallway": 912, "cape_door": 1046, "chem_lab": 810, "home_street": 930}          # foot of the back wall: the circle lies on the floor only


def ring(k, x, y, bite=0., stage=None, a=1., r=3., clip=None):
    """the true 3 m circle on the floor around feet (x, y); bite 0..1 = flash when it takes a power. Draws now (under people)."""
    st, c = stage or k.st, k.c
    pts = RS.circle_pts(st, x, y, r, 96)
    m = RS.ppm(st, y)

    def path():
        c.new_path(); c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
        c.close_path()
    wall = WALL_Y.get(st.split("+")[0].split(":")[0], -1e4)
    c.save(); c.rectangle(-4000, wall, 12000, 3e4); c.clip()
    path(); c.set_source_rgba(.80, .95, 1, a * (.05 + .14 * bite)); c.fill()
    path(); c.set_source_rgba(.30, .22, .62, a * .22); c.set_line_width(max(2., .042 * m)); c.stroke()      # readable on pale floors too
    for w, col, al in ((.13, "a8ecff", .10), (.05, "ffe9a8", .22), (.016, "ffffff", .65)):
        path(); c.set_source_rgba(*I.C(col), min(1, a * al * (1 + 2.2 * bite))); c.set_line_width(max(1., w * m)); c.stroke()
    for i in range(20):
        q = pts[int((i / 20 + k.t * .03) * 96) % 96]
        if q[1] > wall:
            F.star(c, q[0], q[1], m * (.03 + .09 * bite) * (.7 + .3 * math.sin(9 * k.t + i)))
    c.restore()


# ------------------------------------------------------------------ fire on the floor, exact 3 m hole
@lru_cache(maxsize=16)
def _flames(seed, n, x0, x1, z0, z1):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        z = 1 / lerp(1 / z0, 1 / z1, rnd.random())             # even density on screen
        out.append((rnd.uniform(x0, x1), z, rnd.uniform(.55, 1.), rnd.random()))
    return sorted(out, key=lambda q: -q[1])


def fire_field(k, ben, n=150, x=(-14, 14), z=(5., 24.), seed=4, size=1., heat=.1, stage=None, r=3., rim=True):
    """queue flames standing on the floor; none within r metres of ben=(x, y): they lean away and shrink over the last .5 m."""
    st = stage or k.st
    bx, bz = S.world(st, *ben) if ben else (1e6, 1e6)
    fl = list(_flames(seed, n, x[0], x[1], z[0], z[1]))
    if ben and rim:                                              # a dense crown just outside the circle: the edge reads as a circle
        fl += [(bx + (r + .22 + .12 * math.sin(i * 7)) * math.cos(i * TAU / 44), bz + (r + .22 + .12 * math.sin(i * 7)) * math.sin(i * TAU / 44),
                .42 + .16 * math.sin(i * 5) ** 2, i * .37 % 1) for i in range(44)]
    for xm, zm, s0, ph in fl:
        dx, d_ = xm - bx, math.hypot(xm - bx, zm - bz)
        q = clamp((d_ - r) / .5)
        if q <= .02 or zm < z[0] * .72:
            continue
        px, py = S.pt(st, xm, zm)
        m = RS.ppm(st, py)
        if not -m < px < 2400 + m:
            continue
        s_ = m * size * s0 * (.45 + .55 * q)
        ln = (1 - q) * (60 if dx > 0 else -60)
        k.at(py, lambda px=px, py=py, s_=s_, ph=ph, ln=ln: F.flame(k.c, px, py, k.t + ph * 3, s_, heat, ln))
        if q < .55 and ph > .55:                                  # wisps of smoke where they go out
            k.at(py + .1, lambda px=px, py=py, m=m, ph=ph: F.smoke(k.c, px, py - .1 * m, k.t + ph * 2, m * .34))


# ------------------------------------------------------------------ action grammar (is_action) + anime FX
FXPT, SPEED = {"pt": None}, {"req": None}


def hit_age(k, i=0):
    h_ = AX.hits(k.a, k.dur)
    return k.u - h_[i][0] if len(h_) > i else -1.


def burst(k, x, y, h, kind=None):
    """impact burst + shock ring for this action's HITS at a world point (call every frame)."""
    for j, (uh, pw, kd) in enumerate(AX.hits(k.a, k.dur)):
        age = k.u - uh
        if -1 / FPS <= age < 8 / FPS:
            FXPT["pt"] = (x, y)
        _burst(k.c, x, y, h, age, kind or kd, pw, j * 13 + int(uh * 10))


COLS = {"spark": (1, .93, .62), "fire": (1, .55, .15), "glass": (.75, .95, 1), "debris": (.55, .55, .6), "choc": (.44, .21, .14)}


def _burst(c, x, y, h, age, kind, power, seed):
    if kind == "none" or age < 0 or age > .9:
        return
    rnd = random.Random(seed)
    fade = (1 - age / .9) ** 1.3
    for j in range(int(14 + 16 * power)):
        a = rnd.uniform(0, TAU)
        dist = rnd.uniform(.35, 1.) * (.55 + .6 * power) * h * (1 - math.exp(-age * 5)) * .9
        px, py = x + math.cos(a) * dist, y + math.sin(a) * dist * (.4 if kind == "dust" else 1)
        if kind == "dust":
            r = (.025 + .06 * age) * h * rnd.uniform(.7, 1.3)
            c.new_path(); c.arc(px, py - .02 * h, r, 0, TAU); c.set_source_rgba(.90, .86, .84, .6 * fade); c.fill()
        elif kind in ("debris", "choc"):
            c.save(); c.translate(px, py + .9 * h * age * age); c.rotate(a + age * 9); c.rectangle(-.02 * h, -.008 * h, .04 * h, .016 * h)
            c.set_source_rgba(*COLS[kind], fade); c.fill(); c.restore()
        else:
            ln = .06 * h * fade
            c.new_path(); c.move_to(px, py); c.line_to(px - math.cos(a) * ln, py - math.sin(a) * ln)
            c.set_source_rgba(*COLS.get(kind, (1, 1, 1)), fade); c.set_line_width(.008 * h); c.stroke()
    if age < .35:
        q = age / .35
        c.new_path(); I.ell(c, x, y, (.12 + .55 * q) * h * (.6 + .5 * power), (.05 + .22 * q) * h * (.6 + .5 * power))
        c.set_source_rgba(1, 1, 1, .7 * (1 - q)); c.set_line_width(.012 * h * (1 - q) + 1); c.stroke()


def speed(k, x, y, a=1., safe=260.):
    """radial speed lines toward a world point this frame (drawn on screen by overlay)."""
    SPEED["req"] = (x, y, a, safe)


def pulse(k, x, y, r, age, col="a8ecff", dur=.6):
    """expanding glow ring: a power goes out."""
    if 0 <= age < dur:
        q = age / dur
        k.post.append(lambda: _glow_ring(k.c, x, y, r * (.3 + 1.2 * eout(q)), (1 - q) ** 1.5, col))


def _glow_ring(c, x, y, r, a, col):
    for lw, aa in ((r * .12, .2), (r * .05, .5), (r * .018, 1.)):
        c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source_rgba(*I.C(col), aa * a); c.set_line_width(lw); c.stroke()


def fizzle(k, x, y, r, age, col="ffd76a", dur=.8, n=12):
    """a power dying: its sparks fall and grey out."""
    if not 0 <= age < dur:
        return

    def paint():
        q = age / dur
        for j in range(n):
            a = j * 2.4
            px, py = x + math.cos(a) * r * (.5 + .8 * eout(q)), y + math.sin(a) * r * .6 + r * 1.6 * q * q
            F.star(k.c, px, py, r * .16 * (1 - q), I.mix(I.C(col), (.55, .55, .6), q) if False else col)
    k.post.append(paint)


def fx_camera(cam, shot, u):
    cam = dict(cam)
    h_ = AX.hits(shot.action, shot.duration)
    if h_:
        dx, dy = AX.shake(shot.action, u, shot.duration)
        z = cam["z"]
        for uh, pw, _ in h_:
            age = u - uh
            if age >= 0:
                z *= 1 + .045 * pw * math.exp(-age * 5) * min(1, age * FPS / 2)
        cam["z"] = z; cam["cx"] += dx / z; cam["cy"] += dy / z
        cam["rot"] = cam.get("rot", 0.) + .004 * dx / 16
    for ut in AX.thumps(shot.action, shot.duration):
        if 0 <= u - ut < .5:
            cam["cy"] += -10 * math.sin((u - ut) * 18) * math.exp(-(u - ut) * 7) / cam["z"]
    return cam


def fx_overlay(c, shot, u, camera):
    req, SPEED["req"] = SPEED["req"], None
    if req:
        x, y, a, safe = req
        sx, sy = CM.world_to_screen(camera, x, y)
        K.B.speed_lines(c, CM.OW, CM.OH, sx, sy, a, safe * camera["z"], seed=int(u * 12) % 4)
    pt_, FXPT["pt"] = FXPT["pt"], None
    for j, (uh, pw, _) in enumerate(AX.hits(shot.action, shot.duration)):
        f = (u - uh) * FPS
        if not -.01 <= f < 7:
            continue
        sx, sy = CM.world_to_screen(camera, *pt_) if pt_ else (CM.OW / 2, CM.OH / 2)
        if pw >= .5 and f < 1.5:
            c.set_source_rgba(1, .98, .95, .30 * pw); c.paint()
        a = (1 - f / 7) * (.5 + .4 * pw)
        rnd = random.Random(j * 31 + 7)
        for _i in range(int(34 + 30 * pw)):
            ang = rnd.uniform(0, TAU)
            r0 = rnd.uniform(260, 420) * (1 + .1 * f)
            r1 = r0 + rnd.uniform(260, 760)
            c.new_path(); c.move_to(sx + math.cos(ang - .006) * r1, sy + math.sin(ang - .006) * r1)
            c.line_to(sx + math.cos(ang) * r0, sy + math.sin(ang) * r0); c.line_to(sx + math.cos(ang + .006) * r1, sy + math.sin(ang + .006) * r1)
            c.close_path(); c.set_source_rgba(1, 1, 1, a * rnd.uniform(.5, 1)); c.fill()


def screen_lines(c, t, a=.5, n=40, seed=2, vertical=False, up=False):
    """full-screen streaks (screen space) for whoosh / rewind / fall."""
    rnd = random.Random(seed)
    W_, H_ = CM.OW, CM.OH
    for _ in range(n):
        ln, v = rnd.uniform(160, 420), rnd.uniform(1800, 2600)
        c.new_path()
        if vertical:
            x = rnd.uniform(0, W_); y = (rnd.uniform(0, H_ * 1.3) + (-t if up else t) * v) % (H_ * 1.3) - 200
            c.move_to(x, y); c.line_to(x, y + ln)
        else:
            y = rnd.uniform(0, H_); x = (rnd.uniform(0, W_ * 1.3) - t * v) % (W_ * 1.3) - 240
            c.move_to(x, y); c.line_to(x + ln, y)
        c.set_source_rgba(1, 1, 1, a * rnd.uniform(.3, 1)); c.set_line_width(rnd.uniform(2, 5)); c.stroke()


def flash(k, age, dur=.25, col=(1, 1, 1), a=.85):
    if 0 <= age < dur:
        k.post.append(lambda: (k.c.set_source_rgba(*col, a * (1 - age / dur)), k.c.paint()))


# ------------------------------------------------------------------ camera
CAM = {}
FOLLOW = {}                                                 # action → (who, floor y, d, gait, share, kwargs): the camera travels with a walker
DEFAULT_PUSH = .05


def _curve(p, kind):
    return {"lin": lambda: p, "whip": lambda: 1 - (1 - p) ** 4, "crash": lambda: eout(seg(p, .65, 1.)), "late": lambda: ease(seg(p, .3, 1.))}.get(
        kind, lambda: ease(p))()


def camera_move(cam, shot, u):
    cam = dict(cam)
    p = clamp(u / max(shot.duration, 1e-3))
    fo = FOLLOW.get(shot.action)
    if fo:
        who, y, d, gait, share, kw = fo
        t0 = shot.start / FPS
        cam["cx"] += share * H(who, S.scale(shot.stage, y)) * (_trav(who, t0 + u, d, gait, **kw) - _trav(who, t0, d, gait, **kw))
    m = CAM.get(shot.action)
    if m is None:
        cam["z"] *= 1 + DEFAULT_PUSH * ease(p)
        return cam
    e = _curve(p, m.get("curve", "ease"))
    cam["z"] *= lerp(*m.get("z", (1., 1.)), e)
    cam["cx"] += lerp(*m.get("x", (0, 0)), e)
    cam["cy"] += lerp(*m.get("y", (0, 0)), e)
    if "rot" in m:
        cam["rot"] = cam.get("rot", 0.) + lerp(*m["rot"], e)
    if "shake" in m:
        a = m["shake"] * (1. if m.get("shake_flat") else p)
        cam["cx"] += a * math.sin(u * 53.) / cam["z"]; cam["cy"] += a * math.cos(u * 47.) / cam["z"]
    return cam


# ------------------------------------------------------------------ framing helpers (metres)
def XY(stage, xm, z):
    """floor point (px) of world (xm, z) metres."""
    return S.pt(stage, xm, z)


_FR = {"full": (1.30, .52), "knee": (.92, .60), "medium": (.74, .695), "close": (.52, .79), "head": (.42, .83)}


def FR(stage, xm, z, h=1.4, size="medium", dx=0., dy=0., k=1.):
    """camera (x, y, zoom) that frames a person of h metres standing at (xm, z). dx, dy in body heights; k = extra zoom."""
    x, y = S.pt(stage, xm, z)
    Hh = h * RS.ppm(stage, y)
    vis, cy = _FR[size]
    return x + dx * Hh, y - (cy - dy) * Hh, k * 1080 / (vis * Hh)


def on_floor(stage, xm, z):
    return S.pt(stage, xm, z)
