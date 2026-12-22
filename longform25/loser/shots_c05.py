"""c05 COST WAVE 1 — Omar's city final (loC2 2026-12-20). Stadium at night, floodlights, penalties: Kap scores, Ben
walks from the bench to the spot, Omar's hand on his shoulder, Rosie checks her watch (x1,000,000), the soft kick into
the keeper's arms, the other team goes wild, Omar on his knees sees the tiny smile, "You smiled.", Omar walks off with
the armband in his hand while the floodlights go out one by one."""
import math

import lo_kit as KT
import lo_kit_c2 as K2
import lo_fx as FX
import acting as A
import cast as CA
from lo_kit import B, act, idle, talk, walking, walk_to, walk_from, seg, lerp, eout, ease, sc_at, crowd, sit_front
from lo_kit_c2 import ball, player, kick_pose, box, oval, line

ST, STB, STD = "stadium:night", "stadium:night+bench", "stadium:night+dark"
FINAL = "stadium:night+final"
INSERTS = {"c05_watch_1m"}
AIR = {"c05_pen_kap"}                     # the keeper dives (both feet off the grass)
WAIVE = {}

CUTS = [
    ("c05_n1", [B(ST, 1200, 665, .92, "c05_final_wide", "wide"),
                B(ST, 1200, 905, 2.6, "c05_captain", "medium"),
                B(STB, 1260, 800, 1.6, "c05_bench", "full")], [("omar is", .38), ("you are", .62)]),
    ("c05_n2", [B(ST, 1200, 760, 1.15, "c05_pen_kap", "wide"),
                B(ST, 820, 640, 2.4, "c05_net", "close"),
                B(FINAL, 1000, 960, 1.5, "c05_ben_walks", "full"),
                B(FINAL, 1200, 820, 1.25, "c05_quiet", "wide")], [("every kick", .27), ("then it's", .5), ("and the", .65)]),
    ("c05_o1", [B(FINAL, 1230, 860, 2.3, "c05_omar_aim", "medium", True)], None),
    ("c05_n3", [B(FINAL, 1200, 907, 1.48, "c05_look_goal", "full"),
                B(FINAL, 290, 600, 3.4, "c05_rosie_stand", "medium"),
                B(FINAL, 1200, 675, .8, "c05_watch_1m", "close")], [("then you", .3), ("ten million", .65)]),
    ("c05_n4", [B(FINAL, 1200, 900, 1.45, "c05_soft_kick", "full"),
                B(FINAL, 1200, 760, 2.4, "c05_keeper_catch", "medium")], [("straight", .5)]),
    ("c05_n5", [B(FINAL, 1500, 820, 1.3, "c05_wild", "wide"),
                B(FINAL, 1180, 860, 2.4, "c05_omar_knees", "medium"),
                B(FINAL, 1240, 830, 3.4, "c05_ben_smile", "close")], [("omar drops", .35), ("and then", .7)]),
    ("c05_o2", [B(FINAL, 1150, 860, 2.2, "c05_omar_smiled", "medium", True)], None),
    ("c05_b1", [B(FINAL, 1190, 860, 2.35, "c05_ben_notlike", "medium", True)], None),
    ("c05_o3", [B(FINAL, 1165, 850, 2.5, "c05_omar_what", "medium", True)], None),
    ("c05_n6", [B(FINAL, 1240, 830, 3.3, "c05_want_say", "close"),
                B(FINAL, 1150, 900, 1.5, "c05_silence", "full")], [("you say", .7)]),
    ("c05_n7", [B(FINAL, 1100, 650, .86, "c05_omar_leaves", "wide"),
                B(STD, 1200, 907, 1.48, "c05_ben_alone", "full")], [("omar leaves", .58)]),
]

# ------------------------------------------------------------------ staging (world px on the stadium plate)
SPOT = (1200, 1150)                        # penalty spot (plate mark), ball on (1200, 1142)
BALL_SPOT = (1200, 1142)
KEEPER = (1200, 886)
BEN_X, OMAR_X = 1225, 1030                 # after the miss: Ben on the spot, Omar kneels to his left
FL = 1150


def sc(y=FL, st=ST):
    return sc_at(st, y)


