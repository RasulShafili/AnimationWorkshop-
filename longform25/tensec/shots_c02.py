"""Chapter 2, the rules of the ten seconds: mosquito, jam, Omar's stopwatch, midnight, and never clap again."""
from ts_kit import *
G = globals()
KI, GA = 'ts_home:day', 'ts_home:day+garden'
GD, GN = 'ts_home:dusk+garden', 'ts_home:night+garden'
KY, GY = 1130, 1150
lerp = lambda a, b, u: a + (b - a) * u


def bug(c, x, y, s=1, t=0, d=1, sit=False):
    """the mosquito of the whole film"""
    c.save(); c.translate(x, y); c.scale(s * d, s)
    for i in range(3):
        for j in (-1, 1): stroke(c, [(-2 + 7 * i, 4), (-4 + 9 * i + 5 * j, 15), (-4 + 10 * i + 8 * j, 25)], '4b3348', 1.8)
    w = .35 if sit else .55 + .45 * abs(sin(70 * t))
    for j in (0, 1):
        c.save(); c.translate(-2 - 5 * j, -7); c.rotate(-1.05 - .5 * j if not sit else -.45 - .3 * j); oval(c, 19, 0, 20, 7.5 * w + 1, 'eaf7ff', 1.6, .85); c.restore()
    oval(c, -12, 3, 17, 7, '6d4a66', 2)
    for i in range(3): stroke(c, [(-22 + 7 * i, -2), (-22 + 7 * i, 8)], '4b3348', 1.6)
    oval(c, 5, -1, 9, 9, '7d5674', 2); oval(c, 17, 0, 9, 9, '6d4a66', 2); stroke(c, [(24, 3), (41, 12)], '4b3348', 2.4)
    oval(c, 19, -3, 4.6, 5, 'ffffff', 1); oval(c, 20.5, -3, 2, 2.8, '2f2233', 0); stroke(c, [(14, -9), (24, -7)], '4b3348', 2)
    c.restore()


def tiles(c, col='ffd873', edge='fff0bd'):
    grad(c, 0, 0, 1920, 1080, 'ffe08a', col)
    for i in range(9): stroke(c, [(i * 240, 0), (i * 240, 1080)], edge, 9)
    for i in range(6): stroke(c, [(0, i * 210), (1920, i * 210)], edge, 9)


def hold_dial(who='OMAR', hand='l', value='', s=.42):
    def go(c, r):
        x, y = r['hands'][hand]; k = r['h'] / 430
        T.dial(c, x, y - 34 * k, s * k, value, False); P.hands.grasp(c, who, r, hand)
    return go


def stool(c, x, y, k):
    """small round garden table"""
    stroke(c, [(x, y - 150 * k), (x, y)], '8c4a30', 18 * k); stroke(c, [(x - 60 * k, y), (x, y - 34 * k), (x + 60 * k, y)], '8c4a30', 13 * k)
    oval(c, x, y - 158 * k, 150 * k, 22 * k, 'd98a4f', 5)


def bench(c, x, y, k):
    """garden bench, y = ground under its feet"""
    for j in (-1, 1): box(c, x + j * 185 * k - 11 * k, y - 78 * k, 22 * k, 78 * k, '7a4030', 4, 4); box(c, x + j * 170 * k - 8 * k, y - 190 * k, 16 * k, 120 * k, '7a4030', 4, 4)
    for i in range(2): box(c, x - 215 * k, y - (186 - 48 * i) * k, 430 * k, 34 * k, 'cf6f45', 7, 4)
    box(c, x - 225 * k, y - 92 * k, 450 * k, 26 * k, 'e88f58', 7, 4)


# ---------------------------------------------------------------- n1, n2: mosquito, fridge, foot
def tile_bug(f, c):
    tiles(c)
    box(c, -40, 850, 2000, 300, 'c98a54', 0, 8); box(c, -40, 830, 2000, 44, 'f0bd80', 0, 6)
    box(c, 250, 560, 620, 300, 'e2603f', 60, 9); box(c, 300, 600, 520, 40, 'f58a66', 20, 0); oval(c, 800, 770, 32, 32, 'fff3d5', 6)
    up = 80 * ramp(f.p, .62, .68) * (1 - .25 * ramp(f.p, .68, .74))
    c.save(); c.rectangle(0, 0, 1920, 572); c.clip()
    for i in range(2): box(c, 340 + 240 * i, 470 - up, 200, 240, 'e2a75e', 50, 8); box(c, 362 + 240 * i, 492 - up, 156, 200, 'f7d08d', 38, 0)
    c.restore()
    v = ramp(f.p, .0, .5); a = (1 - v)
    x = lerp(2050, 1300, v) + 150 * a * sin(9 * f.t); y = lerp(60, 430, v) + 170 * a * cos(7 * f.t)
    bug(c, x, y, 7, f.t, -1, v > .98)
def miss(f, c):
    tiles(c); hit = .16
    u = .15 + .22 * f.p / hit if f.p < hit else .37 + .6 * ramp(f.p, hit, .95)
    v = ramp(f.p, hit * .6, hit + .22)
    T.clap(c, 960, 600, u, 2.7, True)
    w = max(0, f.p - .4)
    bug(c, 960 + 330 * sin(5 * w), 590 - 320 * v + 60 * sin(11 * w), 5.4, f.t, 1 if cos(5 * w) > 0 else -1)
