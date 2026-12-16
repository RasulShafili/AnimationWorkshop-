"""Shared frame for full sets: world 2400x1350 px, floor y 1120, 365/1.45 px per metre (same as every film).
Each set module has draw_set(c, state) in that world and draw(c, x, ground_y, px_per_m, facing, state), which
places the set with its floor centre at (x, ground_y) at any scale."""
import cairo
from ..core import _save

W, H, FLOOR = 2400, 1350, 1120
PPM = 365/1.45


def rgb(col):
    return tuple(int(col[k:k+2], 16)/255 for k in (0, 2, 4))


def halo(c, x, y, rx, ry, col, a):
    with _save(c):
        c.translate(x, y)
        c.scale(rx, ry)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
        g.add_color_stop_rgba(0, *rgb(col), a)
        g.add_color_stop_rgba(.45, *rgb(col), a*.45)
        g.add_color_stop_rgba(1, *rgb(col), 0)
        c.new_path()
        c.arc(0, 0, 1, 0, 6.2832)
        c.set_source(g)
        c.fill()


def tint(c, col, a):
    c.set_source_rgba(*rgb(col), a)
    c.paint()


def place(draw_set):
    def draw(c, x, ground_y, px_per_m, facing=1, state=None):
        k = px_per_m/PPM
        with _save(c):
            c.translate(x, ground_y)
            c.scale(k, k)          # sets are never mirrored (text in the world)
            c.translate(-W/2, -FLOOR)
            c.rectangle(0, 0, W, H)
            c.clip()
            draw_set(c, state or {})
    return draw
