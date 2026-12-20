"""c01 COLD OPEN (loC1 2026-12-20) — the arena climax frame: Krusher's slow-motion punch, 40,000,000 watching, the
front rows flinch, you don't; Rosie checks her watch (x10,000,000); the punch lands — nothing happens, your hair moves,
Krusher's eyes go wide; rewind whoosh into Lily's sunny backyard.

Staging = shots_c07 (Codex) ring geometry so c07_n3 can reuse the FIRST beat of c01_n1 (CUTS["c01_n1"][0]):
Ben at (1100, 660) facing right, Krusher at (1270, 660) facing left, both at scale .60 on the ring canvas.
The painter `c01_wide` works for any line: inside c01 the fist follows the slow-motion clock of the whole cold open
(lands 0.45 s into c01_n5); in any other line (c07_n3) it creeps in on that line's clock and never lands."""
import math

import lo_kit as KT
import lo_kit_c1 as K1
import lo_fx as FX
import lo_action as AX
import acting as A
import cast as CA
from lo_sets import line
from lo_kit import B, act, idle, seg, lerp, ease, sc_at, H, PPM

R, RS, RN = "arena", "arena+seats", "arena+nocube"
FL, BX, KX, BS = 660, 1100, 1270, .60
BH, KH = H("BEN") * BS, H("KRUSHER") * BS
MR = PPM * BS                                      # px per metre on the ring canvas
IMPACT = (BX + BH * .15, FL - BH * .84)            # Ben's cheek (same point as shots_c07.punch)
LAND_T = None                                      # absolute time of the landing (c01_n5 start + .45 s), set lazily

INSERTS = {"c01_watch"}
AIR = set()
WAIVE = {}
NO_NEAR = {"c01_calm", "c01_bored", "c01_krusher_low", "c01_eyes", "c01_land", "c01_krusher_shock", "c01_ots"}

CUTS = [
    ("c01_n1", [B(R, 1200, 560, 1.3, "c01_wide", "wide"),
                B(R, 1200, 215, 2.5, "c01_screen", "medium"),
                B(RS, 1560, 900, 1.75, "c01_flinch", "full")], [("forty", .33), ("every", .7)]),
    ("c01_n2", [B(R, BX + 60, 470, 3.9, "c01_calm", "close")], None),
    ("c01_n3", [B(R, 1150, 470, 3.2, "c01_bored", "close"),
                B(R, 1262, 395, 3.1, "c01_krusher_low", "close"),
                B(RS, 600, 880, 2.6, "c01_rosie", "medium"),
                B(R, 1200, 675, .8, "c01_watch", "close")], [("you", .22), ("not", .55), ("once", .88)]),
    ("c01_n4", [B(RN, 1215, 540, 2.3, "c01_ots", "medium"),
                B(R, BX + 22, 476, 6.5, "c01_eyes", "close")], [("you", .5)]),
    ("c01_n5", [B(R, 1185, 488, 3.4, "c01_land", "close"),
                B(R, 1268, 400, 4.0, "c01_krusher_shock", "close"),
                B(RS, 1250, 900, 1.45, "c01_crowd_open", "wide"),
                B(R, 1185, 560, 1.6, "c01_alone", "wide")], [("you", .3), ("and", .55), ("cost", .78)]),
    ("c01_n6", [B(R, 1200, 600, 1.2, "c01_rewind", "wide"),
                B("party_yard", 1350, 880, 1.8, "c01_yard", "full")], [("you", .55, -.15)]),
]

AX.HITS.update({"c01_land": [(-.45, 1.0, "none")]})
AX.SLOWMO.update({"c01_land": (-.45, .35, .35)})


# ------------------------------------------------------------------ the slow-motion clock
def land_t():
    global LAND_T
    if LAND_T is None:
        from filmkit.core import registry
        ln = registry().lines["c01_n5"]
        LAND_T = ln["t0"] + .45
    return LAND_T


def fist_q(k):
    """0 = cocked, 1 = contact."""
    if k.shot.line["id"].startswith("c01"):
        q = K1.clamp(k.t / land_t())
        return .28 + .72 * q ** 1.5 if k.t < land_t() else 1.
    return .45 + .25 * K1.clamp(k.lp * 3)