FX0, FY0 = 1579, 1021                   # his place when the hand is on the fridge handle
def pull(f):
    x, y = lerp(FX0, 1522, f.u(.4, .92)), FY0
    walk = (x - FX0) / ((M.pose('walk', 1, 1, 'BEN')['travel'] - M.pose('walk', 0, 1, 'BEN')['travel']) * K.height('BEN', f.k(y)))   # steps back with the feet
    def go(c):
        f.s.rigs['BEN'] = P.fridge(c, x, y, walk, 1, f.k(y), move='walk', emo='smile' if f.p < .5 else 'shock', look=(.9, -.1) if f.p < .6 else (.2, -.1), lean=-.10 * sin(pi * f.u(.3, .9)))
    f.put(y, go)
def enamel(f, n=None, sink=0, x=1010, y=KY, bugat=None, **kw):
    """Ben holds the whole door like a tray in front of him"""
    k = f.k(y); h = K.height('BEN', k)
    def go(c):
        yy = -.66 + .23 * sink
        r = P.person(c, 'BEN', x, y, f.t, 1, k, **{**dict(emo='shock', motion_yaw=.8, face_yaw=.55, look=(.8, -.1), arms_front=True, root_y=.06 * sink, lean=.05 + .08 * sink, reach={'l': (.20, yy + .1), 'r': (.286, yy)}), **kw})
        X, Y = r['hands']['r']; Y = min(Y, y - 236 * k)
        T.fridge(c, X, Y, k, 1)
        if n is not None: sun(c, n(f) if callable(n) else n, X + 68 * k, Y + 70 * k, 190 * k, 1 if n(f) else .55)
        f.s.rigs['BEN'] = P.grip(c, r, 'l', 'r')
        if bugat is not None:
            v = bugat; bug(c, X + 84 * k + 420 * (1 - v), Y - 224 * k - 27 - 210 * (1 - v) + 40 * (1 - v) * sin(8 * f.t), 1.15, f.t, -1, v > .99)
    f.put(y, go)
def sun(c, n, x, y, s, a=1):
    halo(c, x, y, s * 1.2, s, 'ffc22e', .6 * a); c.push_group()
    for i in range(10): label(c, str(n), x + .035 * s * cos(i * .628), y + .035 * s * sin(i * .628), s, 'ffab1f')
    label(c, str(n), x, y, s, 'fffbd2'); c.pop_group_to_source(); c.paint_with_alpha(a)
def tray(f): enamel(f, emo='shock' if f.p < .45 else 'sad', bugat=f.u(.25, .6))
def heavy(f):
    n = lambda f: max(0, 3 - int(4 * f.p / .62))
    enamel(f, n, f.u(.58, .74) , emo='surprise' if f.p < .6 else 'scared')
def foot(f, c):
    tiles(c, 'f4c46a'); grad(c, 0, 620, 1920, 460, 'e4bb86', 'f3d6a6')
    for i in range(-3, 6): stroke(c, [(960 + i * 260, 620), (960 + i * 460, 1080)], 'c99a64', 6)
    hit = .22; v = min(1, f.p / hit) ** 2; sq = .3 * sin(pi * ramp(f.p, hit, hit + .2)) + .22 * (f.p > hit)
    x, y = 760, 960
    stroke(c, [(x - 90, -40), (x - 80, y - 130)], '51394a', 214); stroke(c, [(x - 90, -40), (x - 80, y - 130)], '413e52', 196)
    c.save(); c.translate(x, y); c.scale(1 + .25 * sq, 1 - .55 * sq)
    box(c, -210, -190, 520, 190, 'fff9f2', 86, 9); box(c, -220, -46, 545, 46, 'c9c5d4', 20, 7)
    for i in range(3): stroke(c, [(20 + 52 * i, -178), (66 + 52 * i, -132)], '3f7fe0', 15)
    c.restore()
    w = .5 + .5 * sin(26 * f.t) if f.p > .5 else 0
    top = lerp(-900, 0, v) - 26 * abs(sin(9 * (f.p - hit))) * (hit < f.p < hit + .3)
    yb = y - 190 * (1 - .55 * sq) + 12
    c.save(); c.translate(x + 150, yb + top); c.rotate(.06)
    box(c, -60, -1200, 640, 1200, '88b7ae', 60, 10); box(c, -40, -1200, 580, 1180, 'd5f2df', 46, 6); box(c, 10, -520, 52, 420, '7f9394', 24, 6); c.restore()
    for i in range(3):
        if f.p > hit: a = 3.0 + .42 * i; R = 330 + 22 * w; stroke(c, [(x + R * cos(a), y - 90 + R * sin(a) * .8), (x + (R + 90) * cos(a), y - 90 + (R + 90) * sin(a) * .8)], 'e2503c', 15)
def today(f):
    x, y = 1010, KY; k = f.k(y); h = K.height('BEN', k)
    f.put(y - 4, lambda c: (c.save(), c.translate(x + 330 * k, y - 26 * k), c.rotate(pi / 2), T.fridge(c, 0, 0, k, 1), c.restore()))
    hop = abs(sin(8.5 * f.t)) * (1 - f.u(.45, .7))
    f.on('BEN', (x, y), 'idle', 1, emo='cry' if f.p < .5 else 'sad', root_y=-.03 * hop, look=(.7, .4) if f.p < .6 else (0, 0), reach={'l': (-.17, -.44), 'r': (.2, -.42)}, ankles={'l': (-.07, -.039), 'r': (.11, -.10 - .03 * hop)} if f.p < .62 else {'l': (-.07, -.039), 'r': (.08, -.039)})
    f.put(y + 4, lambda c: bug(c, x + 330 * k + 40, y - 76 * k, 1.15, f.t, -1, True))
