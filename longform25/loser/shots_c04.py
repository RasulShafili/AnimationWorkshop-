"""c04 GRANNY PIM + THE TURN (loC1 2026-12-20) — tiny ancient Pim knitting with steel bars on her low bench by the lake,
"You lose like a winner, boy.", the stone that skips over the horizon and taps you 40 s later from the other side of the
world, bingo (her secret), her cane cracks the path, her cat stares down a dog, "Soft is hard", the bench cracks in half
from her laugh; main street wedding: the dog, your stamp, the street ripples like a rug, the cake lands on the groom, the
bride just looks at you."""
import math
import random

import lo_kit as KT
import lo_kit_c1 as K1
import lo_fx as FX
import lo_action as AX
import acting as A
import cast as CA
import ifnlib as I
from lo_kit import B, act, idle, talk, walking, walk_to, walk_from, seg, lerp, ease, sc_at, hp, H, PPM, extra
from lo_sets import box, oval, line
from shots_c03 import pim_knit, pim_bench, PIM_BENCH, LK

MS, MSN = "main_street", "main_street+nocake"
BH = "bingo_hall"

INSERTS = set()
AIR = {"c04_cake_fly", "c04_ripple", "c04_groom"}
WAIVE = {}
NO_NEAR = set()

CUTS = [
    ("c04_n1", [B(LK, 1480, 926, 1.74, "c04_small", "full"),
                B(LK, 1570, 905, 4.7, "c04_old", "close"),
                B(LK, 1610, 983, 3.0, "c04_knit", "close")], [("she is very old", .35), ("and", .65)]),
    ("c04_p1", [B(LK, 1470, 938, 1.98, "c04_winner", "medium", True)], None),
    ("c04_b1", [B(LK, 1220, 900, 3.4, "c04_what", "close", True)], None),
    ("c04_n2", [B(LK, 1750, 950, 1.89, "c04_flick", "medium"),
                B(LK, 1360, 780, 1.06, "c04_skip", "wide"),
                B(LK, 1250, 650, 3.2, "c04_horizon", "close")], [("it", .35), ("it", .65)]),
    ("c04_n3", [B(LK, 1400, 880, 1.6, "c04_wait", "full"),
                B(LK, 1240, 880, 3.0, "c04_tap", "close"),
                B(LK, 1280, 913, 3.15, "c04_stone", "close")], [("something", .3, -.3), ("the", .62)]),
    ("c04_p2", [B(LK, 1470, 938, 1.98, "c04_bingo_talk", "medium", True)], None),
    ("c04_n4", [B(BH, 1150, 820, 1.3, "c04_bingo", "wide"),
                B(LK, 1740, 965, 1.9, "c04_cane", "full"),
                B(LK, 1800, 1000, 2.6, "c04_cat_dog", "medium")], [("she", .35), ("her", .68)]),
    ("c04_p3", [B(LK, 1320, 930, 2.3, "c04_soft", "medium", True)], None),
    ("c04_b2", [B(LK, 1420, 880, 2.3, "c04_losers", "medium", True)], None),
    ("c04_n5", [B(LK, 1600, 930, 3.0, "c04_laugh", "close"),
                B(LK, 1600, 960, 1.75, "c04_crack", "full")], [("the", .45)]),
    ("c04_n6", [B(MSN, 1200, 760, .9, "c04_wedding", "wide"),
                B(MSN, 1250, 960, 1.3, "c04_dog_run", "full"),
                B(MSN, 820, 1080, 1.9, "c04_stamp", "medium")], [("a", .2), ("you", .62)]),
    ("c04_n7", [B(MSN, 1200, 795, .92, "c04_ripple", "wide"),
                B(MSN, 1450, 760, 1.3, "c04_cake_fly", "wide"),
                B(MSN, 1090, 740, 2.2, "c04_groom", "medium")], [("the", .4), ("it", .7)]),
    ("c04_n8", [B(MSN, 1150, 680, 3.2, "c04_bride", "close"),
                B(MSN, 760, 935, 2.8, "c04_guilty", "close")], [("that's", .66)]),
    ("c04_n9", [B(MSN, 1100, 865, 1.12, "c04_after", "wide"),
                B(MSN, 1080, 1030, 1.45, "c04_walk_away", "full")], [("it", .55)]),
]

