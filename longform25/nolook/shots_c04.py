"""Chapter 4: the best night, then the worst. Mr Alder keeps his eyes shut until they lie on the grass.
Seconds are local to the shot; word cues place the cuts. Helpers come from shots_c03 (flyer, seg, w, leaf)."""
import math
import cairo
import nl_kit as q
from nl_kit import Frame, cut, K, M, A, OB, FX, SL, X
import nl_places as NP
from nl_places_home import HY as HEDGE, RIDGE_Y
from shots_c03 import WRONG, ease, flyer, leaf, seg, st, w

CUTS = []
AIR, NEW_TIME, PAN = set(), set(), {}
WAIVE = {
    "HEAD_EDGE": {"c04_slipper",                        # the picture is his slippers on the ridge
                  "c04_catch", "c04_drop",              # they shoot into / out of the picture, 1 frame
                  "c04_pencil",                         # the camera starts low on the pencil and rises to the faces
                  "c04_watching"},                      # the camera leaves Max and goes to the zero on the screen
    "ELBOW": {"c04_grass", "c04_phone_clip", "c04_max_rewinds"},           # they lie in the grass, "up" for the check is "along the ground"
    "POP": {"c04_max_rewinds"},                         # the clip on his screen is wound back to the black second
    "FEET_OFF_FLOOR": {"c04_phone_clip"},   # two pupils close to the lockers behind the big phone
    "ARM_DIR": {"c04_catch"},                           # he hugs Mr Alder, both arms round him
    "FROZEN": {"c04_other_side"},                       # he stands still on purpose while the mother walks round him
    "EMPTY_EDGE": {"c04_slipper"},                      # he has slipped out of the picture
}
N_ = "alder:night"
SA = 125.                                                        # px a metre on his roof
NEAR = 144.                                                      # px a metre in the air in front of the bedroom window
FLOOR = 1108                                                     # where they land


# ------------------------------------------------------------------ n1  on the ridge
MOONLIT = "dfeaf2"                                               # his aerial must be seen against the night


def tool(c, r, k):
    """hammer in his leading hand, k = 1 raised"""
    x, y = r["hands"]["r"]
    h = r["h"]
    c.save(); c.translate(x, y); c.rotate(1.42 - .95 * k)
    q.line(c, [(0, .05 * h), (0, -.15 * h)], "5a3520", .034 * h); q.line(c, [(0, .05 * h), (0, -.15 * h)], "b9793f", .022 * h)
    q.line(c, [(-.05 * h, -.15 * h), (.06 * h, -.15 * h)], "20242e", .062 * h); q.line(c, [(-.05 * h, -.15 * h), (.06 * h, -.15 * h)], "9aa7b0", .046 * h)
    c.restore()
    q.oval(c, x, y, .028 * h, .028 * h, K.spec("ALDER")["skin"], "865949", .004 * h)


HIT = 1 / 1.4                                                    # seconds a blow


def shaking(t):
    """the aerial trembles after every blow"""
    u = (t + .27) % HIT
    return .02 + .055 * math.exp(-5 * u) * math.sin(38 * u)


def hammering(f, t, over=None, x=1128):
    k = M.pose("hammer", t, 1, "ALDER")["_hammer"][1]
    flyer(f, x, RIDGE_Y - 2, SA, 965, "hammer", who="ALDER", t=t, air=False, after=lambda c, r: tool(c, r, k),
          over=lambda p: {**dict(emo="focused", reach={"r": (.27, -.565 - .10 * k), "l": (.255, -.42)}, look=(.8, .1), lean=.05), **(over or {})})


def c04_ridge_wide(s):
    with Frame(s, live=dict(extra=dict(aerial=shaking, aerial_col=MOONLIT, dark=.85))) as f:
        hammering(f, s.u)


def c04_ridge_near(s):
    t = s.u + .3
    with Frame(s, live=dict(extra=dict(aerial=lambda u: shaking(u + .3), aerial_col=MOONLIT, dark=.85))) as f:
        hammering(f, t, dict(emo="smile", mouth=.10 + .06 * math.sin(6 * t)))

        def notes(c):                                            # he hums while he works
            for i in range(3):
                u = (t * .55 + i / 3) % 1
                x, y = 1085 - 34 * u + 9 * math.sin(6 * u + i), 185 - 80 * u
                a = min(1, 5 * u, 3 * (1 - u))
                c.save(); c.set_source_rgba(1, .91, .62, a); c.arc(x, y, 5.5, 0, math.tau); c.fill()
                c.set_line_width(2.4); c.move_to(x + 4.6, y); c.line_to(x + 4.6, y - 20); c.line_to(x + 12, y - 15); c.stroke(); c.restore()
        s.put(1300, notes)


