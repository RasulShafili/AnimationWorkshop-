"""c04 THE TURN (rzC1): the live ranking test, Dad films, Ben behind the fence 2 m away, the sad puff, one spark, the laughing
stand, number forty, the captaincy gone, Dad lowers the phone, Blaze alone at night, Ben says nothing.
Continuity: Blaze stands at (-2.2, 6.5), Ben behind the fence at (-.9, 8.4) = 2.3 m; Dad front row, seat at 2.2 m. The arena stays
the same day until c04_n6. At night Ben stands far outside his circle (>= 5 m), so the fire works."""
import math
import random
from functools import lru_cache
import cairo
import rz_sets_campus as campus

import rz_kit as KT
import rz_fx as F
import rz_moves as M
import rz_cast as K
import rz_sets as RS
import rz_core as RC
import sets as S
import is_action as AX
from rz_kit import B, P, A, walk, sit, seg, lerp, eout, ease, clamp, cue, cue_u, since, FR, XY

A1 = "arena+withcrowd"                                            # before Ben brings the cart
AR, AN, MH, HB = "arena+withcrowd+withcapes", "arena:night", "main_hall", "main_hall+board"
HW = "hallway"
AIR = set()
WAIVE = {"ELBOW": {"c04_smoking"},                              # he shakes his burnt hands
         "HEAD_EDGE": {"c04_walks_off"}}                        # he walks out of the picture
INSERTS = {"c04_live", "c04_captain", "c04_puff"}
NO_NEAR = {"c04_live", "c04_captain"}
BZ, BEN = (-2.2, 6.5), (-.9, 8.4)

CUTS = [
    ("c04_n1", [B(A1, 1200, 640, 1.0, "c04_arena", "wide"),
                B("academy", 1200, 675, .82, "c04_live", "wide")], [("live", .5, -.12)]),
    ("c04_n2", [B(A1, 900, 790, 1.5, "c04_blaze_walks", "wide"),
                B(A1, *FR(A1, -2.2, 4.4, 1.6, "medium", dx=.2), "c04_number_one", "medium"),
                B(A1, 1370, 690, 3.3, "c04_dad", "medium")], [("he", .24, -.1), ("his", .68, -.1)]),
    ("c04_n3", [B(AR, 1105, 810, 2.15, "c04_fence", "wide"),
                B(AR, 960, 830, 1.55, "c04_two_metres", "wide"),
                B(AR, *FR(AR, -.9, 8.4, 1.4, "close"), "c04_didnt_think", "medium")], [("two", .48, -.1), ("you", .75, -.1)]),
    ("c04_n4", [B(AR, 1020, 760, 1.55, "c04_windup", "wide"),
                B(AR, 1100, 800, 2.3, "c04_puff", "medium"),
                B(AR, *FR(AR, -2.2, 4.4, 1.6, "medium", dx=.1), "c04_dragon", "medium")], [("a", .38, -.12, 1), ("like", .74, -.1)]),
    ("c04_n5", [B(AR, 1020, 780, 1.7, "c04_spark", "wide"),
                B(AR, 1700, 715, 4.0, "c04_one_laughs", "medium"),
                B(AR, 1130, 740, 1.45, "c04_all_laugh", "wide")], [("somebody", .45, -.1), ("then", .68, -.1)]),
    ("c04_n6", [B(HB, 1200, 640, 1.04, "c04_forty", "wide"),
                B(HB, 1200, 675, .84, "c04_captain", "wide"),
                B("arena", 1370, 690, 3.3, "c04_dad_stops", "medium")], [("he", .5, -.1), ("his", .76, -.1)]),
    ("c04_n7", [B(AN, 1200, 690, .9, "c04_night", "wide"),
                B(AN, 1090, 800, 1.6, "c04_throws", "wide"),
                B(AN, *FR(AN, -2.2, 4.4, 1.6, "medium"), "c04_smoking", "medium"),
                B(AN, 1250, 740, 1.2, "c04_bigger", "wide"),
                B(AN, 1200, 760, 1.15, "c04_redder", "wide")], [("he", .33, -.1), ("until", .5, -.05), ("the", .7, -.1, 1), ("and", .88, -.05)]),
    ("c04_n8", [B(AN, 1250, 780, 1.15, "c04_ben_sees", "wide"),
                B(AN, *FR(AN, .5, 3.1, 1.4, "close"), "c04_nothing", "medium")], [("you", .6, -.1, 1)]),
    ("c04_n9", [B(AN, 1100, 780, 1.1, "c04_walks_off", "wide"),
                B("home_street:night", 1200, 780, 1.35, "c04_wont_be_last", "wide")], [("it", .68, -.1)]),
]

KT.CAM.update({
    "c04_arena": dict(z=(1.15, 1.), curve="ease"),
    "c04_live": dict(z=(1., 1.05), curve="lin"),
    "c04_blaze_walks": dict(z=(1., 1.08), curve="lin"),
    "c04_number_one": dict(z=(.84, .92), curve="ease"),
    "c04_dad": dict(z=(1., 1.14), curve="lin"),
    "c04_fence": dict(z=(1., 1.08), curve="lin"),
    "c04_two_metres": dict(z=(1.12, 1.), curve="ease"),
    "c04_didnt_think": dict(z=(.86, 1.0), curve="whip"),
    "c04_windup": dict(z=(1., 1.14), curve="lin"),
    "c04_puff": dict(z=(1., 1.08), curve="lin"),
    "c04_dragon": dict(z=(.86, .92), curve="lin"),
    "c04_one_laughs": dict(z=(1., 1.08), curve="lin"),
    "c04_all_laugh": dict(z=(1.2, 1.), curve="ease"),
    "c04_forty": dict(z=(1., .98), y=(0, 0), curve="ease"),
    "c04_dad_stops": dict(z=(1., 1.12), curve="lin"),
    "c04_night": dict(z=(1., 1.14), curve="ease"),
    "c04_smoking": dict(z=(.9, .98), curve="lin"),
    "c04_bigger": dict(z=(1., 1.05), curve="lin"),
    "c04_redder": dict(z=(1.15, 1.), curve="ease"),
    "c04_nothing": dict(z=(.88, 1.0), curve="ease"),
    "c04_walks_off": dict(z=(1., .97), curve="lin"),
    "c04_wont_be_last": dict(z=(1.1, 1.), curve="ease"),
})