K1.THUMPW.update({"c04_bingo": (None, 0, 1.2)})
AX.HITS.update({"c04_cane": [(-.9, .6, "dust")], "c04_stamp": [(-.75, .9, "dust")]})


# ------------------------------------------------------------------ the lake bench
BEN_X, BEN_F = 1230, 1180


def ben_lake(k, over=None, x=BEN_X, fl=BEN_F, d=1):
    p = A.merge(idle(k, d, "neutral"), look=(d * .5, .4))
    if over:
        p.update(over)
    return act(k, "BEN", x, fl, p, sc_at(LK, fl))


def c04_small(k):
    """She is very small: you stand next to her low bench and you are a mountain; she doesn't look up."""
    pim_knit(k)
    ben_lake(k, dict(emo="smile", look=(.6, .5)), x=1240, fl=1170)


def c04_old(k):
    """Very old: close on her face — grey bun, round glasses of wrinkles, a calm little smile."""
    pim_knit(k, dict(emo="smile"))


def c04_knit(k):
    """Close on her hands: two steel bars clack, sparks, a neat pink-and-cream scarf grows."""
    r = pim_knit(k)
    if (k.t * 1.67) % 1 < .12:
        x, y = lerp(r["hands"]["l"], r["hands"]["r"], .5)
        FX.sparkle(k.c, x, y - 40, 14, 1.)


def c04_winner(k):
    """'You lose like a winner, boy.' — still knitting, not looking up."""
    pim_knit(k, dict(emo="smile"))
    ben_lake(k, dict(emo="neutral", look=(.6, .5)), x=1240, fl=1170)


def c04_what(k):
    """'Sorry. What?' You lean in."""
    pim_knit(k)
    ben_lake(k, dict(emo="shock", lean=.06, look=(.7, .5)), x=1240, fl=1170)


# ------------------------------------------------------------------ the stone
P0, PH = (1350, 771), (1250, 640)


def c04_flick(k):
    """She stands, plucks a pebble from the path and skips it sidearm, flick, without looking."""
    pim_bench(k)
    fl = 1150
    sc = sc_at(LK, fl)
    fl_k = seg(k.u, .5, .75)
    p = A.merge(A.offer(-1, height=-.48, dist=lerp(.22, .34, fl_k)), emo="smile", cane=False, look=(-.6, .2))
    r = act(k, "PIM", 1560, fl, p, sc)
    m = sc * PPM
    flight = seg(k.u, .75, 1.2)
    if flight < 1:
        px, py = lerp(r["hands"]["l"], P0, flight)
        FX.stone(k.c, px, py - 280 * flight * (1 - flight), .06 * m * (1 - .4 * flight))
    else:
        FX.skip_stone(k.c, P0, PH, m, k.u - 1.2, hops=20)
    K1.cat(k.c, PIM_BENCH[0] + 117, PIM_BENCH[1] - .21 * sc_at(LK, PIM_BENCH[1]) * PPM,
           sc_at(LK, PIM_BENCH[1]) * PPM * .8, -1, k.t, sit=1, kind="grey", look=1)    # on the bench = behind you
    ben_lake(k, dict(emo="neutral", look=(-.6, .2)), x=2140, fl=1180, d=-1)


def c04_skip(k):
    """Wide: the stone skips across the lake — ten, twenty hops, each a smaller ring, on and on."""
    age = k.t - k.shot.line["t0"] - 1.2
    m = sc_at(LK, 1000) * PPM
    FX.skip_stone(k.c, P0, PH, m, age, hops=20)
    fl = 1150
    act(k, "PIM", 1560, fl, A.merge(idle(k, -1, "smile"), cane=False, look=(-.6, -.2)), sc_at(LK, fl))
    ben_lake(k, dict(emo="shock", look=(-.6, -.3)), x=1900, fl=1180, d=-1)


