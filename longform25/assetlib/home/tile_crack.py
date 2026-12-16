"""Floor crack decal for side-view sets: a dent where something heavy hit, broken tiles tilted up, crack network
flattened onto the floor plane, dust. Draw it on the floor band, before props that stand on it. Units: pixels via px_per_m.
state: amount 0..1 (crack growth, animate it), width_m (default 0.9), dent 0..1 (pit depth), material
('tile'|'wood'|'carpet'|'concrete'|'asphalt'|'grass'), seed, squash (floor perspective, default .22), dust 0..1."""
import random
from math import cos, sin, pi
import cairo
from ..core import _save, _shape, _oval, _grad
from .heavy_fx import crack_star, MAT, _chunk
from ..city._setkit import halo

meta = dict(name="tile_crack", size_m=(.9, .05), views=("floor decal",),
            animatable={"amount": (0, 1), "dent": (0, 1), "dust": (0, 1)},
            materials=tuple(MAT))


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    a = max(0., min(1., float(st.get("amount", 1))))
    W = float(st.get("width_m", .9))*px_per_m
    dent = float(st.get("dent", a))
    sq = float(st.get("squash", .22))
    seed = int(st.get("seed", 5))
    top, topd, side, deep, crk = MAT.get(st.get("material", "tile"), MAT["tile"])
    rng = random.Random(seed)
    if a <= 0:
        return
    with _save(c):
        # tile grid hint broken inside the dent
        rx, ry = W*.32*a**.5, W*.32*sq*a**.5
        if dent > 0:
            g = cairo.RadialGradient(x, ground_y, 0, x, ground_y, rx)
            g.add_color_stop_rgba(0, 0, 0, 0, .45*dent)
            g.add_color_stop_rgba(.7, 0, 0, 0, .25*dent)
            g.add_color_stop_rgba(1, 0, 0, 0, 0)
            with _save(c):
                c.translate(x, ground_y)
                c.scale(1, sq)
                c.translate(-x, -ground_y)
                c.new_path()
                c.arc(x, ground_y, rx, 0, 2*pi)
                c.set_source(g)
                c.fill()
        crack_star(c, x, ground_y, W*.55, a, seed, sq, "3a302b", None, lw=max(1.2, W*.0032))
        # broken tile pieces lifted around the dent
        for i in range(int(3+4*a)):
            ang = rng.uniform(0, 2*pi)
            d = rng.uniform(.55, 1.05)
            px, py = x+cos(ang)*rx*d, ground_y+sin(ang)*ry*d
            w = W*rng.uniform(.04, .08)
            _chunk(c, px, py, w, w*.22*dent, rng.uniform(-.4, .4), top, side, crk)
        dust = float(st.get("dust", 0))
        if dust > 0:
            for i in range(9):
                ang = pi+pi*i/8
                r = W*(.25+.45*dust)
                halo(c, x+cos(ang)*r*.7, ground_y+sin(ang)*r*.35, W*.2*dust, W*.12*dust, "efe8dc", .55*(1-dust*.5))
