"""lib_anime SET LIBRARY: public API. Shots import only this file (full guide: README.md, pictures: catalog.html).

    import sets_lib as SL
    SL.bake("living_room:night")                 # PIL RGB 2400x1350, all baked (filmkit `sets.bake` contract); blur=px = depth of field
    SL.paint(key, cast=[(feet_y, fn)], t=sec)    # people sorted by depth between the furniture layers, clouds drift with t
    SL.stand(key, "center"), SL.seat(key, "sofa_l")   # dict(x, y, hs = px height of a 1.71 m person, ...); feet of a sitter = seat["floor"]
    SL.marks(key), SL.walk(key), SL.hs_at(key, y), SL.ppm(key, y), SL.layers(key)
    SL.camera(key, "medium")                     # (cx, cy, zoom) for a filmkit beat; names: SL.framings(key)
    SL.find("night street"), SL.INFO[name]       # search / one-line description

Key = "name[:tod][+variant][+p<0-5>][+empty][+with<layer>][+no<layer>]"
  tod: day dusk night sunrise storm red    p: 0 teal 1 violet 2 brick 3 leaf 4 amber 5 rose
  bake/paint(..., text={"OLD SIGN": "NEW SIGN"}) replaces a sign's words.
CLI: python3 sets_lib.py [key|set ...] [--check] [--list]     QA sheets: python3 sets_qa.py <set ...>"""
import importlib
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import la_core as S
import sets_engine as R
from la_core import W, H, F, HREF, SEAT_M, TABLE_M, COUNTER_M, BED_M, parse, marks, walk, walk_overlay
from sets_engine import circle_pts, framings, inside, THEMES, TEXT

MODULES = ("home", "school", "academy", "campus", "stadium", "city", "venue", "place", "nature", "fantasy")
GROUPS, LAYERS, INFO = {}, {}, S.INFO
for _g in MODULES:
    try:
        _m = importlib.import_module("sets_" + _g)
    except ModuleNotFoundError as e:
        if e.name != "sets_" + _g:
            raise
        continue
    GROUPS[_g] = _m.NAMES                                          # keys shown in the catalogue
    LAYERS.update(getattr(_m, "LAYERS", {}))
    for _k in _m.NAMES:
        R.MODULE.setdefault(parse(_k)[0], _m.__file__)
NAMES = list(dict.fromkeys(parse(k)[0] for g in GROUPS.values() for k in g))
BEN_M = S.BEN_M
for _m in S.MARKS.values():                                        # every set answers to "center" (the old school sets did not)
    if _m.get("stand") and "center" not in _m["stand"]:
        _n = min((k for k in _m["stand"] if not k.startswith("exit")), key=lambda k: abs(_m["stand"][k][0] - 1200), default=None)
        if _n:
            _m["stand"]["center"], _m["hs"]["center"] = _m["stand"][_n], _m["hs"][_n]


@lru_cache(maxsize=3)
def _bake(key, blur, text):
    im = R.paint(key, text=dict(text) if text else None)
    if blur:
        from PIL import ImageFilter
        im = im.filter(ImageFilter.GaussianBlur(blur))
    return im


def bake(key, blur=0, text=None):
    return _bake(key, blur, tuple(sorted(text.items())) if text else None)


def paint(key, cast=(), on=(), hide=(), t=0., text=None, wind=14.):
    """RGB plate with people. cast = [(feet_y, fn(im_rgba))]. on/hide = movable layers (LAYERS[name])."""
    return R.paint(key, cast, on, hide, t, True, text, wind)


def layers(key):
    """Paint order for own compositing: dict(far, <under>, mid, fronts [(base_y, RGBA)], <movable>, near, off, sky, clouds, farfg)."""
    lay, meta = R._stack(key)
    far = lay["sky"].copy()
    if "clouds" in lay:
        far.alpha_composite(lay["clouds"])
    far.alpha_composite(lay["farfg"])
    out = dict(far=far.convert("RGB"))
    out.update({k: lay[k] for k in lay if k in meta["under"]})
    out["mid"] = lay["mid"]
    out["fronts"] = [(int(k[6:]), lay[k]) for k in lay if k.startswith("front_")]
    out.update({k: v for k, v in lay.items() if k not in meta["under"] and k not in ("sky", "clouds", "farfg", "mid", "near") and not k.startswith("front_")})
    out["near"] = lay.get("near") or __import__("PIL.Image").Image.new("RGBA", (W, H))
    out["off"] = tuple(meta["off"])
    return out


bake_layers = layers


def cast_layer(fn):
    """Wrap a cairo painter fn(c) as a paint() cast callback: [(feet_y, SL.cast_layer(lambda c: C.draw(c, ...)))]."""
    import cairo
    import numpy as np
    from PIL import Image

    def go(im):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        fn(cairo.Context(s)); s.flush()
        a = np.ndarray((H, W, 4), np.uint8, s.get_data())
        ys, xs = np.nonzero(a[..., 3].any(1))[0], np.nonzero(a[..., 3].any(0))[0]
        if not len(ys):
            return
        y0, y1, x0, x1 = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1
        q = a[y0:y1, x0:x1].astype(np.float32)
        al = q[..., 3:4]
        rgb = np.where(al > 0, q[..., 2::-1] * 255 / np.maximum(al, 1), 0)
        im.alpha_composite(Image.fromarray(np.clip(np.concatenate([rgb, al], 2), 0, 255).astype(np.uint8), "RGBA"), (int(x0), int(y0)))
    return go


