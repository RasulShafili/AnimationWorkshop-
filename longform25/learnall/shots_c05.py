"""c05 COST WAVE 1 — friend 4:12–5:07. Only a hero: Rosie's goldfish → COPY 5 GILLS (the dog out of the river), the
city-hall lion → COPY 6 STONE (the steel beam breaks on his back), day/night/hour montage; Omar's tryout: the empty
front-row seat with OMAR'S #1 FAN, Ben on a talk show checking the clock, Omar misses, Copy Kid on the big screen;
Omar on the park bench: "Except a promise."; the pet-shop chameleon → COPY 7 INVISIBLE, the first power to hide."""
import math
import random

import la_kit as KT
from la_kit import (rect, A, I, CA, FX, MV, B, act, extra, idle, talk, walking, seg, lerp, ease, eout, play_move, mv,
                    box, oval, poly, line, label, halo, gradient, text, sit_at, walk_to, walk_from, touch_copy)

KI, RV, CH, CO, CON, LRN, ST, TS, FD, PKD, PS = ("kitchen", "river", "city_hall", "construction", "construction+nobeam",
                                                 "living_room:night", "stadium", "tv_studio", "field", "park:dusk",
                                                 "pet_shop+bare")
INSERTS = {"underwater_dog", "phone_flood"}
AIR = {"underwater_dog", "dog_in_current"}

CUTS = [
    ("c05_n1", [B(RV, 1250, 760, .95, "dog_in_current", "wide"),
                B(KI, 840, 700, 1.3, "copy_gills", "full"),
                B(RV, 1200, 675, .8, "underwater_dog", "close"),
                B(RV, 1000, 860, 1.25, "dog_shore", "full")], [("rosie's goldfish", .22), ("he pulls", .55), ("out of", .82)]),
    ("c05_n2", [B(CH, 450, 700, 1.4, "copy_stone", "full"),
                B(CON, 1250, 760, 1.35, "beam_breaks", "full")], [("a steel", .45)]),
    ("c05_n3", [B(PKD, 1450, 640, 1.2, "montage_day", "full"),
                B(LRN, 940, 720, 1.9, "montage_news", "medium"),
                B(KI, 1200, 675, .8, "phone_flood", "close")], [("every night", .33), ("every hour", .66)]),
    ("c05_n4", [B(ST, 1200, 700, 1.35, "empty_seat", "full"),
                B(FD, 1000, 800, 1.5, "promise_flashback", "medium")], [("ben promised", .4)]),
    ("c05_n5", [B(TS, 1200, 700, 1.0, "talk_show", "full"),
                B(TS, 1300, 640, 1.05, "checks_clock", "full")], [("he checks", .36)]),
    ("c05_n6", [B(FD, 1500, 760, 1.0, "omar_misses", "wide"),
                B(FD, 1450, 560, 1.15, "big_screen", "full")], [("on the big", .42)]),
    ("c05_o1", [B(PKD+"+seat", 1220, 780, 1.6, "omar_bench", "medium", True)], None),
    ("c05_b1", [B(PKD+"+seat", 1180, 780, 1.7, "ben_sorry", "medium", True)], None),
    ("c05_o2", [B(PKD+"+seat", 1220, 780, 1.6, "omar_copy_that", "medium", True)], None),
    ("c05_n7", [B(PS, 1217, 680, 2.6, "chameleon_leaf", "close"),
                B(PS, 1250, 760, 1.35, "touch_glass", "full")], [("ben touches", .62)]),
    ("c05_n8", [B(PS, 1300, 800, 1.3, "copy_invisible", "full")], None),
]


# ------------------------------------------------------------------ GILLS — the dog in the river
def dog_in_current(k):
    """Wide river: a small dog paddles in the current, swept along; people on the bank point and shout."""
    c = k.c
    x = 1200 + 120 * k.u
    y = 790 + 10 * math.sin(k.t * 3)
    dog(c, x, y, .9, k.t, swim=True)
    sc = KT.sc_at(RV, 1180)
    for j, sx in enumerate((1700, 1880, 2060)):
        extra(k, 60 + j, sx, 1180, A.merge(A.reach_up(-1, "shock", -.75), look=(-.8, -.3)), sc)


