"""Everyday rooms of scared. Import once: the sets register themselves (sc_canteen, sc_class, sc_pitch, sc_bus, sc_barber,
sc_fish, sc_bedroom, sc_kitchen). All furniture is in metres under one camera per view, so marks fit every view. Index: PLACES_B.md
    live(s, ...)            moving parts + crowd of the set of scene s (calls s.put in depth order)
    parts(stage, t, ...)    the same as a list [(floor y, fn(c))] for pictures without a Scene"""
from math import pi, sin, cos, tau
from random import Random
from functools import lru_cache
import cairo
from filmkit.lib import K, M, SL, A
import la_props as P
from la_core import rect, box, line, oval, poly, grad, halo, label, dk, lt, hexmix
R, S = SL.R, SL.S
marks, walk, bake = SL.marks, SL.walk, SL.bake
ink, white, cream, salt, pink, coral, gold, wood, green = '33293c', 'fffdf8', 'fff1d8', 'f7efe6', 'eeb3ae', 'd9604e', 'f2b53c', 'b57a48', '5d8f6b'
RED = 'e03a3a'
DOORS = ('c8503f', 'e0a23a', '5d8f6b', '9a5b86', 'd98a4a', '3f7d78')
sets, views, CAM, LIVE, HEADS = {}, {}, {}, {}, []


# ------------------------------------------------------------------ registration
def place(name, cams, stand, seats=None, frames=None, zones=None, info='', out=False, stands=None):
    """cams {variant: Cam} ('' = normal view). stand {mark: (x m, z m)}, seats {mark: (x, z, face, seat height)}.
    frames {view: (cx, cy, width)} for '' ; frames['+low'] = dict(...) for another camera. stands {variant: {mark: ..}} = marks that differ there."""
    key = 'sc_' + name

    def deco(fn):
        frames_ = frames or {}
        base = {k: v for k, v in frames_.items() if k[0] != '+'}
        for v, cam in cams.items():
            k = key + ('+' + v if v else '')
            f = dict(wide=(1200, 675, 2400), **{})
            f.update(base if not v else frames_.get('+' + v, {}))
            z = [q[1] for q in stand.values()]
            R.register(k, cam, dict(stand, **(stands or {}).get(v, {})), zones or [[(-5.5, max(z) + .4), (5.5, max(z) + .4), (5.5, 1.4), (-5.5, 1.4)]],
                       seats=seats, framings=f, z_main=next(iter(stand.values()))[1], variants=[q for q in cams if q])
            views[k] = S.MARKS[k]['views'] = f
            CAM[k] = cam
        R.MODULE[key] = __file__

        @S.stage(key, native=True, info=info or fn.__doc__)
        def draw(L, o):
            cam = CAM.get(key + '+' + o['variant'], CAM[key])
            with cam.on():
                fn(L, o, cam)
            tint(L, o['tod'], out)
        sets[key] = draw
        return fn
    return deco


def tint(L, tod, out=False):
    """The light of the hour on every layer: night = cool teal, dusk = grey-violet, sunrise = honey. Lamps and windows are painted after it."""
    col = dict(night='887fa7', dusk='e6b9ae', sunrise='ffe6cd').get(tod)
    for s in S._surfaces(L)[1 if out else 0:] if col else ():               # an outdoor sky has its own hour
        c = cairo.Context(s); c.set_operator(cairo.OPERATOR_MULTIPLY)
        m = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2400, 1350); q = cairo.Context(m); q.set_source_rgb(*K.C(col)); q.mask_surface(s, 0, 0)
        c.set_source_surface(m); c.paint()
        if tod == 'night': c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(*K.C('16456e'), .135); c.paint()


def hour(col, tod):
    """a colour of a live part at that hour (the plates get it from tint)"""
    k = dict(night='887fa7', dusk='e6b9ae', sunrise='ffe6cd').get(tod)
    if not k: return col
    a, b = K.C(col), K.C(k); q = [x * y for x, y in zip(a, b)]
    if tod == 'night': q = [x * .865 + y * .135 for x, y in zip(q, K.C('16456e'))]
    return ''.join('%02x' % int(255 * x) for x in q)


def cam_of(stage):
    n, _, v = SL.parse(stage)[:3]
    return CAM.get(f'{n}+{v}', CAM[n])


def live(s, t=None, **o):
    """Everything that moves in the set of this scene, in depth order."""
    for i, (y, fn) in enumerate(parts(s.stage, s.u if t is None else t, **o)):
        def go(c, fn=fn, i=i):
            HEADS.clear(); fn(c)
            for j, h in enumerate(HEADS): s.rigs[f'crowd_b{i}_{j}'] = dict(head=h)          # bubbles keep off these heads
        s.put(y, go)


def parts(stage, t=0., **o):
    n, tod, v, flags = SL.parse(stage)[:4]
    cam, out = cam_of(stage), []

    def put(z, fn, px=None):
        """fn(c) in metres (camera on); z = depth in m, or px = floor line in the picture"""
        def go(c):
            with cam.on():
                fn(c)
        out.append((cam.zy(z) if px is None else px, go))
    LIVE[n](put, cam, t, tod, v, **{**flags, **o})
    return out


# ------------------------------------------------------------------ small tools in metres
def pt(x, h, z): return P.pt(x, h, z)
def mline(c, pts, col, w, a=1.):
    """line through (x, h, z) points, width in metres"""
    line(c, [pt(*q) for q in pts], col, max(1.2, w * P.pz(pts[0][2])), a)
def moval(c, x, h, z, rx, ry, col, lw=2., a=1.):
    X, Y = pt(x, h, z); p = P.pz(z)
    oval(c, X, Y, rx * p, ry * p, col, lw, a, lw > 0)
def mlabel(c, s, x, h, z, size, col=ink):
    X, Y = pt(x, h, z); label(c, s, X, Y, size * P.pz(z), col)
def glass(c, x, h, z, r, hh, col, a=.9):
    X, Y = pt(x, h, z); p = P.pz(z)
    box(c, X - r * p, Y - hh * p, 2 * r * p, hh * p, col, r * p * .4, 2, a)


def shaft(c, top, bottom, col='fff2c4', a=.3):
    """light beam: top edge (2 px points) to bottom edge (2 px points)"""
    g = cairo.LinearGradient(*top[0], *bottom[0])
    k = K.C(col)
    g.add_color_stop_rgba(0, *k, 0); g.add_color_stop_rgba(.3, *k, a); g.add_color_stop_rgba(1, *k, 0)
    c.move_to(*top[0]); c.line_to(*top[1]); c.line_to(*bottom[1]); c.line_to(*bottom[0]); c.close_path()
    c.set_source(g); c.fill()


def shade(L, a=.26, x=.5, col='5a3f5e', right=False):
    """soft shadow from the left (or right) edge: the light has one direction"""
    c = L.ctx['near']; g = cairo.LinearGradient(2400 if right else 0, 0, 2400 * (1 - x if right else x), 0)
    g.add_color_stop_rgba(0, *K.C(col), a); g.add_color_stop_rgba(1, *K.C(col), 0); c.rectangle(0, 0, 2400, 1350); c.set_source(g); c.fill()


def sun(c, x0, x1, z0, z1, col='ffe9a8', a=.5, skew=-.6, h=.004):
    """window light lying on the floor, four panes"""
    for i in (0, 1):
        for j in (0, 1):
            xa, xb = x0 + (x1 - x0) * (i + .04) / 2, x0 + (x1 - x0) * (i + .94) / 2
            za, zb = z0 + (z1 - z0) * (j + .04) / 2, z0 + (z1 - z0) * (j + .94) / 2
            poly(c, [pt(xa + skew * (za - z1), h, za), pt(xb + skew * (za - z1), h, za),
                     pt(xb + skew * (zb - z1), h, zb), pt(xa + skew * (zb - z1), h, zb)], col, 0, a, False)


def beam(L, top, bottom, col='fff2c4', a=.3):
    """light beam behind the people, only a breath of it before them: faces stay clear"""
    shaft(L.ctx['mid'], top, bottom, col, a); shaft(L.ctx['near'], top, bottom, col, a * .22)


SKY = dict(day=('8ecbe6', 'fdf0e4'), sunrise=('f3b9a6', 'fff0cf'), dusk=('5d5688', 'f19a78'), night=('141c48', '4c5592'))


def town_view(c, x0, y0, x1, y1, tod='day', seed=0, far=False):
    """Whitepan through a window: white salt houses, coloured doors, a strip of the pink lake."""
    w, h, r = x1 - x0, y1 - y0, Random(seed)
    night, dark = tod == 'night', tod in ('night', 'dusk')
    grad(c, x0, y0, w, h, *SKY.get(tod, SKY['day']))
    if night:
        for _ in range(int(w * h / 1500)):
            oval(c, r.uniform(x0, x1), r.uniform(y0, y0 + h * .5), 1.6, 1.6, white, 0, r.uniform(.4, .9), False)
    else:
        for i in range(3):
            cx, cy = x0 + w * r.random(), y0 + h * r.uniform(.12, .34)
            for dx in (-.1, 0, .1):
                oval(c, cx + dx * w, cy, .09 * w, .035 * h + 5, white, 0, .7 if not dark else .22, False)
    hz = y0 + h * .58
    rect(c, x0, hz, w, h, '6d5a86' if night else 'b9788c' if dark else 'f0b4bd')
    for i in range(5):
        line(c, [(x0 + w * r.random(), hz + 5 + i * 5), (x0 + w * r.random(), hz + 5 + i * 5)], white, 2, .35)
    x = x0 - 20
    u = h * (.22 if far else .36)
    while x < x1:
        bw, bh = u * r.uniform(.8, 1.25), u * r.uniform(.75, 1.15)
        g = y1 + h * .03
        wall = '59608f' if night else 'd9b6b4' if dark else r.choice(('fffaf2', 'f8ece4', 'fdf3ea'))
        box(c, x, g - bh - h * .16, bw, bh + h * .2, wall, 2, 2)
        poly(c, [(x - 4, g - bh - h * .16), (x + bw * .5, g - bh * 1.38 - h * .16), (x + bw + 4, g - bh - h * .16)],
             '3d3f68' if night else '9b6d77' if dark else r.choice(('dd9a86', 'd9a98e', 'c98f88')), 2)
        for k in (.18, .6):
            lit = dark and r.random() < .7
            box(c, x + bw * k, g - bh * .78 - h * .16, bw * .22, bh * .3, 'ffd77a' if lit else '6f8a94' if not night else '2c3260', 2, 1.5)
        box(c, x + bw * .38, g - bh * .36 - h * .1, bw * .24, bh * .36 + h * .1, DOORS[r.randrange(6)], 2, 1.5)
        x += bw * 1.12
    rect(c, x0, y1 - h * .07, w, h * .07, '4a4f78' if night else 'e9ddd0')


def window(L, x0, x1, h0, h1, z, tod, seed=0, frame=white, curtain=None, nx=2, far=False, back=None):
    """Window in the back wall (view painted after the night grade). back = own view painter(c, x0, y0, x1, y1)."""
    c = L.ctx['far']
    P.quad(c, x0 - .09, x1 + .09, h0 - .09, h1 + .09, z, dk(frame, .08), 2.5)
    a, b, d, e = (*pt(x0, h1, z), *pt(x1, h0, z))
    fr = frame if tod in ('day', 'sunrise') else dk(frame, .5 if tod == 'night' else .25)
    p = P.pz(z)

    def paint(L_, cam=(P.pt, P.pz)):
        c.save(); c.rectangle(a, b, d - a, e - b); c.clip()
        (back or town_view)(c, a, b, d, e, *(() if back else (tod, seed, far)))
        poly(c, [(a + (d - a) * .1, e), (a + (d - a) * .45, b), (a + (d - a) * .6, b), (a + (d - a) * .25, e)], white, 0, .13, False)
        c.restore()
        for i in range(1, nx):
            rect(c, a + (d - a) * i / nx - .025 * p, b, .05 * p, e - b, fr)
        rect(c, a, b + (e - b) * .36, d - a, .045 * p, fr)
        c.rectangle(a, b, d - a, e - b); c.set_source_rgb(*K.C(dk(fr, .35))); c.set_line_width(2.5); c.stroke()
    paint(L) if tod == 'day' else L.post.append(paint)
    P.box3(c, x0 - .16, x1 + .16, z - .14, z, h0 - .14, h0 - .07, frame)
    if curtain:
        for s, xe in ((-1, x0), (1, x1)):
            q = [(xe + s * .34, h1 + .2), (xe - s * .26, h1 + .2), (xe - s * .1, (h0 + h1) / 2 - .1), (xe - s * .2, h0 - .3), (xe + s * .32, h0 - .3)]
            poly(c, [pt(u, v, z - .05) for u, v in q], curtain, 2.5)
            for k in (.2, .08, -.04):
                mline(c, [(xe + s * (k + .05), h1 + .17, z - .05), (xe + s * k, h0 - .25, z - .05)], dk(curtain, .2), .012, .8)
        mline(c, [(x0 - .45, h1 + .21, z - .06), (x1 + .45, h1 + .21, z - .06)], '8a5b3c', .04)


def lamp(L, x, h, z, ceil, col=coral, on=True, r=.24, glow=1.):
    c = L.ctx['far']
    mline(c, [(x, ceil, z), (x, h + .2, z)], ink, .018)
    X, Y = pt(x, h, z); p = P.pz(z)
    if on:
        L.post.append(lambda _: halo(c, X, Y + .1 * p, 1.1 * p, .9 * p, 'ffdc92', .42 * glow))
    oval(c, X, Y + .02 * p, r * .62 * p, .07 * p, 'fff6d0' if on else 'd8d0c4', 1.5)
    poly(c, [(X - .07 * p, Y - .2 * p), (X + .07 * p, Y - .2 * p), (X + r * p, Y), (X - r * p, Y)], col, 2.5)


def bunting(c, x0, x1, h, z, sag=.25, n=18):
    cols = ('e58b76', 'f2c35a', '8fb58a', 'c48bb0', 'fff1d8')
    f = lambda u: (x0 + (x1 - x0) * u, h - sag * 4 * u * (1 - u), z)
    mline(c, [f(i / 20) for i in range(21)], ink, .012)
    for i in range(n):
        u = (i + .5) / n; x, hh, _ = f(u); w = (x1 - x0) / n * .38
        poly(c, [pt(x - w, hh, z), pt(x + w, hh, z), pt(x, hh - .2, z)], cols[i % 5], 1.5)


def paper(c, x, h, z, w=.3, hh=.38, kind=0, col='fffaf0'):
    P.quad(c, x - w / 2, x + w / 2, h, h + hh, z, col, 1.5)
    def point(a,b):
        return pt(x+w*a,h+hh*b,z)
    def disc(a,b,r,col):
        moval(c,x+w*a,h+hh*b,z,w*r,w*r,col,1)
    if kind%4==1:
        # A tilted red rocket and a single round porthole
        poly(c,[point(a,b) for a,b in ((-.32,.42),(-.16,.6),(-.05,.47))],'ed9a2a',1)
        poly(c,[point(a,b) for a,b in ((-.36,.59),(-.19,.67),(.06,.82),(.32,.87),(.26,.67),(.08,.5),(.02,.34),(-.12,.49))],'d64b3b',1.3)
        disc(.08,.69,.096,'fff6d7')
    elif kind%4==2:
        poly(c,[point(-.12,.61),point(-.38,.78),point(-.38,.43)],'da5743',1)
        moval(c,x+.05*w,h+.61*hh,z,w*.3,w*.2,'f29b35',1.2)
        disc(.2,.65,.045,'422f41')
    elif kind%4==3:
        disc(0,.61,.27,'9962a6')
        mline(c,[(x-.4*w,h+.49*hh,z),(x+.4*w,h+.73*hh,z)],'f4a433',w*.082)
        disc(-.29,.81,.05,'f4a433')
    else:
        disc(0,.61,.29,'fffefa')
        disc(0,.61,.11,'3e3545')
        for j in range(5):
            a=j*2*pi/5
            disc(.22*cos(a),.61+.22*w/hh*sin(a),.053,'3e3545')
    for i in range(2):
        mline(c, [(x - w * .34, h + hh * (.12 + .11 * i), z), (x + w * (.34 - .2 * i), h + hh * (.12 + .11 * i), z)], '8a7a80', .012)


