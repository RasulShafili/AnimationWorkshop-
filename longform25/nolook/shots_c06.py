"""Chapter 6: Rosie pays, the first lie, two silent boys under one umbrella, the festival, the rope (helper nlC).
Times come from the spoken words. Small tools are shared with shots_c05 (imported once, one way)."""
import math
import cairo
import nl_kit as q
from nl_kit import Frame, cut, line, oval
from filmkit.lib import K, M, A, FX, OB, X, SL
import nl_places as NP
import nl_places_hall as HL
import nl_places_street as ST
from shots_c05 import ease, seg, bell, cue, high, travel, max_sits, HALL, STAGE, ROWS, CORR, MIC_RO, KIDS, fingers

CUTS = []
AIR = set()
WAIVE = {
    "ELBOW": {"c06_boys_flap", "c06_class_flaps", "c06_book_upside_down", "c06_last_row"},     # the mocking flap: elbows up like wings are the joke
    "FEET_OFF_FLOOR": {"c06_up_the_steps"},                   # stage steps and stage: the walk zone is only the hall floor
    "HEAD_EDGE": {"c06_they_believe", "c06_behind_the_stand", "c06_rosie_boards"},    # the camera pushes past Omar to Max; it tilts down to his shoes; it opens from Rosie to Mom
    "CUT_JUMP": {"c06_next_night"},                           # another night
}
NEW_TIME = set()
MOVES_CAM = {}


def move(k, shot, u):
    fn = MOVES_CAM.get(shot.action)
    return fn(k, shot, u) if fn else k


def flap_sitting(who, t, d=1):
    """arms of the flap on a sitter: over= for f.seat"""
    a = M.pose("flap", t, d, who)

    def pose(p):
        y = p.get("root_y", 0.) + (.127 if p.get("sit") else 0.)
        return dict(emo="laugh", mouth=a["mouth"], arms_front=True, reach={k: (v[0], v[1] + y) for k, v in a["reach"].items()}, elbows={k: (v[0], v[1] + y) for k, v in a["elbows"].items()})
    return pose


# ------------------------------------------------------------------ n1: Rosie pays
BUS, CLASS = "bus:day", "classroom:day"
BOYS = ("X36:teen:m", "X47:teen:m")


def reading(p, u=0., turn=0.):
    """very straight, book up; turn 0..1 = one hand turns a page"""
    return dict(emo="neutral", lean=0., shrug=.012, look=(.55, .45), reach={"r": (.255 - .07 * turn, -.50 - .06 * turn), "l": (.115, -.50)})


def rosie_bus(f, u, turn=0., look=None, emo="neutral"):
    def book(c, r):
        (ax, ay), (bx, by) = r["hands"]["l"][:2], r["hands"]["r"][:2]
        m = r["h"] * K.PPM / K.height("ROSIE")
        OB.book(c, bx + .015 * m, by - .02 * m, m * .95, at="grip", view="side", rot=-.22)
        M.redraw_arm(c, "ROSIE", r, "r")
    s = f.s
    f.watch("ROSIE", 1397, 1)

    def over(p):
        o = reading(p, u, turn)
        y = p.get("root_y", 0.) + (.127 if p.get("sit") else 0.)
        o["reach"] = {k: (v[0], v[1] + y) for k, v in o["reach"].items()}
        o["emo"] = emo
        if look:
            o["look"] = look
        return o
    s.seat("ROSIE", "sit", "rosie", d=1, over=over, after=book)


def c06_boys_flap(s):
    u = s.u
    with Frame(s, live=dict(extra=dict(speed=620))) as f:
        for i, who in enumerate(BOYS):
            f.seat(who, "boy%d" % (i + 1), "sit", d=1, over=flap_sitting(who, u + .16 * i))
        rosie_bus(f, u, bell(u, .5, 1.1), emo="sad" if u > 1. else "neutral")


CLASSMATES = (("X31:teen:f", "r2c1"), ("X58:teen:f", "r2c3"), ("X36:teen:m", "r2c2"), ("X52:teen:f", "r3c4"), ("X47:teen:m", "r2c4"), ("X64:teen:m", "r3c1"))


def c06_class_flaps(s):
    """Behind her back the whole class. She sits like a ruler. One tear is not allowed."""
    u, sh = s.u, s.shot
    st = cue(sh, "very straight", 1.6)
    with Frame(s) as f:
        for i, (who, at) in enumerate(CLASSMATES):
            v = u - .10 - .11 * i
            f.seat(who, at, "sofa", d=1, over=flap_sitting(who, v) if v > 0 else dict(emo="happy"))

        def over(p):
            k = seg(u, st - .25, st + .1)
            y = p.get("root_y", 0.)
            return dict(emo="sad" if u < st - .2 else "neutral", look=(0., .75 - .55 * k), root_y=y + .012 * (1 - k), shrug=.018 * k, face_yaw=.06, motion_yaw=.06, lean=0., arms_front=True, mouth=0.,
                        reach={"l": (-.115, -.475 + y), "r": (.115, -.475 + y)}, blink=1. if 1.0 < u < 1.1 else 0.)
        f.seat("ROSIE", "r1c2", "sofa", d=1, over=over)
        big_book(s, f, k=1.)


def big_book(s, f, k=1.):
    """the open book she holds up: we see the cover, and the cover stands on its head"""
    def paint(c):
        r = s.rigs["ROSIE"]
        (ax, ay), (bx, by) = r["hands"]["l"][:2], r["hands"]["r"][:2]
        m = r["h"] * K.PPM / K.height("ROSIE")
        x, y = (ax + bx) / 2, (ay + by) / 2 - .015 * m
        w, h = .150 * m, .205 * m
        c.save()
        c.translate(x, y)
        for d in (-1, 1):
            c.new_path()
            c.move_to(0, -h / 2)
            c.line_to(d * w, -h / 2 - .012 * m)
            c.line_to(d * w, h / 2 - .012 * m)
            c.line_to(0, h / 2)
            c.close_path()
            K._rgb(c, "c9503f" if d < 0 else "b8433f")
            c.fill_preserve()
            K._rgb(c, "5c2320")
            c.set_line_width(.007 * m)
            c.stroke()
        line(c, [(0, -h / 2), (0, h / 2)], "7e2c28", .012 * m)
        c.rotate(math.pi)                                         # upside down: picture and title of the front cover
        q.label(c, -.075 * m, -.062 * m, .125 * m, .036 * m, "BIRDS", "ffe9b8")
        q.label(c, -.075 * m, .078 * m, .115 * m, .018 * m, "OF OUR TOWN", "ffe9b8")
        line(c, [(-.115 * m, .02 * m), (-.092 * m, -.012 * m), (-.075 * m, .016 * m), (-.058 * m, -.012 * m), (-.035 * m, .02 * m)], "ffe9b8", .010 * m)
        c.restore()
        for (hx, hy), d in (((ax, ay), -1), ((bx, by), 1)):      # thumbs in front of the cover
            sk = K.spec("ROSIE")["skin"]
            px = x + d * w
            line(c, [(px + d * .012 * m, y + .035 * m), (px - d * .030 * m, y + .018 * m)], "7a4030", .036 * m)
            line(c, [(px + d * .012 * m, y + .035 * m), (px - d * .030 * m, y + .018 * m)], sk, .028 * m)
    s.put(1180, paint)


