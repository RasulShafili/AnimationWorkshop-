"""Chapter 7, the climax. Every time comes from the shot or a spoken word: when(s, "jump")."""
import math
import nl_kit as q
from nl_kit import Frame, cut, line, oval, stage_ots, stage_mic, label   # noqa: F401  (stage_* = the repeat of c01_n5)
from filmkit.lib import K, M, A, SL, FX, OB, X
import nl_fest as F
import nl_fest_core as Z
import nl_fest_tower as TW
import nl_fest_mic as MC
import nl_fest_air as AR
import nl_fest_wide as WD
import nl_places as NP
from nl_fest_parts import monitor as Z_monitor, tv_camera as F_tv

CUTS, AIR, NEW_TIME = [], set(), set()
_HANG = {"c07_catch_rope", "c07_ladder", "c07_threads", "c07_last_pair", "c07_hers", "c07_seen", "c07_one_hand", "c07_pulls_out", "c07_mask_on", "c07_lets_go"}
WAIVE = {
    "POP": {"c07_confess"}, "TAIL_BEHIND": {"c07_confess", "c07_switch", "c07_finally"},   # (finally: the umbrella fills his other side) eye insert inside the one dialogue shot; he faces the audience, the bubble keeps off Ben
    "ARM_DIR": _HANG | {"c07_confess"},                                                # she hangs by one hand, the other arm balances on the far side
    "CUT_LEVEL": _HANG | {"c07_has_her", "c07_round", "c07_rocket", "c07_dont_look"},      # tower world: the camera height h changes, not her height on the tower
    "ELBOW": {"c07_one_hand", "c07_pulls_out", "c07_mask_on", "c07_lets_go", "c07_has_her", "c07_face_plant"},  # arm on its way to pocket and face; arms float up in the fall
    "FACE_COVER": {"c07_mask_on", "c07_has_her"},                    # the hand puts the mask on; two frames in which she lands in his arms
    "DOUBLE_DRAW": {"c07_two_million"},                              # the same live picture of Max on every phone
    "FEET_OFF_FLOOR": {"c07_everyone", "c07_two_million"},           # tiny figures on the far stage floor, which is no walk zone of the hill
    "CUT_GONE": {"c07_its_max"},                                     # before the cut only his white sleeve was in the picture
    "EMPTY_EDGE": {"c07_one_hand"},                                  # opens on the breaking thread, then the camera goes down the rope to her
    "HEAD_EDGE": {"c07_ladder", "c07_last_pair", "c07_one_hand",     # the camera travels: they come into / leave the picture on the way
                  "c07_two_million", "c07_gone", "c07_rip", "c07_catch_rope", "c07_seen", "c07_has_her", "c07_round"},           # he falls out of, she falls into, the two fly through the picture
}
MIC, LOW, LAWN, TOW = "festival:night+mic", "festival:night+low", "lawn:night", "tower_air:night"
WIDE, OTS, AER = "festival:night", "festival:night+ots", "festival:night+aerial"


# ------------------------------------------------------------------ helpers
def ease(u):
    u = min(1., max(0., u))
    return u * u * (3 - 2 * u)


def when(s, word, default=.5, nth=0):
    """seconds in this shot at which `word` of the line is spoken (default = share of the shot when the word is not in the line)"""
    t0 = s.t - s.u
    hits = [a for a, _, w in s.shot.line["words"] if w.lower().strip(".,!?…") == word]
    return hits[nth] - t0 if len(hits) > nth else default * s.length


def air(f, who, move, xm, ym, h, t=None, d=1, flying=True, over=None, mask=None, y=1500, wind=True, after=None, size=1., **kw):
    """somebody free in the air at (xm, ym) metres of the tower world, camera at height h"""
    s = f.s
    pl = TW.at_air(xm, ym, h, size)
    if flying and who == "BEN":
        f.flying = pl["x"]

    def paint(c):
        r = M.draw(c, move, who, t=s.u if t is None else t, d=d, over=q.face(who, over, mask, wind=d if wind and who == "BEN" else 0, t=s.u), travel=False, **pl, **kw)
        s.rigs[who] = r
        if who == "BEN" and wind:
            q.stream(c, r, d, s.u)
        if after:
            after(c, r)
    s.put(y, paint)
    return pl


def hang(f, h, t=None, a=.045, closed=False, over=None, mask=None, after=None, y=1500, **kw):
    """Rosie on her rope"""
    s = f.s
    t = s.u if t is None else t
    f.watch("ROSIE", TW.hand(t, h, a)[0], kw.pop("sees", 0) or -1, closed)

    def paint(c):
        s.rigs["ROSIE"] = r = TW.rosie(c, t, h, a, over=q.face("ROSIE", over, mask), **kw)
        if after:
            after(c, r)
    s.put(y, paint)


def says(c, x, y, text, size=40, tail=(-40, 90)):
    """small speech bubble out of a radio"""
    c.save()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(size)
    w = c.text_extents(text)[2] + size * 1.3
    h = size * 1.9
    for col, g in (("2b2440", 5), ("ffffff", 0)):
        K._poly(c, [(x - 16 - g, y + h * .4), (x + 22 + g, y + h * .4), (x + tail[0], y + tail[1] + g * 1.6)], col)
        K._rgb(c, col); c.new_path()
        r = h / 2 + g
        c.arc(x - w / 2 + h / 2, y, r, math.pi / 2, math.pi * 1.5); c.arc(x + w / 2 - h / 2, y, r, -math.pi / 2, math.pi / 2); c.close_path(); c.fill()
    c.restore()
    label(c, x, y, w - size, size * .8, text, "2b2440")


def snap(c, x, y, u):
    """a thread breaks: fibres fly, short ticks. The star FX.tink belongs to an eye that opens."""
    k = min(1, u / .4)
    for i in range(7):
        a = -2.6 + i * .75
        r = 14 + 60 * ease(k)
        line(c, [(x + r * math.cos(a), y + r * math.sin(a) + 50 * k * k), (x + (r + 20 * (1 - k)) * math.cos(a + .3), y + (r + 20 * (1 - k)) * math.sin(a + .3) + 50 * k * k)], "f3dcae", 4 * (1 - k) + .5)


def streaks(c, t, speed, n=16, x0=300, x1=2100, seed=0, up=False, size=1.):
    """air rushing past: long thin wedges, fast enough to read as speed"""
    for i in range(n):
        x = x0 + (i * 617 + seed) % (x1 - x0)
        ln = (260 + 60 * (i % 5)) * size
        y = (i * 431 + speed * t * (.8 + .1 * (i % 4))) % (1350 + 2 * ln) - ln
        y = 1350 - y if up else y
        a = .20 + .10 * (i % 3)
        g = MC_grad(x, y, ln, up, a)
        c.set_source(g); w = (3 + 1.5 * (i % 3)) * (.45 + .55 * size)
        c.new_path(); c.move_to(x, y); c.line_to(x + w, y + (-ln if up else ln)); c.line_to(x - w, y + (-ln if up else ln)); c.close_path(); c.fill()


def MC_grad(x, y, ln, up, a):
    import cairo
    g = cairo.LinearGradient(x, y, x, y + (-ln if up else ln))
    g.add_color_stop_rgba(0, .72, .82, 1, 0); g.add_color_stop_rgba(.8, .72, .82, 1, a); g.add_color_stop_rgba(1, .72, .82, 1, 0)
    return g


# ------------------------------------------------------------------ n1: the balloon goes, tears, she falls
def in_basket(c, x, y, m, t, who="ROSIE", s=None, **over):
    """Rosie from the chest up in a basket whose floor is at (x, y)"""
    r = M.draw(c, "cower" if over.pop("low", 0) else "hands_on_head", who, x, y - .52 * m, t, -1, m / K.PPM, over=dict(emo="scared", no_shadow=True, **over))
    if s:
        s.rigs[who] = r


