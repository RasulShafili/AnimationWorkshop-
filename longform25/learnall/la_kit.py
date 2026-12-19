"""learnall (COPY ANY POWER) shot kit — patterns copied from ninjavalley nv_kit (never imported).
Ctx (k.u/k.p shot time, k.lu/k.lp line time), act() = cast.draw + blink + mouth + rigs, walkers that travel,
moves (la_moves) with blink/mouth, the power halo / chime / burst for every COPY moment, action grammar
(la_action: anticipation → strike → impact flash + shake → hold), night/storm grade on the cast, inserts
(phone screens, TV news with lower thirds + ticker + viewer counter), bus passengers in the panes, rain, kite."""
import math
import random
from functools import lru_cache

import cairo
import numpy as np

from filmkit.core import FPS, speaking
import filmkit.core as CORE

import cast as CA
import sets as S
import la_sets as LS
import ifnlib as I
import acting as A
import emotion as E
import camera as CM
import motionqa as MQ
import la_moves as MV
import la_fx as FX
import la_action as AX
from la_sets import box, oval, poly, line, label, halo, grad as gradient, rect   # noqa: F401

H = CA.height
PPM = CA.PPM
ease, clamp = I.ease, I.clamp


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
        self.near = None
        self.post = []                                # FX drawn after the night grade (glows stay bright)

    def fg(self):
        if self.near:
            self.near()
            self.near = None


def seg(p, a, b):
    return I.clamp((p - a) / max(b - a, 1e-6))


def lerp(a, b, k):
    return a + (b - a) * k


def eout(x):
    x = I.clamp(x)
    return 1 - (1 - x) ** 3


def B(stage, x, y, z, act, size="full", dlg=False):
    """Beat tuple for CUTS. z = camera zoom (.8 = the whole 2400×1350 world)."""
    return stage, (x, y, z), size, act, dlg


# ------------------------------------------------------------------ people
SPEAKS_AS = dict(CA.SPEAKS_AS)
NO_BUBBLE = {"ANCHOR_M", "ANCHOR_F"}              # the news anchor talks on a TV (lower third), no bubble


def mouth_of(k, who):
    sh = k.shot
    if sh.dialogue and sh.line["who"] == SPEAKS_AS.get(who, who):
        return speaking(sh, k.t)
    if not sh.dialogue and sh.line["who"] == SPEAKS_AS.get(who, who) and sh.line["who"] in ("NEWS",):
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


def extra(k, i, x, floor, pose, scale=1., h_m=1.72):
    ch = CA.extra(i)
    p = dict(pose)
    p["blink"] = max(p.get("blink", 0), E.blink_track(k.t, i * 5 + int(x) % 7))
    return I.draw_char(k.c, ch, x, floor, CA.M(h_m) * scale, p, k.t)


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


def walk_to(k, h, x_end, d, speed=.9, t_stop=None, run=False):
    """Walker that ARRIVES at x_end at shot time t_stop (default: shot end), foot-locked (travel-driven).
    Returns (x, walking)."""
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
    """people height (px) at floor depth y on a stage (la_sets depth line)."""
    return LS.hs_at(S.split(stage)[0], y)


def sc_at(stage, y):
    """draw scale for any cast member standing at floor depth y (1.0 = the set's reference line)."""
    return hs(stage, y) / CA.M(1.76)


def crowd(k, xs, floor, scale, seed=0, d=None, emo="happy", phones=0, cheer=0., skip_cols=()):
    """A row of extras (greys/browns) at one depth; phones = share filming with a phone up; cheer 0..1."""
    rnd = random.Random(seed)
    for j, x in enumerate(xs):
        dd = d if d is not None else (1 if x < 1200 else -1)
        hm = rnd.uniform(1.6, 1.85)
        if rnd.random() < phones:
            pose = A.merge(idle(k, dd, emo), reach={"r" if dd > 0 else "l": (dd * .22, -.80)}, look=(dd * .3, -.2))
            rig = extra(k, j + seed, x, floor, pose, scale, hm)
            hx, hy = rig["hands"]["r" if dd > 0 else "l"]
            ph = .085 * CA.M(hm) * scale
            box(k.c, hx - ph * .28, hy - ph * .95, ph * .56, ph, "1d1f26", ph * .1, 1.5)
            box(k.c, hx - ph * .22, hy - ph * .88, ph * .44, ph * .78, "9fd3ff", ph * .06, 0)
        elif cheer and rnd.random() < cheer:
            extra(k, j + seed, x, floor, A.merge(A.cheer(k.t + j * .37, dd), emo="happy"), scale, hm)
        else:
            extra(k, j + seed, x, floor, A.merge(idle(k, dd, emo), look=(dd * .3, -.1)), scale, hm)