def dog(c, x, y, s, t, swim=False, held=False):
    """small tan dog (head + paddling paws); only the head and back above water when swimming."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if swim:
        for j in range(2):
            ph = math.sin(t * 9 + j * 3)
            oval(c, -20 + 30 * j + 6 * ph, 18, 8, 6, "c98d4e", 2)
        oval(c, -10, 8, 40, 16, "d9a066", 2.5)
    if held:                                             # whole wet dog in his arms: body, legs, tail
        oval(c, -18, 14, 42, 22, "d9a066", 2.5)
        for dx in (-40, -24, 0, 14):
            line(c, [(dx, 26), (dx - 2, 48)], "c98d4e", 7)
        line(c, [(-58, 8), (-76, -6)], "c98d4e", 6)
    oval(c, 26, -8, 22, 20, "d9a066", 2.5)
    poly(c, [(14, -24), (8, -44), (24, -28)], "9a6a3a", 2)
    oval(c, 44, -4, 10, 7, "d9a066", 2)
    oval(c, 52, -6, 4, 3, "1d1f26", 0, 1, out=False)
    oval(c, 32, -12, 3, 3, "1d1f26", 0, 1, out=False)
    c.restore()
    if swim:
        oval(c, x, y + 14 * s, 70 * s, 10 * s, "e8ffff", 2, .6)


def copy_gills(k):
    """COPY #5 — that morning in the kitchen: Ben taps Rosie's goldfish bowl; chime; gills open on his neck,
    orange fins at his wrists; the GILLS bar fills."""
    import la_sets_town as LT
    rig = touch_copy(k, 960, 1090, KT.sc_at(KI, 1090), -1, (840, 750), "gills", 5, .35)
    act(k, "ROSIE", 520, 1100, A.merge(idle(k, 1, "shock"), look=(.8, -.1)), KT.sc_at(KI, 1100))


def underwater_dog(k):
    """Underwater: gills flaring, Ben swims down through the green-blue water, tucks the dog under his arm."""
    c = k.c
    KT.underwater_bg(c, k.t)
    play_move(k, mv("underwater_swim", k.u, 300, 560, 700, 1, dog=True))
    KT.bars(k, k.rigs["BEN"], 5)


def dog_shore(k):
    """He wades out onto the bank with the wet dog in his arms; the crowd cheers and films."""
    c = k.c
    sc = KT.sc_at(RV, 1180)
    h = KT.hb(sc)
    x, w = walk_to(k, h, 980, 1, .6, t_stop=k.dur * .7)
    rig = act(k, "BEN", x, 1180, A.merge(walking(k, 1, .6, "happy") if w else idle(k, 1, "happy"), form="gills", blend=1,
                                         reach={"l": (.22, -.5), "r": (.14, -.56)}), sc)
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    dog(c, (lx + rx) / 2 + 6, (ly + ry) / 2 - 22, 1.3, k.t, held=True)
    KT.on_hands(k, "BEN")
    for j in range(10):                                             # dripping water
        q = (k.t * 1.3 + j * .1) % 1
        oval(c, x - .1 * h + (j * 23) % 70, 1180 - .5 * h + q * .5 * h, 4, 6, "bfefff", 0, 1 - q, out=False)
    KT.crowd(k, (1350, 1500, 1650, 1800, 1950), 1180, sc, seed=70, d=-1, phones=.2, cheer=.9)


# ------------------------------------------------------------------ STONE — the lion, the beam
def copy_stone(k):
    """COPY #6 — City Hall: Ben puts his palm on the stone lion's paw; chime; grey stone runs over his skin."""
    touch_copy(k, 300, 1100, KT.sc_at(CH, 1100), 1, (420, 800), "stone", 6, .3)


BEAM_X = 1250