def c07_gone(s):
    up = .45 + .46 * s.u ** 1.5
    with Frame(s, live=dict(up=up, crowd=[(0, "look")], burn=.8)) as f:
        x, y = AR.FLD.pt(AR.CORAL_AT[0], up, AR.CORAL_AT[1])
        m = AR.FLD.pz(AR.CORAL_AT[1])
        x += .10 * m * math.sin(.8 * s.u) * min(1, up)
        s.put(round(AR.FLD.zy(6.2)) - 1, lambda c: in_basket(c, x, y, m, s.u, s=s))

        # he strolls back from the food stall, looks up when "The balloon isn't" is said
        t0 = max(.9, when(s, "balloon", .6) - .25)
        k = ease((s.u - t0) / .5)
        f.walk("X72:adult:m", (2215, 0), "pilot", -.05, hold=("hot_dog", "l", dict(rot=-.2)), stand="look_up" if k > 0 else "idle",
               wear=dict(hat="cap", hat_col="d6563f", top="7a5a3c", scarf="f4b942"),
               over=lambda p: dict(emo="shock" if k > .3 else "happy", look=(-.5 * k, -k), face_roll=.16 * k, mouth=.15 + .5 * k,
                                   reach={"l": (-.20 - .02 * k, -.60 + .08 * k), **({"r": (.17 + .16 * k, -.40 - .22 * k)} if k > 0 else {})}))


def rip_state(s):
    """0..1 how far the balloon has hit the spire, 0..1 how far it is torn"""
    t0 = min(.55, max(.25, when(s, "tears", .15)))
    return ease(s.u / t0), ease((s.u - t0) / .7), t0


def c07_rip(s):
    hit, k, t0 = rip_state(s)
    pan = ease((s.u - t0 - .55) / 1.1)
    h = 46.2 - 6.4 * pan
    jolt = math.exp(-5 * max(0, s.u - t0)) * math.sin(26 * max(0, s.u - t0)) if s.u > t0 else 0
    with Frame(s, live=dict(h=h, torn=False, ladder=False, crowd="look", clock=(21, 8))) as f:
        def paint(c):
            bx = TW.sx(TW.BASKET[0] - 3.4 * (1 - hit) + .10 * jolt)
            by = TW.sy(TW.BASKET[1] - 1.6 * (1 - hit), h) + 8 * math.sin(.9 * s.u)
            m = TW.PM * .78
            lean = .10 + .30 * hit * (.35 + .65 * k) + .03 * jolt
            c.save(); c.translate(bx, by); c.rotate(lean)
            in_basket(c, 0, -.03 * TW.PM, TW.PM * .80, s.u, s=None, low=k > .3)
            Z.balloon(c, 0, 0, m, tod="night", rip=k, t=s.u * 1.6, rosie=True, sag=.15 + .5 * k, burn=.5 * (1 - k))
            c.restore()
            if k > .25:
                TW.rag(c, s.u, h, "night", .9 * ease((k - .25) / .5))
            for i in range(14):                               # scraps of cloth fly off
                u = s.u - t0 - .05 * (i % 5)
                if 0 < u < 1.5:
                    a = i * 2.4
                    x = TW.sx(3.9) + (240 * math.cos(a) - 130) * u * 1.3
                    y = TW.sy(47.4, h) + (170 * math.sin(a)) * u + 300 * u * u
                    r = 26 * (1 - u / 1.6)
                    b = a + 9 * u
                    K._poly(c, [(x + r * math.cos(b), y + r * .7 * math.sin(b)), (x + r * math.cos(b + 2), y + r * .7 * math.sin(b + 2)), (x + r * math.cos(b + 4), y + r * .7 * math.sin(b + 4))],
                            ("d8604f", "2f9ea0", "c8574a")[i % 3], "6a2a30", 3)
        s.put(1500, paint)


def c07_catch_rope(s):
    """she comes down past the stone edge; the hand closes on the rope, the rope jerks and swings"""
    t0 = max(.45, min(.95, when(s, "catches", .4)))
    h = 33.0
    u = s.u - t0
    a = .045 if u < 0 else .045 + .16 * math.exp(-1.0 * u)
    with Frame(s, live=dict(h=h, sway=a, ladder=False, crowd="look", blow=.9)) as f:
        if u < 0:
            v = s.u / t0
            drop = 4.2 * (1 - v * v)
            hx, hy = TW.hand(s.u, h, a)
            pr = M.probe("ROSIE", 0, 0, M.pose("hang_rope", s.u, -1, "ROSIE"), s.u, TW.PM / K.PPM)
            tx, ty = min(pr["hands"].values(), key=lambda p: p[1])[:2]

            def fall(c):
                x, y = hx - tx - 1.5 * TW.PM * (1 - v), hy - ty - drop * TW.PM
                s.rigs["ROSIE"] = M.draw(c, "hang_rope", "ROSIE", x, y, s.u * 3, -1, TW.PM / K.PPM, over=dict(emo="shock", mouth=.9, look=(-.2, -.6)))
            s.put(1500, fall)
        else:
            dip = 30 * math.exp(-5 * u) * math.sin(14 * u)
            hang(f, h, a=a, over=dict(emo="scared", mouth=.6 if u < .8 else .3, look=(-.2, -.7 if u < .7 else .9), fx={"sweat"}, root_y=dip / (TW.PM * 1.3)))
AIR.update({"c07_gone", "c07_rip", "c07_catch_rope"})
CUTS.append(("c07_n1", [cut("festival:night+field", "c07_gone", (1180, 640, 1.0), "wide"), cut(TOW, "c07_rip", (1330, 675, .86), "wide"),
                        cut(TOW, "c07_catch_rope", (1470, 815, 2.35))], [("It tears", .42), ("Rosie falls", .7)]))


# ------------------------------------------------------------------ n2: ladder, twenty minutes, three minutes
def c07_ladder(s):
    """up along the ladder: it ends, and then there is only air up to her"""
    h = 19.6 + 8.7 * ease((s.u - .12) / 1.15)
    with Frame(s, live=dict(h=h, ladder=True, crowd="look")) as f:
        hang(f, h, over=dict(emo="scared", look=(-.3, .9)))
        s.put(1499, lambda c: s.rigs.__setitem__("FIREMAN", TW.fireman(c, s.u, h)))


def c07_try(s):
    """a fire officer hears it on the radio; Ben jumps, thirty thousand eyes are open, he runs on"""
    j = .30
    run = j + .78
    with Frame(s, live=dict(crowd="look")) as f:
        f.on("X12:adult:m", "talk", (1800, 1085), -1, hold=("radio", "l", dict(rot=-.1)), wear=dict(hat="hardhat", hat_col="d8343f", top="d9a13a", pants="3c4356"),
             over=dict(emo="scared", look=(-.3, -.7), reach={"l": (-.20, -.60), "r": (.17, -.36)}))
        if s.u < run:
            f.on("BEN", "jump", (690, 1175), 1, t=s.u + .12, over=dict(emo="focused", look=(.4, -1.)))
        else:
            u = s.u - run
            f.on("BEN", "run", (690, 1175), 1, t=u, over=dict(emo="scared", look=(.6, -.3)))
    says(s.c, 1440, 560, "20 MINUTES!", 44, (268, 245)) if s.u > max(.2, when(s, "twenty", .35) - .1) else None


