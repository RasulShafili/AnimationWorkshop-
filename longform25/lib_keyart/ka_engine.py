"""The picture of one frame: K = plate + camera + sprites + light + grade, in the order they are called.

    k = K(art, t, dur, g)                      # t = seconds in the shot, dur = its length, g = film time
    k.cam(zoom=1.02 + .08 * k.q, x=30, roll=.01)            # first: everything below is seen through it
    k.plate("bg_stadium", depth="ground:.56", live="fire")
    k.put("ben_back_a", 960, 1040, 720)        # bottom centre of the figure, height in px at zoom 1
    k.grade("fire")
    rgb = k.finish()                           # uint8 [1080, 1920, 3]

Stage = 1920x1080, y down. depth d: 1 = the plate, > 1 nearer (moves and grows more), < 1 farther. Drawings change on twos
(k.d = time held on twos), the camera and particles move on every frame. k.notes collects what a viewer would see as a
mistake: a cropped limb inside the frame, a camera at the end of the plate, a lip-synced face without mouth pictures."""
import functools
import math

import cairo
import numpy as np
from scipy import ndimage as nd

import ka_native as N
from ka_art import LEVEL

W, H, FPS = 1920, 1080, 30
CELL = 16


def clamp(x, a=0., b=1.):
    return a if x < a else b if x > b else x


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def out_back(x, s=1.7):
    x = clamp(x) - 1
    return 1 + (s + 1) * x ** 3 + s * x * x


def span(t, a, b):
    """0..1 while t runs from a to b."""
    return clamp((t - a) / max(1e-6, b - a))


def wob(t, seed=0.):
    """Smooth aimless movement, about -1..1."""
    return .55 * math.sin(1.3 * t + 2.1 * seed) + .3 * math.sin(2.9 * t + 1.7 * seed + 1) + .15 * math.sin(6.1 * t + seed)


def rand(*key):
    """Same numbers for the same key in every process."""
    return np.random.default_rng([int(abs(k) * 1000) & 0xffffffff for k in key])


import ka_act as ACT  # noqa: E402  (needs the helpers above)


# ------------------------------------------------------------------ moods
# lift, gamma, gain per channel; sat; bloom; vig; flick
MOODS = {
    "neutral": ((0, 0, 0), (1, 1, 1), (1, 1, 1), 1.03, .35, .18, 0.),
    "day": ((4, 4, 8), (1.03, 1.03, 1.03), (1.05, 1.04, 1.02), 1.08, .35, .10, 0.),
    "fire": ((4, 0, 2), (1, .98, .96), (1.06, .99, .92), 1.05, .55, .30, .05),
    "night": ((0, 3, 12), (.96, .98, 1.08), (.86, .93, 1.08), .92, .50, .34, 0.),
    "gold": ((8, 4, 0), (1.05, 1.02, .97), (1.09, 1.03, .90), 1.04, .60, .20, 0.),
    "cold": ((0, 4, 8), (.97, 1., 1.05), (.90, .98, 1.07), .80, .30, .28, 0.),
    "danger": ((10, 0, 2), (1.02, .95, .95), (1.08, .90, .90), 1.08, .45, .40, .03),
    "sick": ((0, 6, 0), (.98, 1.05, .95), (.95, 1.04, .88), .85, .30, .34, 0.),
    "dream": ((16, 12, 20), (1.08, 1.06, 1.10), (1.04, 1.02, 1.05), .90, .90, .08, 0.),
    "memory": ((18, 14, 6), (1.05, 1.03, .98), (1., .97, .88), .45, .50, .30, 0.),
}


@functools.lru_cache(32)
def _lut(lift, gamma, gain):
    x = np.linspace(0, 340, 1024) / 255
    rows = []
    for l, g, k in zip(lift, gamma, gain):
        y = np.maximum(x * k, 0) ** (1 / g)
        y = np.where(y > .84, .84 + .16 * (1 - np.exp(-(y - .84) / .16)), y)        # highlights roll off, never clip
        rows.append(l + y * (255 - l))
    return np.array(rows, np.float32)