line(G, 'c02_n1',
 ins(tile_bug, pan=(120, -20, 1.12), transition='in'), ins(miss, shake=.17),
 S(KI, V(1500, 800, 800), pull, pan=(60, 10, .84), live=dict(door=False)),
 S(KI, V(1150, 770, 1400), tray, 'full', pan=(20, 0, 1.04), live=dict(door=False)),
 cues=['you clap', 'then you', 'the whole'])
line(G, 'c02_n2',
 S(KI, V(1110, 845, 1020), heavy, 'medium', pan=(0, 30, 1.03), live=dict(door=False)),
 ins(foot, shake=.23),
 S(KI, V(1120, 860, 1040), today, 'medium', pan=(0, -10, 1.05), live=dict(door=False)),
 cues=['it lands', 'and that'])


# ---------------------------------------------------------------- n3: jam
def twist(f):
    """breakfast: he has given up, she does it without looking up from her toast"""
    f.sit('BEN', 'end_r', 'table', d=-1, over=dict(emo='sad' if f.p < .74 else 'surprise', look=(-.9, .1), face_yaw=-.5))
    o = f.u(.70, .80)
    def jar(c, r):
        x, y = r["hands"]["l"]; k = f.k(1052) * .48
        # Anchor the glass to her left hand, track the cap with her right.
        T.jar(c, x + 66*k, y - 22*k, k, opened=30)
        c.save()
        c.translate(x + 66*k + 145*k*o, y - (104 + 26*o)*k)
        c.scale(k, k)
        box(c, -75, -18, 150, 36, 'ffb72a', 8, 5)
        for i in range(-61, 62, 15):
            stroke(c, [(i, -10), (i, 8)], 'bf672b', 4)
        c.restore()
        P.grip(c, r)
    f.sit('ROSIE', 'table_l', 'table', d=1, over=dict(emo='neutral', look=(-.1, 1), face_yaw=.05, reach={'l': (-.075, -.36), "r": (.065 + .155 * o, -.492 - .035 * o)}, arms_front=True), after=jar)
line(G, 'c02_n3', JAM(), S(KI, V(1800, 830, 1080), twist, 'medium', pan=(-40, 0, 1.08)), cues=['in your'])


# ---------------------------------------------------------------- n4, o1: Omar and the stopwatch
def beam(f):
    f.on('OMAR', (1300, GY), 'idle', -1, emo='happy' if f.p > .35 else 'smile', look=(-.2, .2), face_yaw=-.12, cord=False,
         reach={'l': (-.235, -.60 - .07 * f.u(.05, .3)), 'r': (.2, -.42)}, after=hold_dial())
def thing(c, i, x, y, k):
    """seven heavy things, y = under side"""
    if i in (0, 3): bench(c, x, y, k)
    elif i == 1:
        poly(c, [(x - 190 * k, y), (x - 215 * k, y - 110 * k), (x - 120 * k, y - 220 * k), (x + 60 * k, y - 240 * k), (x + 200 * k, y - 140 * k), (x + 185 * k, y)], '9a93a3', 7); poly(c, [(x - 120 * k, y - 205 * k), (x + 50 * k, y - 225 * k), (x - 10 * k, y - 150 * k)], 'c3bdc9', 0)
    elif i == 2:
        box(c, x - 210 * k, y - 160 * k, 420 * k, 140 * k, 'fff9f2', 60 * k, 6); box(c, x - 235 * k, y - 175 * k, 470 * k, 34 * k, 'f2c9d3', 16 * k, 5); [box(c, x + j * 130 * k - 14, y - 26 * k, 28, 26 * k, 'ffc553', 6, 4) for j in (-1, 1)]
    elif i == 4:
        box(c, x - 150 * k, y - 230 * k, 300 * k, 230 * k, 'd9764a', 6, 6); poly(c, [(x - 190 * k, y - 225 * k), (x, y - 350 * k), (x + 190 * k, y - 225 * k)], 'b74657', 6); oval(c, x, y - 90 * k, 62 * k, 80 * k, '4a2d3c', 5); label(c, 'REX', x, y - 196 * k, 40 * k, 'fff3d5')
    elif i == 5: OB.piano(c, x, y, K.PPM * k, d=1)
    else: OB.car(c, x, y, K.PPM * k, view='side', d=1, colour='red')
def week(f):
    m = min(3, int(4 * f.p)); q = (4 * f.p) % 1; i = (0, 1, 4, 6)[m]; k = f.k(GY); h = K.height('BEN', k); x = 1000
    tint = ('ffffff', 'ffb35c', '7fa6ff', 'ff9ac0')[i % 4]
    f.put(12, lambda c: rect(c, 0, 0, 2400, 1350, tint, .16 if i % 4 else 0))
    z = .72 + .28 * ramp(q, 0, .5)
    pose = P._lift(1, z, 60); pose.update(emo='happy')
    def go(c):
        thing(c, i, x, GY + pose['reach']['l'][1] * h + 4, k); f.s.rigs['BEN'] = P.grip(c, P.person(c, 'BEN', x, GY, f.t, 1, k, **pose))
    f.put(GY, go)
    f.on('OMAR', (1610, GY + 10), 'idle', -1, emo='happy', look=(-.8, -.4), cord=False, reach={'l': (-.22, -.62), 'r': (.17, -.42)}, after=hold_dial())
    def sign(c):
        box(c, 1850, 840, 20, 330, '8c4a30', 4, 5); box(c, 1740, 690, 240, 210, 'fff4d9', 16, 6); box(c, 1740, 690, 240, 66, 'cc4542', 14, 5)
        label(c, 'DAY', 1860, 732, 48, 'fff7da'); label(c, str(2 * m + 1), 1860, 848, 120, '583547')
        if q < .3: poly(c, [(1744, 756), (1976, 756), (1976 - 60 * q, 756 - 170 * (1 - q)), (1744 + 60 * q, 756 - 170 * (1 - q))], 'fffaf0', 5)
    f.put(GY - 60, sign)
