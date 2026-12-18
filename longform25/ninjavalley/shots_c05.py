"""c05 THE TURN — Leo Grant (16, white gi), his family's little dojo; live TV fight; Ben means to block, Leo's wrist
bends the wrong way; the crowd goes silent; Ben's first lie. Ben = year 1000 body in the blue hoodie."""
import math
import random

import nv_kit as KT
from nv_kit import (A, I, CA, MQ, MV, B, act, ben, hb, H, idle, talk, walking, seg, ease, eout, lerp,
                    box, oval, poly, line, label, halo, gradient)

LD, TV, K = "leo_dojo", "tv_studio", "kitchen"
F = 1120
SF = 1160                                   # studio floor (on the mat)

CUTS = [
    ("c05_n1", [B(LD, 1250, 760, 1.5, "leo_intro", "full"),
                B(LD, 1500, 430, 2.2, "leo_trophies", "close")], [("national", .38)]),
    ("c05_n2", [B(LD, 1200, 675, .9, "leo_dojo_small", "wide"),
                B(TV, 1200, 675, .85, "studio_wide", "wide")], [("tonight", .5)]),
    ("c05_n3", [B(TV, 1250, 740, 2.2, "hana_whisper", "close"),
                B(TV, 1460, 700, 1.9, "maya_waves", "medium")], [("then thirty", .62)]),
    ("c05_n4", [B(TV, 1200, 800, 1.3, "bows", "full"),
                B(TV, 2000, 880, 2.4, "fight_bell", "close")], [("the bell", .74)]),
    ("c05_n5", [B(TV, 1200, 820, 1.5, "fight_stance", "full"),
                B(TV, 1360, 840, 1.35, "block_and_fall", "full"),
                B(TV, 1480, 1080, 2.3, "wrist_hurt", "close")], [("but a thousand", .25), ("and his wrist", .74)]),
    ("c05_n6", [B(TV, 1200, 640, .9, "crowd_silent", "wide"),
                B(TV, 1560, 1060, 2.5, "leo_looks", "close")], [("leo doesn't", .4)]),
    ("c05_tv", [B(K, 1200, 675, 1.0, "tv_news2", "close", True)], None),
    ("c05_y1", [B(TV, 1660, 780, 1.8, "maya_mean", "medium", True)], None),
    ("c05_b1", [B(TV, 1500, 740, 2.1, "ben_slipped", "medium", True)], None),
    ("c05_n7", [B(TV, 1480, 760, 2.4, "lie_shrug", "close"),
                B(TV, 1700, 760, 1.3, "lie_easy", "full")], [("it comes", .5)]),
]


def strong(k, x, floor, pose, scale=1., **kw):
    return ben(k, "strong", x, floor, pose, scale, **kw)


def leo(k, x, floor, pose, scale=1.):
    return act(k, "LEO", x, floor, pose, scale)


# ------------------------------------------------------------------ c05_n1 / n2 Leo
def punch_pose(k, d=1, rate=2.2):
    q = .5 + .5 * math.sin(k.t * rate * math.tau)
    n, f = ("l", "r") if d > 0 else ("r", "l")
    p = MV.guard(d, 1., 1)
    return A.merge(p, reach={f: (d * (.28 + .18 * q), -.62), n: (d * (.06 - .06 * q), -.55)}, emo="focused")


def leo_intro(k):
    """Leo, 16, in his white gi, punches the heavy bag in the family dojo; the bag swings."""
    c = k.c
    lx = 1330
    hL = H("LEO")
    fy = F - .62 * hL
    bx = lx + .50 * hL                                       # C5: a real heavy bag in front of his fist, swings on hits
    ph = k.t * 2.2 * math.tau
    sw = .07 * max(0., math.sin(ph - 1.9)) - .02 * max(0., -math.sin(ph - 1.9))
    py = 380
    c.save(); c.translate(bx, py); c.rotate(-sw)
    for j in range(5):
        line(c, ((0, j * 34), (0, j * 34 + 26)), "3a3d48", 5)
    box(c, -70, fy - 220 - py, 140, 360, "b8323a", 46)
    box(c, -70, fy - 220 - py + 40, 140, 26, "8e2229", 4)
    box(c, -70, fy - 220 - py + 290, 140, 26, "8e2229", 4)
    box(c, -46, fy - 220 - py + 70, 22, 200, "d65a60", 10)
    c.restore()
    leo(k, lx, F, punch_pose(k, 1))