# ------------------------------------------------------------------ moves (la_moves) with blink + mouth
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
    for e in cast:                                   # rigs key = line speaker id (bubble)
        key = e.get("key") or e["who"]
        if key in k.rigs and SPEAKS_AS.get(key):
            k.rigs[SPEAKS_AS[key]] = k.rigs[key]
    return m


def mv(name, t, x, y, h, d=1, **kw):
    return MV.MOVES[name](t, x, y, h, d, **kw)


def hb(scale=1.):
    return CA.height("BEN") * scale


# ------------------------------------------------------------------ copy moment = halo + chime + burst
def copy_t(k, f_chime):
    """transform-clip time so the chime (t = 4 s) lands at fraction f_chime of the shot."""
    return 4.0 + (k.u - f_chime * k.dur)


def bars(k, rig, count, age=4., dad=0, shatter=None, h=None):
    """the power-bar halo over Ben's head (la_fx.halo), deferred after the grade so it glows."""
    def draw():
        hh = h or rig["h"]
        x, y, r = rig["head"]
        top = k.c.device_to_user(0, 0)[1] + 14                       # frame top in world coords (laC: no bars cut)
        need = (.104 + count * .079) * hh
        room = (y - r) - top
        if need > room > 0:
            hh *= max(.42, room / need)
        FX.halo(k.c, rig, count, t=age, dad=dad, shatter=shatter, h=hh)
    k.post.append(draw)


def burst(k, rig, form, tt):
    k.post.append(lambda: FX.burst(k.c, rig, form, tt))


# ------------------------------------------------------------------ grades
def tod(stage):
    name, _ = S.split(stage)
    base, _, _ = name.partition("+")
    _, _, t = base.partition(":")
    if not t:
        t = LS.split(name)[1]
    return t


GRADE = {"night": ("1a2250", .36), "storm": ("1a2448", .38), "dusk": ("3a2c5c", .16), "sunrise": ("ff9a5a", .05),
         "blackout": ("2a2450", .34)}


def begin_grade(k):
    st = k.shot.stage
    g = GRADE["blackout"] if ("blackout" in st or "crash" in st) else GRADE.get(tod(st))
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


@lru_cache(maxsize=4)
def near_surface(stage):
    im = S.layers(stage)["near"]
    if im.getbbox() is None:
        return None
    return _premul(im)


@lru_cache(maxsize=4)
def plate_surface(stage):
    return _premul(S.bake(stage))


def near(k, stage=None):
    sf = near_surface(stage or k.shot.stage)
    if sf is None:
        return
    def paint():
        k.c.set_source_surface(sf, 0, 0)
        k.c.paint()
    k.near = paint


def cover_with_set(c, stage, x0, y0, x1, y1, alpha=1.):
    """Redraw part of the baked plate over the cast (a body behind a wall / a gate / a window frame)."""
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    c.set_source_surface(plate_surface(stage), 0, 0); c.paint_with_alpha(alpha)
    c.restore()


def set_picture(c, stage, x, y, w, h, src=(0, 0, 2400, 1350)):
    """Part `src` of a baked plate into the box (x, y, w, h) — TV screens, phone videos."""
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


def mini(c, x, y, s, fn):
    """draw fn(c) scaled by s around (x, y) (a whole little scene on a screen), QA off."""
    with no_rec():
        c.save(); c.translate(x, y); c.scale(s, s); fn(c); c.restore()


# ------------------------------------------------------------------ in-world text: phone + TV
def text(c, s, x, y, size, col="ffffff", align="c", bold=True, font="Nunito"):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(s)
    dx = {"c": -e.x_advance / 2, "l": 0, "r": -e.x_advance}[align]
    c.move_to(x + dx, y + size * .35)
    c.set_source_rgb(*I.C(col))
    c.show_text(s)
    return e.x_advance


