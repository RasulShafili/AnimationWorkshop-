"""Heavy-gravity damage helpers (film: heavyhouse). Pure helpers, no frozen asset is changed.
crack_star(...)  grows a seeded crack network; amount 0..1 reveals it continuously (animate without popping).
sunk(...)        draws ANY asset sunk into the ground by depth_m, with a hole, a broken lip and floor cracks.
Coordinates: pixels, ground_y = floor contact line, px_per_m like every asset."""
import random
from math import cos, sin, pi, hypot
import cairo
from ..core import _paint, _save, _shape, _line, _oval, _grad

meta = dict(name="heavy_fx", size_m=None, animatable={"amount": (0, 1), "depth_m": "metres >= 0"},
            materials=("tile", "wood", "carpet", "grass", "asphalt", "concrete"))

MAT = {  # top, top-dark, side, deep, crack
    "tile":     ("f3ead9", "d9ccb6", "b9a58b", "4a3c34", "6f5f55"),
    "wood":     ("d9a56b", "b98149", "8d5a32", "3a2a22", "5e3d26"),
    "carpet":   ("c9b8d8", "a996bd", "7f6c95", "3c3247", "5d4f6d"),
    "grass":    ("7fc25a", "5fa246", "8a6443", "3d2b20", "5a3f2b"),
    "asphalt":  ("8f8e98", "77767f", "5d5c66", "26252c", "3b3a42"),
    "concrete": ("d8d6d0", "bdbab2", "9c978d", "3d3a37", "6e6a64"),
}


def _branches(seed, n=None):
    rng = random.Random(seed)
    n = n or rng.randint(5, 7)
    out = []
    for i in range(n):
        a = 2*pi*i/n + rng.uniform(-.35, .35)
        pts, x, y, L = [(0, 0)], 0, 0, rng.uniform(.65, 1)
        steps = rng.randint(5, 7)
        for k in range(steps):
            a += rng.uniform(-.45, .45)
            x += cos(a)*L/steps
            y += sin(a)*L/steps
            pts.append((x, y))
        out.append((0, pts))
        # one or two side branches starting part-way
        for _ in range(rng.randint(1, 2)):
            j = rng.randint(2, steps-1)
            bx, by = pts[j]
            b = a + rng.choice((-1, 1))*rng.uniform(.6, 1.1)
            sub, L2 = [(bx, by)], rng.uniform(.22, .4)
            for k in range(3):
                b += rng.uniform(-.4, .4)
                bx += cos(b)*L2/3
                by += sin(b)*L2/3
                sub.append((bx, by))
            out.append((j/steps, sub))
    return out


def _partial(pts, f):
    if f >= 1:
        return pts
    seg = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(pts, pts[1:])]
    goal, out = sum(seg)*f, [pts[0]]
    for (a, b), s in zip(zip(pts, pts[1:]), seg):
        if goal <= s:
            t = goal/s if s else 0
            out.append((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t))
            return out
        goal -= s
        out.append(b)
    return out


def crack_star(c, cx, cy, r, amount, seed=1, squash=1., dark="4a4048", light="ffffff", lw=None, n=None):
    """Radial crack network of radius r (user units) at (cx, cy); squash<1 flattens it onto a floor."""
    amount = max(0., min(1., amount))
    if amount <= 0:
        return
    lw = lw or max(.6, r*.022)
    with _save(c):
        c.translate(cx, cy)
        c.scale(r, r*squash)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        for start, pts in _branches(seed, n):
            if amount <= start:
                continue
            f = (amount-start)/(1-start) if start else amount
            seg = _partial(pts, f)
            if len(seg) < 2:
                continue
            for col, w, off in (((light+"99", 1.5, .006),) if light else ())+((dark, 1, 0),):
                c.new_path()
                c.move_to(seg[0][0]+off, seg[0][1]+off)
                for p in seg[1:]:
                    c.line_to(p[0]+off, p[1]+off)
                _paint(c, col)
                with _save(c):
                    c.identity_matrix()
                    c.set_line_width(lw*w)
                    c.stroke()


def _chunk(c, x, y, w, h, tilt, top, side, edge):
    """A broken slab piece tilted up out of the floor (side view)."""
    with _save(c):
        c.translate(x, y)
        c.rotate(tilt)
        _shape(c, [(-w/2, 0), (-w/2+w*.08, -h), (w/2-w*.12, -h*1.08), (w/2, 0)], side, edge, max(.5, h*.06))
        _shape(c, [(-w/2+w*.08, -h), (w/2-w*.12, -h*1.08), (w/2-w*.05, -h*1.3), (-w/2+w*.15, -h*1.22)], top, edge,
               max(.5, h*.06))