def leo_trophies(k):
    """Close: the shelf of trophies and the plaque: 7 YEARS UNBEATEN."""
    c = k.c
    box(c, 1250, 520, 500, 110, "6a4628", 10)
    label(c, "LEO GRANT", 1500, 565, 40, "f3d27a")
    label(c, "7 YEARS UNBEATEN", 1500, 610, 34, "f3d27a")
    KT.sparkle_motes(c, k.t, 14, 3, (1250, 300, 500, 200), (1, .92, .6), 1)


LEO_DAD = I.Ch("LEO_DAD", "4a4e57", pants="2e3138", shoes="3a2a24", head="3a2a24")              # bald, dark grey
LEO_MOM = I.Ch("LEO_MOM", "a07a5a", pants="5a4636", hair="long", hair_col="241812", head="3a2a24")  # long hair, tan


def leo_dojo_small(k):
    """The little dojo: Leo's dad mops the mat, his mom counts a thin envelope at the desk; Leo practises."""
    c = k.c
    leo(k, 1300, F, punch_pose(k, -1, 1.5), .95)
    KT.blinker(k, LEO_DAD, 700, F, A.merge(idle(k, 1, "sad"), motion_yaw=.4, lean=.06,      # C5: dad ≠ mom
                                           reach={"r": (.30 + .05 * math.sin(k.t * 3), -.45), "l": (.22, -.60)}), 1.84)
    line(c, ((700 + .30 * 440, F - .45 * 440), (700 + 260, F - 10)), "b98d56", 8)
    box(c, 700 + 220, F - 24, 90, 24, "8ab0c9", 6)
    KT.blinker(k, LEO_MOM, 1640, F, A.merge(idle(k, -1, "sad"), reach={"l": (-.25, -.55), "r": (-.15, -.55)}), 1.58)


def studio_wide(k):
    """Live TV studio: the crowd, LIVE screens, the empty mat under the lights."""
    c = k.c
    for j in range(6):
        rnd = random.Random(j + int(k.t * 4))
        if rnd.random() < .5:
            halo(c, rnd.uniform(200, 2200), rnd.uniform(560, 880), 40, 40, "ffffff", .7)


# ------------------------------------------------------------------ c05_n3 – n5 the fight
BX, LX = 1000, 1440


def hana_whisper(k):
    """Close on Ben at the mat edge; a faint memory of Hana with her broom beside him, whispering."""
    c, p = k.c, k.p
    rig = strong(k, 1180, SF, A.merge(idle(k, 1, "neutral"), motion_yaw=.3, look=(.5, -.1)))
    hx, hy, R = rig["head"]
    a = .5 * ease(seg(p, 0, .15)) * (1 - seg(p, .7, 1))
    halo(c, hx + 3.2 * R, hy + .6 * R, 3.2 * R, 3.4 * R, "ffe6f0", .55 * a)       # soft memory glow beside his head
    import shots_c03 as C03
    c.push_group()
    hs = 1.30
    with KT.no_rec():                                          # a memory, not a person on the mat
      act(k, "JUN", hx + 4.0 * R, hy + .9 * R + .80 * H("JUN") * hs, C03.jlean(k, -1, "sad", True, hand="l", ang=.08, motion_yaw=-.3, look=(-.7, -.2)), hs, key="HANA_GHOST")
    c.pop_group_to_source(); c.paint_with_alpha(a)
    k.rigs.pop("HANA_GHOST", None)


def maya_waves(k):
    """Front row: Maya jumps up and waves at Ben."""
    wv = math.sin(k.t * 9)
    act(k, "MAYA", 1460, 905, A.merge(idle(k, -1, "happy"), motion_yaw=-.2, reach={"r": (.30 + .05 * wv, -.95)},
                                      elbow={"r": 1}), .62)                    # front row of the stands, nearer than the crowd
    import nv_real as R                                   # v2: she stands BEHIND the ad boards (v1: legs over them, read
    R.tv_adboards(k.c)                                    # as on the studio floor at a crowd scale)
    strong(k, 1180, SF, A.merge(idle(k, 1, "blush"), motion_yaw=.4, look=(.6, -.6)))