# ------------------------------------------------------------------ the school people: 24 different ones as cached pictures
def _school():
    try:
        import sc_people as Q
        if len(getattr(Q, 'KIDS', ())) >= 24:
            return list(Q.KIDS[:24])
    except Exception:
        pass
    tops = ('b8473f', 'e6a63a', '5f8a5a', '8d5b93', 'e9ddc4', 'c9702f', 'a9566f', '77803f')
    skins = ('f3cfae', '8d5a3c', 'd9a57c', 'f6d8c0', 'a8714c', 'e6b98e')
    hairs = dict(f=('pony', 'puffs', 'wavybob', 'knot', 'longx', 'braid'), m=('crew', 'curlytop', 'sidep', 'afro', 'bowl', 'flattop'))
    out = []
    for i in range(24):
        n, g = f'PUPIL{i}', 'fm'[i % 2]
        if n not in K.CAST:
            K.add(n, f'X{300 + i}:{"kid" if i % 6 == 4 else "teen"}:{g}')
            sk = skins[(i + i // 6) % 6]
            hc = ('3a221c', '6b3b22', '1f1714', 'a4532c', '2a1c18', 'd6a050')[(i * 5 + i // 6) % 6]
            K.CAST[n].update(skin=sk, hair=hairs[g][(i // 2 + i // 12) % 6], hair_col='2a1c18' if sk in ('8d5a3c', 'a8714c') else hc,
                             top=tops[(i * 3 + i // 8) % 8], glasses=i % 9 == 5, pants=('4d5160', '6b5a4a', '5a4a5c')[i % 3], hat=None)
            h = (1.34 if i % 6 == 4 else 1.58 + .035 * ((i * 5) % 7))
            K.CAST[n]['body'] = dict(K.CAST[n]['body'], height=h)
            K.HEIGHT[n] = K.M(h)
        out.append(n)
    K._spec.cache_clear()
    return out


SCHOOL = _school()
RES = 270                                     # px per metre of the cached pictures
MOODS = ('polite', 'flat', 'normal', 'laugh', 'whisper', 'scared')


def _pose(who, mood, phase, d, sit, i):
    """pose of one pupil; d = side where Ben is (+1 right)"""
    back = sit == 'back'
    if sit:
        p = M.pose('sofa', .1, d, who)
        p['mouth'] = 0
    else:
        p = M.pose('idle', .1, d, who)
    k = i % 4
    p['blink'] = 1. if phase == 2 else 0.
    w = max(0, K.CAST[who]['body'].get('shoulder_w', .25) - .25)
    if mood == 'polite':
        p.update(emo='smile', motion_yaw=.16 * d, face_yaw=.5 * d, look=(.9 * d, 0), lean=-.05 * d - .02 * d * (phase == 1), mouth=0, fx={'sweat'} if i % 2 == 0 else set(),
                 shrug=.016, face_roll=-.05 * d)
        if not sit:
            p['reach'] = [dict(l=(-.14 - w, -.38), r=(.14 + w, -.38)), dict(l=(-.05, -.5), r=(.05, -.51)),
                          {('r' if d > 0 else 'l'): (d * (.2 + w), -.70), ('l' if d > 0 else 'r'): (-d * (.14 + w), -.38)},
                          dict(l=(-.07, -.54), r=(.07, -.54))][k]
    elif mood == 'flat':
        p.update(emo='scared', motion_yaw=0., face_yaw=.34 * d, look=(.85 * d, .1), mouth=(.1, .35, .1, .55)[k], shrug=.03, lean=-.012 * d,
                 fx={'sweat'} if i % 3 == 0 else set(), root_y=-.006)
        if not sit:
            a = (.165 + w, -.37 - .05 * (k % 2))
            p['reach'] = dict(l=(-a[0], a[1]), r=a) if k != 3 else dict(l=(-.06, -.60), r=(.06, -.605))
    elif mood == 'scared':
        p.update(emo='scared', motion_yaw=.3 * d, look=(.9 * d, 0), lean=-.07 * d, mouth=.4, fx={'sweat'})
    else:
        e = -1 if i % 2 else 1                                  # neighbours talk to each other, nobody looks at Ben
        p.update(emo=('happy', 'smile', 'neutral', 'laugh')[(k + (mood == 'laugh')) % 4], motion_yaw=.30 * e, face_yaw=.5 * e, look=(.7 * e, .15),
                 mouth=(.05, .45, .05)[phase] if k < 2 else 0., lean=.025 * e, fx=set())
        if mood == 'whisper':
            p.update(emo='neutral', face_roll=.07 * e, lean=.06 * e)
        if not sit:
            p['reach'] = [dict(l=(-.14 - w, -.38), r=(.14 + w, -.38)), {('r' if e > 0 else 'l'): (e * (.2 + w), -.56), ('l' if e > 0 else 'r'): (-e * (.14 + w), -.38)},
                          dict(l=(-.05, -.5), r=(.05, -.51)), dict(l=(-.14 - w, -.38), r=(.14 + w, -.38))][k]
    return p


@lru_cache(maxsize=150)
def sprite(who, mood, phase, d, sit, i):
    """(surface, x of the feet, y of the feet) of one pupil at RES px per metre"""
    k = RES / K.PPM
    H = K.height(who, k)
    w, h = int(H * .95), int(H * 1.28)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    K.draw(cairo.Context(s), who, w / 2, h - .06 * H, _pose(who, mood, phase, d, sit, i), .1 + i * .31, k, view='back' if sit == 'back' else 'front')
    s.flush()
    return s, w / 2, h - .06 * H


def pupil(c, i, x, y, ppm, mood='normal', t=0., d=1, sit='', who=None):
    """One of the 24 (or who=) as a cached picture, feet at (x, y). Breathes, blinks, trembles when he is flat on the wall."""
    who = who or SCHOOL[i % 24]
    u = t + i * 1.37
    blink = (u % (3.1 + i % 5 * .37)) < .13
    talk = mood in ('normal', 'laugh', 'whisper') and sin(u * 2.1) > 0 and (u * 5) % 1 < .5
    im, ox, oy = sprite(who, mood, 2 if blink else 1 if talk or (mood == 'polite' and sin(u * .9) > 0) else 0, d, sit, i % 24)
    k = ppm / RES
    sx = sin(u * 47) * .004 * ppm if mood in ('flat', 'scared') else 0
    hop = abs(sin(u * 6)) * .02 * ppm if mood == 'laugh' else 0
    c.save(); c.translate(x + sx, y - hop)
    c.transform(cairo.Matrix(1, 0, .012 * sin(u * 1.3) if mood not in ('flat',) else 0, 1 + .006 * sin(u * 2.2), 0, 0))
    c.scale(k, k); c.set_source_surface(im, -ox, -oy); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
    h = K.height(who, ppm / K.PPM)
    HEADS.append((x, y - (.70 if sit else .84) * h, .15 * h))
    return dict(head=HEADS[-1], h=h)


def sit_y(who, seat_y, ppm): return seat_y + M.SOFA_SEAT(who) * K.height(who, ppm / K.PPM)


def sitter(put, cam, i, x, z, mood, t, d=1, back=False, seat_h=.30, who=None, dz=0.):
    """a pupil on a seat at (x, z); his hips on the seat top"""
    def go(c):
        X, Y = cam.pt(x, seat_h, z); p = cam.pz(z); n = who or SCHOOL[i % 24]
        pupil(c, i, X, sit_y(n, Y, p), p, mood, t, d, 'back' if back else 'sit', who)
    put(z + dz, go)


# ================================================================== CANTEEN
CT = dict(x0=-1.15, x1=3.25, z=4.55, dm=.95)                          # his long table
CX = [CT['x0'] + .44 + .88 * i for i in range(5)]
CZF, CZN = CT['z'] + .78, CT['z'] - .80
SEATS12 = {f'far{i + 1}': (CX[i], CZF, 'front') for i in range(5)}
SEATS12.update({f'near{i + 1}': (CX[i], CZN, 'back') for i in range(5)})
SEATS12.update(end_l=(CT['x0'] - .34, CT['z'], 'right'), end_r=(CT['x1'] + .34, CT['z'], 'left'))
CROWD_T = ((-4.15, 5.55), (-4.0, 3.55))                               # the two tables of the others (x, z), 2.1 m long
CWALL = 7.3


def food(c, x, z, h=.62, kind=0):
    """tray with plate, cup, apple on a table top"""
    P.hquad(c, x - .19, x + .19, z - .13, z + .13, h + .012, ('e8c9a0', 'e9a08c', 'bcd0a8')[kind % 3], 1.8)
    moval(c, x - .04, h + .03, z, .105, .034, white, 1.6)
    for j in range(5):
        moval(c, x - .1 + .03 * j, h + .05 + .012 * (j % 2), z, .024, .017, ('e8a93c', 'cf6b48', '86a65a')[(kind + j // 2) % 3], 1)
    glass(c, x + .13, h + .02, z, .027, .085, ('f4d7c0', 'f7efe6', 'e9b2a6')[kind % 3])


def fries(c, x, z, h=.62, n=14):
    """his plate of fries (n left)"""
    P.hquad(c, x - .2, x + .2, z - .14, z + .14, h + .012, 'e8c9a0', 2)
    moval(c, x, h + .03, z, .13, .045, white, 2)
    r = Random(3); X, Y = pt(x, h + .045, z); p = P.pz(z)
    for j in range(n):
        a, b = r.uniform(-.085, .085), r.uniform(-.02, .03); q = r.uniform(-.06, .06)
        line(c, [(X + (a - q) * p, Y - b * p), (X + (a + q) * p, Y - (b + .045) * p)], 'b9772a', .026 * p)
        line(c, [(X + (a - q) * p, Y - b * p), (X + (a + q) * p, Y - (b + .045) * p)], 'ffcf57', .018 * p)


def cchair(c, x, z, part, face='back', col=coral, turn=0):
    """canteen chair in two parts: 'seat' (behind a sitter seen from the back) and 'rest' (in front of him)"""
    if face == 'front' or face in ('left', 'right'):
        if part == 'seat':
            P.fshadow(c, x, z, .5, .2)
            P.chair(c, x, z, col, face, '8d6a58')
            if face == 'front':
                mline(c, [(x - .1, .66, z + .2), (x + .1, .66, z + .2)], dk(col, .25), .03)
        return
    if part == 'seat':
        P.fshadow(c, x, z, .5, .2)
        for s in (-1, 1):
            P.leg(c, x + s * .17, z + .18, .30, .035, '8d6a58')
        P.box3(c, x - .21, x + .21, z - .2, z + .2, .255, .30, dk(col, .05), top=col)
    else:
        for s in (-1, 1):
            P.leg(c, x + s * .17, z - .2, .58, .035, '8d6a58')
        P.quad(c, x - .2, x + .2, .42, .68, z - .2, col, 2.5)
        mline(c, [(x - .1, .62, z - .2), (x + .1, .62, z - .2)], dk(col, .25), .03)


@place('canteen', {'': R.Cam(400, 2.1, 1130), 'high': R.Cam(-380, 4.6, 1130), 'low': R.Cam(790, .95, 1130)},
       dict(center=(0, 2.9), ben=(1.05, 2.9), left=(-1.7, 3.1), right=(2.7, 2.8), behind=(CX[2], 5.9), behind_r=(CX[3] + .2, 5.9), door=(-5.2, 6.4),
            window=(2.5, 6.75), counter=(4.7, 5.8), crowd=(-4.1, 4.5), own=(-2.0, 3.3)),
       dict(SEATS12, own_seat=(-1.75, 3.7, 'right')),
       dict(medium=(1480, 800, 1330), close=(1410, 690, 700), pair=(1510, 715, 880), crowd=(390, 790, 1000), flat=(760, 660, 1230), window=(1700, 560, 860), table=(1440, 830, 1500), own=(1020, 790, 1400),
            **{'+high': dict(medium=(1440, 640, 1500), table=(1440, 640, 1500), close=(1410, 560, 800)),
               '+low': dict(medium=(1440, 800, 1400), close=(1410, 690, 760), crowd=(390, 760, 1000), flat=(760, 700, 1300))}))
def canteen(L, o, cam):
    """School canteen: his long table with 12 chairs in the sun, everybody else squeezed at the left, counter at the right."""
    tod, f, c = o['tod'], L.ctx['far'], L.ctx['mid']
    day = tod == 'day'
    P.room(L, CWALL, 12.6, 3.3, 'fbf1e4', 'f1dfcf', ('dfa37c', 'eec6a4'), 'tile', .62, 'f6ead9', None, base='a8655a', wains=(1.02, 'e7a79c'))
    for i in range(-10, 11):                                            # tiles of the dado
        mline(f, [(i * .62, .12, CWALL), (i * .62, 1.02, CWALL)], 'd58f85', .012)
    mline(f, [(-6.3, .56, CWALL), (6.3, .56, CWALL)], 'd58f85', .012)
    P.quad(f, -6.3, 6.3, 1.0, 1.08, CWALL, 'fff7ea', 2)
    for x in (-3.4, 0, 3.4):                                            # ceiling beams
        P.box3(L.ctx['sky'], x - .09, x + .09, 1.6, CWALL, 3.1, 3.3, 'c48a63')
    for i, x in enumerate((-4.9, -2.75, -.6)):
        window(L, x - .72, x + .72, 1.3, 2.75, CWALL, tod, i, curtain=None, far=True)
    # the ground floor window the teacher leaves through (live: window_open)
    window(L, 1.75, 3.25, .95, 2.75, CWALL, tod, 7, far=True)
    for s_, z in ((1, 5.6), (1, 3.9)):                                  # side windows, the sun comes from here
        q = [pt(6.28, 1.1, z - .7), pt(6.28, 2.8, z - .7), pt(6.28, 2.8, z + .7), pt(6.28, 1.1, z + .7)]
        poly(f, q, 'fff8dc' if day else 'f7a77e' if tod == 'dusk' else '3b4374', 5)
        line(f, [pt(6.27, 1.95, z - .7), pt(6.27, 1.95, z + .7)], white, 7)
        line(f, [pt(6.27, 1.1, z), pt(6.27, 2.8, z)], white, 7)
    # counter and hatch
    P.quad(f, 3.75, 6.0, 1.15, 2.35, CWALL, '8a4b43', 3)
    P.quad(f, 3.85, 5.9, 1.2, 2.25, CWALL, 'f6cf9c', 2)
    for i, h in enumerate((1.62, 1.95)):
        mline(f, [(3.9, h, CWALL), (5.85, h, CWALL)], 'a9705a', .035)
        for j in range(7):
            x = 4.05 + j * .28
            if (i + j) % 3: moval(f, x, h + .09, CWALL, .07, .09, ('e9ddd0', 'd98a6a', 'c9b28f')[j % 3], 1.5)
            else: P.quad(f, x - .08, x + .08, h + .02, h + .2, CWALL, ('c8503f', 'e0a23a', '5d8f6b')[j % 3], 1.5)
    P.quad(f, 3.95, 5.8, 2.42, 2.86, CWALL, '4f6a55', 3)
    mlabel(f, "TODAY: FRIES", 4.87, 2.58, CWALL, .2, cream)
    P.counter(c, 3.7, 6.25, 6.25, .6, .92, 'd98876', 'f6efe2', doors=True)
    mline(c, [(3.7, .78, 6.05), (6.25, .78, 6.05)], 'c9b8a8', .05)
    for i in range(4):                                                  # salad bar
        x = 3.98 + i * .5
        P.box3(c, x - .2, x + .2, 6.35, 6.65, .92, 1.0, 'cfd2cc')
        for j in range(6): moval(c, x - .14 + j * .056, 1.03 + .02 * (j % 2), 6.35, .045, .035, ('83a95a', 'e0662f', 'efc24a', 'c9473f')[i], 1)
    P.hquad(c, 3.8, 6.1, 6.2, 6.7, 1.42, 'f2dcd2', 2, .55)
    # door, board, posters, clock
    P.clock(f, .62, 2.5, CWALL, .2, 'b5493f')
    for i, (x, h) in enumerate(((.42, 1.42), (.84, 1.5), (1.22, 1.38))): paper(f, x, h, CWALL - .01, .3, .4, i + 1)
    bunting(f, -6.2, -.2, 3.05, 6.7); bunting(f, -.2, 6.2, 3.05, 6.7)
    for x in (-4, .2, 2.4, 4.9): lamp(L, x, 2.72, 5.2, 3.3, 'c9574a', True, .26, .5 if day else 1.)
    P.bigplant(c, 3.42, 6.9, 1.35, 3, 'c8705a', ('5f9356', '7bb063', '4a7d49'))
    P.bin_(c, .1, 6.95, '7f9a6a')
    # left wall: coat rail, trolley
    for i in range(7):
        z = 6.9 - i * .42
        X, Y = pt(-6.25, 1.65, z); q = P.pz(z)
        poly(f, [(X - .03 * q, Y), (X + .06 * q, Y), (X + .13 * q, Y + .6 * q), (X - .03 * q, Y + .62 * q)], ('c8503f', 'e0a23a', '7f9a6a', '9a5b86')[i % 4], 1.8)
    line(f, [pt(-6.26, 1.66, 7.1), pt(-6.26, 1.66, 3.9)], '9a6a48', 7)
    # floor light: his table stands in the only sunny place
    if tod in ('day', 'sunrise'):
        sun(c, 1.2, 3.6, 2.2, 3.9, a=.42); sun(c, -1.6, .8, 2.2, 3.9, a=.42); sun(c, -.2, 2.9, 5.2, 6.6, a=.36)
    for (x, z) in CROWD_T:
        P.fshadow(c, x, z, 2.5, .28, 1.2)
        P.box3(c, x - 1.05, x + 1.05, z + .42, z + .66, .255, .30, 'a86f4c', top='c98e62')
        for s in (-1, 1): P.leg(c, x + s * .9, z + .46, .26, .06, '7a5040')
        t = L.front(cam.zy(z - .36))
        P.table(t, x, z, 2.1, .72, .62, 'f0dcc0', '8d6a58')
        for j in range(5): food(t, x - .82 + .41 * j, z + .12 * (-1) ** j, kind=j)
        b = L.front(cam.zy(z - .62))
        P.box3(b, x - 1.05, x + 1.05, z - .78, z - .56, .255, .30, 'a86f4c', top='c98e62')
        for s in (-1, 1): P.leg(b, x + s * .9, z - .76, .26, .06, '7a5040')
    # his table and the 12 chairs: far row + ends in mid, table front, near chairs in two parts
    P.fshadow(c, (CT['x0'] + CT['x1']) / 2, CT['z'] - .1, 5, .3, 2.2)
    for x in CX: cchair(c, x, CZF, 'seat', 'front')
    cchair(c, CT['x0'] - .34, CT['z'], 'seat', 'right'); cchair(c, CT['x1'] + .34, CT['z'], 'seat', 'left')
    t = L.front(cam.zy(CT['z'] - CT['dm'] / 2))
    P.table(t, (CT['x0'] + CT['x1']) / 2, CT['z'], CT['x1'] - CT['x0'], CT['dm'], .62, 'fff0d6', 'a8705a')
    if tod in ('day', 'sunrise'):
        for x in (-.9, .75, 2.1): P.hquad(t, x, x + .75, CT['z'] - .44, CT['z'] + .42, .623, 'fffbe2', 0, .8, False)
    for x in CX:
        if x != CX[2]: P.hquad(t, x - .07, x + .07, CT['z'] + .17, CT['z'] + .27, .625, white, 1.2)
    glass(t, (CX[3] + CX[2]) / 2, .62, CT['z'] + .05, .055, .2, 'f6dfca'); moval(t, CX[1] + .44, .69, CT['z'], .05, .06, 'c8503f', 1.5)
    s_, r_ = L.front(cam.zy(CZN + .14)), L.front(cam.zy(CZN - .2))
    for x in CX: cchair(s_, x, CZN, 'seat'); cchair(r_, x, CZN, 'rest')
    # beams from the side windows, shade where the others sit
    shade(L)
    if tod in ('day', 'sunrise'):
        beam(L, (pt(6.2, 2.7, 4.6), pt(6.2, 1.3, 4.6)), (pt(1.4, .5, 4.3), pt(3.0, 0, 3.6)), a=.26)
        beam(L, (pt(6.2, 2.7, 6.2), pt(6.2, 1.3, 6.2)), (pt(-.7, .6, 5), pt(.9, 0, 4.4)), a=.24)
    elif tod == 'dusk':
        beam(L, (pt(6.2, 2.7, 4.6), pt(6.2, 1.3, 4.6)), (pt(1.4, .5, 4.3), pt(3.0, 0, 3.6)), 'ff9d6a', .3)


def casement(c, x0, x1, h0, h1, z, k):
    """two window wings that swing into the room; the opening shows the bright outside"""
    if k <= 0: return
    a = min(1, k) * 1.25
    for s, xe in ((1, x0), (-1, x1)):
        w = (x1 - x0) / 2
        q = [(xe, h0, z), (xe, h1, z), (xe + s * w * cos(a), h1, z - w * sin(a)), (xe + s * w * cos(a), h0, z - w * sin(a))]
        poly(c, [pt(*p) for p in q], 'dff1f2', 2, .35)
        for i in range(4): mline(c, [q[i], q[(i + 1) % 4]], white, .06)


def canteen_live(put, cam, t, tod, v, mood='polite', table=(), window_open=0., crowd=True, fries_left=14, plate=None, own=False, row=None, tray=0., gone=(), **_):
    """mood polite | flat | normal | none. table = names / True (all 12 chairs taken). plate = seat name of his fries."""
    if window_open:
        put(CWALL - .05, lambda c: (P.quad(c, 1.75, 3.25, .95, 2.75, CWALL, 'e4f3ee', 0, 1, False),
                                    town_view(c, *cam.pt(1.75, 2.75, CWALL), *cam.pt(3.25, .95, CWALL), tod, 7, True), casement(c, 1.75, 3.25, .95, 2.75, CWALL, window_open)))
    if mood == 'none' or not crowd: names = []
    else: names = list(range(24))
    if mood == 'flat':
        people = list(row or names)
        n = len(people)
        for j, q in enumerate(people):
            if j in gone: continue
            x = -6.0 + 7.3 * (j + .5) / n; z = CWALL - .17 - .05 * (j % 2)
            put(z, lambda c, q=q, j=j, x=x, z=z: pupil(c, j, *cam.pt(x, 0, z), cam.pz(z), 'flat', t, 1, '', q if isinstance(q, str) else None))
        put(4.2, lambda c: tipped(c, -2.55, 4.45))
    elif names:
        m = 'polite' if mood == 'polite' else mood
        taken = 12 if table is True else 0
        order = [q for q in names[taken:] if q not in gone]
        def nxt(): return order.pop(0) if order else None
        for (x, z), cnt in zip(CROWD_T, (5, 5)):
            for j in range(cnt):
                i = nxt()
                if i is not None: sitter(put, cam, i, x - .82 + .41 * j - (.1 if m == 'polite' else 0), z + .54, m, t)
        for j in range(3 if m == 'normal' else 4):
            i = nxt()
            if i is not None: sitter(put, cam, i, CROWD_T[1][0] - .78 + .5 * j, CROWD_T[1][1] - .67, m, t, 1, True)
        j = 0
        while order:                                             # the rest stands behind the far table
            i = nxt(); x = -5.5 + .40 * j; z = 6.75 - .12 * (j % 2)
            put(z, lambda c, i=i, x=x, z=z: pupil(c, i, *cam.pt(x, 0, z), cam.pz(z), m, t))
            j += 1
    if table:
        who = list(range(12)) if table is True else list(table)
        for q, (name, (x, z, face)) in zip(who, SEATS12.items()):
            if q is None: continue
            n = q if isinstance(q, str) else SCHOOL[q]
            if face in ('left', 'right'):
                def go(c, x=x, z=z, n=n, face=face):
                    X, Y = cam.pt(x, .30, z); k = cam.pz(z) / K.PPM
                    M.draw(c, 'table', n, t=t + x, seat=(X, Y), d=1 if face == 'right' else -1, scale=k, eat=True, over=dict(emo='happy', mouth=.3 * abs(sin(5 * t + x))))
                put(z + .01, go)
            else:
                sitter(put, cam, q if isinstance(q, int) else 7, x, z, 'normal', t, 1, face == 'back', who=n)
        def trays(c):
            for j, x in enumerate(CX):
                food(c, x, CT['z'] + .22, kind=j); food(c, x + .1, CT['z'] - .22, kind=j + 1)
        put(CT['z'] - CT['dm'] / 2 - .002, trays)
    if plate:
        x, z, f = SEATS12[plate]
        x += {'left': -.52, 'right': .52}.get(f, 0)
        put(CT['z'] - CT['dm'] / 2 - .003, lambda c: fries(c, x, CT['z'] + {'front': .24, 'back': -.24}.get(f, 0), n=int(fries_left)))
    if own:
        put(3.71, lambda c: cchair(c, -1.75, 3.7, 'seat', 'right', gold))


def tipped(c, x, z):
    """a chair somebody knocked over, and a dropped tray"""
    X, Y = pt(x, 0, z); p = P.pz(z)
    c.save(); c.translate(X, Y); c.rotate(-pi / 2); c.translate(-X, -Y)
    P.chair(c, x, z, coral, 'right', '8d6a58')
    c.restore()
    P.hquad(c, x + .5, x + .9, z - .3, z, .01, 'e8c9a0', 2)
    for i in range(7): moval(c, x + .45 + .09 * i, .015, z - .4 + .05 * (i % 3), .03, .015, 'f2b53c', 1)


LIVE['sc_canteen'] = canteen_live


# ================================================================== CLASSROOM
KD = [(-4.35 + .66 * (i % 4) + .2 * (i // 4), 5.35 + .95 * (i // 4)) for i in range(8)]            # the others: desks pushed into the far left corner


def desk(c, x, z, w=.62, col='d9a468', book=None):
    for s in (-1, 1):
        P.leg(c, x + s * (w / 2 - .05), z + .18, .60, .035, '7c6258')
        P.leg(c, x + s * (w / 2 - .05), z - .18, .60, .04, '8d7266')
    P.quad(c, x - w / 2 + .03, x + w / 2 - .03, .42, .58, z - .2, dk(col, .22), 2)
    P.box3(c, x - w / 2, x + w / 2, z - .23, z + .23, .58, .62, col, top=lt(col, .25))
    if book:
        P.hquad(c, x - .13, x + .13, z - .1, z + .1, .625, book, 1.6); P.hquad(c, x - .11, x + .1, z - .08, z + .08, .632, white, 1)


@place('class', {'': R.Cam(415, 2.0, 1130), 'low': R.Cam(760, 1.0, 1130)},
       dict(center=(.8, 2.75), teacher=(-1.15, 3.45), right=(2.6, 3.0), left=(-2.0, 2.9), door=(3.95, 6.8), board=(2.55, 6.2), aisle=(1.9, 4.6), crowd=(-3.4, 4.6)),
       dict(ben=(.42, 4.25, 'front'), juno=(1.18, 4.25, 'front'), **{f'k{i + 1}': (x, z + .46, 'front') for i, (x, z) in enumerate(KD)}),
       dict(medium=(1440, 790, 1250), close=(1310, 690, 680), pair=(1410, 690, 800), crowd=(560, 700, 1000), desk=(1330, 850, 640),
            **{'+low': dict(medium=(1440, 790, 1250), close=(1310, 690, 680))}))
def classroom(L, o, cam):
    """Classroom from the front: his double desk in the sun, all the other desks pushed into the far corner."""
    tod, f, c = o['tod'], L.ctx['far'], L.ctx['mid']
    zw = 7.4
    P.room(L, zw, 11, 3.2, 'f8efdf', 'eddfca', ('c99463', 'e0b183'), 'wood', .6, 'f8efe0', 'panel', (3, 2), base='8d5f48', wains=(.95, 'a9bd92'))
    for i, x in enumerate((-4.0, -2.0)): window(L, x - .8, x + .8, 1.15, 2.75, zw, tod, 20 + i, far=True, curtain='e8b36a')
    for z in (5.9, 4.3, 2.9):
        poly(f, [pt(5.48, 1.0, z - .62), pt(5.48, 2.75, z - .62), pt(5.48, 2.75, z + .62), pt(5.48, 1.0, z + .62)], 'fff8dc' if tod == 'day' else 'f7a77e' if tod == 'dusk' else '3b4374', 5)
        line(f, [pt(5.47, 1, z), pt(5.47, 2.75, z)], white, 7); line(f, [pt(5.47, 1.8, z - .62), pt(5.47, 1.8, z + .62)], white, 7)
    # blackboard with the sum of the day, map of the lake, shelves
    P.quad(f, -.55, 2.5, 1.05, 2.5, zw, '8a5b3c', 3); P.quad(f, -.45, 2.4, 1.15, 2.4, zw, '47614f', 2)
    for i, (s, x, h) in enumerate((('12 - 11 = 1', .55, 2.0), ('7 + 1 = 8', .45, 1.6))): mlabel(f, s, x, h, zw, .24, 'f4f0e0')
    poly(f, [pt(1.55, 1.4, zw), pt(1.95, 2.1, zw), pt(2.25, 1.4, zw)], 'f0b4bd', 2, .8)
    P.box3(f, -.5, 2.45, zw - .1, zw, 1.0, 1.05, 'b57a48')
    for i in range(3): P.quad(f, .1 + i * .2, .22 + i * .2, 1.05, 1.08, zw - .1, (white, 'f2c35a', pink)[i], 1)
    P.clock(f, 2.85, 2.55, zw, .17, 'b5493f')
    P.door(f, 3.95, zw, .95, 2.1, 'c8705a', knob=gold)
    for i in range(3): paper(f, 2.95, 1.25 + .0 * i, zw - .01, .3, .4, 2) if i == 0 else paper(f, 4.85 + .0, .9 + i * .5, zw - .01, .32, .4, i)
    bunting(f, -5.4, 5.4, 3.0, 6.9, .2, 26)
    # globe and plant on a cabinet
    P.box3(c, 4.55, 5.3, 5.9, 6.7, 0, .9, 'b57a48')
    for i in range(2): P.quad(c, 4.6 + i * .36, 4.9 + i * .36, .1, .82, 5.9, 'd09a62', 1.8)
    mline(c, [(4.85, .9, 6.2), (4.85, 1.0, 6.2)], ink, .04); moval(c, 4.85, 1.2, 6.2, .19, .19, 'e7a7ac', 2.5); moval(c, 4.8, 1.24, 6.2, .1, .08, 'f5e7d0', 1.2)
    if tod in ('day', 'sunrise'):
        sun(c, .1, 2.6, 2.3, 3.7, a=.5); sun(c, 2.9, 4.8, 3.4, 5.0, a=.4)
    # the crowded corner
    for i, (x, z) in sorted(enumerate(KD), key=lambda q: -q[1][1]):
        cchair(c, x, z + .46, 'seat', 'front', ('7f9a6a', 'd98a4a')[i % 2])
        desk(L.front(cam.zy(z - .22)), x, z, .6, 'd9a468', ('c8503f', 'f2c35a', '9a5b86')[i % 3])
    # teacher's desk at the right front edge
    t = L.front(cam.zy(3.9)); P.table(t, 4.0, 4.25, 1.5, .7, .68, '9a6242', panel=True)
    for i in range(4): P.box3(t, 3.5 + .012 * i, 3.85 + .012 * i, 4.1, 4.4, .68 + .05 * i, .73 + .05 * i, ('c8503f', 'f2c35a', '7f9a6a', '9a5b86')[i])
    moval(t, 4.35, .75, 4.15, .065, .07, 'c8503f', 2); mline(t, [(4.35, .81, 4.15), (4.38, .87, 4.15)], '5a3a2c', .018)
    shade(L, .22, .45)
    # his double desk
    P.fshadow(c, .8, 3.95, 2, .3, 1.2)
    for x in (.42, 1.18): cchair(c, x, 4.25, 'seat', 'front', coral)
    d = L.front(cam.zy(3.72)); desk(d, .8, 3.8, 1.6, 'eab676'); mline(d, [(.8, .62, 3.57), (.8, .625, 4.03)], 'b57a48', .012)
    P.hquad(d, .2, .6, 3.66, 3.92, .625, white, 1.6)
    for i in range(4): mline(d, [(.25, .628, 3.87 - .05 * i), (.5 - .05 * (i % 2), .628, 3.87 - .05 * i)], '9a8f98', .01)
    mline(d, [(.66, .635, 3.7), (.72, .635, 3.9)], 'e0a23a', .018)
    P.backpack(c, 1.78, 4.1, 'e8b13e')
    if tod in ('day', 'sunrise'):
        for z in (4.3, 2.9): beam(L, (pt(5.4, 2.7, z), pt(5.4, 1.2, z)), (pt(.0, .8, 4.0), pt(1.9, 0, 3.4)), a=.27)


def class_live(put, cam, t, tod, v, mood='polite', crowd=True, grade=None, **_):
    """mood of the 12 others; grade='A' / 'D' = the marked paper on his desk"""
    if crowd and mood != 'none':
        for i, (x, z) in enumerate(KD):
            sitter(put, cam, i + 3, x, z + .46, mood, t)
        for i in range(5):
            x, z = -5.1 + .48 * i, 7.12
            put(z, lambda c, i=i, x=x, z=z: pupil(c, i + 12, *cam.pt(x, 0, z), cam.pz(z), mood, t))
    if grade:
        def sheet_(c):
            P.hquad(c, .2, .62, 3.64, 3.94, .63, white, 2)
            X, Y = pt(.41, .632, 3.72); p = P.pz(3.75)
            c.save(); c.translate(X, Y); c.scale(1, .62); label(c, grade, 0, 0, .27 * p, RED); c.restore()
        put(3.57, sheet_)


LIVE['sc_class'] = class_live


# ================================================================== FOOTBALL PITCH
def turf(c, cam, tod):
    y = cam.yv + 2
    top, bot = ('b9cf7e', '86ad58')
    grad(c, 0, y, 2400, 1350 - y, top, bot)
    zs = [60, 30, 20, 14, 10.5, 8, 6.2, 4.9, 3.9, 3.1, 2.4, 1.8, 1.3]
    for a, b in zip(zs[::2], zs[1::2]):
        ya, yb = cam.zy(a), cam.zy(b)
        rect(c, 0, ya, 2400, yb - ya, white if tod == 'day' else 'dfe0f0', .10)
    r = Random(5)
    for _ in range(170):
        z = r.uniform(1.7, 9) ; x = r.uniform(-8, 8); X, Y = cam.pt(x, 0, z); p = cam.pz(z)
        line(c, [(X - .03 * p, Y - .06 * p), (X, Y), (X + .035 * p, Y - .07 * p)], dk(bot, .22), 2, .5)


def town_row(c, cam, tod, z=26):
    """far side: pink lake, white houses, trees, school"""
    dark = tod in ('night', 'dusk'); r = Random(12)
    y = cam.zy(z)
    rect(c, 0, cam.yv - 26, 2400, y - cam.yv + 28, '6a4f78' if tod == 'night' else 'c98a90' if tod == 'dusk' else 'f0b4bd')
    for i in range(24): x = r.uniform(0, 2400); line(c, [(x, cam.yv - 20 + i), (x + r.uniform(30, 120), cam.yv - 20 + i)], white, 2, .4)
    x = -40
    while x < 2440:
        w, h = r.uniform(90, 140), r.uniform(78, 130)
        if 900 < x < 1330: x += 60; continue
        wall = '5c6496' if tod == 'night' else 'e7c4bb' if dark else r.choice(('fffaf2', 'f8ece4', 'fdf3ea'))
        box(c, x, y - h, w, h, wall, 2, 2.5)
        poly(c, [(x - 7, y - h), (x + w / 2, y - h * 1.45), (x + w + 7, y - h)], '41436e' if tod == 'night' else r.choice(('d98f7c', 'd3a088', 'c9827c')), 2.5)
        for k in (.16, .62): box(c, x + w * k, y - h * .78, w * .2, h * .3, 'ffd77a' if dark and r.random() < .7 else '7d97a0', 2, 2)
        box(c, x + w * .41, y - h * .42, w * .2, h * .42, DOORS[r.randrange(6)], 2, 2)
        x += w * 1.08
    for i in range(13):
        x = r.uniform(0, 2400); h = r.uniform(70, 130)
        rect(c, x - 5, y - h * .5, 10, h * .5, '6b4a3c')
        for dx, dy, q in ((-.24, .55, .3), (.24, .55, .3), (0, .8, .36)): oval(c, x + dx * h, y - dy * h, q * h, q * h * .8, ('3c5670' if tod == 'night' else '86865c' if dark else '7ea35a'), 2)


def sky(c, cam, tod):
    a, b = SKY.get(tod, SKY['day'])
    grad(c, 0, 0, 2400, cam.yv + 6, a, b); r = Random(8)
    if tod == 'night':
        for _ in range(160): oval(c, r.uniform(0, 2400), r.uniform(0, cam.yv * .8), 2, 2, white, 0, r.uniform(.3, .9), False)
    for i in range(7):
        x, y, q = r.uniform(0, 2400), r.uniform(50, cam.yv * .65), r.uniform(50, 100)
        for dx, dy, k in ((-1.1, .25, .7), (0, 0, 1), (1.05, .2, .75), (1.9, .4, .4)): oval(c, x + dx * q, y + dy * q, q * k, q * k * .62, white, 0, .17 if tod == 'night' else .55 if tod == 'dusk' else .92, False)


def net(c, x0, x1, z, h, lift=0, lx=0, col=white, step=.16, w=.014, sag=.0):
    """net in the plane z; the hem is lifted by `lift` metres at x = lx"""
    def q(x, hh): return pt(x, hh + lift * 2.718 ** (-((x - lx) / .75) ** 2) * (1 - hh / h) ** 1.2, z + sag * (1 - hh / h))
    lw = max(1.3, w * P.pz(z))
    n = int((x1 - x0) / step); m = int(h / step)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; line(c, [q(x, h * j / 10) for j in range(11)], col, lw, .8)
    for j in range(m + 1): line(c, [q(x0 + (x1 - x0) * i / 24, h * j / m) for i in range(25)], col, lw * (2.2 if j == 0 else 1), .9 if j == 0 else .8)
    return q(lx, 0)


GOAL = dict(x0=-1.3, x1=3.3, z=5.9, h=2.05)
GB = dict(x0=-2.15, x1=2.15, z=3.5, h=2.05)


@place('pitch', {'': R.Cam(440, 1.75, 1130), 'behind': R.Cam(470, 1.7, 1130), 'low': R.Cam(820, .7, 1130)},
       dict(center=(-1.9, 3.6), ben=(-1.9, 3.6), ball=(-1.2, 3.5), keeper=(2.72, 6.75), keeper_mid=(1.0, 5.7), goal=(1.0, 6.2), juno=(-3.0, 4.2), far=(-4, 11), run=(-.4, 5.4)),
       {}, dict(medium=(1250, 720, 1400), close=(610, 640, 760), keeper=(1680, 640, 820), high=(1200, 600, 2100),
                **{'+behind': dict(medium=(1200, 740, 1500), close=(1180, 640, 820), keeper=(760, 700, 1100)), '+low': dict(medium=(1250, 760, 1500))}),
       zones=[[(-9, 20), (9, 20), (9, 1.6), (-9, 1.6)]], out=True,
       stands=dict(behind=dict(center=(.55, 5.2), ben=(.55, 5.2), run=(.3, 6.6), ball=(.1, 5.0), keeper=(-1.5, 3.02), keeper_mid=(0, 3.7), goal=(0, 3.3), juno=(2.6, 5.6), far=(1.5, 11))))
def pitch(L, o, cam):
    """School football pitch by the pink lake. '' = goal in front of us, '+behind' = through the net towards him."""
    tod, f, c = o['tod'], L.ctx['far'], L.ctx['mid']
    sky(L.ctx['sky'], cam, tod); town_row(f, cam, tod); turf(c, cam, tod)
    for i in range(-16, 17):                                            # low fence and its boards
        P.quad(c, i * .9 - .04, i * .9 + .04, 0, .85, 15, 'f3e6d6', 1.5)
    for h in (.3, .72): mline(c, [(-15, h, 15), (15, h, 15)], 'f3e6d6', .07)
    for i, s in enumerate(('SALT & SONS', 'WHITEPAN FC', 'BAKERY')):
        x = -6.5 + 5.6 * i; P.quad(c, x - 1.5, x + 1.5, .1, .78, 14.9, ('d9604e', 'f2c35a', '5d8f6b')[i], 2.5); mlabel(c, s, x, .34, 14.9, .3, white)
    for x in (-10.4, 10.2):                                             # floodlights
        mline(c, [(x, 0, 15.5), (x, 5.6, 15.5)], '8b8793', .12); P.quad(c, x - .7, x + .7, 5.5, 6.1, 15.5, 'e9e4da', 2)
        if tod in ('night', 'dusk'): X, Y = pt(x, 5.8, 15.5); L.post.append(lambda _, X=X, Y=Y: halo(c, X, Y, 260, 240, 'fff0b8', .6))
    W_ = white
    if o['variant'] != 'behind':
        mline(c, [(-9, .01, 5.9), (9, .01, 5.9)], W_, .07)
        for x in (-2.6, 4.6): line(c, [pt(x, .01, 5.9), pt(x, .01, 4.2)], W_, 9)
        mline(c, [(-2.6, .01, 4.2), (4.6, .01, 4.2)], W_, .07)
        mline(c, [(-9, .01, 13.6), (9, .01, 13.6)], W_, .08)
        P.bench(c, -5.2, 7.6, 1.8, 'b57a48')
        for i in range(3): glass(c, -5.8 + i * .2, .36, 7.55, .04, .18, 'f2a03c')
        P.backpack(c, -4.0, 7.4, 'c8503f')
        for i in range(4):                                              # cones
            x, z = -4.6 + i * .8, 9.2; poly(c, [pt(x - .13, 0, z), pt(x + .13, 0, z), pt(x + .02, .34, z), pt(x - .02, .34, z)], 'f0802a', 1.8)
    else:
        for z in (6.0, 12.5): mline(c, [(-8, .01, z), (8, .01, z)], W_, .07)
        line(c, [pt(-3.4, .01, 6.0), pt(-3.4, .01, 3.5)], W_, 9); line(c, [pt(3.4, .01, 6.0), pt(3.4, .01, 3.5)], W_, 9)
        X, Y = pt(0, .01, 5.2); oval(c, X, Y, 13, 5, W_, 0)
        for i in range(3): P.ball(c, 3.6 + i * .32, 4.4 + .2 * (i % 2), .12, (white, 'f2c35a', white)[i])
    if tod in ('day', 'sunrise'): halo(L.ctx['near'], 2150, 90, 900, 640, 'fff0bf', .5)
    g = GB if o['variant'] == 'behind' else GOAL
    P.fshadow(c, (g['x0'] + g['x1']) / 2, g['z'], 5, .18, 1)


def ball(c, x, z, r=.13, roll=0., h=0.):
    X, Y = pt(x, h + r, z); R_ = r * P.pz(z); sx, sy = pt(x, 0, z)
    halo(c, sx, sy, R_ * 1.5, R_ * .4, ink, .35)
    oval(c, X, Y, R_, R_, white, 2.5)
    c.save(); c.arc(X, Y, R_ * .96, 0, tau); c.clip()
    for i in range(6):
        a = roll + i * tau / 5
        k = (0, 0) if i == 5 else (cos(a) * R_ * .85, sin(a) * R_ * .85)
        poly(c, [(X + k[0] + .3 * R_ * cos(roll + j * tau / 5), Y + k[1] + .3 * R_ * sin(roll + j * tau / 5)) for j in range(5)], ink, 0, 1, False)
    c.restore()


def posts(c, g, back=False):
    w = .1
    for x in (g['x0'], g['x1']): mline(c, [(x, 0, g['z']), (x, g['h'], g['z'])], 'b9b3ae', w * 1.25); mline(c, [(x, 0, g['z']), (x, g['h'], g['z'])], white, w)
    mline(c, [(g['x0'], g['h'], g['z']), (g['x1'], g['h'], g['z'])], 'b9b3ae', w * 1.25); mline(c, [(g['x0'], g['h'], g['z']), (g['x1'], g['h'], g['z'])], white, w)


def pitch_live(put, cam, t, tod, v, lift=0., roll=None, mood=None, flutter=1, **_):
    """lift 0..1 = the keeper lifts the net. roll 0..1 = the ball on its way into the goal. mood = pupils at the fence."""
    k = lift * 1.25 + .015 * sin(3 * t) * flutter
    if mood and v != 'behind':
        for i in range(12):
            x, z = -8.2 + .55 * i, 14.2
            put(z, lambda c, i=i, x=x: pupil(c, i, *cam.pt(x, 0, 14.2), cam.pz(14.2), mood, t))
    if v == 'behind':
        g = GB
        put(g['z'], lambda c: posts(c, g))
        put(None, lambda c: (net(c, -2.2, 2.2, 2.75, 2.1, k, -1.1, w=.016, step=.19, sag=-.25), line(c, [pt(-2.15, 2.05, 3.5), pt(-2.2, 2.1, 2.75)], white, 16), line(c, [pt(2.15, 2.05, 3.5), pt(2.2, 2.1, 2.75)], white, 16)), cam.zy(2.5))
        if roll is not None:
            z, x = 5.0 - 3.0 * roll, -.1 - 1.0 * min(1, roll * 1.25)
            put(z, lambda c: ball(c, x, z, .12, -9 * roll))
        return
    g = GOAL; zb = g['z'] + 1.0
    def back(c):
        for x in (g['x0'], g['x1']):
            for j in range(8):
                a = j / 7; line(c, [pt(x, g['h'] * (1 - a), g['z'] + .5 * 0), pt(x, g['h'] * .75 * (1 - a), zb)], white, 2, .55)
                line(c, [pt(x, g['h'] * (1 - .25 * a), g['z'] + a), pt(x, 0, g['z'] + a)], white, 2, .55)
        net(c, g['x0'], g['x1'], zb, g['h'] * .8, k, 2.25)
        for j in range(5): a = j / 4; mline(c, [(g['x0'], g['h'] * (1 - .2 * a), g['z'] + a), (g['x1'], g['h'] * (1 - .2 * a), g['z'] + a)], white, .012, .7)
    put(zb, back); put(g['z'] + .01, lambda c: posts(c, g))
    if roll is not None:
        z, x = 3.5 + 4.2 * roll, -1.2 + 3.4 * roll
        put(z, lambda c: ball(c, x, z, .12, 12 * roll))


LIVE['sc_pitch'] = pitch_live


def net_hand(stage, lift=1.):
    """picture point of the lifted hem: the keeper's hand belongs here"""
    cam = cam_of(stage)
    with cam.on():
        return pt(-1.1, lift * 1.25, 3.0 - .25) if 'behind' in stage else pt(2.25, lift * 1.25, GOAL['z'] + 1.0)


# ================================================================== BUS
BZ = (2.75, 3.6, 4.45, 5.3, 6.15)                                     # five rows of 4 = the 20 seats
BX = (-.98, -.53, .53, .98)
BUSW, BUSH, BLAST = 1.32, 2.25, 7.05


def bus_seat(c, x0, x1, z, col, back=True, cushion=True):
    if back:
        P.box3(c, x0, x1, z + .22, z + .34, .30, 1.06, dk(col, .12), top=col)
        for i in range(2):
            a = x0 + (x1 - x0) * (i + .06) / 2; b = x0 + (x1 - x0) * (i + .94) / 2
            P.quad(c, a, b, .36, 1.0, z + .215, col, 2.5); P.quad(c, a + .06, b - .06, .78, .94, z + .21, lt(col, .25), 1.5)
        mline(c, [(x0 + .05, 1.1, z + .28), (x1 - .05, 1.1, z + .28)], gold, .035)
    if cushion:
        for x in (x0 + .06, x1 - .06): P.leg(c, x, z, .22, .05, '6e6472')
        P.box3(c, x0, x1, z - .22, z + .22, .20, .30, dk(col, .1), top=lt(col, .12))


@place('bus', {'': R.Cam(400, 1.86, 1010), 'driver': R.Cam(470, 1.5, 1130)},
       dict(center=(0, 2.35), aisle=(0, 2.9), mid=(0, 4.4), back=(0, 6.0), driver_talk=(.9, 2.35), entry=(1.25, 2.45)),
       dict(**{f'r{r + 1}{k}': (x, z, 'front', .30) for r, z in enumerate(BZ) for k, x in zip('abcd', BX)},
            **{f'last{i + 1}': (-1.02 + .41 * i, BLAST, 'front', .30) for i in range(6)}, driver=(-.55, 3.05, 'right', .46)),
       dict(medium=(1200, 720, 1300), close=(1010, 690, 700), last=(1200, 560, 560), ben=(960, 740, 860),
            **{'+driver': dict(medium=(1160, 700, 1500), close=(1010, 600, 720), pair=(1260, 640, 1150))}),
       zones=[[(-1.3, 8), (1.6, 8), (1.6, 1.5), (-1.3, 1.5)]])
def bus(L, o, cam):
    """Inside the school bus. '' = from the front to the last row (20 seats in rows r1..r5), '+driver' = the driver's place."""
    tod, f, c, sk = o['tod'], L.ctx['far'], L.ctx['mid'], L.ctx['sky']
    if o['variant'] == 'driver': return bus_front(L, o, cam)
    zb = 7.9
    rect(sk, 0, 0, 2400, 1350, 'f3e2c4')
    col, rim = 'f0c25a', 'd8a13e'
    # roof with round corner, rails, lamps
    for s in (-1, 1): poly(f, [pt(s * BUSW, 1.9, .9), pt(s * .95, BUSH, .9), pt(s * .95, BUSH, zb), pt(s * BUSW, 1.9, zb)], 'ead6b4', 2.5)
    poly(f, [pt(-.95, BUSH, .9), pt(.95, BUSH, .9), pt(.95, BUSH, zb), pt(-.95, BUSH, zb)], 'f9eed7', 2.5)
    for i in range(8):
        z = 1.5 + i * .85; line(f, [pt(-BUSW, 1.9, z), pt(-.95, BUSH, z), pt(.95, BUSH, z), pt(BUSW, 1.9, z)], 'cdb48c', 3)
        if i % 2: P.hquad(f, -.2, .2, z + .2, z + .62, BUSH - .005, 'fffdf0', 2)
    # back wall with the rear window
    P.quad(f, -BUSW, BUSW, 0, 1.92, zb, col, 3); poly(f, [pt(-BUSW, 1.9, zb), pt(-.95, BUSH, zb), pt(.95, BUSH, zb), pt(BUSW, 1.9, zb)], col, 2)
    window(L, -.95, .95, 1.1, 1.85, zb, tod, 31, frame='fff4dc', far=True)
    # floor and side walls (the glass is live: the town drives past)
    poly(c, [pt(-BUSW, 0, .8), pt(BUSW, 0, .8), pt(BUSW, 0, zb), pt(-BUSW, 0, zb)], '8d7f86', 0, 1, False)
    poly(c, [pt(-.28, .004, .8), pt(.28, .004, .8), pt(.28, .004, zb), pt(-.28, .004, zb)], 'b8a59c', 2)
    for i in range(16): z = 1 + i * .43; line(c, [pt(-.26, .006, z), pt(.26, .006, z)], '9a8883', 3)
    for s in (-1, 1):
        x = s * BUSW
        poly(c, [pt(x, 0, .8), pt(x, .95, .8), pt(x, .95, zb), pt(x, 0, zb)], col, 2.5)
        poly(c, [pt(x, 1.78, .8), pt(x, 1.92, .8), pt(x, 1.92, zb), pt(x, 1.78, zb)], col, 2.5)
        for i in range(6):
            z = 1.55 + i * 1.17; poly(c, [pt(x, .95, z - .08), pt(x, 1.78, z - .08), pt(x, 1.78, z + .08), pt(x, .95, z + .08)], rim, 2.5)
        line(c, [pt(x, .95, .8), pt(x, .95, zb)], 'fff4dc', 10); line(c, [pt(s * 1.3, .45, .8), pt(s * 1.3, .45, zb)], rim, 7)
        for i in range(9): z = 1.3 + i * .78; line(c, [pt(x, .06, z), pt(x, .9, z)], rim, 3)
        for z in (1.9, 3.5, 5.1): [line(c, [pt(x, .16 + .05 * k, z), pt(x, .16 + .05 * k, z + .6)], '8a6a3a', 4) for k in range(4)]
        for i, z in enumerate((1.6, 2.5, 3.4, 4.3, 5.2, 6.1)):          # little adverts on the roof curve
            q = [pt(s * (BUSW - .37 * u), 1.9 + .35 * u, zz) for u, zz in ((.18, z), (.82, z), (.82, z + .6), (.18, z + .6))]; poly(f, q, (cream, 'f2c9bd', 'dfe6c8')[i % 3], 2.5)
            X = [sum(k[j] for k in q) / 4 for j in (0, 1)]; oval(f, X[0], X[1], .07 * P.pz(z), .06 * P.pz(z), DOORS[i], 2)
        mx = s * 1.12                                                    # luggage net under the roof
        poly(c, [pt(mx, 1.9, 1.2), pt(x, 1.93, 1.2), pt(x, 1.93, zb - .2), pt(mx, 1.9, zb - .2)], 'b57a48', 2)
        for i, z in enumerate((2.3, 3.7, 4.9, 6.2)):
            if (i + (s > 0)) % 2: P.box3(c, min(mx, x) + .01, max(mx, x) - .01, z, z + .4, 1.93, 2.06, ('c8503f', '7f9a6a', '9a5b86', 'e0a23a')[i])
    bus_seat(c, -1.24, 1.24, BLAST, 'b5563f')
    for i, z in reversed(list(enumerate(BZ))):
        m = L.front(cam.zy(z + .30))
        for a, b in ((-1.24, -.3), (.3, 1.24)): bus_seat(m, a, b, z, ('c8654a', 'bf5a44')[i % 2])
    for s, z in ((1, 3.3), (-1, 4.9), (1, 6.5)):                      # poles
        q = L.front(cam.zy(z)); mline(q, [(s * .29, 0, z), (s * .29, BUSH, z)], 'b88420', .045); mline(q, [(s * .285, 0, z), (s * .285, BUSH, z)], gold, .03)
    if tod in ('day', 'sunrise'):
        for z in (2.2, 3.4, 4.6): beam(L, (pt(1.3, 1.75, z), pt(1.3, 1.0, z + .6)), (pt(-.8, .5, z), pt(-.2, 0, z + .5)), a=.13)


def bus_side(c, t, go, tod, zb=7.9):
    """town behind the side windows, moving towards the rear window"""
    dark = tod in ('night', 'dusk')
    for s in (-1, 1):
        x = s * BUSW
        c.save()
        for i in range(-1, 6):
            z0, z1 = max(.8, 1.63 + i * 1.17), min(zb, 2.64 + i * 1.17)
            q = [pt(x, .97, z0), pt(x, 1.77, z0), pt(x, 1.77, z1), pt(x, .97, z1)]
            c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path()
        c.clip()
        grad(c, 0, 0, 2400, 700, *SKY.get(tod, SKY['day']))
        X = s * 4.6
        poly(c, [pt(X * 1.6, 0, .9), pt(X * 1.6, 1.0, .9), pt(X * 1.6, 1.0, 60), pt(X * 1.6, 0, 60)], '7c5a84' if tod == 'night' else 'f0b4bd', 0, 1, False)
        off = (t * go) % 11.2
        for j in reversed(range(9)):
            z = 1.0 + (j * 2.8 - 0 + off) % 25.2; r = Random(j + (s > 0) * 9)
            w, h = 2.3, r.uniform(1.7, 2.6)
            wall = '59608f' if tod == 'night' else 'e7c4bb' if dark else ('fffaf2', 'f8ece4')[j % 2]
            P.sidequad(c, X, z, z + w, 0, h, wall, 2); poly(c, [pt(X, h, z - .1), pt(X * 1.05, h + .8, z + w / 2), pt(X, h, z + w + .1)], ('d98f7c', 'c9827c', 'd3a088')[j % 3], 2)
            P.sidequad(c, X, z + .3, z + .8, 1.1, 1.7, 'ffd77a' if dark else '7d97a0', 2); P.sidequad(c, X, z + 1.3, z + 1.8, 0, 1.5, DOORS[j % 6], 2)
        for z in (1.2, 3.0): shaft(c, (pt(x, 1.77, z), pt(x, 1.77, z + .3)), (pt(x, .97, z + .3), pt(x, .97, z + .6)), white, .25)
        c.restore()


def handle(c, x, z, a):
    X, Y = pt(x, 2.05, z); p = P.pz(z)
    c.save(); c.translate(X, Y); c.rotate(a); line(c, [(0, 0), (0, .17 * p)], '6e5146', .025 * p)
    c.arc(0, .235 * p, .06 * p, 0, tau); c.set_source_rgb(*K.C('fff1d8')); c.set_line_width(.028 * p); c.stroke(); c.restore()


def hum(t, a=1.):
    """(dx, dy) in px: the whole bus hums. Add it to the camera or translate the picture."""
    return a * (2.2 * sin(t * 71) + 1.1 * sin(t * 113)), a * (3.0 * sin(t * 83 + 1) + 1.3 * sin(t * 131))


def bus_live(put, cam, t, tod, v, go=3.2, humming=0., full=False, mood='polite', crowd=True, free=(), shake=0., **_):
    """go = speed (m/s, 0 = stands), humming 0..1 handles and seats tremble, full = every seat taken (c08), else all in the last row"""
    if v == 'driver': return front_live(put, cam, t, tod, go, humming or shake, **_)
    put(50, lambda c: bus_side(c, t, go, tod))
    for s in (-1, 1):
        for i in range(6):
            z = 2.1 + i * .95
            put(z, lambda c, s=s, z=z, i=i: handle(c, s * .42, z, .10 * sin(2.3 * t + i) * (go > 0) + humming * .22 * sin(61 * t + i * 2)))
    if not crowd or mood == 'none': return
    if full:
        n = 0
        for r, z in enumerate(BZ):
            for k, x in zip('abcd', BX):
                if f'r{r + 1}{k}' in free: n += 1; continue
                i = n; n += 1
                sitter(put, cam, i, x, z, 'normal', t, seat_h=.30)
        for i in range(4): sitter(put, cam, 20 + i, -.9 + .6 * i, BLAST, 'laugh', t)
        return
    for i in range(6): sitter(put, cam, i, -1.02 + .41 * i, BLAST, mood, t, -1 if i > 2 else 1)
    for i in range(9):
        x = -1.14 + .285 * i; z = BLAST + .45
        put(BLAST + .36, lambda c, i=i, x=x: pupil(c, 6 + i, cam.pt(x, 0, 7.5)[0], cam.pt(0, .22, 7.5)[1], cam.pz(7.5), mood, t, -1 if i > 4 else 1))
    for i, (x, z) in enumerate(((-.14, 6.75), (.15, 6.72))):
        put(z, lambda c, i=i, x=x, z=z: pupil(c, 15 + i, *cam.pt(x, 0, z), cam.pz(z), mood, t, 1 - 2 * i))


LIVE['sc_bus'] = bus_live


def bus_front(L, o, cam):
    """driver's place from the side: he faces right, the steps and the door are in front of us at the right"""
    tod, f, c = o['tod'], L.ctx['far'], L.ctx['mid']
    zw = 4.0
    rect(L.ctx['sky'], 0, 0, 2400, 1350, 'f9eed7')
    for i in range(5): line(L.ctx['sky'], [pt(-4 + i * 2, 2.35, zw), pt(-4 + i * 2, 2.35, .8)], 'd9c39c', 4)
    P.quad(f, -6, 2.05, 0, 2.35, zw, 'f0c25a', 3)
    for h in (.32, .88): mline(f, [(-6, h, zw), (2.05, h, zw)], 'd8a13e', .05)
    # windscreen side, dashboard nose
    poly(f, [pt(2.05, 0, zw), pt(2.05, 2.35, zw), pt(3.1, 2.35, 1.5), pt(3.1, 0, 1.5)], 'e7b64e', 3)
    for i, x in enumerate((-3.6, -2.0)): window(L, x - .66, x + .66, 1.0, 1.95, zw, tod, 41 + i, frame='fff4dc', far=True)
    window(L, -.95, .62, 1.0, 1.95, zw, tod, 44, frame='fff4dc', far=True)
    c.save(); poly(c, [pt(-7, 0, zw), pt(2.05, 0, zw), pt(3.1, 0, 1.5), pt(3.4, 0, 1.0), pt(-7, 0, 1.0)], '8d7f86', 0, 1, False); c.restore()
    for i in range(6): mline(c, [(-5, .004, 1.6 + i * .42), (2.3, .004, 1.6 + i * .42)], '7b6d75', .014)
    poly(c, [pt(.35, .01, 2.2), pt(2.6, .01, 2.2), pt(2.8, .01, 1.4), pt(.2, .01, 1.4)], 'e0a23a', 3)
    # dashboard
    P.box3(c, 1.0, 2.3, 2.75, 3.7, 0, .84, '6e5a5e', top='8d757a')
    for i in range(3):
        moval(c, 1.25 + i * .24, .68, 2.74, .085, .085, 'fff1d8', 2); mline(c, [(1.25 + i * .24, .68, 2.73), (1.29 + i * .24, .735, 2.73)], RED, .012)
    for i in range(5): moval(c, 1.16 + i * .13, .5, 2.74, .028, .028, (RED, gold, '7f9a6a', gold, cream)[i], 1.2)
    P.box3(c, 1.95, 2.2, 2.9, 3.15, .84, 1.05, 'c8503f'); mlabel(c, 'TICKETS', 2.07, .92, 2.9, .055, cream)
    moval(c, 1.55, .95, 3.0, .05, .11, '7f9a6a', 1.5); moval(c, 1.55, 1.08, 3.0, .07, .06, 'e88f9b', 1.5)        # a little flower in a pot
    # mirror, sun blind, notice
    mline(f, [(1.2, 2.35, 3.3), (1.2, 2.05, 3.3)], ink, .025); P.quad(f, .95, 1.5, 1.86, 2.07, 3.3, '4a4250', 3); P.quad(f, .98, 1.47, 1.89, 2.04, 3.29, 'cfe3dd', 1.5)
    paper(f, 1.35, 1.25, zw - .01, .34, .42, 1); P.quad(f, 1.68, 1.96, 1.3, 1.62, zw - .01, 'd9604e', 2); mlabel(f, '12', 1.82, 1.38, zw - .01, .2, white)
    # driver's seat
    P.box3(c, -.75, -.38, 2.95, 3.2, 0, .3, '5c5060'); P.box3(c, -.84, -.27, 2.82, 3.28, .34, .46, 'a84d3b', top='c8654a')
    poly(c, [pt(-.98, .44, 3.05), pt(-.80, .44, 3.05), pt(-.90, 1.32, 3.05), pt(-1.06, 1.30, 3.05)], 'c8654a', 3)
    # seat row behind him
    for x in (-2.3, -3.5):
        P.box3(c, x - .3, x + .25, 2.9, 3.3, .2, .32, 'a84d3b', top='c8654a'); poly(c, [pt(x - .42, .3, 3.0), pt(x - .25, .3, 3.0), pt(x - .31, 1.05, 3.0), pt(x - .45, 1.05, 3.0)], 'c8654a', 3)
        mline(c, [(x - .44, 1.1, 3.0), (x - .28, 1.1, 3.0)], gold, .04)
    q = L.front(cam.zy(2.2)); mline(q, [(-1.35, 0, 2.2), (-1.35, 2.4, 2.2)], 'b88420', .05); mline(q, [(-1.345, 0, 2.2), (-1.345, 2.4, 2.2)], gold, .034)
    if tod in ('day', 'sunrise'): beam(L, (pt(2.9, 2.3, 1.8), pt(2.9, 1.0, 1.8)), (pt(-.9, .6, 3), pt(-.2, 0, 2.5)), a=.4)


WHEEL = (.10, .80, 3.0)                                               # centre of the steering wheel (x, h, z)


def front_live(put, cam, t, tod, go, humming, wheel=0., **_):
    j = humming * .012 * sin(70 * t)
    def steer(c):
        x, h, z = WHEEL; X, Y = pt(x + j, h, z); p = P.pz(z)
        line(c, [pt(.95, .55, z), (X, Y)], '5c5060', .05 * p)
        c.save(); c.translate(X, Y); c.rotate(-.42); c.scale(.38, 1); c.rotate(wheel)
        for w, col in ((.06, '33293c'), (.035, '6e5a5e')):
            c.arc(0, 0, .30 * p, 0, tau); c.set_source_rgb(*K.C(col)); c.set_line_width(w * p); c.stroke()
        for a in (0, tau / 3, 2 * tau / 3): line(c, [(0, 0), (.29 * p * cos(a), .29 * p * sin(a))], '4a4250', .04 * p)
        oval(c, 0, 0, .06 * p, .06 * p, gold, 2); c.restore()
    put(2.99, steer)
    for i in range(3): put(2.4, lambda c, i=i: handle(c, -2.6 + i * .55, 2.4, .08 * sin(2.3 * t + i) * (go > 0) + humming * .24 * sin(61 * t + i)))


def wheel_hands(stage='sc_bus+driver'):
    """picture points for the driver's two hands on the wheel"""
    with cam_of(stage).on():
        x, h, z = WHEEL
        return pt(x - .07, h + .22, z), pt(x + .03, h - .2, z)


# ================================================================== BARBER
def barber_chair(c, x, z, part, turn=0., h=.50):
    """turning chair at (x, z); turn in radians: 0 = looks at us, pi/2 = to the right, pi = to the mirror. part 'under' | 'over' the sitter"""
    X, Y = pt(x, 0, z); p = P.pz(z); ct, st = cos(turn), sin(turn)
    def q(a, b, hh):                                             # a = to his left side, b = to the front of the chair
        return pt(x + a * ct + b * st, hh, z + a * st * .9 - b * ct * .9)
    def slab(a0, a1, b0, b1, h0, h1, col):
        bot, top = [q(a, b, h0) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))], [q(a, b, h1) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))]
        sides = sorted(range(4), key=lambda i: min(bot[i][1], bot[(i + 1) % 4][1]))
        for i in sides: poly(c, [bot[i], bot[(i + 1) % 4], top[(i + 1) % 4], top[i]], dk(col, .10 + .08 * (i % 2)), 2.5)
        poly(c, top, lt(col, .12), 2.5)
    red = 'b8433c'
    back_over = ct < -.05                                         # the back rest is between him and us
    def rest():
        slab(-.27, .27, -.30, -.20, h + .05, h + .62, red); slab(-.12, .12, -.29, -.21, h + .66, h + .82, red)
        if back_over:
            for i in (-1, 0, 1): line(c, [q(i * .15, -.30, h + .14), q(i * .15, -.30, h + .56)], dk(red, .25), 3)
    if part == 'under':
        P.fshadow(c, x, z, .9, .34, .9)
        oval(c, X, Y - .03 * p, .30 * p, .075 * p, 'b9b2b6', 2.5); oval(c, X, Y - .055 * p, .26 * p, .06 * p, 'e6e1e0', 1.5)
        box(c, X - .05 * p, Y - (h - .1) * p, .1 * p, (h - .15) * p, 'd5cfd0', 3, 2.5); line(c, [(X - .02 * p, Y - (h - .14) * p), (X - .02 * p, Y - .1 * p)], white, .018 * p)
        slab(-.17, .17, .30, .46, .12, .17, '9d969c')
        line(c, [q(-.1, .2, h - .1), q(-.1, .38, .17)], '9d969c', .03 * p); line(c, [q(.1, .2, h - .1), q(.1, .38, .17)], '9d969c', .03 * p)
        if not back_over: rest()
        slab(-.28, .28, -.24, .24, h - .11, h, red)
        for s in sorted((-1, 1), key=lambda s: q(s, 0, 0)[1])[:1]: arm(c, q, s, h)
    else:
        for s in sorted((-1, 1), key=lambda s: q(s, 0, 0)[1])[1:]:
            if abs(st) > .35: arm(c, q, s, h)
        if back_over: rest()


def arm(c, q, s, h):
    for b in (-.16, .16): line(c, [q(s * .31, b, h - .04), q(s * .31, b, h + .20)], 'b9b2b6', 7)
    line(c, [q(s * .31, -.22, h + .22), q(s * .31, .22, h + .22)], ink, 23); line(c, [q(s * .31, -.22, h + .22), q(s * .31, .22, h + .22)], '5a3a3c', 17)


def chair_view(turn):
    """(move, d, view) that fits a sitter to the turned chair: front, side or from the back"""
    a = turn % tau
    if a < .6 or a > tau - .6: return 'sofa', 1, 'front'
    if abs(a - pi) < .6: return 'sofa', 1, 'back'
    return 'sit', 1 if a < pi else -1, 'front'


@place('barber', {'': R.Cam(420, 1.85, 1130)},
       dict(center=(.75, 3.1), barber=(-1.05, 3.45), barber_r=(1.0, 3.45), door=(3.35, 5.4), wait=(2.3, 3.4), looker1=(-2.2, 3.2), looker2=(1.9, 3.3), looker3=(2.75, 3.2)),
       dict(chair=(0, 3.55, 'front', .50), wait1=(-3.05, 4.9, 'front', .32), wait2=(-2.4, 4.9, 'front', .32)),
       dict(medium=(1200, 720, 1300), close=(1200, 620, 700), door=(1880, 620, 1050), hair=(1200, 480, 560)))
def barber(L, o, cam):
    """Barber shop: turning chair in the middle, mirrors, bottles, the door that bangs."""
    tod, f, c = o['tod'], L.ctx['far'], L.ctx['mid']
    zw = 5.9
    P.room(L, zw, 9.2, 3.0, 'f6e6cf', 'e8d2b8', ('f4ead9', 'e2c9b4'), 'stone', .55, 'f6ead9', None, base='7c4a3e', wains=(1.0, '5d8f6b'))
    for i in range(-9, 9):                                              # chequered floor
        for j in range(8):
            if (i + j) % 2: P.hquad(c, i * .55, (i + 1) * .55, max(1.1, 5.9 - (j + 1) * .55), 5.9 - j * .55, .002, 'c9665a', 0, .62, False)
    for i in range(-16, 17): mline(f, [(i * .28, .14, zw), (i * .28, .98, zw)], '4b7a59', .012)
    # mirror wall
    P.quad(f, -3.0, 2.2, 1.0, 1.1, zw - .02, 'f7ead2', 2)
    for i, x in enumerate((-1.95, -.4, 1.15)):
        P.quad(f, x - .66, x + .66, 1.2, 2.5, zw, 'b5713f', 3); P.quad(f, x - .58, x + .58, 1.28, 2.42, zw, 'd5e4dc' if tod == 'day' else 'b9a8b4', 2)
        poly(f, [pt(x - .5, 1.28, zw), pt(x - .1, 2.42, zw), pt(x + .15, 2.42, zw), pt(x - .25, 1.28, zw)], white, 0, .42, False)
        P.quad(f, x - .58, x + .58, 1.28, 1.52, zw, 'bfcfc0', 0, .8, False)
        f.save(); a, b, d, e = *pt(x - .58, 2.42, zw), *pt(x + .58, 1.28, zw); f.rectangle(a, b, d - a, e - b); f.clip()          # the room in the mirror
        P.quad(f, x - .58, x + .58, 1.28, 1.62, zw, '9db79a', 0, .8, False); P.quad(f, x - .3, x + .2, 1.5, 2.25, zw, 'eef3e2', 2, .8); P.quad(f, x - .07, x - .03, 1.5, 2.25, zw, 'c9d2c0', 0, 1, False)
        for k in range(4): P.quad(f, x - .5 + .29 * k, x - .41 + .29 * k, 1.28, 1.4 + .05 * (k * 3 % 4), zw, ('d99a90', 'e8cf9a', 'b9cba8', 'c9a8bd')[k], 1, .8)
        poly(f, [pt(x - .5, 1.28, zw), pt(x - .1, 2.42, zw), pt(x + .05, 2.42, zw), pt(x - .35, 1.28, zw)], white, 0, .4, False); f.restore()
        for k in range(5): X, Y = pt(x - .5 + .25 * k, 2.6, zw - .02); oval(f, X, Y, 12, 12, 'fff3c0', 2); halo(f, X, Y, 46, 46, 'ffe2a0', .5)
    P.box3(c, -2.75, 1.95, 5.35, 5.85, .74, .84, 'b5713f', top='dca46a')
    for x in (-2.6, -1.1, .4, 1.7): P.box3(c, x, x + .12, 5.45, 5.8, 0, .74, '8d5433')
    r = Random(4); x = -2.6
    while x < 1.85:
        k = r.choice(('bottle', 'bottle', 'jar', 'spray', 'towel')); col = r.choice(('c8503f', 'e0a23a', '7f9a6a', '9a5b86', 'f0c9a8'))
        if k == 'bottle': glass(c, x, .84, 5.5, .045, r.uniform(.17, .27), col); glass(c, x, 1.0, 5.5, .018, .15, cream)
        elif k == 'jar': glass(c, x, .84, 5.5, .07, .16, 'dfeae4'); [mline(c, [(x - .03 + .03 * i, .9, 5.5), (x - .04 + .04 * i, 1.1, 5.5)], ('5a3a2c', gold, 'c8503f')[i], .014) for i in range(3)]
        elif k == 'spray': glass(c, x, .84, 5.5, .05, .2, col); P.quad(c, x - .07, x + .02, 1.04, 1.08, 5.5, ink, 1)
        else: P.box3(c, x - .13, x + .13, 5.45, 5.7, .84, .9, white); P.box3(c, x - .12, x + .12, 5.45, 5.7, .9, .96, 'f2c9bd')
        x += r.uniform(.24, .42)
    # door with a round-cornered glass and the shop window
    P.quad(f, 2.85, 3.95, 0, 2.28, zw, '8a4b43', 3)
    window(L, 2.98, 3.82, .12, 2.14, zw, tod, 51, frame='8a4b43', nx=1)                # what is seen through the open door (the leaf is live)
    for i in range(16):                                                  # barber pole on the side wall, red and white
        h0 = 1.2 + i * .07; P.sidequad(f, 4.45, 4.55, 4.75, h0, h0 + .07, (RED, white)[i % 2], 1)
    for h in (1.12, 2.32): P.sidequad(f, 4.44, 4.5, 4.8, h, h + .1, gold, 2)
    q = [pt(4.58, 1.0, 2.2), pt(4.58, 2.4, 2.2), pt(4.58, 2.4, 3.9), pt(4.58, 1.0, 3.9)]
    poly(f, q, 'fff8dc' if tod == 'day' else 'f7a77e' if tod == 'dusk' else '3b4374', 6)
    line(f, [pt(4.57, 1.0, 3.05), pt(4.57, 2.4, 3.05)], white, 8)
    # waiting chairs, magazines, hat stand, radio, clock, prices
    for x in (-3.05, -2.4): P.box3(c, x - .3, x + .3, 4.98, 5.1, .3, .95, 'd98a4a'); P.box3(c, x - .3, x + .3, 4.68, 5.1, .22, .32, 'c87a3e', top='e3a060'); [P.leg(c, x + s * .24, 4.72, .22, .05, '7a5040') for s in (-1, 1)]
    P.table(c, -3.75, 4.8, .5, .5, .45, 'b5713f'); [P.box3(c, -3.92 + .02 * i, -3.6 + .02 * i, 4.7, 4.95, .45 + .03 * i, .48 + .03 * i, ('c8503f', gold, '9a5b86')[i]) for i in range(3)]
    mline(c, [(-4.15, 0, 5.5), (-4.15, 1.9, 5.5)], '7a4a34', .06); [mline(c, [(-4.15, 1.75, 5.5), (-4.15 + s * .22, 1.9, 5.5)], '7a4a34', .04) for s in (-1, 1)]; moval(c, -3.95, 1.93, 5.45, .2, .05, '5b4a44', 2); moval(c, -3.95, 1.98, 5.45, .11, .1, '5b4a44', 2)
    P.clock(f, 2.5, 2.55, zw, .17, 'b5493f')
    P.quad(f, -4.0, -3.05, 1.35, 2.3, zw, '4f6a55', 3); mlabel(f, 'HAIRCUT 4', -3.52, 1.95, zw, .17, cream); mlabel(f, 'SHAVE 3', -3.52, 1.62, zw, .17, cream)
    P.bigplant(c, 2.5, 5.3, 1.15, 2, 'c8705a', ('5f9356', '7bb063', '4a7d49'))
    # trolley with tools
    t = L.front(cam.zy(3.95)); P.fshadow(t, -1.75, 4.1, .7, .25)
    for h in (.28, .78): P.box3(t, -2.0, -1.5, 3.95, 4.3, h, h + .05, 'd5cfd0', top='f2eeea')
    for s in (-1.97, -1.53): mline(t, [(s, .05, 3.97), (s, .95, 3.97)], 'b9b2b6', .03); moval(t, s, .04, 3.97, .035, .035, ink, 1)
    for i in range(3): P.box3(t, -1.95 + .0 * i, -1.55, 4.0, 4.25, .33 + .05 * i, .37 + .05 * i, (white, 'f2c9bd', white)[i])
    mline(t, [(-1.9, .84, 4.1), (-1.72, .86, 4.1)], ink, .03); mline(t, [(-1.72, .84, 4.05), (-1.58, .9, 4.05)], 'b9b2b6', .02); glass(t, -1.62, .83, 4.15, .04, .18, 'e0a23a')
    for i in range(46):                                                  # cut hair on the floor
        a, q = r.uniform(0, tau), r.uniform(.25, .95); x, z = .9 * q * cos(a), 3.45 + .6 * q * sin(a); X, Y = pt(x, .004, z); w = .05 * P.pz(z)
        line(c, [(X, Y), (X + w * cos(a * 3), Y + .3 * w * sin(a * 3))], r.choice(('4a2c20', '4a2c20', '8a5a34')), 4, .8)
    for x in (-1.9, 1.4): lamp(L, x, 2.45, 4.4, 3.0, '5d8f6b', True, .26, .5 if tod == 'day' else 1.)
    if tod in ('day', 'sunrise'):
        sun(c, .9, 3.4, 2.3, 3.7, a=.42); beam(L, (pt(4.5, 2.4, 3), pt(4.5, 1.0, 3)), (pt(.2, .5, 3.4), pt(1.3, 0, 2.8)), a=.3)


def barber_live(put, cam, t, tod, v, turn=0., door=0., hair=None, chair=True, seconds=None, **_):
    """turn = angle of the chair (see chair_view), door 0..1, hair 0..1 = flying hair of one fast cut, seconds = stop-watch text"""
    if chair:
        put(3.58, lambda c: barber_chair(c, 0, 3.55, 'under', turn)); put(3.53, lambda c: barber_chair(c, 0, 3.55, 'over', turn))
    def leaf(c):
        a = max(0, min(1, door)) * 1.3; w = 1.0
        q = lambda u, h: pt(3.9 - w * u * cos(a), h, zw_ - w * u * sin(a))
        zw_ = 5.88
        poly(c, [q(0, 0), q(1, 0), q(1, 2.2), q(0, 2.2)], 'c8503f', 3)
        poly(c, [q(.16, .95), q(.84, .95), q(.84, 2.02), q(.16, 2.02)], 'e9f0e2' if tod == 'day' else 'f2c08a', 2.5)
        poly(c, [q(.16, .16), q(.84, .16), q(.84, .78), q(.16, .78)], 'a84034', 2)
        X, Y = q(.9, 1.0); oval(c, X, Y, 9, 9, gold, 2)
        X, Y = q(.5, 1.45); k = .85 * P.pz(5.9); c.save(); c.translate(X, Y); c.transform(cairo.Matrix(max(.1, cos(a)), 0, 0, 1, 0, 0)); box(c, -.22 * k, -.1 * k, .44 * k, .2 * k, cream, 4, 2); label(c, 'OPEN', 0, .05 * k, .14 * k, 'a84034'); c.restore()
    put(5.8, leaf)
    if hair is not None and 0 < hair < 1:
        def fly(c):
            r = Random(9)
            for i in range(44):
                a = r.uniform(-pi, 0); v_ = r.uniform(.5, 1.5); u = hair * 1.1
                x = .25 * cos(a) + v_ * cos(a) * u; h = 1.55 - .2 * sin(a) - v_ * sin(a) * u - 2.4 * u * u
                if h > .02: X, Y = pt(x, h, 3.3); b = a + 9 * u * (i % 2 * 2 - 1); line(c, [(X, Y), (X + 20 * cos(b), Y + 20 * sin(b))], ('4a2c20', '5d3826')[i % 2], 6)
        put(3.2, fly)
    if seconds:
        def watch(c):
            X, Y = pt(1.95, 1.62, 3.3); oval(c, X, Y, 78, 78, gold, 5); oval(c, X, Y, 62, 62, white, 3); box(c, X - 11, Y - 100, 22, 24, gold, 4, 3); label(c, str(seconds), X, Y + 22, 62, ink)
        put(3.1, watch)


LIVE['sc_barber'] = barber_live


# ================================================================== FISH HALL
def fish(c, x, y, L_, col='f0a08a', rot=0., wave=0., d=1, face=False):
    """one fish, length L_ px, centre (x, y). wave moves tail and fin; face = big friendly eye"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(L_ * d, L_)
    lw = .012
    c.save(); c.translate(-.34, 0); c.rotate(.35 * sin(wave)); poly(c, [(0, 0), (-.18, -.15), (-.13, 0), (-.18, .15)], dk(col, .16), lw); c.restore()
    poly(c, [(-.1, -.13), (.06, -.25), (.16, -.12)], dk(col, .16), lw)
    c.move_to(-.38, 0); c.curve_to(-.2, -.2, .3, -.24, .46, -.01); c.curve_to(.3, .2, -.2, .18, -.38, 0); K.I.fill_line(c, K.C(col), lw)
    c.save(); c.move_to(-.38, 0); c.curve_to(-.2, -.2, .3, -.24, .46, -.01); c.curve_to(.3, .2, -.2, .18, -.38, 0); c.clip()
    poly(c, [(-.4, .04), (.5, .05), (.5, .3), (-.4, .3)], lt(col, .55), 0, .8, False)
    for i in range(5):
        for j in range(3): c.new_path(); c.arc(-.2 + i * .07 + .03 * (j % 2), -.07 + j * .055, .033, -1.2, 1.2); c.set_source_rgba(*K.C(dk(col, .3)), .6); c.set_line_width(.008); c.stroke()
    c.restore()
    c.new_path(); c.arc(.22, 0, .12, -1.1, 1.1); c.set_source_rgb(*K.C(dk(col, .3))); c.set_line_width(.011); c.stroke()
    c.save(); c.translate(.1, .05); c.rotate(.5 + .8 * sin(wave)); poly(c, [(0, 0), (-.16, .05), (-.11, .13)], dk(col, .22), lw); c.restore()
    e = .042 if face else .03                                     # la_core.oval has a floor of .1 px: too big in this unit space
    K.I.ell(c, .32, -.045, e, e * 1.1); K.I.fill_line(c, K.C(white), lw); K.I.ell(c, .332, -.042, e * .5, e * .55); c.set_source_rgb(*K.C(ink)); c.fill()
    c.move_to(.44, .025); c.curve_to(.40, .05, .37, .05, .36, .045); c.set_source_rgb(*K.C(ink)); c.set_line_width(.012); c.stroke()
    c.restore()


FISHC = ('f0a08a', 'b9a7a0', 'e8b65c', 'd97f6c', 'c9c0b0')


@place('fish', {'': R.Cam(430, 1.9, 1130)},
       dict(center=(-.6, 2.9), ben=(-.6, 2.9), juno=(.35, 2.85), seller=(1.35, 5.0), hide=(1.35, 5.05), seller_l=(-.9, 5.0), left=(-2.3, 3.1), right=(2.7, 3.0), entry=(-3.4, 4.9), far=(-3.2, 7.4)),
       {}, dict(medium=(1250, 760, 1400), close=(1000, 690, 740), pair=(1120, 720, 900), fish=(1510, 560, 760), seller=(1480, 560, 820)),
       zones=[[(-4.8, 9), (4.8, 9), (4.8, 1.6), (-4.8, 1.6)]])
def fishhall(L, o, cam):
    """Market hall with the fish counter: ice, crates, scales, iron columns, other stalls behind."""
    tod, f, c = o['tod'], L.ctx['far'], L.ctx['mid']
    zw = 10.5
    P.room(L, zw, 15, 5.2, 'f4dfca', 'e6c9b2', ('d9c4b4', 'c9ab9a'), 'stone', .8, 'ead2b8', None, base='8d5f48', wains=(1.2, 'c98a78'))
    for x in (-5.4, -2.7, 0, 2.7, 5.4):                                 # arched windows
        window(L, x - .85, x + .85, 1.7, 3.5, zw, tod, int(60 + x), frame='fff4e2')
        X, Y = pt(x, 3.58, zw); p = P.pz(zw); f.save(); f.translate(X, Y); f.scale(1, .62); f.new_path(); f.arc(0, 0, .94 * p, pi, tau); f.close_path(); f.restore(); K.I.fill_line(f, K.C('fff4e2'), 3)
        f.save(); f.translate(X, Y); f.scale(1, .62); f.new_path(); f.arc(0, 0, .8 * p, pi, tau); f.close_path(); f.restore(); K.I.fill_line(f, K.C('ffe9bf' if tod == 'day' else 'c98a90'), 2)
        for a in (.25, .5, .75): line(f, [(X, Y), (X - .8 * p * cos(pi * a), Y - .5 * p * sin(pi * a))], 'fff4e2', 4)
    for z in (9, 6.6, 4.6):                                              # iron roof
        line(L.ctx['sky'], [pt(-7.5, 4.3, z), pt(0, 5.1, z), pt(7.5, 4.3, z)], '5f8a6c', .09 * P.pz(z)); line(L.ctx['sky'], [pt(-7.5, 4.25, z), pt(7.5, 4.25, z)], '5f8a6c', .06 * P.pz(z))
        for i in range(-6, 7): line(L.ctx['sky'], [pt(i * 1.1, 4.25, z), pt(i * 1.1 + .55, 4.95 - abs(i) * .1, z)], '76a082', .03 * P.pz(z))
    def stall(c_, x, z, w, cols, text, kind):
        P.fshadow(c_, x, z, w * 1.2, .25); P.box3(c_, x - w / 2, x + w / 2, z, z + .7, 0, .82, 'b57a48', top='d9a468')
        for s in (-1, 1): mline(c_, [(x + s * w * .48, 0, z), (x + s * w * .48, 2.1, z)], '8d5433', .06)
        r = Random(text)
        for i in range(int(w / .17)):
            for j in range(2):
                col = r.choice(kind); moval(c_, x - w / 2 + .12 + i * .17, .9 + .1 * j, z + .1 + .2 * j, .085, .08, col, 1.5)
        n = int(w / .28)
        for i in range(n):
            a, b = x - w * .56 + w * 1.12 * i / n, x - w * .56 + w * 1.12 * (i + 1) / n; poly(c_, [pt(a, 2.35, z + .5), pt(b, 2.35, z + .5), pt(b, 2.0, z - .25), pt(a, 2.0, z - .25)], cols[i % 2], 1.5)
            X, Y = pt((a + b) / 2, 2.0, z - .25); q = (b - a) / 2 * P.pz(z - .25); c_.new_path(); c_.arc(X, Y, q, 0, pi); c_.close_path(); K.I.fill_line(c_, K.C(cols[i % 2]), 1.5)
        P.quad(c_, x - w * .3, x + w * .3, 2.42, 2.78, z + .5, '5b4038', 2); mlabel(c_, text, x, 2.52, z + .5, .2, cream)
    stall(f, -4.6, 8.7, 2.3, ('e0a23a', cream), 'BREAD', ('d9964a', 'c77f38', 'e8b468')); stall(f, 4.5, 8.7, 2.3, ('7f9a6a', cream), 'GREENS', ('7ea35a', 'd9604e', 'e8a93c', '9ab86a'))
    for x in (-3.0, 3.35): mline(c, [(x, 0, 6.6), (x, 4.3, 6.6)], '4f775b', .2); mline(c, [(x - .03, 0, 6.58), (x - .03, 4.3, 6.58)], '76a082', .06); P.box3(c, x - .2, x + .2, 6.4, 6.8, 0, .25, '4f775b')
    bunting(c, -7, 7, 3.5, 6.4, .3, 28)
    # back shelf and board behind the seller
    P.fshadow(c, .6, 5.9, 4, .25); P.box3(c, -1.3, 3.0, 5.75, 6.15, 0, 1.0, 'a96a44', top='c98e62')
    for i in range(7):
        x = -1.05 + i * .62
        if i % 3 == 0: P.box3(c, x - .22, x + .22, 5.8, 6.1, 1.0, 1.22, 'c89058'); [moval(c, x - .15 + .1 * j, 1.25, 5.8, .07, .05, white, 1.2) for j in range(4)]
        elif i % 3 == 1: glass(c, x, 1.0, 5.85, .13, .3, 'f2c9bd'); mlabel(c, 'SALT', x, 1.1, 5.8, .09, 'a84034')
        else: moval(c, x, 1.06, 5.85, .13, .09, 'f2c35a', 2); moval(c, x + .15, 1.05, 5.85, .09, .07, 'f2c35a', 2)
    for s in (-1.45, 3.15): mline(c, [(s, 0, 4.7), (s, 2.75, 4.7)], '8d5433', .07)
    n = 17
    for i in range(n):                                                   # awning
        a, b = -1.7 + 5.1 * i / n, -1.7 + 5.1 * (i + 1) / n; col = (coral, cream)[i % 2]
        poly(c, [pt(a, 3.0, 5.7), pt(b, 3.0, 5.7), pt(b, 2.55, 4.55), pt(a, 2.55, 4.55)], col, 2)
        X, Y = pt((a + b) / 2, 2.55, 4.55); q = (b - a) / 2 * P.pz(4.55); c.new_path(); c.arc(X, Y, q, 0, pi); c.close_path(); K.I.fill_line(c, K.C(col), 2)
    P.quad(c, -.2, 1.9, 2.92, 3.42, 4.9, '5b4038', 3); mlabel(c, 'FISH', .85, 3.03, 4.9, .36, cream)
    fish(c, *pt(.0, 3.17, 4.89), 88, 'f0a08a'); fish(c, *pt(1.68, 3.17, 4.89), 88, 'e8b65c', d=-1)
    for x in (-.7, .85, 2.4): lamp(L, x, 2.15, 4.7, 2.7, '5d8f6b', True, .2, .8)
    # the counter: sloped ice, fish in rows, price flags
    t = L.front(cam.zy(3.85))
    P.fshadow(t, .85, 4.0, 5, .3)
    P.box3(t, -1.45, 3.15, 3.95, 4.55, 0, .70, 'f0dfc8', top='cfe0da')
    for i in range(12): P.quad(t, -1.4 + i * .378, -1.06 + i * .378, .08, .58, 3.94, ('e7a79c', 'f7ead2')[i % 2], 1.8)
    poly(t, [pt(-1.5, .70, 3.88), pt(3.2, .70, 3.88), pt(3.2, .98, 4.55), pt(-1.5, .98, 4.55)], 'e6f0ec', 3)
    P.box3(t, -1.52, 3.22, 3.84, 3.92, .62, .74, 'b9c4bf')
    r = Random(6)
    for i in range(160): a, u = r.uniform(-1.45, 3.15), r.random(); moval(t, a, .71 + .27 * u, 3.9 + .62 * u, .035, .022, r.choice((white, 'cfe0da', 'f4fbf8')), .8)
    for j, u in enumerate((.8, .42, .08)):
        m = (8, 7, 9)[j]
        for i in range(m):
            x = -1.15 + 4.1 * (i + .3 * (j % 2)) / (m - .6)
            if x > 3.0: continue
            X, Y = pt(x, .73 + .27 * u, 3.9 + .62 * u); k = P.pz(3.9 + .62 * u)
            if j == 2 and i % 4 == 3:
                for q in range(5): oval(t, X - 30 + q * 15, Y - 4 * (q % 2), 11, 7, 'f08a6a', 1.5)
            else: fish(t, X, Y, (.42, .47, .36)[j] * k, FISHC[(i + j * 2) % 5], -.12 + .1 * (i % 3), d=1 if (i + j) % 3 else -1)
    for i, s in enumerate(('3', '5', '4')): x = -.75 + 1.55 * i; mline(t, [(x, .78, 3.95), (x, .98, 3.95)], '8d5433', .016); P.quad(t, x - .11, x + .11, .96, 1.13, 3.94, white, 2); mlabel(t, s, x, 1.0, 3.93, .14, 'a84034')
    # scales with a plate, hanging
    mline(t, [(2.72, 1.9, 4.5), (2.72, 1.55, 4.5)], ink, .015); moval(t, 2.72, 1.5, 4.5, .14, .14, 'd5cfd0', 2.5); moval(t, 2.72, 1.5, 4.5, .105, .105, white, 1.5); mline(t, [(2.72, 1.5, 4.5), (2.77, 1.57, 4.5)], RED, .015)
    for s in (-1, 1): mline(t, [(2.72, 1.37, 4.5), (2.72 + s * .2, 1.14, 4.5)], ink, .01)
    moval(t, 2.72, 1.13, 4.5, .22, .045, 'b9b2b6', 2)
    # crates, barrel, wet floor in front
    q = L.front(cam.zy(3.45))
    for i, (x, h) in enumerate(((3.55, 0), (3.6, .3), (4.15, 0))):
        P.box3(q, x - .27, x + .27, 3.5, 3.9, h, h + .28, 'c89058'); [mline(q, [(x - .26, h + .09 + .1 * j, 3.49), (x + .26, h + .09 + .1 * j, 3.49)], '8d5433', .014) for j in range(2)]
        if i: [fish(q, *pt(x - .14 + .14 * j, h + .31, 3.6), 96, FISHC[(i + j) % 5], -1.2 + .1 * j) for j in range(3)]
    X, Y = pt(-2.25, 0, 3.8); p = P.pz(3.8); w = .27 * p
    P.fshadow(q, -2.25, 3.8, .8, .3); q.move_to(X - w, Y); q.curve_to(X - w * 1.35, Y - .25 * p, X - w * 1.35, Y - .5 * p, X - w, Y - .72 * p); q.line_to(X + w, Y - .72 * p); q.curve_to(X + w * 1.35, Y - .5 * p, X + w * 1.35, Y - .25 * p, X + w, Y); q.close_path(); K.I.fill_line(q, K.C('a96a44'), 3)
    for h in (.14, .58): line(q, [(X - w * 1.16, Y - h * p), (X + w * 1.16, Y - h * p)], '6e6472', .045 * p)
    oval(q, X, Y - .72 * p, w, .07 * p, 'd8ebe4', 2.5); [fish(q, X - w * .4 + w * .4 * i, Y - .78 * p, 74, FISHC[i], -1.5 + .25 * i) for i in range(3)]
    for i in range(7): X, Y = pt(-3 + i * 1.05, .003, 2.6 + .35 * (i % 3)); oval(c, X, Y, 90 + 22 * (i % 3), 11, white, 0, .28, False)
    if tod in ('day', 'sunrise'):
        for x in (-2.7, 0, 2.7): beam(L, (pt(x - .8, 3.5, zw), pt(x + .8, 3.5, zw)), (pt(x - 1.9, 0, 5.2), pt(x + .1, 0, 5.2)), a=.16)
        sun(c, -4.2, -1.6, 2.5, 4.4, a=.34)


def fish_live(put, cam, t, tod, v, bigfish=None, wave=0., crowd=(), mood='polite', **_):
    """bigfish = 0..1 how high the big fish is held in front of the man at mark 'hide' (1 = whole face covered), wave = it waves back (radians, e.g. 9 * t).
    crowd = names of shoppers behind (or an int: pupils)."""
    who = list(range(crowd)) if isinstance(crowd, int) else list(crowd)
    for i, q in enumerate(who):
        x, z = (-4.4, -3.5, -2.2, 3.9, 4.8, -5.2, 5.6, -1.9)[i % 8], (7.9, 7.2, 7.8, 7.6, 7.0, 7.1, 7.9, 6.9)[i % 8]
        put(z, lambda c, i=i, q=q, x=x, z=z: pupil(c, i * 3, *cam.pt(x, 0, z), cam.pz(z), mood, t, 1 if x < 0 else -1, '', q if isinstance(q, str) else None))
    if bigfish is not None:
        def go(c):
            X, Y = pt(1.35, .62 + .83 * bigfish + .012 * sin(3 * t), 4.85); fish(c, X, Y, 1.15 * P.pz(4.85), 'f0a08a', -.1 + .05 * sin(wave), wave, -1, True)
        put(4.7, go)


LIVE['sc_fish'] = fish_live


def fish_hands(stage='sc_fish', bigfish=1.):
    """picture points (l, r) for the round hands that hold the big fish"""
    with cam_of(stage).on(): return pt(1.02, .55 + .83 * bigfish, 4.84), pt(1.68, .55 + .83 * bigfish, 4.84)


# ================================================================== BEDROOM
BED = dict(x=-.95, z=3.95, lm=2.15)                                   # his bed: head left, toes right
BED2 = dict(x=1.15, z=4.75, lm=2.15)                                  # barricade: in front of the wardrobe
DOOR = 2.05                                                           # door centre x
BWALL = 5.7


def wardrobe(c, x, z, w=1.25, h=2.05, col='a96a44'):
    P.fshadow(c, x, z, w * 1.2, .35); P.box3(c, x - w / 2, x + w / 2, z, z + .5, .06, h, col); P.box3(c, x - w / 2 - .05, x + w / 2 + .05, z - .04, z + .52, h, h + .09, dk(col, .1))
    for s in (-1, 1):
        a, b = sorted((x + s * .02, x + s * (w / 2 - .05))); P.quad(c, a, b, .42, h - .08, z - .005, lt(col, .12), 2.5); P.quad(c, a + .08, b - .08, .55, 1.1, z - .01, col, 2); P.quad(c, a + .08, b - .08, 1.2, h - .18, z - .01, col, 2)
        moval(c, x + s * .07, 1.14, z - .03, .026, .026, gold, 1.5); P.quad(c, a, b, .12, .36, z - .005, lt(col, .12), 2); moval(c, (a + b) / 2, .24, z - .03, .026, .026, gold, 1.5)


def boards(c, n=5, t=0., zoff=0.):
    """nailed boards over the window (x -1.75..-.35, h 1.05..2.4); one gap stays open"""
    B_ = ((-1.05, 2.27, .05), (-1.05, 2.02, -.06), (-1.03, 1.70, .03), (-1.07, 1.33, -.04), (-1.05, 1.10, .05))
    for x, h, a in B_[:n]:
        X, Y = pt(x, h, BWALL - .12 - zoff); p = P.pz(BWALL - .12); c.save(); c.translate(X, Y); c.rotate(a)
        box(c, -.95 * p, -.115 * p, 1.9 * p, .23 * p, 'b57a48', 4, 3); line(c, [(-.8 * p, -.03 * p), (.5 * p, -.02 * p)], '93603a', 3); line(c, [(-.3 * p, .05 * p), (.85 * p, .045 * p)], '93603a', 3)
        for s in (-1, 1):
            for q in (-.05, .05): oval(c, s * .84 * p, q * p, 6, 6, 'cfc8cc', 2)
        c.restore()


def milo_room(c, tod):
    """what the open door shows: the little room with Milo's bed and a night lamp"""
    a, b = pt(DOOR - .47, 2.1, BWALL), pt(DOOR + .47, 0, BWALL)
    c.save(); c.rectangle(a[0], a[1], b[0] - a[0], b[1] - a[1]); c.clip()
    wall, fl = ('5c5a7e', '4f4660') if tod == 'night' else ('e0b49a', 'a8744e') if tod == 'dusk' else ('f4e2a8', 'c99463')
    rect(c, a[0], a[1], 400, 900, wall); z = 8.2
    poly(c, [pt(-3, 0, z), pt(6, 0, z), pt(6, 0, BWALL), pt(-3, 0, BWALL)], fl, 2)
    for i in range(4): moval(c, 1.9 + .42 * i, 1.75 + .12 * (i % 2), z, .07, .07, 'f0c330', 1.2)
    P.bed(c, 2.66, 7.35, 1.36, .85, '8d6a4a', 'f4efe4', '7f9a6a', white, 'right')
    P.box3(c, 2.0, 2.25, 7.9, 8.15, 0, .5, '8d5433'); moval(c, 2.12, .66, 7.9, .11, .13, 'ffd98a', 1.5)
    if tod in ('night', 'dusk'): X, Y = pt(2.12, .66, 7.9); halo(c, X, Y, 210, 200, 'ffcf80', .75)
    c.restore()


@place('bedroom', {'movingbed': R.Cam(400, 1.95, 1130), '': R.Cam(400, 1.95, 1130), 'wardrobe': R.Cam(400, 1.95, 1130), 'barricaded': R.Cam(400, 1.95, 1130), 'gap': R.Cam(400, 1.95, 1130), 'low': R.Cam(700, .85, 1130)},
       dict(center=(.55, 2.85), bedside=(.35, 3.05), milo=(1.35, 3.35), door=(DOOR, 5.3), window=(-.25, 5.1), left=(-2.3, 2.9), right=(2.3, 3.0), floor=(1.1, 3.2), hall=(DOOR, 6.4)),
       dict(bed=(-.35, 3.45, 'front', .36), bed_foot=(-.05, 3.45, 'front', .36), bed2=(.7, 4.06, 'front', .36)),
       dict(medium=(1150, 800, 1350), close=(1010, 720, 700), bed=(880, 800, 1000), toes=(1230, 800, 620), door=(1620, 640, 820), window=(960, 430, 800), gap=(1450, 560, 760), string=(1400, 830, 1250)))
def bedroom(L, o, cam):
    """His room: bed (toes towards the door), window, door with a look at Milo's bed. +wardrobe, +barricaded, +gap = the evening he locks himself in."""
    tod, v, f, c = o['tod'], o['variant'], L.ctx['far'], L.ctx['mid']
    moving = v == 'movingbed'
    if moving: v = 'barricaded'
    zw = BWALL
    shut = v in ('wardrobe', 'barricaded', 'gap')
    P.room(L, zw, 7.6, 2.85, 'f1d3b4', 'e2bd9c', ('b97d52', 'cf9466'), 'wood', .6, 'f4e3cb', None, base='8d5f48', wains=None)
    for i in range(-9, 10):                                             # wallpaper stripes
        P.quad(f, i * .42, i * .42 + .14, .12, 2.85, zw, 'ecc6a4', 0, .75, False)
    mline(f, [(-3.8, 2.6, zw), (3.8, 2.6, zw)], 'c98e62', .05)
    for x in (-2.4, 0, 2.4): P.box3(L.ctx['sky'], x - .07, x + .07, 1.4, zw, 2.68, 2.85, 'b98058')
    window(L, -1.75, -.35, 1.05, 2.4, zw, tod, 71, frame='fff4e2', curtain=None if v in ('barricaded', 'gap') else 'c8654a', far=False)
    # door: always open to Milo's room unless the wardrobe stands there
    P.quad(f, DOOR - .58, DOOR + .58, 0, 2.2, zw, 'fff1dc', 3)
    P.quad(f, DOOR - .47, DOOR + .47, 0, 2.1, zw, 'f4e2a8', 2)
    if tod == 'day': milo_room(f, tod)
    else: L.post.append(lambda _: milo_in(f, cam, tod))
    if not shut:                                                        # leaf, opened into the room along the right side
        poly(c, [pt(DOOR + .48, 0, zw), pt(DOOR + .48, 2.1, zw), pt(DOOR + .62, 2.1, zw - .9), pt(DOOR + .62, 0, zw - .9)], '9a5b3c', 3); poly(c, [pt(DOOR + .51, 1.0, zw - .15), pt(DOOR + .51, 1.9, zw - .15), pt(DOOR + .60, 1.9, zw - .75), pt(DOOR + .60, 1.0, zw - .75)], '8a4f34', 2); moval(c, DOOR + .60, 1.0, zw - .82, .04, .04, gold, 1.5)
    # wall things
    paper(f, -2.5, 1.35, zw - .01, .55, .75, 1, 'fff1d8'); paper(f, .32, 1.45, zw - .01, .42, .55, 3, 'f7d9c8'); paper(f, .85, 1.3, zw - .01, .3, .4, 2)
    P.quad(f, .1, 1.2, 2.12, 2.17, zw - .05, '8d5433', 2); [P.quad(f, .18 + i * .1, .26 + i * .1, 2.17, 2.36 + .04 * (i % 3), zw - .05, ('c8503f', 'e0a23a', '7f9a6a', '9a5b86')[i % 4], 1.3) for i in range(7)]; moval(f, 1.05, 2.27, zw - .05, .1, .1, 'f2a03c', 1.6)
    # desk with lamp and books at the left wall, chair, football
    P.table(c, -3.15, 4.8, 1.05, .6, .66, 'b57a48'); [P.box3(c, -3.55 + .01 * i, -3.2 + .01 * i, 4.65, 4.95, .66 + .05 * i, .71 + .05 * i, ('9a5b86', 'e0a23a', 'c8503f')[i]) for i in range(3)]
    mline(c, [(-2.85, .66, 4.8), (-2.9, .95, 4.8)], ink, .025); poly(c, [pt(-3.05, .93, 4.78), pt(-2.72, .93, 4.78), pt(-2.82, 1.1, 4.78), pt(-2.95, 1.1, 4.78)], 'e0a23a', 2.5)
    P.chair(c, -3.0, 4.15, '7f9a6a', 'left', '8d6a58')
    # rug
    for k, col in ((1, '8a4b43'), (.88, 'e8b36a'), (.74, 'c8654a'), (.5, 'e8b36a'), (.4, 'c8654a')):
        X, Y = pt(1.0, .003, 3.1); p = P.pz(3.1); oval(c, X, Y, 1.15 * k * p, .23 * k * p, col, 2)
    P.ball(c, 2.15, 3.35, .13, 'f2a03c'); P.backpack(c, -2.55, 3.45, 'e0a23a')
    if not shut: wardrobe(L.front(cam.zy(3.85)), 3.3, 3.85, 1.3)                    # its normal place; he pushes it in front of the door
    for s in (0, .16): X, Y = pt(.05 + s, .0, 3.1); p = P.pz(3.1); oval(c, X, Y - .035 * p, .075 * p, .04 * p, white, 2) if not shut else None     # his shoes
    lit = tod in ('night', 'dusk')
    # the bed
    b = BED2 if v in ('barricaded', 'gap') else BED
    w = c if b is BED else L.front(cam.zy(b['z'] - .62))
    dx = -.5 if v == 'gap' else 0
    if shut: wardrobe(L.front(cam.zy(5.12)), DOOR - (.88 if v == 'gap' else .12), 5.12, 1.3)
    P.bed(w, b['x'] + dx, b['z'], b['lm'], 1.0, '9a6242', 'fff6e8', 'e6a54a', white, 'left')
    for i in range(5):                                                  # patches on the quilt
        x = b['x'] + dx - .35 + i * .27; P.hquad(w, x, x + .2, b['z'] - .4, b['z'] + .35, .385, ('c8654a', 'f2d9a8')[i % 2], 1.5, .9); P.quad(w, x, x + .2, .2, .34, b['z'] - .515, ('c8654a', 'f2d9a8')[i % 2], 1.5, .9)
    # night table with lamp at the head end
    if b is BED:
        P.box3(c, -2.55, -2.12, 4.0, 4.35, 0, .48, '9a6242', top='c98e62'); P.quad(c, -2.5, -2.17, .26, .42, 3.99, 'b57a48', 2); moval(c, -2.33, .34, 3.98, .024, .024, gold, 1.2)
        mline(c, [(-2.33, .48, 4.15), (-2.33, .68, 4.15)], '8d5433', .03); poly(c, [pt(-2.5, .66, 4.14), pt(-2.17, .66, 4.14), pt(-2.24, .9, 4.14), pt(-2.42, .9, 4.14)], 'ffe2a0' if lit else 'f4d7b0', 2.5)
        if lit:
            X, Y = pt(-2.33, .78, 4.1)
            L.post.append(lambda _, x=X, y=Y: halo(c, x, y, 520, 430, 'ffc970', .62))
    else:
        P.box3(c, -2.1, -1.5, 3.2, 3.5, 0, .2, '8d5433'); mline(c, [(-1.95, .23, 3.3), (-1.62, .24, 3.35)], 'b57a48', .04); P.box3(c, -1.68, -1.56, 3.28, 3.4, .2, .3, '6e6472')     # tool box with hammer
        for i in range(7): X, Y = pt(-1.3 + .11 * i, .01, 3.25 + .09 * (i % 3)); line(c, [(X, Y), (X + 17, Y + 5)], 'cfc8cc', 4)
    if not moving and v in ('barricaded', 'gap'): L.post.append(lambda _: on(f, cam, boards, 5) if tod == 'day' else night_boards(f, cam, tod))
    if tod in ('day', 'sunrise') and not shut:
        sun(c, -.1, 1.9, 2.5, 4.0, 'ffe2a0', .5); beam(L, (pt(-1.7, 2.4, zw), pt(-.4, 2.4, zw)), (pt(.1, .0, 3.4), pt(1.9, 0, 3.4)), a=.34)
    if tod == 'night':                                                   # moonlight on the floor, warm strip from Milo's lamp
        def moon(_):
            with cam.on():
                if not shut:
                    sun(c, -.2, 1.5, 2.7, 4.1, 'b8c4f0', .30); shaft(c, (pt(-1.7, 2.4, zw), pt(-.4, 2.4, zw)), (pt(-.1, 0, 3.6), pt(1.5, 0, 3.6)), 'b8c4f0', .22)
                    poly(c, [pt(DOOR - .46, .004, zw), pt(DOOR + .46, .004, zw), pt(DOOR + .5, .004, 4.0), pt(DOOR - .9, .004, 4.0)], 'ffcf80', 0, .26, False)
        L.post.append(moon)
    if not moving and v in ('barricaded', 'gap'):
        def slit(_):
            with cam.on():
                col = 'ffc36a' if lit else 'fff0c0'
                shaft(c, (pt(-1.7, 1.62, zw - .1), pt(-1.7, 1.46, zw - .1)), (pt(-.3, .9, 3.2), pt(-.9, 0, 3.0)), col, .0)
                poly(c, [pt(-.2, .005, 3.9), pt(.9, .005, 3.9), pt(.5, .005, 3.0), pt(-.8, .005, 3.0)], col, 0, .0, False)
                shaft(c, (pt(-1.72, 1.56, zw - .1), pt(-.38, 1.56, zw - .1)), (pt(-.5, 0, 3.1), pt(1.0, 0, 3.1)), col, .5 if lit else .35)
        L.post.append(slit)


def on(c, cam, fn, *a):
    with cam.on(): fn(c, *a)
def milo_in(c, cam, tod): on(c, cam, milo_room, tod)
def night_boards(c, cam, tod):
    """boards after the night view is painted: dark wood, the gap glows from the lanterns outside"""
    with cam.on():
        c.push_group(); boards(c); c.pop_group_to_source(); m = c.get_source(); c.paint()
        c.save(); c.set_operator(cairo.OPERATOR_SOURCE); c.restore()
        col = '20183c' if tod == 'night' else '5a3040'
        c.push_group(); c.set_source_rgb(*K.C(col)); c.mask(m); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.66 if tod == 'night' else .3)
        X, Y = pt(-1.05, 1.52, BWALL - .1); halo(c, X, Y, 330, 120, 'ffbf66', .45)


def string_path(stage='sc_bedroom', n=26, slack=1.):
    """picture points of the red string: his big toe -> floor -> through the door -> Milo's bed"""
    cam = cam_of(stage)
    key = [(.06, .42, 3.9), (.22, .02, 3.6), (.75, .004, 3.35), (1.35, .004, 3.7), (1.7, .004, 4.6), (2.0, .004, 5.7), (2.25, .004, 6.6), (2.35, .42, 7.2)]
    out = []
    for i in range(n + 1):
        u = i / n * (len(key) - 1); j = min(int(u), len(key) - 2); w = u - j
        q = [key[max(0, j - 1)], key[j], key[j + 1], key[min(len(key) - 1, j + 2)]]
        p = [.5 * (2 * q[1][k] + (q[2][k] - q[0][k]) * w + (2 * q[0][k] - 5 * q[1][k] + 4 * q[2][k] - q[3][k]) * w * w + (3 * q[1][k] - q[0][k] - 3 * q[2][k] + q[3][k]) * w ** 3) for k in range(3)]
        out.append(cam.pt(p[0] + .03 * slack * sin(i * 1.1), max(.004, p[1]), p[2]))
    return out


def bedroom_live(put, cam, t, tod, v, string=0., nails=None, milo=None, peek=None, party=0., quilt=False, **_):
    """string 0..1 = red string drawn out from his toe to Milo's bed. nails 0..5 boards (only without +barricaded). party = lantern light plays in the gap.
    quilt = the quilt again over somebody who lies in the bed. milo = True / name: he sleeps in his bed behind the open door.
    peek 0..1 (+gap): Milo comes into the gap beside the wardrobe; peek=(u, fn) with fn(c, x, y, scale) draws him your way"""
    if string:
        cam_ = cam_of('sc_bedroom' + ('+' + v if v else '')); pts = string_path('sc_bedroom' + ('+' + v if v else '')); m = max(2, int(len(pts) * string))
        for i in range(m - 1):                                     # piece by piece in depth, so people stand before and behind it
            def go(c, a=pts[max(0, i - 0)], b_=pts[i + 1]):
                line(c, [(a[0], a[1] + 5), (b_[0], b_[1] + 5)], ink, 6, .22); line(c, [a, b_], RED, 9)
            put(0, go, max(pts[i][1], pts[i + 1][1]) if 3 < i < 22 else cam_.zy(3.38) if i <= 3 else cam_.zy(5.6))
    if peek is not None:
        u, fn = peek if isinstance(peek, tuple) else (peek, None)
        def come(c):
            a, b = pt(DOOR - .47, 2.1, BWALL), pt(DOOR + .47, 0, BWALL); c.save(); c.rectangle(a[0], a[1], b[0] - a[0], b[1] - a[1]); c.clip()
            X, Y = pt(2.95 - .64 * u, 0, 5.85); k = cam.pz(5.85) / K.PPM
            fn(c, X, Y, k) if fn else M.draw(c, 'idle', 'MILO', X, Y, t, -1, k, over=dict(emo='sad'))
            c.restore()
        put(5.66, come)
    if milo:
        def small(c):
            a, b = pt(DOOR - .47, 2.1, BWALL), pt(DOOR + .47, 0, BWALL); c.save(); c.rectangle(a[0], a[1], b[0] - a[0], b[1] - a[1]); c.clip()
            X, Y = pt(2.62, .37, 7.4); M.draw(c, 'sleep', milo if isinstance(milo, str) else 'MILO', t=t, d=-1, scale=cam.pz(7.4) / K.PPM, seat=(X, Y))
            br = .01 * sin(tau * .2 * t); h = .47 + br; poly(c, [pt(1.9, h, 7.75), pt(2.72, h + .04, 7.75), pt(2.72, h + .04, 6.9), pt(1.9, h, 6.9)], '94ad7e', 2); poly(c, [pt(1.9, h, 6.9), pt(2.72, h + .04, 6.9), pt(2.72, .2, 6.9), pt(1.9, .2, 6.9)], '7f9a6a', 2.5); c.restore()
        put(5.65, small)
    if nails and v not in ('barricaded', 'gap'): put(BWALL - .1, lambda c: boards(c, int(nails)))
    if party:
        def glow(c):
            X, Y = pt(-1.05, 1.52, BWALL - .1); halo(c, X + 60 * sin(1.7 * t), Y, 300, 90, ('ffb45a', 'ff8a6a', 'ffd98a')[int(t * 1.5) % 3], .5 * party)
        put(BWALL - .2, glow)
    if quilt:
        b = BED2 if v in ('barricaded', 'gap') else BED
        def over(c):
            br = .012 * sin(tau * .22 * t); z, x0 = b['z'], b['x'] + (-.5 if v == 'gap' else 0)
            a0, a1 = x0 - .38, x0 + 1.02; h = .56 + br
            top = [pt(a0, h, z + .42), pt(a0 + .5, h + .03, z + .42), pt(a1 - .15, h - .02, z + .42), pt(a1, .44, z + .42)]
            low = [pt(a1, .18, z - .53), pt(a0, .18, z - .53)]
            poly(c, [pt(a0, h - .03, z - .36)] + top + low, hour('e6a54a', tod), 3)
            for i in range(5): x = a0 + .1 + i * .27; poly(c, [pt(x, h - .03, z - .36), pt(x + .2, h - .03, z - .36), pt(x + .2, .2, z - .525), pt(x, .2, z - .525)], hour(('c8654a', 'f2d9a8')[i % 2], tod), 1.8)
            poly(c, [pt(a0 - .05, h - .01, z - .36), pt(a0 + .12, h, z - .36), pt(a0 + .12, h + .02, z + .42), pt(a0 - .05, h, z + .42)], hour('fff6e8', tod), 2.5)
        put(b['z'] - .54, over)


LIVE['sc_bedroom'] = bedroom_live


def bed_pose(stage='sc_bedroom', who='BEN'):
    """kwargs for M.draw(c, 'sleep' | 'lie', who, ...): head on the pillow, feet to the door; then live(quilt=True) covers him"""
    cam, v = cam_of(stage), SL.parse(stage)[2]
    b = BED2 if v in ('barricaded', 'gap') else BED
    x, y = cam.pt(b['x'] + .0 + (-.5 if v == 'gap' else 0), .37, b['z'] + .05)
    return dict(seat=(x, y), d=1, scale=cam.pz(b['z']) / K.PPM)


# ================================================================== KITCHEN
@place('kitchen', {'': R.Cam(400, 1.95, 1130), 'low': R.Cam(720, .9, 1130)},
       dict(center=(.1, 2.95), sink=(-.75, 4.45), ben=(-2.4, 3.3), door=(-3.1, 4.3), right=(2.0, 2.7), left=(-1.6, 2.9), table=(1.6, 4.9), window=(.1, 4.45)),
       dict(chair_ben=(.92, 3.75, 'right', .30), chair_milo=(2.9, 3.75, 'left', .30), chair_back=(1.9, 4.3, 'front', .30)),
       dict(medium=(1180, 760, 1350), close=(1230, 650, 700), sink=(990, 600, 800), window=(980, 400, 660), table=(1740, 760, 1050), pair=(940, 650, 950)))
def kitchen(L, o, cam):
    """Home kitchen: sink under the window, stove, table for three, door at the left."""
    tod, f, c = o['tod'], L.ctx['far'], L.ctx['mid']
    zw = 5.7; lit = tod in ('night', 'dusk')
    P.room(L, zw, 8.0, 2.85, 'fae6bd', 'ecd2a2', ('d98f6a', 'e8ab84'), 'tile', .5, 'f8ebd2', None, base='8d5f48')
    for i in range(-26, 27):                                            # tile splash back
        for j in range(4): P.quad(f, i * .15, i * .15 + .145, .88 + j * .15, 1.025 + j * .15, zw - .01, ('fff8ea', 'f4cfc0')[(i * 3 + j * 5) % 7 == 0], 1) if -2.3 < i * .15 < 3.9 else None
    for x in (-2.6, 0, 2.6): P.box3(L.ctx['sky'], x - .07, x + .07, 1.4, zw, 2.68, 2.85, 'b98058')
    still = lambda c_, x0, y0, x1, y1: kitchen_view(c_, x0, y0, x1, y1, tod)
    window(L, -1.5, .1, 1.12, 2.3, zw, tod, 81, frame='fff4e2', back=still)
    poly(f, [pt(-1.75, 2.48, zw - .1), pt(.35, 2.48, zw - .1), pt(.33, 2.14, zw - .1)] + [pt(.33 - .26 * i, 2.14 - .05 * (i % 2), zw - .1) for i in range(1, 8)] + [pt(-1.73, 2.14, zw - .1)], coral, 2.5)
    for i in range(7): mline(f, [(-1.6 + i * .29, 2.45, zw - .11), (-1.6 + i * .29, 2.18, zw - .11)], dk(coral, .2), .014)
    # cupboards, hood, shelves
    for x0, x1 in ((-2.3, -1.85), (.45, 1.25)): P.box3(f, x0, x1, zw - .35, zw, 1.55, 2.4, '7f9a6a'); P.quad(f, x0 + .05, x1 - .05, 1.6, 2.35, zw - .355, '94ad7e', 2); moval(f, x1 - .11, 1.72, zw - .37, .022, .022, gold, 1.2)
    poly(f, [pt(1.45, 1.55, zw - .45), pt(2.35, 1.55, zw - .45), pt(2.15, 1.95, zw - .2), pt(1.65, 1.95, zw - .2)], 'c8705a', 2.5); P.quad(f, 1.72, 2.08, 1.95, 2.85, zw - .15, 'd98876', 2.5)
    P.counter(c, -2.35, 3.9, 5.05, .62, .86, '8ba575', 'f4e3c6', drawers=True, handle='d9a53c')
    P.box3(c, 1.45, 2.35, 5.02, 5.65, 0, .88, 'f4ead9', top='5a5058'); P.quad(c, 1.55, 2.25, .18, .6, 5.015, '4a4048', 2); mline(c, [(1.58, .66, 5.0), (2.22, .66, 5.0)], 'b9b2b6', .03)
    for i in range(4): moval(c, 1.6 + i * .2, .77, 5.0, .032, .032, 'c8503f', 1.3)
    X, Y = pt(1.72, .88, 5.25); p = P.pz(5.25); box(c, X - .16 * p, Y - .24 * p, .32 * p, .24 * p, 'c8503f', 8, 2.5); oval(c, X, Y - .24 * p, .165 * p, .03 * p, 'dd7a66', 2); oval(c, X, Y - .28 * p, .03 * p, .02 * p, gold, 1.5); [line(c, [(X + s * .16 * p, Y - .16 * p), (X + s * .2 * p, Y - .16 * p)], ink, 7) for s in (-1, 1)]
    X, Y = pt(2.12, .88, 5.3); oval(c, X, Y - .09 * p, .12 * p, .1 * p, 'f2c35a', 2.5); line(c, [(X + .1 * p, Y - .1 * p), (X + .17 * p, Y - .17 * p)], 'd99f38', 9)
    # sink with tap (water is live)
    P.hquad(c, -1.1, -.3, 5.12, 5.5, .862, 'b9c0bc', 2.5); P.hquad(c, -1.05, -.35, 5.15, 5.47, .862, '8d9a96', 1.5)
    mline(c, [(-.7, .86, 5.55), (-.7, 1.1, 5.55)], 'b9b2b6', .035); line(c, [pt(-.7, 1.1, 5.55), pt(-.7, 1.16, 5.5), pt(-.7, 1.14, 5.34), pt(-.7, 1.05, 5.32)], 'd5cfd0', 9)
    for i in range(4): moval(c, -.05 + .0 * i, .9 + .035 * i, 5.3, .13, .03, white, 1.5)
    glass(c, -1.3, .86, 5.3, .045, .17, '8fb58a'); glass(c, .3, .86, 5.35, .08, .22, 'f2c9bd'); glass(c, .55, .86, 5.35, .07, .17, 'e8b36a'); glass(c, .78, .86, 5.35, .06, .13, 'c8705a')
    for i, col in enumerate(('7ea35a', '94b86a', '7ea35a')): moval(c, -2.1 + .09 * i, 1.12 + .05 * (i % 2), 5.45, .09, .12, col, 1.5)
    P.quad(c, -2.2, -1.85, .86, 1.04, 5.4, 'c8705a', 2)
    P.box3(c, 2.7, 3.45, 5.1, 5.65, 0, 1.85, 'f6ead2', top=white); mline(c, [(2.72, 1.2, 5.09), (3.43, 1.2, 5.09)], 'b9a98c', .02); [mline(c, [(2.8, a, 5.07), (2.8, b, 5.07)], 'b9b2b6', .03) for a, b in ((1.3, 1.55), (.8, 1.1))]
    paper(c, 3.1, 1.32, 5.08, .22, .28, 1); paper(c, 3.3, .8, 5.08, .2, .25, 3); moval(c, 3.1, 1.6, 5.07, .025, .025, RED, 1)
    P.clock(f, 2.95, 2.35, zw, .17, 'b5493f')
    # door at the left with coats
    P.door(f, -3.1, zw, .9, 2.1, 'b57a48', knob=gold); line(f, [pt(-3.97, 1.72, 5.45), pt(-3.97, 1.72, 4.1)], '8d5433', 9)
    for i, col in enumerate(('e0a23a', 'c8503f', '94ad7e')):
        z = 5.25 - i * .45; X, Y = pt(-3.94, 1.7, z); q = P.pz(z); poly(f, [(X, Y), (X + .07 * q, Y + .05 * q), (X + .12 * q, Y + .3 * q), (X + .13 * q, Y + .78 * q), (X - .02 * q, Y + .84 * q), (X - .04 * q, Y + .2 * q)], col, 2.5); line(f, [(X + .05 * q, Y + .12 * q), (X + .06 * q, Y + .74 * q)], dk(col, .25), 3)
    # table for three (feet in front of the counter)
    P.fshadow(c, 1.9, 3.6, 2.4, .3, 1.2); cchair(c, 1.9, 4.3, 'seat', 'front', '7f9a6a'); cchair(c, .92, 3.75, 'seat', 'right', '7f9a6a'); cchair(c, 2.9, 3.75, 'seat', 'left', '7f9a6a')
    t = L.front(cam.zy(3.38)); P.table(t, 1.9, 3.72, 1.55, .72, .62, 'c98e62')
    P.hquad(t, 1.35, 2.45, 3.4, 4.04, .623, 'f6ead2', 2); [P.hquad(t, 1.35 + .22 * i, 1.46 + .22 * i, 3.4, 4.04, .624, 'e7a79c', 0, .8, False) for i in range(5)]
    glass(t, 1.9, .62, 3.8, .07, .2, 'f4d7c0'); [(mline(t, [(1.9, .8, 3.8), (1.9 + s * .11, 1.0, 3.8)], '6f8f5f', .014), moval(t, 1.9 + s * .11, 1.02, 3.8, .05, .05, (coral, gold, pink)[s + 1], 1.5)) for s in (-1, 0, 1)]
    for x in (1.45, 2.35): moval(t, x, .645, 3.66, .13, .042, white, 2); moval(t, x, .655, 3.66, .095, .027, 'f4e3c6', 1.2)
    glass(t, 1.66, .62, 3.55, .035, .12, 'f2c9bd'); glass(t, 2.13, .62, 3.55, .035, .12, 'e8b36a')
    P.bigplant(c, 3.6, 4.4, 1.1, 5, 'c8705a', ('5f9356', '7bb063', '4a7d49'))
    X, Y = pt(-.7, .003, 4.3); p = P.pz(4.3); [oval(c, X, Y, .85 * k * p, .17 * k * p, col, 2) for k, col in ((1, 'a84d3b'), (.86, 'f2d9a8'), (.68, 'c8654a'))]
    if lit:
        def spill(_):
            with cam.on():
                halo(c,*pt(-1.2,1.35,zw),520,460,'ffb452',.48)
                shaft(c,(pt(-1.5,2.25,zw),pt(.1,2.25,zw)),
                      (pt(-.8,.86,4.75),pt(.9,.86,4.75)),'ffe59b',.20)
                halo(c,*pt(1.9,.65,3.7),410,155,'ffcb66',.44)
        L.post.append(spill)
    lamp(L, 1.9, 1.78, 3.9, 2.85, coral, lit, .27, 1.3)
    if tod in ('day', 'sunrise'): sun(c, -.1, 1.9, 2.5, 3.9, a=.46, skew=-.8); beam(L, (pt(-1.5, 2.2, zw), pt(.1, 2.2, zw)), (pt(-.2, 0, 3.4), pt(1.7, 0, 3.4)), a=.32)


def kitchen_view(c, x0, y0, x1, y1, tod):
    """garden behind the sink: washing line and a branch that hang completely still"""
    town_view(c, x0, y0, x1, y1, tod, 81)
    w, h = x1 - x0, y1 - y0; dark = tod in ('night', 'dusk'); sh = lambda col: dk(col, .55 if tod == 'night' else .2 if tod == 'dusk' else 0)
    line(c, [(x0, y0 + .33 * h), (x0 + w * .5, y0 + .37 * h), (x1, y0 + .33 * h)], sh('6b4a3c'), 4)
    for i, (k, col) in enumerate(((.12, 'fffdf8'), (.34, 'e8b36a'), (.56, 'f2c9bd'), (.76, '94ad7e'))):
        a = x0 + k * w; b = y0 + (.355 - .02 * abs(k - .5)) * h; ww = .13 * w; hh = (.3, .24, .33, .22)[i] * h; col = sh(col)
        if i % 2: poly(c, [(a, b), (a + ww, b), (a + ww * 1.25, b + .25 * hh), (a + ww, b + .4 * hh), (a + ww, b + hh), (a, b + hh), (a, b + .4 * hh), (a - ww * .25, b + .25 * hh)], col, 2)
        else: box(c, a, b, ww, hh, col, 2, 2)
        for q in (.1, .85): rect(c, a + q * ww, b - 7, 5, 12, sh('b5713f'))
    line(c, [(x1, y0 + .05 * h), (x1 - .3 * w, y0 + .17 * h)], sh('6b4a3c'), 9)
    for i in range(9): oval(c, x1 - .03 * w * i - 8, y0 + (.08 + .014 * i + .05 * (i % 2)) * h, 17, 9, sh('7ea35a'), 1.5)


def kitchen_live(put, cam, t, tod, v, water=False, steam=False, cereal=False, **_):
    """water = tap runs (stop it on the line), steam = kettle, cereal = bowl at Milo's seat"""
    if water:
        def go(c):
            X, Y = pt(-.7, 1.05, 5.32); _, Y2 = pt(-.7, .865, 5.3); line(c, [(X, Y), (X + 1.5 * sin(40 * t), Y2)], 'd9f1f2', 8); line(c, [(X - 1, Y), (X, Y2)], white, 3)
            for i in range(3): oval(c, X + 12 * sin(31 * t + 2 * i), Y2, 9, 3, white, 0, .7, False)
        put(5.1, go)
    if steam: put(5.0, lambda c: [halo(c, *[a + b for a, b in zip(pt(2.3, 1.1 + .5 * ((t * .5 + i / 4) % 1), 5.3), (14 * sin(3 * t + i), 0))], 26 + 30 * ((t * .5 + i / 4) % 1), 30, white, .5 * (1 - (t * .5 + i / 4) % 1)) for i in range(4)])
    if cereal:
        def bowl(c):
            X, Y = pt(2.35, .64, 3.62); p = P.pz(3.62); c.move_to(X - .13 * p, Y - .07 * p); c.curve_to(X - .1 * p, Y + .03 * p, X + .1 * p, Y + .03 * p, X + .13 * p, Y - .07 * p); c.close_path(); K.I.fill_line(c, K.C('c8705a'), 3)
            oval(c, X, Y - .07 * p, .13 * p, .032 * p, 'fff6e8', 2.5); [oval(c, X - .08 * p + .027 * p * i, Y - (.072 + .01 * (i % 2)) * p, 6, 4, 'e0a23a', 1) for i in range(7)]
        put(3.3, bowl)


LIVE['sc_kitchen'] = kitchen_live
SETS = tuple(sets)


# ================================================================== FOREGROUND for parallax (picture space 1920 x 1080, drawn last)
def foreground(c, stage, dx=0., dy=0., k=1., side='l'):
    """One big dark near object at the edge of the picture: third parallax plane. Move dx 1.5-2 times as fast as the plate."""
    n = SL.parse(stage)[0]; night = SL.parse(stage)[1] == 'night'
    sh = lambda col: dk(col, .62 if night else .34)
    c.save()
    if side == 'r': c.translate(1920, 0); c.scale(-1, 1)
    c.translate(dx, dy + 1080 * (1 - k)); c.scale(k, k)
    if n in ('sc_canteen', 'sc_kitchen'):
        poly(c, [(-300, 1010), (520, 1030), (640, 1090), (-300, 1400)], sh('c98e62'), 4); box(c, 120, 800, 92, 225, sh('c8503f'), 22, 4); box(c, 142, 752, 48, 56, sh(cream), 8, 4)
        box(c, -40, 860, 120, 170, sh('e7a79c'), 14, 4); oval(c, 340, 1022, 120, 26, sh(white), 4)
        for i in range(6): line(c, [(270 + 24 * i, 1012 - 14 * (i % 2)), (306 + 24 * i, 980 + 9 * (i % 3))], sh('ffcf57'), 15)
    elif n == 'sc_class':
        box(c, -120, 830, 250, 400, sh('c8654a'), 20, 5); poly(c, [(-300, 1000), (430, 1016), (560, 1100), (-300, 1300)], sh('d9a468'), 4)
        for i, col in enumerate(('c8503f', 'f2c35a', '7f9a6a')): box(c, 60 + 10 * i, 965 - 42 * i, 300, 42, sh(col), 6, 4)
    elif n == 'sc_pitch':
        r = Random(2)
        for i in range(70):
            x = -60 + 640 * (i / 70) ** 1.2; h = (250 - .3 * x) * r.uniform(.6, 1.1); b = r.uniform(-50, 60)
            poly(c, [(x - 17, 1100), (x + b * .4 - 6, 1100 - h * .6), (x + b, 1100 - h), (x + b * .4 + 12, 1100 - h * .55), (x + 17, 1100)], sh(('86ad58', '739a4c', '98bd66')[i % 3]), 0)
        for i in range(4): x, y = 60 + 120 * i, 930 + 25 * (i % 2); line(c, [(x, 1100), (x, y)], sh('739a4c'), 6); [oval(c, x + 17 * cos(a * tau / 5), y + 17 * sin(a * tau / 5), 12, 12, sh(white), 0) for a in range(5)]; oval(c, x, y, 9, 9, sh(gold), 0)
    elif n == 'sc_bus':
        box(c, -60, 560, 360, 800, sh('c8654a'), 60, 6); line(c, [(-20, 560), (270, 560)], sh(gold), 26)
    elif n == 'sc_barber':
        for i, (x, h, col) in enumerate(((20, 300, 'c8503f'), (130, 240, 'e0a23a'), (235, 330, '7f9a6a'))): box(c, x, 1080 - h, 84, h + 40, sh(col), 20, 4); box(c, x + 24, 1030 - h, 36, 60, sh(cream), 6, 4)
    elif n == 'sc_fish':
        box(c, -60, 850, 560, 300, sh('c89058'), 8, 6); [fish(c, 60 + 120 * i, 820 + 12 * (i % 2), 260, sh(FISHC[i]), -1.1 + .12 * i) for i in range(4)]; line(c, [(-60, 950), (500, 950)], sh('8d5433'), 12)
    elif n == 'sc_bedroom':
        box(c, 20, 420, 96, 800, sh('9a6242'), 30, 6); oval(c, 68, 400, 66, 62, sh('b57a48'), 6); poly(c, [(-60, 800), (116, 800), (330, 1100), (-60, 1200)], sh('e6a54a'), 5)
    c.restore()
