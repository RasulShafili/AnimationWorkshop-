"""Say No: hand-drawn inserts added in the QA round of c05 and c06 (2026-12-23). All sizes are plate pixels (2400 x 1350).
    hush(c, r, k)              fingers over the mouth (after= of a person), k 0..1
    phone(s, kind, who, wave)  phone in a hand, every word readable
    door(s, shut)              hall outside Rosie's room: the door closes, her shadow stays in the light under it
    limousine(c, x, y, m)      long black car, rear door open; (x, y) = road under the middle, m = px per metre
    coat_stand(c, x, y, m, t)  the dripping raincoat on a stand
    tide_chart(s, rise)        HIGH TIDES, today's wave leaves its box
    dream(c, cam)              soft white rim and cold tint of an imagined picture"""
import math
import cairo
import sn_kit as q
from sn_kit import K, M, ramp, bell, oval, text, line, _box as box, _finger as finger

TAU = math.tau


def _edge(col, k=.55):
    return "%02x%02x%02x" % tuple(round(v * k * 255) for v in K.C(col))


def poly(c, pts, col, edge=None, lw=4., a=1.):
    c.new_path()
    for p in pts:
        c.line_to(*p)
    c.close_path(); K._rgb(c, col, a); c.fill_preserve()
    if edge:
        K._rgb(c, edge); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.new_path()


def hush(c, r, k=1., hand="r"):
    """four fingers across the mouth. The arm of the pose must bring this hand to the mouth"""
    if k < .5:
        return
    x, y = r["hands"][hand][:2]; hx, hy, R = r["head"]; skin = K.spec(r["who"])["skin"]; e = _edge(skin)
    d = 1 if hx > x else -1
    c.save(); c.translate(x, y + .13 * R); c.scale(d * R / 100, R / 100); c.rotate(-.16); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i in range(4):                                             # little finger lowest
        ln = (58, 70, 74, 64)[i]; v = -27 + 17 * i
        for w, col in ((21, e), (16.5, skin)):
            line(c, [(-4, v), (ln * (.5 + .5 * k), v + 2)], col, w)
    c.save(); c.translate(-10, 0); c.scale(25, 38); c.new_path(); c.arc(0, 0, 1, 0, TAU); c.restore()
    K._rgb(c, skin); c.fill_preserve(); K._rgb(c, e); c.set_line_width(4.5); c.stroke()
    box(c, -10, -31, 17, 62, skin, 7, 0)                           # no line between palm and fingers
    for w, col in ((20, e), (15.5, skin)):                         # thumb up along the cheek
        line(c, [(-17, -22), (-27, -38)], col, w)
    c.restore()


def palm(c, r, hand="r", d=1):
    """open hand held up, palm to the other person: stay (after= of a person whose hand is up)"""
    x, y = r["hands"][hand][:2]; R = r["head"][2]; skin = K.spec(r["who"])["skin"]; e = _edge(skin)
    c.save(); c.translate(x, y); c.scale(d * R / 100, R / 100); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i, (a, ln) in enumerate(((-.30, 46), (-.10, 56), (.10, 57), (.30, 48))):
        for w, col in ((16, e), (11.5, skin)):
            line(c, [(-16 + 11 * i, -14), (-16 + 11 * i + ln * math.sin(a), -14 - ln * math.cos(a))], col, w)
    for w, col in ((16, e), (11.5, skin)):
        line(c, [(-12, 6), (-36, -12)], col, w)
    oval(c, 0, 0, 25, 25, skin, e, 4.5); oval(c, 0, -5, 20, 17, skin); c.restore()