def c04_horizon(k):
    """Long lens on the horizon: the tiny stone hops over the edge of the world and is gone."""
    age = k.t - k.shot.line["t0"] - 1.2
    m = sc_at(LK, 1000) * PPM
    FX.skip_stone(k.c, P0, PH, m, age, hops=20)


def c04_wait(k):
    """You stare at the horizon. She knits. Forty seconds. The cat yawns."""
    pim_knit(k, cat_kw=dict(yawn=seg(k.u, .5, 1.0) * (1 - seg(k.u, 1.4, 1.8)), look=1))
    ben_lake(k, dict(emo="neutral", look=(-.2, -.4), face=-.3, blink=seg(math.sin(k.u * 1.2), .9, 1.)), x=1230)


def c04_tap(k):
    """Tok. Something taps the back of your head — from behind, from the other side of the world."""
    age = k.u - .45
    b = ben_lake(k, dict(emo="neutral" if age < 0 else "shock", look=(-.2, -.4) if age < .15 else (.5, -.6)), x=1230)
    hx, hy, r = b["head"]
    FX.stone_tap(k.c, hx, hy, r, age, d=-1, ground=BEN_F, m=sc_at(LK, BEN_F) * PPM)


def c04_stone(k):
    """The same stone in your palm, still warm, a thread of steam. You look from it to her. She keeps knitting."""
    b = ben_lake(k, dict(emo="shock", reach={"l": (.24, -.58)}, elbows={"l":(.003,-.431)}, palms="l", look=(.7, .8)), x=1250)
    m = sc_at(LK, BEN_F) * PPM
    hx, hy = b["hands"]["l"]
    FX.stone(k.c, hx, hy - .045 * m, .045 * m)
    K1.steam(k.c, hx, hy - .08 * m, m, k.t, .8, 5)


def c04_bingo_talk(k):
    """'Sixty years of losing at bingo. You pick things up.' — a wink over the clacking bars."""
    pim_knit(k, dict(emo="smile", blink=seg(k.u, 1.6, 1.7) * (1 - seg(k.u, 1.9, 2.0))))
    ben_lake(k, dict(emo="shock", look=(.6, .5), reach={"r": (.2, -.55)}), x=1240, fl=1170)


# ------------------------------------------------------------------ her secret
def c04_bingo(k):
    """Memory: the bingo hall. Everyone else shouts BINGO and waves a card; little Pim crosses one number… and her
    chest goes thump. Sixty years of that."""
    st = BH
    mk = KT.S.marks(st)
    keys = ["t1180_0l", "t1180_0r", "t1180_1l", "t1180_1r", "t1180_2r"]
    for j, key in enumerate(keys):
        sx, sy = mk["seats"][key]
        fl = mk["seat_floors"].get(key, 1250)
        sc = sc_at(st, fl)
        win = j == 3 and k.u > .6
        p = dict(emo="happy" if win else "focused", look=(0, .5), reach={"l": (-.15, -.5), "r": (.15, -.5)})
        if win:
            p["reach"] = {"l": (-.15, -.5), "r": (.2, -1.0)}
        guest = KT.sit_front(k, f"EXTRA{j}", sx, fl, sc, over=p, seat_top=sy, ch=CA.extra(j + 4),
                     build=CA.BUILD[("adult_man", "adult_woman", "elderly_small", "adult_man", "adult_woman")[j]])
        if win:
            gx, gy = guest["hands"]["r"]
            K1.sign_board(k.c, gx, gy - 22, 112, 55, "BINGO", "fff4dc", "b43831")
    sx, sy = mk["seats"]["t1180_2l"]
    fl0 = mk["seat_floors"].get("t1180_2l", 1250)
    fl = sy + I.SEAT_HEIGHT * CA.height("PIM") * sc_at(st, fl0)        # tiny Pim: hips on the seat, feet dangle
    b = KT.sit_front(k, "PIM", sx, fl, sc_at(st, fl0), over=dict(emo="sad" if k.u > 1.0 else "focused", cane=False,
                                                                 look=(0, .6), reach={"l": (-.12, -.5), "r": (.14, -.52)}),
                     seat_top=sy)
    K1.thump(k, b, .7)


