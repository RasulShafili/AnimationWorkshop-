"""Sets for filmkit: stage → lo_sets plate (loA). Stage key = "<set>[:tod][+variant][+no<layer>…]" — lo_sets parses
the flags itself (e.g. "arena+nocube", "kitchen+nofridge", "driveway+nocar", "bus_stop+nobus", "oak+notree").
bake(stage) → PIL RGB 2400×1350 (lo_sets caches); layers(stage) → dict(far, mid, <movables>, near); marks/walk/hs_at."""
import lo_sets as S

split = lambda stage: (stage, {})             # la-style API kept for shared helpers


def bake(stage):
    return S.bake(stage)


def layers(stage):
    return S.bake_layers(stage)


def marks(stage):
    return S.marks(stage)


def walk(stage):
    return S.walk(stage)


def hs_at(stage, y):
    return S.hs_at(stage, y)