# ------------------------------------------------------------------ the arena
def crowd(k, mood="idle", amp=1.):
    """live people in the first rows of the stand in front of the (slightly breathing) plate crowd; everybody looks at the lane."""
    st = k.st
    c = k.c
    KT.blit(c, st, "crowd", 0, 2.2 * math.sin(k.t * 3.1) * amp)


def dad_xy(k):
    q = RS.marks(k.st)["front_row"]["dad"]                      # (x, seat y, floor y, px height of a 1.4 m kid)
    return q[0], q[2]


def base(k, mood="idle", ben=None, laughing=0., screen=None):
    """what is in every arena day shot: crowd, rows of live kids, Dad, the big screen."""
    crowd(k, mood, 1. + 2 * laughing)
    stand_kids(k, laughing)
    big_screen(k, screen)


def stand_kids(k, laughing=0.):
    """sprites in two loose rows on the walkway in front of the stand; laughing 0..1 = how many of them laugh already."""
    st = k.st
    x0, y0 = dad_xy(k)
    h = RS.marks(st)["front_row"]["dad"][3]
    i = 0
    for row, (dy, s_, xs) in enumerate(((-34, .93, range(300, 1960, 92)), (0, 1., range(250, 1960, 101)))):
        for x in xs:
            i += 1
            xx = x + 17 * math.sin(i * 7.3)
            if row == 1 and abs(xx - x0) < 105 or row == 0 and abs(xx - x0) < 46:
                continue
            order = (math.sin(i * 12.9) * .5 + .5) * .75 + .25 * abs(xx - 1330) / 1000
            lf = laughing > order
            d = 1 if xx < 900 else -1
            KT.spr(k.c, i, "laugh" if lf else "watch", xx, y0 + dy + (3 * math.sin(k.t * 9 + i) if lf else 1.2 * math.sin(k.t * 2 + i)), h * s_ * (.94 + .1 * math.sin(i * 5)), k.t * (1.5 if lf else .5) + i * .37, d)


def big_screen(k, what=None):
    """the screen in the arena shows the live channel."""
    c = k.c
    x, y, w, h = RS.marks(k.st)["rects"]["screen"]
    KT.rrect(c, x, y, w, h, 3, "3a2a78")
    if what == "live" or what is None:
        KT.text(c, "RANKING TEST", x + w / 2, y + h * .42, h * .24, "ffffff", maxw=w * .86)
        KT.text(c, "LANE 1: BLAZE", x + w / 2, y + h * .74, h * .17, "ffd76a", maxw=w * .8)
        on = .5 + .5 * math.sin(k.t * 6) > .35
        KT.rrect(c, x + 8, y + 7, w * .2, h * .2, 4, "e23b3b"); KT.text(c, "LIVE", x + 8 + w * .1, y + 7 + h * .1, h * .14, "ffffff")
        if on:
            KT.I.ell(c, x + w - 16, y + 16, 6, 6); K._rgb(c, "ff4a3a"); c.fill()
    else:
        KT.text(c, what, x + w / 2, y + h / 2, h * .5, "ffd76a", maxw=w * .9)


def dad(k, move="film_phone", **kw):
    x, y = dad_xy(k)
    s = RS.marks(k.st)["front_row"]["dad"][3] / KT.H("BEN", 1.)
    P(k, "DAD", move, x, y, -1, s=s / KT.sc(k, y), depth=y - 1, **kw)


def ben_fence(k, over=None, d=-1, move="idle", after=None):
    """Ben behind the fence next to the cape cart (fence rails are drawn over him)."""
    x, y = XY(k.st, *BEN)
    P(k, "BEN", move, x, y, d, over=over, after=after)
    return x, y


def blaze(k, move="idle", over=None, d=1, at=BZ, **kw):
    x, y = XY(k.st, *at)
    P(k, "BLAZE", move, x, y, d, over=over, **kw)
    return x, y, RS.ppm(k.st, y)


def arena(k):
    """test day: the full stand, the teacher checks the empty lane."""
    base(k)
    dad(k, move="idle", over=dict(emo="smile", look=(-.6, 0)))
    x, y = XY(k.st, .8, 6.6)
    walk(k, "TEACHER", x, y, -1, emo="neutral")


@lru_cache(maxsize=1)
def plate(stage):
    return cairo.ImageSurface.create_from_png(str(S._meta(stage)[0]/"comp.png"))


