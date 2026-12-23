"""Chapter 3: yes. Seconds are local to the shot; w(f, "word") = second in the shot at which a word is spoken, nothing is timed by frame numbers."""
import math

import sn_kit as q
from sn_kit import A, FX, K, M, OB, SL, Frame, cut, frame, ramp, bell, seat_frame

HB, PL, cast = q.HB, q.PL, q.cast
line, oval, poly = q.line, q.oval, K._poly
CUTS = []
AIR, NEW_TIME, PAN = set(), set(), {}
WAIVE = {"FEET_OFF_FLOOR": {"c03_doorbell"},                    # he runs in from outside the picture, past the edge of the kitchen's floor polygon
         "HEAD_EDGE": {"c03_first_tok"},                        # the camera goes back from her face and Ben comes into the picture
         "TEXT_OUT": {"c03_out_and_in"}}                        # the box turns and shrinks in the night air, the same drawing as everywhere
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


def under_page(s, who):
    """no speech bubble on the turning page: the bubble hangs on the rig of the speaker, so the rig is taken away while the page covers the picture"""
    s.rigs.pop(who, None); s.put(9999, lambda c: s.rigs.pop(who, None))


def shirt(n):
    """mint team shirt with its own number"""
    return dict(costume="jersey", top="3f9a78", pants="f4f2ee", shoes="3a3234", number=n)


