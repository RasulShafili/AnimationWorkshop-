"""c02 THE WRECK (isC1 2026-12-21) — ferry exterior; the deck (CLASS TRIP, selfies, Ms. Park counting); you with the
engine manual; 'the left engine is lying'; first-grade flashback; Omar + dolphins; Rosie's paper boats (14);
the engine EXPLODES (impact frames); the storm tilts the deck; 30 jackets / 32 people (genius); yours goes to Omar;
morning on the beach; Ms. Park on her crate: 'Ben. You're in charge.' Fast cutting (~2 s), camera always moving."""
import math

import is_kit as KT
import is_kit_c1 as K1
import is_fx as F
import is_moves as M
import is_action as AX
import cast as CA
from is_kit import B, act, mv, seg, lerp, eout, sc_at, cue
from is_kit_c1 import ease, clamp, place

FE, FS, FR, BE, CL = "ferry", "ferry:storm", "ferry_rail", "beach", "classroom"

INSERTS = {"c02_fourteen"}
AIR = set()
# c02_storm_tilt: the whole deck (floor + kids) rolls inside F.ferry_tilt, so the kids drift on screen with the deck
WAIVE = {"SLIDE_NO_STEPS": {"c02_storm_tilt"}}
NO_NEAR = {"c02_ferry_ext", "c02_fourteen", "c02_ben_lying", "c02_omar_crisps", "c02_only_one", "c02_count_genius",
           "c02_omar_face", "c02_ben_smile", "c02_rosie_fold", "c02_teacher_cry", "c02_hatch_rumble"}

CUTS = [
    ("c02_n1", [B(FE, 1200, 675, .8, "c02_ferry_ext", "wide"),
                B(FE, 1100, 760, 1.05, "c02_deck_selfie", "wide"),
                B(FE, 560, 800, 1.6, "c02_park_count", "full"),
                B(FE, 1420, 830, 2.0, "c02_manual", "medium")], [("thirty", .3, -.2), ("one", .5, -.1), ("and", .62, -.1)]),
    ("c02_b1", [B(FE, 1440, 800, 2.4, "c02_ben_lying", "medium", True)], None),
    ("c02_n2", [B(FE, 1100, 760, 1.25, "c02_nobody", "wide"),
                B(FE, 900, 800, 1.85, "c02_nobody_selfie", "medium"),
                B(CL, 1150, 700, 1.0, "c02_first_grade", "wide"),
                B(CL, 1650, 700, 2.4, "c02_teacher_cry", "close")], [("nobody", .25, -.1), ("in", .5, -.1), ("she", .85, -.1)]),
    ("c02_o1", [B(FR, 1250, 800, 1.6, "c02_omar_dolphins", "full", True)], None),
    ("c02_n3", [B(FR, 1220, 930, 2.6, "c02_omar_crisps", "close"),
                B(FR, 1050, 830, 1.7, "c02_ben_omar_rail", "full"),
                B(FR, 1220, 920, 2.6, "c02_only_one", "close")], [("he", .45, -.1), ("he's", .75, -.1)]),
    ("c02_n4", [B(FE, 760, 820, 1.5, "c02_rosie_walk", "full"),
                B(FE, 820, 790, 2.6, "c02_rosie_fold", "close"),
                B(FE, 1200, 675, .8, "c02_fourteen", "close")], [("every", .4, -.1), ("you've", .75, -.1)]),
    ("c02_r1", [B(FE, 700, 800, 1.9, "c02_rosie_keep", "medium", True)], None),
    ("c02_n5", [B(FE, 1680, 800, 2.3, "c02_hatch_rumble", "medium"),
                B(FE, 1450, 700, 1.1, "c02_engine_boom", "wide")], [("it", .7, -.15)]),
    ("c02_n6", [B(FS, 1200, 700, .95, "c02_storm_tilt", "wide"),
                B(FS, 1200, 760, 2.4, "c02_count_genius", "close"),
                B(FS, 2050, 900, 1.5, "c02_jackets_grab", "full")], [("you", .3, -.1), ("there", .75, -.1)]),
    ("c02_n7", [B(FS, 1200, 800, 1.6, "c02_give_jacket", "full"),
                B(FS, 1330, 950, 2.6, "c02_omar_face", "close")], [("you", .5, -.1)]),
    ("c02_n8", [B(BE, 1300, 600, .85, "c02_morning_beach", "wide"),
                B(BE, 1000, 900, 1.3, "c02_kids_wake", "full"),
                B(BE, 1500, 860, 2.0, "c02_park_crate", "medium"),
                B(BE, 1450, 700, 1.3, "c02_no_home", "full")], [("thirty", .35, -.1), ("one", .55, -.1), ("and", .8, -.1)]),
    ("c02_p1", [B(BE, 1420, 850, 2.2, "c02_park_talk", "medium", True)], None),
    ("c02_n9", [B(BE, 1150, 820, 1.15, "c02_listening", "wide"),
                B(BE, 1080, 880, 3.0, "c02_ben_smile", "close")], [("people", .5, -.1)]),
]