def ball_r(y):
    return .11 * CA.PPM * sc(y) * 1.0           # 22 cm ball at that depth


def keeper(k, x, p, i=40):
    return player(k, "keeper", i, x, KEEPER[1], p, sc(KEEPER[1]), "slim_tall")


def armband(c, rig, near=True):
    """captain's armband (yellow 'C') round Omar's upper arm."""
    arms = rig.get("arms")
    if not arms:
        return
    sh, el, _, _ = arms[0 if near else 1]
    mx, my = lerp(sh, el, .45)
    r = .035 * rig["h"]
    ang = math.atan2(el[1] - sh[1], el[0] - sh[0])
    c.save(); c.translate(mx, my); c.rotate(ang)
    box(c, -r * .55, -r * 1.05, r * 1.1, r * 2.1, "f7d23a", r * .25, 2)
    c.restore()
    KT.text(c, "C", mx, my, r * 1.2, "1d1f26")


def held_armband(c, x, y, s=1.):
    box(c, x - 14 * s, y - 7 * s, 28 * s, 14 * s, "f7d23a", 5 * s, 2)
    KT.text(c, "C", x, y, 11 * s, "1d1f26")


def stands_flash(k, rate=10.):
    FX.crowd_flashes(k.c, 0, 120, 2400, 560, k.t, rate=rate, seed=5, size=14)


def team_row(k, team, xs, y, d, emo="focused", cheer=0., seed=0, skip=()):
    s = sc(y)
    for j, x in enumerate(xs):
        if j in skip:
            continue
        if cheer:
            p = A.merge(A.cheer(k.t + j * .41, d), emo="happy")
        else:
            p = A.merge(idle(k, d, emo), look=(d * .2, -.1))
        player(k, team, seed + j, x, y, p, s, ("average", "slim_tall", "muscular", "stocky_short")[j % 4])


# ------------------------------------------------------------------ c05_n1
def c05_final_wide(k):
    """Wide: the city final under floodlights. Both teams lined up on the halfway line, flashes in the stands."""
    stands_flash(k, 6)
    team_row(k, "green", (330, 480, 630, 780, 930), 1060, 1)
    team_row(k, "maroon", (1535, 1675, 1815, 1955, 2095), 1060, -1)
    s = sc(1060)
    K2.kap_kit(k, 1330, 1060, A.merge(idle(k, -1, "smile"), look=(-.4, 0)), s)
    act(k, "OMAR", 1080, 1060, A.merge(idle(k, 1, "focused"), look=(.3, -.1)), s)
    armband(k.c, k.rigs["OMAR"])
    ball(k.c, 1200, 1052, ball_r(1060), 0, 1060)


def c05_captain(k):
    """Low medium on Omar: captain's armband, he claps his hands once and shouts to his team."""
    s = sc(FL)
    cl = A.clap(k.t, 1) if k.p > .45 else idle(k, 1, "focused")
    act(k, "OMAR", 1200, FL, A.merge(cl, emo="happy" if k.p > .45 else "focused", look=(.2, -.2), face=.15), s)
    armband(k.c, k.rigs["OMAR"])


def c05_bench(k):
    """The bench: four subs in green kits, Ben in his hoodie on the very last seat, coach at the touchline."""
    mk = KT.S.marks(STB)
    fl = mk["seat_floors"]["bench0"]
    s = sc_at(STB, fl)
    sitters = []
    for j, key in enumerate(("bench0", "bench1", "bench2", "bench3")):
        sx, sy = mk["seats"][key]
        b = K2.KID[("average", "stocky_short", "slim_tall", "muscular")[j]]
        h = CA.M(b["height"]) * s
        KT._mq_seat(k.c, sx - .16 * h, sx + .16 * h, sy)
        q = _front_sit(dict(emo="focused", look=(.3, -.1), reach={"l": (-.16, -.36), "r": (.16, -.36)}))
        import emotion as E
        q["blink"] = E.blink_track(k.t, 20 + j)
        rig = CA.draw(k.c, "EXTRA0", sx, fl, q, k.t, s, ch=K2.kit_ch("green", 20 + j), build=b)
        sitters.append((rig, K2.TEAM["green"][1]))
    sx, sy = mk["seats"]["bench5"]
    rig = sit_front(k, "BEN", sx, fl, s, over=dict(emo="neutral", look=(-.5, -.1), reach={"l": (-.16, -.36), "r": (.16, -.36)}),
                    seat_top=sy)
    sitters.append((rig, CA.CAST["BEN"].pants))
    x0 = mk["seats"]["bench0"][0] - .6 * CA.PPM * s
    x1 = mk["seats"]["bench5"][0] + .6 * CA.PPM * s
    K2.front_rail(k.c, x0, x1, sy + .1 * CA.PPM * s, fl + 6, "HOME")
    for rig, col in sitters:
        K2.knees_front(k.c, rig, col)