def c06_book_upside_down(s):
    """Her eyes over the edge of the book: they do not move along any line."""
    u = s.u
    with Frame(s) as f:
        for i, (who, at) in enumerate(CLASSMATES):
            f.seat(who, at, "sofa", d=1, over=flap_sitting(who, u + 1.7 + .13 * i))
        f.seat("ROSIE", "r1c2", "sofa", d=1, over=lambda p: dict(emo="sad", look=(0., .3), face_yaw=.06, motion_yaw=.06, lean=0., arms_front=True, mouth=0., shrug=.018,
                                                              reach={"l": (-.115, -.475 + p.get("root_y", 0)), "r": (.115, -.475 + p.get("root_y", 0))}, blink=1. if .8 < u < .93 else 0.))
        big_book(s, f)


CUTS.append(("c06_n1", [cut(BUS, "c06_boys_flap", (1140, 660, 1.75), "medium"), cut(CLASS, "c06_class_flaps", (1070, 815, 2.35), "medium"),
                        cut(CLASS, "c06_book_upside_down", (1022, 800, 5.0), "close")], [("in her class", .26), ("and pretends", .77)]))


# ------------------------------------------------------------------ n2: you decide
def c06_last_row(s):
    """You see it from the last row. You look down, you look up: decided."""
    u, sh = s.u, s.shot
    way, stop = cue(sh, "one way", .5), cue(sh, "make it stop", 1.1)
    with Frame(s, live=dict(extra=dict(speed=620))) as f:
        for i, who in enumerate(BOYS):
            f.seat(who, "boy%d" % (i + 1), "sit", d=1, over=flap_sitting(who, u + .16 * i))
        rosie_bus(f, u)
        k = seg(u, stop, stop + .3)
        f.seat("BEN", "ben", "sit", d=1, over=lambda p: dict(emo="sad" if u < stop else "focused", look=(.9, 0.) if u < way or u > stop else (.3, .85), lean=.05 * k, mouth=0.,
                                                           blink=1. if way < u < way + .12 or stop - .1 < u < stop + .02 else 0.))


def stride_t(who, dist, h):
    """clock of the walk after `dist` pixels, so that the feet stay on the floor"""
    v = M.pose("walk", 4., 1, who)["travel"] / 4.
    return dist / (h * v)


def c06_up_the_steps(s):
    """Friday. Up the steps, alone, and the hand on the microphone."""
    u, sh = s.u, s.shot
    pick = cue(sh, "pick up", 1.1) + .15
    with Frame(s, live=dict(hide=("banner",), extra=dict(eyes="open"))) as f:
        P = HL.QH.pt
        L1, L2 = 1.0, 2.85                                        # metres on the steps, metres to the microphone
        walk = (L1 + L2) * min(1., max(0., (u + .25) / (pick + .25)))
        if walk < L1:
            a = walk / L1
            xm, z, h = -3.38, 10.1 + 1.0 * a, .25 * min(4, math.floor(a * 4) + min(1, (a * 4 % 1) * 2.2))
        else:
            xm, z, h = -3.38 + walk - L1, 11.1, 1.0
        x, y = P(xm, h, z)
        k = HL.QH.pz(z) / K.PPM
        H = K.height("BEN", k)
        there = walk >= L1 + L2 - 1e-6
        v = u - pick

        def go(c):
            if there:
                g = seg(v, 0, .3)
                r = M.draw(c, "idle", "BEN", x, y, u, 1, k, over=s._face("BEN", q.face("BEN", lambda p: dict(emo="sad", look=(.9, 0.), reach={"r": (.13 + .17 * g, -.355 - .30 * g), "l": (-.125, -.35)}))))
            else:
                r = M.draw(c, "walk", "BEN", x, y, stride_t("BEN", walk * HL.QH.pz(z), H), 1, k, travel=False, over=q.face("BEN", dict(emo="sad", look=(.7, .5))))
            s.rigs["BEN"] = r
        s.put(845 if walk < L1 else 702, go)


MOVES_CAM["c06_up_the_steps"] = travel((1000, 690, 1.75), (1130, 640, 2.5), .3, 2.3)
CUTS.append(("c06_n2", [cut(BUS, "c06_last_row", (850, 670, 1.5), "medium"), cut(HALL, "c06_up_the_steps", (1000, 690, 1.75), "wide")], [("on friday", .48)]))


# ------------------------------------------------------------------ b1 + n3: the first lie
MIC_B = .90                          # height of the stand: the head of the microphone is at his mouth
BM = (1128, 974)                     # Ben at the microphone


def ben_at_mic(f, emo, look, grip=1., side=None, **o):
    s = f.s

    def over(p):
        k = s.scale(BM[1])
        w = {**p, "reach": {"l": (-.125, -.35), "r": (.135, -.355)}, **{a: b for a, b in o.items() if a in ("lean", "root_y", "shrug")}}
        hold = A.touch(dict(w), "BEN", BM[0], BM[1], k, r=(1197, 834))["reach"]["r"]
        r = (.135 + (hold[0] - .135) * grip, -.355 + (hold[1] + .355) * grip)
        return dict(emo=emo, look=look, reach={"l": (-.125, -.35), "r": r}, **o)
    f.on("BEN", "idle", BM, 1, over=over, side=side)


