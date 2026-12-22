"""rankzero SETS — public API (rzA, 2026-12-22). Shots import only this file.

    import rz_sets as RS
    RS.bake("arena")                 # PIL RGB 2400x1350, everything baked (filmkit contract). blur=px for depth of field
    RS.layers("arena")               # dict: far, <under layers>, mid, fronts [(base_y, RGBA)], <movable layers>, near, off
    RS.marks(key), RS.walk(key)      # MARKS (px) / WALK floor polygons + blocks
    RS.stand(key, "ben")             # dict(x, y, hs = px height of a 1.71 m person, ppm)
    RS.seat(key, "sofa_l")           # dict(x, y = seat top, floor, hs, h_m, face, ppm)
    RS.ppm(key, y), RS.hs_at(key, y) # scale on floor row y: px per metre / px of a 1.71 m person
    RS.circle_pts(key, x, y, r=3.0)  # the 3 m circle on the ground around feet (x, y), true perspective, screen polygon
    RS.paint(key, cast, on=(), hide=())  # composes layers with cast callbacks in depth order (see its docstring)

Key = "name[:tod][+variant][+empty][+with<layer>][+no<layer>]", tod = day | dusk | night | red.
Animated or story things (vehicles, crowds, capes, vending machine, doors, KIT plate...) are separate layers;
RS.INFO_LAYERS[name] says what each one is and whether it is on by default.
CLI: python3 rz_sets.py [key|group ...] [--walk] [--sheet | --sheetonly] [--check]"""
import hashlib
import importlib
import json
import math
import os
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import rz_core as RC
from rz_core import S, circle_pts, cam_of, inside
from PIL import Image, ImageFilter

GROUPS, INFO_LAYERS = {}, {}
for _g in ("campus", "school", "class0", "home", "stadium"):
    try:
        _m = importlib.import_module("rz_sets_" + _g)
    except ModuleNotFoundError as e:
        if e.name != "rz_sets_" + _g:
            raise
        continue
    GROUPS[_g] = _m.NAMES
    INFO_LAYERS.update(_m.LAYERS)
NAMES = [n for g in GROUPS.values() for n in g]
CACHE = HERE / "out" / "sets_cache"
ASSETS = HERE / "assets"


@lru_cache(maxsize=1)
def _src():
    h = hashlib.sha1()
    for p in sorted(HERE.glob("rz_sets_*.py")) + [HERE / "rz_core.py"] + sorted(RC.LIB.glob("la_*.py")):
        h.update(p.read_bytes())
    return h.hexdigest()[:16]


def fname(key):
    return key.replace(":", "_").replace("+", "_")


def _load(key):
    d = CACHE / fname(key)
    try:
        meta = json.loads((d / "meta.json").read_text())
    except (OSError, ValueError):
        return None
    return (d, meta) if meta["src"] == _src() else None


def _store(key):
    """Bake once and write every layer to out/sets_cache/<key>/ (atomic: meta.json is written last)."""
    lay = S.bake_layers(key)
    comp = RC.compose(key, lay)
    d = CACHE / fname(key)
    os.makedirs(d, exist_ok=True)
    (d / "meta.json").unlink(missing_ok=True)
    order = []
    for k, v in lay.items():
        if k == "off":
            continue
        if k == "fronts":
            for b, im in v:
                im.save(d / f"front_{b}.png", compress_level=1)
            order.append(["fronts", [b for b, _ in v]])
        else:
            v.save(d / f"l_{k}.png", compress_level=1)
            order.append([k, None])
    comp.save(d / "comp.png", compress_level=1)
    (d / "meta.json").write_text(json.dumps(dict(src=_src(), order=order, off=list(lay["off"]), lz=RC.LAYER_Z.get(S.parse(key)[0], {}))))
    S.clear_cache()


@lru_cache(maxsize=3)
def _comp(key, blur):
    hit = _load(key)
    if not hit:
        _store(key)
        hit = _load(key)
    im = Image.open(hit[0] / "comp.png").convert("RGB")
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im


def bake(key, blur=0):
    return _comp(key, blur)


@lru_cache(maxsize=1)
def layers(key):
    hit = _load(key)
    if not hit:
        _store(key)
        hit = _load(key)
    d, meta = hit
    RC.LAYER_Z.setdefault(S.parse(key)[0], {}).update(meta["lz"])
    out = {}
    for k, extra in meta["order"]:
        if k == "fronts":
            out[k] = [(b, Image.open(d / f"front_{b}.png").convert("RGBA")) for b in extra]
        else:
            out[k] = Image.open(d / f"l_{k}.png").convert("RGB" if k == "far" else "RGBA")
    out["off"] = tuple(meta["off"])
    return out


bake_layers = layers


def marks(key):
    return S.marks(key)


def walk(key):
    return S.walk(key)


def ppm(key, y):
    return cam_of(key).ppm(y)


def hs_at(key, y):
    return RC.BEN_M * ppm(key, y)


