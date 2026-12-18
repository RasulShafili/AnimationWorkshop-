"""Sets for filmkit: stage name → nv_sets (valley + real-world sets). Stage = "<set>[:night][+opt]".
Options per stage key in OPTS (e.g. the mountain without the hoodie on the branch). bake(stage) → PIL 2400×1350.
layers(stage) → dict(far RGB, mid RGBA, near RGBA) for parallax (nv_kit.parallax)."""
import nv_sets as V

OPTS = {
    "mountain_top+nohoodie": dict(hoodie=False),
    "garden_gate:night+closed": dict(closed=True),
    "garden_gate+closed": dict(closed=True),
}


def split(stage):
    base = stage.split("+")[0]
    name, _, tod = base.partition(":")
    return name, tod or "day", OPTS.get(stage, {})


def bake(stage):
    name, tod, o = split(stage)
    return V.bake(name, tod, **o)


def layers(stage):
    name, tod, o = split(stage)
    return V.bake_layers(name, tod, **o)


def marks(stage):
    return V.MARKS[split(stage)[0]]