def c04_cane(k):
    """She is the strongest person alive: she taps her cane once on the path — the stones crack in a star, the lake
    jumps, a duck takes off."""
    pim_bench(k)
    fl = 1150
    sc = sc_at(LK, fl)
    hit = .9
    up = seg(k.u, .4, .75) * (1 - seg(k.u, .8, hit))
    r = act(k, "PIM", 1600, fl, A.merge(idle(k, -1, "smile"), look=(-.3, .5)), sc)
    m = sc * PPM
    tip = (1600 + .13 * hp("PIM", LK, fl), fl - 2)
    if k.u > hit:
        FX.stomp_crack(k.c, tip[0], tip[1], m, k.u - hit)
    ben_lake(k, dict(emo="shock" if k.u > hit else "neutral", look=(-.5, .6), root_y=-.04 * math.sin(math.pi * seg(k.u, hit, hit + .3))),
             x=1900, d=-1)


def c04_cat_dog(k):
    """Her cat hasn't lost a fight either: a big dog bounds up, barking — the cat just looks at it. The dog sits."""
    m = sc_at(LK, 1150) * PPM
    pim_knit(k, cat_kw=dict(d=1, look=0, squint=1., fur=seg(k.u, .4, .8) * (1 - seg(k.u, 1.4, 1.8))))
    sit = ease(seg(k.u, 1.0, 1.4))
    dx = lerp(2300, 2050, ease(seg(k.u, 0, .9)))
    K1.dog(k.c, dx, 1170, m * .8, -1, k.t, run=.7 * (1 - seg(k.u, .8, 1.)), sit=sit, mouth=(1 - sit) * abs(math.sin(k.t * 9)),
           look=1 if sit > .5 else 0, wag=0. if sit > .5 else 1.)



# ------------------------------------------------------------------ soft is hard; the bench cracks
def c04_soft(k):
    """'Strong is easy. Soft is hard.' She finally looks up at you."""
    pim_knit(k, dict(emo="smile", look=(-.5, -.4)))
    ben_lake(k, dict(emo="neutral", look=(.6, .5)), x=1240, fl=1170)


def c04_soft_close(k):
    """'Come back when you want to learn soft.' Close, warm, the bars still clacking."""
    pim_knit(k, dict(emo="smile", look=(-.5, -.4)))


def c04_losers(k):
    """'Soft is for losers.' You grin, arms crossed — the joke lands on you and you don't know it yet."""
    pim_knit(k, dict(emo="smile", look=(-.5, -.4)))
    ben_lake(k, A.merge(A.arms_crossed(1, "smile"), look=(.6, .4)), x=1240, fl=1175)


def laugh_pose(k):
    s = math.sin(k.t * 15)
    return dict(emo="laugh", mouth=.65 + .3 * s, bob=2 * s, look=(0, -.2))


def c04_laugh(k):
    """She laughs — a tiny laugh that grows and grows, the bars shaking."""
    pim_knit(k, laugh_pose(k))


