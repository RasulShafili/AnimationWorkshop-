"""Chapter 8: they open their eyes; thank you; one minute of black; the plate; nine o'clock; higher than the tree."""
import math
import nl_kit as q
from nl_kit import Frame, cut, line, oval, label
from filmkit.lib import K, M, A, SL, FX, OB, X
import nl_fest as F
import nl_fest_core as Z
import nl_fest_tower as TW
import nl_places as NP

CUTS, AIR, NEW_TIME = [], set(), set()
WAIVE = {
    "ARM_DIR": {"c08_lifts"},                                        # Alder: one hand holds the crutch, the free arm behind him goes up as his only wing
    "ELBOW": {"c08_mask_down", "c08_lifts"}, "FACE_COVER": {"c08_mask_down"},      # her hand pulls the mask over her eyes: it has to reach the face
    "HEAD_EDGE": {"c08_shoes"},                                      # insert of the shoes: they rise out of the picture on purpose
    "EYELINE": {"c08_grin"},                                         # he flies ahead and speaks to the sister on his hand behind him
}
LOW, LAWN, TOW, OTS = "festival:night+low", "lawn:night", "tower_air:night", "festival:night+ots"
ROOM, ALD, STREET, GARDEN, ABOVE = "max_room:day", "alder:day", "street:night", "garden:night", "garden:night+top"


def ease(u):
    u = min(1., max(0., u))
    return u * u * (3 - 2 * u)


def when(s, word, default=.5, nth=0):
    """seconds in this shot at which `word` is spoken (default = share of the shot)"""
    t0 = s.t - s.u
    hits = [a for a, _, w in s.shot.line["words"] if w.lower().strip(".,!?…") == word]
    return hits[nth] - t0 if len(hits) > nth else default * s.length


# ------------------------------------------------------------------ n1: two kids on the grass, the rope is empty
def pair_on_grass(f, k=0., **ben):
    f.on("BEN", "idle", (1110, 1130), 1, over=dict(emo="smile", look=(.5, -.2), face_yaw=.35, **ben))
    f.on("ROSIE", "idle", (1300, 1130), -1, mask=1, over=dict(emo="smile", look=(-.5, -.3), face_yaw=-.35))


def c08_open(s):
    t0 = max(.2, when(s, "open", .15))
    with Frame(s, live=dict(cloth=.12 + .80 * s.u / s.length, crowd=[(0, "shut"), (t0, "look", dict(at=(0, 5), speed=26, lag=.5))])) as f:
        pair_on_grass(f)


def c08_empty(s):
    """the last thread holds an empty rope"""
    with Frame(s, live=dict(h=33.2, crowd="look", threads=1, ladder=False, sway=.10 * math.exp(-.25 * s.u))):
        pass
CUTS.append(("c08_n1", [cut(LAWN, "c08_open", (1220, 720, 1.12), "wide"), cut(TOW, "c08_empty", (1450, 700, 1.7), "medium")], [("The rope", .69)]))


# ------------------------------------------------------------------ n2: the flap that means thank you
def folk(f, t0, dinner=True):
    """the front row by name; t0 = second at which the arms go up (None = they look)"""
    for i, (who, x, y, d, lag) in enumerate((("ALDER", 640, 1262, 1, .5), ("DAD", 946, 1237, 1, .8), ("DINNER", 1330, 1250, -1, 0.))):
        if who == "DINNER" and not dinner:
            continue
        u = f.s.u - t0 - lag
        kw = dict(child="back", look=.6) if who == "DAD" else {}
        if who == "ALDER":                                # one arm has the crutch: he lifts the other
            up = .5 - .5 * math.cos(math.tau * max(0, u) / 2.6)
            f.on(who, "idle", (x, y), d, over=dict(emo="smile", look=(.2, 0), reach={"l": (-.17 - .14 * up, -.38 - .30 * up), "r": (.16, -.40)}))
        elif who == "DAD":
            f.on(who, "idle", (x, y), d, over=dict(emo="smile"), **kw)
        else:
            f.on(who, "flap_slow" if u > 0 else "idle", (x, y), d, t=max(0, u), over=dict(emo="smile", look=(-.2, .1), face_yaw=-.1))


