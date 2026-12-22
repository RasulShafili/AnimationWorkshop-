"""Chapter 5: the mask, the test in the hall, ten seconds, the piano (helper nlC). Every time comes from the spoken word (cue), never from a frame number.
Inserts that fill the picture (mask, eye) are painted in overlay(), in screen pixels."""
import contextlib
import math
import random
import cairo
import nl_kit as q
from nl_kit import Frame, cut, line, oval
from filmkit.lib import K, M, A, FX, OB, X, SL
import nl_places as NP
import nl_places_hall as HL

CUTS = []
AIR = set()
WAIVE = {}
NEW_TIME = set()
FPS = 30.


# ------------------------------------------------------------------ small tools
def ease(u):
    u = min(1., max(0., u))
    return u * u * (3 - 2 * u)


def seg(t, a, b):
    return ease((t - a) / (b - a))


def bell(t, a, b):
    u = (t - a) / (b - a)
    return math.sin(math.pi * u) if 0 < u < 1 else 0.


def cue(shot, words, default, start=None):
    """second of this shot at which `words` are said (default: when the voice has other words)"""
    toks = [w.lower().strip(".,!?…") for _, _, w in shot.line["words"]]
    want = words.lower().split()
    for i in range(len(toks) - len(want) + 1):
        if toks[i:i + len(want)] == want:
            return shot.line["words"][i][0] - shot.start / FPS
    return default


def high(f, who, move, key, place, d=1, sort=None, t=None, over=None, after=None, dx=0., dy=0., hold=None, shut=False, wear=None, **kw):
    """somebody on a raised place (NP.HIGH): the hall stage, the piano, the last row"""
    s = f.s
    p = NP.at(key, place) if isinstance(place, str) else place
    x, y, k = p["x"] + dx, p["floor"] + dy, p["scale"]
    if who not in ("BEN", "LBEN"):
        f.watch(who, x, d, shut)

    def go(c):
        r = M.draw(c, move, who, x, y, f.t if t is None else t, d, k, over=s._face(who, q.face(who, over, shut=shut)), wear=wear, **kw)
        s.rigs[who] = r
        q.costume(c, r, f.data, f.t)
        r["d"] = d
        if hold:
            OB.hold(hold[0], c, r, k * K.PPM, hold[1], **(hold[2] if len(hold) > 2 else {}))
        if after:
            after(c, r)
    s.put(sort or y, go)


@contextlib.contextmanager
def unseen():
    """a picture of somebody (reflection in an eye): motion QA must not take it for the person himself"""
    mq = K._mq()
    rec = getattr(mq, "_rec", None) if mq else None
    if rec is not None:
        mq._rec = None
    try:
        yield
    finally:
        if rec is not None:
            mq._rec = rec


def two_hands(who="ROSIE", back=False):
    """after= : the mask between both hands (use with reach=CHEST), fingers over its edges"""
    def paint(c, r):
        (ax, ay), (bx, by) = r["hands"]["l"][:2], r["hands"]["r"][:2]
        m = r["h"] * K.PPM / K.height(who)
        q.mask(c, (ax + bx) / 2, (ay + by) / 2 + .012 * m, m, back=back)
        for x, y, d in ((ax, ay, 1), (bx, by, -1)):
            fingers(c, x, y, m, d, who)
    return paint


def one_hand(c, r, who="ROSIE", lab="l", d=1):
    """the mask hangs from one hand at chest height, its edge in the fist"""
    x, y = r["hands"][lab][:2]
    m = r["h"] * K.PPM / K.height(who)
    q.mask(c, x + d * .195 * m, y + .03 * m, m)
    fingers(c, x, y, m, d, who)


def fingers(c, x, y, m, d, who):
    sk = K.spec(who)["skin"]
    oval(c, x, y, .042 * m, .040 * m, sk, EDGE, .007 * m)
    for i in (-1, 0, 1):
        line(c, [(x + d * .012 * m, y + .021 * i * m), (x + d * .036 * m, y + .021 * i * m)], EDGE, .023 * m)
        line(c, [(x + d * .010 * m, y + .021 * i * m), (x + d * .036 * m, y + .021 * i * m)], sk, .013 * m)


def chest(y=-.50, w=.142):
    """hands for two_hands(): pose keys"""
    return dict(arms_front=True, reach={"l": (-w, y), "r": (w, y)})


def soft_dust(c, x, y, v, size, n=7):
    """flat, see-through dust that spreads along a surface and is gone in .6 s"""
    u = v / .6
    if not 0 < u < 1:
        return
    for i in range(n):
        d = (i / (n - 1) - .5) * 2
        r = size * (.16 + .20 * u) * (1.1 - .4 * abs(d))
        cx, cy = x + d * size * (.35 + .75 * u), y - r * .32 - size * .10 * u * (1 - abs(d))
        c.save()
        c.translate(cx, cy)
        c.scale(1, .5)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, r)
        a = .62 * (1 - u) ** 1.3
        g.add_color_stop_rgba(0, .96, .90, .78, a)
        g.add_color_stop_rgba(.55, .93, .85, .72, a * .7)
        g.add_color_stop_rgba(1, .9, .8, .66, 0)
        c.set_source(g)
        c.arc(0, 0, r, 0, 2 * math.pi)
        c.fill()
        c.restore()


MIC_LOW = .86                        # the stand is set for Rosie in this chapter

MOVES_CAM = {}                       # action -> fn(camera, shot, u): authored camera


def travel(a, b, t0, t1):
    """camera from (cx, cy, z) a to b between two seconds (numbers or fn(shot)); the centre moves with the zoom, so a point in the picture stays in it"""
    def fn(k, shot, u):
        lo, hi = (v(shot) if callable(v) else v for v in (t0, t1))
        w = seg(u, lo, hi)
        z = a[2] * (b[2] / a[2]) ** w
        v = w if abs(b[2] - a[2]) < .01 else (1 / a[2] - 1 / z) / (1 / a[2] - 1 / b[2])
        drift = 1 + .012 * u
        return dict(k, cx=a[0] + (b[0] - a[0]) * v, cy=a[1] + (b[1] - a[1]) * v, z=z * drift)
    return fn


def move(k, shot, u):
    fn = MOVES_CAM.get(shot.action)
    return fn(k, shot, u) if fn else k


INSERT = {}                          # action -> fn(c, shot, u): full screen


def overlay(c, shot, u, t, camera):
    fn = INSERT.get(shot.action)
    if fn:
        c.save()
        fn(c, shot, u)
        c.restore()


ROOM, HALL, STAGE, ROWS, OVER = "rosie_room:night", "hall:day", "hall:day+mic", "hall:day+rows", "hall:day+air"
PINK, SKIN, EDGE = "e97fb0", "f2c6a0", "7a4030"