def live(k):
    """insert: the school channel on a phone: LIVE, the lane, hearts, the viewer number climbing."""
    c = k.c
    RC.grad(c, 0, 0, 2400, 1350, "8f7fe0", "5a48b0")
    for i in range(60):
        F.star(c, (i * 433) % 2400, (i * 271) % 1350, 12, "a596ee")
    KT.rrect(c, 330, 165, 1760, 1050, 80, "1c1530", None, a=.35)
    KT.rrect(c, 300, 130, 1760, 1050, 80, "2c2558", KT.INK, 9)
    X, Y, W, H = 370, 195, 1620, 920
    c.save(); KT.I.rrect(c, X, Y, W, H, 26); c.clip()
    RC.grad(c, X, Y, W, H, "9ab8ff", "dfe8ff")
    c.save()
    c.translate(X-120,Y+25)
    c.scale(.78,.78)
    c.set_source_surface(plate("arena"),0,0); c.paint()
    KT.blit(c,A1,"crowd",0,2*math.sin(k.t*3))
    c.restore()
    KT.rrect(c, X, Y + 640, W, 300, 0, "cf8574")
    for i in range(5):
        K._line(c, [(X + 200 + i * 330, Y + 640), (X - 60 + i * 440, Y + H)], "f4d9cf", 9)
    c.restore()
    p = M.hands_hips(k.t, 1, "BLAZE")
    KT.act(k, "BLAZE", X + W * .5, Y + H - 30, p, 1.52)
    KT.rrect(c, X + 40, Y + 40, 250, 96, 20, "e23b3b", KT.INK, 5)
    if math.sin(k.t * 7) > -.4:
        KT.I.ell(c, X + 86, Y + 88, 19, 19); K._rgb(c, "ffffff"); c.fill()
    KT.text(c, "LIVE", X + 190, Y + 88, 66, "ffffff")
    KT.rrect(c, X + 1210, Y + 40, 370, 96, 20, "1c1530", None, a=.75)
    KT.text(c, f"{int(2100 + 900 * k.u):,} watching", X + 1395, Y + 88, 46, "ffffff", maxw=330)
    KT.rrect(c, X, Y + H - 120, W, 120, 0, "3a2a78", None, a=.92)
    KT.text(c, "HERO SCHOOL TV", X + 50, Y + H - 60, 62, "ffd76a", "l"); KT.text(c, "RANKING TEST", X + W - 50, Y + H - 60, 62, "ffffff", "r")
    for i in range(9):
        q = (k.t * .5 + i * .23) % 1
        hx, hy = X + W - 120 + 50 * math.sin(i * 2 + q * 5), Y + H - 160 - 560 * q
        r = 26
        c.new_path(); c.move_to(hx, hy + r); c.curve_to(hx - 1.6 * r, hy - .1 * r, hx - .8 * r, hy - 1.2 * r, hx, hy - .4 * r); c.curve_to(hx + .8 * r, hy - 1.2 * r, hx + 1.6 * r, hy - .1 * r, hx, hy + r)
        K._rgb(c, ("ff5a8c", "ffd76a", "ffffff")[i % 3], .9 * (1 - q)); c.fill()


def blaze_walks(k):
    """Blaze walks out to his lane, one arm up; the stand claps."""
    base(k)
    dad(k)
    x, y = XY(k.st, *BZ)
    walk(k, "BLAZE", x, y, 1, t1=k.dur - .05, to=True, emo="confident")