def c07_threads(s):
    """close on the stone edge: one strand of three goes on 'three', the rest creaks"""
    n = 3 if s.u < when(s, "about", .4) else 2
    with Frame(s, live=dict(h=34, threads=n, crowd="look", sway=.03)) as f:
        hang(f, 34, a=.03, over=dict(emo="scared"))
        u = s.u - when(s, "about", .4)
        if 0 <= u < .5:
            x, y = TW.sx(TW.EDGE[0] + TW.GRIP_X), TW.sy(TW.EDGE[1], 34) + .30 * TW.PM
            s.put(1600, lambda c: snap(c, x, y, u))
CUTS.append(("c07_n2", [cut(TOW, "c07_ladder", (1310, 775, .76), "wide"), cut(LAWN, "c07_try", (1250, 830, 1.35), "full"),
                        cut(TOW, "c07_threads", (1520, 560, 3.2), "close")], [("The helicopter", .33), ("The rope", .66)]))


# ------------------------------------------------------------------ n3: the stage, exactly as in c01_n5; then the whole hill from behind
def on_stage(s, who, move, xm, k=1., **kw):
    """somebody small on the far stage of the wide picture"""
    x, y = WD.WID.pt(xm, 1.2, 40.6)
    s.put(round(WD.WID.zy(33.5)), lambda c: M.draw(c, move, who, x, y, s.u, 1, WD.WID.pz(40.6) / K.PPM * k, **kw))


def c07_everyone(s):
    with Frame(s, live=dict(crowd="look")) as f:
        on_stage(s, "BEN", "nervous", -.35, 1.25)
CUTS.append(("c07_n3", [*q.repeats(), cut(WIDE, "c07_everyone", (1215, 700, 1.55), "wide")], [("with a microphone", .4), ("everyone", .65)]))


# ------------------------------------------------------------------ b1, n4: please / nobody
GX, GY = MC.GRIP


def at_mic(f, move="talk", hand=True, over=None, x=1072, y=1208, **kw):
    """Ben at the stand, his hand round the microphone"""
    sc = f.s.scale(y)
    H = K.height("BEN", sc)

    def pose(p):
        o = dict(over(p) if callable(over) else over or {})
        if hand:
            o["reach"] = {"l": (-.155, -.36), "r": ((GX - 6 - x) / H, (GY + 22 - y) / H)}
        return o
    f.on("BEN", move, (x, y), 1, over=pose, **kw)


def c07_please(s):
    with Frame(s, live=dict(mic="stand", crowd="none")) as f:
        at_mic(f, over=dict(emo="sad", look=(.1, -.1), face_yaw=.15, fx={"sweat"}))
CUTS.append(("c07_b1", [cut(MIC, "c07_please", (1130, 850, 2.0), "medium", True)]))


def wings(p, u):
    """the chicken flap, big enough for a phone screen: elbows from the ribs to over the shoulders, hands far out"""
    if u <= 0:
        return dict(emo="smile")
    k = min(1, u / .15)
    q = .5 - .5 * math.cos(math.tau * u / .40)
    late = .5 - .5 * math.cos(math.tau * (u / .40 - .16))
    out = dict(emo="happy", elbows={}, reach={})
    for lab, d in (("l", -1), ("r", 1)):
        ex, ey = p["elbows"][lab]
        sx, sy = d * (abs(ex) - .05), -.555
        th = -.85 + 1.75 * q
        e = (sx + d * .075 * math.cos(th) + d * .03, sy - .15 * math.sin(th))
        ph = -.95 + 1.75 * late
        out["elbows"][lab] = tuple(a + (b - a) * k for a, b in zip((ex, ey), e))
        out["reach"][lab] = tuple(a + (b - a) * k for a, b in zip(p["reach"][lab], (e[0] + d * .135 * math.cos(ph), e[1] - .135 * math.sin(ph))))
    return out


def c07_flapper(s):
    t0 = max(.1, when(s, "flaps", .2) - .25)
    k = ease((s.u - 1.7) / .4)
    with Frame(s, live=dict(crowd=[(0, "look"), (t0 + .5, "laugh", dict(at=(-.9, 5), speed=14))])) as f:
        f.on("X21:adult:m", "flap" if s.u > t0 else "idle", (1000, 1240), 1, t=max(0, s.u - t0), wear=dict(top="b9574c", hat="cap", hat_col="f0b83c"),
             over=lambda p: wings(p, s.u - t0))
        f.on("X33:teen:f", "laugh_at" if s.u > t0 + .55 else "look_up", (1395, 1225), -1, wear=dict(top="7d5aa6"))


def c07_nobody(s):
    with Frame(s, live=dict(crowd="look")) as f:
        s.put(1660, lambda c: s.rigs.__setitem__("BEN", K.draw(c, "BEN", 955, 1660, M.pose("shame" if s.u > 1.1 else "idle", s.u, 1, "BEN"), s.u, 2.8, view="back")))
CUTS.append(("c07_n4", [cut(LOW, "c07_flapper", (1190, 1010, 1.75)), cut(OTS, "c07_nobody", (1330, 760, 1.12), "wide")], [("Nobody", .55)]))


# ------------------------------------------------------------------ n5: one person / the opposite
DESK = "class2:day+desk"


def c07_small(s):
    k = ease((s.u - .5) / .5) - 2 * ease((s.u - 1.5) / .5) + 1.4 * ease((s.u - 2.4) / .5)
    pl = NP.at(DESK, "on_desk")
    with Frame(s, live=dict(extra=dict(eyes="open", kids=True))) as f:
        def paint(c):
            s.rigs["LBEN"] = M.draw(c, "idle", "LBEN", pl["x"], pl["floor"], s.u, 1, pl["scale"],
                                    over=q.face("LBEN", dict(emo="smile", mouth=.12, look=(.8 * k, .55), face_yaw=.45 * k, reach={"l": (-.19, -.40), "r": (.19, -.40)})))
        s.put(500, paint)


def c07_big(s):
    with Frame(s, live=dict(mic="hand", crowd="none")) as f:
        f.on("BEN", "talk", (1072, 1208), 1, hold=("mic", "r"), after=lambda c, r: grip(c, *r["hands"]["r"][:2], s.scale(1208) * K.PPM), over=lambda p: dict(emo="sad", look=(.8 * math.sin(1.7 * s.u), .25), face_yaw=.3 * math.sin(1.7 * s.u), mouth=0,
             reach={"l": (-.155, -.36), "r": (.13, -.52)}))
CUTS.append(("c07_n5", [cut(DESK, "c07_small", (1200, 900, 1.5), "medium"), cut(DESK, "c07_small", (1195, 685, 3.9), "close"), cut(MIC, "c07_big", (1072, 800, 2.75), "close")],
             [("just one person", .3), ("Now", .74)]))


# ------------------------------------------------------------------ n6: a white sleeve; Max
def grip(c, x, y, m, side=1):
    """closed fingers in front of the microphone; side = 1: they come round from the right"""
    oval(c, x + side * .006 * m, y, .038 * m, .042 * m, "eabf9b", "70432f", .006 * m)
    for i in (-1, 0, 1):
        line(c, [(x - side * .026 * m, y + i * .023 * m), (x + side * .012 * m, y + i * .023 * m)], "c08a68", .006 * m)