# ------------------------------------------------------------------ b1, r1: the last piece of cake, the first tok
def fork(c, x, y, m, rot):
    """fork held at (x, y); rot 0 = points up"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(m, m)
    for lw, col in ((.026, "3f4a58"), (.013, "e9eef2")):
        line(c, [(0, .05), (0, -.15)], col, lw)
        line(c, [(-.022, -.215), (-.022, -.165), (0, -.145), (.022, -.165), (.022, -.215)], col, lw); line(c, [(0, -.215), (0, -.15)], col, lw)
    c.restore()


CAKE = (1664, 960)                                              # the plate stands between them on the table


def c03_last_piece(s):
    """two forks meet over it like swords: clink, push, push"""
    t = s.u; hit = .42; k = ramp(t, .12, hit); sh = (.5 * math.sin(26 * (t - hit)) * math.exp(-5 * (t - hit)) if t > hit else 0.) + .16 * math.sin(5 * t) * (t > hit)
    with Frame(s) as f:
        X, Y = CAKE[0] + 9 * sh, 868
        for who, seat, d, hand in (("BEN", "table_l", 1, "r"), ("ROSIE", "table_r", -1, "l")):
            g = (X - 11 - d * (22 + 26 * (1 - k)), Y + 14 * (1 - k)); lead = M.lead(d)[0]
            f.seat(who, seat, "sofa", d=d, turn=.75, over=hands(s, who, None, dict(emo="focused" if who == "ROSIE" else "confident", look=(.7 * d, .55), arms_front=True), seat, d, **{lead: g}),
                   after=lambda c, r, g=g, d=d, lead=lead: (fork(c, *r["hands"][lead][:2], px(r), d * (.80 - .25 * k) + .05 * sh), M._hands(c, dict(who=r["who"], r=r), lead)))
        s.put(1219, lambda c: q.cake(c, *CAKE, 250, piece=True))
        if t > hit:
            s.put(1220, lambda c: FX.impact_star(c, X - 11, Y - 34, t - hit, 24))


def c03_first_tok(s):
    """close: mouth yes, head dips, eyes look down. The camera goes back: her right hand gives the plate away, her left hand holds it"""
    t = s.u
    with Frame(s) as f:
        yes, why = w(f, "yes"), w(f, "why", 2.2)
        k = q._press(t, yes + .75, why + .75); lost = ramp(t, why + .45, why + .70)
        x = CAKE[0] + 6 - 40 * k; y = CAKE[1]
        give, keep = (x + 40, y - 6), (x + 34 + 40 * lost, y - 26 - 34 * lost)
        look = {} if t < yes + 1.15 else dict(look=(-.7, 1.), emo="surprise" if t > why - .1 else "neutral")
        f.seat("ROSIE", "table_r", "sofa", d=-1, turn=.35, yes=yes if t < yes + 1.15 else None, over=hands(s, "ROSIE", None, dict(look, arms_front=True), "table_r", -1, r=give, l=keep))
        rb = min(1., max(0., (t - why) / .5))
        f.seat("BEN", "table_l", "sofa", d=1, turn=.7, over=dict(emo="surprise" if t < why + .6 else "happy", look=(.6, .5)))
        s.put(1219, lambda c: q.cake(c, x, y, 250, piece=True))

        def on_top(c):                                          # both of her arms lie on the table, the hands on the plate
            for h in ("l", "r"):
                M.redraw_arm(c, "ROSIE", s.rigs["ROSIE"], h)
        s.put(1221, on_top)
    if s.u > s.length - .19:
        under_page(s, "ROSIE")


CUTS.append(("c03_b1", [cut("kitchen:night", "c03_last_piece", (1653, 838, 3.0), "medium", True)]))
CUTS.append(("c03_r1", [cut("kitchen:night", "c03_first_tok", (1850, 832, 4.7), "close", True)]))


def move(camera, shot, u):
    if shot.action == "c03_first_tok":                          # back from the face to the two hands
        yes = shot.line["words"][0][0] - shot.start / 30
        k = ramp(u, yes + .85, yes + 1.75)
        camera = dict(camera, cx=camera["cx"] - 170 * k, cy=camera["cy"] + 32 * k, z=camera["z"] * (1 - .29 * k))
    return camera


# ------------------------------------------------------------------ n1: the bus that skips the stops
def c03_driver_tok(s):
    t = s.u
    with Frame(s, speed=0) as f:
        yes = w(f, "stops", 2.4) - .1; go = yes + .55
        dist = 330 * max(0., t - go) + 1500 * max(0., t - go) ** 2
        jolt = ramp(t, go, go + .25)
        f.options.update(speed=(dist + 60 * t) / max(t, .001), pedal=ramp(t, yes + .30, go + .1))
        f.driver(yes=yes, face_yaw=-.55 if t < yes + .25 else -.55 + 1.35 * ramp(t, yes + .25, yes + .5), look=(-.5, 0.) if t < yes + .3 else (.4, 1.))
        ask = t < yes - .1
        f.on("BEN", "talk", (1560, 1009), 1, over=lambda p: dict(emo="smile" if ask else "surprise", mouth=p.get("mouth", 0) if ask else .25, lean=-.16 * jolt, look=(.6, -.1 if ask else .5)))


def bus_stop(c, x, y, m):
    line(c, [(x, y), (x, y - 2.45 * m)], INK, .085 * m); line(c, [(x, y), (x, y - 2.45 * m)], "9aa3ad", .05 * m)
    oval(c, x, y - 2.55 * m, .27 * m, .27 * m, "f2c230", INK, .02 * m); q.text(c, x, y - 2.55 * m, "BUS", .19 * m, "2b3048")
    q._box(c, x - .15 * m, y - 1.95 * m, .30 * m, .42 * m, "fffdf4", .02 * m, .015 * m)
    for i in range(3):
        line(c, [(x - .10 * m, y - (1.86 - .10 * i) * m), (x + .10 * m, y - (1.86 - .10 * i) * m)], "8a90a0", .02 * m)


def c03_vanes(s):
    """the bus shoots past the stop: three arms stay out, three people turn like weather vanes"""
    t = s.u; T0, V = .30, 5000
    bx = -1300 + V * (t - T0); m = 240
    with Frame(s, people=None) as f:
        s.put(1000, lambda c: bus_stop(c, 1500, 1000, s.scale(1000) * K.PPM))
        for i, (who, x) in enumerate(((cast.TOWN[0], 930), (cast.TOWN[4], 1120), (cast.TOWN[2], 1310))):
            y = 1015 + 12 * (i % 2); hit = T0 + (x + 1300 - 1300) / V                        # when the front of the bus is beside him
            u = t - hit - .05; k = ramp(u, 0, .5); sw = math.sin(9 * u) * math.exp(-2.2 * u) if u > 0 else 0.
            yaw = -1.1 + 2.3 * k + .5 * sw; d = -1 if yaw < 0 else 1
            f.on(who, "idle", (x, y), d, over=dict(motion_yaw=yaw, face_yaw=yaw, emo="neutral" if u < 0 else "surprise", mouth=0. if u < 0 else .4, look=(.8 * d, 0.),
                 lean=.10 * bell(u, 0, .5), reach={"r": (.13 + .25 * math.sin(yaw) if d > 0 else .14, -.68 if d > 0 else -.36), "l": (-.13 + .25 * math.sin(yaw) if d < 0 else -.14, -.68 if d < 0 else -.36)}, elbows={}))
        # Before the gym. The wind from the bus makes Pike steady the stack.
        f.on("PIKE", "hold_box", (1745, 1050), -1, turn=.45,
             over=dict(emo="happy", mouth=.72, lean=-.05 * bell(t, .85, 1.5),
                       arms_front=True, elbows={}, reach={"l": (-.32, -.45), "r": (-.12, -.45)}),
             after=lambda c, r: (q.whistle(c, r), q.carry_boxes(c, r, 7)))
        if -1700 < bx < 4200:
            s.put(1190, lambda c: OB.bus(c, bx, 1235, m, d=1, wheel_angle=OB.roll("bus", bx, m)))


def c03_nurses(s):
    """school gate: Ben hops away, eleven nurses come round the bus and look about"""
    t = s.u
    with Frame(s) as f:
        m = s.scale(1010) * K.PPM
        s.put(1010, lambda c: OB.bus(c, 560, 1010, 235, d=1, wheel_angle=0., door_open=1))
        for i, who in enumerate(cast.NURSES):
            row = (i * 2) % 3; y = 1082 + 48 * row; x1 = 1660 - 112 * i; t0 = -3.1 + .28 * i
            f.walk(who, (x1 - 620, y), (x1, y), t0=t0, stand="look_around", over=dict(emo="surprise" if i % 2 else "neutral"))
        f.walk("BEN", (1500, 1235), (2300, 1235), t0=-.7, over=dict(emo="happy", mouth=.3))


CUTS.append(("c03_n1", [cut("bus:day", "c03_driver_tok", (1790, 700, 1.75), "medium"), cut("town:day", "c03_vanes", (1220, 800, 1.22), "wide"),
                        cut("school_front:day", "c03_nurses", (1190, 810, 1.0), "wide")], [("you're at", .43), ("so are", .69)]))


# ------------------------------------------------------------------ n2: Mister Pike does the push-ups
MAT = (1200, 998)
KIDS = [(cast.CLASS[0], (850, 868), 1), (cast.CLASS[3], (975, 846), 1), (cast.CLASS[5], (1183, 838), 1), (cast.CLASS[6], (1530, 872), -1)]


def pike_whistle(c, r):
    q.whistle(c, r)


def c03_pike_orders(s):
    """he towers over Ben, his finger says: push-ups! Ben asks something else"""
    t = s.u
    with Frame(s) as f:
        ask = w(f, "ask", 1.2)
        for i, (who, at, d) in enumerate(KIDS):
            f.on(who, "idle", at, d, t=t + i, over=dict(emo="sad" if t < ask + 1 else "surprise", look=(.5 * d, .2)))
        up = .04 * math.sin(9 * t) * (t < ask)
        at = (1370, 1012)
        f.on("PIKE", "point", at, -1, after=pike_whistle, over=dict(emo="angry" if t < ask + .5 else "neutral", mouth=.7 * abs(math.sin(8 * t)) if t < ask - .1 else 0., look=(-.6, .5), face_yaw=-.8, lean=-.07,
             reach={"l": (-.31, -.34 + up), "r": (.15, -.42)}, elbows={}))
        talk = t > ask - .1
        f.on("BEN", "talk" if talk else "idle", (1085, 1020), 1, over=dict(emo="smile" if talk else "sad", look=(.6, -.6), face_yaw=.6, **({} if talk else {"mouth": 0.})))


def c03_pike_tok(s):
    """close: the moustache is more surprised than he is"""
    with Frame(s) as f:
        yes = w(f, "yes", 1.4)
        f.on(KIDS[3][0], "idle", KIDS[3][1], -1)               # the others stand outside this picture
        f.on("PIKE", "idle", (1370, 1012), -1, after=pike_whistle, turn=.5, yes=yes, over=dict(emo="angry" if s.u < yes - .5 else "neutral", look=(-.5, .5)))


def juice(c, r, hand="r"):
    m = px(r); x, y = r["hands"][hand][:2]
    line(c, [(x + .01 * m, y - .08 * m), (x + .04 * m, y - .20 * m)], INK, .022 * m); line(c, [(x + .01 * m, y - .08 * m), (x + .04 * m, y - .20 * m)], "ffffff", .012 * m)
    q._box(c, x - .045 * m, y - .10 * m, .09 * m, .14 * m, "f7a53b", .008 * m, .009 * m); oval(c, x, y - .035 * m, .024 * m, .024 * m, "fff2c8"); M._hands(c, dict(who=r["who"], r=r), hand)


def c03_pike_pumps(s):
    """he pumps, the class counts, Ben has a juice"""
    t = s.u
    with Frame(s) as f:
        f.pushups("mat", "PIKE", d=1, rate=1.35)
        for i, (who, at, d) in enumerate(KIDS):
            up = abs(math.sin(math.pi * 1.35 * t + .25 * i)); a = M.lead(d)[0]
            f.on(who, "idle", at, d, t=t + i, over=dict(emo="happy" if i % 2 else "surprise", mouth=.5 * up, look=(.5 * d, .7), reach={a: (d * .20, -.62 - .10 * up), M.lead(d)[1]: (-d * .12, -.37)}, elbows={}))
        f.on("BEN", "sit_floor", (1475, 1010), -1, over=lambda p: dict(emo="happy", mouth=0., look=(-.7, .1), face_yaw=-.7, reach={**p.get("reach", {}), "l": (-.17, -.36)}, elbows={}), after=lambda c, r: juice(c, r, "l"))


CUTS.append(("c03_n2", [cut("sports_hall:day", "c03_pike_orders", (1230, 800, 2.35), "medium"), cut("sports_hall:day", "c03_pike_tok", (1425, 690, 4.5), "close"),
                        cut("sports_hall:day", "c03_pike_pumps", (1230, 865, 1.95), "full")], [("for once", .47), ("he looks", .82, -.25)]))


# ------------------------------------------------------------------ n3: it has to be a question
BOY = cast.TEAM[2]



def ball_in(c, r, hand, dx=0., dy=.02, rot=0.):
    m = px(r); x, y = r["hands"][hand][:2]
    q.ball(c, x + dx * m, y + dy * m + .11 * m, m, rot); M._hands(c, dict(who=r["who"], r=r), hand)


def c03_order(s):
    """test one: Ben points, "!". The boy yawns and walks on"""
    t = s.u
    with Frame(s) as f:
        o = w(f, "orders", 2.06); say = o - .45; go = o + .35
        a = f.walk("BEN", (520, 1004), (960, 1004), t0=-.35, stand="idle", over=dict(emo="focused")) if t < say else None
        if t >= say:
            f.on("BEN", "point", (960, 1004), 1, over=dict(emo="shout" if t < say + .5 else "neutral" if t < go + .3 else "surprise", mouth=.7 * abs(math.sin(11 * (t - say))) if t < say + .5 else 0., look=(.8, 0.)))
        hold = lambda c, r: ball_in(c, r, "r", .02)
        if t < go:
            y = max(0., t - say - .35)
            f.on(BOY, "idle" if y <= 0 else "yawn", (1330, 1004), -1, outfit=shirt(3), t=t if y <= 0 else .35 + y * 1.1, after=hold,
                 over=lambda p: dict(emo="neutral", reach={**p.get("reach", {}), "r": (.16, -.40)}) if y <= 0 else dict(reach={**p.get("reach", {}), "r": (.16, -.40)}, **(dict(mouth=.95, blink=1.) if .15 < y < .75 else {})))
        else:
            f.walk(BOY, (1330, 1004), (2300, 1004), t0=go, outfit=shirt(3), stand="idle", after=lambda c, r: ball_in(c, r, "l", .02), over=lambda p: dict(emo="neutral", blink=.5, reach={**p.get("reach", {}), "l": (.15, -.50)}))
        f.ask("!", t0=say, r=64)


def c03_question(s):
    """test two: "?", tok. His arms bring the ball to Ben"""
    t = s.u
    with Frame(s) as f:
        yes = w(f, "yes", 1.2); g = ramp(t, yes + .12, yes + .60); H = s.scale(1004)
        x0, x1 = 1010, 1290
        bx, by = 1236 - 80 * g, 772 - 8 * g                    # middle of the ball
        rr = .11 * H * K.PPM
        f.on(BOY, "idle", (x1, 1004), -1, outfit=shirt(3), yes=yes if t < yes + 1.1 else None, turn=.8, over=hands(s, BOY, (x1, 1004), dict(emo="neutral", arms_front=True), d=-1, l=(bx + .5 * rr, by + .80 * rr), r=(bx + .92 * rr, by - .1 * rr)))
        k = ramp(t, yes + .25, yes + .65)
        f.on("BEN", "talk" if t < yes - .1 else "idle", (x0, 1004), 1, over=(lambda p: dict(emo="smile", look=(.7, 0.))) if t < yes + .2 else
             hands(s, "BEN", (x0, 1004), dict(emo="happy", arms_front=True, look=(.7, .3)), d=1, r=(bx - .95 * rr - 40 * (1 - k), by + .1 * rr + 60 * (1 - k)), l=(bx - .55 * rr - 40 * (1 - k), by + .85 * rr + 50 * (1 - k))))
        s.put(1004.5, lambda c: (q.ball(c, bx, by + rr, H * K.PPM, -.8 * g), [M._hands(c, dict(who=n, r=s.rigs[n]), h) for n in (BOY, "BEN") if n == BOY or k > .6 for h in "lr"]))
        if .15 < t < yes + .15:                                 # between the two heads, over them
            s.put(1345, lambda c: q.ask(c, 1142, 512, "?", 54, t - .15, (1050, 560)))


def c03_hands_disagree(s):
    q.insert_tug(s, "ball", BOY, t0=.15, t1=max(1.5, s.length - .35))


CUTS.append(("c03_n3", [cut("field:day", "c03_order", (1190, 820, 1.55), "medium"), cut("field:day", "c03_question", (1150, 700, 2.05), "medium"),
                        cut("field:day", "c03_hands_disagree", (1200, 810, 1.15), "close")], [("but ask", .44), ("and then", .72)]))


# ------------------------------------------------------------------ b2, p1, n4: a pizza every day
DOOR = (1330, 1000)


def c03_pizza_idea(s):
    """Omar shakes his head behind Ben during the question."""
    t = s.u
    with Frame(s) as f:
        f.on("PIZZA", "hold_box", (1085, 1000), 1, turn=.5,
             over=dict(emo="happy", look=(.7, .1)), after=q.carry_boxes)
        f.on("BEN", "talk", DOOR, -1, over=dict(emo="happy", look=(-.8, -.15)))
        f.on("OMAR", "idle", (1495, 1000), -1, over=dict(emo="sad", look=(-.7, .1),
             face_yaw=-.6 + .45 * math.sin(t * 14) * bell(t, .8, 2.35)))


def c03_pizza_tok(s):
    """One hand salutes while the other keeps the pizza level."""
    t = s.u
    with Frame(s) as f:
        yes = w(f, "yes", 0.)
        sal = ramp(t, yes + 1.0, yes + 1.18)

        def salute(p):
            a = p["reach"]["l"]
            return dict(emo="happy", look=(.7, .1), arms_front=True, elbows={},
                        reach={"r": p["reach"]["r"],
                               "l": (a[0] * (1 - sal) - .17 * sal - .16 * bell(t, yes + 1.0, yes + 1.18),
                                     a[1] * (1 - sal) - .93 * sal)})

        def box(c, r):
            m = px(r)
            x, y = r["hands"]["r"][:2]
            PL.pizza(c, x - .07 * m, y + .02 * m, 1, .062 * m, False)
            M._hands(c, dict(who="PIZZA", r=r))

        f.on("PIZZA", "hold_box", (1085, 1000), 1, yes=yes if t < yes + .95 else None,
             turn=.5, over=salute, after=box)


def c03_one_box(s):
    """Ben taps the first lid. Leave the label clear below his fingertip."""
    with Frame(s, boxes=0):
        def tap(c):
            PL.pizza(c, *TOWER[:2], 1, TOWER[2], False)
            t = s.u
            x = 1700 - 145 * (1 - ramp(t, .02, .43))
            y = 905 + 31 * (bell(t, .24, .62) + bell(t, .65, 1.03))
            c.save(); c.translate(x, y); c.rotate(2.62)           # the kit's pointing hand, coming down from the left
            line(c, [(29, 71), (106, 260)], "173a72", 35.2)     # the sleeve goes on out of the picture
            q.pointing_hand(c, 0, 0, .2, sleeve="255bbb", skin=K.spec("BEN")["skin"])
            line(c, [(29, 71), (106, 260)], "255bbb", 32); c.restore()
        s.put(1222, tap)


PAN["c03_one_box"] = (0, 12, 1.18)
CUTS.append(("c03_b2", [cut("home_front:day", "c03_pizza_idea", (1290, 830, 2.1), "medium", True)]))
CUTS.append(("c03_p1", [cut("home_front:day", "c03_pizza_tok", (1130, 745, 3.6), "close", True)]))
CUTS.append(("c03_n4", [cut("kitchen:day", "c03_one_box", (1722, 912, 6.2), "medium")]))


# ------------------------------------------------------------------ n5: captain and president
LIFT = (1200, 860)
AROUND = [(0, 850, 900, 1), (3, 1020, 790, 1), (4, 1385, 868, -1), (5, 1650, 905, -1), (6, 1000, 900, 1), (7, 1530, 812, -1), (8, 775, 775, 1), (9, 1315, 797, -1), (10, 670, 890, 1)]


def c03_carried(s):
    """hoch! Two carry him, nine cheer, and all eleven look at each other: why are we doing this?"""
    t = s.u
    with Frame(s) as f:
        f.data["captain"] = False
        ph = math.pi * 1.7 * t; b = abs(math.sin(ph)); sc = s.scale(LIFT[1])
        for i, x, y, d in AROUND:
            u = abs(math.sin(ph - .2 * i)); side = d if (int(t * 1.6 + .37 * i) % 2) else -d
            f.on(cast.TEAM[i], "clap" if i in (0, 4, 8) else "cheer", (x, y), d, outfit=shirt(i + 1), t=t + .13 * i, over=dict(emo="surprise" if i % 3 else "neutral", mouth=.25 * u, face_yaw=.75 * side, look=(.8 * side, 0.)))
        top = LIFT[1] - .70 * K.height(cast.TEAM[1], sc) - 16 * b
        for i, dx, d in ((1, -62, 1), (2, 62, -1)):
            who = cast.TEAM[i]
            f.on(who, "idle", (LIFT[0] + dx, LIFT[1]), d, outfit=shirt(i + 1), over=hands(s, who, (LIFT[0] + dx, LIFT[1]), dict(emo="surprise", face_yaw=.9 * d, look=(.9 * d, .1 if int(t * 2) % 2 else -.5), arms_front=True), d=d,
                 **{M.lead(d)[0]: (LIFT[0] - d * 26, top + 48), M.lead(d)[1]: (LIFT[0] - d * 52, top + 34)}))

        def ben(c):
            s.rigs["BEN"] = M.draw(c, "sofa", "BEN", t=t, d=1, scale=sc, seat=(LIFT[0], top), over=dict(emo="laugh", mouth=.8, no_shadow=True, reach={"l": (-.24, -.98 - .05 * b), "r": (.24, -.98 - .05 * b)}, elbows={}, face_yaw=.2, _mq_air=True))
            for i, d in ((1, 1), (2, -1)):
                M._hands(c, dict(who=cast.TEAM[i], r=s.rigs[cast.TEAM[i]]))
        s.put(LIFT[1] + 1, ben)


AIR.add("c03_carried")


def band_on(c, r, k):
    """captain's band on the near arm: k 0 = shoulder, 1 = wrist"""
    m = px(r); sh, el, wr, *_ = max(r["arms"], key=lambda a: a[3]); u = k * 2
    a, b, v = (sh, el, u) if u < 1 else (el, wr, u - 1)
    x, y = a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v
    c.save(); c.translate(x, y); c.rotate(math.atan2(b[1] - a[1], b[0] - a[0]) - math.pi / 2)
    q._box(c, -.068 * m, -.038 * m, .136 * m, .076 * m, "fffdf4", .012 * m, .009 * m); q.text(c, 0, 0, "C", .066 * m, "c23b3b"); c.restore()