def phone_body(c, cx, cy, w, hgt, sleeve=True, thumb=None):
    """a portrait phone held in Ben's hand (blue hoodie sleeve) — screen rect returned."""
    if sleeve:
        poly(c, [(cx + w * .2, cy + hgt * .32), (cx + w * 1.5, cy + hgt * .85), (cx + w * 1.6, cy + hgt * 1.4),
                 (cx + w * .05, cy + hgt * 1.4)], "2879dc", 3)
        oval(c, cx + w * .32, cy + hgt * .36, w * .36, w * .3, "1b1820", 3)
    box(c, cx - w / 2, cy - hgt / 2, w, hgt, "16171d", w * .12, 4)
    sx, sy, sw, sh = cx - w * .44, cy - hgt * .45, w * .88, hgt * .9
    box(c, sx, sy, sw, sh, "0f1420", w * .08, 0)
    if thumb:
        oval(c, thumb[0], thumb[1], w * .17, w * .19, "1b1820", 3)
    return sx, sy, sw, sh


def call_screen(c, r, t, who="DAD", decline_k=0., missed=None):
    sx, sy, sw, sh = r
    gradient(c, sx, sy, sw, sh, "2a3b5e", "141a2b")
    text(c, "incoming call" if not missed else "", sx + sw / 2, sy + sh * .12, sw * .07, "b9c6e0", bold=False)
    oval(c, sx + sw / 2, sy + sh * .3, sw * .17, sw * .17, "5a6b8c", 3)
    text(c, "D", sx + sw / 2, sy + sh * .3, sw * .15, "ffffff")
    text(c, "DAD CALLING", sx + sw / 2, sy + sh * .47, sw * .1, "ffffff")
    if missed:
        box(c, sx + sw * .08, sy + sh * .56, sw * .84, sh * .1, "e0283c", 10)
        text(c, missed, sx + sw / 2, sy + sh * .61, sw * .075, "ffffff")
    for j, (lab, col) in enumerate((("DECLINE", "e0283c"), ("ACCEPT", "2fb36a"))):
        bx = sx + sw * (.27 + .46 * j)
        pulse = 1 + .06 * math.sin(t * 8) * (j == 0) * (1 - decline_k)
        oval(c, bx, sy + sh * .82, sw * .13 * pulse, sw * .13 * pulse, col, 3)
        text(c, lab, bx, sy + sh * .93, sw * .062, "ffffff")
    if decline_k > 0:                                    # the thumb slides to DECLINE, the screen goes dark
        c.set_source_rgba(0, 0, 0, clamp((decline_k - .55) / .45)); c.rectangle(sx, sy, sw, sh); c.fill()


def video_screen(c, r, views, title="COPY KID", t=0., scene=None):
    """a video player: picture (scene(c, box)), title, views counter."""
    sx, sy, sw, sh = r
    gradient(c, sx, sy, sw, sh, "f4f6fa", "e3e7ef")
    vx, vy, vw, vh = sx + sw * .04, sy + sh * .18, sw * .92, sw * .92 * 9 / 16
    box(c, vx, vy, vw, vh, "1d1f26", 6, 0)
    if scene:
        c.save(); c.rectangle(vx, vy, vw, vh); c.clip(); scene(c, (vx, vy, vw, vh)); c.restore()
    box(c, vx, vy + vh - 8, vw * (.2 + .6 * (t % 6) / 6), 8, "e0283c", 2, 0)
    text(c, title, sx + sw * .06, vy + vh + sh * .07, sw * .085, "1d1f26", "l")
    text(c, views + " views", sx + sw * .06, vy + vh + sh * .16, sw * .11, "e0283c", "l")
    for j in range(3):
        box(c, sx + sw * .06, vy + vh + sh * (.26 + .1 * j), sw * .88, sh * .07, "d5dae3", 8, 0)