def c08_lifts(s):
    t0 = max(.4, when(s, "lifts", .4) - .1)
    with Frame(s, live=dict(crowd="look", skip=[(.75, 5.8, .8)])) as f:
        folk(f, t0)


def c08_slowly(s):
    with Frame(s, live=dict(crowd="look", skip=[(.75, 5.8, .8)])) as f:
        f.on("DINNER", "flap_slow", (1330, 1250), -1, t=s.u + 1.3, over=dict(emo="smile", look=(-.1, .1), face_yaw=-.05, mouth=0))
        f.on("DAD", "idle", (946, 1237), 1, child="back", look=1.2, over=dict(emo="smile"))


def c08_bird(s):
    """starts on the front rows with their wings up, opens to the whole hill (move)"""
    with Frame(s, live=dict(crowd=[(-1.3, "slow", dict(from_="near", speed=40, lag=.2))])):
        pass


def c08_chin(s):
    """he was laughed at with these arms for ten years; his chin shakes, then he laughs"""
    t0 = max(.6, when(s, "means", .4))
    k = ease((s.u - t0) / .5)
    with Frame(s, live=dict(crowd="slow")) as f:
        sh = .010 * math.sin(30 * s.t) * (1 - k)
        f.on("BEN", "idle", (1110, 1130), 1, over=dict(emo="sad" if k < .4 else "laughcry", mouth=.12 + .06 * math.sin(30 * s.t) if k < .4 else .5 + .15 * math.sin(8 * s.t),
             face_roll=sh, look=(.3, -.1), face_yaw=.2, fx={"tear"}))
        f.on("ROSIE", "idle", (1300, 1130), -1, mask=1, over=dict(emo="smile", look=(-.7, -.2), face_yaw=-.5))
CUTS.append(("c08_n2", [cut(LOW, "c08_lifts", (1040, 940, 1.4), "medium"), cut(LOW, "c08_slowly", (1280, 860, 1.9), "medium"), cut(OTS, "c08_bird", (1200, 690, .95), "wide"),
                        cut(LAWN, "c08_chin", (1170, 850, 3.0), "close")], [("and she", .27), ("Then everybody", .57), ("This time", .76)]))


# ------------------------------------------------------------------ n3: one minute of black
def video(c, w, h, t, views=40000000, prog=.3, comment=1.):
    """the video page: a black film with a running bar, views, the top comment"""
    K._rgb(c, "f6f3ee"); c.rectangle(0, 0, w, h); c.fill()
    vh = h * .70
    K._rgb(c, "07080d"); c.rectangle(0, 0, w, vh); c.fill()
    line(c, [(w * .03, vh * .93), (w * .97, vh * .93)], "4a4a58", h * .010)
    line(c, [(w * .03, vh * .93), (w * (.03 + .94 * prog), vh * .93)], "ec4747", h * .010)
    oval(c, w * (.03 + .94 * prog), vh * .93, h * .012, h * .012, "ec4747")
    text(c, w * .03, vh * .88, h * .036, "0:%02d / 1:00" % int(60 * prog), "d8d8e4")
    text(c, w * .03, h * .785, h * .060, "ONE MINUTE OF BLACK", "22202e")
    text(c, w * .97, h * .785, h * .060, f"{int(views):,}", "d8433f", right=True)
    text(c, w * .97, h * .835, h * .032, "views", "77727f", right=True)
    if comment > 0:
        c.save(); c.rectangle(0, h * .85, w, h * .15 * comment); c.clip()
        oval(c, w * .055, h * .915, h * .040, h * .040, "f0b83c", "7a5a20", 3)
        text(c, w * .10, h * .936, h * .062, "BEST THING I NEVER SAW", "22202e")
        for i, col in enumerate(("e8504a", "e8504a")):
            x = w * .93 + i * 0
            oval(c, x - h * .010, h * .912, h * .013, h * .013, col); oval(c, x + h * .010, h * .912, h * .013, h * .013, col)
            K._poly(c, [(x - h * .022, h * .917), (x + h * .022, h * .917), (x, h * .944)], col)
        c.restore()


