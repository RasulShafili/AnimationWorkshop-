"""lib_anime SET LIBRARY — public API (libA, 2026-12-21). See README.md.

    import sys; sys.path.insert(0, ".../longform25/lib_anime")
    import sets_lib as SL
    pl = SL.classroom(tod="night", palette=1, clutter=2, empty=True)      # one function per set
    pl.comp            # PIL RGB 2400x1350 (everything baked)
    pl.layers          # dict far / mid / fronts [(base_y, RGBA)] / <movables> / near / off
    pl.marks, pl.walk  # MARKS + WALK for this key
    SL.bake("classroom:night+p1+c2+empty")                               # same thing by stage key
    SL.marks(key), SL.walk(key), SL.layers(key), SL.hs_at(key, y), SL.seat(key, "r1c2")

Sets: classroom, hallway, cafeteria, school_front, kitchen, living_room, bedroom, front_yard, city_street, park_lake,
stadium, hospital_room, news_studio, supermarket, rooftop, forest_path, mountain_cliff, reef, space_station, castle_hall.
CLI:  python3 sets_lib.py [group|name|key ...] [--walk] [--sheet]  -> plates/<key>.png (+ sheets/sheet_<group>.png)"""
import importlib
import math
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import la_core as S
from la_core import (W, H, F, VX, YV, EYE, FOC, PPM, HREF, SEAT_M, TABLE_M, COUNTER_M, BED_M, pt, pz, zy, yz, P,
                     parse, bake, bake_layers, marks, walk, hs_at, clear_cache, walk_overlay)

GROUP_MODULES = ("school", "home", "city", "venue", "wild")
GROUPS = {}
for _g in GROUP_MODULES:
    try:
        _m = importlib.import_module("sets_" + _g)
    except ModuleNotFoundError as e:
        if e.name != "sets_" + _g:
            raise
        continue
    GROUPS[_g] = _m.NAMES

NAMES = [n for g in GROUPS.values() for n in g if ":" not in n and "+" not in n]
NAMES = list(dict.fromkeys(NAMES))


class Plate:
    def __init__(self, key, **kw):
        self.key = key
        self._kw = kw

    @property
    def comp(self):
        return bake(self.key, **self._kw)

    @property
    def layers(self):
        return bake_layers(self.key, **self._kw)

    @property
    def marks(self):
        return marks(self.key)

    @property
    def walk(self):
        return walk(self.key)

    def blur(self, px):
        return bake(self.key, blur=px, **self._kw)

    def hs_at(self, y):
        return hs_at(self.key, y)


def plate(name, tod=None, palette=0, clutter=1, empty=False, variant="", flags=None):
    """Plate for set `name`. palette = index (0..2) or dict of colour overrides. flags = {"bus": True, "fish": False}."""
    key = name + (f":{tod}" if tod else "")
    if variant:
        key += "+" + variant
    if empty:
        key += "+empty"
    for k, v in (flags or {}).items():
        key += ("+with" if v else "+no") + k
    if isinstance(palette, dict):
        key += f"+c{clutter}"
        return Plate(key, palette=palette)
    return Plate(key + f"+p{palette}+c{clutter}")


def _make(name):
    def fn(tod="day", palette=0, clutter=1, empty=False, variant="", flags=None):
        return plate(name, tod, palette, clutter, empty, variant, flags)
    fn.__name__ = name
    fn.__doc__ = f"{name}: {S.INFO.get(name, '')}\nvariants: {S.MARKS.get(name, {}).get('variants', [])}"
    return fn


for _n in S.DRAW:
    globals()[_n] = _make(_n)


def seat(key, name):
    """Seat info: dict(x, y (seat top = hips), floor (feet y of the seat), hs (1.71 m px there), h_m, face)."""
    m = marks(key)
    x, y = m["seats"][name]
    return dict(x=x, y=y, floor=m["seat_floors"].get(name, m["floor_y"]), hs=m["seat_hs"][name], h_m=m["seat_h"][name],
                face=m["seat_face"][name])


def stand(key, name):
    """Stand spot: dict(x, y (feet), hs)."""
    m = marks(key)
    x, y = m["stand"][name]
    return dict(x=x, y=y, hs=m["hs"][name])


def rig_floor(seat_info, rig_seat_top, Hs):
    """Feet line for a rig whose seat_top (fraction of Hs) differs from the plate: hips land exactly on the seat."""
    return seat_info["y"] + rig_seat_top * Hs


def _fname(key):
    return key.replace(":", "_").replace("+", "_") + ".png"


def _main():
    out = HERE / "plates"
    os.makedirs(out, exist_ok=True)
    os.makedirs(HERE / "sheets", exist_ok=True)
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    wk = "--walk" in sys.argv
    groups = {g: v for g, v in GROUPS.items() if g in args} or (GROUPS if not args else {})
    jobs = [(g, k) for g, ks in groups.items() for k in ks] + [("x", k) for k in args if k not in GROUPS]
    by = {}
    for g, key in jobs:
        im = bake(key)
        if wk:
            im = walk_overlay(im, key)
        fn = _fname(key) if not wk else _fname(key)[:-4] + "_walk.png"
        im.save(out / fn)
        by.setdefault(g, []).append((key, out / fn))
        clear_cache()
        print("wrote", fn, flush=True)
    if "--sheet" in sys.argv or any(a in GROUPS for a in args) or not args:
        for g, items in by.items():
            name = f"sheet_{g}{'_walk' if wk else ''}.png"
            S.sheet(items, HERE / "sheets" / name)
            print("wrote sheets/" + name)


if __name__ == "__main__":
    _main()