K1.CAM.update({
    "c02_ferry_ext": dict(z=(1.0, 1.25), x=(-150, 100), curve="lin"),
    "c02_deck_selfie": dict(z=(1., 1.07), x=(-120, 80), curve="lin"),
    "c02_park_count": dict(z=(1., 1.1), x=(-40, 40)),
    "c02_manual": dict(z=(1.15, 1.0), curve="whip"),
    "c02_ben_lying": dict(z=(1., 1.08), x=(0, 30), curve="lin"),
    "c02_nobody": dict(z=(1., 1.05), x=(100, -100), curve="lin"),
    "c02_first_grade": dict(z=(1., 1.1), curve="lin"),
    "c02_teacher_cry": dict(z=(1., 1.12), curve="lin"),
    "c02_omar_dolphins": dict(z=(1., 1.08), x=(-40, 40), curve="lin"),
    "c02_omar_crisps": dict(z=(1.1, 1.0), curve="whip"),
    "c02_only_one": dict(z=(1., 1.15), curve="lin"),
    "c02_rosie_walk": dict(z=(1., 1.06), x=(80, -60), curve="lin"),
    "c02_rosie_fold": dict(z=(1., 1.12), curve="lin"),
    "c02_fourteen": dict(z=(1., 1.0), x=(-200, 200), curve="lin"),
    "c02_rosie_keep": dict(z=(1., 1.06), curve="lin"),
    "c02_hatch_rumble": dict(z=(1., 1.18), curve="lin", shake=16),
    "c02_engine_boom": dict(z=(1.12, .95), curve="whip"),
    "c02_storm_tilt": dict(z=(1., 1.05), rot=(-.04, .05), curve="lin", shake=6, shake_flat=True),
    "c02_count_genius": dict(z=(1., 1.15), curve="lin", shake=4, shake_flat=True),
    "c02_jackets_grab": dict(z=(1., 1.08), rot=(.03, -.03), curve="lin"),
    "c02_give_jacket": dict(z=(1., 1.08), rot=(-.02, .02), curve="lin"),
    "c02_omar_face": dict(z=(1., 1.12), curve="lin"),
    "c02_morning_beach": dict(z=(1.15, 1.0), y=(-80, 0), curve="ease"),
    "c02_kids_wake": dict(z=(1., 1.06), x=(-120, 120), curve="lin"),
    "c02_park_crate": dict(z=(1., 1.1), curve="lin"),
    "c02_no_home": dict(z=(1., 1.12), curve="lin"),
    "c02_park_talk": dict(z=(1., 1.06), curve="lin"),
    "c02_listening": dict(z=(1., 1.1), curve="lin"),
    "c02_ben_smile": dict(z=(1.1, 1.0), curve="whip"),
})

AX.HITS.update({
    "c02_engine_boom": [(-.15, 1.0, "debris")],
    "c02_count_genius": [(-.3, .5, "none")],
    "c02_manual": [(-.5, .3, "none")],
})
AX.THUMPS.update({"c02_jackets_grab": [.55]})


def move(cam, shot, u):
    return K1.move(cam, shot, u, ("c02_",))