def c04_slipper(s):
    """close on the red slippers: one slides, both go"""
    t = s.u
    go = 1.25                                                    # slides, finds his feet for a moment, slides for good
    a = .55 * seg(t, .12, .40) - .22 * seg(t, .55, .80) + .67 * seg(t, .98, go)
    wob = math.sin(19 * t) * seg(t, .3, .5) * (1 - seg(t, .9, 1.1))
    u = max(0., t - go)
    lose = go + .10
    dx, dy = -(18 * a + 70 * u) + 1.5 * wob, 7 * a + 50 * u + 330 * u * u
    with Frame(s, live=dict(extra=dict(aerial=.02, aerial_col=MOONLIT, dark=.85))) as f:
        k = seg(t, go - .1, go + .3)
        flyer(f, 1128 + dx * .6, RIDGE_Y - 2 + dy, SA, 965 if u < .05 else 970, "idle", who="ALDER", air=False, after=(lambda c, r: tool(c, r, .15)) if t < lose else None, tilt=-.10 * a + .03 * wob - .5 * k,
              over=lambda p: dict(emo="scared", ankles={"l": (-.055 - .16 * a, -.035 + .02 * a), "r": (.055 - .05 * a, -.035 - .05 * k)}, no_shadow=t > go, reach={**p["reach"], "r": (.20 + .07 * a, -.40 - .12 * a)}))

        def hammer(c):                                           # it slips out of his hand and goes the same way
            v = t - lose
            if v > 0:
                h = K.height("ALDER", SA / K.PPM)
                x, y = 1128 + dx * .6 + .20 * h - 26 * v, min(RIDGE_Y - 34 + 150 * v + 420 * v * v, RIDGE_Y + 8 + 95 * max(0., v - .2) + 210 * max(0., v - .2) ** 2)
                c.save(); c.translate(x, y); c.rotate(1.2 + 5.5 * min(v, .28) + 1.6 * v)
                q.line(c, [(0, .10 * h), (0, -.10 * h)], "5a3520", .034 * h); q.line(c, [(0, .10 * h), (0, -.10 * h)], "b9793f", .022 * h)
                q.line(c, [(-.05 * h, -.10 * h), (.06 * h, -.10 * h)], "20242e", .062 * h); q.line(c, [(-.05 * h, -.10 * h), (.06 * h, -.10 * h)], "9aa7b0", .046 * h)
                c.restore()
        s.put(1001, hammer)

        def crumbs(c):                                           # moss and grit run down the tiles
            for i in range(14):
                v = t - .20 - .06 * i - (.5 if i > 6 else 0)
                if v > 0:
                    x, y = 1098 + 23 * math.sin(i * 4.1) - (16 + 9 * (i % 3)) * v, RIDGE_Y + 8 + (30 + 12 * (i % 4)) * v + 60 * v * v
                    q.oval(c, x, y, 1.9 + .8 * (i % 3), 1.7 + .5 * (i % 2), ("8a5a50", "4f7a58", "6b4640")[i % 3], "1d141c", .7)
        s.put(1000, crumbs)


CUTS.append(("c04_n1", [cut(N_, "c04_ridge_wide", (1150, 505, 1.14), "wide"), cut(N_, "c04_ridge_near", (1150, 265, 2.5), "medium"),
                        cut(N_, "c04_slipper", (1125, 345, 6.2), "close")], [("in his", .42), ("he slips", .70)]))


# ------------------------------------------------------------------ n2  caught, and down past his own window
def pair(f, x, y, ppm, key, t, after=None, over=None):
    """Ben has him under the arms; x, y = Mr Alder's feet. His eyes are shut."""
    s = f.s
    f.flying = x
    f.watch("ALDER", x, 1, True)

    def go(c):
        r = q._carry(c, x, y, t, 1, ppm / K.PPM, "BEN", "ALDER", False, q.face("BEN", over, wind=1, t=t))
        for n in ("BEN", "ALDER"):
            s.rigs[n] = r[n]
            q.costume(c, r[n], f.data, t)
        q.stream(c, r["BEN"], 1, t)
        if after:
            after(c, r)
    s.put(key, go)


def drift(c, t, x, y, n=14, spread=330, seed=0.):
    """leaves and paper circle them: he looks like the wind"""
    for i in range(n):
        a = i * 2.4 + seed + (1.1 + .3 * (i % 3)) * t
        rx = spread * (.55 + .45 * ((i * .618) % 1))
        px, py = x + rx * math.cos(a), y - 60 + .34 * rx * math.sin(a) + 40 * math.sin(i)
        leaf(c, px, py, 12 + 3 * (i % 3), a * 1.7, ("5aa56c", "d9a24a", "3f8f6a", "d9703f")[i % 4])


GRAB = .50


def c04_catch(s):
    """he falls off the edge; something blue comes from the side like a gust"""
    t = s.u
    with Frame(s, live=dict(extra=dict(aerial=.02, aerial_col=MOONLIT, dark=.85))) as f:
        yc = 660
        if t < GRAB:
            v = t / GRAB
            y = 455 + (yc - 455) * (.35 * v + .65 * v * v)
            f.watch("ALDER", 1000, 1, True)
            flyer(f, 1000, y, NEAR, 1101, "drop", who="ALDER", t=.2 + t, air=False, tilt=-.25 * (1 - v), over=dict(emo="scared", blink=1., mouth=.6))
            x = 1000 - 48 - 900 * (1 - v) ** 1.15
            flyer(f, x, yc + 40 - 190 * (1 - v), NEAR, 1100, tilt=.30 - .6 * v, over=dict(emo="focused", blink=0., mouth=.2, look=(.9, .2)))
            s.put(1099, lambda c: FX.wind_trail(c, x, yc - 60 - 150 * (1 - v), t, 300, kind="leaves", night=1))
        else:
            u = t - GRAB
            swing = math.exp(-2.6 * u)
            x = 1000 + 120 * (1 - swing)
            y = yc + 74 * swing * math.sin(5.2 * u) + 14 * u
            pair(f, x, y, NEAR, 1100, u)
        s.put(1098, lambda c: drift(c, t, 1060, 640, int(14 * seg(t, GRAB - .1, GRAB + .4)), 300))


SINK = (690, 806)                                                # feet: from eaves height to the window sill


