"""No Look: tower_air, high beside the church tower. One tall world that scrolls: F.play(s, h=metres) puts the camera at that height.

World metres: x right of the picture's middle, y = height above the meadow. 1 m = PM px at zoom 1 (Ben 1.40 m = 210 px).
The balcony edge of stone is at EDGE, the basket hangs at BASKET, the rope runs over the edge and Rosie's hand is at HAND(t).
h = height of the camera (middle of the picture): 34 = the edge and Rosie (default), 44 = torn cloth and vane, 12 = the fire ladder, 0 = the lights.
o: torn (True), girl (True = the shot draws her itself at hand(t)), threads 3..0, ladder (True), blow = 0..1 cloth in the wind, rope_empty."""
from nl_fest_parts import *
from nl_fest_parts import CR, Z

PM = 150.
GROUND = 0.
TX = 5.6                                               # axis of the tower, metres right of the middle
WALL = 3.1                                             # half width of the shaft
EDGE = (TX - WALL - .55, 35.2)                         # stone edge the rope runs over
BASKET = (-2.7, 37.7)                                  # bottom of the tipped basket
VANE = (TX - .2, 55.)
GRIP_X = .16                                           # the rope lies on the slab this far from its corner
HANG = 3.05                                            # metres of rope below the edge


TW = HillCam(675, 1.5, PM * 6)                         # only for the marks: people are placed with at_air()


@view("nl_fest_tower", TW, dict(center=(0, 6.0)), info="high beside the church tower; scrolls with h",
      framings=dict(rope=(1330, 740, 1500), girl=(1480, 985, 760), edge=(1500, 530, 520), far=(1200, 675, 2400)))
def tower_plate(L, c, tod):
    """sky only: everything else is live"""
    sky(L, tod, 1750, seed=21, moon=(520, 330, 120), clouds=[])
    L.night_k = .6


def sy(y, h, k=1.):
    """screen row of height y (m) with the camera at height h; k < 1 = farther layers"""
    return H / 2 - (y - h) * PM * k


def sx(x):
    return W / 2 + x * PM


def at_air(x, y, h=34., size=1.):
    """dict(x, floor, scale) of somebody whose feet are at (x, y) metres, camera at height h"""
    import la_cast as C
    return dict(x=sx(x), floor=sy(y, h), scale=size * PM / C.PPM)


def swing(t, a=.045):
    return a * math.sin(1.25 * t) + .3 * a * math.sin(2.9 * t + 1)


def hand(t, h=34., a=.045):
    """plate point of the rope where Rosie's hand is (she hangs HANG metres under the edge)"""
    x, y = sx(EDGE[0] + GRIP_X), sy(EDGE[1], h)
    s = swing(t, a)
    return x + HANG * PM * math.sin(s), y + HANG * PM * math.cos(s)


def rosie(c, t, h=34., a=.045, move="hang_rope", **kw):
    """Rosie hanging on the rope with her hand exactly in hand(t). kw goes to M.draw (over=dict(emo=..), wear=...). Returns the rig."""
    import la_cast as C
    import la_moves as M
    hx, hy = hand(t, h, a); s = PM / C.PPM
    r = M.probe("ROSIE", 0, 0, M.pose(move, t, -1, "ROSIE"), t, s)
    top = min(r["hands"].values(), key=lambda q: q[1])
    return M.draw(c, move, "ROSIE", hx - top[0], hy - top[1], t, -1, s, **kw)


def fireman(c, t, h=34.):
    """on the platform of the ladder, one hand stretched up as far as it goes. He looks up: OPEN eyes."""
    import la_acting as A
    import la_moves as M
    q = at_air(*FIREMAN, h); s = q["scale"]
    p = M.pose("look_up", t, 1, "X12:adult:m"); p.update(emo="scared", mouth=.4)
    p = A.touch(p, "X12:adult:m", q["x"], q["floor"], s, r=(q["x"] + .52 * PM, q["floor"] - (1.92 + .03 * math.sin(3 * t)) * PM))
    return M.draw(c, "look_up", "X12:adult:m", t=t, d=1, p=p, wear=dict(hat="hardhat", hat_col="d8343f", top="d9a13a", pants="3c4356"), **q)


