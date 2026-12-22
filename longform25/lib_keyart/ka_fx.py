"""Effects on a K frame. Every function takes the frame context first and draws at once, in call order.
Particles are functions of film time (no state), so any frame can be drawn alone."""
import math

import cairo
import numpy as np
from scipy import ndimage as nd

import ka_native as N
from ka_engine import FPS, H, W, clamp, ease, rand


def _sheet(k, fn, add=True, gain=1., glow=0., res=2, r=5):
    """Draw with cairo at 1/res size and stretch: soft particles do not need more. fn(c) in frame px."""
    k._flush()
    w, h = k.W // res, k.H // res
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(sf)
    c.scale(w / W, h / H)
    fn(c)
    sf.flush()
    a = np.frombuffer(sf.get_data(), np.uint8).reshape(h, sf.get_stride())[:, :w * 4].reshape(h, w, 4)[..., (2, 1, 0, 3)].astype(np.float32)
    if not add:
        a[..., 3] /= 255
    N.low(k.f, a, gain, not add)
    if glow:
        q = a[:h // 2 * 2, :w // 2 * 2].reshape(h // 2, 2, w // 2, 2, 4).mean((1, 3))
        N.low(k.f, nd.gaussian_filter(q, (r * k.s + .3, r * k.s + .3, 0)), glow)


def _col(c, col, a=1.):
    c.set_source_rgba(col[0] / 255, col[1] / 255, col[2] / 255, a)


# ------------------------------------------------------------------ air
def embers(k, n=60, wind=60, up=300, size=3.2, col=(255, 176, 60), seed=3, d=1.3):
    """Glowing sparks that rise; they stay in the world (parallax by d) and flicker."""
    r = rand(seed, n).random((n, 6))

    def fn(c):
        for a, b, e, q, p, j in r:
            zd = .7 + p * d
            life = (b + k.g * (.16 + .2 * e)) % 1
            x = (a * 2300 + wind * k.g * (.6 + p) + 34 * math.sin(k.g * (1.6 + j) + q * 9) - k.x * zd) % 2300 - 190
            y = H + 60 - life * up * 4.6 * (.7 + .5 * j) - k.y * zd
            s = size * (.45 + p) * (1 - .55 * life)
            _col(c, col, min(1, 3.2 * (1 - life)) * (.55 + .45 * math.sin(k.g * 13 + q * 40)))
            c.save(); c.translate(x, y); c.rotate(.4 * math.sin(k.g * 2 + q * 7)); c.scale(s * .75, s * 1.7)
            c.arc(0, 0, 1, 0, math.tau); c.restore(); c.fill()
    _sheet(k, fn, glow=1.5)


def dust(k, n=46, col=(255, 244, 220), size=2.4, drift=14, seed=5, a=.5):
    """Slow motes in a lit room or in sunlight."""
    r = rand(seed, n).random((n, 5))

    def fn(c):
        for a_, b, e, q, p in r:
            x = (a_ * 2100 + drift * k.g * (.4 + e) + 30 * math.sin(k.g * .5 + q * 9) - k.x * 1.3) % 2100 - 90
            y = (b * 1240 - 5 * k.g * (1 + e) + 22 * math.sin(k.g * .7 + p * 9) - k.y * 1.3) % 1240 - 80
            _col(c, col, a * (.5 + .5 * math.sin(k.g * (.6 + e) + q * 20)) * (.4 + p))
            c.arc(x, y, size * (.5 + p), 0, math.tau); c.fill()
    _sheet(k, fn, glow=.5)


def rain(k, n=150, angle=-12, speed=2600, length=95, col=(190, 210, 240), a=.42, splash=None, seed=7):
    """Rain in three depths; splash = stage y of the ground: small crowns there."""
    r = rand(seed, n).random((n, 4))
    dx = math.tan(math.radians(angle))

    def fn(c):
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for x0, y0, p, q in r:
            z = .5 + p
            y = (y0 * 1400 + k.g * speed * z) % 1400 - 200
            x = (x0 * 2500 + dx * y - k.x * z) % 2500 - 290
            _col(c, col, a * (.4 + .6 * p)); c.set_line_width(1 + 1.8 * p)
            c.move_to(x, y); c.line_to(x + dx * length * z, y + length * z); c.stroke()
        if splash is not None:
            m = int(k.g * 15)
            for i, (x, y, p) in enumerate(rand(seed, m % 1000).random((n // 3, 3))):
                X, Y = k.screen(x * W, splash + y * (H - splash), 1.2)
                _col(c, col, a); c.set_line_width(1.6); s = 5 + 10 * p
                c.save(); c.translate(X, Y); c.scale(1, .32); c.arc(0, 0, s, 0, math.tau); c.restore(); c.stroke()
                c.move_to(X, Y); c.line_to(X - s * .7, Y - s); c.move_to(X, Y); c.line_to(X + s * .7, Y - s); c.stroke()
    _sheet(k, fn, add=False)


def snow(k, n=130, wind=40, speed=90, size=4., seed=9, a=.9, col=(255, 255, 255)):
    r = rand(seed, n).random((n, 4))

    def fn(c):
        for x0, y0, p, q in r:
            z = .5 + p
            x = (x0 * 2200 + wind * k.g * z + 26 * math.sin(k.g * (1 + q) + q * 20) - k.x * z) % 2200 - 140
            y = (y0 * 1200 + speed * k.g * z - k.y * z) % 1200 - 60
            _col(c, col, a * (.45 + .55 * p)); c.arc(x, y, size * z, 0, math.tau); c.fill()
    _sheet(k, fn, add=False)


def petals(k, n=26, col=((250, 170, 190), (255, 205, 215)), wind=150, speed=110, size=11, seed=11):
    """Petals or leaves that tumble (their width turns)."""
    r = rand(seed, n).random((n, 5))

    def fn(c):
        for i, (x0, y0, p, q, e) in enumerate(r):
            z = .55 + p
            x = (x0 * 2300 + wind * k.g * z + 50 * math.sin(k.g * 1.3 + q * 9) - k.x * z) % 2300 - 190
            y = (y0 * 1250 + speed * k.g * z + 24 * math.sin(k.g * 2 + e * 9)) % 1250 - 80
            _col(c, col[i % len(col)])
            c.save(); c.translate(x, y); c.rotate(k.g * (1 + e) + q * 6); c.scale(size * z, size * z * (.15 + .5 * abs(math.sin(k.g * 3 + q * 9))))
            c.move_to(-1, 0); c.curve_to(-.4, -1, .5, -1, 1, 0); c.curve_to(.5, 1, -.4, 1, -1, 0); c.restore(); c.fill()
    _sheet(k, fn, add=False)


def fog(k, y=700, a=.35, col=(200, 210, 230), speed=26, seed=1, height=420):
    """Low fog bank that drifts, strongest at stage y."""
    from ka_engine import noise
    lw, lh = 160, 90
    X, Y = np.meshgrid(np.arange(lw, dtype=np.float32), np.arange(lh, dtype=np.float32))
    n = noise((X * 12 + speed * k.g + k.x) / 90, Y * 12 / 34 + .15 * k.g, seed) + .5 * noise((X * 12 - 1.7 * speed * k.g + k.x) / 46, Y * 12 / 20, seed + 2)
    m = np.clip(.55 + .8 * n, 0, 1) * np.exp(-(((Y + .5) * 12 - k.screen(0, y)[1]) / height) ** 2) * a
    k.low(np.dstack([m * c for c in col] + [m]).astype(np.float32), over=True)


def rays(k, x, y, col=(255, 230, 170), a=.35, n=9, spread=1.1, down=math.pi / 2, length=1500, seed=2):
    """Light shafts from a stage point (window, sun, spotlight), slowly breathing."""
    X, Y = k.screen(x, y)
    r = rand(seed, n).random((n, 3))

    def fn(c):
        for i, (p, q, e) in enumerate(r):
            th = down + spread * ((i + .5 * p) / n - .5); w = .02 + .05 * q
            g = cairo.RadialGradient(X, Y, 10, X, Y, length)
            v = a * (.5 + .5 * math.sin(k.g * (.5 + e) + 9 * p))
            g.add_color_stop_rgba(0, *(j / 255 for j in col), v); g.add_color_stop_rgba(1, *(j / 255 for j in col), 0)
            c.set_source(g); c.move_to(X, Y)
            c.line_to(X + math.cos(th - w) * length, Y + math.sin(th - w) * length)
            c.line_to(X + math.cos(th + w) * length, Y + math.sin(th + w) * length); c.close_path(); c.fill()
    _sheet(k, fn, res=4)


def flicker(t, seed=0, depth=.35):
    """Brightness of a broken lamp or a fire: multiply a glow or the grade gain with it."""
    r = rand(seed, int(t * 15))
    return 1 - depth * (r.random() ** 3) - (.5 * depth if r.random() < .07 else 0)


def flames(k, x0, x1, y, h=150, n=7, seed=0, dying=False, d=None):
    """Row of drawn ground fire (stock/flame_a b c, a 3-drawing cycle; flame_out when dying) from x0 to x1 at ground line y."""
    r = rand(seed, n).random((n, 3))
    f = int(k.g * 12)
    for i in sorted(range(n), key=lambda i: r[i][1]):
        x = x0 + (x1 - x0) * (i + .5 + .5 * (r[i][0] - .5)) / n
        k.put("flame_out" if dying else "flame_" + "abc"[(f + i) % 3], x, y + 14 * r[i][1], h * (.7 + .6 * r[i][2]), ref="flame_a", flip=i % 2 == 1, d=d, who="_fire")
    k.heads.pop("_fire", None)


def flame_ring(k, x, y, r, h=120, n=14, seed=0, flat=3.4, front=None):
    """The same fire around a ring on the ground. Call with front=False before the figure and front=True after it."""
    q = rand(seed, n).random((n, 2))
    f = int(k.g * 12)
    L = sorted((math.sin((i + .5 * q[i][0]) / n * math.tau), i) for i in range(n))
    for s, i in L:
        if front is None or front == (s > 0):
            th = (i + .5 * q[i][0]) / n * math.tau
            k.put("flame_" + "abc"[(f + i) % 3], x + math.cos(th) * r * 1.08, y + s * r * 1.08 / flat, h * (.8 + .25 * s) * (.8 + .4 * q[i][1]),
                  ref="flame_a", flip=i % 2 == 1, who="_fire")
    k.heads.pop("_fire", None)


# ------------------------------------------------------------------ manga lines (on twos)
def speed(k, x=W / 2, y=H / 2, amt=1., inner=.62, col=(255, 255, 255), n=52, seed=0):
    """Focus lines from the frame edge towards (x, y)."""
    if amt <= .02:
        return
    r = rand(seed, k.n // 2)

    def fn(c):
        _col(c, col, .8 * min(1, amt))
        for i in range(n):
            a = (i + r.random()) / n * math.tau; q = inner + .34 * r.random(); w = .003 + .010 * r.random() * amt; R = 1350
            ca, sa = math.cos(a), math.sin(a)
            c.move_to(x + ca * R * q, y + sa * R * q * .66)
            c.line_to(x + math.cos(a - w) * R * 1.7, y + math.sin(a - w) * R * 1.7); c.line_to(x + math.cos(a + w) * R * 1.7, y + math.sin(a + w) * R * 1.7)
            c.close_path(); c.fill()
    k.draw(fn)


def streaks(k, angle=0., amt=1., col=(255, 255, 255), n=34, seed=0, free=None):
    """Parallel wind lines for a runner or a flier; angle = where the WIND goes (degrees, 0 = right). free = (y0, y1): frame
    band left clear (the face)."""
    r = rand(seed, 5).random((n, 4))

    def fn(c):
        c.translate(W / 2, H / 2); c.rotate(math.radians(angle)); c.translate(-W / 2, -H / 2)
        for a, b, e, q in r:
            y = b * 1300 - 110
            if free and free[0] < y < free[1]:
                continue
            L = 260 + 620 * e
            x = (a * 3600 + (int(k.g * 15) / 15) * (3600 + 2600 * q)) % 3600 - 900
            _col(c, col, .55 * amt * (.4 + .6 * q))
            h = 1.2 + 3.4 * e
            c.move_to(x - L, y); c.line_to(x, y - h); c.line_to(x + 30, y); c.line_to(x, y + h); c.close_path(); c.fill()
    k.draw(fn)


def burst(k, x, y, t0, size=330, col=(255, 236, 150), core=(255, 255, 255), dur=.26, seed=0, d=1.):
    """Star-shaped hit flash at a stage point: big at once, broken up, gone."""
    u = (k.d - t0) / dur
    if not 0 <= u < 1:
        return
    r = rand(seed, int(u * 4)).random((22, 2))

    def star(c, s, hole):
        for i in range(44):
            a = i / 44 * math.tau; q = s * (.62 + .75 * r[i // 2][0]) if i % 2 == 0 else s * .42
            (c.line_to if i else c.move_to)(x + math.cos(a) * q, y + math.sin(a) * q)
        c.close_path()
        if hole > 0:
            c.new_sub_path(); c.arc_negative(x, y, hole, math.tau, 0)

    def fn(c):
        s = size * (.75 + .5 * u); hole = size * 1.1 * max(0, u - .3)
        _col(c, col); star(c, s, hole); c.fill()
        _col(c, core); star(c, s * .62, hole * 1.02); c.fill()
    k.glow(x, y, size * 1.5, col, .8 * (1 - u), d)
    k.draw(fn, d)


def sparks(k, x, y, t0, n=26, speed=900, col=(255, 210, 90), dur=.6, g=1500, seed=0, d=1.):
    """Thrown sparks (or debris: add dark ones) with gravity."""
    u = k.t - t0
    if not 0 <= u < dur:
        return
    r = rand(seed, n).random((n, 3))

    def fn(c):
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for a, b, e in r:
            th = a * math.tau; v = speed * (.35 + .8 * b); vx, vy = math.cos(th) * v, math.sin(th) * v - 250
            p = [(x + vx * q, y + vy * q + g * q * q / 2) for q in (max(0, u - .045), u)]
            p = [k.screen(*i, d) for i in p]
            _col(c, col, 1 - u / dur); c.set_line_width(2 + 4 * e); c.move_to(*p[0]); c.line_to(*p[1]); c.stroke()
    _sheet(k, fn, glow=1.1)


def puff(k, x, y, t0, size=90, col=(214, 200, 180), dur=.7, n=15, way=0., seed=0, d=None, ink=(70, 58, 60)):
    """Cel-shaded dust cloud where a foot or a body hits the ground. way: -1 left, 1 right, 0 both sides."""
    u = (k.d - t0) / dur
    if not 0 <= u < 1:
        return
    d = k.depth_at(x, y) if d is None and k._depth else d or 1.
    r = rand(seed, 31).random((n, 4))

    def balls():
        for i, (a, b, e, q) in enumerate(r):
            s = (1 if i % 2 else -1) if not way else way
            o = 1 - (1 - u) ** 2.4
            yield x + s * size * (.2 + 1.9 * a) * o, y - size * (.12 + .85 * b * o), size * (.26 + .32 * e) * (1 - u ** 2.2) * (.6 + o * .5)

    def fn(c):
        for col_, grow, off in ((ink, 4, 0), (tuple(v * .8 for v in col), 0, 0), (col, -size * .035, size * .07)):
            _col(c, col_)
            for X, Y, R in balls():
                if R + grow > 1:
                    c.arc(X - off * .4, Y - off, R + grow, 0, math.tau); c.fill()
    k.draw(fn, d, alpha=.96)


def ring(k, x, y, r, a=1., col=(255, 190, 90), dark=.4, flat=3.4, d=None, w=13.):
    """Ring on the ground around (x, y): burning edge, dark inside. r in stage px."""
    d = k.depth_at(x, y) if d is None and k._depth else d or 1.

    def fn(c):
        c.save(); c.translate(x, y); c.scale(1, 1 / flat); c.arc(0, 0, r, 0, math.tau); c.restore()
        c.set_source_rgba(.13, .12, .22, dark * a); c.fill_preserve()
        _col(c, col, a); c.set_line_width(w); c.stroke_preserve()
        _col(c, (255, 250, 225), a); c.set_line_width(w * .4); c.stroke()
    k.draw(fn, d, soft=1.6 * a)


def shockwave(k, x, y, t0, r=900, dur=.5, col=(255, 255, 255), flat=1., d=1.):
    u = (k.t - t0) / dur
    if 0 <= u < 1:
        e = 1 - (1 - u) ** 3

        def fn(c):
            c.save(); c.translate(x, y); c.scale(1, 1 / flat); c.arc(0, 0, r * e + 1, 0, math.tau); c.restore()
            _col(c, col, .9 * (1 - u)); c.set_line_width(46 * (1 - u) + 2); c.stroke()
        k.draw(fn, d, soft=.8)


def bolt(k, a, b, t0=0., dur=.4, col=(150, 200, 255), w=9, seed=0, d=1., rough=.16):
    """Lightning from a to b (stage points), a new path on every drawing."""
    if not t0 <= k.t < t0 + dur:
        return
    r = rand(seed, k.n // 2)
    L = math.dist(a, b)

    def path(p, q, dev, depth):
        if depth == 0:
            return [q]
        m = ((p[0] + q[0]) / 2 + (r.random() - .5) * dev, (p[1] + q[1]) / 2 + (r.random() - .5) * dev)
        return path(p, m, dev * .55, depth - 1) + path(m, q, dev * .55, depth - 1)
    main = [a] + path(a, b, L * rough * 2, 5)
    forks = [[main[i]] + path(main[i], (main[i][0] + (r.random() - .5) * L * .4, main[i][1] + r.random() * L * .3), L * .1, 3) for i in (9, 17, 24)]

    def fn(c):
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        for col_, z in ((col, 1.), ((255, 255, 255), .45)):
            for j, pts in enumerate([main] + forks):
                _col(c, col_); c.set_line_width(w * z * (1 if j == 0 else .5))
                for i, p in enumerate(pts):
                    (c.line_to if i else c.move_to)(*p)
                c.stroke()
    k.draw(fn, d, soft=2.2)


# ------------------------------------------------------------------ hits, cuts
def impact(k, t0, frames=4, ink=(16, 10, 30), paper=(255, 255, 255), accent=None):
    """Impact frame: the picture turns into two flat tones for `frames` frames, inverted half way."""
    n = k.n - round(t0 * FPS)
    if 0 <= n < frames:
        inv = n >= frames // 2

        def fn(im):
            L = im @ np.array((.35, .5, .15), np.float32)
            m = np.clip((L - np.percentile(L[::8, ::8], 58)) / 9 + .5, 0, 1)[..., None]
            m = 1 - m if inv else m
            p = accent if accent and inv else paper
            return (np.array(ink, np.float32) * (1 - m) + np.array(p, np.float32) * m).astype(np.uint8)
        k.final.append(fn)


def flash(k, t0, dur=.22, col=(255, 255, 255), a=.95):
    u = (k.t - t0) / dur
    if 0 <= u < 1:
        k.fade_to, k.fade = col, max(k.fade, a * (1 - u) ** 1.6)


def cut_in(k, kind="flash", dur=.20, way=1):
    """Transition at the start of a shot (call last): fade | flash | whip | zoom | iris."""
    _cut(k, kind, 1 - k.t / dur, way, -1)


def cut_out(k, kind="whip", dur=.17, way=1):
    """The same at the end of a shot; pair whip-out with whip-in of the next shot (same way)."""
    _cut(k, kind, 1 - (k.dur - 1 / FPS - k.t) / dur, way, 1)


def _cut(k, kind, u, way, side):
    if u <= 0:
        return
    u = min(1., u)
    if kind == "fade":
        k.fade_to, k.fade = (0, 0, 0), max(k.fade, ease(u))
    elif kind == "flash":
        k.fade_to, k.fade = (255, 255, 255), max(k.fade, u ** 1.5)
    elif kind == "whip":
        k._flush()
        s = int(side * way * 620 * u * u * k.s)                      # the frame slides, mirrored at its border, then smears
        if s:
            f = k.f
            f[:] = np.concatenate([f[:, s:], f[:, :-s - 1:-1]], 1) if s > 0 else np.concatenate([f[:, -s - 1::-1], f[:, :s]], 1)
        k.blur(mx=760 * u)
    elif kind == "zoom":
        k.blur(radial=.55 * u)
        k.fade_to, k.fade = (255, 255, 255), max(k.fade, .5 * u ** 3)
    elif kind == "iris":
        r = 1150 * (1 - ease(u))
        x, y = next(iter(k.heads.values()))[:2] if k.heads else (W / 2, H / 2)

        def fn(c):
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(0, 0, W, H)
            if r > 1:
                c.arc(x, y, r, 0, math.tau)
            c.set_source_rgb(.03, .02, .05); c.fill()
        k.draw(fn)
    else:
        raise ValueError(kind)


# ------------------------------------------------------------------ words inside the world
def sign(k, rows, x=0, y=0, d=1., style="led", col=(90, 255, 250), on=1., rot=0., font="Nunito Heavy", box=None, quad=None):
    """Text on a screen, board, wall or paper. rows = [(text, size), …], (x, y) = middle on the stage; it moves with the
    plate. style: led (glows, scan lines) | paint | paper. box = (w, h): the panel. Text that does not fit is made
    smaller, never cut. quad = (top left, top right, bottom left) of a panel seen at an angle, on the stage: x, y, box
    are then taken from it."""
    if quad:
        (ax, ay), (bx, by), (dx, dy) = quad
        box = (math.hypot(bx - ax, by - ay), math.hypot(dx - ax, dy - ay))

    def fn(c):
        if quad:
            c.transform(cairo.Matrix((bx - ax) / box[0], (by - ay) / box[0], (dx - ax) / box[1], (dy - ay) / box[1],
                                     (bx + dx) / 2, (by + dy) / 2))
        else:
            c.translate(x, y); c.rotate(rot)
        c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        fits, total = [], 0
        for text, size in rows:
            c.set_font_size(size)
            w = c.text_extents(text).width
            if box and w > box[0] * .92:
                size *= box[0] * .92 / w
            fits.append((text, size)); total += size * 1.18
        z = min(1., box[1] * .94 / total) if box else 1.
        yy = -total * z / 2
        for text, size in fits:
            size *= z
            c.set_font_size(size); e = c.text_extents(text); yy += size * 1.18
            _col(c, col); c.move_to(-e.width / 2 - e.x_bearing, yy - size * .32); c.show_text(text)
        if style == "led":
            c.set_operator(cairo.OPERATOR_DEST_OUT); c.set_source_rgba(0, 0, 0, .22); w = (box or (1500, 0))[0]
            for i in range(int(-total / 2), int(total / 2), 6):
                c.rectangle(-w / 2, i, w, 2.4)
            c.fill()
    k.draw(fn, d, alpha=on, soft=.95 * on if style == "led" else 0.)


def bubble(k, text, head, shown=None, t_in=9, side=None, size=40, maxw=475):
    """Speech bubble of the house style (ifnlib) beside a head (x, y, r) in frame px. In filmkit films the core draws
    the bubble itself from rigs[who]; use this only for shots made without filmkit."""
    import sys
    from pathlib import Path
    ifn = str(Path(__file__).resolve().parents[1] / "ifn")
    if ifn not in sys.path:
        sys.path.append(ifn)
    import ifnlib as I
    x, y, r = head
    side = side or (1 if x <= W / 2 else -1)
    bx, by = clamp(x + side * (r + 315), 310, W - 310), clamp(y - 200, 100, H - 110)
    n = len(text.split()) if shown is None else shown
    k.draw(lambda c: I.bubble(c, text, n, bx, by, (x + side * r * .92, y + r * .5), t_in, size, maxw))