def _front_sit(p):
    import ifnlib as I
    import lo_moves as MV
    q = I.sit_down(1.)
    q.update(motion_yaw=0., root_x=0., lean=0., seat_contact=1.)
    q["ankles"] = {"l": (-.07, -MV.SOLE), "r": (.07, -MV.SOLE)}
    q.pop("la", None); q.pop("ra", None)
    q.update(p)
    return q


# ------------------------------------------------------------------ c05_n2
def _flight(p0, p1, kk, apex):
    x = lerp(p0[0], p1[0], kk)
    y = lerp(p0[1], p1[1], kk) - apex * 4 * kk * (1 - kk)
    return x, y


def c05_pen_kap(k):
    """Kap (the giant twin, other team) smashes his penalty into the top corner; our keeper dives the wrong way."""
    stands_flash(k, 4)
    # Reduce contrast in the net and stands behind the keeper.
    l, t, r, b = KT.S.marks(ST)["goal_mouth"]
    KT.rect(k.c, l+7, t+8, r-l-14, b-t-12, "152444", .46)
    hit = .35
    kk = KT.clamp((k.p - hit) / .2)
    # keeper dives right (screen) at the kick
    dv = eout(seg(k.p, hit, hit + .25))
    kx = KEEPER[0] + 170 * dv
    kp = dict(motion_yaw=.9, face_yaw=.4, emo="shock", lean=1.1 * dv, root_y=-.18 * math.sin(math.pi * min(1, dv * 1.2)),
              reach={"r": (.3 + .1 * dv, -.75), "l": (.18, -.86)})
    keeper(k, kx, kp)
    # ball
    if k.p < hit:
        ball(k.c, *BALL_SPOT, ball_r(FL), 0, FL)
    else:
        bx, by = _flight(BALL_SPOT, (760, 560), min(1, kk), 220)
        r = lerp(ball_r(FL), ball_r(886) * .9, min(1, kk))
        ball(k.c, bx, by, r, k.t * 12)
    # Kap from behind (run-up then strike)
    s = sc(FL + 14)
    run = seg(k.p, 0, hit)
    x = 1470 - 175 * ease(run)
    kp2 = kick_pose(-1, seg(k.p, hit - .08, hit), "focused", back=True)
    K2.kap_kit(k, x, FL + 14, A.merge(kp2, face=0), s, view="back")


def c05_net(k):
    """Close on the top corner: the ball rips into the net — the mesh around it bulges back, then swings."""
    c = k.c
    a = seg(k.p, .15, .35)
    cx, cy = 760, 560
    r0 = ball_r(886) * 1.05
    if a <= 0:
        bx, by = lerp((1010, 740), (980, 720), seg(k.p, 0, .15))
        ball(c, bx, by, r0, k.t * 10)
        K2.speed_streak(c, bx, by, r0, (1, .8))
    else:
        bul = math.sin(math.pi * min(1, a * 1.4)) * (1 - .6 * seg(k.p, .35, 1)) + .25 * math.sin(k.t * 9) * seg(k.p, .35, .8)
        K2.net_bulge(c, cx, cy, 98, bul)
        drop = ease(seg(k.p, .45, 1.))
        bx = lerp(980, cx, min(1, a * 1.6)) + 30 * drop
        by = lerp(720, cy - 6 * bul, min(1, a * 1.6)) + 320 * drop
        ball(c, bx, by, r0 * (1 - .12 * bul), k.t * 10)
    stands_flash(k, 12)