def c06_the_lie(s):
    """Close to the microphone. The words cost him everything."""
    u, sh = s.u, s.shot
    made = cue(sh, "i made", .7)
    with Frame(s, live=dict(extra=dict(eyes="open", heads=False, hide=("banner",), mic_h=MIC_B))) as f:
        ben_at_mic(f, "sad", (.6, .35) if u < made else (.2, .8), face_yaw=.34, face_roll=.05 * seg(u, made, made + .3), blink=1. if made - .12 < u < made else 0., lean=.02 + .012 * math.sin(2.1 * u), root_y=.006 * math.sin(2.8 * u))


CUTS.append(("c06_b1", [cut(STAGE, "c06_the_lie", (1175, 765, 2.8), "close", True)]))


def c06_it_is_said(s):
    """Silence. His hand slides off the microphone; he does not know where to look."""
    u, sh = s.u, s.shot
    told = cue(sh, "told", 1.6)
    with Frame(s, live=dict(extra=dict(eyes="open", heads=False, hide=("banner",), mic_h=MIC_B))) as f:
        k = seg(u, .7, 1.4)
        ben_at_mic(f, "sad" if u < told + .2 else "shame", (.2 - .6 * seg(u, 1.2, 1.6), .8), grip=1 - k, face_yaw=.34 - .5 * seg(u, 1.1, 1.7), root_y=.010 * k, shrug=-.008 * k,
                   blink=1. if 2.0 < u < 2.16 else 0.)


def c06_they_believe(s):
    """Shoulders sink, people nod: at last a normal answer. Omar cannot believe it; Max looks at the floor, he knows better."""
    u, sh = s.u, s.shot
    a = cue(sh, "they believe", 1.0)
    with Frame(s, live=dict(extra=dict(eyes=[(0, "open"), (.25, "relax")]))) as f:
        f.seat("OMAR", "lead", d=1, over=lambda p: dict(emo="shock" if u < a else "sad", look=(.3, -.35), mouth=.2 * (u < a)))
        max_sits(f, covered=False, over=lambda p: dict(emo="neutral" if u < .5 else "shame", look=(-.2, -.3) if u < .5 else (-.1, .95), face_roll=.05 * seg(u, .5, .9), mouth=0.))


MOVES_CAM["c06_they_believe"] = travel((1240, 800, 1.3), (1500, 850, 2.05), .7, 2.0)
CUTS.append(("c06_n3", [cut(STAGE, "c06_it_is_said", (1126, 726, 4.6), "close"), cut(ROWS, "c06_they_believe", (1240, 800, 1.3), "wide")], [("and it's the first", .58)]))


# ------------------------------------------------------------------ n4: applause and pudding
CLAPPERS = [(640, 1092, "ffdab8", "699447"), (838, 1118, "a46547", "e9aa38"), (1052, 1100, "ffe4cb", "be4b48"), (1262, 1120, "df9e70", "92538b"), (1470, 1096, "a46547", "e27344"), (1668, 1114, "ffe4cb", "308267")]


def clapping(c, x, top, beat, skin, sleeve):
    """two raised hands of somebody in the first row, seen from behind him; beat = claps"""
    gap = 6 + 40 * abs(math.sin(math.pi * beat))
    for d in (-1, 1):
        hx, hy = x + d * gap, top - 5 * math.cos(2 * math.pi * beat)
        ex, ey = x + d * 74, top + 118
        line(c, [(ex, ey), (ex + d * 6, ey + 130)], "42303a", 58)
        line(c, [(ex, ey), (hx + d * 9, hy + 30)], "42303a", 52)
        line(c, [(ex, ey), (ex + d * 6, ey + 130)], sleeve, 49)
        line(c, [(ex, ey), (hx + d * 9, hy + 30)], sleeve, 43)
        for i in range(4):
            a = (hx + d * (4 + 5 * i), hy - 2 + 3 * i)
            b = (hx - d * 1 + d * 6 * i, hy - 38 + 5 * i)
            line(c, [a, b], "5e3a2c", 15)
        oval(c, hx + d * 6, hy + 8, 20, 24, skin, "5e3a2c", 3)
        for i in range(4):
            a = (hx + d * (4 + 5 * i), hy - 2 + 3 * i)
            b = (hx - d * 1 + d * 6 * i, hy - 38 + 5 * i)
            line(c, [a, b], skin, 10)


def c06_they_clap(s):
    """The head teacher slaps his back so hard that he bows."""
    u, sh = s.u, s.shot
    slap = cue(sh, "clap", .6) + .1
    with Frame(s, live=dict(extra=dict(eyes="clap", hide=("banner",), mic_h=MIC_B))) as f:
        hit = math.exp(-5 * max(0., u - slap)) * (u > slap)
        k = seg(u, slap - .3, slap)
        f.on("HEAD", "idle", (985, 968), 1, over=lambda p: dict(emo="happy", mouth=.45, look=(.9, .1), reach={"r": (.13 + .15 * k, -.40 - .30 * bell(u, slap - .45, slap + .05) - .15 * k), "l": (-.125, -.35)}))
        f.on("BEN", "idle", BM, 1, over=lambda p: dict(emo="shame" if u < slap or u > slap + .5 else "surprise", look=(.2, .8), lean=.16 * hit, face_roll=.18 * hit, root_x=.03 * hit, mouth=.3 * hit))
        f.on("TEACHER", "clap", (1420, 974), -1)
        for i, (x, top, sk, col) in enumerate(CLAPPERS):
            s.put(1300 + i, lambda c, i=i, x=x, top=top, sk=sk, col=col: clapping(c, x, top, u * (3.4 + .35 * (i % 3)) + .37 * i, sk, col))


def pudding(c, x, y, m, drop=0.):
    """a pudding on a plate, bottom at (x, y); wobbles after landing"""
    w = 1 + .16 * math.sin(26 * drop) * math.exp(-6 * drop) if drop > 0 else 1.
    c.save()
    c.translate(x, y)
    oval(c, 0, -.012 * m, .105 * m, .026 * m, "ffffff", "8d8172", .006 * m)
    c.scale(w, 2 - w)
    for col, pts in (("f0c25e", [(-.072, -.018), (-.052, -.118), (.052, -.118), (.072, -.018)]), ("9a5426", [(-.056, -.094), (-.052, -.122), (.052, -.122), (.056, -.094), (.026, -.078), (-.006, -.094), (-.030, -.074)])):
        c.new_path()
        for a, b in pts:
            c.line_to(a * m, b * m)
        c.close_path()
        K._rgb(c, col)
        c.fill_preserve()
        K._rgb(c, "6a3a20")
        c.set_line_width(.006 * m)
        c.stroke()
    c.restore()