def beam_breaks(k):
    """Construction site: the steel beam slips off the crane hook and swings at the crowd — Ben (stone) steps in;
    it hits his back and snaps in two; dust; he stands."""
    c = k.c
    sc = KT.sc_at(CO, 1100)
    h = KT.hb(sc)
    KT.crowd(k, (720, 860, 1000), 1080, KT.sc_at(CO, 1080), seed=80, d=1, emo="shock")
    play_move(k, mv("stone_block", k.u * .85, 1180, 1100, h, 1))
    KT.bars(k, k.rigs["BEN"], 6)


# ------------------------------------------------------------------ montage: day / night / hour
def montage_day(k):
    """Every day, a new power: wings out, Ben lifts a cat down from the top of a park tree to a girl."""
    c = k.c
    sc = KT.sc_at(PKD, 1070)
    land = ease(k.p / .6)
    rig = act(k, "BEN", 1450, 1070 - 200 * (1 - land), A.merge(idle(k, -1, "happy"), form="wings", blend=1, motion_yaw=-.3,
                                                                flap=.6 * math.sin(k.t * 9) * (1 - land),
                                                                reach={"r": (-.24, -.55), "l": (-.16, -.5)}), sc)
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    cx, cy = (lx + rx) / 2, (ly + ry) / 2 - 14
    oval(c, cx, cy, 40, 26, "f2a65a", 2.5)                          # the cat in his hands: body, head, ears, tail
    oval(c, cx - 44, cy - 20, 22, 20, "f2a65a", 2.5)
    for dx in (-58, -34):
        poly(c, [(cx + dx, cy - 34), (cx + dx + 4, cy - 52), (cx + dx + 10, cy - 34)], "f2a65a", 1.5)
    oval(c, cx - 50, cy - 22, 3, 3, "1d1f26", 0, 1, out=False); oval(c, cx - 38, cy - 22, 3, 3, "1d1f26", 0, 1, out=False)
    line(c, [(cx + 38, cy - 4), (cx + 62, cy - 30), (cx + 58, cy - 46)], "f2a65a", 7)
    KT.on_hands(k, "BEN")
    extra(k, 90, 1250, 1070, A.merge(idle(k, 1, "happy"), reach={"l": (.25, -.9), "r": (.18, -.85)}), sc * .62, 1.76)


def montage_news(k):
    """Every night, the news: the living-room TV shows COPY KID; the glow on the dark room."""
    c = k.c
    x, y, w, h = 722, 610, 436, 245
    gradient(c, x, y, w, h, "1d2a4a", "2b3c6a")
    with KT.no_rec():
        I.draw_char(c, CA.CAST["BEN"], x + w * .5, y + h * .95, h * .8, dict(form="wings", emo="happy"), k.t)
    box(c, x + 10, y + h - 50, w - 20, 40, "ffffff", 3)
    text(c, "COPY KID SAVES DOG", x + w / 2, y + h - 30, 22, "1d1f26")
    box(c, x + 14, y + 12, 60, 24, "e0283c", 3); text(c, "LIVE", x + 44, y + 24, 16, "ffffff")
    k.post.append(lambda: halo(c, 940, 740, 520, 300, "9fc4ff", .25))