def medal(c, x, y, r):
    """a gold medal with a 1 on it: one for every year."""
    for s_ in (-1, 1):
        K._poly(c, [(x + s_ * .15 * r, y - .7 * r), (x + s_ * .95 * r, y - 2.3 * r), (x + s_ * .25 * r, y - 2.3 * r), (x - s_ * .35 * r, y - .8 * r)], "d63b44", KT.INK, 2.5)
    KT.I.ell(c, x, y, r, r); K._rgb(c, "ffcf3a"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(3); c.stroke()
    KT.I.ell(c, x, y, r * .74, r * .74); K._rgb(c, "e9a020"); c.set_line_width(2.5); c.stroke()
    KT.text(c, "1", x, y, r * 1.25, "7a4a10")


def number_one(k):
    """close: he shows the camera his ONE finger, small flame on it; three gold stars pop up (three years)."""
    crowd(k)
    stand_kids(k)
    big_screen(k)
    x, y = XY(k.st, -2.2, 4.4)
    f = eout(seg(k.u, .1, .4))
    p = M._base(1, .3, emo="confident", look=(.2, 0), reach={"r": (lerp(.13, .25, f), lerp(-.36, -.70, f)), "l": (-.125, -.36)})

    def fire(r):
        h = r["h"]
        hx, hy = r["hands"]["r"]
        KT.halo(k.c, hx, hy - .1 * h, .22 * h, .22 * h, "ff9a3a", .55 * f)
        F.flame(k.c, hx, hy - .01 * h, k.t, .32 * h * f + 1, 0)
        M._hand(k.c, "BLAZE", r, "r")
        t3 = since(k, "three")
        if t3 > -.18:
            pq = eout(seg(t3, -.18, .02))
            KT.rrect(k.c, x + .300 * h, y - .885 * h, .44 * h * pq, .165 * h, .03 * h, "4a3a98", "ffd76a", 4)      # the medals sit on a plate
        for i in range(3):
            q = seg(t3, -.1 + i * .22, .12 + i * .22)
            if q > 0:
                medal(k.c, x + (.385 + .132 * i) * h, y - .80 * h, .052 * h * (q + .35 * math.sin(math.pi * q)))
    A(k, "BLAZE", p, x, y, after=fire)


def dad_films(k):
    """front row: Dad films with a proud grin."""
    base(k)
    dad(k, over=dict(emo="smile", mouth=.4, look=(-.7, 0)))
    k.post.append(lambda: rec_dot(k))


def rec_dot(k):
    x, y = dad_xy(k)
    m = RS.marks(k.st)["front_row"]["dad"][3] * 1.25
    if math.sin(k.t * 7) > -.2:
        KT.I.ell(k.c, x - .235 * m, y - .865 * m, 2.6, 2.6); K._rgb(k.c, "ff3a3a"); k.c.fill()


def fence_shot(k):
    """you stand behind the fence, folding clean capes."""
    base(k)
    dad(k)
    ben_fence(k, over=dict(emo="smile", look=(.4, .4)), d=1, move="fold_cape")
    blaze(k, over=dict(emo="confident"))


def two_metres(k):
    """the circle on the floor: his lane start is well inside it. An arrow with 2 m between their feet."""
    base(k)
    dad(k)
    bx, by = XY(k.st, *BEN)
    KT.ring(k, bx, by, .55 + .2 * math.sin(k.t * 6), r=3 * eout(seg(k.u, 0, .45)) + .01)
    ben_fence(k, over=dict(emo="neutral", look=(.4, .4)), d=1, move="fold_cape")
    x, y, m = blaze(k, "fireball", t=.35 + .3 * math.sin(k.u * 2), mode="fail", props=False, over=dict(emo="confident"))
    q = eout(seg(k.u, .35, .7))
    if q > 0:
        a, b = (x + 34, y - 4), lerp((x + 34, y - 4), (bx - 14, by + 2), q)

        def arrow():
            K._line(k.c, [a, b], KT.INK, 11); K._line(k.c, [a, b], "ffd23a", 6)
            if q > .9:
                mx, my = lerp(a, b, .5)
                KT.rrect(k.c, mx - 34, my - 21, 68, 40, 10, "ffd23a", KT.INK, 3); KT.text(k.c, "2 m", mx, my - 1, 28, "2c2558")
        k.post.append(arrow)


def didnt_think(k):
    """close: his eyes go to the lane, wide."""
    base(k)
    q = seg(k.u, .25, .4)
    ben_fence(k, over=dict(emo="neutral" if q < .5 else "shock", look=(lerp(.2, -.9, q), .1), fx={"sweat"} if q > .5 else set(), mouth=.15 if q > .5 else 0.), d=-1)


def windup(k):
    """the biggest fireball of his life: wind-up, the orb swells, the stand leans in; then the throw (the cut is on it)."""
    base(k)
    dad(k)
    x, y, m = blaze(k, "fireball", t=min(k.u / max(.1, k.dur) * 1.04, 1.03), mode="fail", props=False)
    ben_fence(k, over=dict(emo="scared", look=(-.8, 0)), d=-1)
    gr = seg(k.p, .1, .9)
    for i in range(14):                                          # sparks rush to his hand and go out before they get there: nothing catches
        q = (k.t * 1.8 + i * .071) % 1
        a = i * 2.4
        r = (1.05 - .75 * q) * .85 * m
        hx, hy = x - .22 * m, y - .92 * m
        k.post.append(lambda a=a, r=r, q=q, hx=hx, hy=hy: F.star(k.c, hx + r * math.cos(a), hy + r * .8 * math.sin(a), (5 + 7 * gr) * (1 - q), "ffb52e"))
    KT.halo(k.c, x, y - 4, (.5 + .5 * gr) * m, .12 * m, "fff0c8", .5 * gr)
    for j in range(6):                                           # dust lifts round his feet
        q = (k.t * 1.4 + j * .17) % 1
        KT.halo(k.c, x + (j - 2.5) * .22 * m, y - 8 - 60 * q * gr, 26 + 20 * q, 16 + 12 * q, "f3d9c8", .55 * (1 - q) * gr)


def puff_cloud(k, x, y, s, u):
    c=k.c
    rr=s*(.08+.27*eout(u))
    c.push_group()
    for edge,col in ((.038*s,"635b78"),(0,"cbc8d9")):
        for j in range(6):
            a=j*math.tau/6+.42*u
            bx,by=x+.8*rr*math.cos(a),y+.54*rr*math.sin(a)
            KT.I.ell(c,bx,by,rr*.72+edge,rr*.68+edge)
            K._rgb(c,col); c.fill()
        KT.I.ell(c,x,y,rr,rr*.78); K._rgb(c,col); c.fill()
    K._line(c,[(x-.85*rr,y-.45*rr),(x-.62*rr,y-.71*rr),(x-.33*rr,y-.72*rr)],"faf9ff",.13*rr)
    c.pop_group_to_source(); c.paint_with_alpha(1-seg(u,.65,1))


def puff(k):
    """… pff. A small grey cloud leaves his hand and hangs there; he stares at it."""
    base(k)
    dad(k)
    x, y, m = blaze(k, "fireball", t=1.05 + k.u * .75, mode="fail", props=False)
    ben_fence(k, over=dict(emo="shock", look=(-.8, 0)), d=-1)
    u = clamp((k.u - .02) / 2.4)
    def cloud():
        hx,hy = k.rigs["BLAZE"]["hands"][KT.lead(1)[1]]
        a=seg(u,0,.22)
        puff_cloud(k,lerp(hx,x+.58*m,a)+.40*eout(u)*m,lerp(hy,y-1.04*m,a)-.55*u*m,.5*m,u)
    k.post.append(cloud)
    bx, by = XY(k.st, *BEN)
    KT.ring(k, bx, by, math.exp(-1.8 * k.u))


def dragon(k):
    """close: a last curl of smoke comes out of his nostrils, like a sad dragon."""
    crowd(k)
    stand_kids(k)
    x, y = XY(k.st, -2.2, 4.4)
    p = M._base(1, .55, emo="sad", look=(.5, .6), reach={"r": (.20, -.50), "l": (-.125, -.36)}, lean=.02)

    def nose(r):
        hx, hy, R = r["head"]
        for j in range(4):                                       # small round clouds, one after the other
            q = (k.t * .55 + j * .25) % 1
            X, Y = hx + (.72 + 1.15 * q) * R, hy + .42 * R - .70 * R * q * q + .05 * R * math.sin(q * 8 + j)
            rr, al = (.07 + .17 * q) * R, min(1, 2.2 * (1 - q)) * seg(k.u, .05, .25)
            blobs = [(X + rr * .75 * math.cos(a_), Y + rr * .55 * math.sin(a_), rr * .72) for a_ in (.3, 2.0, 3.6, 5.0)] + [(X, Y, rr)]
            for grow_, col in ((.012 * R, "6f6a80"), (0, "c9c5d4")):
                for bx, by, br in blobs:
                    KT.I.ell(k.c, bx, by, br + grow_, br * .9 + grow_); K._rgb(k.c, col, al); k.c.fill()
    A(k, "BLAZE", p, x, y, after=nose)


def spark(k):
    """again, with everything he has: tick. One spark, it drops on the floor and is gone."""
    base(k)
    dad(k)
    t = clamp(k.u * .95 + .25, 0, 1.06) if k.u < .95 else 1.06 + (k.u - .95) * .8
    x, y, m = blaze(k, "fireball", t=t, mode="fail", props=False)
    ben_fence(k, over=dict(emo="sad", look=(-.8, 0)), d=-1)
    ui = k.u - .88
    if 0 < ui < 1.1:
        q = ui / .8
        sx, sy = x + (.50 + .55 * min(q, 1)) * m, y - 1.05 * m - .20 * m * math.sin(math.pi * min(q, 1)) + 1.05 * m * min(q, 1) ** 2
        if q < 1:
            k.post.append(lambda: (KT.halo(k.c, sx, sy, 34, 34, "ffb52e", .8), F.star(k.c, sx, sy, 13 + 4 * math.sin(k.t * 40), "fff3b8")))
        else:
            k.post.append(lambda: KT.halo(k.c, sx, y - 6, 26, 12, "9a96a4", 1.1 - ui))


@lru_cache(maxsize=3)
def audience(close, amused=True):
    # Replay the arena seating seed. Leave the occupied walkway clear.
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,2400,1000)
    c=cairo.Context(sf)
    rng=random.Random(5)
    with campus.AR.on():
        for row in reversed(range(campus.AR_ROWS)):
            z,h=campus.row_zh(row)
            xm=-25.6
            while xm<25.6:
                x,y=RC.K.pt(xm,h,z)
                if abs(abs(xm)-8.3)>=.85 and rng.random()<.88 and not(row==0 and abs(xm-2.2)<.9) and -60<x<2460:
                    face=rng.uniform(-.25,.25)
                    ht=rng.uniform(1.52,1.78)
                    pix=RC.K.pz(z)*ht/1.71
                    c.save()
                    if row<2 and 1330<x<1990:
                        c.rectangle(0,0,0,0); c.clip()
                    state=rng.getstate()
                    RC.kid(c,xm,z,rng,"sit",hm=ht,face=face,h0=h)
                    if not amused:
                        c.restore()
                        xm+=.62
                        continue
                    tail=rng.getstate()
                    rng.setstate(state); rng.choice(RC.KID_TOPS); rng.choice(RC.KID_PANTS)
                    r=.285*pix
                    xx,yy=x+face*.02*pix,y-1.09*pix
                    RC.head_s(c,xx,yy,r,rng,face,eyes=False)
                    rng.setstate(tail)
                    xx+=face*.3*r
                    for d in (-1,1):
                        ex=xx+d*.36*r
                        K._line(c,[(ex-.17*r,yy+.2*r),(ex,yy+.045*r),(ex+.17*r,yy+.2*r)],"45213a",.095*r)
                    KT.I.ell(c,xx,yy+.54*r,.27*r,.235*r); K._rgb(c,"582139"); c.fill()
                    KT.I.ell(c,xx,yy+.65*r,.17*r,.08*r); K._rgb(c,"ff8b90"); c.fill()
                    c.restore()
                xm+=.62
    return sf