def c06_extra_pudding(s):
    """Pudding. And another pudding. He never wanted one less."""
    u, sh = s.u, s.shot
    one, two = cue(sh, "gives you", .7), cue(sh, "extra", 1.2) + .25
    with Frame(s, live=dict(extra=dict(gravy=False))) as f:
        T = (1010, 838)                                            # middle of the tray
        m = s.scale(1060) * K.PPM

        def tray(c, r):
            c.save()
            c.translate(*T)
            c.rectangle(-.25 * m, -.012 * m, .50 * m, .035 * m)
            K._rgb(c, "d8653f")
            c.fill_preserve()
            K._rgb(c, "6a2f22")
            c.set_line_width(.007 * m)
            c.stroke()
            c.restore()
            for t0, dx in ((one, .035), (two, .175)):
                v = u - t0
                if v > 0:                                          # standing on the tray
                    pudding(c, T[0] + dx * m, T[1] - .010 * m, m, v)
            for d, hand in ((-1, "l"), (1, "r")):
                x, y = r["hands"][hand][:2]
                oval(c, x, y, .030 * m, .024 * m, K.spec("BEN")["skin"], "7a4030", .005 * m)

        def grab(p):
            w = dict(p, reach={})
            return A.touch(w, "BEN", 800, 1060, s.scale(1060), l=(T[0] - .19 * m, T[1] + .012 * m), r=(T[0] + .10 * m, T[1] + .016 * m))["reach"]
        f.on("BEN", "idle", (800, 1060), 1, after=tray, over=lambda p: dict(emo="sad" if u < two else "shame", look=(.8, .75), reach=grab(p), mouth=0., root_y=.006 * bell(u, two, two + .2)))
        PICK = (1160, 738)                                         # behind the counter, where the full plates stand
        spots = [(t0, (T[0] + dx * m, T[1] - .010 * m)) for t0, dx in ((one, .035), (two, .175))]
        hand, held = PICK, False
        for t0, (x, y) in spots:
            if t0 - .42 < u <= t0:
                w = ease((u - t0 + .42) / .42)
                hand, held = (PICK[0] + (x + .10 * m - PICK[0]) * w, PICK[1] + (y - .02 * m - PICK[1]) * w - 22 * math.sin(math.pi * w)), True
            elif t0 < u < t0 + .30:
                w = ease((u - t0) / .30)
                hand = (x + .10 * m + (PICK[0] - x - .10 * m) * w, y - .02 * m + (PICK[1] - y + .02 * m) * w - 15 * math.sin(math.pi * w))
        DX, DY = 1165, 935
        g = max(bell(u, one - .5, one + .3), bell(u, two - .5, two + .3))

        def give(p):
            w = A.touch(dict(p, reach={"l": (-.15, -.45), "r": (.15, -.45)}), "DINNER", DX, DY, s.scale(DY), l=hand)
            return dict(emo="happy", mouth=.35 + .2 * g, look=(-.8, .4), lean=-.10 * g, reach=w["reach"])
        f.on("DINNER", "idle", (DX, DY), -1, over=give)

        def arm(c):                                                # over the counter: arm, plate, fingers
            r = s.rigs["DINNER"]
            if not (held or g > .05):
                return
            c.save()
            c.rectangle(0, 0, 2400, 1400)
            c.clip()
            M.redraw_arm(c, "DINNER", r, "l")
            c.restore()
            x, y = r["hands"]["l"][:2]
            if held:
                pudding(c, x - .10 * m, y + .02 * m, m)
            oval(c, x, y, .034 * m, .028 * m, K.spec("DINNER")["skin"], "4a2a1c", .005 * m)
        s.put(1061, arm)


CUTS.append(("c06_n4", [cut(STAGE, "c06_they_clap", (1140, 850, 1.72), "medium"), cut("hatch:day", "c06_extra_pudding", (1010, 700, 1.9), "medium")], [("the dinner", .42)]))


# ------------------------------------------------------------------ o1 b2 o2: the corridor
OM, BN = (1010, 1120), (1330, 1120)


def folded(c, r, m, rot=-.42):
    """the huge umbrella, folded, over his shoulder"""
    x, y = r["hands"]["l"][:2]
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    n = m * 1.45
    OB.big_umbrella(c, 0, 0, n, width=3.2, open_=0, at="grip", col="fc5547", stripe="ffcf77")
    for pts, a, b, w in (([(0, .06), (0, -.14)], "392339", "dda350", .046), ([(-.12, .08), (-.10, .13), (-.03, .13), (0, .08), (0, .03)], "392339", "ce5940", .060)):   # golden mast, orange hook
        pts = [(px * n, py * n) for px, py in pts]
        line(c, pts, a, w * n)
        line(c, pts, b, (w - .018) * n)
    c.restore()
    oval(c, x, y, .040 * m, .040 * m, K.spec("OMAR")["skin"], "3f2418", .006 * m)


def omar_corr(f, over):
    m = f.s.scale(OM[1]) * K.PPM
    f.on("OMAR", "idle", OM, 1, after=lambda c, r: folded(c, r, m), side=1,
         over=lambda p: {"reach": {"l": (-.20, -.44), "r": (.13, -.36)}, **over(p)})


def by_the_lockers(f):
    """a girl at the lockers grins at the new, normal Ben; she stays through the whole talk"""
    f.on("X52:teen:f", "idle", (1545, 965), -1, over=lambda p: dict(emo="happy" if f.t % 2.6 < 1.7 else "smile", look=(-.9, .1), root_y=.004 * math.sin(2.2 * f.t)))


