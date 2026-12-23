"""Chapter 4: the baker. Seconds are local to the shot; w(f, "word") = second in the shot at which a word is spoken, nothing is timed by frame numbers."""
import math

import cairo
import sn_kit as q
from sn_kit import A, FX, K, M, OB, SL, Frame, cut, ramp, bell

PL, cast = q.PL, q.cast
line, oval, poly = q.line, q.oval, K._poly
CUTS = []
AIR, NEW_TIME, PAN = set(), set(), {}
WAIVE = {"POP": {"c04_engine"},                                  # KEY_CUT at 1.33 s switches patrol car/COP to fire cab/OMAR within the timed shot
         "HANDS_LOW": {"c04_let_go"},                              # both hands are under her head: that is the catch
         "EDGE_CUT": {"c04_asleep"},                               # close on two faces: her legs are outside on purpose, both heads are whole
         "TEXT_OUT": {"c04_drop", "c04_sleeve"}}                 # the turned book sinks behind the rim of the bin and is lifted out of the picture: same drawing as everywhere
INK = "2b2630"


def w(f, word, last=1., nth=0):
    """second in this shot at which `word` begins (last = when it is not in the line)"""
    a = f.said(word, nth)
    return a if any(x[2].lower().strip(".,!?…") == word for x in f.s.shot.line["words"]) else last


def hands(s, who, at, base=None, seat=None, d=1, **to):
    """over= : hands on points of the picture. at = mark or (x, y); seat = name of a seat instead. base = more pose changes. to = l=(X, Y), r=(X, Y)"""
    if seat:
        k = A.on_seat(SL, s.stage, seat, who, d); sc = k["scale"]
        x, fl = M.seated_at("sofa", who, k["seat"][0], k["seat"][1], k["d"], sc)
    else:
        x, fl = s.xy(at); sc = s.scale(fl)

    def over(p):
        o = dict(base(p) if callable(base) else base or {})
        n = A.touch({**p, **o}, who, x, fl, sc, **{a: v for a, v in to.items() if v})
        o["reach"] = n["reach"]; o["elbows"] = {}
        return o
    return over


def px(r):
    """pixels of one metre at a rig"""
    return r["h"] / K.height(r["who"]) * K.PPM


