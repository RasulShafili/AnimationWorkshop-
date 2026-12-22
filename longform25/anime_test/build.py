"""Anime key-art test: 23.17 s of rankzero's opening (same sound), layered AI illustrations animated in code.
usage: build.py <k> <n>   render every n-th block k → out/f/%05d.jpg      build.py still <frame> ...  → out/s_<frame>.jpg
Characters change drawings on twos/threes like TV anime; camera, embers and fire warp run at 30 fps."""
import sys, math, functools
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd

HERE = Path(__file__).parent; ART = HERE / "art"; W, H, FPS, END = 1920, 1080, 30, 695
FONT = next(iter(sorted(Path("/usr/share/fonts").rglob("*[Bb]old*.ttf"))), None)


def ease(x):
    x = min(1., max(0., x)); return x * x * (3 - 2 * x)


@functools.lru_cache(16)
def plate(name, over=1.16):
    im = Image.open(ART / f"{name}.png").convert("RGB")
    w, h = im.size; s = max(W * over / w, H * over / h)
    im = im.resize((round(w * s), round(h * s)), 1); w, h = im.size
    x, y = (w - round(W * over)) // 2, (h - round(H * over)) // 2
    return np.asarray(im.crop((x, y, x + round(W * over), y + round(H * over)))).astype(np.float32)


@functools.lru_cache(8)
def fire_mask(name):
    a = plate(name); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.clip((r - b - 90) / 80, 0, 1) * np.clip((r - 150) / 60, 0, 1)
    return nd.gaussian_filter(m, 14)


@functools.lru_cache(4)
def noise(shape, seed):
    n = nd.gaussian_filter(np.random.default_rng(seed).standard_normal((shape[0] // 8 + 1, shape[1] // 8 + 1)), 5, mode="wrap")
    return (n / np.abs(n).max()).astype(np.float32)


def bilinear(a, x, y):
    h, w = a.shape[:2]; x = np.clip(x, 0, w - 1.01); y = np.clip(y, 0, h - 1.01)
    x0, y0 = x.astype(np.int32), y.astype(np.int32); fx, fy = (x - x0)[..., None], (y - y0)[..., None]
    f = a.reshape(-1, a.shape[2]); i = y0 * w + x0
    return (f[i] * (1 - fx) + f[i + 1] * fx) * (1 - fy) + (f[i + w] * (1 - fx) + f[i + w + 1] * fx) * fy


@functools.lru_cache(1)
def grid():
    return np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))


def camera(name, t, zoom=1., dx=0., dy=0., roll=0., warp=11., swirl=0.):
    """plate seen by the camera; only fiery pixels are warped by upward-moving noise, so buildings stay still."""
    a = plate(name); h, w = a.shape[:2]; X, Y = grid(); s = w / W / zoom
    c, sn = math.cos(roll) * s, math.sin(roll) * s
    u = (X - W / 2) * c - (Y - H / 2) * sn + w / 2 + dx; v = (X - W / 2) * sn + (Y - H / 2) * c + h / 2 + dy
    if warp:
        ui = np.clip(u, 0, w - 1).astype(np.int32); vi = np.clip(v, 0, h - 1).astype(np.int32)
        n1, n2 = noise((h, w), 1), noise((h, w), 2); nh, nw = n1.shape; m = fire_mask(name)[vi, ui] * warp
        p = (vi / 8 + t * 34); q = p.astype(np.int32); f = p - q; ux = np.minimum(ui // 8, nw - 1)
        du = n1[q % nh, ux] * (1 - f) + n1[(q + 1) % nh, ux] * f; dv = n2[q % nh, ux] * (1 - f) + n2[(q + 1) % nh, ux] * f
        du, dv = nd.uniform_filter(du, 9), nd.uniform_filter(dv, 9)
        u = u + du * m * 1.2; v = v + dv * m * 1.8
    return bilinear(a, u.astype(np.float32), v.astype(np.float32))


@functools.lru_cache(40)
def cut(name):
    """green screen → premultiplied RGBA float, cropped with the box of the FIRST variant so that variants register."""
    im = np.asarray(Image.open(ART / f"{name}.png").convert("RGB")).astype(np.float32)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]; ex = g - np.maximum(r, b)
    al = np.clip(1 - (ex - 24) / 90, 0, 1); al = nd.minimum_filter(al, 2)
    lim = np.maximum(r, b); g2 = np.minimum(g, lim + 6 * (al > .98) * 4)
    rgb = np.stack([r, g2, b], -1)
    return np.dstack([rgb * al[..., None], al * 255.])


@functools.lru_cache(20)
def box(base):
    a = cut(base)[..., 3] > 128; ys, xs = np.where(a)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


@functools.lru_cache(60)
def sprite(name, base, hpx):
    x0, y0, x1, y1 = box(base); a = cut(name); p = 30
    a = np.pad(a, ((p, p), (p, p), (0, 0)))[y0:y1 + 2 * p, x0:x1 + 2 * p]
    if name.startswith("flame"):                              # soft foot: no straight cut on the ground
        n = a.shape[0]; e = n - p; r = np.clip((e - np.arange(n)) / (.20 * (y1 - y0)), 0, 1) ** .8; a = a * r[:, None, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA"); s = hpx / (y1 - y0)
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), 1)