def laughing_stand(k,close):
    c=k.c
    c.save(); c.rectangle(0,0,2400,810); c.clip()
    c.set_source_surface(plate("arena"),0,0); c.paint(); c.restore()
    c.set_source_surface(audience(close,not close or k.u>.96),0,2.5*math.sin(k.t*9)); c.paint()


def one_laughs(k):
    """the stand, close: one kid bends with laughing, the ones beside him look at him … and start to grin."""
    x0, y0 = dad_xy(k)
    laughing_stand(k,True)
    laughing_group(k, False)


def laughing_group(k, everyone):
    _, y0 = dad_xy(k)
    st = k.st
    s = RS.marks(st)["front_row"]["dad"][3] / KT.H("BEN", 1.)
    sx = lambda y: s / KT.sc(k, y)
    for i, (w, x) in enumerate((("S2", 1472), ("S5", 1552), ("S0", 1622), ("S6", 1702), ("S9", 1784), ("S7", 1860), ("S11", 1936))):
        y = y0 + (0 if i % 2 else -16)
        if everyone or w == "S6" or k.u > .50 + abs(x-1702)*.003:
            p = KT.laugh(k.t+i*.13, -1, w)
            p["reach"][KT.lead(-1)[0]] = (-.17,-.66+.035*math.sin(k.t*12+i))
            p.update(mouth=.95, lean=.11 + .065 * math.sin(k.t * 13+i*2), face_roll=.10+.08*math.sin(i*4))
            A(k, w, p, x, y, s=sx(y), depth=y)
        else:
            near = abs(x - 1702) < 100
            P(k, w, "idle", x, y, 1 if x < 1702 else -1, t=k.t + i, s=sx(y), depth=y, over=dict(emo="smile" if near and k.u > .7 else "neutral", look=((.8 if near else .2) * (1 if x < 1702 else -1), .1)))


def all_laugh(k):
    """then everybody: it runs through the stand like a wave. Blaze stands alone in front of it, back bent."""
    laughing_stand(k,False)
    laughing_group(k, True)
    big_screen(k)
    dad(k, over=dict(emo="shock", mouth=.1, look=(-.8, 0)))
    x, y, m = blaze(k, "stare_hands", props=False, over=dict(emo="sad"))
    ben_fence(k, over=dict(emo="sad", look=(-.6, .5)), d=-1)


# ------------------------------------------------------------------ forty
ROWS = [("1", "BLAZE", "9,870", "fire"), ("2", "ROSIE", "9,415", "wing")]