def tv_frame(c, x, y, w, h, live=True, t=0., lower="", sub="", ticker="", viewers=None, breaking=False):
    """News TV (bezel + LIVE badge + lower third + crawling ticker + viewer counter) around a picture area."""
    c.save()
    c.new_path(); c.rectangle(x - 40, y - 40, w + 80, h + 80); c.rectangle(x, y, w, h)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(*I.C("1d1f26")); c.fill()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.rectangle(x - 40, y - 40, w + 80, h + 80); c.set_source_rgb(*I.C("3a3d48")); c.set_line_width(6); c.stroke()
    if live:
        box(c, x + 40, y + 36, 150, 58, "e0283c", 8)
        oval(c, x + 70, y + 65, 10 * (1 if int(t * 2) % 2 else .6), 10 * (1 if int(t * 2) % 2 else .6), "ffffff")
        text(c, "LIVE", x + 128, y + 66, 34, "ffffff")
    if viewers:
        box(c, x + w - 420, y + 36, 380, 58, "1d2a4a", 8)
        text(c, viewers, x + w - 230, y + 66, 30, "ffffff")
    if lower:                                           # lower third sits ABOVE the ticker band (bottom 14 %)
        ly = y + h * .86 - 118 if ticker else y + h - 150
        if breaking:
            box(c, x + 30, ly - 70, 260, 64, "e0283c", 4)
            text(c, "BREAKING", x + 160, ly - 38, 36, "ffffff")
        box(c, x + 30, ly, w - 60, 100, "ffffff", 6)
        box(c, x + 30, ly, 26, 100, "e0283c", 3)
        text(c, lower, x + w / 2, ly + 50, 56, "1d1f26")
    if ticker:
        FX.news_ticker(c, x, y, w, h, ticker + "   •   ", t)
    c.restore()


# ------------------------------------------------------------------ the bus passengers (cast layer in the panes)
def bus_kids(k, rear, y, angle, t, rosie=True, rosie_lean=0., scared=True, panes=None):
    """IFN kids in the bridge bus windows (la_sets_city.PANES, bus-local), clipped to each pane; Rosie (pink, buns)
    in ROSIE_PANE. Drawn with the bus's rotation; QA off (they are tiny and clipped)."""
    import la_sets_city as LC
    c = k.c
    rnd = random.Random(5)
    c.save(); c.translate(rear, y); c.rotate(angle)
    for i, (px, py, pw, ph) in enumerate(LC.PANES):
        if panes is not None and i not in panes:
            continue
        if i in (2,):                                    # one empty pane (reads real)
            continue
        c.save(); c.rectangle(px, py, pw, ph); c.clip()
        hx = px + pw / 2 + rnd.uniform(-8, 8)
        is_rosie = rosie and i == LC.ROSIE_PANE
        hgt = 158 if is_rosie else rnd.uniform(132, 150)
        fl = py + 70 + .85 * hgt - (rosie_lean * 30 if is_rosie else 0)
        emo = "scared" if scared else "happy"
        pose = dict(emo=emo, face=rnd.uniform(-.5, .5), blink=E.blink_track(t, i * 3),
                    look=(rnd.uniform(-.4, .4), .2), la=(.35, .3), ra=(-.35, -.3))
        with no_rec():
            if is_rosie:
                pose.update(face=.5, look=(.6, .1))
                CA.draw(c, "ROSIE", hx, fl, pose, t, hgt / CA.height("ROSIE"))
            else:
                I.draw_char(c, CA.extra(i + 2), hx, fl, hgt, pose, t)
        c.restore()
        line(c, [(px + 3, py + 3), (px + pw - 3, py + 3)], "e1ffff", 2, .5)        # glass glint on top
    c.restore()


# ------------------------------------------------------------------ weather / light (screen space)
def rain_screen(c, t, n=220, a=.32, seed=3, wind=.32):
    rnd = random.Random(seed)
    c.save()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(n):
        x0, sp = rnd.uniform(-200, 2100), rnd.uniform(1500, 2100)
        y = (rnd.uniform(0, 1300) + t * sp) % 1300 - 110
        x = x0 + y * wind
        ln = rnd.uniform(30, 60)
        c.move_to(x, y); c.line_to(x + ln * wind, y + ln)
        c.set_source_rgba(.85, .92, 1, a * rnd.uniform(.5, 1)); c.set_line_width(rnd.uniform(1.4, 2.6)); c.stroke()
    c.restore()


def lightning_flash(c, t, times, a=.55):
    for t0 in times:
        age = t - t0
        if 0 <= age < .25:
            c.set_source_rgba(.85, .9, 1, a * (1 - age / .25) * (1 if int(age * 30) % 3 else .4)); c.paint()


def kite(c, x, y, state="", s=1., ang=0.):
    import la_sets_town as LT
    c.save(); c.translate(x, y); c.rotate(ang); LT.kite(c, 0, 0, state, s); c.restore()


