"""Line-locked picture beats for "What If You Never Missed?" (all chapters). Beat = (stage, camera, size, action, dialogue).
One painter per location animates its people by time; the action string picks the variant (language/shots_l pattern)."""
import math
import random

import cairo

import emotion as E
from nm_cast import A, I, K, PPM, HEIGHT, CAST, draw
import camera as CM
import nm_sets as S
from sets_kit import box, oval, poly, line, label, halo
from longform25.assetlib import interact as IT
from longform25.assetlib.home import bed as BED, chair as CHAIR
from longform25.assetlib.school import class_desk as CDESK
from longform25.assetlib.vehicles import sedan as SEDAN, school_bus as BUS
from longform25.assetlib.animals import cat as CAT
import storyboard as SB
import sets_kit as SK

F = K.FLOOR
FPS = 30
LANG = {}
RIM = S.hoop_rim(2230, -1)                 # arena rim (world)
DRIM = S.hoop_rim(S.DRIVE_HOOP_X, -1, F + 40)
CAMHOME = (1660, 300)                      # spider-cam rest point over the court


# ------------------------------------------------------------------ registration
def beat(stage, x, y, z, act, size="full", dlg=False):
    return stage, (x, y, z), size, act, dlg


def register(r):
    def st(name, dsize="full"):
        return lambda x, y, z, a, s=dsize, d=False: beat(name, x, y, z, a, s, d)
    ar, semi, std, vip = st("arena"), st("arena_semi"), st("stands"), st("vip")
    kit, kn, bed, bdn = st("kitchen"), st("kitchen_night"), st("bedroom"), st("bedroom_night")
    dw, dd, dn = st("driveway"), st("driveway_dusk"), st("driveway_night")
    cls, gym, hal, roof = st("classroom"), st("gym"), st("hallway"), st("roof", "wide")
    lok, prk, stu, soc, hot = st("locker"), st("parking"), st("studio"), st("soccer"), st("hotel")
    cuts = [
        # c01 cold open — the final
        ("c01_n1", [ar(1200, 620, .85, "crowd_roar", "wide"), ar(1200, 250, 2.0, "scoreboard_ins", "medium"),
                    ar(1180, 820, 1.9, "ben_ball", "medium")], [("three seconds", .35), ("and the ball", .7)]),
        ("c01_n2", [ar(1550, 700, 1.05, "montage_swish")], None),
        ("c01_c1", [vip(1150, 700, 1.5, "crane_shoot", "medium", True)], None),
        ("c01_n3", [ar(1180, 700, 2.5, "ben_eyes", "mcu"), std(1200, 820, 1.35, "rosie_sign")], [("at the one", .5)]),
        ("c01_n4", [ar(1200, 640, 1.0, "freeze", "wide"), dw(1300, 700, 1.0, "airball")], [("thirty days", .45)]),
        # c02 origin
        ("c02_n1", [kit(1300, 800, 1.9, "ben_intro", "medium"), kit(1350, 760, 1.25, "paper_hits_mom")], [("you throw", .45)]),
        ("c02_n2", [dw(1350, 720, 1.1, "drive_shot"), dw(700, 640, 1.6, "window_smash", "medium")], [("it goes", .45)]),
        ("c02_n3", [kit(1550, 780, 1.6, "dad_knee"), kit(1765, 330, 2.6, "trophy", "close")], [("his trophy", .5)]),
        ("c02_n4", [bdn(1350, 760, 1.25, "knock"), bdn(1420, 760, 1.6, "rosie_offer", "medium")], [("she's fourteen", .45)]),
        ("c02_r1", [bdn(1420, 760, 1.6, "rosie_says", "medium", True)], None),
        ("c02_n5", [bdn(1180, 860, 3.2, "sock_insert", "close")], None),
        ("c02_n6", [bed(1150, 760, 1.15, "toss_nolook")], None),
        ("c02_n7", [bed(1100, 760, 1.15, "from_bed"), bed(1300, 760, 1.05, "from_door", "wide")], [("from the hallway", .4)]),
        ("c02_r2", [bed(1700, 760, 1.6, "rosie_again", "medium", True)], None),
        # c03 fun + crush
        ("c03_n1", [cls(1200, 720, 1.05, "class_back", "wide"), cls(1250, 640, 1.7, "teacher_stops", "medium")],
         [("your teacher", .6)]),
        ("c03_n2", [gym(1250, 700, .95, "dodge_throw", "wide"), gym(1750, 800, 1.35, "dodge_hit")], [("and hits", .6)]),
        ("c03_n3", [gym(650, 780, 1.8, "maya_films", "medium"), hal(950, 760, 1.4, "door_bonk")], [("you walk", .6)]),
        ("c03_n4", [hal(1000, 790, 1.9, "door_rub", "medium")], None),
        ("c03_n4b", [cls(1200, 760, 1.2, "plane_fly"), cls(1500, 820, 1.9, "plane_lands", "medium")], [("it flies", .4)]),
        ("c03_y1", [cls(1500, 820, 1.9, "maya_showoff", "medium", True)], None),
        ("c03_n4c", [cls(1200, 860, 3.2, "note_insert", "close")], None),
        ("c03_n5", [dd(1250, 680, 1.1, "omar_dawn"), dd(1250, 640, 1.4, "omar_miss")], [("even the best", .5)]),
        ("c03_n6", [dd(1250, 700, 1.1, "hundred"), dd(1150, 880, 1.9, "omar_ball_rolls", "medium")], [("omar's ball", .55)]),
        ("c03_b1", [dd(1300, 800, 1.9, "ben_teach", "medium", True)], None),
        ("c03_o1", [dd(1050, 800, 1.9, "omar_how", "medium", True)], None),
        ("c03_b2", [dd(1300, 800, 1.9, "ben_look", "medium", True)], None),
        ("c03_o2", [dd(1050, 800, 1.7, "omar_no", "medium", True)], None),
        ("c03_n7", [dd(1250, 680, 1.1, "omar_keeps")], None),
        # c04 bigger
        ("c04_n1", [dn(1200, 700, 1.05, "record_night"), dn(DRIM[0], DRIM[1] + 140, 2.0, "rim_swish", "medium")], [("five thousand", .5)]),
        ("c04_n2", [dn(1150, 720, 1.1, "pass_record"), dn(600, 880, 2.0, "omar_asleep", "medium")], [("omar keeps", .45)]),
        ("c04_n3", [hal(1150, 800, 2.4, "phone_views", "medium"), roof(1200, 760, .9, "roof_shot"),
                    ar(1200, 675, .8, "top_row", "wide")], [("then you throw", .35), ("then from", .72)]),
        ("c04_n4", [dw(900, 760, .95, "limo_arrives", "wide"), dw(1250, 780, 1.35, "crane_steps"),
                    dw(1250, 1060, 3.0, "gold_shoes", "close"), dw(1300, 780, 1.8, "crane_card", "medium")],
         [("a man", .28), ("gold sneakers", .5), ("mister crane", .65)]),
        ("c04_c1", [dw(1350, 780, 1.7, "crane_offer", "medium", True)], None),
        ("c04_n5", [kit(1250, 800, 1.35, "contract_table"), kit(1210, 860, 3.0, "contract_insert", "close"),
                    kit(1700, 780, 1.9, "dad_stares", "medium")], [("mom reads", .3), ("dad doesn't", .62)]),
        ("c04_d1", [kit(1650, 780, 1.8, "dad_says", "medium", True)], None),
        ("c04_n6", [kit(1450, 760, 1.4, "dad_quits")], None),
        # c05 the turn
        ("c05_n1", [semi(1200, 620, .85, "semi_wide", "wide"), semi(1050, 800, 1.6, "crane_rule_setup", "medium")],
         [("mister crane", .6)]),
        ("c05_c1", [semi(1000, 800, 1.8, "crane_rule", "medium", True)], None),
        ("c05_n2", [semi(1650, 640, 1.1, "shot_shoulder"), semi(1650, 660, 1.1, "shot_floor"), semi(1650, 640, 1.1, "shot_wave")],
         [("shots lying", .35), ("shots while", .68)]),
        ("c05_n3", [semi(1700, 640, 1.1, "omar_open")], None),
        ("c05_n4", [semi(1200, 250, 2.0, "score_112", "medium"), semi(1200, 600, .9, "crowd_quiet", "wide")], [("the crowd", .5)]),
        ("c05_n5", [prk(1200, 700, .95, "parking_wide", "wide"), prk(850, 860, 1.8, "tommy_car", "medium"),
                    prk(1300, 760, 1.2, "scout_leaves")], [("tommy", .3), ("a college", .6)]),
        ("c05_t1", [prk(800, 860, 1.9, "tommy_says", "medium", True)], None),
        ("c05_n6", [prk(2050, 640, 2.0, "bus_window", "medium")], None),
        # c06 the cost
        ("c06_o1", [lok(1050, 790, 1.8, "omar_shouts", "medium", True)], None),
        ("c06_b1", [lok(1400, 790, 1.9, "ben_cruel", "medium", True)], None),
        ("c06_n1", [lok(1200, 760, 1.2, "quiet"), lok(1100, 1020, 2.6, "jersey_bench", "close"), lok(1350, 760, 1.25, "door_close")],
         [("omar takes", .3), ("he doesn't", .62)]),
        ("c06_n2", [gym(1300, 760, 1.25, "owls_join"), gym(1250, 740, 1.0, "owls_team", "wide")], [("tommy's team", .5)]),
        ("c06_n3", [hal(1150, 760, 1.35, "maya_asks"), hal(950, 800, 1.8, "maya_closes", "medium")], [("she closes", .6)]),
        ("c06_y1", [hal(950, 800, 1.9, "maya_says", "medium", True)], None),
        ("c06_n4", [kit(1350, 780, 1.5, "dad_phones"), kn(1250, 780, 1.4, "argue")], [("at night", .5)]),
        ("c06_m1", [kn(1150, 780, 1.8, "mom_says", "medium", True)], None),
        ("c06_n5", [kit(1400, 780, 1.6, "promise"), stu(1200, 700, .95, "popcorn", "wide"), stu(1550, 800, 1.7, "popcorn_mouth", "medium")],
         [("on saturday you're", .4), ("throwing popcorn", .72)]),
        ("c06_n6", [soc(1250, 780, 1.25, "empty_bench"), soc(1450, 820, 2.1, "rosie_looks", "medium")], [("you never", .5)]),
        # c07 low point
        ("c07_n1", [hot(1000, 560, .9, "hotel_wide", "wide"), hot(1000, 780, 1.4, "ben_alone")], [("you're alone", .5)]),
        ("c07_n2", [hot(1985, 760, 2.8, "contract_desk", "close"), hot(880, 800, 1.7, "ben_reads", "medium")], [("if you win", .4)]),
        ("c07_n3", [hot(900, 860, 2.6, "phone_msg", "close")], None),
        ("c07_o1", [hot(900, 860, 2.7, "phone_msg2", "close")], None),
        ("c07_n4", [hot(1200, 800, 1.6, "bag_find", "medium"), hot(1200, 860, 3.0, "note_insert2", "close")], [("there's a note", .5)]),
        ("c07_n5", [hot(1120, 760, 1.15, "throw_bin"), hot(820, 760, 2.4, "no_smile", "mcu")], [("for the first", .55)]),
        ("c07_n6", [hot(1150, 860, 3.0, "wallet_plane", "close"), hot(1150, 560, .9, "window_city", "wide")], [("you don't know", .6)]),
        # c08 climax
        ("c08_n1", [ar(1200, 600, .85, "final_wide", "wide"), ar(1300, 700, 1.15, "teams_line")], [("twenty thousand", .4)]),
        ("c08_n2", [ar(1550, 740, 1.25, "ben_scores"), ar(1250, 740, 1.15, "owls_pass"), ar(1650, 720, 1.6, "omar_shot", "medium")],
         [("but the owls", .35), ("and omar", .65)]),
        ("c08_a1", [ar(1200, 250, 2.0, "score_58", "medium")], None),
        ("c08_n3", [ar(1500, 500, 1.0, "spider_up", "wide"), ar(1750, 360, 2.3, "spider_close", "medium")], [("they call", .55)]),
        ("c08_n4", [ar(1450, 450, 1.1, "cable_snap"), std(1200, 640, 1.05, "cam_swing"), std(1220, 820, 1.6, "rosie_maya_scared", "medium")],
         [("the camera drops", .3), ("and maya", .7)]),
        ("c08_n5", [std(1200, 680, 1.1, "slowmo"), ar(1200, 640, 1.0, "slowmo_court", "wide")], [("nobody", .5)]),
        ("c08_n6", [ar(1180, 700, 2.5, "ben_sees", "mcu"), ar(1800, 620, 1.3, "open_hoop"), vip(1150, 700, 1.5, "crane_screams", "medium")],
         [("the hoop", .35), ("mister crane", .7)]),
        ("c08_b1", [ar(1180, 760, 2.0, "not_hoop", "medium", True)], None),
        ("c08_n7", [ar(1150, 600, .95, "big_throw", "wide"), std(1100, 560, 1.15, "cam_hit"), std(1000, 760, 1.15, "cam_smash")],
         [("it hits", .3), ("it smashes", .65)]),
        ("c08_n8", [ar(1450, 740, 1.2, "ball_back"), ar(1700, 760, 1.9, "omar_catch", "medium")], [("right into", .5)]),
        ("c08_n9", [ar(1450, 760, 1.5, "look_nod")], None),
        ("c08_n10", [ar(1300, 640, 1.0, "half_court", "wide"), ar(2050, 520, 2.3, "rim_spin", "medium")], [("it spins", .55)]),
        ("c08_n11", [ar(1500, 700, 1.1, "owls_win"), std(1500, 700, 1.25, "scout_stands")], [("in the stands", .55)]),
        ("c08_n12", [ar(1300, 760, 1.25, "rosie_runs"), ar(1300, 760, 1.8, "sock_face", "medium")], [("it hits", .5)]),
        ("c08_n13", [ar(1250, 760, 1.4, "maya_comes"), ar(1180, 800, 2.1, "maya_blush", "medium")], [("she stops", .6)]),
        ("c08_y1", [ar(1180, 800, 2.0, "maya_says2", "medium", True)], None),
        ("c08_n14", [ar(1180, 800, 2.1, "kiss_ben", "medium"), ar(1200, 250, 1.7, "bigscreen_kiss", "medium"),
                     ar(1220, 780, 2.4, "ben_dazed", "mcu")], [("the big screen", .45), ("you forget", .78)]),
        # c09 resolution + mirror
        ("c09_c1", [vip(1100, 760, 1.6, "crane_tears", "medium", True)], None),
        ("c09_d1", [vip(1350, 760, 1.6, "dad_says2", "medium", True)], None),
        ("c09_n1", [dw(1300, 760, 1.3, "tommy_letter"), dw(1250, 860, 2.8, "postcard", "close")], [("he sends", .55)]),
        ("c09_n2", [gym(1250, 740, 1.15, "same_team"), gym(1600, 760, 1.35, "pass_omar"), gym(1300, 800, 1.9, "carrying", "medium")],
         [("you pass", .3), ("he says", .7)]),
        ("c09_n3", [hal(1200, 860, 2.1, "paper_front", "close"), cls(1150, 800, 1.5, "lunch"), hal(950, 760, 1.4, "door_bonk2")],
         [("and she sits", .4), ("you still", .8)]),
        ("c09_n4", [soc(1250, 780, 1.2, "dad_coach"), soc(1500, 820, 1.8, "ben_cheers", "medium")], [("you never", .55)]),
        ("c09_n5", [bdn(1300, 760, 1.25, "toss_rosie"), bdn(1250, 780, 1.7, "eyes_closed", "medium"),
                    bdn(1100, 760, 1.15, "miss_mile"), bdn(1550, 820, 1.7, "rosie_falls", "medium")],
         [("you close", .25), ("you miss", .55), ("rosie laughs", .75)]),
        ("c09_n6", [bdn(1250, 760, 1.05, "end_wide")], None),
    ]
    for lid, beats, cues in cuts:
        r.cut(lid, beats, cues=cues)