def c07_sleeve(s):
    """the white sleeve comes in from the right, closes round the microphone and takes it"""
    t0 = max(.5, when(s, "takes", .25))
    a, b = ease((s.u - t0 + .6) / .6), ease((s.u - t0 - .35) / .9)
    with Frame(s, live=dict(mic="hand", crowd="none")) as f:
        H = K.height("BEN", s.scale(1208))
        hx, hy = 1072 + .15 * H, 1208 - .50 * H
        look = ease((s.u - t0 - .1) / .4)
        f.on("BEN", "idle", (1072, 1208), 1, over=lambda p: dict(emo="surprise" if b > .1 else "sad", mouth=.1 + .25 * (b > .1), look=(look, .5 - .6 * b), face_yaw=.3 + .5 * look,
             reach={"l": (-.155, -.36), "r": (.15 - .03 * b, -.50 + .10 * b)}))

        def sleeve(c):
            m = H / 1.40
            x, y = hx + 560 * (1 - a) + 330 * b, hy + 60 * (1 - a) - 20 * b
            if a > 0:
                if b == 0:
                    OB.mic(c, hx, hy, m, at="grip")
                line(c, [(x + 620, y + 190), (x + 290, y + 150), (x + 20, y + 4)], "6d6a86", .125 * m)
                line(c, [(x + 620, y + 190), (x + 290, y + 150), (x + 20, y + 4)], "f4f1fb", .110 * m)
                line(c, [(x + 40, y + 12), (x + 26, y + 6)], "d5d0e6", .122 * m)
            if b > 0 or a == 0:
                OB.mic(c, *((hx, hy) if b == 0 else (x, y)), m, at="grip", rot=.25 * b)
            if b == 0:
                grip(c, hx, hy, m)
            if a > 0:
                oval(c, x, y, .046 * m, .050 * m, "eabf9b", "70432f", .006 * m)
                for i in range(3):
                    line(c, [(x - .040 * m, y + (i - 1) * .025 * m), (x + .012 * m, y + (i - 1) * .025 * m)], "c08a68", .006 * m)
        s.put(1300, sleeve)


BX, MX, SY = 960, 1290, 1208


def beside(f, emo="surprise", look=(.9, -.1), move="idle", d=1, **o):
    f.on("BEN", move, (BX, SY - 8), d, over=dict(emo=emo, look=look, face_yaw=.6 * d, **o))


def max_at_mic(f, move="talk", over=None, d=-1, x=MX, **kw):
    f.on("MAX", move, (x, SY), d, hold=("mic", "l", dict(rot=.12)), side=1, after=lambda c, r: grip(c, *r["hands"]["l"][:2], f.s.scale(SY) * K.PPM, -1),
         over=lambda p: {"reach": {"l": (-.135, -.605), "r": (.165, -.36)}, **(over(p) if callable(over) else over or {})}, **kw)


def c07_its_max(s):
    with Frame(s, live=dict(mic="hand", crowd="none")) as f:
        beside(f)
        k = ease((s.u - .5) / .5)
        max_at_mic(f, "idle", dict(emo="sad", look=(-.6 + .7 * k, .1), face_yaw=-.5 + .35 * k, blink=1. if .95 < s.u < 1.07 else 0.))
CUTS.append(("c07_n6", [cut(MIC, "c07_sleeve", (1160, 850, 2.35), "medium"), cut(MIC, "c07_its_max", (1130, 860, 1.75), "medium")], [("It's Max", .7)]))


# ------------------------------------------------------------------ m1, n7: the only lie
def peek_span(shot):
    """(from, to) seconds in the shot of c07_m1 in which his eye of the hall fills the picture: 'He was up at the ceiling'"""
    w = [(a - shot.start / 30, x.lower().strip(".,!?")) for a, _, x in shot.line["words"]]
    a = next((t for t, x in w if x == "he"), .3 * shot.duration)
    b = next((t for t, x in w if x == "and"), .52 * shot.duration)
    return a - .05, max(a + 1.2, b - .15)


def c07_confess(s):
    """one dialogue shot (filmkit holds a speaker for the whole line); the eye is an insert painted in overlay(), the camera is closer after it"""
    a, b = peek_span(s.shot)
    if a <= s.u < b:
        return
    with Frame(s, live=dict(mic="hand", crowd="none")) as f:
        beside(f)
        sh = .06 * math.sin(31 * s.t) * (.4 + .6 * math.sin(2.1 * s.t) ** 2)
        late = s.u >= b
        max_at_mic(f, "talk", lambda p: dict(emo="sad", look=(.05, .75 if late and s.u < b + 1.1 else .05), face_yaw=-.05, face_roll=.012 * math.sin(29 * s.t), fx={"sweat"} if not late else {"tear"} if s.u > b + 1.6 else set(),
                                              root_y=.0015 * math.sin(31 * s.t)))


def c07_two_million(s):
    """from the crowd: three phones close to us show the live picture of Max"""
    with Frame(s, live=dict(crowd="look")) as f:
        on_stage(s, "BEN", "idle", -.75, 1.25)
        on_stage(s, "MAX", "idle", .35, 1.25)

        def live_max(c, w, h, t):
            K._rgb(c, "2a3f78"); c.rectangle(0, 0, w, h); c.fill()
            K._rgb(c, "3f6a58"); c.rectangle(0, h * .72, w, h); c.fill()
            sc = h * 1.45 / K.height("MAX", 1.)
            M.draw(c, "talk", "MAX", w * .5, h * 1.62, t, -1, sc, over=dict(emo="sad", face_yaw=-.1, mouth=.1 + .1 * math.sin(9 * t)))
            oval(c, w * .07, h * .12, h * .035, h * .035, "ff4a3a")
            label(c, w * .54, h * .12, w * .84, h * .12, "2,000,000 WATCHING", "ffffff")

        def phones(c):
            for x, y, m, col, skin, rot in ((640, 1120, 1750, "7d5aa6", "c98d62", -.05), (1310, 1190, 2050, "c57048", "f1c7a3", .04), (1840, 1105, 1700, "588554", "8a5a42", .03)):
                y += 7 * math.sin(1.3 * s.u + x)
                for col_, w in (("2b2233", .115), (col, .098)):
                    line(c, [(x + 60, 1420), (x + 14, y + .02 * m)], col_, w * m)
                big_phone(c, x, y, m, rot, lambda c_, w, h: live_max(c_, w, h, s.u + x))
                oval(c, x + 4, y + .024 * m, .030 * m, .020 * m, skin, "4a2c28", .004 * m)
                line(c, [(x - .012 * m, y + .012 * m), (x - .004 * m, y - .008 * m)], "4a2c28", .017 * m)
                line(c, [(x - .012 * m, y + .012 * m), (x - .004 * m, y - .008 * m)], skin, .013 * m)
        s.put(1500, phones)


def big_phone(c, x, y, m, rot, paint):
    """a phone held crosswise, bottom middle at (x, y)"""
    w, h = .165 * m, .092 * m
    c.save(); c.translate(x, y); c.rotate(rot)
    for g, col in ((.010 * m, "15131f"), (.007 * m, "343a4e")):
        Z.S.box(c, -w / 2 - g, -h - g, w + 2 * g, h + 2 * g, col, .014 * m, 0)
    c.rectangle(-w / 2, -h, w, h); c.clip(); c.translate(-w / 2, -h)
    paint(c, w, h)
    c.restore()