def kite_sky(c, x, y, s, t, string_to=None):
    """the rebuilt red kite flying (both halves red), tail fluttering, string to a hand."""
    sway = math.sin(t * 1.3) * .08
    c.save(); c.translate(x, y); c.rotate(sway); c.scale(s, s)
    top, left, right, bottom = (0, -144), (-168, 0), (168, 0), (0, 212)
    poly(c, [top, right, bottom], "d2243f", 3)
    poly(c, [top, left, bottom], "f33b46", 3)
    line(c, [left, right], "edbf79", 5); line(c, [top, bottom], "dfa662", 5)
    pts = [(0, 212 + 40 * i, ) for i in range(8)]
    line(c, [(math.sin(t * 5 + i * .9) * 22 * (i / 7), py) for i, (_, py) in enumerate(pts)], "956148", 3)
    for i in (2, 4, 6):
        px = math.sin(t * 5 + i * .9) * 22 * (i / 7)
        poly(c, [(px - 16, pts[i][1] - 6), (px + 16, pts[i][1] + 6), (px + 16, pts[i][1] - 6), (px - 16, pts[i][1] + 6)],
             "ffbe45", 1)
    c.restore()
    if string_to:
        line(c, [(x, y + 40 * s), ((x + string_to[0]) / 2, (y + string_to[1]) / 2 + 60), string_to], "f4efe6", 2, .8)


# ------------------------------------------------------------------ action grammar (la_action HITS)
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
            l = .06 * h * fade
            c.new_path(); c.move_to(px, py); c.line_to(px - math.cos(a) * l, py - math.sin(a) * l)
            col = (1, .93, .62) if kind == "spark" else (.75, .95, 1)
            c.set_source_rgba(*col, fade); c.set_line_width(.007 * h); c.stroke()
    if age < .35:
        k_ = age / .35
        c.new_path(); I.ell(c, x, y, (.12 + .55 * k_) * h * (.6 + .5 * power), (.05 + .22 * k_) * h * (.6 + .5 * power))
        c.set_source_rgba(1, 1, 1, .7 * (1 - k_)); c.set_line_width(.012 * h * (1 - k_) + 1); c.stroke()


def fx_camera(cam, shot, u):
    hs_ = AX.hits(shot.action, shot.duration)
    if not hs_:
        return cam
    cam = dict(cam)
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
    """full-screen motion lines for chase / sprint shots."""
    rnd = random.Random(seed)
    for j in range(n):
        y = rnd.uniform(0, 1080)
        x = (rnd.uniform(0, 2400) - t * rnd.uniform(1800, 2600)) % 2400 - 240
        ln = rnd.uniform(160, 420)
        c.new_path(); c.move_to(x, y); c.line_to(x + ln, y)
        c.set_source_rgba(1, 1, 1, a * rnd.uniform(.3, 1)); c.set_line_width(rnd.uniform(2, 5)); c.stroke()


# ------------------------------------------------------------------ seats, props
def sit_at(k, who, stage, key, d=1, over=None, scale=None):
    """Seat `who` on a plate seat (MARKS seats/seat_floors): hips ON the seat, feet on the floor under it."""
    mk = S.marks(stage)
    sx, sy = mk["seats"][key]
    fl = mk.get("seat_floors", {}).get(key, mk["floor_y"])
    sc = scale or sc_at(stage, fl)
    h = CA.height(who) * sc
    x = sx + d * .133 * h
    p = MV.seated(d)
    p["seat_contact"] = 1.
    if over:
        p.update(over)
    MV._mq_seat(k.c, sx - .16 * h, sx + .14 * h, fl - I.SEAT_HEIGHT * h)
    return act(k, who, x, fl, p, sc)


def ball(c, x, y, r, rot=0.):
    """soccer ball (white with black pentagons), rotating."""
    oval(c, x, y, r, r, "ffffff", max(2, r * .08))
    for j in range(5):
        a = rot + j * math.tau / 5
        px, py = x + math.cos(a) * r * .62, y + math.sin(a) * r * .62
        poly(c, [(px + math.cos(a + i * math.tau / 5) * r * .2, py + math.sin(a + i * math.tau / 5) * r * .2)
                 for i in range(5)], "1d1f26", 0, 1, out=False)
    poly(c, [(x + math.cos(rot + i * math.tau / 5 + .6) * r * .25, y + math.sin(rot + i * math.tau / 5 + .6) * r * .25)
             for i in range(5)], "1d1f26", 0, 1, out=False)