# ------------------------------------------------------------------ n1: the mask
def finger(c, pts, w, col=SKIN):
    line(c, pts, EDGE, w + 9)
    line(c, pts, col, w)


def hand_back(c, x, y, d):
    """sleeve, palm and fingers BEHIND a thing held at (x, y); d = side of the hand (-1 left)"""
    a = (x + d * 330, y + 620)
    b = (x + d * 95, y + 175)
    line(c, [a, b], "8d3d68", 232)
    line(c, [a, b], PINK, 216)
    u = (x + d * 128, y + 238)
    v = (x + d * 90, y + 172)
    line(c, [u, v], "8d3d68", 246)
    line(c, [u, v], "f092be", 230)
    oval(c, x + d * 52, y + 92, 104, 112, SKIN, EDGE, 5)
    for i in range(3):
        finger(c, [(x + d * 40, y + 60 - 34 * i), (x - d * (44 - 9 * i), y + 34 - 44 * i)], 46)


def thumb(c, x, y, d):
    finger(c, [(x + d * 112, y + 150), (x + d * 62, y + 84), (x + d * 2, y + 52)], 62)
    line(c, [(x + d * 118, y + 158), (x + d * 88, y + 122)], SKIN, 64)
    oval(c, x + d * 1, y + 45, 19, 14, "ffe3cc", None)


def quilt(c, u):
    g = cairo.LinearGradient(0, 0, 1920, 1080)
    g.add_color_stop_rgb(0, .80, .42, .53)
    g.add_color_stop_rgb(1, .52, .25, .40)
    c.set_source(g)
    c.paint()
    for r in range(6):
        for k in range(10):
            oval(c, 60 + k * 215 + 107 * (r % 2) - 6 * u, 60 + r * 215, 34, 34, "d8a58f")
    for k in range(3):                                            # soft folds
        line(c, [(-20, 250 + 330 * k), (640, 330 + 320 * k), (1300, 230 + 330 * k), (1960, 330 + 330 * k)], "7f3858", 9)
    g = cairo.RadialGradient(1500, 80, 60, 1500, 80, 1500)
    g.add_color_stop_rgba(0, 1, .86, .58, .42)
    g.add_color_stop_rgba(1, .1, .03, .15, .30)
    c.set_source(g)
    c.paint()


def mask_insert(c, shot, u):
    """front with the drawn eyes, turned round, three needles in the band, one is pulled out a little"""
    quilt(c, u)
    a, b = cue(shot, "there are", 1.8) - .45, cue(shot, "pine needles", 2.2)
    w = seg(u, a, a + .62)
    push = 1 + .012 * u + .30 * seg(u, b - .1, b + 1.0)
    c.translate(960, 540)
    c.scale(push, push)
    c.translate(-960 - 215 * seg(u, b - .1, b + 1.0), -540 + 78 * seg(u, b - .1, b + 1.0))
    m = 3150.
    y = 520 + 7 * math.sin(1.7 * u)
    turn = math.cos(math.pi * w)
    half = 548 * max(.16, abs(turn)) + 8
    for d in (-1, 1):
        hand_back(c, 960 + d * half, y, d)
    c.save()
    c.translate(960, y)
    c.scale(max(.05, abs(turn)), 1)
    q.mask(c, 0, 0, m, needles=False, back=turn < 0)
    c.restore()
    if turn < 0:
        c.save()
        c.translate(960, y)
        c.scale(max(.05, abs(turn)), 1)
        pull = ease((u - b - 1.25) / .5)
        for j in range(3):                                        # green needles between band and cloth
            x0, y0 = .060 * m + 52 * j, -.040 * m
            k = 34 * pull if j == 2 else 0
            pts = [(x0 - 26 + k * .6, y0 + 44 - k), (x0 + 78 + 22 * j + k * .6, y0 - 168 + 26 * j - k)]
            line(c, pts, "173526", 21)
            line(c, pts, "3f8a5a", 13)
            line(c, [(pts[0][0] + 9, pts[0][1] - 30), (pts[1][0] - 7, pts[1][1] + 24)], "8fd09a", 3.5)
        band = [((-.176 + .352 * i / 16) * m, (-.036 + .018 * (abs(i / 8 - 1)) ** 2) * m) for i in range(17)]     # from edge to edge, over their feet
        line(c, band, "8d7a58", 40)
        line(c, band, "f3e9d2", 32)
        for d in (-1, 1):
            line(c, [(a, b + 7 * d) for a, b in band], "cdbf9c", 2.5)
        c.restore()
    for d in (-1, 1):
        thumb(c, 960 + d * half, y, d)


INSERT["c05_mask_turned"] = mask_insert


def c05_mask_turned(s):
    pass


def needle(c, x, y, m, rot=0.):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    line(c, [(0, .02 * m), (.012 * m, -.12 * m)], "173526", .020 * m)
    line(c, [(0, .02 * m), (.012 * m, -.12 * m)], "57b070", .012 * m)
    c.restore()


def lean_door(p):
    return dict(lean=.03, look=(-.8, .1), emo="neutral")


def c05_pine_top(s):
    top = cue(s.shot, "at the very top", 1.2)
    k = seg(s.u, top - .7, top - .1)
    with Frame(s, live={}) as f:
        def held(c, r):
            needle(c, *r["hands"]["r"], s.scale(1008) * K.PPM, .15)
            one_hand(c, r)
        f.on("ROSIE", "idle", (1165, 1008), 1, after=held,
             over=lambda p: dict(emo="surprise" if k > .5 else "focused", mouth=.12 + .15 * k, look=(.55 + .3 * k, -.15 - .85 * k), face_roll=-.14 * k, face_yaw=.5 + .35 * k,
                                 reach={"r": (.20, -.66), "l": (-.142, -.50)}))
        f.on("BEN", "idle", "door", -1, over=lambda p: dict(look=(-.9, .1 - .5 * k), emo="surprise" if k > .5 else "neutral"))


MOVES_CAM["c05_pine_top"] = travel((1430, 690, 1.42), (1225, 590, 2.25), lambda sh: cue(sh, "at the very top", 1.3) - .9, lambda sh: cue(sh, "at the very top", 1.3) + .5)
CUTS.append(("c05_n1", [cut(ROOM, "c05_mask_turned", "two", "wide"), cut(ROOM, "c05_pine_top", (1430, 690, 1.42), "wide")], [("the kind", .56)]))


RO, BE = (1165, 1040), (1560, 1030)