def c07_costs(s):
    """Max looks at the number on his own phone, breathes, puts it into his pocket"""
    a = ease((s.u - .75) / .55)
    b = ease((s.u - 1.4) / .3)
    with Frame(s, live=dict(mic="hand", crowd="none")) as f:
        beside(f, "sad", (.8, .1))
        n = lambda c, w, h: (K._rgb(c, "1b1d33"), c.rectangle(0, 0, w, h), c.fill(), label(c, w * .5, h * .30, w * .8, h * .12, "PROVE IT", "ff8a6a"), label(c, w * .5, h * .55, w * .9, h * .17, "2,000,000", "ffffff"),
                             label(c, w * .5, h * .74, w * .8, h * .10, "followers", "b9c4e8"))
        hand = (.135 - .02 * a, -.44 + .12 * a)
        m = s.scale(SY) * K.PPM

        def phone_in_hand(c, r, scr):
            x, y = r["hands"]["r"][:2]
            OB.phone(c, x - .03 * m, y - .02 * m, m * 1.7, at="grip", screen=scr)
            for i in range(3):
                line(c, [(x + .035 * m, y + (i * .026 - .012) * m), (x + .010 * m, y + (i * .026 - .012) * m)], "70432f", .024 * m)
                line(c, [(x + .035 * m, y + (i * .026 - .012) * m), (x + .010 * m, y + (i * .026 - .012) * m)], "eabf9b", .018 * m)
        kw = {}
        f.on("MAX", "idle", (MX, SY), -1, after=lambda c, r: (grip(c, *r["hands"]["l"][:2], m, -1), phone_in_hand(c, r, n) if b < .5 else None),
             over=lambda p: dict(emo="sad", look=(.55 * (1 - a), .85 - .9 * b), face_yaw=.30 * (1 - a) - .1, face_roll=.10 * (1 - b), blink=1. if .8 < s.u < 1.15 else 0.,
                                 reach={"l": (-.150, -.40), "r": hand}), hold=("mic", "l", dict(rot=.5)))
CUTS += [("c07_m1", [cut(MIC, "c07_confess", (1262, 830, 1.95), "medium", True)]),
         ("c07_n7", [cut(WIDE, "c07_two_million", (1230, 830, 1.2), "wide"), cut(MIC, "c07_costs", (1250, 868, 2.55), "close")], [("You can see", .6)])]


def c07_switch(s):
    """his chest camera: click, the red light goes out; then he says it"""
    t0 = .45
    k = ease(s.u / .3) - ease((s.u - .75) / .4)
    with Frame(s, switch=t0, live=dict(mic="hand", crowd="none")) as f:
        beside(f, "surprise", (.9, 0))
        max_at_mic(f, "talk", lambda p: dict(emo="angry" if s.u > 1.2 else "focused", look=(0, .7 * k), face_yaw=.08, reach={"l": (-.135, -.605), "r": (.165 - .115 * k, -.36 - .10 * k)}, arms_front=True))
CUTS.append(("c07_m2", [cut(MIC, "c07_switch", (1215, 880, 2.1), "medium", True)]))


# ------------------------------------------------------------------ n8: thirty thousand eyes close
def c07_alder(s):
    k = when(s, "goes", .4)
    with Frame(s, live=dict(crowd=[(0, "look")])) as f:
        f.on("ALDER", "idle", (1010, 1240), 1, shut=s.u > k, over=dict(emo="smile", look=(.3, -.5 + .5 * ease(s.u / k)), face_yaw=.25, face_roll=-.05 * ease((s.u - k) / .5)))


def c07_dinner(s):
    k = max(.35, when(s, "dinner", .4))
    with Frame(s, live=dict(crowd=[(0, "look"), (k + .15, "shut", dict(at=(.6, 5.5), speed=6))])) as f:
        f.on("DINNER", "arms_crossed", (1400, 1250), -1, shut=s.u > k, over=dict(emo="neutral" if s.u < k else "smile", look=(-.3, -.6), face_yaw=-.2))
        f.on("ALDER", "eyes_shut", (985, 1240), 1, shut=True)


def backs(s, max_=True):
    """Ben and Max on the stage from behind, the size of the repeated stage frame"""
    def paint(c):
        s.rigs["BEN"] = K.draw(c, "BEN", 955, 1660, M.pose("idle", s.u, 1, "BEN"), s.u, 2.8, view="back")
        if max_:
            s.rigs["MAX"] = K.draw(c, "MAX", 1500, 1660, M.pose("idle", s.u + 1, -1, "MAX"), s.u, 2.8, view="back")
    s.put(1660, paint)


def c07_wave(s):
    """row after row, from the stage up the hill: eyes shut, phones dark"""
    with Frame(s, live=dict(crowd=[(0, "look"), (.05, "shut", dict(from_="near", speed=80 / max(1., s.length - .75), lag=.3))])) as f:
        backs(s)


def c07_grass(s):
    """the cameraman at the edge of the stage: his picture on the monitor sinks from the tower to the grass"""
    t0 = max(.4, when(s, "turns", .3))
    k = ease((s.u - t0) / 1.0)

    def screen(c, x, y, w, h):
        c.save(); c.rectangle(x, y, w, h); c.clip()
        for name, dy in (("torn", -k * h * 1.25), ("grass", (1 - k) * h * 1.25)):
            Z_monitor(c, x + w / 2, y + h / 2 + dy, w, "night", name, s.u)
        c.restore()
    with Frame(s, live=dict(mic="hand", crowd="none", screen=screen)) as f:
        beside(f, "surprise", (-.9, 0), d=-1)
        x, y = 262, 1175
        m = s.scale(y) * K.PPM
        a = -.45 + 1.35 * k

        def cam(c, r):
            hx, hy = x + .30 * m, y - 1.20 * m
            F_tv(c, hx, hy, m * .72, a, k < .5)
            for lab in "lr":
                M.redraw_arm(c, "CAMERAMAN", r, lab)
        f.on("CAMERAMAN", "idle", (x, y), 1, shut=k > .6, lens_down=k > .5, after=cam,
             over=dict(emo="focused", look=(.6, -.5 + 1.2 * k), face_yaw=.7, reach={"r": (.20 + .03 * k, -.60 + .06 * k), "l": (.05, -.56 + .05 * k)}, arms_front=True))
CUTS.append(("c07_n8", [cut(LOW, "c07_alder", (1030, 960, 2.3), "medium"), cut(LOW, "c07_dinner", (1290, 960, 1.9), "medium"), cut(OTS, "c07_wave", (1200, 675, .84), "wide"),
                        cut(MIC, "c07_grass", (590, 800, 1.7), "medium")], [("Then the dinner", .26), ("Then row", .41), ("The cameraman", .75)]))


# ------------------------------------------------------------------ n9, n10: silence, the jump, the face in the grass
UP = 1.10                                                 # metres he gets
SPOT = (1200, 1085)


def c07_silence(s):
    with Frame(s, live=dict(crowd="shut")):
        pass


def c07_jump(s):
    t0 = when(s, "jump", .72) - .66                       # his toes leave the grass on the word
    with Frame(s, live=dict(crowd="shut")) as f:
        if s.u < t0:
            k = ease((s.u - .3) / .8)
            f.on("BEN", "idle", SPOT, 1, over=dict(emo="focused", look=(.25, -.9 * k), face_yaw=.25, face_roll=-.10 * k, blink=1. if .2 < s.u < .34 else 0.))
        else:
            f.t = s.u - t0
            f.fly("lift_off", SPOT, metres=UP)


def c07_face_plant(s):
    t0 = max(.25, when(s, "fall", .2) - .1)
    with Frame(s, live=dict(crowd="shut")) as f:
        y = SPOT[1] - UP * s.scale(SPOT[1]) * K.PPM
        if s.u < t0:
            f.fly("hover", (SPOT[0], y), ground=SPOT[1], leaves=False)
        else:
            f.t = s.u - t0
            f.fly("drop", (SPOT[0], y), ground=SPOT[1], metres=UP)
            v = s.u - t0
            if v < .5:
                s.put(1300, lambda c: FX.tink(c, SPOT[0] + 90, y - 300, v, 55))
            u = v - X.drop_time(UP)
            if 0 < u < .9:
                s.put(1090, lambda c: FX.dust(c, SPOT[0] + 60, SPOT[1] + 6, u, 130, col="6f9a72"))
                s.put(1091, lambda c: tufts(c, SPOT[0] + 90, SPOT[1], u))