def sink(s):
    return SINK[0] + (SINK[1] - SINK[0]) * min(1.15, s.u / s.length)


def c04_window(s):
    """slowly, slowly past the lit window: his own bed, his own lamp"""
    t = s.u
    with Frame(s, live=dict(extra=dict(aerial=.02, aerial_col=MOONLIT, dark=.85))) as f:
        pair(f, 1010 + 10 * math.sin(.9 * t), sink(s), NEAR, 1100, t, over=dict(emo="smile"))
        s.put(1098, lambda c: drift(c, t, 1000, sink(s) - 70, 12, 330))


def c04_wind_hands(s):
    t = s.u
    with Frame(s, live=dict(extra=dict(aerial=.02, aerial_col=MOONLIT, dark=.85))) as f:
        pair(f, 1010, 806 + 9 * t, NEAR, 1100, t + 3.2, over=dict(emo="smile", blink=0., look=(.8, 0.)),
             after=None)
        s.put(1098, lambda c: drift(c, t, 1000, 740, 9, 300, 1.))


PAN["c04_catch"] = (75, 8, 1.75, "ease")                          # in on the shut eyes
AIR |= {"c04_slipper", "c04_catch", "c04_window", "c04_wind_hands", "c04_drop", "c04_ridge_wide", "c04_ridge_near"}
CUTS.append(("c04_n2", [cut(N_, "c04_catch", (1010, 560, 1.75), "full"), cut(N_, "c04_window", (1060, 640, 1.52), "wide")], [("you carry", .48)]))
CUTS.append(("c04_a1", [cut(N_, "c04_wind_hands", (1010, 748, 2.75), "close", True)]))


# ------------------------------------------------------------------ n3  a red light in the hedge
LENS = (560, 948)


def c04_red_light(s):
    """black eye between the leaves; the light comes on at the word"""
    t = s.u
    on = w(s, "goes", 1.6)
    with Frame(s, live=dict(extra=dict(aerial=.02, aerial_col=MOONLIT, dark=.85))) as f:
        x, y = LENS
        lit = t >= on

        def eye(c):
            c.save()
            OB.mini_cam(c, x, y, 620, on=lit)
            c.restore()
            if lit:
                a = min(1., (t - on) / .12) * (.80 + .20 * math.sin(7 * t))
                g = cairo.RadialGradient(x - 21, y - 14, 2, x - 21, y - 14, 120)
                g.add_color_stop_rgba(0, 1, .16, .10, .85 * a); g.add_color_stop_rgba(.25, 1, .12, .08, .30 * a); g.add_color_stop_rgba(1, 1, .1, .05, 0)
                c.save(); c.set_operator(cairo.OPERATOR_SCREEN); c.set_source(g); c.arc(x - 21, y - 14, 120, 0, math.tau); c.fill(); c.restore()
        s.put(1200, eye)

        def front(c):                                            # it sits IN the hedge: balls and small leaves in front of its lower edge
            for i, (a, b, r, col) in enumerate(((112, 34, 58, "1a4846"), (-112, 40, 60, "1c4d4a"), (30, 48, 50, "1d504c"), (-46, 46, 44, "22594f"), (88, 82, 46, "256055"), (-10, 90, 54, "215850"))):
                xx = x + a + 2 * math.sin(1.4 * t + i)
                q.oval(c, xx, y + b, r, r * .82, col, "14363d", 3); q.oval(c, xx - .25 * r, y + b - .3 * r, r * .4, r * .24, "2f6f68")
            for i, (a, b, r, e) in enumerate(((-62, 6, 17, .5), (34, 10, 15, -.5), (48, 2, 13, .7), (-128, -34, 14, 2.0), (118, 40, 15, -.3))):
                leaf(c, x + a + 2 * math.sin(1.3 * t + i), y + b, r, e + .08 * math.sin(1.1 * t + i), ("2f7a62", "3d8a68", "38866a")[i % 3])
        s.put(1201, front)


def mini_feed(t, on):
    """picture of camera 3: his house, and two small people in the air beside the window"""
    from nl_places_school import feed

    def paint(c, W, H):
        feed(c, W, H, "alder", t)
        y = H * .80 + 2 * math.sin(2 * t)
        for who, dx in (("BEN", -8), ("ALDER", 5)):
            M.draw(c, "hover", who, W * .30 + dx, y - (7 if who == "BEN" else 0), t, 1, .18, travel=False, over=dict(blink=1.) if who == "ALDER" else {})
        c.save(); c.set_source_rgba(.10, .55, .38, .45); c.rectangle(0, 0, W, H); c.fill(); c.restore()
        c.save(); c.set_source_rgba(.03, .05, .09, .88); c.rectangle(0, 0, W, 25); c.fill(); c.restore()
        q.oval(c, 12, 12.5, 5, 5, "ff3b30" if on and math.sin(6 * t) > -.5 else "5a3038")
        c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(15); K._rgb(c, "ffffff"); c.move_to(24, 18); c.show_text("WATCHING NOW:")
        c.set_font_size(19); K._rgb(c, "ff6a5a" if on else "9fb0bc"); c.move_to(178, 19.5); c.show_text("1" if on else "0")
    return paint