def overlay(c, shot, u, t, camera):
    if shot.action in ("c02_storm_tilt", "c02_count_genius", "c02_jackets_grab", "c02_give_jacket", "c02_omar_face"):
        c.save(); c.scale(1920 / 2400, 1080 / 1350)
        F.rain(c, t, 1.)
        c.restore()


# ------------------------------------------------------------------ helpers
def deck_kids(k, rows, mood="idle", stage=FE, look_at=None, seed=0):
    """rows = [(floor, [x …])]: island kids on the deck at true depth scale."""
    j = seed
    for fl, xs in rows:
        for x in xs:
            d = (1 if look_at > x else -1) if look_at is not None else (1 if (j * 7) % 3 else -1)
            md = mood(j) if callable(mood) else mood
            p = KT.kid_pose(k, j, d, md)
            KT.extra(k, j, x, fl, p, sc_at(stage, fl))
            j += 1


def selfie(k, i, x, fl, d, stage=FE):
    """a kid holding a phone up at arm's length (hand ON the phone), grinning."""
    who = CA.extra(i)
    a, b = M.lead(d)
    p = M._base(d, .4, emo="happy", reach={a: (d * .26, -.86), b: (-d * .04, -.42)}, mouth=.4,
                look=(.7 * d, -.3))
    sc = sc_at(stage, fl)
    r = KT.extra(k, i, x, fl, p, sc)
    hx, hy = r["hands"][a]
    h = r["h"]
    KT.box(k.c, hx - .025 * h, hy - .07 * h, .05 * h, .09 * h, "2a2d36", .008 * h, max(1, .003 * h))
    if (k.t * 2.5 + i) % 3 < .08:
        KT.halo(k.c, hx, hy - .03 * h, .1 * h, .1 * h, "ffffff", .9)
    return r


def storm_deck(k):
    """repaint the storm deck tilted: far (level horizon), then mid + jackets inside ferry_tilt."""
    KT.paint_layer(k.c, FS, "far")
    return F.ferry_tilt(k.c, k.t, 1.)


def deck_layers(k):
    KT.paint_layer(k.c, FS, "mid")
    KT.paint_layer(k.c, FS, "jackets")


# ------------------------------------------------------------------ c02_n1
def c02_ferry_ext(k):
    """the class-trip ferry at real scale (38 m) on a calm sea, a white wake; slow push."""
    K1.open_sea(k, 620)
    K1.ferry_ext(k.c, 1150, 820, 34, k.t)


def c02_deck_selfie(k):
    """the deck: kids milling under CLASS TRIP, two selfies flashing."""
    deck_kids(k, [(1000, [925, 1130]), (1110, [320, 1530, 1890]), (1170, [180, 1050, 2250])])
    selfie(k, 7, 1340, 960, -1)
    selfie(k, 8, 640, 1110, 1)


def c02_park_count(k):
    """Ms. Park (tall adult) counting heads with a pointing finger, the door behind."""
    deck_kids(k, [(1040, [845, 960]), (1150, [1070])], look_at=560)
    fl = 1110
    p = M.point(k.t, 1, "PARK", "smile")
    mv(k, "point", "PARK", 560, fl, 1, sc_at(FE, fl), over=p)


def c02_manual(k):
    """you, by the engine hatch, nose in a thick ENGINE MANUAL — genius rings tick on, a cyan arrow at the hatch."""
    fl = 1080
    r = place(k, "BEN", "notebook", 1380, fl, 1, FE, genius=.5)
    hx, hy, R = r["head"]
    age = KT.hit_age(k)
    if age > 0:
        K1.glow_arc(k.c, [(hx + 1.4 * R, hy - .5 * R), (1640, 860)], a=min(1, age * 3), w=3, dash=[14, 10])
        K1.formula(k, "ENGINE L: 31 °C ↑", 1640, 780, 34, t0=k.lu - age + .1)


def c02_ben_lying(k):
    """'The left engine is lying.' — you look up from the manual at the hatch (dialogue)."""
    fl = 1080
    p = M.talk(k.t, 1, "BEN", "focused")
    a, b = M.lead(1)
    r = place(k, "BEN", "notebook", 1380, fl, 1, FE, genius=.35)
    K1.formula(k, "≠", 1640, 800, 60, t0=.6)