def phone(s, kind="tv", who="BEN", wave=False):
    """like q.insert_phone, but the thumb grows out of the palm and nothing covers the words"""
    t = s.u; sp = K.spec(who); skin, sl = sp["skin"], sp["top"]; e = _edge(skin)

    def go(c):
        dx = 0 if kind != "tv" else 9 * math.sin(TAU * 11 * t) * (math.sin(TAU * .9 * t) > -.2)
        x, y, w, h = 1200 + dx, 560, 500, 900
        g = cairo.LinearGradient(0, 0, 0, 1350)
        for i, col in enumerate(("8fd0ee", "2f95bd") if kind == "tv" else ("1f2748", "3a2a3a")):
            g.add_color_stop_rgb(i, *K.C(col))
        c.set_source(g); c.paint()
        q.halo(c, x, y, 900, "fff0c0" if kind == "tv" else "ff7a50", .3)
        line(c, [(x + 30, 1720), (x + 10, 1180)], _edge(sl), 400); line(c, [(x + 30, 1720), (x + 10, 1190)], sl, 380)
        box(c, x - 208, 1150, 436, 84, sl, 30, 9, _edge(sl))
        poly(c, q._curve((x - 330, 760), (x - 390, 1000), (x - 290, 1130), (x - 170, 1190)) + q._curve((x + 190, 1190), (x + 330, 1100), (x + 340, 900), (x + 300, 660)), skin, e, 11)
        for i in range(4):                                         # fingertips round the right edge, over the frame only
            finger(c, [(x + w / 2 + 74, y + 60 + 96 * i), (x + w / 2 + 20, y + 66 + 96 * i)], 38, skin, e)
        box(c, x - w / 2 - 22, y - h / 2 - 22, w + 44, h + 44, "2b2f3d", 60, 10, "14161f")
        c.save(); c.translate(x - w / 2, y - h / 2); q.I.rrect(c, 0, 0, w, h, 38); c.clip(); q.phone_screen(kind, t)(c, w, h); c.restore()
        for i in range(4):
            finger(c, [(x + w / 2 + 60, y + 60 + 96 * i), (x + w / 2 + 16, y + 66 + 96 * i)], 36, skin, e)
        # thumb: root in the palm at the left edge
        r = .5 + .5 * math.sin(TAU * 1.5 * t) if wave else 0.
        a = (-1.42 - .62 * r) if wave else -1.34 + .05 * math.sin(3 * t)
        p0 = (x - w / 2 - 74, y + 420); p1 = (x - w / 2 - 66, y + 250); ln = 215 if wave else 150
        tip = (p1[0] + ln * math.cos(a), p1[1] + ln * math.sin(a))
        finger(c, [p0, p1, tip], 48, skin, e)
        oval(c, p0[0] + 14, p0[1] + 40, 62, 90, skin)               # it grows out of the palm, no line there
        c.save(); c.translate(*tip); c.rotate(a); oval(c, 6, 0, 32, 25, "fbe3d2", e, 4); c.restore()
    s.put(1300, go)