line(G, 'c02_n4', WATCH(lambda f: f'{max(0, f.word("stopwatch")):.2f}', push=1.22),
 S(GA, V(1280, 770, 860), beam, 'close', push='fast'), S(GA, V(1370, 730, 1600), week, 'wide', pan=(0, -10, 1.04)), cues=["he's been", 'he tests'])
def taps(f, c):
    blur(c, '195250', '98bc7d')
    a = max(abs(sin(pi * 3.2 * f.p)) ** 3 if .1 < f.p < .73 else 0, 0)
    T.watch(c, 900, 540, '10.00', 4.2)
    x, y = lerp(1500, 1190, a), lerp(760, 660, a)
    arm(c, 2100, 1050, x + 90, y + 60, '3f9a55', 190); T.hands.ball(c, x, y, 112, 'OMAR')
def bow(f):
    u = f.u(.35, .6) - f.u(.8, .96)
    f.on('OMAR', (1300, GY), 'talk', -1, emo='smile', look=(-.4, .3 + .5 * u), face_yaw=-.3, lean=-.34 * u, cord=False, mouth=.4 * abs(sin(11 * f.t)) if f.p < .7 else 0,
         reach={'l': (-.255, -.60), 'r': (.03, -.50)}, after=hold_dial(value='10.00'))
line(G, 'c02_o1', ins(taps, dlg=False), S(GA, V(1240, 785, 800), bow, 'close', pan=(0, 0, 1.05)), cues=['i even'])


# ---------------------------------------------------------------- n5: your own clap, once a day, midnight
BXG = 1150
def tug(f, lift, x=BXG, strain=0, **kw):
    """Ben at the garden bench. lift 0..1 = the bench in the air"""
    k = f.k(GY); h = K.height('BEN', k); p = P._lift(1, lift, 66); j = 2.5 * sin(55 * f.t) * strain
    p.update(emo='focused', look=(0, .3)); p.update(kw)
    def go(c):
        bench(c, x, GY + p['reach']['l'][1] * h + 66 * k + (j if lift else 0), k); f.s.rigs['BEN'] = P.grip(c, P.person(c, 'BEN', x + j, GY, f.t, 1, k, **p))
    f.put(GY, go)
def clapper(f, who, x, y, on, d=1, **kw):
    f.on(who, (x, y), 'clap' if on else 'idle', d, **kw)
def dust(f, x, y, u):
    def go(c):
        if not 0 < u < 1: return
        halo(c, x, y, 330 * (.3 + u), 250 * (.3 + u), 'ffdb76', .8 * (1 - u))
        for r in (150, 215): c.new_path(); c.arc(x, y, 40 + r * u, 0, 2 * pi); c.set_source_rgba(1, .93, .6, 1 - u); c.set_line_width(7); c.stroke()
    f.put(GY + 40, go)
def up(f, u, g):
    """between the squat at the bench (u = 0) and standing with the hands g apart at the chest (u = 1)"""
    k = f.k(GY); q = lambda a, b: {l: (j * lerp(a[0], b[0], u), lerp(a[1], b[1], u)) for j, l in zip((-1, 1), 'lr')}
    f.put(GY - 2, lambda c: bench(c, BXG, GY, k))
    z0 = P._lift(1, 0, 66); A0, E0 = z0['reach']['r'], z0['elbows']['r']
    f.on('BEN', (BXG, GY), 'idle', 1, emo='confident' if u > .5 else 'focused', motion_yaw=0, face_yaw=0, arms_front=True, root_y=.19 * (1 - u), look=(0, .3 * (1 - u)),
         reach=q(A0, (g, -.53)), elbows=q(E0, (.19, -.47)), ankles=q((.161, -.039), (.07, -.039)), z=GY)
def own(f):
    clapper(f, 'OMAR', 1560, GY + 10, f.p < .42, -1, emo='smile' if f.p < .42 else 'surprise', look=(-.9, .1), cord=True)
    k = f.k(GY); h = K.height('BEN', k)
    if f.p < .34: tug(f, 0, strain=1, emo='focused')
    elif f.p < .62:
        up(f, ramp(f.p, .34, .43) - ramp(f.p, .54, .62), .17 * (1 - ramp(f.p, .42, .50)) + .034 + .14 * ramp(f.p, .53, .57))
        dust(f, BXG, GY - .53 * h, (f.p - .5) / .2)
    else: tug(f, ramp(f.p, .62, .80), emo='happy')