def c06_omar_asks(s):
    u, sh = s.u, s.shot
    told, dont = cue(sh, "i told", .9), cue(sh, "you don't lie", 1.4)
    with Frame(s) as f:
        by_the_lockers(f)
        omar_corr(f, lambda p: dict(emo="sad" if u < told else "angry" if u < dont + .7 else "sad", look=(.9, 0.), lean=.03 * seg(u, told, told + .3), reach={"l": (-.20, -.44), "r": (.15 + .06 * bell(u, told, dont + .6), -.38 - .16 * bell(u, told, dont + .6))}))
        f.on("BEN", "idle", BN, -1, over=lambda p: dict(emo="sad" if u < dont else "shame", look=(-.8, .1) if u < dont else (-.3, .9)))


def c06_for_rosie(s):
    u = s.u
    with Frame(s) as f:
        by_the_lockers(f)
        omar_corr(f, lambda p: dict(emo="sad", look=(.9, 0.)))
        f.on("BEN", "idle", BN, -1, side=-1, over=lambda p: dict(emo="sad", look=(-.9, -.05) if u < 1.1 else (-.6, .4), face_yaw=-.45, face_roll=-.03, reach={"r": (.125, -.35), "l": (-.15 - .03 * bell(u, 0, .9), -.40 - .08 * bell(u, 0, .9))}))


def c06_did_you_ask(s):
    """Quiet. No anger any more. That is worse."""
    u, sh = s.u, s.shot
    her = cue(sh, "ask her", .4)
    with Frame(s) as f:
        by_the_lockers(f)
        omar_corr(f, lambda p: dict(emo="sad", look=(.9, 0.) if u < her + 1.0 else (.2, .7), face_yaw=.45, face_roll=.05 * seg(u, her, her + .3), blink=1. if her + .85 < u < her + .98 else 0.))
        f.on("BEN", "idle", BN, -1, over=lambda p: dict(emo="surprise" if u > her + .1 else "sad", look=(-.9, .0)))


CUTS += [("c06_o1", [cut(CORR, "c06_omar_asks", (1165, 890, 2.0), "medium", True)]),
         ("c06_b2", [cut(CORR, "c06_for_rosie", (1240, 850, 2.6), "close", True)]),
         ("c06_o2", [cut(CORR, "c06_did_you_ask", (1080, 850, 3.0), "close", True)])]


# ------------------------------------------------------------------ n5: one umbrella, one gap
STREET = "street:rain"
Y5 = 1010
GAP = 215


def under_one(f, x, t, omar=None, ben=None):
    """both walk to the right under the huge umbrella, a clear gap between them. x = Omar's feet, t = clock of the walk"""
    s = f.s
    k = s.scale(Y5)
    m = k * K.PPM
    s.put(900, lambda c: ST.rain(c, s.u + .4, 1.9, seed=5))       # behind them: it still pours outside the umbrella

    def omar(c, over=omar):
        def pose(p):
            o = dict(emo="sad", look=(.6, .25), mouth=0.)
            o.update(over(p) if over else {})
            return {**o, "reach": {**p.get("reach", {"l": (-.135, -.37)}), "r": (.262, -.56)}}
        r = M.draw(c, "walk", "OMAR", x, Y5, t, 1, k, travel=False, over=q.face("OMAR", pose))
        s.rigs["OMAR"] = r
        q.umbrella(c, *r["hands"]["r"][:2], m, 3, 9.)
        oval(c, *r["hands"]["r"][:2], .036 * m, .036 * m, K.spec("OMAR")["skin"], "3f2418", .006 * m)
    f.watch("OMAR", x, 1)
    s.put(Y5, omar)
    h1, h2 = K.height("OMAR", k), K.height("BEN", k)
    v1, v2 = (M.pose("walk", 4., 1, w)["travel"] for w in ("OMAR", "BEN"))

    def benny(c):
        s.rigs["BEN"] = M.draw(c, "walk", "BEN", x + GAP, Y5 + 6, t * h1 * v1 / (h2 * v2) + .4, 1, k, travel=False,
                               over=q.face("BEN", lambda p: {**dict(emo="sad", look=(.4, .75), mouth=0.), **(ben(p) if ben else {})}))
    s.put(Y5 + 6, benny)
    return h1 * v1 / 4.


def omar_x(t):
    k = SL.ppm("nl_street:storm", Y5) / K.PPM
    return K.height("OMAR", k) * M.pose("walk", 4., 1, "OMAR")["travel"] / 4. * t


def dry(x, foot=None):
    """no rain under the canopy: x = Omar's feet. The rain falls a little to the left."""
    k = s_k = SL.ppm("nl_street:storm", Y5)
    hx, hy = x + .262 * 1.62 * k, Y5 - .56 * 1.62 * k
    top, r = hy - (.18 + .49 + .30 * 1.6) * k + .02 * k, 1.56 * k
    return [(hx - r, top), (hx - .8 * r, top + .16 * k), (hx - .4 * r, top + .24 * k), (hx + .4 * r, top + .24 * k), (hx + .8 * r, top + .16 * k), (hx + r, top), (hx + r - 40, Y5 + 40), (hx - r - 40, Y5 + 40)]


def c06_walk_home(s):
    with Frame(s, live=dict(extra=dict(clock=(16, 5), plate="full", dry=dry(640 + omar_x(.92 * s.u))))) as f:
        t = .92 * s.u
        under_one(f, 640 + omar_x(t), t, ben=lambda p: dict(look=(-.7, .1), face_yaw=-.1) if 1.5 < s.u < 2.4 else {})


def c06_omar_says_nothing(s):
    """He takes a breath, the mouth opens. It closes again."""
    u, sh = s.u, s.shot
    a = cue(sh, "omar always", 1.8)
    with Frame(s, live=dict(extra=dict(clock=(16, 7), plate="full", dry=dry(640 + omar_x(.92 * (u + 2.6)))))) as f:
        t = .92 * (u + 2.6)
        w = seg(u, a - .25, a + .05) - seg(u, a + .75, a + .95)
        under_one(f, 640 + omar_x(t), t, omar=lambda p: dict(mouth=.50 * w, look=(.95 * seg(u, a - .5, a - .2), .05 + .65 * seg(u, a + .9, a + 1.2)), shrug=.020 * w, emo="neutral" if w > .2 else "sad", face_yaw=.55),
                  ben=lambda p: dict(look=(-.8, .0), face_yaw=-.15) if a - .1 < u < a + 1.1 else {})


def follow(k, shot, u):
    x = 640 + omar_x(.92 * (u + 2.6)) + 105
    return dict(k, cx=x, cy=812, z=3.7 * (1 + .012 * u))