def door(s, shut=1.15, f=None):
    """2.3 s: the gap closes, the light on Ben goes out, two feet stay behind the door. He lifts his hand and does not knock"""
    t = s.u; k = ramp(t, .15, shut)                                 # 1 = shut

    def go(c):
        g = cairo.LinearGradient(0, 0, 0, 1350); g.add_color_stop_rgb(0, *K.C("3d3558")); g.add_color_stop_rgb(1, *K.C("57486b")); c.set_source(g); c.paint()
        for i in range(12):                                        # wallpaper stripes, skirting, floor
            box(c, i * 220 - 40, -20, 96, 1080, "4a4063", 2, 0)
        box(c, -10, 1010, 2420, 60, "7d6a86", 2, 5, "2b2540"); box(c, -10, 1070, 2420, 300, "42354f", 2, 0)
        for i in range(5):
            line(c, [(-10, 1110 + 58 * i), (2410, 1110 + 58 * i)], "372c45", 5)
        for i, (x, col) in enumerate(((250, "e8a45c"), (520, "6fae9a"))):   # two family pictures
            box(c, x, 330 + 40 * i, 170, 200, "8d6a4e", 6, 5, "2b2540"); box(c, x + 18, 348 + 40 * i, 134, 164, "efe2cc", 3, 0); oval(c, x + 85, 418 + 40 * i, 34, 34, col); oval(c, x + 85, 492 + 40 * i, 52, 32, col)
        X0, X1, T, B = 1290, 1870, 150, 1075
        box(c, X0 - 46, T - 50, X1 - X0 + 92, B - T + 50, "b98e6d", 6, 7, "2b2540")
        c.save(); c.rectangle(X0, T, X1 - X0, B - T); c.clip()
        g = cairo.LinearGradient(0, T, 0, B); g.add_color_stop_rgb(0, *K.C("ffcf9a")); g.add_color_stop_rgb(1, *K.C("f0967c")); c.set_source(g); c.paint()   # her room
        box(c, X0 - 10, 860, 700, 240, "c97a5c", 2, 0); oval(c, X0 + 170, 470, 210, 210, "fff2c8", a=.45)
        for i in range(4):
            poly(c, [(X0 + 24 + 74 * i, 236), (X0 + 84 + 74 * i, 236), (X0 + 54 + 74 * i, 300)], ("cf5d6a", "76b28c", "f2c14e", "7a6bb0")[i])
        p = M.pose("idle", t, -1, "ROSIE"); p.update(emo="sad", face_yaw=-.5, look=(-.5, .3), arms_front=True, reach={**p["reach"], "r": (-.087, -.645)})
        sc = 640 / K.height("ROSIE", 1.); r = K.draw(c, "ROSIE", X0 + 190, B - 14, p, t, sc); r["who"] = "ROSIE"; hush(c, r)
        c.restore()
        # the leaf: hinge right, opens into her room
        a = (1 - k) * 1.02; xe = X1 - (X1 - X0) * math.cos(a); dy = 74 * math.sin(a)
        L = lambda u, v: (X1 + (xe - X1) * u, (T + (B - 8 - T) * v) + dy * u * (1 - 2 * v) * (1 if v < .5 else .7))
        if a > .02:
            poly(c, [L(1, 0), (L(1, 0)[0] - 24 * math.sin(a), L(1, 0)[1]), (L(1, 1)[0] - 24 * math.sin(a), L(1, 1)[1]), L(1, 1)], "8a5d42", "2b2540", 5)   # its thickness
        poly(c, [L(0, 0), L(1, 0), L(1, 1), L(0, 1)], "a87350", "2b2540", 7)
        for v0, v1 in ((.07, .44), (.54, .92)):
            poly(c, [L(.14, v0), L(.86, v0), L(.86, v1), L(.14, v1)], "bd8761", "7a5038", 6)
        kx, ky = L(.92, .5); oval(c, kx, ky, 24, 24, "ffce78", "6a4522", 5)
        poly(c, [L(.22, .21), L(.78, .21), L(.78, .29), L(.22, .29)], "f7c4d4", "7a4358", 5)      # her sign turns with the leaf
        (x, y), (xa, _), (xb, _) = L(.5, .25), L(.22, .25), L(.78, .25)
        c.save(); c.translate(x, y); c.scale(abs(xb - xa) / 325, 1); text(c, 0, 0, "ROSIE", 58, "7a4358"); c.restore()
        # the light: on the floor and on him, at the end only a line under the door
        a_ = (1 - k); poly(c, [(X0, B), (X0 + (xe - X0) * .98 + 6, B), (X0 - 260 + 300 * k, 1350), (X0 - 900 + 600 * k, 1350)], "ffc890", a=.5 * a_)
        line(c, [(X0 + 4, B - 3), (X1 - 4, B - 3)], "ffdf9f", 13)
        poly(c, [(X0 + 4, B + 3), (X1 - 4, B + 3), (X1 + 40, B + 70), (X0 - 50, B + 70)], "ffc890", a=.30 * k)
        for i in range(2):                                          # two feet in the light: she is still there
            x = X0 + 210 + 96 * i; line(c, [(x, B - 3), (x + 50, B - 3)], "2f2436", 14, k); poly(c, [(x, B + 3), (x + 50, B + 3), (x + 44, B + 70), (x - 14, B + 70)], "42354f", a=.9 * k)
    s.put(700, go)

    def ben(c):
        lift = ramp(t, 1.2, 1.75) - .55 * ramp(t, 1.9, 2.3)
        p = M.pose("idle", t, 1, "BEN"); r0 = p["reach"]["r"]
        p.update(emo="sad", face_yaw=.72, look=(.7, .35 * ramp(t, 1.7, 2.1)), arms_front=True, lean=.03 * lift)
        p["reach"] = {**p["reach"], "r": (r0[0] + (.30 - r0[0]) * lift, r0[1] + (-.60 - r0[1]) * lift)}
        if f is not None:
            p.update(f.face("BEN", 1)(p))
        r = K.draw(c, "BEN", 900, 1290, p, t, 960 / K.height("BEN", 1.)); r["who"] = "BEN"
        q.captain_band(c, r); s.rigs["BEN"] = r
    s.put(1290, ben)