def dry(f):
    k = f.k(GY)
    f.on('OMAR', (1560, GY + 10), 'idle', -1, emo='neutral', look=(-.9, .2), cord=False, reach={'l': (-.22, -.6), 'r': (.17, -.42)}, after=hold_dial())
    if f.p < .52:
        a = abs(sin(pi * min(f.p, .40) / .20)); up(f, 1 - ramp(f.p, .42, .52), .035 + .12 * a)
    else: tug(f, 0, strain=1, emo='focused' if f.p < .7 else 'sad')
def twelve(f, c):
    grad(c, 0, 0, 1920, 1080, '141a44', '3a3466'); halo(c, 960, 380, 1200, 800, 'ffc45e', .55); wood_night(c)
    v = f.word('midnight'); on = v >= .25
    if on: halo(c, 960, 430, 900, 640, 'ffdb76', .9 * ramp(v, .3, .8) * (.8 + .2 * sin(6 * f.t)))
    T.watch(c, 960, 430, '00:00' if on else '23:59', 3.6, True)
    e = ramp(v, .25, .5)
    box(c, 690, 800, 540, 200, 'fff4d9', 26, 9); box(c, 690, 800, 170, 200, 'cc4542', 26, 8); label(c, 'JULY', 775, 900, 62, 'fff7da')
    c.save(); c.rectangle(866, 806, 358, 188); c.clip()
    label(c, '8', 1045, 930 - 190 * e, 150, '583547'); label(c, '9', 1045, 1120 - 190 * e, 150, 'cc4542'); c.restore()
    b = f.word('back') if f.p > .3 else -1
    if on:
        g = ramp(v, .3, .8)
        for i in range(26):
            u = (f.t * .5 + i * .137) % 1; oval(c, 960 + (300 + 430 * u) * cos(i * 2.4), 430 + (210 + 300 * u) * sin(i * 2.4), 6, 6, 'fff2ae', 0, g * (1 - u))
def wood_night(c):
    c.save(); c.push_group(); wood(c, '5d3a4a', '8a5a4a'); c.pop_group_to_source(); c.rectangle(0, 700, 1920, 380); c.fill(); c.restore(); rect(c, 0, 690, 1920, 16, 'c98a5a')
line(G, 'c02_n5',
 S(GA, V(1320, 800, 1260), own, 'medium', pan=(-30, -30, 1.03)),
 S(GD, V(1300, 850, 1180), dry, 'full', pan=(20, 0, 1.05)),
 ins(twelve, pan=(0, 0, 1.08)), cues=['it works', 'and at'])


# ---------------------------------------------------------------- n6: twenty seconds? and three nights of Omar
def plan(f, c):
    grad(c, 0, 0, 1920, 1080, '3b2f4a', 'a8694f'); halo(c, 960, 380, 1300, 900, 'ffcf7a', .5)
    c.save(); c.translate(960, 540); c.rotate(-.03); box(c, -800, -470, 1600, 1000, 'fff7e2', 14, 8)
    for i in range(1, 9): stroke(c, [(-780, -470 + 110 * i), (780, -470 + 110 * i)], 'c9dcec', 3)
    ink = '3f5a9c'
    c.new_path(); c.arc(0, -150, 165, 0, 2 * pi); c.set_source_rgb(.25, .35, .61); c.set_line_width(10); c.stroke(); label(c, '12', 0, -260, 62, ink); stroke(c, [(0, -150), (0, -225)], ink, 14); stroke(c, [(0, -150), (0, -205)], ink, 18)
    def pair(x, a):
        if a <= 0: return
        c.push_group()
        for j in (-1, 1): oval(c, x + j * 52, -140, 48, 48, 'ffdbb5', 7); stroke(c, [(x + j * 100, -110), (x + j * 175, -60)], '2879dc', 40)
        for i in range(5): stroke(c, [(x - 60 + 30 * i, -215 - 14 * (2 - abs(i - 2))), (x - 76 + 38 * i, -255 - 18 * (2 - abs(i - 2)))], 'ffab1f', 9)
        label(c, '10', x, 90, 170, ink); c.pop_group_to_source(); c.paint_with_alpha(a)
    a, b, e = (ramp(f.word(w), 0, .25) for w in ('before', 'again', 'after'))
    pair(-500, a); pair(500, b); label(c, '+', 0, 130, 150, ink) if b > 0 else None
    if e > 0: c.push_group(); label(c, '= 20 !', 0, 330, 210, 'cc4542'); stroke(c, [(-330, 440), (-60, 455), (330, 432)], 'cc4542', 14); c.pop_group_to_source(); c.paint_with_alpha(e)
    c.restore()
    px, py = (lerp(560, 500, a), lerp(760, 690, a)) if b <= 0 else (lerp(500, 1540, b), 690) if e <= 0 else (lerp(1540, 1390, e), lerp(690, 960, e))
    py += 10 * sin(24 * f.t); px += 12 * sin(19 * f.t)
    c.save(); c.translate(px, py); c.rotate(.6); box(c, -14, -260, 28, 230, 'ffb72a', 5, 5); poly(c, [(-14, -32), (14, -32), (0, 0)], 'f0d0a0', 4); c.restore()
    arm(c, 1980, 1240, px + 190, py - 60, '3f9a55', 170); T.hands.ball(c, px + 105, py - 135, 96, 'OMAR')
