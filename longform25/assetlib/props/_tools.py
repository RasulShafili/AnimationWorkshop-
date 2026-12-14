"""Local artwork in mm from top centre. Public contacts in metres, y up."""
from contextlib import contextmanager
import cairo
from ..core import _save, _word

def asset(name, w, h, grip, **states):
    point = tuple(v / 1000 for v in grip)
    return dict(name=name, size_m=(w/1000, h/1000), anchor="bottom centre",
                grip=point, contacts={"grip": point}, animatable=states)

@contextmanager
def frame(c, x, y, ppm, facing, height):
    with _save(c):
        c.translate(x, y)
        c.scale(facing*ppm/1000, ppm/1000)
        c.translate(0, -height)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        yield

def label(c, facing, text, cx, y, w, h, ink):
    with _save(c):
        c.translate(cx, y)
        c.scale(facing, 1)
        _word(c, text, -w/2, 0, w, h, ink)