def c04_watching(s):
    """one screen of six is awake. 0 becomes 1."""
    t = s.u
    at = w(s, "watching", 1.6)
    with Frame(s, live=dict(extra=dict(on=[99, 99, -9, 99, 99, 99], feed={3: mini_feed(t, t >= at)}))) as f:
        k = seg(t, at - .7, at - .3)                              # he was dozing in front of the screens
        s.seat("MAX", "sofa", "desk", d=1, wear=dict(view="back"), over=dict(face_yaw=.35 * k, face_roll=.20 * (1 - k), lean=.03 * (1 - k)))


PAN["c04_watching"] = (175, -128, 1.75, "ease")
CUTS.append(("c04_n3", [cut(N_, "c04_red_light", (560, 940, 4.6), "close"), cut("max_room:night", "c04_watching", (1150, 555, 2.35), "medium")], [("somewhere", .44)]))


# ------------------------------------------------------------------ n4  down
def c04_drop(s):
    """one still moment, then only leaves"""
    t = s.u
    hold = min(.45, max(.16, w(s, "drop", .3)))                  # they hang there until the word
    land = hold + .65
    u = max(0., t - hold)
    fall = .5 * 9.8 * NEAR * u * u
    with Frame(s, live=dict(extra=dict(aerial=.02, aerial_col=MOONLIT, dark=.85))) as f:
        if u <= 0:
            pair(f, 1010, 806 + 5 * t, NEAR, 1100, 5.4 + t, over=dict(emo="shock", blink=0.))
        elif t < land:
            f.watch("ALDER", 1040, 1, True)
            flyer(f, 965, 806 + fall, NEAR, 1100, "drop", t=.05 + t, air=False, over=dict(emo="shock", blink=0.))
            flyer(f, 1055, 806 + fall * .98, NEAR, 1101, "drop", who="ALDER", d=-1, t=.05 + t, air=False, over=dict(emo="scared", blink=1., mouth=.6))
        f.flying = None

        def leaves(c):
            for i in range(15):
                v = max(0., t - .10 - .03 * i)
                x = 1000 + 300 * math.cos(i * 2.4) + 34 * math.sin(2.4 * v + i)
                y = 660 + 110 * math.sin(i * 1.7) + 105 * v + 16 * math.sin(4 * v + i)
                leaf(c, x, y, 12 + 3 * (i % 3), i + 1.5 * math.sin(2.2 * v + i), ("5aa56c", "d9a24a", "3f8f6a", "d9703f")[i % 4])
            v = t - land                                         # the thud below the picture throws grass and leaves up
            if v > 0:
                for i in range(22):
                    a = math.pi * (.12 + .76 * ((i * .618) % 1))
                    sp = 330 + 300 * ((i * .37) % 1)
                    leaf(c, 1010 + .75 * sp * math.cos(a) * v * 1.3, 900 - sp * 1.25 * math.sin(a) * v + 560 * v * v, 13 + 3 * (i % 3), i + 7 * v, ("5aa56c", "3f8f6a", "7cb06a")[i % 3])
        s.put(1099, leaves)


def lying(f, x, y, t, over=None, tense=1.):
    """Mr Alder on his back on the grass, one leg wrong"""
    flyer(f, x, y, 176, y, "lie_back", who="ALDER", d=1, t=t * .6, air=False, thumb=False,
          over=lambda p: {**dict(emo="sad", blink=1. if (t % 2.3) < .9 else 0., mouth=.22 + .08 * math.sin(5 * t)), **(over or {})})


def c04_grass(s):
    """silence. two people in the grass, the last leaves come down"""
    t = s.u
    with Frame(s, live=dict(extra=dict(aerial=.02, aerial_col=MOONLIT, dark=.85))) as f:
        lying(f, 1090, FLOOR, t)
        flyer(f, 1172, FLOOR - 40, 176, FLOOR + 1, "face_down", d=-1, t=.9 + t, air=False, over=dict(blink=1. if t < .6 else 0., emo="sad"))

        def leaves(c):
            for i in range(9):
                v = t + .2 * (i % 4)
                y = min(FLOOR + 70 * math.sin(i * 2.1), 760 + 40 * i + 120 * v)
                x = 1010 + 400 * math.cos(i * 2.4)
                x = 880 - 9 * i if 930 < x <= 1120 else 1390 + 9 * i if 1120 < x < 1345 else x      # none on their faces
                leaf(c, x + 20 * math.sin(2 * v + i), y, 13, i + .8 * math.sin(2 * v), ("5aa56c", "d9a24a", "3f8f6a", "d9703f")[i % 4])
        s.put(1300, leaves)


def c04_leg(s):
    """he holds his leg; Ben's hands don't know where to go"""
    t = s.u
    with Frame(s, live=dict(extra=dict(aerial=.02, aerial_col=MOONLIT, dark=.85))) as f:
        flyer(f, 1120, FLOOR, 176, FLOOR, "sit_floor", who="ALDER", d=-1, air=False, touch=dict(l=(1030, FLOOR - 40), r=(1052, FLOOR - 44)), over=lambda p: dict(lean=-.20 - .02 * math.sin(5 * t),
            emo="sad", blink=1. if t % 2.6 < 1.7 else 0., mouth=.18 + .06 * math.sin(4 * t), look=(-.5, .7), face_roll=-.10))
        s.put(1290, lambda c: pain(c, t - w(s, "breaks", 1.2)))
        k = .5 + .5 * math.sin(2.1 * t)
        flyer(f, 880, FLOOR + 14, 176, FLOOR + 14, "kneel", d=1, air=False, over=lambda p: dict(
            emo="scared", blink=1. if 1.9 < t < 2.02 else 0., mouth=.06, look=(.7, .5), reach={"r": (.235 - .05 * k, -.40 - .04 * k), "l": (.10 + .05 * k, -.33 + .03 * k)}))


