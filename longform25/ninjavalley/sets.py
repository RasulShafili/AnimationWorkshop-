"""Sets: bake(stage) → PIL image of the 2400×1350 world (floor y = sets_kit.FLOOR). Bright, clean, never empty."""
from functools import lru_cache

import cairo
import ifnlib as I
import sets_kit as K

STAGES = {}


def stage(name):
    def wrap(fn):
        STAGES[name] = fn
        return fn
    return wrap


@stage("room")
def room(c):
    K.room(c, "f3e3c8", "e9cfa8")
    K.window(c, 1500, 260, 420, 360, "day")
    K.door(c, 420)


@lru_cache(maxsize=40)
def bake(name):
    surface = I.surf(K.W, K.H)
    STAGES[name](cairo.Context(surface))
    return I.to_pil(surface).convert("RGB")
