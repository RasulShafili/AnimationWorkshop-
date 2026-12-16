"""Bendable lamp post (same look and size as street/lamp_post.py, which stays frozen). The pole bends as a smooth
curve, stiff at the base, toward a direction or a target point ("like flowers toward the sun"). Units cm (frame 100/m).
state: bend 0..1 (0 straight, 1 = tip turned 80 deg), dir ±1 (SCREEN direction of the bend; the lamp arm
       always points that way, so the head droops toward the target like a flower),
       target (x_px, y_px) optional: bend direction taken from it, on 0..1, crack 0..1 (pavement cracks at the base)."""
from math import sin, cos, radians, atan2
import cairo
from ..core import _save, _box, _line, _oval, _shape, _grad
from ._metal import frame, pole, tube, bolt, edge, iron
from ..home.heavy_fx import crack_star

meta = dict(name="lamp_post_bend", size_m=(2.28, 5.18), anchor="pole base", views=("side",),
            contacts={"base": (0, 0), "lamp": "tip(state) -> (x_m, y_m)"},
            animatable={"bend": (0, 1), "dir": (-1, 1), "on": (0, 1), "crack": (0, 1)})

L0, TOP = 50, 443          # straight base height, pole top (cm)


def _spine(theta, n=28):
    pts, x, y = [(0, -L0)], 0., -L0
    Lp = TOP-L0
    for i in range(1, n+1):
        s = i/n
        phi = theta*s**1.5
        x += sin(phi)*Lp/n
        y -= cos(phi)*Lp/n
        pts.append((x, y))
    return pts, theta


def tip(state, facing=1):
    st = state or {}
    th = radians(80)*max(0, min(1, float(st.get("bend", 0))))*float(st.get("dir", 1))*facing
    pts, _ = _spine(th)
    x, y = pts[-1]
    return x/100*facing, -y/100


def _head(c, on):
    # lamp_post.py arm + lantern, re-based so (0, 0) is the pole top
    dy = TOP
    arm = [(0, -431+dy), (0, -504+dy, 74, -506+dy, 125, -506+dy)]
    for col, w in [(edge, 15), ('768295', 13), ('b5c2cb', 8)]:
        _line(c, arm, col, w)
    tube(c, -9, -446+dy, 18, 21, 2, iron)
    tube(c, 105, -514+dy, 15, 17, 2, iron)
    _shape(c, [(124, -502+dy), (131, -476+dy, 191, -478+dy, 198, -502+dy)],
           _grad(-502+dy, -481+dy, '99acb8', 'f6f4de'), edge, 1)
    if on:
        glow = cairo.RadialGradient(160, -493+dy, 4, 160, -493+dy, 108)
        for pos, a in [(0, 1), (.34, .68), (1, 0)]:
            glow.add_color_stop_rgba(pos, 1, .86, .42, a*on)
        _oval(c, 160, -493+dy, 109, 109, glow)
        _shape(c, [(124, -502+dy), (131, -476+dy, 191, -478+dy, 198, -502+dy)], 'fffcdc%02x' % round(on*255))
    _shape(c, [(114, -513+dy), (134, -520+dy, 188, -519+dy, 201, -510+dy), (207, -506+dy, 207, -499+dy, 201, -498+dy),
               (121, -498+dy), (113, -498+dy, 110, -506+dy, 114, -513+dy)], _grad(-518+dy, -498+dy, '9dabb9', '45526a'),
           edge, 1)
    _line(c, [(118, -511+dy), (145, -517+dy, 186, -515+dy, 197, -509+dy)], 'd6dfdf', 1.8)
    _line(c, [(120, -501+dy), (202, -501+dy)], '333c51', 2)


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    on = max(0, min(1, float(st.get('on', 0))))
    b = max(0, min(1, float(st.get("bend", 0))))
    sd = float(st.get("dir", 1))
    if "target" in st:
        tx, ty = st["target"]
        sd = 1 if tx >= x else -1
    th = radians(80)*b*sd*facing
    pts, _ = _spine(th)
    with frame(c, x, ground_y, px_per_m, facing):
        cr = float(st.get("crack", b*.8))
        if cr > 0:
            crack_star(c, 0, 0, 70, cr, seed=6, squash=.18, dark="5b5a60", light="ffffff", lw=max(1, px_per_m*.006))
        with _save(c):
            c.rectangle(-60, -L0-2, 120, L0+10)
            c.clip()
            pole(c, L0+20, 14)
        for col, w in ((edge, 15.5), ('6c7688', 14), ('a9b5c0', 9), ('dde4e6', 3)):
            _line(c, pts if w > 4 else [(px-3.5, py) for px, py in pts], col, w)
        for y in (-L0+8, -L0+30):
            bolt(c, 0, y, 1.6)
        ex, ey = pts[-1]
        with _save(c):
            c.translate(ex, ey)
            c.rotate(th)
            if sd*facing < 0:          # the arm always points the way the post bends (no flip mid-animation)
                c.scale(-1, 1)
            _head(c, on)
