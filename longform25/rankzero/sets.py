"""Sets for filmkit (rzC1 2026-12-22): stage key → rz_sets plate ("name[:tod][+variant][+with<layer>][+no<layer>]").
bake(stage) → PIL RGB 2400×1350. surface(stage, layer) → one premultiplied cairo layer read straight from the plate cache
(never the whole stack: 7 GB machine). fronts(stage) → [(base_y, name)] furniture / visible movables a person can stand behind."""
from functools import lru_cache

import cairo
import numpy as np
from PIL import Image

import rz_sets as RS
import rz_core as RC
import cast as CA


def bake(stage):
    return RS.bake(stage)


marks, walk, ppm = RS.marks, RS.walk, RS.ppm


def cam(stage):
    return RC.cam_of(stage)


def scale(stage, y):
    """draw scale of any cast member whose feet are at screen row y (true metres)."""
    return RS.ppm(stage, y) / CA.PPM


def world(stage, x, y):
    return cam(stage).world(x, y)


def pt(stage, xm, z, h=0.):
    """screen point of (xm metres right of centre, z metres from the lens, h metres above the floor)."""
    return cam(stage).pt(xm, h, z)


def dist(stage, a, b):
    """floor distance in metres between two screen floor points."""
    (x1, z1), (x2, z2) = world(stage, *a), world(stage, *b)
    return ((x1 - x2) ** 2 + (z1 - z2) ** 2) ** .5


def _meta(stage):
    hit = RS._load(stage)
    if not hit:
        RS._store(stage)
        hit = RS._load(stage)
    return hit


def _vignette(stage):
    tod = RC.S.parse(stage)[1]
    v = Image.radial_gradient("L").resize((2400, 1350))
    return np.asarray(v.point(lambda q: int(max(0, q - 150) * (.2 if tod == "day" else .5)))).astype(np.float32) / 255.


@lru_cache(maxsize=10)
def surface(stage, name, vig=True):
    """(cairo surface, x, y) of a layer cropped to its ink, with the plate's vignette; None if empty."""
    d, meta = _meta(stage)
    path = d / (f"front_{name[6:]}.png" if name.startswith("front_") else f"l_{name}.png")
    if not path.exists():
        return None
    im = Image.open(path).convert("RGBA")
    bb = im.getbbox()
    if bb is None:
        return None
    a = np.asarray(im.crop(bb)).astype(np.float32)
    if vig:
        v = _vignette(stage)[bb[1]:bb[3], bb[0]:bb[2], None]
        a[..., :3] = a[..., :3] * (1 - v) + np.array([18, 16, 40], np.float32) * v
    al = a[..., 3:4] / 255.
    rgb = a[..., :3] * al
    out = np.concatenate([rgb[..., 2:3], rgb[..., 1:2], rgb[..., 0:1], a[..., 3:4]], axis=2).astype(np.uint8)
    h, w = out.shape[:2]
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    np.ndarray((h, sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :w] = out
    sf.mark_dirty()
    return sf, bb[0], bb[1]


@lru_cache(maxsize=8)
def fronts(stage):
    _, meta = _meta(stage)
    flags = RC.S.parse(stage)[3]
    lz = {k: v for k, v in meta["lz"].items()}
    out = []
    names = [k for k, _ in meta["order"]]
    for k, extra in meta["order"]:
        if k == "fronts":
            out += [(b, f"front_{b}") for b in extra]
    if "near" in names and "fronts" in names:
        for k in names[names.index("fronts") + 1:names.index("near")]:
            if flags.get(k, k not in meta["off"]):
                out.append((lz.get(k, 9000), k))
    return sorted(out)


def clear():
    surface.cache_clear()
    fronts.cache_clear()