def _stone(c, h, tod, clock=(21, 8)):
    """the shaft with joints, window slits, balcony edge, belfry and spire at camera height h"""
    q = lambda col, k=1.: gc(col, tod, k)
    ink = q("5a4636"); l, r = sx(TX - WALL), sx(TX + WALL)
    y0, y1 = max(-30, sy(EDGE[1], h)), min(H + 30, sy(GROUND, h))
    if y1 > y0:
        rect(c, l, y0, r - l, y1 - y0, q("d98d6c", .66))
        g = cairo.LinearGradient(l, 0, r, 0); g.add_color_stop_rgba(0, 1, 1, 1, .16); g.add_color_stop_rgba(.3, 1, 1, 1, 0); g.add_color_stop_rgba(1, .10, .05, .2, .42); c.set_source(g); c.rectangle(l, y0, r - l, y1 - y0); c.fill()
        n0, n1 = int((h - H / 2 / PM) / .62) - 1, int((h + H / 2 / PM) / .62) + 2
        for i in range(n0, n1):                                       # courses of stone: they carry the scroll
            y = sy(i * .62, h)
            if not y0 - 5 < y < y1 + 95:
                continue
            line(c, ((l, y), (r, y)), q("914739"), 3, .75)
            rng = random.Random(i)
            x = l + rng.uniform(.3, 1.1) * PM
            while x < r:
                if y - .62 * PM > y0 - 60:
                    line(c, ((x, max(y0, y - .62 * PM)), (x, y)), q("914739"), 3, .6)
                if rng.random() < .22:
                    rect(c, x + 6, max(y0, y - .62 * PM) + 6, .5 * PM, max(0, min(.62 * PM - 12, y - y0 - 12)), q(rng.choice(("f4a27f", "ae523e"))), .55)
                x += rng.uniform(.8, 1.5) * PM
        for i in range(3):                                            # narrow windows
            yy = sy(8 + 8 * i, h)
            if -200 < yy < H + 300:
                x = sx(TX - .8); S.box(c, x - .42 * PM, yy - 2.1 * PM, .84 * PM, 2.2 * PM, q("c4ae88"), .4 * PM, 5); S.box(c, x - .26 * PM, yy - 1.9 * PM, .52 * PM, 1.8 * PM, "ffcf7a" if tod == "night" else q("4a3a36"), .26 * PM, 4)
        for edge, side in ((l - .16 * PM, 1), (r + .16 * PM, -1)):
            c.save()
            c.rectangle(edge - PM, y0, 2 * PM, y1 - y0)
            c.clip()
            rect(c, edge, y0, side * .17 * PM, y1 - y0, q("d98d6c", .66))
            for row in range(15):
                top = sy(EDGE[1] - row * 2.48, h)
                width = (.98 if row % 2 else .76) * PM
                S.box(c, edge - (width if side < 0 else 0), top, width, 1.24 * PM,
                      q("fff0cb", .57), 5, 4)
            line(c, ((edge, y0), (edge, y1)), ink, 5)
            c.restore()
    cy = sy(29.6, h); R0 = 1.75 * PM                                    # clock
    if -400 < cy < H + 400:
        x = sx(TX); glow(c, x, cy, R0 * 1.9, "ffe6a8", .5 if tod == "night" else .15)
        oval(c, x, cy, R0 * 1.12, R0 * 1.12, q("efb743", .22), 6); oval(c, x, cy, R0, R0, "fffdf4", 4)
        for i in range(12):
            a = i * math.pi / 6; line(c, ((x + R0 * .80 * math.sin(a), cy - R0 * .80 * math.cos(a)), (x + R0 * .93 * math.sin(a), cy - R0 * .93 * math.cos(a))), "3a2c22", 12 if i % 3 == 0 else 6)
        for a, k, w in (((clock[0] % 12 + clock[1] / 60) * math.pi / 6, .5, 24), (clock[1] * math.pi / 30, .80, 15)):
            line(c, ((x, cy), (x + R0 * k * math.sin(a), cy - R0 * k * math.cos(a))), "2a1f1a", w)
        oval(c, x, cy, 18, 18, GOLD, 4)
    by = sy(EDGE[1], h)                                                 # balcony
    if -200 < by < H + 21 * PM:
        bw, bh = 2.55 * PM, 5.6 * PM; x = sx(TX); yb = by - .2 * PM
        rect(c, x - bw, yb - bh, 2 * bw, bh, q("d98d6c", .66)); rect(c, x + bw * .5, yb - bh, bw * .5, bh, q("a95b47", .66), .8); line(c, ((x - bw, yb), (x - bw, yb - bh)), ink, 5)
        for s in (-.5, .5):
            ax, aw = x + s * bw, .32 * bw
            c.new_path(); c.move_to(ax - aw, yb); c.line_to(ax - aw, yb - bh * .60); c.arc(ax, yb - bh * .60, aw, math.pi, 0); c.line_to(ax + aw, yb); c.close_path()
            c.set_source_rgb(*I.C("ffce78" if tod == "night" else q("4a3a36"))); c.fill_preserve(); c.set_source_rgb(*I.C(ink)); c.set_line_width(5); c.stroke()
            poly(c, [(ax - .60 * PM, yb - bh * .30), (ax - .36 * PM, yb - bh * .60), (ax + .36 * PM, yb - bh * .60), (ax + .60 * PM, yb - bh * .30)], q("a8843a"), 4); oval(c, ax, yb - bh * .28, .12 * PM, .14 * PM, q("7a5c26"), 3)
        x0, x1 = sx(EDGE[0]), sx(2 * TX - EDGE[0])
        for i in range(12):                                            # stone posts and rail
            u = x0 + (x1 - x0) * (i + .5) / 12; S.box(c, u - .10 * PM, by - .82 * PM, .20 * PM, .72 * PM, q("d6c29c"), 10, 4)
        rect(c, x0, by - .98 * PM, x1 - x0, .20 * PM, q("ead9b8")); line(c, ((x0, by - .98 * PM), (x1, by - .98 * PM)), ink, 5); line(c, ((x0, by - .78 * PM), (x1, by - .78 * PM)), ink, 4)
        rect(c, x0, by - .16 * PM, x1 - x0, .44 * PM, q("ead9b8")); rect(c, x0, by + .10 * PM, x1 - x0, .18 * PM, q("c9b48c"))
        for y in (by - .16 * PM, by + .28 * PM):
            line(c, ((x0, y), (x1, y)), ink, 5)
        line(c, ((x0, by - .16 * PM), (x0, by + .28 * PM)), ink, 5)
        sb, sh, sw = yb - bh, 11.8 * PM, 3.0 * PM                       # copper spire and vane
        poly(c, [(x - sw, sb), (x + sw, sb), (x + 9, sb - sh), (x - 9, sb - sh)], q("4f9a92"), 6); poly(c, [(x + sw * .3, sb), (x + sw, sb), (x + 9, sb - sh)], q("34746e"), 0, .75, out=False)
        for k in range(1, 9):
            hw = sw * (1 - k / 9); line(c, ((x - hw, sb - sh * k / 9), (x + hw, sb - sh * k / 9)), q("34746e"), 5)
        vy = sb - sh; line(c, ((x, vy), (x, vy - 2.5 * PM)), q("d9a441", .5), 17); line(c, ((x - 1.0 * PM, vy - 1.0 * PM), (x + 1.0 * PM, vy - 1.0 * PM)), q("d9a441", .5), 13); oval(c, x, vy - .1 * PM, 38, 38, q(GOLD, .5), 5)
        poly(c, [(x + dx * PM, vy - (2.05 + dy) * PM) for dx, dy in ((-1.05, .95), (-1., .35), (-.6, 0), (-.2, -.18), (.25, -.15), (.52, .15), (.55, .55), (.88, .68), (.62, .82), (.60, 1.02),
                                                                     (.42, 1.12), (.26, .95), (.18, .55), (-.18, .32), (-.45, .55), (-.62, 1.12), (-.8, .75))], q(GOLD, .5), 5)
        oval(c, x + .46 * PM, vy - 2.88 * PM, 7, 7, q("5a4020"), 0, out=False)