def limousine(c, x, y, m, open_=True):
    """long black car, front to the left. 6 m, wheels .34 m, rear door on its hinge"""
    c.save(); c.translate(x, y); c.scale(m, m); ink = "14131d"; c.set_line_join(cairo.LINE_JOIN_ROUND)
    oval(c, 0, .01, 3.15, .10, "20202c", a=.35)
    def path(pts):
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]:
            c.curve_to(*p) if len(p) == 6 else c.line_to(*p)
        c.close_path()
    body = [(-3.0, -.32), (-3.05, -.70, -2.9, -.86, -2.55, -.90), (-1.55, -.98), (-1.25, -1.36, -1.05, -1.50, -.70, -1.52), (1.75, -1.52), (2.15, -1.50, 2.35, -1.30, 2.55, -.98), (2.95, -.94, 3.05, -.85, 3.02, -.32)]
    path(body); K._rgb(c, "2a2938"); c.fill_preserve(); K._rgb(c, ink); c.set_line_width(.05); c.stroke()
    line(c, [(-2.7, -.80), (2.85, -.80)], "56566c", .035); line(c, [(-2.95, -.46), (2.98, -.46)], "c2c9cf", .035)
    for pts in ([(-1.40, -.98), (-1.02, -1.40), (-.55, -1.42), (-.55, -.98)], [(-.45, -.98), (-.45, -1.42), (.55, -1.42), (.55, -.98)], [(1.62, -.98), (1.62, -1.42), (1.85, -1.41), (2.32, -.98)]):
        poly(c, pts, "9fc3d6", ink, .035)
    line(c, [(-.30, -1.05), (-.05, -1.36)], "e4f3fa", .05, .8)
    if open_:
        poly(c, [(.65, -.98), (.65, -1.42), (1.52, -1.42), (1.52, -.36), (.65, -.36)], "131420", ink, .04)
        box(c, .74, -.80, .66, .30, "7c2f3c", .06, .03, ink); box(c, 1.20, -1.22, .22, .62, "8f3a48", .06, .03, ink)       # red seat inside
    else:
        poly(c, [(.65, -.98), (.65, -1.42), (1.52, -1.42), (1.52, -.98)], "9fc3d6", ink, .035)
    for wx in (-2.0, 2.05):
        oval(c, wx, -.36, .46, .46, "17161f"); oval(c, wx, -.33, .35, .35, "262630", ink, .04); oval(c, wx, -.33, .20, .20, "c7ced6", "6d7480", .03)
        for i in range(5):
            line(c, [(wx, -.33), (wx + .17 * math.cos(i * TAU / 5 + .3), -.33 + .17 * math.sin(i * TAU / 5 + .3))], "868d99", .035)
        oval(c, wx, -.33, .05, .05, "5a606c")
    oval(c, -2.92, -.68, .09, .12, "fff2b8", ink, .03); box(c, 2.90, -.78, .10, .20, "d4453d", .03, .025, ink); box(c, -3.08, -.40, .5, .12, "aeb6c0", .05, .025, ink); box(c, 2.6, -.40, .5, .12, "aeb6c0", .05, .025, ink)
    if open_:                                                       # the leaf swings toward us round its rear edge
        poly(c, [(1.50, -1.42), (2.02, -1.52), (2.02, -.98), (1.50, -.98)], "b4d3e2", ink, .04); poly(c, [(1.50, -.98), (2.02, -.98), (2.02, -.22), (1.50, -.36)], "353446", ink, .04)
        line(c, [(1.62, -.80), (1.80, -.80)], "c2c9cf", .05)
    c.restore()