# ------------------------------------------------------------------ noise for living plates
@functools.lru_cache(4)
def _noise(seed, n=128):
    a = nd.gaussian_filter(np.random.default_rng(seed).standard_normal((n, n)), 2.4, mode="wrap")
    return (a / np.abs(a).max()).astype(np.float32)


def noise(x, y, seed):
    """Tiling smooth noise -1..1; x, y in cells."""
    return nd.map_coordinates(_noise(seed), [y, x], order=1, mode="grid-wrap")


# amplitude px, scroll px/s (x, y), noise size px, flow px/s: the picture itself streams, two phases cross-faded
LIVE = {"fire": (13, (0, 290), 5, 0), "smoke": (12, (18, 46), 12, 0), "cloud": (7, (26, 0), 18, 0),
        "water": (6, (70, 26), 4, 0), "heat": (3, (0, 200), 4, 0)}


class K:
    def __init__(self, art, t, dur, g=None, scale=1., on=2, seed=0, words=(), env=None):
        self.art, self.t, self.dur, self.g, self.s = art, t, dur, t if g is None else g, scale
        self.q, self.seed, self.words, self.env = clamp(t / max(dur, 1e-6)), seed, words, env
        self.n = int(round(t * FPS))
        self.d = (self.n // on * on) / FPS                       # shot time held on twos
        self.W, self.H = round(W * scale), round(H * scale)
        self.f = np.zeros((self.H, self.W, 4), np.float32)
        self.z, self.x, self.y, self.roll = 1., 0., 0., 0.
        self._depth, self._mood, self._grade = None, "neutral", {}
        self._glow = None
        self.heads, self.notes, self.final = {}, [], []
        self.fade_to, self.fade = (0, 0, 0), 0.
        self.speaker, self.words_t0 = None, 0.

    # ---------------------------------------------------------- camera
    def cam(self, zoom=1., x=0., y=0., roll=0., shake=0., hand=0., over=1.14, dmax=1.):
        """Camera: centre moved by (x, y) stage px, zoom, roll (radians). shake = px of hard jitter (on twos), hand = px of
        soft drift. The plate is `over` times the frame; the camera is stopped at its border (→ note)."""
        if shake:
            a = rand(self.seed + 3, self.n // 2).random(3) - .5
            x, y, roll = x + 2 * shake * a[0], y + 2 * shake * a[1], roll + .0008 * shake * a[2]
        if hand:
            x, y, roll = x + hand * wob(self.t, self.seed), y + .7 * hand * wob(self.t, self.seed + 5), \
                roll + .0006 * hand * wob(self.t, self.seed + 9)
        self.over = over
        c, s = abs(math.cos(roll)), abs(math.sin(roll))
        need = max((W * c + H * s) / (W * over), (W * s + H * c) / (H * over))
        self.z = max(zoom, need)
        mx = (W * over - (W * c + H * s) / self.z) / 2 / dmax
        my = (H * over - (W * s + H * c) / self.z) / 2 / dmax
        self.x, self.y, self.roll = clamp(x, -mx, mx), clamp(y, -my, my), roll
        if abs(self.x - x) > 14 or abs(self.y - y) > 14:
            self.notes.append(f"camera reaches the end of the plate ({x:.0f},{y:.0f} → {self.x:.0f},{self.y:.0f}): zoom in or raise over")

    def matrix(self, d=1.):
        """3x3 stage → output pixels for depth d."""
        z = (1 + (self.z - 1) * d) * self.s
        c, s = math.cos(self.roll) * z, math.sin(self.roll) * z
        X, Y = W / 2 + self.x * d, H / 2 + self.y * d
        return np.array(((c, -s, W / 2 * self.s - c * X + s * Y), (s, c, H / 2 * self.s - s * X - c * Y), (0, 0, 1)))

    def screen(self, x, y, d=1.):
        """Stage point → frame px (1920x1080)."""
        p = self.matrix(d) @ (x, y, 1)
        return p[0] / self.s, p[1] / self.s

    # ---------------------------------------------------------- plate
    def depth_at(self, x, y):
        """Depth of the plate under a stage point: figures standing there move with the ground under them."""
        return float(depth_map(self._depth, np.float32(x / W - .5) / self.over + .5, np.float32(y / H - .5) / self.over + .5))

    def plate(self, name, depth="flat", live=None, amp=1., speed=1., tint=(1, 1, 1), blur=0., flow=None, mirror=False):
        """The background. depth: flat | ground:<horizon 0..1>[:<near>] | tunnel:<cx>:<cy>[:<near>] | <name>.depth.png as
        "png[:near]". live: "fire", "smoke,cloud" … (LIVE); only the matching parts move. flow = (dx, dy) px/s or
        ("swirl", cx, cy, deg/s): the living parts also stream that way."""
        self._flush()
        pyr = self.art.plate(name, blur)
        a0 = pyr.level(0)
        ph, pw = a0.shape[:2]
        fit = max(W * self.over / pw, H * self.over / ph)                    # plate px → stage px
        P = np.array(((fit * (-1 if mirror else 1), 0, W / 2 + (pw if mirror else -pw) * fit / 2), (0, fit, H / 2 - ph * fit / 2), (0, 0, 1)))
        self._depth = None if depth == "flat" else (depth, self._depth_png(name) if depth.startswith("png") else None)
        A = np.linalg.inv(self.matrix(1.) @ P)
        gw, gh = pw // CELL + 1, ph // CELL + 1
        X, Y = _grid(gw, gh, pw, ph)
        g = np.zeros((gh, gw, 3), np.float32)
        g[..., 2] = 1
        if self._depth:
            # which plate point does this output pixel see, when every point has its own depth: 3 fixed-point steps
            M = np.linalg.inv(A)
            ox, oy = M[0, 0] * X + M[0, 1] * Y + M[0, 2], M[1, 0] * X + M[1, 1] * Y + M[1, 2]
            px, py = X, Y
            c, s = math.cos(self.roll), math.sin(self.roll)
            ox, oy = ox / self.s - W / 2, oy / self.s - H / 2
            rx, ry = c * ox + s * oy, -s * ox + c * oy
            for _ in range(3):
                dd = depth_map(self._depth, (1 - px / pw) if mirror else px / pw, py / ph)
                z = 1 + (self.z - 1) * dd
                sx, sy = rx / z + W / 2 + self.x * dd, ry / z + H / 2 + self.y * dd
                px, py = (sx - P[0, 2]) / P[0, 0], (sy - P[1, 2]) / fit
            g[..., 0], g[..., 1] = px - X, py - Y
        t = self.g * speed
        warm = np.zeros((gh, gw), np.float32)
        for kind in (live or "").split(","):
            if kind:
                am, (vx, vy), size, _ = LIVE[kind]
                m = self.art.mask(name, kind, gw, gh) if kind != "heat" else np.ones((gh, gw), np.float32)
                am = am * amp * m
                u, v = (X + vx * t) / (size * 8), (Y + vy * t) / (size * 8)
                g[..., 0] += am * (noise(u, v, 1) + .5 * noise(u * 2.1, v * 2.1 + t, 3))
                g[..., 1] += am * 1.4 * (noise(u, v, 2) + .5 * noise(u * 2.1, v * 2.1 + t, 4))
                warm = np.maximum(warm, m)
        tint = np.array(tint, np.float32)
        lv, small, mix = pyr.pick(fit * self.z * self.s)
        k = lv.shape[1] / pw

        def draw(grid, opaque_alpha=1.):
            gg = grid.copy()
            gg[..., :2] *= k
            gg[..., 2] *= opaque_alpha
            N.warp(self.f, lv, (A[:2] * k).ravel(), small, mix, gg, tint=tint, opaque=True)
        if flow:
            fx, fy = ((flow[0], flow[1]) if flow[0] != "swirl" else
                      (-(Y / ph - flow[2]) * ph * math.radians(flow[3]), (X / pw - flow[1]) * pw * math.radians(flow[3])))
            per = .8                                                         # seconds one phase streams
            for i in (0, 1):
                ph_ = (t / per + i / 2) % 1
                w = 1. if i == 0 else 1 - abs(2 * ((t / per) % 1) - 1)
                w = w if i == 0 else 1 - w
                h = g.copy()
                h[..., 0] -= fx * (ph_ - .5) * per * warm
                h[..., 1] -= fy * (ph_ - .5) * per * warm
                h[..., 2] = 1. if i == 0 else warm * w
                draw(h)
        else:
            draw(g)

    def _depth_png(self, name):
        from PIL import Image
        return np.asarray(Image.open(self.art.dir / f"{name}.depth.png").convert("L").resize((96, 54)), np.float32) / 255

    # ---------------------------------------------------------- figures
    def put(self, name, x, y, h, *, eyes=None, mouth=None, anchor="foot", rot=0., flip=False, sx=1., sy=1., d=None, light=None,
            tint=(1, 1, 1), haze=None, alpha=1., sway=None, breathe=0., blur=0., shadow=None, reflect=0., smear=None, who=None,
            wind=1., ref=None, blink=False, talk=False, roles=None):
        """Draw a cutout. (x, y) = bottom centre (anchor "foot") or middle ("mid") of the BASE drawing's box, h = its height,
        so every variant of a base stays registered. ref: measure with this base instead (a pose drawn in another picture).
        eyes / mouth = variant names used as patches. sx, sy squash about the anchor. light = (angle, rim, width, color
        [, shade, shade_color]). haze = ((r, g, b), 0..1) for far figures. sway = True (zones of art.toml), "hair", or a list of
        (u0, v0, u1, v1, width, amp px, hz): from the fixed root to the free tip, in parts of the figure box.
        blink / talk = True: eyes and mouth by themselves, from the variants with a role in art.toml (or roles={"half": name,
        "closed": …, "m1": half open, "m2": open, "m3": round}); talk moves only while `who` (default: anybody) has the line.
        shadow = True or dict(len=, skew=, a=, col=): on the ground. smear = (dx, dy) px moved since the last drawing."""
        self._flush()
        art = self.art
        base = art.base_of(name)
        if blink or talk:
            r = roles or art.roles(base)
            if blink and not eyes:
                eyes = (None, r.get("half") or r.get("closed"), r.get("closed") or r.get("half"))[ACT.blink(self.t, self.dur, self.seed + len(self.heads))]
            if talk and not mouth and self.words and (self.speaker is None or who in (None, self.speaker)):
                m = ACT.lips(self.g, self.words, self.env, self.words_t0)
                have = [r.get(i) for i in ("m1", "m2", "m3")]
                if not any(have):
                    self.notes.append(f"{base}: speaks but has no mouth pictures (role m1 / m2 in art.toml, or ka_tool mouth)")
                else:
                    a_ = next(v for v in have if v)
                    mouth = (None, have[0] or a_, have[1] or a_, have[2] or have[0] or a_)[m]
        x0, y0, x1, y1 = art.poses(ref or base)["basebox"]
        s0 = h / (y1 - y0)
        d = (self.depth_at(x, y) if self._depth and anchor == "foot" else 1.) if d is None else d
        ax, ay = (x0 + x1) / 2, y1 if anchor == "foot" else (y0 + y1) / 2
        c, s = math.cos(rot), math.sin(rot)
        S = np.array(((s0 * sx * (-1 if flip else 1), 0, 0), (0, s0 * sy, 0), (0, 0, 1)))
        R = np.array(((c, -s, x), (s, c, y), (0, 0, 1)))
        C = self.matrix(d)
        B = C @ R @ S @ np.array(((1, 0, -ax), (0, 1, -ay), (0, 0, 1.)))          # base picture px → output px
        pyr, (ox, oy) = art.sprite(name, eyes, mouth, tuple(light) if light else None)
        full = pyr.level(0)
        sh, sw = full.shape[:2]
        M = B @ np.array(((1, 0, ox), (0, 1, oy), (0, 0, 1.)))
        zoom = math.sqrt(abs(np.linalg.det(M[:2, :2])))
        add = np.zeros(3)
        tint = np.array(tint, float)
        if haze:
            tint, add = tint * (1 - haze[1]), np.array(haze[0], float) * haze[1]
        if shadow:
            self._shadow(pyr, M, x, y, ay - oy, sw, sh, d, C, h * sy, zoom, shadow if isinstance(shadow, dict) else {}, alpha)
        if reflect:
            F = M @ np.array(((1, 0, 0), (0, -1, 2 * (ay - oy)), (0, 0, 1.)))
            self._blit(pyr, F, zoom, sw, sh, None, tint, add, alpha * reflect, fade=(ay - oy, h / s0 * .7))
        grid, pad = self._sway(sway, breathe, wind, base, (x0 - ox, y0 - oy, x1 - ox, y1 - oy), sw, sh)
        if smear:                                                             # ghosts of the way it came, then a stretch
            v = math.hypot(*smear)
            if v > 4:
                for i in range(5, 0, -1):
                    G = self.matrix(d)[:2, :2] @ (smear[0] * i / 5, smear[1] * i / 5)
                    Mi = M.copy()
                    Mi[:2, 2] -= G
                    self._blit(pyr, Mi, zoom, sw, sh, grid, tint, add, alpha * .20 * (1.15 - i / 6), pad, blur=max(2.2, 3 / zoom))
        self._blit(pyr, M, zoom, sw, sh, grid, tint, add, alpha, pad, blur)
        self._open(name, B, art)
        hx, hy, hr = art.face_spot(base)
        p = B @ (hx, hy, 1) / self.s
        head = (float(p[0]), float(p[1]), float(hr * zoom / self.s))
        self.heads[who or base] = head
        return head

    def _blit(self, pyr, M, zoom, sw, sh, grid, tint, add, alpha, pad=0, blur=0., fade=None):
        if blur:
            zoom_ = LEVEL ** round(math.log(min(zoom, 2.2 / blur)) / math.log(LEVEL))                                     # a smaller level, blown up: cheap soft focus
        else:
            zoom_ = zoom
        a, b, mix = pyr.pick(zoom_)
        kx, ky = a.shape[1] / sw, a.shape[0] / sh
        I = np.linalg.inv(M)
        m = np.array((I[0] * kx, I[1] * ky)).ravel()
        q = M @ np.array(((-pad, sw + pad, sw + pad, -pad), (-pad, -pad, sh + pad, sh + pad), (1, 1, 1, 1)))
        box = (q[0].min() - 2, q[1].min() - 2, q[0].max() + 3, q[1].max() + 3)
        if fade is not None:                                                  # alpha runs out over fade[1] px from row fade[0]
            grid = np.zeros((24, 2, 3), np.float32)
            rows = np.linspace(0, sh, 24)
            grid[..., 2] = np.clip(1 - (fade[0] - rows) / fade[1], 0, 1)[:, None] * (rows <= fade[0] + 4)[:, None]
        elif grid is not None:
            grid = grid * np.array((kx, ky, 1), np.float32)
        N.warp(self.f, a, m, b, mix, grid, tint, add, alpha, False, box, pyr.tiles(a) if zoom_ > .15 else None)

    def _shadow(self, pyr, M, x, y, foot, sw, sh, d, C, h, zoom, o, alpha):
        """Soft contact shadow under the feet + the figure's own outline laid on the ground (len < 0 = towards us)."""
        a, col = o.get("a", .5) * alpha, np.array(o.get("col", (12, 8, 26)), float)
        ln, skew = o.get("len", -.16), o.get("skew", .1)
        if not hasattr(pyr, "soft"):
            i = next(i for i in range(20) if max(sw, sh) * 2 ** (-i / 2) < 230)
            lv = np.pad(pyr.level(i), ((10, 10), (10, 10), (0, 0)))
            al = nd.gaussian_filter(lv[..., 3].astype(np.float32), 2.2)
            v = np.zeros((*al.shape, 4), np.uint8)
            v[..., 3] = al
            row = al[int(al.shape[0] * .80):].max(0) > 110                    # where the feet are
            xs = np.flatnonzero(row)
            feet = [(r_.mean() - 10, len(r_)) for r_ in np.split(xs, np.flatnonzero(np.diff(xs) > 1) + 1) if len(r_) > 2]
            pyr.soft = (np.ascontiguousarray(v), pyr.level(i).shape[1] / sw, feet or [(al.shape[1] / 2, 20)])
        soft, k, feet = pyr.soft
        # shadow plane: sprite px (u, v) → (u + skew*(foot - v), foot + len*(v - foot)) in sprite space
        G = np.array(((1, -skew, skew * foot), (0, ln, foot - ln * foot), (0, 0, 1.)))
        T = M @ G @ np.array(((1 / k, 0, -10 / k), (0, 1 / k, -10 / k), (0, 0, 1)))
        I = np.linalg.inv(T)
        q = T @ np.array(((0, soft.shape[1], soft.shape[1], 0), (0, 0, soft.shape[0], soft.shape[0]), (1, 1, 1, 1)))
        N.warp(self.f, soft, I[:2].ravel(), None, 0, None, (0, 0, 0), col, a * .75, False,
               (q[0].min(), q[1].min(), q[0].max(), q[1].max()))
        for fx, fw in feet:
            p = M @ (fx / k, foot, 1)
            rx = max(6., fw / k * zoom * .75)
            self._spot(p[0], p[1], rx, max(4., rx * .2), col, a)

    def _spot(self, x, y, rx, ry, col, a):
        """Dark soft ellipse, output px."""
        E = _ellipse()
        n = E.shape[0]
        m = (n / 2 / rx, 0, n / 2 - x * n / 2 / rx, 0, n / 2 / ry, n / 2 - y * n / 2 / ry)
        N.warp(self.f, E, m, None, 0, None, (0, 0, 0), col, a, False, (x - rx, y - ry, x + rx + 1, y + ry + 1))

    def _sway(self, sway, breathe, wind, base, box, sw, sh):
        """Warp grid of a sprite: breathing + hair / cape / cloth zones. Moves on twos."""
        zones = sway
        if sway is True:
            zones = self.art.items.get(base, {}).get("sway", "hair")
        if zones == "hair":
            hx, hy, hr = self.art.face_spot(base)
            ox, oy = self.art._window(base)[:2]
            u, v = (hx - ox - box[0]) / (box[2] - box[0]), (hy - oy - box[1]) / (box[3] - box[1])
            r = hr / (box[3] - box[1])
            zones = [(u, v - .5 * r, u, v - 1.7 * r, 1.6 * r, 5 * hr / 190, 1.1)]
        if not zones and not breathe:
            return None, 0
        n = 40
        X, Y = _grid(n, n, sw, sh)
        g = np.zeros((n, n, 3), np.float32)
        g[..., 2] = 1
        bw, bh = box[2] - box[0], box[3] - box[1]
        t, pad = self.d, 4
        for i, (u0, v0, u1, v1, wd, amp, hz) in enumerate(zones or ()):
            ax, ay, bx, by = box[0] + u0 * bw, box[1] + v0 * bh, box[0] + u1 * bw, box[1] + v1 * bh
            L = max(1., math.hypot(bx - ax, by - ay))
            ex, ey = (bx - ax) / L, (by - ay) / L
            along = ((X - ax) * ex + (Y - ay) * ey) / L
            across = ((X - ax) * -ey + (Y - ay) * ex) / (wd * bh)
            w = np.clip(along, 0, 1.25) ** 1.5 * np.exp(-across ** 4)
            ph = math.tau * hz * t - 2.6 * along + i * 1.9
            v = w * amp * wind * (np.sin(ph) + .35 * np.sin(2.3 * ph + 1))
            g[..., 0] += v * -ey
            g[..., 1] += v * ex
            pad = max(pad, 1.6 * amp * wind)
        if breathe:
            k = np.clip((box[3] - Y) / bh, 0, 1)
            g[..., 1] += breathe * k * math.sin(math.tau * .27 * self.t + self.seed)
        return g, pad

    def _open(self, name, B, art):
        """The drawing is cut at these picture edges: they must stay outside the frame."""
        p = art.poses(name)
        w, h = p["size"]
        x0, y0, x1, y1 = p["box"]
        for e, share in p["open"].items():
            a, b = {"t": ((x0, 0), (x1, 0)), "b": ((x0, h), (x1, h)), "l": ((0, y0), (0, y1)), "r": ((w, y0), (w, y1))}[e]
            for u, v in (a, b):
                X, Y = (B @ (u, v, 1))[:2]
                if 3 < X < self.W - 3 and 3 < Y < self.H - 3:
                    self.notes.append(f"{name}: the drawing is cut at its {dict(t='top', b='bottom', l='left', r='right')[e]} "
                                      f"edge and that edge is in the frame ({X / self.s:.0f}, {Y / self.s:.0f})")
                    break

    # ---------------------------------------------------------- light and layers
    def glow(self, x, y, r, col, a=.4, d=1.):
        """Soft additive light at a stage point (collected, drawn before the next figure)."""
        if self._glow is None:
            self._glow = np.zeros((self.H // 4, self.W // 4, 4), np.float32)
        lo = self._glow
        k = self.s / 4
        x, y = self.screen(x, y, d)
        x, y, r = x * k, y * k, max(1., r * k * (1 + (self.z - 1) * d))
        X0, X1, Y0, Y1 = int(max(0, x - 2.4 * r)), int(min(lo.shape[1], x + 2.4 * r + 1)), int(max(0, y - 2.4 * r)), int(min(lo.shape[0], y + 2.4 * r + 1))
        if X1 > X0 and Y1 > Y0:
            ex = np.exp(-((np.arange(X0, X1) + .5 - x) / r) ** 2)
            ey = np.exp(-((np.arange(Y0, Y1) + .5 - y) / r) ** 2)
            lo[Y0:Y1, X0:X1, :3] += (np.outer(ey, ex) * a)[..., None] * np.array(col, np.float32)

    def _flush(self):
        if self._glow is not None:
            N.low(self.f, self._glow)
            self._glow = None

    def low(self, layer, gain=1., over=False):
        """A small float RGBA layer (any size) stretched over the frame: fog, light shafts, particles."""
        self._flush()
        N.low(self.f, layer, gain, over)

    def draw(self, fn, d=None, add=False, alpha=1., soft=0.):
        """Vector drawing: fn(c) with a cairo context in stage px at depth d (None = frame px, the camera does not move it)."""
        self._flush()
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H)
        c = cairo.Context(sf)
        m = self.matrix(d) if d is not None else np.diag((self.s, self.s, 1.))
        c.set_matrix(cairo.Matrix(m[0, 0], m[1, 0], m[0, 1], m[1, 1], m[0, 2], m[1, 2]))
        fn(c)
        N.cairo_over(self.f, sf, alpha, add)
        if soft:                                                              # the same drawing again as a glow
            sf.flush()
            a = np.frombuffer(sf.get_data(), np.uint8).reshape(self.H, sf.get_stride())[:, :self.W * 4].reshape(self.H, self.W, 4)
            lo = a[:self.H // 4 * 4, :self.W // 4 * 4].reshape(self.H // 4, 4, self.W // 4, 4, 4).mean((1, 3), dtype=np.float32)
            lo = nd.gaussian_filter(lo, (5 * self.s + 1, 5 * self.s + 1, 0))[..., (2, 1, 0, 3)]
            N.low(self.f, lo, soft)

    def blur(self, mx=0., my=0., radial=0., cx=W / 2, cy=H / 2):
        self._flush()
        if abs(mx) + abs(my) > 2 or abs(radial) > .003:
            N.blur(self.f, mx * self.s, my * self.s, cx * self.s, cy * self.s, radial, 16)
            if math.hypot(mx, my) + abs(radial) * 700 > 60:                   # a second short pass closes the gaps between samples
                N.blur(self.f, mx * self.s / 13, my * self.s / 13, cx * self.s, cy * self.s, radial / 13, 9)

    # ---------------------------------------------------------- finish
    def grade(self, mood="neutral", **over):
        """Colour mood (MOODS); over: sat, bloom, vig, flick, gain."""
        self._mood, self._grade = mood, over

    def finish(self):
        self._flush()
        lift, gamma, gain, sat, bloom, vig, flick = MOODS[self._mood]
        o = self._grade
        bloom, flick = o.get("bloom", bloom), o.get("flick", flick)
        if bloom:
            lo = N.down(self.f, self.W // 4, self.H // 4, 178.)
            r = 9 * self.s
            lo = nd.zoom(nd.gaussian_filter(lo[::2, ::2, :3], (r / 2, r / 2, 0)), (2, 2, 1), order=1)
            N.low(self.f, np.dstack([lo, np.zeros(lo.shape[:2], np.float32)]), bloom)
        g = self.g
        k = o.get("gain", 1.) * (1 + flick * math.sin(g * 17) * math.sin(g * 7.3))
        im = N.out(self.f, _lut(lift, gamma, gain), o.get("sat", sat), k, o.get("vig", vig), o.get("grain", 2.2),
                   self.n // 2 + 977 * self.seed, self.fade, self.fade_to)
        for fn in self.final:
            im = fn(im)
        return im


@functools.lru_cache(12)
def _grid(gw, gh, w, h):
    return tuple(a.astype(np.float32) for a in np.meshgrid(np.linspace(0, w, gw), np.linspace(0, h, gh)))


@functools.lru_cache(1)
def _ellipse(n=128):
    y, x = np.mgrid[:n, :n] * 2 / (n - 1) - 1
    a = np.zeros((n, n, 4), np.uint8)
    a[..., 3] = 255 * np.clip(1 - np.hypot(x, y), 0, 1) ** .8
    return a


def depth_map(spec, u, v):
    """Depth of plate points (u, v in 0..1): 1 far … near (default 1.6)."""
    if spec is None:
        return np.ones_like(u)
    text, png = spec
    kind, *p = text.split(":")
    p = [float(i) for i in p]
    if kind == "ground":
        near = p[1] if len(p) > 1 else 1.6
        return 1 + (near - 1) * np.clip((v - p[0]) / max(.05, 1 - p[0]), 0, 1.2)
    if kind == "tunnel":
        near = p[2] if len(p) > 2 else 1.6
        return 1 + (near - 1) * np.clip(np.hypot((u - p[0]) * 1.78, v - p[1]) / .9, 0, 1.2)
    if kind == "png":
        near = p[0] if p else 1.6
        return 1 + (near - 1) * nd.map_coordinates(png, [np.asarray(v) * 53, np.asarray(u) * 95], order=1, mode="nearest")
    raise ValueError(f"depth {text}")