def c04_crack(k):
    """…so hard that the bench cracks in half under her. She sinks into the V, still laughing. The cat hops clear."""
    cr = ease(seg(k.u, .35, .7))
    fl = PIM_BENCH[1]
    sc = sc_at(LK, fl)
    m = sc * PPM
    K1.bench(k.c, PIM_BENCH[0], fl - .19 * m * cr, m, crack=cr, t=k.t, seat_h=.21, qa=False)
    fl += .13 * m * cr
    KT._mq_seat(k.c, PIM_BENCH[0] - .85 * m, PIM_BENCH[0] + .85 * m, fl - .25 * m)
    p = FX.knitting_pose(k.t)
    p.update(laugh_pose(k))

    r = act(k, "PIM", PIM_BENCH[0] - 40 + 40 * cr, fl, p, sc)
    FX.steel_knitting(k.c, r["hands"]["l"], r["hands"]["r"], m, k.t)
    j = seg(k.u, .35, .8)
    K1.cat(k.c, PIM_BENCH[0] + 190 + 115 * j, PIM_BENCH[1] - .21 * m * (1 - j) - math.sin(math.pi * j) * .4 * m, m * .8, 1, k.t,
           sit=1 - j * (j < 1), kind="grey", look=0, fur=j * (1 - j) * 4)
    if .35 < k.u < .6:
        KT._burst(k.c, PIM_BENCH[0], fl - .26 * m, 120, k.u - .35, "debris", .5, 3)
    ben_lake(k, dict(emo="shock", look=(.6, .4)), x=1240, fl=1175)


# ------------------------------------------------------------------ the wedding
GROOM_CH = I.Ch("GROOM", "2e3340", pants="2e3340", shoes="1b1820", head="1b1820")
BRIDE_CH = I.Ch("BRIDE", "fbf7f0", pants="fbf7f0", shoes="f3efe6", hair="bun", hair_col="3a2418", head="3a2a24")
GROOM, BRIDE = (1030, 990), (1170, 990)
CAKE = (1950, 869)
STAMP = (700, 1280)
GUESTS = ["guest0l2", "guest0l1", "guest0l0", "guest0r0", "guest0r1", "guest0r2",
          "guest1l2", "guest1l1", "guest1l0", "guest1r0", "guest1r1", "guest1r2"]


RSPD = 3.2                                      # m/s — the rug wave, slowed so it reads in one shot


def ripple_age(k):
    """seconds since the wave left your foot: it starts with c04_ripple (the stamp ends c04_n6)."""
    from filmkit.core import registry, FPS
    st = next((s for s in registry().shots if s.action == "c04_ripple"), None)
    return k.t - (st.start / FPS - .15) if st else -1.


def dy_at(k, x, age):
    m = sc_at(MSN, 1100) * PPM
    if age < 0:
        return 0., 0.
    return FX.ripple_hop(x, age, STAMP[0], m, 0, seed=int(x) % 7, speed=RSPD)


def veil(c, rig):
    """tulle veil hanging from the bun down her back (clipped round the head so the face stays clear) + a skirt."""
    hx, hy, r = rig["head"]
    c.save()
    c.rectangle(-5000, -5000, 10000, 10000); c.arc(hx, hy, r * 1.02, 0, math.tau)
    c.set_fill_rule(1); c.clip(); c.set_fill_rule(0)
    K1._np(c); c.move_to(hx - r * .5, hy - r * .9)
    c.curve_to(hx - r * 1.5, hy, hx - r * 1.4, hy + r * 1.8, hx - r * 1.1, hy + r * 2.6)
    c.line_to(hx - r * .2, hy + r * 2.5); c.curve_to(hx - r * .6, hy + r, hx - r * .4, hy - r * .2, hx + r * .2, hy - r * 1.0)
    c.close_path(); c.set_source_rgba(1, 1, 1, .6); c.fill_preserve()
    c.set_source_rgba(.75, .75, .8, .7); c.set_line_width(max(1, r * .04)); c.stroke()
    c.restore()
    oval(c, hx + r * .1, hy - r * .95, r * .22, r * .1, "f4a3b4", 1.5)


def skirt(c, rig):
    hx, hy, r = rig["head"]
    h = rig.get("h", 8 * r)
    fl = hy + h * .87
    top = hy + h * .38
    K1._np(c); c.move_to(hx - h * .09, top); c.line_to(hx + h * .09, top)
    c.curve_to(hx + h * .14, top + h * .25, hx + h * .2, fl - h * .1, hx + h * .22, fl - h * .03)
    c.line_to(hx - h * .22, fl - h * .03)
    c.curve_to(hx - h * .2, fl - h * .1, hx - h * .14, top + h * .25, hx - h * .09, top)
    c.close_path(); K1.ink(c, "fdfbf6", max(1.5, h * .006))


