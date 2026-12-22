"""Chapter 8, how it is now, and the mirror at the fountain. Built by lpD on lp_kit (q) and lp_duo (D)."""
import math
import random

import cairo
from filmkit.chapters import beat                                    # noqa: F401
from filmkit import core
import lp_kit as q
import lp_duo as D
import lp_world as LP
import lp_sets_arena as B
import lp_places as PL
import la_moves as M
import la_moves_extra as X
import la_cast as C
import la_fx as FX
import la_fx_extra as XF
import la_objects as OB
import camera as CM
from lp_duo import V, act, go, duo, lane, ease

HNIGHT = "arena:night+withhole"
CUTS, MOVE, OVER, AIR, WAIVE, NEW_TIME = [], {}, {}, set(), {}, set()


def cuts(lid, *beats, cues=()):
    b = [q.cut(k, fn.__name__, cam, size, dlg) for k, fn, cam, size, dlg in beats]
    CUTS.append((lid, b, list(cues)) if cues else (lid, b))


def move(camera, shot, u):
    fn = MOVE.get(shot.action)
    return fn(camera, shot, u) if fn else camera


# ------------------------------------------------------------------ n1: the finish line camera
def footage(phase, blue=0., pink=0., n=0, reveal=0.):
    """picture on the scoreboard: super slow motion. blue / pink 0..1 = how far the blurs have come into the picture"""
    def screen(c, w, h):
        c.save(); c.rectangle(0, 0, w, h); c.clip()
        q.grad(c, 0, 0, w, h * .45, "2c4a66", "6f8fa6"); q.rect(c, 0, h * .42, w, h * .58, "a8433a")
        for i in range(5):
            q.line(c, [(0, h * (.50 + .11 * i)), (w, h * (.50 + .11 * i))], "f3d9cf", max(.6, h * .008))
        for i in range(10):                                              # finish line
            q.rect(c, w * .80 + (i % 2) * w * .018, h * .42 + i * h * .058, w * .018, h * .058, "fdfbf6"); q.rect(c, w * .818 - (i % 2) * w * .018, h * .42 + i * h * .058, w * .018, h * .058, "2c2630")
        m = h * .55
        import motionqa as MQ
        rec, MQ._rec = MQ._rec, None                                      # people inside a picture are not people of the shot
        try:
            for j, (k, x1, name, col, y) in enumerate(((blue, .53, "BEN", "2f86f2", .90), (pink, .26, "ROSIE", "f58ab8", .93))):
                if k <= 0:
                    continue
                x = w * (-.25 + (x1 + .25) * k)
                sc = m / C.height(name, 1.) * (1. if name == "BEN" else .9)
                for i in range(9):                                       # the blur
                    a = .55 * (1 - i / 9)
                    q.line(c, [(x - w * .03 - i * w * .02, h * y - m * (.12 + .095 * i)), (x - w * (.34 + .05 * (i % 3)), h * y - m * (.12 + .095 * i))], col, m * .10, a)
                for i in range(4, 0, -1):
                    c.push_group()
                    q.actor(c, name, "run", x - i * w * .022, h * y, phase * .02 + .16 - i * .012, 1, sc, "c08_n1", state=dict(medal="off") if name == "BEN" else None)
                    c.pop_group_to_source(); c.paint_with_alpha(.42 - .07 * i)
                c.push_group()
                q.actor(c, name, "run", x, h * y, phase * .02 + .16, 1, sc, "c08_n1", state=dict(medal="off") if name == "BEN" else None)
                c.pop_group_to_source(); c.paint_with_alpha(.82)
                if name == "BEN":                                         # the only sharp thing in the picture
                    q.line(c, [(x - m * .05, h * y - m * .60), (x + m * .05, h * y - m * .47), (x + m * .10, h * y - m * .60)], "91432b", m * .015)
                    mx, my = x + m*.06, h*y - m*.40
                    q.medal(c, mx, my, m*.23)
                    if reveal:
                        # Magnifying lens belongs to the replay, anchored to the original disc.
                        lx = mx + (.813*w - mx)*reveal
                        ly = my + (.56*h - my)*reveal
                        r = .115*m + (.392*h - .115*m)*reveal
                        q.line(c, [(mx,my),(lx,ly)], "ffefa9", h*.013)
                        q.oval(c,lx,ly,r*1.06,r*1.06,"162d45",0)
                        q.medal(c,lx,ly,r*2)
        finally:
            MQ._rec = rec
        q.rect(c, 0, 0, w, h * .11, "14202c", 0) if False else q.rect(c, 0, 0, w, h * .12, "14202c")
        q.label(c, "FINISH CAMERA", w * .20, h * .062, h * .075, "fff8e6")
        q.label(c, f"PICTURE {n:,} / 10,000", w * .74, h * .062, h * .075, "ffd75a")
        c.restore()
    return screen


def flash_crowd(c, t, seed=4, n=16):
    for i in range(n):
        rnd = random.Random(seed * 97 + i)
        T = rnd.uniform(.7, 1.6)
        k = (t + rnd.random() * T) % T
        if k < .12:
            rnd = random.Random(seed * 31 + i * 7 + int((t + rnd.random()) / T))
            x, y = rnd.uniform(60, 2340), rnd.uniform(380, 650)
            for r, al in ((24, .25), (11, .6), (5, 1.)):
                c.new_path(); c.arc(x, y, r, 0, math.tau); c.set_source_rgba(1, 1, .95, al * (1 - k / .12)); c.fill()