def pain(c, t):
    """red flashes round the shin"""
    if t > 0:
        z = .62 + .16 * abs(math.sin(5.5 * t))
        for j in range(5):
            a = math.pi * (1.10 + .20 * j)
            u, v = 1012 + 36 * math.cos(a), FLOOR - 26 + 32 * math.sin(a)
            du, dv = math.cos(a), math.sin(a)
            q.line(c, [(u, v), (u + 9 * z * du - 3 * dv, v + 9 * z * dv + 4 * du), (u + 13 * z * du + 4 * dv, v + 13 * z * dv - 4 * du), (u + 24 * z * du, v + 24 * z * dv)], "5a1420", 5.5)
            q.line(c, [(u, v), (u + 9 * z * du - 3 * dv, v + 9 * z * dv + 4 * du), (u + 13 * z * du + 4 * dv, v + 13 * z * dv - 4 * du), (u + 24 * z * du, v + 24 * z * dv)], "ff5a4a", 3)


CUTS.append(("c04_n4", [cut(N_, "c04_drop", (1010, 588, 1.9), "full"), cut(N_, "c04_grass", (1095, 985, 2.05), "full"), cut(N_, "c04_leg", (1000, 980, 3.0), "medium")],
             [("only", .16), ("but", .42)]))


# ------------------------------------------------------------------ n5  what the video shows
from functools import lru_cache                                  # noqa: E402


@lru_cache(1)
def lawn_plate():
    """the lawn as camera 3 sees it: one small still, painted green once"""
    k = .6
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, round(1300 * k), round(780 * k))
    c = cairo.Context(sf); c.scale(k, k); c.translate(-420, -520)
    NP.Scene(N_).draw(c, 0., extra=dict(aerial=.02, aerial_col=MOONLIT, dark=.9), vig=False)
    return sf, k


def clip_video(t, sec, bar=True):
    """fn(c, W, H): dark lawn -> closer on the old man -> you on top of him. sec = (a, b): seconds of the two camera moves"""
    def paint(c, W, H):
        c.save(); c.rectangle(0, 0, W, H); c.clip()
        a, b = seg(t, sec[0], sec[0] + .35), seg(t, sec[1], sec[1] + .30)
        z0, z1, z2 = W / 1230, W / 420, W / 560
        z = z0 * (z1 / z0) ** a * (z2 / z1) ** b
        cx, cy = 1050 + (985 - 1050) * a + (1090 - 985) * b, 880 + (1075 - 880) * a + (1048 - 1075) * b
        jit = 1.2 * math.sin(31 * t)
        c.save(); c.translate(W / 2 + jit, H / 2); c.scale(z, z); c.translate(-cx, -cy)
        sf, k = lawn_plate()
        c.save(); c.translate(420, 520); c.scale(1 / k, 1 / k); c.set_source_surface(sf, 0, 0); c.paint(); c.restore()
        if True:
            r = M.draw(c, "lie_back", "ALDER", 1090, FLOOR, t * .6, 1, 176 / K.PPM, thumb=False, travel=False, over=dict(emo="sad", blink=1. if t % 1.9 < 1.1 else 0., mouth=.2 + .1 * math.sin(7 * t)))
            q.costume(c, r, q.cast.state("c04_n5"))
            M.draw(c, "face_down", "BEN", 1172, FLOOR - 40, .9 + t * .5, -1, 176 / K.PPM, travel=False, over=q.face("BEN", dict(emo="sad")))
        c.restore()
        c.save(); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgb(.22, .72, .48); c.rectangle(0, 0, W, H); c.fill()
        c.set_operator(cairo.OPERATOR_SCREEN); c.set_source_rgb(.03, .16, .10); c.rectangle(0, 0, W, H); c.fill(); c.restore()
        for i in range(int(H / 9)):
            c.set_source_rgba(0, .06, .03, .16); c.rectangle(0, 9 * i, W, 3); c.fill()
        q.oval(c, 34, 32, 10, 10, "ff3b30" if t % 1.1 < .7 else "5a2a30")
        c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(24); K._rgb(c, "ffffff"); c.move_to(54, 41); c.show_text("CAM 3  02:11")
        if bar:
            q.line(c, [(24, H - 24), (W - 24, H - 24)], "e8efe9", 5); q.line(c, [(24, H - 24), (24 + (W - 48) * min(1, .12 + .16 * t), H - 24)], "ff4a3a", 7)
        c.restore()
    return paint


