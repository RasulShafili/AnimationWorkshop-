"""No Look: the crowd of thirty thousand. Near rows = single cached people, far rows = cached clumps of five. Everything is a cached picture that
is only moved, sheared and swapped, so a full hill costs a fraction of a second per frame.

    sea = Sea(cam, zs=(4.6, 95), hw=lambda z: 1.15 * z, seed=3)         # rows between two distances, half width in metres
    sea.draw(c, t, cues, tod)                                          # or sea.items(c, t, cues, tod) -> [(feet_y, paint)]
cues   "look"  or  [(0, "look"), (1.4, "shut", dict(at=(0, 5), speed=22))]: the change starts at world point `at` (xm, z) and runs out with
       `speed` m/s; without the dict everybody changes within half a second. dict(from_="far"/"left"/"right") = a front that crosses the hill.
states look    heads up, mouths open, every fourth holds a phone up (its light is on)      EYES OPEN
       watch   looks at the stage                                                          EYES OPEN
       laugh   laughs at the stage                                                         EYES OPEN
       flap    flaps the arms at him, mean and fast                                         EYES OPEN
       shut    eyes closed; one in seven covers them with the hands; phones down
       shutsmile  the same with a smile (they feel the wind)
       slow    slow big arm beats = thank you                                               EYES OPEN
wind   None or fn(t) -> (xm, z, radius m, strength 0..1.5): hair streams near that point; or a number for everybody
solo   [(xm, z, state or cues)]: the person nearest to that point does something else (one man flaps)
skip   [(xm, z, radius)]: free places for people of the shot"""
import math
import random
from collections import OrderedDict
from functools import lru_cache

import cairo
import numpy as np

import la_cast as C
import la_moves as M
import la_moves_extra as X
import nl_fest_core as F

TAU = math.tau
OPEN = {"look", "watch", "laugh", "flap", "slow"}
CYCLE = dict(laugh=.95, flap=.35, slow=2.6)               # seconds of one full beat; every other state is one picture that sways and leans
POSES = dict(laugh=(3, 2), flap=(4, 3), slow=(9, 5))     # pictures from "down" to "up" (played there and back): people over 170 px, smaller ones
STEP = 1.45                                            # sprite sizes grow by this factor
CLUMP_PX = 62                                          # people smaller than this on screen come in clumps of five
CACHE_MB = 230
_cache, _bytes = OrderedDict(), [0]


def _put(key, val, n):
    _cache[key] = val; _bytes[0] += n
    while _bytes[0] > CACHE_MB * 1e6 and len(_cache) > 8:
        old = _cache.popitem(last=False)[1]; _bytes[0] -= old[0].get_width() * old[0].get_height() * 4
    return val