def cereal_bowl(c, x, y, s, full=1.):
    """red cereal bowl held at its centre (x, y), s = Ben height (px)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-.088, -.03); c.curve_to(-.084, .052, .084, .052, .088, -.03)
    I.fill_line(c, I.C("ed4957"), .005, I.C("682434"))
    I.ell(c, 0, -.03, .088, .023)
    I.fill_line(c, I.C("fff7d9"), .004, I.C("9d3941"))
    if full:
        for i in range(int(14 * full)):
            I.ell(c, .06 * math.cos(i * 2.4), -.03 + .011 * math.sin(i), .008, .006)
            I.fill_line(c, I.C(("faa923", "f25160", "88c548")[i % 3]), .002, I.C("ab5620"))
    c.restore()


def spoon(c, a, b, s):
    line(c, [a, b], "42546a", .021 * s); line(c, [a, b], "d8ebfc", .012 * s)
    oval(c, b[0], b[1], .026 * s, .01 * s, "e8f5ff", 2)


def flakes(c, x, y, s, age, n=16, seed=4):
    """cereal flying out of a bowl (gravity), age seconds since the spill."""
    rnd = random.Random(seed)
    for i in range(n):
        vx, vy = rnd.uniform(-1, 1) * .9 * s, -rnd.uniform(.6, 1.4) * s
        px, py = x + vx * age, y + vy * age + 1.6 * s * age * age
        oval(c, px, py, .012 * s, .009 * s, ("faa923", "f25160", "88c548")[i % 3], 1.5)


def dog_bowl(c, x, y, s=1.):
    oval(c, x, y, 54 * s, 14 * s, "3f7fbf", 3); oval(c, x, y - 8 * s, 44 * s, 9 * s, "b8743c", 2)
    label(c, "REX", x, y + 4 * s, 15 * s, "ffffff")


def phone_held(c, rig, lab, s, screen="2a3b5e", glow=True, face=False):
    """a phone in a hand (rig hand lab), s = person height (px)."""
    hx, hy = rig["hands"][lab]
    w, hh = .06 * s, .1 * s
    box(c, hx - w / 2, hy - hh * .85, w, hh, "1d1f26", w * .15, 1.5)
    box(c, hx - w * .4, hy - hh * .8, w * .8, hh * .82, screen, w * .1, 0)
    if glow:
        halo(c, hx, hy - hh * .4, w * 1.6, hh * 1.1, "9fd3ff", .25)


def touch_copy(k, x, floor, sc, d, target, form, count, f_chime=.3, emo=None, extra_pose=None):
    """COPY by touch: Ben's near hand ON the target point, chime at f_chime of the shot (light pulls in, burst),
    the body changes (form blend), the new bar fills (count = bars incl. the new one)."""
    tt = copy_t(k, f_chime)
    h = CA.height("BEN") * sc
    kk = ease(seg(tt, 3.35, 4))
    reach = A.to_reach(x, floor, h, target)
    lab = "r" if d < 0 else "l"
    p = A.merge(idle(k, d, emo or ("focused" if tt < 4 else "shock")), reach={lab: reach},
                look=(.8 * d, -.2), motion_yaw=.7 * d, form=form, blend=kk)
    if extra_pose:
        p.update(extra_pose)
    rig = act(k, "BEN", x, floor, p, sc)
    burst(k, rig, form, tt)
    bars(k, rig, count, age=tt)
    return rig


def underwater_bg(c, t):
    """murky-blue river water from inside: light shafts, floating particles, weed at the bottom."""
    gradient(c, 0, 0, 2400, 1350, "3fa5b8", "123a5c")
    for j in range(6):
        x = 200 + j * 420 + 60 * math.sin(t * .5 + j)
        poly(c, [(x, 0), (x + 140, 0), (x + 380, 1350), (x + 160, 1350)], "bff4ff", 0, .07, out=False)
    rnd = random.Random(3)
    for j in range(60):
        x, y = rnd.uniform(0, 2400), (rnd.uniform(0, 1350) - t * 40 * rnd.uniform(.5, 1.5)) % 1350
        oval(c, x, y, 3, 3, "dff8ff", 0, .5, out=False)
    for x in range(-40, 2500, 110):
        ph = math.sin(t * 1.4 + x * .02) * 30
        line(c, [(x, 1350), (x + ph * .5, 1220), (x + ph, 1120)], "2f6f4a", 12, .8)


def on_hands(k, who="BEN"):
    """redraw only the hand balls of `who` on top (after a held prop) — never the whole arm."""
    MV.on_top(k.c, k.rigs, who, ("l", "r"))