def c05_ben_walks(k):
    """Ben gets up from the bench and walks across the grass to the spot (side view, real steps)."""
    fl = FL + 10
    s = sc(fl)
    h = CA.height("BEN") * s
    ball(k.c, *BALL_SPOT, ball_r(FL), 0, FL)
    keeper(k, KEEPER[0], dict(motion_yaw=0., emo="focused", reach={"l": (-.3, -.55), "r": (.3, -.55)}))
    x, w = walk_to(k, h, 1090, 1, .8, t_stop=k.dur * .9)
    act(k, "BEN", x, fl, walking(k, 1, .8, "neutral") if w else idle(k, 1, "neutral"), s)


def c05_quiet(k):
    """From behind Ben at the spot: the keeper bounces on his line, the whole stadium silent, slow push."""
    bob = abs(math.sin(k.t * 3.2))
    keeper(k, KEEPER[0] + 30 * math.sin(k.t * 1.4),
           dict(motion_yaw=0., emo="focused", root_y=-.03 * bob, reach={"l": (-.3, -.55), "r": (.3, -.55)}))
    ball(k.c, *BALL_SPOT, ball_r(FL), 0, FL)
    act(k, "BEN", 1110, FL + 60, idle(k, 1, "neutral"), sc(FL + 60), view="back")


# ------------------------------------------------------------------ c05_o1
def c05_omar_aim(k):
    """Omar beside Ben at the spot, hand on his shoulder: 'Just aim. You've got this.'"""
    s = sc(FL)
    xa, xb = 1150, 1330
    pa = A.hand_on_shoulder(xa, xb, FL, CA.height("OMAR") * s, CA.height("BEN") * s)
    act(k, "BEN", xb, FL, A.merge(idle(k, -1, "neutral"), face=-.4, look=(-.4, -.1)), s)
    act(k, "OMAR", xa, FL, A.merge(pa, emo="smile"), s)
    armband(k.c, k.rigs["OMAR"])


# ------------------------------------------------------------------ c05_n3
def c05_look_goal(k):
    """Back view of Ben at the spot: the goal, the keeper spreading his arms, the ball at his feet."""
    keeper(k, KEEPER[0], dict(motion_yaw=0., emo="focused", reach={"l": (-.36, -.6), "r": (.36, -.6)}))
    ball(k.c, *BALL_SPOT, ball_r(FL), 0, FL)
    act(k, "BEN", 1120, FL + 60, idle(k, 1, "neutral"), sc(FL + 60), view="back")


def c05_rosie_stand(k):
    """Rosie in the front row of the stand between Mom and Dad, lifts her wrist and reads the big orange watch."""
    mk = KT.S.marks(ST)
    sx, sy = mk["seats"]["rosie"]
    s = mk["hs"]["rosie_seat"] / KT.HREF
    up = eout(seg(k.p, .1, .45))
    H = lambda who: CA.height(who) * s
    fl = lambda who: sy + .3 * H(who)              # hips on the seat line; the stand wall hides the legs
    sit_front(k, "DAD", sx - 92, fl("DAD"), s, over=dict(emo="neutral", look=(.5, .1), reach={"l": (-.16, -.36), "r": (.16, -.36)}),
              seat_top=sy, head_glasses=False)
    sit_front(k, "MOM", sx + 92, fl("MOM"), s, over=dict(emo="smile", look=(-.2, -.2), reach={"l": (-.16, -.36), "r": (.16, -.36)}),
              seat_top=sy)
    p = dict(emo="neutral", look=(.4, .5 * up), face=.2,
             reach={"r": (lerp(.16, .1, up), lerp(-.36, -.62, up)), "l": (-.16, -.36)}, watch="x1,000,000", watch_arm="r")
    sit_front(k, "ROSIE", sx, fl("ROSIE"), s, over=p, seat_top=sy)
    KT.cover_with_set(k.c, ST, sx - 260, sy + 4, sx + 260, 812)       # the stand's front wall hides the legs


def c05_watch_1m(k):
    FX.watch_insert(k.c, 2400, 1350, 3.0, "x1,000,000", None, t=k.t, bg="arena")