def nape(k, r):
    """hair down to the collar on the back of Blaze's head (the kit's back view leaves it bare, it read as a blank face)."""
    hx, hy, R = r["head"]
    top = [(hx + R * v, hy - R * (.10 + .10 * math.cos(v * 9))) for v in (-.99, -.6, -.2, .2, .6, .99)]
    low = [(.97, .22), (.86, .52), (.74, .46), (.62, .80), (.44, .68), (.30, .97), (.10, .80), (-.10, 1.0), (-.28, .80), (-.46, .92), (-.60, .66), (-.76, .70), (-.86, .42), (-.97, .24)]
    K._poly(k.c, top + [(hx + R * a, hy + R * b) for a, b in low], "ee7420", KT.INK, .035 * R)
    K._poly(k.c, [(hx - R * .93, hy - R * .02), (hx - R * .80, hy - R * .34), (hx + R * .80, hy - R * .34), (hx + R * .93, hy - R * .02), (hx + R * .5, hy + R * .10), (hx - R * .5, hy + R * .10)], "ee7420")
    for a, b in ((-.62, .5), (-.30, .66), (.0, .74), (.32, .66), (.64, .5)):
        K._line(k.c, [(hx + R * a * .9, hy - R * .1), (hx + R * a, hy + R * b)], "c4530f", .03 * R)


def forty(k):
    """the board: row 1 flips, everybody moves up, BLAZE falls to number 40."""
    b0 = [list(r) for r in KT.BOARD]
    new = [("1", b0[1][1], b0[1][2], b0[1][3]), ("2", b0[2][1], b0[2][2], b0[2][3]), ("3", b0[3][1], b0[3][2], b0[3][3]), ("40", "BLAZE", "5,570", b0[0][3])]
    u0 = cue_u(k, "number", .7) - .55
    flip = {i: (seg(k.u, u0 + i * .13, u0 + i * .13 + .30), new[i]) for i in range(4)}
    done = k.u > u0 + .75
    KT.board(k, hot=3 if done else None, glow="ff7a2a", flip=flip, footer="HEROVILLE ACADEMY  -  411 STUDENTS")
    x, y = XY(k.st, 1.5, 3.8)
    A(k, "BLAZE", dict(M.B.idle(k.t, -1, "BLAZE", "sad"), face_roll=.05, look=(0, .5)), x, y, view="back", after=lambda r: nape(k, r))
    for i, (w, xm, z) in enumerate((("S0", -1.9, 5.2), ("S5", -2.6, 5.5), ("S9", -1.2, 5.6))):
        xx, yy = XY(k.st, xm, z)
        P(k, w, "surprised" if done else "idle", xx, yy, 1, t=k.t + i)


def captain(k):
    """insert: the notice HERO DAY CAPTAIN; the BLAZE plate is unhooked and falls, a dash stays."""
    c = k.c
    RC.grad(c, 0, 0, 2400, 1350, "f4eefc", "d9cdf0")
    for i in range(9):
        K._line(c, [(i * 300, 0), (i * 300, 1350)], "cfc2ea", 5, .7)
    KT.rrect(c, 420, 190, 1600, 960, 26, "2a2050", None, a=.25)
    KT.rrect(c, 390, 160, 1600, 960, 26, "e9b84a", KT.INK, 8); KT.rrect(c, 440, 210, 1500, 860, 16, "4a3a98", KT.INK, 6)
    KT.text(c, "HERO DAY", 1190, 340, 130, "ffe9a8"); KT.text(c, "CAPTAIN", 1190, 510, 150, "ffffff")
    KT.rrect(c, 620, 660, 1140, 280, 18, "2c2262", KT.INK, 6)
    q = max(0., since(k, "captaincy", .55) - .25)
    KT.rrect(c, 1080, 785, 220, 26, 8, "cfc6ea", None, a=seg(q, .1, .4))
    y = 700 + 2600 * q * q
    a = .9 * q
    if y < 1700:
        c.save(); c.translate(720, y); c.rotate(a); c.translate(-720, -y)
        KT.rrect(c, 680, y - 6, 1020, 210, 14, "ff8a3a", KT.INK, 7); KT.text(c, "BLAZE", 1190, y + 100, 150, "ffffff")
        for xx in (720, 1660):
            KT.I.ell(c, xx, y + 24, 12, 12); K._rgb(c, "5a3a1a"); c.fill()
        c.restore()
    for xx in (720, 1660):
        KT.I.ell(c, xx, 716, 13, 13); K._rgb(c, "e9b84a"); c.fill_preserve(); K._rgb(c, KT.INK); c.set_line_width(4); c.stroke()


def dad_stops(k):
    """the stand is half empty now; Dad slowly lowers the phone and looks down."""
    x0, y0 = dad_xy(k)
    big_screen(k)
    h = RS.marks(k.st)["front_row"]["dad"][3]
    for i, (x, d) in enumerate(((1150, -1), (1455, 1), (1530, 1), (1640, 1))):       # the last ones leave while he still films
        KT.spr(k.c, i + 7, "watch", x + d * (30 + 62 * k.u), y0 - 30 + 3 * abs(math.sin(k.t * 7 + i)), h * .95, k.t * .5 + i, d)
    for i, x in enumerate((1235, 1300, 1790)):
        KT.spr(k.c, i + 3, "watch", x - 14 * k.u * (1 if i < 2 else -1), y0 - 20 * (i % 2), h, k.t * .5 + i, -1)
    dad(k, "film_phone", low=ease(seg(k.u, .35, 1.1)))


# ------------------------------------------------------------------ night
RED = dict(at=(-2.6, 6.4))


@lru_cache(maxsize=1)
def night_mid(name):
    # Private copy of the mid layer. Suppress the baked lamp bloom here only.
    opts=dict(tod="night")
    layers=RC.S.Layers("night",opts)
    RC.S.DRAW[name](layers,opts)
    layers.lights=[]
    RC.S._grade(layers,"night")
    return layers.surf["mid"]


def ember(c,X,Y,R,t,heat):
    c.save(); c.translate(X,Y); c.scale(R,R)
    grad=cairo.RadialGradient(.18,-.08,.06,0,0,1.18)
    for stop,color in [(0,"fffce1"),(.36,"ffdd66"),(.66,"ff8f1e"),(.91,"ff2910" if heat>.5 else "ff6416"),(1,"e82d17")]:
        grad.add_color_stop_rgb(stop,*KT.I.C(color))
    c.move_to(1,0)
    c.curve_to(.95,-.68,.55,-.89,-.34,-.93)
    c.line_to(-.85,-1.16-.13*math.sin(t*18))
    c.curve_to(-.74,-.75,-.62,-.56,-.27,-.46)
    c.curve_to(-.92,-.5,-1.1,-.07,-1.62,-.22*math.sin(t*19))
    c.curve_to(-1.3,.32,-.74,.51,-.38,.47)
    c.line_to(-1.08,.91+.18*math.sin(t*15))
    c.curve_to(-.25,.82,.83,1.22,1,0)
    c.set_source(grad); c.fill()
    c.restore()