def c04_phone_clip(s):
    """the whole corridor has it on the phone"""
    t = s.u
    with Frame(s) as f:
        f.on("TOWN4", "surprised" if t > 2.2 else "idle", (585, 1090), 1, over=dict(emo="shock" if t > 2.2 else "neutral", look=(.8, .2)))
        f.on("TOWN12", "hide_breath" if t > 2.6 else "idle", (1825, 1090), -1, over=dict(emo="shock" if t > 2.6 else "neutral", look=(-.8, .2)))

        def device(c):
            W, H = 860, 484
            x, y = 1200 - W / 2, 470 + 3 * math.sin(1.7 * t)
            skin, edge, sl = "eebd92", "8a5238", "c98a45"
            for d in (-1, 1):                                    # sleeves and hands come from below, one at each short side
                hx = 1200 + d * (W / 2 + 26)
                q.line(c, [(hx + d * 60, 1420), (hx + d * 26, y + H * .70)], "6d4520", 150); q.line(c, [(hx + d * 60, 1420), (hx + d * 26, y + H * .70)], sl, 138)
                q.oval(c, hx + d * 6, y + H * .55, 74, 92, skin, edge, 6)
            c.save(); q.X.I.rrect(c, x - 26, y - 24, W + 52, H + 48, 44); K._rgb(c, "20242e"); c.fill_preserve(); K._rgb(c, "0c0e14"); c.set_line_width(6); c.stroke()
            q.X.I.rrect(c, x, y, W, H, 14); c.clip(); c.translate(x, y)
            clip_video(t, (w(s, "an", 1.7) - .1, w(s, "and", 3.3) + .1))(c, W, H)
            c.restore()
            for d in (-1, 1):                                    # thumbs on the frame, not on the picture
                hx = 1200 + d * (W / 2 + 24)
                pts = [(hx + d * 34, y + H * .60), (hx - d * 4, y + H * .47), (hx - d * 22, y + H * .40)]
                q.line(c, pts, edge, 50); q.line(c, pts, skin, 40)
        s.put(1300, device)


def c04_max_rewinds(s):
    """he stops the video, goes back: one black second before the light. He frowns."""
    t = s.u
    back = .30
    black = .95

    def rewinding(c, W, H):
        c.save(); c.scale(W / 860, W / 860); h = H * 860 / W
        if t < black:
            clip_video(3.4 - max(0., t - back) * 5.0, (1.0, 2.2), False)(c, 860, h)
        else:
            K._rgb(c, "05080b"); c.paint()
            c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(74); K._rgb(c, "9fb0bc"); c.move_to(235, h * .55); c.show_text("02:10:58")
        if t > back:                                             # two arrows to the left = back
            for j in (0, 1):
                x, y = 640 + 92 * j, 92
                K._poly(c, [(x + 80, y - 58), (x + 80, y + 58), (x, y)], "ffffff", "10202a", 5)
        c.restore()
    with Frame(s, live=dict(extra=dict(on=[9, 9, 9, 9, 9, -9], feed={6: rewinding}))) as f:
        glow = (.35, .95, .65) if t < black else (.10, .14, .20)

        def light(c, r):
            x, y = r["hands"]["r"]
            g = cairo.RadialGradient(x, y - 40, 10, x, y - 40, 330)
            g.add_color_stop_rgba(0, *glow, .42); g.add_color_stop_rgba(1, *glow, 0)
            c.save(); c.set_operator(cairo.OPERATOR_SCREEN); c.set_source(g); c.arc(x, y - 40, 330, 0, math.tau); c.fill(); c.restore()
        f.on("MAX", "phone_text", "hero", 1, hold=("phone", "r", dict(view="back")), after=light,
             over=lambda p: dict(emo="neutral" if t < black else "focused", look=(.45, .75), blink=0., mouth=0. if t < black + .1 else .12, face_roll=.06 * seg(t, black, black + .3)))


CUTS.append(("c04_n5", [cut("corridor:day", "c04_phone_clip", (1200, 745, 1.32), "close"), cut("max_room:night", "c04_max_rewinds", (1265, 622, 2.5), "close")], [("top", .84)]))


# ------------------------------------------------------------------ n6, b1, n7  the truth at the worst moment
def c04_wind_story(s):
    """he shows it with both hands: the wind. The policeman's pen stops."""
    t = s.u
    stop = w(s, "wind", 1.2) + .25
    with Frame(s, live=dict(extra=dict(leg=True))) as f:
        a = math.sin(5.2 * t)
        k = seg(t, .25, .6) * (1 - seg(t, stop + .9, stop + 1.3))
        cx, cy = 1.0, 1.0
        f.seat("ALDER", "bed", "sofa", d=1, over=lambda p: dict(emo="happy" if k > .4 else "smile", mouth=.30 + .22 * math.sin(11 * t) if .3 < t < stop + .6 else .1,
               blink=0., look=(.8, -.1), face_yaw=.5, reach={"r": (.20 + .07 * k, -.50 - .13 * k - .05 * a * k), "l": (-.17 + .02 * k, -.50 - .13 * k + .05 * a * k)}))
        s.q.items[-1] = (1000, *s.q.items[-1][1:])

        def pad(c, r):
            x, y = r["hands"]["r"]
            h = r["h"]
            c.save(); c.translate(x - .03 * h, y - .03 * h); c.rotate(-.12)
            K._poly(c, [(-.085 * h, -.075 * h), (.055 * h, -.075 * h), (.055 * h, .085 * h), (-.085 * h, .085 * h)], "fffaf0", "3a3f4a", .008 * h)
            q.line(c, [(-.085 * h, -.075 * h), (.055 * h, -.075 * h)], "3a3f4a", .022 * h)
            c.restore()
            q.oval(c, x + .012 * h, y + .01 * h, .030 * h, .030 * h, K.spec("COP")["skin"], "5b3a26", .004 * h)
            a_, b_ = r["hands"]["l"]
            q.line(c, [(a_ - .02 * h, b_ - .055 * h), (a_ + .035 * h, b_ + .035 * h)], "e0503c", .015 * h)
            q.oval(c, a_, b_, .028 * h, .028 * h, K.spec("COP")["skin"], "5b3a26", .004 * h)
        wr = .012 * math.sin(17 * t) if t < stop else 0.
        f.on("COP", "idle", "hero", -1, after=pad, over=lambda p: dict(
            emo="neutral" if t < stop else "sad", look=(-.6, .6) if t < stop else (-.8, 0.) if t < stop + 1.0 else (0., 0.), blink=1. if stop + .8 < t < stop + .95 else 0., face_yaw=-.55 if t < stop + 1. else -.1,
            reach={"r": (-.05, -.475), "l": (-.17 + wr, -.50 + .5 * wr)}))