def c03_band(s):
    """it is much too big: it slides down to his wrist, he pushes it up, it slides down"""
    t = s.u
    with Frame(s) as f:
        f.data["captain"] = False
        k = .20 + .62 * ramp(t, .25, .55) - .55 * ramp(t, .85, 1.1) + .60 * ramp(t, 1.25, 1.6)
        push = ramp(t, .65, .85) * (1 - ramp(t, 1.12, 1.3))
        f.on(cast.TEAM[1], "clap", (1130, 985), -1, outfit=shirt(2), over=dict(emo="neutral", mouth=0.))
        f.on("BEN", "idle", (930, 1004), 1, turn=.35, over=lambda p: dict(emo="confident" if t < .5 else "surprise" if t < 1.2 else "happy", look=(-.4 if t > .4 else .3, .8 if t > .4 else 0.),
             arms_front=True, elbows={}, reach={"r": (.15, -.40), "l": (-.14 + (.24 - .10 * ramp(t, .85, 1.1)) * push, -.37 - (.13 + .10 * ramp(t, .85, 1.1)) * push)}), after=lambda c, r: (band_on(c, r, k), M.redraw_arm(c, "BEN", r, "l") if push > .3 else None))


def pawn(c, x, y, m, flip=0., col="fff6dc"):
    """chess pawn, foot at (x, y); flip 1 = on its head"""
    c.save(); c.translate(x, y - .05 * m); c.rotate(math.pi * flip); c.scale(m, m); c.translate(0, .05)
    poly(c, [(-.026, 0), (.026, 0), (.012, -.058), (-.012, -.058)], col, INK, .006); oval(c, 0, -.004, .031, .010, col, INK, .006); oval(c, 0, -.074, .021, .021, col, INK, .006); c.restore()