def lean_in(f):
    k = f.k(GY); x = 1120
    f.put(GY, lambda c: (stool(c, x, GY, k), T.dial(c, x, GY - 200 * k, .5 * k, '23:59', True)))
    g = lerp(.17, .06, f.u(.1, .9))
    f.on('BEN', (x - 235, GY - 6), 'idle', 1, emo='focused', lean=.14, face_yaw=.45, look=(.7, .7), arms_front=True, reach={'l': (.10 - g, -.60), 'r': (.10 + g, -.60)})
    f.on('OMAR', (x + 240, GY - 6), 'idle', -1, emo='happy', lean=-.16, look=(-.8, .5), face_yaw=-.4, blink=0, cord=False, reach={'l': (-.21, -.62), 'r': (.12, -.45)}, after=hold_dial())
def sleepy(f):
    n = min(2, int(3 * f.p)); q = 3 * f.p - n; k = f.k(GY + 60); x = 1180; y = GY + 60
    s = f.u() * 0
    pose = [dict(emo='smile', face_roll=-.05 - .16 * ramp(q, .3, 1), blink=1 if q > .55 else 0, lean=0),
            dict(emo='neutral', face_roll=-.32, blink=1, lean=-.22, root_y=.05, mouth=.18),
            dict(emo='neutral', face_roll=-.85, blink=1, lean=-.20, root_y=.284, elbows={"l": (-.15,-.41), "r": (.075,-.41)}, mouth=.25 + .1 * sin(5 * f.t), reach={'l': (-.33, -.408), 'r': (.21, -.408)})][n]
    f.on('OMAR', (x + 40, y - 20), 'idle', -1, t=f.t, face_yaw=-.15, cord=True, look=(0, .4), z=y - 20, **{**dict(reach={'l': (-.26, -.41), 'r': (.2, -.41)}), **pose})
    f.on('BEN', (x - 330, y - 24), 'idle', 1, emo='neutral' if n < 2 else 'sad', look=(.9, .2) if q < .6 or n < 2 else (0, 0), face_yaw=.4, reach={'l': (-.18, -.42), 'r': (.2, -.42)})
    def desk(c):
        Y_ = y - .40 * K.height('OMAR', k)
        box(c, x - 470 * k, Y_, 830 * k, 34 * k, 'c98a5a', 9, 5); [box(c, x + j * 330 * k - 60 * k, Y_ + 34 * k, 28 * k, y - Y_, '7a4b3a', 4, 5) for j in (-1, 1)]
        box(c, x + 170 * k, Y_ - 138 * k, 150 * k, 138 * k, 'fff4d9', 8, 5); label(c, 'NIGHT', x + 245 * k, Y_ - 104 * k, 36 * k, 'cc4542'); label(c, str(n + 1), x + 245 * k, Y_ - 36 * k, 78 * k, '583547')
    f.put(y, desk)
    def zs(c):
        for i in range(n + 1):
            u = (f.t * .45 + i * .33) % 1
            if n or q > .6: label(c, 'Z', x + 130 * k + 90 * u + 26 * i, y - .86 * K.height('OMAR', k) - 170 * u, 34 + 44 * u, 'fff3d5')
    f.put(y + 9, zs)
line(G, 'c02_n6', ins(plan, pan=(0, 0, 1.03)), S(GN, V(1120, 880, 1150), lean_in, 'medium', pan=(0, -40, 1.02), push=1.3),
 S(GN, V(1130, 830, 1020), sleepy, 'close', pan=(20, 0, 1.03)), cues=['omar really', "he's fallen"])


# ---------------------------------------------------------------- n7: never clap again
def almost(f):
    x, y = 1290, KY - 60; k = f.k(y); h = K.height('BEN', k)
    a = f.u(.08, .2); g = .19 * (1 - a) + .085
    bx = x + 12 * sin(4 * f.t); by = y - .60 * h + 8 * sin(9 * f.t)
    f.on('BEN', (x, y), 'idle', 1, emo='focused' if f.p < .25 else 'shock', motion_yaw=0, face_yaw=.05, look=(0, .8) if f.p < .3 else (.9, -.1), arms_front=True, reach={'l': (-g, -.60), 'r': (g, -.60)})
    f.put(y + 5, lambda c: bug(c, bx, by, 1.25, f.t, 1))
def calendar(f, c):
    """one little clap = one whole day"""
    tiles(c); box(c, 420, 90, 1080, 1100, 'fff4d9', 26, 10); box(c, 420, 90, 1080, 200, 'cc4542', 26, 9); label(c, 'JULY', 960, 194, 130, 'fff7da')
    v = f.word('whole')
    for i in range(31):
        x = 520 + i % 7 * 147; y = 370 + i // 7 * 140; me = i == 9
        box(c, x - 62, y - 58, 124, 116, 'ffd36b' if me else 'f6ead0', 14, 4); label(c, str(i + 1), x, y + 16, 66, '583547')
    x, y = 520 + 2 * 147, 370 + 140; u = ramp(v, 0, .45)
    if u > 0:
        stroke(c, [(x - 62, y - 56), (x - 62 + 124 * min(1, 2 * u), y - 56 + 112 * min(1, 2 * u))], 'cb3327', 20)
        if u > .5: stroke(c, [(x + 62, y - 56), (x + 62 - 124 * (2 * u - 1), y - 56 + 112 * (2 * u - 1))], 'cb3327', 20)
    bug(c, 1330 + 40 * sin(3 * f.t), 170 + 20 * sin(7 * f.t), 3.2, f.t, -1)