def put(f, name, base, x, y, h, rot=0., scale=1., alpha=1., light=(1., 1., 1.), blur=0, flip=False, anchor=.5):
    """paste a cutout; (x, y) = bottom centre (anchor 1.) or centre (.5) of the figure, h = height in px at scale 1."""
    im = sprite(name, base, round(h))
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    s = scale; ow, oh = im.size
    c, sn = math.cos(rot) / s, math.sin(rot) / s
    # output pixel → sprite pixel (subpixel accurate: no shaking on slow moves)
    ax, ay = ow / 2, oh * anchor if anchor != 1. else oh - 30 * h / max(1, oh)
    R = int(math.hypot(ow, oh) * s) + 4; X0, Y0 = max(0, int(x - R)), max(0, int(y - R)); X1, Y1 = min(W, int(x + R)), min(H, int(y + R))
    if X1 <= X0 or Y1 <= Y0: return f
    dx, dy = X0 - x, Y0 - y
    o = im.transform((X1 - X0, Y1 - Y0), Image.AFFINE, (c, sn, ax + dx * c + dy * sn, -sn, c, ay - dx * sn + dy * c), Image.BICUBIC)
    if blur: o = o.filter(ImageFilter.GaussianBlur(blur))
    o = np.asarray(o).astype(np.float32); a = o[..., 3:] / 255 * alpha
    f[Y0:Y1, X0:X1] = f[Y0:Y1, X0:X1] * (1 - a) + o[..., :3] * alpha * np.array(light, np.float32)
    return f


def embers(f, t, n=70, seed=3, wind=60, up=260, size=3.4, col=(255, 190, 70)):
    im = Image.new("L", (W // 2, H // 2)); d = ImageDraw.Draw(im); r = np.random.default_rng(seed).random((n, 5))
    for a, b, c, e, g in r:
        life = (b + t * (.25 + .5 * c)) % 1; x = (a * W * 1.2 - 100 + wind * t * (1 + e) + 40 * math.sin(t * 3 + g * 9)) % (W + 80) - 40
        y = H + 40 - life * (up * 5); s = size * (.4 + e) * (1 - life * .6) / 2
        d.ellipse([x / 2 - s, y / 2 - s * 1.5, x / 2 + s, y / 2 + s * 1.5], fill=int(255 * min(1, 3 * (1 - life))))
    g = im.filter(ImageFilter.GaussianBlur(5)); m = np.asarray(im.resize((W, H), 2)).astype(np.float32) + np.asarray(g.resize((W, H), 2)).astype(np.float32) * 1.6
    return f + m[..., None] / 255 * np.array(col, np.float32)


def speed(f, t, cx=W / 2, cy=H / 2, amt=1., seed=0, inner=.62, col=255):
    """white manga speed lines from the frame edge towards (cx, cy); redrawn on twos."""
    im = Image.new("L", (W, H)); d = ImageDraw.Draw(im); r = np.random.default_rng(int(t * 15) * 7 + seed)
    for _ in range(46):
        a = r.random() * math.tau; q = inner + r.random() * .3; w = .004 + r.random() * .010; R = 1300
        d.polygon([(cx + math.cos(a) * R * q, cy + math.sin(a) * R * q * .7), (cx + math.cos(a - w) * R * 1.5, cy + math.sin(a - w) * R * 1.5), (cx + math.cos(a + w) * R * 1.5, cy + math.sin(a + w) * R * 1.5)], fill=255)
    m = np.asarray(im).astype(np.float32)[..., None] / 255 * .7 * amt
    return f * (1 - m) + col * m


def glow(f, x, y, r, col, a):
    X, Y = grid(); return f + np.exp(-(((X - x) ** 2 + (Y - y) ** 2) / (r * r)))[..., None] * np.array(col, np.float32) * a


def grade(f, t, vig=.34, flick=.05):
    X, Y = grid(); v = 1 - vig * (((X / W - .5) * 1.5) ** 2 + ((Y / H - .5) * 1.5) ** 2) * 1.3
    f = f * (v * (1 + flick * math.sin(t * 17) * math.sin(t * 7.3)))[..., None]
    lo = np.clip(f - 185, 0, 255)[::4, ::4]; b = nd.gaussian_filter(lo, (9, 9, 0)); b = np.asarray(Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).resize((W, H), 2)).astype(np.float32)
    return f + b * .55


def shake(t, a):
    k = int(t * 15); r = np.random.default_rng(k).random(2) - .5; return r[0] * 2 * a, r[1] * 2 * a


exec(open(HERE / "shots.py").read())


def frame(n):
    for a, b, fn in SHOTS:
        if a <= n < b:
            f = fn((n - a) / FPS, (n - a) / (b - a), n / FPS)
            return Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))


if __name__ == "__main__":
    (HERE / "out/f").mkdir(parents=True, exist_ok=True)
    if sys.argv[1] == "still":
        for n in map(int, sys.argv[2:]): frame(n).resize((960, 540), 1).save(HERE / f"out/s_{n:05d}.jpg", quality=90)
    elif sys.argv[1] == "list":        # list k n a-b a-b ...: every n-th frame of the ranges
        k, n = int(sys.argv[2]), int(sys.argv[3]); L = [i for r in sys.argv[4:] for i in range(*map(int, r.split("-")))]
        q = math.ceil(len(L) / n)
        for i in L[k * q:(k + 1) * q]: frame(i).save(HERE / f"out/f/{i:05d}.jpg", quality=94)
    else:
        k, n = int(sys.argv[1]), int(sys.argv[2]); L = math.ceil(END / n)
        for i in range(k * L, min(END, (k + 1) * L)): frame(i).save(HERE / f"out/f/{i:05d}.jpg", quality=94)