# ------------------------------------------------------------------ helpers
class Ctx:
    def __init__(self, c, shot, u, t, rigs):
        self.c, self.shot, self.u, self.t, self.rigs = c, shot, u, t, rigs
        self.p = u / max(shot.duration, 1e-3)
        self.a = shot.action


def ease(x):
    x = I.clamp(x)
    return x * x * (3 - 2 * x)


def seg(p, a, b):
    return I.clamp((p - a) / max(b - a, 1e-6))


def mouth_of(k, who):
    from nmcore import speaking
    sh = k.shot
    if sh.dialogue and sh.line["who"] == who:
        return speaking(sh, k.t)
    return None


def finish(k, who, pose):
    p = dict(pose)
    p["blink"] = max(p.get("blink", 0), E.blink_track(k.t, len(who) * 7))
    m = mouth_of(k, who)
    if m is not None:
        p["mouth"] = m
    elif k.shot.dialogue:
        p["mouth"] = 0
    return p


def act(k, who, x, floor, pose, scale=1, jersey=None, shadow=True):
    rig = draw(k.c, who, x, floor, finish(k, who, pose), scale=scale, shadow=shadow, jersey=jersey)
    k.rigs[who] = rig
    return rig


def sit_at(k, who, seat, d, pose, floor=F, jersey=None):
    return act(k, who, seat[0], floor, K.seated_pose(seat, floor, HEIGHT[who], A.merge(pose, face=.6 * d)), jersey=jersey)


def desk_sit(k, who, x, d, pose):
    """Class desk asset (draws its own person). Approximate head for the bubble."""
    SB.sit(CDESK, k.c, x, who, d, pose=finish(k, who, pose))
    h = HEIGHT[who]
    k.rigs[who] = {"head": (x + d * .05 * h, F - .74 * h, .15 * h), "hands": {}}


def bed_sit(k, who, x, d, pose, scale=1):
    """Side-view sitter on a bed asset (front-view seated poses read as standing)."""
    IT.lie_in_bed(BED, k.c, x, F, PPM, who, d, height=HEIGHT[who] / PPM, sitting=True, pose=finish(k, who, pose))
    h = HEIGHT[who]
    k.rigs[who] = {"head": (x + d * .08 * h, F - .70 * h, .15 * h), "hands": {"l": (x + d * .25 * h, F - .45 * h), "r": (x + d * .25 * h, F - .45 * h)}}
    return k.rigs[who]


def idle(k, d, emo="neutral", **over):
    s = math.sin(k.t * 1.7 + d)
    base = A.merge(A.offer(d), emo=emo, reach={}, mouth=0, lean=.012 * s * d)
    base["bob"] = -1.5 * abs(math.sin(k.t * 1.1))
    return A.merge(base, **over)


def talk(k, d, emo="smile", energy=.5, **over):
    return A.merge(A.talk(k.t, d, energy), emo=emo, **over)


def walking(k, d, speed=.9, emo="neutral", **over):
    return A.merge(I.walk(k.t, speed, facing=d), emo=emo, **over)


def running(k, d, speed=1., emo="neutral", **over):
    return A.merge(I.run(k.t, speed, facing=d), emo=emo, **over)


def shooter(k, d, emo="neutral", up=1.12, **over):
    base = dict(look=(.7 * d, -.5), arms_back=True, reach={"l": (-.075 + .06 * d, -up), "r": (.075 + .06 * d, -up)})
    base.update(over)
    return A.merge(idle(k, d, emo), **base)


def thrower(k, d, emo="happy", **over):
    near, far = ("r", "l") if d > 0 else ("l", "r")
    base = dict(look=(.8 * d, -.3), reach={near: (.42 * d, -1.02), far: (-.30 * d, -.62)})
    base.update(over)
    return A.merge(idle(k, d, emo), **base)


def dribble(k, d, emo="neutral", **over):
    """Hand pumping at hip height on the ball side; returns pose. Ball drawn by bounce_ball."""
    near = "r" if d > 0 else "l"
    ph = abs(math.sin(k.t * 5))
    base = dict(reach={near: (.30 * d, -.42 + .05 * ph)}); base.update(over)
    return A.merge(idle(k, d, emo), **base)


def bounce_ball(k, rig, d, floor=F, r=26):
    near = "r" if d > 0 else "l"
    hx, hy = rig["hands"][near]
    ph = abs(math.sin(k.t * 5))
    S.basketball(k.c, hx + 6 * d, floor - r - (floor - r - hy - 20) * ph, r, k.t * 4)


def held_ball(k, rig, r=28, up=None, kind="ball"):
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    x, y = (lx + rx) / 2, min(ly, ry) - (r * .45 if up is None else up)
    (S.basketball if kind == "ball" else S.sock_ball)(k.c, x, y, r)
    return x, y


def hand_ball(k, rig, side, r=24, kind="ball", dy=-10):
    x, y = rig["hands"][side]
    (S.basketball if kind == "ball" else S.sock_ball)(k.c, x, y + dy, r)


def bez(a, b, lift, q):
    (x0, y0), (x1, y1) = a, b
    mx, my = (x0 + x1) / 2, min(y0, y1) - lift
    q = I.clamp(q)
    return ((1 - q) ** 2 * x0 + 2 * (1 - q) * q * mx + q * q * x1, (1 - q) ** 2 * y0 + 2 * (1 - q) * q * my + q * q * y1)


def fly(k, a, b, lift, q, r=26, kind="ball", trail=True):
    """Ball in flight along a parabola with a short motion trail."""
    if q <= 0 or q > 1.0001:
        return
    if trail:
        for j in range(1, 5):
            qq = q - .035 * j
            if qq > 0:
                x, y = bez(a, b, lift, qq)
                k.c.set_source_rgba(1, 1, 1, .22 - .045 * j); k.c.arc(x, y, r * (1 - .12 * j), 0, math.tau); k.c.fill()
    x, y = bez(a, b, lift, q)
    (S.basketball if kind == "ball" else S.sock_ball)(k.c, x, y, r, q * 9)
    return x, y


def swish(k, rim, q, r=24):
    """Ball dropping through a rim after flight (q 0..1 = drop)."""
    x, y = rim
    S.basketball(k.c, x, y - 20 + 90 * q, r, q * 3)
    if q < .6:
        for j in range(5):                                  # net ripple
            line(k.c, ((x - 30 + 15 * j, y + 4), (x - 22 + 11 * j + 3 * math.sin(k.t * 30 + j), y + 46)), "ffffff", 2)


def flash_burst(k, x, y, r, a):
    if a > 0:
        halo(k.c, x, y, r, r, "ffffff", .9 * a)


def name_card(c, text, sub, p):
    a = I.clamp(p * 5) * I.clamp((1 - p) * 4)
    if a <= 0:
        return
    c.save()
    c.translate(80 - 40 * (1 - a), 860)
    box(c, 0, 0, 420, 112, "fdf6ea", 16)
    box(c, 0, 0, 14, 112, "2879dc", 6)
    label(c, text, 210, 44, 48, "2a2533")
    label(c, sub, 210, 88, 26, "6b6177")
    c.restore()


def big_text(c, text, x, y, size, col="ffffff", shadow=True):
    c.save()
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    e = c.text_extents(text)
    if shadow:
        c.set_source_rgba(0, 0, 0, .35); c.move_to(x - e.x_advance / 2 + 4, y + 4); c.show_text(text)
    c.set_source_rgb(*I.C(col)); c.move_to(x - e.x_advance / 2, y); c.show_text(text)
    c.restore()


def live_bar(c, text, col="c63c3c"):
    box(c, 50, 50, 70 + len(text) * 21, 66, col, 10)
    oval(c, 86, 83, 11, 11, "ffffff")
    label(c, text, 110 + len(text) * 10.5, 85, 34, "ffffff")


def phone(c, x, y, s, inside=None, ang=0.):
    w, h = 90 * s, 170 * s
    c.save(); c.translate(x, y); c.rotate(ang)
    box(c, -w / 2 - 6 * s, -h / 2 - 8 * s, w + 12 * s, h + 16 * s, "1c1c22", 14 * s)
    box(c, -w / 2, -h / 2, w, h, "dfe9f7", 8 * s)
    if inside:
        c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip()
        inside(c, -w / 2, -h / 2, w, h)
        c.restore()
    c.restore()


def extra(k, name, col, x, floor, pose, scale=1, hair=None, head=None, jersey=None, h=440):
    ch = I.Ch(name, col, hair=hair, head=head or "1b1820")
    p = finish(k, name, pose)
    rig = I.draw_char(k.c, ch, x, floor, h * scale, p, .24)
    if jersey:
        cx, cy = rig["collar"]
        label(k.c, jersey, cx, cy + .14 * h * scale, int(.075 * h * scale), "ffffff")
    return rig


def teen_crowd(c, x0, x1, floor_y, rows=3, seed=0, tod="day", mood="cheer", t=0.):
    """sets_kit.crowd_layers for a high-school crowd: all teen/adult heights, no puff buns (Rosie owns them)."""
    if x1 <= x0:
        return
    rnd = random.Random(seed)
    tops = ("b96554", "bd8a42", "688958", "a86582", "a78165", "795861")
    heads = ("1b1820", "1f1a22", "241f27")   # house look: every head a glossy black ball
    hair = (None, "bun", "curly", "braids", "long", "cap", "beanie")
    hair_colors = ("563624", "815337", "4a3740", "ab865f")
    light = {"day": "e4dbd4", "dusk": "d5abb5", "night": "8e9ebd"}[tod]
    emo, arm, mouth = {
        "cheer": ("happy", 2.37, .48),
        "shock": ("shock", 1.8, .64),
        "sad": ("sad", .55, 0.),
    }[mood]
    # Reserve foreground faces first, then draw the accepted rows in reverse.
    faces, layers = [], []
    count = max(1, round((x1-x0)/208))
    gap = (x1-x0)/count
    for row in range(rows):
        depth = .88**row
        y = floor_y - 76*row
        fade = min(.54, .16*row + (0 if tod == "day" else .10))
        people = []
        for i in range(count):
            x = x0 + gap*(i + (.72 if row % 2 else .28) + rnd.uniform(-.07, .07))
            height = rnd.choice((343, 352, 365, 372, 381)) * depth
            r = .19 * height
            hy = y - .85 * height
            if any(math.hypot(x-fx, hy-fy) < r+fr+9 for fx, fy, fr in faces):
                continue
            faces.append((x, hy, r))
            colors = [SK.I_color(rnd.choice(palette), light, fade * (.3 if palette is heads else 1))
                      for palette in (tops, heads, hair_colors)]
            person = SK.I.Ch("CROWD", colors[0], head=colors[1],
                          hair=rnd.choice(hair), hair_col=colors[2],
                          pants=SK.I_color("2b2b41", light, fade))
            phase = rnd.uniform(0, math.tau)
            side = rnd.choice(("l", "r", "both"))
            pose = dict(emo=emo, mouth=mouth, look=(rnd.uniform(-.4, .4), .2 if mood == "sad" else -.7))
            people.append((x, y, height, person, pose, phase, side))
        layers.append(people)
    for people in reversed(layers):
        for x, y, height, person, pose, phase, side in people:
            wave = .18 * math.sin(5*t + phase)
            if side in ("l", "both"):
                pose["la"] = (-arm-wave, -.4)
            if side in ("r", "both"):
                pose["ra"] = (arm+wave, .4)
            SK.I.draw_char(c, person, x, y, height, pose, t + phase)


def stands_people(k, mood="cheer", seed=12, floor=980, sc=.78):
    c = k.c
    c.save(); c.translate(1200, floor); c.scale(sc, sc); c.translate(-1200, -floor)
    teen_crowd(c, -300, 2700, floor, rows=2, seed=seed, tod="night", mood=mood, t=k.t)
    c.restore()


def flashes(k, n=14, seed=4, y0=170, y1=660):
    rnd = random.Random(seed + int(k.t * 6))
    for _ in range(n):
        if rnd.random() < .5:
            halo(k.c, rnd.uniform(0, 2400), rnd.uniform(y0, y1), 26, 26, "ffffff", .8)


