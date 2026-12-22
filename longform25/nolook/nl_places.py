"""No Look: every place except festival, lawn and tower_air (those: nl_fest). Shots import only this module.

    import nl_places as NP
    sc = NP.Scene("street:night")                                             # one per shot, keep it between the frames
    sc.draw(c, t, movers=[NP.man("street:night", "hero", "walk", "BEN", t)], extra=dict(dark=t / 4, clock=(1, 50)))
    sc = NP.Scene("roofs:night"); sc.draw(c, t, movers=[NP.man("roofs:night", "fly", "glide", "BEN", t, travel=False)], extra=dict(speed=420))

c = plate pixels (2400 x 1350) under any camera; NP.camera(key, "ridge") -> (cx, cy, zoom) of a named framing; NP.framings(key) lists them.
NP.at / NP.sit / NP.man = marks, seats, raised and air marks. NP.bake(key) = still plate. NP.CATALOG[name] = one line about every place,
NP.marks(key)["note"] = layers and extras. Review sheets: python3 nl_places_review.py <place>; pictures in assets/places_*.jpg."""
import importlib
from nl_places_core import *                                       # noqa: F401,F403
from nl_places_core import HERE, S                                 # noqa: F401

for _n in ("roofs", "street", "home", "hall", "school", "rooms"):
    if (HERE / f"nl_places_{_n}.py").exists():
        _m = importlib.import_module("nl_places_" + _n)
        globals().update({k: v for k, v in vars(_m).items() if getattr(v, "__module__", "") == _m.__name__ and not k.startswith("_")})
CATALOG = {k: S.INFO[v.split("+")[0]] for k, v in ALIAS.items()}   # noqa: F405


def stage(key):
    """filmkit sets.stage: storyboard key -> library key (works with SL.camera, SL.marks, walk_zone)"""
    return resolve(key)                                            # noqa: F405


def mine(key):
    return key.partition(":")[0].split("+")[0] in ALIAS            # noqa: F405