def phone_flood(k):
    """Every hour, his phone: notifications pile up faster than he can read — 99+."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "2a3b5e", "141a2b")
    r = KT.phone_body(c, 1200, 690, 680, 1240, sleeve=False)
    sx, sy, sw, sh = r
    gradient(c, sx, sy, sw, sh, "eef1f8", "dfe5f0")
    msgs = ("@CopyKid interview?", "Can you copy flying for my show?", "COPY KID!!!", "Mom: dinner", "Fan club 2.0",
            "Omar: you coming saturday?", "Newspaper: comment?", "Dad: missed call")
    n = int(len(msgs) * min(1, k.p * 1.3)) + 1
    for j in range(min(n, len(msgs))):
        y = sy + sh * .05 + j * 135
        box(c, sx + 24, y, sw - 48, 115, "ffffff", 18)
        text(c, msgs[-1 - j] if False else msgs[j], sx + 60, y + 58, 34, "1d1f26" if "Omar" not in msgs[j] else "2f8f4a", "l")
    box(c, sx + sw - 150, sy + 20, 130, 64, "e0283c", 30)
    text(c, "99+", sx + sw - 85, sy + 52, 40, "ffffff")


# ------------------------------------------------------------------ Omar's tryout
def empty_seat(k):
    """Stadium, front row: one empty seat; a hand-made sign OMAR'S #1 FAN propped on it."""
    c = k.c
    sc = KT.sc_at(ST, 1080) * .7
    for j, key in enumerate(("seat1", "seat2", "seat6", "seat7")):
        KT.sit_at(k, None, ST, key) if False else None
        import la_sets as LS
        sx, sy = LS.MARKS["stadium"]["seats"][key]
        h = (1080 - sy) / (I.SEAT_HEIGHT + .034)
        p = MV.seated(1 if j < 2 else -1); p.update(emo="happy", seat_contact=1., look=(0, -.2))
        MV._mq_seat(c, sx - .16 * h, sx + .14 * h, 1080 - I.SEAT_HEIGHT * h)
        I.draw_char(c, CA.extra(100 + j), sx + (.133 if j < 2 else -.133) * h, 1080, h, KT.finish(k, "S%d" % j, p), k.t)


def promise_flashback(k):
    """Warm memory: Omar and Ben bump fists — "front row, promise"."""
    c = k.c
    sc = KT.sc_at(FD, 1150)
    bump = ease(seg(k.p, .2, .5))
    act(k, "OMAR", 1130, 1150, A.merge(idle(k, -1, "happy"), reach={"r": (-.3, -.62 + .02 * bump)}, look=(-.6, 0)), sc)
    act(k, "BEN", 870, 1150, A.merge(idle(k, 1, "happy"), reach={"l": (.3, -.62)}, look=(.6, 0)), sc)
    c.set_source_rgba(1, .86, .6, .14); c.paint()


def talk_show(k):
    """TV studio: Ben (gills? no — normal) in the guest chair, the host laughing, APPLAUSE lit, audience clapping."""
    sit_at(k, "BEN", TS, "guest", 1, dict(emo="happy", look=(.6, 0), reach={"l": (.22, -.5 + .05 * math.sin(k.t * 3))}))
    import la_sets as LS
    sx, sy = LS.MARKS["tv_studio"]["seats"]["host"]
    h = KT.hs(TS, 1100)
    p = MV.seated(-1); p.update(emo="happy", seat_contact=1., look=(-.6, 0), mouth=.4 * abs(math.sin(k.t * 7)))
    MV._mq_seat(k.c, sx - .14 * h, sx + .16 * h, 1100 - I.SEAT_HEIGHT * h)
    I.draw_char(k.c, CA.extra(4), sx - .133 * h, 1100, h * 1.02, KT.finish(k, "HOST2", p), k.t)
    if int(k.t * 3) % 2:
        halo(k.c, 1200, 205, 260, 70, "ff6b8a", .45)


def checks_clock(k):
    """He glances at the studio clock — the tryout is starting now — and stays in the chair, smiling for the cameras."""
    c = k.c
    sit_at(k, "BEN", TS, "guest", 1, dict(emo="neutral" if k.p < .6 else "smile", look=(.9, -.6) if k.p < .6 else (.2, 0),
                                          face=.6 if k.p < .6 else 0))
    import la_sets as LS                                 # the host stays in his chair (laC QA)
    sx, sy = LS.MARKS["tv_studio"]["seats"]["host"]
    h = KT.hs(TS, 1100)
    p = MV.seated(-1); p.update(emo="happy", seat_contact=1., look=(-.6, 0), mouth=.3 * abs(math.sin(k.t * 6)))
    MV._mq_seat(k.c, sx - .14 * h, sx + .16 * h, 1100 - I.SEAT_HEIGHT * h)
    I.draw_char(k.c, CA.extra(4), sx - .133 * h, 1100, h * 1.02, KT.finish(k, "HOST2", p), k.t)
    k.post.append(lambda: halo(c, 2011, 443, 90, 90, "fff6dc", .35 * math.sin(math.pi * seg(k.p, .1, .6))))