def bows(k):
    """Leo bows. Ben bows faster — twice."""
    p = k.p
    lb = ease(seg(p, .1, .3)) * (1 - ease(seg(p, .45, .6)))       # Leo: one slow bow
    bb = math.sin(2 * math.pi * seg(p, .1, .6)) ** 2                   # C5: Ben: two quick bows in the same time
    strong(k, BX, SF, A.merge(idle(k, 1, "blush"), motion_yaw=.45, lean=.35 * bb, look=(.6, .5 * bb)))
    leo(k, LX, SF, A.merge(idle(k, -1, "focused"), motion_yaw=-.45, lean=-.35 * lb, look=(-.6, .5 * lb),
                           reach={"l": (-.08, -.40), "r": (.08, -.40)}))


def fight_bell(k):
    """Close: the referee's hand rings the brass bell."""
    c, p = k.c, k.p
    bx, by = 2000, 1040                                        # on the judges' table, clear of the sign text
    box(c, bx - 120, by, 240, 60, "6a4628", 8)
    poly(c, ((bx - 70, by), (bx - 54, by - 90), (bx + 54, by - 90), (bx + 70, by)), "e8b84a")
    oval(c, bx, by - 96, 12, 12, "b8922a")
    hit = seg(p, .2, .3)
    hx = bx + 160 - 80 * hit
    yy = by - 175 + 100 * hit
    poly(c, ((hx + 30, yy - 44), (2600, yy - 120), (2600, yy + 60), (hx + 30, yy + 44)), "3a3d48")   # sleeve from frame right
    box(c, hx + 20, yy - 48, 34, 96, "e8eaf0", 10)                                                     # white shirt cuff
    oval(c, hx, yy, 50, 46, "1b1820")                                                                  # the hand
    if .25 < p < .7:
        for j in range(3):
            c.save(); c.set_source_rgba(1, .9, .5, .7 - .2 * j); c.set_line_width(6)
            c.arc(bx, by - 60, 120 + 40 * j + 120 * seg(p, .25, .7), 3.6, 5.8); c.stroke(); c.restore()


def fight_stance(k):
    """Both in guard; Ben's eyes flick to the front row."""
    m = MV.fight_stance(k.u, BX, SF, hb("strong"), d=1, stage=5, outfit="hoodie")
    KT.play_move(k, m)
    leo(k, LX, SF, A.merge(MV.guard(-1, 1., 1), emo="focused", bob=4 * math.sin(k.t * 3)))


def block_and_fall(k):
    """v2 action: slow motion on the block (forearm meets Leo's wrist), spark burst + shake, then real speed."""
    uh = KT.hit_u(k)
    tm = KT.mt(k) - KT.mt(k, uh) + .72                        # move hit time .72
    h = hb("strong")
    m = MV.block_and_fall(tm, BX, SF, h, d=1, stage=5, outfit="hoodie")
    if .45 < tm < .75:
        KT.trail(k, lambda q: MV.block_and_fall(q, BX, SF, h, d=1, stage=5, outfit="hoodie"), tm, 2, .03, .22)
    KT.play_move(k, m)
    KT.impact(k, BX + .62 * h * .5, SF - .62 * h, h)


def wrist_hurt(k):
    """Close: Leo on his back on the mat, holding his wrist to his chest, eyes shut tight."""
    m = MV.block_and_fall(2.6, BX, SF, hb("strong"), d=1, stage=5, outfit="hoodie")
    m["cast"] = [e for e in m["cast"] if e["who"] == "LEO"]
    KT.play_move(k, m)


def crowd_silent(k):
    """Wide: the crowd frozen, hands over mouths; Ben standing alone in the middle of the mat; Leo down."""
    m = MV.block_and_fall(2.6, BX, SF, hb("strong"), d=1, stage=5, outfit="hoodie")
    KT.play_move(k, m)


def leo_looks(k):
    """Close: Leo on his back on the mat, holding his wrist; he turns his head and just looks at Ben — not crying."""
    m = MV.block_and_fall(2.6, BX, SF, hb("strong"), d=1, stage=5, outfit="hoodie")
    m["cast"] = [e for e in m["cast"] if e["who"] == "LEO"]
    for e in m["cast"]:
        e["pose"] = dict(e["pose"], emo="sad", look=(-.9, -.3), blink=1. if .5 < k.p < .56 else 0.,
                         bob=-5 * (.5 + .5 * math.sin(k.t * 2.4)))          # breathing hard

    KT.play_move(k, m)