def guitar(c):
    """the guitarist's back in front of us"""
    x = 1640
    stroke(c, [(x, 1180), (x, 560)], '2a1a38', 420); oval(c, x - 10, 280, 190, 210, '2a1a38', 0)
    for i in range(7): oval(c, x - 150 + 50 * i, 130 + 22 * abs(i - 3), 62, 62, '3a2348', 0)
    c.save(); c.translate(x - 200, 860); c.rotate(-.42); box(c, -760, -34, 700, 68, '6b3a2c', 10, 7); box(c, -880, -56, 140, 112, '8c4a30', 16, 7)
    for i in range(4): stroke(c, [(-870, -20 + 13 * i), (60, -20 + 13 * i)], 'f3d9a0', 3)
    oval(c, 60, 0, 210, 170, 'd9653a', 9); oval(c, 260, 10, 240, 210, 'd9653a', 9); oval(c, 130, 0, 70, 70, '3a2030', 8); c.restore()
    stroke(c, [(x - 160, 640), (x - 330, 800), (x - 190, 880)], '2a1a38', 110); T.hands.ball(c, x - 170, 880, 66, 'c98a62')
def concert(f):
    """everybody claps, he sits on his hands"""
    f.sit('BEN', 'front', 'sofa', d=1, over=dict(emo='sad' if f.p > .4 else 'smile', motion_yaw=0, look=(.6 - 1.2 * f.u(.5, .8), -.1), mouth=0, reach={'l': (-.105, -.215), 'r': (.105, -.215)}))
def party(f):
    f.sit('BEN', 'end_r', 'table', d=-1, over=dict(emo='sad', look=(-.8, .2), face_yaw=-.4, mouth=0, reach={'l': (-.12, -.22), 'r': (.12, -.22)}))
    r = {q: (a, b + .16) for q, (a, b) in M.clap(f.t, 1, 'ROSIE')['reach'].items()}
    f.sit('ROSIE', 'table_l', 'table', d=1, over=dict(emo='happy', mouth=.7, look=(.5, .4), face_yaw=.3, reach=r, arms_front=True))
    def cake(c):
        x, y = 1850, 930
        box(c, x - 78, y - 62, 156, 64, 'ffd9e6', 12, 4); box(c, x - 78, y - 66, 156, 24, 'f06f9c', 12, 4); [oval(c, x - 60 + 30 * i, y - 40, 14, 15, 'f06f9c', 0) for i in range(5)]
        for i in range(4):
            X = x - 48 + 32 * i; box(c, X - 5, y - 104, 10, 40, ('7fc4d8', 'ffd36b')[i % 2], 3, 2)
            if f.p < .16: oval(c, X, y - 116, 7, 13, 'ffb52a', 2); halo(c, X, y - 116, 50, 50, 'ffcf5a', .6)
            else: u = (f.t * .6 + i * .2) % 1; halo(c, X + 9 * sin(5 * u + i), y - 116 - 80 * u, 20 + 16 * u, 22 + 14 * u, 'f3eee6', .55 * (1 - u))
    f.put(1060, cake)
    def hats(c):
        for w, col in (('BEN', 'ffb72a'), ('ROSIE', '57b894')):
            if w in f.s.rigs: x, y, R = f.s.rigs[w]['head']; poly(c, [(x - .42 * R, y - .86 * R), (x + .42 * R, y - .86 * R), (x, y - 1.85 * R)], col, 4); oval(c, x, y - 1.88 * R, .16 * R, .16 * R, 'fff3d5', 3)
        for i in range(26): X = 1320 + (i * 173) % 960; Y_ = 430 + ((i * 97 + 260 * f.t) % 560); c.save(); c.translate(X, Y_); c.rotate(3 * f.t + i); box(c, -9, -5, 18, 10, ('ef6370', '57b894', 'ffc553', 'b98be0')[i % 4], 1, 0); c.restore()
    f.put(1300, hats)
def brow(f):
    x, y = 1290, KY - 60; q = {}
    land = f.u(.0, .3)
    def fly(c, r):
        X, Y_, R = r['head']; a = 1 - land
        bug(c, X + 260 * a * cos(6 * f.t) - 2, Y_ + .16 * R - 190 * a, .0085 * R, f.t, -1, land > .98)
    j = .012 * sin(40 * f.t) * (f.p > .6)
    f.on('BEN', (x, y), 'idle', 1, emo='focused' if f.p > .3 else 'surprise', motion_yaw=0, face_yaw=0, look=(0, .75) if f.p > .22 else (.5, -.6), mouth=0, arms_front=True, reach={'l': (-.21 + .03 * f.u(.3, .8) + j, -.60), 'r': (.21 - .03 * f.u(.3, .8) + j, -.60)}, after=fly)
line(G, 'c02_n7',
 S(KI, V(1290, 800, 720), almost, 'close', pan=(0, 0, 1.06)), ins(calendar, push=1.12, pan=(0, -70, 1.0)),
 S('ts_stage:night+full', V(1061, 930, 1250), concert, 'medium', live=dict(applause=1), parallax=guitar, pan=(-60, 0, 1.05)),
 S(KI, V(1800, 820, 1080), party, 'medium', pan=(0, 0, 1.05)),
 S(KI, V(1290, 745, 640), brow, 'close', push=1.3),
 cues=['one little', 'so you', "you can't clap at a birthday", "you can't even"])