def stand(key, name):
    m = marks(key)
    x, y = m["stand"][name]
    return dict(x=x, y=y, hs=m["hs"][name], ppm=m["ppm"][name])


def seat(key, name):
    m = marks(key)
    x, y = m["seats"][name]
    fl = m["seat_floors"][name]
    return dict(x=x, y=y, floor=fl, hs=m["seat_hs"][name], h_m=m["seat_h"][name], face=m["seat_face"][name], ppm=ppm(key, fl))


def paint(key, cast=(), on=(), hide=()):
    """RGB plate with people between the layers. cast = [(feet_y, fn(im) -> None)] draws onto the RGBA image; a person is
    painted before every front / depth layer whose base y is lower on screen than the feet. on/hide = layer names to switch."""
    return RC.compose(key, layers(key), cast, on, hide)


# ------------------------------------------------------------------ checks
def check(keys=None):
    """Numeric gate: every stand on a floor polygon and outside every block, in WORLD units; seats/rects/doors in frame;
    doors on the floor line and >= 1.12 x 1.71 m; person sizes sane; scale formula identical to the camera."""
    bad = []
    for key in keys or sorted(RC.FLOORS):
        m, cam = S.MARKS[key], RC.CAMS[key]
        for n, (xm, z) in m["world"].items():
            if not any(inside((xm, z), p) for p in RC.FLOORS[key]):
                bad.append(f"{key} stand {n} ({xm},{z}) off the floor")
            for lab, a, b, z0, z1 in RC.BLOCKS[key]:
                if a - .12 < xm < b + .12 and z0 - .12 < z < z1 + .12:
                    bad.append(f"{key} stand {n} inside block {lab}")
            x, y = m["stand"][n]
            if not any(inside((x, y + .01), p) for p in S.WALK[key]["floor"]):
                if not any(inside((x + dx, y + dy), p) for p in S.WALK[key]["floor"] for dx in (-1, 1) for dy in (-1, 1)):
                    bad.append(f"{key} stand {n} px ({x},{y}) off the px polygon")
            if abs(m["ppm"][n] - cam.ppm(y)) > max(1.5, .02 * m["ppm"][n]):
                bad.append(f"{key} stand {n} ppm {m['ppm'][n]} vs {cam.ppm(y):.1f}")
            if not n.startswith("exit") and not (0 <= x <= S.W and y <= S.H + 700):
                bad.append(f"{key} stand {n} x {x} y {y} out of frame")
        for n, (x, y) in m["seats"].items():
            if not (0 <= x <= S.W):
                bad.append(f"{key} seat {n} x {x} out of frame")
            d = m["seat_floors"][n] - y
            want = m["seat_h"][n] * cam.ppm(m["seat_floors"][n])
            if abs(d - want) > 2.5:
                bad.append(f"{key} seat {n} height {d} px, want {want:.1f}")
        for n, d in m["doors"].items():
            if len(d) == 4 and d[3] / cam.ppm(d[1]) < 1.12 * 1.71:
                bad.append(f"{key} door {n} only {d[3] / cam.ppm(d[1]):.2f} m high")
        for n, r in m["rects"].items():
            if r[2] <= 0 or r[3] <= 0:
                bad.append(f"{key} rect {n} empty {r}")
            if r[0] + r[2] < 0 or r[0] > S.W or r[1] + r[3] < 0 or r[1] > S.H:
                bad.append(f"{key} rect {n} outside the plate {r}")
        for n, t in m["tops"].items():
            if t[1] <= t[0]:
                bad.append(f"{key} top {n} {t}")
    return bad


def _main():
    a = [x for x in sys.argv[1:] if not x.startswith("-")]
    if "--check" in sys.argv:
        bad = check()
        print("\n".join(bad) or "check OK", f"({len(RC.FLOORS)} mark sets, {sum(len(S.MARKS[k]['stand']) for k in RC.FLOORS)} stands)")
        if not a:
            return
    keys = [k for g in (a or list(GROUPS)) for k in GROUPS.get(g, [g])]
    wk, sh = "--walk" in sys.argv, "--sheet" in sys.argv or "--sheetonly" in sys.argv
    out = HERE / "out" / "sets_walk" if wk else ASSETS
    os.makedirs(out, exist_ok=True)
    for key in keys if "--sheetonly" not in sys.argv else ():
        im = bake(key)
        if wk:
            im = S.walk_overlay(im, key)
            im.convert("RGB").resize((1600, 900)).save(out / f"walk_{fname(key)}.png")
        else:
            im.save(out / f"sets_{fname(key)}.png", optimize=False)
        _comp.cache_clear()
        S.clear_cache()
        print("wrote", fname(key), flush=True)
    if sh:
        for g in (a or list(GROUPS)):
            if g in GROUPS:
                S.sheet([(k, ASSETS / f"sets_{fname(k)}.png") for k in GROUPS[g]], ASSETS / f"sets_sheet_{g}.png")
                print("wrote sheet", g)


if __name__ == "__main__":
    _main()