def _below(c, t, h, o):
    """town, hill of lights and faces far below: slower than the tower, so height is felt"""
    tod = o["tod"]
    y = 985 + (h - 34) * 1.5                                          # the horizon stays at eye level; the ground under it grows when we come down
    k = max(1., min(3., (36 / (h + 2)) ** .7))
    q = pic(("below", tod), W + 40, 1300, W / 2 + 20, 240, lambda g: (g.translate(-W / 2, 0), _ground(g, tod)))
    stamp(c, q, W / 2, y - 40 * k, k)
    rnd = random.Random(2)
    if tod == "night":
        dark = o.get("crowd") in ("shut", "shutsmile")
        for i in range(0 if dark else 420):                           # phones: a thousand tiny lights
            a, r = rnd.random(), rnd.random() ** .6
            u, v = W / 2 + (a - .5) * 2900 * (.62 + r) * k, y + (70 + 720 * r) * k
            if v < H + 10:
                b = .6 + .4 * math.sin(t * 2.5 + i); glow(c, u, v, (5 + 5 * r) * k, "dff0ff", .75 * b); rect(c, u - 1.2, v - 1.2, 2.4 + r, 2.4 + r, "ffffff", b)


def _ground(g, tod):
    q = lambda col, k=1.: gc(col, tod, k)
    treeline_px(g, 40, tod, r=46, x0=-60, x1=W + 60)
    grad(g, -20, 40, W + 40, 1120, q("6da45a"), q("4a7f48"))
    town(g, 40, tod, k=.7, seed=2)
    rng = random.Random(6)
    for i in range(9500):                                               # thirty thousand heads from high up
        a, r = rng.random(), rng.random() ** .6
        u, v = W / 2 + (a - .5) * 2900 * (.62 + r), 105 + 760 * r; s = 2.2 + 4.2 * r
        oval(g, u, v + s * 1.1, s * .95, s * .8, q(rng.choice(("c86a5a", "e0b45a", "7a9a6a", "9a86b8", "8a6a5a", "d8c8a8", "6a6a7a"))), 0, out=False)
        oval(g, u, v, s * .8, s * .8, q(rng.choice(("f1c7a3", "d9a07a", "8a5a42", "f6d8c0"))), 0, out=False); oval(g, u, v - s * .35, s * .8, s * .55, q(rng.choice(("3a2620", "6a4030", "b98a4a", "8a8a90"))), 0, out=False)
    for (x0, y0), (x1, y1) in (((60, 260), (620, 330)), ((620, 330), (1180, 260)), ((1180, 260), (1760, 340)), ((-100, 560), (640, 620)), ((640, 620), (1300, 560)), ((1300, 560), (2100, 660))):
        bulbs(g, (x0, y0), (x1, y1), 60, 16, 5 + (y0 > 400) * 2, tod)
    x, y = 1010, 210
    S.box(g, x - 90, y, 180, 74, q("b9774c"), 4, 3); S.box(g, x - 96, y - 44, 192, 16, q("8d94a6"), 3, 2)
    for s in (-1, 1):
        rect(g, x + s * 92 - 4, y - 40, 8, 90, q("8d94a6"))
    glow(g, x, y + 24, 170, "ffd9a0", .9 if tod == "night" else .3)