def couple(k, age=-1., groom_over=None, bride_over=None, cake_hit=None):
    st = MSN
    for who, (x, fl), ch, d, over in (("GROOM", GROOM, GROOM_CH, 1, groom_over), ("BRIDE", BRIDE, BRIDE_CH, -1, bride_over)):
        dy, rot = dy_at(k, x, age)
        sc = sc_at(st, fl)
        p = A.merge(idle(k, d, "happy"), look=(d * .5, 0))
        if over:
            p.update(over)
        if dy < -1:
            p["_mq_air"] = True
        b = CA.BUILD["adult_man" if who == "GROOM" else "adult_woman"]
        rig = CA.draw(k.c, "EXTRA0", x, fl + dy, KT.finish(k, who, p), k.t, sc, ch=ch, build=b)
        k.rigs[who] = rig
        if who == "BRIDE":
            skirt(k.c, rig)
            veil(k.c, rig)
        else:
            hx, hy, r = rig["head"]
            K1.E(k.c, hx, hy + r * 1.12, r * .22, r * .1, "1b1820", 1.5)     # bow tie
    return k.rigs["GROOM"], k.rigs["BRIDE"]


def guests(k, age=-1., stare=0., omit=()):
    """the front row of guests, seated in profile on the white chairs, turned to the couple (aisle in the middle)."""
    st = MSN
    mk = KT.S.marks(st)
    for j, key in enumerate(GUESTS):
        if key in omit: continue
        sx, sy = mk["seats"][key]
        fl = mk["seat_floors"][key]
        dy, rot = dy_at(k, sx, age)
        d = 1 if sx < 1100 else -1
        sc = sc_at(st, fl)
        bd = CA.BUILD[("average", "adult_woman", "stocky_short", "teen_girl")[j % 4]]      # no towering builds
        h = bd["height"] * PPM * sc
        p = KT.seated(d)
        p.update(seat_contact=1., emo="shock" if stare else "happy", look=(d * .5, -.2))
        if dy < -1:
            p["_mq_air"] = True
        KT._mq_seat(k.c, sx - .16 * h, sx + .14 * h, fl + dy - I.SEAT_HEIGHT * h)
        CA.draw(k.c, f"EXTRA{j % 6}", sx + d * .133 * h, fl + dy, p, k.t, sc, ch=CA.extra(j + 1), build=bd)


def cake(k, x=CAKE[0], y=CAKE[1], rot=0., squash=0., age=-1.):
    m = sc_at(MSN, 1100) * PPM * .9
    dy, r2 = dy_at(k, x, age)
    FX.wedding_cake(k.c, x, y + dy, m, rot=rot + r2, squash=squash)


def street_ripple(k, age):
    """the road/pavement strip of the plate re-drawn in lifted slices (the street jumps like a rug)."""
    if age < 0 or age > 6:
        return
    m = sc_at(MSN, 1100) * PPM
    src = KT.plate_surface(MSN)
    FX.ripple_strip(k.c, src, 0, 930, 2400, 420, 0, 930, age, STAMP[0], m, 0, speed=RSPD)
    FX.ripple_dust(k.c, 1200, 0, 2400, age, STAMP[0], m, 0, speed=RSPD)


def ben_street(k, over=None, x=STAMP[0], fl=STAMP[1], d=1):
    p = A.merge(idle(k, d, "neutral"), look=(d * .6, -.1))
    if over:
        p.update(over)
    return act(k, "BEN", x, fl, p, sc_at(MSN, fl))


def c04_wedding(k):
    """That afternoon, main street: a wedding outside HONEY BAKERY — guests on white chairs, the couple under the
    flower arch, a five-tier cake on its table. You walk by eating an ice cream."""
    couple(k)
    guests(k)
    cake(k)
    fl = STAMP[1]
    x = walk_from(k, hp("BEN", MSN, fl), 300, 1, .7, t1=k.dur - .4)
    ben_street(k, walking(k, 1, .7, "smile") if k.u < k.dur - .4 else dict(emo="smile"), x=x)