MOVES_CAM["c06_omar_says_nothing"] = follow
MOVES_CAM["c06_walk_home"] = lambda k, shot, u: dict(k, cx=960 + .62 * omar_x(.92 * u), cy=780, z=1.5)


def c06_mask_on_pillow(s):
    """The door opens, a stripe of light falls on it. The drawn eyes look up at you."""
    u, sh = s.u, s.shot
    k = seg(u, .15, .95)
    with Frame(s, live=dict(extra=dict(mask=True, needles=True))) as f:
        def shade(c):
            c.save()
            for a, x in ((.34, 0), (.20, 26)):
                c.new_path()
                w = 2500 * k + x
                c.move_to(w - 260, -20)
                c.line_to(2500, -20)
                c.line_to(2500, 1400)
                c.line_to(w + 120, 1400)
                c.close_path()
                K._rgb(c, "0a1730", a)
                c.fill()
            c.restore()
        s.put(2000, shade)


CUTS.append(("c06_n5", [cut(STREET, "c06_walk_home", (960, 780, 1.5), "full"), cut(STREET, "c06_omar_says_nothing", (1300, 835, 2.75), "close"),
                        cut("ben_room:night+pillow", "c06_mask_on_pillow", (1200, 620, 1.05), "wide")], [("but he doesn't", .26), ("and at home", .63)]))
MOVES_CAM["c06_mask_on_pillow"] = travel((1200, 640, .95), (1200, 570, 1.45), .2, 3.2)


# ------------------------------------------------------------------ r1 n6: the nod
BR = "ben_room:night"


def ben_bed(f, over, u=0.):
    def mask_in_hands(c, r):
        (ax, ay), (bx, by) = r["hands"]["l"][:2], r["hands"]["r"][:2]
        m = r["h"] * K.PPM / K.height("BEN")
        q.mask(c, (ax + bx) / 2, (ay + by) / 2 + .01 * m, m)
        fingers(c, ax, ay, m, 1, "BEN")
        fingers(c, bx, by, m, -1, "BEN")

    def both(p):
        o = over(p)
        y = o.get("root_y", p.get("root_y", 0.))
        return {**o, "arms_front": True, "reach": {"l": (-.124, -.425 + y), "r": (.124, -.425 + y)}}
    def after(c, r):
        q.costume(c, r, dict(f.data, crutch=False), f.t)
        r["d"] = -1
        mask_in_hands(c, r)
    f.s.seat("BEN", "sofa", "bed", d=-1, after=after, over=q.face("BEN", on_the_edge(both)))


def on_the_edge(over, hip=.075, leg=.262):
    """the bed is high: he sits on its very edge and his legs reach down to the floor"""
    def pose(p):
        base = dict(p, root_y=p.get("root_y", 0.) + hip)
        o = over(base)
        o.setdefault("root_y", base["root_y"])
        o["ankles"] = {k: (v[0], v[1] + leg) for k, v in p["ankles"].items()}
        return o
    return pose


def c06_so_it_was_a_swing(s):
    """Rosie in the door, arms round herself. She makes it easy for him, and that hurts."""
    u, sh = s.u, s.shot
    with Frame(s, live={}) as f:
        f.on("ROSIE", "arms_crossed", (690, 965), 1, side=1, over=lambda p: dict(emo="sad", look=(.9, .1) if u < 1.2 else (.4, .7), lean=-.03))
        ben_bed(f, lambda p: dict(emo="surprise" if u < .5 else "sad", look=(-.9, 0.), face_yaw=-.5, mouth=.12 * (u < .5)))


CUTS.append(("c06_r1", [cut(BR, "c06_so_it_was_a_swing", (1100, 745, 1.5), "medium", True)]))


def c06_the_nod(s):
    """The mouth opens for the no. It closes. He nods, once, and looks at the mask."""
    u, sh = s.u, s.shot
    no, nod = cue(sh, "no", .9), cue(sh, "nod", 2.2)
    with Frame(s, live={}) as f:
        o = seg(u, no - .55, no - .2) - seg(u, no + .3, no + .6)
        n = bell(u, nod - .1, nod + .5)
        ben_bed(f, lambda p: dict(emo="sad" if u < nod else "shame", look=(-.9, -.05) if u < nod - .1 else (-.2, .95), face_yaw=-.40 + .15 * seg(u, nod, nod + .5), mouth=.40 * o, shrug=.018 * o,
                                  root_y=p.get("root_y", 0) + .030 * n, face_roll=-.20 * n, lean=-.05 * n, blink=1. if nod < u < nod + .3 else 0.))


CUTS.append(("c06_n6", [cut(BR, "c06_the_nod", (1565, 735, 3.1), "close")]))


# ------------------------------------------------------------------ n7: nothing flies
def c06_one_night(s):
    """The open sky, the pine, the moon. He stands on the floor."""
    with Frame(s, live=dict(extra=dict(lamp=False))) as f:
        k = seg(s.u, .25, .60) - seg(s.u, 1.15, 1.6)               # a hand on the glass, then it comes down again
        f.on("BEN", "idle", (1118, 1000), 1, wear=dict(view="back"), over=lambda p: dict(motion_yaw=0., lean=0., root_y=.004 * math.sin(2 * s.u) + .010 * seg(s.u, 1.2, 1.7), shrug=-.010 - .010 * seg(s.u, 1.2, 1.7),
                                                                                         reach={"l": (-.125, -.35), "r": (.135 + .06 * k, -.355 - .40 * k)}))


def c06_next_night(s):
    """The next night: he does not even look out of the window."""
    u = s.u
    with Frame(s, live=dict(extra=dict(lamp=False))) as f:
        def dark(c):                                               # lamp off, only the moon: a cold soft light over the bed
            c.save()
            c.set_operator(cairo.OPERATOR_MULTIPLY)
            K._rgb(c, "7c8fc4")
            c.paint()
            c.restore()
            g = cairo.RadialGradient(1500, 720, 40, 1500, 760, 620)
            g.add_color_stop_rgba(0, .78, .88, 1, .30)
            g.add_color_stop_rgba(.5, .78, .88, 1, .13)
            g.add_color_stop_rgba(1, .78, .88, 1, 0)
            c.set_source(g)
            c.paint()
        s.put(1900, dark)
        f.s.seat("BEN", "sad_sofa", "bed", d=-1, after=lambda c, r: (q.costume(c, r, dict(f.data, crutch=False), f.t), hood_up(c, r, -1)), over=q.face("BEN", on_the_edge(lambda p: dict(emo="sad", look=(-.9, -.3) if u < .7 else (-.1, .9), face_yaw=-.45 + .35 * seg(u, .7, 1.1)))))


