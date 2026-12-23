"""Say No, harbour 3/4: three hundred people on the harbour steps (6 rows). Everybody is a cached picture that is moved, leaned and swapped.

cues = "smile_wave"  or  [(0, "smile_wave"), (1.2, "smile_still"), (2.0, "shock"), (3.4, "run_help")]    (seconds in the shot)
    smile_wave   mouths smile, one hand waves; eyes are open and do not smile, tears run
    smile_still  the same faces, arms down (also for the second in which the smiles go out: smile_still -> shock)
    shock        smiles gone: open mouths, hands at the head
    run_help     a third run (left and right, with ropes, lifebelts, lamps), the others stop at the railing: throw, hold lamps up, point, shout
    none         no people (day, morning, fishing)"""
from collections import OrderedDict
from functools import lru_cache

from sn_harbour_sea import *
from sn_harbour_sea import _fill, _path          # noqa: F401
import la_cast as C
import la_moves as M

STATES = ("smile_wave", "smile_still", "shock", "run_help", "none")
STEP = 1.45
CACHE_MB = 170
_cache, _bytes = OrderedDict(), [0]
RUN_N = 6


def pool(seed=0, n=40):
    """mixed skin, hair and coats; no blue (only Ben)"""
    key = f"SNH_{seed}_{n}_"
    rng = random.Random(seed)
    bases = C.crowd(n, seed + 5, ("adult", "elder", "adult", "teen", "adult", "kid", "adult"))

    def deck(cols):
        q = (list(cols) * (n // len(cols) + 1))[:n]; rng.shuffle(q); return q
    skin, hair = deck(("ffe4cb", "ffdab8", "df9e70", "a46547", "f1c7a3")), deck(("201925", "f1c66b", "ad4027", "42302b", "17151e", "bcb6bb", "dc773b", "72432a"))
    tops = deck(("be4b48", "e9aa38", "699447", "92538b", "308267", "e27344", "793a55", "a8b846", "604368", "e58b97", "85613d", "d8cdb4", "6a6f63"))
    for i, b in enumerate(bases):
        if key + str(i) not in C.CAST:
            C.add(key + str(i), b, top=tops[i], skin=skin[i], hair_col=hair[i])
    return [key + str(i) for i in range(n)]


@lru_cache(maxsize=None)
def habit(who, salt=""):
    return random.Random("habit" + who + salt).random()


def role(who):
    """what somebody does in run_help after running (or at once)"""
    k = habit(who, "role")
    return "throw" if k < .22 else "belt" if k < .40 else "lamp" if k < .66 else "point" if k < .82 else "shout"


def runs(who):
    return habit(who, "run") < .45


def tears(c, r, k=1., both=True):
    """two tracks of tears from the eyes down the cheeks: the smile is not theirs"""
    hx, hy, R_ = r["head"][:3]
    yaw = math.sin(r.get("yaw", 0.)) * .35
    for s in (-1, 1):
        x = hx + (s * .40 + yaw) * R_; y0, y1 = hy + .30 * R_, hy + (.30 + .52 * k) * R_
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w, col, a in ((.13, "4f8fc0", .75), (.085, "c9efff", 1.)):
            c.new_path(); c.move_to(x, y0); c.curve_to(x + s * .05 * R_, y0 + .12 * R_, x + s * .02 * R_, y1 - .12 * R_, x + s * .05 * R_, y1)
            c.set_source_rgba(*I.C(col), a); c.set_line_width(w * R_); c.stroke()
        oval(c, x + s * .05 * R_, y1, .075 * R_, .095 * R_, "dff6ff", 0, out=False)


def grin(c, r, skin=None, wide=1., col="5a1f2a"):
    """the smile that was ordered: a wide bow of teeth, drawn over the mouth. Same shape on every face of the town."""
    hx, hy, R_ = r["head"][:3]
    yaw = r.get("yaw", 0.); x = hx + math.sin(yaw) * .42 * R_; y = hy + .50 * R_; w = .46 * R_ * wide * (.55 + .45 * math.cos(yaw)); h = .27 * R_
    if skin:
        oval(c, x, y + .03 * R_, w * .62, h * .62, skin, 0, out=False)
    c.new_path(); c.move_to(x - w, y - .10 * R_); c.curve_to(x - w * .5, y + .02 * R_, x + w * .5, y + .02 * R_, x + w, y - .10 * R_); c.curve_to(x + w * .62, y + h * 1.12, x - w * .62, y + h * 1.12, x - w, y - .10 * R_); c.close_path()
    c.set_source_rgb(*I.C("fffdf6")); c.fill_preserve(); c.set_source_rgb(*I.C(col)); c.set_line_width(max(1.1, .055 * R_)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.new_path(); c.move_to(x - w * .74, y + .10 * R_); c.curve_to(x - w * .3, y + .16 * R_, x + w * .3, y + .16 * R_, x + w * .74, y + .10 * R_); c.set_line_width(max(.7, .025 * R_)); c.stroke()
    for s in (-1, 1):                                                # the cheeks are pulled up
        c.new_path(); c.move_to(x + s * w * 1.02, y - .17 * R_); c.curve_to(x + s * w * 1.16, y - .12 * R_, x + s * w * 1.16, y - .04 * R_, x + s * w * 1.05, y + .0 * R_); c.set_line_width(max(.8, .035 * R_)); c.stroke()


def forced(p, k=0.):
    """the forced smile of the whole town: sad eyes that stay open; grin() and tears() are painted over it.
    For anybody in the film: over=HB.forced, after=lambda c, r: (HB.grin(c, r), HB.tears(c, r))"""
    p.update(emo="sad", blink=0., look=(0., .12), mouth=0., smile_forced=1)
    return p


def _pose(state, i, who):
    """(pose, thing in the hand)"""
    if state == "smile_wave":
        p = M.pose("wave", 0., 1, who)
        w = C.CAST[who]["body"]["shoulder_w"] * .5; g = M.legs(who)
        up = (-1, -.35, .35, 1)[i]
        lab = "r" if habit(who, "hand") < .6 else "l"; s = 1 if lab == "r" else -1
        p = M.pose("idle", 0., 1, who)
        p["reach"] = {**p.get("reach", {}), lab: (s * (w + .13 + .045 * up), g["sh_y"] - .22 + .02 * abs(up))}
        p.pop("elbows", None)
        return M.fit(forced(p, 1), who), None
    if state == "smile_still":
        return M.fit(forced(M.pose("idle", 0., 1, who)), who), None
    if state == "shock":
        if habit(who, "sh") < .30:
            p = M.pose("hands_on_head", 0., 1, who)
        else:
            p = M.pose("idle", 0., 1, who)
        p.update(emo="shock" if habit(who, "e") < .55 else "scared", mouth=.75, blink=0.)
        return M.fit(p, who), None
    if state == "run":
        p = M.pose("run", i / RUN_N * run_period(who), 1, who); p.update(emo="scared", mouth=.45)
        return p, {0: "belt", 1: "rope", 2: "lamp"}.get(int(habit(who, "carry") * 5))
    rl = state
    p = M.pose("idle", 0., 1, who); g = M.legs(who); w = C.CAST[who]["body"]["shoulder_w"] * .5
    p.update(emo="scared" if habit(who, "e") < .6 else "focused", mouth=.5)
    reach = dict(p.get("reach", {})); p.pop("elbows", None)
    if rl == "throw":
        a = (0, .5, 1)[i]; reach["r"] = (w + .10 + .12 * a, g["sh_y"] - .16 + .22 * a); reach["l"] = (-w * .2, g["sh_y"] + .22)
    elif rl == "belt":
        a = (0, .5, 1)[i]; reach.update(r=(w + .06, g["sh_y"] + .12 - .10 * a), l=(-w + .10, g["sh_y"] + .14 - .10 * a))
    elif rl == "lamp":
        reach["r"] = (w + .12, g["sh_y"] - .20 + (0, .015, .03)[i])
    elif rl == "point":
        reach["r"] = (w + .22, g["sh_y"] - .02 + (0, .02, .04)[i]); p["mouth"] = .8
    else:
        reach.update(r=(w * .95, g["head_y"] + .10), l=(-w * .95, g["head_y"] + .10)); p.update(mouth=(.5, .75, 1.)[i], emo="shout")
    p["reach"] = reach
    return M.fit(p, who), rl if rl in ("throw", "belt", "lamp") else None


@lru_cache(maxsize=None)
def run_period(who):
    """seconds of one full stride pair of M "run" (found from the pose itself)"""
    base = M.pose("run", 0., 1, who)["ankles"]
    best = (9e9, .6)
    for i in range(16, 60):
        a = M.pose("run", i / 50, 1, who)["ankles"]
        e = sum(math.dist(a[k], base[k]) for k in "lr")
        if e < best[0] - 1e-6:
            best = (e, i / 50)
    return best[1]


def rope_coil(c, x, y, m):
    for k in range(3):
        c.save(); c.translate(x, y + .10 * m); c.scale(1 - .12 * k, 1.35 - .16 * k); c.new_path(); c.arc(0, 0, .12 * m, 0, TAU); c.restore()
        c.set_source_rgb(*I.C("4a3320")); c.set_line_width(.05 * m); c.stroke_preserve(); c.set_source_rgb(*I.C("e2c48c")); c.set_line_width(.032 * m); c.stroke()


def belt(c, x, y, r):
    """lifebelt with a real hole"""
    for lw, col in ((.50 * r, "5a2015"), (.40 * r, "f06a3a")):
        c.new_path(); c.arc(x, y, r * .76, 0, TAU); c.set_source_rgb(*I.C(col)); c.set_line_width(lw); c.stroke()
    for k in range(4):
        a = k * TAU / 4 + TAU / 8 - .26; c.new_path(); c.arc(x, y, r * .76, a, a + .52); c.set_source_rgb(*I.C("fff6ea")); c.set_line_width(.40 * r); c.stroke()


def lantern(c, x, y, m):
    line(c, ((x, y), (x, y + .07 * m)), "2b2a33", .02 * m)
    S.box(c, x - .07 * m, y + .07 * m, .14 * m, .19 * m, "ffe9a0", .02 * m, max(1, .014 * m)); rect(c, x - .085 * m, y + .055 * m, .17 * m, .035 * m, "3a3f4a"); rect(c, x - .085 * m, y + .245 * m, .17 * m, .03 * m, "3a3f4a")
    return x, y + .16 * m


def _tint(a, tod, spots=()):
    g = LIGHT[tod]
    if g["mul"] == (1, 1, 1):
        return
    f = a.astype(np.float32); al = f[..., 3:4] / 255
    new = f[..., :3] * np.array(g["mul"][::-1], np.float32) + 255 * np.array(g["add"][::-1], np.float32) * al
    if g["lamps"]:
        new = new * .86 + .14 * f[..., :3] * np.array((.72, .9, 1.08), np.float32)          # the lamps on the wall warm them a little
        yy, xx = np.ogrid[:a.shape[0], :a.shape[1]]
        for x, y, r, k in spots:                                                             # face and lamp keep more light
            w = (np.clip(1.25 - np.hypot((xx - x).astype(np.float32), (yy - y).astype(np.float32)) / r, 0, 1) * k).astype(np.float32)[..., None]
            new = new * (1 - w) + f[..., :3] * w
    a[..., :3] = np.clip(np.minimum(new, f[..., 3:4]), 0, 255).astype(np.uint8)


def size(px):
    return STEP ** math.ceil(math.log(max(px, 16), STEP) - .02)


def _put(key, val):
    _cache[key] = val; _bytes[0] += val[0].get_width() * val[0].get_height() * 4
    while _bytes[0] > CACHE_MB * 1e6 and len(_cache) > 8:
        o = _cache.popitem(last=False)[1]; _bytes[0] -= o[0].get_width() * o[0].get_height() * 4
    return val


PX_MAX = 900.                                                   # sharper than the screen is a waste: close-ups ran out of memory


def sprite(who, state, i, px, tod):
    """(surface, ax, ay, H, lamp point or None): one person px high"""
    key = who, state, i, round(px, 1), tod
    if key in _cache:
        _cache.move_to_end(key); return _cache[key]
    w_, h_ = int(1.9 * px) + 6, int(1.85 * px) + 6
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w_, h_); c = cairo.Context(sf)
    p, thing = _pose(state, i, who)
    p = dict(p, no_shadow=True, _cape=False)
    x0, y0, m = w_ / 2, h_ - .14 * px, px / C.height(who, 1.) * C.PPM
    mq = C._mq(); rec = getattr(mq, "_rec", None) if mq else None
    if rec is not None:
        mq._rec = None
    lamp = None; spots = []
    try:
        r = C.draw(c, who, x0, y0, p, 0., px / C.height(who, 1.))
        spots.append((*r["head"][:2], r["head"][2] * 1.05, .34))
        if state.startswith("smile"):
            grin(c, r, C.CAST[who]["skin"])
        if state.startswith("smile") and habit(who, "tear") < .7:
            tears(c, r, .6 + .4 * habit(who, "t2"))
        hx, hy = r["hands"]["r"][:2]
        if thing == "lamp":
            u, v = lantern(c, hx, hy, m); lamp = (u - x0, v - y0); spots.append((u, v, .16 * m, 1.))
        elif thing in ("rope", "throw"):
            rope_coil(c, *(r["hands"]["l"][:2] if thing == "throw" else (hx, hy)), m)
        elif thing == "belt":
            lx, ly = r["hands"]["l"][:2]
            u, v = ((hx + lx) / 2, (hy + ly) / 2) if state == "belt" else (hx, hy + .12 * m)
            belt(c, u, v, .24 * m)
    finally:
        if rec is not None:
            mq._rec = rec
    sf.flush()
    a = np.ndarray((h_, sf.get_stride() // 4, 4), np.uint8, sf.get_data())
    ys, xs = np.nonzero(a[..., 3].any(axis=1))[0], np.nonzero(a[..., 3].any(axis=0))[0]
    a0, a1, b0, b1 = int(xs[0]), int(xs[-1]) + 1, int(ys[0]), int(ys[-1]) + 1
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, a1 - a0, b1 - b0)
    b = np.ndarray((b1 - b0, out.get_stride() // 4, 4), np.uint8, out.get_data()); b[:, :a1 - a0] = a[b0:b1, a0:a1]
    _tint(b, tod, [(x - a0, y - b0, r_, k) for x, y, r_, k in spots]); out.mark_dirty()
    return _put(key, (out, x0 - a0, y0 - b0, px, lamp))


def paint(c, q, x, y, h, d=1, sway=0., a=1.):
    sf, ax, ay, H_, _ = q
    s = h / H_
    c.save(); c.transform(cairo.Matrix(s * d, 0, -sway * s, s, x, y)); c.set_source_surface(sf, -ax, -ay); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(a); c.restore()


def cue_list(cues):
    out = [(0., cues or "smile_wave")] if isinstance(cues, str) or cues is None else [(float(q[0]), q[1]) for q in cues]
    for _, s in out:
        if s not in STATES:
            raise ValueError(f"crowd state {s!r}: use {STATES}")
    return out


SPREAD = dict(smile_wave=.6, smile_still=.45, shock=.8, run_help=1.3)     # how long until the last one has changed


class Crowd:
    """n people in `rows` rows; the same people at the same places in every camera and every cut (seed)"""
    def __init__(self, n=300, rows=6, seed=2):
        rnd = random.Random(seed * 31 + 7)
        names, k = pool(seed), 0
        rnd.shuffle(names)
        self.rows = []
        per = math.ceil(n / rows)
        a, b = STEP_X[0] + .2, STEP_X[1] - .3
        for j in range(rows - 1, -1, -1):                       # far to near
            d = -.55 if j == 0 else -.9 - STEP_D * (j - 1) - STEP_D * .55
            ppl = []
            for i in range(per):
                x = a + (b - a) * (i + (.75 if j % 2 else .25) + rnd.uniform(-.16, .16)) / per
                if j == 0 and any(abs(x - l) < .22 for l in LAMPS):
                    x += .3
                who = names[k % len(names)]; k += 1
                ppl.append(dict(who=who, x=x, d=d + rnd.uniform(-.10, .10), h=WALL_H + STEP_H * j, lag=rnd.random(), ph=rnd.random() * 9, f=1 if x < 0 else -1,
                                go=rnd.choice((-1, 1)) * rnd.uniform(3.5, 9.5), wait=rnd.random()))
            for q in ppl:                                        # nobody runs off the end of his step
                q["go"] = min(b, max(a, q["x"] + q["go"])) - q["x"]
                if abs(q["go"]) < 1.5:
                    q["go"] = -math.copysign(5., q["x"])
            self.rows.append(dict(j=j, d=d, ppl=ppl))
        self.n = sum(len(r["ppl"]) for r in self.rows)

    def state(self, q, cl, t):
        """(state, seconds since) of one person"""
        name, t0 = cl[0][1], -99.
        for s, st in cl[1:]:
            s += q["lag"] * SPREAD.get(st, .5)
            if t >= s:
                name, t0 = st, s
        return name, t - t0

    def place(self, q, name, u):
        """x of the person (runners move)"""
        if name != "run_help" or not runs(q["who"]):
            return q["x"], None
        v = 3.1 * C.height(q["who"], 1.) / C.PPM / 1.5
        T = abs(q["go"]) / v
        s = min(1., max(0., u / T)) if u < 50 else 1.
        return q["x"] + q["go"] * s, (1 if q["go"] > 0 else -1) if s < 1 else None

    def draw(self, c, lens, cues, t, tod, rows=99):
        cl = cue_list(cues)
        a, _ = c.user_to_device_distance(1, 0); zoom = max(.2, abs(a))
        x0, y0, x1, y1 = c.clip_extents()
        lights = []
        for r in self.rows:
            if r["j"] >= rows:
                continue
            for q in r["ppl"]:
                name, u = self.state(q, cl, t)
                if name == "none":
                    continue
                x, run = self.place(q, name, u)
                X, Y = lens.pt(x, q["h"], q["d"]); h = lens.m(q["d"]) * C.height(q["who"], 1.) / C.PPM
                if not (x0 - h < X < x1 + h and y0 < Y + .2 * h and Y - 1.7 * h < y1):
                    continue
                px = min(size(h * zoom), PX_MAX); f = q["f"]; sway = .010 * math.sin(TAU * .22 * t + q["ph"] * 5); i = 0
                st = name
                if name == "smile_wave":
                    i = round((1.5 + 1.5 * math.sin(TAU * (.55 + .2 * q["lag"]) * t + q["ph"])))
                elif run:
                    st, f = "run", run; i = int((t + q["ph"]) / run_period(q["who"]) * RUN_N) % RUN_N; sway = 0
                elif name == "run_help":
                    st = role(q["who"]); i = min(2, int(1.5 + 1.5 * math.sin(2.6 * t + q["ph"]))); f = 1 if x < 0 else -1
                elif name == "shock":
                    Y += .03 * h * math.sin(math.pi * min(1, u / .25)) * -1
                s = sprite(q["who"], st, i, px, tod)
                paint(c, s, X, Y, h, f, sway)
                if s[4]:
                    lights.append((X + f * s[4][0] * h / s[3], Y + s[4][1] * h / s[3], h))
        for x, y, h in lights:
            glow(c, x, y, .42 * h, "ffd070", .34)
        return lights

    def heads(self, lens, cues="smile_wave", t=0., row=0):
        """[(x, y, R)] of the front row(s) for bubble_avoid"""
        out = []
        for r in self.rows:
            if r["j"] <= row:
                for q in r["ppl"]:
                    h = lens.m(q["d"]) * C.height(q["who"], 1.) / C.PPM; X, Y = lens.pt(q["x"], q["h"], q["d"]); out.append((X, Y - .84 * h, .16 * h))
        return out

    def share(self, state, cues, t):
        """share of the crowd that is in `state` at second t (to time the 'smiles go out' beat)"""
        cl = cue_list(cues); ppl = [q for r in self.rows for q in r["ppl"]]
        return sum(self.state(q, cl, t)[0] == state for q in ppl) / len(ppl)