def c03_president(s):
    """president of three: he puts a pawn on its head, the other two clap with stiff hands"""
    t = s.u
    with Frame(s) as f:
        put = 1.35; three = w(f, "three", 2.2); k = ramp(t, .35, put); T = (1262, 1010); S0 = (1330, 905)
        X, Y = S0[0] + (T[0] - S0[0]) * k, S0[1] + (T[1] - S0[1]) * k - 34 * bell(t, .35, put)
        clap = t > three - .15
        for who, seat, d in (("CHESS1", "left", 1), ("CHESS2", "right", -1)):
            c_ = abs(math.sin(math.pi * 1.6 * t)); a, b = M.lead(d)
            f.seat(who, seat, "table", eat=False, over=(lambda p, d=d, c_=c_, a=a, b=b: dict(emo="neutral", look=(.8 * d, .1), mouth=0., arms_front=True, elbows={}, reach={a: (d * (.27 + .05 * c_), -.60), b: (d * (.27 - .05 * c_), -.585)})) if clap else dict(emo="surprise", look=(.8 * d, .7), mouth=0.))
        gone = ramp(t, put + .1, put + .5)
        ho = hands(s, "BEN", None, dict(emo="confident" if t < put else "happy", look=(.3, .9) if t < put + .2 else (0., 0.), arms_front=True), "president", 1, r=(X + 8, Y - 42) if gone < 1 else None)
        f.seat("BEN", "president", "sofa", turn=.15, over=ho if t < put + .3 else dict(emo="happy", mouth=.4 if clap else 0.), after=lambda c, r: q.sash(c, r))
        m = SL.ppm(s.stage, 1027) * 1.55
        s.put(1300, lambda c: pawn(c, X, Y, m, 1.))
        s.put(1299, lambda c: (poly(c, [(1048, 1012), (1166, 1012), (1176, 1046), (1038, 1046)], "fff6df", INK, 3), q.text(c, 1107, 1030, "PRESIDENT", 21, "7a2f2a", w=108)))
        if t < put + .1:
            s.put(1301, lambda c: M.redraw_arm(c, "BEN", s.rigs["BEN"], "r"))


CUTS.append(("c03_n5", [cut("field:day", "c03_carried", (1190, 650, 1.48), "full"), cut("field:day", "c03_band", (1010, 718, 2.8), "close"),
                        cut("chess:day", "c03_president", (1200, 850, 2.0), "wide")], [("the football", .29, -.3), ("you're also", .47)]))


# ------------------------------------------------------------------ n6: cinema, zoo, Kevin
def c03_cinema(s):
    import sn_extra as E
    t = s.u
    with Frame(s) as f:
        g = .5 + .5 * math.sin(2 * math.pi * .7 * t)
        f.seat("BEN", "ben", "sofa", wear=E.BACK, over=dict(face_roll=.05 * math.sin(2 * t)))
        f.seat("OMAR", "omar", "sofa", wear=E.BACK, over=dict(E.SNACK, face_roll=-.06 * g), hold=("popcorn", "r"))
        k = SL.seat(s.stage, "kevin")
        s.put(k["floor"], lambda c: PL.kevin(c, k["x"], k["y"], k["ppm"] * .96, t, "look" if t > .9 else "idle", -1))