def tv_news2(k):
    """TV: the anchor; picture-in-picture: the Grant Family Karate sign with a MAY CLOSE banner."""
    import shots_c04 as C04
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "2a2238", "171320")
    x, y, w, h = 300, 190, 1800, 980
    c.save(); c.rectangle(x, y, w, h); c.clip()
    gradient(c, x, y, w, h, "2c3e78", "18234a")
    act(k, "ANCHOR", 820, y + h + 120, A.merge(talk(k, 1, "sad", .3), motion_yaw=.15, look=(.2, 0)), scale=1.6)
    box(c, x, y + h - 260, w, 260, "d9dee8", 0)
    box(c, x + 1100, y + 80, 620, 400, "ffffff", 8)
    KT.set_picture(c, "leo_dojo", x + 1110, y + 90, 600, 380, (900, 150, 900, 570))
    c.save(); c.translate(x + 1410, y + 330); c.rotate(-.12)
    box(c, -260, -40, 520, 80, "e0283c", 8); label(c, "MAY CLOSE", 0, 16, 46, "ffffff")
    c.restore()
    c.restore()
    KT.tv_bezel(c, x, y, w, h, True, "CHAMPION OUT OF WORLDS", "GRANT FAMILY DOJO MAY HAVE TO CLOSE", t)


def maya_mean(k):
    """Off the mat, by the cameras: Maya, serious: 'Ben. Did you mean to do that?'"""
    act(k, "MAYA", 1790, 1200, A.merge(talk(k, -1, "sad", .35), motion_yaw=-.35, look=(-.7, -.2)))
    strong(k, 1500, 1200, A.merge(idle(k, 1, "neutral"), motion_yaw=.4, look=(.5, .3)))


def ben_slipped(k):
    strong(k, 1500, 1200, A.merge(talk(k, 1, "neutral", .25), motion_yaw=.2, look=(-.3, .5)))
    act(k, "MAYA", 1790, 1200, A.merge(idle(k, -1, "sad"), look=(-.7, -.2)))


def lie_shrug(k):
    """Close on Ben: a small shrug, eyes down."""
    p = k.p
    s_ = math.sin(math.pi * seg(p, .15, .6))                           # C5: a small smooth shrug (no arm snap)
    strong(k, 1500, 1200, A.merge(idle(k, 1, "neutral"), emo="neutral", look=(.2, .7), bob=-10 * s_,
                                  reach={"l": (-.24 - .06 * s_, -.34 - .08 * s_), "r": (.24 + .06 * s_, -.34 - .08 * s_)},
                                  hands={"l": "open", "r": "open"} if s_ > .3 else {}))


def lie_easy(k):
    """Wider: Maya turns and walks away along the mat edge; Ben stays, alone in the light."""
    p = k.p
    hm = H("MAYA")
    x = KT.walk_from(k, hm, 1900, 1, .6, t0=.2)
    act(k, "MAYA", x, 1200, A.merge(walking(k, 1, .6, "sad") if k.u > .2 else idle(k, 1, "sad"), face=0.), view="back")
    import nv_real as R                       # v2: she walks BEHIND the light stand / camera (both stand at y 1330+)
    R.tv_light_stand(k.c, 1880)
    R.tv_camera(k.c, 2160, -1)
    strong(k, 1500, 1200, A.merge(idle(k, 1, "neutral"), look=(.6, .4)))


ACT = dict(leo_intro=leo_intro, leo_trophies=leo_trophies, leo_dojo_small=leo_dojo_small, studio_wide=studio_wide,
           hana_whisper=hana_whisper, maya_waves=maya_waves, bows=bows, fight_bell=fight_bell,
           fight_stance=fight_stance, block_and_fall=block_and_fall, wrist_hurt=wrist_hurt,
           crowd_silent=crowd_silent, leo_looks=leo_looks, tv_news2=tv_news2, maya_mean=maya_mean,
           ben_slipped=ben_slipped, lie_shrug=lie_shrug, lie_easy=lie_easy)


def overlay(c, shot, u, t, camera):
    pass


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    e = ease(p)
    if a == "studio_wide":
        cam = dict(cam); cam["z"] = lerp(.85, 1.1, e); cam["cy"] = lerp(600, 800, e)
    if a == "block_and_fall":
        cam = CM.shake(cam, u, .55 * shot.duration, 16, .3)
    if a in ("lie_shrug", "leo_looks", "hana_whisper"):
        cam = dict(cam); cam["z"] *= 1 + .10 * e
    if a == "crowd_silent":
        cam = dict(cam); cam["z"] = lerp(.9, .98, e)
    return cam