def c05_swings_dont(s):
    """She understands. Quiet, more to the needle than to him."""
    with Frame(s, live={}) as f:
        def held(c, r):
            needle(c, *r["hands"]["r"], s.scale(1040) * K.PPM, .15)
            one_hand(c, r)
        u = s.u
        f.on("ROSIE", "idle", RO, 1, after=held,
             over=lambda p: dict(emo="neutral", look=(.45, .15) if u < .75 else (.95, -.25), face_yaw=.42 + .2 * seg(u, .6, .9), face_roll=-.05 * seg(u, .6, .9),
                                 reach={"r": (.185, -.63), "l": (-.142, -.50)}))


CUTS.append(("c05_r1", [cut(ROOM, "c05_swings_dont", (1235, 790, 3.3), "close", True)]))


def c05_rosie_plan(s):
    """Two shot, then the camera goes to her brave chin. Ben: hope, wince at 'two liars', big eyes at 'everyone'."""
    u, sh = s.u, s.shot
    liars, front, all_ = cue(sh, "two liars", 1.8), cue(sh, "we test it", 3.), cue(sh, "everyone", 3.9)
    with Frame(s, live={}) as f:
        up = seg(u, front - .25, front + .15)
        shiver = .004 * math.sin(38 * u) * up
        f.on("ROSIE", "idle", RO, 1, hold=("sleep_mask", "r"), side=1,
             over=lambda p: dict(emo="focused" if up > .5 else "neutral", look=(.95, -.2), face_yaw=.5, face_roll=-.09 * up, fx={"sweat"} if up > .5 else set(),
                                 reach={"r": (.205 + shiver, -.46 - .19 * up + shiver), "l": (-.13, -.36)}))
        step = seg(u, .1, .7)
        emo = "surprise" if u > all_ else "sad" if u > liars else "smile" if u > .35 else "neutral"
        w = f.walk("BEN", (1640, 1030), BE, t0=.05, stand="idle",
                   over=lambda p: dict(emo=emo, look=(-.85, .15 if u < liars or u > front else .75), fx={"sweat"} if u > all_ else set(),
                                       **(dict(mouth=.4) if u > all_ else {}), shrug=.02 * bell(u, all_, all_ + .5)))


MOVES_CAM["c05_rosie_plan"] = travel((1370, 790, 1.62), (1118, 800, 2.5), lambda sh: cue(sh, "we test it", 3.) - .35, lambda sh: cue(sh, "we test it", 3.) + .55)
CUTS.append(("c05_r1b", [cut(ROOM, "c05_rosie_plan", (1370, 790, 1.62), "medium", True)]))


# ------------------------------------------------------------------ n3: the hall
def c05_hall_full(s):
    """The curtain, the banner TEST, the backs of four hundred people; the two on the stage are small."""
    with Frame(s, live=dict(extra=dict(eyes="open"))) as f:
        high(f, "BEN", "nervous" if s.u > .7 else "idle", HALL, "piano", -1, dx=-105, over=dict(emo="scared"))


def c05_four_hundred(s):
    u = s.u
    with Frame(s, live=dict(extra=dict(eyes="open", few=("bored", .10)))) as f:
        f.seat("OMAR", "lead", d=1, over=lambda p: dict(emo="happy", mouth=.35, look=(.2, -.5)))
        f.seat("MAX", "max", d=-1, over=lambda p: dict(emo="neutral", look=(-.3, -.4), face_yaw=-.1, blink=1. if .9 < u < 1.02 else 0.))


MOVES_CAM["c05_four_hundred"] = travel((1200, 770, 1.0), (1450, 860, 1.34), .1, 1.9)
MIC_RO, BEN_ST = (1072, 974), (1420, 985)


def ben_waits(f, over=None, move="idle", d=-1):
    f.on("BEN", move, BEN_ST, d, over=over)


def c05_rosie_walks(s):
    with Frame(s, live=dict(extra=dict(eyes="open", mic_h=MIC_LOW))) as f:
        w = f.walk("ROSIE", (800, 974), MIC_RO, t0=0., over=lambda p: dict(emo="scared", look=(.8, .1), **chest()))
        s.put(975, lambda c: two_hands()(c, s.rigs["ROSIE"]))
        k = seg(s.u, w.t1 - .3, w.t1)
        ben_waits(f, lambda p: dict(emo="smile" if k > .3 else "neutral", look=(-.9, .1), root_y=p.get("root_y", 0) + .012 * bell(s.u, w.t1 - .2, w.t1 + .25), face_roll=.10 * bell(s.u, w.t1 - .2, w.t1 + .25)))


def c05_knees(s):
    """Knees knock, the cable trembles with them."""
    u = s.u
    w = math.sin(27 * u)
    with Frame(s, live=dict(extra=dict(eyes="open", shake=.9, heads=False, mic_h=MIC_LOW))) as f:
        g = M.legs("ROSIE")
        f.on("ROSIE", "idle", MIC_RO, 1, after=two_hands(),
             over=lambda p: dict(emo="scared", arms_front=True, root_x=.004 * w, knees={"l": (-.026 + .020 * w, -g["knee"]), "r": (.040 + .020 * w, -g["knee"])}, reach={"r": (.142 + .004 * w, -.50 + .004 * w), "l": (-.142 + .004 * w, -.50 - .004 * w)}))


CUTS.append(("c05_n3", [cut(HALL, "c05_hall_full", (1200, 640, 1.12), "wide"), cut(ROWS, "c05_four_hundred", (1200, 770, 1.0), "wide"),
                        cut(STAGE, "c05_rosie_walks", (1170, 790, 1.75), "full"), cut(STAGE, "c05_knees", (1130, 925, 4.0), "close")],
             [("four hundred", .26), ("rosie walks", .52), ("and her knees", .75)]))


def c05_close_your_eyes(s):
    """She speaks for him; Ben hears it and lifts his head."""
    u, sh = s.u, s.shot
    a, b, ten = cue(sh, "a liar", .6), cue(sh, "close your eyes", 1.4), cue(sh, "ten seconds", 2.4)
    with Frame(s, live=dict(extra=dict(eyes="open", mic_h=MIC_LOW))) as f:
        up = seg(u, b - .2, b + .1)
        f.on("ROSIE", "idle", MIC_RO, 1, after=two_hands(), side=1,
             over=lambda p: dict(emo="angry" if u < b - .1 else "neutral", look=(.55, -.05), face_yaw=.28, lean=.03 * seg(u, 0, .3),
                                 **chest(-.50 - .035 * up)))
        ben_waits(f, lambda p: dict(emo="blush" if u < b else "neutral", look=(-.3, .8) if u < a + .1 else (-.9, -.05), root_y=p.get("root_y", 0), shrug=.015 * bell(u, ten, ten + .6)))