def coat_stand(c, x, y, m, t=0., col=q.cast.RAIN_YELLOW):
    """(x, y) = floor. 1.75 m stand, the long raincoat hangs from a hook by its collar and drips"""
    c.save(); c.translate(x, y); c.scale(m, m); wood, ink = "8a5a3a", "2b2630"; dk = _edge(col, .78)
    oval(c, 0, 0, .34, .05, "2b2630", a=.22)
    for d in (-1, 1):
        for w, k in ((.075, ink), (.05, wood)):
            line(c, [(0, -.16), (d * .27, -.02)], k, w)
    for w, k in ((.085, ink), (.06, wood)):
        line(c, [(0, -.05), (0, -1.76)], k, w)
        for d in (-1, 1):
            line(c, q._curve((0, -1.52), (d * .10, -1.50), (d * .22, -1.55), (d * .23, -1.70)), k, w * .8)
    oval(c, 0, -1.79, .055, .055, "c98a4e", ink, .014)
    s = .02 * math.sin(1.3 * t)
    c.translate(.02, -1.60); c.rotate(s)
    for d in (-1, 1):                                               # limp sleeves
        pts = [(d * .13, .10), (d * .25, .17), (d * .30, .62), (d * .19, .64), (d * .13, .34)]
        poly(c, pts, dk, ink, .018)
    c.new_path(); c.move_to(-.06, 0); c.curve_to(-.12, .03, -.18, .06, -.19, .14); c.curve_to(-.20, .5, -.25, .8, -.27, 1.12)
    c.curve_to(-.14, 1.17, -.06, 1.10, 0, 1.15); c.curve_to(.10, 1.10, .16, 1.18, .27, 1.12); c.curve_to(.25, .8, .20, .5, .19, .14); c.curve_to(.18, .06, .12, .03, .06, 0); c.close_path()
    K._rgb(c, col); c.fill_preserve(); K._rgb(c, ink); c.set_line_width(.02); c.stroke()
    for pts in ([(-.10, .30), (-.13, .70), (-.15, 1.08)], [(.09, .34), (.13, .72), (.14, 1.08)]):
        line(c, pts, dk, .022)
    line(c, [(0, .10), (0, 1.12)], dk, .018)
    for i in range(4):
        oval(c, .035, .22 + .18 * i, .016, .016, "7a5a1e")
    poly(c, [(-.12, .02), (0, .20), (.12, .02), (.05, -.05), (-.05, -.05)], dk, ink, .016)    # the hood hangs down in front of the hook
    line(c, [(0, -.03), (0, -.10)], ink, .02)
    for i in range(3):
        u = (t * 1.1 + .37 * i) % 1.; oval(c, -.17 + .17 * i, 1.15 + .42 * u * u, .012, .024, "8fd0f2", "4f8fb0", .005, 1 - u ** 6)
    c.restore(); oval(c, x + .03 * m, y + .035 * m, .22 * m, .035 * m, "9fd4ee", "5f9fc0", 2, .8)


