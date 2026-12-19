"""Sets for filmkit: stage → la_sets plate. Stage = "<set>[:tod][+variant][+shot option]".
Shot options (OPTS) strip the plate's baked moving props so the shot animates them (bus, tow truck, van, train…).
bake(stage) → PIL RGB 2400×1350 (cached); layers(stage) → dict(far, mid, near[, bus, tow]); marks(stage)."""
from functools import lru_cache

import la_sets as S

OPTS = {
    "+bare": dict(visibility=0),
    "+lift": dict(elephant=False),
    "+seat": dict(bench=False),
    "+empty": dict(bus=False, tow=False, rain=False),     # river_bridge:storm — bus, tow truck and rain by the shot
    "+notow": dict(tow=False, rain=False),
    "+norain": dict(rain=False),
    "+novan": dict(van=False),
    "+notrain": dict(train=False),
    "+nokite": dict(kite=False),
    "+notruck": dict(truck=False),
    "+nobeam": dict(beam=False),
    "+nobus": dict(bus=False),
    "+nobirds": dict(birds=False),
    "+chess": dict(chess=True),
}


def split(stage):
    """'river_bridge:storm+empty' → ('river_bridge:storm', {bus: False, …})."""
    for key, o in OPTS.items():
        if stage.endswith(key):
            return stage[:-len(key)], dict(o)
    return stage, {}


@lru_cache(maxsize=6)
def bake(stage):
    name, o = split(stage)
    return S.bake(name, **o)


def layers(stage):
    name, o = split(stage)
    return S.bake_layers(name, **o)


def marks(stage):
    name, _ = split(stage)
    base = name.split("+")[0].split(":")[0]
    return S.MARKS.get(name) or S.MARKS[base]


def walk(stage):
    name, _ = split(stage)
    base = name.split("+")[0].split(":")[0]
    return S.WALK.get(name) or S.WALK.get(base, {})