def hall_up(f, t):
    from importlib import import_module
    import sys
    m = sys.modules.get("lastplace_shots_c07")
    if m:
        m.ovation(f, t + 5, 0., 0.)


def c08_finish_camera_shutter(s):
    t = s.u
    n = min(8213, 7000 + int(t * 340))
    tick = (t * 9) % 1.
    with q.Frame(s, dust=0, extra=dict(bob=1.6, screen=footage(t * 6, 0, 0, n), glass=1.)) as f:
        hall_up(f, t)
        p = D.g(HNIGHT, 1.95, 3.6)
        m = p["scale"] * C.PPM

        def cam(c):
            x, y = p["x"], p["floor"] - 1.62 * m
            for dx in (-.30, .02, .34):
                q.line(c, [(x, y), (x + dx * m, y + 1.7 * m)], q.INK, .05 * m); q.line(c, [(x, y), (x + dx * m, y + 1.7 * m)], "707a88", .032 * m)
            OB.camera(c, x, y, m * 3.1, d=-1, flash=max(0., 1 - tick * 3.2)) if False else None
            S = 1.
            q.rect(c, x - .34 * m, y - .30 * m, .68 * m, .36 * m, "39404e"); q.rect(c, x - .30 * m, y - .26 * m, .60 * m, .05 * m, "59657a")
            q.rect(c, x - .60 * m, y - .235 * m, .28 * m, .23 * m, "20262f"); q.oval(c, x - .60 * m, y - .12 * m, .055 * m, .125 * m, "8fc7e8", 3)
            q.oval(c, x - .61 * m, y - .15 * m, .022 * m, .045 * m, "ffffff", 0, .9)
            q.oval(c, x + .24 * m, y - .11 * m, .030 * m, .030 * m, "ff4337" if tick < .5 else "7a2d2a", 2)
            q.rect(c, x - .16 * m, y - .16 * m, .30 * m, .10 * m, "14202c"); q.label(c, f"{n:,} / 10,000", x - .01 * m, y - .11 * m, .044 * m, "ffd75a")
            k = max(0., 1 - tick * 3.)
            if k:
                for r, al in ((.42, .16), (.26, .30), (.13, .7)):
                    q.oval(c, x - .63 * m, y - .12 * m, r * m * k, r * m * k, "fffbe6", 0, al)
        f.still.append((p["floor"], cam))


def c08_blue_blur_and_medal(s):
    t = s.u
    blue = 1 - (1 - min(1., max(0., t - .15) / 2.3)) ** 2
    with q.Frame(s, dust=0, extra=dict(bob=1.2, screen=footage(t * 3, blue, 0, 8214 + int(min(t, 2.4) * 9), ease(1.04, 1.57, t)), glass=1.)) as f:
        hall_up(f, t)


def c08_hall_reads_medal(s):
    t = s.u
    pink = 1 - (1 - min(1., max(0., t + .10) / .9)) ** 2
    with q.Frame(s, dust=0, extra=dict(bob=.5 if t < .8 else 2.4, screen=footage(9 + t, 1., pink, 8237 + int(min(t, .8) * 9), 1.), glass=1.)) as f:
        hall_up(f, t)
        f.still.append((640, lambda c: flash_crowd(c, t)))
        # Look up at the board past the man rescued by Rosie.
        act(f, "X429:adult:m", "idle", dict(x=942, floor=941, scale=1.09),
            t=t, wear=D.SUIT, over=dict(emo="shock", face_yaw=1.1,
            face_roll=-.22, look=(.64,-.95), mouth=.35))


BX_, BY_ = 1200, 245                                                    # middle of the scoreboard in the plate
cuts("c08_n1", (HNIGHT, c08_finish_camera_shutter, V(1500, 800, 1120), "full", False), (HNIGHT, c08_blue_blur_and_medal, V(1200, 252, 620), "medium", False),
     (HNIGHT, c08_hall_reads_medal, V(1200, 361, 864), "wide", False), cues=[("one shows", .49), ("and a", .83)])
MOVE["c08_blue_blur_and_medal"] = lambda k, s, u: dict(k, cx=1200+10*ease(1.3,2.4,u), z=1920/620*(1+.04*ease(.2,2.5,u)))

# ------------------------------------------------------------------ n2: two at the window
HOME = "hall:night"
CHAIRS = ("front_926", "front_927")