MOVES_CAM["c05_close_your_eyes"] = travel((1205, 800, 2.6), (1068, 762, 4.0), lambda sh: cue(sh, "close your eyes", 1.4) - .55, lambda sh: cue(sh, "close your eyes", 1.4) + .35)
CUTS.append(("c05_r2", [cut(STAGE, "c05_close_your_eyes", (1205, 800, 2.6), "medium", True)]))


def max_sits(f, over, covered=True, **kw):
    """Max in row one. covered: his hand lies on the chest camera (a lens counts as an eye, so it must not look while Ben flies)."""
    def pose(p):
        o = dict(over(p))
        if covered:
            o["reach"] = {"l": (-.150, -.225), **o.get("reach", {}), "r": (.012, -.475)}
        return o
    shut = kw.get("shut", False)
    f.watch("MAX", 1653, 0, shut)
    f.watch("chest lens", 1653, 0, covered)

    def after(c, r):
        q.costume(c, r, f.data, f.t)
        if covered:                                                # the whole hand over the glass
            M.redraw_arm(c, "MAX", r, "r")
            x, y = r["hands"]["r"][:2]
            h = r["h"]
            oval(c, x, y, .036 * h, .031 * h, K.spec("MAX")["skin"], "7a4030", .005 * h)
            for i in range(3):
                line(c, [(x - .030 * h, y + (i - 1) * .017 * h), (x + .004 * h, y + (i - 1) * .017 * h)], "a8644a", .004 * h)
        r["d"] = -1
    f.s.seat("MAX", "sofa", "max", d=-1, over=q.face("MAX", pose, shut=shut), after=after)


# ------------------------------------------------------------------ n4: they do it, for her
SHUT = dict(eyes="shut", covered=1., mic_h=MIC_LOW)      # the portrait stays covered as long as eyes are shut


def tea_lady_spot():
    x, y = HL.QW.pt(5.45, .42, 18.3)
    return dict(x=x, floor=y, scale=HL.QW.pz(18.3) / K.PPM)


def c05_eyes_close(s):
    """Lids fall row by row. Max is the last one."""
    u = s.u
    a = cue(s.shot, "do it", .4) - .25
    with Frame(s, live=dict(extra=dict(eyes=[(0, "open"), (a, "shut")]))) as f:
        f.seat("OMAR", "lead", d=1, over=lambda p: dict(emo="smile", blink=seg(u, a - .1, a + .05)))
        max_sits(f, covered=u > a + .45, over=lambda p: dict(emo="neutral", face_yaw=-.1, look=(-.3, -.4) if u < a + .5 else (.8, 0.), blink=seg(u, a + .85, a + 1.)))


def c05_tea_lady(s):
    """She covers the framed portrait: a portrait has eyes too. Then she shuts her own."""
    u = s.u
    k = seg(u, .25, .85)
    with Frame(s, live=dict(extra=dict(eyes="shut", covered=k))) as f:
        sp = tea_lady_spot()
        high(f, "DINNER", "idle", ROWS, sp, 1, sort=700, shut=u > 1.0,
             over=lambda p: dict(emo="smile" if u > 1.0 else "focused", blink=1. if u > 1.05 else 0., look=(.7, -.8), face_yaw=.5,
                                 reach={"r": (.24, -.98 + .12 * bell(u, .1, .9) + .10 * k), "l": (-.14, -.36)}))


def c05_one_two(s):
    """Rosie counts on her fingers with her eyes shut. Ben looks at the hall, cannot believe it, breathes in."""
    u, sh = s.u, s.shot
    one, two = cue(sh, "one", 0.), cue(sh, "two", .8)
    with Frame(s, live=dict(extra=SHUT)) as f:
        beat = bell(u, one, one + .35) + bell(u, two, two + .35)

        def count(c, r):
            one_hand(c, r)
            x, y = r["hands"]["r"]
            m = s.scale(974) * K.PPM
            for i in range(1 if u < two else 2):
                b = (x + (.028 * i - .012) * m, y - (.085 + .01 * i) * m)
                line(c, [(x + (.018 * i - .009) * m, y - .02 * m), b], EDGE, .030 * m)
                line(c, [(x + (.018 * i - .009) * m, y - .02 * m), b], SKIN, .021 * m)
        f.on("ROSIE", "idle", MIC_RO, 1, shut=True, after=count,
             over=lambda p: dict(emo="neutral", mouth=.35 * beat, face_yaw=.28, reach={"r": (.19, -.60 - .02 * beat), "l": (-.142, -.49)}))
        br = seg(u, two + .1, two + .9)
        ben_waits(f, lambda p: dict(emo="surprise" if .3 < u < two else "smile" if u >= two else "neutral", face_yaw=(-.55 if u < .75 else .45) * (1 - seg(u, two - .1, two + .2)) - .2 * seg(u, two, two + .2),
                                    look=((-.9 if u < .75 else .8) if u < two else 0., -.2 * br), blink=1. if br > .55 else 0., mouth=.12 * br, shrug=.030 * br, root_y=-.008 * br,
                                    reach={"l": (-.135, -.36 - .03 * br), "r": (.135, -.36 - .03 * br)}))


def c05_sneakers(s):
    """Heels, toes, air."""
    off = cue(s.shot, "leave", .4)
    with Frame(s, live=dict(extra=dict(eyes="shut", heads=False, mic_h=MIC_LOW))) as f:
        x, y = BEN_ST
        k = ease((s.u - off + .1) / 1.6)
        t = s.u - off + .62
        if t > .58:
            q_h = .36
            f.flying = x
        f.s.put(y, lambda c: s.rigs.__setitem__("BEN", M.draw(c, "lift_off", "BEN", x, y, max(0., t), -1, s.scale(y), over=q.face("BEN"), h=.42)))
        if t > .6:
            for i in range(7):
                a = (s.u * .55 + i * .37) % 1
                s.put(y + 1, lambda c, a=a, i=i: oval(c, x + (i - 3) * 13 * (1 + 2.2 * a), y + 4 - 9 * math.sin(math.pi * a), 5 * (1 - a), 3 * (1 - a), "f6dfb8"))


CUTS.append(("c05_n4", [cut(ROWS, "c05_eyes_close", (1260, 820, 1.32), "wide"), cut(ROWS, "c05_tea_lady", (1560, 455, 3.1), "medium"),
                        cut(STAGE, "c05_one_two", (1230, 800, 2.3), "medium"), cut(STAGE, "c05_sneakers", (1400, 925, 4.0), "close")],
             [("for her", .23), ("one", .47), ("your feet", .76)]))