def fork(c, x, y, m, rot):
    """fork held at (x, y); rot 0 = points up"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(m, m)
    for lw, col in ((.026, "3f4a58"), (.013, "e9eef2")):
        line(c, [(0, .05), (0, -.15)], col, lw)
        line(c, [(-.022, -.215), (-.022, -.165), (0, -.145), (.022, -.165), (.022, -.215)], col, lw); line(c, [(0, -.215), (0, -.15)], col, lw)
    c.restore()


def under_page(s, who):
    """no speech bubble on the turning page: the bubble hangs on the rig of the speaker, so the rig is taken away while the page covers the picture"""
    s.rigs.pop(who, None); s.put(9999, lambda c: s.rigs.pop(who, None))


def ppm(s, y):
    return s.scale(y) * K.PPM


# ------------------------------------------------------------------ n1, b1: Friday, half past closing
def c04_run(s):
    """he runs to the only warm window of the street; the blind comes half down in front of his nose"""
    t = s.u
    with Frame(s, blind=.5 * ramp(t, 2.35, 3.0)) as f:
        w_ = f.walk("BEN", (60, 1185), (1010, 1185), t0=-.25, gait="run", over=lambda p: dict(emo="scared" if t < 2.4 else "surprise", mouth=.35, look=(.7, -.3), **({} if t < 1.35 else {"reach": {"l": (-.13, -.37), "r": (.02, -.43 + .008 * math.sin(9 * t))}, "elbows": {}, "arms_front": True})))


def shop_door(s, opened=0., swing=0.):
    """glass door in the right wall of the bakery, bell above it. opened 0..1 = the leaf stands outside, swing = angle of the bell"""
    def go(c):
        n = s.stage.split(":")[1].split("+")[0] == "night"
        out, fr = ("23264a", "5d3a34") if n else ("e79a78", "8a4a3c")
        poly(c, [(2112, 962), (2112, 498), (2348, 486), (2348, 1070)], fr, INK, 5)
        poly(c, [(2130, 955), (2130, 516), (2330, 506), (2330, 1053)], out, INK, 3)
        poly(c, [(2130, 955), (2130, 850), (2330, 895), (2330, 1053)], "34365c" if n else "c98672")            # the pavement outside
        poly(c, [(2130, 800), (2130, 640), (2210, 630), (2210, 822)], "3b3d66" if n else "b9705f"); poly(c, [(2240, 830), (2240, 590), (2330, 580), (2330, 855)], "33355c" if n else "a9655a")
        for x, y in ((2150, 680), (2180, 740), (2264, 640), (2296, 720)):
            q._box(c, x, y, 16, 26, "ffd98a", 2, 0)
        g = 1 - .82 * opened                                    # the leaf turns outwards on its right hinge
        if g > .02:
            xl = 2330 - 200 * g; yb = 1053 - 98 * g; yt = 506 + 10 * g
            poly(c, [(xl, yb), (xl, yt), (2330, 506), (2330, 1053)], "b5452f", INK, 4)
            xi = lambda k: xl + (2330 - xl) * k
            poly(c, [(xi(.14), yb - 130), (xi(.14), yt + 38), (xi(.86), 540), (xi(.86), 905)], "3a3d66" if n else "f3c6a0", INK, 3)
            oval(c, xi(.10), 790, 9 * g + 3, 11, "f4cf56", INK, 3)
        c.save(); c.translate(2226, 452); line(c, [(0, -14), (0, 4)], INK, 6); c.rotate(swing)
        poly(c, [(-24, 38), (-15, 6), (0, 0), (15, 6), (24, 38)], "f2c230", INK, 4); oval(c, 0, 42, 7, 7, "a87a1c", INK, 2); c.restore()
    s.put(962, go)


def basket(s, x=1078, y=858):
    """a basket on the end of the counter with the last roll"""
    m = ppm(s, 1122)

    def go(c):
        A_ = PL.bun(); k = .30 * m / 96; c.save(); c.translate(x, y - .07 * m); c.scale(k, k); c.set_source_surface(A_, -48, -56); c.paint(); c.restore()
        poly(c, [(x - .25 * m, y - .10 * m), (x + .25 * m, y - .10 * m), (x + .20 * m, y), (x - .20 * m, y)], "c98a4a", INK, 4)
        for i in range(6):
            a = -.19 + .076 * i; line(c, [(x + a * m * 1.15, y - .09 * m), (x + a * m, y - .01 * m)], "8a5a2c", 4)
        line(c, [(x - .24 * m, y - .05 * m), (x + .24 * m, y - .05 * m)], "8a5a2c", 4)
    s.put(1131, go)


def handbag(c, r, hand):
    m = px(r); x, y = r["hands"][hand][:2]
    pts = q._curve((x - .09 * m, y + .15 * m), (x - .07 * m, y - .03 * m), (x + .07 * m, y - .03 * m), (x + .09 * m, y + .15 * m)); line(c, pts, INK, .036 * m); line(c, pts, "6f3f4e", .020 * m)
    q._box(c, x - .15 * m, y + .12 * m, .30 * m, .20 * m, "8f5064", .03 * m, .012 * m); q._box(c, x - .03 * m, y + .11 * m, .06 * m, .04 * m, "f0c860", .01 * m, .008 * m); M._hands(c, dict(who=r["who"], r=r), hand)


BELL_AT, BEN_DOOR = (1850, 1085), (2165, 1090)


def c04_coat(s):
    """she is on her way home: coat, hat, handbag, the key already in the lock"""
    t = s.u; tw = .012 * math.sin(14 * t) * (t > .5)
    with Frame(s) as f:
        shop_door(s); basket(s)
        at = (2010, 1085)

        def key(c, r):
            handbag(c, r, "l"); m = px(r); x, y = r["hands"]["r"][:2]
            line(c, [(x, y), (x + .13 * m, y + .01 * m)], INK, .030 * m); line(c, [(x, y), (x + .13 * m, y + .01 * m)], "f2c230", .016 * m); M._hands(c, dict(who="BAKER", r=r), "r")
        f.on("BAKER", "idle", at, 1, turn=.8, after=key, over=hands(s, "BAKER", at, dict(emo="smile", mouth=0., look=(.6, .1), arms_front=True), d=1, r=(2118, 793 + 300 * tw), l=(1935, 910)))


def c04_ask_back(s):
    """one foot is outside again: no money. He asks from the door"""
    t = s.u
    with Frame(s) as f:
        shop_door(s, 1., .3 * math.sin(9 * t) * math.exp(-1.2 * t)); basket(s)
        f.on("BAKER", "idle", BELL_AT, 1, turn=.75, after=lambda c, r: handbag(c, r, "l"), over=dict(emo="smile", mouth=0., look=(.7, .1)))
        back = w(f, "back", 1.4)
        k = ramp(t, back - .3, back)
        f.on("BEN", "talk", BEN_DOOR, -1, over=lambda p: dict(emo="sad", look=(-.7, -.15), face_yaw=-.6, lean=.03, elbows={}, reach={"l": (-.19 - .05 * k, -.40 - .14 * k), "r": (.20, -.40)}), after=lambda c, r: pocket(c, r))


def pocket(c, r):
    """the empty lining of the trouser pocket hangs out"""
    m = px(r); H = r["h"]; x, y = r["hands"]["r"][:2]
    poly(c, [(x - .05 * m, y - .02 * m), (x + .03 * m, y - .02 * m), (x + .05 * m, y + .10 * m), (x - .01 * m, y + .14 * m), (x - .06 * m, y + .09 * m)], "fff8e8", "6b7c93", .009 * m); M._hands(c, dict(who=r["who"], r=r), "r")


FRONT = [cut("bakery:dusk+front", "c04_run", (1080, 830, 1.3), "wide"), cut("bakery:dusk", "c04_coat", (1702, 800, 1.42), "full")]
CUTS.append(("c04_n1", FRONT, [("mrs", .56, -.2)]))
CUTS.append(("c04_b1", [cut("bakery:dusk", "c04_ask_back", (1960, 800, 2.2), "medium", True)]))


# ------------------------------------------------------------------ n2: tok. The coat comes off, the engine comes out
def c04_unbutton(s):
    """yes. Her hand opens the coat by itself, button after button; her eyes look at the hand"""
    t = s.u
    with Frame(s) as f:
        yes = w(f, "yes", .58); t0 = yes + .38; n = min(4., max(0., (t - t0) / .175))
        shop_door(s, 1.); at = BELL_AT

        def coat(c, r):
            m = px(r); x = r["head"][0] + .02 * m; y0 = r["head"][1] + 1.42 * r["head"][2]; gap = .085 * m
            k = n / 4
            if n > 0:                                           # the two sides fall open from the top: the apron is still under it
                h = gap * n + .03 * m
                half = (.13 * k + .01) * m
                tip = (x, y0 + h)
                poly(c, [(x - half, y0), (x, y0 - .05 * m * k), (x + half, y0), tip],
                     "fff4e2", INK, .007 * m)
                for side in (-1, 1):
                    edge = x + side * half
                    poly(c, [(edge, y0), (edge + side * half * .32, y0 + h * .24),
                             (edge - side * half * .16, y0 + h * .29), tip],
                         "955c4c", INK, .006 * m)
            for i in range(4):
                if i >= int(n):
                    oval(c, x, y0 + gap * i + .04 * m, .019 * m, .019 * m, "f0d9a8", INK, .007 * m)
            handbag(c, r, "l"); M.redraw_arm(c, "BAKER", r, "r")
        sc = s.scale(at[1]); H = K.height("BAKER", sc)
        f.on("BAKER", "idle", at, 1, outfit=cast.BELL_COAT, yes=yes if t < yes + .5 else None, turn=.25, after=coat,
             over=lambda p: dict(emo="smile" if t < yes else "surprise", look=(.5, 0.) if t < yes else (.15, 1.), mouth=0., face_roll=0. if t < yes + .5 else .10, arms_front=True, elbows={}, reach={"l": (-.19, -.40), "r": (.07 + .09 * n / 4 + .08 * (1 - ramp(t, yes + .2, t0)), -.40 - .155 * ramp(t, yes + .2, t0) + .085 * n / 4)}))


BELLX = 1200
KEY_CUT = 1.33


def move(camera, shot, u):
    if shot.action == "c04_engine" and u < KEY_CUT:
        return dict(camera, cx=1200, cy=787, z=2.24 + .09 * u)
    if shot.action == "c04_sleeve":
        k = ramp(u, 1.35, 4.1)
        return dict(camera, cx=1390 + 195 * k, cy=880 - 185 * k)
    return camera


def patrol(s):
    """An unvoiced question, a TOK, then a salute with the free hand."""
    from filmkit import core
    s.stage = "sn_town:dusk"
    s.c.set_source_surface(core.background(s.stage, "medium", 2.4))
    s.c.paint()
    t = s.u
    with Frame(s, people=None) as f:
        s.put(1000, lambda c: OB.police_car(c, 1120, 1040, 218, d=1, lights_on=True))
        yes = .28
        give = ramp(t, .36, .85)
        salute = ramp(t, .55, .84)
        take = ramp(t, .66, 1.06)
        palm = (1275 - 90 * give, 910 - 56 * give)
        f.on("BEN", "idle", (1065, 1120), 1, turn=.6,
             over=hands(s, "BEN", (1065, 1120), dict(emo="happy" if give else "confident",
                        mouth=.5 if t < .3 else .15, arms_front=True),
                        r=(1120 + 63 * take, 978 - 112 * take)))
        if t < .44:
            f.ask(t0=0, r=34)
        def officer(p):
            pose = hands(s, "COP", (1345, 1120), dict(emo="surprise", motion_yaw=0., arms_front=True),
                         d=-1, l=palm, r=(1428 + 73 * bell(t, .55, .84), 967 - 330 * salute))(p)
            pose["elbows"] = {"r": (.17 + .14 * salute, -.45 - .21 * salute)}
            if t > yes + .33:
                pose["look"] = (-.3, .6)
                pose["mouth"] = 0.
                q.own_mouth(pose, width=1.65, open_=.85, t=t)
            return pose
        f.on("COP", "idle", (1345, 1120), -1, turn=.38,
             yes=yes if t <= yes + .33 else None, over=officer)

        def keys(c):
            r = s.rigs["COP"]
            x, y = r["hands"]["l"][:2]
            c.save()
            c.translate(x, y + 16)
            c.rotate(.32 * math.sin(11 * t) * (1 - take))
            for col, width in ((INK, 8), ("f4f1d9", 4)):
                c.arc(0, 0, 19, 0, math.tau)
                K._rgb(c, col)
                c.set_line_width(width)
                c.stroke()
            poly(c, [(-6, 40), (6, 40), (6, 62), (13, 66), (6, 72),
                     (12, 78), (0, 88), (-6, 82)], "fff1ab", INK, 3)
            q._box(c, -17, 14, 34, 40, "292537", 8, 3)
            oval(c, 0, 31, 8, 8, "ffda67", INK, 2)
            c.restore()
            M._hands(c, dict(who="COP", r=r), "l")
            if take > .65:
                M._hands(c, dict(who="BEN", r=s.rigs["BEN"]), "r")
        s.put(1225, keys)




def c04_engine(s):
    """Ben at the wheel, helmet too big, Omar holds on, Kevin rings the bell. Street lamps slide over the glass"""
    if s.u < KEY_CUT:
        return patrol(s)
    engine(s, s.u)


def engine(s, t):
    """the cab from the front; t runs from KEY_CUT on. Also the second line of the film (c01_n2)"""
    b = 2.5 * math.sin(23 * t) + 1.5 * math.sin(37 * t)
    with Frame(s, driver=None, flash=True) as f:
        # The truck pulls away. Shrink the bakery toward the vanishing point.
        def street(c):
            from filmkit import core
            c.save()
            for x in (0, 1645):
                c.rectangle(x, 0, 755, 1100)
            c.clip()
            z = 1.45 / (1 + .38 * (t - KEY_CUT))
            c.translate(1200, 610)
            c.scale(z, z)
            c.translate(-1200, -610)
            c.set_source_surface(core.background("sn_town:night", "medium", 1.6))
            c.get_source().set_extend(cairo.EXTEND_PAD)
            c.paint()
            c.restore()
            # Restore the mirrors in front of the moving street.
            for d in (-1, 1):
                x = 1200 + 521 * d
                line(c, [(1200 + 432*d, 397), (x, 397), (x, 552)], PL.ink, 22)
                PL.box(c, x - 40, 431, 80, 158, PL.ink, 17)
                PL.box(c, x - 30, 447, 60, 113, "748b94", 14)
        s.put(900, street)
        steer = .16 * math.sin(2.6 * t)

        def cab(who, seat, x0, over, after):
            def go(c):
                kw = A.on_seat(SL, s.stage, seat, who); c.save(); c.rectangle(x0, 346, 373, 411); c.clip(); c.translate(0, b)
                ca = cast.clothes(who, f.id, s.stage)
                r = s.rigs[who] = M.draw(c, "sofa", who, t=t, over=over, **{**kw, **ca}); after(c, r); c.restore()
                c.save(); c.rectangle(x0, 346, 373, 411); c.clip()
                u = (t * 1.5 + (0 if x0 > 1200 else .5)) % 1; X = x0 + (u * 560 - 120 if x0 > 1200 else 493 - u * 560)
                K._rgb(c, "ffe6b0", .20); c.new_path(); c.move_to(X, 340); c.line_to(X + 60, 340); c.line_to(X + 10, 760); c.line_to(X - 50, 760); c.close_path(); c.fill(); c.restore()
            s.put(1160, go)
        cab("BEN", "driver", 1220, {**PL.DRIVE, "emo": "laugh", "mouth": .7, "reach": {"l": (-.131, -.428 + .05 * steer), "r": (.131, -.428 - .05 * steer)}, "face_roll": steer * .4}, lambda c, r: (PL.driving(c, r), q.fire_helmet(c, r)))
        up = abs(math.sin(7 * t))
        cab("OMAR", "passenger", 807, dict(emo="surprise" if t < 1. else "happy", mouth=.5, motion_yaw=0., face_yaw=.25, look=(.4, 0.), arms_front=True, elbows={}, reach={"l": (-.24, -.62 - .02 * up), "r": (.20, -.44)}), lambda c, r: q.armbands(c, r, 2))
        m = 215; hit = (t * 2.2) % 1; ring = math.sin(30 * hit) * math.exp(-5 * hit)

        def kev(c):
            y = 660 + b; PL.kevin(c, BELLX - 34, y, .59 * m, t, "look" if hit < .5 else "idle", 1)
            c.save(); c.translate(BELLX + 62, y - 104); line(c, [(0, 104), (0, -26), (0, -26)], INK, 12); line(c, [(0, 100), (0, -24)], "c9d2da", 6); c.rotate(.35 * ring)
            poly(c, [(-34, 48), (-24, 0), (-10, -16), (10, -16), (24, 0), (34, 48)], "f2c230", INK, 5); oval(c, 0, 52, 9, 9, "a87a1c", INK, 3); c.restore()
        s.put(1300, kev)


CUTS.append(("c04_n2", [cut("bakery:dusk", "c04_unbutton", (1850, 775, 3.3), "close"), cut("fire_engine:night", "c04_engine", (1200, 560, 1.6), "medium")], [("then", .35, -.2)]))


# ------------------------------------------------------------------ n3: Sunday night
WINDOW = (408, 520, 470, 265)                                   # the lit window of the bakery in the town plate


def notes(c, x, y, t, a=1.):
    """two or three small notes of somebody who whistles"""
    for i in range(3):
        u = (t * .7 + i / 3) % 1; X = x - 120 * u; Y = y - 90 * u - 12 * math.sin(6 * u + i); k = a * bell(u, 0, 1) ** .5
        if k > .02:
            oval(c, X, Y, 9, 7, "fff3d0", None, 0, k); K._rgb(c, "fff3d0", k); c.set_line_width(4); c.new_path(); c.move_to(X + 8, Y); c.line_to(X + 8, Y - 32); c.line_to(X + 20, Y - 24); c.stroke()


def helmet_under(c, r, hand):
    """the fire helmet between arm and body"""
    m = px(r); x, y = r["hands"][hand][:2]; q.fire_helmet(c, {"head": (x, y + .01 * m, .125 * m), "yaw": 0.}); M._hands(c, dict(who=r["who"], r=r), hand); M.redraw_arm(c, r["who"], r, hand)


def c04_one_light(s):
    """a dark empty street, one lit window, and he whistles"""
    t = s.u
    with Frame(s, people=None) as f:
        x, y, a, h = WINDOW

        def dark(c):
            c.save(); c.set_fill_rule(1); c.rectangle(-50, -50, 2500, 1450); c.rectangle(x, y, a, h); K._rgb(c, "11122c", .58); c.fill(); c.restore()
            q.halo(c, x + a / 2, y + h * .6, 420, "ffcf7a", .35)
            q._box(c, x, y, a, h * .5, "c78e62", 0, 4)
            for i in range(1, 8):
                line(c, [(x, y + h * .5 * i / 8), (x + a, y + h * .5 * i / 8)], "925344", 3)
            c.new_path(); c.move_to(x, 935); c.line_to(x + a, 935); c.line_to(x + a + 130, 1080); c.line_to(x - 60, 1080); c.close_path(); K._rgb(c, "ffcf7a", .20); c.fill()
        s.put(880, dark)
        f.walk("BEN", (2130, 1130), (560, 1130), t0=-.55, over=lambda p: dict(emo="happy", mouth=.12, reach={**p.get("reach", {}), "r": (.17, -.42)}), after=lambda c, r: (helmet_under(c, r, "r"), notes(c, r["head"][0] - 1.3 * r["head"][2], r["head"][1], t)))


def c04_light_on(s):
    """the light slides over his face. He stops, the whistling stops"""
    t = s.u
    with Frame(s, light=True, blind=.5) as f:
        stop = 1.05
        s.put(1039, lambda c: (K._rgb(c, "14152f", .62), c.rectangle(1846, -50, 700, 1130), c.fill()))   # every other shop is dark
        w_ = f.walk("BEN", (2210, 1180), (1900, 1180), t0=-.1, over=lambda p: dict(emo="happy" if t < stop else "surprise" if t < stop + .5 else "scared", mouth=.12 if t < stop - .1 else 0. if t < 1.6 else .15, look=(-.6, -.1), face_yaw=-1.0, reach={**p.get("reach", {}), "r": (.17, -.42)}),
               after=lambda c, r: (helmet_under(c, r, "r"), warm(c, r, ramp(t, .1, .9)), notes(c, r["head"][0] - 1.3 * r["head"][2], r["head"][1], t, 1 - ramp(t, stop - .3, stop))))


def warm(c, r, k):
    """light from the window on the left half of his face"""
    hx, hy, R = r["head"]; c.save(); c.new_path(); c.arc(hx, hy, R * .97, 0, math.tau); c.clip(); q.halo(c, hx - R * (2.0 - 1.1 * k), hy, 1.6 * R, "ffd070", .42); c.restore()


CUTS.append(("c04_n3", [cut("town:night", "c04_one_light", (1130, 800, 1.05), "wide"), cut("bakery:night+front", "c04_light_on", (1790, 800, 2.3), "close")], [("the light", .60, -.2)]))


# ------------------------------------------------------------------ n4, w1: nine hundred rolls
BELL = (1262, 1118)                                             # right beside the end of the counter


def coat_stand(s, reach=0.):
    """her coat and her hat hang there; one sleeve lifts towards her"""
    m = ppm(s, 985); x, y = 1425, 985

    def go(c):
        line(c, [(x, y - .02 * m), (x, y - 1.78 * m)], INK, .062 * m); line(c, [(x, y - .02 * m), (x, y - 1.78 * m)], "7a4a30", .040 * m)
        for a in (-.2, 0, .2):
            line(c, [(x, y - .10 * m), (x + a * m, y)], INK, .055 * m); line(c, [(x, y - .10 * m), (x + a * m, y)], "7a4a30", .034 * m)
        q._box(c, x - .02 * m, y - 1.64 * m, .28 * m, .035 * m, "7a4a30", 4, 4)
        cx = x + .06 * m; top = y - 1.58 * m; a = 1.45 * reach
        sh = (cx - .15 * m, top + .12 * m); el = (sh[0] - .25 * m * math.sin(.12 + a * .62), sh[1] + .25 * m * math.cos(.12 + a * .62)); ha = (el[0] - .25 * m * math.sin(.05 + a * .75), el[1] + .25 * m * math.cos(.05 + a * .75))
        poly(c, [(cx - .05 * m, top), (cx + .05 * m, top), (cx + .19 * m, top + .10 * m), (cx + .24 * m, top + .98 * m), (cx - .22 * m, top + .98 * m), (cx - .18 * m, top + .10 * m)], "8c5a50", INK, .013 * m)
        line(c, [(cx, top + .06 * m), (cx + .01 * m, top + .97 * m)], "5f3a34", .012 * m)
        for i in range(4):
            oval(c, cx + .035 * m, top + (.24 + .15 * i) * m, .016 * m, .016 * m, "f0d9a8", INK, .006 * m)
        r_ = [(cx + .17 * m, top + .13 * m), (cx + .22 * m, top + .60 * m)]; line(c, r_, INK, .125 * m); line(c, r_, "7f5048", .100 * m)
        line(c, [sh, el, ha], INK, .125 * m); line(c, [sh, el, ha], "9a665b", .100 * m)
        oval(c, ha[0], ha[1], .045 * m, .045 * m, "4a2c28", INK, .010 * m)
        hx, hy = x + .02 * m, y - 1.80 * m; c.new_path(); c.arc(hx, hy + .04 * m, .13 * m, math.pi, math.tau); c.close_path(); K._rgb(c, "b98a5a"); c.fill_preserve(); K._rgb(c, INK); c.set_line_width(.012 * m); c.stroke()
        q._box(c, hx - .15 * m, hy + .02 * m, .30 * m, .055 * m, "a3774a", .02 * m, .012 * m); oval(c, hx, hy - .10 * m, .04 * m, .04 * m, "e8d2b0", INK, .010 * m)
    s.put(985, go)


def till_rolls(s):
    """rolls on the till and all along the counter"""
    def go(c):
        for i, (x, y, k) in enumerate([(170 + 88 * j + 14 * math.sin(3 * j), 852 + 6 * math.sin(5 * j), .92) for j in range(11)] + [(405, 758, .8), (470, 760, .8), (437, 726, .8)]):
            c.save(); c.translate(x, y); c.rotate(.2 * math.sin(i * 7)); c.scale(k, k); c.set_source_surface(PL.bun(), -48, -56); c.paint(); c.restore()
    s.put(1131, go)


def worn(p):
    """pose + the brows of somebody who cannot any more: inner ends up (the half shut lids of the library alone look angry)"""
    def brows(c, th, s_):
        for d in (-1, 1):
            a, b = K._sph(d * .15, .60, 1., th), K._sph(d * .68, .40, 1., th)
            if min(a[2], b[2]) > .1:
                mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .05); pts = [a[:2], mid, b[:2]]
                line(c, pts, "f2cfa9", .13); line(c, pts, "8d8074", .062)
    q._overlay(p, brows)
    return p


def holding(s, look, **more):
    """both hands on the end of the counter, arms tremble; on_top paints the arms over the counter"""
    t = s.u; q_ = .9 * math.sin(31 * t)
    o = hands(s, "BAKER", BELL, dict(mouth=0., look=look, arms_front=True, lean=-.07, **more), d=-1, l=(1088 + q_, 850), r=(1140 + q_, 866))
    return lambda p: worn(o(p))


def on_top(s, *labs):
    def go(c):
        for h in labs:
            M.redraw_arm(c, "BAKER", s.rigs["BAKER"], h); M._hands(c, dict(who="BAKER", r=s.rigs["BAKER"]), h)
    s.put(1131.5, go)


def bakery_night(s, bell_=0., opened=0., reach=0.):
    shop_door(s, opened, bell_); till_rolls(s); coat_stand(s, reach)


def c04_nine_hundred(s):
    """like snow up to the door, and in the middle somebody who cannot leave"""
    t = s.u
    with Frame(s, rolls=900) as f:
        bakery_night(s, .22 * math.sin(8 * t) * math.exp(-.9 * t))
        f.on("BAKER", "idle", BELL, -1, turn=.7, over=holding(s, (-.4, .5), emo="shame"))
        on_top(s, "l", "r")


def c04_white_hands(s):
    """two hands that cannot let go; behind her the coat reaches out a sleeve"""
    t = s.u
    with Frame(s, rolls=900) as f:
        bakery_night(s, reach=ramp(t, .45, 1.5) + .04 * math.sin(3 * t))
        f.on("BAKER", "idle", BELL, -1, turn=.7, over=holding(s, (-.4, .9), emo="shame"))
        on_top(s, "l", "r")


def c04_red_eyes(s):
    """her lids sink, snap open, sink"""
    with Frame(s, rolls=900) as f:
        bakery_night(s, reach=.0)
        f.on("BAKER", "idle", BELL, -1, turn=.35, over=holding(s, (-.1, .1), emo="shame", face_roll=.10 * q.nod_off(s.u) - .05))
        on_top(s, "l", "r")


def bag_on(c, r, hand):
    """small paper bag with a rolled top; his roll looks out"""
    m = px(r); x, y = r["hands"][hand][:2]
    poly(c, [(x - .10 * m, y - .01 * m), (x + .10 * m, y - .01 * m), (x + .115 * m, y + .25 * m), (x - .115 * m, y + .25 * m)], "d9a968", INK, .011 * m)
    poly(c, [(x + .05 * m, y), (x + .10 * m, y - .01 * m), (x + .115 * m, y + .25 * m), (x + .06 * m, y + .25 * m)], "c08e50"); q._box(c, x - .115 * m, y - .045 * m, .23 * m, .05 * m, "e8c188", .015 * m, .011 * m)
    line(c, [(x - .06 * m, y + .08 * m), (x - .05 * m, y + .18 * m)], "b98548", .010 * m); K._rgb(c, "b5452f"); q.text(c, x - .01 * m, y + .15 * m, "BEN", .058 * m, "9a3b2c"); M._hands(c, dict(who=r["who"], r=r), hand)


def c04_usual(s):
    """a real smile. The bag has been ready for two days"""
    t = s.u
    with Frame(s, rolls=900) as f:
        bakery_night(s)
        up = ramp(t, w(f, "the", 2.1) - .5, w(f, "the", 2.1) - .1)
        o = hands(s, "BAKER", BELL, dict(look=(.6, 0.), arms_front=True), d=1, r=(1385 + 14 * up, 965 - 95 * up), l=(1190, 968))
        f.on("BAKER", "talk", BELL, 1, real=.25, turn=.5, over=o, after=lambda c, r: bag_on(c, r, "r"))


CUTS.append(("c04_n4", [cut("bakery:night", "c04_nine_hundred", (1230, 790, 1.02), "wide"), cut("bakery:night", "c04_white_hands", (1235, 800, 3.0), "medium"), cut("bakery:night", "c04_red_eyes", (1262, 745, 4.4), "close")],
             [("missus", .40, -.15), ("she", .70, -.15)]))
CUTS.append(("c04_w1", [cut("bakery:night", "c04_usual", (1300, 800, 2.4), "medium", True)]))


# ------------------------------------------------------------------ n5: she is free, and falls
FALL = (1400, 1118)


def c04_let_go(s):
    """he is back: the knees let go. He throws himself over the rolls"""
    t = s.u
    with Frame(s, rolls=900) as f:
        go = w(f, "knees", 1.84) + .15; bakery_night(s, .5 * math.sin(9 * t) * math.exp(-.8 * t), 1.)
        if t < go:
            k = ramp(t, go - .5, go)
            f.on("BAKER", "idle", BELL, 1, turn=.5, over=dict(emo="smile" if t < go - .5 else "neutral", mouth=0., look=(.6, .2), root_y=0., lean=.03 * math.sin(12 * t) * k))
            f.walk("BEN", (2255, 1118), (START[0], 1118), t0=go - .56, gait="run", over=dict(emo="scared", mouth=.5))
        else:
            f.pair("catch_head", ("BEN", "BAKER"), FALL, go - .06, over={"BEN": dict(emo="scared"), "BAKER": lambda p: dict(emo="neutral", blink=max(p.get("blink", 0.), ramp(t, go + .1, go + .45)))})


START = (1800, 0)


def c04_no_weight(s):
    """he has her. He was ready for weight and there is none"""
    t = s.u
    with Frame(s, rolls=900) as f:
        bakery_night(s, 0., 1.); less = w(f, "almost", 1.6)
        f.pair("catch_head", ("BEN", "BAKER"), FALL, -1.1, over={"BEN": lambda p: dict(emo="scared" if t < less - .8 else "surprise" if t < less + .4 else "sad", mouth=.3 if t < less - .8 else .12, look=(-.5, 1.), face_roll=-.20), "BAKER": dict(blink=1. - .5 * bell(t, .5, 1.5))})
        rx = 1690 + 190 * (1 - math.exp(-1.6 * t))              # one roll that he kicked rolls away

        def roll(c):
            c.save(); c.translate(rx, 1165); c.rotate((rx - 1690) / 24); c.scale(.8, .8); c.set_source_surface(PL.bun(), -48, -34); c.paint(); c.restore()
        s.put(1166, roll)


def c04_asleep(s):
    """asleep, flour on her cheek; his face over her is very young"""
    t = s.u
    with Frame(s, rolls=900) as f:
        bakery_night(s, 0., 1.)
        f.pair("catch_head", ("BEN", "BAKER"), FALL, -3., over={"BEN": lambda p: dict(emo="sad", mouth=0., look=(-.5, 1.), face_roll=-.20, blink=1. if 1.0 < t < 1.12 else 0.), "BAKER": dict(blink=1., mouth=.06 + .05 * math.sin(2.2 * t))})


CUTS.append(("c04_n5", [cut("bakery:night", "c04_let_go", (1690, 800, 1.42), "full"), cut("bakery:night", "c04_no_weight", (1560, 930, 2.3), "medium"), cut("bakery:night", "c04_asleep", (1580, 955, 3.05), "close")],
             [("you", .38, -.1), ("she's", .76, -.15)]))


# ------------------------------------------------------------------ n6: a cake
def c04_cake(s):
    """no angry word: a cake on the step. Kevin finds it first"""
    t = s.u
    with Frame(s) as f:
        y = 893; m = ppm(s, y) * 1.75
        s.put(y, lambda c: q.cake(c, 1270, y, m, lit=False, card="THANK YOU FOR COMING BACK"))
        x0, x1, go, v = 1760, 1500, .9, 150.; here = t > go + (x0 - x1) / v; kx = max(x1, x0 - v * max(0., t - go)); kh = .59 * ppm(s, 965)
        look = here and t > go + (x0 - x1) / v + .35
        if here or t < go:
            s.put(965, lambda c: PL.kevin(c, kx, 965, kh, t, "look" if look else "idle", -1))
        else:
            s.put(965, lambda c: PL.kevin(c, kx, 965 - 5 * abs(math.sin(8 * t)), kh, 0., "idle", -1))


def c04_kevin_eats(s):
    """no table is free any more: they sit on the floor, a pizza box is the table. Ben has the fork in his hand and cannot. Kevin can"""
    t = s.u
    with Frame(s) as f:
        dn = ramp(t, .35, .95); at = (985, 1118); cx, cy, m = 1245, 1118, ppm(s, 1118)
        f.on("BEN", "sit_floor", at, 1, turn=.55, over=lambda p: dict(emo="sad", look=(.6, .9), mouth=0., elbows={}, reach={**p.get("reach", {}), "r": (.27, -.40 + .11 * dn)}),
             after=lambda c, r: (fork(c, *r["hands"]["r"][:2], px(r), .9 + .9 * dn), M._hands(c, dict(who="BEN", r=r), "r")))
        s.put(1118, lambda c: (PL.pizza(c, cx, cy, 2, .062 * m, False), q.cake(c, cx, cy - .125 * m, m * 1.1, lit=False)))
        u = t % 1.1; peck = bell(u, .05, .35) + bell(u, .4, .7)
        s.put(1130, lambda c: PL.kevin(c, 1440 - 34 * peck, 1132, .59 * m, t, "look" if peck < .15 else "idle", -1))
        if t > .3:
            def crumbs(c):
                for i in range(5):
                    v = (t * 1.8 + i * .21) % 1; oval(c, cx + (.16 + .03 * i + .10 * v) * m, cy - (.26 + .10 * v - .36 * v * v) * m, .010 * m, .008 * m, "b56a3c", None, 0, 1 - .5 * v)
            s.put(1131, crumbs)


CUTS.append(("c04_n6", [cut("home_front:day", "c04_cake", (1400, 800, 2.7), "medium"), cut("kitchen:day", "c04_kevin_eats", (1270, 930, 2.3), "medium")], [("that's", .80, -.95)]))


# ------------------------------------------------------------------ n7: push-up forty thousand
def tally(c, x, y, m, rot=0.):
    """five chalk strokes on the floor"""
    c.save(); c.translate(x, y); c.scale(1, .42); c.rotate(rot)
    for i in range(4):
        line(c, [((-.12 + .07 * i) * m, .12 * m), ((-.11 + .07 * i) * m, -.12 * m)], "f4f4ff", .020 * m, .85)
    line(c, [(-.17 * m, .08 * m), (.15 * m, -.07 * m)], "f4f4ff", .020 * m, .85); c.restore()


def night_hall(s):
    """one lamp over the mat, the hall round it is black, chalk strokes on the whole floor"""
    def go(c):
        for j in range(11):
            y = 868 + 9 * j + 3.1 * j * j; m = ppm(s, y)
            n = int(2100 / (.44 * m))
            for i in range(-n // 2, n // 2 + 1):
                x = 1200 + i * .44 * m + 8 * math.sin(i * 3 + j)
                if abs(x - 1200) < 355 + 1. * (y - 930) and 925 < y < 1090:
                    continue
                tally(c, x, y, m, .12 * math.sin(i * 5 + j * 3))
        g = cairo.RadialGradient(1200, 985, 160, 1200, 985, 900); g.add_color_stop_rgba(0, .05, .05, .16, .05); g.add_color_stop_rgba(.55, .05, .05, .16, .60); g.add_color_stop_rgba(1, .05, .05, .16, .84)
        c.save(); c.translate(0, 985 * .35); c.scale(1, .65); c.set_source(g); c.rectangle(-50, -900, 2500, 3000); c.fill(); c.restore()
        g = cairo.LinearGradient(0, 120, 0, 1010); g.add_color_stop_rgba(0, 1, .93, .68, .34); g.add_color_stop_rgba(1, 1, .93, .68, .10)
        c.new_path(); c.move_to(1165, 120); c.line_to(1235, 120); c.line_to(1640, 1000); c.curve_to(1560, 1090, 840, 1090, 760, 1000); c.close_path(); c.set_source(g); c.fill()
        line(c, [(1200, -20), (1200, 84)], "16162a", 8); poly(c, [(1176, 80), (1224, 80), (1262, 126), (1138, 126)], "39406a", "16162a", 5); oval(c, 1200, 128, 54, 10, "fff0b8", None)
    s.put(700, go)


def c04_dark_hall(s):
    t = s.u
    with Frame(s) as f:
        night_hall(s); f.pushups("mat", "PIKE", tired=.55, rate=1.1)
        go = w(f, "still", 2.5) - 1.2                           # Ben comes out of the dark with a pillow under his arm
        f.walk("BEN", (2330, 1012), (1560, 1012), t0=go, over=lambda p: dict(emo="sad", mouth=0., look=(-.7, .3), arms_front=True, elbows={}, reach={**p.get("reach", {}), "l": (-.22, -.50), "r": (-.06, -.44)}),
               after=lambda c, r: (pillow(c, r["hands"]["l"][0] + .05 * px(r), r["hands"]["l"][1] + .02 * px(r), px(r) * .9, -.1), M._hands(c, dict(who="BEN", r=r))))

        def gloom(c):                                           # who is far from the lamp is dark too
            g = cairo.LinearGradient(1560, 0, 2150, 0); g.add_color_stop_rgba(0, .05, .05, .16, 0); g.add_color_stop_rgba(1, .05, .05, .16, .62); c.set_source(g); c.rectangle(1560, 480, 900, 560); c.fill()
        s.put(1100, gloom)


def pillow(c, x, y, m, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(m, m)
    c.new_path(); c.move_to(-.27, -.03); c.curve_to(-.20, -.10, .20, -.10, .27, -.03); c.curve_to(.29, .02, .28, .06, .26, .09); c.curve_to(.16, .12, -.16, .12, -.26, .09); c.curve_to(-.29, .05, -.29, .0, -.27, -.03); c.close_path()
    K._rgb(c, "fdf6ea"); c.fill_preserve(); K._rgb(c, INK); c.set_line_width(.012); c.stroke()
    for x_ in (-.12, .0, .12):
        line(c, [(x_ - .05, .07), (x_ + .05, -.05)], "b7c7ea", .012)
    c.restore()


def c04_pillow(s):
    """? tok, a nod, and down he goes again. Ben pushes a pillow under him"""
    t = s.u
    with Frame(s) as f:
        night_hall(s); yes = .95
        # The shove ends at peak speed. Friction slows the released pillow.
        u = min(1., max(0., (t - 1.62) / .38))
        k = u*u/.4 if u < .4 else 1 - (1-u)**2/.6
        f.pushups("mat", "PIKE", tired=.8, yes=yes, rate=1.25)
        y = 1012; bx = 1490; m = ppm(s, y); lay = ramp(t, 1.30, 1.62)
        X = 1432 - 60 * lay - 124 * k; Y = y - .46 * m + .37 * m * lay ** 1.5                    # held in front of him, laid down, pushed: it slides the last bit alone
        hx = X if k < .45 else 1372 - 124 * .45
        o = hands(s, "BEN", (bx, y), lambda p: dict(M.kneel(-1, "BEN", "sad"), emo="sad", mouth=.35 if .15 < t < .55 else 0., look=(-.8, .5), arms_front=True, lean=-.05 - .30 * lay), d=-1, l=(hx + .20 * m, Y - .02 * m), r=(hx + .27 * m, Y + .05 * m))
        f.on("BEN", "kneel", (bx, y), -1, over=o)
        # Once released the cushion goes under Pike, never over his chin.
        s.put(s.xy("mat")[1] - 1 if k > .45 else 1013, lambda c: pillow(c, X, Y, m))
        s.put(1014, lambda c: M._hands(c, dict(who="BEN", r=s.rigs["BEN"])))
        if t < 1.5:
            f.ask("?", t0=.15, r=40)


CUTS.append(("c04_n7", [cut("sports_hall:night", "c04_dark_hall", (1200, 760, 1.1), "wide"), cut("sports_hall:night", "c04_pillow", (1330, 880, 2.5), "medium")], [("at", .62, -.35)]))


# ------------------------------------------------------------------ o1, n8, n9: the book goes into the bin
def book_in(c, r, labs="lr", dx=0., dy=0., rot=0., state="flat"):
    """the No Book between his hands"""
    m = px(r); a, b = r["hands"]["l"][:2], r["hands"]["r"][:2]
    q.book(c, (a[0] + b[0]) / 2 + dx * m, (a[1] + b[1]) / 2 + dy * m, m, state, rot)
    for h in labs:
        M._hands(c, dict(who=r["who"], r=r), h)


O_AT, B_AT = (1030, 1120), (1330, 1120)


def c04_give_back(s):
    """Omar stops him and holds the book out to him"""
    t = s.u
    with Frame(s) as f:
        m = ppm(s, 1120); k = ramp(t, .1, .5); bx, by = 1118 + 22 * k, 955 - 30 * k
        f.on("OMAR", "talk", O_AT, 1, over=hands(s, "OMAR", O_AT, dict(emo="sad", look=(.8, -.05), arms_front=True), d=1, r=(bx + .10 * m, by + .10 * m), l=(bx - .13 * m, by + .04 * m)), after=lambda c, r: (q.book(c, bx, by, m, "flat", .08), M._hands(c, dict(who="OMAR", r=r))))
        f.on("BEN", "idle", B_AT, -1, over=dict(emo="surprise" if t < 1.6 else "sad", mouth=0., look=(-.6, .5 if t < 1.6 else .9)))
    if s.u < .19:
        under_page(s, "OMAR")


def c04_heavy(s):
    """638 noes: the arms go down with it"""
    t = s.u
    with Frame(s) as f:
        d_ = ramp(t, .30, .48); b = bell(t, .48, .75); m = ppm(s, 1120); X = B_AT[0] - 78; Y = 925 + 52 * d_ - 14 * b
        f.on("OMAR", "idle", O_AT, 1, over=dict(emo="sad", mouth=0., look=(.8, .3)))
        f.on("BEN", "idle", B_AT, -1, over=hands(s, "BEN", B_AT, dict(emo="surprise" if t < .9 else "sad", mouth=.3 if .35 < t < .8 else 0., look=(-.5, .9), arms_front=True, lean=-.05 - .10 * d_ + .03 * b), d=-1, l=(X - .10 * m, Y + .10 * m), r=(X + .115 * m, Y + .07 * m)),
             after=lambda c, r: (q.book(c, X, Y, m, "flat", -.10 * d_), M._hands(c, dict(who="BEN", r=r))))


def c04_mouths(s):
    """the lines come alive: a small mouth beside every NO"""
    with Frame(s) as f:
        f.page(q.rows_before(638, 9) + [(638, "Rosie (milk)", "NO")], mouths=ramp(s.u, .3, 1.0))


PAN["c04_mouths"] = (0, 330, 1.0, "ease")
BIN = (1330, 1150)


def c04_drop(s):
    """he lets go; then he does not know where to put his hands"""
    t = s.u
    with Frame(s, people=None) as f:
        d0 = w(f, "drop", .3) + .40; v = max(0., t - d0); m = ppm(s, 1150); away = d0 + .95; at = (1130, 1150)
        bx, by = BIN[0] - .03 * m, BIN[1] - 1.02 * m; Y = by + min(.19 * m, .5 * 9.8 * m * v * v)      # it falls as things fall
        s.put(1150.5, lambda c: q.book(c, bx + .05 * m * min(1., v / .20), Y, m, "flat", .12 + .63 * min(1., v / .20)))
        hop = 7 * math.exp(-9 * max(0., v - .20)) * math.sin(40 * max(0., v - .20))
        s.put(1151, lambda c: q.street_bin(c, BIN[0], BIN[1] - max(0., hop), m))
        if t < away:
            g = ramp(t, d0 + .25, d0 + .75)
            o = hands(s, "BEN", at, dict(emo="sad", mouth=0., look=(.7, .8), arms_front=True), d=1, r=(bx - .02 * m - 30 * g, by + .17 * m + 40 * g), l=(bx - .13 * m - 30 * g, by + .06 * m + 60 * g))
            f.on("BEN", "idle", at, 1, over=o)
            if t < d0:
                s.put(1152, lambda c: M._hands(c, dict(who="BEN", r=s.rigs["BEN"])))
        else:
            f.walk("BEN", at, (300, 1150), t0=away, over=dict(emo="sad", look=(-.3, .8)))


CUTS.append(("c04_o1", [cut("corridor:day", "c04_give_back", (1185, 860, 2.2), "medium", True)]))
CUTS.append(("c04_n8", [cut("corridor:day", "c04_heavy", (1235, 880, 2.6), "medium"), cut("page:day", "c04_mouths", (1230, 520, 1.15), "close"), cut("town:dusk", "c04_drop", (1210, 850, 1.7), "full")], [("but", .22, .1), ("drop", .73, -.3)]))


def c04_sleeve(s):
    """rain on the bin. A small hand in a sleeve that is much too long takes the book out"""
    t = s.u
    with Frame(s, people=None) as f:
        x, y = BIN; m = ppm(s, y); a = ramp(t, .15, .85); up = ramp(t, 1.25, 4.1)
        bx, by = x + .02 * m, y - .83 * m
        K_ = (bx + 330 * up, by - 300 * up)                     # the book
        hx, hy = (bx + .10 * m + 420 * (1 - a) + 330 * up, by - .12 * m - 190 * (1 - a) - 300 * up)

        def go(c):
            q.street_bin(c, x, y, m)
        s.put(1151, go)

        def book_(c):
            c.save()
            if up < .55:                                        # the lower part is still behind the rim
                c.rectangle(0, 0, 2400, y - .75 * m); c.clip()
            q.book(c, *K_, m, "wet", .75 - .5 * up); c.restore()
        s.put(1150.5, book_)

        def sleeve(c):
            sk, wd = "f0c39c", .165; A0 = (hx + .06 * m, hy - .01 * m)
            pts = q._curve(A0, (hx + .35 * m, hy + .06 * m), (hx + .70 * m, hy - .02 * m), (hx + 1.7 * m, hy - .55 * m))
            line(c, [(hx - .02 * m, hy), A0], INK, .115 * m); line(c, [(hx - .02 * m, hy), A0], sk, .095 * m)
            for i in range(4):
                p = [(hx - .02 * m, hy + (-.034 + .023 * i) * m), (hx - .085 * m, hy + (-.030 + .027 * i) * m)]; line(c, p, INK, .036 * m); line(c, p, sk, .022 * m)
            line(c, pts, INK, wd * m + 10); line(c, pts, cast.RAIN_YELLOW, wd * m); line(c, [(p[0] + 4, p[1] + .045 * m) for p in pts], "d79a1e", .035 * m)
            for k_ in (.10, .2, .3):                            # folds: the sleeve is much longer than the arm
                j = int(k_ * (len(pts) - 1)); X_, Y_ = pts[j]; line(c, [(X_ - .015 * m, Y_ - .07 * m), (X_ + .012 * m, Y_), (X_ - .008 * m, Y_ + .07 * m)], "b57c12", .010 * m)
            poly(c, [(hx + .0 * m, hy - .085 * m), (hx + .12 * m, hy - .095 * m), (hx + .13 * m, hy + .10 * m), (hx + .05 * m, hy + .165 * m), (hx - .02 * m, hy + .10 * m)], cast.RAIN_YELLOW, INK, .010 * m)
            for i in range(3):
                u = (t * 1.3 + i / 3) % 1; oval(c, hx + (.04 + .16 * i) * m, hy + (.13 + .5 * u * u) * m, .010 * m, .018 * m, "cfe6ff", None, 0, 1 - .6 * u)
        s.put(1152, sleeve)
        s.put(1340, lambda c: q._rain(c, t, .5))


CUTS.append(("c04_n9", [cut("town:night", "c04_sleeve", (1260, 880, 2.6), "medium")]))


def overlay(c, shot, u, t, camera):
    q.turns(c, shot, u, out=("c04_engine", "c04_asleep", "c04_kevin_eats", "c04_pillow", "c04_mouths"), into=("c04_run", "c04_one_light", "c04_cake", "c04_dark_hall", "c04_give_back"))