def pool(seed=0, n=36):
    """Seeded 2:1:1 skin mix, with independent hair and clothing colours."""
    rng = random.Random(seed)
    bases = C.crowd(n, seed + 5, ("adult", "teen", "adult", "elder", "kid", "adult"))
    def deck(palette):
        cards = (list(palette) * (n // len(palette) + 1))[:n]
        rng.shuffle(cards)
        return cards

    tones = deck(("ffe4cb", "ffdab8", "df9e70", "a46547"))
    hair = deck(("201925", "f1c66b", "ad4027", "42302b", "17151e", "bcb6bb", "dc773b", "72432a"))
    tops = deck(("be4b48", "e9aa38", "699447", "92538b", "308267", "e27344",
                 "793a55", "a8b846", "604368", "e58b97", "85613d", "c74667"))
    people = []
    for i, base in enumerate(bases):
        name = f"NLFEST_{seed}_{n}_{i}"
        people.append(C.add(name, base, top=tops[i], skin=tones[i], hair_col=hair[i]))
    return people


@lru_cache(maxsize=None)
def habit(who):
    """0..1, fixed for a person: the one with the phone always has the phone (and the picture cache stays small)"""
    return random.Random("habit" + who).random()


def _variant(state, k):
    """what person k (0..1, fixed) does in that state"""
    if state == "look":
        return "phone" if k < .36 else "point" if k < .42 else "gasp" if k < .54 else ""
    if state in ("shut", "shutsmile"):
        return "hands" if k < .14 else ""
    return ""


def n_poses(state, px):
    return POSES[state][0 if px > 170 else 1] if state in POSES else 1


def pose_no(state, clock, px):
    """which picture at that second of the person's own clock"""
    n = n_poses(state, px)
    if n == 1:
        return 0
    u = clock / CYCLE[state] % 1.
    return round((.5 - .5 * math.cos(TAU * u)) * (n - 1)) if state == "slow" else round((2 * u if u < .5 else 2 - 2 * u) * (n - 1))


def _pose(state, var, up, who):
    """up 0..1 = arms down .. up"""
    if state == "look":
        p = M.pose("film_phone", .5, 1, who) if var == "phone" else M.pose("look_up", 0., 1, who)
        p.update(look=(.25, -1.), emo="surprise", mouth=.35)
        if var == "phone":
            w = C.CAST[who]["body"]["shoulder_w"] * .5
            g = M.legs(who)
            p.update(mouth=.22, face_roll=-.14)
            p["reach"] = {**p.get("reach", {}), "r": (max(w + .10, g["head_r"] * 1.12), g["sh_y"] - .24)}; p.pop("elbows", None)
        elif var == "point":
            w = C.CAST[who]["body"]["shoulder_w"] * .5
            y = M.legs(who)["sh_y"]
            p["reach"] = {**p.get("reach", {}), "r": (w + .10, y - .26)}
        elif var == "gasp":
            p.update(emo="shock", mouth=.7)
    elif state == "watch":
        p = M.pose("idle", 0., 1, who); p.update(look=(0., .05))
    elif state == "laugh":
        p = M.pose("laugh", up * .5, 1, who); p.update(emo="smile", mouth=.75 + .25 * up, look=(0., .05), blink=0.)      # OPEN eyes: "happy" would draw them shut
    elif state == "flap":
        p = M.pose("flap", .35 * (up - .5) / 2, 1, who); p.update(emo="smile", mouth=.5, look=(0., .05), blink=0.)
    elif state == "slow":
        p = M.pose("flap_slow", 1.3 * math.acos(1 - 2 * up) / math.pi, 1, who); p.update(emo="smile", look=(0., -.1), blink=0.)
    else:
        p = M.pose("hide_eyes" if var == "hands" else "eyes_shut", 1.2 if var == "hands" else 0., 1, who)
        p.update(blink=1.)
        if var != "hands":
            p.update(emo="smile" if state == "shutsmile" else "neutral")
    if state in ("watch", "laugh", "flap", "slow"):              # they look at the stage, not past it
        p["face_yaw"] = .16
    return M.fit(dict(p), who)


def _tint(a, tod, head, k=1., dim=1.):
    """night / dusk light on a premultiplied BGRA picture; the whites of the eyes keep shining"""
    if tod == "day":
        return
    mul, add = F.grade_rgb(tod)
    f = a.astype(np.float32)
    al = f[..., 3:4] / 255
    new = f[..., :3] * np.array([1 + (m - 1) * k for m in mul[::-1]], np.float32) + 255 * k * np.array(add[::-1], np.float32) * al
    if tod == "night":
        new[..., 2] += 10 * al[..., 0]
        hx, hy, r = head
        yy, xx = np.ogrid[:a.shape[0], :a.shape[1]]
        face = ((xx - hx) ** 2 + (yy - hy) ** 2 < (r * .82) ** 2)
        white = face & (f[..., :3].min(axis=2) > 228)
        new[face] = .52 * new[face] + .48 * f[..., :3][face]
        new[white] = f[..., :3][white] * .96
        new *= dim                                               # phones are off: the hill goes dark
    a[..., :3] = np.clip(new, 0, 255).astype(np.uint8)


def size(px):
    return STEP ** math.ceil(math.log(max(px, 14), STEP) - .02)


def sprite(who, state, var, i, px, tod, back=False):
    """(surface, ax, ay, H, phone point or None, brow y): one person H px high (body height), cut to its ink"""
    key = who, state, var, i, round(px, 1), tod, back
    if key in _cache:
        _cache.move_to_end(key)
        return _cache[key]
    hh = px
    w_, h_ = int(1.7 * hh) + 4, int(1.75 * hh) + 4
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w_, h_); c = cairo.Context(sf)
    n = n_poses(state, px)
    p = dict(_pose(state, var, i / max(1, n - 1), who), no_shadow=True, _cape=False)
    mq = C._mq(); rec = getattr(mq, "_rec", None) if mq else None
    if rec is not None:
        mq._rec = None
    x0, y0, ph = w_ / 2, h_ - .12 * hh, None
    try:
        r = C.draw(c, who, x0, y0, p, 0., hh / C.height(who, 1.), view="back" if back else "front")
        if var == "phone":
            hx, hy = r["hands"]["r"][:2]
            w, h = .062 * hh, .112 * hh
            F.S.box(c, hx - w / 2, hy - h * .95, w, h, "bfe6ff" if back else "23222c", .012 * hh, max(.8, .006 * hh))
            if back:                                             # we see the screen: a tiny sky with a tiny balloon
                F.rect(c, hx - w * .38, hy - h * .85, w * .76, h * .72, "3d5f9a"); F.oval(c, hx, hy - h * .55, w * .2, w * .24, F.CORAL, 0, out=False)
            else:
                M._hand(c, who, r, "r") if hasattr(M, "_hand") else None
            ph = (hx - x0, hy - h * (.45 if back else .72) - y0)
    finally:
        if rec is not None:
            mq._rec = rec
    sf.flush()
    a = np.ndarray((h_, sf.get_stride() // 4, 4), np.uint8, sf.get_data())
    hx, hy, hr = r["head"][:3]
    ys, xs = np.nonzero(a[..., 3].any(axis=1))[0], np.nonzero(a[..., 3].any(axis=0))[0]
    a0, a1, b0, b1 = xs[0], xs[-1] + 1, ys[0], ys[-1] + 1
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(a1 - a0), int(b1 - b0))
    b = np.ndarray((b1 - b0, out.get_stride() // 4, 4), np.uint8, out.get_data()); b[:, :a1 - a0] = a[b0:b1, a0:a1]
    _tint(b, tod, (hx - a0, hy - b0, hr) if not back else (0, 0, 0), dim=.74 if state.startswith("shut") and tod == "night" else 1.); out.mark_dirty()
    return _put(key, (out, x0 - a0, y0 - b0, hh, ph, hy - .12 * hr - y0), out.get_width() * out.get_height() * 4)


def paint(c, q, x, y, h, d=1, sway=0., wind=0.):
    """sprite with the feet at (x, y), h px high; sway = small lean; wind = hair streams to +x"""
    sf, ax, ay, H, _, brow = q
    s = h / H
    c.save()
    c.transform(cairo.Matrix(s * d, 0, -sway * s, s, x, y))
    if abs(wind) < .02:
        c.set_source_surface(sf, -ax, -ay); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()
    else:
        w, hh = sf.get_width(), sf.get_height()
        c.save(); c.rectangle(-ax - 2, brow, w + 4, hh); c.clip(); c.set_source_surface(sf, -ax, -ay); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
        k = wind * d
        c.transform(cairo.Matrix(1, 0, -k, 1, k * brow, 0))           # everything above the brow line leans with the wind
        c.rectangle(-ax - .3 * H, brow - H, w + .6 * H, H + .6); c.clip()
        c.set_source_surface(sf, -ax, -ay); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()
    c.restore()


def clump(who5, state, i, px, tod, dark, back=False):
    """five people side by side as one picture (for the far rows); px = body height of 1.40 m"""
    key = "clump", who5, state, i, round(px, 1), tod, dark, back
    if key in _cache:
        _cache.move_to_end(key)
        return _cache[key]
    st = .40 * px
    w_, h_ = int(5 * st + 1.5 * px), int(1.8 * px) + 3
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w_, h_); c = cairo.Context(sf)
    lights = []
    rnd = random.Random(repr(who5))
    for j, who in enumerate(who5):
        var = _variant(state, habit(who))
        x, y = .75 * px + (j + .5) * st + rnd.uniform(-.05, .05) * px, h_ - .14 * px + rnd.uniform(-.05, .05) * px
        h = px * C.height(who, 1.) / C.PPM / 1.40
        s_ = size(max(h, 40)); n = n_poses(state, s_)
        q = sprite(who, state, var, abs((i + j) % max(1, 2 * n - 2) - n + 1) if n > 1 else 0, s_, tod, back)
        d = 1 if rnd.random() < .7 else -1
        paint(c, q, x, y, h, d)
        if q[4]:
            lights.append((x - w_ / 2 + d * q[4][0] * h / q[3], y - (h_ - .14 * px) + q[4][1] * h / q[3]))
    if dark:                                                     # air between us and the far rows
        c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(*F.I.C({"night": "1d3a5c", "dusk": "8a5a78"}.get(tod, "cfe0ea")), dark); c.paint()
    return _put(key, (sf, w_ / 2, h_ - .14 * px, px, lights, 0), w_ * h_ * 4)


def cue_list(cues):
    return [(0, cues or "look")] if isinstance(cues, str) or cues is None else [(q[0], q[1], *(q[2:] or ())) for q in cues]


def state_of(cues, t, xm, z, lag):
    """(state, seconds since it began) for somebody at (xm, z)"""
    name, t0 = cues[0][1], -99.
    for j, q in enumerate(cues):
        if j == 0:
            continue
        w = q[2] if len(q) > 2 else {}
        s = q[0] + lag * w.get("lag", .35 if w else .5)
        if "from_" in w:
            f, v = w["from_"], w.get("speed", 22.)
            s += ({"near": z - w.get("z0", 4.), "far": w.get("z1", 95.) - z, "left": xm + z, "right": z - xm}[f]) / v
        elif "at" in w:
            s += math.hypot(xm - w["at"][0], z - w["at"][1]) / w.get("speed", 22.)
        if t >= s and s > t0:
            name, t0 = q[1], s
    return name, t - t0


class Sea:
    def __init__(self, cam, zs=(4.6, 95.), hw=None, seed=0, back=False, gap=.20, step=.60, focus=(6., -30.), lane=(), dark=.42, dz=99.):
        """focus = world point (xm, z) everybody looks to (the balloon). lane = [(x0, x1)] free paths in metres. dz = largest
        distance between two rows (low cameras, where heads do not rise)."""
        rnd = random.Random(seed * 31 + 7)
        hw = hw or (lambda z: 1.12 * z * F.W / 2 / cam.foc + .8)
        self.cam, self.back = cam, back
        names, deal = pool(seed), [0]
        rnd.shuffle(names)
        zr, z = [], zs[0]
        while z < zs[1]:                                         # next row when the heads have risen by `gap` of a body
            zr.append(z)
            y0 = cam.pt(0, 1.45, z)[1]; lim = gap * 1.4 * cam.pz(z)
            z2 = z + .55
            while y0 - cam.pt(0, 1.45, z2)[1] < lim and z2 < min(zs[1], z + dz):
                z2 += max(.05, .02 * z2)
            z = z2
        self.rows = []
        for r, z in enumerate(reversed(zr)):                     # far to near
            m = cam.pz(z); px = 1.40 * m
            far = min(1., max(0., (z - zr[0]) / (zr[-1] - zr[0] + 1e-6)))
            ppl, w = [], hw(z)
            big = px >= CLUMP_PX
            st = (step if big else 5 * .40 * 1.40 * .92)
            n = max(1, int(2 * w / st))
            for i in range(n):
                xm = -w + (i + (.75 if r % 2 else .25) + rnd.uniform(-.14, .14)) * 2 * w / n
                zz = z * (1 + rnd.uniform(-.012, .012)) if big else z
                k, lag = rnd.random(), rnd.random()
                if any(a < xm < b for a, b in lane):
                    continue
                x, y = cam.pt(xm, 0, zz)
                if not -.6 * px * (1 if big else 3) < x < F.W + .6 * px * (1 if big else 3):
                    continue
                q = dict(x=x, y=y, xm=xm, z=zz, k=k, lag=lag, ph=rnd.random() * 9, d=1 if (focus[0] - xm) * (1 if not back else -1) > rnd.uniform(-3, 3) else -1, px=px)
                if big:
                    q["who"] = names[deal[0] % len(names)]; deal[0] += 1        # dealt like cards: the same face never stands close to itself
                    q["k"] = habit(q["who"]); q["h"] = m * C.height(q["who"], 1.) / C.PPM
                else:
                    j = rnd.randrange(9)
                    q["who5"] = tuple(names[(j * 5 + a * 3) % len(names)] for a in range(5)); q["h"] = px
                ppl.append(q)
            self.rows.append(dict(y=cam.pt(0, 0, z)[1], z=z, big=big, ppl=ppl, dark=round(dark * far ** 1.5 * 6) / 6))
        self.solo_of = {}

    # ------------------------------------------------------------ paint
    def items(self, c, t, cues="look", tod="night", wind=None, solo=(), skip=()):
        cl = cue_list(cues)
        zoom = F.zoom(c)
        own = {}
        for xm, z, st in solo:
            q = min((q for r in self.rows if r["big"] for q in r["ppl"]), key=lambda q: math.hypot(q["xm"] - xm, q["z"] - z))
            own[id(q)] = cue_list(st)
        w = wind(t) if callable(wind) else wind
        return [(r["y"], lambda r=r: self._row(c, t, r, cl, tod, zoom, w, own, skip)) for r in self.rows]

    def draw(self, c, t, cues="look", tod="night", **kw):
        for _, fn in self.items(c, t, cues, tod, **kw):
            fn()

    def _wind(self, w, q, t):
        if not w:
            return 0.
        if isinstance(w, (int, float)):
            k, s = w, 1
        else:
            dx = q["xm"] - w[0]; e = math.hypot(dx, q["z"] - w[1]) / w[2]
            k, s = w[3] * max(0., 1 - e * e), 1 if dx >= 0 else -1
        return s * k * (.34 + .10 * math.sin(11 * t + q["ph"] * 3)) if k > .02 else 0.

    def _row(self, c, t, r, cl, tod, zoom, w, own, skip):
        x0, y0, x1, y1 = c.clip_extents()
        lights = []
        for q in r["ppl"]:
            h = q["h"]
            if not (x0 - 1.6 * h < q["x"] < x1 + 1.6 * h and y0 < q["y"] + .2 * h and q["y"] - 1.6 * h < y1):
                continue
            if any(math.hypot(q["xm"] - a[0], q["z"] - a[1]) < a[2] for a in skip):
                continue
            state, u = state_of(own.get(id(q), cl), t, q["xm"], q["z"], q["lag"])
            i = pose_no(state, t + q["ph"], size(h * zoom))
            sway = .010 * math.sin(TAU * .21 * t + q["ph"] * 5)
            wd = self._wind(w, q, t)
            y = q["y"] + (.035 * h * math.sin(math.pi * u / .22) if u < .22 else 0.)     # a small dip at the change
            if r["big"]:
                var = _variant(state, q["k"])
                s = sprite(q["who"], state, var, i, size(h * zoom), tod, self.back)
                paint(c, s, q["x"], y, h, q["d"], sway, wd)
                if s[4]:
                    lights.append((q["x"] + q["d"] * s[4][0] * h / s[3], y + s[4][1] * h / s[3], h))
            else:
                s = clump(q["who5"], state, i, size(h * zoom), tod, r["dark"], self.back)
                k = h / s[3]
                c.save(); c.transform(cairo.Matrix(k, 0, -(sway + .35 * wd) * k, k, q["x"], y)); c.set_source_surface(s[0], -s[1], -s[2])
                c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
                lights += [(q["x"] + a * k, y + b * k, h) for a, b in s[4]]
        if tod != "day":
            for j, (x, y, h) in enumerate(lights):
                if h < 34 and j % 3:                                  # far away one light stands for three
                    continue
                g = .85 + .15 * math.sin(t * 3 + x)
                F.glow(c, x, y, max(9., .115 * h), "dff0ff", (.55 if h > 150 else .75 if h > 34 else .42) * g)
                c.set_source_rgba(.97, .99, 1, .95 * g); c.new_path(); c.arc(x, y, max(1.7, .014 * h), 0, TAU); c.fill()

    # ------------------------------------------------------------ checks and helpers
    def heads(self, c=None, n=60):
        """[(x, y, R)] of the biggest heads (keep bubbles off them)"""
        ppl = sorted((q for r in self.rows if r["big"] for q in r["ppl"]), key=lambda q: -q["h"])[:n]
        return [(q["x"], q["y"] - .84 * q["h"], .15 * q["h"]) for q in ppl]

    def eyes_open(self, t, cues, solo=()):
        """share (0..1) of the crowd with open eyes at second t: must be 0 while Ben flies"""
        cl = cue_list(cues)
        ppl = [q for r in self.rows for q in r["ppl"]]
        k = sum(state_of(cl, t, q["xm"], q["z"], q["lag"])[0] in OPEN for q in ppl)
        k += sum(state_of(cue_list(s), t, x, z, 1.)[0] in OPEN for x, z, s in solo)
        return k / max(1, len(ppl))

    def dark_at(self, cues):
        """first second at which every eye is shut (None = never)"""
        for i in range(0, 1200):
            if self.eyes_open(i / 20, cues) == 0:
                return i / 20
        return None