# ------------------------------------------------------------------ n5: ten seconds
def c05_out_over_them(s):
    """From the stage edge over the first rows: he goes up in a curve, the hair under him moves."""
    u = s.u
    k = min(1., u / s.length)
    with Frame(s, live=dict(extra=SHUT)) as f:
        f.seat("OMAR", "lead", d=1, shut=True, over=lambda p: dict(emo="happy", mouth=.25))
        max_sits(f, shut=True, over=lambda p: dict(emo="neutral", face_yaw=-.1))
        x, y = 560 + 960 * k, 730 - 160 * math.sin(1.45 * k)
        f.fly("glide", (x, y), ground=1110, d=1, leaves=False)


def c05_aerial(s):
    """Over their heads. Hair goes flat like grass in the wind."""
    u = s.u
    x = 1010 + 330 * math.sin(.62 * u - .1)
    d = 1 if math.cos(.62 * u - .1) > 0 else -1
    y = 640 - 40 * math.sin(1.1 * u)
    with Frame(s, live=dict(extra=dict(eyes="shut", travel=lambda t: 2.3 * t, wind=(x + 120, 1.5)))) as f:
        s.put(1000, lambda c: HL.hall_shadow(c, x + 130, y + 210, 210))
        f.fly("glide", (x, y), ground=1258, d=d, leaves=False)


def c05_ben_laughs(s):
    """Close: he laughs without a sound, his eyes are wet. Under him the rows run past, their hair lies flat in his wind."""
    u, sh = s.u, s.shot
    ten, this = cue(sh, "ten years", .4), cue(sh, "for this", 1.4)
    with Frame(s, live=dict(extra=dict(eyes="shut", travel=lambda t: 1.5 * t + 3.4, wind=(1120, 1.7)))) as f:
        x, y = 1335 - 22 * u, 830 + 12 * math.sin(2 * u)
        s.put(1000, lambda c: HL.hall_shadow(c, 1190, 985, 300))
        w = seg(u, this - .3, this + .2)

        def go(c):
            r = M.draw(c, "glide", "BEN", x, y, u, -1, 2.35, travel=False,
                       over=q.face("BEN", lambda p: dict(emo="happy" if u < this - .1 else "laughcry", mouth=.45 + .25 * abs(math.sin(5 * u)) * (1 - .4 * w), look=(-.8 + .5 * w, .5 - .5 * w)), wind=-1, t=u))
            s.rigs["BEN"] = r
            q.stream(c, r, -1, u)
            a, b, R = r["head"]
            for i in range(3):                                     # tears fly off backwards
                k = (u * .8 + i / 3) % 1
                if u > ten - .2:
                    oval(c, a + R * (.7 + 1.9 * k), b - R * (.05 + .28 * i - .25 * k), 9 * (1 - k) + 2, 6 * (1 - k) + 1.5, "dff3ff", "7fb4d8", 1.5)
        f.flying = x
        s.put(1300, go)


CUTS.append(("c05_n5", [cut(ROWS, "c05_out_over_them", (1200, 740, 1.2), "wide"), cut(OVER, "c05_aerial", (1200, 690, 1.25), "wide"),
                        cut(OVER, "c05_ben_laughs", (1050, 398, 2.4), "close")], [("you're flying", .3), ("you've waited", .66)]))


# ------------------------------------------------------------------ n6: Max
def c05_eight(s):
    """Two seconds left: Ben turns above the rows, back to the stage. Max sits right under him."""
    k = min(1., s.u / s.length)
    with Frame(s, live=dict(extra=SHUT)) as f:
        f.seat("OMAR", "lead", d=1, shut=True, over=lambda p: dict(emo="happy", mouth=.25))
        max_sits(f, shut=True, over=lambda p: dict(emo="focused", face_yaw=-.1))
        f.fly("glide", (1960 - 640 * k, 655 + 40 * math.sin(3 * k)), ground=1110, d=-1, leaves=False)


def c05_max_fights(s):
    """His lids tremble, his hands grip the seat. He has never done this for anyone."""
    u, sh = s.u, s.shot
    never, any_ = cue(sh, "never", .2), cue(sh, "anyone", 1.6)
    k = seg(u, never, any_)
    tw = math.sin(23 * u) * k
    with Frame(s, live=dict(extra=SHUT)) as f:
        max_sits(f, shut=True,
                 over=lambda p: dict(emo="sad" if u > any_ - .1 else "focused", face_yaw=-.12, blink=1., face_roll=.012 * tw, fx={"sweat"} if u > any_ - .4 else set(), mouth=.10 * k,
                                   shrug=.012 * k + .002 * tw, lean=-.008 * k, reach={"l": (-.175, -.215)}))

        def shade(c):                                              # Ben's shadow goes over them all
            v = (u - .2) / 1.5
            if 0 < v < 1:
                HL.hall_shadow(c, 2050 - 900 * v, 905, 260)
        s.put(1300, shade)


def opens(shot):
    return max(.2, cue(shot, "one", .45) - .12)


def eye_of_max(c, shot, u):
    def flying(ctx, r):
        with unseen():
            M.draw(ctx, "glide", "BEN", .12 * r, .42 * r, u, -1, 1.25 * r / K.height("BEN"), travel=False, over=q.face("BEN"))
    k = 1.06 + .035 * u
    c.translate(960 + 3 * math.sin(41 * u) * (u < opens(shot)), 572)
    c.scale(k, k)
    c.translate(-960, -572)
    if u < opens(shot):                                            # shut: one dark line with lashes, a soft crease above
        K._rgb(c, "f0c39c")
        c.paint()
        for pts, col, w in (([(330, 560), (600, 455), (1290, 440), (1590, 520)], "cfa27f", 26), ([(312, 628), (620, 700), (1270, 705), (1606, 590)], "1d1420", 36)):
            c.new_path()
            c.move_to(*pts[0])
            c.curve_to(*pts[1], *pts[2], *pts[3])
            K._rgb(c, col)
            c.set_line_width(w)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.stroke()
        for x, y, a in ((480, 668, .55), (680, 690, .30), (900, 698, .10), (1110, 692, -.10), (1320, 668, -.30), (1500, 628, -.55)):
            line(c, [(x, y), (x - 80 * math.sin(a), y + 84 * math.cos(a))], "1d1420", 15)
        return
    FX.eye_insert(c, 0, 0, .30, shut=1 - ease((u - opens(shot)) / .28), kind="human", iris="8a5a30", skin="f0c39c", inside=flying)
    v = u - opens(shot) - .25
    if v > 0:
        c.save()
        FX.tink(c, 1235, 372, v, 120)
        c.restore()


INSERT["c05_max_eye_opens"] = eye_of_max