def omar_misses(k):
    """Field: Omar shoots — high and wide; the ball sails over the bar. He looks up at the big screen."""
    c, u = k.c, k.u
    sc = KT.sc_at(FD, 1100)
    h = CA.height("OMAR") * sc
    tk = k.dur * .25
    p = A.merge(idle(k, 1, "focused" if u < tk + .3 else "sad"), look=(.8, -.3 * seg(k.p, .5, .8)), motion_yaw=.95)
    kk = math.sin(math.pi * seg(u, tk - .2, tk + .25))
    p["ankles"] = {"l": (.06 + .2 * kk, -.04 - .08 * kk), "r": (-.05, -.04)}
    act(k, "OMAR", 1300, 1100, p, sc)
    e = seg(u, tk, tk + 1.2)
    KT.ball(c, lerp(1300 + .14 * h, 2250, e), lerp(1100 - .05 * h, 560, e) - 260 * math.sin(math.pi * e), .06 * h, u * 10)


def big_screen(k):
    """The giant screen over the field: the talk show — Copy Kid waving at the camera."""
    c = k.c
    x, y, w, h = 1350, 140, 640, 360
    KT.set_picture(c, "tv_studio", x, y, w, h, (500, 200, 1400, 788))
    with KT.no_rec():
        I.draw_char(c, CA.CAST["BEN"], x + w * .62, y + h * 1.05, h * .9,
                    dict(emo="happy", motion_yaw=.2, reach={"l": (.3, -.95 + .08 * math.sin(k.t * 10))}), k.t)
    box(c, x + 10, y + h - 46, w - 20, 36, "ffffff", 3)
    text(c, "COPY KID — LIVE", x + w / 2, y + h - 28, 24, "1d1f26")
    act(k, "OMAR", 1150, 1000, A.merge(idle(k, 1, "sad"), look=(.4, -1), motion_yaw=.5), KT.sc_at(FD, 1000))


# ------------------------------------------------------------------ the bench
BENCH_SEATS = {"OMAR": (1290, 965), "BEN": (1040, 965)}      # laC QA: heads apart


def park_seat(k):
    c = k.c
    sy = 1070 - I.SEAT_HEIGHT * CA.height("OMAR") * KT.sc_at(PKD,1070)
    for x in (1012,1310):
        box(c,x,sy-146,17,1070-sy+146,"414252",4)
        box(c,x-7,1059,31,11,"353444",3)
    for j in range(3):
        y = sy-151+j*39
        box(c,978,y,374,33,"c96b32",5)
        rect(c,983,y+3,364,5,"ffb459")
        for x in (1020,1318):
            oval(c,x,y+17,4,4,"505063",1)
    box(c,970,sy,390,24,"b65929",5)
    rect(c,974,sy+2,382,7,"ffae50")


def bench_sit(k, who, d, over):
    x, sy = BENCH_SEATS[who]
    h = CA.height(who) * KT.sc_at(PKD, 1070)
    p = MV.seated(d); p.update(over); p["seat_contact"] = 1.; p.setdefault("face_yaw", .45 * d)
    MV._mq_seat(k.c, x - .16 * h, x + .16 * h, 1070 - I.SEAT_HEIGHT * h)
    return act(k, who, x + d * .133 * h, 1070, p, KT.sc_at(PKD, 1070))


def omar_bench(k):
    """Dusk, the park bench: Ben lands beside him, wings folding; Omar does not look up."""
    park_seat(k)
    sc = KT.sc_at(PKD, 1070)
    land = ease(seg(k.p, 0, .35))
    bench_sit(k, "OMAR", -1, dict(emo="sad", look=(-.2, .7)))
    act(k, "BEN", 895, 1070 - 200 * (1 - land), A.merge(idle(k, 1, "neutral"), form="wings", blend=1 - .9 * land,
                                                        flap=.5 * (1 - land), look=(.6, .2)), sc)