def c04_dog_run(k):
    """A dog streaks in from the left, straight at the cake, tongue out."""
    guests(k)
    m = sc_at(MSN, 1200) * PPM
    x = lerp(400, 1700, seg(k.u, 0, k.dur))
    K1.dog(k.c, x, 1200, m * .8, 1, k.t, run=1., mouth=.8)
    cake(k)


def c04_stamp(k):
    """You stamp your foot to scare it: knee up… STAMP. A dust ring, cracks in the paving."""
    guests(k)
    hit = .75
    kn = math.sin(math.pi * seg(k.u, .1, hit))
    ankles = None
    p = dict(emo="focused", look=(.8, .1), root_y=-.02 * kn, lean=-.04 * kn)
    if kn > .02:
        p["ankles"] = {"r": (.08, -.03 - .2 * kn), "l": (-.06, -.03)}
        p["knees"] = {"r": (.14, -.36 - .12 * kn)}
    b = ben_street(k, p)
    m = sc_at(MSN, STAMP[1]) * PPM
    if k.u > hit:
        FX.stamp_ring(k.c, STAMP[0] + 20, STAMP[1], m, k.u - hit)
    K1.dog(k.c, 960 + 260 * k.u + 300 * seg(k.u, hit, hit + .8), 1230, m * .8, 1, k.t, run=1.,
           mouth=.8, jump=.3 * math.sin(math.pi * seg(k.u, hit, hit + .35)))


def c04_ripple(k):
    """The whole street jumps like a rug: a wave runs out from your foot under the chairs, the guests ride it up and
    down, the dog flips over backwards, the cake jumps."""
    age = ripple_age(k)
    street_ripple(k, age)
    couple(k, age, dict(emo="shock"), dict(emo="shock"))
    guests(k, age)
    cake(k, age=age)
    m = sc_at(MSN, 1200) * PPM
    dy, rot = dy_at(k, 1250, age)
    k.c.save(); k.c.translate(1250, 1220 + dy); k.c.rotate(-rot * 3); k.c.translate(-1250, -1220)
    K1.dog(k.c, 1250, 1220, m * .8, 1, k.t, run=.2, mouth=.6)
    k.c.restore()
    ben_street(k, dict(emo="shock", look=(.8, -.1)))


def cake_flight(k):
    """cake position on its flight from the table to the groom's head (starts at the start of c04_cake_fly)."""
    from filmkit.core import registry, FPS
    st = next((s for s in registry().shots if s.action == "c04_groom"), None)
    return k.t - (st.start / FPS + .35 - 1.3) if st else k.u            # lands .35 s into c04_groom


def c04_cake_fly(k):
    """The cake jumps too — up, turning slowly, five tiers against the sky…"""
    age = cake_flight(k)
    g, b = couple(k, -1., dict(emo="shock", look=(.7, -.6)), dict(emo="shock", look=(.6, -.6)))
    hx, hy, r = g["head"]
    m = sc_at(MSN, 1100) * PPM * .9
    x, y, rot, kk = FX.cake_path(age, CAKE, (hx, hy - r * .6), 1.0, m, dur=1.3, spin=.4)
    if kk < 1:
        FX.wedding_cake(k.c, x, y, m, rot=rot)
    guests(k, -1., stare=1.)


def c04_groom(k):
    """…and lands on the groom. Splat. A cake hat, icing dripping down his face."""
    age = cake_flight(k) - 1.3
    g, b = couple(k, -1., dict(emo="shock" if age < .4 else "sad", look=(0, -.4)), dict(emo="shock", look=(-.6, -.2)))
    guests(k, -1., stare=1.)
    hx, hy, r = g["head"]
    m = sc_at(MSN, 1100) * PPM * .9
    if age < 0:
        x, y, rot, kk = FX.cake_path(age + 1.3, CAKE, (hx, hy - r * .6), 1.0, m, dur=1.3, spin=.4)
        FX.wedding_cake(k.c, x, y, m, rot=rot)
    else:
        FX.cake_on_head(k.c, hx, hy, r, m, age, ground=GROOM[1], d=1)