# ------------------------------------------------------------------ c02_n2
def c02_nobody(k):
    """nobody listens: the kids all turned away, selfies; you mid-sentence at the back, finger up."""
    deck_kids(k, [(1070, [700, 900]), (1110, [400, 1700, 1900])], look_at=200)
    selfie(k, 3, 1150, 1000, -1)
    selfie(k, 4, 1500, 1130, -1)
    p = M.talk(k.t, 1, "BEN", "focused")
    place(k, "BEN", "point", 1300, 900, -1, FE, over=dict(M.point(k.t, -1, "BEN", "focused"), mouth=.3))


def c02_nobody_selfie(k):
    """close on the selfie: three kids grin at a phone, your raised finger photobombs in the back."""
    selfie(k, 5, 700, 1110, 1)
    for j, x in enumerate((830, 960)):
        p = M.idle(k.t, -1, "BEN", "happy")
        p["look"] = (-.6, -.2)
        KT.extra(k, 9 + j, x, 1110, p, sc_at(FE, 1110))
    place(k, "BEN", "point", 1130, 930, -1, FE, over=dict(M.point(k.t, -1, "BEN", "sad"), mouth=.2))


def c02_first_grade(k):
    """flashback (warm tint): six-year-old you at the board correcting 7 × 8 = 54 → 56; the teacher frozen."""
    c = k.c
    x0, y0, w, h = KT.S.marks(CL)["board_rect"]
    KT.text(c, "7 × 8 = 54", x0 + w * .3, y0 + h * .35, 70, "f4f4ee")
    if k.u > .5:
        K1.line(c, [(x0 + w * .3 + 90, y0 + h * .35 - 30), (x0 + w * .3 + 210, y0 + h * .35 + 30)], "ff6a6a", 8)
        KT.text(c, "56", x0 + w * .3 + 160, y0 + h * .62, 80, "9ff3ff")
    fl = 1060
    mv(k, "point", "BEN", 1300, fl, 1, sc_at(CL, fl) * .72, over=M.point(k.t, 1, "BEN", "smile", True))
    p = M.surprised(k.t, -1, "PARK", 1.)
    p["emo"] = "shock"
    KT.extra(k, 1, 1650, 1060, p, sc_at(CL, 1060) * 1.45)
    K1.memory_tint(k)


def c02_teacher_cry(k):
    """the teacher (adult extra) bursts into tears; little you blinks."""
    p = M.idle(k.t, -1, "BEN", "cry")
    p["emo"] = "cry"
    p["look"] = (-.4, -.1)
    KT.extra(k, 1, 1650, 1060, p, sc_at(CL, 1060) * 1.45)
    K1.memory_tint(k)


# ------------------------------------------------------------------ c02_o1 / n3
def rail_scene(k, dolphins=True, omar="point", ben="sick"):
    KT.paint_layer(k.c, FR, "far")
    if dolphins:
        F.dolphins(k.c, 1500, 700, k.t)
    KT.paint_layer(k.c, FR, "mid")
    fl = 1110
    if ben:
        p = M.idle(k.t, 1, "BEN", "sad" if ben == "sick" else "neutral")
        p["fx"] = {"sweat"} if ben == "sick" else set()
        a, b = M.lead(1)
        p["reach"] = {a: (.15, -.46), b: (-.02, -.40)}
        act(k, "BEN", 950, fl, p, sc_at(FR, fl))
    sc = sc_at(FR, fl)
    if omar == "point":
        p = M.point(k.t, 1, "OMAR", "happy", high=True)
        r = mv(k, "point", "OMAR", 1250, fl, 1, sc, over=p)
    else:
        p = M.talk(k.t, -1, "OMAR", "happy") if omar == "talk" else M.idle(k.t, -1, "OMAR", "happy")
        r = act(k, "OMAR", 1220, fl, p, sc)
    return r