def c05_max_eye_opens(s):
    """his shut lid fills the picture, trembles, and opens on the word"""
    with Frame(s, live=dict(extra=SHUT)) as f:
        max_sits(f, shut=True, over=lambda p: dict(emo="scared", face_yaw=-.12, blink=1., fx={"sweat"}, mouth=.1, reach={"l": (-.175, -.215)}))


CUTS.append(("c05_n6", [cut(ROWS, "c05_eight", (1420, 730, 1.3), "wide"), cut(ROWS, "c05_max_fights", (1653, 850, 3.1), "close"),
                        cut(ROWS, "c05_max_eye_opens", (1653, 830, 3.6), "close")], [("max has", .25), ("he opens", .77)]))
AIR.update({"c05_sneakers", "c05_out_over_them", "c05_aerial", "c05_ben_laughs", "c05_eight"})


# ------------------------------------------------------------------ n7: the piano
LAND = (1725, 718)                   # top of the piano, plate pixels
FLOOR_BEN = (1500, 1010)             # where he ends up, in front of the piano


def sheet_paper(c, x, y, m, rot, sq=.45):
    c.save()
    c.translate(x, y)
    c.scale(1, sq)
    c.rotate(rot)
    c.rectangle(-.105 * m, -.15 * m, .21 * m, .30 * m)
    K._rgb(c, "fffdf4")
    c.fill_preserve()
    K._rgb(c, "8d8172")
    c.set_line_width(.008 * m)
    c.stroke()
    for i in range(4):
        line(c, [(-.08 * m, (-.10 + .06 * i) * m), (.08 * m, (-.10 + .06 * i) * m)], "6e6878", .006 * m)
        oval(c, (-.05 + .03 * i) * m, (-.09 + .055 * i) * m, .010 * m, .008 * m, "3a3448")
    c.restore()


def papers(s, k=1., seed=4):
    """sheet music on the boards round Ben"""
    rng = random.Random(seed)
    for i in range(17):
        x, y = rng.uniform(1080, 1990), rng.uniform(955, 1040)
        if abs(x - FLOOR_BEN[0]) < 95 and y > 1002:
            y = 975
        if i < 17 * k:
            s.put(y - 40 if y < 985 else y - 6, lambda c, x=x, y=y, a=rng.uniform(-1.4, 1.4): sheet_paper(c, x, y, s.scale(y) * K.PPM, a))


def rosie_after(f, hit=True, over=None):
    f.on("ROSIE", "surprised" if hit else "eyes_shut", MIC_RO, 1, after=two_hands(), shut=not hit, t=f.t,
         over=over or (lambda p: chest(-.55 if hit else -.49)))


def hit_time(shot):
    return cue(shot, "piano", .85)


def c05_piano_crash(s):
    """tink: he hangs there with big eyes, falls straight down on the piano. The lid claps, the sheet music goes up."""
    u, hit = s.u, hit_time(s.shot)
    ppm = s.scale(975) * K.PPM
    y0 = 455
    metres = (LAND[1] - y0) / ppm
    a = u - (hit - X.drop_time(metres))
    v = u - hit
    lid = abs(math.sin(9 * v)) * math.exp(-3.2 * v) if v > 0 else 0.
    with Frame(s, live=dict(extra=dict(eyes=[(0, "shut"), (hit, "open")], lid=lid, mic_h=MIC_LOW))) as f:
        rosie_after(f, v > .12)
        if a < 0:
            f.s.put(975, lambda c: s.rigs.__setitem__("BEN", M.draw(c, "hover", "BEN", LAND[0], y0, u, -1, s.scale(975), over=q.face("BEN", dict(emo="shock", mouth=.5, look=(-.7, .4))), travel=False)))
        elif v < 0:                                                # he tips forward while he falls, so that he lands flat
            w = ease((v + .34) / .34)
            yy = y0 + (LAND[1] - y0) * min(1., a / X.drop_time(metres)) ** 2 + 55 * w
            f.s.put(975, lambda c: s.rigs.__setitem__("BEN", M.draw(c, "drop", "BEN", LAND[0], min(yy, LAND[1] + 55 * w), .14 + .3 * a, -1, s.scale(975), travel=False,
                                                                    over=q.face("BEN", dict(_rot=-1.45 * w, emo="shock", mouth=.6)))))
        else:
            f.t = a
            f.fly("drop", (LAND[0], y0), ground=975, d=-1, metres=metres)
            f.t = u
        if v > 0:
            s.put(1035, lambda c: FX.paper_burst(c, LAND[0], LAND[1] + 20, v, 760, 22))
            s.put(976, lambda c: soft_dust(c, LAND[0], LAND[1] + 14, v, 210))


def shake(k, shot, u):
    v = u - hit_time(shot)
    if v > 0:
        a = 15 * math.exp(-5 * v)
        k = dict(k, cx=k["cx"] + a * math.sin(61 * v), cy=k["cy"] + a * math.sin(47 * v + 1))
    return k


MOVES_CAM["c05_piano_crash"] = shake


def c05_off_the_piano(s):
    """He slides over the keys (every key at once) and sits down on the boards; one sheet lands on his head."""
    u, sh = s.u, s.shot
    keys = max(.1, cue(sh, "every key", 0.) + .05)
    a, b = keys + .15, keys + .75
    with Frame(s, live=dict(extra=dict(eyes="open", mic_h=MIC_LOW, lid=.10 * abs(math.sin(9 * u)) * math.exp(-2 * u)))) as f:
        papers(s, min(1., .25 + u * .6))
        x, y = LAND
        X1, Y1 = FLOOR_BEN
        if u < a:                                                  # still on the lid, sliding
            f.s.put(975, lambda c: s.rigs.__setitem__("BEN", M.draw(c, "face_down", "BEN", x - 60 * seg(u, 0, a), y, .9 + u, -1, s.scale(975), over=q.face("BEN", dict(emo="shock", blink=0.)))))
        elif u < b:
            k = (u - a) / (b - a)
            rot = 1.45 * (1 - k) ** 1.3                            # feet swing down first; the head only ever sinks (400 people look: he cannot rise)
            hh = K.height("BEN", s.scale(975))
            head = (y + 105 - .5 * hh * (1 + math.cos(1.45))) + 62 * k * k
            px, py = x - 60 + (X1 - x + 60) * k, min(Y1 + 4, head + .5 * hh * (1 + math.cos(rot)))
            f.s.put(1005, lambda c: s.rigs.__setitem__("BEN", M.draw(c, "drop", "BEN", px, py, .14 + k * .2, -1, s.scale(975) + (s.scale(Y1) - s.scale(975)) * k, travel=False,
                                                                     over=q.face("BEN", dict(_rot=-rot + .12 * k, emo="scared", mouth=.6)))))
        else:
            ben_on_floor(f, u - b, hat=u - b > .45)
            s.put(1012, lambda c: soft_dust(c, X1, Y1 + 8, u - b, 150))
        for i in range(6):                                         # sheets still coming down
            v = (u + .25 * i) / 1.9
            if v < 1:
                sx = 1330 + 95 * i + 40 * math.sin(5 * u + i)
                s.put(1030 if i % 2 else 960, lambda c, sx=sx, v=v, i=i: sheet_paper(c, sx, 560 + 470 * v, 200, math.sin(4 * u + i), .5 + .4 * math.sin(6 * u + i)))