CLOCK = (16, 42)


def c06_clock_stops(s):
    """Tick, tick, tick. The second hand trembles and stands."""
    u, sh = s.u, s.shot
    stop = cue(sh, "stops", .7)
    n = math.floor(min(u, stop) * 2 + 1e-6)
    v = u - stop
    sec = 21 + n + (.35 * math.sin(40 * v) * math.exp(-6 * v) if v > 0 else 0.)
    with Frame(s, live=dict(extra=dict(clock=CLOCK, sec=sec, turn=.9 if u < stop else .9 + .06 * math.sin(3 * v) * math.exp(-v)))):
        pass


def c06_biscuits_soup(s):
    """FOR THE WIND. Nobody came for them: they swell, sink and are soup."""
    u, sh = s.u, s.shot
    a = min(.12, cue(sh, "go soft", .4) - .1)
    k = seg(u, a, a + 1.3)
    with Frame(s, live=dict(extra=dict(plate="soup", inside="light", open=.35))) as f:
        if k < 1:
            def full(c):
                x, y, m = ST.SX, ST.SY + 12, ST.SM * 1.35
                c.save()
                c.rectangle(0, 0, 2400, y - .012 * m)
                c.clip()
                c.push_group()
                c.translate(x, y + .02 * m)
                c.scale(1 + .10 * k, 1 - .55 * k)
                c.translate(-x, -y - .02 * m)
                ST.biscuit_plate(c, x, y, m, "full", u, None)
                c.set_operator(cairo.OPERATOR_ATOP)                 # soaked: darker from the first moment
                K._rgb(c, "7a4a22", .20 + .28 * seg(u, 0., .5))
                c.paint()
                c.set_operator(cairo.OPERATOR_OVER)
                c.pop_group_to_source()
                c.paint_with_alpha(1 - ease((k - .45) / .55))
                c.restore()
            s.put(600, full)


CUTS.append(("c06_n7", [cut(BR, "c06_one_night", (1140, 735, 1.75), "medium"), cut(BR, "c06_next_night", (1500, 760, 1.75), "medium"),
                        cut("street:rain+tower", "c06_clock_stops", (1200, 540, 2.3), "medium"), cut("street:rain+sill", "c06_biscuits_soup", (1200, 900, 1.7), "medium")],
             [("or the next", .25), ("the church", .42), ("the biscuits", .68)]))
MOVES_CAM["c06_biscuits_soup"] = travel((1200, 880, 1.55), (1200, 955, 2.5), .1, 2.4)
NEW_TIME.update({"c06_n7_01", "c06_n7_02"})


# ------------------------------------------------------------------ n8: the festival
MORE = [(90 + (i * 397) % 2230, 90 + (i * 173) % 500, 5 + (i * 5) % 6, i % 10) for i in range(24)]


def c06_forty_balloons(s):
    """they rise like lanterns: 14 of the set and 24 small ones far away"""
    import nl_fest_parts as FP
    with Frame(s, live=dict(crowd="look")):
        s.put(4, lambda c: FP.fleet(c, s.u, [(x, y - 7 * s.u, m, d) for x, y, m, d in MORE], "dusk", seed=3))


def c06_thirty_thousand(s):
    with Frame(s, live=dict(crowd="look")) as f:
        pass


BASKET = (948, 850)                  # Rosie's feet inside the basket (head and shoulders over the rim)


def rosie_in_basket(s, up=0., **kw):
    """behind the front of the basket; rises with it"""
    m = 1120 / 6.2
    x = BASKET[0] + .10 * m * math.sin(.8 * s.u) * min(1, up)
    s.put(930, lambda c: s.rigs.__setitem__("ROSIE", M.draw(c, kw.get("move", "idle"), "ROSIE", x, BASKET[1] - up * m, s.u, 1, s.scale(975), over=dict(no_shadow=True, _mq_air=True, **kw.get("over", {})))))


def c06_rosie_boards(s):
    """She stands in the coral basket and shows Mom her winning ticket. She looks once along the fence, and looks away."""
    u, sh = s.u, s.shot
    look = cue(sh, "she doesn't", 1.6)
    with Frame(s, live=dict(crowd="look", up=0., burn=.45 + .4 * bell(u, 1.1, 1.8))) as f:
        late = u > look + .55
        up = seg(u, -.2, .2) - seg(u, look - .1, look + .3)

        def ticket(c):
            r = s.rigs["ROSIE"]
            x, y = r["hands"]["r"][:2]
            m = 1120 / 6.2
            c.save()
            c.translate(x + .02 * m, y - .06 * m)
            c.rotate(-.12 + .10 * math.sin(9 * u) * up)
            c.rectangle(-.24 * m, -.24 * m, .48 * m, .25 * m)
            K._rgb(c, "ffd75a")
            c.fill_preserve()
            K._rgb(c, "8a5a1e")
            c.set_line_width(.016 * m)
            c.stroke()
            q.label(c, 0, -.115 * m, .40 * m, .17 * m, "WINNER", "a8322e")
            c.restore()
            oval(c, x, y, .040 * m, .036 * m, K.spec("ROSIE")["skin"], "7a4030", .006 * m)
        rosie_in_basket(s, move="idle", over=dict(emo="happy" if u < look else "sad" if late else "neutral", mouth=.35 * (u < look), look=(-.5, -.6) if late else (.9, .1), face_yaw=-.35 if late else .45, arms_front=True,
                                                  root_y=-.012 * abs(math.sin(7 * u)) * up, reach={"l": (-.13, -.42), "r": (.20 + .10 * up, -.50 - .36 * up)}))
        s.put(931, lambda c: up > .02 and ticket(c))
        f.on("MOM", "wave", (1560, 985), -1, over=lambda p: dict(emo="happy"))