def scoreboard_for(k):
    a = k.a
    if k.shot.stage == "arena_semi":
        p = k.p
        if a == "semi_wide":
            return 4, 0, "7:58"
        if a in ("crane_rule_setup", "crane_rule"):
            return 6, 0, "7:40"
        if a.startswith("shot_"):
            return 48 + int(p * 6) + {"shot_shoulder": 0, "shot_floor": 10, "shot_wave": 20}[a], 4, "3:" + f"{50 - int(p * 9):02d}"
        if a == "omar_open":
            return 86, 6, "1:20"
        return 112, 6, "0:00"
    if a in ("crowd_roar", "scoreboard_ins", "ben_ball", "ben_eyes", "freeze"):
        return 58, 58, f"{3.9 - .9 * k.p:.1f}"                     # last seconds show tenths and keep ticking
    if a in ("final_wide", "teams_line"):
        return 0, 0, "8:00"
    if a in ("ben_scores", "owls_pass", "omar_shot"):
        return {"ben_scores": 34, "owls_pass": 40, "omar_shot": 52}[a], {"ben_scores": 30, "owls_pass": 40, "omar_shot": 55}[a] + int(k.p * 3), "2:" + f"{40 - int(k.p * 9):02d}"
    if a in ("score_58", "spider_up", "spider_close"):
        return 58, 58, f"0:{10 - min(2, int(k.p * 3)):02d}"
    if a in ("cable_snap", "slowmo_court", "ben_sees", "open_hoop", "not_hoop", "big_throw"):
        return 58, 58, "0:03"
    if a in ("ball_back", "omar_catch", "look_nod"):
        return 58, 58, "0:01"
    if a in ("half_court", "rim_spin"):
        return (58, 58, "0:00") if k.p < .85 or a == "half_court" else (58, 61, "0:00")
    if a == "montage_swish":
        return 2 + 2 * int(k.t * .7) % 90, 0, "0:" + f"{40 - int(k.p * 30):02d}"
    if a == "top_row":
        return 0, 0, "--:--"
    return 58, 61, "0:00"


# ------------------------------------------------------------------ ARENA (final + group game)
def court_people(k, d_ben=1, ben_x=1150, ben_pose=None, ben_ball=None, omar_x=1750, omar_pose=None, tommy_x=1450,
                 tommy_pose=None, mates=True, opp=True, owls_col="e8792e"):
    """Players on the court: Hawks extras (grey-blue), Owls extras (brown), named leads."""
    t = k.t
    if mates:
        extra(k, "HAWK1", "8592a8", ben_x - 520, F - 20, A.merge(idle(k, 1), look=(.8, -.2)), .93, hair="cap", jersey="11")
        extra(k, "HAWK2", "7b8699", ben_x - 300, F + 10, A.merge(idle(k, 1), look=(.8, -.2)), .96, jersey="5")
    if opp:
        extra(k, "OWL1", "9c7b6a", min(2350, ben_x + 1100), F - 10, A.merge(idle(k, -1), look=(-.8, -.2)), .95, head="3a2a24", jersey="12")
    if tommy_x is not None:
        act(k, "TOMMY", tommy_x, F, tommy_pose or A.merge(A.reach_up(-1, "angry", -1.1), look=(-.8, -.4)), jersey="4")
    if omar_x is not None:
        act(k, "OMAR", omar_x, F, omar_pose or A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)), jersey="7")
    if ben_pose is not None:
        rig = act(k, "BEN", ben_x, F, ben_pose, jersey="23")
        if ben_ball == "held":
            held_ball(k, rig)
        return rig


def jumbotron(k, kiss=0., score=(0, 0, "8:00")):
    """Big screen hanging above center court (final only), shows the kiss when kiss > 0."""
    c = k.c
    x0, y0, w, h = 860, 110, 680, 380
    box(c, x0 - 14, y0 - 14, w + 28, h + 28, "2a2e3a", 14)
    if kiss <= 0:
        box(c, x0, y0, w, h, "16204a", 8)
        label(c, "STATE FINAL", x0 + w / 2, y0 + 40, 30, "ffd257")
        S.scoreboard(c, x0 + w / 2, y0 + 70, *score, w=560, right="OWLS")
        return
    box(c, x0, y0, w, h, "1a2244", 8)
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    halo(c, x0 + w / 2, y0 + h, 400, 200, "ff6fa8", .35)
    q = ease(kiss)
    draw(c, "MAYA", x0 + w / 2 - 120 + 40 * q, y0 + h + 90, A.merge(A.nervous(k.t, 1), emo="blush", lean=.12 * q, look=(.8, -.2),
         blink=E.blink_track(k.t, 5)), scale=.85, shadow=False)
    draw(c, "BEN", x0 + w / 2 + 70, y0 + h + 90, A.merge(idle(k, -1, "blush"), look=(-.6, .1)), scale=.85, shadow=False)
    for j in range(5):
        yy = y0 + h - ((k.t * 90 + j * 80) % (h + 40))
        SB.heart(c, x0 + 80 + j * 130, yy, 16 + 4 * (j % 2))
    c.restore()
    label(c, "BEST MISS EVER", x0 + w / 2, y0 + h - 30, 40, "ffd257")