def krusher(k, q, emo="focused", over=None):
    """Krusher mid-swing, lead (left) fist travelling to Ben's cheek; red aura."""
    p = FX.punch_pose(-1)
    cocked = (KX - .14 * KH, FL - .80 * KH)
    tx, ty = IMPACT[0] + 8, IMPACT[1]
    fx_ = lerp(cocked[0], tx, q) if q < 1 else tx
    fy_ = lerp(cocked[1], ty, ease(q)) if q < 1 else ty
    p["reach"]["l"] = ((fx_ - KX) / KH, (fy_ - FL) / KH)
    p["lean"] = -.06 - .12 * q
    p["emo"] = emo
    if over:
        p.update(over)
    if q < 1:                                          # slow-motion streaks behind the travelling fist
        for j in range(5):
            yy = fy_ + (j - 2) * KH * .018
            ln = KH * (.10 + .05 * (j % 2))
            line(k.c, [(fx_ + KH * .05, yy), (fx_ + KH * .05 + ln, yy)], "ffffff", 3, .55)
    return act(k, "KRUSHER", KX, FL, p, BS, aura=True)


def ben(k, over=None, aura=False):
    p = idle(k, 1, "neutral", look=(.8, -.25), noblink=True)
    p["blink"] = .18 + .05 * math.sin(k.t * .7)            # half-bored lids, no blinking in the slow motion
    if over:
        p.update(over)
    return act(k, "BEN", BX, FL, p, BS, aura=aura)


def flashes(k, rate=10):
    FX.crowd_flashes(k.c, 100, 120, 2310, 592, k.t, rate=rate)


def ring_back_rows(k, flinch=1.):
    """front-row fans on the near side seen from behind (we look past them into the ring), ducking."""
    mk = KT.S.marks(R)
    s = sc_at(R, 1000)
    for j, key in enumerate(("front0_4", "front0_5", "front0_6", "front0_7", "front1_4", "front1_5", "front1_6")):
        sx, sy = mk["seats"][key]
        fl = mk["seat_floors"][key]
        sc = sc_at(R, fl)
        fl = sy + KT.I.SEAT_HEIGHT * CA.height(f"EXTRA{j % 6}") * sc     # hips ON the seat whatever the build
        duck = flinch * (.5 + .5 * math.sin(j * 1.7))
        over = dict(reach={"l": (-.12, -.78 - .04 * duck), "r": (.12, -.80 - .04 * duck)}, lean=0., emo="scared")
        KT.sit_front(k, f"EXTRA{j % 6}", sx, fl, sc, over=over, seat_top=sy, ch=CA.extra(j + 3), view="back")


# ------------------------------------------------------------------ c01_n1
def c01_wide(k):
    """THE climax frame: the whole ring under the spots, Krusher (red aura) mid-swing in slow motion, Ben still,
    flashes all over the stands, the near fans duck."""
    flashes(k, 14)
    ben(k)
    krusher(k, fist_q(k))
    k.fg()  # ringside spectators sit in front of the near posts
    ring_back_rows(k)


def c01_screen(k):
    """Low on the hanging LED cube: '40,000,000 WATCHING' rolls up; the lens flares of the flashes."""
    flashes(k, 18)
    q = K1.cue(k, "forty", fb=.33)
    kk = ease(seg(q, -.3, 1.4))
    FX.watching_counter(k.c, 948, 198, 46, 40_000_000, frm=39_412_806, k=kk, t=k.t)


def seat_row(k, stage, keys, emo_fn, rosie=None, scale_k=1., front=None):
    mk = KT.S.marks(stage)
    for j, key in enumerate(keys):
        sx, sy = mk["seats"][key]
        fl = mk["seat_floors"][key]
        sc = sc_at(stage, fl)
        fl = sy + KT.I.SEAT_HEIGHT * CA.height(f"EXTRA{j % 6}") * sc
        if key == rosie:
            continue
        over = emo_fn(j, sx)
        KT.sit_front(k, f"EXTRA{j % 6}", sx, fl, sc, over=over, seat_top=sy, ch=CA.extra(j))
    if front:                                           # drawn over the neighbours' elbows, under the next seat row
        front()
    if stage == RS:                                     # the next row's seat backs stand in front of their legs
        KT.cover_with_set(k.c, RS, 0, 1012, 2400, 1350)