def shot_fire(k, period=1.5, heat=0., size=1., t0=0., x=None, target=True):
    """Blaze throws again and again; each ball flies to the target board and bursts there. heat 0 orange … 1 red."""
    st = k.st
    c = k.c
    x, y = XY(st, *(x or RED["at"]))
    m = RS.ppm(st, y)
    revised=k.a in ("c04_redder","c04_night")
    if revised:
        c.set_source_surface(night_mid("arena"),0,0); c.paint()
        for base_y, layer in S.fronts(st):
            if base_y <= y:
                KT.blit(c, st, layer)
    t = k.u + t0
    n = int(t // period)
    ph = (t % period) * (1.5 / period)
    grow = size * (1 + .12 * n)
    tx, ty, tw, th = RS.marks(st)["rects"]["target"]
    txx, tyy = tx + tw * .40, ty + th * .47
    P(k, "BLAZE", "fire_loop", x, y, 1, t=ph, over=dict(emo="angry"), after=lambda r: smoke_hands(k, r))
    for back in (0, 1):
        q = (ph + 1.5 * back - (1.03 - .15)) / .62
        if n - back < 0 and back:
            continue
        sx, sy = x + .80 * m, y - 1.08 * m
        if 0 < q < 1:
            X, Y = lerp(sx, txx, q), lerp(sy, tyy, q) - 60 * math.sin(math.pi * q)
            R = .30 * m * grow * min(1, .35 + 3 * q)

            if revised:
                fire="ff401a" if heat>.5 else "ff9c38"
                KT.halo(c,X,Y,R*4.2,R*4.2,fire,.55)
                KT.halo(c,X,y,2.8*R,.65*R,fire,.38)
                c.save()
                # Limit trail to the distance travelled since release.
                c.rectangle(x+.41*m,0,3000,1600); c.clip()
                for i in range(5):
                    c.save(); c.translate(X+.55*R,Y+(i-2)*.28*R)
                    c.rotate(-math.pi/2+.09*math.sin(k.t*16+i))
                    length=min((5.4-.84*abs(i-2))*R,(X+.55*R-x-.42*m)*(.95-.08*abs(i-2)))
                    F.flame(c,0,0,k.t*1.5+i*.4,length,heat)
                    c.restore()
                ember(c,X,Y,R,k.t,heat)
                c.restore()
                continue

            def ball(X=X, Y=Y, R=R):
                KT.halo(c, X, Y, R * 4.2, R * 4.2, "ff3a1a" if heat > .5 else "ff8a2a", .55)
                for i, (sz, dy_) in enumerate(((5.2, 0), (4.0, .38), (4.0, -.38), (3.0, .62), (3.0, -.62))):      # tongues of flame trailing behind
                    c.save(); c.translate(X + .55 * R, Y + dy_ * R); c.rotate(-math.pi / 2 + .10 * math.sin(k.t * 13 + i)); F.flame(c, 0, 0, k.t * 1.5 + i * .4, sz * R * min(1, .3 + 2.2 * q), heat); c.restore()
                KT.I.ell(c, X, Y, R * .92, R * .92); K._rgb(c, KT.I.mix(KT.I.C("ffb23a"), KT.I.C("ff3a22"), heat)); c.fill()
                KT.I.ell(c, X + .12 * R, Y, R * .62, R * .62); K._rgb(c, KT.I.mix(KT.I.C("fffbe0"), KT.I.C("ffe9a0"), heat)); c.fill()
            k.post.append(ball)
        elif 1 <= q < 2.1 and target:
            a = (q - 1) / 1.1

            def hit(a=a):
                R = 210 * grow * (.4 + .8 * eout(a))
                KT.halo(c, txx, tyy, R * 1.9, R * 1.9, "ff3a1a" if heat > .5 else "ff9a3a", .8 * (1 - a))
                for i in range(11):                               # one bush of fire standing on the board, no loose flames
                    v = (i - 5) / 5
                    F.flame(c, txx + v * min(.62 * R, 118), tyy + min(.42 * R, 130) - 46 * abs(v), k.t + i, (1.55 - .7 * abs(v)) * R * (1 - a) + 2, heat, v * 24)
            k.post.append(hit)
    glow = .35 + .2 * math.sin(k.t * 9)
    if revised: glow *= seg(ph,.18,.75)*(1-seg(ph,.86,.99))
    KT.halo(c, x + .4 * m, y - .8 * m, 420 * grow, 330 * grow, "ff3a1a" if heat > .5 else "ff9a3a", glow * .6)
    scorch(k, grow, heat)


def scorch(k, grow, heat):
    """the wall around the target stays burnt, a few flames keep licking there."""
    tx, ty, tw, th = RS.marks(k.st)["rects"]["target"]
    c = k.c
    for i in range(7):
        KT.halo(c, tx + tw * (.15 + .7 * ((i * .37) % 1)), ty + th * (.1 + .8 * ((i * .61) % 1)), 60 * grow, 56 * grow, "1a0a10", .45)
    for i in range(int(3 + 3 * heat)):
        F.flame(c, tx + tw * (.2 + .6 * ((i * .37 + .1) % 1)), ty + th * (.45 + .5 * ((i * .61) % 1)), k.t + i * .7, (46 + 26 * heat) * grow, heat)


def smoke_hands(k, r):
    h = r["h"]
    for lab in "lr":
        hx, hy = r["hands"][lab]
        for j in range(5):
            q = (k.t * .7 + j * .2 + (.1 if lab == "l" else 0)) % 1
            KT.halo(k.c, hx + .03 * h * math.sin(q * 7 + j), hy - .03 * h - .28 * h * q, (.03 + .07 * q) * h, (.03 + .07 * q) * h, "e4e0ec", .75 * (1 - q))


def night(k):
    """the empty arena at night, one small figure and one light."""
    shot_fire(k, 1.5, .0, .75, t0=.25)


def throws(k):
    shot_fire(k, 1.15, .15, .9, t0=.45)


def smoking(k):
    """close: his hands smoke; he shakes them, looks, clenches."""
    x, y = XY(k.st, -2.2, 4.4)
    q = ease(seg(k.u, .9, 1.25))
    s_ = .012 * math.sin(k.t * 26) * (1 - q)
    p = M._base(1, .4, emo="sad" if q < .5 else "angry", look=(.35, .55 * (1 - q)), reach={"r": (.22 + s_, lerp(-.58, -.62, q)), "l": (.03 - s_, lerp(-.55, -.60, q))}, lean=.02)

    def hands(r):
        h = r["h"]
        for lab in "lr":
            hx, hy = r["hands"][lab]
            KT.halo(k.c, hx, hy, .11 * h, .11 * h, "ff5a2a", .55 + .2 * math.sin(k.t * 12))
        smoke_hands(k, r)
    A(k, "BLAZE", p, x, y, after=hands)
    KT.halo(k.c, x + 300, y - 380, 520, 420, "ff8a3a", .28)


def bigger(k):
    shot_fire(k, 1.2, .55, 1.55, t0=.55)


def redder(k):
    shot_fire(k, 1.2, 1., 2.2, t0=.62)


BEN_N = (.5, 3.1)                                                  # 3.2 m in front of the fire lane: just outside


def far_blaze(k, heat=1., size=1.5):
    shot_fire(k, 1.3, heat, size, t0=.3)


def ben_sees(k):
    """over Ben's shoulder: he stands in the dark in front of the lane, the fire flies past beyond his circle."""
    far_blaze(k)
    x, y = XY(k.st, *BEN_N)
    A(k, "BEN", dict(M.B.idle(k.t, -1, "BEN", "sad"), face_roll=.02 * math.sin(k.t)), x, y, view="back")
    KT.ring(k, x, y, .1)
    KT.halo(k.c, x - 90, y - 230, 190, 260, "ff5a2a", .18 + .10 * math.sin(k.t * 7))


def nothing(k):
    """close: he breathes in, the mouth opens … and closes. He looks at the floor."""
    x, y = XY(k.st, *BEN_N)
    o = ease(seg(k.u, .15, .5)) * (1 - ease(seg(k.u, .8, 1.05)))
    e = ease(seg(k.u, .95, 1.35))
    A(k, "BEN", dict(M.B.idle(k.t, -1, "BEN", "sad"), mouth=.38 * o, look=(lerp(-.8, -.2, e), lerp(0, .85, e)), shrug=.014 * o, face_roll=.05 * e), x, y)
    KT.halo(k.c, x - 170, y - 330, 230, 330, "ff5a2a", .22 + .10 * math.sin(k.t * 7))


def walks_off(k):
    """he turns round and walks out to the right, away from the lane; behind him the red fire goes on."""
    far_blaze(k, 1., 1.2)
    x, y = XY(k.st, -.4, 3.0)
    xb = walk(k, "BEN", x, y, 1, emo="sad", over=dict(look=(.3, .7)))
    KT.ring(k, xb, y, .1)


def wont_be_last(k):
    """the street at night: he walks home alone, his circle walks with him."""
    c=k.c
    c.set_source_surface(night_mid("home_street"),0,0); c.paint()
    # Next-door house. Warm light inside the sash, keeping all four muntins.
    cam=S.cam(k.st)
    for xm,h,w,ht in ((-2.18,1.15,1.35,1.25),(.4,3.55,1.,1.2),(2.98,3.55,1.25,1.2)):
        x,y=cam.pt(xm,h+ht/2,10.95)
        a,b=w*cam.pz(10.95)/2,ht*cam.pz(10.95)/2
        for dx in (-a,0):
            for dy in (-b,0):
                KT.rrect(c,x+dx+3,y+dy+3,a-6,b-6,1,"ffce83",a=.92)
        KT.halo(c,x,y,1.8*a,1.8*b,"ffc36a",.22)
    x,y=cam.pt(1.26,1.75,10.94)
    KT.rrect(c,x-21,y-15,42,30,3,"191736")
    KT.text(c,"16",x,y,23,"ffeac4")
    x,y=cam.pt(-.45,2.1,10.94)
    KT.rrect(c,x-8,y-14,16,28,3,"ffe1a0")
    KT.halo(c,x,y,82,88,"ffb557",.42)
    x,y=cam.pt(.4,.3,9.94)
    KT.halo(c,x,y,140,40,"ffbc68",.4)
    x, y = XY(k.st, -.9, RS.marks(k.st).get("z_main", 6.))
    xb = walk(k, "BEN", x, y, 1, emo="sad", over=dict(look=(.3, .7)))
    KT.ring(k, xb, y, .35 + .2 * math.sin(k.t * 4))


ACT = {f"c04_{n}": f for n, f in dict(
    arena=arena, live=live, blaze_walks=blaze_walks, number_one=number_one, dad=dad_films, fence=fence_shot, two_metres=two_metres, didnt_think=didnt_think, windup=windup, puff=puff,
    dragon=dragon, spark=spark, one_laughs=one_laughs, all_laugh=all_laugh, forty=forty, captain=captain, dad_stops=dad_stops, night=night, throws=throws, smoking=smoking,
    bigger=bigger, redder=redder, ben_sees=ben_sees, nothing=nothing, walks_off=walks_off, wont_be_last=wont_be_last).items()}