def ink_span(draw_fn, x, ground_y, px_per_m, facing=1, state=None):
    """Horizontal ink extent (x0, x1) of an asset draw, measured on a recording surface."""
    rec = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)
    draw_fn(cairo.Context(rec), x, ground_y, px_per_m, facing, state or {})
    ex, ey, ew, eh = rec.ink_extents()
    return ex, ex+ew


def sunk(c, x, ground_y, px_per_m, draw_fn, depth_m, width_m=None, material="tile", seed=3, facing=1,
         state=None, cracks=1., squash=.2):
    """draw_fn(c, x, ground_y, px_per_m, facing, state) is any asset draw. depth_m = how far it has sunk.
    width_m None = measure the asset's ink and centre the hole on it."""
    top, topd, side, deep, crk = MAT.get(material, MAT["tile"])
    p = px_per_m
    hx = x
    if width_m is None:
        x0, x1 = ink_span(draw_fn, x, ground_y, p, facing, state)
        hx, width_m = (x0+x1)/2, (x1-x0)/p*.96
    lw = max(1., p*.01)
    if depth_m <= .002:
        draw_fn(c, x, ground_y, p, facing, state or {})
        if cracks > 0:
            crack_star(c, hx, ground_y, width_m*.55*p, cracks*.45, seed, squash, crk, topd, lw=lw)
        return
    rx = (width_m/2+.1)*p
    ry = rx*squash
    rng = random.Random(seed)
    lip = min(1, depth_m/.25)
    # floor cracks around the hole
    if cracks > 0:
        crack_star(c, hx, ground_y, rx*1.6, min(1, .35+depth_m*.8)*cracks, seed, squash, crk, topd, lw=lw)
    # hole: dark pit, back wall shows the cut floor layers
    _oval(c, hx, ground_y, rx, ry, _grad(ground_y-ry, ground_y+ry, deep, "1d1719"))
    with _save(c):
        c.new_path()
        c.rectangle(hx-rx*1.2, ground_y-ry*1.2, rx*2.4, ry*1.2)
        c.clip()
        c.new_path()
        c.save(); c.translate(hx, ground_y); c.scale(rx, ry); c.arc(0, 0, 1, pi, 2*pi); c.restore()
        c.save(); c.translate(hx, ground_y+ry*.55); c.scale(rx*.92, ry*.75); c.arc_negative(0, 0, 1, 2*pi, pi); c.restore()
        c.close_path()
        c.set_source(_grad(ground_y-ry, ground_y+ry*.2, side, deep))
        c.fill()
    nb = max(5, int(rx/(.13*p)))
    cw = min(rx*.3, .2*p)
    # back lip shards
    for i in range(nb):
        a = pi+pi*(i+rng.uniform(.2, .8))/nb
        sx, sy = hx+cos(a)*rx*1.02, ground_y+sin(a)*ry*1.02
        w = cw*rng.uniform(.5, 1.2)
        _chunk(c, sx, sy, w, w*.28*lip, rng.uniform(-.25, .25), top, side, crk)
    # the object, cut at the front rim
    with _save(c):
        c.new_path()
        c.rectangle(hx-rx*4, -1e5, rx*8, 1e5+ground_y+ry*.35)
        c.clip()
        draw_fn(c, x, ground_y+depth_m*p, p, facing, state or {})
    # dust inside the cut
    with _save(c):
        g = cairo.LinearGradient(0, ground_y-ry*.4, 0, ground_y+ry*.4)
        g.add_color_stop_rgba(0, 0, 0, 0, 0)
        g.add_color_stop_rgba(1, .1, .08, .08, .55)
        c.rectangle(hx-rx, ground_y-ry*.4, rx*2, ry*.8)
        c.set_source(g)
        c.fill()
    # front lip: broken slabs pushed up and outward
    for i in range(nb+2):
        a = pi*(i+rng.uniform(.2, .8))/(nb+2)
        sx, sy = hx+cos(a)*rx*1.04, ground_y+sin(a)*ry*1.04
        w = cw*rng.uniform(.55, 1.3)
        _chunk(c, sx, sy, w, w*.34*lip, -cos(a)*.35*lip+rng.uniform(-.1, .1), top, side, crk)
    # loose crumbs
    for i in range(10):
        a = rng.uniform(0, 2*pi)
        d = rng.uniform(1.15, 1.6)
        sx, sy = hx+cos(a)*rx*d, ground_y+sin(a)*ry*d
        s = cw*rng.uniform(.12, .22)
        _shape(c, [(sx-s, sy), (sx-s*.4, sy-s*.9), (sx+s*.8, sy-s*.6), (sx+s, sy)], topd, crk, max(.4, s*.15))
