"""Sets for filmkit (isC1 2026-12-21): stage → is_sets plate. Stage key = "name[:tod][+variant][+no<layer>][+with<layer>]"
(e.g. "ferry:storm", "kai+dry", "climax:red+noraft", "treehouse+withcrab"). Animated layers are OFF unless +with<layer>.
bake(stage) → PIL RGB 2400×1350 (is_sets caches); layers(stage) → dict(far, <movables>, mid, near); marks/walk/hs_at."""
import is_sets as S

S._load()                                         # registers the painters of is_sets_sea/beach/jungle/city/home
split = lambda stage: (stage, {})                 # la-style API kept for shared helpers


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