def flinch_pose(k, j, amt=1.):
    w = .02 * math.sin(k.t * 3 + j)
    return dict(reach={"l": (-.2 + w, -.7), "r": (.21, -.71 + w)}, emo="scared", blink=1. if amt > .5 else 0.,
                lean=-.03 * amt, look=(0, -.4))


def c01_flinch(k):
    """Reverse angle from inside the ropes: the front rows flinch, eyes shut, hands up in front of their faces."""
    flashes(k, 8)
    keys = [f"row0_{i}" for i in range(6, 17)]
    amt = ease(seg(k.u, 0., .5))
    seat_row(k, RS, keys, lambda j, x: flinch_pose(k, j, amt) if amt > .1 else dict(emo="shock", look=(0, -.5)))


# ------------------------------------------------------------------ c01_n2 / n3 close-ups
def c01_calm(k):
    """CLOSE: your face — calm, almost bored — while the fist slides into frame from the right."""
    ben(k)
    krusher(k, fist_q(k))


def c01_bored(k):
    """Same close, a little wider; a slow bored blink, the fist creeping closer."""
    b = seg(math.sin(k.u * 1.3), .9, 1.)
    ben(k, dict(blink=max(.2, b), emo="neutral"))
    krusher(k, fist_q(k))


def c01_krusher_low(k):
    """Low angle on Krusher: teeth set, red aura, the arm still travelling in slow motion."""
    flashes(k, 6)
    krusher(k, fist_q(k), "angry", dict(mouth=.15))


def rosie_seat(k, stage, value, check=1., emo="neutral", look=None):
    """Rosie in the gold front-row seat (arena+seats row0_3): her wrist comes up, she reads the watch."""
    mk = KT.S.marks(stage)
    sx, sy = mk["seats"]["row0_3"]
    fl = mk["seat_floors"]["row0_3"]
    sc = sc_at(stage, fl)
    up = ease(check)
    over = dict(emo=emo, watch=value, look=look or lerp((0, -.4), (.15, .9), up), face=-.15 * up,
                reach={"l": lerp((-.15, -.36), (.02, -.6), up), "r": (.15, -.36)})
    return KT.sit_front(k, "ROSIE", sx, fl, sc, over=over, seat_top=sy)


def c01_rosie(k):
    """Rosie (pink hoodie) in the front row: everyone around her flinches — she lifts her wrist and checks the watch."""
    flashes(k, 6)
    keys = [f"row0_{i}" for i in range(0, 8)]
    seat_row(k, RS, keys, lambda j, x: flinch_pose(k, j), rosie="row0_3",
             front=lambda: rosie_seat(k, RS, "x10,000,000", seg(k.u, .2, .9)))


def c01_watch(k):
    FX.watch_insert(k.c, 2400, 1350, 3., "x10,000,000", t=k.t, bg="arena")


# ------------------------------------------------------------------ c01_n4
def c01_ots(k):
    """Over your shoulder: the back of your head and shoulder big in the near left, Krusher's fist filling the ring."""
    flashes(k, 10)
    krusher(k, fist_q(k), "angry")
    with KT.no_rec():                                   # a second, nearer drawing of Ben (OTS foreground)
        CA.draw(k.c, "BEN", 960, 795, dict(idle(k, 1, "neutral"), blink=0.), k.t, 1.05, view="back")


def c01_eyes(k):
    """Extreme close on your eyes: calm. A faint gold glow under the skin — ten times, every time."""
    a = .5 + .5 * math.sin(k.u * 2)
    ben(k, dict(look=(.85, -.1)), aura=True)
    FX.glow(k.c, BX + 20, FL - BH * .86, BH * .5, "ffcf7a", .18 * a)