def lead_line(c, a, b, sag=.0):
    pts = q._curve(a, (a[0] * .7 + b[0] * .3, a[1] + sag), (a[0] * .3 + b[0] * .7, b[1] + sag), b)
    line(c, pts, INK, 9); line(c, pts, "55b872", 5)


def hanky(c, x, y, m, t):
    """white cloth, it drips"""
    sw = .05 * math.sin(9 * t)
    poly(c, [(x - .02 * m, y - .02 * m), (x + (.07 + sw) * m, y + .03 * m), (x + (.10 + 1.6 * sw) * m, y + .19 * m), (x + (.01 + 1.8 * sw) * m, y + .15 * m), (x + (-.08 + 1.4 * sw) * m, y + .20 * m), (x - .06 * m, y + .06 * m)], "ffffff", "6b7c93", .010 * m)
    for i in range(3):
        u = (t * 1.6 + i / 3) % 1; oval(c, x + (-.05 + .06 * i) * m, y + (.20 + .35 * u * u) * m, .011 * m, .018 * m, "a9dcf2", "4f86a8", 1.5, 1 - .6 * u)


def c03_lend(s):
    """tok: the keeper's hand gives the lead away; then a wet hanky waves"""
    t = s.u
    with Frame(s) as f:
        zoo = w(f, "lends", .4); g = ramp(t, zoo + .12, zoo + .50); wave = ramp(t, zoo + .75, zoo + 1.)
        XB, XK, Y = 1120, 1500, 1146; hx, hy = 1390 - 135 * g, 965 - 10 * g
        cry = t > zoo + .75
        f.on("BEN", "idle", (XB, Y), 1, over=hands(s, "BEN", (XB, Y), dict(emo="happy" if t > zoo + .3 else "smile", look=(.6, .4), arms_front=True), d=1, r=(max(XB + 60, hx - 6) if g > .5 else XB + 118, hy + 2)))
        up = lambda p: dict(emo="cry", look=(-.7, .5), mouth=.25, elbows={}, reach={"r": (.14, -.37), "l": tuple(u + (v - u) * wave for u, v in zip((-.18, -.45), (-.27 - .05 * math.sin(9 * t), -.86)))})
        o = up if cry else hands(s, "KEEPER", (XK, 1130), dict(emo="neutral", look=(-.7, .5), mouth=0., arms_front=True), d=-1, l=(hx + 6, hy) if g < 1 else (XK - 80, 960))
        f.on("KEEPER", "idle", (XK, 1130), -1, yes=zoo - .02 if t < zoo + .75 else None, turn=.6, over=o, after=lambda c, r: (hanky(c, *r["hands"]["l"][:2], px(r), t), M._hands(c, dict(who="KEEPER", r=r), "l")) if wave > .3 else None)
        f.kevin((1318, 1172), "look" if t > zoo + .4 else "idle", -1)
        kx, ky = 1318, 1172 - .245 * s.scale(1172) * K.PPM

        def rope(c):
            oval(c, kx, ky, 26, 8, "3f9a58", INK, 3); who = "BEN" if g > .5 else "KEEPER"; h = s.rigs[who]["hands"]["r" if who == "BEN" else "l"]
            lead_line(c, h[:2], (kx - 4, ky), 60); M._hands(c, dict(who=who, r=s.rigs[who]), "r" if who == "BEN" else "l")
        s.put(1173, rope)


def c03_kevin_omar(s):
    """they look at each other from the side; both tilt their heads the same way"""
    t = s.u
    with Frame(s) as f:
        k = ramp(t, .45, .75); k2 = ramp(t, .75, 1.05)
        f.on("OMAR", "sit_floor", (1010, 1150), 1, turn=.75, over=dict(emo="neutral" if t < 1.05 else "smile", look=(.9, .15), face_roll=.34 * k2))
        x, y = 1255, 1165; h = .68 * s.scale(y) * K.PPM

        def kev(c):
            PL.kevin(c, x, y, h, 0. if t < .45 else .0, "idle", -1) if k <= 0 else tilt(c)

        def tilt(c):                                            # the head only: the body of "idle", the head of "look" turned by k
            PL.kevin(c, x, y, h, -math.pi / 8 + math.pi / 4 * k * .5, "look", -1)
        s.put(y, kev)


CUTS.append(("c03_n6", [cut("cinema:night", "c03_cinema", (1240, 620, 1.12), "wide"), cut("zoo:day", "c03_lend", (1310, 875, 1.8), "full"),
                        cut("zoo:day", "c03_kevin_omar", (1135, 1000, 3.1), "close")], [("the zoo", .40), ("omar", .73)]))


# ------------------------------------------------------------------ n7, o1: the deal on the rock
def sitter(s, who, x, side, base, after=None, bands=0, move="sit", d_=None):
    """Thing: somebody on the fishing crate with free hands. x = metres (the camera looks out to sea: + is left), side = where he looks"""
    d_ = HB.ROCK_D + .1 if d_ is None else d_

    def go(c, fr):
        X, Y = fr.lens.pt(x, 0, d_); m = fr.lens.m(d_); sc = m / K.PPM
        oval(c, X, Y + .02 * m, .42 * m, .05 * m, "2a2036", None, 0, .22); HB.crate(c, X, Y, m, fr.tod)

        def body(c):
            r = M.draw(c, move, who, t=fr.t, d=side, scale=sc, seat=(X, Y - .30 * m), over=lambda p: {"no_shadow": True, **s._face(who, base)(p)})
            r["d"] = side
            if bands:
                HB.armbands(c, r, m, bands); q.whistle(c, r)
            if after:
                after(c, r)
            return r
        r = HB.graded(c, fr.tod, body); mq = K._mq()
        if mq is not None and hasattr(mq, "seat"):
            mq.seat(c, X - .2 * m, X + .2 * m, Y - .30 * m)
        return r
    return HB.Thing(d_, go, who=who, on_rock=True)


def kevin_rock(s, x, d_, pose="idle", side=1, h=.59, t=None, after=None):
    def go(c, fr):
        X, Y = fr.lens.pt(x, 0, d_); m = fr.lens.m(d_)
        HB.graded(c, fr.tod, lambda c: (PL.kevin(c, X, Y, h * m, fr.t if t is None else t, pose, side), None)[1])
        if after:
            after(c, X, Y, m)
    return HB.Thing(d_, go, on_rock=True)


def finger(c, r, hand):
    """one finger up: no questions"""
    m = px(r); x, y = r["hands"][hand][:2]; sk = K.spec(r["who"])["skin"]
    line(c, [(x, y), (x, y - .125 * m)], "4a2c20", .052 * m); line(c, [(x, y), (x, y - .125 * m)], sk, .034 * m); M._hands(c, dict(who=r["who"], r=r), hand)


