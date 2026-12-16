"""Concrete porch steps (3 risers up to a 0.54 m porch) with brick cheek walls and iron rails.
Views: 'front' (seen from the street, for house fronts) and 'side' (profile; climbs toward +x). Units cm.
state: view, crack 0..1 (cracks + chipped nosings + a broken corner), sink 0..1 (steps pressed into the ground,
       bottom step tilts), width_m (default 1.6, front view)."""
import random
from math import sin
from ..core import _save, _box, _grad, _line, _shape, _oval
from ..street._metal import frame
from ..home.heavy_fx import crack_star

meta = dict(name="porch_steps", size_m=(1.6, .54), depth_m=.9, views=("front", "side"),
            contacts={"treads_m": ((0, .18), (0, .36), (0, .54)), "side_treads_m": ((.14, .18), (.42, .36), (.75, .54))},
            animatable={"crack": (0, 1), "sink": (0, 1)})

CON = ("e4e1da", "cdc9c0", "aaa59b")
EDGE = "857f76"


def _bricks(c, x, y, w, h):
    _box(c, x, y, w, h, 2, _grad(y, y+h, "c8735a", "a95842"), "7f3e2e", 1.2)
    for r in range(int(h/7.5)):
        yy = y+r*7.5
        _line(c, [(x, yy), (x+w, yy)], "e8c3b088", .8)
        off = 0 if r % 2 else 9
        for bx in range(int(off), int(w), 18):
            _line(c, [(x+bx, yy), (x+bx, yy+7.5)], "e8c3b088", .8)


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    cr = max(0., min(1., float(st.get("crack", 0))))
    sk = max(0., min(1., float(st.get("sink", 0))))
    rng = random.Random(8)
    with frame(c, x, ground_y, px_per_m, facing):
        if st.get("view", "front") == "front":
            W = float(st.get("width_m", 1.6))*100
            dip = 10*sk
            for i, (rise, inset) in enumerate(((18, 0), (18, 0), (18, 0))):
                y0 = -18*(i+1)+dip*(1-i*.4)
                _box(c, -W/2, y0, W, 18, 1.5, _grad(y0, y0+18, *CON), EDGE, 1)
                _box(c, -W/2, y0, W, 3.2, 1, "f4f2ec", EDGE, .7)           # nosing
                if cr > 0:
                    for k in range(int(1+cr*3)):
                        cx = rng.uniform(-W/2+15, W/2-15)
                        _shape(c, [(cx-6*cr, y0), (cx, y0+5*cr), (cx+7*cr, y0)], "9d978d", EDGE, .6)
                    crack_star(c, rng.uniform(-W/3, W/3), y0+9, 30+40*cr, cr, seed=20+i, squash=.35, dark="6f6a62",
                               light="ffffff", lw=max(.8, px_per_m*.004))
            # cheek walls (brick) with concrete caps, and the rails
            for s in (-1, 1):
                bx = s*W/2+(0 if s > 0 else -26)
                _bricks(c, bx, -62+dip*.4, 26, 62-dip*.4)
                _box(c, bx-3, -66+dip*.4, 32, 6, 1.5, _grad(-66, -60, *CON), EDGE, .8)
                rx = s*(W/2+13)
                _line(c, [(rx, -66), (rx, -150)], "2f323b", 3.4)
                _line(c, [(rx-1, -66), (rx-1, -150)], "6b7080", 1)
                _line(c, [(rx, -148), (rx, -150)], "2f323b", 5)
                _oval(c, rx, -152, 3.2, 3.2, "2f323b")
            if cr > .6:         # broken corner of the top step
                _shape(c, [(W/2-30, -54+dip*.6), (W/2-6, -54+dip*.6), (W/2-4, -42), (W/2-20, -46)], "6d675f", EDGE, .8)
                for k in range(4):
                    _shape(c, [(W/2+4+k*6, -2), (W/2+7+k*6, -6), (W/2+10+k*6, -2)], "cdc9c0", EDGE, .5)
            return
        # side view: profile climbing toward +x, cheek wall behind
        tilt = sk*.05
        with _save(c):
            c.rotate(-tilt)
            _bricks(c, -10, -62, 100, 62)
            _box(c, -12, -66, 104, 6, 1.5, _grad(-66, -60, *CON), EDGE, .8)
            pts = [(0, 0), (0, -18), (28, -18), (28, -36), (56, -36), (56, -54), (90, -54), (90, 0)]
            _shape(c, pts, _grad(-54, 0, *CON), EDGE, 1.2)
            for i in range(3):
                xx, yy = 28*i, -18*(i+1)
                _box(c, xx-1.5, yy, 30 if i < 2 else 36, 3.2, 1, "f4f2ec", EDGE, .7)
            if cr > 0:
                for i in range(3):
                    crack_star(c, 14+28*i, -9-18*i, 18+20*cr, cr, seed=30+i, squash=.6, dark="6f6a62", light="ffffff",
                               lw=max(.8, px_per_m*.004))
                if cr > .6:
                    _shape(c, [(0, -18), (8, -18), (0, -10)], "6d675f", EDGE, .6)
            _line(c, [(4, -18), (4, -100), (90, -136)], "2f323b", 3.2)
            _line(c, [(32, -36), (32, -112)], "2f323b", 2.4)
            _line(c, [(60, -54), (60, -124)], "2f323b", 2.4)