RING = [("TOWN12", 788, 1030, 1), ("TOWN7", 985, 935, 1), ("TOWN11", 1390, 928, -1), ("TOWN16", 1490, 1000, -1), ("TOWN1", 1590, 1085, -1), ("OMAR", 1070, 905, 1)]


def ring(f, quiet, only=None):
    """everybody stands round Ben, the headmistress in front of him. quiet: nobody moves, all look at him."""
    s, t = f.s, f.t
    for i, (n, x, y, d) in enumerate(RING):
        if n == "OMAR":
            f.on(n, "nervous" if False else "idle", (x, y), d, t=t * .6, over=dict(emo="scared", look=(.6, .2)))
        else:
            e = ("neutral", "sad", "angry", "neutral", "sad")[i % 5]
            f.on(n, "arms_crossed" if n == "TOWN11" else "idle", (x, y), d, t=.5 * t + i, over=dict(emo=e, blink=0. if (t + i * .7) % 3.1 > .13 else 1., mouth=0. if quiet else .12 + .12 * math.sin(9 * t + 2 * i), look=(.7 * d, .1)))
    f.on("HEAD", "idle", (905, 1135), 1, t=.6 * t, over=dict(emo="sad" if quiet else "angry", look=(.8, 0.), mouth=0. if quiet else .25 + .15 * math.sin(10 * t)))


def c04_ring(s):
    with Frame(s, live=dict(extra=dict(clock=(8, 40)))) as f:
        ring(f, False)
        f.on("BEN", "idle", "center", -1, over=dict(emo="sad", look=(-.6, .4)))


def c04_truth(s):
    with Frame(s, live=dict(extra=dict(clock=(8, 40)))) as f:
        ring(f, True)
        f.on("BEN", "talk", "center", -1, over=lambda p: dict(emo="neutral", brow=.3, look=(-.8, 0.), blink=0., reach={"l": (-.135, -.36), "r": (.125, -.355)}))


PAN["c04_pencil"] = (-222, -118, .72, "ease")                    # up from the pencil to him


def c04_pencil(s):
    """nobody laughs. A pencil rolls between the shoes and stops at his."""
    t = s.u
    end = 1.75
    k = min(1., t / end)
    dist = 560 * (1 - (1 - k) ** 1.9)
    with Frame(s, live=dict(extra=dict(clock=(8, 40)))) as f:
        ring(f, True)
        f.on("BEN", "idle", "center", -1, t=.5 * t, over=dict(emo="sad", look=(-.5, .3) if t < 1.1 else (.4, .9), blink=1. if 2.1 < t < 2.24 else 0.))

        def pencil(c):
            x, y, a = 1800 - dist, 1192, dist / 9.
            c.save(); c.translate(x, y); c.rotate(-1.18)
            for j, (u0, u1, col) in enumerate(((-34, -25, "ef8f86"), (-25, -19, "b8c0c6"), (-19, 24, "f2b632"), (24, 34, "f0d6a8"))):
                q.line(c, [(u0, 0), (u1, 0)], "4a3320", 14 if j < 3 else 10); q.line(c, [(u0, 0), (u1, 0)], col, 10 if j < 3 else 6)
            q.line(c, [(-18, 3.4 * math.sin(a)), (23, 3.4 * math.sin(a))], "c98614", 2.6)
            q.line(c, [(33, 0), (37, 0)], "2a2530", 4)
            c.restore()
        s.put(1194, pencil)


CUTS.append(("c04_n6", [cut("alder_room:day", "c04_wind_story", (1222, 760, 1.60), "medium"), cut("corridor:day", "c04_ring", (1190, 925, 1.62), "wide")], [("so you", .72)]))
CUTS.append(("c04_b1", [cut("corridor:day", "c04_truth", (1200, 815, 3.0), "close", True)]))
CUTS.append(("c04_n7", [cut("corridor:day", "c04_pencil", (1420, 1085, 2.5), "full")]))


# ------------------------------------------------------------------ n8  the other side of the street; an old box
START_X = 1790                                                   # the pair walks by itself from here


def c04_other_side(s):
    """nobody flaps. A mother sees him, takes her child over to the road and walks round him."""
    t = s.u
    see = w(s, "they", 1.9) - .15
    with Frame(s, live=dict(on=("wind",), extra=dict(clock=(16, 10)))) as f:
        # the shirt seller used to flap: now he only looks down at his box
        f.on("TOWN5", "arms_crossed", st(3.75, 8.5), -1, over=dict(emo="neutral", look=(-.6, .3) if t < 2. else (.6, .5), face_yaw=-.4 if t < 2. else .3))
        a, b = st(-2.15, 7.0), st(-.55, 7.0)
        wk = f.walk("BEN", a, b, t0=-.6, over=dict(emo="smile" if t < see + .5 else "sad", look=(.7, 0.) if t < see + .8 else (.3, .8)))
        # they come towards him, then swing out to the road and pass in front, eyes away
        k = seg(t, see, see + 1.3)
        z = 7.1 - 2.35 * k
        y = 640 + 2500 / z
        ppm = 1250 / z
        vh = abs(M.pose("walk", 1., -1, "TOWN0")["travel"] - M.pose("walk", 0., -1, "TOWN0")["travel"]) * K.height("TOWN0", 1.) * .9
        scale_at = lambda tt: 1250 / (7.1 - 2.35 * seg(tt, see, see + 1.3)) / K.PPM
        gone = sum(scale_at(t * (i + .5) / 40) for i in range(40)) * t / 40 * vh          # the way so far, each step in its own size
        x = START_X - gone + vh * scale_at(t) * t                  # A.pair takes the whole way in today's size: put it right

        def two(c):
            r = A.pair(c, "hold_hands", x, y, t * .9, -1, ppm / K.PPM, who=("TOWN0", "TOWN2"), walk=True, over={
                "TOWN0": dict(emo="smile" if t < see else "scared", look=(-.7, 0.) if t < see + .6 else (.3, .5)), "TOWN2": dict(emo="neutral", look=(-.7, -.1))})
            for n in ("TOWN0", "TOWN2"):
                s.rigs[n] = r[n]
        s.put(y, two)