def crisps(k, r, d):
    """crisp bag in Omar's trailing hand (hand ON the bag)."""
    a, b = M.lead(d)
    hx, hy = r["hands"][b]
    h = r["h"]
    K1.poly(k.c, [(hx - .05 * h, hy - .02 * h), (hx + .05 * h, hy - .02 * h), (hx + .045 * h, hy + .1 * h),
                  (hx - .045 * h, hy + .1 * h)], "f3c331", max(1, .004 * h))
    KT.text(k.c, "CRISPS", hx, hy + .045 * h, .025 * h, "c0392b")


def c02_omar_dolphins(k):
    """'Bro. Dolphins.' — Omar at the rail, pointing out to sea, crisps in the other hand; dolphins leap."""
    r = rail_scene(k)
    crisps(k, r, 1)


def c02_omar_crisps(k):
    """Omar close, munching, delighted."""
    r = rail_scene(k, dolphins=False, omar="talk", ben=None)
    crisps(k, r, -1)


def c02_ben_omar_rail(k):
    """you (green, seasick) and Omar at the rail; he offers you a crisp."""
    r = rail_scene(k, dolphins=True, omar="idle")
    crisps(k, r, -1)


def c02_only_one(k):
    """push in on Omar's grin, your cyan formulas drifting behind him, ignored."""
    r = rail_scene(k, dolphins=False, omar="idle", ben=None)
    hx, hy, R = r["head"]
    K1.formula(k, "∫ e^x dx", hx - 2.3 * R, hy - 1.4 * R, .4 * R, t0=k.lu - k.u)
    K1.formula(k, "π r²", hx + 2.0 * R, hy - 1.6 * R, .4 * R, t0=k.lu - k.u + .3)


# ------------------------------------------------------------------ c02_n4 / r1
def ben_bench(k, emo="neutral"):
    p = M.sit(k.t, 1, "BEN", emo=emo, hands="knees")
    return KT.sit_plate(k, "BEN", FE, "bench_a1", d=1, over=p)


def c02_rosie_walk(k):
    """Rosie (pigtails, pink) walks over to your bench, notebook page in hand."""
    ben_bench(k)
    fl = 1110
    x, moving = KT.walk_to(k, "ROSIE", sc_at(FE, fl), 820, -1, t_stop=k.dur * .8)
    KT.walker(k, "ROSIE", x, fl, -1, moving, sc_at(FE, fl), emo="smile")


def c02_rosie_fold(k):
    """close: Rosie's fingers fold the page into a boat."""
    ben_bench(k, "smile")
    place(k, "ROSIE", "fold_boat", 820, 1110, -1, FE)


def c02_fourteen(k):
    """insert: 14 paper boats in a row on your shelf at home, numbered 1 … 14 (slow pan)."""
    c = k.c
    KT.gradient(c, 0, 0, 2400, 1350, "f3e3c8", "d9bf98")
    KT.box(c, -40, 820, 2480, 60, "a8743f", 6, 3)
    KT.box(c, -40, 1220, 2480, 60, "a8743f", 6, 3)
    for i in range(14):
        row, j = divmod(i, 7)
        F.paper_boat(c, 240 + j * 320 + 80 * row, 822 + 400 * row, 30, number=i + 1, width=250)


def c02_rosie_keep(k):
    """'Don't calculate it. Just keep it.' — Rosie sets the boat on your manual (dialogue)."""
    ben_bench(k, "smile")
    fl = 1110
    p = M.talk(k.t, -1, "ROSIE", "smile")
    r = place(k, "ROSIE", "fold_boat", 820, fl, -1, FE, over=dict(p, **{k_: v for k_, v in
                                                                         M.fold_boat(k.t, -1, "ROSIE", 1.).items()
                                                                         if k_ in ("reach", "_paper")}))


# ------------------------------------------------------------------ c02_n5
def c02_hatch_rumble(k):
    """the engine hatch: it shudders, bolts hop, grey puffs leak — anticipation."""
    x, y = KT.S.marks(FE)["props"]["engine_smoke"]
    q = seg(k.u, 0, k.dur)
    F.smoke(k.c, x, y, k.t, 20 + 25 * q, 200, q > .5)
    for j in range(6):
        hop = abs(math.sin(k.t * (21 + j))) * 10 * q
        K1.oval(k.c, x - 150 + j * 60, y + 8 - hop, 7, 6, "6a6f78", 1.)