def arena(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    semi = k.shot.stage == "arena_semi"
    home, away, clock = scoreboard_for(k)
    if semi:
        S.scoreboard(c, 1200, 70, home, away, clock, w=440, right="OWLS")
    else:
        jumbotron(k, kiss=seg(p, .05, .5) if a == "bigscreen_kiss" else 0, score=(home, away, clock))
    # spider cam (final only) until it falls
    snapped = a in ("cable_snap",)
    gone = a in ("top_row", "big_throw", "ball_back", "omar_catch", "look_nod", "half_court", "rim_spin", "owls_win", "rosie_runs",
                 "sock_face", "maya_comes", "maya_blush", "maya_says2", "kiss_ben", "bigscreen_kiss", "ben_dazed",
                 "slowmo_court", "ben_sees", "open_hoop", "not_hoop")
    anchors = ((0, 0), (2400, 0), (0, 700), (2400, 700))
    if not semi and not gone and not snapped:
        sway = 14 * math.sin(t * .9)
        S.spider_cam(c, CAMHOME[0] + sway, CAMHOME[1], .8 if a != "spider_close" else 1.3, anchors=anchors)
    if snapped:
        q = ease(seg(p, .25, 1))
        x, y = CAMHOME[0] - 700 * q, CAMHOME[1] + 520 * q * q
        S.spider_cam(c, x, y, 1.2, anchors=anchors, snapped=1 if p > .25 else None, ang=-.9 * q)
        flash_burst(k, 2400 - 500, 120, 60, 1 - seg(p, .25, .4))
    if a in ("crowd_roar", "final_wide", "owls_win", "semi_wide"):
        flashes(k)
    rim = RIM

    if a == "top_row":
        q = seg(p, .25, .9)
        halo(c, 380, 330, 120, 90, "fff0c8", .35)
        rig = act(k, "BEN", 380, 360, shooter(k, 1, "smile") if q <= 0 else thrower(k, 1, "happy"), scale=.3, shadow=False)
        if q <= 0:
            S.basketball(c, 390, 360 - .3 * HEIGHT["BEN"] * 1.2, 9)
        elif q < 1:
            fly(k, (400, 200), rim, 260, q, 9 + 15 * q)
        else:
            swish(k, rim, seg(p, .9, 1))
        act(k, "OMAR", 300, 360, A.merge(A.cheer(t, 1), emo="happy"), scale=.3, shadow=False)
    elif a == "crowd_roar" or a == "final_wide":
        if a == "final_wide":
            court_people(k, ben_x=1000, ben_pose=dribble(k, 1, "neutral"), tommy_x=1350, omar_x=1650)
            bounce_ball(k, k.rigs["BEN"], 1)
        else:
            rig = court_people(k, ben_x=1150, ben_pose=shooter(k, 1), ben_ball="held", tommy_x=1430)
    elif a == "scoreboard_ins":
        flashes(k, 8, y1=420)
    elif a == "ben_ball":
        rig = court_people(k, ben_x=1180, ben_pose=shooter(k, 1, look=(.8, -.4)), ben_ball="held", tommy_x=1520, omar_x=None, mates=False, opp=False)
    elif a == "montage_swish":
        cyc = (t * .7) % 1
        x0 = 1100 + 220 * math.sin(int(t * .7) * 2.1)
        rel = .35
        pose = shooter(k, 1, "smile") if cyc < rel else thrower(k, 1, "happy")
        rig = act(k, "BEN", x0, F, pose, jersey="23")
        if cyc < rel:
            held_ball(k, rig)
        else:
            q = (cyc - rel) / .5
            if q <= 1:
                fly(k, (x0 + 60, F - 520), rim, 280, q)
            else:
                swish(k, rim, (q - 1) * 3.3)
        extra(k, "OWL1", "9c7b6a", x0 + 300, F, A.merge(A.reach_up(-1, "shock", -1.1)), .95, head="3a2a24", jersey="12")
    elif a == "ben_eyes":
        rig = act(k, "BEN", 1180, F, shooter(k, 1, look=(.5 + .1 * math.sin(t * 1.3), -.9), emo="neutral", up=1.10 + .04 * math.sin(t * 3.1)), jersey="23")
        held_ball(k, rig)
    elif a == "freeze":
        rig = court_people(k, ben_x=1150, ben_pose=shooter(k, 1, up=1.10 + .04 * math.sin(t * 3.1)), ben_ball="held", tommy_x=1430)
    elif a == "teams_line":
        for j, x in enumerate((700, 880, 1060)):
            extra(k, f"H{j}", ("8592a8", "7b8699", "8a94a6")[j], x, F, idle(k, 1, "neutral"), .95, jersey=str(5 + j * 3))
        act(k, "BEN", 1240, F, idle(k, 1, "neutral", look=(.8, -.1)), jersey="23")
        act(k, "OMAR", 1560, F, idle(k, -1, "neutral", look=(-.8, -.1)), jersey="7")
        act(k, "TOMMY", 1740, F, idle(k, -1, "smile", look=(-.8, -.1)), jersey="4")
        for j, x in enumerate((1920, 2100)):
            extra(k, f"O{j}", ("9c7b6a", "a48773")[j], x, F, idle(k, -1), .95, head="3a2a24" if j else None, jersey=str(9 + j))
    elif a == "ben_scores":
        q = seg(p, .25, .8)
        rig = act(k, "BEN", 1250, F, shooter(k, 1) if q <= 0 else thrower(k, 1, "smile"), jersey="23")
        if q <= 0:
            held_ball(k, rig)
        elif q < 1:
            fly(k, (1310, F - 520), rim, 260, q)
        else:
            swish(k, rim, seg(p, .8, 1))
        extra(k, "OWL1", "9c7b6a", 1500, F, A.merge(A.reach_up(-1, "shock", -1.1)), .95, head="3a2a24", jersey="12")
    elif a == "owls_pass":
        xs = (900, 1250, 1600)
        whos = ("TOMMY", "OWL", "OMAR")
        seg_i = min(2, int(p * 3)); q = (p * 3) % 1
        for j, x in enumerate(xs):
            pose = A.merge(idle(k, 1, "smile"), look=(.8, -.1), reach={"r": (.36, -.62)} if j == seg_i else {})
            if whos[j] == "OWL":
                extra(k, "OWL2", "a48773", x, F, pose, .95, jersey="9")
            else:
                act(k, whos[j], x, F, pose, jersey="4" if j == 0 else "7")
        if seg_i < 2:
            S.basketball(c, xs[seg_i] + 120 + (xs[seg_i + 1] - xs[seg_i]) * q, F - 330 - 60 * math.sin(q * math.pi), 24, q * 6)
        else:
            S.basketball(c, xs[2] + 150, F - 300, 24)
        act(k, "BEN", 1080, F + 30, A.merge(idle(k, 1, "neutral"), look=(.8, -.2)), jersey="23")
    elif a == "omar_shot":
        q = seg(p, .3, .85)
        rig = act(k, "OMAR", 1620, F, A.merge(shooter(k, 1, "neutral") if q <= 0 else thrower(k, 1, "smile")), jersey="7")
        if q <= 0:
            held_ball(k, rig)
        elif q < 1:
            fly(k, (1680, F - 520), rim, 200, q)
        else:
            swish(k, rim, seg(p, .85, 1))
    elif a in ("score_58",):
        flashes(k, 6, y1=420)
    elif a in ("spider_up", "spider_close"):
        if a == "spider_up":
            court_people(k, ben_x=1000, ben_pose=dribble(k, 1, "neutral"), tommy_x=1300, omar_x=1700)
            bounce_ball(k, k.rigs["BEN"], 1)
    elif a == "cable_snap":
        court_people(k, ben_x=1000, ben_pose=A.merge(idle(k, 1, "shock"), look=(-.6, -.9)), tommy_x=1320,
                     tommy_pose=A.merge(idle(k, -1, "shock"), look=(-.6, -.9)), omar_x=1700,
                     omar_pose=A.merge(idle(k, -1, "shock"), look=(-.6, -.9)))
    elif a == "slowmo_court":
        court_people(k, ben_x=1000, ben_pose=A.merge(idle(k, 1, "shock"), look=(-.8, -.6)), ben_ball=None, tommy_x=1320,
                     tommy_pose=A.merge(A.hands_on_head(0, -1, "shock"), look=(-.6, -.7)), omar_x=1700,
                     omar_pose=A.merge(A.recoil(-1), look=(-.7, -.6)))
        held_ball(k, k.rigs["BEN"]) if False else None
    elif a in ("ben_sees", "not_hoop"):
        emo = "angry" if a == "not_hoop" else "shock"
        rig = act(k, "BEN", 1180, F, shooter(k, -1, emo, look=(-.9, -.5)), jersey="23")
        held_ball(k, rig)
    elif a == "open_hoop":
        S.basketball(c, rim[0], rim[1] + 400, 0.01) if False else None
        extra(k, "OWL1", "9c7b6a", 1250, F, A.merge(idle(k, -1, "shock"), look=(-.9, -.6)), .95, head="3a2a24", jersey="12")
        halo(c, rim[0], rim[1], 160, 120, "fff0b0", .35 + .15 * math.sin(t * 6))
    elif a == "big_throw":
        q = seg(p, .15, .7)
        rig = act(k, "BEN", 1450, F, shooter(k, -1, "angry") if q <= 0 else thrower(k, -1, "angry"), jersey="23")
        if q <= 0:
            held_ball(k, rig)
        else:
            fly(k, (1380, F - 520), (-60, 240), 120, q, 26)
        act(k, "TOMMY", 1800, F, A.merge(A.hands_on_head(0, -1, "shock"), look=(-.9, -.3)), jersey="4")
        act(k, "OMAR", 2050, F, A.merge(idle(k, -1, "shock"), look=(-.9, -.4)), jersey="7")
        window = (152, 242, 496, 186)
        SB.window_person(c, "CRANE", window, 400, 520, A.merge(A.hands_on_head(0, 1, "shock"), look=(.8, .3)), scale=.55)
    elif a == "ball_back":
        q = ease(p)
        S.basketball(c, 700 + 1100 * q, F - 60 - 260 * abs(math.sin(q * 3 * math.pi)) * (1 - q), 26, q * 10)
        act(k, "OMAR", 1880, F, A.merge(idle(k, -1, "shock"), look=(-.9, .2)), jersey="7")
        act(k, "BEN", 1150, F, A.merge(idle(k, 1, "neutral"), look=(.8, 0)), jersey="23")
    elif a == "omar_catch":
        rig = act(k, "OMAR", 1700, F, A.merge(idle(k, -1, "shock"), look=(-.9, -.1), reach={"l": (-.26, -.55), "r": (.0, -.55)}), jersey="7")
        S.basketball(c, rig["hands"]["l"][0] - 20, rig["hands"]["l"][1] - 20, 28)
    elif a == "look_nod":
        rig = act(k, "OMAR", 1800, F, A.merge(idle(k, -1, "neutral"), look=(-.9, 0), reach={"l": (-.26, -.55), "r": (.0, -.55)}), jersey="7")
        S.basketball(c, rig["hands"]["l"][0] - 20, rig["hands"]["l"][1] - 20, 28)
        nod = .25 * max(0, math.sin((p - .45) * 18)) if p > .45 else 0
        act(k, "BEN", 1150, F, A.merge(idle(k, 1, "smile"), look=(.9, nod)), jersey="23")
    elif a == "half_court":
        q = seg(p, .2, 1)
        rig = act(k, "OMAR", 1100, F, shooter(k, 1, "neutral") if q <= 0 else thrower(k, 1, "neutral"), jersey="7")
        if q <= 0:
            held_ball(k, rig)
        else:
            fly(k, (1160, F - 520), (rim[0], rim[1] - 20), 360, q)
        act(k, "BEN", 700, F, A.merge(idle(k, 1, "neutral"), look=(.8, -.4)), jersey="23")
        act(k, "TOMMY", 1500, F, A.merge(idle(k, 1, "shock"), look=(.8, -.4)), jersey="4")
    elif a == "rim_spin":
        q = p
        if q < .8:
            ang = q * 14
            S.basketball(c, rim[0] + 34 * math.cos(ang), rim[1] - 22 + 6 * math.sin(ang), 24, ang)
        else:
            swish(k, rim, (q - .8) / .2)
    elif a == "owls_win":
        stands_people(k, "cheer", 33, 690, .6) if False else None
        # shoulder ride, front view: Omar behind Tommy's head, his shins hang over Tommy's chest, Tommy holds them
        c.save(); c.rectangle(0, 0, 2400, F - .70 * HEIGHT["TOMMY"]); c.clip()      # only his upper body shows above Tommy
        act(k, "OMAR", 1500, F - 150, K.seated_pose((1500, F - 330), F - 150, HEIGHT["OMAR"], A.merge(A.cheer(t, 1), emo="laughcry")), jersey="7", shadow=False)
        c.restore()
        tom = act(k, "TOMMY", 1500, F, A.merge(idle(k, 1, "laughcry"), look=(0, -.6), reach={"l": (-.15, -.62), "r": (.15, -.62)}), jersey="4")
        hx, hy, hr = tom["head"]
        sy = hy + hr * .95
        for sd, dx in (("l", -1), ("r", 1)):
            x0 = hx + dx * hr * .95
            x0 = hx + dx * hr * .62
            box(c, x0 - 15, sy - 20, 30, 120, "2b2b3a", 12)           # Omar's shin over Tommy's chest
            oval(c, x0 + dx * 4, sy + 104, 22, 13, "f4f4f4")          # sneaker
            oval(c, *tom["hands"][sd], 14, 14, "1b1820")
        extra(k, "OWL2", "a48773", 1150, F, A.merge(A.cheer(t + .4, 1), emo="happy"), .95, jersey="9")
        extra(k, "OWL1", "9c7b6a", 1850, F, A.merge(A.fist_pump(t, -1), emo="happy"), .95, head="3a2a24", jersey="12")
        act(k, "BEN", 900, F, A.merge(A.clap(t, 1), emo="happy"), jersey="23")
        for j in range(30):                                   # confetti
            rx = (j * 397 + t * 60 * (1 + j % 3)) % 2400
            ry = (j * 211 + t * 220) % 1100
            box(c, rx, ry, 14, 8, ("ffd257", "2879dc", "e8792e", "ffffff")[j % 4], 2)
    elif a in ("rosie_runs", "sock_face"):
        if a == "rosie_runs":
            q = ease(seg(p, 0, .8))
            rx = 2300 - 800 * q
            act(k, "ROSIE", rx, F, running(k, -1, 1.1, "happy") if q < 1 else A.merge(thrower(k, -1, "laughcry")))
            act(k, "BEN", 1100, F, A.merge(idle(k, 1, "smile"), look=(.8, -.1)), jersey="23")
        else:
            q = seg(p, 0, .45)
            act(k, "ROSIE", 1700, F, A.merge(thrower(k, -1, "laughcry")) if q < 1 else A.merge(A.cheer(t, -1), emo="laughcry"))
            hit = q >= 1
            rig = act(k, "BEN", 1180, F, A.merge(A.recoil(1), emo="laughcry", look=(.6, -.2)) if hit and p < .7
                      else A.merge(idle(k, 1, "laughcry")), jersey="23")
            hx, hy, r = rig["head"]
            if not hit:
                fly(k, (1620, F - 460), (hx + r * .6, hy), 60, q, 24, "sock")
            else:
                S.sock_ball(c, hx + 160 + 120 * seg(p, .45, .7), hy + 40 + 300 * seg(p, .45, .7) ** 2, 24)
                if p < .55:
                    SB.impact(c, hx + r * .8, hy, 30, "ffffff")
    elif a in ("maya_comes", "maya_blush", "maya_says2", "kiss_ben"):
        q = ease(seg(p, 0, .7)) if a == "maya_comes" else 1
        mx = 400 + 600 * q
        if a == "maya_comes" and q < 1:
            act(k, "MAYA", mx, F, walking(k, 1, .9, "blush"))
        else:
            kiss = ease(seg(p, .15, .45)) * (1 - ease(seg(p, .65, .85))) if a == "kiss_ben" else 0
            act(k, "MAYA", 1000 + 70 * kiss, F, A.merge(idle(k, 1, "blush"), lean=.16 * kiss, look=(.8, -.2),
                                                        reach={"l": (-.02, -.58), "r": (.16, -.60)}))
        bemo = "blush" if a in ("maya_says2", "kiss_ben") else "shock"
        act(k, "BEN", 1260, F, A.merge(idle(k, -1, bemo), look=(-.8, -.1)), jersey="23")
        if a == "kiss_ben" and p > .4:
            for j in range(3):
                SB.heart(c, 1160 + j * 30, F - 560 - j * 34 - 40 * seg(p, .4, 1), 10 + 3 * j)
        if a == "maya_comes":
            act(k, "ROSIE", 1700, F, A.merge(A.cheer(t, -1), emo="happy"))
            S.sock_ball(c, 1480, F - 20, 24)
    elif a == "bigscreen_kiss":
        flashes(k, 10, y1=700)
    elif a == "ben_dazed":
        rig = act(k, "BEN", 1220, F, A.merge(idle(k, -1, "blush"), look=(.2, -.4), blink=0), jersey="23")
        hx, hy, r = rig["head"]
        for j in range(4):
            ang = t * 3 + j * math.pi / 2
            SB.heart(c, hx + 1.4 * r * math.cos(ang), hy - 1.2 * r + .3 * r * math.sin(ang), 11)
    # ---------------- group game (semi)
    elif a == "semi_wide":
        court_people(k, ben_x=1000, ben_pose=dribble(k, 1, "smile"), tommy_x=1350, omar_x=600, mates=False,
                     omar_pose=A.merge(idle(k, 1), look=(.8, -.1)), owls_col="e8792e")
        bounce_ball(k, k.rigs["BEN"], 1)
    elif a in ("crane_rule_setup", "crane_rule"):
        extra(k, "COACHX", "c0453b", 1350, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)), 1, hair="cap") if False else None
        act(k, "COACH", 1380, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)))
        act(k, "CRANE", 820, F, talk(k, 1, "smile", .6) if a == "crane_rule" else A.merge(idle(k, 1, "smile"), look=(.8, -.1)))
        act(k, "BEN", 1120, F + 20, A.merge(idle(k, -1, "smile"), look=(-.8, -.1)), jersey="23")
        act(k, "OMAR", 1650, F, A.merge(idle(k, -1, "neutral"), look=(-.8, .1)), jersey="7")
    elif a in ("shot_shoulder", "shot_floor", "shot_wave"):
        cyc = (p * 1.6) % 1
        if a == "shot_floor":
            pose = A.merge(idle(k, 1, "smile"), lean=-.0, look=(.8, -.5))
            rig = act(k, "BEN", 1300, F, A.merge(A.crouch(1, "smile"), look=(.8, -.6), reach={"r": (.30, -.62)}), jersey="23")
            start = rig["hands"]["r"]
        elif a == "shot_shoulder":
            rig = act(k, "BEN", 1450, F, A.merge(idle(k, -1, "smile"), look=(-.9, -.1), arms_back=True,
                                                 reach={"r": (.10, -1.05), "l": (-.30, -.6)}), jersey="23")
            start = rig["hands"]["r"]
        else:
            wave = math.sin(t * 9) * .08
            rig = act(k, "BEN", 1350, F, A.merge(idle(k, -1, "happy"), look=(-.9, -.1),
                                                 reach={"l": (-.42, -1.05 + wave), "r": (.36, -1.0)}), jersey="23")
            start = rig["hands"]["r"]
        if cyc < .75:
            fly(k, start, rim, 250, cyc / .75)
        else:
            swish(k, rim, (cyc - .75) / .25)
        extra(k, "OWL1", "9c7b6a", 1850, F, A.merge(A.slump(-1), look=(-.6, -.3)), .95, head="3a2a24", jersey="12")
        act(k, "TOMMY", 900, F, A.merge(A.hands_on_head(0, 1, "shock"), look=(.8, -.3)), jersey="4")
        if a == "shot_wave":
            S.spider_cam(c, 800, 380, .9, anchors=((0, 0), (2400, 0), (0, 700), (2400, 700))) if False else None
    elif a == "omar_open":
        sway = math.sin(t * 4) * .05
        act(k, "OMAR", 2000, F, A.merge(A.reach_up(-1, "sad", -1.1 + sway), look=(-.8, -.2)), jersey="7")
        rig = act(k, "BEN", 1200, F, shooter(k, 1, "smile"), jersey="23")
        q = seg(p, .4, .9)
        if q <= 0:
            held_ball(k, rig)
        elif q < 1:
            fly(k, (1260, F - 520), rim, 300, q)
        else:
            swish(k, rim, 1)
        act(k, "TOMMY", 1500, F, A.merge(A.reach_up(-1, "angry", -1.1), look=(-.8, -.4)), jersey="4")
    elif a == "crowd_quiet":
        court_people(k, ben_x=1000, ben_pose=A.merge(A.fist_pump(t, 1), emo="happy"), tommy_x=1400,
                     tommy_pose=A.merge(A.slump(-1), look=(-.6, .3)), omar_x=600, mates=False,
                     omar_pose=A.merge(A.look_down_shame(1), look=(.4, .3)))