def c04_old_box(s):
    """she pulls the box from under the bed, blows the dust off and lifts the lid"""
    t = s.u
    from nl_places_rooms import QN
    P = QN.pt
    pull, blow, lid = seg(t, .1, .65), seg(t, .85, 1.0) - seg(t, 1.35, 1.55), seg(t, 1.65, 2.15)
    x0, x1, z, h = -1.95, -1.35, 4.6 - .75 * pull, .24
    th = 1.75 * lid
    zf, hf = z + .4 - .4 * math.cos(th), h + .4 * math.sin(th)   # front edge of the lid, hinge at the back
    corner = P(x1 - .06, hf, zf)
    other = P(x1 - .22, hf, zf)
    with Frame(s, live=dict(extra=dict(box=pull))) as f:
        rx, ry = 948, 1118
        flyer(f, rx, ry, SL.ppm(s.stage, ry), ry, "kneel", who="ROSIE", d=-1, air=False, touch=dict(l=(other[0], other[1] - 4), r=(corner[0], corner[1] - 2)), over=dict(
            emo="focused" if t < .8 else "neutral" if t < 1.65 else "surprise", blink=0., look=(-.7, .7), mouth=.0 if blow < .3 else .16))

        def open_box(c):
            if lid > .02:
                inside = [P(x0 + .03, h, z + .02), P(x1 - .03, h, z + .02), P(x1 - .03, h, z + .38), P(x0 + .03, h, z + .38)]
                K._poly(c, inside, "4a2e20", "2c1a14", 3)
                c.save(); c.new_path()
                for q_ in inside:
                    c.line_to(*q_)
                c.close_path(); c.clip()
                a_, b_ = P((x0 + x1) / 2, h - .02, z + .20)
                q.mask(c, a_ - 8, b_ + 4, 330); c.restore()        # the old sleep mask, first corner of it
                K._poly(c, [P(x0 - .02, h, z + .4), P(x1 + .02, h, z + .4), P(x1 + .02, hf, zf), P(x0 - .02, hf, zf)], "e0b67c" if th < 1.2 else "c99a5e", "5a3a24", 3.4)
        s.put(ry - 6, open_box)

        def dust(c):
            mx, my = s.rigs["ROSIE"]["head"][0] - .75 * s.rigs["ROSIE"]["head"][2], s.rigs["ROSIE"]["head"][1] + .5 * s.rigs["ROSIE"]["head"][2]
            for g_ in range(3):                                   # three solid puffs that get smaller and are gone
                balls = []
                for i in range(7):
                    v = (t - .90 - .10 * g_ - .015 * i) / 1.05
                    if 0 < v < 1:
                        a_ = i * 2.4 + g_
                        balls.append((mx - 40 - (120 + 95 * g_) * (1 - (1 - v) ** 2.2) + 17 * math.cos(a_) * (1 + v), my + 88 * min(1, v * 2.2) - 60 * v * v + 11 * math.sin(a_) * (1 + v),
                                      (21 + 5 * (i % 3)) * min(1., 5 * v) * (1 - v ** 1.7)))
                for bx, by, br in balls:                          # soft dust, no outlines (inked balls looked like popcorn)
                    r_ = 2.6 * br
                    if r_ < 1:
                        continue
                    gr = cairo.RadialGradient(bx, by, 0, bx, by, r_)
                    gr.add_color_stop_rgba(0, .93, .87, .76, .42); gr.add_color_stop_rgba(.55, .91, .84, .72, .22); gr.add_color_stop_rgba(1, .9, .82, .7, 0)
                    c.set_source(gr); c.arc(bx, by, r_, 0, 2 * math.pi); c.fill()
        s.put(ry + 5, dust)


STILL = {"c04_phone_clip", "c04_wind_story", "c04_other_side", "c04_old_box", "c04_ring", "c04_truth", "c04_drop"}


def move(k, shot, u):
    """no sideways drift where the drift would push somebody out of the picture"""
    if shot.action == "c04_drop":                                # the ground shakes once, when they hit it
        v = u - .95
        k = dict(k, cy=k["cy"] + (11 * math.exp(-8 * v) * math.sin(46 * v) if v > 0 else 0.))
    return dict(k, cx=shot.camera[0]) if shot.action in STILL else k


CUTS.append(("c04_n8", [cut("street:day", "c04_other_side", (1230, 850, 1.45), "full"), cut("rosie_room:night", "c04_old_box", (800, 960, 2.3), "medium")], [("and at", .62)]))
