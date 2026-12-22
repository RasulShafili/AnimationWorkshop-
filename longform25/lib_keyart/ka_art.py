"""Art loading: green screen → clean premultiplied sprite, registration of variants, eye / mouth patches, light baking.

Art(folder) reads <folder>/art.toml when it exists (see ka_tool.py), else plain PNG files:  <base>_a.png, <base>_b.png …
A variant that differs from its base only in a small area (blink, mouth) is used as a PATCH: only that area is taken from
it, so line drift in the rest of the picture never shows, and eyes and mouth combine freely (3 + 3 images = 9 faces).
Keyed sprites are kept in cache/ (one .npy per picture, memory-mapped, so render processes share them)."""
import functools
import hashlib
import json
import os
import tomllib
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd

import ka_native as N

VERSION = "k5"                         # raise it when key() changes: old cache files are then ignored
STOCK = Path(__file__).resolve().parent / "stock"       # pictures every film may use (flames)
LEVEL = 2 ** .5                        # scale step of the sprite pyramid


# ------------------------------------------------------------------ green screen
def key(rgb):
    """uint8 RGB on flat green → uint8 premultiplied RGBA without a green fringe.
    Alpha comes from the green excess. Every pixel near the outline takes its COLOUR from the nearest solid pixel inside,
    so nothing of the backdrop is left in it."""
    H, W = rgb.shape[:2]
    s = rgb[::4, ::4].astype(np.int16)                             # work only on the box of the figure
    ys, xs = np.where(s[..., 1] - np.maximum(s[..., 0], s[..., 2]) < 150)
    if not len(ys):
        return np.zeros((H, W, 4), np.uint8)
    y0, x0 = max(0, ys.min() * 4 - 12), max(0, xs.min() * 4 - 12)
    y1, x1 = min(H, ys.max() * 4 + 16), min(W, xs.max() * 4 + 16)
    whole, frame_ = np.zeros((H, W, 4), np.uint8), rgb
    im = rgb[y0:y1, x0:x1].astype(np.float32)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    ex = g - np.maximum(r, b)
    e = np.concatenate([frame_[:4].reshape(-1, 3), frame_[:, :4].reshape(-1, 3), frame_[:, -4:].reshape(-1, 3)]).astype(np.int16)
    edge = e[:, 1] - np.maximum(e[:, 0], e[:, 2])
    full = max(120., float(np.percentile(edge, 80))) if (edge > 90).mean() > .15 else 235.
    al = np.clip(1 - (ex - .08 * full) / (.78 * full), 0, 1)
    al = np.where(al < .06, 0, al)
    solid = nd.binary_erosion(al > .985, iterations=1)
    lab, n = nd.label(al > .3)                                     # specks of a dirty backdrop
    if n > 1:
        size = np.bincount(lab.ravel())
        al = np.where(np.isin(lab, np.flatnonzero(size < 60)) & (lab > 0), 0, al)
    if not solid.any():
        return whole
    near = nd.binary_dilation(~solid, iterations=1) & (al > 0)
    iy, ix = nd.distance_transform_edt(~solid, return_distances=False, return_indices=True)
    out = im.copy()
    out[near] = im[iy[near], ix[near]]
    ring = nd.binary_dilation(al < .5, iterations=4)               # green light reflected on the outline
    lim = np.maximum(out[..., 0], out[..., 2])
    out[..., 1] = np.where(ring, np.minimum(out[..., 1], lim * 1.02 + 2), out[..., 1])
    whole[y0:y1, x0:x1] = np.dstack([out * al[..., None], al * 255]).round().clip(0, 255).astype(np.uint8)
    return whole


def shift_of(a, b, reach=24):
    """(dx, dy) that moves picture b onto a: whole-pixel phase correlation of the outlines (half size)."""
    def edges(im):
        g = im[::2, ::2, :3].astype(np.float32).mean(-1) + im[::2, ::2, 3]
        return np.abs(nd.sobel(g, 0)) + np.abs(nd.sobel(g, 1))
    A, B = np.fft.rfft2(edges(a)), np.fft.rfft2(edges(b))
    c = np.fft.irfft2(A * np.conj(B))
    h, w = c.shape
    k = reach // 2
    win = np.roll(c, (k, k), (0, 1))[:2 * k + 1, :2 * k + 1]
    y, x = np.unravel_index(int(win.argmax()), win.shape)
    zero = win[k, k]
    if win[y, x] < zero * 1.002:                                   # no clear gain: leave it alone
        return 0, 0
    return (x - k) * 2, (y - k) * 2