def stands(k):
    """Student section: Rosie (sign) + Maya front row, crowd behind; spider-cam drama."""
    c, a, t, p = k.c, k.a, k.t, k.p
    mood = "shock" if a in ("cam_swing", "rosie_maya_scared", "slowmo", "cam_hit") else "cheer"
    if a == "top_row":
        return top_row(k)
    stands_people(k, mood, seed=12)
    slow = .15 if a == "slowmo" else 1
    rx, mx = 1050, 1390
    if a in ("cam_smash",):
        for j in range(6):                                    # aisle stairs on the left
            box(c, 120, 620 + j * 85, 360, 85, ("4a4f66", "555b74")[j % 2], 0)
            line(c, ((120, 620 + j * 85), (480, 620 + j * 85)), "ffd257", 3)
    scared = a in ("cam_swing", "rosie_maya_scared", "slowmo", "cam_hit")
    if a == "rosie_sign":
        bob = .03 * math.sin(t * 5)
        rr = act(k, "ROSIE", rx, F, A.merge(idle(k, 1, "happy"), look=(.6, -.4),
                 reach={"l": (-.16, -1.08 - bob), "r": (.16, -1.08 - bob)}))
        (lx, ly), (rx2, ry2) = rr["hands"]["l"], rr["hands"]["r"]
        SB.paper(c, (lx + rx2) / 2, min(ly, ry2) - 50, 260, 120, ["BEN = MY", "BROTHER"], ang=0, size=30)
        act(k, "MAYA", mx, F, A.merge(idle(k, -1, "smile"), look=(.6, -.3)))
    elif scared:
        tt = t * slow
        if a == "slowmo" or a == "cam_hit":
            rpose = A.merge(A.cower(tt, 1), look=(-.6, -.7))
            mpose = A.merge(A.recoil(-1), emo="scared", look=(-.4, -.8))
        else:
            rpose = A.merge(idle(k, 1, "shock"), look=(-.7, -.8)) if p < .4 else A.merge(A.cower(tt, 1), look=(-.6, -.7))
            mpose = A.merge(idle(k, -1, "shock"), look=(-.5, -.8)) if p < .4 else A.merge(A.recoil(-1), emo="scared", look=(-.4, -.8))
        act(k, "ROSIE", rx, F, rpose)
        act(k, "MAYA", mx, F, mpose)
    elif a in ("cam_smash",):
        act(k, "ROSIE", rx + 100, F, A.merge(idle(k, -1, "shock"), look=(-.9, .1)))
        act(k, "MAYA", mx + 100, F, A.merge(A.hands_on_head(0, -1, "shock"), look=(-.9, .1)))
    elif a == "scout_stands":
        act(k, "SCOUT", 1500, F, A.merge(A.clap(t, -1), emo="happy", look=(-.8, -.1)))
        act(k, "ROSIE", 900, F, A.merge(A.cheer(t, 1), emo="happy"))
        fr = extra(k, "FAN", "a48773", 1900, F, A.merge(idle(k, -1, "happy"), reach={"l": (-.15, -1.05), "r": (.15, -1.05)}), .9)
        (lx, ly), (rx3, ry3) = fr["hands"]["l"], fr["hands"]["r"]
        SB.paper(c, (lx + rx3) / 2, min(ly, ry3) - 45, 220, 110, ["GO", "OWLS!"], ang=0, size=30)
    # the camera pod
    anchors = ((0, -200), (2400, -200), (2400, 200), (-200, 300))
    if a == "cam_swing":
        q = ease(seg(p, .0, 1))
        x, y = -100 + 1250 * q, 60 + 420 * math.sin(q * math.pi * .55)
        S.spider_cam(c, x, y, 2.0, anchors=anchors, snapped=3, ang=.5 - .3 * q)
        for j in range(3):
            c.new_path(); c.arc(x, y, 150 + 40 * j, 3.4, 4.3)
            c.set_source_rgba(1, 1, 1, .5 - .14 * j); c.set_line_width(5); c.stroke()
    elif a == "rosie_maya_scared":
        x, y = 200 + 500 * p, 250 + 120 * p
        S.spider_cam(c, x, y, 1.8, anchors=anchors, snapped=3, ang=.4)
    elif a == "slowmo":
        x, y = 1050 + 80 * p, 430 + 30 * p
        S.spider_cam(c, x, y, 2.0, anchors=anchors, snapped=3, ang=.25)
        c.set_source_rgba(.75, .82, 1, .12); c.paint()
    elif a == "cam_hit":
        hit = .4
        if p < hit:
            x, y = 1050 + 60 * p, 450
            fly(k, (2600, 700), (x + 40, y), 80, p / hit, 30)
            S.spider_cam(c, x, y, 2.0, anchors=anchors, snapped=3, ang=.25)
        else:
            q = ease(seg(p, hit, 1))
            x, y = 1080 - 900 * q, 450 + 380 * q
            S.spider_cam(c, x, y, 2.0, anchors=anchors, snapped=3, ang=.25 - 2.4 * q)
            if p < hit + .15:
                SB.impact(c, 1120, 450, 90)
                flash_burst(k, 1120, 450, 200, 1 - seg(p, hit, hit + .15))
            S.basketball(c, 1120 + 700 * q, 450 + 500 * q * q, 30, q * 8)
    elif a == "cam_smash":
        c.save(); c.translate(300, 960); c.rotate(.5); c.scale(2.0, 2.0)
        box(c, -40, -30, 80, 56, "22262f", 10); box(c, 36, -18, 40, 32, "15171d", 6)
        c.restore()
        for j in range(12):                                   # shards + sparks
            ang = j / 12 * math.tau
            rr = 60 + 140 * seg(p, 0, .4)
            oval(c, 300 + rr * math.cos(ang), 960 + .4 * rr * math.sin(ang), 8, 5, "9fb4d8")
        if p < .5 and int(t * 12) % 2:
            SB.impact(c, 300, 930, 70, "ffd257")


def top_row(k):
    c, t, p = k.c, k.t, k.p
    stands_people(k, "cheer", seed=51, floor=900, sc=.55)
    # tiny court far below (inset), hoop small
    box(c, 1400, 860, 900, 260, "c98f52", 6)
    S.A_(S.HOOP, c, 2200, 1080, -1, s=S.S * .2)
    rim = S.hoop_rim(2200, -1, 1080, S.S * .2)
    q = seg(p, .25, .9)
    pass


def vip(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a in ("crane_shoot", "crane_screams"):
        act(k, "CRANE", 1150, F, A.merge(A.shout(t, 1, True), look=(.8, .4)))
        extra(k, "AIDE", "5d6673", 1700, F, A.merge(idle(k, -1, "shock"), look=(-.4, .5)), 1.0, hair="cap")
    elif a == "crane_tears":
        q = seg(p, .3, .7)
        cr = act(k, "CRANE", 900, F, A.merge(A.pull(t, 1, "angry"), look=(.8, -.1)))
        for side, ang in (("l", -.3 - q * .4), ("r", .3 + q * .4)):
            x, y = cr["hands"][side]
            SB.paper(c, x + (-30 if side == "l" else 30) * q, y - 40, 80, 130, ["CON" if side == "l" else "TRACT"], ang=ang, size=14)
        act(k, "DAD", 1400, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)))
        act(k, "BEN", 1750, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)), jersey="23")
    elif a == "dad_says2":
        act(k, "CRANE", 850, F, A.merge(A.arms_crossed(1, "angry"), look=(.8, -.1)))
        for j in range(4):
            SB.paper(c, 1000 + j * 60, F - 20, 60, 40, [""], ang=j * .7, size=10)
        act(k, "DAD", 1300, F, A.merge(A.refuse(t, -1), emo="angry", look=(-.8, -.1)))
        act(k, "BEN", 1650, F, A.merge(idle(k, -1, "smile"), look=(-.8, -.2)), jersey="23")


# ------------------------------------------------------------------ KITCHEN
def trophy(c, x, y, s=1.):
    box(c, x - 150 * s, y, 300 * s, 22 * s, "8a6a4f", 4)
    box(c, x - 100 * s, y - 40 * s, 200 * s, 40 * s, "5d4033", 4)
    poly(c, ((x - 50 * s, y - 150 * s), (x + 50 * s, y - 150 * s), (x + 26 * s, y - 80 * s), (x - 26 * s, y - 80 * s)), "e8b84a")
    box(c, x - 10 * s, y - 82 * s, 20 * s, 42 * s, "d6a43a", 3)
    for d in (-1, 1):
        c.new_path(); c.arc(x + d * 56 * s, y - 128 * s, 18 * s, 0, math.tau)
        c.set_source_rgb(*I.C("e8b84a")); c.set_line_width(7 * s); c.stroke()
    S.basketball(c, x, y - 176 * s, 26 * s)
    label(c, "STATE MVP 1999", x, y - 28 * s, int(16 * s), "f4e4c0")


def flat_contract(c):
    poly(c, ((1110, 905), (1290, 905), (1310, 925), (1090, 925)), "fbfbf6")
    line(c, ((1130, 912), (1260, 912)), "2b2b41", 2)
    line(c, ((1140, 918), (1230, 918)), "2879dc", 2)


def kitchen(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    trophy(c, 1765, 400, 1.0)
    night = k.shot.stage == "kitchen_night"
    tbl = a in ("contract_table", "contract_insert", "dad_stares", "dad_says", "dad_phones", "argue", "mom_says")
    if tbl:
        S.LS.kitchen_table(c)
    seat = K.MARKS["kitchen"]["seats"]["chair"]
    if a == "ben_intro":
        rig = act(k, "BEN", 1300, F, A.merge(idle(k, -1, "smile"), look=(-.8, -.1), reach={"r": (.26, -.7)}))
        x, y = rig["hands"]["r"]; oval(c, x, y - 16 - 70 * abs(math.sin(t * 3.2)), 16, 15, "f4f2ea")   # tosses the paper ball
    elif a == "paper_hits_mom":
        SB.bin_(c, 1380, F, 1.2)
        for j in range(4):
            oval(c, 1280 + j * 60, F - 14, 15, 13, "f4f2ea")
        q = seg(p, .1, .55)
        hit = q >= 1
        mom = act(k, "MOM", 1660, F, A.merge(A.hands_on_hips(-1, "angry"), look=(-.9, .1)) if hit else
                  A.merge(idle(k, -1, "neutral"), look=(.2, .3), reach={"l": (-.24, -.6)}))
        hx, hy, r = mom["head"]
        if not hit:
            fly(k, (1060, F - 520), (hx, hy - r * .6), 90, q, 16, trail=False) if False else None
            x, y = bez((1060, F - 520), (hx, hy - r * .6), 90, q)
            oval(c, x, y, 16, 15, "f4f2ea")
        else:
            oval(c, hx + 30 + 40 * seg(p, .55, .8), hy - r - 30 + (F - 16 - (hy - r - 30)) * seg(p, .55, .8) ** 2, 18, 16, "f4f2ea")
            if p < .7:
                SB.impact(c, hx + 10, hy - r, 34)
        act(k, "BEN", 1000, F, A.merge(thrower(k, 1, "smile")) if not hit else A.merge(A.cower(t, 1), look=(.9, -.3)))
    elif a == "dad_knee":
        dad = act(k, "DAD", 1560, F, A.merge(idle(k, -1, "sad"), look=(.5, -.6), lean=.06,
                                            reach={"r": (.10 + .03 * math.sin(t * 4), -.30)}))   # rubs the bad knee
        act(k, "BEN", 1150, F, A.merge(idle(k, 1, "neutral"), look=(.8, -.1)))
    elif a == "trophy":
        halo(c, 1765, 300, 240, 160, "fff3c4", .15 + .05 * math.sin(t * 2))
    elif a in ("contract_table", "contract_insert"):
        flat_contract(c)
        mom = act(k, "MOM", seat[0], F, K.seated_pose(seat, F, HEIGHT["MOM"], A.merge(idle(k, 1, "shock"), look=(.5, .6),
                  reach={"l": (.18, -.50), "r": (.36, -.50)})))
        S.LS.kitchen_table(c); flat_contract(c)                  # Mom sits BEHIND the table
        act(k, "BEN", 1560, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)))
        act(k, "DAD", 1900, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)))
        if a == "contract_insert":
            SB.paper(c, 1210, 860, 420, 300, ["CRANE ACADEMY", "", "$10,000,000", "", "sign here: ________"], size=30)
    elif a in ("dad_stares", "dad_says"):
        flat_contract(c)
        mom = act(k, "MOM", seat[0], F, K.seated_pose(seat, F, HEIGHT["MOM"], A.merge(idle(k, 1, "smile"), look=(.6, -.3),
                  reach={"l": (.18, -.50), "r": (.36, -.50)})))
        S.LS.kitchen_table(c); flat_contract(c)                  # Mom sits BEHIND the table
        act(k, "BEN", 1500, F, A.merge(idle(k, 1, "neutral"), look=(.8, -.1)))
        if a == "dad_says":
            act(k, "DAD", 1840, F, A.merge(A.hand_on_shoulder(1840, 1500, F, HEIGHT["DAD"], HEIGHT["BEN"]), emo="sad", look=(-.8, -.1)))
        else:
            act(k, "DAD", 1840, F, A.merge(idle(k, -1, "sad"), look=(-.8, -.1)))
    elif a == "dad_quits":
        dad = act(k, "DAD", 1450, F, A.merge(idle(k, -1, "happy"), look=(-.8, -.1), reach={"r": (.30, -.62)}))
        x, y = dad["hands"]["r"]
        box(c, x - 10, y - 90, 120, 150, "a77b52", 8); box(c, x, y - 76, 100, 128, "fbfbf6", 4)
        label(c, "MANAGER", x + 50, y - 40, 18, "2b2b41"); label(c, "BEN #23", x + 50, y - 10, 16, "2879dc")
        oval(c, 1450, F - HEIGHT["DAD"] * .62, 18, 22, "e8b84a")                       # lanyard badge
        act(k, "BEN", 1050, F, A.merge(idle(k, 1, "shock"), look=(.8, -.1)))
        act(k, "MOM", 650, F, A.merge(A.hands_on_hips(1, "sad"), look=(.8, -.1)))
    elif a == "dad_phones":
        ph = lambda cc, x0, y0, w, h: box(cc, x0, y0, w, h, "7fb6ff", 2)
        dad = act(k, "DAD", 1350, F, A.merge(talk(k, 1, "smile", .7),
                                            reach={"l": (-.18, -.80), "r": (.18, -.80)}))
        for side in ("l", "r"):
            x, y = dad["hands"][side]
            phone(c, x + (-8 if side == "l" else 8), y - 18, .38, ph)
        act(k, "BEN", 1850, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)))
    elif a in ("argue", "mom_says"):
        act(k, "MOM", 1050, F, talk(k, 1, "angry", .6) if a == "mom_says" else A.merge(A.hands_on_hips(1, "angry"), look=(.8, -.1)))
        act(k, "DAD", 1420 if a == "argue" else 1680, F, A.merge(talk(k, -1, "angry", .5)) if a == "argue" and int(t) % 2 else A.merge(idle(k, -1, "sad"), look=(-.8, -.1)))
    elif a == "promise":
        rz = act(k, "ROSIE", 1200, F, A.merge(A.offer(1, -.6, .36), emo="happy", look=(.8, -.2)))
        x, y = rz["hands"]["r"]
        SB.paper(c, x + 60, y - 40, 160, 120, ["FIRST GAME", "SAT 10 AM"], ang=-.06, size=18)
        act(k, "BEN", 1600, F, A.merge(idle(k, -1, "smile"), look=(-.8, -.1), reach={"r": (.20, -.95)}))