def text(c, x, y, size, txt, col, right=False):
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(size)
    if right:
        x -= c.text_extents(txt)[4]
    K._rgb(c, col); c.move_to(x, y); c.show_text(txt); c.new_path()


def big_screen(s, **kw):
    """Max's own monitor, close"""
    def paint(c):
        x, y, w, h = 560, 260, 1280, 800
        Z.S.box(c, x - 34, y - 34, w + 68, h + 76, "2c3144", 26, 8)
        c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x, y); video(c, w, h, s.u, **kw)
        K._poly(c, [(0, 0), (w * .16, 0), (w * .04, h * .56), (0, h * .56)], "141622")
        c.restore()
        Z.S.box(c, 1080, y + h + 42, 240, 130, "3a4058", 8, 6)
        Z.S.box(c, 300, y + h + 160, 1800, 200, "c99460", 6, 6)
    s.put(1300, paint)


def c08_video(s):
    k = ease((s.u - .3) / max(.6, s.length - .9))
    with Frame(s):
        big_screen(s, views=400000 + 11600000 * k, prog=.05 + s.u / 60, comment=0)
    

def c08_listens(s):
    """he watches it the way it was made: with his eyes closed"""
    with Frame(s, live=dict(extra=dict(on=99))) as f:
        f.seat("MAX", "desk", "sofa", shut=True, over=lambda p: dict(emo="smile", mouth=0, face_roll=.05 * math.sin(1.6 * s.u), look=(0, 0), reach={"l": (-.10, -.36), "r": (.10, -.36)}), )

        def tablet(c):
            r = s.rigs["MAX"]
            (ax, ay), (bx, by) = r["hands"]["l"][:2], r["hands"]["r"][:2]
            m = r["h"] / 1.5
            x, y = (ax + bx) / 2, min(ay, by)
            Z.S.box(c, x - .20 * m, y - .16 * m, .40 * m, .25 * m, "3a3f55", .02 * m, 4)
            Z.S.box(c, x - .185 * m, y - .145 * m, .37 * m, .22 * m, "2a2e42", .015 * m, 0)
            for hx, hy, d in ((ax, ay, 1), (bx, by, -1)):
                hx = x - d * .20 * m
                oval(c, hx, y + .01 * m, .040 * m, .046 * m, "f1c7a3", "70432f", 2)
            for i in range(7):                            # wind out of the loudspeaker lifts leaves
                a = (s.u * .5 + i / 7) % 1
                yy = y - .10 * m - a * .75 * m
                xx = x + (.34 + .10 * math.sin(4 * a + i)) * m * (1 if i % 2 else -1)
                c.save(); c.translate(xx, yy); c.rotate(i + 5 * a); oval(c, 0, 0, .035 * m * max(.02, math.sin(math.pi * a)), .014 * m * max(.02, math.sin(math.pi * a)), ("91ac46", "c4a03a")[i % 2]); c.restore()
        s.put(1301, tablet)


def c08_forty(s):
    k = ease(s.u / .7)
    with Frame(s):
        big_screen(s, views=12000000 + 28000000 * k, prog=.45 + s.u / 60, comment=ease((s.u - .55) / .3))
CUTS.append(("c08_n3", [cut(ROOM, "c08_video", (1160, 690, 1.05), "close"), cut(ROOM, "c08_listens", (1100, 720, 2.3), "medium"), cut(ROOM, "c08_forty", (1180, 700, 1.08), "close")],
             [("It's one", .43), ("Forty", .73)]))