def patch_region(a, b, thr=46):
    """Where a small change (eyes, mouth) sits. Returns (mask float 0..1, share of the changed pixels that lie inside the
    mask, share of the figure that changed) or (None, 0, share) when the whole drawing differs (a pose, not a patch)."""
    d = np.abs(a.astype(np.int16) - b.astype(np.int16)).max(-1) > thr
    body = max(1, int((a[..., 3] > 128).sum()))
    d = nd.binary_opening(d, iterations=1)
    changed = int(d.sum())
    if not changed:
        return None, 0., 0.
    lab, n = nd.label(nd.binary_dilation(d, iterations=max(6, a.shape[0] // 60)))
    mass = np.bincount(lab.ravel(), d.ravel().astype(float))
    mass[0] = 0
    keep = np.flatnonzero(mass > .22 * mass.max())
    m = np.isin(lab, keep)
    share = changed / body
    ys, xs = np.where(m)
    if share > .16 or (np.ptp(ys) > .62 * a.shape[0] and np.ptp(xs) > .62 * a.shape[1]):
        return None, 0., share
    m = nd.binary_dilation(m, iterations=3)
    return np.clip(nd.gaussian_filter(m.astype(np.float32), 2.5) * 1.6 - .3, 0, 1), float(mass[keep].sum() / changed), share


# ------------------------------------------------------------------ pictures
class Pyramid:
    """Smaller copies in steps of √2; pick(scale) → (big, small, mix): blended by the kernel, so a slow zoom never pops."""

    def __init__(self, a):
        self.levels = [np.ascontiguousarray(a)]
        self.pil, self.occ = None, {}

    def tiles(self, a):
        """Where picture a (one of the levels) has anything, in tiles of 8 px, grown by one tile: the kernel skips the rest."""
        if id(a) not in self.occ:
            h, w = a.shape[:2]
            q = np.zeros((-(-h // 8) * 8, -(-w // 8) * 8), bool)
            q[:h, :w] = a[..., 3] > 0
            q = q.reshape(q.shape[0] // 8, 8, q.shape[1] // 8, 8).any((1, 3))
            self.occ[id(a)] = np.ascontiguousarray(nd.binary_dilation(q, np.ones((3, 3)))).astype(np.uint8)
        return self.occ[id(a)]

    def level(self, i):
        while len(self.levels) <= i:
            if self.pil is None:
                self.pil = Image.fromarray(self.levels[0], "RGBa")
            h, w = self.levels[0].shape[:2]
            s = LEVEL ** -len(self.levels)
            im = self.pil.resize((max(2, round(w * s)), max(2, round(h * s))), Image.Resampling.BOX if s < .2 else
                                 Image.Resampling.LANCZOS)
            self.levels.append(np.ascontiguousarray(np.asarray(im)))
        return self.levels[i]

    def pick(self, scale):
        x = max(0., -np.log(max(scale, .02)) / np.log(LEVEL))
        i = int(x)
        f = x - i
        a = self.level(i)
        return (a, None, 0.) if f < .02 else (a, self.level(i + 1), f)


class Art:
    def __init__(self, folder, cache=None):
        self.dir = Path(folder).resolve()
        self.cache = Path(cache or N.CACHE) / hashlib.sha1(str(self.dir).encode()).hexdigest()[:8]
        p = self.dir / "art.toml"
        self.spec = tomllib.loads(p.read_text()) if p.exists() else {}
        self.items = {i["name"]: i for i in self.spec.get("image", [])}
        self.memo = functools.lru_cache(14)(self._sprite)
        self.plates = functools.lru_cache(3)(self._plate)
        self.masks = functools.lru_cache(8)(self._mask)
        self.keyed = functools.lru_cache(12)(self._keyed)
        self.regions = functools.lru_cache(60)(self._region)
        self.lights = functools.lru_cache(12)(self._light)
        self.poses = functools.lru_cache(200)(self._pose)

    def clear(self):
        for f in (self.memo, self.plates, self.masks, self.keyed, self.regions, self.lights):
            f.cache_clear()

    def prepare(self, names=None, threads=4):
        """Key every cutout into the disk cache (threads: numpy and scipy release the lock). Call once before a render."""
        from concurrent.futures import ThreadPoolExecutor
        if names is None:
            names = [p.stem for p in sorted(self.dir.glob("*.*")) if p.suffix in (".png", ".webp") and self.kind(p.stem) != "plate" and "." not in p.stem]
        with ThreadPoolExecutor(threads) as ex:
            list(ex.map(self._keyed, names))
        for b in sorted({self.base_of(n) for n in names}):
            self.poses(b)
        return names

    def kind(self, name):
        k = self.items.get(name, {}).get("kind")
        return k or ("plate" if name.startswith(("bg_", "plate_")) else "cutout")

    def path(self, name):
        for ext in (".png", ".webp", ".jpg"):
            for d in (self.dir, STOCK):
                if (d / (name + ext)).exists():
                    return d / (name + ext)
        raise FileNotFoundError(f"{self.dir / name}.png")

    def has(self, name):
        return any((d / (name + e)).exists() for e in (".png", ".webp", ".jpg") for d in (self.dir, STOCK))

    def variants(self, base):
        """Names that belong to base: ben_face_a → [ben_face_a, ben_face_b, …] (art.toml `of`, else the _x suffix)."""
        of = [n for n, i in self.items.items() if i.get("of") == base]
        if of or base in self.items:
            return [base] + [n for n in of if self.has(n)]
        stem = base[:-2] if base[-2:-1] == "_" else base
        return [base] + sorted(p.stem for p in self.dir.glob(f"{stem}_?.*") if p.stem != base and p.suffix in (".png", ".webp") and base[-2:-1] == "_")

    def base_of(self, name):
        if name in self.items:
            return self.items[name].get("of") or name
        if name[-2:-1] == "_" and self.has(name[:-1] + "a"):
            return name[:-1] + "a"
        return name

    def roles(self, base):
        """{"half": name, "closed": name, "m1": name, …} of a base, from `role` in art.toml."""
        return {i["role"]: n for n, i in self.items.items() if i.get("of") == base and i.get("role") and self.has(n)}

    # ---------------------------------------------------------- cutouts
    def _keyed(self, name):
        """Full-frame keyed picture, from the disk cache."""
        p = self.path(name)
        st = p.stat()
        f = self.cache / f"{name}.{VERSION}.{st.st_size}.{st.st_mtime_ns}.npy"
        if not f.exists():
            self.cache.mkdir(parents=True, exist_ok=True)
            im = Image.open(p)
            if im.mode == "RGBA" and np.asarray(im)[..., 3].min() < 200:      # already transparent
                a = np.asarray(im.convert("RGBa"))
            else:
                a = key(np.asarray(im.convert("RGB")))
            tmp = f.with_name(f"{f.name}.{os.getpid()}.tmp")
            with open(tmp, "wb") as h:
                np.save(h, a)
            tmp.replace(f)
            for old in self.cache.glob(f"{name}.k*.npy"):
                if old != f:
                    old.unlink(missing_ok=True)
        return np.load(f, mmap_mode="r")

    def _pose(self, name):
        """Geometry of a picture in base coordinates: dict(shift, box (union over the variants), base box, open edges)."""
        base = self.base_of(name)
        a = self.keyed(base)
        h, w = a.shape[:2]

        def bbox(im, dx=0, dy=0):
            ys, xs = np.where(im[..., 3] > 128)
            return np.array((xs.min() + dx, ys.min() + dy, xs.max() + 1 + dx, ys.max() + 1 + dy))
        bb = bbox(a)
        f = self.cache / f"{base}.{VERSION}.reg.json"
        names = self.variants(base)
        stamp = [[n, self.path(n).stat().st_mtime_ns, self.items.get(n, {}).get("register", True)] for n in names]
        reg = json.loads(f.read_text()) if f.exists() else {}
        if reg.get("stamp") != stamp:
            reg = dict(stamp=stamp, shift={base: (0, 0)}, box={base: [int(v) for v in bb]})
            for n in names[1:]:
                b = self.keyed(n)
                s = shift_of(a, b) if self.items.get(n, {}).get("register", True) and b.shape == a.shape else (0, 0)
                reg["shift"][n] = [int(v) for v in s]
                reg["box"][n] = [int(v) for v in bbox(b, *s)]
            tmp = f.with_name(f"{f.name}.{os.getpid()}")
            tmp.write_text(json.dumps(reg))
            tmp.replace(f)
        me = reg["box"].get(name) or [int(v) for v in bbox(self.keyed(name))]
        dx, dy = reg["shift"].get(name, (0, 0))
        im = self.keyed(name)
        al = im[..., 3] > 128                       # long contact with the picture edge = the drawing is cut there
        open_ = {k: float(v.mean()) for k, v in (("l", al[:, 1]), ("t", al[1]), ("r", al[:, -2]), ("b", al[-2])) if v.sum() > 24}
        return dict(base=base, shift=(dx, dy), box=me, basebox=[int(v) for v in bb], open=open_, size=(w, h))

    def _window(self, name):
        p = self.poses(name)
        dx, dy = p["shift"]
        x0, y0, x1, y1 = p["box"]
        return x0 - dx - 24, y0 - dy - 24, x1 - dx + 24, y1 - dy + 24

    def _region(self, name, variant):
        """The patch of `variant` over `name`: (mask, x, y, pixels) in the window of name; mask None = whole other pose."""
        x0, y0, x1, y1 = self._window(name)
        (dx, dy), (vx, vy) = self.poses(name)["shift"], self.poses(variant)["shift"]
        sx, sy = vx - dx, vy - dy
        b = crop(self.keyed(variant), x0 - sx, y0 - sy, x1 - sx, y1 - sy)
        m, _, share = patch_region(crop(self.keyed(name), x0, y0, x1, y1), b)
        if m is None:
            return None, 0, 0, b if share else None
        ys, xs = np.where(m > 0)
        x, y, X, Y = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
        return m[y:Y, x:X, None].copy(), x, y, b[y:Y, x:X].copy()

    def _light(self, name, light):
        return light_maps(crop(self.keyed(name), *self._window(name))[..., 3], *light)

    def _sprite(self, name, eyes=None, mouth=None, light=None):
        """→ (Pyramid, (x0, y0) = its corner in base picture coordinates). light: see light_maps."""
        x0, y0, x1, y1 = self._window(name)
        a = crop(self.keyed(name), x0, y0, x1, y1)
        for v in (eyes, mouth):
            if v and v != name:
                m, x, y, b = self.regions(name, v)
                if m is None:
                    a = a if b is None else b.copy()
                    continue
                q = a[y:y + b.shape[0], x:x + b.shape[1]]
                q[:] = (q * (1 - m) + b * m).round()
        if light:
            a = bake_light(a, self.lights(name, light), light)
        dx, dy = self.poses(name)["shift"]
        return Pyramid(a), (x0 + dx, y0 + dy)

    def face_spot(self, base):
        """(x, y, r) of the head in base picture pixels: art.toml head = [u, v, r] (parts of the figure box: u, v, and r of
        its height), else from the blink / mouth patches, else the top of the figure."""
        x0, y0, x1, y1 = self.poses(base)["basebox"]
        s = self.items.get(base, {}).get("head")
        if s:
            return x0 + s[0] * (x1 - x0), y0 + s[1] * (y1 - y0), s[2] * (y1 - y0)
        for v in self.variants(base)[1:]:
            m, x, y, b = self.regions(base, v)
            if m is not None:
                wx, wy = self._window(base)[:2]
                w = b.shape[1]
                return wx + x + w / 2, wy + y + b.shape[0] / 2, w * .75
        return (x0 + x1) / 2, y0 + .11 * (y1 - y0), .1 * (y1 - y0)

    def sprite(self, name, eyes=None, mouth=None, light=None):
        return self.memo(name, eyes, mouth, light)

    # ---------------------------------------------------------- plates
    def _plate(self, name, blur=0.):
        im = Image.open(self.path(name)).convert("RGB")
        if blur:
            from PIL import ImageFilter
            im = im.filter(ImageFilter.GaussianBlur(blur))
        return Pyramid(np.asarray(im.convert("RGBA")))

    def plate(self, name, blur=0.):
        return self.plates(name, round(blur, 1))

    def _mask(self, name, kind, gw, gh):
        """Which parts of a plate are alive, on the warp grid (0..1): <name>.<kind>.png if painted, else from the colours."""
        for q in (self.dir / f"{name}.{kind}.png", self.dir / f"{name}.mask.png"):
            if q.exists():
                m = np.asarray(Image.open(q).convert("L").resize((gw, gh), Image.Resampling.BOX), np.float32) / 255
                return nd.gaussian_filter(m, .8)
        im = np.asarray(Image.open(self.path(name)).convert("RGB").resize((gw * 4, gh * 4), Image.Resampling.BOX), np.float32)
        r, g, b = im[..., 0], im[..., 1], im[..., 2]
        hi, lo = im.max(-1), im.min(-1)
        sat = (hi - lo) / np.maximum(hi, 1)
        y = np.linspace(0, 1, gh * 4)[:, None]
        if kind == "fire":
            m = np.clip((r - b - 90) / 80, 0, 1) * np.clip((r - 150) / 60, 0, 1)
        elif kind == "water":
            m = np.clip((b - r - 18) / 40, 0, 1) * np.clip((sat - .18) / .2, 0, 1) * np.clip((y - .35) / .15, 0, 1)
        elif kind == "smoke":
            m = np.clip((.55 - sat) / .25, 0, 1) * np.clip((lo - 28) / 30, 0, 1) * np.clip((.75 - y) / .2, 0, 1)
        elif kind == "cloud":
            m = np.clip((.62 - y) / .25, 0, 1) * np.clip((lo - 20) / 40, 0, 1)
        else:
            m = np.ones_like(r)
        m = nd.gaussian_filter(m.astype(np.float32), 4)[2::4, 2::4]
        return np.clip(m * 1.25, 0, 1)

    def mask(self, name, kind, gw, gh):
        return self.masks(name, kind, gw, gh)


def crop(a, x0, y0, x1, y1):
    """Crop that may reach outside the picture (transparent there)."""
    h, w = a.shape[:2]
    out = np.zeros((y1 - y0, x1 - x0, a.shape[2]), a.dtype)
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
    if X1 > X0 and Y1 > Y0:
        out[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] = a[Y0:Y1, X0:X1]
    return out


def light_maps(al8, angle, rim, width, color, shade=0., shade_color=(20, 16, 50)):
    """light = (angle, rim, width, color[, shade, shade_color]): rim light from `angle` degrees (0 = right, 90 = above) as a
    cel band along that side of the outline, plus a soft shade on the far side. rim, shade 0..1; width in sprite pixels.
    → (band map, shade map); they depend on the outline only, so every face of a pose shares them."""
    al = al8.astype(np.float32) / 255
    vx, vy = np.cos(np.radians(angle)), -np.sin(np.radians(angle))
    band = far = None
    if rim:
        soft = nd.gaussian_filter(al, 1.2)
        band = np.clip((soft - slide(soft, -vx * width, -vy * width)) * 1.8 - .25, 0, 1) * al * rim
    if shade:
        g = nd.zoom(nd.gaussian_filter(al[::4, ::4], width * .4), 4, order=1)
        g = np.pad(g, ((0, 4), (0, 4)), mode="edge")[:al.shape[0], :al.shape[1]]
        far = np.clip((al - slide(g, vx * width * 3, vy * width * 3) - .34) / .10, 0, 1) * shade * al     # hard cel edge
    return band, far


def slide(a, dx, dy):
    """Whole-pixel shift with zeros coming in."""
    dx, dy = round(dx), round(dy)
    out, (h, w) = np.zeros_like(a), a.shape
    out[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] = a[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]
    return out


def bake_light(a, maps, light):
    band, far = maps
    out = a.astype(np.float32)
    al = out[..., 3:]
    if band is not None:
        lum = np.clip(out[..., 0] * .3 + out[..., 1] * .5 + out[..., 2] * .2, 0, 90) / 90     # ink stays darker than skin
        k = (band * np.maximum(lum, .55))[..., None]
        out[..., :3] += (np.array(light[3], np.float32) * (al / 255) - out[..., :3]) * k
    if far is not None:
        c = light[5] if len(light) > 5 else (20, 16, 50)
        out[..., :3] += (np.array(c, np.float32) * (al / 255) - out[..., :3]) * far[..., None]
    return np.minimum(out, al).clip(0, 255).astype(np.uint8)