# ------------------------------------------------------------------ c05_n4
def c05_soft_kick(k):
    """Back view: one small step, a soft side-foot tap; the ball rolls slowly toward the keeper."""
    hit = .3
    keeper(k, KEEPER[0], dict(motion_yaw=0., emo="focused", reach={"l": (-.36, -.6), "r": (.36, -.6)}))
    roll = eout(seg(k.p, hit, 1.15))
    bx = lerp(BALL_SPOT[0], KEEPER[0] + 10, roll)
    by = lerp(BALL_SPOT[1], KEEPER[1] - 6, roll)
    ball(k.c, bx, by, lerp(ball_r(FL), ball_r(886), roll), roll * 9, by + 6)
    x = 1107                                   # left of the ball line: the roll to the keeper stays clear of him
    act(k, "BEN", x, FL + 14, A.merge(kick_pose(1, seg(k.p, hit - .1, hit), "neutral", back=True), face=0), sc(FL + 14),
        view="back")


def c05_keeper_catch(k):
    """Medium on the keeper: the ball arrives slowly, he bends and picks it up, holds it against his chest, puzzled."""
    roll = eout(seg(k.p, 0, .45))
    pick = ease(seg(k.p, .4, .7))
    s = sc(KEEPER[1])
    hx = KEEPER[0]
    p = dict(motion_yaw=0., emo="shock" if k.p > .6 else "focused", lean=0., root_y=.1 * math.sin(math.pi * pick),
             reach={"l": (-.08, lerp(-.2, -.55, pick)), "r": (.08, lerp(-.2, -.55, pick))})
    rig = keeper(k, hx, p)
    if pick <= 0:
        ball(k.c, lerp(hx - 60, hx, roll), KEEPER[1] - ball_r(886), ball_r(886), roll * 6, KEEPER[1] + 2)
    else:
        (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
        ball(k.c, (lx + rx) / 2, (ly + ry) / 2 - 2, ball_r(886), 0)
        # hands drawn again on top of the ball (grip)
        for hx2, hy2 in ((lx, ly), (rx, ry)):
            oval(k.c, hx2, hy2, .035 * rig["h"], .035 * rig["h"], "1b1820", 0, 1, out=False)


# ------------------------------------------------------------------ c05_n5
def c05_wild(k):
    """The other team goes wild: maroon kits jump and cheer, Kap lifts both arms, flashes everywhere."""
    stands_flash(k, 22)
    team_row(k, "maroon", (1000, 1200, 1680, 1960, 2160), 1080, -1, cheer=1., seed=10)
    s = sc(1080)
    K2.kap_kit(k, 1480, 1080, A.merge(A.cheer(k.t, -1), emo="happy"), s)
    player(k, "maroon", 16, 1780, 1110, A.merge(A.cheer(k.t + .3, -1), emo="happy"), sc(1110), "stocky_short")


def c05_omar_knees(k):
    """Omar drops to his knees on the grass (framed from the thighs up: his head falls to Ben's chest height),
    hands on his thighs, head down; Ben stands beside him."""
    act(k, "BEN", BEN_X + 130, FL, idle(k, -1, "neutral"), sc(FL))
    kn = eout(seg(k.p, .05, .3))
    p = A.merge(A.kneel(1, "sad"), root_y=.19 * kn, motion_yaw=.35, face=.25, lean=.06 * kn,
                emo="shock" if kn < .9 else "cry", look=(.1, .7),
                reach={"l": (-.12, -.27 + .1 * (1 - kn)), "r": (.14, -.27 + .1 * (1 - kn))})
    p["ankles"] = {"l": (-.06, -.02), "r": (.07, -.02)}
    act(k, "OMAR", OMAR_X + 60, FL, p, sc(FL))
    armband(k.c, k.rigs["OMAR"])


def c05_ben_smile(k):
    """Close on Ben: the corner of his mouth lifts — a tiny smile he can't hide."""
    sm = seg(k.p, .25, .55)
    act(k, "BEN", BEN_X, FL, dict(motion_yaw=0., face=-.15, look=(-.3, .3), emo="smile" if sm > .5 else "neutral",
                                  reach={"l": (-.16, -.4), "r": (.16, -.4)}), sc(FL))


# ------------------------------------------------------------------ c05_o2 / b1 / o3 (two-shot, then singles)
def _two(k, omar_pose, ben_pose):
    s = sc(FL)
    act(k, "OMAR", 990, FL, omar_pose, s)
    armband(k.c, k.rigs["OMAR"])
    act(k, "BEN", 1340, FL, ben_pose, s)


def c05_omar_smiled(k):
    """Omar back on his feet, face to face: 'You smiled. You missed, and you smiled.'"""
    _two(k, talk(k, 1, "sad", .7, face=.6, look=(.6, -.1)),
         A.merge(idle(k, -1, "neutral"), face=-.6, look=(-.6, 0)))


def c05_ben_notlike(k):
    """Ben, a step back: 'It's not like that.'"""
    _two(k, A.merge(A.arms_crossed(1, "sad"), face=.6, look=(.6, -.1)),
         talk(k, -1, "sad", .4, face=-.6, look=(-.6, 0)))


def c05_omar_what(k):
    """Omar: 'Then what is it like?' — open hands."""
    _two(k, A.merge(idle(k, 1, "sad"), reach={"l": (-.12, -.45), "r": (.32, -.66)}, elbows={"l": (-.21, -.49), "r": (.17, -.53)}, emo="sad", face=.6, look=(.6, -.1)),
         A.merge(idle(k, -1, "sad"), face=-.6, look=(-.6, .1)))


# ------------------------------------------------------------------ c05_n6
def c05_want_say(k):
    """Close on Ben: his mouth opens for 'ten million'… and closes. He looks down."""
    op = math.sin(math.pi * seg(k.p, .1, .45)) * .35
    act(k, "BEN", BEN_X, FL, dict(motion_yaw=0., face=-.3, look=(-.4, .5 * seg(k.p, .5, .8)),
                                  emo="sad", mouth=op, reach={"l": (-.16, -.4), "r": (.16, -.4)}), sc(FL))


def c05_silence(k):
    """Wide on the two of them on the empty penalty spot; Omar waits for an answer that doesn't come."""
    _two(k, A.merge(idle(k, 1, "sad"), face=.6, look=(.6, -.1)),
         A.merge(idle(k, -1, "sad"), motion_yaw=-.17, look=(-.36,.8), reach={"l": (-.28,-.34), "r": (.27,-.34)}, face=-.3))


# ------------------------------------------------------------------ c05_n7
def c05_omar_leaves(k):
    """Omar walks off toward the tunnel, the armband hanging from his hand; behind him the floodlights die one by one."""
    c = k.c
    # Change the plate behind the actors, including the unlit stand signs.
    steps = sum(k.p > a for a in (.4, .62))
    if steps == 1:
        KT.cover_with_set(c, STD, 15, 10, 285, 145)
    elif steps == 2:
        KT.cover_with_set(c, STD, 0, 0, 2400, 1350)
    s = sc(FL)
    h = CA.height("OMAR") * s
    x = walk_from(k, h, 980, -1, .95)
    sw = .03 * math.sin(k.t * 5.5)
    rig = act(k, "OMAR", x, FL, walking(k, -1, .95, "sad", reach={"l": (-.2 + sw, -.44), "r": (.2 + sw, -.44)},
                                        look=(-.3, .5)), s)
    hx, hy = rig["hands"]["l"] if "l" in rig["hands"] else rig["hands"]["r"]
    held_armband(c, hx, hy + 12, 1.4)
    act(k, "BEN", BEN_X + 60, FL, A.merge(idle(k, -1, "sad"), look=(-.6, 0)), s)
    if steps == 1:
        c.set_source_rgba(.04, .05, .12, .12); c.paint()


def c05_ben_alone(k):
    """The lights are out. Ben alone on the spot, the ball still at his feet; slow push in."""
    ball(k.c, 1120, FL - 8, ball_r(FL), 0, FL)
    act(k, "BEN", 1250, FL, A.merge(idle(k, -1, "sad"), motion_yaw=-.17, look=(-.36,.8), reach={"l": (-.28,-.34), "r": (.27,-.34)}, emo="sad"), sc(FL))


ACT = {name: fn for name, fn in globals().items() if name.startswith("c05_") and callable(fn)}