# ------------------------------------------------------------------ c01_n5
def c01_land(k):
    """The punch LANDS on your cheek (slow motion): shock rings blow past you, your hair moves a little. That's all."""
    age = k.su - AX.hits(k.a, k.dur)[0][0]
    flashes(k, 6)
    FX.punch_impact(k.c, *IMPACT, MR, age, -1, layer="behind")
    br = ben(k)
    krusher(k, 1., "shock" if age > .5 else "focused")
    FX.punch_impact(k.c, *IMPACT, MR, age, -1, layer="front")
    FX.hair_wisps(k.c, *br["head"], max(0., age) * .8, -1)


def c01_krusher_shock(k):
    """Krusher's eyes go wide. His fist is still on your cheek. A bead of sweat."""
    br = ben(k)
    kr = krusher(k, 1., "shock", dict(mouth=.35))
    hx, hy, r = kr["head"]
    dy = 40 * seg(k.u, .3, 1.8)
    K1.E(k.c, hx - r * .75, hy - r * .35 + dy, r * .09, r * .14, "bfe6ff", 1.5)


def c01_crowd_open(k):
    """The fans open their eyes. Jaws drop. Phones come up."""
    flashes(k, 22)
    keys = [f"row0_{i}" for i in range(2, 17)]
    o = seg(k.u, .1, .5)

    def pose(j, x):
        if o < 1 and j % 3 == 0:
            return flinch_pose(k, j, 1 - o)
        if j % 4 == 1 and o >= 1:
            return dict(emo="shock", mouth=.8, reach={"r": (.12, -.74), "l": (-.15, -.36)}, look=(0, -.5))
        return dict(emo="shock", mouth=.6 + .2 * math.sin(j), look=(0, -.5))
    seat_row(k, RS, keys, pose)


def c01_alone(k):
    """Wide and still: you, small under the spotlight, the fist frozen on your cheek, Krusher not breathing."""
    flashes(k, 4)
    ben(k)
    krusher(k, 1., "shock")
    ring_back_rows(k, .3)


# ------------------------------------------------------------------ c01_n6
def c01_rewind(k):
    """Whoosh: the arena runs backwards into a white blur."""
    flashes(k, 30)
    ben(k)
    krusher(k, 1. - .6 * ease(seg(k.p, 0, 1)), "shock")


def c01_yard(k):
    """Three weeks earlier: Lily's sunny backyard. Lily (7) on a riser at the little arm-wrestling table, you on the
    stool, grinning; she grins back. (The first pin happens in c02_l1.)"""
    import lo_moves as MV
    h = KT.hp("BEN", "party_yard", 1120)
    m = KT.mv("arm_wrestle_lose", .3, 1350, 1120, h, 1)
    KT.play_move(k, m, {"BEN": dict(emo="smile", stage=0, outfit="hoodie"), "LILY": dict(emo="smile")})


def overlay(c, shot, u, t, camera):
    if shot.action == "c01_rewind":
        K1.rewind(c, t, ease(seg(u / max(shot.duration, 1e-3), .15, 1.)))
    elif shot.action == "c01_yard":
        a = 1 - seg(u, 0, .35)
        if a > 0:
            c.set_source_rgba(1, .98, .93, a); c.paint()


CAM = {
    "c01_wide": lambda cam, u, d: dict(cam, z=cam["z"] * (1 + .02 * u)),
    "c01_calm": lambda cam, u, d: dict(cam, cx=cam["cx"] - 6 * u),
    "c01_krusher_low": lambda cam, u, d: dict(cam, cy=cam["cy"] + 8 * u, rot=-.025),
    "c01_ots": lambda cam, u, d: dict(cam, cx=cam["cx"] + 10 * u),
    "c01_rewind": lambda cam, u, d: dict(cam, z=cam["z"] * (1 + .5 * ease(seg(u / d, .1, 1.))),
                                         rot=.05 * ease(seg(u / d, .1, 1.))),
    "c01_alone": lambda cam, u, d: dict(cam, z=cam["z"] / (1 + .05 * u)),
}


def move(cam, shot, u):
    f = CAM.get(shot.action)
    return f(cam, u, shot.duration) if f else cam


ACT = {n: f for n, f in globals().items() if n.startswith("c01_") and callable(f)}
