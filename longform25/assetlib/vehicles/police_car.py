"""police_car in side and front three-quarter view. See meta for state controls."""
from ._cars import metadata, draw_car

meta = metadata('police_car')


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    draw_car(meta, c, x, ground_y, px_per_m, facing, state)
