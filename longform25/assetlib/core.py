from contextlib import contextmanager
from functools import lru_cache
from math import atan2, cos, pi, radians, sin, tau

import cairo


@contextmanager
def _save(c):
    c.save()
    try:
        yield
    finally:
        c.restore()


@lru_cache(maxsize=256)
def _rgb(col):
    return tuple(b / 255 for b in bytes.fromhex(col if len(col) == 8 else col + "ff"))


def _paint(c, color):
    if isinstance(color, str):
        c.set_source_rgba(*_rgb(color))
    else:
        c.set_source(color)


def _grad(y0, y1, *colors):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for n, color in enumerate(colors):
        g.add_color_stop_rgba(n / (len(colors) - 1), *_rgb(color))
    return g


def _finish(c, fill, edge=None, lw=1):
    _paint(c, fill)
    if edge is None:
        c.fill()
    else:
        c.fill_preserve()
        _paint(c, edge)
        c.set_line_width(lw)
        c.stroke()


def _path(c, pts, closed=True):
    c.new_path()
    c.move_to(*pts[0])
    for p in pts[1:]:
        if len(p) == 2:
            c.line_to(*p)
        else:
            c.curve_to(*p)
    if closed:
        c.close_path()


def _shape(c, pts, *style):
    _path(c, pts)
    _finish(c, *style)


def _line(c, pts, col, w=1):
    _path(c, pts, False)
    _paint(c, col)
    c.set_line_width(w)
    c.stroke()


def _rect(c, x, y, w, h, r):
    r = min(r, w/2, h/2)
    c.new_path()
    if r == 0:
        c.rectangle(x, y, w, h)
        return
    for i, (cx, cy) in enumerate(((x+w-r, y+r), (x+w-r, y+h-r),
                                  (x+r, y+h-r), (x+r, y+r))):
        c.arc(cx, cy, r, (i-1)*pi/2, i*pi/2)
    c.close_path()


def _box(c, x, y, w, h, r, *style):
    _rect(c, x, y, w, h, r)
    _finish(c, *style)


def _oval(c, x, y, rx, ry, *style):
    with _save(c):
        c.translate(x, y)
        c.scale(rx, ry)
        c.new_path()
        c.arc(0, 0, 1, 0, tau)
    _finish(c, *style)


def _word(c, text, x, y, w, h, col, tracking=0):
    """Fit vector glyph outlines by ink bounds, independent of screen scale."""
    with _save(c):
        matrix = c.get_matrix()
        c.identity_matrix()
        c.select_font_face("Montserrat XB", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        opts = cairo.FontOptions()
        opts.set_hint_metrics(cairo.HINT_METRICS_OFF)
        opts.set_hint_style(cairo.HINT_STYLE_NONE)
        c.set_font_options(opts)
        c.set_font_size(100)
        c.new_path()
        cursor = 0
        for ch in text:
            c.move_to(cursor, 0)
            c.text_path(ch)
            cursor += c.text_extents(ch).x_advance + tracking
        l, t, r, b = c.fill_extents()
        path = c.copy_path()
        c.set_matrix(matrix)
        c.new_path()
        c.translate(x, y)
        c.scale(w / (r-l), h / (b-t))
        c.translate(-l, -t)
        c.append_path(path)
        _finish(c, col)