# ------------------------------------------------------------------ n4: a name on the plate
def c08_puts(s):
    """he puts the plate on the garden table, takes the hand away and looks up at the sky"""
    TX, TY = 1168, 1098                                    # the table: middle, floor
    m = s.scale(1080) * K.PPM
    top = TY - .62 * m
    a, b = ease((s.u - .25) / .75), ease((s.u - 1.15) / .45)
    k = ease((s.u - 1.5) / .5)
    H = K.height("ALDER", s.scale(1080))
    px, py = 1238 + (1190 - 1238) * a, top - .20 * m * (1 - a)

    def table(c):
        c.save()
        for d in (-1, 1):
            line(c, [(TX + d * .34 * m, top), (TX - d * .30 * m, TY)], "6b4a34", .070 * m); line(c, [(TX + d * .34 * m, top), (TX - d * .30 * m, TY)], "c98f58", .050 * m)
        oval(c, TX, top + .02 * m, .50 * m, .115 * m, "b98148", "6b4a34", 3); oval(c, TX, top, .50 * m, .105 * m, "d9a56a", "6b4a34", 3)
        c.restore()

    with Frame(s) as f:
        s.put(1079, table)

        def biscuits(c, r):
            c.save(); c.translate(px, py); c.scale(1, .52)
            q.plate(c, 0, 0, m * 1.45, "ben")
            c.restore()
            M.redraw_arm(c, "ALDER", r, "l")
        hand = ((px + .20 * m - 1330) / H * (1 - b) - .19 * b, (py - 1080) / H * (1 - b) - .37 * b)
        f.on("ALDER", "idle", (1330, 1080), -1, after=biscuits, over=dict(emo="smile", look=(-.5, .6 - 1.4 * k), face_yaw=-.3, face_roll=.10 * k, reach={"l": hand, "r": (.16, -.40)}))


def c08_plate(s):
    with Frame(s):
        def close(c):
            Z.S.box(c, -60, 860, 2520, 560, "d9a56a", 0, 8)
            for i in range(5):
                line(c, [(-60, 930 + i * 95), (2460, 934 + i * 95)], "b98148", 5)
            q.plate(c, 1200, 900, 2700, "ben")
        s.put(1300, close)
CUTS.append(("c08_n4", [cut(ALD, "c08_puts", (1275, 960, 2.75), "medium"), cut(ALD, "c08_plate", (1200, 840, 1.38), "close")], [("But there's", .55)]))


# ------------------------------------------------------------------ n5: nine o'clock
NINE = (("TOWN1", 420, 1020, 1, 330), ("TOWN4", 800, 985, 1, 250), ("TOWN9", 1560, 1010, -1, 330), ("TOWN12", 1900, 980, -1, 220), ("TOWN14", 1180, 1190, 1, 380))


def c08_nine(s):
    """people walk; the clock says nine; they stop where they are and close their eyes"""
    t0 = max(.8, when(s, "nine", .22) + .1)
    t1 = max(t0 + .5, when(s, "closes", .55))
    with Frame(s, live=dict(extra=dict(clock=(20, 59) if s.u < t0 - .25 else (21, 0), dark=.45 * ease((s.u - t1) / 1.2)))) as f:
        for i, (who, x, y, d, v) in enumerate(NINE):
            stop = t0 + .12 * i
            if s.u < stop:
                f.on(who, "walk", (x - d * v * .62 * stop, y), d, over=dict(emo="neutral"))
                w = who
            else:
                f.on(who, "eyes_shut" if s.u > t1 + .1 * i else "idle", (x0_of(who, x, y, d, stop, v, s), y), d, shut=s.u > t1 + .1 * i, over=dict(emo="smile"))


def x0_of(who, x, y, d, stop, v, s):
    """where the walk of `stop` seconds has brought him"""
    H = K.height(who, s.scale(y))
    return x - d * v * .62 * stop + H * M.pose("walk", stop, d, who)["travel"] if "travel" in M.pose("walk", stop, d, who) else x


FUR = ("e5a059", "8d8a98", "f1e6d2", "4c4656")


CATS = ((835, 1085), (985, 1112), (1150, 1078), (1500, 1100))


def c08_cats(s):
    """three hold still. The fourth is a cat."""
    with Frame(s, live=dict(extra=dict(clock=(21, 0), dark=.45))) as f:
        for i, at in enumerate(CATS[:3]):
            f.cat(at, masked=True, col=FUR[i + 1], eyes=True)
        look = -1 if (s.u * .9) % 1.6 < .9 else 1
        x = CATS[3][0] + 16 * ease((s.u - 1.6) / .3) + 16 * ease((s.u - 2.7) / .3)
        f.cat((x, 1100), masked=False, look=look)
        k = .5 - .5 * math.cos(2.6 * s.u)
        f.on("OMAR", "crouch", (1335, 1130), 1, hold=("sleep_mask", "r"), over=lambda p: dict(emo="focused", look=(.6, .5), reach={**p["reach"], "r": (.25 + .05 * k, -.40)}))
