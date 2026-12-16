"""The approved fridge (home/fridge.py, untouched) crushed by heavy gravity. squash 0..1: 0 = normal,
1 = the size of a suitcase (about 0.5 m tall). The body bulges sideways, folds into accordion creases,
the door pops a gap, the feet splay. Side/front view like the fridge. Units mm.
state: squash 0..1, leak 0..1 (milk puddle), plus any fridge state (door_open is ignored when squashed > .3)."""
from math import sin, pi
from ..core import _save, _box, _grad, _line, _shape, _oval
from .kitchen_counter import _local
from . import fridge

meta = dict(name="squashed_fridge", size_m=(.8, 1.84), depth_m=.72, views=("front",),
            contacts={"top": "height = 1.84*(1-.73*squash) m"},
            animatable={"squash": (0, 1), "leak": (0, 1)})


def height_m(squash):
    return 1.84*(1-.73*max(0, min(1, squash)))


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = dict(state or {})
    q = max(0., min(1., float(st.pop("squash", 0))))
    leak = float(st.pop("leak", 0))
    if q > .3:
        st["door_open"] = 0
    sy = 1-.73*q
    sx = 1+.22*q
    if leak > 0:
        with _local(c, x, ground_y, px_per_m, facing):
            _oval(c, 120, 6, 650*leak, 32*leak, _grad(-30, 30, "fdfdf8", "e4e6e8"), "c9cdd2", 3)
    with _save(c):
        c.translate(x, ground_y)
        c.scale(sx, sy)
        fridge.draw(c, 0, 0, px_per_m, facing, st)
    if q <= .02:
        return
    with _local(c, x, ground_y, px_per_m, facing):
        H = 1840*sy
        W = 397*sx
        # bulging sides: smooth rounded panels between the creases (pinched at each fold)
        n = 4
        segs = n*2
        for side in (-1, 1):
            y0 = -H+30
            step = (H-90)/segs
            c.new_path()
            c.move_to(side*(W-24), y0)
            c.line_to(side*W, y0)
            for i in range(segs):
                ya, yb = y0+i*step, y0+(i+1)*step
                bump = side*(W+16*q*1.6)
                c.curve_to(bump, ya+step*.25, bump, yb-step*.25, side*(W-3*q), yb)
            c.line_to(side*(W-24), -60)
            c.close_path()
            from ..core import _finish
            _finish(c, _grad(-H, 0, "dfe6ee", "a4afbf"), "6d788c", 4)
        # accordion creases: dark fold + light ridge, slightly wavy
        for i in range(1, n*2):
            y = -H+30+(H-90)*i/(n*2)
            dark = i % 2 == 1
            pts = [(-W-10, y)]
            for k in range(1, 9):
                u = -W+2*W*k/8
                pts.append((u, y+(9 if k % 2 else -9)*q*(1 if dark else -.6)))
            _line(c, pts, "64708366" if dark else "ffffffaa", 14 if dark else 8)
        # dents
        for dx, dy, r in ((-150, .3, 70), (170, .62, 55), (40, .8, 40)):
            _oval(c, dx, -H*dy, r*sx, r*.5, "5b667922")
            _line(c, [(dx-r*.8, -H*dy-r*.3), (dx-r*.1, -H*dy-r*.45), (dx+r*.7, -H*dy-r*.2)], "ffffff88", 5)
        # popped door gap with the inner light
        if q > .25:
            gy = -H*.62
            _shape(c, [(-W+20, gy-10), (W-30, gy-24*q), (W-30, gy+6), (-W+20, gy+12)], "fffbd2", "707c90", 3)
        # splayed feet
        for xx in (-1, 1):
            _shape(c, [(xx*(W-90), -10), (xx*(W-10), -10), (xx*(W+30*q), 0), (xx*(W-110), 0)], "556171", "474d61", 3)