CUTS.append(("c06_n8", [cut("festival:dusk", "c06_forty_balloons", (1200, 600, .92), "wide"), cut("festival:dusk+ots", "c06_thirty_thousand", (1200, 760, 1.2), "wide"),
                        cut("festival:dusk+field", "c06_rosie_boards", (1290, 745, 1.45), "medium")], [("thirty thousand", .4), ("rosie has", .63)]))


MOVES_CAM["c06_rosie_boards"] = travel((1085, 655, 2.5), (1290, 745, 1.5), lambda sh: cue(sh, "she doesn't", 1.6) - .5, lambda sh: cue(sh, "she doesn't", 1.6) + .5)


# ------------------------------------------------------------------ n9: on the ground
def hood_up(c, r, d):
    """the hood over his hair: a ring of blue cloth round the face"""
    x, y, R = r["head"]
    c.save()
    c.translate(x, y)
    c.rotate(r.get("pose", {}).get("face_roll", 0.))
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.new_path()
    c.move_to(-d * .62 * R, 1.10 * R)
    c.curve_to(-d * 1.55 * R, .75 * R, -d * 1.50 * R, -1.30 * R, -d * .05 * R, -1.36 * R)
    c.curve_to(d * 1.10 * R, -1.36 * R, d * 1.32 * R, -.30 * R, d * .98 * R, .62 * R)
    c.curve_to(d * .86 * R, .92 * R, d * .70 * R, 1.05 * R, d * .52 * R, 1.10 * R)
    c.close_path()
    c.new_sub_path()
    c.save()
    c.translate(d * .20 * R, .03 * R)
    c.scale(.80 * R, .88 * R)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()
    K._rgb(c, K.BLUE)
    c.fill_preserve()
    K._rgb(c, "164787")
    c.set_line_width(.055 * R)
    c.stroke()
    c.new_path()
    c.move_to(-d * .72 * R, .55 * R)
    c.curve_to(-d * 1.02 * R, .1 * R, -d * .95 * R, -.75 * R, -d * .35 * R, -1.08 * R)
    c.set_line_width(.045 * R)
    c.stroke()
    c.restore()


def c06_behind_the_stand(s):
    """Hood up. Everybody looks up; you look at your shoes, and the shoes stand on the grass."""
    u, sh = s.u, s.shot
    g = cue(sh, "on the ground", 2.8)
    with Frame(s, live=dict(crowd="look")) as f:
        f.on("BEN", "slump", "hero", 1, after=lambda c, r: hood_up(c, r, 1), over=lambda p: dict(emo="sad", look=(.55, -.75) if u < 1.3 else (.2, .9), face_yaw=.35, face_roll=-.05 if u < 1.3 else .06))


def c06_mask_is_gone(s):
    """His pillow at home, evening light: only the print of the mask and three green needles."""
    with Frame(s, live=dict(extra=dict(mask=False))) as f:
        def dent(c):
            m = 2500.                                              # same place and size as the mask of c06_n5
            for dy, col, a in ((10, "ffffff", .55), (0, "b98476", .50)):
                c.save()
                c.translate(1200, 560 + dy)
                c.scale(m, m)
                w, h = .35, .16
                c.new_path()
                c.move_to(-w * .5, -h * .10)
                c.curve_to(-w * .5, -h * .62, -w * .12, -h * .50, 0, -h * .40)
                c.curve_to(w * .12, -h * .50, w * .5, -h * .62, w * .5, -h * .10)
                c.curve_to(w * .5, h * .62, w * .14, h * .60, 0, h * .18)
                c.curve_to(-w * .14, h * .60, -w * .5, h * .62, -w * .5, -h * .10)
                c.close_path()
                c.restore()
                K._rgb(c, col, a)
                c.fill()
            for x, y, a in ((1420, 520, -.75), (1475, 560, -.35), (1390, 625, .5)):      # three needles stayed behind
                pts = [(x, y), (x + 100 * math.cos(a), y + 100 * math.sin(a))]
                line(c, pts, "173526", 15)
                line(c, pts, "57a070", 9)
        s.put(600, dent)


MOVES_CAM["c06_behind_the_stand"] = travel((1500, 760, 1.75), (1561, 975, 3.2), lambda sh: cue(sh, "on the ground", 2.8) - .25, lambda sh: cue(sh, "on the ground", 2.8) + .45)
MOVES_CAM["c06_mask_is_gone"] = travel((1200, 640, 1.0), (1230, 590, 1.3), 0., 2.)
CUTS.append(("c06_n9", [cut("lawn:dusk+stand", "c06_behind_the_stand", (1500, 760, 1.75), "medium"), cut("ben_room:dusk+pillow", "c06_mask_is_gone", (1200, 640, 1.0), "wide")], [("like everybody", .70)]))


# ------------------------------------------------------------------ n10: the rope
def c06_nine_oh_eight(s):
    with Frame(s, live=dict(crowd="look", torn=False, rosie=False, clock=(21, 8))):
        pass


def snap_time(shot):
    return cue(shot, "snaps", 1.1)


def c06_rope_snaps(s):
    """Three threads, two, one. Then the camera sees what hung on it."""
    u = s.u
    snap = snap_time(s.shot)
    n = 3 if u < snap - .72 else 2 if u < snap - .34 else 1 if u < snap else 0
    v = max(0., u - snap)
    up = .45 * min(1., v / max(.3, s.shot.duration - snap)) ** 1.5      # c07_gone starts at .45 m: no jump at the cut
    with Frame(s, live=dict(crowd="look", threads=n, up=up, burn=.5)):
        rosie_in_basket(s, up, over=dict(emo="surprise" if v > .25 else "neutral", look=(.7, .8) if v > .2 else (-.4, -.5), face_yaw=.4 if v > .2 else -.3, mouth=.5 * (v > .3)))


MOVES_CAM["c06_rope_snaps"] = travel((1655, 925, 3.6), (1270, 690, 1.45), lambda sh: snap_time(sh) + .06, lambda sh: snap_time(sh) + .48)
MOVES_CAM["c06_nine_oh_eight"] = travel((1560, 420, 1.5), (1712, 520, 3.0), .1, 1.6)
CUTS.append(("c06_n10", [cut("festival:night", "c06_nine_oh_eight", (1560, 420, 1.5), "wide"), cut("festival:night+field", "c06_rope_snaps", (1650, 930, 3.6), "close")], [("a rope", .5, -.85)]))