def ben_on_floor(f, t, hat=True, over=None):
    s = f.s
    b = math.exp(-6 * t) * abs(math.sin(11 * t))

    def on_head(c, r):
        if hat:
            x, y, R = r["head"]
            sheet_paper(c, x + .1 * R, y - .93 * R - 10 * math.exp(-8 * max(0., t - .45)), 4.6 * R, .25, .34)
    f.on("BEN", "sit_floor", FLOOR_BEN, -1, t=t, after=on_head,
         over=over or (lambda p: dict(emo="shock" if t < .4 else "sad", root_y=p.get("root_y", 0) - .03 * b, look=(-.5, .1), mouth=.3 * (t < .4), blink=1. if .55 < t < .67 else 0.)))


CUTS.append(("c05_n7", [cut(STAGE, "c05_piano_crash", (1425, 562, 1.22), "wide"), cut(STAGE, "c05_off_the_piano", (1600, 760, 1.85), "medium")], [("every key", .52)]))


# ------------------------------------------------------------------ n8: four hundred pairs of eyes
def c05_all_look(s):
    """The lids go up in a wave. Max has been looking already."""
    u = s.u
    a = cue(s.shot, "open", 1.2)
    with Frame(s, live=dict(extra=dict(eyes=[(0, "shut"), (a - .25, "open"), (a + 1.2, "gasp")], covered=1.))) as f:
        f.seat("OMAR", "lead", d=1, shut=u < a, over=lambda p: dict(emo="shock" if u > a + .3 else "smile", mouth=.4 * (u > a + .3), look=(.2, -.2)))
        max_sits(f, covered=False, over=lambda p: dict(emo="shock", mouth=.18, look=(-.2, -.35), face_yaw=-.05))


MOVES_CAM["c05_all_look"] = travel((1340, 830, 1.5), (1200, 750, 1.12), .5, 2.7)


def c05_they_see_you(s):
    """You on the floor in white paper, their heads in front. You try to wave it away: hand up, half a smile, it dies."""
    u, sh = s.u, s.shot
    see = cue(sh, "on the floor", .6)
    with Frame(s, live=dict(extra=dict(eyes="open", mic_h=MIC_LOW))) as f:
        papers(s)
        rosie_after(f, True, lambda p: dict(emo="sad", look=(.9, .3), mouth=.1, fx=set(), **chest(-.52)))
        ben_on_floor(f, 2. + u, hat=u < see + .3, over=lambda p: dict(emo="scared" if u < see else "blush", look=(-.2 + 1.0 * math.sin(2.4 * u), .1), face_yaw=.5 * math.sin(2.4 * u)))
        if u >= see + .3:                                          # the sheet slides off his head
            v = u - see - .3
            x, y, R = 0, 0, 0
            s.put(1016, lambda c: sheet_paper(c, FLOOR_BEN[0] - 60 - 90 * min(1, v / .6), min(FLOOR_BEN[1] + 14, FLOOR_BEN[1] - 190 + 520 * v * v), 210, .3 + 2 * min(v, .6), .45))


GIRL = HL.pool()[HL.FACES.rows[0][1][3]["who"]]      # the one who sits there in every other picture


def c05_girl_laughs(s):
    """One girl holds it back, cannot, and the row goes with her. Omar behind her does not laugh."""
    u, sh = s.u, s.shot
    a = cue(sh, "starts", .35)
    HL.FACES.skip.add((0, 3))
    try:
        with Frame(s, live=dict(extra=dict(eyes=[(0, "open"), (a + .55, "laugh")]))) as f:
            f.seat("OMAR", "lead", d=1, over=lambda p: dict(emo="surprise" if u < a + .8 else "angry", look=(-.9, .2) if u > a + .5 else (.3, -.2), face_yaw=-.35 * seg(u, a + .4, a + .7)))
            x, _, _ = HL.FACES.spot(0, 3)
            st = SEAT_Y
            k = seg(u, a - .1, a + .3)
            f.watch("girl", x, 0)
            s.put(1068, lambda c: s.rigs.__setitem__("GIRL", M.draw(c, "sofa", GIRL, t=u, d=1, scale=s.scale(1067), seat=(x, st), over=dict(
                emo="blush" if u < a else "laugh", mouth=0. if u < a else .35 + .55 * abs(math.sin(9 * u)) * k, look=(.3, -.3), lean=.05 * math.sin(9 * u) * k, face_roll=.06 * math.sin(9 * u) * k,
                blink=0., root_y=-.008 * abs(math.sin(9 * u)) * k))))
    finally:
        HL.FACES.skip.discard((0, 3))


SEAT_Y = 998                         # top of the chairs of row one
CUTS.append(("c05_n8", [cut(ROWS, "c05_all_look", (1340, 830, 1.5), "wide"), cut(STAGE, "c05_they_see_you", (1400, 860, 1.75), "medium"),
                        cut(ROWS, "c05_girl_laughs", (830, 850, 2.55), "close")], [("they see you", .42), ("somebody", .71)]))


# ------------------------------------------------------------------ n9: Max knows
def _mix(a, b, k):
    return "".join("%02x" % round(int(a[i:i + 2], 16) * (1 - k) + int(b[i:i + 2], 16) * k) for i in (0, 2, 4))


PALES = 8                            # the colour leaves his face in steps
for _i in range(PALES + 1):
    if "MAXP%d" % _i not in K.CAST:
        K.add("MAXP%d" % _i, "MAX", skin=_mix("f2c9a4", "efe6da", _i / PALES))
if "MAXPALE" not in K.CAST:
    K.add("MAXPALE", "MAX", skin="efe6da")


def pale_dress(f):
    def after(c, r):
        r["who"] = "MAX"
        q.costume(c, r, f.data, f.t)
    return after