def outside(c, t, items):
    """blue and pink lines pass behind the window panes"""
    c.save(); c.rectangle(1550, 231, 627, 428); c.clip()
    # Rooflines and warm windows beyond the hedge, behind the mullion.
    for x,h in ((1552,95),(1650,140),(1748,106),(1876,126),(1974,85),(2072,148)):
        q.rect(c,x,505-h,90,h,"31314b")
        for i in range(3):
            for j in range(2):
                q.rect(c,x+10+26*i,519-h+j*30,13,18,
                       "ffc374" if (x//3+i+2*j)%5<2 else "555571")
    for t0, col, y in items:
        v = (t - t0) / .55
        if 0 < v < 1.9:
            x = 1500 + 760 * v
            for w, a in ((22, .25), (11, .6), (4, 1.)):
                q.line(c, [(x - 420, y + 34), (x - 180, y + 14), (x, y)], col if w > 4 else "ffffff", w, a * (1 if v < 1.2 else max(0., 1.9 - v)))
    c.restore()


def roster(c, t):
    """the family calendar: who runs tonight"""
    x, y, w, h = 1378, 236, 126, 178
    c.save(); c.translate(x + w / 2, y); c.rotate(-.012); c.translate(-w / 2, 0)
    q.rect(c, 3, 4, w, h, "2a2440", 0, .35) if False else None
    q.rect(c, 0, 0, w, h, "fff8e6"); q.rect(c, 0, 0, w, 34, q.CRIM); q.label(c, "TONIGHT", w / 2, 18, 21, "fff8e6")
    for i, (name, col) in enumerate((("BEN", "2879dc"), ("ROSIE", "e0609a"), ("DAD", "a97850"))):
        yy = 58 + i * 38
        q.rect(c, 10, yy - 12, 24, 24, "ffffff"); q.label(c, name, 76, yy, 21, col)
        if i < 2:
            q.line(c, [(13, yy), (20, yy + 9), (35, yy - 13)], "3aa06a", 5)
    q.oval(c, w / 2, 3, 5, 5, "f0c23c", 1.5)
    c.restore()


def chair(c, x, floor, m, d=1):
    """one of the hall chairs, as in the set"""
    s = m
    for dx in (-.27, .27):
        q.line(c, [(x + dx * s, floor), (x + dx * s, floor - .30 * s)], q.INK, .075 * s); q.line(c, [(x + dx * s, floor), (x + dx * s, floor - .30 * s)], "8a8a96", .050 * s)
    q.rect(c, x - .32 * s, floor - .82 * s, .64 * s, .40 * s, "bf6851"); q.rect(c, x - .33 * s, floor - .36 * s, .66 * s, .085 * s, "d47c63")
    for dx in (-.24, .24):
        q.line(c, [(x + dx * s, floor - .42 * s), (x + dx * s, floor - .34 * s)], "8a8a96", .05 * s)


MOM_AT = (2.55, 5.75)


def tea_corner(c, floor, m, x, t):
    # A second waiting place, warm wood, two mugs resting on the top.
    chair(c,x,floor,m*.95)
    tx, y = x+.76*m, floor-.62*m
    for a in (-.25,.25):
        q.line(c,[(tx+a*m,y),(tx+a*m,floor)],"613e39",m*.065)
    q.rect(c,tx-.37*m,y,.74*m,.067*m,"744538")
    q.rect(c,tx-.39*m,y-.025*m,.78*m,.045*m,"d89866")
    for i,col in enumerate(("f7c980","a9dbd3")):
        cx=tx+(i-.5)*.34*m
        XF.ob.tea_cup(c,cx,y-.025*m,m*1.55,col=col)
        for a in (-.028,.032):
            q.line(c,[(cx+m*(a+.012*math.sin(t*3+j*.9+i)), y-m*(.20+.017*j)) for j in range(8)],"fff4d6",m*.012,.55)


def home(f, t, lines):
    f.options["hide"] = CHAIRS
    p = D.g(HOME, *MOM_AT)
    m = p["scale"]*C.PPM
    f.still.append((p["floor"]-1,lambda c: tea_corner(c,p["floor"],m,p["x"]+.46*m,t)))
    f.still.append((1, lambda c: (outside(c, t, lines), roster(c, t))))


def c08_mom_at_the_window(s):
    t = s.u
    with q.Frame(s, dust=0) as f:
        home(f, t, ((1.55, "3f97ff", 420), (2.05, "ff84b9", 470)))
        p = D.g(HOME, *MOM_AT)
        D.back(f, "MOM", p, t=t, active=False, outfit="pyjama", pose=dict(face_roll=.05 * ease(1.6, 2.1, t)))


def c08_dad_brings_a_chair(s):
    t = s.u
    turn = ease(.7, 1.0, t)
    x0, x1 = -.75, 1.22
    v = 1.0
    with q.Frame(s, dust=0) as f:
        home(f, t, ((2.35, "3f97ff", 430), (2.62, "ff84b9", 480)))
        p = D.g(HOME, *MOM_AT)
        if turn < .5:
            D.back(f, "MOM", p, t=t, active=False, outfit="pyjama")
        else:
            act(f, "MOM", "idle", p, t=t, d=-1, wear=dict(outfit="pyjama"), over=dict(emo="smile", look=(-.9, -.16), face_yaw=-.72))
        w = D.travel("DAD", "walk", t)
        a = D.g(HOME, x0, 5.45)
        m = a["scale"] * C.PPM
        stop_ = (x1 - x0) / (D.travel("DAD", "walk", 1.) or 1)
        tt = min(t, stop_)
        now = D.shift(a, m * D.travel("DAD", "walk", tt))
        cx = now["x"] + .47 * m                                          # he pushes the chair in front of him with his good hand
        f.still.append((a["floor"] - 1, lambda c: chair(c, cx, a["floor"] - (6 * abs(math.sin(7 * tt)) if t < stop_ else 0), m * .95)))

        def hand(p_):
            H = C.height("DAD", a["scale"])
            return dict(emo="smile", look=(.94, .1), face_yaw=.76, reach={"r": ((cx - .26 * m - now["x"]) / H, -.80 * .95 * m / H)})
        if t < stop_:
            act(f, "DAD", "walk", now, t=t, d=1, over=hand)
        else:
            act(f, "DAD", "idle", now, t=t, d=1, over=hand)


cuts("c08_n2", (HOME, c08_mom_at_the_window, V(1810, 609, 1190), "full", False), (HOME, c08_dad_brings_a_chair, V(1700, 600, 1410), "full", False), cues=[("but dad", .5)])

# ------------------------------------------------------------------ n3: Dot
HILL = "hill:day"
DOT_X, BEN_X = 1954, 2127


def c08_dot_slaps_with_letter(s):
    t = s.u
    hit = 1.62
    k = ease(hit - .55, hit - .28, t) - 1.0 * ease(hit - .10, hit, t)
    after = t > hit
    with q.Frame(s, extra=dict(flags_behind=True)) as f:
        bs = LP.seat(HILL, "ben")

        def lap(p):
            return dict(emo="shame" if not after else ("shock" if t < hit + .25 else "laugh"), mouth=.1 + .4 * abs(math.sin(9 * t)) if t < hit - .3 else .4, look=(-.8, .15), blink=1. if hit < t < hit + .16 else 0.,
                        face_roll=.10 * math.exp(-5 * max(0., t - hit)) * after, reach={"l": (-.25, -.36 + .02), "r": (.25, -.34)})

        def sign(c, r):
            x, y = r["hip"]
            h = r["h"]
            q.prop(c, "sign", x, y - .02 * h, h * .60, "loose")
            for hx, hy in r["hands"].values():
                q.oval(c, hx, hy, .028 * h, .028 * h, "f2c9a4", max(1, .006 * h))
        f.seat("BEN", "sofa", "ben", -1, over=lap)
        r_paint = f.movers.pop()
        f.movers.append((r_paint[0], lambda c: (r_paint[1](c), sign(c, f.s.rigs["BEN"]))))

        def dot(p):
            return dict(emo="surprised" if False else ("shock" if t < hit - .5 else "angry" if not after else "laugh"), mouth=.3 if not after else .5 + .3 * math.sin(11 * t), look=(.9, 0),
                        reach={"l": (-.13, -.33), "r": (.17 + .11 * (1 - abs(k)) * (t > hit - .5), -.40 - .42 * max(0., k) - (.27 if t > hit - .5 and k < .9 else 0) * (1 if t < hit + .3 else max(0., 1 - 3 * (t - hit - .3))))})
        f.seat("DOT", "sofa", "dot", 1, over=dot)
        d_paint = f.still.pop()

        def with_letter(c):
            d_paint[1](c)
            x, y = f.s.rigs["DOT"]["hands"]["r"]
            XF.ob.letter(c, x, y, 190, rot=-.4 - 1.2 * max(0., k)) if hasattr(XF.ob, "letter") else OB.letter(c, x, y, 190, rot=-.4)
            if hit - .02 < t < hit + .22:
                FX.impact_star(c, f.s.rigs["BEN"]["head"][0] - 78, f.s.rigs["BEN"]["head"][1] - 6, t - hit + .03, 42) if hasattr(FX, "impact_star") else None
        f.still.append((d_paint[0] + 5000, with_letter))


def satchel(c, x, y, m, letters):
    """Dot's post bag, open: letters (0..1) stand in it"""
    n = int(round(7 * letters))
    for i in range(n):
        OB.letter(c, x - .15 * m + i * .05 * m, y - .30 * m - (i % 3) * .035 * m, m * 1.2, rot=(i - 3) * .10)
    q.poly(c, [(x - .24 * m, y - .28 * m), (x + .24 * m, y - .28 * m), (x + .20 * m, y + .06 * m), (x - .20 * m, y + .06 * m)], "b9783c", 2.2)
    q.poly(c, [(x - .25 * m, y - .31 * m), (x + .25 * m, y - .31 * m), (x + .24 * m, y - .24 * m), (x - .24 * m, y - .24 * m)], "8a5426", 2)
    q.rect(c, x - .05 * m, y - .16 * m, .10 * m, .08 * m, "ffd75a")


BAG = (1430, 905)


def dot_stands(f, t, empty, x=1000, emo="smile", clap=False):
    p = LP.on_floor(HILL, x, PL.downhill(x, -58))
    m = p["scale"] * C.PPM

    def over(p_):
        return dict(emo=emo, look=(.7, .5) if not clap else (.6, -.1), reach={"l": (-.20, -.385), "r": (.17, -.36)})

    def things(c, r):
        x0, y0 = r["hands"]["l"]
        XF.ob.crutch(c, x0 - .02 * m, p["floor"] - .60 * m, m, h=1.0) if hasattr(XF.ob, "crutch") else None
        q.oval(c, x0, y0, .03 * r["h"], .03 * r["h"], "f0c8a6", 1.5)
    act(f, "DOT", "idle", p, t=t, d=1, over=over, after=things)
    bx, by = x + .43 * m, p["floor"] - .47 * m

    def bag(c):
        q.line(c, [(bx - .2 * m, by - .29 * m), (x + .10 * m, p["floor"] - .80 * m)], "8a5426", .035 * m)
        satchel(c, bx, by, m, 0. if empty else 1.)
    f.still.append((p["floor"] + 1, bag))
    return bx, by, m


BOXES = (195, 840, 1190, 1620)


def mail_streak(f, u):
    """he runs along the letterboxes in the stopped second"""
    pts = [(x, PL.downhill(x, -150)) for x in (80, 560, 900, 1200, 1350)]
    f.movers.append((830, lambda c: XF.run_line(c, 0, 0, u, 11, path_=pts, dur=.42)))


def raised_flags(c):
    # The live hill layer paints in front of Dot. Keep poles and flags together behind her.
    for x in (195, 840, 1190, 1620):
        y = PL.downhill(x, -263)
        q.line(c, [(x + 28, y), (x + 28, y - 64)], q.WHITE, 5)
        q.rect(c, x + 25, y - 79, 30, 21, "ff462c")


def c08_bag_is_empty(s):
    t = s.u
    a, b = .62, 1.28
    clock = LP.Clock([(a, b)])
    done = t > a + .42
    with q.Frame(s, clock, snap_at=(1090, 760), extra=dict(flags_behind=True)) as f:
        if done:
            f.still.append((0, raised_flags))
        dot_stands(f, f.wt, done, emo="smile" if t < b + .15 else "shock")
        if a < t < b:
            mail_streak(f, t - a)
            u = min(1., (t - a) / .42)
            x = 20 + 1330 * u
            act(f, "BEN", "sprint" if u<1 else "jog", LP.on_floor(HILL, x, PL.downhill(x, -52)), t=t, d=1, active=True, trail=0)
        elif t >= b:
            act(f, "BEN", "jog" if t < b+.18 else "idle", LP.on_floor(HILL, 1350, PL.downhill(1350, -52)), t=t, d=-1, active=True, over=dict(emo="smile", look=(-.8, -.1)))


def c08_every_morning_one_second(s):
    t = s.u
    with q.Frame(s, extra=dict(flags_behind=True)) as f:
        f.still.append((0, raised_flags))
        p = dot_stands(f, t, True, emo="laugh" if t > .35 else "shock", clap=True)
        k = ease(.9, 1.2, t)
        act(f, "BEN", "idle", LP.on_floor(HILL, 1315, PL.downhill(1315, -58)), t=t, d=-1, active=True, heat=t < 1.2,
            over=lambda p_: dict(emo="happy" if t > 1. else "smile", look=(-.8, 0), reach={"l": (-.24 * k - .13 * (1 - k), -.40 - .42 * k + .03 * math.sin(12 * t) * k), "r": (.13, -.38)}))


cuts("c08_n3", (HILL, c08_dot_slaps_with_letter, V(2040, 690, 640), "medium", False), (HILL, c08_bag_is_empty, V(960, 720, 1400), "full", False),
     (HILL, c08_every_morning_one_second, V(1185, 715, 960), "full", False), cues=[("now her", .35), ("every", .63)])

# ------------------------------------------------------------------ n4: the relay team
TRACK = "track:day"
L8 = 1056
RAIL = 1198


def on(x, y, key=TRACK):
    return LP.on_floor(key, x, y)


def with_baton(name, side="r", ang=.9):
    def paint(c, r):
        r = r.get(name, r) if name in r else r
        x, y = r["hands"][side]
        X.baton(c, x, y, r["h"] * .72, 1 if ang > 0 else -1)
        q.oval(c, x, y, .028 * r["h"], .028 * r["h"], "f2c9a4", max(1, .006 * r["h"]))
    return paint


def rail_kit(c, x, y, m, t):
    """the emergency kit on its trolley: the radio blinks and shouts"""
    q.prop(c, "trolley", x, y, m, "", 0, 1)
    if t % .5 < .28:
        rx, ry = x + .32 * m, y - .78 * m
        q.oval(c, rx + .03 * m, ry + .06 * m, .05 * m, .05 * m, "ff4337", 0, .55)
        for r in (.20, .30, .40):
            c.new_path(); c.arc(rx, ry - .16 * m, r * m, -1.15, .15); c.set_source_rgba(.92, .25, .2, .9); c.set_line_width(.024 * m); c.stroke()


def school_stand(f):
    import lp_crowd as CR
    import lp_sets_track as T
    f.crowd(CR.Seated(TRACK,T.stand_spots(),"race",1))


def c08_waits_for_baton(s):
    t = s.u
    with q.Frame(s) as f:
        school_stand(f)
        duo(f, "baton_pass", ("RELAY1", "BEN"), on(1010, L8), t=t - .95, d=1, active=False, medal=True, faces={"RELAY1": dict(emo="focused"), "BEN": dict(emo="smile")})
        for i, (x, l) in enumerate(((557, 3), (620, 5), (300, 6))):
            go(f, f"LANE{l}", on(x, LP.pt(TRACK, 0, _lz(l))[1]), phase=.2 * i, t0=0.)


def _lz(i):
    import lp_sets_track as T
    return T.lane_z(i)


def c08_radio_shouts(s):
    t = s.u
    s.c.save()
    # Lower the horizon behind the near rail. The radio stays at hand height.
    with q.Frame(s) as f:
        school_stand(f)
        p = on(620, RAIL)
        m = p["scale"] * C.PPM
        f.still.append((RAIL, lambda c: rail_kit(c, p["x"], p["floor"], m, t)))
        act(f, "OMAR", "shout", on(430, RAIL - 6), t=t, d=1, over=dict(look=(.8, .1)))

        def cry(c):
            k = min(1., max(0., (t - .15) / .12))
            if k:
                x, y = p["x"] + 1.05 * m, p["floor"] - 1.38 * m
                c.save(); c.translate(x, y); c.scale(k, k); c.rotate(.03 * math.sin(30 * t))
                pts = []
                for i in range(28):
                    a = math.tau * i / 28
                    r = 1.0 if i % 2 else .80
                    pts.append((.60 * m * r * math.cos(a), .36 * m * r * math.sin(a)))
                q.poly(c, [(-.30 * m, .16 * m), (-.52 * m, .52 * m), (-.12 * m, .26 * m)], "ffffff", 3)
                q.poly(c, pts, "ffffff", 3); q.label(c, "HELP!", 0, -.06 * m, .20 * m, q.CRIM); q.label(c, "HOUSE ON FIRE!", 0, .11 * m, .095 * m, q.INK)
                c.restore()
        f.still.append((RAIL + 1, cry))
        def foreground(fn):
            def paint(c):
                c.save()
                c.translate(0,-262)
                fn(c)
                c.restore()
            return paint
        f.still[:] = [(y,foreground(fn) if y>=RAIL-6 else fn) for y,fn in f.still]
        def grass(c):
            q.rect(c,0,881,2400,230,"7cb760")
            q.rect(c,0,876,2400,6,"fff9ef")
            for x in range(21,1520,79):
                q.line(c,[(x-5,913),(x,921),(x+4,910)],"58994e",2)
        f.still.append((875,grass))
        s.c.translate(0,262)
    s.c.restore()


def c08_one_step_then_rosie(s):
    t = s.u
    with q.Frame(s, LP.Clock([(.32, None)]), snap_at=(1200, 860)) as f:
        school_stand(f)
        go(f, "LANE3", on(470, LP.pt(TRACK, 0, _lz(3))[1]), phase=.3)
        go(f, "LANE5", on(690, LP.pt(TRACK, 0, _lz(5))[1]), phase=.6)
        duo(f, "hand_slap", ("BEN", "ROSIE"), on(1240, L8), t=t - .28, d=1, medal=True, faces={"BEN": dict(emo="smile")}, after=with_baton("BEN", "l"))


cuts("c08_n4", (TRACK, c08_waits_for_baton, V(1050, 793, 1170), "full", False), (TRACK, c08_radio_shouts, V(705, 946, 1020), "medium", False),
     (TRACK, c08_one_step_then_rosie, V(1290, 794, 1260), "full", False), cues=[("the radio", .30), ("you take", .52)])


# ------------------------------------------------------------------ n4b: he walks
def c08_walks_and_comes_last(s):
    t = s.u
    with q.Frame(s) as f:
        school_stand(f)
        for i, (l, x, mv) in enumerate(((2, 2075, "pant"), (4, 2150, "cheer"), (6, 2060, "cheer"))):
            act(f, f"LANE{l}", mv, on(x, LP.pt(TRACK, 0, _lz(l))[1]), t=t + .4 * i, d=-1 if mv == "cheer" else 1, wear=dict(top="803e52") if l==6 else {})
        go(f, "BEN", on(1310, L8), gait="walk", after=with_baton("BEN", "r"), over=lambda p: dict(emo="smile", look=(.5, .1)))
        go(f, "ROSIE", on(970, RAIL), gait="walk", phase=.4, over=lambda p: dict(emo="happy", mouth=.35 + .3 * math.sin(9 * t), look=(.7, -.3), reach={"r": (.225+.087*math.sin(8*t), -.79-.071*math.cos(8*t))}))
        go(f, "OMAR", on(785, RAIL + 14), gait="walk", phase=.1, over=lambda p: dict(emo="happy", mouth=.3 + .3 * math.sin(8 * t + 1), look=(.7, -.3), reach={"r": (.245+.085*math.sin(6.5*t+1), -.775-.07*math.cos(6.5*t+1))}))


CAF = "cafeteria:day"


def c08_omar_frames_photo(s):
    t = s.u
    k = ease(.35, .95, t)
    with q.Frame(s) as f:
        def pennants(c):
            q.line(c,[(193,692),(461,641)],"8b6239",2)
            for i,col in enumerate(("c94b41","e9af36","349487","c94b41","e9af36")):
                x,y=230+46*i,685-8.75*i
                q.poly(c,[(x-18,y+3),(x+18,y-3),(x,y+50)],col,1)
                q.oval(c,x,y+13,6,6,"fff2c8",0)
        f.still.append((1,pennants))
        seat = LP.seat(CAF, "t1_far1")
        m = seat["ppm"]
        x, y = 600, 815 - 60 * (1 - k)
        S = m * 1.55

        def hands(p):
            H = C.height("OMAR", m / C.PPM)
            return dict(emo="happy" if t > .9 else "smile", look=(.65, .55), blink=1. if 1.5 < t < 1.64 else 0., mouth=.35 if t > .9 else .1, reach={"r": ((x - .20 * S * 1.25 - seat["x"]) / H, (y + .06 * S - seat["floor"]) / H)})
        f.seat("OMAR", "table_talk", "t1_far1", 1, over=hands, wear=dict(pack=False))

        def photo(c):
            q.poly(c, [(x + .10 * S, y + .02 * S), (x + .30 * S, y + .20 * S), (x + .22 * S, y + .20 * S)], "7a4a2c", 2)
            import motionqa as MQ
            rec, MQ._rec = MQ._rec, None                                  # Omar inside the picture is a picture
            try:
                q.prop(c, "photo", x, y, S * 1.25, "omar")
            finally:
                MQ._rec = rec
        f.still.append((1300, photo))


cuts("c08_n4b", (TRACK, c08_walks_and_comes_last, V(1500, 802, 1610), "wide", False), (CAF, c08_omar_frames_photo, V(507, 785, 535), "medium", False), cues=[("omar", .62)])

# ------------------------------------------------------------------ n5: lunch at the fountain
SQ = "square:stop"


def violinist(f, live):
    t = f.wt if live else .4
    p = D.g(SQ, -4., 7.)

    def pose(p_):
        return dict(emo="relief", blink=1., face_roll=.14, reach={"l": (.30, -.665), "r": (.10 + .07 * math.sin(5 * t), -.60 + .05 * math.sin(5 * t))}, elbows={"r": (-.16, -.50)})

    def violin(c, r):
        h = r["h"]
        a, b = r["collar"]
        lx, ly = r["hands"]["l"]
        x0, y0 = a + .05 * h, b + .015 * h
        ang = math.atan2(ly - y0, lx - x0)
        c.save(); c.translate(x0, y0); c.rotate(ang)
        L = math.hypot(lx - x0, ly - y0)
        q.line(c, [(.12 * h, 0), (L + .05 * h, 0)], q.INK, .026 * h); q.line(c, [(.12 * h, 0), (L + .05 * h, 0)], "5a3520", .016 * h)
        q.oval(c, .05 * h, 0, .058 * h, .044 * h, "b5622c", max(1, .007 * h)); q.oval(c, .135 * h, 0, .046 * h, .036 * h, "b5622c", max(1, .007 * h)); q.oval(c, .095 * h, 0, .040 * h, .026 * h, "b5622c", 0)
        c.restore()
        bx, by = r["hands"]["r"]
        tx, ty = x0 + .11 * h, y0 - .03 * h
        k = (.42 * h) / max(1., math.hypot(tx - bx, ty - by))
        q.line(c, [(bx, by), (bx + (tx - bx) * k, by + (ty - by) * k)], "6b4226", .012 * h)
        q.oval(c, bx, by, .026 * h, .026 * h, "e2ae88", 1)
    act(f, "X55:elder:m", "idle", p, t=t, d=1, over=pose, after=violin)


def city(f, live=False):
    """the people of the square: they hang, or live when the world does"""
    violinist(f, live)
    for name, mv, xm, z, d, ph in (("X33:adult:m", "walk", 8.2, 10.8, -1, .3), ("X41:adult:f", "walk", 5.6, 11.4, -1, .8), ("X78:kid:m", "run", -2.6, 11.8, 1, .2)):
        p = D.g(SQ, xm, z)
        if live:
            go(f, name, p, t0=0., d=d, gait=mv, phase=ph)
        else:
            act(f, name, mv, p, t=ph, d=d)


def laps(f, name, t, a0=0., w=1.15, sandwich=False, **over):
    """round the fountain: feet at the speed of the stride"""
    a = w * t + a0
    r = 3.05
    xm, zz = r * math.cos(a), 8.35 + 2.45 * math.sin(a)
    vx = -math.sin(a)
    d = 1 if vx >= 0 else -1
    act(f, name, "run", D.g(SQ, xm, zz), t=t, d=d, active=True, over=lambda p: {**dict(emo="happy", motion_yaw=d * (.35 + .95 * abs(vx)) if abs(vx) < .9 else p["motion_yaw"]), **over})


def spot(name):
    a = LP.seat(SQ, name)
    return dict(x=a["x"], floor=a["floor"], scale=a["ppm"] / C.PPM, hip=(a["floor"] - a["y"]) / a["ppm"])


def bite_at(f, name, t, period=1.5, seat="bench", d=-1, talk=False, emo=None, laugh=None, **more):
    """sits on the bench, the sandwich goes to the mouth and back"""
    v = (t % period) / period
    up = ease(.10, .32, v) - ease(.50, .72, v)
    chew = v > .45 or t > period
    side = "l" if d < 0 else "r"
    n = int(t / period + .52)

    def over(p):
        o = dict(emo=emo or ("relief" if up > .8 else "happy"), mouth=.55 * up if up > .3 else (.10 + .10 * math.sin(16 * t) if chew else .05), look=(d * .7, 0),
                 reach={side: (d * (.16 - .03 * up), -.42 - .175 * up), ("r" if side == "l" else "l"): (-d * .13, -.33)}, **more)
        if talk:
            o.pop("mouth")
        if laugh is not None:
            o["mouth"] = laugh
        return o

    def food(c, r):
        x, y = r["hands"][side]
        h = r["h"]
        XF.ob.sandwich(c, x + d * .015 * h, y - .005 * h, h * .78, d=-d, bite=min(.6, .2 * n))
        q.oval(c, x, y, .030 * h, .028 * h, "f2c9a4", max(1, .006 * h))
    p = spot(seat)
    act(f, name, "sofa", p, seat=p["hip"], t=0., d=d, active=True, over=over, after=food, mouth=talk)


def c08_lunch_at_fountain(s):
    t = s.u
    with q.Frame(s, extra=dict(eye=True)) as f:
        city(f)
        laps(f, "BEN", t, a0=-3.06, w=.96)
        bite_at(f, "ROSIE", t)


def c08_one_runs_one_eats(s):
    t = s.u
    with q.Frame(s, extra=dict(eye=True)) as f:
        city(f)
        act(f, "BEN", "jog", D.g(SQ,2.45,5.75), t=t, d=1, active=True, over=dict(emo="happy"))
        bite_at(f, "ROSIE", t + .1, emo="happy" if t < 1.2 else None)


def c08_swap_sandwich(s):
    t = s.u
    T = .80

    def food(c, r):
        who = "ROSIE" if t < T else "BEN"
        a = r[who]
        x, y = a["hands"]["l" if who == "ROSIE" else "r"]
        h = a["h"]
        XF.ob.sandwich(c, x, y - .01 * h, h * .74, d=1, bite=.4)
    with q.Frame(s, extra=dict(eye=True)) as f:
        city(f)
        duo(f, "hand_slap", ("BEN", "ROSIE"), D.g(SQ, .55, 5.35), t=t - (T - .75), d=1, medal=True, faces={"BEN": dict(emo="happy"), "ROSIE": dict(emo="happy")}, after=food)


cuts("c08_n5", (SQ, c08_lunch_at_fountain, V(1230, 760, 1900), "wide", False), (SQ, c08_one_runs_one_eats, V(1640, 800, 1060), "full", False),
     (SQ, c08_swap_sandwich, V(1330, 850, 1080), "full", False), cues=[("one runs", .45), ("you swap", .70)])


def pair_at_bench(f, t, ben, rosie, rosie_x=2.55):
    bite_at(f, "BEN", **ben)
    act(f, "ROSIE", "jog", D.g(SQ, rosie_x, 5.75), t=t, d=1, active=True, over=rosie)


def c08_both_laugh(s):
    t = s.u
    laugh = lambda ph: .45 + .35 * abs(math.sin(8.5 * t + ph))
    with q.Frame(s, extra=dict(eye=True)) as f:
        city(f)
        pair_at_bench(f, t, dict(t=1.12, emo="laugh", laugh=laugh(0.)), dict(emo="laugh", mouth=laugh(1.), look=(.7, .1)))


def c08_rosie_by_pigeon(s):
    t = s.u
    with q.Frame(s, extra=dict(eye=True)) as f:
        city(f)
        k = ease(.9, 1.2, t)
        act(f, "ROSIE", "jog", LP.on_floor(SQ, 1530, 1090), t=t, d=1, active=True, over=dict(emo="surprised" if k < .5 else "smile", look=(.8 - .3 * k, .75 - .8 * k)), bubble=-1)


def c08_ben_mouth_full(s):
    t = s.u
    with q.Frame(s, extra=dict(eye=True)) as f:
        city(f)
        act(f,"ROSIE","jog",D.g(SQ,2.45,5.75),t=t,d=1,active=True,
            over=dict(emo="smile",look=(.85,.05)))
        bite_at(f, "BEN", 1.15, talk=True, emo="smile", seat="bench", fx={"blush"})


cuts("c08_n6", (SQ, c08_both_laugh, V(1740, 800, 860), "full", False))
cuts("c08_r1", (SQ, c08_rosie_by_pigeon, V(1620, 930, 730), "medium", True))
cuts("c08_b1", (SQ, c08_ben_mouth_full, V(1725, 823, 770), "medium", False))
STOPS = 2.35  # hold her gaze, keep stepping until the snap


def c08_both_stop(s):
    t = s.u
    with q.Frame(s, extra=dict(eye=True)) as f:
        city(f)
        k = ease(STOPS - .15, STOPS + .12, t)
        see = dict(emo="smile", look=(-.75, 0))
        bite_at(f, "BEN", 1.14, emo="smile")
        p = D.g(SQ, 2.45, 5.75)
        act(f, "ROSIE", "jog", p, t=t, d=1, active=True, over=dict(emo="happy" if k < .5 else "smile", look=(.75, 0) if t < 1.2 or k > .5 else (.1, 0)))


def c08_world_goes_on(s):
    t = s.u
    with q.Frame(s, LP.Clock([(-1., .45)]), snap_at=(1200, 700), extra=dict(eye=True, takeoff=.02)) as f:
        city(f, True)
        bite_at(f, "BEN", 1.14, emo="smile" if t < .8 else "laugh")
        act(f, "ROSIE", "jog" if t < .45 else "idle", D.g(SQ, 2.45, 5.75), t=t + 95 / 30, d=1, active=True, over=dict(emo="smile" if t < .8 else "happy", look=(.75, 0) if t < .9 else (.6, -.6)))


cuts("c08_n7", (SQ, c08_both_stop, V(1680, 810, 1040), "full", False), (SQ, c08_world_goes_on, V(1240, 740, 1960), "wide", False), cues=[("if nobody", .58)])

# ------------------------------------------------------------------ meant like this
NEW_TIME |= {"c08_n5_03", "c08_n4_03"}                                  # "after every bite": another lap, another swap
WAIVE["TEXT_OUT"] = {"c08_n4_01"}                                      # the medal swings in one frame
WAIVE["HEAD_EDGE"] = {"c08_n2_02", "c08_n4_03", "c08_n5_03"}            # they walk or run into / out of the picture
WAIVE["HANDS_LOW"] = {"c08_n2_02"}                                      # one arm in the sling, the other on the chair
WAIVE["FEET_OFF_FLOOR"] = {"c08_n4b_01"}                                # the others have finished and stand behind the line
WAIVE["ARM_DIR"] = {"c08_n5_03", "c08_n4_01", "c08_n4_03"}                           # the hand is stretched back for baton / slap
WAIVE["CUT_JUMP"] = {"c08_n5_03"}                                       # same reason as NEW_TIME: some laps later

MOVE["c08_ben_mouth_full"] = lambda k,s,u: dict(k,cx=1725,cy=823,z=1920/770*(1+.022*u))
MOVE["c08_mom_at_the_window"] = lambda k,s,u: dict(k,cx=1745,cy=590,z=1920/1430*(1+.013*u))
MOVE["c08_dad_brings_a_chair"] = lambda k,s,u: dict(k,cx=1680,cy=586,z=1920/1450*(1+.01*u))


def overlay(c,shot,u,t,camera):
    if shot.action == "c08_ben_mouth_full":
        x,y,r = D.LAST["BEN"]
        D.bubble(c,shot,t,camera,at=(1160,101),tip=CM.world_to_screen(camera,x-.86*r,y+.5*r))