def ppm(key, y):
    """px per metre on floor row y."""
    m = marks(key)
    return m["href"] / BEN_M * (y - m["yv"]) / (m["yref"] - m["yv"])


def hs_at(key, y):
    """px height of a 1.71 m person whose feet are at y."""
    return BEN_M * ppm(key, y)


def stand(key, name="center"):
    m = marks(key)
    x, y = m["stand"][name]
    return dict(x=x, y=y, hs=m["hs"][name], ppm=ppm(key, y))


def seat(key, name):
    """x, y = seat top (hips), floor = feet y, hs, h_m, face."""
    m = marks(key)
    x, y = m["seats"][name]
    fl = m["seat_floors"].get(name, m["floor_y"])
    return dict(x=x, y=y, floor=fl, hs=m["seat_hs"][name], h_m=m["seat_h"][name], face=m["seat_face"][name], ppm=ppm(key, fl))


def rig_floor(seat_info, rig_seat_top, Hs):
    """Feet line for a rig whose seat_top (fraction of Hs) differs from the plate: hips land exactly on the seat."""
    return seat_info["y"] + rig_seat_top * Hs


def camera(key, name="medium"):
    """(cx, cy, zoom) of a named framing, in filmkit camera units (zoom = output px per world px, 1920 px wide)."""
    x, y, w, h = framings(key)[name]
    return (x + w / 2, y + h / 2, 1920 / w)


def find(words):
    """Sets whose name, description, group or layers contain every word."""
    ws = words.lower().split()
    g = {parse(k)[0]: a for a, ks in GROUPS.items() for k in ks}
    import la_status
    return la_status.keep("set", [n for n in NAMES if all(w in " ".join((n, INFO.get(n, ""), g.get(n, ""), str(LAYERS.get(n, "")), str(marks(n).get("note", "")))).lower().replace("_", " ") for w in ws)])


# ------------------------------------------------------------------ numeric gate
def check(keys=None):
    """Every stand on a floor polygon and outside every block (world metres); seats in frame at the right height; doors on the
    floor and >= 1.12 x 1.71 m high; one scale formula."""
    bad = []
    for key in keys or sorted(R.FLOORS):
        m, cam = S.MARKS[key], R.CAMS[key]
        for n, (xm, z) in m["world"].items():
            if not any(inside((xm, z), p) for p in R.FLOORS[key]):
                bad.append(f"{key} stand {n} ({xm},{z}) off the floor")
            for lab, a, b, z0, z1 in R.BLOCKS[key]:
                if a - .12 < xm < b + .12 and z0 - .12 < z < z1 + .12:
                    bad.append(f"{key} stand {n} inside block {lab}")
            x, y = m["stand"][n]
            if abs(ppm(key, y) - cam.ppm(y)) > max(1.5, .02 * cam.ppm(y)):
                bad.append(f"{key} stand {n} ppm {ppm(key, y):.1f} vs {cam.ppm(y):.1f}")
            if not n.startswith("exit") and not (0 <= x <= W and y <= H + 700):
                bad.append(f"{key} stand {n} x {x} y {y} out of frame")
        for n, (x, y) in m["seats"].items():
            if not n.startswith("exit") and not (0 <= x <= W):
                bad.append(f"{key} seat {n} x {x} out of frame")
            d, want = m["seat_floors"][n] - y, m["seat_h"][n] * cam.ppm(m["seat_floors"][n])
            if abs(d - want) > 2.5:
                bad.append(f"{key} seat {n} height {d} px, want {want:.1f}")
        for n, d in m["doors"].items():
            if len(d) == 4 and d[3] / cam.ppm(d[1]) < 1.12 * 1.71:
                bad.append(f"{key} door {n} only {d[3] / cam.ppm(d[1]):.2f} m high")
        for n, r in m["rects"].items():
            if r[2] <= 0 or r[3] <= 0 or r[0] + r[2] < 0 or r[0] > W or r[1] + r[3] < 0 or r[1] > H:
                bad.append(f"{key} rect {n} outside the plate {r}")
        for n, t in m["tops"].items():
            if t[1] <= t[0]:
                bad.append(f"{key} top {n} {t}")
    return bad


def _main():
    a = [x for x in sys.argv[1:] if not x.startswith("-")]
    if "--list" in sys.argv:
        for g, ks in GROUPS.items():
            for n in dict.fromkeys(parse(k)[0] for k in ks):
                print(f"{g:8} {n:16} {INFO.get(n, '')}")
        return
    if "--check" in sys.argv:
        bad = check()
        print("\n".join(bad) or "check OK", f"({len(R.FLOORS)} mark sets, {sum(len(S.MARKS[k]['stand']) for k in R.FLOORS)} stands)")
        sys.exit(1 if bad else 0)
    (HERE / "plates").mkdir(exist_ok=True)
    for key in a:
        for k in GROUPS.get(key, [key]):
            bake(k).save(HERE / "plates" / (R.fname(k) + ".png"))
            print("wrote", k, flush=True)


if __name__ == "__main__":
    _main()