CUTS.append(("c08_n5", [cut(STREET, "c08_nine", (1200, 700, 1.02), "wide"), cut(STREET, "c08_cats", (1300, 985, 1.75), "medium")], [("Even", .52)]))


# ------------------------------------------------------------------ n6: the garden
RX, BX, GY = 1325, 1495, 1060


def c08_mask_down(s):
    t0 = max(.6, when(s, "puts", .5) - .2)
    t1 = max(t0 + 1.2, when(s, "holds", .8) - .1)
    u, k = s.u - t0, ease((s.u - t1) / .5)
    with Frame(s, live=dict(extra=dict(ang=0))) as f:
        if u < 0:
            f.on("ROSIE", "idle", (RX, GY), 1, hold=("sleep_mask", "l"), over=dict(emo="smile", look=(.4, -.5), face_yaw=.3, reach={"l": (-.05, -.50), "r": (.15, -.38)}))
        else:
            def loose(c, r):                              # the mask stays in her fist until it reaches the face
                if u < .42:
                    x, y = r["hands"]["l"][:2]
                    m = s.scale(GY) * K.PPM
                    e = ease(u / .4)
                    q.mask(c, x + .11 * m * (1 - e) + .03 * m * e, y + .04 * m * (1 - e), m)
                    oval(c, x, y, .035 * m, .035 * m, "f1c7a3", "70432f", .007 * m)
            f.watch("ROSIE", RX, 1, True)

            def lift(p):                                  # from the chest straight up to the face, no dip to the hip
                p = X.mask_arm({**p, "emo": "smile", "reach": dict(p["reach"])}, u, 1, "ROSIE", "l")
                e, (x, y) = ease(u / .34), p["reach"]["l"]
                p["reach"]["l"] = (-.05 + (x + .05) * e, -.50 + (y + .50) * e)
                return p
            f.on("ROSIE", "idle", (RX, GY), 1, after=loose, over=lambda p: {**lift(p),
                 **({"reach": {"l": (-.15, -.37), "r": (.16 + .15 * k, -.38 - .14 * k)}} if u > 1.1 else {})})
        f.on("BEN", "idle", (BX, GY), -1, over=dict(emo="smile", look=(-.5, .1), face_yaw=-.35, reach={"l": (-.15 - .06 * k, -.37 - .15 * k), "r": (.15, -.37)}))


def blades(c, v, t):
    """grass rooted in the lawn; the wind of the take-off presses it outwards, then it swings back"""
    push = math.exp(-1.6 * v) * min(1, v / .12)
    for i in range(26):
        x = 1410 + (i - 12.5) * 17 + 5 * math.sin(i * 7)
        y = GY + 5 + 9 * math.sin(i * 3.1)
        d = 1 if x > 1410 else -1
        h = 15 + 7 * (i % 3)
        a = d * (.25 + 1.0 * push) + .12 * math.sin(5 * t + i)
        tip = (x + h * math.sin(a), y - h * math.cos(a))
        c.new_path(); c.move_to(x - 2.4, y); c.curve_to(x - 2, y - h * .5, tip[0], tip[1] + 3, *tip); c.curve_to(tip[0] + 1, tip[1] + 5, x + 2.6, y - h * .4, x + 2.4, y); c.close_path()
        K._rgb(c, ("3f7f55", "4f9160", "377350")[i % 3]); c.fill()


def c08_shoes(s):
    """two pairs of shoes leave the grass; the swing hangs still"""
    t0 = min(.45, .25 * s.length)
    v = max(0, s.u - t0)
    up = 118 * ease(v / 1.7)
    with Frame(s, live=dict(extra=dict(ang=0))) as f:
        f.flying = BX if v > .1 else None
        for who, x, d in (("ROSIE", 1361, 1), ("BEN", 1459, -1)):
            y = GY - up * (1 if who == "BEN" else .92)
            def paint(c, who=who, x=x, d=d, y=y):
                r = M.draw(c, "hover" if v > .05 else "idle", who, x, y, s.u, d, s.scale(GY), over=q.face(who, dict(emo="smile", reach={M.lead(d)[0]: (d * (.185 if who == "ROSIE" else .17), -.555 if who == "ROSIE" else -.50), M.lead(d)[1]: (-d * .15, -.37)}), 0 if who == "ROSIE" else None), travel=False)
                s.rigs[who] = r
            s.put(GY, paint)
        if v > 0:
            s.put(GY + 1, lambda c: blades(c, v, s.u))