def _ladder(c, t, h, o):
    """fire engine and its ladder at full length: it ends LADDER_TOP metres up, far under the girl"""
    tod = o["tod"]; q = lambda col, k=.8: gc(col, tod, k)
    x0, y0, x1, y1 = sx(-7.2), sy(1.6, h), sx(-1.9), sy(LADDER_TOP, h)
    if y1 > H + 160 and y0 > H + 160:
        return
    dx, dy = x1 - x0, y1 - y0; ln = math.hypot(dx, dy); ux, uy = dx / ln, dy / ln; nx, ny = -uy, ux
    for part, (a, b, w) in enumerate(((0, .45, .40), (.38, .76, .32), (.70, 1., .25))):
        pa, pb = (x0 + dx * a, y0 + dy * a), (x0 + dx * b, y0 + dy * b)
        for s in (-1, 1):
            o_ = (nx * w * PM * s, ny * w * PM * s); line(c, ((pa[0] + o_[0], pa[1] + o_[1]), (pb[0] + o_[0], pb[1] + o_[1])), q("5a6070"), 19); line(c, ((pa[0] + o_[0], pa[1] + o_[1]), (pb[0] + o_[0], pb[1] + o_[1])), q("dfe5ec"), 11)
        n = int((b - a) * ln / (.36 * PM))
        for i in range(n + 1):
            u = a + (b - a) * i / n; m = (x0 + dx * u, y0 + dy * u); line(c, ((m[0] - nx * w * PM, m[1] - ny * w * PM), (m[0] + nx * w * PM, m[1] + ny * w * PM)), q("c3ccd6"), 9)
    S.box(c, x1 - .62 * PM, y1 - .10 * PM, 1.24 * PM, .16 * PM, q("d8493f"), 6, 5)              # little platform at the tip, rails
    for s in (-1, 1):
        line(c, ((x1 + s * .58 * PM, y1 - .1 * PM), (x1 + s * .58 * PM, y1 - .62 * PM)), q("dfe5ec"), 9)
    line(c, ((x1 - .58 * PM, y1 - .62 * PM), (x1 + .58 * PM, y1 - .62 * PM)), q("dfe5ec"), 9)
    b = .5 + .5 * math.sin(t * 9); glow(c, x1 + .5 * PM, y1 - .05 * PM, 120, "ff6a4a", .5 * b)