def c02_engine_boom(k):
    """IT EXPLODES: impact frames, a fireball off the hatch, debris + shock ring, kids thrown back."""
    x, y = KT.S.marks(FE)["props"]["engine_smoke"]
    age = KT.hit_age(k)
    n = KT.impact_n(k)
    def kids():
        for j, (kx, fl) in enumerate(((1200, 1000), (1900, 979), (900, 1120))):
            p = M.surprised(k.t, 1 if kx < x else -1, "BEN", 1.)
            p["emo"] = "shock"
            KT.extra(k, j + 2, kx, fl, p, sc_at(FE, fl))
    if n:
        KT.impact(k, kids, n, (x, y))
        return
    F.explosion(k.c, x, y, max(0., age), 200)
    kids()
    KT.burst(k, x, y, 600)
    if 0 <= age < .45:
        KT.speed(k, x, y, 1 - age / .45, 260)


# ------------------------------------------------------------------ c02_n6 / n7
def c02_storm_tilt(k):
    """the storm comes sideways: deck tilting, rain, lightning, smoke from the dead engine, kids staggering."""
    x, y = KT.S.marks(FS)["props"]["engine_smoke"]
    with storm_deck(k):
        deck_layers(k)
        F.smoke(k.c, x, y, k.t, 50, 380, True)
        deck_kids(k, [(1010, [815, 1250, 1890]), (1080, [400]), (1180, [1100])], mood="scared", stage=FS)
    F.lightning(k.c, (k.u * .8) % 1.2, 1640, 600)


def c02_count_genius(k):
    """you in the rain, genius on: '30 jackets / 32 people' writes itself in cyan."""
    with storm_deck(k):
        deck_layers(k)
        fl = 1110
        p = M.think(k.t, 1, "BEN", "focused")
        r = mv(k, "think", "BEN", 1200, fl, 1, sc_at(FS, fl), over=p, genius=1.)
    hx, hy, R = r["head"]
    age = KT.hit_age(k)
    KT.pulse(k, hx, hy, 3 * R, age)
    K1.formula(k, "JACKETS = 30", hx + 2.4 * R, hy - 1.1 * R, .42 * R, t0=cue(k, "jackets"))
    K1.formula(k, "PEOPLE = 32", hx + 2.4 * R, hy - .3 * R, .42 * R, t0=cue(k, "thirty", .7) + .2)


def c02_jackets_grab(k):
    """kids grab orange jackets from the box; a red '30 < 32' stamps over it (heartbeat)."""
    with storm_deck(k):
        deck_layers(k)
        mk = KT.S.marks(FS)
        for j, (x, fl, d) in enumerate(((1850, 1200, 1), (2300, 1210, -1), (2060, 1250, -1))):
            r = KT.extra(k, j + 4, x, fl, M.surprised(k.t, d, "BEN", .6), sc_at(FS, fl))
            K1.life_vest(k.c, r)
    q = since(k, "thirty", .7)
    if q > 0:
        a = eout(seg(q, 0, .15))
        KT.text(k.c, "30 < 32", 2080, 690, 120 * (1.4 - .4 * a), "ff3b3b", a=a)


def since(k, word, fb=.5):
    return KT.since(k, word, fb)


def c02_give_jacket(k):
    """you put your jacket in Omar's hands — both hands ON the jacket — no maths."""
    with storm_deck(k):
        deck_layers(k)
        fl = 1120
        sc = sc_at(FS, fl)
        hb, ho = CA.height("BEN") * sc, CA.height("OMAR") * sc
        bx, ox = 1080, 1330
        q = eout(seg(k.u, .1, .7))
        px, py = lerp(bx + .25 * hb, (bx + ox) / 2, q), fl - .55 * hb
        a, b = M.lead(1)
        pb = M.idle(k.t, 1, "BEN", "focused")
        pb["reach"] = {a: K1.reach(bx, fl, hb, px - .06 * hb, py), b: K1.reach(bx, fl, hb, px - .1 * hb, py + .03 * hb)}
        act(k, "BEN", bx, fl, pb, sc)
        oa, ob = M.lead(-1)
        po = M.surprised(k.t, -1, "OMAR", .5)
        po["emo"] = "shock"
        if q > .6:
            po["reach"] = {oa: K1.reach(ox, fl, ho, px + .07 * hb, py), ob: K1.reach(ox, fl, ho, px + .1 * hb, py + .03 * hb)}
        act(k, "OMAR", ox, fl, po, sc)
        K1.held_vest(k.c, px, py, hb)