DAYS = (("MON", 170), ("TUE", 235), ("TODAY", 560), ("THU", 250), ("FRI", 180))


def tide_chart(s, rise=(.15, 1.6)):
    """tide table on the fridge door. The story's evening is a WEDNESDAY. Every wave moves, today's grows out of its box"""
    t = s.u; k = ramp(t, *rise)

    def go(c):
        g = cairo.LinearGradient(0, 0, 2400, 0); g.add_color_stop_rgb(0, *K.C("a9bcc4")); g.add_color_stop_rgb(.5, *K.C("c8d6da")); g.add_color_stop_rgb(1, *K.C("93a9b3")); c.set_source(g); c.paint()
        box(c, 2190, -20, 90, 1400, "7f949e", 30, 6, "4c5c66")
        c.save(); c.translate(1200, 675); c.rotate(-.012); c.translate(-1200, -675)
        box(c, 262, 112, 1810, 1150, "6b7f88", 10, 0); box(c, 250, 96, 1810, 1150, "fff4d6", 10, 7)
        text(c, 1155, 212, "HIGH TIDES", 128, "263e59")
        for x, col in ((330, "e0564a"), (1980, "f2b53a")):
            oval(c, x, 176, 44, 44, col, "2b2630", 6); oval(c, x - 12, 164, 12, 12, "ffffff", a=.6)
        for i, (day, h) in enumerate(DAYS):
            x, w, top, base = 330 + 336 * i, 306, 560, 1050; now = day == "TODAY"; col = "e2533f" if now else "3f7fa6"
            box(c, x, top, w, base - top + 130, "fffdf3" if not now else "ffe9d8", 14, 6 if not now else 10, "8a9aa2" if not now else "c53938")
            hh = h * (.35 + .65 * k) if now else h
            top_ = [(x + 14 + (w - 28) * j / 40, base - hh * (1 + (.10 if now else .07) * math.sin(j / 40 * TAU * 1.25 + 2.2 * t + i))) for j in range(41)]
            poly(c, [(x + 14, base), *top_, (x + w - 14, base)], "2f6f9c" if now else col); line(c, top_, "eaf8ff" if now else "bfe0ef", 16 if now else 9)
            if now:                                                 # the crest breaks over the edge of the box
                for j in range(9):
                    px, py = top_[4 * j + 3]; oval(c, px, py - 6 - 9 * abs(math.sin(2.6 * t + j)), 17, 14, "ffffff", "9cc4d8", 3)
            text(c, x + w / 2, base + 72, day, 70 if not now else 76, "c53938" if now else "426e8a")
        a = ramp(t, rise[1] - .1, rise[1] + .35)                    # red pen ring round TODAY
        if a > 0:
            pts = [(1155 + 190 * math.cos(-2 + u * .1), 1122 + 62 * math.sin(-2 + u * .1)) for u in range(int(66 * a) + 1)]
            if len(pts) > 1:
                line(c, pts, "d8352c", 13)
        c.restore()
    s.put(1350, go)


def dream(c, cam):
    """cam = (cx, cy, zoom) of the cut: a cold tint and a scalloped white rim, the picture is only imagined"""
    cx, cy, z = cam; w, h = 1920 / z, 1080 / z
    c.rectangle(cx - w, cy - h, 2 * w, 2 * h); c.set_source_rgba(.45, .62, .92, .20); c.fill()
    n = 13; c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for a_, k in ((.45, 1.), (1., .86)):
        c.push_group(); c.set_source_rgba(1, 1, 1, 1)
        for i in range(n * 2):
            u = TAU * i / (n * 2); x, y = cx + math.cos(u) * w * .60, cy + math.sin(u) * h * .64
            c.new_path(); c.arc(x, y, (h * .20 + h * .035 * math.sin(i * 2.3)) * k, 0, TAU); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(a_)