def ben_sorry(k):
    park_seat(k)
    sc = KT.sc_at(PKD, 1070)
    bench_sit(k, "OMAR", -1, dict(emo="sad", look=(-.2, .7)))
    bench_sit(k, "BEN", 1, dict(emo="sad", look=(.6, .1)))


def omar_copy_that(k):
    park_seat(k)
    sc = KT.sc_at(PKD, 1070)
    stand = ease(seg(k.p, .55, .95))
    x, sy = BENCH_SEATS["OMAR"]
    h = CA.height("OMAR") * sc
    p = I.sit_down(1 - stand)                            # stands up off the bench (mirrored to face left)
    q = MV.seated(-1)
    p.update(motion_yaw=-p["motion_yaw"], root_x=-p["root_x"], lean=-p["lean"], ankles=q["ankles"], emo="angry",
             look=(-.5, .2), face_yaw=-.45)
    p.pop("la", None); p.pop("ra", None)
    if stand < .5:
        MV._mq_seat(k.c, x - .16 * h, x + .16 * h, 1070 - I.SEAT_HEIGHT * h)
        p["seat_contact"] = 1.
    act(k, "OMAR", x - .133 * h, 1070, p, sc)
    bench_sit(k, "BEN", 1, dict(emo="sad", look=(.6, .1)))


# ------------------------------------------------------------------ INVISIBLE — the chameleon
def chameleon_leaf(k):
    """Close on the shop-window terrarium: the chameleon's colours drain into the green of its leaf."""
    chameleon_fade(k.c, ease(seg(k.p, .1, .8)))


def chameleon_fade(c, kk):
    from la_sets_town import pet_chameleon
    c.save()
    c.translate(951,585)
    c.scale(1.75,1.75)
    pet_chameleon(c, kk)
    c.restore()


def touch_glass(k):
    """Ben touches the shop window with one finger, right over the chameleon."""
    chameleon_fade(k.c, 1.)
    sc = KT.sc_at(PS, 1070)
    h = KT.hb(sc)
    reach = A.to_reach(1330, 1070, h, (1250, 760))
    act(k, "BEN", 1330, 1070, A.merge(idle(k, -1, "sad"), reach={"r": reach}, look=(-.8, -.3), motion_yaw=-.7), sc)


def copy_invisible(k):
    """COPY #7 — chime; a shimmer runs over him and he fades to a ripple of glass… gone. INVISIBLE bar fills."""
    chameleon_fade(k.c, 1.)
    tt = KT.copy_t(k, .25)
    play_move(k, mv("transform_invisible", tt, 1330, 1070, KT.hb(KT.sc_at(PS, 1070)), -1))


def overlay(c, shot, u, t, camera):
    if shot.action == "promise_flashback":
        c.set_source_rgba(1, .86, .6, .10); c.paint()


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "omar_misses":
        cam = dict(cam); cam["cx"] = lerp(1350, 1800, ease(seg(p, .2, .8)))
    if a == "chameleon_leaf":
        cam = dict(cam); cam["z"] *= 1 + .06 * p
    return cam


ACT = dict(dog_in_current=dog_in_current, copy_gills=copy_gills, underwater_dog=underwater_dog, dog_shore=dog_shore,
           copy_stone=copy_stone, beam_breaks=beam_breaks, montage_day=montage_day, montage_news=montage_news,
           phone_flood=phone_flood, empty_seat=empty_seat, promise_flashback=promise_flashback, talk_show=talk_show,
           checks_clock=checks_clock, omar_misses=omar_misses, big_screen=big_screen, omar_bench=omar_bench,
           ben_sorry=ben_sorry, omar_copy_that=omar_copy_that, chameleon_leaf=chameleon_leaf, touch_glass=touch_glass,
           copy_invisible=copy_invisible)