# ------------------------------------------------------------------ BEDROOM
def bedroom(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    night = k.shot.stage == "bedroom_night"
    bseat = K.MARKS["bedroom"]["seats"]["bed"]
    basket_x = 520
    SB.laundry_basket(c, basket_x, F, 1.2)
    if a in ("knock", "rosie_offer", "rosie_says"):
        bed_sit(k, "BEN", 1150, 1, A.merge(idle(k, 1, "neutral" if a == "knock" else "shock"), look=(.9, -.1)))
        q = ease(seg(p, 0, .5)) if a == "knock" else 1
        rx = 2180 - 470 * q
        if a == "knock" and q < 1:
            rz = act(k, "ROSIE", rx, F, walking(k, -1, .8, "smile"))
        else:
            rz = act(k, "ROSIE", 1680, F, A.merge(A.offer(-1, -.58, .36), emo="smile", look=(-.8, -.2)) if a != "rosie_says"
                     else A.merge(talk(k, -1, "smile", .4), reach={"r": (.30, -.6), "l": (-.30, -.6)}))
            x, y = min(rz["hands"].values())
            S.sock_ball(c, x - 10, y - 26, 30)
    elif a == "sock_insert":
        halo(c, 1180, 860, 260, 200, "ffe2a0", .35)
        S.sock_ball(c, 1180, 860 + 6 * math.sin(t * 2), 120, .2 * math.sin(t))
    elif a in ("toss_nolook", "from_bed", "rosie_again"):
        if a == "from_bed":
            sit_at(k, "BEN", bseat, -1, A.merge(idle(k, -1, "smile"), look=(.6, -.2),
                    reach={"l": (-.40, -.95)} if (p * 2) % 1 > .25 else {}))
            src = (bseat[0] - 90, bseat[1] - 300)
        else:
            q0 = .25
            pose = (A.merge(idle(k, -1, "smile"), look=(.9, -.1), reach={"l": (-.28, -.62)}) if p < q0
                    else thrower(k, -1, "happy", look=(.9, -.2)))            # looks AWAY from the basket
            rig = act(k, "BEN", 1500 if a != "rosie_again" else 1300, F, pose)
            src = rig["hands"]["l"]
        q = seg((p * 2) % 1 if a == "from_bed" else p, .25, .85)
        tgt = (basket_x, F - 160)
        if 0 < q < 1:
            fly(k, src, tgt, 260, q, 22, "sock")
        elif q >= 1:
            S.sock_ball(c, basket_x, F - 150, 22)
        elif a != "from_bed":
            S.sock_ball(c, src[0], src[1] - 20, 22)
        if a == "rosie_again":
            act(k, "ROSIE", 1850, F, A.merge(talk(k, -1, "happy", .8), reach={"l": (-.40, -1.0), "r": (.4, -1.0)}))
        elif a == "toss_nolook":
            act(k, "ROSIE", 2050, F, A.merge(idle(k, -1, "shock"), look=(-.9, -.1)))
    elif a == "from_door":
        CAT.draw(c, 1250, F, PPM, -1, {"pose": "sitting", "blink": E.blink_track(t, 2)})
        q = seg(p, .2, .8)
        rig = act(k, "BEN", 2020, F, A.merge(thrower(k, -1, "smile")) if q > 0 else A.merge(idle(k, -1, "smile"), reach={"l": (-.28, -.62)}))
        if 0 < q < 1:
            fly(k, rig["hands"]["l"], (basket_x, F - 160), 340, q, 22, "sock")
        elif q >= 1:
            S.sock_ball(c, basket_x, F - 150, 22)
        act(k, "ROSIE", 1700, F, A.merge(A.cheer(t, -1), emo="happy") if q >= 1 else A.merge(idle(k, -1, "shock"), look=(-.9, -.3)))
    elif a in ("toss_rosie", "eyes_closed", "miss_mile", "rosie_falls", "end_wide"):
        rz_seat = (bseat[0] + 60, bseat[1])
        laughing = a in ("rosie_falls", "end_wide")
        if a == "rosie_falls":
            fall = ease(seg(p, .2, .7))
            act(k, "ROSIE", 1350 + 120 * fall, F, A.merge(A.merge(A.kneel(-1, "laughcry"), reach={"l": (-.26, -.80), "r": (.26, -.80)}) if fall > .5 else A.merge(A.cheer(t, -1)), emo="laughcry"))   # holds her belly, hands apart
        else:
            bed_sit(k, "ROSIE", 1150, 1, A.merge(idle(k, 1, "laughcry" if laughing or a == "miss_mile" and p > .5 else "smile"),
                                                look=(.8, -.1)))
        closed = a in ("eyes_closed", "miss_mile")
        q = seg(p, .3, .7) if a == "miss_mile" else 0
        pose = thrower(k, -1, "happy") if a == "miss_mile" and q > 0 else A.merge(idle(k, -1, "happy" if laughing else "smile"), look=(-.8, -.1),
                                                                                   reach={"l": (-.28, -.62)})
        if closed:
            pose = A.merge(pose, blink=1)
        rig = act(k, "BEN", 1700, F, pose)
        if a == "toss_rosie":
            fly(k, (1250, F - 330), rig["hands"]["l"], 120, seg(p, .2, .7), 22, "sock") if p < .7 else \
                S.sock_ball(c, *rig["hands"]["l"], 22)
        elif a == "eyes_closed":
            S.sock_ball(c, rig["hands"]["l"][0], rig["hands"]["l"][1] - 10, 22)
        elif a == "miss_mile":
            if q <= 0:
                S.sock_ball(c, rig["hands"]["l"][0], rig["hands"]["l"][1] - 10, 22)
            elif q < 1:
                fly(k, rig["hands"]["l"], (300, 560), 160, q, 22, "sock")
            else:
                yy = 560 + (F - 40 - 560) * ease(seg(p, .7, .85))
                S.sock_ball(c, 300 + 40 * seg(p, .7, 1), yy, 22)
                if p < .78:
                    SB.impact(c, 290, 560, 30, "ffffff")
        else:
            S.sock_ball(c, 380, F - 20, 22)


# ------------------------------------------------------------------ DRIVEWAY
def driveway(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    tod = k.shot.stage
    rim = DRIM
    if a in ("drive_shot", "window_smash", "airball"):
        if a == "airball":
            q = seg(p, .2, .8)
            rig = act(k, "BEN", 1000, F, shooter(k, 1, "smile") if q <= 0 else thrower(k, 1, "shock"))
            if q <= 0:
                held_ball(k, rig)
            else:
                fly(k, (1060, F - 520), (2500, 150), 260, q)            # sails over the garage roof
            act(k, "OMAR", 620, F, A.merge(A.hands_on_head(0, 1, "shock"), look=(.8, -.5)))
            return
        win = (470, 470, 250, 200)
        smashed = a == "window_smash" or seg(p, .25, .85) >= 1
        if smashed:
            for dx, dy in ((-60, -40), (40, 30), (80, -70), (-30, 60), (10, -10)):
                line(c, ((620, 560), (620 + dx * 1.6, 560 + dy * 1.4)), "ffffff", 3)
            oval(c, 620, 560, 30, 30, "2a2e3a")
        if a == "window_smash":
            SB.window_person(c, "ORTIZ", win, 600, 900, A.merge(A.shout(t, 1, True), emo="angry", look=(.8, .2)), scale=.9)
            S.basketball(c, 640, 575 + 400 * seg(p, 0, .3) ** 2, 22) if p < .3 else S.basketball(c, 700, 940, 22)
            label(c, "AGAIN?!", 600, 430, 40, "c63c3c") if p > .4 else None
        else:
            q = seg(p, .25, .85)
            rig = act(k, "BEN", 1050, F, shooter(k, 1, "smile") if q <= 0 else A.merge(thrower(k, 1, "shock" if q > .45 else "smile")))
            bb = (rim[0] + 70, rim[1] - 120)                          # backboard edge
            if q <= 0:
                held_ball(k, rig)
            elif q < .45:
                fly(k, (1110, F - 520), bb, 160, q / .45)
            elif q < 1:
                fly(k, bb, (620, 560), 120, (q - .45) / .55)
    elif a in ("limo_arrives", "crane_steps", "gold_shoes", "crane_card", "crane_offer"):
        q = ease(seg(p, 0, .75)) if a == "limo_arrives" else 1
        SB.limo(c, -1000 + 1330 * q, F - 60, 1.0)                     # real size, parked behind the walkers
        if a == "limo_arrives":
            act(k, "BEN", 1750, F, A.merge(idle(k, -1, "shock"), look=(-.9, -.1)))
            act(k, "DAD", 2050, F, A.merge(idle(k, -1, "shock"), look=(-.9, -.1)))
            return
        step = ease(seg(p, 0, .6)) if a == "crane_steps" else 1
        crane_x = 900 + 300 * step
        pose = walking(k, 1, .8, "smile") if a == "crane_steps" and step < 1 else (
            A.merge(A.offer(1, -.55, .38), emo="smile", look=(.8, -.1)) if a in ("crane_offer",) else A.merge(idle(k, 1, "smile"), look=(.8, -.1)))
        if a == "crane_offer":
            pose = A.merge(pose, mouth=0)
        cr = act(k, "CRANE", crane_x, F, pose)
        if a == "crane_offer":
            x, y = cr["hands"]["r"]
            SB.paper(c, x + 40, y - 30, 120, 160, ["CONTRACT", "$10,000,000"], size=14)
        if a == "gold_shoes":
            for j in range(6):
                ang = t * 2 + j
                c.save(); c.translate(1150 + 160 * math.cos(ang), 1080 + 40 * math.sin(ang))
                halo(c, 0, 0, 18, 18, "fff3c4", .9); c.restore()
        act(k, "BEN", 1700, F, A.merge(idle(k, -1, "shock"), look=(-.8, -.2)))
        act(k, "DAD", 2000, F, A.merge(idle(k, -1, "shock"), look=(-.8, -.2)))
    elif a in ("tommy_letter", "postcard"):
        if a == "postcard":
            SB.paper(c, 1250, 860, 520, 320, ["OMAR,", "college is wild.", "thank you. Tommy #4"], ang=-.04, size=32, col="fdf1d8")
            box(c, 1428, 712, 66, 76, "e8792e", 6)                     # stamp in the corner, clear of the text
            return
        jump = abs(math.sin(t * 5)) * 40
        tm = act(k, "TOMMY", 1100, F - jump, A.merge(A.cheer(t, 1), emo="laughcry"), jersey="4", shadow=False)
        x, y = tm["hands"]["r"]
        SB.paper(c, x + 22, y - 28, 140, 100, ["STATE U", "FULL", "SCHOLARSHIP"], size=14)
        oval(c, x, y, 13, 13, "1b1820")                       # fingers over the paper edge
        act(k, "TMOM", 750, F, A.merge(A.clap(t, 1), emo="laughcry"))
        act(k, "OMAR", 1500, F, A.merge(A.cheer(t + .5, -1), emo="happy"), jersey="7")
    elif a in ("omar_dawn", "omar_miss", "omar_keeps"):
        q = (t * .55) % 1
        miss = a == "omar_miss" or (a == "omar_keeps" and int(t * .55) % 2 == 0)
        rig = act(k, "OMAR", 1000, F, shooter(k, 1, "neutral") if q < .3 else thrower(k, 1, "neutral"))
        if q < .3:
            held_ball(k, rig)
        else:
            qq = (q - .3) / .5
            tgt = (rim[0] + (40 if miss else 0), rim[1] - (10 if miss else 0))
            if qq <= 1:
                fly(k, (1060, F - 520), tgt, 160, qq)
            elif miss:
                S.basketball(c, tgt[0] + 200 * (qq - 1) * 3, tgt[1] - 40 + 300 * ((qq - 1) * 3) ** 2, 24)
            else:
                swish(k, rim, (qq - 1) * 2.5)
    elif a in ("hundred", "omar_ball_rolls", "ben_teach", "omar_how", "ben_look", "omar_no"):
        if a == "hundred":
            q = (t * .9) % 1
            rig = act(k, "BEN", 1000, F, shooter(k, 1, "smile") if q < .3 else thrower(k, 1, "happy"))
            if q < .3:
                held_ball(k, rig)
            elif q < .85:
                fly(k, (1060, F - 520), rim, 160, (q - .3) / .55)
            else:
                swish(k, rim, (q - .85) / .15)
            om = act(k, "OMAR", 600, F, A.merge(idle(k, 1, "shock"), look=(.8, -.4), reach={"r": (.24, -.62)}))
            x, y = om["hands"]["r"]
            SB.paper(c, x + 20, y - 40, 130, 100, [f"{min(100, 60 + int(p * 41))}/100"], size=26)
            return
        rolled = a == "omar_ball_rolls"
        S.basketball(c, 760 - (300 * ease(p) if rolled else 300), F + 10, 26, -p * 8)
        bpose = {"ben_teach": talk(k, -1, "smile", .5), "ben_look": A.merge(A.shrug(-1), emo="smile")}.get(a, A.merge(idle(k, -1, "smile"), look=(-.8, -.1)))
        act(k, "BEN", 1380, F, bpose)
        opose = {"omar_how": talk(k, 1, "neutral", .4), "omar_no": A.merge(A.refuse(t, 1), emo="neutral"),
                 "omar_ball_rolls": A.merge(A.slump(1), look=(.5, .4))}.get(a, A.merge(idle(k, 1, "neutral"), look=(.8, -.1)))
        act(k, "OMAR", 1000, F, opose)
    elif a in ("record_night", "rim_swish", "pass_record", "omar_asleep"):
        sit_x = 520
        SB.sit(CHAIR, c, sit_x, "OMAR", 1, pose=A.merge(idle(k, 1, "neutral"),
               blink=1 if a in ("pass_record", "omar_asleep") and p > .3 or a == "omar_asleep" else 0, look=(.3, .3),
               reach={"r": (.30, -.55)}))
        x, y = sit_x + .30 * HEIGHT["OMAR"], F - .52 * HEIGHT["OMAR"]       # his hand on the card
        n = {"record_night": 4900 + int(p * 200), "rim_swish": 5100, "pass_record": 5180 + int(p * 60), "omar_asleep": 3000}[a]
        SB.paper(c, x + 20, y - 40, 130, 90, [f"{n:,}"], ang=.2 if a == "omar_asleep" else 0, size=26)
        if a == "omar_asleep" or (a == "pass_record" and p > .45):
            SB.zzz(c, sit_x + 120, F - 640)
        q = (t * 1.1) % 1
        if a != "omar_asleep":
            rig = act(k, "BEN", 1000, F, shooter(k, 1, "smile") if q < .3 else thrower(k, 1, "happy"))
            if q < .3:
                held_ball(k, rig)
            elif q < .8:
                fly(k, (1060, F - 520), rim, 120, (q - .3) / .5)
            else:
                swish(k, rim, (q - .8) / .2)
        if a == "pass_record" and p > .5:
            for j in range(10):
                rx = (j * 241 + t * 50) % 2400; ry = (j * 113 + t * 200) % 1100
                box(c, rx, ry, 12, 7, ("ffd257", "2879dc", "ffffff")[j % 3], 2)


# ------------------------------------------------------------------ SCHOOL
def classroom(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a in ("class_back", "teacher_stops"):
        SB.bin_(c, 1950, F, 1.1)
        talking = a == "class_back" and p < .5
        act(k, "TEACHER", 1250, F, talk(k, -1, "neutral", .5) if talking else A.merge(idle(k, -1, "shock"), look=(.6, .2), mouth=.5))
        if a == "class_back":
            desk_sit(k, "KID", 700, 1, A.merge(idle(k, 1, "shock"), look=(.8, -.2)))
            q = seg(p, .15, .6)
            if 0 < q < 1:
                x, y = bez((380, 820), (1950, F - 120), 340, q); oval(c, x, y, 16, 15, "f4f2ea")
            elif q >= 1:
                oval(c, 1950, F - 100, 15, 13, "f4f2ea")
            act(k, "BEN", 300, F, thrower(k, 1, "smile") if q > 0 else idle(k, 1, "smile"))
        else:
            desk_sit(k, "KID", 700, 1, A.merge(idle(k, 1, "shock"), look=(.8, -.2)))
            desk_sit(k, "MAYA", 1560, -1, A.merge(idle(k, -1, "smile"), look=(-.8, -.1)))
    elif a in ("plane_fly", "plane_lands", "maya_showoff", "lunch"):
        desk_sit(k, "BEN", 820, 1, A.merge(idle(k, 1, "blush" if a != "plane_fly" else "smile"), look=(.8, -.2)))
        memo = {"plane_fly": "neutral", "plane_lands": "smile", "maya_showoff": "blush", "lunch": "smile"}[a]
        if a == "lunch":
            desk_sit(k, "MAYA", 1120, -1, A.merge(idle(k, -1, "smile"), look=(-.8, -.1)))
            for x in (930, 1010):
                box(c, x - 40, 905, 80, 18, "f2c94c", 6)                  # lunch trays on the desks
                oval(c, x, 900, 18, 8, "e07a2c")
            SB.heart(c, 970, F - 560 - 20 * math.sin(t * 2), 12)
            return
        hold = a == "plane_lands" and p >= .5
        desk_sit(k, "MAYA", 1560, -1, A.merge(idle(k, -1, memo), look=(-.8, -.1)))
        if a == "plane_fly":
            q = seg(p, .1, .85)
            x, y = bez((960, F - 360), (1440, F - 300), 160, q)
            S.paper_plane(c, x, y, 1.1, .1 - .3 * q, "Hi")
        else:
            S.paper_plane(c, 1440, F - 290, .9, .1, "Hi") if a == "plane_lands" and p < .5 else None
            if a == "plane_lands" and p >= .5:
                # the note lies on Ben's desk corner, slid over from Maya
                poly(c, ((1450, 950), (1570, 950), (1585, 974), (1437, 974)), "fbfbf6")
                label(c, "Show off.", 1510, 967, 15, "2b2b41"); SB.heart(c, 1565, 960, 5)
    elif a == "note_insert":
        SB.paper(c, 1200, 860, 520, 300, ["Show off."], ang=-.05, size=72)
        SB.heart(c, 1390, 900 + 4 * math.sin(t * 4), 26 + 3 * math.sin(t * 4))


def gym(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a in ("dodge_throw", "dodge_hit"):
        xs = (1500, 1660, 1820, 1980, 2140)
        pts = [(860, F - 470), (1300, 300), (2350, 520), (1600, 760), (2300, 860)]
        q = seg(p, .1, .95) if a == "dodge_throw" else seg(p, 0, .7)
        hit_n = int(q * 5.99) if a == "dodge_hit" else int(seg(q, .55, 1) * 5)
        for j, x in enumerate(xs):
            hit = j < hit_n
            extra(k, f"K{j}", ("9a8f84", "8a7f99", "a48773", "7f8a6f", "8592a8")[j], x, F + (j % 2) * 40,
                  A.merge(A.recoil(-1), emo="shock") if hit else A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)), .9)
            if hit and a == "dodge_hit":
                SB.impact(c, x - 40, F - 330, 26)
        if a == "dodge_throw":
            act(k, "BEN", 820, F, thrower(k, 1) if q > 0 else shooter(k, 1, "smile", up=.8))
            if q > 0:
                n = len(pts) - 1; i = min(n - 1, int(q * n)); qq = q * n - i
                x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * qq; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * qq
                oval(c, x, y, 30, 30, "d8343a")
            mr = act(k, "MAYA", 420, F, A.merge(idle(k, 1, "smile"), look=(.8, -.1), reach={"r": (.26, -.70)}))
            SB.phone_in(c, mr, "r")
        else:
            x = 1450 + 800 * q
            oval(c, x, F - 330 + 60 * math.sin(q * 20), 30, 30, "d8343a")
    elif a == "maya_films":
        mr = act(k, "MAYA", 650, F, A.merge(idle(k, 1, "smile" if p > .4 else "shock"), look=(.8, -.1), reach={"r": (.30, -.74)}))
        x, y = mr["hands"]["r"]
        phone(c, x + 10, y - 40, .7, lambda cc, x0, y0, w, h: (box(cc, x0, y0, w, h, "e0caa6", 0), oval(cc, x0 + w / 2, y0 + h * .6, 12, 12, "d8343a"),
                                                              label(cc, "REC", x0 + w / 2, y0 + 20, 14, "d8343a")))
        extra(k, "K0", "9a8f84", 1200, F + 40, A.merge(A.recoil(-1), emo="shock"), .9)
    elif a in ("owls_join", "owls_team"):
        if a == "owls_join":
            act(k, "OMAR", 1150, F, A.merge(A.offer(1), emo="neutral", look=(.8, -.1)), jersey="7")
            tr = act(k, "TOMMY", 1500, F, A.merge(A.offer(-1), emo="smile", look=(-.8, -.1)), jersey="4")
            x, y = tr["hands"]["r"] if tr["hands"]["r"][0] < tr["hands"]["l"][0] else tr["hands"]["l"]
            SB.paper(c, x - 110, y + 10, 220, 80, ["EASTSIDE OWLS"], size=22, col="e8792e")
            oval(c, x, y, 14, 14, "1b1820")
        else:
            for j, (x, col) in enumerate(((600, "9a8f84"), (800, "a48773"), (1650, "8a7f99"), (1850, "7f8a6f"))):
                extra(k, f"O{j}", col, x, F, A.merge(A.cheer(t + j, 1 if x < 1200 else -1), emo="happy"), .9 + .04 * j, hair=(None, "cap", "curly", None)[j])
            act(k, "TOMMY", 1050, F, A.merge(A.cheer(t, 1), emo="happy"), jersey="4")
            act(k, "OMAR", 1350, F, A.merge(idle(k, -1, "smile"), look=(-.8, -.1)), jersey="7")
    elif a in ("same_team", "pass_omar", "carrying"):
        if a == "carrying":
            act(k, "OMAR", 1400, F, A.merge(A.hand_on_shoulder(1400, 1150, F, HEIGHT["OMAR"], HEIGHT["BEN"]), emo="happy", look=(-.8, -.1),
                                            mouth=.3 + .3 * abs(math.sin(t * 7))), jersey="7")
            act(k, "BEN", 1150, F, A.merge(A.shrug(1), emo="happy"), jersey="23")
            return
        q = seg(p, .2, .55)
        act(k, "BEN", 900, F, A.merge(thrower(k, 1, "smile")) if q > 0 else dribble(k, 1, "smile"), jersey="23")
        rim = S.hoop_rim(2320, -1, 1010, S.S * .8)
        orig = act(k, "OMAR", 1750, F, shooter(k, 1, "happy") if q >= 1 else A.merge(idle(k, -1, "smile"), look=(-.8, -.1)), jersey="7")
        if q <= 0:
            bounce_ball(k, k.rigs["BEN"], 1)
        elif q < 1:
            fly(k, (960, F - 500), (1720, F - 520), 60, q)
        else:
            q2 = seg(p, .6, .95)
            if q2 <= 0:
                held_ball(k, orig)
            elif q2 < 1:
                fly(k, (1780, F - 520), rim, 120, q2, 22)
            else:
                swish(k, rim, 1, 22)
        extra(k, "D1", "9c7b6a", 1300, F, A.merge(A.reach_up(-1, "shock", -1.0)), .95, head="3a2a24", jersey="2")


def hallway(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a in ("door_bonk", "door_bonk2", "door_rub"):
        if a == "door_rub":
            rig = act(k, "BEN", 1000, F, A.merge(A.hands_on_head(0, 1, "shame"), look=(.6, .3)))
            hx, hy, r = rig["head"]
            for j in range(3):
                ang = t * 4 + j * 2.1
                halo(c, hx + 1.2 * r * math.cos(ang), hy - 1.2 * r + 10 * math.sin(ang), 16, 16, "ffd257", .9)
            act(k, "MAYA", 1550, F, A.merge(A.cover_face(t, -1), emo="happy"))
            return
        q = ease(seg(p, 0, .5))
        bx = 300 + 400 * q
        hit = q >= 1
        poly(c, ((650, 600), (740, 640), (740, 1080), (650, 1040)), "3fa6a8")       # open locker door sticking out
        line(c, ((660, 700), (730, 730)), "2f8587", 4); line(c, ((660, 760), (730, 790)), "2f8587", 4)
        if not hit:
            act(k, "BEN", bx, F, walking(k, 1, .9, "blush", look=(-.9, -.2)))     # looking back at Maya
        else:
            rig = act(k, "BEN", 700, F, A.merge(A.recoil(-1), emo="shock"))
            hx, hy, r = rig["head"]
            if p < .75:
                SB.impact(c, hx + r, hy, 34)
        act(k, "MAYA", 1600 if a == "door_bonk" else 250, F, A.merge(A.cover_face(t, -1 if a == "door_bonk" else 1), emo="happy") if hit
            else A.merge(idle(k, -1 if a == "door_bonk" else 1, "smile")))
    elif a == "phone_views":
        mr = act(k, "MAYA", 1000, F, A.merge(idle(k, 1, "happy"), look=(.6, .2), reach={"r": (.34, -.72)}))
        x, y = mr["hands"]["r"]

        def screen(cc, x0, y0, w, h):
            box(cc, x0, y0, w, h, "1c1f2b", 0)
            box(cc, x0 + 6, y0 + 20, w - 12, h * .45, "e6b479", 4)
            oval(cc, x0 + w / 2, y0 + 20 + h * .22, 10, 10, "d8343a")
            n = 40 * ease(p) ** 2
            label(cc, f"{n:.1f}M" if n < 39.9 else "40M", x0 + w / 2, y0 + h * .72, 20, "ffffff")
            label(cc, "views", x0 + w / 2, y0 + h * .84, 12, "c9ccd2")
        phone(c, x + 30, y - 70, 1.0, screen)
        act(k, "KID", 1500, F, A.merge(idle(k, -1, "shock"), look=(-.8, -.1)))
    elif a in ("maya_asks", "maya_closes", "maya_says"):
        sad = a != "maya_asks"
        mr = act(k, "MAYA", 900, F, A.merge(talk(k, 1, "smile", .4), reach={"l": (-.18, -.6), "r": (.18, -.66)}) if not sad else
                 (A.merge(idle(k, 1, "sad"), look=(.6, .1), reach={"l": (-.18, -.55), "r": (.05, -.55)}) if a == "maya_says" else
                  A.merge(A.look_down_shame(1), emo="sad", look=(.6, .3), reach={"l": (-.18, -.55), "r": (.05, -.55)})))
        x, y = mr["hands"]["l"]
        box(c, x - 10, y - 50, 70, 90, "2fb3a6", 6); line(c, ((x - 4, y - 40), (x + 50, y - 40)), "ffffff", 3)
        br = act(k, "BEN", 1450, F, A.merge(idle(k, -1, "neutral"), look=(.4, .4), reach={"l": (-.22, -.66)}))
        SB.phone_in(c, br, "l")
        if a == "maya_closes" and p > .6:
            pass
    elif a == "paper_front":
        SB.paper(c, 1200, 860, 640, 420, ["THE HAWK TIMES", "", "THE BEST MISS EVER", "by Maya"], size=40)
        SB.heart(c, 1440, 1010, 12)
        box(c, 980, 900, 160, 110, "2a3150", 4); S.basketball(c, 1060, 955, 34)


def roof(k):
    c, t, p = k.c, k.t, k.p
    q = seg(p, .2, .85)
    rig = act(k, "BEN", 900, F, shooter(k, 1, "smile") if q <= 0 else thrower(k, 1, "happy"))
    if q <= 0:
        held_ball(k, rig)
    elif q < 1:
        fly(k, (960, F - 520), (1880, 900), 300, q, 26 - 14 * q)
    else:
        for j in range(8):                                   # splash
            ang = -math.pi * j / 7
            oval(c, 1880 + 50 * math.cos(ang) * seg(p, .85, 1) * 2, 890 + 40 * math.sin(ang) * seg(p, .85, 1) * 2, 5, 7, "bfe8ff")
    act(k, "OMAR", 500, F, A.merge(A.cheer(t, 1), emo="happy") if q >= 1 else A.merge(idle(k, 1, "shock"), look=(.8, .2)))
    mr = act(k, "MAYA", 1350, F, A.merge(idle(k, -1, "smile"), look=(-.8, -.1), reach={"l": (-.30, -.74)}))
    SB.phone_in(c, mr, "l")


def locker(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    S.locker_bench(c, 600, 900)
    jersey_on_bench = a in ("jersey_bench", "door_close") or (a == "quiet" and p > .6)
    if jersey_on_bench:
        box(c, 1020, 1000, 200, 60, "3f9a55", 10); label(c, "7", 1120, 1040, 40, "ffffff")
    if a in ("omar_shouts", "ben_cruel", "quiet"):
        act(k, "OMAR", 900, F + 60, A.merge(A.shout(t, 1, True), look=(.9, -.1)) if a == "omar_shouts" else
            A.merge(idle(k, 1, "shock" if a == "ben_cruel" else "sad"), look=(.9, 0)), jersey="7" if not jersey_on_bench else None)
        act(k, "BEN", 1450, F + 60, A.merge(talk(k, -1, "angry", .4)) if a == "ben_cruel" else A.merge(A.arms_crossed(-1, "angry")), jersey="23")
        for j, x in enumerate((300, 2050)):
            extra(k, f"M{j}", ("8592a8", "7b8699")[j], x, F + 60, A.merge(idle(k, 1 if x < 1000 else -1, "shock"), look=(.6 if x < 1000 else -.6, 0)), .96)
    elif a == "jersey_bench":
        oval(c, 1120, 1040, 4, 4, "ffffff")
    elif a == "door_close":
        q = ease(seg(p, 0, .6))
        act(k, "OMAR", 1700 + 500 * q, F + 60, walking(k, 1, .7, "sad"))
        act(k, "BEN", 1000, F + 60, A.merge(idle(k, 1, "sad"), look=(.9, .2)), jersey="23")


BUSWIN = (2012, 440, 152, 195)                                  # 2nd bus window pane (world)


def parking(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    BUS.draw(c, 2450, 1000, PPM * .8, -1, {})
    if a in ("parking_wide", "tommy_car", "tommy_says"):
        SEDAN.draw(c, 1150, 1080, PPM, 1, {})
        act(k, "TMOM", 820, 1180, A.merge(A.hand_on_shoulder(820, 620, 1180, HEIGHT["TMOM"], HEIGHT["TOMMY"]), emo="sad", look=(-.8, .1)))
        act(k, "TOMMY", 620, 1180, A.merge(talk(k, 1, "cry", .4)) if a == "tommy_says" else A.wipe_tears(t, 1), jersey="4")
        if a == "parking_wide":
            SB.window_person(c, "BEN", BUSWIN, 2088, 845, A.merge(idle(k, -1, "sad"), look=(-.8, .1)), .8)
    elif a == "scout_leaves":
        q = ease(seg(p, 0, .9))
        sr = act(k, "SCOUT", 1150 + 750 * q, 1180, walking(k, 1, .8, "neutral", reach={"l": (-.24, -.55)}))
        box(c, sr["hands"]["l"][0] - 40, sr["hands"]["l"][1] - 60, 70, 90, "a77b52", 6)
        act(k, "TOMMY", 800, 1180, A.merge(idle(k, 1, "cry"), look=(.9, .1)), jersey="4")
        act(k, "TMOM", 600, 1180, A.merge(idle(k, 1, "sad"), look=(.9, .1)))
    elif a == "bus_window":
        SB.window_person(c, "BEN", BUSWIN, 2088, 845, A.merge(idle(k, -1, "sad"), look=(-.8, .2)), .8)
        c.set_source_rgba(.75, .88, .95, .22); c.rectangle(*BUSWIN); c.fill()      # glass
        k.rigs.pop("BEN", None)


def studio(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    box(c, 580, 402, 798, 231, "483651", 16); box(c, 592, 413, 774, 207, "785477", 13)
    label(c, "SATURDAY SHOWTIME", 979, 493, 52, "fbe3bd")
    label(c, "THE KID WHO NEVER MISSES", 979, 566, 40, "ffe8bd")
    box(c, 635, 676, 364, 115, "2a2533", 10); label(c, "POPCORN: 37/37", 817, 735, 34, "a2dfb0")   # covers the old luck meter
    host_x = 1900
    open_m = .7
    hr = act(k, "HOST", host_x, F, A.merge(idle(k, -1, "happy"), mouth=open_m, look=(-.8, -.2), lean=-.05))
    hx, hy, r = hr["head"]
    cyc = (t * .8) % 1
    rig = act(k, "BEN", 470, F, thrower(k, 1, "smile") if cyc > .2 else A.merge(idle(k, 1, "smile"), reach={"r": (.26, -.62)}))
    if cyc > .2:
        q = (cyc - .2) / .7
        if q <= 1:
            x, y = bez((540, F - 500), (hx, hy + r * .3), 300, q)
            for j in range(3):
                oval(c, x + j * 9, y + (j % 2) * 7, 12, 10, "fff6d8")
    if a == "popcorn":
        stands = None


def soccer(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    # kids on the pitch (small, far)
    for j, x in enumerate((2090, 2250, 2410, 2570)):                 # far side of the pitch, clear of the goal (1210–1795)
        extra(k, f"S{j}", ("9b7fd6", "f3d36b", "9b7fd6", "f3d36b")[j], x + 50 * math.sin(t + j), 940, running(k, -1 if j % 2 else 1, .9, "happy"),
              .58, h=400)
    oval(c, 2200 + 110 * math.sin(t * 1.3), 935, 10, 10, "ffffff")
    if a in ("empty_bench", "rosie_looks"):
        q = .5 + .5 * math.sin(t * .7)
        act(k, "ROSIE", 1300, F + 40, A.merge(idle(k, -1, "sad"), look=(-.9, .1), reach={"l": (-.18, -.45), "r": (.18, -.45)}), jersey="9")
        halo(c, 950, 960, 220, 60, "ffffff", .12)
        act(k, "MOM", 650, F + 60, A.merge(A.clap(t, 1), emo="smile")) if a == "empty_bench" else None
    elif a in ("dad_coach", "ben_cheers"):
        dr = act(k, "DAD", 1150, F + 40, A.merge(A.shout(t, 1, False), emo="happy", look=(.8, -.1)))
        act(k, "ROSIE", 1700, F + 40, A.merge(A.cheer(t, -1), emo="happy"), jersey="9")
        br = act(k, "BEN", 650, F + 60, A.merge(A.cheer(t, 1), emo="happy"))
        SB.paper(c, br["hands"]["l"][0], br["hands"]["l"][1] - 60, 200, 100, ["GO", "ROSIE!"], ang=-.1, size=26)
        act(k, "MOM", 420, F + 60, A.merge(A.clap(t, 1), emo="happy"))


def hotel(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    top = F - S.DESK.meta["contacts"]["top"][1] * PPM
    SB.paper(c, 1900, top - 12, 200, 24, [""], size=10)
    line(c, ((1990, top - 30), (2050, top - 10)), "e8b84a", 6)
    seat = (900, F - BED.meta["contacts"]["mattress"][1] * PPM)
    if a not in ("ben_alone", "ben_reads", "throw_bin", "no_smile"):
        BED.draw(c, 760, F, PPM, 1, {})
    SB.bin_(c, 1500, F, 1.1)
    box(c, 1100, F - 130, 230, 130, "3d4a6e", 20)                     # sports bag
    line(c, ((1130, F - 130), (1215, F - 200), (1300, F - 130)), "2a3150", 8)
    if a == "contract_desk":
        SB.paper(c, 1985, top - 60, 300, 200, ["CRANE ACADEMY", "flight: 7:00 AM", "visits: 2 / year"], ang=-.03, size=22)
        line(c, ((2080, top - 30), (2160, top - 10)), "e8b84a", 8)
        return
    if a in ("phone_msg", "phone_msg2"):
        def screen(cc, x0, y0, w, h):
            box(cc, x0, y0, w, h, "f2f4f8", 0)
            label(cc, "Omar", x0 + w / 2, y0 + 22, 15, "3f9a55")
            label(cc, "3 days ago", x0 + w / 2, y0 + 40, 9, "8a8f99")
            if a == "phone_msg2":
                n = 1 + int(seg(p, 0, .7) * 7)
                words = "Good luck. You won't need it.".split()[:n]
                box(cc, x0 + 6, y0 + 56, w - 12, 64, "dff1e4", 8)
                label(cc, " ".join(words[:3]), x0 + w / 2, y0 + 80, 11, "2b2b41")
                label(cc, " ".join(words[3:]), x0 + w / 2, y0 + 100, 11, "2b2b41")
            else:
                box(cc, x0 + 6, y0 + 56, w - 12, 64, "dff1e4", 8)
                label(cc, "1 new message", x0 + w / 2, y0 + 92, 10, "6b6177")
        halo(c, 900, 860, 260, 220, "9fc3ff", .25)
        phone(c, 900, 860, 1.9, screen, ang=.03 * math.sin(t))
        return
    if a == "note_insert2":
        SB.paper(c, 1200, 860, 500, 340, ["for practice", "", "— R"], ang=.04, size=54, col="fffbe8")
        S.sock_ball(c, 1420, 980, 70)
        SB.heart(c, 1290, 960, 18)
        return
    if a == "wallet_plane":
        box(c, 900, 760, 520, 300, "5a3f30", 20)                     # open leather wallet
        box(c, 915, 775, 240, 270, "6b4a38", 14); box(c, 1165, 775, 240, 270, "6b4a38", 14)
        line(c, ((1160, 765), (1160, 1055)), "3e2a20", 6)
        for j in range(3):
            box(c, 935, 800 + j * 60, 200, 46, ("d8c7a8", "9fb7d6", "e3b46a")[j], 6)   # cards in the slots
        line(c, ((920, 1040), (1400, 1040)), "8b6a52", 3)
        S.paper_plane(c, 1290, 900, 1.6, -.1, "Hi")
        SB.heart(c, 1250, 900, 16)
        return
    if a in ("hotel_wide", "window_city"):
        act(k, "BEN", 1400, F, A.merge(idle(k, -1, "sad"), look=(-.6, -.2)))
        return
    if a == "ben_alone":
        bed_sit(k, "BEN", 760, 1, A.merge(idle(k, 1, "sad"), look=(.6, .3)))
    elif a == "ben_reads":
        br = bed_sit(k, "BEN", 760, 1, A.merge(idle(k, 1, "sad"), look=(.7, .6)))
        x, y = br["hands"]["r"]
        poly(c, ((x - 30, y + 6), (x + 170, y + 6), (x + 195, y + 40), (x - 45, y + 40)), "fbfbf6")   # lies flat on the quilt
        label(c, "CONTRACT · 2 visits/yr", x + 75, y + 28, 15, "2b2b41")
    elif a == "bag_find":
        br = act(k, "BEN", 1250, F, A.merge(A.crouch(1, "shock"), look=(.6, .6), reach={"r": (.30, -.40)}))
        x, y = br["hands"]["r"]
        S.sock_ball(c, x + 10, y - 20, 26)
    elif a in ("throw_bin", "no_smile"):
        q = seg(p, .2, .6) if a == "throw_bin" else 1
        br = bed_sit(k, "BEN", 760, 1, A.merge(idle(k, 1, "sad"), look=(.8, .2)))
        if q > 0:
            br["hands"]["r"] = (br["hands"]["r"][0] + 40, br["hands"]["r"][1] - 120)
        if q <= 0:
            S.sock_ball(c, br["hands"]["r"][0], br["hands"]["r"][1] - 10, 22)
        elif q < 1:
            fly(k, br["hands"]["r"], (1500, F - 130), 160, q, 22, "sock")
        else:
            S.sock_ball(c, 1500, F - 112, 22)


LOC = {"arena": arena, "arena_semi": arena, "stands": stands, "vip": vip, "kitchen": kitchen, "kitchen_night": kitchen,
       "bedroom": bedroom, "bedroom_night": bedroom, "driveway": driveway, "driveway_dusk": driveway, "driveway_night": driveway,
       "classroom": classroom, "gym": gym, "hallway": hallway, "roof": roof, "locker": locker, "parking": parking,
       "studio": studio, "soccer": soccer, "hotel": hotel}


def play(c, shot, u, t, rigs):
    k = Ctx(c, shot, u, t, rigs)
    LOC[shot.stage](k)


CARDS = {"c02_n1_01": ("BEN", "17, never hits anything"), "c02_n4_02": ("ROSIE", "little sister, 14"),
         "c03_n3_01": ("MAYA", "school paper"), "c03_n5_01": ("OMAR", "best friend"),
         "c04_n4_04": ("MR. CRANE", "shoe billionaire"), "c05_n5_02": ("TOMMY", "Eastside Owls captain")}


def overlay(c, shot, u, t, camera):
    p = u / max(shot.duration, 1e-3)
    if shot.id in CARDS:
        name_card(c, *CARDS[shot.id], p)
    a = shot.action
    if a in ("semi_wide", "crane_rule_setup", "shot_shoulder", "shot_floor", "shot_wave", "crowd_quiet"):
        live_bar(c, "LIVE • GROUP GAME")
    if a in ("final_wide", "teams_line", "score_58", "spider_up", "cable_snap", "big_throw", "half_court", "owls_win", "bigscreen_kiss"):
        live_bar(c, "LIVE • STATE FINAL")
    if a == "popcorn":
        live_bar(c, "LIVE • SATURDAY SHOWTIME")
    if a == "freeze":
        q = I.clamp((p - .45) / .1)
        c.set_source_rgba(1, 1, 1, .55 * q * (1 - I.clamp((p - .85) / .15)))
        c.paint()
        if p > .5:
            big_text(c, "◀◀  30 DAYS EARLIER", 960, 560, 72, "ffffff")
    if a == "slowmo" or a == "slowmo_court":
        c.set_source_rgba(.2, .25, .45, .18); c.paint()
    if a == "ben_alone" or a.startswith("phone_msg") or a in ("no_smile", "window_city", "hotel_wide"):
        c.set_source_rgba(.1, .12, .3, .12); c.paint()


def move(cam, shot, u):
    p = u / max(shot.duration, 1e-3)
    a = shot.action
    if a in ("crowd_roar", "crane_shoot", "crane_screams", "cam_swing", "rosie_maya_scared"):
        cam = CM.handheld(cam, u, 10)
    if a == "cam_hit":
        cam = CM.shake(cam, u, .4 * shot.duration, 24, .4)
    if a == "cam_smash":
        cam = CM.shake(cam, u, 0.05, 20, .3)
    if a == "door_bonk" or a == "door_bonk2":
        cam = CM.shake(cam, u, .5 * shot.duration, 12, .25)
    if a == "freeze" and p > .45:
        cam = CM.shake(cam, u, .45 * shot.duration, 16, .4)
    if a == "sock_face":
        cam = CM.shake(cam, u, .45 * shot.duration, 10, .25)
    return cam
