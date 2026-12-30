"""Chapter 1, the hook: one clap, ten real seconds under a truck, a cat that does not care."""
from ts_kit import *
G = globals()
PK, Y = 'ts_park:day', 1160            # the road; truck, Ben, ball and cat all stand on this line
TX, BX, CX = 1200, 1200, 1590          # truck centre, Ben, cat under the truck
SHADE = '232a4a'
lerp = lambda a, b, u: a + (b - a) * u


# ---------------------------------------------------------------- numbers of light, cat, truck
def sun(c, n, x, y, s, flat=.6, rot=0, a=1, skew=0):
    """number painted by light, lying on a road or a panel. s = height of the letters in px"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.transform(cairo.Matrix(1, 0, skew, flat, 0, 0))
    halo(c, 0, 0, s * 1.25, s * .95, 'ffc22e', .6 * a)
    c.push_group()
    for i in range(10): label(c, str(n), .035 * s * cos(i * .628), .035 * s * sin(i * .628), s, 'ffab1f')
    label(c, str(n), 0, 0, s, 'fffbd2')
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


FUR = 'ef913d'
def cat_head(c, x, y, d=1, eye=1, look=(0, 0), other=None, tilt=0):
    """eye 0 closed .. 1 open; other = the second eye alone"""
    c.save(); c.translate(x, y); c.scale(d, 1); c.rotate(tilt)
    for j in (-1, 1):
        poly(c, [(j * 41, -5), (j * 38, -41), (j * 10, -20)], FUR); poly(c, [(j * 34, -13), (j * 33, -30), (j * 18, -19)], 'f7b7a0', 0, 1, False)
    oval(c, 0, 0, 46, 28, FUR)
    for j in (-1, 1):
        e = eye if j > 0 or other is None else other
        X, y0 = j * 19, -4
        if e < .14: stroke(c, [(X - 10, y0 + 1), (X - 5, y0 + 5), (X + 5, y0 + 5), (X + 10, y0 + 1)], '3a2838', 2.6)
        else:
            c.save(); c.rectangle(X - 16, y0 + 10 - 21 * min(1, e), 32, 30); c.clip()
            oval(c, X, y0, 10.5, 10, 'fffbef', 2)
            oval(c, X + 4 * look[0], y0 - 1 + 3 * look[1], 4.6, 7, '2f2233', 0); oval(c, X + 4 * look[0] - 1.5, y0 - 4 + 3 * look[1], 1.6, 1.8, 'ffffff', 0)
            c.restore()
            if e < .85: stroke(c, [(X - 11, y0 + 10 - 21 * e), (X + 11, y0 + 10 - 21 * e)], '3a2838', 2.6)
        for i in (0, 1): stroke(c, [(j * 25, 8 + 3 * i), (j * 52, 5 + 8 * i)], '5b3a34', 1.4)
    poly(c, [(-6, 7), (6, 7), (0, 13)], 'ed9388', 1.5)
    stroke(c, [(-9, 15), (-5, 18.5), (0, 14.5), (5, 18.5), (9, 15)], '5b3a34', 1.8)
    c.restore()


def cat_tail(c, pts, w=13):
    q = [pts[0]]
    for i in range(1, len(pts) - 1):
        (a, b), (e, g) = pts[i], pts[i + 1]; m = ((a + e) / 2, (b + g) / 2) if i < len(pts) - 2 else (e, g); s = q[-1]
        q += [((1 - v) ** 2 * s[0] + 2 * v * (1 - v) * a + v * v * m[0], (1 - v) ** 2 * s[1] + 2 * v * (1 - v) * b + v * v * m[1]) for v in (.2, .4, .6, .8, 1)]
    for w_, col in ((w + 5, '7a4726'), (w, FUR)):
        c.save(); c.set_line_join(1); c.set_line_cap(1); stroke(c, q, col, w_); c.restore()


def kitty(c, x, y, k=1, d=1, pose='sit', t=0, eye=None, look=(0, 0), s=0, other=None, u=1):
    """the fat orange cat, same colours and head as T.cat. pose sit | curl | walk (s = way travelled in px at k=1)"""
    if eye is None: eye = 0 if (t % 2.9) > 2.72 else 1
    c.save(); c.translate(x, y); c.scale(k * d, k)
    if pose == 'sit':
        w = 5 * sin(2.6 * t)
        cat_tail(c, [(20, -14), (60, -16), (68 + w, -48), (58 + 2 * w, -66)])
        oval(c, 0, -40, 41, 41, FUR); oval(c, 0, -29, 24, 25, 'fff6e4', 0)
        for j in (-1, 1): oval(c, j * 20, -6, 15, 7, 'fff6e4')
        cat_head(c, 2, -86, 1, eye, look, other)
    elif pose == 'curl':
        b = 1.6 * sin(2.2 * t)
        oval(c, -8, -30 - b / 2, 62, 31 + b, FUR); oval(c, 6, -13, 40, 12, 'fff6e4', 0)
        cat_head(c, 34, -33 - b * .4 - 30 * (1 - u), 1, eye, look, other, .1 * u)
        cat_tail(c, [(-62, -22), (-66, -4), (-20, -3), (lerp(-30, 30, u), -5 - 2 * u), (lerp(-34, 52, u), -10 - 5 * u)], 15)
    else:
        L = 96
        def leg(X, off, col):
            p = (s / L + off) % 1
            a, z = (.3 * L * (1 - 2 * p / .6), 0) if p < .6 else (.3 * L * (2 * (p - .6) / .4 - 1), 9 * sin(pi * (p - .6) / .4))
            stroke(c, [(X, -30), (X + a, -7 - z)], '7a4726', 19); stroke(c, [(X, -30), (X + a, -7 - z)], col, 14)
            oval(c, X + a + 3, -5 - z, 11, 6, 'fff6e4', 2)
        bob = 2 * abs(sin(2 * pi * s / L))
        for X, o, col in ((-30, .5, 'd97f30'), (34, 0, 'd97f30'), (-30, 0, FUR), (34, .5, FUR)): leg(X, o, col)
        w = 7 * sin(3 * t)
        cat_tail(c, [(-46, -56), (-78, -64), (-74 + w, -104), (-62 + 2 * w, -118)])
        oval(c, 0, -49 - bob, 60, 30, FUR); oval(c, 4, -31 - bob, 40, 11, 'fff6e4', 0)
        cat_head(c, 56, -78 - bob, 1, eye, look, other)
    c.restore()


def pigeon(c, x, y, k, d=1, t=0):
    """lives on the roof of the truck and is not impressed"""
    c.save(); c.translate(x, y); c.scale(k * d, k)
    for X in (-3, 6): stroke(c, [(X, -12), (X, 0)], 'e5794c', 3)
    poly(c, [(-20, -26), (-46, -20), (-22, -14)], '8b8fa6', 2); oval(c, 0, -23, 25, 15, 'b9bccd', 2.5); oval(c, -5, -24, 15, 8, '9296ad', 1.5)
    n = 4 * max(0, sin(5 * t)) ** 4
    oval(c, 21 + n, -39, 11, 11, '8b8fa6', 2.5); oval(c, 24 + n, -41, 2.6, 2.6, '2f2233', 0); poly(c, [(31 + n, -41), (41 + n, -37), (30 + n, -34)], 'ffbe4a', 1.5)
    c.restore()


def road_shadow(c, x, y, w, a):
    c.save(); c.translate(x, y); c.scale(1, .075); g = cairo.RadialGradient(0, 0, w * .3, 0, 0, w * .56)
    g.add_color_stop_rgba(0, .1, .12, .25, a); g.add_color_stop_rgba(1, .1, .12, .25, 0); c.set_source(g); c.arc(0, 0, w * .56, 0, 2 * pi); c.fill(); c.restore()


def pickup_front(c, x, y, k):
    """the same red truck from the front; y = under side, tyres 107 lower, like T.pickup"""
    c.save(); c.translate(x, y); c.scale(k, k)
    for j in (-1, 1): box(c, j * 196 - 44, -105, 88, 212, '302b39', 22, 5); [stroke(c, [(j * 196 - 34, -70 + 28 * i), (j * 196 + 34, -80 + 28 * i)], '4d4250', 6) for i in range(7)]
    box(c, -212, -48, 424, 48, '493340', 12, 5)
    poly(c, [(-176, -215), (-142, -394), (142, -394), (176, -215)], 'e05139', 6); poly(c, [(-150, -226), (-124, -374), (124, -374), (150, -226)], '416674', 5)
    for X in (-92, -58, 60): stroke(c, [(X, -240), (X + 46, -362)], '88bcc1', 13)
    for j in (-1, 1): box(c, j * 206 - 22, -286, 44, 60, 'b53832', 12, 4)
    box(c, -238, -224, 476, 176, 'e75a40', 34, 6); box(c, -222, -214, 444, 46, 'f0735a', 20, 0)
    box(c, -130, -160, 260, 92, '493340', 14, 5)
    for i in range(4): stroke(c, [(-116, -144 + 20 * i), (116, -144 + 20 * i)], '8d7f86', 7)
    for j in (-1, 1): oval(c, j * 180, -116, 38, 38, 'fff1b7', 5); oval(c, j * 180 - 9, -126, 12, 12, 'ffffff', 0)
    box(c, -250, -62, 500, 78, 'b8b1a7', 16, 5); stroke(c, [(-230, -48), (230, -48)], 'e4ded4', 8)
    c.restore()


def grips(c, r, *labs): return P.grip(c, r, *labs)


# ---------------------------------------------------------------- Ben and the truck in the world
def hoist(f, lift=1, one=0, reach=0, n=None, x=BX, tx=TX, front=False, jit=0, bird=True, shadow=True, look=None, **over):
    """lift 0..1 both hands from the ground to over his head. one 0..1 lets the front hand go. reach 0..1 he bends down with it."""
    k = f.k(Y); h = K.height('BEN', k)
    pose = P._lift(1, lift, 102)
    if one:
        z = T.ease(reach); o = T.ease(one)
        free = dict(motion_yaw=.12, face_yaw=.6, lean=.23 + .30 * z, root_y=.24 * z, look=(.6, .92),
                    reach={'l': (-.171 + .231 * z, -.965 + .235 * z), 'r': (.262 + .15 * z, -.382 + .29 * z)},
                    elbows={'l': (-.202 + .21 * z, -.791 + .219 * z), 'r': (.27 + .12 * z, -.60 + .25 * z)}, ankles={'l': (-.146, -.039), 'r': (.15, -.039)})
        mix = lambda a, b: {q: (lerp(a[q][0], b[q][0], o), lerp(a[q][1], b[q][1], o)) for q in a}
        for q in ('reach', 'elbows', 'ankles'): pose[q] = mix(pose[q], free[q])
        for q in ('motion_yaw', 'face_yaw', 'root_y'): pose[q] = lerp(pose[q], free[q], o)
        pose['lean'] = free['lean'] * o; pose['look'] = tuple(v * o for v in free['look']); pose['emo'] = 'smile'
        shift = (free['reach']['l'][0] + .171) * h * o
    else: shift = 0
    if look: pose['look'] = look
    pose.update(over)
    U = Y + pose['reach']['l'][1] * h - 5 * k + jit * 3 * sin(61 * f.t)
    X = tx + shift + jit * 2 * sin(47 * f.t)
    air = max(0, min(1, (Y - 107 * k - U) / (.75 * h)))
    if shadow: f.put(Y - 60, lambda c: road_shadow(c, X, Y - 4, 1150 if not front else 480, .62 - .24 * air))
    def body(c):
        (pickup_front if front else T.pickup)(c, X, U, k)
        if bird: pigeon(c, X + (90 if not front else -70) * k, U - 394 * k, k, 1, f.t)
        if n is not None and not front: sun(c, n(f) if callable(n) else n, X - 352 * k, U - 122 * k, 200 * k, .92)
        f.s.rigs['BEN'] = grips(c, P.person(c, 'BEN', x, Y, f.t, 1, k, **pose))
    f.put(Y, body)
    return X, U, k


def puss(f, x=CX, y=Y - 6, **kw):
    f.put(kw.pop('z', y), lambda c: kitty(c, x, y, f.k(Y), t=f.t, **kw))
def ball(f, x, y=Y + 6, z=None):
    k = f.k(Y); r = 28 * k
    def go(c):
        road_shadow(c, x, y, 60 * k, .5)
        c.save(); c.translate(x, y - r); c.rotate((x - 1409) / r); T.ball(c, 0, r, k); c.restore()
    f.put(z or y, go)
def number(f, n, x, y=1196, s=150, a=1, z=Y - 40): f.put(z, lambda c: sun(c, n(f) if callable(n) else n, x, y, s, .5, 0, a, -.25))
def puff(c, x, y, u, k=1):
    """soft dust along the ground"""
    if not 0 < u < 1: return
    for j in (-1, 1):
        for i in range(5):
            r = k * (26 + 58 * u) * (1 - .1 * i); X = x + j * k * (40 + 60 * i * u + 60 * u)
            halo(c, X, y - r * .35, r * 1.5, r * .7, 'fff0d2', .55 * (1 - u) ** 1.3)


# ---------------------------------------------------------------- n1: the clap, the truck, the grin
def door_bg(c, x=960, y=1290, k=4.4):
    grad(c, 0, 0, 1920, 1080, '6fc6ee', 'c9ecd6'); T.pickup(c, x - 130 * k, y, k)
def first_clap(f, c):
    """Ben from the chest up, his OWN two arms (rig reach + elbows). Contact at p = .24, the 10 lights up on the grille with it."""
    hit, k, x = .24, 4.0, 1080
    h = K.height('BEN', k); y = 540 + .742 * h
    if f.p < hit: g = lerp(.155, .043, ramp(f.p, .02, hit) ** 1.5)
    else: g = .043 + .075 * ramp(f.p, hit + .22, 1)
    z = max(0, (f.p - hit) / (1 - hit))
    grad(c, 0, 0, 1920, 1080, '68bfea', 'dbf3dd')
    pickup_front(c, 470, 1100, 5.6)
    if z > 0: sun(c, 10, 480, 454, 266 * (1 + .22 * (1 - ramp(z, 0, .3))), 1)
    if 0 < z < 1:                                  # sparks fly out behind him, never across the face
        for i in range(40):
            b = i * 2.4; q = (150 + 640 * z) * (.8 + .37 * ((i * 7) % 10) / 10); s = 4 + (i * 5) % 11
            oval(c, x + q * cos(b), y - .578 * h + q * sin(b), s, s, 'fff2ae', 0, 1 - z)
    reach = {'l': (-g, -.578), 'r': (g, -.578)}
    elbows = {q: (j * (.192 + .3 * (g - .043)), -.512) for j, q in ((-1, 'l'), (1, 'r'))}
    r = P.person(c, 'BEN', x, y, f.t, k=k, reach=reach, elbows=elbows, arms_front=True, no_shadow=True,
                 emo='focused' if f.p < hit else 'smile', look=(0, .55 * (1 - ramp(z, .1, .35))), face_yaw=0, motion_yaw=0)
    if 0 < z < 1:
        halo(c, x, y - .578 * h, 620, 430, 'ffdb76', .42 * (1 - z) ** 1.5)
    for q in 'lr': P.hands.grasp(c, 'BEN', r, q, 1.4)
    if hit < f.p < hit + .1: rect(c, 0, 0, 1920, 1080, 'fffbe6', .75 * (1 - (f.p - hit) / .1))
def squat(f): hoist(f, .02 + .16 * f.u(.35, 1), front=True, jit=1, x=1200, emo='focused', look=(0, .1), face_yaw=0, motion_yaw=0); number(f, 10, 1200, 1228, 230, z=Y + 60)
def grin(f): hoist(f, .2 + .8 * f.u(.0, .5), front=True, jit=.3, x=1200, emo='smile', mouth=0, look=(0, 0), face_yaw=0, motion_yaw=0)
line(G, 'c01_n1',
 ins(first_clap, pan=(0, 0, .93), push=1.13, shake=.26),
 S(PK, V(1200, 940, 1420), squat, pan=(0, 25, 1.04), push=1.42),
 S(PK, V(1200, 900, 1050), grin, 'close', pan=(0, -175, 1.06), push='fast'),
 cues=['and for', "you're"])


# ---------------------------------------------------------------- n2: ten, nine, eight
def ten(f):
    puss(f, pose='sit', eye=.5, z=Y - 50); ball(f, 1409, z=Y - 50)
    hoist(f, 1, one=f.u(.24, .64), reach=.35*f.u(.64, 1), n=10,
          emo="smile" if f.p < .4 else "focused", look=(.6*f.u(.2,.6), .92*f.u(.3,.8)))
def nine(f):
    hit = .5
    s = 0 if f.p < hit else 330 * (1 - (1 - (f.p - hit) / .5) ** 1.6)
    ball(f, 1409 + s, z=Y - 5)
    hoist(f, 1, 1, .35 + .65 * f.u(0, hit) - .3 * f.u(hit + .1, 1), emo='focused'); number(f, 9, 930, 1172, 140)
def shade_bg(f, c, low=0, right=1):
    """under the truck: cool shade on the road, bright park behind, chassis above, one tyre"""
    grad(c, 0, 0, 1920, 560, 'a9e2f2', 'd9f0b0')
    for i in range(9): oval(c, 120 + i * 230, 500, 190, 150 + 30 * sin(i * 5), ('6fb84f', '86c95a', '5da34a')[i % 3], 0)
    grad(c, 0, 520, 1920, 560, '62637f', '7f8099'); rect(c, 0, 520, 1920, 16, 'fff3d5')
    c.save(); c.translate(960, 800); c.scale(1, .3); g = cairo.RadialGradient(0, 0, 200, 0, 0, 1100); g.add_color_stop_rgba(0, .1, .1, .28, .62); g.add_color_stop_rgba(1, .1, .1, .28, .1); c.set_source(g); c.arc(0, 0, 1100, 0, 2 * pi); c.fill(); c.restore()
    y = 70 + low
    box(c, -100, y - 330, 2120, 330, '493340', 20, 8); box(c, -100, y - 420, 2120, 330, 'c23f33', 20, 8)
    for i in range(8): oval(c, 100 + i * 250, y - 42, 15, 15, '7b6470', 3)
    if right: T.wheel(c, 1730, y + 60, 300)
def eight(f, c):
    shade_bg(f, c); sun(c, 8, 470, 850, 520, .62, 0, 1, -.2)
    bx = -260 + 2700 * (f.p / .42)
    near = max(-1, min(1, (bx - 1060) / 500)) if f.p < .45 else 0
    e = 1 - ramp(f.p, .56, .68) + ramp(f.p, .8, .9)
    road_shadow(c, 1080, 985, 620, .8)
    kitty(c, 1080, 985, 5.1, 1, 'sit', f.t, eye=e, look=(near, .5 if f.p < .42 else 0))
    if bx < 2200:
        r = 28 * 5.1; c.save(); c.translate(bx, 1050 - r); c.rotate(bx / r); T.ball(c, 0, r, 5.1); c.restore()
line(G, 'c01_n2',
 S(PK, V(1200, 728, 1840), ten, 'full', pan=(114, 166, 1.48)),
 S(PK, V(1090, 915, 1120), nine, 'medium', pan=(150, 30, 1.02), push=1.26),
 ins(eight, pan=(-10, 10, 1.0), push=1.20),
 cues=['nine', 'eight'])


# ---------------------------------------------------------------- n3: the cat likes it there
def seven(f):
    puss(f, pose='sit' if f.p < .4 else 'curl', eye=.45 if f.p < .4 else .3 * (1 - f.u(.5, .7)), u=f.u(.4, .62), look=(-.8, 0), z=Y - 2)
    hoist(f, 1, 1, .72 + .22 * abs(sin(3.1 * f.t)), x=1275, tx=1240, emo='sad' if f.p > .35 else 'surprise', mouth=.35 * abs(sin(9 * f.t)) * (f.p > .4), jit=.5)
    number(f, 7 if f.p < .52 else 6, 1780)
def five(f, c):
    low = 90 * f.u(0, 1)
    shade_bg(f, c, low, 0); sun(c, 5 if f.word('please') < .35 else 4, 1570, 850, 400, .62, 0, 1, -.2)
    poke = max(0, sin(pi * 2.2 * max(0, f.p - .3) / .7)) if f.p > .3 else 0
    e = ramp(f.p, .5, .58) - ramp(f.p, .74, .82)
    road_shadow(c, 880, 985, 900, .8)
    kitty(c, 880 + 7 * poke, 985, 5.6, 1, 'curl', f.t, eye=0, other=.55 * e, look=(-1, -.3))
    x = lerp(0, 390, f.u(.08, .34)) + 48 * poke
    arm(c, -160, 330 + low, x, 690, '2879dc', 170); box(c, x - 60, 612, 70, 160, '1b60af', 20, 6); T.hands.ball(c, x + 62, 694, 98)
def three(f):
    s = f.t * 215
    k = f.k(Y)
    puss(f, CX + s, Y + 14, pose='walk', s=s / k, eye=.6, look=(.6, 0)); ball(f, 2120, Y + 12)
    hoist(f, 1, 1, .7 - .35 * f.u(.2, 1), x=1290, tx=1240, emo='happy' if f.p > .45 else 'surprise', look=(.9, .5), jit=.8)
    number(f, 3, 1420, 1212, 170, z=Y - 60)
def two(f):
    w = .60
    q = 1 - f.u(.1, w)
    puss(f, 2050, Y + 14, pose='sit', d=-1, look=(.9, 0)); ball(f, 2160, Y + 12)
    hoist(f, q, n=2, tx=TX, emo='focused', look=(0, .3), jit=.6)
    f.put(Y + 8, lambda c: [puff(c, TX + j * 507, Y + 4, (f.p - w) / .36, 1.2) for j in (-1, 1)])
def one(f, c):
    grad(c, 0, 0, 1920, 640, 'a9e2f2', 'd9f0b0')
    for i in range(9): oval(c, 120 + i * 230, 560, 190, 170 + 30 * sin(i * 5), ('6fb84f', '86c95a', '5da34a')[i % 3], 0)
    grad(c, 0, 640, 1920, 440, '747690', '9a9cb0'); rect(c, 0, 640, 1920, 16, 'fff3d5')
    q = f.u(0, .16); sq = .085 * sin(pi * min(1, f.p / .34)) + .05 * q
    road_shadow(c, 960, 930, 1600, .7)
    s = 470 * max(0, f.t - .3)                                        # and the cat walks straight back under it
    kitty(c, 1980 - s, 900, 3.6, -1, 'walk', f.t, eye=.6, s=s / 3.6, look=(.5, 0))
    rect(c, 0, 0, 1920, 330, 'd84936'); box(c, -40, 280 + 46 * sq * 8, 2000, 60, '493340', 0, 8); box(c, -40, 60, 2000, 26, 'f0735a', 0, 0)
    c.save(); c.translate(700, 955); c.scale(1 + sq, 1 - sq); c.translate(0, -420); T.wheel(c, 0, 0, 420); c.restore()
    c.save(); c.arc(700, 300 + 34 * sq * 8, 480, pi, 2 * pi); c.set_source_rgb(.71, .22, .2); c.set_line_width(56); c.stroke(); c.restore()
    oval(c, 700, 535 + 420 * sq, 235, 235 * (1 - sq), 'cbc4b9', 8); sun(c, 1, 700, 535 + 420 * sq, 400, 1)
    puff(c, 700, 960, f.p / .8, 3.2)
line(G, 'c01_n3',
 S(PK, V(1390, 950, 1040), seven, 'medium', pan=(60, 10, .80)),
 ins(five, pan=(75, 60, 1.0), push=1.12),
 S(PK, V(1550, 935, 1130), three, 'medium', track=lambda u, T_: (1550 + 50 * u, 935)),
 S(PK, V(1350, 720, 1980), two, 'full', pan=(0, 90, 1.04), shake=.60),
 ins(one, pan=(0, 0, 1.05)),
 cues=['five', 'three', 'two', 'one'])


# ---------------------------------------------------------------- n4, r1: lunch
BEN_T, TY = 1290, 1285                 # picnic table in front of the road
def bench_back(f):
    k = f.k(TY)
    f.put(TY - 45, lambda c: (box(c, BEN_T - 330 * k, TY - 96 * k, 660 * k, 26 * k, 'b9683d', 8, 4), [box(c, BEN_T + j * 250 * k - 13, TY - 74 * k, 26, 60 * k, '8c4a30', 4, 4) for j in (-1, 1)]))
def table(f, extra=None):
    k = f.k(TY)
    def go(c):
        y = TY - 176 * k
        for j in (-1, 1): poly(c, [(BEN_T + j * 215 * k, y + 20), (BEN_T + j * 255 * k, y + 20), (BEN_T + j * 315 * k, TY + 20), (BEN_T + j * 270 * k, TY + 20)], '8c4a30', 5)
        box(c, BEN_T - 335 * k, y, 670 * k, 34 * k, 'd98a4f', 9, 5); stroke(c, [(BEN_T - 320 * k, y + 9), (BEN_T + 320 * k, y + 9)], 'f3b277', 6)
        # Gingham drapes to the near bench.
        c.save()
        c.translate(BEN_T, y)
        c.scale(k, k)
        box(c, -337, 0, 674, 116, 'fff1ce', 6, 3)
        for row in range(5):
            for col in range(29):
                shade = ('fff1ce', 'f6b398', 'df6855')[row % 2 + col % 2]
                box(c, -334 + col*23, 3 + row*22, 23, 22, shade, 0, 0)
        c.restore()
        if extra: extra(c, y, k)
        if 'BEN' in f.s.rigs: grips(c, f.s.rigs['BEN'])
        box(c, BEN_T - 330 * k, TY - 66 * k, 660 * k, 30 * k, 'c97a45', 8, 5)
    f.put(TY + 5, go)
def parked(f, n=None, a=1):
    k = f.k(Y)
    def go(c):
        road_shadow(c, TX, Y - 4, 1150, .62); T.pickup(c, TX, Y - 107 * k, k); pigeon(c, TX + 90 * k, Y - 501 * k, k, 1, f.t)
        if n is not None: sun(c, n, TX + 431 * k, Y - 106 * k, 150 * k, 1, 0, a)
    f.put(Y, go)
def eater(f, **kw):
    f.on('BEN', (BEN_T, TY - 20), 'idle', 1, z=TY - 20, **{**dict(motion_yaw=.1, face_yaw=.2, root_y=.1), **kw})
def lunch(c, x, y, k, o=0): T.jar(c, x, y - 72 * k * .55, k * .55, True, o)
def zero(f):
    parked(f, 0, 1 - f.u(.45, .85)); bench_back(f)
    u = f.u(.5, .8)
    eater(f, emo='happy' if f.p < .5 else 'neutral' if f.p < .72 else 'sad', look=(0, .1) if f.p < .5 else (.5, .8), reach={'l': (-.2, -.452), 'r': (.2, -.452)})
    table(f, lambda c, y, k: lunch(c, BEN_T, y, k))
def latch(f, c):
    wood(c); T.jam(c, 900, 560, f.p, 3.42, True)
    y = 1130 - 330 * f.u(.3, .6)
    c.save(); c.translate(1560, y); c.scale(5, 5); cat_head(c, 0, 0, 1, 0 if .72 < f.p < .78 else 1, (-.9, -.5)); c.restore()
def give(f):
    parked(f); bench_back(f)
    eater(f, emo='surprise' if f.p > .5 else 'sad', look=(.9, .1), face_yaw=.5, reach={'l': (-.2, -.452), 'r': (.2, -.452)})
    table(f, lambda c, y, k: kitty(c, BEN_T - 215 * k, y + 4, k, 1, 'sit', f.t, look=(.9, -.1)))
    o = f.u(.5, .62)
    def rosie(c): f.s.rigs['ROSIE'] = P.jam(c, 1660, TY - 10, 0, -1, f.k(TY), True, 'ROSIE', o, **{**f.face('ROSIE', 'ROSIE'), 'emo': 'neutral', 'look': (-.7, .1)})
    f.put(TY - 10, rosie)
line(G, 'c01_n4',
 S(PK, V(1450, 950, 960), zero, 'close', pan=(-10, 0, 1.0), push=1.24), ins(latch), cues=['you'])
line(G, 'c01_r1', S(PK, V(1400, 900, 1280), give, 'medium', pan=(10, 0, 1.05)))


# ---------------------------------------------------------------- n5: the deal, mirrored in the lunch lid
def lid(f, c, inside, x=960, y=540, w=1480, h=800):
    wood(c); box(c, x - w / 2 - 70, y - h / 2 - 70, w + 140, h + 140, 'ce4437', 120, 12); box(c, x - w / 2 - 24, y - h / 2 - 24, w + 48, h + 48, 'fff3cc', 90, 8)
    c.save(); c.new_path(); r = 70
    for X, Y_, a in ((x + w / 2 - r, y - h / 2 + r, -pi / 2), (x + w / 2 - r, y + h / 2 - r, 0), (x - w / 2 + r, y + h / 2 - r, pi / 2), (x - w / 2 + r, y - h / 2 + r, pi)): c.arc(X, Y_, r, a, a + pi / 2)
    c.close_path(); c.clip(); inside(c)
    poly(c, [(x - w * .42, y - h / 2), (x - w * .3, y - h / 2), (x - w * .52, y + h / 2), (x - w * .64, y + h / 2)], 'ffffff', 0, .2, False); c.restore()
def deal(f, c):
    v = f.word('clap'); u = .02 + .35 * clamp((v + .8) / .8) if v < 0 else .37 + .5 * min(1, v / .85)
    lid(f, c, lambda c: (door_bg(c), T.clap(c, 960, 560, u, 2.35, True)))
def tenset(f, c):
    n = 10 - int(10.99 * clamp(f.p / .92))
    lid(f, c, lambda c: (grad(c, 0, 0, 1920, 1080, '6fc6ee', 'c9ecd6'), pickup_front(c, 960, 1010, 3.0), sun(c, n, 960, 660, 400, 1)))
def midnight(f, c):
    def night(c):
        z = 1 + 1.5 * f.u(.3, .95)
        c.save(); c.translate(960, 500); c.scale(z, z); c.translate(-960, -330)
        c.save(); c.translate(-240, -240); A.sky(c, 'night', 900); c.restore()
        for i in range(9): A.house(c, i * 230 - 80, 700 + 40 * sin(3 * i), 240, 420, i, True)
        A.landmark(c, 960, 1150, 1080, lerp(-9, 0, f.u(0, .45))); c.restore()
        d = 60 * f.u(0, .25) + 9 * sin(3 * f.t)
        for j in (-1, 1): T.sleeve(c, 960 + j * 520, 780 + d, 1.0 if j < 0 else pi - 1.0, 88)
    lid(f, c, night)
line(G, 'c01_n5', ins(deal, push=1.22), ins(tenset, pan=(0, 0, 1.0), push=1.20), ins(midnight), cues=['ten', 'then'])


# ---------------------------------------------------------------- n6: the wheel is coming
def leaves(f):
    def go(c):
        for i in range(3):
            v = clamp((f.p - .1 - .2 * i) / .6)
            if v <= 0 or v >= 1: continue
            c.save(); c.translate(900 + 1500 * v, 900 - 620 * v + 90 * sin(6 * v + i)); c.rotate(-.3 + 1.6 * v); s = 1.15
            box(c, -130 * s, -120 * s, 260 * s, 250 * s, 'fff4d9', 16, 5); box(c, -130 * s, -120 * s, 260 * s, 62 * s, 'cc4542', 14, 4)
            label(c, 'WEEK', 0, -88 * s, 44 * s, 'fff7da'); label(c, str(i + 1), 0, 42 * s, 150 * s, '583547'); c.restore()
    f.put(2000, go)

ROLL = 480
def flee(f):
    f.town([(790, 1040), (860, 1000), (930, 1055), (1010, 1015), (1100, 1060), (1180, 1030)], d=1, seed=4, walk='run_scared', emo=lambda i: ('scared', 'shock')[i % 2])
def need(f, c):
    A.sky(c, 'night', 800)
    s = 560 * f.t
    A.wheel(c, -500 + s, 330, 760, s / 760, 0, 1, dict(crowd=True, rosie=False, t=f.t, panic=True))
    rect(c, 0, 905, 1920, 200, '292e52'); rect(c, 0, 905, 1920, 14, 'a998ad')
    v = f.word("you've"); got = v >= 0
    n = 20 if v < 0 else max(10, 20 - int(12 * max(0, v)))
    k = 4.3 + (.5 * ramp(v, .1, .9) if got else 0)
    T.watch(c, 1010, 590, f'{n}.00', k)
line(G, 'c01_n6',
 WHEEL(riders='crowd', pan=(0, 0, 1.1)),
 S('ts_wheel:night+rim', V(1100, 640, 1500), lambda f: None, 'close', track=lambda u, T_: (1100 + 60 * u, 640), live=dict(riders='crowd', lamps=1, rot=lambda f: .16 * f.t, panic=True)),
 S('ts_street:night+side', V(700, 690, 1560), flee, 'wide', shake=.5, track=lambda u, T_: (760 + ROLL * .55 * u, 690), live=dict(riders='crowd', roll=lambda f: 400 + ROLL * f.t)),
 ins(need, transition='out'),
 cues=['a giant', 'is going', "you'll"])
MOVES['c01_n6_a1'].paint = leaves

WAIVE = {'FEET_OFF_FLOOR': {'c01_r1_01', 'c01_n4_01'}}    # the picnic table stands on the grass in front of the road, outside the road zone