# ---------------------------------------------------------------- n8, r1, b1, n9: pockets in July
def notebook(c, r, hand='l', pen='r', t=0):
    x, y = r['hands'][hand]; k = r['h'] / 400
    c.save(); c.translate(x, y - 26 * k); c.rotate(-.08); c.scale(k, k); box(c, -52, -44, 104, 78, 'ffb72a', 7, 4); label(c, 'JOKES', 0, -6, 25, '7a2f48'); c.restore()
    P.hands.grasp(c, r['who'], r, hand); X, Y_ = r['hands'][pen]
    c.save(); c.translate(X, Y_); c.rotate(-.5 + .2 * sin(22 * t)); box(c, -4 * k, -44 * k, 8 * k, 52 * k, 'e2503c', 2, 2); c.restore(); P.hands.grasp(c, r['who'], r, pen)
def pock(f, x, y, d=1, z=None, sweat=0, **kw):
    def go(c):
        r = f.s.rigs['BEN'] = P.pockets(c, x, y, f.t, d, f.k(y), 1, **kw)
        if sweat:
            X, Y_, R = r['head']
            for i in range(4):
                u = (f.t * .42 + i * .27) % 1; sx = X + (-.80, .82, -.90, .70)[i] * R; sy = Y_ + R * ((-.30, -.25, 0, -.45)[i] + .7 * u)
                oval(c, sx, sy, .055 * R, .085 * R, '8fdcf5', 2, min(1, 4 * (1 - u))); oval(c, sx - .015 * R, sy - .02 * R, .015 * R, .02 * R, 'ffffff', 0, .9)
    f.put(z or y, go)
def studies(f):
    y = GY; wr = f.p > .55
    w = .03 * sin(24 * f.t) if wr else 0
    f.on('ROSIE', (1420, y - 40), 'idle', -1, emo='surprise' if f.p < .5 else 'smile', look=(-.75, .8) if not wr else (-.2, 1), face_yaw=-.4 if not wr else -.1,
         face_roll=-.14 * sin(pi * f.u(.05, .55)), reach={'l': (-.13, -.50), 'r': (-.02 + w, -.56) if wr else (.16, -.53)}, elbows={'l': (-.17, -.42), 'r': (.19, -.42)}, arms_front=True, after=lambda c, r: notebook(c, r, t=f.t if wr else 0))
    pock(f, 960, y + 30, 1, emo='neutral', look=(.8 if f.p < .5 else -.6, -.2), face_yaw=.45 if f.p < .5 else -.25)
def ask(f):
    f.on('ROSIE', (1450, GY - 10), 'talk', -1, emo='neutral', lean=-.13 * f.u(0, .5), look=(-.8, .7), face_yaw=-.45, reach={'l': (-.17, -.48), 'r': (.14, -.46)}, after=lambda c, r: notebook(c, r))
    pock(f, 1000, GY, 1, emo='neutral', look=(.8, .1), sweat=1)
def very(f): pock(f, 1000, GY, 1, emo='neutral', look=(.35, 0), face_yaw=.2, sweat=1, mouth=.3 * (f.t < .7) * abs(sin(9 * f.t)))
def july(f, c):
    grad(c, 0, 0, 1920, 1080, '4fb8ec', 'ffe9a8'); halo(c, 1650, 120, 900, 760, 'fff3b0', .9); oval(c, 1650, 120, 150, 150, 'fff8d2', 0)
    for i in range(10): oval(c, i * 230, 990, 210, 170, ('6fb84f', '86c95a')[i % 2], 0)
    c.save(); c.translate(760, 560); c.rotate(-.04 + .012 * sin(3 * f.t)); box(c, -420, -400, 840, 780, 'fff4d9', 26, 10); box(c, -420, -400, 840, 220, 'cc4542', 26, 9); label(c, 'JULY', 0, -262, 160, 'fff7da')
    for i in range(31): label(c, str(i + 1), -330 + i % 7 * 110, -100 + i // 7 * 94, 58, '583547')
    poly(c, [(260, 380), (420, 380 - 175), (420, 380)], 'cfe9d0', 0); poly(c, [(260, 380), (420, 205), (275, 220)], 'e9cf9c', 5); c.restore()
    m = .5 + .5 * f.u()
    x = 1440
    box(c, x - 26, 640, 52, 330, 'e8b878', 20, 7); box(c, x - 130, 270 + 60 * m, 260, 450 - 60 * m, 'f2547d', 110, 9); box(c, x - 88, 320 + 60 * m, 44, 260, 'ff9ab4', 22, 0)
    for i, (X, l) in enumerate(((-96, 90), (-20, 150), (66, 70), (108, 120))): box(c, x + X - 17, 660, 34, l * m + 40, 'f2547d', 17, 0)
    oval(c, x, 1010, 190 * m + 60, 30, 'f2547d', 6)
    u = (f.p * 2.2 + .1) % 1; oval(c, x - 88, 800 + 190 * u * u, 17, 24, 'f2547d', 4)
line(G, 'c02_n8', POCKETS(), S(GA, V(1200, 820, 1000), studies, 'medium', pan=(50, 0, 1.12)), cues=['and you'])
line(G, 'c02_r1', S(GA, V(1230, 830, 950), ask, 'medium', pan=(0, 0, 1.04)))
line(G, 'c02_b1', S(GA, V(1040, 770, 640), very, 'close', pan=(0, 0, 1.08)))
line(G, 'c02_n9', ins(july, pan=(0, 0, 1.05), transition='out'))
WAIVE = {'ON_PROP': {'c02_n1_03'}}      # looked at: he stands behind the table, which is drawn over him; the back chair is hidden behind the table
NEW_TIME = {'c02_n5_01'}               # another day of the test week