LADDER_TOP = 24.5
FIREMAN = (-1.9, LADDER_TOP + .06)                      # feet of the fireman: at_air(*FIREMAN, h)


@live("nl_fest_tower", "under")
def world(c, t, o):
    h, tod = o.get("h", 34.), o["tod"]
    for i, (x, y0, k, w) in enumerate(((300, 47, .5, 620), (1500, 58, .5, 760), (2050, 30, .45, 520), (700, 22, .4, 560))):    # clouds beside the tower
        y = sy(y0, h, k)
        if -300 < y < H + 200:
            q_ = pic(("cl", i, tod), w * 1.4, 340, w * .7, 300, lambda g: N.cumulus(g, 0, 0, w, 180, "rz_" + tod, 40 + i)); stamp(c, q_, (x + t * 9 + 400) % (W + 900) - 450, y, a=.85)
    fleet(c, t, [(x, sy(y, h, .55), m, d) for x, y, m, d in ((190, 26, 24, 0), (900, 20, 13, 1), (640, 60, 20, 4), (60, 66, 15, 6), (1120, 52, 11, 3), (420, 12, 12, 8), (980, 78, 17, 2))], tod, seed=3)
    _below(c, t, h, o)
    if o.get("ladder", tod == "night"):
        _ladder(c, t, h, o)
    _stone(c, h, tod, o.get("clock", (21, 8) if o["tod"] == "night" else (20, 10)))
    if o.get("torn", tod == "night"):
        blow = o.get("blow", .5); ex, ey = sx(EDGE[0]), sy(EDGE[1], h)
        bx, by = sx(BASKET[0]), sy(BASKET[1], h) + 8 * math.sin(.9 * t)
        c.save(); c.translate(bx, by); c.rotate(.40 + .018 * math.sin(.9 * t)); m = PM * .78
        balloon(c, 0, 0, m, tod=tod, rip=1., t=t * (1 + blow), rosie=True, sag=.6 + .25 * blow, burn=0.)
        c.restore()
        rag(c, t, h, tod, blow)
        rope(c, t, h, o, (bx + .62 * m, by - .55 * m), (ex, ey))