def c05_max_pale(s):
    """The only still face in a laughing hall. He gets up, wants to say something, says nothing."""
    u, sh = s.u, s.shot
    pale, says = cue(sh, "very pale", 2.1), cue(sh, "he says", 3.8)
    with Frame(s, live=dict(extra=dict(eyes="laugh", few=("open", .06)))) as f:
        if u < says - .1:
            turn = seg(u, says - .42, says - .1)                   # head and shoulders turn to the aisle first
            over = lambda p: dict(emo="surprise", mouth=.05 + .12 * seg(u, pale, pale + .4), look=(-.1 - .7 * turn, -.3 + .4 * turn), face_yaw=-.05 - .75 * turn, lean=-.05 * turn, fx={"sweat"} if pale + .2 < u < says - .4 else set(),
                                  blink=1. if 2.9 < u < 3.0 else 0.)
            s.seat("MAXP%d" % round(PALES * seg(u, pale - .35, pale + .55)), "sofa", "max", d=-1, over=over, after=pale_dress(f))
        else:
            v = u - says
            sx = SL.seat(s.stage, "max")
            s.rise("MAXP%d" % PALES, (sx["x"] + 40, sx["y"]), (1275, 1130), t0=says - .1, after=pale_dress(f),
                   over=lambda p: dict(emo="surprise", mouth=.45 * bell(v, .25, .75), look=(-.5, .2)))


def c05_max_leaves(s):
    """Down the aisle towards the door behind us, everybody laughing round him; far behind him you sit by the piano."""
    u = s.u
    with Frame(s, live=dict(extra=dict(eyes="laugh"))) as f:
        k = u / 2.6
        y = 905 + 330 * k
        high(f, "BEN", "sit_floor", HALL, "piano", -1, dx=-120, sort=692, t=3. + u, over=dict(emo="sad", look=(.2, .4)))
        high(f, "ROSIE", "idle", HALL, "mic", 1, dx=-35, over=dict(emo="sad", look=(.8, .2)))

        def go(c):
            H = K.height("MAX", s.scale(y))
            r = M.draw(c, "walk", "MAXPALE", 1200 + 14 * math.sin(3 * u), y, u, 1, s.scale(y), travel=False,
                       over=lambda p: dict(motion_yaw=.12, face_yaw=.02, emo="scared", look=(0., .55), mouth=0.))
            s.rigs["MAXPALE"] = r
            pale_dress(f)(c, r)
        s.put(y, go)


CUTS.append(("c05_n9", [cut(ROWS, "c05_max_pale", (1653, 850, 2.7), "close"), cut(HALL, "c05_max_leaves", (1200, 830, 1.55), "wide")], [("and he leaves", .78)]))


# ------------------------------------------------------------------ n10: the next day
CORR = "corridor:day"
KIDS = [("X31:teen:f", (905, 985)), ("X36:teen:m", (1040, 960)), ("X58:teen:f", (1170, 950)), ("X47:teen:m", (1295, 962)), ("X52:teen:f", (1420, 985)), ("TANK", (1575, 1012))]


def row_of_kids(f, state, d, t0=0.):
    for i, (who, at) in enumerate(KIDS):
        v = f.t - t0 - .16 * ((i * 5) % 6)
        on = state == "flap" and v > 0
        f.on(who, "flap" if on else ("idle", "talk", "arms_crossed", "idle", "listen", "idle")[i], at, d if on or state != "flap" else -d, t=max(0., v) + .11 * i if on else f.t + .7 * i,
             over=(lambda p: dict(emo="laugh" if on and i % 2 else p.get("emo", "happy"))) if on else (lambda p: dict(emo="neutral", mouth=0.)))


def c05_nobody_flaps(s):
    """You come in with your head down and your shoulders up, ready for it. Nobody looks at you."""
    u, sh = s.u, s.shot
    you = cue(sh, "at you", 2.2)
    with Frame(s) as f:
        row_of_kids(f, "wait", 1)
        w = f.walk("BEN", (760, 1130), (1250, 1130), t0=0., over=lambda p: dict(emo="scared" if u < w.t1 else "surprise", shrug=.030 * (1 - seg(u, you - .4, you)),
                                                                              look=(.6, .8) if u < 1.2 else (.8 * math.sin(4 * u), -.3), face_yaw=.5 if u < w.t1 else .55 * math.sin(2.6 * (u - w.t1)) + .2))


def c05_they_flap_at_rosie(s):
    u = s.u
    with Frame(s) as f:
        row_of_kids(f, "flap", 1, t0=.05)
        k = seg(u, 1.0, 1.35)                                      # his hand goes out to stop them, much too late
        f.on("BEN", "idle", (1130, 1130), 1, over=lambda p: dict(emo="surprise" if u < 1.1 else "sad", look=(.95, .1), face_yaw=.6, mouth=.25 * k, lean=.03 * k,
                                                                 reach={"l": (-.125, -.35), "r": (.135 + .13 * k, -.355 - .24 * k)}))
        f.walk("ROSIE", (1752, 1140), (1480, 1140), t0=-.1, over=lambda p: dict(emo="sad" if u > .7 else "neutral", look=(-.3, .7 if u > .7 else 0.)))


CUTS.append(("c05_n10", [cut(CORR, "c05_nobody_flaps", (1200, 890, 1.65), "full"), cut(CORR, "c05_they_flap_at_rosie", (1330, 890, 1.65), "full")], [("they flap", .63)]))
AIR.update({"c05_piano_crash", "c05_off_the_piano"})

WAIVE.update({
    "POP": {"c05_max_pale"},                                  # Max changes to paler copies of himself (MAXP0..8), nobody comes or goes
    "LOOKALIKE": {"c05_girl_laughs"},                         # the boy in the green puffer jacket sits there in every picture of the hall
    # raised places (stage, back wall): no floor polygon there
    "FEET_OFF_FLOOR": {"c05_hall_full", "c05_tea_lady", "c05_max_leaves", "c05_piano_crash", "c05_off_the_piano"},
    "WALK_IN_PLACE": {"c05_max_leaves"},                      # he walks towards the camera: depth, no sideways way
    # the camera goes from the two to the window / to Rosie and leaves Ben on purpose; knees insert without a face
    "HEAD_EDGE": {"c05_close_your_eyes", "c05_pine_top", "c05_rosie_plan", "c05_knees", "c05_sneakers"},
    # she holds the mask out to the hall, away from the microphone
    # gliding: one arm trails behind him, that is the move
    "ARM_DIR": {"c05_close_your_eyes", "c05_ben_laughs", "c05_aerial", "c05_out_over_them", "c05_eight"},
    # close-up of a flying body: the legs are outside the picture
    "EDGE_CUT": {"c05_ben_laughs"},
    # he lies flat on the lid, arms thrown ahead, and tumbles off it
    "ELBOW": {"c05_piano_crash", "c05_off_the_piano"}, "ELBOW_BACKWARD": {"c05_off_the_piano"},
    # he walks in between: the bubble goes above her head so that it stays off him
    "BUBBLE_FLIP": {"c05_rosie_plan"},
})