def c03_deal(s):
    """Ben breathes in to ask for a crisp. A finger goes up: no questions. Kevin eats the crisp"""
    t = s.u
    with Frame(s) as f:
        up = w(f, "ask", .5) + .45; k = ramp(t, up, up + .18); kev = up + 1.35; bite = ramp(t, kev, kev + .25)
        ask = ramp(t, .15, .5) * (1 - ramp(t, up + .25, up + .5))
        ben = lambda p: dict(emo="smile" if t < up + .2 else "sad" if t < kev + .3 else "surprise", mouth=.55 * ask, look=(.8, .1 if t < up else -.1 if t < kev else .6), lean=.03 + .10 * ask, elbows={}, reach={"r": (.20 + .14 * ask, -.44 - .10 * ask), "l": (.10, -.30)})
        omar = lambda p: dict(emo="confident" if t < up + .1 else "neutral", look=(-.8, 0.) if t < kev + .35 else (-.6, 1.), mouth=0., elbows={}, reach={"l": (-.245, -.40), "r": (.06 + .13 * k, -.34 - .50 * k)}, arms_front=False)
        f.things += [HB.bucket(), HB.gulls(), sitter(s, "BEN", 1.05, 1, ben), sitter(s, "OMAR", -1.0, -1, omar, bands=2, after=lambda c, r: (q.crisps(c, r, "l"), finger(c, r, "r") if k > .5 else None))]

        def crisp(c, X, Y, m):
            if kev - .05 < t < kev + .45:                       # one crisp, from the bag to the beak
                g = ramp(t, kev + .1, kev + .4); x0, y0 = X + .30 * m, Y - .62 * m; x1, y1 = X + .08 * m, Y - .42 * m
                oval(c, x0 + (x1 - x0) * g, y0 + (y1 - y0) * g, .035 * m, .024 * m, "f0b850", "8a5a20", 2)
            if t > kev + .45:
                for i in range(4):
                    u = min(1., (t - kev - .45) * 1.8 + .1 * i)
                    oval(c, X + (.06 + .05 * i - .07 + .05 * i * u) * m, Y - (.40 - .38 * u * u) * m, .010 * m, .008 * m, "e8a840", None, 0, 1 - .6 * u)
        f.things.append(kevin_rock(s, -.42, HB.ROCK_D + .55, "look" if t < kev or t > kev + .7 else "idle", 1, after=crisp))


def c03_shake(s):
    q.insert_shake(s, "shake")


def c03_mine(s):
    """no joke now: low sun on his face, the red pole behind him"""
    t = s.u
    with Frame(s) as f:
        yes = w(f, "yes", .7)
        omar = lambda p: dict(emo="neutral" if t < 2.0 else "smile", face_yaw=-.45, look=(-.45 if t < yes else 0., 0.), elbows={}, reach={"l": (-.20, -.36), "r": (-.06, -.33)}, brow=.2, blink=1. if 1.28 < t < 1.38 else 0.)
        f.things += [HB.gulls(), sitter(s, "OMAR", -1.0, -1, omar, bands=2)]
    if s.u > s.length - .19:
        under_page(s, "OMAR")


CUTS.append(("c03_n7", [cut("harbour:dusk+fish", "c03_deal", (1215, 820, 1.9), "medium"), cut("harbour:dusk+fish", "c03_shake", (1200, 675, .86), "close")], [("he made", .66)]))
CUTS.append(("c03_o1", [cut("harbour:dusk+fish", "c03_mine", (1395, 800, 3.9), "close", True)]))


# ------------------------------------------------------------------ n8, p2: every hour now
def cup(c, r, hand):
    m = px(r); x, y = r["hands"][hand][:2]
    c.new_path(); c.arc(x + .065 * m, y - .01 * m, .028 * m, 0, math.tau); K._rgb(c, INK); c.set_line_width(.026 * m); c.stroke_preserve(); K._rgb(c, "fff6e6"); c.set_line_width(.012 * m); c.stroke()
    q._box(c, x - .05 * m, y - .07 * m, .10 * m, .11 * m, "fff6e6", .014 * m, .009 * m); q._box(c, x - .05 * m, y - .03 * m, .10 * m, .025 * m, "e58b97", 0, 0); M._hands(c, dict(who=r["who"], r=r), hand)


TOWER = (1732, 950, 14.4)                                       # x, foot and box height of the tower on the kitchen table (sn_places)


def c03_doorbell(s):
    """time lapse: he runs in with boxes, runs out, runs in ... 4, 6, 8, 11. Mum only turns round with her cup"""
    t = s.u; per = max(1.0, (s.length - .25) / 3); i = min(2, int(t / per)); u = (t - i * per) / per
    n = (4, 6, 8, 11); load = n[i + 1] - n[i]
    x0, x1, y = 2480, 1905, 1010
    put = ramp(u, .46, .60); done = u >= .60
    with Frame(s, boxes=n[i + 1] if done else n[i]) as f:
        A_, B_ = .44, .66
        sc = s.scale(y); H = K.height("PIZZA", sc)
        if u < A_ or u > B_:
            go = u / A_ if u < A_ else (u - B_) / (1 - B_); a, b = (x0, x1) if u < A_ else (x1, x0); x = a + (b - a) * go; d = 1 if b > a else -1
            ph = abs(x - a) / H                                  # his steps cover exactly the ground he runs over
            k = 0.; lo, hi = 0., 3.
            for _ in range(22):
                k = (lo + hi) / 2
                if M.pose("run", k, d, "PIZZA")["travel"] * d < ph:
                    lo = k
                else:
                    hi = k
            carry = u < A_
            f.on("PIZZA", "run", (x, y), d, t=k, travel=False, over=lambda p: dict(emo="happy", **(dict(reach={"l": (d * .24, -.52), "r": (d * .27, -.52)}, elbows={}, arms_front=True) if carry else {})), after=(lambda c, r: q.carry_boxes(c, r, load)) if carry else None)
        else:
            tx, ty = TOWER[0] + 62, TOWER[1] - TOWER[2] * n[i] - 4; hx, hy = x1 - .26 * H, y - .52 * H
            gx, gy = hx + (tx - hx) * put, hy + (ty - hy) * put - 50 * bell(u, .46, .60)
            back = ramp(u, .60, .66); gx, gy = (gx + (x1 - .2 * H - gx) * back, gy + (y - .45 * H - gy) * back) if done else (gx, gy)
            f.on("PIZZA", "idle", (x1, y), -1, over=hands(s, "PIZZA", (x1, y), dict(emo="happy", arms_front=True, look=(-.6, 0.)), d=-1, l=(gx, gy), r=(gx + 16, gy + 6)), after=None if done else lambda c, r: q.carry_boxes(c, r, load))
        turn = ramp(t, .3, .6)
        f.on("MOM", "idle", (1235, 1120), 1, over=lambda p: dict(emo="neutral" if t < 1.4 else "surprise" if t < 2.6 else "sad", look=(.8, -.1), face_yaw=-.4 + 1.2 * turn, elbows={}, reach={"r": (.15, -.56 - .09 * bell(t, 1.5, 2.4)), "l": (-.13, -.37)}), after=lambda c, r: cup(c, r, "r"))
        f.kevin((1010, 1200), "look" if t > per else "idle", 1)
        s.put(890, lambda c: spin_clock(c, 1860, 500, t))


def spin_clock(c, x, y, t):
    """every hour now: the hands of the kitchen clock race"""
    oval(c, x, y, 26, 26, "fff6e0", None)
    for a, ln, lw in ((2 * math.pi * 3 * t / 3.7, 14, 5), (2 * math.pi * 9 * t / 3.7, 21, 3)):
        line(c, [(x, y), (x + ln * math.sin(a), y - ln * math.cos(a))], INK, lw)
    oval(c, x, y, 4, 4, "c23b3b")


PORCH_B, PORCH_P = (1345, 1000), (1140, 1000)