def tufts(c, x, y, u):
    for i in range(12):
        a = -math.pi * (i + .5) / 12
        v = 330 + 90 * (i % 3)
        px, py = x + v * math.cos(a) * u, y + v * math.sin(a) * u + 620 * u * u
        if py < y + 6:
            line(c, [(px, py), (px + 16 * math.cos(a + 5 * u), py + 16 * math.sin(a + 5 * u))], ("4f8f48", "7fb05a")[i % 2], 7)


BABY = (946, 1237)


def dad(f, look=0, **kw):
    f.on("DAD", "eyes_shut", BABY, 1, shut=True, child="back", look=look, over=dict(face_roll=0), **kw)


def c07_baby(s):
    """all eyes are shut ... all but two"""
    with Frame(s, live=dict(crowd="shut")) as f:
        dad(f, .6)
CUTS += [("c07_n9", [cut(AER, "c07_silence", (1200, 720, .92), "wide"), cut(LAWN, "c07_jump", (1200, 778, 1.45), "full")], [("and not", .42)]),
         ("c07_n10", [cut(LAWN, "c07_face_plant", (1200, 778, 1.45), "full"), cut(LOW, "c07_baby", (1010, 800, 3.0), "close")], [("Somebody is", .42)])]


# ------------------------------------------------------------------ n11, o1, n12: the biggest umbrella in the world
def c07_coo(s):
    """a moth flies round it: the eyes go after it, wide open"""
    a, k = 1.15 * math.cos(2.0 * s.u), ease(s.u / .7)         # swings over the head like a pendulum, never across the eyes
    mx = 1190 + (946 + 112 * math.sin(a) + 5 * math.sin(9 * s.u) - 1190) * k
    my = 560 + (692 - 112 * math.cos(a) + 5 * math.sin(13 * s.u) - 560) * k
    with Frame(s, live=dict(crowd="shut")) as f:
        dad(f, max(-1.9, min(1.9, (mx - 946) / 60)))
        s.put(1300, lambda c: moth(c, mx, my, s.u, 17))


def moth(c, x, y, t, r):
    w = .35 + .65 * abs(math.sin(21 * t))
    c.save(); c.translate(x, y); c.rotate(.4 * math.sin(3 * t))
    for d in (-1, 1):
        oval(c, d * r * .75 * w, -r * .25, r * .8 * w, r * .75, "f6e3b4", "7a5a3a", 1.4)
        oval(c, d * r * .55 * w, r * .5, r * .5 * w, r * .45, "e6c88c", "7a5a3a", 1.2)
    oval(c, 0, 0, r * .16, r * .72, "6a4a32")
    c.restore()


OMAR = (1290, 1200)


def omar(f, begin=99., move="idle", at=OMAR, **o):
    """Omar with the giant one, closed (begin=99) or open since `begin` seconds"""
    def giant(c, r):
        """closed it is as long as its open pole; open it hangs in front of Dad, so the baby sees only stripes"""
        m = K.PPM * r["h"] / K.height("OMAR")
        k = min(1, max(0, f.t - begin) / .29)
        if k <= 0:
            q.umbrella(c, *r["hands"]["l"][:2], m * 2.0, 4, -1)
            M.redraw_arm(c, "OMAR", r, "l")
        else:
            f.s.big = (r, m * (2 - ease(k)))

    def canopy(c):
        if getattr(f.s, "big", None):
            r, m = f.s.big
            x, y = r["hands"]["l"][:2]
            q.umbrella(c, x, y + .12 * m, m, 4, f.t - begin)
            M.redraw_arm(c, "OMAR", r, "l")
    f.s.put(BABY[1] + 1, canopy)
    hand = lambda p: {"reach": {**p.get("reach", {}), "l": (-.225, -.50)}, **o}
    f.on("OMAR", move, at, -1, side=1, shut=begin < 90 and f.t - begin > .2, after=giant, over=hand)


def c07_behind(s):
    with Frame(s, live=dict(crowd="shut")) as f:
        dad(f, 1.2)
        k = ease((s.u - .15) / .8)
        omar(f, at=(OMAR[0] + 330 * (1 - k), OMAR[1]), move="walk" if k < 1 else "idle", emo="focused")


def c07_biggest(s):
    with Frame(s, live=dict(crowd="shut")) as f:
        dad(f, 1.2)
        omar(f, emo="focused", look=(-.2, -.9))


def c07_finally(s):
    with Frame(s, live=dict(crowd="shut")) as f:
        dad(f, 1.2)
        omar(f, emo="happy", look=(-.1, -.1), move="talk")


def c07_fwump(s):
    t0 = max(.15, when(s, "opens", .2) - .05)
    with Frame(s, live=dict(crowd="shut", gust=lambda t: (.4, 5., 6., 1.2 * math.exp(-3 * max(0, t - t0)) if t > t0 else 0.))) as f:
        dad(f, 1.2, baby_shut=False)
        omar(f, begin=t0, emo="happy")