def c02_omar_face(k):
    """Omar in your jacket, rain on his glasses, staring at you; you already looking at the next problem."""
    with storm_deck(k):
        deck_layers(k)
        fl = 1120
        sc = sc_at(FS, fl)
        p = M.idle(k.t, -1, "OMAR", "cry")
        r = act(k, "OMAR", 1330, fl, p, sc)
        K1.life_vest(k.c, r)


# ------------------------------------------------------------------ c02_n8 / p1 / n9
def beach_base(k):
    K1.shore(k, BE)


def dazed(k, rows, look_at=None, mood="idle"):
    deck_kids(k, rows, mood=mood, stage=BE, look_at=look_at)


def c02_morning_beach(k):
    """morning: white sand, the wreck on the reef, kids standing up dazed along the shore."""
    beach_base(k)
    dazed(k, [(860, [800, 1100, 1300]), (930, [600, 1600, 1750]), (1000, [1000, 1250])], look_at=1850)


def c02_kids_wake(k):
    """31 kids, wet and dazed, some still in orange jackets."""
    beach_base(k)
    j = 0
    for fl, xs in ((980, [600, 820, 1050, 1300]), (1100, [450, 700, 1150, 1370])):
        for x in xs:
            d = 1 if x < 1000 else -1
            r = KT.extra(k, j, x, fl, KT.kid_pose(k, j, d, "sad"), sc_at(BE, fl))
            if j % 3 == 0:
                K1.life_vest(k.c, r)
            j += 1


def park_crate(k, talk=False):
    p = M.sit_crate(k.t, -1, "PARK")
    if talk:
        p.update({k_: v for k_, v in M.talk(k.t, -1, "PARK", "smile").items() if k_ in ("emo", "look")})
        p["emo"] = "focused"
        p["lean"] = p.get("lean", 0.) + .03 * math.sin(k.t * 1.3)     # talking sitter sways (QA FROZEN)
    return KT.sit_plate(k, "PARK", BE, "crate", d=-1, over=p)


def c02_park_crate(k):
    """Ms. Park on a crate, ankle in a splint, glasses askew, still the teacher."""
    beach_base(k)
    park_crate(k)


def c02_no_home(k):
    """you at the waterline, back to us, the wreck on the reef and nothing else to the horizon."""
    beach_base(k)
    fl = 900
    p = M.idle(k.t, 1, "BEN", "sad")
    act(k, "BEN", 1450, fl, p, sc_at(BE, fl), view="back")


def c02_park_talk(k):
    """'Nobody panic. Ben. You're in charge.' (dialogue) — you at the edge of frame, blinking."""
    beach_base(k)
    park_crate(k, talk=True)
    fl = 1150
    p = M.surprised(k.t, 1, "BEN", .4)
    p["lean"] = p.get("lean", 0.) + .025 * math.sin(k.t * 1.9)
    act(k, "BEN", 1250, fl, p, sc_at(BE, fl))


def c02_listening(k):
    """every kid turns to you — for the first time, they are listening."""
    beach_base(k)
    dazed(k, [(900, [700, 900, 1450, 1650]), (980, [500, 800, 1340, 1800])], look_at=1150)
    p = M.idle(k.t, 1, "BEN", "surprised" if False else "neutral")
    act(k, "BEN", 1150, 1080, p, sc_at(BE, 1080), view="back")


def c02_ben_smile(k):
    """close: your surprised half-smile."""
    beach_base(k)
    p = M.idle(k.t, 1, "BEN", "smile")
    p["look"] = (-.3, .1)
    p["fx"] = {"sparkle"}
    act(k, "BEN", 1080, 1180, p, sc_at(BE, 1180))


ACT = {n: f for n, f in globals().items() if n.startswith("c02_") and callable(f)}