def c04_bride(k):
    """Close: the bride doesn't scream. Frosting on her veil. She just looks at you. Long. Flat. Unblinking."""
    g, b = couple(k, -1., dict(emo="sad"), dict(emo="neutral", look=(-.1, .05), noblink=True, blink=0., face=-.05))
    hx, hy, r = g["head"]
    FX.cake_on_head(k.c, hx, hy, r, sc_at(MSN, 1100) * PPM * .9, 5.)
    bx, by, br = b["head"]
    for j in range(4):
        oval(k.c, bx + br * (.45 + .22 * j), by - br * (.75 - .45 * j), br * .12, br * .08, "fde3ea", 1.2)   # on the veil


def c04_guilty(k):
    """You: a small embarrassed smile that dies. You shrink an inch. A bead of sweat."""
    guests(k, -1., stare=1., omit={"guest0l1","guest1l1"})
    q = seg(k.u, .3, 1.3)
    b = ben_street(k, dict(emo="smile" if q < .5 else "sad", shrug=.02 * q, look=(.8, -.1), lean=-.03 * q), x=760,
                   fl=1240)
    hx, hy, r = b["head"]
    K1.E(k.c, hx - r * .7, hy - r * .3 + 30 * q, r * .08, r * .13, "bfe6ff", 1.5)


def c04_after(k):
    """Wide: the groom sits on the kerb under his cake hat; guests dab at their suits; the bride stands very still.
    You at the edge of it all."""
    g, b = couple(k, -1., dict(emo="sad", look=(0, .4)), dict(emo="neutral", look=(-.8, .1)))
    hx, hy, r = g["head"]
    FX.cake_on_head(k.c, hx, hy, r, sc_at(MSN, 1100) * PPM * .9, 6.)
    guests(k, -1., stare=1.)
    ben_street(k, dict(emo="sad", look=(.8, -.1)), x=1120, fl=1300)


def c04_walk_away(k):
    """You walk away down the pavement, looking at your hands. It won't be the last."""
    guests(k, -1., stare=1.)
    fl = 1325
    h = hp("BEN", MSN, fl)
    x = walk_from(k, h, 1180, -1, .36)
    act(k, "BEN", x, fl, A.merge(walking(k, -1, .36, "sad"), look=(-.3, .8)),
        sc_at(MSN, fl))


CAM = {
    "c04_flick": lambda cam,u,d: dict(cam,cx=1790+10*u,z=1.81+.04*u),
    "c04_after": lambda cam,u,d: dict(cam,cy=885,z=1.10+.022*u),
    "c04_bingo_talk": lambda cam, u, d: dict(cam, cx=1460+8*u, z=1.86+.04*u),
    "c04_soft": lambda cam, u, d: dict(cam, cx=1430+4*u, z=1.92+.045*u),
    "c04_losers": lambda cam, u, d: dict(cam, cx=1450-4*u, z=1.97+.04*u),
    "c04_skip": lambda cam, u, d: dict(cam, cx=cam["cx"] - 20 * u),
    "c04_horizon": lambda cam, u, d: dict(cam, z=cam["z"] * (1 + .05 * u)),
    "c04_cake_fly": lambda cam, u, d: dict(cam, cy=cam["cy"] - 60 * math.sin(math.pi * min(1, u / 1.4))),
    "c04_walk_away": lambda cam, u, d: dict(cam, z=cam["z"] / (1 + .06 * u)),
}


def move(cam, shot, u):
    f = CAM.get(shot.action)
    if f:
        cam = f(cam, u, shot.duration)
    return K1.thump_cam(cam, shot, u)


ACT = {n: f for n, f in globals().items() if n.startswith("c04_") and callable(f)}