def c07_rocket(s):
    """straight up beside the tower; hats and paper are pulled after him"""
    h = 5 + 18. * (s.u / 2.) ** 1.2
    with Frame(s, live=dict(h=h, crowd="shut")) as f:
        y = h - .75 + .5 * math.sin(1.4 * s.u)
        pl = TW.at_air(-.7, y, h)

        def hats(c):
            for i in range(16):
                age = (i * .381 + s.u * .85) % 1
                x = pl["x"] + 95 * math.sin(i * 7 + 4 * age) * (.4 + age)
                yy = pl["floor"] - 40 + 760 * age
                c.save(); c.translate(x, yy); c.rotate(i + 7 * age); k = 24 * (1 - .4 * age)
                if i % 3 == 0:
                    K._poly(c, [(-k, 0), (k, 0), (k * .62, -k * .15), (k * .5, -k * .9), (-k * .5, -k * .9), (-k * .62, -k * .15)], ("d8584a", "f0b83c", "5b8a6a")[i % 9 // 3], "3a2430", 3)
                elif i % 3 == 1:
                    K._poly(c, [(-k * .7, -k * .5), (k * .7, -k * .4), (k * .6, k * .5), (-k * .7, k * .4)], "fff1d8", "a58f70", 2)
                else:
                    oval(c, 0, 0, k * .7, k * .3, "c4a03a", "7a5a20", 2)
                c.restore()
            streaks(c, s.u, 5200, 18, 620, 1700)
        s.put(1499, hats)
        air(f, "BEN", "fly_up", -.7, y, h, over=dict(emo="happy", look=(.1, -1.)))
AIR.update({"c07_jump", "c07_face_plant", "c07_rocket"})
CUTS += [("c07_n11", [cut(LOW, "c07_coo", (965, 690, 3.6), "close"), cut(LOW, "c07_behind", (1140, 860, 1.7), "medium"), cut(LOW, "c07_biggest", (1190, 700, 1.0), "wide")],
          [("but behind", .33), ("He has", .62)]),
         ("c07_o1", [cut(LOW, "c07_finally", (1420, 930, 2.3), "medium", True)]),
         ("c07_n12", [cut(LOW, "c07_fwump", (1180, 700, .95), "wide"), cut(TOW, "c07_rocket", (1120, 700, 2.05), "full")], [("And you", .36)])]


# ------------------------------------------------------------------ n13, b2: hers
BEN_AT = (.55, 28.2)


def c07_last_pair(s):
    """he comes up under her, she looks up at the rope; then in to the last open eyes. The next shot goes on without a cut"""
    k = pair_push(s.u, s.shot)
    h = 31 + 2 * k
    with Frame(s, live=dict(h=h, crowd="shut", threads=2, ladder=False, sway=.03, rope_dt=s.t - s.shot.line["t0"] + 5 - s.u)) as f:
        hang(f, h, t=s.t - s.shot.line["t0"] + 5, a=.03, sees=1, over=dict(emo="scared", look=(-.25, -.6 - .3 * (1 - k)), mouth=.2, face_roll=.06))
        if k < .9:
            air(f, "BEN", "fly_up", BEN_AT[0] - .3 * (1 - k), 26.0 + 2.2 * ease(s.u / 1.5) + .06 * math.sin(3 * s.u), h, over=dict(emo="happy", look=(.3, -1.)))


def pair_push(u, shot):
    t1 = next((a for a, _, w in shot.line["words"] if w.lower().startswith("hers")), shot.stop / 30) - shot.start / 30
    return ease((u - (t1 - 1.0)) / 1.05)


def c07_hers(s):
    """she looks down: the eyes get big"""
    t0 = max(.35, when(s, "sees", .5) - .25)
    k = ease((s.u - t0) / .22)
    with Frame(s, live=dict(h=33, crowd="shut", threads=2, ladder=False, sway=.03, rope_dt=s.t - s.shot.line["t0"] + 5 - s.u)) as f:
        hang(f, 33, t=s.t - s.shot.line["t0"] + 5, a=.03, over=dict(emo="scared" if k < .5 else "shock", look=(-.25 - .3 * k, -.6 + 1.6 * k), face_roll=.06 - .16 * k, mouth=.2 + .5 * k, blink=1. if t0 - .12 < s.u < t0 else 0.))


def c07_seen(s):
    """she sees him: he hangs for one second, then he goes over backwards"""
    t0 = max(.8, when(s, "drop", .6) - .45)
    h = 30.0
    v = s.u - t0
    with Frame(s, live=dict(h=h, crowd="shut", threads=2, ladder=False)) as f:
        hang(f, h, over=dict(emo="surprise", look=(-.5, 1.), mouth=.5))
        if v < 0:                                        # flying=False: she DOES see him, that is the point of the shot
            air(f, "BEN", "hover", *BEN_AT, h, flying=False, over=dict(emo="happy" if v < -.5 else "surprise", look=(.5, -1.), reach={"r": (.24, -.86), "l": (-.17, -.42)}))
        else:
            air(f, "BEN", "fall_away", *BEN_AT, h, t=.62 * v + .1, flying=False)
            if v < .5:
                pl = TW.at_air(*BEN_AT, h)
                s.put(1600, lambda c: FX.tink(c, TW.hand(s.u, h)[0] - 70, TW.sy(31.7, h), v, 46))


def c07_dont_look(s):
    h = 25 - 7.5 * s.u
    with Frame(s, live=dict(h=h, crowd="shut", ladder=False)) as f:
        air(f, "BEN", "fall_away", -.3, h + 1.55 + .08 * math.sin(5 * s.u), h, t=.8, flying=False, over=dict(emo="shout", mouth=mouth(s)))
        s.put(1499, lambda c: streaks(c, s.u, 3800, 30, 560, 1800, up=True, size=.36))
    bubble_at(s, -30, -235)


def bubble_at(s, dx, dy, side=1):
    """bubble centre from the speaker's head in screen px; over the head the tail ends on his hair, off arms and faces"""
    from filmkit import core
    core._BUBBLE_REF[s.shot.id] = (side, dx, dy)


def mouth(s):
    from filmkit import core
    return core.speaking(s.shot, s.t)


# ------------------------------------------------------------------ n14, n15: one thread, the mask, she lets go
def c07_one_hand(s):
    n = 2 if s.u < .55 else 1
    k = ease((s.u - .9) / .7)
    with Frame(s, live=dict(h=33.1, crowd="shut", threads=n, ladder=False)) as f:
        hang(f, 33.1, over=lambda p: dict(emo="scared" if k < .5 else "focused", look=(-.2, -.9 + 1.5 * k), mouth=.2, reach={**p["reach"], "r": (.27 - .19 * k, -.58 + .16 * k)}))
        if 0 < s.u - .55 < .5:
            s.put(1600, lambda c: snap(c, TW.sx(TW.EDGE[0] + TW.GRIP_X), TW.sy(34.9, 33.1), s.u - .55))


POCKET, SHOW = (.085, -.41), (.235, -.60)


def c07_pulls_out(s):
    """out of the pocket: a sleep mask with two drawn eyes"""
    t0 = max(.35, when(s, "pulls", .3) - .1)
    k = ease((s.u - t0) / .7)
    with Frame(s, live=dict(h=33, crowd="shut", threads=1, ladder=False)) as f:
        def held(c, r):
            if s.u > t0 + .08:
                x, y = r["hands"]["r"][:2]
                m = TW.PM * 1.35
                c.save(); c.translate(x, y); c.scale(.30 + .70 * ease((k - .15) / .6), 1); c.translate(-x, -y)   # comes out folded, then opens
                q.mask(c, x + .02 * m, y + .075 * m, m)
                c.restore()
                oval(c, x, y, 5.2, 5.2, "f1c7a3", "70432f", 1.2)
        hang(f, 33, a=.03, after=held, over=lambda p: dict(emo="neutral" if k < .7 else "smile", mouth=.1, look=(.5 * k, .9 - .5 * k), face_yaw=-.25 + .55 * k,
             reach={**p["reach"], "r": (POCKET[0] + (SHOW[0] - POCKET[0]) * k, POCKET[1] + (SHOW[1] - POCKET[1]) * k)}))


def c07_mask_on(s):
    u = s.u + .02

    def loose(c, r):                                      # still in her fist until it reaches the face
        if u < .42:
            x, y = r["hands"]["r"][:2]
            q.mask(c, x + 4, y + 15 * (1 - ease(u / .4)), TW.PM * 1.35)
            oval(c, x, y, 5.2, 5.2, "f1c7a3", "70432f", 1.2)

    def behind(p):                                        # the arm on the rope stays behind her head, only the other one is in front
        return dict(p, arms_front=False)

    def arm_then_mask(c, r):
        if .16 < u < .98:
            M.redraw_arm(c, "ROSIE", r, "r")
        loose(c, r)
    with Frame(s, live=dict(h=33, crowd="shut", threads=1, ladder=False)) as f:
        hang(f, 33, a=.02, closed=u > .75, after=arm_then_mask, over=lambda p: behind(X.mask_arm({**p, "emo": "smile", "mouth": .1, "face_yaw": -.1, "reach": {**p["reach"], "r": SHOW if u < .3 else p["reach"]["r"]}}, u, -1, "ROSIE", "r")))


def c07_lets_go(s):
    """no sound: she falls, small and calm, past the moon"""
    t0 = max(.3, when(s, "lets", .2))
    h = 31.3 - 4.3 * max(0, (s.u - t0) / 1.7) ** 1.5
    v = max(0, s.u - t0)
    with Frame(s, live=dict(h=h, crowd="shut", threads=1, ladder=False, sway=.045 + .06 * min(1, v))) as f:
        if v == 0:
            hang(f, h, closed=True, mask=0, over=dict(emo="smile", mouth=0))
        else:
            hx, hy = TW.hand(t0, h)
            xm = (hx - 1200) / TW.PM - 3.4 * ease(v / 1.9)
            ym = 30.9 - 1.1 * v - 1.35 * v * v
            air(f, "ROSIE", "fall_calm", xm, ym, h, t=v)


# ------------------------------------------------------------------ n16: he has her
def c07_has_her(s):
    h = 24 + 1.2 * ease((s.u - .9) / 1.2)
    with Frame(s, live=dict(h=h, crowd="shut", ladder=False, torn=True)) as f:
        x, y = TW.sx(-1.2), TW.sy(23.3, h)
        f.flying = x

        def both(c):
            H = K.height("BEN", TW.PM / K.PPM)
            q.debris(c, x, y - H * .3, H * 1.3, s.u, 1)
            up = max(0, s.u - .5)
            r = A.pair(c, "air_catch", x, y - 90 * up * up, s.u + .3, 1, TW.PM / K.PPM, who=("BEN", "ROSIE"), mask=True, over=dict(BEN=q.face("BEN", wind=1, t=s.u)))
            s.rigs.update({w: r[w] for w in ("BEN", "ROSIE")})
        s.put(1500, both)


def hands(f, x, y, d, size, y_sort=1500, clip=None, rise=0.):
    """the two of them, hand in hand; x, y = his feet point in plate px"""
    s = f.s
    f.flying = x

    def paint(c):
        c.save()
        if clip:
            c.rectangle(*clip); c.clip()
        H = K.height("BEN", size)
        q.debris(c, x, y - H * .45, H, s.u, d)
        r = A.pair(c, "fly_hands", x, y, s.u, d, size, who=("BEN", "ROSIE"), mask=True, over=dict(BEN=q.face("BEN", wind=d, t=s.u), ROSIE=dict(emo="laugh", mouth=.5 + .3 * math.sin(9 * s.u))), rise=rise)
        s.rigs.update({w: r[w] for w in ("BEN", "ROSIE")})
        c.restore()
    s.put(y_sort, paint)


def c07_round(s):
    """once round the tower: in front of it to the right, behind it back to the left"""
    h = 33 + 2.2 * s.u / s.length
    u = s.u / s.length
    size = TW.PM / K.PPM
    with Frame(s, live=dict(h=h, crowd="shut", ladder=False, threads=1)) as f:
        if u < .5:
            v = u / .5
            hands(f, TW.sx(-4.2 + 12.6 * v), TW.sy(31.6 + 1.6 * v, h), 1, size * 1.45, rise=.12)
        else:
            v = (u - .5) / .5
            hands(f, TW.sx(3.3 - 8.1 * v), TW.sy(33.6 + .9 * v, h), -1, size * .95, clip=(-100, -200, TW.sx(TW.TX - TW.WALL - .16) + 100, 1800), rise=.12)


def over_crowd(u, length):
    v = u / length
    xm, z = -7.5 + 17 * v, 19 + 6 * v
    return xm, z


def c07_under_them(s):
    """thirty thousand closed eyes; the hair moves where they pass"""
    def gust(t):
        xm, z = over_crowd(t, s.length)
        return xm - 1.5, z - 1, 9., 1.25
    with Frame(s, live=dict(crowd="shutsmile", gust=gust)) as f:
        xm, z = over_crowd(s.u, s.length)
        x, y = AR.AER.pt(xm, 6.5, z)
        hands(f, x, y, 1, .95, 1400, rise=.25)


def c07_nobody_saw(s):
    """row of happy closed faces, a wind goes through their hair; the baby looks at stripes"""
    g = lambda t: (-7 + 16 * t / s.length, 6., 5.5, 1.3)
    with Frame(s, live=dict(crowd="shutsmile", gust=g)) as f:
        dad(f, 1.2 * math.sin(3 * s.u), baby_shut=False)
        omar(f, begin=-2., emo="happy")
        f.on("ALDER", "eyes_shut", (560, 1262), 1, shut=True)
        f.on("DINNER", "eyes_shut", (1760, 1262), -1, shut=True, over=dict(emo="smile"))
        s.put(1300, lambda c: leaves(c, s.u))


def leaves(c, t):
    for i in range(22):
        x = -300 + (i * 251 + 1500 * t * (.8 + .05 * (i % 5))) % 3000
        y = 640 + (i * 97) % 520 + 26 * math.sin(5 * t + i)
        c.save(); c.translate(x, y); c.rotate(i + 6 * t)
        oval(c, 0, 0, 15, 6, ("c4a03a", "91ac46", "e0b45a")[i % 3], "5a4a20", 2)
        c.restore()
AIR.update({"c07_last_pair", "c07_hers", "c07_seen", "c07_dont_look", "c07_one_hand", "c07_pulls_out", "c07_mask_on", "c07_lets_go", "c07_has_her", "c07_round", "c07_under_them", "c07_ladder", "c07_threads"})
CUTS += [("c07_n13", [cut(TOW, "c07_last_pair", (1330, 760, 1.25), "medium"), cut(TOW, "c07_hers", (1500, 860, 6.0), "close"), cut(TOW, "c07_seen", (1440, 675, 1.27), "full")], [("Hers", .37), ("in the air", .6)]),
         ("c07_b2", [cut(TOW, "c07_dont_look", (1190, 640, 2.2), "medium", True)]),
         ("c07_n14", [cut(TOW, "c07_one_hand", (1480, 675, 1.7), "full"), cut(TOW, "c07_pulls_out", (1530, 880, 4.9), "close")], [("With the other", .4)]),
         ("c07_n15", [cut(TOW, "c07_mask_on", (1520, 860, 5.4), "close"), cut(TOW, "c07_lets_go", (1180, 640, 1.22), "wide")], [("And she", .5)]),
         ("c07_n16", [cut(TOW, "c07_has_her", (1060, 690, 1.75), "full"), cut(TOW, "c07_round", (1200, 675, .82), "wide"), cut(AER, "c07_under_them", (1200, 700, .95), "wide"), cut(LOW, "c07_nobody_saw", (1160, 790, 1.05), "wide")],
          [("that ever", .15), ("Thirty", .49), ("Nobody", .8)])]


def move(camera, shot, u):
    if shot.action == "c07_baby":                          # the row of shut eyes, then in to the one pair that is open
        t0 = next((a for a, _, w in shot.line["words"] if w.lower().startswith("it")), shot.start / 30 + 1.6) - shot.start / 30
        k = ease((u - t0 + .35) / .7)
        z = 1.35 * (3.3 / 1.35) ** k
        v = (1 / 1.35 - 1 / z) / (1 / 1.35 - 1 / 3.3)
        return dict(camera, cx=1120 - 150 * v, cy=890 - 150 * v, z=z * (1 + .008 * u))
    if shot.action == "c07_last_pair":                     # from the two of them in to her eyes, ends exactly on the camera of c07_hers
        k = pair_push(u, shot)
        z = 1.25 * (6.0 / 1.25) ** k
        v = (1 / 1.25 - 1 / z) / (1 / 1.25 - 1 / 6.0)
        return dict(camera, cx=1330 + 170 * v, cy=760 + (560 - 760) * v + 300 * k, z=z)
    if shot.action == "c07_one_hand":                      # the thread goes, then down the rope to her
        k = ease((u - .62) / .75)
        return dict(camera, cx=1480 + 25 * k, cy=520 + 350 * k, z=2.35 + .03 * u)
    camera = q.move(camera, shot, u)                       # the two stage frames of c01_n5
    if shot.action == "c07_confess" and u >= peek_span(shot)[1]:
        camera = dict(camera, cx=1385, cy=775, z=2.9 + .02 * (u - peek_span(shot)[1]))
    elif shot.action == "c07_confess":                     # no drift: Ben stays whole at the left, the bubble has room at the right
        camera = dict(camera, cx=1296)
    elif shot.action == "c07_switch":                      # the same: safe for a line 40 % longer
        camera = dict(camera, cx=1230)
    return camera


def overlay(c, shot, u, t, camera):
    if shot.action == "c07_confess":
        a, b = peek_span(shot)
        if a <= u < b:
            def boy(ctx, r):
                M.draw(ctx, "glide", "BEN", 0, .5 * r, u, 1, 1.5 * r / K.height("BEN"), travel=False, over=q.face("BEN"))
            c.save(); FX.eye_insert(c, 0, 0, u - a, skin="eabf9b", iris="8a5c36", inside=boy); c.restore()