def rag(c, t, h, tod, blow):
    """a long strip of the coral cloth caught on the vane, waving"""
    x0, y0 = sx(TX) - 6, sy(EDGE[1] + .2 + 5.6 + 11.8 + 1.0, h)
    if y0 > H + 500 or y0 < -900:
        return
    n = 16; up, dn = [], []
    for i in range(n + 1):
        u = i / n; w = (1 - .55 * u) * .75 * PM
        x = x0 - u * 5.2 * PM; y = y0 + u * 1.9 * PM + (.10 + .30 * u) * PM * math.sin(5.2 * u - t * (3 + 3 * blow)) * (.5 + blow)
        up.append((x, y - w * .5)); dn.append((x, y + w * .5 + (12 if i % 2 else -8) * u))
    poly(c, up + dn[::-1], gc(CORAL, tod), 5); mid = [((a[0] + b[0]) / 2, a[1] * .55 + b[1] * .45) for a, b in zip(up, dn)]
    lo = [((a[0] + b[0]) / 2, a[1] * .25 + b[1] * .75) for a, b in zip(up, dn)]; poly(c, mid + lo[::-1], gc(TURQ, tod), 0, out=False)


def _cord(c, pts, w, tod):
    line(c, pts, gc("7a5230", tod), w * 1.5); line(c, pts, gc("e0ae6a", tod, .6), w)
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / (w * 1.3)))
        for i in range(n):
            u = i / n; x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; line(c, ((x - w * .4, y + w * .3), (x + w * .4, y - w * .3)), gc("a87844", tod, .6), w * .2)


def rope(c, t, h, o, start, edge):
    """from the basket over the stone edge down to her hand; threads 3..0 at the edge (0 = snapped)"""
    tod, th = o["tod"], o.get("threads", 3)
    t = t + o.get("rope_dt", 0.)                                       # same clock as the hand when hang() gets its own t
    ex, ey = edge[0] + GRIP_X * PM, edge[1] - .16 * PM
    w = .085 * PM
    _cord(c, [start, ((start[0] + ex) / 2, (start[1] + ey) / 2 + 22), (edge[0] - .02 * PM, ey - 10), (ex, ey + 2)], w, tod)
    hx, hy = hand(t, h, o.get("sway", .045)); L_ = math.hypot(hx - ex, hy - ey); ux, uy = (hx - ex) / L_, (hy - ey) / L_
    a, b = .10 * PM, .52 * PM                                          # the worn piece
    P = lambda d, s=0.: (ex + ux * d - uy * s, ey + uy * d + ux * s)
    if th > 0:
        _cord(c, [P(0), P(a)], w, tod); tail = .55 * PM
        _cord(c, [P(b), P(L_ + tail * .55), (P(L_ + tail)[0] + 9 * math.sin(2.1 * t), P(L_ + tail)[1])], w, tod)
        for i in range(3):
            s = (i - 1) * w * .36
            if i < th:
                line(c, (P(a, s), P((a + b) / 2, s * (1.6 if th > 1 else .4) + 2 * math.sin(17 * t + i)), P(b, s)), gc("f0c888", tod, .5), w * (.30 if th > 1 else .24))
        for i in range(th, 5):
            for q0, d in ((a, 1), (b, -1)):
                line(c, (P(q0, (i - 2) * w * .25), P(q0 + d * (.10 + .03 * (i % 3)) * PM, (i - 2) * w * .75 + 3 * math.sin(6 * t + i))), gc("d9a560", tod, .5), w * .16)
    else:
        for i in range(5):
            line(c, (P(a), P(a + (.12 + .03 * (i % 3)) * PM, (i - 2) * w * .7 + 3 * math.sin(6 * t + i))), gc("d9a560", tod, .5), w * .2)
        _cord(c, [P(0), P(a)], w, tod)