AIR.update({"c08_shoes", "c08_higher", "c08_grin", "c08_away", "c08_empty"})
CUTS.append(("c08_n6", [cut(GARDEN, "c08_mask_down", (1410, 930, 3.0), "medium"), cut(GARDEN, "c08_shoes", (1410, 1052, 4.0), "close")], [("her hand", .75)]))


# ------------------------------------------------------------------ r1, b1, n7: higher than the tree
def fly_pair(s, f, x, y, size, d=1, over=None, rise=.08, leaves=True):
    f.flying = x
    over = over or {}

    def paint(c):
        H = K.height("BEN", size)
        if leaves:
            q.debris(c, x, y - H * .45, H, s.u, d)
        r = A.pair(c, "fly_hands", x, y, s.t, d, size, who=("BEN", "ROSIE"), mask=True, rise=rise,
                   over=dict(BEN=q.face("BEN", s._face("BEN", over.get("BEN")), wind=d, t=s.u), ROSIE=s._face("ROSIE", over.get("ROSIE"))))
        s.rigs.update({w: r[w] for w in ("BEN", "ROSIE")})
    s.put(1290, paint)


def bubble_at(s, dx, dy, side=1):
    """bubble centre from the speaker's head in screen px: over her own hair, the tail crosses nobody"""
    from filmkit import core
    core._BUBBLE_REF[s.shot.id] = (side, dx, dy)


def c08_higher(s):
    """the mirror of c02: above the pine, hand in hand; the drawn-on eyes look at the moon"""
    with Frame(s, live={}) as f:
        bubble_at(s, -70, -225)
        fly_pair(s, f, 1220 + 50 * s.u, 775 - 5 * s.u, 1.0, over=dict(ROSIE=dict(emo="happy"), BEN=dict(emo="smile", face_yaw=.2)))


def c08_grin(s):
    with Frame(s, live={}) as f:
        fly_pair(s, f, 1320 + 26 * s.u, 660, 1.0, over=dict(BEN=dict(emo="happy", face_roll=-.55, look=(-.5, -.1))))


def c08_away(s):
    """small over the dark town"""
    k = s.u / s.length
    with Frame(s, live=dict(extra=dict(scroll=900, speed=90, dark=.75, train=None, clock=(21, 0)))) as f:
        fly_pair(s, f, 820 + 760 * k, 640 - 330 * ease(k), .95 * (1 - .72 * ease(k * .95)), rise=.18)


def c08_cat(s):
    """one window, one cat, no mask"""
    with Frame(s, live=dict(extra=dict(open=1., plate=None))) as f:
        k = ease((s.u - .25) / .3)
        s.put(1300, lambda c: q.cat(c, 1200, 975, 640, False, .9 * k))      # nobody flies in this picture
CUTS += [("c08_r1", [cut(ABOVE, "c08_higher", (1290, 640, 1.12), "medium", True)]),
         ("c08_b1", [cut(ABOVE, "c08_grin", (1425, 480, 2.55), "close", True)]),
         ("c08_n7", [cut("roofs:night", "c08_away", (1200, 620, .95), "wide"), cut("street:night+sill", "c08_cat", (1200, 760, 1.75), "medium")], [("would you", .7)])]


def move(camera, shot, u):
    if shot.action == "c08_bird":                          # from the front rows out to thirty thousand
        k = ease(u / max(1., shot.duration - .35))
        z = 2.15 * (.92 / 2.15) ** k
        v = (1 / 2.15 - 1 / z) / (1 / 2.15 - 1 / .92)
        return dict(camera, cx=1290 - 90 * v, cy=985 - 300 * v, z=z)
    return camera


def overlay(c, shot, u, t, camera):
    if shot.action == "c08_cat":                          # the last blink of the film: closes to black and stays
        q.eyelid(c, min(.40, .40 + u - (shot.duration - .10)))
