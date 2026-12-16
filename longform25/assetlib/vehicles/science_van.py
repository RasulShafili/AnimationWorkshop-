"""White National Gravity Lab van: the approved delivery van (vehicles/van.py, untouched) repainted at draw time
by remapping its orange palette to white/silver, plus lab livery (blue stripe, logo, name, roof antenna).
Same meta/contacts as van.py. state: any van state + lights (roof beacon on, 0..1)."""
from contextlib import contextmanager
import cairo
from .. import core
from ..core import _save, _box, _line, _oval, _word, _grad, _shape
from . import van

meta = dict(van.meta, name="science_van")

PAINT = {"ff9943": "ffffff", "e85c25": "eef1f5", "bc452a": "c3cad3", "ff984e": "ffffff", "dc5428": "e1e6ec",
         "99432d": "7f8898", "ffbf72": "ffffff", "ec7135": "eef1f5", "bf4b26": "c3cad3", "ffac64": "d3d9e0"}
BLUE, NAVY = "2f6fd6", "1d3f7a"


@contextmanager
def repaint(mapping):
    """Temporarily remap hex colours used by core drawing helpers (only during this draw)."""
    orig = core._rgb

    def rgb(col):
        k = col[:6].lower()
        return orig(mapping.get(k, k)+col[6:]) if k in mapping else orig(col)
    core._rgb = rgb
    try:
        yield
    finally:
        core._rgb = orig


def _text(c, d, s, cx, y, w, h, col):
    with _save(c):
        c.translate(cx, y)
        c.scale(d, 1)
        _word(c, s, -w/2, 0, w, h, col)


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    d = 1 if facing >= 0 else -1
    with repaint(PAINT):
        van.draw(c, x, ground_y, px_per_m, facing, st)
    if st.get("view", "side") != "side":
        return
    with _save(c):
        c.translate(x, ground_y)
        c.scale(px_per_m*d/100, px_per_m/100)
        # roof beacon + antenna (side view; van roof at 2.17 m, cab end toward +x)
        _box(c, -150, -224, 60, 8, 2, "c3cad3", "7f8898", .6)
        on = float(st.get("lights", 0))
        if on:
            g = cairo.RadialGradient(-120, -229, 1, -120, -229, 40)
            g.add_color_stop_rgba(0, .55, .75, 1, .8*on)
            g.add_color_stop_rgba(1, .55, .75, 1, 0)
            _oval(c, -120, -229, 40, 40, g)
        _box(c, -132, -233, 24, 10, 4, "8fc0ff" if on else "5a6f8f", "2b3d5c", .6)
        _line(c, [(60, -217), (60, -262)], "4a5160", 1.2)
        _oval(c, 60, -263, 2, 2, "4a5160")
        # livery: blue double stripe along the lower body, logo + name on the cargo side
        for y, h, col in ((-112, 6, BLUE), (-104, 2.4, NAVY)):
            _box(c, -244, y, 488, h, 1, col)
        _oval(c, -165, -160, 24, 24, "ffffff", NAVY, 1.4)
        _oval(c, -165, -160, 6, 6, BLUE)
        with _save(c):
            c.translate(-165, -160)
            for rot in (0, 1.05, 2.1):
                c.save()
                c.rotate(rot)
                c.scale(19, 7)
                c.new_path()
                c.arc(0, 0, 1, 0, 6.283)
                c.restore()
                c.set_source_rgb(*core._rgb(BLUE)[:3])
                c.set_line_width(1.6)
                c.stroke()
        _text(c, d, "NATIONAL", -39, -188, 84, 12, NAVY)
        _text(c, d, "GRAVITY LAB", -39, -171, 112, 16, BLUE)
        _text(c, d, "FIELD UNIT 07", -39, -150, 76, 7, "6c7686")