def c03_please_stop(s):
    """Ben in front of the door, at the end of his strength; the pizza man listens very kindly"""
    t = s.u
    with Frame(s) as f:
        f.on("BEN", "plead", PORCH_B, -1, over=dict(emo="sad", mouth=.35 * abs(math.sin(7 * t)) if t < w(f, "stop", 1.4) + .4 else 0., look=(-.7, -.4), lean=-.05))
        f.on("PIZZA", "hold_box", PORCH_P, 1, after=lambda c, r: q.carry_boxes(c, r, 1), over=dict(emo="smile", mouth=0., look=(.6, .3), face_roll=.12 * ramp(t, .5, .9) + .04 * math.sin(5 * t), turn=.6))


def c03_see_you(s):
    """tok; he beams and lays the next box in Ben's arms"""
    t = s.u
    with Frame(s) as f:
        yes, at = w(f, "yes", 0.), w(f, "see", .96); g = ramp(t, at + .1, at + .6)
        hb = K.height("BEN", s.scale(1000)); bx, by = 1240 + 32 * g, 1000 - .50 * hb - 4
        f.on("PIZZA", "idle", PORCH_P, 1, yes=yes if t < yes + .95 else None, turn=.55, over=hands(s, "PIZZA", PORCH_P, dict(emo="happy", look=(.6, .2), arms_front=True), d=1, r=(bx - 34, by + 8), l=(bx - 26 if g < .9 else bx - 60, by + 4)))
        f.on("BEN", "idle", PORCH_B, -1, over=hands(s, "BEN", PORCH_B, dict(emo="surprise" if g < .5 else "sad", look=(-.6, .2 if g < .5 else .7), arms_front=True, blink=.35 if g > .8 else 0.), d=-1, l=(bx + 30 + 18 * (1 - g), by + 10 + 40 * (1 - g)), r=(bx + 38 + 18 * (1 - g), by + 4 + 40 * (1 - g))))

        def box(c):
            m = s.scale(1000) * K.PPM; PL.pizza(c, bx, by + 14, 1, .062 * m, True)
            for n in ("PIZZA", "BEN"):
                M._hands(c, dict(who=n, r=s.rigs[n]))
        s.put(1001, box)


CUTS.append(("c03_n8", [cut("kitchen:dusk", "c03_doorbell", (1590, 830, 1.5), "wide"), cut("home_front:night", "c03_please_stop", (1245, 825, 2.35), "medium")], [("you ask", .61)]))
CUTS.append(("c03_p2", [cut("home_front:night", "c03_see_you", (1290, 740, 2.6), "close", True)]))


# ------------------------------------------------------------------ n9: the second rule
def moped(s, x, y, d, boxes, over, tilt=0., stand=0.):
    """the pizza man on his moped, boxes on the rack behind him. x = middle of the wheels. Everything hangs on x, so wheels, rider and box have one clock"""
    m = s.scale(y) * K.PPM * .92

    def go(c):
        g = OB.where("motorbike", x, y, m, d=d); a, b = M.lead(d); sc = s.scale(y) * .92
        sad, bars, pegs = g["saddle"], (g["hands0"], g["hands1"]), (g["pegs0"], g["pegs1"])
        c.save(); c.translate(x, y); c.rotate(tilt); c.translate(-x, -y)
        OB.motorbike(c, x, y, m, d=d, wheel_angle=OB.roll("motorbike", x, m), lights_on=True)
        hx, hy = sad[0] - d * .42 * m, sad[1] - .02 * m
        q._box(c, hx - .24 * m, hy - .02 * m, .48 * m, .05 * m, "5a6070", 3, 3); PL.pizza(c, hx, hy - .02 * m, boxes, .062 * m, True)

        def sit_(p):
            o = dict(over(p) if callable(over) else over)
            H = K.height("PIZZA", sc); fx_, fl = M.seated_at("sit", "PIZZA", sad[0], sad[1], d, sc)
            k = ((pegs[0][0] + pegs[1][0]) / 2 - fx_) / H, ((pegs[0][1] + pegs[1][1]) / 2 - fl) / H
            o.update(ankles={a: (k[0] + d * .03, k[1] - .02), b: (k[0] - d * .02, k[1] - .02)}, no_shadow=True, elbows={})
            return {**o, "reach": A.touch({**p, **o}, "PIZZA", fx_, fl, sc, **{a: bars[0], b: bars[1]})["reach"]}
        s.rigs["PIZZA"] = r = M.draw(c, "sit", "PIZZA", t=s.u, d=d, scale=sc, seat=sad, over=sit_)
        c.restore(); return None
    s.put(y, go)


def c03_moped(s):
    """he rides away, brakes, looks confused, and comes back with a new box on the rack"""
    t = s.u; stop, back = .55, 1.12
    with Frame(s, people=None) as f:
        X0, X1, y = 860, 1330, 1120
        if t < stop:
            k = t / stop; x = X0 + (X1 - X0) * (1.6 * k - .6 * k * k)
        elif t < back:
            x = X1 + 28
        else:
            x = X1 + 28 - 900 * (t - back) ** 1.6 - 60 * (t - back)
        x = X0 + (X1 + 28 - X0) * (1 - (1 - t / stop) ** 2) if t < stop else x
        # A foreground van wipes across the reversal and the second delivery.
        vx = 1358 - 5100 * (t - back)
        if -500 < vx < 3100:
            s.put(1300, lambda c: OB.van(c, vx, 1280, 315, d=-1, wheel_angle=OB.roll("van", vx, 315)))
        d = 1 if t < back else -1
        moped(s, x, y, d, 1 if t < back else 2, dict(emo="happy" if t < stop else "surprise" if t < back + .15 else "happy", face_yaw=(1.1 if t < stop else 1.1 - 1.9 * bell(t, stop, back + .1)) * d, look=(.5 * d, 0.)),
              tilt=.05 * bell(t, stop - .15, stop + .2) - .10 * d * bell(t, back, back + .3) * 0)


RULE = [(0, "RULE 2: THE FIRST YES WINS.", None)]


def c03_rule_two(s):
    """his pen writes it; he tries to rub it out, the ink stays"""
    t = s.u
    with Frame(s) as f:
        a, b = w(f, "the", .1), w(f, "wins", .9) + .35; rub = w(f, "can't", 2.) - .05
        f.page([(638, "Rosie (milk)", "NO"), (0, "RULE 1: ASK. DON'T ORDER.", None)] + RULE, write=(2, 1, a, b - a), rub=(t - rub) if t > rub else None)


PAN["c03_rule_two"] = (175, 0)                                   # against the drift: the whole sentence stays in the picture


def c03_out_and_in(s):
    """he pushes a box out of the window; the next one comes in through the door"""
    t = s.u; out = ramp(t, .35, .75)
    with Frame(s, boxes=18) as f:
        WX, WY, WW, WH = 786, 500, 312, 220                    # the open window

        def window(c):
            c.save(); c.rectangle(WX, WY, WW, WH); c.clip()
            K._rgb(c, "1b2050"); c.paint()
            for i in range(26):
                oval(c, WX + (i * 97) % WW, WY + (i * 53) % 110, 1.8, 1.8, "fff4c8")
            for i, (x, h, col) in enumerate(((0, 120, "2b3568"), (70, 90, "343f78"), (130, 140, "2b3568"), (210, 100, "343f78"), (262, 130, "2b3568"))):
                c.rectangle(WX + x, WY + WH - h, 66, h); K._rgb(c, col); c.fill()
                for j in range(6):
                    if (i + j) % 3:
                        c.rectangle(WX + x + 10 + 26 * (j % 2), WY + WH - h + 14 + 26 * (j // 2), 12, 14); K._rgb(c, "ffd77e"); c.fill()
            if .62 < t < 1.6:                                   # the box flies off into the night
                u = (t - .62) / .8; c.save(); c.translate(955 + 60 * u, 668 - 190 * u + 330 * u * u); c.rotate(2.2 * u); PL.pizza(c, 0, 0, 1, 15.5 * (1 - .45 * u), True); c.restore()
            c.restore()
            for x, k in ((WX, -1), (WX + WW, 1)):               # both wings stand open
                poly(c, [(x, WY), (x + k * 62, WY - 14), (x + k * 62, WY + WH + 16), (x, WY + WH)], "6f8fc8", INK, 4); line(c, [(x + k * 31, WY - 6), (x + k * 31, WY + WH + 8)], "d9d2e4", 6)
                line(c, [(x, WY), (x + k * 62, WY - 14), (x + k * 62, WY + WH + 16), (x, WY + WH), (x, WY)], "d9d2e4", 7)
            c.rectangle(WX, WY, WW, WH); K._rgb(c, "d9d2e4"); c.set_line_width(9); c.stroke()
        s.put(1, window)
        x, y = 930, 1040; H = K.height("BEN", s.scale(y)); turn = t > 1.25
        gx, gy = 945 + 8 * out, y - .60 * H - 46 * out
        if not turn:
            f.on("BEN", "idle", (x, y), 1, wear=dict(view="back"), over=dict(reach={"l": (-.10, -.60 - .13 * out), "r": (.12, -.60 - .13 * out)}, elbows={}, lean=.0))
            if t < .62:
                s.put(1030, lambda c: PL.pizza(c, gx, gy + 6, 1, .062 * s.scale(y) * K.PPM, True))
        else:
            f.on("BEN", "idle", (x, y), 1, over=dict(emo="surprise" if t < 1.9 else "sad", mouth=.35 if t < 1.9 else 0., look=(.8, 0.)))
        f.walk("PIZZA", (2230, 1262), (1530, 1262), t0=.45, over=lambda p: dict(emo="happy", arms_front=True, elbows={}, reach={"l": (-.25, -.50), "r": (-.27, -.50)}), after=lambda c, r: q.carry_boxes(c, r, 1))


CUTS.append(("c03_n9", [cut("town:night", "c03_moped", (1150, 850, 1.7), "full"), cut("page:day", "c03_rule_two", (1175, 460, 1.12), "close"),
                        cut("kitchen:night", "c03_out_and_in", (1290, 800, 1.35), "full")], [("the first", .23), ("it only", .67)]))


# ------------------------------------------------------------------ n10: the tower
def tower(c, n, lean=0., wob=0., t=0., top=0., side=0.):
    """n boxes on the kitchen table, one by one, so the whole tower can lean and wobble; top, side = the last one still in the air"""
    x, y, p = TOWER
    for i in range(n):
        k = i / 26; dx = lean * k * k + wob * k * math.sin(5.2 * t - 1.6 * k); c.save(); c.translate(x + dx + (side if i == n - 1 else 0.), y - i * p - (top if i == n - 1 else 0.)); c.rotate((lean * k / 420) + (wob * k * .0016 * math.cos(5.2 * t - 1.6 * k)) + (.0016 * top if i == n - 1 else 0.)); PL.pizza(c, 0, 0, 1, p, True); c.restore()


def c03_guard(s):
    """low: the tower leans over Kevin, who guards it; one more lands, everything wobbles"""
    t = s.u
    with Frame(s, boxes=0) as f:
        land = w(f, "never", 1.76); fall = max(0., 1 - max(0., t - land + .38) / .38); n = 24 if t > land - .38 else 23
        wob = 26 * math.exp(-1.5 * (t - land)) if t > land else 3
        s.put(1219, lambda c: tower(c, n, -34, wob, t, 60 * bell(fall, 0., 1.) if n == 24 else 0., 620 * fall if n == 24 else 0.))
        scared = land < t < land + .9
        f.kevin((1545, 1222), "look" if t > land - .5 else "idle", 1 if t < land else -1 if int((t - land) * 2) % 2 else 1)


LAMP = (1731, 326, 590)                                         # cord x, cord top, lower rim of the kitchen lamp


def c03_lamp(s):
    """the top one touches the lampshade; the lamp swings, every shadow in the kitchen swings with it"""
    from filmkit.lib import plates                               # noqa: F401
    from filmkit import core
    t = s.u; hit = .55; a = .30 * math.exp(-.34 * (t - hit)) * math.sin(3.3 * (t - hit)) if t > hit else 0.
    push = ramp(t, .15, hit)
    with Frame(s, boxes=0) as f:
        sf = core.background(s.stage, s.shot.size, s.shot.camera[2])

        def lamp(c):
            for x in range(1640, 1826, 9):                      # the painted lamp goes: the wall beside it again
                c.save(); c.rectangle(x, 316, 9.6, 292); c.clip(); c.set_source_surface(sf, x - 1628, 0); c.paint(); c.restore()

        def swing(c):
            c.save(); c.translate(LAMP[0], LAMP[1]); c.rotate(-a); L_ = LAMP[2] - LAMP[1]
            line(c, [(0, -30), (0, L_ - 74)], INK, 6)
            q.halo(c, 0, L_ + 10, 330, "ffcf6e", .55)
            poly(c, [(-28, L_ - 76), (28, L_ - 76), (84, L_ - 12), (-84, L_ - 12)], "e2705a", INK, 4); oval(c, 0, L_ - 10, 84, 15, "fff0b8", INK, 4); c.restore()

        def light(c):                                           # the big shadow of the tower on the wall and the shadows of the chairs: all hang on the angle of the lamp
            lx = LAMP[0] + math.sin(a) * 262; X = TOWER[0] - 1000 * a
            c.new_path(); c.move_to(X - 74, 1000); c.line_to(X + 74, 1000); c.line_to(X + 78 - 120 * a, 560); c.line_to(X - 78 - 120 * a, 560); c.close_path(); c.set_source_rgba(.16, .06, .16, .36); c.fill()
            for x, y, h, wd in ((1398, 1090, 300, 50), (2067, 1090, 300, 50), (1050, 1165, 330, 60)):
                X = x + (x - lx) * .55 + 900 * -a; c.new_path(); c.move_to(x - wd, y); c.line_to(x + wd, y); c.line_to(X + wd * 1.3, y + 150); c.line_to(X - wd * 1.3, y + 150); c.close_path(); c.set_source_rgba(.16, .06, .16, .26); c.fill()
        s.put(1, lamp); s.put(2, light)
        s.put(1219, lambda c: tower(c, 26, 10 * a, 5 if t > hit else 0., t, 34 * (1 - push)))
        s.put(1220, swing)
        f.on("BEN", "look_up", (1180, 1160), 1, over=dict(emo="scared" if t > hit else "sad", face_yaw=.7))


CUTS.append(("c03_n10", [cut("kitchen:night", "c03_guard", (1640, 830, 1.27), "wide"), cut("kitchen:night", "c03_lamp", (1560, 740, 1.7), "medium")], [("the tower", .55)]))


def overlay(c, shot, u, t, camera):                              # a page turns at every jump in time (its other half at a chapter's end: c04)
    q.turns(c, shot, u, out=("c03_first_tok", "c03_one_box", "c03_mine", "c03_lamp"), into=("c03_driver_tok", "c03_carried", "c03_doorbell"), back=())
